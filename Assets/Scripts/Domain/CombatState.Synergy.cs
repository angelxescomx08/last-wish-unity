using System;
using System.Collections.Generic;
using System.Linq;

namespace LastWish.Domain
{
    /// <summary>Rules of the Unity cards and relics in <see cref="SynergyContent"/> (the hooks sit in the play, draw, element
    /// and end-of-turn code).</summary>
    public sealed partial class CombatState
    {
        private int startingDeckSize, crucibleCharges;
        private bool crownUsed;
        private IGoldPurse purse;
        private List<(CardDefinition from, CardDefinition to)> gilded = new List<(CardDefinition, CardDefinition)>();

        /// <summary>Gold the hero carries now: the run's purse (a fight without a run keeps its own, starting at 0).</summary>
        public int Gold => purse?.Gold ?? 0;
        /// <summary>Gold won during this fight and paid at once (Soborno, Monedero de Cuero), interest included.</summary>
        public int GoldPaid { get; private set; }
        /// <summary>Cards in the deck when the fight began (Corona del Solitario).</summary>
        public int StartingDeckSize => startingDeckSize;
        /// <summary>Hand cards the last play turned golden (Baño de Oro): the object that left the hand and the one that replaced it.</summary>
        public IReadOnlyList<(CardDefinition from, CardDefinition to)> CardsGilded => gilded;

        /// <summary>Gold gains of the fight go straight into this purse (the run), so its interest pays on each one.</summary>
        public void UsePurse(IGoldPurse value) => purse = value ?? throw new ArgumentNullException(nameof(value));

        /// <summary>The purse of a fight without a run, and of every preview (a preview never pays the real run).</summary>
        private sealed class LocalPurse : IGoldPurse
        {
            private readonly int interestPercent;
            public int Gold { get; private set; }
            public LocalPurse(int gold, int interestPercent) { Gold = Math.Max(0, gold); this.interestPercent = Math.Max(0, interestPercent); }
            public bool Spend(int amount) { if (amount < 0 || amount > Gold) return false; Gold -= amount; return true; }
            public int GainGold(int amount)
            {
                if (amount <= 0) return 0;
                Gold = Saturate((long)Gold + amount);
                var interest = Saturate((long)Gold * interestPercent / 100);
                Gold = Saturate((long)Gold + interest);
                return interest;
            }
        }

        private IGoldPurse DetachedPurse() => new LocalPurse(Gold, RelicPower("compound_interest", 10));

        private void GainGold(int amount)
        {
            if (amount <= 0) return;
            if (purse == null) purse = DetachedPurse();
            var before = purse.Gold; purse.GainGold(amount);
            GoldPaid = Saturate((long)GoldPaid + Math.Max(0, purse.Gold - before)); EffectVersion++;
        }

        private static bool HasCommand(CardDefinition card, CommandKind kind)
        {
            if (card?.Effects == null) return false;
            for (var i = 0; i < card.Effects.Count; i++)
            {
                var commands = card.Effects[i].Commands;
                for (var j = 0; j < commands.Count; j++) if (commands[j].Kind == kind) return true;
            }
            return false;
        }

        /// <summary>Soborno: +1 damage per 100 gold carried.</summary>
        private int GoldDamage(CardDefinition card) => HasCommand(card, CommandKind.Bribe) ? Gold / SynergyContent.BribeGoldPerDamage : 0;

        private static ElementKind? ElementOf(EnemyState enemy)
        {
            for (var i = 0; i < 4; i++) if (enemy.Statuses[(StatusKind)((int)StatusKind.Fire + i)] > 0) return (ElementKind)i;
            return null;
        }

        /// <summary>Vaivén reacts whenever its target already holds an element.</summary>
        private bool SwingReacts(CardDefinition card, int target) =>
            target >= 0 && target < enemies.Count && enemies[target].Alive && ElementOf(enemies[target]).HasValue && HasCommand(card, CommandKind.ElementSwing);

        /// <summary>Vaivén: Water on Fire (Vapor), Fire on anything else (Vapor, Magma, Incendio) or on no element.</summary>
        private void SwingElement(int target, int stacks)
        {
            if (target < 0 || target >= enemies.Count || !enemies[target].Alive) return;
            var element = ElementOf(enemies[target]) == ElementKind.Fire ? ElementKind.Water : ElementKind.Fire;
            ApplyElement(target, element, resolvingCard != null ? CardStacks(resolvingCard, element, stacks) : Charged(element, stacks));
        }

        /// <summary>Piedra de Eco: after a reaction the enemy keeps 1 of the element that set it off (Incendio already leaves Fire).</summary>
        private void EchoElement(EnemyState enemy, StatusKind incoming)
        {
            var echo = RelicPower("echo_stone");
            if (echo <= 0 || !enemy.Alive || ElementOf(enemy).HasValue) return;
            enemy.Statuses.Add(incoming, echo);
        }

        /// <summary>Herida que no Cierra: back from the discard to the hand.</summary>
        private void ReturnToHand()
        {
            var card = resolvingCard;
            if (card == null || hand.Count >= HandMaxSize) return;
            var index = discard.LastIndexOf(card);
            if (index < 0) return;
            discard.RemoveAt(index); hand.Add(card); EffectVersion++;
        }

        /// <summary>Contagio: the target's Veneno is applied again to another enemy at random.</summary>
        private void Contagion(EnemyState enemy)
        {
            if (!enemy.Alive) return;
            var stacks = enemy.Statuses[StatusKind.Poison];
            if (stacks <= 0) return;
            var others = enemies.Where(e => e.Alive && e != enemy).ToArray();
            if (others.Length == 0) return;
            PoisonEnemy(others[random.Next(others.Length)], stacks);
        }

        /// <summary>Desenvainar: draw <paramref name="count"/>; each Daga Oculta drawn this way draws one more (at most 10 more).</summary>
        private void DrawBlades(int count)
        {
            var remaining = count; var bonus = 0;
            while (remaining > 0)
            {
                remaining--;
                var daggersBefore = daggersDrawn; var handBefore = hand.Count;
                DrawCards(1);
                var found = daggersDrawn - daggersBefore;
                if (found == 0 && hand.Count == handBefore) break;   // nothing left to draw, or the hand is full
                for (; found > 0 && bonus < SynergyContent.DrawBladesBonus; found--) { bonus++; remaining++; }
            }
        }

        private static bool Gildable(CardDefinition card) => card.Chroma == ChromaKind.None && !card.Id.StartsWith("status_", StringComparison.Ordinal);
        /// <summary>The card turned golden for this fight (diamond with Cartas de Diamante).</summary>
        private CardDefinition Gilded(CardDefinition card) => card.WithChroma(HasRelic("diamond_cards") ? ChromaKind.Diamond : ChromaKind.Golden);

        /// <summary>Baño de Oro: the most expensive plain card of the hand turns golden (the leftmost on a tie).</summary>
        private void GildPriciest()
        {
            var best = -1;
            for (var i = 0; i < hand.Count; i++)
                if (Gildable(hand[i]) && (best < 0 || hand[i].Cost > hand[best].Cost)) best = i;
            if (best < 0) return;
            var from = hand[best]; var to = Gilded(from);
            ReplaceInHand(best, to); gilded.Add((from, to));
        }

        /// <summary>Crisol: a card drawn while it holds a charge comes into the hand golden.</summary>
        private CardDefinition CrucibleDraw(CardDefinition card)
        {
            if (crucibleCharges <= 0 || !Gildable(card)) return card;
            crucibleCharges--; return Gilded(card);
        }

        /// <summary>Funda de Malabarista: a Daga Oculta that plays itself on the draw counts as a card played this turn.</summary>
        private void CountDrawnDagger()
        {
            if (!HasRelic("juggler_sheath")) return;
            cardsPlayed = Saturate((long)cardsPlayed + 1); EffectVersion++;
        }

        /// <summary>Corona del Solitario: extra casts of the card being played (the first of the turn, or every card with a deck of 8 or fewer).</summary>
        private int CrownCasts()
        {
            var extra = !crownUsed || startingDeckSize <= SynergyContent.SolitaireDeck ? RelicPower("solitaire_crown") : 0;
            crownUsed = true;
            return extra;
        }

        /// <summary>Fuente de Hierro and Monedero de Cuero, at the end of the hero's turn.</summary>
        private void EndTurnSynergyRelics()
        {
            var fount = RelicPower("iron_fount");
            if (fount > 0 && Block > 0) HealHero((long)(Block / 2) * fount);
            GainGold(RelicPower("leather_purse", 3));
        }
    }
}
