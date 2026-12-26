using System;
using System.Collections.Generic;
using System.Linq;
using System.Reflection;
using LastWish.Domain;
using LastWish.Presentation;
using NUnit.Framework;

namespace LastWish.Tests
{
    /// <summary>The faces of the second lot made to break the game (Resources/Game/Data/breaker.json): they fit, they say what the rules do, everything they do has its words, and the Multi is a counter one can read.</summary>
    public sealed class BreakerFacesTests
    {
        private const BindingFlags F = BindingFlags.Instance | BindingFlags.Static | BindingFlags.NonPublic | BindingFlags.Public;
        private static GameContext game;
        private static GameContext Game()
        {
            if (game != null) return game;
            var render = new NullRender(); var art = new Art(render, new FileAssets()); art.LoadCore();
            return game = new GameContext(new Canvas(render), art, new SoundPlayer(null), new Preferences(), null) { Data = new GameData(new FileAssets()) };
        }
        private static IEnumerable<CardDefinition> All => BreakerContent.Cards.Concat(BreakerContent.Grown).Concat(BreakerContent.Tokens);
        private static CardDefinition C(string id) => All.FirstOrDefault(c => c.Id == id) ?? RunContent.CardById(id);

        [Test] public void EveryFaceFitsItsWords()
        {
            var g = Game(); var wrong = new List<string>();
            void Look(CardDefinition card) { var layout = CardWidget.LayoutText(g, card, CardTotals.Damage(card), CardTotals.Block(card), 0); if (!(layout.Whole && layout.Lines.Count > 0 && layout.Font == g.Fonts.Card)) wrong.Add(card.Id + (card.Upgraded ? "+" : "") + ": " + string.Join(" | ", CardWidget.AbilityLines(g, card, CardTotals.Damage(card), CardTotals.Block(card), 0))); }
            foreach (var plain in All) { Look(plain); if (plain.Id != BreakerContent.MasterDagger) Look(plain.Upgrade()); }
            var beast = C(BreakerContent.Chimera); foreach (var id in new[] { "wr_corte_sangriento", "mg_bola_fuego", "a_colmillo_de_la_bestia", "wr_banquete" }) { beast = CombatState.Digest(beast, C(id)); Look(beast); }
            var state = StrategyContentTests.Fight(HeroKind.Warrior, new[] { C(BreakerContent.Doll) }); StrategyContentTests.Set(state, "Mana", 9); for (var k = 0; k < 7; k++) { Look(state.Hand[StrategyContentTests.IndexOf(state, BreakerContent.Doll)]); StrategyContentTests.Play(state, BreakerContent.Doll); }
            Assert.That(wrong, Is.Empty);
        }

        [Test] public void EveryFaceAgreesWithItsRules()
        {
            var g = Game();
            foreach (var card in All)
            {
                var info = g.Data.Cards[card.Id]; Assert.That((info.Name, info.Cost, info.Rarity, info.Class, info.Theme, info.Type), Is.EqualTo((card.Name, card.Cost, card.Rarity, card.ClassId, card.Theme, CardDesign.TypeName(card.Kind))), card.Id);
                Assert.That(info.Exhaust, Is.EqualTo(BreakerContent.Exhausts(card.Id)), card.Id); if (card.Effects != null) foreach (var layer in card.Effects) if (layer.Condition != EffectCondition.Always) Assert.That(info.HasKeyword(layer.Condition.ToString().ToLowerInvariant()), Is.True, card.Id);
            }
            foreach (var relic in BreakerContent.Relics) { var info = g.Data.Relic(relic.Tag); Assert.That((info.Name, info.Description, info.Rarity, info.Class), Is.EqualTo((relic.Name, relic.Description, relic.Rarity, relic.ClassId))); }
            // the number of the upgrade is in its words
            foreach (var card in BreakerContent.Cards) { var up = card.Upgrade(); foreach (var (layer, better) in card.Effects.Zip(up.Effects, (a, b) => (a, b))) for (var k = 0; k < layer.Commands.Count && k < better.Commands.Count; k++) if (layer.Commands[k].Amount != better.Commands[k].Amount) Assert.That(string.Join(" ", g.Data.Card(up).Texts.Concat(g.Data.Card(up).KeywordText.Values)), Is.Not.EqualTo(string.Join(" ", g.Data.Card(card).Texts.Concat(g.Data.Card(card).KeywordText.Values))), card.Id); }
        }

        [Test] public void EveryPieceHasItsPicture()
        {
            var g = Game();
            foreach (var card in All) Assert.That(CardArtAnimations.For(g.Art, card.Id), Is.Not.Null, card.Id);
            foreach (var relic in BreakerContent.Relics) foreach (ChromaKind chroma in Enum.GetValues(typeof(ChromaKind))) Assert.That(g.Art.Relic(relic.Name, chroma).Valid, Is.True, relic.Name);
            foreach (var kind in BreakerContent.StatusNames.Keys) Assert.That(g.Art.HasIcon(g.Data.Glossary.StatusIcon[BreakerContent.StatusNames[kind]]), Is.True, kind.ToString());
        }

        /// <summary>Every kind of event the rules tell has its words, and their icon exists.</summary>
        [Test] public void EverythingTheyDoIsSaid()
        {
            var g = Game(); var text = typeof(CombatScene).GetMethod("UniqueText", F); var told = new HashSet<string>();
            foreach (var file in new[] { "CombatState.Breaker.cs", "CombatState.Multi.cs" })
                foreach (System.Text.RegularExpressions.Match m in System.Text.RegularExpressions.Regex.Matches(System.IO.File.ReadAllText(System.IO.Path.Combine(Clips.Root, "..", "..", "Scripts", "Domain", file)), "Tell\\((?:[^\"]*\\? )?\"(\\w+)\"(?: : \"(\\w+)\")?")) { told.Add(m.Groups[1].Value); if (m.Groups[2].Success) told.Add(m.Groups[2].Value); }
            Assert.That(told.Count, Is.GreaterThan(45));
            foreach (var kind in told)
            {
                var (label, _, icon, title, line) = ((string, Rgba, string, string, string))text.Invoke(null, new object[] { new UniqueEvent(kind, "", 1, "x") });
                Assert.That(label.Length > 0 && title.Length > 0 && line.Length > 0, Is.True, kind); Assert.That(g.Art.HasIcon(icon), Is.True, kind + ": " + icon);
            }
        }

        [Test] public void TheMultiIsWrittenLikeAMultiplication()
        { Assert.That(new Big[] { 100, 250, 150, 1000, 123456, 99999900 }.Select(Numbers.Times), Is.EqualTo(new[] { "×1", "×2,5", "×1,5", "×10", "×1234", "×999.9K" })); }

        [Test] public void TheCounterShowsWhenItMattersAndSaysWhatItIs()
        {
            var g = Game(); CombatScene Scene(params CardDefinition[] cards) { var s = new CombatScene(g, StrategyContentTests.Fight(HeroKind.Warrior, cards), new List<OwnedRelic>()); g.Canvas.BeginFrame(); s.Draw(g.Canvas); g.Canvas.EndFrame(); return s; }
            var shows = typeof(CombatScene).GetProperty("MultiShows", F); Assert.That(shows.GetValue(Scene(C("a_punio"))), Is.EqualTo(false)); var scene = Scene(C("m_diapason")); Assert.That(shows.GetValue(scene), Is.EqualTo(true));
            scene.HandleEvent(new InputEvent(EventType.MouseMove, 172, 548)); var tip = (TooltipContent)typeof(CombatScene).GetMethod("MultiTooltip", F).Invoke(scene, null); Assert.That(tip.Title, Is.EqualTo("Multi ×1"));
        }

        [Test] public void AGoldenMultiCardClimbsCastByCast()
        {
            var g = Game(); var state = StrategyContentTests.Fight(HeroKind.Warrior, new[] { C("m_diapason").WithChroma(ChromaKind.Diamond) }); var scene = new CombatScene(g, state, new List<OwnedRelic>()); g.Canvas.BeginFrame(); scene.Draw(g.Canvas); g.Canvas.EndFrame(); for (var i = 0; i < 60; i++) scene.Update(1 / 60f);
            typeof(CombatScene).GetMethod("DoPlayCard", F).Invoke(scene, new object[] { StrategyContentTests.IndexOf(state, "m_diapason"), (int?)null }); Assert.That(state.MultiNow, Is.EqualTo(400)); var seen = new List<Big>(); var shown = typeof(CombatScene).GetProperty("ShownMulti", F);
            for (var i = 0; i < 300; i++) { var now = (Big)shown.GetValue(scene); if (seen.Count == 0 || seen[seen.Count - 1] != now) seen.Add(now); scene.Update(1 / 60f); } Assert.That(seen, Is.EqualTo(new Big[] { 100, 200, 300, 400 }));
        }

        [Test] public void TheAltarOffersRelicsAndTheCheckOffersGold()
        {
            var g = Game(); var run = new RunState(HeroKind.Warrior, 5, EnemyRoster.Expanded); run.AcquireRelic("scar"); run.AcquireRelic("whetstone"); run.AddCard(C(BreakerContent.Altar).WithInnate()); run.AddCard(C(BreakerContent.Check).WithInnate()); var s = run.CreateCombat(new[] { StrategyContentTests.Dummy() });
            StrategyContentTests.Play(s, BreakerContent.Check); var viewer = new PickViewer(g, "t", "h", s.Pick.Options, default, _ => { }) { RelicOf = s.RelicOf }; viewer.Draw(g.Canvas); Assert.That(g.Data.Card(s.Pick.Options.Last()).Texts.Single(), Is.EqualTo("+" + run.Gold / 50 + " Multi")); s.Choose(0);
            StrategyContentTests.Play(s, BreakerContent.Altar); viewer = new PickViewer(g, "t", "h", s.Pick.Options, default, _ => { }) { RelicOf = s.RelicOf }; viewer.Draw(g.Canvas); Assert.That(viewer.Options.Count, Is.EqualTo(2)); Assert.That(s.Pick.Options.Select(s.RelicOf).Select(r => r.Definition.Tag), Is.EqualTo(new[] { "scar", "whetstone" }));
        }

        [Test] public void TheEvilTwinLeavesTwoRewardsOfCards()
        {
            var g = Game(); var run = new RunState(HeroKind.Rogue, 5, EnemyRoster.Expanded); Assert.That(run.FightRewards, Is.EqualTo(1)); run.AcquireRelic(BreakerContent.EvilTwin); Assert.That(run.FightRewards, Is.EqualTo(2));
            var first = run.PickRewardCards("r1"); var second = run.PickRewardCards("r1:2"); Assert.That(second.Select(o => o.Card.Id), Is.Not.EqualTo(first.Select(o => o.Card.Id)));
            var scene = new CombatRewardScene(g, run, 10, first, second: second); Assert.That(scene.Steps.Select(s => s.Kind), Is.EqualTo(new[] { RewardStepKind.Gold, RewardStepKind.Card, RewardStepKind.Card }));
            void Settle() { for (var i = 0; i < 400 && scene.State != VictoryRewardScene.Phase.Choosing && !scene.Cleared; i++) { scene.Update(1 / 60f); g.Canvas.BeginFrame(); scene.Draw(g.Canvas); g.Canvas.EndFrame(); } }
            Settle(); Assert.That(scene.Cards, Is.SameAs(first).Or.EqualTo(first)); scene.HandleEvent(new InputEvent(EventType.KeyDown, key: Key.D1)); scene.HandleEvent(new InputEvent(EventType.KeyDown, key: Key.Return));
            Settle(); Assert.That(scene.Cards, Is.EqualTo(second)); scene.HandleEvent(new InputEvent(EventType.KeyDown, key: Key.D2)); scene.HandleEvent(new InputEvent(EventType.KeyDown, key: Key.Return)); Settle();
            Assert.That(scene.ChosenCards, Is.EqualTo(new[] { first[0].Card, second[1].Card }));
        }

        [Test] public void TheChimeraTellsWhatItHasEaten()
        {
            var g = Game(); var beast = CombatState.Digest(CombatState.Digest(C(BreakerContent.Chimera), C("wr_banquete")), C("mg_bola_fuego").Upgrade()); var info = g.Data.Card(beast); Assert.That(info.Notes[0], Is.EqualTo("Ha comido 2 cartas.")); Assert.That(string.Join(" ", info.Notes), Does.Contain("Banquete: ").And.Contain("Bola de Fuego+")); Assert.That(info.Short[1], Is.EqualTo("+2 efectos"));
        }
    }
}
