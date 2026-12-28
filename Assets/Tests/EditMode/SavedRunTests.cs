using System;
using System.Collections;
using System.Collections.Generic;
using System.Linq;
using System.Reflection;
using System.Text;
using LastWish.Domain;
using LastWish.Presentation;
using NUnit.Framework;

namespace LastWish.Tests
{
    /// <summary>User, 2026-12-27: «haz eso de guardar la partida, creo que es importante». A run is kept by itself on the map and can be gone on with another day, exactly as it was.</summary>
    public sealed class SavedRunTests
    {
        [SetUp] public void ResetTuning() => Tuning.Reset();
        [TearDown] public void RestoreTuning() => Tuning.Reset();

        private sealed class Drawer : IStorage
        {
            public readonly Dictionary<string, string> Files = new Dictionary<string, string>(); public int Writes;
            public string Read(string name) => Files.TryGetValue(name, out var text) ? text : null;
            public void Write(string name, string text) { Files[name] = text; if (name == RunStore.FileName) Writes++; }
            public void Delete(string name) => Files.Remove(name);
        }

        // ------------------------------------------------------------------ nothing of the run is lost

        /// <summary>What is worked out again, or only tells the screen what has just happened. Anything else that a run remembers must be in its save.</summary>
        private static readonly HashSet<string> Passing = new HashSet<string> {
            "RunState.slotCache", "RunState.born", "RunState.slotCacheCount", "RunState.slotCacheVersion", "RunState.fusionVersion", "RunState.eventSessions", "RunState.gifts", "RunState.NewForm", "RunState.LastRaised", "RunState.LastBloom", "RunState.LastGrown",
            "RunState.RestedOnFloor", "RunState.HealedByVictory", "CardDefinition.upgradedMemo", "CardDefinition.byCondition", "CardDefinition.Origin", "RunMap.lookup" };

        private static void Tell(StringBuilder said, object value, string at, int depth, List<string> lines)
        {
            if (value == null) { lines.Add(at + " = null"); return; }
            var type = value.GetType();
            if (type.IsPrimitive || type.IsEnum || value is string || value is Big || value is System.Numerics.BigInteger) { lines.Add(at + " = " + (value is Big big ? big.Save() : Convert.ToString(value, System.Globalization.CultureInfo.InvariantCulture))); return; }
            if (value is IDictionary map) { foreach (var key in map.Keys.Cast<object>().OrderBy(k => k.ToString(), StringComparer.Ordinal)) Tell(said, map[key], at + "[" + key + "]", depth + 1, lines); return; }
            if (value is HashSet<string> set) { lines.Add(at + " = {" + string.Join(",", set.OrderBy(s => s, StringComparer.Ordinal)) + "}"); return; }
            if (value is IEnumerable list) { var n = 0; foreach (var one in list) Tell(said, one, at + "[" + n++ + "]", depth + 1, lines); lines.Add(at + ".Count = " + n); return; }
            if (type.Name == "RelicDefinition" || type.Name == "HeroDefinition") { lines.Add(at + " = " + type.GetProperty("Name")?.GetValue(value)); return; }
            Assert.That(depth, Is.LessThan(14), at);
            for (var t = type; t != null && t != typeof(object) && t != typeof(ValueType); t = t.BaseType)
                foreach (var field in t.GetFields(BindingFlags.Instance | BindingFlags.Public | BindingFlags.NonPublic | BindingFlags.DeclaredOnly))
                {
                    var name = field.Name.StartsWith("<", StringComparison.Ordinal) ? field.Name.Substring(1, field.Name.IndexOf('>') - 1) : field.Name;
                    if (!Passing.Contains(type.Name + "." + name)) Tell(said, field.GetValue(value), at + "." + name, depth + 1, lines);
                }
        }
        private static List<string> All(RunState run) { var lines = new List<string>(); Tell(null, run, "run", 0, lines); return lines; }
        private static void Same(RunState run, RunState back, string when)
        {
            var a = All(run); var b = All(back); var lost = a.Except(b).Take(6).Concat(b.Except(a).Take(6)).ToList();
            Assert.That(lost, Is.Empty, when); Assert.That(b.Count, Is.EqualTo(a.Count), when);
        }
        private static RunState Again(RunState run) { var drawer = new Drawer(); Assert.That(RunStore.Keep(drawer, run, "x", 1, 0), Is.True); var back = RunStore.Find(drawer); Assert.That(back, Is.Not.Null, "it opens again"); return back.Run; }

        /// <summary>A run lived at random: rooms, events, fights, fusions, golden things, relics and floors.</summary>
        private static void Live(RunState run, System.Random dice)
        {
            var pool = RunContent.Cards.ToList(); var relics = RunContent.Relics.ToList();
            switch (dice.Next(9))
            {
                case 0: { var card = pool[dice.Next(pool.Count)]; if (dice.Next(3) == 0) card = card.Upgrade(); run.AddCard(card.WithChroma((ChromaKind)dice.Next(3))); break; }
                case 1: run.AcquireRelic(new RelicOffer(relics[dice.Next(relics.Count)], (ChromaKind)dice.Next(3))); break;
                case 2: { run.GainGold(9000); int a = dice.Next(run.Deck.Count), b = dice.Next(run.Deck.Count); if (a != b && run.CardFusionBlock(a, b) == "") run.FuseCards(a, b); break; }
                case 3: { var next = run.Map.AvailableNodes().ToList(); if (next.Count > 0) run.EnterRoom(next[dice.Next(next.Count)].Id); break; }
                case 4: { var room = run.OpenEvent("e" + dice.Next(100000)); for (var guard = 0; guard < 6 && !room.Completed; guard++) { var open = Enumerable.Range(0, room.Stage.Choices.Count).Where(i => room.BlockReason(i) == "").ToList(); if (open.Count == 0) break; room.Choose(open[dice.Next(open.Count)]); } break; }
                case 5:
                {
                    var state = run.CreateCombat(run.GenerateEnemies("g" + dice.Next(100000))); state.Invincible = true;
                    for (var step = 0; step < 60 && !state.Finished; step++) { var can = Enumerable.Range(0, state.Hand.Count).Where(state.CanPlay).ToList(); if (state.Pick != null) state.Choose(0); else if (can.Count == 0 || dice.Next(5) == 0) state.EndTurn(); else state.Play(can[dice.Next(can.Count)], Math.Max(0, state.Enemies.ToList().FindIndex(e => e.Alive))); }
                    if (!state.Victory) break; run.AfterCombat(state); run.ApplyCombatVictory(state.HpAfterwards, state.Enemies, state.GoldEarned, state.HpLostCombat, state.Turn); break;
                }
                case 6: { run.GainGold(9000); var i = dice.Next(run.Deck.Count); if (run.CanBrew(run.Deck[i])) run.BuyBrew(i); break; }
                case 7: { var i = dice.Next(run.Deck.Count); if (run.CanPurge && run.Deck.Count > 6) run.PurgeCard(i); break; }
                default: run.AdvanceFloor(); break;
            }
            while (run.NextGift() != null) { } run.TakeNewForm();
        }

        [Test] public void ARunComesBackExactlyAsItWas()
        {
            for (var seed = 0; seed < 90; seed++)
            {
                var dice = new System.Random(seed); var run = new RunState((HeroKind)(seed % 3), 1000 + seed, EnemyRoster.Expanded);
                for (var step = 0; step < 45 && !run.IsDead; step++) { Live(run, dice); if (step % 9 == 8 && !run.IsDead) { var back = Again(run); Same(run, back, "seed " + seed + " step " + step); if (step % 2 == 0) run = back; } }
            }
        }

        [Test] public void TheSameRoomsRewardsAndShopsWaitForHer()
        {
            for (var seed = 0; seed < 12; seed++)
            {
                var dice = new System.Random(500 + seed); var run = new RunState((HeroKind)(seed % 3), 40 + seed, EnemyRoster.Expanded); for (var step = 0; step < 30; step++) Live(run, dice); if (run.IsDead) continue; var back = Again(run);
                foreach (var room in run.Map.AvailableNodes().Select(n => n.Id).ToList())
                {
                    string Of(RunState r) => string.Join("|", r.GenerateEnemies(room).Select(e => e.Definition.Ai + e.MaxHp)) + "/" + string.Join("|", r.PickRewardCards(room).Select(c => c.Card.Id + c.Card.Chroma)) + "/" + string.Join("|", r.PickCardStock().Select(c => c.Id)) + "/" + string.Join("|", r.PickPackStock().Select(p => p.Strategy + p.Name))
                        + "/" + string.Join("|", r.PickTreasureRelics(room).Select(x => x.Definition.Id)) + "/" + r.FloorBossKey() + "/" + r.OpenEvent(room).Definition.Id;
                    Assert.That(Of(back), Is.EqualTo(Of(run)), "seed " + seed + " " + room);
                }
            }
        }

        [Test] public void EveryCardAndRelicOfTheGameCanBeKept()
        {
            var run = new RunState(HeroKind.Rogue, 3, EnemyRoster.Expanded);
            foreach (var card in RunContent.Cards.Concat(ComboContent.Tokens).Concat(BreakerContent.Grown)) { run.AddCard(card); run.AddCard(card.Upgrade().WithChroma(ChromaKind.Diamond)); if (card.IsAttack) run.AddCard(card.WithExtraDamage((Big)5000000000000L * 7)); }
            foreach (var relic in RunContent.Relics) run.AcquireRelic(new RelicOffer(relic, ChromaKind.Golden)); while (run.NextGift() != null) { } run.TakeNewForm(); run.Heal(run.MaxHp); if (run.IsDead) Assert.Fail("alive");
            Same(run, Again(run), "all of them");
        }

        // ------------------------------------------------------------------ when it is kept, and when it is not any more

        private static (GameContext game, SceneManager manager, Drawer drawer) Game(Drawer drawer = null)
        {
            var render = new NullRender(); var art = new Art(render, new FileAssets()); art.LoadCore(); drawer = drawer ?? new Drawer(); var game = new GameContext(new Canvas(render), art, new SoundPlayer(null), new Preferences(), drawer) { Data = new GameData(new FileAssets()) };
            return (game, new SceneManager(game, new MainMenuScene(game, false, false)), drawer);
        }
        private static void Press(SceneManager m, params Key[] keys) { foreach (var key in keys) m.HandleEvent(new InputEvent(EventType.KeyDown, key: key)); }
        private static void Frames(SceneManager m, GameContext g, int n = 3) { for (var i = 0; i < n; i++) { m.Update(1 / 60f); g.Canvas.BeginFrame(); m.Draw(g.Canvas); g.Canvas.EndFrame(); } }
        private static RunState Run(int floor = 1, HeroKind hero = HeroKind.Mage) { var run = new RunState(hero, 77, EnemyRoster.Expanded); while (run.Floor < floor) run.AdvanceFloor(); while (run.NextGift() != null) { } return run; }

        [Test] public void ItIsKeptByItselfOnTheMapAndGoneOnWithFromTheMenu()
        {
            var (g, m, drawer) = Game(); Assert.That(((MainMenuScene)m.Top).Saved, Is.Null); Press(m, Key.Return); Frames(m, g); Assert.That(m.Top, Is.InstanceOf<CharacterSelectScene>(), "without a kept run, Jugar goes straight in"); m.Pop();
            var run = Run(3); m.StartRun(run); Frames(m, g, 40); Assert.That(drawer.Writes, Is.EqualTo(1), "once, not on every frame");
            run.GainGold(123); m.Push(new WarlockScene(g, run)); Frames(m, g); Assert.That(drawer.Writes, Is.EqualTo(1), "not inside a room"); m.Pop(); Frames(m, g, 20); Assert.That(drawer.Writes, Is.EqualTo(2)); m.EndSession();
            // another day
            var (g2, m2, _) = Game(drawer); var menu = (MainMenuScene)m2.Top; Assert.That(menu.Saved, Is.Not.Null); Assert.That(menu.Saved.Title, Does.Contain("El Mago").And.Contain("Piso 3 de 5")); Assert.That(menu.Saved.Detail, Does.Contain(run.Deck.Count + " cartas")); Frames(m2, g2);
            Press(m2, Key.Return); Frames(m2, g2); Assert.That(m2.Top, Is.InstanceOf<MapScene>()); Assert.That(m2.Run, Is.Not.SameAs(run)); Same(run, m2.Run, "the run she left"); Assert.That(RunStore.Find(drawer).Sitting, Is.EqualTo(2));
        }

        [Test] public void GuardarYSalirFromTheMapAndFromARoom()
        {
            var (g, m, drawer) = Game(); var run = Run(2); m.StartRun(run); Frames(m, g); run.GainGold(50);
            Press(m, Key.Escape, Key.Down, Key.Down, Key.Down, Key.Return); Assert.That(m.Top, Is.InstanceOf<MainMenuScene>()); Assert.That(m.Run, Is.Null); Assert.That(((MainMenuScene)m.Top).Saved.Run.Gold, Is.EqualTo(run.Gold), "from the map, exactly as it is");
            Press(m, Key.Return); Frames(m, g); var now = m.Run; var gold = now.Gold; m.Push(new CombatScene(g, now.CreateCombat(now.GenerateEnemies("x")), now.OwnedRelics, false, now.RelicSlots, now.Floor)); Frames(m, g); now.GainGold(999);
            Press(m, Key.Escape, Key.Down, Key.Down, Key.Down, Key.Return); Assert.That((m.Pause.Asking, m.Pause.Selected), Is.EqualTo((PauseAction.Leave, 0)), "inside a room it says what will happen"); Frames(m, g); Press(m, Key.Return); Assert.That((m.Pause.Asking, m.Run), Is.EqualTo((PauseAction.None, now)), "Cancelar");
            Press(m, Key.Down, Key.Down, Key.Down, Key.Return, Key.Down, Key.Return); Assert.That(m.Top, Is.InstanceOf<MainMenuScene>()); Assert.That(((MainMenuScene)m.Top).Saved.Run.Gold, Is.EqualTo(gold), "before that room");
        }

        /// <summary>User, 2026-12-27: «una especie de guardado automático en las partes para eso». A fight that has been won is won: closing the game on its reward opens the same reward.</summary>
        [Test] public void AWonFightIsKeptAtOnceAndItsRewardOpensAgain()
        {
            foreach (var kind in new[] { RoomKind.Combat, RoomKind.Elite, RoomKind.Boss })
            {
                var (g, m, drawer) = Game(); var run = Run(2, HeroKind.Warrior); while (run.NextGift() != null) { } m.StartRun(run); Frames(m, g); run.EnterRoom(run.Map.AvailableNodes().First().Id);
                var foe = new EnemyState("e", new EnemyDefinition("fixture", "Objetivo", "wraith", 1000, kind == RoomKind.Boss, kind == RoomKind.Elite), 1, 1); typeof(EnemyState).GetProperty("Intent").SetValue(foe, new EnemyIntent(IntentKind.Block, 0, 1)); var state = new CombatState(run.Hero, RunContent.StarterDeck(HeroKind.Warrior), 3, 40, new[] { foe }); var fight = new CombatScene(g, state, run.OwnedRelics, kind == RoomKind.Boss, run.RelicSlots, run.Floor);
                m.Push(fight); Frames(m, g); while (!state.Victory) if (Enumerable.Range(0, state.Hand.Count).Where(i => state.CanPlay(i) && state.Hand[i].IsAttack).Cast<int?>().FirstOrDefault() is int at) state.Play(at, 0); else state.EndTurn();
                for (var k = 0; k < 900 && !(m.Top is VictoryRewardScene); k++) Frames(m, g, 1); Assert.That(m.Top, Is.InstanceOf<VictoryRewardScene>(), kind + ""); var here = (VictoryRewardScene)m.Top; var saved = RunStore.Find(drawer); Assert.That(saved.Spoils?.Kind, Is.EqualTo(kind)); Same(run, saved.Run, kind + ": as it was when the reward opened");
                // the game is closed there
                var (g2, m2, _) = Game(drawer); Press(m2, Key.Return); Frames(m2, g2); var there = m2.Top as VictoryRewardScene; Assert.That(there, Is.Not.Null, kind + ""); Assert.That(there.GetType(), Is.EqualTo(here.GetType())); Assert.That(there.Steps.Select(s => s.Kind), Is.EqualTo(here.Steps.Select(s => s.Kind)));
                string Offers(VictoryRewardScene s) => s is BossRewardScene b ? string.Join(",", b.Cards.Select(c => c.Card.Id + c.Card.Chroma)) + "|" + string.Join(",", b.PackOffers.Select(p => p.Name + p.Strategy)) : string.Join(",", ((CombatRewardScene)s).Cards.Select(c => c.Card.Id + c.Card.Chroma)) + "|" + ((CombatRewardScene)s).Relic?.Definition.Id;
                Assert.That(Offers(there), Is.EqualTo(Offers(here))); Assert.That(Offers(there).Length, Is.GreaterThan(8));
                Press(m2, Key.Escape, Key.Down, Key.Down, Key.Down, Key.Return); if (m2.Pause == null) Press(m2, Key.Escape); Assert.That(m2.Pause, Is.Not.Null); Frames(m2, g2); Press(m2, Key.Escape); if (m2.Pause != null) Press(m2, Key.Escape);
                // and it leads where the other would have
                for (var k = 0; k < 400 && !(m2.Top is MapScene); k++) { if (m2.Top is VictoryRewardScene s) { s.SkipIntro(); Press(m2, Key.D1, Key.Return); } else if (m2.Top is PackOpeningScene pack) { pack.SkipAnimation(); m2.Update(.05f); pack.Choose(0); } m2.Update(.05f); }
                Assert.That(m2.Top, Is.InstanceOf<MapScene>()); Assert.That(m2.Run.Floor, Is.EqualTo(kind == RoomKind.Boss ? 3 : 2)); Assert.That(m2.Run.Deck.Count, Is.GreaterThan(run.Deck.Count)); Frames(m2, g2); Assert.That(RunStore.Find(drawer).Spoils, Is.Null, "the reward is not given twice"); Assert.That(RunStore.Find(drawer).Run.Deck.Count, Is.EqualTo(m2.Run.Deck.Count));
            }
        }

        [Test] public void TheFloorsLeftBehindDoNotPileUp()
        {
            var (g, m, _) = Game(); var run = Run(RunState.LastFloor); m.StartRun(run); Frames(m, g); var stack = (IList)typeof(SceneManager).GetField("stack", BindingFlags.Instance | BindingFlags.NonPublic).GetValue(m); var next = typeof(SceneManager).GetMethod("NextFloor", BindingFlags.Instance | BindingFlags.NonPublic);
            for (var k = 0; k < 6; k++) { next.Invoke(m, null); Frames(m, g, 8); while (!(m.Top is MapScene)) m.Pop(); Assert.That(stack.Count, Is.EqualTo(2)); }
        }

        [Test] public void ItIsForgottenWhenTheRunEnds()
        {
            var (g, m, drawer) = Game(); m.StartRun(Run()); Frames(m, g); Assert.That(RunStore.Find(drawer), Is.Not.Null); Press(m, Key.Escape, Key.Up, Key.Return, Key.Down, Key.Return); Assert.That(m.Top, Is.InstanceOf<MainMenuScene>()); Assert.That(RunStore.Find(drawer), Is.Null, "abandoned"); Assert.That(((MainMenuScene)m.Top).Saved, Is.Null);
            var run = Run(); m.StartRun(run); Frames(m, g); Assert.That(RunStore.Find(drawer), Is.Not.Null); var foe = new EnemyState("e", new EnemyDefinition("fixture", "Objetivo", "wraith", 1000), 1, 1000);
            var fight = new CombatScene(g, new CombatState(HeroDefinition.For(HeroKind.Mage), RunContent.StarterDeck(HeroKind.Mage), 3, 1, new[] { foe }), run.OwnedRelics, false, run.RelicSlots, 1); typeof(EnemyState).GetProperty("Intent").SetValue(foe, new EnemyIntent(IntentKind.Attack, 500)); m.Push(fight); Frames(m, g);
            fight.State.EndTurn(); Assert.That(fight.State.Defeat, Is.True); Frames(m, g, 900); Assert.That(m.Top, Is.InstanceOf<DeathScene>()); Assert.That(RunStore.Find(drawer), Is.Null, "defeated");
        }

        [Test] public void ANewRunAsksBeforeTakingThePlaceOfTheKeptOne()
        {
            var (g, m, drawer) = Game(); m.StartRun(Run(4)); Frames(m, g); Press(m, Key.Escape, Key.Down, Key.Down, Key.Down, Key.Return); Frames(m, g, 40); var menu = (MainMenuScene)m.Top;
            Press(m, Key.Down, Key.Return); Assert.That(menu.Asking, Is.True); Frames(m, g); Press(m, Key.Escape); Assert.That((menu.Asking, ReferenceEquals(m.Top, menu)), Is.EqualTo((false, true)));
            Press(m, Key.Return); Press(m, Key.Right, Key.Return); Frames(m, g); Assert.That(m.Top, Is.InstanceOf<CharacterSelectScene>()); Assert.That(RunStore.Find(drawer)?.Run.Floor, Is.EqualTo(4), "nothing is lost until the new one begins"); m.Pop(); Frames(m, g);
            Press(m, Key.Return, Key.Return); Frames(m, g); Assert.That(m.Run?.Floor, Is.EqualTo(4), "or she goes on with the one she had");
        }

        [Test] public void TheEndOfTheGameWaitsTooAndTheInfiniteModeGoesOn()
        {
            var (g, m, drawer) = Game(); var run = Run(RunState.LastFloor); run.ApplyCombatVictory(run.Hp, new List<EnemyState>(), 0, 0, 5, false, true); m.StartRun(run); m.Push(new RunWonScene(g, run)); Frames(m, g);
            var (g2, m2, _) = Game(drawer); Press(m2, Key.Return); Frames(m2, g2); Assert.That(m2.Top, Is.InstanceOf<RunWonScene>()); Press(m2, Key.D1); Frames(m2, g2); Assert.That(m2.Top, Is.InstanceOf<MapScene>()); Assert.That(m2.Run.Floor, Is.EqualTo(6));
            var (g3, m3, _) = Game(drawer); Assert.That(((MainMenuScene)m3.Top).Saved.Title, Does.Contain("modo infinito")); Frames(m3, g3);
        }

        [Test] public void ADamagedFileOrOneOfAnotherVersionNeverStopsTheGame()
        {
            foreach (var text in new[] { "", "{", "[]", "{\"format\": 1}", "{\"format\": 1, \"run\": {}}", "{\"format\": 9, \"run\": {\"floor\": 2}}", "{\"format\": 1, \"run\": {\"floor\": \"x\"}}" })
            { var drawer = new Drawer(); drawer.Files[RunStore.FileName] = text; var (g, m, _) = Game(drawer); Assert.That(((MainMenuScene)m.Top).Saved, Is.Null, text); Frames(m, g); m.StartRun(Run()); Frames(m, g); Assert.That(RunStore.Find(drawer), Is.Not.Null); }
            var kept = new Drawer(); RunStore.Keep(kept, Run(3), "a", 1, 60); var more = kept.Files[RunStore.FileName].Replace("\"format\"", "\"later\": 5, \"format\"").Replace("\"floor\"", "\"unheard_of\": [1, 2], \"floor\""); kept.Files[RunStore.FileName] = more; Assert.That(RunStore.Find(kept)?.Run.Floor, Is.EqualTo(3), "a field that this version does not know is passed over");
            var old = Run(3).CreateSave(); old.rooms = null; old.seenEvents = old.eventFlags = null; old.stories = null; old.events = null; old.bigSacrifice = null; Assert.That(RunState.FromSave(old).Map.Nodes.Count, Is.EqualTo(Run(3).Map.Nodes.Count), "an older one is drawn from its seed");
        }

        [Test] public void ARunOfThePruebasDoesNotTakeThePlaceOfTheKeptOne()
        {
            var (g, m, drawer) = Game(); m.StartRun(Run(3)); Frames(m, g); Press(m, Key.Escape, Key.Down, Key.Down, Key.Down, Key.Return);
            var tries = new StartDeckScene(g, HeroKind.Warrior); m.Push(tries); tries.Play = true; Frames(m, g); Assert.That(m.Top, Is.InstanceOf<MapScene>()); Assert.That(m.Run.HeroKind, Is.EqualTo(HeroKind.Warrior)); Assert.That(RunStore.Find(drawer).Run.Floor, Is.EqualTo(3));
            Press(m, Key.Escape, Key.Up, Key.Return, Key.Down, Key.Return); Assert.That(m.Top, Is.InstanceOf<MainMenuScene>()); Assert.That(RunStore.Find(drawer).Run.Floor, Is.EqualTo(3), "and leaving it does not throw the other away");
        }
    }
}
