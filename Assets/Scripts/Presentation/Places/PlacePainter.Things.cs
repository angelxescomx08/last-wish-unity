using System;

namespace LastWish.Presentation
{
    /// <summary>What a room has in it: fires, chains, roots, bones, books, crystals, gears, and the air that moves.</summary>
    internal sealed partial class PlacePainter
    {
        private Mat iron, wax, bone; private Rgba[] cyan;
        private void Common()
        {
            iron = Stuff("07050c", "1a1824", "383747", "5f5f76", "8c8ca4"); wax = new Mat(Ramp(10, "3a2a2a", "6a5048", "9c8068", "cdb490", "efe0bc"), Ramp(10, "3a2a2a", "6a5048", "9c8068", "cdb490", "efe0bc")); bone = Stuff("141220", "3a3852", "7a7792", "b6b2cc"); cyan = Ramp(5, "0d3550", "137ea3", "2fc4e6", "8ff1ff", "e6feff");
        }

        // ------------------------------------------------------------------ fire

        /// <summary>One frame of a flame: a drop that stretches, shrinks and nods; wide ones are several tongues.</summary>
        private Rgba[] FlamePx(int w, int h, int f, int tongues, Rgba[] ramp)
        {
            var px = new Rgba[w * h];
            for (var q = 0; q < tongues; q++)
            {
                var ph = (f + q * 2) % 6; float grow = new[] { 0, 1, 2, 1, 0, -1 }[ph] * h / 12f, sway = new[] { 0, 1, 1, 0, -1, -1 }[ph], lean = new[] { 0, 0, 1, 1, 0, -1 }[ph]; var tw = tongues == 1 ? w : w * 0.62f; var c0 = tongues == 1 ? w / 2f : w * (0.3f + 0.4f * q / (tongues - 1)); var side = tongues > 1 && q != tongues / 2 ? 0.68f : 1f; var hh = Math.Max(3, (h - 2 + grow) * side);
                for (var y = h - 1; y >= Math.Max(0, h - hh); y--)
                {
                    var t = (h - 1 - y) / (hh - 1); var hw = t < 0.3f ? tw / 2 * (float)Math.Sqrt(Math.Max(0, 1 - (0.3f - t) / 0.34f * ((0.3f - t) / 0.34f))) : tw / 2 * (float)Math.Pow(Math.Max(0, (1 - t) / 0.7f), 0.85); var c = c0 + (sway * t * t + lean * t * 0.5f) * Math.Max(1f, w / 5f);
                    for (var x = 0; x < w; x++)
                    {
                        var d = Math.Abs(x + 0.5f - c) / Math.Max(0.55f, hw); if (d > 1) continue; var core = (1 - d) * (1 - Math.Max(0, t - 0.1f) * 1.2f); var i = core > 0.55f ? 5 : core > 0.38f ? 4 : core > 0.22f ? 3 : core > 0.08f ? 2 : 1; if (t > 0.75f) i = Math.Min(i, 2); if (t > 0.9f) i = 1; if (d > 0.75f && Grain.Bayer(x + f, y) > 0.55f) i = Math.Max(1, i - 1);
                        var o = y * w + x; if (px[o].A == 0 || Luma(ramp[i]) > Luma(px[o])) px[o] = ramp[i];
                    }
                }
            }
            return px;
        }
        private static int Luma(Rgba c) => c.R * 3 + c.G * 6 + c.B;
        private readonly System.Collections.Generic.Dictionary<(int, int, int), int[]> flameCuts = new System.Collections.Generic.Dictionary<(int, int, int), int[]>(); private readonly System.Collections.Generic.Dictionary<(int, Rgba), int[]> glowCuts = new System.Collections.Generic.Dictionary<(int, Rgba), int[]>();
        /// <summary>A living flame standing on (x, y), with its glow that flickers. Its light on the stone is <see cref="FireLight"/>.</summary>
        private void Flame(float x, float y, int w, int h, int tongues = 1, int glowR = 0, bool embers = false)
        {
            if (!flameCuts.TryGetValue((w, h, tongues), out var cut)) { cut = new int[6]; for (var f = 0; f < 6; f++) { var px = FlamePx(w, h, f, tongues, flameRamp); cut[f] = Sprite(w, h, (i, j) => px[j * w + i]); } flameCuts[(w, h, tongues)] = cut; }
            if (glowR > 0) Glow(x, y - h * 0.4f, glowR, fire, 0.26f); img.Pieces.Add(new Piece { Frames = cut, X = x - w / 2f, Y = y - h, Fps = dice.F(10, 12.5f), Phase = dice.F() * 6 }); for (var k = 0; k < Math.Max(1, w / 3); k++) Emit(x - w / 3f + k * 3, y - h * 0.4f, fire, 0.5f);
            if (embers) Air(new EmitterConfig { Rate = 2.4f, Lifetime = (0.9f, 2f), Area = (x - w / 2f, y - h, w, 3), Vx = (-5, 5), Vy = (-34, -16), Gravity = -5, Wobble = 9, Colors = new[] { flameRamp[4], flameRamp[3], flameRamp[2], flameRamp[1] }, Capacity = 9 });
        }
        /// <summary>Light in the air, in rings, at three strengths.</summary>
        private void Glow(float x, float y, int r, Rgba c, float k, Piece.Kind how = Piece.Kind.Flicker, float period = 3.2f)
        {
            if (!glowCuts.TryGetValue((r, c), out var cut))
            {
                cut = new int[3]; for (var l = 0; l < 3; l++) { var lv = 0.72f + 0.2f * l; cut[l] = Sprite(r * 2, r * 2, (i, j) => { var d = Grain.Len(i + 0.5f - r, j + 0.5f - r) / r; if (d >= 1) return Rgba.Black; var v = (float)Math.Pow(1 - d, 1.9) * lv * k; v = (int)(v * 22 + Grain.Bayer(i, j)) / 22f; return c.Scaled(v); }); }
                glowCuts[(r, c)] = cut;
            }
            img.Pieces.Add(new Piece { How = how, Frames = cut, X = x - r, Y = y - r, Blend = Blend.Add, Phase = dice.F() * 9, Period = period });
        }
        private void Air(EmitterConfig c, bool behind = false, IRect? clip = null, float splash = 0) => img.Air.Add(new Cloudlet { Config = c, Behind = behind, Clip = clip, Seed = 11 + img.Air.Count * 7 + (int)(plan.Seed % 1000), Splash = splash });

        private void Candle(int cx, int y, int h, bool flame = true)
        {
            for (var j = y - h; j < y; j++) { Set(cx - 1, j, wax.Cold[j == y - h ? 9 : 6]); Set(cx, j, wax.Cold[j == y - h ? 7 : 4]); } Set(cx - 2, y - 1, wax.Cold[4]); Set(cx + 1, y - 1, wax.Cold[2]); if (h > 5) { Set(cx + 1, y - h + 2, wax.Cold[4]); Set(cx + 1, y - h + 3, wax.Cold[2]); }
            if (flame) Flame(cx, y - h, 4, h > 7 ? 9 : 7, 1, 13);
        }
        private void Candles(int cx, int y, int n, int spread) { for (var k = 0; k < n; k++) Candle(cx - spread / 2 + (n == 1 ? spread / 2 : k * spread / (n - 1)) + dice.I(-1, 1), y + dice.I(0, 1), dice.I(4, 10)); }
        private void Candelabra(int x, int top, int y)
        {
            for (var j = top + 9; j < y - 4; j++) { var hw = j == top + 24 || j == y - 14 ? 2 : 1; for (var k = -hw; k <= hw; k++) Set(x + k, j, iron.Cold[k < 0 ? 7 : k == 0 ? 5 : 3]); Set(x - hw - 1, j, Ink); Set(x + hw + 1, j, Ink); }
            for (var k = 0; k <= 9; k++) { var j = y - 5 + (int)(k / 2.3f); Set(x - k, j, iron.Cold[5]); Set(x + k, j, iron.Cold[3]); Set(x - k, j - 1, Ink); Set(x + k, j - 1, Ink); Set(x - k, j + 1, Ink); Set(x + k, j + 1, Ink); }
            foreach (var (ax, ay) in new[] { (-8, 3), (0, -2), (8, 3) })
            {
                for (var s = 0; s <= 24; s++) { var t = s / 24f; int px = (int)Math.Round(x + ax * t), py = (int)Math.Round(top + 11 - (11 - ay) * Math.Pow(Math.Sin(t * Math.PI / 2), 0.8)); Set(px, py, iron.Cold[5]); Set(px, py + 1, Ink); }
                for (var k = -3; k <= 3; k++) { Set(x + ax + k, top + ay + 1, iron.Cold[6]); Set(x + ax + k, top + ay + 2, Ink); } Candle(x + ax + 1, top + ay + 1, 6);
            }
            Shadow(x, y, 9);
        }
        private void Sconce(int x, int y)
        {
            for (var j = 0; j < 7; j++) for (var k = -2; k <= 2; k++) if (!(j == 6 && k != 0) && !(Math.Abs(k) == 2 && (j == 0 || j == 5))) Set(x + k, y + 5 + j, iron.Cold[k < 0 ? 7 : 4]);
            for (var k = -4; k <= 4; k++) { Set(x + k, y + 3, iron.Cold[k < 0 ? 8 : 5]); Set(x + k, y + 4, iron.Cold[3]); } Set(x - 5, y + 3, Ink); Set(x + 5, y + 3, Ink); Set(x - 5, y + 2, iron.Cold[6]); Set(x + 5, y + 2, iron.Cold[4]); Flame(x, y + 3, 7, 13, 1, 24, true);
        }
        /// <summary>A bowl of fire on three legs.</summary>
        private void Brazier(int x, int y, int h = 24, int w = 9)
        {
            for (var j = 0; j < 7; j++) { var hw = w - j * j / 7; for (var k = -hw; k <= hw; k++) Set(x + k, y - h + j, j == 0 ? iron.Cold[8] : iron.Cold[k < -hw / 3 ? 6 : k < hw / 2 ? 4 : 2]); Set(x - hw - 1, y - h + j, Ink); Set(x + hw + 1, y - h + j, Ink); }
            for (var j = 7; j < h; j++) foreach (var s in new[] { -1, 0, 1 }) { var px = x + s * (2 + j * 6 / h); Set(px, y - h + j, iron.Cold[s < 0 ? 6 : 4]); Set(px + 1, y - h + j, Ink); if (j == h * 2 / 3) for (var k = -6; k <= 6; k++) Set(x + k, y - h + j, iron.Cold[4]); } Shadow(x, y, w + 2); Flame(x, y - h + 2, w * 2 - 2, 20, 3, 34, true);
        }
        private void Lantern(int x, int len, int from = 28)
        {
            for (var y = from; y < len; y++) { Set(x, y, iron.Cold[y % 4 < 2 ? 6 : 3]); if (y % 4 == 1) { Set(x - 1, y, iron.Cold[4]); Set(x + 1, y, iron.Cold[3]); } }
            for (var j = 0; j < 13; j++) for (var k = -4; k <= 4; k++) { var roof = j < 3; if (roof && Math.Abs(k) > j + 1 || !roof && Math.Abs(k) > 3) continue; var bar = roof || j == 12 || Math.Abs(k) == 3 || k == 0; Set(x + k, len + j, bar ? iron.Cold[k < 0 ? 6 : 3] : flameRamp[j < 7 ? 3 : 4]); if (!bar) Emit(x + k, len + j, fire, 0.35f); } Glow(x, len + 7, 26, fire, 0.3f);
        }
        private void Chain(int x, int y0, int y1, bool hook = false) { for (var y = y0; y < y1; y++) { var k = y % 5; if (k < 3) { Set(x - 1, y, iron.Cold[k == 0 ? 7 : 5]); Set(x + 1, y, iron.Cold[3]); if (k == 0 || k == 2) Set(x, y, iron.Cold[5]); else Set(x, y, Ink); } else { Set(x, y, iron.Cold[6]); Set(x - 1, y, Ink); Set(x + 1, y, Ink); } } if (hook) for (var a = 0; a < 9; a++) { var t = a * 0.5f; Set(x + 1 + (int)(3 * Math.Sin(t)), y1 + 3 - (int)(3 * Math.Cos(t)), iron.Cold[7]); } }

        // ------------------------------------------------------------------ things on the walls and on the floor

        private void Banner(int x, int y, int w, int h, Mat cloth, Rgba[] mark, int sign)
        {
            for (var k = -w - 2; k <= w + 2; k++) { Set(x + k, y - 1, iron.Cold[7]); Set(x + k, y, iron.Cold[4]); }
            for (var j = 1; j < h; j++) for (var k = -w; k <= w; k++)
            {
                var cut = h - (int)(Math.Abs(k) * 0.9f) < j - 0 && sign % 2 == 0 || sign % 2 == 1 && j > h - 8 + Math.Abs(Math.Abs(k) - w / 2); if (cut) continue; var fold = (float)Math.Sin(k * 1.15f + j * 0.04f + sign) * 0.12f + (Grain.Noise(k / 3f, j / 9f, sign) - 0.5f) * 0.14f; if (Math.Abs(k) == w || j == 1) fold += Math.Abs(k) == w ? -0.12f : 0.12f; Put(cloth, x + k, y + j, 0.06f + fold);
                if (Math.Abs(k) == w - 2) Set(x + k, y + j, mark[1], 0.8f);
            }
            var cy = y + h * 2 / 5; for (var j = -6; j <= 6; j++) for (var i = -6; i <= 6; i++) { if (Math.Abs(i) > w - 3) continue; var d = Grain.Len(i, j); var on = sign % 4 == 0 ? d < 5.4f && d > 3.4f || Math.Abs(i) < 1 && Math.Abs(j) < 6 : sign % 4 == 1 ? Math.Abs(i) + Math.Abs(j) < 6 && Math.Abs(i) + Math.Abs(j) > 3 || d < 1.5f : sign % 4 == 2 ? Math.Abs(i) == Math.Abs(j) || d < 2 : (Math.Abs(i) < 1.5f || j == -2 && Math.Abs(i) < 5) && Math.Abs(j) < 6; if (on) Set(x + i, cy + j, mark[i + j < 0 ? 3 : 2]); }
        }
        private void Roots(int x, int y, int len, Mat m) { for (var k = 0; k < len; k++) { y++; if (dice.Chance(0.3f)) x += dice.Chance(0.5f) ? -1 : 1; if (!Solid(x, y)) continue; Set(x, y, m.Cold[k < len * 0.6f ? 5 : 3]); Set(x + 1, y, Ink); if (dice.Chance(0.16f)) { Set(x - 1, y, m.Cold[7]); Set(x - 2, y + 1, m.Cold[6]); } } }
        private void Ivy(int x, int y, int h, int spread, Mat leaf) { for (var k = 0; k < h * spread / 5; k++) { var j = dice.I(0, h); var w = spread * (1 - j / (float)(h + 6)); int px = x + (int)dice.F(-w, w), py = y + j; if (!Solid(px, py) || !Solid(px + 1, py)) continue; var b = dice.F(-0.08f, 0.16f); Put(leaf, px, py, b + 0.1f); Put(leaf, px + 1, py, b); Put(leaf, px, py + 1, b - 0.08f); if (dice.Chance(0.4f)) Set(px + 1, py + 1, Ink); } }
        private static readonly string[] SkullMap = { ".XXXX.", "XXXXXX", "XooXoo", "XooXoo", "XXX.XX", ".XxXx." };
        private void Skull(int x, int y, float b, bool soul)
        {
            for (var j = 0; j < 6; j++) for (var i = 0; i < 6; i++) { var c = SkullMap[j][i]; if (c == '.') continue; if (c == 'o') Set(x + i, y + j, Ink); else Put(bone, x + i, y + j, b + (j == 0 ? 0.12f : 0) - i * 0.02f - (c == 'x' ? 0.12f : 0)); }
            for (var i = 0; i < 6; i++) if (Solid(x + i, y + 6)) Set(x + i, y + 6, Ink); if (soul) { Glow(x + 2, y + 3, 5, cyan[2], 0.8f, Piece.Kind.Breathe, dice.F(3, 5)); Set(x + 2, y + 3, cyan[2]); Set(x + 5, y + 3, cyan[1]); }
        }
        private void Bone(int x, int y, int len, float slope) { for (var k = 0; k < len; k++) { int px = x + k, py = (int)Math.Round(y + k * slope); var end = k < 2 || k >= len - 2; Set(px, py - 1, end ? Lit(bone, px, py, 0.2f) : Ink); Put(bone, px, py, 0.08f); Set(px, py + 1, end ? Lit(bone, px, py, -0.1f) : Ink); } }
        /// <summary>A crystal: a prism of three faces that ends in a point; it is magic, so it gives light.</summary>
        private void Crystal(float x, float y, float ang, float len, float w, Rgba[] c, float light)
        {
            float ux = (float)Math.Cos(ang), uy = (float)Math.Sin(ang), nx = -uy, ny = ux; var r = (int)(len + w) + 2;
            for (var py = (int)y - r; py <= (int)y + r; py++) for (var px = (int)x - r; px <= (int)x + r; px++)
            {
                float dx = px + 0.5f - x, dy = py + 0.5f - y, a = dx * ux + dy * uy, s = dx * nx + dy * ny; if (a < -1.5f || a > len + 1) continue; var tip = Grain.Clamp01((len - a) / (w * 2.1f)); var hw = w * tip * (0.82f + 0.18f * Grain.Clamp01(a / 6)); var e = Math.Abs(s) - hw; if (e > 1.05f) continue; if (e > 0) { Set(px, py, Ink); continue; }
                var q = s / Math.Max(0.6f, hw); var lx = nx < 0 ? q : -q; var t = lx > 0.35f ? 3.4f : lx > -0.3f ? 2.1f : 1f; t += (Grain.Bayer(px, py) - 0.5f) * 0.8f + (a / len - 0.4f) * 1.3f; if (Math.Abs(lx - 0.35f) < 0.9f / Math.Max(1f, hw)) t += 1.1f; Set(px, py, c[Math.Max(0, Math.Min(c.Length - 1, (int)t))]); if (light > 0) Emit(px, py, c[c.Length - 2], light * 0.12f);
            }
        }
        private void Cluster(int x, int y, int n, float size, Rgba[] c, float light, float up = -1.5708f, float fan = 0.9f)
        {
            for (var k = 0; k < n; k++) { var t = n == 1 ? 0 : k / (float)(n - 1) * 2 - 1; if (k % 2 == 1) t = -t; Crystal(x + t * size * 0.55f, y + 1, up + t * fan + dice.F(-0.12f, 0.12f), size * dice.F(0.5f, 1f) * (1 - Math.Abs(t) * 0.35f), size * dice.F(0.11f, 0.17f) + 1, c, light); }
            if (light > 0) { ColdLight(x, y - size * 0.3f, size * 2.2f, 0.2f * light); Glow(x, y - size * 0.4f, (int)(size * 0.95f) + 6, c[c.Length - 2], 0.22f * light, Piece.Kind.Breathe, dice.F(3, 6)); }
        }
        private void Icicles(int x0, int x1, Func<int, int> top, Mat m, float lenMax, int near = 2, int apart = 7) { for (var x = x0; x < x1; x += dice.I(near, apart)) { int len = (int)(lenMax * dice.F(0.25f, 1f) * dice.F(0.5f, 1f)), w = Math.Max(1, len / 8), y0 = top(x); for (var j = 0; j < len; j++) { var hw = (int)(w * (1 - j / (float)len)); for (var k = -hw; k <= hw; k++) if (Solid(x + k, y0 + j)) Put(m, x + k, y0 + j, k <= -hw ? 0.34f : k < hw ? 0.16f : -0.02f); if (Solid(x + hw + 1, y0 + j)) Set(x + hw + 1, y0 + j, Ink); } } }
        private void Spikes(int x0, int x1, Func<int, int> at, Mat m, float lenMax, bool up, Func<int, bool> keep = null)
        {
            for (var x = x0; x < x1; x += dice.I(7, 22))
            {
                if (keep != null && !keep(x)) continue; var len = (int)(lenMax * dice.F(0.3f, 1f)); var w = 2 + len / 5; var y0 = at(x); for (var j = 0; j < len; j++) { var hw = w * (float)Math.Pow(1 - j / (float)len, 1.25) + Grain.Noise(x, j / 3f, 5) * 1.4f; var y = up ? y0 - j : y0 + j; for (var k = -(int)hw; k <= (int)hw; k++) { var t = k / Math.Max(1, hw); Put(m, x + k, y, 0.14f - 0.26f * (t + 0.35f) * (t + 0.35f) + (Grain.Noise((x + k) / 2f, j / 4f, x) - 0.5f) * 0.16f); } Set(x - (int)hw - 1, y, Ink); Set(x + (int)hw + 1, y, Ink); }
            }
        }
        private void Mushroom(int x, int y, int h, Rgba[] cap)
        {
            for (var j = 0; j < h; j++) { Set(x, y - j, bone.Cold[7]); Set(x + 1, y - j, bone.Cold[4]); Set(x - 1, y - j, Ink); Set(x + 2, y - j, Ink); } var w = 3 + h / 3; for (var j = 0; j < w; j++) { var hw = (int)(w * Math.Sqrt(1 - (w - 1 - j) / (float)w * ((w - 1 - j) / (float)w))) ; for (var k = -hw; k <= hw + 1; k++) { var dot = Grain.Hash(x + k, j, 5) > 0.86f; Set(x + k, y - h - w + 1 + j, dot ? cap[4] : cap[k < 0 && j < w * 0.7f ? 3 : j == w - 1 ? 1 : 2]); Emit(x + k, y - h - w + 1 + j, cap[3], 0.1f); } Set(x - hw - 1, y - h - w + 1 + j, Ink); Set(x + hw + 2, y - h - w + 1 + j, Ink); } Glow(x, y - h, 10 + h, cap[2], 0.26f, Piece.Kind.Breathe, dice.F(3, 6));
        }
        private void Books(int x, int y, int n, Mat[] cloth) { for (var k = 0; k < n; k++) { int w = dice.I(6, 10), ox = dice.I(-2, 2); var m = cloth[dice.I(0, cloth.Length - 1)]; Box(m, x - w + ox, y - 3, x + w + ox, y, 0.08f); for (var j = -2; j < -1; j++) for (var i = x + ox + w - 3; i < x + ox + w; i++) Set(i, y + j, wax.Cold[6]); y -= 4; } }
        private void Urn(int x, int y, int h, Mat m, Rgba[] band) { for (var j = 0; j < h; j++) { var t = j / (float)(h - 1); var hw = (int)(h * 0.36f * (t < 0.12f ? 0.62f : t < 0.22f ? 0.45f : (float)Math.Sin(0.5 + (t - 0.2f) * 2.7f))); for (var k = -hw; k <= hw; k++) { var q = k / (float)Math.Max(1, hw); Put(m, x + k, y - h + j, 0.2f - 0.3f * (q + 0.35f) * (q + 0.35f)); if (j == h / 2 || j == h / 2 + 2) Set(x + k, y - h + j, band[q < 0 ? 3 : 1], 0.9f); } Set(x - hw - 1, y - h + j, Ink); Set(x + hw + 1, y - h + j, Ink); } Shadow(x, y, h / 3 + 2); }
        private void Sword(int x, int y, int h) { for (var j = 0; j < h; j++) { var blade = j > h / 4; if (blade) { Set(x - 1, y - h + j, iron.Cold[9]); Set(x, y - h + j, iron.Cold[6]); Set(x + 1, y - h + j, iron.Cold[4]); Set(x - 2, y - h + j, Ink); Set(x + 2, y - h + j, Ink); } else Set(x, y - h + j, iron.Cold[3]); } for (var k = -4; k <= 4; k++) { Set(x + k, y - h + h / 4, Hex("8a6a3a")); Set(x + k, y - h + h / 4 + 1, Ink); } Set(x, y - h - 1, Hex("d6a24c")); Shadow(x, y, 5); }
        /// <summary>A glyph of light cut in the stone.</summary>
        private void Rune(int x, int y, int g, Rgba[] c, float k = 0.5f) { var rows = new[] { "X.X.X.X.X", "XXXX..XXX", ".X.XXX.X.", "X..XXX..X", "XX.X.X.XX", "X.XXXXX.X", ".XXX.XXX.", "XXX.X.X.X" }[g & 7]; for (var j = 0; j < 3; j++) for (var i = 0; i < 3; i++) if (rows[j * 3 + i] == 'X') { Set(x + i, y + j, c[j == 0 ? 3 : 2]); Emit(x + i, y + j, c[2], k); } }
        /// <summary>A circle of runes on the floor, seen from the side: it breathes.</summary>
        private void Circle(int cx, int cy, int r, Rgba[] c)
        {
            for (var a = 0; a < r * 7; a++) { var t = a / (r * 7f) * 6.2832f; foreach (var q in new[] { 1f, 0.8f }) { int x = (int)(cx + Math.Cos(t) * r * q), y = (int)(cy + Math.Sin(t) * r * q * 0.3f); if (q < 1 && a % 5 > 2) continue; Set(x, y, c[q == 1 ? 2 : 1]); Emit(x, y, c[2], 0.16f); } }
            for (var k = 0; k < 9; k++) { var t = k / 9f * 6.2832f; Rune((int)(cx + Math.Cos(t) * r * 0.9f) - 1, (int)(cy + Math.Sin(t) * r * 0.27f) - 1, k * 3 + 1, c, 0.4f); } Glow(cx, cy, Math.Min(60, r), c[2], 0.14f, Piece.Kind.Breathe, 4.4f);
        }
        private void Puddle(int cx, int cy, int rx, int ry) { for (var y = cy - ry - 1; y <= cy + ry + 1; y++) for (var x = cx - rx - 2; x <= cx + rx + 2; x++) { float dx = (x + 0.5f - cx) / rx, dy = (y + 0.5f - cy) / ry, d = dx * dx + dy * dy + (Grain.Noise(x / 4f, y / 2f, cx) - 0.5f) * 0.5f; if (d > 1 || !Solid(x, y)) continue; Set(x, y, d > 0.8f ? Rgba.Lerp(Ink, skyRamp?[1] ?? Ink, 0.4) : (skyRamp ?? cyan)[Tone(x, y, 0.2f + 0.4f * (1 - d), (skyRamp ?? cyan).Length, 0.8f)]); } for (var k = -2; k <= 2; k++) Set(cx + 4 + k, cy, moon); }
        private void Webs(int x, int y, int dir) { var c = Rgba.Lerp(bone.Cold[6], bone.Cold[3], 0.4); foreach (var a in new[] { 0.15f, 0.6f, 1.1f, 1.45f }) for (var r = 0; r < 14; r++) Set(x + dir * (int)Math.Round(Math.Cos(a) * r), y + (int)Math.Round(Math.Sin(a) * r), c, 0.7f); foreach (var r in new[] { 6, 11 }) for (var a = 0.1f; a < 1.5f; a += 0.1f) Set(x + dir * (int)Math.Round(Math.Cos(a) * r), y + (int)Math.Round(Math.Sin(a) * r + Math.Sin(a * 2) * 1.2), c, 0.6f); }
        private void Rubble(int cx, int y, int n, Mat m) { for (var k = 0; k < n; k++) { int w = dice.I(3, 8), h = dice.I(3, 6), x = cx + dice.I(-n * 3, n * 3), b = y + dice.I(-2, 4); for (var j = 0; j < h; j++) for (var i = 0; i < w; i++) { if ((i == 0 || i == w - 1) && (j == 0 || j == h - 1)) continue; Put(m, x + i, b - h + j, 0.08f + (j == 0 ? 0.16f : j == h - 1 ? -0.12f : 0) - i * 0.03f); } for (var i = 0; i < w; i++) Set(x + i, b, Ink); for (var j = 1; j < h - 1; j++) { Set(x - 1, b - h + j, Ink); Set(x + w, b - h + j, Ink); } } }

        // ------------------------------------------------------------------ machines

        private float GearAt(float dx, float dy, float r, int teeth, int spokes, float turn, out float rim)
        {
            var d = Grain.Len(dx, dy); var a = (float)Math.Atan2(dy, dx) + turn; var tooth = Grain.Mod(a * teeth / 6.2832f, 1f); var outer = r + (tooth > 0.22f && tooth < 0.78f ? r * 0.09f + 1.5f : 0); rim = d - outer; if (d > outer) return -1; if (d < r * 0.13f) return -1; if (d < r * 0.3f || d > r * 0.74f) return d / r;
            var sp = Grain.Mod(a * spokes / 6.2832f, 1f); return Math.Abs(sp - 0.5f) * d * 6.2832f / spokes < r * 0.09f + 0.8f ? d / r : -1;
        }
        /// <summary>A gear that turns: every frame is a whole drawing, and after one spoke it is the first one again.</summary>
        private void Gear(int cx, int cy, int r, int spokes, Mat m, float secondsPerTurn, bool behind = false)
        {
            int teeth = spokes * Math.Max(2, r * 2 / (spokes * 3) + 1), frames = Math.Max(6, Math.Min(16, 96 / spokes)), n = r + r / 9 + 3; var cut = new int[frames]; var b = 0.5f + (cy < FloorY ? amb[Math.Max(0, Math.Min(H - 1, cy)) * W + Math.Max(0, Math.Min(W - 1, cx))] - 0.42f : 0);
            for (var f = 0; f < frames; f++)
            {
                var turn = f / (float)frames * 6.2832f / spokes * Math.Sign(secondsPerTurn);
                cut[f] = Sprite(n * 2, n * 2, (i, j) =>
                {
                    float dx = i + 0.5f - n, dy = j + 0.5f - n; var q = GearAt(dx, dy, r, teeth, spokes, turn, out _); if (q < 0) { foreach (var (ox, oy) in new[] { (-1, 0), (1, 0), (0, -1), (0, 1) }) if (GearAt(dx + ox, dy + oy, r, teeth, spokes, turn, out _) >= 0) return Ink; return Rgba.Clear; }
                    var s = b + (GearAt(dx - 1, dy - 1, r, teeth, spokes, turn, out _) < 0 ? 0.24f : GearAt(dx + 1, dy + 1, r, teeth, spokes, turn, out _) < 0 ? -0.2f : 0) - (dx + dy) / r * 0.06f + (q > 0.72f && q < 0.77f ? -0.12f : 0); return m.Cold[Tone(i, j, s, 10, 0.5f)];
                });
            }
            img.Pieces.Add(new Piece { Frames = cut, X = cx - n, Y = cy - n, Fps = frames * spokes / Math.Abs(secondsPerTurn), Behind = behind });
        }
        /// <summary>Something that falls without end (water, lava, sand): a strip that slides down behind its lips.</summary>
        private void Fall(int x, int y0, int y1, int w, Rgba[] c, float speed, bool light)
        {
            const int h = 64; int s0 = dice.Next();
            float N(int i, int j) { var v = 0f; for (var o = 0; o < 2; o++) { var p = h / (o == 0 ? 16f : 6.4f); float yy = j / p, f = yy - (int)yy; var k = (int)(h / p); f = f * f * (3 - 2 * f); float a = Grain.Noise(i / (o == 0 ? 2.4f : 1.3f), 0.5f + (int)yy % k * 7, s0 + o), b = Grain.Noise(i / (o == 0 ? 2.4f : 1.3f), 0.5f + ((int)yy + 1) % k * 7, s0 + o); v += (a + (b - a) * f) * (o == 0 ? 0.65f : 0.35f); } return v; }
            var s = Strip(w, h, (i, j) => { var e = Math.Min(i, w - 1 - i); var v = N(i, j) + (e == 0 ? -0.24f : e == 1 ? -0.08f : 0.03f); return c[Math.Max(0, Math.Min(c.Length - 1, (int)(v * (c.Length + 1.4f) - 0.7f + (Grain.Bayer(i, j) - 0.5f) * 0.6f)))]; });
            img.Pieces.Add(new Piece { How = Piece.Kind.Slide, Frames = new[] { s }, X = x - w / 2, Y = y0, Vy = speed, Clip = new IRect(x - w / 2, y0, w, y1 - y0) }); if (light) for (var y = y0; y < y1; y += 2) for (var i = 0; i < w; i += 2) Emit(x - w / 2 + i, y, c[c.Length - 2], 0.2f);
        }
        private void Fog(int y, int h, float speed, Rgba c, float a = 0.55f)
        {
            const int w = 320; int s0 = dice.Next(); float N(int i, int j) { float f = i / (float)w; float A(float o) => Grain.Fbm(i / 34f + o, j / 9f, s0); return A(0) * (1 - f) + A(-w / 34f) * f; }
            var s = Strip(w, h, (i, j) => { var v = (N(i, j) - 0.42f) * 3f * (float)Math.Sin(Math.PI * (j + 0.5f) / h) * a; return Grain.Bayer(i, j) < v ? c.WithAlpha(120) : v > 0.12f ? c.WithAlpha((int)(v * 60)) : Rgba.Clear; }); img.Pieces.Add(new Piece { How = Piece.Kind.Slide, Frames = new[] { s }, Y = y, Vx = speed, Clip = new IRect(0, y, W, h) });
        }

        // ------------------------------------------------------------------ the air of each place

        private void Dust(float x, float y, float w, float h, Rgba c, float rate = 4) => Air(new EmitterConfig { Rate = rate, Lifetime = (3f, 6f), Area = (x, y, w, h), Vx = (-3, 5), Vy = (-3, 3), Wobble = 4, Colors = new[] { c.Scaled(0.6), c, c, c.Scaled(0.6) }, Capacity = (int)(rate * 5) + 4 });
        private void Souls(float x, float y, float w, Rgba[] c, float rate = 2.4f) => Air(new EmitterConfig { Rate = rate, Lifetime = (1.8f, 3.6f), Area = (x, y, w, 8), Vx = (-3, 3), Vy = (-15, -7), Wobble = 7, Colors = new[] { c[1], c[2], c[3], c[2], c[1] }, Capacity = (int)(rate * 4) + 3 });
        private void Snow(float rate, IRect? clip = null, bool behind = false, float wind = -9) => Air(new EmitterConfig { Rate = rate, Lifetime = (7f, 11f), Area = (0, 20, W + 80, 6), Vx = (wind - 5, wind + 5), Vy = (13, 27), Wobble = 8, Colors = new[] { new Rgba(226, 232, 255), new Rgba(190, 204, 240) }, Capacity = (int)(rate * 9) + 10, FloorY = behind ? (float?)null : 212 }, behind, clip);
        private void Ashes(float rate) { Air(new EmitterConfig { Rate = rate, Lifetime = (5f, 9f), Area = (0, 26, W, 120), Vx = (3, 11), Vy = (3, 13), Wobble = 8, Colors = new[] { new Rgba(110, 96, 104), new Rgba(82, 70, 80) }, Capacity = (int)(rate * 7) + 6 }); Air(new EmitterConfig { Rate = rate * 0.8f, Lifetime = (1.6f, 3.4f), Area = (0, 146, W, 60), Vx = (-6, 10), Vy = (-30, -12), Wobble = 12, Colors = new[] { flameRamp[4], flameRamp[3], flameRamp[2], flameRamp[1] }, Capacity = (int)(rate * 3) + 5 }); }
        private void Bubbles(float x, float w, float rate, Rgba[] c) => Air(new EmitterConfig { Rate = rate, Lifetime = (3.5f, 6f), Area = (x, 190, w, 20), Vx = (-2, 2), Vy = (-34, -20), Wobble = 10, Colors = new[] { c[2], c[3], c[3] }, Capacity = (int)(rate * 6) + 3 });
        private void Fireflies(float rate, Rgba[] c) => Air(new EmitterConfig { Rate = rate, Lifetime = (2.5f, 5f), Area = (10, 70, W - 20, 130), Vx = (-7, 7), Vy = (-6, 4), Wobble = 14, Colors = new[] { c[1], c[3], c[4], c[2], c[4], c[1] }, Capacity = (int)(rate * 5) + 4 });
        private void Leaves(float rate, Rgba[] c) => Air(new EmitterConfig { Rate = rate, Lifetime = (6f, 9f), Area = (0, 24, W + 60, 10), Vx = (-22, -8), Vy = (12, 24), Wobble = 20, Colors = c, Capacity = (int)(rate * 8) + 4, Length = 1, FloorY = 208 });
        private void Drip(int x, int y, int floor) => Air(new EmitterConfig { Rate = 0.4f, Lifetime = (3f, 3f), Area = (x, y, 1, 1), Gravity = 380, Colors = new[] { cyan[3], cyan[2] }, Length = 2, FloorY = floor, BurstOnFloor = 3, Capacity = 4 }, false, null, 1);
    }
}
