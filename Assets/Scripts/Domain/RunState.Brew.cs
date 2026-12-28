using System;

namespace LastWish.Domain
{
    /// <summary>What El Brujo can still do for a card.</summary>
    public enum BrewStep { None, Improve, Gild, Diamond }

    /// <summary>
    /// El Brujo beyond the improvement (user, 2026-12-27: «que el oro sí te sirva, que no se te quede»): a card already improved can be made golden, and a golden one, of diamond. It is what the gold of a long run
    /// is for: dear from the first and dearer each time, so that there is always something to save for. An unimproved golden card is improved first.
    /// </summary>
    public sealed partial class RunState
    {
        private static readonly int[] GildPrices = { 220, 300, 420, 600, 850 };
        /// <summary>A diamond costs so many times what gilding does, and each card he has worked on this way makes the next one so much dearer (per cent).</summary>
        public const int DiamondTimes = 3, GildClimb = 30;
        /// <summary>Cards he has made golden or of diamond in this run.</summary>
        public int Gilded { get; private set; }

        public BrewStep NextBrew(CardDefinition card)
        {
            if (card == null || card.Id.StartsWith("status_", StringComparison.Ordinal)) return BrewStep.None;
            if (!card.Upgraded) return BrewStep.Improve;
            if (Roster != EnemyRoster.Expanded) return BrewStep.None;
            return card.Chroma == ChromaKind.None ? BrewStep.Gild : card.Chroma == ChromaKind.Golden ? BrewStep.Diamond : BrewStep.None;
        }

        /// <summary>What gilding a card of <paramref name="rarity"/> costs now.</summary>
        public Big GildPriceFor(int rarity, bool diamond = false)
        {
            Big price = GildPrices[Math.Max(1, Math.Min(5, rarity)) - 1] * (diamond ? DiamondTimes : 1); var climb = Gilded * Math.Log10(1 + GildClimb / 100.0);
            price = climb < 12 ? price.Times(Math.Pow(10, climb)) : price * Big.Scaled(Math.Pow(10, climb % 1), Math.Floor(climb));
            return UpgradeDiscount ? Num.Max(1, price / 2) : price;
        }
        public Big BrewPrice(CardDefinition card)
        {
            switch (NextBrew(card)) { case BrewStep.Improve: return UpgradePrice(card); case BrewStep.Gild: return GildPriceFor(card.Rarity); case BrewStep.Diamond: return GildPriceFor(card.Rarity, true); default: return 0; }
        }
        /// <summary>The card as it would come out of the cauldron.</summary>
        public CardDefinition Brewed(CardDefinition card)
        {
            switch (NextBrew(card)) { case BrewStep.Improve: return card.Upgrade(); case BrewStep.Gild: return card.WithChroma(ChromaKind.Golden); case BrewStep.Diamond: return card.WithChroma(ChromaKind.Diamond); default: return card; }
        }
        public bool CanBrew(CardDefinition card) => NextBrew(card) != BrewStep.None && Gold >= BrewPrice(card);
        /// <summary>Pays for the next thing he can do to the card and does it.</summary>
        public bool BuyBrew(int index)
        {
            if (index < 0 || index >= deck.Count || !CanBrew(deck[index])) return false;
            var card = deck[index]; var step = NextBrew(card); if (step == BrewStep.Improve) return BuyUpgrade(index);
            Gold -= BrewPrice(card); deck[index] = Brewed(card); Gilded = Clamp((long)Gilded + 1); return true;
        }
    }
}
