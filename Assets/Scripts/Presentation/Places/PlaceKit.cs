using System;
using System.Collections.Generic;

namespace LastWish.Presentation
{
    /// <summary>Numbers of the painters: ordered dithering and noise that only depend on where they are asked (docs/art-style.md, 2.3).</summary>
    internal static class Grain
    {
        private static readonly float[] Bay = { 0.5f, 8.5f, 2.5f, 10.5f, 12.5f, 4.5f, 14.5f, 6.5f, 3.5f, 11.5f, 1.5f, 9.5f, 15.5f, 7.5f, 13.5f, 5.5f };
        public static float Bayer(int x, int y) => Bay[(y & 3) << 2 | x & 3] / 16f;
        public static float Hash(int x, int y, int s = 0)
        {
            unchecked
            {
                var h = (uint)(x ^ (int)0x9e3779b9) * 0x85ebca6bu ^ (uint)(y + 0x632be5ab) * 0xc2b2ae35u ^ (uint)(s + 0x27d4eb2f) * 0x165667b1u;
                h ^= h >> 15; h *= 0x2c1b3c6du; h ^= h >> 12; h *= 0x297a2d39u; h ^= h >> 15; return h / 4294967296f;
            }
        }
        public static int Floor(float v) { var i = (int)v; return v < i ? i - 1 : i; }
        public static float Noise(float x, float y, int s = 0)
        {
            int xi = Floor(x), yi = Floor(y); float fx = x - xi, fy = y - yi, u = fx * fx * (3 - 2 * fx), v = fy * fy * (3 - 2 * fy);
            float a = Hash(xi, yi, s), b = Hash(xi + 1, yi, s), c = Hash(xi, yi + 1, s), d = Hash(xi + 1, yi + 1, s);
            return a + (b - a) * u + (c - a) * v + (a - b - c + d) * u * v;
        }
        public static float Fbm(float x, float y, int s = 0) => 0.6f * Noise(x, y, s) + 0.4f * Noise(x * 2.3f, y * 2.3f, s + 7);
        public static float Clamp01(float v) => v < 0 ? 0 : v > 1 ? 1 : v;
        public static float Len(float x, float y) => (float)Math.Sqrt(x * x + y * y);
        public static float Mod(float a, float b) => ((a % b) + b) % b;
    }

    /// <summary>The dice of one room: the same seed throws the same numbers on every machine.</summary>
    internal sealed class Dice
    {
        private uint s;
        public Dice(ulong seed) { s = (uint)(seed ^ seed >> 32); if (s == 0) s = 1; for (var i = 0; i < 3; i++) F(); }
        public float F() { unchecked { s += 0x6D2B79F5; var t = s; t = (t ^ t >> 15) * (t | 1); t ^= t + (t ^ t >> 7) * (t | 61); return (t ^ t >> 14) / 4294967296f; } }
        public float F(float a, float b) => a + (b - a) * F();
        public int I(int a, int b) => a + (int)(F() * (b - a + 1));
        public bool Chance(float p) => F() < p;
        public T Pick<T>(params T[] of) => of[(int)(F() * of.Length)];
        public int Next() => (int)(F() * 1000000);
    }

    /// <summary>A material: its ramp in the cold light of the place and the same steps under its fires.</summary>
    internal sealed class Mat
    {
        public readonly Rgba[] Cold, Lit;
        public Mat(Rgba[] cold, Rgba[] lit) { Cold = cold; Lit = lit; }
    }

    internal enum Arch { Round, Gothic, Circle, Square, Segment, Horseshoe, Trefoil, Breach, Octagon, Keyhole }

    /// <summary>A hole in a wall (a window, a gate, a furnace mouth) as a distance: below zero is inside.</summary>
    internal sealed class Gap
    {
        public readonly Arch Shape; public readonly float Cx, Top, Bottom, Hw, Spring; private readonly float c, r; private readonly int seed;
        /// <summary>Its bars, tracery or spokes.</summary>
        public Func<int, int, bool> Bar;
        public Gap(Arch shape, float cx, float top, float bottom, float hw, int seed = 0)
        {
            Shape = shape; Cx = cx; Top = top; Bottom = bottom; Hw = hw; this.seed = seed;
            switch (shape)
            {
                case Arch.Gothic: r = hw * 1.9f; c = r - hw; Spring = top + (float)Math.Sqrt(r * r - c * c); break;
                case Arch.Segment: { var h = hw * 0.36f; r = (hw * hw + h * h) / (2 * h); c = top + r; Spring = top + h; break; }
                case Arch.Trefoil: Spring = top + hw * 1.1f; break;
                case Arch.Circle: case Arch.Octagon: case Arch.Breach: Spring = (top + bottom) / 2; break;
                case Arch.Square: Spring = top; break;
                default: Spring = top + hw; break;
            }
        }
        public float D(float x, float y)
        {
            float dx = x - Cx, ax = Math.Abs(dx), dy = y - Spring;
            switch (Shape)
            {
                case Arch.Circle: return Grain.Len(dx, dy) - Hw;
                case Arch.Octagon: { var ay = Math.Abs(dy); return Math.Max(Math.Max(ax, ay), (ax + ay) * 0.7071f) - Hw; }
                case Arch.Breach:
                    {
                        var hh = (Bottom - Top) / 2; var a = (float)Math.Atan2(dy, dx); var n = Grain.Noise(a * 2.2f + 9, seed % 97, 5) * 0.26f + Grain.Noise(a * 6f + 40, seed % 89, 6) * 0.14f;
                        return (Grain.Len(dx / Hw, dy / hh) - 1.04f + n) * Math.Min(Hw, hh);
                    }
                case Arch.Square: return Math.Max(ax - Hw, Math.Max(Top - y, y - Bottom));
                case Arch.Gothic: return dy < 0 ? Grain.Len(ax + c, dy) - r : Math.Max(ax - Hw, y - Bottom);
                case Arch.Segment: return dy < 0 ? Math.Max(Grain.Len(dx, y - c) - r, ax - Hw) : Math.Max(ax - Hw, y - Bottom);
                case Arch.Horseshoe: return Math.Min(Grain.Len(dx, dy) - Hw, Math.Max(ax - Hw * 0.8f, Math.Max(y - Bottom, Spring - y)));
                case Arch.Keyhole: return Math.Min(Grain.Len(dx, dy) - Hw, Math.Max(ax - Hw * (0.45f + 0.3f * Grain.Clamp01(dy / (Bottom - Spring))), Math.Max(y - Bottom, Spring - y)));
                case Arch.Trefoil:
                    {
                        var q = Hw * 0.55f; var top3 = Math.Min(Grain.Len(dx, dy + Hw * 0.55f), Grain.Len(ax - Hw * 0.45f, dy)) - q;
                        return Math.Min(top3, Math.Max(ax - Hw * 0.92f, Math.Max(y - Bottom, Spring - y)));
                    }
                default: return dy < 0 ? Grain.Len(dx, dy) - Hw : Math.Max(ax - Hw, y - Bottom);
            }
        }
        public bool In(int x, int y) => D(x + 0.5f, y + 0.5f) < 0;
        public int X0 => (int)(Cx - Hw) - 1; public int X1 => (int)(Cx + Hw) + 2; public int Y0 => (int)Top - 1; public int Y1 => (int)Bottom + 1;
    }

    /// <summary>What moves in a room: a sprite of its atlas that loops, flickers, breathes, slides or turns.</summary>
    internal sealed class Piece
    {
        public enum Kind { Loop, Flicker, Breathe, Slide, Swing }
        public Kind How; public int[] Frames; public float X, Y, Fps = 12, Phase, Period = 3, Vx, Vy, BobX, BobY, OrbitY, BobPeriod = 4, Dim = 1; public bool Behind; public Blend Blend = Blend.Alpha; public IRect? Clip;
    }

    internal sealed class Cloudlet { public EmitterConfig Config; public bool Behind; public IRect? Clip; public int Seed; public float Splash; }

    /// <summary>A room already painted: pixels and what moves in it, with no texture yet (it is made outside the main thread).</summary>
    internal sealed class PlaceImage
    {
        public int W, H, AtlasW, AtlasH; public Rgba[] Room, Sky, Halo, Atlas; public Rgba Floor;
        public readonly List<(IRect at, int ox, int oy)> Sprites = new List<(IRect, int, int)>(); public readonly List<Piece> Pieces = new List<Piece>(); public readonly List<Cloudlet> Air = new List<Cloudlet>();
        public readonly List<(int x, int y)> Stars = new List<(int, int)>(); public Rgba StarColor = new Rgba(226, 220, 255); public float Storm;
    }
}
