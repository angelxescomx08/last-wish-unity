using System;
using System.Collections.Generic;
using System.Linq;

namespace LastWish.Domain
{
    /// <summary>Something one of the <see cref="UniqueContent"/> rules did by itself (a comet that lands, a rune that bursts, the
    /// thirteenth card…), so the screen can say it. <see cref="TurnStart"/>: it happened when the hero's turn began.</summary>
    public readonly struct UniqueEvent
    {
        public string Kind { get; }
        public string EnemyId { get; }
        public Big Amount { get; }
        public string Text { get; }
        public bool TurnStart { get; }
        public UniqueEvent(string kind, string enemyId = "", Big amount = default, string text = "", bool turnStart = false)
        { Kind = kind; EnemyId = enemyId ?? ""; Amount = amount; Text = text ?? ""; TurnStart = turnStart; }
    }

    /// <summary>An enemy captured with the Jaula Vacía: it strikes a random enemy at the end of each of the hero's turns.</summary>
    public sealed class CombatAlly
    {
        public EnemyDefinition Definition { get; }
        public Big Damage { get; }
        public CombatAlly(EnemyDefinition definition, Big damage) { Definition = definition ?? throw new ArgumentNullException(nameof(definition)); Damage = Num.Max(0, damage); }
    }

    /// <summary>Rules of the cards and relics in <see cref="UniqueContent"/>. The hooks sit in the play, hit, block and turn code;
    /// with none of them in the fight every hook is a no-op.</summary>
    public sealed partial class CombatState
    {
        /// <summary>Cards played for free inside one play or turn start (Farol, Huella Fantasma): past it they do nothing.</summary>
        private const int MaxFreePlays = 16;

        private List<UniqueEvent> uniqueEvents = new List<UniqueEvent>();
        private List<(CardDefinition from, CardDefinition to)> handChanges = new List<(CardDefinition, CardDefinition)>();
        private List<CardDefinition> pocket = new List<CardDefinition>();
        /// <summary>Identidad Falsa: cards of another class lent for the turn (they leave the fight when played or at its end).</summary>
        private HashSet<CardDefinition> borrowed = new HashSet<CardDefinition>();
        /// <summary>What the Comodín shows in the hand → the Comodín behind it and the card it copied.</summary>
        private Dictionary<CardDefinition, (CardDefinition joker, CardDefinition source)> jokers = new Dictionary<CardDefinition, (CardDefinition, CardDefinition)>();
        private List<EnemyIntent> learned = new List<EnemyIntent>();
        private List<Big> hpAtTurn = new List<Big>();
        private CardDefinition lastPlayed, lastRepeatable;
        private Big lastRepeatableMana, spentMana;
        private int freePlays;
        private Big painHit, bannerHp, bannerStrength, thirteenDamage, debt;
        private int painLessons, playedCombat, ghostSteps;
        private int extraTurns, curses, loot, dollsUsed;
        private bool bareArmor, duel, truce, farewell, stolenTurn;
        private Big bareTimes = 2; private int cloakTimes = UniqueContent.CloakDamage / UniqueContent.CloakFire;
        private Big hitBlock, fatalExcess;
        private EnemyDefinition firstFallen;
        private ElementKind? lastElement;

        // ------------------------------------------------------------------ what the screen reads
        /// <summary>What these rules did in the last play, or in the last end of turn and the turn start after it.</summary>
        public IReadOnlyList<UniqueEvent> UniqueEvents => uniqueEvents;
        /// <summary>Hand cards the last play or turn replaced (Comodín, Identidad Falsa, Forjar en Combate): the object that left
        /// the hand and the one in its place.</summary>
        public IReadOnlyList<(CardDefinition from, CardDefinition to)> HandChanges => handChanges;
        public Big BannerHp => bannerHp;
        /// <summary>Cards played in this fight (Número Trece strikes every 13).</summary>
        public int CardsPlayedCombat => playedCombat;
        /// <summary>The hardest thing to forget: HP the last enemy blow took (Lección de Dolor).</summary>
        public Big LastPain => painHit;
        /// <summary>The card a Comodín copies now (null: nothing played yet).</summary>
        public CardDefinition LastPlayedCard => lastPlayed;
        /// <summary>The card Huella Fantasma will repeat next turn.</summary>
        public CardDefinition GhostCard => ghostSteps > 0 ? lastRepeatable : null;
        public int PocketCount => pocket.Count;
        public IReadOnlyList<CardDefinition> PocketCards => pocket.AsReadOnly();
        /// <summary>Another turn starts as soon as this one ends (Turno Robado).</summary>
        public bool ExtraTurnPending => extraTurns > 0;
        /// <summary>The last <see cref="EndTurn"/> went straight to another turn of the hero.</summary>
        public bool StolenTurn => stolenTurn;
        /// <summary>Heridas Herencia Maldita puts in the run's deck when the fight is over.</summary>
        public int CursesForDeck => curses;
        /// <summary>Enemies killed with Desvalijar: extra cards of better rarity in the reward.</summary>
        public int LootBonus => loot;
        /// <summary>Carta de Despedida was played: the next run starts with this card if the hero dies here (null: nothing to leave).</summary>
        public CardDefinition FarewellGift => farewell ? farewellCard : null;
        private CardDefinition farewellCard;
        /// <summary>The first normal enemy that fell in this fight (Jaula Vacía).</summary>
        public EnemyDefinition FirstFallen => firstFallen;
        public CombatAlly Ally { get; private set; }
        /// <summary>Termómetro Loco: the element that counts double this turn (null without the relic).</summary>
        public ElementKind? ChargedElement => HasRelic("mad_thermometer") ? (ElementKind)((Turn - 1) % 4) : (ElementKind?)null;
        /// <summary>The hero can no longer gain block (Sin Armadura).</summary>
        public bool BareArmor => bareArmor;
        public bool IsBorrowed(CardDefinition card) => card != null && borrowed.Contains(card);
        /// <summary>The Comodín behind a hand card, or null when it is what it looks like.</summary>
        public CardDefinition JokerBehind(CardDefinition card) => card != null && jokers.TryGetValue(card, out var j) ? j.joker : null;

        /// <summary>The captive of the Jaula Vacía joins the fight.</summary>
        public void JoinAlly(EnemyDefinition definition, Big damage) => Ally = definition == null ? null : new CombatAlly(definition, damage);

        /// <summary>Why the hero cannot play a card now, mana aside ("" when she can).</summary>
        public string PlayBlock(CardDefinition card)
        {
            if (card == null) return "Carta no válida";
            if (card.Id == "status_moho" || card.Id == "status_herida" && !WoundsPlayable || UniqueContent.Unplayable(card.Id)) return "Esta carta no se puede jugar";
            if (card.Id == UniqueContent.Joker) return "Juega antes otra carta: el Comodín la copiará";
            if (HeroStatuses[StatusKind.Still] > 0 && card.IsAttack) return "Este turno no puedes jugar Ataques";
            if (BreakerBlock(card) is var broke && broke != "") return broke;
            if (!KeyReady) { var unmet = UnmetCondition(card); if (unmet != "") return unmet; }   // "solo si…" (Llave Falsa opens one)
            if (UniqueContent.Has(card, CommandKind.SwapLife) && enemies.All(e => !e.Alive || e.Definition.Boss)) return "No funciona con jefes";
            if (UniqueContent.Has(card, CommandKind.Polymorph) && enemies.All(e => !e.Alive || e.Definition.Boss || e.Definition.Elite)) return "No funciona con jefes ni élites";
            return "";
        }
        /// <summary>Why the selected enemy does not accept the card ("": it does). Intercambio Astral refuses bosses, Polimorfia elites too,
        /// and Hacer Añicos wants ice.</summary>
        private string TargetRefuses(CardDefinition card)
        {
            if (UniqueContent.Has(card, CommandKind.SwapLife) && (!Target.Alive || Target.Definition.Boss)) return "No funciona con jefes";
            if (UniqueContent.Has(card, CommandKind.Polymorph) && (!Target.Alive || Target.Definition.Boss || Target.Definition.Elite)) return "No funciona con jefes ni élites";
            if (card.Id == StrategyContent.Shatter && UnmetCondition(card) == "" && !IsFrozen(SelectedEnemy)) return "Ese enemigo no está Congelado";
            return "";
        }
        private bool TargetAccepts(CardDefinition card) => TargetRefuses(card) == "";

        private void Tell(string kind, EnemyState enemy = null, Big amount = default, string text = "") =>
            uniqueEvents.Add(new UniqueEvent(kind, enemy?.Id, amount, text, turnStartTracking));

        // ------------------------------------------------------------------ commands
        /// <summary>The commands of these cards. False: not one of them.</summary>
        private bool ExecuteUnique(CardCommand command, EnemyState enemy, int target)
        {
            var n = command.Amount;
            switch (command.Kind)
            {
                case CommandKind.Taunt: Provoke(enemy); return true;
                case CommandKind.EyeForEye: enemy.Damage(EyeDamage(enemy) + n); return true;
                case CommandKind.ShatterArmor: ShatterArmor(n); return true;
                case CommandKind.Duel: StartDuel(enemy); return true;
                case CommandKind.BloodDebt:
                    GainManaOver(UniqueContent.DebtMana); debt = Saturate(debt + n); HeroStatuses.Set(StatusKind.Debt, debt); return true;
                case CommandKind.Forge: Forge(n * spentMana); return true;
                case CommandKind.InstantFoe: if (enemy.Alive) ActNow(enemy); return true;
                case CommandKind.PainLesson: painLessons++; return true;
                case CommandKind.PlantBanner:
                    var flag = UniqueContent.BannerStrength + (n > 0 ? 1 : 0); bannerHp = Saturate(bannerHp + Or(n, UniqueContent.BannerHp)); HeroStatuses.Set(StatusKind.Standard, bannerHp);
                    bannerStrength = Saturate(bannerStrength + flag); GainStrength(flag); return true;
                case CommandKind.BareArmor: bareArmor = true; bareTimes = Num.Max(bareTimes, n); return true;
                case CommandKind.Comet: if (enemy.Alive) AddDate(new Appointment(DateKind.Comet, UniqueContent.CometTurns, n, enemy.Id)); return true;   // a Cita (CombatState.Strategy)
                case CommandKind.RuneTrap: if (enemy.Alive) enemy.Statuses.Add(StatusKind.Rune, n); return true;
                case CommandKind.FlameCloak: HeroStatuses.Add(StatusKind.Fire, n); cloakTimes = Math.Max(cloakTimes, UniqueContent.CloakDamage / UniqueContent.CloakFire + command.Times - 1); return true;
                case CommandKind.ArcaneLink: Link(enemy, n); return true;
                case CommandKind.Pocket: FillPocket(); return true;
                case CommandKind.Overflow: Overflow(n); return true;
                case CommandKind.FamiliarAct: FamiliarAct(n); return true;
                case CommandKind.SwapLife: SwapLife(enemy); return true;
                case CommandKind.TurnBack:
                    var before = hpAtTurn.Count == 0 ? Hp : hpAtTurn[Num.Max(0, Num.Min(hpAtTurn.Count - 1, Turn - 3))];
                    if (before > Hp) { Tell("turn_back", null, before - Hp); Hp = Num.Min(Hero.MaxHp, before); } return true;
                case CommandKind.LearnMove: Learn(enemy); return true;
                case CommandKind.Learned: UseLearned(n.Count(), enemy); return true;
                case CommandKind.LeftHand: case CommandKind.TrapCard: case CommandKind.HandCharm: return true;   // PositionDamage, DiscardAt, CharmDamage
                case CommandKind.SwapBlock:
                    if (!enemy.Alive) return true;
                    var mine = Block; var theirs = enemy.Block; Block = 0; enemy.SetBlock(mine); AddBlock(theirs); return true;
                case CommandKind.Bluff: Bluff(); return true;
                case CommandKind.StealStrength: StealStrength(enemy, n); return true;
                case CommandKind.PlayDead: HeroStatuses.Set(StatusKind.Hidden, 1); return true;
                case CommandKind.Loot: if (LastHit > 0 && !enemy.Alive) { loot++; Tell("loot", enemy); } return true;
                case CommandKind.Thirteen: thirteenDamage = Saturate(thirteenDamage + n); return true;
                case CommandKind.GhostStep: ghostSteps++; return true;
                case CommandKind.FalseIdentity: FalseIdentity(); return true;
                case CommandKind.ExactKill: if (LastHit > 0 && !enemy.Alive && enemy.Overkill == 0) { RefillMana(); Tell("exact", enemy); } return true;
                case CommandKind.DestinyDie: DestinyDie(Or(n, 8), n > 0 ? 3 : 2); return true;
                case CommandKind.Truce:
                    truce = true; HeroStatuses.Set(StatusKind.Truce, 1); foreach (var e in enemies) e.Sheltered = true; return true;
                case CommandKind.CurseDeck:
                    GainManaOver(n); curses++; discard.Add(Making(StatusCard("status_herida"), "discard")); return true;
                case CommandKind.Farewell: farewell = true; return true;
                case CommandKind.StolenTurn: extraTurns++; return true;
                default: return false;
            }
        }

        private void GainManaOver(Big amount) => Mana = Saturate(Mana + amount);
        /// <summary>"Recuperas todo tu maná" (with the Ábaco Quemado: what a turn would have given).</summary>
        private void RefillMana() => Mana = HasRelic("burnt_abacus") ? Saturate(Mana + Hero.MaxMana) : Num.Max(Mana, ManaMaximum);

        /// <summary>Provocar: whatever it was going to do becomes one plain blow (an attack it already planned stays).</summary>
        private void Provoke(EnemyState enemy)
        {
            if (!enemy.Alive || enemy.Intent == null || enemy.Intent.Kind == IntentKind.Attack || enemy.Intent.Kind == IntentKind.Stun) return;
            enemy.Statuses.Remove(StatusKind.Focus);
            enemy.Intent = new EnemyIntent(IntentKind.Attack, EnemyCatalog.Scale(enemy.Definition.Boss || enemy.Definition.Elite ? 14 : 9, enemy.Floor), 1,
                "Provocado", "taunted", "Ha caído en tu provocación: deja lo que iba a hacer y te ataca.");
        }

        /// <summary>What the enemy announces it will do to the hero this turn, between the card's limits.</summary>
        private Big EyeDamage(EnemyState enemy)
        {
            var announced = enemy.Intent != null && enemy.Intent.Kind == IntentKind.Attack ? enemy.HitDamage(HeroStatuses) * Num.Max(1, enemy.Intent.Hits) : 0;
            return Num.Max(UniqueContent.EyeMin, announced);
        }

        private void ShatterArmor(Big damage)
        {
            var all = Block / UniqueContent.ShardBlock; var shards = all.Count(UniqueContent.ShardsApart);
            Block = 0;
            for (var i = 0; i < shards; i++)
            {
                var alive = enemies.Where(e => e.Alive).ToArray();
                if (alive.Length == 0) return;
                HeroHit(enemies.IndexOf(alive[random.Next(alive.Length)]), damage);
            }
            foreach (var share in InRanks(all - shards)) HeroHit(enemies.IndexOf(share.enemy), damage, share.soldiers);   // a rain of them: shared out
        }

        private void StartDuel(EnemyState enemy)
        {
            if (!enemy.Alive) return;
            duel = true;
            foreach (var other in enemies)
            {
                other.Statuses.Remove(StatusKind.Duel); other.Sheltered = truce || other != enemy;
                if (other == enemy) other.Statuses.Set(StatusKind.Duel, 1);
            }
        }

        /// <summary>Forjar en Combate: the hand's attack with the highest printed damage hits harder for the rest of the fight.</summary>
        private void Forge(Big extra)
        {
            if (extra <= 0) return;
            var best = -1; Big most = 0;
            for (var i = 0; i < hand.Count; i++)
            {
                if (!hand[i].IsAttack) continue;
                Big printed = hand[i].Damage.Value;
                if (hand[i].Effects != null) { printed = 0; foreach (var l in hand[i].Effects) if (l.Condition == EffectCondition.Always) printed += l.Damage; }
                if (printed > most) { most = printed; best = i; }
            }
            if (best < 0) return;
            Tell("forge", null, extra, hand[best].Name);
            ReplaceInHand(best, hand[best].WithExtraDamage(extra));
        }

        /// <summary>A hand card becomes another object with the same place, owner (Comodín) and loan (Identidad Falsa).</summary>
        private void ReplaceInHand(int index, CardDefinition to)
        {
            var from = hand[index]; hand[index] = to;
            if (borrowed.Remove(from)) borrowed.Add(to);
            if (jokers.TryGetValue(from, out var j))
            {
                // what was done to the Comodín's copy is done to the copy only: it changes again with the next card
                jokers.Remove(from); jokers[to] = j;
            }
            handChanges.Add((from, to)); EffectVersion++;
        }

        /// <summary>Verdugo Impaciente: the enemy does what it was planning, now, and has nothing left for its own turn. What it
        /// summons arrives with the next enemy turn.</summary>
        private void ActNow(EnemyState enemy)
        {
            if (enemy.Intent == null || enemy.Intent.Extras.SplitInto != null || enemy.Intent.Extras.Flee) return;
            if (enemy.Statuses[StatusKind.Frozen] > 0 && !enemy.Definition.Boss && !enemy.Definition.Elite) { enemy.Statuses.Tick(StatusKind.Frozen); return; }
            EnemyPatterns.BeforeAct(enemy, enemies); AimAtLife();
            var intent = enemy.Intent; Big lost = 0;
            var action = new EnemyAction { Index = enemies.IndexOf(enemy), MoveId = intent.Id };
            var ritual = enemy.Statuses[StatusKind.Ritual];
            if (intent.Kind == IntentKind.Stun) action.Stunned = true; else BeforeActHorde(enemy, action);
            if (!action.Stunned) ActOut(enemy, intent, intent.Extras, action, ref lost);
            if (!action.Stunned) AfterActFloor2(enemy, action, ritual);
            AfterActFloor3(enemy, action); AfterActFloor4(enemy, action); AfterActVariety(enemy, intent.Extras, action);
            lastPlay?.Instant.Add(action);
            if (enemy.Alive && !Defeat) enemy.Intent = EnemyPatterns.Stunned(1);   // spent: it only plans again after its turn
        }

        private void Link(EnemyState enemy, Big alone)
        {
            if (!enemy.Alive) return;
            var others = enemies.Where(e => e.Alive && e != enemy).ToArray();
            if (others.Length == 0) { enemy.Damage(alone); return; }
            Unlink();
            var other = others[random.Next(others.Length)];
            enemy.LinkedTo = other; other.LinkedTo = enemy;
            enemy.Statuses.Set(StatusKind.Linked, 1); other.Statuses.Set(StatusKind.Linked, 1);
        }
        private void Unlink() { foreach (var e in enemies) { e.LinkedTo = null; e.Statuses.Remove(StatusKind.Linked); } }

        private void FillPocket()
        {
            foreach (var card in hand)
            {
                if (borrowed.Remove(card)) { exhausted.Add(card); continue; }   // a lent card cannot be kept
                pocket.Add(Behind(card)); jokers.Remove(card);
            }
            Tell("pocket", null, hand.Count); hand.Clear(); EffectVersion++;
        }

        /// <summary>Desbordar: each mana spent hits every enemy and applies the next element (Fuego, Agua, Tierra, Aire).</summary>
        private void Overflow(Big damage)
        {
            const int Apart = 100; var waves = spentMana.Count(Apart);
            for (var i = 0; i < waves; i++)
            {
                if (enemies.All(e => !e.Alive)) return;
                RawArea(damage);
                var element = (ElementKind)(i % 4); lastElement = element; elementMask |= 1 << (int)element;
                for (var k = 0; k < enemies.Count; k++) ApplyElement(k, element, Charged(element, 1));
            }
            if (spentMana <= waves) return;   // the rest of a flood of mana, in one wave of each element
            var rest = spentMana - waves; RawArea(damage * rest);
            for (var i = 0; i < 4; i++) for (var k = 0; k < enemies.Count; k++) ApplyElement(k, (ElementKind)i, Charged((ElementKind)i, (rest + 3) / 4));
        }

        private void FamiliarAct(Big stacks)
        {
            if (!lastElement.HasValue) return;
            var alive = enemies.Where(e => e.Alive).ToArray();
            if (alive.Length == 0) return;
            var enemy = alive[random.Next(alive.Length)];
            Tell("familiar", enemy, stacks, lastElement.Value.ToString());
            ApplyElement(enemies.IndexOf(enemy), lastElement.Value, stacks);
        }

        /// <summary>Intercambio Astral: the percentages of life change places (nobody dies of it).</summary>
        private void SwapLife(EnemyState enemy)
        {
            if (!enemy.Alive || enemy.Definition.Boss) return;
            Big mine = Hp, theirs = enemy.Hp;
            Hp = Num.Max(1, Num.Min(Hero.MaxHp, (theirs * Hero.MaxHp + enemy.MaxHp / 2) / enemy.MaxHp));
            enemy.SetHp(Num.Max(1, Num.Min(enemy.MaxHp, (mine * enemy.MaxHp + Hero.MaxHp / 2) / Hero.MaxHp)));
            Tell("swap_life", enemy);
        }

        // ------------------------------------------------------------------ Libro de Monstruos
        
        private void Learn(EnemyState enemy)
        {
            var intent = enemy.Intent;
            if (intent == null) return;
            var damage = intent.Kind == IntentKind.Attack ? Num.Max(1, intent.Value) * Num.Max(1, intent.Hits) : 0;
            var block = intent.Block + (intent.Kind == IntentKind.Block ? intent.Value : 0);
            var useful = damage > 0 || block > 0 || intent.Buffs.Any(b => b.Kind == StatusKind.Strength) || intent.Debuffs.Any(d => LearnedStatus(d.Kind) != null) || intent.HealAllies > 0;
            if (!useful) block = 10;   // it was about to do something only an enemy can do (summon, split): she learns to cover herself
            learned.Add(intent);
            var name = string.IsNullOrWhiteSpace(intent.Name) ? "Truco de " + enemy.Definition.Name : intent.Name;
            var card = new CardDefinition(UniqueContent.LearnedPrefix + (damage > 0 ? "ataque" : "habilidad"), name, 0, damage, block, rarity: 3, classId: "mage", theme: "epico",
                effects: new[] { new EffectLayer(EffectCondition.Always, damage, block, commands: new[] { new CardCommand(CommandKind.Learned, learned.Count - 1) }, text: LearnedText(intent)) },
                kind: damage > 0 ? CardKind.Attack : CardKind.Skill);
            if (hand.Count < HandMaxSize) hand.Add(card); else discard.Add(card);
            Tell("learned", enemy, 0, name); EffectVersion++;
        }

        /// <summary>What a debuff meant for the hero does to an enemy (null: nothing there).</summary>
        private static StatusKind? LearnedStatus(StatusKind kind)
        {
            switch (kind)
            {
                case StatusKind.Weak: case StatusKind.Frail: case StatusKind.Entangled: case StatusKind.Exhaustion: return StatusKind.Weak;
                case StatusKind.Vulnerable: return StatusKind.Vulnerable;
                case StatusKind.Poison: case StatusKind.Bleed: case StatusKind.Necrosis: case StatusKind.Frostbite: case StatusKind.Embers: return StatusKind.Poison;
                default: return null;
            }
        }

        /// <summary>The words of a learned move beyond its damage and block.</summary>
        public static string LearnedText(EnemyIntent intent)
        {
            var parts = new List<string>();
            Big weak = default, vulnerable = 0, poison = 0, strength = 0;
            foreach (var d in intent.Debuffs)
            {
                var to = LearnedStatus(d.Kind);
                if (to == StatusKind.Weak) weak += d.Amount; else if (to == StatusKind.Vulnerable) vulnerable += d.Amount; else if (to == StatusKind.Poison) poison += d.Amount;
            }
            foreach (var b in intent.Buffs) if (b.Kind == StatusKind.Strength) strength += b.Amount;
            if (weak > 0) parts.Add("aplica " + weak + " de Débil");
            if (vulnerable > 0) parts.Add("aplica " + vulnerable + " de Vulnerable");
            if (poison > 0) parts.Add("aplica " + poison + " de Veneno");
            if (strength > 0) parts.Add("+" + strength + " de Fuerza");
            if (intent.HealAllies > 0) parts.Add("cura " + intent.HealAllies);
            if (intent.Lifesteal) parts.Add("te cura el daño que haga");
            return string.Join("; ", parts);
        }

        private void UseLearned(int index, EnemyState enemy)
        {
            if (index < 0 || index >= learned.Count) return;
            var intent = learned[index];
            if (enemy.Alive)
                foreach (var d in intent.Debuffs)
                {
                    var to = LearnedStatus(d.Kind);
                    if (to == StatusKind.Poison) PoisonEnemy(enemy, d.Amount); else if (to.HasValue) enemy.Statuses.Add(to.Value, d.Amount);
                }
            foreach (var b in intent.Buffs) if (b.Kind == StatusKind.Strength) GainStrength(b.Amount);
            if (intent.HealAllies > 0) HealHero(intent.HealAllies);
            if (intent.Lifesteal) HealHero(LastHit);
        }

        // ------------------------------------------------------------------ La Pícara
        /// <summary>Mano Izquierda: +n damage per card on its left when it leaves the hand (−1: it is not in the hand).</summary>
        private Big PositionDamage(CardDefinition card, int index)
        {
            var each = UniqueContent.TotalOf(card, CommandKind.LeftHand);
            return each <= 0 || index <= 0 ? 0 : Saturate(each * index);
        }

        /// <summary>Talismán Cosido: the attacks played while it is in the hand (its chroma counts).</summary>
        private Big CharmDamage()
        {
            Big total = 0;
            foreach (var card in hand)
                foreach (var leaf in CardFusion.Leaves(card)) total += UniqueContent.TotalOf(leaf, CommandKind.HandCharm) * card.CastCount;
            return Saturate(total);
        }

        /// <summary>Carta Trampa: discarded by an effect, it hits.</summary>
        private void SpringTrap(CardDefinition card)
        {
            Big damage = 0;
            foreach (var leaf in CardFusion.Leaves(card)) damage = Saturate(damage + UniqueContent.TotalOf(leaf, CommandKind.TrapCard));
            if (damage <= 0) return;
            for (var cast = 0; cast < card.CastCount; cast++) HitRandom(damage, card.Id);
            Tell("trap", null, damage);
        }

        /// <summary>Farol: the top card of the draw pile; an attack is played for free on the selected enemy, anything else is discarded.</summary>
        private void Bluff()
        {
            if (draw.Count == 0)
            {
                if (discard.Count == 0) return;
                draw.AddRange(discard); discard.Clear(); Shuffle(); pendingDraws += OnReshuffle();
            }
            var card = draw[draw.Count - 1]; draw.RemoveAt(draw.Count - 1);
            if (card.PlayOnDraw) { Tell("bluff_hit", null, 0, card.Name); for (var cast = 0; cast < card.CastCount; cast++) DaggerHit(); CountDrawnDagger(); return; }
            if (card.IsAttack && !UniqueContent.Unplayable(card.Id) && freePlays < MaxFreePlays)
            {
                Tell("bluff_hit", null, 0, card.Name);
                (CardFusion.Exhausts(card) ? exhausted : discard).Add(card);
                PlayFree(card, Mana);
                return;
            }
            Tell("bluff_miss", null, 0, card.Name);
            hand.Add(card); DiscardAt(hand.Count - 1);
        }

        /// <summary>A card that resolves without being paid for (Farol, Huella Fantasma): every cast of it, on the selected enemy;
        /// it counts as played. <paramref name="x"/> is the mana an X card counts.</summary>
        private void PlayFree(CardDefinition card, Big x)
        {
            if (freePlays >= MaxFreePlays || Finished) return;
            freePlays++; autoPicks++; var strike = SaveStrike(); playDepth++; var held = HoldBlows(card);
            var savedCard = resolvingCard; var savedMask = resolvingMask; var savedMana = spentMana; var savedHit = LastHit;
            try
            {
                EnsureTarget(); var target = SelectedEnemy; spentMana = x; Glass(card); var place = playedAt; playedAt = -1;
                var mask = ActiveConditions(card) & ~(1u << (int)EffectCondition.Void);
                resolvingCard = card; resolvingMask = mask;
                for (var cast = 0; cast < card.CastCount && !Finished; cast++)
                {
                    if (!enemies[target].Alive) { EnsureTarget(); target = SelectedEnemy; }
                    BeforeCast(target); var attack = BeforeAttack(card);
                    if (card.Effects != null) ResolveNumeric(card, target, mask, GoldDamage(card)); else ResolvePlain(card, target, 0, Block > 0);
                    FollowUps(target, attack);
                }
                SpendMulti(card); playedAt = place;
            }
            finally { if (held) KeepBlows(); autoPicks--; playDepth--; Glass(playDepth > 0 ? savedCard : null); resolvingCard = savedCard; resolvingMask = savedMask; spentMana = savedMana; LastHit = savedHit; if (playDepth > 0) RestoreStrike(strike); }
            FlushWounds(); NoteRepeats(card.CastCount); cardsPlayed = Few(cardsPlayed + 1); if (card.IsAttack) attacksPlayed++; else if (card.Kind == CardKind.Skill) skillsPlayed++;
            CountPlayed(); ChangePlayed(card); EffectVersion++;
        }

        private void StealStrength(EnemyState enemy, Big most)
        {
            if (!enemy.Alive) return;
            var stolen = Num.Min(most, enemy.Statuses[StatusKind.Strength]);
            if (stolen <= 0) return;
            enemy.Statuses.Set(StatusKind.Strength, enemy.Statuses[StatusKind.Strength] - stolen); GainStrength(stolen);
            Tell("steal", enemy, stolen);
        }

        private static readonly string[] HeroClasses = { "warrior", "mage", "rogue" };
        /// <summary>The cards of a class another hero can be lent for a turn.</summary>
        private static List<CardDefinition> ClassCards(string classId) =>
            RunContent.Cards.Where(c => c.ClassId == classId && !UniqueContent.Unplayable(c.Id)).ToList();

        private void FalseIdentity()
        {
            var own = RunContent.ClassOf(Hero.Kind); var others = HeroClasses.Where(c => c != own).ToArray();
            var pool = ClassCards(others[random.Next(others.Length)]);
            for (var i = 0; i < hand.Count && pool.Count > 0; i++)
            {
                if (borrowed.Contains(hand[i])) continue;
                var at = random.Next(pool.Count); var lent = pool[at].Upgrade().Copy(); pool.RemoveAt(at);
                var from = hand[i]; discard.Add(Behind(from)); jokers.Remove(from);
                hand[i] = lent; borrowed.Add(lent); handChanges.Add((from, lent));
            }
            EffectVersion++;
        }

        // ------------------------------------------------------------------ Neutrales
        private void DestinyDie(Big shield, Big mana)
        {
            var roll = 0; for (var i = 0; i < 1 + RelicPower("bone_die"); i++) roll = Num.Max(roll, 1 + random.Next(6)); if (roll < 6 && UseRig()) roll = 6;
            Tell("die", null, roll, shield + "·" + mana);
            if (roll == 1) LoseOwnHp(6);
            if (roll == 2) DiscardRandom();
            if (roll == 3 || roll == 6) GainEffectBlock(shield);
            if (roll == 4 || roll == 6) pendingDraws += 2;
            if (roll == 5 || roll == 6) GainManaOver(mana);
        }

        private CardDefinition Behind(CardDefinition card) => jokers.TryGetValue(card, out var j) ? j.joker : card;

        /// <summary>Every Comodín in the hand becomes a copy of the last card played (with its own chroma and upgrade on top).</summary>
        private void RefreshJokers()
        {
            if (lastPlayed == null) return;
            for (var i = 0; i < hand.Count; i++)
            {
                var shown = hand[i]; CardDefinition joker;
                if (jokers.TryGetValue(shown, out var j)) { if (ReferenceEquals(j.source, lastPlayed)) continue; joker = j.joker; }
                else if (shown.Id == UniqueContent.Joker) joker = shown;
                else continue;
                var copy = lastPlayed.Copy();
                if (joker.Upgraded && !copy.Upgraded) copy = copy.Upgrade().Copy();
                if ((int)joker.Chroma > (int)copy.Chroma) copy = copy.WithChroma(joker.Chroma);
                jokers.Remove(shown); jokers[copy] = (joker, lastPlayed); hand[i] = copy; handChanges.Add((shown, copy)); EffectVersion++;
            }
        }

        // ------------------------------------------------------------------ hooks: play
        private int PositionCost(CardDefinition card)
        {
            if (borrowed.Contains(card)) return -card.Cost;   // Identidad Falsa: what is lent is free
            var cost = 0;
            var glove = RelicPower("fingerless_glove");
            if (glove <= 0) return cost;
            var index = hand.IndexOf(card);
            if (index == 0) cost -= glove;
            if (index >= 0 && index == hand.Count - 1) cost++;
            return cost;
        }

        private void CountPlayed()
        {
            playedCombat = Few(playedCombat + 1); CountPulse();
            if (thirteenDamage <= 0 || playedCombat % UniqueContent.ThirteenCards != 0) return;
            Tell("thirteen", null, thirteenDamage); RawArea(thirteenDamage, "r_numero_trece");
        }

        /// <summary>After a card of the hand has resolved: Número Trece, and who the Comodín, the Huella Fantasma and the Carta de
        /// Despedida remember.</summary>
        private void AfterPlayUnique(CardDefinition card)
        {
            CountPlayed();
            lastPlayed = card;
            if (!CardFusion.Leaves(card).Any(l => l.Id == UniqueContent.FarewellCard)) farewellCard = card.Id.StartsWith(UniqueContent.LearnedPrefix, StringComparison.Ordinal) || ComboContent.IsToken(card.Id) || card.Id == BreakerContent.Devastator ? farewellCard : card;
            if (card.Kind != CardKind.Power && card.Kind != CardKind.Status && !CardFusion.Exhausts(card)) { lastRepeatable = card; lastRepeatableMana = spentMana; }
        }

        /// <summary>Lección de Dolor: the first attack of the turn is at least as strong as the last blow that hurt.</summary>
        private Big PainfulDamage(Big damage) =>
            painLessons > 0 && attacksPlayed == 0 && resolvingCard != null && resolvingCard.IsAttack && damage < painHit ? painHit : damage;

        private Big PainfulBonus(CardDefinition card, Big bonus)
        {
            if (painLessons <= 0 || attacksPlayed > 0 || !card.IsAttack) return bonus;
            Big printed = 0;
            if (card.Effects == null) printed = card.Damage.Value; else foreach (var l in card.Effects) if (Active(l, resolvingMask)) printed += l.Damage;
            return printed > 0 && printed + bonus < painHit ? painHit - printed : bonus;
        }

        /// <summary>Termómetro Loco: the charged element counts three times (×5 golden…).</summary>
        private Big Charged(ElementKind element, Big stacks) => ChargedElement == element ? Saturate(stacks * (1 + RelicPower("mad_thermometer", 2))) : stacks;
        private Big CardStacks(CardDefinition card, ElementKind element, Big stacks)
        { lastElement = element; return Charged(element, Saturate(stacks + ElementBonus(card, element))); }

        // ------------------------------------------------------------------ hooks: enemy hits
        /// <summary>Tregua, Hacerse la Muerta, Duelo a Muerte: this enemy cannot hit the hero now.</summary>
        private bool HitsPrevented(EnemyState enemy) =>
            truce || asleep || HeroStatuses[StatusKind.Hidden] > 0 || duel && enemy.Statuses[StatusKind.Duel] == 0;

        /// <summary>False while something (Tregua, Hacerse la Muerta, a duel with another enemy, a rune that will kill it first)
        /// keeps this enemy's attack from landing: what the damage forecast leaves out.</summary>
        public bool CanHit(EnemyState enemy) =>
            enemy != null && !HitsPrevented(enemy) && enemy.Statuses[StatusKind.Rune] < enemy.Hp + enemy.Block;

        /// <summary>Runa Trampa bursts before the enemy's first blow. True: it did not survive.</summary>
        private bool BurstRune(EnemyState enemy)
        {
            var rune = enemy.Statuses[StatusKind.Rune];
            if (rune <= 0 || HitsPrevented(enemy)) return false;
            enemy.Statuses.Remove(StatusKind.Rune);
            Tell("rune", enemy, enemy.Damage(rune));
            return !enemy.Alive;
        }

        /// <summary>The standing banner takes the blow for the hero.</summary>
        private bool BannerTakes(EnemyState enemy, Big damage)
        {
            if (bannerHp <= 0 || damage <= 0) return false;
            var taken = Num.Min(bannerHp, damage); bannerHp -= taken; HeroStatuses.Set(StatusKind.Standard, bannerHp);
            Tell("banner", enemy, taken);
            if (bannerHp <= 0)
            {
                var lost = Num.Min(Strength, bannerStrength); bannerStrength = 0;
                if (!Floored) { Strength -= lost; HeroStatuses.Set(StatusKind.Strength, Strength); }
                Tell("banner_fall", enemy);
            }
            return true;
        }

        /// <summary>Envolverse en Llamas: the first enemy that hits her burns.</summary>
        private void CloakBurns(EnemyState enemy)
        {
            var fire = HeroStatuses[StatusKind.Fire];
            if (fire <= 0) return;
            HeroStatuses.Remove(StatusKind.Fire);
            Tell("cloak", enemy, enemy.Damage(fire * cloakTimes)); cloakTimes = UniqueContent.CloakDamage / UniqueContent.CloakFire;
        }

        /// <summary>One blow on the hero: what the block takes and the HP lost (remembering what a fatal one would have cost).</summary>
        private Big TakeHit(Big damage, Big absorbed)
        {
            hitBlock = Block; fatalExcess = Num.Max(0, damage - absorbed - Hp);
            Block -= absorbed;
            var lost = Invincible ? 0 : Survive(Num.Min(Hp, damage - absorbed)); Hp -= lost;
            return lost;
        }

        /// <summary>Cota del Condenado and Balanza Rota: what stands between a fatal blow and the relics that are used up.</summary>
        private bool CheatDeath()
        {
            if (LegendRevive()) return true;
            if (Num.Max(Block, hitBlock) > 0 && HasRelic("doomed_mail")) { Hp = 1; Block = 0; Tell("doomed_mail"); return true; }
            var scale = RelicPower("broken_scale");
            if (scale <= 0 || purse == null) return false;
            var price = ((1 + fatalExcess) * UniqueContent.GoldPerHp + scale - 1) / scale;
            if (price > purse.Gold || !purse.Spend(price)) return false;
            Hp = 1; Tell("broken_scale", null, price); return true;
        }

        /// <summary>Muñeco de Trapo: the first debuffs of the fight go back to the enemy that threw them.</summary>
        private bool DollTakes(EnemyState enemy, StatusAmount debuff)
        {
            if (enemy == null || dollsUsed >= RelicPower("rag_doll")) return false;
            dollsUsed++;
            var kind = LearnedStatus(debuff.Kind) ?? StatusKind.Weak;
            if (enemy.Alive) { if (kind == StatusKind.Poison) PoisonEnemy(enemy, debuff.Amount); else enemy.Statuses.Add(kind, debuff.Amount); }
            Tell("rag_doll", enemy, debuff.Amount);
            return true;
        }

        // ------------------------------------------------------------------ hooks: turns
        /// <summary>Baraja de Otro: before the first hand, the plainest card of the deck is an Épica or Legendaria of the hero's class.</summary>
        private void SwapForeignCards()
        {
            var count = RelicPower("foreign_deck"); if (count <= 0) return;
            var pool = ClassCards(RunContent.ClassOf(Hero.Kind)).Where(c => c.Rarity >= 4).ToList();
            for (var k = 0; k < count && pool.Count > 0; k++)
            {
                var options = Enumerable.Range(0, draw.Count).Where(i => !draw[i].PlayOnDraw && !draw[i].Id.StartsWith("status_", StringComparison.Ordinal)).ToArray();
                if (options.Length == 0) return;
                var lowest = options.Min(i => draw[i].Rarity); options = options.Where(i => draw[i].Rarity == lowest).ToArray();
                var at = options[random.Next(options.Length)]; var pick = random.Next(pool.Count);
                Tell("foreign_deck", null, 0, draw[at].Name + "|" + pool[pick].Name);
                draw[at] = pool[pick].Copy(); pool.RemoveAt(pick);
            }
        }

        private void AllyStrikes()
        {
            if (Ally == null) return;
            var alive = enemies.Where(e => e.Alive).ToArray();
            if (alive.Length == 0) return;
            var enemy = alive[random.Next(alive.Length)];
            Tell("ally", enemy, enemy.Damage(Ally.Damage), Ally.Definition.Name);
        }

        /// <summary>End of the hero's turn, before the hand goes: the debt is forgiven if somebody died, the ally strikes, the chain breaks.</summary>
        private void EndTurnUnique()
        {
            AllyStrikes();
            if (debt > 0 && enemies.Count(e => e.Alive) < turnStartAlive) { debt = 0; HeroStatuses.Remove(StatusKind.Debt); Tell("debt_paid"); }
            Unlink(); HeroStatuses.Remove(StatusKind.Still);
        }

        /// <summary>Where a card of the hand goes when the turn ends (Vela al Revés keeps it: false).</summary>
        private bool LeavesHand(CardDefinition card)
        {
            if (borrowed.Remove(card)) { exhausted.Add(card); return true; }
            if (KeepsInHand(card) && card.Id != "status_moho" && !fading.Contains(card)) return false;
            (card.Id == "status_moho" || fading.Contains(card) ? exhausted : discard).Add(Behind(card)); jokers.Remove(card);
            return true;
        }

        /// <summary>Turno Robado: this end of turn goes straight to another turn.</summary>
        private bool StealTurn()
        {
            if (extraTurns <= 0) return false;
            extraTurns--; stolenTurn = true; Tell("stolen_turn");
            return true;
        }

        /// <summary>The promises that last until the hero's next turn are over.</summary>
        private void EndPromises()
        {
            duel = truce = false; HeroStatuses.Remove(StatusKind.Truce);
            foreach (var e in enemies) { e.Sheltered = false; e.Statuses.Remove(StatusKind.Duel); }
            if (HeroStatuses[StatusKind.Hidden] > 0) { HeroStatuses.Remove(StatusKind.Hidden); HeroStatuses.Set(StatusKind.Still, 1); }
        }

        /// <summary>Start of the hero's turn, before drawing: the fire nobody put out, the unpaid debt, the comets.</summary>
        private void StartTurnUnique()
        {
            var fire = HeroStatuses[StatusKind.Fire];
            if (fire > 0) { HeroStatuses.Remove(StatusKind.Fire); Tell("cloak_out", null, fire); LoseOwnHp(fire); cloakTimes = UniqueContent.CloakDamage / UniqueContent.CloakFire; }
            if (debt > 0) { var owed = debt; debt = 0; HeroStatuses.Remove(StatusKind.Debt); Tell("debt", null, owed); LoseOwnHp(owed); }
            if (pocket.Count > 0)
            {
                foreach (var card in pocket) if (hand.Count < HandMaxSize) hand.Add(card); else discard.Add(card);
                Tell("pocket_back", null, pocket.Count); pocket.Clear();
            }
        }

        /// <summary>After the new hand is drawn: Huella Fantasma repeats the last card of the turn before.</summary>
        private void GhostRepeats()
        {
            var card = lastRepeatable; var x = lastRepeatableMana; lastRepeatable = null;
            if (ghostSteps <= 0 || card == null) return;
            var overflow = manaOverflow; manaOverflow = true;
            try { for (var i = 0; i < ghostSteps && !Finished; i++) { Tell("ghost", null, 0, card.Name); PlayFree(card, x); } }
            finally { manaOverflow = overflow; }
            CheckRelicDeaths(); SpreadPoison(); EnemyPatterns.ReactToDeaths(enemies); HandleEnemyDeaths(); EnsureTarget();
        }

        /// <summary>Copies of the collections of these rules (and the chain between the cloned enemies) for a preview.</summary>
        private void CloneUnique(CombatState copy, Dictionary<EnemyState, EnemyState> map)
        {
            copy.uniqueEvents = new List<UniqueEvent>(uniqueEvents); copy.handChanges = new List<(CardDefinition, CardDefinition)>(handChanges);
            copy.pocket = new List<CardDefinition>(pocket); copy.borrowed = new HashSet<CardDefinition>(borrowed);
            copy.jokers = new Dictionary<CardDefinition, (CardDefinition, CardDefinition)>(jokers); copy.learned = new List<EnemyIntent>(learned); copy.hpAtTurn = new List<Big>(hpAtTurn);
            CloneCombo(copy); CloneStrategy(copy); CloneBreaker(copy); CloneLegend(copy, map);
            foreach (var enemy in enemies) if (enemy.LinkedTo != null && map.TryGetValue(enemy.LinkedTo, out var other)) map[enemy].LinkedTo = other;
        }
    }
}
