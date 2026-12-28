using System;
using System.Linq;

namespace LastWish.Domain
{
    /// <summary>
    /// Combat rules of the variety enemies: Pabilo at the end of its turn, the gold of La Mano Ladrona, Estática at the end of the hero's
    /// turn, Vudú and Veto after a card, the snowball that comes apart and the cannonade that is half of the hero's life. Vidrio Templado
    /// lives in <see cref="EnemyState.LoseHp"/>. The statuses work on whoever carries them (<see cref="EnemyTraits"/>).
    /// With none of them in the fight every hook here is a no-op.
    /// </summary>
    public sealed partial class CombatState
    {
        /// <summary>Block the hero has gained since the card began (Vudú).</summary>
        private Big blockGained;
        /// <summary>Attacks and skills played this turn (El Grimorio forbids the ones she plays most).</summary>
        private int attacksThisTurn, skillsThisTurn;

        /// <summary>Damage Estática dealt at the end of the last turn, the HP lost to it and the mana that was left.</summary>
        public Big StaticDealt { get; private set; }
        public Big StaticLost { get; private set; }
        public Big StaticMana { get; private set; }

        /// <summary>What El Grimorio would forbid if it acted now: the type played most this turn (attacks on a tie).</summary>
        public StatusKind MostPlayed => skillsThisTurn > attacksThisTurn ? StatusKind.BanSkills : StatusKind.BanAttacks;

        /// <summary>After a card (enemies still alive): Vudú, Veto and the snowballs that came apart.</summary>
        private void AfterCardVariety(PlayResult result, CardDefinition card)
        {
            if (card.IsAttack) attacksThisTurn++; else if (card.Kind == CardKind.Skill) skillsThisTurn++;
            foreach (var enemy in enemies)
            {
                if (!enemy.Alive || enemy.Fresh) continue;
                var doll = enemy.Statuses[StatusKind.Voodoo];
                if (doll > 0 && blockGained > 0) { var copied = Num.Max(1, blockGained * doll / 100); enemy.GainBlock(copied); result.VoodooGains[enemy.Id] = copied; }
                var veto = card.IsAttack ? enemy.Statuses[StatusKind.BanAttacks] : card.Kind == CardKind.Skill ? enemy.Statuses[StatusKind.BanSkills] : 0;
                if (veto > 0) { enemy.Statuses.Add(StatusKind.Strength, veto); enemy.RageStrength += veto; result.BanGains[enemy.Id] = veto; }   // spent with its next action, like Cólera
                if (VarietyRules.BallComesApart(enemy)) { enemy.Statuses.Remove(StatusKind.Avalanche); result.BallsBroken.Add(enemy.Id); }
            }
            blockGained = 0;
        }

        /// <summary>Estática: at the end of the hero's turn it deals its stacks for each mana left (block absorbs it, not an attack) and goes.</summary>
        private void DischargeStatic()
        {
            enemiesAct = true; StaticDealt = StaticLost = StaticMana = 0; attacksCounted = attacksThisTurn; cardsCounted = cardsPlayed; heldCounted = hand.Count; skillsCounted = skillsThisTurn; attacksThisTurn = skillsThisTurn = 0;
            var charge = HeroStatuses[StatusKind.Static]; if (charge <= 0) return;
            HeroStatuses.Remove(StatusKind.Static);
            StaticMana = Num.Max(0, Mana); if (StaticMana <= 0 || Defeat) return;
            StaticDealt = Saturate(charge * StaticMana); StaticLost = HitHeroDirect(StaticDealt, true);
        }
        /// <summary>The turn that has just ended, for the enemies that act now.</summary>
        private int attacksCounted, skillsCounted;

        /// <summary>After its usual effects: gold for the thief, the veto of the book.</summary>
        private void AfterEffectsVariety(EnemyState enemy, IntentExtras x, EnemyAction action)
        {
            if (x.StealGold > 0)
            {
                var hits = 0; foreach (var lost in action.Hits) if (lost > 0) hits++;
                var taken = Num.Min(Gold, x.StealGold * hits);
                if (taken > 0 && purse != null && purse.Spend(taken)) { enemy.Statuses.Add(StatusKind.Loot, taken); action.GoldStolen = taken; EffectVersion++; }
            }
            if (x.Forbid > 0 && enemy.Alive)
            {
                var now = attacksThisTurn + skillsThisTurn > 0; var skills = now ? skillsThisTurn > attacksThisTurn : skillsCounted > attacksCounted;   // it may act in the middle of her turn (Verdugo Impaciente)
                enemy.Statuses.Set(StatusKind.BanAttacks, skills ? 0 : x.Forbid); enemy.Statuses.Set(StatusKind.BanSkills, skills ? x.Forbid : 0);
                action.Forbidden = skills ? StatusKind.BanSkills : StatusKind.BanAttacks;
            }
        }

        /// <summary>Bomba de Humo: it leaves, and the gold with it. Nobody is paid for it.</summary>
        private void Flee(EnemyState enemy, EnemyAction action)
        {
            enemy.Fled = true; enemy.PaysGold = false; enemy.Statuses.Remove(StatusKind.Grudge); enemy.Statuses.Remove(StatusKind.Cinder); enemy.Fall(); action.Exploded = action.Fled = true;
        }

        /// <summary>End of an enemy's turn: the needle in its own heart (it never kills it), and its wick burns a part of its life and gives it
        /// Strength (it can go out by itself). True if anything of that happened.</summary>
        private bool AfterActVariety(EnemyState enemy, IntentExtras x, EnemyAction action)
        {
            if (!enemy.Alive) return false;
            var moved = AfterActHorde(enemy, action);
            if (x.SelfHarm > 0 && !action.Stunned) action.SelfHarm = enemy.LoseHp(Num.Min(x.SelfHarm, enemy.Hp - 1));
            var wick = enemy.Statuses[StatusKind.Wick]; if (wick <= 0) return moved || action.SelfHarm > 0;
            action.WickBurned = enemy.LoseHp(Num.Max(1, enemy.MaxHp * VarietyRules.WickPercent / 100));
            if (enemy.Alive) { enemy.Statuses.Add(StatusKind.Strength, wick); action.WickStrength = wick; }
            return true;
        }

        /// <summary>A thief that fell: every coin goes back to the purse.</summary>
        private void OnDeathVariety(EnemyState dead, EnemyDeathEvent ev)
        {
            var loot = dead.Statuses[StatusKind.Loot]; if (loot <= 0) return;
            dead.Statuses.Remove(StatusKind.Loot); if (dead.Fled) return;
            var paid = GoldPaid; GainGold(loot); GoldPaid = paid; ev.GoldReturned = loot;   // hers already: it is not a gain of this fight
        }

        /// <summary>La Bombarda aims at the life the hero has now: its intent follows it after every card and right before it fires.</summary>
        private void AimAtLife()
        {
            foreach (var enemy in enemies)
            {
                var intent = enemy.Intent; if (!enemy.Alive || intent == null || intent.Extras.LifePercent <= 0) continue;
                var value = Num.Max(EnemyCatalog.Scale(9, enemy.Floor), Hp * intent.Extras.LifePercent / 100);
                if (value != intent.Value) enemy.Intent = intent.WithValue(value);
            }
            AimHorde();
        }
    }
}
