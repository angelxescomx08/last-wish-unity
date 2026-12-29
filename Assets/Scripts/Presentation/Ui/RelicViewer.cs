using System;
using System.Collections.Generic;
using System.Linq;
using LastWish.Domain;

namespace LastWish.Presentation
{
    /// <summary>What the sheet of a relic says and where, so that it can be checked that every one fits (tests).</summary>
    public sealed class RelicSheet
    {
        public string Name; public int NameSize; public List<string> NameLines = new List<string>(); public List<(string text, Rgba color, int gem)> Tags = new List<(string, Rgba, int)>();
        public List<RichLine> Lines = new List<RichLine>(); public float Zoom = 1f, TextY, TextH; public bool Whole = true;
        public string State = ""; public Rgba StateInk; public TooltipContent Content; public List<(string title, Rgba color, List<string> lines)> Terms = new List<(string, Rgba, List<string>)>();
        public CardDefinition Card; public float CardScale; public RectF Extra;
    }

    /// <summary>
    /// Her relics in a glass case (user, 2026-12-28: «el tema de mostrar las reliquias que se ve un poquito más bonito»): four oak shelves with every relic standing on them, lit in the
    /// colour of its rarity, and beside it the sheet of the one she is looking at, large: its picture, what it is, what it does and the terms it names. A finger or the pointer on
    /// one shows it; the arrows walk along the shelves.
    /// </summary>
    public sealed class RelicViewer : CollectionViewer<RelicSlot>
    {
        private const int PerShelf = 6, ShelfDrop = 30;
        public static readonly IRect Sheet = new IRect(824, 112, 380, 552);
        private static readonly Rgba Dim = new Rgba(196, 184, 164), Gilt = new Rgba(255, 222, 140);
        protected override int TileWidth => 117;
        protected override int TileHeight => 134;
        public override string HintText => Device.Say("Pasa el cursor por una para verla", "Toca una para verla");
        protected override string CountText => Items.Count.ToString();
        protected override string EmptyText => "Aún no tienes reliquias";
        protected override bool Tips => false;
        private float seen; private readonly Dictionary<int, RelicSheet> sheets = new Dictionary<int, RelicSheet>();
        /// <summary>The one on the sheet.</summary>
        public int Selected { get; private set; }

        public RelicViewer(GameContext game, IEnumerable<OwnedRelic> relics) : this(game, relics.Select(r => new RelicSlot(new[] { r }))) { }
        /// <summary>The run's relic list (<see cref="RunState.RelicSlots"/>): fused relics share one place.</summary>
        public RelicViewer(GameContext game, IEnumerable<RelicSlot> slots, int selected = 0) : base(game, "Tus reliquias", slots, "reliquias")
        {
            Viewport = new IRect(80, 118, 702, 536); Track = new IRect(794, 118, 14, 536); Recount(); Look(Math.Max(0, Math.Min(Items.Count - 1, selected)), false);
        }

        private void Look(int i, bool sound = true)
        {
            if (i < 0 || i >= Items.Count) return; var top = i / PerShelf * TileHeight;
            if (top < ScrollY) ScrollTo(top); else if (top + TileHeight > ScrollY + Viewport.H) ScrollTo(top + TileHeight - Viewport.H);
            if (i == Selected) return; Selected = i; seen = 0; if (sound) Game.Sound?.PlayNav();
        }

        public override void HandleEvent(in InputEvent e)
        {
            if (e.Type == EventType.KeyDown)
                switch (e.Key)
                {
                    case Key.Left: Look(Selected - 1); return;
                    case Key.Right: Look(Selected + 1); return;
                    case Key.Up: Look(Selected - PerShelf); return;
                    case Key.Down: Look(Selected + PerShelf < Items.Count ? Selected + PerShelf : Selected / PerShelf < (Items.Count - 1) / PerShelf ? Items.Count - 1 : Selected); return;
                }
            base.HandleEvent(e);
            if (e.Type == EventType.MouseMove || e.IsLeftDown) { var i = IndexAt(e.X, e.Y); if (i >= 0 && i != Selected) { Selected = i; seen = 0; Game.Sound?.PlayNav(); } }
        }

        public override void Update(float dt) { base.Update(dt); seen += Math.Max(0f, Math.Min(dt, 0.1f)); }

        // ------------------------------------------------------------------ the case
        protected override void DrawBehind(Canvas canvas)
        {
            var art = Game.Art; RectF v = Viewport; var frame = v.Inflate(16, 16);
            // an oak frame with a gilt edge, and the dark velvet of its back
            canvas.Fill(frame, new Rgba(7, 5, 12)); canvas.Fill(frame.Inflate(-4, -4), new Rgba(104, 66, 36)); canvas.Fill(new RectF(frame.X + 2, frame.Y + 2, frame.W - 4, 2), new Rgba(178, 128, 76)); canvas.Fill(v.Inflate(4, 4), new Rgba(150, 104, 40)); canvas.Fill(v, new Rgba(22, 13, 26));
            canvas.PushClip(v);
            for (var x = v.X; x < v.Right; x += 26) canvas.Fill(new RectF(x, v.Y, 2, v.H), new Rgba(30, 18, 34));
            var plank = ShopStall.PlankSprite(art, Viewport.W / 2); var rows = Math.Max((Items.Count + PerShelf - 1) / PerShelf, Viewport.H / TileHeight);
            for (var r = 0; r < rows; r++)
            {
                var top = Viewport.Y + r * TileHeight - ScrollY; if (top + TileHeight <= Viewport.Y || top >= Viewport.Bottom) continue; var y = top + TileHeight - ShelfDrop;
                for (var k = 0; k < 4; k++) canvas.Fill(new RectF(v.X, top + k * 5, v.W, 5), new Rgba(4, 2, 6, 120 - k * 28));   // the shelf above keeps the light from it
                foreach (var u in new[] { 0.25f, 0.75f }) Glows.Draw(canvas, art, v.X + v.W * u, y - 6, 190, new Rgba(40, 24, 14));
                canvas.BlitRect(plank, new RectF(v.X, y, plank.W * 2, plank.H * 2), Rgba.White);
            }
            canvas.PopClip();
        }

        protected override void DrawItem(Canvas canvas, RelicSlot slot, IRect rect, int index)
        {
            var art = Game.Art; var chosen = index == Selected; var cx = rect.CenterX; var floor = rect.Bottom - ShelfDrop + 6; var light = slot.Chroma != ChromaKind.None ? ChromaFx.Style(slot.Chroma).Main : CardWidget.RarityColor(slot.Rarity); var on = slot.Active;
            var time = Game.Time; var breath = 0.5 + 0.5 * Math.Sin(time * 1.9 + index * 1.3);
            if (on) Glows.Draw(canvas, art, cx, floor - 34, chosen ? 74 : 58, Glows.Scaled(light, chosen ? 0.62 + 0.1 * breath : 0.26 + 0.07 * breath));
            for (var k = 0; k < 3; k++) { var w = 60 - k * 16; canvas.Fill(new RectF(cx - w / 2, floor - 4 + k * 2, w, 2), on ? Glows.Scaled(light, 0.2 + k * 0.1).WithAlpha(170) : new Rgba(6, 4, 8, 120)); }
            var lift = chosen ? 8 + (int)Math.Round(breath * 1.6) * 2 : 0;
            if (chosen)
            {
                PixelUi.Frame2(canvas, new RectF(rect.X + 14, rect.Y + 18, rect.W - 28, rect.H - ShelfDrop - 20), Glows.Scaled(Gilt, 0.82 + 0.2 * breath)); RelicCards.Chevron(canvas, cx, rect.Y + 14 + (float)Math.Round(Math.Sin(time * 4) * 1.2) * 2);
            }
            var n = Math.Min(3, slot.Parts.Count); if (!on) canvas.PushTint(new Rgba(112, 104, 122));
            for (var k = 0; k < n; k++) { var size = n == 1 ? 64 : 48; DrawRelicIcon(canvas, art, slot.Parts[k].Definition.Name, size, cx + (n == 1 ? 0 : (k - (n - 1) / 2f) * 24), floor - size / 2 - lift - (n > 1 && k % 2 == 1 ? 10 : 0), 1f, slot.Parts[k].Chroma); }
            if (!on) canvas.PopTint();
            if (slot.Chroma != ChromaKind.None && on) RelicCards.FrameTwinkles(canvas, new RectF(cx - 34, floor - 66 - lift, 68, 62), ChromaFx.Style(slot.Chroma).Bright, time + index * 1.3f);
            RelicCards.Gem(canvas, cx, rect.Bottom - ShelfDrop + 14, on ? CardWidget.RarityColor(slot.Rarity) : new Rgba(96, 90, 100));   // its rarity, set in the wood
        }

        // ------------------------------------------------------------------ the sheet
        private const int NicheH = 124, Inset = 18;
        /// <summary>The sheet of one of them: as large as it can be on a phone, and always whole when it is one relic.</summary>
        public RelicSheet SheetOf(int i)
        {
            if (sheets.TryGetValue(i, out var known)) return known;
            var slot = Items[i]; var art = Game.Art; var fonts = Game.Fonts; int inner = Sheet.W - 2 * Inset; var s = new RelicSheet { Name = slot.Name, Content = Game.Data != null ? Tooltip.Relic(Game, slot) : null };
            s.NameSize = PixelUi.InkTextWidth(art, s.Name, 20, true) <= inner ? 20 : 16; s.NameLines = PixelUi.InkTextWidth(art, s.Name, s.NameSize, true) <= inner ? new List<string> { s.Name } : TextFit.WrapLimited(fonts.Bold(16), s.Name, inner - 4, 2);
            if (slot.Fused) { s.Tags.Add(("Fusión de " + slot.Parts.Count, new Rgba(255, 140, 200), 0)); if (slot.Chroma != ChromaKind.None) s.Tags.Add((RelicCards.ChromaTag(slot.Chroma), ChromaFx.Style(slot.Chroma).Main, 0)); }
            else s.Tags = RelicCards.Tags(art, new RelicOffer(slot.Main.Definition, slot.Main.Chroma), inner);
            var text = slot.Fused ? slot.Parts.Select(p => p.Definition.Name + ": " + p.Definition.Description + (p.Active ? "" : " (Agotada)")).ToList() : new List<string> { slot.Main.Definition.Description };
            s.TextY = Sheet.Y + Inset + NicheH + 12 + s.NameLines.Count * 24 + 38; var room = Sheet.Bottom - Inset - 30 - s.TextY; var font = fonts.Get(14);
            for (var zoom = Device.Small ? 1.5f : 1.2f; ; zoom -= 0.1f)
            {
                s.Zoom = Math.Max(1f, zoom); var wide = (int)(inner / s.Zoom);
                s.Lines = text.SelectMany(t => Game.Data != null ? RichText.Lines(Game.Data.Glossary, t, font, wide, Colors.Cream) : TextFit.Wrap(font, t, wide).Select(l => Plain(font, l)).ToArray()).ToList();
                s.TextH = s.Lines.Count * Step * s.Zoom; if (s.TextH <= room * (s.Zoom > 1.01f && !slot.Fused ? 0.8f : 1f) || s.Zoom <= 1f) break;
            }
            var most = (int)(room / (Step * s.Zoom)); if (s.Lines.Count > most) { s.Whole = false; s.Lines = s.Lines.Take(Math.Max(1, most)).ToList(); s.TextH = s.Lines.Count * Step * s.Zoom; }
            var trait = !slot.Fused && LegendContent.IsTrait(slot.Main.Definition.Tag); s.State = !slot.Active ? "Agotada" : trait ? "La llevas desde el principio" : slot.Chroma != ChromaKind.None ? ChromaFx.Style(slot.Chroma).ShortNote : "Activa";
            s.StateInk = !slot.Active ? new Rgba(232, 112, 100) : slot.Chroma != ChromaKind.None ? ChromaFx.Style(slot.Chroma).Bright : new Rgba(150, 220, 130);
            // what is left of the sheet: the card it makes, and the terms it names
            var y = s.TextY + s.TextH + 14; s.Extra = new RectF(Sheet.X + Inset, y, inner, Sheet.Bottom - Inset - 30 - y);
            if (s.Content == null || s.Extra.H < 44) return sheets[i] = s;
            var left = 0; if (s.Content.Cards.Count > 0 && s.Extra.H >= 110) { s.Card = s.Content.Cards[0].Card; s.CardScale = Math.Min(1f, (s.Extra.H - 6) / CardWidget.CardH); left = (int)(CardWidget.CardW * s.CardScale) + 14; }
            var free = s.Extra.H - 8; var small = fonts.Get(13);
            foreach (var p in s.Content.Panels)
            {
                var lines = p.Lines.SelectMany(l => TextFit.Wrap(small, Tooltip.StripIcon(l), inner - left - 8)).ToList(); var h = 22 + lines.Count * 18 + 8; if (h > free) continue;
                s.Terms.Add((p.Title, p.Color, lines)); free -= h;
            }
            return sheets[i] = s;
        }
        private const int Step = 20;
        private static RichLine Plain(FontFace font, string text) { var l = new RichLine { Font = font, Width = font.Width(text), Height = font.Height }; l.Runs.Add((text, Colors.Cream, 0)); return l; }

        protected override void DrawExtra(Canvas canvas)
        {
            var art = Game.Art; PixelUi.Panel(canvas, art, Sheet); if (Items.Count == 0) { PixelUi.InkText(canvas, art, "Las que consigas", 16, Anchor.Center, Sheet.CenterX, Sheet.CenterY - 12, Dim); PixelUi.InkText(canvas, art, "se guardan aquí", 16, Anchor.Center, Sheet.CenterX, Sheet.CenterY + 12, Dim); return; }
            var slot = Items[Selected]; var s = SheetOf(Selected); var cx = (float)Sheet.CenterX; var light = slot.Chroma != ChromaKind.None ? ChromaFx.Style(slot.Chroma).Main : CardWidget.RarityColor(slot.Rarity); var come = 1 - (float)Math.Pow(1 - MathX.Clamp01(seen / 0.18f), 3);
            canvas.Fill(((RectF)Sheet).Inflate(-16, -16), Glows.Scaled(light, 0.3).WithAlpha(30));
            var niche = new RectF(Sheet.X + Inset, Sheet.Y + Inset, Sheet.W - 2 * Inset, NicheH); DrawNiche(canvas, slot, niche, light, come);
            var y = niche.Bottom + 12; foreach (var line in s.NameLines) { PixelUi.InkText(canvas, art, line, s.NameSize, Anchor.MidTop, cx, y, slot.Chroma != ChromaKind.None ? new Rgba(255, 226, 140) : Colors.Cream, true, true); y += 24; }
            RelicCards.DrawTags(canvas, art, s.Tags, cx, y + 4);
            RelicCards.DitherRule(canvas, Sheet.X + Inset, s.TextY - 6, Sheet.W - 2 * Inset, new Rgba(110, 88, 60));
            canvas.PushAlpha(0.25f + 0.75f * come);
            for (var k = 0; k < s.Lines.Count; k++)
            {
                var line = s.Lines[k]; canvas.PushTransform(Mat2D.Scale(s.Zoom, s.Zoom).Then(Mat2D.Translate((float)Math.Floor(cx - line.Width * s.Zoom / 2), (float)Math.Floor(s.TextY + k * Step * s.Zoom)))); line.Draw(canvas, 0, 0); canvas.PopTransform();
            }
            if (s.Card != null || s.Terms.Count > 0)
            {
                RelicCards.DitherRule(canvas, s.Extra.X, s.Extra.Y - 4, s.Extra.W, new Rgba(74, 60, 46)); var x = s.Extra.X + 4;
                if (s.Card != null) { float w = CardWidget.CardW * s.CardScale, h = CardWidget.CardH * s.CardScale; var at = s.Terms.Count > 0 ? s.Extra.X + w / 2 : cx; CardWidget.DrawAt(canvas, Game, s.Card, at, s.Extra.Y + 4 + h / 2, default, s.CardScale); x += w + 12; }
                var ty = s.Extra.Y + 6; var small = Game.Fonts.Get(13);
                foreach (var (title, color, lines) in s.Terms) { PixelUi.InkText(canvas, art, title, 13, Anchor.TopLeft, x, ty, Glows.Scaled(color, 1.15), false, true); ty += 22; foreach (var l in lines) { small.Draw(canvas, l, x + 2, ty, Dim); ty += 18; } ty += 8; }
            }
            canvas.PopAlpha();
            var foot = Sheet.Bottom - Inset - 10f; var wide = PixelUi.InkTextWidth(art, s.State, 13) + 14; RelicCards.Gem(canvas, cx - wide / 2f + 4, foot, s.StateInk); PixelUi.InkText(canvas, art, s.State, 13, Anchor.MidLeft, (float)Math.Floor(cx - wide / 2f) + 14, foot - 1, s.StateInk);
            if (slot.Chroma != ChromaKind.None) { PixelUi.Frame2(canvas, ((RectF)Sheet).Inflate(-8, -8), Glows.Scaled(ChromaFx.Style(slot.Chroma).Main, 0.7 + 0.25 * Math.Sin(Game.Time * 2.2))); RelicCards.FrameTwinkles(canvas, Sheet, ChromaFx.Style(slot.Chroma).Bright, Game.Time); }
        }

        private void DrawNiche(Canvas canvas, RelicSlot slot, RectF n, Rgba light, float come)
        {
            var art = Game.Art; var time = Game.Time; PixelUi.PixelBox(canvas, n, new Rgba(14, 10, 18), Colors.Ink, new Rgba(34, 26, 40)); canvas.PushClip(n.Inflate(-4, -4));
            var k = slot.Active ? 1 : 0.35; Glows.Draw(canvas, art, n.CenterX, n.CenterY + 4, 120, Glows.Scaled(light, (0.36 + 0.06 * Math.Sin(time * 2)) * k)); Glows.Draw(canvas, art, n.CenterX, n.CenterY + 4, 62, Glows.Scaled(light, 0.4 * k));
            for (var row = 0; row < 3; row++) { var w = 92 - row * 22; canvas.Fill(new RectF((float)Math.Floor((n.CenterX - w / 2f) / 2) * 2, n.Bottom - 14 + row * 2, w, 2), Glows.Scaled(light, 0.24 + row * 0.1).WithAlpha(160)); }
            var bob = (float)Math.Round(Math.Sin(time * 1.8) * 1.5) * 2 + (float)Math.Round((1 - come) * 7) * 2; var m = Math.Min(3, slot.Parts.Count); if (!slot.Active) canvas.PushTint(new Rgba(120, 112, 130));
            for (var j = 0; j < m; j++) DrawRelicIcon(canvas, art, slot.Parts[j].Definition.Name, m == 1 ? 96 : 64, n.CenterX + (m == 1 ? 0 : (j - (m - 1) / 2f) * (m == 2 ? 92 : 84)), n.CenterY - 5 + bob, 0.3f + 0.7f * come, slot.Parts[j].Chroma);
            if (!slot.Active) canvas.PopTint();
            if (slot.Chroma != ChromaKind.None) ChromaFx.Sheen(canvas, n.Inflate(-4, -4), slot.Chroma, time);
            if (slot.Active) foreach (var (u, v, ph) in new[] { (0.12f, 0.26f, 0f), (0.88f, 0.32f, 2.2f), (0.8f, 0.76f, 4.1f), (0.2f, 0.7f, 1.3f), (0.32f, 0.16f, 3.3f), (0.7f, 0.14f, 5.2f) }) { var a = Math.Sin(time * 1.8 + ph); if (a > 0.3) RelicCards.Star(canvas, n.X + n.W * u, n.Y + n.H * v, 2 * (1 + (int)(a * 2)), Glows.Scaled(light, 0.9 + 0.5 * a)); }
            canvas.PopClip();
        }

        protected override TooltipContent TooltipOf(RelicSlot item) => Tooltip.Relic(Game, item);

        public static void DrawRelicIcon(Canvas canvas, Art art, string name, int size, float cx, float cy, float alpha = 1f, ChromaKind chroma = ChromaKind.None)
        {
            var s = art.Relic(name, chroma); if (!s.Valid) return;
            canvas.BlitRect(s, RectF.CenteredInt(cx, cy, size, size), Rgba.White.WithAlpha((int)(255 * alpha)));
        }

        /// <summary>card_widget._wrap: word wrap that truncates only a single over-long word.</summary>
        public static List<string> CardWrap(string text, FontFace font, int maxW)
        {
            var lines = new List<string>(); var current = "";
            foreach (var word in (text ?? "").Split(new[] { ' ', '\n', '\t' }, StringSplitOptions.RemoveEmptyEntries))
            {
                var candidate = (current + " " + word).Trim();
                if (font.Width(candidate) <= maxW) current = candidate;
                else
                {
                    if (current.Length > 0) lines.Add(current);
                    current = font.Width(word) <= maxW ? word : FitWord(word, font, maxW);
                }
            }
            if (current.Length > 0) lines.Add(current);
            if (lines.Count == 0) lines.Add("");
            return lines;
        }
        private static string FitWord(string text, FontFace font, int maxW)
        {
            if (font.Width(text) <= maxW) return text;
            while (text.Length > 1 && font.Width(text + "…") > maxW) text = text.Substring(0, text.Length - 1);
            return text + "…";
        }
    }
}
