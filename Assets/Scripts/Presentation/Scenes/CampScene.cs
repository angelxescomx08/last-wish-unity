using System;
using System.Collections.Generic;
using LastWish.Domain;

namespace LastWish.Presentation
{
    /// <summary>
    /// The fire of the floor (<see cref="RoomKind.Camp"/>; user, 2026-12-28: «un lugar que sea como una hoguera para descansar […] para recuperar vida»). She stands by it, in the place of the floor; if she rests
    /// she sits down (Heroes/&lt;id&gt;_rest, Tools/PixelLab/pixellab_rest.py), it gets dark, the fire grows and her life fills. If she goes without resting, the fire waits for her on the map.
    /// The rule is <see cref="RunState.RestAtCamp"/>; this screen only shows it.
    /// </summary>
    public sealed class CampScene : Scene
    {
        public enum Phase { Choosing, Resting, Rested }

        public const int FireX = 688, GroundY = 452, HeroX = 536;
        public static readonly RectF RestButton = new RectF(360, 612, 270, 56), LeaveButton = new RectF(650, 612, 270, 56), GoOnButton = new RectF(505, 612, 270, 56), LifeBar = new RectF(430, 536, 420, 26);
        /// <summary>She sits down, it gets dark and the fire grows, her life fills: seconds from the choice to each one and to the end.</summary>
        public const float SitFps = 11f, FlareAt = 1.0f, FillAt = 1.55f, FillT = 1.5f, RestT = FillAt + FillT + 0.25f;
        private const int Cell = 96, Columns = 13, Scale = 2; private const float BreatheFps = 9f;
        private static readonly Rgba Warm = new Rgba(255, 140, 56), Healing = new Rgba(120, 226, 116), Gilt = new Rgba(255, 214, 120), Dim = new Rgba(196, 184, 168);
        private static readonly Rgba[] Embers = { new Rgba(255, 236, 170), new Rgba(255, 170, 70), new Rgba(226, 84, 40) }, Hearts = { new Rgba(255, 240, 240), new Rgba(255, 130, 140), new Rgba(232, 54, 90) };

        private readonly RunState run; private readonly IBackdrop place; private readonly HeroSheets hero; private readonly string heroId; private readonly EventProp fire; private readonly BurstParticles fx; private readonly Rng rng;
        private readonly Big before; private float time, since = -1, ember, heart, crackle; private int hovered = -1, focus; private bool pressed; private (float x, float y) mouse = (-1, -1);

        public bool Cleared { get; set; }
        /// <summary>What the rest gave back (0 until she rests).</summary>
        public Big Healed { get; private set; }
        public Phase State => since < 0 ? Phase.Choosing : since < RestT ? Phase.Resting : Phase.Rested;
        /// <summary>There is something to heal.</summary>
        public bool CanRest => run.CampHeal > 0;
        public override (Anchor anchor, float x, float y)? GoldHudPos => (Anchor.TopRight, 1268, 11);

        public CampScene(GameContext game, RunState run) : base(game)
        {
            this.run = run; before = run.Hp; var seed = (int)(run.Seed % 100003) * 29 + run.Floor; rng = new Rng(seed); fx = new BurstParticles(260, seed);
            place = Backdrops.ForRoom(Art, run, seed); heroId = Art.HeroIdFor(run.Hero.Name) ?? "warrior"; hero = Art.Hero(heroId); fire = new EventProp(Art, "fire"); focus = CanRest ? 0 : 1; crackle = 0.2f;
        }
        public override void Closed() => Backdrops.Close(place);

        // ------------------------------------------------------------------ what she does
        public void Rest()
        {
            if (State != Phase.Choosing) return; Healed = run.RestAtCamp(); if (Healed <= 0) { Sound.PlayError(); return; }
            since = 0; hovered = -1; Sound.PlayConfirm();
        }
        public void Leave() { if (Cleared || State == Phase.Resting) return; if (State == Phase.Choosing) Sound.PlayCancel(); else Sound.PlayConfirm(); run.LeaveCamp(); Cleared = true; }
        /// <summary>To the end of the rest: whoever has seen it does not wait.</summary>
        public void Hurry() { if (State != Phase.Resting) return; if (since < FlareAt) Sound.PlayCampRest(); since = RestT; }

        public override void HandleEvent(in InputEvent e)
        {
            if (e.Type == EventType.MouseMove) { mouse = (e.X, e.Y); var over = ButtonAt(e.X, e.Y); if (over >= 0 && over != hovered) { Sound.PlayNav(); if (State == Phase.Choosing) focus = over; } hovered = over; }
            if (Cleared || e.Repeat) return; pressed = e.IsLeftDown;
            if (State == Phase.Resting) { if (e.IsLeftDown || e.IsConfirmKey) Hurry(); return; }
            if (State == Phase.Rested) { if (e.IsConfirmKey || e.IsKey(Key.D1) || e.IsLeftDown && ButtonAt(e.X, e.Y) == 2) Leave(); return; }
            if (e.IsKey(Key.Left) || e.IsKey(Key.Right) || e.IsKey(Key.Tab)) { if (CanRest) { focus = 1 - focus; Sound.PlayNav(); } }
            else if (e.IsKey(Key.D1)) Rest();
            else if (e.IsKey(Key.D2)) Leave();
            else if (e.IsConfirmKey) { if (focus == 0) Rest(); else Leave(); }
            else if (e.IsLeftDown) { var at = ButtonAt(e.X, e.Y); if (at == 0) Rest(); else if (at == 1) Leave(); }
        }
        /// <summary>0 rest, 1 back to the map, 2 go on; -1 none.</summary>
        private int ButtonAt(float x, float y) => State == Phase.Rested ? GoOnButton.Contains(x, y) ? 2 : -1 : State == Phase.Resting ? -1 : RestButton.Contains(x, y) ? 0 : LeaveButton.Contains(x, y) ? 1 : -1;

        // ------------------------------------------------------------------ simulation
        public override void Update(float dt)
        {
            dt = Math.Max(0f, Math.Min(dt, 0.1f)); time += dt; place.Update(dt); fx.Update(dt);
            if (since >= 0) { var was = since; since += dt; if (was < FlareAt && since >= FlareAt) { Sound.PlayCampRest(); fx.Burst(FireX, GroundY - 60, 30, Embers, (60f, 240f), ((float)Math.PI * 1.2f, (float)Math.PI * 1.8f), (0.6f, 1.4f), (2f, 3f), ParticleStyle.Square, 1.2f, -30f); } }
            crackle -= dt; if (crackle <= 0) { crackle = 4.6f; Sound.PlayCampFire(); }
            ember -= dt; if (ember <= 0) { ember = since > FlareAt ? 0.09f : 0.2f; fx.Burst(FireX + (float)rng.Uniform(-22, 22), GroundY - 40, 1, Embers, (30f, 80f), ((float)Math.PI * 1.35f, (float)Math.PI * 1.65f), (0.9f, 1.8f), (2f, 2f), ParticleStyle.Square, 0.4f, -26f); }
            if (since > FillAt && since < FillAt + FillT) { heart -= dt; if (heart <= 0) { heart = 0.07f; fx.Burst(HeroX + (float)rng.Uniform(-40, 30), GroundY - 30, 1, Hearts, (30f, 70f), ((float)Math.PI * 1.4f, (float)Math.PI * 1.6f), (0.8f, 1.3f), (2f, 4f), ParticleStyle.Square, 0.3f, -20f); } }
        }

        // ------------------------------------------------------------------ drawing
        /// <summary>How dark it is: evening while she decides, night when she sleeps.</summary>
        private float Night => since < 0 ? 0 : MathX.Clamp01((since - 0.35f) / 1.1f);
        private double Flicker => 1 + 0.07 * Math.Sin(time * 7.3) + 0.05 * Math.Sin(time * 13.1 + 1) + 0.04 * Math.Sin(time * 2.1);

        public override void Draw(Canvas canvas)
        {
            place.Draw(canvas); canvas.Fill(new RectF(0, 0, Canvas.Width, Canvas.Height), new Rgba(5, 4, 14, (int)(84 + 80 * Night)));
            var grown = since < FlareAt ? 0 : MathX.Clamp01((since - FlareAt) / 0.5f); var light = Glows.Scaled(Warm, (0.42 + 0.16 * grown) * Flicker);
            Glows.Draw(canvas, Art, FireX, GroundY - 30, 360 + 60 * grown, Glows.Scaled(light, 0.55)); Glows.Draw(canvas, Art, FireX, GroundY - 36, 170 + 30 * grown, light);
            canvas.BlitRect(Dark(), new RectF(0, 470, Canvas.Width, Canvas.Height - 470), Rgba.White);
            DrawHero(canvas); GroundShadow.Draw(canvas, Art, FireX, GroundY, 150, 2, .8f, GroundShadow.FloorLight); fire.Draw(canvas, FireX, GroundY, time, since < FlareAt ? -1 : since - FlareAt);
            fx.Draw(canvas, Art); DrawBand(canvas); DrawLife(canvas); DrawButtons(canvas);
            if (time < .4f) canvas.Fill(new RectF(0, 0, Canvas.Width, Canvas.Height), new Rgba(4, 2, 8, (int)(255 * (1 - time / .4f))));
        }

        /// <summary>Which picture of her sheet by the fire is on screen: she sits down (row 0) and then breathes (row 1).</summary>
        public static (int row, int column) SeatAt(string heroId, float since) { var sits = SitFrames(heroId); var k = (int)(since * SitFps); return k < sits ? (0, k) : (1, (int)((since - sits / SitFps) * BreatheFps) % 12); }
        /// <summary>How many pictures each one takes to sit down (Tools/PixelLab/heroes_rest.json).</summary>
        public static int SitFrames(string heroId) => heroId == "warrior" ? 13 : 10;

        private void DrawHero(Canvas canvas)
        {
            if (since < 0)
            {
                var frame = hero.Frame("idle", time, 192, out var scale); float w = frame.W * scale, h = frame.H * scale; var r = new RectF((float)Math.Floor((HeroX - w / 2) / 2) * 2, GroundY - (float)Math.Floor(h * 94 / HeroSheets.NativeCell), w, h);
                hero.DrawShadow(canvas, Art, "idle", time, r); canvas.Blit(frame, r.X, r.Y, scale); hero.DrawHalo(canvas, "idle", time, r); return;
            }
            var (row, column) = SeatAt(heroId, since); GroundShadow.Draw(canvas, Art, HeroX - 6, GroundY, 130, 2, .9f, GroundShadow.FloorLight);
            canvas.Blit(new Sprite(Art.Texture("Heroes/" + heroId + "_rest"), column * Cell, row * Cell, Cell, Cell), (float)Math.Floor((HeroX - Cell) / 2f) * 2, GroundY - 94 * Scale, Scale);
            Glows.Draw(canvas, Art, HeroX + 18, GroundY - 50, 84, Glows.Scaled(Warm, 0.16 * Flicker));   // the fire on her
        }

        private void DrawBand(Canvas canvas)
        {
            canvas.BlitRect(Band(), new RectF(0, 0, Canvas.Width, 110), Rgba.White);
            PixelUi.InkText(canvas, Art, "La hoguera", 28, Anchor.Center, 640, 32, Gilt, true, true); PixelUi.Ribbon(canvas, Art, 640, 72, "Descanso  ·  Piso " + run.Floor, 13);
        }

        /// <summary>What is said over the life bar.</summary>
        public string Message => State == Phase.Rested ? "Has recuperado " + Healed + " de vida." : State == Phase.Resting ? "Duermes un rato junto al fuego…"
            : CanRest ? "Descansar aquí te devuelve el " + RunState.CampRest + " % de tu vida. Solo da para una vez en cada piso." : "Tienes toda tu vida. El fuego seguirá encendido hasta que venzas al jefe.";

        private void DrawLife(Canvas canvas)
        {
            PixelUi.InkText(canvas, Art, Message, 17, Anchor.Center, 640, 508, State == Phase.Rested ? Healing : Colors.Cream);
            var filled = since < 0 ? 0 : MathX.EaseOutCubic(MathX.Clamp01((since - FillAt) / FillT)); var hp = since < 0 ? run.Hp : before + Healed.Times(filled); var gain = since < 0 ? run.CampHeal : before + Healed - hp;
            var bar = LifeBar; var inner = bar.Inflate(-6, -6); var now = (float)Math.Floor(inner.W * Big.Share(hp, run.MaxHp)); PixelUi.PixelBox(canvas, bar, new Rgba(40, 12, 16), new Rgba(14, 8, 12));
            canvas.Fill(new RectF(inner.X, inner.Y, now, inner.H), new Rgba(200, 46, 52)); canvas.Fill(new RectF(inner.X, inner.Y, now, 4), new Rgba(236, 92, 84));
            if (gain > 0) { var to = (float)Math.Floor(inner.W * Big.Share(hp + gain, run.MaxHp)); var k = 0.5 + 0.5 * Math.Sin(time * 5); canvas.Fill(new RectF(inner.X + now, inner.Y, Math.Max(2, to - now), inner.H), Glows.Scaled(Healing, 0.45 + 0.35 * k)); }
            var icon = Art.Icon("heal"); if (icon.Valid) canvas.BlitRect(icon, new RectF(bar.X - icon.W * 2 - 10, (float)Math.Floor(bar.CenterY - icon.H), icon.W * 2, icon.H * 2), Rgba.White);
            Txt.OutlinedAt(canvas, Fonts.Get(13), Numbers.Pair(hp, run.MaxHp), Anchor.Center, bar.CenterX, bar.CenterY, Colors.Cream);
            if (gain > 0 || State != Phase.Choosing) PixelUi.InkText(canvas, Art, "+" + (since < 0 ? run.CampHeal : Healed), 18, Anchor.MidLeft, bar.Right + 14, bar.CenterY - 1, Healing, true, true);
        }

        private void DrawButtons(Canvas canvas)
        {
            if (State == Phase.Resting) { PixelUi.InkText(canvas, Art, Device.Say("Clic para seguir", "Toca para seguir"), 13, Anchor.Center, 640, 640, Dim); return; }
            if (State == Phase.Rested) { PixelUi.Button(canvas, Art, GoOnButton, "Volver al mapa", "gold", Look(2, true), null, "Enter", time, 0, 17); return; }
            PixelUi.Button(canvas, Art, RestButton, "Descansar", "gold", Look(0, CanRest), "heal", "1", time, 0, 17); PixelUi.Button(canvas, Art, LeaveButton, CanRest ? "Más tarde" : "Volver al mapa", "bronze", Look(1, true), null, "2", time, 0, 17);
            if (CanRest) PixelUi.InkText(canvas, Art, "Si te vas sin descansar, el fuego te espera en el mapa.", 13, Anchor.Center, 640, 690, Dim);
        }
        private ButtonState Look(int button, bool enabled) => !enabled ? ButtonState.Off : hovered == button ? pressed ? ButtonState.Press : ButtonState.Hover : !Device.Touch && State == Phase.Choosing && focus == button && hovered < 0 ? ButtonState.Hover : ButtonState.Idle;

        private Sprite Band() => new Sprite(Art.Procedural("camp_band", 1, 110, () => { var px = new Rgba[110]; for (var y = 0; y < 110; y++) px[y] = new Rgba(6, 4, 12, (int)(210 * Math.Pow(1 - y / 110.0, 1.4))); return px; }));
        /// <summary>The floor goes into the dark, where her life and the buttons are.</summary>
        private Sprite Dark() => new Sprite(Art.Procedural("camp_dark", 1, 125, () => { var px = new Rgba[125]; for (var y = 0; y < 125; y++) px[y] = new Rgba(7, 5, 12, (int)(236 * Math.Pow(MathX.Clamp01(y / 40.0), 1.6))); return px; }));
    }
}
