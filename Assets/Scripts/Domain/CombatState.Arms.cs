using System;
using System.Collections.Generic;
using System.Linq;
using System.Numerics;

namespace LastWish.Domain
{
    /// <summary>La Guerrera's strategies of <see cref="StrategyContent"/>: the equipped Armas, the Heridas as fuel, the Carga she keeps for
    /// later and the Soldados that strike and fall for her.</summary>
    public sealed partial class CombatState
    {
        private List<CardDefinition> equipped = new List<CardDefinition>();
        private HashSet<CardDefinition> everEquipped = new HashSet<CardDefinition>();
        private int mistresses, pendingWounds, scarPride, usefulPain, heldArms, charge, breaths, soldiers, queens;
        private bool rosaryUsed;

        // ------------------------------------------------------------------ what the screen reads
        /// <summary>The Armas she carries now, the oldest first.</summary>
        public IReadOnlyList<CardDefinition> Equipped => equipped.AsReadOnly();
        /// <summary>What stays at her side: the active powers and the equipped Armas (the badges of the screen).</summary>
        public IReadOnlyList<CardDefinition> InPlay => equipped.Count == 0 ? powers.AsReadOnly() : powers.Concat(equipped).ToList().AsReadOnly();
        public int ChargeNow => charge;
        public int Soldiers => soldiers;
        /// <summary>Soldados that follow her to the next fight (La Última Reina).</summary>
        public int SoldiersThatStay => queens > 0 ? soldiers : 0;
        /// <summary>The Heridas can be played (Dolor Útil).</summary>
        public bool WoundsPlayable => usefulPain > 0;
        /// <summary>Heridas in the draw pile, the hand and the discard (El Martirio).</summary>
        public int WoundCount => hand.Concat(draw).Concat(discard).Count(c => c.Id == StrategyContent.Wound);
        /// <summary>Her next Ataque this turn will be kept as Carga.</summary>
        public bool HoldsNextAttack => heldArms > 0;

        /// <summary>The Soldados of the last fight.</summary>
        public void CarrySoldiers(int count) => AddSoldiers(count);

        private bool ExecuteArms(CardCommand command, EnemyState enemy, int target)
        {
            var n = command.Amount;
            switch (command.Kind)
            {
                case CommandKind.Equip: if (resolvingCard != null && !equipped.Contains(resolvingCard)) { if (!TakeFromPiles(resolvingCard)) fleeting.Add(resolvingCard); Equip(resolvingCard); } return true;
                case CommandKind.ArmsMistress:
                    mistresses++;
                    foreach (var weapon in everEquipped.Where(w => !equipped.Contains(w)).ToArray()) if (TakeFromPiles(weapon)) equipped.Add(weapon);
                    Tell("arms_mistress", null, equipped.Count); return true;
                case CommandKind.Wound: for (var i = 0; i < n; i++) discard.Add(StatusCard(StrategyContent.Wound)); Tell("wound", null, n); return true;
                case CommandKind.SwallowPain: pendingWounds = Saturate((long)pendingWounds + n); return true;   // they enter after the draw (FlushWounds)
                case CommandKind.StitchWounds: StitchWounds(n); return true;
                case CommandKind.ScarPride: scarPride++; return true;
                case CommandKind.UsefulPain: usefulPain = Saturate((long)usefulPain + n); return true;
                case CommandKind.Martyrdom: var pain = (long)n * WoundCount; for (var i = 0; i < enemies.Count; i++) HeroHit(i, pain); return true;
                case CommandKind.HoldArm: heldArms++; HeroStatuses.Set(StatusKind.HeldArm, heldArms); return true;
                case CommandKind.Charge: GainCharge(n); return true;
                case CommandKind.ReleaseCharge: if (charge > 0) { Tell("release", enemy, charge); charge = 0; HeroStatuses.Remove(StatusKind.Charge); } return true;
                case CommandKind.HoldBreath: breaths++; return true;
                case CommandKind.Judgment: Tell("judgment", null, charge); RawArea(charge); return true;
                case CommandKind.Soldiers: AddSoldiers(n); return true;
                case CommandKind.ShieldWall: GainEffectBlock((long)n * soldiers); return true;
                case CommandKind.SoldiersCharge:
                    for (var i = 0; i < soldiers; i++)
                    {
                        if (enemies.All(e => !e.Alive)) break;
                        if (!enemies[target].Alive) { EnsureTarget(); target = SelectedEnemy; }
                        HeroHit(target, n);
                    }
                    Tell("soldiers_charge", null, soldiers); return true;
                case CommandKind.LastQueen: queens++; return true;
                default: return false;
            }
        }

        // ------------------------------------------------------------------ El Arsenal
        /// <summary>What an equipped Arma is worth (a golden one counts twice; two of the same add up).</summary>
        private int ArmPower(string id) { var n = 0; foreach (var w in equipped) if (w.Id == id) n += w.CastCount; return n; }
        private bool AttackFollowUps => equipped.Count > 0 || beast >= StrategyContent.BeastWakes;

        private bool TakeFromPiles(CardDefinition card)
        {
            foreach (var pile in new[] { hand, discard, draw, exhausted }) { var at = pile.LastIndexOf(card); if (at >= 0) { pile.RemoveAt(at); return true; } }
            return false;
        }

        /// <summary>A new Arma in her hand; the ones that no longer fit go to the discard. Returns how many she dropped.</summary>
        private int Equip(CardDefinition weapon)
        {
            equipped.Add(weapon); everEquipped.Add(weapon); var dropped = 0;
            while (mistresses <= 0 && equipped.Count > 1 + RelicPower("twin_scabbard"))
            { var old = equipped[0]; equipped.RemoveAt(0); (fleeting.Contains(old) || borrowed.Remove(old) ? exhausted : discard).Add(Behind(old)); jokers.Remove(old); dropped++; }
            Tell("equip", null, 0, weapon.Name); EffectVersion++;
            return dropped;
        }

        /// <summary>HP and block of every enemy before an attack resolves (null: nothing follows her attacks).</summary>
        private long[] BeforeAttack(CardDefinition card) => !card.IsAttack || !AttackFollowUps ? null : enemies.Select(e => e.Alive ? (long)e.Hp + e.Block : -1).ToArray();

        /// <summary>What the Bestia and the Armas add to an attack that just resolved.</summary>
        private void FollowUps(int target, long[] before)
        {
            if (before == null || enemies.All(e => !e.Alive) && ArmPower(StrategyContent.Scythe) == 0) return;
            long Dealt(int i) => i < 0 || i >= before.Length || before[i] < 0 ? 0 : Math.Max(0, before[i] - enemies[i].Hp - enemies[i].Block) + (enemies[i].Alive ? 0 : Math.Max(0, enemies[i].Overkill));
            var dealt = Dealt(target);
            if (beast >= StrategyContent.BeastWakes && dealt > 0 && Aim(ref target)) enemies[target].Damage((dealt + 1) / 2);
            for (var k = 0; k < ArmPower(StrategyContent.Mace) && Aim(ref target); k++) HeroHit(target, StrategyContent.MaceDamage);
            if (dealt > 0)
                for (var k = 0; k < ArmPower(StrategyContent.Spear); k++)
                {
                    var others = enemies.Where((e, i) => e.Alive && i != target).ToArray();
                    if (others.Length > 0) others[random.Next(others.Length)].Damage((dealt + StrategyContent.SpearShare - 1) / StrategyContent.SpearShare);
                }
            var reaps = ArmPower(StrategyContent.Scythe);
            if (reaps <= 0) return;
            for (var again = true; again;)   // what one death leaves over may kill the next
            {
                again = false;
                for (var i = 0; i < before.Length; i++)
                {
                    if (before[i] < 0 || enemies[i].Alive) continue;
                    before[i] = -1; again = true; pendingDraws = Saturate((long)pendingDraws + reaps); Tell("reap", enemies[i], Math.Max(0, enemies[i].Overkill));
                    if (enemies[i].Overkill <= 0) continue;
                    var alive = enemies.Where(e => e.Alive).ToArray();
                    if (alive.Length > 0) alive[random.Next(alive.Length)].Damage((BigInteger)enemies[i].Overkill * reaps);
                }
            }
        }

        /// <summary>The target, or another living enemy when it fell. False: nobody is left.</summary>
        private bool Aim(ref int target)
        {
            if (enemies[target].Alive) return true;
            EnsureTarget(); target = SelectedEnemy;
            return enemies[target].Alive;
        }

        /// <summary>Nudillos de Plomo: Strength once more on the first attack of the turn.</summary>
        private int LeadKnuckles(CardDefinition card = null) =>
            attacksPlayed == 0 && (card ?? resolvingCard) is CardDefinition c && c.IsAttack && HasRelic("lead_knuckles") ? Saturate((long)Strength * RelicPower("lead_knuckles")) : 0;

        // ------------------------------------------------------------------ El Martirio
        private void StitchWounds(int block)
        {
            var closed = 0;
            for (var i = hand.Count - 1; i >= 0; i--) if (hand[i].Id == StrategyContent.Wound) { exhausted.Add(hand[i]); hand.RemoveAt(i); closed++; }
            if (closed == 0) return;
            GainEffectBlock((long)block * closed); pendingDraws = Saturate((long)pendingDraws + closed); Tell("stitches", null, closed); EffectVersion++;
        }

        /// <summary>Tragarse el Dolor: the Heridas enter the draw pile once the card has drawn.</summary>
        private void FlushWounds()
        {
            if (pendingWounds <= 0) return;
            Tell("wound", null, pendingWounds);
            for (; pendingWounds > 0; pendingWounds--) draw.Insert(random.Next(draw.Count + 1), StatusCard(StrategyContent.Wound));
        }

        /// <summary>A Herida was drawn: the pride of her scars and the first bead of the rosary.</summary>
        private void NoteWoundDrawn()
        {
            if (scarPride > 0) { GainStrength(scarPride); Tell("scar_pride", null, scarPride); }
            if (rosaryUsed || !HasRelic("thorn_rosary")) return;
            rosaryUsed = true; pendingDraws = Saturate((long)pendingDraws + RelicPower("thorn_rosary"));
        }

        /// <summary>Daga del Juramento: the enemy with the most life pays three times what her own cards took from her.</summary>
        private void OathDagger(int lost)
        {
            if (oathUsed || !HasRelic("oath_dagger")) return;
            var enemy = enemies.Where(e => e.Alive && !e.Sheltered).OrderByDescending(e => e.Hp).FirstOrDefault();
            if (enemy == null) return;
            oathUsed = true; Tell("oath_dagger", enemy, enemy.LoseHp(Saturate((long)lost * 3 * RelicPower("oath_dagger"))));
        }

        // ------------------------------------------------------------------ La Carga
        private void GainCharge(long amount)
        {
            if (amount <= 0) return;
            charge = Saturate(charge + amount); HeroStatuses.Set(StatusKind.Charge, charge); Tell("charge", null, Saturate(amount));
        }

        /// <summary>Contener el Brazo: from now on the blows of this attack add up instead of landing.</summary>
        private bool HoldBlows(CardDefinition card)
        {
            if (heldArms <= 0 || !card.IsAttack) return false;
            heldArms--; HeroStatuses.Set(StatusKind.HeldArm, heldArms);
            foreach (var enemy in enemies) { enemy.Holding = true; enemy.Held = 0; }
            return true;
        }

        /// <summary>The attack is over: the most any single enemy would have taken is Carga.</summary>
        private void KeepBlows()
        {
            BigInteger most = 0;
            foreach (var enemy in enemies) { most = BigInteger.Max(most, enemy.Held); enemy.Holding = false; enemy.Held = 0; }
            GainCharge((long)BigInteger.Min(int.MaxValue, most));
        }

        private void HoldBreath()
        {
            if (breaths <= 0 || charge <= 0 || enemies.Any(e => e.Struck)) return;
            long grown = charge; for (var k = 0; k < Math.Min(64, breaths) && grown < int.MaxValue; k++) grown += (grown + 1) / 2;
            var gain = Saturate(grown) - charge; charge += gain; HeroStatuses.Set(StatusKind.Charge, charge); Tell("breath", null, gain);
        }

        // ------------------------------------------------------------------ La Legión
        private void AddSoldiers(int count)
        {
            if (count <= 0) return;
            soldiers = (int)Math.Min(StrategyContent.MaxSoldiers, (long)soldiers + count); HeroStatuses.Set(StatusKind.Soldiers, soldiers); Tell("soldiers", null, count);
        }

        private void SoldiersStrike()
        {
            if (soldiers <= 0 || enemies.All(e => !e.Alive)) return;
            var total = 0L;
            for (var i = 0; i < soldiers; i++)
            {
                var alive = enemies.Where(e => e.Alive).ToArray(); if (alive.Length == 0) break;
                total += alive[random.Next(alive.Length)].Damage(StrategyContent.SoldierDamage);
            }
            Tell("soldiers_strike", null, Saturate(total));
        }

        /// <summary>A blow got through the block: a Soldado steps in, stops part of it and falls.</summary>
        private int SoldierStops(int damage)
        {
            if (soldiers <= 0 || damage <= 0) return damage;
            soldiers--; HeroStatuses.Set(StatusKind.Soldiers, soldiers); Tell("soldier_falls", null, Math.Min(damage, StrategyContent.SoldierBlock));
            GainStrength(RelicPower("roll_of_fallen"));
            return Math.Max(0, damage - StrategyContent.SoldierBlock);
        }

        /// <summary>La Última Reina: the fallen rise at her side.</summary>
        private void RaiseFallen(EnemyState enemy)
        {
            if (queens <= 0) return;
            Tell("queen", enemy); AddSoldiers(queens);
        }
    }
}
