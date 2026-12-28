using System;
using System.Collections.Generic;
using System.Collections.ObjectModel;
using System.Linq;

namespace LastWish.Domain
{
    public enum ReactionKind { Steam, Magma, Wildfire, Mud, Freeze, Sandstorm }
    public readonly struct ReactionEvent
    {
        public string EnemyId { get; }
        public ReactionKind Kind { get; }
        public Big Stacks { get; }
        /// <summary>What its effect is worth: the stacks, or more with the Archimago.</summary>
        public Big Strong { get; }
        /// <summary>The element the enemy held and the one that arrived (the two icons of the reaction show).</summary>
        public ElementKind First { get; }
        public ElementKind Second { get; }
        /// <summary>HP it took from each enemy (their order) and block it gave the hero; null when nobody is watching (<see cref="CombatState.Filming"/>).</summary>
        public Big[] Lost { get; }
        public Big Shield { get; }
        public ReactionEvent(string enemyId, ReactionKind kind, Big stacks, ElementKind first = ElementKind.Fire, ElementKind second = ElementKind.Water, Big? strong = null, Big[] lost = null, Big shield = default)
        { EnemyId = enemyId; Kind = kind; Stacks = stacks; First = first; Second = second; Strong = strong ?? stacks; Lost = lost; Shield = shield; }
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
        public HeroDefinition Hero { get; private set; }
        /// <summary>Pruebas: enemy attacks, poison and own effects never lower the hero's HP.</summary>
        public bool Invincible { get; set; }
        public Big Hp { get; private set; }
        public Big Block { get; private set; }
        public Big Mana { get; private set; }
        public Big Strength { get; private set; }
        public int Turn { get; private set; } = 1;
        public int SelectedEnemy { get; private set; }
        public EnemyState Target => enemies[SelectedEnemy];
        public Big EnemyHp => Target.Hp;
        public Big EnemyMaxHp => Target.MaxHp;
        public string EnemyName => Target.Definition.Name;
        public Big EnemyBlock => Target.Block;
        public Big EnemyDamage => legacy ? legacyDamage + (Turn - 1) / 3 : Target.HitDamage(HeroStatuses);
        public bool EnemyIntendsBlock => legacy ? Turn % 3 == 0 : Target.Intent.Kind != IntentKind.Attack;
        public Big Fire => Target.Statuses[StatusKind.Fire];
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
        public CombatState(HeroDefinition hero, IEnumerable<CardDefinition> deck, int seed, Big initialHp,
            IEnumerable<EnemyState> encounter, int extraDraw = 0, IEnumerable<OwnedRelic> relics = null)
        {
            Hero = hero ?? throw new ArgumentNullException(nameof(hero));
            BindRelics(relics); manaMaximum = Saturate(hero.MaxMana + RelicPower("combat_amulet"));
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
            if (HasRelic("burnt_abacus")) Mana = manaMaximum = Saturate(RelicPower("burnt_abacus", UniqueContent.AbacusMana) + RelicPower("combat_amulet"));
            SwapForeignCards();
            Shuffle(); CombatStartRelics(); OfferPowers(); OpenBreaker(); OpenStrategy(); DrawCards(handSize + RelicPower("silent_boots", 2) + RelicPower("spyglass")); GainManaOver(RelicPower("silent_boots") + RelicPower("counted_sand")); OpeningHandRelics(); OpenHandStrategy(); OpenHandLegend(); AfterHandDrawn(); AfterHandBreaker(); SettleTurnStrategy();
            hpAtTurn.Add(Hp); AimAtLife();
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
        /// <summary>Veneno that each blow of Hoja Envenenada leaves.</summary>
        public const int BladePoison = 3;
        public bool CanPlay(int index) => !Finished && Pick == null && index >= 0 && index < hand.Count && CanPay(hand[index]) && PlayBlock(hand[index]) == "";
        public bool PlayCard(int index)
        {
            if (!CanPlay(index) || !TargetAccepts(hand[index])) return false;
            TryGamble(index); uniqueEvents.Clear(); handChanges.Clear(); freePlays = 0; critsNow = 0; ClearBlows(BlowPhase.Play);
            var snapshot = ExpansionSnapshot(); var poured = Brim(index); var forged = IsForged(hand[index]);
            var card = hand[index]; var target = SelectedEnemy; var endure = Block > 0;
            var mask = ActiveConditions(card); resolvingCard = card; resolvingMask = mask; var paidCost = CardCost(card); costPlayed = paidCost; reactions.Clear(); gilded.Clear(); strikes.Clear();
            spentMana = UniqueContent.SpendsAllMana(card) ? Saturate(Mana + RelicPower("crystal_funnel", ComboContent.FunnelMana)) : 0; var placeDamage = PositionDamage(card, index);
            var credit = CreditCost(card); var blood = BloodCost(card); var forced = UnmetCondition(card) != "";
            var spent = Num.Min(Mana, paidCost); Mana -= spent; NoteManaSpent(spent); nextDiscount = 0; hand.RemoveAt(index);
            if (card.Kind == CardKind.Power) powers.Add(card);
            else (LeavesFight(card) ? exhausted : discard).Add(Behind(card));
            borrowed.Remove(card); jokers.Remove(card);
            BeforePlayCombo(index, forced, blood); forcedPlay = forced; PayOnCredit(credit);
            if (card.Chroma != ChromaKind.None) crucibleCharges = Few(crucibleCharges + RelicPower("crucible"));   // Crisol: the next card drawn turns golden
            var extraCombo = card.Effects != null && (mask & 1u << (int)EffectCondition.Combo) != 0 && card.Effects.Any(e => e.Condition == EffectCondition.Combo) && !doubleComboUsed ? ComboMultiplier - 1 : 0;
            if (extraCombo > 0) doubleComboUsed = true;
            // a count can be stacked without end (Moneda al Aire that repeats itself): past what one play may resolve it only hung the game
            var casts = (int)Math.Min(MaxResolutionsPerPlay, (long)card.CastCount + (echoFourth > 0 && (cardsPlayed + 1) % 4 == 0 ? echoFourth : 0) + (echoThird > 0 && (cardsPlayed + 1) % 3 == 0 ? echoThird : 0) + CrownCasts() + EncoreCasts() + BreakerCasts(card) + (card.Kind == CardKind.Skill && !skillPlayedCombat ? RelicPower("old_scroll") : 0));   // Pergamino Viejo: the first Habilidad, twice
            var printedDamage = card.Damage.Value;
            if (card.Effects != null) { printedDamage = 0; foreach (var layer in card.Effects) if (Active(layer, mask)) printedDamage += layer.Damage; }
            var damageBonus = printedDamage > 0 ? Saturate(nextDamage + GoldDamage(card) + placeDamage) : 0; if (printedDamage > 0) nextDamage = 0;
            var result = lastPlay = new PlayResult { Success = true, Casts = casts, ComboTimes = 1 + extraCombo };
            result.Combo = KeywordResolved(EffectCondition.Combo); result.Singular = KeywordResolved(EffectCondition.Singular); result.Void = KeywordResolved(EffectCondition.Void);
            result.Spoil = KeywordResolved(EffectCondition.Spoil); result.Reaction = KeywordResolved(EffectCondition.Reaction); result.Fury = KeywordResolved(EffectCondition.Fury); result.Endure = KeywordResolved(EffectCondition.Endure);
            playDepth++; Glass(card, true); var held = HoldBlows(card);
            var budget = MaxResolutionsPerPlay;   // the ceiling on what one play may resolve (CombatState.Fusion)
            for (var cast = 0; cast < casts; cast++)
            {
                castNow = Math.Min(cast, PlayResult.MostShown - 1); var castHpBefore = enemies.Select(e => e.Hp).ToArray(); var castOpened = enemies.Select(e => e.OpenedInAll).ToArray(); var castDrawnBefore = drawnToHand;
                if (budget <= 0) break;
                var before = executeWounded && card.IsAttack ? enemies.Select(e => e.Hp).ToArray() : null;
                if (!enemies[target].Alive) { EnsureTarget(); target = SelectedEnemy; }
                BeforeCast(target); var aimed = target; var attack = BeforeAttack(card);
                if (card.Effects != null)
                { budget--; ResolveNumeric(card, target, mask, damageBonus); var apart = extraCombo.Count(RepeatsApart);
                    for (var repeat = 0; repeat < apart && budget > 0; repeat++) { budget--; RepeatCondition(card, target, EffectCondition.Combo); }
                    if (extraCombo > apart && budget > 0) { budget--; RepeatCondition(card, target, EffectCondition.Combo, extraCombo - apart); }
                    if (KeywordResolved(EffectCondition.Spoil)) for (var repeat=0;repeat<RelicPower("split_dagger") && budget > 0;repeat++) { budget--; RepeatCondition(card,target,EffectCondition.Spoil); }
                    if (card.TurnPart != null && budget > 0) { budget--; ResolveTurnPart(card); } }   // a fused power's attack or skill part: on a random enemy
                else
                {
                    budget--; ResolvePlain(card, target, damageBonus, endure);
                }
                FollowUps(aimed, attack);   // La Bestia, the Armas
                if (card.IsAttack && (poisonAttacks > 0 || attacksPlayed == 0 && HasRelic("poison_vial")))
                {
                    var poisonStacks = attacksPlayed == 0 ? RelicPower("poison_vial", 2) : 0;
                    if (poisonAttacks > 0) { poisonAttacks--; poisonStacks += BladePoison; }
                    var poisoned = enemies[target].Alive ? enemies[target] : enemies.FirstOrDefault(e => e.Alive);
                    PoisonEnemy(poisoned, poisonStacks);
                }
                if (before != null) for (var i = 0; i < enemies.Count; i++)
                    if (enemies[i].Hp < before[i] && enemies[i].Hp * 100 < enemies[i].MaxHp * woundedPercent) enemies[i].LoseHp(enemies[i].Hp);
                RecordCast(result, castHpBefore, castDrawnBefore, castOpened);
            }
            Glass(null); playDepth--; if (held) KeepBlows();
            NoteRepeats(casts - 1);
            var tailHp = enemies.Select(e => e.Hp).ToArray(); var tailDrawn = drawnToHand;
            AfterPlayRelics(target, paidCost); card = Drained(card, poured);
            cardsPlayed++; EffectVersion++; AfterPlayUnique(card); AfterPlayCombo(card); AfterPlayStrategy(card); AfterPlayBreaker(card, result, forged); AfterCompletedPlay(); AfterPlayLegend(card, result, forged);
            AfterCardExpansion(result, card, snapshot); CheckWins();
            EnemyPatterns.ReactToDeaths(enemies); HandleEnemyDeaths(); EnsureTarget();
            AimAtLife(); RefreshJokers(); MergeTail(result, tailHp, tailDrawn); OpenPick();
            return true;
        }
        /// <summary>Asesina: she finishes whoever is left with less life than this.</summary>
        /// <summary>A card that keeps its numbers in the plain fields (starter cards, tokens).</summary>
        private void ResolvePlain(CardDefinition card, int target, Big damageBonus, bool endure)
        {
            if (card.Id == "t_daga_oculta") DaggerHit();
            if (card.Id == StrategyContent.Wound) HitRandom(usefulPain, "wr_dolor_util");   // Dolor Útil
            DamageFromCard(target, card.Damage.Value, damageBonus); SpreadBlow(target, card.Damage.Value, damageBonus);
            GainCardBlock(card.Block + (cardsPlayed > 0 ? card.ComboBlock : 0));
            if (endure) GainStrength(card.EndureStrength);
            GainMana(card.ManaGain);
            if (card.FireStacks > 0) ApplyElement(target, ElementKind.Fire, CardStacks(card, ElementKind.Fire, card.FireStacks));
            DrawCards(card.Draw);
        }
        public bool EndTurn()
        {
            if (Finished || Pick != null) return false;
            enemyLog.Clear(); film.Clear(); strikes.Clear(); uniqueEvents.Clear(); handChanges.Clear(); freePlays = 0; stolenTurn = false; ClearBlows(BlowPhase.TurnEnd);
            SettlePickpocket();
            if (endTurnBlock > 0) { var skin = BeginAct(Filming ? powers.FirstOrDefault(p => CardFusion.Leaves(p).Any(l => l.Id == "wr_piel_acero")) : null, out var was); AddBlock(endTurnBlock); if (skin?.Power != null) EndAct(skin, was); }
            EndTurnRelics(); EndTurnStrategy(); EndTurnUnique(); EndTurnCombo(); EndTurnBreaker();
            nextDiscount = 0; nextDamage = 0; pickpocketGold = 0;
            FrostbiteLost = HeroStatuses[StatusKind.Frostbite] > 0 && hand.Count > 0 ? FrostbiteHero(hand.Count) : 0;   // Congelación: cards still in hand
            BurnEmbers();   // Ascuas
            DischargeStatic();   // Estática: the mana she keeps
            for (var i = 0; i < hand.Count;)
            {
                if (hand[i].Id == "status_espora" && !HasRelic("antidote")) HeroStatuses.Add(StatusKind.Poison, 3);
                if (LeavesHand(hand[i])) hand.RemoveAt(i); else i++;
            }
            HeroStatuses.Tick(StatusKind.Weak); HeroStatuses.Tick(StatusKind.Vulnerable); HeroStatuses.Tick(StatusKind.Frail);
            HeroStatuses.Tick(StatusKind.Bleed); HeroStatuses.Tick(StatusKind.Necrosis); HeroStatuses.Tick(StatusKind.Exhaustion); HeroStatuses.Tick(StatusKind.Frostbite);
            if (!StealTurn())
                {
                    foreach (var enemy in enemies) { if (enemy.Statuses[StatusKind.Husk] <= 0) enemy.KeepBlock(enemy.Statuses[StatusKind.Shell]); if (ClearMarked(enemy)) enemy.Statuses.Remove(StatusKind.Marked); enemy.Statuses.Remove(StatusKind.Ward); }
                    hitLastEnemyTurn = false; deathEvents.Clear(); thirstFeeds.Clear(); Shoot(TurnMoment.Open);
                    if (legacy) ExecuteLegacy(); else for (var i = 0; i < enemies.Count; i++) ExecuteEnemy(enemies[i]);
                    AppendQueuedSummons();
                    if (!legacy)
                        foreach (var enemy in enemies) if (enemy.Alive) PlanEnemy(enemy);
                }
            EndPromises(); EndPromisesCombo(); EndPromisesLegend();
            EnemyPatterns.ReactToDeaths(enemies); HandleEnemyDeaths(false); CheckRelicDeaths(true); SpreadPoison(); if (film.Count > 0) Shoot(TurnMoment.Close);
            if (!stolenTurn && !retainBlock && !InForm(Angel) && !(Turn == 1 && HasRelic("anchor"))) Block = HasRelic("worn_roundel") ? Block / 2 : 0; retainBlock = false; catalyst = strongCatalyst = 0;
            cardsPlayed = 0; discardsThisTurn = 0; decoys = 0; counterDamage = 0; doubleComboUsed = false; turnStartAlive = enemies.Count(e => e.Alive); HpLostThisTurn = 0; thirstFed = false; EffectVersion++; ResetRelicTurn();
            {
                Turn++; StartTurnFloor4(); manaMaximum = Saturate(manaMaximum + RelicPower("eternal_fount"));
                ManaExhausted = HeroStatuses[StatusKind.Exhaustion] > 0 ? Num.Min(1, ManaMaximum) : 0;   // Agotamiento
                Mana = HasRelic("burnt_abacus") ? Num.Max(0, Mana + RelicPower("burnt_abacus", 2) + RelicPower("eternal_fount") - ManaExhausted) : ManaMaximum - ManaExhausted;
                reactions.Clear(); var relicDraw = StartTurnRelics();
                var poison = Invincible ? 0 : Survive(Num.Min(Hp, HeroStatuses[StatusKind.Poison])); hitBlock = Block; fatalExcess = Num.Max(0, HeroStatuses[StatusKind.Poison] - Hp); Hp -= poison; OnHpLost(poison, true); if (poison > 0) Revive(); HeroStatuses.Tick(StatusKind.Poison);
                TurnStartPoison = poison; TurnStartSelfLoss = 0;
                var drawCount = Num.Max(0, handSize - HeroStatuses[StatusKind.Entangled].Count(1000)); HeroStatuses.Remove(StatusKind.Entangled);
                turnStartTracking = true; blowPhase = BlowPhase.TurnStart;
                try { StartTurnBreaker(); StartTurnCombo(); StartTurnUnique(); StartTurnStrategy(); TriggerPowers(); var extra = pendingDraws; pendingDraws = 0; DrawCards(drawCount + extra + relicDraw); AfterHandDrawn(); AfterHandStrategy(); AfterHandBreaker(); FusedTurnParts(); GhostRepeats(); ReplayTurn(); }
                finally { turnStartTracking = false; }
            }
            EnemyPatterns.ExpansionReact(enemies); HandleEnemyDeaths();   // deaths and broken Carga at the start of the hero's turn
            FeedThirst(); EnemyPatterns.ExpansionReact(enemies);          // Ansia de Sangre: poison at the start of the turn counts
            foreach (var enemy in enemies) enemy.HpAtTurnStart = enemy.Hp;   // Rebobinar heals back up to this
            hpAtTurn.Add(Hp); AimAtLife(); RefreshJokers();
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
            enemy.LoseHp(enemy.Statuses[StatusKind.Poison]); if (plagues == 0) enemy.Statuses.Tick(StatusKind.Poison); else enemy.Statuses.Add(StatusKind.Poison, enemy.Statuses[StatusKind.Poison] * plagues);   // Plaga Eterna: it doubles
            if (film.Count > 0 && film[film.Count - 1].EnemyHp[enemies.IndexOf(enemy)] != enemy.Hp) Shoot(TurnMoment.Suffered, enemy);
            if (!enemy.Alive) return;
            if (enemy.Statuses[StatusKind.Frozen] > 0 && !enemy.Definition.Boss && !enemy.Definition.Elite)
            { if (!enemy.IceAge) enemy.Statuses.Tick(StatusKind.Frozen); NoteLostAction(); Shoot(TurnMoment.Frozen, enemy); BurnEnemy(enemy); if (BreakIce(enemy, true)) Shoot(TurnMoment.Settled, enemy); return; }
            EnemyPatterns.BeforeAct(enemy, enemies); AimAtLife();
            var intent = enemy.Intent;
            var x = intent.Extras;
            Big lost = 0;
            var action = new EnemyAction { Index = enemies.IndexOf(enemy), MoveId = intent.Id };
            enemyLog.Add(action);
            var ritual = enemy.Statuses[StatusKind.Ritual];   // Rito it had before acting (not the turn it gains it)
            if (intent.Kind == IntentKind.Stun || Obeys(enemy)) action.Stunned = true; else BeforeActHorde(enemy, action);
            if (!action.Stunned) ActOut(enemy, intent, x, action, ref lost);
            enemy.Statuses.Tick(StatusKind.Weak); enemy.Statuses.Tick(StatusKind.Vulnerable); enemy.Statuses.Tick(StatusKind.Frozen);
            if (enemy.Definition.Ai == "seta" && enemy.Statuses[StatusKind.Fuse] > 1) enemy.Statuses.Tick(StatusKind.Fuse);
            var burns = enemy.Alive && enemy.Statuses[StatusKind.Fire] > 0; if (burns) Shoot(TurnMoment.Acted, enemy); BurnEnemy(enemy);
            if (!action.Stunned) AfterActFloor2(enemy, action, ritual);
            AfterActFloor3(enemy, action); AfterActFloor4(enemy, action); Shoot(burns ? TurnMoment.Settled : TurnMoment.Acted, enemy);
            if (BreakIce(enemy, true)) Shoot(TurnMoment.Settled, enemy);
            if (AfterActVariety(enemy, x, action)) Shoot(TurnMoment.Settled, enemy);   // its wick, the needle in its own heart: once its move is over
        }
        /// <summary>The Fuego an enemy carries takes its stacks in life when its turn ends (they stay).</summary>
        private void BurnEnemy(EnemyState enemy)
        {
            var fire = enemy.Statuses[StatusKind.Fire]; if (!enemy.Alive || fire <= 0) return;
            enemy.LoseHp(fire); Shoot(TurnMoment.Burned, enemy);
        }
        private void ActOut(EnemyState enemy, EnemyIntent intent, IntentExtras x, EnemyAction action, ref Big lost)
        {
            if (x.Any) BeforeHitsExpansion(enemy, x, action);
            if (intent.Kind == IntentKind.Attack && BurstRune(enemy)) return;   // Runa Trampa: it does not live to strike
            if (intent.Kind == IntentKind.Attack)
                for (var hit = 0; hit < Num.Max(1, intent.Hits) && !Defeat && enemy.Alive; hit++)
                {
                    var blockBefore = Block;
                    var l = EnemyHit(enemy, enemy.HitDamage(HeroStatuses), x.Pierce); lost += l; action.Hits.Add(l);
                    if (x.Pierce) action.Pierced = Saturate(action.Pierced + Num.Min(blockBefore, l));   // Perforante: what the block would have stopped
                    Shoot(TurnMoment.Blow, enemy, hit);
                }
            if (intent.Kind == IntentKind.Block) enemy.GainBlock(intent.Value);
            if (intent.Id == "" && intent.Kind == IntentKind.Debuff) if (!BlocksDebuff(StatusKind.Weak, 2, enemy)) { HeroStatuses.Add(StatusKind.Weak, 2); action.Debuffs.Add(new StatusAmount(StatusKind.Weak, 2)); }
            if (intent.Lifesteal) action.Healed += enemy.Heal((lost));
            enemy.GainBlock(intent.Block);
            foreach (var buff in intent.Buffs) enemy.Statuses.Add(buff.Kind, buff.Amount);
            foreach (var debuff in intent.Debuffs) if (!BlocksDebuff(debuff.Kind, debuff.Amount, enemy)) { HeroStatuses.Add(debuff.Kind, debuff.Amount); action.Debuffs.Add(debuff); }
            maker = action.Index; foreach (var spawn in intent.Cards) { SpawnStatusCards(spawn); action.Cards.Add(spawn); } maker = -1;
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
            if (intent.SelfDestruct) { enemy.Fall(); action.Exploded = true; }
            if (x.Flee) Flee(enemy, action);
            if (x.SplitInto != null) Split(enemy, x, action);
        }
        private Big EnemyHit(EnemyState enemy, Big damage, bool pierce = false)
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
            var lost = HitHero(damage, pierce); if (fullyBlocked && counterDamage > 0) enemy.Damage(counterDamage); if (fullyBlocked) { pendingDraws = Few(pendingDraws + (long)libero); Wake(When.Blocked, damage, enemy); }
            CloakBurns(enemy);
            return lost;
        }
        private Big HitHero(Big damage, bool pierce = false)
        {
            var absorbed = pierce ? 0 : Num.Min(Block, damage);   // Perforante ignores the block (and keeps it)
            var through = SoldierStops(damage - absorbed);
            var lost = TakeHit(Saturate(absorbed + GlassLoss(through)), absorbed);
            OnHpLost(lost, false); if (lost > 0) { hitLastEnemyTurn = true; painHit = lost; } Revive(); HurtLegend(lost); return lost;
        }
        private void PlanEnemy(EnemyState enemy)
        {
            if (enemy.Definition.Ai != "crypt") { enemy.Plan(HeroStatuses, enemies); return; }
            var roll = random.NextDouble();
            enemy.Intent = roll < .55 ? new EnemyIntent(IntentKind.Attack, random.Next(5, 16))
                : roll < .80 ? new EnemyIntent(IntentKind.Block, random.Next(4, 11))
                : new EnemyIntent(roll < .92 ? IntentKind.Buff : IntentKind.Debuff);
        }
        public bool ApplyElement(int index, ElementKind element, Big stacks)
        {
            stacks = Everything(stacks); var linked = index >= 0 && index < enemies.Count && enemies[index].LinkedTo != null ? enemies.IndexOf(enemies[index].LinkedTo) : -1;
            var reacted = ApplyElement(index, element, stacks, true);
            if (linked >= 0 && stacks > 0) ApplyElement(linked, element, (stacks + 1) / 2, true);   // Cadena Arcana: half for the other
            return reacted;
        }
        private bool ApplyElement(int index, ElementKind element, Big stacks, bool spread)
        {
            if (index < 0 || index >= enemies.Count || !enemies[index].Alive || stacks <= 0) return false;
            EffectVersion++; NoteElement(element, stacks);
            var enemy = enemies[index]; var incoming = (StatusKind)((int)StatusKind.Fire + (int)element);
            var previous = incoming;
            for (var i = 0; i < 4; i++) if (enemy.Statuses[(StatusKind)((int)StatusKind.Fire + i)] > 0) { previous = (StatusKind)((int)StatusKind.Fire + i); break; }
            if (previous == incoming) { enemy.Statuses.Add(incoming, stacks); return false; }
            var total = (stacks + enemy.Statuses[previous]); var heldBefore = enemy.Statuses[previous];
            for (var i = 0; i < 4; i++) enemy.Statuses.Remove((StatusKind)((int)StatusKind.Fire + i));
            var repeats = strongCatalyst > 0 ? 4 : catalyst > 0 ? 3 : 1; if (strongCatalyst > 0) strongCatalyst--; else if (catalyst > 0) catalyst--;
            if (!lensUsed && HasRelic("prismatic_lens")) { lensUsed = true; repeats = Few((long)repeats + RelicPower("prismatic_lens")); }
            if (++reactionsTurn == 2) repeats = Few((long)repeats + RelicPower("copper_still"));   // Alambique de Cobre
            for (var repeat = 0; repeat < repeats; repeat++) ResolveReaction(enemy, previous, incoming, total, spread);
            if (enemy.Alive && HasRelic("quintessence") && !ElementOf(enemy).HasValue) enemy.Statuses.Add(previous, heldBefore);   // Quintaesencia
            EchoElement(enemy, incoming);
            return true;
        }
        private void ResolveReaction(EnemyState enemy, StatusKind previous, StatusKind incoming, Big total, bool spread)
        {
            var index = enemies.IndexOf(enemy); var hpWas = Filming ? enemies.Select(e => e.Hp).ToArray() : null; var blockWas = Block; var nested = reactions.Count; var thrown = sideBlows.Count;
            var a = Num.Min((int)previous, (int)incoming); var b = Num.Max((int)previous, (int)incoming); var wheel = ReactionWheel(a, b); var was = SetForce(chains > 0 ? multi : BreakerContent.One);
            ReactionKind reaction; var strong = ((archmage ? total * archmageTimes : total) + total * RelicPower("quintessence")) * wheel * (4 + reactionGrowth) / 4;   // Archimago: three times as strong, on everybody
            if (a == (int)StatusKind.Fire && b == (int)StatusKind.Water) { reaction = ReactionKind.Steam; foreach (var other in enemies) if (other == enemy || archmage && other.Alive) { other.Damage(2 * strong + RelicPower("cauldron", 8) * wheel); other.Statuses.Add(StatusKind.Weak, RelicPower("cauldron", 2) * wheel); } }
            else if (a == (int)StatusKind.Fire && b == (int)StatusKind.Earth) { reaction = ReactionKind.Magma; foreach (var other in enemies) if (other == enemy || archmage && other.Alive) { other.ClearBlock(); other.Statuses.Add(StatusKind.Vulnerable, 2 * wheel); other.Damage(RelicPower("volcano_ember", 14) * wheel); } }
            else if (a == (int)StatusKind.Fire && b == (int)StatusKind.Air)
            {
                reaction = ReactionKind.Wildfire; enemy.Statuses.Add(StatusKind.Fire, strong);
                if (spread) for (var i = 0; i < enemies.Count; i++) if (i != index) ApplyElement(i, ElementKind.Fire, Saturate(strong + RelicPower("lava_stone", 5)), false);
            }
            else if (a == (int)StatusKind.Water && b == (int)StatusKind.Earth) { reaction = ReactionKind.Mud; AddBlock(3 * strong); }
            else if (a == (int)StatusKind.Water && b == (int)StatusKind.Air) { reaction = ReactionKind.Freeze; foreach (var other in enemies) if ((other == enemy || archmage && other.Alive) && other.Statuses[StatusKind.Frozen] == 0) Freeze(other, 1 + (other.Definition.Boss || other.Definition.Elite ? 0 : RelicPower("frost_crystal"))); }
            else { reaction = ReactionKind.Sandstorm; foreach (var other in enemies) if (other.Alive) { other.Statuses.Add(StatusKind.Weak, (1 + RelicPower("witch_broom", 2)) * wheel); other.Damage(RelicPower("witch_broom", 8) * wheel); } }
            SetForce(was); NoteReaction(reaction, previous, incoming, total);
            HitRandom(RelicPower("storm_orb", 12), "storm_orb");
            AddBlock(reactionBlock); pendingDraws = Few(pendingDraws + reactionDraw);
            reactions.Add(new ReactionEvent(enemy.Id, reaction, total, (ElementKind)((int)previous - (int)StatusKind.Fire), (ElementKind)((int)incoming - (int)StatusKind.Fire), strong, TookNow(hpWas, nested, thrown), Big.Positive(Block - blockWas))); EnemyPatterns.ReactToDeaths(enemies);
        }
        /// <summary>HP each enemy lost since <paramref name="was"/>, without what the reactions inside this one (an Incendio that spreads) and the relics it woke already took.</summary>
        private Big[] TookNow(Big[] was, int nested, int thrown)
        {
            if (was == null) return null;
            var lost = new Big[was.Length];
            for (var i = 0; i < was.Length; i++)
            {
                lost[i] = Big.Positive(was[i] - enemies[i].Hp);
                for (var k = thrown; k < sideBlows.Count; k++) if (sideBlows[k].EnemyId == enemies[i].Id) lost[i] = Big.Positive(lost[i] - sideBlows[k].Lost);
                for (var k = nested; k < reactions.Count; k++) if (reactions[k].Lost != null && i < reactions[k].Lost.Length) lost[i] = Big.Positive(lost[i] - reactions[k].Lost[i]);
            }
            return lost;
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
                var card = Making(StatusCard(spawn.Id), spawn.Pile == "hand" && hand.Count >= 10 ? "discard" : spawn.Pile);
                if (spawn.Id != "status_herida" && HasRelic("broken_chain")) { fading.Add(card); AddBlock(RelicPower("broken_chain", 12)); }   // Cadena Rota: enemy junk is ethereal, and it hardens her
                if (spawn.Pile == "draw") draw.Insert(random.Next(draw.Count + 1), card);
                else if (spawn.Pile == "hand" && hand.Count < 10) hand.Add(card);
                else discard.Add(card);
            }
        }
        private void OnDraw(CardDefinition card)
        {
            if (card.Id == "status_moho") Mana = Num.Max(0, Mana - 1);
            if (card.Id == ComboContent.Seal) { AddBlock(ComboContent.SealBlock); pendingDraws++; }   // Los Cinco Sellos: each one protects a little and leaves its place to another card
            if (card.Id == StrategyContent.Wound) NoteWoundDrawn(); if (card.Kind == CardKind.Status || card.Id.StartsWith("status_", StringComparison.Ordinal)) Wake(When.Junk);
            if (memorized.Count > 0 && memorized.Remove(card)) freeTurn.Add(card);
            if (card.Id != StrategyContent.BrokenSpell) return;
            var at = hand.LastIndexOf(card); if (at < 0) return;   // Hechizo Roto: another spell each time
            var spell = Rewrite(card); if (fleeting.Remove(card)) fleeting.Add(spell); Transformed(spell); ReplaceInHand(at, spell);
        }
        /// <summary>Dagas Ocultas that draw another card in their place, in one draw (Maestra de Dagas could throw them forever).</summary>
        private const int DaggersPerDraw = 10;
        private void DrawCards(int count)
        {
            var previousPending = pendingDraws; var thrown = 0;
            for (var i = 0; i < Num.Max(0, count) && hand.Count < 10; i++)
            {
                if (draw.Count == 0) { if (discard.Count == 0) break; draw.AddRange(discard); discard.Clear(); Shuffle(); pendingDraws += OnReshuffle(); }
                var index = draw.Count - 1; var card = draw[index]; draw.RemoveAt(index); NotePileEmpty();
                if (card.PlayOnDraw) { for (var cast = 0; cast < card.CastCount; cast++) DaggerHit(); CountDrawnDagger(); if (thrown++ < DaggersPerDraw) i--; }   // a Daga Oculta does not take the place of a card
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
