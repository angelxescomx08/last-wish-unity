using System.Collections.Generic;
using System.Linq;
using System.Numerics;
using LastWish.Domain;
using NUnit.Framework;
namespace LastWish.Tests
{
    /// <summary>The cards and relics made for wild combos (Domain ComboContent): one test per piece, then what they share (previews,
    /// random play, saves, pools, upgrades).</summary>
    public sealed class ComboContentTests
    {
        private static OwnedRelic Owned(string tag, ChromaKind chroma = ChromaKind.None) => new OwnedRelic(RunContent.Relics.Single(r => r.Tag == tag), chroma);
        private static CardDefinition Card(string id) => RunContent.Cards.Concat(ComboContent.Tokens).Single(c => c.Id == id);
        private static CardDefinition Filler(string id = "filler", int cost = 0, int damage = 0, int block = 0) => new CardDefinition(id, "Carta", cost, damage, block);
        private static readonly OwnedRelic[] None = new OwnedRelic[0];
        private static EnemyIntent Hit(int damage, int hits = 1) => new EnemyIntent(IntentKind.Attack, damage, hits, "Golpe", "hit");
        private static EnemyIntent Wait() => new EnemyIntent(IntentKind.Block, 0);
        private static void Plan(EnemyState enemy, EnemyIntent intent) => typeof(EnemyState).GetProperty("Intent").SetValue(enemy, intent);
        private static void Set(CombatState state, string property, int value) => typeof(CombatState).GetProperty(property).SetValue(state, (Big)value);
        private static EnemyState Dummy(string id = "e", int hp = 1000, EnemyIntent intent = null, bool boss = false)
        { var enemy = new EnemyState(id, new EnemyDefinition("fixture", "Objetivo", "wraith", hp, boss), 1, hp); Plan(enemy, intent ?? Wait()); return enemy; }
        /// <summary>A fight whose opening hand holds <paramref name="cards"/> in that order, over a pile of harmless cards.</summary>
        private static CombatState Fight(HeroKind hero, CardDefinition[] cards, OwnedRelic[] relics = null, int hp = -1, params EnemyState[] enemies) =>
            new CombatState(HeroDefinition.OriginalFor(hero), cards.Select(c => c.WithInnate()).Concat(Enumerable.Range(0, 12).Select(i => Filler())), 42, hp,
                enemies.Length > 0 ? enemies : new[] { Dummy() }, relics: relics ?? None);
        private static CombatState Deck(HeroKind hero, CardDefinition[] deck, OwnedRelic[] relics = null, params EnemyState[] enemies) =>
            new CombatState(HeroDefinition.OriginalFor(hero), deck, 42, -1, enemies.Length > 0 ? enemies : new[] { Dummy() }, relics: relics ?? None);
        private static int IndexOf(CombatState state, string id) => state.Hand.ToList().FindIndex(c => c.Id == id);
        private static bool CanPlay(CombatState state, string id) => state.CanPlay(IndexOf(state, id));
        private static void Play(CombatState state, string id, int target = 0)
        { var at = IndexOf(state, id); Assert.That(at, Is.GreaterThanOrEqualTo(0), id + " in hand"); var r = state.Play(at, target); Assert.That(r.Success, Is.True, id + ": " + r.Message); }
        private static bool Told(CombatState state, string kind) => state.UniqueEvents.Any(e => e.Kind == kind);
        private static CardDefinition Element(ElementKind e, int stacks = 2) => new CardDefinition("el" + (int)e, "E", 0, 0, 0, effects: new[] { new EffectLayer(EffectCondition.Always, 0, element: e, stacks: stacks) }, kind: CardKind.Skill);
        private static int Lost(EnemyState e) => (e.MaxHp - e.Hp).Count();

        // ------------------------------------------------------------ gratis, con condición
        [Test] public void AlBordeDelAbismoWantsLessThanAThirdOfTheLife()
        {
            var foes = new[] { Dummy("a"), Dummy("b") }; var state = Fight(HeroKind.Warrior, new[] { Card(ComboContent.Edge) }, null, 31, foes); Assert.That(CanPlay(state, ComboContent.Edge), Is.False);
            Assert.That(state.PlayBlock(Card(ComboContent.Edge)), Does.Contain("30 %"));
            state = Fight(HeroKind.Warrior, new[] { Card(ComboContent.Edge) }, null, 30, foes); Play(state, ComboContent.Edge); Assert.That(foes.Select(Lost), Is.EqualTo(new[] { 80, 80 })); Assert.That(state.Mana, Is.EqualTo(3));
        }
        [Test] public void UltimoActoWantsAnEmptyDrawPile()
        {
            var state = Deck(HeroKind.Rogue, new[] { Card(ComboContent.LastAct).WithInnate(), Filler(), Filler(), Filler(), Filler(), Filler() }); Assert.That(state.DrawCount, Is.EqualTo(1)); Assert.That(CanPlay(state, ComboContent.LastAct), Is.False);
            var ready = Deck(HeroKind.Rogue, new[] { Card(ComboContent.LastAct), Filler(), Filler(), Filler(), Filler() }); Play(ready, ComboContent.LastAct); Assert.That(1000 - ready.EnemyHp, Is.EqualTo(80));
        }
        [Test] public void CataclismoPerfectoWantsTheFourElementsOfTheTurn()
        {
            var state = Fight(HeroKind.Mage, new[] { Element(ElementKind.Fire), Element(ElementKind.Water), Element(ElementKind.Earth), Element(ElementKind.Air), Card(ComboContent.Cataclysm) });
            Play(state, "el0"); Play(state, "el1"); Assert.That(state.PlayBlock(Card(ComboContent.Cataclysm)), Is.EqualTo("Este turno te falta Tierra, Aire")); Play(state, "el2"); Play(state, "el3");
            var before = state.EnemyHp; Play(state, ComboContent.Cataclysm); Assert.That(before - state.EnemyHp, Is.EqualTo(160)); state.EndTurn(); Assert.That(state.ElementsThisTurn, Is.EqualTo(0));
        }
        [Test] public void DecimaCampanadaIsTheTenthCard()
        {
            var state = Fight(HeroKind.Warrior, new[] { Card(ComboContent.TenthBell), Card("m_mano_llena").Upgrade(), Card("m_mano_llena").Upgrade() }, new[] { Owned("combat_amulet") });
            Play(state, "m_mano_llena"); Assert.That(state.Hand.Count, Is.EqualTo(8)); for (var i = 0; i < 6; i++) Play(state, "filler"); Play(state, "m_mano_llena"); Assert.That(CanPlay(state, ComboContent.TenthBell), Is.False, "eight played: it would be the ninth");
            Play(state, "filler"); Play(state, ComboContent.TenthBell); Assert.That(1000 - state.EnemyHp, Is.EqualTo(200));
        }

        // ------------------------------------------------------------ cadenas
        [Test] public void TheThreeWishesEndInStormEveryTurn()
        {
            var state = Deck(HeroKind.Warrior, new[] { Card("m_primer_deseo") }, new[] { Owned("combat_amulet") });
            Play(state, "m_primer_deseo"); Assert.That(state.Hand.Single().Id, Is.EqualTo("t_segundo_deseo"), "it draws one: the only card left"); Assert.That(state.ExhaustPile.Single().Id, Is.EqualTo("m_primer_deseo"));
            Play(state, "t_segundo_deseo"); state.EndTurn(); Play(state, "t_ultimo_deseo"); var hp = state.EnemyHp; state.EndTurn(); Assert.That(hp - state.EnemyHp, Is.EqualTo(50)); state.EndTurn(); Assert.That(hp - state.EnemyHp, Is.EqualTo(100));
            Assert.That(state.ActivePowers.Single().Id, Is.EqualTo("t_ultimo_deseo"));
        }
        [Test] public void AnUpgradedChainStaysUpgraded()
        {
            var state = Deck(HeroKind.Warrior, new[] { Card("m_primer_deseo").Upgrade() }); Play(state, "m_primer_deseo"); Assert.That(state.Hand.Single().Name, Is.EqualTo("Segundo Deseo+"));
        }
        [Test] public void LaInquebrantableComesBackEveryTurn()
        {
            var state = Fight(HeroKind.Warrior, new[] { Card("wr_hierro_en_bruto") }); Play(state, "wr_hierro_en_bruto"); Assert.That(state.DrawPile.Count(c => c.Id == "t_hoja_templada"), Is.EqualTo(1));
            var sword = Fight(HeroKind.Warrior, new[] { Card("t_la_inquebrantable") });
            for (var turn = 0; turn < 3; turn++) { Play(sword, "t_la_inquebrantable"); sword.EndTurn(); }
            Assert.That(IndexOf(sword, "t_la_inquebrantable"), Is.EqualTo(0)); Assert.That(1000 - sword.EnemyHp, Is.EqualTo(3 * 26), "22 + 4 of attack, three turns");
        }
        [Test] public void ElGranGolpeMakesEverythingFree()
        {
            var state = Fight(HeroKind.Rogue, new[] { Card("r_el_plan"), Card("t_el_gran_golpe"), Filler("dear", 5, 9), Card("mg_supernova") }); Play(state, "r_el_plan"); Assert.That(state.DrawPile.Concat(state.Hand).Count(c => c.Id == "t_la_infiltracion"), Is.EqualTo(1));
            Play(state, "t_el_gran_golpe"); Assert.That(state.Mana, Is.EqualTo(1)); Play(state, "dear"); Assert.That(state.Mana, Is.EqualTo(1)); Set(state, "Mana", 0); Assert.That(CanPlay(state, "mg_supernova"), Is.False, "an X card still wants mana"); Assert.That(state.AllFree, Is.True);
        }
        [Test] public void TheEggHatchesWithSixOfFire()
        {
            var foes = new[] { Dummy("a"), Dummy("b") }; var state = Deck(HeroKind.Mage, new[] { Card(ComboContent.Egg), Element(ElementKind.Fire, 4), Element(ElementKind.Fire, 4) }, null, foes);
            Assert.That(CanPlay(state, ComboContent.Egg), Is.False); Play(state, "el0"); Assert.That(state.EggHeat, Is.EqualTo(4)); Assert.That(state.HeroStatuses[StatusKind.Heat], Is.EqualTo(4)); state.EndTurn(); Assert.That(IndexOf(state, ComboContent.Egg), Is.GreaterThanOrEqualTo(0), "it waits in the hand"); Assert.That(state.EggHeat, Is.EqualTo(4), "and stays warm"); Play(state, "el0");
            Assert.That(IndexOf(state, ComboContent.Egg), Is.EqualTo(-1)); Assert.That(state.HeroStatuses[StatusKind.Heat], Is.EqualTo(0)); Assert.That(Told(state, "hatch"), Is.True); Play(state, ComboContent.Dragon, 1);
            Assert.That(Lost(foes[1]), Is.EqualTo(40)); Assert.That(foes[1].Statuses[StatusKind.Fire], Is.EqualTo(3)); Assert.That(state.DiscardPile.Any(c => c.Id == ComboContent.Dragon), Is.True, "it stays for the fight");
        }

        // ------------------------------------------------------------ ganar de otra forma
        [Test] public void TheFiveSealsInTheHandWinEvenAgainstABossThatRises()
        {
            var boss = EnemyCatalog.Create("reina_ceniza", 4, "q"); var state = Deck(HeroKind.Warrior, new[] { Card("m_los_cinco_sellos"), Card("e_puno_cerrado"), Card("m_mano_llena") }, new[] { Owned("combat_amulet") }, boss);
            Play(state, "m_los_cinco_sellos"); Assert.That(state.DrawPile.Count(c => c.Id == ComboContent.Seal), Is.EqualTo(5)); Assert.That(state.Finished, Is.False); Play(state, "m_mano_llena");
            Assert.That(Told(state, "win_seals"), Is.True); Assert.That(state.Victory, Is.True); Assert.That(state.Block, Is.EqualTo(40), "each one protects when drawn");
        }
        [Test] public void FourSealsAreNotEnough()
        {
            var state = Deck(HeroKind.Warrior, new[] { Card("m_los_cinco_sellos").WithInnate(), Filler(), Filler(), Filler(), Filler(), Filler() }.Concat(Enumerable.Range(0, 60).Select(i => Filler())).ToArray()); Play(state, "m_los_cinco_sellos");
            var held = 0; state.Invincible = true; for (var turn = 0; turn < 60 && !state.Finished; turn++) { state.EndTurn(); var now = state.Hand.Count(c => c.Id == ComboContent.Seal); Assert.That(state.Victory, Is.EqualTo(now >= 5)); Assert.That(now, Is.GreaterThanOrEqualTo(held), "they stay in the hand"); held = now; }
            Assert.That(state.Victory, Is.True);
        }
        [Test] public void GranConjuncionWinsWithFiveOfTheSixReactions()
        {
            var pairs = new[] { (0, 1), (0, 2), (0, 3), (1, 2), (1, 3), (2, 3) }; var foe = Dummy(boss: true); var state = Fight(HeroKind.Mage, new[] { Card("mg_gran_conjuncion") }, null, -1, foe);
            void React(int i) { foreach (var k in new[] { StatusKind.Fire, StatusKind.Water, StatusKind.Earth, StatusKind.Air }) foe.Statuses.Remove(k); state.ApplyElement(0, (ElementKind)pairs[i].Item1, 1); state.ApplyElement(0, (ElementKind)pairs[i].Item2, 1); }
            React(1); foreach (var k in new[] { StatusKind.Fire, StatusKind.Water, StatusKind.Earth, StatusKind.Air }) foe.Statuses.Remove(k);
            Play(state, "mg_gran_conjuncion"); Assert.That(state.HeroStatuses[StatusKind.Conjunction], Is.EqualTo(3), "the one before it, and the Vapor and the Tormenta de Arena of its own elements");
            React(2); Play(state, "filler"); Assert.That(state.Victory, Is.False, "four"); React(3);
            Assert.That(state.ReactionsSeenCount, Is.EqualTo(5)); Play(state, "filler"); Assert.That(state.Victory, Is.True); Assert.That(Told(state, "win_conjunction"), Is.True);
        }
        [Test] public void EsperarAlAlbaWinsAfterFiveTurns()
        {
            var state = Fight(HeroKind.Warrior, new[] { Card("e_esperar_al_alba") }, null, -1, Dummy(hp: 100000)); Play(state, "e_esperar_al_alba"); Assert.That(state.DawnTurns, Is.EqualTo(5));
            for (var i = 4; i >= 1; i--) { state.EndTurn(); Assert.That(state.HeroStatuses[StatusKind.Dawn], Is.EqualTo(i)); Assert.That(state.Victory, Is.False); } state.EndTurn(); Assert.That(state.Victory, Is.True); Assert.That(Told(state, "win_dawn"), Is.True);
        }

        // ------------------------------------------------------------ lo que se multiplica
        [Test] public void SupernovaDoublesForEveryMana()
        {
            foreach (var (mana, expected) in new[] { (1, 8), (3, 32), (6, 256) })
            { var state = Fight(HeroKind.Mage, new[] { Card("mg_supernova") }); Set(state, "Mana", mana); Play(state, "mg_supernova"); Assert.That(1000 - state.EnemyHp, Is.EqualTo(expected)); Assert.That(state.Mana, Is.EqualTo(0)); }
            var plus = Fight(HeroKind.Mage, new[] { Card("mg_supernova").Upgrade() }, new[] { Owned("crystal_funnel") }); Play(plus, "mg_supernova"); Assert.That(1000 - plus.EnemyHp, Is.EqualTo(6 * 128), "3 of mana and 4 of the funnel");
            var none = Fight(HeroKind.Mage, new[] { Card("mg_supernova") }); Set(none, "Mana", 0); Assert.That(CanPlay(none, "mg_supernova"), Is.False);
        }
        [Test] public void RachaComesBackDoubledWithHeads()
        {
            var state = Fight(HeroKind.Rogue, new[] { Card("r_racha") }, new[] { Owned("loaded_coin", ChromaKind.Diamond) });   // three sure heads
            for (var i = 0; i < 3; i++) Play(state, "r_racha"); Assert.That(1000 - state.EnemyHp, Is.EqualTo(2 + 4 + 8 + 3 * 6), "2, 4 and 8 with 6 of attack each"); Assert.That(state.Hand.Single(c => c.Id == "r_racha").Damage.Value, Is.EqualTo(new BigInteger(16)));
            for (var i = 0; i < 40 && IndexOf(state, "r_racha") >= 0; i++) Play(state, "r_racha"); Assert.That(Told(state, "streak_end"), Is.True); Assert.That(state.DiscardPile.Single(c => c.Id == "r_racha").Damage.Value, Is.EqualTo(new BigInteger(2)), "tails: it starts again");
        }
        [Test] public void EspiralArcanaDoublesAndCostsMore()
        {
            var state = Deck(HeroKind.Mage, new[] { Card("mg_espiral_arcana") }); Play(state, "mg_espiral_arcana"); state.EndTurn(); var spiral = state.Hand.Single(); Assert.That((spiral.Damage.Value, spiral.Cost), Is.EqualTo((new BigInteger(12), 1)));
            var hp = state.EnemyHp; Play(state, "mg_espiral_arcana"); Assert.That(hp - state.EnemyHp, Is.EqualTo(12 + 8), "with 8 of attack"); Assert.That(state.DiscardPile.Single().Cost, Is.EqualTo(2));
        }
        [Test] public void DejaVuPlaysTheTurnAgain()
        {
            var state = Fight(HeroKind.Mage, new[] { Filler("blow", 1, 10), Card("mg_deja_vu"), Filler("wall", 0, 0, 5) }, new[] { Owned("combat_amulet") }); Play(state, "blow"); Play(state, "mg_deja_vu"); Play(state, "wall"); Assert.That(state.DejaVuCards, Is.EqualTo(2));
            var hp = state.EnemyHp; state.EndTurn(); Assert.That(hp - state.EnemyHp, Is.EqualTo(18)); Assert.That(state.Block, Is.EqualTo(6)); Assert.That(state.Mana, Is.EqualTo(4), "for free"); hp = state.EnemyHp; state.EndTurn(); Assert.That(state.EnemyHp, Is.EqualTo(hp), "only once");
        }
        [Test] public void RomperElLimiteDoublesTheStrength()
        {
            var state = Fight(HeroKind.Warrior, new[] { Card("wr_romper_el_limite"), Card("wr_romper_el_limite") }); state.CarryStrength(5); Play(state, "wr_romper_el_limite"); Assert.That((state.Strength, state.Hp), Is.EqualTo((13, 75))); Play(state, "wr_romper_el_limite"); Assert.That((state.Strength, state.Hp), Is.EqualTo((26, 57)));
            var weak = Fight(HeroKind.Warrior, new[] { Card("wr_romper_el_limite") }); Play(weak, "wr_romper_el_limite"); Assert.That(weak.Strength, Is.EqualTo(8));
        }
        [Test] public void MonedaDeSangrePaysWithLife()
        {
            var state = Fight(HeroKind.Warrior, new[] { Card("wr_moneda_de_sangre"), Filler("dear", 3, 10), Filler("dear", 3, 10) }); Play(state, "wr_moneda_de_sangre"); Assert.That(state.Mana, Is.EqualTo(2)); Assert.That(state.BloodCost(state.Hand[0]), Is.EqualTo(2));
            Play(state, "dear"); Assert.That((state.Mana, state.Hp), Is.EqualTo((0, 98))); Play(state, "dear"); Assert.That(state.Hp, Is.EqualTo(92)); var poor = Fight(HeroKind.Warrior, new[] { Card("wr_moneda_de_sangre"), Filler("dear", 3, 10) }, null, 2); Play(poor, "wr_moneda_de_sangre"); Assert.That(CanPlay(poor, "dear"), Is.False, "she would not survive it");
        }
        [Test] public void DespertarDelColosoGetsCheaperWithEveryWound()
        {
            var state = Fight(HeroKind.Warrior, new[] { Card("wr_despertar_del_coloso") }.Concat(Enumerable.Repeat(Card("wr_herida_abierta"), 4)).ToArray()); Assert.That(state.CardCost(state.Hand.Single(c => c.Id == "wr_despertar_del_coloso")), Is.EqualTo(7));
            for (var i = 0; i < 4; i++) Play(state, "wr_herida_abierta"); Assert.That(state.CardCost(state.Hand.Single(c => c.Id == "wr_despertar_del_coloso")), Is.EqualTo(3)); Play(state, "wr_despertar_del_coloso"); Assert.That(1000 - state.EnemyHp, Is.EqualTo(65));
        }
        [Test] public void ManoDePokerReadsTheHand()
        {
            CardDefinition[] Of(string ids, params int[] costs) => ids.Select((c, i) => Filler(c.ToString(), costs.Length > i ? costs[i] : 1)).ToArray();
            Assert.That(CombatState.PokerRank(Of("abcd")).damage, Is.EqualTo(6)); Assert.That(CombatState.PokerRank(Of("aabc")).damage, Is.EqualTo(18)); Assert.That(CombatState.PokerRank(Of("aabb")).damage, Is.EqualTo(28)); Assert.That(CombatState.PokerRank(Of("aaab")).damage, Is.EqualTo(38));
            Assert.That(CombatState.PokerRank(Of("abcd", 0, 3, 1, 2)).name, Is.EqualTo("Escalera")); Assert.That(CombatState.PokerRank(Of("aabbb")).name, Is.EqualTo("Full")); Assert.That(CombatState.PokerRank(Of("aaaab")).name, Is.EqualTo("Póker")); Assert.That(CombatState.PokerRank(Of("aaaaa")).name, Is.EqualTo("Repóker")); Assert.That(CombatState.PokerRank(Of("")).damage, Is.EqualTo(6));
            var state = Fight(HeroKind.Rogue, new[] { Card("r_mano_de_poker") }); Play(state, "r_mano_de_poker"); Assert.That(1000 - state.EnemyHp, Is.EqualTo(80), "four equal fillers");
        }
        [Test] public void MonedaAlAireRepeatsTheNextCardOrEmptiesTheMana()
        {
            var heads = Fight(HeroKind.Rogue, new[] { Card("r_moneda_al_aire"), Filler("blow", 1, 4), Filler("blow", 1, 4) }, new[] { Owned("loaded_coin") }); Play(heads, "r_moneda_al_aire"); Assert.That(heads.HeroStatuses[StatusKind.Encore], Is.EqualTo(2));
            Play(heads, "blow"); Assert.That(1000 - heads.EnemyHp, Is.EqualTo(3 * 10)); Assert.That(heads.HeroStatuses[StatusKind.Encore], Is.EqualTo(0)); Play(heads, "blow"); Assert.That(1000 - heads.EnemyHp, Is.EqualTo(4 * 10));
            var results = Enumerable.Range(0, 30).Select(i => { var s = new CombatState(HeroDefinition.OriginalFor(HeroKind.Rogue), new[] { Card("r_moneda_al_aire") }, i, -1, new[] { Dummy() }, relics: None); Play(s, "r_moneda_al_aire"); return s.HeroStatuses[StatusKind.Encore].Count(); }).ToList(); Assert.That(results.Distinct(), Is.EquivalentTo(new[] { 0, 2 }));
            var tails = Enumerable.Range(0, 30).Select(i => new CombatState(HeroDefinition.OriginalFor(HeroKind.Rogue), new[] { Card("r_moneda_al_aire").WithInnate() }.Concat(Enumerable.Range(0, 9).Select(k => Filler())), i, -1, new[] { Dummy() }, relics: None)).Select(s => { Play(s, "r_moneda_al_aire"); return s; }).First(s => s.HeroStatuses[StatusKind.Encore] == 0); Assert.That((tails.Mana, tails.Hand.Count), Is.EqualTo((3, 5)), "tails: another card, and the mana stays");
        }

        // ------------------------------------------------------------ apoyo
        [Test] public void AferrarseALaVidaLeavesOnePoint()
        {
            var foe = Dummy(intent: Hit(500, 3)); var state = Fight(HeroKind.Warrior, new[] { Card("wr_aferrarse_a_la_vida") }, null, -1, foe); Play(state, "wr_aferrarse_a_la_vida"); Assert.That(state.CannotDie, Is.True); state.EndTurn(); Assert.That(state.Hp, Is.EqualTo(1)); Assert.That(state.CannotDie, Is.False);
            Plan(foe, Hit(5)); state.EndTurn(); Assert.That(state.Defeat, Is.True);
        }
        [Test] public void ContrapesoTurnsBlockIntoStrength()
        { var state = Fight(HeroKind.Warrior, new[] { Filler("wall", 0, 0, 14), Card("wr_contrapeso") }); Play(state, "wall"); Play(state, "wr_contrapeso"); Assert.That((state.Strength, state.Block), Is.EqualTo((3, 18))); }
        [Test] public void DolorCompartidoHurtsEverybodyUntilTheNextTurn()
        {
            var foes = new[] { Dummy("a", intent: Hit(10)), Dummy("b") }; var state = Fight(HeroKind.Warrior, new[] { Card("wr_dolor_compartido"), Card("wr_herida_abierta") }, null, -1, foes); Play(state, "wr_dolor_compartido"); Play(state, "wr_herida_abierta"); Assert.That(foes.Select(Lost), Is.EqualTo(new[] { 4, 4 }));
            state.EndTurn(); Assert.That(foes.Select(Lost), Is.EqualTo(new[] { 24, 24 }), "the blow of 10 too"); Plan(foes[0], Hit(10)); state.EndTurn(); Assert.That(foes.Select(Lost), Is.EqualTo(new[] { 24, 24 }));
        }
        [Test] public void HojaSedientaGrowsForTheRestOfTheRun()
        {
            var run = new RunState(HeroKind.Warrior, 5, EnemyRoster.Expanded); run.AddCard(Card(ComboContent.Thirsty)); run.AddCard(Card(ComboContent.Thirsty)); var at = run.Deck.ToList().FindIndex(c => c.Id == ComboContent.Thirsty);
            var state = run.CreateCombat(new[] { Dummy("a", 5), Dummy("b", 5), Dummy("c") }); for (var turn = 0; turn < 12 && state.ThirstKills.Count == 0; turn++) { if (IndexOf(state, ComboContent.Thirsty) >= 0) Play(state, ComboContent.Thirsty, 0); state.EndTurn(); }
            Assert.That(state.ThirstKills.Values.Single(), Is.EqualTo(1)); run.AfterCombat(state); var blades = run.Deck.Where(c => c.Id == ComboContent.Thirsty).Select(c => c.Damage.Value).ToList(); Assert.That(blades, Is.EquivalentTo(new[] { new BigInteger(11), new BigInteger(15) }));
            var back = RunState.FromSave(run.CreateSave()); Assert.That(back.Deck.Where(c => c.Id == ComboContent.Thirsty).Select(c => c.Effects[0].Damage), Is.EquivalentTo(blades)); Assert.That(back.Deck.Sum(c => c.Growth), Is.EqualTo(1)); Assert.That(at, Is.GreaterThan(0));
        }
        [Test] public void RosaDeLosVientosFindsTheMissingElement()
        {
            var state = Fight(HeroKind.Mage, new[] { Card("mg_rosa_de_los_vientos"), Card("mg_rosa_de_los_vientos"), Element(ElementKind.Water) }); Play(state, "el1"); Play(state, "mg_rosa_de_los_vientos"); Assert.That(state.ElementsThisTurn, Is.EqualTo(3), "Fuego"); Play(state, "mg_rosa_de_los_vientos"); Assert.That(state.ElementsThisTurn, Is.EqualTo(7), "Tierra");
        }
        [Test] public void QuintoElementoRepeatsTheLastReaction()
        {
            var foes = new[] { Dummy("a"), Dummy("b") }; var state = Fight(HeroKind.Mage, new[] { Element(ElementKind.Fire), Element(ElementKind.Water), Card("mg_quinto_elemento") }, null, -1, foes); Play(state, "el0"); Play(state, "el1"); Assert.That(Lost(foes[0]), Is.EqualTo(8), "Vapor of 4"); Play(state, "mg_quinto_elemento", 1); Assert.That(Lost(foes[1]), Is.EqualTo(18), "Vapor of 4 + 5");
            var none = Fight(HeroKind.Mage, new[] { Card("mg_quinto_elemento") }); Play(none, "mg_quinto_elemento"); Assert.That(none.Fire, Is.EqualTo(2));
        }
        [Test] public void EmbalseArcanoKeepsTheMana()
        { var state = Fight(HeroKind.Mage, new[] { Card("mg_embalse_arcano") }); Play(state, "mg_embalse_arcano"); state.EndTurn(); Assert.That(state.Mana, Is.EqualTo(5)); state.EndTurn(); Assert.That(state.Mana, Is.EqualTo(8)); }
        [Test] public void ManaAboveTheMaximumIsNotLostByPlaying()
        {
            var state = Fight(HeroKind.Warrior, new[] { Card("wr_deuda_de_sangre"), Filler("blow", 1, 5), Card("m_grito_de_guerra") }); Play(state, "wr_deuda_de_sangre"); Assert.That(state.Mana, Is.EqualTo(5)); Play(state, "blow"); Assert.That(state.Mana, Is.EqualTo(4)); Play(state, "m_grito_de_guerra"); Assert.That(state.Mana, Is.EqualTo(4), "it costs one and shouts at one: over the maximum too");
        }
        /// <summary>User, 2026-12-28: «tengo 3 de maná y cuando juego cartas que me incrementan el maná, como que no me lo incrementan».</summary>
        [Test] public void ManaIsWonWithTheManaFull()
        {
            var state = Fight(HeroKind.Warrior, new[] { Card("wr_pacto_hierro"), Card("wr_pacto_hierro").Upgrade() }); Assert.That(state.Mana, Is.EqualTo(3)); Play(state, "wr_pacto_hierro"); Play(state, "wr_pacto_hierro"); Assert.That((state.Mana, state.Hp), Is.EqualTo(((Big)(3 + 1 + 2), (Big)(100 - 8))), "one, and two once upgraded; four of life each");
            var many = Fight(HeroKind.Warrior, new[] { Card("m_grito_de_guerra") }, null, -1, Dummy("a"), Dummy("b"), Dummy("c")); Play(many, "m_grito_de_guerra"); Assert.That(many.Mana, Is.EqualTo(3 - 1 + 2), "two enemies at most");
            foreach (var card in RunContent.Cards.Where(c => c.Cost == 0 && c.ManaGain > 0 || c.Effects != null && c.Cost == 0 && c.Effects.Any(l => l.Condition == EffectCondition.Always && l.Mana > 0))) { var s = Fight(HeroKind.Warrior, new[] { card }); Play(s, card.Id); Assert.That(s.Mana, Is.GreaterThan((Big)3), card.Id); }
        }
        [Test] public void CortarLaBarajaSwapsThePiles()
        {
            var state = Deck(HeroKind.Rogue, new[] { Card("r_cortar_la_baraja").WithInnate(), Card(ComboContent.LastAct).WithInnate(), Filler(), Filler(), Filler(), Filler(), Filler() }); Play(state, "r_cortar_la_baraja"); Assert.That(state.DrawCount, Is.EqualTo(0)); Assert.That(state.DiscardCount, Is.EqualTo(3), "the two that were left and itself"); Play(state, ComboContent.LastAct); Assert.That(1000 - state.EnemyHp, Is.EqualTo(80));
        }
        [Test] public void ReventarLaAmpollaHitsForThePoison()
        { var foe = Dummy(); foe.Statuses.Add(StatusKind.Poison, 9); var state = Fight(HeroKind.Rogue, new[] { Card("r_reventar_la_ampolla") }, null, -1, foe); Play(state, "r_reventar_la_ampolla"); Assert.That((Lost(foe), foe.Statuses[StatusKind.Poison]), Is.EqualTo((15, 15))); }
        [Test] public void PlagaEternaDoublesThePoison()
        { var foe = Dummy(); foe.Statuses.Add(StatusKind.Poison, 5); var state = Fight(HeroKind.Rogue, new[] { Card("r_plaga_eterna") }, null, -1, foe); Play(state, "r_plaga_eterna"); state.EndTurn(); state.EndTurn(); Assert.That((Lost(foe), foe.Statuses[StatusKind.Poison]), Is.EqualTo((11 + 22, 44))); }
        [Test] public void BarajaDeCuchillosThrowsTheHand()
        { var state = Fight(HeroKind.Rogue, new[] { Card("r_baraja_de_cuchillos"), Card(UniqueContent.Trap) }); Play(state, "r_baraja_de_cuchillos"); Assert.That(state.DiscardPile.Count(c => c.Id == "filler"), Is.EqualTo(3)); Assert.That(1000 - state.EnemyHp, Is.GreaterThanOrEqualTo(12), "the Carta Trampa goes off"); Assert.That(state.Hand.Count, Is.EqualTo(2)); }
        [Test] public void PunoCerradoKeepsTheHandOnce()
        { var state = Fight(HeroKind.Warrior, new[] { Card("e_puno_cerrado") }); Play(state, "e_puno_cerrado"); var kept = state.Hand.ToList(); state.EndTurn(); Assert.That(state.Hand.Take(4), Is.EqualTo(kept)); Assert.That(state.Hand.Count, Is.EqualTo(9)); state.EndTurn(); Assert.That(state.Hand.Count, Is.EqualTo(5)); }
        [Test] public void CorazonadaBringsTheRarest()
        {
            var state = Deck(HeroKind.Warrior, new[] { Card("m_corazonada").WithInnate(), Filler().WithInnate(), Filler().WithInnate(), Filler().WithInnate(), Filler().WithInnate(), Filler(), Card("a_golpe_justo"), Card("m_turno_robado"), Filler() }); Play(state, "m_corazonada"); Assert.That(IndexOf(state, "m_turno_robado"), Is.GreaterThanOrEqualTo(0));
        }
        [Test] public void AtajoMakesTheDearestCheaper()
        { var state = Fight(HeroKind.Warrior, new[] { Card("m_atajo"), Filler("dear", 3, 5), Filler("cheap", 1, 5) }); Play(state, "m_atajo"); Assert.That(state.Hand.Single(c => c.Id == "dear").Cost, Is.EqualTo(2)); Assert.That(state.HandChanges.Count, Is.EqualTo(1)); }
        [Test] public void QuemarLasNavesExhaustsTheDiscard()
        { var state = Fight(HeroKind.Warrior, new[] { Card("e_quemar_las_naves") }); for (var i = 0; i < 4; i++) Play(state, "filler"); Play(state, "e_quemar_las_naves"); Assert.That((state.DiscardCount, state.ExhaustedCount, state.Block), Is.EqualTo((0, 5, 15))); }
        [Test] public void ReflejoRotoCopiesItsNeighbour()
        {
            var state = Fight(HeroKind.Warrior, new[] { Filler("left"), Card("m_reflejo_roto"), Filler("blow", 0, 5) }); Play(state, "m_reflejo_roto"); Assert.That(state.Hand.Count(c => c.Id == "blow"), Is.EqualTo(2)); Play(state, "blow"); Play(state, "blow"); Assert.That((state.ExhaustPile.Count(c => c.Id == "blow"), state.DiscardPile.Count(c => c.Id == "blow")), Is.EqualTo((1, 1)), "the copy leaves the fight");
        }
        [Test] public void CarrerillaDrawsMoreInALongTurn()
        { var state = Fight(HeroKind.Warrior, new[] { Card("m_carrerilla"), Card("m_carrerilla") }); Play(state, "m_carrerilla"); Assert.That(state.Hand.Count, Is.EqualTo(5)); Play(state, "filler"); Play(state, "filler"); Play(state, "m_carrerilla"); Assert.That(state.Hand.Count, Is.EqualTo(4)); }

        // ------------------------------------------------------------ reliquias
        [Test] public void LlaveFalsaOpensOneConditionPerTurn()
        {
            var state = Fight(HeroKind.Rogue, new[] { Card(ComboContent.LastAct), Card(ComboContent.TenthBell) }, new[] { Owned("false_key") }); Play(state, ComboContent.LastAct); Assert.That(Told(state, "false_key"), Is.True); Assert.That(1000 - state.EnemyHp, Is.EqualTo(80)); Assert.That(state.KeyReady, Is.False); Assert.That(CanPlay(state, ComboContent.TenthBell), Is.False); state.EndTurn(); Assert.That(state.KeyReady, Is.True);
        }
        [Test] public void LamparaOlvidadaBringsTheNextLinkToTheHand()
        { var state = Fight(HeroKind.Rogue, new[] { Card("r_el_plan") }, new[] { Owned("old_lamp") }); Play(state, "r_el_plan"); Assert.That(IndexOf(state, "t_la_infiltracion"), Is.GreaterThanOrEqualTo(0)); Play(state, "t_la_infiltracion"); Assert.That(IndexOf(state, "t_el_gran_golpe"), Is.GreaterThanOrEqualTo(0)); }
        [Test] public void RuedaPerpetuaPaysEveryShuffle()
        { var state = Deck(HeroKind.Warrior, Enumerable.Repeat(Filler(), 6).ToArray(), new[] { Owned("perpetual_wheel") }); state.EndTurn(); Assert.That((state.Mana, state.Hand.Count), Is.EqualTo((4, 6))); }
        [Test] public void CorazonDeCristalDoublesBothWays()
        {
            var foe = Dummy(intent: Hit(10)); var state = Fight(HeroKind.Warrior, new[] { Filler("blow", 0, 6), Card("m_mano_llena"), Filler("wall", 0, 0, 1) }, new[] { Owned("glass_heart") }, -1, foe); Play(state, "blow"); Assert.That(Lost(foe), Is.EqualTo(20), "(6 + 4) × 2"); Play(state, "wall"); state.EndTurn(); Assert.That(state.Hp, Is.EqualTo(100 - 2 * 5), "5 stopped, 5 through");
        }
        [Test] public void FenixDePapelReturnsTheFirstExhausted()
        { var state = Fight(HeroKind.Mage, new[] { Card("m_primer_deseo") }, new[] { Owned("paper_phoenix") }); Play(state, "m_primer_deseo"); Assert.That(IndexOf(state, "m_primer_deseo"), Is.GreaterThanOrEqualTo(0)); Play(state, "m_primer_deseo"); Assert.That(state.ExhaustPile.Count(c => c.Id == "m_primer_deseo"), Is.EqualTo(1)); }
        [Test] public void TerceraManoKeepsTheTwoRightmostCards()
        { var state = Fight(HeroKind.Warrior, new CardDefinition[0], new[] { Owned("third_hand") }); var last = state.Hand.Skip(3).ToArray(); state.EndTurn(); Assert.That(state.Hand.Take(2), Is.EqualTo(last)); Assert.That(state.Hand.Count, Is.EqualTo(7)); }
        [Test] public void OfrendaPreviaStartsWithAPower()
        { var state = Deck(HeroKind.Warrior, new[] { Card("wr_piel_acero") }.Concat(Enumerable.Repeat(Filler(), 8)).ToArray(), new[] { Owned("early_offering") }); Assert.That(state.ActivePowers.Single().Id, Is.EqualTo("wr_piel_acero")); Assert.That((state.Mana, state.CardsPlayedThisTurn), Is.EqualTo((3, 0))); Assert.That(Told(state, "offering"), Is.True); state.EndTurn(); Assert.That(state.Hand.Concat(state.DrawPile).Count(), Is.EqualTo(8)); }
        [Test] public void ArenaContadaLendsFiveTurns()
        {
            var foe = Dummy(intent: Hit(500)); var state = Fight(HeroKind.Warrior, new CardDefinition[0], new[] { Owned("counted_sand") }, -1, foe); for (var i = 0; i < 5; i++) { state.EndTurn(); Assert.That(state.Hp, Is.EqualTo(1)); Plan(foe, Hit(500)); } state.EndTurn(); Assert.That(state.Defeat, Is.True);
            var late = Fight(HeroKind.Warrior, new CardDefinition[0], new[] { Owned("counted_sand") }); for (var i = 0; i < 8; i++) { Plan(late.Target, Wait()); late.EndTurn(); } Plan(late.Target, Wait()); Assert.That((late.Turn, late.Hp), Is.EqualTo((9, 100))); late.EndTurn(); Assert.That(late.Hp, Is.EqualTo(92));
        }
        [Test] public void VendajeNegroMakesCardsCheaperWhenDying()
        { var state = Fight(HeroKind.Warrior, new[] { Filler("cost", 2) }, new[] { Owned("black_bandage") }, 50); Assert.That(state.CardCost(state.Hand[0]), Is.EqualTo(1)); var well = Fight(HeroKind.Warrior, new[] { Filler("cost", 2) }, new[] { Owned("black_bandage") }, 51); Assert.That(well.CardCost(well.Hand[0]), Is.EqualTo(2)); }
        [Test] public void CinturonDeCicatricesCarriesTheStrength()
        {
            var run = new RunState(HeroKind.Warrior, 5, EnemyRoster.Expanded); run.AcquireRelic(ComboContent.ScarBelt); var state = run.CreateCombat(new[] { Dummy() }); state.CarryStrength(9); run.AfterCombat(state); Assert.That(run.CarriedStrength, Is.EqualTo(10), "and the one she is born with"); run = RunState.FromSave(run.CreateSave()); Assert.That(run.CreateCombat(new[] { Dummy() }).Strength, Is.EqualTo(11));
            state.CarryStrength(500); run.AfterCombat(state); Assert.That(run.CarriedStrength, Is.EqualTo(510), "no ceiling");
        }
        [Test] public void AtlasElementalPaysEveryNewReaction()
        { var state = Fight(HeroKind.Mage, new[] { Element(ElementKind.Fire), Element(ElementKind.Water), Element(ElementKind.Fire), Element(ElementKind.Water) }, new[] { Owned("elemental_atlas") }); Play(state, "el0"); Play(state, "el1"); Assert.That((state.Mana, state.Hand.Count), Is.EqualTo((4, 4))); Play(state, "el0"); Play(state, "el1"); Assert.That(state.Mana, Is.EqualTo(4)); }
        [Test] public void QuintaesenciaKeepsTheElement()
        { var foe = Dummy(); var state = Fight(HeroKind.Mage, new[] { Element(ElementKind.Fire, 4), Element(ElementKind.Water), Element(ElementKind.Water) }, new[] { Owned("quintessence") }, -1, foe); Play(state, "el0"); Play(state, "el1"); Assert.That(foe.Statuses[StatusKind.Fire], Is.EqualTo(4)); Play(state, "el1"); Assert.That(Lost(foe), Is.EqualTo(48), "two Vapores of 6, twice as strong"); }
        [Test] public void GuantesDeCrupierPayAnEmptyPileOncePerTurn()
        { var state = Deck(HeroKind.Rogue, new[] { Card("r_cortar_la_baraja").WithInnate(), Filler(), Filler(), Filler(), Filler(), Filler() }, new[] { Owned("dealer_gloves") }); Assert.That(state.Mana, Is.EqualTo(3)); Play(state, "r_cortar_la_baraja"); Assert.That(state.Mana, Is.EqualTo(5)); }

        // ------------------------------------------------------------ lo que comparten
        [Test] public void TheListIsComplete()
        {
            Assert.That(ComboContent.Cards.GroupBy(c => c.ClassId).ToDictionary(g => g.Key, g => g.Count()), Is.EquivalentTo(new Dictionary<string, int> { ["warrior"] = 9, ["mage"] = 9, ["rogue"] = 9, ["neutral"] = 11 }));
            Assert.That((ComboContent.Relics.Count, ComboContent.Tokens.Count), Is.EqualTo((15, 8))); var ids = RunContent.Cards.Concat(ComboContent.Tokens).ToList(); Assert.That(ids.Select(c => c.Id).Distinct().Count(), Is.EqualTo(ids.Count)); Assert.That(ids.Select(c => c.Name).Distinct().Count(), Is.EqualTo(ids.Count));
            Assert.That(RunContent.Relics.Select(r => r.Name).Distinct().Count(), Is.EqualTo(RunContent.Relics.Count)); Assert.That(ComboContent.Cards.Any(c => ComboContent.IsToken(c.Id)), Is.False);
        }
        [Test] public void EveryUpgradeChangesSomething()
        {
            foreach (var card in ComboContent.Cards.Concat(ComboContent.Tokens).Where(c => c.Id != ComboContent.Seal))
            {
                var up = card.Upgrade(); Assert.That((up.Upgraded, up.Name, up.Kind, up.Rarity), Is.EqualTo((true, card.Name + "+", card.Kind, card.Rarity)));
                int Sum(CardDefinition c) => c.Effects.Sum(e => e.Commands.Sum(k => k.Amount.Count() + 100 * k.Times)); Assert.That((up.Cost, up.Damage.Value, up.Block, up.Draw, Sum(up)), Is.Not.EqualTo((card.Cost, card.Damage.Value, card.Block, card.Draw, Sum(card))), card.Id);
            }
        }
        [Test, OriginalOdds] public void OnlyTheMenuRunOffersThemAndNeverTheTokens()
        {
            var cards = new HashSet<string>(); var relics = new HashSet<string>();
            foreach (HeroKind hero in System.Enum.GetValues(typeof(HeroKind)))
                for (var seed = 1; seed <= 40; seed++)
                {
                    var original = new RunState(hero, seed); Assert.That(original.PickRewardCards("r" + seed, 30).All(o => !ComboContent.IsCard(o.Card.Id)), Is.True); Assert.That(original.RelicPool().All(r => !ComboContent.IsRelic(r.Id)), Is.True);
                    var run = new RunState(hero, seed, EnemyRoster.Expanded); foreach (var o in run.PickRewardCards("r" + seed, 40)) cards.Add(o.Card.Id); foreach (var r in run.RelicPool()) relics.Add(r.Id);
                }
            Assert.That(ComboContent.Cards.Select(c => c.Id), Is.SubsetOf(cards)); Assert.That(ComboContent.Relics.Select(r => r.Id), Is.SubsetOf(relics)); Assert.That(cards.Any(ComboContent.IsToken), Is.False);
        }
        [Test] public void RandomFightsHoldTogetherAndPreviewsNeverTouchThem()
        {
            var rng = new System.Random(9); var tags = ComboContent.Relics.Select(r => r.Tag).ToArray(); var pool = ComboContent.Cards.Concat(UniqueContent.Cards).ToArray(); var plays = 0; var seen = new HashSet<string>();
            for (var game = 0; game < 300; game++)
            {
                var hero = (HeroKind)(game % 3); var run = new RunState(hero, game + 1, EnemyRoster.Expanded); for (var f = 1; f < 1 + game % 4; f++) run.AdvanceFloor();
                for (var k = 0; k < 16; k++) { var c = rng.Next(4) == 0 ? pool[rng.Next(pool.Length)] : ComboContent.Cards[rng.Next(ComboContent.Cards.Count)]; if (rng.Next(4) == 0) c = c.Upgrade(); if (rng.Next(6) == 0) c = c.WithChroma(ChromaKind.Golden); run.AddCard(c); }
                for (var k = 0; k < 2; k++) { var a = rng.Next(run.Deck.Count); var b = rng.Next(run.Deck.Count); run.GainGold(5000); if (a != b && run.CardFusionBlock(a, b) == "") run.FuseCards(a, b); }
                for (var k = 0; k < 5; k++) run.AcquireRelic(tags[rng.Next(tags.Length)], rng.Next(3) == 0 ? ChromaKind.Golden : ChromaKind.None); while (run.NextChoice() != null) { }
                var state = run.CreateCombat(game % 5 == 0 ? run.GenerateBoss() : run.GenerateEnemies("g" + game), game);
                for (var step = 0; step < 260 && !state.Finished && state.Turn < 25; step++)
                {
                    Assert.That(state.Hand.Count, Is.LessThanOrEqualTo(CombatState.HandMaxSize)); Assert.That(state.Hp, Is.InRange((Big)1, state.Hero.MaxHp)); Assert.That(state.Mana, Is.GreaterThanOrEqualTo(0)); Assert.That(state.Hand.Distinct().Count(), Is.EqualTo(state.Hand.Count));
                    var all = state.Hand.Concat(state.DrawPile).Concat(state.DiscardPile).Concat(state.ExhaustPile).ToList(); Assert.That(all.Distinct().Count(), Is.EqualTo(all.Count), "no card is in two places");
                    var options = Enumerable.Range(0, state.Hand.Count).Where(state.CanPlay).ToArray(); var alive = Enumerable.Range(0, state.Enemies.Count).Where(i => state.Enemies[i].Alive).ToArray();
                    if (options.Length == 0 || rng.Next(14) == 0) { state.EndTurn(); foreach (var e in state.UniqueEvents) seen.Add(e.Kind); continue; }
                    var index = options[rng.Next(options.Length)]; var target = alive[rng.Next(alive.Length)];
                    string Of(CombatState s) => s.Hp + "|" + s.Mana + "|" + s.Block + "|" + s.Strength + "|" + string.Join(",", s.Enemies.Select(e => e.Hp + ":" + e.Block + ":" + string.Join("/", e.Statuses.Active.Select(k => k + "" + e.Statuses[k])))) + "|" + string.Join(",", s.Hand.Select(c => c.Id + c.Cost + c.Damage.Value)) + "|" + s.DrawCount + "|" + s.DiscardCount + "|" + s.ExhaustedCount;
                    var before = Of(state); var preview = state.Clone(); var shown = preview.Play(index, target); Assert.That(Of(state), Is.EqualTo(before), "the preview is a copy");
                    var real = state.Play(index, target); Assert.That(real.Success, Is.EqualTo(shown.Success)); if (!real.Success) { state.EndTurn(); continue; }
                    plays++; Assert.That(Of(state), Is.EqualTo(Of(preview)), "the play does what the preview said"); foreach (var e in state.UniqueEvents) seen.Add(e.Kind);
                }
                if (state.Victory) { run.AfterCombat(state); RunState.FromSave(run.CreateSave()); }
            }
            Assert.That(plays, Is.GreaterThan(2000)); Assert.That(new[] { "chain", "streak", "coin_heads", "coin_tails", "false_key", "phoenix", "deja_vu", "win_seals", "win_dawn", "blood_coin", "shared_pain", "wish", "mirror" }, Is.SubsetOf(seen), string.Join(", ", seen.OrderBy(k => k)));
        }
    }
}
