using System;
using System.Collections.Generic;
using System.Linq;
using System.Reflection;
using LastWish.Domain;
using LastWish.Presentation;
using NUnit.Framework;

namespace LastWish.Tests
{
    /// <summary>The third lot outside a fight: relics that bring relics, burning without end, the families, the heroes evened out, the purse, and how all of it is shown (the fire of a card, the news).</summary>
    public sealed class LegendRunTests
    {
        private const BindingFlags F = BindingFlags.Instance | BindingFlags.Static | BindingFlags.NonPublic | BindingFlags.Public;
        private static GameContext game;
        private static GameContext Game()
        {
            if (game != null) return game;
            var render = new NullRender(); var art = new Art(render, new FileAssets()); art.LoadCore();
            return game = new GameContext(new Canvas(render), art, new SoundPlayer(null), new Preferences(), null) { Data = new GameData(new FileAssets()) };
        }
        private static RunState New(HeroKind hero = HeroKind.Warrior, int seed = 5) => new RunState(hero, seed, EnemyRoster.Expanded);
        private static CardDefinition C(string id) => RunContent.CardById(id);
        private static EnemyState Dummy() => StrategyContentTests.Dummy("rata", 100000);
        private static void Frames(Scene s, int n) { var c = Game().Canvas; for (var i = 0; i < n; i++) { s.Update(1f / 60f); c.BeginFrame(); s.Draw(c); c.EndFrame(); } }
        private static void Frames(SceneManager m, int n) { var c = Game().Canvas; for (var i = 0; i < n; i++) { m.Update(1f / 60f); c.BeginFrame(); m.Draw(c); c.EndFrame(); } }

        // ------------------------------------------------------------------ the heroes and the purse
        [Test] public void EveryHeroHasTheSameManaAndNoOneIsLeftBehind()
        {
            var heroes = new[] { HeroKind.Warrior, HeroKind.Mage, HeroKind.Rogue }.Select(HeroDefinition.ExpandedFor).ToList();
            Assert.That(heroes.Select(h => h.MaxMana).Distinct(), Is.EqualTo(new Big[] { 3 }), "the mana is the same for everybody (user, 2026-12-27)");
            foreach (var h in heroes) { Assert.That(h.MaxHp, Is.InRange((Big)80, (Big)110), h.Name); Assert.That(h.AttackBonus, Is.InRange((Big)5, (Big)10), h.Name); Assert.That(h.Dexterity, Is.InRange((Big)3, (Big)5), h.Name); Assert.That(h.Luck, Is.InRange(4, 8), h.Name); }
            foreach (var kind in new[] { HeroKind.Warrior, HeroKind.Mage, HeroKind.Rogue })
            {
                var run = New(kind); Assert.That((run.Hero.MaxHp, run.Hero.AttackBonus), Is.EqualTo((HeroDefinition.ExpandedFor(kind).MaxHp, HeroDefinition.ExpandedFor(kind).AttackBonus))); Assert.That(run.Trait, Is.Not.Null);
                Assert.That(run.OwnedRelics, Is.Empty, "what she is born with is not in the bag"); Assert.That(run.RelicPool().Any(r => LegendContent.IsTrait(r.Tag)), Is.False); var old = new RunState(kind, 5); Assert.That(old.Trait, Is.Null);
                Assert.That(old.Hero.MaxHp, Is.EqualTo(HeroDefinition.OriginalFor(kind).MaxHp), "the original run stays as it was");
                Assert.That(TextFit.WrapLimited(Game().Fonts.Get(11), Characters.Trait(kind), 280 - 24, 4), Is.EqualTo(TextFit.WrapLimited(Game().Fonts.Get(11), Characters.Trait(kind), 280 - 24, 99)), "it is read whole where she is chosen");
            }
        }
        [Test] public void ThePurseReachesTheFirstPull()
        {
            Assert.That(new Tuning().StartingGold, Is.EqualTo(Tuning.DefaultStartingGold)); Assert.That(New().Gold, Is.EqualTo((Big)Tuning.DefaultStartingGold));
            var kept = Tuning.Current.StartingGold;
            try
            {
                foreach (var (economy, saved, now) in new[] { (2, 150, Tuning.DefaultStartingGold), (2, 700, 700), (3, 240, Tuning.DefaultStartingGold), (4, 240, 240) })
                { DevSettings.Apply(new Dictionary<string, object> { ["economy"] = (double)economy, ["starting_gold"] = (double)saved }); Assert.That(Tuning.Current.StartingGold, Is.EqualTo(now), economy + ": " + saved); }
            }
            finally { Tuning.Current.StartingGold = kept; }
        }

        /// <summary>One light thing each, without draw or mana (user, 2026-12-28): her life, an element, five coins.</summary>
        [Test] public void WhatEachHeroIsBornWithIsARelicOfHers()
        {
            var foes = new[] { StrategyContentTests.Dummy("a", 1000), StrategyContentTests.Dummy("b", 1000) }; var state = New(HeroKind.Mage).CreateCombat(foes); var kinds = new[] { StatusKind.Fire, StatusKind.Water, StatusKind.Earth, StatusKind.Air };
            Assert.That(state.Enemies.Select(e => kinds.Aggregate((Big)0, (sum, k) => sum + e.Statuses[k])), Is.EqualTo(new Big[] { 2, 2 }), "the Rueda de Cerillas"); state.EndTurn(); Assert.That(state.Enemies.All(e => kinds.Aggregate((Big)0, (sum, k) => sum + e.Statuses[k]) <= 2), Is.True, "once a fight");
            var warrior = New(); warrior.ApplyCombatVictory(50, new EnemyState[0]); Assert.That(warrior.Hp, Is.EqualTo(50 + warrior.MaxHp * LegendContent.HotBlood / 100)); var rogue = New(HeroKind.Rogue); var mage = New(HeroKind.Mage); foreach (var run in new[] { rogue, mage }) run.ApplyCombatVictory(run.Hp, new EnemyState[0]);
            Assert.That(rogue.Gold - mage.Gold, Is.EqualTo((Big)LegendContent.Pickpocket)); Assert.That(mage.Hp, Is.EqualTo(mage.MaxHp));
            foreach (var kind in new[] { HeroKind.Warrior, HeroKind.Mage, HeroKind.Rogue }) { var run = New(kind); Assert.That(run.ShownRelics.Single().Parts[0].Definition.Tag, Is.EqualTo(run.Trait.Tag)); Assert.That(run.OwnedRelics, Is.Empty); }
        }

        // ------------------------------------------------------------------ relics that bring relics
        [Test] public void RelicsThatBringRelics()
        {
            var run = New(); run.AcquireRelic(LegendContent.Monthly); run.AdvanceFloor(); Assert.That(run.OwnedRelics.Count, Is.EqualTo(2)); Assert.That(run.Gifts.Single().From, Is.EqualTo("Suscripción Mensual")); Assert.That(run.NextGift(), Is.Not.Null); Assert.That(run.NextGift(), Is.Null);
            run = New(); run.AcquireRelic(LegendContent.Sword); Assert.That(run.OwnedRelics.Count, Is.EqualTo(1), "not itself"); run.AcquireRelic("anchor"); Assert.That(run.OwnedRelics.Count, Is.EqualTo(3), "every relic brings another, and that one none");
            run = New(); run.AcquireRelic(LegendContent.BoxInBox); Assert.That(run.OwnedRelics.Count, Is.EqualTo(3)); run = New(); run.AcquireRelic("anchor"); run.AcquireRelic(LegendContent.DoubleVision); Assert.That(run.OwnedRelics.Count(r => r.Definition.Tag == "anchor"), Is.EqualTo(2));
            var again = RunState.FromSave(run.CreateSave()); Assert.That(again.OwnedRelics.Select(r => r.Definition.Tag), Is.EqualTo(run.OwnedRelics.Select(r => r.Definition.Tag)));
        }
        [Test] public void BurningCardsFeedsHer()
        {
            var run = New(); run.AcquireRelic(LegendContent.Incinerator); run.AcquireRelic(LegendContent.Compost); run.AcquireRelic(LegendContent.EmptyShelf); run.GainGold(99999); Assert.That(run.EndlessPurge, Is.True); var life = run.MaxHp; var relics = run.OwnedRelics.Count; var cards = run.Deck.Count; var gone = 0;
            while (run.Deck.Count > 1) { Assert.That(run.PurgeCard(0), Is.Not.Null); gone++; } Assert.That(gone, Is.EqualTo(cards - 1)); Assert.That(run.MaxHp, Is.EqualTo(life + 3 * gone)); Assert.That(run.OwnedRelics.Count, Is.EqualTo(relics + gone / LegendContent.CompostCards)); Assert.That(run.PurgeBlockReason(), Is.Not.Empty, "one is always left");
        }
        [Test] public void TheFloorBeginsAgain()
        {
            var run = New(); var floor = run.Floor; var map = run.Map; run.EnterRoom(run.Map.AvailableNodes().First().Id); run.AcquireRelic(LegendContent.ResetKey);
            Assert.That(run.Floor, Is.EqualTo(floor)); Assert.That(run.CurrentRoomId, Is.Null); Assert.That(run.Map, Is.Not.SameAs(map)); Assert.That(run.Restarts, Is.EqualTo(1)); Assert.That(run.Map.AvailableNodes(), Is.Not.Empty);
            var back = RunState.FromSave(run.CreateSave()); Assert.That(back.Restarts, Is.EqualTo(1)); Assert.That(back.Map.AvailableNodes().Select(n => n.Kind), Is.EqualTo(run.Map.AvailableNodes().Select(n => n.Kind)));
        }

        // ------------------------------------------------------------------ families
        [Test] public void ThreeOfAFamilyAndItIsTold()
        {
            foreach (var family in LegendContent.Families)
            {
                var run = New(HeroKind.Rogue); foreach (var tag in family.Tags.Take(2)) run.AcquireRelic(tag); Assert.That(run.TakeNewForm() is RelicFamily early && early == family, Is.False, family.Name); run.AcquireRelic(family.Tags[2]); while (!run.HasForm(family.Id)) run.AcquireRelic(family.Tags[3]);
                Assert.That(run.NewForm, Is.Not.Null, family.Name); Assert.That(run.Forms, Does.Contain(family)); var fight = run.CreateCombat(new[] { Dummy() }); Assert.That(fight.Forms, Does.Contain(family)); Assert.That(fight.HeroStatuses[StatusKind.Form], Is.EqualTo((Big)run.Forms.Count()));
                var said = Tooltip.StrategyLines(fight, StatusKind.Form); Assert.That(said.Any(l => l.Contains(family.Form) && l.Contains(family.Text)), Is.True, "the badge says which one and what it does");
                var g = Game(); g.Run = run; var tip = Tooltip.Relic(g, new OwnedRelic(RunContent.RelicByTag(family.Tags[0]))); Assert.That(tip.Panels.Any(p => p.Title == family.Name), Is.True, "and so does each of its relics"); g.Run = null;
            }
        }
        [Test] public void TheNewsWaitForAQuietMomentAndAreReadOnce()
        {
            var m = new SceneManager(Game(), new MainMenuScene(Game(), false, false)); var run = New(HeroKind.Mage); m.StartRun(run); Frames(m, 90); Assert.That(m.News, Is.Null);
            run.AcquireRelic(LegendContent.BoxInBox); Frames(m, 40); Assert.That(m.News, Is.InstanceOf<RelicGiftOverlay>()); Assert.That(((RelicGiftOverlay)m.News).Gifts.Count, Is.EqualTo(2)); Assert.That(run.Gifts, Is.Empty); Assert.That(((RelicGiftOverlay)m.News).From, Does.Contain("Una Caja Dentro de Otra"));
            m.HandleEvent(new InputEvent(EventType.KeyDown, key: Key.Return)); while (m.News is NewFormOverlay) m.HandleEvent(new InputEvent(EventType.KeyDown, key: Key.Return)); Frames(m, 5); m.HandleEvent(new InputEvent(EventType.KeyDown, key: Key.Return)); Assert.That(m.News, Is.Null);
            var family = LegendContent.Family("cat"); foreach (var tag in family.Tags) if (!run.HasForm("cat") && tag != LegendContent.DeadCat) run.AcquireRelic(tag); Frames(m, 40); while (m.News is RelicGiftOverlay) { m.HandleEvent(new InputEvent(EventType.KeyDown, key: Key.Return)); Frames(m, 40); }
            Assert.That(m.News, Is.InstanceOf<NewFormOverlay>()); Assert.That(((NewFormOverlay)m.News).Family, Is.EqualTo(family)); Frames(m, 60); m.HandleEvent(new InputEvent(EventType.MouseDown, 640, 300, 1)); Assert.That(m.News, Is.Null); Frames(m, 20); Assert.That(m.News, Is.Null, "once");
        }

        // ------------------------------------------------------------------ the fire
        [Test] public void ACardBurnsFastAndWhole()
        {
            Assert.That(CardBurn.Seconds, Is.LessThanOrEqualTo(0.6f), "it used to take more than two seconds (user, 2026-12-27)");
            for (var seed = 0; seed < 8; seed++)
            {
                var fire = new CardBurn(CardWidget.Face(Game(), C("mg_embargo"), default), seed); Assert.That(fire.Left(0), Is.GreaterThan(0.97)); Assert.That(fire.Left(CardBurn.Seconds), Is.Zero); var before = 1.0;
                for (var t = 0f; t <= CardBurn.Seconds; t += 1 / 60f) { var left = fire.Left(t); Assert.That(left, Is.LessThanOrEqualTo(before)); before = left; } Assert.That(fire.Left(CardBurn.Seconds / 2), Is.InRange(0.25, 0.92), "it is seen burning");
            }
        }
        [Test] public void TheAltarBurnsItAndTheIncineratorGoesOn()
        {
            foreach (var endless in new[] { false, true })
            {
                var run = New(); if (endless) run.AcquireRelic(LegendContent.Incinerator); run.GainGold(9999); while (run.NextGift() != null) { } var altar = new PurgeScene(Game(), run); Frames(altar, 10); var cards = run.Deck.Count;
                altar.Select(0); Assert.That(altar.Confirm(), Is.True); Assert.That(altar.Burning, Is.True); Assert.That(run.Deck.Count, Is.EqualTo(cards - 1), "it is already gone"); Frames(altar, 42); Assert.That(altar.Burning, Is.False, "in less than three quarters of a second"); Assert.That(altar.Cleared, Is.Not.EqualTo(endless));
                if (!endless) continue; altar.Select(0); Assert.That(altar.Confirm(), Is.True); altar.HandleEvent(new InputEvent(EventType.MouseDown, 640, 300, 1)); Frames(altar, 2); Assert.That(altar.Burning, Is.False, "a tap ends it"); Assert.That(run.Deck.Count, Is.EqualTo(cards - 2));
            }
        }
        [Test] public void InAFightTheOneThatIsUsedUpBurnsToo()
        {
            var run = New(); var card = C("mg_embargo").WithInnate(); run.AddCard(card);
            var state = run.CreateCombat(new[] { Dummy() }); typeof(CombatState).GetProperty("Mana").SetValue(state, (Big)9); var scene = new CombatScene(Game(), state, run.OwnedRelics); Frames(scene, 90); typeof(CombatScene).GetMethod("DoPlayCard", F).Invoke(scene, new object[] { state.Hand.ToList().FindIndex(c => c.Id == card.Id), 0 });
            var leaving = (System.Collections.IEnumerable)typeof(CombatScene).GetField("leaving", F).GetValue(scene); var burnt = false; for (var i = 0; i < 120; i++) { Frames(scene, 1); foreach (var l in leaving) if (l.GetType().GetField("Fire", F).GetValue(l) != null) burnt = true; }
            Assert.That(burnt, Is.True); var any = false; foreach (var _ in leaving) any = true; Assert.That(any, Is.False, "and it is over"); Assert.That(state.ExhaustPile.Count, Is.EqualTo(1));
        }
    }
}
