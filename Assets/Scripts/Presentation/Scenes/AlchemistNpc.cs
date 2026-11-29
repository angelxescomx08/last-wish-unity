using System;
using System.Collections.Generic;

namespace LastWish.Presentation
{
    /// <summary>What La Alquimista reacts to.</summary>
    public enum AlchemistCue { Enter, Idle, HoverCard, HoverRelic, HoverFused, HoverPoor, Pick, Select, Fuse, Poor, Limit, Cancel, AllDone }

    /// <summary>La Alquimista's lines (on screen, so in Spanish). <c>{item}</c> is a card's or relic's name, <c>{short}</c> the
    /// gold that is missing. Her words never need the gender of what she talks about.</summary>
    public static class AlchemistLines
    {
        public static readonly IReadOnlyDictionary<AlchemistCue, string[]> All = new Dictionary<AlchemistCue, string[]>
        {
            [AlchemistCue.Enter] = new[]
            {
                "Bienvenido a mi taller. Dos cosas entran, una sale.", "¿Traes algo que merezca fundirse?",
                "Cuidado con el humo rosa: es lo único que no cobro.", "Lo que el mundo separa, yo lo junto. Por un precio.",
                "Pasa. Mis matraces llevan hirviendo desde que bajaste.",
            },
            [AlchemistCue.Idle] = new[]
            {
                "La materia no se crea ni se destruye. Se fusiona.", "Este brebaje tiene tres siglos. O tres días. Pierdo la cuenta.",
                "Dicen que la Piedra Filosofal existe. Yo digo que es carísima.", "El uróboro se muerde la cola para siempre. Qué hambre.",
                "Dos cosas mediocres pueden dar una peligrosa.", "No toques el alambique. Lo digo por tus cejas.",
            },
            [AlchemistCue.HoverCard] = new[] { "¿{item}? Tiene buena mezcla.", "Eso se funde bien con casi todo.", "{item}... huelo potencial.", "Buena base para una fusión." },
            [AlchemistCue.HoverRelic] = new[] { "{item} brilla más con compañía.", "Una reliquia sola se aburre.", "Junta dos y su poder sube un grado." },
            [AlchemistCue.HoverFused] = new[] { "Eso ya pasó por mi matraz. Sin el Uróboros no aguanta otra.", "Ya está fundido. Para seguir hace falta el Uróboros." },
            [AlchemistCue.HoverPoor] = new[] { "Te faltan {short} monedas para esa mezcla.", "Con esa bolsa no llega ni para el vapor." },
            [AlchemistCue.Pick] = new[] { "Bien: {item}. ¿Con qué lo juntamos?", "{item} al matraz. Ahora el otro ingrediente.", "Primer ingrediente: {item}." },
            [AlchemistCue.Select] = new[] { "Así quedará. ¿Lo fundimos?", "Mira el resultado. Una vez hecho, no se separa.", "Buena mezcla. ¿Adelante?" },
            [AlchemistCue.Fuse] = new[] { "¡Que se vuelvan uno!", "¡Por el fuego rosa!", "¡Solve et coagula!", "¡Dos en uno!" },
            [AlchemistCue.Poor] = new[] { "Sin oro no hay alquimia.", "Te faltan {short} de oro. El matraz no fía.", "Vuelve con la bolsa más llena." },
            [AlchemistCue.Limit] = new[]
            {
                "Una fusión de cartas y una de reliquias por piso. Mis matraces necesitan descanso.",
                "Eso ya lo fundiste en este piso. Vuelve en el siguiente.",
                "Ni el fuego rosa da para más hoy. A menos que tengas la Piedra Filosofal.",
            },
            [AlchemistCue.Cancel] = new[] { "¿Lo piensas? La materia puede esperar.", "Como quieras. Los ingredientes no se van a ningún sitio." },
            [AlchemistCue.AllDone] = new[] { "Ya fundiste lo que podías en este piso. ¡Ve a probarlo!", "Nada más que mezclar por hoy. Buen viaje." },
        };

        public static string Fill(string line, string item, int shortBy) =>
            line.Replace("{item}", item ?? "eso").Replace("{short}", shortBy.ToString("#,0", System.Globalization.CultureInfo.InvariantCulture).Replace(",", " "));
    }

    /// <summary>What La Alquimista says and when (<see cref="NpcSpeech{TCue}"/>).</summary>
    public sealed class AlchemistSpeech : NpcSpeech<AlchemistCue>
    {
        public AlchemistSpeech(int seed) : base(seed, AlchemistLines.All, AlchemistCue.Idle, AlchemistLines.Fill) { }

        /// <summary>The animation a line starts with: she raises the flask to greet you (and when nothing is left to fuse), lifts
        /// it high for the fusion itself, shakes her head at a refusal; the other lines have none (she just talks).</summary>
        public static string ReactionOf(AlchemistCue cue)
        {
            switch (cue)
            {
                case AlchemistCue.Enter: case AlchemistCue.AllDone: return "greet";
                case AlchemistCue.Fuse: return "cast";
                case AlchemistCue.Poor: case AlchemistCue.Limit: return "no";
                default: return null;
            }
        }
    }

    /// <summary>Which animation of La Alquimista plays (<see cref="NpcPose"/>); when the room is quiet she swirls her flask.</summary>
    public sealed class AlchemistPose : NpcPose
    {
        public AlchemistPose(int seed) : base(seed, "ponder") { }
        public void Update(float dt, AlchemistSpeech speech, NpcSheet sheet) => Update(dt, speech.Lines, AlchemistSpeech.ReactionOf(speech.Cue), speech.Talking, sheet);
    }

    /// <summary>La Alquimista's sheet: Tools/VfxLab/alchemist.html → export_alchemist_art.py → Resources/Game/Alchemist.</summary>
    public static class AlchemistSheet
    {
        public static NpcSheet Load(Art art) => NpcSheet.Load(art, "Alchemist/alchemist");
    }

    /// <summary>
    /// La Alquimista's alembic, drawn by code in native pixels (shown ×2, docs/art-style.md): a glass retort of pink brew on a
    /// brass tripod over an oil lamp, its spout running down into a small receiving flask; ramps lit from the upper left with
    /// Bayer dither and one ink outline. The lamp's flame and the bubbles are drawn live by the room.
    /// </summary>
    public static class AlchemistAlembic
    {
        public const int W = 44, H = 44;
        private static readonly int[,] Bayer = { { 0, 8, 2, 10 }, { 12, 4, 14, 6 }, { 3, 11, 1, 9 }, { 15, 7, 13, 5 } };
        private static float B(int x, int y) => (Bayer[y & 3, x & 3] + 0.5f) / 16f;
        private static readonly Rgba Ink = new Rgba(7, 5, 12), GlassIn = new Rgba(18, 26, 44);
        private static readonly Rgba[] Glass = { new Rgba(38, 50, 74), new Rgba(74, 90, 122), new Rgba(125, 143, 176), new Rgba(184, 200, 224), new Rgba(238, 246, 255) };
        private static readonly Rgba[] Brew = { new Rgba(58, 14, 42), new Rgba(122, 31, 85), new Rgba(200, 64, 138), new Rgba(255, 138, 196), new Rgba(255, 224, 240) };
        private static readonly Rgba[] Gold = { new Rgba(94, 70, 38), new Rgba(138, 106, 58), new Rgba(217, 178, 106), new Rgba(244, 220, 156) };
        public static readonly Rgba[] Flame = { new Rgba(19, 126, 163), new Rgba(47, 196, 230), new Rgba(143, 241, 255), new Rgba(230, 254, 255) };
        /// <summary>Where the spout's mouth and the lamp's wick are, in native pixels (the room puts the bubbles and the flame there).</summary>
        public static readonly (float x, float y) Mouth = (38.5f, 27.5f), Wick = (15.5f, 34.5f);

        public static Sprite Sprite(Art art) => new Sprite(art.Procedural("alchemist_alembic", W, H, Pixels));

        private static bool Bulb(int x, int y) { float dx = (x + 0.5f - 15.5f) / 9.5f, dy = (y + 0.5f - 18.5f) / 8.5f; return dx * dx + dy * dy <= 1; }
        private static bool InBulb(int x, int y) { float dx = (x + 0.5f - 15.5f) / 8.0f, dy = (y + 0.5f - 18.5f) / 7.0f; return dx * dx + dy * dy <= 1; }
        private static bool Seg(int x, int y, float x0, float y0, float x1, float y1, float r)
        {
            float px = x + 0.5f, py = y + 0.5f, dx = x1 - x0, dy = y1 - y0, l = Math.Max(1e-4f, dx * dx + dy * dy);
            var t = Math.Max(0, Math.Min(1, ((px - x0) * dx + (py - y0) * dy) / l));
            float ex = px - (x0 + t * dx), ey = py - (y0 + t * dy);
            return ex * ex + ey * ey <= r * r;
        }
        private static bool Spout(int x, int y) => Seg(x, y, 21, 11.5f, 30, 6.5f, 1.6f) || Seg(x, y, 30, 6.5f, 37.5f, 24.5f, 1.4f);
        private static bool Receiver(int x, int y) { float dx = (x + 0.5f - 38.5f) / 4.4f, dy = (y + 0.5f - 34.5f) / 5.0f; return dx * dx + dy * dy <= 1 || x >= 37 && x <= 39 && y >= 27 && y <= 31; }
        private static bool Ring(int x, int y) => y >= 27 && y <= 28 && x >= 6 && x <= 25;
        private static bool Leg(int x, int y) => y > 28 && y < H - 1 && (Seg(x, y, 7.5f, 28.5f, 4.5f, 42.5f, 0.8f) || Seg(x, y, 23.5f, 28.5f, 26.5f, 42.5f, 0.8f));
        private static bool Lamp(int x, int y) { float dx = (x + 0.5f - 15.5f) / 4.6f, dy = (y + 0.5f - 39.5f) / 3.2f; return dx * dx + dy * dy <= 1 && y < H - 1 || x >= 15 && x <= 16 && y >= 35 && y <= 36; }

        public static Rgba[] Pixels()
        {
            var px = new Rgba[W * H];
            bool Solid(int x, int y) => x >= 0 && y >= 0 && x < W && y < H && (Bulb(x, y) || Spout(x, y) || Receiver(x, y) || Ring(x, y) || Leg(x, y) || Lamp(x, y));
            for (var y = 0; y < H; y++)
                for (var x = 0; x < W; x++)
                {
                    if (!Solid(x, y)) continue;
                    var i = y * W + x;
                    float t;
                    if (Bulb(x, y) && InBulb(x, y))
                    {
                        // the brew fills the lower part and stays level; dark glass above it
                        if (y >= 18) { t = 3.1f - (x - 9) / 9f - (y - 18) / 6f + (B(x, y) - 0.5f) * 0.8f; px[i] = Brew[Math.Max(1, Math.Min(4, (int)Math.Round(t)))]; }
                        else px[i] = GlassIn;
                        if (y == 18) px[i] = Brew[3];
                        continue;
                    }
                    if (Receiver(x, y) && !Spout(x, y))
                    {
                        float dx = (x + 0.5f - 38.5f) / 3.0f, dy = (y + 0.5f - 34.5f) / 3.6f;
                        if (dx * dx + dy * dy <= 1) { px[i] = y >= 34 ? Brew[y >= 37 ? 1 : 2] : GlassIn; continue; }
                    }
                    if (Ring(x, y) || Leg(x, y) || Lamp(x, y) && !(x >= 15 && x <= 16 && y >= 35 && y <= 36))
                    { t = 2.4f - (x - 8) / 14f - (y - 27) / 18f + (B(x, y) - 0.5f) * 0.8f; px[i] = Gold[Math.Max(0, Math.Min(3, (int)Math.Round(t)))]; continue; }
                    if (Lamp(x, y)) { px[i] = Gold[0]; continue; }
                    // glass: pale edges lit from the upper left
                    t = 2.6f - (x - 8) / 16f - (y - 8) / 16f + (B(x, y) - 0.5f) * 0.8f;
                    px[i] = Glass[Math.Max(0, Math.Min(4, (int)Math.Round(t)))];
                }
            px[13 * W + 11] = Glass[4]; px[14 * W + 10] = Glass[4];   // a glint on the bulb
            var outline = new List<int>();
            for (var y = 0; y < H; y++)
                for (var x = 0; x < W; x++)
                    if (!Solid(x, y) && (Solid(x - 1, y) || Solid(x + 1, y) || Solid(x, y - 1) || Solid(x, y + 1))) outline.Add(y * W + x);
            foreach (var i in outline) px[i] = Ink;
            return px;
        }

        /// <summary>The oil lamp's little cyan flame under the retort (2 px blocks, ×2 grain).</summary>
        public static void DrawFlame(Canvas canvas, float left, float top, float t)
        {
            var (wx, wy) = Wick;
            var h = 3 + (int)(2.5 * (0.5 + 0.5 * Math.Sin(t * 9) * Math.Sin(t * 3.7 + 1)));
            for (var j = 0; j < h; j++)
            {
                var col = Flame[Math.Max(0, Math.Min(3, 3 - j * 3 / Math.Max(1, h)))];
                var w = j < h - 1 ? 4 : 2;
                var sway = j == h - 1 && (int)(t * 8) % 2 == 0 ? 2 : 0;
                canvas.Fill(new RectF((float)Math.Floor((left + wx * 2 - w / 2f) / 2) * 2 + sway, top + wy * 2 - 4 - j * 2, w, 2), col);
            }
        }
    }
}
