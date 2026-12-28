using System;
using System.Collections;
using LastWish.Presentation;
using UnityEngine;
using UnityEngine.Rendering;
using Canvas = LastWish.Presentation.Canvas;

namespace LastWish.Runtime
{
    /// <summary>
    /// main.py's loop on Unity: loading screen, then every frame input → SceneManager.update → draw the
    /// 1280×720 virtual canvas into an offscreen target (one mesh, a few draw calls) and present it
    /// aspect-fit and smoothly scaled with black bars, like infrastructure/viewport.py.
    /// </summary>
    public sealed class GameBootstrap : MonoBehaviour
    {
        public static GameBootstrap Instance { get; private set; }
        public bool IsReady { get; private set; }
        public bool Failed { get; private set; }
        public SceneManager Manager { get; private set; }
        public GameContext Context { get; private set; }
        public string LoadingLabel { get; private set; } = "";
        public float LoadingProgress { get; private set; }
        public RenderTexture CanvasTarget => target;
        public int LastBatchCount => backend?.LastBatchCount ?? 0;
        /// <summary>Tests feed events here instead of (or as well as) the devices.</summary>
        public readonly System.Collections.Generic.Queue<InputEvent> Injected = new System.Collections.Generic.Queue<InputEvent>();

        private UnityRenderBackend backend;
        private Canvas canvas;
        private Art art;
        private RenderTexture target;
        private Camera view;
        private InputBridge input;
        private UnityAudio unityAudio;
        private LoadingScreen loading;
        private SupabaseTelemetry telemetry;
        private readonly Viewport viewport = new Viewport(); private int lastW, lastH;
        private readonly TouchBridge touch = new TouchBridge(); private readonly PhoneKeyboard keyboard = new PhoneKeyboard(); private FingerInput fingers; private Scene lastTop;
        private float fpsTime; private int fpsFrames; private float fps; private int fpsLimit = 60;

        private void Awake()
        {
            Instance = this;
            UnityEngine.Application.targetFrameRate = 60;      // clock.tick(60)
            QualitySettings.vSyncCount = 0;
            Device.Small = Device.Touch = UnityEngine.Device.Application.isMobilePlatform;   // also the Device Simulator of the editor
            var cameraObject = new GameObject("GameCamera", typeof(Camera), typeof(AudioListener));
            cameraObject.transform.SetParent(transform, false);
            view = cameraObject.GetComponent<Camera>();
            view.clearFlags = CameraClearFlags.SolidColor; view.backgroundColor = Color.black;
            view.cullingMask = 0; view.orthographic = true; view.allowHDR = false; view.allowMSAA = false;
            target = NewTarget(TargetScale(Screen.width, Screen.height));
            backend = new UnityRenderBackend { MainTarget = target };
            canvas = new Canvas(backend);
            input = new InputBridge();
        }

        private IEnumerator Start()
        {
            // Fonts and the small atlases first: the loading screen is drawn with them.
            backend.Calibrate(canvas);
            var source = new ResourceAssets();
            art = new Art(backend, source);
            try { art.LoadCore(); }
            catch (Exception error) { Failed = true; Debug.LogException(error); yield break; }
            loading = new LoadingScreen(art.Fonts);
            var storage = new FileStorage();
            Report("Abriendo las puertas...", 0f);
            yield return null;
            var prefs = Preferences.Load(storage);
            DevSettings.Load(storage);
            Report("Preparando las cartas...", .05f);
            yield return null;
            Exception failure = null;
            try
            {
                for (var rarity = 1; rarity <= 5; rarity++) art.CardFrame(rarity);
                var back = art.CardBack;
            }
            catch (Exception error) { failure = error; }
            if (failure != null) { Fail(failure); yield break; }
            var heroes = new[] { "warrior", "mage", "rogue" };
            for (var i = 0; i < heroes.Length; i++)
            {
                Report("Despertando a los héroes...", .25f + .5f * i / heroes.Length);
                yield return null;
                try { var sheets = art.Hero(heroes[i]); sheets.Frame("idle", 0f, 192, out _); sheets.Frame("idle", 0f, 96, out _); }
                catch (Exception error) { failure = error; }
                if (failure != null) { Fail(failure); yield break; }
            }
            Report("Afinando los sonidos...", .80f);
            yield return null;
            unityAudio = new UnityAudio(gameObject);
            unityAudio.LoadEffects();
            var sound = new SoundPlayer(unityAudio, prefs.SfxVolume, prefs.MusicVolume);
            Report("Preparando la mazmorra...", .90f);
            yield return null;
            try { telemetry = SupabaseTelemetry.Create(gameObject); }      // power telemetry (docs/telemetry.md); null = off
            catch (Exception error) { telemetry = null; Debug.LogWarning("Telemetría desactivada: " + error.Message); }
            try
            {
                Context = new GameContext(canvas, art, sound, prefs, storage) { Data = new GameData(source), Quit = Quit, Telemetry = telemetry };
                if (!UnityEngine.Device.Application.isMobilePlatform && !UnityEngine.Application.isEditor) { Context.IsFullscreen = () => Screen.fullScreen; Context.SetFullscreen = SetFullscreen; }
                Manager = new SceneManager(Context, new MainMenuScene(Context, false, false)); fingers = new FingerInput(Manager);
                canvas.BeginFrame(); Manager.Draw(canvas); canvas.EndFrame(); Graphics.ExecuteCommandBuffer(backend.Commands);
            }
            catch (Exception error) { failure = error; }
            if (failure != null) { Fail(failure); yield break; }
            Report("Encendiendo las antorchas...", .97f);
            yield return null;
            sound.StartMusic();
            Report("Todo listo", 1f);
            yield return null;
            IsReady = true;
        }

        /// <summary>How many texels a canvas pixel gets: the canvas is drawn at a whole multiple of 1280×720 that covers the window and
        /// then reduced to it, so letters and pixel art stay sharp in a 1080p window instead of being stretched from 720p.</summary>
        public static int TargetScale(int width, int height) =>
            Math.Max(1, Math.Min(Device.Small ? 2 : 3, (int)Math.Ceiling(Math.Min(width / (double)Canvas.Width, height / (double)Canvas.Height) - 0.01)));
        private static RenderTexture NewTarget(int scale)
        {
            var rt = new RenderTexture(Canvas.Width * scale, Canvas.Height * scale, 0, RenderTextureFormat.ARGB32)
            { name = "LastWish virtual canvas", filterMode = FilterMode.Bilinear, wrapMode = TextureWrapMode.Clamp, useMipMap = false, hideFlags = HideFlags.HideAndDontSave };
            rt.Create(); return rt;
        }

        private void Fail(Exception error)
        {
            Failed = true;
            Debug.LogException(error);
            Report("No se pudo preparar la aventura.", LoadingProgress);
        }

        /// <summary>LoadingScreen.present: draw the panel now (the next yield shows it).</summary>
        private void Report(string label, float progress)
        {
            LoadingLabel = label; LoadingProgress = progress;
            canvas.BeginFrame(); loading.Draw(canvas, label, progress); canvas.EndFrame();
            Graphics.ExecuteCommandBuffer(backend.Commands);
        }

        /// <summary>The whole screen, or a window of three quarters of it.</summary>
        private static void SetFullscreen(bool full)
        {
            int w = Display.main.systemWidth, h = Display.main.systemHeight;
            if (full) Screen.SetResolution(w, h, FullScreenMode.FullScreenWindow);
            else { var tall = Math.Min(h * 3 / 4, w * 3 / 4 * 9 / 16); Screen.SetResolution(tall * 16 / 9, tall, FullScreenMode.Windowed); }
        }

        private void Update()
        {
            UpdateViewport();
            if (!IsReady || Manager == null) return;
            var dt = Mathf.Min(Time.unscaledDeltaTime, 0.25f);
            unityAudio?.Tick(dt);
            fpsTime += Time.unscaledDeltaTime; fpsFrames++;
            if (fpsTime >= 0.5f) { fps = fpsFrames / fpsTime; fpsTime = 0f; fpsFrames = 0; }
            Context.Fps = fps;
            if (Context.Prefs.FpsLimit != fpsLimit) { fpsLimit = Context.Prefs.FpsLimit; UnityEngine.Application.targetFrameRate = fpsLimit > 0 ? fpsLimit : -1; }
            Context.Time += dt;
            var events = input.Poll(viewport.ToVirtual);
            if (input.MouseMoved && !Device.Small && Time.unscaledTime - touch.LastTouch > 1f) Device.Touch = false;   // a computer with a touch screen: the mouse again
            foreach (var e in events) Manager.HandleEvent(e);
            touch.Poll(fingers, viewport); fingers.Update(dt); keyboard.Update(Manager);
            while (Injected.Count > 0) Manager.HandleEvent(Injected.Dequeue());
            Manager.Update(dt);
            if (!ReferenceEquals(Manager.Top, lastTop)) { lastTop = Manager.Top; viewport.Reset(); }   // another screen is seen whole
            if (Manager.QuitRequested) { Quit(); return; }
            canvas.BeginFrame();
            Manager.Draw(canvas);
            if (Context.Prefs.ShowFps)
            {
                var font = art.Fonts.Get(16); var text = "FPS: " + MathX.Round(fps);
                font.Draw(canvas, text, Canvas.Width - font.Width(text) - 8, 8, new Rgba(255, 220, 50));
            }
            canvas.EndFrame();
            Graphics.ExecuteCommandBuffer(backend.Commands);
        }

        /// <summary>viewport._update: aspect-fit scale and centred offsets (whole pixels).</summary>
        private void UpdateViewport()
        {
            int w = Math.Max(Screen.width, 1), h = Math.Max(Screen.height, 1);
            if (w != lastW || h != lastH)
            {
                lastW = w; lastH = h; viewport.Fit(w, h);
                var texels = TargetScale(w, h);
                if (texels * Canvas.Width != target.width) { var old = target; target = NewTarget(texels); backend.MainTarget = target; old.Release(); Destroy(old); }
            }
            target.filterMode = viewport.Width == target.width && viewport.Height == target.height ? FilterMode.Point : FilterMode.Bilinear;
        }

        /// <summary>viewport.present: the canvas aspect-fit into the window (black bars from the camera clear).
        /// GUI.DrawTexture handles the render-texture orientation of every graphics API (D3D, Metal, GL, Vulkan).</summary>
        private void OnGUI()
        {
            if (UnityEngine.Event.current.type != UnityEngine.EventType.Repaint || viewport.Width <= 0) return;
            GUI.DrawTexture(new Rect(viewport.X, viewport.Y, viewport.Width, viewport.Height), target, ScaleMode.StretchToFill, false);
        }

        /// <summary>A call comes in or the player looks at something else: the finger on the screen is no longer for the game. A phone may forget what was painted on
        /// the graphics card meanwhile, so the faces of the cards are painted again.</summary>
        private void OnApplicationPause(bool paused)
        {
            if (paused) { touch.Cancel(fingers); (Context?.Storage as ILaterStorage)?.Flush(); return; }   // a phone may close it without another word
            if (!Device.Small || !IsReady) return;
            if (!target.IsCreated()) target.Create();
            CardWidget.ForgetFaces(canvas);
        }

        private static void Quit()
        {
#if UNITY_EDITOR
            UnityEditor.EditorApplication.isPlaying = false;
#else
            UnityEngine.Application.Quit();
#endif
        }

        /// <summary>Closing the game (or leaving Play mode): a run still on is saved as "quit" before the process ends.</summary>
        private void OnApplicationQuit()
        {
            try { (Context?.Storage as ILaterStorage)?.Flush(); } catch (Exception error) { Debug.LogWarning("Partida: " + error.Message); }
            try { Manager?.EndSession(); telemetry?.Flush(1500); }
            catch (Exception error) { Debug.LogWarning("Telemetría: " + error.Message); }
        }

        private void OnDestroy()
        {
            Context?.Sound.StopMusic();
            input?.Dispose();
            backend?.Dispose();
            if (target != null) { target.Release(); Destroy(target); }
            if (Instance == this) Instance = null;
        }
    }
}
