using System;
using System.Collections.Generic;
using System.IO;
using LastWish.Presentation;
using UnityEngine;

namespace LastWish.Runtime
{
    /// <summary>Reads the JSON metadata from Resources/Game.</summary>
    public sealed class ResourceAssets : IAssetSource
    {
        private readonly Dictionary<string, string> cache = new Dictionary<string, string>();
        public string ReadText(string key)
        {
            if (cache.TryGetValue(key, out var text)) return text;
            var asset = Resources.Load<TextAsset>("Game/" + key);
            if (asset == null) throw new InvalidOperationException("Missing metadata: " + key);
            cache[key] = text = asset.text;
            Resources.UnloadAsset(asset);
            return text;
        }
    }

    /// <summary>preferences.json, dev_settings.json, run.json and checkpoints under Application.persistentDataPath (atomic writes). What can wait is written by another thread, one file after another: only the last text of each name.</summary>
    public sealed class FileStorage : ILaterStorage
    {
        private readonly string root = UnityEngine.Application.persistentDataPath;   // Unity only says it on its own thread
        private readonly object disk = new object();
        private readonly Dictionary<string, Func<string>> waiting = new Dictionary<string, Func<string>>();
        private bool writing;

        public string Read(string name)
        {
            lock (disk)
            {
                WriteWaiting(name);
                foreach (var path in new[] { Path.Combine(root, name), Path.Combine(root, name + ".bak") })
                {
                    try { if (File.Exists(path) && new FileInfo(path).Length < 64000000) return File.ReadAllText(path); }
                    catch (Exception error) when (error is IOException || error is UnauthorizedAccessException) { Debug.LogWarning("No se pudo leer " + name + ": " + error.Message); }
                }
                return null;
            }
        }
        public void Write(string name, string text)
        {
            lock (disk) { lock (waiting) waiting.Remove(name); Put(name, text); }
        }
        private void Put(string name, string text)
        {
            try
            {
                Directory.CreateDirectory(root);
                var path = Path.Combine(root, name);
                File.WriteAllText(path + ".tmp", text);
                if (File.Exists(path)) File.Replace(path + ".tmp", path, path + ".bak"); else File.Move(path + ".tmp", path);
            }
            catch (Exception error) when (error is IOException || error is UnauthorizedAccessException || error is ArgumentException)
            { Debug.LogWarning("No se pudo guardar " + name + ": " + error.Message); }
        }
        public void Delete(string name)
        {
            lock (disk)
            {
                lock (waiting) waiting.Remove(name);
                try
                {
                    var path = Path.Combine(root, name);
                    if (File.Exists(path)) File.Delete(path);
                    if (File.Exists(path + ".bak")) File.Delete(path + ".bak");
                }
                catch (Exception error) when (error is IOException || error is UnauthorizedAccessException) { Debug.LogWarning("No se pudo borrar " + name + ": " + error.Message); }
            }
        }

        // ------------------------------------------------------------------ in the background
        public void WriteLater(string name, Func<string> text)
        {
            lock (waiting) { waiting[name] = text; if (writing) return; writing = true; }
            System.Threading.Tasks.Task.Run((Action)Drain);
        }
        public void Flush() { while (true) { string next; lock (waiting) next = First(); if (next == null) { lock (disk) { } return; } lock (disk) WriteWaiting(next); } }
        private void Drain()
        {
            while (true)
            {
                string next; lock (waiting) { next = First(); if (next == null) { writing = false; return; } }
                lock (disk) WriteWaiting(next);
            }
        }
        private string First() { foreach (var name in waiting.Keys) return name; return null; }
        /// <summary>Writes now what waits under that name, if it still does (<see cref="disk"/> is held, so nobody deletes the file between). A newer text that comes meanwhile stays waiting.</summary>
        private void WriteWaiting(string name)
        {
            Func<string> text; lock (waiting) { if (!waiting.TryGetValue(name, out text)) return; waiting.Remove(name); }
            try { Put(name, text()); } catch (Exception error) { Debug.LogWarning("No se pudo guardar " + name + ": " + error.Message); }
        }
    }

    /// <summary>pygame.mixer equivalent: 8 effect voices and two streamed music sources that crossfade between the menu
    /// and the game music (<see cref="MusicTracks"/>).</summary>
    public sealed class UnityAudio : IAudioBackend
    {
        /// <summary>Variants of each of <see cref="SoundPlayer.Effects"/> are name_0, name_1… up to the first missing file.</summary>
        private const int MaxVariants = 8;
        /// <summary>Seconds a stopped voice takes to fade out (an instant stop clicks).</summary>
        private const float StopFade = .04f;
        private readonly Dictionary<string, AudioClip[]> clips = new Dictionary<string, AudioClip[]>();
        private readonly AudioSource[] voices;
        private readonly float[] fadeLeft, fadeFrom;
        /// <summary>Seconds of the crossfade between the menu and the game music (both at once, equal-power curves, so the
        /// loudness does not dip in the middle); the first track of the session fades in the same way.</summary>
        private const float MusicFadeIn = 3f, MusicFadeOut = 3f;
        /// <summary>Two music sources, so one track fades in while the other fades out.</summary>
        private readonly AudioSource[] music = new AudioSource[2];
        private readonly float[] musicLevel = new float[2], musicGoal = new float[2];
        private readonly string[] musicTrack = new string[2];
        private readonly Dictionary<string, AudioClip> musicClips = new Dictionary<string, AudioClip>();
        private readonly Dictionary<string, float> musicPositions = new Dictionary<string, float>();
        private AudioClip theme;
        private int active;
        private float musicTarget;
        private readonly System.Diagnostics.Stopwatch clock = System.Diagnostics.Stopwatch.StartNew();

        public UnityAudio(GameObject host)
        {
            voices = new AudioSource[8]; fadeLeft = new float[voices.Length]; fadeFrom = new float[voices.Length];
            for (var i = 0; i < voices.Length; i++) { voices[i] = host.AddComponent<AudioSource>(); voices[i].playOnAwake = false; }
            for (var i = 0; i < music.Length; i++) { music[i] = host.AddComponent<AudioSource>(); music[i].loop = true; music[i].playOnAwake = false; }
        }

        public void LoadEffects()
        {
            foreach (var name in SoundPlayer.Effects) clips[name] = Load(name);
        }
        private static AudioClip[] Load(string name)
        {
            var list = new List<AudioClip>();
            for (var v = 0; v < MaxVariants; v++)
            {
                var clip = Resources.Load<AudioClip>("Game/Audio/" + name + "_" + v);
                if (clip == null) break;
                list.Add(clip);
            }
            return list.ToArray();
        }
        public long Ticks => clock.ElapsedMilliseconds;
        /// <summary>Sounds outside <see cref="SoundPlayer.Effects"/> (Enemies/...) load the first time they are asked for.</summary>
        public int Variants(string name)
        {
            if (string.IsNullOrEmpty(name)) return 0;
            if (!clips.TryGetValue(name, out var list)) clips[name] = list = Load(name);
            return list.Length;
        }
        public int BusyVoices { get { var n = 0; foreach (var v in voices) if (v.isPlaying) n++; return n; } }

        public bool Play(string name, int variant, float volume)
        {
            if (!clips.TryGetValue(name, out var list) || list.Length == 0) return true;
            for (var i = 0; i < voices.Length; i++)
            {
                var voice = voices[i];
                if (voice.isPlaying) continue;
                fadeLeft[i] = 0f;
                voice.clip = list[variant % list.Length]; voice.volume = volume; voice.Play();
                return true;
            }
            return false;
        }

        public void Stop(string name)
        {
            if (!clips.TryGetValue(name, out var list) || list.Length == 0) return;
            for (var i = 0; i < voices.Length; i++)
            {
                if (!voices[i].isPlaying || fadeLeft[i] > 0f || Array.IndexOf(list, voices[i].clip) < 0) continue;
                fadeLeft[i] = StopFade; fadeFrom[i] = voices[i].volume;
            }
        }

        /// <summary>A music track: Game/Audio/Music/&lt;track&gt; (streamed), or the original theme when it is missing.</summary>
        private AudioClip MusicClip(string track)
        {
            if (!musicClips.TryGetValue(track, out var clip))
            {
                clip = Resources.Load<AudioClip>("Game/Audio/Music/" + track);
                if (clip == null)
                {
                    if (theme == null) theme = Resources.Load<AudioClip>("Game/Audio/last_wish_theme");
                    clip = theme;
                }
                musicClips[track] = clip;
            }
            return clip;
        }

        /// <summary>Crossfade: the new track fades in over <see cref="MusicFadeIn"/> s on the free source while the old one
        /// fades out over <see cref="MusicFadeOut"/> s (and remembers where it was, for tracks that resume).</summary>
        public void PlayMusic(string track, float volume, bool resume)
        {
            musicTarget = volume;
            var clip = MusicClip(track);
            if (clip == null) return;
            var current = music[active];
            if (current.isPlaying && current.clip == clip) { musicGoal[active] = 1f; musicTrack[active] = track; return; }
            var next = 1 - active;
            if (current.isPlaying) musicGoal[active] = 0f;
            var source = music[next];
            if (source.isPlaying && source.clip == clip)
            {
                // back to the track that is still fading out (a quick there-and-back): it fades in again from where it is
                musicGoal[next] = 1f; musicTrack[next] = track; active = next; return;
            }
            if (source.isPlaying) FinishMusic(next);
            source.clip = clip; source.volume = 0f; musicLevel[next] = 0f; musicGoal[next] = 1f; musicTrack[next] = track;
            source.Play();
            if (resume && musicPositions.TryGetValue(track, out var at) && at < clip.length - 1f) source.time = at;
            active = next;
        }
        private void FinishMusic(int i)
        {
            if (musicTrack[i] != null && music[i].clip != null) musicPositions[musicTrack[i]] = music[i].time;
            music[i].Stop(); musicLevel[i] = 0f; musicGoal[i] = 0f;
        }
        public void StopMusic() { FinishMusic(0); FinishMusic(1); }
        public void SetMusicVolume(float volume) { musicTarget = volume; }

        /// <summary>The music fades (the menu ↔ game crossfade and the first fade-in) and the short fade of stopped
        /// effects.</summary>
        public void Tick(float dt)
        {
            for (var i = 0; i < voices.Length; i++)
            {
                if (fadeLeft[i] <= 0f) continue;
                fadeLeft[i] -= dt;
                if (fadeLeft[i] > 0f && voices[i].isPlaying) { voices[i].volume = fadeFrom[i] * fadeLeft[i] / StopFade; continue; }
                fadeLeft[i] = 0f; voices[i].Stop();
            }
            for (var i = 0; i < music.Length; i++)
            {
                if (!music[i].isPlaying) continue;
                var rate = dt / (musicGoal[i] > musicLevel[i] ? MusicFadeIn : MusicFadeOut);
                musicLevel[i] = Mathf.MoveTowards(musicLevel[i], musicGoal[i], rate);
                if (musicGoal[i] <= 0f && musicLevel[i] <= 0f) { FinishMusic(i); continue; }
                music[i].volume = musicTarget * Mathf.Sin(musicLevel[i] * Mathf.PI * .5f);
            }
        }
    }
}
