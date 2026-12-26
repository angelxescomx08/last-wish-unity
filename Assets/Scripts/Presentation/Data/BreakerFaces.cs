using System;
using System.Collections.Generic;
using System.Linq;
using LastWish.Domain;

namespace LastWish.Presentation
{
    /// <summary>The faces of the cards of Domain BreakerContent that change what they say: the dolls inside a Matrioska, La Quimera with what it has eaten, and the options that
    /// stand for an amount of gold or for a relic.</summary>
    public static class BreakerFaces
    {
        /// <summary>What makes this copy say something else ("": nothing).</summary>
        public static string VariantOf(CardDefinition card)
        {
            if (card.Id == BreakerContent.Doll && card.Growth > 0) return "m" + card.Growth + "n" + card.NumberScale;
            if (card.Id != BreakerContent.Chimera || card.Growth <= 0 || card.Effects == null) return "";
            var key = "q" + card.Growth + ":" + card.Block + ":" + card.NumberScale; for (var i = 1; i < card.Effects.Count; i++) key += "," + card.Effects[i].Text + (card.Effects[i].Commands.Count > 0 ? card.Effects[i].Commands[0].Amount.ToString() : "") + card.Effects[i].Stacks;
            return key;
        }

        public static CardInfo Doll(CardDefinition card, CardInfo info)
        {
            var last = card.Growth >= BreakerContent.DollSteps - 1; var text = last ? "duplica todo tu escudo" : "pone otra en tu mano con el doble"; var copy = info.WithTexts(new[] { text }, new[] { text }); copy.Ethereal = true; copy.Exhaust = true;
            copy.Notes = new[] { "Muñeca número " + (card.Growth + 1) + " de " + BreakerContent.DollSteps + ".", "Se va del combate al jugarla o al terminar el turno." }; return copy;
        }

        /// <summary>La Quimera: on the card, how much it has eaten; in its explanation, every effect with its own words.</summary>
        public static CardInfo Chimera(GameData data, CardDefinition card, CardInfo info)
        {
            var eaten = card.Effects.Skip(1).Select(l => l.Text).Where(t => t.Length > 0).Distinct().ToList(); var line = "devora una carta de tu mano para siempre: gana todo lo que hacía";
            var copy = info.WithTexts(eaten.Count == 0 ? new[] { line } : new[] { line, "también hace lo de " + eaten.Count + (eaten.Count == 1 ? " carta" : " cartas") }, eaten.Count == 0 ? new[] { "devora una carta de tu mano" } : new[] { "devora una carta", "+" + eaten.Count + (eaten.Count == 1 ? " efecto" : " efectos") });
            var notes = new List<string> { "Ha comido " + card.Growth + (card.Growth == 1 ? " carta." : " cartas.") };
            foreach (var name in eaten)
            {
                var of = RunContent.Cards.Concat(BreakerContent.Grown).FirstOrDefault(c => c.Name == name || c.Name + "+" == name); if (of == null) { notes.Add(name + "."); continue; }
                var own = data.Card(name.EndsWith("+", StringComparison.Ordinal) ? of.Upgrade() : of); var words = own.Texts.Concat(own.KeywordText.Select(k => KeywordName(k.Key) + ": " + k.Value)).Where(t => t.Length > 0).ToList();
                notes.Add(name + (words.Count > 0 ? ": " + string.Join("; ", words) : "") + ".");
            }
            copy.Notes = notes.ToArray(); return copy;
        }
        private static string KeywordName(string key)
        { switch (key) { case "combo": return "Combo"; case "singular": return "Singular"; case "void": return "Vacío"; case "spoil": return "Despojo"; case "reaction": return "Reacción"; case "fury": return "Furia"; default: return "Aguante"; } }

        /// <summary>An amount of gold to choose (Cheque en Blanco).</summary>
        public static CardInfo Gold(CardDefinition card)
        {
            var text = card.Effects != null && card.Effects.Count > 0 ? card.Effects[0].Text : "";
            return new CardInfo { Id = card.Id, Name = card.Name, Type = "SKILL", Rarity = card.Rarity, Cost = 0, Class = "neutral", Theme = "magia", Texts = new[] { text }, Badges = Array.Empty<string>(), Chips = Array.Empty<(string, Big, bool)>(), Keywords = Array.Empty<string>(), Target = "SELF" };
        }
    }
}
