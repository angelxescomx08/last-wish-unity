using System;
using System.Collections.Generic;
using LastWish.Domain;

namespace LastWish.Presentation
{
    public enum WonAction { None, Endless, Finish }

    /// <summary>
    /// The end of the game (user, 2026-12-27: five floors, «y ya a partir de ahí que ya sea el modo infinito»). After the boss of the last floor and its reward: the hero, what the run was, and two ways out,
    /// to go on down where there is no last floor or to leave it there. The scene manager does what <see cref="RequestedAction"/> says.
    /// </summary>
    public sealed class RunWonScene : Scene
    {
        public static readonly IRect Plate = new IRect(560, 158, 632, 306), Endless = new IRect(560, 566, 372, 56), Finish = new IRect(952, 566, 240, 56);
        public const int TileW = 192, TileH = 92, HeroX = 300, HeroFeet = 540, HeroSize = 384;
        private static readonly Rgba Gilt = new Rgba(255, 216, 128), Cream = Colors.Cream, Dim = new Rgba(196, 186, 168);
        private static readonly Rgba[] Confetti = { new Rgba(255, 232, 160), new Rgba(255, 196, 80), new Rgba(236, 96, 88), new Rgba(120, 200, 255), new Rgba(150, 226, 140) };
        private readonly RunState run; private readonly IBackdrop backdrop; private readonly BurstParticles fx = new BurstParticles(700, 41);
        private readonly HeroSheets hero; private readonly List<(string icon, string label, string value)> tiles;
        private float time, next; private int selected; private (float x, float y) mouse; private bool pressed;
        public WonAction RequestedAction { get; set; }
        public int Selected => selected;
        public IReadOnlyList<(string icon, string label, string value)> Tiles => tiles;
        public static string Title => "¡HAS TERMINADO EL JUEGO!";
        public const string Farewell = "El último jefe ha caído. Puedes dejarlo aquí o seguir bajando:";
        public const string Beyond = "en el modo infinito no hay último piso y cada uno es más duro que el anterior.";

        public RunWonScene(GameContext game, RunState run) : base(game)
        {
            this.run = run; backdrop = Backdrops.ForRoom(Art, run, 61); var id = Art.HeroIdFor(run.Hero.Name); hero = id == null ? null : Art.Hero(id);
            tiles = new List<(string, string, string)>
            {
                ("tower", "Pisos", RunState.LastFloor + " de " + RunState.LastFloor), ("attack_3", "Combates ganados", run.FightsWon.ToString()), ("hourglass", "Turnos", run.TurnsPlayed.ToString()),
                ("deck", "Cartas", run.Deck.Count.ToString()), ("bag", "Reliquias", run.ShownRelics.Count.ToString()), ("coin", "Oro", Numbers.FormatGold(run.Gold)),
            };
        }

        public override void Closed() => Backdrops.Close(backdrop);
        public override bool ShowGoldHud => false;

        public override void Update(float dt)
        {
            dt = Math.Min(0.1f, Math.Max(0f, dt)); time += dt; next -= dt; backdrop.Update(dt); fx.Update(dt);
            if (next > 0) return;
            next = time < 3f ? 0.22f : 0.7f; float In(double a, double b) => (float)fx.Random.Uniform(a, b);
            for (var i = 0; i < 9; i++)
                fx.Emit(In(40, 1240), -8, In(-30, 30), In(60, 130), In(3.2, 5), new[] { Confetti[Math.Min(Confetti.Length - 1, (int)In(0, Confetti.Length))] }, In(3, 5), ParticleStyle.Square, 0.4f, 34f);
        }

        public override void HandleEvent(in InputEvent e)
        {
            if (RequestedAction != WonAction.None) return;
            if (e.Type == EventType.KeyDown)
            {
                if (e.Key == Key.Left || e.Key == Key.Right || e.Key == Key.Tab) { selected = 1 - selected; Sound.PlayNav(); }
                else if (e.Key == Key.D1) Choose(0); else if (e.Key == Key.D2) Choose(1);
                else if (e.IsConfirmKey) Choose(selected);
            }
            else if (e.Type == EventType.MouseMove) { mouse = e.Pos; var over = At(e.Pos); if (over >= 0 && over != selected) { selected = over; Sound.PlayNav(); } }
            else if (e.IsLeftDown) { mouse = e.Pos; pressed = true; }
            else if (e.IsLeftUp) { mouse = e.Pos; pressed = false; var over = At(e.Pos); if (over >= 0) Choose(over); }
        }

        private static int At((float x, float y) p) => new RectF(Endless.X, Endless.Y, Endless.W, Endless.H).Contains(p) ? 0 : new RectF(Finish.X, Finish.Y, Finish.W, Finish.H).Contains(p) ? 1 : -1;
        private void Choose(int which) { selected = which; RequestedAction = which == 0 ? WonAction.Endless : WonAction.Finish; Sound.PlayConfirm(); }

        public override void Draw(Canvas canvas)
        {
            backdrop.Draw(canvas); canvas.Fill(new RectF(0, 0, Canvas.Width, Canvas.Height), new Rgba(10, 6, 6, 160));
            Glows.Draw(canvas, Art, HeroX, HeroFeet - 150, 300, Glows.Scaled(new Rgba(150, 104, 30), 0.8 + 0.1 * Math.Sin(time * 1.6)));
            Glows.Draw(canvas, Art, 640, 60, 260, Glows.Scaled(new Rgba(120, 84, 24), 0.9));
            if (hero != null)
            {
                var frame = hero.Frame("idle", time, HeroSize, out var scale); int w = (int)(frame.W * scale), h = (int)(frame.H * scale); var r = new RectF(HeroX - w / 2, HeroFeet - h, w, h);
                hero.DrawShadow(canvas, Art, "idle", time, r); canvas.Blit(frame, r.X, r.Y, scale); hero.DrawHalo(canvas, "idle", time, r);
            }
            fx.Draw(canvas, Art);
            PixelUi.InkText(canvas, Art, Title, 40, Anchor.Center, 640, 58, Gilt, true, true);
            PixelUi.Ribbon(canvas, Art, 640, 108, run.Hero.Name + "  ·  Último Deseo", 15);
            PixelUi.Panel(canvas, Art, Plate);
            for (var i = 0; i < tiles.Count; i++)
            {
                var (icon, label, value) = tiles[i]; float x = Plate.X + 18 + i % 3 * (TileW + 10), y = Plate.Y + 18 + i / 3 * (TileH + 12);
                canvas.Rect(new RectF(x, y, TileW, TileH), new Rgba(24, 16, 26, 210), 0, 6); canvas.Rect(new RectF(x, y, TileW, TileH), new Rgba(120, 88, 48), 2, 6);
                var glyph = Art.Icon(icon); if (glyph.Valid) canvas.BlitRect(glyph, new RectF(x + 12, y + 14, glyph.W, glyph.H), Rgba.White);
                PixelUi.InkText(canvas, Art, label, 13, Anchor.MidLeft, x + 44, y + 25, Dim);
                PixelUi.InkText(canvas, Art, TextFit.Fit(Fonts.Bold(24), value, TileW - 24), 24, Anchor.Center, x + TileW / 2f, y + 62, i == 0 ? Gilt : Cream, true, true);
            }
            PixelUi.InkText(canvas, Art, Farewell, 16, Anchor.Center, Plate.CenterX, Plate.Y + 242, Cream);
            PixelUi.InkText(canvas, Art, Beyond, 16, Anchor.Center, Plate.CenterX, Plate.Y + 268, Cream);
            Way(canvas, Endless, "Seguir: modo infinito", "gold", "tower", "1", 0); Way(canvas, Finish, "Terminar aquí", "bronze", "banner", "2", 1);
        }

        private void Way(Canvas canvas, IRect at, string label, string style, string icon, string key, int which)
        {
            var rect = new RectF(at.X, at.Y, at.W, at.H); var state = PixelUi.StateOf(rect, mouse, pressed); if (state == ButtonState.Idle && selected == which && !Device.Touch) state = ButtonState.Hover;
            PixelUi.Button(canvas, Art, rect, label, style, state, icon, key, time, 0f, 18);
        }
    }
}
