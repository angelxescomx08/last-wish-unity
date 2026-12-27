using System;
using System.Collections.Generic;
using System.Linq;

namespace LastWish.Domain
{
    /// <summary>
    /// "Pruebas" knobs (domain/tuning.py). Defaults reproduce normal play exactly; the Pruebas
    /// screen edits <see cref="Current"/> and the runtime persists it.
    /// </summary>
    public sealed class Tuning
    {
        /// <summary>What she sets out with: two pulls of the first gachapón and something left (user, 2026-12-27: «en el primer gachapón te cuesta muchísimo llegar»; it was 150).</summary>
        public const int DefaultStartingGold = 300;
        public static readonly string[] ChromaKinds = { "card", "relic", "pack" };
        public static Tuning Current { get; private set; } = new Tuning();

        public Dictionary<string, double> ChromaChances { get; private set; } = new Dictionary<string, double>();
        public bool AllClassCards;
        public int StartingGold = DefaultStartingGold;
        public double GoldMultiplier = 1.0;
        public bool Invincible;
        public int ExtraMana, ExtraDraw, ExtraMaxHp, ExtraLuck, ExtraDamage, ExtraDexterity;
        public int ForcedBoss, ForcedEncounter, ForcedElite;
        public bool BossRooms, EliteRooms, GachaRooms;
        /// <summary>Pruebas: every combat room of the map opens La Alquimista's fusions.</summary>
        public bool FusionRooms;

        /// <summary>The decks the player has put together to start with, by hero; a hero without one starts with her own.</summary>
        private Dictionary<HeroKind, CardDefinition[]> startDecks = new Dictionary<HeroKind, CardDefinition[]>();
        /// <summary>The relics she starts with, one of each at most.</summary>
        private Dictionary<HeroKind, RelicOffer[]> startRelics = new Dictionary<HeroKind, RelicOffer[]>();
        public const int MaxStartDeck = 200;

        public static void Reset() => Current = new Tuning();
        /// <summary>Every knob back to normal play; what each hero starts with (<see cref="SetStartDeck"/>, <see cref="SetStartRelics"/>) stays: it has its own reset.</summary>
        public static void ResetValues() => Current = new Tuning { startDecks = Current.startDecks, startRelics = Current.startRelics };
        public static void Replace(Tuning value) => Current = value ?? throw new ArgumentNullException(nameof(value));

        public static int HeroLuck(int baseLuck) => Math.Max(0, baseLuck + Current.ExtraLuck);
        public static string ChromaKey(ChromaKind chroma, string kind) => (chroma == ChromaKind.Golden ? "golden" : "diamond") + ":" + kind;

        /// <summary>Chance of golden without luck, in the order of <see cref="ChromaKinds"/>. The Python game had 5, 8 and 6 %.</summary>
        public static readonly double[] GoldenChance = { 0.02, 0.03, 0.03 };

        public static double DefaultChromaChance(ChromaKind chroma, string kind)
        {
            var k = Array.IndexOf(ChromaKinds, kind);
            return chroma == ChromaKind.Golden && k >= 0 ? GoldenChance[k] : 0.0;
        }

        public static double ChromaChance(ChromaKind chroma, string kind)
        {
            var value = Current.ChromaChances.TryGetValue(ChromaKey(chroma, kind), out var custom) ? custom : DefaultChromaChance(chroma, kind);
            return Math.Max(0.0, Math.Min(1.0, value));
        }

        public bool HasStartDeck(HeroKind hero) => startDecks.ContainsKey(hero);
        /// <summary>She does not start as always: another deck, or relics.</summary>
        public bool HasOwnStart(HeroKind hero) => startDecks.ContainsKey(hero) || startRelics.ContainsKey(hero);
        public IReadOnlyList<RelicOffer> StartRelics(HeroKind hero) => startRelics.TryGetValue(hero, out var relics) ? relics : Array.Empty<RelicOffer>();
        public void SetStartRelics(HeroKind hero, IEnumerable<RelicOffer> relics)
        {
            var list = (relics ?? Enumerable.Empty<RelicOffer>()).Where(r => r != null).GroupBy(r => r.Definition.Id).Select(g => g.Last()).ToArray();
            if (list.Length == 0) startRelics.Remove(hero); else startRelics[hero] = list;
        }
        /// <summary>What <paramref name="hero"/> starts a run with: new copies of the player's deck, or of her own.</summary>
        public List<CardDefinition> StartDeck(HeroKind hero) => startDecks.TryGetValue(hero, out var cards) ? cards.Select(c => c.Copy()).ToList() : RunContent.StarterDeck(hero);
        /// <summary>The deck <paramref name="hero"/> starts with from now on. None, or the very cards she always has, is her normal start.</summary>
        public void SetStartDeck(HeroKind hero, IEnumerable<CardDefinition> cards)
        {
            var deck = (cards ?? Enumerable.Empty<CardDefinition>()).Where(c => c != null).Take(MaxStartDeck).ToArray();
            string[] Codes(IEnumerable<CardDefinition> of) => of.Select(RunContent.CodeOf).OrderBy(c => c, StringComparer.Ordinal).ToArray();
            if (deck.Length == 0 || Codes(deck).SequenceEqual(Codes(RunContent.StarterDeck(hero)))) startDecks.Remove(hero); else startDecks[hero] = deck;
        }

        public Tuning Clone()
        {
            var copy = (Tuning)MemberwiseClone();
            copy.startDecks = new Dictionary<HeroKind, CardDefinition[]>(startDecks); copy.startRelics = new Dictionary<HeroKind, RelicOffer[]>(startRelics);
            copy.ChromaChances = new Dictionary<string, double>(ChromaChances);
            return copy;
        }
    }
}
