using System;
using System.Collections.Generic;
using System.Linq;

namespace LastWish.Domain
{
    /// <summary>
    /// The rules of <see cref="LegendContent"/>. Most of it is one small machine: a relic or a Power leaves lines (<see cref="LegendRule"/>) that wait for something to happen
    /// (<see cref="Wake"/>), look at a condition (<see cref="Holds"/>), count (<see cref="Metric"/>) and do one thing (<see cref="Perform"/>); a card does the same things at once.
    /// The rest are the cards and relics with a rule of their own. With none of them in the fight every hook is a no-op.
    /// </summary>
    public sealed partial class CombatState
    {
        /// <summary>A line that waits, with what it has counted so far.</summary>
        private sealed class LiveRule
        {
            public LegendRule Rule; public string Source, Name; public int Number;
            /// <summary>The tag of the relic it belongs to (null: a Power, that is worth <see cref="Worth"/>).</summary>
            public string Tag; public Big Worth; public int Count, UsedTurn, UsedFight;
            /// <summary>The card that promised it is still being played: it does not count itself.</summary>
            public bool Fresh;
            public LiveRule Copy() => (LiveRule)MemberwiseClone();
        }
        private static readonly int Moments = Enum.GetValues(typeof(When)).Length;
        /// <summary>One thing may wake another (Bloodpump → draw → a wound → Strength…): this deep and no further.</summary>
        private const int DeepestRule = 6;
        private List<LiveRule>[] live; private int ruleDepth, forms;
        private int attacksCombat, skillsInRow, encoresTurn, libero, gatesOpened, stolenRelics, reactionGrowth;
        private Big nextMana, nextMulti, attackCombatDamage; private int nextDraws;
        private bool asleep, noHealing, mantleUsed, collarUsed, benderUsed, pocketUsed, wandUsed, firstPlayed, starry, mirroring, flying;
        private HashSet<CardDefinition> memorized = new HashSet<CardDefinition>(); private HashSet<string> kindsPlayed = new HashSet<string>();
        private Dictionary<CardDefinition, Big> sequence = new Dictionary<CardDefinition, Big>(); private Dictionary<int, int> bounties = new Dictionary<int, int>(); private int bountyKills;

        // ------------------------------------------------------------------ what the screen and the run read
        /// <summary>The families that have made her something else.</summary>
        public IEnumerable<RelicFamily> Forms { get { for (var i = 0; i < LegendContent.Families.Count; i++) if ((forms & 1 << i) != 0) yield return LegendContent.Families[i]; } }
        private bool InForm(int family) => (forms & 1 << family) != 0;
        private const int Cat = 0, Angel = 1, Demon = 2, Book = 3, Ninja = 4, Robot = 5, Glutton = 7;
        /// <summary>Kills of the Se Busca of the deck, by its place in it.</summary>
        public IReadOnlyDictionary<int, int> Bounties => bounties;
        /// <summary>Relics a Robo del Siglo takes away when the fight is won.</summary>
        public int StolenRelics => stolenRelics;
        public bool Asleep => asleep;
        /// <summary>Life the next door asks for (Las Ocho Puertas).</summary>
        public Big GatePrice => 2 * Big.PowerOfTwo(gatesOpened);
        /// <summary>The next damage of a Sucesión.</summary>
        public Big AfterSequence(CardDefinition card) { var now = PrintedDamage(card); return now + (sequence.TryGetValue(card, out var before) ? before : now / 2); }

        // ------------------------------------------------------------------ the machine
        private void LearnRules()
        {
            forms = 0; anyLegend = relicsByTag.Keys.Any(LegendContent.IsTag);
            for (var i = 0; i < LegendContent.Families.Count; i++)
            {
                var pieces = 0; foreach (var tag in LegendContent.Families[i].Tags) if (relicsByTag.TryGetValue(tag, out var group)) pieces += group.Count;
                if (pieces >= RelicFamily.Needs) forms |= 1 << i;
            }
            foreach (var pair in relicsByTag)
            {
                if (!LegendContent.RelicRules.TryGetValue(pair.Key, out var rules)) continue;
                for (var k = 0; k < rules.Length; k++) if (!Knows(rules[k], pair.Key)) Learn(new LiveRule { Rule = rules[k], Source = pair.Key, Tag = pair.Key, Name = pair.Value[0].Definition.Name, Number = k });
            }
        }
        private bool Knows(LegendRule rule, string tag) => live != null && live[(int)rule.When] != null && live[(int)rule.When].Any(l => l.Tag == tag && ReferenceEquals(l.Rule, rule));
        private void Learn(LiveRule line)
        {
            live = live ?? new List<LiveRule>[Moments]; var at = (int)line.Rule.When;
            (live[at] = live[at] ?? new List<LiveRule>()).Add(line);
        }
        /// <summary>A Power of the lot promises its line: another copy adds to it.</summary>
        private void Promise(int number, Big amount)
        {
            if (!LegendContent.Vows.TryGetValue(number, out var rule)) return;
            var source = resolvingCard; var id = source?.Id ?? "vow"; var known = live?[(int)rule.When]?.FirstOrDefault(l => l.Tag == null && l.Number == number && l.Source == id);
            if (known != null) known.Worth += amount; else Learn(new LiveRule { Rule = rule, Source = id, Name = source?.Name ?? "", Number = number, Worth = amount, Fresh = playDepth > 0 });
        }
        /// <summary>What a Power promises for each time it acts now (the sum of its copies), for its words.</summary>
        public Big VowWorth(string cardId, int number) { if (live == null) return 0; foreach (var list in live) if (list != null) foreach (var l in list) if (l.Tag == null && l.Source == cardId && l.Number == number) return l.Worth; return 0; }

        /// <summary>Something happened: every line that was waiting for it does its part.</summary>
        private void Wake(When when, Big value = default, EnemyState enemy = null)
        {
            var list = live?[(int)when]; if (list == null || Defeat || ruleDepth >= DeepestRule) return;
            ruleDepth++;
            try
            {
                for (var i = 0; i < list.Count; i++)
                {
                    var line = list[i]; if (line.Fresh) continue; var rule = line.Rule; var worth = line.Tag != null ? RelicPower(line.Tag) : line.Worth; if (worth <= 0 || !Holds(rule.If, rule.Value, enemy)) continue;
                    var copies = line.Tag != null ? worth.Count(1000) : 1;
                    if (rule.Most > 0 && line.UsedTurn >= rule.Most * copies || rule.MostFight > 0 && line.UsedFight >= rule.MostFight) continue;
                    if (++line.Count % rule.Every != 0) continue;
                    var n = LegendRule.IsShare(rule.Deed) ? 100 + (Big)(rule.Amount - 100) * worth : rule.Amount * (rule.Most > 0 && LegendRule.IsCount(rule.Deed) ? 1 : worth) * Metric(rule.Per, enemy, value) / rule.Step;
                    if (n <= 0) continue;
                    line.UsedTurn++; line.UsedFight++; Perform(rule.Deed, n, enemy, line);
                }
            }
            finally { ruleDepth--; }
        }

        private int HandOthers => hand.Count - (resolvingCard != null && hand.Contains(resolvingCard) ? 1 : 0);
        private Big Metric(Per per, EnemyState enemy, Big value = default)
        {
            switch (per)
            {
                case Per.One: return 1;
                case Per.Event: return value;
                case Per.Hand: return HandOthers;
                case Per.Deck: return startingDeckSize;
                case Per.Relics: return RelicCount;
                case Per.Gold: return Gold;
                case Per.Missing: return Big.Positive(Hero.MaxHp - Hp);
                case Per.MaxHp: return Hero.MaxHp;
                case Per.Burnt: return exhausted.Count;
                case Per.Strength: return Strength;
                case Per.Dexterity: return DexterityNow;
                case Per.Block: return Block;
                case Per.Mana: return Mana;
                case Per.MaxMana: return ManaMaximum;
                case Per.Turn: return Turn;
                case Per.Enemies: return enemies.Count(e => e.Alive);
                case Per.Powers: return powers.Count;
                case Per.Discard: return discard.Count;
                case Per.Draw: return draw.Count;
                case Per.Played: return cardsPlayed;
                case Per.PlayedFight: return playedCombat;
                case Per.Attacks: return attacksPlayed;
                case Per.AttacksFight: return attacksCombat;
                case Per.Soldiers: return soldiers;
                case Per.Charge: return charge;
                case Per.Wounds: return WoundCount;
                case Per.Luck: return LuckNow;
                case Per.Weapons: return equipped.Count;
                case Per.Elements: if (enemy == null) return 0; Big sum = 0; for (var i = 0; i < 4; i++) sum += enemy.Statuses[StatusKind.Fire + i]; return sum;
                case Per.Evils: return enemy == null ? 0 : enemy.Statuses.DebuffKinds;
                case Per.Poison: return enemy == null ? 0 : enemy.Statuses[StatusKind.Poison];
                case Per.LostFight: return HpLostCombat;
                case Per.Copies: return hand.Count(c => fleeting.Contains(c));
                case Per.Golden: return hand.Count(c => c.Chroma != ChromaKind.None);
                case Per.Debt: return owed;
                case Per.Multi: return multi / BreakerContent.One;
                default: return 1;
            }
        }
        private bool Holds(If only, int value, EnemyState enemy)
        {
            switch (only)
            {
                case If.Always: return true;
                case If.SmallDeck: return startingDeckSize <= value;
                case If.BigDeck: return startingDeckSize >= value;
                case If.EmptyHand: return hand.Count == 0;
                case If.LastCard: return HandOthers == 0;
                case If.LowLife: return Hp * 2 <= Hero.MaxHp;
                case If.FullLife: return Hp >= Hero.MaxHp;
                case If.NoBlock: return Block == 0;
                case If.NoAttack: return attacksPlayed == 0;
                case If.NoCards: return cardsPlayed == 0;
                case If.Broke: return Gold <= value;
                case If.Rich: return Gold >= value;
                case If.FromTurn: return Turn >= value;
                case If.OnTurn: return Turn == value;
                case If.OddTurn: return Turn % 2 == 1;
                case If.OneEnemy: return enemies.Count(e => e.Alive) == 1;
                case If.Many: return cardsPlayed >= value;
                case If.NoMana: return ManaAfter == 0;
                case If.NothingLeft: return HandOthers == 0 && ManaAfter == 0;
                case If.AfterSkill: return cardsPlayed > 0 && lastPlayed != null && lastPlayed.Kind == CardKind.Skill;
                case If.AfterPain: return HpLostThisTurn > 0;
                case If.Healthy: return Hp * 2 > Hero.MaxHp;
                case If.Frozen: return enemy != null && enemy.Statuses[StatusKind.Frozen] > 0;
                case If.Elemental: return enemy != null && ElementOf(enemy).HasValue;
                default: return false;
            }
        }
        /// <summary>The mana that is left once the card being resolved is paid (it still is in the hand while it is only shown).</summary>
        private Big ManaAfter => resolvingCard != null && playDepth == 0 && hand.Contains(resolvingCard) ? Big.Positive(Mana - CardCost(resolvingCard)) : Mana;

        /// <summary>One thing happens. <paramref name="line"/>: the relic or Power that does it, that says so (null: the card being played, whose numbers are already on the screen).</summary>
        private void Perform(Deed deed, Big n, EnemyState enemy, LiveRule line)
        {
            if (n <= 0) return; var by = line != null; var target = enemy != null ? enemies.IndexOf(enemy) : SelectedEnemy;
            switch (deed)
            {
                case Deed.Blow: if (Aim(ref target)) CardBlow(target, n); break;
                case Deed.BlowAll: for (var i = 0; i < enemies.Count; i++) CardBlow(i, n); break;
                case Deed.Hit: HitRandom(n, line?.Source ?? Thrower); return;
                case Deed.Area: RawArea(n, line?.Source); return;
                case Deed.Block: if (by) AddBlock(n); else GainEffectBlock(n); break;
                case Deed.Strength: GainStrength(n); break;
                case Deed.Dexterity: GainDexterity(n); break;
                case Deed.Luck: GainLuck(n.Count(1000000000)); break;
                case Deed.Power: bonusAttack = Saturate(bonusAttack + n); break;
                case Deed.Multi: AddMulti(n); return;
                case Deed.MultiTimes: TimesMulti(n); return;
                case Deed.Heal: HealHero(n); break;
                case Deed.Mana: GainManaOver(n); break;
                case Deed.MaxMana: manaMaximum = Saturate(manaMaximum + n); GainManaOver(n); break;
                case Deed.Draw: pendingDraws = Few((long)pendingDraws + n.Count(HandMaxSize)); break;
                case Deed.Gold: GainGold(n); break;
                case Deed.Poison: if (enemies[target].Alive) PoisonEnemy(enemies[target], n); break;
                case Deed.PoisonAll: foreach (var e in enemies) if (e.Alive) PoisonEnemy(e, n); break;
                case Deed.Fire: case Deed.Water: case Deed.Earth: case Deed.Air: for (var i = 0; i < enemies.Count; i++) ApplyElement(i, (ElementKind)(deed - Deed.Fire), n); break;
                case Deed.AnyElement: var any = (ElementKind)random.Next(4); for (var i = 0; i < enemies.Count; i++) ApplyElement(i, any, n); break;
                case Deed.Soldiers: AddSoldiers(n); if (!by) return; break;
                case Deed.Charge: GainCharge(n); return;
                case Deed.Daggers: HideDaggers(n.Count(HandMaxSize * 10)); break;
                case Deed.Weak: foreach (var e in enemies) if (e.Alive) e.Statuses.Add(StatusKind.Weak, n); break;
                case Deed.Vulnerable: foreach (var e in enemies) if (e.Alive) e.Statuses.Add(StatusKind.Vulnerable, n); break;
                case Deed.Mark: if (enemies[target].Alive) enemies[target].Statuses.Add(StatusKind.Marked, n); break;
                case Deed.LoseHp: LoseOwnHp(n); break;
                case Deed.Owe: Owe(n); return;
                case Deed.StrengthTimes: n = Num.Max(n < 200 ? 1 : 2, Strength * (n - 100) / 100); GainStrength(n); break;
                case Deed.DexterityTimes: n = DexterityNow * (n - 100) / 100; GainDexterity(n); break;
                case Deed.BlockTimes: n = Block * (n - 100) / 100; AddBlock(n); break;
                case Deed.ChargeTimes: n = charge * (n - 100) / 100; if (n > 0) GainCharge(n); return;
                case Deed.PoisonTimes: foreach (var e in enemies) if (e.Alive) e.Statuses.Add(StatusKind.Poison, e.Statuses[StatusKind.Poison] * (n - 100) / 100); break;
                case Deed.ElementTimes: foreach (var e in enemies) if (e.Alive) for (var i = 0; i < 4; i++) e.Statuses.Add(StatusKind.Fire + i, e.Statuses[StatusKind.Fire + i] * (n - 100) / 100); break;
                case Deed.Wounds: for (var k = 0; k < n.Count(20); k++) discard.Add(Making(StatusCard(StrategyContent.Wound), "discard")); Tell("wound", null, n); return;
                case Deed.Encore: nextCasts = Few((long)nextCasts + n.Count(1000)); HeroStatuses.Set(StatusKind.Encore, nextCasts); break;
                case Deed.FreeNext: nextDiscount = 99; break;
                case Deed.CopyLeft: CopyLeft(n.Count(HandMaxSize)); return;
                case Deed.MaxHp: GrowHero(n, true); return;
                case Deed.AdvanceDates: for (var k = 0; k < n.Count(20); k++) AdvanceDates(); break;
                case Deed.NextMana: nextMana += n; ShowWaiting(); break;
                case Deed.NextDraw: nextDraws = Few((long)nextDraws + n.Count(HandMaxSize)); ShowWaiting(); break;
                case Deed.NextMulti: nextMulti += n; ShowWaiting(); break;
                case Deed.AttacksTwice: encoresTurn = Few((long)encoresTurn + n.Count(1000)); HeroStatuses.Set(StatusKind.SecondGear, encoresTurn); break;
                case Deed.Weapon: for (var k = 0; k < n.Count(HandMaxSize) && hand.Count < HandMaxSize; k++) { var weapon = StrategyContent.NewWeapon(random.Next(StrategyContent.WeaponCount)); freeTurn.Add(weapon); Create(weapon, true); } break;
                case Deed.Raise: Raise(n.Count(HandMaxSize), line?.Name ?? ""); return;
                case Deed.Captains: captains += n; ShowRanks(); break;
                default: return;
            }
            EffectVersion++; if (by && n > 0) TellDeed("lg_" + deed.ToString().ToLowerInvariant(), n, line.Name);
        }
        /// <summary>What a relic or a Power gives, said once however many times it gives it in the same moment.</summary>
        private void TellDeed(string kind, Big n, string by)
        {
            for (var i = uniqueEvents.Count - 1; i >= 0 && i >= uniqueEvents.Count - 40; i--)
            { var e = uniqueEvents[i]; if (e.Kind != kind || e.Text != by || e.TurnStart != turnStartTracking) continue; uniqueEvents[i] = new UniqueEvent(kind, "", e.Amount + n, by, turnStartTracking); return; }
            Tell(kind, null, n, by);
        }

        /// <summary>What a card does, folded in one command.</summary>
        private void Act(CardCommand command, int target)
        {
            var (deed, per, step, only, value) = LegendRule.Unfold(command.Times); if (deed == Deed.More || deed == Deed.MoreBlock || deed == Deed.Force) return;   // its own blow already had it
            if (target < 0 || target >= enemies.Count) return; var enemy = enemies[target];
            if (!Holds(only, value, enemy)) return; var count = Metric(per, enemy) / step;
            if (deed == Deed.Strikes)
            {
                var blows = count.Count(1000000000); var apart = Math.Min(12, blows);
                for (var k = 0; k < apart && Aim(ref target); k++) LegendHit(target, command.Amount, 1);
                if (blows > apart && Aim(ref target)) LegendHit(target, command.Amount, blows - apart); return;
            }
            Perform(deed, LegendRule.IsShare(deed) ? command.Amount : command.Amount * count, enemy, null);
        }
        private void LegendHit(int target, Big amount, Big times) { var enemy = enemies[target]; var had = enemy.Hp + enemy.Block; HeroHit(target, amount, times); Buzz(Big.Positive(had - enemy.Hp - enemy.Block)); }

        private bool ExecuteLegend(CardCommand command, EnemyState enemy, int target)
        {
            var n = command.Amount;
            switch (command.Kind)
            {
                case CommandKind.Act: Act(command, target); return true;
                case CommandKind.Vow: Promise(command.Times, n); return true;
                case CommandKind.GrowSelf: case CommandKind.Fibonacci: return true;   // GrowLegend
                case CommandKind.Libero: libero = Few((long)libero + n.Count(1000)); HeroStatuses.Set(StatusKind.Libero, libero); return true;
                case CommandKind.SendCard: SendCard(target, n); return true;
                case CommandKind.Memorize: var top = Num.Min(draw.Count, n.Count(HandMaxSize)); for (var i = 0; i < top; i++) memorized.Add(draw[draw.Count - 1 - i]); if (top > 0) Tell("memorized", null, top); return true;
                case CommandKind.Bounty: if (LastHit > 0 && !enemy.Alive) { bountyKills++; Tell("bounty", enemy, n); GainGold(n); } return true;
                case CommandKind.RestNow: { var kept = Mana * Num.Max(2, n); Mana = 0; if (kept > 0) { nextMana += kept; ShowWaiting(); Tell("rest_now", null, kept); } return true; }
                case CommandKind.GoodNews: GoodNews(n.Count(HandMaxSize)); return true;
                case CommandKind.CopyPlayed: if (lastForgeable != null) ForgeCopy(lastForgeable, "forge_copy", true); return true;
                case CommandKind.DrawUntilCosts: DrawUntilCosts(); return true;
                case CommandKind.Obey: Command(enemy); return true;
                case CommandKind.KingsWill: KingsWill(); return true;
                case CommandKind.RandomPower: noHealing = true; RandomPower("random_power"); return true;
                case CommandKind.MirrorDeck: MirrorDeck(); return true;
                case CommandKind.Requiem: { var had = Hp; LoseOwnHp(Hp - 1); var lost = Big.Positive(had - Hp); Tell("requiem", null, lost * n); foreach (var e in enemies) if (e.Alive && !e.Sheltered) e.LoseHp(lost * n); return true; }
                case CommandKind.Checkmate: if (enemy.Alive && !enemy.Sheltered && enemy.Statuses.DebuffKinds >= n) { Tell("checkmate", enemy); enemy.LoseHp(enemy.Definition.Boss ? enemy.Hp / 2 : enemy.Hp); } return true;
                case CommandKind.FromTheStart: FromTheStart(n.Count(HandMaxSize)); return true;
                case CommandKind.Catapult: { GainCharge(n); var all = charge; Tell("release", null, all); for (var i = 0; i < enemies.Count; i++) CardBlow(i, all); SpendCharge(); return true; }
                case CommandKind.ReturnHealthy: if (Hp * 2 > Hero.MaxHp) ReturnToHand(); return true;
                case CommandKind.EightGates: { var price = GatePrice; GainStrength(Num.Max(n, Strength)); gatesOpened++; Tell("gate", null, gatesOpened); LoseOwnHp(price); return true; }
                case CommandKind.Fair: Fair(enemy, n); return true;
                case CommandKind.DatesNow: { var today = dates.Where(d => d.Kind != DateKind.Card).ToArray(); if (today.Length > 0) Tell("dates_now", null, today.Length); foreach (var d in today) Keep(d); return true; }
                case CommandKind.SwapPiles: SwapPiles(); return true;
                case CommandKind.Sleep: asleep = true; HeroStatuses.Set(StatusKind.Asleep, 1); return true;
                case CommandKind.ManaSquare: { var more = Big.Positive(Mana * Mana - Mana); if (more > 0) { GainManaOver(more); Tell("mana_square", null, more); } return true; }
                case CommandKind.ChaosHand: ChaosHand(); return true;
                case CommandKind.Rotate: if (hand.Count > 0) DiscardAt(0); return true;
                case CommandKind.FlipUntil: { var heads = 0; while (heads < 40 && FlipCoin()) heads++; Tell(heads > 0 ? "heads" : "coin_tails", null, heads); AddMulti(n * heads); return true; }
                case CommandKind.StealRelic: if (LastHit > 0 && !enemy.Alive) { stolenRelics = Few(stolenRelics + (long)n.Count(100)); Tell("heist", enemy); } return true;
                default: return false;
            }
        }

        // ------------------------------------------------------------------ the numbers of a card
        /// <summary>Damage the card being resolved (or shown) has for what it counts, and what the relics of the lot put on her Ataques.</summary>
        private Big LegendDamage(CardDefinition card, int target)
        {
            Big bonus = Counted(card, Deed.More, target); if (!card.IsAttack) return bonus;
            bonus += Gold / LegendContent.MoneyStep * RelicPower(LegendContent.MoneyPower);
            if (ManaAfter == 0) bonus += RelicPower(LegendContent.CrowFeather, 7);
            if (card.Cost >= 2) bonus += RelicPower(LegendContent.PeakedHat, 6) + RelicPower(LegendContent.HeavySword, 8);
            if (owed > 0) bonus += RelicPower(LegendContent.Iou, 7);
            return bonus + LegendOnBlow();
        }
        /// <summary>What goes on every blow of a card, also on the ones that strike several times.</summary>
        private Big LegendOnBlow() => resolvingCard == null || !resolvingCard.IsAttack ? 0 : Strength * RelicPower(LegendContent.DoubleEdge) + (InForm(Glutton) ? Hero.MaxHp / 20 : 0);
        private Big LegendBlock(CardDefinition card) => Counted(card, Deed.MoreBlock, SelectedEnemy) + (card.Cost >= 2 ? RelicPower(LegendContent.PeakedHat, 4) : 0);
        /// <summary>A number of a card of the hand, as if it were being played.</summary>
        private Big Shown(CardDefinition card, Func<Big> number)
        {
            var saved = resolvingCard; var mask = resolvingMask; resolvingCard = card; resolvingMask = ActiveConditions(card);
            try { return number(); } finally { resolvingCard = saved; resolvingMask = mask; }
        }
        private Big Counted(CardDefinition card, Deed deed, int target)
        {
            if (card.Effects == null) return 0; Big sum = 0;
            for (var i = 0; i < card.Effects.Count; i++)
            {
                var layer = card.Effects[i]; if (layer.Commands.Count == 0 || !Active(layer, resolvingMask)) continue;
                for (var j = 0; j < layer.Commands.Count; j++)
                {
                    var c = layer.Commands[j]; if (c.Kind != CommandKind.Act) continue; var act = LegendRule.Unfold(c.Times); if (act.deed != deed) continue;
                    var enemy = target >= 0 && target < enemies.Count ? enemies[target] : enemies[SelectedEnemy]; if (Holds(act.only, act.value, enemy)) sum += c.Amount * (Metric(act.per, enemy) / act.step);
                }
            }
            return sum;
        }
        /// <summary>What multiplies the blows of this Ataque, besides the Multi and the Críticos (hundredths).</summary>
        private Big LegendForce(CardDefinition card, uint mask)
        {
            Big force = BreakerContent.One; if (card == null || !card.IsAttack) return force;
            var heart = RelicPower(LegendContent.SacredHeart); if (heart > 0) force = force * (BreakerContent.One + (Big)(LegendContent.SacredPercent - BreakerContent.One) * heart) / BreakerContent.One;
            if (attacksPlayed == 0) force *= 1 + RelicPower(LegendContent.OneEye);
            if (card.Effects == null) return force; var saved = resolvingCard; resolvingCard = card;
            foreach (var layer in card.Effects)
                if (Active(layer, mask)) foreach (var c in layer.Commands)
                    if (c.Kind == CommandKind.Act) { var act = LegendRule.Unfold(c.Times); if (act.deed == Deed.Force && Holds(act.only, act.value, enemies[SelectedEnemy])) force = force * c.Amount / 100; }
            resolvingCard = saved; return force;
        }
        /// <summary>Casts the lot adds to the card being played.</summary>
        private int LegendCasts(CardDefinition card)
        {
            var more = 0L;
            if (card.IsAttack)
            {
                more += encoresTurn; if (card.Cost > 0) more += RelicPower(LegendContent.PerfectSight);
                if (skillsInRow >= 2) more += RelicPower(LegendContent.Net);
            }
            if (!pocketUsed && card.Cost == 0 && card.Kind != CardKind.Status) { var pocket = RelicPower(LegendContent.DoublePocket); if (pocket > 0) { pocketUsed = true; more += pocket; } }
            if (fleeting.Contains(card)) more += RelicPower(LegendContent.Puppet);
            if (InForm(Book) && (cardsPlayed + 1) % 4 == 0) more++;
            return Few(more);
        }

        /// <summary>The printed blow of an Ataque has just landed on its target: the others get it too (Piedra de Azufre, Bola de Boliche).</summary>
        private void SpreadBlow(int target, Big damage, Big damageBonus)
        {
            if (damage <= 0 || mirroring || playDepth <= 0 || resolvingCard == null || !resolvingCard.IsAttack || enemies.Count < 2) return;
            if (!HasRelic(LegendContent.Brimstone) && (attackPlayedCombat || !HasRelic(LegendContent.BowlingBall))) return;
            mirroring = true; var hit = LastHit;
            try { for (var i = 0; i < enemies.Count; i++) if (i != target && enemies[i].Alive) DamageFromCard(i, damage, damageBonus); } finally { mirroring = false; LastHit = hit; }
        }
        /// <summary>Rey de los Gatos: a blow of her Ataques lets a fly out.</summary>
        private void Buzz(Big dealt)
        {
            if (!InForm(Cat) || dealt <= 1 || flying || playDepth <= 0 || resolvingCard == null || !resolvingCard.IsAttack) return;
            flying = true; try { HitRandom(dealt / LegendContent.SwarmShare, FlyId); } finally { flying = false; }
        }
        /// <summary>Source of the flies of the Rey de los Gatos.</summary>
        public const string FlyId = "fly";

        // ------------------------------------------------------------------ Strength and Dexterity
        private Big Doubled(Big amount) => InForm(Robot) ? amount * 2 : amount;
        private void GainDexterity(Big amount)
        {
            if (amount <= 0) return; amount = Doubled(amount);
            bonusDexterity = Saturate(bonusDexterity + amount); var scale = RelicPower(LegendContent.Libra); if (scale <= 0) return;
            Strength = Saturate(Strength + amount * scale); HeroStatuses.Add(StatusKind.Strength, amount * scale);
        }
        private void MirrorStrength(Big amount) { var scale = RelicPower(LegendContent.Libra); if (scale > 0 && amount > 0) bonusDexterity = Saturate(bonusDexterity + amount * scale); }
        /// <summary>Tocar Fondo: what she has gained in the fight never goes down.</summary>
        private bool Floored => HasRelic(LegendContent.RockBottom);

        // ------------------------------------------------------------------ cards with a rule of their own
        private void ShowWaiting() { HeroStatuses.Set(StatusKind.SavedMana, nextMana); HeroStatuses.Set(StatusKind.SavedMulti, nextMulti); HeroStatuses.Set(StatusKind.SavedCards, nextDraws); }

        private void SendCard(int target, Big more)
        {
            if (hand.Count == 0) return;
            var card = hand[hand.Count - 1]; hand.RemoveAt(hand.Count - 1); borrowed.Remove(card); exhausted.Add(Behind(card)); jokers.Remove(card); EffectVersion++; Tell("sent", null, 0, card.Name);
            if (card.Kind != CardKind.Status && !card.Id.StartsWith("status_", StringComparison.Ordinal)) return;
            CardBlow(target, more); pendingDraws = Few(pendingDraws + 1L);
        }
        private static readonly CardDefinition[] everyCard = RunContent.Cards.Where(c => c.Kind != CardKind.Status && !c.PlayOnDraw && !UniqueContent.Unplayable(c.Id) && !UniqueContent.IsMaskVariant(c.Id)).ToArray();
        private static readonly CardDefinition[] everyPower = everyCard.Where(c => c.Kind == CardKind.Power && c.Id != "m_contrato_de_estrellas" && c.Id != "mg_bancarrota" && c.Id != BreakerContent.Mercenary && !StrategyContent.IsWeapon(c.Id)).ToArray();
        private void GoodNews(int count)
        {
            for (var k = 0; k < count; k++) { var card = everyCard[random.Next(everyCard.Length)].Copy(); card.Origin = -1; fleeting.Add(card); freeTurn.Add(card); Create(card, true); }
            discard.Add(Making(StatusCard(StrategyContent.Wound), "discard")); Tell("good_news", null, count);
        }
        private void DrawUntilCosts()
        {
            for (var k = 0; k < 40 && hand.Count < HandMaxSize; k++)
            {
                var had = hand.Count; DrawCards(1); if (hand.Count <= had) return;
                var last = hand[hand.Count - 1]; if (last.Kind != CardKind.Status && (last.Cost > 0 || UniqueContent.SpendsAllMana(last))) return;
            }
        }
        /// <summary>An order it cannot refuse: what it was going to do next falls on its own side.</summary>
        private void Command(EnemyState enemy)
        {
            if (!enemy.Alive) return; if (enemy.Obeyed) { Tell("obey_no", enemy); return; }
            enemy.Obeyed = true; enemy.Statuses.Set(StatusKind.Obeying, 1); Tell("obey", enemy);
        }
        private bool Obeys(EnemyState enemy)
        {
            if (enemy.Statuses[StatusKind.Obeying] <= 0) return false; enemy.Statuses.Remove(StatusKind.Obeying);
            var intent = enemy.Intent; var blow = intent.Kind == IntentKind.Attack ? enemy.HitDamage(HeroStatuses) * Num.Max(1, intent.Hits) : 0; blow = Num.Max(blow, enemy.MaxHp / 10);
            var others = enemies.Where(e => e != enemy && e.Alive).ToArray(); if (others.Length == 0) others = new[] { enemy };
            foreach (var other in others) Tell("obeyed", other, other.Damage(blow), enemy.Definition.Name);
            return true;
        }
        private void KingsWill()
        {
            Tell("kings_will");
            foreach (var enemy in enemies)
            {
                if (!enemy.Alive || enemy.Definition.Boss || enemy.Definition.Elite || enemy.Hp >= Hp * 2) continue;
                if (enemy.Hp * 2 <= Hp) { enemy.LoseHp(enemy.Hp); continue; }
                if (enemy.Intent != null) enemy.Intent = EnemyPatterns.Stunned(enemy.Floor);
            }
        }
        private void RandomPower(string told)
        {
            var card = everyPower[random.Next(everyPower.Length)].Copy(); card.Origin = -1; powers.Add(card); EnsureTarget(); var saved = resolvingCard; var mask = resolvingMask;
            resolvingCard = card; resolvingMask = 1u; if (card.Effects != null) ResolveNumeric(card, SelectedEnemy, 1u); resolvingCard = saved; resolvingMask = mask; Tell(told, null, 0, card.Name); EffectVersion++;
        }
        private void MirrorDeck()
        {
            var models = draw.Where(Changeable).Take(100).ToArray();
            foreach (var model in models) { var copy = Hatched(model.Copy()); copy.Origin = -1; fleeting.Add(copy); draw.Insert(random.Next(draw.Count + 1), copy); }
            Tell("mirror_deck", null, models.Length); EffectVersion++;
        }
        private void FromTheStart(int cards)
        {
            var back = hpAtTurn.Count > 0 ? Num.Min(hpAtTurn[0], Hero.MaxHp) : Hp; if (back > Hp) { Mended = Saturate(Mended + back - Hp); Hp = back; }
            foreach (var pile in new[] { hand, discard, exhausted }) { draw.AddRange(pile.Where(c => !fleeting.Contains(c))); if (!ReferenceEquals(pile, exhausted)) pile.Clear(); else pile.RemoveAll(c => !fleeting.Contains(c)); }
            foreach (var weapon in equipped) draw.Remove(weapon); ashSeen = exhausted.Count; pyreSeen = exhausted.Count;
            jokers.Clear(); Shuffle(); Tell("from_the_start", null, Hp); DrawCards(cards); EffectVersion++;
        }
        private void Fair(EnemyState enemy, Big n)
        {
            var prize = random.Next(4);
            if (prize == 0) { if (enemy.Alive) enemy.Damage(n); } else if (prize == 1) GainEffectBlock(n); else if (prize == 2) GainManaOver(2); else pendingDraws = Few(pendingDraws + 2L);
            Tell("fair", null, prize < 2 ? n : 2, new[] { "de daño", "de escudo", "de maná", "cartas" }[prize]);
        }
        private void SwapPiles()
        {
            var self = resolvingCard; var next = discard.Where(c => !ReferenceEquals(c, self)).Reverse().Take(HandMaxSize).ToList(); var gone = hand.ToList(); foreach (var card in next) discard.Remove(card);
            foreach (var card in gone) { (borrowed.Remove(card) ? exhausted : discard).Add(Behind(card)); jokers.Remove(card); }
            hand.Clear(); hand.AddRange(next); drawnToHand += next.Count; Tell("swap_piles", null, next.Count); EffectVersion++;
        }
        private void ChaosHand()
        {
            var pool = RunContent.ForHero(Hero.Kind).Where(c => !UniqueContent.Unplayable(c.Id) && !c.PlayOnDraw).ToArray(); var changed = 0;
            for (var i = 0; i < hand.Count; i++)
            {
                var card = hand[i]; if (!Changeable(card)) continue; var other = pool[random.Next(pool.Length)].Copy(); if (card.Upgraded) other = other.Upgrade().Copy(); if (card.Chroma != ChromaKind.None) other = other.WithChroma(card.Chroma);
                other.Origin = -1; Transformed(other); Become(card, other); freeTurn.Add(other); changed++;
            }
            Tell("chaos_hand", null, changed);
        }
        private void CopyLeft(int count)
        {
            var model = hand.FirstOrDefault(Changeable); if (model == null) { Tell("no_options"); return; }
            for (var k = 0; k < count; k++) ForgeCopy(model, "forge_copy", true);
        }
        /// <summary>Ley del Ciclo: cards that had left the fight come back to the hand.</summary>
        private void Raise(int count, string by)
        {
            for (var k = 0; k < count && hand.Count < HandMaxSize; k++)
            {
                var options = Enumerable.Range(0, exhausted.Count).Where(i => Changeable(exhausted[i]) && !fleeting.Contains(exhausted[i])).ToArray(); if (options.Length == 0) return;
                var at = options[random.Next(options.Length)]; var card = exhausted[at]; exhausted.RemoveAt(at); ashSeen = Num.Min(ashSeen, exhausted.Count); pyreSeen = Num.Min(pyreSeen, exhausted.Count); freeTurn.Add(card); hand.Add(card); drawnToHand++; Tell("cycle", null, 0, card.Name);
            }
        }

        // ------------------------------------------------------------------ hooks: the fight begins
        /// <summary>What the relics do as the fight begins (the Caja de Música does it again).</summary>
        private void StartRelicsLegend()
        {
            Wake(When.FightStart);
            for (var k = 0; k < RelicPower(LegendContent.RoyalEye); k++) { var strongest = enemies.Where(e => e.Alive && !e.Obeyed).OrderByDescending(e => e.Hp).FirstOrDefault(); if (strongest != null) Command(strongest); }
            for (var k = 0; k < RelicPower(LegendContent.DevilFruit); k++) RandomPower("devil_fruit");
            var stars = RelicPower(LegendContent.Tricorne); if (stars > 0) { captains += stars; ShowRanks(); Tell("lg_captains", null, stars, "Tricornio del General"); }
        }
        /// <summary>The first turn begins too, for what acts at the start of every turn.</summary>
        private void OpenLegend() { if (forms != 0) { HeroStatuses.Set(StatusKind.Form, Forms.Count()); foreach (var form in Forms) Tell("form", null, 0, form.Form); } Wake(When.TurnStart); DoubleRage(); }
        private void OpenHandLegend()
        {
            for (var k = 0; k < RelicPower(LegendContent.ThreeEyes); k++)
            {
                var options = Enumerable.Range(0, hand.Count).Where(i => Changeable(hand[i]) && !hand[i].IsFusion && hand[i].NumberScale == 100 && HasNumbers(hand[i])).ToArray(); if (options.Length == 0) break;
                var at = options[random.Next(options.Length)]; var big = hand[at].Scaled(200); Tell("three_eyes", null, 0, big.Name); ReplaceInHand(at, big);
            }
            for (var k = 0; k < RelicPower(LegendContent.ForbiddenScroll); k++) { var best = hand.Where(Changeable).OrderByDescending(c => c.Rarity).ThenByDescending(c => c.Cost).FirstOrDefault(); if (best != null) ForgeCopy(best, "forbidden_scroll", true); }
        }

        // ------------------------------------------------------------------ hooks: play
        private void AfterPlayLegend(CardDefinition card, PlayResult result, bool forged)
        {
            if (live == null && forms == 0 && !anyLegend) { CountKind(card); return; }
            if (card.Kind != CardKind.Status) kindsPlayed.Add(card.Id);
            if (!firstPlayed) { firstPlayed = true; FirstCard(card); }
            CountKind(card);
            Wake(When.Card);
            if (card.IsAttack) Wake(When.Attack); else if (card.Kind == CardKind.Skill) Wake(When.Skill); else if (card.Kind == CardKind.Power) Wake(When.PowerCard);
            if (card.Kind != CardKind.Status) { if (card.Cost == 0 && !UniqueContent.SpendsAllMana(card)) Wake(When.Free); else if (card.Cost >= 2) Wake(When.Dear); }
            if (result.Combo) for (var k = 0; k < Num.Min(20, result.Casts); k++) Wake(When.Combo);
            if (card.Chroma != ChromaKind.None) Wake(When.GoldenCard);
            if (forged) Wake(When.Forged);
            if (live != null && card.Kind != CardKind.Attack) foreach (var list in live) if (list != null) foreach (var line in list) line.Fresh = false;
            ForkWand(card); PlayTwins(card); FlushDraws(); SpinTop();
        }
        private void CountKind(CardDefinition card) { if (card.IsAttack) { attacksCombat = Few(attacksCombat + 1L); skillsInRow = 0; } else if (card.Kind == CardKind.Skill) skillsInRow++; else skillsInRow = 0; }
        /// <summary>Some relic with a rule of its own is in the fight.</summary>
        private bool anyLegend;
        private void FlushDraws() { for (var guard = 0; pendingDraws > 0 && guard < 20; guard++) { var n = pendingDraws; pendingDraws = 0; DrawCards(n); } }
        /// <summary>Peonza Eterna: an empty hand is never empty for long.</summary>
        private void SpinTop()
        {
            var top = RelicPower(LegendContent.Top); if (top <= 0 || hand.Count > 0 || Finished || Pick != null || asked.Count > 0) return;
            DrawCards(top); FlushDraws(); if (hand.Count > 0) Tell("top", null, hand.Count);
        }
        private void FirstCard(CardDefinition card)
        {
            if (!Changeable(card)) return;
            for (var k = 0; k < RelicPower(LegendContent.CopyEye); k++) ForgeCopy(card, "copy_eye", true);
            if (InForm(Ninja)) for (var k = 0; k < 2; k++) ForgeCopy(card, "shadow", true);
        }
        /// <summary>Varita de Dos Puntas: the first element of the turn brings another one behind.</summary>
        private void ForkWand(CardDefinition card)
        {
            var wand = RelicPower(LegendContent.PrismWand, 2); if (wand <= 0 || wandUsed || card.Effects == null || Finished) return; var first = card.Effects.FirstOrDefault(l => l.Element.HasValue && l.Stacks > 0); if (first == null) return;
            wandUsed = true; EnsureTarget(); var other = (ElementKind)(((int)first.Element.Value + 1 + random.Next(3)) % 4); Tell("forked", Target, wand, ElementNames[(int)other]); ApplyElement(SelectedEnemy, other, wand);
        }
        /// <summary>Pareja de Langostas: the ones like the card just played go with it.</summary>
        private void PlayTwins(CardDefinition card)
        {
            if (!HasRelic(LegendContent.Lobsters) || Finished || card.Kind == CardKind.Status) return;
            for (var i = 0; i < hand.Count && !Finished;)
            {
                if (hand[i].Id != card.Id || freePlays >= MaxFreePlays) { i++; continue; }
                var twin = hand[i]; hand.RemoveAt(i); var leaves = LeavesFight(twin); if (twin.Kind == CardKind.Power) powers.Add(twin); else (leaves ? exhausted : discard).Add(Behind(twin)); borrowed.Remove(twin); jokers.Remove(twin);
                Tell("lobsters", null, 0, twin.Name); PlayFree(twin, 0); CountKind(twin);
            }
            HandleEnemyDeaths(); EnsureTarget();
        }
        /// <summary>The cards that change by being played, wherever they went.</summary>
        private void GrowLegend(CardDefinition card)
        {
            var bounty = bountyKills; bountyKills = 0;
            if (bounty > 0)
            {
                if (card.Origin >= 0) bounties[card.Origin] = Few((bounties.TryGetValue(card.Origin, out var before) ? before : 0L) + bounty);
                ReplaceAnywhere(card, card.WithExtraDamage(LegendContent.BountyDamage * bounty)); return;
            }
            var grow = UniqueContent.AmountOf(card, CommandKind.GrowSelf);
            if (grow > 100)
            {
                var (damage, block) = (PrintedDamage(card), PrintedOf(card).block); var bigger = card; if (damage > 0) bigger = bigger.WithExtraDamage(damage * (grow - 100) / 100); if (block > 0) bigger = bigger.WithExtraBlock(block * (grow - 100) / 100);
                ReplaceAnywhere(card, bigger); Tell("grown", null, damage > 0 ? PrintedDamage(bigger) : PrintedOf(bigger).block, card.Name); return;
            }
            if (!UniqueContent.Has(card, CommandKind.Fibonacci)) return;
            var now = PrintedDamage(card); var last = sequence.TryGetValue(card, out var known) ? known : now / 2; sequence.Remove(card); var after = card.WithExtraDamage(last); sequence[after] = now; ReplaceAnywhere(card, after); Tell("grown", null, now + last, card.Name);
        }

        // ------------------------------------------------------------------ hooks: life
        /// <summary>What a blow of an enemy becomes before it lands (Manto Sagrado, Oblea).</summary>
        private Big LegendIncoming(Big damage)
        {
            if (damage <= 0) return damage;
            if (!mantleUsed && HasRelic(LegendContent.Mantle)) { mantleUsed = true; Tell("mantle", null, damage); return 0; }
            for (var k = 0; k < Num.Min(8, RelicPower(LegendContent.Wafer)); k++) damage -= damage / 4;
            return damage;
        }
        /// <summary>An enemy took life from her.</summary>
        private void HurtLegend(Big lost)
        {
            if (lost <= 0) return; Wake(When.Hurt, lost);
            var sword = RelicPower(LegendContent.Sword, LegendContent.SwordChance); if (sword <= 0 || Hp <= 1 || random.Next(100) >= sword) return;
            Hp = 1; Tell("sword");
        }
        /// <summary>What stands between a fatal blow and the end, before the relics that are used up.</summary>
        private bool LegendRevive()
        {
            if (!collarUsed && HasRelic(LegendContent.CatCollar)) { collarUsed = true; Hp = 1; Tell("cat_collar"); return true; }
            if (HasRelic(LegendContent.SoulGem) && ManaMaximum > 1) { manaMaximum -= 1; Mana = Num.Min(Mana, ManaMaximum); Hp = Num.Max(1, Hero.MaxHp / 4 * RelicPower(LegendContent.SoulGem)); Hp = Num.Min(Hp, Hero.MaxHp); Tell("soul_gem", null, ManaMaximum); return true; }
            if (!relicsByTag.TryGetValue(LegendContent.DeadCat, out var cats)) return false;
            foreach (var cat in cats) if (cat.Active) { cat.SpendLife(LegendContent.NineLives); Hp = Num.Max(1, Hero.MaxHp / 2); Tell("nine_lives", null, LegendContent.NineLives * cat.Multiplier - cat.TimesTriggered); return true; }
            return false;
        }

        // ------------------------------------------------------------------ hooks: turns
        private void EndTurnLegend()
        {
            if (live != null) Wake(When.TurnEnd);
            var couch = RelicPower(LegendContent.Couch); if (couch > 0 && kindsPlayed.Count >= 6) { manaMaximum = Saturate(manaMaximum + couch); Tell("couch", null, couch); }
            if (cardsPlayed >= LegendContent.CupCards && HasRelic(LegendContent.Cups) && !Finished) { extraTurns++; Tell("hundred_cups"); }
            encoresTurn = 0; HeroStatuses.Remove(StatusKind.SecondGear); noHealing = false; mantleUsed &= (Turn - 1) % LegendContent.MantleTurns != 0; kindsPlayed.Clear();
        }
        /// <summary>The enemies are done: what lasted until now is over.</summary>
        private void EndPromisesLegend() { asleep = false; HeroStatuses.Remove(StatusKind.Asleep); libero = 0; HeroStatuses.Remove(StatusKind.Libero); }
        private void StartTurnLegend()
        {
            benderUsed = pocketUsed = wandUsed = firstPlayed = false; skillsInRow = 0; if (live != null) foreach (var list in live) if (list != null) foreach (var line in list) line.UsedTurn = 0;
            if (nextMana > 0) { GainManaOver(nextMana); Tell("saved_mana", null, nextMana); nextMana = 0; }
            if (nextMulti > 0) { AddMulti(nextMulti); nextMulti = 0; }
            if (nextDraws > 0) { pendingDraws = Few((long)pendingDraws + nextDraws); nextDraws = 0; }
            ShowWaiting();
            if (Turn == 4 && HasRelic(LegendContent.TimeShield) && HpLostCombat > 0) { var had = Hp; Hp = Num.Min(Hero.MaxHp, Hp + HpLostCombat); if (Hp > had) { Mended = Saturate(Mended + Hp - had); Tell("time_shield", null, Hp - had); } }
            Wake(When.TurnStart); DoubleRage();
        }
        private void DoubleRage() { if (!InForm(Demon)) return; var more = Num.Max(2, Strength); GainStrength(more); Tell("lg_strength", null, more, LegendContent.Families[Demon].Form); }
        private void AfterHandLegend() { if (live != null) Wake(When.Hand); FlushDraws(); SpinTop(); }

        private void CloneLegend(CombatState copy, Dictionary<EnemyState, EnemyState> map)
        {
            if (live != null) { copy.live = new List<LiveRule>[Moments]; for (var i = 0; i < Moments; i++) if (live[i] != null) copy.live[i] = live[i].Select(l => l.Copy()).ToList(); }
            copy.memorized = new HashSet<CardDefinition>(memorized); copy.kindsPlayed = new HashSet<string>(kindsPlayed); copy.sequence = new Dictionary<CardDefinition, Big>(sequence); copy.bounties = new Dictionary<int, int>(bounties);
        }
    }
}
