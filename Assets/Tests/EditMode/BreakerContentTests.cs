using System.Collections.Generic;
using System.Linq;
using LastWish.Domain;
using NUnit.Framework;
using static LastWish.Tests.StrategyContentTests;
namespace LastWish.Tests
{
    /// <summary>The second lot of cards and relics made to break the game (Domain BreakerContent; user, 2026-12-25): the Multi, mana without a ceiling, cards that get better, equal cards
    /// that melt, luck and Críticos, gold, maximum life, what is given up, and the big card each older strategy was missing.</summary>
    public sealed class BreakerContentTests
    {
        private static CardDefinition C(string id) => RunContent.CardById(id) ?? BreakerContent.Tokens.Single(c => c.Id == id);
        private static CardDefinition Hit(int damage = 10, int cost = 0) => new CardDefinition("hit", "Golpe", cost, damage, 0, kind: CardKind.Attack);
        private static CardDefinition Guard(int block = 10) => new CardDefinition("guard", "Guardia", 0, 0, block, kind: CardKind.Skill);
        private static CombatState Go(HeroKind hero, params CardDefinition[] cards) => Fight(hero, cards);
        private static Big Loss(CombatState s, int enemy = 0) => s.Enemies[enemy].MaxHp - s.Enemies[enemy].Hp;
        private static void Mana(CombatState s, int mana) => Set(s, "Mana", mana);
        private static void Strong(CombatState s, int strength) => s.CarryStrength(strength);
        private sealed class Purse : IGoldPurse
        {
            public Big Gold { get; private set; } public int Percent; public Purse(Big gold, int percent = 0) { Gold = gold; Percent = percent; }
            public Big GainGold(Big amount) { Gold += amount; var more = Gold * Percent / 100; Gold += more; return more; }
            public bool Spend(Big amount) { if (amount > Gold) return false; Gold -= amount; return true; }
        }
        private static CombatState Rich(CombatState s, int gold, int interest = 0) { s.UsePurse(new Purse(gold, interest)); return s; }

        // ------------------------------------------------------------------ el Multi
        [Test] public void TheMultiAddsFirstMultipliesAfterAndEndsWithTheTurn()
        {
            var s = Go(HeroKind.Warrior, C("m_diapason"), C("m_diapason"), C("m_al_cuadrado"), Hit(16)); Assert.That(s.MultiNow, Is.EqualTo(100));
            Play(s, "m_diapason"); Play(s, "m_diapason"); Assert.That(s.MultiNow, Is.EqualTo(300)); Play(s, "m_al_cuadrado"); Assert.That(s.MultiNow, Is.EqualTo(900));
            Assert.That(s.CardBonuses(s.Hand[IndexOf(s, "hit")]).damage + 16, Is.EqualTo(180), "the card says what it will do"); Assert.That(s.BlowAgainst(s.Hand[IndexOf(s, "hit")], 0), Is.EqualTo(180));
            Play(s, "hit"); Assert.That(Loss(s), Is.EqualTo(180), "16 and the 4 of the Guerrera, by nine: the example of the design");
            Assert.That(s.LastPlay.CastMulti, Is.EqualTo(new[] { (Big)100 }), "it struck with ×9 and took all of it"); s.EndTurn(); Assert.That(s.MultiNow, Is.EqualTo(100)); Assert.That(s.MultiPeak, Is.EqualTo(900));
        }
        [Test] public void AlCuadradoDeDiamanteIsTheSixThousandOfTheDesign()
        {
            var s = Go(HeroKind.Warrior, C("m_diapason"), C("m_diapason"), C("m_al_cuadrado").WithChroma(ChromaKind.Diamond), Hit(16));
            Play(s, "m_diapason"); Play(s, "m_diapason"); Play(s, "m_al_cuadrado"); Assert.That(s.MultiNow, Is.EqualTo(656100)); Assert.That(s.ExhaustPile.Any(c => c.Id == "m_al_cuadrado"), Is.True);
        }
        [Test] public void OnlyHerAtaquesCarryTheMulti()
        {
            var bolt = new CardDefinition("bolt", "Rayo", 0, 0, 0, effects: new[] { new EffectLayer(EffectCondition.Always, 0, commands: new[] { new CardCommand(CommandKind.RawHit, 10) }) }, kind: CardKind.Skill);
            var s = Fight(HeroKind.Warrior, new[] { C("m_diapason"), bolt, Guard(), Hit(6) }, With("spiked_gauntlet")); Play(s, "m_diapason"); Play(s, "bolt"); Assert.That(Loss(s), Is.EqualTo(10)); Play(s, "guard"); Assert.That(s.Block, Is.EqualTo(14));
            Play(s, "hit"); Assert.That(Loss(s), Is.EqualTo(30));
        }
        [Test] public void WhatARelicThrowsInTheMiddleOfAnAtaqueDoesNotCarryIt()
        {
            var cut = new CardDefinition("cut", "Corte", 0, 6, 0, effects: new[] { new EffectLayer(EffectCondition.Always, 6, commands: new[] { new CardCommand(CommandKind.LoseHp, 2) }) }, kind: CardKind.Attack);
            var s = Fight(HeroKind.Warrior, new[] { C("m_diapason"), cut }, With("spiked_gauntlet")); Play(s, "m_diapason"); Play(s, "cut"); Assert.That(Loss(s), Is.EqualTo(2 * (6 + 4) + 8), "the gauntlet hits for its own 8");
        }
        [Test] public void CrescendoCountsItselfAndTheAttacksBefore()
        { var s = Go(HeroKind.Rogue, Hit(1), Hit(1), C("a_crescendo")); Play(s, "hit"); Play(s, "hit"); Play(s, "a_crescendo"); Assert.That(s.MultiNow, Is.EqualTo(400)); }
        [Test] public void OnlyTheFirstAtaqueHasTheMulti()
        {
            var s = Go(HeroKind.Warrior, C("m_diapason").Upgrade(), Hit(8), Hit(8), Hit(8), Guard()); Play(s, "m_diapason"); Assert.That((s.MultiNow, s.MultiAfterAttack), Is.EqualTo(((Big)300, (Big)100)));
            Play(s, "guard"); Assert.That(s.MultiNow, Is.EqualTo(300), "only the Ataques do"); var bare = Go(HeroKind.Warrior, Hit(8)); var blow = bare.BlowAgainst(bare.Hand[IndexOf(bare, "hit")], 0); var lost = (Big)0;
            foreach (var (force, left) in new[] { (300, 100), (100, 100), (100, 100) })
            {
                Assert.That(s.BlowAgainst(s.Hand[IndexOf(s, "hit")], 0), Is.EqualTo(blow * force / 100), "the card says what it will do"); Play(s, "hit"); lost += blow * force / 100;
                Assert.That((Loss(s), s.MultiNow), Is.EqualTo((lost, (Big)left)));
            }
            // raising it again pays for one more
            s = Go(HeroKind.Warrior, C("m_diapason"), Hit(8), C("m_diapason"), Hit(8)); foreach (var _ in new[] { 1, 2 }) { Play(s, "m_diapason"); Assert.That(s.MultiNow, Is.EqualTo((Big)200)); Play(s, "hit"); Assert.That(s.MultiNow, Is.EqualTo((Big)100)); }
            Assert.That(Loss(s), Is.EqualTo(blow * 4));
        }
        [Test] public void ACardThatIsCastTwiceSpendsItOnceAndWhatItRaisesStays()
        {
            var s = Go(HeroKind.Warrior, C("m_diapason"), C("m_diapason"), Hit(8).WithChroma(ChromaKind.Golden)); Play(s, "m_diapason"); Play(s, "m_diapason"); Play(s, "hit"); Assert.That(s.LastPlay.Casts, Is.EqualTo(2));
            var bare = Go(HeroKind.Warrior, Hit(8).WithChroma(ChromaKind.Golden)); Play(bare, "hit"); Assert.That((Loss(s), s.MultiNow), Is.EqualTo((Loss(bare) * 3, (Big)100)), "both casts are the same Ataque");
            s = Go(HeroKind.Warrior, C("m_diapason"), C("m_diapason"), C("a_crescendo")); Play(s, "m_diapason"); Play(s, "m_diapason"); Play(s, "a_crescendo"); Assert.That(s.MultiNow, Is.EqualTo((Big)200), "the ×3 is gone, and the one it adds afterwards stays");
        }
        [Test] public void WithTheHeldNoteTheAtaquesDoNotSpendIt()
        { var s = Go(HeroKind.Warrior, C("m_nota_sostenida"), C("m_diapason"), Hit(), Hit()); foreach (var id in new[] { "m_nota_sostenida", "m_diapason", "hit", "hit" }) Play(s, id); Assert.That((s.MultiNow, s.MultiAfterAttack), Is.EqualTo(((Big)200, (Big)200))); }
        [Test] public void TheHeldNoteOnlyLosesHalf()
        { var s = Go(HeroKind.Warrior, C("m_nota_sostenida"), C("m_diapason"), C("m_diapason"), C("m_diapason")); foreach (var id in new[] { "m_nota_sostenida", "m_diapason", "m_diapason", "m_diapason" }) Play(s, id); s.EndTurn(); Assert.That(s.MultiNow, Is.EqualTo(200)); s.EndTurn(); Assert.That(s.MultiNow, Is.EqualTo(100)); }
        [Test] public void EverythingCountsForOneCard()
        {
            var all = new CardDefinition("all", "Todo", 0, 0, 5, effects: new[] { new EffectLayer(EffectCondition.Always, 0, 5, commands: new[] { new CardCommand(CommandKind.Poison, 3), new CardCommand(CommandKind.Soldiers, 2), new CardCommand(CommandKind.Charge, 4), new CardCommand(CommandKind.Heal, 6), new CardCommand(CommandKind.Bribe, 7) }) }, kind: CardKind.Skill);
            var s = Fight(HeroKind.Warrior, new[] { C("m_diapason"), C("m_diapason"), C("m_todo_cuenta"), all, all }, null, 50); Rich(s, 0); Play(s, "m_diapason"); Play(s, "m_diapason"); Play(s, "m_todo_cuenta"); Assert.That(s.EverythingLeft, Is.EqualTo(1));
            Assert.That(s.PreviewBlock(s.Hand[IndexOf(s, "all")]), Is.EqualTo(27)); Play(s, "all");
            Assert.That((s.Block, s.Enemies[0].Statuses[StatusKind.Poison], s.Soldiers, s.ChargeNow, s.Hp, s.Gold), Is.EqualTo(((Big)39, (Big)9, (Big)6, (Big)12, (Big)68, (Big)21)));
            Play(s, "all"); Assert.That(s.Block, Is.EqualTo(39 + 9), "only the next one");
        }
        [Test] public void PalancaUltimoAsaltoAndCorona()
        {
            var s = Fight(HeroKind.Warrior, new[] { C("wr_palanca"), C("wr_ultimo_asalto") }, null, 20); Mana(s, 9); Strong(s, 12); Play(s, "wr_palanca"); Assert.That(s.MultiNow, Is.EqualTo(300));
            var face = s.CardBonuses(s.Hand[IndexOf(s, "wr_ultimo_asalto")]).damage + 10; Play(s, "wr_ultimo_asalto"); Assert.That((s.MultiNow, s.MultiPeak), Is.EqualTo(((Big)100, (Big)1100))); Assert.That(Loss(s), Is.EqualTo(11 * (10 + 4 + 12))); Assert.That(face, Is.EqualTo(Loss(s)));
            var w = Go(HeroKind.Warrior, C("wr_corona_de_heridas"), CombatState.StatusCard("status_herida"), CombatState.StatusCard("status_herida")); Play(w, "wr_corona_de_heridas"); Assert.That(w.MultiNow, Is.EqualTo(100)); Assert.That(Loss(w), Is.EqualTo(3 * 16));
        }
        [Test] public void EcuacionSpendsTheManaAndDoublesFromFour()
        { var s = Go(HeroKind.Mage, C("mg_ecuacion")); Mana(s, 3); Play(s, "mg_ecuacion"); Assert.That((s.MultiNow, s.Mana), Is.EqualTo(((Big)400, (Big)0))); s = Go(HeroKind.Mage, C("mg_ecuacion")); Mana(s, 5); Play(s, "mg_ecuacion"); Assert.That(s.MultiNow, Is.EqualTo(1200)); }
        [Test] public void EveryReactionOfTheChainMultipliesAndTheMultiReachesThem()
        {
            var s = Go(HeroKind.Mage, C("m_diapason"), C("mg_reaccion_en_cadena"), Element(ElementKind.Fire), Element(ElementKind.Water)); Play(s, "m_diapason"); Play(s, "mg_reaccion_en_cadena"); Play(s, "el0"); Play(s, "el1");
            Assert.That(Loss(s), Is.EqualTo(2 * 2 * 4), "Vapor: twice the stacks, by the Multi of ×2"); Assert.That(s.MultiNow, Is.EqualTo(400));
            var plain = Go(HeroKind.Mage, C("m_diapason"), Element(ElementKind.Fire), Element(ElementKind.Water)); Play(plain, "m_diapason"); Play(plain, "el0"); Play(plain, "el1"); Assert.That(Loss(plain), Is.EqualTo(8));
        }
        [Test] public void CompasCountsCombosAndRemateSquaresTheMulti()
        {
            var combo = C("r_remate"); var s = Go(HeroKind.Rogue, C("r_compas"), C("m_diapason"), C("m_diapason"), combo); Play(s, "r_compas"); Play(s, "m_diapason"); Play(s, "m_diapason");
            Assert.That(s.BlowAgainst(s.Hand[IndexOf(s, "r_remate")], 0), Is.EqualTo(9 * 16)); Play(s, "r_remate"); Assert.That(Loss(s), Is.EqualTo(9 * 16)); Assert.That(s.MultiNow, Is.EqualTo(200), "the ×3 is gone, and Compás adds one for the Combo");
        }
        [Test] public void TheRelicsOfTheMulti()
        {
            var s = Fight(HeroKind.Warrior, new[] { C("m_diapason"), C("m_diapason"), C("m_diapason"), C("m_diapason") }, With("times_sign")); for (var i = 0; i < 4; i++) Play(s, "m_diapason"); Assert.That(s.MultiNow, Is.EqualTo(1600));
            s = Fight(HeroKind.Warrior, new[] { Hit() }, With("metronome")); Assert.That(s.MultiNow, Is.EqualTo(200)); s.EndTurn(); Assert.That(s.MultiNow, Is.EqualTo(200));
            s = Fight(HeroKind.Warrior, new[] { C("m_diapason"), C("m_diapason"), C("m_diapason"), C("m_diapason"), Guard(6) }, With("loudspeaker")); for (var i = 0; i < 4; i++) Play(s, "m_diapason"); var card = s.Hand[IndexOf(s, "guard")];
            Assert.That(s.CardBonuses(card).block + 6, Is.EqualTo(30)); Play(s, "guard"); Assert.That(s.Block, Is.EqualTo(30), "at ×5 the shields come out at ×3");
        }
        [Test] public void AHeldBlowKeepsItsMultiAsCarga()
        { var s = Go(HeroKind.Warrior, C("m_diapason"), C("wr_contener_el_brazo"), Hit(6)); Play(s, "m_diapason"); Play(s, "wr_contener_el_brazo"); Play(s, "hit"); Assert.That((s.ChargeNow, Loss(s)), Is.EqualTo(((Big)20, (Big)0))); }

        // ------------------------------------------------------------------ maná
        [Test] public void TheManaOfTheDesignExample()
        {
            var s = Fight(HeroKind.Mage, new[] { C("mg_reactor"), C("mg_sobrecarga"), C("mg_rayo_de_mana") }, With("burnt_abacus")); Assert.That(s.Mana, Is.EqualTo(20)); Play(s, "mg_reactor"); Play(s, "mg_sobrecarga"); Assert.That(s.Mana, Is.EqualTo(38));
            Play(s, "mg_rayo_de_mana"); Assert.That(Loss(s), Is.EqualTo(8 * 37 + 8), "and the 8 of the Mago"); s.EndTurn(); Assert.That(s.Mana, Is.EqualTo(74 + 2));
        }
        [Test] public void TheReactorAloneIsThreeNineTwentyOne()
        { var s = Go(HeroKind.Mage, C("mg_reactor")); Play(s, "mg_reactor"); Mana(s, 3); s.EndTurn(); Assert.That(s.Mana, Is.EqualTo(9)); s.EndTurn(); Assert.That(s.Mana, Is.EqualTo(21)); s.EndTurn(); Assert.That(s.Mana, Is.EqualTo(45)); }
        [Test] public void CondensarFundirAndTheRelicsOfMana()
        {
            var s = Go(HeroKind.Mage, Element(ElementKind.Fire, 12), C("mg_condensar")); Play(s, "el0"); Mana(s, 0); Play(s, "mg_condensar"); Assert.That((s.Mana, s.Enemies[0].Statuses[StatusKind.Fire]), Is.EqualTo(((Big)3, (Big)0)));
            var w = Go(HeroKind.Warrior, Guard(23), C("e_fundir_el_escudo")); Play(w, "guard"); Mana(w, 0); Play(w, "e_fundir_el_escudo"); Assert.That((w.Mana, w.Block), Is.EqualTo(((Big)3, (Big)0)));
            var c = Fight(HeroKind.Mage, new[] { Hit(5, 6), Hit(5, 6) }, With("copper_coil")); Mana(c, 12); Play(c, "hit"); Assert.That(c.ManaMaximum, Is.EqualTo(3)); Play(c, "hit"); Assert.That(c.ManaMaximum, Is.EqualTo(4));
            var l = Fight(HeroKind.Mage, new[] { Hit(5) }, With("lemon_cell")); l.EndTurn(); Assert.That(l.AttackBonusNow, Is.EqualTo(8 + 3));
        }
        [Test] public void TheBrimmingCupDoublesOnlyThatPlay()
        {
            var s = Fight(HeroKind.Warrior, new[] { Hit(5), C("m_diapason") }, With("brimming_cup")); Mana(s, 4); var card = s.Hand[IndexOf(s, "hit")]; Play(s, "hit"); Assert.That(Loss(s), Is.EqualTo(14)); Assert.That(s.DiscardPile.Contains(card), Is.True, "the card is the one it was");
            Play(s, "m_diapason"); Assert.That(s.MultiNow, Is.EqualTo(300)); Mana(s, 3); s = Fight(HeroKind.Warrior, new[] { Hit(5) }, With("brimming_cup")); Play(s, "hit"); Assert.That(Loss(s), Is.EqualTo(9));
        }
        [Test] public void InvocarGivesASpellOfAsManyStarsAsMana()
        {
            var s = Go(HeroKind.Mage, C("mg_invocar_hechizo")); Mana(s, 4); Play(s, "mg_invocar_hechizo"); var made = s.Hand.Last(); Assert.That((made.Rarity, made.ClassId, s.CardCost(made)), Is.EqualTo((4, "mage", (Big)0)));
            s = Go(HeroKind.Mage, C("mg_invocar_hechizo")); Mana(s, 6); Play(s, "mg_invocar_hechizo"); Assert.That((s.Hand.Last().Rarity, s.Hand.Last().Chroma), Is.EqualTo((5, ChromaKind.Golden)));
        }
        [Test] public void TheMultiOnCreditLooksAtTheDebt()
        { var s = Go(HeroKind.Mage, C("mg_multi_a_credito"), C("mg_bancarrota"), Hit(1, 8)); Play(s, "mg_multi_a_credito"); Play(s, "mg_bancarrota"); Play(s, "hit"); Assert.That(s.ManaOwed, Is.EqualTo(6)); s.EndTurn(); Assert.That(s.MultiNow, Is.EqualTo(400)); }
        [Test] public void PrecioInfladoTriplesTheNumbersAndDoublesTheCost()
        { var s = Go(HeroKind.Warrior, C("m_precio_inflado"), Hit(7, 2)); Play(s, "m_precio_inflado"); if (s.Pick != null) s.Choose(s.Pick.Options.ToList().FindIndex(c => c.Id == "hit")); var hit = s.Hand[IndexOf(s, "hit")]; Assert.That((hit.Damage.Value, hit.Cost), Is.EqualTo(((Big)21, 4))); }

        // ------------------------------------------------------------------ cards that get better
        [Test] public void SevenDollsAreTheOnesOfTheDesign()
        {
            var s = Go(HeroKind.Mage, C(BreakerContent.Doll)); Mana(s, 9); Big sum = 0; var dex = 1;   // the Mago has 1 of Destreza
            for (var k = 0; k < 7; k++) { var doll = s.Hand[IndexOf(s, BreakerContent.Doll)]; Assert.That(doll.Block, Is.EqualTo(5 << k)); sum += doll.Block + dex; Play(s, BreakerContent.Doll); }
            Assert.That(sum, Is.EqualTo(635 + 7)); Assert.That(s.Block, Is.EqualTo(2 * sum)); Assert.That(IndexOf(s, BreakerContent.Doll), Is.EqualTo(-1)); Assert.That(s.DiscardPile.Count(c => c.Id == BreakerContent.Doll), Is.EqualTo(1), "only the first one is in the deck");
        }
        [Test] public void ADollThatIsNotPlayedLeaves()
        { var s = Go(HeroKind.Mage, C(BreakerContent.Doll)); Play(s, BreakerContent.Doll); s.EndTurn(); Assert.That(s.ExhaustPile.Count(c => c.Id == BreakerContent.Doll), Is.EqualTo(1)); }
        [Test] public void TheCuckooEggMakesWhatIsBornGolden()
        {
            var s = Fight(HeroKind.Rogue, new[] { C(BreakerContent.Doll), C(StrategyContent.CheapCopy), Hit() }, With("cuckoo_egg")); Play(s, BreakerContent.Doll); Assert.That(s.Hand.Single(c => c.Id == BreakerContent.Doll).Chroma, Is.EqualTo(ChromaKind.Golden));
            Play(s, "hit"); Play(s, StrategyContent.CheapCopy); Assert.That(s.Hand.Single(c => c.Id == "hit").Chroma, Is.EqualTo(ChromaKind.Golden)); Play(s, BreakerContent.Doll); Assert.That(s.Hand.Count(c => c.Id == BreakerContent.Doll), Is.EqualTo(2), "each cast leaves one");
        }
        [Test] public void ThePupBecomesTheWolfAndTheWolfFenrirForTheRestOfTheRun()
        {
            var run = new RunState(HeroKind.Warrior, 5, EnemyRoster.Expanded); run.AddCard(C(BreakerContent.Pup).WithInnate()); var at = run.Deck.Count - 1;
            CombatState Next(int foes) => run.CreateCombat(Enumerable.Range(0, foes).Select(i => Dummy("e" + i, 5)).Concat(new[] { Dummy("big", 9000) }).ToArray());
            var s = Next(3); s.Invincible = true; var turns = 0; for (var i = 0; i < 3; i++) { Mana(s, 3); if (IndexOf(s, BreakerContent.Pup) < 0) { Assert.That(turns++, Is.LessThan(60), string.Join(" ", s.Hand.Concat(s.DrawPile).Concat(s.DiscardPile).Select(c => c.Id))); s.EndTurn(); i--; continue; } Play(s, BreakerContent.Pup, i); }
            Assert.That(s.DiscardPile.Concat(s.Hand).Concat(s.DrawPile).Count(c => c.Id == BreakerContent.Wolf), Is.EqualTo(1), "in the same fight"); run.AfterCombat(s); Assert.That((run.Deck[at].Id, run.Deck[at].Growth), Is.EqualTo((BreakerContent.Wolf, 3))); Assert.That(run.LastGrown.Id, Is.EqualTo(BreakerContent.Wolf));
            s = Next(5); s.Invincible = true; while (s.Enemies.Count(e => e.Alive) > 1) { Mana(s, 3); Assert.That(turns++, Is.LessThan(120), string.Join(" ", s.Hand.Concat(s.DrawPile).Concat(s.DiscardPile).Select(c => c.Id))); if (IndexOf(s, BreakerContent.Wolf) >= 0) Play(s, BreakerContent.Wolf, s.Enemies.ToList().FindIndex(e => e.Alive)); else if (IndexOf(s, BreakerContent.Fenrir) >= 0) break; else s.EndTurn(); }
            run.AfterCombat(s); Assert.That(run.Deck[at].Id, Is.EqualTo(BreakerContent.Fenrir)); Assert.That(run.Deck[at].Growth, Is.GreaterThanOrEqualTo(8)); Assert.That(run.Deck[at].Damage.Value, Is.EqualTo(12 * run.Deck[at].Growth));
            var loaded = RunState.FromSave(run.CreateSave()).Deck[at]; Assert.That((loaded.Id, loaded.Growth, loaded.Damage.Value), Is.EqualTo((BreakerContent.Fenrir, run.Deck[at].Growth, run.Deck[at].Damage.Value)));
            Assert.That(run.Deck[at].Upgrade().Damage.Value, Is.EqualTo(16 * run.Deck[at].Growth));
        }
        [Test] public void TheSparkLearnsForeverAndAtTwentyIsWise()
        {
            var run = new RunState(HeroKind.Mage, 5, EnemyRoster.Expanded); run.AddCard(C(BreakerContent.Spark).WithGrowth(18).WithExtraDamageForTests(18).WithInnate().WithChroma(ChromaKind.Golden)); var at = run.Deck.Count - 1; var s = run.CreateCombat(new[] { Dummy(), Dummy("f") });
            Play(s, BreakerContent.Spark); Assert.That(Loss(s), Is.EqualTo(2 * (21 + 8))); run.AfterCombat(s); Assert.That((run.Deck[at].Id, run.Deck[at].Damage.Value, run.Deck[at].Growth), Is.EqualTo((BreakerContent.WiseSpark, (Big)23, 20)));
            s = run.CreateCombat(new[] { Dummy(), Dummy("f") }); Play(s, BreakerContent.WiseSpark); Assert.That((Loss(s), Loss(s, 1), s.LastPlay.Casts), Is.EqualTo(((Big)(3 * 31), (Big)(3 * 31), 3)), "golden, and once more because it is wise"); run.AfterCombat(s); Assert.That(run.Deck[at].Damage.Value, Is.EqualTo(26));
        }
        [Test] public void ThePetBookAsksForHalf()
        { Assert.That((BreakerContent.KillsFor(BreakerContent.Pup, true), BreakerContent.KillsFor(BreakerContent.Wolf, true), BreakerContent.CastsFor(true)), Is.EqualTo((2, 5, 10))); Assert.That((BreakerContent.KillsFor(BreakerContent.Pup, false), BreakerContent.KillsFor(BreakerContent.Wolf, false)), Is.EqualTo((3, 8))); }
        [Test] public void TheSmithyHammersTheLeftmostCardWithoutACeiling()
        {
            var s = Deck(HeroKind.Warrior, Enumerable.Repeat(0, 5).Select(_ => Hit(9)).Concat(new[] { C("wr_herreria_ambulante").WithInnate() }).ToArray(), With("upside_candle")); Play(s, "wr_herreria_ambulante"); s.EndTurn(); Assert.That(s.Hand[0].Damage.Value, Is.EqualTo(12)); s.EndTurn();
            Assert.That(s.Hand[0].Damage.Value, Is.EqualTo(16)); s.EndTurn(); Assert.That(s.Hand[0].Damage.Value, Is.EqualTo(21));
        }
        [Test] public void AscensionGivesEveryCardAStar()
        {
            var s = Go(HeroKind.Warrior, C("m_ascension"), C("a_punio"), C("a_tajo"), C("wr_berserker")); var before = s.Hand.Select(c => c.Id).ToList(); before.Remove("m_ascension"); Play(s, "m_ascension"); Assert.That(before.Contains("wr_berserker"), Is.True);
            Assert.That(s.Hand.Single(c => c.Id == "wr_berserker").Chroma, Is.EqualTo(ChromaKind.Golden)); for (var i = 0; i < before.Count; i++) if (RunContent.CardById(before[i]) is CardDefinition was && was.Rarity < 5) Assert.That(s.Hand[i].Rarity, Is.EqualTo(was.Rarity + 1), was.Id);
        }
        [Test] public void TheChimeraKeepsWhatItEatsAndTheDeckLosesIt()
        {
            var run = new RunState(HeroKind.Warrior, 5, EnemyRoster.Expanded); run.AcquireRelic(BreakerContent.StoneStomach); run.AddCard(C(BreakerContent.Chimera).WithInnate()); run.AddCard(C("wr_corte_sangriento").WithInnate()); var cards = run.Deck.Count; var at = cards - 2;
            var s = run.CreateCombat(new[] { Dummy() }); Play(s, BreakerContent.Chimera); Assert.That(s.Pick.Kind, Is.EqualTo(CommandKind.Devour)); var food = s.Pick.Options.ToList().FindIndex(c => c.Id == "wr_corte_sangriento"); var eaten = s.Pick.Options[food]; s.Choose(food);
            Assert.That(s.GoneForever, Is.EqualTo(new[] { cards - 1 })); Assert.That((s.Strength, s.DexterityNow), Is.EqualTo(((Big)2, (Big)5)), "the stomach feeds her at once, and she was born with one"); run.AfterCombat(s);
            Assert.That(run.Deck.Count, Is.EqualTo(cards - 1)); Assert.That(run.Deck.Any(c => c.Id == "wr_corte_sangriento"), Is.False); var beast = run.Deck[at]; Assert.That(beast.Id, Is.EqualTo(BreakerContent.Chimera)); Assert.That(beast.Damage.Value, Is.EqualTo(10 + eaten.Damage.Value));
            Assert.That(beast.Effects.Count, Is.GreaterThan(1), "and its effects"); Assert.That(run.StomachBonus, Is.EqualTo(1)); var loaded = RunState.FromSave(run.CreateSave()); Assert.That(loaded.StomachBonus, Is.EqualTo(1)); Assert.That(loaded.Deck[at].Effects.Count, Is.EqualTo(beast.Effects.Count));
            var next = run.CreateCombat(new[] { Dummy() }); Assert.That(next.Strength, Is.EqualTo(2));
        }
        [Test] public void ColadaMeltsTheHandIntoTheDevastator()
        {
            var s = Go(HeroKind.Warrior, C("wr_colada_de_acero"), Hit(7), Hit(8), Guard(6)); Play(s, "wr_colada_de_acero"); var one = s.Hand.Single(); Assert.That((one.Id, one.Damage.Value, one.Block, one.Cost), Is.EqualTo((BreakerContent.Devastator, (Big)30, (Big)12, 0)));
            Assert.That(s.ExhaustPile.Count, Is.EqualTo(4)); Play(s, BreakerContent.Devastator); Assert.That((Loss(s), s.Block), Is.EqualTo(((Big)34, (Big)16))); Assert.That(s.DiscardPile.Any(c => c.Id == BreakerContent.Devastator), Is.True);
        }
        [Test] public void TheExerciseBookTrainsTheBasicCards()
        { var run = new RunState(HeroKind.Warrior, 5, EnemyRoster.Expanded); run.AcquireRelic(BreakerContent.ExerciseBook); var s = run.CreateCombat(new[] { Dummy() }); run.AfterCombat(s); run.AfterCombat(s); Assert.That(run.Deck.First(c => c.Id == "espadazo_base").Damage.Value, Is.EqualTo(8)); Assert.That(run.Deck.First(c => c.Id == "bloqueo_base").Block, Is.EqualTo(7)); }

        // ------------------------------------------------------------------ dos en una
        [Test] public void EqualCardsMeltAgainAndAgain()
        {
            var s = Go(HeroKind.Rogue, C("r_dos_en_una"), Hit(12), Hit(12), Hit(12), Hit(12)); Play(s, "r_dos_en_una"); var one = s.Hand.Single(c => c.Id == "hit"); Assert.That((one.Damage.Value, one.NumberScale), Is.EqualTo(((Big)108, (Big)900)));
        }
        [Test] public void TheMasterpieceOfTheDesignIsThreeHundredAndTwentyFour()
        {
            var s = Deck(HeroKind.Rogue, new[] { C("r_dos_en_una"), C("r_obra_maestra"), Hit(12) }.Select(c => c.WithInnate()).Concat(Enumerable.Range(0, 7).Select(i => Filler("f" + i, 1, 0, 3).WithInnate())).ToArray(), With("silent_boots", "spyglass", "energy_stone", "thick_glasses"));
            Play(s, "r_dos_en_una"); Assert.That(s.Hand.Count, Is.EqualTo(9)); Play(s, "r_obra_maestra"); s.Choose(s.Pick.Options.ToList().FindIndex(c => c.Id == "hit")); var best = s.Hand.OrderByDescending(c => c.Damage.Value).First();
            Assert.That(best.Damage.Value, Is.EqualTo(12 * 27)); Assert.That(s.CardCost(best), Is.EqualTo(0));
        }
        [Test] public void GlueDominoAndThePress()
        {
            var g = Deck(HeroKind.Mage, Enumerable.Repeat(0, 5).Select(_ => Hit(4)).ToArray(), With("glue_pot")); Assert.That(g.Hand.Count(c => c.Id == "hit" && c.Damage.Value == 8), Is.EqualTo(1)); Assert.That(g.Hand.Count, Is.EqualTo(4));
            var s = Go(HeroKind.Rogue, C(BreakerContent.Domino)); Play(s, BreakerContent.Domino); Assert.That(s.DiscardPile.Count(c => c.Id == BreakerContent.Domino), Is.EqualTo(2));
            s = Go(HeroKind.Rogue, C("r_plancha_de_imprenta"), Hit()); Play(s, "r_plancha_de_imprenta"); if (s.Pick != null) s.Choose(s.Pick.Options.ToList().FindIndex(c => c.Id == "hit")); Assert.That((s.Hand.Count(c => c.Id == "hit"), s.DrawPile.Count(c => c.Id == "hit")), Is.EqualTo((2, 3))); Assert.That(s.DrawPile.Where(c => c.Id == "hit").All(s.IsForged), Is.True);
        }

        // ------------------------------------------------------------------ luck
        [Test] public void TheSureCritsOfTheDesign()
        {
            var hero = HeroDefinition.OriginalFor(HeroKind.Rogue).WithBonuses(0, 0, 0, 182);   // 190 of Suerte, and the 10 of the Dama
            CombatState With200(params string[] tags) => new CombatState(hero, new[] { C("r_dama_de_la_suerte"), Hit(4) }.Select(c => c.WithInnate()).Concat(Enumerable.Range(0, 9).Select(i => Filler())), 3, -1, new[] { Dummy() }, relics: With(tags));
            var s = With200(); Assert.That(s.CanCrit, Is.False); Play(s, "r_dama_de_la_suerte"); Assert.That(s.CritOdds, Is.EqualTo((2, 0))); Play(s, "hit"); Assert.That(Loss(s), Is.EqualTo(4 * 10)); Assert.That(s.CritsNow, Is.EqualTo(2));
            s = With200("glass_eye", "lucky_sock"); Play(s, "r_dama_de_la_suerte"); Play(s, "hit"); Assert.That(Loss(s), Is.EqualTo(9 * 10)); Assert.That(s.LuckNow, Is.EqualTo(206));
        }
        [Test] public void TemptingFateIvoryAndTheRest()
        {
            var s = Fight(HeroKind.Rogue, new[] { Hit(1), C("r_tentar_a_la_suerte") }, With("ivory_die")); Assert.That((s.LuckNow, s.CanCrit), Is.EqualTo((23, true))); Play(s, "hit"); Play(s, "r_tentar_a_la_suerte"); Assert.That(s.LuckNow, Is.EqualTo(43));
            s = Go(HeroKind.Rogue, C("r_amano"), C("m_diapason"), C("r_ruleta_del_verdugo")); Play(s, "r_amano"); Play(s, "m_diapason"); Play(s, "r_ruleta_del_verdugo"); Assert.That((s.MultiNow, s.RiggedLeft), Is.EqualTo(((Big)600, 0)));
            s = Go(HeroKind.Rogue, C("r_amano"), C("r_moneda_al_aire")); Play(s, "r_amano"); Play(s, "r_moneda_al_aire"); Assert.That(Told(s, "coin_heads"), Is.True);
        }
        [Test] public void TheRouletteAlmostAlwaysPays()
        { var won = 0; for (var seed = 0; seed < 200; seed++) { var s = new CombatState(HeroDefinition.OriginalFor(HeroKind.Warrior), new[] { C("r_ruleta_del_verdugo").WithInnate() }.Concat(Enumerable.Range(0, 9).Select(i => Filler())), seed, -1, new[] { Dummy() }); Play(s, "r_ruleta_del_verdugo"); if (s.MultiNow == 300) won++; else Assert.That(s.Hp, Is.EqualTo(50)); } Assert.That(won, Is.InRange(155, 185)); }
        [Test] public void AllOrNothingOnlyKills()
        {
            var s = Fight(HeroKind.Rogue, new[] { C("r_todo_o_nada"), Hit(4), Hit(4) }, null, -1, Dummy(hp: 40)); Play(s, "r_todo_o_nada"); Play(s, "hit"); Assert.That(s.Victory, Is.True, "four times ten is exactly its life");
            s = Fight(HeroKind.Rogue, new[] { C("r_todo_o_nada"), Hit(4), Hit(4) }, null, -1, Dummy(hp: 41)); Play(s, "r_todo_o_nada"); Play(s, "hit"); Assert.That(Loss(s), Is.EqualTo(0)); Play(s, "hit"); Assert.That(Loss(s), Is.EqualTo(10));
        }

        // ------------------------------------------------------------------ gold
        [Test] public void TheCheckBuysMultiAndTheVictoryDoublesItsPrice()
        {
            var s = Rich(Go(HeroKind.Warrior, C(BreakerContent.Check)), 300); Play(s, BreakerContent.Check); s.Choose(s.Pick.Options.Count - 1); Assert.That((s.MultiNow, s.Gold), Is.EqualTo(((Big)700, (Big)0)));
            var run = new RunState(HeroKind.Warrior, 5, EnemyRoster.Expanded); run.GainGold(5000); run.AddCard(C(BreakerContent.Victory).WithInnate()); var gold = run.Gold; var fight = run.CreateCombat(new[] { Dummy() }); Play(fight, BreakerContent.Victory); Assert.That(fight.Victory, Is.True); Assert.That(run.Gold, Is.EqualTo(gold - 500)); run.AfterCombat(fight);
            fight = run.CreateCombat(new[] { Dummy(boss: true) }); Assert.That(fight.VictoryPrice(C(BreakerContent.Victory)), Is.EqualTo(3000)); Assert.That(RunState.FromSave(run.CreateSave()).VictoriesBought, Is.EqualTo(1));
            Assert.That(Rich(Go(HeroKind.Warrior, C(BreakerContent.Victory)), 499).PlayBlock(C(BreakerContent.Victory)), Is.EqualTo("Cuesta 500 de oro"));
        }
        [Test] public void TheCoinCutsWithTheInterestToo()
        {
            var s = Fight(HeroKind.Rogue, new[] { C("r_moneda_con_filo"), C("r_vaciar_bolsillos"), Filler("a"), Filler("b"), Filler("c") }, With("thief_glove"), -1, Dummy(hp: 9000)); Rich(s, 5000, 10); Play(s, "r_moneda_con_filo"); Play(s, "r_vaciar_bolsillos");
            Assert.That(Loss(s), Is.GreaterThan(1500), "three discards, some 500 each"); Assert.That(s.SideBlows.Count + 1, Is.GreaterThan(0));
        }
        [Test] public void TheMercenaryAsksForDoubleAndLeaves()
        {
            var s = Rich(Go(HeroKind.Rogue, C(BreakerContent.Mercenary)), 75); Play(s, BreakerContent.Mercenary); Assert.That(s.MercenaryFee, Is.EqualTo(10)); s.EndTurn(); Assert.That((Loss(s), s.Gold), Is.EqualTo(((Big)12, (Big)65))); s.EndTurn(); s.EndTurn(); Assert.That((Loss(s), s.Gold), Is.EqualTo(((Big)84, (Big)5)));
            Assert.That(s.ActivePowerCount, Is.EqualTo(1)); s.EndTurn(); Assert.That(s.ActivePowerCount, Is.EqualTo(0)); Assert.That(Loss(s), Is.EqualTo(84));
        }
        [Test] public void TheBlackMarketAndThePocket()
        {
            var run = new RunState(HeroKind.Rogue, 5, EnemyRoster.Expanded); run.AddCard(C("r_mercado_negro").WithInnate()); run.AddCard(C("r_asesina").WithInnate()); var cards = run.Deck.Count; var gold = run.Gold; var s = run.CreateCombat(new[] { Dummy() }); Play(s, "r_mercado_negro"); s.Choose(s.Pick.Options.ToList().FindIndex(c => c.Id == "r_asesina"));
            Assert.That((s.MultiNow, run.Gold), Is.EqualTo(((Big)600, gold + 75))); run.AfterCombat(s); Assert.That(run.Deck.Count, Is.EqualTo(cards - 1)); Assert.That(run.Deck.Any(c => c.Id == "r_asesina"), Is.False);
            var p = Rich(Go(HeroKind.Rogue, Filler("a"), Filler("b"), C("r_bolsillo_ajeno")), 0); Play(p, "a"); Play(p, "b"); Play(p, "r_bolsillo_ajeno"); Assert.That(p.Gold, Is.EqualTo(9));
        }
        [Test] public void AnEmptyWalletAndAFullStrongbox()
        { var s = Rich(Fight(HeroKind.Warrior, new[] { Hit() }, With("empty_wallet")), 0); Assert.That(s.MultiNow, Is.EqualTo(400)); s.EndTurn(); Assert.That(s.MultiNow, Is.EqualTo(400)); s = Rich(Fight(HeroKind.Warrior, new[] { Hit() }, With("strongbox")), 1000); Assert.That(s.MultiNow, Is.EqualTo(600)); s.EndTurn(); Assert.That(s.MultiNow, Is.EqualTo(100)); }

        // ------------------------------------------------------------------ el Titán
        [Test] public void TheTitanGrowsAndTheRunKeepsIt()
        {
            var run = new RunState(HeroKind.Warrior, 5, EnemyRoster.Expanded); foreach (var id in new[] { "wr_comer_bien", "wr_aplastar", "wr_banquete", "wr_latido_del_titan", "wr_corazon_gigante" }) run.AddCard(C(id).WithInnate()); var max = run.MaxHp;
            var s = run.CreateCombat(new[] { Dummy(hp: 3000), Dummy("small", 10) }); Mana(s, 20); Play(s, "wr_comer_bien"); Assert.That((s.Hero.MaxHp, s.Hp), Is.EqualTo((max + 1, max + 1))); Play(s, "wr_banquete", 1); Assert.That(s.Hero.MaxHp, Is.EqualTo(max + 5));
            Play(s, "wr_latido_del_titan"); Assert.That(s.Strength, Is.EqualTo(5), "one of them she was born with"); Play(s, "wr_corazon_gigante"); Assert.That((s.Hero.MaxHp, s.Hp), Is.EqualTo((2 * (max + 5), 2 * (max + 5)))); Assert.That(s.Strength, Is.EqualTo(9), "the heart beats harder"); Play(s, "wr_aplastar", 0); Assert.That(Loss(s), Is.EqualTo(210 / 4 + 6 + 9));
            Assert.That(s.HpAfterwards, Is.EqualTo(max + 5)); run.AfterCombat(s); run.ApplyCombatVictory(s.HpAfterwards, s.Enemies); Assert.That((run.MaxHp, run.Hp), Is.EqualTo((max + 5, max + 5)));
        }
        [Test] public void SizeAndTheSpareHeart()
        { var s = Fight(HeroKind.Warrior, new[] { Hit(5) }, With("giant_size")); Play(s, "hit"); Assert.That(Loss(s), Is.EqualTo(5 + 4 + 5)); var run = new RunState(HeroKind.Warrior, 5, EnemyRoster.Expanded); run.AcquireRelic(BreakerContent.SpareHeart); run.ApplyCombatVictory(run.Hp, new EnemyState[0]); Assert.That((run.MaxHp, run.Hp), Is.EqualTo(((Big)105, (Big)105))); }

        // ------------------------------------------------------------------ what is given up
        [Test] public void ThePyreTurnsWhatBurnsIntoMultiForTheWholeFight()
        {
            var s = Go(HeroKind.Warrior, C("m_pira"), C("e_quemar_las_naves"), Filler("a"), Filler("b"), Filler("c")); Play(s, "m_pira"); foreach (var id in new[] { "a", "b", "c" }) Play(s, id); Play(s, "e_quemar_las_naves"); Assert.That(s.ExhaustPile.Count, Is.InRange(3, 4)); var multi = 100 + 100 * s.ExhaustPile.Count; Assert.That(s.MultiNow, Is.EqualTo(multi)); s.EndTurn(); Assert.That(s.MultiNow, Is.EqualTo(multi));
        }
        [Test] public void TheDeadComeBackForFree()
        {
            var s = Go(HeroKind.Warrior, C("m_al_cuadrado"), C("m_dia_de_muertos")); Mana(s, 9); Play(s, "m_al_cuadrado"); Play(s, "m_dia_de_muertos"); var back = s.Hand.Single(c => c.Id == "m_al_cuadrado"); Assert.That(s.CardCost(back), Is.EqualTo(0)); Assert.That(s.ExhaustPile.Select(c => c.Id), Is.EqualTo(new[] { "m_dia_de_muertos" }));
        }
        [Test] public void TheAltarAndTheShowcase()
        {
            var run = new RunState(HeroKind.Warrior, 5, EnemyRoster.Expanded); run.AcquireRelic("scar"); run.AcquireRelic("whetstone"); run.AcquireRelic("iron_heart"); run.AddCard(C(BreakerContent.Altar).WithInnate()); run.AddCard(C("a_vitrina").WithInnate()); var s = run.CreateCombat(new[] { Dummy() }); Mana(s, 5);
            var face = 4 * 3; Play(s, "a_vitrina"); Assert.That(Loss(s), Is.EqualTo(face + 6 + 1 + 2 + 22)); Play(s, BreakerContent.Altar); Assert.That(s.Pick.Kind, Is.EqualTo(CommandKind.AltarGive)); Assert.That(s.RelicOf(s.Pick.Options[2]).Definition.Tag, Is.EqualTo("iron_heart"));
            s.Choose(2); Assert.That(s.Pick.Kind, Is.EqualTo(CommandKind.AltarRaise)); var up = s.Pick.Options.ToList().FindIndex(o => s.RelicOf(o).Definition.Tag == "scar"); s.Choose(up); Assert.That(s.Pick, Is.Null); run.AfterCombat(s);
            Assert.That(run.OwnedRelics.Select(r => r.Definition.Tag), Is.EqualTo(new[] { "scar", "whetstone" })); Assert.That(run.OwnedRelics[0].Chroma, Is.EqualTo(ChromaKind.Golden)); Assert.That(run.MaxHp, Is.EqualTo(100));
        }
        [Test] public void ALentRelicWorksAndIsNotKept()
        {
            foreach (var tag in BreakerContent.Lendable) Assert.That(RunContent.RelicByTag(tag)?.Rarity, Is.EqualTo(5), tag);
            var run = new RunState(HeroKind.Warrior, 5, EnemyRoster.Expanded); run.AddCard(C("m_reliquia_prestada").WithInnate()); var s = run.CreateCombat(new[] { Dummy() }); Play(s, "m_reliquia_prestada"); Assert.That(s.LentRelics.Count, Is.EqualTo(1)); Assert.That(run.OwnedRelics, Is.Empty); Assert.That(s.RelicCount, Is.EqualTo(1)); run.AfterCombat(s); Assert.That(run.OwnedRelics, Is.Empty);
        }
        [Test] public void TheReliquaryGildsOnEveryFloor()
        { var run = new RunState(HeroKind.Warrior, 5, EnemyRoster.Expanded); run.AcquireRelic(BreakerContent.Reliquary); run.AdvanceFloor(); Assert.That(run.OwnedRelics[0].Chroma, Is.EqualTo(ChromaKind.Golden)); Assert.That(run.LastRaised, Is.SameAs(run.OwnedRelics[0])); run.AdvanceFloor(); Assert.That(run.OwnedRelics[0].Chroma, Is.EqualTo(ChromaKind.Diamond)); run.AdvanceFloor(); Assert.That(run.LastRaised, Is.Null); }

        // ------------------------------------------------------------------ La Legión, La Carga, El Martirio, El Arsenal
        [Test] public void SixteenSoldiersStrikeTwoHundredAndFiftySixTimes()
        {
            var s = Fight(HeroKind.Warrior, new[] { C("wr_leva_forzosa"), C("wr_todos_a_una") }, null, -1, Dummy(hp: 9000)); Mana(s, 9); s.CarrySoldiers(7); Play(s, "wr_leva_forzosa"); Assert.That(s.Soldiers, Is.EqualTo(14)); Play(s, "wr_todos_a_una"); Assert.That(Loss(s), Is.EqualTo(256 * 2), "two more came");
            s = Fight(HeroKind.Warrior, new[] { C("wr_todos_a_una") }, null, -1, Dummy("a", 50), Dummy("b", 60), Dummy("c", 9000)); s.CarrySoldiers(18); Play(s, "wr_todos_a_una"); Assert.That((s.Enemies[0].Alive, s.Enemies[1].Alive), Is.EqualTo((false, false))); Assert.That(Loss(s, 2), Is.EqualTo(800 - 110));
        }
        [Test] public void CaptainsBringSoldiersAndGeneralsDoubleThem()
        {
            var s = Go(HeroKind.Warrior, C("wr_ceremonia_de_ascenso")); s.CarrySoldiers(11); Play(s, "wr_ceremonia_de_ascenso"); Assert.That((s.Soldiers, s.Captains, s.Generals), Is.EqualTo(((Big)1, (Big)0, (Big)1))); s.EndTurn(); Assert.That(s.Soldiers, Is.EqualTo(2));
            s = Go(HeroKind.Warrior, C("wr_ceremonia_de_ascenso")); s.CarrySoldiers(6); Play(s, "wr_ceremonia_de_ascenso"); Assert.That((s.Soldiers, s.Captains), Is.EqualTo(((Big)0, (Big)2))); s.EndTurn(); Assert.That((Loss(s), s.Soldiers), Is.EqualTo(((Big)40, (Big)2)));
            s = Fight(HeroKind.Warrior, new[] { Hit() }, With("marshal_baton")); s.CarrySoldiers(9); s.EndTurn(); Assert.That(s.Soldiers, Is.EqualTo(11));
        }
        [Test] public void TheSpringTheMountainAndTheOldSpring()
        {
            var s = Go(HeroKind.Warrior, C("wr_resorte"), C("wr_cerrar_la_guardia")); Play(s, "wr_resorte"); Play(s, "wr_cerrar_la_guardia"); s.EndTurn(); Assert.That(s.ChargeNow, Is.EqualTo(21), "8 and 6, and half as much again");
            s = Fight(HeroKind.Warrior, new[] { C("wr_rompemontanas") }, With("bandaged_fist", "old_spring")); Strong(s, 15); Play(s, "wr_rompemontanas"); Assert.That((Loss(s), s.ChargeNow), Is.EqualTo(((Big)(15 * 35 + 15 + 4), (Big)18)));
        }
        [Test] public void TheWholeArsenalUsesEveryWeapon()
        {
            var s = Fight(HeroKind.Warrior, new[] { C(StrategyContent.Axe), C(StrategyContent.Mace), C("wr_todo_el_arsenal") }, null, -1, Dummy(), Dummy("b")); Mana(s, 9); Play(s, StrategyContent.Axe); Play(s, StrategyContent.Mace); Play(s, "wr_todo_el_arsenal"); Assert.That(Loss(s), Is.EqualTo(12 + 8 + 16 + 5 + 5), "the axe, the flail with its second blow, and the flail she carries");
        }
        [Test] public void MedalsAndTheChampionBelt()
        {
            var s = Fight(HeroKind.Warrior, new[] { CombatState.StatusCard("status_herida"), CombatState.StatusCard("status_herida"), Hit() }, With("blood_medals")); Assert.That(s.Strength, Is.EqualTo(4));
            s = Fight(HeroKind.Warrior, new[] { Guard(5), new CardDefinition("heal", "Cura", 0, 0, 0, effects: new[] { new EffectLayer(EffectCondition.Always, 0, commands: new[] { new CardCommand(CommandKind.Heal, 3) }) }) }, With("champion_belt"), 50); Strong(s, 6); Assert.That(s.PreviewBlock(s.Hand[IndexOf(s, "guard")]), Is.EqualTo(15)); Play(s, "guard"); Assert.That(s.Block, Is.EqualTo(15)); Play(s, "heal"); Assert.That(s.Hp, Is.EqualTo(59));
        }

        // ------------------------------------------------------------------ Relojería, Invierno, El Grimorio
        [Test] public void TheLoopWritesTheCitaAgainAndTheSecondHandMakesItStronger()
        {
            var s = Fight(HeroKind.Mage, new[] { C("mg_bucle_temporal"), C("mg_escudo_de_manana") }, With("second_hand")); Play(s, "mg_bucle_temporal"); Play(s, "mg_escudo_de_manana"); s.EndTurn(); Assert.That(s.Block, Is.EqualTo(14)); Assert.That(s.Dates.Select(d => d.Turns), Is.EqualTo(new[] { 1, 2 })); s.EndTurn(); Assert.That(s.Block, Is.EqualTo(21)); s.EndTurn(); Assert.That(s.Block, Is.EqualTo(28));
        }
        [Test] public void TwoCountdownsOnTheSameTurnAreNine()
        { var s = Go(HeroKind.Mage, C("mg_tres_dos_uno"), C("mg_tres_dos_uno")); Play(s, "mg_tres_dos_uno"); Play(s, "mg_tres_dos_uno"); s.EndTurn(); Assert.That(s.MultiNow, Is.EqualTo(100)); s.EndTurn(); Assert.That(s.MultiNow, Is.EqualTo(900)); }
        [Test] public void WinterKeepsItsAccounts()
        {
            var s = Fight(HeroKind.Mage, new[] { C(BreakerContent.Snowball), Element(ElementKind.Water), Element(ElementKind.Air), C(BreakerContent.Glacier), Hit(2) }, With("icicle"), -1, Dummy(hp: 9000)); Mana(s, 9); Play(s, BreakerContent.Glacier); Play(s, "el1"); Play(s, "el3"); Assert.That(s.Enemies[0].Statuses[StatusKind.Frozen], Is.GreaterThan(0));
            Assert.That(s.Hand[IndexOf(s, BreakerContent.Snowball)].Damage.Value, Is.EqualTo(12)); Assert.That(Loss(s), Is.EqualTo(10), "the Carámbano"); Play(s, "hit"); Assert.That(Loss(s), Is.EqualTo(20)); Assert.That(s.Enemies[0].Statuses[StatusKind.IceStore], Is.EqualTo(20)); s.EndTurn(); Assert.That(Loss(s), Is.EqualTo(20 + 40), "it thaws and takes it again, twice"); Assert.That(s.Enemies[0].Statuses[StatusKind.IceStore], Is.EqualTo(0));
        }
        [Test] public void AbsoluteZeroDoublesAndFreezes()
        { var s = Fight(HeroKind.Mage, new[] { Element(ElementKind.Fire, 5), C("mg_cero_absoluto") }, null, -1, Dummy(), Dummy("b")); Play(s, "el0"); Play(s, "mg_cero_absoluto"); Assert.That((s.Enemies[0].Statuses[StatusKind.Fire], s.Enemies[0].Statuses[StatusKind.Frozen] > 0, s.Enemies[1].Statuses[StatusKind.Frozen]), Is.EqualTo(((Big)10, true, (Big)0))); }
        [Test] public void TheGoldenInkGildsThePageForever()
        {
            var run = new RunState(HeroKind.Mage, 5, EnemyRoster.Expanded); run.AddCard(StrategyContent.Write(C(StrategyContent.Page), PageLine.Red).WithInnate()); run.AddCard(C(BreakerContent.GoldInk).WithInnate()); var cards = run.Deck.Count; var s = run.CreateCombat(new[] { Dummy() }); Play(s, BreakerContent.GoldInk); Assert.That(s.Hand.Single(c => c.Id == StrategyContent.Page).Chroma, Is.EqualTo(ChromaKind.Golden));
            Assert.That(s.ExhaustPile.Count, Is.EqualTo(1)); run.AfterCombat(s); Assert.That(run.Deck.Count, Is.EqualTo(cards - 1)); Assert.That(run.Deck.Single(c => c.Id == StrategyContent.Page).Chroma, Is.EqualTo(ChromaKind.Golden));
        }
        [Test] public void ThePencilTeachesTheLines()
        { var page = new[] { PageLine.Red, PageLine.Red, PageLine.Red }.Aggregate(C(StrategyContent.Page), StrategyContent.Write); var s = Fight(HeroKind.Mage, new[] { page }, With("magic_pencil")); Play(s, StrategyContent.Page); Assert.That(Loss(s), Is.EqualTo(16 + 3 * 10)); }
        [Test] public void TheWheelDoublesEachNewReactionOfTheTurn()
        {
            var s = Fight(HeroKind.Mage, new[] { Element(ElementKind.Water), Element(ElementKind.Earth), Element(ElementKind.Fire), Element(ElementKind.Water) }, With("element_wheel")); Play(s, "el1"); Play(s, "el2"); Assert.That(s.Block, Is.EqualTo(12), "Lodo, ×1"); Play(s, "el0"); Play(s, "el1"); Assert.That(Loss(s), Is.EqualTo(2 * 4 * 2), "Vapor, ×2");
        }

        // ------------------------------------------------------------------ Veneno, Dagas, La Falsificadora
        [Test] public void CocktailPulseAndTheCobra()
        {
            var brew = new CardDefinition("brew", "B", 0, 0, 0, effects: new[] { new EffectLayer(EffectCondition.Always, 0, commands: new[] { new CardCommand(CommandKind.Poison, 5), new CardCommand(CommandKind.Mark), new CardCommand(CommandKind.WeakenAll) }) });
            var s = Go(HeroKind.Rogue, brew, C("r_coctel"), C("r_pulso_venenoso"), Filler("a")); Play(s, "r_pulso_venenoso"); Play(s, "brew"); Assert.That(Loss(s), Is.EqualTo(0)); Play(s, "r_coctel"); Assert.That((Loss(s), s.Enemies[0].Statuses[StatusKind.Poison]), Is.EqualTo(((Big)30, (Big)30)), "5 and 5 more, by three; and it is the third card"); Play(s, "a"); Assert.That(Loss(s), Is.EqualTo(30));
            s = Fight(HeroKind.Rogue, new[] { brew }, With("pocket_cobra")); Play(s, "brew"); s.EndTurn(); Assert.That((Loss(s), s.Enemies[0].Statuses[StatusKind.Poison]), Is.EqualTo(((Big)(5 + 4), (Big)4)));
        }
        [Test] public void TheMotherOfDaggers()
        {
            var knife = CombatState.HiddenDagger(); var s = Deck(HeroKind.Rogue, new[] { C("r_daga_madre").WithInnate(), C("m_mano_llena").WithInnate(), Filler("a").WithInnate(), Filler("b").WithInnate(), Filler("c").WithInnate() }.Concat(Enumerable.Range(0, 6).Select(_ => knife)).Concat(Enumerable.Range(0, 3).Select(i => Filler("z" + i))).ToArray(), null, Dummy(), Dummy("b"));
            Play(s, "r_daga_madre"); for (var guard = 0; guard < 6 && s.DrawPile.Any(c => c.Id == CombatState.DaggerId); guard++) s.EndTurn(); Assert.That(Loss(s) + Loss(s, 1), Is.EqualTo(5 * 9 + 2 * 90), "five daggers, and twice their forty-five for each");
        }
        [Test] public void ObsidianDaggersCarryEverything()
        { var s = Fight(HeroKind.Rogue, new[] { C("m_diapason"), C("r_desenvainar") }, With("obsidian_dagger")); s.Filming = true; Mana(s, 5); Strong(s, 4); Play(s, "m_diapason"); Play(s, "r_desenvainar"); var knives = s.SideBlows.Where(b => b.Source == CombatState.DaggerId).ToArray(); Assert.That(knives.Length, Is.GreaterThan(1)); Assert.That(knives.Select(k => k.Lost).Distinct(), Is.EqualTo(new[] { (Big)26 }), "nine, the four of Fuerza, and the Multi"); }
        [Test] public void ACertifiedCopyStaysInTheDeck()
        {
            var run = new RunState(HeroKind.Rogue, 5, EnemyRoster.Expanded); run.AddCard(C("r_asesina").WithInnate()); run.AddCard(C(StrategyContent.CheapCopy).WithInnate()); run.AddCard(C(BreakerContent.Certificate).WithInnate()); run.AcquireRelic("bill_machine"); var cards = run.Deck.Count; var gold = run.Gold; var s = run.CreateCombat(new[] { Dummy() }); Mana(s, 9);
            Assert.That(s.PlayBlock(s.Hand[IndexOf(s, BreakerContent.Certificate)]), Is.Not.Empty); Play(s, "r_asesina"); Play(s, StrategyContent.CheapCopy); Play(s, BreakerContent.Certificate); Assert.That(s.IsForged(s.Hand[IndexOf(s, "r_asesina")]), Is.False); run.AfterCombat(s); Assert.That(run.Deck.Count, Is.EqualTo(cards + 1)); Assert.That(run.Deck.Count(c => c.Id == "r_asesina"), Is.EqualTo(2));
            s = run.CreateCombat(new[] { Dummy() }); Mana(s, 9); Play(s, "r_asesina"); Play(s, StrategyContent.CheapCopy); var forged = s.Hand.ToList().FindIndex(s.IsForged); Assert.That(s.Play(forged).Success, Is.True); Assert.That(run.Gold, Is.EqualTo(gold + 5), "the Máquina de Billetes");
        }

        // ------------------------------------------------------------------ locuras
        [Test] public void IgualarRaisesTheThreeToTheHighest()
        { var s = Go(HeroKind.Rogue, C("m_igualar")); Mana(s, 3); Strong(s, 40); Play(s, "m_igualar"); Assert.That((s.Strength, s.DexterityNow, s.LuckNow), Is.EqualTo(((Big)40, (Big)40, 40))); }
        [Test] public void EveryTurnHasARule()
        {
            var seen = new HashSet<TurnRule>(); for (var seed = 0; seed < 30; seed++)
            {
                var s = new CombatState(HeroDefinition.OriginalFor(HeroKind.Warrior), new[] { C("m_reglas_nuevas"), Hit(6, 1), Guard(6) }.Select(c => c.WithInnate()).Concat(Enumerable.Range(0, 2).Select(i => Filler())), seed, -1, new[] { Dummy() }); Play(s, "m_reglas_nuevas"); Assert.That(s.Rule, Is.EqualTo(TurnRule.None)); s.EndTurn(); seen.Add(s.Rule); var hit = s.Hand[IndexOf(s, "hit")];
                if (s.Rule == TurnRule.Free) Assert.That(s.CardCost(hit), Is.EqualTo(0)); if (s.Rule == TurnRule.Loud) Assert.That(s.MultiNow, Is.EqualTo(400)); if (s.Rule == TurnRule.Twice) { Play(s, "hit"); Assert.That(s.LastPlay.Casts, Is.EqualTo(2)); } if (s.Rule == TurnRule.BlockStrikes) { Play(s, "guard"); Assert.That(Loss(s), Is.EqualTo(10)); }
                s.EndTurn(); Assert.That(s.Rule, Is.Not.EqualTo(TurnRule.None));
            }
            Assert.That(seen.Count, Is.EqualTo(4));
        }
        [Test] public void TablesMirrorsAndDepths()
        {
            var brew = new CardDefinition("brew", "B", 0, 0, 0, effects: new[] { new EffectLayer(EffectCondition.Always, 0, commands: new[] { new CardCommand(CommandKind.Poison, 5), new CardCommand(CommandKind.Mark) }) }); var s = Go(HeroKind.Mage, brew, C("m_tabla_de_multiplicar"), C("m_espejo_de_males")); Play(s, "brew"); Play(s, "m_tabla_de_multiplicar"); Assert.That((s.Enemies[0].Statuses[StatusKind.Poison], s.Enemies[0].Statuses[StatusKind.Marked]), Is.EqualTo(((Big)10, (Big)6)));
            s.HeroStatuses.Add(StatusKind.Poison, 4); s.HeroStatuses.Add(StatusKind.Frail, 1); Play(s, "m_espejo_de_males"); Assert.That((s.Enemies[0].Statuses[StatusKind.Poison], s.Enemies[0].Statuses[StatusKind.Weak], s.HeroStatuses.Count), Is.EqualTo(((Big)18, (Big)2, 0)));
            var deep = new EnemyState("d", new EnemyDefinition("fixture", "Objetivo", "wraith", 9000), 11, 9000); Plan(deep, Wait()); s = Fight(HeroKind.Mage, new[] { C(BreakerContent.Edge) }, null, -1, deep); Assert.That(s.BlowAgainst(s.Hand[IndexOf(s, BreakerContent.Edge)], 0), Is.EqualTo(224 + 8)); Play(s, BreakerContent.Edge); Assert.That(Loss(s), Is.EqualTo(224 + 8));
        }
        [Test] public void EchoesRecordsAndTheTwin()
        {
            var run = new RunState(HeroKind.Warrior, 5, EnemyRoster.Expanded); run.AcquireRelic(BreakerContent.DistantEcho); run.AcquireRelic(BreakerContent.RecordBook); run.AddCard(Hit(493).WithInnate()); var s = run.CreateCombat(new[] { Dummy(hp: 100) }); Play(s, "hit"); Assert.That(s.Victory, Is.True); run.AfterCombat(s); Assert.That((run.EchoDamage, run.RecordBlow), Is.EqualTo(((Big)400, (Big)500)));
            run = RunState.FromSave(run.CreateSave()); s = run.CreateCombat(new[] { Dummy() }); Assert.That(Loss(s), Is.EqualTo(400)); var at = IndexOf(s, "espadazo_base"); var card = s.Hand[at]; Assert.That(card.Damage.Value + s.CardBonuses(card).damage, Is.EqualTo(250)); Play(s, "espadazo_base"); Assert.That(Loss(s), Is.EqualTo(650), "half of the record"); 
            var next = IndexOf(s, "espadazo_base"); if (next >= 0) { Play(s, "espadazo_base"); Assert.That(Loss(s), Is.EqualTo(663)); }
            var plain = new RunState(HeroKind.Warrior, 5, EnemyRoster.Expanded); var twin = new RunState(HeroKind.Warrior, 5, EnemyRoster.Expanded); twin.AcquireRelic(BreakerContent.EvilTwin); var a = plain.GenerateEnemies("r1"); var b = twin.GenerateEnemies("r1"); Assert.That(b.Count, Is.EqualTo(System.Math.Min(3, a.Count + 1))); Assert.That(twin.FightRewards, Is.EqualTo(2)); var gold = plain.ApplyCombatVictory(50, a); Assert.That(twin.ApplyCombatVictory(50, a), Is.EqualTo(2 * gold));
        }

        // ------------------------------------------------------------------ the whole
        [Test] public void SeventyTwoCardsAndThirtyThreeRelicsAndNoneOfThemDraws()
        {
            Assert.That((BreakerContent.Cards.Count, BreakerContent.Relics.Count), Is.EqualTo((72, 33))); Assert.That(BreakerContent.Cards.GroupBy(c => c.ClassId).ToDictionary(g => g.Key, g => g.Count()), Is.EquivalentTo(new Dictionary<string, int> { ["warrior"] = 16, ["mage"] = 15, ["rogue"] = 17, ["neutral"] = 24 }));
            Assert.That(BreakerContent.Relics.GroupBy(c => c.ClassId).ToDictionary(g => g.Key, g => g.Count()), Is.EquivalentTo(new Dictionary<string, int> { ["warrior"] = 6, ["mage"] = 6, ["rogue"] = 6, ["neutral"] = 15 }));
            Assert.That(BreakerContent.Cards.Where(c => c.Draw > 0 || c.Upgrade().Draw > 0).Select(c => c.Id), Is.Empty, "the user asked for no more card draw"); Assert.That(RunContent.Cards.Select(c => c.Name).Distinct().Count(), Is.EqualTo(RunContent.Cards.Count)); Assert.That(RunContent.Relics.Select(r => r.Tag).Distinct().Count(), Is.EqualTo(RunContent.Relics.Count)); Assert.That(RunContent.Relics.Select(r => r.Id).Distinct().Count(), Is.EqualTo(RunContent.Relics.Count));
            foreach (var ids in BreakerContent.Named.Values) foreach (var id in ids) Assert.That(RunContent.CardById(id), Is.Not.Null, id);
            var original = new RunState(HeroKind.Rogue, 5); Assert.That(BreakerContent.Cards.Any(c => original.Offers(c.Id)) || BreakerContent.Relics.Any(r => original.Offers(r.Id)), Is.False);
        }
        [TestCase(HeroKind.Warrior), TestCase(HeroKind.Mage), TestCase(HeroKind.Rogue)] public void EverythingMixedNeverBreaksAFight(HeroKind hero)
        {
            for (var seed = 0; seed < 60; seed++)
            {
                var rng = new System.Random(seed * 7 + (int)hero); var run = new RunState(hero, seed, EnemyRoster.Expanded); run.GainGold(rng.Next(3000)); var own = RunContent.ForHero(hero); var lot = BreakerContent.Cards.Where(c => own.Any(o => o.Id == c.Id)).ToArray();
                for (var i = 0; i < 14; i++) { var card = lot[rng.Next(lot.Length)]; if (rng.Next(3) == 0) card = card.Upgrade(); if (rng.Next(4) == 0) card = card.WithChroma(ChromaKind.Golden); run.AddCard(card); } for (var i = 0; i < 8; i++) run.AddCard(own[rng.Next(own.Length)]);
                foreach (var relic in RunContent.Relics.Where(r => r.ClassId == "neutral" || r.ClassId == RunContent.ClassOf(hero)).Where(r => BreakerContent.IsRelic(r.Id) ? rng.Next(3) == 0 : rng.Next(12) == 0)) run.AcquireRelic(new RelicOffer(relic, rng.Next(5) == 0 ? ChromaKind.Golden : ChromaKind.None));
                for (var fight = 0; fight < 3 && !run.IsDead; fight++)
                {
                    var s = run.CreateCombat(run.GenerateEnemies("r" + fight)); s.Filming = rng.Next(2) == 0;
                    for (var step = 0; step < 220 && !s.Finished; step++)
                    {
                        if (s.Pick != null) { Assert.That(s.Choose(rng.Next(s.Pick.Options.Count)), Is.True); continue; }
                        var ready = Enumerable.Range(0, s.Hand.Count).Where(s.CanPlay).ToArray(); if (ready.Length == 0 || rng.Next(9) == 0) { s.EndTurn(); continue; }
                        var at = ready[rng.Next(ready.Length)]; if (rng.Next(3) == 0) s.Clone().Play(at); s.Play(at, rng.Next(s.Enemies.Count)); Assert.That(s.Hand.Count, Is.LessThanOrEqualTo(CombatState.HandMaxSize)); Assert.That(s.MultiNow, Is.GreaterThanOrEqualTo((Big)100)); Assert.That(s.Enemies.All(e => e.Hp >= 0), Is.True);
                    }
                    if (!s.Victory) break; run.AfterCombat(s); run.ApplyCombatVictory(s.HpAfterwards, s.Enemies, s.GoldEarned); var saved = RunState.FromSave(run.CreateSave()); Assert.That(saved.Deck.Select(c => (c.Id, c.Growth, c.Damage.Value)), Is.EqualTo(run.Deck.Select(c => (c.Id, c.Growth, c.Damage.Value)))); run.AdvanceFloor();
                }
            }
        }
    }
    internal static class BreakerTestCards { internal static CardDefinition WithExtraDamageForTests(this CardDefinition card, int extra) => (CardDefinition)typeof(CardDefinition).GetMethod("WithExtraDamage", System.Reflection.BindingFlags.Instance | System.Reflection.BindingFlags.NonPublic).Invoke(card, new object[] { (Big)extra }); }
}
