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
            foreach (var (floor, life, blow) in new[] { (0, 135, 125), (1, 135, 125), (2, 160, 150), (3, 190, 175), (4, 229, 210) })
            { Assert.That(EnemyCatalog.ScaleLife(100, floor), Is.EqualTo((Big)life)); Assert.That(EnemyCatalog.Scale(100, floor), Is.EqualTo((Big)blow)); }
            Assert.That(EnemyCatalog.Scale(11, 1), Is.EqualTo((Big)13), "the fraction is dropped");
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
    }
}
