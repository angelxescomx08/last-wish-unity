using System;
using System.Collections.Generic;
using System.Linq;
using LastWish.Domain;
using LastWish.Presentation;
using NUnit.Framework;
using static LastWish.Tests.Floor1Kit;

namespace LastWish.Tests
{
    /// <summary>The travelling fair (user, 2026-12-28): the rule of each of its ten enemies. Their sheets, their tooltips and their fights on the screen are checked with the horde's.</summary>
    public sealed class FairEnemyTests
    {
        [SetUp] public void ResetTuning() => Tuning.Reset();
        [TearDown] public void RestoreTuning() => Tuning.Reset();

        private static EnemyState Foe(string ai, int floor = 1) => EnemyCatalog.Create(ai, floor, ai);
        private static CardDefinition Skill(int block = 0) => new CardDefinition("skill", "Maña", 0, 0, block);
        private static List<CardDefinition> Deck(params CardDefinition[] cards) => Enumerable.Range(0, 30).Select(i => cards[i % cards.Length].Copy()).ToList();
        private static CombatState Against(EnemyState foe, params CardDefinition[] cards) => Fight(new[] { foe }, Deck(cards.Length > 0 ? cards : new[] { Skill() }));
        private static PlayResult Play(CombatState s, string id) { var i = IndexOf(s, id); Assert.That(i, Is.GreaterThanOrEqualTo(0), id); Assert.That(s.Play(i, s.SelectedEnemy).Success, Is.True, id); return s.LastPlay; }
        private static void Until(CombatState s, string intent, int most = 12) { for (var i = 0; i < most && s.Enemies[0].Intent.Id != intent; i++) s.EndTurn(); Assert.That(s.Enemies[0].Intent.Id, Is.EqualTo(intent)); }
        private sealed class Purse : IGoldPurse
        {
            public Big Gold { get; private set; }
            public bool Spend(Big amount) { if (amount < 0 || amount > Gold) return false; Gold -= amount; return true; }
            public Big GainGold(Big amount) { Gold += amount; return 0; }
        }

        [Test] public void ThePlantIsAStoneUntilItOpens()
        {
            var foe = Foe("planta"); var s = Fight(new[] { foe }, Deck(Hit(6)), false); Assert.That((foe.Statuses[StatusKind.Shut], foe.Intent.Id), Is.EqualTo((Big.One, "unfurl")));
            var hp = foe.Hp; Play(s, "hit"); Assert.That(hp - foe.Hp, Is.EqualTo((Big)5)); s.EndTurn(); Assert.That((foe.Statuses[StatusKind.Shut], foe.Statuses[StatusKind.Gaping], foe.Intent.Id), Is.EqualTo((Big.Zero, Big.One, "chomp")));
            hp = foe.Hp; Play(s, "hit"); Assert.That(hp - foe.Hp, Is.EqualTo((Big)20)); hp = foe.Hp; s.EndTurn(); Assert.That(foe.Hp, Is.GreaterThan(hp), "it feeds"); Assert.That((foe.Statuses[StatusKind.Shut], foe.Intent.Id), Is.EqualTo((Big.One, "unfurl")));
        }

        [Test] public void ThreeOfAKindInARowIsAPrizeAndTheNextOneAsksForOneMore()
        {
            var foe = Foe("tragaperras"); var s = Fight(new[] { foe }, Deck(Hit(1), Hit(1), Skill()), false); var purse = new Purse(); s.UsePurse(purse); Assert.That(foe.Statuses[StatusKind.Reels], Is.EqualTo((Big)3));
            Play(s, "hit"); Play(s, "skill"); Assert.That(foe.Statuses[StatusKind.Reels], Is.EqualTo((Big)2), "another kind starts again"); Assert.That(purse.Gold, Is.EqualTo(Big.Zero));
            foe = Foe("tragaperras"); s = Against(foe, Hit(1)); s.UsePurse(purse = new Purse()); Play(s, "hit"); Play(s, "hit"); Assert.That((foe.Statuses[StatusKind.Reels], foe.Intent.Id), Is.EqualTo((Big.One, "cherries")));
            var r = Play(s, "hit"); Assert.That(r.Prizes[foe.Id], Is.EqualTo(EnemyCatalog.ScaleLife(FairRules.PrizeGold, 1))); Assert.That(purse.Gold, Is.EqualTo(r.Prizes[foe.Id])); Assert.That((foe.Intent.Kind, foe.Statuses[StatusKind.Reels]), Is.EqualTo((IntentKind.Stun, (Big)4)));
            var hp = s.Hp; s.EndTurn(); Assert.That(s.Hp, Is.EqualTo(hp)); Assert.That(foe.Statuses[StatusKind.Reels], Is.EqualTo((Big)4)); for (var i = 0; i < 3; i++) Play(s, "hit"); Assert.That(foe.Intent.Kind, Is.Not.EqualTo(IntentKind.Stun), "now it asks for four");
        }

        [Test] public void TheCrabKeepsItsBlockAndIsLostWithoutIt()
        {
            var foe = Foe("cangrejo", 2); var s = Against(foe, Hit(1), Hit(60, "axe")); var block = foe.Block; Assert.That(block, Is.EqualTo(EnemyCatalog.ScaleLife(12, 2)));
            Play(s, "hit"); Assert.That((foe.Block, foe.Intent.Id), Is.EqualTo((block - 5, "dig_in"))); s.EndTurn(); Assert.That(foe.Block, Is.GreaterThan(block), "nothing is lost between turns");
            Play(s, "axe"); Assert.That((foe.Block, foe.Intent.Kind), Is.EqualTo((Big.Zero, IntentKind.Stun))); var hp = s.Hp; s.EndTurn(); Assert.That((s.Hp, foe.Intent.Id), Is.EqualTo((hp, "snip_snap")));
        }

        [Test] public void TheJackGuardsAfterEveryAttackAndLowersItWithAnythingElse()
        {
            var foe = Foe("sota", 2); var s = Against(foe, Hit(6), Skill()); var hp = foe.Hp; Play(s, "hit"); Assert.That((hp - foe.Hp, foe.Statuses[StatusKind.OnGuard]), Is.EqualTo(((Big)10, Big.One)));
            hp = foe.Hp; Play(s, "hit"); Assert.That(hp - foe.Hp, Is.EqualTo((Big)5)); Play(s, "skill"); Assert.That(foe.Statuses[StatusKind.OnGuard], Is.EqualTo(Big.Zero)); hp = foe.Hp; Play(s, "hit"); Assert.That(hp - foe.Hp, Is.EqualTo((Big)10));
            s.EndTurn(); Assert.That(foe.Statuses[StatusKind.OnGuard], Is.EqualTo(Big.Zero), "a new turn, a new assault");
        }

        [Test] public void OneHeadLessIsAngrier()
        {
            var foe = Foe("ettin", 2); var s = Against(foe, Hit(1)); var first = s.EnemyLog; s.EndTurn(); Assert.That((s.EnemyLog[0].Hits.Count, foe.Block > 0), Is.EqualTo((1, true)), "one strikes while the other covers");
            foe.LoseHp(foe.MaxHp * 3 / 5); Until(s, "one_less"); var str = foe.Statuses[StatusKind.Strength]; s.EndTurn(); Assert.That(foe.Statuses[StatusKind.Strength] - str, Is.EqualTo(EnemyCatalog.Grow(3, 2)));
            Assert.That(foe.Intent.Id, Is.EqualTo("grief_club")); s.EndTurn(); Assert.That(foe.Intent.Id, Is.EqualTo("grief_flail"));
        }

        [Test] public void TheBoxHidesWhatItWillDoUntilABlowOpensIt()
        {
            var foe = Foe("caja", 3); var s = Against(foe, Hit(1), Skill()); Assert.That(foe.HidesIntent, Is.True); Assert.That((foe.SeenIntent.Kind, foe.SeenIntent.Id), Is.EqualTo((IntentKind.Unknown, "hidden")));
            Play(s, "skill"); Assert.That(foe.HidesIntent, Is.True); Play(s, "hit"); Assert.That((foe.HidesIntent, foe.SeenIntent), Is.EqualTo((false, foe.Intent))); s.EndTurn(); Assert.That(foe.HidesIntent, Is.True, "it closes again");
            var game = HordeEnemyTests.Game(); Assert.That(string.Join(" ", Tooltip.Intent(game, foe, 5, s).Lines), Does.Contain("golpe").And.Not.Contain("Te atacará"));
        }

        [Test] public void TheBladeFallsTwiceAsHardOnABareNeck()
        {
            var foe = Foe("guillotina", 3); var s = Against(foe, Skill(3)); var bare = foe.Intent.Value; Assert.That(foe.Intent.Id, Is.EqualTo("drop_blade")); Play(s, "skill"); Assert.That(foe.Intent.Value * 2, Is.EqualTo(bare));
            var other = Foe("guillotina", 3); s = Fight(new[] { other }, Deck(Skill()), false); Assert.That(other.Intent.Value, Is.EqualTo(bare)); s.EndTurn(); Assert.That(s.EnemyLog[0].Hits[0], Is.EqualTo(bare));
        }

        [Test] public void TheRiddleIsAnsweredWithExactlyThoseCards()
        {
            var foe = Foe("esfinge", 3); var s = Against(foe, Skill()); Assert.That(foe.Statuses[StatusKind.Riddle], Is.EqualTo((Big)3)); for (var i = 0; i < 2; i++) Play(s, "skill"); Assert.That(foe.Intent.Id, Is.EqualTo("lion_paw"));
            Play(s, "skill"); Assert.That(foe.Intent.Kind, Is.EqualTo(IntentKind.Stun)); Play(s, "skill"); Assert.That(foe.Intent.Id, Is.EqualTo("lion_paw"), "one too many");
            s.EndTurn(); Assert.That((s.EnemyLog[0].RiddleStrength, foe.Statuses[StatusKind.Strength]), Is.EqualTo((EnemyCatalog.Grow(2, 3), EnemyCatalog.Grow(2, 3)))); var asked = foe.Statuses[StatusKind.Riddle].Count(9); Assert.That(asked, Is.InRange(2, 5).And.Not.EqualTo(3), "another riddle");
            for (var i = 0; i < asked; i++) Play(s, "skill"); var hp = s.Hp; var str = foe.Statuses[StatusKind.Strength]; s.EndTurn(); Assert.That((s.Hp, foe.Statuses[StatusKind.Strength], s.EnemyLog[0].Stunned), Is.EqualTo((hp, str, true)));
            Assert.That(foe.Intent.Kind, Is.Not.EqualTo(IntentKind.Stun));
        }

        [Test] public void EveryFourthCardIsABeat()
        {
            var foe = Foe("corazon", 5); var s = Fight(new[] { foe }, Deck(Skill()), false); for (var i = 0; i < 3; i++) Assert.That(Play(s, "skill").HeroHits, Is.Empty); Assert.That(foe.Statuses[StatusKind.Beat], Is.EqualTo(Big.One)); var hp = s.Hp;
            var r = Play(s, "skill"); Assert.That((r.HeroHits.Count, r.HeroHits[0].kind, foe.Statuses[StatusKind.Beat]), Is.EqualTo((1, "beat", (Big)4))); Assert.That(hp - s.Hp, Is.EqualTo(EnemyCatalog.Scale(FairRules.BeatDamage, 5)));
        }

        [Test] public void TheEchoGivesBackHalfOfTheHeaviestBlowUpToAPoint()
        {
            var foe = Foe("eco", 5); var s = Against(foe, Hit(1), Hit(40, "axe"), Hit(5000, "huge")); var least = foe.Intent.Value; Play(s, "hit"); Assert.That(foe.Intent.Value, Is.EqualTo(least));
            foe = Foe("eco", 5); foe.LoseHp(0); var most = EnemyCatalog.Scale(FairRules.EchoMost, 5); s = Against(foe, Hit(most.Count(1000) - 4, "axe")); Play(s, "axe"); Assert.That(foe.Intent.Value, Is.EqualTo(Num.Max(least, most / 2)));
            Assert.That(foe.Intent.Value, Is.LessThanOrEqualTo(most));
        }
    }
}
