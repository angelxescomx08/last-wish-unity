using System;
using System.Collections.Generic;
using System.Linq;
using System.Text.RegularExpressions;
using LastWish.Domain;

namespace LastWish.Presentation
{
    /// <summary>The faces of the cards that change what they say during a run or a fight (Domain StrategyContent): the Página en Blanco with
    /// what is written on it, the Hechizo Roto with what it is this time, and any card whose numbers were changed.</summary>
    public static class StrategyFaces
    {
        /// <summary>This Hechizo Roto was drawn at least once: it carries its own words.</summary>
        public static bool Rewritten(CardDefinition card) =>
            card.Damage.Value > 0 || card.Block > 0 || card.Draw > 0 || card.Effects != null && card.Effects.Any(l => l.Commands.Count > 1 || l.Element.HasValue);

        public static CardInfo Variant(CardDefinition card, CardInfo info)
        {
            if (card.Id == StrategyContent.Page) return Page(card, info);
            if (card.Id == StrategyContent.BrokenSpell) return Spell(card, info);
            var own = Amounts(card);
            string[] Numbers(string[] texts) => texts?.Select(t => Rescale(t, own)).ToArray();
            var copy = info.WithTexts(Numbers(info.Texts), Numbers(info.Short));
            copy.KeywordText = info.KeywordText.ToDictionary(p => p.Key, p => Rescale(p.Value, own));
            copy.Chips = info.Chips.Select(c => (c.element, own.TryGetValue(c.stacks.Count(), out var n) ? n : c.stacks, c.all)).ToArray();
            copy.Notes = new[] { "Sus números han cambiado este combate: valen el " + card.NumberScale + " % de los normales." };
            return copy;
        }

        /// <summary>The numbers of the rules the card is made of → what they are now.</summary>
        private static Dictionary<int, Big> Amounts(CardDefinition card)
        {
            var printed = RunContent.Cards.Concat(ComboContent.Tokens).Concat(BreakerContent.Tokens).Concat(BreakerContent.Grown).FirstOrDefault(c => c.Id == card.Id);
            var map = new Dictionary<int, Big>();
            if (printed?.Effects == null || card.Effects == null) return map;
            if (card.Upgraded) printed = printed.Upgrade();
            for (var i = 0; i < printed.Effects.Count && i < card.Effects.Count; i++)
            {
                EffectLayer was = printed.Effects[i], now = card.Effects[i];
                void Add(Big a, Big b) { if (a > 0 && a != b && a < int.MaxValue) map[a.Count()] = b; }
                Add(was.Stacks, now.Stacks);
                if (was.Condition != EffectCondition.Always) { Add(was.Damage, now.Damage); Add(was.Block, now.Block); Add(was.Draw, now.Draw); Add(was.Mana, now.Mana); }
                for (var k = 0; k < was.Commands.Count && k < now.Commands.Count; k++) Add(was.Commands[k].Amount, now.Commands[k].Amount);
                for (var k = 0; k < was.TurnCommands.Count && k < now.TurnCommands.Count; k++) Add(was.TurnCommands[k].Amount, now.TurnCommands[k].Amount);
            }
            return map;
        }

        private static string Rescale(string text, Dictionary<int, Big> amounts) => string.IsNullOrEmpty(text) || amounts.Count == 0 ? text
            : Regex.Replace(text, "\\d+", m => int.TryParse(m.Value, out var n) && amounts.TryGetValue(n, out var now) ? now.ToString() : m.Value);

        /// <summary>The lines of a Página in order, the repeated ones together: "6 de daño ×2, 2 de Fuego, Eco".</summary>
        public static string Written(CardDefinition page)
        {
            var parts = new List<string>(); PageLine? last = null; var times = 0;
            void Close() { if (last.HasValue) parts.Add(StrategyContent.LineText(last.Value) + (times > 1 ? " ×" + times : "")); }
            foreach (var line in StrategyContent.Lines(page)) { if (line == last) { times++; continue; } Close(); last = line; times = 1; }
            Close();
            return string.Join(", ", parts);
        }

        private static CardInfo Page(CardDefinition card, CardInfo info)
        {
            var lines = StrategyContent.Lines(card); var text = "escrito: " + Written(card); var brief = Written(card).Replace(" de ", " ").Replace("cuesta 1 menos", "−1 coste");
            var copy = info.WithTexts(new[] { text }, new[] { brief.Split(',').Length <= 3 ? "escrito: " + brief : brief });   // with more lines the word no longer fits on the card
            var readings = StrategyContent.Readings(lines);
            copy.Notes = new[] { "Líneas escritas: " + lines.Count + " de " + StrategyContent.PageLines + "." }
                .Concat(readings > 1 ? new[] { "Cada Eco repite todo lo que tiene encima: su primera línea se lee " + ReadingsOfFirst(lines) + " veces." } : Array.Empty<string>())
                .Concat(lines.Count >= StrategyContent.PageLines ? new[] { "Está llena: ya no cabe más tinta." } : Array.Empty<string>()).ToArray();
            copy.NeedsTarget = true;
            return copy;
        }
        private static int ReadingsOfFirst(List<PageLine> lines) => 1 << lines.Skip(1).Count(l => l == PageLine.Echo);

        private static CardInfo Spell(CardDefinition card, CardInfo info)
        {
            var layer = card.Effects[0]; var texts = layer.Text.Split(new[] { "; " }, StringSplitOptions.RemoveEmptyEntries); var copy = info.WithTexts(texts, texts);
            var aims = card.Damage.Value > 0 || layer.Element.HasValue; var all = !aims && card.IsAttack;
            copy.Type = card.IsAttack ? "ATTACK" : "SKILL"; copy.NeedsTarget = aims; copy.HitsAll = all; copy.Target = aims ? "ENEMY" : all ? "ALL_ENEMIES" : "SELF";
            copy.Badges = layer.Element.HasValue ? new[] { ElementPreview.Name(layer.Element.Value) } : Array.Empty<string>();
            copy.Notes = new[] { "Cambia otra vez la próxima vez que la robes." };
            return copy;
        }
    }
}
