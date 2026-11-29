using System;

namespace LastWish.Presentation
{
    /// <summary>
    /// Pieces of El Brujo's upgrade and La Alquimista's fusion shows, in the game's pixel language (docs/art-style.md): 2 px
    /// blocks on a 2 px grid, four-point stars with white cores, a ring of points for the shockwave, a light sweep across the
    /// changed card, motes that rise and fade with sin(πu), and the curves that give the moves weight (a spring pop, a shake
    /// that dies out). Everything is a function of time: nothing random per frame. Light is drawn additively, so its colour is
    /// its brightness (<see cref="Blend.Add"/> ignores the canvas alpha).
    /// </summary>
    public static class ForgeFx
    {
        private static float Snap(double v) => (float)Math.Floor(v / 2) * 2;

        /// <summary>The scale of a card that just changed, <paramref name="t"/> seconds after the impact: a spring that swells
        /// to about +13 % at 0.15 s, dips a little under and settles by 0.7 s.</summary>
        public static float Pop(float t, float amount = 0.3f) =>
            t <= 0 ? 1f : 1f + amount * (float)(Math.Exp(-5.0 * t) * Math.Sin(MathX.Tau * 1.2 * t));

        /// <summary>The panel jolting when the spell lands: up to <paramref name="amplitude"/> px, dying out over
        /// <paramref name="duration"/>, on the 2 px grid.</summary>
        public static (float x, float y) Shake(float t, float duration, float amplitude)
        {
            if (t < 0 || t >= duration) return (0, 0);
            var k = 1 - t / duration; k *= k;
            return (Snap(Math.Sin(t * 91.0) * amplitude * k + 1), Snap(Math.Cos(t * 67.0 + 1.3) * amplitude * 0.6 * k + 1));
        }

        /// <summary>The style's four-point star: a white core, arms of <paramref name="arm"/> units (2 px) fading outwards and
        /// short diagonals once the arm reaches 3 units. <paramref name="k"/> scales the light.</summary>
        public static void Star4(Canvas canvas, float cx, float cy, int arm, Rgba color, float k = 1f)
        {
            if (arm <= 0 || !(k > 0)) return;
            float x = Snap(cx), y = Snap(cy);
            for (var j = 1; j <= arm; j++)
            {
                var c = Glows.Scaled(color, k * (1 - 0.65 * (j - 1) / Math.Max(1, arm)));
                canvas.Fill(new RectF(x + 2 * j, y, 2, 2), c, Blend.Add); canvas.Fill(new RectF(x - 2 * j, y, 2, 2), c, Blend.Add);
                canvas.Fill(new RectF(x, y + 2 * j, 2, 2), c, Blend.Add); canvas.Fill(new RectF(x, y - 2 * j, 2, 2), c, Blend.Add);
            }
            if (arm >= 3)
            {
                var d = Glows.Scaled(color, k * 0.55);
                canvas.Fill(new RectF(x + 2, y + 2, 2, 2), d, Blend.Add); canvas.Fill(new RectF(x - 2, y + 2, 2, 2), d, Blend.Add);
                canvas.Fill(new RectF(x + 2, y - 2, 2, 2), d, Blend.Add); canvas.Fill(new RectF(x - 2, y - 2, 2, 2), d, Blend.Add);
            }
            canvas.Fill(new RectF(x, y, 2, 2), Glows.Scaled(Rgba.White, k), Blend.Add);
        }

        /// <summary>The shockwave: a ring of <paramref name="points"/> blocks <paramref name="t"/> seconds after the impact,
        /// racing out with an ease-out to <paramref name="reach"/> px and going dark over <paramref name="duration"/>.</summary>
        public static void Ring(Canvas canvas, float cx, float cy, float t, float duration, float from, float reach, int points, Rgba color, int size = 4)
        {
            if (t < 0 || t >= duration) return;
            var u = t / duration;
            var r = from + (reach - from) * MathX.EaseOutCubic(u);
            var c = Glows.Scaled(color, (1 - u) * (1 - u) * 1.2);
            var core = u < 0.35f ? Glows.Scaled(Rgba.White, 1 - u / 0.35) : default;
            var s = Math.Max(2, (int)Math.Round(size * (1 - 0.5 * u) / 2) * 2);
            for (var k = 0; k < points; k++)
            {
                var a = (k + 0.5 * (points % 2)) * MathX.Tau / points;
                float x = Snap(cx + Math.Cos(a) * r), y = Snap(cy + Math.Sin(a) * r * 0.92);
                canvas.Fill(new RectF(x - s / 2f, y - s / 2f, s, s), c, Blend.Add);
                if (u < 0.35f) canvas.Fill(new RectF(x - 1, y - 1, 2, 2), core, Blend.Add);
            }
        }

        /// <summary>Stars thrown out of an impact: they fly out with an ease-out, their arms shrink and they go out.</summary>
        public static void StarBurst(Canvas canvas, float cx, float cy, float t, float duration, int n, float reach, Rgba color, float turn = 0f)
        {
            if (t < 0 || t >= duration) return;
            var u = t / duration; var d = MathX.EaseOutCubic(u);
            var arm = Math.Max(1, (int)Math.Round(4 * (1 - u)));
            for (var k = 0; k < n; k++)
            {
                var a = turn + k * MathX.Tau / n;
                var far = reach * (0.7 + 0.3 * ((k * 5) % 3) / 2.0);
                Star4(canvas, (float)(cx + Math.Cos(a) * far * d), (float)(cy + Math.Sin(a) * far * d), k % 2 == 0 ? arm : Math.Max(1, arm - 1), color, 1 - u * u);
            }
        }

        /// <summary><paramref name="n"/> stars circling (cx, cy) on an ellipse that tightens as <paramref name="gather"/> goes
        /// from 0 to 1, spinning faster and brighter: the spell gathering where the change will happen.</summary>
        public static void Gather(Canvas canvas, float cx, float cy, float rx, float ry, float gather, float time, int n, Rgba color)
        {
            if (!(gather > 0)) return;
            var g = (float)MathX.EaseInOut(MathX.Clamp01(gather));
            var shrink = 1 - 0.6f * g; var spin = time * (1.6f + 4f * g);
            for (var k = 0; k < n; k++)
            {
                var a = spin + k * MathX.Tau / n;
                Star4(canvas, (float)(cx + Math.Cos(a) * rx * shrink), (float)(cy + Math.Sin(a) * ry * shrink), 1 + (int)(2.5f * g), color, 0.35f + 0.65f * g);
            }
        }

        /// <summary>A slanted band of light sweeping across <paramref name="r"/> as <paramref name="u"/> goes 0 → 1, with a hot
        /// core, in 2 px rows (a reflection running over the card that just changed).</summary>
        public static void Shine(Canvas canvas, RectF r, float u, Rgba color, int width = 20)
        {
            if (!(u > 0) || u >= 1) return;
            var inner = r.Inflate(-6, -6);
            if (inner.W <= 0 || inner.H <= 0) return;
            var k = (float)Math.Sin(Math.PI * u);
            // three nested bands (soft edge, body, hot core): light builds towards the middle instead of a flat bar
            var edge = Glows.Scaled(color, 0.2 * k); var body = Glows.Scaled(color, 0.28 * k); var hot = Glows.Scaled(Rgba.White, 0.38 * k);
            var travel = inner.W + inner.H * 0.45f + width * 2;
            var x0 = inner.X - inner.H * 0.45f - width + travel * MathX.EaseOutCubic(u);
            var mid = Math.Max(2, (int)Math.Round(width / 4.0) * 2); var core = 2;
            canvas.PushClip(inner);
            for (var y = Snap(inner.Y); y < inner.Bottom; y += 2)
            {
                var x = Snap(x0 + (inner.Bottom - y) * 0.45f);
                canvas.Fill(new RectF(x, y, width, 2), edge, Blend.Add);
                canvas.Fill(new RectF(x + Snap(width / 2.0 - mid / 2.0), y, mid, 2), body, Blend.Add);
                canvas.Fill(new RectF(x + Snap(width / 2.0 - core / 2.0), y, core, 2), hot, Blend.Add);
            }
            canvas.PopClip();
        }

        /// <summary>Motes rising out of <paramref name="r"/>: 2 px points that drift up, sway and light up and out with
        /// sin(πu), the brightest ones as small crosses. <paramref name="fade"/> scales them all.</summary>
        public static void Motes(Canvas canvas, RectF r, float t, int count, Rgba color, float fade = 1f)
        {
            if (!(fade > 0) || t < 0) return;
            for (var i = 0; i < count; i++)
            {
                var period = 0.8f + 0.15f * (i % 5);
                var local = t + i * 0.29f;
                var cycle = (int)(local / period); var u = local / period - cycle;
                var h = Hash(i, cycle);
                var x = r.X + 8 + (h & 1023) / 1023f * (r.W - 16) + (float)Math.Sin(local * 4.3 + i) * 4;
                var y = r.Bottom - 12 - u * r.H * (0.55f + 0.25f * ((h >> 10) & 3) / 3f);
                var k = (float)Math.Sin(Math.PI * u) * fade;
                if (k <= 0.05f) continue;
                if (((h >> 12) & 3) == 0 && k > 0.6f) Star4(canvas, x, y, 1, color, k);
                else canvas.Fill(new RectF(Snap(x), Snap(y), 2, 2), Glows.Scaled(color, k), Blend.Add);
            }
        }

        /// <summary>A point on the quadratic curve a → c → b at <paramref name="u"/>.</summary>
        public static (float x, float y) Curve((float x, float y) a, (float x, float y) c, (float x, float y) b, float u)
        {
            u = MathX.Clamp01(u);
            float p = (1 - u) * (1 - u), q = 2 * (1 - u) * u, s = u * u;
            return (p * a.x + q * c.x + s * b.x, p * a.y + q * c.y + s * b.y);
        }

        private static int Hash(int slot, int cycle)
        {
            unchecked
            {
                var h = (uint)(slot * 73856093) ^ (uint)(cycle * 19349663) ^ 0x9E3779B9u;
                h ^= h >> 15; h *= 0x2C1B3C6Du; h ^= h >> 12; h *= 0x297A2D39u; h ^= h >> 15;
                return (int)(h & 0x7FFFFFFF);
            }
        }
    }
}
