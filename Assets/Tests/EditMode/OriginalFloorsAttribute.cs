using System;
using LastWish.Domain;
using NUnit.Framework;
using NUnit.Framework.Interfaces;

namespace LastWish.Tests
{
    /// <summary>The first floors as in the original game (15 % more each) while a test compares the enemies with it or with the numbers they were designed
    /// with. In a real run floors 1 to 4 are harder: <see cref="FloorCurve.EarlyLife"/>.</summary>
    [AttributeUsage(AttributeTargets.Class | AttributeTargets.Method)]
    public sealed class OriginalFloorsAttribute : Attribute, ITestAction
    {
        private static readonly double[] Original = { 1, 1.15, 1.30, 1.45 };
        private double[] life, blow;
        public ActionTargets Targets => ActionTargets.Test;
        public void BeforeTest(ITest test)
        {
            life = (double[])FloorCurve.EarlyLife.Clone(); blow = (double[])FloorCurve.EarlyBlow.Clone();
            for (var i = 0; i < Original.Length; i++) FloorCurve.EarlyLife[i] = FloorCurve.EarlyBlow[i] = 1 + .15 * i;
        }
        public void AfterTest(ITest test) { life.CopyTo(FloorCurve.EarlyLife, 0); blow.CopyTo(FloorCurve.EarlyBlow, 0); }
    }
}
