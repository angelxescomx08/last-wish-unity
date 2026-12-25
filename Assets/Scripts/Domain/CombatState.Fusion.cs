using System;
using System.Collections.Generic;
using System.Linq;

namespace LastWish.Domain
{
    /// <summary>One hit of a fused power's attack or skill part (<see cref="CardDefinition.TurnPart"/>) on a random enemy.</summary>
    public readonly struct FusionStrike
    {
        public CardDefinition Power { get; }
        public string EnemyId { get; }
        public string EnemyName { get; }
        public Big HpLost { get; }
        public bool Killed { get; }
        /// <summary>Block the hero gained from this resolution (a skill part's block always goes to her).</summary>
        public Big BlockGained { get; }
        public FusionStrike(CardDefinition power, string enemyId, string enemyName, Big hpLost, bool killed, Big blockGained = default)
        { Power = power; EnemyId = enemyId; EnemyName = enemyName; HpLost = hpLost; Killed = killed; BlockGained = blockGained; }
    }

    /// <summary>Rules of fused cards in combat (<see cref="CardFusion"/>): the turn part of fused powers and the ceiling on how
    /// much one play may resolve.</summary>
    public sealed partial class CombatState
    {
        /// <summary>The most layer resolutions one play may do (its casts × Combo and Despojo repeats × turn parts). Normal play
        /// never gets near it; it keeps stacked multipliers (Sombra Gemela ×1024, Corona del Solitario, fusions) inside one
        /// frame. What would go past it is lost, like the other ceilings (×1024, a hand of 10, 10 draws per play).</summary>
        public const int MaxResolutionsPerPlay = 4096;
        /// <summary>Repeats of a layer that resolve one by one; what is beyond resolves once with its numbers multiplied.</summary>
        public const int RepeatsApart = 1023;
        /// <summary>The same ceiling for the turn parts of every fused power at the start of a turn.</summary>
        public const int MaxResolutionsPerTurnStart = 4096;

        private List<FusionStrike> strikes = new List<FusionStrike>();
        private bool manaOverflow;

        /// <summary>The hits of fused powers in the last play or at the start of this turn.</summary>
        public IReadOnlyList<FusionStrike> FusionStrikes => strikes;

        /// <summary>A fused power's attack or skill part, once, on a random living enemy. It is not a card played: it does not
        /// count for Combo, Ráfaga de Cortes or the relics of "your first attack"; Fuerza, Débil, Vulnerable and the general
        /// bonuses (Orbe de Fuego, Brasero, Escalera) apply. Void never activates (no mana is paid).</summary>
        private void ResolveTurnPart(CardDefinition power)
        {
            var part = power.TurnPart;
            if (part == null) return;
            var alive = enemies.Where(e => e.Alive).ToArray();
            if (alive.Length == 0) return;
            var enemy = alive[random.Next(alive.Length)]; var target = enemies.IndexOf(enemy);
            var hp = enemy.Hp; var block = Block;
            var savedCard = resolvingCard; var savedMask = resolvingMask; var savedMana = spentMana;
            resolvingCard = null; resolvingMask = 0; spentMana = 1;   // an X part counts 1 mana
            try
            {
                var mask = ActiveConditions(part, target) & ~(1u << (int)EffectCondition.Void);
                ResolveNumeric(part, target, mask, GoldDamage(part));
            }
            finally { resolvingCard = savedCard; resolvingMask = savedMask; spentMana = savedMana; }
            strikes.Add(new FusionStrike(power, enemy.Id, enemy.Definition.Name, Num.Max(0, hp - enemy.Hp), !enemy.Alive, Num.Max(0, Block - block)));
            EffectVersion++;
        }

        /// <summary>Start of the hero's turn, after the hand is drawn: every fused power's turn part acts (once per cast).
        /// Mana it gains may go over the maximum this turn (the turn's mana is already full), like the Batería Arcana.</summary>
        private void FusedTurnParts()
        {
            var budget = MaxResolutionsPerTurnStart; var any = false;
            manaOverflow = true;
            try
            {
                foreach (var power in powers.ToArray())
                {
                    if (power.TurnPart == null) continue;
                    for (var cast = 0; cast < power.CastCount && budget > 0 && !Finished; cast++) { budget--; any = true; ResolveTurnPart(power); }
                }
            }
            finally { manaOverflow = false; }
            if (!any) return;
            CheckRelicDeaths(); SpreadPoison();
            EnemyPatterns.ReactToDeaths(enemies); HandleEnemyDeaths(); EnsureTarget();
        }

        private Big ManaCap => manaOverflow ? Big.Infinite : ManaMaximum;

        /// <summary>HP the hero lost to poison at the start of this turn.</summary>
        public Big TurnStartPoison { get; private set; }
        /// <summary>HP the hero lost at the start of this turn to her own cards: powers that cost life (Sangre Hirviente) and
        /// the costs of fused powers' parts ("pierdes 3 de vida"). Never an enemy's blow.</summary>
        public Big TurnStartSelfLoss { get; private set; }
        private bool turnStartTracking;
    }
}
