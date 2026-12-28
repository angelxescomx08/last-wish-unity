using System;
using System.Collections.Generic;

namespace LastWish.Presentation
{
    public enum MenuAction { None, Continue, Play, Collection, Guide, Settings, Dev, Exit }

    /// <summary>Shared look helpers of the run screens (vignette, hero sprites).</summary>
    public static class Looks
    {
        /// <summary>main_menu_scene._vignette: 64×36 radial shade smooth-scaled to the screen.</summary>
        public static void Vignette(Canvas canvas, Art art)
        {
            var tex = art.Procedural("menu_vignette", 64, 36, () =>
            {
                var px = new Rgba[64 * 36];
                for (var y = 0; y < 36; y++)
                    for (var x = 0; x < 64; x++)
                    {
                        var d = Math.Sqrt(Math.Pow((x + 0.5) / 32 - 1, 2) + Math.Pow(((y + 0.5) / 18 - 0.9) * 1.1, 2));
                        var a = (int)Math.Min(210, 40 + 150 * Math.Pow(Math.Max(0.0, d - 0.35), 1.5));
                        px[y * 64 + x] = new Rgba(6, 4, 12, a);
                    }
                return px;
            }, smooth: true);
            canvas.BlitRect(new Sprite(tex), new RectF(0, 0, Canvas.Width, Canvas.Height), Rgba.White);
        }

        /// <summary>SpriteLoader.get_player_sprite drawn with midbottom at (x, bottom); returns false without a sheet.</summary>
        public static bool Hero(Canvas canvas, Art art, string playerName, int size, float elapsed, float x, float bottom, string animation = "idle", bool flip = false, Rgba? tint = null, bool shadow = false)
        {
            var id = Art.HeroIdFor(playerName);
            if (id == null) return false;
            var sheets = art.Hero(id);
            var frame = sheets.Frame(animation, elapsed, size, out var scale);
            var w = frame.W * scale; var h = frame.H * scale;
            var rect = new RectF((float)Math.Floor(x) - (int)w / 2, bottom - h, w, h);
            if (shadow) sheets.DrawShadow(canvas, art, animation, elapsed, rect, flip);   // under its own feet, frame by frame
            canvas.BlitFlipped(frame, rect, flip, false, tint ?? Rgba.White);
            sheets.DrawHalo(canvas, animation, elapsed, rect, flip, tint);
            return true;
        }
    }

    /// <summary>scenes/main_menu_scene.MainMenuScene</summary>
    public sealed class MainMenuScene : Scene
    {
        private sealed class Option { public string Label; public MenuAction Action; public bool Enabled = true; }
        private const int TitleY = 150, SubtitleY = 222, OptionsY = 312, OptionGap = 54, NavHintY = 694, ButtonW = 330, ButtonH = 46;
        /// <summary>With a run that waits there is one option more, taller and wider, that says which run it is; the others go closer together.</summary>
        private const int KeptY = 316, KeptW = 470, KeptH = 80, KeptRestY = 392, KeptGap = 48, KeptButtonH = 43;
        private const float FadeIn = 0.6f;
        private static readonly Dictionary<MenuAction, string> Icons = new Dictionary<MenuAction, string> {
            { MenuAction.Continue, "banner" }, { MenuAction.Play, "attack_2" }, { MenuAction.Collection, "cards" }, { MenuAction.Guide, "spoil" }, { MenuAction.Settings, "gear" }, { MenuAction.Dev, "ritual" }, { MenuAction.Exit, "unplayable" } };
        private static readonly (string name, int x, int feet, int size)[] Heroes = { ("La Pícara", 150, 640, 192), ("La Guerrera", 300, 650, 192), ("El Mago", 1080, 650, 192) };
        private const string Title = "Último Deseo", Subtitle = "Un juego de cartas";

        private readonly List<Option> options = new List<Option>();
        private readonly List<RectF> optionRects = new List<RectF>();
        private int selected;
        private float t;
        private DungeonBackdrop backdrop;
        private (float x, float y) mouse = (-1, -1);
        private bool pressed;
        public MenuAction RequestedAction { get; set; }
        /// <summary>The run that waits to be gone on with, or null (<see cref="RunStore"/>).</summary>
        public SavedRun Saved { get; private set; }
        private int seen = -1;
        /// <summary>A new run would take the place of the one that waits: it asks first.</summary>
        public bool Asking { get; private set; }
        private int answer;
        public static readonly RectF AskPanel = new RectF(330, 236, 620, 262), AskKeep = new RectF(370, 412, 270, 52), AskNew = new RectF(660, 412, 250, 52);
        public override bool HasOverlay => Asking;

        public MainMenuScene(GameContext game, bool unused = false, bool fadeIn = true) : base(game)
        {
            Look();
            t = fadeIn ? 0f : FadeIn;
        }

        /// <summary>Whether a run waits: looked at again each time the kept one changes.</summary>
        private void Look()
        {
            if (seen == RunStore.Changes) return; seen = RunStore.Changes; Saved = RunStore.Find(Game.Storage); options.Clear(); selected = 0; Asking = false; optionRects.Clear();
            if (Saved != null) options.Add(new Option { Label = "Continuar", Action = MenuAction.Continue });
            options.Add(new Option { Label = Saved != null ? "Partida nueva" : "Jugar", Action = MenuAction.Play });
            options.Add(new Option { Label = "Colección", Action = MenuAction.Collection }); options.Add(new Option { Label = "Cómo se juega", Action = MenuAction.Guide }); options.Add(new Option { Label = "Ajustes", Action = MenuAction.Settings });
            options.Add(new Option { Label = "Pruebas", Action = MenuAction.Dev }); options.Add(new Option { Label = "Salir", Action = MenuAction.Exit });
        }

        private void Answer(int which)
        {
            Asking = false; Sound.PlayConfirm(); if (which < 0) return; RequestedAction = which == 0 ? MenuAction.Continue : MenuAction.Play;
        }
        private void HandleAsk(in InputEvent e)
        {
            if (e.Type == EventType.KeyDown)
            {
                if (e.Key == Key.Escape) Answer(-1);
                else if (e.Key == Key.Left || e.Key == Key.Right || e.Key == Key.Tab || e.Key == Key.Up || e.Key == Key.Down) { answer = 1 - answer; Sound.PlayNav(); }
                else if (e.IsConfirmKey && !e.Repeat) Answer(answer);
            }
            else if (e.Type == EventType.MouseMove) { mouse = e.Pos; var over = AskKeep.Contains(e.Pos) ? 0 : AskNew.Contains(e.Pos) ? 1 : answer; if (over != answer) { answer = over; Sound.PlayNav(); } }
            else if (e.IsLeftDown) { if (AskKeep.Contains(e.Pos)) Answer(0); else if (AskNew.Contains(e.Pos)) Answer(1); else if (!AskPanel.Contains(e.Pos)) Answer(-1); }
        }

        public override void HandleEvent(in InputEvent e)
        {
            if (RequestedAction != MenuAction.None) return;
            Look(); if (Asking) { HandleAsk(e); return; }
            if (e.Type == EventType.KeyDown)
            {
                if (e.Key == Key.Up) Move(-1);
                else if (e.Key == Key.Down) Move(1);
                else if (e.IsConfirmKey) Confirm();
            }
            else if (e.Type == EventType.MouseMove) { mouse = e.Pos; Hover(e.Pos); }
            else if (e.IsLeftDown) { pressed = true; Click(e.Pos); }
            else if (e.IsLeftUp) pressed = false;
        }

        public override void Update(float dt)
        {
            dt = Math.Max(0f, Math.Min(dt, 0.1f));
            t += dt; Look();
            backdrop?.Update(dt);
            if (t > FadeIn) Catalog.Prepare(Game, 3);   // the collection is read while nobody is waiting for it
        }

        public override void Draw(Canvas canvas)
        {
            var cx = Canvas.Width / 2;
            if (backdrop == null) backdrop = new DungeonBackdrop(Art, 3);
            backdrop.Draw(canvas);
            Looks.Vignette(canvas, Art);
            for (var k = 0; k < Heroes.Length; k++)
            {
                var (name, x, feet, size) = Heroes[k];
                Looks.Hero(canvas, Art, name, size, t + k * 0.37f, x, feet + 20, flip: x > cx, shadow: true);
            }

            var pulse = 0.5 + 0.5 * Math.Sin(t * 1.4);
            Glows.Draw(canvas, Art, cx, TitleY, (int)(260 + 30 * pulse), new Rgba(255, 170, 70));
            var big = Fonts.Get(76);
            Txt.OutlinedAt(canvas, big, Title, Anchor.Center, cx + 4, TitleY + 5, new Rgba(40, 20, 10), new Rgba(40, 20, 10));
            Txt.OutlinedAt(canvas, big, Title, Anchor.Center, cx, TitleY, new Rgba(252, 214, 112), new Rgba(36, 18, 8));
            PixelUi.Ribbon(canvas, Art, cx, SubtitleY, Subtitle.ToUpperInvariant(), 18);

            var n = options.Count; Look();
            var panel = Saved == null ? RectF.CenteredInt(cx, OptionsY + (n - 1) * OptionGap / 2, ButtonW + 70, (n - 1) * OptionGap + ButtonH + 56)
                : new RectF(cx - KeptW / 2 - 28, KeptY - KeptH / 2 - 24, KeptW + 56, KeptRestY + (n - 2) * KeptGap + KeptButtonH / 2 + 20 - (KeptY - KeptH / 2 - 24));
            PixelUi.Panel(canvas, Art, panel);
            optionRects.Clear();
            for (var i = 0; i < n; i++)
                optionRects.Add(Saved == null ? DrawOption(canvas, options[i], RectF.CenteredInt(cx, OptionsY + i * OptionGap, ButtonW, ButtonH), i == selected)
                    : i == 0 ? DrawKept(canvas, RectF.CenteredInt(cx, KeptY, KeptW, KeptH), selected == 0) : DrawOption(canvas, options[i], RectF.CenteredInt(cx, KeptRestY + (i - 1) * KeptGap, ButtonW, KeptButtonH), i == selected));

            if (Device.Touch) foreach (var r in optionRects) Touchables.Button(canvas, r);
            float hx = cx - 170; if (!Device.Touch)
            foreach (var (key, text) in new[] { ("↑↓", "navegar"), ("Enter", "confirmar"), ("Clic", "elegir") })
            {
                var cap = PixelUi.Keycap(canvas, Art, hx, NavHintY, key);
                var label = Txt.OutlinedAt(canvas, Fonts.Get(14), text, Anchor.MidLeft, cap.Right + 6, NavHintY, new Rgba(214, 204, 186));
                hx = cap.Right + 6 + label.W + 34;
            }
            if (Asking) DrawAsk(canvas);
            if (t < FadeIn) canvas.Fill(new RectF(0, 0, Canvas.Width, Canvas.Height), new Rgba(0, 0, 0, (int)(255 * (1 - t / FadeIn))));
        }

        /// <summary>«Continuar», with the run that waits under it.</summary>
        private RectF DrawKept(Canvas canvas, RectF rect, bool isSelected)
        {
            PixelUi.Button(canvas, Art, rect, "", isSelected ? "gold" : "bronze", isSelected ? pressed && rect.Contains(mouse) ? ButtonState.Press : ButtonState.Hover : ButtonState.Idle, null, null, t, isSelected ? (float)(0.35 + 0.25 * Math.Sin(t * 4.0)) : 0f, 22);
            PixelUi.InkText(canvas, Art, "Continuar", 24, Anchor.Center, rect.CenterX, rect.Y + 21, Rgba.White, true, true);
            PixelUi.InkText(canvas, Art, Fit(Saved.Title, 15, rect.W - 28), 15, Anchor.Center, rect.CenterX, rect.Y + 44, new Rgba(255, 236, 190), true);
            PixelUi.InkText(canvas, Art, Fit(Saved.Detail, 13, rect.W - 28), 13, Anchor.Center, rect.CenterX, rect.Y + 62, new Rgba(238, 226, 206), true);
            if (isSelected) Pointers(canvas, rect); return rect;
        }
        private string Fit(string text, int size, float width) => TextFit.Fit(Fonts.Get(size), text, (int)width);

        private void DrawAsk(Canvas canvas)
        {
            canvas.Fill(new RectF(0, 0, Canvas.Width, Canvas.Height), new Rgba(5, 8, 16, 190)); PixelUi.Panel(canvas, Art, AskPanel); PixelUi.Ribbon(canvas, Art, AskPanel.CenterX, AskPanel.Y + 6, "PARTIDA NUEVA", 17);
            PixelUi.InkText(canvas, Art, "Ya tienes una partida guardada", 24, Anchor.Center, AskPanel.CenterX, AskPanel.Y + 52, Colors.Cream, true, true);
            PixelUi.InkText(canvas, Art, Fit(Saved.Title, 17, AskPanel.W - 40), 17, Anchor.Center, AskPanel.CenterX, AskPanel.Y + 86, new Rgba(255, 216, 128)); PixelUi.InkText(canvas, Art, Fit(Saved.Detail, 15, AskPanel.W - 40), 15, Anchor.Center, AskPanel.CenterX, AskPanel.Y + 110, new Rgba(214, 204, 186));
            PixelUi.InkText(canvas, Art, "Si empiezas otra, la guardada se pierde.", 16, Anchor.Center, AskPanel.CenterX, AskPanel.Y + 142, new Rgba(240, 150, 130));
            PixelUi.Button(canvas, Art, AskKeep, "Continuar la guardada", "gold", answer == 0 ? ButtonState.Hover : ButtonState.Idle, null, null, t, 0f, 17); PixelUi.Button(canvas, Art, AskNew, "Empezar otra", "bronze", answer == 1 ? ButtonState.Hover : ButtonState.Idle, null, null, t, 0f, 17);
            if (Device.Touch) { Touchables.Clear(); Touchables.Button(canvas, AskKeep); Touchables.Button(canvas, AskNew); }
        }

        private void Pointers(Canvas canvas, RectF rect)
        {
            var cy = rect.CenterY; var bob = (int)(Math.Sin(t * 5.0) * 3);
            foreach (var (side, sign) in new[] { (rect.Left - 18, 1), (rect.Right + 18, -1) })
            {
                var tip = (side + sign * 8 + sign * bob, cy);
                var pts = new[] { tip, (tip.Item1 - sign * 12, cy - 9), (tip.Item1 - sign * 12, cy + 9) };
                canvas.Polygon(pts, new Rgba(252, 214, 112));
                canvas.Polygon(pts, new Rgba(40, 20, 10), 2);
            }
        }

        private RectF DrawOption(Canvas canvas, Option opt, RectF rect, bool isSelected)
        {
            ButtonState state;
            if (!opt.Enabled) state = ButtonState.Off;
            else if (isSelected) state = pressed && rect.Contains(mouse) ? ButtonState.Press : ButtonState.Hover;
            else state = ButtonState.Idle;
            var glow = isSelected && opt.Enabled ? (float)(0.35 + 0.25 * Math.Sin(t * 4.0)) : 0f;
            PixelUi.Button(canvas, Art, rect, opt.Label, isSelected ? "gold" : "bronze", state, Icons[opt.Action], null, t, glow, isSelected ? 26 : 22);
            if (isSelected && opt.Enabled) Pointers(canvas, rect);
            return rect;
        }

        private void Move(int delta)
        {
            var previous = selected; var n = options.Count;
            for (var i = 0; i < n; i++)
            {
                selected = ((selected + delta) % n + n) % n;
                if (options[selected].Enabled) { if (selected != previous) Sound.PlayNav(); return; }
            }
        }

        private void Confirm()
        {
            var opt = options[selected];
            if (!opt.Enabled || RequestedAction != MenuAction.None) return;
            Sound.PlayConfirm(); if (opt.Action == MenuAction.Play && Saved != null) { Asking = true; answer = 0; return; }
            RequestedAction = opt.Action;
        }

        private void Hover((float x, float y) pos)
        {
            for (var i = 0; i < optionRects.Count; i++)
                if (optionRects[i].Contains(pos) && options[i].Enabled) { if (selected != i) Sound.PlayNav(); selected = i; return; }
        }

        private void Click((float x, float y) pos)
        {
            for (var i = 0; i < optionRects.Count; i++)
                if (optionRects[i].Contains(pos) && options[i].Enabled) { selected = i; Confirm(); return; }
        }

        public override bool ShowGoldHud => false;
    }
}
