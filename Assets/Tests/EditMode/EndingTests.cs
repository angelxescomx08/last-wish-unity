using System.Collections.Generic;
using System.Linq;
using LastWish.Domain;
using LastWish.Presentation;
using NUnit.Framework;

namespace LastWish.Tests
{
    /// <summary>User, 2026-12-27: «hay que dejar establecidos que ya que sean los primeros 5 niveles […] y ya a partir de ahí que ya sea el modo infinito». The boss of the fifth floor ends the game, and whoever wants to goes on down.</summary>
    public sealed class EndingTests
    {
        [SetUp] public void ResetTuning() => Tuning.Reset();
        [TearDown] public void RestoreTuning() => Tuning.Reset();
        private sealed class MemorySink : ITelemetrySink
        {
            public readonly List<string> Submitted = new List<string>(); public string GameVersion => "test"; public string PlayerId => null;
            public void Checkpoint(string runId, string json) { } public void Submit(string runId, string json) => Submitted.Add(json);
        }
        private static (GameContext game, SceneManager manager, MemorySink sink) Game()
        {
            var render = new NullRender(); var art = new Art(render, new FileAssets()); art.LoadCore(); var sink = new MemorySink();
            var game = new GameContext(new Canvas(render), art, new SoundPlayer(null), new Preferences(), null) { Data = new GameData(new FileAssets()), Telemetry = sink };
            return (game, new SceneManager(game, new MainMenuScene(game, false, false)), sink);
        }
        private static RunState OnFloor(int floor, HeroKind hero = HeroKind.Warrior, EnemyRoster roster = EnemyRoster.Expanded) { var run = new RunState(hero, 8, roster); while (run.Floor < floor) run.AdvanceFloor(); return run; }
        private static void Beat(RunState run, bool boss, int turns = 6) => run.ApplyCombatVictory(run.Hp, new List<EnemyState>(), 0, 0, turns, false, boss);
        private static void Press(SceneManager m, Key key) => m.HandleEvent(new InputEvent(EventType.KeyDown, key: key));
        private static void Frames(SceneManager m, GameContext g, float seconds) { for (var t = 0f; t < seconds; t += 0.05f) { m.Update(0.05f); g.Canvas.BeginFrame(); m.Draw(g.Canvas); g.Canvas.EndFrame(); } }
        /// <summary>The boss of the floor has fallen and its rewards are taken: what comes on top.</summary>
        private static void TakeTheRewards(GameContext g, SceneManager m, RunState run)
        {
            Beat(run, true); var scene = new BossRewardScene(g, run, 10, new List<RelicOffer>()); m.Push(scene); scene.SkipIntro(); Press(m, Key.Return); m.Update(0.05f);
            if (m.Top is PackOpeningScene pack) { pack.SkipAnimation(); m.Update(0.05f); pack.Choose(0); }
            for (var guard = 0; guard < 60 && (ReferenceEquals(m.Top, scene) || m.Top is PackOpeningScene); guard++) { m.Update(0.05f); if (ReferenceEquals(m.Top, scene)) { scene.SkipIntro(); Press(m, Key.Return); } }
        }

        [Test] public void OnlyTheBossOfTheFifthFloorEndsTheGame()
        {
            for (var floor = 1; floor <= 7; floor++)
            {
                var run = OnFloor(floor); Assert.That((run.OnLastFloor, run.Endless), Is.EqualTo((floor == RunState.LastFloor, floor > RunState.LastFloor)), "floor " + floor);
                Beat(run, false); Assert.That(run.Won, Is.False, "a plain fight ends nothing"); Beat(run, true); Assert.That(run.Won, Is.EqualTo(floor == RunState.LastFloor), "floor " + floor); Assert.That((run.FightsWon, run.TurnsPlayed), Is.EqualTo((2, 12)));
            }
            var old = OnFloor(5, roster: EnemyRoster.Original); Beat(old, true); Assert.That((old.Won, old.OnLastFloor, old.Endless), Is.EqualTo((false, false, false)), "the original never had an end");
        }

        [Test] public void ItIsRememberedWithTheRun()
        {
            var run = OnFloor(RunState.LastFloor); Beat(run, true, 9); run.AdvanceFloor(); var back = RunState.FromSave(run.CreateSave());
            Assert.That((back.Won, back.Endless, back.FightsWon, back.TurnsPlayed), Is.EqualTo((true, true, 1, 9))); Assert.That(back.Won, Is.True, "going on down does not undo it");
        }

        [Test] public void WhoeverFinishesChoosesBetweenGoingOnAndLeaving()
        {
            foreach (var on in new[] { true, false })
            {
                var (g, m, sink) = Game(); var run = OnFloor(RunState.LastFloor); m.StartRun(run); TakeTheRewards(g, m, run); Assert.That(m.Top, Is.InstanceOf<RunWonScene>()); Assert.That(run.Floor, Is.EqualTo(RunState.LastFloor));
                Frames(m, g, 1f); Press(m, Key.Escape); Assert.That(m.Pause, Is.Null, "nothing to pause there"); Press(m, on ? Key.D1 : Key.D2); Frames(m, g, 0.2f);
                if (on)
                {
                    Assert.That(m.Top, Is.InstanceOf<MapScene>()); Assert.That((run.Floor, run.Endless, m.Run), Is.EqualTo((RunState.LastFloor + 1, true, run))); Assert.That(sink.Submitted, Is.Empty, "the run goes on");
                    TakeTheRewards(g, m, run); Assert.That(m.Top, Is.InstanceOf<MapScene>(), "it ends once"); Assert.That(run.Floor, Is.EqualTo(RunState.LastFloor + 2)); m.EndSession();
                }
                else { Assert.That(m.Top, Is.InstanceOf<MainMenuScene>()); Assert.That(m.Run, Is.Null); }
                var doc = Json.Obj(Json.Parse(sink.Submitted.Single())); Assert.That(doc.Get("won"), Is.EqualTo(true)); Assert.That(doc.Get("outcome"), Is.EqualTo("quit"));
            }
        }

        [Test] public void AnEarlierBossOnlyOpensTheNextFloor()
        {
            var (g, m, sink) = Game(); var run = OnFloor(2); m.StartRun(run); TakeTheRewards(g, m, run); Assert.That(m.Top, Is.InstanceOf<MapScene>()); Assert.That(run.Floor, Is.EqualTo(3)); m.EndSession();
            Assert.That(Json.Obj(Json.Parse(sink.Submitted.Single())).ContainsKey("won"), Is.False, "only whoever wins says so");
        }

        [Test] public void TheMapAndTheDefeatSayHowMuchIsLeft()
        {
            Assert.That(MapScene.FloorText(OnFloor(3)), Is.EqualTo("PISO 3 DE 5")); Assert.That(MapScene.FloorText(OnFloor(7)), Is.EqualTo("PISO 7 · INFINITO")); Assert.That(MapScene.FloorText(OnFloor(3, roster: EnemyRoster.Original)), Is.EqualTo("PISO 3"));
            Assert.That(DeathScene.Where(OnFloor(2)), Does.Contain("te faltaban 3")); Assert.That(DeathScene.Where(OnFloor(4)), Does.Contain("te faltaba 1")); Assert.That(DeathScene.Where(OnFloor(5)), Does.Contain("era el último")); Assert.That(DeathScene.Where(null), Is.EqualTo(""));
            var won = OnFloor(5); Beat(won, true); won.AdvanceFloor(); won.AdvanceFloor(); Assert.That(DeathScene.Where(won), Does.Contain("Terminaste el juego").And.Contain("piso 7"));
        }

        [Test] public void TheFinalScreenTellsTheRunAndItsButtonsWork()
        {
            var (g, _, _) = Game(); foreach (var hero in new[] { HeroKind.Warrior, HeroKind.Mage, HeroKind.Rogue })
            {
                var run = OnFloor(5, hero); Beat(run, true); run.GainGold(123456789012L); var scene = new RunWonScene(g, run); for (var i = 0; i < 80; i++) { scene.Update(0.05f); g.Canvas.BeginFrame(); scene.Draw(g.Canvas); g.Canvas.EndFrame(); }
                Assert.That(scene.Tiles.Count, Is.EqualTo(6)); Assert.That(scene.Tiles.All(t => t.value.Length > 0 && g.Art.Icon(t.icon).Valid), Is.True); Assert.That(scene.Tiles[1].value, Is.EqualTo("1")); Assert.That(scene.Tiles[3].value, Is.EqualTo(run.Deck.Count.ToString()));
                void Click(IRect r) { scene.HandleEvent(new InputEvent(EventType.MouseDown, r.X + r.W / 2f, r.Y + r.H / 2f, 1)); scene.HandleEvent(new InputEvent(EventType.MouseUp, r.X + r.W / 2f, r.Y + r.H / 2f, 1)); }
                Click(RunWonScene.Finish); Assert.That(scene.RequestedAction, Is.EqualTo(WonAction.Finish)); scene.RequestedAction = WonAction.None; Click(RunWonScene.Endless); Assert.That(scene.RequestedAction, Is.EqualTo(WonAction.Endless)); scene.Closed();
            }
        }
    }
}
