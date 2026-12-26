using System;
using LastWish.Domain;

namespace LastWish.Presentation
{
    /// <summary>
    /// A card of the deck has turned into another one for good after a fight: the Semilla Dormida that blooms, the wolf and the spark that grow up. It was only a line by the gold, and
    /// the new card looked like one that had slipped into the deck (user, 2026-12-26: «creo que se me metió una en el mazo porque creo que nada más tenía una»).
    /// </summary>
    public sealed class ChangedCardOverlay : IOverlay
    {
        private static readonly Rgba Cream = Colors.Cream, Body = new Rgba(232, 224, 208), Gold = new Rgba(255, 214, 110);
        private readonly GameContext game; private float t; private (float x, float y) mouse = (-1, -1); private bool pressed;
        public CardDefinition Before { get; }
        public CardDefinition Now { get; }
        public bool Dismissed { get; private set; }
        public ChangedCardOverlay(GameContext game, CardDefinition before, CardDefinition now) { this.game = game; Before = before; Now = now; }

        public RectF Panel => new RectF(300, 96, 680, 500);
        public RectF Button => new RectF(640 - 120, Panel.Bottom - 66, 240, 44);
        public string Title => Before?.Id == UniqueContent.Seed ? "¡Tu Semilla Dormida florece!" : "¡" + (Before?.Name ?? "Tu carta") + " ha crecido!";
        public string Line => "Ahora es " + Now.Name + " y ocupa su lugar en tu mazo el resto de la partida.";

        public void HandleEvent(in InputEvent e)
        {
            if (e.Type == EventType.MouseMove || e.Type == EventType.MouseDown) mouse = e.Pos; if (e.IsLeftUp) pressed = false;
            if (e.Type == EventType.KeyDown && !e.Repeat && (e.Key == Key.Escape || e.IsConfirmKey)) Dismissed = true;
            if (e.IsLeftDown) { pressed = true; if (t > 0.35f || Button.Contains(e.Pos)) Dismissed = true; }   // a tap that was already on its way does not throw it away unread
        }
        public void Update(float dt) => t += Math.Max(0f, Math.Min(dt, 0.1f));

        public void Draw(Canvas canvas)
        {
            var art = game.Art; var a = Math.Min(1f, t / 0.16f); var p = Panel; var cy = p.Y + 214;
            canvas.Fill(new RectF(0, 0, Canvas.Width, Canvas.Height), new Rgba(5, 6, 14, (int)(205 * a))); PixelUi.Panel(canvas, art, p); canvas.Fill(p.Inflate(-16, -16), new Rgba(14, 10, 18, 170));
            PixelUi.InkText(canvas, art, Title, 24, Anchor.Center, p.CenterX, p.Y + 44, Gold, true, true);
            var ink = CardWidget.RarityColor(Now.Rarity); var grown = Math.Min(1f, Math.Max(0f, (t - 0.25f) / 0.35f));
            if (Before != null)
            {
                CardWidget.DrawAt(canvas, game, Before, p.CenterX - 190, cy, new CardShow(), 0.92f);
                for (var k = 0; k < 3; k++) { var c = Glows.Scaled(ink, 0.35 + 0.65 * Math.Max(0, Math.Sin(t * 4 - k * 0.9))); for (var i = 0; i < 6; i++) { canvas.Fill(new RectF(p.CenterX - 78 + k * 14 + i * 2, cy - 12 + i * 2, 4, 2), c); canvas.Fill(new RectF(p.CenterX - 78 + k * 14 + i * 2, cy + 10 - i * 2, 4, 2), c); } }
            }
            var x = Before != null ? p.CenterX + 108 : p.CenterX; Glows.Draw(canvas, art, x, cy, (int)(120 + 40 * grown), Glows.Scaled(ink, (0.35 + 0.08 * Math.Sin(t * 2.4)) * grown));
            if (grown > 0) CardWidget.DrawAt(canvas, game, Now, x, cy, new CardShow(), 0.9f + 0.3f * grown);
            var font = game.Fonts.Get(16); var y = p.Y + 372; foreach (var line in RichText.Lines(game.Data.Glossary, Line, font, (int)p.W - 100, Body, true)) { line.Draw(canvas, p.CenterX - line.Width / 2f, y); y += font.LineSize + 2; }
            PixelUi.Button(canvas, art, Button, "Seguir", "gold", PixelUi.StateOf(Button, mouse, pressed), null, "Enter", t, 0f, 18);
        }
    }
}
