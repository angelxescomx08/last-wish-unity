using System;
using System.Collections.Generic;
using System.Linq;
using LastWish.Domain;

namespace LastWish.Presentation
{
    internal sealed class PurgeGrid : PileViewer
    {
        private static readonly Rgba Gold = new Rgba(235, 195, 70), Bad = new Rgba(220, 90, 80);
        private readonly RunState run;
        public int? Clicked;
        public override string CloseLabel => "Salir";
        public override string HintText => Device.Say("Haz clic en la carta que quieras eliminar  ·  Rueda / ↑ ↓ para desplazarte", "Toca una carta para verla y tócala otra vez para eliminarla  ·  Desliza para ver más");
        public override bool CloseOnOutsideClick => false;
        public override string FooterText => (run.EndlessPurge ? "Tu Incinerador no se apaga: elimina cuantas quieras" : "Solo puedes eliminar una carta en este altar") + "  ·  Precio: " + run.PurgePrice + " de oro  ·  Siempre te queda al menos 1 carta";
        public PurgeGrid(GameContext game, RunState run) : base(game, "Altar de Purga", run.Deck, CardBonus.ForRun(run)) { this.run = run; }
        public void Sync() { Items.Clear(); Items.AddRange(run.Deck); Recount(); }
        public void ClearMouse() => MousePos = (-1, -1);

        public override void HandleEvent(in InputEvent e)
        {
            if (e.IsLeftDown && Viewport.Contains(e.X, e.Y))
                foreach (var pair in ItemRects) if (pair.Value.Contains(e.X, e.Y)) { Clicked = pair.Key; return; }
            base.HandleEvent(e);
        }

        protected override void DrawItem(Canvas canvas, CardDefinition item, IRect rect, int index)
        {
            var ok = run.CanPurge;
            Game.Fonts.Get(15).DrawCentered(canvas, "Eliminar · " + run.PurgePrice, rect.CenterX, rect.Y + 24, ok ? Gold : Bad);
            CardWidget.Draw(canvas, Game, item, rect.X + 20, rect.Y + 44, CardBonus.ForRun(run).For(item));
            if (!ok) canvas.Fill(new RectF(rect.X + 20, rect.Y + 44, CardWidget.CardW, CardWidget.CardH), new Rgba(0, 0, 0, 130));
        }

        protected override TooltipContent TooltipOf(CardDefinition item)
        {
            var s = CardBonus.ForRun(run).For(item); var tip = Tooltip.Card(Game, item, s.BonusDamage, s.BonusBlock);
            var reason = run.PurgeBlockReason();
            var lines = new List<string> { reason.Length > 0 ? reason : "Eliminar por " + run.PurgePrice + " de oro (para siempre)", "" };
            lines.AddRange(tip.Lines);
            return tip.WithLines(lines);
        }
    }

    /// <summary>scenes/purge_scene.py: Altar de Purga, one card per altar (as many as she pays for with the Incinerador), and it burns.</summary>
    public sealed class PurgeScene : Scene
    {
        private static readonly Rgba Accent = new Rgba(240, 130, 50), Gold = new Rgba(235, 195, 70), Bad = new Rgba(220, 90, 80);
        private static readonly IRect PanelRect = new IRect(390, 100, 500, 520);
        private const int BtnW = 200, BtnH = 44; private const float BurnScale = 1.35f, AfterBurn = 0.14f, Grow = 0.1f;
        private const int BurnCx = 640, BurnCy = 330;
        private readonly RunState run; private readonly PurgeGrid grid;
        private int? selected; private IRect? confirmRect, cancelRect; private string message = "";
        private CardBurn burn; private float burnT; private string burntName = "";
        private readonly BurstParticles particles = new BurstParticles(700, 17);
        private readonly Rng rng = new Rng(23);
        public CardDefinition Removed { get; private set; }
        public bool Cleared { get; set; }
        public bool Burning => burn != null;
        public int? SelectedIndex => selected;
        public override RectF? PauseButtonRect => new RectF(78, 652, 64, 36);
        public override (Anchor anchor, float x, float y)? GoldHudPos => (Anchor.BottomRight, 1268, 708);
        public override bool HasOverlay => selected.HasValue || burn != null;

        public PurgeScene(GameContext game, RunState run) : base(game) { this.run = run; grid = new PurgeGrid(game, run); }

        public void Select(int index)
        {
            if (burn != null || index < 0 || index >= run.Deck.Count) return;
            var reason = run.PurgeBlockReason();
            if (reason.Length > 0) { message = reason; Sound.PlayError(); return; }
            selected = index; grid.ClearMouse(); Sound.PlayConfirm();
        }

        public bool Confirm()
        {
            if (!selected.HasValue) return false;
            var card = run.Deck[selected.Value];
            var face = CardWidget.Face(Game, card, CardBonus.ForRun(run).For(card));
            var removed = run.PurgeCard(selected.Value);
            if (removed == null) { var r = run.PurgeBlockReason(); message = r.Length > 0 ? r : "No se pudo eliminar"; Sound.PlayError(); return false; }
            Removed = removed; selected = null; grid.Sync();
            burn = new CardBurn(face, run.Deck.Count);
            burnT = 0; burntName = removed.Name;
            Sound.PlayPurchase(); Sound.PlayCardAsh();
            return true;
        }

        public void Cancel() { if (selected.HasValue) { selected = null; Sound.PlayCancel(); } }
        public override string TapKey(float x, float y) => burn != null || selected.HasValue ? null : grid.KeyAt(x, y);
        public void SkipBurn() { if (burn != null) burnT = CardBurn.Seconds + AfterBurn; }

        public override void HandleEvent(in InputEvent e)
        {
            if (Cleared) return;
            if (burn != null) { if (e.Type == EventType.MouseDown || e.Type == EventType.KeyDown) SkipBurn(); return; }
            if (selected.HasValue)
            {
                if (e.Type == EventType.KeyDown) { if (e.Key == Key.Escape) Cancel(); else if (e.IsConfirmKey) Confirm(); }
                else if (e.IsLeftDown)
                {
                    if (confirmRect.HasValue && confirmRect.Value.Contains(e.X, e.Y)) Confirm();
                    else if (cancelRect.HasValue && cancelRect.Value.Contains(e.X, e.Y) || !PanelRect.Contains(e.X, e.Y)) Cancel();
                }
                return;
            }
            grid.HandleEvent(e);
            if (grid.Clicked.HasValue) { var i = grid.Clicked.Value; grid.Clicked = null; Select(i); }
            if (grid.Dismissed) { Cleared = true; Sound.PlayCancel(); }
        }

        public override void Update(float dt)
        {
            dt = Math.Max(0f, Math.Min(dt, 0.1f));
            particles.Update(dt);
            if (burn == null) return;
            burn.Shed(particles, rng, BurnRect, burnT, dt); burnT += dt;
            if (burnT < CardBurn.Seconds + AfterBurn) return;
            burn = null; if (run.EndlessPurge && run.CanPurge) message = ""; else Cleared = true;   // the Incinerador goes on: straight to the next one
        }
        /// <summary>It burns where she was looking at it: from its place in the question to the middle, a little bigger.</summary>
        private RectF BurnRect
        {
            get
            {
                var k = Math.Min(1f, burnT / Grow); k = 1 - (1 - k) * (1 - k); var scale = 1 + (BurnScale - 1) * k; var from = PanelRect.Y + 66 + CardWidget.CardH / 2f; float w = CardWidget.CardW * scale, h = CardWidget.CardH * scale;
                return new RectF(BurnCx - w / 2, from + (BurnCy - from) * k - h / 2, w, h);
            }
        }

        public override void Draw(Canvas canvas)
        {
            grid.Draw(canvas);
            if (message.Length > 0) Txt.DrawAt(canvas, Fonts.Get(15), message, Anchor.MidRight, 1100, 104, Bad);
            if (selected.HasValue) DrawConfirm(canvas, run.Deck[selected.Value]);
            if (burn != null) DrawBurn(canvas);
            particles.Draw(canvas, Art);
        }

        private void DrawConfirm(Canvas canvas, CardDefinition card)
        {
            canvas.Fill(new RectF(0, 0, Canvas.Width, Canvas.Height), new Rgba(0, 0, 0, 170));
            canvas.Rect(PanelRect, Colors.BgPanel, 0, 12); canvas.Rect(PanelRect, Accent, 2, 12);
            var cx = PanelRect.CenterX;
            Fonts.Get(24).DrawMidTop(canvas, "Eliminar carta", cx, PanelRect.Y + 18, Accent);
            var top = PanelRect.Y + 66;
            CardWidget.Draw(canvas, Game, card, cx - CardWidget.CardW / 2, top, CardBonus.ForRun(run).For(card));
            var y = top + CardWidget.CardH + 20;
            Fonts.Get(16).DrawMidTop(canvas, "Sale de tu mazo para siempre.", cx, y, Colors.TextPrimary);
            var price = run.PurgePrice;
            Fonts.Get(15).DrawMidTop(canvas, "Precio: " + price + " de oro  ·  Tienes: " + run.Gold, cx, y + 28, Gold);
            Fonts.Get(13).DrawMidTop(canvas, run.EndlessPurge ? "Con tu Incinerador puedes seguir" : "Solo una carta por altar", cx, y + 52, Colors.TextSecondary);
            var by = PanelRect.Bottom - BtnH - 22;
            var ok = new IRect(cx - BtnW - 12, by, BtnW, BtnH); var no = new IRect(cx + 12, by, BtnW, BtnH);
            confirmRect = ok; cancelRect = no; Touchables.Clear(); Touchables.Button(canvas, ok); Touchables.Button(canvas, no);
            canvas.Rect(ok, new Rgba(120, 50, 20), 0, 6); canvas.Rect(ok, Accent, 2, 6);
            canvas.Rect(no, Colors.BgDark, 0, 6); canvas.Rect(no, Colors.PanelBorder, 1, 6);
            Fonts.Get(16).DrawCentered(canvas, "Eliminar (" + price + ")", ok.CenterX, ok.CenterY, Colors.TextPrimary);
            Fonts.Get(16).DrawCentered(canvas, "Cancelar", no.CenterX, no.CenterY, Colors.TextSecondary);
        }

        private void DrawBurn(Canvas canvas)
        {
            var dark = Math.Min(1f, Math.Max(0f, (CardBurn.Seconds + AfterBurn - burnT) / 0.2f)); canvas.Fill(new RectF(0, 0, Canvas.Width, Canvas.Height), new Rgba(0, 0, 0, (int)(170 * dark)));
            if (!CardBurn.Over(burnT)) burn.Draw(canvas, Art, BurnRect, burnT);
            Fonts.Get(22).DrawMidTop(canvas, burntName + " arde", 640, (int)(BurnCy + CardWidget.CardH * BurnScale / 2 + 24), Accent);
        }
    }

    internal sealed class ChoiceGrid : PileViewer
    {
        private static readonly Rgba Gold = new Rgba(235, 195, 70);
        private readonly DeckChoiceScene scene;
        public int? Clicked;
        public override string CloseLabel => "Confirmar";
        public override bool CloseOnOutsideClick => false;
        public override string HintText => (DeckChoice.Must(scene.Kind) ? "Elige " : "Elige hasta ") + scene.Limit + " carta" + (scene.Limit != 1 ? "s" : "") + " para " + Verb(scene.Kind)
            + Device.Say("  ·  Clic para marcar o desmarcar  ·  Rueda / ↑ ↓", "  ·  Toca una para verla y otra vez para marcarla  ·  Desliza para ver más");
        private static string Verb(string kind) => kind == "remove" || kind == "burn" ? "eliminar" : kind == "innate" ? "marcar" : kind == "upgrade" ? "mejorar" : kind == "copy" ? "copiar" : kind == "gild" ? "dorar" : "elegir";
        private static string Title(string kind) => kind == "remove" ? "Tijeras del Sastre" : kind == "innate" ? "Cartas Marcadas" : kind == "burn" ? "Deja atrás una carta" : kind == "upgrade" ? "Mejora una carta" : kind == "copy" ? "Copia una carta" : kind == "gild" ? "Dora una carta" : "Elige cartas";
        private static string After(string kind) => kind == "upgrade" ? "Quedará mejorada para siempre" : kind == "copy" ? "Tendrás otra igual en tu mazo" : kind == "gild" ? "Será dorada para siempre" : "Empezarás cada combate con ellas en la mano";
        public override string FooterText => scene.Kind == "remove" || scene.Kind == "burn"
            ? "Elegidas: " + scene.Selected.Count + "/" + scene.Limit + "  ·  Salen de tu mazo para siempre  ·  " + Device.Say("Pulsa", "Toca") + " Confirmar"
            : "Elegidas: " + scene.Selected.Count + "/" + scene.Limit + "  ·  " + After(scene.Kind) + "  ·  " + Device.Say("Pulsa", "Toca") + " Confirmar";

        public ChoiceGrid(GameContext game, DeckChoiceScene scene, RunState run)
            : base(game, Title(scene.Kind), run.Deck, CardBonus.ForRun(run)) { this.scene = scene; }

        public override void HandleEvent(in InputEvent e)
        {
            if (e.IsKey(Key.Escape)) return;
            if (e.IsLeftDown && Viewport.Contains(e.X, e.Y))
                foreach (var pair in ItemRects) if (pair.Value.Contains(e.X, e.Y)) { Clicked = pair.Key; return; }
            base.HandleEvent(e);
        }

        protected override void DrawItem(Canvas canvas, CardDefinition item, IRect rect, int index)
        {
            var chosen = scene.Selected.Contains(index);
            Game.Fonts.Get(15).DrawCentered(canvas, chosen ? "✓ Elegida" : " ", rect.CenterX, rect.Y + 24, Gold);
            var can = RunState.CanChoose(scene.Kind, item); CardWidget.Draw(canvas, Game, chosen && scene.Kind == "upgrade" ? item.Upgrade() : item, rect.X + 20, rect.Y + 44, Bonus.For(item));   // the one she has chosen to improve shows how it will be
            if (!can) canvas.Rect(new RectF(rect.X + 20, rect.Y + 44, CardWidget.CardW, CardWidget.CardH), new Rgba(8, 6, 14, 170), 0, 10);
            if (chosen) canvas.Rect(new RectF(rect.X + 16, rect.Y + 40, CardWidget.CardW + 8, CardWidget.CardH + 8), Gold, 3, 10);
        }
    }

    /// <summary>scenes/deck_choice_scene.py: Tijeras del Sastre (remove) / Cartas Marcadas (innate).</summary>
    public sealed class DeckChoiceScene : Scene
    {
        private readonly RunState run; private readonly ChoiceGrid grid;
        public string Kind { get; }
        public int Limit { get; }
        public List<int> Selected { get; } = new List<int>();
        public bool Cleared { get; set; }
        public override RectF? PauseButtonRect => new RectF(78, 652, 64, 36);
        public override (Anchor anchor, float x, float y)? GoldHudPos => (Anchor.BottomRight, 1268, 708);

        private readonly List<(CardBurn fire, RectF rect)> burning = new List<(CardBurn, RectF)>(); private float burnT; private const float Apart = 0.05f;
        private readonly BurstParticles ashes = new BurstParticles(700, 19); private readonly Rng rng = new Rng(29);
        public bool Burning => burning.Count > 0;
        public DeckChoiceScene(GameContext game, RunState run, string kind, int count) : base(game)
        {
            this.run = run; Kind = kind; Limit = run.ChoiceLimit(kind, count);
            grid = new ChoiceGrid(game, this, run);
        }

        public void Toggle(int index)
        {
            if (index < 0 || index >= run.Deck.Count) return;
            if (!RunState.CanChoose(Kind, run.Deck[index])) { Sound.PlayError(); return; }
            if (Limit == 1 && Selected.Count == 1 && Selected[0] != index) Selected.Clear();   // with only one to choose, another one takes its place
            if (Selected.Contains(index)) { Selected.Remove(index); Sound.PlayCancel(); }
            else if (Selected.Count < Limit) { Selected.Add(index); Sound.PlayConfirm(); }
            else Sound.PlayError();
        }

        public override string TapKey(float x, float y) => grid.KeyAt(x, y);
        public void Confirm()
        {
            if (Burning) return; if (DeckChoice.Must(Kind) && Selected.Count < Limit) { Sound.PlayError(); return; } var gone = Kind == "remove" || Kind == "burn" ? Selected.Where(i => i >= 0 && i < run.Deck.Count).Select(i => run.Deck[i]).ToList() : new List<CardDefinition>(); var bonus = CardBonus.ForRun(run);
            run.ApplyChoice(Kind, Selected); Sound.PlayPurchase(); if (gone.Count == 0) { Cleared = true; return; }
            var n = Math.Min(gone.Count, 6); var scale = n <= 3 ? 1.3f : n == 4 ? 1.15f : 0.95f; float w = CardWidget.CardW * scale, h = CardWidget.CardH * scale, x = 640 - (n * w + (n - 1) * 22) / 2;
            for (var k = 0; k < n; k++) burning.Add((new CardBurn(CardWidget.Face(Game, gone[k], bonus.For(gone[k])), k + 3, n > 3 ? 30 : 42), new RectF(x + k * (w + 22), 340 - h / 2, w, h)));
            Sound.PlayCardAsh();
        }
        public override void Update(float dt)
        {
            dt = Math.Max(0f, Math.Min(dt, 0.1f)); ashes.Update(dt); if (!Burning) return;
            for (var k = 0; k < burning.Count; k++) if (burnT >= k * Apart) burning[k].fire.Shed(ashes, rng, burning[k].rect, burnT - k * Apart, dt);
            burnT += dt; if (burnT >= CardBurn.Seconds + Apart * (burning.Count - 1) + 0.14f) { burning.Clear(); Cleared = true; }
        }

        public override void HandleEvent(in InputEvent e)
        {
            if (Cleared) return;
            if (Burning) { if (e.Type == EventType.MouseDown || e.Type == EventType.KeyDown) burnT = 9; return; }
            if (e.Type == EventType.KeyDown && (e.Key == Key.Return || e.Key == Key.KeypadEnter)) { Confirm(); return; }
            grid.HandleEvent(e);
            if (grid.Clicked.HasValue) { var i = grid.Clicked.Value; grid.Clicked = null; Toggle(i); }
            if (grid.Dismissed) { grid.Dismissed = false; Confirm(); }
        }

        public override void Draw(Canvas canvas)
        {
            canvas.Fill(new RectF(0, 0, Canvas.Width, Canvas.Height), Colors.BgDark);
            grid.Draw(canvas); if (!Burning) return;
            canvas.Fill(new RectF(0, 0, Canvas.Width, Canvas.Height), new Rgba(0, 0, 0, 170));
            for (var k = 0; k < burning.Count; k++) { var t = Math.Max(0f, burnT - k * Apart); if (!CardBurn.Over(t)) burning[k].fire.Draw(canvas, Art, burning[k].rect, t); }
            ashes.Draw(canvas, Art);
        }
    }
}
