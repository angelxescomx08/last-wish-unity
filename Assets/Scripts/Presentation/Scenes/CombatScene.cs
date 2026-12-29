using System;
using System.Collections.Generic;
using System.Linq;
using System.Numerics;
using LastWish.Domain;

namespace LastWish.Presentation
{
    /// <summary>scenes/combat_scene.CardPose: where a card is drawn (centre, size, tilt, face layout scale).</summary>
    public sealed class CardPose
    {
        public float X, Y, Scale = 1f, Angle;
        public CardPose(float x, float y, float scale = 1f, float angle = 0f) { X = x; Y = y; Scale = scale; Angle = angle; }
        public CardPose Copy() => new CardPose(X, Y, Scale, Angle);
    }

    /// <summary>
    /// scenes/combat_scene.py: the battle screen — hand fan with tweened motion and deals, card play (drag / click / keys),
    /// golden cast replays, animated enemies and hero, enemy turn, tooltips, history, inspect panel and Mage elements.
    /// Rules stay in <see cref="CombatState"/>; this only presents and forwards input.
    /// </summary>
    public sealed partial class CombatScene : Scene
    {
        // ------------------------------------------------------------------ layout (virtual 1280×720)
        private const int TopBarH = 68, HandAreaY = 465, CardY = 524, CardGap = 28, CardAreaX0 = 180, CardAreaX1 = 1100;
        private const int EnemyY = 125, PlayerX = 195, PlayerY = 90;
        private const int ManaCx = 68, ManaCy = 595, ManaR = 42;
        private const int DrawX = 1160, DrawY = 484, DiscardX = 1160, DiscardY = 596;
        private const int EndTurnX = 1074, EndTurnY = 9, EndTurnW = 196, EndTurnH = 48;
        private const float EnemyPhaseTime = 1.3f, DrawAfterCast = 0.28f, DrawAfterGoldenCast = 0.22f;

        private static readonly Dictionary<string, string> CardNamesEs = new Dictionary<string, string> { ["status_espora"] = "Espora", ["status_moho"] = "Moho" };
        private static readonly Rgba Toxic = new Rgba(170, 230, 70), HealText = new Rgba(120, 236, 120), VengeanceText = new Rgba(255, 90, 70), DebuffText = new Rgba(220, 120, 240),
            FusionText = new Rgba(255, 150, 206);
        private const float VengeanceDelay = 1.0f, ReactionDelay = 0.35f;
        public const float LongPress = 0.5f;
        private static readonly Rgba TargetingColor = new Rgba(255, 190, 50);
        private const int PlayLineY = HandAreaY;
        private static readonly float HandBaseY = CardY + CardWidget.CardH / 2f - 12;
        /// <summary>How large the card that is looked at gets: on a phone, large enough to be read.</summary>
        private static float HoverScale => Device.Touch ? 1.5f : 1.3f;
        private static float NeighbourPush => Device.Touch ? 62f : 46f;
        private const float AimScale = 1.1f, MaxTilt = 10f, TiltStep = 2.5f, Ease = 16f, EaseHeld = 32f, LeaveSeconds = 0.3f;
        private static readonly (float x, float y) AimCenter = (640f, 500f), CastStage = (572f, 350f);
        private const float CastIntro = 0.35f, CastGap = 0.65f, CastOutro = 0.8f, KillHold = 0.7f, DeathHold = 0.35f;
        private static readonly Rgba[] Gold = { new Rgba(255, 250, 210), new Rgba(255, 214, 90), new Rgba(230, 150, 30), new Rgba(140, 80, 10) };
        private static readonly Rgba[] Gold2 = { Gold[0], Gold[1] }, Gold3 = { Gold[0], Gold[1], Gold[2] };
        private static readonly (int x, int y) EnemyHitPad = (40, 70);
        private static readonly Rgba Playable = new Rgba(255, 212, 60), Held = new Rgba(240, 232, 214);

        // ------------------------------------------------------------------ state
        private readonly CombatState state;
        private readonly IReadOnlyList<OwnedRelic> relics;
        /// <summary>The relics as the run lists them (fused relics share a box).</summary>
        private readonly IReadOnlyList<RelicSlot> ownSlots;
        private IReadOnlyList<RelicSlot> slotsNow; private (int lent, int gone) slotsAre;
        /// <summary>The same, with the ones that were lent for this fight first and without the ones that were sacrificed in it.</summary>
        private IReadOnlyList<RelicSlot> slots
        {
            get
            {
                var now = (state.LentRelics.Count, state.SacrificedRelics.Count); if (slotsNow != null && slotsAre == now) return slotsNow;
                slotsAre = now; if (now.Item1 + now.Item2 == 0) return slotsNow = ownSlots;
                return slotsNow = state.LentRelics.Select(r => new RelicSlot(new[] { r })).Concat(ownSlots.Select(s => s.Parts.Where(p => !state.SacrificedRelics.Contains(p)).ToArray()).Where(p => p.Length > 0).Select(p => new RelicSlot(p))).ToList();
            }
        }
        private readonly IBackdrop backdrop;
        private float idleTime;
        private string heroAction;           // attack | guard | hurt | cast | death
        private readonly string heroId;
        private readonly HeroSheets heroSheets;
        private readonly bool hasHeroSprites;
        private const float IdleCycle = 1.6f;   // the original's shared idle clock (IDLE_CYCLE_SECONDS): UI pulses and enemies
        private readonly float heroIdleCycle;   // the hero's own idle loop (the rogue's is 2 s, like her card art)
        private float heroIdleTime;
        private float heroActionTime;
        public bool IsBoss { get; }
        public bool IsElite { get; }
        private bool victoryAcknowledged, deathAcknowledged;
        private readonly int initialEnemyCount;
        private readonly FxLayer fx;

        private (float x, float y) mouse;
        private readonly CardPlayInput play = new CardPlayInput(PlayLineY);
        private readonly Dictionary<CardDefinition, CardPose> motion = new Dictionary<CardDefinition, CardPose>();
        private readonly Dictionary<CardDefinition, Deal> deals = new Dictionary<CardDefinition, Deal>();
        private readonly List<float> dealPlan = new List<float>();
        private sealed class Leaving { public CardDefinition Card; public CardPose Pose; public float Age, Go; public Big Dmg, Blk; public bool Burn, Power; public CardBurn Fire; }
        private readonly List<Leaving> leaving = new List<Leaving>();
        private readonly List<float> castAt = new List<float>();
        private sealed class Sequence
        {
            public CardDefinition Card; public Big Dmg, Blk; public PlayResult Result; public bool Attack; public string Action;
            public CardPose Start; public float T, Pulse; public int Fired; public Big PrevBlock; public Big[] PrevHp;
            /// <summary>Statuses shown before the next cast (display order) and the hero's, to announce what each cast adds.</summary>
            public StatusSet[] PrevStatuses; public StatusSet PrevHero;
            /// <summary>When each cast fires, and what the rules said of this play (the next play writes over the state's own lists).</summary>
            public List<float> At; public List<SideBlow> Blows; public List<ReactionEvent> Reactions;
            /// <summary>Another card has been played meanwhile: it goes on behind it, faster, and no longer decides what the bars show.</summary>
            public bool Behind; public float Rate = 1f; public (float x, float y) Place = CastStage; public float Size = 0.95f;
            public List<(Big hp, Big block)> Bars; public Big? PrevMana;
            public Big Face; public uint Ready;
            public float TimeOf(int k) => At.Count == 0 ? CastIntro : At[Math.Min(k, At.Count - 1)];
        }
        /// <summary>The golden card being replayed; <see cref="behind"/>: the ones still going on after another card was played.</summary>
        private Sequence sequence;
        private readonly List<Sequence> behind = new List<Sequence>();
        /// <summary>The bars as each cast of <see cref="sequence"/> leaves them.</summary>
        private List<(Big hp, Big block)> castEnemies;
        /// <summary>The player asked to end the turn while something was still being shown.</summary>
        private bool endQueued;
        private float holdTime;
        private List<(Big hp, Big block)> shownEnemies;
        private Big? shownPlayerBlock;
        /// <summary>Statuses and mana drawn during a golden replay (cast by cast), like <see cref="shownEnemies"/>.</summary>
        private StatusSet[] shownStatuses;
        private StatusSet shownHeroStatuses;
        private Big? shownMana;
        private readonly BurstParticles bursts = new BurstParticles(400, 11);
        private readonly Rng rng = new Rng(97);
        private float fxTime;

        /// <summary>Display index → index in <see cref="CombatState.Enemies"/>: the original drops the dead from its list after each enemy turn.</summary>
        private readonly List<int> view = new List<int>();
        private readonly Dictionary<string, EnemyAnimator> animById = new Dictionary<string, EnemyAnimator>();
        private readonly Dictionary<string, int> slotOf = new Dictionary<string, int>();
        private readonly EnemyFormation formation;
        private readonly List<(EnemyAnimator anim, int slot)> gone = new List<(EnemyAnimator, int)>();
        private readonly HashSet<string> avenging = new HashSet<string>();
        private readonly Dictionary<int, EnemyAnimator> enemyAnims = new Dictionary<int, EnemyAnimator>();
        /// <summary>When the hero reels or falls: one entry per attacker that wounds her.</summary>
        private readonly List<(float at, string name)> heroHurts = new List<(float, string)>();
        private void HurtHero(float at, bool dies) => heroHurts.Add((at, dies ? "death" : "hurt"));
        private readonly HeroFx heroFx;

        private readonly List<IRect> cardRects = new List<IRect>();
        private readonly List<IRect> enemyRects = new List<IRect>();
        private readonly List<IRect> relicRects = new List<IRect>();
        private IRect? playerRect, endTurnRect, drawPileRect, discPileRect;
        private readonly IRect relicCollectionRect = new IRect(10, 16, 164, 36), handCollectionRect = new IRect(12, 668, 150, 36), drawInfoRect = new IRect(872, 12, 194, 42);
        public static readonly IRect PauseRect = new IRect(460, 16, 64, 36);
        public static readonly IRect ElementsButtonRect = new IRect(118, 618, 46, 36);
        private readonly ManaOrb orb = new ManaOrb();
        private float enemyPhase;
        /// <summary>The button of the map, which says the floor. The run's buttons (pause, hero, map) are drawn by the <see cref="SceneManager"/> over the scene, side by side.</summary>
        public static readonly IRect MapRect = new IRect(PauseRect.Right + 6 + PauseRect.W + 6, PauseRect.Y, 136, PauseRect.H);
        private const int TurnX = 804;
        private bool mouseDown;
        private readonly List<int> cardDrawOrder = new List<int>();

        private int? hoveredCard, hoveredEnemy, hoveredRelic;
        private bool hoveredPlayer, hoveredMana, hoveredDrawPile, hoveredDiscPile;
        private struct Detail { public bool Intent; public int Owner; public int J; }   // Owner -1 = the hero
        private Detail? hoveredDetail;
        private readonly List<EntityHitboxes> enemyHitboxes = new List<EntityHitboxes>();
        private readonly EntityHitboxes playerHitboxes = new EntityHitboxes();
        /// <summary>Active powers as badges under the hero's statuses (Detail.Owner == PowerOwner on hover).</summary>
        private readonly PowerBar powerBar = new PowerBar();
        private const int PowerOwner = -2;

        private IOverlay overlay;
        private string feedbackText = "";
        private float feedbackTime;
        private readonly ActionBanners banners = new ActionBanners();
        private readonly ReactionShow reactionShow;
        /// <summary>Blows, shields, kills and reactions sound on the frame they land on screen.</summary>
        private readonly SoundCues cues;
        /// <summary>Who does what to whom: bolts, slashes, the hero's shield, buff and curse arrows, the power sigil, the wound pulse.</summary>
        private readonly CombatFx combatFx;
        /// <summary>HP that fused powers take at the start of the hero's turn, held on the enemies' bars until their bolt lands.</summary>
        private readonly List<(string id, Big lost, float at)> heldLoss = new List<(string, Big, float)>();
        private float heldClock;
        private readonly Dictionary<ReactionKind, int> reactionsExplained = new Dictionary<ReactionKind, int>();
        private int previewSig; private bool previewValid; private PlayPreview previewCached;
        private readonly Dictionary<int, ReactionKind> reactHints = new Dictionary<int, ReactionKind>();
        private readonly Dictionary<int, ReactionKind> reactDomain = new Dictionary<int, ReactionKind>();
        private ((float x, float y) pos, int who, float held)? longPress;   // who: -1 hero, i enemy
        private readonly CombatLog log = new CombatLog();
        private readonly CombatLogStrip logStrip = new CombatLogStrip();
        private readonly LogDetail logDetail = new LogDetail();
        private readonly Dictionary<string, Sprite?> portraits = new Dictionary<string, Sprite?>();

        public CombatScene(GameContext game, CombatState state, IReadOnlyList<OwnedRelic> relics, bool isBoss = false, IReadOnlyList<RelicSlot> slots = null, int floor = 0, PlacePlan place = null) : base(game)
        {
            Floor = floor > 0 ? floor : state != null && state.Enemies.Count > 0 ? state.Enemies.Max(e => e.Floor) : 1;
            this.state = state ?? throw new ArgumentNullException(nameof(state)); state.Filming = true;
            this.relics = relics ?? Array.Empty<OwnedRelic>();
            ownSlots = slots ?? this.relics.Select(r => new RelicSlot(new[] { r })).ToList();
            backdrop = place != null ? Backdrops.ForFight(game.Art, place) : Backdrops.ForFloor(game.Art, state.Enemies.Count > 0 ? state.Enemies.Max(e => e.Floor) : 1);
            if (place != null) Places.Ahead(place, tall: true);   // the reward is given in the same place
            var heroName = state.Hero.Name;
            heroId = Art.HeroIdFor(heroName) ?? "warrior";
            hasHeroSprites = Art.HeroIdFor(heroName) != null;
            heroSheets = game.Art.Hero(heroId);
            heroIdleCycle = heroSheets.Seconds("idle");
            Sound.HeroAttack = "attack_" + heroId;   // her own blows: longsword, daggers or arcane spells
            IsBoss = isBoss;
            for (var i = 0; i < state.Enemies.Count; i++) { view.Add(i); if (state.Enemies[i].Definition.Elite) IsElite = true; }
            initialEnemyCount = state.Enemies.Count;
            fx = new FxLayer(game.Art, game.Fonts.Get(16));
            var large = 0; var bringsSmall = false;
            for (var i = 0; i < state.Enemies.Count; i++)
            {
                var enemy = state.Enemies[i];
                var sheet = game.Art.SheetForEnemy(enemy.Definition.Name);
                if (sheet != null) { animById[enemy.Id] = new EnemyAnimator(sheet, 31 + 17 * i, 0.47f * i); Sound.Preload(EnemySounds(sheet)); }
                if (sheet != null && sheet.IsBoss) large++;
                var profile = EnemyCatalog.Profile(enemy.Definition.Ai);
                if (profile == null) continue;
                foreach (var ai in profile.Summons.Concat(profile.Spawns))
                {
                    var spawned = EnemyCatalog.Definition(ai);
                    var spawnedSheet = game.Art.SheetForEnemy(spawned.Name);   // preload: the first arrival does not stall
                    if (spawnedSheet != null) Sound.Preload(EnemySounds(spawnedSheet));
                    if (!EnemyField.IsLarge(spawned)) bringsSmall = true;
                }
            }
            formation = new EnemyFormation(EnemyFormation.Choose(large, bringsSmall));
            for (var i = 0; i < state.Enemies.Count; i++)
            {
                var enemy = state.Enemies[i];
                if (formation.Shape == EnemyFormation.Kind.Line3) { slotOf[enemy.Id] = i; continue; }
                var isLarge = animById.TryGetValue(enemy.Id, out var a) && a.Sheet.IsBoss;
                var slot = formation.Pick(isLarge, slotOf.Values.ToList(), Array.Empty<int>());
                slotOf[enemy.Id] = slot >= 0 ? slot : formation.AnyOfSize(isLarge);
            }
            SyncEnemyAnims(null);
            var strike = hasHeroSprites ? heroSheets.StrikeSeconds : 0f;
            var castRelease = heroSheets.CastSeconds;
            // authored sheets (cast event): the ward and the kneel follow their clips; the rogue's and the mage's art
            // (docs/art-style.md) use the cyan/violet arcane palette
            var authored = (heroId == "warrior" || heroId == "rogue" || heroId == "mage") && castRelease > 0;
            if (strike > 0)
                heroFx = new HeroFx(strike, 5, 260, heroSheets.StrikeOffset, heroSheets.CastOffset, castRelease > 0 ? castRelease : (float?)null,
                    heroId == "mage" || heroId == "rogue",
                    authored ? heroSheets.Seconds("guard") * 0.4f : (float?)null, authored ? heroSheets.Seconds("death") * 0.6f : (float?)null);
            AnnouncePair();
            reactionShow = new ReactionShow(bursts, 17);
            cues = new SoundCues(Sound);
            combatFx = new CombatFx(Art); legion = new Legion(Art); if (heroId == "warrior") legion.Load();
            log.Turn(state.Turn);
            ShowOpening();
            logStrip.Sync(log);
        }

        public CombatState State => state;
        /// <summary>The floor of the run, always on the top bar.</summary>
        public int Floor { get; }
        /// <summary>The enemies the original's list still holds (it drops the dead after each enemy turn): the victory gold counts these.</summary>
        public List<EnemyState> ListedEnemies() { var list = new List<EnemyState>(); for (var i = 0; i < EnemyCount; i++) list.Add(E(i)); return list; }
        public CombatLog Log => log;
        public int TurnReached => state.Turn;
        public string HeroAction => heroAction;
        public IReadOnlyDictionary<int, EnemyAnimator> EnemyAnimators => enemyAnims;
        public override (Anchor anchor, float x, float y)? GoldHudPos => (Anchor.TopLeft, 12, 476);
        /// <summary>A list or a choice of cards covers the fight, purse included.</summary>
        public override bool ShowGoldHud => overlay == null;
        public override void Closed() { Backdrops.Close(backdrop); if (Device.Small) Art.TrimEnemies(8); }
        public override RectF? PauseButtonRect => PauseRect;
        public override bool HasOverlay => overlay != null;
        /// <summary>A card is held (Escape cancels it before the pause menu opens).</summary>
        public bool HoldingCard => play.Active;
        public IOverlay Overlay => overlay;

        private EnemyState E(int i) => state.Enemies[view[i]];
        private int EnemyCount => view.Count;
        private int? ViewOf(int domainIndex) { var i = view.IndexOf(domainIndex); return i >= 0 ? i : (int?)null; }
        private int? ViewOfId(string id) { for (var i = 0; i < view.Count; i++) if (E(i).Id == id) return i; return null; }
        private int? Domain(int? viewIndex) => viewIndex.HasValue && viewIndex.Value >= 0 && viewIndex.Value < view.Count ? view[viewIndex.Value] : (int?)null;
        private CardInfo Info(CardDefinition card) => Game.Data.Card(card);
        private bool Unplayable(CardDefinition card) => Info(card).Unplayable && !(state.WoundsPlayable && card.Id == StrategyContent.Wound);   // Dolor Útil
        private bool Affordable(CardDefinition card) => state.CanPay(card);   // mana, or life with the Moneda de Sangre
        private bool CanPlayNow(CardDefinition card) => !Unplayable(card) && Affordable(card) && state.PlayBlock(card) == "";
        /// <summary>Mana the orb shows: the real value, or the cast being replayed.</summary>
        private Big ShownMana => shownMana ?? state.Mana;
        private float HeroSeconds(string name) => name != null ? heroSheets.Seconds(name) : 0f;

        // ------------------------------------------------------------------ outcome
        /// <summary>A multi-cast replay or a killing blow is still on screen (victory waits for it).</summary>
        public bool PresentationBusy => sequence != null || behind.Count > 0 || holdTime > 0;
        /// <summary>Nobody left to fight: only the last animations remain.</summary>
        private bool FightOver { get { if (state.Hp <= 0) return true; for (var i = 0; i < EnemyCount; i++) if (E(i).Alive) return false; return true; } }
        /// <summary>The player's hand is hers again: the enemies are done, although her powers may still be acting.</summary>
        private bool HandFree => !TurnPlaying && !state.Finished;

        public bool DeathOccurred
        {
            get
            {
                if (PresentationBusy || heroHurts.Count > 0) return false;
                if (heroAction == "death" && heroActionTime < HeroSeconds("death") + DeathHold) return false;
                return state.Hp <= 0;
            }
        }

        public bool CombatWon
        {
            get
            {
                if (victoryAcknowledged || PresentationBusy || EnemiesDying) return false;
                if (initialEnemyCount == 0) return false;
                for (var i = 0; i < EnemyCount; i++) if (E(i).Alive) return false;
                return true;
            }
        }

        public bool VictoryAcknowledged { get => victoryAcknowledged; set => victoryAcknowledged = value; }
        public bool DeathAcknowledged { get => deathAcknowledged; set => deathAcknowledged = value; }

        public bool EnemiesDying { get { foreach (var a in animById.Values) if (a.Dead && !a.DeathDone) return true; return false; } }

        // ------------------------------------------------------------------ protocol
        public override void HandleEvent(in InputEvent e)
        {
            if (overlay != null) { overlay.HandleEvent(e); return; }
            if (e.IsLeftDown && !play.Active && TouchNote(e.X, e.Y)) return;
            if (logStrip.HandleEvent(e)) { if (e.Type == EventType.MouseMove) mouse = e.Pos; return; }
            // the enemies' turn is only hurried; as her own begins she can already pick a card while her powers act
            if ((TurnPlaying || enemyPhase > 0 && state.Turn > 1 && !Picks(e)) && (e.Type == EventType.MouseDown && e.Button == 1 || e.Type == EventType.KeyDown && e.Key != Key.Escape)) { hurry = true; return; }
            if (PresentationBusy && FightOver && (e.Type == EventType.MouseDown || e.Type == EventType.KeyDown)) return;
            switch (e.Type)
            {
                case EventType.MouseMove:
                    mouse = e.Pos;
                    if (longPress.HasValue && Math.Abs(e.X - longPress.Value.pos.x) + Math.Abs(e.Y - longPress.Value.pos.y) > 10) longPress = null;
                    play.Move(e.Pos, EnemyAt(e.Pos));
                    if (play.Active) ClearHover(); else UpdateHover(e.Pos);
                    break;
                case EventType.MouseDown when e.Button == 1:
                    mouseDown = true;
                    if (!play.Active)
                    {
                        var who = InspectableAt(e.Pos);
                        longPress = who.HasValue ? (e.Pos, who.Value, 0f) : (((float, float), int, float)?)null;
                    }
                    HandleClick(e.Pos);
                    break;
                case EventType.MouseUp when e.Button == 1:
                    mouseDown = false; longPress = null;
                    HandleRelease(e.Pos);
                    break;
                case EventType.MouseDown when e.Button == 3:
                    {
                        var who = play.Active ? null : InspectableAt(e.Pos);
                        if (who.HasValue) OpenInspect(who.Value); else CancelSelection();
                        break;
                    }
                case EventType.KeyDown:
                    HandleKey(e.Key);
                    break;
            }
        }

        /// <summary>A click or a key that has to do with her cards or with ending the turn.</summary>
        private bool Picks(in InputEvent e) => HandFree && (play.Active || (e.Type == EventType.MouseDown ? CardAt(e.Pos).HasValue || endTurnRect.HasValue && endTurnRect.Value.Contains(e.X, e.Y)
            : e.Key == Key.E || e.Key >= Key.D1 && e.Key <= Key.D9));

        public override void Update(float dt)
        {
            if (endQueued && !TurnPlaying) dt *= 1.8f;   // she is done: what is left goes by faster
            if (hurry && (TurnPlaying || enemyPhase > 0)) dt *= 3f;   // the player wants the enemies to be quick
            var pdt = Math.Max(0f, dt);
            AdvanceHeroAnimation(pdt);
            (float, float) hero = (PlayerX + EntityWidget.PlayerW / 2f, PlayerY + EntityWidget.PlayerH / 2f - 8);
            foreach (var pair in enemyAnims)
                if (pair.Value.Style.Blades && pair.Key < EnemyCount) { pair.Value.Blades = E(pair.Key).Statuses[StatusKind.Blades].Count(); pair.Value.Target = hero; }
            foreach (var pair in enemyAnims) if (pair.Key < EnemyCount) { ShownBar(E(pair.Key), E(pair.Key).Statuses, out var now); pair.Value.Resting = now != null && now[StatusKind.Buried] > 0 ? "under" : "idle"; }   // El Ciempiés, Bajo Tierra
            foreach (var anim in animById.Values) anim.Update(dt);
            UpdateAlly(dt);
            gone.RemoveAll(g => !g.anim.Busy);
            AnnounceVengeance();
            heroFx?.Update(dt);
            for (var i = heroHurts.Count - 1; i >= 0; i--)
            {
                var (at, name) = heroHurts[i]; at -= pdt;
                if (at > 0) heroHurts[i] = (at, name); else { heroHurts.RemoveAt(i); PlayHeroAction(name); }
            }
            backdrop.Update(pdt);
            if (overlay != null) play.Cancel();
            if (overlay != null && overlay.Dismissed) { if (!(overlay is PickViewer)) Sound.PlayCancel(); overlay = null; }
            feedbackTime = Math.Max(0f, feedbackTime - dt);
            askTarget = Math.Max(0f, askTarget - pdt);
            banners.Update(dt); UpdateNotes(pdt);
            orb.Update(dt, ShownMana, state.ManaMaximum); UpdateMulti(pdt);
            var wasEnemyPhase = enemyPhase > 0;
            enemyPhase = Math.Max(0f, enemyPhase - pdt);
            if (wasEnemyPhase && enemyPhase <= 0) hurry = false;
            UpdateSoon(pdt); UpdatePops(pdt); UpdateEntering(pdt);
            powerBar.Update(pdt);
            fx.Update(dt);
            fxTime += pdt;
            AdvanceCards(pdt);
            bursts.Update(dt);
            holdTime = Math.Max(0f, holdTime - pdt);
            AdvanceSequence(pdt);
            reactionShow.Update(dt);
            cues.Update(pdt);
            combatFx.Update(pdt); legion.Update(pdt);
            UpdateCuts(pdt); UpdateHeld(pdt); UpdateHeldLoss(pdt); UpdateLag(pdt);
            if (longPress.HasValue && overlay == null)
            {
                var lp = longPress.Value; lp.held += pdt; longPress = lp;
                if (lp.held >= LongPress) { longPress = null; OpenInspect(lp.who); }
            }
            logStrip.Sync(log);
            logStrip.Update(dt);
            OpenPick();
            if (endQueued && !PresentationBusy && enemyPhase <= 0 && overlay == null) { endQueued = false; if (!FightOver && state.Pick == null) DoEndTurn(); }
            overlay?.Update(dt);
        }

        // ------------------------------------------------------------------ hit tests and hover
        private int? EnemyAt((float x, float y) pos)
        {
            for (var i = 0; i < enemyRects.Count; i++)
                if (i < EnemyCount && E(i).Alive && enemyRects[i].Inflate(EnemyHitPad.x, EnemyHitPad.y).Contains(pos.x, pos.y)) return i;
            return null;
        }

        private int? CardAt((float x, float y) pos)
        {
            for (var k = cardDrawOrder.Count - 1; k >= 0; k--)
            {
                var i = cardDrawOrder[k];
                if (i < state.Hand.Count && i < cardRects.Count && cardRects[i].Contains(pos.x, pos.y)) return i;
            }
            return null;
        }

        private void ClearHover()
        {
            hoveredCard = hoveredEnemy = hoveredRelic = null;
            hoveredPlayer = hoveredMana = hoveredDrawPile = hoveredDiscPile = false;
            hoveredDetail = null;
        }

        private Detail? DetailAt((float x, float y) pos)
        {
            for (var i = 0; i < enemyHitboxes.Count; i++)
            {
                if (i < EnemyCount && !E(i).Alive) continue;
                var boxes = enemyHitboxes[i];
                if (boxes.Intent.HasValue && boxes.Intent.Value.Inflate(6, 6).Contains(pos.x, pos.y)) return new Detail { Intent = true, Owner = i };
                for (var j = 0; j < boxes.Statuses.Count; j++) if (boxes.Statuses[j].Rect.Contains(pos.x, pos.y)) return new Detail { Owner = i, J = j };
            }
            for (var j = 0; j < playerHitboxes.Statuses.Count; j++) if (playerHitboxes.Statuses[j].Rect.Contains(pos.x, pos.y)) return new Detail { Owner = -1, J = j };
            var power = powerBar.At(pos.x, pos.y);
            if (power.HasValue) return new Detail { Owner = PowerOwner, J = power.Value };
            return null;
        }

        private void UpdateHover((float x, float y) pos)
        {
            var previous = hoveredCard;
            ClearHover();
            var card = CardAt(pos);
            if (card.HasValue) { hoveredCard = card; if (card != previous) Sound.PlayNav(); return; }
            hoveredDetail = DetailAt(pos);
            if (hoveredDetail.HasValue) return;
            for (var i = 0; i < enemyRects.Count; i++) if (enemyRects[i].Contains(pos.x, pos.y)) { hoveredEnemy = i; return; }
            for (var i = 0; i < relicRects.Count; i++) if (relicRects[i].Contains(pos.x, pos.y)) { hoveredRelic = i; return; }
            if (playerRect.HasValue && playerRect.Value.Contains(pos.x, pos.y)) { hoveredPlayer = true; return; }
            float mx = pos.x - ManaCx, my = pos.y - ManaCy;
            if (mx * mx + my * my <= ManaR * ManaR) { hoveredMana = true; return; }
            if (drawPileRect.HasValue && drawPileRect.Value.Contains(pos.x, pos.y)) { hoveredDrawPile = true; return; }
            if (discPileRect.HasValue && discPileRect.Value.Contains(pos.x, pos.y)) { hoveredDiscPile = true; return; }
        }

        // ------------------------------------------------------------------ input
        private void HandleClick((float x, float y) pos)
        {
            if (ElementsRelevant() && ElementsButtonRect.Contains(pos.x, pos.y)) { OpenElementWheel(); return; }
            var onRelic = relicRects.FindIndex(r => r.Contains(pos.x, pos.y));   // the case opens on the one she touched
            if (onRelic >= 0 || relicCollectionRect.Contains(pos.x, pos.y)) { overlay = new RelicViewer(Game, slots, onRelic); Sound.PlayConfirm(); return; }
            if (handCollectionRect.Contains(pos.x, pos.y)) { overlay = new PileViewer(Game, "Tu mano", state.Hand, CombatBonus()); Sound.PlayCard(); return; }
            if (drawPileRect.HasValue && drawPileRect.Value.Contains(pos.x, pos.y)) { overlay = new PileViewer(Game, "Pila de Robo", state.DrawPile, CombatBonus()); Sound.PlayCard(); return; }
            if (discPileRect.HasValue && discPileRect.Value.Contains(pos.x, pos.y)) { overlay = new PileViewer(Game, "Pila de Descarte", state.DiscardPile, CombatBonus()); Sound.PlayCard(); return; }
            if (endTurnRect.HasValue && endTurnRect.Value.Contains(pos.x, pos.y)) { AskEndTurn(); return; }
            var cardIndex = CardAt(pos);
            if (cardIndex.HasValue) { PickCard(cardIndex.Value, pos); return; }
            if (play.Active) { Finish(play.Click(pos, EnemyAt(pos))); return; }
            CancelSelection();
        }

        /// <summary>combat_card_bonus: Ataque + Orbe de Fuego + Fuerza, Destreza.</summary>
        private CardBonus CombatBonus() => new CardBonus(state.Hero.AttackBonus + RelicTotal("fire_orb", 4) + state.Strength, state.Hero.Dexterity);

        private int RelicTotal(string tag, int amount)
        {
            long total = 0;
            foreach (var r in relics) if (r.Active && r.Definition.Tag == tag) total += (long)amount * r.Multiplier;
            return (int)Math.Min(int.MaxValue, total);
        }

        private void HandleRelease((float x, float y) pos)
        {
            if (play.Active && !play.Sticky) Finish(play.Release(pos, EnemyAt(pos)));
        }

        private List<int> AliveViews()
        {
            var alive = new List<int>();
            for (var i = 0; i < EnemyCount; i++) if (E(i).Alive) alive.Add(i);
            return alive;
        }

        private void HandleKey(Key key)
        {
            if (key == Key.Escape) CancelSelection();
            else if (key >= Key.D1 && key <= Key.D9)
            {
                var index = key - Key.D1;
                if (index < state.Hand.Count) PickCard(index, null);
            }
            else if (key == Key.Left || key == Key.Right || key == Key.Tab) play.CycleTarget(AliveViews(), key == Key.Left ? -1 : 1);
            else if (key == Key.Return || key == Key.KeypadEnter || key == Key.Space) { if (play.Active) Finish(play.Confirm()); }
            else if (key == Key.E) AskEndTurn();
            else if (key == Key.I && !play.Active && InspectableAt(mouse).HasValue) OpenInspect(InspectableAt(mouse).Value);
            else if (key == Key.R && ElementsRelevant()) OpenElementWheel();
        }

        private static TargetKind KindOf(CardInfo info) => info.Target == "ENEMY" ? TargetKind.Enemy : info.Target == "ALL_ENEMIES" ? TargetKind.AllEnemies : TargetKind.Self;

        /// <summary>Ends the turn, or leaves it asked for until what is still being shown is over (picking a card takes it back).</summary>
        private void AskEndTurn()
        {
            if (TurnPlaying || state.Pick != null || FightOver) return;
            if (enemyPhase <= 0 && !PresentationBusy) DoEndTurn(); else if (!endQueued) { endQueued = true; play.Cancel(); Sound.PlayConfirm(); }
        }

        private void PickCard(int index, (float x, float y)? pos)
        {
            var card = state.Hand[index];
            if (state.Pick != null || deals.TryGetValue(card, out var coming) && coming.Waiting) return;   // it is still in the pile
            endQueued = false;
            var why = Unplayable(card) ? "Esta carta no se puede jugar" : state.PlayBlock(card);
            if (why != "") { ShowError(why); return; }
            if (!Affordable(card)) { orb.Error(); ShowError(state.PaysWithBlood && !UniqueContent.SpendsAllMana(card) ? "No sobrevivirías al pago" : "Maná insuficiente"); return; }
            var kind = KindOf(Info(card));
            if (!pos.HasValue)
            {
                var alive = AliveViews();
                play.PickWithKey(index, kind, alive.Count > 0 ? alive[0] : (int?)null);
            }
            else play.Pick(index, kind, pos.Value);
            hoveredCard = null;
            Sound.PlayCardLift();
        }
        /// <summary>The per-enemy sounds of a sheet: one per animation that strikes and its death (Tools/PixelLab/pixellab_sfx.py,
        /// Game/Audio/Enemies/); an enemy without them uses the generic ones.</summary>
        private static IEnumerable<string> EnemySounds(EnemySheet sheet)
        {
            foreach (var animation in sheet.Strikes.Keys) yield return StrikeSound(sheet, animation);
            yield return DeathSound(sheet);
        }
        private static string StrikeSound(EnemySheet sheet, string animation) => SoundPlayer.EnemyPrefix + (sheet.Sounds.TryGetValue(animation, out var lent) ? lent : sheet.Id + "_" + animation);
        private static string DeathSound(EnemySheet sheet) => StrikeSound(sheet, "death");

        private void Finish(PlayRequest? request)
        {
            if (request.HasValue) DoPlayCard(request.Value.CardIndex, request.Value.TargetIndex);
        }

        public void CancelSelection()
        {
            if (play.Cancel()) Sound.PlayCancel();
        }

        private void ShowError(string message)
        {
            feedbackText = message; feedbackTime = 1.8f;
            Sound.PlayError();
        }

        /// <summary>Right click / long press / I: the inspect panel of an enemy (view index) or the hero (-1).</summary>
        private int? InspectableAt((float x, float y) pos)
        {
            var i = EnemyAt(pos);
            if (i.HasValue) return i;
            if (playerRect.HasValue && playerRect.Value.Contains(pos.x, pos.y)) return -1;
            return null;
        }

        public void OpenInspect(int who)
        {
            TooltipContent content; Sprite? portrait;
            if (who >= 0 && who < EnemyCount)
            {
                var enemy = E(who);
                content = Tooltip.Enemy(Game, enemy, enemy.HitDamage(state.HeroStatuses), state);
                portrait = Portrait(enemy.Definition.Name);
            }
            else if (who == -1) { content = Tooltip.Player(Game, state, IncomingDamage(), state.Hero.Luck); portrait = Portrait(CombatLog.Hero); }
            else return;
            play.Cancel();
            ClearHover();
            overlay = new InspectOverlay(Game, content, portrait);
            Sound.PlayConfirm();
        }

        public void OpenElementWheel()
        {
            play.Cancel();
            overlay = new ElementWheelOverlay(Game);
            Sound.PlayConfirm();
        }

        // ------------------------------------------------------------------ derived values
        public bool NothingToPlay
        {
            get { foreach (var c in state.Hand) if (CanPlayNow(c)) return false; return true; }
        }

        /// <summary>Damage every living enemy's ATTACK intent will deal this enemy turn (before block); the standing banner takes
        /// whole blows until it falls, and the enemies that cannot hit her now do not count.</summary>
        private Big IncomingDamage()
        {
            Big total = 0, banner = state.BannerHp;
            for (var i = 0; i < EnemyCount; i++)
            {
                var e = E(i);
                if (!e.Alive || e.SeenIntent.Kind != IntentKind.Attack || !state.CanHit(e)) continue;
                var hit = e.HitDamage(state.HeroStatuses);
                if (banner <= 0) { total += hit * Math.Max(1, e.SeenIntent.Hits); continue; }
                for (var h = Math.Max(1, e.SeenIntent.Hits); h > 0; h--) if (banner > 0) banner -= hit; else total += hit;
            }
            return total;
        }

        private uint Ready(CardDefinition card, int? target = null) => state.ReadyMask(card, Domain(target));

        private Big ReadyDamage(CardDefinition card) => CardTotals.Damage(card, Ready(card));

        /// <summary>_bonuses: what the hand adds to a card's printed damage / block (0 when it has none).</summary>
        private (Big dmg, Big blk) Bonuses(CardDefinition card)
        {
            var mask = Ready(card);
            var (dmg, blk) = state.CardBonuses(card);
            return (CardTotals.Damage(card, mask) > 0 ? dmg : 0, CardTotals.Block(card, mask) > 0 ? blk : 0);
        }

        private CardShow HandShow(CardDefinition card, int? target = null)
        {
            var (dmg, blk) = Bonuses(card);
            return new CardShow { Unaffordable = !Affordable(card) || !Unplayable(card) && state.PlayBlock(card) != "", BonusDamage = dmg, BonusBlock = blk, Ready = Ready(card, target), Cost = state.CardCost(card), Blood = state.BloodCost(card) > 0 };
        }

        private bool ElementsRelevant()
        {
            bool Any(IEnumerable<CardDefinition> pile) { foreach (var c in pile) { var b = Info(c).Badges; if (b != null && b.Length > 0) return true; } return false; }
            if (Any(state.Hand) || Any(state.DrawPile) || Any(state.DiscardPile) || Any(state.InPlay) || Any(state.ExhaustPile)) return true;
            for (var i = 0; i < EnemyCount; i++) if (ElementPreview.Held(E(i)).HasValue) return true;
            return false;
        }

        private Sprite? Portrait(string key)
        {
            if (portraits.TryGetValue(key, out var hit)) return hit;
            Sprite? image = null;
            if (key == CombatLog.Hero) { if (hasHeroSprites) image = heroSheets.Frame("idle", 0f, 96, out _); }
            else
            {
                var sheet = Art.SheetForEnemy(key);
                if (sheet != null) image = sheet.Portrait();
            }
            portraits[key] = image;
            return image;
        }
    }
}
