using System.Collections.Generic;
using LastWish.Domain;

namespace LastWish.Presentation
{
    /// <summary>How the roads of a run (Domain <see cref="StrategyPaths"/>) look: the colour of each strategy, that its pack, its machine and its words share. Tools/VfxLab/export_shop_packs.py tints the packs with the same ones.</summary>
    public static class Roads
    {
        private static readonly Dictionary<string, Rgba> Colours = new Dictionary<string, Rgba> {
            ["multi"] = new Rgba(255, 214, 51), ["fuerza"] = new Rgba(250, 94, 70), ["escudo"] = new Rgba(141, 188, 242), ["cura"] = new Rgba(255, 115, 138), ["titan"] = new Rgba(224, 45, 60),
            ["mana"] = new Rgba(77, 130, 255), ["suerte"] = new Rgba(110, 235, 106), ["azar"] = new Rgba(225, 128, 255), ["oro"] = new Rgba(255, 190, 38), ["acaparador"] = new Rgba(235, 157, 89),
            ["sacrificio"] = new Rgba(235, 95, 35), ["crecer"] = new Rgba(154, 230, 87), ["rafaga"] = new Rgba(97, 229, 255), ["mano"] = new Rgba(180, 148, 255), ["males"] = new Rgba(230, 92, 230),
            ["cero"] = new Rgba(171, 245, 235), ["engano"] = new Rgba(162, 92, 242), ["remate"] = new Rgba(242, 73, 73), ["veneno"] = new Rgba(153, 224, 45), ["dagas"] = new Rgba(183, 214, 235),
            ["combo"] = new Rgba(255, 97, 181), ["spoil"] = new Rgba(209, 173, 125), ["falsificadora"] = new Rgba(126, 230, 188), ["elementos"] = new Rgba(255, 145, 71), ["relojeria"] = new Rgba(235, 207, 117),
            ["invierno"] = new Rgba(133, 222, 255), ["fury"] = new Rgba(235, 42, 28), ["endure"] = new Rgba(108, 217, 148), ["martirio"] = new Rgba(209, 59, 104), ["carga"] = new Rgba(255, 243, 71),
            ["legion"] = new Rgba(99, 143, 219), ["grimorio"] = new Rgba(189, 129, 235), ["arsenal"] = new Rgba(151, 180, 209), ["void"] = new Rgba(113, 85, 224), ["deuda"] = new Rgba(109, 118, 242),
            ["salvaje"] = new Rgba(255, 97, 223), ["bestia"] = new Rgba(204, 126, 82), ["singular"] = new Rgba(232, 178, 255),
            // the ones only relics have
            ["chico"] = new Rgba(140, 214, 255), ["robo"] = new Rgba(120, 176, 255), ["golpe"] = new Rgba(255, 120, 84), ["revivir"] = new Rgba(255, 236, 170), ["doradas"] = new Rgba(255, 208, 96), ["reliquias"] = new Rgba(255, 176, 200),
        };
        public static Rgba Color(string road)
        {
            if (StrategyPaths.IsFamily(road)) return NewFormOverlay.LightOf(road.Substring(road.IndexOf(':') + 1));
            return road != null && Colours.TryGetValue(road, out var c) ? c : new Rgba(92, 224, 206);
        }
        /// <summary>The art of a pack (Cards/layout.json, «packs»): the one of its strategy if it is of one.</summary>
        public static string PackKey(Art art, PackTheme theme, string strategy)
        { var key = PackArt.ThemeKey(theme); if (theme != PackTheme.Medida || string.IsNullOrEmpty(strategy)) return key; var own = key + "_" + strategy; return art.PackArt(own).Valid ? own : key; }
        public static string PackKey(Art art, PackOffer offer) => PackKey(art, offer.Definition.Theme, offer.Strategy);
    }
}
