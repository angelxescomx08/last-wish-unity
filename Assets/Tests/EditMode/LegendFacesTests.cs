using System;
using System.Collections.Generic;
using System.IO;
using System.Linq;
using System.Reflection;
using System.Text.RegularExpressions;
using LastWish.Domain;
using LastWish.Presentation;
using NUnit.Framework;

namespace LastWish.Tests
{
    /// <summary>The faces of the third lot (Resources/Game/Data/legend.json): they fit, they say what the rules do, improved or not, and everything they do has its words and its picture.</summary>
    public sealed class LegendFacesTests
    {
        private const BindingFlags F = BindingFlags.Instance | BindingFlags.Static | BindingFlags.NonPublic | BindingFlags.Public;
        private static GameContext game;
        private static GameContext Game()
        {
            if (game != null) return game;
            var render = new NullRender(); var art = new Art(render, new FileAssets()); art.LoadCore();
            return game = new GameContext(new Canvas(render), art, new SoundPlayer(null), new Preferences(), null) { Data = new GameData(new FileAssets()) };
        }

        [Test] public void EveryFaceFitsItsWords()
        {
            var g = Game(); var wrong = new List<string>();
            foreach (var plain in LegendContent.Cards) foreach (var card in new[] { plain, plain.Upgrade() })
            { var layout = CardWidget.LayoutText(g, card, CardTotals.Damage(card), CardTotals.Block(card), 0); if (!(layout.Whole && layout.Lines.Count > 0 && layout.Font == g.Fonts.Card)) wrong.Add(card.Id + (card.Upgraded ? "+" : "") + ": " + string.Join(" | ", CardWidget.AbilityLines(g, card, CardTotals.Damage(card), CardTotals.Block(card), 0))); }
            Assert.That(wrong, Is.Empty, string.Join("\n", wrong));
        }
        /// <summary>«Agotar. Agotar.»: a word that the face writes by itself was also inside its short text (2026-12-27).</summary>
        [Test] public void NoFaceSaysTheSameWordTwice()
        {
            var g = Game();
            foreach (var card in RunContent.Cards) foreach (var info in new[] { g.Data.Card(card), g.Data.Card(card.Upgrade()) })
                foreach (var texts in new[] { info.FaceTexts, info.Texts })
                    Assert.That(texts.SelectMany(t => t.Split('.')).Select(t => t.Trim().ToLowerInvariant()).Count(t => t == "agotar"), Is.LessThanOrEqualTo(1), card.Id);
        }
        [Test] public void EveryFaceAgreesWithItsRules()
        {
            var g = Game();
            foreach (var card in LegendContent.Cards)
            {
                var info = g.Data.Cards[card.Id]; Assert.That((info.Name, info.Cost, info.Rarity, info.Class, info.Theme, info.Type), Is.EqualTo((card.Name, card.Cost, card.Rarity, card.ClassId, card.Theme, CardDesign.TypeName(card.Kind))), card.Id);
                Assert.That(info.Exhaust, Is.EqualTo(LegendContent.Exhausts(card.Id)), card.Id); foreach (var layer in card.Effects) if (layer.Condition != EffectCondition.Always) Assert.That(info.HasKeyword(layer.Condition.ToString().ToLowerInvariant()), Is.True, card.Id);
                var up = card.Upgrade(); foreach (var (now, better, line) in card.Effects.Zip(up.Effects, (a, b) => (a, b)).Zip(LegendContent.Words[card.Id], (p, w) => (p.a, p.b, w)))
                    if (LegendContent.Say(line, now.Commands) != LegendContent.Say(line, better.Commands)) Assert.That(string.Join(" ", g.Data.Card(up).Texts.Concat(g.Data.Card(up).KeywordText.Values)), Does.Contain(LegendContent.Say(line, better.Commands).Replace(". Agotar", "")), card.Id + "+");
            }
            foreach (var relic in LegendContent.Relics) { var info = g.Data.Relic(relic.Tag); Assert.That((info.Name, info.Description, info.Rarity, info.Class), Is.EqualTo((relic.Name, relic.Description, relic.Rarity, relic.ClassId))); }
        }
        [Test] public void EveryPieceHasItsPicture()
        {
            var g = Game();
            foreach (var card in LegendContent.Cards) Assert.That(CardArtAnimations.For(g.Art, card.Id), Is.Not.Null, card.Id);
            foreach (var relic in LegendContent.Relics.Concat(EventContent.Relics).Concat(LegendContent.Traits.Values)) foreach (ChromaKind chroma in Enum.GetValues(typeof(ChromaKind))) Assert.That(g.Art.Relic(relic.Name, chroma).Valid, Is.True, relic.Name);
            foreach (var kind in LegendContent.StatusNames.Keys) Assert.That(g.Art.HasIcon(g.Data.Glossary.StatusIcon[LegendContent.StatusNames[kind]]), Is.True, kind.ToString());
        }
        /// <summary>Every kind of event the rules tell has its words, and their icon exists.</summary>
        [Test] public void EverythingTheyDoIsSaid()
        {
            var g = Game(); var text = typeof(CombatScene).GetMethod("UniqueText", F); var told = new HashSet<string>(); var source = File.ReadAllText(Path.Combine(Clips.Root, "..", "..", "Scripts", "Domain", "CombatState.Legend.cs"));
            foreach (Match m in Regex.Matches(source, "(?:Tell|RandomPower|ForgeCopy)\\((?:[^;\"]*?)\"(\\w+)\"(?: : \"(\\w+)\")?")) { told.Add(m.Groups[1].Value); if (m.Groups[2].Success) told.Add(m.Groups[2].Value); }
            told.Remove("lg_"); told.UnionWith(LegendContent.RelicRules.Values.SelectMany(r => r).Concat(LegendContent.Vows.Values).Select(r => r.Deed).Where(d => !Silent.Contains(d)).Select(d => "lg_" + d.ToString().ToLowerInvariant()));
            Assert.That(told.Count, Is.GreaterThan(60)); var mute = new List<string>();
            foreach (var kind in told)
            {
                var (label, _, icon, title, line) = ((string, Rgba, string, string, string))text.Invoke(null, new object[] { new UniqueEvent(kind, "", 1, "x") });
                if (!(label.Length > 0 && title.Length > 0 && line.Length > 0 && g.Art.HasIcon(icon))) mute.Add(kind + " (" + icon + ")");
            }
            Assert.That(mute, Is.Empty);
        }
        /// <summary>The ones another event already tells (the Multi, the Carga, the blows that fly, the copies).</summary>
        private static readonly Deed[] Silent = { Deed.Multi, Deed.MultiTimes, Deed.Hit, Deed.Area, Deed.Charge, Deed.ChargeTimes, Deed.CopyLeft, Deed.Raise, Deed.MaxHp, Deed.Wounds };
    }
}
