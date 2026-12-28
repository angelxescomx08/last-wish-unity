using System;
using System.Collections.Generic;

namespace LastWish.Presentation
{
    /// <summary>
    /// The settings, the same ones from the main menu and in the middle of a run (user, 2026-12-27: «que haya una opción para configurar el juego desde la pantalla […] cuando estás jugando»): the sound with bars that can be
    /// dragged, the picture and the help. Everything is applied as it is touched; whoever opened it saves the preferences when <see cref="Dismissed"/>.
    /// </summary>
    public sealed class SettingsPanel
    {
        public enum Row { Music, Effects, ShowFps, FpsLimit, Fullscreen, FightSpeed, Teach, Sums, Back }
        public static readonly IRect Plate = new IRect(240, 44, 800, 632), BackButton = new IRect(490, 594, 300, 50);
        public const int RowTop = 104, RowH = 52, RowStep = 58, BarW = 220;
        private const float Step = 0.1f;
        public static readonly float[] Speeds = { 1f, 1.5f, 2f };
        private static readonly Rgba Cream = Colors.Cream, Gilt = new Rgba(255, 216, 128), Dim = new Rgba(186, 176, 160), Lit = new Rgba(108, 204, 104), Unlit = new Rgba(62, 52, 60);
        private readonly GameContext game; private readonly List<Row> rows = new List<Row>(); private readonly bool inRun;
        private int selected; private float t; private Row? dragging; private (float x, float y) mouse; private bool pressed;
        public bool Dismissed { get; private set; }
        public IReadOnlyList<Row> Rows => rows;
        public Row Selected => rows[selected];
        private Preferences Prefs => game.Prefs;
        private Art Art => game.Art;

        /// <param name="inRun">Opened in the middle of a run: the way back says so.</param>
        public SettingsPanel(GameContext game, bool inRun)
        {
            this.game = game; this.inRun = inRun; rows.AddRange(new[] { Row.Music, Row.Effects, Row.ShowFps, Row.FpsLimit });
            if (game.SetFullscreen != null) rows.Add(Row.Fullscreen);
            rows.AddRange(new[] { Row.FightSpeed, Row.Teach, Row.Sums, Row.Back });
        }

        /// <summary>The frames a second that can be asked for (0: no limit; not on a phone, where it would only drain the battery).</summary>
        public static int[] Limits => Device.Touch ? new[] { 30, 60, 120 } : new[] { 30, 60, 120, 144, 0 };
        public static RectF RowRect(int i) => new RectF(Plate.X + 28, RowTop + i * RowStep, Plate.W - 56, RowH);
        /// <summary>The bar of a volume and the buttons at its sides (also those of a list of values).</summary>
        public static (RectF less, RectF bar, RectF more) Control(int i)
        {
            var r = RowRect(i); var more = new RectF(r.Right - 84 - 44, r.Y + 4, 44, 44); var bar = new RectF(more.X - 10 - BarW, r.CenterY - 10, BarW, 20);
            return (new RectF(bar.X - 10 - 44, r.Y + 4, 44, 44), bar, more);
        }

        public static string Label(Row row)
        {
            switch (row)
            {
                case Row.Music: return "Música"; case Row.Effects: return "Efectos de sonido"; case Row.ShowFps: return "Mostrar los FPS"; case Row.FpsLimit: return "Límite de FPS";
                case Row.Fullscreen: return "Pantalla completa"; case Row.FightSpeed: return "Ritmo del combate"; case Row.Teach: return "Explicar cada cosa la primera vez"; case Row.Sums: return "Decir de dónde salen los números"; default: return "Volver";
            }
        }
        private static string Icon(Row row)
        {
            switch (row)
            {
                case Row.Music: return "banner"; case Row.Effects: return "attack_3"; case Row.ShowFps: return "hourglass"; case Row.FpsLimit: return "second_gear"; case Row.Fullscreen: return "rune";
                case Row.FightSpeed: return "blades"; case Row.Teach: return "spoil"; default: return "quill";
            }
        }
        public string Value(Row row)
        {
            switch (row)
            {
                case Row.Music: return Percent(Prefs.MusicVolume); case Row.Effects: return Percent(Prefs.SfxVolume); case Row.ShowFps: return YesNo(Prefs.ShowFps); case Row.FpsLimit: return Prefs.FpsLimit == 0 ? "Sin límite" : Prefs.FpsLimit + " FPS";
                case Row.Fullscreen: return YesNo(game.IsFullscreen?.Invoke() ?? false); case Row.FightSpeed: return "×" + Prefs.FightSpeed.ToString("0.#", System.Globalization.CultureInfo.InvariantCulture); case Row.Teach: return YesNo(Prefs.Teach); case Row.Sums: return YesNo(Prefs.ShowSums); default: return "";
            }
        }
        private static string Percent(float v) => v > 0 ? MathX.Round(v * 100) + "%" : "Mudo";
        private static string YesNo(bool on) => on ? "Sí" : "No";
        private static bool IsVolume(Row row) => row == Row.Music || row == Row.Effects;
        private static bool IsList(Row row) => row == Row.FpsLimit || row == Row.FightSpeed;
        private float VolumeOf(Row row) => row == Row.Music ? Prefs.MusicVolume : Prefs.SfxVolume;

        // ------------------------------------------------------------------ input
        public void HandleEvent(in InputEvent e)
        {
            if (Dismissed) return;
            if (e.Type == EventType.KeyDown)
            {
                if (e.Key == Key.Escape) Leave();
                else if (e.Key == Key.Up || e.Key == Key.Down || e.Key == Key.Tab) Select(((selected + (e.Key == Key.Up ? -1 : 1)) % rows.Count + rows.Count) % rows.Count);
                else if (e.Key == Key.Left || e.Key == Key.Right) Change(Selected, e.Key == Key.Left ? -1 : 1);
                else if (e.IsConfirmKey && !e.Repeat) { if (Selected == Row.Back) Leave(); else if (!IsVolume(Selected)) Change(Selected, 1); }
                return;
            }
            if (e.Type == EventType.MouseMove)
            {
                mouse = e.Pos; if (dragging.HasValue) { Drag(e.X); return; }
                var over = At(e.Pos); if (over >= 0) Select(over);
            }
            else if (e.IsLeftUp) { mouse = e.Pos; pressed = false; if (dragging.HasValue) { dragging = null; game.Sound.PlayConfirm(); } }
            else if (e.IsLeftDown)
            {
                mouse = e.Pos; pressed = true; var i = At(e.Pos); if (i < 0) return;
                selected = i; var row = rows[i]; if (row == Row.Back) { Leave(); return; }
                var (less, bar, more) = Control(i);
                if (IsVolume(row)) { if (less.Contains(e.Pos)) Change(row, -1); else if (more.Contains(e.Pos)) Change(row, 1); else if (bar.Inflate(8, 26).Contains(e.Pos)) { dragging = row; Drag(e.X); } }
                else Change(row, IsList(row) && less.Contains(e.Pos) ? -1 : 1);
            }
        }

        private int At((float x, float y) p) { for (var i = 0; i < rows.Count; i++) if ((rows[i] == Row.Back ? (RectF)BackButton : RowRect(i)).Contains(p)) return i; return -1; }
        private void Select(int i) { if (i != selected) { selected = i; game.Sound.PlayNav(); } }
        private void Leave() { Dismissed = true; game.Sound.PlayCancel(); }
        private void Drag(float x) { var (_, bar, _) = Control(rows.IndexOf(dragging.Value)); SetVolume(dragging.Value, (float)Math.Round(MathX.Clamp01((x - bar.X) / bar.W), 2)); }

        private void SetVolume(Row row, float volume)
        {
            volume = Math.Max(0f, Math.Min(1f, volume)); if (row == Row.Music) Prefs.MusicVolume = volume; else Prefs.SfxVolume = volume;
            game.Sound.SetVolumes(Prefs.SfxVolume, Prefs.MusicVolume);
        }

        private void Change(Row row, int way)
        {
            switch (row)
            {
                case Row.Music: case Row.Effects: SetVolume(row, (float)Math.Round(VolumeOf(row) + way * Step, 1)); break;
                case Row.ShowFps: Prefs.ShowFps = !Prefs.ShowFps; break;
                case Row.FpsLimit: Prefs.FpsLimit = Next(Limits, Prefs.FpsLimit, way); break;
                case Row.Fullscreen: game.SetFullscreen?.Invoke(!(game.IsFullscreen?.Invoke() ?? false)); break;
                case Row.FightSpeed: Prefs.FightSpeed = Next(Speeds, Prefs.FightSpeed, way); break;
                case Row.Teach: Prefs.Teach = !Prefs.Teach; if (Prefs.Teach) Prefs.Seen.Clear(); break;   // on again: from the beginning
                case Row.Sums: Prefs.ShowSums = !Prefs.ShowSums; break;
                default: return;
            }
            game.Sound.PlayConfirm();
        }
        private static T Next<T>(T[] all, T now, int way) { var i = Array.IndexOf(all, now); return all[((i < 0 ? 0 : i + way) % all.Length + all.Length) % all.Length]; }

        // ------------------------------------------------------------------ drawing
        public void Update(float dt) => t += Math.Max(0f, Math.Min(dt, 0.1f));

        public void Draw(Canvas canvas)
        {
            canvas.Fill(new RectF(0, 0, Canvas.Width, Canvas.Height), new Rgba(5, 8, 16, inRun ? 205 : 120));
            PixelUi.Panel(canvas, Art, Plate); PixelUi.Ribbon(canvas, Art, Plate.CenterX, Plate.Y + 8, "AJUSTES", 18);
            for (var i = 0; i < rows.Count; i++) if (rows[i] != Row.Back) DrawRow(canvas, i);
            var hot = Selected == Row.Back; PixelUi.Button(canvas, Art, BackButton, inRun ? "Volver a la pausa" : "Volver", "gold", hot ? pressed ? ButtonState.Press : ButtonState.Hover : ButtonState.Idle, null, "Esc", t, 0f, 18);
        }

        private void DrawRow(Canvas canvas, int i)
        {
            var row = rows[i]; var r = RowRect(i); var hot = selected == i; var ink = hot ? Gilt : Cream;
            canvas.Rect(r, hot ? new Rgba(44, 32, 40, 220) : new Rgba(22, 16, 24, 190), 0, 6); if (hot) canvas.Rect(r, new Rgba(176, 140, 72), 2, 6);
            var icon = Art.Icon(Icon(row)); if (icon.Valid) canvas.BlitRect(icon, new RectF(r.X + 12, (float)Math.Floor(r.CenterY - icon.H), icon.W * 2, icon.H * 2), Rgba.White);
            PixelUi.InkText(canvas, Art, Label(row), 20, Anchor.MidLeft, r.X + 54, r.CenterY - 1, ink);
            var (less, bar, more) = Control(i); var value = Value(row);
            if (IsVolume(row))
            {
                var volume = VolumeOf(row); Small(canvas, less, "−", volume > 0); Small(canvas, more, "+", volume < 1); Touchables.Grip(canvas, bar.Inflate(8, 26));
                canvas.Rect(bar, new Rgba(12, 8, 14), 0, 4); var full = (float)Math.Round(bar.W * volume); if (full > 0) canvas.Rect(new RectF(bar.X, bar.Y, full, bar.H), volume > 0 ? Lit : Unlit, 0, 4);
                for (var k = 1; k < 10; k++) canvas.Fill(new RectF(bar.X + k * bar.W / 10f, bar.Y + 4, 2, bar.H - 8), new Rgba(0, 0, 0, 90));
                canvas.Rect(bar, hot ? Gilt : new Rgba(120, 100, 84), 2, 4); var knob = new RectF((float)Math.Floor(bar.X + full) - 6, bar.Y - 7, 12, bar.H + 14); canvas.Rect(knob, dragging == row ? Rgba.White : Cream, 0, 3); canvas.Rect(knob, new Rgba(40, 26, 20), 2, 3);
                PixelUi.InkText(canvas, Art, value, 20, Anchor.MidRight, r.Right - 12, r.CenterY - 1, volume > 0 ? Lit : new Rgba(230, 120, 104));
            }
            else if (IsList(row))
            {
                var box = new RectF(bar.X, r.Y + 8, bar.W, r.H - 16); Small(canvas, less, "<", true); Small(canvas, more, ">", true); Touchables.Button(canvas, box);
                canvas.Rect(box, new Rgba(12, 8, 14), 0, 4); canvas.Rect(box, new Rgba(120, 100, 84), 2, 4); PixelUi.InkText(canvas, Art, value, 20, Anchor.Center, box.CenterX, box.CenterY - 1, Gilt);
            }
            else
            {
                Touchables.Button(canvas, r); var on = value == "Sí"; var box = new RectF(bar.Right - 72, r.CenterY - 15, 72, 30); canvas.Rect(box, on ? new Rgba(44, 110, 48) : Unlit, 0, 15); canvas.Rect(box, hot ? Gilt : new Rgba(120, 100, 84), 2, 15);
                canvas.Rect(new RectF(on ? box.Right - 28 : box.X + 4, box.Y + 4, 24, 22), Cream, 0, 11); PixelUi.InkText(canvas, Art, value, 20, Anchor.MidLeft, box.Right + 16, r.CenterY - 1, on ? Lit : Dim);
            }
        }

        private void Small(Canvas canvas, RectF r, string sign, bool enabled) =>
            PixelUi.Button(canvas, Art, r, sign, "bronze", !enabled ? ButtonState.Off : r.Contains(mouse) ? pressed ? ButtonState.Press : ButtonState.Hover : ButtonState.Idle, null, null, t, 0f, 20);
    }
}
