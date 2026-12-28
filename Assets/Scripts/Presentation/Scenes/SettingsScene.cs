namespace LastWish.Presentation
{
    /// <summary>The settings from the main menu: the same panel that opens in the middle of a run (<see cref="SettingsPanel"/>).</summary>
    public sealed class SettingsScene : Scene
    {
        private static readonly Rgba Bg = new Rgba(14, 12, 18);
        public SettingsPanel Panel { get; }
        public bool Cleared { get; set; }

        public SettingsScene(GameContext game) : base(game) { Sound.SetVolumes(Game.Prefs.SfxVolume, Game.Prefs.MusicVolume); Panel = new SettingsPanel(game, false); }
        public override void HandleEvent(in InputEvent e) { Panel.HandleEvent(e); if (Panel.Dismissed) Cleared = true; }
        public override void Update(float dt) => Panel.Update(dt);
        public override void Draw(Canvas canvas) { canvas.Fill(new RectF(0, 0, Canvas.Width, Canvas.Height), Bg); Glows.Draw(canvas, Art, 640, 340, 420, new Rgba(48, 30, 20)); Panel.Draw(canvas); }
        public override bool ShowGoldHud => false;
    }
}
