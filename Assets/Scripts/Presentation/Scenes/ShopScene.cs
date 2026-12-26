using System;
using System.Collections.Generic;
using System.Linq;
using LastWish.Domain;

namespace LastWish.Presentation
{
    /// <summary>Pack art helpers (card_assets.pack_art: the closed booster scaled to a height).</summary>
    public static class PackArt
    {
        public static string ThemeKey(PackTheme theme) => theme.ToString().ToLowerInvariant();
        public static (int w, int h) Size(Art art, PackTheme theme, int height)
        {
            var s = art.PackArt(ThemeKey(theme));
            return s.Valid ? (Math.Max(1, MathX.Round(s.W * height / (double)s.H)), height) : (0, 0);
        }
        /// <summary>The size nearest to <paramref name="height"/> that keeps its pixels square: a whole number of times its own.</summary>
        public static (int w, int h) Fit(Art art, PackTheme theme, int height)
        {
            var s = art.PackArt(ThemeKey(theme)); if (!s.Valid) return (0, 0);
            var k = Math.Max(1, MathX.Round(height / (double)s.H)); return ((int)s.W * k, (int)s.H * k);
        }
        /// <summary>Draw the pack centred at (cx, cy); golden packs shine.</summary>
        public static RectF Draw(Canvas canvas, Art art, PackTheme theme, int height, float cx, float cy, ChromaKind chroma = ChromaKind.None, float t = 0, float alpha = 1f, float baseW = 110)
        {
            var s = art.PackArt(ThemeKey(theme), chroma); if (!s.Valid) return default;
            var (w, h) = Size(art, theme, height);
            var dst = RectF.CenteredInt(cx, cy, w, h);
            canvas.BlitRect(s, dst, Rgba.White.WithAlpha((int)(255 * alpha)));
            if (chroma != ChromaKind.None && alpha >= 1f) { ChromaFx.Sheen(canvas, dst, chroma, t, s); ChromaFx.DrawTwinkles(canvas, dst, chroma, t, Math.Max(0.5f, dst.W / baseW)); }
            return dst;
        }
    }

    /// <summary>
    /// The traveller's shop (interface redesigned 2026-11-04; since 2026-12-26 it sells cards and packs, and the relics are in the room of the machine, <see cref="RelicShowcase"/>): the
    /// dungeon room behind a warm focus, a title band, a striped awning and two wooden shelves drawn by code (<see cref="ShopStall"/>): five loose cards above, as they are, and five
    /// packs below, each with its price as a kit button. Each offer sells once; a bought card flies to the deck, a bought pack rises and opens. Prices, stock and rules are the domain's
    /// (<see cref="RunState.PickTraderStock"/>).
    /// </summary>
    public sealed class ShopScene : Scene
    {
        // ------------------------------------------------------------------ layout
        public const int SlotW = 184, Gap = 12, RowX = 272, CardRowY = 146, CardRowH = 236, PackRowY = 406, PackRowH = 220, ButtonH = 32;
        public const int StallX = 256, StallW = 1000, AwningY = 98;
        public const float FlyT = 0.55f, PackRiseT = 0.5f;
        public static readonly IRect ExitButton = new IRect(1102, 662, 150, 36), DeckCounter = new IRect(24, 16, 196, 36);
        /// <summary>Where El Mercader stands: his feet, left of the stall, over the luck badge.</summary>
        public const int MerchantX = 150, MerchantGround = 636, BubbleMaxW = 200, BubbleLine = 20;
        public static IRect CardRect(int i) => new IRect(RowX + i * (SlotW + Gap), CardRowY, SlotW, CardRowH);
        public static IRect PackRect(int i) => new IRect(RowX + i * (SlotW + Gap), PackRowY, SlotW, PackRowH);
        /// <summary>The top of the shelf under a row (what is for sale stands on it).</summary>
        public static int ShelfY(IRect row) => row.Bottom - 4;

        private static readonly Rgba Cream = Colors.Cream, Dim = OfferPanel.Dim, Gilt = OfferPanel.Gilt, Short = OfferPanel.Short;

        private readonly RunState run;
        private readonly List<CardDefinition> cards; private readonly List<PackOffer> packs;
        private readonly HashSet<int> soldPacks = new HashSet<int>(), soldCards = new HashSet<int>();
        private int purchases;
        private readonly CardBonus bonus;
        private ChoiceRecord cardChoice;     // power telemetry: the loose cards on sale
        private readonly OfferPanel panel;
        private readonly IBackdrop backdrop;
        private readonly NpcSheet merchant;
        private readonly MerchantSpeech speech;
        private readonly MerchantPose pose;
        private readonly BurstParticles fx = new BurstParticles(500, 29);
        private (string kind, int i)? hovered; private (float x, float y) mouse;
        private bool exitHovered;
        private float time, feedbackTime, counterPulse;
        private string feedbackText = ""; private Rgba feedbackColor = Gilt;
        // a card flying to the deck, a pack rising to be opened
        private int flyingCard = -1, risingPack = -1; private float flyT, riseT;
        /// <summary>The pack that has just been bought and is to be opened (null: none).</summary>
        public PackOffer SelectedPack { get; set; }
        public bool Cleared { get; set; }
        public bool Busy => risingPack >= 0;

        public ShopScene(GameContext game, RunState run) : this(game, run, null, null) { }

        /// <summary>A shop with a given stock (tests and tools); null = the room's own stock.</summary>
        public ShopScene(GameContext game, RunState run, IList<PackOffer> packStock, IList<CardDefinition> cardStock) : base(game)
        {
            this.run = run; panel = new OfferPanel(game); bonus = CardBonus.ForRun(run);
            (cards, packs) = run.PickTraderStock();
            if (packStock != null) packs = packStock.ToList();
            if (cardStock != null) cards = cardStock.ToList();
            cardChoice = game.Track(p => p.OfferCards(run, "shop", cards));
            backdrop = Backdrops.ForRoom(Art, run, 41);
            merchant = MerchantSheet.Load(Art);
            var seed = (int)(run.Seed % 100003) * 31 + run.Floor * 7 + (run.CurrentRoomId ?? "").Length;
            speech = new MerchantSpeech(seed); pose = new MerchantPose(seed + 1);
            speech.Say(MerchantCue.Enter);
        }

        public MerchantSpeech Speech => speech;
        public NpcSheet Merchant => merchant;
        public MerchantPose Pose => pose;
        public OfferPanel Panel => panel;

        public IReadOnlyList<CardDefinition> Cards => cards;
        public IReadOnlyList<PackOffer> Packs => packs;
        public bool CardSold(int i) => soldCards.Contains(i);
        public bool PackSold(int i) => soldPacks.Contains(i);

        // ------------------------------------------------------------------ input
        public override void HandleEvent(in InputEvent e)
        {
            if (e.Type == EventType.MouseMove) UpdateHover(e.X, e.Y);
            else if (e.IsLeftDown) { mouse = e.Pos; Click(e.X, e.Y); }
        }

        /// <summary>On a phone the first tap only picks the offer up to look at it: what is bought is bought.</summary>
        public override bool Slides(float x, float y) => false;
        public override string TapKey(float x, float y) => Busy ? null : At(x, y) is (string kind, int i) ? kind + ":" + i : null;

        private (string kind, int i)? At(float x, float y)
        {
            for (var i = 0; i < cards.Count; i++) if (CardRect(i).Contains(x, y)) return ("card", i);
            for (var i = 0; i < packs.Count; i++) if (PackRect(i).Contains(x, y)) return ("pack", i);
            return null;
        }

        private void UpdateHover(float x, float y)
        {
            mouse = (x, y); var previous = hovered; var wasExit = exitHovered; exitHovered = ExitButton.Contains(x, y); hovered = At(x, y);
            if (hovered.HasValue && hovered != previous || exitHovered && !wasExit) Sound.PlayNav();
            if (hovered.HasValue && hovered != previous && !Busy) Comment(hovered.Value.kind, hovered.Value.i);
        }

        /// <summary>The shopkeeper may say something about the offer under the mouse.</summary>
        private void Comment(string kind, int i)
        {
            var card = kind == "card"; var v = card ? CardView(i) : PackView(i);
            if (v.Sold) return;
            var cue = !v.Affordable ? MerchantCue.HoverPoor : v.Golden ? MerchantCue.HoverGolden : card ? MerchantCue.HoverCard : MerchantCue.HoverPack;
            speech.Hover(kind + i, cue, v.Title, Big.Positive(v.Price - run.Gold));
        }

        private bool AllSold => soldCards.Count >= cards.Count && soldPacks.Count >= packs.Count;

        public Big CardPrice(int i) => run.ShopOfferPrice(RunState.CardPrice(cards[i]), false, purchases);
        public Big PackPrice(int i) => run.ShopOfferPrice(packs[i].Definition.Cost, false, purchases);

        private void Click(float x, float y)
        {
            if (SelectedPack != null || Cleared || Busy) return;
            if (At(x, y) is (string kind, int i))
            {
                var card = kind == "card"; var slot = card ? CardRect(i) : PackRect(i); var price = card ? CardPrice(i) : PackPrice(i);
                if (!PurchaseAllowed(card ? soldCards.Contains(i) : soldPacks.Contains(i), price)) { shakeAt = (slot.X, slot.Y, 0.35f); return; }
                run.Spend(price); purchases++; Sound.PlayPurchase(); Coins(slot); var golden = false; string name;
                if (card)
                {
                    var bought = cards[i]; soldCards.Add(i); run.AddCard(bought); Game.Track(p => p.Pick(cardChoice, bought.Id)); flyingCard = i; flyT = 0;
                    name = bought.Name; golden = bought.Chroma != ChromaKind.None; ShowFeedback(name + ": ya está en tu mazo");
                }
                else
                {
                    soldPacks.Add(i); risingPack = i; riseT = 0; name = packs[i].Definition.Name; golden = packs[i].Chroma != ChromaKind.None; ShowFeedback(name + " comprado");
                }
                speech.Say(AllSold ? MerchantCue.SoldOut : golden ? MerchantCue.BuyGolden : card ? MerchantCue.BuyCard : MerchantCue.BuyPack, name);
                return;
            }
            if (ExitButton.Contains(x, y)) { Cleared = true; Sound.PlayCancel(); }
        }

        private (float x, float y, float t)? shakeAt;

        private void Coins(IRect r) =>
            fx.Burst(r.CenterX, r.Bottom - ButtonH, 22, new[] { Rgba.White, Gilt, new Rgba(230, 150, 30) }, (80f, 260f), ((float)Math.PI * 1.1f, (float)Math.PI * 1.9f), (0.35f, 0.7f), (2f, 3.5f), ParticleStyle.Square, 2.4f, 380f);

        private void ShowFeedback(string text, bool error = false)
        { feedbackText = text; feedbackTime = 2f; feedbackColor = error ? Short : Gilt; }

        private bool PurchaseAllowed(bool sold, Big cost)
        {
            string message;
            if (sold) { message = "Este objeto ya está agotado"; speech.Say(MerchantCue.Sold); }
            else if (run.Gold < cost) { message = "Te faltan " + (cost - run.Gold) + " de oro"; speech.Say(MerchantCue.Poor, null, cost - run.Gold); }
            else return true;
            ShowFeedback(message, true); Sound.PlayError();
            return false;
        }

        // ------------------------------------------------------------------ simulation
        public override void Closed() => Backdrops.Close(backdrop);
        public override void Update(float dt)
        {
            dt = Math.Min(0.1f, Math.Max(0f, dt));
            time += dt; feedbackTime = Math.Max(0f, feedbackTime - dt); counterPulse = Math.Max(0f, counterPulse - dt * 2.2f);
            if (shakeAt.HasValue) { var s = shakeAt.Value; s.t -= dt; shakeAt = s.t > 0 ? s : ((float, float, float)?)null; }
            backdrop.Update(dt);
            speech.Update(dt);
            pose.Update(dt, speech, merchant);
            if (flyingCard >= 0 && (flyT += dt) >= FlyT)
            {
                var c = CardWidget.RarityColor(cards[flyingCard].Rarity); fx.Burst(DeckCounter.X + 22, DeckCounter.CenterY, 18, new[] { Rgba.White, Glows.Scaled(c, 1.3), c }, (60f, 200f), null, (0.3f, 0.6f), (1.5f, 3f), ParticleStyle.Spark, 3f);
                counterPulse = 1f; flyingCard = -1;
            }
            if (risingPack >= 0 && (riseT += dt) >= PackRiseT) { SelectedPack = packs[risingPack]; risingPack = -1; }
            fx.Update(dt);
        }

        // ------------------------------------------------------------------ offers
        private static readonly Dictionary<PackTheme, (string noun, Rgba color)> Themes = new Dictionary<PackTheme, (string, Rgba)>
        {
            [PackTheme.Acero] = ("de ataque", new Rgba(236, 104, 92)), [PackTheme.Escudo] = ("defensivas", new Rgba(96, 214, 130)), [PackTheme.Magia] = ("de magia", new Rgba(100, 172, 255)), [PackTheme.Epico] = ("poderosas", new Rgba(200, 128, 255)),
            [PackTheme.Poderes] = ("", new Rgba(255, 176, 84)), [PackTheme.Heroe] = ("de tu clase, sin neutrales,", new Rgba(255, 128, 178)), [PackTheme.Medida] = ("de una misma estrategia", new Rgba(92, 224, 206)),
        };
        /// <summary>What a pack is, under its name: three words at most.</summary>
        private static string Kind(PackOffer offer)
        {
            switch (offer.Definition.Theme)
            {
                case PackTheme.Acero: return "Ataque"; case PackTheme.Escudo: return "Defensa"; case PackTheme.Magia: return "Magia"; case PackTheme.Epico: return "Épico"; case PackTheme.Poderes: return "Poderes"; case PackTheme.Heroe: return "Tu clase";
                default: return StrategyContent.StrategyNames.TryGetValue(offer.Strategy, out var name) ? name : "Estrategia";
            }
        }

        /// <summary>What a pack gives, in a sentence.</summary>
        public string PackText(PackOffer offer)
        {
            var picks = run.PackPicks(offer.Chroma); var tailored = offer.Definition.Theme == PackTheme.Medida && StrategyContent.StrategyNames.ContainsKey(offer.Strategy);
            if (offer.Definition.Theme == PackTheme.Poderes) return "Abre " + RunState.PackSize + " Poderes y te quedas con " + picks + ".";
            return "Abre " + RunState.PackSize + " cartas " + (tailored ? "de " + StrategyContent.StrategyNames[offer.Strategy] + (StrategyContent.StrategiesIn(run.Deck).Contains(offer.Strategy) ? ", que combinan con tu mazo," : ", una misma estrategia,") : Themes[offer.Definition.Theme].noun) + " y te quedas con " + picks + ".";
        }

        /// <summary>The slot of a loose card: the card as it is and its price under it.</summary>
        public OfferView CardView(int i)
        {
            var card = cards[i]; var r = CardRect(i); var v = new OfferView { Rect = r, Title = card.Name, Price = CardPrice(i), BasePrice = RunState.CardPrice(card), Sold = soldCards.Contains(i), Golden = card.Chroma != ChromaKind.None };
            v.Affordable = run.Gold >= v.Price; v.Art = new RectF(r.X + (SlotW - CardWidget.CardW) / 2, r.Y + 2, CardWidget.CardW, CardWidget.CardH); v.Button = new RectF(r.X + 6, r.Bottom - 4 - ButtonH, SlotW - 12, ButtonH);
            return v;
        }

        /// <summary>The slot of a pack: its art, its name, what it is of and its price.</summary>
        public OfferView PackView(int i)
        {
            var offer = packs[i]; var def = offer.Definition; var r = PackRect(i);
            var v = new OfferView { Rect = r, Title = def.Name, Price = PackPrice(i), BasePrice = def.Cost, Sold = soldPacks.Contains(i), Golden = offer.Chroma != ChromaKind.None }; v.Affordable = run.Gold >= v.Price;
            var (aw, ah) = PackArt.Fit(Art, def.Theme, 160); v.Art = new RectF(r.X + (SlotW - aw) / 2, r.Y + 2, aw, ah);
            v.Button = new RectF(r.X + 6, r.Bottom - 4 - ButtonH, SlotW - 12, ButtonH);
            v.Name = Txt.Place(PixelUi.InkTextWidth(Art, def.Name, 16, true), Fonts.Bold(16).Height + 2, Anchor.Center, r.CenterX, v.Button.Y - 12);
            var kind = Kind(offer); var w = panel.TagWidth(kind, 0); v.Tags.Add((kind, Themes[def.Theme].color, 0, new RectF((float)Math.Floor(r.CenterX - w / 2f), v.Name.Y - 24, w, 24))); v.Plain.Add(PackText(offer));
            return v;
        }

        // ------------------------------------------------------------------ drawing
        public override void Draw(Canvas canvas)
        {
            backdrop.Draw(canvas);
            canvas.Fill(new RectF(0, 0, Canvas.Width, Canvas.Height), new Rgba(12, 6, 4, 140));
            canvas.BlitRect(Vignette(), new RectF(0, 0, Canvas.Width, Canvas.Height), Rgba.White);
            DrawBand(canvas);
            DrawDeckCounter(canvas);
            DrawStall(canvas);
            DrawMerchant(canvas);
            for (var i = 0; i < cards.Count; i++) DrawCard(canvas, i);
            for (var i = 0; i < packs.Count; i++) DrawPack(canvas, i);
            DrawBubble(canvas);
            DrawFlights(canvas);
            fx.Draw(canvas, Art);
            LuckBadge.Draw(canvas, Game, Anchor.BottomLeft, 16, 704, LuckReport.For(run));
            if (exitHovered && !Busy) PixelUi.Frame2(canvas, ((RectF)ExitButton).Move(0, -1), new Rgba(220, 200, 160));
            PixelUi.Button(canvas, Art, ExitButton, "Salir", "bronze", Busy ? ButtonState.Off : exitHovered ? ButtonState.Hover : ButtonState.Idle, null, null, time, 0f, 16);
            if (feedbackTime > 0)
            {
                canvas.PushAlpha(Math.Min(1f, feedbackTime / 0.3f));
                var w = PixelUi.InkTextWidth(Art, feedbackText, 16) + 48;
                var box = RectF.CenteredInt(740, 680, w, 40);
                PixelUi.Panel(canvas, Art, box);
                PixelUi.InkText(canvas, Art, feedbackText, 16, Anchor.Center, box.CenterX, box.CenterY - 1, feedbackColor);
                canvas.PopAlpha();
            }
            DrawLooked(canvas);
        }

        /// <summary>What the offer under the pointer is; on a phone, also that a second tap buys it. It goes over the other shelf: what is beside it stays in sight, and so does what a tap is for.</summary>
        private void DrawLooked(Canvas canvas)
        {
            if (!hovered.HasValue || Busy || Game.Data == null) return; var (kind, i) = hovered.Value; var card = kind == "card"; var v = card ? CardView(i) : PackView(i); if (v.Sold) return;
            TooltipContent content;
            if (card) { var s = bonus.For(cards[i]); content = Tooltip.Card(Game, cards[i], s.BonusDamage, s.BonusBlock); } else content = new TooltipContent(ChromaFx.Title(v.Title, packs[i].Chroma, true)) { Accent = Gilt, Lines = { v.Plain[0] } };
            if (Device.Touch) content.Lines.Add("[[coin]]" + (v.Affordable ? (card ? "Tócala otra vez para comprarla: " : "Tócalo otra vez para comprarlo: ") + v.Price + " de oro." : "Te faltan " + (v.Price - run.Gold) + " de oro."));
            var clear = card ? new RectF(8, PackRowY, Canvas.Width - 16, ExitButton.Y - 8 - PackRowY) : new RectF(8, 60, Canvas.Width - 16, PackRowY - 14 - 60);
            if (Device.Touch) Tooltip.Draw(canvas, Game, content, (v.Rect.CenterX, v.Rect.CenterY), (RectF)v.Rect, clear: clear); else Tooltip.Draw(canvas, Game, content, mouse, card ? v.Art : (RectF)v.Rect);
        }

        private Sprite Vignette() => new Sprite(Art.Procedural("shop_vignette", 160, 90, () =>
        {
            var px = new Rgba[160 * 90];
            for (var y = 0; y < 90; y++)
                for (var x = 0; x < 160; x++)
                {
                    var d = Math.Sqrt(Math.Pow((x - 80) / 96.0, 2) + Math.Pow((y - 50) / 62.0, 2));
                    px[y * 160 + x] = new Rgba(8, 4, 2, (int)(225 * Math.Pow(MathX.Clamp01((d - 0.5) / 0.6), 1.4)));
                }
            return px;
        }, smooth: true));

        private Sprite Band() => new Sprite(Art.Procedural("shop_band", 1, 96, () =>
        {
            var px = new Rgba[96];
            for (var y = 0; y < 96; y++) px[y] = new Rgba(10, 6, 4, (int)(220 * Math.Pow(1 - y / 96.0, 1.4)));
            return px;
        }));

        private void DrawBand(Canvas canvas)
        {
            canvas.BlitRect(Band(), new RectF(0, 0, Canvas.Width, 96), Rgba.White);
            Glows.Draw(canvas, Art, 640, 40, 150, new Rgba(80, 52, 18));
            PixelUi.InkText(canvas, Art, "Tienda del Viajero", 30, Anchor.Center, 640, 38, Gilt, true, true);
            PixelUi.Ribbon(canvas, Art, 640, 80, "Cartas y sobres · cada uno se vende una sola vez", 13);
        }

        /// <summary>Where bought cards land: an iron plate with how many the deck has.</summary>
        private void DrawDeckCounter(Canvas canvas)
        {
            var plate = (RectF)DeckCounter;
            if (counterPulse > 0) { plate = plate.Move(0, counterPulse > 0.5f ? -2 : 0); PixelUi.Frame2(canvas, plate, Glows.Scaled(Gilt, 0.6 + 0.6 * counterPulse)); }
            PixelUi.Panel(canvas, Art, plate);
            var deck = Art.Icon("deck");
            if (deck.Valid) canvas.BlitRect(deck, new RectF(plate.X + 10, plate.CenterY - deck.H, deck.W * 2, deck.H * 2), Rgba.White);
            PixelUi.InkText(canvas, Art, "Mazo", 13, Anchor.MidLeft, plate.X + 44, plate.CenterY - 1, Dim);
            PixelUi.InkText(canvas, Art, (run.Deck.Count - (flyingCard >= 0 ? 1 : 0)).ToString(), 20, Anchor.MidRight, plate.Right - 12, plate.CenterY - 1, Gilt);
        }

        public RectF MerchantRect => merchant.Rect(MerchantX, MerchantGround);

        /// <summary>El Mercader by his stall: warm floor light and contact shadow, the sprite and its halo, the lantern's glow.</summary>
        private void DrawMerchant(Canvas canvas)
        {
            if (!merchant.Valid) return;
            var r = MerchantRect; var flick = 0.85f + 0.15f * (float)Math.Sin(time * 7.3) * (float)Math.Sin(time * 3.1 + 1);
            var (lx, ly) = merchant.ToScreen(r, merchant.Anchor("lantern", (18, 61)));
            Glows.Draw(canvas, Art, lx, ly, 70, Glows.Scaled(new Rgba(90, 52, 18), flick));
            GroundShadow.Draw(canvas, Art, r.X + merchant.Feet.x * merchant.Scale, MerchantGround, merchant.Feet.w * merchant.Scale * 2.4f, merchant.Scale, 1f, new Rgba(52, 34, 16));
            merchant.Draw(canvas, pose.Anim, pose.Elapsed, r, flick);
            Glows.Draw(canvas, Art, lx, ly, 26, Glows.Scaled(new Rgba(255, 170, 70), 0.35f * flick));
        }

        /// <summary>The speech bubble: where it goes and the lines of the current sentence (tests: every line fits).</summary>
        public SpeechBubble.View Bubble(string text)
        {
            var r = MerchantRect;
            return SpeechBubble.Layout(Fonts.Get(13), text, BubbleMaxW, merchant.ToScreen(r, merchant.Mouth), r.Y + merchant.Top * merchant.Scale, 16, StallX - 12);
        }

        private void DrawBubble(Canvas canvas)
        {
            if (!speech.Visible) return;
            SpeechBubble.Draw(canvas, Fonts.Get(13), Bubble(speech.Text), speech.Shown, speech.Age, speech.Alpha);
        }

        private void DrawStall(Canvas canvas)
        {
            // warm light from the stall lamps on the wall behind the shelves
            Glows.Draw(canvas, Art, 640, 300, 420, new Rgba(58, 34, 12));
            canvas.Fill(new RectF(StallX + 8, CardRowY - 6, StallW - 16, ShelfY(PackRect(0)) - CardRowY + 6), new Rgba(10, 6, 10, 150));
            var awning = ShopStall.AwningSprite(Art);
            canvas.Fill(new RectF(StallX + 8, AwningY + awning.H * 2 - 6, StallW - 16, 10), new Rgba(6, 3, 2, 90));
            canvas.BlitRect(awning, new RectF(StallX, AwningY, awning.W * 2, awning.H * 2), Rgba.White);
            var plank = ShopStall.PlankSprite(Art);
            foreach (var row in new[] { CardRect(0), PackRect(0) })
            {
                var y = ShelfY(row);
                canvas.Fill(new RectF(StallX + 6, y + 20, StallW - 12, 10), new Rgba(6, 3, 2, 110));
                canvas.BlitRect(plank, new RectF(StallX, y, plank.W * 2, plank.H * 2), Rgba.White);
            }
        }

        private float ShakeOf(IRect r) => shakeAt.HasValue && shakeAt.Value.x == r.X && shakeAt.Value.y == r.Y ? (float)Math.Round(Math.Sin(shakeAt.Value.t * 60) * 3 * shakeAt.Value.t / 0.35f) * 2 : 0f;

        private void DrawCard(Canvas canvas, int i)
        {
            var v = CardView(i); var isHovered = hovered == ("card", i) && !Busy && !v.Sold; var dx = ShakeOf(v.Rect); var art = v.Art.Move(dx, 0); var card = cards[i];
            if (v.Sold) canvas.PushTint(new Rgba(86, 80, 92));
            if (flyingCard != i) CardWidget.DrawAt(canvas, Game, card, art.CenterX, art.CenterY, bonus.For(card), 1f, 0f, isHovered ? v.Affordable ? new Rgba(255, 222, 140) : new Rgba(200, 140, 120) : (Rgba?)null);
            if (v.Sold) canvas.PopTint();
            panel.Price(canvas, v, v.Button.Move(dx, 0), isHovered, Busy, run.Gold, i * 0.7f, "¡Vendida!");
        }

        private void DrawPack(Canvas canvas, int i)
        {
            var v = PackView(i); var offer = packs[i]; var isHovered = hovered == ("pack", i) && !Busy && !v.Sold; var dx = ShakeOf(v.Rect); var art = v.Art.Move(dx, isHovered && v.Affordable ? -2 : 0); var tone = Themes[offer.Definition.Theme].color;
            if (!v.Sold) Glows.Draw(canvas, Art, art.CenterX, art.CenterY, 96, Glows.Scaled(tone, isHovered ? 0.42 : 0.2));
            if (risingPack != i) PackArt.Draw(canvas, Art, offer.Definition.Theme, (int)v.Art.H, art.CenterX, art.CenterY, offer.Chroma, Game.Time, v.Sold ? 0.35f : 1f, v.Art.W);
            if (!v.Sold)
            {
                // the foot of the pack darkens so that its name reads over it
                canvas.Fill(new RectF(v.Rect.X + 6 + dx, v.Name.Y - 2, v.Rect.W - 12, v.Name.H + 4), new Rgba(8, 5, 12, 214));
                var tag = v.Tags[0]; panel.Tag(canvas, tag.text, tag.color, 0, tag.rect.Move(dx, 0));
            }
            PixelUi.InkText(canvas, Art, v.Title, 16, Anchor.Center, v.Name.CenterX + dx, v.Name.CenterY - 1, v.Sold ? Dim : v.Golden ? new Rgba(255, 226, 140) : Cream, false, true);
            panel.Price(canvas, v, v.Button.Move(dx, 0), isHovered, Busy, run.Gold, i * 0.7f);
        }

        private static float Ease(float t) { t = t < 0 ? 0 : t > 1 ? 1 : t; return 1 - (1 - t) * (1 - t) * (1 - t); }

        /// <summary>A bought card flying to the deck; a bought pack rising to the middle of the screen before it opens.</summary>
        private void DrawFlights(Canvas canvas)
        {
            if (flyingCard >= 0)
            {
                var from = CardView(flyingCard).Art; var u = Ease(flyT / FlyT); var card = cards[flyingCard];
                var x = from.CenterX + (DeckCounter.X + 22 - from.CenterX) * u; var y = from.CenterY + (DeckCounter.CenterY - from.CenterY) * u - 40 * (float)Math.Sin(Math.PI * u);
                Glows.Draw(canvas, Art, x, y, 90 * (1 - 0.7f * u), Glows.Scaled(CardWidget.RarityColor(card.Rarity), 0.6)); CardWidget.DrawAt(canvas, Game, card, x, y, bonus.For(card), 1f - 0.8f * u);
            }
            if (risingPack >= 0)
            {
                var v = PackView(risingPack); var u = Ease(riseT / PackRiseT);
                var x = v.Art.CenterX + (640 - v.Art.CenterX) * u; var y = v.Art.CenterY + (380 - v.Art.CenterY) * u;
                var h = (int)(v.Art.H * (1 + u));   // as big as it is when it opens
                canvas.Fill(new RectF(0, 0, Canvas.Width, Canvas.Height), new Rgba(6, 3, 2, (int)(150 * u)));
                Glows.Draw(canvas, Art, x, y, 120 + 60 * u, Glows.Scaled(Themes[packs[risingPack].Definition.Theme].color, 0.35 + 0.35 * u));
                PackArt.Draw(canvas, Art, packs[risingPack].Definition.Theme, h, x, y, packs[risingPack].Chroma, Game.Time, 1f, v.Art.W);
            }
        }
    }

    /// <summary>
    /// The stall of the shop, drawn by code in native pixels (shown ×2, docs/art-style.md): a crimson and bone striped awning
    /// on a wooden rod with a scalloped, gold-hemmed edge; oak shelves with a lit top face, grain, nails and iron brackets; and
    /// the small velvet cushion the relics of the showcase rest on (<see cref="OfferPanel"/>). Light from the upper left, Bayer dither, one ink outline.
    /// </summary>
    public static class ShopStall
    {
        public const int AwningW = ShopScene.StallW / 2, AwningH = 22, PlankW = ShopScene.StallW / 2, PlankH = 14, Stripe = 16;
        private static readonly int[,] Bayer = { { 0, 8, 2, 10 }, { 12, 4, 14, 6 }, { 3, 11, 1, 9 }, { 15, 7, 13, 5 } };
        private static float B(int x, int y) => (Bayer[y & 3, x & 3] + 0.5f) / 16f;
        private static readonly Rgba Ink = new Rgba(7, 5, 12);
        private static readonly Rgba[] Crimson = { new Rgba(48, 12, 20), new Rgba(82, 20, 30), new Rgba(120, 32, 42), new Rgba(160, 50, 54), new Rgba(196, 78, 72) };
        private static readonly Rgba[] Bone = { new Rgba(86, 74, 60), new Rgba(130, 116, 92), new Rgba(176, 160, 126), new Rgba(214, 198, 160), new Rgba(236, 224, 192) };
        private static readonly Rgba[] Wood = { new Rgba(40, 24, 14), new Rgba(70, 42, 24), new Rgba(104, 66, 36), new Rgba(140, 94, 54), new Rgba(178, 128, 76), new Rgba(210, 164, 106) };
        private static readonly Rgba[] Iron = { new Rgba(36, 34, 46), new Rgba(64, 62, 78), new Rgba(98, 96, 116) };
        private static readonly Rgba Hem = new Rgba(216, 168, 74), HemDark = new Rgba(150, 104, 40);

        public static Sprite AwningSprite(Art art) => new Sprite(art.Procedural("shop_awning", AwningW, AwningH, Awning));
        public static Sprite PlankSprite(Art art) => new Sprite(art.Procedural("shop_plank", PlankW, PlankH, Plank));
        public static Sprite CushionSprite(Art art) => new Sprite(art.Procedural("shop_cushion", 30, 8, Cushion));

        private static bool InCloth(int x, int y)
        {
            if (x < 0 || x >= AwningW || y < 4 || y >= AwningH) return false;
            if (y < 14) return true;
            var cx = (x / Stripe) * Stripe + Stripe / 2f - 0.5f; var dx = x - cx; var dy = y - 13.5f;
            return dx * dx + dy * dy <= 7.6f * 7.6f;
        }

        /// <summary>The awning: rod (rows 0–3) and striped cloth with scallops (rows 4–21).</summary>
        public static Rgba[] Awning()
        {
            var px = new Rgba[AwningW * AwningH];
            for (var y = 0; y < AwningH; y++)
                for (var x = 0; x < AwningW; x++)
                {
                    var i = y * AwningW + x;
                    if (y < 4)
                    {
                        px[i] = y == 0 || y == 3 ? Ink : y == 1 ? Wood[4] : Wood[2];
                        if (y == 1 && (x % 40 == 0 || x % 40 == 1)) px[i] = Wood[5];
                        continue;
                    }
                    if (!InCloth(x, y)) continue;
                    var s = x / Stripe; var sx = x % Stripe; var ramp = s % 2 == 0 ? Crimson : Bone;
                    var tone = 3f;
                    if (sx < 2) tone += 1; else if (sx >= Stripe - 2) tone -= 1;
                    if (y < 7) tone -= (7 - y) * 0.45f;                 // shadow under the rod
                    if (y > 15) tone -= 0.6f;
                    tone += (B(x, y) - 0.5f) * 0.9f;
                    px[i] = ramp[Math.Max(0, Math.Min(4, (int)Math.Round(tone)))];
                }
            // gold hem along the scallops, then one ink outline under the cloth
            var outline = new List<int>(); var hem = new List<int>();
            for (var y = 4; y < AwningH; y++)
                for (var x = 0; x < AwningW; x++)
                {
                    if (!InCloth(x, y)) { if (InCloth(x, y - 1) || InCloth(x - 1, y) || InCloth(x + 1, y)) outline.Add(y * AwningW + x); continue; }
                    if (y >= 12 && (!InCloth(x, y + 1) || !InCloth(x, y + 2))) hem.Add(y * AwningW + x);
                }
            foreach (var i in hem) px[i] = (i % AwningW) % Stripe < Stripe / 2 ? Hem : HemDark;
            foreach (var i in outline) px[i] = Ink;
            for (var y = 4; y < AwningH; y++) { if (InCloth(0, y)) px[y * AwningW] = Ink; if (InCloth(AwningW - 1, y)) px[y * AwningW + AwningW - 1] = Ink; }
            return px;
        }

        private static bool Bracket(int x, int y)
        {
            if (y < 10) return false;
            foreach (var bx in new[] { 22, PlankW - 30 })
            {
                var lx = x - bx; if (lx < 0 || lx >= 8) continue;
                return lx < 8 - (y - 10) * 2;
            }
            return false;
        }

        /// <summary>A shelf: lit top face, grained front, nails, iron brackets under it.</summary>
        public static Rgba[] Plank()
        {
            var px = new Rgba[PlankW * PlankH];
            for (var y = 0; y < PlankH; y++)
                for (var x = 0; x < PlankW; x++)
                {
                    var i = y * PlankW + x;
                    if (y >= 10) { if (Bracket(x, y)) px[i] = Bracket(x, y - 1) && Bracket(x - 1, y) && Bracket(x + 1, y) ? Iron[(x + y) % 3 == 0 ? 2 : 1] : Ink; continue; }
                    if (y == 0 || y == 9 || x == 0 || x == PlankW - 1) { px[i] = Ink; continue; }
                    if (y == 1) { px[i] = Wood[5]; continue; }
                    if (y <= 3) { px[i] = Wood[4]; continue; }
                    if (y == 4) { px[i] = Wood[1]; continue; }
                    // the front: grain lines that drift along the board
                    var grain = Math.Sin(x * 0.11 + y * 1.7 + Math.Sin(x * 0.023) * 3);
                    var tone = 2.6 + grain * 0.6 + (B(x, y) - 0.5) * 0.8 - (y - 5) * 0.15;
                    px[i] = Wood[Math.Max(1, Math.Min(3, (int)Math.Round(tone)))];
                    if (x % 68 == 34 && y == 6) px[i] = Bone[4];
                    if (x % 68 == 35 && y == 6 || x % 68 == 34 && y == 7) px[i] = Wood[0];
                }
            return px;
        }

        /// <summary>The velvet cushion under a relic (30×8 native).</summary>
        public static Rgba[] Cushion()
        {
            const int w = 30, h = 8; var px = new Rgba[w * h];
            bool In(int x, int y) { var dx = (x + 0.5f - w / 2f) / (w / 2f); var dy = (y + 0.5f - h / 2f) / (h / 2f); return dx * dx + dy * dy <= 1f; }
            for (var y = 0; y < h; y++)
                for (var x = 0; x < w; x++)
                {
                    if (!In(x, y)) continue;
                    var edge = !In(x - 1, y) || !In(x + 1, y) || !In(x, y - 1) || !In(x, y + 1);
                    var tone = 3 - y * 0.45f + (x < w / 2 ? 0.4f : -0.2f) + (B(x, y) - 0.5f) * 0.7f;
                    px[y * w + x] = edge ? Ink : Crimson[Math.Max(0, Math.Min(4, (int)Math.Round(tone)))];
                    if (!edge && y == 2 && x > 8 && x < 14) px[y * w + x] = Crimson[4];
                }
            return px;
        }
    }
}
