using System;
using System.Collections.Generic;
using System.Linq;

namespace LastWish.Domain
{
    /// <summary>
    /// What is sold for gold. Two rooms a floor (user, 2026-12-27: «que estén separadas las que venden cartas y los que venden sobres»): the shop sells loose cards and the house of packs, packs, five of
    /// them of a strategy to choose from («unas 5 o así para que sí tengas opción de elegir») over the ones of always. In both everything on sale can be changed for a price that climbs, as many times as she can pay
    /// (<see cref="RerollPrice"/>). The relics are only in the machine, by pulls: none is sold as it is (2026-12-26), but there are machines of a strategy or a family (<see cref="PullRoads"/>).
    /// </summary>
    public sealed partial class RunState
    {
        public const int ShopCards = 5, ShopPacks = 5, StallCards = 10, RoadPacks = 5, PlainPacks = 5, RoadPulls = 3;
        /// <summary>What it costs to change everything on sale, and how much more each time in the same visit.</summary>
        public const int RerollBase = 20, RerollStep = 15;
        /// <summary>Loose cards on sale that are always of the strategies of her deck, when it has any.</summary>
        private const int OwnRoadCards = 2;
        private static readonly int[] CardPrices = { 40, 60, 110, 180, 300 };

        /// <summary>What a loose card costs before discounts: by its stars, and as many times as a golden one or a diamond one does.</summary>
        public static int CardPrice(CardDefinition card) => CardPrices[Math.Max(1, Math.Min(CardPrices.Length, card.Rarity)) - 1] * ((int)card.Chroma + 1);

        /// <summary>The price of changing what is on sale when it has been done <paramref name="done"/> times in this visit.</summary>
        public Big RerollPrice(int done) => ShopPrice(RerollBase + (Big)RerollStep * Math.Max(0, done));

        /// <summary>The original roster's shop (loose cards and packs together): nobody plays it, but it stays as it was.</summary>
        public (List<CardDefinition> cards, List<PackOffer> packs) PickTraderStock()
        {
            var rng = new PyRandom("trader:" + Seed + ":" + Floor + ":" + (CurrentRoomId ?? "None"));
            var pool = PoolForClasses(AllowedCardClasses()).ToList(); var chosen = PickCards(pool, ShopCards - 1, rng, Luck);
            chosen.AddRange(PickCards(pool.Where(c => c.Rarity >= 3 && !chosen.Contains(c)), 1, rng, Luck));
            var packs = rng.Sample(RunContent.Packs.Take(RunContent.OriginalPacks).ToList(), RunContent.OriginalPacks);
            return (chosen.Select(c => c.WithChroma(RollChroma(rng, "card", Luck))).ToList(), packs.Select(p => new PackOffer(p, RollChroma(rng, "pack", Luck))).ToList());
        }

        private PyRandom StallDice(string stall, int reroll) => new PyRandom(stall + ":" + Seed + ":" + Floor + ":" + Restarts + ":" + (CurrentRoomId ?? "None") + ":" + reroll);

        /// <summary>The loose cards of the shop: ten, all different; the fifth is Rara or better and the next two are of the strategies her deck already has. Always the same for the same room, deck and times it has been changed.</summary>
        public List<CardDefinition> PickCardStock(int reroll = 0)
        {
            var rng = StallDice("cards", reroll); var pool = PoolForClasses(AllowedCardClasses()).ToList(); var chosen = PickCards(pool, ShopCards - 1, rng, Luck);
            chosen.AddRange(PickCards(pool.Where(c => c.Rarity >= 3 && !chosen.Contains(c)), 1, rng, Luck));
            var own = OwnRoads(); if (own.Count > 0) chosen.AddRange(PickCards(pool.Where(c => !chosen.Contains(c) && own.Overlaps(StrategyContent.StrategiesOf(c))), OwnRoadCards, rng, Luck));
            chosen.AddRange(PickCards(pool.Where(c => !chosen.Contains(c)), StallCards - chosen.Count, rng, Luck));
            return chosen.Select(c => c.WithChroma(RollChroma(rng, "card", Luck))).ToList();
        }

        /// <summary>
        /// The house of packs: five of a strategy, all different, and five of the others. The strategies her deck is being built around come out more often, the more so the more cards it has of them and the better
        /// they are, but none is ever certain (user, 2026-12-27: «que se note, pero que no sea como asegurado»): <see cref="PackWeight"/>.
        /// </summary>
        public List<PackOffer> PickPackStock(int reroll = 0)
        {
            var rng = StallDice("packs", reroll); var weights = CardRoads().ToDictionary(s => s, s => PackWeight(DeckPull(s)));
            var chosen = Drawn(rng, weights, RoadPacks);
            var plain = RunContent.Packs.Where(p => p.Theme != PackTheme.Medida).ToList(); var some = rng.Sample(plain, Math.Min(PlainPacks, plain.Count)).OrderBy(p => (int)p.Theme).ToList();
            var salt = 0; string Next() => Floor + ":" + (CurrentRoomId ?? "None") + ":" + Restarts + ":" + reroll + ":" + ++salt;
            return chosen.Select(s => new PackOffer(RunContent.Pack(PackTheme.Medida), RollChroma(rng, "pack", Luck), s, Next())).Concat(some.Select(p => new PackOffer(p, RollChroma(rng, "pack", Luck), "", Next()))).ToList();
        }

        /// <summary>What a boss leaves to choose one of each, free (user, 2026-12-27: «que el jefe te deje elegir entre 5 cartas y entre 5 sobres con estrategia»), and how many cards fit on the screen with the ones that relics and luck add.</summary>
        public const int BossCards = 5, BossPacks = 5, MostBossCards = 8;
        /// <summary>The cards of a boss: Épicas or better, what its pack brought until then. None in the original roster.</summary>
        public List<OfferedCard> PickBossCards(string roomId, int loot = 0)
        { if (Roster != EnemyRoster.Expanded) return new List<OfferedCard>(); var cards = PickRewardCards(roomId, BossCards, 0, loot, 4); if (cards.Count > MostBossCards) cards.RemoveRange(MostBossCards, cards.Count - MostBossCards); return cards; }
        /// <summary>The packs of a boss, all of a strategy: they lean to her deck like the ones on sale and always bring an Épica or better. In the original roster, the Sobre Épico of always.</summary>
        public List<PackOffer> PickBossPacks()
        {
            if (Roster != EnemyRoster.Expanded) return new List<PackOffer> { new PackOffer(RunContent.Pack(PackTheme.Epico)) };
            var rng = StallDice("boss", 0); var chosen = Drawn(rng, CardRoads().ToDictionary(s => s, s => PackWeight(DeckPull(s))), BossPacks); var salt = 0; string Next() => "boss:" + Floor + ":" + Restarts + ":" + ++salt;
            return chosen.Select(s => new PackOffer(RunContent.Pack(PackTheme.Medida), RollChroma(rng, "pack", Luck), s, Next(), 4, WonRelicLuck[1])).ToList();
        }

        /// <summary>What a card adds to the pull of its strategies: by its stars, more if it is improved and more still if it is golden or of diamond.</summary>
        private static double CardPull(CardDefinition card) => new[] { .25, .35, .6, 1.0, 1.6 }[Math.Max(1, Math.Min(5, card.Rarity)) - 1] * (card.Upgraded ? 1.25 : 1) * ((int)card.Chroma + 1);
        /// <summary>How much her deck pulls towards a strategy (0: nothing): what its cards of it are worth, a little more when most of what she has added is of it.</summary>
        public double DeckPull(string strategy)
        {
            var added = deck.Where(c => !c.Id.EndsWith("_base", StringComparison.Ordinal) && c.Kind != CardKind.Status).ToList(); var of = added.Where(c => StrategyContent.StrategiesOf(c).Contains(strategy)).ToList();
            return of.Count == 0 ? 0 : of.Sum(CardPull) * (.8 + .6 * of.Count / added.Count);
        }
        /// <summary>From 1 (a strategy like any other: its pack is on sale one visit of every four) to 6 (some seven of every ten).</summary>
        public static double PackWeight(double pull) => 1 + 5 * (1 - Math.Exp(-Math.Max(0, pull) / 3));
        /// <summary>Some of the roads, all different, by weight; the ones that weigh most first on the shelf.</summary>
        private static List<string> Drawn(PyRandom rng, Dictionary<string, double> weights, int count)
        {
            var left = weights.Keys.OrderBy(k => k, StringComparer.Ordinal).ToList(); var drawn = new List<string>();
            while (drawn.Count < count && left.Count > 0) { var one = rng.WeightedChoice(left, left.Select(k => weights[k]).ToList()); left.Remove(one); drawn.Add(one); }
            return drawn.OrderByDescending(k => weights[k]).ToList();
        }

        /// <summary>The strategies of the cards she can be offered that have enough of them for a pack, by name.</summary>
        public List<string> CardRoads()
        {
            var sizes = new Dictionary<string, int>(); foreach (var card in PoolForClasses(AllowedCardClasses())) foreach (var s in StrategyContent.StrategiesOf(card)) sizes[s] = sizes.TryGetValue(s, out var n) ? n + 1 : 1;
            return StrategyContent.StrategyNames.Keys.Where(s => sizes.TryGetValue(s, out var n) && n >= StrategyPaths.LeastCards).OrderBy(s => s, StringComparer.Ordinal).ToList();
        }
        private HashSet<string> OwnRoads() => new HashSet<string>(StrategyContent.StrategiesIn(deck).Where(StrategyContent.StrategyNames.ContainsKey).Take(3));
        /// <summary>Whether a card is of one of the strategies her deck already has: the word the shop puts on it ("" when it is not).</summary>
        public string RoadInCommon(CardDefinition card) { var of = StrategyContent.StrategiesOf(card); var mine = StrategyContent.StrategiesIn(deck).Where(StrategyContent.StrategyNames.ContainsKey).Take(3).FirstOrDefault(of.Contains); return mine == null ? "" : StrategyContent.StrategyNames[mine]; }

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

        // ------------------------------------------------------------------ the machine
        /// <summary>The machines of a road there are in this room (user, 2026-12-27: one general and cheaper, «y luego que hubiera otros más específicos, temáticos»): what goes with what she carries comes out more often, as in the packs, but it is never certain.</summary>
        public List<string> PullRoads()
        {
            if (Roster != EnemyRoster.Expanded) return new List<string>();
            var rng = StallDice("roads", 0); var pool = RelicPool(); var tags = new HashSet<string>(pool.Select(r => r.Tag)); var open = StrategyPaths.Relics.Where(p => p.Value.Count(tags.Contains) >= StrategyPaths.LeastRelics).Select(p => p.Key).OrderBy(k => k, StringComparer.Ordinal).ToList();
            return Drawn(rng, open.ToDictionary(r => r, r => PullWeight(RoadScore(r))), RoadPulls);
        }
        /// <summary>How far down a road she already is: her cards of it, and her relics, that weigh more; a family she has begun and not finished calls the most.</summary>
        private double RoadScore(string road)
        {
            var relics = ownedRelics.Count(r => StrategyPaths.Relics[road].Contains(r.Definition.Tag));
            if (StrategyPaths.IsFamily(road)) return relics == 0 ? 0 : relics < RelicFamily.Needs ? 3 + 2 * relics : 1;
            return 1.5 * relics + DeckPull(road);
        }
        /// <summary>There are twice as many themes as strategies and only three machines, so what is hers has to weigh more here: from 1 (one visit of every ten) to 19 (some six of every ten).</summary>
        public static double PullWeight(double score) => 1 + 18 * (1 - Math.Exp(-Math.Max(0, score) / 3));
        /// <summary>Of every four pulls of the machine of a road, three bring something of it.</summary>
        public const int RoadOdds = 75;
        /// <summary>The menu run's machine: a cheaper general pull, a themed one a little dearer, and prices that climb more slowly than the original's half more each pull.</summary>
        private static readonly int[] ExpandedPulls = { 60, 190, 90 }; private const double PullClimb = 1.35;
        public Big PullCost(PullKind kind, int pullsDone)
        {
            if (Roster != EnemyRoster.Expanded) return PullPrice(kind, pullsDone);
            var power = Math.Max(0, pullsDone); var digits = power * Math.Log10(PullClimb);
            return power > 60 ? Big.Scaled(Math.Pow(10, digits % 1), Math.Floor(digits)) * ExpandedPulls[(int)kind] : Num.Max(5, Big.Round(ExpandedPulls[(int)kind] * Math.Pow(PullClimb, power) / 5.0) * 5);
        }
    }
}
