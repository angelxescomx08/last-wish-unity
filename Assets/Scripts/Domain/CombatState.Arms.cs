using System;
using System.Collections.Generic;
using System.Linq;

namespace LastWish.Domain
{
    /// <summary>La Guerrera's strategies of <see cref="StrategyContent"/>: the equipped Armas, the Heridas as fuel, the Carga she keeps for
    /// later and the Soldados that strike and fall for her.</summary>
    public sealed partial class CombatState
    {
        private List<CardDefinition> equipped = new List<CardDefinition>();
        private HashSet<CardDefinition> everEquipped = new HashSet<CardDefinition>();
        private int mistresses, pendingWounds, scarPride, heldArms, breaths, queens;
        private Big usefulPain, charge, soldiers;

        // ------------------------------------------------------------------ what the screen reads
        /// <summary>The Armas she carries now, the oldest first.</summary>
        public IReadOnlyList<CardDefinition> Equipped => equipped.AsReadOnly();
        /// <summary>What stays at her side: the active powers and the equipped Armas (the badges of the screen).</summary>
        public IReadOnlyList<CardDefinition> InPlay => equipped.Count == 0 ? powers.AsReadOnly() : powers.Concat(equipped).ToList().AsReadOnly();
        public Big ChargeNow => charge;
        public Big Soldiers => soldiers;
        /// <summary>Soldados that follow her to the next fight (La Última Reina).</summary>
        public Big SoldiersThatStay => queens > 0 ? soldiers + BreakerContent.CaptainSoldiers * (captains + BreakerContent.GeneralCaptains * generals) : 0;
        /// <summary>The Heridas can be played (Dolor Útil).</summary>
        public bool WoundsPlayable => usefulPain > 0;
        /// <summary>Heridas in the draw pile, the hand and the discard (El Martirio).</summary>
        public int WoundCount => hand.Concat(draw).Concat(discard).Count(c => c.Id == StrategyContent.Wound);
        /// <summary>Her next Ataque this turn will be kept as Carga.</summary>
        public bool HoldsNextAttack => heldArms > 0;

        /// <summary>The Soldados of the last fight.</summary>
        public void CarrySoldiers(Big count) => AddSoldiers(count);

        private bool ExecuteArms(CardCommand command, EnemyState enemy, int target)
        {
            var n = command.Amount;
            switch (command.Kind)
            {
                case CommandKind.Equip: if (resolvingCard != null && !equipped.Contains(resolvingCard)) { if (!TakeFromPiles(resolvingCard)) fleeting.Add(resolvingCard); Equip(resolvingCard); } return true;
                case CommandKind.ArmsMistress:
                    mistresses++;
                    foreach (var weapon in everEquipped.Where(w => !equipped.Contains(w)).ToArray()) if (TakeFromPiles(weapon)) equipped.Add(weapon);
                    for (var i = 0; i < n.Count(8); i++) Equip(StrategyContent.NewWeapon(random.Next(StrategyContent.WeaponCount)));
                    Tell("arms_mistress", null, equipped.Count); return true;
                case CommandKind.Wound: for (var i = 0; i < n.Count(100); i++) discard.Add(Making(StatusCard(StrategyContent.Wound), "discard")); Tell("wound", null, n); return true;
                case CommandKind.SwallowPain: pendingWounds = Few((long)pendingWounds + n.Count(1000)); return true;   // they enter after the draw (FlushWounds)
                case CommandKind.StitchWounds: StitchWounds(n); return true;
                case CommandKind.ScarPride: scarPride = Few((long)scarPride + n.Count(1000)); return true;
                case CommandKind.UsefulPain: usefulPain = Saturate(usefulPain + n); return true;
                case CommandKind.Martyrdom: var pain = n * WoundCount; for (var i = 0; i < enemies.Count; i++) HeroHit(i, pain); return true;
                case CommandKind.HoldArm: heldArms++; HeroStatuses.Set(StatusKind.HeldArm, heldArms); return true;
                case CommandKind.Charge: GainCharge(n); return true;
                case CommandKind.ReleaseCharge: if (charge > 0) { Tell("release", enemy, charge * 2); SpendCharge(); } return true;
                case CommandKind.HoldBreath: breaths++; return true;
                case CommandKind.Judgment: GainCharge(charge); Tell("judgment", null, charge); RawArea(charge); return true;
                case CommandKind.Soldiers: AddSoldiers(n); return true;
                case CommandKind.ShieldWall: GainEffectBlock(n * soldiers); return true;
                case CommandKind.SoldiersCharge:
                    var charging = soldiers.Count(StrategyContent.SoldiersApart); List<SideBlow> charged = null;
                    void Charge(Big many) { var foe = enemies[target]; var (hp, opened) = (foe.Hp, foe.OpenedInAll); HeroHit(target, n, many); Went(ref charged, foe, many, hp, opened); }
                    for (var i = 0; i < charging; i++)
                    {
                        if (enemies.All(e => !e.Alive)) break;
                        if (!enemies[target].Alive) { EnsureTarget(); target = SelectedEnemy; }
                        Charge(1);
                    }
                    if (soldiers > charging && Aim(ref target)) Charge(soldiers - charging);
                    TellRanks(charged); Tell("soldiers_charge", null, soldiers); return true;
                case CommandKind.LastQueen: queens++; return true;
                default: return false;
            }
        }

        // ------------------------------------------------------------------ El Arsenal
        /// <summary>What an equipped Arma is worth (a golden one counts twice; two of the same add up).</summary>
        /// <summary>The number of an Arma in all its copies (the Hacha's damage, the Mangual's blows): an upgraded one has a better one.</summary>
        private Big ArmWorth(string id) { Big sum = 0; foreach (var w in equipped) if (w.Id == id) sum += StrategyContent.ArmNumber(w) * w.CastCount; return sum; }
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
            Tell("equip", null, 0, weapon.Name); EffectVersion++; Wake(When.Weapon);
            return dropped;
        }

        /// <summary>HP and block of every enemy before an attack resolves (null: nothing follows her attacks).</summary>
        private Big[] BeforeAttack(CardDefinition card) => !card.IsAttack || !AttackFollowUps ? null : enemies.Select(e => e.Alive ? e.Hp + e.Block : -1).ToArray();

        /// <summary>What the Bestia and the Armas add to an attack that just resolved.</summary>
        private void FollowUps(int target, Big[] before)
        {
            if (before == null || enemies.All(e => !e.Alive) && ArmPower(StrategyContent.Scythe) == 0) return;
            Big Dealt(int i) => i < 0 || i >= before.Length || before[i] < 0 ? 0 : Num.Max(0, before[i] - enemies[i].Hp - enemies[i].Block) + (enemies[i].Alive ? 0 : Num.Max(0, enemies[i].Overkill));
            var dealt = Dealt(target);
            if (beast >= StrategyContent.BeastWakes && dealt > 0 && Aim(ref target)) Throw(enemies[target], (dealt + 1) / 2, "m_la_bestia");
            foreach (var mace in equipped.Where(w => w.Id == StrategyContent.Mace).ToArray()) for (var k = 0; k < mace.CastCount && Aim(ref target); k++) HeroHit(target, StrategyContent.ArmNumber(mace));
            if (dealt > 0)
                for (var k = 0; k < ArmPower(StrategyContent.Spear); k++)
                {
                    var others = enemies.Where((e, i) => e.Alive && i != target).ToArray();
                    if (others.Length > 0) Throw(others[random.Next(others.Length)], (dealt + StrategyContent.SpearShare - 1) / StrategyContent.SpearShare, StrategyContent.Spear);
                }
            var reaps = ArmPower(StrategyContent.Scythe);
            if (reaps <= 0) return;
            for (var again = true; again;)   // what one death leaves over may kill the next
            {
                again = false;
                for (var i = 0; i < before.Length; i++)
                {
                    if (before[i] < 0 || enemies[i].Alive) continue;
                    before[i] = -1; again = true; pendingDraws = Few(pendingDraws + reaps); Tell("reap", enemies[i], Num.Max(0, enemies[i].Overkill));
                    if (enemies[i].Overkill <= 0) continue;
                    var alive = enemies.Where(e => e.Alive).ToArray();
                    if (alive.Length > 0) Throw(alive[random.Next(alive.Length)], enemies[i].Overkill * reaps, StrategyContent.Scythe);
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

        /// <summary>Nudillos de Plomo: Strength twice more on the first attack of the turn.</summary>
        private Big LeadKnuckles(CardDefinition card = null) =>
            attacksPlayed == 0 && (card ?? resolvingCard) is CardDefinition c && c.IsAttack && HasRelic("lead_knuckles") ? Saturate(Strength * RelicPower("lead_knuckles", 2)) : 0;

        // ------------------------------------------------------------------ El Martirio
        private void StitchWounds(Big block)
        {
            var closed = 0;
            for (var i = hand.Count - 1; i >= 0; i--) if (hand[i].Id == StrategyContent.Wound) { exhausted.Add(hand[i]); hand.RemoveAt(i); closed++; }
            if (closed == 0) return;
            GainEffectBlock(block * closed); pendingDraws = Few(pendingDraws + closed); Tell("stitches", null, closed); EffectVersion++;
        }

        /// <summary>Tragarse el Dolor: the Heridas enter the draw pile once the card has drawn.</summary>
        private void FlushWounds()
        {
            if (pendingWounds <= 0) return;
            Tell("wound", null, pendingWounds);
            for (; pendingWounds > 0; pendingWounds--) draw.Insert(random.Next(draw.Count + 1), Making(StatusCard(StrategyContent.Wound), "draw"));
        }

        /// <summary>A Herida was drawn: the pride of her scars and a bead of the rosary.</summary>
        private void NoteWoundDrawn()
        {
            Wake(When.Wound);
            if (scarPride > 0) { GainStrength(scarPride); Tell("scar_pride", null, scarPride); }
            if (!HasRelic("thorn_rosary")) return;
            pendingDraws = Few(pendingDraws + RelicPower("thorn_rosary"));
        }

        /// <summary>Daga del Juramento: every enemy pays three times what her own cards took from her.</summary>
        private void OathDagger(Big lost)
        {
            if (!HasRelic("oath_dagger")) return;
            foreach (var enemy in enemies.Where(e => e.Alive && !e.Sheltered).ToArray()) Tell("oath_dagger", enemy, enemy.LoseHp(Saturate(lost * 5 * RelicPower("oath_dagger"))));
        }

        // ------------------------------------------------------------------ La Carga
        private void GainCharge(Big amount)
        {
            amount = Doubled(Everything(amount)); if (amount <= 0) return;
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
            Big most = 0;
            foreach (var enemy in enemies) { most = Num.Max(most, enemy.Held); enemy.Holding = false; enemy.Held = 0; }
            GainCharge(most);
        }

        private void HoldBreath()
        {
            if (breaths <= 0 || charge <= 0 || enemies.Any(e => e.Struck)) return;
            var grown = charge; for (var k = 0; k < breaths; k++) grown *= 2;
            var gain = grown - charge; charge += gain; HeroStatuses.Set(StatusKind.Charge, charge); Tell("breath", null, gain);
        }

        // ------------------------------------------------------------------ La Legión
        private void AddSoldiers(Big count)
        {
            count = Everything(count); if (count <= 0) return;
            soldiers = soldiers + count; HeroStatuses.Set(StatusKind.Soldiers, soldiers); Tell("soldiers", null, count);
        }

        /// <summary>What a Soldado hits for at the end of the turn (with La Última Reina, with her Strength too).</summary>
        public Big SoldierBlow => StrategyContent.SoldierDamage + (queens > 0 ? Strength : 0);
        private void SoldiersStrike()
        {
            if (soldiers <= 0 || enemies.All(e => !e.Alive)) return;
            Big total = 0; var each = soldiers.Count(StrategyContent.SoldiersApart); List<SideBlow> ranks = null;
            void Strike(EnemyState foe, Big many) { var (hp, opened) = (foe.Hp, foe.OpenedInAll); total += foe.Damage(many * SoldierBlow); Went(ref ranks, foe, many, hp, opened); }
            for (var i = 0; i < each; i++)
            {
                var alive = enemies.Where(e => e.Alive).ToArray(); if (alive.Length == 0) break;
                Strike(alive[random.Next(alive.Length)], 1);
            }
            foreach (var share in InRanks(soldiers - each)) Strike(share.enemy, share.soldiers);
            TellRanks(ranks); Tell("soldiers_strike", null, total);
        }

        /// <summary>A crowd no longer strikes one by one: the living enemies share it.</summary>
        private IEnumerable<(EnemyState enemy, Big soldiers)> InRanks(Big crowd)
        {
            var alive = enemies.Where(e => e.Alive).ToArray();
            if (crowd <= 0 || alive.Length == 0) yield break;
            for (var i = 0; i < alive.Length; i++) yield return (alive[i], i == 0 ? crowd - crowd / alive.Length * (alive.Length - 1) : crowd / alive.Length);
        }

        /// <summary>A blow got through the block: a Soldado steps in, stops part of it and falls.</summary>
        private Big SoldierStops(Big damage)
        {
            if (soldiers <= 0 || damage <= 0) return damage;
            soldiers--; HeroStatuses.Set(StatusKind.Soldiers, soldiers); Tell("soldier_falls", null, Num.Min(damage, StrategyContent.SoldierBlock));
            GainStrength(RelicPower("roll_of_fallen", 2));
            return Num.Max(0, damage - StrategyContent.SoldierBlock);
        }

        /// <summary>La Última Reina: the fallen rise at her side.</summary>
        private void RaiseFallen(EnemyState enemy)
        {
            if (queens <= 0) return;
            Tell("queen", enemy); AddSoldiers(queens);
        }
    }
}
