using System;

namespace LastWish.Presentation
{
    /// <summary>What is seen through the openings: the sky, what stands on the horizon and what crosses it.</summary>
    internal sealed partial class PlacePainter
    {
        private enum Heaven { Night, Aurora, Nebula, Ember, Storm, Dusk, Deep, Mist }
        private enum Horizon { None, Graves, Peaks, City, Pines, Sea, Dunes, Spires, Volcano, Isles }

        private Rgba[] skyRamp; private void Sky1(int x, int y, Rgba c) { if ((uint)x < W && (uint)y < FloorY) sky[y * W + x] = c; }
        private Rgba[] HeavenRamp(Heaven h)
        {
            switch (h)
            {
                case Heaven.Aurora: return Ramp(9, "070a18", "0c1730", "123050", "1c5068", "2f7f86");
                case Heaven.Nebula: return Ramp(9, "06040e", "120a28", "2a1150", "57207c", "9a3fa8");
                case Heaven.Ember: return Ramp(9, "0d0409", "2a0a12", "5a1618", "a2341c", "e8792e");
                case Heaven.Storm: return Ramp(9, "070910", "0f1420", "1b2436", "2d3a52", "4c5d7c");
                case Heaven.Dusk: return Ramp(9, "120a24", "2c1440", "5c2352", "a8445a", "f08c62");
                case Heaven.Deep: return Ramp(9, "04101c", "072538", "0c4458", "17707c", "46b0a8");
                case Heaven.Mist: return Ramp(9, "0a1016", "14202a", "233642", "3b5560", "64838a");
                default: return Ramp(9, "0b0817", "100c20", "1b1436", "271d4a", "3b2f6c");
            }
        }

        /// <summary>Paints the sky between x0 and x1. <paramref name="land"/> is where the ground of the horizon starts.</summary>
        private void Outside(Heaven kind, Horizon far, int x0, int x1, int land, float mx, float my, int mr, int y0 = 0)
        {
            x0 = Math.Max(0, x0); x1 = Math.Min(W, x1); y0 = Math.Max(0, y0); skyRamp = HeavenRamp(kind); int seed = dice.Next(); var n = skyRamp.Length; var hot = kind == Heaven.Ember || kind == Heaven.Dusk;
            for (var y = y0; y < FloorY; y++) for (var x = x0; x < x1; x++)
            {
                var v = Grain.Clamp01((y - 28) / (float)Math.Max(20, land - 28)); var b = 0.10f + 0.5f * (float)Math.Pow(v, hot ? 1.9 : 1.4);
                if (kind == Heaven.Deep) b = 0.62f - 0.5f * v + 0.16f * Math.Max(0, (float)Math.Sin((x + y * 0.55f) / 23f + 2.6f * Grain.Noise(x / 70f, 2, seed))) * (1 - v);
                else if (kind == Heaven.Nebula) { var c = Grain.Fbm(x / 52f + y / 90f, y / 26f, seed); b = 0.08f + 0.95f * Grain.Clamp01(c - 0.36f) + 0.1f * v; }
                else if (kind == Heaven.Storm || kind == Heaven.Mist) b += (Grain.Fbm(x / 60f, y / 13f, seed) - 0.45f) * 0.55f;
                else if (hot) b += (Grain.Fbm(x / 70f, y / 7f, seed) - 0.5f) * 0.22f;
                if (mr > 0) { var md = Grain.Len(x - mx, (y - my) * 1.1f); b += 0.42f * (float)Math.Pow(Grain.Clamp01(1 - md / (mr * 5f)), 1.2); }
                sky[y * W + x] = skyRamp[Tone(x, y, b, n, 0.7f)];
            }
            if (kind != Heaven.Deep && kind != Heaven.Mist)
            {
                var count = (x1 - x0) * (kind == Heaven.Nebula ? 3 : hot || kind == Heaven.Storm ? 1 : 2) / 12;
                for (var k = 0; k < count; k++)
                {
                    int x = dice.I(x0, x1 - 1), y = dice.I(y0 + 2, Math.Max(y0 + 3, land - 14)); if (mr > 0 && Grain.Len(x - mx, y - my) < mr * 2.2f) continue; Sky1(x, y, dice.Chance(0.3f) ? new Rgba(226, 220, 255) : Rgba.Lerp(moon, skyRamp[5], 0.4)); if (img.Stars.Count < 26 && dice.Chance(0.4f)) img.Stars.Add((x, y));
                }
            }
            if (mr > 0) Moon(mx, my, mr, kind, seed);
            Land(far, kind, x0, x1, land, mx, seed);
            if (kind == Heaven.Storm) img.Storm = dice.F(7, 11);
        }

        private void Moon(float mx, float my, int r, Heaven kind, int seed)
        {
            int cx = (int)mx, cy = (int)my; var eclipse = kind == Heaven.Nebula && plan.Lap % 2 == 0 || kind == Heaven.Ember && dice.Chance(0.35f); Rgba lo = kind == Heaven.Ember ? C("8f2419") : Rgba.Lerp(moon, skyRamp[6], 0.45), mid = kind == Heaven.Ember ? C("e8792e") : moon, hi = kind == Heaven.Ember ? C("ffd47a") : Rgba.Lerp(moon, Rgba.White, 0.7);
            for (var j = -r - 1; j <= r + 1; j++) for (var i = -r - 1; i <= r + 1; i++)
            {
                var d = Grain.Len(i + 0.5f, j + 0.5f); if (d > r) continue; int x = cx + i, y = cy + j;
                if (eclipse) { Sky1(x, y, d > r - 1.6f ? hi : skyRamp[0]); if (d > r - 2) EmitFar(x, y, mid, 0.5f); continue; }
                float b = 0.72f + 0.35f * (i + 0.5f) / r - 0.15f * (j + 0.5f) / r; var pit = Grain.Noise(i / (r / 3f) + 4, j / (r / 3f) + 9, seed); if (pit > 0.6f) b -= 0.26f; if (r > 16 && Grain.Noise(i / 4f, j / 4f, seed + 1) > 0.74f) b -= 0.16f;
                Sky1(x, y, d > r - 1 && i < 0 ? lo : b > 0.96f ? Rgba.White : b > 0.62f ? hi : b > 0.36f ? mid : lo); EmitFar(x, y, mid, (0.12f + 0.1f * Grain.Clamp01(b)) * Math.Min(1, 8f / r));
            }
        }

        private float Ridge(int x, int seed, float size, float amp) => (Grain.Noise(x / size, 0, seed) - 0.5f) * 2 * amp + (Grain.Noise(x / size * 3.1f, 1, seed) - 0.5f) * amp * 0.7f;
        /// <summary>Silhouettes one behind the other, each darker, with the moon on their edge.</summary>
        private void Land(Horizon kind, Heaven sk, int x0, int x1, int land, float mx, int seed)
        {
            if (kind == Horizon.None) return; Rgba back = Rgba.Lerp(skyRamp[3], skyRamp[1], 0.35), midC = Rgba.Lerp(skyRamp[1], Ink, 0.25), near = Rgba.Lerp(skyRamp[0], Ink, 0.55), edge = Rgba.Lerp(skyRamp[5], moon, 0.5), haze = skyRamp[4];
            void Fill(Func<int, float> top, Rgba c, Rgba rim, float rimA) { for (var x = x0; x < x1; x++) { var t = (int)top(x); for (var y = Math.Max(0, t); y < FloorY; y++) Sky1(x, y, c); if (Grain.Bayer(x, t) < rimA) Sky1(x, t, rim); } }
            void Haze(int y, int h, float k) { for (var j = 0; j < h; j++) for (var x = x0; x < x1; x++) if (Grain.Bayer(x, y + j) < k * (1 - Math.Abs(j - h / 2f) / (h / 2f))) Sky1(x, y + j, haze); }
            void Tower(int cx, int w, int top, int baseY, Rgba c, bool roof, float lights)
            {
                for (var y = top; y < baseY; y++) for (var x = cx - w; x <= cx + w; x++) { if (x < x0 || x >= x1) continue; Sky1(x, y, x == cx + w && mx > cx || x == cx - w && mx <= cx ? Rgba.Lerp(c, edge, 0.6) : c); }
                if (roof) for (var j = 0; j < w * 3; j++) { var hw = w + 1 - j / 3; for (var x = cx - hw; x <= cx + hw; x++) if (x >= x0 && x < x1) Sky1(x, top - 1 - j, x == cx + hw && mx > cx ? edge : c); }
                else for (var x = cx - w - 1; x <= cx + w + 1; x++) if ((x - cx + w + 1) % 3 != 2 && x >= x0 && x < x1) { Sky1(x, top - 1, c); Sky1(x, top - 2, c); Sky1(x, top, c); }
                for (var k = 0; k < 6; k++) if (dice.Chance(lights)) { int x = cx + dice.I(-w + 1, w - 1), y = dice.I(top + 3, Math.Max(top + 4, baseY - 4)); if (x < x0 || x >= x1) continue; Sky1(x, y, Hex("f2b35e")); Sky1(x, y + 1, Hex("a8603a")); EmitFar(x, y, new Rgba(255, 158, 84), 0.7f); }
            }
            switch (kind)
            {
                case Horizon.Graves:
                    Fill(x => land + Ridge(x, seed, 34, 3), back, haze, 0.8f); Haze(land + 2, 8, 0.5f); for (var k = 0; k < 2; k++) Tower(dice.I(x0 + 8, x1 - 8), 4, land - 8, land + 6, midC, true, 0.4f);
                    Fill(x => land + 9 + Ridge(x, seed + 2, 40, 3), near, edge, 0.25f);
                    for (var x = x0 + dice.I(2, 9); x < x1; x += dice.I(9, 22)) { var b = (int)(land + 9 + Ridge(x, seed + 2, 40, 3)); var t = dice.I(0, 2); for (var j = 0; j < 6; j++) for (var i = 0; i < 4; i++) { var on = t == 0 ? i == 1 || j == 1 && i < 3 : t == 1 ? j > 0 || i == 1 || i == 2 : i == 1 || i == 2 || j > 3; if (on) Sky1(x + i, b - 5 + j, i == (t == 0 && j != 1 ? 1 : t == 0 ? 2 : 3) ? edge : near); } }
                    break;
                case Horizon.Peaks: case Horizon.Volcano: case Horizon.Spires:
                    {
                        void Mountain(float cx, float h, float w, Rgba c, Rgba lit, float snow, int s)
                        {
                            for (var x = Math.Max(x0, (int)(cx - w)); x < Math.Min(x1, cx + w); x++)
                            {
                                var a = Math.Min(1, Math.Abs(x - cx) / w); var top = kind == Horizon.Spires ? land + 14 - h * (float)Math.Pow(1 - a, 2.2) : land + 14 - h * (1 - a) + Ridge(x, s, 9, 3) * (0.3f + a);
                                if (kind == Horizon.Volcano && a < 0.14f) top = Math.Max(top, land + 14 - h * 0.87f); for (var y = Math.Max(0, (int)top); y < FloorY; y++) { var side = x + Ridge(y, s + 3, 6, 5) > cx == mx > cx; var ice = y - top < snow * h * (0.6f + Grain.Noise(x / 3f, y / 5f, s)); Sky1(x, y, ice ? side ? lit : Rgba.Lerp(c, lit, 0.45) : side ? Rgba.Lerp(c, lit, 0.22) : c); }
                            }
                        }
                        var white = Rgba.Lerp(moon, skyRamp[5], 0.35); Fill(x => land + 8 + Ridge(x, seed, 50, 4), back, haze, 0.4f);
                        if (kind == Horizon.Volcano)
                        {
                            float cx = Math.Max(x0 + 40, Math.Min(x1 - 40, mx + dice.Pick(-70, 70))), h = 62; Mountain(cx, h, 92, midC, Rgba.Lerp(midC, skyRamp[6], 0.6), 0, seed + 5); var top = land + 14 - h * 0.87f;
                            for (var k = -9; k <= 9; k++) { Sky1((int)cx + k, (int)top, Hex("ffd47a")); Sky1((int)cx + k, (int)top + 1, Hex("d9531e")); EmitFar(cx + k, top, new Rgba(255, 130, 50), 1.1f); }
                            for (var r = 0; r < 4; r++) { float x = cx - 6 + r * 4, dir = (r - 1.5f) * 0.35f; for (var y = top; y < land + 12; y++) { x += dir * (0.4f + Grain.Hash((int)y, r, seed) * 1.2f); Sky1((int)x, (int)y, Hex(r % 2 == 0 ? "f5973a" : "d9531e")); Sky1((int)x + 1, (int)y, Hex("8f2419")); if (((int)y & 1) == 0) EmitFar(x, y, new Rgba(255, 110, 40), 0.5f); } }
                        }
                        else for (var k = 0; k < 2 + (x1 - x0) / 70; k++) { var d = k < (x1 - x0) / 90 + 1; Mountain(dice.F(x0, x1), dice.F(28, 58) * (d ? 1 : 0.7f), kind == Horizon.Spires ? dice.F(9, 20) : dice.F(34, 62), d ? Rgba.Lerp(back, midC, 0.4) : midC, white, kind == Horizon.Spires ? 0.9f : 0.42f, seed + k * 7); }
                        Haze(land + 4, 12, 0.6f); break;
                    }
                case Horizon.City:
                    Fill(x => land + 6 + Ridge(x, seed, 40, 3), back, haze, 0.5f); for (var x = x0 + 4; x < x1; x += dice.I(8, 18)) Tower(x, dice.I(2, 4), land - dice.I(4, 26), land + 10, Rgba.Lerp(back, midC, 0.4), dice.Chance(0.55f), 0.12f); Haze(land, 10, 0.45f);
                    for (var x = x0 + dice.I(2, 14); x < x1; x += dice.I(20, 40)) Tower(x, dice.I(4, 8), land - dice.I(4, 34), FloorY, midC, dice.Chance(0.6f), 0.4f); Fill(x => land + 16 + Ridge(x, seed + 2, 30, 3), near, edge, 0.2f); break;
                case Horizon.Pines:
                    {
                        void Pine(int cx, int b, int h, Rgba c) { for (var j = 0; j < h; j++) { var hw = (int)((j % 7 + 2) * (0.3f + j / (float)h) * h / 34f); for (var x = cx - hw; x <= cx + hw; x++) if (x >= x0 && x < x1) Sky1(x, b - h + j, x == cx + (mx > cx ? hw : -hw) && Grain.Bayer(x, j) < 0.5f ? Rgba.Lerp(c, edge, 0.5) : c); } }
                        Fill(x => land + 4 + Ridge(x, seed, 40, 4), back, haze, 0.6f); for (var x = x0; x < x1; x += dice.I(5, 11)) Pine(x, land + 12, dice.I(16, 30), Rgba.Lerp(back, midC, 0.5)); Haze(land, 14, 0.55f); for (var x = x0; x < x1; x += dice.I(9, 20)) Pine(x, FloorY, dice.I(26, 52), near); break;
                    }
                case Horizon.Sea:
                    for (var y = land; y < FloorY; y++) for (var x = x0; x < x1; x++) { var d = y - land; var road = Math.Abs(x - mx) < 5 + d * 0.5f && Grain.Noise(x / 5f, y / 1.1f, seed) > 0.52f; var crest = Grain.Noise(x / (5f + d * 0.4f), y / 1.4f, seed + 1) > 0.74f; Sky1(x, y, road ? Rgba.Lerp(moon, Rgba.White, 0.3) : crest ? skyRamp[4] : d == 0 ? haze : Tone(x, y, 0.2f + d * 0.004f, 9, 0.8f) < 2 ? skyRamp[0] : skyRamp[1]); }
                    for (var k = 0; k < 2; k++) if (dice.Chance(0.6f)) { var cx = dice.I(x0, x1); for (var x = cx - 18; x < cx + 18; x++) if (x >= x0 && x < x1) for (var y = (int)(land - 12 * (float)Math.Pow(Math.Max(0, 1 - Math.Abs(x - cx) / 18f), 0.7) + Ridge(x, seed + k, 5, 2)); y < land + 1; y++) Sky1(x, y, midC); }
                    break;
                case Horizon.Dunes:
                    {
                        for (var k = 0; k < 1 + (x1 - x0) / 120; k++) { int cx = dice.I(x0 + 10, x1 - 10), h = dice.I(20, 44); for (var j = 0; j < h; j++) for (var i = -j; i <= j; i++) { var x = cx + i; if (x < x0 || x >= x1) continue; var side = i > j * 0.25f == mx > cx; Sky1(x, land + 8 - h + j, side ? j % 4 == 0 ? Rgba.Lerp(back, haze, 0.35) : Rgba.Lerp(back, haze, 0.7) : j % 4 == 0 ? midC : Rgba.Lerp(midC, back, 0.4)); } }
                        Fill(x => land + 4 + Ridge(x, seed, 70, 6), Rgba.Lerp(midC, back, 0.5), haze, 0.8f); Fill(x => land + 14 + Ridge(x, seed + 3, 90, 7), midC, edge, 0.5f); break;
                    }
                case Horizon.Isles:
                    for (var k = 0; k < 2 + (x1 - x0) / 80; k++)
                    {
                        float cx = dice.F(x0, x1), cy = dice.F(44, land), w = dice.F(12, 34), h = w * dice.F(0.6f, 1f); var c = Rgba.Lerp(skyRamp[3], moon, dice.F(0.04f, 0.2f)); for (var x = (int)(cx - w); x < cx + w; x++) { if (x < x0 || x >= x1) continue; var a = Math.Max(0, 1 - Math.Abs(x - cx) / w); int t = (int)(cy - a * 3 - Ridge(x, seed + k, 6, 1)), b = (int)(cy + h * (float)Math.Pow(a, 1.3) + Ridge(x, seed + k + 9, 4, 3) * a); for (var y = t; y < b; y++) Sky1(x, y, y < t + 1 ? edge : y < t + 3 ? Rgba.Lerp(c, haze, 0.4) : Grain.Noise(x / 2f, y / 5f, seed) > 0.62f ? Rgba.Lerp(c, haze, 0.18) : c); }
                        if (dice.Chance(0.5f)) for (var j = 0; j < w * 0.6f; j++) { Sky1((int)cx - 3, (int)cy - 3 - j, c); Sky1((int)cx - 2, (int)cy - 3 - j, edge); Sky1((int)cx + 4, (int)cy - 3 - j * 2 / 3, c); Sky1((int)cx + 5, (int)cy - 3 - j * 2 / 3, edge); }
                    }
                    break;
            }
        }

        // ------------------------------------------------------------------ what crosses the sky

        /// <summary>Clusters of puffs with a flat base and the moon on their backs, on a strip that repeats without a seam.</summary>
        private void Clouds(IRect clip, int y, float speed, float density = 1f, bool behind = true)
        {
            int cw = Math.Max(160, Math.Min(420, clip.W + 60)), ch = 30; var puffs = new System.Collections.Generic.List<(float x, float y, float r, float b)>(); var groups = Math.Max(1, (int)(cw / 80f * density));
            for (var g = 0; g < groups; g++) { float gx = dice.F(0, cw), gy = dice.F(7, 20), len = dice.F(22, 60); var n = dice.I(4, 8); for (var k = 0; k < n; k++) { var t = k / (float)(n - 1); var r = 3.5f + 4.5f * (float)Math.Sin(t * Math.PI) + dice.F() * 1.5f; puffs.Add((gx + t * len, gy + 4 - r * 0.55f + dice.F(), r, gy + 5)); } }
            float Dens(int i, int j) { var best = -1f; foreach (var p in puffs) for (var o = -cw; o <= cw; o += cw) { if (j > p.b) continue; var d = p.r - Grain.Len(i + 0.5f - p.x - o, (j + 0.5f - p.y) * 1.15f); if (d > best) best = d; } return best; }
            var c = new[] { Rgba.Lerp(skyRamp[1], Ink, 0.2), skyRamp[2], skyRamp[4], Rgba.Lerp(skyRamp[5], moon, 0.2), Rgba.Lerp(skyRamp[6], moon, 0.5), Rgba.Lerp(moon, Rgba.White, 0.2) };
            var map = new float[cw, ch]; for (var j = 0; j < ch; j++) for (var i = 0; i < cw; i++) map[i, j] = Dens(i, j); float M(int i, int j) => j < 0 || j >= ch ? -1 : map[(i % cw + cw) % cw, j];
            var s = Strip(cw, ch, (i, j) => { var d = M(i, j); if (d < 0 || d < 0.8f && Grain.Bayer(i, j) > 0.55f) return Rgba.Clear; if (M(i + 1, j - 1) < 0) return c[5]; if (M(i + 2, j - 2) < 0.2f) return c[4]; return j == ch - 1 || M(i, j + 2) < 0 ? c[0] : c[Math.Min(3, 1 + (int)(d / 3))]; });
            img.Pieces.Add(new Piece { How = Piece.Kind.Slide, Frames = new[] { s }, Y = y, Vx = speed, Clip = clip, Behind = behind });
        }
        /// <summary>Curtains of light over the ice: three soft bands that slide one over the other.</summary>
        private void Aurora(IRect clip, Rgba a, Rgba b)
        {
            for (var k = 0; k < 3; k++)
            {
                int cw = 320, ch = 54, s0 = dice.Next(); var c = k == 1 ? b : a; float Curve(int i) => 14 + 9 * (float)Math.Sin(i / (float)cw * 6.2832f * (k + 1) + k) + 4 * (float)Math.Sin(i / (float)cw * 6.2832f * 3 + s0 % 7);
                var s = Strip(cw, ch, (i, j) => { var d = j - Curve(i); if (d < -7) return Rgba.Black; var rays = 0.5f + 0.5f * (float)Math.Sin(i / (float)cw * 6.2832f * 24 + 2 * Math.Sin(i / (float)cw * 6.2832f * 5)); var v = (d < 0 ? (d + 7) / 7 : (float)Math.Exp(-d / 13f)) * (0.45f + 0.55f * rays); v = (int)(v * 6 + Grain.Bayer(i, j)) / 6f; return c.Scaled(v * 0.55f); });
                img.Pieces.Add(new Piece { How = Piece.Kind.Slide, Frames = new[] { s }, Y = clip.Y + k * 9, Vx = (k == 1 ? -1 : 1) * dice.F(2.5f, 5f), Clip = clip, Behind = true, Blend = Blend.Add });
            }
        }
        /// <summary>Wings, fins or paper crossing far away now and then.</summary>
        private void Flock(IRect clip, Rgba c, int count, float speed)
        {
            var wings = new[] { new[] { "X.....X", ".X...X.", "..XXX..", "...X..." }, new[] { ".......", "XX...XX", "..XXX..", "...X..." }, new[] { ".......", "..XXX..", ".X.X.X.", "X.....X" }, new[] { ".......", "XX...XX", "..XXX..", "...X..." } };
            var f = new int[4]; for (var k = 0; k < 4; k++) { var w = wings[k]; f[k] = Sprite(7, 4, (i, j) => w[j][i] == 'X' ? c : Rgba.Clear); }
            for (var k = 0; k < count; k++) img.Pieces.Add(new Piece { How = Piece.Kind.Slide, Frames = f, Fps = 11, Phase = dice.F(), X = clip.X - dice.I(20, clip.W + 200) - k * 9, Y = clip.Y + dice.I(4, Math.Max(5, clip.H / 2)), Vx = speed * dice.F(0.85f, 1.1f), BobY = 3, BobPeriod = dice.F(1.6f, 2.6f), Period = clip.W + 420, Clip = clip, Behind = true });
        }
    }
}
