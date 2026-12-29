using System;
using System.Collections.Generic;
using System.Linq;
using LastWish.Domain;
using NUnit.Framework;

namespace LastWish.Tests
{
    /// <summary>The climb of the enemies: harder than they were designed from the first floor, steeper on every floor and without an end.</summary>
    public sealed class FloorCurveTests
    {
        private static double Climb(int floor, bool life) { Big n = 1000000; return (life ? FloorCurve.Life(n, floor) : FloorCurve.Blow(n, floor)).Log10() - 6; }

        /// <summary>User, 2026-12-24: «el juego al inicio sí se siente como muy fácil los primeros pisos».</summary>
        [Test] public void TheFirstFloorsAskForMoreThanTheyWereDesignedWith()
        {
            foreach (var (floor, life, blow) in new[] { (0, 145, 130), (1, 145, 130), (2, 190, 165), (3, 280, 220), (4, 459, 300) })
            { Assert.That(EnemyCatalog.ScaleLife(100, floor), Is.EqualTo((Big)life)); Assert.That(EnemyCatalog.Scale(100, floor), Is.EqualTo((Big)blow)); }
            Assert.That(EnemyCatalog.Scale(11, 1), Is.EqualTo((Big)14), "the fraction is dropped");
        }

        [Test] public void EveryFloorIsHarderThanTheLastAndTheStepItselfGrows()
        {
            foreach (var life in new[] { true, false })
                for (var floor = 2; floor < 700; floor++)
                {
                    var step = Climb(floor, life) - Climb(floor - 1, life);
                    Assert.That(step, Is.GreaterThan(0), floor + " " + life);
                    if (floor > FloorCurve.Gentle + 1) Assert.That(step, Is.GreaterThan(Climb(floor - 1, life) - Climb(floor - 2, life)), floor + " " + life);
                }
        }

        [Test] public void LifeClimbsFasterThanTheBlows()
        {
            for (var floor = FloorCurve.Gentle + 1; floor < 200; floor++) Assert.That(Climb(floor, true), Is.GreaterThan(Climb(floor, false)), floor.ToString());
        }

        [Test] public void AVeryDeepFloorStillHasItsEnemies()
        {
            foreach (var floor in new[] { 60, 200, 600, 1500 })
            {
                var foes = new RunState(HeroKind.Mage, 3, EnemyRoster.Expanded); var enemies = EnemyCatalog.RollEncounter(new PyRandom(5), floor, "x", 0, EnemyRoster.Expanded);
                Assert.That(enemies.All(e => e.Alive && e.Hp > int.MaxValue && !e.MaxHp.IsInfinite), Is.True, "floor " + floor);
                var state = new CombatState(foes.Hero, RunContent.StarterDeck(HeroKind.Mage), 5, -1, enemies);
                state.EndTurn(); state.EndTurn(); state.EndTurn();
                Assert.That(state.Defeat, Is.True, "and they are not to be waited for: floor " + floor);
            }
        }

        [Test] public void TheGoldFollowsTheLife()
        {
            Big Reward(int floor)
            {
                var run = new RunState(HeroKind.Warrior, 9, EnemyRoster.Expanded); var foe = EnemyCatalog.Create("golem", floor, "g"); var before = run.Gold;
                run.ApplyCombatVictory(run.Hp, new[] { foe }.ToList(), 0, 0, 3, false, false); return run.Gold - before;
            }
            Assert.That(Reward(12), Is.GreaterThan(Reward(4) * 3)); Assert.That(Reward(30), Is.GreaterThan(Reward(12) * 100));
        }

        /// <summary>User, 2026-12-25: «los primeros pisos […] como que son pues fácil, inclusive con el mago». Half of the plain fights ended without a scratch and
        /// none killed anyone: they are the ones that are harder, not the elites nor the bosses, and each floor still asks for more than the one before.</summary>
        [Test] public void ThePlainFightsOfTheFirstFloorsAreHarderAndEachFloorMoreThanTheLast()
        {
            (double life, double blow) At(int floor)
            {
                var foe = new List<EnemyState> { EnemyCatalog.Create("golem", floor, "g") }; var plain = EnemyCatalog.Create("golem", floor, "p"); FloorCurve.Toughen(foe, floor); double Edge(EnemyState e) => e.Edge;
                Assert.That(foe[0].Hp, Is.EqualTo(foe[0].MaxHp)); Assert.That(foe[0].MaxHp, floor <= FloorCurve.FightLife.Length ? Is.GreaterThan(plain.MaxHp) : (NUnit.Framework.Constraints.IResolveConstraint)Is.EqualTo(plain.MaxHp));
                Big n = 1000000; return (FloorCurve.Life(n, floor).ToDouble() * (floor <= FloorCurve.FightLife.Length ? FloorCurve.FightLife[floor - 1] : 1), FloorCurve.Blow(n, floor).ToDouble() * Edge(foe[0]));
            }
            for (var floor = 2; floor < 12; floor++) { Assert.That(At(floor).life, Is.GreaterThan(At(floor - 1).life), floor.ToString()); Assert.That(At(floor).blow, Is.GreaterThan(At(floor - 1).blow), floor.ToString()); }
        }

        [Test] public void ThePlainFightsAndTheBossesAreToughenedApart()
        {
            var run = new RunState(HeroKind.Mage, 11, EnemyRoster.Expanded);
            Assert.That(run.GenerateEnemies("r").All(e => e.Edge > 1), Is.True); Assert.That(run.GenerateElite("r").All(e => e.Edge == 1), Is.True); Assert.That(run.GenerateBoss().All(e => e.MaxHp != EnemyCatalog.Create(e.Definition.Ai, 1, e.Id).MaxHp), Is.True, "with the life of a boss of its floor");
            Assert.That(new RunState(HeroKind.Mage, 11, EnemyRoster.Original).GenerateEnemies("r").All(e => e.Edge == 1), Is.True, "the original game is left as it was");
            // what is announced is what lands, in the fight and in its previews
            var foe = run.GenerateEnemies("r")[0]; foe.Intent = new EnemyIntent(IntentKind.Attack, 20); var state = new CombatState(run.Hero, RunContent.StarterDeck(HeroKind.Mage), 3, -1, new List<EnemyState> { foe });
            Assert.That(foe.HitDamage(state.HeroStatuses), Is.EqualTo((Big)(int)Math.Round(20 * foe.Edge))); var hp = state.Hp; var said = foe.HitDamage(state.HeroStatuses);
            Assert.That(state.Clone().Enemies[0].HitDamage(state.HeroStatuses), Is.EqualTo(said)); state.EndTurn(); Assert.That(hp - state.Hp, Is.EqualTo(said));
        }
    }
}
