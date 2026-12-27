using System;
using System.Collections.Generic;
using LastWish.Domain;

namespace LastWish.Presentation
{
    /// <summary>
    /// A card that leaves for good, in a flash: the fire catches at two corners, a wavy front runs through it with tongues of flame, what it touches chars, glows and is gone, and the ash
    /// flies up. Half a second, and nothing waits for it. The one before ate it in squares from the bottom up for more than two seconds (user, 2026-12-27: «la siento un poco más lenta
    /// cuando eliminas carta… no me gusta tanto la animación que hay de romper carta»). The altar, the scissors and the cards that are used up in a fight share it.
    /// </summary>
    public sealed class CardBurn
    {
        /// <summary>From the first spark to the last ember.</summary>
        public const float Seconds = 0.5f;
        /// <summary>How far ahead of the hole each thing is: the white-hot rim, the flame, the ember and the scorched paper.</summary>
        private const double Hot = 0.028, Flame = 0.06, Glow = 0.105, Char = 0.24;
        public static readonly Rgba[] Ember = { new Rgba(255, 250, 220), new Rgba(255, 206, 96), new Rgba(244, 122, 34), new Rgba(150, 40, 20) };
        private static readonly Rgba[] Rim = { new Rgba(255, 248, 214), new Rgba(255, 170, 60), new Rgba(190, 52, 22) };
        private static readonly Rgba[] Ash = { new Rgba(120, 104, 98), new Rgba(84, 72, 70), new Rgba(52, 44, 46) };
        private static readonly Rgba Scorched = new Rgba(196, 118, 84);
        public readonly Sprite Face; public readonly int Cols, Rows;
        private readonly double[] when; private readonly double[] flicker;

        /// <param name="cells">Pixels of the fire across the card: 42 for a card alone in the middle of the screen, fewer for a small one.</param>
        public CardBurn(Sprite face, int seed = 0, int cells = 42)
        {
            Face = face; Cols = Math.Max(8, cells); Rows = Math.Max(8, (int)Math.Round(Cols * (double)CardWidget.CardH / CardWidget.CardW));
            var rng = new PyRandom(seed); when = new double[Cols * Rows]; flicker = new double[Cols];
            // two sparks: one of the lower corners and, a moment later, somewhere on the other side
            var left = rng.Random() < 0.5; double ax = left ? 0.04 : 0.96, ay = 1.0, bx = 1 - ax, by = 0.2 + 0.3 * rng.Random(); const double late = 0.3;
            const int waves = 6; var noise = new double[(waves + 2) * (waves + 3)]; for (var i = 0; i < noise.Length; i++) noise[i] = rng.Random();
            double Wave(double x, double y)
            {
                x *= waves; y *= waves + 1; int i = (int)x, j = (int)y; double u = x - i, v = y - j; u = u * u * (3 - 2 * u); v = v * v * (3 - 2 * v); double At(int a, int b) => noise[b * (waves + 2) + a];
                return (At(i, j) * (1 - u) + At(i + 1, j) * u) * (1 - v) + (At(i, j + 1) * (1 - u) + At(i + 1, j + 1) * u) * v;
            }
            double low = 9, high = 0;
            for (var r = 0; r < Rows; r++)
                for (var c = 0; c < Cols; c++)
                {
                    double x = (c + 0.5) / Cols, y = (r + 0.5) / Rows;
                    double one = Math.Sqrt((x - ax) * (x - ax) + (y - ay) * (y - ay) * 1.9), two = late + Math.Sqrt((x - bx) * (x - bx) + (y - by) * (y - by) * 1.9);
                    var t = Math.Min(one, two) + 0.34 * Wave(x, y) + 0.03 * rng.Random(); when[r * Cols + c] = t; low = Math.Min(low, t); high = Math.Max(high, t);
                }
            for (var i = 0; i < when.Length; i++) when[i] = (when[i] - low) / (high - low);
            for (var i = 0; i < Cols; i++) flicker[i] = rng.Random();
        }

        public static bool Over(float t) => t >= Seconds;
        /// <summary>Where the hole is at <paramref name="t"/> seconds: it starts at once and rushes at the end.</summary>
        private static double Front(float t) { var u = Math.Max(0, Math.Min(1, t / Seconds)); return -Flame + (1 + Flame + 0.001) * (0.5 * u + 0.5 * u * u); }
        /// <summary>How much of the card is left (1: whole).</summary>
        public double Left(float t) { var at = Front(t); var n = 0; foreach (var w in when) if (w >= at) n++; return n / (double)when.Length; }

        /// <summary>The card at <paramref name="t"/> seconds of its fire, in <paramref name="rect"/>. Runs of cells alike are one quad.</summary>
        public void Draw(Canvas canvas, Art art, RectF rect, float t)
        {
            var at = Front(t); float cw = rect.W / Cols, ch = rect.H / Rows; float su = Face.W / (float)Cols, sv = Face.H / (float)Rows;
            var heat = Math.Sin(Math.PI * Math.Max(0, Math.Min(1, t / Seconds)));
            if (heat > 0.02) Glows.Draw(canvas, art, rect.CenterX, rect.CenterY, rect.H * 0.62f, new Rgba((int)(190 * heat), (int)(84 * heat), (int)(26 * heat)));
            for (var r = 0; r < Rows; r++)
            {
                float y0 = (float)Math.Floor(rect.Y + r * ch), y1 = (float)Math.Floor(rect.Y + (r + 1) * ch); var c = 0;
                while (c < Cols)
                {
                    var kind = Kind(when[r * Cols + c] - at); var start = c; while (++c < Cols && Kind(when[r * Cols + c] - at) == kind) { }
                    if (kind == 0) continue;
                    var cell = new RectF((float)Math.Floor(rect.X + start * cw), y0, 0, y1 - y0); cell = new RectF(cell.X, cell.Y, (float)Math.Floor(rect.X + c * cw) - cell.X, cell.H);
                    if (kind <= 3) canvas.Fill(cell, Rim[kind - 1]);
                    else canvas.BlitRect(Face.Sub((int)(start * su), (int)(r * sv), Math.Max(1, (int)(c * su) - (int)(start * su)), Math.Max(1, (int)((r + 1) * sv) - (int)(r * sv))), cell, kind == 4 ? Scorched : Rgba.White);
                }
            }
            // tongues of flame on the rim, over what is left
            for (var c = 0; c < Cols; c += 2)
                for (var r = Rows - 1; r > 0; r--)
                {
                    var s = when[r * Cols + c] - at; if (s < 0 || s >= Hot + Flame) continue;
                    var k = 0.5 + 0.5 * Math.Sin(t * 60 + flicker[c] * 6.28 + r * 0.7); var h = (float)Math.Round(rect.H * (0.03 + 0.075 * k * flicker[(c + r) % Cols])); if (h < 2) break;
                    float x = (float)Math.Floor(rect.X + c * cw), y = (float)Math.Floor(rect.Y + r * ch);
                    canvas.Fill(new RectF(x, y - h, cw * 1.6f, h), new Rgba(244, 122, 34, 200)); canvas.Fill(new RectF(x + cw * 0.3f, y - h * 0.55f, cw, h * 0.55f), new Rgba(255, 226, 140, 230)); r -= 5;
                }
        }
        private static int Kind(double ahead) => ahead < 0 ? 0 : ahead < Hot ? 1 : ahead < Flame ? 2 : ahead < Glow ? 3 : ahead < Char ? 4 : 5;

        /// <summary>The sparks and the ash the front lets go of in this frame.</summary>
        public void Shed(BurstParticles air, Rng rng, RectF rect, float t, float dt)
        {
            if (Over(t)) return; var at = Front(t); var many = (int)Math.Ceiling(dt * 260 * Math.Max(0.4f, rect.W / 210));
            for (int n = 0, tries = 0; n < many && tries < many * 12; tries++)
            {
                var i = rng.RandInt(0, when.Length - 1); var s = when[i] - at; if (s < 0 || s >= Glow) continue; n++;
                float x = rect.X + (i % Cols + 0.5f) * rect.W / Cols, y = rect.Y + (i / Cols + 0.5f) * rect.H / Rows; var ash = rng.UniformF(0, 1) < 0.4f;
                air.Emit(x, y, rng.UniformF(-46, 46), rng.UniformF(ash ? -120 : -230, ash ? -40 : -90), rng.UniformF(ash ? 0.5f : 0.25f, ash ? 0.95f : 0.6f), ash ? Ash : Ember, rng.UniformF(1.6f, ash ? 5.0f : 4.0f), ParticleStyle.Square, 1.6f);
            }
        }
    }
}
