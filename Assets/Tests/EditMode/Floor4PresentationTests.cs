using System.Collections.Generic;
using System.Linq;
using System.Reflection;
using LastWish.Domain;
using LastWish.Presentation;
using NUnit.Framework;

namespace LastWish.Tests
{
    /// <summary>La Forja en Llamas (floor 4) on the combat screen, driven headless with the real assets: every enemy, group and boss
    /// fight with its own animated sheet and style, turns played, every enemy hovered and inspected, statuses in the glossary,
    /// and the Spanish texts of the new intents and actions.</summary>
    public sealed class Floor4PresentationTests
    {
        [SetUp] public void ResetTuning() => Tuning.Reset();
        [TearDown] public void RestoreTuning() => Tuning.Reset();

        private static GameContext game;
        private static GameContext Game()
        {
            if (game != null) return game;
            var render = new NullRender(); var art = new Art(render, new FileAssets()); art.LoadCore();
            return game = new GameContext(new Canvas(render), art, new SoundPlayer(null), new Preferences(), null) { Data = new GameData(new FileAssets()) };
        }

        private static CombatScene Scene(List<EnemyState> enemies, bool boss, HeroKind hero = HeroKind.Mage, bool invincible = true)
        {
            var run = new RunState(hero, 42, EnemyRoster.Expanded);
            var state = run.CreateCombat(enemies); state.Invincible = invincible;
            return new CombatScene(Game(), state, run.OwnedRelics, boss);
        }

        private static void Frames(CombatScene scene, int n)
        {
            var g = Game();
            for (var i = 0; i < n; i++)
            {
                scene.Update(1f / 30f);
                if (i % 10 == 0) { g.Canvas.BeginFrame(); scene.Draw(g.Canvas); g.Canvas.EndFrame(); }
            }
        }

        private static List<IRect> Rects(CombatScene scene) =>
            (List<IRect>)typeof(CombatScene).GetField("enemyRects", BindingFlags.NonPublic | BindingFlags.Instance).GetValue(scene);

        private static void LookAtEveryEnemy(CombatScene scene, string where)
        {
            var g = Game();
            foreach (var r in Rects(scene).ToList())
            {
                scene.HandleEvent(new InputEvent(EventType.MouseMove, r.CenterX, r.CenterY));
                Assert.DoesNotThrow(() => { g.Canvas.BeginFrame(); scene.Draw(g.Canvas); g.Canvas.EndFrame(); }, where + " quick look");
                scene.HandleEvent(new InputEvent(EventType.MouseDown, r.CenterX, r.CenterY, 3));
                scene.HandleEvent(new InputEvent(EventType.MouseUp, r.CenterX, r.CenterY, 3));
                Assert.DoesNotThrow(() => { g.Canvas.BeginFrame(); scene.Draw(g.Canvas); g.Canvas.EndFrame(); }, where + " inspect panel");
                scene.HandleEvent(new InputEvent(EventType.KeyDown, key: Key.Escape));
            }
            scene.HandleEvent(new InputEvent(EventType.MouseMove, 5, 5));
        }

        private static void Play(List<EnemyState> enemies, bool boss, int turns, string where)
        {
            var scene = Scene(enemies, boss);
            var state = scene.State;
            Frames(scene, 40);
            foreach (var e in state.Enemies)
            {
                var sheet = Game().Art.SheetForEnemy(e.Definition.Name);
                Assert.That(sheet, Is.Not.Null, e.Definition.Name + " needs its own animated sheet");
                Assert.That(EnemyAnimator.Styles.ContainsKey(sheet.Id), Is.True, sheet.Id + " needs a particle style");
                Assert.That(sheet.IsBoss, Is.EqualTo(EnemyField.IsLarge(e.Definition)), e.Definition.Name + " size");
            }
            Assert.That(scene.EnemyAnimators.Count, Is.EqualTo(state.Enemies.Count), where);
            LookAtEveryEnemy(scene, where);
            for (var t = 0; t < turns && !state.Finished; t++)
            {
                scene.HandleEvent(new InputEvent(EventType.KeyDown, key: Key.E));
                Frames(scene, 120);
                Assert.That(state.Enemies.Count(e => e.Alive), Is.LessThanOrEqualTo(EnemyField.MaxAlive), where);
                Assert.That(scene.EnemyAnimators.Count, Is.EqualTo(scene.ListedEnemies().Count), where + ": every arrival gets an animator");
            }
            LookAtEveryEnemy(scene, where + " after " + turns + " turns");
        }

        [Test] public void EveryFloorFourEnemyFightsWithItsOwnSheet()
        {
            foreach (var d in EnemyCatalog.Floor4Definitions)
                Play(new List<EnemyState> { EnemyCatalog.Create(d.Ai, 4, "e0") }, d.Boss, 5, d.Ai);
        }

        [Test] public void EveryFloorFourGroupAndBossFightRunsOnScreen()
        {
            foreach (var g in EnemyCatalog.Floor4Groups) Play(EnemyCatalog.CreateGroup(g.Key, 4, "g"), false, 3, g.Key);
            foreach (var b in EnemyCatalog.Floor4BossEncounters) Play(EnemyCatalog.CreateBoss(b.Key, 4), true, 7, b.Key);
        }

        [Test] public void EveryMoveHasItsOwnRowAndEveryAttackStrikes()
        {
            foreach (var d in EnemyCatalog.Floor4Definitions)
            {
                var sheet = Game().Art.SheetForEnemy(d.Name); var e = EnemyCatalog.Create(d.Ai, 4, "e0"); var field = new[] { e };
                foreach (var move in EnemyCatalog.Profile(d.Ai).Moves) Assert.That(sheet.Moves.ContainsKey(move) && sheet.Animations.ContainsKey(sheet.Moves[move]), Is.True, d.Ai + " " + move);
                for (var i = 0; i < 12; i++)
                {
                    if (e.Intent.Kind == IntentKind.Attack) Assert.That(sheet.StrikeSeconds(sheet.AnimationForMove(e.Intent.Id, "idle")).Length, Is.GreaterThan(0), d.Ai + " " + e.Intent.Id);
                    if (i == 6) e.LoseHp(System.Math.Max(0, e.Hp - e.MaxHp / 2));
                    e.Plan(new StatusSet(), field);
                }
                if (EnemyField.IsLarge(d)) Assert.That(EnemyCatalog.Profile(d.Ai).Moves.Select(m => sheet.Moves[m]).Distinct().Count(), Is.GreaterThanOrEqualTo(3), d.Ai + " has several attacks to look at");
            }
        }

        [Test] public void CardsAndTurnsAgainstTheNewMechanicsShowTheirEffects()
        {
            // Piel Ardiente, Costra and Presión after each card, the weapon and the rebirths, Ascuas at the turn change
            foreach (var (ai, boss) in new[] { ("sabueso", false), ("yunque", false), ("fuelle", false), ("piromante", false), ("herrero", true), ("reina_ceniza", true) })
            {
                var enemies = boss ? EnemyCatalog.CreateBoss(ai, 4) : new List<EnemyState> { EnemyCatalog.Create(ai, 4, "e0") };
                var scene = Scene(enemies, boss, HeroKind.Rogue);
                var state = scene.State;
                Frames(scene, 30);
                for (var turn = 0; turn < 6 && !state.Finished; turn++)
                {
                    state.SelectEnemy(0);
                    if (ai == "reina_ceniza" && turn == 2) enemies[0].LoseHp(enemies[0].Hp - 1);   // the next blow burns her down
                    for (var plays = 0; plays < 3; plays++)
                    {
                        var i = Enumerable.Range(0, state.Hand.Count).Where(j => state.CanPlay(j)).DefaultIfEmpty(-1).First();
                        if (i < 0 || state.Finished) break;
                        scene.HandleEvent(new InputEvent(EventType.KeyDown, key: Key.D1 + i)); Frames(scene, 45);
                        if (scene.State.Hand.Count > i && state.CanPlay(i)) { var at = i; Assert.DoesNotThrow(() => state.Play(at, 0), ai); Frames(scene, 20); }
                    }
                    scene.HandleEvent(new InputEvent(EventType.KeyDown, key: Key.E));
                    Assert.DoesNotThrow(() => Frames(scene, 120), ai + " turn " + turn);
                }
            }
        }

        [Test] public void FloorFourStatusesAreInTheGlossaryWithIcons()
        {
            var g = Game().Data.Glossary; var art = Game().Art;
            foreach (var pair in EnemyCatalog.Floor4StatusNames)
            {
                Assert.That(g.StatusName[pair.Key], Is.EqualTo(pair.Value));
                Assert.That(g.StatusTerms.ContainsKey(pair.Value), Is.True, pair.Value);
                Assert.That(art.HasIcon(g.StatusIconOf(pair.Value)), Is.True, pair.Value + " icon");
                Assert.That(g.StatusShortText(pair.Value, 3), Does.Not.Contain("{n}"));
                var debuff = EnemyCatalog.Floor4HeroDebuffs.Contains(pair.Key);
                Assert.That(g.IsBuffStatus(pair.Value), Is.EqualTo(!debuff), pair.Value);
                Assert.That(g.AllTerms.Any(t => t.Name == pair.Value), Is.EqualTo(debuff), pair.Value + " highlighted only if it is a hero debuff");
            }
            Assert.That(g.TermsIn(new[] { "Te escupe lava: Ascuas 5." }).Select(t => t.Name), Does.Contain("Ascuas"));
        }

        [Test] public void TooltipsAndBannersDescribeTheNewIntentsInSpanish()
        {
            var ctx = Game(); var g = ctx.Data.Glossary;
            CombatState Begin(EnemyState enemy, int turns)
            {
                var fight = new RunState(HeroKind.Mage, 3, EnemyRoster.Expanded).CreateCombat(new[] { enemy }); fight.Invincible = true;
                for (var i = 0; i < turns; i++) fight.EndTurn();
                return fight;
            }
            var smith = EnemyCatalog.Create("herrero", 4, "h"); var forge = Begin(smith, 1);
            var lines = Tooltip.IntentLines(ctx, smith, smith.HitDamage(forge.HeroStatuses), forge);
            Assert.That(lines.Any(l => l.Contains("Dale 5 golpes antes de que actúe para romperle el arma")), Is.True, string.Join(" | ", lines));
            Assert.That(lines.Any(l => l.Contains("Perderá su Arma")), Is.False, "said once");

            var mage = EnemyCatalog.Create("piromante", 4, "p"); var seeds = Begin(mage, 1);
            var boom = Tooltip.IntentLines(ctx, mage, mage.HitDamage(seeds.HeroStatuses), seeds);
            Assert.That(boom.Any(l => l.Contains("+3 Ascuas")), Is.True, string.Join(" | ", boom));
            Assert.That(EntityWidget.IntentExtras(mage.Intent), Does.Contain("fire"));

            var lizard = EnemyCatalog.Create("salamandra", 4, "s"); var nest = Begin(lizard, 2);
            nest.HeroStatuses.Remove(StatusKind.Embers); nest.HeroStatuses.Add(StatusKind.Embers, 8);
            var feast = Tooltip.IntentLines(ctx, lizard, null, nest);
            Assert.That(feast.Any(l => l.Contains("Se curará 2 más por cada Ascua que te quede (ahora 8).")), Is.True, string.Join(" | ", feast));
            Assert.That(EntityWidget.IntentExtras(lizard.Intent), Does.Contain("heal"));

            var (_, title, detail) = ActionBanners.Describe(g, "Aprendiz de la Forja", EnemyCatalog.Create("aprendiz", 4, "a").Intent, new EnemyAction { MoveId = "bring_iron", Armed = "h" });
            Assert.That(title, Is.EqualTo("Aprendiz de la Forja usa Pasar el Hierro"));
            Assert.That(detail, Does.Contain("refuerza el arma del Herrero"));
            var tip = Tooltip.Intent(ctx, EnemyCatalog.Create("fundidor", 4, "f"), null, null);
            Assert.That(tip.Panels.Any(p => p.Title == "Ascuas"), Is.True, "the glossary panel explains Ascuas");
        }

        [Test] public void PruebasListsTheFloorFourContent()
        {
            var labels = Enumerable.Range(0, EnemyCatalog.BossKeys(EnemyRoster.Expanded).Count + 1).Select(i => EnemyCatalog.BossLabel(i, EnemyRoster.Expanded)).ToList();
            Assert.That(labels.Last(), Is.EqualTo("El Coloso de Escoria (piso 4)"));
            DevSettings.Apply(new Dictionary<string, object> { { "forced_boss", 15L }, { "forced_elite", 17L }, { "forced_encounter", 66L } });
            Assert.That((Tuning.Current.ForcedBoss, Tuning.Current.ForcedElite, Tuning.Current.ForcedEncounter), Is.EqualTo((15, 17, 66)), "saved values are not clamped away");
        }
    }
}
