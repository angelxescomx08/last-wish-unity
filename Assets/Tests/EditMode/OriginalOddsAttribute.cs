using System;
using LastWish.Domain;
using NUnit.Framework;
using NUnit.Framework.Interfaces;
using RunState = LastWish.Domain.RunState;

namespace LastWish.Tests
{
    /// <summary>Rarities and goldens as often as in the original game, while a test compares a run with it or needs to see every card in few offers.
    /// In a real run they are rarer: <see cref="RunState.BaseRarityWeight"/>.</summary>
    [AttributeUsage(AttributeTargets.Class | AttributeTargets.Method)]
    public sealed class OriginalOddsAttribute : Attribute, ITestAction
    {
        private double[] rarity, stellar, golden; private int[] luck;
        public ActionTargets Targets => ActionTargets.Test;
        public void BeforeTest(ITest test)
        {
            rarity = (double[])RunState.BaseRarityWeight.Clone(); stellar = (double[])RunState.StellarRarityWeight.Clone();
            golden = (double[])Tuning.GoldenChance.Clone(); luck = (int[])RunState.WonRelicLuck.Clone();
            new[] { 50.0, 28.0, 14.0, 6.0, 2.0 }.CopyTo(RunState.BaseRarityWeight, 0); new[] { 0.0, 40.0, 34.0, 18.0, 8.0 }.CopyTo(RunState.StellarRarityWeight, 0);
            new[] { 0.05, 0.08, 0.06 }.CopyTo(Tuning.GoldenChance, 0); new[] { 0, 0 }.CopyTo(RunState.WonRelicLuck, 0);
        }
        public void AfterTest(ITest test)
        {
            rarity.CopyTo(RunState.BaseRarityWeight, 0); stellar.CopyTo(RunState.StellarRarityWeight, 0); golden.CopyTo(Tuning.GoldenChance, 0); luck.CopyTo(RunState.WonRelicLuck, 0);
        }
    }
}
