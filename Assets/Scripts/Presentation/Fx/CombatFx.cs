using System;
using System.Collections.Generic;

namespace LastWish.Presentation
{
    /// <summary>
    /// Who does what to whom in a fight, drawn over the battlefield in the game's pixel language (docs/art-style.md: 2 px
    /// blocks, white cores, colour at the edges, light added): a bolt that carries each blow from whoever deals it to whoever
    /// takes it, a slash across the one hit (a ring of points for spells), a shield that rises in front of the hero when she
    /// gains block (it flashes when it stops a blow and breaks apart when it gives), arrows that rise round whoever grows
    /// stronger and sink round whoever is weakened, a rune circle and a column of light at the hero's feet when she plays a
    /// power, and a red pulse at the edges of the screen with a shake when she is wounded. Every effect waits for the frame
    /// it belongs to (the strike frame), like the sounds (<see cref="SoundCues"/>); nothing is random per frame.
    /// </summary>
    public sealed class CombatFx
    {
        public enum ShieldMode { Gain, Hold, Break }
        private enum Kind { Bolt, Slash, Impact, Shield, Rise, Sigil, Blade, Wave, Blaze }
        private sealed class Fx
        {
            public Kind Kind; public float Age, Life, Flight; public (float x, float y) From, To; public RectF Rect;
            public Rgba[] Pal; public bool Flip; public ShieldMode Mode; public int Seed;
            /// <summary>How much it has grown (0: as it is new; each point doubles it).</summary>
            public float Might; public int Size = 3; public Rgba? Tint; public bool Echo;
        }

        // ramps, white core first (docs/art-style.md 2.2: cyan/violet magic, warm accents)
        public static readonly Rgba[] Warm = { Rgba.White, new Rgba(255, 240, 196), new Rgba(255, 184, 90), new Rgba(190, 92, 34) };
        public static readonly Rgba[] Violet = { Rgba.White, new Rgba(240, 224, 255), new Rgba(199, 155, 255), new Rgba(138, 71, 207) };
        public static readonly Rgba[] Cyan = { Rgba.White, new Rgba(230, 254, 255), new Rgba(143, 241, 255), new Rgba(47, 196, 230) };
        public static readonly Rgba[] Blood = { Rgba.White, new Rgba(255, 206, 196), new Rgba(255, 92, 80), new Rgba(170, 28, 40) };
        public static readonly Rgba[] Ward = { Rgba.White, new Rgba(206, 236, 255), new Rgba(104, 178, 255), new Rgba(40, 90, 200) };
        public static readonly Rgba[] Gold = { Rgba.White, new Rgba(255, 242, 186), new Rgba(255, 204, 84), new Rgba(200, 122, 24) };
        public static readonly Rgba[] Steel = { Rgba.White, new Rgba(226, 238, 255), new Rgba(158, 188, 226), new Rgba(92, 104, 168) };
        public static readonly Rgba[] Ember = { new Rgba(255, 244, 206), new Rgba(255, 206, 96), new Rgba(255, 128, 40), new Rgba(150, 44, 16) };
        public static readonly Rgba[] Curse = { new Rgba(246, 236, 255), new Rgba(210, 170, 255), new Rgba(150, 84, 220), new Rgba(85, 36, 138) };
        public static readonly Rgba[] Toxic = { new Rgba(236, 255, 214), new Rgba(170, 240, 120), new Rgba(90, 196, 70), new Rgba(40, 110, 40) };
        public static readonly Rgba[] Fusion = { Rgba.White, new Rgba(255, 224, 240), new Rgba(255, 138, 196), new Rgba(200, 64, 138) };

        /// <summary>The most that growth shows.</summary>
        public const float TopMight = 5f;
        private static readonly Rgba GoldTint = new Rgba(255, 214, 110), EmberTint = new Rgba(255, 132, 84);
        /// <summary>The colours of what has grown: its own, then gold, then fire.</summary>
        private static Rgba[] Hotter(Rgba[] pal, int step) => step <= 0 ? pal : step == 1 ? Gold : Ember;

        private readonly Art art;
        private readonly List<Fx> list = new List<Fx>(64);
        private readonly List<(float at, int weight)> wounds = new List<(float, int)>();
        private readonly List<(float at, float might)> quakes = new List<(float, float)>();
        private float hurt, hurtStrength, shake, shakeAmp, shakeT;
        public const float SlashReveal = 0.09f;

        public CombatFx(Art art) { this.art = art; }

        public int Count => list.Count;

        /// <summary>A bolt from <paramref name="from"/> that reaches <paramref name="to"/> in <paramref name="arrive"/> seconds
        /// after <paramref name="flight"/> seconds in the air (shorter when the blow lands sooner).</summary>
        public void Bolt((float x, float y) from, (float x, float y) to, float arrive, float flight, Rgba[] pal, float might = 0f)
        {
            flight = Math.Min(flight, arrive);
            if (flight < 0.03f) return;
            list.Add(new Fx { Kind = Kind.Bolt, From = from, To = to, Flight = flight, Life = flight, Age = -(arrive - flight), Pal = pal, Might = might });
        }

        /// <summary>A crescent slash across <paramref name="target"/> at <paramref name="at"/>; <paramref name="fromRight"/> for
        /// blows that come from the right (the enemies').</summary>
        public void Slash(RectF target, float at, Rgba[] pal, bool fromRight = false, int seed = 0, float might = 0f)
        {
            list.Add(new Fx { Kind = Kind.Slash, Rect = target, Age = -Math.Max(0, at), Life = 0.36f, Pal = pal, Flip = fromRight, Seed = seed, Might = might });
            // a blow that has grown cuts more times, crossed, wider and hotter
            var more = Math.Min(4, (int)(might + 0.3f));
            for (var j = 1; j <= more; j++)
                list.Add(new Fx { Kind = Kind.Slash, Rect = target, Age = -Math.Max(0, at) - 0.045f * j, Life = 0.36f, Pal = Hotter(pal, j - 1), Flip = fromRight ^ j % 2 == 1, Seed = seed + j, Might = might * (1f - 0.12f * j), Echo = true });
            Ground(target, at, pal, might);
        }

        /// <summary>From twice as strong on, a wave runs along the ground; from four times, the screen shakes.</summary>
        private void Ground(RectF target, float at, Rgba[] pal, float might)
        {
            if (might >= 1f) list.Add(new Fx { Kind = Kind.Wave, Rect = target, Age = -Math.Max(0, at), Life = 0.5f, Pal = Hotter(pal, (int)(might / 1.6f)), Might = might });
            if (might >= 2f) quakes.Add((Math.Max(0, at), might));
        }

        /// <summary>A spell landing at (x, y): a ring of points and thrown stars.</summary>
        public void Impact((float x, float y) at, float when, Rgba[] pal, float might = 0f)
        {
            list.Add(new Fx { Kind = Kind.Impact, To = at, Age = -Math.Max(0, when), Life = 0.5f, Pal = pal, Might = might });
            if (might >= 2f) quakes.Add((Math.Max(0, when), might));
        }

        /// <summary>The hero's shield in front of her at <paramref name="front"/>: gained, holding a blow or breaking.</summary>
        public void Shield((float x, float y) front, float at, ShieldMode mode, float might = 0f)
            => list.Add(new Fx { Kind = Kind.Shield, To = front, Age = -Math.Max(0, at), Life = mode == ShieldMode.Gain ? 0.75f : mode == ShieldMode.Hold ? 0.5f : 0.6f, Mode = mode, Pal = Ward, Might = might });

        /// <summary>Arrows rising round <paramref name="area"/> (sinking when <paramref name="down"/>), a ring at its feet when rising.</summary>
        public void Rise(RectF area, float at, Rgba[] pal, bool down = false, float might = 0f)
            => list.Add(new Fx { Kind = Kind.Rise, Rect = area, Age = -Math.Max(0, at), Life = 0.85f + 0.07f * might, Pal = pal, Flip = down, Might = might });

        /// <summary>The Fuego an enemy carries burns it: its badge at <paramref name="badge"/> flares and throws a spark, and flames climb over <paramref name="area"/>; the more
        /// it has grown, the higher they go.</summary>
        public void Blaze(RectF area, (float x, float y) badge, float at, float might = 0f)
        {
            Bolt(badge, (area.CenterX, area.Bottom - area.H * 0.3f), Math.Max(0, at) + 0.16f, 0.16f, Ember, might);
            list.Add(new Fx { Kind = Kind.Blaze, Rect = area, From = badge, Age = -Math.Max(0, at), Life = BlazeFrames / BlazeFps, Pal = Ember, Might = might });
        }

        /// <summary>A power taking hold: a rune circle at <paramref name="feet"/> and a column of light rising from it.</summary>
        public void Sigil((float x, float y) feet, float at, Rgba[] pal)
            => list.Add(new Fx { Kind = Kind.Sigil, To = feet, Age = -Math.Max(0, at), Life = 1.05f, Pal = pal });

        /// <summary>The hero is wounded at <paramref name="at"/>: the screen's edges pulse red and it shakes (weight 0–2).</summary>
        public void Hurt(float at, int weight) => wounds.Add((Math.Max(0, at), Math.Max(0, Math.Min(2, weight))));

        private const float StuckT = 0.34f;
        /// <summary>A dagger thrown from <paramref name="from"/> that sinks into <paramref name="to"/> at <paramref name="arrive"/> and stays there a moment.</summary>
        public void Blade((float x, float y) from, (float x, float y) to, float arrive, float flight, Rgba[] pal, float might = 0f)
        {
            Throw(from, to, arrive, flight, pal, might);
            var more = Math.Min(5, (int)(might * 1.4f + 0.2f));   // the one that has grown brings others with it, in a fan
            for (var j = 1; j <= more; j++)
            {
                var side = (j % 2 == 0 ? 1 : -1) * (j + 1) / 2;
                Throw((from.x + 16 * side, from.y - 12 * Math.Abs(side)), (to.x + 17 * side, to.y + 13 * side), arrive + 0.03f * j, flight, pal, Math.Max(0f, might - 0.8f * Math.Abs(side)));
            }
        }

        /// <summary>One blade: bigger, golden and then red-hot as its might grows.</summary>
        private void Throw((float x, float y) from, (float x, float y) to, float arrive, float flight, Rgba[] pal, float might)
        {
            var heat = might >= 3f ? 2 : might >= 1.4f ? 1 : 0;
            list.Add(new Fx { Kind = Kind.Blade, From = from, To = to, Flight = flight, Life = flight + StuckT, Age = -Math.Max(0, arrive - flight), Pal = Hotter(pal, heat), Might = might,
                Size = might >= 2.4f ? 5 : might >= 0.9f ? 4 : 3, Tint = heat == 2 ? EmberTint : heat == 1 ? GoldTint : (Rgba?)null });
        }

        /// <summary>Blades raining on <paramref name="target"/>: the middle one lands at <paramref name="at"/>, the others round it just before and after.</summary>
        public void BladeRain(RectF target, float at, Rgba[] pal, float might = 0f)
        {
            var count = BladesOf(might);
            for (var k = 0; k < count; k++)
            {
                var row = k % 6; var wave = k / 6;   // six at a time, each wave between the marks of the one before
                var x = target.X + target.W * (0.08f + 0.168f * row + 0.056f * (wave % 3)) + (k % 2 == 0 ? -5 : 4);
                var y = target.Bottom - 8 - (k * 5 % 4) * 7 - (k % 3 == 1 ? target.H * 0.3f : k % 7 == 5 ? target.H * 0.55f : 0);
                // the first ones to turn golden (then red-hot) are few; when it has grown a lot, all of them
                var own = Math.Max(0f, might * 1.25f - (k * 5 % 6) * 0.32f);
                Throw((x + 74, y - 330), (x, y), at + 0.045f * ((row * 7 + 3) % 6 - 2) + 0.06f * wave, 0.26f, pal, own);
            }
            Ground(target, at, pal, might);
        }

        /// <summary>Blades of a rain on each enemy: 6 when it is new, 4 more each time it doubles.</summary>
        public static int BladesOf(float might) => 6 + (int)Math.Round(4 * Math.Max(0f, Math.Min(TopMight, might)));

        public void Clear() { list.Clear(); wounds.Clear(); quakes.Clear(); hurt = shake = 0; }

        public void Update(float dt)
        {
            if (!(dt > 0)) return;
            dt = Math.Min(0.1f, dt);
            for (var i = list.Count - 1; i >= 0; i--) { list[i].Age += dt; if (list[i].Age >= list[i].Life) list.RemoveAt(i); }
            for (var i = wounds.Count - 1; i >= 0; i--)
            {
                var (at, w) = wounds[i]; at -= dt;
                if (at > 0) { wounds[i] = (at, w); continue; }
                wounds.RemoveAt(i);
                hurt = HurtT; hurtStrength = Math.Max(hurt > 0 ? hurtStrength : 0, 0.45f + 0.25f * w);
                shake = ShakeT; shakeAmp = Math.Max(shakeAmp * (shake > 0 ? 1 : 0), 4 + 2 * w); shakeT = 0;
            }
            for (var i = quakes.Count - 1; i >= 0; i--)
            {
                var (at, m) = quakes[i]; at -= dt;
                if (at > 0) { quakes[i] = (at, m); continue; }
                quakes.RemoveAt(i); shakeAmp = Math.Max(shake > 0 ? shakeAmp : 0, 2 * (float)Math.Floor(m)); shake = ShakeT; shakeT = 0;
            }
            hurt = Math.Max(0, hurt - dt);
            if (shake > 0) { shake = Math.Max(0, shake - dt); shakeT += dt; if (shake <= 0) shakeAmp = 0; }
        }

        private const float HurtT = 0.42f, ShakeT = 0.24f;

        /// <summary>The screen shake of a wound (2 px steps).</summary>
        public (int x, int y) ShakeOffset()
        {
            if (shake <= 0) return (0, 0);
            var (x, y) = ForgeFx.Shake(shakeT, ShakeT, shakeAmp);
            return ((int)x, (int)y);
        }

        public void Draw(Canvas canvas)
        {
            foreach (var f in list)
            {
                if (f.Age < 0) continue;
                switch (f.Kind)
                {
                    case Kind.Bolt: DrawBolt(canvas, f); break;
                    case Kind.Slash: DrawSlash(canvas, f); break;
                    case Kind.Impact: DrawImpact(canvas, f); break;
                    case Kind.Shield: DrawShield(canvas, f); break;
                    case Kind.Rise: DrawRise(canvas, f); break;
                    case Kind.Sigil: DrawSigil(canvas, f); break;
                    case Kind.Blade: DrawBlade(canvas, f); break;
                    case Kind.Wave: DrawWave(canvas, f); break;
                    case Kind.Blaze: DrawBlaze(canvas, f); break;
                }
            }
        }

        /// <summary>The red pulse at the screen's edges while the hero is wounded (over everything of the fight).</summary>
        public void DrawScreen(Canvas canvas)
        {
            if (hurt <= 0) return;
            var u = 1 - hurt / HurtT; var k = (u < 0.15f ? u / 0.15f : 1 - (u - 0.15f) / 0.85f) * hurtStrength;
            if (k <= 0.01f) return;
            canvas.PushAlpha(k);
            canvas.BlitRect(Vignette(), new RectF(0, 0, Canvas.Width, Canvas.Height), Rgba.White);
            canvas.PopAlpha();
        }

        private Sprite Vignette() => new Sprite(art.Procedural("combat_hurt_vignette", 160, 90, () =>
        {
            var px = new Rgba[160 * 90];
            for (var y = 0; y < 90; y++)
                for (var x = 0; x < 160; x++)
                {
                    var d = Math.Sqrt(Math.Pow((x - 79.5) / 88.0, 2) + Math.Pow((y - 44.5) / 54.0, 2));
                    px[y * 160 + x] = new Rgba(190, 16, 28, (int)(235 * Math.Pow(MathX.Clamp01((d - 0.58) / 0.5), 1.5)));
                }
            return px;
        }, smooth: true));

        // ------------------------------------------------------------------ pieces
        private static float Snap(double v) => (float)Math.Floor(v / 2) * 2;
        private static void Block(Canvas c, float x, float y, int s, Rgba col) => c.Fill(new RectF(Snap(x) - s / 2f, Snap(y) - s / 2f, s, s), col, Blend.Add);
        private static Rgba Ramp(Rgba[] pal, float t) => pal[Math.Max(0, Math.Min(pal.Length - 1, (int)(t * pal.Length)))];

        private static (float x, float y) BoltAt(Fx f, float u)
        {
            var lift = Math.Min(70f, Math.Abs(f.To.x - f.From.x) * 0.14f);
            var mid = ((f.From.x + f.To.x) / 2, Math.Min(f.From.y, f.To.y) - lift);
            return ForgeFx.Curve(f.From, mid, f.To, u * (0.65f + 0.35f * u));   // a little faster as it lands
        }

        private void DrawBolt(Canvas c, Fx f)
        {
            var u = MathX.Clamp01(f.Age / f.Flight);
            var fat = 1f + 0.28f * f.Might; var tail = 9 + (int)(2 * f.Might);
            for (var j = tail; j >= 1; j--)
            {
                var uj = u - j * 0.05f; if (uj < 0) continue;
                var (x, y) = BoltAt(f, uj); var k = 1 - j / (tail + 1f);
                Block(c, x, y, Math.Max(2, (int)Math.Round(5 * fat * k / 2) * 2), Glows.Scaled(Ramp(f.Pal, 0.25f + 0.75f * j / (tail + 1f)), 0.35 + 0.65 * k));
            }
            var (hx, hy) = BoltAt(f, u);
            Glows.Draw(c, art, hx, hy, (int)(18 * fat), Glows.Scaled(f.Pal[2], 0.7));
            Block(c, hx, hy, 2 * (int)Math.Round(3 * fat), f.Pal[1]);
            ForgeFx.Star4(c, hx, hy, 3 + (int)f.Might, f.Pal[2]);
        }

        /// <summary>The dagger of the blades, point up: 7x17 art pixels.</summary>
        private static readonly string[] Dagger = { "...k...", "..kwk..", "..kwk..", ".kwlsk.", ".kwlsk.", ".kwlsk.", ".kwlsk.", ".kwlsk.", ".kwlsk.", ".kwlsk.", ".kllsk.", "kggggdk", ".kgddk.", "..kvk..", "..kvk..", "..kgk..", "...k..." };
        private Sprite DaggerSprite() => new Sprite(art.Procedural("fx_dagger", 7, 17, () =>
        {
            var px = new Rgba[7 * 17];
            for (var y = 0; y < 17; y++)
                for (var x = 0; x < 7; x++)
                    switch (Dagger[y][x])
                    {
                        case 'k': px[y * 7 + x] = new Rgba(10, 8, 20); break; case 'w': px[y * 7 + x] = Rgba.White; break; case 'l': px[y * 7 + x] = new Rgba(196, 214, 240); break; case 's': px[y * 7 + x] = new Rgba(108, 126, 176); break;
                        case 'g': px[y * 7 + x] = new Rgba(236, 184, 84); break; case 'd': px[y * 7 + x] = new Rgba(158, 98, 34); break; case 'v': px[y * 7 + x] = new Rgba(116, 62, 170); break; default: px[y * 7 + x] = new Rgba(0, 0, 0, 0); break;
                    }
            return px;
        }));

        private void DrawBlade(Canvas c, Fx f)
        {
            var dx = f.To.x - f.From.x; var dy = f.To.y - f.From.y; var angle = (float)(Math.Atan2(dx, -dy) * 180 / Math.PI); var length = Math.Max(1f, (float)Math.Sqrt(dx * dx + dy * dy));
            var u = MathX.Clamp01(f.Age / f.Flight); var flying = f.Age < f.Flight; u *= 0.7f + 0.3f * u;
            float x = f.From.x + dx * u, y = f.From.y + dy * u; var scale = (float)f.Size; var fat = f.Size / 3f;
            if (flying)
                for (var j = 1; j <= 12; j++)   // the streak it leaves
                {
                    var back = j * 11f; if (back > length * u) break;
                    Block(c, x - dx / length * back, y - dy / length * back, 2 * (int)Math.Round((j < 4 ? 3 : j < 8 ? 2 : 1) * fat), Glows.Scaled(Ramp(f.Pal, 0.2f + 0.8f * j / 12f), 0.75 * (1 - j / 13f)));
                }
            else { x -= dx / length * 14; y -= dy / length * 14; }   // sunk in what it hit
            var stuck = f.Age - f.Flight; var alpha = flying ? 1f : MathX.Clamp01((StuckT - stuck) / 0.16f); var shiver = flying || stuck > 0.14f ? 0f : (float)Math.Sin(stuck * 90) * 7 * (1 - stuck / 0.14f);
            c.PushAlpha(alpha); c.BlitRotated(DaggerSprite(), Snap(x), Snap(y), -angle + shiver, scale, f.Tint ?? Rgba.White); c.PopAlpha();
            if (!flying && stuck < 0.12f) ForgeFx.Star4(c, f.To.x, f.To.y, 2 + (int)((4 + f.Might) * (1 - stuck / 0.12f)), f.Pal[1], 1 - stuck / 0.12f);
        }

        /// <summary>Point <paramref name="t"/> (0–1) of the crescent across <paramref name="r"/>: an arc that bulges up, turned
        /// to a diagonal, mirrored for blows from the right.</summary>
        private static (float x, float y) SlashAt(RectF r, float t, bool flip, float scale = 1f)
        {
            var R = Math.Max(30f, Math.Min(r.W, r.H) * 0.46f) * scale;
            var a = -2.6 + 2.05 * t;
            double lx = Math.Cos(a) * R, ly = Math.Sin(a) * R * 0.5 + R * 0.3;
            const double turn = 0.55; double cs = Math.Cos(turn), sn = Math.Sin(turn);
            var x = lx * cs - ly * sn; var y = lx * sn + ly * cs;
            if (flip) x = -x;
            return ((float)(r.CenterX + x), (float)(r.Y + r.H * 0.42f + y));
        }

        private void DrawSlash(Canvas c, Fx f)
        {
            var head = Math.Min(1f, f.Age / SlashReveal);
            var fade = f.Age < SlashReveal ? 1f : 1 - (f.Age - SlashReveal) / (f.Life - SlashReveal);
            var tail = f.Age < SlashReveal ? Math.Max(0, head - 0.8f) : 0f;
            const int steps = 26; var wide = 1f + 0.11f * f.Might; var thick = 1 + (int)(f.Might / 1.5f); if (f.Echo) wide *= 0.86f + 0.09f * (f.Seed % 4);
            for (var s = 0; s <= steps; s++)
            {
                var t = s / (float)steps; if (t < tail || t > head) continue;
                var (x, y) = SlashAt(f.Rect, t, f.Flip, wide);
                var w = 2 + (int)Math.Round((2 + thick) * Math.Sin(Math.PI * t)) * 2;
                var near = head < 1 ? MathX.Clamp01(1 - (head - t) * 4) : 0f;   // the cutting edge is white while it runs
                var col = near > 0.5f ? f.Pal[0] : Ramp(f.Pal, 0.3f + 0.7f * (1 - fade));
                Block(c, x, y, w, Glows.Scaled(col, fade));
                if (s % 2 == 0) { var (ix, iy) = SlashAt(f.Rect, t, f.Flip, 0.8f * wide); Block(c, ix, iy, 2, Glows.Scaled(f.Pal[2], 0.55 * fade)); }
            }
            if (f.Age >= SlashReveal * 0.6f)
            {
                var (mx, my) = SlashAt(f.Rect, 0.5f, f.Flip);
                var k = MathX.Clamp01(1 - (f.Age - SlashReveal * 0.6f) / 0.22f);
                if (k > 0) { Glows.Draw(c, art, mx, my, 34 + (int)(9 * f.Might), Glows.Scaled(f.Pal[2], 0.8 * k)); ForgeFx.Star4(c, mx, my, 2 + (int)((3 + f.Might) * k), f.Pal[1], k); }
            }
        }

        private void DrawImpact(Canvas c, Fx f)
        {
            var (x, y) = f.To;
            if (f.Age < 0.16f) Glows.Draw(c, art, x, y, 40 + (int)(12 * f.Might), Glows.Scaled(f.Pal[2], 1 - f.Age / 0.16f));
            for (var j = 0; j <= Math.Min(3, (int)(f.Might + 0.3f)); j++)   // a ring more each time it doubles, wider and hotter
                if (f.Age >= 0.05f * j) ForgeFx.Ring(c, x, y, f.Age - 0.05f * j, 0.42f, 10, 70 + 16 * j + 6 * f.Might, 24 + 6 * j, Hotter(f.Pal, j - 1)[2], 4);
            ForgeFx.StarBurst(c, x, y, f.Age, 0.45f, 6 + 2 * (int)f.Might, 60 + 12 * f.Might, f.Pal[1], 0.3f);
        }

        private void DrawShield(Canvas c, Fx f)
        {
            var icon = art.Icon("block");
            if (!icon.Valid) return;
            var (x, y) = f.To; var t = f.Age;
            var scale = (t < 0.08f ? 5 : 4) + (f.Mode == ShieldMode.Gain ? (int)(f.Might / 1.5f) : 0);
            var w = icon.W * scale; var h = icon.H * scale;
            if (f.Mode == ShieldMode.Break)
            {
                // the shield splits down the middle; the halves fall away turning and go out
                var u = t / f.Life; var a = 1 - u * u;
                var half = icon.W / 2;
                for (var side = -1; side <= 1; side += 2)
                {
                    var part = side < 0 ? icon.Sub(0, 0, half, icon.H) : icon.Sub(half, 0, icon.W - half, icon.H);
                    var px = x + side * (w / 4f + 70 * t); var py = y + 260 * t * t - 30 * t;
                    c.PushAlpha(a); c.BlitRotated(part, Snap(px), Snap(py), side * 160 * t, 4, Rgba.White); c.PopAlpha();
                }
                if (t < 0.12f) Glows.Draw(c, art, x, y, 46, Glows.Scaled(f.Pal[1], 1 - t / 0.12f));
                ForgeFx.StarBurst(c, x, y, t, 0.4f, 8, 70, f.Pal[1], 0.2f);
                return;
            }
            var rise = f.Mode == ShieldMode.Gain ? (float)Math.Round(4 * MathX.EaseOutCubic(Math.Min(1f, t / 0.3f))) * 2 : 0f;
            var fadeIn = f.Mode == ShieldMode.Gain ? Math.Min(1f, t / 0.06f) : 1f;
            var fadeOut = MathX.Clamp01((f.Life - t) / 0.28f);
            var alpha = fadeIn * fadeOut;
            var dst = new RectF(Snap(x - w / 2f), Snap(y - h / 2f - rise), w, h);
            Glows.Draw(c, art, x, y - rise, 44 + (int)(12 * f.Might), Glows.Scaled(f.Pal[3], 0.9 * alpha));
            c.PushAlpha(alpha); c.BlitRect(icon, dst, Rgba.White); c.PopAlpha();
            var flash = f.Mode == ShieldMode.Hold ? MathX.Clamp01(1 - t / 0.2f) : MathX.Clamp01(1 - t / 0.14f) * 0.6f;
            if (flash > 0) c.BlitRect(icon, dst, Glows.Scaled(Rgba.White, flash * c.Alpha), Blend.Add);
            ForgeFx.Ring(c, x, y - rise, t, f.Mode == ShieldMode.Hold ? 0.32f : 0.45f, 18, f.Mode == ShieldMode.Hold ? 56 : 74, 22, f.Pal[2], 4);
            for (var j = 1; j <= Math.Min(3, (int)(f.Might + 0.3f)); j++) if (t >= 0.06f * j) ForgeFx.Ring(c, x, y - rise, t - 0.06f * j, 0.45f, 18, 74 + 18 * j, 22 + 6 * j, Hotter(f.Pal, j - 1)[2], 4);
            if (f.Mode == ShieldMode.Hold) ForgeFx.StarBurst(c, x - (float)Math.Round(w * 0.3f), y, t, 0.32f, 5, 46, f.Pal[1], 2.4f);
        }

        private void DrawRise(Canvas c, Fx f)
        {
            var r = f.Rect; var down = f.Flip;
            var arrows = 5 + 2 * (int)(f.Might + 0.3f);
            for (var k = 0; k < arrows; k++)
            {
                var t = f.Age - 0.35f / arrows * k; const float life = 0.6f;
                if (t < 0 || t > life) continue;
                var u = t / life; var env = (float)Math.Sin(Math.PI * u);
                var x = r.X + r.W * (0.14f + 0.72f * (k * (f.Might >= 0.7f ? 3 : 1) % arrows) / (arrows - 1f)) + (k % 2 == 0 ? -6 : 6);
                var y0 = down ? r.Y + r.H * 0.18f : r.Bottom - r.H * 0.12f;
                var y = y0 + (down ? 1 : -1) * (12 + (64 + 8 * f.Might) * MathX.EaseOutCubic(u));
                Chevron(c, x, y, down, Glows.Scaled(f.Pal[1], env), Glows.Scaled(f.Pal[0], env));
                if (f.Might >= 2f && k % 2 == 0) Chevron(c, x, y + (down ? -10 : 10), down, Glows.Scaled(f.Pal[2], 0.8 * env), Glows.Scaled(f.Pal[1], env));
            }
            if (!down)
            {
                var u = MathX.Clamp01(f.Age / 0.55f);
                Ellipse(c, r.CenterX, r.Bottom - 6, 26 + 60 * MathX.EaseOutCubic(u), 7 + 14 * MathX.EaseOutCubic(u), 26, f.Age * 1.5f, Glows.Scaled(f.Pal[2], (1 - u) * (1 - u)), 4);
            }
        }

        /// <summary>The wave that a grown blow sends along the ground.</summary>
        private void DrawWave(Canvas c, Fx f)
        {
            var u = MathX.EaseOutCubic(MathX.Clamp01(f.Age / f.Life)); var k = (1 - u) * (1 - u); var r = f.Rect; var y = r.Bottom + 2;
            for (var j = 0; j < 1 + (int)(f.Might / 1.5f); j++)
                Ellipse(c, r.CenterX, y, (30 + 34 * f.Might) * (0.35f + 0.65f * u) * (1 - 0.22f * j), (8 + 7 * f.Might) * (0.35f + 0.65f * u) * (1 - 0.22f * j), 24 + 6 * (int)f.Might, 0.4f * j, Glows.Scaled(f.Pal[j == 0 ? 2 : 1], k), 4);
            for (var j = 0; j < 4 + 2 * (int)f.Might; j++)   // stones that jump
            {
                var side = j % 2 == 0 ? 1 : -1; var reach = (18 + 13 * f.Might) * (0.5f + 0.25f * (j * 3 % 5)); var h = (26 + 12 * f.Might) * (0.5f + 0.2f * (j * 7 % 4)); var t = f.Age / f.Life;
                Block(c, r.CenterX + side * reach * (0.6f + t), y - 4 * h * t * (1 - t), j % 3 == 0 ? 6 : 4, Glows.Scaled(f.Pal[1 + j % 3], 1 - t));
            }
        }

        /// <summary>An arrow head of 4 px blocks pointing up (or down), with a white tip.</summary>
        private static void Chevron(Canvas c, float x, float y, bool down, Rgba col, Rgba tip)
        {
            var d = down ? -1 : 1;
            for (var j = 1; j <= 3; j++) { Block(c, x - 4 * j, y + d * 4 * j, 4, col); Block(c, x + 4 * j, y + d * 4 * j, 4, col); }
            Block(c, x, y, 4, tip);
        }

        private static void Ellipse(Canvas c, float cx, float cy, float rx, float ry, int points, float spin, Rgba col, int size)
        {
            for (var k = 0; k < points; k++)
            {
                var a = spin + k * MathX.Tau / points;
                Block(c, (float)(cx + Math.Cos(a) * rx), (float)(cy + Math.Sin(a) * ry), size, col);
            }
        }

        // ------------------------------------------------------------------ flames
        private const int BlazeW = 76, BlazeH = 74, BlazeFrames = 14; private const float BlazeFps = 16f;
        /// <summary>From the edge to the core (docs/art-style.md, the fire of the Mago): fire has no ink outline.</summary>
        private static readonly Rgba[] Flame = { new Rgba(61, 15, 20), new Rgba(143, 36, 25), new Rgba(217, 83, 30), new Rgba(245, 151, 58), new Rgba(255, 212, 122), new Rgba(255, 246, 220) };
        /// <summary>The tongues of the fire: where they grow (0–1), how high, how wide and their beat; the ones at the sides are the tallest, so whoever burns is seen among them.</summary>
        private static readonly (float x, float high, float wide, float beat)[] Tongues = { (0.10f, 0.62f, 6.5f, 0.10f), (0.24f, 0.96f, 7.5f, 0.55f), (0.38f, 0.58f, 6.5f, 0.85f), (0.50f, 0.44f, 7f, 0.30f), (0.63f, 0.66f, 7f, 0.70f), (0.77f, 1f, 8f, 0.05f), (0.90f, 0.56f, 6f, 0.45f) };

        /// <summary>The frames of a fire that catches, roars and lifts off the ground, side by side. <paramref name="size"/> 0–2: how high it climbs; <paramref name="kin"/> 0–1:
        /// another one like it, to put beside it under somebody big.</summary>
        private Sprite BlazeSheet(int size, int kin) => new Sprite(art.Procedural("fx_blaze_" + size + "_" + kin, BlazeW * BlazeFrames, BlazeH, () =>
        {
            var px = new Rgba[BlazeW * BlazeFrames * BlazeH]; var tall = size == 0 ? 41f : size == 1 ? 50f : 60f; const float leaves = 0.5f; var row = new float[BlazeW];
            for (var f = 0; f < BlazeFrames; f++)
            {
                var t = f / BlazeFps; var caught = MathX.EaseOutCubic(MathX.Clamp01((t + 0.04f) / 0.2f)); var gone = MathX.Clamp01((t - leaves) / 0.36f);
                for (var y = 0; y < BlazeH; y++)
                {
                    Array.Clear(row, 0, BlazeW);
                    for (var k = 0; k < Tongues.Length; k++)
                    {
                        var (tx, high, wide, beat) = Tongues[k]; if (kin == 1) { high = Tongues[(k + 3) % Tongues.Length].high; beat += 0.37f; }
                        var h = tall * high * caught * (0.8f + 0.2f * (float)Math.Sin(MathX.Tau * (t * 3.3f + beat))) * (1 - 0.55f * gone); var foot = BlazeH - 8 - gone * (10 + 26 * high) - (float)Math.Sin(MathX.Tau * beat) * 2;
                        var v = (foot - y) / h; if (v < -0.12f || v >= 1) continue;
                        var body = v < 0.2f ? 0.62f + 0.38f * MathX.Clamp01((v + 0.12f) / 0.32f) : (float)Math.Pow(1 - (v - 0.2f) / 0.8f, 0.8);   // a drop: round below, a tip above
                        var half = wide * body * (1 - 0.5f * gone); var cx = tx * BlazeW + (float)Math.Sin(MathX.Tau * (t * 2.1f + beat) + v * 3.4f) * 5.5f * v; var top = (1.08f - 0.72f * Math.Max(0, v)) * (1 - 0.45f * gone);
                        for (var x = Math.Max(0, (int)(cx - half)); x < Math.Min(BlazeW, cx + half); x++) { var d = (x + 0.5f - cx) / half; row[x] = Math.Max(row[x], (1 - d * d) * top); }
                    }
                    for (var x = 0; x < BlazeW; x++)
                    {
                        var hot = row[x]; if (hot <= 0.05f || hot < 0.13f && (x + y) % 2 == 0) continue;   // its edge is dithered
                        px[y * BlazeW * BlazeFrames + f * BlazeW + x] = Flame[hot > 0.88f ? 5 : hot > 0.66f ? 4 : hot > 0.43f ? 3 : hot > 0.24f ? 2 : hot > 0.12f ? 1 : 0];
                    }
                }
            }
            return px;
        }));

        private void DrawBlaze(Canvas c, Fx f)
        {
            var frame = Math.Min(BlazeFrames - 1, (int)(f.Age * BlazeFps)); var u = f.Age / f.Life; var r = f.Rect; var size = Math.Min(2, (int)(f.Might / 1.2f + 0.2f));
            var cell = Math.Max(1, (int)Math.Round(r.H / 150f)) * 2; float one = BlazeW * cell, wide = Math.Max(one, r.W * 1.1f); var fires = Math.Max(1, (int)Math.Ceiling((wide - one) / (one * 0.8f)) + 1); var env = Math.Min(1f, f.Age / 0.08f) * MathX.Clamp01((1 - u) / 0.45f);
            var y0 = Snap(r.Bottom + 10 - BlazeH * cell);
            Glows.Draw(c, art, r.CenterX, r.Bottom - r.H * 0.25f, (int)(r.W * (0.6f + 0.06f * f.Might)), Glows.Scaled(f.Pal[2], 0.5 * env));
            for (var k = 0; k < fires; k++)
                c.BlitRect(BlazeSheet(size, k % 2).Sub(frame * BlazeW, 0, BlazeW, BlazeH), new RectF(Snap(r.CenterX - wide / 2 + (fires > 1 ? (wide - one) * k / (fires - 1) : 0)), y0, one, BlazeH * cell), Rgba.White);
            ForgeFx.Motes(c, new RectF(r.X, r.Y + r.H * 0.05f, r.W, r.H * 0.8f), f.Age * 2.2f, 9 + 3 * size, f.Pal[1], env);
            // the badge it comes from
            var (bx, by) = f.From; if (f.Age < 0.3f) Glows.Draw(c, art, bx, by, 34, Glows.Scaled(f.Pal[2], 1 - f.Age / 0.3f));
            ForgeFx.Ring(c, bx, by, f.Age, 0.34f, 16, 40, 18, f.Pal[1], 4);
        }

        private void DrawSigil(Canvas c, Fx f)
        {
            var (x, y) = f.To; var t = f.Age;
            var grow = MathX.EaseOutCubic(Math.Min(1f, t / 0.22f));
            var k = Math.Min(1f, t / 0.08f) * MathX.Clamp01((f.Life - t) / 0.45f);
            if (k <= 0) return;
            Ellipse(c, x, y, 78 * grow, 20 * grow, 30, t * 1.4f, Glows.Scaled(f.Pal[2], k), 4);
            Ellipse(c, x, y, 50 * grow, 12 * grow, 18, -t * 2.2f, Glows.Scaled(f.Pal[1], 0.8 * k), 2);
            for (var j = 0; j < 4; j++)
            {
                var a = t * 1.4f + j * MathX.Tau / 4;
                ForgeFx.Star4(c, (float)(x + Math.Cos(a) * 78 * grow), (float)(y + Math.Sin(a) * 20 * grow), 2, f.Pal[1], k);
            }
            // the column of light, brightest at her feet
            var h = 190 * grow;
            for (var s = 0; s < 10; s++)
            {
                var band = 1 - s / 10f;
                var sy = Snap(y - h * (s + 1) / 10f);
                c.Fill(new RectF(Snap(x - 22), sy, 44, Snap(h / 10f) + 2), Glows.Scaled(f.Pal[3], 0.32 * k * band), Blend.Add);
                c.Fill(new RectF(Snap(x - 6), sy, 12, Snap(h / 10f) + 2), Glows.Scaled(f.Pal[2], 0.5 * k * band), Blend.Add);
            }
            ForgeFx.Motes(c, new RectF(x - 40, y - h, 80, h), t, 8, f.Pal[1], k);
        }
    }
}
