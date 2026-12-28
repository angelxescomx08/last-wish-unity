using System;
using System.Collections.Generic;
using System.Linq;
using System.Reflection;
using LastWish.Domain;
using LastWish.Presentation;
using NUnit.Framework;

namespace LastWish.Tests
{
    /// <summary>
    /// User, 2026-12-24: «para ver el piso en donde estás en combate; que puedas seleccionar cartas aun cuando hay animación de otra jugándose, simplemente
    /// que se apilen las animaciones; que los efectos que se vayan mejorando se vea visualmente que van mejorando; hay que bajar las probabilidades de
    /// cartas raras y doradas junto con reliquias porque salen muchas».
    /// </summary>
    public sealed class FlowAndGrowthTests
    {
        private const BindingFlags F = BindingFlags.Instance | BindingFlags.NonPublic | BindingFlags.Public;
        [SetUp] public void ResetTuning() => Tuning.Reset();
        [TearDown] public void RestoreTuning() => Tuning.Reset();

        private static GameContext game;
        private static GameContext Game()
        {
            if (game != null) return game;
            var render = new NullRender(); var art = new Art(render, new FileAssets()); art.LoadCore();
            return game = new GameContext(new Canvas(render), art, new SoundPlayer(null), new Preferences(), null) { Data = new GameData(new FileAssets()) };
        }
        private static IEnumerable<CardDefinition> EveryCard()
        {
            foreach (var c in RunContent.Cards) yield return c;
            foreach (var hero in new[] { HeroKind.Warrior, HeroKind.Mage, HeroKind.Rogue })
                foreach (var c in RunContent.StarterDeck(hero).GroupBy(c => c.Id).Select(x => x.First())) yield return c;
        }
        private static CardDefinition Card(string id) => EveryCard().First(c => c.Id == id).Copy();

        private static CombatScene Fight(HeroKind hero, string[] foes, int depth, params string[] cards)
        {
            var run = new RunState(hero, 42, EnemyRoster.Expanded);
            var enemies = foes.Select((id, i) => EnemyCatalog.Create(id, depth, id + i)).ToList();
            var state = run.CreateCombat(enemies);
            state.Invincible = true;
            var scene = new CombatScene(Game(), state, run.OwnedRelics, floor: 7);
            Frames(scene, 40);
            var hand = (List<CardDefinition>)typeof(CombatState).GetField("hand", F).GetValue(state);
            hand.Clear(); foreach (var id in cards) hand.Add(Card(id));
            typeof(CombatState).GetProperty("Mana").SetValue(state, (Big)20);
            Frames(scene, 30);
            return scene;
        }
        private static void Draw(CombatScene scene) { var g = Game(); g.Canvas.BeginFrame(); scene.Draw(g.Canvas); g.Canvas.EndFrame(); }
        private static void Frames(CombatScene scene, int n, Action each = null) { for (var i = 0; i < n; i++) { scene.Update(1f / 60f); if (each != null || i % 10 == 0) Draw(scene); each?.Invoke(); } }
        private static void Play(CombatScene scene, int index, int? target) => typeof(CombatScene).GetMethod("DoPlayCard", F).Invoke(scene, new object[] { index, target });
        private static void EndTurn(CombatScene scene) => typeof(CombatScene).GetMethod("DoEndTurn", F).Invoke(scene, null);
        private static T Get<T>(CombatScene scene, string field) => (T)typeof(CombatScene).GetField(field, F).GetValue(scene);
        private static T Call<T>(CombatScene scene, string method, params object[] args) => (T)typeof(CombatScene).GetMethod(method, F).Invoke(scene, args);
        private static void Click(CombatScene scene, float x, float y) { scene.HandleEvent(new InputEvent(EventType.MouseDown, x, y, 1)); scene.HandleEvent(new InputEvent(EventType.MouseUp, x, y, 1)); }

        /// <summary>The life each enemy's bar shows now.</summary>
        private static Big[] Bars(CombatScene scene)
        {
            var shown = Get<List<(Big hp, Big block)>>(scene, "shownEnemies");
            return scene.State.Enemies.Select((e, i) => shown != null && i < shown.Count ? shown[i].hp : e.Hp).ToArray();
        }

        // ------------------------------------------------------------------ the floor

        /// <summary>A run in its first fight, inside the whole game: the buttons over a scene are the manager's.</summary>
        private static (SceneManager m, CombatScene scene) InARun()
        {
            var run = new RunState(HeroKind.Rogue, 5, EnemyRoster.Expanded); var m = new SceneManager(Game(), new MainMenuScene(Game(), false, false)); m.StartRun(run);
            run.EnterRoom(run.Map.AvailableNodes().First(n => n.Kind == RoomKind.Combat).Id);
            var state = run.CreateCombat(new List<EnemyState> { EnemyCatalog.Create("rata", 1, "a"), EnemyCatalog.Create("sapo", 1, "b") }); var scene = new CombatScene(Game(), state, run.OwnedRelics, floor: run.Floor);
            m.Push(scene); Run(m, 90); return (m, scene);
        }
        private static void Run(SceneManager m, int frames) { var c = Game().Canvas; for (var i = 0; i < frames; i++) { m.Update(1f / 60f); c.BeginFrame(); m.Draw(c); c.EndFrame(); } }
        private static void Press(SceneManager m, Key key) => m.HandleEvent(new InputEvent(EventType.KeyDown, key: key));
        private static void Click(SceneManager m, float x, float y, int button = 1) { m.HandleEvent(new InputEvent(EventType.MouseMove, x, y)); m.HandleEvent(new InputEvent(EventType.MouseDown, x, y, button)); m.HandleEvent(new InputEvent(EventType.MouseUp, x, y, button)); }

        [Test] public void NothingInTheTopBarCoversAnythingElse()
        {
            var scene = Fight(HeroKind.Warrior, new[] { "rata" }, 1, "a_furia"); Draw(scene); Assert.That(scene.Floor, Is.EqualTo(7));
            var boxes = new List<(string name, RectF r)>
            {
                ("relics", Get<IRect>(scene, "relicCollectionRect")), ("pause", PauseMenu.PauseButtonRect(scene).Value), ("hero", PauseMenu.StatsButtonRect(scene).Value), ("map", PauseMenu.MapButtonRect(scene).Value),
                ("draw", Get<IRect>(scene, "drawInfoRect")), ("end turn", Get<IRect?>(scene, "endTurnRect").Value), ("turn", new RectF((int)typeof(CombatScene).GetField("TurnX", F | BindingFlags.Static).GetRawConstantValue() - 56, 16, 112, 36)),
            };
            foreach (var (name, r) in boxes) { Assert.That(r.X >= 0 && r.Right <= Canvas.Width && r.Y >= 0 && r.Bottom <= 60, Is.True, name); foreach (var (other, o) in boxes) if (name != other) Assert.That(r.Right <= o.X || o.Right <= r.X, Is.True, name + " over " + other); }
        }

        [Test] public void TheMapIsLookedAtInTheMiddleOfAFight()
        {
            var (m, scene) = InARun(); var button = PauseMenu.MapButtonRect(scene).Value; var state = scene.State; var before = (state.Turn, state.Hp, state.Hand.Count); var room = m.Run.CurrentRoomId; Assert.That(room, Is.Not.Null);
            var ways = new (string name, Action close)[]
            {
                ("M", () => Press(m, Key.M)), ("Esc", () => Press(m, Key.Escape)), ("right click", () => Click(m, 640, 400, 3)), ("the button", () => Click(m, MapPeek.BackRect.CenterX, MapPeek.BackRect.CenterY)),
            };
            foreach (var (name, close) in ways)
                foreach (var byKey in new[] { true, false })
                {
                    if (byKey) Press(m, Key.M); else Click(m, button.CenterX, button.CenterY);
                    Assert.That(m.MapPeek, Is.Not.Null, name); Run(m, 30);
                    foreach (var r in ((Dictionary<string, IRect>)typeof(MapScene).GetField("nodeRects", F).GetValue(m.MapPeek.Map)).Values.ToArray()) { Click(m, r.CenterX, r.CenterY); Run(m, 1); }
                    Press(m, Key.Return); Press(m, Key.Space); Press(m, Key.E); Run(m, 60);
                    Assert.That(m.Top, Is.SameAs(scene), "nobody leaves the fight through its map"); Assert.That(m.Run.CurrentRoomId, Is.EqualTo(room)); Assert.That((state.Turn, state.Hp, state.Hand.Count), Is.EqualTo(before), "the fight waits");
                    Assert.That(m.MapPeek, Is.Not.Null); close(); Assert.That(m.MapPeek, Is.Null, name); Assert.That(m.Pause, Is.Null, name); Run(m, 5);
                }
            Assert.That(PauseMenu.MapButtonRect(new MapScene(Game(), m.Run)), Is.Null, "only a fight needs it");
        }

        /// <summary>User, 2026-12-28: «cuando estás en un lugar puedes consultar el mapa y salirte». In every room, as many times as she wants.</summary>
        [Test] public void TheMapIsLookedAtFromAnyRoomAsManyTimesAsSheWants()
        {
            var run = new RunState(HeroKind.Mage, 11, EnemyRoster.Expanded); var g = Game(); var m = new SceneManager(g, new MainMenuScene(g, false, false)); m.StartRun(run); run.EnterRoom(run.Map.AvailableNodes().First().Id); var room = run.CurrentRoomId;
            foreach (var place in new Func<Scene>[] { () => new ShopScene(g, run), () => new ShopScene(g, run, ShopKind.Packs), () => new WarlockScene(g, run), () => new FusionScene(g, run), () => new GachaScene(g, run), () => new PurgeScene(g, run), () => new CampScene(g, run), () => new EventScene(g, run, room) })
            {
                var scene = place(); var name = scene.GetType().Name; m.Push(scene); Run(m, 40); var gold = run.Gold;
                for (var time = 0; time < 3; time++)
                {
                    var button = PauseMenu.MapButtonRect(m.Top); Assert.That(button.HasValue, Is.True, name); if (time == 1) Press(m, Key.M); else Click(m, button.Value.CenterX, button.Value.CenterY);
                    Assert.That(m.MapPeek, Is.Not.Null, name + " " + time); Run(m, 20); foreach (var r in ((Dictionary<string, IRect>)typeof(MapScene).GetField("nodeRects", F).GetValue(m.MapPeek.Map)).Values.ToArray()) Click(m, r.CenterX, r.CenterY);
                    if (time == 1) Press(m, Key.Escape); else Click(m, MapPeek.BackRect.CenterX, MapPeek.BackRect.CenterY); Assert.That(m.MapPeek, Is.Null, name); Run(m, 5);
                    Assert.That(m.Top, Is.SameAs(scene), name + ": back where she was"); Assert.That((run.CurrentRoomId, run.Gold), Is.EqualTo((room, gold)), name);
                }
                m.Pop();
            }
        }

        // ------------------------------------------------------------------ plays pile up

        [Test] public void AnotherCardIsPlayedInTheMiddleOfAGoldenOne()
        {
            foreach (var wait in new[] { 2, 20, 45, 70 })
            {
                var scene = Fight(HeroKind.Warrior, new[] { "rata", "sapo" }, 16, "a_furia", "a_patada", "a_furia"); var state = scene.State;
                ((List<CardDefinition>)typeof(CombatState).GetField("hand", F).GetValue(state))[0] = Card("a_furia").WithChroma(ChromaKind.Golden); Frames(scene, 5);
                var last = Bars(scene); var full = last.ToArray();
                void Falls() { var now = Bars(scene); for (var i = 0; i < now.Length; i++) { Assert.That(now[i], Is.LessThanOrEqualTo(last[i]), "a bar never climbs back"); Assert.That(now[i], Is.GreaterThanOrEqualTo(state.Enemies[i].Hp)); } last = now; }
                Play(scene, 0, 0); Assert.That(state.Enemies[0].Hp, Is.LessThan(full[0]), "the rules have resolved it"); Assert.That(Bars(scene), Is.EqualTo(full), "no blow has landed yet");
                Frames(scene, wait, Falls); Assert.That(scene.PresentationBusy, Is.True);
                var hand = state.Hand.Count; Play(scene, 0, 1); Assert.That(state.Hand.Count, Is.EqualTo(hand - 1), "nobody waits"); Falls();
                Frames(scene, 6, Falls); Play(scene, 0, 0); Assert.That(state.Hand.Count, Is.EqualTo(hand - 2)); Falls();
                Frames(scene, 300, Falls);
                Assert.That(Bars(scene), Is.EqualTo(state.Enemies.Select(e => e.Hp).ToArray()), "the bars end on the real numbers"); Assert.That(scene.PresentationBusy, Is.False);
            }
        }

        [Test] public void SeveralGoldenCardsAreReplayedAtOnce()
        {
            var scene = Fight(HeroKind.Rogue, new[] { "rata", "sapo", "cuervo" }, 16); var state = scene.State; var hand = (List<CardDefinition>)typeof(CombatState).GetField("hand", F).GetValue(state);
            foreach (var chroma in new[] { ChromaKind.Diamond, ChromaKind.Golden, ChromaKind.Diamond }) hand.Add(Card("ep_tormenta_veneno").WithChroma(chroma)); hand.Add(Card("a_furia").WithChroma(ChromaKind.Golden)); Frames(scene, 5);
            for (var k = 0; k < 4; k++) { Play(scene, 0, 0); Frames(scene, 8); }
            Assert.That(state.Hand.Count, Is.Zero); Assert.That(Get<System.Collections.ICollection>(scene, "behind").Count, Is.EqualTo(3));
            Frames(scene, 420); Assert.That(scene.PresentationBusy, Is.False); Assert.That(Bars(scene), Is.EqualTo(state.Enemies.Select(e => e.Hp).ToArray()));
            Assert.That(typeof(CombatScene).GetField("shownStatuses", F).GetValue(scene), Is.Null, "the badges are the real ones");
        }

        [Test] public void EndingTheTurnWaitsForWhatIsBeingShownAndACardTakesItBack()
        {
            var scene = Fight(HeroKind.Warrior, new[] { "rata" }, 16, "a_furia", "a_golpe_pesado"); var state = scene.State; var turn = state.Turn;
            ((List<CardDefinition>)typeof(CombatState).GetField("hand", F).GetValue(state))[0] = Card("a_furia").WithChroma(ChromaKind.Golden); Frames(scene, 5);
            Play(scene, 0, 0); Frames(scene, 5); Call<object>(scene, "AskEndTurn");
            Assert.That(state.Turn, Is.EqualTo(turn)); Assert.That(Get<bool>(scene, "endQueued"), Is.True);
            Call<object>(scene, "PickCard", 0, null); Assert.That(Get<bool>(scene, "endQueued"), Is.False, "she has thought better of it");
            Get<CardPlayInput>(scene, "play").Cancel(); Call<object>(scene, "AskEndTurn"); Frames(scene, 240);
            Assert.That(state.Turn, Is.EqualTo(turn + 1)); Assert.That(Get<bool>(scene, "endQueued"), Is.False);
        }

        [Test] public void SheDrawsWhileHerPowersAct()
        {
            var scene = Fight(HeroKind.Rogue, new[] { "rata", "sapo" }, 16, "r_tormenta_de_acero", "r_maestra_de_dagas"); var state = scene.State;
            while (state.Hand.Count > 0) { Play(scene, 0, 0); Frames(scene, 20); }
            Frames(scene, 120); Call<object>(scene, "AskEndTurn"); for (var i = 0; i < 1500 && scene.TurnPlaying; i++) scene.Update(1f / 60f);
            var frames = 0; var input = Get<CardPlayInput>(scene, "play");
            while (!input.Active && frames < 120) { scene.Update(1f / 60f); frames++; scene.HandleEvent(new InputEvent(EventType.KeyDown, key: Key.D1)); }
            Assert.That(input.Active, Is.True); Assert.That(frames, Is.LessThan(75), "she already picks a card"); Assert.That(Get<float>(scene, "enemyPhase"), Is.GreaterThan(0), "while her powers are still acting");
            input.Cancel(); var hand = state.Hand.Count; Play(scene, 0, 0); Assert.That(state.Hand.Count, Is.LessThan(hand + 1)); Frames(scene, 300);
            Assert.That(Bars(scene), Is.EqualTo(state.Enemies.Select(e => e.Hp).ToArray()));
        }

        // ------------------------------------------------------------------ what grows is seen growing

        [Test] public void MightIsHowManyTimesItHasDoubled()
        {
            Assert.That(CombatScene.Might(6, 6), Is.EqualTo(0)); Assert.That(CombatScene.Might(3, 6), Is.EqualTo(0)); Assert.That(CombatScene.Might(12, 6), Is.EqualTo(1).Within(.001)); Assert.That(CombatScene.Might(48, 6), Is.EqualTo(3).Within(.001));
            Assert.That(CombatScene.Might(Big.Scaled(1, 500), 6), Is.EqualTo(CombatFx.TopMight)); Assert.That(CombatScene.Might(0, 0), Is.EqualTo(0));
            for (var m = 0f; m < CombatFx.TopMight; m += .5f) Assert.That(CombatFx.BladesOf(m + .5f), Is.GreaterThan(CombatFx.BladesOf(m)), "more blades");
            Assert.That(Enumerable.Range(0, 7).Select(m => PowerBar.Studs(m)), Is.EqualTo(new[] { 0, 2, 3, 4, 5, 5, 5 }));
        }

        [Test] public void NoCardLooksGrownTheFirstTime()
        {
            foreach (HeroKind hero in Enum.GetValues(typeof(HeroKind)))
            {
                var scene = Fight(hero, new[] { "rata" }, 16); var state = scene.State;
                foreach (var card in RunContent.Cards.Where(c => c.Damage.Value > 0 && c.Id != "a_filo_de_las_profundidades" && c.Id != "a_muerte_subita"))   // the first does look grown on floor 16 (it has doubled on the way down) and the second hits three times as hard here, with nothing else in the hand
                {
                    var face = Call<Big>(scene, "ReadyDamage", card) + state.CardBonuses(card).Item1;
                    Assert.That(Call<float>(scene, "MightOfBlow", card, Call<uint>(scene, "Ready", card, (int?)0), face, face), Is.LessThan(.55f), hero + " " + card.Id);
                }
            }
        }

        [Test] public void TheRainOfBladesGrowsTurnAfterTurn()
        {
            var scene = Fight(HeroKind.Rogue, new[] { "rata", "sapo" }, 24, "r_tormenta_de_acero"); var state = scene.State; Play(scene, 0, 0); Frames(scene, 60);
            var bar = Get<PowerBar>(scene, "powerBar"); var seen = new List<float>();
            for (var turn = 0; turn < 7; turn++) { Call<object>(scene, "AskEndTurn"); for (var i = 0; i < 1500 && scene.TurnPlaying; i++) scene.Update(1f / 60f); Frames(scene, 150); seen.Add(bar.MightOf("r_tormenta_de_acero")); }
            Assert.That(seen[0], Is.EqualTo(0), "as printed"); for (var i = 1; i < seen.Count; i++) Assert.That(seen[i], Is.GreaterThan(seen[i - 1])); Assert.That(PowerBar.Studs(seen[seen.Count - 1]), Is.GreaterThanOrEqualTo(3));
        }

        // ------------------------------------------------------------------ rare is rare

        [Test] public void RareCardsAndGoldensAreRare()
        {
            foreach (HeroKind hero in Enum.GetValues(typeof(HeroKind)))
            {
                int cards = 0, rare = 0, golden = 0, five = 0, relics = 0, rareRelics = 0, goldenRelics = 0;
                for (var seed = 1; seed <= 400; seed++)
                {
                    var run = new RunState(hero, seed, EnemyRoster.Expanded);
                    foreach (var o in run.PickRewardCards("r" + seed)) { cards++; if (o.Card.Rarity >= 3) rare++; if (o.Card.Rarity == 5) five++; if (o.Card.Chroma == ChromaKind.Golden) golden++; }
                    foreach (var o in run.PickShopStock().relics) { relics++; if (o.Definition.Rarity >= 3) rareRelics++; if (o.Chroma == ChromaKind.Golden) goldenRelics++; }
                }
                Assert.That((double)rare / cards, Is.InRange(.08, .24), hero + ": Rara or better"); Assert.That((double)five / cards, Is.LessThan(.02)); Assert.That((double)golden / cards, Is.LessThan(.045));
                Assert.That((double)rareRelics / relics, Is.InRange(.05, .30), hero + ": relics"); Assert.That((double)goldenRelics / relics, Is.LessThan(.07));
            }
        }

        [Test] public void ABossLeavesBetterRelicsThanAChest()
        {
            double Mean(Func<RunState, IEnumerable<RelicOffer>> pick) => Enumerable.Range(1, 300).SelectMany(s => pick(new RunState(HeroKind.Warrior, s, EnemyRoster.Expanded))).Average(o => (double)o.Definition.Rarity);
            Assert.That(Mean(r => r.PickBossRelics()), Is.GreaterThan(Mean(r => r.PickShopStock().relics) + .1));
        }
    }
}
