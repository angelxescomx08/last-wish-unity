using System;
using System.Collections.Generic;
using System.Linq;
using LastWish.Domain;

namespace LastWish.Presentation
{
    /// <summary>What the overlays that only have something to tell share: a panel over whatever is open, one button and any key; a tap that was already on its way does not throw it away unread.</summary>
    public abstract class NewsOverlay : IOverlay
    {
        protected static readonly Rgba Body = new Rgba(232, 224, 208), Gold = new Rgba(255, 214, 110);
        protected readonly GameContext Game; protected float T; private (float x, float y) mouse = (-1, -1); private bool pressed;
        public bool Dismissed { get; private set; }
        protected NewsOverlay(GameContext game) { Game = game; }
        public abstract RectF Panel { get; }
        public RectF Button => new RectF(640 - 120, Panel.Bottom - 66, 240, 44);
        public abstract string Title { get; }
        protected abstract void Inside(Canvas canvas);

        public void HandleEvent(in InputEvent e)
        {
            if (e.Type == EventType.MouseMove || e.Type == EventType.MouseDown) mouse = e.Pos; if (e.IsLeftUp) pressed = false;
            if (e.Type == EventType.KeyDown && !e.Repeat && (e.Key == Key.Escape || e.IsConfirmKey)) Dismissed = true;
            if (e.IsLeftDown) { pressed = true; if (T > 0.35f || Button.Contains(e.Pos)) Dismissed = true; }
        }
        public void Update(float dt) => T += Math.Max(0f, Math.Min(dt, 0.1f));
        public void Draw(Canvas canvas)
        {
            var art = Game.Art; var a = Math.Min(1f, T / 0.16f); var p = Panel;
            canvas.Fill(new RectF(0, 0, Canvas.Width, Canvas.Height), new Rgba(5, 6, 14, (int)(205 * a))); PixelUi.Panel(canvas, art, p); canvas.Fill(p.Inflate(-16, -16), new Rgba(14, 10, 18, 170));
            PixelUi.InkText(canvas, art, Title, 24, Anchor.Center, p.CenterX, p.Y + 44, Gold, true, true); Inside(canvas);
            PixelUi.Button(canvas, art, Button, "Seguir", "gold", PixelUi.StateOf(Button, mouse, pressed), null, "Enter", T, 0f, 18);
        }
        /// <summary>Centred lines of rule text from <paramref name="y"/> down; returns where they end.</summary>
        protected float Say(Canvas canvas, string text, float y, int size, Rgba color, float width)
        {
            var font = Game.Fonts.Get(size); foreach (var line in RichText.Lines(Game.Data.Glossary, text, font, (int)width, color, true)) { line.Draw(canvas, Panel.CenterX - line.Width / 2f, y); y += font.LineSize + 3; }
            return y;
        }
    }

    /// <summary>Relics that have come by themselves (Suscripción Mensual, Espada Colgante, Compostera…): they are shown, all at once, with what brought them.</summary>
    public sealed class RelicGiftOverlay : NewsOverlay
    {
        public const int Most = 4;
        public IReadOnlyList<RelicGift> Gifts { get; }
        private readonly List<RelicOffer> offers; private readonly List<RelicCardView> cards; private readonly float height;
        public RelicGiftOverlay(GameContext game, IEnumerable<RelicGift> gifts) : base(game)
        {
            Gifts = gifts.Take(Most).ToList(); offers = Gifts.Select(g => new RelicOffer(g.Relic.Definition, g.Relic.Chroma)).ToList();
            height = RelicCards.Height(RelicCards.Lines(game, offers)); cards = RelicCards.Build(game, offers, Panel.Y + 104);
        }
        public override RectF Panel { get { var w = Math.Max(560, offers.Count * RelicCards.CardWidth(offers.Count) + (offers.Count - 1) * RelicCards.CardGap(offers.Count) + 72); var h = height + 190; return new RectF(640 - w / 2f, (float)Math.Floor((720 - h) / 2), w, h); } }
        public override string Title => Gifts.Count == 1 ? "¡Una reliquia más!" : "¡" + Gifts.Count + " reliquias más!";
        /// <summary>«De tu Suscripción Mensual y tu Espada Colgante».</summary>
        public string From { get { var from = Gifts.Select(g => g.From).Distinct().ToList(); return "Gracias a: " + string.Join(", ", from); } }
        protected override void Inside(Canvas canvas)
        {
            Say(canvas, From, Panel.Y + 68, 16, Body, Panel.W - 60);
            for (var i = 0; i < cards.Count; i++)
            {
                var k = Math.Min(1f, Math.Max(0f, (T - 0.08f - i * 0.09f) / 0.22f)); k = 1 - (1 - k) * (1 - k); if (k <= 0) continue;
                Glows.Draw(canvas, Game.Art, cards[i].Rect.CenterX, cards[i].Niche.CenterY, 130 * k, Glows.Scaled(CardWidget.RarityColor(offers[i].Definition.Rarity), 0.4 * k));
                RelicCards.Draw(canvas, Game, cards[i], offers[i], new RelicCardLook { Alpha = k, Dy = (float)Math.Round((1 - k) * 28), Time = T, WithRelic = true });
            }
        }
    }

    /// <summary>
    /// The third relic of a family: she becomes something else (user, 2026-12-27: «busca también transformaciones»). Her figure lights up in the middle with the relics that did it around her,
    /// and what the form does is said in full; afterwards it is a badge in every fight.
    /// </summary>
    public sealed class NewFormOverlay : NewsOverlay
    {
        private static readonly Dictionary<string, Rgba> Lights = new Dictionary<string, Rgba> {
            ["cat"] = new Rgba(150, 120, 200), ["angel"] = new Rgba(255, 236, 170), ["demon"] = new Rgba(230, 50, 50), ["book"] = new Rgba(110, 170, 255), ["ninja"] = new Rgba(255, 140, 50), ["robot"] = new Rgba(120, 210, 220), ["pirate"] = new Rgba(255, 200, 80), ["glutton"] = new Rgba(255, 150, 180) };
        public static Rgba LightOf(string family) => Lights.TryGetValue(family, out var c) ? c : Rgba.White;
        public RelicFamily Family { get; }
        private readonly string hero; private readonly List<OwnedRelic> pieces;
        public NewFormOverlay(GameContext game, RunState run, RelicFamily family) : base(game) { Family = family; hero = run.Hero.Name; pieces = run.OwnedRelics.Where(r => family.Tags.Contains(r.Definition.Tag)).Take(5).ToList(); }
        public override RectF Panel => new RectF(300, 70, 680, 560);
        public override string Title => "¡Te transformas!";
        protected override void Inside(Canvas canvas)
        {
            var art = Game.Art; var p = Panel; var light = LightOf(Family.Id); var on = Math.Min(1f, Math.Max(0f, (T - 0.3f) / 0.4f)); float cx = p.CenterX, ground = p.Y + 330, mid = ground - 92;
            // rays that turn behind her, in blocks
            for (var ray = 0; ray < 12; ray++)
            {
                var angle = ray * Math.PI / 6 + T * 0.35; for (var d = 5; d < 17; d++) { var fade = on * (1 - d / 17.0) * (ray % 2 == 0 ? 0.55 : 0.3); if (fade > 0.02) canvas.Fill(new RectF((float)Math.Floor((cx + Math.Cos(angle) * d * 12) / 4) * 4 - 4, (float)Math.Floor((mid + Math.Sin(angle) * d * 12) / 4) * 4 - 4, 8, 8), Glows.Scaled(light, fade), Blend.Add); }
            }
            Glows.Draw(canvas, art, cx, mid, 90 + 90 * on, Glows.Scaled(light, 0.25 + (0.45 + 0.1 * Math.Sin(T * 3)) * on));
            var flash = Math.Max(0f, 1 - Math.Abs(T - 0.32f) / 0.16f); Looks.Hero(canvas, art, hero, 192, T, cx, ground, shadow: true);
            if (flash > 0) Glows.Draw(canvas, art, cx, mid, 220, Glows.Scaled(Rgba.White, 0.9 * flash));
            for (var i = 0; i < pieces.Count; i++)   // the relics that did it, round her
            {
                var k = Math.Min(1f, T / 0.3f); var angle = -Math.PI / 2 + (i - (pieces.Count - 1) / 2.0) * 0.72; float x = (float)Math.Floor(cx + Math.Cos(angle) * 210 * k), y = (float)Math.Floor(mid + 26 + Math.Sin(angle) * 128 * k + Math.Sin(T * 2 + i) * 3);
                Glows.Draw(canvas, art, x, y, 40, Glows.Scaled(light, 0.4)); RelicCards.Icon(canvas, Game, pieces[i].Definition, pieces[i].Chroma, x, y, 64);
            }
            PixelUi.InkText(canvas, art, Family.Form, 28, Anchor.Center, cx, p.Y + 372, Glows.Scaled(light, 1.15), true, true);
            var end = Say(canvas, Family.Text, p.Y + 400, 16, Body, p.W - 110); Say(canvas, "Mientras tengas 3 reliquias de " + Family.Name + ".", end + 4, 13, Colors.TextSecondary, p.W - 110);
        }
    }
}
