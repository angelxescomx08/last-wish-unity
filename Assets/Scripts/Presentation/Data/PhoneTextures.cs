using System;
using System.IO;

namespace LastWish.Presentation
{
    /// <summary>
    /// How each picture travels to a phone (Assets/Editor/PixelArtImporter.cs asks). Uncompressed they are 5 GB, which is right on a computer and impossible on a phone:
    /// the big sheets go compressed (ASTC 4×4, a quarter: on pixel art it cannot be told apart), and the sheets that a PixelLab one replaced (kept as the source of the
    /// drawing) do not go at all.
    /// </summary>
    public static class PhoneTextures
    {
        public enum Way { Exact, Compressed, Left }
        public const string Root = "Assets/Resources/Game/";
        private static readonly string[] Sheets = { "Enemies/", "Heroes/", "Cards/Anim/", "Shop/", "Warlock/", "Alchemist/", "Events/" };

        /// <param name="path">Asset path of the picture.</param>
        /// <param name="exists">Whether there is an asset at a path.</param>
        public static Way For(string path, Func<string, bool> exists)
        {
            if (path == null || !path.StartsWith(Root, StringComparison.Ordinal)) return Way.Exact;
            var key = path.Substring(Root.Length); var sheet = false; foreach (var folder in Sheets) sheet |= key.StartsWith(folder, StringComparison.Ordinal);
            return !sheet ? Way.Exact : Replaced(path, exists) ? Way.Left : Way.Compressed;
        }

        /// <summary>"bat_sheet" is replaced when there is a "bat_new_sheet"; "mage_halo_96", when there is a "mage_new_halo_96".</summary>
        private static bool Replaced(string path, Func<string, bool> exists)
        {
            var name = Path.GetFileNameWithoutExtension(path); var end = Path.GetExtension(path); var folder = path.Substring(0, path.Length - name.Length - end.Length);
            if (name.Contains("_new_")) return false;
            for (var i = name.IndexOf('_'); i > 0; i = name.IndexOf('_', i + 1)) if (exists(folder + name.Substring(0, i) + "_new" + name.Substring(i) + end)) return true;
            return false;
        }
    }
}
