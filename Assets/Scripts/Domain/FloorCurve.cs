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
        /// player gets where he should now that the fifth floor ends the game (user, 2026-12-27: «no deberías poderte pasar el juego la primera vez si eres un novato. Si eres medio […] algunas veces si tienes
        /// un mazo fuerte. Y ya en modo experto, pues sí deberías ser capaz»): with the bots, few novices finish it, half of the middling ones and seven masters in ten (docs/enemies.md).
        /// Softer from the second floor since the cards draw, give mana, shield and heal less (user, 2026-12-28: «vas a tener que volver a balancear el daño de los enemigos»); they were 1.45, 1.9, 2.9, 5 and 1.3, 1.7, 2.3, 3.2.</summary>
        public static readonly double[] EarlyLife = { 1.45, 1.9, 2.8, 4.6 }, EarlyBlow = { 1.3, 1.65, 2.2, 3.0 };
        /// <summary>What the plain fights of the first floors have on top (not the elites nor the bosses): half of them ended without a scratch (user, 2026-12-25).</summary>
        public static readonly double[] FightLife = { 1.1, 1.05, 1.05, 1.1, 1.05, 1.02 }, FightBlow = { 1.3, 1.15, 1.15, 1.2, 1.15, 1.1 };
        /// <summary>The enemies of a plain fight of that floor, toughened.</summary>
        public static System.Collections.Generic.List<EnemyState> Toughen(System.Collections.Generic.List<EnemyState> enemies, int floor)
        {
            if (floor >= 1 && floor <= FightLife.Length) foreach (var enemy in enemies) enemy.Toughen(FightLife[floor - 1], FightBlow[floor - 1]);
            return enemies;
        }
        /// <summary>What the bosses of the first floors have on top; the last value is that of the boss that ends the game (<see cref="RunState.LastFloor"/>), and the ones after it go back to the value before.</summary>
        public static readonly double[] BossLife = { 1.05, 1.1, 1.25, 1.32, 2.0 }, BossBlow = { 1, 1.05, 1.12, 1.17, 1.45 };
        /// <summary>Life and blows of each boss, so that the ones of a floor are as dangerous as each other: the same decks lost 20 % of their life to two of the first floor and 2 to 9 % to the other five (788 runs, 2026-12-27).</summary>
        private static readonly System.Collections.Generic.Dictionary<string, (double life, double blow)> BossWeight = new System.Collections.Generic.Dictionary<string, (double, double)>
        {
            ["micelida"] = (.82, .64), ["inquisidor"] = (.88, .74), ["roble"] = (1.08, 1.14), ["sierpe"] = (1.06, 1.08), ["lapida"] = (1.16, 1.36), ["caballero"] = (1.14, 1.28), ["tejedora"] = (1.24, 1.5),
            ["reina_espejos"] = (.93, .86), ["nigromante"] = (1.05, 1.06), ["kraken"] = (1.12, 1.22), ["hidra"] = (1.24, 1.5),
            ["liche"] = (.87, .84), ["dragona"] = (.95, .92), ["invierno"] = (1.1, 1.17), ["relojero"] = (1.18, 1.32), ["toro"] = (.93, .9), ["herrero"] = (1.13, 1.2), ["parca"] = (1.05, 1.06), ["luna"] = (1.05, 1.06),
        };
        /// <summary>The enemies of a boss fight of that floor, evened out and toughened.</summary>
        public static System.Collections.Generic.List<EnemyState> ToughenBoss(System.Collections.Generic.List<EnemyState> enemies, string key, int floor)
        {
            var (life, blow) = BossWeight.TryGetValue(key, out var own) ? own : (1.0, 1.0); var at = floor <= BossLife.Length ? floor - 1 : Gentle - 1; if (floor >= 1) { life *= BossLife[at]; blow *= BossBlow[at]; }
            if (life != 1 || blow != 1) foreach (var enemy in enemies) enemy.Toughen(life, blow); return enemies;
        }
        /// <summary>Extra over the floor before on floor 5, and by how much the step (as a power of ten) is multiplied on each floor after it. Steeper each time the user gave her more
        /// to choose from (.55 and .32, then .70 and .38, before the game had an end): whoever got past the fourth floor finished it almost always, novice included.</summary>
        public const double LifeStart = .92, LifeRise = 1.12, BlowStart = .52, BlowRise = 1.12;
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
