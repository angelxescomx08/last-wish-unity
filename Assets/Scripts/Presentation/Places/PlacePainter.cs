using System;
using System.Collections.Generic;

namespace LastWish.Presentation
{
    /// <summary>
    /// Paints a room pixel by pixel (640 native px wide, drawn ×2) with the rules of docs/art-style.md: ordered dithering, light from the upper left,
    /// cold nights with magic and small warm accents, and light apart from paint. This part is the common ground: buffers, light, walls, openings,
    /// columns and floors; the skies, the things of a room and each place are in the other parts. Everything comes from the seed.
    /// </summary>
    internal sealed partial class PlacePainter
    {
        public const int W = 640, FloorY = 140;
        public readonly int H; private readonly PlacePlan plan; private readonly Dice dice; private readonly PlaceImage img = new PlaceImage();
        private readonly Rgba[] room, sky; private readonly float[] amb, cool, warm, glow, far; private readonly int gw, gh;
        private static readonly Rgba Ink = new Rgba(7, 5, 12);

        private PlacePainter(PlacePlan plan, int height)
        {
            this.plan = plan; H = height; dice = new Dice(plan.Seed); room = new Rgba[W * H]; sky = new Rgba[W * FloorY]; amb = new float[W * H]; cool = new float[W * H]; warm = new float[W * H];
            gw = W / 2; gh = H / 2; glow = new float[gw * gh * 3]; far = new float[gw * gh * 3];
        }

        public static PlaceImage Paint(PlacePlan plan, int height = 240)
        {
            var p = new PlacePainter(plan, height); p.Compose(); return p.Finish();
        }

        // ------------------------------------------------------------------ colour

        /// <summary>The mood of the room turns every colour of its place: hue (degrees), saturation and value.</summary>
        private Rgba Mood(Rgba c)
        {
            var (dh, ks, kv) = plan.Mood; var bath = plan.Hour; if (bath == Hour.Vivid) { ks *= 1.75f; kv *= 1.12f; } else if (bath == Hour.Faded) { ks *= 0.45f; kv *= 0.96f; } else if (bath == Hour.Dusk) kv *= 0.8f; else if (bath == Hour.Ashen) { ks *= 0.1f; kv *= 1.16f; }
            c = Turned(c, dh, ks, kv, bath == Hour.Vivid ? 0.12f : 0); if (bath == Hour.Faded) return Rgba.Lerp(c, new Rgba(156, 150, 158, c.A), 0.1); if (bath < Hour.Moonlit || bath == Hour.Ashen) return c;
            var t = bath == Hour.Moonlit ? new Rgba(70, 112, 255) : bath == Hour.Blood ? new Rgba(236, 48, 66) : bath == Hour.Golden ? new Rgba(255, 168, 56) : bath == Hour.Jade ? new Rgba(48, 216, 130) : new Rgba(164, 74, 255);
            var k = Math.Min(255f / Math.Max(t.R, Math.Max(t.G, t.B)), Luma(c) / (float)Luma(t)); return Rgba.Lerp(c, new Rgba((int)(t.R * k), (int)(t.G * k), (int)(t.B * k), c.A), 0.46);
        }
        private static Rgba Turned(Rgba c, float dh, float ks, float kv, float lift)
        {
            if (dh == 0 && ks == 1 && kv == 1) return c;
            float r = c.R / 255f, g = c.G / 255f, b = c.B / 255f, max = Math.Max(r, Math.Max(g, b)), min = Math.Min(r, Math.Min(g, b)), d = max - min, h = 0;
            if (d > 0) h = max == r ? Grain.Mod((g - b) / d, 6) : max == g ? (b - r) / d + 2 : (r - g) / d + 4;
            h = Grain.Mod(h * 60 + dh, 360) / 60; var s = Grain.Clamp01((max > 0 ? d / max : 0) * ks + (d > 0 ? lift : 0)); var v = Grain.Clamp01(max * kv);
            float C = v * s, x = C * (1 - Math.Abs(h % 2 - 1)), m = v - C; float R = 0, G = 0, B = 0;
            if (h < 1) { R = C; G = x; } else if (h < 2) { R = x; G = C; } else if (h < 3) { G = C; B = x; } else if (h < 4) { G = x; B = C; } else if (h < 5) { R = x; B = C; } else { R = C; B = x; }
            return new Rgba((int)((R + m) * 255 + .5f), (int)((G + m) * 255 + .5f), (int)((B + m) * 255 + .5f), c.A);
        }
        private static Rgba Hex(string h) { var v = Convert.ToInt32(h, 16); return new Rgba(v >> 16, v >> 8 & 255, v & 255); }
        private Rgba C(string hex) => Mood(Hex(hex));
        private Rgba[] Ramp(int n, params string[] keys)
        {
            var o = new Rgba[n];
            for (var i = 0; i < n; i++) { var t = i / (float)(n - 1) * (keys.Length - 1); var k = Math.Min(keys.Length - 2, (int)t); o[i] = Mood(Rgba.Lerp(Hex(keys[k]), Hex(keys[k + 1]), t - k)); }
            return o;
        }
        /// <summary>A material from the key colours of its ramp; under a fire each step takes the colour of the fire and climbs a little.</summary>
        private Mat Stuff(params string[] keys)
        {
            var cold = Ramp(10, keys); var lit = new Rgba[10];
            for (var i = 0; i < 10; i++)
            {
                var c = cold[i]; var l = (c.R * 0.3f + c.G * 0.59f + c.B * 0.11f) / 255f; var up = 1.55f * l + 0.02f;
                var t = new Rgba((int)(fire.R * up + 6), (int)(fire.G * up * 0.92f + 3), (int)(fire.B * up * 0.85f + 5)); lit[i] = Rgba.Lerp(c, t, i == 0 ? 0.3 : 0.72);
            }
            return new Mat(cold, lit);
        }
        /// <summary>The colour of the fires of the room (what they do to the stone) and of its cold light.</summary>
        private Rgba fire = new Rgba(255, 158, 84), moon = new Rgba(166, 155, 230);
        private Rgba[] flameRamp = Flames[0];
        private static Rgba[] Raw(params string[] k) { var o = new Rgba[k.Length]; for (var i = 0; i < k.Length; i++) o[i] = Hex(k[i]); return o; }
        private static readonly Rgba[][] Flames =
        {
            Raw("3d0f14", "8f2419", "d9531e", "f5973a", "ffd47a", "fff6dc"), Raw("0d1a3d", "17408f", "1e8fd9", "3ac6f5", "9af0ff", "f4feff"),
            Raw("0b2a14", "17632a", "2fae3f", "7ce04e", "d2ff8a", "fbffe6"), Raw("22103d", "55248a", "8a47cf", "c06cff", "e6b8ff", "fdf4ff"), Raw("3d0d2a", "8f1950", "d92a6e", "ff6a8f", "ffc0c4", "fff2ee"),
        };
        /// <summary>0 warm, 1 soul blue, 2 poison green, 3 arcane violet, 4 blood pink: what burns in this room.</summary>
        private void Burn(int kind)
        {
            flameRamp = Flames[kind]; fire = kind == 0 ? new Rgba(255, 158, 84) : kind == 1 ? new Rgba(96, 190, 255) : kind == 2 ? new Rgba(150, 235, 110) : kind == 3 ? new Rgba(196, 128, 255) : new Rgba(255, 110, 140);
        }

        // ------------------------------------------------------------------ pixels and light

        private void Set(int x, int y, Rgba c) { if ((uint)x < W && (uint)y < (uint)H) room[y * W + x] = c; }
        private void Set(int x, int y, Rgba c, float a) { if ((uint)x < W && (uint)y < (uint)H && Grain.Bayer(x, y) < a) room[y * W + x] = c; }
        private Rgba At(int x, int y) => (uint)x < W && (uint)y < (uint)H ? room[y * W + x] : Ink;
        private void Cut(int x, int y) { if ((uint)x < W && (uint)y < (uint)H) room[y * W + x] = Rgba.Clear; }
        private bool Solid(int x, int y) => (uint)x < W && (uint)y < (uint)H && room[y * W + x].A > 0;
        private void Blend1(int x, int y, Rgba c, float k) { if (Solid(x, y)) room[y * W + x] = Rgba.Lerp(room[y * W + x], c, k); }
        private void Emit(float x, float y, Rgba c, float k) => Emit(glow, x, y, c, k);
        /// <summary>Light of something in the sky: what stands in front of it hides it.</summary>
        private void EmitFar(float x, float y, Rgba c, float k) => Emit(far, x, y, c, k);
        private void Emit(float[] glow, float x, float y, Rgba c, float k)
        {
            int i = Grain.Floor(x) >> 1, j = Grain.Floor(y) >> 1; if ((uint)i >= (uint)gw || (uint)j >= (uint)gh) return;
            var o = (j * gw + i) * 3; k /= 255f; glow[o] += c.R * k; glow[o + 1] += c.G * k; glow[o + 2] += c.B * k;
        }

        private readonly List<(float x, float y, float r, float k)> fires = new List<(float, float, float, float)>(); private readonly List<(float x, float y, float r, float k)> moons = new List<(float, float, float, float)>();
        private void FireLight(float x, float y, float r, float k) => fires.Add((x, y, r, k));
        private void ColdLight(float x, float y, float r, float k) => moons.Add((x, y, r, k));
        /// <summary>The light of every pixel, once the fires and the openings are known.</summary>
        private void Bake(float ambient = 0.46f, float roof = 0.16f)
        {
            for (var y = 0; y < H; y++) for (var x = 0; x < W; x++)
            {
                var i = y * W + x; var dx = (x - 320) / 320f; var a = ambient - 0.10f * dx * dx;
                if (y < FloorY) a -= roof * Grain.Clamp01((66 - y) / 40f); else a -= 0.07f * Grain.Clamp01((y - 190) / 60f);
                amb[i] = a;
            }
            Spread(moons, cool, 1.3f, 1.4f); Spread(fires, warm, 1f, 2.2f);
        }
        private void Spread(List<(float x, float y, float r, float k)> of, float[] into, float wide, float pow)
        {
            foreach (var (lx, ly, r, k) in of)
            {
                int x0 = Math.Max(0, (int)(lx - r * wide)), x1 = Math.Min(W - 1, (int)(lx + r * wide)), y0 = Math.Max(0, (int)(ly - r)), y1 = Math.Min(H - 1, (int)(ly + r));
                for (var y = y0; y <= y1; y++) for (var x = x0; x <= x1; x++)
                {
                    var d = Grain.Len((x - lx) / wide, (y - ly) * (y > FloorY && ly < FloorY ? 1.6f : 1f)) / r; if (d >= 1) continue;
                    into[y * W + x] += (float)Math.Pow(1 - d, pow) * k;
                }
            }
        }

        private static int Tone(int x, int y, float b, int n, float amp) { var t = (int)Math.Floor(b * (n - 1) + 0.5f + (Grain.Bayer(x, y) - 0.5f) * amp); return t < 0 ? 0 : t >= n ? n - 1 : t; }
        private Rgba Lit(Mat m, int x, int y, float b, float coolK = 1f, float warmK = 0.75f, float amp = 0.8f)
        {
            if ((uint)x >= W || (uint)y >= (uint)H) return Ink;
            var i = y * W + x; float w = warm[i], c = cool[i]; var t = Tone(x, y, b + amb[i] + c * coolK + w * warmK, 10, amp);
            var share = w / (w + c * 1.6f + 0.06f) * 1.1f * Math.Min(1, w / 0.22f); return Grain.Bayer(x + 2, y + 1) < share ? m.Lit[t] : m.Cold[t];
        }
        private void Put(Mat m, int x, int y, float b, float coolK = 1f, float warmK = 0.75f) => Set(x, y, Lit(m, x, y, b, coolK, warmK));
        /// <summary>A block with its light edge above and on the left, its dark edge below and an ink outline.</summary>
        private void Box(Mat m, int x0, int y0, int x1, int y1, float b, bool outline = true, float round = 0.02f)
        {
            for (var y = y0; y < y1; y++) for (var x = x0; x < x1; x++)
                Put(m, x, y, b + (y == y0 ? 0.16f : y == y1 - 1 ? -0.14f : 0) + (x == x0 ? 0.08f : x == x1 - 1 ? -0.1f : 0) - round * (x - x0) / Math.Max(1, x1 - x0) * 4 + (Grain.Hash(x, y, 77) - 0.5f) * 0.05f);
            if (!outline) return;
            for (var x = x0; x < x1; x++) { Set(x, y0 - 1, Ink); Set(x, y1, Ink); }
            for (var y = y0; y < y1; y++) { Set(x0 - 1, y, Ink); Set(x1, y, Ink); }
        }

        // ------------------------------------------------------------------ what a wall is made of: how light each pixel is, NaN in the joints

        private struct Block { public int Row, U, V, W, H; public float Id; }
        private static Block BlockAt(int x, int y, int y0, int rowH, int seed, int wmin, int wvar)
        {
            var row = Grain.Floor((y - y0) / (float)rowH); var v = y - y0 - row * rowH; var bx = -(int)(Grain.Hash(row, 0, seed) * 30);
            for (var k = 0; ; k++) { var w = wmin + (int)(Grain.Hash(row, k, seed + 3) * wvar); if (x < bx + w) return new Block { Row = row, U = x - bx, V = v, W = w, H = rowH, Id = Grain.Hash(row, k, seed + 9) }; bx += w; }
        }
        private static float Ashlar(int x, int y, int y0, int rowH, int seed, int wmin = 16, int wvar = 16, bool chip = true)
        {
            var B = BlockAt(x, y, y0, rowH, seed, wmin, wvar); if (B.V == B.H - 1 || B.U == B.W - 1) return float.NaN;
            if (chip && (B.U <= 1 && B.V <= 1 && B.Id > 0.72f || B.U >= B.W - 3 && B.V >= B.H - 3 && B.Id < 0.22f)) return float.NaN;
            var s = (B.Id - 0.5f) * 0.16f + (Grain.Fbm(x / 6f, y / 6f, 3) - 0.5f) * 0.16f;
            if (B.V == 0) s += 0.12f; else if (B.U == 0) s += 0.07f; if (B.V == B.H - 2) s -= 0.08f; else if (B.U == B.W - 2) s -= 0.05f; return s;
        }
        /// <summary>Living rock: facets with their own slope and a dark crack between them.</summary>
        private static float Rock(float x, float y, int seed, float size, float flat = 0.75f, float crack = 1.1f)
        {
            float px = x / size, py = y / (size * flat); int cx = Grain.Floor(px), cy = Grain.Floor(py); float d1 = 9, d2 = 9, nx = 0, ny = 0, id = 0;
            for (var j = -1; j <= 1; j++) for (var i = -1; i <= 1; i++)
            {
                float qx = cx + i + 0.1f + 0.8f * Grain.Hash(cx + i, cy + j, seed), qy = cy + j + 0.1f + 0.8f * Grain.Hash(cx + i, cy + j, seed + 1), dx = px - qx, dy = py - qy, d = dx * dx + dy * dy;
                if (d < d1) { d2 = d1; d1 = d; nx = dx; ny = dy; id = Grain.Hash(cx + i, cy + j, seed + 2); } else if (d < d2) d2 = d;
            }
            if (((float)Math.Sqrt(d2) - (float)Math.Sqrt(d1)) * size < crack) return float.NaN;
            return (id - 0.5f) * 0.24f - (nx * 0.7f + ny) * 0.24f + (Grain.Fbm(x / 5f, y / 4f, seed + 3) - 0.5f) * 0.16f;
        }
        private static float Planks(int x, int y, int seed, int w = 11)
        {
            var k = Grain.Floor(x / (float)w); var u = x - k * w; if (u == w - 1) return float.NaN; var cut = (int)(Grain.Hash(k, 1, seed) * 60); if ((y + cut) % 74 == 0) return float.NaN;
            var grain = Grain.Noise(x / 1.6f + k * 9, y / 16f, seed) - 0.5f; return (Grain.Hash(k, 0, seed) - 0.5f) * 0.14f + grain * 0.2f + (u == 0 ? 0.08f : 0);
        }
        private static float Plates(int x, int y, int seed, int pw = 46, int ph = 26)
        {
            var j = Grain.Floor(y / (float)ph); var ox = x + (j & 1) * pw / 2; var i = Grain.Floor(ox / (float)pw); int u = ox - i * pw, v = y - j * ph; if (u == pw - 1 || v == ph - 1) return float.NaN;
            var rivet = (u == 3 || u == pw - 5) && (v == 3 || v == ph - 5); var under = (u == 4 || u == pw - 4) && (v == 4 || v == ph - 4);
            return (Grain.Hash(i, j, seed) - 0.5f) * 0.12f + (Grain.Fbm(x / 9f, y / 7f, seed) - 0.5f) * 0.22f + (v == 0 ? 0.12f : u == 0 ? 0.06f : v == ph - 2 ? -0.08f : 0) + (rivet ? 0.22f : under ? -0.2f : 0);
        }
        private static float Icy(float x, float y, int seed, float size)
        {
            var s = Rock(x, y * 0.8f, seed, size, 1.5f, 0.8f); if (float.IsNaN(s)) return 0.2f;
            var streak = Grain.Mod(x * 0.8f + y + Grain.Noise(x / 20f, y / 20f, seed) * 30, 46); return s * 0.9f + (streak < 2 ? 0.2f : streak < 5 ? 0.08f : 0);
        }

        private delegate float Face(int x, int y);
        /// <summary>The whole wall of one stuff, from the ceiling to the floor.</summary>
        private void Wall(Mat m, Face face, float b, int y0 = 0, int y1 = FloorY)
        {
            for (var y = y0; y < y1; y++) for (var x = 0; x < W; x++) { var s = face(x, y); Set(x, y, float.IsNaN(s) ? Lit(m, x, y, b - 0.24f, 0.7f, 0.5f) : Lit(m, x, y, b + s)); }
        }
        /// <summary>The inside of an arch, one plane further: darker under the curve and at the jambs.</summary>
        private void Recess(Gap g, Mat m, Face face, float b, float depth = 0.75f)
        {
            for (var y = Math.Max(0, g.Y0); y < Math.Min(FloorY, g.Y1); y++) for (var x = g.X0; x < g.X1; x++)
            {
                var d = -g.D(x + 0.5f, y + 0.5f); if (d <= 0) continue; var s = face(x, y); var shade = Grain.Clamp01((g.Spring + 24 - y) / 40f) * 0.12f;
                Set(x, y, float.IsNaN(s) ? Lit(m, x, y, b - 0.2f - shade, 0.7f, 0.5f) : Lit(m, x, y, b + s - shade));
                var side = x < g.Cx ? 3 : 7; if (d < side && Grain.Bayer(x, y) < depth * (1 - d / side)) Set(x, y, m.Cold[1]);
            }
        }
        /// <summary>The stones of an arch: voussoirs above, blocks at the jambs, a bright reveal on the side the light comes from.</summary>
        private void Frame(Gap g, Mat m, int thick = 8, float b = 0.12f, bool reveal = true)
        {
            for (var y = Math.Max(0, g.Y0 - thick); y < Math.Min(FloorY, g.Y1 + thick); y++) for (var x = g.X0 - thick; x < g.X1 + thick; x++)
            {
                var d = g.D(x + 0.5f, y + 0.5f); if (d < 0 || d >= thick) continue; float dx = x + 0.5f - g.Cx, dy = y + 0.5f - g.Spring; int seg; bool joint;
                if (dy < 0 || g.Shape == Arch.Circle || g.Shape == Arch.Octagon || g.Shape == Arch.Breach) { var a = ((float)Math.Atan2(dy, dx) + 3.1416f) * Math.Max(12, g.Hw) / 9.5f; seg = (int)a; joint = Math.Abs(a - seg - 0.5f) > 0.43f; }
                else { seg = 90 + (int)(dy / 9) * 2 + (dx > 0 ? 1 : 0); joint = (int)dy % 9 == 8; }
                var inner = reveal && d < 2.4f; var s = b + (Grain.Hash(seg, (int)g.Cx, 5) - 0.5f) * 0.13f + (inner ? dx < 0 ? 0.2f : -0.05f : 0) + (dy < 0 && dx < 0 ? 0.04f : 0) - (d > thick - 2 ? 0.08f : 0);
                Set(x, y, joint && !inner || d >= thick - 1 ? m.Cold[2] : Lit(m, x, y, s, 1.2f));
            }
        }
        /// <summary>Opens a hole to the sky with its bars, and lets its light in.</summary>
        private void Open(Gap g, Rgba[] iron)
        {
            for (var y = Math.Max(0, g.Y0); y < Math.Min(FloorY, g.Y1); y++) for (var x = g.X0; x < g.X1; x++)
            {
                if (!g.In(x, y)) continue; if (g.Bar == null || !g.Bar(x, y)) { Cut(x, y); continue; }
                var right = !g.Bar(x + 1, y); var top = !g.Bar(x, y - 1); Set(x, y, right ? Rgba.Lerp(iron[4], moon, 0.4) : top ? iron[4] : iron[2]);
            }
        }
        private void Sill(Gap g, Mat m, int over = 13, int h = 6)
        {
            int x0 = (int)(g.Cx - g.Hw) - over, x1 = (int)(g.Cx + g.Hw) + over, y0 = (int)g.Bottom;
            for (var y = y0; y < y0 + h; y++) for (var x = x0; x < x1; x++) Set(x, y, y == y0 + h - 1 ? m.Cold[1] : Lit(m, x, y, y < y0 + 2 ? 0.28f : 0.05f - (y - y0) * 0.03f, 1.3f));
        }

        // ------------------------------------------------------------------ columns

        private enum Shaft { Pilaster, Round, Fluted, Twisted, Iron, Ice, Trunk, Broken }
        private void Column(float cx, int hw, int y0, int y1, Mat m, Shaft style, float b = 0.04f, int seed = 0, bool caps = true)
        {
            int cap = caps ? 4 : 0; var broken = style == Shaft.Broken;
            for (var y = y0; y < y1; y++)
            {
                var wide = style == Shaft.Trunk ? hw + (int)(3 * (Grain.Noise(y / 9f, seed, 3) - 0.3f)) + Math.Max(0, (y - y1 + 14) / 3) + Math.Max(0, (y0 + 10 - y) / 3) : hw;
                for (var x = (int)cx - wide; x < (int)cx + wide; x++)
                {
                    if (broken && y < y0 + 6 + (int)(9 * Grain.Noise(x / 4f, seed, 9))) continue;
                    var t = (x + 0.5f - (int)cx) / wide; float s;
                    if (style == Shaft.Pilaster) s = t < -0.78f ? 0.16f : t < -0.1f ? 0.08f : t < 0.1f ? 0.14f : t < 0.78f ? -0.04f : -0.12f;
                    else s = 0.17f - 0.32f * (t + 0.35f) * (t + 0.35f);
                    var u = x - (int)cx + wide;
                    switch (style)
                    {
                        case Shaft.Fluted: case Shaft.Broken: if (u % 4 == 3) s -= 0.13f; else if (u % 4 == 0) s += 0.04f; break;
                        case Shaft.Twisted: { var k = Grain.Mod(u * 1.3f + y, 11); if (k < 2) s -= 0.16f; else if (k < 4) s += 0.08f; break; }
                        case Shaft.Iron: { var v = (y - y0) % 22; if (v < 5) { s += v == 0 ? 0.16f : v == 4 ? -0.18f : 0.05f; if (v == 2 && u % 5 == 2) s += 0.2f; } break; }
                        case Shaft.Ice: { var f = (int)((t + 1) * 2.5f); s = 0.18f - 0.09f * f + (u % 7 == 2 ? 0.18f : 0) + (Grain.Noise(x / 2f, y / 12f, seed) - 0.5f) * 0.14f; break; }
                        case Shaft.Trunk: s += (Grain.Noise(x / 1.5f, y / 13f, seed) - 0.5f) * 0.34f; break;
                        default: if ((y - y0) % 15 == 14) s = -0.24f; else if ((y - y0) % 15 == 0) s += 0.07f; break;
                    }
                    s += (Grain.Fbm(x / 5f, y / 7f, 8 + seed) - 0.5f) * 0.12f; Put(m, x, y, b + s);
                }
                if (style != Shaft.Ice) { Set((int)cx - wide - 1, y, Ink, broken && y < y0 + 12 ? 0 : 1f); Set((int)cx + wide, y, Ink, broken && y < y0 + 12 ? 0 : 1f); }
            }
            if (!caps) return;
            for (var k = 0; k < 2; k++) for (var j = 0; j < cap + 1; j++)
            {
                if (k == 0 && broken) continue; var y = k == 0 ? y0 + j : y1 - 1 - j; var grow = j < 2 ? 3 : j < 4 ? 2 : 1;
                for (var x = (int)cx - hw - grow; x < (int)cx + hw + grow; x++) Set(x, y, k == 0 && j == cap || k == 1 && j == 0 ? m.Cold[1] : Lit(m, x, y, b + (k == 0 && j == 0 || k == 1 && j == cap ? 0.24f : 0.1f) - (x - cx) * 0.012f));
            }
            Shadow((int)cx, y1, hw + 8);
        }
        /// <summary>The soft dark a thing leaves on the floor where it stands.</summary>
        private void Shadow(int cx, int y, int half)
        {
            for (var j = 0; j < 4; j++) for (var x = cx - half; x < cx + half + 6; x++) { var a = 0.75f - j * 0.17f - Math.Abs(x - cx - 2) / (float)half * 0.5f; if (a > 0 && Solid(x, y + j)) Set(x, y + j, Ink, a); }
        }

        // ------------------------------------------------------------------ floors

        private enum Ground { Flags, Checker, Boards, Ice, Water, Grass, Sand, Grate, Basalt, Mosaic, Cobbles }
        private struct Cell { public int Row, Col; public float Fx, Fy, RowH, ColW, Id; }
        private static Cell CellAt(int x, int y, float rows, float cols, bool stagger, int seed)
        {
            const float vp = 46f; var v = 1f / (y + 0.5f - vp); var rowF = (1f / (FloorY - vp) - v) / rows; var row = Grain.Floor(rowF);
            var colF = (x + 0.5f - 320) * v / cols + (stagger ? (row & 1) * 0.5f + Grain.Hash(row, 0, seed) * 0.3f : 0); var col = Grain.Floor(colF);
            return new Cell { Row = row, Col = col, Fx = colF - col, Fy = rowF - row, RowH = rows / (v * v), ColW = cols / v, Id = Grain.Hash(row, col, seed + 2) };
        }
        /// <summary>A place on the floor as it is seen from above, for round things: its distance to (cx, cy) in floor units.</summary>
        private static float Flat(float x, float y, float cx, float cy) => Grain.Len(x - cx, (y - cy) * 3.1f);

        private void Paving(Ground kind, Mat m, Mat other = null, float b = -0.04f, int seed = 41)
        {
            other = other ?? m;
            for (var y = FloorY; y < H; y++) for (var x = 0; x < W; x++)
            {
                float n = (Grain.Fbm(x / 9f, y / 5f, seed + 17) - 0.5f) * 0.16f;
                switch (kind)
                {
                    case Ground.Flags: case Ground.Checker: case Ground.Boards:
                        {
                            var c = kind == Ground.Boards ? CellAt(x, y, 0.0021f, 0.105f, false, seed) : kind == Ground.Checker ? CellAt(x, y, 0.00078f, 0.3f, false, seed) : CellAt(x, y, 0.00062f, 0.34f, true, seed);
                            bool jy = c.Fy * c.RowH < 1, jx = c.Fx * c.ColW < 1; if (kind == Ground.Boards) jy &= Grain.Hash(c.Row, c.Col, seed) > 0.45f;
                            if (jy || jx) { Put(m, x, y, b - 0.2f, 0.6f, 0.5f); break; }
                            var s = (c.Id - 0.5f) * 0.14f + n; if (kind == Ground.Boards) s += (Grain.Noise((x - 320) / (float)(y - 46) * 90, y / 9f, seed) - 0.5f) * 0.18f;
                            if (c.Fy * c.RowH < 2.2f) s += 0.09f; if (c.Fy > 1 - 1.5f / c.RowH) s -= 0.07f;
                            var dark = kind == Ground.Checker && ((c.Row + c.Col) & 1) == 0; Put(dark ? other : m, x, y, b + s - (dark ? 0.08f : 0), 1.25f); break;
                        }
                    case Ground.Cobbles: { var s = Rock((x - 320) * 60f / (y - 46f + 20) + 320, y * 1.7f, seed, 15, 0.8f, 1.5f); Put(m, x, y, float.IsNaN(s) ? b - 0.2f : b + s + n, 1.2f); break; }
                    case Ground.Basalt:
                        {
                            var s = Rock((x - 320) * 70f / (y - 46f + 14) + 320, y * 1.9f, seed, 24, 0.9f, 1.8f); Put(m, x, y, float.IsNaN(s) ? b - 0.26f : b + s * 0.9f + n, 1.1f); break;
                        }
                    case Ground.Ice:
                        {
                            var px = (x - 320) * 80f / (y - 46f) ; var s = Rock(px, y * 1.4f, seed, 34, 0.9f, 0.55f); var shine = Grain.Mod(px * 0.7f + y * 1.6f, 70); Put(m, x, y, float.IsNaN(s) ? b + 0.2f : b + 0.05f + s * 0.45f + (shine < 3 ? 0.16f : shine < 9 ? 0.05f : 0), 1.3f); break;
                        }
                    case Ground.Sand:
                        {
                            var w = (float)Math.Sin(y * y / 210f + 2.4f * Grain.Fbm(x / 46f, y / 16f, seed) * 6.28f); Put(m, x, y, b + w * 0.07f + n * 0.7f + (Grain.Hash(x, y, seed) > 0.985f ? 0.14f : 0), 1.2f); break;
                        }
                    case Ground.Grass:
                        {
                            var path = Math.Abs(x - 300 - 22 * (float)Math.Sin(y / 21f)) / (30f + (y - FloorY) * 0.9f) + Grain.Noise(x / 7f, y / 4f, seed) * 0.35f;
                            if (path < 1) { var s = Rock((x - 320) * 60f / (y - 30f) + 320, y * 1.8f, seed, 14, 0.8f, 1.4f); Put(m, x, y, float.IsNaN(s) ? b - 0.2f : b + s + n, 1.2f); }
                            else { var tuft = Grain.Noise(x / 2.2f, y / 5f, seed + 5); Put(other, x, y, b - 0.03f + n * 1.6f + (tuft - 0.5f) * 0.3f + (path < 1.12f ? -0.1f : 0), 1.2f); }
                            break;
                        }
                    case Ground.Grate:
                        {
                            var c = CellAt(x, y, 0.0009f, 0.16f, false, seed); if (c.Fy * c.RowH < 1.6f || c.Fx * c.ColW < 1.6f) { Put(m, x, y, b + 0.1f + n + (c.Fy * c.RowH < 1 ? 0.08f : 0)); break; }
                            if (c.Id > 0.62f) Put(m, x, y, b - 0.02f + n); else Put(m, x, y, b - 0.3f, 0.3f, 0.3f); break;
                        }
                    case Ground.Mosaic:
                        {
                            var d = Flat(x + 0.5f, y + 0.5f, 320, 186); var c = CellAt(x, y, 0.00034f, 0.12f, true, seed); var joint = c.Fy * c.RowH < 1 || c.Fx * c.ColW < 1; var ring = d < 150 ? (int)(d / 15) : -1;
                            var ang = (float)Math.Atan2((y - 186) * 3.1f, x - 320) * 8 / 3.1416f; var ray = ring >= 0 && ((int)Math.Floor(ang) + (ring >> 1) & 1) == 0; var edge = ring >= 0 && d % 15 < 1.6f;
                            if (joint || edge) Put(m, x, y, b - 0.18f, 0.6f, 0.5f); else Put(ring >= 0 && ray && ring % 4 != 3 ? other : m, x, y, b + (c.Id - 0.5f) * 0.16f + n + (ring % 4 == 3 ? 0.1f : 0), 1.25f); break;
                        }
                }
            }
            for (var y = FloorY; y < FloorY + 5; y++) for (var x = 0; x < W; x++) if (Grain.Bayer(x, y) < 0.85f - (y - FloorY) * 0.18f) Set(x, y, m.Cold[1]);
        }

        /// <summary>Still water that gives back what is above it: call it when the wall is done.</summary>
        private void Mirror(int y0, Mat m, Rgba deep, float strength = 0.62f, float ripples = 1f)
        {
            for (var y = y0; y < H; y++) for (var x = 0; x < W; x++)
            {
                var d = y - y0; var sway = (float)Math.Sin(d * 0.9f + 2.2f * Grain.Noise(x / 60f, y / 5f, 3) * 3) * (0.6f + d * 0.05f) * ripples; int sx = x + (int)Math.Round(sway), sy = y0 - 1 - (int)(d * 1.12f); sx = Math.Max(0, Math.Min(W - 1, sx));
                var c = sy < 0 ? deep : Solid(sx, sy) ? room[sy * W + sx] : sy < FloorY ? sky[sy * W + sx] : deep; var fade = strength * (1 - 0.5f * Grain.Clamp01(d / 90f)); var band = Grain.Noise(x / 26f, y / 1.7f, 11);
                c = Rgba.Lerp(deep, c, fade); if (band > 0.72f) c = Rgba.Lerp(c, m.Cold[6], 0.16); else if (band < 0.24f) c = Rgba.Lerp(c, Ink, 0.25); Set(x, y, c);
            }
            for (var x = 0; x < W; x++) { Set(x, y0, m.Cold[2]); Set(x, y0 + 1, m.Cold[6], 0.5f); }
        }

        /// <summary>The patch of light an opening throws on the floor and the veil in the air between them.</summary>
        private void Beam(Gap g, int side, Mat floor, float power = 0.2f, int top = 150, int len = 54, float shift = 46, float k = 0.38f)
        {
            float slope = 0.9f * side, cx0 = g.Cx + shift * side; bool Through(float wx, float wy) { int ix = Grain.Floor(wx), iy = Grain.Floor(wy); return g.In(ix, iy) && (g.Bar == null || !g.Bar(ix, iy)); }
            for (var y = top; y < Math.Min(H, top + len); y++)
            {
                var t = (y - top) / (float)len; float wy = g.Bottom - t * (g.Bottom - g.Top), scale = 1 + t * 0.35f, cx = cx0 + (y - top) * slope; int x0 = (int)(cx - (g.Hw + 2) * scale), x1 = (int)(cx + (g.Hw + 2) * scale);
                for (var x = Math.Max(0, x0); x <= Math.Min(W - 1, x1); x++) { if (!Through(g.Cx + (x + 0.5f - cx) / scale, wy)) continue; cool[y * W + x] += power; }
            }
            var dens = new float[W * H]; var mx = 0f; var step = g.Hw * (g.Bottom - g.Top) > 2600 ? 2 : 1;
            for (var wy = g.Y0; wy < g.Y1; wy += step) for (var wx = g.X0; wx < g.X1; wx++)
            {
                if (!Through(wx + 0.5f, wy + 0.5f)) continue; var t = (g.Bottom - wy) / (g.Bottom - g.Top); float ty = top + t * len, tx = cx0 + (ty - top) * slope + (wx - g.Cx) * (1 + t * 0.35f), n = Math.Abs(ty - wy);
                for (var q = 0; q <= n; q += 1) { var s = q / n; int x = (int)(wx + (tx - wx) * s), y = (int)(wy + (ty - wy) * s); if ((uint)x < W && (uint)y < (uint)H) { var v = dens[y * W + x] += 1 - 0.55f * s; if (v > mx) mx = v; } }
            }
            veils.Add((dens, mx, k));
        }
        private readonly List<(float[] dens, float max, float k)> veils = new List<(float[], float, float)>();
        private void Veils()
        {
            foreach (var (dens, mx, k) in veils) for (var y = 30; y < H; y++) for (var x = 0; x < W; x++)
            {
                var a = Math.Min(1, dens[y * W + x] / mx * 1.8f) * 0.55f; if (a <= 0.03f || !Solid(x, y)) continue; if (Grain.Bayer(x + 1, y + 2) < a) Blend1(x, y, moon, a > 0.36f ? k : k * 0.7f);
            }
        }

        private void Vignette(float k = 1f)
        {
            for (var y = 0; y < H; y++) for (var x = 0; x < W; x++)
            {
                if (room[y * W + x].A == 0) continue; float dx = (x - 320) / 320f, dy = (y - 120) / 200f; var v = Grain.Clamp01((dx * dx * 0.9f + dy * dy * 0.7f - 0.42f) * 1.1f) * k; if (Grain.Bayer(x, y) < v * 0.6f) room[y * W + x] = Ink;
            }
        }

        // ------------------------------------------------------------------ the end: light blurred for the halo, sprites packed

        private PlaceImage Finish()
        {
            img.W = W; img.H = H; img.Room = room; img.Sky = sky; img.Halo = new Rgba[gw * gh]; for (var j = 0; j < gh; j++) for (var i = 0; i < gw; i++) if (!Solid(i * 2, j * 2)) for (var c = 0; c < 3; c++) glow[(j * gw + i) * 3 + c] += far[(j * gw + i) * 3 + c]; var soft = Blur(glow, 1, 2); var wide = Blur(soft, 5, 2);
            for (var i = 0; i < gw * gh; i++)
            {
                float r = soft[i * 3] * 0.7f + wide[i * 3] * 1.5f, g = soft[i * 3 + 1] * 0.7f + wide[i * 3 + 1] * 1.5f, b = soft[i * 3 + 2] * 0.7f + wide[i * 3 + 2] * 1.5f; img.Halo[i] = new Rgba((int)(r * 255), (int)(g * 255), (int)(b * 255));
            }
            Pack(); img.Floor = At(320, H - 2); return img;
        }
        private float[] Blur(float[] src, int r, int times)
        {
            var a = (float[])src.Clone(); var b = new float[a.Length]; var k = 1f / (2 * r + 1);
            for (var n = 0; n < times; n++)
            {
                for (var c = 0; c < 3; c++) for (var y = 0; y < gh; y++) { var s = 0f; for (var x = -r; x < gw; x++) { if (x + r < gw) s += a[(y * gw + x + r) * 3 + c]; if (x - r - 1 >= 0) s -= a[(y * gw + x - r - 1) * 3 + c]; if (x >= 0) b[(y * gw + x) * 3 + c] = s * k; } }
                for (var c = 0; c < 3; c++) for (var x = 0; x < gw; x++) { var s = 0f; for (var y = -r; y < gh; y++) { if (y + r < gh) s += b[((y + r) * gw + x) * 3 + c]; if (y - r - 1 >= 0) s -= b[((y - r - 1) * gw + x) * 3 + c]; if (y >= 0) a[(y * gw + x) * 3 + c] = s * k; } }
            }
            return a;
        }

        private readonly List<(int w, int h, Rgba[] px, int ox, int oy)> cuts = new List<(int, int, Rgba[], int, int)>();
        /// <summary>A strip that slides and repeats: kept whole.</summary>
        private int Strip(int w, int h, Func<int, int, Rgba> at) { var px = new Rgba[w * h]; for (var y = 0; y < h; y++) for (var x = 0; x < w; x++) px[y * w + x] = at(x, y); cuts.Add((w, h, px, 0, 0)); return cuts.Count - 1; }
        /// <summary>A drawing of something that moves; only what is drawn is kept, with where it was.</summary>
        private int Sprite(int w, int h, Func<int, int, Rgba> at)
        {
            var px = new Rgba[w * h]; int x0 = w, y0 = h, x1 = 0, y1 = 0; for (var y = 0; y < h; y++) for (var x = 0; x < w; x++) { var c = at(x, y); if (c.A == 0) continue; px[y * w + x] = c; if (x < x0) x0 = x; if (x >= x1) x1 = x + 1; if (y < y0) y0 = y; if (y >= y1) y1 = y + 1; }
            if (x1 <= x0) { cuts.Add((1, 1, new Rgba[1], 0, 0)); return cuts.Count - 1; } int tw = x1 - x0, th = y1 - y0; var cut = new Rgba[tw * th]; for (var y = 0; y < th; y++) Array.Copy(px, (y + y0) * w + x0, cut, y * tw, tw); cuts.Add((tw, th, cut, x0, y0)); return cuts.Count - 1;
        }
        private void Pack()
        {
            const int aw = 1024; var order = new List<int>(); for (var i = 0; i < cuts.Count; i++) order.Add(i); order.Sort((p, q) => cuts[p].h != cuts[q].h ? cuts[q].h - cuts[p].h : p - q);
            var at = new IRect[cuts.Count]; int x = 0, y = 0, row = 0; foreach (var i in order) { var c = cuts[i]; if (x + c.w > aw) { x = 0; y += row + 1; row = 0; } at[i] = new IRect(x, y, c.w, c.h); x += c.w + 1; row = Math.Max(row, c.h); }
            img.AtlasW = aw; img.AtlasH = Math.Max(1, y + row); img.Atlas = new Rgba[aw * img.AtlasH];
            for (var i = 0; i < cuts.Count; i++) { var c = cuts[i]; for (var j = 0; j < c.h; j++) Array.Copy(c.px, j * c.w, img.Atlas, (at[i].Y + j) * aw + at[i].X, c.w); img.Sprites.Add((at[i], c.ox, c.oy)); }
        }
    }
}
