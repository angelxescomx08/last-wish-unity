using System;
using System.Collections.Generic;
using System.Linq;
using LastWish.Domain;
using LastWish.Presentation;
using NUnit.Framework;

namespace LastWish.Tests
{
    /// <summary>User, 2026-12-25: «no entendieron bien del todo el tema de la fusión de cartas […] lo de la carta en blanco […] el tema de las habilidades también».</summary>
    public sealed class GuideTests
    {
        private sealed class Drawer : IStorage
        {
            public readonly Dictionary<string, string> Files = new Dictionary<string, string>();
            public string Read(string name) => Files.TryGetValue(name, out var t) ? t : null;
            public void Write(string name, string text) => Files[name] = text;
            public void Delete(string name) => Files.Remove(name);
        }
        [SetUp] public void ResetTuning() => Tuning.Reset();
        [TearDown] public void RestoreTuning() => Tuning.Reset();

        private static GameContext Game(bool teach, IStorage storage = null)
        {
            var render = new NullRender(); var art = new Art(render, new FileAssets()); art.LoadCore();
            return new GameContext(new Canvas(render), art, new SoundPlayer(null), new Preferences { Teach = teach }, storage) { Data = new GameData(new FileAssets()) };
        }
        private static void Frames(SceneManager m, GameContext g, int n) { for (var i = 0; i < n; i++) { m.Update(1 / 60f); g.Time += 1 / 60f; if (i % 10 == 0) { g.Canvas.BeginFrame(); m.Draw(g.Canvas); g.Canvas.EndFrame(); } } }
        private static void Press(SceneManager m, Key key) => m.HandleEvent(new InputEvent(EventType.KeyDown, key: key));
        private static void Click(SceneManager m, float x, float y) { m.HandleEvent(new InputEvent(EventType.MouseDown, x, y, 1)); m.HandleEvent(new InputEvent(EventType.MouseUp, x, y, 1)); }
        private static CombatScene Fight(SceneManager m, GameContext g, HeroKind hero, params string[] foes)
        {
            var run = new RunState(hero, 42, EnemyRoster.Expanded); m.StartRun(run);
            var state = run.CreateCombat(foes.Select((id, i) => EnemyCatalog.Create(id, 1, id + i)).ToList()); state.Invincible = true;
            var scene = new CombatScene(g, state, run.OwnedRelics); m.Push(scene); return scene;
        }

        private static IEnumerable<string> Banners(CombatScene scene) => ((ActionBanners)typeof(CombatScene).GetField("banners", System.Reflection.BindingFlags.Instance | System.Reflection.BindingFlags.NonPublic).GetValue(scene)).Active.Select(b => b.Title);

        [Test] public void EveryPageIsWrittenWhole()
        {
            var g = Game(false); g.Canvas.BeginFrame();
            foreach (var touch in new[] { false, true }) foreach (var lesson in Guide.Lessons)
            {
                Device.Touch = touch; var (need, room) = new GuideOverlay(g, new[] { lesson.Id }).Fit(g.Canvas, lesson);
                Device.Touch = false; Assert.That(need, Is.LessThanOrEqualTo(room), lesson.Id); Assert.That(Guide.PointsOf(lesson, g.Data.Glossary), Is.Not.Empty, lesson.Id);
            }
            g.Canvas.EndFrame();
        }

        [Test] public void TheWordsAreTheOnesOfTheCards()
        {
            var words = Game(false).Data.Glossary.KeywordDefs.Keys.OrderBy(k => k, StringComparer.Ordinal);
            Assert.That(Guide.Keywords.Select(k => k.key).OrderBy(k => k, StringComparer.Ordinal), Is.EqualTo(words));
        }

        [Test] public void TheFirstFightExplainsHowToFightAndOnlyOnce()
        {
            var g = Game(true); var m = new SceneManager(g, new MainMenuScene(g)); Frames(m, g, 5); Assert.That(m.Guide, Is.Null, "nothing in the menu");
            var scene = Fight(m, g, HeroKind.Rogue, "golem"); Frames(m, g, 2);
            Assert.That(m.Guide?.Current.Id, Is.EqualTo(Guide.Fight)); Assert.That(m.Guide.Count, Is.EqualTo(2));
            Press(m, Key.Return); Assert.That(m.Guide.Current.Id, Is.EqualTo(Guide.Cards)); Press(m, Key.Return); Assert.That(m.Guide, Is.Null);
            Frames(m, g, 200); Assert.That(m.Guide, Is.Null, "said once");
            m.Pop(); Fight(m, g, HeroKind.Warrior, "rata"); Frames(m, g, 60); Assert.That(m.Guide, Is.Null, "nor in the next fight");
        }

        [Test] public void WhoDoesNotWantItIsToldNothing()
        {
            var g = Game(false); var m = new SceneManager(g, new MainMenuScene(g)); var scene = Fight(m, g, HeroKind.Mage, "gato"); Frames(m, g, 900);
            Assert.That(m.Guide, Is.Null); Assert.That(scene.NoteText, Is.Null); Assert.That(g.Prefs.Seen, Is.Empty);
        }

        [Test] public void ItCanBeOpenedAgainFromThePauseAndTheMainMenu()
        {
            var g = Game(false); var m = new SceneManager(g, new MainMenuScene(g)); Frames(m, g, 30);
            m.OpenGuide(); Assert.That(m.Guide.Book, Is.True); Assert.That(m.Guide.Count, Is.EqualTo(Guide.Lessons.Count));
            var tab = m.Guide.Tab(true); Click(m, tab.CenterX, tab.CenterY); Assert.That(m.Guide.Current.Id, Is.EqualTo(Guide.Route), "the rooms have their own list");
            var at = Guide.Lessons.ToList().FindIndex(l => l.Id == Guide.Fusion); var row = m.Guide.ListRow(at); Click(m, row.CenterX, row.CenterY); Assert.That(m.Guide.Current.Id, Is.EqualTo(Guide.Fusion));
            Press(m, Key.Escape); Assert.That(m.Guide, Is.Null);
            Fight(m, g, HeroKind.Mage, "golem"); Frames(m, g, 60); Press(m, Key.Escape); Assert.That(m.Pause, Is.Not.Null);
            Press(m, Key.Down); Press(m, Key.Down); Press(m, Key.Return); Assert.That(m.Guide?.Book, Is.True);
            Click(m, m.Guide.NextButton.CenterX, m.Guide.NextButton.CenterY); Assert.That(m.Guide, Is.Null);
        }

        /// <summary>User, 2026-12-26: «agregar tutoriales a los que faltan […] al tesoro y al mejora, creo, y bueno, todo en general […] solo una vez […] y que se pueda volver a ver».</summary>
        [Test] public void EveryRoomIsExplainedTheFirstTimeAndOnlyOnce()
        {
            var g = Game(true); var m = new SceneManager(g, new MainMenuScene(g)); var run = new RunState(HeroKind.Mage, 42, EnemyRoster.Expanded); run.GainGold(900); m.StartRun(run); Frames(m, g, 2);
            Assert.That((m.Guide?.Current.Id, m.Guide?.Count), Is.EqualTo((Guide.Route, 1)), "the map, and nothing else with it"); Press(m, Key.Return); Frames(m, g, 120); Assert.That(m.Guide, Is.Null, "one page and to play");
            var offers = RunContent.Relics.Take(3).Select(r => new RelicOffer(r)).ToList();
            var rooms = new (string page, Func<Scene> scene)[] { (Guide.Treasure, () => new TreasureScene(g, run, offers)), (Guide.Upgrade, () => new WarlockScene(g, run)), (Guide.Shop, () => new ShopScene(g, run)),
                (Guide.Gacha, () => new GachaScene(g, run)), (Guide.Purge, () => new PurgeScene(g, run)), (Guide.Camp, () => new CampScene(g, run)), (Guide.Fusion, () => new FusionScene(g, run)) };
            foreach (var (page, make) in rooms)
            {
                m.Push(make()); Frames(m, g, 3); Assert.That((m.Guide?.Current.Id, m.Guide?.Count, m.Guide?.Book), Is.EqualTo((page, 1, (bool?)false)), page);
                Click(m, m.Guide.NextButton.CenterX, m.Guide.NextButton.CenterY); Frames(m, g, 200); Assert.That(m.Guide, Is.Null, page + " is said once");
                Press(m, Key.Escape); Assert.That(m.Pause, Is.Not.Null, page); Press(m, Key.Down); Press(m, Key.Down); Press(m, Key.Return); Assert.That((m.Guide?.Book, m.Guide?.Current.Id), Is.EqualTo(((bool?)true, page)), "the pause menu opens the book on the page of the room");
                Press(m, Key.Escape); m.Pop(); m.Push(make()); Frames(m, g, 30); Assert.That(m.Guide, Is.Null, page + ": nor the second time"); m.Pop(); Frames(m, g, 5); if (m.Guide != null) { Assert.That(m.Guide.Count, Is.EqualTo(1)); Press(m, Key.Return); }
            }
        }

        /// <summary>User, 2026-12-26: «creo que se me metió una en el mazo porque creo que nada más tenía una». A seed that blooms (or a wolf that grows) is shown, with what it was, before anything else.</summary>
        [Test] public void ACardThatTurnsIntoAnotherIsShown()
        {
            var g = Game(false); var m = new SceneManager(g, new MainMenuScene(g)); var run = new RunState(HeroKind.Mage, 42, EnemyRoster.Expanded); run.AddCard(RunContent.CardById(UniqueContent.Seed).WithGrowth(UniqueContent.SeedWins - 1)); m.StartRun(run); Frames(m, g, 2);
            var cards = run.Deck.Count; var state = run.CreateCombat(new[] { EnemyCatalog.Create("rata", 1, "r") }); var scene = new CombatScene(g, state, run.OwnedRelics); m.Push(scene); Frames(m, g, 30);
            state.Enemies[0].LoseHp(state.Enemies[0].Hp); for (var i = 0; i < 80 && m.Changed == null; i++) { if (i % 8 == 7 && !scene.CombatWon) Press(m, Key.E); Frames(m, g, 10); }
            Assert.That(m.Changed, Is.Not.Null); Assert.That((m.Changed.Before.Id, m.Changed.Now), Is.EqualTo((UniqueContent.Seed, run.LastBloom))); Assert.That(run.Deck.Count, Is.EqualTo(cards), "it takes the place of the seed");
            Assert.That(run.Deck.Any(c => c.Id == UniqueContent.Seed), Is.False); Frames(m, g, 60); Assert.That(m.Changed, Is.Not.Null, "until it is read"); Press(m, Key.Return); Assert.That(m.Changed, Is.Null); Assert.That(m.Top, Is.InstanceOf<CombatRewardScene>());
            foreach (var (young, grown) in new[] { (BreakerContent.Pup, BreakerContent.Wolf), (BreakerContent.Wolf, BreakerContent.Fenrir), (BreakerContent.Spark, BreakerContent.WiseSpark) }) Assert.That(BreakerContent.GrowsInto(young), Is.EqualTo(grown)); Assert.That(BreakerContent.GrowsInto(BreakerContent.Fenrir), Is.Null);
        }

        /// <summary>The page of the reward waits until there is something to choose.</summary>
        [Test] public void TheRewardIsExplainedWhenTheCardsAreOut()
        {
            var g = Game(true); foreach (var l in Guide.Lessons) if (l.Id != Guide.Spoils) g.Prefs.Seen[l.Id] = 1; var m = new SceneManager(g, new MainMenuScene(g)); var run = new RunState(HeroKind.Rogue, 7, EnemyRoster.Expanded); m.StartRun(run); Frames(m, g, 5);
            var room = new CombatRewardScene(g, run, 30, RunContent.Cards.Take(3).Select(c => new OfferedCard(c, false)).ToList(), null); m.Push(room); Frames(m, g, 2); Assert.That(m.Guide, Is.Null);
            for (var i = 0; i < 60 && m.Guide == null; i++) Frames(m, g, 10); Assert.That(m.Guide?.Current.Id, Is.EqualTo(Guide.Spoils)); Assert.That(room.CurrentStep.Kind, Is.EqualTo(RewardStepKind.Card));
        }

        /// <summary>Every page of the book is reached, and its two lists stay inside the panel, clear of each other and big enough for a finger.</summary>
        [Test] public void TheBookHoldsEveryPage()
        {
            var g = Game(false); var m = new SceneManager(g, new MainMenuScene(g)); m.OpenGuide(); var seen = new HashSet<string>();
            for (var i = 0; i < Guide.Lessons.Count; i++)
            {
                var tab = m.Guide.Tab(Guide.Lessons[i].Room); Click(m, tab.CenterX, tab.CenterY); var row = m.Guide.ListRow(i); Assert.That(m.Guide.Listed(i), Is.True); Assert.That(row.H, Is.GreaterThanOrEqualTo(44)); Assert.That(row.Bottom, Is.LessThanOrEqualTo(m.Guide.Panel.Bottom - 16), Guide.Lessons[i].Id);
                Assert.That(row.Y, Is.GreaterThanOrEqualTo(tab.Bottom)); Click(m, row.CenterX, row.CenterY); Assert.That(m.Guide.Current.Id, Is.EqualTo(Guide.Lessons[i].Id)); seen.Add(m.Guide.Current.Id); Frames(m, g, 11);
                Assert.That(g.Art.HasIcon(m.Guide.Current.Icon), Is.True, m.Guide.Current.Icon); foreach (var (icon, _) in Guide.PointsOf(m.Guide.Current, g.Data.Glossary)) Assert.That(g.Art.HasIcon(icon), Is.True, icon);
            }
            Assert.That(seen.Count, Is.EqualTo(Guide.Lessons.Count));
            Assert.That(new RunState(HeroKind.Mage, 1, EnemyRoster.Expanded).PackPicks(ChromaKind.Golden), Is.EqualTo(2), "what the page of the shop says");
        }

        [Test] public void WhatWasExplainedIsRemembered()
        {
            var drawer = new Drawer(); Assert.That(Preferences.Load(drawer).Teach, Is.True, "a new player is told");
            var g = Game(true, drawer); Assert.That(Guide.FirstTime(g, "enemigo:gato", 2), Is.True); Assert.That(Guide.FirstTime(g, "enemigo:gato", 2), Is.True); Assert.That(Guide.FirstTime(g, "enemigo:gato", 2), Is.False);
            var again = Preferences.Load(drawer); Assert.That(again.Teach, Is.True); Assert.That(again.Seen["enemigo:gato"], Is.EqualTo(2));
            again.Teach = false; again.Save(drawer); Assert.That(Preferences.Load(drawer).Teach, Is.False);
        }

        /// <summary>A word of the hand gets its note, a touch takes it away and does nothing else, and it never stops a card.</summary>
        [Test] public void AWordIsExplainedWhenItsCardComesOut()
        {
            var g = Game(true); foreach (var l in Guide.Lessons) g.Prefs.Seen[l.Id] = 1;
            var m = new SceneManager(g, new MainMenuScene(g)); var scene = Fight(m, g, HeroKind.Rogue, "golem"); Frames(m, g, 60);
            var hand = (List<CardDefinition>)typeof(CombatState).GetField("hand", System.Reflection.BindingFlags.Instance | System.Reflection.BindingFlags.NonPublic).GetValue(scene.State);
            hand.Clear(); hand.Add(RunContent.StarterDeck(HeroKind.Rogue).First(c => c.Name == "Finta").Copy());
            Frames(m, g, 600); Assert.That(scene.NoteText, Does.StartWith("Combo: ")); Assert.That(g.Prefs.Seen.ContainsKey("palabra:combo"), Is.True);
            var turn = scene.State.Turn; Click(m, scene.NoteRect.CenterX, scene.NoteRect.CenterY); Assert.That(scene.NoteText, Is.Null); Assert.That(scene.State.Hand.Count, Is.EqualTo(1)); Assert.That(scene.State.Turn, Is.EqualTo(turn));
            Frames(m, g, 300); Assert.That(scene.NoteText, Is.Null, "said once");
        }

        /// <summary>The rule of a normal enemy is said the first two times it is met; the one of a boss, always.</summary>
        [Test] public void TheRulesOfTheEnemiesAreSaid()
        {
            var g = Game(true); foreach (var l in Guide.Lessons) g.Prefs.Seen[l.Id] = 1; var m = new SceneManager(g, new MainMenuScene(g));
            bool Said(string foe) { var scene = Fight(m, g, HeroKind.Warrior, foe); var said = false; for (var i = 0; i < 12 && !said; i++) { Frames(m, g, 10); said = Banners(scene).Contains(EnemyCatalog.Definition(foe).Name); } m.Pop(); return said; }
            Assert.That(new[] { Said("gato"), Said("gato"), Said("gato") }, Is.EqualTo(new[] { true, true, false }));
            Assert.That(new[] { Said("inquisidor"), Said("inquisidor"), Said("inquisidor") }, Is.EqualTo(new[] { true, true, true }));
        }

        /// <summary>Before paying, La Alquimista says what the two cards become, and her sums add up.</summary>
        [Test] public void FusionSaysWhatItDoesWithItsOwnNumbers()
        {
            var g = Game(false); var sums = 0;
            foreach (var hero in new[] { HeroKind.Warrior, HeroKind.Mage, HeroKind.Rogue })
            {
                var count = RunContent.StarterDeck(hero).Count;
                for (var a = 0; a < count; a++) for (var b = a + 1; b < count; b++)
                {
                    var run = new RunState(hero, 5, EnemyRoster.Expanded); run.GainGold(5000); var room = new FusionScene(g, run); room.Pick(a); room.Pick(b); var notes = room.Notes(); if (notes.Count == 0) continue;
                    Assert.That(notes[0].text, Does.StartWith("Hace lo de las dos y cuesta "));
                    foreach (var (text, _) in notes)
                    {
                        var parts = text.Split('='); if (parts.Length != 2) continue; sums++;
                        int[] Numbers(string t) => System.Text.RegularExpressions.Regex.Matches(t, "[0-9]+").Cast<System.Text.RegularExpressions.Match>().Select(x => int.Parse(x.Value)).ToArray();
                        Assert.That(Numbers(parts[1]).Sum(), Is.EqualTo(Numbers(parts[0]).Single()), text);
                    }
                }
            }
            Assert.That(sums, Is.GreaterThan(10));
        }
    }
}
