using System;
using System.Collections.Generic;
using System.Linq;

namespace LastWish.Domain
{
    /// <summary>
    /// What is sold for gold, in two rooms (user, 2026-12-26: «una tienda aparte que venda cartas y sobres […] y el otro que sería de puras reliquias, que serían los gachapones»):
    /// the shop has loose cards and packs, and the room of the machine has relics, some of them in sight at a fixed price.
    /// </summary>
    public sealed partial class RunState
    {
        public const int ShopCards = 5, ShopPacks = 5, ShowcaseRelics = 3, RelicPrice = 150;
        private static readonly int[] CardPrices = { 40, 60, 110, 180, 300 };

        /// <summary>What a loose card costs before discounts: by its stars, and as many times as a golden one or a diamond one does.</summary>
        public static int CardPrice(CardDefinition card) => CardPrices[Math.Max(1, Math.Min(CardPrices.Length, card.Rarity)) - 1] * ((int)card.Chroma + 1);

        /// <summary>The shop of this room: loose cards of the hero (the last one Rara or better) and packs, all different. Always the same for the same room and deck.</summary>
        public (List<CardDefinition> cards, List<PackOffer> packs) PickTraderStock()
        {
            var rng = new PyRandom("trader:" + Seed + ":" + Floor + ":" + (CurrentRoomId ?? "None"));
            var pool = PoolForClasses(AllowedCardClasses()).ToList(); var chosen = PickCards(pool, ShopCards - 1, rng, Luck);
            chosen.AddRange(PickCards(pool.Where(c => c.Rarity >= 3 && !chosen.Contains(c)), 1, rng, Luck));
            var kinds = Roster == EnemyRoster.Expanded ? RunContent.Packs.ToList() : RunContent.Packs.Take(RunContent.OriginalPacks).ToList();
            var packs = rng.Sample(kinds, Math.Min(ShopPacks, kinds.Count));
            return (chosen.Select(c => c.WithChroma(RollChroma(rng, "card", Luck))).ToList(),
                packs.Select(p => new PackOffer(p, RollChroma(rng, "pack", Luck), p.Theme == PackTheme.Medida ? TailoredStrategy(rng) : "")).ToList());
        }

        /// <summary>The relics in sight in the room of the machine.</summary>
        public List<RelicOffer> PickShowcase() => PickShopStock().relics;

        /// <summary>The strategy of a Sobre a Medida: the one her deck holds the most cards of, if there are enough cards of it to choose from; if she has none yet, any that has them.</summary>
        private string TailoredStrategy(PyRandom rng)
        {
            var sizes = PoolForClasses(AllowedCardClasses()).SelectMany(StrategyContent.StrategiesOf).GroupBy(s => s).ToDictionary(g => g.Key, g => g.Count());
            bool Serves(string s) => StrategyContent.StrategyNames.ContainsKey(s) && sizes.TryGetValue(s, out var n) && n > PackSize;
            return StrategyContent.StrategiesIn(deck).FirstOrDefault(Serves) ?? rng.Choice(StrategyContent.StrategyNames.Keys.Where(Serves).OrderBy(s => s, StringComparer.Ordinal).ToList());
        }

        /// <summary>Which cards a pack is made of.</summary>
        private Func<CardDefinition, bool> InPack(PackTheme theme, string strategy)
        {
            var id = RunContent.Pack(theme).Id; var own = RunContent.ClassOf(HeroKind);
            switch (theme)
            {
                case PackTheme.Poderes: return c => c.Kind == CardKind.Power;
                case PackTheme.Heroe: return c => c.ClassId == own;
                case PackTheme.Medida: var of = string.IsNullOrEmpty(strategy) ? StrategyContent.MainStrategy(deck) : strategy; return c => StrategyContent.StrategiesOf(c).Contains(of);
                default: return c => c.Theme == id;
            }
        }
    }
}
