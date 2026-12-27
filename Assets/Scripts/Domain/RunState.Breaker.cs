using System;
using System.Collections.Generic;
using System.Linq;

namespace LastWish.Domain
{
    /// <summary>What the cards and relics of <see cref="BreakerContent"/> leave on the run: cards that grew, others that are gone, the maximum life won, the hardest blow, what is
    /// left over for the next fight and the relics that change by themselves.</summary>
    public sealed partial class RunState
    {
        /// <summary>Strength and Dexterity the Estómago de Piedra has given for the run.</summary>
        public Big StomachBonus { get; private set; }
        /// <summary>The hardest blow of the run (Libro de Récords).</summary>
        public Big RecordBlow { get; private set; }
        /// <summary>What was left over when the last enemy of the last fight fell (Eco Lejano).</summary>
        public Big EchoDamage { get; private set; }
        /// <summary>Fights won with Comprar la Victoria: each one doubles its price.</summary>
        public int VictoriesBought { get; private set; }
        /// <summary>The relic the Relicario Viviente changed when this floor began (null: none).</summary>
        public OwnedRelic LastRaised { get; private set; }
        /// <summary>Card rewards of a plain fight (Gemelo Malvado: one more).</summary>
        public int FightRewards => HasRelic(BreakerContent.EvilTwin) ? 2 : 1;
        /// <summary>What the cards of a fight became for good, for a note by the gold.</summary>
        public CardDefinition LastGrown { get; private set; }

        /// <summary>A card has left the deck for good.</summary>
        private void NoteGone(int cards)
        { if (cards > 0) StomachBonus += (Big)cards * RelicEffect(BreakerContent.StoneStomach); GoneLegend(cards); }

        // ------------------------------------------------------------------ after a fight
        private void AfterCombatBreaker(CombatState state)
        {
            var half = HasRelic(BreakerContent.PetBook); LastGrown = null;
            void Grow(int place, CardDefinition now) { if (now.Id != deck[place].Id) LastGrown = now; deck[place] = now; }
            foreach (var wolf in state.Hunted) if (wolf.Key < deck.Count && BreakerContent.IsWolf(deck[wolf.Key].Id)) Grow(wolf.Key, BreakerContent.Fed(deck[wolf.Key], wolf.Value, half));
            foreach (var spark in state.Studied) if (spark.Key < deck.Count) Grow(spark.Key, BreakerContent.Taught(deck[spark.Key], spark.Value, half));
            foreach (var meal in state.Meals) if (meal.place < deck.Count && deck[meal.place].Id == BreakerContent.Chimera) deck[meal.place] = CombatState.Digest(deck[meal.place], meal.food);
            for (var k = 0; k < state.GoldInks; k++) for (var i = 0; i < deck.Count; i++) if (deck[i].Id == StrategyContent.Page && deck[i].Chroma != ChromaKind.Diamond) deck[i] = deck[i].WithChroma(deck[i].Chroma + 1);
            var drills = RelicEffect(BreakerContent.ExerciseBook);   // Cuaderno de Prácticas
            if (drills > 0) for (var i = 0; i < deck.Count; i++) if (deck[i].Id.EndsWith("_base", StringComparison.Ordinal)) deck[i] = deck[i].WithExtraDamage(deck[i].Damage.Value > 0 ? drills : 0).WithExtraBlock(deck[i].Block > 0 ? drills : 0);
            BonusMaxHp += state.MaxHpWon; VictoriesBought = state.VictoriesBought; RecordBlow = Num.Max(RecordBlow, state.BestBlow);
            EchoDamage = state.EchoLeft * RelicEffect(BreakerContent.DistantEcho);
            AfterCombatLegend(state); foreach (var relic in state.SacrificedRelics) if (ownedRelics.Contains(relic)) LoseRelic(relic);
        }

        /// <summary>The cards that left the deck during the fight (the inks that were used up, what was eaten or sold), the last places first, and then the ones that came to stay.</summary>
        private void SettleDeck(CombatState state)
        {
            var gone = state.GoneForever.Concat(deck.Any(c => c.Id == StrategyContent.Page) ? state.SpentInks.Where(p => p < deck.Count && StrategyContent.IsInk(deck[p].Id)) : Enumerable.Empty<int>())
                .Where(p => p >= 0 && p < deck.Count).Distinct().OrderByDescending(p => p).ToList();
            foreach (var place in gone) { if (deck.Count <= MinDeck) break; deck.RemoveAt(place); NoteGone(1); }
            foreach (var card in state.CertifiedCards) AddCard(card);
        }

        // ------------------------------------------------------------------ between fights
        /// <summary>Relicario Viviente: a relic at random goes up one grade when a floor begins.</summary>
        private void RaiseRelics()
        {
            LastRaised = null;
            for (int k = 0, times = RelicEffect(BreakerContent.Reliquary); k < times; k++)
            {
                var plain = ownedRelics.Where(r => r.Chroma != ChromaKind.Diamond).ToList(); if (plain.Count == 0) return;
                LastRaised = new PyRandom("reliquary:" + Seed + ":" + Floor + ":" + k).Choice(plain); LastRaised.Promote(LastRaised.Chroma + 1); fusionVersion++;
            }
        }

        /// <summary>Gemelo Malvado: one enemy more in a plain fight.</summary>
        private List<EnemyState> WithTwin(List<EnemyState> enemies, string roomId)
        {
            for (var k = 0; k < RelicEffect(BreakerContent.EvilTwin) && enemies.Count < 3; k++) EnemyCatalog.AddTwin(new PyRandom("twin:" + Seed + ":" + Floor + ":" + roomId + ":" + k), enemies, Floor, roomId + "_twin" + k);
            return enemies;
        }
    }
}
