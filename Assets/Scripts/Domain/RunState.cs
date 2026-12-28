using System;
using System.Collections.Generic;
using System.Collections.ObjectModel;
using System.Linq;
using System.Numerics;

namespace LastWish.Domain
{
    /// <summary>Themed: the machine of a road (<see cref="RunState.PullRoads"/>), only in the menu run.</summary>
    public enum PullKind { Normal, Stellar, Themed }

    public sealed class PullDefinition
    {
        public PullKind Kind { get; }
        public string Name { get; }
        public int BasePrice { get; }
        public double[] Weights { get; }
        public double ChromaBoost { get; }
        public string Note { get; }
        public PullDefinition(PullKind kind, string name, int basePrice, double[] weights, double boost, string note)
        { Kind = kind; Name = name; BasePrice = basePrice; Weights = weights; ChromaBoost = boost; Note = note; }
    }

    public sealed class PullResult
    {
        public bool Success { get; internal set; }
        public string Message { get; internal set; } = "";
        public RelicOffer Relic { get; internal set; }
        public PullKind Kind { get; internal set; }
        public Big Price { get; internal set; }
        public bool Duplicate { get; internal set; }
        public bool Settled { get; internal set; }
        public bool Accepted { get; internal set; }
        public int Rarity => Relic?.Definition.Rarity ?? 0;
    }

    /// <summary>A deck choice a relic asked for: "remove" (Tijeras del Sastre) or "innate" (Cartas Marcadas); an event can also ask for "burn" (one to lose), "upgrade", "copy" and "gild".</summary>
    public sealed class DeckChoice
    {
        public string Kind { get; }
        public int Count { get; }
        public bool Remove => Kind == "remove" || Kind == "burn";
        private static readonly string[] Kinds = { "remove", "innate", "paw", "mask", "certificate", "burn", "upgrade", "copy", "gild", "offer" };
        /// <summary>Cards an event offers: <see cref="Count"/> is the least stars they have.</summary>
        public bool Offer => Kind == "offer";
        /// <summary>What an event asked for has to be done: it is what she agreed to.</summary>
        public static bool Must(string kind) => kind == "burn" || kind == "upgrade" || kind == "copy" || kind == "gild";
        /// <summary>A choice of relics, not of cards: "paw" (Pata de Mono) or "mask" (Máscara Partida).</summary>
        public bool Relic => Kind == "paw" || Kind == "mask" || Kind == "certificate";
        public DeckChoice(string kind, int count)
        { if (Array.IndexOf(Kinds, kind) < 0) throw new ArgumentException(nameof(kind)); if (count < 0 || count > 10000) throw new ArgumentOutOfRangeException(); Kind = kind; Count = count; }
    }

    /// <summary>
    /// Everything that survives between rooms (domain/run.py) and the run use cases
    /// (run_manager, card_rewards, gacha, warlock, purge, deck_choice), ported with the
    /// original seeded generator so a seed replays the same run.
    /// </summary>
    public sealed partial class RunState : IGoldPurse
    {
        public const int MinDeck = 1, PurgeBase = 75, PurgeStep = 25, RewardCount = 3, PackSize = 5, EliteCardLuck = 5;
        private static readonly BigInteger Mask64 = (BigInteger.One << 64) - 1;
        private static readonly BigInteger Mask48 = (BigInteger.One << 48) - 1;
        private const long EnemyPrime = 2654435761L, RewardPrime = 3141592653L;
        private const long ChromaSalt = 0x5EEDC0DE, LuckySalt = 0x7C10FE11, GachaPrime = 0x9E3779B1;
        private static readonly int[] UpgradePrices = { 50, 75, 100, 150, 200 };
        /// <summary>How often each rarity comes, without luck. The Python game had 50, 28, 14, 6 and 2: a card in three was Rara or better (user, 2026-12-24: «salen
        /// muchas»). With the luck a hero is born with (2, 5 or 8), Rara or better is now 13, 16 or 19 of each hundred (it was 28, 35 or 39).</summary>
        public static readonly double[] BaseRarityWeight = { 54.0, 20.0, 6.0, 1.4, 0.3 }, StellarRarityWeight = { 0.0, 60.0, 25.0, 7.0, 2.0 };
        /// <summary>Extra luck of the relic an elite and a boss leave: they are won, not found.</summary>
        public static readonly int[] WonRelicLuck = { 5, 15 };
        public static readonly IReadOnlyList<PullDefinition> PullDefinitions = Array.AsReadOnly(new[] {
            new PullDefinition(PullKind.Normal, "Tirada normal", 80, BaseRarityWeight, 1.0, "Probabilidades de siempre."),
            new PullDefinition(PullKind.Stellar, "Tirada estelar", 190, StellarRarityWeight, 2.0, "Nunca Común · doble de dorada."),
            new PullDefinition(PullKind.Themed, "Tirada temática", 90, BaseRarityWeight, 1.0, "3 de cada 4, de este tema"),
        });

        private readonly List<CardDefinition> deck = new List<CardDefinition>();
        private readonly List<OwnedRelic> ownedRelics = new List<OwnedRelic>();
        private readonly List<DeckChoice> choices = new List<DeckChoice>();

        public HeroKind HeroKind { get; }
        public HeroDefinition Hero => Roster == EnemyRoster.Expanded ? HeroDefinition.ExpandedFor(HeroKind) : HeroDefinition.OriginalFor(HeroKind);
        public long Seed { get; }
        public int Floor { get; private set; } = 1;
        public Big Gold { get; private set; }
        public Big Hp { get; private set; }
        public RunMap Map { get; private set; }
        public string CurrentRoomId { get; private set; }
        public int Pulls { get; private set; }
        public int Removed { get; private set; }
        public Big InterestEarned { get; private set; }
        public Big LastInterest { get; private set; }
        public Big BonusMaxHp { get; private set; }
        public int BonusLuck { get; private set; }
        public int FreeGachaFloor { get; private set; }
        public ReadOnlyCollection<CardDefinition> Deck { get; }
        public ReadOnlyCollection<OwnedRelic> OwnedRelics { get; }
        public ReadOnlyCollection<DeckChoice> PendingChoices { get; }
        public bool IsDead => Hp <= 0;
        public MapRoom CurrentRoom => Map.Find(CurrentRoomId);

        /// <summary>Enemy content of this run: <see cref="EnemyRoster.Original"/> (the Python game, parity tests) unless the menu asks for the expansion.</summary>
        public EnemyRoster Roster { get; }

        public RunState(HeroKind hero, long seed, EnemyRoster roster = EnemyRoster.Original)
        {
            if (seed < 0) throw new ArgumentOutOfRangeException(nameof(seed));
            if (!Enum.IsDefined(typeof(EnemyRoster), roster)) throw new ArgumentOutOfRangeException(nameof(roster));
            HeroKind = hero; Seed = seed; Roster = roster;
            Deck = deck.AsReadOnly(); OwnedRelics = ownedRelics.AsReadOnly(); PendingChoices = choices.AsReadOnly();
            Gold = Tuning.Current.StartingGold; Hp = Hero.MaxHp + Tuning.Current.ExtraMaxHp;
            deck.AddRange(Tuning.Current.StartDeck(hero));
            var relics = Tuning.Current.StartRelics(hero);
            if (relics.Count > 0) { foreach (var relic in relics) AcquireRelic(relic); Hp = MaxHp; }   // before the map: they count from the first floor
            Map = GenerateMap();
        }

        private static int Clamp(long value) => (int)Math.Min(int.MaxValue, Math.Max(0, value));

        // ------------------------------------------------------------ relic queries
        public int RelicEffect(string tag, int amount = 1)
        {
            long total = 0;
            foreach (var r in ownedRelics) if (r.Active && r.Definition.Tag == tag) total += (long)amount * r.Multiplier;
            return Clamp(total);
        }
        public bool HasRelic(string tag) => RelicEffect(tag) > 0;
        public int RelicMaxHpBonus => Clamp((long)RelicEffect("iron_heart", 35) + RelicEffect("vitality_amulet", 20) + RelicEffect("wild_fruit", 15) + RelicEffect("stone_heart", 60) + Tuning.Current.ExtraMaxHp);
        public Big MaxHp => Num.Max(1, Shaped(Hero.MaxHp + RelicMaxHpBonus + LegendMaxHp + BonusMaxHp - eventMaxHpPenalty));
        public int RelicLuck => Clamp((long)RelicEffect("seven_leaf_clover", 100) + RelicEffect("silver_horseshoe", 50) + RelicEffect("rabbit_foot", 25));
        /// <summary>run_manager.run_luck: character + Pruebas + relics + what the run won.</summary>
        public int Luck => Clamp((long)Tuning.HeroLuck(Hero.Luck) + RelicLuck + BonusLuck);
        public int TreasureChoices => Math.Min(MaxChoices, 1 + RelicEffect("master_key") + RelicEffect(LegendContent.BrokenCrown, 2));
        /// <summary>Relics a chest or a boss can show at once.</summary>
        public const int MaxChoices = 5;

        public HashSet<string> AllowedCardClasses()
        {
            if (Tuning.Current.AllClassCards || HasRelic(LegendContent.Chaos)) return new HashSet<string>(RunContent.ClassIds);
            var result = new HashSet<string> { "neutral", RunContent.ClassOf(HeroKind) };
            foreach (var r in ownedRelics) if (r.Active) foreach (var c in r.Definition.CardClasses) result.Add(c);
            return result;
        }

        // ------------------------------------------------------------ rarity / chroma
        public static double RarityWeight(int rarity, int luck) => BaseRarityWeight[rarity - 1] * (1.0 + 0.10 * Math.Max(0, luck) * (rarity - 1));

        public static List<T> WeightedSample<T>(IEnumerable<T> items, int count, PyRandom rng, Func<T, int> rarityOf, int luck)
        {
            var remaining = items.ToList(); var chosen = new List<T>();
            while (remaining.Count > 0 && chosen.Count < count)
            {
                var tiers = remaining.Select(rarityOf).Distinct().OrderBy(t => t).ToList();
                var weights = tiers.Select(t => RarityWeight(t, luck)).ToList();
                var tier = rng.WeightedChoice(tiers, weights);
                var options = remaining.Where(i => rarityOf(i) == tier).ToList();
                var pick = rng.Choice(options);
                remaining.Remove(pick); chosen.Add(pick);
            }
            return chosen;
        }

        public static double LuckChromaMultiplier(int luck) => 1.0 + 0.10 * Math.Max(0, luck);

        /// <summary>chroma.roll_chroma: one rng call; golden is the only droppable chroma.</summary>
        public static ChromaKind RollChroma(PyRandom rng, string kind, int luck)
        {
            var boost = LuckChromaMultiplier(luck);
            var roll = rng.Random();
            var acc = Math.Min(1.0, Tuning.ChromaChance(ChromaKind.Golden, kind) * boost);
            return roll < acc ? ChromaKind.Golden : ChromaKind.None;
        }

        public static (double first, double second) LuckyCardChances(int luck)
        {
            luck = Math.Max(0, luck);
            return (Math.Min(1.0, luck / 100.0), Math.Min(1.0, Math.Max(0, luck - 100) / 200.0));
        }

        public static int LuckyCardCount(int luck, PyRandom rng)
        {
            var (first, second) = LuckyCardChances(luck);
            double a = rng.Random(), b = rng.Random();
            if (a >= first) return 0;
            return b < second ? 2 : 1;
        }

        // ------------------------------------------------------------ seeds
        private static uint Crc(string text) => PyRandom.Crc32(text ?? "None");
        public BigInteger EnemySeed(string roomId) => ((BigInteger)Seed * EnemyPrime + (BigInteger)Floor * 997 + RestartSalt + Crc(roomId)) & Mask64;
        public BigInteger RewardSeed(string roomId) => ((BigInteger)Seed * RewardPrime + (BigInteger)Floor * 1999 + RestartSalt + Crc(roomId)) & Mask64;

        // ------------------------------------------------------------ rooms
        /// <summary>Map click: mark the room visited (unlocking its neighbours), then the room relics.</summary>
        public MapRoom EnterRoom(string id)
        {
            var node = Map.Find(id);
            if (node == null || IsDead || choices.Count > 0 || node.Visited || !node.Available) return null;
            Map.MarkVisited(id); CurrentRoomId = id; spentCamp = null; if (node.Kind != RoomKind.Camp || KeptCampFloor != Floor) EnterRoomRelics(node.Kind);   // going back to the fire is not entering another room
            return node;
        }

        /// <summary>run_manager.enter_room: Bolsa Agujereada, Hucha, Pico de Minero, Ganzúa.</summary>
        public Big EnterRoomRelics(RoomKind kind)
        {
            Big gold = RelicEffect("leaky_purse", 12);
            if (kind == RoomKind.Shop || kind == RoomKind.Packs || kind == RoomKind.Fusion) gold += Gold / 10 * RelicEffect("piggy_bank");
            if (kind == RoomKind.Treasure) gold += RelicEffect("miner_pick", 60) + RelicEffect("lockpick", 50);
            if (gold > 0) GainGold(gold);
            if (kind == RoomKind.Treasure) for (var k = 0; k < Math.Min(3, RelicEffect(LegendContent.TreasureMap)); k++) Gift("Mapa del Tesoro", 1, 2);
            return gold;
        }

        /// <summary>How much of her life she gets back on reaching a new floor (user, 2026-12-27: «curarte después de cada piso, un porcentaje o algo así»). The original roster gives nothing.</summary>
        public const int FloorRest = 30;
        /// <summary>The life the last new floor and the last fight won gave back, for the screens that tell it.</summary>
        public Big RestedOnFloor { get; private set; }
        public Big HealedByVictory { get; private set; }
        public void AdvanceFloor()
        {
            if (Floor == int.MaxValue) return; var before = Hp;
            Floor++; Map = GenerateMap(); CurrentRoomId = null; RaiseRelics(); if (Roster == EnemyRoster.Expanded) Heal(MaxHp * FloorRest / 100); NewFloorLegend(); RestedOnFloor = Big.Positive(Hp - before);
        }

        // ------------------------------------------------------------ enemies
        public List<EnemyState> GenerateEnemies(string roomId)
        {
            if (Tuning.Current.BossRooms) return GenerateBoss();
            if (Tuning.Current.EliteRooms) return GenerateElite(roomId);
            return WithTwin(EnemyCatalog.RollEncounter(new PyRandom(EnemySeed(roomId)), Floor, roomId, Tuning.Current.ForcedEncounter, Roster), roomId);
        }

        public List<EnemyState> GenerateElite(string roomId) =>
            EnemyCatalog.RollElite(new PyRandom(EnemySeed(roomId) ^ 0xE117E), Floor, roomId, Tuning.Current.ForcedElite, Roster);

        public string FloorBossAi()
        {
            if (Floor != 1) return null;
            var forced = Tuning.Current.ForcedBoss;
            if (forced >= 1 && forced <= EnemyCatalog.Floor1Bosses.Count) return EnemyCatalog.Floor1Bosses[forced - 1];
            return new PyRandom(((BigInteger)Seed * EnemyPrime) ^ 0xB055).Choice(EnemyCatalog.Floor1Bosses);
        }

        /// <summary>
        /// The boss fight of the expanded roster: on floor 1 the same seeded choice as before over its 7 fights, on floors 2 to 4
        /// a seeded choice over that floor's 4 fights (one salt per floor), and above them one of the fights of its
        /// <see cref="EnemyCatalog.RosterFloor"/> or of the depths, never one of the last two. A Pruebas boss (any of the 22) is forced on
        /// every floor. Null in the original roster above floor 1.
        /// </summary>
        public string FloorBossKey()
        {
            if (Roster == EnemyRoster.Original) return Floor == 1 ? FloorBossAi() : null;
            if (Floor < 1) return null;
            var keys = EnemyCatalog.BossKeys(Roster);
            var forced = Tuning.Current.ForcedBoss;
            if (forced >= 1 && forced <= keys.Count) return keys[forced - 1];
            string Pick(int salt, IEnumerable<string> from) => new PyRandom(((BigInteger)Seed * EnemyPrime) ^ salt).Choice(from.ToList());
            if (Floor <= EnemyCatalog.LastExpandedFloor) return Pick(Floor == 1 ? 0xB055 : 0xB0550 + Floor, EnemyCatalog.FloorBossKeys(Floor));
            // the citadel (3) and the forge (4) take turns, with the bosses of the depths in both: never one of the last two floors
            string last = Pick(0xB0550 + EnemyCatalog.LastExpandedFloor, EnemyCatalog.FloorBossKeys(EnemyCatalog.LastExpandedFloor)), before = Pick(0xB0553, EnemyCatalog.FloorBossKeys(EnemyCatalog.LastExpandedFloor - 1));
            for (var f = EnemyCatalog.DeepFloor; f <= Floor; f++) { var next = Pick(0xB0553 + (f << 20), EnemyCatalog.BossRoll(f).Where(k => k != last && k != before)); before = last; last = next; }
            return last;
        }

        public List<EnemyState> GenerateBoss()
        {
            if (Roster == EnemyRoster.Expanded && Floor >= 1) return FloorCurve.ToughenBoss(EnemyCatalog.CreateBoss(FloorBossKey(), Floor), FloorBossKey(), Floor);
            var ai = FloorBossAi();
            return new List<EnemyState> { ai != null ? EnemyCatalog.Create(ai, Floor, "boss_f" + Floor) : EnemyCatalog.CreateCryptLord(Floor) };
        }

        /// <summary>combat_factory.create_combat_from_run: run deck, relics, HP and the Pruebas stats.</summary>
        public CombatState CreateCombat(IEnumerable<EnemyState> enemies, int? combatSeed = null)
        {
            var t = Tuning.Current;
            var hero = Hero.WithBonuses(t.ExtraDamage, t.ExtraMana, MaxHp - Hero.MaxHp, Luck - Hero.Luck, t.ExtraDexterity + StomachBonus + StoryDexterity);
            var seed = combatSeed ?? unchecked((int)(uint)(EnemySeed(CurrentRoomId ?? "combat") & uint.MaxValue));
            var state = new CombatState(hero, deck, seed, Num.Min(Hp, hero.MaxHp), enemies, Math.Max(0, t.ExtraDraw), FightRelics()) { Invincible = t.Invincible };
            ReleaseCaptive(state);  // Jaula Vacía
            state.CarryStrength(CarriedStrength + StomachBonus + StoryStrength);   // Cinturón de Cicatrices, Estómago de Piedra, what an event left in her
            state.CarrySoldiers(CarriedSoldiers);   // La Última Reina
            state.CarryRecord(RecordBlow); state.CarryBought(VictoriesBought);   // Libro de Récords, Comprar la Victoria
            state.UsePurse(this);   // Soborno and Monedero de Cuero pay into the run at once
            if (HasRelic(BreakerContent.DistantEcho)) state.CarryEcho(EchoDamage);   // Eco Lejano
            return state;
        }

        // ------------------------------------------------------------ victory, gold, events
        /// <summary>What a fallen enemy pays: a part for falling and a part of its life, so deep floors pay more and more.</summary>
        public const int GoldPerEnemy = 20, LifePerGold = 8;
        /// <summary>In the menu run each one pays more (user, 2026-12-27: «siento que no va a alcanzar para todas las estrategias y las cartas […] sí necesitan ganar más oro»).</summary>
        public const int ExpandedGoldPerEnemy = 30;
        /// <summary>And so much more on each floor: little at first, so that she has to choose, and enough for everything on sale by the end (user, 2026-12-27).</summary>
        public const int GoldClimb = 8;
        public int EnemyGold => Roster == EnemyRoster.Expanded ? ExpandedGoldPerEnemy + GoldClimb * Math.Min(Floor - 1, 20) : GoldPerEnemy;
        public Big CombatGold(IEnumerable<EnemyState> enemies)
        {
            Big worth = 0; foreach (var e in enemies) if (e.PaysGold) worth += EnemyGold + e.MaxHp / LifePerGold;
            worth += RelicEffect("gold_ring", 25);
            var multiplier = 1.0 + 0.40 * RelicEffect("thief_mask");
            return Big.Positive(worth.Times(multiplier * Tuning.Current.GoldMultiplier));
        }

        /// <summary>run_manager.apply_combat_victory. Returns the gold earned (before interest).</summary>
        public Big ApplyCombatVictory(Big hpAfter, IEnumerable<EnemyState> enemies, Big bonusGold = default, Big? hpLost = null, int? turns = null, bool elite = false, bool boss = false)
        {
            var list = enemies.ToList();
            var hp = hpAfter;
            if (elite && HasRelic("veteran_medal")) { BonusMaxHp += RelicEffect("veteran_medal", 8); hp += RelicEffect("veteran_medal", 8); }
            if (HasRelic(BreakerContent.SpareHeart)) { var more = Num.Max(BreakerContent.SpareHeartLeast, MaxHp * BreakerContent.SpareHeartPercent / 100) * RelicEffect(BreakerContent.SpareHeart); BonusMaxHp += more; hp += more; }
            var newHp = Num.Min(hp + RelicEffect("blood_potion", 12) + VictoryRest, MaxHp);
            if (boss && HasRelic("laurel_leaf")) { BonusMaxHp += RelicEffect("laurel_leaf", 10); newHp = MaxHp; }
            Hp = Num.Max(1, newHp);
            var worth = CombatGold(list); if (!elite && !boss) worth *= 1 + RelicEffect(BreakerContent.EvilTwin);   // Gemelo Malvado
            if (HasForm("pirate")) worth *= 2;
            var gold = worth + Big.Positive(bonusGold);
            if (hpLost.HasValue && hpLost.Value <= 0) { gold += RelicEffect("canteen", 35); BonusLuck = Clamp((long)BonusLuck + RelicEffect("rascal_boots", 5)); }
            if (turns.HasValue && turns.Value <= 3) gold += RelicEffect("hunting_trophy", 50);
            if (elite) gold += RelicEffect("grinning_skull", 70); gold += VictoryPick;
            GainGold(gold); NoteVictory(turns, boss); AfterVictoryLegend(boss); HealedByVictory = Big.Positive(Hp - Num.Max(1, hpAfter));
            return gold;
        }

        /// <summary>The run ended in a defeat: the hero is dead.</summary>
        public void ApplyDefeat() { Hp = 0; }

        /// <summary>run_manager.gain_gold (the single entry point of gold gains). Returns the interest paid.</summary>
        public Big GainGold(Big amount)
        {
            LastInterest = 0;
            if (amount <= 0) return 0;
            Gold += amount;
            var interest = Gold * RelicEffect("compound_interest", 10) / 100;
            Gold += interest;
            LastInterest = interest; InterestEarned += interest;
            return interest;
        }

        public bool Spend(Big amount)
        { if (amount < 0 || amount > Gold) return false; Gold -= amount; return true; }

        public void Heal(Big amount) { if (amount > 0 && !IsDead) Hp = Num.Min(MaxHp, Hp + amount); }

        public int EventGold(string roomId)
        {
            var rng = new PyRandom(EnemySeed(roomId) ^ 0xABCD);
            return Clamp((long)Math.Round(rng.RandInt(10 + Floor * 2, 25 + Floor * 3) * Tuning.Current.GoldMultiplier, MidpointRounding.ToEven));
        }

        // ------------------------------------------------------------ cards
        public void AddCard(CardDefinition card)
        {
            if (card == null) throw new ArgumentNullException(nameof(card));
            var barrow = RelicEffect(StrategyContent.Wheelbarrow);   // Carretilla
            if (barrow > 0) { GainGold((Big)barrow * StrategyContent.WheelbarrowGold); BonusMaxHp += (Big)barrow * StrategyContent.WheelbarrowHp; Heal(barrow * StrategyContent.WheelbarrowHp); }
            var own = card.Chroma == ChromaKind.Golden && HasRelic("diamond_cards") ? card.WithChroma(ChromaKind.Diamond) : card; deck.Add(own);
            for (var k = 0; k < Math.Min(8, RelicEffect(LegendContent.Photocopier)); k++) deck.Add(own.Copy());   // Fotocopiadora
        }

        public int RewardCardCount(int count = RewardCount) => count + RelicEffect("appraiser_lens");

        private List<CardDefinition> PickCards(IEnumerable<CardDefinition> pool, int count, PyRandom rng, int luck)
        {
            var list = pool.ToList();
            if (HasRelic("collector_seal")) { var high = list.Where(c => c.Rarity >= 3).ToList(); if (high.Count > 0) list = high; }
            return WeightedSample(list, count, rng, c => c.Rarity, luck);
        }

        private static List<OfferedCard> WithChromas(IEnumerable<CardDefinition> cards, BigInteger seed, int luck, bool lucky = false)
        {
            var rng = new PyRandom(seed ^ ChromaSalt);
            return cards.Select(c => new OfferedCard(c.WithChroma(RollChroma(rng, "card", luck)), lucky)).ToList();
        }

        /// <summary>The Unity cards and relics (<see cref="SynergyContent"/>, <see cref="UniqueContent"/>) are offered only on the expanded roster (the menu run);
        /// the original roster keeps the Python pools.</summary>
        public bool Offers(string id) => Roster == EnemyRoster.Expanded ? !UniqueContent.IsMaskVariant(id) : !SynergyContent.IsCard(id) && !SynergyContent.IsRelic(id) && !FusionContent.IsRelic(id)
            && !UniqueContent.IsCard(id) && !UniqueContent.IsRelic(id) && !ComboContent.IsCard(id) && !ComboContent.IsRelic(id) && !StrategyContent.IsCard(id) && !StrategyContent.IsRelic(id)
            && !BreakerContent.IsCard(id) && !BreakerContent.IsRelic(id) && !LegendContent.IsCard(id) && !LegendContent.IsRelic(id);

        private IEnumerable<CardDefinition> PoolForClasses(HashSet<string> allowed) => RunContent.Cards.Where(c => allowed.Contains(c.ClassId) && Offers(c.Id));

        /// <summary><paramref name="loot"/>: enemies killed with Desvalijar in the fight (one more card each, Rara or better).</summary>
        /// <param name="least">Only cards of these stars or more.</param>
        public List<OfferedCard> PickRewardCards(string roomId, int count = RewardCount, int luckBonus = 0, int loot = 0, int least = 1)
        {
            var seed = RewardSeed(roomId);
            var rng = new PyRandom(seed);
            var offered = PoolForClasses(AllowedCardClasses()); if (HasRelic(LegendContent.GoldenTicket)) least = Math.Max(least, 4); if (least > 1) offered = offered.Where(c => c.Rarity >= least);   // Boleto Dorado
            var chosen = PickCards(offered, RewardCardCount(count), rng, Luck + Math.Max(0, luckBonus));
            DowseCards(roomId, chosen, least);
            var cards = WithChromas(chosen, seed, Luck);
            if (loot > 0) cards.AddRange(LootCards(roomId, loot, cards));
            cards.AddRange(LuckyCards(seed, new HashSet<string>(cards.Select(c => c.Card.Id))));
            return cards;
        }

        /// <summary>The cards of a pack that has been bought or given.</summary>
        public List<OfferedCard> PickPackCards(PackOffer pack, int reroll = 0) => PickPackCards(pack.Definition.Theme, PackSize, reroll, pack.Strategy, pack.Salt, pack.Least, pack.Luck);

        /// <param name="least">A pack of a strategy brings at least one card of these stars.</param>
        public List<OfferedCard> PickPackCards(PackTheme theme, int count = PackSize, int reroll = 0, string strategy = null, string salt = null, int least = 3, int extraLuck = 0)
        {
            var themeId = RunContent.Pack(theme).Id;
            var seed = RewardSeed("pack_" + themeId + "_" + Floor + (reroll != 0 ? "_r" + reroll : "") + (string.IsNullOrEmpty(salt) ? "" : "_" + salt));
            var rng = new PyRandom(seed);
            var allowed = AllowedCardClasses();
            var chosen = PickCards(PoolForClasses(allowed).Where(InPack(theme, strategy)), count, rng, Luck + extraLuck);
            // a pack of a strategy always brings something that carries it: one card is Rara or better (Épica in the ones a boss leaves)
            if (theme == PackTheme.Medida && chosen.Count == count && chosen.All(c => c.Rarity < least)) { var better = PickCards(PoolForClasses(allowed).Where(InPack(theme, strategy)).Where(c => c.Rarity >= least && !chosen.Contains(c)), 1, rng, Luck); if (better.Count > 0) chosen[count - 1] = better[0]; }
            if (chosen.Count < count)
            {
                var extra = PoolForClasses(allowed).Where(c => c.Theme != themeId && !chosen.Contains(c));
                chosen.AddRange(PickCards(extra, count - chosen.Count, rng, Luck));
            }
            var cards = WithChromas(chosen, seed, Luck);
            cards.AddRange(LuckyCards(seed, new HashSet<string>(cards.Select(c => c.Card.Id))));
            return cards;
        }

        /// <summary>card_rewards.lucky_cards: luck's extra "Cartas de la suerte" (usually none).</summary>
        public List<OfferedCard> LuckyCards(BigInteger seed, HashSet<string> exclude)
        {
            var luck = Luck;
            var rng = new PyRandom(seed ^ LuckySalt);
            var n = LuckyCardCount(luck, rng);
            if (n == 0) return new List<OfferedCard>();
            var pool = PoolForClasses(AllowedCardClasses()).Where(c => !exclude.Contains(c.Id)).ToList();
            var rare = pool.Where(c => c.Rarity >= 3).ToList();
            var chosen = PickCards(rare.Count >= n ? rare : pool, n, rng, luck);
            return WithChromas(chosen, seed ^ LuckySalt, luck, true);
        }

        /// <summary>Cards you keep from a pack: its chroma multiplier; Bolsa sin Fondo makes golden keep 3.</summary>
        public int PackPicks(ChromaKind chroma)
        {
            var picks = (int)chroma + 1;
            if (chroma == ChromaKind.Golden && HasRelic("bottomless_bag")) picks++;
            return picks;
        }

        // ------------------------------------------------------------ relics
        public List<RelicDefinition> RelicPool(int minimum = 1)
        {
            var own = RunContent.ClassOf(HeroKind);
            var allowed = RunContent.Relics.Where(r => (r.ClassId == "neutral" || r.ClassId == own || HasRelic(LegendContent.Chaos)) && !EventContent.IsRelic(r.Tag) && Offers(r.Id)).ToList();
            if (HasRelic("antiquary_seal")) { var high = allowed.Where(r => r.Rarity >= 3).ToList(); if (high.Count > 0) allowed = high; }
            var owned = new HashSet<string>(ownedRelics.Select(r => r.Definition.Tag));
            var pool = allowed.Where(r => !owned.Contains(r.Tag)).ToList();
            return pool.Count >= minimum ? pool : allowed;
        }

        private static List<RelicOffer> WithRelicChroma(IEnumerable<RelicDefinition> relics, PyRandom rng, int luck) =>
            relics.ToList().Select(r => new RelicOffer(r, RollChroma(rng, "relic", luck))).ToList();

        private static List<RelicDefinition> PickRelics(List<RelicDefinition> pool, int count, PyRandom rng, int luck) => WeightedSample(pool, count, rng, r => r.Rarity, luck);

        public List<RelicOffer> PickTreasureRelics(string roomId)
        {
            var count = TreasureChoices;
            var pool = RelicPool(count);
            var rng = new PyRandom(EnemySeed(roomId) ^ 0x1234);
            return WithRelicChroma(Called(PickRelics(pool, Math.Min(count, pool.Count), rng, Luck), pool, rng), rng, Luck);
        }

        public RelicOffer PickEliteRelic(string roomId)
        {
            var rng = new PyRandom(EnemySeed(roomId) ^ 0xE1173);
            var pool = RelicPool(1); return WithRelicChroma(Called(PickRelics(pool, 1, rng, Luck + WonRelicLuck[0]), pool, rng), rng, Luck)[0];
        }

        public List<RelicOffer> PickBossRelics(int count = 3)
        {
            var rng = new PyRandom((BigInteger)Seed * 37 + (BigInteger)Floor * 13);
            count = Math.Min(MaxChoices, count + RelicEffect(LegendContent.BrokenCrown, 2)); var pool = RelicPool(count).Where(r => r.Tag != LegendContent.ResetKey).ToList();   // the floor is over: there is nothing to begin again
            return WithRelicChroma(Called(PickRelics(pool, count, rng, Luck + WonRelicLuck[1]), pool, rng), rng, Luck);
        }

        public Big ShopPrice(Big value)
        {
            var discount = Math.Min(0.5, 0.15 * RelicEffect("thief_mask"));
            return Num.Max(1, value.Times(1.0 - discount));
        }

        /// <summary>run_manager.pick_shop_stock: three packs and three relics, stable for this room. Kept for the parity with the original: what the shop sells now is
        /// <see cref="PickTraderStock"/>.</summary>
        public (List<PackOffer> packs, List<RelicOffer> relics) PickShopStock()
        {
            var rng = new PyRandom("shop:" + Seed + ":" + Floor + ":" + (CurrentRoomId ?? "None"));
            var pool = RelicPool(3);
            var packs = rng.Sample(RunContent.Packs.Take(RunContent.OriginalPacks).ToList(), 3);
            var relics = WithRelicChroma(PickRelics(pool, 3, rng, Luck), rng, Luck);
            var packOffers = packs.Select(p => new PackOffer(p, RollChroma(rng, "pack", Luck))).ToList();
            return (packOffers, relics);
        }

        /// <summary>The price now of something the shop sells: Máscara del Ladrón and Tarjeta de Socio (first purchase half).</summary>
        public Big ShopOfferPrice(int basePrice, int purchases)
        {
            var price = ShopPrice(basePrice);
            if (purchases == 0 && HasRelic("member_card")) price = Num.Max(1, price / 2);
            return HasRelic(LegendContent.MarketCard) ? Num.Max(1, price / 2) : price;
        }

        /// <summary>Spends a Vale de Descuento, which pays for a pull of the machine; false: she has none left.</summary>
        private bool UseVoucher()
        {
            var voucher = ownedRelics.FirstOrDefault(r => r.Active && r.Definition.Tag == "voucher");
            if (voucher == null) return false;
            voucher.Restore(false, voucher.TimesTriggered); return true;
        }

        public OwnedRelic AcquireRelic(RelicOffer offer)
        {
            if (offer == null) throw new ArgumentNullException(nameof(offer));
            var relic = new OwnedRelic(offer.Definition, offer.Chroma);
            var forms = Forms.ToList(); ownedRelics.Add(relic); ApplyPickup(relic); NoteForms(forms); AfterAcquire(relic); return relic;
        }
        public OwnedRelic AcquireRelic(string idOrTag, ChromaKind chroma = ChromaKind.None)
        {
            var definition = RunContent.RelicById(idOrTag) ?? RunContent.RelicByTag(idOrTag);
            return definition == null ? null : AcquireRelic(new RelicOffer(definition, chroma));
        }

        private void ApplyPickup(OwnedRelic relic)
        {
            Hp = Num.Min(Hp, MaxHp);
            var times = relic.Multiplier;
            switch (relic.Definition.Tag)
            {
                case "singular_mirror":
                    var best = new Dictionary<string, int>(); var order = new List<string>();
                    for (var i = 0; i < deck.Count; i++)
                    {
                        if (!best.TryGetValue(deck[i].Id, out var previous)) { best[deck[i].Id] = i; order.Add(deck[i].Id); }
                        else if (deck[previous].Chroma == ChromaKind.None && deck[i].Chroma != ChromaKind.None) best[deck[i].Id] = i;
                    }
                    var kept = order.Select(id => deck[best[id]]).ToList(); NoteGone(deck.Count - kept.Count); deck.Clear(); deck.AddRange(kept); break;
                case "diamond_cards":
                    for (var i = 0; i < deck.Count; i++) if (deck[i].Chroma == ChromaKind.Golden) deck[i] = deck[i].WithChroma(ChromaKind.Diamond);
                    break;
                case "portable_anvil":
                    var rng = new PyRandom((BigInteger)Seed * 31 + ownedRelics.Count);
                    for (var t = 0; t < 2 * times; t++)
                    {
                        var options = Enumerable.Range(0, deck.Count).Where(i => CanUpgrade(deck[i])).ToList();
                        if (options.Count > 0) { var index = rng.Choice(options); deck[index] = deck[index].Upgrade(); }
                    }
                    break;
                case "iron_file":
                    for (var t = 0; t < 2 * times; t++) { var index = deck.FindIndex(c => c.Id.EndsWith("_base", StringComparison.Ordinal)); if (index >= 0 && deck.Count > 1) { deck.RemoveAt(index); NoteGone(1); } }
                    break;
                case "tailor_scissors": choices.Add(new DeckChoice("remove", 5 * times)); break;
                case "marked_cards": choices.Add(new DeckChoice("innate", times)); break;
                case StrategyContent.Bookmark:
                    if (deck.All(c => c.Id != StrategyContent.Page)) AddCard(StrategyContent.Cards.First(c => c.Id == StrategyContent.Page).Copy());
                    break;
                case UniqueContent.MonkeyPaw: choices.Add(new DeckChoice("paw", 1)); break;
                case UniqueContent.SplitMask: choices.Add(new DeckChoice("mask", 1)); break;
                default: PickupLegend(relic); break;
            }
        }

        // ------------------------------------------------------------ deck choices
        public int ChoiceLimit(string kind, int count) =>
            kind == "remove" || kind == "burn" ? Math.Max(0, Math.Min(count, deck.Count - MinDeck)) : Math.Max(0, Math.Min(count, deck.Count(c => CanChoose(kind, c))));
        /// <summary>A card that this choice does something to: one already improved is not improved again, nor a golden one gilded.</summary>
        public static bool CanChoose(string kind, CardDefinition card) => kind == "upgrade" ? CanUpgrade(card) : kind == "gild" ? card.Chroma == ChromaKind.None && card.Id != StrategyContent.Wound : kind != "copy" || card.Id != StrategyContent.Wound;

        /// <summary>deck_choice.apply_choice: invalid or repeated indices are ignored. Returns the cards affected.</summary>
        public int ApplyChoice(string kind, IEnumerable<int> indices)
        {
            var valid = indices.Where(i => i >= 0 && i < deck.Count && CanChoose(kind, deck[i])).Distinct().OrderBy(i => i).ToList();
            valid = valid.Take(ChoiceLimit(kind, valid.Count)).ToList();
            if (kind == "remove" || kind == "burn") { for (var k = valid.Count - 1; k >= 0; k--) deck.RemoveAt(valid[k]); NoteGone(valid.Count); }
            else if (kind == "innate") foreach (var i in valid) deck[i] = deck[i].WithInnate();
            else if (kind == "upgrade") foreach (var i in valid) deck[i] = deck[i].Upgrade();
            else if (kind == "gild") foreach (var i in valid) deck[i] = deck[i].WithChroma(ChromaKind.Golden);
            else if (kind == "copy") foreach (var i in valid) AddCard(deck[i].Copy());
            return valid.Count;
        }

        public DeckChoice NextChoice()
        {
            if (choices.Count == 0) return null;
            var next = choices[0]; choices.RemoveAt(0); return next;
        }

        // ------------------------------------------------------------ warlock / purge
        public static bool CanUpgrade(CardDefinition card) => !card.Upgraded && !card.Id.StartsWith("status_", StringComparison.Ordinal);   // a Herida left in the deck has nothing to improve
        public int UpgradePrice(CardDefinition card) => UpgradePriceFor(card.Rarity, card.Upgraded);
        /// <summary>What El Brujo charges for a card of <paramref name="rarity"/> (the Martillo del Herrero halves it).</summary>
        public int UpgradePriceFor(int rarity, bool upgraded = false)
        {
            var price = UpgradePrices[Math.Max(1, Math.Min(5, rarity)) - 1] * (upgraded ? 2 : 1);
            return HasRelic("smith_hammer") ? (price + 1) / 2 : price;
        }
        /// <summary>The Martillo del Herrero halves El Brujo's prices.</summary>
        public bool UpgradeDiscount => HasRelic("smith_hammer");
        public bool CanBuyUpgrade(CardDefinition card) => CanUpgrade(card) && Gold >= UpgradePrice(card);
        public bool BuyUpgrade(int index)
        {
            if (index < 0 || index >= deck.Count || !CanBuyUpgrade(deck[index])) return false;
            Gold -= UpgradePrice(deck[index]); deck[index] = deck[index].Upgrade(); return true;
        }

        public Big PurgePrice => EndlessPurge ? 0 : ShopPrice(PurgeBase + PurgeStep * Math.Max(0, Removed));
        public string PurgeBlockReason()
        {
            if (deck.Count <= MinDeck) return "Es tu última carta: tu mazo no puede quedarse vacío";
            if (Gold < PurgePrice) return "No tienes suficiente oro";
            return "";
        }
        public bool CanPurge => PurgeBlockReason() == "";
        public CardDefinition PurgeCard(int index)
        {
            if (index < 0 || index >= deck.Count || !CanPurge) return null;
            Gold -= PurgePrice; Removed++;
            var card = deck[index]; deck.RemoveAt(index); NoteGone(1); return card;
        }

        // ------------------------------------------------------------ gachapón
        public static Big PullPrice(PullKind kind, int pullsDone)
        {
            var power = Math.Max(0, pullsDone); var price = PullDefinitions[(int)kind].BasePrice;
            if (power > 60) return Big.Scaled(Math.Pow(10, power * Math.Log10(1.5) % 1), Math.Floor(power * Math.Log10(1.5))) * price;
            return Num.Max(5, Big.Round(price * Math.Pow(1.5, power) / 5.0) * 5);
        }

        public static double TierWeight(PullKind kind, int rarity, int luck) =>
            PullDefinitions[(int)kind].Weights[rarity - 1] * (1.0 + 0.10 * Math.Max(0, luck) * (rarity - 1));

        public static Dictionary<int, double> PullOdds(PullKind kind, int luck, IEnumerable<int> tiers = null)
        {
            var list = (tiers ?? new[] { 1, 2, 3, 4, 5 }).ToList();
            var weights = list.ToDictionary(t => t, t => TierWeight(kind, t, luck));
            var total = weights.Values.Sum();
            if (total <= 0) { weights = list.ToDictionary(t => t, t => 1.0); total = list.Count == 0 ? 1.0 : list.Count; }
            return weights.ToDictionary(p => p.Key, p => p.Value / total);
        }

        public bool FreePullReady(PullKind kind) => kind == PullKind.Normal && FreeGachaFloor != Floor && HasRelic("two_faced_coin");
        public Big GachaPrice(PullKind kind) => FreePullReady(kind) || HasRelic("voucher") ? 0 : ShopPrice(PullCost(kind, HasRelic(LegendContent.StringCoin) ? 0 : Pulls));
        public bool CanPull(PullKind kind) => Gold >= GachaPrice(kind);
        public Dictionary<int, double> GachaOdds(PullKind kind) => PullOdds(kind, Luck);

        /// <param name="road">The road of a themed pull (<see cref="PullRoads"/>).</param>
        public PullResult Pull(PullKind kind, string road = null)
        {
            var price = GachaPrice(kind);
            if (Gold < price) return new PullResult { Success = false, Message = "¡No tienes oro suficiente!", Kind = kind, Price = price };
            var rng = new PyRandom(((BigInteger)Seed * GachaPrime + 7919L * (Pulls + 1)) & Mask48);
            var owned = new HashSet<string>(ownedRelics.Select(r => r.Definition.Tag));
            var pool = RelicPool();
            var luck = Luck;
            if (pool.Count == 0) return new PullResult { Success = false, Message = "La máquina está vacía.", Kind = kind, Price = price };
            if (kind == PullKind.Themed && road != null && StrategyPaths.Relics.TryGetValue(road, out var tags) && rng.Random() * 100 < RoadOdds) { var ofRoad = pool.Where(r => tags.Contains(r.Tag)).ToList(); if (ofRoad.Count > 0) pool = ofRoad; }
            var present = pool.Select(r => r.Rarity).Distinct().OrderBy(t => t).ToList();
            var odds = PullOdds(kind, luck, present);
            var tier = rng.WeightedChoice(present, present.Select(t => odds[t]).ToList());
            var relic = Called(new List<RelicDefinition> { rng.Choice(pool.Where(r => r.Rarity == tier).ToList()) }, pool.Where(r => r.Rarity == tier).ToList(), rng)[0];
            if (FreePullReady(kind)) FreeGachaFloor = Floor; else UseVoucher();   // the free one of the floor goes first
            Gold -= price; Pulls++;
            var boost = PullDefinitions[(int)kind].ChromaBoost;
            var chroma = RollChroma(rng, "relic", (int)(luck * boost + 10 * (boost - 1)));
            return new PullResult { Success = true, Message = "¡" + relic.Name + "!", Relic = new RelicOffer(relic, chroma), Kind = kind, Price = price, Duplicate = owned.Contains(relic.Tag) };
        }

        public bool AcceptPull(PullResult result)
        {
            if (result == null || !result.Success || result.Relic == null || result.Settled) return false;
            AcquireRelic(result.Relic); result.Settled = result.Accepted = true;
            for (var k = 0; k < Math.Min(3, RelicEffect(LegendContent.StuckLever)); k++) Gift("Palanca Atascada", 1, 2);
            return true;
        }

        public static bool DeclinePull(PullResult result)
        {
            if (result == null || !result.Success || result.Relic == null || result.Settled) return false;
            result.Settled = true; result.Accepted = false; return true;
        }
    }
}
