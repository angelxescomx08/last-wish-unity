using System;
using System.Collections.Generic;

namespace LastWish.Domain
{
    /// <summary>
    /// Combat rules of the floor-4 expansion: Ascuas at the end of the hero's turn, Piel Ardiente, Costra and Presión after a
    /// card, the Aprendiz that strengthens its Herrero's weapon, Festín de Fuego, Infierno and the last spark of an Ascuilla.
    /// Arma and Rescoldo live in <see cref="EnemyState"/>. With no floor-4 enemy in the fight every hook here is a no-op.
    /// </summary>
    public sealed partial class CombatState
    {
        private HashSet<string> playedIds = new HashSet<string>();

        /// <summary>Damage the hero's Ascuas dealt at the end of the last turn and the HP lost to it (block absorbs it).</summary>
        public Big EmbersBurned { get; private set; }
        public Big EmbersLost { get; private set; }

        /// <summary>Whether playing this card now would be a repetition for Costra.</summary>
        public bool RepeatedThisTurn(CardDefinition card) => card != null && playedIds.Contains(card.Id);

        /// <summary>After a card (enemies still alive): weapons worn, rebirths, Costra, Presión and Piel Ardiente.</summary>
        private void AfterCardFloor4(PlayResult result, CardDefinition card, (Big hp, int hits)[] snapshot)
        {
            var repeated = !playedIds.Add(card.Id);
            for (var i = 0; i < enemies.Count; i++)
            {
                var enemy = enemies[i];
                if (enemy.WeaponWorn > 0) result.WeaponWorn[enemy.Id] = enemy.WeaponWorn;
                if (enemy.Rebirths > 0) result.Reborn.Add(enemy.Id);
                enemy.WeaponWorn = 0;
                if (!enemy.Alive) { enemy.Rebirths = 0; continue; }
                var crust = enemy.Statuses[StatusKind.Crust];
                if (repeated && crust > 0) { enemy.GainBlock(crust); result.CrustGains[enemy.Id] = crust; }
                if (i >= snapshot.Length) continue;   // it arrived with this card
                var bled = enemy.Hp < snapshot[i].hp || enemy.Rebirths > 0;
                enemy.Rebirths = 0;
                if (bled && enemy.Statuses[StatusKind.Pressure] > 0)
                { enemy.Statuses.Tick(StatusKind.Pressure); result.PressureLost.Add(enemy.Id); }
                var molten = enemy.Statuses[StatusKind.Molten];
                if (molten <= 0 || Defeat || !bled && enemy.DamagingHits <= snapshot[i].hits) continue;
                if (!BlocksDebuff(StatusKind.Embers, molten, enemy)) { HeroStatuses.Add(StatusKind.Embers, molten); result.EmbersGained = Saturate(result.EmbersGained + molten); }
            }
        }

        /// <summary>Ascuas: at the end of the hero's turn they deal their stacks (block absorbs it, not an attack) and halve.</summary>
        private void BurnEmbers()
        {
            EmbersBurned = EmbersLost = 0;
            var embers = HeroStatuses[StatusKind.Embers];
            if (embers > 0)
            {
                EmbersBurned = embers;
                EmbersLost = HitHeroDirect(embers, true);
                HeroStatuses.Set(StatusKind.Embers, embers / 2);
            }
            HeroStatuses.EmbersSettled = true;   // from here until the next turn the enemies see the halved Ascuas
        }

        private void StartTurnFloor4() { enemiesAct = false; playedIds.Clear(); HeroStatuses.EmbersSettled = false; }

        /// <summary>End of an enemy's turn: an Aprendiz that acted strengthens the weapon its Herrero is forging.</summary>
        private void AfterActFloor4(EnemyState enemy, EnemyAction action)
        {
            if (!enemy.Alive || action.Stunned || enemy.Definition.Ai != "aprendiz" || string.IsNullOrEmpty(enemy.SummonerId)) return;
            foreach (var smith in enemies)
                if (smith.Id == enemy.SummonerId && smith.Alive && smith.Statuses[StatusKind.Weapon] > 0)
                { smith.Statuses.Add(StatusKind.Weapon, 1); action.Armed = smith.Id; break; }
        }

        /// <summary>Festín de Fuego and Infierno.</summary>
        private void AfterEffectsFloor4(EnemyState enemy, IntentExtras x, EnemyAction action)
        {
            var embers = HeroStatuses[StatusKind.Embers];
            if (x.HealPerEmber > 0 && embers > 0) action.Healed += enemy.Heal(Saturate(x.HealPerEmber * embers));
            if (x.DoubleEmbers && embers > 0 && !BlocksDebuff(StatusKind.Embers, embers, enemy))
            { HeroStatuses.Add(StatusKind.Embers, embers); action.Debuffs.Add(new StatusAmount(StatusKind.Embers, embers)); }
        }

        /// <summary>The last spark of an Ascuilla.</summary>
        private void OnDeathFloor4(EnemyState dead, EnemyDeathEvent ev)
        {
            if (dead.Definition.Ai != "ascuilla" || Defeat || BlocksDebuff(StatusKind.Embers, Floor4Rules.LastSpark, dead)) return;
            HeroStatuses.Add(StatusKind.Embers, Floor4Rules.LastSpark); ev.EmbersLeft = Floor4Rules.LastSpark;
        }
    }
}
