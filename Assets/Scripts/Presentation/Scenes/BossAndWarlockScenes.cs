using System;
using System.Collections.Generic;
using System.Linq;
using LastWish.Domain;

namespace LastWish.Presentation
{
    /// <summary>card_upgrade.describe_upgrade for the port's upgrade rule (base layer +3 or +1/3, else −1 cost, else +1 draw), and the numbers inside the card (<see cref="CardUpgrades"/>).</summary>
    public static class Upgrades
    {
        /// <summary>What the card always does (every unconditional layer, the turn part of a fused power included). A fused
        /// card keeps each part's base layer, so its damage and block may sit in different layers: all of them count.</summary>
        private static (Big d, Big b, long draw, Big mana) Base(CardDefinition c)
        {
            Big d = 0, b = 0, m = 0; long r = 0;
            void Add(CardDefinition card)
            {
                foreach (var l in CardFusion.LayersOf(card))
                    if (l.Condition == EffectCondition.Always) { d += l.Damage; b += l.Block; r += l.Draw; m += l.Mana; }
            }
            Add(c);
            if (c.TurnPart != null) Add(c.TurnPart);
            return (d, b, r, m);
        }
        public static string Describe(CardDefinition card, GameData data = null)
        {
            var up = card.Upgrade();
            var (d0, b0, r0, m0) = Base(card); var (d1, b1, r1, m1) = Base(up);
            var parts = new List<string>();
            var dc = up.Cost - card.Cost;
            if (dc != 0) parts.Add(card.Cost + dc >= 0 ? (dc > 0 ? "+" : "") + dc + " de maná" : "coste 0");
            if (d1 != d0) parts.Add("+" + (d1 - d0) + " de daño");
            if (b1 != b0) parts.Add("+" + (b1 - b0) + " de escudo");
            if (r1 != r0) parts.Add("roba " + (r1 - r0) + " más");
            if (m1 != m0) parts.Add("+" + (m1 - m0) + " de maná al jugarla");
            foreach (var (_, text, _) in Inner(card, up, data)) parts.Add(text);
            return parts.Count > 0 ? string.Join(", ", parts) : "mejora especial";
        }

        private static readonly Rgba ManaInk = new Rgba(110, 190, 255), DamageInk = new Rgba(255, 120, 90), BlockInk = new Rgba(100, 175, 255),
            DrawInk = new Rgba(140, 230, 120), SpecialInk = new Rgba(190, 140, 255);

        /// <summary>What an upgrade changes, one chip each (icon, Spanish text, colour): El Brujo's confirmation panel.</summary>
        public static List<(string icon, string text, Rgba color)> Changes(CardDefinition card, GameData data = null)
        {
            var up = card.Upgrade();
            var (d0, b0, r0, m0) = Base(card); var (d1, b1, r1, m1) = Base(up);
            var list = new List<(string, string, Rgba)>();
            var dc = up.Cost - card.Cost;
            if (dc != 0) list.Add(("mana", card.Cost + dc <= 0 ? "Coste 0" : (dc > 0 ? "+" : "−") + Math.Abs(dc) + " de maná", ManaInk));
            if (d1 != d0) list.Add(("damage", "+" + (d1 - d0) + " de daño", DamageInk));
            if (b1 != b0) list.Add(("block", "+" + (b1 - b0) + " de escudo", BlockInk));
            if (r1 != r0) list.Add(("draw", "Roba " + (r1 - r0) + " más", DrawInk));
            if (m1 != m0) list.Add(("mana", "+" + (m1 - m0) + " de maná al jugarla", ManaInk));
            list.AddRange(Inner(card, up, data));
            if (list.Count == 0) list.Add(("buff", "Mejora especial", SpecialInk));
            return list;
        }

        private static readonly Dictionary<string, (string icon, string name)> Conditions = new Dictionary<string, (string, string)> {
            ["combo"] = ("combo", "Combo"), ["singular"] = ("singular", "Singular"), ["void"] = ("void", "Vacío"), ["spoil"] = ("spoil", "Despojo"), ["reaction"] = ("reaction", "Reacción"), ["fury"] = ("fury", "Furia"), ["endure"] = ("endure", "Aguante") };

        /// <summary>The numbers inside the card (<see cref="CardUpgrades"/>), read from what it says before and after: the element it applies, the number of its rule and what its condition adds.</summary>
        private static IEnumerable<(string icon, string text, Rgba color)> Inner(CardDefinition card, CardDefinition up, GameData data)
        {
            if (data == null || card.IsFusion) yield break;
            CardInfo was = data.Card(card), now = data.Card(up); if (ReferenceEquals(was, now)) yield break;
            for (var i = 0; i < was.Chips.Length && i < now.Chips.Length; i++)
                if (was.Chips[i].stacks != now.Chips[i].stacks) yield return (CardWidget.ElementIcon[was.Chips[i].element], was.Chips[i].element + ": " + was.Chips[i].stacks + " → " + now.Chips[i].stacks, SpecialInk);
            foreach (var change in now.Change != null ? new[] { now.Change } : Different(string.Join(" / ", was.Texts), string.Join(" / ", now.Texts)).Take(2)) yield return ("buff", change, SpecialInk);
            foreach (var pair in was.KeywordText)
                if (now.KeywordText.TryGetValue(pair.Key, out var better) && better != pair.Value) yield return (Conditions[pair.Key].icon, Conditions[pair.Key].name + ": " + better, SpecialInk);
        }

        /// <summary>The words that are not the same, with what they are about: "16 → 21 de daño", "otra vez por 5 → 8", "triplica → cuadruplica".</summary>
        public static IEnumerable<string> Different(string was, string now)
        {
            if (was == now) yield break;
            string[] a = was.Split(' '), b = now.Split(' ');
            if (a.Length != b.Length) { yield return "Más efecto"; yield break; }
            var said = new HashSet<string>();
            for (var i = 0; i < a.Length; i++)
            {
                if (a[i] == b[i]) continue;
                var text = Before(b, i) + Name(a[i]) + " → " + Name(b[i]) + After(b, i); if (said.Add(text)) yield return text;
            }
        }
        private static readonly HashSet<string> Loose = new HashSet<string> { "a", "o", "el", "la", "que", "en", "/", "nace", "y", "si" };
        private static bool Ends(string word) => ".,;:)".IndexOf(word[word.Length - 1]) >= 0;
        private static string Name(string word) => word.Trim('.', ',', ';', ':', '(', ')');
        /// <summary>What comes after the number: "de daño", "del elemento", "de tu último elemento", "cartas", "o más"; nothing when it goes on with something else.</summary>
        private static string After(string[] words, int at)
        {
            if (Ends(words[at]) || at + 1 >= words.Length) return "";
            string next = words[at + 1], then = at + 2 < words.Length ? words[at + 2] : "";
            if (next == "o" && Name(then) == "más") return " o más"; if (Loose.Contains(next)) return "";
            var said = " " + Name(next); if (next != "de" && next != "del") return said;
            for (var i = at + 2; i < words.Length && !Ends(words[i - 1]); i++) { said += " " + Name(words[i]); if (Name(words[i]).Length > 2 && words[i] != "cada" && words[i] != "último" && words[i] != "primer") break; }
            return said;
        }
        /// <summary>When nothing comes after it, what came before: "te curas", "otra vez por", "Multi por cada".</summary>
        private static string Before(string[] words, int at)
        {
            if (After(words, at) != "" || !char.IsDigit(Name(words[at]).TrimStart('+')[0])) return "";
            var said = ""; for (var i = at - 1; i >= 0 && i >= at - 3 && !Ends(words[i]) && words[i] != "/"; i--) { said = Name(words[i]) + " " + said; if (Name(words[i]).Length > 4) { if (i > 0 && (words[i - 1] == "te" || words[i - 1] == "(al")) said = Name(words[i - 1]) + " " + said; break; } }
            return said;
        }
    }
}
