using System;
using System.Collections.Generic;
using System.Linq;

namespace LastWish.Domain
{
    /// <summary>
    /// The rest of the rules of <see cref="BreakerContent"/>: mana without a ceiling, cards that get better, equal cards that melt, gold, maximum life, relics and cards given
    /// up, and what each older strategy was missing. The Multi and the Críticos are in CombatState.Multi.cs. With none of these cards or relics in the fight every hook is a no-op.
    /// </summary>
    public sealed partial class CombatState
    {
        private int reactors, credits, smithies, melters, loops, pulses, mothers, daggersKept, glaciers, coinBlades, springs, heartbeats, fastHeartbeats, quickPulses, ruleSets, giants, pyres, icicles, coilsPaid;
        private int aliveAtCast, huntKills, studyCasts, kindsOfTurn;
        private Big burnt, daggerSum, manaSpent, dateForce = BreakerContent.One, heartStrength, captains, generals, maxHpWon;
        private int pyreSeen;
        private TurnRule rule;
        private List<(CardDefinition card, int turns)> mercenaries = new List<(CardDefinition, int)>();
        /// <summary>What the fight leaves on cards of the deck, by their place in it: kills of the wolves, lessons of the sparks, the Quimeras as they are now, and the cards that are gone.</summary>
        private Dictionary<int, int> hunted = new Dictionary<int, int>(), studied = new Dictionary<int, int>();
        private List<(int place, CardDefinition food)> meals = new List<(int, CardDefinition)>();
        private EnemyState lastFallen;
        private HashSet<int> goneForever = new HashSet<int>();
        private List<CardDefinition> certified = new List<CardDefinition>();
        private List<OwnedRelic> lent = new List<OwnedRelic>(), sacrificed = new List<OwnedRelic>();
        private int goldInks, cardsGone, victoriesBought, boughtNow;

        // ------------------------------------------------------------------ what the screen and the run read
        public IReadOnlyDictionary<int, int> Hunted => hunted;
        public IReadOnlyDictionary<int, int> Studied => studied;
        /// <summary>What each Quimera of the deck has eaten, in order.</summary>
        public IReadOnlyList<(int place, CardDefinition food)> Meals => meals;
        /// <summary>Damage left over by the blow that brought the last enemy down.</summary>
        public Big EchoLeft => lastFallen == null ? 0 : Big.Positive(lastFallen.Overkill);
        public IReadOnlyCollection<int> GoneForever => goneForever;
        /// <summary>False copies that a Certificado made real: they stay in the deck of the run.</summary>
        public IReadOnlyList<CardDefinition> CertifiedCards => certified;
        /// <summary>Relics lent until the fight is over, and the ones given up on the altar.</summary>
        public IReadOnlyList<OwnedRelic> LentRelics => lent;
        public IReadOnlyList<OwnedRelic> SacrificedRelics => sacrificed;
        /// <summary>Times a Tinta de Oro gilded the Página in this fight.</summary>
        public int GoldInks => goldInks;
        /// <summary>Maximum life won for the whole run.</summary>
        public Big MaxHpWon => maxHpWon;
        /// <summary>Fights bought in this run, this one included.</summary>
        public int VictoriesBought => victoriesBought + boughtNow;
        /// <summary>The life she leaves the fight with: what Corazón Gigante doubled is halved again.</summary>
        public Big HpAfterwards { get { if (giants <= 0) return Hp; var share = Big.PowerOfTwo(giants); return Num.Max(Hp > 0 ? 1 : 0, (Hp + share - 1) / share); } }
        public Big Captains => captains;
        public Big Generals => generals;
        /// <summary>Cards burnt since the Pira is lit: the Multi it gives at the start of every turn.</summary>
        public Big Burnt => burnt * pyres;
        public TurnRule Rule => rule;
        /// <summary>Dagas Ocultas thrown towards the next Daga Maestra, and what they add up to.</summary>
        public (int count, Big damage) DaggersKept => (daggersKept, daggerSum);
        /// <summary>What every Cita is worth now, in hundredths (Segunda Manecilla).</summary>
        public Big DateForce => dateForce;
        /// <summary>What each Mercenario will ask for when this turn ends.</summary>
        public Big MercenaryFee => mercenaries.Count == 0 ? 0 : mercenaries.Select(m => BreakerContent.MercenaryFee * Big.PowerOfTwo(m.turns)).Aggregate(Big.Zero, (a, b) => a + b);
        public int RelicCount => relicsByTag.Sum(g => LegendContent.IsTrait(g.Key) ? 0 : g.Value.Count);
        /// <summary>What Comprar la Victoria asks for now.</summary>
        public Big VictoryPrice(CardDefinition card) => Num.Max(1, UniqueContent.AmountOf(card, CommandKind.BuyVictory)) * Big.PowerOfTwo(victoriesBought) * (enemies.Any(e => e.Definition.Boss) ? BreakerContent.BossPrice : 1);
        private int DeepFloor => enemies.Count == 0 ? 1 : Num.Max(1, enemies.Max(e => e.Floor));

        /// <summary>What the run brings to the fight: the fights it already bought.</summary>
        public void CarryBought(int count) => victoriesBought = Num.Max(0, count);
        /// <summary>Eco Lejano: what was left over in the last fight falls on the first enemy.</summary>
        public void CarryEcho(Big damage)
        {
            var enemy = enemies.FirstOrDefault(e => e.Alive); if (enemy == null || damage <= 0) return;
            Tell("echo", enemy, enemy.LoseHp(damage)); EnemyPatterns.ReactToDeaths(enemies); HandleEnemyDeaths(); EnsureTarget();
            foreach (var e in enemies) e.HpAtTurnStart = e.Hp;
        }

        /// <summary>Why a card of these cannot be played now ("": it can).</summary>
        private string BreakerBlock(CardDefinition card)
        {
            foreach (var leaf in CardFusion.Leaves(card))
                switch (leaf.Id)
                {
                    case BreakerContent.Check: { var each = UniqueContent.AmountOf(card, CommandKind.BlankCheck); if (Gold < each) return "Necesitas al menos " + each + " de oro"; break; }
                    case BreakerContent.Victory: { var price = VictoryPrice(card); if (Gold < price) return "Cuesta " + price + " de oro"; break; }
                    case BreakerContent.Certificate: if (!hand.Any(c => fleeting.Contains(c) && !ReferenceEquals(c, card))) return "No tienes copias falsas en la mano"; break;
                    case BreakerContent.Altar: if (Relics().Count() < 2) return "Necesitas al menos 2 reliquias"; break;
                }
            return "";
        }

        // ------------------------------------------------------------------ damage of a card
        /// <summary>Extra damage of the card being resolved (or shown): Talla Gigante and the floors of the Filo de las Profundidades.</summary>
        private Big BreakerDamage(CardDefinition card)
        {
            Big bonus = card.IsAttack ? Hero.MaxHp / BreakerContent.SizeStep * RelicPower("giant_size") : 0;
            if (UniqueContent.Has(card, CommandKind.DeepEdge)) bonus += PrintedDamage(card) * (Big.PowerOfTwo((DeepFloor - 1) / BreakerContent.EdgeFloors) - 1);
            return bonus;
        }
        /// <summary>Talla Gigante on each blow of a card that strikes several times.</summary>
        private Big SizeOnBlow() => playDepth > 0 && resolvingCard != null && resolvingCard.IsAttack ? Hero.MaxHp / BreakerContent.SizeStep * RelicPower("giant_size") : 0;

        /// <summary>The damage and block a card has printed, whatever it does them with (Colada de Acero, La Quimera).</summary>
        public static (Big damage, Big block) PrintedOf(CardDefinition card)
        {
            Big damage = PrintedDamage(card), block = card.Block;
            if (card.Effects == null) return (damage, block);
            block = 0;
            foreach (var layer in card.Effects)
            {
                if (layer.Condition != EffectCondition.Always) continue;
                block += layer.Block;
                foreach (var c in layer.Commands)
                    if (c.Kind == CommandKind.Strike) damage += c.Amount * c.Times;
                    else if (c.Kind == CommandKind.Area || c.Kind == CommandKind.RawArea || c.Kind == CommandKind.RawHit || c.Kind == CommandKind.MageArea || c.Kind == CommandKind.RandomHit) damage += c.Amount;
            }
            return (damage, block);
        }

        // ------------------------------------------------------------------ commands
        private bool ExecuteBreaker(CardCommand command, EnemyState enemy, int target)
        {
            var n = command.Amount;
            switch (command.Kind)
            {
                // el Multi
                case CommandKind.Multi: AddMulti(n); return true;
                case CommandKind.Crescendo: AddMulti(n * (attacksPlayed + 1)); return true;
                case CommandKind.SquareMulti: TimesMulti(multi); return true;
                case CommandKind.SustainMulti: sustains++; return true;
                case CommandKind.EverythingCounts: everything++; HeroStatuses.Set(StatusKind.Everything, everything); return true;
                case CommandKind.Lever: AddMulti(Strength / Num.Max(1, n)); return true;
                case CommandKind.LastAssault: case CommandKind.WoundCrown: case CommandKind.Finisher: case CommandKind.DeepEdge: return true;   // MultiBefore, StrikingForce, BreakerDamage
                case CommandKind.Equation: AddMulti(spentMana); if (spentMana >= n) TimesMulti(2 * BreakerContent.One); return true;
                case CommandKind.ChainReaction: chains++; return true;
                case CommandKind.Beat: beats += Num.Max(1, n).Count(1000); return true;
                case CommandKind.DateMulti: AddDate(new Appointment(DateKind.Multi, command.Times, n)); return true;
                // mana
                case CommandKind.DoubleMana: { var more = Mana * (Num.Max(2, n) - 1); Tell("mana_doubled", null, more); GainManaOver(more); } return true;
                case CommandKind.ManaBolt: CardBlow(target, n * Mana); return true;
                case CommandKind.Reactor: reactors++; return true;
                case CommandKind.Condense: Condense(enemy, n); return true;
                case CommandKind.Invoke: Invoke(spentMana + n); return true;
                case CommandKind.CreditMulti: credits++; return true;
                case CommandKind.MeltShield: { var won = Block / Num.Max(1, n); Block = 0; GainManaOver(won); Tell("shield_melted", null, won); return true; }
                // cards that get better
                case CommandKind.Nest: Nest(); return true;
                case CommandKind.PackHunt: { var others = enemies.Where(e => e.Alive && e != enemy).ToArray(); if (others.Length > 0) CardBlow(enemies.IndexOf(others[random.Next(others.Length)]), PrintedDamage(resolvingCard)); return true; }
                case CommandKind.WholePack: for (var i = 0; i < enemies.Count; i++) if (i != target) CardBlow(i, PrintedDamage(resolvingCard)); return true;
                case CommandKind.Hunt: huntKills += Num.Max(0, aliveAtCast - enemies.Count(e => e.Alive)); return true;
                case CommandKind.Study: studyCasts++; return true;
                case CommandKind.Smithy: smithies++; return true;
                case CommandKind.Ascend: Ascend(); return true;
                case CommandKind.CastSteel: CastSteel(); return true;
                case CommandKind.Snowball: return true;   // Frosted
                // equal cards
                case CommandKind.TwoInOne: melters++; return true;
                case CommandKind.DominoCopy: if (resolvingCard != null) { var twin = Hatched(Plain(resolvingCard)); discard.Add(Making(twin, "discard")); } return true;
                // luck
                case CommandKind.LadyLuck: ladies++; return true;
                case CommandKind.Luck: GainLuck(n.Count(1000000000)); return true;
                case CommandKind.Roulette: Roulette(n); return true;
                case CommandKind.Rig: rigged++; HeroStatuses.Set(StatusKind.Rigged, rigged); return true;
                case CommandKind.AllOrNothing: gambles++; gambleTimes = Num.Max(gambleTimes, n.Count(1000000)); HeroStatuses.Set(StatusKind.Gamble, gambles); return true;
                // gold
                case CommandKind.CoinBlade: coinBlades++; return true;
                case CommandKind.BuyVictory: { var price = VictoryPrice(resolvingCard); if (boughtNow == 0 && purse != null && purse.Spend(price)) { boughtNow++; Tell("paid", null, price); } return true; }
                case CommandKind.Mercenary: mercenaries.Add((resolvingCard, 0)); return true;
                case CommandKind.PocketGold: GainGold(n * (cardsPlayed + 1)); return true;
                // el Titán
                case CommandKind.EatWell: if (Hp >= Hero.MaxHp) GrowHero(1, true); else HealHero(n); return true;
                case CommandKind.Crush: CardBlow(target, Hero.MaxHp / Num.Max(1, n)); return true;
                case CommandKind.Feast: if (LastHit > 0 && !enemy.Alive) GrowHero(enemy.Definition.Boss || enemy.Definition.Elite ? Num.Max(n, BreakerContent.GreatFeast) : n, true); return true;
                case CommandKind.GiantHeart: giants++; { var hp = Hp; GrowHero(Hero.MaxHp, false); Hp = hp * 2; } return true;
                case CommandKind.TitanBeat: if (n > 0) fastHeartbeats++; else heartbeats++; BeatHeart(); return true;
                // what is given up
                case CommandKind.Pyre: if (pyres++ == 0) pyreSeen = exhausted.Count; return true;
                case CommandKind.DayOfTheDead: RaiseDead(); return true;
                case CommandKind.Showcase: CardBlow(target, n * RelicCount); return true;
                case CommandKind.LendRelic: LendRelic(); return true;
                // La Legión, La Carga, El Arsenal
                case CommandKind.Levy: AddSoldiers(soldiers); return true;
                case CommandKind.Promotion: Promote(); return true;
                case CommandKind.AllAtOnce: AllAtOnce(target); return true;
                case CommandKind.ChargeSpring: springs++; return true;
                case CommandKind.MountainBreaker: { var blow = Strength * charge; Tell("release", enemy, blow); CardBlow(target, blow); SpendCharge(); return true; }
                case CommandKind.WholeArsenal: WholeArsenal(target, n); return true;
                // Relojería, Invierno, El Grimorio
                case CommandKind.TimeLoop: loops++; return true;
                case CommandKind.GlacierHeart: glaciers++; foreach (var e in enemies) e.Glacier = true; return true;
                case CommandKind.AbsoluteZero: AbsoluteZero(n); return true;
                case CommandKind.GoldenInk: GildPage(); return true;
                // Veneno, Dagas
                case CommandKind.Cocktail: if (enemy.Alive) { var kinds = enemy.Statuses.DebuffKinds; var poison = enemy.Statuses[StatusKind.Poison]; if (kinds > 1 && poison > 0) { enemy.Statuses.Add(StatusKind.Poison, Everything(poison * (kinds - 1))); Tell("cocktail", enemy, kinds); } } return true;
                case CommandKind.PoisonPulse: if (n > 0) quickPulses++; else pulses++; return true;
                case CommandKind.MotherDagger: mothers++; return true;
                // locuras
                case CommandKind.Equalize: Equalize(); return true;
                case CommandKind.NewRules: ruleSets++; return true;
                case CommandKind.TimesTable: if (enemy.Alive) { DoubleEvils(enemy); Tell("times_table", enemy); } return true;
                case CommandKind.MirrorOfEvils: MirrorEvils(enemy); return true;
                // the ones that ask the player to choose
                case CommandKind.InflatePrice: case CommandKind.Devour: case CommandKind.PrintingPlate: case CommandKind.BlankCheck: case CommandKind.BlackMarket: case CommandKind.AltarGive: case CommandKind.Certify:
                    if (command.Kind == CommandKind.Devour) devourer = resolvingCard; Ask(command.Kind, n); return true;
                default: return false;
            }
        }

        /// <summary>A blow of the card worth <paramref name="amount"/>, with everything her Ataques carry (its number is in its rule, not printed).</summary>
        private void CardBlow(int target, Big amount) { if (target >= 0 && target < enemies.Count) DamageFromCard(target, amount); }

        // ------------------------------------------------------------------ one card becomes another object
        /// <summary>The same card as another object: everything that remembers <paramref name="from"/> remembers <paramref name="to"/>.</summary>
        private void Inherit(CardDefinition from, CardDefinition to)
        {
            if (ReferenceEquals(from, to)) return;
            foreach (var set in new[] { fleeting, freeTurn, transformed, held, fading }) if (set.Remove(from)) set.Add(to);
            if (borrowed.Remove(from)) borrowed.Add(to);
            if (jokers.TryGetValue(from, out var j)) { jokers.Remove(from); jokers[to] = j; }
            if (streakBase.TryGetValue(from, out var home)) { streakBase.Remove(from); streakBase[to] = home; }
        }
        /// <summary>A card of any pile becomes <paramref name="to"/> where it is.</summary>
        private void Become(CardDefinition from, CardDefinition to)
        {
            if (ReferenceEquals(from, to)) return;
            Inherit(from, to); var at = hand.IndexOf(from);
            if (at >= 0) { hand[at] = to; handChanges.Add((from, to)); EffectVersion++; } else ReplaceAnywhere(from, to);
            for (var i = 0; i < equipped.Count; i++) if (ReferenceEquals(equipped[i], from)) equipped[i] = to;
        }
        /// <summary>A copy of a card that belongs to no deck, without its chroma.</summary>
        private static CardDefinition Plain(CardDefinition card) { var copy = card.WithChroma(ChromaKind.None).Copy(); copy.Origin = -1; return copy; }
        /// <summary>Huevo de Cuco: what is made in a fight is born golden.</summary>
        private CardDefinition Hatched(CardDefinition card)
        {
            var egg = RelicPower("cuckoo_egg"); if (egg <= 0 || card.Id.StartsWith("status_", StringComparison.Ordinal) || card.Chroma != ChromaKind.None) return card;
            return card.WithChroma(egg > 1 || HasRelic("diamond_cards") ? ChromaKind.Diamond : ChromaKind.Golden);
        }
        /// <summary>A card made in this fight comes to the hand (to the discard when it is full).</summary>
        private void Create(CardDefinition card, bool made)
        {
            card.Origin = -1; card = Hatched(card); var full = hand.Count >= HandMaxSize; if (made) Making(card, full ? "discard" : "hand");
            if (full) discard.Add(card); else { hand.Add(card); drawnToHand++; }
            EffectVersion++;
        }
        /// <summary>A card leaves the run: out of this fight and, when it came from the deck, out of the deck.</summary>
        private void Banish(CardDefinition card)
        {
            var at = hand.IndexOf(card); if (at >= 0) hand.RemoveAt(at); else TakeFromPiles(card);
            borrowed.Remove(card); jokers.Remove(card); fleeting.Remove(card); freeTurn.Remove(card); EffectVersion++;
            if (card.Origin < 0 || !goneForever.Add(card.Origin)) return;
            cardsGone++; var stomach = RelicPower(BreakerContent.StoneStomach); if (stomach <= 0) return;
            GainStrength(stomach); GainDexterity(stomach); Tell("stomach", null, stomach);
        }

        // ------------------------------------------------------------------ mana
        private void Condense(EnemyState enemy, Big each)
        {
            if (!enemy.Alive) return;
            var best = -1; for (var i = 0; i < 4; i++) if (enemy.Statuses[StatusKind.Fire + i] > 0 && (best < 0 || enemy.Statuses[StatusKind.Fire + i] > enemy.Statuses[StatusKind.Fire + best])) best = i;
            if (best < 0) return;
            var had = enemy.Statuses[StatusKind.Fire + best]; enemy.Statuses.Remove(StatusKind.Fire + best); var won = had / Num.Max(1, each);
            GainManaOver(won); Tell("condensed", enemy, won, ElementNames[best]);
        }

        /// <summary>Invocar Hechizo: a random spell of the Mago with as many stars as mana was spent.</summary>
        private void Invoke(Big mana)
        {
            var stars = Num.Max(1, mana.Count(5)); var pool = ClassCards("mage").Where(c => c.Rarity == stars && c.Id != "mg_invocar_hechizo").ToArray(); if (pool.Length == 0) return;
            var card = pool[random.Next(pool.Length)].Copy(); if (mana >= 6) card = card.WithChroma(ChromaKind.Golden);
            card.Origin = -1; card = Hatched(card); freeTurn.Add(card); Create(card, false); Tell("invoked", null, stars, card.Name);
        }

        /// <summary>Copa Rebosante: with mana over the maximum the card counts double (for this play only; a power keeps it).</summary>
        private CardDefinition Brim(int index)
        {
            var card = hand[index]; var cup = RelicPower("brimming_cup"); if (cup <= 0 || Mana <= ManaMaximum) return null;
            var full = card.Scaled(BreakerContent.One * (1 + cup)); if (ReferenceEquals(full, card)) return null;
            Inherit(card, full); hand[index] = full; Tell("brimming", null, 1 + cup, card.Name); return card;
        }

        /// <summary>The card after its play: what the cup poured on it is gone (<paramref name="before"/>: null, nothing was).</summary>
        private CardDefinition Drained(CardDefinition full, CardDefinition before)
        {
            if (before == null || full.Kind == CardKind.Power) return full;
            Become(full, before); if (ReferenceEquals(devourer, full)) devourer = before; if (ReferenceEquals(resolvingCard, full)) resolvingCard = before;
            for (var i = 0; i < mercenaries.Count; i++) if (ReferenceEquals(mercenaries[i].card, full)) mercenaries[i] = (before, mercenaries[i].turns);
            return before;
        }

        /// <summary>Rueda de los Elementos: each kind of reaction of a turn is twice as strong as the one before.</summary>
        private Big ReactionWheel(int first, int second)
        {
            kindsOfTurn |= 1 << ((first - (int)StatusKind.Fire) * 4 + second - (int)StatusKind.Fire);
            var wheel = RelicPower("element_wheel"); if (wheel <= 0) return 1;
            Big strong = 1; for (var k = Bits(kindsOfTurn) - 1; k > 0; k--) strong *= 1 + wheel; return strong;
        }

        /// <summary>Bobina de Cobre: every ten mana spent, one more of maximum.</summary>
        private void NoteManaSpent(Big spent)
        {
            if (spent <= 0) return; manaSpent = Saturate(manaSpent + spent);
            var coil = RelicPower("copper_coil"); if (coil <= 0) return;
            var steps = (manaSpent / BreakerContent.CoilMana).Count(1000000000) - coilsPaid; if (steps <= 0) return;
            coilsPaid += steps; manaMaximum = Saturate(manaMaximum + (Big)steps * coil); Tell("coil", null, (Big)steps * coil);
        }

        // ------------------------------------------------------------------ cards that get better
        /// <summary>Matrioska: another one with twice the block; the last one doubles all the block there is.</summary>
        private void Nest()
        {
            var doll = resolvingCard; if (doll == null) return;
            if (doll.Growth >= BreakerContent.DollSteps - 1) { Tell("dolls", null, Block); AddBlock(Block); return; }
            if (hand.Count >= HandMaxSize) return;
            var inside = Hatched(Plain(doll).Scaled(200).WithGrowth(doll.Growth + 1)); if (doll.Cost != 1) inside = inside.WithCost(1);
            inside.Origin = -1; fleeting.Add(inside); fading.Add(inside); hand.Add(Making(inside, "hand")); drawnToHand++; EffectVersion++;
        }

        /// <summary>One more level of improvement: the first is El Brujo's; from then on every number is a third stronger (a card without numbers gets cheaper).</summary>
        internal static CardDefinition Improved(CardDefinition card)
        {
            if (!card.Upgraded) { var plus = card.Upgrade(); return card.Origin == plus.Origin ? plus.Copy() : plus.WithMarks(card); }
            return HasNumbers(card) ? card.Scaled(133) : card.Cost > 0 ? card.WithCost(card.Cost - 1) : card;
        }

        private void Hammer()
        {
            for (var k = 0; k < smithies && hand.Count > 0; k++)
            {
                var at = hand.FindIndex(Changeable); if (at < 0) return;
                var from = hand[at]; var to = Improved(from); if (ReferenceEquals(from, to)) return;
                Become(from, to); Tell("smithy", null, 0, to.Name);
            }
        }

        private void Ascend()
        {
            var pool = RunContent.ForHero(Hero.Kind).Where(c => !UniqueContent.Unplayable(c.Id)).ToArray();
            for (var i = 0; i < hand.Count; i++)
            {
                var card = hand[i]; if (!Changeable(card)) continue;
                if (card.Rarity >= 5) { if (card.Chroma != ChromaKind.Diamond) Become(card, card.WithChroma(card.Chroma == ChromaKind.None ? Gilded(card).Chroma : ChromaKind.Diamond)); continue; }
                var options = pool.Where(c => c.Rarity == card.Rarity + 1).ToArray(); if (options.Length == 0) continue;
                var other = options[random.Next(options.Length)].Copy(); if (card.Upgraded) other = other.Upgrade().Copy(); if (card.Chroma != ChromaKind.None) other = other.WithChroma(card.Chroma);
                other.Origin = -1; Transformed(other); Become(card, other);
            }
            Tell("ascended", null, hand.Count);
        }

        private void CastSteel()
        {
            Big damage = 0, block = 0; var melted = 0;
            for (var i = hand.Count - 1; i >= 0; i--)
            {
                var card = hand[i]; if (card.Kind != CardKind.Status) { var (d, b) = PrintedOf(card); damage += d * card.CastCount; block += b * card.CastCount; }
                exhausted.Add(Behind(card)); jokers.Remove(card); borrowed.Remove(card); hand.RemoveAt(i); melted++;
            }
            Create(BreakerContent.Forged(damage * 2, block * 2), true); Tell("cast_steel", null, damage * 2, melted.ToString());
        }

        /// <summary>A wolf that killed, a spark that was cast: the card is another one from now on.</summary>
        private void GrowPlayed(CardDefinition card)
        {
            GrowLegend(card); var kills = huntKills; var casts = studyCasts; huntKills = studyCasts = 0; var half = HasRelic(BreakerContent.PetBook);
            if (kills > 0 && BreakerContent.IsWolf(card.Id))
            {
                if (card.Origin >= 0) hunted[card.Origin] = Few((hunted.TryGetValue(card.Origin, out var before) ? before : 0L) + kills);
                var fed = BreakerContent.Fed(card, kills, half); Become(card, fed); Tell(fed.Id == card.Id ? "wolf_fed" : "wolf_grown", null, fed.Growth, fed.Name);
            }
            if (casts > 0 && (card.Id == BreakerContent.Spark || card.Id == BreakerContent.WiseSpark))
            {
                if (card.Origin >= 0) studied[card.Origin] = Few((studied.TryGetValue(card.Origin, out var before) ? before : 0L) + casts);
                var wiser = BreakerContent.Taught(card, casts, half); Become(card, wiser); if (wiser.Id != card.Id) Tell("spark_wise", null, 0, wiser.Name);
            }
        }

        /// <summary>What La Quimera keeps of a card: its numbers always; its effects when a fusion could hold them (nothing with Agotar, X or that asks to be alone).</summary>
        public static CardDefinition Digest(CardDefinition chimera, CardDefinition food)
        {
            var layers = chimera.Effects.ToList(); var whole = food.Kind != CardKind.Status && CardFusion.Fusible(food) && !CardFusion.Exhausts(food) && !UniqueContent.SpendsAllMana(food) && food.Id != BreakerContent.Chimera;
            Big damage = 0, block = 0; var times = food.CastCount; var draws = 0;
            foreach (var layer in CardFusion.LayersOf(food))
            {
                if (layer.Condition == EffectCondition.Always) { damage += layer.Damage * times; block += layer.Block * times; if (whole) draws += layer.Draw; }
                if (!whole) continue;
                var commands = layer.Commands.Concat(layer.TurnCommands).Where(c => c.Kind != CommandKind.Equip).ToArray(); var condition = layer.Condition != EffectCondition.Always;
                if (commands.Length == 0 && !layer.Element.HasValue && (!condition || layer.Damage == 0 && layer.Block == 0 && layer.Draw == 0 && layer.Mana == 0)) continue;
                var bite = new EffectLayer(layer.Condition, condition ? layer.Damage : 0, condition ? layer.Block : 0, condition ? layer.Draw : 0, layer.Mana, layer.Element, layer.Stacks, layer.AllEnemies, commands, text: food.Name);
                var same = layers.FindIndex(1, l => l.Condition == bite.Condition && l.Text == bite.Text && l.Element == bite.Element && l.Commands.Count == bite.Commands.Count);
                if (same >= 1) layers[same] = Sum(layers[same], bite); else if (layers.Count < BreakerContent.DevourLayers) layers.Add(bite);
            }
            var root = layers[0]; layers[0] = new EffectLayer(EffectCondition.Always, root.Damage + damage, root.Block + block, Num.Min(10, root.Draw + draws), root.Mana, root.Element, root.Stacks, root.AllEnemies, root.Commands.ToArray(), root.TurnCommands.ToArray(), root.Text);
            return new CardDefinition(chimera.Id, chimera.Name, chimera.Cost, layers[0].Damage, layers[0].Block, layers[0].Draw, 0, chimera.Upgraded, chimera.Rarity, chimera.ClassId, chimera.Theme, effects: layers.ToArray(), kind: CardKind.Attack)
                .WithMarks(chimera).WithGrowth(chimera.Growth + 1);
        }
        /// <summary>The same bite twice: its numbers add up.</summary>
        private static EffectLayer Sum(EffectLayer a, EffectLayer b) => new EffectLayer(a.Condition, a.Damage + b.Damage, a.Block + b.Block, Num.Min(10, a.Draw + b.Draw), a.Mana + b.Mana, a.Element, a.Stacks + b.Stacks, a.AllEnemies,
            a.Commands.Zip(b.Commands, (x, y) => x.Kind == y.Kind && StrategyContent.HasNumber(x) ? new CardCommand(x.Kind, x.Amount + y.Amount, x.Times) : x).ToArray(), text: a.Text);

        // ------------------------------------------------------------------ equal cards melt
        private static (string id, Big scale, int growth) Mold(CardDefinition card) => (card.Id, card.NumberScale, card.Id == BreakerContent.Doll ? card.Growth : 0);
        /// <summary>The first pair of equal cards of the hand becomes one with <paramref name="percent"/> of its numbers and the lower cost. False: there is no pair.</summary>
        private bool MeltPair(Big percent)
        {
            for (var i = 0; i < hand.Count; i++)
            {
                var a = hand[i]; if (!Changeable(a) || !HasNumbers(a) || jokers.ContainsKey(a) || borrowed.Contains(a)) continue; var mold = Mold(a);
                for (var j = i + 1; j < hand.Count; j++)
                {
                    var b = hand[j]; if (jokers.ContainsKey(b) || borrowed.Contains(b) || !Mold(b).Equals(mold)) continue;
                    // the real one of the two stays (a false copy leaves the fight when played); the better version of both
                    var keep = fleeting.Contains(a) && !fleeting.Contains(b) ? b : a; var other = ReferenceEquals(keep, a) ? b : a; var made = keep.Upgraded || !other.Upgraded ? keep : other.WithMarks(keep);
                    if (other.Chroma > made.Chroma) made = made.WithChroma(other.Chroma);
                    var one = made.Scaled(percent); if (Num.Min(a.Cost, b.Cost) != one.Cost) one = one.WithCost(Num.Min(a.Cost, b.Cost)); if (ReferenceEquals(one, keep)) return false;
                    var free = freeTurn.Contains(a) || freeTurn.Contains(b); hand.RemoveAt(j); foreach (var set in new[] { fleeting, freeTurn, transformed, held, fading }) set.Remove(other);
                    Inherit(keep, one); hand[i] = one; if (free) freeTurn.Add(one); handChanges.Add((a, one)); EffectVersion++;
                    Tell("melt", null, one.NumberScale, one.Name); return true;
                }
            }
            return false;
        }
        /// <summary>Dos en Una: as long as there is a pair.</summary>
        private void MeltHand() { if (melters <= 0 || Finished) return; for (var guard = 0; guard < 64 && MeltPair(BreakerContent.MeltPercent * (Big)melters); guard++) { } }

        // ------------------------------------------------------------------ luck and gold
        private void Roulette(Big times)
        {
            var wins = UseRig(); for (var rolls = LuckyRolls(); rolls > 0 && !wins; rolls--) wins = random.Next(6) > 0;
            if (wins) { Tell("roulette_won", null, times); TimesMulti(times * BreakerContent.One); } else { Tell("roulette_lost", null, Hp / 2); LoseOwnHp(Hp / 2); }
        }

        /// <summary>Moneda con Filo: the gold that comes in cuts somebody.</summary>
        private void CoinCuts(Big gold) { if (gold > 0) Wake(When.Gold, gold); if (coinBlades > 0 && gold > 0 && !Finished) HitRandom(gold * coinBlades, "r_moneda_con_filo"); }

        /// <summary>Gold she wins in the middle of a fight: kept for the end of it, or in her hand at once when it cuts.</summary>
        private void EarnGold(Big amount) { if (amount <= 0) return; if (coinBlades > 0) GainGold(amount); else GoldEarned = Saturate(GoldEarned + amount); }

        private void MercenariesStrike()
        {
            for (var i = 0; i < mercenaries.Count; i++)
            {
                if (Finished) return;
                var (card, turns) = mercenaries[i]; var fee = BreakerContent.MercenaryFee * Big.PowerOfTwo(turns);
                if (purse == null || !purse.Spend(fee))
                {
                    mercenaries.RemoveAt(i--); Tell("mercenary_gone", null, fee);
                    if (!mercenaries.Any(m => ReferenceEquals(m.card, card))) powers.Remove(card);
                    continue;
                }
                mercenaries[i] = (card, turns + 1); Tell("mercenary", null, fee); HitRandom(Num.Max(1, UniqueContent.TotalOf(card, CommandKind.Mercenary)) * Big.PowerOfTwo(turns), BreakerContent.Mercenary);
            }
        }

        // ------------------------------------------------------------------ el Titán
        /// <summary>More maximum life (and that much life); <paramref name="forever"/>: the run keeps it.</summary>
        private void GrowHero(Big more, bool forever)
        {
            if (more <= 0) return;
            Hero = Hero.WithBonuses(0, 0, more); Hp += more; if (forever) { maxHpWon = Saturate(maxHpWon + more); Tell("max_hp", null, more); }
            BeatHeart(); EffectVersion++;
        }
        /// <summary>Latido del Titán: the Strength her maximum life is worth now.</summary>
        private void BeatHeart()
        {
            if (heartbeats + fastHeartbeats <= 0) return; var worth = Hero.MaxHp / BreakerContent.HeartStep * heartbeats + Hero.MaxHp / BreakerContent.BetterHeartStep * fastHeartbeats; if (worth <= heartStrength) return;
            var more = worth - heartStrength; heartStrength = worth; GainStrength(more);
        }

        // ------------------------------------------------------------------ what is given up
        private void RaiseDead()
        {
            var dead = exhausted.Where(c => Changeable(c) && !ReferenceEquals(c, resolvingCard) && c.Id != "m_dia_de_muertos").OrderByDescending(c => c.Rarity).ThenByDescending(c => c.Cost).ToList(); var back = 0;
            foreach (var card in dead)
            {
                if (hand.Count >= HandMaxSize) break;
                exhausted.RemoveAt(exhausted.LastIndexOf(card)); hand.Add(card); freeTurn.Add(card); drawnToHand++; back++;
            }
            NoteReturned(); Tell("raised", null, back); EffectVersion++;
        }
        /// <summary>Some cards left the exhausted pile: what counts the ones that enter it starts again from here.</summary>
        private void NoteReturned() { ashSeen = Num.Min(ashSeen, exhausted.Count); pyreSeen = Num.Min(pyreSeen, exhausted.Count); }

        /// <summary>Pira: the cards burnt since the last look; <paramref name="now"/>: they raise the Multi of this turn too.</summary>
        private void FeedPyre(bool now)
        {
            if (pyres <= 0) return; var more = exhausted.Count - pyreSeen; pyreSeen = exhausted.Count; if (more <= 0) return;
            burnt += more; HeroStatuses.Set(StatusKind.Burnt, burnt); if (now) AddMulti((Big)more * pyres);
        }

        /// <summary>The relics she has in this fight that were hers when it began.</summary>
        private IEnumerable<OwnedRelic> Relics() => relicsByTag.Values.SelectMany(g => g).Where(r => !lent.Contains(r) && !LegendContent.IsTrait(r.Definition.Tag));   // what she was born with is not hers to give
        private static CardDefinition RelicAsOption(OwnedRelic relic, int index) => new CardDefinition(BreakerContent.RelicOption + index, relic.Definition.Name, 0, 0, 0, rarity: Math.Max(1, Math.Min(5, relic.Definition.Rarity)), chroma: relic.Chroma);
        /// <summary>The relic an option of the altar stands for (null: it stands for none).</summary>
        public OwnedRelic RelicOf(CardDefinition option) => option != null && option.Id.StartsWith(BreakerContent.RelicOption, StringComparison.Ordinal) && int.TryParse(option.Id.Substring(BreakerContent.RelicOption.Length), out var at) ? Relics().ElementAtOrDefault(at) : null;

        private void GiveRelic(OwnedRelic relic)
        {
            if (relic == null || !relicsByTag.TryGetValue(relic.Definition.Tag, out var group) || !group.Remove(relic)) return;
            if (group.Count == 0) relicsByTag.Remove(relic.Definition.Tag);
            sacrificed.Add(relic); Tell("relic_burnt", null, 0, relic.Definition.Name); EffectVersion++; Ask(CommandKind.AltarRaise, 1);
        }
        private void RaiseRelic(OwnedRelic relic)
        { if (relic == null || relic.Chroma == ChromaKind.Diamond) return; relic.Promote(relic.Chroma + 1); Tell("relic_raised", null, relic.Multiplier, relic.Definition.Name); EffectVersion++; }

        private void LendRelic()
        {
            var own = RunContent.ClassOf(Hero.Kind); var pool = BreakerContent.Lendable.Select(RunContent.RelicByTag).Where(r => r != null && (r.ClassId == "neutral" || r.ClassId == own) && !relicsByTag.ContainsKey(r.Tag)).ToArray(); if (pool.Length == 0) return;
            var relic = new OwnedRelic(pool[random.Next(pool.Length)]); relicsByTag[relic.Definition.Tag] = new List<OwnedRelic> { relic }; lent.Add(relic); LearnRules();
            if (relic.Definition.Tag == "crucible") crucibleCharges = Few(crucibleCharges + 1L);
            Tell("relic_lent", null, 0, relic.Definition.Name + "|" + relic.Definition.Tag); EffectVersion++;
        }

        // ------------------------------------------------------------------ La Legión, La Carga, El Arsenal
        private void ShowRanks() { HeroStatuses.Set(StatusKind.Soldiers, soldiers); HeroStatuses.Set(StatusKind.Captains, captains); HeroStatuses.Set(StatusKind.Generals, generals); EffectVersion++; }
        private void Promote()
        {
            var up = soldiers / BreakerContent.CaptainSoldiers; soldiers -= up * BreakerContent.CaptainSoldiers; captains += up;
            var stars = captains / BreakerContent.GeneralCaptains; captains -= stars * BreakerContent.GeneralCaptains; generals += stars; ShowRanks(); Tell("promoted", null, up, stars.ToString());
        }
        /// <summary>What a Capitán hits for (with La Última Reina, with her Strength too).</summary>
        public Big CaptainBlow => BreakerContent.CaptainDamage + (queens > 0 ? Strength : 0);
        private void CaptainsStrike()
        {
            var all = captains; if (all <= 0 || enemies.All(e => !e.Alive)) return;
            var each = all.Count(StrategyContent.SoldiersApart); for (var i = 0; i < each && !Finished; i++) HitRandom(CaptainBlow, CaptainsId);
            foreach (var share in InRanks(all - each)) { Throw(share.enemy, share.soldiers * CaptainBlow, CaptainsId); if (Filming) sideBlows[sideBlows.Count - 1].Count = share.soldiers; }
        }
        /// <summary>The ranks fill up as her turn begins.</summary>
        private void Recruit()
        {
            Big more = captains + soldiers / BreakerContent.MarshalSoldiers * RelicPower("marshal_baton"); AddSoldiers(more);
            if (generals > 0 && soldiers > 0) AddSoldiers(soldiers * (Big.PowerOfTwo(generals) - 1));
        }

        private void AllAtOnce(int target)
        {
            if (soldiers <= 0) return;
            const int Apart = 60; var blows = soldiers * soldiers; var each = blows.Count(Apart); Tell("all_at_once", null, blows); List<SideBlow> ranks = null;
            void Strike(EnemyState foe, Big many) { var (hp, opened) = (foe.Hp, foe.OpenedInAll); foe.Damage(SoldierBlow * many); Went(ref ranks, foe, many, hp, opened); }
            for (var i = 0; i < each && Aim(ref target); i++) Strike(enemies[target], 1);
            var rest = blows - each; if (rest <= 0) { TellRanks(ranks); return; }
            for (var guard = 0; guard < 16 && rest > 0 && Aim(ref target); guard++)   // the rest at once: as many as it takes to bring each one down
            {
                var enemy = enemies[target]; var hurt = Num.Max(1, enemy.BlowOf(SoldierBlow)); var needed = Num.Min(rest, (enemy.Hp + enemy.Block + hurt - 1) / hurt);
                if (needed <= 0) needed = rest; rest -= needed; Strike(enemy, needed); if (enemy.Alive && rest > 0) { Strike(enemy, rest); rest = 0; }
            }
            TellRanks(ranks);
        }

        /// <summary>What a card takes from the Carga (Muelle Viejo: only half).</summary>
        private void SpendCharge()
        {
            if (Floored) return;   // Tocar Fondo
            var spring = RelicPower("old_spring"); charge = spring <= 0 ? 0 : charge - charge / Big.PowerOfTwo(spring);
            if (charge > 0) HeroStatuses.Set(StatusKind.Charge, charge); else HeroStatuses.Remove(StatusKind.Charge);
        }
        private void SpringCharge()
        {
            if (springs <= 0 || charge <= 0) return;
            var more = Num.Max(1, charge * springs / 2); charge += more; HeroStatuses.Set(StatusKind.Charge, charge); Tell("spring", null, more);
        }

        /// <summary>One blow with every Arma equipped in this fight, each with what it does.</summary>
        private void WholeArsenal(int target, Big damage)
        {
            foreach (var weapon in everEquipped.ToArray())
                for (var times = 0; times < weapon.CastCount; times++)
                {
                    if (!Aim(ref target)) return;
                    var enemy = enemies[target]; var before = enemy.Hp + enemy.Block; HeroHit(target, damage + (weapon.Id == StrategyContent.Axe ? StrategyContent.ArmNumber(weapon) : 0));
                    var dealt = before - enemy.Hp - enemy.Block + (enemy.Alive ? 0 : Num.Max(0, enemy.Overkill));
                    if (weapon.Id == StrategyContent.Mace && Aim(ref target)) HeroHit(target, StrategyContent.ArmNumber(weapon));
                    var others = enemies.Where(e => e.Alive && e != enemy).ToArray();
                    if (weapon.Id == StrategyContent.Spear && dealt > 0 && others.Length > 0) Throw(others[random.Next(others.Length)], (dealt + 1) / 2, StrategyContent.Spear);
                    if (weapon.Id == StrategyContent.Scythe && !enemy.Alive) { pendingDraws++; if (enemy.Overkill > 0 && others.Length > 0) Throw(others[random.Next(others.Length)], enemy.Overkill, StrategyContent.Scythe); }
                }
        }

        // ------------------------------------------------------------------ Relojería, Invierno, El Grimorio
        /// <summary>A Cita has been kept: Bucle Temporal writes it down again and the Segunda Manecilla makes the next ones stronger.</summary>
        private void AfterDate(Appointment d)
        {
            var hand2 = RelicPower("second_hand", BreakerContent.DateGrowth); if (hand2 > 0) { dateForce += hand2; Tell("second_hand", null, dateForce); }
            for (var k = 0; k < loops; k++)
            {
                var card = d.Card; if (card != null) { card = card.Copy(); card.Origin = -1; fleeting.Add(card); }
                AddDate(new Appointment(d.Kind, BreakerContent.LoopTurns, d.Amount, d.EnemyId, card));
            }
            if (loops > 0) Tell("loop", null, loops);
        }

        /// <summary>An enemy has just frozen: the snowballs roll and the Carámbano falls.</summary>
        private void Frosted(EnemyState enemy)
        {
            foreach (var pile in new[] { hand, draw, discard, exhausted })
                for (var i = 0; i < pile.Count; i++)
                    if (UniqueContent.Has(pile[i], CommandKind.Snowball)) { var ball = pile[i]; var bigger = ball.WithExtraDamage(PrintedDamage(ball)); Become(ball, bigger); }
            var drip = RelicPower("icicle", BreakerContent.IcicleDamage); if (drip <= 0) return;
            icicles++; RawArea((Big)drip * icicles, "icicle");
        }

        /// <summary>Corazón de Glaciar: the ice that breaks gives back twice what it held. True: it did.</summary>
        private bool BreakIce(EnemyState enemy, bool enemyTurn = false)
        {
            if (glaciers <= 0 || enemy.IceHeld <= 0 || enemy.Statuses[StatusKind.Frozen] > 0) return false;
            var held = enemy.IceHeld; enemy.IceHeld = 0; enemy.Statuses.Remove(StatusKind.IceStore); if (!enemy.Alive) return false;
            if (enemyTurn) Tell("ice_broke", enemy, enemy.Damage(held * 2 * glaciers)); else Throw(enemy, held * 2 * glaciers, BreakerContent.Glacier);
            return true;
        }
        private void SettleIce() { if (glaciers > 0) for (var i = 0; i < enemies.Count; i++) { enemies[i].Glacier = true; BreakIce(enemies[i]); if (enemies[i].IceHeld > 0) enemies[i].Statuses.Set(StatusKind.IceStore, enemies[i].IceHeld); } }

        private void AbsoluteZero(Big least)
        {
            foreach (var enemy in enemies) if (enemy.Alive) for (var i = 0; i < 4; i++) enemy.Statuses.Add(StatusKind.Fire + i, enemy.Statuses[StatusKind.Fire + i]);
            foreach (var enemy in enemies.ToArray())
                if (enemy.Alive && Enumerable.Range(0, 4).Any(i => enemy.Statuses[StatusKind.Fire + i] >= least)) Freeze(enemy, 1 + (enemy.Definition.Boss || enemy.Definition.Elite ? 0 : RelicPower("frost_crystal")));
            Tell("absolute_zero");
        }

        /// <summary>There is a Página in the fight that is not of diamond yet (Tinta de Oro).</summary>
        public bool CanGildPage => AllPiles().Any(c => c.Id == StrategyContent.Page && c.Chroma != ChromaKind.Diamond);
        private void GildPage()
        {
            if (!CanGildPage) { GainEffectBlock(StrategyContent.DryInkBlock); Tell("dry_ink"); return; }
            foreach (var page in AllPiles().Where(c => c.Id == StrategyContent.Page && c.Chroma != ChromaKind.Diamond).ToArray()) Become(page, page.WithChroma(page.Chroma + 1));
            goldInks++; if (resolvingCard != null && resolvingCard.Origin >= 0) spentInks.Add(resolvingCard.Origin);
            Tell("ink", null, 1, "Página dorada");
        }

        // ------------------------------------------------------------------ Veneno, Dagas
        /// <summary>The Veneno of everybody bites at once and does not go down.</summary>
        private void PoisonBites(string source)
        {
            var first = true;
            foreach (var enemy in enemies) if (enemy.Alive && enemy.Statuses[StatusKind.Poison] > 0) { Drain(enemy, enemy.Statuses[StatusKind.Poison], source, !first); first = false; }
        }
        /// <summary>Life an enemy loses without being struck, shown as what threw it.</summary>
        private void Drain(EnemyState enemy, Big amount, string source, bool together)
        {
            var lost = enemy.LoseHp(amount); if (!Filming) return;
            sideBlows.Add(new SideBlow { Source = source, EnemyId = enemy.Id, Lost = lost, Killed = !enemy.Alive, Phase = blowPhase, Volley = together ? volley : ++volley, Cast = castNow });
        }

        /// <summary>Daga Madre: five thrown, and the next one is all of them for everybody. True: this one was the Daga Maestra.</summary>
        private bool ThrowMaster()
        {
            if (mothers <= 0 || daggersKept < BreakerContent.MasterDaggers) return false;
            var all = daggerSum * mothers * BreakerContent.MotherTimes; daggersKept = 0; daggerSum = 0; Tell("master_dagger", null, all); var crit = ObsidianForce();
            RawArea(Multiplied(all, crit), BreakerContent.MasterDagger); return true;
        }
        /// <summary>Daga de Obsidiana: a Daga Oculta carries the Multi and can be a Crítico.</summary>
        private Big ObsidianForce() => HasRelic("obsidian_dagger") ? Multiplied(multi, RollCrit()) : BreakerContent.One;

        // ------------------------------------------------------------------ locuras
        private void Equalize()
        {
            var best = Num.Max(Num.Max(Strength, DexterityNow), LuckNow);
            if (best > Strength) GainStrength(best - Strength); if (best > DexterityNow) bonusDexterity = Saturate(bonusDexterity + best - DexterityNow); if (best > LuckNow) GainLuck((best - LuckNow).Count(1000000000));
            Tell("equalized", null, best);
        }

        private static readonly StatusKind[] Evils = { StatusKind.Poison, StatusKind.Marked, StatusKind.Weak, StatusKind.Vulnerable, StatusKind.Fire, StatusKind.Water, StatusKind.Earth, StatusKind.Air, StatusKind.Frozen, StatusKind.Rune };
        private static void DoubleEvils(EnemyState enemy) { foreach (var kind in Evils) enemy.Statuses.Add(kind, enemy.Statuses[kind]); }
        private static readonly StatusKind[] OwnEvils = { StatusKind.Poison, StatusKind.Weak, StatusKind.Vulnerable, StatusKind.Frail, StatusKind.Entangled, StatusKind.Bleed, StatusKind.Necrosis, StatusKind.Exhaustion, StatusKind.Frostbite, StatusKind.Embers, StatusKind.Static };
        private void MirrorEvils(EnemyState enemy)
        {
            Big moved = 0; if (!enemy.Alive) return;
            foreach (var kind in OwnEvils)
            {
                var n = HeroStatuses[kind]; if (n <= 0) continue;
                HeroStatuses.Remove(kind); moved += n; var to = LearnedStatus(kind) ?? StatusKind.Weak; if (to == StatusKind.Poison) PoisonEnemy(enemy, n * 2); else enemy.Statuses.Add(to, n * 2);
            }
            Tell("mirror_evils", enemy, moved * 2);
        }

        private void DrawRule()
        {
            rule = TurnRule.None; HeroStatuses.Remove(StatusKind.RuleOfTurn); if (ruleSets <= 0) return;
            var left = new List<TurnRule> { TurnRule.Free, TurnRule.Twice, TurnRule.Loud, TurnRule.BlockStrikes };
            for (var k = 0; k < ruleSets && left.Count > 0; k++) { var at = random.Next(left.Count); rule |= left[at]; Tell("rule", null, (int)left[at]); left.RemoveAt(at); }
            HeroStatuses.Set(StatusKind.RuleOfTurn, (int)rule);
        }

        // ------------------------------------------------------------------ the choices
        /// <summary>The Quimera that is eating.</summary>
        private CardDefinition devourer;
        private List<CardDefinition> BreakerOptions(CommandKind kind, Big amount)
        {
            switch (kind)
            {
                case CommandKind.InflatePrice: return hand.Where(c => Changeable(c) && HasNumbers(c)).ToList();
                case CommandKind.Devour: return devourer == null ? new List<CardDefinition>() : hand.Where(c => !c.PlayOnDraw && !jokers.ContainsKey(c) && !borrowed.Contains(c) && !ReferenceEquals(c, devourer)).ToList();
                case CommandKind.PrintingPlate: return hand.Where(Changeable).ToList();
                case CommandKind.BlackMarket: return hand.Where(c => !c.PlayOnDraw && !jokers.ContainsKey(c) && !borrowed.Contains(c)).ToList();
                case CommandKind.Certify: return hand.Where(c => fleeting.Contains(c) && Changeable(c) && RunContent.CardById(c.Id) != null).ToList();
                case CommandKind.AltarGive: return Relics().Count() < 2 ? new List<CardDefinition>() : Relics().Select(RelicAsOption).ToList();
                case CommandKind.AltarRaise: return Relics().Select(RelicAsOption).Where(o => o.Chroma != ChromaKind.Diamond).ToList();
                default: return Sums(Gold, amount).Select(g => GoldAsOption(g, amount)).ToList();
            }
        }

        /// <summary>Cheque en Blanco: what she can sign for: a bit, a quarter, half and everything.</summary>
        internal static List<Big> Sums(Big gold, Big each)
        {
            var most = gold / each; var steps = new List<Big>(); if (most <= 0) return steps;
            foreach (var n in new[] { (Big)1, most / 4, most / 2, most }) if (n > 0 && !steps.Contains(n)) steps.Add(n);
            return steps.Select(n => n * each).ToList();
        }
        private static CardDefinition GoldAsOption(Big gold, Big each) => new CardDefinition(BreakerContent.GoldOption, gold + " de oro", 0, 0, 0, rarity: 4, kind: CardKind.Skill,
            effects: new[] { new EffectLayer(EffectCondition.Always, 0, commands: new[] { new CardCommand(CommandKind.Bribe, gold) }, text: "+" + gold / each + " Multi") });

        private bool ResolveBreaker(CardPick pick, CardDefinition card)
        {
            switch (pick.Kind)
            {
                case CommandKind.InflatePrice:
                    var dear = card.Scaled(pick.Amount); if (card.Cost > 0) dear = dear.WithCost((int)Math.Min(99, card.Cost * 2L)); Become(card, dear); Tell("inflated", null, pick.Amount / 100, card.Name); return true;
                case CommandKind.Devour:
                    if (devourer == null) return true;
                    var fuller = Digest(devourer, card); if (devourer.Origin >= 0) meals.Add((devourer.Origin, card));
                    Banish(card); Become(devourer, fuller); devourer = fuller; Tell("devoured", null, 0, card.Name); return true;
                case CommandKind.PrintingPlate:
                    ForgeCopy(card, "forge_copy");
                    for (var k = 0; k < pick.Amount.Count(10); k++) { var copy = Hatched(card.Copy()); copy.Origin = -1; fleeting.Add(copy); draw.Insert(random.Next(draw.Count + 1), copy); }
                    Tell("printed", null, pick.Amount, card.Name); return true;
                case CommandKind.BlackMarket:
                    var stars = card.Kind == CardKind.Status || card.Id.StartsWith("status_", StringComparison.Ordinal) ? 1 : card.Rarity; Banish(card); Tell("sold", null, pick.Amount * stars, card.Name); GainGold(pick.Amount * stars); AddMulti(stars); return true;
                case CommandKind.Certify:
                    fleeting.Remove(card); fading.Remove(card); var real = RunContent.CardById(card.Id); if (card.Upgraded) real = real.Upgrade(); if (card.Chroma != ChromaKind.None) real = real.WithChroma(card.Chroma);
                    certified.Add(real.Copy()); Tell("certified", null, 0, card.Name); return true;
                case CommandKind.BlankCheck:
                    var price = UniqueContent.AmountOf(card, CommandKind.Bribe); if (purse == null || !purse.Spend(price)) return true;
                    Tell("paid", null, price); AddMulti(price / Num.Max(1, pick.Amount)); return true;
                case CommandKind.AltarGive: GiveRelic(RelicOf(card)); return true;
                case CommandKind.AltarRaise: RaiseRelic(RelicOf(card)); return true;
                default: return false;
            }
        }

        // ------------------------------------------------------------------ hooks: the fight begins
        /// <summary>What the relics put in the fight as it begins (the Caja de Música does it again).</summary>
        private void StartRelicsBreaker()
        {
            GainLuck(RelicPower("ivory_die", BreakerContent.IvoryLuck));
            var medals = RelicPower("blood_medals", BreakerContent.MedalStrength); if (medals > 0) GainStrength((Big)medals * WoundCount); StartRelicsLegend();
        }
        private void OpenBreaker() { DrawRule(); StartTurnMulti(); OpenLegend(); }
        /// <summary>The purse of the run is hers: the Caja Fuerte and the Cartera Vacía look inside.</summary>
        private void OpenPurse()
        {
            if (Turn != 1) return;
            AddMulti(Gold / BreakerContent.VaultGold * RelicPower("strongbox")); if (Gold <= 0) AddMulti(RelicPower("empty_wallet", BreakerContent.EmptyPurse)); Wake(When.Purse);
        }

        // ------------------------------------------------------------------ hooks: play
        /// <summary>Casts these rules add to the card being played.</summary>
        private int BreakerCasts(CardDefinition card) => ((rule & TurnRule.Twice) != 0 ? 1 : 0) + (card.Id == BreakerContent.WiseSpark ? 1 : 0) + LegendCasts(card);

        private void AfterPlayBreaker(CardDefinition card, PlayResult result, bool forged)
        {
            SpendMulti(card);
            if (beats > 0 && result.Combo) AddMulti((Big)beats * result.Casts * result.ComboTimes);
            if (forged) { var bills = RelicPower("bill_machine", BreakerContent.BillGold); if (bills > 0) { Tell("bill_machine", null, bills); GainGold(bills); } }
            if (boughtNow > 0 && !Finished && UniqueContent.Has(card, CommandKind.BuyVictory)) { Tell("win_bought"); foreach (var enemy in enemies) if (enemy.Alive) enemy.Vanquish(); }
            SettleBreaker();
        }
        /// <summary>After anything that moves cards or breaks ice.</summary>
        private void SettleBreaker() { FeedPyre(true); SettleIce(); MeltHand(); bestBlow = BestBlow; }

        /// <summary>Every fourth card (Pulso Venenoso).</summary>
        private void CountPulse()
        {
            var beats = (playedCombat % BreakerContent.PulseCards == 0 ? pulses : 0) + (playedCombat % BreakerContent.BetterPulseCards == 0 ? quickPulses : 0);
            for (var k = 0; k < beats; k++) PoisonBites("r_pulso_venenoso");
        }

        // ------------------------------------------------------------------ hooks: turns
        /// <summary>End of the hero's turn: who is paid by the turn, the mana that waits and the Multi that goes.</summary>
        private void EndTurnBreaker()
        {
            MercenariesStrike();
            var lemon = RelicPower("lemon_cell"); if (lemon > 0 && Mana > 0) { bonusAttack = Saturate(bonusAttack + Mana * lemon); Tell("lemon_cell", null, Mana * lemon); }
            if (reactors > 0 && Mana > 0)
            {
                var grown = Mana * Big.PowerOfTwo(reactors); storedMana = Num.Max(storedMana, HasRelic("burnt_abacus") ? grown - Mana : grown); Tell("reactor", null, grown);
            }
            EndTurnLegend(); FeedPyre(true); SettleIce(); SettleMulti(); rule = TurnRule.None; HeroStatuses.Remove(StatusKind.RuleOfTurn);
        }

        /// <summary>Start of the hero's turn, right after her mana came back and before anything else happens.</summary>
        private void StartTurnBreaker()
        {
            kindsOfTurn = 0; FeedPyre(false); DrawRule(); StartTurnMulti(); Recruit(); StartTurnLegend();
            for (var k = 0; k < RelicPower("pocket_cobra"); k++) PoisonBites("pocket_cobra");
        }
        /// <summary>After the new hand is drawn.</summary>
        private void AfterHandBreaker()
        {
            Hammer(); for (var k = 0; k < RelicPower("glue_pot"); k++) if (!MeltPair(BreakerContent.GluePercent)) break;
            AfterHandLegend(); MeltHand();
        }

        private void CloneBreaker(CombatState copy)
        {
            copy.mercenaries = new List<(CardDefinition, int)>(mercenaries); copy.hunted = new Dictionary<int, int>(hunted); copy.studied = new Dictionary<int, int>(studied); copy.meals = new List<(int, CardDefinition)>(meals);
            copy.goneForever = new HashSet<int>(goneForever); copy.certified = new List<CardDefinition>(certified); copy.sacrificed = new List<OwnedRelic>(sacrificed);
            copy.lent = lent.Select(l => copy.relicsByTag.TryGetValue(l.Definition.Tag, out var g) && g.Count > 0 ? g[0] : l).ToList();
        }
    }
}
