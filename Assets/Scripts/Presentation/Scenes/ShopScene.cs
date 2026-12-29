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
        public static (int w, int h) Size(Art art, string key, int height)
        {
            var s = art.PackArt(key);
            return s.Valid ? (Math.Max(1, MathX.Round(s.W * height / (double)s.H)), height) : (0, 0);
        }
        /// <summary>The size nearest to <paramref name="height"/> that keeps its pixels square: a whole number of times its own.</summary>
        public static (int w, int h) Fit(Art art, PackTheme theme, int height) => Fit(art, ThemeKey(theme), height);
        public static (int w, int h) Fit(Art art, string key, int height)
        {
            var s = art.PackArt(key); if (!s.Valid) return (0, 0);
            var k = Math.Max(1, MathX.Round(height / (double)s.H)); return ((int)s.W * k, (int)s.H * k);
        }
        /// <summary>Draw the pack centred at (cx, cy); golden packs shine.</summary>
        public static RectF Draw(Canvas canvas, Art art, PackTheme theme, int height, float cx, float cy, ChromaKind chroma = ChromaKind.None, float t = 0, float alpha = 1f, float baseW = 110) => Draw(canvas, art, ThemeKey(theme), height, cx, cy, chroma, t, alpha, baseW);
        public static RectF Draw(Canvas canvas, Art art, string key, int height, float cx, float cy, ChromaKind chroma = ChromaKind.None, float t = 0, float alpha = 1f, float baseW = 110)
        {
            var s = art.PackArt(key, chroma); if (!s.Valid) return default;
            var (w, h) = Size(art, key, height);
            var dst = RectF.CenteredInt(cx, cy, w, h);
            canvas.BlitRect(s, dst, Rgba.White.WithAlpha((int)(255 * alpha)));
            if (chroma != ChromaKind.None && alpha >= 1f) { ChromaFx.Sheen(canvas, dst, chroma, t, s); ChromaFx.DrawTwinkles(canvas, dst, chroma, t, Math.Max(0.5f, dst.W / baseW)); }
            return dst;
        }
    }

    /// <summary>What a stall sells. Mixed (cards above, packs below) is the original roster's, that only the tests visit.</summary>
    public enum ShopKind { Mixed, Cards, Packs }

    /// <summary>
    /// The two rooms that sell (user, 2026-12-27: apart, one for loose cards and one for packs): the traveller's shop, ten cards as they are, and the house of packs, five of a strategy over five of the ones of
    /// always. The dungeon room behind a warm focus, a title band, a striped awning and two wooden shelves drawn by code (<see cref="ShopStall"/>), each thing with its price as a kit button and, on the edge of the
    /// shelf, the strategy it shares with her deck. Each offer sells once; a bought card flies to the deck, a bought pack rises and opens; everything can be changed for others for a price that climbs. Prices, stock
    /// and rules are the domain's (<see cref="RunState.PickCardStock"/>, <see cref="RunState.PickPackStock"/>).
    /// </summary>
    public sealed class ShopScene : Scene
    {
        // ------------------------------------------------------------------ layout
        public const int SlotW = 184, Gap = 12, RowX = 272, CardRowY = 146, CardRowH = 236, PackRowY = 406, PackRowH = 220, ButtonH = 32, PerShelf = 5;
        public const int StallX = 256, StallW = 1000, AwningY = 98;
        public const float FlyT = 0.55f, PackRiseT = 0.5f, DealT = 0.42f;
        public static readonly IRect ExitButton = new IRect(1102, 672, 150, 44), RerollButton = new IRect(388, 672, 236, 44), DeckCounter = new IRect(24, 16, 196, 36);
        /// <summary>Where El Mercader stands: his feet, left of the stall, over the luck badge.</summary>
        public const int MerchantX = 150, MerchantGround = 636, BubbleMaxW = 200, BubbleLine = 20;
        public static IRect CardRect(int i) => new IRect(RowX + i % PerShelf * (SlotW + Gap), i < PerShelf ? CardRowY : PackRowY, SlotW, CardRowH);
        public static IRect PackRect(int i, ShopKind kind = ShopKind.Mixed) => new IRect(RowX + i % PerShelf * (SlotW + Gap), kind == ShopKind.Packs && i < PerShelf ? CardRowY : PackRowY, SlotW, PackRowH);
        private IRect CardSlot(int i) => CardRect(i);
        private IRect PackSlot(int i) => PackRect(i, kind);
        /// <summary>The first slot of each shelf.</summary>
        private IRect[] Shelves => kind == ShopKind.Cards ? new[] { CardRect(0), CardRect(PerShelf) } : kind == ShopKind.Packs ? new[] { PackSlot(0), PackSlot(PerShelf) } : new[] { CardRect(0), PackSlot(0) };
        /// <summary>The top of the shelf under a row (what is for sale stands on it).</summary>
        public static int ShelfY(IRect row) => row.Bottom - 4;

        private static readonly Rgba Cream = Colors.Cream, Dim = OfferPanel.Dim, Gilt = OfferPanel.Gilt, Short = OfferPanel.Short;

        private readonly RunState run; private readonly ShopKind kind;
        private List<CardDefinition> cards; private List<PackOffer> packs; private List<string> roads = new List<string>();
        private readonly HashSet<int> soldPacks = new HashSet<int>(), soldCards = new HashSet<int>();
        private int purchases, rerolls;
        private CardBonus bonus;
        private ChoiceRecord cardChoice;     // power telemetry: the loose cards on sale
        private readonly OfferPanel panel;
        private readonly IBackdrop backdrop;
        private readonly NpcSheet merchant;
        private readonly MerchantSpeech speech;
        private readonly MerchantPose pose;
        private readonly BurstParticles fx = new BurstParticles(500, 29);
        private (string kind, int i)? hovered; private (float x, float y) mouse;
        private bool exitHovered, rerollHovered; private float dealt = DealT;
        private float time, feedbackTime, counterPulse;
        private string feedbackText = ""; private Rgba feedbackColor = Gilt;
        // a card flying to the deck, a pack rising to be opened
        private int flyingCard = -1, risingPack = -1; private float flyT, riseT;
        /// <summary>The pack that has just been bought and is to be opened (null: none).</summary>
        public PackOffer SelectedPack { get; set; }
        public bool Cleared { get; set; }
        public bool Busy => risingPack >= 0;

        public ShopScene(GameContext game, RunState run) : this(game, run, run.Roster == EnemyRoster.Expanded ? ShopKind.Cards : ShopKind.Mixed) { }
        public ShopScene(GameContext game, RunState run, ShopKind kind) : this(game, run, null, null, kind) { }

        /// <summary>A shop with a given stock (tests and tools); null = the room's own stock.</summary>
        public ShopScene(GameContext game, RunState run, IList<PackOffer> packStock, IList<CardDefinition> cardStock, ShopKind kind = ShopKind.Mixed) : base(game)
        {
            this.run = run; this.kind = kind; panel = new OfferPanel(game); bonus = CardBonus.ForRun(run);
            Stock();
            if (packStock != null) packs = packStock.ToList();
            if (cardStock != null) { cards = cardStock.ToList(); Mark(); }
            if (cards.Count > 0) cardChoice = game.Track(p => p.OfferCards(run, "shop", cards));
            backdrop = Backdrops.ForRoom(Art, run, 41);
            merchant = kind == ShopKind.Packs ? PackSellerSheet.Load(Art) : MerchantSheet.Load(Art);
            var seed = (int)(run.Seed % 100003) * 31 + run.Floor * 7 + (run.CurrentRoomId ?? "").Length;
            speech = new MerchantSpeech(seed, kind == ShopKind.Packs ? PackSellerLines.All : MerchantLines.All); pose = new MerchantPose(seed + 1);
            speech.Say(MerchantCue.Enter);
        }

        public ShopKind Kind => kind;
        public int Rerolls => rerolls;
        public Big RerollPrice => run.RerollPrice(rerolls);

        private void Stock()
        {
            if (kind == ShopKind.Mixed) (cards, packs) = run.PickTraderStock(); else { cards = kind == ShopKind.Cards ? run.PickCardStock(rerolls) : new List<CardDefinition>(); packs = kind == ShopKind.Packs ? run.PickPackStock(rerolls) : new List<PackOffer>(); }
            Mark();
        }
        /// <summary>The strategy each loose card shares with her deck, written once for the whole visit: buying one does not change the words under the others.</summary>
        private void Mark() => roads = cards.Select(run.RoadInCommon).ToList();

        /// <summary>Pay to have everything on sale changed for others, what was sold too (user, 2026-12-27, of Balatro: «la tienda es infinita y tú reroleas y buscas […] lo que quieres»).</summary>
        public bool Reroll()
        {
            if (!CanReroll || Busy || Cleared || SelectedPack != null) return false;
            var price = RerollPrice;
            if (run.Gold < price) { ShowFeedback("Te faltan " + Numbers.FormatGold(price - run.Gold) + " de oro", true); speech.Say(MerchantCue.Poor, null, price - run.Gold); Sound.PlayError(); shakeAt = (RerollButton.X, RerollButton.Y, 0.35f); return false; }
            run.Spend(price); rerolls++; soldCards.Clear(); soldPacks.Clear(); flyingCard = -1; hovered = null; bonus = CardBonus.ForRun(run); Stock();
            if (cards.Count > 0) cardChoice = Game.Track(p => p.OfferCards(run, "shop", cards));
            dealt = 0; Sound.PlayPurchase(); Coins(RerollButton); speech.Say(MerchantCue.Reroll); return true;
        }

        /// <summary>Whether what is on sale can be changed for a price (not in the original roster's shop).</summary>
        public bool CanReroll => kind != ShopKind.Mixed;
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
            else if (e.Type == EventType.KeyDown && !e.Repeat && e.Key == Key.R) Reroll();
        }

        /// <summary>On a phone the first tap only picks the offer up to look at it: what is bought is bought.</summary>
        public override bool Slides(float x, float y) => false;
        public override string TapKey(float x, float y) => Busy ? null : At(x, y) is (string kind, int i) ? kind + ":" + i : null;

        private (string kind, int i)? At(float x, float y)
        {
            for (var i = 0; i < cards.Count; i++) if (CardSlot(i).Contains(x, y)) return ("card", i);
            for (var i = 0; i < packs.Count; i++) if (PackSlot(i).Contains(x, y)) return ("pack", i);
            return null;
        }

        private void UpdateHover(float x, float y)
        {
            mouse = (x, y); var previous = hovered; var was = exitHovered || rerollHovered; exitHovered = ExitButton.Contains(x, y); rerollHovered = CanReroll && RerollButton.Contains(x, y); hovered = At(x, y);
            if (hovered.HasValue && hovered != previous || (exitHovered || rerollHovered) && !was) Sound.PlayNav();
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

        public Big CardPrice(int i) => run.ShopOfferPrice(RunState.CardPrice(cards[i]), purchases);
        public Big PackPrice(int i) => run.ShopOfferPrice(packs[i].Definition.Cost, purchases);

        private void Click(float x, float y)
        {
            if (SelectedPack != null || Cleared || Busy) return;
            if (At(x, y) is (string kind, int i))
            {
                var card = kind == "card"; var slot = card ? CardSlot(i) : PackSlot(i); var price = card ? CardPrice(i) : PackPrice(i);
                if (!PurchaseAllowed(card ? soldCards.Contains(i) : soldPacks.Contains(i), price)) { shakeAt = (slot.X, slot.Y, 0.35f); return; }
                run.Spend(price); purchases++; Sound.PlayPurchase(); Coins(slot); var golden = false; string name;
                if (card)
                {
                    var bought = cards[i]; soldCards.Add(i); run.AddCard(bought); Game.Track(p => p.Pick(cardChoice, bought.Id)); flyingCard = i; flyT = 0;
                    name = bought.Name; golden = bought.Chroma != ChromaKind.None; ShowFeedback(name + ": ya está en tu mazo");
                }
                else
                {
                    soldPacks.Add(i); risingPack = i; riseT = 0; name = packs[i].Name; golden = packs[i].Chroma != ChromaKind.None; ShowFeedback(packs[i].Definition.Theme == PackTheme.Medida ? "Sobre de " + name + ": a ver qué trae" : name + " comprado");
                }
                speech.Say(AllSold ? MerchantCue.SoldOut : golden ? MerchantCue.BuyGolden : card ? MerchantCue.BuyCard : MerchantCue.BuyPack, name);
                return;
            }
            if (CanReroll && RerollButton.Contains(x, y)) { Reroll(); return; }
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
            time += dt; feedbackTime = Math.Max(0f, feedbackTime - dt); counterPulse = Math.Max(0f, counterPulse - dt * 2.2f); dealt = Math.Min(DealT, dealt + dt);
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
        private static string Label(PackOffer offer)
        {
            switch (offer.Definition.Theme)
            {
                case PackTheme.Acero: return "Ataque"; case PackTheme.Escudo: return "Defensa"; case PackTheme.Magia: return "Magia"; case PackTheme.Epico: return "Épico"; case PackTheme.Poderes: return "Poderes"; case PackTheme.Heroe: return "Tu clase";
                default: return "Estrategia";
            }
        }
        /// <summary>Whether her deck is already of the strategy of a pack.</summary>
        private bool Hers(PackOffer offer) => Hers(run, offer);
        public static bool Hers(RunState run, PackOffer offer) => offer.Definition.Theme == PackTheme.Medida && StrategyContent.StrategiesIn(run.Deck).Contains(offer.Strategy);
        public static Rgba Tone(PackOffer offer) => offer.Definition.Theme == PackTheme.Medida && offer.Strategy != "" ? Roads.Color(offer.Strategy) : Themes[offer.Definition.Theme].color;

        /// <summary>What a pack gives, in a sentence.</summary>
        public string PackText(PackOffer offer) => PackText(run, offer);
        public static string PackText(RunState run, PackOffer offer)
        {
            var picks = run.PackPicks(offer.Chroma); var tailored = offer.Definition.Theme == PackTheme.Medida && StrategyContent.StrategyNames.ContainsKey(offer.Strategy);
            if (offer.Definition.Theme == PackTheme.Poderes) return "Abre " + RunState.PackSize + " Poderes y te quedas con " + picks + ".";
            return "Abre " + RunState.PackSize + " cartas " + (tailored ? "de la estrategia «" + StrategyContent.StrategyNames[offer.Strategy] + "»" + ", una de ellas " + (offer.Least >= 4 ? "Épica" : "Rara") + " o mejor," : Themes[offer.Definition.Theme].noun) + " y te quedas con " + picks + ".";
        }

        /// <summary>The slot of a loose card: the card as it is and its price under it.</summary>
        public OfferView CardView(int i)
        {
            var card = cards[i]; var r = CardSlot(i); var v = new OfferView { Rect = r, Title = card.Name, Price = CardPrice(i), BasePrice = RunState.CardPrice(card), Sold = soldCards.Contains(i), Golden = card.Chroma != ChromaKind.None };
            v.Affordable = run.Gold >= v.Price; v.Art = new RectF(r.X + (SlotW - CardWidget.CardW) / 2, r.Y + 2, CardWidget.CardW, CardWidget.CardH); v.Button = new RectF(r.X + 6, r.Bottom - 4 - ButtonH, SlotW - 12, ButtonH);
            if (roads[i] != "") { var w = panel.TagWidth(roads[i], 0); v.Tags.Add((roads[i], Gilt, 0, new RectF((float)Math.Floor(r.CenterX - w / 2f), ShelfY(r) + 3, w, 22))); }
            return v;
        }

        /// <summary>The slot of a pack: its art, its name, what it is of and its price.</summary>
        public OfferView PackView(int i)
        {
            var offer = packs[i]; var def = offer.Definition; var r = PackSlot(i);
            var v = new OfferView { Rect = r, Title = offer.Name, Price = PackPrice(i), BasePrice = def.Cost, Sold = soldPacks.Contains(i), Golden = offer.Chroma != ChromaKind.None }; v.Affordable = run.Gold >= v.Price;
            var (aw, ah) = PackArt.Fit(Art, Roads.PackKey(Art, offer), 160); v.Art = new RectF(r.X + (SlotW - aw) / 2, r.Y + 2, aw, ah);
            v.Button = new RectF(r.X + 6, r.Bottom - 4 - ButtonH, SlotW - 12, ButtonH);
            v.Name = Txt.Place(PixelUi.InkTextWidth(Art, offer.Name, 16, true), Fonts.Bold(16).Height + 2, Anchor.Center, r.CenterX, v.Button.Y - 12);
            var mine = Hers(offer); var word = mine ? "Va con tu mazo" : Label(offer); var w = panel.TagWidth(word, 0); v.Tags.Add((word, mine ? Gilt : Tone(offer), 0, new RectF((float)Math.Floor(r.CenterX - w / 2f), v.Name.Y - 24, w, 24))); v.Plain.Add(PackText(offer));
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
            LuckBadge.Draw(canvas, Game, Anchor.BottomLeft, 16, 714, LuckReport.For(run));
            DrawReroll(canvas);
            if (exitHovered && !Busy) PixelUi.Frame2(canvas, ((RectF)ExitButton).Move(0, -1), new Rgba(220, 200, 160));
            PixelUi.Button(canvas, Art, ExitButton, "Salir", "bronze", Busy ? ButtonState.Off : exitHovered ? ButtonState.Hover : ButtonState.Idle, null, null, time, 0f, 24);
            if (feedbackTime > 0)
            {
                canvas.PushAlpha(Math.Min(1f, feedbackTime / 0.3f));
                var w = PixelUi.InkTextWidth(Art, feedbackText, 16) + 48;
                var box = RectF.CenteredInt(CanReroll ? 863 : 740, 692, w, 40);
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
            if (card) { var s = bonus.For(cards[i]); content = Tooltip.Card(Game, cards[i], s.BonusDamage, s.BonusBlock); } else content = new TooltipContent(ChromaFx.Title(v.Title, packs[i].Chroma, true)) { Accent = Gilt, Lines = { v.Plain[0] } }; if (!card && StrategyPaths.HintOf(packs[i].Strategy) is string hint && hint != "") { content.Lines.Insert(0, hint); if (Hers(packs[i])) content.Lines.Insert(1, "[[singular]]Combina con tu mazo."); }
            if (card && roads[i] != "") content.Lines.Insert(0, "[[singular]]Combina con tu mazo: " + roads[i] + ".");
            if (Device.Touch) content.Lines.Add("[[coin]]" + (v.Affordable ? (card ? "Tócala otra vez para comprarla: " : "Tócalo otra vez para comprarlo: ") + v.Price + " de oro." : "Te faltan " + (v.Price - run.Gold) + " de oro."));
            var below = v.Rect.Y >= PackRowY; var clear = !below ? new RectF(8, PackRowY, Canvas.Width - 16, ExitButton.Y - 8 - PackRowY) : new RectF(8, 60, Canvas.Width - 16, PackRowY - 14 - 60);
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
            PixelUi.InkText(canvas, Art, kind == ShopKind.Packs ? "Casa de Sobres" : "Tienda del Viajero", 30, Anchor.Center, 640, 38, Gilt, true, true);
            PixelUi.Ribbon(canvas, Art, 640, 80, kind == ShopKind.Packs ? "Arriba, sobres por estrategia · abajo, los de siempre" : kind == ShopKind.Cards ? "Cartas sueltas · te llevas justo la que ves" : "Cartas y sobres · cada uno se vende una sola vez", 13);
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
            canvas.Fill(new RectF(StallX + 8, CardRowY - 6, StallW - 16, ShelfY(Shelves[1]) - CardRowY + 6), new Rgba(10, 6, 10, 150));
            var awning = ShopStall.AwningSprite(Art, kind == ShopKind.Packs);
            canvas.Fill(new RectF(StallX + 8, AwningY + awning.H * 2 - 6, StallW - 16, 10), new Rgba(6, 3, 2, 90));
            canvas.BlitRect(awning, new RectF(StallX, AwningY, awning.W * 2, awning.H * 2), Rgba.White);
            var plank = ShopStall.PlankSprite(Art);
            foreach (var row in Shelves)
            {
                var y = ShelfY(row);
                canvas.Fill(new RectF(StallX + 6, y + 20, StallW - 12, 10), new Rgba(6, 3, 2, 110));
                canvas.BlitRect(plank, new RectF(StallX, y, plank.W * 2, plank.H * 2), Rgba.White);
            }
        }

        private float ShakeOf(IRect r) => shakeAt.HasValue && shakeAt.Value.x == r.X && shakeAt.Value.y == r.Y ? (float)Math.Round(Math.Sin(shakeAt.Value.t * 60) * 3 * shakeAt.Value.t / 0.35f) * 2 : 0f;

        private void DrawCard(Canvas canvas, int i)
        {
            var v = CardView(i); var isHovered = hovered == ("card", i) && !Busy && !v.Sold; var dx = ShakeOf(v.Rect); var (dealY, dealA) = Dealing(i); var art = v.Art.Move(dx, dealY); var card = cards[i];
            if (dealA <= 0) return; if (dealA < 1) canvas.PushAlpha(dealA);
            if (v.Tags.Count > 0 && !v.Sold) { Glows.Draw(canvas, Art, art.CenterX, art.CenterY, 120, Glows.Scaled(Gilt, isHovered ? 0.34 : 0.2 + 0.05 * Math.Sin(time * 2.2 + i))); var tag = v.Tags[0]; panel.Tag(canvas, tag.text, tag.color, 0, tag.rect); }
            if (v.Sold) canvas.PushTint(new Rgba(86, 80, 92));
            if (flyingCard != i) CardWidget.DrawAt(canvas, Game, card, art.CenterX, art.CenterY, bonus.For(card), 1f, 0f, isHovered ? v.Affordable ? new Rgba(255, 222, 140) : new Rgba(200, 140, 120) : (Rgba?)null);
            if (v.Sold) canvas.PopTint();
            panel.Price(canvas, v, v.Button.Move(dx, 0), isHovered, Busy, run.Gold, i * 0.7f, "¡Vendida!"); if (dealA < 1) canvas.PopAlpha();
        }

        private void DrawPack(Canvas canvas, int i)
        {
            var v = PackView(i); var offer = packs[i]; var isHovered = hovered == ("pack", i) && !Busy && !v.Sold; var dx = ShakeOf(v.Rect); var (dealY, dealA) = Dealing(i); var art = v.Art.Move(dx, dealY + (isHovered && v.Affordable ? -2 : 0)); var tone = Tone(offer);
            if (dealA <= 0) return; if (dealA < 1) canvas.PushAlpha(dealA);
            if (!v.Sold) Glows.Draw(canvas, Art, art.CenterX, art.CenterY, 96, Glows.Scaled(tone, isHovered ? 0.42 : 0.2));
            if (risingPack != i) PackArt.Draw(canvas, Art, Roads.PackKey(Art, offer), (int)v.Art.H, art.CenterX, art.CenterY, offer.Chroma, Game.Time, v.Sold ? 0.35f : 1f, v.Art.W);
            if (!v.Sold)
            {
                // the foot of the pack darkens so that its name reads over it
                canvas.Fill(new RectF(v.Rect.X + 6 + dx, v.Name.Y - 2, v.Rect.W - 12, v.Name.H + 4), new Rgba(8, 5, 12, 214));
                var tag = v.Tags[0]; panel.Tag(canvas, tag.text, tag.color, 0, tag.rect.Move(dx, 0));
            }
            PixelUi.InkText(canvas, Art, v.Title, 16, Anchor.Center, v.Name.CenterX + dx, v.Name.CenterY - 1, v.Sold ? Dim : v.Golden ? new Rgba(255, 226, 140) : Cream, false, true);
            panel.Price(canvas, v, v.Button.Move(dx, 0), isHovered, Busy, run.Gold, i * 0.7f); if (dealA < 1) canvas.PopAlpha();
        }

        /// <summary>After everything is changed, the new things drop onto the shelves one behind the other: how far each one still is, and how much of it is seen.</summary>
        private (float dy, float alpha) Dealing(int i)
        {
            if (dealt >= DealT) return (0f, 1f); var k = MathX.Clamp01((dealt - i % PerShelf * 0.04f - i / PerShelf * 0.06f) / 0.2f); var e = 1 - (1 - k) * (1 - k);
            return ((float)Math.Round(-26 * (1 - e)), (float)k);
        }

        /// <summary>«Renovar todo», with what it costs now, and why not when it cannot be paid.</summary>
        private void DrawReroll(Canvas canvas)
        {
            if (!CanReroll) return; var price = RerollPrice; var ok = run.Gold >= price && !Busy; var r = ((RectF)RerollButton).Move(ShakeOf(RerollButton), 0);
            if (rerollHovered && ok) PixelUi.Frame2(canvas, r.Move(0, -1), new Rgba(255, 222, 140));
            PixelUi.Button(canvas, Art, r, "", ok ? "gold" : "bronze", !ok ? ButtonState.Off : rerollHovered ? ButtonState.Hover : ButtonState.Idle, null, null, time, 0f, 16);
            var word = "Renovar todo"; var cost = Numbers.FormatGold(price); var w = PixelUi.InkTextWidth(Art, word, 16) + 14 + 20 + PixelUi.InkTextWidth(Art, cost, 16); var x = (float)Math.Floor(r.CenterX - w / 2f); var cy = r.CenterY - 1; var ink = ok ? Cream : new Rgba(196, 190, 184);
            var said = PixelUi.InkText(canvas, Art, word, 16, Anchor.MidLeft, x, cy, ink); var coin = Art.Icon("coin"); if (coin.Valid) canvas.BlitRect(coin, new RectF(said.Right + 12, (float)Math.Floor(cy) - coin.H / 2f, coin.W, coin.H), ok ? Rgba.White : new Rgba(150, 150, 150));
            PixelUi.InkText(canvas, Art, cost, 16, Anchor.MidLeft, said.Right + 32, cy, ok ? Gilt : Short);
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
                Glows.Draw(canvas, Art, x, y, 120 + 60 * u, Glows.Scaled(Tone(packs[risingPack]), 0.35 + 0.35 * u));
                PackArt.Draw(canvas, Art, Roads.PackKey(Art, packs[risingPack]), h, x, y, packs[risingPack].Chroma, Game.Time, 1f, v.Art.W);
            }
        }
    }

    /// <summary>
    /// The stall of the shop, drawn by code in native pixels (shown ×2, docs/art-style.md): a crimson and bone striped awning
    /// on a wooden rod with a scalloped, gold-hemmed edge, and
    /// oak shelves with a lit top face, grain, nails and iron brackets. Light from the upper left, Bayer dither, one ink outline.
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

        private static readonly Rgba[] Teal = { new Rgba(8, 40, 46), new Rgba(16, 74, 80), new Rgba(28, 110, 112), new Rgba(48, 150, 144), new Rgba(96, 194, 178) };
        /// <summary>Crimson over the traveller's stall, teal over the house of packs.</summary>
        public static Sprite AwningSprite(Art art, bool packs = false) => new Sprite(packs ? art.Procedural("shop_awning_packs", AwningW, AwningH, () => Awning(Teal)) : art.Procedural("shop_awning", AwningW, AwningH, () => Awning()));
        public static Sprite PlankSprite(Art art) => PlankSprite(art, PlankW);
        /// <summary>The same shelf in another width (native pixels).</summary>
        public static Sprite PlankSprite(Art art, int width) => new Sprite(art.Procedural(width == PlankW ? "shop_plank" : "plank_" + width, width, PlankH, () => Plank(width)));

        private static bool InCloth(int x, int y)
        {
            if (x < 0 || x >= AwningW || y < 4 || y >= AwningH) return false;
            if (y < 14) return true;
            var cx = (x / Stripe) * Stripe + Stripe / 2f - 0.5f; var dx = x - cx; var dy = y - 13.5f;
            return dx * dx + dy * dy <= 7.6f * 7.6f;
        }

        /// <summary>The awning: rod (rows 0–3) and striped cloth with scallops (rows 4–21).</summary>
        public static Rgba[] Awning(Rgba[] cloth = null)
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
                    var s = x / Stripe; var sx = x % Stripe; var ramp = s % 2 == 0 ? cloth ?? Crimson : Bone;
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

        private static bool Bracket(int x, int y, int wide)
        {
            if (y < 10) return false;
            foreach (var bx in new[] { 22, wide - 30 })
            {
                var lx = x - bx; if (lx < 0 || lx >= 8) continue;
                return lx < 8 - (y - 10) * 2;
            }
            return false;
        }

        /// <summary>A shelf: lit top face, grained front, nails, iron brackets under it.</summary>
        public static Rgba[] Plank(int wide = PlankW)
        {
            var px = new Rgba[wide * PlankH];
            for (var y = 0; y < PlankH; y++)
                for (var x = 0; x < wide; x++)
                {
                    var i = y * wide + x;
                    if (y >= 10) { if (Bracket(x, y, wide)) px[i] = Bracket(x, y - 1, wide) && Bracket(x - 1, y, wide) && Bracket(x + 1, y, wide) ? Iron[(x + y) % 3 == 0 ? 2 : 1] : Ink; continue; }
                    if (y == 0 || y == 9 || x == 0 || x == wide - 1) { px[i] = Ink; continue; }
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
    }
}
