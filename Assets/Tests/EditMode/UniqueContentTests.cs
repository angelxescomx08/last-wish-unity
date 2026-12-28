using System.Collections.Generic;
using System.Linq;
using LastWish.Domain;
using LastWish.Presentation;
using NUnit.Framework;
namespace LastWish.Tests
{
    /// <summary>The cards and relics with one-of-a-kind effects (Domain UniqueContent): one test per piece, then what they share
    /// (previews, random play, saves, pools, texts).</summary>
    public sealed class UniqueContentTests
    {
        private static OwnedRelic Owned(string tag, ChromaKind chroma = ChromaKind.None) => new OwnedRelic(RunContent.Relics.Single(r => r.Tag == tag), chroma);
        private static CardDefinition Card(string id) => RunContent.Cards.Single(c => c.Id == id);
        private static CardDefinition Filler(string id = "filler", int cost = 0, int damage = 0, int block = 0) => new CardDefinition(id, "Carta", cost, damage, block);
        private static readonly OwnedRelic[] None = new OwnedRelic[0];
        private static EnemyIntent Hit(int damage, int hits = 1) => new EnemyIntent(IntentKind.Attack, damage, hits, "Golpe", "hit");
        private static void Plan(EnemyState enemy, EnemyIntent intent) => typeof(EnemyState).GetProperty("Intent").SetValue(enemy, intent);
        private static EnemyState Dummy(string id = "e", int hp = 1000, EnemyIntent intent = null, bool boss = false)
        {
            var enemy = new EnemyState(id, new EnemyDefinition("fixture", "Objetivo", "wraith", hp, boss), 1, hp);
            Plan(enemy, intent ?? new EnemyIntent(IntentKind.Block, 0)); return enemy;
        }
        /// <summary>A fight whose opening hand holds <paramref name="cards"/> in that order, over a pile of harmless cards.</summary>
        private static CombatState Fight(HeroKind hero, CardDefinition[] cards, OwnedRelic[] relics = null, int hp = -1, params EnemyState[] enemies)
        {
            var state = new CombatState(HeroDefinition.OriginalFor(hero), cards.Select(c => c.WithInnate()).Concat(Enumerable.Range(0, 12).Select(i => Filler())), 42, hp,
                enemies.Length > 0 ? enemies : new[] { Dummy() }, relics: relics ?? None);
            return state;
        }
        private static int IndexOf(CombatState state, string id) => state.Hand.ToList().FindIndex(c => c.Id == id);
        private static void Play(CombatState state, string id, int target = 0)
        { var at = IndexOf(state, id); Assert.That(at, Is.GreaterThanOrEqualTo(0), id + " in hand"); var r = state.Play(at, target); Assert.That(r.Success, Is.True, id + ": " + r.Message); }
        private static bool Told(CombatState state, string kind) => state.UniqueEvents.Any(e => e.Kind == kind);

        // ------------------------------------------------------------ La Guerrera
        [Test] public void ProvocarMakesTheEnemyAttack()
        {
            var foe = Dummy(intent: new EnemyIntent(IntentKind.Buff, 0, 1, "Avivar", "stoke", buffs: new[] { new StatusAmount(StatusKind.Strength, 3) }));
            var state = Fight(HeroKind.Warrior, new[] { Card("wr_provocar") }, null, -1, foe);
            Play(state, "wr_provocar");
            Assert.That(foe.Intent.Kind, Is.EqualTo(IntentKind.Attack)); Assert.That(state.Block, Is.EqualTo(12), "8 + 4 Destreza");
            state.EndTurn();
            Assert.That(foe.Statuses[StatusKind.Strength], Is.EqualTo(0), "it never stoked"); Assert.That(state.Hp, Is.EqualTo(100), "9 against 12 of block");
        }
        [Test] public void OjoPorOjoCopiesTheAnnouncedDamageHoweverLarge()
        {
            foreach (var (intent, expected) in new[] { (Hit(7, 3), 21), (Hit(60), 60), (new EnemyIntent(IntentKind.Block, 9), 5) })
            {
                var foe = Dummy(intent: intent); var state = Fight(HeroKind.Warrior, new[] { Card("wr_ojo_por_ojo") }, null, -1, foe);
                Play(state, "wr_ojo_por_ojo"); Assert.That(1000 - foe.Hp, Is.EqualTo(expected));
            }
            var plus = Fight(HeroKind.Warrior, new[] { Card("wr_ojo_por_ojo").Upgrade() }, null, -1, Dummy(intent: Hit(10)));
            Play(plus, "wr_ojo_por_ojo"); Assert.That(1000 - plus.EnemyHp, Is.EqualTo(16));
        }
        [Test] public void ArmaduraHechaAnicosTurnsBlockIntoShards()
        {
            var state = Fight(HeroKind.Warrior, new[] { Filler("wall", 0, 0, 14), Card("wr_armadura_hecha_anicos") });
            Play(state, "wall"); Assert.That(state.Block, Is.EqualTo(18));
            Play(state, "wr_armadura_hecha_anicos");
            Assert.That(state.Block, Is.EqualTo(0)); Assert.That(1000 - state.EnemyHp, Is.EqualTo(35), "18 of block and the 9 of the card: 5 shards of 7");
        }
        [Test] public void DueloLeavesTheOthersOut()
        {
            var a = Dummy("a", intent: Hit(10)); var b = Dummy("b", intent: Hit(10));
            var state = Fight(HeroKind.Warrior, new[] { Card("wr_duelo_a_muerte"), Filler("blow", 0, 10) }, null, -1, a, b);
            Play(state, "wr_duelo_a_muerte"); Play(state, "blow", 1);
            Assert.That(b.Hp, Is.EqualTo(1000), "the blow does nothing to the one left out");
            state.EndTurn(); Assert.That(state.Hp, Is.EqualTo(100), "10 of a against her block; b does not hit");
            Assert.That(a.Statuses[StatusKind.Duel], Is.EqualTo(0)); Assert.That(b.Sheltered, Is.False, "the duel lasts one turn");
        }
        [Test] public void DeudaDeSangreIsForgivenOnlyWithAKill()
        {
            var state = Fight(HeroKind.Warrior, new[] { Card("wr_deuda_de_sangre") });
            Play(state, "wr_deuda_de_sangre"); Assert.That(state.Mana, Is.EqualTo(5), "3 + 2: over the maximum");
            state.EndTurn(); Assert.That(state.Hp, Is.EqualTo(92)); Assert.That(state.TurnStartSelfLoss, Is.EqualTo(8)); Assert.That(state.HeroStatuses[StatusKind.Debt], Is.EqualTo(0));
            Plan(state.Target, new EnemyIntent(IntentKind.Block, 0)); state.EndTurn(); Assert.That(state.Hp, Is.EqualTo(92), "paid once");
            var killer = Fight(HeroKind.Warrior, new[] { Card("wr_deuda_de_sangre"), Filler("blow", 0, 10) }, null, -1, Dummy("weak", 5), Dummy("b"));
            Play(killer, "wr_deuda_de_sangre"); Play(killer, "blow"); killer.EndTurn();
            Assert.That(killer.Hp, Is.EqualTo(100)); Assert.That(Told(killer, "debt_paid"), Is.True);
        }
        [Test] public void ForjarSpendsAllTheManaOnTheBestAttackOfTheHand()
        {
            var state = Fight(HeroKind.Warrior, new[] { Card("wr_forjar_en_combate"), Filler("small", 0, 3), Filler("big", 0, 9) });
            Assert.That(state.CardCost(state.Hand[IndexOf(state, "wr_forjar_en_combate")]), Is.EqualTo(3), "X: all her mana");
            Play(state, "wr_forjar_en_combate");
            Assert.That(state.Mana, Is.EqualTo(0)); Assert.That(state.Hand.Single(c => c.Id == "big").Damage.Value, Is.EqualTo(new System.Numerics.BigInteger(9 + 3 * 15)));
            Assert.That(state.HandChanges.Count, Is.EqualTo(1)); Assert.That(state.CanPlay(IndexOf(state, "big")), Is.True);
            Play(state, "big"); Assert.That(1000 - state.EnemyHp, Is.EqualTo(58), "54 + 4 of Ataque");
            var broke = Fight(HeroKind.Warrior, new[] { Filler("cost", 3), Card("wr_forjar_en_combate") }); Play(broke, "cost");
            Assert.That(broke.CanPlay(IndexOf(broke, "wr_forjar_en_combate")), Is.False, "nothing to spend");
        }
        [Test] public void VerdugoImpacienteWakesTheSurvivor()
        {
            var foe = Dummy(intent: Hit(9)); var state = Fight(HeroKind.Warrior, new[] { Card("wr_verdugo_impaciente") }, null, -1, foe);
            Play(state, "wr_verdugo_impaciente");
            Assert.That(1000 - foe.Hp, Is.EqualTo(30 + 100), "26 + 4 of Ataque and a tenth of its life"); Assert.That(state.Hp, Is.EqualTo(91), "it hits back at once");
            Assert.That(state.LastPlay.Instant.Single().Hits.Single(), Is.EqualTo(9)); Assert.That(foe.Intent.Kind, Is.EqualTo(IntentKind.Stun)); state.EndTurn(); Assert.That(state.Hp, Is.EqualTo(91), "and it has nothing left for its turn"); Assert.That(foe.Intent.Kind, Is.Not.EqualTo(IntentKind.Stun));
            var dead = Fight(HeroKind.Warrior, new[] { Card("wr_verdugo_impaciente") }, null, -1, Dummy("w", 30, Hit(9)));
            Play(dead, "wr_verdugo_impaciente"); Assert.That(dead.Hp, Is.EqualTo(100)); Assert.That(dead.Victory, Is.True);
        }
        [Test] public void LeccionDeDolorSetsAFloorForTheFirstAttack()
        {
            var foe = Dummy(intent: Hit(42)); var state = Fight(HeroKind.Warrior, new[] { Card("wr_leccion_de_dolor"), Filler("jab", 0, 1), Filler("jab", 0, 1) }, null, -1, foe);
            Play(state, "wr_leccion_de_dolor"); state.EndTurn();
            Assert.That(state.LastPain, Is.EqualTo(30));
            for (var guard = 0; IndexOf(state, "jab") < 0 && guard < 8; guard++) { Plan(foe, new EnemyIntent(IntentKind.Block, 0)); state.EndTurn(); }
            var jab = state.Hand.First(c => c.Id == "jab"); Assert.That(state.CardBonuses(jab).damage + 1, Is.EqualTo(30), "the card says it");
            var hp = foe.Hp; Play(state, "jab"); Assert.That(hp - foe.Hp, Is.EqualTo(30));
        }
        [Test] public void EstandarteTakesTheBlowsWhileItStands()
        {
            var foe = Dummy(intent: Hit(15)); var state = Fight(HeroKind.Warrior, new[] { Card("wr_estandarte_clavado") }, null, -1, foe);
            Play(state, "wr_estandarte_clavado"); Assert.That(state.Strength, Is.EqualTo(2)); Assert.That(state.HeroStatuses[StatusKind.Standard], Is.EqualTo(20));
            Plan(foe, Hit(15)); state.EndTurn(); Assert.That(state.Hp, Is.EqualTo(100)); Assert.That(state.BannerHp, Is.EqualTo(5)); Assert.That(state.Strength, Is.EqualTo(2));
            Plan(foe, Hit(15)); state.EndTurn(); Assert.That(state.Hp, Is.EqualTo(100), "the whole blow goes to the banner"); Assert.That(state.BannerHp, Is.EqualTo(0));
            Assert.That(state.Strength, Is.EqualTo(0)); Assert.That(state.HeroStatuses[StatusKind.Strength], Is.EqualTo(0)); Assert.That(Told(state, "banner_fall"), Is.True);
            Plan(foe, Hit(15)); state.EndTurn(); Assert.That(state.Hp, Is.EqualTo(85));
        }
        [Test] public void SinArmaduraTurnsBlockIntoBlows()
        {
            var state = Fight(HeroKind.Warrior, new[] { Filler("wall", 0, 0, 10), Filler("wall", 0, 0, 10), Card("wr_sin_armadura") }, new[] { Owned("combat_amulet") });
            Play(state, "wall"); Play(state, "wr_sin_armadura"); Assert.That(state.Block, Is.EqualTo(14), "what she had stays");
            var hp = state.EnemyHp; Play(state, "wall"); Assert.That(state.Block, Is.EqualTo(14)); Assert.That(hp - state.EnemyHp, Is.EqualTo(28 + 6), "twice the block, and the healing she had no room for is another blow");
            var hurt = Fight(HeroKind.Warrior, new[] { Filler("wall", 0, 0, 10), Card("wr_sin_armadura") }, null, 50, Dummy("a"), Dummy("b")); Play(hurt, "wr_sin_armadura"); Play(hurt, "wall"); Assert.That(hurt.Enemies.Select(e => 1000 - e.Hp), Is.EqualTo(new Big[] { 28, 28 }), "everybody"); Assert.That(hurt.Hp, Is.EqualTo(53), "and a quarter of it heals her");
        }

        // ------------------------------------------------------------ El Mago
        [Test] public void CometaFallsTwoTurnsLater()
        {
            var foe = Dummy(); var state = Fight(HeroKind.Mage, new[] { Card("mg_cometa_lejano") }, null, -1, foe);
            Play(state, "mg_cometa_lejano"); Assert.That(foe.Hp, Is.EqualTo(1000)); Assert.That(foe.Statuses[StatusKind.Comet], Is.EqualTo(2));
            state.EndTurn(); Assert.That(foe.Hp, Is.EqualTo(1000)); Assert.That(foe.Statuses[StatusKind.Comet], Is.EqualTo(1));
            state.EndTurn(); Assert.That(foe.Hp, Is.EqualTo(972)); Assert.That(foe.Statuses[StatusKind.Comet], Is.EqualTo(0));
            Assert.That(state.UniqueEvents.Single(e => e.Kind == "comet").TurnStart, Is.True);
        }
        [Test] public void RunaTrampaBurstsBeforeTheBlow()
        {
            var foe = Dummy(hp: 14, intent: Hit(9)); var other = Dummy("o"); var state = Fight(HeroKind.Mage, new[] { Card("mg_runa_trampa") }, null, -1, foe, other);
            Play(state, "mg_runa_trampa"); state.EndTurn();
            Assert.That(foe.Alive, Is.False); Assert.That(state.Hp, Is.EqualTo(75), "it died before striking");
            var calm = Dummy(); var waits = Fight(HeroKind.Mage, new[] { Card("mg_runa_trampa") }, null, -1, calm);
            Play(waits, "mg_runa_trampa"); waits.EndTurn(); Assert.That(calm.Statuses[StatusKind.Rune], Is.EqualTo(18), "it waits for an attack");
        }
        [Test] public void EnvolverseEnLlamasBurnsTheFirstOneOrHer()
        {
            var a = Dummy("a", intent: Hit(2)); var b = Dummy("b", intent: Hit(2)); var state = Fight(HeroKind.Mage, new[] { Card("mg_envolverse_en_llamas") }, null, -1, a, b);
            Play(state, "mg_envolverse_en_llamas"); state.EndTurn();
            Assert.That(a.Hp, Is.EqualTo(991)); Assert.That(b.Hp, Is.EqualTo(1000)); Assert.That(state.Hp, Is.EqualTo(75));
            var alone = Fight(HeroKind.Mage, new[] { Card("mg_envolverse_en_llamas") }); Play(alone, "mg_envolverse_en_llamas"); alone.EndTurn();
            Assert.That(alone.Hp, Is.EqualTo(72)); Assert.That(alone.HeroStatuses[StatusKind.Fire], Is.EqualTo(0));
        }
        [Test] public void CadenaArcanaSharesHalfOfEverything()
        {
            var a = Dummy("a"); var b = Dummy("b"); var fire = new CardDefinition("spark", "Chispa", 0, 0, 0, effects: new[] { new EffectLayer(EffectCondition.Always, 0, element: ElementKind.Fire, stacks: 4) }, kind: CardKind.Skill);
            var state = Fight(HeroKind.Mage, new[] { Card("mg_cadena_arcana"), Filler("blow", 0, 12), fire }, null, -1, a, b);
            Play(state, "mg_cadena_arcana"); Play(state, "blow"); Assert.That(a.Hp, Is.EqualTo(980), "12 + 8"); Assert.That(b.Hp, Is.EqualTo(990));
            Play(state, "spark"); Assert.That(a.Statuses[StatusKind.Fire], Is.EqualTo(4)); Assert.That(b.Statuses[StatusKind.Fire], Is.EqualTo(2));
            state.EndTurn(); Assert.That(a.Statuses[StatusKind.Linked] + b.Statuses[StatusKind.Linked], Is.EqualTo(0));
            var single = Fight(HeroKind.Mage, new[] { Card("mg_cadena_arcana") }); Play(single, "mg_cadena_arcana"); Assert.That(1000 - single.EnemyHp, Is.EqualTo(12));
        }
        [Test] public void BolsilloDimensionalKeepsTheHandForTheNextTurn()
        {
            var keep = Filler("keep", 1, 5); var state = Fight(HeroKind.Mage, new[] { Card("mg_bolsillo_dimensional"), keep, keep, keep, keep });
            Play(state, "mg_bolsillo_dimensional"); Assert.That(state.Hand.Count, Is.EqualTo(1), "the card it draws afterwards"); Assert.That(state.PocketCount, Is.EqualTo(4));
            state.EndTurn(); Assert.That(state.Hand.Count(c => c.Id == "keep"), Is.EqualTo(4)); Assert.That(state.Hand.Count, Is.EqualTo(9), "besides the 5 of the turn"); Assert.That(state.PocketCount, Is.EqualTo(0));
        }
        [Test] public void DesbordarSpendsManaInElementsThatReact()
        {
            var a = Dummy("a"); var b = Dummy("b"); var state = Fight(HeroKind.Mage, new[] { Card("mg_desbordar") }, new[] { Owned("combat_amulet") }, -1, a, b);   // 3 + 1: one mana per element
            Play(state, "mg_desbordar"); Assert.That(state.Mana, Is.EqualTo(0));
            Assert.That(state.Reactions.Count, Is.EqualTo(4), "Fuego+Agua and Tierra+Aire on each enemy");
            Assert.That(1000 - a.Hp, Is.EqualTo(33), "4 × 7, Vapor 2 × 2 and 1 for the Tierra it held"); Assert.That(a.Statuses[StatusKind.Weak], Is.EqualTo(2), "two sandstorms");
        }
        [Test] public void FamiliarRepeatsTheLastElement()
        {
            var fire = new CardDefinition("splash", "Gota", 0, 0, 0, effects: new[] { new EffectLayer(EffectCondition.Always, 0, element: ElementKind.Water, stacks: 2) }, kind: CardKind.Skill);
            var state = Fight(HeroKind.Mage, new[] { Card("mg_familiar_de_ceniza"), fire });
            Play(state, "mg_familiar_de_ceniza"); state.EndTurn(); Assert.That(Told(state, "familiar"), Is.False, "no element used yet");
            for (var guard = 0; IndexOf(state, "splash") < 0 && guard < 8; guard++) state.EndTurn();
            Play(state, "splash"); state.EndTurn(); Assert.That(state.Target.Statuses[StatusKind.Water], Is.EqualTo(4));
        }
        [Test] public void IntercambioAstralSwapsPercentagesButNotWithBosses()
        {
            var foe = Dummy(hp: 200); var state = Fight(HeroKind.Mage, new[] { Card("mg_intercambio_astral") }, null, 15, foe);
            Play(state, "mg_intercambio_astral"); Assert.That(state.Hp, Is.EqualTo(75)); Assert.That(foe.Hp, Is.EqualTo(40)); Assert.That(state.ExhaustedCount, Is.EqualTo(1));
            var boss = Fight(HeroKind.Mage, new[] { Card("mg_intercambio_astral") }, null, 15, Dummy(boss: true));
            Assert.That(boss.CanPlay(IndexOf(boss, "mg_intercambio_astral")), Is.False); Assert.That(boss.PlayBlock(Card("mg_intercambio_astral")), Does.Contain("jefes"));
            var mixed = Fight(HeroKind.Mage, new[] { Card("mg_intercambio_astral") }, null, 15, Dummy("boss", boss: true), Dummy("small"));
            Assert.That(mixed.Play(IndexOf(mixed, "mg_intercambio_astral"), 0).Success, Is.False); Assert.That(mixed.Hand.Any(c => c.Id == "mg_intercambio_astral"), Is.True, "the card is not wasted");
        }
        [Test] public void VolverAtrasReturnsToTheLifeOfTwoTurnsAgo()
        {
            var foe = Dummy(intent: Hit(10)); var state = Fight(HeroKind.Mage, new[] { Card("mg_volver_atras") }, new[] { Owned("upside_candle") }, 50, foe);
            state.EndTurn(); Plan(foe, Hit(10)); state.EndTurn(); Plan(foe, Hit(10)); state.EndTurn(); Assert.That(state.Hp, Is.EqualTo(20)); Assert.That(state.Turn, Is.EqualTo(4));
            Play(state, "mg_volver_atras"); Assert.That(state.Hp, Is.EqualTo(40), "what she had when turn 2 began"); Assert.That(state.ExhaustedCount, Is.EqualTo(1));
        }
        [Test] public void LibroDeMonstruosTeachesTheMove()
        {
            var foe = Dummy(intent: new EnemyIntent(IntentKind.Attack, 6, 2, "Mordida Pútrida", "bite", debuffs: new[] { new StatusAmount(StatusKind.Poison, 3) }));
            var state = Fight(HeroKind.Mage, new[] { Card("mg_libro_de_monstruos") }, null, -1, foe);
            Play(state, "mg_libro_de_monstruos");
            var learned = state.Hand.Single(c => c.Id.StartsWith(UniqueContent.LearnedPrefix));
            Assert.That(learned.Name, Is.EqualTo("Mordida Pútrida")); Assert.That(learned.Cost, Is.EqualTo(0)); Assert.That(learned.IsAttack, Is.True); Assert.That(learned.Effects[0].Text, Is.EqualTo("aplica 3 de Veneno"));
            Play(state, learned.Id); Assert.That(1000 - foe.Hp, Is.EqualTo(20), "12 + 8 of Ataque"); Assert.That(foe.Statuses[StatusKind.Poison], Is.EqualTo(3));
            var big = Fight(HeroKind.Mage, new[] { Card("mg_libro_de_monstruos") }, null, -1, Dummy(intent: Hit(90))); Play(big, "mg_libro_de_monstruos");
            Assert.That(big.Hand.Single(c => c.Id.StartsWith(UniqueContent.LearnedPrefix)).Damage.Value, Is.EqualTo(90), "the whole blow, however large");
            var summon = Fight(HeroKind.Mage, new[] { Card("mg_libro_de_monstruos") }, null, -1, Dummy(intent: new EnemyIntent(IntentKind.Summon, name: "Llamada"))); Play(summon, "mg_libro_de_monstruos");
            Assert.That(summon.Hand.Single(c => c.Id.StartsWith(UniqueContent.LearnedPrefix)).Block, Is.EqualTo(10));
        }

        // ------------------------------------------------------------ La Pícara
        [Test] public void ManoIzquierdaCountsTheCardsOnItsLeft()
        {
            var state = Fight(HeroKind.Rogue, new[] { Card("r_mano_izquierda") }); var at = IndexOf(state, "r_mano_izquierda");
            Assert.That(state.CardBonuses(state.Hand[at]).damage, Is.EqualTo(6 + 3 * at)); Play(state, "r_mano_izquierda"); Assert.That(1000 - state.EnemyHp, Is.EqualTo(9 + 3 * at));
        }
        [Test] public void CartaTrampaOnlySpringsWhenAnEffectDiscardsIt()
        {
            var state = Fight(HeroKind.Rogue, new[] { Card(UniqueContent.Trap) }); Assert.That(state.CanPlay(IndexOf(state, UniqueContent.Trap)), Is.False);
            state.EndTurn(); Assert.That(state.EnemyHp, Is.EqualTo(1000), "the end of the turn does not count");
            var only = Fight(HeroKind.Rogue, new[] { Card(UniqueContent.Trap) }); while (only.Hand.Count > 0) only.DiscardRandom();
            Assert.That(1000 - only.EnemyHp, Is.EqualTo(12)); Assert.That(Told(only, "trap"), Is.True);
        }
        [Test] public void CambiazoSwapsTheBlocks()
        {
            var foe = Dummy(); foe.GainBlock(25); var state = Fight(HeroKind.Rogue, new[] { Filler("wall", 0, 0, 3), Card("r_cambiazo") }, null, -1, foe);
            Play(state, "wall"); Play(state, "r_cambiazo"); Assert.That(state.Block, Is.EqualTo(25)); Assert.That(foe.Block, Is.EqualTo(6));
        }
        [Test] public void FarolPlaysAnAttackAndDiscardsTheRest()
        {
            var hero = HeroDefinition.OriginalFor(HeroKind.Rogue);
            var hits = new CombatState(hero, new[] { Card("r_farol").WithInnate() }.Concat(Enumerable.Range(0, 9).Select(i => Filler("blow", 3, 10))), 42, -1, new[] { Dummy() }, relics: None);
            Play(hits, "r_farol"); Assert.That(1000 - hits.EnemyHp, Is.EqualTo(16), "10 + 6, free"); Assert.That(hits.Mana, Is.EqualTo(3)); Assert.That(hits.CardsPlayedThisTurn, Is.EqualTo(2));
            var miss = new CombatState(hero, new[] { Card("r_farol").WithInnate() }.Concat(Enumerable.Range(0, 9).Select(i => Card("e_tregua"))), 42, -1, new[] { Dummy() }, relics: None);
            var hand = miss.Hand.Count; Play(miss, "r_farol"); Assert.That(miss.Hand.Count, Is.EqualTo(hand - 1)); Assert.That(miss.DiscardCount, Is.EqualTo(2)); Assert.That(Told(miss, "bluff_miss"), Is.True);
            var trap = new CombatState(hero, new[] { Card("r_farol").WithInnate() }.Concat(Enumerable.Range(0, 9).Select(i => Card(UniqueContent.Trap))), 42, -1, new[] { Dummy() }, relics: None);
            Play(trap, "r_farol"); Assert.That(1000 - trap.EnemyHp, Is.EqualTo(12), "a trap revealed is a trap discarded");
        }
        [Test] public void ManosLargasTakesUpToFourStrength()
        {
            var foe = Dummy(); foe.Statuses.Add(StatusKind.Strength, 8); var state = Fight(HeroKind.Rogue, new[] { Card("r_manos_largas") }, null, -1, foe);
            Play(state, "r_manos_largas"); Assert.That(foe.Statuses[StatusKind.Strength], Is.EqualTo(2)); Assert.That(state.Strength, Is.EqualTo(6));
        }
        [Test] public void HacerseLaMuertaStopsTheBlowsThenHerAttacks()
        {
            var foe = Dummy(intent: Hit(20)); var state = Fight(HeroKind.Rogue, new[] { Card("r_hacerse_la_muerta") }.Concat(Enumerable.Range(0, 1).Select(i => Filler("blow", 0, 5))).ToArray(), new[] { Owned("upside_candle") }, -1, foe);
            Play(state, "r_hacerse_la_muerta"); state.EndTurn(); Assert.That(state.Hp, Is.EqualTo(80));
            Assert.That(state.CanPlay(IndexOf(state, "blow")), Is.False); Assert.That(state.CanPlay(IndexOf(state, "filler")), Is.True);
            Plan(foe, Hit(20)); state.EndTurn(); Assert.That(state.Hp, Is.EqualTo(60)); Assert.That(state.CanPlay(IndexOf(state, "blow")), Is.True);
        }
        [Test] public void DesvalijarAddsAGoodCardToTheReward()
        {
            var state = Fight(HeroKind.Rogue, new[] { Card("r_desvalijar") }, null, -1, Dummy(hp: 10)); Play(state, "r_desvalijar"); Assert.That(state.LootBonus, Is.EqualTo(1));
            var run = new RunState(HeroKind.Rogue, 7, EnemyRoster.Expanded); var plain = run.PickRewardCards("x"); var rich = run.PickRewardCards("x", loot: 1);
            Assert.That(rich.Count, Is.EqualTo(plain.Count + 1)); Assert.That(rich[3].Card.Rarity, Is.GreaterThanOrEqualTo(3)); Assert.That(rich.Select(c => c.Card.Id).Distinct().Count(), Is.EqualTo(rich.Count));
            Assert.That(run.PickRewardCards("x", loot: 9).Count, Is.EqualTo(plain.Count + RunState.MaxLoot));
        }
        [Test] public void NumeroTreceStrikesOnTheThirteenthCard()
        {
            var state = Fight(HeroKind.Rogue, new[] { Card("r_numero_trece") }, null, -1, Dummy("a"), Dummy("b")); Play(state, "r_numero_trece");
            while (state.CardsPlayedCombat < 12) { if (IndexOf(state, "filler") < 0) state.EndTurn(); else Play(state, "filler"); }
            Assert.That(state.EnemyHp, Is.EqualTo(1000)); if (IndexOf(state, "filler") < 0) state.EndTurn(); Play(state, "filler");
            Assert.That(state.Enemies.All(e => e.Hp == 968), Is.True);
        }
        [Test] public void HuellaFantasmaRepeatsTheLastCard()
        {
            var state = Fight(HeroKind.Rogue, new[] { Card("r_huella_fantasma"), Filler("blow", 0, 10), Card("e_tregua") }); Play(state, "r_huella_fantasma"); Play(state, "blow");
            Assert.That(state.GhostCard.Id, Is.EqualTo("blow")); var hp = state.EnemyHp;
            state.EndTurn(); Assert.That(hp - state.EnemyHp, Is.EqualTo(16)); Assert.That(state.CardsPlayedThisTurn, Is.EqualTo(1)); hp = state.EnemyHp;
            state.EndTurn(); Assert.That(state.EnemyHp, Is.EqualTo(hp), "nothing was played, nothing repeats");
            var stolen = Fight(HeroKind.Rogue, new[] { Card("r_huella_fantasma"), Card("e_tregua") }); Play(stolen, "r_huella_fantasma"); Play(stolen, "e_tregua"); Assert.That(stolen.GhostCard, Is.Null, "never a card with Agotar");
        }
        [Test] public void IdentidadFalsaLendsCardsOfAnotherClass()
        {
            var state = Fight(HeroKind.Rogue, new[] { Card("r_identidad_falsa"), Filler("own", 1), Filler("own", 1) }); var before = state.Hand.Count - 1; Play(state, "r_identidad_falsa");
            Assert.That(state.Hand.Count, Is.EqualTo(before)); var lentClass = state.Hand.Select(c => c.ClassId).Distinct().Single(); Assert.That(lentClass, Is.EqualTo("warrior").Or.EqualTo("mage"));
            foreach (var c in state.Hand) { Assert.That(state.IsBorrowed(c), Is.True); if (!UniqueContent.SpendsAllMana(c)) Assert.That(state.CardCost(c), Is.EqualTo(0), "free this turn"); }
            Assert.That(state.DiscardPile.Count(c => c.Id == "own"), Is.EqualTo(2), "hers go to the discard");
            state.EndTurn(); Assert.That(state.ExhaustedCount, Is.EqualTo(before), "the lent ones leave the fight"); Assert.That(state.Hand.Concat(state.DrawPile).Concat(state.DiscardPile).All(c => c.ClassId != lentClass), Is.True);
        }

        // ------------------------------------------------------------ Neutrales
        [Test] public void UltimoCartuchoNeedsAnEmptyHand()
        {
            var state = Fight(HeroKind.Warrior, new[] { Card(UniqueContent.LastRound) }); Assert.That(state.CanPlay(IndexOf(state, UniqueContent.LastRound)), Is.False);
            while (state.Hand.Count > 1) Play(state, "filler"); Play(state, UniqueContent.LastRound); Assert.That(1000 - state.EnemyHp, Is.EqualTo(22));
        }
        [Test] public void TalismanCosidoHelpsFromTheHand()
        {
            var state = Fight(HeroKind.Warrior, new[] { Card(UniqueContent.Charm), Filler("blow", 0, 5) }); Assert.That(state.CanPlay(IndexOf(state, UniqueContent.Charm)), Is.False);
            Assert.That(state.PreviewDamage(state.Hand.Single(c => c.Id == "blow")), Is.EqualTo(12)); Play(state, "blow"); Assert.That(1000 - state.EnemyHp, Is.EqualTo(12), "5 + 4 + 3");
        }
        [Test] public void SemillaDormidaBloomsAfterFiveFights()
        {
            var run = new RunState(HeroKind.Mage, 11, EnemyRoster.Expanded); run.AddCard(Card(UniqueContent.Seed).Upgrade().WithChroma(ChromaKind.Golden));
            for (var i = 1; i <= 4; i++) { run.AfterCombat(Fight(HeroKind.Mage, new CardDefinition[0])); Assert.That(run.Deck.Single(c => c.Id == UniqueContent.Seed).Growth, Is.EqualTo(i)); Assert.That(run.LastBloom, Is.Null); run = RunState.FromSave(run.CreateSave()); }
            run.AfterCombat(Fight(HeroKind.Mage, new CardDefinition[0]));
            Assert.That(run.Deck.Any(c => c.Id == UniqueContent.Seed), Is.False); Assert.That(run.LastBloom.Rarity, Is.EqualTo(5)); Assert.That(run.LastBloom.ClassId, Is.EqualTo("mage"));
            Assert.That(run.LastBloom.Upgraded, Is.True); Assert.That(run.LastBloom.Chroma, Is.EqualTo(ChromaKind.Golden)); Assert.That(run.Deck.Contains(run.LastBloom), Is.True);
        }
        [Test] public void GolpeJustoRefillsOnlyWithTheExactBlow()
        {
            foreach (var (hp, mana) in new[] { (18, 3), (17, 2) })
            { var state = Fight(HeroKind.Warrior, new[] { Card("a_golpe_justo") }, null, -1, Dummy("a", hp), Dummy("b")); Play(state, "a_golpe_justo"); Assert.That(state.Enemies[0].Alive, Is.False); Assert.That(state.Mana, Is.EqualTo(mana), hp + " HP"); }
        }
        [Test] public void DadoDelDestinoDoesWhatItsNumberSays()
        {
            var seen = new HashSet<int>();
            for (var seed = 0; seed < 200 && seen.Count < 6; seed++)
            {
                var state = new CombatState(HeroDefinition.OriginalFor(HeroKind.Warrior), new[] { Card("m_dado_del_destino").WithInnate() }.Concat(Enumerable.Range(0, 12).Select(i => Filler())), seed, -1, new[] { Dummy() }, relics: None);
                var hand = state.Hand.Count - 1; Play(state, "m_dado_del_destino"); var roll = state.UniqueEvents.Single(e => e.Kind == "die").Amount.Count(); seen.Add(roll);
                Assert.That(state.Hp, Is.EqualTo(roll == 1 ? 94 : 100)); Assert.That(state.Block, Is.EqualTo(roll == 3 || roll == 6 ? 8 : 0)); Assert.That(state.Mana, Is.EqualTo(roll >= 5 ? 4 : 3));
                Assert.That(state.Hand.Count, Is.EqualTo(hand + (roll == 2 ? -1 : roll == 4 || roll == 6 ? 1 : 0)));
            }
            Assert.That(seen.Count, Is.EqualTo(6));
        }
        [Test] public void TreguaStopsEverybody()
        {
            var foe = Dummy(intent: Hit(30)); foe.Statuses.Add(StatusKind.Poison, 5); var state = Fight(HeroKind.Warrior, new[] { Card("e_tregua"), Filler("blow", 0, 10) }, null, -1, foe);
            Play(state, "e_tregua"); Play(state, "blow"); Assert.That(foe.Hp, Is.EqualTo(1000)); state.EndTurn(); Assert.That(state.Hp, Is.EqualTo(100)); Assert.That(foe.Hp, Is.EqualTo(995), "poison still works");
            Assert.That(foe.Sheltered, Is.False); Assert.That(state.HeroStatuses[StatusKind.Truce], Is.EqualTo(0)); Assert.That(state.ExhaustedCount, Is.EqualTo(1));
        }
        [Test] public void ComodinIsAlwaysTheLastCardPlayed()
        {
            var state = Fight(HeroKind.Warrior, new[] { Card(UniqueContent.Joker), Filler("blow", 1, 10), Filler("wall", 0, 0, 5) }); Assert.That(state.CanPlay(IndexOf(state, UniqueContent.Joker)), Is.False, "nothing to copy yet");
            Play(state, "wall"); Assert.That(state.Hand.Count(c => c.Id == "wall"), Is.EqualTo(1)); Assert.That(state.JokerBehind(state.Hand.Single(c => c.Id == "wall")).Id, Is.EqualTo(UniqueContent.Joker));
            Play(state, "blow"); Assert.That(state.Hand.Any(c => c.Id == "wall"), Is.False); var hp = state.EnemyHp; Play(state, "blow"); Assert.That(hp - state.EnemyHp, Is.EqualTo(14)); Assert.That(state.Mana, Is.EqualTo(1), "it costs the same");
            Assert.That(state.DiscardPile.Count(c => c.Id == UniqueContent.Joker), Is.EqualTo(1), "it goes back to being a Comodín"); Assert.That(state.DiscardPile.Count(c => c.Id == "blow"), Is.EqualTo(1));
            var plus = Fight(HeroKind.Warrior, new[] { Card(UniqueContent.Joker).Upgrade(), Filler("blow", 0, 10) }); Play(plus, "blow"); Assert.That(plus.Hand.Single(c => c.Id == "blow").Upgraded, Is.True);
        }
        [Test] public void HerenciaMalditaLeavesAWoundInTheRun()
        {
            var state = Fight(HeroKind.Warrior, new[] { Card("m_herencia_maldita") }); var hand = state.Hand.Count; Play(state, "m_herencia_maldita");
            Assert.That(state.Mana, Is.EqualTo(5)); Assert.That(state.Hand.Count, Is.EqualTo(hand)); Assert.That(state.DiscardPile.Any(c => c.Id == "status_herida"), Is.True);
            var run = new RunState(HeroKind.Warrior, 3, EnemyRoster.Expanded); var size = run.Deck.Count; run.AfterCombat(state); Assert.That(run.Deck.Count, Is.EqualTo(size + 1));
            var wound = run.Deck.Last(); Assert.That(wound.Id, Is.EqualTo("status_herida")); Assert.That(RunState.CanUpgrade(wound), Is.False); Assert.That(RunState.FromSave(run.CreateSave()).Deck.Last().Id, Is.EqualTo("status_herida"));
        }
        [Test] public void CartaDeDespedidaLeavesTheLastCard()
        {
            var state = Fight(HeroKind.Warrior, new[] { Card(UniqueContent.FarewellCard), Card("a_golpe_justo") }); Assert.That(state.FarewellGift, Is.Null);
            Play(state, "a_golpe_justo"); Play(state, UniqueContent.FarewellCard); Assert.That(state.FarewellGift.Id, Is.EqualTo("a_golpe_justo"));
            var golden = Card("a_golpe_justo").Upgrade().WithChroma(ChromaKind.Golden); var back = Farewell.Read(Farewell.Write(golden));
            Assert.That(back.Id, Is.EqualTo(golden.Id)); Assert.That(back.Upgraded, Is.True); Assert.That(back.Chroma, Is.EqualTo(ChromaKind.Golden)); Assert.That(back.Damage.Value, Is.EqualTo(golden.Damage.Value));
            var fused = CardFusion.Fuse(Card("a_golpe_justo"), Card("e_agilidad")); Assert.That(Farewell.Read(Farewell.Write(fused)).Id, Is.EqualTo(fused.Id)); Assert.That(Farewell.Read(Farewell.Write(RunContent.StarterDeck(HeroKind.Mage)[0])).Id, Is.EqualTo("proyectil_base"));
            Assert.That(Farewell.Read("{\"cards\": [\"inventada\"], \"chroma\": 0}"), Is.Null);
        }
        [Test] public void TurnoRobadoGivesATurnNobodyElsePlays()
        {
            var foe = Dummy(intent: Hit(10)); var state = Fight(HeroKind.Mage, new[] { Card("m_turno_robado"), Filler("wall", 0, 0, 5) }, null, -1, foe);
            Play(state, "wall"); Play(state, "m_turno_robado"); state.EndTurn();
            Assert.That(state.Turn, Is.EqualTo(2)); Assert.That(state.Hp, Is.EqualTo(75)); Assert.That(state.EnemyLog.Count, Is.EqualTo(0)); Assert.That(state.Block, Is.EqualTo(6), "nobody acted: the block stays"); Assert.That(state.Mana, Is.EqualTo(3));
            Plan(foe, Hit(10)); state.EndTurn(); Assert.That(state.EnemyLog.Count, Is.EqualTo(1), "and the enemies ask for nothing back"); Assert.That(state.Hp, Is.EqualTo(71));
        }

        // ------------------------------------------------------------ reliquias
        [Test] public void MapaRasgadoSkipsOneRoomPerFloor()
        {
            var run = new RunState(HeroKind.Warrior, 5, EnemyRoster.Expanded); var first = run.Map.AvailableNodes().Single(); Assert.That(run.SkipRoom(first.Id), Is.False, "without the relic");
            run.AcquireRelic("torn_map"); Assert.That(run.SkipRoom(first.Id), Is.True); Assert.That(first.Visited, Is.True); Assert.That(run.Map.AvailableNodes().Any(), Is.True); Assert.That(run.CurrentRoomId, Is.EqualTo(first.Id));
            run = RunState.FromSave(run.CreateSave()); Assert.That(run.CanSkipRooms, Is.False); run.AdvanceFloor(); Assert.That(run.CanSkipRooms, Is.True);
            Assert.That(run.CanSkip(run.Map.Find(run.Map.BossId)), Is.False);
        }
        [Test] public void MunecoDeTrapoReturnsTheFirstDebuff()
        {
            var foe = Dummy(intent: new EnemyIntent(IntentKind.Debuff, name: "Lamento", id: "wail", debuffs: new[] { new StatusAmount(StatusKind.Weak, 2), new StatusAmount(StatusKind.Frail, 3) }));
            var state = Fight(HeroKind.Warrior, new CardDefinition[0], new[] { Owned("rag_doll") }, -1, foe); state.EndTurn();
            Assert.That(state.HeroStatuses[StatusKind.Weak], Is.EqualTo(0)); Assert.That(state.HeroStatuses[StatusKind.Frail], Is.GreaterThan(0)); Assert.That(foe.Statuses[StatusKind.Weak], Is.GreaterThan(0)); Assert.That(Told(state, "rag_doll"), Is.True);
        }
        [Test] public void BarajaDeOtroChangesOneCardForTheFight()
        {
            var state = Fight(HeroKind.Warrior, new CardDefinition[0], new[] { Owned("foreign_deck") }); var all = state.Hand.Concat(state.DrawPile).ToList();
            Assert.That(all.Count, Is.EqualTo(12)); Assert.That(all.Count(c => c.ClassId == "warrior"), Is.EqualTo(1)); Assert.That(Told(state, "foreign_deck"), Is.True);
        }
        [Test] public void JaulaVaciaBringsTheFirstFallen()
        {
            var run = new RunState(HeroKind.Warrior, 5, EnemyRoster.Expanded); run.AcquireRelic("empty_cage");
            var victim = EnemyCatalog.Create("espectro", 1, "x"); victim.LoseHp(victim.Hp - 1); var fight = Fight(HeroKind.Warrior, new[] { Filler("blow", 0, 5) }, null, -1, victim); Play(fight, "blow");
            Assert.That(fight.FirstFallen.Ai, Is.EqualTo("espectro")); run.AfterCombat(fight); Assert.That(run.CagedAi, Is.EqualTo("espectro")); run = RunState.FromSave(run.CreateSave());
            var foe = Dummy(); var next = run.CreateCombat(new[] { foe }); Assert.That(next.Ally.Definition.Ai, Is.EqualTo("espectro")); next.EndTurn(); Assert.That(1000 - foe.Hp, Is.EqualTo(9), "6 + 3 per floor");
            run.AfterCombat(next); Assert.That(run.CagedAi, Is.EqualTo("")); run.AfterCombat(fight); Assert.That(run.CagedAi, Is.EqualTo(""), "one per floor"); run.AdvanceFloor(); run.AfterCombat(fight); Assert.That(run.CagedAi, Is.EqualTo("espectro"));
        }
        [Test] public void TermometroLocoDoublesTheElementOfTheTurn()
        {
            CardDefinition Of(ElementKind e) => new CardDefinition("el" + (int)e, "E", 0, 0, 0, effects: new[] { new EffectLayer(EffectCondition.Always, 0, element: e, stacks: 2) }, kind: CardKind.Skill);
            var a = Dummy("a"); var b = Dummy("b"); var state = Fight(HeroKind.Mage, new[] { Of(ElementKind.Fire), Of(ElementKind.Air) }, new[] { Owned("mad_thermometer") }, -1, a, b);
            Assert.That(state.ChargedElement, Is.EqualTo(ElementKind.Fire)); Play(state, "el0", 0); Play(state, "el3", 1); Assert.That(a.Statuses[StatusKind.Fire], Is.EqualTo(6)); Assert.That(b.Statuses[StatusKind.Air], Is.EqualTo(2));
            state.EndTurn(); Assert.That(state.ChargedElement, Is.EqualTo(ElementKind.Water));
        }
        [Test] public void GuanteSinDedosChangesTheEndsOfTheHand()
        {
            var state = new CombatState(HeroDefinition.OriginalFor(HeroKind.Rogue), Enumerable.Range(0, 8).Select(i => Filler("c", 1)), 42, -1, new[] { Dummy() }, relics: new[] { Owned("fingerless_glove") });
            Assert.That(state.Hand.Select(c => state.CardCost(c)), Is.EqualTo(new[] { 0, 1, 1, 1, 2 })); state.PlayCard(0); Assert.That(state.CardCost(state.Hand[0]), Is.EqualTo(0));
        }
        [Test] public void CotaDelCondenadoTradesTheBlockForLife()
        {
            var foe = Dummy(intent: Hit(500)); var state = Fight(HeroKind.Warrior, new[] { Filler("wall", 0, 0, 5) }, new[] { Owned("doomed_mail") }, -1, foe);
            Play(state, "wall"); state.EndTurn(); Assert.That(state.Hp, Is.EqualTo(1)); Assert.That(state.Block, Is.EqualTo(0)); Assert.That(Told(state, "doomed_mail"), Is.True);
            Plan(foe, Hit(500)); state.EndTurn(); Assert.That(state.Defeat, Is.True, "without block she can die");
        }
        [Test] public void VelaAlRevesKeepsTheHand()
        {
            var state = Fight(HeroKind.Warrior, new CardDefinition[0], new[] { Owned("upside_candle") }); var hand = state.Hand.ToList(); state.EndTurn();
            Assert.That(state.Hand.Take(5), Is.EqualTo(hand)); Assert.That(state.Hand.Count, Is.EqualTo(10), "5 kept + 5 drawn"); state.EndTurn(); Assert.That(state.Hand.Count, Is.EqualTo(10));
        }
        [Test] public void AbacoQuemadoGivesTwentyManaAndTwoATurn()
        {
            var state = Fight(HeroKind.Warrior, new[] { Filler("cost", 5) }, new[] { Owned("burnt_abacus") }); Assert.That(state.Mana, Is.EqualTo(20)); Play(state, "cost"); state.EndTurn(); Assert.That(state.Mana, Is.EqualTo(17)); state.EndTurn(); Assert.That(state.Mana, Is.EqualTo(19));
        }
        [Test] public void BalanzaRotaPaysForTheMissingLife()
        {
            var run = new RunState(HeroKind.Warrior, 5, EnemyRoster.Expanded); run.AcquireRelic("broken_scale"); run.Spend(run.Gold - 200); var foe = Dummy(intent: Hit(120)); var state = run.CreateCombat(new[] { foe });
            state.EndTurn(); Assert.That(state.Hp, Is.EqualTo(1)); Assert.That(run.Gold, Is.EqualTo(200 - 16 * 5), "15 too much, plus the point she keeps");
            Plan(foe, Hit(500)); var preview = state.Clone(); preview.EndTurn(); Assert.That(run.Gold, Is.EqualTo(120), "a preview never pays"); state.EndTurn(); Assert.That(state.Defeat, Is.True, "too expensive"); Assert.That(run.Gold, Is.EqualTo(120));
        }
        [Test] public void PataDeMonoGivesALegendaryAndTakesAnother()
        {
            var run = new RunState(HeroKind.Warrior, 5, EnemyRoster.Expanded); run.AcquireRelic("gold_ring"); run.AcquireRelic("monkey_paw"); var choice = run.NextChoice(); Assert.That(choice.Relic, Is.True);
            var offers = run.ChoiceRelics(choice); Assert.That(offers.Count, Is.EqualTo(3)); Assert.That(offers.All(o => o.Definition.Rarity == 5 && o.Definition.Tag != "monkey_paw"), Is.True);
            var gone = run.ResolveRelicChoice(choice, offers[1]); Assert.That(gone.Definition.Tag, Is.EqualTo("gold_ring")); Assert.That(run.OwnedRelics.Select(r => r.Definition.Id), Is.EquivalentTo(new[] { "r_monkey_paw", offers[1].Definition.Id }));
        }
        [Test] public void MascaraPartidaOpensAnotherClass()
        {
            var run = new RunState(HeroKind.Warrior, 5, EnemyRoster.Expanded); run.AcquireRelic("split_mask"); run = RunState.FromSave(run.CreateSave()); var choice = run.NextChoice(); var offers = run.ChoiceRelics(choice);
            Assert.That(offers.Select(o => o.Definition.Tag), Is.EquivalentTo(new[] { "split_mask_mage", "split_mask_rogue" })); run.ResolveRelicChoice(choice, offers.Single(o => o.Definition.Tag == "split_mask_mage"));
            Assert.That(run.AllowedCardClasses(), Is.EquivalentTo(new[] { "neutral", "warrior", "mage" })); Assert.That(run.HasRelic("split_mask"), Is.False); Assert.That(run.PickRewardCards("m", 60).Any(c => c.Card.ClassId == "mage"), Is.True);
        }

        // ------------------------------------------------------------ what they share
        /// <summary>A golden copy does twice what the plain one does (where a second time adds anything).</summary>
        [Test] public void GoldenCopiesResolveTwice()
        {
            var once = new HashSet<string> { "wr_provocar", "wr_armadura_hecha_anicos", "wr_duelo_a_muerte", "mg_cadena_arcana", "mg_intercambio_astral", "mg_volver_atras", "r_cambiazo", "r_hacerse_la_muerta", "e_tregua", "m_comodin", UniqueContent.Trap, UniqueContent.Charm,
                "wr_verdugo_impaciente", "mg_desbordar", "r_farol", "m_dado_del_destino", UniqueContent.LastRound };
            foreach (var card in UniqueContent.Cards.Where(c => !once.Contains(c.Id)))
            {
                var totals = new List<long[]>();
                foreach (var chroma in new[] { ChromaKind.None, ChromaKind.Golden })
                {
                    var foe = Dummy(hp: 100000, intent: Hit(10)); foe.Statuses.Add(StatusKind.Strength, 50); var state = Fight(HeroKind.Warrior, new[] { card.WithChroma(chroma) }, new[] { Owned("combat_amulet") }, 50, foe);
                    Play(state, card.Id); var sums = new long[StatusSet.KindCount * 2];
                    for (var k = 0; k < StatusSet.KindCount; k++) { sums[k] = state.Enemies.Sum(e => e.Statuses[(StatusKind)k].Count()) - (k == (int)StatusKind.Strength ? 50 : 0); sums[StatusSet.KindCount + k] = state.HeroStatuses[(StatusKind)k].Count(); }
                    totals.Add(sums);
                }
                for (var k = 0; k < totals[0].Length; k++) if (k != (int)StatusKind.Comet) Assert.That(totals[1][k], Is.EqualTo(2 * totals[0][k]), card.Id + " " + k);
            }
        }
        [Test] public void TheListIsTheOneTheUserApproved()
        {
            Assert.That(UniqueContent.Cards.GroupBy(c => c.ClassId).ToDictionary(g => g.Key, g => g.Count()), Is.EquivalentTo(new Dictionary<string, int> { ["warrior"] = 10, ["mage"] = 10, ["rogue"] = 10, ["neutral"] = 10 }));
            Assert.That(UniqueContent.Relics.Count(r => !UniqueContent.IsMaskVariant(r.Id)), Is.EqualTo(12)); Assert.That(RunContent.Cards.Select(c => c.Id).Distinct().Count(), Is.EqualTo(RunContent.Cards.Count)); Assert.That(RunContent.Relics.Select(r => r.Tag).Where(t => t != "").Distinct().Count(), Is.EqualTo(RunContent.Relics.Count(r => r.Tag != "")));
        }
        [Test] public void EveryUpgradeChangesSomething()
        {
            foreach (var card in UniqueContent.Cards)
            {
                var up = card.Upgrade(); Assert.That(up.Upgraded, Is.True); Assert.That(up.Name, Is.EqualTo(card.Name + "+")); Assert.That(up.Kind, Is.EqualTo(card.Kind));
                int Sum(CardDefinition c) => c.Effects.Sum(e => e.Commands.Concat(e.TurnCommands).Sum(k => k.Amount.Count())); if (card.Id == UniqueContent.Joker) continue;
                Assert.That((up.Cost, up.Damage.Value, up.Block, up.Draw, Sum(up)), Is.Not.EqualTo((card.Cost, card.Damage.Value, card.Block, card.Draw, Sum(card))), card.Id);
            }
        }
        [Test, OriginalOdds] public void OnlyTheMenuRunOffersThemAndNeverTheChosenMasks()
        {
            var cards = new HashSet<string>(); var relics = new HashSet<string>();
            foreach (HeroKind hero in System.Enum.GetValues(typeof(HeroKind)))
                for (var seed = 1; seed <= 140; seed++)
                {
                    var original = new RunState(hero, seed); Assert.That(original.PickRewardCards("r" + seed, 30).All(o => !UniqueContent.IsCard(o.Card.Id)), Is.True); Assert.That(original.RelicPool().All(r => !UniqueContent.IsRelic(r.Id)), Is.True);
                    var run = new RunState(hero, seed, EnemyRoster.Expanded); foreach (var o in run.PickRewardCards("r" + seed, 40)) cards.Add(o.Card.Id); foreach (var r in run.RelicPool()) relics.Add(r.Id);
                }
            Assert.That(UniqueContent.Cards.Select(c => c.Id), Is.SubsetOf(cards)); Assert.That(UniqueContent.Relics.Where(r => !UniqueContent.IsMaskVariant(r.Id)).Select(r => r.Id), Is.SubsetOf(relics)); Assert.That(relics.Any(UniqueContent.IsMaskVariant), Is.False);
        }
        [Test] public void RandomFightsHoldTogetherAndPreviewsNeverTouchThem()
        {
            var rng = new System.Random(5); var tags = UniqueContent.Relics.Select(r => r.Tag).ToArray(); var pool = UniqueContent.Cards.ToArray(); var plays = 0;
            for (var game = 0; game < 240; game++)
            {
                var hero = (HeroKind)(game % 3); var run = new RunState(hero, game + 1, EnemyRoster.Expanded);
                for (var f = 1; f < 1 + game % 3; f++) run.AdvanceFloor();
                for (var k = 0; k < 16; k++) { var c = pool[rng.Next(pool.Length)]; if (rng.Next(4) == 0) c = c.Upgrade(); if (rng.Next(6) == 0) c = c.WithChroma(ChromaKind.Golden); run.AddCard(c); }
                for (var k = 0; k < 2; k++) { var a = rng.Next(run.Deck.Count); var b = rng.Next(run.Deck.Count); run.GainGold(5000); if (a != b && run.CardFusionBlock(a, b) == "") run.FuseCards(a, b); }
                for (var k = 0; k < 4; k++) run.AcquireRelic(tags[rng.Next(tags.Length)], rng.Next(3) == 0 ? ChromaKind.Golden : ChromaKind.None); while (run.NextChoice() != null) { }
                var state = run.CreateCombat(game % 5 == 0 ? run.GenerateBoss() : run.GenerateEnemies("g" + game), game);
                for (var step = 0; step < 220 && !state.Finished && state.Turn < 25; step++)
                {
                    Assert.That(state.Hand.Count, Is.LessThanOrEqualTo(CombatState.HandMaxSize)); Assert.That(state.Hp, Is.InRange((Big)1, state.Hero.MaxHp)); Assert.That(state.Mana, Is.GreaterThanOrEqualTo(0)); Assert.That(state.Hand.Distinct().Count(), Is.EqualTo(state.Hand.Count));
                    var options = Enumerable.Range(0, state.Hand.Count).Where(state.CanPlay).ToArray(); var alive = Enumerable.Range(0, state.Enemies.Count).Where(i => state.Enemies[i].Alive).ToArray();
                    if (options.Length == 0 || rng.Next(9) == 0) { state.EndTurn(); continue; }
                    var index = options[rng.Next(options.Length)]; var target = alive[rng.Next(alive.Length)]; var gold = run.Gold;
                    string Of(CombatState s) => s.Hp + "|" + s.Mana + "|" + s.Block + "|" + s.Strength + "|" + string.Join(",", s.Enemies.Select(e => e.Hp + ":" + e.Block + ":" + string.Join("/", e.Statuses.Active.Select(k => k + "" + e.Statuses[k])))) + "|" + string.Join(",", s.Hand.Select(c => c.Id)) + "|" + s.DrawCount + "|" + s.DiscardCount + "|" + s.ExhaustedCount;
                    var lots = state.CritOdds.chance > 0; var before = Of(state); var preview = state.Clone(); var shown = preview.Play(index, target); Assert.That(Of(state), Is.EqualTo(before), "the preview is a copy"); Assert.That(run.Gold, Is.EqualTo(gold));
                    var real = state.Play(index, target); Assert.That(real.Success, Is.EqualTo(shown.Success)); if (!real.Success) { state.EndTurn(); continue; }
                    plays++; if (lots) continue;   // a Crítico of luck is never promised by a preview, and its lot is not drawn there
                    Assert.That(Of(state), Is.EqualTo(Of(preview)), "the play does what the preview said: " + real.Message);
                }
                if (state.Victory) { run.AfterCombat(state); RunState.FromSave(run.CreateSave()); }
            }
            Assert.That(plays, Is.GreaterThan(2000));
        }
    }
}
