using System;
using System.Collections.Generic;
using System.Linq;

namespace LastWish.Domain
{
    public sealed class RelicDefinition
    {
        public string Id { get; }
        public string Name { get; }
        public string Description { get; }
        public int Rarity { get; }
        public string Tag { get; }
        public string ClassId { get; }
        public IReadOnlyList<string> CardClasses { get; }
        public RelicDefinition(string id, string name, string description, int rarity, string tag = "", string classId = "neutral", string[] cardClasses = null)
        { Id = id; Name = name; Description = description; Rarity = rarity; Tag = tag; ClassId = classId; CardClasses = Array.AsReadOnly(cardClasses ?? Array.Empty<string>()); }
    }

    public enum PackTheme { Acero, Escudo, Magia, Epico, Poderes, Heroe, Medida }

    public sealed class PackDefinition
    {
        public PackTheme Theme { get; }
        public string Id { get; }
        public string Name { get; }
        public string Description { get; }
        public int Cost { get; }
        public PackDefinition(PackTheme theme, string id, string name, string description, int cost)
        { Theme = theme; Id = id; Name = name; Description = description; Cost = cost; }
    }

    /// <summary>A card offered by a reward or a pack (Card.lucky_drop marks luck's extra cards).</summary>
    public sealed class OfferedCard
    {
        public CardDefinition Card { get; }
        public bool Lucky { get; }
        public OfferedCard(CardDefinition card, bool lucky = false) { Card = card ?? throw new ArgumentNullException(nameof(card)); Lucky = lucky; }
    }

    /// <summary>A relic offered by a treasure, elite, boss, shop or gachapón, with its rolled chroma.</summary>
    public sealed class RelicOffer
    {
        public RelicDefinition Definition { get; }
        public ChromaKind Chroma { get; }
        public RelicOffer(RelicDefinition definition, ChromaKind chroma = ChromaKind.None) { Definition = definition ?? throw new ArgumentNullException(nameof(definition)); Chroma = chroma; }
    }

    public sealed class PackOffer
    {
        public PackDefinition Definition { get; }
        public ChromaKind Chroma { get; }
        /// <summary>The strategy its cards come from (Sobre a Medida; "" for the others).</summary>
        public string Strategy { get; }
        /// <summary>What tells its cards from the ones of any other pack of the same kind («» for the ones of always: one of each kind a floor).</summary>
        public string Salt { get; }
        /// <summary>A pack of a strategy brings at least one card of these stars, and rolls the rest with this much luck more: the ones a boss leaves are better than the ones on sale.</summary>
        public int Least { get; } public int Luck { get; }
        public PackOffer(PackDefinition definition, ChromaKind chroma = ChromaKind.None, string strategy = "", string salt = "", int least = 3, int luck = 0) { Definition = definition; Chroma = chroma; Strategy = strategy ?? ""; Salt = salt ?? ""; Least = least; Luck = luck; }
        /// <summary>«Sobre de Magia», or the strategy it is of: «Veneno».</summary>
        public string Name => Definition.Theme == PackTheme.Medida && StrategyContent.StrategyNames.TryGetValue(Strategy, out var road) ? road : Definition.Name;
    }

    public static class RunContent
    {
        /// <summary>The exported original relics, then the Unity ones (<see cref="SynergyContent"/>, <see cref="FusionContent"/>, <see cref="UniqueContent"/>, <see cref="ComboContent"/>, <see cref="StrategyContent"/>, <see cref="BreakerContent"/>, <see cref="LegendContent"/>).</summary>
        public static readonly IReadOnlyList<RelicDefinition> Relics = RelicCatalog.All.Concat(SynergyContent.Relics).Concat(FusionContent.Relics).Concat(UniqueContent.Relics).Concat(ComboContent.Relics).Concat(StrategyContent.Relics).Concat(BreakerContent.Relics).Concat(LegendContent.Relics).Concat(EventContent.Relics).ToList().AsReadOnly();
        /// <summary>The exported original cards with the Unity design changes applied (<see cref="CardDesign"/>), then the Unity
        /// cards (<see cref="SynergyContent"/>, <see cref="UniqueContent"/>, <see cref="ComboContent"/>, <see cref="StrategyContent"/>, <see cref="BreakerContent"/>, <see cref="LegendContent"/>). Runs on the original roster never offer the Unity ones (<see cref="RunState.Offers(string)"/>).</summary>
        public static readonly IReadOnlyList<CardDefinition> Cards = CardDesign.Apply(NumericCards.All).Concat(SynergyContent.Cards).Concat(UniqueContent.Cards).Concat(ComboContent.Cards).Concat(StrategyContent.Cards).Concat(BreakerContent.Cards).Concat(LegendContent.Cards).ToList().AsReadOnly();
        public static readonly IReadOnlyList<PackDefinition> Packs = Array.AsReadOnly(new[] {
            new PackDefinition(PackTheme.Acero, "acero", "Sobre de Acero", "Cartas de ataque", 75),
            new PackDefinition(PackTheme.Escudo, "escudo", "Sobre de Escudo", "Cartas defensivas", 75),
            new PackDefinition(PackTheme.Magia, "magia", "Sobre de Magia", "Cartas de magia mixta", 75),
            new PackDefinition(PackTheme.Epico, "epico", "Sobre Épico", "Cartas poderosas", 150),
            // only in Unity (user, 2026-12-26: «que ofrezcan una variedad de sobres, unos 5»)
            new PackDefinition(PackTheme.Poderes, "poderes", "Sobre de Poderes", "Solo Poderes", 100),
            new PackDefinition(PackTheme.Heroe, "heroe", "Sobre del Héroe", "Cartas de tu clase", 90),
            new PackDefinition(PackTheme.Medida, "medida", "Sobre de Estrategia", "Cartas de una estrategia", 120),
        });
        /// <summary>How many of <see cref="Packs"/> the original game had: the first ones.</summary>
        public const int OriginalPacks = 4;
        public static readonly string[] ClassIds = { "neutral", "warrior", "mage", "rogue" };
        public static PackDefinition Pack(PackTheme theme) => Packs[(int)theme];
        public static string ClassOf(HeroKind kind) => kind.ToString().ToLowerInvariant();
        public static RelicDefinition RelicByTag(string tag) => Relics.FirstOrDefault(r => r.Tag == tag);
        public static RelicDefinition RelicById(string id) => Relics.FirstOrDefault(r => r.Id == id);

        public static string RarityLabel(int rarity)
        {
            switch (rarity) { case 1: return "Común"; case 2: return "Poco común"; case 3: return "Rara"; case 4: return "Épica"; default: return "Legendaria"; }
        }
        public static string ClassLabel(string classId)
        {
            switch (classId) { case "warrior": return "Guerrera"; case "mage": return "Mago"; case "rogue": return "Pícara"; default: return "Neutral"; }
        }

        public static List<CardDefinition> StarterDeck(HeroKind kind)
        {
            var cards = new List<CardDefinition>();
            var owner = ClassOf(kind);
            var rogue = kind == HeroKind.Rogue;
            var attackId = rogue ? "punalada_base" : kind == HeroKind.Mage ? "proyectil_base" : "espadazo_base";
            var attackName = rogue ? "Puñalada" : kind == HeroKind.Mage ? "Proyectil Arcano" : "Espadazo";
            var blockId = rogue ? "esquiva_base" : kind == HeroKind.Mage ? "egida_base" : "bloqueo_base";
            var blockName = rogue ? "Esquiva" : kind == HeroKind.Mage ? "Égida" : "Bloqueo";
            for (var i = 0; i < (kind == HeroKind.Warrior ? 5 : 4); i++) cards.Add(new CardDefinition(attackId, attackName, 1, 6, 0, classId: owner));
            for (var i = 0; i < (kind == HeroKind.Mage ? 5 : 4); i++) cards.Add(new CardDefinition(blockId, blockName, 1, 0, rogue ? 6 : 5, classId: owner));
            if (rogue) cards.Add(new CardDefinition("finta_base", "Finta", 1, 4, 0, classId: owner, comboBlock: 4, effects: new[] { new EffectLayer(EffectCondition.Always, 4), new EffectLayer(EffectCondition.Combo, 0, 4) }));
            else if (kind == HeroKind.Mage) cards.Add(new CardDefinition("chispa_ignea_base", "Chispa Ígnea", 1, 4, 0, classId: owner, fireStacks: 2, effects: new[] { new EffectLayer(EffectCondition.Always, 4, element: ElementKind.Fire, stacks: 2) }));
            else cards.Add(new CardDefinition("guardia_ferrea_base", "Guardia Férrea", 1, 0, 5, classId: owner, endureStrength: 1, effects: new[] { new EffectLayer(EffectCondition.Always, 0, 5), new EffectLayer(EffectCondition.Endure, 0, commands: new[] { new CardCommand(CommandKind.Strength, 1) }) }));
            return cards;
        }
        /// <summary>The nine cards only a starting deck has, once each.</summary>
        public static readonly IReadOnlyList<CardDefinition> StarterCards = ((HeroKind[])Enum.GetValues(typeof(HeroKind))).SelectMany(StarterDeck).GroupBy(c => c.Id).Select(g => g.First()).ToList().AsReadOnly();
        /// <summary>A card that can be in a deck by its id (the ones of the runs and the ones heroes start with), or null.</summary>
        public static CardDefinition CardById(string id) => Cards.FirstOrDefault(c => c.Id == id) ?? StarterCards.FirstOrDefault(c => c.Id == id) ?? BreakerContent.Grown.FirstOrDefault(c => c.Id == id);

        /// <summary>A card in a word, to keep it in a file: its id, "+" when it is upgraded, and ":golden" or ":diamond".</summary>
        public static string CodeOf(CardDefinition card) => card.Id + (card.Upgraded ? "+" : "") + (card.Chroma == ChromaKind.None ? "" : ":" + card.Chroma.ToString().ToLowerInvariant());
        /// <summary>The card of a <see cref="CodeOf"/>, made again from the game's content, or null when it names none.</summary>
        public static CardDefinition FromCode(string code)
        {
            if (string.IsNullOrEmpty(code)) return null;
            if (!TakeChroma(ref code, out var chroma)) return null;
            var plus = code.EndsWith("+", StringComparison.Ordinal); var card = CardById(plus ? code.Substring(0, code.Length - 1) : code);
            if (card == null) return null;
            if (plus) card = card.Upgrade();
            return chroma == ChromaKind.None ? card.Copy() : card.WithChroma(chroma);
        }
        /// <summary>The same for a relic: its id, and ":golden" or ":diamond".</summary>
        public static string CodeOf(RelicOffer relic) => relic.Definition.Id + (relic.Chroma == ChromaKind.None ? "" : ":" + relic.Chroma.ToString().ToLowerInvariant());
        public static RelicOffer RelicFromCode(string code)
        {
            if (string.IsNullOrEmpty(code) || !TakeChroma(ref code, out var chroma)) return null;
            var relic = RelicById(code); return relic == null ? null : new RelicOffer(relic, chroma);
        }
        private static bool TakeChroma(ref string code, out ChromaKind chroma)
        {
            chroma = ChromaKind.None; var at = code.IndexOf(':'); if (at < 0) return true;
            var name = code.Substring(at + 1); code = code.Substring(0, at);
            return name.Length > 0 && char.IsLetter(name[0]) && Enum.TryParse(name, true, out chroma) && Enum.IsDefined(typeof(ChromaKind), chroma);
        }

        public static CardDefinition[] ForHero(HeroKind kind) => Cards.Where(c => c.ClassId == "neutral" || c.ClassId == ClassOf(kind)).ToArray();
    }
}
