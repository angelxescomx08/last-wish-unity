using System;
using System.Collections.Generic;
using System.Linq;
using LastWish.Domain;
using NUnit.Framework;
using static LastWish.Tests.StrategyContentTests;

namespace LastWish.Tests
{
    /// <summary>The third lot made to break the game (Domain LegendContent) in a fight: the small language most of it is written in, what has a rule of its own, and the endless damage every hero can reach.</summary>
    public sealed class LegendContentTests
    {
        private static CardDefinition C(string id) => RunContent.CardById(id);
        private static CardDefinition Blow(int damage = 5, int cost = 0, string id = "hit") => new CardDefinition(id, "Golpe", cost, damage, 0, kind: CardKind.Attack, effects: new[] { new EffectLayer(EffectCondition.Always, damage) });
        private static CardDefinition Trick(int block = 0, int cost = 0, string id = "trick") => new CardDefinition(id, "Truco", cost, 0, block, kind: CardKind.Skill, effects: new[] { new EffectLayer(EffectCondition.Always, 0, block) });
        private static CardDefinition Wound => CombatState.StatusCard(StrategyContent.Wound);
        private static Big Ten(int zeros) => Big.Scaled(1, zeros);
        private static CombatState Go(HeroKind hero, params CardDefinition[] cards) => Fight(hero, cards);
        private static Big Loss(CombatState s, int enemy = 0) => s.Enemies[enemy].MaxHp - s.Enemies[enemy].Hp;
        private static void Mana(CombatState s, int mana) => Set(s, "Mana", mana);
        private sealed class Purse : IGoldPurse
        {
            public Big Gold { get; private set; } public Purse(Big gold) { Gold = gold; }
            public Big GainGold(Big amount) { Gold += amount; return 0; }
            public bool Spend(Big amount) { if (amount > Gold) return false; Gold -= amount; return true; }
        }
        private static CombatState Rich(CombatState s, int gold) { s.UsePurse(new Purse(gold)); return s; }
        private static Big Deals(CombatState s, string id) { var before = Loss(s); var says = s.BlowAgainst(s.Hand[IndexOf(s, id)], 0); Play(s, id); var did = Loss(s) - before; Assert.That(did, Is.EqualTo(says), id + ": the card says what it does"); return did; }

        // ------------------------------------------------------------------ the lot
        [Test] public void TheGameHasFiveHundredCardsAndFourHundredRelics()
        {
            Assert.That(RunContent.Cards.Count, Is.GreaterThanOrEqualTo(500)); Assert.That(RunContent.Relics.Count, Is.GreaterThanOrEqualTo(400));
            Assert.That(RunContent.Cards.Select(c => c.Id).Distinct().Count(), Is.EqualTo(RunContent.Cards.Count)); Assert.That(RunContent.Relics.Select(r => r.Tag).Distinct().Count(), Is.EqualTo(RunContent.Relics.Count));
            Assert.That(RunContent.Cards.GroupBy(c => c.Name).Where(g => g.Count() > 1).Select(g => g.Key), Is.Empty); Assert.That(RunContent.Relics.GroupBy(r => r.Name).Where(g => g.Count() > 1).Select(g => g.Key), Is.Empty);
            foreach (var family in LegendContent.Families) { Assert.That(family.Tags.Count, Is.InRange(8, 11), family.Name); foreach (var tag in family.Tags) Assert.That(RunContent.RelicByTag(tag), Is.Not.Null, family.Name + ": " + tag); }
            foreach (var relic in LegendContent.Relics) foreach (var family in LegendContent.FamiliesOf(relic.Tag)) Assert.That(relic.Description, Does.Contain(family.Name), relic.Name + " says what family it is of");
            var old = new RunState(HeroKind.Mage, 1); Assert.That(LegendContent.Cards.Any(c => old.Offers(c.Id)) || LegendContent.Relics.Any(r => old.Offers(r.Id)), Is.False, "the original run never offers them");
        }
        [Test] public void WhatACardFoldsInANumberComesBackWhole()
        {
            foreach (Deed deed in Enum.GetValues(typeof(Deed))) foreach (Per per in Enum.GetValues(typeof(Per))) foreach (If only in Enum.GetValues(typeof(If)))
                Assert.That(LegendRule.Unfold(LegendRule.Fold(deed, per, 25, only, 17)), Is.EqualTo((deed, per, 25, only, 17)));
            Assert.That(Enum.GetValues(typeof(Deed)).Length, Is.LessThan(64)); Assert.That(Enum.GetValues(typeof(Per)).Length, Is.LessThan(64)); Assert.That(Enum.GetValues(typeof(If)).Length, Is.LessThan(32));
            var run = new RunState(HeroKind.Rogue, 5, EnemyRoster.Expanded); foreach (var card in LegendContent.Cards) { run.AddCard(card); run.AddCard(card.Upgrade()); }
            var back = RunState.FromSave(run.CreateSave()); for (var i = 0; i < run.Deck.Count; i++) for (var l = 0; l < (run.Deck[i].Effects?.Count ?? 0); l++)
                Assert.That(back.Deck[i].Effects[l].Commands.Select(c => (c.Kind, c.Amount, c.Times)), Is.EqualTo(run.Deck[i].Effects[l].Commands.Select(c => (c.Kind, c.Amount, c.Times))), run.Deck[i].Name);
        }
        /// <summary>Every card of the lot can be played, golden and improved too, against one enemy and against three, and every relic can be worn from the first turn to the sixth.</summary>
        [Test] public void NothingOfTheLotBreaks()
        {
            foreach (var plain in LegendContent.Cards) foreach (var card in new[] { plain, plain.Upgrade(), plain.WithChroma(ChromaKind.Golden) }) foreach (var many in new[] { 1, 3 })
            {
                var hero = plain.ClassId == "mage" ? HeroKind.Mage : plain.ClassId == "rogue" ? HeroKind.Rogue : HeroKind.Warrior; var s = Rich(Fight(hero, new[] { Trick(4), card, Blow(), Wound }, null, -1, Enumerable.Range(0, many).Select(i => Dummy("e" + i, 300, Hit(3))).ToArray()), 200); Mana(s, 9);
                Play(s, "trick"); var preview = s.Clone(); preview.Play(IndexOf(preview, card.Id), 0); Play(s, card.Id); while (s.Pick != null) s.Choose(0);
                for (var t = 0; t < 4 && !s.Finished; t++) { for (var i = 0; i < s.Hand.Count && !s.Finished;) if (s.CanPlay(i)) { s.Play(i, 0); while (s.Pick != null) s.Choose(0); if (s.CardsPlayedThisTurn > 60) break; } else i++; s.EndTurn(); while (s.Pick != null) s.Choose(0); }
            }
            foreach (var relic in LegendContent.Relics) foreach (var chroma in new[] { ChromaKind.None, ChromaKind.Diamond })
            {
                var hero = relic.ClassId == "mage" ? HeroKind.Mage : relic.ClassId == "rogue" ? HeroKind.Rogue : HeroKind.Warrior; var s = Rich(Fight(hero, new[] { Trick(4), Blow(), Element(ElementKind.Fire), Element(ElementKind.Water), Wound }, new[] { Owned(relic.Tag, chroma) }, 40, Dummy("a", 400, Hit(4)), Dummy("b", 400, Hit(3))), 300);
                for (var t = 0; t < 6 && !s.Finished; t++) { for (var i = 0; i < s.Hand.Count && !s.Finished;) if (s.CanPlay(i)) { s.Play(i, t % 2); if (s.CardsPlayedThisTurn > 60) break; } else i++; s.Clone().EndTurn(); s.EndTurn(); }
            }
        }

        // ------------------------------------------------------------------ endless damage, one way at least for each hero
        /// <summary>Plays whatever costs nothing over and over, in one turn. Returns how many cards it managed: with an endless engine the limit is the one of the test.</summary>
        private static int Spin(CombatState s, int most = 400)
        {
            var played = 0;
            for (var again = true; again && played < most && !s.Finished;) { again = false; for (var i = 0; i < s.Hand.Count; i++) if (s.Hand[i].Kind != CardKind.Status && s.CanPlay(i)) { s.Play(i, 0); while (s.Pick != null) s.Choose(0); played++; again = true; break; } }
            return played;
        }
        private static EnemyState Wall(int zeros) => new EnemyState("wall", new EnemyDefinition("fixture", "Muro", "wraith", 1000, true), 1, Ten(zeros));
        private static CombatState Engine(HeroKind hero, string[] deck, params string[] relics) { var wall = Wall(12); Plan(wall, Wait()); return Deck(hero, deck.Select(id => id.EndsWith("+") ? C(id.TrimEnd('+')).Upgrade() : C(id)).ToArray(), With(relics), wall); }

        [Test] public void LaGuerreraHasEndlessBlood()
        {
            // she bleeds, that draws and gives mana, and the leech gives the blood back
            var s = Engine(HeroKind.Warrior, new[] { "wr_motor_de_sangre", "wr_sangre_llama_a_sangre", "wr_cabezazo", "wr_morderse_el_labio" }, "leech"); Mana(s, 9); Assert.That(Spin(s), Is.EqualTo(400)); Assert.That(s.Hp, Is.GreaterThan(50)); Assert.That(Loss(s), Is.GreaterThan(2000));
            // and with the Berserker her Strength never stops growing
            var rage = Engine(HeroKind.Warrior, new[] { "wr_motor_de_sangre", "wr_berserker", "wr_sangre_llama_a_sangre", "wr_cabezazo" }, "leech"); Mana(rage, 9); Assert.That(Spin(rage), Is.EqualTo(400)); Assert.That(Loss(rage), Is.GreaterThan(50000));
        }
        [Test] public void ElMagoHasPerpetualMotion()
        {
            // every element answers the one before: each reaction pays the next two cards and draws them, but only once the Power is upgraded (user, 2026-12-28: «que las tengas que trabajar»)
            var plain = Engine(HeroKind.Mage, new[] { "mg_movimiento_perpetuo", "mg_soplo_helado", "mg_estaca_de_roca", "mg_esfera_en_espiral", "mg_lengua_fuego" }); Mana(plain, 9); Assert.That(Spin(plain), Is.LessThan(40));
            var s = Engine(HeroKind.Mage, new[] { "mg_movimiento_perpetuo+", "mg_soplo_helado", "mg_estaca_de_roca", "mg_esfera_en_espiral", "mg_lengua_fuego" }); Mana(s, 9); Assert.That(Spin(s), Is.EqualTo(400)); Assert.That(Loss(s), Is.GreaterThan(3000));
            // with the Exponente every reaction is stronger than the last one
            var more = Engine(HeroKind.Mage, new[] { "mg_movimiento_perpetuo+", "mg_soplo_helado", "mg_estaca_de_roca", "mg_esfera_en_espiral", "mg_lengua_fuego" }, "exponent"); Mana(more, 9); Spin(more); Assert.That(Loss(more), Is.GreaterThan(Loss(s) * 2));
        }
        [Test] public void LaPicaraIsFasterThanTheEye()
        {
            var s = Engine(HeroKind.Rogue, new[] { "r_mas_rapida_que_la_vista", "r_navajazo", "r_pinchazo", "r_lanzar_la_daga", "a_grano_en_el_tablero" }); Mana(s, 9); Spin(s); Assert.That(s.Victory, Is.True, "a million millions in a turn: the grain doubles each time"); s = Engine(HeroKind.Rogue, new[] { "r_mas_rapida_que_la_vista", "r_navajazo", "r_pinchazo", "r_lanzar_la_daga" }); Mana(s, 9); Assert.That(Spin(s), Is.EqualTo(400)); Assert.That(Loss(s), Is.GreaterThan((Big)2000));
            var dice = Engine(HeroKind.Rogue, new[] { "r_navajazo", "r_navajazo" }, "eternal_top", "snowball_dice", "rock_bottom"); Spin(dice); Assert.That(dice.Victory, Is.True, "the Multi doubles every seven cards");
        }
        [Test] public void AnyHeroWithATinyDeckAndTheTopNeverStops()
        { foreach (HeroKind hero in Enum.GetValues(typeof(HeroKind))) { var s = Engine(hero, new[] { "a_tirachinas" }, "eternal_top"); Assert.That(Spin(s), Is.EqualTo(400), hero.ToString()); Assert.That(Loss(s), Is.GreaterThan(100000)); } }
        [Test] public void TenCardsATurnAndTheEnemiesNeverMove()
        {
            var wall = Wall(12); Plan(wall, Hit(30)); var s = Deck(HeroKind.Rogue, new[] { C("r_navajazo"), C("r_navajazo") }, With("eternal_top", "hundred_cups"), wall);
            for (var t = 0; t < 12; t++) { Spin(s, 10); s.EndTurn(); Assert.That(s.StolenTurn, Is.True); } Assert.That((s.Turn, s.Hp), Is.EqualTo((13, s.Hero.MaxHp))); Spin(s, 9); s.EndTurn(); Assert.That((s.StolenTurn, s.Hp < s.Hero.MaxHp), Is.EqualTo((false, true)), "nine are not ten");
        }
        [Test] public void OneSyllableDrawsUntilSomethingCosts()
        {
            var s = Deck(HeroKind.Mage, new[] { C("m_una_sola_silaba").WithInnate() }.Concat(Enumerable.Range(0, 20).Select(i => Blow())).ToArray()); Play(s, "m_una_sola_silaba"); Assert.That(s.Hand.Count, Is.EqualTo(10));
            var p = Deck(HeroKind.Mage, new[] { C("m_una_sola_silaba").WithInnate() }.Concat(Enumerable.Range(0, 20).Select(i => Blow(5, 1))).ToArray()); var had = p.Hand.Count; Play(p, "m_una_sola_silaba"); Assert.That(p.Hand.Count, Is.EqualTo(had), "the first one costs");
        }

        // ------------------------------------------------------------------ what a card counts
        [Test] public void ACardThatCountsSaysWhatItDoes()
        {
            var s = Go(HeroKind.Warrior, Trick(), Trick(), C("a_tirachinas")); Play(s, "trick"); Play(s, "trick"); Assert.That(Deals(s, "a_tirachinas"), Is.EqualTo(3 + 4 + 2 * 2));
            s = Go(HeroKind.Warrior, Trick(16), C("wr_empellon")); Play(s, "trick"); Assert.That(Deals(s, "wr_empellon"), Is.EqualTo(7 + 4 + 5), "20 of block");
            s = Go(HeroKind.Warrior, Trick(), C("a_remate_rapido"), C("a_remate_rapido")); Mana(s, 9); Play(s, "trick"); Assert.That(Deals(s, "a_remate_rapido"), Is.EqualTo(2 * 12)); Assert.That(Deals(s, "a_remate_rapido"), Is.EqualTo(12), "an Ataque was the last one now");
            s = Deck(HeroKind.Warrior, new[] { C("a_muerte_subita") }); Assert.That(Deals(s, "a_muerte_subita"), Is.EqualTo(3 * 17)); s = Go(HeroKind.Warrior, C("a_muerte_subita")); Assert.That(Deals(s, "a_muerte_subita"), Is.EqualTo(17));
            s = Deck(HeroKind.Warrior, new[] { C("a_perder_la_cabeza") }); Mana(s, 1); Assert.That(Deals(s, "a_perder_la_cabeza"), Is.EqualTo(4 * 14)); s = Deck(HeroKind.Warrior, new[] { C("a_perder_la_cabeza") }); Assert.That(Deals(s, "a_perder_la_cabeza"), Is.EqualTo(14), "there is mana left");
            s = Go(HeroKind.Warrior, C("wr_mil_heridas"), Wound, Wound, Wound); Assert.That(Deals(s, "wr_mil_heridas"), Is.EqualTo(8 + 4 + 15));
            s = Go(HeroKind.Mage, C("mg_masa_critica")); s.Enemies[0].Statuses.Add(StatusKind.Fire, 6); Assert.That(Deals(s, "mg_masa_critica"), Is.EqualTo(12 + 8 + 12));
            s = Go(HeroKind.Rogue, C("r_golpe_de_suerte")); Assert.That(Deals(s, "r_golpe_de_suerte"), Is.EqualTo(6 + 6 + 2), "8 of Suerte");
        }
        [Test] public void ShieldsThatCount()
        {
            var s = Go(HeroKind.Warrior, C("wr_toque_de_corneta"), C("wr_formacion_tortuga")); Mana(s, 9); Play(s, "wr_toque_de_corneta"); var had = s.Block; var says = s.PreviewBlock(s.Hand[IndexOf(s, "wr_formacion_tortuga")]); Play(s, "wr_formacion_tortuga"); Assert.That(s.Block - had, Is.EqualTo(7 + 4 + 2 * 1)); Assert.That(says, Is.EqualTo(s.Block - had), "the card says it");
            s = Go(HeroKind.Warrior, C("wr_piel_de_gigante")); Play(s, "wr_piel_de_gigante"); Assert.That(s.Block, Is.EqualTo(4 + 4 + 100 / 12));
        }
        [Test] public void BlowsThatStrikeSeveralTimes()
        {
            var s = Go(HeroKind.Warrior, C("a_tres_sables")); Play(s, "a_tres_sables"); Assert.That(Loss(s), Is.EqualTo(7 + 7 + 14 + 3 * 4));
            s = Go(HeroKind.Warrior, Blow(1), Blow(1), C("wr_mil_punos")); Play(s, "hit"); Play(s, "hit"); var had = Loss(s); s.CarryStrength(10); Play(s, "wr_mil_punos"); Assert.That(Loss(s) - had, Is.EqualTo(4 + 4 + 10 + 2 * (4 + 10)));
            s = Go(HeroKind.Mage, C("mg_mil_pajaros")); Play(s, "mg_mil_pajaros"); Assert.That(Loss(s), Is.EqualTo(6 + 8 + 3 * 6));
            s = Fight(HeroKind.Warrior, new[] { C("a_gira_gira"), C("a_gira_gira") }, null, -1, Dummy("a", 20), Dummy("b")); Play(s, "a_gira_gira"); Assert.That((Loss(s, 0), Loss(s, 1)), Is.EqualTo(((Big)9, (Big)9))); s.Play(IndexOf(s, "a_gira_gira"), 0); Assert.That(Loss(s, 1), Is.EqualTo(9 + 9), "there are still two of them"); s = Fight(HeroKind.Warrior, new[] { C("a_gira_gira") }, null, -1, Dummy("a")); Play(s, "a_gira_gira"); Assert.That(Loss(s), Is.EqualTo(3 * 9), "alone, twice more");
            var h = Go(HeroKind.Mage, C("m_haiku")); h.Enemies[0].Statuses.Remove(StatusKind.Weak); Play(h, "m_haiku"); Assert.That((h.Block, Loss(h)), Is.EqualTo(((Big)10 + 10, (Big)14)), "a deck of 13: twice; the healing left over is block");
        }

        // ------------------------------------------------------------------ cards that change
        [Test] public void TheGrainDoublesTheStoneDoublesAndTheSequenceAdds()
        {
            var s = Deck(HeroKind.Warrior, new[] { C("a_grano_en_el_tablero") }, With("eternal_top")); foreach (var printed in new[] { 2, 4, 8, 16, 32 }) Assert.That(Deals(s, LegendContent.Grain), Is.EqualTo(printed + 4));
            s = Deck(HeroKind.Mage, new[] { C("mg_sucesion") }, With("eternal_top")); foreach (var printed in new[] { 2, 3, 5, 8, 13, 21 }) Assert.That(Deals(s, LegendContent.Sequence), Is.EqualTo(printed + 8));
            s = Deck(HeroKind.Warrior, new[] { C("wr_piedra_sobre_piedra") }, With("eternal_top")); Mana(s, 9); Big had = 0; foreach (var printed in new[] { 6, 12, 24 }) { Play(s, "wr_piedra_sobre_piedra"); Assert.That(s.Block - had, Is.EqualTo(printed + 4)); had = s.Block; }
        }
        [Test] public void TheWantedOneGrowsForTheWholeRun()
        {
            var run = new RunState(HeroKind.Warrior, 5, EnemyRoster.Expanded); run.AddCard(C(LegendContent.Bounty).WithInnate()); var s = run.CreateCombat(new[] { Dummy("a", 5) }); var gold = run.Gold; Play(s, LegendContent.Bounty); Assert.That(s.Victory, Is.True); Assert.That(run.Gold, Is.EqualTo(gold + 12));
            run.AfterCombat(s); Assert.That(run.Deck.Single(c => c.Id == LegendContent.Bounty).Effects[0].Damage, Is.EqualTo(10 + LegendContent.BountyDamage));
        }
        [Test] public void TheGatesDoubleTheStrengthAndThePrice()
        {
            var s = Deck(HeroKind.Warrior, new[] { C(LegendContent.Gates) }, With("eternal_top")); foreach (var (strength, hp) in new[] { (2, 98), (4, 94), (8, 86), (16, 70) }) { Play(s, LegendContent.Gates); Assert.That((s.Strength, s.Hp), Is.EqualTo(((Big)strength, (Big)hp))); }
            Assert.That(s.GatePrice, Is.EqualTo(32));
        }

        // ------------------------------------------------------------------ cards with a rule of their own
        [Test] public void TheOrderFallsOnItsOwnSideAndOnlyOnce()
        {
            var s = Fight(HeroKind.Mage, new[] { C("m_orden_absoluta"), C("m_orden_absoluta") }, null, -1, Dummy("a", 1000, Hit(150)), Dummy("b", 1000)); Mana(s, 9); Play(s, "m_orden_absoluta"); Assert.That(s.Enemies[0].Statuses[StatusKind.Obeying], Is.EqualTo((Big)1));
            s.EndTurn(); Assert.That((Loss(s, 0), Loss(s, 1), s.Hp), Is.EqualTo(((Big)0, (Big)150, s.Hero.MaxHp))); Mana(s, 9);
            var alone = Fight(HeroKind.Mage, new[] { C("m_orden_absoluta") }, null, -1, Dummy("a", 1000, Hit(150))); Play(alone, "m_orden_absoluta"); alone.EndTurn(); Assert.That((Loss(alone), alone.Hp), Is.EqualTo(((Big)150, alone.Hero.MaxHp)));
            var again = s.Hand.ToList().FindIndex(c => c.Id == "m_orden_absoluta"); if (again < 0) return; s.Play(again, 0); Assert.That((Told(s, "obey_no"), s.Enemies[0].Statuses[StatusKind.Obeying]), Is.EqualTo((true, (Big)0)));
        }
        [Test] public void CheckmateWantsThreeEvils()
        {
            var s = Fight(HeroKind.Warrior, new[] { C("a_jaque_mate") }, null, -1, Dummy("a", 1000)); foreach (var kind in new[] { StatusKind.Weak, StatusKind.Poison }) s.Enemies[0].Statuses.Add(kind, 2); var other = s.Clone(); Play(other, "a_jaque_mate"); Assert.That(other.Enemies[0].Alive, Is.True);
            s.Enemies[0].Statuses.Add(StatusKind.Fire, 2); Play(s, "a_jaque_mate"); Assert.That(s.Victory, Is.True); var boss = Fight(HeroKind.Warrior, new[] { C("a_jaque_mate") }, null, -1, Dummy("a", 1000, null, true)); foreach (var kind in new[] { StatusKind.Weak, StatusKind.Poison, StatusKind.Fire }) boss.Enemies[0].Statuses.Add(kind, 2);
            Play(boss, "a_jaque_mate"); Assert.That(boss.Enemies[0].Hp, Is.EqualTo((1000 - 20 + 1) / 2));
        }
        [Test] public void ARequiemPaysWithEverything()
        { var s = Fight(HeroKind.Warrior, new[] { C("m_requiem") }, null, -1, Dummy("a"), Dummy("b")); Play(s, "m_requiem"); Assert.That((s.Hp, Loss(s, 0), Loss(s, 1), s.ExhaustPile.Count), Is.EqualTo(((Big)1, (Big)198, (Big)198, 1))); }
        [Test] public void OnceMoreFromTheStart()
        {
            var s = Fight(HeroKind.Warrior, new[] { C("m_una_vez_mas"), C("m_rosquilla"), C("wr_cabezazo") }, null, -1, Dummy("a", 1000, Hit(30))); Play(s, "m_rosquilla"); Play(s, "wr_cabezazo"); s.EndTurn(); Assert.That(s.Hp, Is.LessThan(75)); Mana(s, 9); if (IndexOf(s, "m_una_vez_mas") < 0) for (var t = 0; t < 6 && IndexOf(s, "m_una_vez_mas") < 0; t++) s.EndTurn();
            Mana(s, 9); var all = s.Hand.Count + s.DrawCount + s.DiscardCount + s.ExhaustedCount; Play(s, "m_una_vez_mas"); Assert.That((s.Hp, s.Hand.Count, s.ExhaustedCount, s.DiscardCount), Is.EqualTo((s.Hero.MaxHp, 5, 0, 0))); Assert.That(s.DrawCount, Is.EqualTo(all - 5));
        }
        [Test] public void WhatWaitsForTheNextTurn()
        {
            var s = Go(HeroKind.Mage, C("m_en_un_descanso"), C("e_recepcion"), C("m_reunir_energia")); Mana(s, 6); Play(s, "e_recepcion"); Play(s, "m_reunir_energia"); Play(s, "m_en_un_descanso"); Assert.That((s.Mana, s.HeroStatuses[StatusKind.SavedMana], s.HeroStatuses[StatusKind.SavedMulti], s.HeroStatuses[StatusKind.SavedCards]), Is.EqualTo(((Big)0, (Big)4, (Big)2, (Big)1)));
            s.EndTurn(); Assert.That((s.Mana, s.MultiNow, s.Hand.Count), Is.EqualTo(((Big)3 + 4, (Big)300, 6))); Assert.That(s.HeroStatuses[StatusKind.SavedMana], Is.EqualTo((Big)0));
            s = Go(HeroKind.Mage, Blow(), C("m_reunir_energia")); Play(s, "hit"); Play(s, "m_reunir_energia"); s.EndTurn(); Assert.That(s.MultiNow, Is.EqualTo((Big)100), "an Ataque was played");
        }
        [Test] public void SleepingNobodyTouchesHer()
        { var s = Fight(HeroKind.Mage, new[] { C("mg_mil_anos_de_siesta") }, null, -1, Dummy("a", 1000, Hit(40))); Play(s, "mg_mil_anos_de_siesta"); s.EndTurn(); Assert.That((s.Hp, s.Mana, s.Hand.Count), Is.EqualTo((s.Hero.MaxHp, (Big)4, 6))); Plan(s.Enemies[0], Hit(40)); s.EndTurn(); Assert.That(s.Hp, Is.LessThan(s.Hero.MaxHp)); }
        [Test] public void PilesThatChangePlaces()
        {
            var s = Go(HeroKind.Mage, Blow(1, 0, "x"), Trick(0, 0, "y"), C("mg_caja_paradoja"), Blow(1, 0, "z")); Play(s, "x"); Play(s, "y"); Play(s, "mg_caja_paradoja"); Assert.That(s.Hand.Select(c => c.Id), Is.EquivalentTo(new[] { "x", "y" })); Assert.That(s.DiscardPile.Any(c => c.Id == "z") && s.DiscardPile.Any(c => c.Id == "mg_caja_paradoja"), Is.True);
            s = Go(HeroKind.Mage, C("mg_potencia")); Mana(s, 6); Play(s, "mg_potencia"); Assert.That(s.Mana, Is.EqualTo((Big)25)); s = Go(HeroKind.Mage, C("mg_caos_total"), Blow(1, 3, "x"), Trick(0, 3, "y")); Play(s, "mg_caos_total"); Assert.That(s.Hand.All(c => s.CardCost(c) == 0) && s.Hand.All(c => c.Id != "x"), Is.True);
        }
        [Test] public void CopiesNewsAndPowers()
        {
            var s = Go(HeroKind.Rogue, Blow(3, 2, "x"), C("r_clones_de_sombra")); Play(s, "r_clones_de_sombra"); Assert.That(s.Hand.Count(c => c.Id == "x" && s.CardCost(c) == 0 && s.IsForged(c)), Is.EqualTo(2));
            s = Go(HeroKind.Rogue, Blow(3, 1, "x"), C("m_ojo_que_copia")); Play(s, "x"); Play(s, "m_ojo_que_copia"); Assert.That(s.Hand.Count(c => c.Id == "x" && s.CardCost(c) == 0), Is.EqualTo(1));
            s = Go(HeroKind.Rogue, C("m_buenas_noticias")); var had = s.Hand.Count; Play(s, "m_buenas_noticias"); Assert.That((s.Hand.Count, s.DiscardPile.Count(c => c.Id == StrategyContent.Wound)), Is.EqualTo((had + 1, 1))); Assert.That(s.Hand.Skip(had - 1).All(c => s.CardCost(c) == 0), Is.True);
            s = Go(HeroKind.Rogue, C("m_fruta_maldita")); Play(s, "m_fruta_maldita"); Assert.That(s.ActivePowerCount, Is.EqualTo(1)); s = Go(HeroKind.Rogue, C("m_barajar_dos_mazos")); var pile = s.DrawCount; Play(s, "m_barajar_dos_mazos"); Assert.That(s.DrawCount, Is.EqualTo(2 * pile));
            s = Deck(HeroKind.Mage, new[] { C("mg_ley_del_ciclo").WithInnate(), C("mg_potencia").WithInnate(), Blow(), Blow() }); Mana(s, 9); Play(s, "mg_ley_del_ciclo"); Play(s, "mg_potencia"); Assert.That(s.ExhaustedCount, Is.EqualTo(1)); s.EndTurn(); Assert.That((s.ExhaustedCount, IndexOf(s, "mg_potencia") >= 0), Is.EqualTo((0, true)));
        }
        [Test] public void DatesThatCannotWait()
        {
            var s = Go(HeroKind.Mage, C("mg_despertador"), C("mg_reloj_parado"), C("mg_segundero")); Mana(s, 9); Play(s, "mg_segundero"); Play(s, "mg_despertador"); var mana = s.Mana; var had = s.Hand.Count; Play(s, "mg_reloj_parado"); Assert.That((s.Mana, s.Hand.Count), Is.EqualTo((mana - 1 + 1 + 1, had - 1 + 2)));
            s.EndTurn(); Assert.That(s.Mana, Is.EqualTo((Big)3 + 2), "and it still was there"); var star = Fight(HeroKind.Mage, new[] { C("mg_despertador") }, With("star_map")); mana = star.Mana; Play(star, "mg_despertador"); Assert.That(star.Mana, Is.EqualTo(mana + 1)); star.EndTurn(); Assert.That(star.Mana, Is.EqualTo((Big)4));
        }

        // ------------------------------------------------------------------ Powers that promise
        [Test] public void ThePromisesOfThePowers()
        {
            var s = Go(HeroKind.Warrior, C("wr_colera_creciente"), C("wr_colera_creciente"), Blow(), Blow()); Mana(s, 9); Play(s, "wr_colera_creciente"); Play(s, "wr_colera_creciente"); Play(s, "hit"); Assert.That(s.Strength, Is.EqualTo((Big)2), "two copies"); Play(s, "hit"); Assert.That(s.Strength, Is.EqualTo((Big)4));
            s = Go(HeroKind.Warrior, C("wr_voluntarios"), Trick(), Trick()); Mana(s, 9); Play(s, "wr_voluntarios"); Play(s, "trick"); Assert.That(s.Soldiers, Is.EqualTo((Big)0)); Play(s, "trick"); Assert.That(s.Soldiers, Is.EqualTo((Big)1)); s = Go(HeroKind.Warrior, C("wr_muralla_de_espejos"), Trick(16)); Play(s, "wr_muralla_de_espejos"); Play(s, "trick"); Assert.That(Loss(s), Is.EqualTo((Big)10));
            s = Fight(HeroKind.Warrior, new[] { C("wr_muro_de_hierro"), Trick(30) }, null, -1, Dummy("a", 1000, Hit(5, 3))); Play(s, "wr_muro_de_hierro"); Play(s, "trick"); s.EndTurn(); Assert.That(s.Strength, Is.EqualTo((Big)6));
            s = Go(HeroKind.Mage, C("mg_pozo_sin_fondo")); Mana(s, 4); Play(s, "mg_pozo_sin_fondo"); s.EndTurn(); Assert.That(Loss(s), Is.EqualTo((Big)27)); s = Go(HeroKind.Mage, C("mg_invierno_sin_fin")); Play(s, "mg_invierno_sin_fin"); s.EndTurn(); Assert.That(s.Enemies[0].Statuses[StatusKind.Water], Is.EqualTo((Big)3));
            s = Go(HeroKind.Rogue, C("r_nido_de_viboras"), Trick(), Trick(), Trick(), Trick()); Play(s, "r_nido_de_viboras"); for (var i = 0; i < 4; i++) { Assert.That(s.Enemies[0].Statuses[StatusKind.Poison], Is.EqualTo((Big)0)); Play(s, "trick"); } Assert.That(s.Enemies[0].Statuses[StatusKind.Poison], Is.EqualTo((Big)5));
            s = Go(HeroKind.Rogue, C("r_manos_de_seda"), Trick(), Trick(), Trick()); Play(s, "r_manos_de_seda"); var mana = s.Mana; for (var i = 0; i < 3; i++) Play(s, "trick"); Assert.That(s.Mana, Is.EqualTo(mana + 1)); s = Rich(Go(HeroKind.Rogue, C("r_invertir_en_una_misma")), 350); Play(s, "r_invertir_en_una_misma"); s.EndTurn(); Assert.That(s.AttackBonusNow, Is.EqualTo((Big)9));
            s = Go(HeroKind.Mage, C("m_contrato_de_estrellas")); Mana(s, 0); Play(s, "m_contrato_de_estrellas"); Assert.That((s.Mana, s.MultiNow, s.Hp), Is.EqualTo(((Big)2, (Big)400, s.Hero.MaxHp))); s.EndTurn(); Assert.That(s.Hp, Is.EqualTo(s.Hero.MaxHp - 3));
            s = Go(HeroKind.Rogue, C("r_fabrica_de_copias")); Play(s, "r_fabrica_de_copias"); s.EndTurn(); Assert.That(s.Hand.Count(s.IsForged), Is.EqualTo(2)); s = Go(HeroKind.Warrior, C("wr_armeria")); Play(s, "wr_armeria"); s.EndTurn(); Assert.That(s.Hand.Count(c => StrategyContent.IsWeapon(c.Id) && s.CardCost(c) == 0), Is.EqualTo(1));
        }

        // ------------------------------------------------------------------ relics
        [Test] public void WithRockBottomNothingGoesDown()
        {
            var s = Fight(HeroKind.Warrior, new[] { C("m_diapason"), Blow(), C("wr_respirar_hondo"), C("wr_soltar_el_golpe") }, With("rock_bottom")); Mana(s, 9); Play(s, "m_diapason"); Play(s, "hit"); Assert.That(s.MultiNow, Is.EqualTo((Big)200)); Play(s, "wr_respirar_hondo"); Play(s, "wr_soltar_el_golpe"); Assert.That(s.ChargeNow, Is.EqualTo((Big)8)); s.EndTurn(); s.EndTurn(); Assert.That((s.MultiNow, s.ChargeNow), Is.EqualTo(((Big)200, (Big)8)));
        }
        [Test] public void RelicsThatChangeEveryBlow()
        {
            Big One(params string[] tags) { var s = Fight(HeroKind.Warrior, new[] { Blow(11, 1), Blow(11, 1) }, With(tags), -1, Dummy("a"), Dummy("b")); return Deals(s, "hit"); }
            Assert.That(One(), Is.EqualTo((Big)15)); Assert.That(One("sacred_heart"), Is.EqualTo((Big)30)); Assert.That(One("one_eye"), Is.EqualTo((Big)30));
            var twice = Fight(HeroKind.Warrior, new[] { Blow(11, 1), Blow(11, 0, "free") }, With("perfect_sight")); Play(twice, "hit"); Assert.That(twice.LastPlay.Casts, Is.EqualTo(2)); Play(twice, "free"); Assert.That(twice.LastPlay.Casts, Is.EqualTo(1), "that one costs nothing");
            var soy = Fight(HeroKind.Warrior, new[] { Blow(11, 1) }, With("soy_milk")); Play(soy, "hit"); Assert.That(Loss(soy), Is.EqualTo((Big)25)); var all = Fight(HeroKind.Warrior, new[] { Blow(11, 1) }, With("brimstone"), -1, Dummy("a"), Dummy("b"), Dummy("c")); Play(all, "hit"); Assert.That(all.Enemies.Select(e => (e.MaxHp - e.Hp).Count()), Is.EqualTo(new[] { 15, 15, 15 }));
            var ball = Fight(HeroKind.Warrior, new[] { Blow(11), Blow(11) }, With("bowling_ball"), -1, Dummy("a"), Dummy("b")); Play(ball, "hit"); Play(ball, "hit"); Assert.That(ball.Enemies.Select(e => (e.MaxHp - e.Hp).Count()), Is.EqualTo(new[] { 30, 15 }));
            var rich = Rich(Fight(HeroKind.Warrior, new[] { Blow(11) }, With("money_power")), 125); Assert.That(Deals(rich, "hit"), Is.EqualTo((Big)17)); var crow = Fight(HeroKind.Warrior, new[] { Blow(11, 1) }, With("crow_feather")); Mana(crow, 1); Assert.That(Deals(crow, "hit"), Is.EqualTo((Big)22));
            var edge = Fight(HeroKind.Warrior, new[] { Blow(11) }, With("double_edge")); edge.CarryStrength(5); Assert.That(Deals(edge, "hit"), Is.EqualTo((Big)25));
        }
        [Test] public void TheNetWantsTwoSkillsBefore()
        { var s = Fight(HeroKind.Warrior, new[] { Trick(), Blow(), Trick(), Trick(), Blow() }, With("volley_net")); Play(s, "trick"); Play(s, "hit"); Assert.That(s.LastPlay.Casts, Is.EqualTo(1)); Play(s, "trick"); Play(s, "trick"); Play(s, "hit"); Assert.That(s.LastPlay.Casts, Is.EqualTo(2)); }
        [Test] public void TheLobstersGoTogether()
        { var s = Fight(HeroKind.Warrior, new[] { Blow(6, 1), Blow(6, 1), Blow(6, 1), Trick() }, With("lobsters")); Play(s, "hit"); Assert.That((Loss(s), s.Mana, IndexOf(s, "hit")), Is.EqualTo(((Big)30, (Big)2, -1))); }
        [Test] public void WhatKeepsHerAlive()
        {
            CombatState Doomed(params string[] tags) { var s = Fight(HeroKind.Mage, new[] { Trick() }, With(tags), -1, Dummy("a", 1000, Hit(500))); s.EndTurn(); return s; }
            Assert.That(Doomed().Defeat, Is.True); Assert.That(Doomed("cat_collar").Hp, Is.EqualTo((Big)1)); var gem = Doomed("soul_gem"); Assert.That((gem.Hp, gem.ManaMaximum), Is.EqualTo((gem.Hero.MaxHp / 4, (Big)2))); Assert.That(Doomed("holy_mantle").Hp, Is.EqualTo((Big)75));
            var cat = Owned("nine_lives"); for (var life = 1; life <= 9; life++) { var s = Fight(HeroKind.Mage, new[] { Trick() }, new[] { cat }, -1, Dummy("a", 1000, Hit(500))); s.EndTurn(); Assert.That((s.Hp, cat.TimesTriggered), Is.EqualTo((s.Hero.MaxHp / 2, life))); } Assert.That(cat.Active, Is.False);
            var wafer = Fight(HeroKind.Mage, new[] { Trick() }, With("holy_wafer"), -1, Dummy("a", 1000, Hit(40))); wafer.EndTurn(); Assert.That(wafer.Hp, Is.EqualTo((Big)45)); var time = Fight(HeroKind.Mage, new[] { Trick() }, With("time_shield"), -1, Dummy("a", 1000, Hit(10))); for (var t = 0; t < 3; t++) { Plan(time.Enemies[0], Hit(10)); time.EndTurn(); } Assert.That((time.Turn, time.Hp), Is.EqualTo((4, (Big)75)));
        }
        [Test] public void TheLanguageOfTheRelics()
        {
            CombatState With1(string tag, HeroKind hero, params CardDefinition[] cards) => Fight(hero, cards, With(tag));
            var s = With1("goat_skull", HeroKind.Warrior, C("wr_cabezazo")); Play(s, "wr_cabezazo"); Assert.That(s.MultiNow, Is.GreaterThan((Big)100)); s = With1("pentagram", HeroKind.Warrior, Blow()); Assert.That(s.AttackBonusNow, Is.EqualTo((Big)7)); s = With1("signed_pact", HeroKind.Warrior, Blow()); Assert.That((s.Hp, s.Mana, s.ManaMaximum), Is.EqualTo(((Big)94, (Big)4, (Big)4)));
            s = With1("song_book", HeroKind.Warrior, Trick(), Trick(), Trick()); for (var i = 0; i < 3; i++) Play(s, "trick"); Assert.That(s.MultiNow, Is.EqualTo((Big)200)); s = With1("nine_volts", HeroKind.Mage); Assert.That(s.Mana, Is.EqualTo((Big)3)); s.EndTurn(); Assert.That(s.Mana, Is.EqualTo((Big)4)); s.EndTurn(); Assert.That(s.Mana, Is.EqualTo((Big)3));
            s = With1("bender_arm", HeroKind.Warrior, Trick(6), Trick(6)); Play(s, "trick"); Assert.That(s.Block, Is.EqualTo((Big)20)); Play(s, "trick"); Assert.That(s.Block, Is.EqualTo((Big)30)); s = With1("millennium_pod", HeroKind.Mage); s.EndTurn(); Assert.That(s.Mana, Is.EqualTo((Big)5)); s = With1("uranium_rod", HeroKind.Mage); s.EndTurn(); s.EndTurn(); Assert.That(Loss(s), Is.EqualTo((Big)2 + 4));
            s = With1("bottomless_rage", HeroKind.Warrior, Blow(), Blow()); s.CarryStrength(40); Play(s, "hit"); Assert.That(s.Strength, Is.EqualTo((Big)44)); s = With1("anvil_heart", HeroKind.Warrior, Trick(20)); Play(s, "trick"); Assert.That(s.Strength, Is.EqualTo((Big)2)); s = With1("titan_blood", HeroKind.Warrior); Assert.That(s.Strength, Is.EqualTo((Big)2));
            s = With1("dynamo", HeroKind.Mage, Element(ElementKind.Fire), Element(ElementKind.Water)); Play(s, "el0"); Play(s, "el1"); Assert.That(s.Mana, Is.EqualTo((Big)4)); s = With1("forked_wand", HeroKind.Mage, Element(ElementKind.Fire)); Play(s, "el0"); Assert.That(s.Reactions.Count, Is.EqualTo(1)); s = With1("mana_tide", HeroKind.Mage); s.EndTurn(); Assert.That((s.ManaMaximum, s.Mana), Is.EqualTo(((Big)4, (Big)4)));
            s = Deck(HeroKind.Rogue, new[] { Trick() }, With("snowball_dice", "eternal_top")); for (var i = 0; i < 14; i++) Play(s, "trick"); Assert.That(s.MultiNow, Is.EqualTo((Big)400)); s = With1("toxic_crown", HeroKind.Rogue, C("r_veneno_dulce")); Play(s, "r_veneno_dulce"); s.EndTurn(); Assert.That(s.Enemies[0].Statuses[StatusKind.Poison], Is.EqualTo((Big)10));
            s = With1("snake_oil", HeroKind.Rogue, C("r_veneno_dulce")); Play(s, "r_veneno_dulce"); Assert.That(s.Enemies[0].Statuses[StatusKind.Poison], Is.EqualTo((Big)8)); s = With1("even_scale", HeroKind.Warrior, C("wr_abrir_la_cicatriz")); var dexterity = s.DexterityNow; Play(s, "wr_abrir_la_cicatriz"); Assert.That((s.Strength, s.DexterityNow), Is.EqualTo(((Big)2, dexterity + 2)));
            s = Rich(With1("thieves_guild", HeroKind.Rogue, C("r_cobrar_el_favor")), 0); Play(s, "r_cobrar_el_favor"); Assert.That(s.MultiNow, Is.GreaterThan((Big)100)); s = With1("copy_eye", HeroKind.Rogue, Blow(3, 1)); Play(s, "hit"); Assert.That(s.Hand.Count(s.IsForged), Is.EqualTo(1)); s = Fight(HeroKind.Rogue, "abcdef".Select(c => Trick(0, 0, "t" + c)).Take(5).Concat(new[] { Blow() }).ToArray(), With("orange_couch", "spyglass")); foreach (var id in new[] { "ta", "tb", "tc", "td", "te", "hit" }) Play(s, id); s.EndTurn(); Assert.That(s.ManaMaximum, Is.EqualTo((Big)4));
        }
        [Test] public void GoldenRelicsCountTwice()
        {
            var s = Fight(HeroKind.Warrior, new[] { Blow(), Blow() }, new[] { Owned("bottomless_rage", ChromaKind.Golden) }); s.CarryStrength(40); Play(s, "hit"); Assert.That(s.Strength, Is.EqualTo((Big)48)); s = Fight(HeroKind.Warrior, new[] { Blow() }, new[] { Owned("pentagram", ChromaKind.Diamond) }); Assert.That(s.AttackBonusNow, Is.EqualTo((Big)4 + 9));
        }

        // ------------------------------------------------------------------ families
        [Test] public void ThreeOfAKindAndSheIsSomethingElse()
        {
            CombatState As(string family, HeroKind hero, params CardDefinition[] cards) { var s = Fight(hero, cards, With(LegendContent.Family(family).Tags.Take(3).ToArray()), -1, Dummy("a"), Dummy("b")); Assert.That(s.Forms.Select(f => f.Id), Is.EqualTo(new[] { family })); Assert.That(s.HeroStatuses[StatusKind.Form], Is.EqualTo((Big)1)); return s; }
            var cat = Fight(HeroKind.Warrior, new[] { Blow(16) }, With("cat_tail", "hairball", "smelly_song")); Play(cat, "hit"); Assert.That(Loss(cat), Is.EqualTo((Big)20 + 10));
            var two = Fight(HeroKind.Warrior, new[] { Blow(16) }, With("cat_tail", "hairball")); Play(two, "hit"); Assert.That((Loss(two), two.Forms.Count()), Is.EqualTo(((Big)20, 0)));
            var angel = Fight(HeroKind.Warrior, new[] { Trick(30) }, With("grail", "candle_wings", "votive_candle")); Play(angel, "trick"); var had = angel.Block; angel.EndTurn(); Assert.That(angel.Block, Is.GreaterThanOrEqualTo(had));
            var demon = Fight(HeroKind.Warrior, new[] { Trick() }, With("pentagram", "goat_skull", "black_taper")); Assert.That(demon.Strength, Is.EqualTo((Big)2)); demon.EndTurn(); demon.EndTurn(); Assert.That(demon.Strength, Is.EqualTo((Big)8));
            var book = Fight(HeroKind.Warrior, new[] { Trick(), Trick(), Trick(), Blow() }, With("prank_manual", "song_book", "pet_book")); foreach (var id in new[] { "trick", "trick", "trick" }) { Play(book, id); Assert.That(book.LastPlay.Casts, Is.EqualTo(1)); } Play(book, "hit"); Assert.That(book.LastPlay.Casts, Is.EqualTo(2));
            var ninja = Fight(HeroKind.Warrior, new[] { Blow(3, 1) }, With("village_band", "smoke_bomb", "monk_wraps")); Play(ninja, "hit"); Assert.That(ninja.Hand.Count(ninja.IsForged), Is.EqualTo(2));
            var robot = Fight(HeroKind.Warrior, new[] { C("wr_abrir_la_cicatriz") }, With("nine_volts", "uranium_rod", "arcane_battery")); Play(robot, "wr_abrir_la_cicatriz"); Assert.That(robot.Strength, Is.EqualTo((Big)4)); As("glutton", HeroKind.Warrior, Blow());
        }

        // ------------------------------------------------------------------ the numbers of an upgrade
        [Test] public void AnUpgradeRaisesSizesAndLeavesPricesAlone()
        {
            Assert.That(C("wr_cabezazo").Upgrade().Effects[0].Commands[0].Amount, Is.EqualTo((Big)3)); Assert.That(C("a_tres_sables").Upgrade().Effects[0].Commands.Select(c => c.Amount), Is.EqualTo(new Big[] { 9, 18 })); Assert.That(C("wr_colera_creciente").Upgrade().Effects[0].Commands[0].Amount, Is.EqualTo((Big)2));
            foreach (var card in LegendContent.Cards) { var up = card.Upgrade(); Assert.That(up.Cost < card.Cost || up.Damage.Value > card.Damage.Value || up.Block > card.Block || up.Draw > card.Draw || up.Effects.Zip(card.Effects, (a, b) => a.Commands.Zip(b.Commands, (x, y) => x.Amount > y.Amount).Any(b2 => b2)).Any(b2 => b2), Is.True, card.Name + " gets better"); }
        }
    }
}
