using System;
using System.Collections.Generic;

namespace LastWish.Presentation
{
    /// <summary>
    /// A room of <see cref="Places"/> behind a fight. From back to front: the sky with its stars and what crosses it, the room with its holes, its light added on top,
    /// what moves in it (flames, glows, water, gears, fog) and the air. Everything depends only on the time and the seed, and lands on whole native pixels.
    /// </summary>
    public sealed class PlaceBackdrop : IBackdrop
    {
        private const int Scale = 2; private static int serial;
        public PlacePlan Plan { get; }
        private readonly PlaceImage img; private readonly Sprite sky, room, halo; private readonly Sprite[] sprites; private readonly List<(ParticleSystem system, bool behind)> air = new List<(ParticleSystem, bool)>(); private readonly Art art; private readonly string key;
        public float Time { get; private set; }
        public int PieceCount => img.Pieces.Count;
        public int ParticleCount { get { var n = 0; foreach (var (s, _) in air) n += s.Count; return n; } }

        public PlaceBackdrop(Art art, PlacePlan plan, float budget = 1f, bool tall = false)
        {
            this.art = art; Plan = plan; img = Places.Prepare(plan, tall).Result; key = "place_" + plan.Seed.ToString("x") + "_" + serial++;
            sky = new Sprite(art.Procedural(key + "_sky", img.W, img.Sky.Length / img.W, () => img.Sky)); room = new Sprite(art.Procedural(key + "_room", img.W, img.H, () => img.Room)); halo = new Sprite(art.Procedural(key + "_halo", img.W / 2, img.H / 2, () => img.Halo));
            var atlas = art.Procedural(key + "_atlas", img.AtlasW, img.AtlasH, () => img.Atlas); sprites = new Sprite[img.Sprites.Count]; for (var i = 0; i < sprites.Length; i++) { var r = img.Sprites[i].at; sprites[i] = new Sprite(atlas, r.X, r.Y, r.W, r.H); }
            foreach (var a in img.Air)
            {
                var clip = a.Clip.HasValue ? (a.Clip.Value.X, a.Clip.Value.Y, a.Clip.Value.W, a.Clip.Value.H) : ((float, float, float, float)?)null;
                var splash = a.Splash > 0 ? new ParticleSystem(new EmitterConfig { Rate = 0, Lifetime = (0.15f, 0.3f), Vx = (-24, 24), Vy = (-45, -20), Gravity = 380, Colors = a.Config.Colors, Capacity = 12 }, Scale, a.Seed + 1, budget: budget) : null;
                var s = new ParticleSystem(a.Config, Scale, a.Seed, clip, splash, budget); s.Prewarm(4f); air.Add((s, a.Behind));
            }
        }

        /// <summary>Lets its textures go: every fight has its own.</summary>
        public void Release() { foreach (var part in new[] { "_sky", "_room", "_halo", "_atlas" }) art.Unload(key + part); }

        public void Update(float dt) { dt = Math.Max(0f, dt); Time += dt; foreach (var (s, _) in air) s.Update(dt); }

        private static float Mod(float a, float b) => ((a % b) + b) % b;
        private static RectF Native(IRect r) => new RectF(r.X * Scale, r.Y * Scale, r.W * Scale, r.H * Scale);

        public void Draw(Canvas canvas)
        {
            var t = Time; canvas.Blit(sky, 0, 0, Scale); DrawStars(canvas, t);
            if (img.Storm > 0) { var u = Mod(t, img.Storm); var k = u < 0.07f ? 0.5f : u > 0.14f && u < 0.2f ? 0.8f : u >= 0.2f && u < 0.5f ? 0.8f * (0.5f - u) / 0.3f : 0; if (k > 0) canvas.Fill(new RectF(0, 0, img.W * Scale, PlacePainter.FloorY * Scale), new Rgba((int)(120 * k), (int)(130 * k), (int)(170 * k)), Blend.Add); }
            Pieces(canvas, t, true); foreach (var (s, behind) in air) if (behind) s.Draw(canvas);
            canvas.Blit(room, 0, 0, Scale); if (img.H * Scale < Canvas.Height) canvas.Fill(new RectF(0, img.H * Scale, img.W * Scale, Canvas.Height - img.H * Scale), img.Floor); canvas.Blit(halo, 0, 0, Scale * 2, new Rgba(140, 140, 140), Blend.Add);
            Pieces(canvas, t, false); foreach (var (s, behind) in air) if (!behind) s.Draw(canvas);
        }

        private void DrawStars(Canvas canvas, float t)
        {
            void Dot(int x, int y, Rgba c) => canvas.Fill(new RectF(x * Scale, y * Scale, Scale, Scale), c);
            for (var k = 0; k < img.Stars.Count; k++)
            {
                var u = Mod(t / (2.7f + 0.7f * (k % 9)) + 0.17f * k, 1f); if (u > 0.16f) continue; var (x, y) = img.Stars[k]; var peak = u > 0.04f && u < 0.12f; Dot(x, y, peak ? Rgba.White : img.StarColor); if (!peak || k % 3 != 0) continue; var arm = img.StarColor.Scaled(0.7); Dot(x - 1, y, arm); Dot(x + 1, y, arm); Dot(x, y - 1, arm); Dot(x, y + 1, arm);
            }
        }

        private void Pieces(Canvas canvas, float t, bool behind)
        {
            for (var i = 0; i < img.Pieces.Count; i++)
            {
                var p = img.Pieces[i]; if (p.Behind != behind) continue; int f; float x = p.X, y = p.Y; if (p.BobX != 0) x += p.BobX * (float)Math.Sin(t * 6.2832f / p.BobPeriod + p.Phase); if (p.BobY != 0) y += p.BobY * (float)Math.Sin(t * 6.2832f / p.BobPeriod + p.Phase * 2); else if (p.OrbitY != 0) y += p.OrbitY * (float)Math.Cos(t * 6.2832f / p.BobPeriod + p.Phase);
                switch (p.How)
                {
                    case Piece.Kind.Flicker: f = CryptBackdrop.GlowLevel(i, t + p.Phase); break;
                    case Piece.Kind.Breathe: f = Math.Min(p.Frames.Length - 1, (int)((0.5 - 0.5 * Math.Cos(t / p.Period * Math.PI * 2 + p.Phase)) * p.Frames.Length)); break;
                    case Piece.Kind.Swing: f = Math.Min(p.Frames.Length - 1, (int)((Math.Sin(t * 6.2832f / p.Period + p.Phase) + 1) / 2 * p.Frames.Length)); break;
                    default: f = Math.Min(p.Frames.Length - 1, (int)Mod(t * p.Fps + p.Phase * p.Frames.Length, p.Frames.Length)); break;
                }
                var cut = p.Frames[f]; var s = sprites[cut]; x = (float)Math.Floor(x) + img.Sprites[cut].ox; y = (float)Math.Floor(y) + img.Sprites[cut].oy;
                if (p.How != Piece.Kind.Slide) { Put(canvas, s, x, y, p.Blend, p.Dim); continue; }
                var clip = p.Clip.Value; canvas.PushClip(Native(clip));
                if (p.Vy != 0) { var h = s.H; for (var yy = y + (int)Mod(t * p.Vy, h) - h; yy < clip.Bottom; yy += h) Put(canvas, s, x, yy, p.Blend); }
                else if (s.W < 40) Put(canvas, s, clip.X - 40 + Mod(x - clip.X + 40 + t * p.Vx, p.Period), y, p.Blend);
                else { var w = s.W; for (var xx = clip.X + (int)Mod(t * p.Vx, w) - w; xx < clip.Right; xx += w) Put(canvas, s, xx, y, p.Blend); }
                canvas.PopClip();
            }
        }
        private static void Put(Canvas canvas, Sprite s, float x, float y, Blend blend, float dim = 1) => canvas.Blit(s, (float)Math.Floor(x) * Scale, (float)Math.Floor(y) * Scale, Scale, dim < 1 ? new Rgba((int)(255 * dim), (int)(255 * dim), (int)(255 * dim)) : Rgba.White, blend);
    }
}
