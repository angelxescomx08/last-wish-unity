using System.IO;
using LastWish.Presentation;
using UnityEditor;
using UnityEngine;

namespace LastWish.Editor
{
    public sealed class PixelArtImporter : AssetPostprocessor
    {
        public override uint GetVersion() => 2;
        private void OnPreprocessTexture()
        {
            if (assetPath.StartsWith("Assets/Icon/")) { Icon((TextureImporter)assetImporter); return; }
            if (!assetPath.StartsWith("Assets/Resources/Game/")) return;
            var importer = (TextureImporter)assetImporter;
            importer.textureType = TextureImporterType.Default;
            importer.textureShape = TextureImporterShape.Texture2D;
            importer.npotScale = TextureImporterNPOTScale.None;
            importer.mipmapEnabled = false;
            importer.isReadable = false;
            // Pixel art is shown with hard edges (nearest); card faces and the card back are smoothscaled in the original, so
            // they sample bilinearly. The Fx masks stay exact, and so do the packs, drawn at whole multiples (PackArt.Fit).
            var cards = assetPath.StartsWith("Assets/Resources/Game/Cards/");
            var exact = assetPath.StartsWith("Assets/Resources/Game/Cards/Placeholder/") || assetPath.StartsWith("Assets/Resources/Game/Cards/Packs/") || assetPath.StartsWith("Assets/Resources/Game/Cards/Fx/mask");
            importer.filterMode = cards && !exact ? FilterMode.Bilinear : FilterMode.Point;
            importer.wrapMode = TextureWrapMode.Clamp;
            importer.maxTextureSize = 8192;
            importer.textureCompression = TextureImporterCompression.Uncompressed;
            importer.alphaIsTransparency = true;
            if (context.selectedBuildTarget == BuildTarget.Android) Phone(importer);
        }
        /// <summary>Only while the project is on Android (Last Wish/Crear APK): on the computer nothing changes, and nothing is imported again.</summary>
        private void Phone(TextureImporter importer)
        {
            var way = PhoneTextures.For(assetPath, File.Exists); if (way == PhoneTextures.Way.Exact) return;
            var settings = importer.GetPlatformTextureSettings("Android");
            settings.overridden = true; settings.maxTextureSize = way == PhoneTextures.Way.Left ? 32 : 8192; settings.format = TextureImporterFormat.ASTC_4x4;
            settings.compressionQuality = 50; importer.SetPlatformTextureSettings(settings);
        }
        private static void Icon(TextureImporter importer)
        {
            importer.textureType = TextureImporterType.Default; importer.npotScale = TextureImporterNPOTScale.None; importer.mipmapEnabled = false; importer.filterMode = FilterMode.Point;
            importer.textureCompression = TextureImporterCompression.Uncompressed; importer.alphaIsTransparency = true; importer.isReadable = true;
        }
        private void OnPreprocessAudio()
        {
            if (!assetPath.StartsWith("Assets/Resources/Game/Audio/")) return;
            var importer = (AudioImporter)assetImporter;
            // the stage tracks (Game/Audio/Music/*.ogg, Tools/PixelLab/pixellab_music.py) stream like the original theme
            var music = assetPath.EndsWith("last_wish_theme.wav") || assetPath.StartsWith("Assets/Resources/Game/Audio/Music/");
            var settings = importer.defaultSampleSettings;
            settings.loadType = music ? AudioClipLoadType.Streaming : AudioClipLoadType.DecompressOnLoad;
            settings.compressionFormat = music ? AudioCompressionFormat.Vorbis : AudioCompressionFormat.PCM;
            settings.quality = .7f;
            importer.defaultSampleSettings = settings;
            importer.forceToMono = !music;
            if (context.selectedBuildTarget == BuildTarget.Android && !music)
            {
                settings.compressionFormat = AudioCompressionFormat.Vorbis; settings.quality = .8f;   // a tenth of the size in the file; in memory they are the same
                importer.SetOverrideSampleSettings("Android", settings);
            }
        }
    }
}
