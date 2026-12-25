using System;
using System.Collections.Generic;
using System.Linq;
using System.Reflection;
using LastWish.Domain;
using LastWish.Presentation;
using NUnit.Framework;

namespace LastWish.Tests
{
    /// <summary>Every amount of the game may become monstrous (user rule 2026-12-24): the rules, the saves and the screen follow it.</summary>
    public sealed class HugeNumbersTests
    {
        private const BindingFlags F = BindingFlags.Instance | BindingFlags.NonPublic | BindingFlags.Public;
        private static readonly Big Monster = Pow(40), Titan = Pow(500);
        private static Big Pow(int n) { Assert.That(Big.TryParse("1e" + n, out var b), Is.True); return b; }
        private static GameContext game;
        private static GameContext Game()
        {
            if (game != null) return game;
            var render = new NullRender(); var art = new Art(render, new FileAssets()); art.LoadCore();
            return game = new GameContext(new Canvas(render), art, new SoundPlayer(null), new Preferences(), null) { Data = new GameData(new FileAssets()) };
        }
        private static void Set(object target, string name, Big value) => target.GetType().GetProperty(name, F).SetValue(target, value);
        private static CardDefinition Card(string id) => RunContent.Cards.Single(c => c.Id == id);
        private static CardDefinition Hit(Big damage, int cost = 0) => new CardDefinition("hit", "Golpe", cost, damage, 0, effects: new[] { new EffectLayer(EffectCondition.Always, damage) });
        private static CardDefinition Guard(Big block) => new CardDefinition("guard", "Guardia", 0, 0, block, effects: new[] { new EffectLayer(EffectCondition.Always, 0, block) });
        private static EnemyState Foe(Big hp, Big blow)
        { var e = new EnemyState("foe", new EnemyDefinition("fixture", "Objetivo", "wraith", 100), 1, hp); typeof(EnemyState).GetProperty("Intent").SetValue(e, new EnemyIntent(IntentKind.Attack, blow, 1, "Golpe")); return e; }
        private static CombatState Fight(HeroKind hero, IEnumerable<CardDefinition> cards, EnemyState foe, params string[] relics) =>
            new CombatState(HeroDefinition.OriginalFor(hero), cards.Select(c => c.WithInnate()).Concat(Enumerable.Range(0, 12).Select(i => new CardDefinition("filler", "Carta", 0, 0, 0))), 5, -1, new[] { foe },
                relics: relics.Select(t => new OwnedRelic(RunContent.Relics.Single(r => r.Tag == t))));
        private static void Play(CombatState s, string id) { var i = s.Hand.ToList().FindIndex(c => c.Id == id); Assert.That(i, Is.GreaterThanOrEqualTo(0), id); Assert.That(s.Play(i, 0).Success, Is.True, id); }

        [Test] public void BlowsBlockAndLifeGoFarBeyondAnInteger()
        {
            var foe = Foe(Monster * 3, Monster); var state = Fight(HeroKind.Warrior, new[] { Hit(Monster), Guard(Monster * 2) }, foe);
            Play(state, "hit"); Assert.That(foe.Hp == Monster * 2, Is.True, foe.Hp.ToString());
            Play(state, "guard"); Assert.That(state.Block == Monster * 2, Is.True); var hp = state.Hp; state.EndTurn();
            Assert.That(state.Hp, Is.EqualTo(hp), "the block stops a blow of 10^40");
        }

        [Test] public void StrengthManaAndStatusesHaveNoCeiling()
        {
            var foe = Foe(Titan, 0); var state = Fight(HeroKind.Warrior, new[] { Hit(5) }, foe);
            state.CarryStrength(Monster); Assert.That(state.Strength == Monster, Is.True);
            Play(state, "hit"); Assert.That(Titan - foe.Hp, Is.EqualTo(0), "10^40 is nothing to 10^500"); Assert.That(state.LastHit >= Monster, Is.True);
            foe.Statuses.Add(StatusKind.Poison, Titan * 2); state.EndTurn(); Assert.That(state.Victory, Is.True, "and poison is not cut either");
            var rich = Fight(HeroKind.Mage, new[] { Card("mg_fiado") }, Foe(100, 0)); Set(rich, "Mana", Monster); Play(rich, "mg_fiado"); Assert.That(rich.Mana >= Monster, Is.True);
        }

        [Test] public void DoublingAgainAndAgainNeverStops()
        {
            var foe = Foe(Titan, 0); foe.Statuses.Add(StatusKind.Poison, 7);
            var state = Fight(HeroKind.Rogue, new CardDefinition[0], foe); var storm = Card("ep_tormenta_veneno");
            for (var i = 0; i < 200; i++) { ((List<CardDefinition>)typeof(CombatState).GetField("hand", F).GetValue(state)).Add(storm); Set(state, "Mana", 9); Play(state, storm.Id); }
            Assert.That(foe.Statuses[StatusKind.Poison].Log10(), Is.GreaterThan(60), "2^200 and still exact in its first digits");
            Assert.That(PowerText.Multiplier(500).Log10(), Is.GreaterThan(150));
        }

        [Test] public void AHundredThousandSoldiersStrikeInOneBreath()
        {
            var foe = Foe(Monster, 0); var state = Fight(HeroKind.Warrior, new CardDefinition[0], foe); state.CarrySoldiers(Pow(30));
            state.EndTurn(); Assert.That(state.Soldiers == Pow(30), Is.True); Assert.That(state.Finished || foe.Hp <= Monster, Is.True);
            Assert.That((Monster - foe.Hp).Log10(), Is.EqualTo(Math.Log10(2) + 30).Within(0.2), "each one for 2");
        }

        [Test] public void GoldPricesAndLifeGrowTogetherInARun()
        {
            var run = new RunState(HeroKind.Warrior, 11, EnemyRoster.Expanded); run.GainGold(Titan);
            Assert.That(run.Gold == Titan, Is.True); Assert.That(run.Spend(Titan * 2), Is.False); Assert.That(run.Spend(Titan / 2), Is.True); Assert.That(run.Gold.Log10(), Is.EqualTo(499.699).Within(0.01));
            run.AcquireRelic("piggy_bank"); Set(run, "Gold", 1000000000000L);
            Assert.That(run.Gold / 10 * run.RelicEffect("piggy_bank"), Is.EqualTo(100000000000L), "the Hucha follows the purse");
        }

        [Test] public void ACheckpointKeepsMonstrousAmounts()
        {
            var run = new RunState(HeroKind.Mage, 12, EnemyRoster.Expanded); Set(run, "Gold", Titan); Set(run, "BonusMaxHp", Monster); Set(run, "Hp", Monster);
            run.AddCard(Hit(Big.PowerOfTwo(900)));
            var back = RunState.FromSave(run.CreateSave());
            Assert.That(back.Gold == Titan, Is.True); Assert.That(back.MaxHp == run.MaxHp, Is.True); Assert.That(back.Hp == run.Hp, Is.True);
            var old = run.CreateSave(); old.bigGold = old.bigHp = old.bigBonusHp = old.bigInterest = old.bigLastInterest = old.bigStrength = old.bigSoldiers = null; old.gold = 321; old.hp = 40; old.bonusHp = 5;
            var older = RunState.FromSave(old); Assert.That((older.Gold, older.Hp), Is.EqualTo(((Big)321, (Big)40)), "a checkpoint from before still opens");
        }

        [Test] public void EnemiesSplitAndHealWithMonstrousLife()
        {
            var foe = Foe(Titan, 0); foe.LoseHp(Titan / 2); Assert.That(foe.Alive, Is.True); Assert.That(Big.Share(foe.Hp, foe.MaxHp), Is.EqualTo(0.5).Within(1e-6));
            foe.LoseHp(Titan); Assert.That(foe.Alive, Is.False); Assert.That(foe.Hp, Is.EqualTo(0));
        }

        // ------------------------------------------------------------ on the screen
        public static IEnumerable<string> Sizes => new[] { "7", "999", "1234", "99999", "1234567", "999999999999999", "1.23e45", "9.99e308", "1.23e123456", "Infinity" };

        [TestCaseSource(nameof(Sizes))] public void NumbersFitTheirPlaces(string size)
        {
            Assert.That(Big.TryParse(size, out var n), Is.True); var f = Game().Fonts;
            Assert.That(Txt.OutlinedSize(f.Get(11), Numbers.Pair(n, n)).w, Is.LessThanOrEqualTo(EntityWidget.EnemyW), "life bar: " + Numbers.Pair(n, n));
            Assert.That(f.Get(13).Width(Numbers.Tiny(n)), Is.LessThanOrEqualTo(EntityWidget.StatusStep + (n.IsHuge ? 18 : 2)), "status: " + Numbers.Tiny(n));
            Assert.That(f.Get(13).Width(Numbers.Badge(n)), Is.LessThanOrEqualTo(62), "block: " + Numbers.Badge(n));
            Assert.That(f.Get(21).Width(Numbers.Badge(n)), Is.LessThanOrEqualTo(EntityWidget.EnemyW), "intent: " + Numbers.Badge(n));
            Assert.That(f.Get(26).Width(Numbers.FormatGold(n)), Is.LessThanOrEqualTo(190), "gold: " + Numbers.FormatGold(n));
        }

        [TestCaseSource(nameof(Sizes))] public void TheWholeCombatScreenDrawsThem(string size)
        {
            Assert.That(Big.TryParse(size, out var n), Is.True); var g = Game();
            var foe = Foe(n * 3, n); foe.Statuses.Add(StatusKind.Poison, n); foe.Statuses.Add(StatusKind.Strength, n);
            var state = Fight(HeroKind.Warrior, new[] { Hit(n), Guard(n), Card("wr_soltar_el_golpe"), Card("wr_llamar_a_filas") }, foe);
            state.CarryStrength(n); state.CarrySoldiers(n); Set(state, "Mana", n); Set(state, "Block", n);
            var scene = new CombatScene(g, state, new OwnedRelic[0]);
            void Frames(int k) { for (var i = 0; i < k; i++) { scene.Update(1f / 30f); g.Canvas.BeginFrame(); scene.Draw(g.Canvas); g.Canvas.EndFrame(); } }
            Frames(20); state.EndTurn(); Frames(20);
            Assert.That(Tooltip.Player(g, state, n, 1).Lines.Count, Is.GreaterThan(0)); Assert.That(Tooltip.PlayerQuick(g, state, n).Lines.Count, Is.GreaterThan(0)); Assert.That(Tooltip.EnemyQuick(g, foe, n).Lines.Count, Is.GreaterThan(0));
        }

        [Test] public void TheGoldCountsUpToAnyAmount()
        {
            var hud = new GoldHud(Game().Art); hud.Sync(100); hud.Update(0.05f, Monster); Assert.That(hud.Counting, Is.True); Assert.That(hud.Shown < Monster, Is.True); Assert.That(hud.Shown >= 100, Is.True);
            for (var i = 0; i < 40; i++) hud.Update(0.05f, Monster); Assert.That(hud.Counting, Is.False); Assert.That(hud.Shown == Monster, Is.True);
            hud.Update(0.05f, 3); for (var i = 0; i < 40; i++) hud.Update(0.05f, 3); Assert.That(hud.Shown, Is.EqualTo(3));
        }
    }
}
