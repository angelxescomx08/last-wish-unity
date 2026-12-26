using System.Numerics;
using LastWish.Domain;

namespace LastWish.Presentation
{
    public static class Numbers
    {
        /// <summary>BigValue.format_int: "1.5K", "2.0M"… and "5.67e45" from 10^15 on (<see cref="Big.Short"/>).</summary>
        public static string FormatInt(Big value) => value.Short();
        public static string FormatInt(long value) => ((Big)value).Short();
        public static string FormatInt(BigInteger value) => ((Big)value).Short();

        /// <summary>Beside an icon (block, an intent): every digit up to 9999, then "12.3K".</summary>
        public static string Badge(Big value) => value < 10000 && value > -10000 ? value.ToString() : value.Short();
        /// <summary>A factor kept in hundredths, the way the Multi is written: "×3", "×2,5", "×1.2K".</summary>
        public static string Times(Big hundredths)
        {
            var whole = hundredths / 100; if (whole >= 100) return "×" + Badge(whole);
            var rest = (hundredths % 100).Count(99) / 10; return "×" + whole + (rest > 0 ? "," + rest : "");
        }
        /// <summary>In the corner of a small icon (statuses): five letters at most while it can be, "1.2K", "34K", "5e45".</summary>
        public static string Tiny(Big value)
        {
            if (value < 1000 && value > -1000 || value.IsInfinite) return value.IsInfinite ? "INF" : value.ToString();
            return Cut(value.Short(), 0);
        }
        /// <summary>Leaves one decimal where it says something ("1.2K"), none after two digits ("34K") and <paramref name="huge"/> before an exponent.</summary>
        private static string Cut(string text, int huge)
        {
            var dot = text.IndexOf('.'); if (dot < 0) return text;
            var after = dot + 1; while (after < text.Length && char.IsDigit(text[after])) after++;
            var keep = text.IndexOf('e') >= 0 ? huge : dot == 1 ? 1 : 0;
            return keep == 0 ? text.Substring(0, dot) + text.Substring(after) : text.Substring(0, dot + 1 + keep) + text.Substring(after);
        }
        /// <summary>"45/80" on a life bar; both short when either is too long for it.</summary>
        public static string Pair(Big current, Big maximum) => Num.Max(current, maximum) < 100000 ? current + "/" + maximum : Cut(current.Short(), 1) + "/" + Cut(maximum.Short(), 1);

        /// <summary>gold_hud.format_gold: "1 234" below a million, then suffixes.</summary>
        public static string FormatGold(Big amount)
        {
            var size = amount < 0 ? -amount : amount;
            if (size >= 1000000) return amount.Short();
            return (amount < 0 ? "-" : "") + size.Count().ToString("#,0", System.Globalization.CultureInfo.InvariantCulture).Replace(",", " ");
        }
    }
}
