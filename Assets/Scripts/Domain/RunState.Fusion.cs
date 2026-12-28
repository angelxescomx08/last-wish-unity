using System;
using System.Collections.Generic;
using System.Linq;

namespace LastWish.Domain
{
    /// <summary>
    /// What the relic list shows as one relic: a single owned relic, or relics fused together. The parts stay in
    /// <see cref="RunState.OwnedRelics"/> (every effect asks for its own tag, so nothing else changes) with the chroma the
    /// fusion gave them.
    /// </summary>
    public sealed class RelicSlot
    {
        public IReadOnlyList<OwnedRelic> Parts { get; }
        public RelicSlot(IReadOnlyList<OwnedRelic> parts) { if (parts == null || parts.Count == 0) throw new ArgumentException(nameof(parts)); Parts = parts; }
        public bool Fused => Parts.Count > 1;
        public OwnedRelic Main => Parts[0];
        /// <summary>"A + B" for two relics, "A y 3 más" for more.</summary>
        public string Name => Parts.Count == 1 ? Main.Definition.Name : Parts.Count == 2 ? Parts[0].Definition.Name + " + " + Parts[1].Definition.Name
            : Parts[0].Definition.Name + " y " + (Parts.Count - 1) + " más";
        public int Rarity => Parts.Max(p => p.Definition.Rarity);
        public ChromaKind Chroma => (ChromaKind)Parts.Max(p => (int)p.Chroma);
        public bool Active => Parts.Any(p => p.Active);
    }

    /// <summary>
    /// La Alquimista's fusions (the room <see cref="RoomKind.Fusion"/>, one per floor in the menu run): two cards of the deck
    /// into one (<see cref="CardFusion"/>), or two relics into one whose effects rise one chroma grade over the best of them
    /// (Normal → Dorada ×2 → Diamante ×3, the top). Each floor allows one card fusion and one relic fusion; the Piedra
    /// Filosofal lifts that limit and the Uróboros lets fused things be fused again. Prices grow with the rarity of every part.
    /// </summary>
    public sealed partial class RunState
    {
        public const int CardFusionBase = 75, CardFusionPerRarity = 25, RelicFusionPerRarity = 100;

        /// <summary>Relics whose effect does not grow with their chroma (on/off rules, things done when picked up, the Vale):
        /// a fusion leaves them as they are. The Ankh and the Escudo Espectral gain uses instead.</summary>
        public static readonly IReadOnlyCollection<string> FusionUnchangedTags = new HashSet<string>
        {
            "silk_glove", "diamond_cards", "collector_seal", "antiquary_seal", 
            "frost_amulet", "bottomless_bag", "voucher", "loaded_die", "member_card",
            "smith_hammer", "two_faced_coin", "worn_roundel", "blood_rune", "black_silk", "capuche",
            "stolen_watch", "singular_mirror", "tailor_scissors", "marked_cards", "portable_anvil", "iron_file",
            FusionContent.PhilosopherStone, FusionContent.Ouroboros,
            UniqueContent.TornMap, "doomed_mail", "upside_candle", UniqueContent.MonkeyPaw, UniqueContent.SplitMask,
            UniqueContent.MaskPrefix + "warrior", UniqueContent.MaskPrefix + "mage", UniqueContent.MaskPrefix + "rogue",
        };

        private readonly List<List<OwnedRelic>> relicFusions = new List<List<OwnedRelic>>();
        private List<RelicSlot> slotCache;
        private int slotCacheCount = -1, slotCacheVersion = -1, fusionVersion;

        /// <summary>The last floor a card fusion (and a relic fusion) was made on (0: none yet).</summary>
        public int CardFusionFloor { get; private set; }
        public int RelicFusionFloor { get; private set; }
        public int FusionsMade { get; private set; }
        /// <summary>Piedra Filosofal: no limit per floor.</summary>
        public bool UnlimitedFusions => HasRelic(FusionContent.PhilosopherStone);
        /// <summary>Uróboros: fused cards and relics can be fused again.</summary>
        public bool EternalFusions => HasRelic(FusionContent.Ouroboros);
        public bool CardFusionOpen => UnlimitedFusions || CardFusionFloor != Floor;
        public bool RelicFusionOpen => UnlimitedFusions || RelicFusionFloor != Floor;

        /// <summary>The relics as the lists show them: fused ones together, in the order the first of them was found.</summary>
        public IReadOnlyList<RelicSlot> RelicSlots
        {
            get
            {
                if (slotCache != null && slotCacheCount == ownedRelics.Count && slotCacheVersion == fusionVersion) return slotCache;
                var groupOf = new Dictionary<OwnedRelic, List<OwnedRelic>>();
                foreach (var g in relicFusions) foreach (var p in g) groupOf[p] = g;
                var emitted = new HashSet<List<OwnedRelic>>(); var slots = new List<RelicSlot>();
                foreach (var r in ownedRelics)
                {
                    if (groupOf.TryGetValue(r, out var g)) { if (emitted.Add(g)) slots.Add(new RelicSlot(g.AsReadOnly())); }
                    else slots.Add(new RelicSlot(new[] { r }));
                }
                slotCache = slots; slotCacheCount = ownedRelics.Count; slotCacheVersion = fusionVersion;
                return slotCache;
            }
        }

        /// <summary>Price after Máscara del Ladrón and, for the first fusion in the room, Tarjeta de Socio.</summary>
        public Big FusionPrice(Big basePrice, int purchases)
        {
            if (HasRelic(LegendContent.AlchemistRing)) return 0;   // Anillo de la Alquimista
            var price = ShopPrice(basePrice);
            if (purchases == 0 && HasRelic("member_card")) price = Num.Max(1, price / 2);
            return price;
        }

        // ------------------------------------------------------------ cards
        public bool CanFuseCard(CardDefinition card) => CardFusion.Fusible(card) && (!card.IsFusion || EternalFusions);
        public static int CardFusionBasePrice(CardDefinition a, CardDefinition b) =>
            CardFusionBase + CardFusionPerRarity * (CardFusion.Leaves(a).Sum(l => l.Rarity) + CardFusion.Leaves(b).Sum(l => l.Rarity));
        public Big CardFusionPrice(int a, int b, int purchases = 0) =>
            a < 0 || b < 0 || a >= deck.Count || b >= deck.Count ? 0 : FusionPrice(CardFusionBasePrice(deck[a], deck[b]), purchases);

        /// <summary>Why cards <paramref name="a"/> and <paramref name="b"/> cannot be fused now ("" when they can).</summary>
        public string CardFusionBlock(int a, int b, int purchases = 0)
        {
            if (a < 0 || b < 0 || a >= deck.Count || b >= deck.Count || a == b) return "Elige dos cartas distintas de tu mazo.";
            if (!CardFusionOpen) return "Ya fusionaste dos cartas en este piso.";
            foreach (var card in new[] { deck[a], deck[b] })
                if (!CanFuseCard(card)) return card.IsFusion ? card.Name + " ya está fusionada: necesitas el Uróboros." : card.Name + " no se puede fusionar.";
            if (Gold < CardFusionPrice(a, b, purchases)) return "No tienes suficiente oro.";
            return "";
        }

        /// <summary>The card cards <paramref name="a"/> and <paramref name="b"/> would make (null when they cannot be fused).</summary>
        public CardDefinition PreviewCardFusion(int a, int b)
        {
            if (a < 0 || b < 0 || a >= deck.Count || b >= deck.Count || a == b || !CardFusion.Fusible(deck[a]) || !CardFusion.Fusible(deck[b])) return null;
            var fused = CardFusion.Fuse(deck[a], deck[b]);
            return fused.Chroma == ChromaKind.Golden && HasRelic("diamond_cards") ? fused.WithChroma(ChromaKind.Diamond) : fused;
        }

        /// <summary>Pay and fuse: the new card takes the place of <paramref name="a"/>, <paramref name="b"/> leaves the deck.</summary>
        public CardDefinition FuseCards(int a, int b, int purchases = 0)
        {
            if (CardFusionBlock(a, b, purchases) != "") return null;
            var price = CardFusionPrice(a, b, purchases);
            var fused = PreviewCardFusion(a, b);
            Gold -= price;
            deck[a] = fused; deck.RemoveAt(b);
            CardFusionFloor = Floor; FusionsMade++;
            return fused;
        }

        // ------------------------------------------------------------ relics
        public bool CanFuseRelic(RelicSlot slot) => slot != null && (!slot.Fused || EternalFusions);
        public static int RelicFusionBasePrice(RelicSlot a, RelicSlot b) => RelicFusionPerRarity * (a.Parts.Sum(p => p.Definition.Rarity) + b.Parts.Sum(p => p.Definition.Rarity));
        public Big RelicFusionPrice(int a, int b, int purchases = 0)
        {
            var slots = RelicSlots;
            return a < 0 || b < 0 || a >= slots.Count || b >= slots.Count ? 0 : FusionPrice(RelicFusionBasePrice(slots[a], slots[b]), purchases);
        }

        /// <summary>The chroma both relics get: one grade over the better of them, Diamante at most.</summary>
        public static ChromaKind FusedRelicChroma(RelicSlot a, RelicSlot b) => (ChromaKind)Math.Min((int)ChromaKind.Diamond, Math.Max((int)a.Chroma, (int)b.Chroma) + 1);

        /// <summary>What the fusion does to one part: "×2" / "×3", "2 usos", or "sin cambio".</summary>
        public static string RelicFusionGain(OwnedRelic part, ChromaKind to)
        {
            var times = Math.Max((int)part.Chroma, (int)to) + 1;
            if (times <= part.Multiplier || FusionUnchangedTags.Contains(part.Definition.Tag)) return "sin cambio";
            if (part.Definition.Tag == "ankh" || part.Definition.Tag == "spectral_shield") return times + " usos";
            return "×" + times;
        }

        /// <summary>Whether fusing slots <paramref name="a"/> and <paramref name="b"/> makes any effect stronger.</summary>
        public bool RelicFusionGains(int a, int b)
        {
            var slots = RelicSlots;
            if (a < 0 || b < 0 || a >= slots.Count || b >= slots.Count) return false;
            var to = FusedRelicChroma(slots[a], slots[b]);
            return slots[a].Parts.Concat(slots[b].Parts).Any(p => RelicFusionGain(p, to) != "sin cambio");
        }

        public string RelicFusionBlock(int a, int b, int purchases = 0)
        {
            var slots = RelicSlots;
            if (a < 0 || b < 0 || a >= slots.Count || b >= slots.Count || a == b) return "Elige dos reliquias distintas.";
            if (!RelicFusionOpen) return "Ya fusionaste dos reliquias en este piso.";
            foreach (var slot in new[] { slots[a], slots[b] })
                if (!CanFuseRelic(slot)) return slot.Name + " ya está fusionada: necesitas el Uróboros.";
            if (Gold < RelicFusionPrice(a, b, purchases)) return "No tienes suficiente oro.";
            return "";
        }

        /// <summary>Pay and fuse relic slots <paramref name="a"/> and <paramref name="b"/>; returns the new slot.</summary>
        public RelicSlot FuseRelics(int a, int b, int purchases = 0)
        {
            if (RelicFusionBlock(a, b, purchases) != "") return null;
            var price = RelicFusionPrice(a, b, purchases);
            var slots = RelicSlots; var first = slots[a]; var second = slots[b];
            var to = FusedRelicChroma(first, second);
            var parts = first.Parts.Concat(second.Parts).ToList();
            Gold -= price;
            relicFusions.RemoveAll(g => g.Any(p => parts.Contains(p)));
            foreach (var p in parts) p.Promote(to);
            relicFusions.Add(parts);
            RelicFusionFloor = Floor; FusionsMade++; fusionVersion++;
            Hp = Num.Min(Hp, MaxHp);
            return RelicSlots.First(s => s.Parts.Count == parts.Count && s.Parts[0] == parts[0]);
        }

        // ------------------------------------------------------------ the room on the map
        /// <summary>The floor map; the menu run turns two combat rooms in the middle rows into La Alquimista's room and the house of packs, and adds the fire
        /// (<see cref="RoomKind.Camp"/>) beside the way, each chosen by its own seeded generator so every other room of the floor stays as it was.</summary>
        private RunMap GenerateMap()
        {
            var map = RunMap.Generate(Seed + Restarts * 6700417L, Floor);
            if (Roster == EnemyRoster.Expanded) { PlaceRoom(map, RoomKind.Fusion, "fusion:", RoomKind.Shop, RoomKind.Warlock); PlaceRoom(map, RoomKind.Packs, "packs:", RoomKind.Shop, RoomKind.Gacha); map.AddNook(RoomKind.Camp, new PyRandom("camp:" + Seed + ":" + Floor)); }
            return map;
        }

        /// <summary>One combat room of the middle rows becomes a room of <paramref name="kind"/>, away from the rows of <paramref name="apart"/> if it can be.</summary>
        private void PlaceRoom(RunMap map, RoomKind kind, string dice, params RoomKind[] apart)
        {
            var rows = RunMap.RowsForFloor(Floor);
            var busy = new HashSet<int>(map.Nodes.Where(n => apart.Contains(n.Kind)).Select(n => n.Row));
            var combats = map.Nodes.Where(n => n.Kind == RoomKind.Combat && n.Row >= 1 && n.Row <= rows - 3).OrderBy(n => n.Id, StringComparer.Ordinal).ToList();
            var preferred = combats.Where(n => !busy.Contains(n.Row)).ToList();
            var options = preferred.Count > 0 ? preferred : combats.Count > 0 ? combats
                : map.Nodes.Where(n => n.Kind == RoomKind.Combat && n.Row > 0 && n.Row < rows - 1).OrderBy(n => n.Id, StringComparer.Ordinal).ToList();
            if (options.Count == 0) { var events = map.Nodes.Where(n => n.Kind == RoomKind.Event).OrderBy(n => n.Id, StringComparer.Ordinal).ToList(); if (events.Count < 2) return; options = events; }   // a floor so narrow that no fight is left: one of its two events
            options[(int)(new PyRandom(dice + Seed + ":" + Floor).Random() * options.Count) % options.Count].Kind = kind;
        }

        // ------------------------------------------------------------ checkpoint
        private void RestoreFusions(RunSave save)
        {
            CardFusionFloor = Math.Max(0, save.cardFusionFloor); RelicFusionFloor = Math.Max(0, save.relicFusionFloor); FusionsMade = Math.Max(0, save.fusionsMade);
            if (save.ownedRelics == null) return;
            var groups = new Dictionary<int, List<OwnedRelic>>();
            for (var i = 0; i < save.ownedRelics.Length && i < ownedRelics.Count; i++)
            {
                var g = save.ownedRelics[i].group;
                if (g <= 0) continue;
                if (!groups.TryGetValue(g, out var list)) groups[g] = list = new List<OwnedRelic>();
                list.Add(ownedRelics[i]);
            }
            foreach (var list in groups.Values) if (list.Count > 1) relicFusions.Add(list);
            fusionVersion++;
        }

        private int[] FusionGroups()
        {
            var ids = new int[ownedRelics.Count];
            for (var k = 0; k < relicFusions.Count; k++)
                foreach (var p in relicFusions[k]) { var i = ownedRelics.IndexOf(p); if (i >= 0) ids[i] = k + 1; }
            return ids;
        }
    }
}
