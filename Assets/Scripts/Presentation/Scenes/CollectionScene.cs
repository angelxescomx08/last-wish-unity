using System;
using System.Collections.Generic;
using System.Linq;
using LastWish.Domain;

namespace LastWish.Presentation
{
    /// <summary>What the screens of the main menu that show cards share: the dungeon room in the dark, the title and the way back.</summary>
    internal static class MenuRoom
    {
        public static readonly Rgba Gilt = new Rgba(252, 214, 112), Dim = new Rgba(196, 186, 164);
        public static void Draw(Canvas canvas, Art art, DungeonBackdrop backdrop, string title, float cx)
        {
            backdrop.Draw(canvas);
            canvas.Fill(new RectF(0, 0, Canvas.Width, Canvas.Height), new Rgba(8, 6, 14, 186));
            Glows.Draw(canvas, art, cx, 34, 150, new Rgba(70, 46, 18));
            PixelUi.InkText(canvas, art, title, 28, Anchor.Center, cx, 32, Gilt, true, true);
        }
        /// <summary>Words on a box or on the dark: placed like <see cref="PixelUi.InkText"/>, with one shadow instead of a whole outline (a screen full of words draws a fifth of the letters).</summary>
        public static RectF Label(Canvas canvas, Art art, string text, int size, Anchor anchor, float x, float y, Rgba color, bool bold = false)
        {
            if (string.IsNullOrEmpty(text)) return new RectF(x, y, 0, 0);
            var font = bold ? art.Fonts.Bold(size) : art.Fonts.Get(size); var k = font.Scale; var r = Txt.Place(font.Width(text) + 2 * k, font.Height + 2 * k, anchor, x, y);
            float ox = (float)Math.Floor(r.X) + k, oy = (float)Math.Floor(r.Y) + k; font.Draw(canvas, text, ox + k, oy + k, Colors.Ink); font.Draw(canvas, text, ox, oy, color); return r;
        }

        /// <summary>A line of keys at the bottom: what each one does.</summary>
        public static void Keys(Canvas canvas, Art art, float x, float y, params (string key, string text)[] keys)
        {
            if (Device.Touch) return;
            foreach (var (key, text) in keys)
            {
                var w = PixelUi.KeycapWidth(art, key); PixelUi.Keycap(canvas, art, x + w / 2 - 3, y, key); x += w + 2;
                x = Label(canvas, art, text, 13, Anchor.MidLeft, x, y - 1, Dim).Right + 18;
            }
        }
        public static int KeysWidth(Art art, params (string key, string text)[] keys) => keys.Sum(k => PixelUi.KeycapWidth(art, k.key) + 2 + PixelUi.InkTextWidth(art, k.text, 13) + 18) - 18;
    }

    /// <summary>
    /// «Colección» (user, 2026-12-25): every card and relic of the game, with the filters of <see cref="CatalogView"/>. A click opens a card: as it is and
    /// upgraded, side by side, with its whole explanation, and the arrows go to the next one.
    /// </summary>
    public sealed class CollectionScene : Scene
    {
        private static readonly RectF BackRect = new RectF(20, 14, 132, 38), CardsTab = new RectF(934, 14, 158, 38), RelicsTab = new RectF(1102, 14, 158, 38);
        private static readonly RectF Area = new RectF(20, 66, 1240, 618), PreviousRect = new RectF(20, 330, 44, 60), NextRect = new RectF(1216, 330, 44, 60);
        private readonly DungeonBackdrop backdrop;
        private readonly CatalogView cards; private CatalogView relics;   // the relics, when they are looked at
        private (float x, float y) mouse = (-1, -1);
        private bool showRelics; private float time; private int open = -1;
        public bool Cleared { get; set; }
        public CatalogView View => showRelics ? relics : cards;
        /// <summary>The entry shown large (an index of <see cref="CatalogView.Shown"/>), or −1.</summary>
        public int Open => open;
        public override bool ShowGoldHud => false;
        public override bool HasOverlay => open >= 0;

        public CollectionScene(GameContext game) : base(game)
        {
            backdrop = new DungeonBackdrop(Art, 5);
            cards = new CatalogView(game, Area, 7, withMade: true);
        }

        /// <summary>A card opens at once (large, with everything it does); a relic has nothing to open.</summary>
        public override TapStyle TapStyleAt(float x, float y) => showRelics ? TapStyle.LookFirst : TapStyle.Act;
        public override (string text, bool digits)? TextBox => open < 0 && View.Writing ? (View.Query, false) : ((string, bool)?)null;
        public override void Typed(string text, bool done) => View.Typed(text, done);
        public void ShowRelics(bool on) { if (showRelics == on) return; showRelics = on; if (relics == null) relics = new CatalogView(Game, Area, 3, relics: true); open = -1; View.ForgetMouse(); }
        public void OpenEntry(int index) { open = View.Shown.Count == 0 ? -1 : (index % View.Shown.Count + View.Shown.Count) % View.Shown.Count; }

        public override void HandleEvent(in InputEvent e)
        {
            if (Cleared) return;
            if (e.Type == EventType.MouseMove || e.Type == EventType.MouseDown) mouse = e.Pos;
            if (open >= 0) { HandleOpen(e); return; }
            if (e.IsLeftDown)
            {
                if (BackRect.Contains(e.Pos)) { Leave(); return; }
                if (CardsTab.Contains(e.Pos) || RelicsTab.Contains(e.Pos)) { ShowRelics(RelicsTab.Contains(e.Pos)); Sound.PlayConfirm(); return; }
            }
            if (View.HandleEvent(e)) return;
            if (e.IsKey(Key.Tab)) { ShowRelics(!showRelics); Sound.PlayConfirm(); }
            else if (e.IsKey(Key.Escape)) Leave();
            else if (e.IsLeftDown && !showRelics && View.Hovered >= 0) { open = View.Hovered; Sound.PlayCardLift(); }
        }

        private void HandleOpen(in InputEvent e)
        {
            if (e.IsKey(Key.Left) || e.IsLeftDown && PreviousRect.Contains(e.Pos)) { OpenEntry(open - 1); Sound.PlayNav(); }
            else if (e.IsKey(Key.Right) || e.IsLeftDown && NextRect.Contains(e.Pos)) { OpenEntry(open + 1); Sound.PlayNav(); }
            else if (e.IsKey(Key.Escape) || e.IsConfirmKey || e.Type == EventType.MouseDown) { open = -1; Sound.PlayCancel(); }
        }

        private void Leave() { Cleared = true; Sound.PlayCancel(); }

        public override void Update(float dt)
        {
            dt = Math.Min(0.1f, Math.Max(0f, dt)); time += dt; backdrop.Update(dt); View.Update(dt);
        }

        public override void Draw(Canvas canvas)
        {
            MenuRoom.Draw(canvas, Art, backdrop, "Colección", 640);
            PixelUi.Button(canvas, Art, BackRect, "Volver", "bronze", PixelUi.StateOf(BackRect, mouse, false), null, "Esc", time, 0f, 16);
            DrawTab(canvas, CardsTab, "Cartas", cards.All.Count, !showRelics); DrawTab(canvas, RelicsTab, "Reliquias", Catalog.Relics(Game).Count, showRelics);
            View.Draw(canvas);
            if (open >= 0 && open < View.Shown.Count) { DrawOpen(canvas, View.Shown[open]); return; }
            int n = View.Shown.Count, all = View.All.Count;
            MenuRoom.Label(canvas, Art, (n == all ? "" : n + " de ") + all + (showRelics ? " reliquias" : " cartas"), 14, Anchor.MidLeft, 24, 700, MenuRoom.Gilt);
            var keys = showRelics ? new[] { ("Rueda", "desplazar"), ("Tab", "cartas"), ("Letras", "buscar") } : new[] { ("Clic", "ver la carta"), ("Rueda", "desplazar"), ("Tab", "reliquias"), ("Letras", "buscar") };
            MenuRoom.Keys(canvas, Art, 1256 - MenuRoom.KeysWidth(Art, keys), 700, keys);
            View.DrawTip(canvas);
        }

        private void DrawTab(Canvas canvas, RectF r, string label, int n, bool on)
        {
            PixelUi.Button(canvas, Art, r, label + " " + n, on ? "gold" : "bronze", on ? ButtonState.Idle : PixelUi.StateOf(r, mouse, false), null, null, 1f, 0f, 16);
        }

        private const float BigScale = 1.7f;
        /// <summary>One card large, as it is and upgraded, and everything it does.</summary>
        private void DrawOpen(Canvas canvas, CatalogEntry entry)
        {
            Touchables.Clear(); canvas.Fill(new RectF(0, 0, Canvas.Width, Canvas.Height), new Rgba(6, 4, 10, 214));
            var plain = entry.CardAs(View.Finish == Finish.Plus ? Finish.Normal : View.Finish); var plus = plain.Upgrade();
            var both = !ReferenceEquals(plus, plain) && !entry.Made; var xs = both ? new[] { 214f, 480f } : new[] { 350f };
            for (var k = 0; k < xs.Length; k++)
            {
                Glows.Draw(canvas, Art, xs[k], 350, 250, Glows.Scaled(CardWidget.RarityColor(entry.Rarity), 0.42));
                CardWidget.DrawAt(canvas, Game, k == 0 ? plain : plus, xs[k], 350, default, BigScale);
                if (both) PixelUi.Ribbon(canvas, Art, xs[k], 156, k == 0 ? "Normal" : "Mejorada", 15);
            }
            var tip = Tooltip.Card(Game, plain, 0); if (entry.Made) tip.Lines.Add("  " + entry.How + ".");
            if (Device.Touch) { Tooltip.DrawIn(canvas, Game, tip, new RectF(both ? 630 : 540, 150, 570, 500)); Tooltip.Shown = null; }
            else { var (w, h) = Tooltip.Size(Game, tip); Tooltip.DrawAt(canvas, Game, tip, 640, Math.Max(60, 350 - h / 2), 640); }
            foreach (var (r, sign) in new[] { (PreviousRect, "<"), (NextRect, ">") }) PixelUi.Button(canvas, Art, r, sign, "bronze", PixelUi.StateOf(r, mouse, false), null, null, time, 0f, 20);
            MenuRoom.Label(canvas, Art, (open + 1) + " de " + View.Shown.Count, 14, Anchor.MidLeft, 24, 700, MenuRoom.Gilt);
            var keys = new[] { ("←→", "otra carta"), ("Clic", "cerrar") }; MenuRoom.Keys(canvas, Art, 1256 - MenuRoom.KeysWidth(Art, keys), 700, keys);
        }
    }
}
