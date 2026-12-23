using System.Collections;
using System.Collections.Generic;
using System.Linq;
using LastWish.Domain;
using LastWish.Presentation;
using NUnit.Framework;
using UnityEngine.TestTools;

using Key = LastWish.Presentation.Key;

namespace LastWish.Tests
{
    /// <summary>La Forja en Llamas (floor 4) on screen in Unity: every new enemy, group and boss fight with its sheet, summoners at the cap,
    /// and captures in TestResults/ for visual review.</summary>
    public sealed class Floor4EnemyTests
    {
        private static CombatScene scene;

        private static IEnumerator Fight(List<EnemyState> enemies, bool boss, string capture, int turns, bool captureEnd = false)
        {
            var manager = GameDriver.Manager;
            var run = new RunState(HeroKind.Rogue, 42, EnemyRoster.Expanded);
            manager.StartRun(run);
            var state = run.CreateCombat(enemies);
            state.Invincible = true;
            scene = new CombatScene(GameDriver.Game.Context, state, run.OwnedRelics, boss);
            manager.Push(scene);
            yield return GameDriver.Seconds(1.2f);
            foreach (var enemy in state.Enemies)
            {
                var sheet = GameDriver.Game.Context.Art.SheetForEnemy(enemy.Definition.Name);
                Assert.That(sheet, Is.Not.Null, enemy.Definition.Name + " must have its own animated sheet");
                Assert.That(EnemyAnimator.Styles.ContainsKey(sheet.Id), Is.True, sheet.Id + " needs a particle style");
                Assert.That(sheet.IsBoss, Is.EqualTo(EnemyField.IsLarge(enemy.Definition)), enemy.Definition.Name + " size");
            }
            Assert.That(scene.EnemyAnimators.Count, Is.EqualTo(state.Enemies.Count));
            if (capture != null && !captureEnd) GameDriver.Capture(capture);
            for (var t = 0; t < turns && !state.Finished; t++)
            {
                GameDriver.Key(Key.E);
                yield return GameDriver.Seconds(1.8f);
                Assert.That(state.Enemies.Count(e => e.Alive), Is.LessThanOrEqualTo(EnemyField.MaxAlive));
                Assert.That(scene.EnemyAnimators.Count, Is.EqualTo(scene.ListedEnemies().Count), "every arrival gets an animator");
            }
            if (capture != null && captureEnd) GameDriver.Capture(capture);
        }

        [UnityTest]
        public IEnumerator EveryFloorFourEnemyFightsWithItsOwnSheet()
        {
            yield return GameDriver.Boot();
            foreach (var d in EnemyCatalog.Floor4Definitions)
                yield return Fight(new List<EnemyState> { EnemyCatalog.Create(d.Ai, 4, "e0") }, d.Boss, "f4-enemy-" + d.Ai, 3);
        }

        [UnityTest]
        public IEnumerator EveryFloorFourGroupFightsSideBySide()
        {
            yield return GameDriver.Boot();
            foreach (var g in EnemyCatalog.Floor4Groups)
                yield return Fight(EnemyCatalog.CreateGroup(g.Key, 4, "g"), false, "f4-group-" + g.Key, 3);
        }

        [UnityTest]
        public IEnumerator FloorFourBossFights()
        {
            yield return GameDriver.Boot();
            foreach (var b in EnemyCatalog.Floor4BossEncounters)
                yield return Fight(EnemyCatalog.CreateBoss(b.Key, 4), true, "f4-boss-" + b.Key, 4, captureEnd: true);
        }

        [UnityTest]
        public IEnumerator TheForgeSummonsUpToTheCapAndTheQueenRises()
        {
            yield return GameDriver.Boot();
            yield return Fight(new List<EnemyState> { EnemyCatalog.Create("capataz", 4, "e0") }, false, "f4-summon-mail", 5, captureEnd: true);
            Assert.That(scene.State.Enemies.Count(e => e.Alive), Is.GreaterThanOrEqualTo(2));
            var party = EnemyCatalog.CreateBoss("reina_ceniza", 4);
            party[0].LoseHp(party[0].Hp);
            Assert.That(party[0].Alive, Is.True, "Rescoldo");
            yield return Fight(party, true, "f4-boss-queen-reborn", 1, captureEnd: true);
            Assert.That(scene.State.EnemyLog[0].MoveId, Is.EqualTo("rebirth"));
        }
    }
}
