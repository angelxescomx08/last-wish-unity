using System;

namespace LastWish.Domain
{
    /// <summary>
    /// How much stronger the enemies of a floor are. The first <see cref="Gentle"/> floors have their own values. From there every
    /// floor multiplies the one before, and the zeros it adds grow in proportion on every floor: a deck whose damage multiplies itself
    /// is caught in the end too, and the climb never ends (user rule 2026-12-24: harder and harder, faster and faster). Life climbs
    /// faster than the blows: a deep floor asks for a stronger deck, it does not simply kill in one turn. The gold follows the life
    /// (<see cref="RunState.AfterCombat"/>), so going deeper always pays more. Tuned with the bots: docs/enemies.md.
    /// </summary>
    public static class FloorCurve
    {
        public const int Gentle = 4;
        /// <summary>Floors 1 to 4 against what the enemies were designed with. They used to begin at 1 and add 15 % each: too easy (user, 2026-12-24). They are set so that each
        /// player gets where he should (user, 2026-12-26: the first three have to cost a novice but not be impossible, a middling one gets through them or falls in the third, a master goes on most of the
        /// times), after the general balance of the cards (<see cref="Rebalance"/>): the first three came down and from the fifth on the climb is steeper.</summary>
        public static readonly double[] EarlyLife = { 1.3, 1.45, 1.8, 2.4 }, EarlyBlow = { 1.2, 1.4, 1.65, 2.0 };
        /// <summary>What the plain fights of the first floors have on top (not the elites nor the bosses): half of them ended without a scratch (user, 2026-12-25).</summary>
        public static readonly double[] FightLife = { 1.1, 1.05, 1.05, 1.1, 1.05, 1.02 }, FightBlow = { 1.3, 1.15, 1.15, 1.2, 1.15, 1.1 };
        /// <summary>The enemies of a plain fight of that floor, toughened.</summary>
        public static System.Collections.Generic.List<EnemyState> Toughen(System.Collections.Generic.List<EnemyState> enemies, int floor)
        {
            if (floor >= 1 && floor <= FightLife.Length) foreach (var enemy in enemies) enemy.Toughen(FightLife[floor - 1], FightBlow[floor - 1]);
            return enemies;
        }
        /// <summary>Extra over the floor before on floor 5, and by how much the step (as a power of ten) is multiplied on each floor after it. Steeper since the big lot of 2026-12-27: with 500 cards
        /// and 421 relics to choose from whoever got past the fourth floor finished the run almost always, novice included, and the user wants a novice to rarely complete it and an expert almost always. A little steeper again that afternoon (it was .55 and .32), with more gold and shops where a strategy can be looked for.</summary>
        public const double LifeStart = .70, LifeRise = 1.12, BlowStart = .38, BlowRise = 1.12;
        private const int Known = 512;
        private static readonly double[] LifePower = Powers(EarlyLife, LifeStart, LifeRise), BlowPower = Powers(EarlyBlow, BlowStart, BlowRise);

        /// <summary>The multiplier of each floor as a power of ten: it soon stops fitting in a double.</summary>
        private static double[] Powers(double[] early, double start, double rise)
        {
            var a = new double[Known + 1]; a[Gentle] = Math.Log10(early[Gentle - 1]);
            for (var f = Gentle + 1; f <= Known; f++) a[f] = a[f - 1] + Step(f, start, rise);
            return a;
        }
        private static double Step(int floor, double start, double rise) => Math.Log10(1 + start) * Math.Pow(rise, floor - Gentle - 1);
        private static Big Grow(Big value, int floor, double[] early, double[] powers, double start, double rise)
        {
            if (floor <= Gentle) return value.Part(early[Math.Max(1, floor) - 1]);
            var power = powers[Math.Min(floor, Known)];
            for (var f = Known + 1; f <= floor; f++) power += Step(f, start, rise);
            var whole = Math.Floor(power);
            return power < 200 ? value.Part(Math.Pow(10, power)) : value * Big.Scaled(Math.Pow(10, power - whole), whole);
        }
        public static Big Life(Big value, int floor) => Grow(value, floor, EarlyLife, LifePower, LifeStart, LifeRise);
        public static Big Blow(Big value, int floor) => Grow(value, floor, EarlyBlow, BlowPower, BlowStart, BlowRise);
    }
}
