using System;
using System.Collections.Generic;
using System.Linq;
using LastWish.Domain;

namespace LastWish.Presentation
{
    /// <summary>One thing for sale: what it shows and where (tests: everything fits).</summary>
    public sealed class OfferView
    {
        public IRect Rect; public RectF Art, Name, Button; public string Title; public List<(string text, Rgba color, int gem, RectF rect)> Tags = new List<(string, Rgba, int, RectF)>();
        public List<RichLine> Lines = new List<RichLine>(); public List<string> Plain = new List<string>(); public RectF Text;
        public Big Price, BasePrice; public bool Sold, Affordable, Golden;
    }

    /// <summary>
    /// How the things for sale are drawn in the two rooms that sell (<see cref="ShopScene"/>, <see cref="RelicShowcase"/>): the price as a button of the kit, the tags, the frame of the
    /// golden ones, and the iron card of a relic: a lit niche with its velvet cushion, name, rarity and rule text.
    /// </summary>
    public sealed class OfferPanel
    {
        public const int Inset = 14, Niche = 76, NicheH = 88, ButtonH = 36, DescTop = 113, DescLine = 20;
        public static readonly Rgba Ink = Colors.Ink, Cream = Colors.Cream, Dim = new Rgba(186, 176, 160), Gilt = new Rgba(255, 214, 120), Short = new Rgba(255, 140, 118);

        private readonly GameContext game;
        private Art Art => game.Art;
        public OfferPanel(GameContext game) { this.game = game; }

        /// <summary>"Dorada ×2" / "Diamante ×3": short enough to share a row with the rarity tag.</summary>
        public static string ChromaTag(ChromaKind chroma) => ChromaFx.Style(chroma).Name + " ×" + ((int)chroma + 1);

        /// <summary>The card of a relic for sale: niche, name, tags, price button and rule text.</summary>
        public OfferView Relic(RelicOffer offer, IRect r, Big price, Big basePrice, Big gold, bool sold)
        {
            var def = offer.Definition; var v = new OfferView { Rect = r, Title = def.Name, Price = price, BasePrice = basePrice, Sold = sold, Golden = offer.Chroma != ChromaKind.None, Affordable = gold >= price };
            v.Art = new RectF(r.X + Inset, r.Y + Inset, Niche, NicheH);
            var rx = r.X + Inset + Niche + 12; var rw = r.Right - Inset - rx;
            v.Name = Txt.Place(PixelUi.InkTextWidth(Art, def.Name, 16, true), game.Fonts.Bold(16).Height + 2, Anchor.MidLeft, rx, r.Y + Inset + 10);
            var rarity = Math.Max(1, Math.Min(5, def.Rarity)); var tags = new List<(string, Rgba, int)> { (RunContent.RarityLabel(rarity), CardWidget.RarityColor(rarity), rarity) };
            if (offer.Chroma != ChromaKind.None) tags.Add((ChromaTag(offer.Chroma), ChromaFx.Style(offer.Chroma).Main, 0));
            float x = rx; foreach (var (text, color, gem) in tags) { var w = TagWidth(text, gem); v.Tags.Add((text, color, gem, new RectF(x, r.Y + Inset + 24, w, 24))); x += w + 6; }
            v.Button = new RectF(rx, r.Y + Inset + NicheH - ButtonH, rw, ButtonH);
            v.Text = new RectF(r.X + Inset + 2, r.Y + DescTop - 6, r.W - 2 * Inset - 4, r.Bottom - 8 - (r.Y + DescTop - 6));
            if (game.Data != null) v.Lines = RichText.Lines(game.Data.Glossary, def.Description, game.Fonts.Get(13), (int)v.Text.W, Cream).ToList(); else v.Plain = TextFit.Wrap(game.Fonts.Get(13), def.Description, (int)v.Text.W);
            return v;
        }

        public int TagWidth(string text, int gem) => PixelUi.InkTextWidth(Art, text, 13) + 16 + (gem > 0 ? 12 : 0);

        /// <summary>What the price button says: "150 oro" in the chunky face (+ "faltan N" when short of gold), shrinking so it never leaves the button; the undiscounted price, struck
        /// through, when a relic lowered it.</summary>
        public (string label, int size, string shortBy, string was, int width) PriceLine(Big price, Big basePrice, Big gold, float room)
        {
            string Num(Big n) => Numbers.FormatGold(n);
            var shortBy = gold >= price ? null : "faltan " + Num(price - gold); var was = price < basePrice ? Num(basePrice) : null;
            foreach (var (label, size, extra, old) in new[] { (Num(price) + " oro", 20, shortBy, was), (Num(price), 20, shortBy, was), (Num(price), 16, shortBy, was), (Num(price), 20, shortBy, (string)null), (Num(price), 16, shortBy, (string)null), (Num(price), 16, (string)null, (string)null) })
            {
                var text = price == 0 ? "¡Gratis!" : label;
                var w = (price == 0 ? 0 : 32) + PixelUi.InkTextWidth(Art, text, size) + (extra != null ? 8 + PixelUi.InkTextWidth(Art, extra, 13) : 0) + (old != null ? PixelUi.InkTextWidth(Art, old, 13) + 8 : 0);
                if (w <= room) return (text, size, extra, old, w);
            }
            var cut = TextFit.Fit(game.Fonts.Get(16), Num(price), (int)room - 34); return (cut, 16, null, null, 32 + PixelUi.InkTextWidth(Art, cut, 16));
        }

        // ------------------------------------------------------------------ drawing
        /// <summary>The iron card everything for sale rests on; returns it where it is drawn (it lifts under the mouse, it shakes at a refusal).</summary>
        public RectF Plate(Canvas canvas, OfferView v, ChromaKind chroma, bool hovered, float shake)
        {
            var ok = !v.Sold && v.Affordable; var r = ((RectF)v.Rect).Move(shake, hovered && ok ? -2 : 0);
            if (chroma != ChromaKind.None && !v.Sold) ChromaFx.DrawHalo(canvas, Art, r.CenterX, r.CenterY, r.W, r.H, chroma, game.Time, false, 8);
            if (hovered) PixelUi.Frame2(canvas, r, ok ? new Rgba(255, 222, 140) : new Rgba(200, 140, 120));
            PixelUi.Panel(canvas, Art, r); canvas.Fill(r.Inflate(-16, -16), hovered && ok ? new Rgba(120, 80, 30, 46) : new Rgba(60, 40, 20, 26));
            return r;
        }

        public void Gilded(Canvas canvas, RectF r, ChromaKind chroma, float phase)
        {
            if (chroma == ChromaKind.None) return;
            var st = ChromaFx.Style(chroma); PixelUi.Frame2(canvas, r.Inflate(-8, -8), Glows.Scaled(st.Main, 0.75 + 0.3 * (0.5 + 0.5 * Math.Sin(game.Time * 2.2)))); FrameTwinkles(canvas, r, st.Bright, game.Time + phase);
        }

        public void Tag(Canvas canvas, string text, Rgba color, int gem, RectF t)
        {
            PixelUi.PixelBox(canvas, t, Glows.Scaled(color, 0.2).WithAlpha(235), Glows.Scaled(color, 0.82), Glows.Scaled(color, 0.34).WithAlpha(235));
            var x = t.X + 8; if (gem > 0) { Gem(canvas, x + 3, t.CenterY, color); x += 12; }
            PixelUi.InkText(canvas, Art, text, 13, Anchor.MidLeft, x, t.CenterY - 1, Glows.Scaled(color, 1.32));
        }

        /// <summary>The price is the button; sold, a ribbon says so in its place.</summary>
        public void Price(Canvas canvas, OfferView v, RectF b, bool hovered, bool busy, Big gold, float phase, string sold = "¡Vendido!")
        {
            if (v.Sold) { PixelUi.Ribbon(canvas, Art, b.CenterX, b.CenterY, sold, 16); return; }
            var state = !v.Affordable || busy ? ButtonState.Off : hovered ? ButtonState.Hover : ButtonState.Idle;
            PixelUi.Button(canvas, Art, b, "", v.Golden ? "gold" : "bronze", state, null, null, game.Time + phase);
            var shown = b.Move(0, state == ButtonState.Hover ? -1 : 0); var (label, size, shortBy, was, width) = PriceLine(v.Price, v.BasePrice, gold, b.W - 20);
            var x = (float)Math.Floor(shown.CenterX - width / 2f); var cy = shown.CenterY - 1;
            if (was != null) { var wr = PixelUi.InkText(canvas, Art, was, 13, Anchor.MidLeft, x, cy, new Rgba(170, 150, 130)); canvas.Fill(new RectF(wr.X + 2, (float)Math.Floor(wr.CenterY), wr.W - 4, 2), Short); x = wr.Right + 8; }
            var coin = Art.Icon("coin");
            if (coin.Valid && v.Price > 0) { canvas.BlitRect(coin, new RectF(x, (float)Math.Floor(cy) - coin.H, coin.W * 2, coin.H * 2), state == ButtonState.Off ? new Rgba(150, 150, 150) : Rgba.White); x += 32; }
            var pr = PixelUi.InkText(canvas, Art, label, size, Anchor.MidLeft, x, cy, state == ButtonState.Off ? new Rgba(196, 190, 184) : Cream);
            if (shortBy != null) PixelUi.InkText(canvas, Art, shortBy, 13, Anchor.MidLeft, pr.Right + 8, cy, Short);
        }

        public void DrawRelic(Canvas canvas, OfferView v, RelicOffer offer, bool hovered, bool busy, bool away, float shake, Big gold, float time, float phase)
        {
            var r = Plate(canvas, v, offer.Chroma, hovered, shake); var (dx, dy) = (r.X - v.Rect.X, r.Y - v.Rect.Y); RectF M(RectF q) => q.Move(dx, dy);
            DrawNiche(canvas, M(v.Art), offer, v.Sold || away, time);
            PixelUi.InkText(canvas, Art, v.Title, 16, Anchor.MidLeft, M(v.Name).X, M(v.Name).CenterY - 1, v.Sold ? Dim : v.Golden ? new Rgba(255, 226, 140) : Cream, false, true);
            foreach (var (text, color, gem, rect) in v.Tags) Tag(canvas, text, color, gem, M(rect));
            for (var x = (int)(r.X + Inset); x < r.Right - Inset - 1; x += 4) canvas.Fill(new RectF(x, (float)Math.Floor((r.Y + DescTop - 9) / 2) * 2, 2, 2), new Rgba(110, 88, 60));
            var y = M(v.Text).Y;
            foreach (var line in v.Lines) { line.Draw(canvas, M(v.Text).X, y, v.Sold ? 0.45f : 1f); y += DescLine; }
            foreach (var line in v.Plain) { game.Fonts.Get(13).Draw(canvas, line, M(v.Text).X, y, v.Sold ? Dim : Cream); y += DescLine; }
            if (v.Sold) canvas.Fill(r.Inflate(-8, -8), new Rgba(8, 6, 12, 120)); else Gilded(canvas, r, offer.Chroma, phase);
            Price(canvas, v, M(v.Button), hovered, busy, gold, phase * 0.5f, "¡Vendida!");
        }

        /// <summary>The lit niche of a relic: dark box, rarity-coloured light, a velvet cushion, the relic bobbing on it.</summary>
        private void DrawNiche(Canvas canvas, RectF n, RelicOffer offer, bool empty, float time)
        {
            var rc = CardWidget.RarityColor(Math.Max(1, Math.Min(5, offer.Definition.Rarity)));
            PixelUi.PixelBox(canvas, n, new Rgba(14, 10, 18), Ink, new Rgba(34, 26, 40)); canvas.PushClip(n.Inflate(-4, -4));
            Glows.Draw(canvas, Art, n.CenterX, n.CenterY + 4, 46, Glows.Scaled(rc, empty ? 0.12 : 0.38 + 0.08 * Math.Sin(time * 2.0))); canvas.PopClip();
            var cushion = ShopStall.CushionSprite(Art);
            canvas.BlitRect(cushion, new RectF((float)Math.Floor(n.CenterX - cushion.W), n.Bottom - 6 - cushion.H * 2, cushion.W * 2, cushion.H * 2), empty ? new Rgba(120, 120, 120) : Rgba.White);
            if (empty) return;
            RelicViewer.DrawRelicIcon(canvas, Art, offer.Definition.Name, 64, n.CenterX, n.CenterY - 6 + (float)Math.Round(Math.Sin(time * 1.8 + n.Y * 0.01) * 1.2) * 2, 1f, offer.Chroma);
            if (offer.Chroma != ChromaKind.None) ChromaFx.Sheen(canvas, n.Inflate(-4, -4), offer.Chroma, game.Time);
        }

        private static readonly (float u, float v, float ph)[] FrameStars = { (0f, 0f, 0f), (1f, 0.3f, 1.7f), (0.32f, 1f, 3.1f), (0f, 0.72f, 4.4f), (0.74f, 0f, 2.3f), (1f, 1f, 5.2f) };

        /// <summary>Four-point stars that come and go on the frame of golden offers (never over the text).</summary>
        private static void FrameTwinkles(Canvas canvas, RectF r, Rgba color, float t)
        {
            foreach (var (u, v, ph) in FrameStars)
            {
                var k = Math.Sin(t * 2.4 + ph); if (k < 0.2) continue;
                var arm = 2 * (1 + (int)(k * 2.5));
                var cx = (float)Math.Floor((r.X + 1 + (r.W - 4) * u) / 2) * 2; var cy = (float)Math.Floor((r.Y + 1 + (r.H - 4) * v) / 2) * 2;
                canvas.Fill(new RectF(cx - arm, cy, 2 * arm + 2, 2), color); canvas.Fill(new RectF(cx, cy - arm, 2, 2 * arm + 2), color);
                canvas.Fill(new RectF(cx, cy, 2, 2), Rgba.White);
            }
        }

        private static void Gem(Canvas canvas, float cx, float cy, Rgba c)
        {
            float x = (float)Math.Floor(cx / 2) * 2 - 4, y = (float)Math.Floor(cy / 2) * 2 - 4;
            canvas.Fill(new RectF(x + 2, y, 4, 8), Ink); canvas.Fill(new RectF(x, y + 2, 8, 4), Ink);
            canvas.Fill(new RectF(x + 2, y + 2, 4, 4), c); canvas.Fill(new RectF(x + 2, y + 2, 2, 2), Glows.Scaled(c, 1.5));
        }
    }
}
