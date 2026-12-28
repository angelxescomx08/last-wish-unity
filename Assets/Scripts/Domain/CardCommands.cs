using System;
using System.Collections.Generic;
using System.Linq;

namespace LastWish.Domain
{
    public enum CommandKind
    {
        LoseHp, Heal, Strength, Mana, Lifesteal, Strike, Area, HealArea, ShieldBash,
        Retaliation, LivingArmor, DoubleBlock, Transfusion, Execution, BoilingBlood,
        InnerFortress, SecondSkin, SteelSkin, Berserker, IronWill, RetainBlock,
        FanFlames, Combustion, CombustionAll, FireHeart, RawArea, RawHit, Avalanche,
        GraniteSkin, HurricaneEye, Catalyst, Archmage, Convergence, WeakenAll,
        HandDamage, ManaBlock, DiscardBlock, Poison, DrawPileArea, ManaPerEnemy,
        DiscardAttackArea, CheapHandHit, PoisonAll, RefundKill, NextDiscount,
        FirstDiscount, NextDamage, ComboAlways, Dexterity, DrawTypes, TurnBlades,
        BreakGuard, Flurry, EmptyPockets, SleightOfHand, Mark, DiscardRandom, RandomHit, TwoRandomHits,
        HideDaggers, LuckyCut, Decoy, Counter, Pickpocket, PoisonBlade, RollDice, Scavenge,
        DaggerMaster, TwinShadow, BoldFortune, NothingToLose, PerfectChain, Assassin, ThousandCuts, MageArea,
        // Unity cards (SynergyContent)
        ReturnToHand, ElementSwing, PoisonDouble, Contagion, DrawBlades, Bribe, Gild,
        // Unity cards with one-of-a-kind effects (UniqueContent; the rules are in CombatState.Unique)
        Taunt, EyeForEye, ShatterArmor, Duel, BloodDebt, Forge, InstantFoe, PainLesson, PlantBanner, BareArmor,
        Comet, RuneTrap, FlameCloak, ArcaneLink, Pocket, Overflow, FamiliarAct, SwapLife, TurnBack, LearnMove, Learned,
        LeftHand, TrapCard, SwapBlock, Bluff, StealStrength, PlayDead, Loot, Thirteen, GhostStep, FalseIdentity,
        HandCharm, ExactKill, DestinyDie, Truce, CurseDeck, Farewell, StolenTurn,
        // Unity cards made for wild combos (ComboContent; the rules are in CombatState.Combo)
        Cling, BlockToStrength, SharePain, NextLink, Thirst, DoubleStrength, CheaperByPain, BloodCoin,
        WindRose, FifthElement, Reservoir, Spiral, EggWarms, DejaVu, Supernova, Conjunction, FireAll,
        CutDeck, Streak, BurstBoil, CoinToss, PokerHand, KnifeDeck, EternalPlague, AllFree,
        Sprint, CloseFist, Shortcut, Tutor, BurnShips, FillHand, Mirror, AwaitDawn, FiveSeals, LastWish,
        // Unity cards that make whole strategies (StrategyContent; the rules are in CombatState.Strategy, .Arms and .Picks)
        ReadPage, Ink, LivingGrimoire, DateMana, DateBlock, DateMeteor, AdvanceDates, DoubleDates, MarkedDay,
        IceBite, Shatter, EternalBlizzard, IceAge, BrokenSpell, Polymorph, CrazyNumbers, WildMagic,
        ManaOver, Credit, Interest, RedNumbers, Seize, Bankruptcy,
        Equip, SwapWeapon, ArmsMistress, Wound, SwallowPain, StitchWounds, ScarPride, UsefulPain, Martyrdom,
        HoldArm, Charge, ReleaseCharge, HoldBreath, Judgment, Soldiers, ShieldWall, SoldiersCharge, LastQueen,
        CheapCopy, Twins, FalseSignature, Masterpiece, EyeDraw, HoardBlock, CardTower, HoardReward, InfiniteLibrary,
        Knot, Compass, StirAshes,
        // A share of the enemy's maximum life: it never gets old (Golpe Mortal)
        LifeShare,
        // The number grows with every use (Furia) and the Strength counts several times (Gran Golpe)
        Rage, HeavyArm,
        // The second lot made to break the game (BreakerContent; the rules are in CombatState.Multi, .Breaker and .Picks)
        Multi, Crescendo, SquareMulti, SustainMulti, EverythingCounts, Lever, LastAssault, Equation, ChainReaction, Beat, Finisher,
        DoubleMana, ManaBolt, Reactor, Condense, Invoke, CreditMulti, InflatePrice, MeltShield,
        Nest, Hunt, PackHunt, Study, WholePack, Smithy, Ascend, Devour, CastSteel, TwoInOne, DominoCopy, PrintingPlate,
        LadyLuck, Luck, Roulette, Rig, AllOrNothing, BlankCheck, CoinBlade, BuyVictory, Mercenary, BlackMarket, PocketGold,
        EatWell, Crush, Feast, GiantHeart, TitanBeat, Pyre, DayOfTheDead, Showcase, AltarGive, AltarRaise, LendRelic,
        Levy, Promotion, AllAtOnce, ChargeSpring, MountainBreaker, WoundCrown, WholeArsenal, TimeLoop, DateMulti, Snowball, GlacierHeart, AbsoluteZero, GoldenInk,
        Cocktail, PoisonPulse, MotherDagger, Certify, Equalize, NewRules, TimesTable, MirrorOfEvils, DeepEdge,
        // The third one (LegendContent; the rules are in CombatState.Legend): what a card does and what a Power promises, folded in one number, and the ones with a rule of their own
        Act, Vow, GrowSelf, Fibonacci, Libero, SendCard, Memorize, Bounty, RestNow, GoodNews, CopyPlayed, DrawUntilCosts, Obey, KingsWill, RandomPower, MirrorDeck, Requiem, Checkmate, FromTheStart,
        Catapult, ReturnHealthy, EightGates, Fair, DatesNow, SwapPiles, Sleep, ManaSquare, ChaosHand, Rotate, FlipUntil, StealRelic
    }
    public readonly struct CardCommand
    {
        public CommandKind Kind { get; }
        public Big Amount { get; }
        public int Times { get; }
        public CardCommand(CommandKind kind, Big amount = default, int times = 1)
        {
            if (!Enum.IsDefined(typeof(CommandKind), kind) || amount < 0 || times < 1 || times > 100 && kind != CommandKind.Act && kind != CommandKind.Vow)
                throw new ArgumentOutOfRangeException();
            Kind = kind; Amount = amount; Times = times;
        }
    }
    public sealed partial class CombatState
    {
        private List<CardDefinition> powers = new List<CardDefinition>();
        public int ActivePowerCount => powers.Count;
        public IReadOnlyList<CardDefinition> ActivePowers => powers.AsReadOnly();
        public Big LastHit { get; private set; }
        private int lastAreaHits;
        private Big blockOnHeal, blockOnLoss, strengthOnLoss, endTurnBlock, bonusDexterity, nextDamage, reactionBlock, counterDamage, pickpocketGold, discardDamage;
        private int pendingDraws, nextDiscount, firstFree;
        private int reactionDraw, catalyst, strongCatalyst;
        public Big GoldEarned { get; private set; }
        private int decoys, poisonAttacks, daggersOnDraw, sharperDaggers, doubleCombo, echoFourth, echoThird, rummages, turnStartAlive, woundedPercent;
        /// <summary>Grito de Guerra counts this many enemies at most. Ejecución: what a kill heals.</summary>
        public const int ShoutedEnemies = 2, ExecutionHeal = 10;
        private bool doubleComboUsed, executeWounded;
        private Big ironStrength, archmageTimes = 3;
        private bool selfDamageCap, retainBlock, comboAlways, archmage, mending;
        /// <summary>An amount never goes below zero; nothing stops it above.</summary>
        private static Big Saturate(Big value) => Big.Positive(value);
        /// <summary>A count of cards or casts.</summary>
        private static int Few(long value) => (int)Math.Min(int.MaxValue, Math.Max(0, value));
        /// <summary>The number of a command: its own once upgraded (<see cref="CardUpgrades"/>), or the one its rule has always had.</summary>
        private static Big Or(Big amount, Big plain) => amount > 0 ? amount : plain;
        private void AddBlock(Big amount)
        {
            if (amount <= 0) return;
            if (bareArmor)   // Sin Armadura: the block she would gain is a blow for everybody, and a quarter of it heals her
            {
                RawArea(amount * bareTimes, "wr_sin_armadura");
                if (mending) return;   // what the healing leaves over is a blow too, but it does not heal again
                mending = true; HealHero(amount / 4); mending = false; return;
            }
            if (!benderUsed) { var arm = RelicPower(LegendContent.BenderArm); if (arm > 0) { benderUsed = true; Tell("bender", null, amount * arm); amount *= 1 + arm; } }
            Block = Saturate(Block + amount); blockGained = Saturate(blockGained + amount); Wake(When.Shield, amount);
            if ((rule & TurnRule.BlockStrikes) != 0) HitRandom(amount, "m_reglas_nuevas");   // Reglas Nuevas
            if (amount >= StrategyContent.MortarBlock && !mortarUsed && HasRelic("mortar")) { mortarUsed = true; pendingDraws = Few(pendingDraws + RelicPower("mortar")); }
        }
        private void GainEffectBlock(Big amount) => AddBlock(Shielding(HeroStatuses[StatusKind.Frail] > 0 ? amount * 3 / 4 : amount));
        /// <summary>Mana that is won is always won, above the maximum too (user, 2026-12-28: «tengo 3 de maná y cuando juego cartas que me incrementan el maná, como que no me lo incrementan»).
        /// It used to stop at the maximum for the cards of the original, so with the mana full they gave nothing.</summary>
        private void GainMana(Big amount) => GainManaOver(amount);
        private void GainStrength(Big amount)
        {
            amount = Doubled(amount); Strength = Saturate(Strength + amount); MirrorStrength(amount);
            if (amount > 0) HeroStatuses.Add(StatusKind.Strength, amount);   // shown as the hero's Fuerza badge, like the original's status
        }
        private void OnHpLost(Big lost, bool ownTurn)
        {
            if (lost <= 0) return; HpLostCombat = Saturate(HpLostCombat + lost);
            if (!lastBreathUsed && Hp * 2 < Hero.MaxHp && HasRelic("last_breath")) { lastBreathUsed=true;AddBlock(Hero.MaxHp / 2 * RelicPower("last_breath")); }
            if (ownTurn)
            {
                HpLostThisTurn = Saturate(HpLostThisTurn + lost);
                if (!hpLossDrawUsed && HasRelic("soaked_bandage")) { hpLossDrawUsed=true;pendingDraws+=RelicPower("soaked_bandage"); }
            }
            AddBlock(blockOnLoss); GainStrength(strengthOnLoss); Hurt(lost);
        }
        private void LoseOwnHp(Big amount)
        {
            if (Invincible) return;
            var lost = Num.Max(0, Num.Min(selfDamageCap ? Num.Min(1, amount) : amount, Hp - 1));
            Hp -= lost; PaidLife = Saturate(PaidLife + lost); OnHpLost(lost, true);
            if (turnStartTracking) TurnStartSelfLoss = Saturate(TurnStartSelfLoss + lost);
            if (lost > 0) { HitRandom(RelicPower("spiked_gauntlet", 8), "spiked_gauntlet"); AddBlock(3 * lost * RelicPower("martyr_shield")); HealHero(RelicPower("leech", 4)); OathDagger(lost); if (selfDamageCap) GainStrength(ironStrength); Wake(When.Pain, lost); }
        }
        private void HealHero(Big amount)
        {
            if (amount <= 0 || noHealing || HasRelic("stone_heart") || HeroStatuses[StatusKind.Necrosis] > 0) return;   // Necrosis: no healing at all
            amount += RelicPower("blood_cup",2); if (playDepth > 0 && !mending) amount = Everything(amount + Strength * RelicPower("champion_belt"));   // Cinturón de Campeón, Todo Cuenta
            var healed = Num.Min(amount, Hero.MaxHp - Hp); Hp += healed; Mended = Saturate(Mended + healed); if (healed > 0) Wake(When.Heal, healed);
            var overflow=amount-healed;
            AddBlock(overflow * (1 + RelicPower("titan_heart")) + blockOnHeal);
            var chalice=Saturate(overflow*RelicPower("crimson_chalice")); if (chalice>0) RawArea(chalice, "crimson_chalice");
            if (amount>=5 && !healDrawUsed && HasRelic("blood_gem")) { healDrawUsed=true;pendingDraws+=RelicPower("blood_gem"); }
        }
        /// <summary>A blow with her Strength behind it; <paramref name="times"/>: that many equal ones at once.</summary>
        private void HeroHit(int target, Big amount) => HeroHit(target, amount, 1);
        private void HeroHit(int target, Big amount, Big times)
        {
            if (amount <= 0 || !enemies[target].Alive) return;
            Big damage = amount + Strength + LeadKnuckles() + SizeOnBlow() + (playDepth > 0 ? LegendOnBlow() : 0);
            if (HeroStatuses[StatusKind.Weak] > 0) damage = damage * 3 / 4;
            damage = enemies[target].Expose(damage, times);
            enemies[target].Damage(damage * times);
        }
        /// <summary>A blow for everybody; <paramref name="source"/>: what threw it, when it is not the card being played.</summary>
        private void RawArea(Big amount, string source = null)
        { var first = true; foreach (var enemy in enemies) if (enemy.Alive) { Throw(enemy, amount, source, !first); first = false; } }
        public Big CardCost(CardDefinition card)
        {
            if (cardsPlayed == 2 && HasRelic("silk_glove") || card.Kind == CardKind.Skill && !skillPlayedCombat && HasRelic("old_scroll")) return 0;
            if (UniqueContent.SpendsAllMana(card)) return Mana;   // X: all the mana there is
            if (allFree || (rule & TurnRule.Free) != 0 || CostsNothing(card)) return 0;   // El Gran Golpe, Firma Falsa, La Bestia…
            var cost = Num.Max(0, card.Cost + PositionCost(card) - ComboDiscount(card) - StrategyDiscount(card) - nextDiscount - (cardsPlayed < firstFree ? 99 : 0) - (singularDeck && cardsPlayed < 3 ? RelicPower("unique_piece") : 0));
            return card.Chroma != ChromaKind.None ? Num.Max(0, cost - RelicPower("prism")) : cost;
        }
        private void TriggerPowers()
        {
            foreach (var power in powers)
            {
                if (power.Effects == null) continue;
                acting = power.Id; var act = BeginAct(power, out var was);
                foreach (var layer in power.Effects)
                    for (var cast = 0; cast < power.CastCount; cast++)
                    { ExecuteCommands(layer.TurnCommands, SelectedEnemy); var count = pendingDraws; pendingDraws = 0; DrawCards(count); }
                EndAct(act, was);
            }
            acting = null;
        }
        private void ExecuteCommands(IReadOnlyList<CardCommand> commands, int target)
        {
            var enemy = enemies[target];
            foreach (var command in commands)
            {
                var n = command.Amount;
                switch (command.Kind)
                {
                    case CommandKind.LoseHp: LoseOwnHp(n); break;
                    case CommandKind.Heal: HealHero(n); break;
                    case CommandKind.Strength: GainStrength(n); break;
                    case CommandKind.Mana: GainMana(n); break;
                    case CommandKind.Lifesteal: HealHero(LastHit / Num.Max(1, n)); break;
                    case CommandKind.Strike: for (var i = 0; i < command.Times; i++) HeroHit(target, n); break;
                    case CommandKind.Area:
                        lastAreaHits = 0; for (var i = 0; i < enemies.Count; i++) if (enemies[i].Alive) { HeroHit(i, n); lastAreaHits++; } break;
                    case CommandKind.HealArea: HealHero(n * lastAreaHits); break;
                    case CommandKind.ShieldBash: HeroHit(target, Block); break;
                    case CommandKind.Retaliation: HeroHit(target, Or(n, 3) * HpLostThisTurn); break;
                    case CommandKind.LivingArmor: GainEffectBlock((Hero.MaxHp - Hp) * Or(n, 2) / 4); break;   // one for every 2; upgraded, 3 for every 4
                    case CommandKind.DoubleBlock: AddBlock(Block); break;
                    case CommandKind.Transfusion: var previous = Block; Block = 0; HealHero(previous / 2); break;
                    case CommandKind.Execution:
                        if (enemy.Alive && !enemy.Sheltered && !enemy.Holding && enemy.Hp * 100 < enemy.MaxHp * n) enemy.LoseHp(enemy.Hp);
                        if (LastHit > 0 && !enemy.Alive) HealHero(ExecutionHeal); break;
                    case CommandKind.Rage: case CommandKind.HeavyArm: break;   // ChangePlayed, StrategyDamage
                    case CommandKind.LifeShare: if (enemy.Alive && !enemy.Sheltered && !enemy.Holding) enemy.LoseHp((enemy.MaxHp * n + 99) / 100); break;
                    case CommandKind.BoilingBlood: LoseOwnHp(2); GainStrength(Or(n, 1)); break;
                    case CommandKind.InnerFortress: blockOnHeal = Saturate(blockOnHeal + Or(n, 4)); break;
                    case CommandKind.SecondSkin: blockOnLoss = Saturate(blockOnLoss + Or(n, 5)); break;
                    case CommandKind.SteelSkin: endTurnBlock = Saturate(endTurnBlock + Or(n, 10)); break;
                    case CommandKind.Berserker: strengthOnLoss = Saturate(strengthOnLoss + Or(n, 2)); break;
                    case CommandKind.IronWill: selfDamageCap = true; ironStrength = Num.Max(ironStrength, Or(n, 2)); break;
                    case CommandKind.RetainBlock: retainBlock = true; break;
                    case CommandKind.FanFlames: if (enemy.Alive) enemy.Statuses.Add(StatusKind.Fire, (Or(n, 3) - 1) * enemy.Statuses[StatusKind.Fire]); break;
                    case CommandKind.Combustion: Combust(enemy, Or(n, 8)); break;
                    case CommandKind.CombustionAll: foreach (var other in enemies) Combust(other, Or(n, 8)); break;
                    case CommandKind.FireHeart: for (var i = 0; i < enemies.Count; i++) ApplyElement(i, ElementKind.Fire, n); break;
                    case CommandKind.RawArea: RawArea(n); break;
                    case CommandKind.MageArea: RawArea(Saturate(n+(Hero.AttackBonus+bonusAttack)*RelicPower("archmage_cloak",3))); break;
                    case CommandKind.RawHit: enemy.Damage(n); break;
                    case CommandKind.Avalanche: enemy.Damage(Or(n, 8) * enemy.Statuses[StatusKind.Earth]); break;
                    case CommandKind.GraniteSkin: reactionBlock = Saturate(reactionBlock + Or(n, 4)); break;
                    case CommandKind.HurricaneEye: reactionDraw = Few(reactionDraw + 1); break;
                    case CommandKind.Catalyst: if (n > 0) strongCatalyst = Few(strongCatalyst + 1); else catalyst = Few(catalyst + 1); break;
                    case CommandKind.Archmage: archmage = true; archmageTimes = Num.Max(archmageTimes, n); break;
                    case CommandKind.Convergence: for (var i = 0; i < 4; i++) for (var j = 0; j < enemies.Count; j++) ApplyElement(j, (ElementKind)i, n); break;
                    case CommandKind.WeakenAll: foreach (var other in enemies) if (other.Alive) other.Statuses.Add(StatusKind.Weak, Or(n, 1)); break;
                    case CommandKind.HandDamage: enemy.Damage(hand.Count * Or(n, 2)); break;
                    case CommandKind.ManaBlock: AddBlock(Shielding(Mana * Or(n, 5))); break;
                    case CommandKind.DiscardBlock: AddBlock(Shielding(discard.Count * Or(n, 2))); break;
                    case CommandKind.Poison: PoisonEnemy(enemy, Or(n, 3)); break;
                    case CommandKind.DrawPileArea: RawArea(draw.Count * Or(n, 2) / 2); break;   // 1 for each card; upgraded, 3 for every 2
                    case CommandKind.ManaPerEnemy: GainMana(Num.Min(ShoutedEnemies, enemies.Count(e => e.Alive)) + n); break;
                    case CommandKind.DiscardAttackArea: RawArea(discard.Count(c => c.IsAttack) * Or(n, 12)); break;
                    case CommandKind.CheapHandHit: if (hand.All(c => c.Cost <= 1)) enemy.Damage(Or(n, 42)); break;
                    case CommandKind.PoisonAll: foreach (var other in enemies) if (other.Alive) { PoisonEnemy(other, Or(n, 8)); other.Statuses.Add(StatusKind.Poison, other.Statuses[StatusKind.Poison]); } break;
                    case CommandKind.RefundKill: if (!enemy.Alive) GainMana(1); break;
                    case CommandKind.NextDiscount: nextDiscount = 99; break;   // Preparación: the next card costs 0
                    case CommandKind.FirstDiscount: firstFree = Few(firstFree + 1); break;
                    case CommandKind.NextDamage: nextDamage = Saturate(nextDamage + Or(n, 6)); break;
                    case CommandKind.ComboAlways: comboAlways = true; break;
                    case CommandKind.Dexterity: GainDexterity(Or(n, 1)); break;
                    case CommandKind.DrawTypes:
                        foreach (var kind in new[] { CardKind.Attack, CardKind.Skill })
                            for (var i = draw.Count - 1; i >= 0 && hand.Count < 10; i--) if (draw[i].Kind == kind) { hand.Add(draw[i]); draw.RemoveAt(i); break; } break;
                    case CommandKind.TurnBlades: RawArea(SteelStorm(n > 0), "r_tormenta_de_acero"); break;
                    case CommandKind.BreakGuard: if (enemy.Alive) enemy.ClearBlock(); break;
                    case CommandKind.Flurry: enemy.Damage(Or(n, 4) * (cardsPlayed + 1)); break;
                    case CommandKind.EmptyPockets:
                        pendingDraws += hand.Count; while (hand.Count > 0) DiscardAt(hand.Count - 1); break;
                    case CommandKind.SleightOfHand:
                        // never another Juego de Manos, nor a fused card that holds one (it would fetch itself back for free)
                        for (var i = discard.Count - 1; i >= 0 && hand.Count < 10; i--) if (!HasCommand(discard[i], CommandKind.SleightOfHand)) { hand.Add(discard[i]); discard.RemoveAt(i); break; } break;
                    case CommandKind.Mark: if (enemy.Alive) enemy.Statuses.Add(StatusKind.Marked, Or(n, 3)); break;
                    case CommandKind.DiscardRandom: DiscardRandom(); break;
                    case CommandKind.RandomHit: HitRandom(n, Thrower); break;
                    case CommandKind.TwoRandomHits:
                        var candidates = enemies.Where(e => e.Alive).ToList();
                        for (var i = 0; i < 2 && candidates.Count > 0; i++) { var chosen = random.Next(candidates.Count); Throw(candidates[chosen], Or(n, 10), Thrower, i > 0); candidates.RemoveAt(chosen); } break;
                    case CommandKind.HideDaggers: HideDaggers(n.Count(HandMaxSize * 10)); break;
                    case CommandKind.LuckyCut:
                        if (enemy.Alive) for(var roll=0;roll<1+RelicPower("bone_die");roll++) if(random.NextDouble()<Num.Min(.75,.10+.025*LuckNow)||UseRig()) { enemy.Damage(Or(n, 14)); break; } break;
                    case CommandKind.Decoy: decoys++; break;
                    case CommandKind.Counter: counterDamage = Saturate(counterDamage + Or(n, 3)); break;
                    case CommandKind.Pickpocket: pickpocketGold = Saturate(pickpocketGold + Or(n, 10)); break;
                    case CommandKind.PoisonBlade: poisonAttacks = Few(poisonAttacks + Or(n, 3).Count()); break;
                    case CommandKind.RollDice:
                        var rolls = LuckyRolls();
                        var best = 0; for (var i = 0; i < rolls; i++) best = Num.Max(best, 1 + random.Next(3)); if (best < 3 && UseRig()) best = 3; GainMana(best - 1 + n); break;   // from 0 to 2; upgraded, from 1 to 3
                    case CommandKind.Scavenge: discardDamage = Saturate(discardDamage + Or(n, 8)); break;
                    case CommandKind.DaggerMaster: daggersOnDraw++; if (n > 1) sharperDaggers = Few(sharperDaggers + n.Count() - 1); break;
                    case CommandKind.TwinShadow: doubleCombo++; break;
                    case CommandKind.BoldFortune: if (random.NextDouble() < .5 || UseRig()) pendingDraws++; else AddBlock(Or(n, 4)); break;
                    case CommandKind.NothingToLose: rummages++; break;
                    case CommandKind.PerfectChain: if (n > 0) echoThird++; else echoFourth++; break;
                    case CommandKind.Assassin: executeWounded = true; woundedPercent = Num.Max(woundedPercent, Or(n, 35).Count()); break;
                    case CommandKind.ThousandCuts: for (var i = 0; i < discard.Count; i++) HitRandom(Or(n, 10), Thrower); break;
                    case CommandKind.ReturnToHand: ReturnToHand(); break;
                    case CommandKind.ElementSwing: SwingElement(target, n); break;
                    case CommandKind.PoisonDouble: if (enemy.Alive) PoisonEnemy(enemy, enemy.Statuses[StatusKind.Poison] + n); break;
                    case CommandKind.Contagion: Contagion(enemy); break;
                    case CommandKind.DrawBlades: DrawBlades(n.Count(HandMaxSize)); break;
                    case CommandKind.Bribe: GainGold(n); break;
                    case CommandKind.Gild: GildPriciest(); break;
                    default: if (!ExecuteUnique(command, enemy, target) && !ExecuteCombo(command, enemy, target) && !ExecuteStrategy(command, enemy, target) && !ExecuteBreaker(command, enemy, target) && !ExecuteLegend(command, enemy, target)) throw new InvalidOperationException("Unhandled card command"); break;
                }
            }
        }
        private int steelTurns, steelSeen;
        /// <summary>Tormenta de Acero: what it does at the start of the next turn (more every turn it has been raging).</summary>
        public Big SteelStormNow(bool upgraded) => (singularDeck ? 4 : 0) + (upgraded ? 10 + 6 * (Big)steelTurns : 7 + 4 * (Big)steelTurns);
        private Big SteelStorm(bool upgraded)
        {
            if (steelSeen != Turn) { steelSeen = Turn; steelTurns++; }
            return SteelStormNow(upgraded) - (upgraded ? 6 : 4);
        }
        private void HitRandom(Big amount, string source)
        {
            if (amount<=0) return;
            var alive = enemies.Where(e => e.Alive).ToArray(); if (alive.Length==0) return;
            var target=alive[random.Next(alive.Length)];
            if (!luckyCoinUsed && alive.Length>1 && target==lastRandomTarget && HasRelic("lucky_coin")) { luckyCoinUsed=true;GainMana(RelicPower("lucky_coin"));pendingDraws+=RelicPower("lucky_coin"); }
            lastRandomTarget=target;Throw(target,amount,source);
        }
        private void HideDaggers(int count)
        { for (var i = 0; i < count; i++) draw.Insert(random.Next(draw.Count + 1), Making(HiddenDagger(), "draw")); }
        public static CardDefinition HiddenDagger() => new CardDefinition("t_daga_oculta", "Daga Oculta", 0, 0, 0, playOnDraw: true);
        private CardDefinition DiscardAt(int index)
        {
            var card = hand[index]; hand.RemoveAt(index); (borrowed.Remove(card) ? exhausted : discard).Add(Behind(card)); jokers.Remove(card); discardsThisTurn++;
            if (discardDamage > 0) HitRandom(discardDamage, "r_rapina");
            SpringTrap(card); if (playDepth > 0) Wake(When.Discard);
            var glove=RelicPower("thief_glove",4);EarnGold(glove);
            EffectVersion++; return card;
        }
        private void SettlePickpocket()
        { if (pickpocketGold > 0 && enemies.Count(e => e.Alive) < turnStartAlive) { var picked = pickpocketGold; pickpocketGold = 0; EarnGold(picked); } }
        private void AfterHandDrawn()
        { for (var i=0;i<RelicPower("torn_pocket");i++) if (DiscardRandom()!=null) DrawCards(2);
            for (var i = 0; i < rummages; i++) if (DiscardRandom() != null) DrawCards(2); }
        private void RepeatCondition(CardDefinition card, int target, EffectCondition condition) => RepeatCondition(card, target, condition, 1);
        private void RepeatCondition(CardDefinition card, int target, EffectCondition condition, Big times)
        {
            Big damage = 0, block = 0, mana = 0; var draws = 0;
            var layers = card.LayersFor(condition);   // only that condition's layers (a fused card can hold many)
            foreach (var layer in layers)
            { damage += layer.Damage; block += layer.Block; mana += layer.Mana; draws += layer.Draw; }
            enemies[target].Damage(damage * times); GainEffectBlock(block * times); GainMana(mana * times);
            foreach (var layer in layers)
            {
                if (layer.Element.HasValue && layer.Stacks > 0)
                { var stacks = Charged(layer.Element.Value, layer.Stacks * times); if (layer.AllEnemies) for (var i = 0; i < enemies.Count; i++) ApplyElement(i, layer.Element.Value, stacks); else ApplyElement(target, layer.Element.Value, stacks); }
            }
            foreach (var layer in layers)
                ExecuteCommands(times == 1 ? layer.Commands : (IReadOnlyList<CardCommand>)layer.Commands.Select(c => StrategyContent.HasNumber(c) ? new CardCommand(c.Kind, c.Amount * times, c.Times) : c).ToArray(), target);
            var total = Few((long)draws + pendingDraws); pendingDraws = 0; DrawCards(total);
        }
        private static void Combust(EnemyState enemy, Big times)
        { if (!enemy.Alive) return; var fire = enemy.Statuses[StatusKind.Fire]; if (fire <= 0) return; enemy.Statuses.Remove(StatusKind.Fire); enemy.Damage(times * fire); }
    }
}
