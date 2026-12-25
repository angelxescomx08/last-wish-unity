using System;
using System.Collections.Generic;
using System.Linq;
using LastWish.Domain;

namespace LastWish.Presentation
{
    /// <summary>
    /// What grows is seen growing (user, 2026-12-24: «que los efectos que se vayan mejorando se vea visualmente que van mejorando como la lluvia de
    /// cuchillos»). Every blow, shield, heal and status is compared with what its card says when it is new (or with the first time it did it in this
    /// fight) and that ratio, its might, goes to <see cref="CombatFx"/>: more blades, bigger, golden and then burning; more cuts; a quake at the end.
    /// Might 0: as printed. Each point is twice as strong; from <see cref="CombatFx.TopMight"/> on it does not look any stronger.
    /// </summary>
    public sealed partial class CombatScene
    {
        private readonly Dictionary<string, Big> firstTime = new Dictionary<string, Big>();
        private readonly Dictionary<string, float> grown = new Dictionary<string, float>();

        /// <summary>How many times <paramref name="now"/> doubles <paramref name="first"/> (0–<see cref="CombatFx.TopMight"/>).</summary>
        public static float Might(Big now, Big first)
        {
            if (now <= first || first <= 0) return 0f;
            var doubles = (now.Log10() - first.Log10()) / Math.Log10(2);
            return double.IsNaN(doubles) ? 0f : (float)Math.Min(CombatFx.TopMight, doubles);
        }

        /// <summary>The might of <paramref name="now"/> for something that did <paramref name="printed"/> when new (0: whatever it did the first time in
        /// this fight, at least <paramref name="least"/>).</summary>
        private float MightOf(string what, Big now, Big printed = default, int least = 1)
        {
            if (now <= 0) return 0f;
            if (!firstTime.TryGetValue(what, out var first)) firstTime[what] = first = now;
            return Might(now, Num.Max(least, printed > 0 ? printed : first));
        }

        /// <summary>The might of what a blow or a power threw: it never looks weaker because the enemy had little life left.</summary>
        private float MightOfThrow(string source, Big now, bool killed)
        {
            var might = MightOf("throw:" + source, now, source == CombatState.DaggerId ? HiddenDaggerDamage : 0, 3); grown.TryGetValue(source, out var before);
            if (killed) might = Math.Max(might, before);
            Grows(source, might); return might;
        }

        /// <summary>The badge of a power shows how much it has grown.</summary>
        private void Grows(string source, float might)
        {
            grown[source] = might;
            foreach (var p in state.InPlay) if (CardFusion.Leaves(p).Any(l => l.Id == source)) powerBar.Grow(p.Id, might);
        }

        private const int HiddenDaggerDamage = 6;

        /// <summary>The card as it is new: what its growth is measured against.</summary>
        private static CardDefinition Printed(CardDefinition card) => originals.TryGetValue(card.Id, out var made) ? made : originals[card.Id] = RunContent.Cards.FirstOrDefault(c => c.Id == card.Id);
        private static readonly Dictionary<string, CardDefinition> originals = new Dictionary<string, CardDefinition>();

        /// <summary>The might of a card's blow: what it took, or what its face says when the enemy had less life than that.</summary>
        private float MightOfBlow(CardDefinition card, uint ready, Big face, Big taken)
        {
            var made = card.IsFusion ? null : Printed(card);
            return MightOf("card:" + card.Id, Num.Max(face, taken), made != null ? WithHero(CardTotals.Damage(made, ready), state.Hero.AttackBonus, born.AttackBonus) : 0, 4);
        }

        private float MightOfBlock(CardDefinition card, uint ready, Big gained)
        {
            var made = card == null || card.IsFusion ? null : Printed(card);
            return MightOf("block:" + card?.Id, gained, made != null ? WithHero(CardTotals.Block(made, ready), state.Hero.Dexterity, born.Dexterity) : 0, 4);
        }

        /// <summary>The hero as she starts a run: the Ataque and the Destreza she is born with are not growth.</summary>
        private HeroDefinition born => HeroDefinition.OriginalFor(state.Hero.Kind);
        private static Big WithHero(Big printed, Big now, Big atFirst) => printed <= 0 ? 0 : printed + Num.Min(now, atFirst);
    }
}
