using System;
using System.Collections.Generic;
using System.Linq;

namespace LastWish.Domain
{
    public enum DateKind { Comet, Mana, Block, Meteor, Card, Multi }

    /// <summary>Cita: something that will happen when one of the hero's next turns begins.</summary>
    public readonly struct Appointment
    {
        public DateKind Kind { get; }
        /// <summary>Turns left (1: when the next turn begins).</summary>
        public int Turns { get; }
        public Big Amount { get; }
        /// <summary>The enemy a comet falls on ("" for the others).</summary>
        public string EnemyId { get; }
        /// <summary>The card the Reloj de Cuco took (it is played for free on its day).</summary>
        public CardDefinition Card { get; }
        public Appointment(DateKind kind, int turns, Big amount, string enemyId = "", CardDefinition card = null)
        { Kind = kind; Turns = turns; Amount = amount; EnemyId = enemyId ?? ""; Card = card; }
        internal Appointment Sooner(int turns) => new Appointment(Kind, Turns - turns, Amount, EnemyId, Card);
    }

    /// <summary>
    /// Rules of <see cref="StrategyContent"/>: El Mago's Página, Citas, winter, wild magic and mana debt, the Bestia, the Acaparador and the
    /// hooks every one of those strategies uses. The weapons, Heridas, Carga and Soldados are in CombatState.Arms.cs, the false copies and
    /// the cards that ask the player to choose in CombatState.Picks.cs. With none of them in the fight every hook is a no-op.
    /// </summary>
    public sealed partial class CombatState
    {
        private List<Appointment> dates = new List<Appointment>();
        /// <summary>Citas already kept this turn, and whether El Día Señalado already made them happen three times.</summary>
        private List<(Appointment date, bool marked)> datesToday = new List<(Appointment, bool)>();
        private List<PageLine> written = new List<PageLine>();
        private HashSet<int> spentInks = new HashSet<int>();
        /// <summary>Cards that became others in this fight and were not played yet (Varita Torcida).</summary>
        private HashSet<CardDefinition> transformed = new HashSet<CardDefinition>();
        /// <summary>Ojo de la Bestia: attacks that cost nothing this turn.</summary>
        private HashSet<CardDefinition> freeTurn = new HashSet<CardDefinition>();
        private List<CardDefinition> knotted = new List<CardDefinition>();
        private Big blizzard, owed, creditLimit, creditUsed;
        private int grimoires, inksPlayed, markedDays, iceAge, wild, reactionsTurn, beast, libraries, wideLibraries, ashSeen, ashTotal, ashPaid;
        private bool bankrupt, tabUsed, snowUsed, mortarUsed, hoarding, struckFrozen, forcedPlay;

        // ------------------------------------------------------------------ what the screen reads
        /// <summary>The Citas that wait, the nearest first.</summary>
        public IReadOnlyList<Appointment> Dates => dates.OrderBy(d => d.Turns).ToList();
        /// <summary>Mana she will pay when her next turn begins.</summary>
        public Big ManaOwed => owed;
        /// <summary>Mana she can still spend without having it this turn (Números Rojos, Bancarrota).</summary>
        public Big CreditLeft => bankrupt ? Big.Infinite : Num.Max(0, creditLimit - creditUsed);
        /// <summary>Owing more than <see cref="StrategyContent.BankruptcyLimit"/> when the turn ends kills her.</summary>
        public bool Bankrupt => bankrupt;
        private Big bankruptLimit;
        /// <summary>What she can owe at the end of a turn without dying (Bancarrota).</summary>
        public Big BankruptLimit => Num.Max(bankruptLimit, StrategyContent.BankruptcyLimit);
        /// <summary>Pieces of the Bestia in the deck when the fight began (5: she is whole).</summary>
        public int BeastPieces => beast;
        /// <summary>Acaparar was played: every card of the reward is hers.</summary>
        public bool HoardsReward => hoarding;
        /// <summary>What the inks wrote in this fight, for the Página of the run, and the places in the deck of the inks used up.</summary>
        public IReadOnlyList<PageLine> WrittenLines => written;
        public IReadOnlyCollection<int> SpentInks => spentInks;
        /// <summary>A card that became another one in this fight and costs less until it is played (Varita Torcida).</summary>
        public bool IsTransformed(CardDefinition card) => card != null && transformed.Contains(card);
        public int TurnReactions => reactionsTurn;

        // ------------------------------------------------------------------ costs and damage
        private bool CostsNothing(CardDefinition card) => freeTurn.Contains(card) || signatures > 0 && fleeting.Contains(card) || beast >= StrategyContent.BeastWhole && StrategyContent.IsBeastPiece(card.Id);
        private int StrategyDiscount(CardDefinition card) => transformed.Count > 0 && transformed.Contains(card) && HasRelic("crooked_wand") ? 99 : 0;

        /// <summary>Números Rojos: while she owes mana (or this card makes her owe it) Vacío is always active.</summary>
        private bool InTheRed(CardDefinition card) => creditLimit > 0 && (owed > 0 || !UniqueContent.SpendsAllMana(card) && CardCost(card) > Mana);
        /// <summary>Mana this card would leave owed (0: she has enough).</summary>
        public Big CreditCost(CardDefinition card) =>
            card == null || UniqueContent.SpendsAllMana(card) || !bankrupt && creditLimit <= 0 ? 0 : Num.Min(CreditLeft, Num.Max(0, CardCost(card) - Mana));

        private bool IsFrozen(int target) => target >= 0 && target < enemies.Count && enemies[target].Alive && enemies[target].Statuses[StatusKind.Frozen] > 0;

        /// <summary>Extra damage of the card being resolved (or shown): ice, interests, the Carga, twins, the axe, the lead knuckles.</summary>
        private Big StrategyDamage(CardDefinition card, int target)
        {
            if (card == null) return 0;
            Big bonus = 0;
            if (card.IsAttack)
            {
                if (IsFrozen(target)) bonus += UniqueContent.TotalOf(card, CommandKind.IceBite) + RelicPower("ice_tip", StrategyContent.IceTip);
                if (card.Cost >= StrategyContent.AxeCost || spentMana >= StrategyContent.AxeCost && UniqueContent.SpendsAllMana(card)) bonus += ArmWorth(StrategyContent.Axe);
                bonus += LeadKnuckles(card);
                var arm = UniqueContent.AmountOf(card, CommandKind.HeavyArm); if (arm > 1) bonus += Strength * (arm - 1);   // Gran Golpe
            }
            if (owed > 0) bonus += UniqueContent.TotalOf(card, CommandKind.Interest) * owed;
            if (charge > 0 && UniqueContent.Has(card, CommandKind.ReleaseCharge)) bonus += charge * 2;
            if (UniqueContent.Has(card, CommandKind.Twins)) bonus += UniqueContent.TotalOf(card, CommandKind.Twins) * Twins(card);
            return bonus + BreakerDamage(card) + LegendDamage(card, target);
        }

        // ------------------------------------------------------------------ commands
        private bool ExecuteStrategy(CardCommand command, EnemyState enemy, int target)
        {
            var n = command.Amount;
            switch (command.Kind)
            {
                case CommandKind.ReadPage: ReadPage(target); return true;
                case CommandKind.Ink: WriteInk(n.Count()); return true;
                case CommandKind.LivingGrimoire: grimoires++; OpenGrimoire(); return true;
                case CommandKind.DateMana: AddDate(new Appointment(DateKind.Mana, command.Times, n)); return true;
                case CommandKind.DateBlock: AddDate(new Appointment(DateKind.Block, command.Times, n)); return true;
                case CommandKind.DateMeteor: AddDate(new Appointment(DateKind.Meteor, command.Times, n)); return true;
                case CommandKind.AdvanceDates: AdvanceDates(); return true;
                case CommandKind.DoubleDates: DoubleDates(); return true;
                case CommandKind.MarkedDay: markedDays++; return true;
                case CommandKind.IceBite: if (struckFrozen) pendingDraws++; return true;   // its damage is in StrategyDamage
                case CommandKind.Shatter: ShatterIce(enemy, n); return true;
                case CommandKind.EternalBlizzard: blizzard = Saturate(blizzard + n); for (var i = 0; i < enemies.Count; i++) ApplyElement(i, ElementKind.Water, Charged(ElementKind.Water, n)); return true;
                case CommandKind.IceAge:
                    iceAge++; SpreadIceAge();
                    foreach (var e in enemies) Freeze(e, 1 + (e.Definition.Boss || e.Definition.Elite ? 0 : RelicPower("frost_crystal"))); return true;
                case CommandKind.BrokenSpell: return true;   // it is rewritten when drawn
                case CommandKind.Polymorph: Polymorph(target); return true;
                case CommandKind.CrazyNumbers: CrazyNumbers(Or(n, 3).Count(100)); return true;
                case CommandKind.WildMagic: wild++; return true;
                case CommandKind.ManaOver: GainManaOver(n); return true;
                case CommandKind.Credit: GainManaOver(n + StrategyContent.CreditGift * (command.Times - 1)); Owe(n); return true;
                case CommandKind.Interest: case CommandKind.Twins: return true;   // StrategyDamage
                case CommandKind.RedNumbers: creditLimit = Saturate(creditLimit + n); return true;
                case CommandKind.Seize: var due = Saturate(n * owed); Tell("seize", null, due); owed = 0; HeroStatuses.Remove(StatusKind.ManaDebt); RawArea(due); return true;
                case CommandKind.Bankruptcy: bankrupt = true; bankruptLimit = Num.Max(bankruptLimit, Or(n, StrategyContent.BankruptcyLimit)); return true;
                case CommandKind.EyeDraw: EyeDraw(n.Count(HandMaxSize)); return true;
                case CommandKind.HoardBlock: GainEffectBlock(startingDeckSize / Num.Max(1, n)); return true;
                case CommandKind.CardTower: HeroHit(target, Or(n, 2) * startingDeckSize); return true;
                case CommandKind.HoardReward: hoarding = true; HeroStatuses.Set(StatusKind.Hoarding, 1); return true;
                case CommandKind.InfiniteLibrary: if (n < StrategyContent.LibraryCards) wideLibraries++; else libraries++; return true;
                default: return ExecuteArms(command, enemy, target) || ExecutePicks(command, enemy);
            }
        }

        // ------------------------------------------------------------------ El Grimorio
        private IEnumerable<CardDefinition> AllPiles() => hand.Concat(draw).Concat(discard).Concat(exhausted);
        /// <summary>There is a Página somewhere in the fight with room for a line.</summary>
        public bool CanWrite => AllPiles().Any(c => c.Id == StrategyContent.Page && StrategyContent.Lines(c).Count < StrategyContent.PageLines);

        /// <summary>A Tinta: its line goes at the bottom of every Página of the fight, and of the run's when it is over.</summary>
        private void WriteInk(int code)
        {
            if (!CanWrite) { GainEffectBlock(StrategyContent.DryInkBlock); Tell("dry_ink"); return; }
            var line = code == (int)PageLine.Fire || code == (int)PageLine.FirePlus ? (PageLine)(code + (int)(lastElement ?? ElementKind.Fire)) : (PageLine)code;
            var times = inksPlayed++ == 0 ? 1 + RelicPower("double_inkwell") : 1;
            for (var k = 0; k < Num.Min(times, StrategyContent.PageLines); k++)
            {
                foreach (var page in AllPiles().Where(c => c.Id == StrategyContent.Page).ToArray())
                { var longer = StrategyContent.Write(page, line); if (!ReferenceEquals(longer, page)) ReplaceAnywhere(page, longer); }
                written.Add(line);
            }
            if (resolvingCard != null && resolvingCard.Origin >= 0) spentInks.Add(resolvingCard.Origin);
            Tell("ink", null, times, StrategyContent.LineText(line));
        }

        /// <summary>The Página does what is written on it, line by line; an Eco does again everything above it.</summary>
        private void ReadPage(int target)
        {
            var lines = StrategyContent.Lines(resolvingCard);
            if (lines.Count == 0) return;
            Tell("page", null, StrategyContent.Readings(lines));
            pencil = RelicPower("magic_pencil", BreakerContent.PencilStep * (lines.Count - 1)); ReadLines(lines, lines.Count, ref target); pencil = 0;
        }

        private int pencil;   // Lápiz Mágico: what every line has on top of its number
        private void ReadLines(List<PageLine> lines, int until, ref int target)
        {
            for (var i = 0; i < until; i++)
            {
                if (enemies.All(e => !e.Alive)) return;
                if (!enemies[target].Alive) { EnsureTarget(); target = SelectedEnemy; }
                switch (lines[i])
                {
                    case PageLine.Red: case PageLine.RedPlus: enemies[target].Damage((lines[i] == PageLine.Red ? StrategyContent.RedInkDamage : StrategyContent.BetterRedInk) + pencil); break;
                    case PageLine.Silver: pendingDraws = Num.Min(HandMaxSize, pendingDraws + 1); break;
                    case PageLine.Invisible: break;   // the cost of the card
                    case PageLine.Echo: ReadLines(lines, i, ref target); break;
                    default:
                        var strong = lines[i] >= PageLine.FirePlus; var element = (ElementKind)((int)lines[i] - (int)(strong ? PageLine.FirePlus : PageLine.Fire)); lastElement = element;
                        ApplyElement(target, element, Charged(element, (strong ? StrategyContent.BetterElementInk : StrategyContent.ElementInkStacks) + pencil)); break;
                }
            }
        }

        /// <summary>Grimorio Viviente without a Página: a blank one for this fight.</summary>
        private void OpenGrimoire()
        {
            if (hand.Count >= HandMaxSize || AllPiles().Any(c => c.Id == StrategyContent.Page)) return;
            var page = Hatched(StrategyContent.Cards.First(c => c.Id == StrategyContent.Page).Copy()); page.Origin = -1; hand.Add(page); drawnToHand++; EffectVersion++;
        }

        /// <summary>Grimorio Viviente: any card that costs something makes the Página read itself.</summary>
        private void WakeGrimoire(CardDefinition card)
        {
            if (grimoires <= 0 || card.Id == StrategyContent.Page || Num.Max(card.Cost, spentMana) < 1) return;
            for (var k = 0; k < grimoires && !Finished; k++)
            {
                var page = AllPiles().Where(c => c.Id == StrategyContent.Page).OrderByDescending(c => StrategyContent.Lines(c).Count).FirstOrDefault();
                if (page == null) return;
                Tell("grimoire"); PlayFree(page, Mana);
            }
        }

        // ------------------------------------------------------------------ Relojería
        private void AddDate(Appointment date)
        {
            if (dates.Count >= StrategyContent.MaxDates)   // a full diary: it joins the Cita of its kind that is nearest in time
            {
                var same = -1;
                for (var i = 0; i < dates.Count; i++)
                    if (dates[i].Kind == date.Kind && dates[i].Card == null && date.Card == null && dates[i].EnemyId == date.EnemyId
                        && (same < 0 || Math.Abs(dates[i].Turns - date.Turns) < Math.Abs(dates[same].Turns - date.Turns))) same = i;
                if (same >= 0) dates[same] = new Appointment(date.Kind, dates[same].Turns, dates[same].Amount + date.Amount, date.EnemyId);
                return;
            }
            dates.Add(date); ShowDates();
            if (starry || date.Kind == DateKind.Card || !HasRelic(LegendContent.StarMap)) return;   // Mapa Estelar: it happens now as well
            starry = true; try { for (var k = 0; k < RelicPower(LegendContent.StarMap); k++) Keep(date); } finally { starry = false; }
        }

        private void ShowDates()
        {
            HeroStatuses.Set(StatusKind.Dates, dates.Count);
            foreach (var enemy in enemies)
            {
                var near = 0;
                foreach (var d in dates) if (d.Kind == DateKind.Comet && d.EnemyId == enemy.Id && (near == 0 || d.Turns < near)) near = d.Turns;
                enemy.Statuses.Set(StatusKind.Comet, near);
            }
            EffectVersion++;
        }

        private void DoubleDates()
        {
            foreach (var d in dates.ToArray())
            {
                if (d.Card == null) { AddDate(d); continue; }
                var copy = d.Card.Copy(); copy.Origin = -1; fleeting.Add(copy); AddDate(new Appointment(d.Kind, d.Turns, d.Amount, d.EnemyId, copy));
            }
            Tell("double_dates", null, dates.Count);
        }

        /// <summary>Every Cita is one turn closer; the ones whose day it is happen.</summary>
        private void AdvanceDates()
        {
            if (dates.Count == 0) return;
            var due = new List<Appointment>(); var waiting = new List<Appointment>();
            foreach (var d in dates) { var near = d.Sooner(1); (near.Turns <= 0 ? due : waiting).Add(near); }
            dates = waiting; ShowDates();
            if (due.Count == 0) return;
            var marked = markedDays > 0 && datesToday.Count + due.Count >= StrategyContent.MarkedDates;
            if (marked)
            {
                Tell("marked_day", null, datesToday.Count + due.Count);
                var before = datesToday.ToArray();   // the ones already kept today get what they missed
                for (var i = 0; i < before.Length; i++) if (!before[i].marked) { datesToday[i] = (before[i].date, true); for (var k = 0; k < 2 * markedDays; k++) Keep(before[i].date); }
            }
            foreach (var d in due)
            {
                datesToday.Add((d, marked));
                for (var k = 0; k < (marked ? 1 + 2 * markedDays : 1); k++) Keep(d);
                if (d.Kind == DateKind.Card) Land(d.Card);
                AfterDate(d);
            }
        }

        /// <summary>What a Cita does on its day.</summary>
        private void Keep(Appointment d)
        {
            if (Finished) return; var worth = Multiplied(d.Amount, dateForce);   // Segunda Manecilla
            switch (d.Kind)
            {
                case DateKind.Comet:
                    var enemy = enemies.FirstOrDefault(e => e.Id == d.EnemyId && e.Alive);
                    if (enemy == null) { var alive = enemies.Where(e => e.Alive).ToArray(); enemy = alive[random.Next(alive.Length)]; }
                    Tell("comet", enemy, enemy.Damage(worth)); break;
                case DateKind.Mana: GainManaOver(worth); pendingDraws = Few((long)pendingDraws + worth.Count(HandMaxSize)); Tell("date_mana", null, worth); break;
                case DateKind.Block: GainEffectBlock(worth); Tell("date_block", null, worth); break;
                case DateKind.Meteor: Tell("date_meteor", null, worth); RawArea(worth, "date_meteor"); break;
                case DateKind.Multi: Tell("date_multi", null, worth); TimesMulti(worth); break;
                case DateKind.Card: Tell("date_card", null, 0, d.Card.Name); if (StrategyContent.IsWeapon(d.Card.Id) && !equipped.Contains(d.Card)) discard.Add(d.Card); PlayFree(d.Card, Hero.MaxMana); break;
            }
            AddBlock(RelicPower("stained_planner", StrategyContent.PlannerBlock)); Wake(When.Date);
        }

        /// <summary>A card played by the clock goes where it would have gone from the hand.</summary>
        private void Land(CardDefinition card)
        {
            if (equipped.Contains(card)) return;
            if (card.Kind == CardKind.Power) powers.Add(card); else (CardFusion.Exhausts(card) || fleeting.Contains(card) ? exhausted : discard).Add(card);
        }

        // ------------------------------------------------------------------ Invierno
        /// <summary>Everything that freezes an enemy passes here (Ventisca Eterna wets the others).</summary>
        private void Freeze(EnemyState enemy, Big stacks)
        {
            if (!enemy.Alive || stacks <= 0) return;
            var before = enemy.Statuses[StatusKind.Frozen]; enemy.Statuses.Add(StatusKind.Frozen, stacks); enemy.Brittle = RelicPower("frost_crystal");
            if (before > 0) return;
            Frosted(enemy); Wake(When.Freeze, stacks, enemy); if (blizzard <= 0) return;
            Tell("blizzard", enemy);
            for (var i = 0; i < enemies.Count; i++) if (enemies[i] != enemy) ApplyElement(i, ElementKind.Water, Charged(ElementKind.Water, blizzard));
        }

        private void ShatterIce(EnemyState enemy, Big percent)
        {
            if (!enemy.Alive || enemy.Sheltered || enemy.Statuses[StatusKind.Frozen] <= 0 && !forcedPlay) return;
            if (enemy.Definition.Boss || enemy.Definition.Elite) percent = percent * StrategyContent.BigShatterPercent / 50;   // half of what the others lose
            enemy.Statuses.Remove(StatusKind.Frozen);
            enemy.Struck = true; Tell("shatter", enemy, enemy.LoseHp(Saturate((enemy.MaxHp * percent + 99) / 100)));
        }

        private void SpreadIceAge() { foreach (var enemy in enemies) enemy.IceAge = iceAge > 0; }

        /// <summary>Muñeco de Nieve: an enemy lost its action to the ice.</summary>
        private void NoteLostAction()
        {
            if (snowUsed || !HasRelic("snowman")) return;
            snowUsed = true; pendingDraws = Few(pendingDraws + RelicPower("snowman")); Tell("snowman", null, RelicPower("snowman"));
        }

        // ------------------------------------------------------------------ Magia Salvaje
        private void Transformed(CardDefinition card) { if (HasRelic("crooked_wand")) transformed.Add(card); }

        /// <summary>Hechizo Roto: drawn, it is another spell (three different effects; four when upgraded).</summary>
        private CardDefinition Rewrite(CardDefinition spell)
        {
            var count = Num.Max(1, UniqueContent.AmountOf(spell, CommandKind.BrokenSpell).Count(8)); if (count < StrategyContent.WildEffects) count = StrategyContent.WildEffects;
            var pool = Enumerable.Range(0, 8).ToList(); var texts = new List<string>(); var commands = new List<CardCommand>();
            int damage = 0, block = 0, draws = 0, stacks = 0; ElementKind? element = null;
            for (var k = 0; k < count && pool.Count > 0; k++)
            {
                var at = random.Next(pool.Count); var effect = pool[at]; pool.RemoveAt(at);
                switch (effect)
                {
                    case 0: damage = 11; break;
                    case 1: block = 9; break;
                    case 2: draws = 2; break;
                    case 3: commands.Add(new CardCommand(CommandKind.ManaOver, 2)); texts.Add("+2 de maná"); break;
                    case 4: element = (ElementKind)random.Next(4); stacks = 4; texts.Add("aplica 4 de " + ElementNames[(int)element.Value]); break;
                    case 5: commands.Add(new CardCommand(CommandKind.MageArea, 8)); texts.Add("8 de daño a todos"); break;
                    case 6: commands.Add(new CardCommand(CommandKind.Heal, 6)); texts.Add("te curas 6"); break;
                    default: commands.Add(new CardCommand(CommandKind.Strength, 2)); texts.Add("ganas 2 de Fuerza"); break;
                }
            }
            commands.Add(new CardCommand(CommandKind.BrokenSpell, count));   // it remembers how many
            var layer = new EffectLayer(EffectCondition.Always, damage, block, draws, element: element, stacks: stacks, commands: commands.ToArray(), text: string.Join("; ", texts));
            return new CardDefinition(spell.Id, spell.Name, spell.Cost, damage, block, draws, 0, spell.Upgraded, spell.Rarity, spell.ClassId, spell.Theme,
                effects: new[] { layer }, kind: damage > 0 || commands.Any(c => c.Kind == CommandKind.MageArea) ? CardKind.Attack : CardKind.Skill, chroma: spell.Chroma, innate: spell.Innate) { Origin = spell.Origin };
        }

        /// <summary>Polimorfia: another normal enemy of the first floor stands where this one was.</summary>
        private void Polymorph(int target)
        {
            var old = enemies[target];
            if (!old.Alive || old.Definition.Boss || old.Definition.Elite) return;
            var options = EnemyCatalog.FirstFloorNormals.Where(ai => ai != old.Definition.Ai).ToArray();
            var ai2 = options[random.Next(options.Length)];
            var fresh = EnemyCatalog.CreateUnplanned(ai2, 1, old.Id + "_p" + (++summonCounter));
            fresh.PaysGold = old.PaysGold; fresh.Summoned = old.Summoned; fresh.Fresh = true; fresh.IceAge = iceAge > 0; fresh.Sheltered = old.Sheltered;
            foreach (var card in old.Stomach) discard.Add(card);
            foreach (var other in enemies)
            {
                if (other.PartnerId == old.Id) { other.PartnerId = null; other.VengeanceUsed = true; }
                if (other.LinkedTo == old) { other.LinkedTo = null; other.Statuses.Remove(StatusKind.Linked); }
            }
            markedSeen.Remove(old); enemies[target] = fresh; PlanEnemy(fresh); fresh.HpAtTurnStart = fresh.Hp; ShowDates();
            Tell("polymorph", fresh, 0, old.Definition.Name + "|" + fresh.Definition.Name + "|" + old.Id);
        }

        private static bool Changeable(CardDefinition card) => !card.PlayOnDraw && card.Kind != CardKind.Status && !card.Id.StartsWith("status_", StringComparison.Ordinal);

        private void CrazyNumbers(int most)
        {
            for (var i = 0; i < hand.Count; i++) if (Changeable(hand[i])) ReplaceInHand(i, hand[i].Scaled(random.Next(100, 100 * most + 1)));
            Tell("crazy_numbers", null, hand.Count);
        }

        /// <summary>Magia Salvaje: the card just played is another one of the hero's class from now on.</summary>
        private void GoWild(CardDefinition card)
        {
            if (wild <= 0 || card.Kind == CardKind.Power || !Changeable(card) || !hand.Contains(card) && !discard.Contains(card)) return;
            var pool = ClassCards(RunContent.ClassOf(Hero.Kind)).Where(c => c.Id != card.Id && c.Rarity == Num.Min(5, card.Rarity + 1)).ToArray();
            if (pool.Length == 0) return;
            var other = pool[random.Next(pool.Length)]; other = other.Upgrade(); other = other.WithCost(other.Cost - 1);
            if (card.Chroma != ChromaKind.None) other = other.WithChroma(card.Chroma);
            Transformed(other); ReplaceAnywhere(card, other); Tell("wild", null, 0, card.Name + "|" + other.Name);
        }

        // ------------------------------------------------------------------ Números Rojos
        private void Owe(Big mana)
        {
            if (mana <= 0) return;
            owed = Saturate(owed + mana); HeroStatuses.Set(StatusKind.ManaDebt, owed); Tell("owe", null, mana);
            if (tabUsed || !HasRelic("tab_book")) return;
            tabUsed = true; pendingDraws = Few(pendingDraws + RelicPower("tab_book", StrategyContent.TabDraw)); Tell("tab_book", null, RelicPower("tab_book", StrategyContent.TabDraw));
        }

        /// <summary>The mana that is missing for a card, on credit first (what is left is paid with blood).</summary>
        private void PayOnCredit(Big mana) { if (mana <= 0) return; creditUsed = Saturate(creditUsed + mana); Owe(mana); }

        /// <summary>The day after: the debt comes out of the new mana (Pluma de Sangre: out of her veins). What it cannot cover is still owed.</summary>
        private void SettleManaDebt()
        {
            creditUsed = 0;
            if (owed <= 0) return;
            var quill = RelicPower("blood_quill");
            if (quill > 0) { var price = Saturate((owed + quill - 1) / quill); Tell("blood_quill", null, price); owed = 0; LoseOwnHp(price); }
            else { var paid = Num.Min(Mana, owed); Mana -= paid; owed -= paid; Tell("debt_mana", null, paid); }
            HeroStatuses.Set(StatusKind.ManaDebt, owed);
        }

        private void GoBankrupt()
        {
            if (!bankrupt || owed <= BankruptLimit || CannotDie || Invincible || Finished) return;
            Tell("bankrupt", null, owed); hitBlock = Block; fatalExcess = 0; Hp = 0; Revive();
        }

        // ------------------------------------------------------------------ La Bestia, El Acaparador
        private void CountBeast()
        {
            beast = Num.Min(StrategyContent.BeastWhole, draw.Select(c => c.Id).Where(StrategyContent.IsBeastPiece).Distinct().Count() + RelicPower("beast_collar"));
            if (beast < StrategyContent.BeastWakes) return;
            HeroStatuses.Set(StatusKind.Beast, beast); Tell("beast", null, beast);
        }

        /// <summary>The whole Bestia: her pieces come back to the hand.</summary>
        private void PiecesReturn()
        {
            if (beast < StrategyContent.BeastWhole) return;
            foreach (var pile in new[] { discard, draw })
                for (var i = pile.Count - 1; i >= 0 && hand.Count < HandMaxSize; i--)
                    if (StrategyContent.IsBeastPiece(pile[i].Id)) { hand.Add(pile[i]); pile.RemoveAt(i); }
        }

        private void EyeDraw(int count)
        {
            var before = new HashSet<CardDefinition>(hand); DrawCards(count);
            foreach (var card in hand) if (card.IsAttack && !before.Contains(card)) freeTurn.Add(card);
        }

        /// <summary>Urna de Cenizas: one mana for every three cards that left the fight.</summary>
        private void NoteExhausts()
        {
            if (exhausted.Count > ashSeen) ashTotal += exhausted.Count - ashSeen;
            for (var gone = exhausted.Count - ashSeen; gone > 0; gone--) Wake(When.Burn);
            ashSeen = exhausted.Count;
            var won = ashTotal / StrategyContent.AshCards - ashPaid;
            if (won <= 0) return;
            ashPaid += won; var mana = RelicPower("ash_urn", won);
            if (mana > 0) { GainManaOver(mana); pendingDraws = Few(pendingDraws + mana); Tell("ash_urn", null, mana); }
        }

        /// <summary>Disco Rayado: a card played by itself, or once more.</summary>
        private void NoteRepeats(int times) { if (times > 0) AddBlock(times * RelicPower("scratched_record", 6)); }

        // ------------------------------------------------------------------ hooks: play
        /// <summary>Before each cast of a card: whether its target is frozen (the blow itself may wake it).</summary>
        private void BeforeCast(int target) { struckFrozen = IsFrozen(target); aliveAtCast = enemies.Count(e => e.Alive); AimStrike(); }

        /// <summary>Where a played card goes: true when it leaves the fight.</summary>
        private bool LeavesFight(CardDefinition card)
        {
            if (card.Id == "status_espora" || card.Id == "t_daga_oculta" || CardFusion.Exhausts(card) || borrowed.Contains(card)) return true;
            if (StrategyContent.IsInk(card.Id) && (card.Id == BreakerContent.GoldInk ? CanGildPage : CanWrite)) return true;   // written: it is part of the Página now
            return fleeting.Contains(card) && !Reprinted();
        }

        private void AfterPlayStrategy(CardDefinition card)
        {
            transformed.Remove(card); freeTurn.Remove(card); forcedPlay = false;
            FlushWounds();
            if (card.Id != StrategyContent.CheapCopy && Changeable(card)) lastForgeable = card;
            GoWild(card); WakeGrimoire(card); NoteExhausts();
        }

        // ------------------------------------------------------------------ hooks: the fight begins
        /// <summary>Before the first hand: the Bestia, the Página of the Marcapáginas and the numbers of the Espejo de Feria.</summary>
        private void OpenStrategy()
        {
            CountBeast(); Funhouse(); PiecesReturn();
            if (!HasRelic(StrategyContent.Bookmark)) return;
            var at = draw.FindIndex(c => c.Id == StrategyContent.Page);
            if (at >= 0 && hand.Count < HandMaxSize) { hand.Add(draw[at].WithCost(0)); draw.RemoveAt(at); }
        }

        private void Funhouse()
        {
            for (var k = 0; k < RelicPower("funhouse_mirror", 2); k++)
            {
                var pile = draw.Any(c => Changeable(c) && c.NumberScale == 100) ? draw : hand;
                var options = Enumerable.Range(0, pile.Count).Where(i => Changeable(pile[i]) && !pile[i].IsFusion && pile[i].NumberScale == 100 && HasNumbers(pile[i])).ToArray();
                if (options.Length == 0) return;
                var at = options[random.Next(options.Length)]; var big = pile[at].Scaled(300);
                Tell("funhouse", null, 0, big.Name);
                if (pile == hand) ReplaceInHand(at, big); else pile[at] = big;
            }
        }
        private static bool HasNumbers(CardDefinition card) => card.Damage.Value > 0 || card.Block > 0 || card.Draw > 0
            || card.Effects != null && card.Effects.Any(l => l.Stacks > 0 || l.Commands.Any(c => c.Amount > 0 && StrategyContent.HasNumber(c)));

        /// <summary>After the first hand: what the relics take from it or put in it.</summary>
        private void OpenHandStrategy()
        {
            for (var k = 0; k < RelicPower("cuckoo_clock"); k++)
            {
                var options = Enumerable.Range(0, hand.Count).Where(i => Changeable(hand[i]) && PlayBlock(hand[i]) == "").ToArray();
                if (options.Length == 0) break;
                var at = options[random.Next(options.Length)]; var card = hand[at]; hand.RemoveAt(at);
                AddDate(new Appointment(DateKind.Card, StrategyContent.CuckooTurns, 0, "", card)); Tell("cuckoo", null, StrategyContent.CuckooTurns, card.Name); DrawCards(1);
            }
            for (var k = 0; k < RelicPower("fake_bill"); k++)
            {
                var options = draw.Concat(discard).Concat(hand).Where(Changeable).ToArray();
                if (options.Length > 0) ForgeCopy(options[random.Next(options.Length)], "fake_bill", true);
            }
            GainCharge(RelicPower("bandaged_fist", StrategyContent.FistCharge)); AddSoldiers(RelicPower("recruit_drum", 2));
            for (var k = 0; k < RelicPower("twin_scabbard"); k++) Equip(StrategyContent.NewWeapon(random.Next(StrategyContent.WeaponCount)));   // Cinto de Dos Vainas
        }

        /// <summary>Caja de Música: everything the relics did when the fight began, once more.</summary>
        private void PlayMusicBox()
        {
            if (Turn % StrategyContent.MusicTurn != 0) return;
            for (var k = 0; k < RelicPower("music_box"); k++)
            {
                Tell("music_box");
                if (HasRelic("burnt_abacus")) GainManaOver(RelicPower("burnt_abacus", UniqueContent.AbacusMana));
                var mana = Mana; StartRelicEffects(); Mana = Num.Max(Mana, mana);
                OfferPowers(); Funhouse(); OpeningHandRelics(); OpenHandStrategy(); OpenHandLegend();
                DrawCards(RelicPower("silent_boots", 2) + RelicPower("spyglass")); GainManaOver(RelicPower("silent_boots"));
            }
        }

        // ------------------------------------------------------------------ hooks: turns
        /// <summary>End of the hero's turn, before anybody else strikes for her.</summary>
        private void EndTurnStrategy()
        {
            HoldBreath(); SpringCharge(); SoldiersStrike(); CaptainsStrike();
            if (attacksPlayed == 0) AddBlock(RelicPower("student_robe", StrategyContent.StudentBlock));
            heldArms = 0; HeroStatuses.Remove(StatusKind.HeldArm); freeTurn.Clear(); datesToday.Clear();
            GoBankrupt();
        }

        /// <summary>Start of the hero's turn, right after her mana came back.</summary>
        private void StartTurnStrategy()
        {
            snowUsed = mortarUsed = false; reactionsTurn = 0; SpreadIceAge();
            SettleManaDebt(); AdvanceDates();
            if (Turn >= StrategyContent.LanternTurn) AddBlock(RelicPower("vigil_lantern", StrategyContent.LanternBlock));
            foreach (var card in knotted) if (hand.Count < HandMaxSize) hand.Add(card); else discard.Add(card);
            knotted.Clear(); PiecesReturn();
            if (libraries + wideLibraries > 0) pendingDraws = Few(pendingDraws + libraries * Num.Min(StrategyContent.LibraryMax, startingDeckSize / StrategyContent.LibraryCards) + wideLibraries * Num.Min(StrategyContent.LibraryMax, startingDeckSize / StrategyContent.BetterLibraryCards));
            NoteExhausts();
            if (Mana > ManaMaximum) pendingDraws = Few(pendingDraws + RelicPower("firefly_jar", (Mana - ManaMaximum).Count(HandMaxSize)));
        }

        /// <summary>After the new hand is drawn.</summary>
        private void AfterHandStrategy() { LocketDaggers(); PlayMusicBox(); }

        /// <summary>The turn is hers: from now on, who touches an enemy is her.</summary>
        private void SettleTurnStrategy()
        {
            foreach (var enemy in enemies) { enemy.Struck = false; enemy.Fresh = false; }
            NoteReturned();
        }

        private void CloneStrategy(CombatState copy)
        {
            copy.dates = new List<Appointment>(dates); copy.datesToday = new List<(Appointment, bool)>(datesToday); copy.written = new List<PageLine>(written); copy.spentInks = new HashSet<int>(spentInks);
            copy.transformed = new HashSet<CardDefinition>(transformed); copy.freeTurn = new HashSet<CardDefinition>(freeTurn); copy.knotted = new List<CardDefinition>(knotted);
            copy.equipped = new List<CardDefinition>(equipped); copy.everEquipped = new HashSet<CardDefinition>(everEquipped); copy.asked = new Queue<(CommandKind, Big)>(asked);
        }
    }
}
