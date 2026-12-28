using System;
using System.Collections.Generic;

namespace LastWish.Presentation
{
    /// <summary>fx/enemy_animator.EnemyFxStyle: particle colours and cue points of one animated enemy (screen px from the anchor).</summary>
    public sealed class EnemyFxStyle
    {
        public Rgba[] Wisp = EnemyAnimator.WispPal, Ecto = EnemyAnimator.EctoPal, Spark = EnemyAnimator.SparkPal, Shreds = EnemyAnimator.VioletPal;
        public Rgba Glow = new Rgba(40, 150, 140);
        public (float x, float y) Chest = (-4, -96), Eyes = (-6, -124), Body = (0, -84), Claw = (-118, -80);
        public int ShadowW = 150;
        public float AmbientRise = 1f;
        public bool AmbientHeavy, Blades;

        /// <summary>The style a sheet brings with it (Tools/SpriteEnemies/export.py measures it): the colours of its light and of its body, and where they come from.</summary>
        internal static EnemyFxStyle Read(System.Collections.Generic.Dictionary<string, object> fx)
        {
            Rgba[] Colors(string key) { var n = Json.Ints(fx.Get(key)); var c = new Rgba[n.Length / 3]; for (var i = 0; i < c.Length; i++) c[i] = new Rgba(n[3 * i], n[3 * i + 1], n[3 * i + 2]); return c; }
            (float x, float y) At(string key) { var n = Json.Ints(fx.Get(key)); return (n[0], n[1]); }
            var light = Colors("light"); var bits = Colors("bits"); var mid = light[light.Length / 2];
            return new EnemyFxStyle { Wisp = light, Ecto = bits, Spark = light, Shreds = bits, Glow = new Rgba(mid.R * 7 / 10, mid.G * 7 / 10, mid.B * 7 / 10), Chest = At("chest"), Eyes = At("eyes"), Body = At("body"), Claw = At("claw"), ShadowW = Json.Int(fx.Get("shadow"), 110), AmbientRise = 0.6f, AmbientHeavy = Json.Int(fx.Get("heavy")) > 0 };
        }
    }

    /// <summary>fx/enemy_animator.EnemyAnimator: plays an enemy sheet by time, with its own pooled particles.</summary>
    public sealed class EnemyAnimator
    {
        private const float MaxDt = 0.1f;
        private const double Tau = Math.PI * 2;
        private static Rgba C(int r, int g, int b) => new Rgba(r, g, b);
        internal static readonly Rgba[] WispPal = { C(150, 255, 230), C(90, 210, 190), C(50, 140, 140), C(26, 70, 80) };
        internal static readonly Rgba[] EctoPal = { C(230, 255, 245), C(130, 235, 215), C(60, 170, 160), C(40, 31, 64) };
        internal static readonly Rgba[] SparkPal = { C(255, 255, 255), C(200, 255, 240), C(110, 220, 200) };
        internal static readonly Rgba[] VioletPal = { C(180, 160, 230), C(116, 98, 160), C(58, 45, 90) };
        private static readonly Rgba[] Tox = { C(236, 255, 160), C(170, 230, 70), C(110, 170, 50), C(60, 100, 30) };
        private static readonly Rgba[] Spore = { C(250, 255, 214), C(226, 236, 150), C(180, 196, 96), C(120, 130, 60) };
        private static readonly Rgba[] CapBits = { C(238, 148, 132), C(178, 52, 84), C(96, 22, 58) };
        private static readonly Rgba[] Ichor = { C(255, 214, 226), C(255, 110, 170), C(214, 54, 96), C(110, 20, 50) };
        private static readonly Rgba[] Chitin = { C(156, 140, 196), C(76, 60, 106), C(34, 26, 54) };
        private static readonly Rgba[] Silk = { C(250, 250, 255), C(220, 220, 236), C(170, 170, 192) };
        private static readonly Rgba[] EmberPal = { C(255, 250, 220), C(255, 214, 130), C(255, 132, 40), C(176, 58, 16) };
        private static readonly Rgba[] Steel = { C(235, 240, 250), C(196, 202, 214), C(134, 142, 160) };
        private static readonly Rgba[] Ash = { C(140, 130, 128), C(92, 86, 84), C(62, 56, 58) };
        private static readonly Rgba[] Acid = { C(236, 255, 170), C(170, 240, 80), C(96, 190, 50), C(40, 110, 30) };
        private static readonly Rgba[] Flesh = { C(250, 236, 214), C(214, 196, 170), C(150, 140, 128), C(86, 80, 90) };
        private static readonly Rgba[] Earth = { C(122, 96, 70), C(84, 62, 46), C(46, 34, 28) };
        private static readonly Rgba[] VioletGlow = { C(240, 220, 255), C(196, 150, 255), C(140, 86, 220), C(70, 40, 120) };
        private static readonly Rgba[] Blood = { C(255, 200, 200), C(230, 70, 80), C(160, 24, 44), C(80, 10, 26) };
        private static readonly Rgba[] Fur = { C(150, 112, 120), C(96, 66, 86), C(54, 36, 52) };
        private static readonly Rgba[] Bone = { C(246, 236, 214), C(210, 190, 160), C(140, 118, 100) };
        private static readonly Rgba[] TealCap = { C(150, 200, 196), C(70, 120, 124), C(34, 62, 70) };
        private static readonly Rgba[] Moss = { C(200, 250, 220), C(120, 220, 170), C(60, 160, 120), C(30, 90, 80) };
        private static readonly Rgba[] Stone = { C(220, 226, 232), C(150, 160, 172), C(96, 104, 120), C(56, 62, 76) };
        private static readonly Rgba[] MossBits = { C(150, 210, 90), C(90, 150, 60), C(50, 90, 40) };
        private static readonly Rgba[] Coins = { C(255, 250, 210), C(255, 214, 90), C(220, 150, 40), C(130, 80, 20) };
        private static readonly Rgba[] Wood = { C(176, 120, 74), C(118, 76, 46), C(66, 40, 26) };
        private static readonly Rgba[] AshFall = { C(255, 212, 118), C(250, 140, 40), C(200, 70, 18), C(78, 72, 72) };
        private static readonly Rgba[] RedBlood = { C(232, 70, 62), C(176, 26, 30), C(110, 12, 18), C(56, 6, 10) };
        private static readonly Rgba[] Hood = { C(138, 54, 50), C(106, 36, 38), C(78, 25, 29), C(34, 12, 16) };
        private static readonly Rgba[] SwampMist = { C(184, 214, 164), C(134, 174, 124), C(92, 130, 96), C(58, 86, 66) };
        private static readonly Rgba[] SwampGoo = { C(182, 246, 100), C(100, 194, 54), C(44, 122, 38), C(22, 64, 30) };
        private static readonly Rgba[] Hex = { C(236, 255, 196), C(182, 246, 100), C(210, 150, 255), C(150, 74, 204) };
        private static readonly Rgba[] Rags = { C(106, 124, 70), C(78, 98, 56), C(58, 76, 48), C(29, 41, 32) };
        private static readonly Rgba[] Grit = { C(176, 174, 169), C(128, 124, 124), C(92, 88, 92), C(60, 56, 62) };
        private static readonly Rgba[] Chips = { C(206, 204, 218), C(138, 135, 157), C(86, 83, 109), C(48, 45, 68) };
        private static readonly Rgba[] Amber = { C(255, 252, 228), C(255, 234, 164), C(255, 192, 74), C(226, 132, 28) };
        private static readonly Rgba[] Flakes = { C(222, 220, 214), C(176, 174, 169), C(124, 122, 119), C(98, 96, 94) };
        private static readonly Rgba[] SteamPal = { C(255, 255, 255), C(232, 242, 252), C(186, 204, 222), C(132, 150, 172) };
        private static readonly Rgba[] FurBlood = { C(200, 146, 100), C(166, 62, 52), C(94, 26, 30), C(36, 9, 13) };
        private static readonly Rgba[] Rage = { C(255, 255, 255), C(255, 170, 90), C(240, 80, 40), C(176, 30, 20) };
        private static readonly Rgba[] Dirt = { C(172, 156, 132), C(130, 112, 92), C(84, 53, 36), C(43, 25, 20) };
        private static readonly Rgba[] Venom = { C(214, 255, 160), C(122, 226, 72), C(44, 140, 52), C(18, 64, 34) };
        private static readonly Rgba[] IchorRed = { C(250, 222, 196), C(184, 92, 78), C(114, 38, 44), C(52, 15, 27) };
        private static readonly Rgba[] GoldPal = { C(255, 244, 198), C(255, 208, 104), C(212, 146, 42), C(146, 86, 22) };
        private static readonly Rgba[] Shell = { C(160, 70, 64), C(78, 23, 34), C(33, 11, 21), C(9, 5, 10) };
        // floor-1 expansion palettes
        private static readonly Rgba[] Feathers = { C(150, 120, 190), C(70, 56, 96), C(34, 26, 50), C(14, 10, 22) };
        private static readonly Rgba[] Carapace = { C(176, 232, 214), C(84, 168, 156), C(176, 124, 58), C(58, 46, 34) };
        private static readonly Rgba[] Gel = { C(255, 214, 246), C(226, 110, 210), C(150, 50, 150), C(70, 20, 80) };
        private static readonly Rgba[] Molt = { C(250, 246, 230), C(222, 214, 190), C(176, 166, 140), C(120, 112, 96) };
        private static readonly Rgba[] Tears = { C(230, 246, 255), C(150, 210, 255), C(80, 140, 230), C(40, 60, 130) };
        // floor-2 expansion palettes
        private static readonly Rgba[] Rune = { C(220, 250, 255), C(120, 230, 255), C(60, 150, 200), C(30, 70, 110) };
        private static readonly Rgba[] Ink = { C(200, 80, 170), C(120, 30, 110), C(50, 14, 60), C(14, 6, 20) };
        private static readonly Rgba[] Prism = { C(255, 140, 140), C(255, 230, 120), C(120, 255, 170), C(130, 190, 255) };
        private static readonly Rgba[] GlassPal = { C(250, 255, 255), C(200, 235, 250), C(130, 180, 215), C(70, 110, 150) };
        private static readonly Rgba[] NecroFire = { C(230, 255, 230), C(120, 255, 150), C(50, 180, 90), C(20, 80, 40) };
        private static readonly Rgba[] Abyss = { C(240, 210, 255), C(170, 110, 255), C(100, 50, 180), C(40, 20, 80) };
        // floor-3 expansion palettes
        private static readonly Rgba[] IceFx = { C(240, 252, 255), C(170, 230, 255), C(90, 160, 210), C(40, 80, 130) };
        private static readonly Rgba[] FrostSteel = { C(210, 226, 242), C(158, 182, 208), C(96, 118, 150), C(44, 58, 80) };
        private static readonly Rgba[] BannerCloth = { C(236, 128, 116), C(206, 76, 76), C(140, 36, 44), C(70, 14, 22) };
        private static readonly Rgba[] BrassPal = { C(255, 236, 170), C(232, 186, 96), C(176, 124, 48), C(100, 64, 24) };
        private static readonly Rgba[] VoidPal = { C(240, 210, 255), C(180, 90, 255), C(100, 40, 170), C(40, 10, 70) };
        private static readonly Rgba[] Snow = { C(255, 255, 255), C(232, 238, 246), C(196, 204, 216), C(150, 160, 176) };
        private static readonly Rgba[] SandPal = { C(250, 232, 170), C(230, 196, 110), C(186, 140, 60), C(120, 84, 30) };
        private static Rgba[] Tail(Rgba[] p) { var r = new Rgba[p.Length - 1]; Array.Copy(p, 1, r, 0, r.Length); return r; }

        public static readonly Dictionary<string, EnemyFxStyle> Styles = new Dictionary<string, EnemyFxStyle>
        {
            // drawn by code in Tools/VfxLab/enemies/wraith.html (points printed by `python Tools/VfxLab/export_enemy_art.py --styles`)
            ["wraith"] = new EnemyFxStyle { Chest = (-3, -74), Eyes = (-11, -123), Body = (0, -71), Claw = (-99, -69), ShadowW = 104 },
            ["mycelid"] = new EnemyFxStyle { Wisp = Spore, Ecto = Tox, Spark = Tox, Shreds = CapBits, Glow = C(60, 120, 30), Chest = (-1, -101), Eyes = (-6, -118), Body = (0, -56), Claw = (-196, -48), ShadowW = 210, AmbientRise = 0.55f },
            ["weaver"] = new EnemyFxStyle { Wisp = Silk, Ecto = Ichor, Spark = Ichor, Shreds = Chitin, Glow = C(120, 24, 70), Chest = (-23, -60), Eyes = (-57, -68), Body = (12, -66), Claw = (-94, -42), ShadowW = 280, AmbientRise = 0.4f, AmbientHeavy = true },
            ["knight"] = new EnemyFxStyle { Wisp = EmberPal, Ecto = EmberPal, Spark = Steel, Shreds = Ash, Glow = C(150, 60, 16), Chest = (-8, -111), Eyes = (-16, -160), Body = (0, -95), Claw = (-184, -77), ShadowW = 154, Blades = true },
            // drawn by code in Tools/VfxLab/enemies/slime.html (points printed by `python Tools/VfxLab/export_enemy_art.py --styles`)
            ["slime"] = new EnemyFxStyle { Wisp = Acid, Ecto = Acid, Spark = Acid, Shreds = Tail(Acid), Glow = C(50, 130, 30), Chest = (-2, -28), Eyes = (-19, -106), Body = (0, -48), Claw = (-110, -4), ShadowW = 150, AmbientRise = 0.5f, AmbientHeavy = true },
            // drawn by code in Tools/VfxLab/enemies/worm.html
            ["worm"] = new EnemyFxStyle { Wisp = Tox, Ecto = Flesh, Spark = Tox, Shreds = Earth, Glow = C(60, 100, 40), Chest = (-3, -52), Eyes = (-16, -113), Body = (0, -48), Claw = (-103, -33), ShadowW = 120, AmbientRise = 0.6f },
            // drawn by code in Tools/VfxLab/enemies/eye.html
            ["eye"] = new EnemyFxStyle { Wisp = VioletGlow, Ecto = Ichor, Spark = VioletGlow, Shreds = Tail(Ichor), Glow = C(100, 40, 150), Chest = (0, -122), Eyes = (-17, -126), Body = (5, -130), Claw = (-180, -96), ShadowW = 80 },
            // drawn by code in Tools/VfxLab/enemies/skull.html
            ["skull"] = new EnemyFxStyle { Wisp = EmberPal, Ecto = EmberPal, Spark = EmberPal, Shreds = Bone, Glow = C(170, 70, 20), Chest = (0, -94), Eyes = (-10, -98), Body = (0, -107), Claw = (-140, -88), ShadowW = 70 },
            // drawn by code in Tools/VfxLab/enemies/<id>.html on the shared kit.js (points printed by `export_enemy_art.py --styles`)
            ["bat"] = new EnemyFxStyle { Wisp = Blood, Ecto = Blood, Spark = Blood, Shreds = Fur, Glow = C(110, 20, 40), Chest = (0, -111), Eyes = (4, -142), Body = (0, -106), Claw = (-68, -94), ShadowW = 100, AmbientRise = 0.7f },
            ["bomb"] = new EnemyFxStyle { Wisp = EmberPal, Ecto = Flesh, Spark = EmberPal, Shreds = TealCap, Glow = C(160, 90, 20), Chest = (-1, -12), Eyes = (-4, -27), Body = (0, -51), Claw = (-90, -24), ShadowW = 110 },
            ["golem"] = new EnemyFxStyle { Wisp = Moss, Ecto = Stone, Spark = Stone, Shreds = MossBits, Glow = C(40, 120, 110), Chest = (-2, -71), Eyes = (-9, -104), Body = (0, -61), Claw = (-129, -73), ShadowW = 150, AmbientRise = 0.5f, AmbientHeavy = true },
            ["acolyte"] = new EnemyFxStyle { Wisp = EmberPal, Ecto = EmberPal, Spark = EmberPal, Shreds = Ash, Glow = C(150, 70, 20), Chest = (-5, -73), Eyes = (-12, -113), Body = (0, -59), Claw = (-105, -53), ShadowW = 110, AmbientHeavy = true },
            ["imp"] = new EnemyFxStyle { Wisp = EmberPal, Ecto = Blood, Spark = EmberPal, Shreds = Tail(Blood), Glow = C(160, 50, 20), Chest = (-2, -99), Eyes = (-10, -127), Body = (0, -99), Claw = (-148, -86), ShadowW = 84 },
            ["mimic"] = new EnemyFxStyle { Wisp = Coins, Ecto = Blood, Spark = Coins, Shreds = Wood, Glow = C(150, 110, 30), Chest = (-10, -37), Eyes = (-12, -55), Body = (0, -34), Claw = (-105, -48), ShadowW = 140, AmbientRise = 0.4f, AmbientHeavy = true },
            ["executioner"] = new EnemyFxStyle { Wisp = AshFall, Ecto = RedBlood, Spark = EmberPal, Shreds = Hood, Glow = C(150, 40, 20), Chest = (-8, -106), Eyes = (-15, -144), Body = (0, -84), Claw = (-141, -36), ShadowW = 140, AmbientRise = 0.5f, AmbientHeavy = true },
            ["hag"] = new EnemyFxStyle { Wisp = SwampMist, Ecto = SwampGoo, Spark = Hex, Shreds = Rags, Glow = C(60, 130, 40), Chest = (-6, -96), Eyes = (-13, -134), Body = (-2, -59), Claw = (-212, -103), ShadowW = 154, AmbientRise = 0.5f },
            ["gargoyle"] = new EnemyFxStyle { Wisp = Grit, Ecto = Chips, Spark = Amber, Shreds = Flakes, Glow = C(150, 100, 30), Chest = (-9, -89), Eyes = (-33, -112), Body = (0, -70), Claw = (-111, -80), ShadowW = 168, AmbientRise = 0.5f, AmbientHeavy = true },
            ["minotaur"] = new EnemyFxStyle { Wisp = SteamPal, Ecto = FurBlood, Spark = Rage, Shreds = Dirt, Glow = C(150, 40, 20), Chest = (-16, -118), Eyes = (-47, -141), Body = (-3, -99), Claw = (-128, -100), ShadowW = 154, AmbientRise = 0.5f, AmbientHeavy = true },
            ["scorpion"] = new EnemyFxStyle { Wisp = Venom, Ecto = IchorRed, Spark = GoldPal, Shreds = Shell, Glow = C(50, 130, 40), Chest = (-37, -33), Eyes = (-50, -39), Body = (0, -35), Claw = (-152, -30), ShadowW = 238, AmbientRise = 0.5f, AmbientHeavy = true },
            ["rat"] = new EnemyFxStyle { Wisp = Fur, Ecto = Blood, Spark = Blood, Shreds = Fur, Glow = C(110, 20, 40), Chest = (-12, -24), Eyes = (-35, -25), Body = (4, -22), Claw = (-96, -12), ShadowW = 100, AmbientRise = 0.7f },
            ["larva"] = new EnemyFxStyle { Wisp = Flesh, Ecto = Tox, Spark = Tox, Shreds = Tail(Flesh), Glow = C(90, 110, 40), Chest = (-12, -20), Eyes = (-33, -17), Body = (4, -16), Claw = (-70, -12), ShadowW = 90, AmbientRise = 0.6f },
            ["viper"] = new EnemyFxStyle { Wisp = Venom, Ecto = Venom, Spark = Venom, Shreds = Tail(Venom), Glow = C(50, 130, 40), Chest = (-21, -43), Eyes = (-23, -82), Body = (4, -20), Claw = (-102, -42), ShadowW = 104, AmbientRise = 0.7f },
            ["ooze_small"] = new EnemyFxStyle { Wisp = Gel, Ecto = Gel, Spark = VioletGlow, Shreds = Tail(Gel), Glow = C(140, 40, 120), Chest = (-4, -20), Eyes = (-16, -24), Body = (0, -16), Claw = (-78, 0), ShadowW = 112, AmbientRise = 0.5f },
            ["ooze"] = new EnemyFxStyle { Wisp = Gel, Ecto = Gel, Spark = VioletGlow, Shreds = Bone, Glow = C(140, 40, 120), Chest = (-4, -29), Eyes = (-18, -39), Body = (0, -24), Claw = (-105, 2), ShadowW = 180, AmbientRise = 0.5f, AmbientHeavy = true },
            ["beetle"] = new EnemyFxStyle { Wisp = Carapace, Ecto = Acid, Spark = Steel, Shreds = Carapace, Glow = C(40, 120, 110), Chest = (-36, -34), Eyes = (-57, -27), Body = (0, -34), Claw = (-94, -67), ShadowW = 154, AmbientRise = 0.5f, AmbientHeavy = true },
            ["bonehog"] = new EnemyFxStyle { Wisp = Bone, Ecto = Blood, Spark = Bone, Shreds = Tail(Bone), Glow = C(130, 40, 40), Chest = (-16, -30), Eyes = (-33, -24), Body = (4, -32), Claw = (-84, -38), ShadowW = 140, AmbientRise = 1f },
            ["broodmother"] = new EnemyFxStyle { Wisp = Tox, Ecto = Flesh, Spark = Tox, Shreds = Tail(Flesh), Glow = C(90, 120, 40), Chest = (-8, -38), Eyes = (-34, -38), Body = (28, -46), Claw = (-140, -52), ShadowW = 168, AmbientRise = 0.6f, AmbientHeavy = true },
            ["crow"] = new EnemyFxStyle { Wisp = Feathers, Ecto = Blood, Spark = VioletGlow, Shreds = Feathers, Glow = C(80, 30, 110), Chest = (-12, -64), Eyes = (-23, -98), Body = (0, -60), Claw = (-80, -57), ShadowW = 112, AmbientRise = 0.7f },
            ["toad"] = new EnemyFxStyle { Wisp = SwampMist, Ecto = SwampGoo, Spark = SwampGoo, Shreds = Tail(SwampGoo), Glow = C(60, 130, 40), Chest = (-25, -27), Eyes = (-35, -50), Body = (0, -24), Claw = (-157, -23), ShadowW = 196, AmbientRise = 0.5f, AmbientHeavy = true },
            ["ratking"] = new EnemyFxStyle { Wisp = Coins, Ecto = Blood, Spark = GoldPal, Shreds = Fur, Glow = C(150, 110, 30), Chest = (-16, -84), Eyes = (-40, -125), Body = (-4, -66), Claw = (-132, -81), ShadowW = 210, AmbientRise = 0.5f, AmbientHeavy = true },
            ["colossus"] = new EnemyFxStyle { Wisp = EmberPal, Ecto = Steel, Spark = EmberPal, Shreds = Ash, Glow = C(170, 70, 20), Chest = (-10, -115), Eyes = (-17, -156), Body = (0, -96), Claw = (-166, -14), ShadowW = 182, AmbientRise = 0.5f, AmbientHeavy = true },
            ["duelist"] = new EnemyFxStyle { Wisp = WispPal, Ecto = EctoPal, Spark = SparkPal, Shreds = Steel, Glow = C(40, 150, 140), Chest = (-6, -115), Eyes = (-13, -156), Body = (-1, -95), Claw = (-198, -113), ShadowW = 154, AmbientRise = 1f },
            ["inquisitor"] = new EnemyFxStyle { Wisp = AshFall, Ecto = RedBlood, Spark = EmberPal, Shreds = Hood, Glow = C(160, 50, 20), Chest = (-8, -130), Eyes = (-12, -167), Body = (0, -95), Claw = (-144, -111), ShadowW = 196, AmbientRise = 0.5f, AmbientHeavy = true },
            ["serpent"] = new EnemyFxStyle { Wisp = Venom, Ecto = Amber, Spark = GoldPal, Shreds = Molt, Glow = C(50, 130, 40), Chest = (-46, -82), Eyes = (-51, -165), Body = (8, -38), Claw = (-208, -91), ShadowW = 238, AmbientRise = 0.5f, AmbientHeavy = true },
            ["gravedigger"] = new EnemyFxStyle { Wisp = Dirt, Ecto = Earth, Spark = Amber, Shreds = Wood, Glow = C(150, 100, 30), Chest = (-17, -112), Eyes = (-30, -149), Body = (-5, -94), Claw = (-161, -62), ShadowW = 154, AmbientRise = 0.5f, AmbientHeavy = true },
            ["mourner"] = new EnemyFxStyle { Wisp = Tears, Ecto = VioletGlow, Spark = Tears, Shreds = VioletPal, Glow = C(90, 60, 160), Chest = (-9, -133), Eyes = (-23, -175), Body = (-2, -119), Claw = (-106, -105), ShadowW = 126, AmbientRise = 1f },
            // floor-1 expansion (points printed by `python Tools/GenerateEnemyArt.py --styles`)
            // floor-2 expansion (points printed by `python Tools/GenerateEnemyArtFloor2.py --styles`)
            ["sentinel"] = new EnemyFxStyle { Wisp = Rune, Ecto = Stone, Spark = Rune, Shreds = Chips, Glow = C(40, 140, 170), Chest = (-7, -96), Eyes = (-8, -144), Body = (-1, -86), Claw = (-75, -101), ShadowW = 126, AmbientRise = 0.5f, AmbientHeavy = true },
            ["zealot"] = new EnemyFxStyle { Wisp = Abyss, Ecto = Blood, Spark = Abyss, Shreds = Tail(Abyss), Glow = C(90, 40, 140), Chest = (-7, -66), Eyes = (-22, -101), Body = (-2, -53), Claw = (-96, -71), ShadowW = 91, AmbientRise = 0.7f },
            ["shade"] = new EnemyFxStyle { Wisp = Ink, Ecto = Ink, Spark = Ichor, Shreds = Tail(Ink), Glow = C(120, 20, 90), Chest = (-5, -94), Eyes = (-28, -123), Body = (8, -68), Claw = (-91, -69), ShadowW = 84, AmbientRise = 1f },
            ["leech"] = new EnemyFxStyle { Wisp = Blood, Ecto = Blood, Spark = Blood, Shreds = Tail(Blood), Glow = C(120, 20, 30), Chest = (-12, -30), Eyes = (-55, -25), Body = (8, -22), Claw = (-113, -42), ShadowW = 182, AmbientRise = 0.5f, AmbientHeavy = true },
            ["troll"] = new EnemyFxStyle { Wisp = Moss, Ecto = Blood, Spark = Bone, Shreds = MossBits, Glow = C(60, 110, 50), Chest = (-28, -81), Eyes = (-59, -101), Body = (-12, -72), Claw = (-63, -65), ShadowW = 126, AmbientRise = 0.5f, AmbientHeavy = true },
            ["illusionist"] = new EnemyFxStyle { Wisp = Prism, Ecto = VioletGlow, Spark = Prism, Shreds = Tail(Prism), Glow = C(140, 60, 150), Chest = (-2, -64), Eyes = (-10, -96), Body = (0, -46), Claw = (-46, -88), ShadowW = 84, AmbientRise = 0.8f },
            ["illusion"] = new EnemyFxStyle { Wisp = VioletGlow, Ecto = VioletGlow, Spark = SparkPal, Shreds = Tail(VioletGlow), Glow = C(120, 100, 170), Chest = (-2, -58), Eyes = (-9, -87), Body = (0, -42), Claw = (-45, -42), ShadowW = 77, AmbientRise = 0.9f },
            ["skeleton"] = new EnemyFxStyle { Wisp = NecroFire, Ecto = Bone, Spark = Bone, Shreds = Bone, Glow = C(60, 130, 70), Chest = (-5, -71), Eyes = (-14, -99), Body = (-1, -59), Claw = (-91, -55), ShadowW = 84, AmbientRise = 0.6f },
            ["shard"] = new EnemyFxStyle { Wisp = GlassPal, Ecto = GlassPal, Spark = SparkPal, Shreds = Tail(GlassPal), Glow = C(100, 150, 200), Chest = (0, -68), Eyes = (7, -66), Body = (0, -64), Claw = (-89, -54), ShadowW = 63, AmbientRise = 0.8f },
            ["paladin"] = new EnemyFxStyle { Wisp = AshFall, Ecto = RedBlood, Spark = GoldPal, Shreds = Steel, Glow = C(150, 100, 30), Chest = (-8, -104), Eyes = (-16, -146), Body = (-1, -88), Claw = (-146, -103), ShadowW = 126, AmbientRise = 0.5f, AmbientHeavy = true },
            ["countess"] = new EnemyFxStyle { Wisp = Blood, Ecto = RedBlood, Spark = Blood, Shreds = Fur, Glow = C(140, 20, 40), Chest = (-3, -101), Eyes = (-11, -143), Body = (0, -64), Claw = (-90, -110), ShadowW = 112, AmbientRise = 0.6f },
            ["highpriest"] = new EnemyFxStyle { Wisp = Abyss, Ecto = Abyss, Spark = Abyss, Shreds = Hood, Glow = C(100, 50, 170), Chest = (-2, -82), Eyes = (-13, -121), Body = (0, -57), Claw = (-57, -109), ShadowW = 112, AmbientRise = 0.5f, AmbientHeavy = true },
            ["necromancer"] = new EnemyFxStyle { Wisp = NecroFire, Ecto = Bone, Spark = NecroFire, Shreds = Rags, Glow = C(50, 140, 70), Chest = (-10, -86), Eyes = (-25, -133), Body = (-2, -60), Claw = (-88, -112), ShadowW = 126, AmbientRise = 0.5f, AmbientHeavy = true },
            ["hydra"] = new EnemyFxStyle { Wisp = Tears, Ecto = Acid, Spark = Acid, Shreds = Tail(Moss), Glow = C(40, 120, 110), Chest = (0, -62), Eyes = (-144, -79), Body = (28, -30), Claw = (-229, -60), ShadowW = 364, AmbientRise = 0.4f, AmbientHeavy = true },
            ["mirrorqueen"] = new EnemyFxStyle { Wisp = GlassPal, Ecto = VioletGlow, Spark = Prism, Shreds = Tail(GlassPal), Glow = C(110, 90, 190), Chest = (-3, -94), Eyes = (-10, -131), Body = (0, -53), Claw = (-69, -65), ShadowW = 154, AmbientRise = 0.8f },
            // floor-3 expansion (points printed by `python Tools/GenerateEnemyArtFloor3.py --styles`)
            ["bannerman"] = new EnemyFxStyle { Wisp = Snow, Ecto = BannerCloth, Spark = IceFx, Shreds = FrostSteel, Glow = C(60, 110, 170), Chest = (-6, -75), Eyes = (-11, -110), Body = (-1, -67), Claw = (-174, -101), ShadowW = 91, AmbientRise = 0.6f },
            ["barbarian"] = new EnemyFxStyle { Wisp = Snow, Ecto = Blood, Spark = IceFx, Shreds = Fur, Glow = C(150, 60, 40), Chest = (-8, -91), Eyes = (-17, -130), Body = (-2, -77), Claw = (-131, -77), ShadowW = 105, AmbientRise = 0.5f, AmbientHeavy = true },
            ["voidmage"] = new EnemyFxStyle { Wisp = VoidPal, Ecto = VoidPal, Spark = VoidPal, Shreds = Tail(VoidPal), Glow = C(100, 40, 170), Chest = (-5, -65), Eyes = (-17, -101), Body = (-1, -47), Claw = (-113, -100), ShadowW = 91, AmbientRise = 0.8f },
            ["frosthunter"] = new EnemyFxStyle { Wisp = Snow, Ecto = Blood, Spark = IceFx, Shreds = Fur, Glow = C(70, 130, 180), Chest = (-6, -73), Eyes = (-13, -109), Body = (-1, -65), Claw = (-61, -74), ShadowW = 84, AmbientRise = 0.6f },
            ["frostwisp"] = new EnemyFxStyle { Wisp = IceFx, Ecto = IceFx, Spark = Snow, Shreds = Tail(IceFx), Glow = C(90, 160, 210), Chest = (-4, -92), Eyes = (-17, -115), Body = (4, -60), Claw = (-68, -100), ShadowW = 70, AmbientRise = 1f },
            ["tinkerer"] = new EnemyFxStyle { Wisp = SteamPal, Ecto = Blood, Spark = BrassPal, Shreds = Tail(BrassPal), Glow = C(170, 120, 40), Chest = (-7, -64), Eyes = (-16, -98), Body = (-2, -56), Claw = (-98, -34), ShadowW = 91, AmbientRise = 0.6f },
            ["automaton"] = new EnemyFxStyle { Wisp = SteamPal, Ecto = BrassPal, Spark = BrassPal, Shreds = Tail(BrassPal), Glow = C(170, 120, 40), Chest = (-5, -56), Eyes = (-11, -86), Body = (0, -49), Claw = (-61, -54), ShadowW = 70, AmbientRise = 0.6f },
            ["squire"] = new EnemyFxStyle { Wisp = Snow, Ecto = Blood, Spark = Steel, Shreds = FrostSteel, Glow = C(60, 110, 170), Chest = (-6, -64), Eyes = (-12, -94), Body = (-1, -58), Claw = (-119, -63), ShadowW = 77, AmbientRise = 0.6f },
            ["phylactery"] = new EnemyFxStyle { Wisp = IceFx, Ecto = IceFx, Spark = IceFx, Shreds = Tail(IceFx), Glow = C(90, 170, 220), Chest = (0, -64), Eyes = (1, -103), Body = (0, -60), Claw = (-93, -102), ShadowW = 63, AmbientRise = 0.9f },
            ["commander"] = new EnemyFxStyle { Wisp = Snow, Ecto = RedBlood, Spark = IceFx, Shreds = BannerCloth, Glow = C(60, 110, 170), Chest = (-7, -104), Eyes = (-15, -147), Body = (-1, -88), Claw = (-183, -101), ShadowW = 126, AmbientRise = 0.5f, AmbientHeavy = true },
            ["wendigo"] = new EnemyFxStyle { Wisp = Snow, Ecto = RedBlood, Spark = IceFx, Shreds = Bone, Glow = C(120, 40, 50), Chest = (-16, -119), Eyes = (-39, -150), Body = (-7, -108), Claw = (-116, -73), ShadowW = 119, AmbientRise = 0.5f, AmbientHeavy = true },
            ["chronomancer"] = new EnemyFxStyle { Wisp = SandPal, Ecto = VioletGlow, Spark = GoldPal, Shreds = Tail(SandPal), Glow = C(170, 140, 60), Chest = (-4, -80), Eyes = (-13, -119), Body = (-1, -51), Claw = (-49, -106), ShadowW = 112, AmbientRise = 0.7f },
            ["lichking"] = new EnemyFxStyle { Wisp = IceFx, Ecto = Bone, Spark = IceFx, Shreds = Tail(IceFx), Glow = C(80, 150, 210), Chest = (-3, -101), Eyes = (-16, -145), Body = (-1, -62), Claw = (-65, -131), ShadowW = 154, AmbientRise = 0.5f, AmbientHeavy = true },
            ["clockmaker"] = new EnemyFxStyle { Wisp = SteamPal, Ecto = BrassPal, Spark = BrassPal, Shreds = Wood, Glow = C(170, 120, 40), Chest = (0, -97), Eyes = (-11, -145), Body = (0, -80), Claw = (-222, -103), ShadowW = 112, AmbientRise = 0.5f, AmbientHeavy = true },
            ["frostdragon"] = new EnemyFxStyle { Wisp = Snow, Ecto = IceFx, Spark = IceFx, Shreds = Tail(IceFx), Glow = C(80, 150, 210), Chest = (-32, -88), Eyes = (-110, -154), Body = (0, -83), Claw = (-122, -49), ShadowW = 182, AmbientRise = 0.4f, AmbientHeavy = true },
            // the variety enemies, drawn in the user's sprite editor (Tools/SpriteEnemies)
            ["candle"] = new EnemyFxStyle { Wisp = EmberPal, Ecto = Bone, Spark = EmberPal, Shreds = Bone, Glow = C(170, 90, 30), Chest = (-4, -40), Eyes = (-8, -76), Body = (0, -46), Claw = (-110, -46), ShadowW = 96, AmbientRise = 0.8f },
            ["hand"] = new EnemyFxStyle { Wisp = Coins, Ecto = Blood, Spark = Coins, Shreds = Tail(Flesh), Glow = C(150, 110, 30), Chest = (-2, -52), Eyes = (-6, -58), Body = (0, -44), Claw = (-116, -34), ShadowW = 126, AmbientRise = 0.4f, AmbientHeavy = true },
            ["jellyfish"] = new EnemyFxStyle { Wisp = Tears, Ecto = VioletGlow, Spark = Tears, Shreds = Tail(Prism), Glow = C(60, 140, 230), Chest = (0, -92), Eyes = (-6, -106), Body = (0, -70), Claw = (-136, -80), ShadowW = 78, AmbientRise = 0.8f },
            ["voodoo"] = new EnemyFxStyle { Wisp = Rags, Ecto = Blood, Spark = Ichor, Shreds = Bone, Glow = C(150, 30, 70), Chest = (-8, -46), Eyes = (-4, -96), Body = (0, -44), Claw = (-150, -56), ShadowW = 84, AmbientRise = 0.5f, AmbientHeavy = true },
            ["snowman"] = new EnemyFxStyle { Wisp = Snow, Ecto = Snow, Spark = IceFx, Shreds = Snow, Glow = C(80, 150, 210), Chest = (0, -70), Eyes = (-12, -110), Body = (0, -52), Claw = (-136, -44), ShadowW = 112, AmbientRise = 0.5f, AmbientHeavy = true },
            ["grimoire"] = new EnemyFxStyle { Wisp = VoidPal, Ecto = VoidPal, Spark = VioletGlow, Shreds = Bone, Glow = C(130, 70, 220), Chest = (-22, -72), Eyes = (-14, -112), Body = (-6, -78), Claw = (-134, -70), ShadowW = 104, AmbientRise = 0.8f },
            ["glassgolem"] = new EnemyFxStyle { Wisp = EmberPal, Ecto = GlassPal, Spark = GlassPal, Shreds = GlassPal, Glow = C(190, 90, 30), Chest = (0, -74), Eyes = (-14, -130), Body = (0, -64), Claw = (-124, -18), ShadowW = 104, AmbientRise = 0.6f },
            ["bombard"] = new EnemyFxStyle { Wisp = SteamPal, Ecto = EmberPal, Spark = EmberPal, Shreds = BrassPal, Glow = C(190, 90, 30), Chest = (-4, -66), Eyes = (-46, -94), Body = (0, -52), Claw = (-150, -58), ShadowW = 116, AmbientRise = 0.6f },
            // the horde, drawn in the user's sprite editor too (points measured on the exported sheets)
            ["scarecrow"] = new EnemyFxStyle { Wisp = Feathers, Ecto = Wood, Spark = Feathers, Shreds = Wood, Glow = C(170, 100, 30), Chest = (-6, -110), Eyes = (-8, -140), Body = (-2, -96), Claw = (-144, -22), ShadowW = 97, AmbientRise = 0.5f, AmbientHeavy = true },
            ["totem"] = new EnemyFxStyle { Wisp = Tears, Ecto = Wood, Spark = EmberPal, Shreds = Wood, Glow = C(180, 90, 30), Chest = (0, -102), Eyes = (4, -128), Body = (-2, -92), Claw = (-138, -82), ShadowW = 60, AmbientRise = 0.5f, AmbientHeavy = true },
            ["cat"] = new EnemyFxStyle { Wisp = WispPal, Ecto = Fur, Spark = WispPal, Shreds = Fur, Glow = C(40, 150, 140), Chest = (-26, -62), Eyes = (-56, -70), Body = (4, -68), Claw = (-148, -96), ShadowW = 80, AmbientRise = 0.7f },
            ["plaguedoctor"] = new EnemyFxStyle { Wisp = SwampMist, Ecto = Venom, Spark = Venom, Shreds = Hood, Glow = C(60, 150, 50), Chest = (0, -126), Eyes = (10, -168), Body = (-10, -100), Claw = (-266, -108), ShadowW = 83, AmbientRise = 0.6f },
            ["oak"] = new EnemyFxStyle { Wisp = MossBits, Ecto = Wood, Spark = Amber, Shreds = Wood, Glow = C(170, 110, 30), Chest = (-10, -106), Eyes = (-12, -106), Body = (-8, -122), Claw = (-206, -14), ShadowW = 163, AmbientRise = 0.5f, AmbientHeavy = true },
            ["ferryman"] = new EnemyFxStyle { Wisp = WispPal, Ecto = Rags, Spark = WispPal, Shreds = Wood, Glow = C(40, 150, 150), Chest = (-16, -102), Eyes = (-22, -152), Body = (-8, -68), Claw = (-244, -58), ShadowW = 161, AmbientRise = 0.6f, AmbientHeavy = true },
            ["anglerfish"] = new EnemyFxStyle { Wisp = Tears, Ecto = Blood, Spark = Amber, Shreds = Tears, Glow = C(190, 130, 40), Chest = (-6, -90), Eyes = (-14, -104), Body = (4, -90), Claw = (-138, -84), ShadowW = 86, AmbientRise = 0.7f },
            ["siren"] = new EnemyFxStyle { Wisp = Tears, Ecto = Blood, Spark = Tears, Shreds = Moss, Glow = C(60, 140, 190), Chest = (0, -106), Eyes = (-10, -146), Body = (10, -80), Claw = (-150, -60), ShadowW = 129, AmbientRise = 0.7f },
            ["tombturtle"] = new EnemyFxStyle { Wisp = SwampMist, Ecto = Moss, Spark = WispPal, Shreds = Stone, Glow = C(60, 150, 120), Chest = (-68, -58), Eyes = (-132, -74), Body = (-2, -56), Claw = (-226, -56), ShadowW = 190, AmbientRise = 0.4f, AmbientHeavy = true },
            ["kraken"] = new EnemyFxStyle { Wisp = Tears, Ecto = Ink, Spark = Tears, Shreds = Ink, Glow = C(60, 120, 190), Chest = (8, -60), Eyes = (8, -54), Body = (10, -82), Claw = (-308, -34), ShadowW = 190, AmbientRise = 0.5f, AmbientHeavy = true },
            ["walrus"] = new EnemyFxStyle { Wisp = Snow, Ecto = Blood, Spark = IceFx, Shreds = Fur, Glow = C(80, 150, 210), Chest = (-34, -58), Eyes = (-64, -76), Body = (-4, -56), Claw = (-184, -44), ShadowW = 161, AmbientRise = 0.5f, AmbientHeavy = true },
            ["hourglass"] = new EnemyFxStyle { Wisp = SandPal, Ecto = SandPal, Spark = Amber, Shreds = BrassPal, Glow = C(190, 140, 50), Chest = (-2, -88), Eyes = (0, -104), Body = (-2, -86), Claw = (-134, -86), ShadowW = 75, AmbientRise = 0.6f },
            ["frostowl"] = new EnemyFxStyle { Wisp = Snow, Ecto = IceFx, Spark = IceFx, Shreds = Snow, Glow = C(80, 150, 210), Chest = (-4, -120), Eyes = (-8, -148), Body = (2, -108), Claw = (-170, -160), ShadowW = 190, AmbientRise = 0.7f },
            ["bonemammoth"] = new EnemyFxStyle { Wisp = Snow, Ecto = Bone, Spark = IceFx, Shreds = Bone, Glow = C(80, 150, 210), Chest = (-58, -100), Eyes = (-98, -120), Body = (-18, -94), Claw = (-230, -134), ShadowW = 190, AmbientRise = 0.5f, AmbientHeavy = true },
            ["oldwinter"] = new EnemyFxStyle { Wisp = Snow, Ecto = IceFx, Spark = IceFx, Shreds = Snow, Glow = C(80, 160, 230), Chest = (-4, -118), Eyes = (-6, -164), Body = (-2, -88), Claw = (-250, -24), ShadowW = 190, AmbientRise = 0.6f, AmbientHeavy = true },
            ["demondie"] = new EnemyFxStyle { Wisp = EmberPal, Ecto = Bone, Spark = EmberPal, Shreds = Bone, Glow = C(190, 90, 30), Chest = (6, -82), Eyes = (10, -100), Body = (4, -78), Claw = (-192, -16), ShadowW = 86, AmbientRise = 0.8f },
            ["djinn"] = new EnemyFxStyle { Wisp = VioletGlow, Ecto = VioletGlow, Spark = GoldPal, Shreds = GoldPal, Glow = C(130, 70, 220), Chest = (-6, -142), Eyes = (-12, -186), Body = (2, -112), Claw = (-156, -116), ShadowW = 78, AmbientRise = 0.8f },
            ["ironcentipede"] = new EnemyFxStyle { Wisp = EmberPal, Ecto = EmberPal, Spark = EmberPal, Shreds = Steel, Glow = C(190, 90, 30), Chest = (-56, -94), Eyes = (-76, -126), Body = (-34, -76), Claw = (-274, -58), ShadowW = 148, AmbientRise = 0.6f },
            ["hellengine"] = new EnemyFxStyle { Wisp = SteamPal, Ecto = Steel, Spark = EmberPal, Shreds = Steel, Glow = C(190, 90, 30), Chest = (-30, -82), Eyes = (-74, -96), Body = (16, -84), Claw = (-220, -14), ShadowW = 190, AmbientRise = 0.7f, AmbientHeavy = true },
            ["bronzebull"] = new EnemyFxStyle { Wisp = SteamPal, Ecto = BrassPal, Spark = EmberPal, Shreds = BrassPal, Glow = C(190, 100, 30), Chest = (-64, -112), Eyes = (-116, -136), Body = (-12, -104), Claw = (-246, -190), ShadowW = 163, AmbientRise = 0.6f, AmbientHeavy = true },
            ["mannequin"] = new EnemyFxStyle { Wisp = VioletPal, Ecto = Bone, Spark = VioletGlow, Shreds = Wood, Glow = C(130, 70, 200), Chest = (-10, -124), Eyes = (-18, -168), Body = (-2, -96), Claw = (-194, -108), ShadowW = 60, AmbientRise = 0.5f },
            ["abyssswarm"] = new EnemyFxStyle { Wisp = Abyss, Ecto = Ichor, Spark = Ichor, Shreds = Abyss, Glow = C(170, 40, 140), Chest = (0, -116), Eyes = (6, -126), Body = (-4, -120), Claw = (-218, -32), ShadowW = 60, AmbientRise = 0.8f },
            ["gelcube"] = new EnemyFxStyle { Wisp = Moss, Ecto = Acid, Spark = Acid, Shreds = Bone, Glow = C(40, 160, 110), Chest = (-10, -66), Eyes = (-22, -80), Body = (4, -66), Claw = (-204, -74), ShadowW = 124, AmbientRise = 0.6f },
            ["fallenstar"] = new EnemyFxStyle { Wisp = EmberPal, Ecto = EmberPal, Spark = EmberPal, Shreds = Grit, Glow = C(200, 80, 30), Chest = (-2, -92), Eyes = (-2, -106), Body = (-2, -94), Claw = (-182, -54), ShadowW = 75, AmbientRise = 0.9f },
            ["taxdemon"] = new EnemyFxStyle { Wisp = Coins, Ecto = RedBlood, Spark = Coins, Shreds = Coins, Glow = C(190, 90, 30), Chest = (-8, -112), Eyes = (-6, -156), Body = (-8, -84), Claw = (-200, -88), ShadowW = 190, AmbientRise = 0.6f, AmbientHeavy = true },
            ["gorgon"] = new EnemyFxStyle { Wisp = Venom, Ecto = Venom, Spark = Amber, Shreds = MossBits, Glow = C(70, 150, 50), Chest = (-8, -136), Eyes = (-12, -182), Body = (-2, -104), Claw = (-190, -50), ShadowW = 160, AmbientRise = 0.6f },
            ["obelisk"] = new EnemyFxStyle { Wisp = Abyss, Ecto = VoidPal, Spark = VoidPal, Shreds = Chips, Glow = C(130, 60, 220), Chest = (-4, -124), Eyes = (-6, -144), Body = (-2, -118), Claw = (-298, -60), ShadowW = 60, AmbientRise = 0.7f, AmbientHeavy = true },
            ["reaper"] = new EnemyFxStyle { Wisp = WispPal, Ecto = VioletPal, Spark = WispPal, Shreds = Chips, Glow = C(40, 150, 150), Chest = (-18, -160), Eyes = (-14, -204), Body = (-20, -130), Claw = (-302, -112), ShadowW = 116, AmbientRise = 0.7f, AmbientHeavy = true },
            ["moon"] = new EnemyFxStyle { Wisp = VioletGlow, Ecto = Grit, Spark = VioletGlow, Shreds = Flakes, Glow = C(110, 80, 230), Chest = (0, -132), Eyes = (2, -148), Body = (-2, -132), Claw = (-244, -100), ShadowW = 110, AmbientRise = 0.7f, AmbientHeavy = true },
            ["oldgod"] = new EnemyFxStyle { Wisp = VoidPal, Ecto = Amber, Spark = GoldPal, Shreds = Stone, Glow = C(190, 120, 40), Chest = (-2, -156), Eyes = (-2, -190), Body = (-2, -138), Claw = (-254, -10), ShadowW = 153, AmbientRise = 0.7f, AmbientHeavy = true },
            // the travelling fair (2026-12-28; Tools/SpriteEnemies/fair.py: x and y of its figures, twice as big)
            ["flytrap"] = new EnemyFxStyle { Wisp = MossBits, Ecto = Venom, Spark = Venom, Shreds = Moss, Glow = C(70, 150, 50), Chest = (-14, -152), Eyes = (-20, -186), Body = (0, -70), Claw = (-136, -108), ShadowW = 84, AmbientRise = 0.6f },
            ["slotmachine"] = new EnemyFxStyle { Wisp = Coins, Ecto = Steel, Spark = Coins, Shreds = Coins, Glow = C(190, 120, 40), Chest = (-2, -110), Eyes = (-16, -114), Body = (0, -100), Claw = (-156, -96), ShadowW = 112, AmbientRise = 0.6f },
            ["chestcrab"] = new EnemyFxStyle { Wisp = Coins, Ecto = Coins, Spark = Amber, Shreds = Wood, Glow = C(190, 120, 40), Chest = (-40, -52), Eyes = (-60, -92), Body = (8, -58), Claw = (-150, -46), ShadowW = 150, AmbientRise = 0.4f, AmbientHeavy = true },
            ["cardjack"] = new EnemyFxStyle { Wisp = Flakes, Ecto = RedBlood, Spark = Steel, Shreds = Flakes, Glow = C(180, 60, 50), Chest = (0, -106), Eyes = (-2, -125), Body = (0, -108), Claw = (-182, -104), ShadowW = 88, AmbientRise = 0.5f, AmbientHeavy = true },
            ["ettin"] = new EnemyFxStyle { Wisp = AshFall, Ecto = RedBlood, Spark = Grit, Shreds = Bone, Glow = C(120, 130, 50), Chest = (0, -130), Eyes = (-50, -212), Body = (2, -118), Claw = (-262, -88), ShadowW = 170, AmbientRise = 0.5f, AmbientHeavy = true },
            ["jackbox"] = new EnemyFxStyle { Wisp = VioletPal, Ecto = VioletGlow, Spark = Prism, Shreds = VioletPal, Glow = C(130, 70, 220), Chest = (-4, -62), Eyes = (-8, -102), Body = (-2, -54), Claw = (-180, -104), ShadowW = 134, AmbientRise = 0.6f },
            ["guillotine"] = new EnemyFxStyle { Wisp = AshFall, Ecto = Wood, Spark = Steel, Shreds = Wood, Glow = C(190, 70, 40), Chest = (0, -72), Eyes = (-6, -160), Body = (0, -104), Claw = (-130, -62), ShadowW = 134, AmbientRise = 0.4f, AmbientHeavy = true },
            ["sphinx"] = new EnemyFxStyle { Wisp = SandPal, Ecto = SandPal, Spark = Amber, Shreds = GoldPal, Glow = C(50, 130, 210), Chest = (-28, -122), Eyes = (-34, -208), Body = (20, -88), Claw = (-150, -52), ShadowW = 186, AmbientRise = 0.5f, AmbientHeavy = true },
            ["heart"] = new EnemyFxStyle { Wisp = RedBlood, Ecto = RedBlood, Spark = Blood, Shreds = RedBlood, Glow = C(190, 50, 50), Chest = (-10, -64), Eyes = (-20, -88), Body = (0, -86), Claw = (-190, -44), ShadowW = 112, AmbientRise = 0.6f },
            ["inkdouble"] = new EnemyFxStyle { Wisp = Ink, Ecto = Ink, Spark = VoidPal, Shreds = Ink, Glow = C(80, 110, 230), Chest = (-2, -130), Eyes = (-6, -188), Body = (0, -104), Claw = (-190, -110), ShadowW = 90, AmbientRise = 0.5f, AmbientHeavy = true },
            // floor-4 expansion, La Forja en Llamas (points measured on the base poses of Tools/PixelLab/enemy_bases)
            ["smelter"] = new EnemyFxStyle { Wisp = EmberPal, Ecto = EmberPal, Spark = EmberPal, Shreds = Steel, Glow = C(170, 80, 30), Chest = (10, -82), Eyes = (-4, -140), Body = (8, -70), Claw = (-130, -92), ShadowW = 128, AmbientRise = 0.7f },
            ["emberhound"] = new EnemyFxStyle { Wisp = EmberPal, Ecto = EmberPal, Spark = EmberPal, Shreds = Ash, Glow = C(180, 70, 20), Chest = (-38, -64), Eyes = (-72, -94), Body = (-14, -56), Claw = (-170, -104), ShadowW = 112, AmbientRise = 0.8f },
            ["anvil"] = new EnemyFxStyle { Wisp = EmberPal, Ecto = Steel, Spark = EmberPal, Shreds = Steel, Glow = C(170, 80, 30), Chest = (-26, -66), Eyes = (-16, -92), Body = (-10, -56), Claw = (-110, -30), ShadowW = 96, AmbientRise = 0.5f },
            ["bellows"] = new EnemyFxStyle { Wisp = SteamPal, Ecto = Wood, Spark = EmberPal, Shreds = Wood, Glow = C(170, 90, 30), Chest = (-4, -60), Eyes = (-64, -54), Body = (-4, -52), Claw = (-132, -60), ShadowW = 102, AmbientRise = 0.8f },
            ["jailer"] = new EnemyFxStyle { Wisp = AshFall, Ecto = RedBlood, Spark = EmberPal, Shreds = Hood, Glow = C(150, 50, 24), Chest = (12, -110), Eyes = (-10, -142), Body = (6, -70), Claw = (-150, -35), ShadowW = 80, AmbientRise = 0.6f },
            ["salamander"] = new EnemyFxStyle { Wisp = EmberPal, Ecto = EmberPal, Spark = EmberPal, Shreds = Ash, Glow = C(190, 80, 20), Chest = (0, -34), Eyes = (-42, -56), Body = (4, -36), Claw = (-150, -30), ShadowW = 98, AmbientRise = 0.9f },
            ["cinderling"] = new EnemyFxStyle { Wisp = EmberPal, Ecto = Ash, Spark = EmberPal, Shreds = Ash, Glow = C(190, 90, 20), Chest = (2, -40), Eyes = (-12, -76), Body = (0, -48), Claw = (-78, -52), ShadowW = 44, AmbientRise = 1.0f },
            ["livingmail"] = new EnemyFxStyle { Wisp = EmberPal, Ecto = Steel, Spark = Steel, Shreds = Steel, Glow = C(150, 70, 24), Chest = (0, -52), Eyes = (-6, -82), Body = (0, -48), Claw = (-118, -46), ShadowW = 56, AmbientRise = 0.6f },
            ["apprentice"] = new EnemyFxStyle { Wisp = EmberPal, Ecto = Flesh, Spark = EmberPal, Shreds = Wood, Glow = C(160, 80, 30), Chest = (10, -56), Eyes = (-4, -88), Body = (8, -50), Claw = (-104, -68), ShadowW = 86, AmbientRise = 0.6f },
            ["foreman"] = new EnemyFxStyle { Wisp = AshFall, Ecto = RedBlood, Spark = EmberPal, Shreds = Hood, Glow = C(170, 60, 24), Chest = (4, -152), Eyes = (-16, -206), Body = (4, -100), Claw = (-196, -108), ShadowW = 126, AmbientRise = 0.5f, AmbientHeavy = true },
            ["pyromancer"] = new EnemyFxStyle { Wisp = EmberPal, Ecto = RedBlood, Spark = EmberPal, Shreds = Tail(EmberPal), Glow = C(190, 80, 20), Chest = (16, -130), Eyes = (18, -182), Body = (14, -84), Claw = (-140, -120), ShadowW = 124, AmbientRise = 0.8f },
            ["furnace"] = new EnemyFxStyle { Wisp = EmberPal, Ecto = Steel, Spark = EmberPal, Shreds = Steel, Glow = C(190, 80, 20), Chest = (-12, -96), Eyes = (-16, -138), Body = (0, -100), Claw = (-150, -60), ShadowW = 122, AmbientRise = 0.7f, AmbientHeavy = true },
            ["soulsmith"] = new EnemyFxStyle { Wisp = WispPal, Ecto = EctoPal, Spark = SparkPal, Shreds = Wood, Glow = C(40, 150, 140), Chest = (-14, -150), Eyes = (-32, -194), Body = (-10, -100), Claw = (-226, -110), ShadowW = 130, AmbientRise = 0.6f, AmbientHeavy = true },
            ["ashqueen"] = new EnemyFxStyle { Wisp = AshFall, Ecto = Ash, Spark = EmberPal, Shreds = Flakes, Glow = C(180, 80, 30), Chest = (-18, -140), Eyes = (-24, -184), Body = (0, -84), Claw = (-196, -120), ShadowW = 144, AmbientRise = 0.8f, AmbientHeavy = true },
            ["slagcolossus"] = new EnemyFxStyle { Wisp = EmberPal, Ecto = Grit, Spark = EmberPal, Shreds = Grit, Glow = C(190, 80, 20), Chest = (-12, -100), Eyes = (-60, -160), Body = (-16, -90), Claw = (-236, -90), ShadowW = 160, AmbientRise = 0.6f, AmbientHeavy = true },
        };
        public static EnemyFxStyle StyleFor(string sheetId) => sheetId != null && Styles.TryGetValue(sheetId, out var s) ? s : Styles["wraith"];

        public static readonly (float x, float y) BladeOrbit = (78f, 20f), BladeCenter = (0f, -118f), DefaultTarget = (-560f, -96f);
        public const float BladeFirst = 0.30f, BladeGap = 0.13f, BladeFlight = 0.22f, BladeReform = 0.45f;

        private sealed class BladeState { public string Mode; public float T, X0, Y0, Tx, Ty; }

        public readonly EnemySheet Sheet;
        public readonly EnemyFxStyle Style;
        private readonly Rng rng;
        private float idleTime, actionTime, wispClock, fxTime;
        private readonly List<(string name, float delay, int hits)> queue = new List<(string, float, int)>();
        private string final = "death";
        private (float x, float y)? anchor;
        private readonly HashSet<string> fired = new HashSet<string>();
        public readonly BurstParticles Particles;
        private int hits = 1;
        public int Blades;
        public (float x, float y)? Target;
        /// <summary>The loop it goes back to: its own <c>idle</c>, or the moving earth while the Ciempiés is Bajo Tierra.</summary>
        public string Resting = "idle";
        private string Rest => Sheet.Animations.ContainsKey(Resting) ? Resting : "idle";
        private float bladeAngle;
        private readonly List<BladeState> bladeState = new List<BladeState>();
        public string Action { get; private set; }
        public bool Dead { get; private set; }

        public EnemyAnimator(EnemySheet sheet, int seed = 0, float phase = 0f, int particles = 220)
        {
            Sheet = sheet; rng = new Rng(seed);
            idleTime = (float)MathX.PyMod(phase, Math.Max(1e-6, sheet.Seconds("idle")));
            wispClock = rng.UniformF(0f, 0.2f); fxTime = rng.UniformF(0f, 10f);
            Particles = new BurstParticles(particles, seed + 7);
            Style = sheet.Fx ?? StyleFor(sheet.Id);
            bladeAngle = rng.UniformF(0f, (float)Tau);
        }

        private float appearDelay = -1f, appearFade = 1f;
        /// <summary>A summoned enemy waiting for its arrival moment (nothing is drawn).</summary>
        public bool Hidden => appearDelay > 0f;

        /// <summary>Summon arrival: hidden for <paramref name="delay"/> s, then its <c>spawn</c> row if the sheet has one, else a 0.25 s fade-in.</summary>
        public void Appear(float delay)
        {
            appearDelay = Math.Max(0.001f, delay);
            appearFade = Sheet.Animations.ContainsKey("spawn") ? 1f : 0f;
        }

        public bool DeathDone => Dead && actionTime >= Sheet.Seconds(final);
        public bool Busy => Dead ? !DeathDone : Action != null || queue.Count > 0;
        public float Seconds(string name) => Sheet.Seconds(name);
        public float StrikeTime() { var t = StrikeTimes("attack"); return t.Length > 0 ? t[0] : 0f; }

        public float[] StrikeTimes(string name, int hitCount = 1)
        {
            hitCount = Math.Max(1, hitCount);
            if (name == "command" && Style.Blades)
            {
                var r = new float[hitCount];
                for (var k = 0; k < hitCount; k++) r[k] = BladeFirst + k * BladeGap + BladeFlight;
                return r;
            }
            var b = new List<float>(Sheet.StrikeSeconds(name));
            if (b.Count == 0) return Array.Empty<float>();
            while (b.Count < hitCount) b.Add(b[b.Count - 1] + 0.12f);
            return b.GetRange(0, Math.Max(hitCount, 1)).ToArray();
        }

        public void Play(string name, float delay = 0f, int hitCount = 1)
        {
            if (Dead || !Sheet.Animations.ContainsKey(name) || name == "idle") return;
            if (delay > 0) { queue.Add((name, delay, hitCount)); return; }
            Start(name, hitCount);
        }

        private void Start(string name, int hitCount = 1)
        {
            if (Dead) return;
            if (name == "death" || Array.IndexOf(Sheet.Terminal, name) >= 0)
            {
                Dead = true; final = name; queue.Clear(); DropBlades();
            }
            if (name == "hurt" && Rest != "idle") return;   // under the floor nothing shows on it
            Action = name; actionTime = 0f; fired.Clear(); hits = Math.Max(1, hitCount);
        }

        public void Update(float dt)
        {
            dt = Math.Min(MaxDt, Math.Max(0f, dt));
            fxTime += dt;
            if (appearDelay > 0f)
            {
                appearDelay -= dt;
                if (appearDelay > 0f) return;
                if (Sheet.Animations.ContainsKey("spawn")) Start("spawn");
                if (anchor.HasValue) Particles.Implode(anchor.Value.x + Style.Body.x, anchor.Value.y + Style.Body.y, 28, Style.Wisp, (60f, 120f), (0.3f, 0.5f));
            }
            if (appearFade < 1f) appearFade = Math.Min(1f, appearFade + dt / 0.25f);
            for (var i = 0; i < queue.Count; i++)
            {
                var (n, d, h) = queue[i]; d -= dt;
                if (d <= 0) { queue.RemoveAt(i); i--; Start(n, h); if (Dead) break; }
                else queue[i] = (n, d, h);
            }
            if (Action != null)
            {
                actionTime += dt;
                Cues();
                if (!Dead && actionTime >= Sheet.Seconds(Action)) { Action = null; actionTime = 0f; idleTime = 0f; }
            }
            else idleTime = (float)MathX.PyMod(idleTime + dt, Math.Max(1e-6, Sheet.Seconds(Rest)));
            Ambient(dt);
            if (Style.Blades) UpdateBlades(dt);
            Particles.Update(dt);
        }

        private bool Once(string key, float at)
        {
            if (fired.Contains(key) || actionTime < at) return false;
            fired.Add(key); return true;
        }

        private static readonly string[] StrikeKeys = { "strike0", "strike1", "strike2", "strike3", "strike4", "strike5", "strike6", "strike7" };

        private void Cues()
        {
            if (!anchor.HasValue) return;
            var (ax, ay) = anchor.Value;
            var p = Particles; var r = rng; var st = Style; var name = Action;
            var strikes = name != "hurt" && name != "death" && name != "cast" ? StrikeTimes(name, hits) : Array.Empty<float>();
            var terminal = Array.IndexOf(Sheet.Terminal, name) >= 0;
            if (!(name == "command" && st.Blades))
                for (var k = 0; k < strikes.Length; k++)
                {
                    if (!Once(k < StrikeKeys.Length ? StrikeKeys[k] : "strike" + k, strikes[k] - 0.05f)) continue;
                    float x = ax + st.Claw.x, y = ay + st.Claw.y;
                    p.Burst(x, y, 22, st.Spark, (160f, 420f), ((float)(Math.PI * 0.55), (float)(Math.PI * 1.25)), (0.18f, 0.4f), (1.5f, 2.5f), ParticleStyle.Spark, 4.0f);
                    p.Burst(x, y, 14, st.Wisp, (40f, 160f), null, (0.4f, 0.8f), (2f, 4f), ParticleStyle.Square, 3.0f, -60f, 18f);
                    p.Burst(x, y, 3, st.Wisp, (0f, 30f), null, (0.25f, 0.4f), (26f, 36f), ParticleStyle.Glow, 4.0f);
                }
            if (terminal && strikes.Length > 0 && Once("boom", strikes[0]))
            {
                float x = ax + st.Body.x, y = ay + st.Body.y;
                p.Burst(x, y, 60, st.Spark, (200f, 560f), null, (0.3f, 0.8f), (1.5f, 3f), ParticleStyle.Spark, 2.5f);
                p.Burst(x, y, 40, st.Wisp, (80f, 300f), null, (0.5f, 1.2f), (3f, 6f), ParticleStyle.Square, 2.0f, -40f, 20f);
                p.Burst(x, y, 24, Ash, (30f, 140f), null, (0.8f, 1.6f), (5f, 9f), ParticleStyle.Square, 1.5f, -70f, 24f);
                p.Burst(x, y, 4, st.Spark, (0f, 20f), null, (0.3f, 0.5f), (90f, 120f), ParticleStyle.Glow, 4.0f);
            }
            if (name == "hurt")
            {
                if (Once("splash", 0f))
                {
                    float x = ax + st.Body.x, y = ay + st.Body.y;
                    p.Burst(x, y, 26, st.Ecto, (90f, 280f), ((float)(-Math.PI * 0.45), (float)(Math.PI * 0.45)), (0.35f, 0.8f), (2f, 4f), ParticleStyle.Square, 2.2f, 380f, 10f);
                    p.Burst(x, y, 10, st.Shreds, (60f, 200f), null, (0.3f, 0.6f), (2f, 3f), ParticleStyle.Square, 2.5f, 200f, 14f);
                    p.Burst(x, y, 2, st.Ecto, (0f, 10f), null, (0.15f, 0.25f), (36f, 46f), ParticleStyle.Glow, 4.0f);
                }
            }
            else if (name == "cast" || name == "spores" || name == "web" || name == "command")
            {
                if (Once("charge", 0f)) p.Implode(ax + st.Chest.x, ay + st.Chest.y, 24, st.Wisp, (70f, 130f), (0.35f, 0.55f));
                if (name == "cast" && Once("rune", 0.3f))
                {
                    for (var i = 0; i < 16; i++)
                    {
                        var a = r.Uniform(0, Tau);
                        p.Emit(ax + (float)Math.Cos(a) * 52, ay - 2 + (float)Math.Sin(a) * 12, 0, r.UniformF(-90, -40), r.UniformF(0.6f, 1.1f), st.Wisp, r.UniformF(2, 3), ParticleStyle.Square, 1.0f);
                    }
                    p.Burst(ax + st.Chest.x, ay + st.Chest.y, 2, st.Wisp, (0f, 10f), null, (0.3f, 0.45f), (40f, 52f), ParticleStyle.Glow, 4.0f);
                }
            }
            else if (name == "death")
            {
                if (Once("pop", 0f))
                {
                    p.Burst(ax + st.Body.x, ay + st.Body.y, 30, st.Ecto, (120f, 320f), null, (0.4f, 0.9f), (2f, 4f), ParticleStyle.Square, 2.0f, 300f, 12f);
                    p.Burst(ax + st.Eyes.x, ay + st.Eyes.y, 3, st.Ecto, (0f, 10f), null, (0.3f, 0.5f), (40f, 56f), ParticleStyle.Glow, 4.0f);
                }
                var total = Sheet.Seconds("death");
                var u = actionTime / Math.Max(1e-6f, total);
                if (0.2f < u && u < 0.95f)
                {
                    var front = ay - 8 - (u - 0.2f) / 0.75f * 170;
                    for (var i = 0; i < 3; i++)
                        p.Emit(ax + r.UniformF(-44, 48), front + r.UniformF(-8, 8), r.UniformF(-25, 25), r.UniformF(-140, -60), r.UniformF(0.5f, 1.1f), st.Wisp, r.UniformF(2, 4), ParticleStyle.Square, 1.2f);
                }
                if (Once("soul", total * 0.8f))
                {
                    float x = ax + st.Eyes.x, y = ay + st.Eyes.y;
                    p.Burst(x, y, 24, st.Spark, (100f, 300f), null, (0.3f, 0.7f), (1.5f, 2.5f), ParticleStyle.Spark, 3.0f);
                    p.Burst(x, y, 6, st.Wisp, (10f, 60f), ((float)(-Math.PI * 0.7), (float)(-Math.PI * 0.3)), (0.8f, 1.4f), (14f, 24f), ParticleStyle.Glow, 0.5f, -90f);
                }
            }
        }

        // ------------------------------------------------------------------ floating swords
        private (float x, float y, float depth) BladeHome(int k, int n)
        {
            var (ax, ay) = anchor ?? (0f, 0f);
            var a = bladeAngle + k * Tau / Math.Max(1, n);
            var bob = 4 * Math.Sin(fxTime * 2.2 + k * 1.7);
            return ((float)(ax + BladeCenter.x + Math.Cos(a) * BladeOrbit.x), (float)(ay + BladeCenter.y + Math.Sin(a) * BladeOrbit.y + bob), (float)Math.Sin(a));
        }

        private void UpdateBlades(float dt)
        {
            var n = Dead ? 0 : Math.Max(0, Blades);
            bladeAngle = (float)MathX.PyMod(bladeAngle + dt * 0.9, Tau);
            while (bladeState.Count < n)
            {
                bladeState.Add(new BladeState { Mode = "form" });
                if (anchor.HasValue)
                {
                    var (x, y, _) = BladeHome(bladeState.Count - 1, n);
                    Particles.Implode(x, y, 16, EmberPal, (40f, 80f), (0.3f, 0.45f));
                }
            }
            if (!Dead && bladeState.Count > n) bladeState.RemoveRange(n, bladeState.Count - n);
            foreach (var b in bladeState)
            {
                b.T += dt;
                if (b.Mode == "form" && b.T > 0.35f) { b.Mode = "orbit"; b.T = 0f; }
                else if (b.Mode == "fly" && b.T >= BladeFlight)
                {
                    b.Mode = "gone"; b.T = 0f;
                    Particles.Burst(b.Tx, b.Ty, 18, Steel, (160f, 380f), ((float)(Math.PI * 0.6), (float)(Math.PI * 1.4)), (0.15f, 0.35f), (1.5f, 2.5f), ParticleStyle.Spark, 4.0f);
                    Particles.Burst(b.Tx, b.Ty, 2, EmberPal, (0f, 20f), null, (0.2f, 0.3f), (22f, 30f), ParticleStyle.Glow, 4.0f);
                }
                else if (b.Mode == "gone" && b.T >= BladeReform) { b.Mode = "form"; b.T = 0f; }
            }
            if (Action == "command" && n > 0 && anchor.HasValue)
            {
                var (ax, ay) = anchor.Value;
                var (tx, ty) = Target ?? (ax + DefaultTarget.x, ay + DefaultTarget.y);
                for (var h = 0; h < hits; h++)
                {
                    if (!Once("blade" + h, BladeFirst + h * BladeGap)) continue;
                    var k = h % n;
                    var (x, y, _) = BladeHome(k, n);
                    float jx = rng.UniformF(-14, 14), jy = rng.UniformF(-22, 22);
                    var s = bladeState[k]; s.Mode = "fly"; s.T = 0f; s.X0 = x; s.Y0 = y; s.Tx = tx + jx; s.Ty = ty + jy;
                }
            }
        }

        private void DropBlades()
        {
            if (!anchor.HasValue) { bladeState.Clear(); return; }
            var n = bladeState.Count;
            for (var k = 0; k < n; k++)
            {
                var (x, y, _) = BladeHome(k, n);
                Particles.Burst(x, y, 10, EmberPal, (40f, 160f), null, (0.3f, 0.7f), (2f, 3f), ParticleStyle.Square, 2.0f, 200f);
            }
            bladeState.Clear();
        }

        private Sprite BladeFrame(double angle)
        {
            var count = Math.Max(1, Sheet.BladeRotations);
            var k = ((MathX.Round(MathX.PyMod(angle, Tau) / Tau * count) % count) + count) % count;
            return Sheet.Blade(k);
        }

        private void DrawBlades(Canvas canvas, bool front)
        {
            if (Sheet.BladeTexture == null || bladeState.Count == 0) return;
            var n = bladeState.Count; var sc = Sheet.Scale; var size = Sheet.BladeSize * sc;
            for (var k = 0; k < n; k++)
            {
                var b = bladeState[k];
                if (b.Mode == "gone") continue;
                var (x, y, depth) = BladeHome(k, n);
                Sprite img; var alpha = 255;
                if (b.Mode == "fly")
                {
                    if (!front) continue;
                    img = BladeFrame(Math.Atan2(b.Ty - b.Y0, b.Tx - b.X0));
                    foreach (var (lag, ga) in new[] { (0.09f, 70), (0.045f, 130) })
                    {
                        var u0 = (float)Math.Pow(Math.Max(0f, Math.Min(1f, (b.T - lag) / BladeFlight)), 1.6);
                        var gr = IRect.AtCenter((int)(b.X0 + (b.Tx - b.X0) * u0), (int)(b.Y0 + (b.Ty - b.Y0) * u0), size, size);
                        canvas.Blit(img, gr.X, gr.Y, sc, Rgba.White.WithAlpha(ga));
                    }
                    var u = (float)Math.Pow(Math.Min(1f, b.T / BladeFlight), 1.6);
                    x = b.X0 + (b.Tx - b.X0) * u; y = b.Y0 + (b.Ty - b.Y0) * u;
                }
                else
                {
                    if ((depth >= 0) != front) continue;
                    img = BladeFrame(Math.PI / 2 + 0.25 * Math.Cos(bladeAngle + k));
                    if (b.Mode == "form") alpha = (int)(255 * Math.Min(1f, b.T / 0.35f));
                }
                var r = IRect.AtCenter((int)x, (int)y, size, size);
                canvas.Blit(img, r.X, r.Y, sc, Rgba.White.WithAlpha(alpha));
            }
        }

        private void Ambient(float dt)
        {
            if (!anchor.HasValue || Dead) return;
            wispClock -= dt;
            if (wispClock > 0) return;
            wispClock += rng.UniformF(0.12f, 0.26f);
            var (ax, ay) = anchor.Value; var r = rng; var st = Style; var k = st.AmbientRise;
            var x = ax + r.UniformF(-st.ShadowW * 0.3f, st.ShadowW * 0.32f);
            if (st.AmbientHeavy)
                Particles.Emit(x, ay - r.UniformF(60, 130), r.UniformF(-6, 6), r.UniformF(4, 14), r.UniformF(1.2f, 2.0f), st.Wisp, r.UniformF(1.0f, 2.0f), ParticleStyle.Square, 0.3f);
            else if (r.Random() < 0.55)
                Particles.Emit(x, ay - r.UniformF(8, 30), r.UniformF(-8, 8), r.UniformF(-50, -22) * k, r.UniformF(1.0f, 1.8f) / Math.Max(0.5f, k), st.Wisp, r.UniformF(1.5f, 3.0f), ParticleStyle.Square, 0.3f);
            else
                Particles.Emit(x, ay - r.UniformF(10, 40), r.UniformF(-6, 6), r.UniformF(-30, -14) * k, r.UniformF(1.2f, 2.0f), st.Wisp, r.UniformF(6, 11), ParticleStyle.Glow, 0.2f);
        }

        // ------------------------------------------------------------------ drawing
        public Sprite CurrentFrame() => Action != null ? Sheet.Frame(Action, actionTime) : Sheet.Frame(Rest, idleTime);
        public Sprite CurrentHalo() => Action != null ? Sheet.Halo(Action, actionTime) : Sheet.Halo(Rest, idleTime);

        /// <summary>The sheet's light (eyes, magic, its glowing parts) added over the frame drawn at (x, y); additive light
        /// ignores the canvas alpha, so it is scaled by hand (and by the arrival fade).</summary>
        public void DrawHalo(Canvas canvas, float x, float y, float alpha = 1f)
        {
            var s = CurrentHalo();
            if (!s.Valid) return;
            var v = MathX.Round(255 * MathX.Clamp01(canvas.Alpha) * MathX.Clamp01(alpha) * Sheet.HaloGain);
            if (v <= 2) return;
            canvas.BlitFlipped(s, new RectF(x, y, Sheet.CellW * Sheet.Scale, Sheet.CellH * Sheet.Scale), false, false, new Rgba(v, v, v), Blend.Add);
        }

        /// <summary>The same creature looking the other way, with its light and its shadow (the captive that fights for the hero).</summary>
        public void DrawMirrored(Canvas canvas, Art art, (float x, float y) at)
        {
            anchor = at;
            if (Hidden || DeathDone) return;
            int ax = (int)at.x, ay = (int)at.y; var (w, _) = Sheet.Anchor; var h = Sheet.Anchor.y;
            GroundShadow.Draw(canvas, art, ax, ay, Style.ShadowW * 0.8f, Sheet.Scale, 1f);
            var dst = new RectF(ax - (Sheet.CellW * Sheet.Scale - w), ay - h, Sheet.CellW * Sheet.Scale, Sheet.CellH * Sheet.Scale);
            canvas.BlitFlipped(CurrentFrame(), dst, true, false, Rgba.White);
            var halo = CurrentHalo(); var v = MathX.Round(255 * MathX.Clamp01(canvas.Alpha) * Sheet.HaloGain);
            if (halo.Valid && v > 2) canvas.BlitFlipped(halo, dst, true, false, new Rgba(v, v, v), Blend.Add);
        }

        /// <summary>_shadow(w, 26): concentric SRCALPHA ellipses (each overwrites).</summary>
        public void Draw(Canvas canvas, Art art, (float x, float y) anchorPoint)
        {
            anchor = anchorPoint;
            if (Hidden) return;
            int ax = (int)anchorPoint.x, ay = (int)anchorPoint.y;
            var fade = appearFade;
            if (Dead) fade = Math.Max(0f, 1f - actionTime / Math.Max(1e-6f, Sheet.Seconds(final)));
            var st = Style;
            if (fade > 0)
            {
                var sw = st.ShadowW;
                var pulse = 0.5 + 0.5 * Math.Sin(fxTime * 2.4);
                var boost = Action != null && Action != "hurt" && Action != "death" ? 2 : 0;
                var level = Math.Max(1, Math.Min(6, (int)((2 + 2 * pulse + boost) * fade + 0.5)));
                var gw = sw + 40;
                var kk = level / 6.0;
                var col = new Rgba((int)(st.Glow.R * kk), (int)(st.Glow.G * kk), (int)(st.Glow.B * kk));
                canvas.BlitRect(Glows.Soft(art), new RectF(ax - gw / 2, ay - 22, gw, 44), col, Blend.Add);
                // the contact shadow goes on top of its glow: a lit floor with a dark spot where it stands, not a creature
                // hovering on light (it used to be drawn first, and nearly transparent)
                GroundShadow.Draw(canvas, art, ax, ay, sw * 0.8f, Sheet.Scale, fade);
            }
            if (st.Blades) DrawBlades(canvas, false);
            if (!DeathDone)
            {
                var frame = CurrentFrame(); var (w, h) = Sheet.Anchor;
                if (appearFade < 1f) canvas.Blit(frame, ax - w, ay - h, Sheet.Scale, Rgba.White.WithAlpha((int)(255 * appearFade)));
                else canvas.Blit(frame, ax - w, ay - h, Sheet.Scale);
                DrawHalo(canvas, ax - w, ay - h, appearFade);
            }
            if (st.Blades) DrawBlades(canvas, true);
            Particles.Draw(canvas, art);
        }
    }
}
