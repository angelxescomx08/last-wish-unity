using System;
using System.Collections.Generic;
using System.IO;
using System.IO.Compression;
using System.Linq;
using LastWish.Presentation;
using NUnit.Framework;

namespace LastWish.Tests
{
    /// <summary>The heroes' metadata against the pixels of the sheets they describe: the contact shadow spans the feet drawn in
    /// that very frame, and the sparks of the attack and of the ability start on the light that is drawn there. A sheet can be
    /// redrawn (docs/pixellab-workflow.md) without touching these tests, as long as its points are measured again.</summary>
    public sealed class HeroSheetPixelsTests
    {
        private const int Cell = HeroSheets.NativeCell, Soles = 93;

        private static HeroSheets Load(string id, out bool[,] opaque)
        {
            var art = new Art(new NullRender(), new FileAssets()); art.LoadCore();
            var sheets = art.Hero(id);
            opaque = PngAlpha.Read(sheets.Frame("idle", 0f, Cell, out _).Texture.Key);
            return sheets;
        }

        [TestCase("warrior")] [TestCase("mage")] [TestCase("rogue")]
        public void TheShadowSpansTheFeetOfEveryFrame(string id)
        {
            var sheets = Load(id, out var opaque);
            foreach (var pair in sheets.Animations)
                for (var f = 0; f < pair.Value.Durations.Length; f++)
                {
                    var t = pair.Value.SecondsUntil(f) + 0.01f;
                    var cell = sheets.Frame(pair.Key, t, Cell, out _);
                    var ground = sheets.GroundAt(pair.Key, t).Value;
                    bool Drawn(int x, int y) => opaque[(int)cell.X + x, (int)cell.Y + y];
                    var low = Enumerable.Range(0, Soles + 1).LastOrDefault(y => Enumerable.Range(0, Cell).Any(x => Drawn(x, y)));
                    var feet = Enumerable.Range(0, Cell).Where(x => Enumerable.Range(Math.Max(0, low - 3), 4).Any(y => y <= low && Drawn(x, y))).ToList();
                    Assert.That(feet, Is.Not.Empty, $"{pair.Key} {f}");
                    Assert.That((ground.x - ground.w / 2, ground.x + ground.w / 2), Is.EqualTo(((float)feet.First(), feet.Last() + 1f)), $"{id} {pair.Key} {f}: the shadow goes from the back foot to the front one");
                }
        }

        [TestCase("warrior")] [TestCase("mage")] [TestCase("rogue")]
        public void TheSparksStartOnTheLightDrawnInTheSheet(string id)
        {
            var sheets = Load(id, out var opaque);
            // the share of drawn pixels in a 9x9 square around a point of that frame: a loose speck does not reach it
            double Around((float x, float y) point, string clip, float seconds)
            {
                var cell = sheets.Frame(clip, seconds, Cell, out _); var drawn = 0;
                for (var dy = -4; dy <= 4; dy++)
                    for (var dx = -4; dx <= 4; dx++)
                    {
                        int x = (int)point.x + dx, y = (int)point.y + dy;
                        if (x >= 0 && y >= 0 && x < Cell && y < Cell && opaque[(int)cell.X + x, (int)cell.Y + y]) drawn++;
                    }
                return drawn / 81.0;
            }
            var cast = sheets.CastPoint.Value; var strike = sheets.StrikePoint.Value;
            Assert.That(Around(cast, "cast", sheets.CastSeconds + 0.01f), Is.GreaterThan(0.25), $"{id}: the ability bursts at ({cast.x}, {cast.y})");
            Assert.That(Around(cast, "cast", sheets.CastSeconds + 0.01f), Is.GreaterThan(Around(cast, "idle", 0f)), $"{id}: and it is the light of the ability, not the figure standing");
            Assert.That(Around(strike, "attack", sheets.StrikeSeconds + 0.01f), Is.GreaterThan(0.05), $"{id}: the blow lands at ({strike.x}, {strike.y})");
        }
    }

    /// <summary>Which pixels of a game PNG are drawn (8-bit RGBA, not interlaced, like the hero sheets).</summary>
    internal static class PngAlpha
    {
        public static bool[,] Read(string key)
        {
            var file = File.ReadAllBytes(Path.Combine(Clips.Root, key + ".png"));
            int Big(int at) => file[at] << 24 | file[at + 1] << 16 | file[at + 2] << 8 | file[at + 3];
            int w = Big(16), h = Big(20), stride = w * 4;
            Assert.That((file[24], file[25], file[28]), Is.EqualTo(((byte)8, (byte)6, (byte)0)), key + ": 8-bit RGBA");
            var data = new MemoryStream();
            for (var at = 8; at + 8 <= file.Length; at += 12 + Big(at))
                if (file[at + 4] == 'I' && file[at + 5] == 'D' && file[at + 6] == 'A' && file[at + 7] == 'T') data.Write(file, at + 8, Big(at));
            data.Position = 2;   // past the zlib header
            var raw = new MemoryStream();
            using (var inflate = new DeflateStream(data, CompressionMode.Decompress)) inflate.CopyTo(raw);
            var rows = raw.ToArray(); var opaque = new bool[w, h];
            var line = new byte[stride]; var above = new byte[stride];
            for (var y = 0; y < h; y++)
            {
                var from = y * (stride + 1); var filter = rows[from];
                for (var i = 0; i < stride; i++)
                {
                    int left = i >= 4 ? line[i - 4] : 0, up = above[i], corner = i >= 4 ? above[i - 4] : 0;
                    line[i] = (byte)(rows[from + 1 + i] + Predicted(filter, left, up, corner));
                    if (i % 4 == 3) opaque[i / 4, y] = line[i] > 0;
                }
                (line, above) = (above, line);
            }
            return opaque;
        }

        private static int Predicted(byte filter, int left, int up, int corner)
        {
            if (filter == 1) return left;
            if (filter == 2) return up;
            if (filter == 3) return (left + up) / 2;
            if (filter != 4) return 0;
            int p = left + up - corner, a = Math.Abs(p - left), b = Math.Abs(p - up), c = Math.Abs(p - corner);
            return a <= b && a <= c ? left : b <= c ? up : corner;
        }
    }
}
