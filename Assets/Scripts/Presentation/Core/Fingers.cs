using System;
using System.Collections.Generic;

namespace LastWish.Presentation
{
    /// <summary>How the game is being played: with a mouse and keys, or with the fingers on a phone.</summary>
    public static class Device
    {
        /// <summary>Fingers: explanations are larger, the keys are not named, and a tap looks before it acts. The runtime sets it (a phone, or the first touch of a screen).</summary>
        public static bool Touch { get; set; }
        /// <summary>A phone: little memory, so what is not on screen is let go.</summary>
        public static bool Small { get; set; }
        /// <summary>The words of a hint: for the mouse, or for the finger.</summary>
        public static string Say(string mouse, string touch) => Touch ? touch : mouse;
    }

    public enum FingerPhase { Down, Move, Up, Cancel }

    /// <summary>What a tap does where the screen has something to explain: say what it is first and act on the second tap, do both at once, or only act.</summary>
    public enum TapStyle { LookFirst, LookAndAct, Act }

    /// <summary>
    /// What was drawn in this frame that a finger may be after. A fingertip covers some 70 px of the canvas and the smallest buttons are 34 px tall, so a tap that falls
    /// beside one goes to it. Buttons and cards say where they are as they are drawn.
    /// </summary>
    public static class Touchables
    {
        /// <summary>How far from a button a tap still is for it (canvas px).</summary>
        public const float Reach = 26f;
        private static readonly List<RectF> buttons = new List<RectF>(), solids = new List<RectF>(), grips = new List<RectF>();
        public static IReadOnlyList<RectF> Buttons => buttons;

        public static void Clear() { buttons.Clear(); solids.Clear(); grips.Clear(); }
        public static void Button(Canvas canvas, RectF r) { if (Device.Touch) buttons.Add(Placed(canvas, r)); }
        /// <summary>Something else that is tapped (a card): a tap on it is never for the button beside it.</summary>
        public static void Solid(Canvas canvas, RectF r) { if (Device.Touch) solids.Add(Placed(canvas, r)); }
        /// <summary>Something that is dragged itself (the thumb of a scroll bar).</summary>
        public static void Grip(Canvas canvas, RectF r) { if (Device.Touch) grips.Add(Placed(canvas, r.Inflate(24, 0))); }
        private static RectF Placed(Canvas canvas, RectF r)
        { var (x, y) = canvas.Transform.Apply(r.X, r.Y); var (right, bottom) = canvas.Transform.Apply(r.Right, r.Bottom); return new RectF(x, y, right - x, bottom - y); }

        public static bool IsGrip(float x, float y) { foreach (var r in grips) if (r.Contains(x, y)) return true; return false; }

        /// <summary>Where a tap at (x, y) goes: the point itself, or inside the nearest button within <see cref="Reach"/>.</summary>
        public static (float x, float y) Snap(float x, float y)
        {
            foreach (var r in buttons) if (r.Contains(x, y)) return (x, y);
            foreach (var r in solids) if (r.Contains(x, y)) return (x, y);
            var best = Reach * Reach; (float x, float y)? to = null;
            foreach (var r in buttons)
            {
                float nx = Math.Max(r.X + 1, Math.Min(r.Right - 2, x)), ny = Math.Max(r.Y + 1, Math.Min(r.Bottom - 2, y)), d = (nx - x) * (nx - x) + (ny - y) * (ny - y);
                if (d < best) { best = d; to = (nx, ny); }
            }
            return to ?? (x, y);
        }
    }

    /// <summary>
    /// Turns one finger into what the screens understand, which was made for a mouse (user, 2026-12-25: «podrías hacer la versión ya para jugar en celular»):
    /// a finger that lands points at what is under it; a tap clicks, but if that spot has an explanation the first tap shows it and the second acts; a finger that stays only
    /// looks; one that slides scrolls the list, which goes on by itself when it is let go. A fight takes the fingers itself (<see cref="Scene.OnFinger"/>).
    /// The explanation never gets in the way (user, 2026-12-26: «la ayuda del clic como que interfiere con las acciones»): two quick taps always act, on what the first one was on,
    /// and a tap on the explanation only closes it.
    /// </summary>
    public sealed class FingerInput
    {
        /// <summary>A finger that moves less than this has not moved (canvas px).</summary>
        public const float Slop = 14f;
        /// <summary>The same where there is no list to slide: a fingertip slips this much in a quick tap.</summary>
        public const float Slip = 40f;
        /// <summary>From this long on it is looking, not tapping (seconds).</summary>
        public const float Hold = 0.55f;
        /// <summary>Two taps are a double one when the second lands this soon (seconds) and this near (canvas px).</summary>
        public const float Twice = 0.4f, Near = 60f;
        private enum Mode { None, Free, Scroll, Grip, Scene, Shut }

        private readonly SceneManager manager;
        private Mode mode = Mode.None;
        private Scene holder;                     // the scene that took this finger
        private (float x, float y) start, at, aim;  // where it landed, where it is, and what it is for (the second of two quick taps: what the first was on)
        private float held, owed, speed, slop, clock, tapped = -10f;
        private bool twice;
        private int since;                        // the frames drawn when it landed
        private bool tap;                         // lifted as a tap: it is settled once the screen has shown what was under it
        private string looked; private Scene on;  // the explanation on screen because of the last tap, and the screen it belongs to
        private readonly List<(float dt, float dy)> trail = new List<(float, float)>();

        public FingerInput(SceneManager manager) { this.manager = manager; }
        public bool IsDown => mode != Mode.None;
        /// <summary>A list is still moving after the finger left it.</summary>
        public bool Gliding => speed != 0;

        private static (float x, float y) Whole(float x, float y) => ((float)Math.Floor(x), (float)Math.Floor(y));
        private void Send(EventType type, float x, float y, int button = 0) => manager.HandleEvent(new InputEvent(type, x, y, button));
        private void Away() => Send(EventType.MouseMove, -1, -1);

        public void Down(float x, float y)
        {
            Settle(); (x, y) = Whole(x, y); Glide(0);
            if (!ReferenceEquals(on, manager.Top)) looked = null; twice = looked != null && clock - tapped <= Twice && Math.Abs(x - aim.x) <= Near && Math.Abs(y - aim.y) <= Near;
            start = at = (x, y); if (!twice) aim = start; held = owed = 0; since = manager.Frames; trail.Clear(); trailDy = 0; slop = manager.Slides(x, y) ? Slop : Slip;
            if (!twice && Tooltip.Hides(x, y)) { mode = Mode.Shut; return; }
            if (manager.OnFinger(FingerPhase.Down, x, y)) { mode = Mode.Scene; holder = manager.Top; looked = null; return; }
            mode = Touchables.IsGrip(x, y) ? Mode.Grip : Mode.Free;
            Send(EventType.MouseMove, aim.x, aim.y); if (mode == Mode.Grip) Send(EventType.MouseDown, x, y, 1);
        }

        private float trailDy;
        public void Move(float x, float y)
        {
            (x, y) = Whole(x, y); if (mode == Mode.None || (x, y) == at) return;
            var dy = y - at.y; at = (x, y);
            switch (mode)
            {
                case Mode.Scene: if (ReferenceEquals(manager.Top, holder)) manager.OnFinger(FingerPhase.Move, x, y); return;
                case Mode.Grip: Send(EventType.MouseMove, x, y); return;
                case Mode.Free:
                    float sx = x - start.x, sy = y - start.y; if (sx * sx + sy * sy <= slop * slop) return;
                    mode = Mode.Scroll; Tooltip.Hush = true; looked = null; dy = sy; break;
            }
            if (mode == Mode.Shut) return; trailDy += dy; Scroll(dy);
        }

        private void Scroll(float dy)
        {
            owed += dy; var whole = (float)Math.Truncate(owed); if (whole == 0) return; owed -= whole;
            manager.HandleEvent(new InputEvent(EventType.Wheel, start.x, start.y, pixels: whole));
        }

        public void Up(float x, float y)
        {
            Move(x, y); var was = mode; mode = Mode.None;
            switch (was)
            {
                case Mode.Scene: if (ReferenceEquals(manager.Top, holder)) manager.OnFinger(FingerPhase.Up, at.x, at.y); holder = null; break;
                case Mode.Grip: Send(EventType.MouseUp, at.x, at.y, 1); Away(); break;
                case Mode.Scroll:
                    float time = 0, way = 0; foreach (var (dt, dy) in trail) { time += dt; way += dy; }
                    Glide(time > 0 ? way / time : 0); if (speed == 0) Away(); break;
                case Mode.Free: tap = true; tapped = clock; break;
                case Mode.Shut: looked = null; Away(); break;
            }
        }

        /// <summary>The finger is not for the game any more (a second one landed, a call came in).</summary>
        public void Cancel()
        {
            var was = mode; mode = Mode.None; tap = false; Glide(0);
            if (was == Mode.Scene && ReferenceEquals(manager.Top, holder)) manager.OnFinger(FingerPhase.Cancel, at.x, at.y);
            if (was == Mode.Grip) Send(EventType.MouseUp, at.x, at.y, 1);
            if (was != Mode.None && was != Mode.Scene) Away();
            holder = null;
        }

        private void Glide(float v) { speed = Math.Abs(v) < 60 ? 0 : Math.Max(-3200, Math.Min(3200, v)); if (speed == 0) Tooltip.Hush = false; }

        /// <summary>Once per frame, after the events of the frame and before the screen is updated.</summary>
        public void Update(float dt)
        {
            clock += dt; if (mode != Mode.None) held += dt;
            Tooltip.Held = mode == Mode.Free && held >= Hold;
            if (mode == Mode.Scene && ReferenceEquals(manager.Top, holder)) holder.WhileHeld(held);
            if (mode == Mode.Scroll) { trail.Add((dt, trailDy)); trailDy = 0; while (trail.Count > 5) trail.RemoveAt(0); }
            if (speed != 0) { Scroll(speed * dt); var v = speed * (float)Math.Exp(-4.2 * dt); if (Math.Abs(v) < 60) { Glide(0); Away(); } else speed = v; }
            if (tap && manager.Frames > since) Settle();
        }

        /// <summary>A tap: what it was on is known now that the screen has been drawn with the finger there.</summary>
        private void Settle()
        {
            if (!tap) return; tap = false; var top = manager.Top;
            var (x, y) = aim; var key = manager.TapKey(x, y) ?? Tooltip.Shown; var style = manager.TapStyleAt(x, y);
            if (key != null && held >= Hold) { looked = null; Away(); return; }                                              // it only looked
            if (key != null && style == TapStyle.LookFirst && key != looked && !twice) { looked = key; on = manager.Top; return; }   // it stays on screen until the next tap
            if (key == null) { var to = Touchables.Snap(x, y); if (to != (x, y)) { (x, y) = to; Send(EventType.MouseMove, x, y); } }
            Send(EventType.MouseDown, x, y, 1); Send(EventType.MouseUp, x, y, 1);
            if (key != null && style == TapStyle.LookAndAct && ReferenceEquals(top, manager.Top)) { looked = key; on = top; return; }
            looked = null; Away();
        }
    }
}
