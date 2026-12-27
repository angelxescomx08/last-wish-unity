using System;
using System.Collections.Generic;

namespace LastWish.Domain
{
    /// <summary>When a rule of <see cref="LegendContent"/> wakes up. Appended only: saved cards keep these numbers.</summary>
    public enum When
    {
        FightStart, Purse, TurnStart, TurnEnd, Card, Attack, Skill, PowerCard, Free, Dear, Combo, Kill, Pain, Hurt, Blocked, Burn, Discard, Shuffle, Reaction, Freeze, Dagger, Crit, Empty, Shield, Heal, Date,
        Wound, Junk, Weapon, Gold, Forged, Fury, GoldenCard,
        /// <summary>After the new hand is drawn.</summary>
        Hand
    }
    /// <summary>What a rule or a card of <see cref="LegendContent"/> does. Appended only.</summary>
    public enum Deed
    {
        /// <summary>More damage for the blow of this very card / more block for this very card.</summary>
        More, MoreBlock,
        /// <summary>The blow of this very card at this percentage (200: double).</summary>
        Force,
        /// <summary>Blows with everything her Ataques carry: one, one on each enemy, or as many as the count says.</summary>
        Blow, BlowAll, Strikes,
        /// <summary>Plain damage: an enemy at random, everybody.</summary>
        Hit, Area,
        Block, Strength, Dexterity, Luck, Power, Multi, MultiTimes, Heal, Mana, MaxMana, Draw, Gold, Poison, PoisonAll, Fire, Water, Earth, Air, AnyElement, Soldiers, Charge, Daggers, Weak, Vulnerable, Mark,
        LoseHp, StrengthTimes, BlockTimes, ChargeTimes, PoisonTimes, Wounds, Encore, FreeNext, CopyThis, CopyLeft, MaxHp, AdvanceDates, Smith, NextMana, NextDraw, NextMulti, AttacksTwice, Weapon, Raise, Captains, ElementTimes, DexterityTimes, Daze, Owe
    }
    /// <summary>What an amount is multiplied by. Appended only.</summary>
    public enum Per
    {
        One, Event, Hand, Deck, Relics, Gold, Missing, MaxHp, Burnt, Strength, Dexterity, Block, Mana, MaxMana, Turn, Enemies, Powers, Discard, Draw, Played, PlayedFight, Attacks, AttacksFight, Soldiers, Charge, Wounds, Luck,
        Weapons, Elements, Evils, Poison, LostFight, Copies, Golden, Rarest, Debt, Multi
    }
    /// <summary>What must be true. Appended only.</summary>
    public enum If { Always, SmallDeck, BigDeck, EmptyHand, LastCard, LowLife, FullLife, NoBlock, NoAttack, NoCards, Broke, FromTurn, OnTurn, OneEnemy, Many, NoMana, NothingLeft, AfterSkill, AfterPain, Healthy, Rich, Frozen, Elemental, OddTurn }

    /// <summary>One line of a relic or of a power: when, what, how much, for each what, every how many times and how many a turn at most.</summary>
    public sealed class LegendRule
    {
        public When When { get; }
        public Deed Deed { get; }
        public int Amount { get; }
        public Per Per { get; }
        /// <summary>«Por cada N».</summary>
        public int Step { get; }
        public int Every { get; }
        /// <summary>Times it can act in a turn, and in a fight (0: no limit).</summary>
        public int Most { get; }
        public int MostFight { get; }
        public If If { get; }
        public int Value { get; }
        public LegendRule(When when, Deed deed, int amount = 1, Per per = Per.One, int step = 1, int every = 1, int most = 0, int fight = 0, If only = If.Always, int value = 0)
        { When = when; Deed = deed; Amount = amount; Per = per; Step = Math.Max(1, step); Every = Math.Max(1, every); Most = most; MostFight = fight; If = only; Value = value; }

        /// <summary>What a card does, folded into the one number a <see cref="CardCommand"/> has free: a saved card must find it again.</summary>
        public static int Fold(Deed deed, Per per, int step, If only, int value) => 1 + ((int)deed | (int)per << 6 | Math.Min(255, step) << 12 | (int)only << 20 | Math.Min(63, value) << 25);
        public static (Deed deed, Per per, int step, If only, int value) Unfold(int folded)
        { var f = folded - 1; return ((Deed)(f & 63), (Per)(f >> 6 & 63), Math.Max(1, f >> 12 & 255), (If)(f >> 20 & 31), f >> 25 & 63); }

        /// <summary>Its amount is a share (200: double) and not a size: what triples the numbers of a card leaves it alone, and an upgrade adds to it.</summary>
        public static bool IsShare(Deed deed) => deed == Deed.Force || deed == Deed.MultiTimes || deed == Deed.StrengthTimes || deed == Deed.BlockTimes || deed == Deed.ChargeTimes || deed == Deed.PoisonTimes || deed == Deed.ElementTimes || deed == Deed.DexterityTimes;
        /// <summary>Its amount is a count of cards, casts or turns: an upgrade adds one, and what triples numbers leaves it alone.</summary>
        public static bool IsCount(Deed deed) => deed == Deed.Draw || deed == Deed.Encore || deed == Deed.FreeNext || deed == Deed.CopyThis || deed == Deed.CopyLeft || deed == Deed.NextDraw || deed == Deed.AttacksTwice || deed == Deed.AdvanceDates
            || deed == Deed.Weapon || deed == Deed.Raise || deed == Deed.Smith || deed == Deed.Mana || deed == Deed.MaxMana || deed == Deed.NextMana || deed == Deed.Captains || deed == Deed.Daze;
        /// <summary>It is a price, never an improvement.</summary>
        public static bool IsPrice(Deed deed) => deed == Deed.LoseHp || deed == Deed.Wounds || deed == Deed.Owe;
    }

    /// <summary>A set of relics of one kind: with three of them she becomes something else (user, 2026-12-27: «busca también transformaciones. Por ejemplo, podría haber alguna de Guppy o algo así»).</summary>
    public sealed class RelicFamily
    {
        public const int Needs = 3;
        public string Id { get; }
        /// <summary>«Gato»: what its relics are; <see cref="Form"/>: what she becomes, and what that does.</summary>
        public string Name { get; }
        public string Form { get; }
        public string Text { get; }
        public IReadOnlyList<string> Tags { get; }
        public RelicFamily(string id, string name, string form, string text, params string[] tags) { Id = id; Name = name; Form = form; Text = text; Tags = Array.AsReadOnly(tags); }
    }
}
