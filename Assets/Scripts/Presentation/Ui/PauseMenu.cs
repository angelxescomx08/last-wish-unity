using System;

namespace LastWish.Presentation
{
    public enum PauseAction { None, Resume, Settings, Guide, Leave, Abandon }

    /// <summary>ui/pause_menu.py: pause overlay and the run buttons.</summary>
    public sealed class PauseMenu
    {
        public static readonly RectF PauseButton = new RectF(232, 16, 64, 36);
        private const int StatsGap = 6;
        private readonly Art art;
        /// <summary>What it asks before doing it (None: nothing).</summary>
        public PauseAction Asking { get; private set; }
        public bool Confirming => Asking != PauseAction.None;
        public int Selected { get; private set; }
        public PauseAction Action { get; private set; }
        private float t;
        private readonly bool keeps; private readonly string leaving;
        private const int Top = 290, Step = 56, High = 48, Last = 4;
        private static readonly PauseAction[] Does = { PauseAction.Resume, PauseAction.Settings, PauseAction.Guide, PauseAction.Leave, PauseAction.Abandon };
        public static RectF ButtonRect(int i) => new RectF(425, Top + i * Step, 430, High);
        /// <summary>What can be chosen now: the menu (without the way out that keeps the run when it is not kept), or the first and the last when it asks if she is sure.</summary>
        private int[] Choices => Confirming ? new[] { 0, Last } : keeps ? new[] { 0, 1, 2, 3, Last } : new[] { 0, 1, 2, Last };

        /// <summary><paramref name="keeps"/>: the run can be left and gone on with another day; <paramref name="leaving"/>: from where, when it is not exactly from here (it asks first).</summary>
        public PauseMenu(Art art, int selected = 0, bool keeps = false, string leaving = null) { this.art = art; Selected = selected; this.keeps = keeps; this.leaving = leaving; }

        public void HandleEvent(in InputEvent e)
        {
            if (Action != PauseAction.None) return;
            if (e.Type == EventType.KeyDown)
            {
                if (e.Key == Key.Escape) { if (Confirming) { Asking = PauseAction.None; Selected = 0; } else Action = PauseAction.Resume; }
                else if (e.Key == Key.Up || e.Key == Key.Down || e.Key == Key.Tab)
                { var all = Choices; var i = Array.IndexOf(all, Selected); Selected = all[((i < 0 ? 0 : i + (e.Key == Key.Up ? -1 : 1)) % all.Length + all.Length) % all.Length]; }
                else if (e.IsConfirmKey && !e.Repeat) Activate();
            }
            else if (e.Type == EventType.MouseMove) { foreach (var i in Choices) if (ButtonRect(i).Contains(e.Pos)) Selected = i; }
            else if (e.IsLeftDown)
                foreach (var i in Choices) if (ButtonRect(i).Contains(e.Pos)) { Selected = i; Activate(); break; }
        }

        public void Update(float dt) => t += Math.Max(0f, Math.Min(dt, 0.1f));

        private void Activate()
        {
            if (Confirming) { if (Selected == Last) Action = Asking; else Asking = PauseAction.None; return; }
            var does = Does[Selected];
            if (does == PauseAction.Abandon || does == PauseAction.Leave && leaving != null) { Asking = does; Selected = 0; } else Action = does;
        }

        public void Draw(Canvas canvas)
        {
            canvas.Fill(new RectF(0, 0, Canvas.Width, Canvas.Height), new Rgba(5, 8, 16, 205));
            var panel = new RectF(350, 132, 580, 488);
            PixelUi.Panel(canvas, art, panel);
            PixelUi.Ribbon(canvas, art, panel.CenterX, panel.Y + 6, "PAUSA", 17);
            Text(canvas, Asking == PauseAction.Abandon ? "¿Abandonar la partida?" : Asking == PauseAction.Leave ? "¿Guardar y salir?" : "Partida en pausa", 34, 640, 200, new Rgba(237, 227, 207));
            Text(canvas, Asking == PauseAction.Abandon ? "Perderás el progreso de esta partida." : Asking == PauseAction.Leave ? leaving : keeps ? "La partida se guarda sola." : "La partida se detiene hasta que vuelvas.", 19, 640, 250, new Rgba(200, 190, 170));
            var labels = Confirming ? new[] { "Cancelar", null, null, null, Asking == PauseAction.Leave ? "Guardar y salir" : "Abandonar y volver al menú" } : new[] { "Reanudar", "Ajustes", "Cómo se juega", "Guardar y salir", "Abandonar partida…" };
            var icons = Confirming ? new string[Last + 1] : new[] { "hourglass", "gear", "spoil", "banner", "unplayable" };
            foreach (var i in Choices)
            {
                var danger = i > 0;
                PixelUi.Button(canvas, art, ButtonRect(i), labels[i], danger ? "bronze" : "gold", i == Selected ? ButtonState.Hover : ButtonState.Idle, icons[i], null, t,
                    i == Selected && !danger ? (float)(0.4 + 0.3 * Math.Sin(t * 4)) : 0f, 22);
            }
            if (Device.Touch) return;
            float x = 640 - 150;
            foreach (var (key, text) in new[] { ("↑↓", "seleccionar"), ("Enter", "aceptar"), ("Esc", "volver") })
            {
                var cap = PixelUi.Keycap(canvas, art, x, 594, key);
                var label = Txt.OutlinedAt(canvas, art.Fonts.Get(14), text, Anchor.MidLeft, cap.Right + 5, 594, new Rgba(200, 190, 170));
                x = cap.Right + 5 + label.W + 26;
            }
        }

        private void Text(Canvas canvas, string text, int size, float cx, float cy, Rgba color) =>
            Txt.OutlinedAt(canvas, art.Fonts.Get(size), text, Anchor.Center, cx, cy, color);

        public static RectF? PauseButtonRect(Scene scene)
        {
            if (scene.HasOverlay || scene.HidePauseButton) return null;
            return scene.PauseButtonRect ?? PauseButton;
        }

        public static RectF? StatsButtonRect(Scene scene)
        {
            var pause = PauseButtonRect(scene);
            if (pause == null) return null;
            return new RectF(pause.Value.Right + StatsGap, pause.Value.Y, pause.Value.W, pause.Value.H);
        }

        private static ButtonState State(RectF rect, (float x, float y) mouse, bool pressed) =>
            rect.Contains(mouse) ? (pressed ? ButtonState.Press : ButtonState.Hover) : ButtonState.Idle;

        private static void HoverLabel(Canvas canvas, Art art, RectF rect, string text)
        {
            var font = art.Fonts.Get(13);
            var (w, h) = Txt.OutlinedSize(font, text);
            var box = Txt.Place(w, h, Anchor.MidTop, rect.CenterX, rect.Bottom + 6).Inflate(12, 6);
            if (box.X < 0) box.X = 0; if (box.Right > Canvas.Width) box.X = Canvas.Width - box.W;
            if (box.Y < 0) box.Y = 0; if (box.Bottom > Canvas.Height) box.Y = Canvas.Height - box.H;
            canvas.Rect(box, new Rgba(14, 10, 18), 0, 4);
            canvas.Rect(box, new Rgba(176, 140, 72), 1, 4);
            Txt.OutlinedAt(canvas, font, text, Anchor.Center, box.CenterX, box.CenterY, new Rgba(250, 236, 206));
        }

        public static void DrawPauseButton(Canvas canvas, Art art, RectF rect, (float x, float y) mouse, bool pressed, float t)
        {
            PixelUi.Button(canvas, art, rect, "", "bronze", State(rect, mouse, pressed), "gear", "Esc", t);
            if (rect.Contains(mouse)) HoverLabel(canvas, art, rect, "Pausa");
        }

        public static void DrawStatsButton(Canvas canvas, Art art, RectF rect, (float x, float y) mouse, bool pressed, float t)
        {
            PixelUi.Button(canvas, art, rect, "", "bronze", State(rect, mouse, pressed), "helmet", "C", t);
            if (rect.Contains(mouse)) HoverLabel(canvas, art, rect, "Héroe y estadísticas");
        }

        /// <summary>The map is a button too: wide and with the floor in a fight, small beside the other two in the rooms. On the map itself there is none.</summary>
        public static RectF? MapButtonRect(Scene scene)
        {
            var stats = StatsButtonRect(scene); if (stats == null || scene is MapScene || scene is MainMenuScene || scene is RunWonScene) return null;
            return scene is CombatScene ? (RectF)CombatScene.MapRect : new RectF(stats.Value.Right + StatsGap, stats.Value.Y, stats.Value.W, stats.Value.H);
        }

        public static void DrawMapButton(Canvas canvas, Art art, RectF rect, int floor, (float x, float y) mouse, bool pressed, float t)
        {
            PixelUi.Button(canvas, art, rect, rect.W > 100 ? "Piso " + floor : "", "bronze", State(rect, mouse, pressed), "tower", "M", t, 0f, 14);
            if (rect.Contains(mouse)) HoverLabel(canvas, art, rect, "Ver el mapa del piso");
        }
    }
}
