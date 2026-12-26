using System;
using LastWish.Domain;
using System.Collections.Generic;

namespace LastWish.Presentation
{
    /// <summary>ui/targeting.py: chevron arrow from the held card to the pointer, and the reticle brackets.</summary>
    public static class Targeting
    {
        public static readonly Rgba ColdFill = new Rgba(240, 232, 214), ColdLine = new Rgba(44, 30, 30), HotFill = new Rgba(232, 56, 42), HotLine = new Rgba(48, 8, 10);
        public static readonly Rgba ReticleEnemy = new Rgba(255, 212, 60), ReticleSelf = new Rgba(120, 210, 255);
        public const float Spacing = 26f, FlowSpeed = 70f, HeadGap = 44f;
        private const int AngleStep = 5, Pixel = 2;
        private static readonly float[] Sizes = { 0.6f, 0.78f, 0.95f, 1.1f };

        public static (float x, float y) ControlPoint((float x, float y) s, (float x, float y) e)
        { float dx = e.x - s.x, dy = e.y - s.y; return (s.x + dx * 0.12f, s.y + dy * 0.95f - Math.Abs(dx) * 0.18f); }
        public static (float x, float y) Bezier((float x, float y) s, (float x, float y) c, (float x, float y) e, float t)
        { var u = 1 - t; return (u * u * s.x + 2 * u * t * c.x + t * t * e.x, u * u * s.y + 2 * u * t * c.y + t * t * e.y); }

        private static readonly List<(float x, float y)> pts = new List<(float, float)>(49);
        private static readonly List<float> lengths = new List<float>(49);

        private static List<(float x, float y, float angle, float size)> Segments((float x, float y) start, (float x, float y) end, float phase)
        {
            var c = ControlPoint(start, end);
            pts.Clear(); for (var i = 0; i <= 48; i++) pts.Add(Bezier(start, c, end, i / 48f));
            lengths.Clear(); lengths.Add(0);
            for (var i = 1; i < pts.Count; i++) lengths.Add(lengths[i - 1] + (float)Math.Sqrt(Math.Pow(pts[i].x - pts[i - 1].x, 2) + Math.Pow(pts[i].y - pts[i - 1].y, 2)));
            var total = lengths[lengths.Count - 1]; var usable = total - HeadGap;
            var list = new List<(float, float, float, float)>();
            if (usable <= Spacing * 0.5f) return list;
            var s = (float)MathX.PyMod(phase * FlowSpeed, Spacing); var j = 0;
            while (s < usable)
            {
                while (j < lengths.Count - 2 && lengths[j + 1] < s) j++;
                var seg = Math.Max(1e-6f, lengths[j + 1] - lengths[j]); var f = (s - lengths[j]) / seg;
                var (x0, y0) = pts[j]; var (x1, y1) = pts[j + 1];
                list.Add((x0 + (x1 - x0) * f, y0 + (y1 - y0) * f, (float)(Math.Atan2(y1 - y0, x1 - x0) * 180 / Math.PI), s / total));
                s += Spacing;
            }
            return list;
        }

        private static (float[] xs, float[] ys) ChevronPoints(float k)
        { float L = 9 * k, H = 7 * k, T = 4 * k; return (new[] { 0, T, L, T, 0, L - T }, new[] { 0, 0, H, 2 * H, 2 * H, H }); }
        private static (float[] xs, float[] ys) HeadPoints() => (new float[] { 0, 22, 0, 6 }, new float[] { 0, 13, 26, 13 });

        private static bool Inside(float[] xs, float[] ys, float px, float py)
        {
            var inside = false;
            for (int i = 0, j = xs.Length - 1; i < xs.Length; j = i++)
                if ((ys[i] > py) != (ys[j] > py) && px < (xs[j] - xs[i]) * (py - ys[i]) / (ys[j] - ys[i]) + xs[i]) inside = !inside;
            return inside;
        }

        /// <summary>_outlined_polygon: filled polygon with an 8-neighbour outline at half resolution (doubled when drawn).</summary>
        private static Sprite Shape(Art art, bool head, int sizeIdx, bool hot)
        {
            var key = "arrow_" + (head ? "head" : "chev" + sizeIdx) + (hot ? "_hot" : "_cold");
            var (xs, ys) = head ? HeadPoints() : ChevronPoints(Sizes[sizeIdx]);
            float maxX = 0, maxY = 0; foreach (var x in xs) maxX = Math.Max(maxX, x); foreach (var y in ys) maxY = Math.Max(maxY, y);
            int w = (int)Math.Ceiling(maxX) + 3, h = (int)Math.Ceiling(maxY) + 3;
            var fill = hot ? HotFill : ColdFill; var line = hot ? HotLine : ColdLine;
            return new Sprite(art.Procedural(key, w, h, () =>
            {
                var px = new Rgba[w * h];
                for (var y = 0; y < h; y++)
                    for (var x = 0; x < w; x++)
                    {
                        float cx = x + 0.5f - 1, cy = y + 0.5f - 1;
                        if (Inside(xs, ys, cx, cy)) { px[y * w + x] = fill; continue; }
                        for (var oy = -1; oy <= 1; oy++) for (var ox = -1; ox <= 1; ox++)
                                if ((ox != 0 || oy != 0) && Inside(xs, ys, cx - ox, cy - oy)) px[y * w + x] = line;
                    }
                return px;
            }));
        }

        private static void DrawSprite(Canvas canvas, Sprite s, float cx, float cy, float angleDeg)
        {
            var bucket = ((MathX.Round(angleDeg / AngleStep) % (360 / AngleStep)) + 360 / AngleStep) % (360 / AngleStep);
            // pygame rotates counter-clockwise; the screen angle grows clockwise.
            canvas.BlitRotated(s, MathX.Round(cx), MathX.Round(cy), -bucket * AngleStep, Pixel, Rgba.White);
        }

        public static void DrawArrow(Canvas canvas, Art art, (float x, float y) start, (float x, float y) end, bool hot, float phase)
        {
            foreach (var (x, y, angle, t) in Segments(start, end, phase))
                DrawSprite(canvas, Shape(art, false, Math.Min(Sizes.Length - 1, (int)(t * Sizes.Length)), hot), x, y, angle);
            var c = ControlPoint(start, end); var p = Bezier(start, c, end, 0.94f);
            var a = (float)(Math.Atan2(end.y - p.y, end.x - p.x) * 180 / Math.PI);
            var back = 22 * Pixel * 0.45f;
            DrawSprite(canvas, Shape(art, true, 0, hot), end.x - (float)Math.Cos(a * Math.PI / 180) * back, end.y - (float)Math.Sin(a * Math.PI / 180) * back, a);
        }

        public static void DrawReticle(Canvas canvas, RectF rect, Rgba color, float t)
        {
            var pulse = 5 + MathX.Round(3 * Math.Sin(t * 6.0));
            var r = new IRect((int)rect.X - pulse, (int)rect.Y - pulse, (int)rect.W + pulse * 2, (int)rect.H + pulse * 2);
            var arm = Math.Max(10, Math.Min(r.W, r.H) / 5); const int thick = 4;
            var dark = new Rgba(20, 12, 8);
            foreach (var (cx, cy, sx, sy) in new[] { (r.X, r.Y, 1, 1), (r.Right, r.Y, -1, 1), (r.X, r.Bottom, 1, -1), (r.Right, r.Bottom, -1, -1) })
            {
                var x0 = sx > 0 ? cx : cx - thick; var y0 = sy > 0 ? cy : cy - thick;
                var hx = sx > 0 ? cx : cx - arm; var vy = sy > 0 ? cy : cy - arm;
                foreach (var (col, grow) in new[] { (dark, 2), (color, 0) })
                {
                    canvas.Fill(new RectF(hx - grow / 2, y0 - grow / 2, arm + grow, thick + grow), col);
                    canvas.Fill(new RectF(x0 - grow / 2, vy - grow / 2, thick + grow, arm + grow), col);
                }
            }
        }
    }

    /// <summary>
    /// ui/fx.py: hit flashes and the words of the fight. Every text has an ink outline so it reads over any sprite. Two kinds, and none
    /// covers another (user, 2026-12-24: the indicators must be grouped where they belong):
    /// numbers and shouts pop over the one they happen to and rise together — one that would land on another moves below it —; what
    /// somebody gains or suffers (statuses, cards, strength) is a row of the short list of that fighter, in the order it happens.
    /// Damage and block numbers are coloured by who they hit: warm white for the damage you deal, red for the damage you take, blue for a shield.
    /// </summary>
    public sealed class FxLayer
    {
        private sealed class Effect
        {
            public bool Flash, Number, Placed; public RectF Rect; public Rgba Color; public float Life, Age;
            public float X, Y; public string Text; public Sprite Icon; public int Size;
            /// <summary>The list this row belongs to, its row and whether X is its left edge (the hero's list) or its middle.</summary>
            public string List; public int Row; public bool Left; public int Rows;
        }
        public static readonly Rgba DealtInk = new Rgba(255, 238, 172), TakenInk = new Rgba(255, 84, 76), BlockInk = new Rgba(120, 198, 255), MonstrousInk = new Rgba(255, 196, 64);
        private const float PopT = 0.08f, Rise = 30f;
        public const int RowH = 20;
        private readonly List<Effect> effects = new List<Effect>();
        private readonly FontFace font; private readonly Art art;
        public FxLayer(Art art, FontFace font) { this.art = art; this.font = font; }
        public int Count => effects.Count;

        /// <summary>A blow's number over <paramref name="rect"/> (and a red flash when <paramref name="flash"/>): warm white on an
        /// enemy, red on the hero (<paramref name="onHero"/>), or the colour of what caused it (<paramref name="ink"/>: a reaction, the poison);
        /// 30 or more is drawn bigger, a thousand bigger still, a million in gold.</summary>
        public void AddHitFlash(RectF rect, Big damage, float dx = 0, float delay = 0, bool flash = true, bool onHero = false, Rgba? ink = null, string icon = null)
        {
            if (flash) effects.Add(new Effect { Flash = true, Rect = rect, Color = new Rgba(220, 40, 40), Life = 0.25f, Age = -Math.Max(0, delay) });
            effects.Add(new Effect { Number = true, X = (int)rect.X + (int)rect.W / 2 + dx, Y = rect.Y + 24, Text = "-" + damage, Color = ink ?? (onHero ? TakenInk : damage >= 1000000 ? MonstrousInk : DealtInk),
                Size = damage >= 1000 && damage.Short().Length <= 5 ? 40 : damage >= 30 ? 32 : 24, Life = 1.05f, Age = -Math.Max(0, delay), Icon = icon != null && art.HasIcon(icon) ? art.Icon(icon) : default });
        }
        public void AddBlockFlash(RectF rect, Big amount, bool flash = true, float delay = 0f) => AddGain(rect, amount, BlockInk, "block", flash ? new Rgba(60, 140, 255) : (Rgba?)null, delay);
        /// <summary>A "+8" with its icon over whoever gains block or life.</summary>
        public void AddGain(RectF rect, Big amount, Rgba ink, string icon, Rgba? flash, float delay = 0f)
        {
            if (flash.HasValue) effects.Add(new Effect { Flash = true, Rect = rect, Color = flash.Value, Life = 0.30f, Age = -Math.Max(0, delay) });
            effects.Add(new Effect { Number = true, X = (int)rect.X + (int)rect.W / 2, Y = rect.Y + 24, Text = "+" + amount, Color = ink, Size = 24, Life = 1.05f,
                Age = -Math.Max(0, delay), Icon = art.Icon(icon) });
        }
        /// <summary>A shout that rises from (x, y): ¡COMBO!, ¡Bloqueado!, ¡Renace!…</summary>
        public void AddText(float x, float y, string text, Rgba color, float lifetime = 1f, float delay = 0f, string icon = null)
            => effects.Add(new Effect { X = x, Y = y, Text = text, Color = color, Life = lifetime, Age = -Math.Max(0, delay), Icon = icon != null ? art.Icon(icon) : default });
        /// <summary>A row of a fighter's list, whose first row is at (x, y): it takes the first free row when its time comes, waits if the list
        /// is full (<paramref name="rows"/>), stays still while it is read and goes out.</summary>
        public void AddRow(string list, float x, float y, int rows, bool left, string text, Rgba color, float lifetime = 1.6f, float delay = 0f, string icon = null)
            => effects.Add(new Effect { List = list, X = x, Y = y, Rows = Math.Max(1, rows), Left = left, Text = text, Color = color, Life = lifetime, Age = -Math.Max(0, delay), Icon = icon != null && art.HasIcon(icon) ? art.Icon(icon) : default });
        public void AddDeathFlash(RectF rect, float delay = 0) => effects.Add(new Effect { Flash = true, Rect = rect, Color = Rgba.White, Life = 0.4f, Age = -Math.Max(0, delay) });

        public void Update(float dt)
        {
            for (var i = effects.Count - 1; i >= 0; i--)
            {
                var e = effects[i]; if (e.Age >= 0 && !e.Placed && !e.Flash) continue;   // a row waiting for room
                e.Age += dt;
                if (!e.Flash && e.List == null && e.Age > 0) e.Y -= Rise * dt;
                if (e.Age >= e.Life) effects.RemoveAt(i);
            }
            Place();
        }

        // ------------------------------------------------------------------ where each one goes
        /// <summary>Words whose moment has come find a place that no other word on screen is using.</summary>
        private void Place()
        {
            foreach (var e in effects)
            {
                if (e.Placed || e.Flash || e.Age < 0) continue;
                if (e.List != null)
                {
                    var row = 0; while (row < e.Rows && Taken(e.List, row)) row++;
                    if (row >= e.Rows) { e.Age = 0; continue; }
                    e.Row = row; e.Placed = true; continue;
                }
                var (w, h) = SizeOf(e);
                e.X = Math.Max(66 + w / 2f, Math.Min(Canvas.Width - 6 - w / 2f, e.X));
                for (var turn = 0; turn < 12; turn++)
                {
                    Effect hit = null;
                    foreach (var o in effects) if (o != e && o.Placed && !o.Flash && o.List == null && Meets(e, w, h, o)) { hit = o; break; }
                    if (hit == null) break;
                    e.Y = hit.Y + SizeOf(hit).h / 2f + h / 2f + 1;
                }
                e.Placed = true;
            }
        }
        private bool Taken(string list, int row) { foreach (var o in effects) if (o.Placed && o.List == list && o.Row == row) return true; return false; }
        private bool Meets(Effect e, float w, float h, Effect o)
        { var (ow, oh) = SizeOf(o); return Math.Abs(e.X - o.X) < (w + ow) / 2f && Math.Abs(e.Y - o.Y) < (h + oh) / 2f; }
        private (float w, float h) SizeOf(Effect e)
        {
            if (e.Number) { var k = e.Size >= 32 ? 3 : 2; return (PixelUi.InkTextWidth(art, e.Text, e.Size, true) + (e.Icon.Valid ? e.Icon.W * k + 4 : 0), e.Size * 0.8f); }
            return (font.Width(e.Text) + 2 + (e.Icon.Valid ? e.Icon.W * 2 + 4 : 0), font.Height + 2);
        }
        /// <summary>The boxes of the words on screen now (tests: none covers another).</summary>
        public List<(string text, RectF box)> Boxes()
        {
            var list = new List<(string, RectF)>();
            foreach (var e in effects)
            {
                if (e.Flash || !e.Placed || e.Age < 0) continue;
                var (w, h) = SizeOf(e);
                if (e.List != null) { var rw = RowWidth(e); list.Add((e.Text, new RectF(e.Left ? e.X : e.X - rw / 2f, e.Y + e.Row * RowH, rw, RowH - 1))); }
                else list.Add((e.Text, new RectF(e.X - w / 2f, e.Y - h / 2f, w, h)));
            }
            return list;
        }

        public void Draw(Canvas canvas)
        {
            Place();
            foreach (var e in effects)
            {
                if (e.Age < 0 || !e.Flash && !e.Placed) continue;
                if (e.Flash) { canvas.Fill(e.Rect, e.Color.WithAlpha((int)(170 * Math.Max(0, 1 - e.Age / e.Life)))); continue; }
                var fade = MathX.Clamp01((e.Life - e.Age) / 0.35f);
                if (fade <= 0) continue;
                canvas.PushAlpha(fade);
                if (e.List != null) DrawRow(canvas, e);
                else if (e.Number) DrawNumber(canvas, e);
                else DrawLabel(canvas, e);
                canvas.PopAlpha();
            }
        }

        private int RowWidth(Effect e) => font.Width(e.Text) + 12 + (e.Icon.Valid ? e.Icon.W + 4 : 0);
        /// <summary>A row of a list: its icon and text on a dark strip that slides in.</summary>
        private void DrawRow(Canvas canvas, Effect e)
        {
            var w = RowWidth(e); var slide = (int)Math.Round(8 * (1 - MathX.EaseOutCubic(MathX.Clamp01(e.Age / 0.15f))));
            var x = (float)Math.Floor(e.Left ? e.X - slide : e.X - w / 2f); var y = (float)Math.Floor(e.Y + e.Row * RowH + (e.Left ? 0 : slide));
            canvas.Rect(new IRect((int)x, (int)y, w, RowH - 2), new Rgba(10, 8, 18, 190), 0, 4);
            var tx = x + 6;
            if (e.Icon.Valid) { canvas.Blit(e.Icon, tx, y + (RowH - 2 - e.Icon.H) / 2, 1); tx += e.Icon.W + 4; }
            font.Draw(canvas, e.Text, tx, y + (RowH - 2 - font.Height) / 2 + 1, e.Color);
        }

        /// <summary>A label: icon (×2) and text with an ink outline.</summary>
        private void DrawLabel(Canvas canvas, Effect e)
        {
            int tw = font.Width(e.Text) + 2, th = font.Height + 2;
            if (e.Icon.Valid)
            {
                const int gap = 4; int iw = e.Icon.W * 2, ih = e.Icon.H * 2; int w = iw + gap + tw, h = Math.Max(ih, th);
                int x = (int)e.X - w / 2, y = (int)e.Y - h / 2;
                canvas.Blit(e.Icon, x, y + (h - ih) / 2, 2);
                Txt.Outlined(canvas, font, e.Text, x + iw + gap, y + (h - th) / 2, e.Color);
            }
            else Txt.Outlined(canvas, font, e.Text, (int)e.X - tw / 2, (int)e.Y - th / 2, e.Color);
        }

        /// <summary>A number: one frame a size bigger, then a small hop; its icon beside it.</summary>
        private void DrawNumber(Canvas canvas, Effect e)
        {
            var size = e.Age < PopT ? e.Size + 8 : e.Size;
            var hop = e.Age >= PopT && e.Age < PopT + 0.16f ? (float)Math.Round(Math.Sin(Math.PI * (e.Age - PopT) / 0.16f) * 3) * 2 : 0f;
            var iconScale = size >= 32 ? 3 : 2;
            var iw = e.Icon.Valid ? e.Icon.W * iconScale + 4 : 0;
            var w = PixelUi.InkTextWidth(art, e.Text, size, true) + iw;
            var x = (float)Math.Floor(e.X - w / 2f); var y = e.Y - hop;
            if (e.Icon.Valid) canvas.BlitRect(e.Icon, new RectF(x, (float)Math.Floor(y - e.Icon.H * iconScale / 2f), e.Icon.W * iconScale, e.Icon.H * iconScale), Rgba.White);
            PixelUi.InkText(canvas, art, e.Text, size, Anchor.MidLeft, x + iw, y, e.Color, true, true);
        }
    }
}
