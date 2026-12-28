using LastWish.Domain;

namespace LastWish.Presentation
{
    /// <summary>
    /// The map of the floor seen from a fight (user, 2026-12-25) or from any room (user, 2026-12-28: «nada más te deja hacerlo una vez […] resulta incómodo si quieres ver el mapa para algo en concreto»): the same
    /// screen, to look at: where she is, where she can go next, her relics and her deck. What she was doing waits behind it. M, Esc, a right click or the button go back.
    /// </summary>
    public sealed class MapPeek : IOverlay
    {
        public static readonly RectF BackRect = new RectF(232, 16, 232, 36);
        private readonly GameContext game; private (float x, float y) mouse = (-1, -1); private bool pressed; private float t; private readonly string back;
        public MapScene Map { get; }
        public bool Dismissed { get; private set; }

        public MapPeek(GameContext game, RunState run, CombatState state, string back = "Volver al combate")
        {
            this.game = game; this.back = back; Map = new MapScene(game, run) { Peek = true, Life = state != null ? (state.Hp, state.Hero.MaxHp) : (run.Hp, run.MaxHp) };
        }

        public void HandleEvent(in InputEvent e)
        {
            if (e.Type == EventType.MouseMove || e.Type == EventType.MouseDown) mouse = e.Pos;
            if (e.IsLeftUp) pressed = false;
            if (Map.HasOverlay) { Map.HandleEvent(e); return; }
            if (e.IsKey(Key.Escape) || e.IsKey(Key.M) && !e.Repeat || e.IsRightDown) { Dismissed = true; return; }
            if (e.IsLeftDown && BackRect.Contains(e.Pos)) { pressed = true; Dismissed = true; return; }
            Map.HandleEvent(e);
        }

        public void Update(float dt) { t += dt; Map.Update(dt); }

        public void Draw(Canvas canvas)
        {
            Map.Draw(canvas);
            if (!Map.HasOverlay) PixelUi.Button(canvas, game.Art, BackRect, back, "gold", PixelUi.StateOf(BackRect, mouse, pressed), null, "M", t, 0f, 16);
        }
    }
}
