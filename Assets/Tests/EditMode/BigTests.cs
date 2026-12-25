using System;
using System.Globalization;
using LastWish.Domain;
using LastWish.Presentation;
using NUnit.Framework;

namespace LastWish.Tests
{
    /// <summary>The number every amount of the game is made of: exact while it is small, never full.</summary>
    public sealed class BigTests
    {
        private static Big Ten(int power) => Big.TryParse("1e" + power.ToString(CultureInfo.InvariantCulture), out var b) ? b : throw new ArgumentException();

        [Test] public void SmallAmountsAreExactWholeNumbers()
        {
            Assert.That((Big)7 + 5, Is.EqualTo(12)); Assert.That((Big)7 - 12, Is.EqualTo(-5)); Assert.That((Big)7 * 6, Is.EqualTo(42));
            Assert.That((Big)7 / 2, Is.EqualTo(3)); Assert.That((Big)(-7) / 2, Is.EqualTo(-3), "cut like the integers they replaced"); Assert.That((Big)7 % 4, Is.EqualTo(3));
            Assert.That((Big)999999999999L * 1000 + 1, Is.EqualTo(999999999999001L), "every digit up to 10^15");
            Assert.That(Big.Positive(-4), Is.EqualTo(0)); Assert.That(Big.Percent(33, 50), Is.EqualTo(17));
        }

        [Test] public void NothingOverflowsAndTheOrderHolds()
        {
            Big n = int.MaxValue; for (var i = 0; i < 10; i++) { var next = n * n; Assert.That(next > n, Is.True); n = next; }
            Assert.That(n.Log10(), Is.EqualTo(Math.Log10(int.MaxValue) * 1024).Within(0.01));
            Assert.That(n - n, Is.EqualTo(0)); Assert.That(n + 1 >= n, Is.True); Assert.That(n - 1 <= n, Is.True); Assert.That(-n < 0, Is.True);
            Assert.That(Ten(400) / Ten(398), Is.EqualTo(100)); Assert.That(Ten(400) * Ten(400) == Ten(800), Is.True);
            Assert.That(Big.PowerOfTwo(10), Is.EqualTo(1024)); Assert.That(Big.PowerOfTwo(100).Log10(), Is.EqualTo(30.103).Within(0.001));
            Assert.That(Big.PowerOfTwo(5000).IsInfinite, Is.False); Assert.That(Big.PowerOfTwo(5000).Count(), Is.EqualTo(int.MaxValue), "a counter fills up, the amount does not");
        }

        [Test] public void AtTheVeryTopThereIsInfinityAndItStaysThere()
        {
            Assert.That(Big.Infinite.IsInfinite, Is.True); Assert.That(Big.Infinite > Big.PowerOfTwo(int.MaxValue), Is.True); Assert.That((Big.Infinite + 1).IsInfinite, Is.True);
            Assert.That((Big.Infinite - 5).IsInfinite, Is.True); Assert.That(Big.Infinite - Big.Infinite, Is.EqualTo(0)); Assert.That(Big.Infinite * 0, Is.EqualTo(0)); Assert.That((Big.Infinite / 2).IsInfinite, Is.True); Assert.That((Big)5 / Big.Infinite, Is.EqualTo(0));
            Assert.That(Big.Share(5, Big.Infinite), Is.EqualTo(0)); Assert.That(Big.Share(Big.Infinite, Big.Infinite), Is.EqualTo(1));
        }

        [Test] public void BarsMeasureAnySize()
        {
            Assert.That(Big.Share(25, 100), Is.EqualTo(0.25)); Assert.That(Big.Share(-3, 100), Is.EqualTo(0)); Assert.That(Big.Share(200, 100), Is.EqualTo(1)); Assert.That(Big.Share(5, 0), Is.EqualTo(0));
            Assert.That(Big.Share(Ten(500), Ten(500) * 4), Is.EqualTo(0.25).Within(1e-9));
        }

        [TestCase("0", "0", "0"), TestCase("999", "999", "999"), TestCase("1500", "1500", "1.5K"), TestCase("999999", "999999", "999.9K"), TestCase("1000000", "1.0M", "1.0M"), TestCase("-2500000", "-2.5M", "-2.5M"),
            TestCase("123456789012345", "123.4T", "123.4T"), TestCase("999999999999999", "999.9T", "999.9T"), TestCase("1e15", "1e15", "1e15"), TestCase("5.67e20", "5.67e20", "5.67e20"), TestCase("5.678e45", "5.67e45", "5.67e45"), TestCase("1.5e1234567", "1e1.2M", "1e1.2M")]
        public void ThePlayerReadsThemShort(string saved, string full, string brief)
        {
            Assert.That(Big.TryParse(saved, out var n), Is.True);
            Assert.That(n.ToString(), Is.EqualTo(full)); Assert.That(n.Short(), Is.EqualTo(brief)); Assert.That(Numbers.FormatInt(n), Is.EqualTo(brief)); Assert.That(brief.Length, Is.LessThanOrEqualTo(9));
        }

        [Test] public void GoldKeepsItsThousandsApart()
        {
            Assert.That(Numbers.FormatGold(1234), Is.EqualTo("1 234")); Assert.That(Numbers.FormatGold(-1234), Is.EqualTo("-1 234")); Assert.That(Numbers.FormatGold(12), Is.EqualTo("12"));
            Assert.That(Numbers.FormatGold(2500000), Is.EqualTo("2.5M")); Assert.That(Numbers.FormatGold(Ten(60)), Is.EqualTo("1e60"));
        }

        [Test] public void ASaveKeepsTheWholeNumberWhateverTheSize()
        {
            foreach (var n in new[] { Big.Zero, 7, -7, 123456789, 999999999999999L, Ten(15) + 12345, Ten(40) * 7, Big.PowerOfTwo(3333), -Big.PowerOfTwo(3333), Big.Infinite })
            { Assert.That(Big.TryParse(n.Save(), out var back), Is.True, n.Save()); Assert.That(back == n, Is.True, n.Save()); }
            foreach (var bad in new[] { "", "abc", "1e", "NaN", null }) Assert.That(Big.TryParse(bad, out _), Is.False, bad);
        }

        [Test] public void MultiplyingByAFractionRoundsLikeBefore()
        {
            Assert.That(((Big)10).Part(0.25), Is.EqualTo(2)); Assert.That(((Big)50).Part(1.15), Is.EqualTo(57)); Assert.That(Ten(300).Part(0.5).Log10(), Is.EqualTo(299.699).Within(0.001));
        }
    }
}
