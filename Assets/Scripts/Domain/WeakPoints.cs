using System.Collections.Generic;

namespace LastWish.Domain
{
    /// <summary>Why a blow does more to an enemy than it does by itself.</summary>
    public enum WeakPoint { Vulnerable, Brittle, IceAge, Glass, Earth, Marked }

    /// <summary>Something that makes every blow of the hero hurt an enemy more: a percentage of it or some points more.</summary>
    public readonly struct Weakness
    {
        public readonly WeakPoint Kind; public readonly int Percent; public readonly Big Flat;
        public Weakness(WeakPoint kind, int percent, Big flat) { Kind = kind; Percent = percent; Flat = flat; }
    }

    /// <summary>What an enemy suffers of more (user, 2026-12-25: «que cuando le vayas a infligir más daño a un enemigo por algún efecto como vulnerable se te marque de alguna
    /// forma […] es información útil para el jugador para planear sus turnos»). The rules add it up as the blows land, so what the screen says is what they do.</summary>
    public sealed partial class EnemyState
    {
        private Big[] opened; private Big exposed;
        /// <summary>Damage each weak point has added to the blows it has taken in this fight; a copy of the enemy starts from nothing.</summary>
        public Big Opened(WeakPoint kind) => opened == null ? 0 : opened[(int)kind];
        public Big OpenedInAll { get { Big sum = 0; if (opened != null) foreach (var n in opened) sum += n; return sum; } }
        private void Note(WeakPoint kind, Big extra) { if (extra <= 0) return; opened = opened ?? new Big[6]; opened[(int)kind] += extra; }

        /// <summary>A blow of the hero on a Vulnerable enemy does half as much again; <paramref name="times"/>: that many equal ones come at once.</summary>
        internal Big Expose(Big damage, Big times)
        {
            if (Statuses[StatusKind.Vulnerable] <= 0) return damage;
            var raised = damage * 3 / 2; exposed = (raised - damage) * times; return raised;
        }

        /// <summary>What a blow becomes when it touches it: with everything that makes it weaker, and without what its Amparo stops (its block comes later).</summary>
        private Big Touch(Big amount, bool note, Big force)
        {
            Big marked = Statuses[StatusKind.Marked], earth = Statuses[StatusKind.Earth]; amount += marked + earth; if (note) { Note(WeakPoint.Marked, marked); Note(WeakPoint.Earth, earth); }
            if (GlassHits > 0) { if (note) Note(WeakPoint.Glass, amount * GlassHits); amount *= 1 + GlassHits; }   // Corazón de Cristal
            if (!sharing && force != BreakerContent.One) amount = amount * force / BreakerContent.One;   // the Multi and the Críticos of the Ataque
            if (Statuses[StatusKind.Frozen] <= 0) return amount;
            if (Brittle > 0) { if (note) Note(WeakPoint.Brittle, amount * Brittle); amount += amount * Brittle; }   // Cristal de Escarcha
            if (IceAge && (Definition.Boss || Definition.Elite)) { if (note) Note(WeakPoint.IceAge, amount); amount *= 2; }   // Era Glacial
            return amount;
        }

        /// <summary>What a blow of the hero that does <paramref name="damage"/> by itself would do to it now, before its block.</summary>
        internal Big BlowOf(Big damage) => BlowOf(damage, Force, 0);
        internal Big BlowOf(Big damage, Big force, Big least)
        {
            if (damage <= 0 || Sheltered || Statuses[StatusKind.Parry] > 0 || Statuses[StatusKind.Buried] > 0) return 0;
            if (Statuses[StatusKind.Vulnerable] > 0) damage = damage * 3 / 2;
            return Num.Min(HordeRules.Soften(this, Big.Positive(Num.Max(Touch(damage, false, force), least) - Statuses[StatusKind.Ward])), Block + HordeRules.OneLife(this, MaxHp));
        }

        /// <summary>What makes every blow hurt it more now; <paramref name="shown"/>: the statuses on the screen, when they are not the ones it has yet.</summary>
        public List<Weakness> Weaknesses(StatusSet shown = null)
        {
            var list = new List<Weakness>(); if (!Alive || Sheltered) return list; var s = shown ?? Statuses;
            if (s[StatusKind.Vulnerable] > 0) list.Add(new Weakness(WeakPoint.Vulnerable, 50, 0));
            if (s[StatusKind.Frozen] > 0 && Brittle > 0) list.Add(new Weakness(WeakPoint.Brittle, 100 * Brittle, 0)); if (s[StatusKind.Frozen] > 0 && IceAge && (Definition.Boss || Definition.Elite)) list.Add(new Weakness(WeakPoint.IceAge, 100, 0));
            if (s[StatusKind.Earth] > 0) list.Add(new Weakness(WeakPoint.Earth, 0, s[StatusKind.Earth])); if (s[StatusKind.Marked] > 0) list.Add(new Weakness(WeakPoint.Marked, 0, s[StatusKind.Marked]));
            return list;
        }
    }

    public sealed partial class CombatState
    {
        /// <summary>What one blow of a card of the hand would do to an enemy now, before its block: the number the card shows while it points at it (0: it does not strike).</summary>
        public Big BlowAgainst(CardDefinition card, int target)
        {
            if (card == null || target < 0 || target >= enemies.Count || !enemies[target].Alive) return 0;
            var savedCard = resolvingCard; var savedMask = resolvingMask; var mask = ActiveConditions(card, target); resolvingCard = card; resolvingMask = mask;
            try
            {
                Big damage = card.Damage.Value; if (card.Effects != null) { damage = 0; foreach (var effect in card.Effects) if (Active(effect, mask)) damage += effect.Damage; }
                if (damage <= 0) return 0;
                damage += PainfulBonus(card, Hero.AttackBonus + Strength + nextDamage + MainRelicDamage(target) + GoldDamage(card) + PositionDamage(card, hand.IndexOf(card)));
                if (HeroStatuses[StatusKind.Weak] > 0) damage = damage * 3 / 4; return enemies[target].BlowOf(damage, ForceOf(card), card.IsAttack ? RecordFloor : 0);
            }
            finally { resolvingCard = savedCard; resolvingMask = savedMask; }
        }

        /// <summary>How many lots have been drawn in this fight: a preview that draws some may not be what will happen.</summary>
        public int LotsDrawn => random.Drawn;
        /// <summary>A copy for previews whose lots are others: what does not change between two of them does not depend on luck.</summary>
        public CombatState CloneWithLots(int seed) { var copy = Clone(); copy.random = new SeededRandom(seed); return copy; }
    }
}
