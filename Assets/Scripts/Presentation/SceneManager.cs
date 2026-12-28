using System;
using System.Collections.Generic;
using System.Globalization;
using System.Linq;
using LastWish.Domain;
using GuidePages = LastWish.Presentation.Guide;

namespace LastWish.Presentation
{
    /// <summary>
    /// main.SceneManager: stack-based scene manager that drives every transition and owns the run,
    /// the pause menu, the hero sheet and the shared gold counter.
    /// </summary>
    public sealed class SceneManager
    {
        private readonly List<Scene> stack = new List<Scene>();
        private readonly GameContext game;
        public RunState Run { get => game.Run; private set => game.Run = value; }
        public bool QuitRequested { get; private set; }
        public Scene Top => stack[stack.Count - 1];
        public int Depth => stack.Count;
        public IReadOnlyList<Scene> Stack => stack;
        public PauseMenu Pause { get; private set; }
        /// <summary>The settings, opened from the pause in the middle of a run.</summary>
        public SettingsPanel Settings { get; private set; }
        public HeroSheetOverlay HeroSheet { get; private set; }
        /// <summary>The map of the floor, looked at from a fight or a room.</summary>
        public MapPeek MapPeek { get; private set; }
        /// <summary>The pages that explain the game, over whatever is open.</summary>
        public GuideOverlay Guide { get; private set; }
        /// <summary>A card of the deck that has just become another one, shown big until it is read.</summary>
        public ChangedCardOverlay Changed { get; private set; }
        /// <summary>Relics that have come by themselves, or what she has just become: shown until it is read.</summary>
        public NewsOverlay News { get; private set; }
        public GoldHud GoldHud { get; }
        private (float x, float y) mouse = (-1, -1);
        private bool mouseDown;
        private float uiTime;
        private RunState goldRun;
        private Big interestSeen;
        // power telemetry: the open choices of the screens on top and when the run started (game clock)
        private ChoiceRecord cardChoice, relicChoice, bossChoice;
        private float runStarted;
        // the run kept to go on another day (RunStore): its name, the sitting she is in, what she had played before it, whether it is kept at all and whether something has happened since it was
        private string runId = ""; private int sitting = 1; private double playedBefore; private bool keeping, unkept; private int keptSkip; private Scene keptOn; private Spoils keptSpoils; private float keptAt = -10f;
        private HeroKind lastHero = HeroKind.Rogue;   // whose starting deck is opened first

        public SceneManager(GameContext game, Scene initial)
        {
            this.game = game ?? throw new ArgumentNullException(nameof(game));
            stack.Add(initial ?? throw new ArgumentNullException(nameof(initial)));
            GoldHud = new GoldHud(game.Art);
        }

        public void Push(Scene scene) => stack.Add(scene);
        public void Pop() { if (stack.Count > 1) TakeOff(); }
        private void TakeOff() { var top = Top; stack.RemoveAt(stack.Count - 1); top.Closed(); }
        private void PopAllExceptFirst() { while (stack.Count > 1) TakeOff(); }
        private SoundPlayer Sound => game.Sound;

        /// <summary>Start a run directly (tests and tools); the map is pushed on top of the current scene.</summary>
        public void StartRun(RunState run) { Run = run; NewKept(true); BeginTracking(run); Push(new MapScene(game, run)); }

        private bool CanPause()
        {
            if (Run == null) return false;
            var top = Top;
            return !(top is MainMenuScene || top is CharacterSelectScene || top is SettingsScene || top is DevSettingsScene || top is CollectionScene || top is StartDeckScene || top is DeathScene || top is RunWonScene);
        }

        /// <summary>The hero sheet of the current run (live combat values when in a fight).</summary>
        public void OpenHeroSheet()
        {
            if (Run == null) return;
            CombatState state = null;
            if (Top is CombatScene combat) { state = combat.State; combat.CancelSelection(); }
            HeroSheet = new HeroSheetOverlay(game, HeroSheetData.For(game, Run, state));
            Sound.PlayConfirm();
        }

        /// <summary>The map of the floor over the fight or the room she is in, which waits: it can be looked at as many times as she likes (user, 2026-12-28).</summary>
        public void OpenMap()
        {
            if (Run == null || !PauseMenu.MapButtonRect(Top).HasValue) return;
            (Top as CombatScene)?.CancelSelection(); MapPeek = new MapPeek(game, Run, (Top as CombatScene)?.State, BackTo(Top)); Sound.PlayConfirm();
        }
        /// <summary>What the button that closes the map says: where it goes back to.</summary>
        private static string BackTo(Scene scene) => scene is CombatScene ? "Volver al combate" : scene is ShopScene shop ? shop.Kind == ShopKind.Cards ? "Volver a la tienda" : "Volver a los sobres" : scene is FusionScene ? "Volver con la Alquimista"
            : scene is WarlockScene ? "Volver con el Brujo" : scene is GachaScene ? "Volver al gachapón" : scene is EventScene ? "Volver al suceso" : scene is CampScene ? "Volver a la hoguera" : scene is TreasureScene ? "Volver al tesoro" : scene is VictoryRewardScene ? "Volver a la recompensa" : "Volver a la sala";

        // ------------------------------------------------------------------ the guide
        /// <summary>The whole guide, open on a page.</summary>
        public void OpenGuide(string page = null)
        {
            if (Top is CombatScene combat) combat.CancelSelection();
            Guide = new GuideOverlay(game, null, Run != null ? Run.HeroKind : lastHero, Run?.Deck, page); Sound.PlayConfirm();
        }

        /// <summary>The screen whose pages have just come out: nothing more is explained in it until she leaves it.</summary>
        private Scene explained;

        /// <summary>The page that has to do with the screen she is on.</summary>
        private string PageHere => RoomPage(Top) ?? (Top is CombatScene ? GuidePages.Fight : null);
        private static string RoomPage(Scene scene) => scene is MapScene ? GuidePages.Route : scene is FusionScene ? GuidePages.Fusion : scene is TreasureScene ? GuidePages.Treasure : scene is WarlockScene ? GuidePages.Upgrade : scene is ShopScene shop && shop.Kind == ShopKind.Cards ? GuidePages.Shop : scene is ShopScene || scene is PackOpeningScene ? GuidePages.Packs
            : scene is EventScene ? GuidePages.Event : scene is GachaScene ? GuidePages.Gacha : scene is PurgeScene ? GuidePages.Purge : scene is CampScene ? GuidePages.Camp : scene is CombatRewardScene || scene is BossRewardScene ? GuidePages.Spoils : null;

        /// <summary>The first time something comes out, its page opens by itself: how to fight in the first fight, La Alquimista the first time she is visited, the Página en
        /// Blanco when the first one (or the first Tinta) is in the deck, and the elements when two can meet.</summary>
        private void Explain()
        {
            if (explained != null && !ReferenceEquals(explained, Top)) explained = null;
            if (Run == null || !game.Prefs.Teach || Covered || Top.HasOverlay || explained != null) return;
            var pages = new List<string>(); void Ask(string page, bool now) { if (now && GuidePages.Pending(game, page)) pages.Add(page); }
            if (Top is CombatScene) { Ask(GuidePages.Fight, true); Ask(GuidePages.Cards, true); }
            if (Top is CombatScene fight) Ask(GuidePages.Multi, fight.State.Turn == 1 && fight.MultiShows);
            var room = RoomPage(Top); if (room != null && !(Top is PackOpeningScene)) Ask(room, !(Top is VictoryRewardScene spoils) || spoils.State == VictoryRewardScene.Phase.Choosing && spoils.CurrentStep?.Kind == RewardStepKind.Card);
            if ((Top is MapScene || Top is CombatScene) && pages.Count == 0)
            {
                Ask(GuidePages.Page, Run.Deck.Any(c => CardFusion.Leaves(c).Any(l => StrategyContent.IsPageOrInk(l.Id))));
                Ask(GuidePages.Elements, Run.Deck.SelectMany(c => c.Effects ?? (IEnumerable<EffectLayer>)Array.Empty<EffectLayer>()).Where(l => l.Element.HasValue).Select(l => l.Element.Value).Distinct().Count() > 1);
            }
            if (pages.Count == 0) return;
            foreach (var page in pages) GuidePages.FirstTime(game, page);
            explained = Top;
            Guide = new GuideOverlay(game, pages, Run.HeroKind, Run.Deck);
        }

        // ------------------------------------------------------------------ fingers
        /// <summary>Frames drawn so far.</summary>
        public int Frames { get; private set; }
        private bool Covered => HeroSheet != null || MapPeek != null || Pause != null || Settings != null || Guide != null || Changed != null || News != null;
        /// <summary>A finger for the screen on top; false: it is turned into the mouse (<see cref="FingerInput"/>).</summary>
        public bool OnFinger(FingerPhase phase, float x, float y) => !Covered && Top.OnFinger(phase, x, y);
        public string TapKey(float x, float y) => MapPeek != null ? MapPeek.Map.TapKey(x, y) : Covered ? null : Top.TapKey(x, y);
        public TapStyle TapStyleAt(float x, float y) => Covered ? TapStyle.LookFirst : Top.TapStyleAt(x, y);
        public bool Slides(float x, float y) => Covered || Top.Slides(x, y);
        /// <summary>The box the player writes in now, if any.</summary>
        public (string text, bool digits)? TextBox => Covered ? null : Top.TextBox;
        public void Typed(string text, bool done) => Top.Typed(text, done);

        // ------------------------------------------------------------------ loop
        public void HandleEvent(in InputEvent e)
        {
            if (e.Type == EventType.MouseMove) mouse = e.Pos;
            else if (e.Type == EventType.MouseDown && e.Button == 1) mouseDown = true;
            else if (e.Type == EventType.MouseUp && e.Button == 1) mouseDown = false;
            if (Guide != null)
            {
                Guide.HandleEvent(e);
                if (Guide.Dismissed) { Guide = null; Sound.PlayConfirm(); }
                return;
            }
            if (Changed != null)
            {
                Changed.HandleEvent(e);
                if (Changed.Dismissed) { Changed = null; Sound.PlayConfirm(); }
                return;
            }
            if (News != null)
            {
                News.HandleEvent(e);
                if (News.Dismissed) { News = null; Sound.PlayConfirm(); }
                return;
            }
            if (HeroSheet != null)
            {
                HeroSheet.HandleEvent(e);
                if (HeroSheet.Dismissed) { HeroSheet = null; Sound.PlayConfirm(); }
                return;
            }
            if (MapPeek != null)
            {
                MapPeek.HandleEvent(e);
                if (MapPeek.Dismissed) { MapPeek = null; Sound.PlayCancel(); }
                return;
            }
            if (Settings != null)
            {
                Settings.HandleEvent(e);
                if (Settings.Dismissed) { Settings = null; game.Prefs.Save(game.Storage); Pause = NewPause(1); }
                return;
            }
            if (Pause != null)
            {
                Pause.HandleEvent(e);
                var action = Pause.Action;
                if (action == PauseAction.Abandon) { ForgetRun(); EndTracking(RunEnd.Abandon); LeaveRun(); }
                if (action == PauseAction.Leave) { if (OnTheMap) KeepRun(); EndTracking(RunEnd.Quit); LeaveRun(); }
                if (action != PauseAction.None) { Pause = null; Sound.PlayConfirm(); }
                if (action == PauseAction.Guide) OpenGuide(PageHere); else if (action == PauseAction.Settings) Settings = new SettingsPanel(game, true);
                return;
            }
            var top = Top;
            var stats = PauseMenu.StatsButtonRect(top);
            var wantsSheet = e.Type == EventType.KeyDown && e.Key == Key.C && !e.Repeat && !top.HasOverlay
                || e.Type == EventType.MouseDown && e.Button == 1 && stats.HasValue && stats.Value.Contains(e.Pos);
            if (CanPause() && wantsSheet) { OpenHeroSheet(); return; }
            var plan = PauseMenu.MapButtonRect(top);
            if (CanPause() && plan.HasValue && (e.IsKey(Key.M) && !e.Repeat || e.IsLeftDown && plan.Value.Contains(e.Pos))) { OpenMap(); return; }
            var escape = e.Type == EventType.KeyDown && e.Key == Key.Escape;
            var button = PauseMenu.PauseButtonRect(top);
            var clicked = e.Type == EventType.MouseDown && e.Button == 1 && button.HasValue && button.Value.Contains(e.Pos);
            if (CanPause() && (escape || clicked))
            {
                // Escape first dismisses an existing collection or held card.
                if (escape && (top.HasOverlay || top is CombatScene held && held.HoldingCard)) { top.HandleEvent(e); return; }
                if (escape && e.Repeat) return;
                if (top is CombatScene combat) combat.CancelSelection();
                Pause = NewPause();
                Sound.PlayConfirm();
                return;
            }
            top.HandleEvent(e);
        }

        public void Update(float dt)
        {
            Sound.Update();
            uiTime += dt;
            if (Guide != null) { Guide.Update(dt); return; }
            if (Changed != null) { Changed.Update(dt); return; }
            if (News != null) { News.Update(dt); return; }
            if (HeroSheet != null) { HeroSheet.Update(dt); return; }
            if (MapPeek != null) { MapPeek.Update(dt); return; }
            if (Settings != null) { Settings.Update(dt); return; }
            if (Pause != null) { Pause.Update(dt); return; }
            var top = Top;
            top.Update(top is CombatScene ? dt * game.Prefs.FightSpeed : dt);
            HandleTransitions(top);
            OpenDeckChoice();
            TellNews();
            Explain();
            UpdateGold(dt);
            CheckpointRun();
            KeepWhatChanged();
            Sound.SetMusic(MusicTracks.For(stack, Run));
        }

        /// <summary>Relics that came by themselves are shown when nothing else is going on, and then what they have made of her.</summary>
        private void TellNews()
        {
            var run = Run; if (run == null || News != null || Changed != null || run.IsDead || run.Gifts.Count == 0 && run.NewForm == null) return;
            var top = Top; if (top.HasOverlay || top is CombatScene || top is PackOpeningScene || top is DeathScene || top is RunWonScene || top is MainMenuScene || top is CharacterSelectScene || top is GachaScene show && show.Phase != "idle") return;
            if (run.Gifts.Count > 0) { var gifts = new List<RelicGift>(); while (gifts.Count < RelicGiftOverlay.Most && run.NextGift() is RelicGift gift) { gifts.Add(gift); game.Track(p => p.RelicGained(run, gift.Relic.Definition, "gift")); } News = new RelicGiftOverlay(game, gifts); Sound.PlayReward(); return; }
            if (run.TakeNewForm() is RelicFamily form) { News = new NewFormOverlay(game, run, form); Sound.PlayFusion(); }
        }

        private void OpenDeckChoice()
        {
            var run = Run;
            if (run == null || run.PendingChoices.Count == 0) return;
            var top = Top;
            if (top is DeckChoiceScene || top is CombatScene || top is PackOpeningScene || top is MainMenuScene || top is CharacterSelectScene || top is DeathScene || top is RunWonScene
                || top is TreasureScene || top is CombatRewardScene || top is BossRewardScene || top is EventScene) return;
            var choice = run.NextChoice();
            if (choice != null && choice.Offer)
            {
                // what an event gives: she keeps one of three
                var cards = run.PickEventCards(choice); cardChoice = game.Track(p => p.OfferCards(run, "event", cards.Select(c => c.Card)));
                Push(new PackOpeningScene(game, cards, "Regalo del suceso", choice.Count >= 4 ? PackTheme.Epico : PackTheme.Magia, run.Floor, ChromaKind.None, CardBonus.ForRun(run), LuckReport.For(run), 1)); return;
            }
            if (choice != null && choice.Relic)
            {
                var offers = run.ChoiceRelics(choice);
                if (offers.Count > 0) Push(new TreasureScene(game, run, offers, choice));
                return;
            }
            if (choice != null) Push(new DeckChoiceScene(game, run, choice.Kind, choice.Count));
        }

        private void UpdateGold(float dt)
        {
            var run = Run;
            if (run == null) { goldRun = null; return; }
            if (!ReferenceEquals(goldRun, run)) { goldRun = run; GoldHud.Sync(run.Gold); interestSeen = run.InterestEarned; }
            if (run.InterestEarned > interestSeen) { GoldHud.Note("+" + (run.InterestEarned - interestSeen) + " interés"); interestSeen = run.InterestEarned; }
            GoldHud.Update(dt, run.Gold);
        }

        public void Draw(Canvas canvas)
        {
            Frames++; Touchables.Clear(); Tooltip.Shown = null;
            var top = Top;
            top.Draw(canvas);
            if (CanPause() && Run != null && top.ShowGoldHud) GoldHud.Draw(canvas, top.GoldHudPos);
            var button = CanPause() ? PauseMenu.PauseButtonRect(top) : null;
            if (button.HasValue)
            {
                PauseMenu.DrawPauseButton(canvas, game.Art, button.Value, mouse, mouseDown, uiTime);
                PauseMenu.DrawStatsButton(canvas, game.Art, PauseMenu.StatsButtonRect(top).Value, mouse, mouseDown, uiTime);
                var plan = PauseMenu.MapButtonRect(top); if (plan.HasValue) PauseMenu.DrawMapButton(canvas, game.Art, plan.Value, Run.Floor, mouse, mouseDown, uiTime);
            }
            DrawKept(canvas);
            if (Covered) { Touchables.Clear(); Tooltip.Shown = null; }   // what is under it is not for the finger
            Pause?.Draw(canvas); Settings?.Draw(canvas);
            Changed?.Draw(canvas);
            if (Changed == null) News?.Draw(canvas);
            Guide?.Draw(canvas);
            HeroSheet?.Draw(canvas);
            if (MapPeek != null) { MapPeek.Draw(canvas); if (!MapPeek.Map.HasOverlay) GoldHud.Draw(canvas, MapPeek.Map.GoldHudPos); }
        }

        // ------------------------------------------------------------------ transitions
        private void HandleTransitions(Scene top)
        {
            switch (top)
            {
                case MainMenuScene s: TMainMenu(s); break;
                case CharacterSelectScene s: TCharSelect(s); break;
                case MapScene s: TMap(s); break;
                case CombatScene s: TCombat(s); break;
                case CombatRewardScene s: TCombatReward(s); break;
                case TreasureScene s: TTreasure(s); break;
                case ShopScene s: TShop(s); break;
                case PackOpeningScene s: TPack(s); break;
                case EventScene s: TEvent(s); break;
                case BossRewardScene s: TBossReward(s); break;
                case WarlockScene s: if (s.Cleared) { s.Cleared = false; Pop(); } break;
                case FusionScene s: if (s.HelpAsked) { s.HelpAsked = false; OpenGuide(GuidePages.Fusion); } if (s.Cleared) { s.Cleared = false; Pop(); } break;
                case GachaScene s: if (s.Cleared) { s.Cleared = false; Pop(); } break;
                case PurgeScene s: if (s.Cleared) { s.Cleared = false; Pop(); } break;
                case CampScene s: if (s.Cleared) { s.Cleared = false; Pop(); } break;
                case DeckChoiceScene s: if (s.Cleared) { s.Cleared = false; Pop(); } break;
                case SettingsScene s: if (s.Cleared) { s.Cleared = false; game.Prefs.Save(game.Storage); Pop(); } break;
                case DevSettingsScene s: TDev(s); break;
                case CollectionScene s: if (s.Cleared) { s.Cleared = false; Pop(); } break;
                case StartDeckScene s: TStartDeck(s); break;
                case DeathScene s: TDeath(s); break;
                case RunWonScene s: TWon(s); break;
            }
        }

        private void TMainMenu(MainMenuScene scene)
        {
            var action = scene.RequestedAction;
            if (action == MenuAction.None) return;
            scene.RequestedAction = MenuAction.None;
            switch (action)
            {
                case MenuAction.Continue: ContinueRun(scene.Saved); break;
                case MenuAction.Play: Push(new CharacterSelectScene(game)); break;
                case MenuAction.Collection: Push(new CollectionScene(game)); break;
                case MenuAction.Guide: OpenGuide(); break;
                case MenuAction.Settings: Push(new SettingsScene(game)); break;
                case MenuAction.Dev: Push(new DevSettingsScene(game)); break;
                case MenuAction.Exit: QuitRequested = true; break;
            }
        }

        private void TCharSelect(CharacterSelectScene scene)
        {
            if (scene.Confirmed)
            {
                scene.Confirmed = false;
                BeginMenuRun(scene.SelectedCharacter, scene.Seed);
            }
            else if (scene.BackToMenu) { scene.BackToMenu = false; Pop(); }
        }

        /// <summary>A run from the menu: the map takes the place of the screens it was chosen on.</summary>
        private void BeginMenuRun(HeroKind hero, long seed, bool kept = true)
        {
            Run = new RunState(hero, seed, EnemyRoster.Expanded);   // the menu plays the floor-1 expansion
            lastHero = hero;
            var gift = Farewell.Take(game.Storage);   // Carta de Despedida: what the last hero left
            if (gift != null)
            {
                Run.Inherit(gift);
                goldRun = Run; GoldHud.Sync(Run.Gold); interestSeen = Run.InterestEarned; GoldHud.Note("Despedida: " + gift.Name);
            }
            NewKept(kept); BeginTracking(Run);
            PopAllExceptFirst();
            Push(new MapScene(game, Run));
        }

        // ------------------------------------------------------------------ a run kept to go on another day (user, 2026-12-27: «haz eso de guardar la partida»)
        private void NewKept(bool kept) { runId = Guid.NewGuid().ToString("D"); sitting = 1; playedBefore = 0; keeping = kept; unkept = true; keptSpoils = null; }

        /// <summary>The run that waited, where she left it: on the map, or before the choice of the end.</summary>
        private void ContinueRun(SavedRun saved)
        {
            if (saved == null) return;
            Run = saved.Run; lastHero = Run.HeroKind; runId = saved.Id == "" ? Guid.NewGuid().ToString("D") : saved.Id; sitting = saved.Sitting + 1; playedBefore = saved.Seconds; keeping = unkept = true; goldRun = null; keptSpoils = saved.Spoils;
            BeginTracking(Run); PopAllExceptFirst();
            if (saved.Spoils != null) { Push(new MapScene(game, Run)); OpenSpoils(saved.Spoils); }
            else if (Run.Won && Run.OnLastFloor) Push(new RunWonScene(game, Run)); else Push(new MapScene(game, Run));
        }

        /// <summary>Where a run can be kept: between rooms, with nothing half done.</summary>
        private bool OnTheMap => (Top is MapScene || Top is RunWonScene) && News == null && Changed == null;
        /// <summary>It is kept by itself each time she is back on the map and something has happened (and in <see cref="TCombat"/>, the moment she wins).</summary>
        private void KeepWhatChanged()
        {
            if (Run == null || !keeping) return; if (!OnTheMap) { unkept = true; return; }
            if (unkept || keptSkip != Run.SkipFloor || !ReferenceEquals(keptOn, Top)) KeepRun();
        }
        private void KeepRun(Spoils won = null)
        {
            if (Run == null || !keeping || game.Storage == null) return; unkept = false; keptSkip = Run.SkipFloor; keptOn = Top;
            if (RunStore.Keep(game.Storage, Run, runId, sitting, playedBefore + PlayedSeconds, won)) { keptSpoils = won; keptAt = uiTime; }
        }
        /// <summary>«Partida guardada», a moment, in the corner that no screen uses.</summary>
        private void DrawKept(Canvas canvas)
        {
            var age = uiTime - keptAt; if (Run == null || age < 0 || age >= KeptShown || !(Top is MapScene || Top is VictoryRewardScene || Top is RunWonScene)) return;
            var alpha = Math.Min(1f, Math.Min(age / .15f, (KeptShown - age) / .4f)); var at = KeptRect; canvas.Rect(at, new Rgba(14, 10, 18, (int)(200 * alpha)), 0, 5); canvas.Rect(at, new Rgba(120, 88, 48, (int)(220 * alpha)), 1, 5);
            var icon = game.Art.Icon("banner"); if (icon.Valid) canvas.BlitRect(icon, new RectF(at.X + 8, at.CenterY - icon.H / 2f, icon.W, icon.H), new Rgba(255, 255, 255, (int)(255 * alpha)));
            PixelUi.InkText(canvas, game.Art, "Partida guardada", 13, Anchor.MidLeft, at.X + 30, at.CenterY, new Rgba(226, 214, 190, (int)(255 * alpha)));
        }
        public static readonly RectF KeptRect = new RectF(12, 686, 156, 24); private const float KeptShown = 1.8f;
        /// <summary>The run has ended: there is nothing to go on with.</summary>
        private void ForgetRun() { if (keeping) RunStore.Forget(game.Storage); keeping = false; }
        private void LeaveRun() { Run = null; foreach (var gone in stack) gone.Closed(); stack.Clear(); stack.Add(new MainMenuScene(game)); }
        private PauseMenu NewPause(int selected = 0) => new PauseMenu(game.Art, selected, keeping && game.Storage != null, OnTheMap ? null : keptSpoils != null ? "Volverás a la recompensa del combate." : "Volverás al mapa, antes de esta sala.");

        private void TDev(DevSettingsScene scene)
        {
            var next = scene.Requested; scene.Requested = DevAction.None;
            if (next == DevAction.StartDeck) Push(new StartDeckScene(game, lastHero));
            else if (next == DevAction.Collection) Push(new CollectionScene(game));
            else if (scene.Cleared) { scene.Cleared = false; DevSettings.Save(game.Storage); Pop(); }
        }

        private void TStartDeck(StartDeckScene scene)
        {
            lastHero = scene.Hero;
            if (scene.Play) { scene.Play = false; DevSettings.Save(game.Storage); BeginMenuRun(scene.Hero, (long)(Rng.Shared.NextULong() >> 1), kept: false); }
            else if (scene.Cleared) { scene.Cleared = false; DevSettings.Save(game.Storage); Pop(); }
        }

        private void PushCombat(List<EnemyState> enemies, RoomKind room)
        {
            var run = Run; var state = run.CreateCombat(enemies);
            game.Track(p => p.BeginCombat(run, state, room, enemies));
            Push(new CombatScene(game, state, run.OwnedRelics, room == RoomKind.Boss, run.ShownRelics, run.Floor, run.CurrentRoom == null ? null : Places.For(run, run.CurrentRoom)));
        }

        private void TMap(MapScene scene)
        {
            var node = scene.SelectedNode;
            if (node == null) return;
            scene.SelectedNode = null;
            var run = Run;
            if (run.EnterRoom(node.Id) == null) return;
            game.Track(p => p.RoomEntered());
            switch (node.Kind)
            {
                case RoomKind.Combat when Tuning.Current.GachaRooms: Push(new GachaScene(game, run)); break;
                case RoomKind.Combat when Tuning.Current.FusionRooms: Push(new FusionScene(game, run)); break;
                case RoomKind.Combat: PushCombat(run.GenerateEnemies(node.Id), RoomKind.Combat); break;
                case RoomKind.Elite: PushCombat(run.GenerateElite(node.Id), RoomKind.Elite); break;
                case RoomKind.Boss: PushCombat(run.GenerateBoss(), RoomKind.Boss); break;
                case RoomKind.Treasure:
                    var treasure = run.PickTreasureRelics(node.Id);
                    relicChoice = game.Track(p => p.OfferRelics(run, "treasure", treasure.Select(r => r.Definition)));
                    Push(new TreasureScene(game, run, treasure)); break;
                case RoomKind.Shop: Push(new ShopScene(game, run)); break;
                case RoomKind.Packs: Push(new ShopScene(game, run, ShopKind.Packs)); break;
                case RoomKind.Event: Push(new EventScene(game, run, node.Id)); break;
                case RoomKind.Warlock: Push(new WarlockScene(game, run)); break;
                case RoomKind.Fusion: Push(new FusionScene(game, run)); break;
                case RoomKind.Gacha: Push(new GachaScene(game, run)); break;
                case RoomKind.Purge: Push(new PurgeScene(game, run)); break;
                case RoomKind.Camp: Push(new CampScene(game, run)); break;
            }
        }

        private void TCombat(CombatScene scene)
        {
            var run = Run;
            if (scene.CombatWon && !scene.VictoryAcknowledged)
            {
                scene.VictoryAcknowledged = true;
                Sound.PlayWin();
                var state = scene.State;
                var enemies = scene.ListedEnemies();      // the original's list: dead from earlier turns already dropped
                var room = run.CurrentRoomId ?? "unknown";
                game.Track(p => p.EndCombat(state, CombatOutcome.Won));
                AfterCombat(run, state);
                var kind = scene.IsBoss ? RoomKind.Boss : scene.IsElite ? RoomKind.Elite : RoomKind.Combat;
                var gold = run.ApplyCombatVictory(state.HpAfterwards, enemies, state.GoldEarned, state.HpLostCombat, state.Turn, elite: kind == RoomKind.Elite, boss: kind == RoomKind.Boss);
                var won = new Spoils { Kind = kind, Gold = gold, Loot = state.LootBonus, Hoards = state.HoardsReward };
                KeepRun(won); OpenSpoils(won);      // the fight is hers whatever happens now
            }
            else if (scene.DeathOccurred && !scene.DeathAcknowledged)
            {
                scene.DeathAcknowledged = true;
                if (scene.State.FarewellGift != null) Farewell.Leave(game.Storage, scene.State.FarewellGift);   // Carta de Despedida
                Sound.PlayDeath();
                ForgetRun(); EndTracking(RunEnd.Death);
                Push(new DeathScene(game, scene.TurnReached, Run));
            }
        }

        /// <summary>The reward of a fight that has been won. What it brings comes from the seed and from the run as it is now, so a kept run opens the same one.</summary>
        private void OpenSpoils(Spoils won)
        {
            var run = Run; var room = run.CurrentRoomId ?? "unknown"; var gold = won.Gold;
            if (won.Kind == RoomKind.Boss)
            {
                var relics = run.PickBossRelics();
                relicChoice = game.Track(p => p.OfferRelics(run, "boss", relics.Select(r => r.Definition)));
                var cards = run.PickBossCards(room, won.Loot); bossChoice = cards.Count == 0 ? null : game.Track(p => p.OfferCards(run, "boss_reward", cards.Select(c => c.Card)));
                Push(new BossRewardScene(game, run, gold, relics, cards, run.PickBossPacks(), won.Hoards));
            }
            else if (won.Kind == RoomKind.Elite)
            {
                var relic = run.PickEliteRelic(room);
                var cards = run.PickRewardCards(room, luckBonus: RunState.EliteCardLuck, loot: won.Loot);
                cardChoice = game.Track(p => p.OfferCards(run, "elite_reward", cards.Select(c => c.Card)));
                Push(new CombatRewardScene(game, run, gold, cards, relic, elite: true, takesAll: won.Hoards));
            }
            else
            {
                var cards = run.PickRewardCards(room, loot: won.Loot);
                var second = run.FightRewards > 1 ? run.PickRewardCards(room + ":2", loot: won.Loot) : null;      // Gemelo Malvado
                cardChoice = game.Track(p => p.OfferCards(run, "reward", cards.Concat(second ?? new List<OfferedCard>()).Select(c => c.Card)));
                Push(new CombatRewardScene(game, run, gold, cards, takesAll: won.Hoards, second: second));
            }
        }
        /// <summary>The reward is over: it goes, and the fight under it (a reward that was gone on with has none).</summary>
        private void EndSpoils() { Pop(); if (Top is CombatScene) Pop(); }

        /// <summary>What a won fight leaves on the run (seeds that bloom, the captive, the wounds), with a note by the gold.</summary>
        private void AfterCombat(RunState run, CombatState state)
        {
            var caged = run.CagedAi; var cagedFloor = run.CageFloor; var deck = run.Deck.ToList();
            run.AfterCombat(state);
            if ((run.LastBloom ?? run.LastGrown) is CardDefinition now) Changed = new ChangedCardOverlay(game, run.LastBloom != null ? deck.FirstOrDefault(c => c.Id == UniqueContent.Seed) : deck.FirstOrDefault(c => BreakerContent.GrowsInto(c.Id) == now.Id), now);
            if (run.CagedAi != "" && (run.CagedAi != caged || run.CageFloor != cagedFloor)) GoldHud.Note("Jaula: " + EnemyCatalog.Definition(run.CagedAi).Name);
            if (state.SpentInks.Count > 0 && state.WrittenLines.Count > 0) GoldHud.Note("Tu Página gana " + state.WrittenLines.Count + (state.WrittenLines.Count == 1 ? " línea" : " líneas"));
            if (run.CarriedSoldiers > 0) GoldHud.Note(run.CarriedSoldiers == 1 ? "1 Soldado te sigue" : run.CarriedSoldiers + " Soldados te siguen");
            if (run.LastGrown != null && run.LastBloom != null) GoldHud.Note("¡Ahora es " + run.LastGrown.Name + "!");
            if (state.MaxHpWon > 0) GoldHud.Note("+" + state.MaxHpWon + " de vida máxima");
            foreach (var card in state.CertifiedCards) GoldHud.Note("Auténtica: " + card.Name);
            if (state.GoneForever.Count > 0) GoldHud.Note(state.GoneForever.Count == 1 ? "1 carta sale de tu mazo" : state.GoneForever.Count + " cartas salen de tu mazo");
            if (run.EchoDamage > 0) GoldHud.Note("Eco: " + Numbers.Badge(run.EchoDamage) + " para el próximo");
            if (state.CursesForDeck > 0) GoldHud.Note("+" + state.CursesForDeck + " Herida en tu mazo");
        }

        private void TCombatReward(CombatRewardScene scene)
        {
            if (!scene.Cleared) return;
            scene.Cleared = false;
            var run = Run;
            // the elite's relic is optional (2026-11-08): only a taken one is acquired
            if (scene.TookRelic && scene.Relic != null) { run.AcquireRelic(scene.Relic); game.Track(p => p.RelicGained(run, scene.Relic.Definition, "elite")); }
            foreach (var card in scene.ChosenCards) { run.AddCard(card); var choice = cardChoice; game.Track(p => p.Pick(choice, card.Id)); }
            cardChoice = null; EndSpoils();
        }

        private void TTreasure(TreasureScene scene)
        {
            if (!scene.Cleared) return;
            scene.Cleared = false;
            if (scene.Choice != null)
            {
                // Pata de Mono, Máscara Partida: the relic that asked settles its price
                if (scene.ChosenRelic != null)
                {
                    var gone = Run.ResolveRelicChoice(scene.Choice, scene.ChosenRelic);
                    game.Track(p => p.RelicGained(Run, scene.ChosenRelic.Definition, scene.Choice.Kind));
                    if (gone != null) GoldHud.Note("La pata se lleva: " + gone.Definition.Name);
                }
                Pop();
                return;
            }
            if (scene.ChosenRelic != null) TakeRelic(scene.ChosenRelic, "treasure");
            relicChoice = null;
            Pop();
        }

        private Func<List<OfferedCard>> PackReroll(PackOffer pack)
        {
            var run = Run;
            if (run == null || !run.HasRelic("loaded_die")) return null;
            return () =>
            {
                var cards = run.PickPackCards(pack, 1);
                var choice = cardChoice; game.Track(p => p.ReplaceOffer(choice, cards.Select(c => c.Card)));
                return cards;
            };
        }

        private void TShop(ShopScene scene)
        {
            if (scene.SelectedPack != null)
            {
                var pack = scene.SelectedPack; scene.SelectedPack = null; var theme = pack.Definition.Theme;
                var run = Run;
                var cards = run.PickPackCards(pack);
                cardChoice = game.Track(p => p.OfferCards(run, "pack", cards.Select(c => c.Card)));
                Push(new PackOpeningScene(game, cards, ChromaFx.Title(pack.Name, pack.Chroma, true), theme, run.Floor, pack.Chroma, CardBonus.ForRun(run), LuckReport.For(run), run.PackPicks(pack.Chroma), PackReroll(pack), pack.Strategy));
            }
            else if (scene.Cleared) { scene.Cleared = false; Pop(); }
        }

        private void TPack(PackOpeningScene scene)
        {
            if (!scene.Cleared) return;
            scene.Cleared = false;
            var choice = cardChoice;
            foreach (var card in scene.ChosenCards) { Run.AddCard(card); game.Track(p => p.Pick(choice, card.Id)); }
            cardChoice = null;
            Pop();
            if (Top is BossRewardScene boss) boss.PackDone(scene.ChosenCards);
        }

        private void TEvent(EventScene scene)
        {
            if (!scene.Cleared) return;
            scene.Cleared = false;
            // The event session has already settled its chosen outcome.
            Pop();
        }

        private void TBossReward(BossRewardScene scene)
        {
            if (scene.OpenPackRequested)
            {
                scene.OpenPackRequested = false;
                var run = Run;
                var pack = scene.ChosenPack; var cards = run.PickPackCards(pack);
                cardChoice = game.Track(p => p.OfferCards(run, "boss_pack", cards.Select(c => c.Card)));
                Push(new PackOpeningScene(game, cards, ChromaFx.Title(pack.Name, pack.Chroma, true), pack.Definition.Theme, run.Floor, pack.Chroma,
                    CardBonus.ForRun(run), LuckReport.For(run), run.PackPicks(pack.Chroma), PackReroll(pack), pack.Strategy));
            }
            else if (scene.Cleared)
            {
                scene.Cleared = false;
                foreach (var card in scene.ChosenCards) { Run.AddCard(card); var choice = bossChoice; game.Track(p => p.Pick(choice, card.Id)); }
                bossChoice = null; if (scene.ChosenRelic != null) TakeRelic(scene.ChosenRelic, "boss");
                relicChoice = null; EndSpoils();
                if (Run.OnLastFloor) { Sound.PlayFusion(); Push(new RunWonScene(game, Run)); return; }
                NextFloor();
            }
        }

        /// <summary>The end of the game: to go on down without a last floor, or to leave it there.</summary>
        private void TWon(RunWonScene scene)
        {
            var action = scene.RequestedAction; if (action == WonAction.None) return;
            scene.RequestedAction = WonAction.None;
            if (action == WonAction.Endless) { Pop(); NextFloor(); GoldHud.Note("Modo infinito"); return; }
            ForgetRun(); EndTracking(RunEnd.Quit); Run = null; PopAllExceptFirst();
        }

        private void NextFloor()
        {
            while (Top is MapScene) Pop();   // the floor behind her, and its pictures, are not needed any more
            Run.AdvanceFloor();
            if (Run.LastRaised != null) GoldHud.Note("Relicario: " + Run.LastRaised.Definition.Name + (Run.LastRaised.Chroma == ChromaKind.Diamond ? " es de diamante" : " es dorada"));
            Push(new MapScene(game, Run) { Rested = Run.RestedOnFloor });
        }

        private void TDeath(DeathScene scene)
        {
            var action = scene.RequestedAction;
            if (action == DeathAction.None) return;
            scene.RequestedAction = DeathAction.None;
            Run = null;
            if (action == DeathAction.NewGame) { PopAllExceptFirst(); Push(new CharacterSelectScene(game)); }
            else if (action == DeathAction.MainMenu) PopAllExceptFirst();
        }

        // ------------------------------------------------------------------ power telemetry (docs/telemetry.md)
        private void TakeRelic(RelicOffer relic, string source)
        {
            var run = Run; var choice = relicChoice;
            run.AcquireRelic(relic);
            game.Track(p => { p.Pick(choice, relic.Definition.Id); p.RelicGained(run, relic.Definition, source); });
        }

        private double PlayedSeconds => Math.Max(0.0, game.Time - runStarted);

        /// <summary>A new run starts its own tracker (only when the runtime set a telemetry sink).</summary>
        private void BeginTracking(RunState run)
        {
            EndTracking(RunEnd.Abandon, null);     // a tracker left open (tests, tools) keeps its last checkpoint
            game.Power = null; cardChoice = relicChoice = bossChoice = null;
            runStarted = game.Time;
            if (game.Telemetry == null || run == null) return;
            try
            {
                game.Power = new PowerTracker(run, Guid.NewGuid().ToString("D"), game.Telemetry.GameVersion, game.Telemetry.PlayerId,
                    DateTime.UtcNow.ToString("yyyy-MM-ddTHH:mm:ssZ", CultureInfo.InvariantCulture));
                game.Power.Record.KeptId = keeping ? runId : null; game.Power.Record.Sitting = sitting;
            }
            catch (Exception) { game.Power = null; }
        }

        /// <summary>The run ended: close its tracker and hand the record to the sink. An open fight is closed with it.</summary>
        private void EndTracking(RunEnd end) => EndTracking(end, Run);

        private void EndTracking(RunEnd end, RunState run)
        {
            var power = game.Power;
            game.Power = null; cardChoice = relicChoice = null;
            if (power == null || power.Finished) return;
            try
            {
                var record = power.Finish(run, end, PlayedSeconds, (Top as CombatScene)?.State);
                game.Telemetry?.Submit(record.RunId, PowerJson.Write(record));
            }
            catch (Exception) { }
        }

        /// <summary>Back on the map after something was recorded: save the run so far (it survives closing the game).</summary>
        private void CheckpointRun()
        {
            var power = game.Power; var run = Run;
            if (power == null || !power.Dirty || run == null || !(Top is MapScene) || HeroSheet != null || Pause != null || Settings != null) return;
            try
            {
                var record = power.Checkpoint(run, PlayedSeconds);
                game.Telemetry?.Checkpoint(record.RunId, PowerJson.Write(record));
            }
            catch (Exception) { game.Power = null; }
        }

        /// <summary>The game is closing: a run still on is sent as "quit" (the runtime uploads it on the next start if needed).</summary>
        public void EndSession() => EndTracking(RunEnd.Quit);
    }
}
