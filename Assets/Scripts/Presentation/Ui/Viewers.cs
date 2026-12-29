using System;
using System.Collections.Generic;
using LastWish.Domain;

namespace LastWish.Presentation
{
    /// <summary>An overlay that takes every event while open (collections, confirmations, sheets).</summary>
    public interface IOverlay
    {
        bool Dismissed { get; }
        void HandleEvent(in InputEvent e);
        void Update(float dt);
        void Draw(Canvas canvas);
    }

    /// <summary>Something that knows what a finger is on, so that two alike things are not taken for the same one.</summary>
    public interface ITapped { string KeyAt(float x, float y); }

    /// <summary>ui/collection_viewer.py: scrollable modal grid shared by cards and relics.</summary>
    public abstract class CollectionViewer<T> : IOverlay, ITapped
    {
        protected virtual int TileWidth => 180;
        protected virtual int TileHeight => 254;
        /// <summary>The button of the window (empty: it has none), in the kit of the game like every other button.</summary>
        public virtual string CloseLabel => "Cerrar";
        protected virtual string CloseKey => "Esc";
        protected virtual string CloseStyle => "bronze";
        protected virtual bool CloseReady => true;
        public virtual string FooterText => "";
        public virtual string HintText => Device.Say("Pasa el cursor para ver detalles  ·  Rueda / ↑ ↓ / Re Pág / Av Pág", "Toca una para ver los detalles  ·  Desliza para ver más");
        public virtual bool CloseOnOutsideClick => true;

        protected readonly GameContext Game;
        protected readonly string Title, Noun;
        protected readonly List<T> Items;
        protected IRect Panel = new IRect(50, 30, 1180, 660), Viewport = new IRect(78, 124, 1100, 520), CloseRect = new IRect(1052, 46, 150, 46), Track = new IRect(1188, 124, 14, 520);
        /// <summary>Where its button is.</summary>
        public IRect CloseButton => CloseRect;
        protected int ScrollY;
        private int? dragOffset; private bool pressing;
        protected (float x, float y) MousePos = (-1, -1);
        protected readonly Dictionary<int, IRect> ItemRects = new Dictionary<int, IRect>();
        private int columns, contentHeight, maxScroll;
        public bool Dismissed { get; set; }

        protected CollectionViewer(GameContext game, string title, IEnumerable<T> items, string noun)
        {
            Game = game; Title = title; Noun = noun; Items = new List<T>(items);
            Recount();
        }

        protected void Recount()
        {
            columns = Math.Max(1, Viewport.W / TileWidth);
            var rows = (Items.Count + columns - 1) / columns;
            contentHeight = rows * TileHeight;
            maxScroll = Math.Max(0, contentHeight - Viewport.H);
            ScrollY = Math.Max(0, Math.Min(maxScroll, ScrollY));
        }

        private IRect Thumb
        {
            get
            {
                var height = Math.Max(32, (int)(Track.H * Viewport.H / (double)Math.Max(contentHeight, 1)));
                height = Math.Min(height, Track.H);
                var travel = Track.H - height;
                var top = Track.Y + MathX.Round(travel * ScrollY / (double)Math.Max(maxScroll, 1));
                return new IRect(Track.X, top, Track.W, height);
            }
        }

        protected void ScrollTo(int value) { ScrollY = Math.Max(0, Math.Min(maxScroll, value)); ItemRects.Clear(); }

        public virtual void HandleEvent(in InputEvent e)
        {
            switch (e.Type)
            {
                case EventType.KeyDown:
                    if (e.Key == Key.Escape) Dismissed = true;
                    switch (e.Key)
                    {
                        case Key.Home: ScrollTo(0); break;
                        case Key.End: ScrollTo(maxScroll); break;
                        case Key.Up: ScrollTo(ScrollY - 60); break;
                        case Key.Down: ScrollTo(ScrollY + 60); break;
                        case Key.PageUp: ScrollTo(ScrollY - Viewport.H); break;
                        case Key.PageDown: ScrollTo(ScrollY + Viewport.H); break;
                    }
                    break;
                case EventType.Wheel: ScrollTo(ScrollY - (int)e.Travel(60)); break;
                case EventType.MouseDown:
                    if (e.Button == 4 || e.Button == 5) ScrollTo(ScrollY + (e.Button == 4 ? -60 : 60));
                    else if (e.Button == 1)
                    {
                        pressing = CloseRect.Contains(e.X, e.Y);
                        if (CloseRect.Contains(e.X, e.Y) || CloseOnOutsideClick && !Panel.Contains(e.X, e.Y)) Dismissed = true;
                        else if (maxScroll > 0 && Track.Contains(e.X, e.Y))
                        {
                            var thumb = Thumb;
                            if (thumb.Contains(e.X, e.Y)) dragOffset = (int)e.Y - thumb.Y;
                            else ScrollTo(ScrollY + (e.Y < thumb.Y ? -1 : 1) * Viewport.H);
                        }
                        else OnClick(e);
                    }
                    break;
                case EventType.MouseUp: if (e.Button == 1) { dragOffset = null; pressing = false; } break;
                case EventType.MouseMove:
                    MousePos = e.Pos;
                    if (dragOffset.HasValue)
                    {
                        var travel = Track.H - Thumb.H;
                        var offset = (int)e.Y - Track.Y - dragOffset.Value;
                        ScrollTo(MathX.Round(offset * maxScroll / (double)Math.Max(travel, 1)));
                    }
                    break;
            }
        }

        /// <summary>The item under a point (−1: none): two alike are still two for a finger.</summary>
        public int IndexAt(float x, float y) { if (Viewport.Contains(x, y)) foreach (var pair in ItemRects) if (pair.Value.Contains(x, y)) return pair.Key; return -1; }
        public string KeyAt(float x, float y) { var i = IndexAt(x, y); return i < 0 ? null : "item:" + i; }
        /// <summary>A left click that is not the close button or the scrollbar (subclasses pick items).</summary>
        protected virtual void OnClick(in InputEvent e) { }

        public virtual void Update(float dt) { }

        public virtual void Draw(Canvas canvas)
        {
            var art = Game.Art; Touchables.Clear();
            canvas.Fill(new RectF(0, 0, Canvas.Width, Canvas.Height), new Rgba(4, 3, 8, 200));
            PixelUi.Panel(canvas, art, Panel);
            PixelUi.Heading(canvas, art, 78, 45, Title, CountText, HintText);
            if (CloseLabel.Length > 0) PixelUi.Button(canvas, art, CloseRect, CloseLabel, CloseStyle, PixelUi.StateOf(CloseRect, MousePos, pressing, CloseReady), null, CloseKey, Game.Time, 0f, 24);
            DrawBehind(canvas);
            ItemRects.Clear();
            canvas.PushClip(Viewport);
            var gap = (Viewport.W - columns * TileWidth) / Math.Max(columns - 1, 1);
            for (var i = 0; i < Items.Count; i++)
            {
                var rect = new IRect(Viewport.X + i % columns * (TileWidth + gap), Viewport.Y + i / columns * TileHeight - ScrollY, TileWidth, TileHeight);
                if (rect.Bottom <= Viewport.Y || rect.Y >= Viewport.Bottom) continue;
                ItemRects[i] = rect;
                DrawItem(canvas, Items[i], rect, i);
            }
            if (Items.Count == 0) PixelUi.InkText(canvas, art, EmptyText, 20, Anchor.Center, Viewport.CenterX, Viewport.CenterY, new Rgba(196, 184, 164), false, true);
            canvas.PopClip();
            if (maxScroll > 0) { var thumb = Thumb; PixelUi.ScrollBar(canvas, Track, thumb, dragOffset.HasValue || thumb.Contains(MousePos.x, MousePos.y)); Touchables.Grip(canvas, thumb); }
            DrawFooter(canvas);
            DrawExtra(canvas);
            if (Tips && Viewport.Contains(MousePos.x, MousePos.y) && !dragOffset.HasValue)
                foreach (var pair in ItemRects)
                    if (pair.Value.Contains(MousePos.x, MousePos.y)) { Tooltip.Draw(canvas, Game, TooltipOf(Items[pair.Key]), MousePos); break; }
        }

        protected virtual string CountText => Items.Count + " " + Noun;
        protected virtual string EmptyText => "Aquí no hay nada todavía";
        /// <summary>Whether what the pointer is on is explained beside it.</summary>
        protected virtual bool Tips => true;
        /// <summary>What is behind the things of the window.</summary>
        protected virtual void DrawBehind(Canvas canvas) { }
        protected virtual void DrawFooter(Canvas canvas) => PixelUi.InkText(canvas, Game.Art, FooterText, 13, Anchor.Center, 640, 666, new Rgba(196, 184, 164));
        protected virtual void DrawExtra(Canvas canvas) { }
        protected abstract void DrawItem(Canvas canvas, T item, IRect rect, int index);
        protected abstract TooltipContent TooltipOf(T item);
    }

    /// <summary>ui/pile_viewer.py: a pile or the deck, with the hero's bonuses on every card.</summary>
    public class PileViewer : CollectionViewer<CardDefinition>
    {
        protected readonly CardBonus Bonus;
        public PileViewer(GameContext game, string title, IEnumerable<CardDefinition> cards, CardBonus bonus = default, string noun = "cartas") : base(game, title, cards, noun) { Bonus = bonus; }
        protected override void DrawItem(Canvas canvas, CardDefinition item, IRect rect, int index) => CardWidget.Draw(canvas, Game, item, rect.X + 20, rect.Y + 44, Bonus.For(item));
        protected override TooltipContent TooltipOf(CardDefinition item) { var s = Bonus.For(item); return Tooltip.Card(Game, item, s.BonusDamage, s.BonusBlock); }
    }
}
