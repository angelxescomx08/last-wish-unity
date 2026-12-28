using System;
using System.Collections.Generic;
using System.Linq;
using LastWish.Domain;
using LastWish.Presentation;
using NUnit.Framework;

namespace LastWish.Tests
{
    /// <summary>The settings, from the main menu and in the middle of a run (user, 2026-12-27: «que haya una opción para configurar el juego […] cuando estás jugando»).</summary>
    public sealed class SettingsTests
    {
        private sealed class Kept : IStorage { public string Text; public string Read(string name) => Text; public void Write(string name, string text) => Text = text; public void Delete(string name) => Text = null; }
        private static GameContext Game(IStorage storage = null) { var render = new NullRender(); var art = new Art(render, new FileAssets()); art.LoadCore(); return new GameContext(new Canvas(render), art, new SoundPlayer(null), new Preferences(), storage) { Data = new GameData(new FileAssets()) }; }
        private static InputEvent Press(Key key) => new InputEvent(EventType.KeyDown, key: key);
        private static void Click(Action<InputEvent> to, float x, float y) { to(new InputEvent(EventType.MouseMove, x, y)); to(new InputEvent(EventType.MouseDown, x, y, 1)); to(new InputEvent(EventType.MouseUp, x, y, 1)); }

        [Test] public void InTheMiddleOfAFightTheyOpenFromThePauseAndTheFightWaits()
        {
            var storage = new Kept(); var game = Game(storage); var manager = new SceneManager(game, new MainMenuScene(game)); var run = new RunState(HeroKind.Warrior, 5, EnemyRoster.Expanded); manager.StartRun(run);
            var state = run.CreateCombat(run.GenerateEnemies("f1_r1_c1")); var fight = new CombatScene(game, state, run.OwnedRelics, false, run.RelicSlots, 1); manager.Push(fight); manager.Update(1 / 60f);
            manager.HandleEvent(Press(Key.Escape)); Assert.That(manager.Pause, Is.Not.Null); manager.HandleEvent(Press(Key.Down)); manager.HandleEvent(Press(Key.Return));
            Assert.That((manager.Settings != null, manager.Pause == null, ReferenceEquals(manager.Top, fight)), Is.EqualTo((true, true, true))); game.Canvas.BeginFrame(); manager.Draw(game.Canvas); game.Canvas.EndFrame();
            var turn = state.Turn; var rows = manager.Settings.Rows.ToList(); var fps = SettingsPanel.RowRect(rows.IndexOf(SettingsPanel.Row.ShowFps)); Click(e => manager.HandleEvent(e), fps.CenterX, fps.CenterY); Assert.That(game.Prefs.ShowFps, Is.True);
            var (less, bar, more) = SettingsPanel.Control(rows.IndexOf(SettingsPanel.Row.Music)); Click(e => manager.HandleEvent(e), bar.X + bar.W * .8f, bar.CenterY); Assert.That(game.Prefs.MusicVolume, Is.EqualTo(.8f).Within(.01f)); Click(e => manager.HandleEvent(e), less.CenterX, less.CenterY); Assert.That(game.Prefs.MusicVolume, Is.EqualTo(.7f).Within(.01f));
            manager.HandleEvent(new InputEvent(EventType.MouseDown, bar.CenterX, bar.CenterY, 1)); manager.HandleEvent(new InputEvent(EventType.MouseMove, bar.X - 300, 700)); Assert.That(game.Prefs.MusicVolume, Is.Zero, "the bar can be dragged, also out of it"); manager.HandleEvent(new InputEvent(EventType.MouseUp, bar.X - 300, 700, 1));
            manager.HandleEvent(Press(Key.Escape)); Assert.That((manager.Settings == null, manager.Pause != null, state.Turn), Is.EqualTo((true, true, turn)), "back to the pause"); Assert.That(Preferences.Load(storage).ShowFps, Is.True, "and kept"); Assert.That(Preferences.Load(storage).MusicVolume, Is.Zero);
            manager.HandleEvent(Press(Key.Escape)); Assert.That(manager.Pause, Is.Null); Assert.That(manager.Top, Is.SameAs(fight));
        }

        [Test] public void EveryRowFitsAndChangesWithTheKeysAndGoesAround()
        {
            foreach (var window in new[] { false, true }) foreach (var touch in new[] { false, true })
            {
                Device.Touch = touch;
                try
                {
                    var game = Game(); var full = false; if (window) { game.IsFullscreen = () => full; game.SetFullscreen = v => full = v; } var panel = new SettingsPanel(game, true); Assert.That(panel.Rows.Contains(SettingsPanel.Row.Fullscreen), Is.EqualTo(window));
                    for (var i = 0; i < panel.Rows.Count - 1; i++)
                    {
                        var row = panel.Rows[i]; var r = SettingsPanel.RowRect(i); var (less, bar, more) = SettingsPanel.Control(i); Assert.That(r.Bottom, Is.LessThan(SettingsPanel.BackButton.Y - 4), row.ToString()); Assert.That(less.X, Is.GreaterThan(r.X + 54 + PixelUi.InkTextWidth(game.Art, SettingsPanel.Label(row), 20) + (row == SettingsPanel.Row.Teach || row == SettingsPanel.Row.Sums ? -260 : 6)), row + ": the name does not reach the control"); Assert.That(more.Right, Is.LessThan(r.Right));
                        if (i > 0) panel.HandleEvent(Press(Key.Down)); Assert.That(panel.Selected, Is.EqualTo(row)); var before = panel.Value(row); panel.HandleEvent(Press(Key.Right)); Assert.That(panel.Value(row), Is.Not.EqualTo(before), row.ToString());
                        for (var k = 0; k < 12; k++) { panel.HandleEvent(Press(Key.Right)); Assert.That(PixelUi.InkTextWidth(game.Art, panel.Value(row), 20), Is.LessThan(SettingsPanel.BarW), panel.Value(row)); } game.Canvas.BeginFrame(); panel.Draw(game.Canvas); game.Canvas.EndFrame();
                    }
                    panel.HandleEvent(Press(Key.Down)); panel.HandleEvent(Press(Key.Return)); Assert.That(panel.Dismissed, Is.True);
                }
                finally { Device.Touch = false; }
            }
        }

        [Test] public void AFasterFightAndTheLimitOfFramesAreKeptAndOldFilesStillLoad()
        {
            var storage = new Kept(); new Preferences { FpsLimit = 0, FightSpeed = 1.5f }.Save(storage); var back = Preferences.Load(storage); Assert.That((back.FpsLimit, back.FightSpeed), Is.EqualTo((0, 1.5f)));
            storage.Text = "{\"show_fps\": true}"; back = Preferences.Load(storage); Assert.That((back.FpsLimit, back.FightSpeed, back.ShowFps), Is.EqualTo((60, 1f, true))); storage.Text = "{\"fps_limit\": 5, \"fight_speed\": 90}"; back = Preferences.Load(storage); Assert.That((back.FpsLimit, back.FightSpeed), Is.EqualTo((60, 1f)));
        }
    }
}
