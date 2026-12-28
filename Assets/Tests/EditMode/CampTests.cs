using System;
using System.Collections.Generic;
using System.IO;
using System.Linq;
using LastWish.Domain;
using LastWish.Presentation;
using NUnit.Framework;

namespace LastWish.Tests
{
    /// <summary>User, 2026-12-28: «agregar un lugar que sea como una hoguera para descansar […] para recuperar vida, porque te van desgastando los enemigos».</summary>
    public sealed class CampTests
    {
        private static GameContext game;
        private static GameContext Game() { if (game != null) return game; var assets = new FileAssets(); var art = new Art(new NullRender(), assets); art.LoadCore(); return game = new GameContext(new Canvas(new NullRender()), art, new SoundPlayer(null), new Preferences(), null) { Data = new GameData(assets) }; }
        [TearDown] public void Reset() => Tuning.Reset();

        /// <summary>A run that is by the fire of its floor with a share of her life.</summary>
        private static RunState ByTheFire(HeroKind hero = HeroKind.Mage, long seed = 7, int percent = 40)
        {
            var run = new RunState(hero, seed, EnemyRoster.Expanded); Hurt(run, percent); var camp = Camp(run); Walk(run, camp); Assert.That(run.EnterRoom(camp.Id), Is.SameAs(camp)); return run;
        }
        private static void Hurt(RunState run, int percent) => typeof(RunState).GetProperty("Hp").SetValue(run, run.MaxHp * percent / 100);
        private static MapRoom Camp(RunState run) => run.Map.Nodes.Single(n => n.Kind == RoomKind.Camp);
        /// <summary>Goes through whatever is open until a room is.</summary>
        private static void Walk(RunState run, MapRoom to) { while (!to.Available) run.Map.MarkVisited(run.Map.AvailableNodes().First(n => n.Kind != RoomKind.Boss && n != to).Id); }

        [Test] public void EveryFloorHasOneFireBesideTheWayAndNothingElseChanges()
        {
            for (var seed = 0; seed < 60; seed++)
            {
                var run = new RunState(HeroKind.Rogue, seed * 7919L + 3, EnemyRoster.Expanded);
                for (var floor = 1; floor <= 8; floor++)
                {
                    var camp = Camp(run); Assert.That(camp.Row, Is.InRange(1, run.Map.Rows - 2)); Assert.That(camp.Column, Is.InRange(0, run.Map.Columns - 1)); Assert.That(camp.Connections.Count, Is.EqualTo(1), "a dead end"); var beside = run.Map.Find(camp.Connections[0]);
                    Assert.That(beside.Row, Is.EqualTo(camp.Row)); Assert.That(Math.Abs(beside.Column - camp.Column), Is.EqualTo(1)); Assert.That(beside.Connections, Does.Contain(camp.Id)); Assert.That(run.Map.Nodes.Count(n => n.Connections.Contains(camp.Id)), Is.EqualTo(1)); Assert.That(run.Map.Nodes.Select(n => n.Id).Distinct().Count(), Is.EqualTo(run.Map.Nodes.Count));
                    var plain = RunMap.Generate(run.Seed, floor); Assert.That(run.Map.Nodes.Count, Is.EqualTo(plain.Nodes.Count + 1)); foreach (var room in plain.Nodes) if (room.Kind != RoomKind.Combat && room.Kind != RoomKind.Event) Assert.That(run.Map.Find(room.Id).Kind, Is.EqualTo(room.Kind)); Assert.That(plain.Nodes.Count(n => n.Kind == RoomKind.Combat || n.Kind == RoomKind.Event) - run.Map.Nodes.Count(n => n.Kind == RoomKind.Combat || n.Kind == RoomKind.Event), Is.EqualTo(2), "only the Alquimista and the packs take a fight");
                    var todo = new Stack<string>(); var seen = new HashSet<string>(); foreach (var n in run.Map.Nodes.Where(n => n.Available)) { todo.Push(n.Id); seen.Add(n.Id); } while (todo.Count > 0) foreach (var next in run.Map.Find(todo.Pop()).Connections) if (seen.Add(next)) todo.Push(next); Assert.That(seen, Does.Contain(camp.Id)); run.AdvanceFloor();
                }
            }
            Assert.That(new RunState(HeroKind.Mage, 7).Map.Nodes.Any(n => n.Kind == RoomKind.Camp), Is.False, "the original game has none");
        }

        [Test] public void SheRestsOnce()
        {
            var run = ByTheFire(); var before = run.Hp; Assert.That(run.CampHeal, Is.EqualTo(run.MaxHp * RunState.CampRest / 100)); var got = run.RestAtCamp(); Assert.That(got, Is.GreaterThan((Big)0)); Assert.That(run.Hp, Is.EqualTo(before + got)); Assert.That(run.CampSpent, Is.True);
            Assert.That(run.RestAtCamp(), Is.EqualTo((Big)0)); run.LeaveCamp(); Assert.That(Camp(run).Visited, Is.True); Assert.That(run.EnterRoom(Camp(run).Id), Is.Null, "it has gone out");
            run = ByTheFire(percent: 90); Assert.That(run.RestAtCamp(), Is.EqualTo(run.MaxHp - run.MaxHp * 90 / 100), "never over her life"); Assert.That(run.Hp, Is.EqualTo(run.MaxHp));
            var elsewhere = new RunState(HeroKind.Mage, 7, EnemyRoster.Expanded); Hurt(elsewhere, 30); elsewhere.EnterRoom(elsewhere.Map.AvailableNodes().First().Id); Assert.That(elsewhere.RestAtCamp(), Is.EqualTo((Big)0), "only by the fire");
        }

        [Test] public void AFireSheDoesNotUseWaitsForHer()
        {
            var run = ByTheFire(percent: 100); run.AcquireRelic("leaky_purse"); Assert.That(run.RestAtCamp(), Is.EqualTo((Big)0)); Assert.That(run.CampSpent, Is.False); run.LeaveCamp(); var camp = Camp(run); Assert.That(camp.Available && !camp.Visited, Is.True);
            var back = RunState.FromSave(run.CreateSave()); Assert.That(back.KeptCampFloor, Is.EqualTo(run.Floor));
            foreach (var r in new[] { run, back }) { var gold = r.Gold; Hurt(r, 50); Assert.That(r.EnterRoom(camp.Id), Is.Not.Null); Assert.That(r.Gold, Is.EqualTo(gold), "coming back is not another room for the Bolsa Agujereada"); Assert.That(r.RestAtCamp(), Is.GreaterThan((Big)0)); r.LeaveCamp(); Assert.That(r.Map.Find(camp.Id).Visited, Is.True); }
        }

        [Test] public void TheScreenRestsWithTheKeysTheMouseAndNoHurry()
        {
            foreach (var hero in new[] { HeroKind.Warrior, HeroKind.Mage, HeroKind.Rogue }) foreach (var how in new[] { "key", "click", "hurry" })
            {
                var run = ByTheFire(hero); var m = new SceneManager(Game(), new MainMenuScene(Game(), false, false)); var s = new CampScene(Game(), run); m.Push(s); void Frames(float seconds) { for (var t = 0f; t < seconds; t += 1 / 30f) { s.Update(1 / 30f); Game().Canvas.BeginFrame(); s.Draw(Game().Canvas); Game().Canvas.EndFrame(); } }
                var before = run.Hp; Frames(.6f); Assert.That(s.State, Is.EqualTo(CampScene.Phase.Choosing)); if (how == "click") s.HandleEvent(new InputEvent(EventType.MouseDown, CampScene.RestButton.CenterX, CampScene.RestButton.CenterY, 1)); else s.HandleEvent(new InputEvent(EventType.KeyDown, key: how == "key" ? Key.D1 : Key.Return));
                Assert.That(s.State, Is.EqualTo(CampScene.Phase.Resting)); Assert.That(s.Healed, Is.EqualTo(run.Hp - before)); Assert.That(s.Cleared, Is.False); if (how == "hurry") s.HandleEvent(new InputEvent(EventType.MouseDown, 600, 300, 1)); else Frames(CampScene.RestT + .1f);
                Assert.That(s.State, Is.EqualTo(CampScene.Phase.Rested)); Assert.That(s.Message, Does.Contain(s.Healed.ToString())); Frames(.3f); s.HandleEvent(new InputEvent(EventType.MouseDown, CampScene.GoOnButton.CenterX, CampScene.GoOnButton.CenterY, 1)); Assert.That(s.Cleared, Is.True); Assert.That(Camp(run).Visited, Is.True);
            }
        }

        [Test] public void WithAllHerLifeSheIsToldToComeBack()
        {
            var run = ByTheFire(percent: 100); var s = new CampScene(Game(), run); Assert.That(s.CanRest, Is.False); Assert.That(s.Message, Does.StartWith("Tienes toda tu vida")); s.Rest(); Assert.That(s.State, Is.EqualTo(CampScene.Phase.Choosing)); s.HandleEvent(new InputEvent(EventType.KeyDown, key: Key.Return)); Assert.That(s.Cleared, Is.True, "Enter goes back to the map"); Assert.That(Camp(run).Available, Is.True);
        }

        [Test] public void EachHeroSitsOnTheGroundAndTheSheetHasEveryPicture()
        {
            foreach (var id in new[] { "warrior", "mage", "rogue" })
            {
                var png = File.ReadAllBytes(Path.Combine(Clips.Root, "Heroes", id + "_rest.png")); int At(int k) => png[k] << 24 | png[k + 1] << 16 | png[k + 2] << 8 | png[k + 3]; Assert.That((At(16), At(20)), Is.EqualTo((96 * 13, 96 * 2))); var last = CampScene.SeatAt(id, (CampScene.SitFrames(id) - .5f) / CampScene.SitFps); Assert.That(last, Is.EqualTo((0, CampScene.SitFrames(id) - 1)));
                for (var t = 0f; t < 12; t += .05f) { var (row, column) = CampScene.SeatAt(id, t); Assert.That(row, Is.InRange(0, 1)); Assert.That(column, Is.InRange(0, row == 0 ? CampScene.SitFrames(id) - 1 : 11)); }
            }
            Assert.That(SoundPlayer.Effects, Does.Contain("camp_fire")); Assert.That(File.Exists(Path.Combine(Clips.Root, "Audio", "camp_rest_0.wav")), Is.True);
        }
    }
}
