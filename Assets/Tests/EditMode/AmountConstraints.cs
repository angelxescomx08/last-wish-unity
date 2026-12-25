using System.Collections;
using System.Runtime.CompilerServices;
using LastWish.Domain;
using NUnit.Framework.Constraints;

namespace LastWish.Tests
{
    /// <summary>
    /// The amounts of the game are <see cref="Big"/> and the tests write plain numbers. The NUnit that comes with Unity compares a lone one
    /// well, but not inside a tuple nor to say which is larger: this <c>Is</c> (the one every test of this namespace sees) does.
    /// </summary>
    internal class Is : NUnit.Framework.Is
    {
        public static new EqualConstraint EqualTo(object expected)
        {
            var constraint = NUnit.Framework.Is.EqualTo(expected);
            return expected is ITuple ? constraint.Using((IEqualityComparer)Amounts.Rules) : constraint;
        }
        public static new ComparisonConstraint GreaterThan(object expected) => NUnit.Framework.Is.GreaterThan(expected).Using((IComparer)Amounts.Rules);
        public static new ComparisonConstraint GreaterThanOrEqualTo(object expected) => NUnit.Framework.Is.GreaterThanOrEqualTo(expected).Using((IComparer)Amounts.Rules);
        public static new ComparisonConstraint AtLeast(object expected) => GreaterThanOrEqualTo(expected);
        public static new ComparisonConstraint LessThan(object expected) => NUnit.Framework.Is.LessThan(expected).Using((IComparer)Amounts.Rules);
        public static new ComparisonConstraint LessThanOrEqualTo(object expected) => NUnit.Framework.Is.LessThanOrEqualTo(expected).Using((IComparer)Amounts.Rules);
        public static new ComparisonConstraint AtMost(object expected) => LessThanOrEqualTo(expected);

        private sealed class Amounts : IEqualityComparer, IComparer
        {
            public static readonly Amounts Rules = new Amounts();
            private static readonly NUnitComparer Usual = new NUnitComparer();
            private static bool ToBig(object o, out Big value)
            {
                switch (o) { case Big b: value = b; return true; case int i: value = i; return true; case long l: value = l; return true; case System.Numerics.BigInteger n: value = n; return true; default: value = default; return false; }
            }
            public new bool Equals(object x, object y)
            {
                if (x is ITuple a && y is ITuple b)
                {
                    if (a.Length != b.Length) return false;
                    for (var i = 0; i < a.Length; i++) if (!Equals(a[i], b[i])) return false;
                    return true;
                }
                return (x is Big || y is Big) && ToBig(x, out var left) && ToBig(y, out var right) ? left == right : object.Equals(x, y);
            }
            public int GetHashCode(object o) => 0;
            public int Compare(object x, object y) =>
                (x is Big || y is Big) && ToBig(x, out var left) && ToBig(y, out var right) ? left.CompareTo(right) : Usual.Compare(x, y);
        }
    }
}
