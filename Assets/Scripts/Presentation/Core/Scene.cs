using System;
using LastWish.Domain;

namespace LastWish.Presentation
{
    /// <summary>Persistence the runtime provides (preferences.json, dev_settings.json, checkpoints).</summary>
    public interface IStorage
    {
        string Read(string name);
        void Write(string name, string text);
        void Delete(string name);
    }

    /// <summary>A storage that can write while the game goes on: the text itself is made there too, away from the loop that draws. Reading or deleting that file sees what waits; <see cref="Flush"/> ends it (the game is closing or a
    /// phone puts it to sleep).</summary>
    public interface ILaterStorage : IStorage
    {
        void WriteLater(string name, Func<string> text);
        void Flush();
    }

    /// <summary>infrastructure/preferences.UserPreferences</summary>
    public sealed class Preferences
    {
        public bool ShowFps;
        /// <summary>The explanation of a card says where each number comes from («siento que sobra […] tal vez poner una opción en la configuración y dejarla desactivada por defecto»).</summary>
        public bool ShowSums;
        public float SfxVolume = .7f, MusicVolume = .35f;
        /// <summary>Frames a second at most (0: no limit), and how fast the fights go (1, 1.5 or 2).</summary>
        public int FpsLimit = 60; public float FightSpeed = 1f;
        /// <summary>The game explains each thing the first time it comes out (<see cref="Guide"/>). A new player's file has it on; the tests and tools that make their own do not.</summary>
        public bool Teach;
        /// <summary>What it has already explained, and how many times.</summary>
        public readonly System.Collections.Generic.Dictionary<string, int> Seen = new System.Collections.Generic.Dictionary<string, int>();
        public const string File = "preferences.json";

        public static Preferences Load(IStorage storage)
        {
            var prefs = new Preferences { Teach = true };
            try
            {
                var data = Json.Obj(Json.Parse(storage?.Read(File) ?? ""));
                if (data == null) return prefs;
                prefs.ShowFps = data.Get("show_fps") is bool b && b;
                prefs.ShowSums = data.Get("show_sums") is bool sums && sums;
                prefs.SfxVolume = Valid(data.Get("sfx_volume"), .7f);
                prefs.MusicVolume = Valid(data.Get("music_volume"), .35f);
                if (data.Get("fps_limit") is long most && (most == 0 || most >= 30 && most <= 240)) prefs.FpsLimit = (int)most;
                if (data.Get("fight_speed") is object fast && (fast is long || fast is double) && Array.IndexOf(SettingsPanel.Speeds, (float)Json.Num(fast)) >= 0) prefs.FightSpeed = (float)Json.Num(fast);
                prefs.Teach = !(data.Get("teach") is bool teach) || teach;
                if (Json.Obj(data.Get("seen")) is System.Collections.Generic.Dictionary<string, object> seen) foreach (var p in seen) if (p.Value is long n) prefs.Seen[p.Key] = (int)Math.Max(0, Math.Min(99, n));
            }
            catch (Exception) { }
            return prefs;
        }
        private static float Valid(object value, float fallback)
        {
            if (!(value is long) && !(value is double)) return fallback;
            var v = Json.Num(value);
            return double.IsNaN(v) || double.IsInfinity(v) ? fallback : (float)Math.Max(0, Math.Min(1, v));
        }
        public void Save(IStorage storage)
        {
            storage?.Write(File, Json.Write(new System.Collections.Generic.Dictionary<string, object> {
                { "show_fps", ShowFps }, { "show_sums", ShowSums }, { "sfx_volume", (double)SfxVolume }, { "music_volume", (double)MusicVolume }, { "fps_limit", (long)FpsLimit }, { "fight_speed", (double)FightSpeed },
                { "teach", Teach }, { "seen", System.Linq.Enumerable.ToDictionary(Seen, p => p.Key, p => (object)(long)p.Value) } }));
        }
    }

    /// <summary>Everything a scene needs (fonts, art, sound, live input, preferences).</summary>
    public sealed class GameContext
    {
        public Canvas Canvas { get; }
        public Art Art { get; }
        public FontRegistry Fonts => Art.Fonts;
        public SoundPlayer Sound { get; }
        public InputState Input { get; } = new InputState();
        public Preferences Prefs { get; }
        public IStorage Storage { get; }
        /// <summary>Exported presentation tables (card faces, glossary, relics, enemies).</summary>
        public GameData Data { get; set; }
        /// <summary>The run being played, or null (what an explanation says may depend on what she already has).</summary>
        public RunState Run { get; set; }
        /// <summary>Seconds since start (wall clock of the presentation).</summary>
        public float Time { get; set; }
        public float Fps { get; set; }
        public Action Quit { get; set; }
        /// <summary>The window (runtime, on a computer): null where there is no window to change.</summary>
        public Func<bool> IsFullscreen { get; set; }
        public Action<bool> SetFullscreen { get; set; }
        /// <summary>Power telemetry output (runtime: disk + Supabase); null = nothing is recorded.</summary>
        public ITelemetrySink Telemetry { get; set; }
        /// <summary>Telemetry of the run being played (the scene manager starts and ends it), or null.</summary>
        public PowerTracker Power { get; set; }
        public GameContext(Canvas canvas, Art art, SoundPlayer sound, Preferences prefs, IStorage storage)
        { Canvas = canvas; Art = art; Sound = sound; Prefs = prefs ?? new Preferences(); Storage = storage; }
    }

    /// <summary>A screen on the scene stack (handle_event / update / draw).</summary>
    public abstract class Scene
    {
        protected GameContext Game { get; }
        protected Art Art => Game.Art;
        protected FontRegistry Fonts => Game.Art.Fonts;
        protected SoundPlayer Sound => Game.Sound;
        protected Scene(GameContext game) { Game = game ?? throw new ArgumentNullException(nameof(game)); }
        public virtual void HandleEvent(in InputEvent e) { }
        public virtual void Update(float dt) { }
        public abstract void Draw(Canvas canvas);
        // ---- fingers (a phone): see FingerInput
        /// <summary>The scene takes a finger itself (true at <see cref="FingerPhase.Down"/>: the rest of it too). Otherwise it is turned into the mouse.</summary>
        public virtual bool OnFinger(FingerPhase phase, float x, float y) => false;
        /// <summary>The finger it took is still down after <paramref name="seconds"/>.</summary>
        public virtual void WhileHeld(float seconds) { }
        /// <summary>What a tap at (x, y) is about, if the first one should only show it (something that costs or cannot be undone); null: whatever has an explanation.</summary>
        public virtual string TapKey(float x, float y) => null;
        public virtual TapStyle TapStyleAt(float x, float y) => TapStyle.LookFirst;
        /// <summary>There is a list to slide under this point. False: a fingertip that slips a little is still a tap.</summary>
        public virtual bool Slides(float x, float y) => true;
        /// <summary>A box the player writes in, open now: its text and whether it only takes digits (the phone shows its keyboard). Null: none.</summary>
        public virtual (string text, bool digits)? TextBox => null;
        /// <summary>What the phone's keyboard says; <paramref name="done"/>: it was closed.</summary>
        public virtual void Typed(string text, bool done) { }
        /// <summary>It has left the stack for good: what only it used can go.</summary>
        public virtual void Closed() { }
        /// <summary>Gold counter visible on this screen (scene attribute show_gold_hud).</summary>
        public virtual bool ShowGoldHud => true;
        /// <summary>gold_hud_pos (anchor, x, y); null = the default top right.</summary>
        public virtual (Anchor anchor, float x, float y)? GoldHudPos => null;
        /// <summary>pause_button_rect: null = default place, Hidden = no button.</summary>
        public virtual RectF? PauseButtonRect => null;
        public virtual bool HidePauseButton => false;
        /// <summary>An overlay (collection, confirmation) that consumes Escape first.</summary>
        public virtual bool HasOverlay => false;
    }
}
