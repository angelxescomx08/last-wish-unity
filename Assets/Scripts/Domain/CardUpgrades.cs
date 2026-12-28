using System.Collections.Generic;

namespace LastWish.Domain
{
    /// <summary>
    /// What an upgrade does to the numbers inside a card (user, 2026-12-26: «he notado que nada más suben ciertas cosas, ¿no? El maná y tal, pero que también puedan subir números
    /// internos […] que en lugar de ser 2 de fuego hagan 3 […] y así con todas»). Besides its damage, its block, its cost or its cards, an upgraded card has better: the element it
    /// applies, what its condition adds (Combo, Furia, Vacío…) and the number of its rule. A price (life lost, Heridas) never goes up. The words of each upgrade are in
    /// Data/upgrades.json, and <c>UpgradeTests</c> checks that they say these numbers.
    /// </summary>
    public static class CardUpgrades
    {
        /// <summary>Numbers that go up by a third, and at least by this.</summary>
        private static readonly Dictionary<CommandKind, int> Grows = new Dictionary<CommandKind, int> {
            [CommandKind.Strike] = 3, [CommandKind.Area] = 3, [CommandKind.RawArea] = 3, [CommandKind.MageArea] = 3, [CommandKind.RawHit] = 3, [CommandKind.RandomHit] = 3, [CommandKind.ArcaneLink] = 3,
            [CommandKind.DoubleStrength] = 3, [CommandKind.Rage] = 3, [CommandKind.Thirteen] = 3, [CommandKind.DateMeteor] = 3, [CommandKind.IceBite] = 3, [CommandKind.SwapWeapon] = 3, [CommandKind.UsefulPain] = 3,
            [CommandKind.Heal] = 2, [CommandKind.Luck] = 5, [CommandKind.Poison] = 2, [CommandKind.ShatterArmor] = 2, [CommandKind.StealStrength] = 2, [CommandKind.FifthElement] = 2, [CommandKind.Interest] = 2, [CommandKind.RedNumbers] = 2,
            [CommandKind.StitchWounds] = 2, [CommandKind.Charge] = 2, [CommandKind.Twins] = 2, [CommandKind.Bribe] = 2, [CommandKind.Feast] = 2,
            [CommandKind.Strength] = 1, [CommandKind.HeavyArm] = 1, [CommandKind.HealArea] = 1, [CommandKind.HideDaggers] = 1, [CommandKind.DrawBlades] = 1, [CommandKind.ElementSwing] = 1, [CommandKind.LifeShare] = 1,
            [CommandKind.Execution] = 1, [CommandKind.FamiliarAct] = 1, [CommandKind.LeftHand] = 1, [CommandKind.CurseDeck] = 1, [CommandKind.EternalPlague] = 1, [CommandKind.Convergence] = 1, [CommandKind.FireHeart] = 1,
            [CommandKind.DateMana] = 1, [CommandKind.EternalBlizzard] = 1, [CommandKind.ManaOver] = 1, [CommandKind.Shatter] = 1, [CommandKind.ScarPride] = 1, [CommandKind.ShieldWall] = 1, [CommandKind.Soldiers] = 1,
            [CommandKind.ArmsMistress] = 1, [CommandKind.PocketGold] = 1, [CommandKind.DateMulti] = 1, [CommandKind.PrintingPlate] = 1, [CommandKind.Knot] = 1,
            [CommandKind.SendCard] = 3, [CommandKind.Bounty] = 3, [CommandKind.Catapult] = 3, [CommandKind.Fair] = 3, [CommandKind.EightGates] = 1, [CommandKind.GoodNews] = 1, [CommandKind.Memorize] = 1, [CommandKind.Requiem] = 1, [CommandKind.FlipUntil] = 1, [CommandKind.RestNow] = 1,
            [CommandKind.Libero] = 1, [CommandKind.FromTheStart] = 1,
            [CommandKind.ManaBlock] = 2, [CommandKind.GraniteSkin] = 2, [CommandKind.PoisonAll] = 4, [CommandKind.BoilingBlood] = 1 };

        /// <summary>«Por cada N» and «si tienes N»: the fewer, the better.</summary>
        private static readonly Dictionary<CommandKind, int> Shrinks = new Dictionary<CommandKind, int> {
            [CommandKind.BlockToStrength] = 2, [CommandKind.Lever] = 1, [CommandKind.HoardBlock] = 1, [CommandKind.InfiniteLibrary] = 2, [CommandKind.AbsoluteZero] = 2, [CommandKind.Sprint] = 1, [CommandKind.BloodDebt] = 4 };

        /// <summary>The commands that keep their number in their rule (their amount is 0): what it is once upgraded.</summary>
        private static readonly Dictionary<CommandKind, int> Hidden = new Dictionary<CommandKind, int> {
            [CommandKind.HandDamage] = 3, [CommandKind.TwoRandomHits] = 14, [CommandKind.Flurry] = 6, [CommandKind.LuckyCut] = 20, [CommandKind.WeakenAll] = 2, [CommandKind.ManaBlock] = 7, [CommandKind.DiscardBlock] = 3,
            [CommandKind.Counter] = 5, [CommandKind.GraniteSkin] = 6, [CommandKind.LivingArmor] = 3, [CommandKind.SecondSkin] = 7, [CommandKind.Poison] = 5, [CommandKind.DrawPileArea] = 3, [CommandKind.ManaPerEnemy] = 1,
            [CommandKind.DiscardAttackArea] = 16, [CommandKind.CheapHandHit] = 58, [CommandKind.PoisonAll] = 11, [CommandKind.NextDamage] = 9, [CommandKind.Dexterity] = 2, [CommandKind.Pickpocket] = 15,
            [CommandKind.PoisonBlade] = 4, [CommandKind.RollDice] = 1, [CommandKind.Mark] = 5, [CommandKind.FanFlames] = 4, [CommandKind.Catalyst] = 4, [CommandKind.BoilingBlood] = 2, [CommandKind.InnerFortress] = 6,
            [CommandKind.TurnBlades] = 10, [CommandKind.Scavenge] = 11, [CommandKind.DaggerMaster] = 2, [CommandKind.BoldFortune] = 7, [CommandKind.PerfectChain] = 3, [CommandKind.Assassin] = 45, [CommandKind.ThousandCuts] = 14,
            [CommandKind.Combustion] = 11, [CommandKind.CombustionAll] = 11, [CommandKind.Avalanche] = 11, [CommandKind.Archmage] = 4, [CommandKind.SteelSkin] = 14, [CommandKind.Berserker] = 3, [CommandKind.IronWill] = 3,
            [CommandKind.PoisonDouble] = 3, [CommandKind.Retaliation] = 4, [CommandKind.PlantBanner] = 30, [CommandKind.BareArmor] = 3, [CommandKind.Thirst] = 6, [CommandKind.CrazyNumbers] = 4, [CommandKind.AwaitDawn] = 4,
            [CommandKind.CardTower] = 3, [CommandKind.Bankruptcy] = 16, [CommandKind.TitanBeat] = 20, [CommandKind.PoisonPulse] = 2, [CommandKind.Beat] = 2, [CommandKind.DestinyDie] = 12 };

        /// <summary>What a power goes on doing with its number after it is played.</summary>
        private static readonly HashSet<CommandKind> Lasting = new HashSet<CommandKind> {
            CommandKind.GraniteSkin, CommandKind.SecondSkin, CommandKind.Dexterity, CommandKind.InnerFortress, CommandKind.Scavenge, CommandKind.DaggerMaster, CommandKind.PerfectChain, CommandKind.Assassin,
            CommandKind.Archmage, CommandKind.SteelSkin, CommandKind.Berserker, CommandKind.IronWill, CommandKind.BareArmor, CommandKind.Bankruptcy, CommandKind.TitanBeat, CommandKind.PoisonPulse, CommandKind.Beat,
            CommandKind.Thirteen, CommandKind.EternalBlizzard, CommandKind.RedNumbers, CommandKind.ScarPride, CommandKind.UsefulPain, CommandKind.InfiniteLibrary };

        private static Big Third(Big n, int least) => n + Num.Max(least, n / 3);

        /// <summary>The element a card applies, once upgraded: 2 → 3, 4 → 5.</summary>
        public static Big Element(Big stacks) => stacks > 0 ? Third(stacks, 1) : stacks;

        internal static CardCommand Better(CardCommand c)
        {
            if (c.Kind == CommandKind.Act || c.Kind == CommandKind.Vow) return LegendContent.Better(c);
            if (c.Kind == CommandKind.Credit) return new CardCommand(c.Kind, c.Amount, c.Times + 1);     // more mana for the same debt
            if (c.Kind == CommandKind.SharePain) return new CardCommand(c.Kind, c.Amount, c.Times + 1);    // the double, then the triple
            if (c.Kind == CommandKind.FlameCloak) return new CardCommand(c.Kind, c.Amount, c.Times + 1);   // more damage for the same burns
            if (c.Kind == CommandKind.Ink) return new CardCommand(c.Kind, StrategyContent.BetterInk(c.Amount.Count()), c.Times);
            if (c.Amount == 0) return Hidden.TryGetValue(c.Kind, out var hidden) ? new CardCommand(c.Kind, hidden, c.Times) : c;
            if (Grows.TryGetValue(c.Kind, out var least)) return new CardCommand(c.Kind, Third(c.Amount, least), c.Times);
            return Shrinks.TryGetValue(c.Kind, out var less) ? new CardCommand(c.Kind, Num.Max(1, c.Amount - less), c.Times) : c;
        }

        /// <summary>The layer once upgraded; <paramref name="first"/>: the one that always happens, whose damage and block grow as they always did.</summary>
        internal static EffectLayer Better(EffectLayer l, bool first, int extraDraw)
        {
            if (first) l = l.UpgradeBase(extraDraw);
            var always = l.Condition == EffectCondition.Always;
            return new EffectLayer(l.Condition, always || l.Damage <= 0 ? l.Damage : Third(l.Damage, 2), always || l.Block <= 0 ? l.Block : Third(l.Block, 2), l.Draw, l.Mana,
                l.Element, Element(l.Stacks), l.AllEnemies, All(l.Commands), All(l.TurnCommands), l.Text);
        }

        private static CardCommand[] All(IReadOnlyList<CardCommand> list)
        {
            var better = new CardCommand[list.Count]; for (var i = 0; i < better.Length; i++) better[i] = Better(list[i]); return better;
        }

        /// <summary>A card upgraded in a game saved before its inner numbers went up: they get what the upgrade gives now, so it does what it says. Any other card comes back as it is.</summary>
        public static CardDefinition Renew(CardDefinition saved)
        {
            if (!saved.Upgraded || saved.IsFusion || saved.Effects == null) return saved;
            var plain = RunContent.CardById(saved.Id); if (plain?.Effects == null || plain.Upgraded || plain.Effects.Count != saved.Effects.Count) return saved;
            var better = plain.Upgrade(); var layers = new EffectLayer[saved.Effects.Count]; var changed = false; if (better.Effects.Count != layers.Length) return saved;
            Big Raised(Big now, Big was, Big will) { if (now != was || was == will) return now; changed = true; return will; }
            CardCommand[] Raise(IReadOnlyList<CardCommand> now, IReadOnlyList<CardCommand> was, IReadOnlyList<CardCommand> will)
            {
                var list = new CardCommand[now.Count];
                for (var i = 0; i < list.Length; i++)
                {
                    list[i] = now[i]; if (now.Count != was.Count || now.Count != will.Count || now[i].Kind != was[i].Kind || now[i].Amount != was[i].Amount || now[i].Times != was[i].Times) continue;
                    if (will[i].Amount != was[i].Amount || will[i].Times != was[i].Times) { list[i] = will[i]; changed = true; }
                }
                return list;
            }
            for (var i = 0; i < layers.Length; i++)
            {
                EffectLayer l = saved.Effects[i], p = plain.Effects[i], b = better.Effects[i]; var always = l.Condition == EffectCondition.Always;
                if (l.Condition != p.Condition || l.Element != p.Element) return saved;
                layers[i] = new EffectLayer(l.Condition, always ? l.Damage : Raised(l.Damage, p.Damage, b.Damage), always ? l.Block : Raised(l.Block, p.Block, b.Block), l.Draw, l.Mana,
                    l.Element, Raised(l.Stacks, p.Stacks, b.Stacks), l.AllEnemies, Raise(l.Commands, p.Commands, b.Commands), Raise(l.TurnCommands, p.TurnCommands, b.TurnCommands), l.Text);
            }
            return changed ? saved.WithEffects(layers) : saved;
        }

        /// <summary>The power does something else once upgraded: its badge cannot be shared with the plain one.</summary>
        public static bool Apart(CardDefinition power)
        {
            if (power == null || !power.Upgraded || power.Effects == null) return false;
            if (power.Id == StrategyContent.Axe || power.Id == StrategyContent.Mace) return true;
            foreach (var layer in power.Effects)
            {
                foreach (var c in layer.Commands) if (Lasting.Contains(c.Kind)) return true;
                foreach (var c in layer.TurnCommands) if (Hidden.ContainsKey(c.Kind) || Grows.ContainsKey(c.Kind)) return true;
            }
            return false;
        }
    }
}
