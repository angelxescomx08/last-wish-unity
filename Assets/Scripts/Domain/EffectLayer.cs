using System;
using System.Numerics;

namespace LastWish.Domain
{
    public enum CardKind { Auto, Attack, Skill, Power, Status }
    public enum EffectCondition { Always, Combo, Singular, Void, Spoil, Reaction, Fury, Endure }
    public sealed class EffectLayer
    {
        public EffectCondition Condition { get; }
        public BigInteger Damage { get; }
        public int Block { get; }
        public int Draw { get; }
        public int Mana { get; }
        public ElementKind? Element { get; }
        public int Stacks { get; }
        public bool AllEnemies { get; }
        public System.Collections.ObjectModel.ReadOnlyCollection<CardCommand> Commands { get; }
        public System.Collections.ObjectModel.ReadOnlyCollection<CardCommand> TurnCommands { get; }
        public string Text { get; }
        public EffectLayer(EffectCondition condition, BigInteger damage, int block = 0, int draw = 0, int mana = 0,
            ElementKind? element = null, int stacks = 0, bool allEnemies = false, CardCommand[] commands = null, CardCommand[] turnCommands = null, string text = "")
        {
            if (!Enum.IsDefined(typeof(EffectCondition), condition) || damage < 0 || block < 0 || draw < 0 || mana < 0 || stacks < 0)
                throw new ArgumentOutOfRangeException();
            if (element.HasValue && !Enum.IsDefined(typeof(ElementKind), element.Value)) throw new ArgumentOutOfRangeException(nameof(element));
            Commands = Array.AsReadOnly(commands == null ? Array.Empty<CardCommand>() : (CardCommand[])commands.Clone());
            TurnCommands = Array.AsReadOnly(turnCommands == null ? Array.Empty<CardCommand>() : (CardCommand[])turnCommands.Clone());
            Text = text ?? "";
            Condition = condition; Damage = damage; Block = block; Draw = draw; Mana = mana; Element = element; Stacks = stacks; AllEnemies = allEnemies;
        }
        internal EffectLayer WithExtraDamage(BigInteger extra) => new EffectLayer(Condition, Damage + extra, Block, Draw, Mana, Element, Stacks, AllEnemies,
            System.Linq.Enumerable.ToArray(Commands), System.Linq.Enumerable.ToArray(TurnCommands), Text);
        /// <summary>Every number of the layer at <paramref name="percent"/> of what it is (Números Locos).</summary>
        internal EffectLayer Scaled(int percent)
        {
            int N(int n) => CardDefinition.ScaleNumber(n, percent);
            CardCommand[] All(System.Collections.Generic.IEnumerable<CardCommand> list) => System.Linq.Enumerable.ToArray(System.Linq.Enumerable.Select(list,
                c => StrategyContent.HasNumber(c.Kind) ? new CardCommand(c.Kind, N(c.Amount), c.Times) : c));
            return new EffectLayer(Condition, CardDefinition.ScaleNumber(Damage, percent), N(Block), N(Draw), N(Mana), Element, N(Stacks), AllEnemies, All(Commands), All(TurnCommands), Text);
        }
        public EffectLayer UpgradeBase(int extraDraw) => new EffectLayer(Condition,
            Damage > 0 ? Damage + BigInteger.Max(3, Damage / 3) : Damage,
            Block > 0 ? (int)Math.Min(int.MaxValue, (long)Block + Math.Max(3, Block / 3)) : 0,
            (int)Math.Min(int.MaxValue, (long)Draw + extraDraw), Mana, Element, Stacks, AllEnemies, System.Linq.Enumerable.ToArray(Commands), System.Linq.Enumerable.ToArray(TurnCommands), Text);
    }
    public sealed partial class CombatState
    {
        private readonly bool singularDeck;
        private int discardsThisTurn;
        public int HpLostThisTurn { get; private set; }
        public int EffectVersion { get; private set; }
        private uint ActiveConditions(CardDefinition card, int? target = null)
        {
            var aimed = target ?? SelectedEnemy;
            var mask = 1u;
            if (cardsPlayed > 0 || comboAlways || Turn == 1 && HasRelic("crimson_ribbon")) mask |= 1u << (int)EffectCondition.Combo;
            if (singularDeck) mask |= 1u << (int)EffectCondition.Singular;
            if (CardCost(card) > 0 && Mana == CardCost(card) || InTheRed(card)) mask |= 1u << (int)EffectCondition.Void;
            if (discardsThisTurn > 0) mask |= 1u << (int)EffectCondition.Spoil;
            if (HpLostThisTurn > 0 || hitLastEnemyTurn && HasRelic("blood_rune")) mask |= 1u << (int)EffectCondition.Fury;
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
        private void ResolveNumeric(CardDefinition card, int target, uint mask, int damageBonus = 0)
        {
            BigInteger damage = 0; long block = 0, mana = 0, draws = 0;
            foreach (var effect in card.Effects)
            {
                if (!Active(effect, mask)) continue;
                damage += effect.Damage; block = Math.Min(int.MaxValue, block + effect.Block);
                mana = Math.Min(int.MaxValue, mana + effect.Mana); draws = Math.Min(10, draws + effect.Draw);
            }
            DamageFromCard(target, damage, damageBonus);
            GainCardBlock(block);
            if (mana > 0) GainMana(mana);
            foreach (var effect in card.Effects)
            {
                if (!Active(effect, mask) || !effect.Element.HasValue || effect.Stacks == 0) continue;
                if (effect.AllEnemies) for (var i = 0; i < enemies.Count; i++) ApplyElement(i, effect.Element.Value, CardStacks(card, effect.Element.Value, effect.Stacks));
                else ApplyElement(target, effect.Element.Value, CardStacks(card, effect.Element.Value, effect.Stacks));
            }
            foreach (var effect in card.Effects) if (Active(effect, mask)) ExecuteCommands(effect.Commands, target);
            var totalDraws = (int)Math.Min(10, draws + pendingDraws); pendingDraws = 0; DrawCards(totalDraws);
        }
        private void DamageFromCard(int target, BigInteger damage, int damageBonus = 0)
        {
            LastHit = 0;
            if (damage <= 0 || !enemies[target].Alive) return;
            damage += Hero.AttackBonus + (BigInteger)Strength + damageBonus + MainRelicDamage(target);
            if (HeroStatuses[StatusKind.Weak] > 0) damage = damage * 3 / 4;
            if (enemies[target].Statuses[StatusKind.Vulnerable] > 0) damage = damage * 3 / 2;
            LastHit = enemies[target].Damage(PainfulDamage(damage));
        }
        private void GainCardBlock(long amount)
        {
            if (amount <= 0) return;
            amount += Hero.Dexterity + bonusDexterity + MainRelicBlock();
            if (HeroStatuses[StatusKind.Frail] > 0) amount = amount * 3 / 4;
            AddBlock(amount);
        }
        public CardDefinition DiscardRandom()
        {
            if (hand.Count == 0) return null;
            return DiscardAt(random.Next(hand.Count));
        }
        public long PreviewBlock(CardDefinition card)
        {
            var block = (long)card.Block + (cardsPlayed > 0 ? card.ComboBlock : 0);
            if (card.Effects != null)
            {
                block = 0; var mask = ActiveConditions(card);
                foreach (var effect in card.Effects) if (Active(effect, mask)) block = Math.Min(int.MaxValue, block + effect.Block);
            }
            if (block <= 0) return 0;
            block += Hero.Dexterity + bonusDexterity;
            if (HeroStatuses[StatusKind.Frail] > 0) block = block * 3 / 4;
            return block;
        }
        public BigInteger PreviewDamage(CardDefinition card)
        {
            var mask = ActiveConditions(card); var damage = card.Damage.Value;
            if (card.Effects != null)
            { damage = 0; foreach (var effect in card.Effects) if (Active(effect, mask)) damage += effect.Damage; }
            if (damage <= 0) return 0;
            damage += Hero.AttackBonus + (BigInteger)Strength + GoldDamage(card) + PositionDamage(card, hand.IndexOf(card)) + (card.IsAttack ? CharmDamage() : 0);
            if (HeroStatuses[StatusKind.Weak] > 0) damage = damage * 3 / 4;
            if (Target.Statuses[StatusKind.Vulnerable] > 0) damage = damage * 3 / 2;
            if (painLessons > 0 && attacksPlayed == 0 && card.IsAttack && damage < painHit) damage = painHit;
            return damage + Target.Statuses[StatusKind.Earth] + Target.Statuses[StatusKind.Marked];
        }
    }
}
