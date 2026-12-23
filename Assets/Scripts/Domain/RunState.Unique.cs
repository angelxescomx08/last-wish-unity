using System;
using System.Collections.Generic;
using System.Linq;

namespace LastWish.Domain
{
    /// <summary>What the cards and relics of <see cref="UniqueContent"/> do outside a fight: the skipped room (Mapa Rasgado), the
    /// captive (Jaula Vacía), the seed that grows, the wound that stays, the loot, and the two relics that ask when they are
    /// picked up (Pata de Mono, Máscara Partida).</summary>
    public sealed partial class RunState
    {
        /// <summary>The last floor a room was skipped on (0: never).</summary>
        public int SkipFloor { get; private set; }
        /// <summary>The last floor an enemy was captured on (0: never).</summary>
        public int CageFloor { get; private set; }
        /// <summary>The captive that will fight in the next combat ("" when the cage is empty).</summary>
        public string CagedAi { get; private set; } = "";
        /// <summary>The Legendary a Semilla Dormida bloomed into after the last fight (null: none did).</summary>
        public CardDefinition LastBloom { get; private set; }

        // ------------------------------------------------------------------ Mapa Rasgado
        public bool CanSkipRooms => HasRelic(UniqueContent.TornMap) && SkipFloor != Floor && !IsDead && choices.Count == 0;
        public bool CanSkip(MapRoom node) => CanSkipRooms && node != null && node.Available && !node.Visited && node.Kind != RoomKind.Boss;
        /// <summary>Walk past a room without entering: it counts as visited and opens its neighbours. Once per floor.</summary>
        public bool SkipRoom(string id)
        {
            var node = Map.Find(id);
            if (!CanSkip(node)) return false;
            Map.MarkVisited(id); CurrentRoomId = id; SkipFloor = Floor;
            return true;
        }

        // ------------------------------------------------------------------ after a fight
        /// <summary>The marks a won fight leaves on the run: Heridas of the Herencia Maldita, the captive, and the seeds one
        /// victory older (the fifth one blooms).</summary>
        public void AfterCombat(CombatState state)
        {
            if (state == null) return;
            CagedAi = "";   // the one that fought beside the hero is free
            if (state.FirstFallen != null && HasRelic(UniqueContent.EmptyCage) && CageFloor != Floor) { CagedAi = state.FirstFallen.Ai; CageFloor = Floor; }
            for (var i = 0; i < state.CursesForDeck; i++) deck.Add(CombatState.StatusCard("status_herida"));
            LastBloom = null;
            for (var i = 0; i < deck.Count; i++)
            {
                if (deck[i].Id != UniqueContent.Seed) continue;
                var grown = deck[i].WithGrowth(deck[i].Growth + 1);
                deck[i] = grown.Growth < UniqueContent.SeedWins ? grown : LastBloom = Bloom(grown, i);
            }
        }

        private CardDefinition Bloom(CardDefinition seed, int index)
        {
            var own = RunContent.ClassOf(HeroKind);
            var options = RunContent.Cards.Where(c => c.Rarity == 5 && c.ClassId == own && Offers(c.Id)).ToList();
            if (options.Count == 0) options = RunContent.Cards.Where(c => c.Rarity == 5 && c.ClassId == own).ToList();
            var flower = new PyRandom("bloom:" + Seed + ":" + Floor + ":" + (CurrentRoomId ?? "None") + ":" + index).Choice(options);
            if (seed.Upgraded) flower = flower.Upgrade();
            if (seed.Innate) flower = flower.WithInnate();
            return seed.Chroma == ChromaKind.None ? flower.Copy() : flower.WithChroma(seed.Chroma);
        }

        private void ReleaseCaptive(CombatState state)
        {
            if (string.IsNullOrEmpty(CagedAi)) return;
            var definition = EnemyCatalog.AllDefinitions.FirstOrDefault(d => d.Ai == CagedAi);
            state.JoinAlly(definition, Clamp((long)(UniqueContent.CageDamage + UniqueContent.CageDamagePerFloor * (long)Floor) * Math.Max(1, RelicEffect(UniqueContent.EmptyCage))));
        }

        // ------------------------------------------------------------------ Desvalijar
        /// <summary>The extra cards of a looted reward: always Rara or better, never one already offered.</summary>
        private List<OfferedCard> LootCards(string roomId, int count, IEnumerable<OfferedCard> offered)
        {
            var seen = new HashSet<string>(offered.Select(c => c.Card.Id));
            var pool = PoolForClasses(AllowedCardClasses()).Where(c => c.Rarity >= 3 && !seen.Contains(c.Id)).ToList();
            var seed = RewardSeed(roomId) ^ 0x100D;
            return WithChromas(PickCards(pool, Math.Min(count, MaxLoot), new PyRandom(seed), Luck), seed, Luck);
        }
        /// <summary>Most extra cards a fight can loot (the reward screen holds them all).</summary>
        public const int MaxLoot = 2;

        // ------------------------------------------------------------------ Pata de Mono, Máscara Partida
        /// <summary>The relics a pending choice offers (the paw: three Legendaries; the mask: the other classes).</summary>
        public List<RelicOffer> ChoiceRelics(DeckChoice choice)
        {
            if (choice == null || !choice.Relic) return new List<RelicOffer>();
            var owned = new HashSet<string>(ownedRelics.Select(r => r.Definition.Tag)); var own = RunContent.ClassOf(HeroKind);
            if (choice.Kind == "mask")
                return RunContent.Relics.Where(r => UniqueContent.IsMaskVariant(r.Id) && r.Tag != UniqueContent.MaskPrefix + own && !owned.Contains(r.Tag)).Select(r => new RelicOffer(r)).ToList();
            var pool = RunContent.Relics.Where(r => r.Rarity == 5 && (r.ClassId == "neutral" || r.ClassId == own) && r.Tag != UniqueContent.MonkeyPaw && !owned.Contains(r.Tag) && Offers(r.Id)).ToList();
            var paw = ownedRelics.LastOrDefault(r => r.Definition.Tag == UniqueContent.MonkeyPaw);
            var rng = new PyRandom("paw:" + Seed + ":" + ownedRelics.Count);
            return PickRelics(pool, 3, rng, 0).Select(r => new RelicOffer(r, paw?.Chroma ?? ChromaKind.None)).ToList();
        }

        /// <summary>Takes <paramref name="offer"/>. The paw then keeps one of the hero's other relics at random (returned); the
        /// mask becomes the mask of that class.</summary>
        public OwnedRelic ResolveRelicChoice(DeckChoice choice, RelicOffer offer)
        {
            if (choice == null || !choice.Relic || offer == null) return null;
            if (choice.Kind == "mask")
            {
                var mask = ownedRelics.LastOrDefault(r => r.Definition.Tag == UniqueContent.SplitMask);
                if (mask != null) LoseRelic(mask);
                AcquireRelic(new RelicOffer(offer.Definition, mask?.Chroma ?? offer.Chroma));
                return null;
            }
            var lost = ownedRelics.Where(r => r.Definition.Tag != UniqueContent.MonkeyPaw).ToList();
            var gone = lost.Count == 0 ? null : new PyRandom("paw_price:" + Seed + ":" + ownedRelics.Count).Choice(lost);
            if (gone != null) LoseRelic(gone);
            AcquireRelic(offer);
            return gone;
        }

        private void LoseRelic(OwnedRelic relic)
        {
            ownedRelics.Remove(relic);
            foreach (var group in relicFusions) group.Remove(relic);
            relicFusions.RemoveAll(g => g.Count < 2);
            fusionVersion++; Hp = Math.Min(Hp, MaxHp);
        }

        // ------------------------------------------------------------------ Carta de Despedida
        /// <summary>The card the hero before this one left when she died joins the starting deck.</summary>
        public void Inherit(CardDefinition card) { if (card != null) AddCard(card); }
    }
}
