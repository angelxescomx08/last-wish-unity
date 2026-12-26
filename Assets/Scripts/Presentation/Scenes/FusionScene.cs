using System;
using System.Collections.Generic;
using System.Linq;
using LastWish.Domain;

namespace LastWish.Presentation
{
    /// <summary>
    /// La Alquimista's room (RoomKind.Fusion, one per floor of the menu run), in the language of El Brujo's room: the dungeon
    /// behind a pink focus, a title band, La Alquimista herself by her alembic (animated, code-drawn: Tools/VfxLab/alchemist.html)
    /// with her speech bubble and what this floor still allows, and an iron panel with two tabs: your deck ("Cartas") and your
    /// relics ("Reliquias"). You pick two of one tab; a panel shows "A + B → result" with what changes and the price; confirming
    /// makes her lift her flask, the two things fly together and the result bursts into view. Rules and prices are the
    /// domain's (<see cref="RunState.FuseCards"/>, <see cref="RunState.FuseRelics"/>, <see cref="CardFusion"/>): one card fusion
    /// and one relic fusion per floor unless the Piedra Filosofal, fused things only again with the Uróboros.
    /// </summary>
    public sealed class FusionScene : Scene
    {
        public enum Phase { Browse, Confirm, Fusing }
        public enum Tab { Cards, Relics }

        // ------------------------------------------------------------------ layout
        public static readonly IRect Counter = new IRect(24, 16, 236, 36), Info = new IRect(20, 132, 268, 178);
        public static readonly IRect DeckPanel = new IRect(312, 100, 952, 552), Viewport = new IRect(336, 172, 888, 468), Track = new IRect(1238, 172, 10, 468);
        public static readonly IRect TabCards = new IRect(336, 114, 176, 36), TabRelics = new IRect(522, 114, 196, 36), ExitButton = new IRect(1102, 664, 150, 36), HelpButton = new IRect(20, 318, 268, 36);
        public static readonly IRect ConfirmPanel = new IRect(356, 112, 864, 532);
        public const int TileW = 148, TileH = 236, Columns = 6, RelicW = 290, RelicH = 112, RelicColumns = 3, RelicGapX = 9, RelicGapY = 8;
        public const int NpcX = 140, NpcGround = 642, BubbleMaxW = 210, PropX = 246;
        public const float FlyT = 0.5f, HoldT = 1.2f, ResultScale = 1.15f;

        private static readonly Rgba Ink = Colors.Ink, Cream = Colors.Cream, Dim = new Rgba(186, 176, 170), Pink = new Rgba(255, 150, 206),
            PinkDeep = new Rgba(200, 64, 138), Short = new Rgba(255, 140, 118), Gilt = new Rgba(255, 214, 120);
        private static readonly Rgba[] Sparks = { Rgba.White, new Rgba(255, 224, 240), new Rgba(255, 138, 196), new Rgba(200, 64, 138) };
        /// <summary>The light the two things give off while the fusion gathers (brightest first).</summary>
        private static readonly Rgba[] Siphon = { new Rgba(255, 224, 240), new Rgba(255, 138, 196), new Rgba(200, 64, 138), new Rgba(110, 30, 80) };

        // ------------------------------------------------------------------ state
        private readonly RunState run;
        private readonly IBackdrop backdrop;
        private readonly NpcSheet sheet;
        private readonly AlchemistSpeech speech;
        private readonly AlchemistPose pose;
        private readonly BurstParticles fx = new BurstParticles(500, 61), vapour = new BurstParticles(80, 67);
        private Phase phase = Phase.Browse;
        private Tab tab;
        private int? first, second, hovered, glowIndex, shakeTile;
        private bool exitHovered, helpHovered, confirmHovered, cancelHovered, mouseDown, shakeConfirm, impacted;
        private (float x, float y) mouse = (-1, -1);
        private float scroll, scrollShown, time, feedbackTime, showT, glowT, bubbleTimer, confirmT, shakeT, siphonTimer;
        private int? dragOffset;
        private string feedbackText = ""; private Rgba feedbackColor = Pink;
        private int purchases;
        private CardDefinition cardA, cardB, cardResult;
        private RelicSlot slotA, slotB, slotResult;
        public bool Cleared { get; set; }
        /// <summary>"¿Cómo funciona?": the page of the guide about fusions.</summary>
        public bool HelpAsked { get; set; }

        public FusionScene(GameContext game, RunState run) : base(game)
        {
            this.run = run;
            backdrop = Backdrops.ForRoom(Art, run, 47);
            sheet = AlchemistSheet.Load(Art);
            var seed = (int)(run.Seed % 100003) * 41 + run.Floor * 13 + (run.CurrentRoomId ?? "").Length;
            speech = new AlchemistSpeech(seed); pose = new AlchemistPose(seed + 1);
            tab = CardsPossible || !RelicsPossible ? Tab.Cards : Tab.Relics;
            speech.Say(CardsPossible || RelicsPossible ? AlchemistCue.Enter : AlchemistCue.AllDone);
        }

        public override RectF? PauseButtonRect => null;
        public override bool HasOverlay => phase != Phase.Browse;
        public Phase Current => phase;
        public Tab CurrentTab => tab;
        public int? First => first;
        public AlchemistSpeech Speech => speech;
        public NpcSheet Npc => sheet;
        public AlchemistPose Pose => pose;
        public bool Busy => phase == Phase.Fusing;
        public CardDefinition FusedCard => cardResult;
        public RelicSlot FusedRelic => slotResult;

        private bool CardsPossible => run.CardFusionOpen && run.Deck.Count(run.CanFuseCard) >= 2;
        private bool RelicsPossible => run.RelicFusionOpen && run.RelicSlots.Count(run.CanFuseRelic) >= 2;
        private bool Open => tab == Tab.Cards ? run.CardFusionOpen : run.RelicFusionOpen;
        private int Count => tab == Tab.Cards ? run.Deck.Count : run.RelicSlots.Count;
        private bool Pickable(int i) => tab == Tab.Cards ? run.CanFuseCard(run.Deck[i]) : run.CanFuseRelic(run.RelicSlots[i]);
        private string NameOf(int i) => tab == Tab.Cards ? run.Deck[i].Name : run.RelicSlots[i].Name;

        // ------------------------------------------------------------------ geometry
        private int Rows => tab == Tab.Cards ? (Count + Columns - 1) / Columns : (Count + RelicColumns - 1) / RelicColumns;
        private int RowH => tab == Tab.Cards ? TileH : RelicH + RelicGapY;
        public float MaxScroll => Math.Max(0, Rows * RowH - Viewport.H);
        public RectF TileRect(int i)
        {
            var dy = -(float)Math.Round(scrollShown);
            return tab == Tab.Cards
                ? new RectF(Viewport.X + i % Columns * TileW, Viewport.Y + i / Columns * TileH + dy, TileW, TileH)
                : new RectF(Viewport.X + i % RelicColumns * (RelicW + RelicGapX), Viewport.Y + i / RelicColumns * (RelicH + RelicGapY) + dy, RelicW, RelicH);
        }
        public RectF CardRect(int i) { var t = TileRect(i); return new RectF(t.X + (TileW - CardWidget.CardW) / 2, t.Y + 4, CardWidget.CardW, CardWidget.CardH); }
        /// <summary>What a click or the mouse hits in tile <paramref name="i"/>.</summary>
        public RectF HitRect(int i) => tab == Tab.Cards ? CardRect(i) : TileRect(i);
        public static RectF ConfirmButton => new RectF(ConfirmPanel.CenterX - 272, ConfirmPanel.Bottom - 84, 340, 44);
        public static RectF CancelButton => new RectF(ConfirmPanel.CenterX + 92, ConfirmPanel.Bottom - 84, 180, 44);
        public static (float x, float y) ACenter => (ConfirmPanel.CenterX - 300, ConfirmPanel.Y + 202);
        public static (float x, float y) BCenter => (ConfirmPanel.CenterX - 104, ConfirmPanel.Y + 202);
        public static (float x, float y) ResultCenter => (ConfirmPanel.CenterX + 226, ConfirmPanel.Y + 202);
        public RectF NpcRect => sheet.Rect(NpcX, NpcGround);
        private bool Visible(int i) { var r = TileRect(i); return r.Bottom > Viewport.Y && r.Y < Viewport.Bottom; }

        // ------------------------------------------------------------------ prices and texts (tests check that they fit)
        public Big Price => !first.HasValue || !second.HasValue ? 0
            : tab == Tab.Cards ? run.CardFusionPrice(first.Value, second.Value, purchases) : run.RelicFusionPrice(first.Value, second.Value, purchases);
        public string Block => !first.HasValue || !second.HasValue ? ""
            : tab == Tab.Cards ? run.CardFusionBlock(first.Value, second.Value, purchases) : run.RelicFusionBlock(first.Value, second.Value, purchases);

        /// <summary>The lines under the three items of the confirmation panel: what the result is and does.</summary>
        public List<(string text, Rgba color)> Notes()
        {
            var notes = new List<(string, Rgba)>();
            if (tab == Tab.Cards)
            {
                var r = phase == Phase.Fusing ? cardResult : Preview();
                if (r == null) return notes;
                var one = phase == Phase.Fusing ? cardA : run.Deck[first.Value]; var two = phase == Phase.Fusing ? cardB : run.Deck[second.Value]; var apart = one.Cost + two.Cost;
                notes.Add(("Hace lo de las dos y cuesta " + r.Cost + " de maná" + (apart > r.Cost ? ", como la más cara. Por separado costarían " + apart + "." : "."), Cream));
                foreach (var sum in Sums(one, two, r)) notes.Add((sum, Dim));
                if (r.TurnPart != null) notes.Add(("Poder: sus ataques y habilidades actúan sobre un enemigo al azar al jugarla y al empezar cada turno.", Pink));
                var size = run.Deck.Count + (phase == Phase.Fusing ? 1 : 0);
                notes.Add((KindName(r.Kind) + " · " + RunContent.RarityLabel(r.Rarity) + (r.Chroma != ChromaKind.None ? " · " + ChromaFx.Style(r.Chroma).Name : "") + " · Estas dos salen de tu mazo: pasa de " + size + " a " + (size - 1) + " cartas.", Dim));
            }
            else
            {
                var a = phase == Phase.Fusing ? slotA : run.RelicSlots[first.Value]; var b = phase == Phase.Fusing ? slotB : run.RelicSlots[second.Value];
                var to = RunState.FusedRelicChroma(a, b);
                notes.Add(("Las dos suben a " + (to == ChromaKind.Diamond ? "Diamante ×3" : "Dorada ×2") + " y cuentan como una sola reliquia.", Cream));
                var gains = a.Parts.Concat(b.Parts).Select(p => p.Definition.Name + ": " + (phase == Phase.Fusing ? "hecho" : RunState.RelicFusionGain(p, to))).ToList();
                notes.Add((string.Join(" · ", gains), Pink));
            }
            return notes;
        }

        /// <summary>Two attacks of 14 and 12 make one of 18, not of 26: her Ataque (and her Destreza) is added once to each card.</summary>
        private IEnumerable<string> Sums(CardDefinition a, CardDefinition b, CardDefinition made)
        {
            if (made.TurnPart != null) yield break; var bonus = CardBonus.ForRun(run).For(made);
            string Line(string what, Big x, Big y, Big extra, string from) => what + " " + Numbers.FormatInt(x + y + extra) + " = " + Numbers.FormatInt(x) + " + " + Numbers.FormatInt(y) + " de las cartas + " + Numbers.FormatInt(extra) + " de tu " + from + ", que se suma una sola vez.";
            Big da = CardTotals.Damage(a, 0), db = CardTotals.Damage(b, 0), ba = CardTotals.Block(a, 0), bb = CardTotals.Block(b, 0);
            if (da > 0 && db > 0 && bonus.BonusDamage > 0 && CardTotals.Damage(made, 0) == da + db) yield return Line("Daño", da, db, bonus.BonusDamage, "Ataque");
            if (ba > 0 && bb > 0 && bonus.BonusBlock > 0 && CardTotals.Block(made, 0) == ba + bb) yield return Line("Escudo", ba, bb, bonus.BonusBlock, "Destreza");
        }

        private static string KindName(CardKind kind) => kind == CardKind.Attack ? "Ataque" : kind == CardKind.Power ? "Poder" : "Habilidad";

        /// <summary>The card the two picked cards would make.</summary>
        public CardDefinition Preview() => tab == Tab.Cards && first.HasValue && second.HasValue ? run.PreviewCardFusion(first.Value, second.Value) : null;

        public (string label, int size, int width) PriceLine(Big price, float room)
        {
            string Num(Big n) => Numbers.FormatGold(n);
            foreach (var (label, size) in new[] { (Num(price) + " oro", 20), (Num(price), 20), (Num(price) + " oro", 16), (Num(price), 16) })
            {
                var w = 32 + PixelUi.InkTextWidth(Art, label, size);
                if (w <= room) return (label, size, w);
            }
            var cut = TextFit.Fit(Fonts.Get(16), Num(price), (int)room - 34);
            return (cut, 16, 32 + PixelUi.InkTextWidth(Art, cut, 16));
        }

        public SpeechBubble.View Bubble(string text)
        {
            var r = NpcRect;
            return SpeechBubble.Layout(Fonts.Get(13), text, BubbleMaxW, sheet.ToScreen(r, sheet.Mouth), r.Y + sheet.Top * sheet.Scale, 16, DeckPanel.X - 14);
        }

        // ------------------------------------------------------------------ actions
        public void SwitchTab(Tab to)
        {
            if (phase != Phase.Browse || tab == to) return;
            tab = to; first = second = null; hovered = null; scroll = scrollShown = 0; Sound.PlayNav();
        }

        public void Pick(int index)
        {
            if (phase != Phase.Browse || index < 0 || index >= Count) return;
            if (!Open) { speech.Say(AlchemistCue.Limit); ShowFeedback(tab == Tab.Cards ? "Ya fusionaste dos cartas en este piso" : "Ya fusionaste dos reliquias en este piso", true); Shake(index); return; }
            if (!Pickable(index)) { speech.Say(AlchemistCue.HoverFused, NameOf(index)); ShowFeedback(NameOf(index) + " ya está fusionada: necesitas el Uróboros", true); Shake(index); return; }
            if (first == index) { first = null; Sound.PlayCancel(); return; }
            if (!first.HasValue) { first = index; speech.Say(AlchemistCue.Pick, NameOf(index)); Sound.PlayConfirm(); return; }
            second = index; phase = Phase.Confirm; confirmT = 0; hovered = null; impacted = false;
            speech.Say(AlchemistCue.Select); Sound.PlayConfirm();
        }

        public bool Confirm()
        {
            if (phase != Phase.Confirm || !first.HasValue || !second.HasValue) return false;
            int a = first.Value, b = second.Value; var price = Price; var block = Block;
            if (block != "")
            {
                if (run.Gold < price) { speech.Say(AlchemistCue.Poor, NameOf(a), price - run.Gold); ShowFeedback("Te faltan " + (price - run.Gold) + " de oro", true); }
                else { speech.Say(AlchemistCue.Limit); ShowFeedback(block, true); }
                shakeConfirm = true; shakeT = 0.35f; Sound.PlayError();
                return false;
            }
            if (tab == Tab.Cards)
            {
                cardA = run.Deck[a]; cardB = run.Deck[b];
                cardResult = run.FuseCards(a, b, purchases);
                if (cardResult == null) { Sound.PlayError(); return false; }
                glowIndex = run.Deck.IndexOf(cardResult);
            }
            else
            {
                slotA = run.RelicSlots[a]; slotB = run.RelicSlots[b];
                slotResult = run.FuseRelics(a, b, purchases);
                if (slotResult == null) { Sound.PlayError(); return false; }
                glowIndex = run.RelicSlots.ToList().IndexOf(slotResult);
            }
            purchases++;
            phase = Phase.Fusing; showT = 0; impacted = false;
            speech.Say(AlchemistCue.Fuse);
            Sound.PlayPurchase();
            var btn = ConfirmButton;
            fx.Burst(btn.X + 40, btn.CenterY, 18, new[] { Rgba.White, Gilt, new Rgba(230, 150, 30) }, (80f, 240f), ((float)Math.PI * 1.1f, (float)Math.PI * 1.9f), (0.35f, 0.7f), (2f, 3.5f), ParticleStyle.Square, 2.4f, 380f);
            return true;
        }

        public void Cancel()
        {
            if (phase != Phase.Confirm) return;
            phase = Phase.Browse; first = second = null; Sound.PlayCancel();
            speech.Say(AlchemistCue.Cancel);
        }

        /// <summary>Seconds into the show when the flask bursts (the cast's release frame) and when the two things meet.</summary>
        public float ReleaseAt => sheet.Valid && sheet.Events.TryGetValue("cast", out var e) ? sheet.TimeOf("cast", e.frame) : 0.6f;
        public float ImpactAt => ReleaseAt + FlyT;

        private void Finish()
        {
            phase = Phase.Browse; first = second = null; glowT = 1.6f; impacted = false;
            ShowFeedback(tab == Tab.Cards ? (cardResult?.Name ?? "") : (slotResult?.Name ?? ""));
            if (!CardsPossible && !RelicsPossible) speech.Say(AlchemistCue.AllDone);
        }

        private void Shake(int index) { shakeTile = index; shakeT = 0.35f; Sound.PlayError(); }
        private void ShowFeedback(string text, bool error = false) { feedbackText = text; feedbackTime = 2.2f; feedbackColor = error ? Short : Pink; }
        private void ScrollTo(float value) => scroll = Math.Max(0, Math.Min(MaxScroll, value));

        // ------------------------------------------------------------------ input
        public override void HandleEvent(in InputEvent e)
        {
            if (Cleared) return;
            if (e.Type == EventType.MouseMove) { mouse = e.Pos; UpdateHover(); if (dragOffset.HasValue) DragThumb(e.Y); }
            if (e.Type == EventType.MouseUp && e.Button == 1) { mouseDown = false; dragOffset = null; }
            switch (phase)
            {
                case Phase.Fusing:
                    if (impacted && (e.IsLeftDown || e.Type == EventType.KeyDown && (e.IsConfirmKey || e.Key == Key.Escape))) { showT = Math.Max(showT, ImpactAt + HoldT); Finish(); }
                    return;
                case Phase.Confirm:
                    if (e.Type == EventType.KeyDown) { if (e.Key == Key.Escape) Cancel(); else if (e.IsConfirmKey) Confirm(); }
                    else if (e.IsLeftDown)
                    {
                        mouseDown = true;
                        if (ConfirmButton.Contains(e.X, e.Y)) Confirm();
                        else if (CancelButton.Contains(e.X, e.Y) || !((RectF)ConfirmPanel).Contains(e.X, e.Y) && e.X >= DeckPanel.X - 12) Cancel();
                    }
                    return;
            }
            switch (e.Type)
            {
                case EventType.KeyDown:
                    switch (e.Key)
                    {
                        case Key.D1: SwitchTab(Tab.Cards); break;
                        case Key.D2: SwitchTab(Tab.Relics); break;
                        case Key.Tab: SwitchTab(tab == Tab.Cards ? Tab.Relics : Tab.Cards); break;
                        case Key.Escape: if (first.HasValue) { first = null; Sound.PlayCancel(); } break;
                        case Key.Home: ScrollTo(0); break;
                        case Key.End: ScrollTo(MaxScroll); break;
                        case Key.Up: ScrollTo(scroll - 60); break;
                        case Key.Down: ScrollTo(scroll + 60); break;
                        case Key.PageUp: ScrollTo(scroll - Viewport.H); break;
                        case Key.PageDown: ScrollTo(scroll + Viewport.H); break;
                    }
                    break;
                case EventType.Wheel: ScrollTo(scroll - e.Travel(60)); break;
                case EventType.MouseDown:
                    if (e.Button == 4 || e.Button == 5) { ScrollTo(scroll + (e.Button == 4 ? -60 : 60)); break; }
                    if (e.Button != 1) break;
                    mouseDown = true;
                    if (TabCards.Contains(e.X, e.Y)) { SwitchTab(Tab.Cards); break; }
                    if (TabRelics.Contains(e.X, e.Y)) { SwitchTab(Tab.Relics); break; }
                    if (HelpButton.Contains(e.X, e.Y)) { HelpAsked = true; break; }
                    if (ExitButton.Contains(e.X, e.Y)) { Cleared = true; Sound.PlayCancel(); break; }
                    if (MaxScroll > 0 && Track.Inflate(8, 0).Contains(e.X, e.Y))
                    {
                        var thumb = Thumb;
                        if (thumb.Inflate(8, 0).Contains(e.X, e.Y)) dragOffset = (int)(e.Y - thumb.Y);
                        else ScrollTo(scroll + (e.Y < thumb.Y ? -1 : 1) * Viewport.H);
                        break;
                    }
                    if (((RectF)Viewport).Contains(e.X, e.Y))
                        for (var i = 0; i < Count; i++)
                            if (Visible(i) && HitRect(i).Contains(e.X, e.Y)) { Pick(i); break; }
                    break;
            }
        }

        private RectF Thumb
        {
            get
            {
                var content = Math.Max(1, Rows * RowH);
                var h = Math.Min(Track.H, Math.Max(36, Track.H * Viewport.H / (float)content));
                var travel = Track.H - h;
                return new RectF(Track.X, Track.Y + (float)Math.Round(travel * scrollShown / Math.Max(1, MaxScroll)), Track.W, h);
            }
        }

        private void DragThumb(float y)
        {
            var travel = Track.H - Thumb.H;
            ScrollTo((y - Track.Y - dragOffset.Value) * MaxScroll / Math.Max(1, travel));
            scrollShown = scroll;
        }

        private void UpdateHover()
        {
            var (x, y) = mouse;
            var wasExit = exitHovered; var wasHelp = helpHovered; var wasOk = confirmHovered; var wasNo = cancelHovered; var previous = hovered;
            exitHovered = phase == Phase.Browse && ExitButton.Contains(x, y); helpHovered = phase == Phase.Browse && HelpButton.Contains(x, y);
            confirmHovered = phase == Phase.Confirm && ConfirmButton.Contains(x, y);
            cancelHovered = phase == Phase.Confirm && CancelButton.Contains(x, y);
            hovered = null;
            if (phase == Phase.Browse && ((RectF)Viewport).Contains(x, y))
                for (var i = 0; i < Count; i++)
                    if (Visible(i) && HitRect(i).Contains(x, y)) { hovered = i; break; }
            if (hovered.HasValue && hovered != previous || exitHovered && !wasExit || helpHovered && !wasHelp || confirmHovered && !wasOk || cancelHovered && !wasNo) Sound.PlayNav();
            if (hovered.HasValue && hovered != previous) Comment(hovered.Value);
        }

        /// <summary>La Alquimista may say something about what is under the mouse.</summary>
        private void Comment(int i)
        {
            var key = (tab == Tab.Cards ? "card" : "relic") + i;
            if (!Pickable(i)) { speech.Hover(key, AlchemistCue.HoverFused, NameOf(i)); return; }
            if (first.HasValue && first != i)
            {
                var price = tab == Tab.Cards ? run.CardFusionPrice(first.Value, i, purchases) : run.RelicFusionPrice(first.Value, i, purchases);
                if (run.Gold < price) { speech.Hover(key, AlchemistCue.HoverPoor, NameOf(i), price - run.Gold); return; }
            }
            speech.Hover(key, tab == Tab.Cards ? AlchemistCue.HoverCard : AlchemistCue.HoverRelic, NameOf(i));
        }

        // ------------------------------------------------------------------ simulation
        public override void Closed() => Backdrops.Close(backdrop);
        public override void Update(float dt)
        {
            dt = Math.Min(0.1f, Math.Max(0f, dt));
            time += dt; feedbackTime = Math.Max(0, feedbackTime - dt); glowT = Math.Max(0, glowT - dt); confirmT += dt;
            if (shakeT > 0 && (shakeT -= dt) <= 0) { shakeTile = null; shakeConfirm = false; }
            scrollShown += (scroll - scrollShown) * Math.Min(1f, dt * 14f);
            if (Math.Abs(scroll - scrollShown) < 0.5f) scrollShown = scroll;
            backdrop.Update(dt);
            speech.Update(dt);
            pose.Update(dt, speech, sheet);
            if (phase == Phase.Fusing)
            {
                var was = showT; showT += dt;
                // anticipation: both things give off pink light while she lifts the flask
                if (showT < ReleaseAt && (siphonTimer -= dt) <= 0)
                {
                    siphonTimer = 0.035f;
                    var charge = MathX.Clamp01(showT / Math.Max(0.01f, ReleaseAt));
                    var (w, h) = tab == Tab.Cards ? CardWidget.CardSize(1f) : (170, 200);
                    foreach (var (x, y) in new[] { ACenter, BCenter })
                        fx.Emit(x + fx.Random.UniformF(-w / 2f + 8, w / 2f - 8), y + fx.Random.UniformF(-h / 2f + 10, h / 2f - 10),
                            fx.Random.UniformF(10, 50) * (0.5f + charge), -fx.Random.UniformF(30, 80), fx.Random.UniformF(0.4f, 0.75f), Siphon, fx.Random.UniformF(2f, 3f), ParticleStyle.Square, 0.8f);
                }
                if (was < ReleaseAt && showT >= ReleaseAt)
                {
                    var (fx0, fy0) = FlaskScreen(true);
                    fx.Burst(fx0, fy0, 22, Sparks, (60f, 220f), null, (0.3f, 0.7f), (1.5f, 3f), ParticleStyle.Spark, 3f);
                    Sound.PlayFusionSwirl();
                }
                if (showT >= ReleaseAt && showT < ImpactAt)
                {
                    var u = (showT - ReleaseAt) / FlyT; var e = u * u;
                    foreach (var (x, y) in new[] { PathOf(true, e), PathOf(false, e) })
                    {
                        fx.Burst(x, y, 3, Sparks, (10f, 60f), null, (0.2f, 0.45f), (1.5f, 2.5f), ParticleStyle.Glow, 2f);
                        fx.Burst(x, y, 1, Sparks, (30f, 90f), null, (0.25f, 0.5f), (2f, 3f), ParticleStyle.Square, 1.5f, 120f);
                    }
                }
                if (!impacted && showT >= ImpactAt)
                {
                    impacted = true; Sound.PlayFusion();
                    var (nx, ny) = ResultCenter;
                    fx.Burst(nx, ny, 52, Sparks, (120f, 420f), null, (0.4f, 0.9f), (2f, 4f), ParticleStyle.Spark, 2.6f);
                    fx.Burst(nx, ny, 22, new[] { Rgba.White, new Rgba(143, 241, 255), new Rgba(199, 155, 255) }, (40f, 160f), null, (0.5f, 1.0f), (2f, 3f), ParticleStyle.Square, 1.8f, 160f);
                    fx.Burst(nx, ny, 6, Sparks, (10f, 50f), null, (0.35f, 0.6f), (24f, 40f), ParticleStyle.Glow, 2.5f);
                }
                if (showT >= ImpactAt + HoldT) Finish();
            }
            // the alembic bubbles
            if ((bubbleTimer -= dt) <= 0)
            {
                bubbleTimer = vapour.Random.UniformF(0.2f, 0.45f);
                var pot = AlchemistAlembic.Sprite(Art); var left = PropX - pot.W; var top = NpcGround - pot.H * 2;
                var (mx, my) = AlchemistAlembic.Mouth;
                vapour.Emit(left + mx * 2 + vapour.Random.UniformF(-3, 3), top + my * 2 - 10, vapour.Random.UniformF(-5, 5), vapour.Random.UniformF(-34, -18), vapour.Random.UniformF(0.5f, 0.9f), new[] { new Rgba(255, 224, 240), new Rgba(255, 138, 196), new Rgba(200, 64, 138) }, 3f, ParticleStyle.Square, 0.5f);
            }
            vapour.Update(dt);
            fx.Update(dt);
        }

        /// <summary>Where the first or the second thing is <paramref name="u"/> of the way to the result: the first arcs over
        /// the top, the second dips under, so they swirl into each other.</summary>
        private static (float x, float y) PathOf(bool first, float u)
        {
            var from = first ? ACenter : BCenter; var to = ResultCenter;
            var bend = first ? ((from.x + to.x) / 2, from.y - 170) : ((from.x + to.x) / 2 + 30, from.y + 110);
            return ForgeFx.Curve(from, bend, to, u);
        }

        /// <summary>The flask on screen (at the cast's release when <paramref name="cast"/>).</summary>
        private (float x, float y) FlaskScreen(bool cast)
        {
            var p = cast && sheet.Events.TryGetValue("cast", out var e) ? e.point : sheet.Anchor("flask", (60f, 69f));
            return sheet.ToScreen(NpcRect, p);
        }

        // ------------------------------------------------------------------ drawing
        public override void Draw(Canvas canvas)
        {
            backdrop.Draw(canvas);
            canvas.Fill(new RectF(0, 0, Canvas.Width, Canvas.Height), new Rgba(10, 4, 10, 130));
            canvas.BlitRect(Vignette(), new RectF(0, 0, Canvas.Width, Canvas.Height), Rgba.White);
            DrawBand(canvas);
            DrawCounter(canvas);
            DrawInfo(canvas);
            DrawPanel(canvas);
            DrawAlembic(canvas);
            DrawNpc(canvas);
            vapour.Draw(canvas, Art);
            DrawBottom(canvas);
            if (phase != Phase.Browse) DrawConfirm(canvas);
            if (speech.Visible) SpeechBubble.Draw(canvas, Fonts.Get(13), Bubble(speech.Text), speech.Shown, speech.Age, speech.Alpha);
            fx.Draw(canvas, Art);
            if (phase == Phase.Browse && hovered.HasValue && !dragOffset.HasValue && hovered.Value < Count)
                Tooltip.Draw(canvas, Game, TooltipOf(hovered.Value), mouse, HitRect(hovered.Value));
        }

        private TooltipContent TooltipOf(int i)
        {
            if (tab == Tab.Relics) return Tooltip.Relic(Game, run.RelicSlots[i]);
            var card = run.Deck[i]; var s = CardBonus.ForRun(run).For(card);
            return Tooltip.Card(Game, card, s.BonusDamage, s.BonusBlock);
        }

        private Sprite Vignette() => new Sprite(Art.Procedural("alchemist_vignette", 160, 90, () =>
        {
            var px = new Rgba[160 * 90];
            for (var y = 0; y < 90; y++)
                for (var x = 0; x < 160; x++)
                {
                    var d = Math.Sqrt(Math.Pow((x - 80) / 96.0, 2) + Math.Pow((y - 50) / 62.0, 2));
                    px[y * 160 + x] = new Rgba(6, 2, 6, (int)(225 * Math.Pow(MathX.Clamp01((d - 0.5) / 0.6), 1.4)));
                }
            return px;
        }, smooth: true));

        private Sprite Band() => new Sprite(Art.Procedural("alchemist_band", 1, 96, () =>
        {
            var px = new Rgba[96];
            for (var y = 0; y < 96; y++) px[y] = new Rgba(8, 4, 8, (int)(220 * Math.Pow(1 - y / 96.0, 1.4)));
            return px;
        }));

        private void DrawBand(Canvas canvas)
        {
            canvas.BlitRect(Band(), new RectF(0, 0, Canvas.Width, 96), Rgba.White);
            Glows.Draw(canvas, Art, 640, 40, 150, new Rgba(70, 20, 50));
            PixelUi.InkText(canvas, Art, "La Alquimista", 30, Anchor.Center, 640, 38, Pink, true, true);
            PixelUi.Ribbon(canvas, Art, 640, 80, "Fusiona dos cartas o dos reliquias en una", 13);
        }

        /// <summary>Your deck and relics: an iron plate with the deck icon.</summary>
        private void DrawCounter(Canvas canvas)
        {
            var plate = (RectF)Counter;
            if (glowT > 0) { plate = plate.Move(0, glowT > 1.3f ? -2 : 0); PixelUi.Frame2(canvas, plate, Glows.Scaled(Pink, 0.5 + 0.5 * glowT / 1.6)); }
            PixelUi.Panel(canvas, Art, plate);
            var icon = Art.Icon("deck");
            if (icon.Valid) canvas.BlitRect(icon, new RectF(plate.X + 10, plate.CenterY - icon.H, icon.W * 2, icon.H * 2), Rgba.White);
            var r = PixelUi.InkText(canvas, Art, "Mazo " + run.Deck.Count, 13, Anchor.MidLeft, plate.X + 44, plate.CenterY - 1, Cream);
            PixelUi.InkText(canvas, Art, "· Reliquias " + run.RelicSlots.Count, 13, Anchor.MidLeft, r.Right + 8, plate.CenterY - 1, Dim);
        }

        /// <summary>What this floor still allows, under the title on the left.</summary>
        public List<(string label, string state, Rgba color)> InfoRows()
        {
            string State(bool open) => run.UnlimitedFusions ? "Sin límite" : open ? "1 fusión" : "Hecha";
            var rows = new List<(string, string, Rgba)>
            {
                ("Cartas", State(run.CardFusionOpen), run.CardFusionOpen ? Pink : Dim),
                ("Reliquias", State(run.RelicFusionOpen), run.RelicFusionOpen ? Pink : Dim),
                ("Refusionar", run.EternalFusions ? "Sí (Uróboros)" : "No", run.EternalFusions ? Pink : Dim),
            };
            return rows;
        }

        private void DrawInfo(Canvas canvas)
        {
            var box = (RectF)Info;
            PixelUi.Panel(canvas, Art, box);
            canvas.Fill(box.Inflate(-16, -16), new Rgba(16, 8, 14, 120));
            PixelUi.InkText(canvas, Art, "Este piso", 16, Anchor.Center, box.CenterX, box.Y + 26, Pink, false, true);
            DitherRule(canvas, box.X + 18, box.Y + 40, box.W - 36, new Rgba(120, 50, 90));
            var y = box.Y + 58;
            foreach (var (label, state, color) in InfoRows())
            {
                PixelUi.InkText(canvas, Art, label, 13, Anchor.MidLeft, box.X + 22, y, Cream);
                PixelUi.InkText(canvas, Art, state, 13, Anchor.MidRight, box.Right - 22, y, color);
                y += 24;
            }
            PixelUi.InkText(canvas, Art, "El precio sube con la rareza", 13, Anchor.Center, box.CenterX, box.Bottom - 26, Dim);
            PixelUi.Button(canvas, Art, HelpButton, "¿Cómo funciona?", "bronze", phase != Phase.Browse ? ButtonState.Off : helpHovered ? (mouseDown ? ButtonState.Press : ButtonState.Hover) : ButtonState.Idle, "conjunction", null, time, 0f, 15);
        }

        private void DrawPanel(Canvas canvas)
        {
            var panel = (RectF)DeckPanel;
            PixelUi.Panel(canvas, Art, panel);
            canvas.Fill(panel.Inflate(-16, -16), new Rgba(14, 8, 12, 150));
            foreach (var (rect, label, key, which) in new[] { (TabCards, "Cartas", "1", Tab.Cards), (TabRelics, "Reliquias", "2", Tab.Relics) })
            {
                var hot = phase == Phase.Browse && rect.Contains(mouse.x, mouse.y);
                var st = phase != Phase.Browse ? ButtonState.Off : hot ? (mouseDown ? ButtonState.Press : ButtonState.Hover) : ButtonState.Idle;
                PixelUi.Button(canvas, Art, rect, label, tab == which ? "gold" : "bronze", st, null, key, time, 0f, 15);
            }
            var hint = !Open ? (tab == Tab.Cards ? "Ya fusionaste dos cartas en este piso" : "Ya fusionaste dos reliquias en este piso")
                : Count < 2 ? (tab == Tab.Cards ? "Necesitas dos cartas" : "Necesitas dos reliquias")
                : first.HasValue ? "Elige con qué fusionar " + TextFit.Fit(Fonts.Get(13), NameOf(first.Value), 220)
                : tab == Tab.Cards ? "Elige dos cartas de tu mazo" : "Elige dos reliquias";
            PixelUi.InkText(canvas, Art, hint, 13, Anchor.MidLeft, TabRelics.Right + 18, TabRelics.CenterY - 1, Open ? Cream : Short);
            DitherRule(canvas, panel.X + 20, Viewport.Y - 10, panel.W - 40, new Rgba(120, 50, 90));
            canvas.PushClip(new RectF(Viewport.X - 8, Viewport.Y - 6, Viewport.W + 16, Viewport.H + 6));
            for (var i = 0; i < Count; i++) if (Visible(i)) { if (tab == Tab.Cards) DrawCardTile(canvas, i); else DrawRelicTile(canvas, i); }
            canvas.PopClip();
            if (Count == 0) PixelUi.InkText(canvas, Art, "No tienes reliquias", 16, Anchor.Center, Viewport.CenterX, Viewport.CenterY, Dim);
            if (MaxScroll > 0)
            {
                PixelUi.PixelBox(canvas, Track, new Rgba(12, 10, 12), Ink, new Rgba(28, 24, 28));
                Touchables.Grip(canvas, Thumb); var th = Thumb; var hot = dragOffset.HasValue || th.Inflate(8, 0).Contains(mouse.x, mouse.y);
                PixelUi.PixelBox(canvas, th, hot ? new Rgba(230, 140, 190) : new Rgba(170, 80, 130), Ink, hot ? new Rgba(255, 190, 225) : new Rgba(210, 110, 165));
            }
        }

        private float ShakeX(int i) => shakeTile == i ? (float)Math.Round(Math.Sin(shakeT * 60) * 3 * shakeT / 0.35f) * 2 : 0f;

        private void DrawCardTile(Canvas canvas, int i)
        {
            var card = run.Deck[i];
            var hot = hovered == i && phase == Phase.Browse; var ok = Open && Pickable(i); var picked = first == i;
            var c = CardRect(i).Move(ShakeX(i), hot || picked ? -4 : 0);
            if (glowIndex == i && glowT > 0) Glows.Draw(canvas, Art, c.CenterX, c.CenterY, 110, Glows.Scaled(new Rgba(140, 40, 100), glowT / 1.6));
            if (picked) { Glows.Draw(canvas, Art, c.CenterX, c.CenterY, 96, Glows.Scaled(new Rgba(120, 30, 80), 0.7 + 0.3 * Math.Sin(time * 4))); PixelUi.Frame2(canvas, c, Pink); }
            else if (hot) PixelUi.Frame2(canvas, c, ok ? new Rgba(255, 222, 180) : new Rgba(220, 150, 130));
            CardWidget.Draw(canvas, Game, card, c.X, c.Y, CardBonus.ForRun(run).For(card));
            if (!ok) canvas.Fill(c, new Rgba(0, 0, 0, 90));
            if (glowIndex == i && glowT > 0) Twinkles(canvas, c, glowT);
            var tagY = c.Bottom + 20;
            if (picked) Tag(canvas, c.CenterX, tagY, "Elegida", Pink);
            else if (card.IsFusion) Tag(canvas, c.CenterX, tagY, "Fusión ×" + card.Parts.Count, ok ? Pink : Dim);
        }

        private void DrawRelicTile(Canvas canvas, int i)
        {
            var slot = run.RelicSlots[i];
            var hot = hovered == i && phase == Phase.Browse; var ok = Open && Pickable(i); var picked = first == i;
            var r = TileRect(i).Move(ShakeX(i), hot || picked ? -2 : 0);
            var rc = CardWidget.RarityColor(slot.Rarity);
            if (picked) Glows.Draw(canvas, Art, r.CenterX, r.CenterY, 120, Glows.Scaled(new Rgba(120, 30, 80), 0.7 + 0.3 * Math.Sin(time * 4)));
            if (glowIndex == i && glowT > 0) Glows.Draw(canvas, Art, r.CenterX, r.CenterY, 130, Glows.Scaled(new Rgba(140, 40, 100), glowT / 1.6));
            PixelUi.PixelBox(canvas, r, new Rgba(20, 14, 24, 235), picked ? Pink : hot ? new Rgba(255, 222, 180) : Glows.Scaled(rc, 0.8), new Rgba(36, 26, 40, 235));
            var niche = new RectF(r.X + 8, r.Y + 8, 88, r.H - 16);
            PixelUi.PixelBox(canvas, niche, Glows.Scaled(rc, 0.18).WithAlpha(235), Glows.Scaled(rc, 0.6), Glows.Scaled(rc, 0.3).WithAlpha(235));
            DrawSlotIcons(canvas, slot, niche.CenterX, niche.CenterY, 56);
            var tx = niche.Right + 10; var tw = (int)(r.Right - 10 - tx);
            PixelUi.InkText(canvas, Art, TextFit.Fit(Fonts.Get(16), slot.Name, tw), 16, Anchor.TopLeft, tx, r.Y + 10, Cream);
            var tag = RunContent.RarityLabel(slot.Rarity) + (slot.Chroma != ChromaKind.None ? " · " + ChromaFx.Style(slot.Chroma).Name + " ×" + ((int)slot.Chroma + 1) : "") + (slot.Fused ? " · Fusión" : "");
            PixelUi.InkText(canvas, Art, TextFit.Fit(Fonts.Get(13), tag, tw), 13, Anchor.TopLeft, tx, r.Y + 32, slot.Fused ? Pink : Glows.Scaled(rc, 1.3));
            var text = string.Join(" ", slot.Parts.Select(p => p.Definition.Description));
            var lines = TextFit.WrapLimited(Fonts.Get(13), text, tw, 3);
            for (var k = 0; k < lines.Count; k++) Fonts.Get(13).Draw(canvas, lines[k], tx, r.Y + 52 + k * 17, Dim);
            if (slot.Chroma != ChromaKind.None) ChromaFx.DrawBox(canvas, Art, r, slot.Chroma, time, 6, false);
            if (!ok) canvas.Fill(r, new Rgba(0, 0, 0, 100));
        }

        /// <summary>A relic's icon, or the icons of fused relics fanned out over a pink seam.</summary>
        private void DrawSlotIcons(Canvas canvas, RelicSlot slot, float cx, float cy, int size)
        {
            var n = Math.Min(3, slot.Parts.Count);
            if (n == 1) { RelicViewer.DrawRelicIcon(canvas, Art, slot.Main.Definition.Name, size, cx, cy, 1f, slot.Main.Chroma); return; }
            var small = (int)(size * 0.72f);
            for (var k = 0; k < n; k++)
            {
                var ox = (k - (n - 1) / 2f) * small * 0.6f; var oy = (k % 2 == 0 ? -1 : 1) * small * 0.18f;
                RelicViewer.DrawRelicIcon(canvas, Art, slot.Parts[k].Definition.Name, small, cx + ox, cy + oy, 1f, slot.Parts[k].Chroma);
            }
            canvas.Fill(new RectF((float)Math.Floor(cx) - 1, cy - size / 2f, 2, size), Glows.Scaled(PinkDeep, 0.9).WithAlpha(150));
        }

        /// <summary>La Alquimista's alembic (code-drawn, <see cref="AlchemistAlembic"/>): its lamp flame, the brew's light.</summary>
        private void DrawAlembic(Canvas canvas)
        {
            var pot = AlchemistAlembic.Sprite(Art); var w = pot.W * 2; var h = pot.H * 2;
            var left = PropX - w / 2f; var top = NpcGround - h;
            var flick = 0.85f + 0.15f * (float)Math.Sin(time * 6.1) * (float)Math.Sin(time * 2.7 + 1);
            Glows.Draw(canvas, Art, left + 31, top + 38, 70, Glows.Scaled(new Rgba(90, 24, 60), flick));
            GroundShadow.Draw(canvas, Art, PropX, NpcGround, w * 0.9f, 2, 1f, new Rgba(52, 18, 40));
            canvas.BlitRect(pot, new RectF(left, top, w, h), Rgba.White);
            AlchemistAlembic.DrawFlame(canvas, left, top, time);
            Glows.Draw(canvas, Art, left + 31, top + 40, 26, Glows.Scaled(new Rgba(255, 120, 196), 0.4f * flick));
        }

        /// <summary>La Alquimista: pink floor light and a contact shadow, the sprite and its halo, the flask's glow.</summary>
        private void DrawNpc(Canvas canvas)
        {
            if (!sheet.Valid) return;
            var r = NpcRect; var flick = 0.85f + 0.15f * (float)Math.Sin(time * 7.7) * (float)Math.Sin(time * 3.3 + 2);
            var (fx0, fy0) = FlaskScreen(false);
            var burst = phase == Phase.Fusing && showT > ReleaseAt - 0.3f && showT < ImpactAt + 0.3f ? 1.8f : 1f;
            Glows.Draw(canvas, Art, fx0, fy0, 58 * burst, Glows.Scaled(new Rgba(90, 24, 60), flick * burst));
            GroundShadow.Draw(canvas, Art, r.X + sheet.Feet.x * sheet.Scale, NpcGround, sheet.Feet.w * sheet.Scale * 2.2f, sheet.Scale, 1f, new Rgba(70, 26, 54));
            sheet.Draw(canvas, pose.Anim, pose.Elapsed, r, flick);
            Glows.Draw(canvas, Art, fx0, fy0, 20, Glows.Scaled(new Rgba(255, 120, 196), 0.3f * flick));
        }

        private void DrawBottom(Canvas canvas)
        {
            var x = 22f; const float y = 684;
            if (Device.Touch) PixelUi.InkText(canvas, Art, "Toca una para ver los detalles; otra vez, para elegirla", 13, Anchor.MidLeft, x, y - 1, Dim);
            else foreach (var (key, label) in new[] { ("Clic", "elegir"), ("Rueda", "desplazar"), ("Tab", "cartas / reliquias") })
            {
                var k = PixelUi.Keycap(canvas, Art, x + PixelUi.KeycapWidth(Art, key) / 2f, y, key);
                var r = PixelUi.InkText(canvas, Art, label, 13, Anchor.MidLeft, k.Right + 6, y - 1, Dim);
                x = r.Right + 12;
            }
            if (feedbackTime > 0 && phase == Phase.Browse)
            {
                canvas.PushAlpha(Math.Min(1f, feedbackTime / 0.3f));
                var text = TextFit.Fit(Fonts.Get(16), feedbackText, 560);
                var w = PixelUi.InkTextWidth(Art, text, 16) + 48;
                var box = RectF.CenteredInt(760, 682, w, 40);
                PixelUi.Panel(canvas, Art, box);
                PixelUi.InkText(canvas, Art, text, 16, Anchor.Center, box.CenterX, box.CenterY - 1, feedbackColor);
                canvas.PopAlpha();
            }
            var st = phase != Phase.Browse ? ButtonState.Off : exitHovered ? (mouseDown ? ButtonState.Press : ButtonState.Hover) : ButtonState.Idle;
            if (exitHovered && phase == Phase.Browse) PixelUi.Frame2(canvas, ((RectF)ExitButton).Move(0, -1), new Rgba(220, 200, 160));
            PixelUi.Button(canvas, Art, ExitButton, "Salir", "bronze", st, null, null, time, 0f, 16);
        }

        private void DrawConfirm(Canvas canvas)
        {
            if (phase == Phase.Confirm && (!first.HasValue || !second.HasValue)) return;
            var appear = Math.Min(1f, confirmT / 0.14f);
            canvas.Fill(new RectF(DeckPanel.X - 12, 92, Canvas.Width - DeckPanel.X + 12, Canvas.Height - 92), new Rgba(6, 2, 6, (int)(180 * appear)));
            canvas.PushAlpha(appear);
            var panel = ((RectF)ConfirmPanel).Move(0, (float)Math.Round((1 - appear) * 4) * 2);
            var dy = panel.Y - ConfirmPanel.Y;
            // seconds since the two met (negative before): the panel jolts, the result pops, the light rings out
            var since = phase == Phase.Fusing && impacted ? showT - ImpactAt : -1f;
            var (jx, jy) = ForgeFx.Shake(since, 0.26f, 7f);   // the result jolts (moved, not transformed: card clips stay true)
            PixelUi.Panel(canvas, Art, panel);
            canvas.Fill(panel.Inflate(-16, -16), new Rgba(16, 8, 14, 200));
            if (since >= 0 && since < 0.12f) canvas.Fill(panel.Inflate(-16, -16), Glows.Scaled(new Rgba(34, 10, 26), 1 - since / 0.12f), Blend.Add);
            PixelUi.InkText(canvas, Art, tab == Tab.Cards ? "Fusionar dos cartas" : "Fusionar dos reliquias", 22, Anchor.Center, panel.CenterX, panel.Y + 34, Pink, true, true);
            var fusing = phase == Phase.Fusing;
            var fly = fusing ? MathX.Clamp01((showT - ReleaseAt) / FlyT) : 0f;
            var charge = fusing ? MathX.Clamp01(showT / Math.Max(0.01f, ReleaseAt)) : 0f;
            var gather = fusing ? MathX.Clamp01(showT / Math.Max(0.01f, ImpactAt)) : 0f;
            var (rx, ry) = ResultCenter; ry += dy;
            Tag(canvas, ACenter.x, ACenter.y + dy - 124, "Primera", Dim);
            Tag(canvas, BCenter.x, BCenter.y + dy - 124, "Segunda", Dim);
            if (impacted && since > 0.06f) PixelUi.Ribbon(canvas, Art, rx, ry - 138 - RibbonHop(since), "¡Fusionada!", 16);
            else Tag(canvas, rx, ry - 138, "Resultado", Pink);
            var pulse = 0.5 + 0.5 * Math.Sin(time * 2.4);
            Glows.Draw(canvas, Art, rx, ry, 150 + 60 * gather, Glows.Scaled(new Rgba(110, 30, 80), 0.6 + 0.25 * pulse + 0.6 * gather + (impacted ? 0.5 : 0)));
            var bonus = CardBonus.ForRun(run);
            // the two things: they lift and tremble while she lifts the flask, then spiral into the result, shrinking, turning
            // and leaving pink afterimages, and are gone just before they meet
            if (!fusing || fly < 1f)
            {
                var a = tab == Tab.Cards ? (object)(fusing ? cardA : run.Deck[first.Value]) : fusing ? slotA : run.RelicSlots[first.Value];
                var b = tab == Tab.Cards ? (object)(fusing ? cardB : run.Deck[second.Value]) : fusing ? slotB : run.RelicSlots[second.Value];
                if (fusing && fly <= 0f && charge > 0)
                {
                    var lift = (float)Math.Round(3 * MathX.EaseOutCubic(charge)) * 2;
                    float Tremble(float phase0) => charge > 0.45f ? (float)Math.Round(Math.Sin(showT * 75 + phase0) * (charge - 0.45f) * 3.6f) * 2 : 0f;
                    Glows.Draw(canvas, Art, ACenter.x, ACenter.y + dy, 110, Glows.Scaled(new Rgba(90, 24, 60), charge));
                    Glows.Draw(canvas, Art, BCenter.x, BCenter.y + dy, 110, Glows.Scaled(new Rgba(90, 24, 60), charge));
                    DrawThing(canvas, a, ACenter.x + Tremble(0f), ACenter.y + dy - lift, 1f, 0f, bonus);
                    DrawThing(canvas, b, BCenter.x + Tremble(2.1f), BCenter.y + dy - lift, 1f, 0f, bonus);
                    Links(canvas, dy, charge);
                }
                else if (fusing && fly > 0f)
                {
                    var vanish = 1 - MathX.Clamp01((fly - 0.8f) / 0.2f);
                    foreach (var firstOne in new[] { true, false })
                    {
                        var thing = firstOne ? a : b; var turn = firstOne ? 16f : -16f;
                        for (var j = 2; j >= 1; j--)
                        {
                            var uj = fly - 0.08f * j; if (uj < 0.05f) continue;
                            var (gx, gy) = PathOf(firstOne, uj * uj);
                            canvas.PushTint(new Rgba(255, 140, 210)); canvas.PushAlpha(0.32f / j * vanish);
                            DrawThing(canvas, thing, gx, gy + dy, 1 - 0.45f * uj * uj, turn * uj * uj, bonus);
                            canvas.PopAlpha(); canvas.PopTint();
                        }
                        var e = fly * fly; var (x, y) = PathOf(firstOne, e);
                        canvas.PushAlpha(vanish);
                        DrawThing(canvas, thing, x, y + dy, 1 - 0.45f * e, turn * e, bonus);
                        canvas.PopAlpha();
                    }
                }
                else
                {
                    DrawThing(canvas, a, ACenter.x, ACenter.y + dy, 1f, 0f, bonus);
                    DrawThing(canvas, b, BCenter.x, BCenter.y + dy, 1f, 0f, bonus);
                }
            }
            if (!fusing || fly <= 0f) Plus(canvas, (ACenter.x + BCenter.x) / 2, ACenter.y + dy - (fusing ? (float)Math.Round(3 * MathX.EaseOutCubic(charge)) * 2 : 0f));
            Arrow(canvas, (BCenter.x + rx) / 2 - 6, ry, impacted);
            // the result: veiled while it is being made (stars close in on it), then it pops on a spring when the two meet
            var hidden = fusing && !impacted;
            var pop = ForgeFx.Pop(since);
            RectF rr;
            if (tab == Tab.Cards)
            {
                var result = fusing ? cardResult : Preview();
                rr = result != null ? CardWidget.DrawAt(canvas, Game, result, rx + jx, ry + jy, bonus.For(result), ResultScale * pop)   // laid out at 1.0 like the hand: every line fits, only magnified
                    : RectF.CenteredInt(rx, ry, CardWidget.CardW, CardWidget.CardH);
            }
            else
            {
                var a = fusing ? slotA : run.RelicSlots[first.Value]; var b = fusing ? slotB : run.RelicSlots[second.Value];
                var to = RunState.FusedRelicChroma(a, b);
                float qx = rx + jx, qy = ry + jy;
                if (pop != 1f) canvas.PushRotateScale(qx, qy, 0f, pop);
                rr = RelicBox(canvas, fusing ? slotResult : new RelicSlot(a.Parts.Concat(b.Parts).ToList()), qx, qy, to, 1.12f);
                if (pop != 1f) { canvas.PopTransform(); rr = RectF.CenteredInt(qx, qy, (int)Math.Round(rr.W * pop), (int)Math.Round(rr.H * pop)); }
            }
            if (hidden)
            {
                canvas.Fill(rr, new Rgba(10, 4, 10, (int)(150 * (1 - 0.6f * gather))));
                ForgeFx.Gather(canvas, rx, ry, rr.W * 0.78f, rr.H * 0.62f, gather, time, 6, Pink);
            }
            if (impacted)
            {
                var k = MathX.Clamp01(1 - since / 0.25f);
                if (k > 0) canvas.Fill(rr, new Rgba((int)(170 * k), (int)(80 * k), (int)(130 * k)), Blend.Add);
                ForgeFx.Shine(canvas, rr, (since - 0.12f) / 0.5f, Pink, 22);
                ForgeFx.Ring(canvas, rx, ry, since, 0.55f, 40, 260, 44, Pink);
                ForgeFx.Ring(canvas, rx, ry, since - 0.08f, 0.5f, 24, 180, 28, new Rgba(199, 155, 255), 2);
                ForgeFx.StarBurst(canvas, rx, ry, since, 0.65f, 10, 210, Pink, 0.3f);
                ForgeFx.Motes(canvas, rr, since, 10, Pink, MathX.Clamp01(since / 0.2f) * MathX.Clamp01((HoldT - since) / 0.4f));
                Twinkles(canvas, rr, 1.6f);
            }
            // what the result is, and the price
            var ny = panel.Y + 352;
            foreach (var (text, color) in Notes())
            {
                foreach (var line in TextFit.WrapLimited(Fonts.Get(13), text, (int)panel.W - 80, 2))
                { PixelUi.InkText(canvas, Art, line, 13, Anchor.Center, panel.CenterX, ny, color); ny += 18; }
                ny += 4;
            }
            if (phase == Phase.Confirm)
            {
                var price = Price; var affordable = run.Gold >= price; var block = Block;
                var sx = shakeConfirm ? (float)Math.Round(Math.Sin(shakeT * 60) * 3 * shakeT / 0.35f) * 2 : 0f;
                var ok = ConfirmButton.Move(sx, dy);
                var okState = block != "" ? ButtonState.Off : confirmHovered ? (mouseDown ? ButtonState.Press : ButtonState.Hover) : ButtonState.Idle;
                if (confirmHovered && block == "") PixelUi.Frame2(canvas, ok.Move(0, -1), new Rgba(255, 222, 140));
                PixelUi.Button(canvas, Art, ok, "", "gold", okState, null, null, time);
                var fixedW = PixelUi.InkTextWidth(Art, "Fusionar", 20) + 14 + 10 + PixelUi.KeycapWidth(Art, "Enter");
                var (label, size, width) = PriceLine(price, ConfirmButton.W - 28 - fixedW);
                var sb = ok.Move(0, okState == ButtonState.Hover ? -1 : okState == ButtonState.Press ? 2 : 0);
                var lx = (float)Math.Floor(sb.CenterX - (fixedW + width) / 2f);
                var lr = PixelUi.InkText(canvas, Art, "Fusionar", 20, Anchor.MidLeft, lx, sb.CenterY - 1, okState == ButtonState.Off ? new Rgba(196, 190, 184) : Cream);
                var coin = Art.Icon("coin"); var px = lr.Right + 14;
                if (coin.Valid) { canvas.BlitRect(coin, new RectF(px, (float)Math.Floor(sb.CenterY - 1) - coin.H, coin.W * 2, coin.H * 2), okState == ButtonState.Off ? new Rgba(150, 150, 150) : Rgba.White); px += 32; }
                var pr = PixelUi.InkText(canvas, Art, label, size, Anchor.MidLeft, px, sb.CenterY - 1, affordable ? Cream : Short);
                PixelUi.Keycap(canvas, Art, pr.Right + 10 + PixelUi.KeycapWidth(Art, "Enter") / 2f, sb.CenterY - 1, "Enter");
                var no = CancelButton.Move(0, dy);
                var noState = cancelHovered ? (mouseDown ? ButtonState.Press : ButtonState.Hover) : ButtonState.Idle;
                PixelUi.Button(canvas, Art, no, "Cancelar", "bronze", noState, null, "Esc", time, 0f, 16);
                var note = block == "" ? "Tienes " + Numbers.FormatGold(run.Gold) + " de oro · no se puede deshacer"
                    : affordable ? block : "Te faltan " + (price - run.Gold) + " de oro";
                PixelUi.InkText(canvas, Art, TextFit.Fit(Fonts.Get(13), note, (int)panel.W - 60), 13, Anchor.Center, panel.CenterX, panel.Bottom - 22, block == "" ? Dim : Short);
            }
            else if (impacted) PixelUi.InkText(canvas, Art, Device.Say("Clic para continuar", "Toca para continuar"), 13, Anchor.Center, panel.CenterX, panel.Bottom - 22, Dim);
            canvas.PopAlpha();
        }

        /// <summary>One of the two things being fused (a card or a relic) centred at (x, y), scaled and turned.</summary>
        private void DrawThing(Canvas canvas, object thing, float x, float y, float scale, float degrees, CardBonus bonus)
        {
            if (thing is CardDefinition card) { CardWidget.DrawAt(canvas, Game, card, x, y, bonus.For(card), scale, degrees); return; }
            if (!(thing is RelicSlot slot)) return;
            var turned = scale != 1f || degrees != 0f;
            if (turned) canvas.PushRotateScale(x, y, (float)Math.Round(degrees), scale);
            RelicBox(canvas, slot, x, y, slot.Chroma);
            if (turned) canvas.PopTransform();
        }

        /// <summary>While the fusion gathers: pink motes run from both things to the result along the paths they will fly.</summary>
        private void Links(Canvas canvas, float dy, float charge)
        {
            for (var k = 0; k < 12; k++)
            {
                var u = (float)MathX.PyMod(time * 1.1 + k / 6.0, 1.0);
                var (x, y) = PathOf(k % 2 == 0, u);
                var light = (float)Math.Sin(Math.PI * u) * charge;
                if (light < 0.08f) continue;
                if (k % 4 == 0) ForgeFx.Star4(canvas, x, y + dy, 1, Pink, light);
                else canvas.Fill(new RectF((float)Math.Floor(x / 2) * 2, (float)Math.Floor((y + dy) / 2) * 2, 2, 2), Glows.Scaled(Pink, light), Blend.Add);
            }
        }

        /// <summary>The "¡Fusionada!" ribbon jumps once as it appears (2 px steps).</summary>
        private static float RibbonHop(float since) => since < 0.06f || since > 0.36f ? 0f : (float)Math.Round(Math.Sin(Math.PI * (since - 0.06f) / 0.3f) * 3) * 2;

        /// <summary>A relic (or fused relics) as a small card: niche with the icon(s), the name, the chroma.</summary>
        private RectF RelicBox(Canvas canvas, RelicSlot slot, float cx, float cy, ChromaKind chroma, float scale = 1f)
        {
            var w = (float)Math.Round(170 * scale / 2) * 2; var h = (float)Math.Round(200 * scale / 2) * 2;
            var r = RectF.CenteredInt(cx, cy, (int)w, (int)h);
            var rc = CardWidget.RarityColor(slot.Rarity);
            PixelUi.PixelBox(canvas, r, new Rgba(20, 14, 24, 240), slot.Fused ? Pink : Glows.Scaled(rc, 0.85), new Rgba(36, 26, 40, 240));
            var niche = new RectF(r.X + 14, r.Y + 14, r.W - 28, r.W - 40);
            PixelUi.PixelBox(canvas, niche, Glows.Scaled(rc, 0.18).WithAlpha(235), Glows.Scaled(rc, 0.6), Glows.Scaled(rc, 0.3).WithAlpha(235));
            DrawSlotIcons(canvas, slot, niche.CenterX, niche.CenterY, (int)(64 * scale));
            var lines = TextFit.WrapLimited(Fonts.Get(13), slot.Name, (int)r.W - 20, 2);
            var y = niche.Bottom + 14;
            foreach (var line in lines) { PixelUi.InkText(canvas, Art, line, 13, Anchor.Center, r.CenterX, y, Cream); y += 17; }
            var tag = chroma == ChromaKind.None ? RunContent.RarityLabel(slot.Rarity) : ChromaFx.Style(chroma).Name + " ×" + ((int)chroma + 1);
            PixelUi.InkText(canvas, Art, tag, 13, Anchor.Center, r.CenterX, r.Bottom - 16, chroma == ChromaKind.None ? Glows.Scaled(rc, 1.3) : Gilt);
            if (chroma != ChromaKind.None) ChromaFx.DrawBox(canvas, Art, r, chroma, time, 6, false);
            return r;
        }

        // ------------------------------------------------------------------ small pieces
        private void Tag(Canvas canvas, float cx, float cy, string text, Rgba color)
        {
            var w = PixelUi.InkTextWidth(Art, text, 13) + 20;
            var r = RectF.CenteredInt(cx, cy, w, 24);
            PixelUi.PixelBox(canvas, r, Glows.Scaled(color, 0.16).WithAlpha(235), Glows.Scaled(color, 0.7), Glows.Scaled(color, 0.3).WithAlpha(235));
            PixelUi.InkText(canvas, Art, text, 13, Anchor.Center, r.CenterX, r.CenterY - 1, color);
        }

        /// <summary>A pink "+" between the two things, in 2 px blocks with an ink edge.</summary>
        private static void Plus(Canvas canvas, float cx, float cy)
        {
            float x = (float)Math.Floor(cx / 2) * 2, y = (float)Math.Floor(cy / 2) * 2;
            canvas.Fill(new RectF(x - 14, y - 4, 28, 8), Ink); canvas.Fill(new RectF(x - 4, y - 14, 8, 28), Ink);
            canvas.Fill(new RectF(x - 12, y - 2, 24, 4), new Rgba(255, 138, 196)); canvas.Fill(new RectF(x - 2, y - 12, 4, 24), new Rgba(255, 138, 196));
            canvas.Fill(new RectF(x - 2, y - 2, 4, 4), Rgba.White);
        }

        /// <summary>Three chevrons pointing at the result, lighting up one after another.</summary>
        private void Arrow(Canvas canvas, float cx, float cy, bool done)
        {
            for (var k = 0; k < 3; k++)
            {
                var on = done || ((int)(time * 6) % 4) == k;
                var col = on ? Pink : new Rgba(110, 50, 84);
                var x0 = (float)Math.Floor((cx - 26 + k * 18) / 2) * 2;
                for (var j = 0; j < 7; j++) { var off = (3 - Math.Abs(j - 3)) * 2; canvas.Fill(new RectF(x0 + off - 2, (float)Math.Floor(cy / 2) * 2 - 14 + j * 4 - 2, 8, 8), Ink); }
                for (var j = 0; j < 7; j++) { var off = (3 - Math.Abs(j - 3)) * 2; canvas.Fill(new RectF(x0 + off, (float)Math.Floor(cy / 2) * 2 - 14 + j * 4, 4, 4), col); }
            }
        }

        private static void DitherRule(Canvas canvas, float x, float y, float w, Rgba color)
        {
            for (var px = (int)x; px < x + w - 1; px += 4) canvas.Fill(new RectF(px, (float)Math.Floor(y / 2) * 2, 2, 2), color);
        }

        private static readonly (float u, float v, float ph)[] Stars = { (0.1f, 0.12f, 0f), (0.86f, 0.3f, 1.7f), (0.3f, 0.92f, 3.1f), (0.04f, 0.66f, 4.4f), (0.7f, 0.06f, 2.3f), (0.95f, 0.88f, 5.2f) };

        /// <summary>Pink four-point stars twinkling round what was just fused.</summary>
        private void Twinkles(Canvas canvas, RectF r, float k)
        {
            foreach (var (u, v, ph) in Stars)
            {
                var s = Math.Sin(time * 5 + ph) * Math.Min(1, k); if (s < 0.25) continue;
                var arm = 2 * (1 + (int)(s * 2.5));
                var cx = (float)Math.Floor((r.X + r.W * u) / 2) * 2; var cy = (float)Math.Floor((r.Y + r.H * v) / 2) * 2;
                canvas.Fill(new RectF(cx - arm, cy, 2 * arm + 2, 2), Pink); canvas.Fill(new RectF(cx, cy - arm, 2, 2 * arm + 2), Pink);
                canvas.Fill(new RectF(cx, cy, 2, 2), Rgba.White);
            }
        }
    }
}
