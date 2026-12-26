using System;
using System.Collections.Generic;
using System.Linq;
using System.Text.RegularExpressions;
using LastWish.Domain;

namespace LastWish.Presentation
{
    /// <summary>
    /// The face data of a fused card (<see cref="CardFusion"/>), made once per fused card from the faces of its parts: their
    /// texts in order, their keyword lines merged ("+5 de daño" and "+6 de daño" add up, other texts are joined), their
    /// element chips, the target of the part that aims. For a power fused with attacks or skills, the texts of those parts go
    /// to <see cref="CardInfo.TurnTexts"/>: the card says they act on a random enemy when played and at the start of each turn.
    /// </summary>
    public static class FusionFaces
    {
        private static readonly Regex Plus = new Regex(@"^\+(\d+) de (.+)$", RegexOptions.CultureInvariant);
        private static readonly string[] KeywordKeys = { "combo", "singular", "void", "spoil", "reaction", "fury", "endure" };
        private static readonly Dictionary<string, string> KeywordNames = new Dictionary<string, string>
        { ["combo"] = "Combo", ["singular"] = "Singular", ["void"] = "Vacío", ["spoil"] = "Despojo", ["reaction"] = "Reacción", ["fury"] = "Furia", ["endure"] = "Aguante" };

        public static CardInfo Build(GameData data, CardDefinition card)
        {
            var leaves = card.PartsNow;
            var power = card.Kind == CardKind.Power;
            var played = leaves.Where(l => !power || l.Kind == CardKind.Power).ToList();
            var turn = power ? leaves.Where(l => l.Kind != CardKind.Power).ToList() : new List<CardDefinition>();
            var playedInfo = played.Select(data.Card).ToList(); var turnInfo = turn.Select(data.Card).ToList();
            var all = playedInfo.Concat(turnInfo).ToList();
            var info = new CardInfo
            {
                Id = card.Id, Name = card.Name, Type = CardDesign.TypeName(card.Kind), Rarity = card.Rarity, Cost = card.Cost,
                Class = card.ClassId, Theme = card.Theme,
                Texts = playedInfo.SelectMany(i => i.Texts ?? Array.Empty<string>()).Where(t => !string.IsNullOrEmpty(t)).ToArray(),
                Short = playedInfo.Any(i => i.Short != null) ? playedInfo.SelectMany(i => i.FaceTexts ?? Array.Empty<string>()).Where(t => !string.IsNullOrEmpty(t)).ToArray() : null,
                Badges = all.SelectMany(i => i.Badges ?? Array.Empty<string>()).Distinct().ToArray(),
                Chips = playedInfo.SelectMany(i => i.Chips ?? Array.Empty<(string, Big, bool)>()).ToArray(),   // the turn part says its elements in its line
                Keywords = playedInfo.SelectMany(i => i.Keywords ?? Array.Empty<string>()).Distinct().ToArray(),
                Exhaust = CardFusion.Exhausts(card), Ethereal = all.Any(i => i.Ethereal), Unplayable = false, PlayOnDraw = false,
                PowerTurn = power && (turn.Count > 0 || playedInfo.Any(i => i.PowerTurn)),
                Parts = leaves.Select(l => l.Name).ToArray(),
                Notes = all.SelectMany(i => i.Notes).ToArray(), Preview = playedInfo.Any(i => i.Preview),
            };
            var targets = playedInfo.Select(i => i.Target).ToList();
            info.Target = targets.Contains("ENEMY") ? "ENEMY" : targets.Contains("ALL_ENEMIES") ? "ALL_ENEMIES" : "SELF";
            info.NeedsTarget = info.Target == "ENEMY" && playedInfo.Any(i => i.NeedsTarget);
            info.HitsAll = info.Target == "ALL_ENEMIES";
            foreach (var key in KeywordKeys)
            {
                var texts = playedInfo.Where(i => i.KeywordText.ContainsKey(key)).Select(i => i.KeywordText[key]).ToList();
                if (texts.Count > 0) info.KeywordText[key] = Merge(texts);
            }
            // the turn part: its texts, then its keyword lines ("Combo: +5 de daño")
            var turnTexts = turnInfo.SelectMany(i => i.Texts ?? Array.Empty<string>()).Where(t => !string.IsNullOrEmpty(t)).ToList();
            foreach (var key in KeywordKeys)
            {
                var texts = turnInfo.Where(i => i.KeywordText.ContainsKey(key)).Select(i => i.KeywordText[key]).ToList();
                if (texts.Count > 0) turnTexts.Add(KeywordNames[key] + ": " + Merge(texts));
            }
            info.TurnTexts = turnTexts.ToArray();
            return info;
        }

        /// <summary>"+5 de daño" + "+6 de daño" → "+11 de daño"; anything else is joined with "y".</summary>
        public static string Merge(IReadOnlyList<string> texts)
        {
            var sums = new List<(string unit, long n)>(); var rest = new List<string>();
            foreach (var t in texts)
            {
                var m = Plus.Match(t ?? "");
                if (m.Success && long.TryParse(m.Groups[1].Value, out var n))
                {
                    var unit = m.Groups[2].Value; var k = sums.FindIndex(s => s.unit == unit);
                    if (k >= 0) sums[k] = (unit, sums[k].n + n); else sums.Add((unit, n));
                }
                else if (!string.IsNullOrEmpty(t) && !rest.Contains(t)) rest.Add(t);
            }
            var parts = sums.Select(s => "+" + s.n + " de " + s.unit).Concat(rest).ToList();
            return parts.Count <= 1 ? (parts.FirstOrDefault() ?? "") : string.Join(", ", parts.Take(parts.Count - 1)) + " y " + parts[parts.Count - 1];
        }
    }
}
