using System;
using System.IO;
using System.Linq;
using System.Reflection;
using System.Text;
using UnityEditor;
using UnityEditor.Build;
using UnityEditor.Build.Reporting;
using UnityEngine;

namespace LastWish.Editor
{
    /// <summary>
    /// The game for a phone (user, 2026-12-25): «Last Wish/Crear APK para Android» leaves Builds/Android/UltimoDeseo.apk, to be installed by opening it on the phone. The first time takes
    /// long, because every picture is prepared for Android; then the project goes back to Windows. It goes in two steps because moving the project to Android reloads the editor.
    /// A file called Temp/build-android.request asks for the same without touching the menu, and Logs/android-build.txt says how it went.
    /// </summary>
    public static class AndroidBuild
    {
        public const string ApkPath = "Builds/Android/UltimoDeseo.apk", RequestPath = "Temp/build-android.request", ReportPath = "Logs/android-build.txt";
        private const string Pending = "LastWish.ApkPending", CameFrom = "LastWish.ApkCameFrom";
        private static double nextLook;

        [InitializeOnLoadMethod]
        private static void Watch() { if (!UnityEngine.Application.isBatchMode) EditorApplication.update += Look; }

        private static void Look()
        {
            if (EditorApplication.timeSinceStartup < nextLook) return; nextLook = EditorApplication.timeSinceStartup + 1;
            if (EditorApplication.isCompiling || EditorApplication.isUpdating || EditorApplication.isPlayingOrWillChangePlaymode || BuildPipeline.isBuildingPlayer) return;
            if (File.Exists(RequestPath)) { File.Delete(RequestPath); Begin(); return; }
            if (SessionState.GetBool(Pending, false)) Continue();
        }

        [MenuItem("Last Wish/Crear APK para Android")]
        public static void Begin()
        {
            if (EditorApplication.isPlayingOrWillChangePlaymode) { Report("Detén el juego antes de crear la APK."); return; }
            if (!BuildPipeline.IsBuildTargetSupported(BuildTargetGroup.Android, BuildTarget.Android)) { Report("Falta el módulo de Android de Unity (Unity Hub > Installs > Add modules)."); return; }
            Report("Preparando…");
            SessionState.SetInt(CameFrom, (int)EditorUserBuildSettings.activeBuildTarget); SessionState.SetBool(Pending, true);
            if (EditorUserBuildSettings.activeBuildTarget != BuildTarget.Android && !EditorUserBuildSettings.SwitchActiveBuildTarget(BuildTargetGroup.Android, BuildTarget.Android))
            { SessionState.SetBool(Pending, false); Report("Unity no pudo pasar el proyecto a Android."); }
        }

        private static void Continue()
        {
            SessionState.SetBool(Pending, false);
            try { Configure(); Build(); }
            catch (Exception error) { Debug.LogException(error); Report("Falló: " + error.Message); }
            finally
            {
                var back = (BuildTarget)SessionState.GetInt(CameFrom, (int)BuildTarget.StandaloneWindows64);
                if (back != BuildTarget.Android) EditorUserBuildSettings.SwitchActiveBuildTarget(BuildTargetGroup.Standalone, back);
            }
        }

        private static void Configure()
        {
            var android = NamedBuildTarget.Android;
            PlayerSettings.SetApplicationIdentifier(android, "com.lastwish.ultimodeseo");
            PlayerSettings.SetScriptingBackend(android, ScriptingImplementation.IL2CPP);
            PlayerSettings.SetManagedStrippingLevel(android, ManagedStrippingLevel.Low);
            PlayerSettings.Android.targetArchitectures = AndroidArchitecture.ARM64;
            PlayerSettings.defaultInterfaceOrientation = UIOrientation.AutoRotation;      // lying down, on either side
            PlayerSettings.allowedAutorotateToLandscapeLeft = PlayerSettings.allowedAutorotateToLandscapeRight = true;
            PlayerSettings.allowedAutorotateToPortrait = PlayerSettings.allowedAutorotateToPortraitUpsideDown = false;
            PlayerSettings.Android.autoRotationBehavior = AndroidAutoRotationBehavior.Sensor;   // it turns over with the phone even when the phone has its rotation locked (user, 2026-12-28)
            EditorUserBuildSettings.buildAppBundle = false; EditorUserBuildSettings.exportAsGoogleAndroidProject = false;
            try { Icons(android); } catch (Exception error) { Debug.LogWarning("Icono: " + error.Message); }
            AssetDatabase.SaveAssets();
        }

        /// <summary>El Mago on a violet dusk: the two layers of the new icons and the flat one of the old ones.</summary>
        private static void Icons(NamedBuildTarget android)
        {
            Texture2D Picture(string name) => AssetDatabase.LoadAssetAtPath<Texture2D>("Assets/Icon/" + name + ".png");
            var kinds = AppDomain.CurrentDomain.GetAssemblies().Select(a => a.GetType("UnityEditor.Android.AndroidPlatformIconKind")).FirstOrDefault(t => t != null); if (kinds == null) return;
            foreach (var name in new[] { "Adaptive", "Round", "Legacy" })
            {
                const BindingFlags any = BindingFlags.Static | BindingFlags.Public | BindingFlags.NonPublic;
                if (!((kinds.GetField(name, any)?.GetValue(null) ?? kinds.GetProperty(name, any)?.GetValue(null)) is PlatformIconKind kind)) continue;
                var icons = PlayerSettings.GetPlatformIcons(android, kind);
                foreach (var icon in icons) if (name == "Adaptive") icon.SetTextures(Picture("icon_back"), Picture("icon_front")); else icon.SetTextures(Picture("icon"));
                PlayerSettings.SetPlatformIcons(android, kind, icons);
            }
        }

        private static void Build()
        {
            Directory.CreateDirectory(Path.GetDirectoryName(ApkPath));
            var report = BuildPipeline.BuildPlayer(new BuildPlayerOptions
            { scenes = new[] { ProjectSetup.ScenePath }, locationPathName = ApkPath, target = BuildTarget.Android, targetGroup = BuildTargetGroup.Android, options = BuildOptions.CompressWithLz4HC });
            var says = new StringBuilder(); var s = report.summary;
            says.AppendLine(s.result == BuildResult.Succeeded ? "Lista: " + ApkPath + " (" + new FileInfo(ApkPath).Length / 1000000 + " MB)" : "Falló: " + s.result);
            says.AppendLine("Tiempo: " + s.totalTime + "  ·  errores: " + s.totalErrors + "  ·  avisos: " + s.totalWarnings);
            foreach (var step in report.steps) foreach (var m in step.messages) if (m.type == LogType.Error || m.type == LogType.Exception) says.AppendLine("[" + step.name + "] " + m.content);
            Report(says.ToString());
            if (s.result == BuildResult.Succeeded) EditorUtility.RevealInFinder(ApkPath);
        }

        private static void Report(string text)
        {
            Debug.Log("APK: " + text);
            try { Directory.CreateDirectory("Logs"); File.WriteAllText(ReportPath, DateTime.Now.ToString("s") + "\n" + text + "\n"); } catch (IOException) { }
        }
    }
}
