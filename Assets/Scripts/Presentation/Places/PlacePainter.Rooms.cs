using System;
using System.Collections.Generic;

namespace LastWish.Presentation
{
    /// <summary>Each place, with its four architectures and its great hall. The heroine stands about x 105-170 and the enemies x 381-625, all of them on y 137-157: what shines goes to the middle and the edges.</summary>
    internal sealed partial class PlacePainter
    {
        private int form; private bool hall;
        private void Compose()
        {
            form = plan.Form; hall = plan.Hall;
            switch (plan.Place)
            {
                case Place.Crypt: Crypt(); break; case Place.Cistern: Cistern(); break; case Place.Citadel: Citadel(); break; case Place.Forge: Forge(); break; case Place.Library: Library(); break; case Place.Crystal: Crystals(); break; case Place.Garden: Garden(); break;
                case Place.Ramparts: Ramparts(); break; case Place.Sunken: Sunken(); break; case Place.Clockwork: Clockwork(); break; case Place.Astral: Astral(); break; case Place.Volcano: Volcano(); break; case Place.Desert: Desert(); break; case Place.Cathedral: Cathedral(); break; case Place.Theatre: Theatre(); break; case Place.Swamp: Swamp(); break; case Place.Laboratory: Laboratory(); break; case Place.Prison: Prison(); break;
                case Place.Airship: Airship(); break; case Place.Hive: Hive(); break; case Place.Boneyard: Boneyard(); break; case Place.Street: Street(); break; case Place.Throne: Throne(); break; case Place.Mirrors: Mirrors(); break; case Place.Mine: Mine(); break; case Place.Fungal: Fungal(); break; case Place.Entrails: Entrails(); break;
                case Place.Harbor: Harbor(); break; default: throw new ArgumentOutOfRangeException(nameof(plan.Place));
            }
            var rest = dice; dice = new Dice(Places.Mix(plan.Seed, 0x57A4DUL)); Mark(plan.Landmark); dice = rest;   // drawn apart: without it (the shop, the events) the rest of the room is the same
            if (plan.Twist != Twist.None) Transform(plan.Twist); if (plan.Second != Twist.None) Transform(plan.Second); Blow(plan.Weather); Vignette(); if (H < 300) Calm();
        }

        /// <summary>What has happened to a place since the last time the run went through it.</summary>
        private void Transform(Twist twist)
        {
            int s1 = dice.Next(); bool Wall1(int x, int y) => Solid(x, y) && Solid(x, y + 2);
            switch (twist)
            {
                case Twist.Flooded: { var m = Stuff("050a10", "142c3c", "34607a", "a4d0e0"); Mirror(182, m, Rgba.Lerp(m.Cold[1], Ink, 0.2), 0.7f, 1.2f); Drip(dice.I(200, 370), 30, 200); Drip(dice.I(20, 620), 30, 208); Fog(150, 30, 4, m.Cold[6], 0.45f); break; }
                case Twist.Overgrown:
                    {
                        var leaf = Stuff("08140f", "143020", "2f5c34", "8cc070"); for (var k = 0; k < 26; k++) { int x = dice.I(0, W), y = dice.I(26, 40); if (Wall1(x, y)) Ivy(x, y, dice.I(22, 70), dice.I(6, 15), leaf); } for (var k = 0; k < 22; k++) Roots(dice.I(4, 636), dice.I(26, 40), dice.I(16, 54), leaf); for (var k = 0; k < 160; k++) { int x = dice.I(0, W), y = dice.I(FloorY, 232), h = dice.I(2, 6); if (Grain.Noise(x / 26f, y / 12f, s1) < 0.56f) continue; for (var j = 0; j < h; j++) Put(leaf, x + (j > 2 ? 1 : 0), y - j, 0.02f + j * 0.05f); }
                        for (var k = 0; k < 7; k++) Mushroom(dice.Pick(dice.I(4, 90), dice.I(190, 372), dice.I(626, 638)), dice.I(141, 152), dice.I(4, 14), cyan); Fireflies(5, new[] { leaf.Cold[4], leaf.Cold[6], leaf.Cold[8], leaf.Cold[9], Rgba.White }); break;
                    }
                case Twist.Frozen:
                    {
                        var ice = Stuff("0b1a30", "2a5a86", "7cc0e2", "f2fcff"); Icicles(0, W, x => 27 + (int)(4 * Grain.Noise(x / 30f, 2, s1)), ice, 26, 4, 14); for (var y = FloorY - 10; y < FloorY + 10; y++) for (var x = 0; x < W; x++) { var pile = 3 + 9 * Grain.Noise(x / 34f, 3, s1); if (y > FloorY + 4 - pile && y < FloorY + 4 + pile * 0.5f && (y >= FloorY || Solid(x, y))) Put(ice, x, y, 0.24f - (y - FloorY) * 0.02f + (Grain.Noise(x / 6f, y / 2f, s1) - 0.5f) * 0.14f); }
                        for (var y = FloorY + 8; y < H; y++) for (var x = 0; x < W; x++) if (Grain.Fbm(x / 30f, y / 9f, s1) > 0.62f) Blend1(x, y, ice.Cold[6 + (Grain.Bayer(x, y) < 0.5f ? 0 : 1)], 0.34f); Snow(7); break;
                    }
                case Twist.Haunted:
                    {
                        var soul = Ramp(5, "0b2a14", "17632a", "5fce6f", "c2ff9a", "fbffe6"); for (var k = 0; k < 9; k++) { var x = dice.I(10, 600); var n = dice.I(1, 4); for (var j = 0; j < n; j++) Skull(x + j * 7, dice.Pick(141, 146, dice.I(168, 222)), 0.06f, dice.Chance(0.6f)); } for (var k = 0; k < 6; k++) Bone(dice.I(20, 610), dice.I(166, 226), dice.I(7, 14), dice.F(-0.2f, 0.2f));
                        for (var k = 0; k < 6; k++) { float x = dice.I(30, 610), y = dice.I(60, 116); Glow(x, y, dice.I(14, 26), soul[2], 0.22f, Piece.Kind.Breathe, dice.F(3, 7)); } var tomb = Stuff("07080c", "20262c", "48545a", "94a8a4"); foreach (var x in new[] { dice.I(8, 40), dice.I(60, 88), dice.I(194, 236), dice.I(256, 300), dice.I(330, 366) }) { if (dice.Chance(0.2f)) continue; int h = dice.I(16, 27), w = dice.I(6, 9), y = dice.I(143, 148), slant = dice.I(-3, 3), what = dice.I(0, 2); for (var j = 0; j < h; j++) { var ox = slant * (h - j) / h; var hw = what == 0 ? j < w ? (int)Math.Sqrt(Math.Max(0, w * w - (w - j) * (w - j))) : w : what == 1 ? j > h / 5 && j < h / 5 + 5 ? w : 2 : j < 4 ? w - 4 + j : w; for (var i = -hw; i <= hw; i++) Put(tomb, x + ox + i, y - h + j, 0.12f - i * 0.02f + (Grain.Fbm((x + i) / 3f, j / 3f, s1) - 0.5f) * 0.26f + (what != 1 && Math.Abs(i) < w - 3 && (j == h / 3 + 2 || j == h / 3 + 5 || j == h / 3 + 8) ? -0.2f : 0)); Set(x + ox - hw - 1, y - h + j, Ink); Set(x + ox + hw + 1, y - h + j, Ink); } Shadow(x, y, w + 2); }
                        var ghost = new int[6]; for (var f = 0; f < 6; f++) { var q = f / 6f * 6.2832f; ghost[f] = Sprite(19, 30, (i, j) => { var sway = (float)Math.Sin(q + j * 0.24f) * j * 0.07f; var u = (i - 9 - sway) / (j < 8 ? (float)Math.Sqrt(Math.Max(0.04, 1 - (8 - j) * (8 - j) / 64.0)) * 6.5f : 6.5f + (j > 11 && j < 17 ? 2 : 0) - Math.Max(0, j - 18) * 0.42f); if (Math.Abs(u) > 1 || j > 26 + 3 * Math.Sin(i * 1.4f + q)) return Rgba.Clear; if (j > 5 && j < 9 && Math.Abs(Math.Abs(i - 9 - sway) - 2.6f) < 1.3f || j > 10 && j < 14 && Math.Abs(i - 9 - sway) < 1.4f) return new Rgba(6, 14, 14, 220); var c = soul[u < -0.5f || j < 3 ? 4 : u < 0.4f ? 3 : 2]; return new Rgba(c.R, c.G, c.B, Math.Max(24, 190 - j * 6)); }); } foreach (var x in new[] { dice.I(14, 84), dice.I(200, 262), dice.I(290, 362) }) { var y = dice.I(68, 104); float bx = dice.F(6, 20), by = dice.F(3, 8), bp = dice.F(6, 11), ph = dice.F(); img.Pieces.Add(new Piece { Frames = ghost, X = x, Y = y, Fps = 6, Phase = ph, BobX = bx, OrbitY = by, BobPeriod = bp }); Glow(x + 9, y + 12, 24, soul[2], 0.4f, Piece.Kind.Breathe, 4); } for (var y = FloorY + 4; y < H; y++) for (var x = 0; x < W; x++) if (Solid(x, y) && Grain.Fbm(x / 60f, y / 14f, s1) > 0.58f) Blend1(x, y, soul[1], Grain.Bayer(x, y) < 0.5f ? 0.34f : 0.2f); Souls(0, 150, W, soul, 9); Fog(116, 40, -5, Rgba.Lerp(soul[1], new Rgba(80, 110, 100), 0.5), 0.8f); Fog(150, 34, 6, Rgba.Lerp(soul[1], new Rgba(80, 110, 100), 0.5), 0.6f); break;
                    }
                case Twist.Crystal:
                    { var c = dice.Pick(Ramp(6, "2d1346", "55248a", "8a47cf", "c79bff", "ffffff"), Ramp(6, "4a1038", "93245f", "e05a94", "ffb0c8", "ffffff"), Ramp(6, "0e3a2c", "1d7a58", "3fd09a", "a8ffdc", "ffffff")); foreach (var x in new[] { 6, 208, 372, 634 }) Cluster(x + dice.I(-10, 10), FloorY + dice.I(1, 6), dice.I(4, 7), dice.F(24, 50), c, 0.9f); for (var k = 0; k < 9; k++) Cluster(dice.I(10, 630), dice.I(166, 226), 3, dice.F(6, 13), c, 0.4f); for (var k = 0; k < 4; k++) { var x = dice.Pick(dice.I(4, 90), dice.I(190, 460)); if (Solid(x, 30)) Cluster(x, 27, 4, dice.F(16, 32), c, 0.5f, 1.5708f, 0.7f); } Fireflies(3, c); break; }
                case Twist.Webbed:
                    {
                        var silk = Ramp(4, "4a4860", "8480a0", "c8c4dc", "f2f0ff"); void Web(int cx, int cy, int r, float a0, float a1) { var n = (int)((a1 - a0) / 0.36f) + 1; for (var k = 0; k <= n; k++) { var a = a0 + (a1 - a0) * k / n; for (var j = 0; j < r; j++) Set((int)(cx + Math.Cos(a) * j), (int)(cy + Math.Sin(a) * j), silk[j < r / 3 ? 2 : 1], 0.8f); } for (var q = 6f; q < r; q += 5 + q * 0.06f) for (var a = a0; a < a1; a += 0.7f / q) { var seg = Grain.Mod((a - a0) / (a1 - a0) * n, 1); var sag = q - (float)Math.Sin(seg * 3.1416f) * q * 0.09f; Set((int)(cx + Math.Cos(a) * sag), (int)(cy + Math.Sin(a) * sag), silk[1], 0.75f); } }
                        Web(0, 27, dice.I(70, 104), 0, 1.5708f); Web(W - 1, 27, dice.I(70, 104), 1.5708f, 3.1416f); Web(dice.I(214, 300), 27, dice.I(34, 60), 0.1f, 3.04f); if (dice.Chance(0.6f)) Web(dice.I(330, 460), 27, dice.I(26, 46), 0.1f, 3.04f); Web(0, FloorY + 4, dice.I(36, 60), -1.5708f, -0.05f); Web(W - 1, FloorY + 4, dice.I(36, 60), -3.09f, -1.5708f);
                        for (var k = 0; k < 4; k++) { int x = dice.Pick(dice.I(10, 90), dice.I(196, 372), dice.I(622, 636)), y = dice.I(48, 76), h = dice.I(16, 30); for (var j = 27; j < y; j++) Set(x, j, silk[1]); for (var j = 0; j < h; j++) { var hw = h * 0.3f * (float)Math.Sin((j + 1) / (h + 1f) * 3.1416f); for (var i = -(int)hw; i <= (int)hw; i++) Set(x + i, y + j, silk[Math.Max(0, Math.Min(3, (int)(2.4f - i / hw - ((j + i) % 4 == 0 ? 1 : 0))))]); Set(x - (int)hw - 1, y + j, Ink); Set(x + (int)hw + 1, y + j, Ink); } }
                        var spider = Sprite(13, 9, (i, j) => new[] { "S...S.S...S", ".S.S.B.S.S.", "..SSBBBSS..", "SSSBBBBBSSS", "..SBRBRBS..", ".S..BBB..S.", "S..S...S..S" } is var r && j < 7 && i < 11 && r[j][i] is var ch && ch != '.' ? ch == 'R' ? new Rgba(255, 90, 90) : ch == 'B' ? new Rgba(30, 20, 38) : new Rgba(58, 42, 66) : Rgba.Clear); var thread = Strip(1, 120, (i, j) => silk[1]); for (var k = 0; k < 3; k++) { float x = dice.Pick(dice.I(20, 90), dice.I(200, 370)), y = dice.I(50, 92), p = dice.F(), b = dice.F(5, 9), a = dice.F(8, 22); img.Pieces.Add(new Piece { Frames = new[] { thread }, X = x + 5, Y = y - 119, Phase = p, BobY = a, BobPeriod = b, Clip = new IRect(0, 27, W, 200) }); img.Pieces.Add(new Piece { Frames = new[] { spider }, X = x, Y = y, Phase = p, BobY = a, BobPeriod = b }); } for (var k = 0; k < 3; k++) Eyes(dice.Pick(dice.I(10, 90), dice.I(190, 372)), dice.I(60, 130), Raw("3d0f14", "8f2419", "d93a2e", "ff8a6a", "ffe0d0"), 3); break;
                    }
                case Twist.Gilded:
                    {
                        var keys = Raw("140a06", "5a3210", "c48a2c", "fff0a8"); var au = new Mat(new Rgba[10], new Rgba[10]); for (var i = 0; i < 10; i++) au.Cold[i] = au.Lit[i] = Rgba.Lerp(keys[Math.Min(2, i / 3)], keys[Math.Min(3, i / 3 + 1)], i % 3 / 3f); for (var y = 26; y < H; y++) for (var x = 0; x < W; x++) { var i = y * W + x; if (room[i].A == 0) continue; var n = Grain.Fbm(x / 46f, y / 30f, s1); var vein = Math.Abs(Grain.Fbm(x / 30f, y / 22f, s1 + 5) - 0.5f) < 0.018f; var least = y >= FloorY ? 0.63f : 0.56f; if (n < least && !vein) continue; var l = Luma(room[i]) / 2550f; var k = vein ? 1 : Grain.Clamp01((n - least) * 14); if (Grain.Bayer(x, y) > k) continue; room[i] = au.Cold[Math.Max(0, Math.Min(9, (int)(1.2f + l * 11 + Grain.Bayer(x + 2, y))))]; }
                        for (var k = 0; k < 6; k++) { int x = dice.Pick(dice.I(4, 96), dice.I(190, 372), dice.I(12, 628)), y = k < 4 ? dice.I(142, 150) : dice.I(180, 226), r = dice.I(6, 15); for (var j = 0; j < r / 2; j++) for (var i = -r; i <= r; i++) if (Math.Abs(i) < r * Math.Sqrt((j + 1) / (r / 2f))) Set(x + i, y - r / 2 + j, au.Cold[3 + (int)(Grain.Hash((x + i) / 2, y + j, s1) * 6.9f)]); } for (var k = 0; k < 60; k++) { int x = dice.I(0, W), y = dice.I(146, 236); if (Solid(x, y)) { Set(x, y, au.Cold[9]); Set(x + 1, y, au.Cold[6]); } }
                        Air(new EmitterConfig { Rate = 7, Lifetime = (0.5f, 1.4f), Area = (0, 40, W, 180), Vx = (-1, 1), Vy = (-2, 2), Colors = new[] { new Rgba(255, 244, 190), new Rgba(255, 210, 110) }, Capacity = 14 }); break;
                    }
                case Twist.Shattered:
                    {
                        var c = dice.Pick(cyan, Ramp(5, "2d1346", "55248a", "b478ff", "e4c8ff", "ffffff"), Ramp(5, "4a1038", "93245f", "ff7ab8", "ffd0e4", "ffffff")); void Rift(float x, float y, float a, int len, float w, float flat) { for (var j = 0; j < len; j++) { x += (float)Math.Cos(a); y += (float)Math.Sin(a) * flat; if (j % 9 == 0) a += dice.F(-0.75f, 0.75f) * (j % 18 == 0 ? 1 : -1); var hw = w * (float)Math.Sin((j + 1) / (len + 1f) * 3.1416f); if (y < 27 || y >= H || !Solid((int)x, (int)y)) continue; for (var i = -(int)hw - 1; i <= (int)hw + 1; i++) if (Solid((int)x, (int)y + i)) Set((int)x, (int)y + i, Math.Abs(i) > hw ? Ink : c[Math.Abs(i) < hw * 0.5f ? 3 : 1]); Emit(x, y, c[2], 0.5f); if (j % 29 == 28 && len > 40) Rift(x, y, a + dice.Pick(-0.9f, 0.9f), len / 3, w * 0.6f, flat); } }
                        for (var k = 0; k < 5; k++) Rift(dice.I(20, 620), dice.I(162, 222), dice.F(-0.4f, 0.4f) + (dice.Chance(0.5f) ? 3.14f : 0), dice.I(60, 150), dice.F(1, 3.4f), 0.4f); for (var k = 0; k < 4; k++) Rift(dice.Pick(dice.I(6, 90), dice.I(190, 372)), dice.I(30, 60), 1.5708f + dice.F(-0.3f, 0.3f), dice.I(40, 80), dice.F(0.8f, 2), 1);
                        for (var k = 0; k < 11; k++) { int r = dice.I(3, 11), x = dice.Pick(dice.I(6, 92), dice.I(186, 372), dice.I(186, 372)), y = dice.I(56, 128), q = dice.Next(); var from = (x: dice.I(0, W - 30), y: dice.I(96, FloorY - 26)); img.Pieces.Add(new Piece { Frames = new[] { Sprite(r * 2 + 3, r * 2 + 3, (i, j) => { float dx = i - r - 1, dy = j - r - 1; var d = Grain.Len(dx, dy * 1.3f) / r + (Grain.Noise(i / 3f, j / 3f, q) - 0.5f) * 0.6f; if (d > 1) return Rgba.Clear; if (d > 0.82f) return Ink; return iron.Cold[Math.Max(1, Math.Min(8, (int)(5.4f - (dx + dy * 1.4f) / r * 2.4f)))]; }) }, X = x - r, Y = y - r, BobY = dice.F(2, 6), BobPeriod = dice.F(3, 7), Phase = dice.F() }); }
                        Air(new EmitterConfig { Rate = 9, Lifetime = (2f, 5f), Area = (0, 160, W, 60), Vx = (-2, 2), Vy = (-26, -8), Colors = new[] { c[2], c[3], iron.Cold[6] }, Capacity = 40 }); break;
                    }
                case Twist.Enchanted:
                    {
                        var c = dice.Pick(cyan, Ramp(5, "2d1346", "55248a", "b478ff", "e4c8ff", "ffffff"), Ramp(5, "5a2410", "a85a1c", "ffb04a", "ffe4a8", "ffffff"), Ramp(5, "4a1038", "93245f", "ff7ab8", "ffd0e4", "ffffff")); for (var k = 0; k < 3; k++) { int cx = k == 0 ? dice.I(20, 80) : k == 1 ? dice.I(214, 366) : dice.I(430, 600), cy = dice.I(76, 100), r = dice.I(17, 28); for (var a = 0f; a < 6.2832f; a += 0.6f / r) foreach (var q in new[] { 1f, 0.78f }) { int x = (int)(cx + Math.Cos(a) * r * q), y = (int)(cy + Math.Sin(a) * r * q); Set(x, y, c[2]); Emit(x, y, c[2], 0.12f); } var pts = dice.Pick(3, 5, 6); for (var p = 0; p < pts; p++) { double a0 = p * 6.2832 / pts - 1.5708, a1 = (p + (pts == 3 ? 1 : 2)) * 6.2832 / pts - 1.5708; for (var j = 0; j < 60; j++) { var t = j / 60.0; Set((int)(cx + (Math.Cos(a0) * (1 - t) + Math.Cos(a1) * t) * r * 0.76), (int)(cy + (Math.Sin(a0) * (1 - t) + Math.Sin(a1) * t) * r * 0.76), c[1]); } } Glow(cx, cy, r + 10, c[2], 0.3f, Piece.Kind.Breathe, dice.F(3, 6)); }
                        for (var k = 0; k < 40; k++) Rune(dice.I(4, 630), dice.Pick(dice.I(40, 128), dice.I(164, 230)), dice.I(0, 7), c, 0.24f); var book = new int[2]; for (var k = 0; k < 2; k++) { var up = k; book[k] = Sprite(13, 7, (i, j) => { var a = Math.Abs(i - 6); var e = up == 0 ? 3 - a / 2 : a / 3; return j == e + 1 && a > 0 ? wax.Cold[8] : j == e + 2 ? wax.Cold[6] : j == e + 3 ? c[1] : Rgba.Clear; }); } for (var k = 0; k < 4; k++) img.Pieces.Add(new Piece { Frames = book, X = dice.Pick(dice.I(10, 80), dice.I(196, 360)), Y = dice.I(44, 96), Fps = 5, Phase = dice.F(), BobX = dice.F(8, 26), OrbitY = dice.F(4, 10), BobPeriod = dice.F(6, 11) }); for (var k = 0; k < 7; k++) { int x = dice.Pick(dice.I(10, 92), dice.I(190, 372)), y = dice.I(40, 104); img.Pieces.Add(new Piece { Frames = new[] { Sprite(4, 11, (i, j) => j < 4 ? (i == 1 || i == 2) && j > 0 ? c[4] : Rgba.Clear : i == 3 ? wax.Cold[4] : wax.Cold[8 - j / 4]) }, X = x, Y = y, BobY = 3, BobPeriod = dice.F(3, 6), Phase = dice.F() }); Glow(x + 2, y + 1, 13, c[2], 0.5f); } Fireflies(5, c); break;
                    }
                case Twist.Toxic:
                    {
                        var c = dice.Pick(Ramp(6, "12300a", "2f6410", "6fb81c", "c8f04a", "fbffd0"), Ramp(6, "2a0c3a", "5c1c7c", "a838c0", "f080e0", "fff0ff"), Ramp(6, "0a2c34", "10606a", "22a8a0", "80f0d0", "f0fffa")); for (var y = FloorY + 6; y < H; y++) for (var x = 0; x < W; x++) { var n = Grain.Fbm(x / 40f, y / 12f, s1); if (n < 0.6f || !Solid(x, y)) continue; if (n < 0.612f) { Set(x, y, Ink); continue; } var v = Grain.Fbm(x / 10f, y / 4f, s1 + 3); Set(x, y, c[Math.Min(3, (n < 0.624f ? 2 : 0) + (int)(v * 2.6f))]); Emit(x, y, c[3], 0.05f); }
                        for (var k = 0; k < 13; k++) { int x = dice.I(4, 636), w = dice.I(3, 9), l = dice.I(14, 46); if (!Solid(x, 30)) continue; for (var i = -w; i <= w; i++) { var e = (int)(l * (1 - Math.Abs(i) / (w + 1f)) * (0.6f + 0.5f * Grain.Hash(x + i, k, s1))); for (var j = 0; j < e; j++) Set(x + i, 27 + j, j == e - 1 ? c[4] : c[Math.Max(1, 3 - (i + w) * 3 / (2 * w + 1))]); Emit(x + i, 27 + e, c[3], 0.12f); } } for (var k = 0; k < 4; k++) { int x = dice.I(10, 620); Air(new EmitterConfig { Rate = 0.7f, Lifetime = (3f, 3f), Area = (x, 40, 1, 1), Gravity = 380, Colors = new[] { c[4], c[3] }, Length = 2, FloorY = dice.I(160, 220), Capacity = 3 }); } Bubbles(0, W, 8, new[] { c[1], c[2], c[3], c[4], c[5] }); Fog(150, 34, 5, c[2], 0.5f); Fog(120, 30, -4, c[1], 0.5f); break;
                    }
                case Twist.Buried:
                    {
                        var sand = Stuff("0e0a0c", "4a3428", "a07850", "f0d49c"); for (var x = 0; x < W; x++) { var edge = Math.Max(0, Math.Abs(x - 320) - 200) / 120f; var h = 5 + 14 * Grain.Noise(x / 60f, 2, s1) + 30 * edge * Grain.Noise(x / 44f, 7, s1); if (x > 96 && x < 186 || x > 376 && x < 628) h = Math.Min(h, 15); for (var y = FloorY + 4 - (int)h; y < FloorY + 10; y++) if (y >= FloorY || Solid(x, y) || y > FloorY - 30) Put(sand, x, y, (y < FloorY + 6 - h ? 0.24f : 0.02f) + (Grain.Noise(x / 11f, y / 2f, s1) - 0.5f) * 0.18f); }
                        for (var y = FloorY + 10; y < H; y++) for (var x = 0; x < W; x++) if (Solid(x, y)) { var n = Grain.Fbm(x / 70f, y / 16f, s1 + 4); if (n < 0.46f) continue; Put(sand, x, y, -0.08f + (float)Math.Sin((y * 1.7f + Grain.Noise(x / 22f, y / 9f, s1) * 16) * 0.7f) * 0.07f + (n < 0.475f ? 0.12f : 0)); } for (var k = 0; k < 3; k++) { var x = dice.Pick(dice.I(10, 90), dice.I(196, 366), dice.I(560, 630)); if (!Solid(x, 30)) continue; Fall(x, 27, FloorY - 2, 5, new[] { sand.Cold[4], sand.Cold[5], sand.Cold[6], sand.Cold[7], sand.Cold[8] }, 46, false); for (var j = 0; j < 12; j++) for (var i = -j * 2; i <= j * 2; i++) Put(sand, x + 2 + i, FloorY - 7 + j, 0.14f - i * 0.006f); }
                        for (var k = 0; k < 5; k++) Skull(dice.I(10, 620), dice.I(150, 224), 0.06f, false); Dust(0, 40, W, 170, sand.Cold[8], 9); break;
                    }
                default:
                    { var lava = Lava(); for (var y = FloorY + 4; y < H; y++) for (var x = 0; x < W; x++) { var s = Rock((x - 320) * 70f / (y - 46f + 14) + 320, y * 1.9f, s1, 30, 0.9f, 1.2f); if (!float.IsNaN(s)) continue; var hot = Grain.Fbm(x / 44f, y / 15f, s1 + 2); if (hot < 0.5f) continue; Set(x, y, lava[Math.Min(4, 1 + (int)((hot - 0.5f) * 14))]); Emit(x, y, fire, (hot - 0.45f) * 0.7f); } for (var k = 0; k < 6; k++) Flame(dice.Pick(dice.I(4, 96), dice.I(186, 372), dice.I(626, 638)), dice.I(141, 150), dice.I(8, 14), dice.I(12, 22), 3, 24, true); Ashes(8); break; }
            }
        }

        /// <summary>The wall is quieter where a fight has something to read: behind the names and the intents of the enemies (x 372 on, y under 66), and a little behind the figures.</summary>
        private void Calm()
        {
            float Side(int x) => Grain.Clamp01((x - 350) / 40f); float Hero(int x) => Grain.Clamp01(1 - Math.Abs(x - 136) / 62f);
            foreach (var p in img.Pieces) { var q = cuts[p.Frames[0]]; if (p.How == Piece.Kind.Slide || p.Blend != Blend.Alpha) continue; float cx = p.X + q.ox + q.w / 2f, cy = p.Y + q.oy + q.h / 2f; if (cx > 372) p.Dim = cy < 78 ? 0.52f : 0.8f; }
            for (var y = 26; y < FloorY; y++)
            {
                var words = Grain.Clamp01((78 - y) / 18f); var figures = Grain.Clamp01((y - 40) / 20f) * Grain.Clamp01((FloorY + 4 - y) / 12f);
                for (var x = 0; x < W; x++)
                {
                    var k = Math.Max(words * 0.5f * Side(x), Math.Max(figures * 0.2f * Side(x), Math.Max(figures * 0.2f, words * 0.34f) * Hero(x))); if (k < 0.02f) continue; var i = y * W + x; var night = new Rgba(8, 6, 16);
                    if (room[i].A > 0) room[i] = Rgba.Lerp(room[i], night, k); else sky[i] = Rgba.Lerp(sky[i], night, k * 0.8f); var o = ((y >> 1) * gw + (x >> 1)) * 3; if ((x & 1) == 0 && (y & 1) == 0) for (var c = 0; c < 3; c++) { glow[o + c] *= 1 - k; far[o + c] *= 1 - k; }
                }
            }
        }

        // ------------------------------------------------------------------ shared architecture

        /// <summary>Columns with an arch between each two and the wall behind, one plane further.</summary>
        private List<Gap> Arcade(IList<float> xs, int hw, int top, Arch arch, Mat m, Face back, float b, Shaft shaft, Func<int, bool> open = null)
        {
            var bays = new List<Gap>(); for (var k = 0; k + 1 < xs.Count; k++) { float a = xs[k] + hw, c = xs[k + 1] - hw; var g = new Gap(arch, (a + c) / 2, top, FloorY + 2, (c - a) / 2, dice.Next()); bays.Add(g); if (open == null || !open(k)) Recess(g, m, back, b); Frame(g, m, 7, 0.08f, false); }
            foreach (var x in xs) if (x > -hw * 2 && x < W + hw * 2) Column(x, hw, top + (int)(bays[0].Spring - top) / 2, FloorY, m, shaft, 0.05f, (int)x); return bays;
        }
        private float[] Spaced(int n, float x0, float x1, float shake = 0) { var o = new float[n]; for (var k = 0; k < n; k++) o[k] = x0 + (x1 - x0) * k / (n - 1) + (k > 0 && k < n - 1 ? dice.F(-shake, shake) : 0); return o; }
        private void Plinth(Mat m, int y0 = 128, int seed = 7, Func<int, bool> skip = null) { for (var y = y0; y < FloorY; y++) for (var x = 0; x < W; x++) { if (skip != null && skip(x) || !Solid(x, y)) continue; var s = Ashlar(x, y, y0, 12, seed, 30, 20, false); Set(x, y, y == y0 ? Lit(m, x, y, 0.2f) : y == y0 + 1 || float.IsNaN(s) ? m.Cold[1] : Lit(m, x, y, -0.04f + s * 0.8f)); } }
        private void Cornice(Mat m, int y, int h = 5, float b = 0.1f) { for (var j = 0; j < h; j++) for (var x = 0; x < W; x++) if (Solid(x, y + j)) Set(x, y + j, j == h - 1 ? m.Cold[1] : Lit(m, x, y + j, b + (j == 0 ? 0.16f : j == 2 ? -0.1f : 0) + (j == 3 && x % 6 < 3 ? 0.08f : 0))); }
        /// <summary>Bars of a window: 0 a grille, 1 tracery of the arch, 2 lattice, 3 a cross, 4 spokes, 5 nothing.</summary>
        private void Bars(Gap g, int kind)
        {
            float cx = g.Cx, hw = g.Hw; var low = g.Shape == Arch.Circle || g.Shape == Arch.Octagon;
            switch (kind)
            {
                case 0: { var n = Math.Max(1, (int)(hw / 13)); g.Bar = (x, y) => { for (var k = -n; k <= n; k++) { var b = (int)(cx + k * hw * 2 / (2 * n + 1)); if (x >= b && x < b + 2) return true; } var h = (int)(g.Spring + (low ? 0 : 3)); return y >= h && y < h + 2 || y == h + 24 || y == h + 25; }; break; }
                case 1: { float r = hw * 0.46f, cy = g.Spring - hw * 0.62f, q = hw * 0.5f; g.Bar = (x, y) => { float dx = x + 0.5f - cx, ax = Math.Abs(dx), dy = y + 0.5f; if (Math.Abs(Grain.Len(dx, dy - cy) - r) < 1.1f) return true; if (dy > cy + r && ax < 1.1f) return true; if (dy < g.Spring + 4) { var d = Grain.Len(ax - q, dy - g.Spring - 4); return d > q - 1.1f && dy > cy + r * 0.2f; } return false; }; break; }
                case 2: g.Bar = (x, y) => (x + y) % 11 == 0 || (x - y + 1100) % 11 == 0; break;
                case 3: g.Bar = (x, y) => Math.Abs(x + 0.5f - cx) < 1.6f || Math.Abs(y + 0.5f - g.Spring - (low ? 0 : 4)) < 1.6f; break;
                case 4: { float cy = (g.Top + g.Bottom) / 2; var n = 12; g.Bar = (x, y) => { float dx = x + 0.5f - cx, dy = y + 0.5f - cy, d = Grain.Len(dx, dy); if (Math.Abs(d - hw * 0.3f) < 1.2f || Math.Abs(d - hw * 0.72f) < 1f) return true; if (d < hw * 0.3f) return false; var a = Grain.Mod((float)Math.Atan2(dy, dx) * n / 6.2832f, 1); return Math.Abs(a - 0.5f) * d * 6.2832f / n < 1f; }; break; }
                default: g.Bar = null; break;
            }
        }
        /// <summary>Coloured glass between the leads: it glows with the light that comes from outside.</summary>
        private void Stained(Gap g, Rgba[][] glass, int seed, float light = 0.4f)
        {
            for (var y = Math.Max(0, g.Y0); y < Math.Min(FloorY, g.Y1); y++) for (var x = g.X0; x < g.X1; x++)
            {
                if (!g.In(x, y)) continue; if (g.Bar != null && g.Bar(x, y)) { Set(x, y, Ink); continue; } float dx = Math.Abs(x + 0.5f - g.Cx), dy = y - g.Top; var a = Grain.Floor(dx / 6.5f + (float)Math.Sin(dy / 9f) * 0.7f); var b = Grain.Floor(dy / 9f + (a & 1) * 0.5f); float fu = dx / 6.5f + (float)Math.Sin(dy / 9f) * 0.7f - a, fv = dy / 9f + (a & 1) * 0.5f - b; if (fu < 0.12f || fv < 0.09f) { Set(x, y, Ink); continue; }
                var c = glass[(int)(Grain.Hash(a, b, seed) * glass.Length)]; var v = 0.2f + 0.34f * Grain.Hash(a, b, seed + 1) + 0.2f * (1 - Grain.Clamp01(dx / g.Hw)) - 0.14f * fv; var o = c[Math.Max(1, Math.Min(c.Length - 1, (int)(v * c.Length + (Grain.Bayer(x, y) - 0.5f) * 0.7f)))]; Set(x, y, o); Emit(x, y, o, light * 0.12f);
            }
        }
        /// <summary>A hooded figure of stone, hands on its sword.</summary>
        private void Statue(int x, int y, int h, Mat m, float b = 0.08f, bool eyes = false, Rgba[] soul = null)
        {
            float Half(float t) => h * (t < 0.2f ? 0.105f * (float)Math.Sqrt(Math.Max(0.02, 1 - Math.Pow((t - 0.13f) / 0.15f, 2))) : t < 0.3f ? 0.09f + (t - 0.2f) * 0.85f : t < 0.55f ? 0.175f - (t - 0.3f) * 0.16f : 0.135f + (t - 0.55f) * 0.17f);
            for (var j = 0; j < h; j++) { var t = j / (float)h; var hw = (int)Math.Round(Half(t)); for (var k = -hw; k <= hw; k++) { var q = k / (float)Math.Max(1, hw); var s = 0.16f - 0.3f * (q + 0.35f) * (q + 0.35f); if (t > 0.3f) s += (Grain.Noise((x + k) / 2.1f, j / 22f, 3) - 0.5f) * 0.4f * Math.Min(1, (t - 0.3f) * 4); var face = t > 0.08f && t < 0.19f && Math.Abs(k) < h * 0.055f; var hands = t > 0.4f && t < 0.46f && Math.Abs(k) < h * 0.07f; var blade = t > 0.46f && t < 0.94f && Math.Abs(k) <= 1; if (face) { Set(x + k, y - h + j, Ink); continue; } Put(m, x + k, y - h + j, b + s + (hands ? 0.16f : 0) + (blade ? k < 0 ? 0.24f : -0.1f : 0)); } Set(x - hw - 1, y - h + j, Ink); Set(x + hw + 1, y - h + j, Ink); }
            Box(m, x - h / 4 - 2, y, x + h / 4 + 3, y + 5, 0.1f); if (!eyes) return; var c = soul ?? cyan; int ey = y - h + (int)(h * 0.135f), e = Math.Max(1, h / 30); Set(x - e, ey, c[3]); Set(x + e, ey, c[3]); Emit(x - e, ey, c[2], 1.2f); Emit(x + e, ey, c[2], 1.2f); Glow(x, ey, 7, c[2], 0.5f, Piece.Kind.Breathe, 4);
        }
        private void Niche(int cx, int top, int hw, int bottom, Mat m, Mat dark, int what)
        {
            var g = new Gap(Arch.Round, cx, top, bottom, hw); Recess(g, dark, (x, y) => -0.1f, -0.06f, 1f); Frame(g, m, 4, 0.12f); Sill(g, m, 3, 3);
            switch (what)
            {
                case 0: for (var j = 0; bottom - 7 * (j + 1) > top + hw * 0.3f; j++) for (var x = cx - hw + 1 + (j & 1) * 3; x + 6 <= cx + hw; x += 7) if (g.In(x, bottom - 7 * (j + 1)) && g.In(x + 6, bottom - 7 * (j + 1))) Skull(x, bottom - 7 * (j + 1) + 1, 0.02f, dice.Chance(0.1f)); break;
                case 1: Statue(cx, bottom, (int)((bottom - top) * 0.82f), m, 0.02f, dice.Chance(0.5f)); break;
                case 2: Urn(cx, bottom, (int)Math.Min(hw * 1.7f, (bottom - top) * 0.6f), m, cyan); break;
                case 3: Candles(cx, bottom, 3, hw); break;
                case 4: Box(m, cx - hw + 2, top + hw / 2 + 2, cx + hw - 2, bottom, 0.02f); for (var j = top + hw / 2 + 6; j < bottom - 4; j++) Set(cx, j, m.Cold[1]); for (var i = -4; i <= 4; i++) Set(cx + i, top + hw / 2 + 11, m.Cold[1]); break;
            }
        }
        /// <summary>A small light far away through every hole: it falls on the wall round it.</summary>
        private void WindowLight(Gap g, float k = 0.2f) => ColdLight(g.Cx, (g.Top + g.Bottom) / 2 + 6, Math.Max(g.Hw, (g.Bottom - g.Top) / 2) * 2.1f, k);
        private bool Fighters(int x) => x > 92 && x < 186 || x > 372;

        // ------------------------------------------------------------------ 1. La Cripta

        private void Crypt()
        {
            Burn(form == 2 ? dice.Pick(1, 2) : dice.Chance(0.8f) ? 0 : 1); Common(); var stone = Stuff("07050c", "191a2f", "373e5b", "7d88a8"); var deep = Stuff("05030a", "0f0c1a", "221d33", "3a3352"); var moss = Stuff("08100f", "132622", "26473a", "4c7a5c"); var sk = dice.Pick(Heaven.Night, Heaven.Night, Heaven.Mist, Heaven.Storm); int s1 = dice.Next();
            Face wall = (x, y) => Ashlar(x, y, 0, 10, s1, 18, 14), back = (x, y) => Ashlar(x, y, 2, 9, s1 + 1, 14, 12); var wins = new List<Gap>(); float[] xs; Arch arch; int top;
            switch (hall ? 4 : form)
            {
                case 0: xs = new[] { -8f, 92, 190, 262, 378, 458, 552, 648 }; arch = Arch.Segment; top = 34; wins.Add(new Gap(dice.Pick(Arch.Round, Arch.Gothic, Arch.Trefoil), 320, 48, 118, 40)); break;
                case 1: xs = new[] { -8f, 84, 184, 262, 378, 460, 552, 648 }; arch = Arch.Gothic; top = 14; foreach (var x in new[] { 223, 419 }) wins.Add(new Gap(Arch.Gothic, x, 50, 112, 17)); break;
                case 2: xs = Spaced(6, -20, 660, 10); arch = Arch.Round; top = 26; break;
                case 3: xs = new[] { -8f, 96, 648 }; arch = Arch.Segment; top = -20; wins.Add(new Gap(Arch.Breach, dice.F(280, 340), 24, 134, dice.F(84, 116), dice.Next())); break;
                default: xs = new[] { -10f, 76, 196, 444, 556, 650 }; arch = Arch.Round; top = 18; wins.Add(new Gap(Arch.Circle, 320, 34, 114, 42)); break;
            }
            foreach (var g in wins) { Bars(g, g.Shape == Arch.Breach ? 5 : hall ? 4 : g.Shape == Arch.Gothic ? dice.Pick(1, 3) : dice.Pick(0, 2)); WindowLight(g, 0.22f); }
            if (wins.Count > 0) { int x0 = 640, x1 = 0; foreach (var g in wins) { x0 = Math.Min(x0, g.X0); x1 = Math.Max(x1, g.X1); } Outside(sk, dice.Pick(Horizon.Graves, Horizon.Graves, Horizon.Pines), x0, x1, form == 3 && !hall ? 112 : 100, wins[0].Cx + dice.F(-20, 24), dice.F(58, 72), hall ? 17 : dice.I(8, 14)); if (sk != Heaven.Mist) Clouds(new IRect(x0, 34, x1 - x0, 60), 44, -1.8f); Flock(new IRect(x0, 40, x1 - x0, 60), Ink, dice.I(3, 6), 26); }
            var lamps = new List<(int x, int y, int kind)>(); foreach (var x in xs) if (x > 20 && x < 620 && dice.Chance(form == 3 ? 1 : 0.55f)) lamps.Add(((int)x, 80, 0)); if (form != 3) { lamps.Add((38, 84, 1)); lamps.Add((608, 84, 1)); } if (hall) { lamps.Add((236, 78, 1)); lamps.Add((404, 78, 1)); }
            foreach (var (x, y, k) in lamps) FireLight(x, y, k == 1 ? 74 : 58, 0.75f); if (form == 2) FireLight(320, 118, 70, 0.7f); if (wins.Count == 1) Beam(wins[0], dice.Pick(-1, 1), stone, 0.2f); Bake(); Wall(stone, wall, -0.1f);
            var bays = form == 3 && !hall ? null : Arcade(xs, 9, top, arch, stone, back, -0.05f, dice.Pick(Shaft.Pilaster, Shaft.Pilaster, Shaft.Round));
            if (form == 3 && !hall) { foreach (var x in new[] { 60f, 176, 470, 580 }) Column(x, 9, 30, FloorY, stone, x < 200 ? Shaft.Pilaster : dice.Pick(Shaft.Pilaster, Shaft.Broken), 0.04f, (int)x); }
            var used = new List<float>(); foreach (var g in wins) used.Add(g.Cx);
            if (bays != null) foreach (var b in bays) { if (b.Hw < 22 || used.Exists(u => Math.Abs(u - b.Cx) < b.Hw)) continue; var w = Math.Min(18, (int)b.Hw - 10); var hollow = form == 2 || dice.Chance(0.8f); if (hollow) Niche((int)b.Cx, 74 + dice.I(0, 8), w, 126, stone, deep, form == 2 && Math.Abs(b.Cx - 320) < 40 ? 3 : dice.Pick(0, 0, 0, 1, 2, 4)); }
            foreach (var g in wins) { Frame(g, stone, g.Shape == Arch.Breach ? 5 : 10); Open(g, iron.Cold); if (g.Shape != Arch.Breach && g.Shape != Arch.Circle) Sill(g, stone); }
            Plinth(stone, 128, s1, x => wins.Exists(g => g.Bottom > 124 && Math.Abs(x - g.Cx) < g.Hw + 4)); Paving(dice.Pick(Ground.Flags, Ground.Flags, Ground.Cobbles), stone); if (form == 3) Rubble(320, 146, 12, stone);
            for (var k = 0; k < 6; k++) Roots(dice.I(180, 460), 28, dice.I(10, 24), moss); for (var k = 0; k < 3; k++) Webs((int)xs[dice.I(1, xs.Length - 2)] + 10, 62, 1); if (hall) { for (var k = -1; k <= 1; k += 2) Statue(320 + k * 62, 128, 58, stone, 0.06f, true); Circle(320, 184, 74, cyan); } else if (form == 2) { Box(stone, 284, 118, 356, 126, 0.12f); Box(stone, 292, 126, 348, 142, 0.02f); Candles(320, 118, 6, 54); for (var k = 0; k < 5; k++) Rune(300 + k * 9, 132, k * 5 + s1, cyan); }
            foreach (var (x, y, k) in lamps) if (k == 0) Sconce(x, y); else Candelabra(x, y - 6, 156); if (form != 2 && dice.Chance(0.6f)) Candles((int)(wins.Count > 0 ? wins[0].Cx : 320), wins.Count > 0 && wins[0].Shape != Arch.Breach && wins[0].Shape != Arch.Circle ? (int)wins[0].Bottom : 142, 5, 50);
            for (var k = 0; k < 5; k++) Bone(dice.I(30, 600), dice.I(176, 226), dice.I(7, 13), dice.F(-0.2f, 0.2f)); for (var k = 0; k < 3; k++) Skull(dice.I(40, 590), dice.I(170, 218), 0.04f, dice.Chance(0.3f)); if (dice.Chance(0.6f)) Puddle(dice.I(200, 380), dice.I(196, 220), 15, 4);
            Veils(); Fog(118, 34, -3, new Rgba(77, 87, 120)); Fog(140, 26, 4.5f, new Rgba(77, 87, 120), 0.5f); Souls(40, 176, 560, cyan, 2.2f); Dust(200, 90, 200, 90, moon, 3); Drip(dice.I(190, 370), 30, 196);
        }

        // ------------------------------------------------------------------ 2. La Cisterna

        private void Cistern()
        {
            Burn(dice.Pick(1, 1, 2)); Common(); moon = C("7fd8c8"); var stone = Stuff("050a10", "10222c", "2b4a50", "7fa39c"); var moss = Stuff("08140f", "143020", "2f5c34", "7ba05a"); var deep = C("071820"); int s1 = dice.Next(); var water = Ramp(6, "0c2c38", "17586a", "3a9aa4", "8fe0d8", "eafff8"); Face wall = (x, y) => Ashlar(x, y, 0, 12, s1, 22, 18), brick = (x, y) => Ashlar(x, y, 2, 6, s1 + 2, 10, 6, false);
            var drains = new List<(int x, int y, int r)>(); var wins = new List<Gap>(); var lamps = new List<int>(); skyRamp = HeavenRamp(Heaven.Deep);
            if (hall) { drains.Add((320, dice.I(70, 80), dice.I(28, 38))); if (dice.Chance(0.5f)) foreach (var x in new[] { 60, 580 }) drains.Add((x, 90, dice.I(9, 15))); lamps.AddRange(new[] { dice.I(30, 60), dice.I(200, 226), dice.I(414, 440), dice.I(580, 610) }); }
            else if (form == 0) { var many = dice.I(1, 3); for (var k = 0; k < many; k++) wins.Add(new Gap(dice.Pick(Arch.Segment, Arch.Square, Arch.Round), many == 1 ? dice.I(270, 370) : 320 + (k * 2 - many + 1) * 44, dice.I(32, 40), dice.I(66, 82), many == 1 ? dice.I(24, 44) : dice.I(14, 20))); lamps.AddRange(new[] { dice.I(30, 90), dice.I(550, 610) }); }
            else if (form == 1) { drains.Add((dice.I(240, 360), dice.I(66, 82), dice.I(20, 32))); foreach (var x in new[] { dice.I(40, 90), dice.I(420, 470), dice.I(560, 600) }) if (dice.Chance(0.66f)) drains.Add((x, dice.I(80, 98), dice.I(9, 16))); lamps.AddRange(new[] { dice.I(196, 230), dice.I(400, 440) }); }
            else if (form == 2) for (var x = dice.I(30, 80); x < W - 20; x += dice.I(90, 190)) lamps.Add(x);
            else { var many = dice.I(2, 5); for (var k = 0; k < many; k++) drains.Add((320 + (k * 2 - many + 1) * dice.I(38, 46) + dice.I(-6, 6), dice.I(74, 96), dice.I(10, 20))); lamps.AddRange(new[] { dice.I(24, 60), dice.I(580, 616) }); }
            foreach (var g in wins) { Bars(g, dice.Pick(0, 0, 2, 3)); WindowLight(g, 0.3f); Outside(Heaven.Deep, Horizon.None, g.X0, g.X1, 80, 0, 0, 0); } foreach (var x in lamps) FireLight(x, 80, 62, 0.62f); foreach (var (x, y, r) in drains) ColdLight(x, y + 20, r * 3.4f, 0.16f); if (wins.Count > 0) Beam(wins[0], dice.Pick(-1, 1), stone, 0.2f, 140, 60, 30); Bake(dice.F(0.46f, 0.58f), 0.18f); Wall(stone, wall, -0.1f);
            if (form == 2 || hall) { var far = Arcade(Spaced(9, -10, 650), 5, 58, Arch.Round, stone, (x, y) => -0.16f, -0.16f, Shaft.Round); for (var y = 40; y < FloorY; y++) for (var x = 0; x < W; x++) Set(x, y, deep, 0.34f); }
            var xs = hall ? new[] { -14f, dice.F(80, 104), dice.F(214, 238), dice.F(402, 426), dice.F(536, 560), 654 } : form == 0 ? wins.Count == 1 ? Spaced(dice.I(5, 9), -14, 654, 12) : new[] { -14f, 86, 176, 254, 386, 464, 554, 654 } : form == 1 ? Spaced(dice.I(5, 7), -10, 650, 14) : form == 2 ? Spaced(dice.I(4, 6), -40, 680, 20) : new[] { -10f, dice.F(80, 110), dice.F(170, 194), dice.F(446, 470), dice.F(530, 560), 650 }; var deepBays = form == 2 || hall;
            Arcade(xs, form == 2 ? 11 : 9, form == 2 ? 22 : dice.I(26, 36), form == 0 ? dice.Pick(Arch.Horseshoe, Arch.Round, Arch.Gothic) : form == 2 ? Arch.Segment : dice.Pick(Arch.Round, Arch.Round, Arch.Gothic), stone, dice.Chance(0.7f) ? brick : (x, y) => Rock(x, y, s1, 13), -0.08f, dice.Pick(Shaft.Round, Shaft.Fluted, Shaft.Twisted, Shaft.Pilaster), k => deepBays);
            foreach (var g in wins) { Frame(g, stone, 7); Open(g, iron.Cold); Sill(g, stone, 6, 4); }
            foreach (var (x, y, r) in drains) { var g = new Gap(Arch.Circle, x, y - r, y + r, r); Recess(g, stone, (a, b) => { var d = Grain.Len(a - x, b - y); return -0.12f - 0.2f * (1 - d / r) + (d % 7 < 1.2f ? 0.1f : 0); }, -0.05f, 1); Frame(g, stone, Math.Max(4, r / 4), 0.14f); if (r > 20) for (var k = -2; k <= 2; k++) for (var j = -r; j < r; j++) if (Math.Abs(k) != 9 && g.In(x + k * r / 3, y + j)) { Set(x + k * r / 3, y + j, iron.Cold[6]); Set(x + k * r / 3 + 1, y + j, iron.Cold[3]); } }
            var mossy = dice.F(0.4f, 0.75f); for (var y = 104; y < FloorY; y++) for (var x = 0; x < W; x++) if (Grain.Fbm(x / 13f, y / 9f, s1 + 5) * (y - 88) / 52f > mossy && Solid(x, y)) Put(moss, x, y, 0.02f + (Grain.Hash(x, y, 3) - 0.5f) * 0.1f); for (var k = 0; k < 9; k++) Roots(dice.I(20, 620), dice.I(28, 44), dice.I(10, 30), moss);
            // a stone walk along the wall, and the water in front of it to the feet of the fight: the walk crosses it
            Paving(Ground.Flags, stone, null, -0.06f, s1); foreach (var x in lamps) { Lantern(x, 66, 0); }
            var shore = dice.I(164, 192); Mirror(shore, stone, C("0c2a34"), 0.8f); for (var x = 0; x < W; x++) for (var j = 0; j < 5; j++) Put(stone, x, shore - 5 + j, j == 0 ? 0.22f : j == 4 ? -0.24f : 0.02f - (x % 37 == 0 ? 0.2f : 0)); for (var k = 0; k < 7; k++) { int x = dice.I(20, 620), y = dice.I(shore + 8, 230), r = dice.I(5, 11); for (var i = -r; i <= r; i++) for (var j = -r / 4; j <= r / 4; j++) if (i * i / (float)(r * r) + j * j * 16f / (r * r) <= 1 && !(i > 1 && Math.Abs(j) < 1)) Set(x + i, y + j, moss.Cold[j < 0 ? 7 : 5]); }
            foreach (var (x, y, r) in drains) { var w = Math.Max(6, r * 2 / 3); var foot = shore; Fall(x, y + (int)(r * 0.6f), foot + 1, w, water, 78, false); for (var i = -w; i <= w; i++) { Set(x + i, foot, water[4], 0.8f); Set(x + i, foot + 1, water[3], 0.6f); Set(x + i * 5 / 4, foot + 3, water[2], 0.4f); } Air(new EmitterConfig { Rate = 16, Lifetime = (0.3f, 0.7f), Area = (x - w / 2, foot - 2, w, 2), Vx = (-20, 20), Vy = (-36, -12), Gravity = 120, Colors = new[] { water[4], water[3], water[2] }, Capacity = 14 }); }
            if (hall) { for (var k = -1; k <= 1; k += 2) Statue(320 + k * 74, 136, 62, stone, 0.05f, true, Ramp(5, "0d3550", "137ea3", "2fe6c4", "8ffff1", "e6feff")); }
            Veils(); for (var k = 0; k < 16; k++) { int x = dice.I(10, 600), y = dice.I(178, 232), w = dice.I(6, 18); var s = new[] { Sprite(w, 1, (i, j) => Rgba.Clear), Sprite(w, 1, (i, j) => i > w / 4 && i < w * 3 / 4 ? water[3].WithAlpha(150) : Rgba.Clear), Sprite(w, 1, (i, j) => water[4].WithAlpha(190)), Sprite(w, 1, (i, j) => i > w / 4 && i < w * 3 / 4 ? water[3].WithAlpha(150) : Rgba.Clear), Sprite(w, 1, (i, j) => Rgba.Clear), Sprite(w, 1, (i, j) => Rgba.Clear) }; img.Pieces.Add(new Piece { Frames = s, X = x, Y = y, Fps = dice.F(2.5f, 5), Phase = dice.F() }); }
            Fog(128, 30, 3, C("4d8078"), 0.5f); Drip(dice.I(200, 380), 34, 196); Drip(dice.I(60, 300), 34, 206); Souls(20, 178, 600, water, 1.6f); Dust(180, 60, 260, 90, moon, 2);
        }

        // ------------------------------------------------------------------ 3. La Ciudadela helada

        private void Citadel()
        {
            Burn(dice.Pick(1, 1, 3)); Common(); moon = C("a9d4ff"); var stone = Stuff("060913", "18243c", "3b547a", "a9c6e4"); var ice = Stuff("0b1a30", "2a5a86", "7cc0e2", "f2fcff"); var snow = Stuff("223052", "5a76a8", "aac6e8", "f8fcff"); var cloth = Stuff("0a0a1c", "1b1d4a", "3c3f8f", "8a90e0"); int s1 = dice.Next(); Face wall = (x, y) => Ashlar(x, y, 0, 14, s1, 26, 20); var gold = Ramp(5, "3a2a2a", "8a6a3a", "d6a24c", "ffe08a"); var wins = new List<Gap>(); var bowls = new List<int>(); var open = form == 2 && !hall;
            if (hall) { wins.Add(new Gap(Arch.Gothic, 320, 26, 122, 44)); wins.Add(new Gap(Arch.Gothic, 232, 48, 118, 18)); wins.Add(new Gap(Arch.Gothic, 408, 48, 118, 18)); bowls.AddRange(new[] { 188, 452 }); }
            else if (form == 0) { foreach (var x in new[] { 238, 320, 402 }) wins.Add(new Gap(Arch.Gothic, x, x == 320 ? 32 : 46, 120, x == 320 ? 28 : 22)); bowls.AddRange(new[] { 44, 600 }); }
            else if (form == 1) { wins.Add(new Gap(Arch.Circle, 320, 34, 106, 38)); wins.Add(new Gap(Arch.Gothic, 58, 48, 116, 14)); wins.Add(new Gap(Arch.Gothic, 582, 48, 116, 14)); bowls.AddRange(new[] { 226, 414 }); }
            else if (form == 2) bowls.AddRange(new[] { 30, 612 }); else { wins.Add(new Gap(Arch.Breach, 320, 22, 126, 66, dice.Next())); bowls.AddRange(new[] { 200, 440 }); }
            var x0 = open ? 0 : wins[0].X0; var x1 = open ? W : wins[0].X1; foreach (var g in wins) { x0 = Math.Min(x0, g.X0); x1 = Math.Max(x1, g.X1); Bars(g, g.Shape == Arch.Breach ? 5 : g.Shape == Arch.Circle ? 4 : dice.Pick(1, 2)); WindowLight(g, 0.24f); } if (open) ColdLight(320, 60, 300, 0.2f);
            Outside(dice.Pick(Heaven.Aurora, Heaven.Aurora, Heaven.Night), dice.Pick(Horizon.Peaks, Horizon.Spires, Horizon.Peaks), x0, x1, 96, open ? dice.F(230, 360) : wins[0].Cx + dice.F(-12, 16), dice.F(52, 66), dice.I(7, 13)); Aurora(new IRect(x0, 28, x1 - x0, 74), new Rgba(60, 230, 170), new Rgba(120, 90, 255));
            foreach (var x in bowls) FireLight(x, 116, 78, 0.6f); if (!open) Beam(wins[0], dice.Pick(-1, 1), stone, 0.2f); Bake(0.46f, 0.14f); Wall(stone, wall, -0.08f);
            if (open)
            {
                // a gallery open to the mountains: slim columns, a railing, and nothing behind
                var xs = Spaced(7, -6, 646); var bays = new List<Gap>(); for (var k = 0; k < 6; k++) { var g = new Gap(Arch.Gothic, (xs[k] + xs[k + 1]) / 2, 30, 122, (xs[k + 1] - xs[k]) / 2 - 7); bays.Add(g); Frame(g, stone, 7); Open(g, iron.Cold); } foreach (var x in xs) Column(x, 7, 58, FloorY, stone, Shaft.Fluted); for (var x = 0; x < W; x++) for (var y = 122; y < 126; y++) Put(snow, x, y, y == 122 ? 0.2f : 0); for (var x = 4; x < W; x += 9) Column(x, 2, 126, 139, stone, Shaft.Round, 0.05f, 0, false);
            }
            else
            {
                foreach (var g in wins) { Frame(g, stone, g.Shape == Arch.Breach ? 4 : 8); Open(g, g.Shape == Arch.Breach ? ice.Cold : iron.Cold); if (g.Shape == Arch.Gothic) { Sill(g, stone, 5, 5); for (var x = g.X0 - 3; x < g.X1 + 3; x++) for (var y = (int)g.Bottom - 2 - (int)(2 * Grain.Noise(x / 5f, 1, s1)); y < g.Bottom + 1; y++) Put(snow, x, y, 0.16f); } }
                var cols = hall ? new[] { 24f, 92, 276, 364, 548, 616 } : form == 0 ? new[] { 10f, 92, 196, 279, 361, 446, 540, 630 } : form == 1 ? new[] { 14f, 104, 196, 262, 378, 446, 536, 626 } : new[] { 30f, 100, 230, 412, 540, 610 }; foreach (var x in cols) Column(x, hall ? 8 : 7, 24, FloorY, form == 3 ? ice : stone, form == 3 ? Shaft.Ice : dice.Pick(Shaft.Fluted, Shaft.Round), 0.05f, (int)x);
                foreach (var x in form == 1 ? new[] { 150, 490 } : hall ? new[] { 58, 142, 498, 582 } : form == 0 ? new[] { 50, 144, 493, 585 } : new[] { 66, 165, 476, 575 }) Banner(x, 46, 13, 58 + dice.I(-4, 6), cloth, gold, s1 % 4);
            }
            if (!open) Plinth(stone, 128, s1, x => wins.Exists(g => g.Bottom > 124 && Math.Abs(x - g.Cx) < g.Hw + 3)); Paving(Ground.Ice, Stuff("060b18", "14294a", "2f5a86", "8cc4e6"), null, -0.16f, s1); Icicles(0, W, x => 27 + (int)(4 * Grain.Noise(x / 30f, 2, s1)), ice, open ? 12 : 20, 4, 15);
            for (var y = FloorY - 9; y < FloorY + 8; y++) for (var x = 0; x < W; x++) { var pile = 3 + 7 * Grain.Noise(x / 34f, 3, s1) + (x < 60 || x > 590 ? 6 : 0); if (y > FloorY + 4 - pile && y < FloorY + 4 + pile * 0.4f && (y >= FloorY || Solid(x, y))) Put(snow, x, y, 0.1f - (y - FloorY) * 0.02f + (Grain.Noise(x / 6f, y / 2f, s1) - 0.5f) * 0.14f); }
            if (form == 3) { Cluster(262, 144, 5, 34, Ramp(6, "0d2a50", "2a6aa0", "62b8e6", "c2f0ff", "ffffff"), 0.8f); Cluster(384, 144, 5, 26, Ramp(6, "0d2a50", "2a6aa0", "62b8e6", "c2f0ff", "ffffff"), 0.8f); } if (hall) { Box(ice, 288, 124, 352, 132, 0.1f); Box(ice, 278, 132, 362, 142, 0.02f); Box(ice, 304, 84, 336, 126, 0.0f); foreach (var k in new[] { -1, 1 }) Crystal(320 + k * 15, 92, -1.5708f + k * 0.24f, 38, 5, Ramp(6, "0d2a50", "2a6aa0", "62b8e6", "c2f0ff", "ffffff"), 0.7f); Crystal(320, 88, -1.5708f, 46, 6, Ramp(6, "0d2a50", "2a6aa0", "62b8e6", "c2f0ff", "ffffff"), 0.8f); Circle(320, 186, 70, cyan); }
            foreach (var x in bowls) Brazier(x, 146, 28); for (var k = 0; k < 3; k++) Sword(dice.I(200, 370), dice.I(160, 176), dice.I(18, 24)); Veils(); Snow(open || form == 3 ? 10 : 4); Fog(134, 28, -4, C("8aa6d8"), 0.5f); Dust(180, 60, 280, 110, new Rgba(210, 235, 255), 4);
        }

        // ------------------------------------------------------------------ 4. La Forja

        private Rgba[] Lava() => Ramp(7, "4a0f10", "a32a14", "e8641c", "ffab3c", "ffe48a", "fffbe0");
        private void Furnace(int cx, int bottom, int r, Mat m, Rgba[] lava)
        {
            var g = new Gap(Arch.Round, cx, bottom - r * 1.7f, bottom, r); for (var y = g.Y0; y < bottom; y++) for (var x = g.X0; x < g.X1; x++) { if (!g.In(x, y)) continue; var up = (bottom - y) / (r * 1.7f); var v = 1.02f - up * 0.85f - 0.3f * Math.Abs(x - cx) / r + (Grain.Fbm(x / 4f, y / 5f, cx) - 0.5f) * 0.6f; Set(x, y, lava[Math.Max(0, Math.Min(6, (int)(v * 7 + (Grain.Bayer(x, y) - 0.5f))))]); Emit(x, y, fire, 0.14f * Grain.Clamp01(v)); }
            Frame(g, m, Math.Max(6, r / 3), 0.12f); for (var x = cx - r; x <= cx + r; x += 6) for (var y = bottom - r; y < bottom; y++) if (g.In(x, y)) { Set(x, y, iron.Cold[2]); Set(x + 1, y, Ink); } Flame(cx - r / 2, bottom, r, r, 3); Flame(cx + r / 3, bottom, r, (int)(r * 1.2f), 3); Glow(cx, bottom - r * 0.7f, r * 2 + 8, fire, 0.4f); Air(new EmitterConfig { Rate = 5, Lifetime = (0.8f, 1.8f), Area = (cx - r, bottom - r, r * 2, r / 2), Vx = (-14, 14), Vy = (-46, -18), Gravity = 6, Wobble = 10, Colors = new[] { lava[5], lava[4], lava[3], lava[1] }, Capacity = 14 });
        }
        private void Pipe(int x0, int y0, int x1, int y1, int r, Mat m) { var hor = y0 == y1; for (var a = 0; a <= (hor ? x1 - x0 : y1 - y0); a++) for (var k = -r; k <= r; k++) { var q = k / (float)r; var s = 0.16f - 0.3f * (q + 0.35f) * (q + 0.35f) + (a % 40 < 4 ? a % 40 == 0 ? 0.16f : a % 40 == 3 ? -0.16f : 0.06f : 0); int x = hor ? x0 + a : x0 + k, y = hor ? y0 + k : y0 + a; Put(m, x, y, 0.02f + s); if (k == -r) Set(hor ? x : x - 1, hor ? y - 1 : y, Ink); if (k == r) Set(hor ? x : x + 1, hor ? y + 1 : y, Ink); } }
        /// <summary>Where the fire is the place itself, it turns with its mood: green, blue or violet metal.</summary>
        private void BurnAll() { Burn(0); flameRamp = (Rgba[])flameRamp.Clone(); for (var i = 0; i < flameRamp.Length; i++) flameRamp[i] = Mood(flameRamp[i]); fire = Mood(fire); }
        /// <summary>Gears that bite each other: each one turns against the one that moves it, as fast as its size asks.</summary>
        private void Train(List<(int x, int y, int r, int s, float t)> gears, int x, int y, int r, int n)
        {
            var t = r * 0.45f * dice.Pick(-1, 1); gears.Add((x, y, r, dice.I(6, 8), t));
            for (int k = 1, tries = 0; k < n && tries < 90; tries++) { var (px, py, pr, _, pt) = gears[dice.I(Math.Max(0, gears.Count - 3), gears.Count - 1)]; int q = dice.I(12, 26); var a = dice.F(0, 6.28f); int gx = px + (int)(Math.Cos(a) * (pr + q + 3)), gy = py + (int)(Math.Sin(a) * (pr + q + 3)); if (gy < 34 + q / 2 || gy > 126 - q || gx < 200 || gx > 446 || gears.Exists(g => Grain.Len(g.x - gx, g.y - gy) < g.r + q + 2)) continue; gears.Add((gx, gy, q, dice.I(5, 6), -pt * q / pr)); k++; }
        }
        private void Forge()
        {
            BurnAll(); Common(); var stone = Stuff("090508", "241820", "4a3440", "9a7a78"); var metal = Stuff("08070c", "20202c", "474a5c", "a4a6b4"); var brass = Stuff("120a08", "4a2c18", "966030", "ecb868"); var lava = Lava(); int s1 = dice.Next(); Face plates = (x, y) => Plates(x, y, s1), brick = (x, y) => Ashlar(x, y, 1, 7, s1, 13, 6, false); var mouths = new List<(int x, int r)>(); var falls = new List<int>(); var gears = new List<(int x, int y, int r, int s, float t)>();
            if (hall) { mouths.Add((320, 40)); falls.AddRange(new[] { 212, 428 }); gears.Add((62, 74, 26, 6, 14)); gears.Add((584, 74, 26, 6, -14)); }
            else if (form == 0) { mouths.Add((dice.I(296, 344), dice.I(26, 40))); foreach (var x in new[] { dice.I(214, 236), dice.I(406, 430), dice.I(40, 80), dice.I(560, 600) }) if (dice.Chance(0.7f)) gears.Add((x, dice.I(56, 86), dice.I(14, 26), dice.I(5, 7), dice.F(9, 18) * dice.Pick(-1, 1))); }
            else if (form == 1) { var side = dice.I(66, 96); var r = dice.I(18, 26); mouths.Add((320 - side, r)); mouths.Add((320 + side, r)); if (dice.Chance(0.5f)) { mouths.Add((44, 16)); mouths.Add((600, 16)); } falls.Add(320); }
            else if (form == 2) { for (var x = dice.I(36, 80); x < 612; x += dice.I(90, 190)) falls.Add(x); }
            else { mouths.Add((44, 20)); mouths.Add((600, 20)); Train(gears, dice.I(280, 340), dice.I(72, 88), dice.I(28, 42), 4 + dice.I(0, 3)); }
            var masonry = form == 1 || form == 2 || dice.Chance(0.35f); if (dice.Chance(0.3f)) brick = (x, y) => Rock(x, y, s1, 19, 0.8f); foreach (var (x, r) in mouths) FireLight(x, 112, r * 4.2f, 0.95f); foreach (var x in falls) FireLight(x, 116, 78, 0.7f); FireLight(320, 236, 260, 0.14f); ColdLight(320, 24, 220, 0.06f); Bake(0.42f, 0.18f); Wall(masonry ? stone : metal, masonry ? brick : plates, -0.1f);
            var xs = hall ? new[] { 14f, 112, 258, 382, 528, 626 } : form == 0 ? new[] { 20f, 96, 190, 262, 378, 450, 544, 620 } : form == 1 ? new[] { 12f, 100, 190, 282, 358, 450, 540, 628 } : form == 2 ? new[] { 110f, 190, 320, 450, 530 } : new[] { 90f, 186, 420, 510 };
            foreach (var x in falls) { var g = new Gap(Arch.Segment, x, 40, FloorY + 2, 17); Recess(g, stone, (a, b) => Rock(a, b, s1, 14), -0.06f); Frame(g, stone, 6, 0.1f); }
            foreach (var x in xs) Column(x, 8, 26, FloorY, metal, Shaft.Iron, 0.02f, (int)x); for (var y = 30; y < 37; y++) for (var x = 0; x < W; x++) Put(metal, x, y, y == 30 ? 0.24f : y == 36 ? -0.24f : x % 14 == 6 && y == 33 ? 0.3f : 0.02f); var high = dice.I(44, 58); if (dice.Chance(0.75f)) Pipe(0, high, W, high, dice.I(2, 5), brass); for (var k = dice.I(1, 5); k > 0; k--) Pipe(dice.Pick(dice.I(120, 200), dice.I(450, 620), dice.I(10, 60)), high + 2, 0, 128, dice.I(2, 4), brass);
            Plinth(stone, 128, s1, x => falls.Exists(f => Math.Abs(f - x) < 18)); foreach (var (x, r) in mouths) Furnace(x, falls.Count > 0 ? 130 : 138, r, stone, lava); Paving(dice.Pick(Ground.Basalt, Ground.Grate, Ground.Flags), form == 2 ? stone : metal, null, -0.08f, s1);
            // a channel of metal crosses the floor behind the fight and is what the falls feed
            if (falls.Count > 0) { for (var y = 131; y < 138; y++) for (var x = 0; x < W; x++) { var e = y == 131 || y == 137; var v = Grain.Fbm(x / 9f, y / 2f, s1) + 0.1f; Set(x, y, e ? stone.Cold[1] : lava[Math.Min(6, (int)(v * 6))]); if (!e) Emit(x, y, fire, 0.2f * v); if (y == 131) Put(stone, x, 130, 0.2f); if (y == 137) { Put(stone, x, 138, 0.26f); Put(stone, x, 139, 0.05f); } } foreach (var x in falls) { Fall(x, 56, 133, 14, lava, 34, true); Glow(x, 104, 44, fire, 0.3f); Glow(x, 133, 26, fire, 0.4f); } }
            foreach (var (x, y, r, s, t) in gears) { for (var a = -r - 2; a <= r + 2; a++) for (var b = -r - 2; b <= r + 2; b++) if (Grain.Len(a - 3, b - 4) < r) Set(x + a, y + b, Ink, 0.55f); Gear(x, y, r, s, brass, t); }
            for (var k = 0; k < 6; k++) { var x = dice.Pick(150, 206, 290, 348, 470, 512, 76, 566) + dice.I(-6, 6); Chain(x, 37, dice.I(56, 88), true); } if (form == 1 || hall) for (var k = -1; k <= 1; k += 2) { var x = 320 + k * (hall ? 78 : 150); Chain(x - 8, 37, 62); Chain(x + 8, 37, 62); for (var j = 0; j < 16; j++) { var hw = 12 - j * j / 40; for (var i = -hw; i <= hw; i++) if (j < 2 && Math.Abs(i) < hw - 1) { Set(x + i, 60 + j, lava[4 - j]); Emit(x + i, 60 + j, fire, 0.25f); } else Put(iron, x + i, 60 + j, -0.02f - 0.02f * (i + 4) + (j == 5 ? 0.12f : 0), 1, 0.35f); Set(x - hw - 1, 60 + j, Ink); Set(x + hw + 1, 60 + j, Ink); } Glow(x, 60, 22, fire, 0.4f); }
            Box(metal, 204, 152, 236, 157, 0.18f); Box(metal, 212, 157, 228, 163, 0.04f); Box(metal, 207, 163, 233, 168, 0.1f); Sword(228, 154, 15); if (hall) Circle(320, 190, 72, Ramp(5, "5a1410", "b03a18", "ff8a2c", "ffd47a", "fff6dc"));
            Ashes(7); Air(new EmitterConfig { Rate = 7, Lifetime = (1.4f, 3f), Area = (0, 120, W, 40), Vx = (-8, 8), Vy = (-40, -16), Wobble = 14, Colors = new[] { lava[5], lava[4], lava[3], lava[2], lava[1] }, Capacity = 26 }); Fog(120, 30, 5, new Rgba(120, 64, 48), 0.45f);
        }
    }
}
