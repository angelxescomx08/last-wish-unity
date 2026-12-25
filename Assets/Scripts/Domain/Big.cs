using System;
using System.Globalization;
using System.Numerics;

namespace LastWish.Domain
{
    /// <summary>
    /// A game number with no ceiling (user rule 2026-12-24: every number must be able to reach monstrous values, like Balatro).
    /// Up to 10^15 it is an exact whole number; above, sixteen digits and an exponent that itself reaches 10^308, so a number can
    /// grow to 10^(10^308) and then becomes <see cref="Infinite"/>. Two doubles: as cheap as an int in the fights the bots play.
    /// Arithmetic follows the integer rules of the game (a division drops the fraction). There is no conversion back to int on
    /// purpose: a count (cards, hits, turns) asks for <see cref="Count"/>, which says it may be cut.
    /// </summary>
    public readonly struct Big : IEquatable<Big>, IEquatable<int>, IEquatable<long>, IEquatable<BigInteger>, IComparable<Big>, IComparable
    {
        private const double Exact = 1e15; private const int ExactDigits = 15;
        /// <summary>Exact value when <see cref="e"/> is 0; otherwise 1 ≤ |m| &lt; 10 and the number is m × 10^e.</summary>
        private readonly double m, e;
        private Big(double mantissa, double exponent) { m = mantissa; e = exponent; }

        public static readonly Big Zero = default, One = new Big(1, 0), Infinite = new Big(1, double.PositiveInfinity);
        public bool IsInfinite => double.IsPositiveInfinity(e);
        /// <summary>Above 10^15 only the first digits are kept.</summary>
        public bool IsHuge => e > 0;
        /// <summary>First digits (1 ≤ |x| &lt; 10) and power of ten, for the screen.</summary>
        public (double digits, double power) Scientific()
        {
            if (e > 0 || m == 0) return (m, e);
            var p = Math.Floor(Math.Log10(Math.Abs(m))); var d = m / Math.Pow(10, p);
            if (Math.Abs(d) >= 10) { d /= 10; p++; } else if (Math.Abs(d) < 1) { d *= 10; p--; }
            return (d, p);
        }

        private static Big Make(double mantissa, double exponent)
        {
            if (mantissa == 0) return default;
            if (double.IsPositiveInfinity(exponent) || double.IsNaN(exponent)) return new Big(mantissa < 0 ? -1 : 1, double.PositiveInfinity);
            var size = Math.Abs(mantissa);
            if (size < 1 || size >= 10)
            {
                var shift = Math.Floor(Math.Log10(size)); mantissa /= Math.Pow(10, shift); exponent += shift;
                size = Math.Abs(mantissa); if (size >= 10) { mantissa /= 10; exponent++; } else if (size < 1) { mantissa *= 10; exponent--; }
            }
            return exponent < ExactDigits ? new Big(Math.Round(mantissa * Math.Pow(10, exponent)), 0) : new Big(mantissa, exponent);
        }
        /// <summary>A whole number held in a double.</summary>
        private static Big Whole(double value) => Math.Abs(value) < Exact ? new Big(value, 0) : Make(value, 0);

        public static implicit operator Big(int value) => new Big(value, 0);
        public static implicit operator Big(long value) => value > -(long)Exact && value < (long)Exact ? new Big(value, 0) : Make(value, 0);
        public static implicit operator Big(BigInteger value)
        {
            if (BigInteger.Abs(value) < (long)Exact) return new Big((double)value, 0);
            var power = Math.Floor(BigInteger.Log10(BigInteger.Abs(value))); var cut = Math.Max(0, power - 20);
            return Make((double)(value / BigInteger.Pow(10, (int)cut)), cut);
        }
        /// <summary>The whole part of a computed value.</summary>
        public static Big Floor(double value) => double.IsNaN(value) ? default : double.IsPositiveInfinity(value) ? Infinite : Whole(Math.Floor(value));
        public static Big Round(double value) => Whole(Math.Round(value, MidpointRounding.ToEven));
        /// <summary>digits × 10^power (no fraction is kept).</summary>
        public static Big Scaled(double digits, double power) => power <= 0 ? Floor(digits * Math.Pow(10, power)) : Make(digits, power);
        /// <summary>2^times, for the rules that double something again and again.</summary>
        public static Big PowerOfTwo(Big times)
        {
            if (times <= 0) return 1;
            if (times.e > 0) return Power(10, times.ToDouble() * Math.Log10(2));
            return times.m <= 49 ? Whole(Math.Pow(2, times.m)) : Power(10, times.m * Math.Log10(2));
        }
        private static Big Power(double ten, double exponent)
        { if (double.IsInfinity(exponent)) return Infinite; var whole = Math.Floor(exponent); return Make(Math.Pow(ten, exponent - whole), whole); }

        public static Big operator +(Big a, Big b)
        {
            if (a.e == 0 && b.e == 0) return Whole(a.m + b.m);
            if (a.IsInfinite || b.IsInfinite) return a.IsInfinite && b.IsInfinite && a.m != b.m ? default : a.IsInfinite ? a : b;
            var (am, ae) = a.Scientific(); var (bm, be) = b.Scientific();
            if (am == 0) return b; if (bm == 0) return a;
            if (ae < be) { var t = am; am = bm; bm = t; t = ae; ae = be; be = t; }
            return ae - be > 18 ? Make(am, ae) : Make(am + bm * Math.Pow(10, be - ae), ae);
        }
        public static Big operator -(Big a) => new Big(-a.m, a.e);
        public static Big operator -(Big a, Big b) => a + -b;
        public static Big operator *(Big a, Big b)
        {
            if (a.m == 0 || b.m == 0) return default;
            if (a.e == 0 && b.e == 0) { var p = a.m * b.m; if (Math.Abs(p) < Exact) return new Big(p, 0); }
            var (am, ae) = a.Scientific(); var (bm, be) = b.Scientific();
            return Make(am * bm, ae + be);
        }
        public static Big operator /(Big a, Big b)
        {
            if (b.m == 0) throw new DivideByZeroException();
            if (a.e == 0 && b.e == 0) return new Big(Math.Truncate(a.m / b.m), 0);
            if (a.IsInfinite) return a; if (b.IsInfinite || a.m == 0) return default;
            var (am, ae) = a.Scientific(); var (bm, be) = b.Scientific();
            return ae - be < ExactDigits ? new Big(Math.Truncate(am / bm * Math.Pow(10, ae - be)), 0) : Make(am / bm, ae - be);
        }
        /// <summary>What is left of a whole division (0 for a number so large that its last digits are not kept).</summary>
        public static Big operator %(Big a, Big b) => a.e == 0 && b.e == 0 ? new Big(a.m % b.m, 0) : a.e == 0 ? a : default;
        public static Big operator ++(Big a) => a + 1;
        public static Big operator --(Big a) => a - 1;

        public static bool operator <(Big a, Big b) => a.CompareTo(b) < 0;
        public static bool operator >(Big a, Big b) => a.CompareTo(b) > 0;
        public static bool operator <=(Big a, Big b) => a.CompareTo(b) <= 0;
        public static bool operator >=(Big a, Big b) => a.CompareTo(b) >= 0;
        public static bool operator ==(Big a, Big b) => a.m == b.m && a.e == b.e;
        public static bool operator !=(Big a, Big b) => !(a == b);
        public int CompareTo(Big other)
        {
            if (e == other.e) return m.CompareTo(other.m);
            if (m < 0 != other.m < 0) return m < 0 ? -1 : 1;
            return (e > other.e ? 1 : -1) * (m < 0 || other.m < 0 ? -1 : 1);
        }
        public int CompareTo(object other)
        {
            switch (other)
            {
                case null: return 1;
                case Big b: return CompareTo(b);
                case int i: return CompareTo((Big)i);
                case long l: return CompareTo((Big)l);
                case BigInteger n: return CompareTo((Big)n);
                case double d: return ToDouble().CompareTo(d);
                case float f: return ToDouble().CompareTo(f);
                default: throw new ArgumentException(nameof(other));
            }
        }
        public bool Equals(Big other) => this == other;
        public bool Equals(int other) => this == (Big)other;
        public bool Equals(long other) => this == (Big)other;
        public bool Equals(BigInteger other) => this == (Big)other;
        public override bool Equals(object other) => other is Big b ? this == b : other is int i ? this == (Big)i : other is long l ? this == (Big)l : other is BigInteger n && this == (Big)n;
        public override int GetHashCode() => e == 0 ? m.GetHashCode() : m.GetHashCode() * 31 + e.GetHashCode();

        public static Big Max(Big a, Big b) => a >= b ? a : b;
        public static Big Min(Big a, Big b) => a <= b ? a : b;
        /// <summary>Never below zero.</summary>
        public static Big Positive(Big value) => value.m > 0 ? value : default;
        /// <summary>value × percent / 100, rounded to the nearest and at least 1 for a positive value.</summary>
        public static Big Percent(Big value, Big percent) => value <= 0 ? value : Max(1, (value * percent + 50) / 100);

        /// <summary>value × a fraction, rounded to the nearest (prices, gold).</summary>
        public Big Times(double factor) { if (e == 0) return Round(m * factor); return Make(m * factor, e); }

        /// <summary>The whole part of value × a fraction (the life of a member of a group).</summary>
        public Big Part(double factor) { if (e == 0) return Floor(m * factor); return Make(m * factor, e); }

        /// <summary>As a number of things to do or to draw: never more than <paramref name="most"/>.</summary>
        public int Count(int most = int.MaxValue) => e > 0 || m >= most ? m < 0 ? int.MinValue : most : m <= int.MinValue ? int.MinValue : (int)m;
        public long CountLong() => e > 3 || Math.Abs(m) >= 9.2e18 ? m < 0 ? long.MinValue : long.MaxValue : e > 0 ? (long)(m * Math.Pow(10, e)) : (long)m;
        public double ToDouble() => e == 0 ? m : e > 308 ? m < 0 ? double.NegativeInfinity : double.PositiveInfinity : m * Math.Pow(10, e);
        /// <summary>part / whole between 0 and 1 (life bars).</summary>
        public static double Share(Big part, Big whole)
        {
            if (part <= 0 || whole <= 0) return 0; if (part >= whole) return 1;
            if (part.e == 0 && whole.e == 0) return part.m / whole.m;
            if (whole.IsInfinite) return 0;
            var (pm, pe) = part.Scientific(); var (wm, we) = whole.Scientific();
            return pm / wm * Math.Pow(10, pe - we);
        }
        /// <summary>The base-10 logarithm (0 for anything below 1): how large a number feels.</summary>
        public double Log10() { if (m <= 0) return 0; if (IsInfinite) return double.PositiveInfinity; return e + Math.Log10(m); }

        private static readonly string[] Suffixes = { "", "K", "M", "B", "T" };
        /// <summary>For the player: every digit below a million, then "1.2M", "3.4B"… and "5.67e45" from 10^15 on.</summary>
        public override string ToString() => Math.Abs(m) < 1e6 && e == 0 ? m.ToString("0", CultureInfo.InvariantCulture) : Short();
        /// <summary>"1.5K", "2.0M"… (the digits are cut, never rounded up) and "5.67e45" from 10^15 on; the short form of the bars and faces.</summary>
        public string Short()
        {
            if (m < 0) return "-" + (-this).Short();
            if (IsInfinite) return "INFINITO";
            if (e == 0 && m < 1000) return m.ToString("0", CultureInfo.InvariantCulture);
            var (digits, power) = Scientific();
            if (power < 15)
            {
                var step = (int)(power / 3);
                var tenths = Math.Truncate(m * 10 / Math.Pow(10, 3 * step));
                return Math.Truncate(tenths / 10).ToString("0", CultureInfo.InvariantCulture) + "." + (tenths % 10).ToString("0", CultureInfo.InvariantCulture) + Suffixes[step];
            }
            if (power >= 10000) return "1e" + Floor(power).Short();   // the first digits say nothing any more: "1e123.4K"
            var cut = Math.Truncate(digits * 100 + 1e-9) / 100;
            return cut.ToString("0.##", CultureInfo.InvariantCulture) + "e" + power.ToString("0", CultureInfo.InvariantCulture);
        }
        /// <summary>All of it, for the checkpoint: the digits up to 10^15, "1.234567e20" above.</summary>
        public string Save()
        {
            if (IsInfinite) return m < 0 ? "-Infinity" : "Infinity";
            return e == 0 ? m.ToString("0", CultureInfo.InvariantCulture) : m.ToString("R", CultureInfo.InvariantCulture) + "e" + e.ToString("R", CultureInfo.InvariantCulture);
        }
        /// <summary>Reads what <see cref="Save"/> wrote.</summary>
        public static bool TryParse(string text, out Big value)
        {
            value = default; if (string.IsNullOrEmpty(text)) return false;
            if (text == "Infinity") { value = Infinite; return true; }
            var cut = text.IndexOf('e');
            if (!double.TryParse(cut < 0 ? text : text.Substring(0, cut), NumberStyles.Float, CultureInfo.InvariantCulture, out var digits) || double.IsNaN(digits) || double.IsInfinity(digits)) return false;
            var power = 0.0; if (cut >= 0 && (!double.TryParse(text.Substring(cut + 1), NumberStyles.Float, CultureInfo.InvariantCulture, out power) || double.IsNaN(power) || power < 0)) return false;
            value = cut < 0 ? Whole(Math.Round(digits)) : Make(digits, power); return true;
        }
    }
    /// <summary>Math.Min and Math.Max for the rules: whole counts stay int, amounts are <see cref="Big"/>.</summary>
    public static class Num
    {
        public static int Max(int a, int b) => a > b ? a : b;
        public static int Min(int a, int b) => a < b ? a : b;
        public static Big Max(Big a, Big b) => a >= b ? a : b;
        public static Big Min(Big a, Big b) => a <= b ? a : b;
        public static double Max(double a, double b) => Math.Max(a, b);
        public static double Min(double a, double b) => Math.Min(a, b);
    }
}
