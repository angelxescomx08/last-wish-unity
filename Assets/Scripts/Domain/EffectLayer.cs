using System;

namespace LastWish.Domain
{
    public enum CardKind { Auto, Attack, Skill, Power, Status }
    public enum EffectCondition { Always, Combo, Singular, Void, Spoil, Reaction, Fury, Endure }
    public sealed class EffectLayer
    {
        public EffectCondition Condition { get; }
        public Big Damage { get; }
        public Big Block { get; }
        public int Draw { get; }
        public Big Mana { get; }
        public ElementKind? Element { get; }
        public Big Stacks { get; }
        public bool AllEnemies { get; }
        public System.Collections.ObjectModel.ReadOnlyCollection<CardCommand> Commands { get; }
        public System.Collections.ObjectModel.ReadOnlyCollection<CardCommand> TurnCommands { get; }
        public string Text { get; }
        public EffectLayer(EffectCondition condition, Big damage, Big block = default, int draw = 0, Big mana = default,
            ElementKind? element = null, Big stacks = default, bool allEnemies = false, CardCommand[] commands = null, CardCommand[] turnCommands = null, string text = "")
        {
            if (!Enum.IsDefined(typeof(EffectCondition), condition) || damage < 0 || block < 0 || draw < 0 || mana < 0 || stacks < 0)
                throw new ArgumentOutOfRangeException();
            if (element.HasValue && !Enum.IsDefined(typeof(ElementKind), element.Value)) throw new ArgumentOutOfRangeException(nameof(element));
            Commands = Array.AsReadOnly(commands == null ? Array.Empty<CardCommand>() : (CardCommand[])commands.Clone());
            TurnCommands = Array.AsReadOnly(turnCommands == null ? Array.Empty<CardCommand>() : (CardCommand[])turnCommands.Clone());
            Text = text ?? "";
            Condition = condition; Damage = damage; Block = block; Draw = draw; Mana = mana; Element = element; Stacks = stacks; AllEnemies = allEnemies;
        }
        internal EffectLayer WithExtraDamage(Big extra) => new EffectLayer(Condition, Damage + extra, Block, Draw, Mana, Element, Stacks, AllEnemies,
            System.Linq.Enumerable.ToArray(Commands), System.Linq.Enumerable.ToArray(TurnCommands), Text);
        internal EffectLayer WithExtraBlock(Big extra) => new EffectLayer(Condition, Damage, Block + extra, Draw, Mana, Element, Stacks, AllEnemies,
            System.Linq.Enumerable.ToArray(Commands), System.Linq.Enumerable.ToArray(TurnCommands), Text);
        /// <summary>Every number of the layer at <paramref name="percent"/> of what it is (Números Locos).</summary>
        internal EffectLayer Scaled(Big percent)
        {
            Big N(Big n) => CardDefinition.ScaleNumber(n, percent);
            CardCommand[] All(System.Collections.Generic.IEnumerable<CardCommand> list) => System.Linq.Enumerable.ToArray(System.Linq.Enumerable.Select(list,
                c => StrategyContent.HasNumber(c) ? new CardCommand(c.Kind, N(c.Amount), c.Times) : c));
            return new EffectLayer(Condition, CardDefinition.ScaleNumber(Damage, percent), N(Block), N(Draw).Count(1000), N(Mana), Element, N(Stacks), AllEnemies, All(Commands), All(TurnCommands), Text);
        }
        public EffectLayer UpgradeBase(int extraDraw) => new EffectLayer(Condition,
            Damage > 0 ? Damage + Num.Max(3, Damage / 3) : Damage,
            Block > 0 ? (Block + Num.Max(3, Block / 3)) : 0,
            (Draw + extraDraw), Mana, Element, Stacks, AllEnemies, System.Linq.Enumerable.ToArray(Commands), System.Linq.Enumerable.ToArray(TurnCommands), Text);
    }
    public sealed partial class CombatState
    {
        private readonly bool singularDeck;
        private int discardsThisTurn;
        public Big HpLostThisTurn { get; private set; }
        public int EffectVersion { get; private set; }
        private uint ActiveConditions(CardDefinition card, int? target = null)
        {
            var aimed = target ?? SelectedEnemy;
            var mask = 1u;
            if (cardsPlayed > 0 || comboAlways || Turn <= 1 + RelicPower("crimson_ribbon") && HasRelic("crimson_ribbon")) mask |= 1u << (int)EffectCondition.Combo;
            if (singularDeck) mask |= 1u << (int)EffectCondition.Singular;
            if (CardCost(card) > 0 && Mana == CardCost(card) || InTheRed(card)) mask |= 1u << (int)EffectCondition.Void;
            if (discardsThisTurn > 0) mask |= 1u << (int)EffectCondition.Spoil;
            if (HpLostThisTurn > 0 || HasRelic("blood_rune")) mask |= 1u << (int)EffectCondition.Fury;
            if (Block > 0) mask |= 1u << (int)EffectCondition.Endure;
            if (card.Effects != null)
                foreach (var effect in card.Effects)
                {
                    if (!effect.Element.HasValue || effect.Stacks == 0) continue;
                    for (var i = 0; i < enemies.Count; i++)
                    {
                        if (!enemies[i].Alive || (!effect.AllEnemies && i != aimed)) continue;
                        for (var element = 0; element < 4; element++)
                            if (element != (int)effect.Element.Value && enemies[i].Statuses[(StatusKind)((int)StatusKind.Fire + element)] > 0)
                                mask |= 1u << (int)EffectCondition.Reaction;
                    }
                }
            if (SwingReacts(card, aimed)) mask |= 1u << (int)EffectCondition.Reaction;   // Vaivén always picks an element that reacts
            return mask;
        }
        private static bool Active(EffectLayer effect, uint mask) => (mask & 1u << (int)effect.Condition) != 0;
        private void ResolveNumeric(CardDefinition card, int target, uint mask, Big damageBonus = default)
        {
            Big damage = 0, block = 0, mana = 0; var draws = 0;
            foreach (var effect in card.Effects)
            {
                if (!Active(effect, mask)) continue;
                damage += effect.Damage; block += effect.Block;
                mana += effect.Mana; draws = Num.Min(10, draws + effect.Draw);
            }
            DamageFromCard(target, damage, damageBonus); SpreadBlow(target, damage, damageBonus);
            GainCardBlock(block);
            if (mana > 0) GainMana(mana);
            foreach (var effect in card.Effects)
            {
                if (!Active(effect, mask) || !effect.Element.HasValue || effect.Stacks == 0) continue;
                if (effect.AllEnemies) for (var i = 0; i < enemies.Count; i++) ApplyElement(i, effect.Element.Value, CardStacks(card, effect.Element.Value, effect.Stacks));
                else ApplyElement(target, effect.Element.Value, CardStacks(card, effect.Element.Value, effect.Stacks));
            }
            foreach (var effect in card.Effects) if (Active(effect, mask)) ExecuteCommands(effect.Commands, target);
            var totalDraws = (int)Math.Min(HandMaxSize, (long)draws + pendingDraws); pendingDraws = 0; DrawCards(totalDraws);
        }
        private void DamageFromCard(int target, Big damage, Big damageBonus = default)
        {
            LastHit = 0;
            if (damage <= 0 || !enemies[target].Alive) return;
            damage += Hero.AttackBonus + Strength + damageBonus + MainRelicDamage(target);
            if (HeroStatuses[StatusKind.Weak] > 0) damage = damage * 3 / 4;
            damage = enemies[target].Expose(damage, 1);
            enemies[target].Open = resolvingCard != null && resolvingCard.IsAttack && HasRelic("breach_spear");
            var soy = resolvingCard != null && resolvingCard.IsAttack ? RelicPower(LegendContent.Soy) : 0; damage = PainfulDamage(damage);
            if (soy <= 0) LastHit = enemies[target].Damage(damage); else for (int k = 0, blows = LegendContent.SoyBlows * Num.Min(4, soy); k < blows && enemies[target].Alive; k++) LastHit += enemies[target].Damage(Num.Max(1, damage / LegendContent.SoyShare));   // Leche de Soja
            enemies[target].Open = false; Buzz(LastHit);
        }
        private void GainCardBlock(Big amount)
        {
            if (amount <= 0) return;
            amount += Hero.Dexterity + bonusDexterity + MainRelicBlock();
            if (HeroStatuses[StatusKind.Frail] > 0) amount = amount * 3 / 4;
            AddBlock(Shielding(amount));
        }
        public CardDefinition DiscardRandom()
        {
            if (hand.Count == 0) return null;
            return DiscardAt(random.Next(hand.Count));
        }
        public Big PreviewBlock(CardDefinition card)
        {
            var block = card.Block + (cardsPlayed > 0 ? card.ComboBlock : 0);
            if (card.Effects != null)
            {
                block = 0; var mask = ActiveConditions(card);
                foreach (var effect in card.Effects) if (Active(effect, mask)) block += effect.Block;
            }
            if (block <= 0) return 0;
            block += Hero.Dexterity + bonusDexterity + Strength * RelicPower("champion_belt") + Shown(card, () => LegendBlock(card));
            if (HeroStatuses[StatusKind.Frail] > 0) block = block * 3 / 4;
            return Multiplied(block, BlockForceOf(card));
        }
        public Big PreviewDamage(CardDefinition card)
        {
            var mask = ActiveConditions(card); var damage = card.Damage.Value;
            if (card.Effects != null)
            { damage = 0; foreach (var effect in card.Effects) if (Active(effect, mask)) damage += effect.Damage; }
            if (damage <= 0) return 0;
            damage += Hero.AttackBonus + Strength + GoldDamage(card) + PositionDamage(card, hand.IndexOf(card)) + (card.IsAttack ? CharmDamage() : 0) + Shown(card, () => LegendDamage(card, SelectedEnemy));
            if (HeroStatuses[StatusKind.Weak] > 0) damage = damage * 3 / 4;
            if (Target.Statuses[StatusKind.Vulnerable] > 0) damage = damage * 3 / 2;
            if (painLessons > 0 && attacksPlayed == 0 && card.IsAttack && damage < painHit) damage = painHit;
            return Multiplied(damage + Target.Statuses[StatusKind.Earth] + Target.Statuses[StatusKind.Marked], ForceOf(card));
        }
    }
}
