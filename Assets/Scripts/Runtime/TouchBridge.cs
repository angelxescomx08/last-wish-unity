using System;
using LastWish.Presentation;
using UnityEngine;
using UnityEngine.InputSystem;
using UnityEngine.InputSystem.Controls;

namespace LastWish.Runtime
{
    /// <summary>The canvas on the screen: aspect-fit with black bars, and on a phone enlarged with two fingers to read something small.</summary>
    public sealed class Viewport
    {
        public const float MaxZoom = 2.5f;
        private float baseScale = 1f, zoom = 1f; private int w = 1, h = 1; private Vector2 shift;   // of the centre of the canvas, in screen px
        public float Zoom => zoom;
        public float Scale => baseScale * zoom;
        public int Width => (int)(Presentation.Canvas.Width * Scale);
        public int Height => (int)(Presentation.Canvas.Height * Scale);
        /// <summary>Top-left corner of the canvas, from the top-left of the screen.</summary>
        public int X => Mathf.RoundToInt((w - Width) / 2f + shift.x);
        public int Y => Mathf.RoundToInt((h - Height) / 2f + shift.y);

        public void Fit(int width, int height)
        { w = Math.Max(1, width); h = Math.Max(1, height); baseScale = Math.Min(w / (float)Presentation.Canvas.Width, h / (float)Presentation.Canvas.Height); Clamp(); }

        /// <summary>Two fingers: <paramref name="by"/> times larger around <paramref name="at"/> (from the top-left of the screen), and moved with them.</summary>
        public void Pinch(float by, Vector2 at, Vector2 moved)
        {
            var was = zoom; zoom = Mathf.Clamp(zoom * by, 1f, MaxZoom); var from = at - moved - new Vector2(w / 2f, h / 2f) - shift; shift += moved + from * (1 - zoom / was); Clamp();
        }
        /// <summary>The fingers have left: almost its size is its size.</summary>
        public void Settle() { if (zoom < 1.08f) Reset(); }
        public void Reset() { zoom = 1f; shift = Vector2.zero; }
        private void Clamp()
        {
            float mx = Math.Max(0, (Width - w) / 2f), my = Math.Max(0, (Height - h) / 2f);
            shift = new Vector2(Mathf.Clamp(shift.x, -mx, mx), Mathf.Clamp(shift.y, -my, my));
        }

        /// <summary>viewport.to_virtual: screen pixels (Unity: bottom-left origin) → whole canvas pixels.</summary>
        public (float x, float y) ToVirtual(float px, float py) => Scale <= 0 ? ((int)px, (int)(h - py)) : ((float)Math.Floor((px - X) / Scale), (float)Math.Floor((h - py - Y) / Scale));
    }

    /// <summary>The fingers on the screen: the first one plays (<see cref="FingerInput"/>), two enlarge the canvas.</summary>
    public sealed class TouchBridge
    {
        private int finger; private bool pinching; private float spread; private Vector2 middle, last;
        /// <summary>Unscaled time of the last touch (the mouse of a computer with a touch screen takes over again a second later).</summary>
        public float LastTouch { get; private set; } = -10f;

        public void Poll(FingerInput fingers, Viewport view)
        {
            var screen = Touchscreen.current; if (screen == null) return;
            TouchControl one = null, two = null; var flick = (TouchControl)null;
            foreach (var t in screen.touches)
            {
                if (t.press.isPressed) { if (t.touchId.ReadValue() == finger || one == null) { if (one != null) two = one; one = t; } else if (two == null) two = t; }
                else if (t.press.wasPressedThisFrame) flick = t;   // it landed and left within one frame
            }
            if (one != null || flick != null) { LastTouch = Time.unscaledTime; Device.Touch = true; }
            if (two != null)
            {
                Vector2 a = one.position.ReadValue(), b = two.position.ReadValue(), mid = (a + b) / 2f; mid.y = Screen.height - mid.y; var wide = Mathf.Max(20f, (a - b).magnitude);
                if (pinching) view.Pinch(wide / spread, mid, mid - middle); else { fingers.Cancel(); finger = 0; pinching = true; }
                spread = wide; middle = mid; return;
            }
            if (pinching) { if (one == null) { pinching = false; view.Settle(); } return; }   // the one that is left does not play
            if (one == null)
            {
                if (finger != 0) { var (x, y) = view.ToVirtual(last.x, last.y); fingers.Up(x, y); finger = 0; }
                if (flick != null) { var p = flick.position.ReadValue(); var (x, y) = view.ToVirtual(p.x, p.y); fingers.Down(x, y); fingers.Up(x, y); }
                return;
            }
            var id = one.touchId.ReadValue(); var at = one.position.ReadValue(); var (vx, vy) = view.ToVirtual(at.x, at.y);
            if (finger != 0 && finger != id) { var (x, y) = view.ToVirtual(last.x, last.y); fingers.Up(x, y); finger = 0; }
            if (finger == 0) { finger = id; fingers.Down(vx, vy); } else fingers.Move(vx, vy);
            last = at;
        }

        public void Cancel(FingerInput fingers) { fingers?.Cancel(); finger = 0; pinching = false; }
    }

    /// <summary>The keyboard of the phone, open while a box of the screen is being written in (the seed of a run, the search of the collection).</summary>
    public sealed class PhoneKeyboard
    {
        private TouchScreenKeyboard keyboard; private string said;
        public void Update(Presentation.SceneManager manager)
        {
            if (!Device.Touch || !TouchScreenKeyboard.isSupported) return;
            var box = manager.TextBox;
            if (!box.HasValue) { if (keyboard != null) { keyboard.active = false; keyboard = null; } return; }
            if (keyboard == null) { said = box.Value.text; keyboard = TouchScreenKeyboard.Open(said, box.Value.digits ? TouchScreenKeyboardType.NumberPad : TouchScreenKeyboardType.Default, false, false); return; }
            var over = keyboard.status != TouchScreenKeyboard.Status.Visible;
            if (keyboard.text != said || over) { said = keyboard.text; manager.Typed(said, over); }
            if (over) keyboard = null;
        }
    }
}
