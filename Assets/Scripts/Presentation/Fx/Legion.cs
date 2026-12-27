using System;
using System.Collections.Generic;
using System.Linq;
using LastWish.Domain;

namespace LastWish.Presentation
{
    /// <summary>
    /// The little soldiers of La Guerrera (user, 2026-12-27: «no queda claro el daño […] habría que añadir una especie de animación del soldadito […] unos
    /// poquitos, para el tema de rendimiento del celular»). A few of them run out from behind her, leap and bring their swords down on whoever they strike, and go in a
    /// puff; the one that stops a blow for her steps in with his shield up and falls. However many she leads, never more than <see cref="Most"/> are drawn
    /// (<see cref="MostOnAPhone"/> on a phone), and all of them come from one small sheet (Tools/SpriteEnemies/legion.py), so they are drawn together.
    /// </summary>
    public sealed class Legion
    {
        public const int Most = 6, MostOnAPhone = 4;
        /// <summary>How long they run before they leap, and how long after one the next one strikes.</summary>
        public const float RunTime = 0.21f, Rank = 0.07f;
        private const string Key = "Heroes/legion_sheet";

        private sealed class Runner
        {
            public string Who; public bool Falls; public float Age, Run, Loop;
            /// <summary>Where his feet are when he sets off, when he leaps, when his blow lands and when he is back on the floor.</summary>
            public (float x, float y) From, Leap, Hit, Land;
        }

        private readonly Art art; private readonly List<Runner> runners = new List<Runner>(Most * 2);
        private Tex sheet; private int cellW, cellH, scale; private (int x, int y) anchor;
        private readonly Dictionary<string, SpriteAnimation> clips = new Dictionary<string, SpriteAnimation>();
        private float strike;

        public Legion(Art art) { this.art = art; }
        /// <summary>The ones on screen, or about to be.</summary>
        public int Count => runners.Count;
        /// <summary>From when they set off until the first blow lands.</summary>
        public float StrikeAfter { get { Load(); return RunTime + strike; } }
        /// <summary>From when one steps in for her until he takes the blow.</summary>
        public const float StepIn = 0.09f;

        /// <summary>Reads the sheet (a small one) before it is needed.</summary>
        public void Load()
        {
            if (sheet != null) return;
            var meta = Json.Obj(Json.Parse(art.ReadText(Key))); cellW = Json.Int(meta.Get("cell_w")); cellH = Json.Int(meta.Get("cell_h")); scale = Math.Max(1, Json.Int(meta.Get("scale"), 2));
            var at = Json.Ints(meta.Get("anchor")); anchor = (at[0], at[1]);
            foreach (var pair in Json.Obj(meta.Get("animations")))
            { var a = Json.Obj(pair.Value); clips[pair.Key] = new SpriteAnimation(Json.Int(a.Get("row")), Json.Nums(a.Get("durations_ms")).Select(ms => (float)(ms / 1000.0)).ToArray(), (bool)a.Get("loop")); }
            strike = clips["soldier_attack"].SecondsUntil(Json.Int(meta.Get("strike"), 4)); sheet = art.Texture(Key);
        }

        /// <summary>How many are drawn against each enemy when <paramref name="counts"/> go for it: all of them while they are few; of a crowd, a few of each part and at least one.</summary>
        public static int[] Drawn(IReadOnlyList<Big> counts, int most)
        {
            var shown = new int[counts.Count]; if (counts.Count == 0) return shown;
            Big all = 0; foreach (var c in counts) all += c;
            if (all <= most) { for (var i = 0; i < shown.Length; i++) shown[i] = Math.Max(1, counts[i].Count(most)); return shown; }
            for (var i = 0; i < shown.Length; i++) shown[i] = 1;
            for (var left = most - shown.Length; left > 0; left--)
            {
                var best = -1; var need = 0.0;
                for (var i = 0; i < shown.Length; i++) { var n = Big.Share(counts[i], all) / (shown[i] + 1); if (counts[i] > shown[i] && n > need) { need = n; best = i; } }
                if (best < 0) break; shown[best]++;
            }
            return shown;
        }

        /// <summary>One of them sets off <paramref name="at"/> seconds from now, from <paramref name="from"/>, and strikes <paramref name="body"/> (what is drawn of the enemy, down to
        /// its feet) <see cref="StrikeAfter"/> later. <paramref name="place"/>: 0 the first against that enemy, 1 the next…</summary>
        public void Charge(bool captain, (float x, float y) from, RectF body, float at, int place)
        {
            Load(); var side = place % 2 == 0 ? 1 : -1; from = (from.x - 13 * place, from.y + 3 * (place % 3));
            var ground = body.Bottom + 3 * (place % 3); var reach = 30f + 9 * (place % 4);                   // his sword reaches some 48 px in front of his feet
            var hit = (x: Math.Max(from.x + 40, body.X + Math.Min(body.W * 0.4f, 46) - reach), y: Math.Min(ground - 6, body.CenterY + 26 + 9 * side));
            var leap = (from.x + (hit.x - from.x) * 0.42f, from.y); var land = (Math.Max(leap.Item1 + 10, body.X - 16 - 23 * place), ground);
            runners.Add(new Runner { Who = captain ? "captain" : "soldier", Age = -Math.Max(0, at), Run = RunTime, Loop = 0.17f * place, From = from, Leap = leap, Hit = hit, Land = land });
        }

        /// <summary>One steps in at <paramref name="feet"/>, takes the blow that lands in <paramref name="at"/> seconds and falls.</summary>
        public void Fall((float x, float y) feet, float at) { Load(); runners.Add(new Runner { Who = "soldier", Falls = true, Age = -Math.Max(0, at - StepIn), From = feet, Leap = feet, Hit = feet, Land = feet }); }

        public void Clear() => runners.Clear();

        public void Update(float dt)
        {
            if (!(dt > 0)) return;
            for (var i = runners.Count - 1; i >= 0; i--) { var r = runners[i]; r.Age += dt; if (r.Age >= r.Run + clips[r.Who + (r.Falls ? "_fall" : "_attack")].Total) runners.RemoveAt(i); }
        }

        /// <summary>The clip a runner is in, how far into it, where his feet are and how high over the floor.</summary>
        private (string clip, float t, float x, float floor, float up) Now(Runner r)
        {
            if (r.Falls) return ("_fall", r.Age, r.From.x, r.From.y, 0f);
            if (r.Age < r.Run) { var u = r.Age / r.Run; return ("_run", r.Age + r.Loop, r.From.x + (r.Leap.x - r.From.x) * u, r.From.y, 0f); }
            var t = r.Age - r.Run; const float drop = 0.09f;
            if (t < strike)
            {
                // he crouches as he goes, and the leap starts from the floor
                var u = t / strike; var q = MathX.Clamp01((u - 0.2f) / 0.8f); var x = r.Leap.x + (r.Hit.x - r.Leap.x) * (0.12f * Math.Min(1f, u / 0.2f) + 0.88f * q); var far = Math.Abs(r.Hit.x - r.Leap.x);
                var floor = r.Leap.y + (r.Land.y - r.Leap.y) * q; return ("_attack", t, x, floor, (r.Land.y - r.Hit.y) * q + (46f + far * 0.09f) * 4 * q * (1 - q));
            }
            var d = MathX.Clamp01((t - strike) / drop); return ("_attack", t, r.Hit.x + (r.Land.x - r.Hit.x) * d, r.Land.y, (r.Land.y - r.Hit.y) * (1 - d * d));
        }

        /// <summary>Behind her and over the enemies: the shadows first, then all of them.</summary>
        public void Draw(Canvas canvas)
        {
            if (runners.Count == 0) return;
            foreach (var r in runners)
                if (r.Age >= 0) { var (_, _, x, floor, up) = Now(r); GroundShadow.Draw(canvas, art, x, floor, (r.Who == "captain" ? 46 : 38) - Math.Min(16, up * 0.12f), scale, 1f - Math.Min(0.55f, up / 260f)); }
            foreach (var r in runners)
            {
                if (r.Age < 0) continue; var (name, t, x, floor, up) = Now(r); var clip = clips[r.Who + name];
                canvas.Blit(new Sprite(sheet, clip.FrameAt(t) * cellW, clip.Row * cellH, cellW, cellH), Snap(x) - anchor.x * scale, Snap(floor - up) - anchor.y * scale, scale);
            }
        }
        private static float Snap(float v) => (float)Math.Floor(v / 2) * 2;
    }
}
