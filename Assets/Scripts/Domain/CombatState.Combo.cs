using System;
using System.Collections.Generic;
using System.Linq;

namespace LastWish.Domain
{
    /// <summary>
    /// Rules of the cards and relics in <see cref="ComboContent"/>: the conditions of the free cards, the chains, the other ways to win
    /// a fight and the effects that multiply. What they do by themselves is told with the same <see cref="UniqueEvent"/>s. With none
    /// of them in the fight every hook is a no-op.
    /// </summary>
    public sealed partial class CombatState
    {
        /// <summary>Copies of a Reflejo Roto: they leave the fight when played.</summary>
        private HashSet<CardDefinition> fleeting = new HashSet<CardDefinition>();
        /// <summary>Tercera Mano: the cards that stay in the hand at the end of this turn.</summary>
        private HashSet<CardDefinition> held = new HashSet<CardDefinition>();
        /// <summary>Cards played from the hand this turn and the mana an X one counted; the ones Déjà Vu will repeat next turn.</summary>
        private List<(CardDefinition card, Big x)> turnPlays = new List<(CardDefinition, Big)>(), replay = new List<(CardDefinition, Big)>();
        /// <summary>A Racha that came up heads → the card it goes back to being with tails.</summary>
        private Dictionary<CardDefinition, CardDefinition> streakBase = new Dictionary<CardDefinition, CardDefinition>();
        /// <summary>Kills of each Hoja Sedienta, by its place in the deck of the run.</summary>
        private Dictionary<int, int> thirst = new Dictionary<int, int>();
        private bool allFree, clinging, keepHand, reservoir, emptyPaid, seedsOfWin;
        private int bloodCoins, painTimes, dawn, conjunctions, reactionsSeen, dejaVus, turnElements;
        private Big sharedPain, wishDamage, eggHeat;
        private int plagues, nextCasts, keysUsed, phoenixUsed, coinsThisTurn, playedAt = -1, thirstKills;
        private (StatusKind held, StatusKind incoming, Big total)? lastReaction;

        // ------------------------------------------------------------------ what the screen reads
        /// <summary>Turns left until the Alba (0: nobody waits for it).</summary>
        public int DawnTurns => dawn;
        /// <summary>One bit per <see cref="ReactionKind"/> set off in this fight.</summary>
        public int ReactionsSeen => reactionsSeen;
        public int ReactionsSeenCount => Bits(reactionsSeen);
        /// <summary>One bit per element applied this turn (Cataclismo Perfecto wants the four).</summary>
        public int ElementsThisTurn => turnElements;
        public Big EggHeat => eggHeat;
        /// <summary>Times the hero lost HP in this fight (Despertar del Coloso).</summary>
        public int PainTimes => painTimes;
        /// <summary>Her cards cost nothing for the rest of the fight (El Gran Golpe).</summary>
        public bool AllFree => allFree;
        /// <summary>Missing mana is paid with life (Moneda de Sangre).</summary>
        public bool PaysWithBlood => bloodCoins > 0;
        /// <summary>Cards Déjà Vu will repeat when the next turn starts.</summary>
        public int DejaVuCards => dejaVus > 0 ? Num.Min(MaxFreePlays, turnPlays.Count(p => Repeatable(p.card))) : 0;
        /// <summary>Kills of the Hojas Sedientas of the deck in this fight: place in the deck → kills.</summary>
        public IReadOnlyDictionary<int, int> ThirstKills => thirst;
        /// <summary>Nothing can take her last point of life now (Aferrarse a la Vida, the first turns of the Arena Contada).</summary>
        public bool CannotDie => clinging || Turn <= ComboContent.SandTurns && HasRelic("counted_sand");
        /// <summary>HP a blow of <paramref name="amount"/> through the block really takes from her (Corazón de Cristal).</summary>
        public Big GlassLoss(Big amount) => amount * (1 + RelicPower("glass_heart"));

        /// <summary>Life the card asks for the mana that is missing (0: there is enough, or no Moneda de Sangre).</summary>
        public Big BloodCost(CardDefinition card) =>
            bloodCoins <= 0 || card == null || UniqueContent.SpendsAllMana(card) ? 0 : Saturate(Num.Max(0, CardCost(card) - Mana - CreditCost(card)) * ComboContent.BloodPrice);
        /// <summary>Enough mana, or enough life to pay for it.</summary>
        public bool CanPay(CardDefinition card)
        {
            if (UniqueContent.SpendsAllMana(card)) return Mana > 0;
            return CardCost(card) - CreditCost(card) <= Mana || bloodCoins > 0 && Hp > BloodCost(card);
        }

        /// <summary>Why the condition of a "solo si…" card is not met ("": it is, or it has none).</summary>
        public string UnmetCondition(CardDefinition card)
        {
            foreach (var leaf in CardFusion.Leaves(card))
                switch (leaf.Id)
                {
                    case UniqueContent.LastRound: if (hand.Count > 1) return "Solo se juega si es tu última carta en la mano"; break;
                    case ComboContent.Edge: if (Hp * 100 > Hero.MaxHp * ComboContent.EdgePercent) return "Solo con el 30 % de vida o menos"; break;
                    case ComboContent.LastAct: if (draw.Count > 0) return "Solo con la pila de robo vacía (quedan " + draw.Count + ")"; break;
                    case ComboContent.TenthBell: if (cardsPlayed + 1 < ComboContent.TenthCard) return "Solo como décima carta del turno (llevas " + cardsPlayed + ")"; break;
                    case ComboContent.Cataclysm:
                        if (turnElements != 15) return "Este turno te falta " + string.Join(", ", Enumerable.Range(0, 4).Where(i => (turnElements & 1 << i) == 0).Select(i => ElementNames[i]));
                        break;
                    case StrategyContent.Shatter: if (enemies.All(e => !e.Alive || e.Statuses[StatusKind.Frozen] <= 0)) return "Solo contra un enemigo Congelado"; break;
                }
            return "";
        }
        private static readonly string[] ElementNames = { "Fuego", "Agua", "Tierra", "Aire" };
        /// <summary>Llave Falsa still opens a condition this turn.</summary>
        public bool KeyReady => keysUsed < RelicPower("false_key");

        /// <summary>The Strength a Cinturón de Cicatrices kept from the last fight.</summary>
        public void CarryStrength(Big amount) => GainStrength(Num.Max(0, amount));

        // ------------------------------------------------------------------ costs
        private int ComboDiscount(CardDefinition card)
        {
            long less = Hp * 2 <= Hero.MaxHp ? RelicPower("black_bandage") : 0;
            if (painTimes > 0 && UniqueContent.Has(card, CommandKind.CheaperByPain)) less += painTimes;
            return Few(less);
        }

        // ------------------------------------------------------------------ commands
        private bool ExecuteCombo(CardCommand command, EnemyState enemy, int target)
        {
            var n = command.Amount;
            switch (command.Kind)
            {
                case CommandKind.Cling: clinging = true; HeroStatuses.Set(StatusKind.Clinging, 1); return true;
                case CommandKind.BlockToStrength: GainStrength(Block / Num.Max(1, n)); return true;
                case CommandKind.SharePain: sharedPain = Saturate(sharedPain + n * (ComboContent.SharedPain + command.Times - 1)); HeroStatuses.Set(StatusKind.SharedPain, sharedPain); return true;
                case CommandKind.NextLink: AddLink(n.Count()); return true;
                case CommandKind.Thirst: if (LastHit > 0 && !enemy.Alive) thirstKills++; return true;
                case CommandKind.DoubleStrength: LoseOwnHp(Hp / 4); GainStrength(Num.Max(n, Strength)); return true;
                case CommandKind.CheaperByPain: case CommandKind.EggWarms: case CommandKind.Spiral: case CommandKind.Streak: return true;   // ComboDiscount, Warm, AfterPlayCombo
                case CommandKind.BloodCoin: bloodCoins++; return true;
                case CommandKind.WindRose: WindRose(target, n); return true;
                case CommandKind.FifthElement: FifthElement(target, n); return true;
                case CommandKind.Reservoir: reservoir = true; return true;
                case CommandKind.DejaVu: dejaVus++; return true;
                case CommandKind.Supernova:
                    var burst = n * Big.PowerOfTwo(spentMana);
                    foreach (var e in enemies) if (e.Alive) e.Damage(burst); return true;
                case CommandKind.Conjunction: conjunctions++; ShowConjunction(); return true;
                case CommandKind.FireAll: for (var i = 0; i < enemies.Count; i++) ApplyElement(i, ElementKind.Fire, n); return true;
                case CommandKind.CutDeck: CutDeck(); return true;
                case CommandKind.BurstBoil: if (enemy.Alive) { PoisonEnemy(enemy, n); enemy.Damage(enemy.Statuses[StatusKind.Poison]); } return true;
                case CommandKind.CoinToss:
                    if (FlipCoin()) { nextCasts = Few((long)nextCasts + n.Count(1000)); HeroStatuses.Set(StatusKind.Encore, nextCasts); Tell("coin_heads", null, n); }
                    else { pendingDraws++; Tell("coin_tails"); } return true;
                case CommandKind.PokerHand: PokerHand(target, n); return true;
                case CommandKind.KnifeDeck: var thrown = hand.Count; while (hand.Count > 0) DiscardAt(hand.Count - 1); HideDaggers(thrown); return true;
                case CommandKind.EternalPlague: plagues++; foreach (var sick in enemies) if (sick.Alive) PoisonEnemy(sick, n); return true;
                case CommandKind.AllFree: allFree = true; return true;
                case CommandKind.Sprint: if (cardsPlayed >= n) pendingDraws++; return true;
                case CommandKind.CloseFist: keepHand = true; HeroStatuses.Set(StatusKind.ClosedHand, 1); return true;
                case CommandKind.Shortcut: Shortcut(n.Count()); return true;
                case CommandKind.Tutor: FetchBest(); return true;
                case CommandKind.BurnShips: var burnt = discard.Count; exhausted.AddRange(discard); discard.Clear(); GainEffectBlock(burnt * n); Tell("burn_ships", null, burnt); return true;
                case CommandKind.FillHand: DrawCards(HandMaxSize - hand.Count); return true;
                case CommandKind.Mirror: Mirror(); return true;
                case CommandKind.AwaitDawn: dawn = dawn == 0 ? Or(n, ComboContent.DawnTurns).Count() : Num.Max(1, dawn - 1); HeroStatuses.Set(StatusKind.Dawn, dawn); return true;
                case CommandKind.FiveSeals:
                    for (var i = 0; i < ComboContent.Seals; i++) draw.Insert(random.Next(draw.Count + 1), Making(ComboContent.NewSeal(), "draw"));
                    seedsOfWin = true; Tell("seals", null, ComboContent.Seals); return true;
                case CommandKind.LastWish: wishDamage = Saturate(wishDamage + n); return true;
                default: return false;
            }
        }

        /// <summary>The next card of a chain: shuffled into the draw pile (Lámpara Olvidada: straight to the hand).</summary>
        private void AddLink(int index)
        {
            var link = ComboContent.Link(index, resolvingCard != null && resolvingCard.Upgraded);
            if (HasRelic("old_lamp") && hand.Count < HandMaxSize) { hand.Add(Making(link, "hand")); freeTurn.Add(link); drawnToHand++; }
            else draw.Insert(random.Next(draw.Count + 1), Making(link, "draw"));
            Tell("chain", null, 0, link.Name); EffectVersion++;
        }

        // ------------------------------------------------------------------ El Mago
        /// <summary>Rosa de los Vientos: the first element not applied yet this turn (all four done: the last one used).</summary>
        private void WindRose(int target, Big stacks)
        {
            var element = lastElement ?? ElementKind.Fire;
            for (var i = 0; i < 4; i++) if ((turnElements & 1 << i) == 0) { element = (ElementKind)i; break; }
            ApplyElement(target, element, resolvingCard != null ? CardStacks(resolvingCard, element, stacks) : Charged(element, stacks));
        }

        /// <summary>Quinto Elemento: the last reaction of the fight once more, stronger (none yet: a little Fuego).</summary>
        private void FifthElement(int target, Big bonus)
        {
            if (target < 0 || target >= enemies.Count || !enemies[target].Alive) return;
            if (!lastReaction.HasValue) { ApplyElement(target, ElementKind.Fire, 2); return; }
            var (heldBefore, incoming, total) = lastReaction.Value;
            Tell("fifth", enemies[target]);
            ResolveReaction(enemies[target], heldBefore, incoming, Saturate(total + bonus), true);
        }

        private static int Bits(int mask) { var n = 0; for (; mask != 0; mask &= mask - 1) n++; return n; }
        private void ShowConjunction() { if (conjunctions > 0) HeroStatuses.Set(StatusKind.Conjunction, Bits(reactionsSeen)); }

        /// <summary>Every reaction passes here: what the Conjunción counts, what Quinto Elemento repeats and the Atlas Elemental.</summary>
        private void NoteReaction(ReactionKind reaction, StatusKind heldBefore, StatusKind incoming, Big total)
        {
            lastReaction = (heldBefore, incoming, total); for (var k = 0; k < chains; k++) TimesMulti(BreakerContent.ChainPercent); reactionGrowth = Few(reactionGrowth + (long)RelicPower(LegendContent.GrowingReaction)); Wake(When.Reaction, total);   // Reacción en Cadena
            var bit = 1 << (int)reaction;
            if ((reactionsSeen & bit) != 0) return;
            reactionsSeen |= bit; ShowConjunction();
            var atlas = RelicPower("elemental_atlas");
            if (atlas > 0) { GainManaOver(atlas); pendingDraws = Few(pendingDraws + atlas); }
        }

        /// <summary>An element was applied: the turn's four, and the egg in the hand when it is Fuego.</summary>
        private void NoteElement(ElementKind element, Big stacks)
        {
            turnElements |= 1 << (int)element;
            if (element != ElementKind.Fire) return;
            for (var i = 0; i < hand.Count; i++)
                if (hand[i].Id == ComboContent.Egg) { eggHeat = Saturate(eggHeat + stacks); HeroStatuses.Set(StatusKind.Heat, eggHeat); HatchEggs(); return; }
        }

        private void HatchEggs()
        {
            for (var i = 0; i < hand.Count; i++)
            {
                var egg = hand[i];
                if (egg.Id != ComboContent.Egg || eggHeat < UniqueContent.AmountOf(egg, CommandKind.EggWarms)) continue;
                eggHeat = 0; HeroStatuses.Remove(StatusKind.Heat);
                var dragon = ComboContent.Hatch(egg); Transformed(dragon); ReplaceInHand(i, dragon); Tell("hatch"); return;
            }
        }

        // ------------------------------------------------------------------ La Pícara
        /// <summary>True: heads. The Moneda Trucada decides the first ones of the turn; the Dado de Hueso flips again.</summary>
        private bool FlipCoin()
        {
            if (coinsThisTurn++ < RelicPower("loaded_coin")) return true;
            for (var i = 0; i <= RelicPower("bone_die"); i++) if (random.NextDouble() < .5) return true;
            return UseRig();
        }

        /// <summary>Cortar la Baraja: the piles change places (the card itself stays in the discard) and the new draw pile is shuffled.</summary>
        private void CutDeck()
        {
            var self = resolvingCard == null ? -1 : discard.LastIndexOf(resolvingCard);
            CardDefinition kept = null;
            if (self >= 0) { kept = discard[self]; discard.RemoveAt(self); }
            var pile = draw; draw = discard; discard = pile;
            Shuffle();
            if (kept != null) discard.Add(kept);
            Tell("cut", null, draw.Count); NotePileEmpty();
        }

        /// <summary>Guantes de Crupier: the first time each turn that nothing is left to draw.</summary>
        private void NotePileEmpty()
        {
            if (draw.Count > 0 || emptyPaid || !HasRelic("dealer_gloves")) return;
            emptyPaid = true; GainManaOver(RelicPower("dealer_gloves", ComboContent.DealerMana)); Tell("dealer", null, RelicPower("dealer_gloves", ComboContent.DealerMana));
        }

        /// <summary>The best hand of poker in <paramref name="cards"/>: groups are the same card, the straight four costs in a row.</summary>
        public static (string name, Big damage) PokerRank(IReadOnlyList<CardDefinition> cards)
        {
            var groups = cards.GroupBy(c => c.Id).Select(g => g.Count()).OrderByDescending(n => n).ToArray();
            int first = groups.Length > 0 ? groups[0] : 0, second = groups.Length > 1 ? groups[1] : 0;
            var costs = new HashSet<int>(cards.Select(c => c.Cost));
            if (first >= 5) return ("Repóker", 120);
            if (first == 4) return ("Póker", 80);
            if (first == 3 && second >= 2) return ("Full", 58);
            if (costs.Any(c => costs.Contains(c + 1) && costs.Contains(c + 2) && costs.Contains(c + 3))) return ("Escalera", 48);
            if (first == 3) return ("Trío", 38);
            if (first == 2 && second == 2) return ("Doble pareja", 28);
            return first == 2 ? ("Pareja", 18) : ("Carta alta", 6);
        }

        private void PokerHand(int target, Big bonus)
        {
            var (name, damage) = PokerRank(hand);
            var before = enemies[target].Hp; HeroHit(target, damage + bonus);
            Tell("poker", enemies[target], before - enemies[target].Hp, name);
        }

        // ------------------------------------------------------------------ Neutrales
        private void Shortcut(int less)
        {
            var best = -1;
            for (var i = 0; i < hand.Count; i++) if (hand[i].Cost > 0 && !UniqueContent.SpendsAllMana(hand[i]) && (best < 0 || hand[i].Cost > hand[best].Cost)) best = i;
            if (best < 0) return;
            Tell("shortcut", null, less, hand[best].Name);
            ReplaceInHand(best, hand[best].WithCost(hand[best].Cost - less));
        }

        /// <summary>Corazonada: the rarest card of the draw pile (the nearest to the top on a tie); with the pile empty, of the discard.</summary>
        private void FetchBest()
        {
            if (hand.Count >= HandMaxSize) return;
            bool Wanted(CardDefinition c) => !c.PlayOnDraw && !c.Id.StartsWith("status_", StringComparison.Ordinal) && !ReferenceEquals(c, resolvingCard);
            var pile = draw.Any(Wanted) ? draw : discard; var best = -1;
            for (var i = pile.Count - 1; i >= 0; i--) if (Wanted(pile[i]) && (best < 0 || pile[i].Rarity > pile[best].Rarity)) best = i;
            if (best < 0) return;
            var card = pile[best]; pile.RemoveAt(best); hand.Add(card); drawnToHand++; OnDraw(card);
            Tell("tutor", null, 0, card.Name); NotePileEmpty(); EffectVersion++;
        }

        /// <summary>Reflejo Roto: a copy of the card on its right (the last one: of the card on its left), beside it.</summary>
        private void Mirror()
        {
            if (hand.Count == 0 || hand.Count >= HandMaxSize) return;
            var at = playedAt >= 0 && playedAt < hand.Count ? playedAt : hand.Count - 1;
            var copy = hand[at].Copy(); copy.Origin = -1;
            copy = Hatched(copy); fleeting.Add(copy); freeTurn.Add(copy); hand.Insert(at + 1, copy); drawnToHand++;
            Tell("mirror", null, 0, copy.Name); EffectVersion++;
        }

        /// <summary>A card of this fight becomes another object wherever it is now.</summary>
        private void ReplaceAnywhere(CardDefinition from, CardDefinition to)
        {
            var at = hand.IndexOf(from);
            if (at >= 0) { ReplaceInHand(at, to); return; }
            foreach (var pile in new[] { discard, draw, exhausted })
                if ((at = pile.LastIndexOf(from)) >= 0) { pile[at] = to; EffectVersion++; return; }
        }

        // ------------------------------------------------------------------ hooks: play
        /// <summary>Before a card of the hand resolves: the condition the Llave Falsa opens, the life the missing mana costs, its place.</summary>
        private void BeforePlayCombo(int index, bool forced, Big blood)
        {
            playedAt = index;
            if (forced) { keysUsed++; Tell("false_key"); }
            if (blood > 0) { Tell("blood_coin", null, blood); LoseOwnHp(blood); }
        }

        /// <summary>Extra casts the Moneda al Aire left for this card.</summary>
        private int EncoreCasts() { var n = nextCasts; nextCasts = 0; HeroStatuses.Remove(StatusKind.Encore); return n; }

        /// <summary>Corazón de Cristal: while an attack resolves, everything it does to the enemies counts double.</summary>
        private void Glass(CardDefinition card, bool fromHand = false)
        {
            BeginStrike(card, fromHand);
            var hits = card != null && card.IsAttack ? RelicPower("glass_heart") : 0;
            foreach (var enemy in enemies) enemy.GlassHits = hits;
        }

        /// <summary>The cards that change by being played, wherever they went: Hoja Sedienta, Espiral Arcana, Furia, Racha.</summary>
        private void ChangePlayed(CardDefinition card)
        {
            GrowPlayed(card);   // the wolf and the spark
            if (thirstKills > 0)
            {
                var kills = thirstKills; thirstKills = 0;
                if (card.Id == ComboContent.Thirsty)
                {
                    if (card.Origin >= 0) thirst[card.Origin] = Few((thirst.TryGetValue(card.Origin, out var before) ? before : 0L) + kills);
                    var fed = card.WithExtraDamage(ComboContent.ThirstOf(card) * kills).WithGrowth(card.Growth + kills);
                    ReplaceAnywhere(card, fed); Tell("thirst", null, ComboContent.ThirstOf(card) * kills, card.Name);
                }
            }
            if (card.Id == "mg_espiral_arcana")
            {
                var wider = card.WithExtraDamage(PrintedDamage(card)).WithCost(card.Cost + 1);
                ReplaceAnywhere(card, wider); Tell("spiral", null, PrintedDamage(wider));
            }
            var rage = UniqueContent.AmountOf(card, CommandKind.Rage);
            if (rage > 0) ReplaceAnywhere(card, card.WithExtraDamage(rage));   // Furia
            if (card.Id != "r_racha") return;
            var home = streakBase.TryGetValue(card, out var plain) ? plain : card; streakBase.Remove(card);
            if (!FlipCoin()) { Tell("streak_end"); if (!ReferenceEquals(home, card)) ReplaceAnywhere(card, home); return; }
            var doubled = card.WithExtraDamage(PrintedDamage(card)); streakBase[doubled] = home;
            ReplaceAnywhere(card, doubled); Tell("streak", null, PrintedDamage(doubled));
            var at = discard.LastIndexOf(doubled);
            if (at >= 0 && hand.Count < HandMaxSize) { discard.RemoveAt(at); hand.Add(doubled); drawnToHand++; }
        }

        /// <summary>The number printed on an attack (its base layer).</summary>
        private static Big PrintedDamage(CardDefinition card)
        {
            if (card.Effects == null) return card.Damage.Value;
            Big sum = 0; foreach (var layer in card.Effects) if (layer.Condition == EffectCondition.Always) sum += layer.Damage;
            return sum;
        }

        /// <summary>After a card of the hand has resolved.</summary>
        private void AfterPlayCombo(CardDefinition card)
        {
            playedAt = -1;
            turnPlays.Add((card, spentMana));
            ChangePlayed(card);
            var left = phoenixUsed < RelicPower("paper_phoenix") && hand.Count < HandMaxSize && card.Kind != CardKind.Status && extraTurns == 0 ? exhausted.LastIndexOf(card) : -1;
            if (left >= 0) { phoenixUsed++; exhausted.RemoveAt(left); hand.Add(card); drawnToHand++; Tell("phoenix", null, 0, card.Name); }
        }

        private static bool Repeatable(CardDefinition card) => card.Kind != CardKind.Power && card.Kind != CardKind.Status && !CardFusion.Exhausts(card) && !StrategyContent.IsWeapon(card.Id) && !StrategyContent.IsInk(card.Id);

        /// <summary>The other ways to win: the seals in the hand, the four reactions, the dawn. The enemies left fall at once.</summary>
        private void CheckWins(bool dawnBreaks = false)
        {
            if (Defeat || enemies.All(e => !e.Alive)) return;
            var why = seedsOfWin && hand.Count(c => c.Id == ComboContent.Seal) >= ComboContent.Seals ? "win_seals"
                : conjunctions > 0 && Bits(reactionsSeen) >= ComboContent.ConjunctionNeeds ? "win_conjunction" : dawnBreaks ? "win_dawn" : null;
            if (why == null) return;
            Tell(why);
            foreach (var enemy in enemies) if (enemy.Alive) enemy.Vanquish();
        }

        // ------------------------------------------------------------------ hooks: life
        /// <summary>The hero lost HP: one more for the Coloso, and what the Dolor Compartido sends to everybody.</summary>
        private void Hurt(Big lost)
        {
            painTimes = Few(painTimes + 1);
            if (sharedPain <= 0) return;
            var shared = Saturate(lost * sharedPain);
            Tell("shared_pain", null, shared); RawArea(shared, "shared_pain");
        }
        /// <summary>HP really lost when something would take <paramref name="lost"/>: she keeps 1 while she cannot die.</summary>
        private Big Survive(Big lost) => CannotDie ? Num.Min(lost, Num.Max(0, Hp - 1)) : lost;

        // ------------------------------------------------------------------ hooks: turns
        /// <summary>Ofrenda Previa: a Power of the deck, already in play when the fight begins (it is not a card played).</summary>
        private void OfferPowers()
        {
            for (var k = 0; k < RelicPower("early_offering", 2); k++)
            {
                var options = Enumerable.Range(0, draw.Count).Where(i => draw[i].Kind == CardKind.Power).ToArray();
                if (options.Length == 0) return;
                var at = options[random.Next(options.Length)]; var card = draw[at]; draw.RemoveAt(at); powers.Add(card);
                EnsureTarget(); resolvingCard = card; resolvingMask = 1u;
                for (var cast = 0; cast < card.CastCount; cast++)
                    if (card.Effects != null) ResolveNumeric(card, SelectedEnemy, 1u); else ResolvePlain(card, SelectedEnemy, 0, false);
                resolvingCard = null; Tell("offering", null, 0, card.Name);
            }
        }

        /// <summary>End of the hero's turn, before the hand goes: the last wish, what stays in the hand, the mana kept, what will be repeated.</summary>
        private void EndTurnCombo()
        {
            if (wishDamage > 0) { Tell("wish", null, wishDamage); RawArea(wishDamage, "t_ultimo_deseo"); }
            held.Clear();
            for (int i = hand.Count - 1, n = RelicPower("third_hand", 2); i >= 0 && n > 0; i--, n--) held.Add(hand[i]);
            if (reservoir && !HasRelic("burnt_abacus")) storedMana = Num.Max(storedMana, Mana);
            replay.Clear();
            if (dejaVus > 0) for (var k = 0; k < dejaVus; k++) replay.AddRange(turnPlays.Where(p => Repeatable(p.card)));
            dejaVus = 0; turnPlays.Clear(); EncoreCasts();
        }

        private bool KeepsInHand(CardDefinition card) => HasRelic("upside_candle") || keepHand || card.Id == ComboContent.Egg || card.Id == ComboContent.Seal || held.Contains(card);

        private void EndPromisesCombo()
        {
            clinging = false; HeroStatuses.Remove(StatusKind.Clinging); sharedPain = 0; HeroStatuses.Remove(StatusKind.SharedPain);
        }

        /// <summary>Start of the hero's turn, before drawing: the dawn, the price of the sand, the sword that comes back.</summary>
        private void StartTurnCombo()
        {
            keepHand = false; HeroStatuses.Remove(StatusKind.ClosedHand); turnElements = 0; coinsThisTurn = 0; emptyPaid = false;
            if (Turn >= ComboContent.SandDebtTurn && HasRelic("counted_sand")) { var price = RelicPower("counted_sand", ComboContent.SandDebt); Tell("sand", null, price); LoseOwnHp(price); }
            foreach (var pile in new[] { discard, draw })
                for (var i = pile.Count - 1; i >= 0 && hand.Count < HandMaxSize; i--)
                    if (pile[i].Id == ComboContent.Unbreakable) { var sword = pile[i]; pile.RemoveAt(i); hand.Add(sword); Tell("sword_back", null, 0, sword.Name); }
        }

        /// <summary>After the new hand is drawn: Déjà Vu plays the turn before again, and the wins that only wait for a new turn.</summary>
        private void ReplayTurn()
        {
            if (replay.Count > 0)
            {
                var again = replay.ToArray(); replay.Clear(); var overflow = manaOverflow; manaOverflow = true;
                Tell("deja_vu", null, Num.Min(MaxFreePlays, again.Length));
                try { foreach (var (card, x) in again) { if (Finished) break; PlayFree(card, x); } }
                finally { manaOverflow = overflow; }
                CheckRelicDeaths(); SpreadPoison(); EnemyPatterns.ReactToDeaths(enemies); HandleEnemyDeaths(); EnsureTarget();
            }
            var breaks = false;
            if (dawn > 0) { dawn--; HeroStatuses.Set(StatusKind.Dawn, dawn); breaks = dawn == 0; }
            CheckWins(breaks);
        }

        /// <summary>Copies of the collections of these rules for a preview.</summary>
        private void CloneCombo(CombatState copy)
        {
            copy.fleeting = new HashSet<CardDefinition>(fleeting); copy.held = new HashSet<CardDefinition>(held);
            copy.turnPlays = new List<(CardDefinition, Big)>(turnPlays); copy.replay = new List<(CardDefinition, Big)>(replay);
            copy.streakBase = new Dictionary<CardDefinition, CardDefinition>(streakBase); copy.thirst = new Dictionary<int, int>(thirst);
        }
    }
}
