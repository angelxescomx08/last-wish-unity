using System;
using System.Collections.Generic;

namespace LastWish.Domain
{
    public enum StatusKind { Poison, Marked, Weak, Vulnerable, Frail, Entangled, Strength, Blades, Fuse, Fire, Water, Earth, Air, Frozen, Thorns, Shell, Carrion, Swallowed, Focus, Parry, Vigil,
        // floor-2 expansion: enemy buffs, then the two hero debuffs (appended: existing values never move)
        Ward, Ritual, Grudge, Regen, Heads, Reflect, Thirst, Bleed, Necrosis,
        // floor-3 expansion: enemy buffs, then the two hero debuffs (appended after floor 2)
        Banner, Inspired, Rage, Undying, Spring, Exhaustion, Frostbite,
        // UniqueContent cards: marks on an enemy (Duelo, Runa, Cometa, Encadenado) and states of the hero or the fight
        Duel, Rune, Comet, Linked, Debt, Hidden, Still, Truce, Standard,
        // floor-4 expansion: enemy buffs, then the hero debuff
        Weapon, Cinder, Crust, Molten, Pressure, Embers,
        // ComboContent cards: states of the hero
        Dawn, Conjunction, Clinging, SharedPain, Heat, Encore, ClosedHand,
        // StrategyContent cards: states of the hero
        Dates, ManaDebt, HeldArm, Charge, Soldiers, Beast, Hoarding,
        // the variety enemies (EnemyCatalog.Variety): enemy buffs, then the hero debuff
        Wick, Loot, Voodoo, Avalanche, BanAttacks, BanSkills, Tempered, Static,
        // the horde (EnemyCatalog.Horde): enemy buffs
        Crows, Faces, Lives, Sap, Lantern, Spite, Scales, Flight, Sand, Inertia, Drift, Buried, Countdown, Boil, Mimicry, Swarm, Gel, Tax, Reaping, Hollow,
        // BreakerContent cards: states of the hero, then the ice an enemy keeps
        Everything, FightLuck, Rigged, Gamble, Captains, Generals, Burnt, RuleOfTurn, IceStore,
        // LegendContent cards and relics: states of the hero, then the order an enemy has to obey
        Form, SecondGear, Asleep, Libero, SavedMana, SavedMulti, SavedCards, Obeying,
        // the travelling fair (EnemyCatalog.Fair): enemy buffs
        Shut, Gaping, Reels, Husk, OnGuard, Secret, Beat, Riddle,
        // the crowd (EnemyCatalog.Crowd): enemy buffs
        Quirk, Gluttony, Envy, Thick, Martyr, Slippery, Slumber, Splinters, Prying, Cracked }
    public enum ElementKind { Fire, Water, Earth, Air }
    public enum IntentKind { Unknown, Attack, Block, Buff, Debuff, Summon, Stun }

    public sealed class StatusSet
    {
        /// <summary>Number of status kinds (the arrays follow the enum, so the expansion statuses fit).</summary>
        public static readonly int KindCount = Enum.GetValues(typeof(StatusKind)).Length;
        private readonly Big[] amounts = new Big[KindCount];
        private readonly List<StatusKind> order = new List<StatusKind>(KindCount);
        public Big this[StatusKind kind] => amounts[(int)kind];
        /// <summary>The hero's Ascuas already burned this turn (<see cref="Floor4Rules.EmbersWhenEnemiesAct"/>).</summary>
        internal bool EmbersSettled;
        public void Add(StatusKind kind, Big amount)
        {
            if (amount <= 0) return;
            if (amounts[(int)kind] == 0) { order.Remove(kind); order.Add(kind); }
            amounts[(int)kind] = (amounts[(int)kind] + amount);
        }
        public void Remove(StatusKind kind) { amounts[(int)kind] = 0; order.Remove(kind); }
        /// <summary>Sets a status to an exact value (0 or less removes it).</summary>
        internal void Set(StatusKind kind, Big amount)
        {
            if (amount <= 0) { Remove(kind); return; }
            if (amounts[(int)kind] == 0) { order.Remove(kind); order.Add(kind); }
            amounts[(int)kind] = amount;
        }
        /// <summary>Active statuses in the order they were gained (the original keeps a list).</summary>
        public IEnumerable<StatusKind> Active { get { foreach (var k in order) if (amounts[(int)k] > 0) yield return k; } }
        public int Count { get { var n = 0; foreach (var k in order) if (amounts[(int)k] > 0) n++; return n; } }
        public void CopyFrom(StatusSet other) { Array.Copy(other.amounts, amounts, amounts.Length); order.Clear(); order.AddRange(other.order); EmbersSettled = other.EmbersSettled; }
        public void Tick(StatusKind kind) { if (amounts[(int)kind] > 0) amounts[(int)kind]--; }
        public int DebuffKinds
        {
            get
            {
                var count = 0;
                for (var i = 0; i < (int)StatusKind.Thorns; i++)   // the expansion statuses are enemy buffs
                    if (amounts[i] > 0 && i != (int)StatusKind.Strength && i != (int)StatusKind.Blades && i != (int)StatusKind.Fuse) count++;
                if (amounts[(int)StatusKind.Bleed] > 0) count++;     // the floor-2 hero debuffs
                if (amounts[(int)StatusKind.Necrosis] > 0) count++;
                if (amounts[(int)StatusKind.Exhaustion] > 0) count++;   // the floor-3 hero debuffs
                if (amounts[(int)StatusKind.Frostbite] > 0) count++;
                if (amounts[(int)StatusKind.Embers] > 0) count++;       // the floor-4 hero debuff
                if (amounts[(int)StatusKind.Static] > 0) count++;       // La Medusa's
                return count;
            }
        }
    }
    public readonly struct StatusAmount
    {
        public StatusKind Kind { get; }
        public Big Amount { get; }
        public StatusAmount(StatusKind kind, Big amount) { Kind = kind; Amount = amount; }
    }
    public readonly struct StatusCardSpawn
    {
        public string Id { get; }
        public int Count { get; }
        public string Pile { get; }
        public StatusCardSpawn(string id, int count, string pile) { Id = id; Count = count; Pile = pile; }
    }
    public sealed class EnemyIntent
    {
        public IntentKind Kind { get; }
        public Big Value { get; internal set; }
        public int Hits { get; internal set; }
        public string Name { get; }
        public string Id { get; }
        public string Description { get; }
        public Big Block { get; }
        public StatusAmount[] Buffs { get; internal set; }
        public StatusAmount[] Debuffs { get; }
        public StatusAmount[] AllyBuffs { get; internal set; }
        public StatusCardSpawn[] Cards { get; }
        public bool Lifesteal { get; }
        public bool SelfDestruct { get; }
        public Big AllyBlock { get; internal set; }
        public Big HealAllies { get; }
        /// <summary>Expansion effects (summons, steal Strength, cleanse…); <see cref="IntentExtras.None"/> for the original enemies.</summary>
        public IntentExtras Extras { get; internal set; } = IntentExtras.None;
        public EnemyIntent(IntentKind kind, Big value = default, int hits = 1, string name = "", string id = "", string description = "",
            Big block = default, StatusAmount[] buffs = null, StatusAmount[] debuffs = null, StatusAmount[] allyBuffs = null,
            StatusCardSpawn[] cards = null, bool lifesteal = false, bool selfDestruct = false, Big allyBlock = default, Big healAllies = default)
        {
            Kind = kind; Value = value; Hits = hits; Name = name; Id = id; Description = description; Block = block;
            Buffs = buffs ?? Array.Empty<StatusAmount>(); Debuffs = debuffs ?? Array.Empty<StatusAmount>();
            AllyBuffs = allyBuffs ?? Array.Empty<StatusAmount>(); Cards = cards ?? Array.Empty<StatusCardSpawn>();
            Lifesteal = lifesteal; SelfDestruct = selfDestruct; AllyBlock = allyBlock; HealAllies = healAllies;
        }
        /// <summary>The same intent with another blow (intents are shared with the previews: they never change once planned).</summary>
        internal EnemyIntent WithValue(Big value) => new EnemyIntent(Kind, value, Hits, Name, Id, Description, Block, Buffs, Debuffs, AllyBuffs, Cards, Lifesteal, SelfDestruct, AllyBlock, HealAllies) { Extras = Extras };
        internal EnemyIntent With(Big value, int hits) { var i = WithValue(value); i.Hits = hits; return i; }
    }
    public sealed class EnemyDefinition
    {
        public string Ai { get; }
        public string Name { get; }
        public string AssetId { get; }
        public int BaseHp { get; }
        public bool Boss { get; }
        public bool Elite { get; }
        /// <summary>The older enemy whose special rule it follows (the crowd).</summary>
        public string Like { get; internal set; }
        public string Rule => Like ?? Ai;
        private CrowdMember crowd; private bool asked;
        internal CrowdMember Crowd { get { if (!asked) { crowd = EnemyCatalog.CrowdOf(Ai); asked = true; } return crowd; } }
        public EnemyDefinition(string ai, string name, string assetId, int hp, bool boss = false, bool elite = false)
        { Ai = ai; Name = name; AssetId = assetId; BaseHp = hp; Boss = boss; Elite = elite; }
    }
    public sealed partial class EnemyState
    {
        public string Id { get; }
        public EnemyDefinition Definition { get; }
        public int Floor { get; }
        public Big MaxHp { get; private set; }
        public Big Hp { get; private set; }
        public Big Block { get; private set; }
        public bool Alive => Hp > 0;
        public StatusSet Statuses { get; } = new StatusSet();
        public EnemyIntent Intent { get; internal set; }
        public string PartnerId { get; internal set; }
        public string PairName { get; internal set; }
        public int Step { get; internal set; }
        public int Charges { get; internal set; }
        public bool Enraged { get; internal set; }
        public bool VengeanceUsed { get; internal set; }
        // ---- expansion state (zero / false for the original enemies)
        /// <summary>Added during the fight (summon, split or revival).</summary>
        public bool Summoned { get; internal set; }
        /// <summary>Counts for the victory gold (summoned minions do not).</summary>
        public bool PaysGold { get; internal set; } = true;
        public string SummonerId { get; internal set; }
        /// <summary>Damage dealt back for each hit parried during one of the hero's cards (Réplica).</summary>
        public Big Riposte { get; internal set; }
        /// <summary>Minions this enemy has summoned in this fight (summoners have a budget).</summary>
        public int SummonsMade { get; internal set; }
        internal bool PhaseTwo, PartnerHandled, ReviveUsed, AwaitingExhume, GriefUsed, SplitDone, FocusBroken;
        internal int ParriedHits, DamagingHits;
        // ---- floor-2 expansion state
        /// <summary>Thresholds already crossed (La Hidra grows heads at 2/3 and 1/3 of its HP).</summary>
        internal int Stage;
        /// <summary>Its summoned minions that died this fight (Cosecha de Almas).</summary>
        public int MinionsLost { get; internal set; }
        /// <summary>Reflejo owed to the hero by the hits of the current card (paid after the card).</summary>
        internal Big ReflectPending;
        /// <summary>Heads cut by the hits of the current card.</summary>
        internal int HeadsCut;
        /// <summary>Vanishes when its summoner dies (Ilusión).</summary>
        public bool Bound { get; internal set; }
        // ---- floor-3 expansion state
        /// <summary>Strength Cólera gave it since its last action (it loses it when it next acts).</summary>
        public Big RageStrength { get; internal set; }
        /// <summary>Strength Cólera gave it during the current card.</summary>
        internal Big RageGained;
        /// <summary>Its HP when the hero's turn began (Rebobinar heals back up to it).</summary>
        public Big HpAtTurnStart { get; internal set; }
        // ---- floor-4 expansion state
        /// <summary>It came back with Rescoldo and has not risen yet: its next action is Renacer.</summary>
        public bool RebirthPending { get; internal set; }
        /// <summary>Times it came back and Arma it lost during the current card.</summary>
        internal int Rebirths;
        internal Big WeaponWorn;
        // ---- variety state
        /// <summary>It left the fight alive, with whatever it had stolen (La Mano Ladrona).</summary>
        public bool Fled { get; internal set; }
        // ---- horde state
        /// <summary>El Búho has just run out of Vuelo; its Cuenta Atrás was already pushed back this turn.</summary>
        internal bool Grounded, Pushed;
        /// <summary>What La Esfinge was going to do before her riddle was answered (null: it is not).</summary>
        internal EnemyIntent Puzzled;
        /// <summary>The box is closed: what it is going to do is not seen (<see cref="StatusKind.Secret"/>).</summary>
        public bool HidesIntent => Alive && Statuses[StatusKind.Secret] > 0 && Intent != null && Intent.Kind != IntentKind.Stun;
        /// <summary>What the hero can see of it.</summary>
        public EnemyIntent SeenIntent => HidesIntent ? EnemyPatterns.Hidden : Intent;
        /// <summary>Blows that found it Bajo Tierra during the card.</summary>
        internal int UnderHits;
        /// <summary>Astillas: times its block was broken during the card. Sueño: a blow has just woken it.</summary>
        internal int SplinterHits; internal bool Woken;
        /// <summary>It falls by its own rules (it explodes, splits, is sacrificed, vanishes or leaves): Vidrio Templado does not hold it.</summary>
        internal void Fall() { Statuses.Remove(StatusKind.Tempered); LoseHp(Hp); }
        // ---- UniqueContent state
        /// <summary>Nothing the hero does can hurt it now (Duelo a Muerte with another enemy, Tregua).</summary>
        public bool Sheltered { get; internal set; }
        /// <summary>Damage left over by the blow that killed it (−1: it is alive or no blow killed it). Golpe Justo wants 0.</summary>
        public Big Overkill { get; private set; } = -1;
        /// <summary>Cadena Arcana: half of the damage each one takes also hits the other.</summary>
        internal EnemyState LinkedTo;
        private bool sharing;
        /// <summary>The fight is won by other means (<see cref="ComboContent"/>): it falls at once, without rising or taking anybody along.</summary>
        internal void Vanquish()
        {
            foreach (var kind in new[] { StatusKind.Undying, StatusKind.Cinder, StatusKind.Grudge, StatusKind.Tempered }) Statuses.Remove(kind);
            Hp = 0; Block = 0;
        }
        /// <summary>Corazón de Cristal: blows of the hero's attacks count this many times more while one resolves (0: nothing).</summary>
        internal int GlassHits;
        // ---- BreakerContent state
        /// <summary>What the blows of the Ataque that resolves are multiplied by, in hundredths: the Multi and the Críticos (100: nothing).</summary>
        internal Big Force = BreakerContent.One;
        /// <summary>Libro de Récords: the first blow of the fight does at least this.</summary>
        internal Big AtLeast;
        /// <summary>The hardest blow it has taken in this fight, its block included.</summary>
        public Big Heaviest;
        /// <summary>Corazón de Glaciar: while it is Frozen, what it takes is kept in the ice.</summary>
        internal bool Glacier;
        /// <summary>Orden Absoluta: it has already obeyed once, and never again.</summary>
        internal bool Obeyed;
        internal Big IceHeld;
        // ---- StrategyContent state
        /// <summary>Era Glacial: Frozen does not wear off by itself (a blow wakes a normal enemy; bosses and elites take double damage).</summary>
        internal bool IceAge;
        /// <summary>Cristal de Escarcha: while it is Frozen, every blow does half its damage more (per grade of the relic).</summary>
        internal int Brittle;
        /// <summary>Lanza de Ruptura: while it is set the blow goes past the block.</summary>
        internal bool Open;
        /// <summary>Contener el Brazo: the blows of the card being played do not land; what this enemy would have taken adds up in <see cref="Held"/>.</summary>
        internal bool Holding;
        internal Big Held;
        /// <summary>A blow touched it since the hero's turn began (Aguantar la Respiración).</summary>
        internal bool Struck;
        /// <summary>It arrived in the middle of this play (Polimorfia): what the one before it had lost is not its own.</summary>
        internal bool Fresh;
        internal void SetHp(Big hp) => Hp = Num.Max(0, Num.Min(MaxHp, hp));
        internal void SetBlock(Big block) => Block = Num.Max(0, block);
        internal List<CardDefinition> Stomach = new List<CardDefinition>();
        /// <summary>Cards it swallowed (they go back to the discard pile when it dies).</summary>
        public IReadOnlyList<CardDefinition> SwallowedCards => Stomach;
        public EnemyState(string id, EnemyDefinition definition, int floor, Big hp)
        { Id = id; Definition = definition; Floor = floor; MaxHp = Hp = HpAtTurnStart = hp; }
        /// <summary>How much harder its blows land than those of the same enemy elsewhere: the plain fights of the first floors (<see cref="FloorCurve.FightBlow"/>).</summary>
        public double Edge { get; private set; } = 1;
        /// <summary>One announced blow before Strength and the statuses.</summary>
        public Big Blow => Edge == 1 ? Intent.Value : Intent.Value.Part(Edge);
        /// <summary>A new enemy with more life and heavier blows. Only before its fight begins.</summary>
        internal void Toughen(double life, double blow) { MaxHp = Hp = HpAtTurnStart = MaxHp.Part(life); Edge = blow; }
        /// <summary>An independent copy (play previews); the intent object is shared because intents are never mutated after planning.</summary>
        internal EnemyState Clone()
        {
            var copy = new EnemyState(Id, Definition, Floor, MaxHp) { Hp = Hp, Block = Block, Intent = Intent, PartnerId = PartnerId, PairName = PairName, Step = Step, Charges = Charges, Enraged = Enraged, VengeanceUsed = VengeanceUsed };
            copy.Statuses.CopyFrom(Statuses); copy.Edge = Edge;
            copy.Summoned = Summoned; copy.PaysGold = PaysGold; copy.SummonerId = SummonerId; copy.Riposte = Riposte; copy.SummonsMade = SummonsMade;
            copy.PhaseTwo = PhaseTwo; copy.PartnerHandled = PartnerHandled; copy.ReviveUsed = ReviveUsed; copy.AwaitingExhume = AwaitingExhume;
            copy.GriefUsed = GriefUsed; copy.SplitDone = SplitDone; copy.FocusBroken = FocusBroken;
            copy.ParriedHits = ParriedHits; copy.DamagingHits = DamagingHits;
            copy.Stage = Stage; copy.MinionsLost = MinionsLost; copy.ReflectPending = ReflectPending; copy.HeadsCut = HeadsCut; copy.Bound = Bound;
            copy.RageStrength = RageStrength; copy.RageGained = RageGained; copy.HpAtTurnStart = HpAtTurnStart;
            copy.Fled = Fled; copy.Grounded = Grounded; copy.SplinterHits = SplinterHits; copy.Woken = Woken; copy.Pushed = Pushed; copy.Puzzled = Puzzled; copy.RebirthPending = RebirthPending; copy.Rebirths = Rebirths; copy.WeaponWorn = WeaponWorn;
            copy.Sheltered = Sheltered; copy.Overkill = Overkill; copy.IceAge = IceAge; copy.Brittle = Brittle; copy.Struck = Struck; copy.Fresh = Fresh; copy.Heaviest = Heaviest; copy.Glacier = Glacier; copy.Obeyed = Obeyed; copy.IceHeld = IceHeld;
            copy.Stomach = new List<CardDefinition>(Stomach);
            return copy;
        }
        public void GainBlock(Big amount) { if (Alive && amount > 0) Block = (Block + amount); }
        public void ClearBlock() => Block = 0;
        /// <summary>Blindaje: keeps at most <paramref name="max"/> block (0 clears it like <see cref="ClearBlock"/>).</summary>
        public void KeepBlock(Big max) => Block = Num.Min(Block, Num.Max(0, max));
        public Big LoseHp(Big amount)
        {
            var lost = Num.Min(Hp, Num.Max(0, amount));
            if (Statuses[StatusKind.Tempered] > 0) lost = Num.Min(lost, VarietyRules.Room(this));   // Vidrio Templado: so much in one turn, no more
            if (Statuses[StatusKind.Undying] > 0) lost = Num.Max(0, Num.Min(lost, Hp - 1));   // Inmortal: never below 1 while its Filacteria lives
            Hp -= lost;
            if (Hp <= 0 && lost > 0 && Statuses[StatusKind.Cinder] > 0)   // Rescoldo: it rises from its ashes
            {
                Statuses.Set(StatusKind.Cinder, Statuses[StatusKind.Cinder] - 1);
                Hp = Num.Max(1, MaxHp * Floor4Rules.RebirthPercent / 100); Block = 0;
                Rebirths++; RebirthPending = true;
                return lost;
            }
            if (lost > 0 && Statuses[StatusKind.Focus] > 0)
            {
                var focus = Num.Max(0, Statuses[StatusKind.Focus] - lost);
                Statuses.Set(StatusKind.Focus, focus);
                if (focus == 0) FocusBroken = true;
            }
            return lost;
        }
        public Big Heal(Big amount)
        { var gain = Alive ? Num.Min(MaxHp - Hp, Num.Max(0, amount)) : 0; Hp += gain; return gain; }
        public Big Damage(Big amount)
        {
            var extra = exposed; exposed = 0; if (!Alive || amount <= 0) return 0;
            if (Holding) { Held += amount * Force / BreakerContent.One; return 0; }   // Contener el Brazo
            if (Sheltered) return 0;
            if (Statuses[StatusKind.Buried] > 0) { UnderHits++; return 0; }
            if (Statuses[StatusKind.Parry] > 0) { Statuses.Set(StatusKind.Parry, Statuses[StatusKind.Parry] - 1); ParriedHits++; return 0; }
            if (Statuses[StatusKind.Slippery] > 0) { Statuses.Remove(StatusKind.Slippery); Struck = true; ParriedHits++; return 0; }   // Escurridizo: the first blow of the turn
            Note(WeakPoint.Vulnerable, extra); amount = Touch(amount, true, Force); if (AtLeast > 0 && Force > 0) { amount = Num.Max(amount, AtLeast); AtLeast = 0; } Heaviest = Num.Max(Heaviest, amount); var frozen = Statuses[StatusKind.Frozen] > 0;
            var iced = IceAge && Statuses[StatusKind.Frozen] > 0 && !Definition.Boss && !Definition.Elite;   // Era Glacial: a blow wakes a normal enemy
            if (Statuses[StatusKind.Ward] > 0) { amount -= Statuses[StatusKind.Ward]; if (amount <= 0) return 0; }   // Amparo
            amount = CrowdRules.Hide(this, amount); amount = HordeRules.Soften(this, amount);   // Escamas, Vuelo
            var shared = LinkedTo != null && !sharing ? amount / 2 : 0;
            var absorbed = Open ? 0 : Num.Min(amount, Block); Block -= absorbed; amount = HordeRules.OneLife(this, amount - absorbed);
            var over = amount - Hp;
            var lost = LoseHp(Num.Min(amount, Hp));
            if (!Alive) Overkill = over; if (Glacier && frozen) IceHeld += absorbed + lost;
            if (absorbed > 0 || lost > 0) { DamagingHits++; Struck = true; if (iced) Statuses.Remove(StatusKind.Frozen); Floor4Rules.AfterTouch(this); HordeRules.AfterTouch(this, absorbed); CrowdRules.AfterTouch(this, absorbed); }
            if (lost > 0) { Floor2Rules.AfterHit(this, lost); Floor3Rules.AfterHit(this); }
            if (shared > 0) { LinkedTo.sharing = true; LinkedTo.Damage(shared); LinkedTo.sharing = false; }
            return lost;
        }
        public void Plan(StatusSet hero, IReadOnlyList<EnemyState> enemies) => Intent = EnemyPatterns.Next(this, hero, enemies);
        public Big HitDamage(StatusSet hero)
        {
            var amount = Num.Max(0, Blow + Statuses[StatusKind.Strength] + Statuses[StatusKind.Inspired] + Statuses[StatusKind.Inertia] - Statuses[StatusKind.Water]
                + (Intent.Extras.EmberBonus ? Floor4Rules.EmbersWhenEnemiesAct(hero) : 0));
            if (Statuses[StatusKind.Weak] > 0) amount = amount * 3 / 4;
            if (Statuses[StatusKind.Frozen] > 0) amount = Definition.Boss || Definition.Elite ? amount / 2 : 0;
            if (hero[StatusKind.Vulnerable] > 0) amount = amount * 3 / 2;
            return (amount);
        }
    }
    public static partial class EnemyPatterns
    {
        public static EnemyIntent Next(EnemyState enemy, StatusSet hero, IReadOnlyList<EnemyState> enemies)
        {
            if (EnemyCatalog.IsExpansion(enemy.Definition.Ai)) return ExpansionNext(enemy, hero, enemies);
            if (!enemy.VengeanceUsed && PartnerDead(enemy, enemies))
            { enemy.VengeanceUsed = true; return Vengeance(enemy.Floor); }
            var ai = enemy.Definition.Ai;
            if ((enemy.Definition.Boss || enemy.Definition.Elite) && !enemy.Enraged && enemy.Hp * 2 <= enemy.MaxHp)
            { enemy.Enraged = true; return Enrage(ai, enemy.Floor); }
            if (ai == "seta")
                return Normal(ai, enemy.Statuses[StatusKind.Fuse] <= 1 ? 2 : enemy.Statuses[StatusKind.Fuse] == 2 ? 1 : 0, enemy.Floor);
            var step = enemy.Step++;
            if (ai == "acolito" && step % 4 == 2)
                foreach (var ally in enemies) if (ally.Alive && ally.Hp < ally.MaxHp) return Mend(enemy.Floor);
            var intent = Normal(ai, step, enemy.Floor);
            if (ai == "tejedora" && intent.Id == "feast") intent.Hits = 1 + hero.DebuffKinds;
            if (ai == "caballero")
            {
                if (intent.Id == "blade_dance") intent.Hits = Num.Max(1, enemy.Statuses[StatusKind.Blades].Count(100));
                if (intent.Id == "summon" && enemy.Statuses[StatusKind.Blades] >= 6) intent.Buffs = Array.Empty<StatusAmount>();
            }
            if (ai == "minotauro" && intent.Id == "charge") intent.Value = EnemyCatalog.Scale(15 + 5 * enemy.Charges++, enemy.Floor);
            var hasAlly = false;
            foreach (var ally in enemies) if (ally != enemy && ally.Alive) { hasAlly = true; break; }
            if (!hasAlly) { intent.AllyBuffs = Array.Empty<StatusAmount>(); intent.AllyBlock = 0; }
            return intent;
        }
        private static bool PartnerDead(EnemyState enemy, IReadOnlyList<EnemyState> enemies)
        {
            if (string.IsNullOrEmpty(enemy.PartnerId)) return false;
            foreach (var other in enemies) if (other.Id == enemy.PartnerId) return !other.Alive;
            return true;
        }
        public static void ReactToDeaths(IReadOnlyList<EnemyState> enemies)
        {
            foreach (var enemy in enemies)
                if (!EnemyCatalog.IsExpansion(enemy.Definition.Ai) && enemy.Alive && !enemy.VengeanceUsed && PartnerDead(enemy, enemies))
                { enemy.VengeanceUsed = true; enemy.Intent = Vengeance(enemy.Floor); }
            ExpansionReact(enemies);
        }
    }
}
