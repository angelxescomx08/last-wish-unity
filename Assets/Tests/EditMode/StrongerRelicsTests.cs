using System.Linq;
using LastWish.Domain;
using NUnit.Framework;
using static LastWish.Tests.StrategyContentTests;

namespace LastWish.Tests
{
    /// <summary>What the relics do since 2026-12-24, when every rarity was made worth its place (docs/port-status.md): the common ones are
    /// felt from the first fight and the legendary ones decide runs.</summary>
    public sealed class StrongerRelicsTests
    {
        private static CombatState Bare(HeroKind hero, string relic, int hp = -1, params EnemyState[] foes) => Fight(hero, new[] { Filler("hit", 0, 10), Filler("wall", 0, 0, 10) }, With(relic), hp, foes.Length == 0 ? new[] { Dummy() } : foes);

        [Test] public void TheCommonOnesAreFeltFromTheFirstFight()
        {
            Assert.That(Bare(HeroKind.Warrior, "war_bracer").Block, Is.EqualTo(20)); Assert.That(Bare(HeroKind.Warrior, "scar").Strength, Is.EqualTo(2)); Assert.That(Bare(HeroKind.Warrior, "recruit_drum").Soldiers, Is.EqualTo(2));
            Assert.That(Bare(HeroKind.Warrior, "votive_candle").Target.Statuses[StatusKind.Weak], Is.EqualTo(3)); Assert.That(Bare(HeroKind.Rogue, "folding_knife").Target.Statuses[StatusKind.Marked], Is.EqualTo(9));
            Assert.That(Bare(HeroKind.Warrior, "antidote", 50).Hp, Is.EqualTo(54));
            var stone = Deck(HeroKind.Warrior, new[] { Filler("hit", 1, 10), Filler("hit", 1, 10) }, With("whetstone")); Play(stone, "hit"); Assert.That(1000 - stone.EnemyHp, Is.EqualTo(10 + 4 + 22)); Play(stone, "hit"); Assert.That(1000 - stone.EnemyHp, Is.EqualTo(36 + 14), "only the first");
            var foes = new[] { Dummy("a"), Dummy("b") }; Bare(HeroKind.Mage, "willow_wand", -1, foes); Assert.That(foes.Select(f => f.Statuses[StatusKind.Water]), Is.EqualTo(new Big[] { 3, 3 }), "all of them");
            var run = new RunState(HeroKind.Warrior, 7, EnemyRoster.Expanded); var hp = run.MaxHp; foreach (var tag in new[] { "vitality_amulet", "wild_fruit", "iron_heart" }) run.AcquireRelic(tag); Assert.That(run.MaxHp, Is.EqualTo(hp + 20 + 15 + 35));
        }

        [Test] public void ABagOfDaggersNeverCostsACard()
        {
            var plain = Deck(HeroKind.Rogue, Enumerable.Range(0, 12).Select(i => Filler("c" + i)).ToArray()); var bag = Deck(HeroKind.Rogue, Enumerable.Range(0, 12).Select(i => Filler("c" + i)).ToArray(), With("dagger_pouch"));
            for (var turn = 0; turn < 2; turn++) { Assert.That(bag.Hand.Count, Is.EqualTo(plain.Hand.Count), "a Daga Oculta is thrown and another card takes its place"); bag.EndTurn(); plain.EndTurn(); }
            Assert.That(1000 - bag.EnemyHp, Is.EqualTo(4 * CombatState.DaggerDamage), "the four of them");
        }

        [Test] public void WhatHappenedOnceAFightHappensEveryTurn()
        {
            var clock = Fight(HeroKind.Warrior, new[] { Filler("cost", 3), Filler("cost", 3), Filler("cost", 3) }, With("broken_clock")); Play(clock, "cost"); Assert.That(clock.Mana, Is.EqualTo(3)); Play(clock, "cost"); Assert.That(clock.Mana, Is.EqualTo(0), "once a turn"); clock.EndTurn();
            if (IndexOf(clock, "cost") >= 0) { Play(clock, "cost"); Assert.That(clock.Mana, Is.EqualTo(3)); }
            var lens = Fight(HeroKind.Mage, new[] { Element(ElementKind.Fire), Element(ElementKind.Water) }, With("prismatic_lens")); for (var turn = 0; turn < 2; turn++) { var before = lens.EnemyHp; lens.Target.Statuses.Remove(StatusKind.Fire); lens.Target.Statuses.Remove(StatusKind.Water); lens.ApplyElement(0, ElementKind.Fire, 2); lens.ApplyElement(0, ElementKind.Water, 2); Assert.That(before - lens.EnemyHp, Is.EqualTo(2 * 8), "turn " + turn); lens.EndTurn(); }
            var doll = Fight(HeroKind.Warrior, new CardDefinition[0], With("rag_doll"), -1, Dummy(intent: new EnemyIntent(IntentKind.Debuff, debuffs: new[] { new StatusAmount(StatusKind.Weak, 2) }))); for (var turn = 0; turn < 2; turn++) { Plan(doll.Target, new EnemyIntent(IntentKind.Debuff, debuffs: new[] { new StatusAmount(StatusKind.Weak, 2) }, id: "rust")); doll.EndTurn(); Assert.That(doll.HeroStatuses[StatusKind.Weak], Is.EqualTo(0)); }
        }

        [Test] public void TheLegendaryOnesGrowWithoutEnd()
        {
            var heart = Bare(HeroKind.Warrior, "racing_heart"); Set(heart, "Strength", 10); heart.EndTurn(); Assert.That(heart.Strength, Is.EqualTo(15)); heart.EndTurn(); Assert.That(heart.Strength, Is.EqualTo(22));
            var weak = Bare(HeroKind.Warrior, "racing_heart"); weak.EndTurn(); Assert.That(weak.Strength, Is.EqualTo(1), "at least one");
            var titan = Bare(HeroKind.Warrior, "titan_heart", 98); titan.EndTurn(); Assert.That((titan.Hp, titan.Block), Is.EqualTo(((Big)100, (Big)4)), "2 to heal and 2 left over, twice");
            var pact = Bare(HeroKind.Warrior, "cursed_contract"); Assert.That(pact.ManaMaximum, Is.EqualTo(5)); Assert.That(pact.WoundCount, Is.EqualTo(1));
            var rust = Bare(HeroKind.Warrior, "panacea"); Plan(rust.Target, new EnemyIntent(IntentKind.Debuff, debuffs: new[] { new StatusAmount(StatusKind.Weak, 2) }, id: "rust")); rust.EndTurn(); Assert.That(rust.HeroStatuses[StatusKind.Weak], Is.EqualTo(0)); Assert.That(rust.Strength, Is.EqualTo(2));
            var d20 = Bare(HeroKind.Warrior, "d20"); Assert.That(d20.Hand.Count(c => c.Chroma == ChromaKind.Golden), Is.EqualTo(3));
            var oath = Fight(HeroKind.Warrior, new[] { Card("wr_herida_abierta"), Card("wr_herida_abierta") }, With("oath_dagger")); Play(oath, "wr_herida_abierta"); Play(oath, "wr_herida_abierta"); Assert.That(1000 - oath.EnemyHp, Is.EqualTo(2 * 2 * 5), "every time");
        }

        [Test] public void TheSpectralShieldComesBackAfterEveryFight()
        {
            var run = new RunState(HeroKind.Warrior, 7, EnemyRoster.Expanded); run.AcquireRelic("spectral_shield"); var shield = run.OwnedRelics.Single(r => r.Definition.Tag == "spectral_shield");
            var state = run.CreateCombat(new[] { Dummy(intent: Hit(5000)) }); state.EndTurn(); Assert.That(state.Hp, Is.EqualTo(state.Hero.MaxHp / 2)); Assert.That(shield.Active, Is.False); run.AfterCombat(state); Assert.That(shield.Active, Is.True);
        }

        [Test] public void TheWatchTheCopiesAndThePhoenixPayEveryTime()
        {
            var watch = Fight(HeroKind.Rogue, new[] { Filler("dear", 3), Filler("a"), Filler("a"), Filler("a"), Filler("a") }, With("stolen_watch")); for (var i = 0; i < 4; i++) Play(watch, "a"); Assert.That(watch.CardCost(watch.Hand.Single(c => c.Id == "dear")), Is.EqualTo(0));
            var press = Fight(HeroKind.Rogue, new[] { Filler("a"), Card(StrategyContent.CheapCopy), Card(StrategyContent.CheapCopy) }, With("pocket_press")); Play(press, "a"); Play(press, StrategyContent.CheapCopy); Play(press, StrategyContent.CheapCopy); Play(press, "a"); Play(press, "a"); Assert.That(press.ExhaustPile, Is.Empty);
            var phoenix = Fight(HeroKind.Mage, new[] { Card("m_primer_deseo") }, With("paper_phoenix")); Play(phoenix, "m_primer_deseo"); Assert.That(IndexOf(phoenix, "m_primer_deseo"), Is.GreaterThanOrEqualTo(0));
            var turn = Fight(HeroKind.Mage, new[] { Card("m_turno_robado") }, With("paper_phoenix")); Play(turn, "m_turno_robado"); Assert.That(IndexOf(turn, "m_turno_robado"), Is.EqualTo(-1), "a stolen turn is stolen once");
        }

        [Test] public void TheEpicAndLegendaryOnesChangeTheFight()
        {
            var iron = Fight(HeroKind.Warrior, new[] { Filler("wall", 0, 0, 10), Filler("hit", 0, 5), Filler("hit", 0, 5) }, With("molten_iron")); Play(iron, "wall"); var block = iron.Block; for (var i = 0; i < 2; i++) { var before = iron.EnemyHp; Play(iron, "hit"); Assert.That(before - iron.EnemyHp, Is.EqualTo(5 + 4 + block), "every attack carries the block"); }
            var banner = Deck(HeroKind.Warrior, Enumerable.Range(0, 5).Select(i => Filler("wall", 0, 0, 30)).ToArray(), With("legion_banner"), Dummy(intent: Hit(20))); banner.EndTurn(); Assert.That(banner.Strength, Is.EqualTo(0), "she was open"); Plan(banner.Target, Hit(20)); Play(banner, "wall"); banner.EndTurn(); Assert.That(banner.Strength, Is.EqualTo(3));
            var phoenix = Bare(HeroKind.Warrior, "phoenix_feather", 60); Assert.That(phoenix.Hp, Is.EqualTo(85));
            var breath = Bare(HeroKind.Warrior, "last_breath", 60, Dummy(intent: Hit(20))); breath.EndTurn(); Assert.That(breath.Hp, Is.EqualTo(40)); Assert.That(Bare(HeroKind.Warrior, "last_breath", 60).Block, Is.EqualTo(0));
            var spear = Fight(HeroKind.Rogue, new[] { Filler("hit", 0, 5) }, With("breach_spear")); spear.Target.GainBlock(50); Play(spear, "hit"); Assert.That((1000 - spear.EnemyHp, spear.Target.Block), Is.EqualTo(((Big)17, (Big)50)), "past the block, and 6 more");
            var candle = Deck(HeroKind.Warrior, Enumerable.Range(0, 12).Select(i => Filler("c" + i)).ToArray(), With("upside_candle")); candle.EndTurn(); Assert.That(candle.Hand.Count, Is.EqualTo(10), "the 5 she kept, the 5 of the turn and 1 more, up to the size of the hand");
            var boots = Deck(HeroKind.Warrior, Enumerable.Range(0, 12).Select(i => Filler("c" + i)).ToArray(), With("silent_boots")); Assert.That((boots.Mana, boots.Hand.Count), Is.EqualTo(((Big)5, 8)));
            var ice = Fight(HeroKind.Mage, new[] { Filler("hit", 0, 5) }, With("frost_crystal")); ice.ApplyElement(0, ElementKind.Water, 1); ice.ApplyElement(0, ElementKind.Air, 1); var hp = ice.EnemyHp; Play(ice, "hit"); Assert.That((hp - ice.EnemyHp).Count() % 2, Is.EqualTo(0), "twice as much");
        }
    }
}
