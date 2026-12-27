using System;
using System.Collections.Generic;
using System.Linq;
using LastWish.Domain;
using LastWish.Presentation;
using NUnit.Framework;

namespace LastWish.Tests
{
    /// <summary>
    /// User, 2026-12-25: «quiero que en el apartado que te permite cambiar las estadísticas haya un botón de reseteo […]; añadirle un selector de cartas para
    /// empezar y ver cómo son las sinergias […]; un apartado para ver la colección y otro para armarte tu mazo inicial».
    /// </summary>
    public sealed class TryingThingsOutTests
    {
        private sealed class MemoryStorage : IStorage
        {
            public readonly Dictionary<string, string> Files = new Dictionary<string, string>();
            public string Read(string name) => Files.TryGetValue(name, out var t) ? t : null;
            public void Write(string name, string text) => Files[name] = text;
            public void Delete(string name) => Files.Remove(name);
        }

        private static Art art; private static GameData data; private static Canvas canvas;
        private MemoryStorage storage;
        private GameContext Game()
        {
            if (art == null) { var render = new NullRender(); art = new Art(render, new FileAssets()); art.LoadCore(); data = new GameData(new FileAssets()); canvas = new Canvas(render); }
            storage = new MemoryStorage();
            return new GameContext(canvas, art, new SoundPlayer(null), new Preferences(), storage) { Data = data };
        }

        [SetUp] public void ResetTuning() => Tuning.Reset();
        [TearDown] public void RestoreTuning() => Tuning.Reset();

        private static void Press(Scene s, Key key, bool shift = false) => s.HandleEvent(new InputEvent(EventType.KeyDown, key: key, shift: shift));
        private static void Click(Scene s, RectF r, int button = 1, bool shift = false)
        {
            s.HandleEvent(new InputEvent(EventType.MouseMove, r.CenterX, r.CenterY)); s.HandleEvent(new InputEvent(EventType.MouseDown, r.CenterX, r.CenterY, button, shift: shift));
            s.HandleEvent(new InputEvent(EventType.MouseUp, r.CenterX, r.CenterY, button));
        }
        private static void Type(Scene s, string text) { foreach (var c in text) s.HandleEvent(new InputEvent(EventType.Text, ch: c)); }
        private static void Draw(Scene s, int frames = 1) { for (var i = 0; i < frames; i++) { s.Update(1f / 60f); canvas.BeginFrame(); s.Draw(canvas); canvas.EndFrame(); } }
        private static string[] Codes(IEnumerable<CardDefinition> deck) => deck.Select(RunContent.CodeOf).OrderBy(c => c, StringComparer.Ordinal).ToArray();

        // ------------------------------------------------------------------ the starting deck in the rules

        [Test] public void EveryCardHasACodeThatBringsItBack()
        {
            foreach (var card in RunContent.Cards.Concat(RunContent.StarterCards))
                foreach (var made in new[] { card, card.Upgrade(), card.WithChroma(ChromaKind.Golden), card.Upgrade().WithChroma(ChromaKind.Diamond) })
                {
                    var back = RunContent.FromCode(RunContent.CodeOf(made)); Assert.That(back, Is.Not.Null, card.Id);
                    Assert.That((back.Id, back.Name, back.Upgraded, back.Chroma, back.Cost), Is.EqualTo((made.Id, made.Name, made.Upgraded, made.Chroma, made.Cost)));
                }
            foreach (var wrong in new[] { null, "", "no_existe", "a_furia:rosa", "a_furia:7", "+", ":golden" }) Assert.That(RunContent.FromCode(wrong), Is.Null, wrong ?? "null");
        }

        [Test] public void ARunStartsWithTheDeckOfThePlayer()
        {
            var cards = new[] { "a_furia", "a_furia+", "r_tormenta_de_acero:golden" }.Select(RunContent.FromCode).ToArray();
            Tuning.Current.SetStartDeck(HeroKind.Mage, cards);
            var run = new RunState(HeroKind.Mage, 3, EnemyRoster.Expanded); Assert.That(Codes(run.Deck), Is.EqualTo(Codes(cards)));
            Assert.That(run.Deck.All(c => cards.All(o => !ReferenceEquals(o, c))), Is.True, "copies: one run cannot change the next one");
            Assert.That(Codes(new RunState(HeroKind.Rogue, 3, EnemyRoster.Expanded).Deck), Is.EqualTo(Codes(RunContent.StarterDeck(HeroKind.Rogue))), "the others keep theirs");
            Assert.That(new PowerTracker(run, "x").Record.Tuned, Is.True, "it does not count for the balance"); Assert.That(new PowerTracker(new RunState(HeroKind.Rogue, 3), "x").Record.Tuned, Is.False);
            Tuning.Current.SetStartDeck(HeroKind.Mage, RunContent.StarterDeck(HeroKind.Mage)); Assert.That(Tuning.Current.HasStartDeck(HeroKind.Mage), Is.False, "her own cards are her normal start");
            Tuning.Current.SetStartDeck(HeroKind.Mage, new CardDefinition[0]); Assert.That(new RunState(HeroKind.Mage, 3).Deck.Count, Is.EqualTo(10));
        }

        [Test] public void ARunStartsWithTheRelicsOfThePlayer()
        {
            foreach (var relic in RunContent.Relics) foreach (ChromaKind chroma in Enum.GetValues(typeof(ChromaKind)))
            { var back = RunContent.RelicFromCode(RunContent.CodeOf(new RelicOffer(relic, chroma))); Assert.That((back.Definition.Id, back.Chroma), Is.EqualTo((relic.Id, chroma))); }
            foreach (var wrong in new[] { null, "", "nada", ":golden", RunContent.Relics[0].Id + ":7", RunContent.Relics[0].Id + ":golden,diamond" }) Assert.That(RunContent.RelicFromCode(wrong), Is.Null, wrong ?? "null");
            var heart = RunContent.RelicByTag("iron_heart"); var plain = new RunState(HeroKind.Warrior, 4, EnemyRoster.Expanded);
            Tuning.Current.SetStartRelics(HeroKind.Warrior, new[] { new RelicOffer(heart), new RelicOffer(heart, ChromaKind.Golden) }); Assert.That(Tuning.Current.StartRelics(HeroKind.Warrior).Count, Is.EqualTo(1), "one of each");
            var run = new RunState(HeroKind.Warrior, 4, EnemyRoster.Expanded); Assert.That(run.OwnedRelics.Single().Chroma, Is.EqualTo(ChromaKind.Golden)); Assert.That(run.MaxHp, Is.EqualTo(plain.MaxHp + 70)); Assert.That(run.Hp, Is.EqualTo(run.MaxHp), "she starts healthy");
            Assert.That(new PowerTracker(run, "x").Record.Tuned, Is.True); Assert.That(new RunState(HeroKind.Mage, 4).OwnedRelics, Is.Empty); Tuning.ResetValues(); Assert.That(Tuning.Current.HasOwnStart(HeroKind.Warrior), Is.True);
            Tuning.Current.SetStartRelics(HeroKind.Warrior, null); Assert.That(Tuning.Current.HasOwnStart(HeroKind.Warrior), Is.False);
        }

        [Test] public void AnyRelicCanBeTheFirstOne()
        {
            Tuning.Current.Invincible = true;
            foreach (HeroKind hero in Enum.GetValues(typeof(HeroKind)))
                foreach (var relic in RunContent.Relics.Select(r => new[] { new RelicOffer(r) }).Append(RunContent.Relics.Select(r => new RelicOffer(r, ChromaKind.Diamond)).ToArray()))
                {
                    Tuning.Current.SetStartRelics(hero, relic); var run = new RunState(hero, 9, EnemyRoster.Expanded); Assert.That(run.OwnedRelics.Count, relic.Any(r => LegendContent.OnPickup.Contains(r.Definition.Tag)) ? Is.GreaterThanOrEqualTo(relic.Length) : Is.EqualTo(relic.Length)); Assert.That(run.Deck.Count, Is.GreaterThan(0)); Assert.That(run.Map, Is.Not.Null);
                    var state = run.CreateCombat(new List<EnemyState> { EnemyCatalog.Create("rata", 12, "e") }); for (var i = 0; i < state.Hand.Count; i++) if (state.CanPlay(i)) { state.Play(i, 0); break; }
                    if (state.Enemies.Any(e => e.Hp > 0)) state.EndTurn();
                }
        }

        [Test] public void AFightCanBeFoughtWithOneCardOrWithTwoHundred()
        {
            foreach (var n in new[] { 1, 3, Tuning.MaxStartDeck, Tuning.MaxStartDeck + 50 })
            {
                Tuning.Current.SetStartDeck(HeroKind.Warrior, Enumerable.Repeat(RunContent.FromCode("a_furia"), n)); Tuning.Current.Invincible = true;
                var run = new RunState(HeroKind.Warrior, 8, EnemyRoster.Expanded); Assert.That(run.Deck.Count, Is.EqualTo(Math.Min(n, Tuning.MaxStartDeck)));
                var state = run.CreateCombat(new List<EnemyState> { EnemyCatalog.Create("rata", 20, "e") });
                for (var turn = 0; turn < 4; turn++) { Assert.That(state.Hand.Count, Is.InRange(1, 10)); state.Play(0, 0); state.EndTurn(); }
            }
        }

        [Test] public void TheDecksAreKeptWithThePruebas()
        {
            Game(); Tuning.Current.ExtraDamage = 7; Tuning.Current.SetStartDeck(HeroKind.Rogue, new[] { "a_furia", "a_furia", "m_baluarte+", "r_rodar:diamond" }.Select(RunContent.FromCode).Where(c => c != null)); var codes = Codes(Tuning.Current.StartDeck(HeroKind.Rogue));
            var relics = new[] { new RelicOffer(RunContent.RelicByTag("iron_heart"), ChromaKind.Diamond), new RelicOffer(RunContent.RelicByTag("fire_orb")) }; Tuning.Current.SetStartRelics(HeroKind.Mage, relics);
            DevSettings.Save(storage); Tuning.Reset(); DevSettings.Load(storage);
            Assert.That(Tuning.Current.StartRelics(HeroKind.Mage).Select(RunContent.CodeOf), Is.EqualTo(relics.Select(RunContent.CodeOf))); Tuning.Current.SetStartRelics(HeroKind.Mage, null);
            Assert.That(Codes(Tuning.Current.StartDeck(HeroKind.Rogue)), Is.EqualTo(codes)); Assert.That(Tuning.Current.ExtraDamage, Is.EqualTo(7)); Assert.That(Tuning.Current.HasStartDeck(HeroKind.Mage), Is.False);
            DevSettings.Apply(Json.Parse("{\"start_decks\": {\"rogue\": [\"a_furia\", \"ya_no_existe\", 5, null], \"mage\": [\"nada\"], \"warrior\": 3}}"));
            Assert.That(Codes(Tuning.Current.StartDeck(HeroKind.Rogue)), Is.EqualTo(new[] { "a_furia" }), "what the game no longer has is left out"); Assert.That(Tuning.Current.HasStartDeck(HeroKind.Mage), Is.False);
        }

        // ------------------------------------------------------------------ the reset of Pruebas

        [Test] public void OneButtonPutsEveryKnobBackAndUndoesIt()
        {
            var scene = new DevSettingsScene(Game()); Draw(scene); Assert.That(scene.ChangedCount, Is.Zero);
            Tuning.Current.SetStartDeck(HeroKind.Rogue, new[] { RunContent.FromCode("a_furia") });
            var t = Tuning.Current; t.ExtraDamage = 12; t.ExtraMana = 2; t.StartingGold = 5000; t.Invincible = true; t.ForcedBoss = 3; t.GoldMultiplier = 2; t.ChromaChances["golden:card"] = .5; Draw(scene);
            Assert.That(scene.ChangedCount, Is.EqualTo(7));
            Click(scene, scene.RectOf("reset")); Draw(scene);
            Assert.That(scene.ChangedCount, Is.Zero); Assert.That((Tuning.Current.ExtraDamage, Tuning.Current.StartingGold, Tuning.Current.Invincible), Is.EqualTo((0, Tuning.DefaultStartingGold, false)));
            Assert.That(Tuning.ChromaChance(ChromaKind.Golden, "card"), Is.EqualTo(Tuning.GoldenChance[0])); Assert.That(Tuning.Current.HasStartDeck(HeroKind.Rogue), Is.True, "the deck has a reset of its own");
            Press(scene, Key.R); Assert.That(scene.ChangedCount, Is.EqualTo(7), "pressed again, they come back"); Assert.That(Tuning.Current.ExtraDamage, Is.EqualTo(12));
            Press(scene, Key.R); Assert.That(scene.ChangedCount, Is.Zero); Click(scene, scene.RectOf("invincible")); Press(scene, Key.R); Assert.That(scene.ChangedCount, Is.Zero, "after touching something there is nothing to undo but that");
        }

        [Test] public void EachKnobGoesBackOnItsOwn()
        {
            var scene = new DevSettingsScene(Game()); var t = Tuning.Current; t.ExtraDamage = 12; t.ExtraDraw = 3; t.ChromaChances["golden:relic"] = 1; Draw(scene);
            Click(scene, scene.BackRectOf("extra_damage")); Assert.That((t.ExtraDamage, t.ExtraDraw), Is.EqualTo((0, 3)));
            Click(scene, scene.BackRectOf("relic")); Assert.That(Tuning.ChromaChance(ChromaKind.Golden, "relic"), Is.EqualTo(Tuning.GoldenChance[1]));
            scene.HandleEvent(new InputEvent(EventType.MouseMove, scene.RectOf("extra_draw").CenterX, scene.RectOf("extra_draw").CenterY)); Press(scene, Key.Delete); Assert.That(t.ExtraDraw, Is.Zero);
            var all = new[] { "card", "relic", "pack", "all_class_cards", "starting_gold", "gold_multiplier", "invincible", "fusion_rooms", "deck", "collection", "extra_luck", "extra_damage", "extra_dexterity", "extra_max_hp", "extra_mana", "extra_draw",
                "forced_boss", "forced_encounter", "forced_elite", "boss_rooms", "elite_rooms", "gacha_rooms", "reset", "back" }.Select(scene.RectOf).ToArray();
            for (var i = 0; i < all.Length; i++)
            {
                Assert.That(all[i].X, Is.GreaterThanOrEqualTo(0)); Assert.That(all[i].Right, Is.LessThanOrEqualTo(1280)); Assert.That(all[i].Bottom, Is.LessThan(690));
                for (var j = 0; j < i; j++) Assert.That(all[i].X < all[j].Right && all[j].X < all[i].Right && all[i].Y < all[j].Bottom && all[j].Y < all[i].Bottom, Is.False, i + " over " + j);
            }
        }

        // ------------------------------------------------------------------ the collection

        [Test] public void TheCollectionHasEverythingOnce()
        {
            var game = Game(); var cards = Catalog.Cards(game); var relics = Catalog.Relics(game);
            Assert.That(cards.Select(c => c.Id), Is.Unique); Assert.That(relics.Select(c => c.Id), Is.Unique);
            foreach (var card in RunContent.Cards.Concat(RunContent.StarterCards)) Assert.That(cards.Any(c => c.Id == card.Id && !c.Made), Is.True, card.Id);
            foreach (var relic in RunContent.Relics) Assert.That(relics.Any(r => r.Id == relic.Id), Is.EqualTo(!UniqueContent.IsMaskVariant(relic.Id)), relic.Id);
            Assert.That(cards.Count(c => c.Made), Is.GreaterThan(3), "daggers, seals, wounds…"); Assert.That(cards.Where(c => c.Made).All(c => c.How.Length > 0), Is.True);
            foreach (var (icon, label, words) in Catalog.Mechanics) { Assert.That(art.HasIcon(icon), Is.True, icon); Assert.That(cards.Count(c => words.IsMatch(c.Rules)), Is.InRange(2, cards.Count / 2), label); }
        }

        [Test] public void TheFiltersFindWhatTheySay()
        {
            var scene = new CollectionScene(Game()); var v = scene.View; Draw(scene, 3); Assert.That(v.Shown.Count, Is.EqualTo(v.All.Count));
            foreach (var hero in Catalog.ClassOrder) { v.ShowClass(hero); Assert.That(v.Shown.Count, Is.GreaterThan(40)); Assert.That(v.Shown.All(e => e.ClassId == hero), Is.True); }
            v.ShowClass(null); Type(scene, "vacio"); Assert.That(v.Shown.Count, Is.InRange(3, 40)); Assert.That(v.Shown.All(e => e.Words.Contains("vacio")), Is.True, "without accents");
            for (var i = 0; i < 5; i++) Press(scene, Key.Backspace); Assert.That(v.Filtered, Is.False); Type(scene, "tormenta de ACERO"); Assert.That(v.Shown[0].Id, Is.EqualTo("r_tormenta_de_acero"));
            Press(scene, Key.Escape); Assert.That(v.Query, Is.Empty); Assert.That(scene.Cleared, Is.False, "first the search is cleared"); v.RaritiesOn.Add(5); v.TypesOn.Add("POWER"); v.Refresh();
            Assert.That(v.Shown.Count, Is.GreaterThan(3)); Assert.That(v.Shown.All(e => e.Rarity == 5 && e.Type == "POWER"), Is.True); v.Search("zzzz"); Draw(scene, 2); Assert.That(v.Shown, Is.Empty); v.ClearFilters(); Assert.That(v.Shown.Count, Is.EqualTo(v.All.Count));
            Press(scene, Key.Escape); Assert.That(scene.Cleared, Is.True);
        }

        [Test] public void TheWallIsSeenToItsEndAndACardOpens()
        {
            var scene = new CollectionScene(Game());
            foreach (var relics in new[] { false, true })
            {
                scene.ShowRelics(relics); var v = scene.View; Draw(scene, 4);
                foreach (var finish in new[] { Finish.Normal, Finish.Plus, Finish.Golden, Finish.Diamond }) { if (relics && finish == Finish.Plus) continue; v.Show(finish); Press(scene, Key.End); Draw(scene, 90); var last = v.TileRect(v.Shown.Count - 1); Assert.That(last.Bottom, Is.InRange(v.Grid.Y + 60, v.Grid.Bottom)); }
                v.Show(Finish.Normal); Draw(scene, 2); var first = v.TileRect(0); Assert.That(first.Y, Is.GreaterThan(v.Grid.Y));
                for (var i = 1; i < 12; i++) { var r = v.TileRect(i); Assert.That(r.X >= v.Grid.X && r.Right <= v.Grid.Right, Is.True); for (var j = 0; j < i; j++) Assert.That(r.X < v.TileRect(j).Right && v.TileRect(j).X < r.Right && r.Y < v.TileRect(j).Bottom && v.TileRect(j).Y < r.Bottom, Is.False); }
            }
            scene.ShowRelics(false); Draw(scene, 2); Click(scene, scene.View.TileRect(3)); Assert.That(scene.Open, Is.EqualTo(3));
            Press(scene, Key.Right); Draw(scene); Assert.That(scene.Open, Is.EqualTo(4)); for (var i = 0; i < 6; i++) Press(scene, Key.Left); Assert.That(scene.Open, Is.EqualTo(scene.View.Shown.Count - 2), "it goes round");
            Press(scene, Key.Escape); Assert.That(scene.Open, Is.EqualTo(-1)); Assert.That(scene.Cleared, Is.False);
            for (var i = 0; i < scene.View.Shown.Count; i += 7) { scene.OpenEntry(i); Draw(scene); }
        }

        // ------------------------------------------------------------------ putting a deck together

        /// <summary>A backend that brings its textures in the background, like the one of Unity: each one takes a few frames.</summary>
        private sealed class Streaming : IRenderBackend, ITextureStreaming
        {
            private readonly NullRender render = new NullRender(); private readonly Dictionary<string, Tex> loaded = new Dictionary<string, Tex>(); private readonly Dictionary<string, int> asked = new Dictionary<string, int>(); private readonly HashSet<Tex> gone = new HashSet<Tex>();
            public int Waited, DrawnGone; public IEnumerable<string> Pictures => loaded.Keys.Where(k => k.StartsWith(CardArtAnimations.Folder));
            public bool Request(string key) { if (loaded.ContainsKey(key)) return true; asked.TryGetValue(key, out var n); asked[key] = n + 1; if (n < 3) return false; asked.Remove(key); loaded[key] = render.LoadTexture(key); return true; }
            public void Unload(string key) { if (loaded.TryGetValue(key, out var tex)) { gone.Add(tex); loaded.Remove(key); } }
            public Tex LoadTexture(string key) { if (loaded.TryGetValue(key, out var tex)) return tex; if (key.StartsWith(CardArtAnimations.Folder)) Waited++; return loaded[key] = render.LoadTexture(key); }
            public Tex WhiteTexture => render.WhiteTexture;
            public Tex CreateTexture(string key, int width, int height, Rgba[] pixels, bool smooth = false) => render.CreateTexture(key, width, height, pixels, smooth);
            public void BeginFrame() { }
            public void Quad(Tex tex, float u0, float v0, float u1, float v1, float x0, float y0, float x1, float y1, float x2, float y2, float x3, float y3, Rgba color, Blend blend) { if (tex != null && gone.Contains(tex)) DrawnGone++; }
            public void Triangle(float x0, float y0, float x1, float y1, float x2, float y2, Rgba color, Blend blend) { }
            public void TexTriangle(Tex tex, float x0, float y0, float u0, float v0, float x1, float y1, float u1, float v1, float x2, float y2, float u2, float v2, Rgba color, Blend blend) { }
            public Tex CreateTarget(string key, int width, int height) => render.CreateTarget(key, width, height);
            public void ReleaseTarget(Tex target) { }
            public void BeginTarget(Tex target) { }
            public void EndTarget() { }
            public void SetClip(RectF? clip) { }
            public void EndFrame() { }
        }

        [Test] public void NothingWaitsForThePicturesOfTheWall()
        {
            var render = new Streaming(); var own = new Art(render, new FileAssets()); own.LoadCore(); var game = new GameContext(new Canvas(render), own, new SoundPlayer(null), new Preferences(), null) { Data = new GameData(new FileAssets()) };
            void Frames(Scene s, int n, Action each = null) { for (var i = 0; i < n; i++) { each?.Invoke(); game.Time += 1f / 60f; s.Update(1f / 60f); game.Canvas.BeginFrame(); s.Draw(game.Canvas); game.Canvas.EndFrame(); } }
            var menu = new MainMenuScene(game, false, false); Frames(menu, 400); Assert.That(Catalog.Ready, Is.True, "the menu reads it while nobody is waiting");
            var scene = new CollectionScene(game); var v = scene.View; Frames(scene, 90); Assert.That(render.Pictures.Count(), Is.GreaterThanOrEqualTo(2 * 21), "every card in sight has arrived");
            Assert.That(v.Shown.Take(14).All(e => CardArtAnimations.For(own, e.Id) == null || CardArtAnimations.IsLoaded(own, e.Id)), Is.True);
            var most = 0; Frames(scene, 900, () => { v.ScrollBy(25); most = Math.Max(most, render.Pictures.Count()); }); Assert.That(most, Is.LessThan(2 * 140), "a wall of 334 cards does not stay in memory");
            Frames(scene, 90, () => v.ScrollBy(-100000)); Frames(scene, 90); Assert.That(v.Shown.Take(14).All(e => CardArtAnimations.For(own, e.Id) == null || CardArtAnimations.IsLoaded(own, e.Id)), Is.True, "back to the top: they come again");
            scene.OpenEntry(300); Frames(scene, 30); Assert.That(render.DrawnGone, Is.Zero, "nothing is drawn with a texture that was let go");
            foreach (var f in new[] { Finish.Golden, Finish.Diamond, Finish.Plus }) { v.Show(f); Frames(scene, 20); }
            Assert.That(render.Waited, Is.LessThanOrEqualTo(2), "only the card opened by hand may be loaded at once");
        }

        [Test] public void ACardIsAddedAsItIsShownAndTakenOut()
        {
            var scene = new StartDeckScene(Game(), HeroKind.Rogue); Draw(scene, 3); Assert.That(scene.IsNormal, Is.True); Assert.That(scene.Deck.Count, Is.EqualTo(RunContent.StarterDeck(HeroKind.Rogue).Count));
            Assert.That(scene.View.Shown.All(e => e.ClassId == "rogue"), Is.True, "her cards first"); scene.Clear(); var v = scene.View; Draw(scene, 2);
            Click(scene, v.TileRect(1)); v.Show(Finish.Golden); Draw(scene); Click(scene, v.TileRect(1)); Click(scene, v.TileRect(1), shift: true); Draw(scene, 30);
            var id = v.Shown[1].Id; Assert.That(Codes(scene.Deck), Is.EqualTo(Enumerable.Repeat(id, 1).Concat(Enumerable.Repeat(id + ":golden", 6)).ToArray())); Assert.That(scene.IsNormal, Is.False);
            Click(scene, v.TileRect(1), 3); Assert.That(scene.Deck.Count, Is.EqualTo(6)); Assert.That(scene.Remove(id), Is.True); Assert.That(scene.Remove(id), Is.False); Click(scene, v.TileRect(1), 3, true); Assert.That(scene.Deck, Is.Empty);
            Press(scene, Key.Return); Assert.That(scene.Play, Is.False, "nothing to play with"); Draw(scene, 5); scene.Normal(); Assert.That(scene.IsNormal, Is.True);
            Assert.That(scene.Add(v.Shown[0].Card, 1000), Is.True); Assert.That(scene.Deck.Count, Is.EqualTo(Tuning.MaxStartDeck)); Assert.That(scene.Add(v.Shown[0].Card), Is.False); Draw(scene, 5);
            Press(scene, Key.Tab); Assert.That(scene.Hero, Is.Not.EqualTo(HeroKind.Rogue)); Assert.That(scene.IsNormal, Is.True, "each hero has her own"); Assert.That(Tuning.Current.HasStartDeck(HeroKind.Rogue), Is.True);
        }

        [Test] public void ARelicIsPickedAndPutBack()
        {
            var scene = new StartDeckScene(Game(), HeroKind.Mage); Draw(scene, 2); var cards = scene.Deck.Count; scene.ShowRelics(true); var v = scene.View; Draw(scene, 3); Assert.That(v.Shown.All(e => e.Relic != null && e.ClassId == "mage"), Is.True);
            Click(scene, v.TileRect(0)); Click(scene, v.TileRect(1)); Draw(scene, 30); Assert.That(scene.Relics.Count, Is.EqualTo(2)); Click(scene, v.TileRect(0)); Assert.That(scene.Relics.Single().Definition.Id, Is.EqualTo(v.Shown[1].Id));
            v.Show(Finish.Golden); Draw(scene); Click(scene, v.TileRect(1)); Assert.That(scene.Relics.Single().Chroma, Is.EqualTo(ChromaKind.Golden), "the golden one takes its place"); Click(scene, v.TileRect(1), 3); Assert.That(scene.Relics, Is.Empty);
            foreach (var e in v.All.Take(40)) scene.Toggle(new RelicOffer(e.Relic)); Draw(scene, 5); Assert.That(Tuning.Current.StartRelics(HeroKind.Mage).Count, Is.EqualTo(40)); Assert.That(scene.Deck.Count, Is.EqualTo(cards), "the deck is another matter");
            Assert.That(StartDeckScene.StartText(HeroKind.Mage), Is.EqualTo("10 cartas y 40 reliquias")); scene.ShowHero(HeroKind.Rogue); Draw(scene, 2); Assert.That(scene.Relics, Is.Empty); scene.ShowHero(HeroKind.Mage); scene.NoRelics(); Assert.That(Tuning.Current.HasOwnStart(HeroKind.Mage), Is.False);
        }

        [Test] public void FromTheMenuToAFightWithTheNewDeck()
        {
            var game = Game(); var menu = new MainMenuScene(game, false, false); var m = new SceneManager(game, menu);
            menu.RequestedAction = MenuAction.Collection; m.Update(0.02f); Assert.That(m.Top, Is.InstanceOf<CollectionScene>()); m.HandleEvent(new InputEvent(EventType.KeyDown, key: Key.Escape)); m.Update(0.02f); Assert.That(m.Top, Is.SameAs(menu));
            menu.RequestedAction = MenuAction.Dev; m.Update(0.02f); var dev = (DevSettingsScene)m.Top; Click(dev, dev.RectOf("collection")); m.Update(0.02f); Assert.That(m.Top, Is.InstanceOf<CollectionScene>());
            m.HandleEvent(new InputEvent(EventType.KeyDown, key: Key.Escape)); m.Update(0.02f); Assert.That(m.Top, Is.SameAs(dev)); Click(dev, dev.RectOf("deck")); m.Update(0.02f);
            var deck = (StartDeckScene)m.Top; deck.ShowHero(HeroKind.Mage); deck.Clear(); deck.Add(RunContent.FromCode("a_furia+"), 3); deck.Toggle(new RelicOffer(RunContent.RelicByTag("iron_heart"))); Press(deck, Key.Escape); m.Update(0.02f); Assert.That(m.Top, Is.SameAs(dev));
            Assert.That(storage.Files[DevSettings.File], Does.Contain("a_furia+"), "it is kept at once"); Click(dev, dev.RectOf("deck")); m.Update(0.02f); deck = (StartDeckScene)m.Top; Assert.That(deck.Hero, Is.EqualTo(HeroKind.Mage), "where it was left"); Assert.That(deck.Deck.Count, Is.EqualTo(3));
            Press(deck, Key.Return); m.Update(0.02f); Assert.That(m.Top, Is.InstanceOf<MapScene>()); Assert.That(m.Depth, Is.EqualTo(2), "the map over the menu"); Assert.That(m.Run.HeroKind, Is.EqualTo(HeroKind.Mage)); Assert.That(Codes(m.Run.Deck), Is.EqualTo(new[] { "a_furia+", "a_furia+", "a_furia+" })); Assert.That(m.Run.OwnedRelics.Single().Definition.Tag, Is.EqualTo("iron_heart"));
            var select = new CharacterSelectScene(game); Draw(select);
        }
    }
}
