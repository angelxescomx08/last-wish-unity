using System;
using System.Collections.Generic;
using System.Collections.ObjectModel;
using System.Linq;
using System.Numerics;

namespace LastWish.Domain
{
    public enum ReactionKind { Steam, Magma, Wildfire, Mud, Freeze, Sandstorm }
    public readonly struct ReactionEvent
    {
        public string EnemyId { get; }
        public ReactionKind Kind { get; }
        public int Stacks { get; }
        /// <summary>The element the enemy held and the one that arrived (the two icons of the reaction show).</summary>
        public ElementKind First { get; }
        public ElementKind Second { get; }
        public ReactionEvent(string enemyId, ReactionKind kind, int stacks, ElementKind first = ElementKind.Fire, ElementKind second = ElementKind.Water)
        { EnemyId = enemyId; Kind = kind; Stacks = stacks; First = first; Second = second; }
    }
    public sealed partial class CombatState
    {
        private List<CardDefinition> draw = new List<CardDefinition>();
        private List<CardDefinition> discard = new List<CardDefinition>();
        private List<CardDefinition> hand = new List<CardDefinition>();
        private List<CardDefinition> exhausted = new List<CardDefinition>();
        private List<EnemyState> enemies;
        private List<ReactionEvent> reactions = new List<ReactionEvent>();
        /// <summary>Status cards made ethereal by Cadena Rota (they fade at the end of the turn).</summary>
        private HashSet<CardDefinition> fading = new HashSet<CardDefinition>();
        private SeededRandom random;
        private readonly int handSize;
        private readonly bool legacy;
        private readonly int legacyDamage;
        private int cardsPlayed;
        public ReadOnlyCollection<CardDefinition> Hand { get; private set; }
        public ReadOnlyCollection<EnemyState> Enemies { get; private set; }
        public ReadOnlyCollection<ReactionEvent> Reactions { get; private set; }
        public StatusSet HeroStatuses { get; private set; } = new StatusSet();
        public HeroDefinition Hero { get; }
        /// <summary>Pruebas: enemy attacks, poison and own effects never lower the hero's HP.</summary>
        public bool Invincible { get; set; }
        public int Hp { get; private set; }
        public int Block { get; private set; }
        public int Mana { get; private set; }
        public int Strength { get; private set; }
        public int Turn { get; private set; } = 1;
        public int SelectedEnemy { get; private set; }
        public EnemyState Target => enemies[SelectedEnemy];
        public int EnemyHp => Target.Hp;
        public int EnemyMaxHp => Target.MaxHp;
        public string EnemyName => Target.Definition.Name;
        public int EnemyBlock => Target.Block;
        public int EnemyDamage => legacy ? legacyDamage + (Turn - 1) / 3 : Target.HitDamage(HeroStatuses);
        public bool EnemyIntendsBlock => legacy ? Turn % 3 == 0 : Target.Intent.Kind != IntentKind.Attack;
        public int Fire => Target.Statuses[StatusKind.Fire];
        public int DrawCount => draw.Count;
        public int DiscardCount => discard.Count;
        public int ExhaustedCount => exhausted.Count;
        public bool Defeat => Hp <= 0;
        public bool Victory => !Defeat && enemies.All(e => !e.Alive);
        public bool Finished => Defeat || Victory;

        public CombatState(HeroDefinition hero, IEnumerable<CardDefinition> deck, int seed, int initialHp = -1,
            int enemyHp = 45, int enemyDamage = 8, string enemyName = "Espectro", int extraDraw = 0)
            : this(hero, deck, seed, initialHp, new[] { new EnemyState("demo", new EnemyDefinition("demo", enemyName, "wraith", enemyHp), 1, enemyHp) }, extraDraw)
        {
            if (enemyHp < 1 || enemyDamage < 0) throw new ArgumentOutOfRangeException();
            legacy = true; legacyDamage = enemyDamage;
            Target.Intent = new EnemyIntent(IntentKind.Attack, enemyDamage, name: "Ataque", id: "demo");
        }
        public CombatState(HeroDefinition hero, IEnumerable<CardDefinition> deck, int seed, int initialHp,
            IEnumerable<EnemyState> encounter, int extraDraw = 0, IEnumerable<OwnedRelic> relics = null)
        {
            Hero = hero ?? throw new ArgumentNullException(nameof(hero));
            BindRelics(relics); manaMaximum = Saturate((long)hero.MaxMana + RelicPower("combat_amulet"));
            if (deck == null || encounter == null) throw new ArgumentNullException();
            foreach (var card in deck) { var copy = (card ?? throw new ArgumentException("Null card")).Copy(); copy.Origin = draw.Count; draw.Add(copy); }   // like copy.copy: one object per card in this fight
            enemies = encounter.ToList();
            if (draw.Count == 0 || enemies.Count == 0 || enemies.Any(e => e == null || !e.Alive)) throw new ArgumentException("Empty deck or invalid encounter");
            EnemyPatterns.Floor3Auras(enemies);   // Pendón and Inmortal from the first turn
            if (initialHp < -1 || initialHp > hero.MaxHp || extraDraw < 0 || extraDraw > 100) throw new ArgumentOutOfRangeException();
            singularDeck = draw.Select(c => c.Id).Distinct().Count() == draw.Count;
            startingDeckSize = draw.Count;
            random = new SeededRandom(seed); handSize = 5 + extraDraw + RelicPower("broken_totem") + RelicPower("energy_stone");
            turnStartAlive = enemies.Count;
            Hp = initialHp == -1 ? hero.MaxHp : initialHp; Mana = ManaMaximum;
            Hand = hand.AsReadOnly(); Enemies = enemies.AsReadOnly(); Reactions = reactions.AsReadOnly();
            if (HasRelic("burnt_abacus")) Mana = manaMaximum = Saturate((long)RelicPower("burnt_abacus", UniqueContent.AbacusMana) + RelicPower("combat_amulet"));
            SwapForeignCards();
            Shuffle(); CombatStartRelics(); OfferPowers(); OpenStrategy(); DrawCards(handSize + RelicPower("silent_boots", 2)); OpeningHandRelics(); OpenHandStrategy(); AfterHandDrawn(); SettleTurnStrategy();
            hpAtTurn.Add(Hp);
        }
        public bool SelectEnemy(int index)
        {
            if (Finished || index < 0 || index >= enemies.Count || !enemies[index].Alive) return false;
            SelectedEnemy = index; EffectVersion++; return true;
        }
        private void EnsureTarget()
        {
            if (Target.Alive) return;
            for (var i = 0; i < enemies.Count; i++) if (enemies[i].Alive) { SelectedEnemy = i; return; }
        }
        public bool CanPlay(int index) => !Finished && Pick == null && index >= 0 && index < hand.Count && CanPay(hand[index]) && PlayBlock(hand[index]) == "";
        public bool PlayCard(int index)
        {
            if (!CanPlay(index) || !TargetAccepts(hand[index])) return false;
            uniqueEvents.Clear(); handChanges.Clear(); freePlays = 0;
            var snapshot = ExpansionSnapshot();
            var card = hand[index]; var target = SelectedEnemy; var endure = Block > 0;
            var mask = ActiveConditions(card); resolvingCard = card; resolvingMask = mask; var paidCost = CardCost(card); reactions.Clear(); gilded.Clear(); strikes.Clear();
            spentMana = UniqueContent.SpendsAllMana(card) ? Saturate((long)Mana + RelicPower("crystal_funnel", ComboContent.FunnelMana)) : 0; var placeDamage = PositionDamage(card, index);
            var credit = CreditCost(card); var blood = BloodCost(card); var forced = UnmetCondition(card) != "";
            Mana -= Math.Min(Mana, paidCost); nextDiscount = 0; hand.RemoveAt(index);
            if (card.Kind == CardKind.Power) powers.Add(card);
            else (LeavesFight(card) ? exhausted : discard).Add(Behind(card));
            borrowed.Remove(card); jokers.Remove(card);
            BeforePlayCombo(index, forced, blood); forcedPlay = forced; PayOnCredit(credit);
            if (card.Chroma != ChromaKind.None) crucibleCharges = Saturate((long)crucibleCharges + RelicPower("crucible"));   // Crisol: the next card drawn turns golden
            var extraCombo = card.Effects != null && (mask & 1u << (int)EffectCondition.Combo) != 0 && card.Effects.Any(e => e.Condition == EffectCondition.Combo) && !doubleComboUsed ? ComboMultiplier - 1 : 0;
            if (extraCombo > 0) doubleComboUsed = true;
            var casts = card.CastCount + (echoFifth > 0 && (cardsPlayed + 1) % 5 == 0 ? echoFifth : 0) + CrownCasts() + EncoreCasts();
            var printedDamage = card.Damage.Value;
            if (card.Effects != null) { printedDamage = 0; foreach (var layer in card.Effects) if (Active(layer, mask)) printedDamage += layer.Damage; }
            var damageBonus = printedDamage > 0 ? Saturate((long)nextDamage + GoldDamage(card) + placeDamage) : 0; if (printedDamage > 0) nextDamage = 0;
            var result = lastPlay = new PlayResult { Success = true, Casts = casts, ComboTimes = 1 + extraCombo };
            result.Combo = KeywordResolved(EffectCondition.Combo); result.Singular = KeywordResolved(EffectCondition.Singular); result.Void = KeywordResolved(EffectCondition.Void);
            result.Spoil = KeywordResolved(EffectCondition.Spoil); result.Reaction = KeywordResolved(EffectCondition.Reaction); result.Fury = KeywordResolved(EffectCondition.Fury); result.Endure = KeywordResolved(EffectCondition.Endure);
            Glass(card); var held = HoldBlows(card);
            var budget = MaxResolutionsPerPlay;   // the ceiling on what one play may resolve (CombatState.Fusion)
            for (var cast = 0; cast < casts; cast++)
            {
                var castHpBefore = enemies.Select(e => e.Hp).ToArray(); var castDrawnBefore = drawnToHand;
                if (budget <= 0) { RecordCast(result, castHpBefore, castDrawnBefore); continue; }
                var before = executeWounded && card.IsAttack ? enemies.Select(e => e.Hp).ToArray() : null;
                if (!enemies[target].Alive) { EnsureTarget(); target = SelectedEnemy; }
                BeforeCast(target); var aimed = target; var attack = BeforeAttack(card);
                if (card.Effects != null)
                { budget--; ResolveNumeric(card, target, mask, damageBonus); for (var repeat = 0; repeat < extraCombo && budget > 0; repeat++) { budget--; RepeatCondition(card, target, EffectCondition.Combo); }
                    if (KeywordResolved(EffectCondition.Spoil)) for (var repeat=0;repeat<RelicPower("split_dagger") && budget > 0;repeat++) { budget--; RepeatCondition(card,target,EffectCondition.Spoil); }
                    if (card.TurnPart != null && budget > 0) { budget--; ResolveTurnPart(card); } }   // a fused power's attack or skill part: on a random enemy
                else
                {
                    budget--; ResolvePlain(card, target, damageBonus, endure);
                }
                FollowUps(aimed, attack);   // La Bestia, the Armas
                if (card.IsAttack && (poisonAttacks > 0 || attacksPlayed == 0 && HasRelic("poison_vial")))
                {
                    var poisonStacks = attacksPlayed == 0 ? RelicPower("poison_vial") : 0;
                    if (poisonAttacks > 0) { poisonAttacks--; poisonStacks += 2; }
                    var poisoned = enemies[target].Alive ? enemies[target] : enemies.FirstOrDefault(e => e.Alive);
                    PoisonEnemy(poisoned, poisonStacks);
                }
                if (before != null) for (var i = 0; i < enemies.Count; i++)
                    if (enemies[i].Hp < before[i] && enemies[i].Hp * 4L < enemies[i].MaxHp) enemies[i].LoseHp(enemies[i].Hp);
                RecordCast(result, castHpBefore, castDrawnBefore);
            }
            Glass(null); if (held) KeepBlows();
            NoteRepeats(casts - 1);
            var tailHp = enemies.Select(e => e.Hp).ToArray(); var tailDrawn = drawnToHand;
            AfterPlayRelics(target, paidCost);
            cardsPlayed++; EffectVersion++; AfterPlayUnique(card); AfterPlayCombo(card); AfterPlayStrategy(card); AfterCompletedPlay();
            AfterCardExpansion(result, card, snapshot); CheckWins();
            EnemyPatterns.ReactToDeaths(enemies); HandleEnemyDeaths(); EnsureTarget();
            RefreshJokers(); MergeTail(result, tailHp, tailDrawn); OpenPick();
            return true;
        }
        /// <summary>A card that keeps its numbers in the plain fields (starter cards, tokens).</summary>
        private void ResolvePlain(CardDefinition card, int target, int damageBonus, bool endure)
        {
            if (card.Id == "t_daga_oculta") DaggerHit();
            if (card.Id == StrategyContent.Wound) HitRandom(usefulPain);   // Dolor Útil
            DamageFromCard(target, card.Damage.Value, damageBonus);
            GainCardBlock((long)card.Block + (cardsPlayed > 0 ? card.ComboBlock : 0));
            if (endure) GainStrength(card.EndureStrength);
            GainMana(card.ManaGain);
            if (card.FireStacks > 0) ApplyElement(target, ElementKind.Fire, CardStacks(card, ElementKind.Fire, card.FireStacks));
            DrawCards(card.Draw);
        }
        public bool EndTurn()
        {
            if (Finished || Pick != null) return false;
            enemyLog.Clear(); strikes.Clear(); uniqueEvents.Clear(); handChanges.Clear(); freePlays = 0; stolenTurn = false;
            SettlePickpocket();
            AddBlock(endTurnBlock); EndTurnRelics(); EndTurnStrategy(); EndTurnUnique(); EndTurnCombo();
            nextDiscount = 0; nextDamage = 0; pickpocketGold = 0;
            FrostbiteLost = HeroStatuses[StatusKind.Frostbite] > 0 && hand.Count > 0 ? FrostbiteHero(hand.Count) : 0;   // Congelación: cards still in hand
            BurnEmbers();   // Ascuas
            for (var i = 0; i < hand.Count;)
            {
                if (hand[i].Id == "status_espora" && !HasRelic("antidote")) HeroStatuses.Add(StatusKind.Poison, 3);
                if (LeavesHand(hand[i])) hand.RemoveAt(i); else i++;
            }
            HeroStatuses.Tick(StatusKind.Weak); HeroStatuses.Tick(StatusKind.Vulnerable); HeroStatuses.Tick(StatusKind.Frail);
            HeroStatuses.Tick(StatusKind.Bleed); HeroStatuses.Tick(StatusKind.Necrosis); HeroStatuses.Tick(StatusKind.Exhaustion); HeroStatuses.Tick(StatusKind.Frostbite);
            if (!StealTurn())
                for (var acts = 1 + TakeOwedTurns(); acts > 0 && !Defeat; acts--)   // once, and once more per stolen turn
                {
                    foreach (var enemy in enemies) { enemy.KeepBlock(enemy.Statuses[StatusKind.Shell]); if (ClearMarked(enemy)) enemy.Statuses.Remove(StatusKind.Marked); enemy.Statuses.Remove(StatusKind.Ward); }
                    hitLastEnemyTurn = false; deathEvents.Clear(); thirstFeeds.Clear();
                    if (legacy) ExecuteLegacy(); else for (var i = 0; i < enemies.Count; i++) ExecuteEnemy(enemies[i]);
                    AppendQueuedSummons();
                    if (!legacy)
                        foreach (var enemy in enemies) if (enemy.Alive) PlanEnemy(enemy);
                }
            EndPromises(); EndPromisesCombo();
            EnemyPatterns.ReactToDeaths(enemies); HandleEnemyDeaths(false); CheckRelicDeaths(); SpreadPoison();
            if (!stolenTurn && !retainBlock && !(Turn == 1 && HasRelic("anchor"))) Block = HasRelic("worn_roundel") ? Block / 2 : 0; retainBlock = false; catalyst = 0;
            cardsPlayed = 0; discardsThisTurn = 0; decoys = 0; counterDamage = 0; doubleComboUsed = false; turnStartAlive = enemies.Count(e => e.Alive); HpLostThisTurn = 0; thirstFed = false; EffectVersion++; ResetRelicTurn();
            {
                Turn++; StartTurnFloor4(); manaMaximum = Saturate((long)manaMaximum + RelicPower("eternal_fount"));
                ManaExhausted = HeroStatuses[StatusKind.Exhaustion] > 0 ? Math.Min(1, ManaMaximum) : 0;   // Agotamiento
                Mana = HasRelic("burnt_abacus") ? Math.Max(0, Mana + RelicPower("eternal_fount") - ManaExhausted) : ManaMaximum - ManaExhausted;
                reactions.Clear(); var relicDraw = StartTurnRelics();
                var poison = Invincible ? 0 : Survive(Math.Min(Hp, HeroStatuses[StatusKind.Poison])); hitBlock = Block; fatalExcess = Math.Max(0, HeroStatuses[StatusKind.Poison] - Hp); Hp -= poison; OnHpLost(poison, true); if (poison > 0) Revive(); HeroStatuses.Tick(StatusKind.Poison);
                TurnStartPoison = poison; TurnStartSelfLoss = 0;
                var drawCount = Math.Max(0, handSize - HeroStatuses[StatusKind.Entangled] - (HasRelic("upside_candle") ? UniqueContent.CandleDraw : 0)); HeroStatuses.Remove(StatusKind.Entangled);
                turnStartTracking = true;
                try { StartTurnCombo(); StartTurnUnique(); StartTurnStrategy(); TriggerPowers(); var extra = pendingDraws; pendingDraws = 0; DrawCards(drawCount + extra + relicDraw); AfterHandDrawn(); AfterHandStrategy(); FusedTurnParts(); GhostRepeats(); ReplayTurn(); }
                finally { turnStartTracking = false; }
            }
            EnemyPatterns.ExpansionReact(enemies); HandleEnemyDeaths();   // deaths and broken Carga at the start of the hero's turn
            FeedThirst(); EnemyPatterns.ExpansionReact(enemies);          // Ansia de Sangre: poison at the start of the turn counts
            foreach (var enemy in enemies) enemy.HpAtTurnStart = enemy.Hp;   // Rebobinar heals back up to this
            hpAtTurn.Add(Hp); RefreshJokers();
            EnsureTarget(); SettleTurnStrategy(); OpenPick(); return true;
        }
        private void ExecuteLegacy()
        {
            if (EnemyIntendsBlock) Target.GainBlock(8); else HitHero(EnemyDamage);
            if (!Defeat) Target.LoseHp(Fire);
        }
        private void ExecuteEnemy(EnemyState enemy)
        {
            if (!enemy.Alive) return;
            enemy.LoseHp(enemy.Statuses[StatusKind.Poison]); if (!plague) enemy.Statuses.Tick(StatusKind.Poison);   // Plaga Eterna
            if (!enemy.Alive) return;
            if (enemy.Statuses[StatusKind.Frozen] > 0 && !enemy.Definition.Boss && !enemy.Definition.Elite)
            { if (!enemy.IceAge) enemy.Statuses.Tick(StatusKind.Frozen); NoteLostAction(); enemy.LoseHp(enemy.Statuses[StatusKind.Fire]); return; }
            EnemyPatterns.BeforeAct(enemy, enemies);
            var intent = enemy.Intent;
            var x = intent.Extras;
            var lost = 0L;
            var action = new EnemyAction { Index = enemies.IndexOf(enemy), MoveId = intent.Id };
            enemyLog.Add(action);
            var ritual = enemy.Statuses[StatusKind.Ritual];   // Rito it had before acting (not the turn it gains it)
            if (intent.Kind == IntentKind.Stun) action.Stunned = true;
            else ActOut(enemy, intent, x, action, ref lost);
            enemy.Statuses.Tick(StatusKind.Weak); enemy.Statuses.Tick(StatusKind.Vulnerable); enemy.Statuses.Tick(StatusKind.Frozen);
            if (enemy.Definition.Ai == "seta" && enemy.Statuses[StatusKind.Fuse] > 1) enemy.Statuses.Tick(StatusKind.Fuse);
            enemy.LoseHp(enemy.Statuses[StatusKind.Fire]);
            if (!action.Stunned) AfterActFloor2(enemy, action, ritual);
            AfterActFloor3(enemy, action); AfterActFloor4(enemy, action);
        }
        private void ActOut(EnemyState enemy, EnemyIntent intent, IntentExtras x, EnemyAction action, ref long lost)
        {
            if (x.Any) BeforeHitsExpansion(enemy, x, action);
            if (intent.Kind == IntentKind.Attack && BurstRune(enemy)) return;   // Runa Trampa: it does not live to strike
            if (intent.Kind == IntentKind.Attack)
                for (var hit = 0; hit < Math.Max(1, intent.Hits) && !Defeat && enemy.Alive; hit++)
                {
                    var blockBefore = Block;
                    var l = EnemyHit(enemy, enemy.HitDamage(HeroStatuses), x.Pierce); lost += l; action.Hits.Add(l);
                    if (x.Pierce) action.Pierced = Saturate((long)action.Pierced + Math.Min(blockBefore, l));   // Perforante: what the block would have stopped
                }
            if (intent.Kind == IntentKind.Block) enemy.GainBlock(intent.Value);
            if (intent.Id == "" && intent.Kind == IntentKind.Debuff) if (!BlocksDebuff(StatusKind.Weak, 2, enemy)) { HeroStatuses.Add(StatusKind.Weak, 2); action.Debuffs.Add(new StatusAmount(StatusKind.Weak, 2)); }
            if (intent.Lifesteal) action.Healed += enemy.Heal((int)Math.Min(int.MaxValue, lost));
            enemy.GainBlock(intent.Block);
            foreach (var buff in intent.Buffs) enemy.Statuses.Add(buff.Kind, buff.Amount);
            foreach (var debuff in intent.Debuffs) if (!BlocksDebuff(debuff.Kind, debuff.Amount, enemy)) { HeroStatuses.Add(debuff.Kind, debuff.Amount); action.Debuffs.Add(debuff); }
            foreach (var spawn in intent.Cards) { SpawnStatusCards(spawn); action.Cards.Add(spawn); }
            foreach (var ally in enemies)
            {
                if (!ally.Alive) continue;
                if (ally != enemy)
                {
                    ally.GainBlock(intent.AllyBlock);
                    foreach (var buff in intent.AllyBuffs) ally.Statuses.Add(buff.Kind, buff.Amount);
                }
                var healed = ally.Heal(intent.HealAllies);
                if (ally == enemy) action.Healed += healed;
            }
            if (x.Any) AfterEffectsExpansion(enemy, x, action);
            if (intent.SelfDestruct) { enemy.LoseHp(enemy.Hp); action.Exploded = true; }
            if (x.SplitInto != null) Split(enemy, x, action);
        }
        private int EnemyHit(EnemyState enemy, int damage, bool pierce = false)
        {
            if (HitsPrevented(enemy)) return 0;
            if (decoys > 0)
            {
                var others = enemies.Where(e => e != enemy && e.Alive).ToArray();
                if (others.Length > 0) { decoys--; others[random.Next(others.Length)].Damage(damage); return 0; }
            }
            if (BannerTakes(enemy, damage)) return 0;
            damage = RelicIncomingDamage(damage, enemy);
            var fullyBlocked = damage > 0 && !pierce && Block >= damage;
            var lost = HitHero(damage, pierce); if (fullyBlocked && counterDamage > 0) enemy.Damage(counterDamage);
            CloakBurns(enemy);
            return lost;
        }
        private int HitHero(int damage, bool pierce = false)
        {
            var absorbed = pierce ? 0 : Math.Min(Block, damage);   // Perforante ignores the block (and keeps it)
            var through = SoldierStops(damage - absorbed);
            var lost = TakeHit(Saturate(absorbed + GlassLoss(through)), absorbed);
            OnHpLost(lost, false); if (lost > 0) { hitLastEnemyTurn = true; painHit = lost; } Revive(); return lost;
        }
        private void PlanEnemy(EnemyState enemy)
        {
            if (enemy.Definition.Ai != "crypt") { enemy.Plan(HeroStatuses, enemies); return; }
            var roll = random.NextDouble();
            enemy.Intent = roll < .55 ? new EnemyIntent(IntentKind.Attack, random.Next(5, 16))
                : roll < .80 ? new EnemyIntent(IntentKind.Block, random.Next(4, 11))
                : new EnemyIntent(roll < .92 ? IntentKind.Buff : IntentKind.Debuff);
        }
        public bool ApplyElement(int index, ElementKind element, int stacks)
        {
            var linked = index >= 0 && index < enemies.Count && enemies[index].LinkedTo != null ? enemies.IndexOf(enemies[index].LinkedTo) : -1;
            var reacted = ApplyElement(index, element, stacks, true);
            if (linked >= 0 && stacks > 0) ApplyElement(linked, element, (stacks + 1) / 2, true);   // Cadena Arcana: half for the other
            return reacted;
        }
        private bool ApplyElement(int index, ElementKind element, int stacks, bool spread)
        {
            if (index < 0 || index >= enemies.Count || !enemies[index].Alive || stacks <= 0) return false;
            EffectVersion++; NoteElement(element, stacks);
            var enemy = enemies[index]; var incoming = (StatusKind)((int)StatusKind.Fire + (int)element);
            var previous = incoming;
            for (var i = 0; i < 4; i++) if (enemy.Statuses[(StatusKind)((int)StatusKind.Fire + i)] > 0) { previous = (StatusKind)((int)StatusKind.Fire + i); break; }
            if (previous == incoming) { enemy.Statuses.Add(incoming, stacks); return false; }
            var total = (int)Math.Min(int.MaxValue, (long)stacks + enemy.Statuses[previous]); var heldBefore = enemy.Statuses[previous];
            for (var i = 0; i < 4; i++) enemy.Statuses.Remove((StatusKind)((int)StatusKind.Fire + i));
            var repeats = catalyst > 0 ? 2 : 1; if (catalyst > 0) catalyst--;
            if (!lensUsed && HasRelic("prismatic_lens")) { lensUsed = true; repeats++; }
            if (++reactionsTurn == 3) repeats = Saturate((long)repeats + RelicPower("copper_still"));   // Alambique de Cobre
            for (var repeat = 0; repeat < repeats; repeat++) ResolveReaction(enemy, previous, incoming, total, spread);
            if (enemy.Alive && HasRelic("quintessence") && !ElementOf(enemy).HasValue) enemy.Statuses.Add(previous, heldBefore);   // Quintaesencia
            EchoElement(enemy, incoming);
            return true;
        }
        private void ResolveReaction(EnemyState enemy, StatusKind previous, StatusKind incoming, int total, bool spread)
        {
            var index = enemies.IndexOf(enemy);
            var a = Math.Min((int)previous, (int)incoming); var b = Math.Max((int)previous, (int)incoming);
            ReactionKind reaction;
            if (a == (int)StatusKind.Fire && b == (int)StatusKind.Water) { reaction = ReactionKind.Steam; foreach (var other in enemies) if (other == enemy || archmage && other.Alive) { other.Damage((BigInteger)2 * total); other.Statuses.Add(StatusKind.Weak, RelicPower("cauldron")); } }
            else if (a == (int)StatusKind.Fire && b == (int)StatusKind.Earth) { reaction = ReactionKind.Magma; foreach (var other in enemies) if (other == enemy || archmage && other.Alive) { other.ClearBlock(); other.Statuses.Add(StatusKind.Vulnerable, 2); other.Damage(RelicPower("volcano_ember", 5)); } }
            else if (a == (int)StatusKind.Fire && b == (int)StatusKind.Air)
            {
                reaction = ReactionKind.Wildfire; enemy.Statuses.Add(StatusKind.Fire, total);
                if (spread) for (var i = 0; i < enemies.Count; i++) if (i != index) ApplyElement(i, ElementKind.Fire, Saturate((long)total + RelicPower("lava_stone")), false);
            }
            else if (a == (int)StatusKind.Water && b == (int)StatusKind.Earth) { reaction = ReactionKind.Mud; AddBlock(3L * total); }
            else if (a == (int)StatusKind.Water && b == (int)StatusKind.Air) { reaction = ReactionKind.Freeze; foreach (var other in enemies) if ((other == enemy || archmage && other.Alive) && other.Statuses[StatusKind.Frozen] == 0) Freeze(other, 1 + (other.Definition.Boss || other.Definition.Elite ? 0 : RelicPower("frost_crystal"))); }
            else { reaction = ReactionKind.Sandstorm; foreach (var other in enemies) if (other.Alive) other.Statuses.Add(StatusKind.Weak, 1 + RelicPower("witch_broom")); }
            NoteReaction(reaction, previous, incoming, total);
            HitRandom(RelicPower("storm_orb", 3));
            AddBlock(reactionBlock); pendingDraws = Saturate((long)pendingDraws + reactionDraw);
            reactions.Add(new ReactionEvent(enemy.Id, reaction, total, (ElementKind)((int)previous - (int)StatusKind.Fire), (ElementKind)((int)incoming - (int)StatusKind.Fire))); EnemyPatterns.ReactToDeaths(enemies);
        }
        public static CardDefinition StatusCard(string id)
        {
            switch (id)
            {
                case "status_espora": return new CardDefinition(id, "Espora", 1, 0, 0);
                case "status_moho": return new CardDefinition(id, "Moho", 0, 0, 0);
                case "status_herida": return new CardDefinition(id, "Herida", 0, 0, 0);
                default: throw new ArgumentException("Unknown status card");
            }
        }
        private void SpawnStatusCards(StatusCardSpawn spawn)
        {
            for (var i = 0; i < spawn.Count; i++)
            {
                var card = StatusCard(spawn.Id);
                if (spawn.Id != "status_herida" && HasRelic("broken_chain")) fading.Add(card);   // Cadena Rota: enemy junk is ethereal
                if (spawn.Pile == "draw") draw.Insert(random.Next(draw.Count + 1), card);
                else if (spawn.Pile == "hand" && hand.Count < 10) hand.Add(card);
                else discard.Add(card);
            }
        }
        private void OnDraw(CardDefinition card)
        {
            if (card.Id == "status_moho") Mana = Math.Max(0, Mana - 1);
            if (card.Id == ComboContent.Seal) AddBlock(ComboContent.SealBlock);   // Los Cinco Sellos: each one protects a little when drawn
            if (card.Id == StrategyContent.Wound) NoteWoundDrawn();
            if (card.Id != StrategyContent.BrokenSpell) return;
            var at = hand.LastIndexOf(card); if (at < 0) return;   // Hechizo Roto: another spell each time
            var spell = Rewrite(card); if (fleeting.Remove(card)) fleeting.Add(spell); Transformed(spell); ReplaceInHand(at, spell);
        }
        private void DrawCards(int count)
        {
            var previousPending = pendingDraws;
            for (var i = 0; i < Math.Max(0, count) && hand.Count < 10; i++)
            {
                if (draw.Count == 0) { if (discard.Count == 0) break; draw.AddRange(discard); discard.Clear(); Shuffle(); pendingDraws += OnReshuffle(); }
                var index = draw.Count - 1; var card = draw[index]; draw.RemoveAt(index); NotePileEmpty();
                if (card.PlayOnDraw) { for (var cast = 0; cast < card.CastCount; cast++) DaggerHit(); CountDrawnDagger(); }
                else { card = CrucibleDraw(card); hand.Add(card); drawnToHand++; OnDraw(card); }
            }
            var extra = pendingDraws - previousPending; if (extra > 0) { pendingDraws = previousPending; DrawCards(extra); }
        }
        private void Shuffle()
        {
            for (var i = draw.Count - 1; i > 0; i--) { var other = random.Next(i + 1); var card = draw[i]; draw[i] = draw[other]; draw[other] = card; }
        }
    }
}
