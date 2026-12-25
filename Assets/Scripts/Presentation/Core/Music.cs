using System.Collections.Generic;
using LastWish.Domain;

namespace LastWish.Presentation
{
    /// <summary>
    /// Which music track plays (user, 2026-11-30): one for the main menu and one for the whole game, with a smooth crossfade
    /// between them. The tracks are Game/Audio/Music/&lt;id&gt;.ogg, made with PixelLab (Tools/PixelLab/pixellab_music.py);
    /// a missing one falls back to the original theme. Screens laid over another one (settings) keep its music.
    /// </summary>
    public static class MusicTracks
    {
        public const string Menu = "menu", Game = "game";

        public static IEnumerable<string> All { get { yield return Menu; yield return Game; } }

        /// <summary>The menu picks its music up where it was left; a run starts the game track from the top.</summary>
        public static bool Resumes(string track) => track == Menu;

        /// <summary>The track of the top-most screen that has one; the menu when none has.</summary>
        public static string For(IReadOnlyList<Scene> stack, RunState run)
        {
            for (var i = stack.Count - 1; i >= 0; i--)
            {
                var track = Of(stack[i]);
                if (track != null) return track;
            }
            return Menu;
        }

        /// <summary>The track of one screen, or null when it keeps the music of the screen below.</summary>
        public static string Of(Scene scene)
        {
            switch (scene)
            {
                case MainMenuScene _: case CharacterSelectScene _: return Menu;
                case SettingsScene _: case DevSettingsScene _: case CollectionScene _: case StartDeckScene _: return null;
                default: return Game;
            }
        }
    }
}
