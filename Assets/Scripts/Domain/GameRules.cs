using System;
using System.Collections.Generic;
using System.Collections.ObjectModel;
using System.Linq;

namespace LastWish.Domain
{
    public sealed class BigValue
    {
        public Big BaseValue { get; }
        public Big FlatBonus { get; }
        public Big Multiplier { get; }
        public Big Value => (BaseValue + FlatBonus) * Multiplier;
        public BigValue(Big value) : this(value, Big.Zero, Big.One) { }
        private BigValue(Big value, Big flat, Big multiplier)
        {
            if (value < 0 || flat < 0 || multiplier < 0) throw new ArgumentOutOfRangeException();
            BaseValue = value; FlatBonus = flat; Multiplier = multiplier;
        }
        public BigValue AddFlat(Big amount) => new BigValue(BaseValue, FlatBonus + amount, Multiplier);
        public BigValue MultiplyBy(Big factor) => new BigValue(BaseValue, FlatBonus, Multiplier * factor);
        public override string ToString() => Value.ToString();
    }

    public enum HeroKind { Warrior, Mage, Rogue }

    public sealed class HeroDefinition
    {
        public HeroKind Kind { get; }
        public string Name { get; }
        public Big MaxHp { get; }
        public Big MaxMana { get; }
        public Big AttackBonus { get; }
        public Big Dexterity { get; }
        public int Luck { get; }
        public string AssetId => Kind.ToString().ToLowerInvariant();
        private HeroDefinition(HeroKind kind, string name, Big hp, Big mana, Big attack, Big dexterity = default, int luck = 0)
        { Kind = kind; Name = name; MaxHp = hp; MaxMana = mana; AttackBonus = attack; Dexterity = dexterity; Luck = luck; }
        public HeroDefinition WithBonuses(Big attack, Big mana, Big hp, int luck = 0, Big dexterity = default) =>
            new HeroDefinition(Kind, Name, MaxHp + hp, MaxMana + mana, AttackBonus + attack, Dexterity + dexterity, Luck + luck);
        /// <summary>The heroes of the real runs. Every hero has 3 mana (user rule 2026-12-23; the original had 2, 4 and 3).</summary>
        public static HeroDefinition OriginalFor(HeroKind kind)
        {
            switch (kind)
            {
                case HeroKind.Warrior: return new HeroDefinition(kind, "La Guerrera", 100, 3, 4, 4, 2);
                case HeroKind.Mage: return new HeroDefinition(kind, "El Mago", 75, 3, 8, 1, 5);
                case HeroKind.Rogue: return new HeroDefinition(kind, "La Pícara", 80, 3, 6, 3, 8);
                default: throw new ArgumentOutOfRangeException(nameof(kind));
            }
        }
        /// <summary>
        /// The heroes of the runs of the menu, shared out better (user, 2026-12-27: they varied too much, the Mage hit too little at first and could not defend herself). All have the same mana,
        /// always: 3. What each has that no other does is not here: it is their trait (<see cref="LegendContent.Traits"/>).
        /// </summary>
        public static HeroDefinition ExpandedFor(HeroKind kind)
        {
            switch (kind)
            {
                case HeroKind.Warrior: return new HeroDefinition(kind, "La Guerrera", 105, 3, 6, 5, 4);
                case HeroKind.Mage: return new HeroDefinition(kind, "El Mago", 85, 3, 10, 4, 6);
                case HeroKind.Rogue: return new HeroDefinition(kind, "La Pícara", 90, 3, 6, 4, 8);
                default: throw new ArgumentOutOfRangeException(nameof(kind));
            }
        }
        public static HeroDefinition For(HeroKind kind)
        {
            switch (kind)
            {
                case HeroKind.Warrior: return new HeroDefinition(kind, "La Guerrera", 80, 3, 3);
                case HeroKind.Mage: return new HeroDefinition(kind, "El Mago", 65, 4, 0);
                case HeroKind.Rogue: return new HeroDefinition(kind, "La Pícara", 60, 3, 1);
                default: throw new ArgumentOutOfRangeException(nameof(kind));
            }
        }
    }

    public sealed class CardDefinition
    {
        public string Id { get; }
        public string Name { get; }
        public int Cost { get; private set; }
        public BigValue Damage { get; private set; }
        public Big Block { get; private set; }
        public CardKind Kind { get; }
        public bool IsAttack => Kind == CardKind.Attack;
        public ReadOnlyCollection<EffectLayer> Effects { get; private set; }
        public int Draw { get; private set; }
        public Big ManaGain { get; private set; }
        public bool Upgraded { get; }
        public int Rarity { get; }
        public string ClassId { get; }
        public string Theme { get; }
        public Big ComboBlock { get; }
        public Big EndureStrength { get; }
        public Big FireStacks { get; }
        public ChromaKind Chroma { get; private set; }
        public int CastCount => (int)Chroma + 1;
        public bool PlayOnDraw { get; }
        public bool Innate { get; private set; }
        /// <summary>Fights won with a Semilla Dormida in the deck (it blooms at <see cref="UniqueContent.SeedWins"/>).</summary>
        public int Growth { get; private set; }
        /// <summary>Its place in the deck it was copied from for this fight (−1: it is not one of those). Hoja Sedienta.</summary>
        internal int Origin { get; set; } = -1;
        /// <summary>Números Locos, Espejo de Feria: its numbers are this percentage of the printed ones (100: untouched).</summary>
        public Big NumberScale { get; private set; } = 100;

        // ------------------------------------------------------------------ fusion (CardFusion)
        private CardDefinition[] parts;
        private CardDefinition turnPart, upgradedMemo;
        private EffectLayer[][] byCondition;
        /// <summary>The plain cards a fused card was made of, in order (null for a card that is not a fusion). Fusing a fusion
        /// again adds its parts, so the list is always flat.</summary>
        public IReadOnlyList<CardDefinition> Parts => parts;
        public bool IsFusion => parts != null;
        /// <summary>The parts with the numbers this fused card has now (Precio Inflado, Dos en Una).</summary>
        public IReadOnlyList<CardDefinition> PartsNow => parts == null || NumberScale == 100 ? parts : parts.Select(p => p.Scaled(NumberScale)).ToArray();
        /// <summary>A power fused with attacks or skills: those parts, as one card that resolves on a random enemy when the
        /// power is played and again at the start of each turn (null otherwise).</summary>
        public CardDefinition TurnPart => turnPart;
        internal void AttachFusion(CardDefinition[] leaves, CardDefinition turn) { parts = leaves; turnPart = turn; }

        /// <summary>The layers of one condition, in order (computed once: Sombra Gemela and Daga Partida repeat them).</summary>
        internal EffectLayer[] LayersFor(EffectCondition condition)
        {
            if (Effects == null) return Array.Empty<EffectLayer>();
            var table = byCondition;
            if (table == null)
            {
                table = new EffectLayer[Enum.GetValues(typeof(EffectCondition)).Length][];
                for (var c = 0; c < table.Length; c++) table[c] = Effects.Where(e => (int)e.Condition == c).ToArray();
                byCondition = table;
            }
            return table[(int)condition];
        }

        public CardDefinition Upgrade()
        {
            if (Upgraded) return this;
            if (upgradedMemo != null) return upgradedMemo;   // the card never changes, so neither does its upgrade
            var unique = UniqueContent.UpgradeOf(this) ?? ComboContent.UpgradeOf(this) ?? StrategyContent.UpgradeOf(this) ?? BreakerContent.UpgradeOf(this);   // the number is in its rule: its own upgrade
            if (unique != null) return upgradedMemo = unique;
            if (parts != null) return upgradedMemo = CardFusion.Upgrade(this).Scaled(NumberScale);
            // better numbers or a lower cost, never both; and one card more only when there is nothing else to better
            var bare = Damage.Value == 0 && Block == 0 && !CardUpgrades.Improves(this); var more = bare && Cost == 0 ? 1 : 0; var layers = UpgradedEffects(more);
            var first = layers != null && layers.Length > 0 && layers[0].Condition == EffectCondition.Always ? layers[0] : null;
            return upgradedMemo = new CardDefinition(Id, Name + "+", bare && Cost > 0 ? Cost - 1 : Cost,
                Damage.Value > 0 ? Damage.Value + Num.Max(3, Damage.Value / 3) : Damage.Value,
                Block > 0 ? (Block + Num.Max(3, Block / 3)) : 0,
                first?.Draw ?? Draw + more, first?.Mana ?? ManaGain, true, Rarity, ClassId, Theme, ComboBlock, EndureStrength, FireStacks, layers, Kind, Chroma, PlayOnDraw, Innate) { Growth = Growth, Origin = Origin, NumberScale = NumberScale };
        }

        public CardDefinition WithChroma(ChromaKind chroma) => Copy(chroma, Innate);
        public CardDefinition WithInnate() => Copy(Chroma, true);
        /// <summary>The same card as another type (design changes such as a one-shot power turned into a skill). A fusion keeps
        /// the type its parts give it.</summary>
        public CardDefinition WithKind(CardKind kind) => parts != null ? this : new CardDefinition(Id, Name, Cost, Damage.Value, Block, Draw, ManaGain,
            Upgraded, Rarity, ClassId, Theme, ComboBlock, EndureStrength, FireStacks, Effects?.ToArray(), kind, Chroma, PlayOnDraw, Innate);
        private CardDefinition Copy(ChromaKind chroma, bool innate)
        {
            if (parts != null)
            {
                // a fusion keeps its parts and its merged layers (they never change): only the chroma or innate flag differs
                if (!Enum.IsDefined(typeof(ChromaKind), chroma)) throw new ArgumentOutOfRangeException(nameof(chroma));
                var copy = (CardDefinition)MemberwiseClone(); copy.Chroma = chroma; copy.Innate = innate; copy.upgradedMemo = null;
                return copy;
            }
            return new CardDefinition(Id, Name, Cost, Damage.Value, Block, Draw, ManaGain,
                Upgraded, Rarity, ClassId, Theme, ComboBlock, EndureStrength, FireStacks, Effects?.ToArray(), Kind, chroma, PlayOnDraw, innate) { Growth = Growth, Origin = Origin, NumberScale = NumberScale };
        }

        // ------------------------------------------------------------------ UniqueContent
        /// <summary>A copy with the chroma, innate flag and growth of <paramref name="other"/>.</summary>
        internal CardDefinition WithMarks(CardDefinition other)
        { var copy = Copy(); copy.Chroma = other.Chroma; copy.Innate = other.Innate; copy.Growth = other.Growth; copy.Origin = other.Origin; copy.upgradedMemo = null; return copy; }
        public CardDefinition WithGrowth(int growth)
        { var copy = Copy(); copy.Growth = Num.Max(0, growth); copy.upgradedMemo = null; return copy; }
        /// <summary>Forjar en Combate: the same attack with <paramref name="extra"/> more printed damage.</summary>
        internal CardDefinition WithExtraDamage(Big extra)
        {
            if (extra <= 0) return this;
            var copy = Copy(); copy.upgradedMemo = null; copy.byCondition = null;
            copy.Damage = new BigValue(Damage.Value + extra);
            if (Effects != null)
            {
                var layers = Effects.ToArray(); var at = Array.FindIndex(layers, l => l.Condition == EffectCondition.Always && l.Damage > 0);
                if (at >= 0) layers[at] = layers[at].WithExtraDamage(extra);
                copy.Effects = new List<EffectLayer>(layers).AsReadOnly();
            }
            return copy;
        }

        /// <summary>The same card with other layers (a saved upgrade that is raised to today's numbers).</summary>
        internal CardDefinition WithEffects(EffectLayer[] layers)
        { var copy = Copy(); copy.upgradedMemo = null; copy.byCondition = null; copy.Effects = new List<EffectLayer>(layers).AsReadOnly(); return copy; }

        /// <summary>The same card with <paramref name="extra"/> more printed block (Cuaderno de Prácticas).</summary>
        internal CardDefinition WithExtraBlock(Big extra)
        {
            if (extra <= 0) return this;
            var copy = Copy(); copy.upgradedMemo = null; copy.byCondition = null; copy.Block = Block + extra;
            if (Effects != null)
            {
                var layers = Effects.ToArray(); var at = Array.FindIndex(layers, l => l.Condition == EffectCondition.Always && l.Block > 0);
                if (at >= 0) layers[at] = layers[at].WithExtraBlock(extra);
                copy.Effects = new List<EffectLayer>(layers).AsReadOnly();
            }
            return copy;
        }

        /// <summary>The same card at another cost (Atajo, Espiral Arcana).</summary>
        internal CardDefinition WithCost(int cost)
        { var copy = Copy(); copy.Cost = Num.Max(0, cost); copy.upgradedMemo = null; return copy; }

        /// <summary>The same card with every number of its effects at <paramref name="percent"/> of what it is now (never below 1).</summary>
        internal CardDefinition Scaled(Big percent)
        {
            if (percent == 100) return this;
            var copy = Copy(); copy.upgradedMemo = null; copy.byCondition = null;
            copy.NumberScale = Num.Max(1, NumberScale * percent / 100);
            copy.Damage = new BigValue(ScaleNumber(Damage.Value, percent)); copy.Block = ScaleNumber(Block, percent);
            copy.Draw = ScaleNumber(Draw, percent).Count(1000); copy.ManaGain = ScaleNumber(ManaGain, percent);
            if (Effects != null) copy.Effects = new List<EffectLayer>(Effects.Select(l => l.Scaled(percent))).AsReadOnly();
            if (turnPart != null) copy.turnPart = turnPart.Scaled(percent);
            return copy;
        }
        public static Big ScaleNumber(Big n, Big percent) => n <= 0 ? n : Num.Max(1, (n * percent + 50) / 100);

        private EffectLayer[] UpgradedEffects(int draw)
        {
            if (Effects == null) return null;
            var result = Effects.ToArray();
            for (var i = 0; i < result.Length; i++) result[i] = CardUpgrades.Earned(Id, CardUpgrades.Better(result[i], i == 0 && result[i].Condition == EffectCondition.Always, i == 0 ? draw : 0));
            return result;
        }

        /// <summary>A distinct object with the same values (each card of a fight is its own object, like the original's copy.copy).</summary>
        public CardDefinition Copy() => (CardDefinition)MemberwiseClone();
        public CardDefinition(string id, string name, int cost, Big damage, Big block, int draw = 0, Big manaGain = default, bool upgraded = false, int rarity = 1, string classId = "neutral", string theme = "acero", Big comboBlock = default, Big endureStrength = default, Big fireStacks = default, EffectLayer[] effects = null, CardKind kind = CardKind.Auto, ChromaKind chroma = ChromaKind.None, bool playOnDraw = false, bool innate = false)
        {
            if (string.IsNullOrWhiteSpace(id) || string.IsNullOrWhiteSpace(name)) throw new ArgumentException();
            if (cost < 0 || block < 0 || draw < 0 || manaGain < 0 || rarity < 1 || rarity > 5 || comboBlock < 0 || endureStrength < 0 || fireStacks < 0) throw new ArgumentOutOfRangeException();
            if (!Enum.IsDefined(typeof(ChromaKind), chroma)) throw new ArgumentOutOfRangeException(nameof(chroma));
            Chroma = chroma; PlayOnDraw = playOnDraw; Innate = innate;
            Id = id; Name = name; Cost = cost; Damage = new BigValue(damage); Block = block; Draw = draw; ManaGain = manaGain; Upgraded = upgraded; Rarity = rarity; ClassId = classId; Theme = theme; ComboBlock = comboBlock; EndureStrength = endureStrength; FireStacks = fireStacks;
            if (effects != null && effects.Any(e => e == null)) throw new ArgumentException("Null effect layer");
            Effects = effects == null ? null : new List<EffectLayer>(effects).AsReadOnly();
            Kind = kind == CardKind.Auto ? (damage > 0 || effects != null && effects.Any(e => e.Damage > 0) ? CardKind.Attack : CardKind.Skill) : kind;
        }
    }

    public static class DemoBattle
    {
        public static CombatState Create(HeroKind kind, int seed)
        {
            return new CombatState(HeroDefinition.For(kind), StarterDeck(kind), seed);
        }
        public static List<CardDefinition> StarterDeck(HeroKind kind)
        {
            var deck = new List<CardDefinition>();
            var attackName = kind == HeroKind.Mage ? "Ascua" : kind == HeroKind.Rogue ? "Puñalada" : "Golpe";
            for (var i = 0; i < 5; i++) deck.Add(new CardDefinition("strike", attackName, 1, kind == HeroKind.Mage ? 8 : 6, 0));
            for (var i = 0; i < 4; i++) deck.Add(new CardDefinition("guard", "Defender", 1, 0, 5));
            deck.Add(new CardDefinition("bash", "Embate", 2, 12, 0));
            return deck;
        }
    }
}
