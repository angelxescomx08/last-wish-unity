using System.Linq;
using LastWish.Domain;
using NUnit.Framework;
using static LastWish.Tests.StrategyContentTests;
namespace LastWish.Tests
{
    /// <summary>The strategies of La Guerrera, La Pícara and the neutral cards (Domain StrategyContent), and what every one of its pieces shares:
    /// upgrades, exhausts, saves, previews, choices, random play.</summary>
    public sealed class StrategyArmsTests
    {
        // ------------------------------------------------------------ El Arsenal
        [Test] public void AWeaponStaysEquippedAndTheNextOneTakesItsPlace()
        {
            var foes = new[] { Dummy("a"), Dummy("b") }; var state = Fight(HeroKind.Warrior, new[] { Card(StrategyContent.Spear), Card(StrategyContent.Mace), Filler("hit", 0, 10), Filler("hit", 0, 10) }, null, -1, foes);
            Play(state, StrategyContent.Spear); Assert.That(state.Equipped.Single().Id, Is.EqualTo(StrategyContent.Spear)); Assert.That(state.DiscardPile, Is.Empty); Play(state, "hit"); Assert.That(foes.Select(Lost), Is.EqualTo(new[] { 14, 7 }));
            Play(state, StrategyContent.Mace); Assert.That(state.Equipped.Single().Id, Is.EqualTo(StrategyContent.Mace)); Assert.That(state.DiscardPile.Any(c => c.Id == StrategyContent.Spear), Is.True); Play(state, "hit"); Assert.That(foes.Select(Lost), Is.EqualTo(new[] { 14 + 14 + 3, 7 }));
            state.EndTurn(); Assert.That(state.Equipped.Count, Is.EqualTo(1), "it stays");
        }
        [Test] public void TheMaceAddsTheWholeStrengthAndTheAxeWantsHeavyAttacks()
        {
            var state = Fight(HeroKind.Warrior, new[] { Card(StrategyContent.Mace), Filler("hit", 0, 10) }); Set(state, "Strength", 5); Play(state, StrategyContent.Mace); Play(state, "hit"); Assert.That(1000 - state.EnemyHp, Is.EqualTo(10 + 4 + 5 + 3 + 5));
            var axe = Fight(HeroKind.Warrior, new[] { Card(StrategyContent.Axe), Filler("light", 1, 10), Filler("heavy", 2, 10) }, With("combat_amulet")); Play(axe, StrategyContent.Axe); Play(axe, "light"); Assert.That(1000 - axe.EnemyHp, Is.EqualTo(14)); Play(axe, "heavy"); Assert.That(1000 - axe.EnemyHp, Is.EqualTo(14 + 22));
        }
        [Test] public void TheScytheCarriesWhatIsLeftFromOneToTheNext()
        {
            var foes = new[] { Dummy("a", 10), Dummy("b", 10), Dummy("c", 100) }; var state = Fight(HeroKind.Warrior, new[] { Card(StrategyContent.Scythe), Filler("hit", 0, 46) }, null, -1, foes); Play(state, StrategyContent.Scythe); var hand = state.Hand.Count; Play(state, "hit");
            Assert.That(foes[0].Alive, Is.False); Assert.That(foes.Sum(Lost), Is.EqualTo(50), "50 of damage and not a point lost"); Assert.That(state.Hand.Count, Is.EqualTo(hand - 1 + foes.Count(f => !f.Alive)));
        }
        [Test] public void SwappingThrowsTheOldWeaponAndTheMistressCarriesThemAll()
        {
            var state = Deck(HeroKind.Warrior, new[] { Card(StrategyContent.Spear).WithInnate(), Card("wr_cambiar_de_arma").WithInnate(), Card("wr_maestra_de_armas").WithInnate(), Filler().WithInnate(), Filler().WithInnate(), Card(StrategyContent.Mace), Filler("under"), Filler("under"), Filler("under"), Filler("under"), Filler("under") }, With("combat_amulet"));
            Play(state, StrategyContent.Spear); Play(state, "wr_cambiar_de_arma"); Assert.That(state.Equipped.Single().Id, Is.EqualTo(StrategyContent.Mace), "the only one there is: nobody asks"); Assert.That(1000 - state.EnemyHp, Is.EqualTo(22)); Assert.That(state.DiscardPile.Any(c => c.Id == StrategyContent.Spear), Is.True);
            Play(state, "wr_maestra_de_armas"); Assert.That(state.Equipped.Count, Is.EqualTo(2 + 3), "hers and three more"); Assert.That(state.DiscardPile.Any(c => c.Id == StrategyContent.Spear), Is.False);
            var belt = Fight(HeroKind.Warrior, new[] { Card(StrategyContent.Spear), Card(StrategyContent.Mace), Card(StrategyContent.Axe) }, With("twin_scabbard")); Assert.That(belt.Equipped.Count, Is.EqualTo(1), "it starts with one"); Play(belt, StrategyContent.Spear); Play(belt, StrategyContent.Mace); Assert.That(belt.Equipped.Count, Is.EqualTo(2)); Play(belt, StrategyContent.Axe); Assert.That(belt.Equipped.Select(c => c.Id), Is.EqualTo(new[] { StrategyContent.Mace, StrategyContent.Axe }));
        }

        // ------------------------------------------------------------ El Martirio
        [Test] public void HeridasEnterAreDrawnWithPrideAndAreStitched()
        {
            var state = Fight(HeroKind.Warrior, new[] { Card("wr_golpe_imprudente") }); Play(state, "wr_golpe_imprudente"); Assert.That(1000 - state.EnemyHp, Is.EqualTo(16)); Assert.That(state.WoundCount, Is.EqualTo(1));
            var pain = Deck(HeroKind.Warrior, new[] { Card("wr_orgullo_de_cicatrices"), Card("wr_tragarse_el_dolor"), Card("wr_costuras"), Filler(), Filler(), Filler("last") }, With("thorn_rosary"));
            Play(pain, "wr_orgullo_de_cicatrices"); Play(pain, "wr_tragarse_el_dolor"); Assert.That(pain.Mana, Is.EqualTo(3)); Assert.That(pain.DrawPile.Count(c => c.Id == StrategyContent.Wound), Is.EqualTo(2)); Assert.That(pain.Strength, Is.EqualTo(0));
            pain.EndTurn(); Assert.That(pain.Strength, Is.EqualTo(4)); Assert.That(pain.Hand.Count, Is.EqualTo(7), "Rosario: one more for each"); Assert.That(IndexOf(pain, "wr_costuras"), Is.GreaterThanOrEqualTo(0)); Play(pain, "wr_costuras"); Assert.That(pain.Block, Is.EqualTo(12)); Assert.That(pain.WoundCount, Is.EqualTo(0)); Assert.That(pain.ExhaustPile.Count, Is.EqualTo(2));
        }
        [Test] public void UsefulPainPlaysTheHeridasAndTheMartyrdomCountsThem()
        {
            var state = Fight(HeroKind.Warrior, new[] { Card("wr_dolor_util"), CombatState.StatusCard(StrategyContent.Wound), CombatState.StatusCard(StrategyContent.Wound) }); Assert.That(state.PlayBlock(state.Hand[1]), Is.Not.Empty); Play(state, "wr_dolor_util"); Play(state, StrategyContent.Wound); Assert.That(1000 - state.EnemyHp, Is.EqualTo(14)); Assert.That(state.DiscardPile.Single().Id, Is.EqualTo(StrategyContent.Wound));
            var foes = new[] { Dummy("a"), Dummy("b") }; var wound = CombatState.StatusCard(StrategyContent.Wound); var end = Fight(HeroKind.Warrior, new[] { Card("wr_el_martirio"), Card("wr_golpe_imprudente"), wound, wound, wound }, null, -1, foes); Play(end, "wr_golpe_imprudente", 1); Play(end, "wr_el_martirio"); Assert.That(foes.Select(Lost), Is.EqualTo(new[] { 6 * 8, 6 * 8 + 16 }));
        }
        [Test] public void TheOathDaggerChargesEverybodyFiveTimes()
        {
            var foes = new[] { Dummy("a", 100), Dummy("b", 500) }; var state = Fight(HeroKind.Warrior, new[] { Card("wr_juramento_de_sangre"), Card("wr_juramento_de_sangre") }, With("oath_dagger"), -1, foes); Play(state, "wr_juramento_de_sangre"); Assert.That(foes.Select(Lost), Is.EqualTo(new[] { 20, 20 })); Play(state, "wr_juramento_de_sangre"); Assert.That(foes.Select(Lost), Is.EqualTo(new[] { 40, 40 }), "every time");
            Assert.That(state.Soldiers, Is.EqualTo(2 + 3), "the second one with Furia");
        }

        // ------------------------------------------------------------ La Carga
        [Test] public void AHeldBlowIsKeptAndLetGoLater()
        {
            var foes = new[] { Dummy("a"), Dummy("b") }; var state = Fight(HeroKind.Warrior, new[] { Card("wr_contener_el_brazo"), Filler("hit", 1, 20), Card("wr_cerrar_la_guardia"), Card("wr_soltar_el_golpe") }, With("bandaged_fist"), -1, foes); Assert.That(state.ChargeNow, Is.EqualTo(20));
            Play(state, "wr_contener_el_brazo"); Assert.That(state.HoldsNextAttack, Is.True); Play(state, "hit"); Assert.That(state.EnemyHp, Is.EqualTo(1000)); Assert.That(state.ChargeNow, Is.EqualTo(44)); Assert.That(state.HoldsNextAttack, Is.False);
            Play(state, "wr_cerrar_la_guardia"); Assert.That(state.Block, Is.EqualTo(20)); Assert.That(state.ChargeNow, Is.EqualTo(50)); Play(state, "wr_soltar_el_golpe"); Assert.That(1000 - state.EnemyHp, Is.EqualTo(4 + 4 + 2 * 50), "twice what she kept"); Assert.That(state.ChargeNow, Is.EqualTo(0)); Assert.That(state.HeroStatuses[StatusKind.Charge], Is.EqualTo(0));
        }
        [Test] public void FourQuietTurnsDoubleTheChargeEachTime()
        {
            var foes = new[] { Dummy("a"), Dummy("b") }; var state = Deck(HeroKind.Warrior, new[] { Card("wr_aguantar_la_respiracion"), Card("wr_golpe_del_juicio"), new CardDefinition("load", "Carga", 0, 0, 0, effects: new[] { new EffectLayer(EffectCondition.Always, 0, commands: new[] { new CardCommand(CommandKind.Charge, 30) }) }, kind: CardKind.Skill) }, null, foes); state.Invincible = true;
            Play(state, "load"); Play(state, "wr_aguantar_la_respiracion"); for (var i = 0; i < 4; i++) state.EndTurn(); Assert.That(state.ChargeNow, Is.EqualTo(672), "42, 84, 168, 336, 672"); foreach (var foe in foes) foe.Damage(0); Play(state, "wr_golpe_del_juicio"); Assert.That(state.ChargeNow, Is.EqualTo(2 * 682), "ten more, doubled and not spent"); Assert.That(foes.All(f => !f.Alive), Is.True);
            Assert.That(state.ExhaustPile, Is.Empty, "it can judge again");
        }

        // ------------------------------------------------------------ La Legión
        [Test] public void SoldadosStrikeAndFallForHer()
        {
            var foe = Dummy("a", 1000, Hit(23)); var state = Fight(HeroKind.Warrior, new[] { Card("wr_llamar_a_filas"), Card("wr_muro_de_escudos"), Filler() }, With("recruit_drum", "roll_of_fallen"), -1, foe); Assert.That(state.Soldiers, Is.EqualTo(2));
            Play(state, "wr_llamar_a_filas"); Assert.That(state.Soldiers, Is.EqualTo(4)); Play(state, "wr_muro_de_escudos"); Assert.That(state.Block, Is.EqualTo(5 + 4 + 12)); state.EndTurn();
            Assert.That(Lost(foe), Is.EqualTo(8)); Assert.That(state.Hp, Is.EqualTo(state.Hero.MaxHp), "2 got through the block: a Soldado stopped them"); Assert.That(state.Soldiers, Is.EqualTo(3)); Assert.That(state.Strength, Is.EqualTo(2));
        }
        [Test] public void TheChargeOfTheLegionAndTheLastQueen()
        {
            var foes = new[] { Dummy("a", 70), Dummy("b", 1000) }; var state = Fight(HeroKind.Warrior, new[] { Card("wr_la_ultima_reina"), Card("wr_a_la_carga"), Card("wr_llamar_a_filas"), Card("wr_llamar_a_filas") }, With("combat_amulet", "combat_amulet", "combat_amulet", "combat_amulet"), -1, foes); Set(state, "Strength", 2);
            Play(state, "wr_la_ultima_reina"); Play(state, "wr_llamar_a_filas"); Play(state, "wr_llamar_a_filas"); Play(state, "wr_a_la_carga", 0); Assert.That(foes[0].Alive, Is.False, "eight blows of 9"); Assert.That(state.Soldiers, Is.EqualTo(9), "the fallen one rises with her"); Assert.That(state.SoldierBlow, Is.EqualTo(4), "their 2 and her Strength");
            var run = new RunState(HeroKind.Warrior, 5, EnemyRoster.Expanded); run.AfterCombat(state); Assert.That(run.CarriedSoldiers, Is.EqualTo(9)); Assert.That(RunState.FromSave(run.CreateSave()).CarriedSoldiers, Is.EqualTo(9)); Assert.That(run.CreateCombat(new[] { Dummy() }).Soldiers, Is.EqualTo(9));
        }
        [Test] public void LeadKnucklesAndMortar()
        {
            var state = Fight(HeroKind.Warrior, new[] { Filler("hit", 0, 10), Filler("hit", 0, 10) }, With("lead_knuckles")); Set(state, "Strength", 6); Play(state, "hit"); Assert.That(1000 - state.EnemyHp, Is.EqualTo(10 + 4 + 18)); Play(state, "hit"); Assert.That(1000 - state.EnemyHp, Is.EqualTo(32 + 20));
            var wall = Fight(HeroKind.Warrior, new[] { Filler("wall", 0, 0, 9), Filler("wall", 0, 0, 9) }, With("mortar")); var hand = wall.Hand.Count; Play(wall, "wall"); Assert.That(wall.Hand.Count, Is.EqualTo(hand)); Play(wall, "wall"); Assert.That(wall.Hand.Count, Is.EqualTo(hand - 1), "once a turn");
        }

        // ------------------------------------------------------------ La Falsificadora
        [Test] public void AFalseCopyIsPlayedOnceAndNeverCopiesItself()
        {
            var state = Fight(HeroKind.Rogue, new[] { Filler("hit", 1, 5), Card(StrategyContent.CheapCopy), Card(StrategyContent.CheapCopy), Card("r_firma_falsa") }); Play(state, "hit"); Play(state, StrategyContent.CheapCopy); var copy = state.Hand[IndexOf(state, "hit")]; Assert.That(state.IsForged(copy), Is.True); Assert.That(state.CardCost(copy), Is.EqualTo(1));
            Play(state, "r_firma_falsa"); Assert.That(state.CardCost(copy), Is.EqualTo(0)); Play(state, "hit"); Assert.That(state.ExhaustPile.Single(), Is.SameAs(copy)); Play(state, StrategyContent.CheapCopy); Play(state, "hit"); Assert.That(1000 - state.EnemyHp, Is.EqualTo(3 * 11));
        }
        [Test] public void TwinsAndTheMasterpiece()
        {
            var state = Fight(HeroKind.Rogue, new[] { Card("r_gemelas_sospechosas"), Filler("a", 0, 5), Filler("b"), Filler("c"), Card("r_obra_maestra") }); Play(state, "r_obra_maestra"); Assert.That(state.Pick, Is.Not.Null); Assert.That(state.CanPlay(0), Is.False); Assert.That(state.EndTurn(), Is.False);
            Assert.That(state.Pick.Options.Count, Is.EqualTo(4)); Assert.That(state.Choose(9), Is.False); Assert.That(state.Choose(state.Pick.Options.ToList().FindIndex(c => c.Id == "r_gemelas_sospechosas")), Is.True); Assert.That(state.Pick, Is.Null); Assert.That(state.Hand.All(c => c.Id == "r_gemelas_sospechosas"), Is.True); Assert.That(state.Hand.Count(state.IsForged), Is.EqualTo(3));
            Play(state, "r_gemelas_sospechosas"); Assert.That(1000 - state.EnemyHp, Is.EqualTo(9 + 6 + 2 * 10), "three left in the hand: two repeat");
        }
        [Test] public void TheFakeBillAndThePress()
        {
            var state = Deck(HeroKind.Rogue, new[] { Filler("a", 0, 1), Filler("b", 0, 1), Filler("c", 0, 1) }, With("fake_bill", "pocket_press")); Assert.That(state.Hand.Count, Is.EqualTo(4)); var copy = state.Hand.Single(state.IsForged); state.Play(state.Hand.ToList().IndexOf(copy), 0); Assert.That(state.DiscardPile.Single(), Is.SameAs(copy)); Assert.That(state.ExhaustPile, Is.Empty);
        }

        // ------------------------------------------------------------ La Bestia
        [Test] public void ThreePiecesWakeTheBeastAndFiveMakeItWhole()
        {
            var two = StrategyContent.BeastPieces.Take(2).Select(Card).ToArray(); var none = Fight(HeroKind.Warrior, two.Concat(new[] { Filler("hit", 0, 10) }).ToArray()); Play(none, "hit"); Assert.That(1000 - none.EnemyHp, Is.EqualTo(14)); Assert.That(none.HeroStatuses[StatusKind.Beast], Is.EqualTo(0));
            var collar = Fight(HeroKind.Warrior, two.Concat(new[] { Filler("hit", 0, 10) }).ToArray(), With("beast_collar")); Assert.That(collar.BeastPieces, Is.EqualTo(3)); Play(collar, "hit"); Assert.That(1000 - collar.EnemyHp, Is.EqualTo(21)); Assert.That(collar.HeroStatuses[StatusKind.Beast], Is.EqualTo(3));
            var whole = Deck(HeroKind.Warrior, StrategyContent.BeastPieces.Select(Card).Concat(Enumerable.Range(0, 20).Select(i => Filler())).ToArray()); Assert.That(whole.Hand.Count, Is.EqualTo(10)); Assert.That(whole.Hand.Count(c => StrategyContent.IsBeastPiece(c.Id)), Is.EqualTo(5)); Assert.That(whole.Hand.Where(c => StrategyContent.IsBeastPiece(c.Id)).All(c => whole.CardCost(c) == 0), Is.True);
            Play(whole, "a_garra_de_la_bestia"); whole.EndTurn(); Assert.That(whole.Hand.Count(c => StrategyContent.IsBeastPiece(c.Id)), Is.EqualTo(5));
        }
        [Test] public void TheEyeMakesTheAttacksItFindsFree()
        {
            var state = Deck(HeroKind.Warrior, new[] { Card("m_ojo_de_la_bestia").Upgrade().WithInnate(), Filler("f").WithInnate(), Filler("f").WithInnate(), Filler("f").WithInnate(), Filler("f").WithInnate(), Filler("dear", 3, 5), Filler("dear", 3, 5) }); Play(state, "m_ojo_de_la_bestia");
            Assert.That(state.Hand.Where(c => c.Id == "dear").Select(state.CardCost), Is.EqualTo(new[] { 0, 0 })); Play(state, "dear"); Assert.That(state.Mana, Is.EqualTo(3)); state.EndTurn(); Assert.That(state.Hand.Where(c => c.Id == "dear").All(c => state.CardCost(c) == 3), Is.True);
        }

        // ------------------------------------------------------------ El Acaparador and support
        [Test] public void TheBiggerTheDeckTheBetter()
        {
            var cards = new[] { Card("e_todo_sirve"), Card("a_torre_de_cartas"), Card("m_acaparar") }.Select(c => c.WithInnate()).Concat(Enumerable.Range(0, 37).Select(i => Filler())).ToArray(); var state = Deck(HeroKind.Rogue, cards); Play(state, "e_todo_sirve"); Assert.That(state.Block, Is.EqualTo(5 + 3 + 10)); Play(state, "a_torre_de_cartas"); Assert.That(1000 - state.EnemyHp, Is.EqualTo(80)); Play(state, "m_acaparar"); Assert.That(state.HoardsReward, Is.True);
            var library = Deck(HeroKind.Rogue, new[] { Card("m_biblioteca_infinita").WithInnate() }.Concat(Enumerable.Range(0, 29).Select(i => Filler())).ToArray()); Play(library, "m_biblioteca_infinita"); library.EndTurn(); Assert.That(library.Hand.Count, Is.EqualTo(7));
        }
        [Test] public void TheKnotTheCompassAndTheAshes()
        {
            var state = Fight(HeroKind.Rogue, new[] { Card("m_nudo_en_el_panuelo"), Filler("dear", 3, 5), Filler("other", 2) }); Play(state, "m_nudo_en_el_panuelo"); Assert.That(state.Pick.Kind, Is.EqualTo(CommandKind.Knot)); state.Choose(state.Pick.Options.ToList().FindIndex(c => c.Id == "dear")); Assert.That(IndexOf(state, "dear"), Is.EqualTo(-1)); state.EndTurn(); Assert.That(state.Hand.Count, Is.EqualTo(6)); Assert.That(state.CardCost(state.Hand[IndexOf(state, "dear")]), Is.EqualTo(2));
            var compass = Deck(HeroKind.Rogue, new[] { Card("m_brujula_vieja").WithInnate() }.Concat(Enumerable.Range(0, 12).Select(i => Filler("c" + i))).ToArray()); Play(compass, "m_brujula_vieja"); Assert.That(compass.Pick.Options.Select(c => c.Id).Distinct().Count(), Is.EqualTo(4)); var chosen = compass.Pick.Options[2]; compass.Choose(2); Assert.That(compass.Hand.Any(c => ReferenceEquals(c, chosen)), Is.True); Assert.That(compass.DrawPile.Any(c => ReferenceEquals(c, chosen)), Is.False);
            var ashes = Fight(HeroKind.Rogue, new[] { Card("e_corazon_de_la_bestia"), Card("m_revolver_la_ceniza") }, With("ash_urn")); Play(ashes, "e_corazon_de_la_bestia"); Play(ashes, "m_revolver_la_ceniza"); Assert.That(IndexOf(ashes, "e_corazon_de_la_bestia"), Is.GreaterThanOrEqualTo(0)); Assert.That(ashes.ExhaustPile.Single().Id, Is.EqualTo("m_revolver_la_ceniza"));
        }
        [Test] public void TheUrnTheLanternAndTheMusicBox()
        {
            var urn = Fight(HeroKind.Rogue, new[] { Card("m_acaparar"), Card("m_acaparar"), Card("m_acaparar") }, With("ash_urn")); for (var i = 0; i < 3; i++) Play(urn, "m_acaparar"); Assert.That(urn.Mana, Is.EqualTo(4), "one for every two");
            var lamp = Fight(HeroKind.Rogue, new[] { Filler() }, With("vigil_lantern")); for (var i = 0; i < 2; i++) lamp.EndTurn(); Assert.That(lamp.Block, Is.EqualTo(0)); lamp.EndTurn(); Assert.That(lamp.Block, Is.EqualTo(7));
            var box = Fight(HeroKind.Warrior, new[] { Filler() }, With("music_box", "scar", "war_bracer", "bandaged_fist", "recruit_drum")); Assert.That(box.Strength, Is.EqualTo(2)); box.EndTurn(); Assert.That(box.ChargeNow, Is.EqualTo(20)); box.EndTurn(); Assert.That(box.Strength, Is.EqualTo(4)); Assert.That(box.Block, Is.EqualTo(20)); Assert.That(box.ChargeNow, Is.EqualTo(40)); Assert.That(box.Soldiers, Is.GreaterThanOrEqualTo(1), "one more, unless the first one fell"); Assert.That(Told(box, "music_box"), Is.True); box.EndTurn(); Assert.That(box.Strength, Is.EqualTo(4)); box.EndTurn(); box.EndTurn(); Assert.That(box.Strength, Is.EqualTo(6), "and again on turn 6");
        }
        [Test] public void TheWheelbarrowAndTheDowsingRod()
        {
            var run = new RunState(HeroKind.Warrior, 7, EnemyRoster.Expanded); run.AcquireRelic("wheelbarrow"); var gold = run.Gold; var max = run.MaxHp; var hp = run.Hp; run.AddCard(Card("wr_llamar_a_filas")); Assert.That(run.Gold, Is.EqualTo(gold + 10)); Assert.That(run.MaxHp, Is.EqualTo(max + 2)); Assert.That(run.Hp, Is.EqualTo(hp + 2));
            for (var i = 0; i < 6; i++) run.AddCard(Card("wr_muro_de_escudos")); Assert.That(StrategyContent.MainStrategy(run.Deck), Is.EqualTo("legion")); run.AcquireRelic("dowsing_rod");
            for (var room = 0; room < 12; room++) { var cards = run.PickRewardCards("r" + room); Assert.That(cards.Count(c => StrategyContent.StrategiesOf(c.Card).Contains("legion")), Is.GreaterThanOrEqualTo(2)); Assert.That(cards.Select(c => c.Card.Id).Distinct().Count(), Is.EqualTo(cards.Count)); }
        }

        // ------------------------------------------------------------ what they all share
        [Test] public void ThereAreSixtyFiveCardsAndThirtyRelics()
        {
            Assert.That(StrategyContent.Cards.Count, Is.EqualTo(65)); Assert.That(StrategyContent.Relics.Count, Is.EqualTo(30)); Assert.That(StrategyContent.Cards.GroupBy(c => c.ClassId).ToDictionary(g => g.Key, g => g.Count()), Is.EquivalentTo(new System.Collections.Generic.Dictionary<string, int> { ["mage"] = 27, ["warrior"] = 22, ["rogue"] = 4, ["neutral"] = 12 }));
            Assert.That(RunContent.Cards.Select(c => c.Id).Distinct().Count(), Is.EqualTo(RunContent.Cards.Count)); Assert.That(RunContent.Cards.Select(c => c.Name).Distinct().Count(), Is.EqualTo(RunContent.Cards.Count)); Assert.That(RunContent.Relics.Select(r => r.Tag).Distinct().Count(), Is.EqualTo(RunContent.Relics.Count)); Assert.That(RunContent.Relics.Select(r => r.Name).Distinct().Count(), Is.EqualTo(RunContent.Relics.Count));
            Assert.That(RunContent.Cards.Count(c => c.ClassId == "mage"), Is.EqualTo(131), "and 3 starters: 134"); Assert.That(RunContent.Cards.Count(c => c.ClassId == "warrior"), Is.EqualTo(132)); Assert.That(RunContent.Cards.Count(c => c.ClassId == "rogue"), Is.EqualTo(133)); Assert.That(RunContent.Cards.Count(c => c.ClassId == "neutral"), Is.EqualTo(105));
        }
        [Test] public void EveryUpgradeDoesMoreOrCostsLess()
        {
            foreach (var card in StrategyContent.Cards)
            {
                var plus = card.Upgrade(); Assert.That(plus.Name, Is.EqualTo(card.Name + "+")); Assert.That(plus.Upgraded, Is.True);
                Big Worth(CardDefinition c) => c.Damage.Value + c.Block + 5 * c.Draw - 5 * c.Cost + c.Effects.Sum(l => l.Commands.Sum(k => (k.Kind == CommandKind.InfiniteLibrary ? -1 : 1) * k.Amount.CountLong() + k.Times));
                Assert.That(Worth(plus) > Worth(card) || StrategyContent.IsWeapon(card.Id), Is.True, card.Name);
            }
        }
        [Test] public void OnlyTheMenuRunOffersThem()
        {
            var original = new RunState(HeroKind.Mage, 3); var menu = new RunState(HeroKind.Mage, 3, EnemyRoster.Expanded); foreach (var card in StrategyContent.Cards) { Assert.That(original.Offers(card.Id), Is.False); Assert.That(menu.Offers(card.Id), Is.True); } foreach (var relic in StrategyContent.Relics) { Assert.That(original.Offers(relic.Id), Is.False); Assert.That(menu.Offers(relic.Id), Is.True); }
        }
        [Test] public void PreviewsNeverTouchTheFight()
        {
            foreach (var card in StrategyContent.Cards)
            {
                var state = Fight(HeroKind.Mage, new[] { card, Card(StrategyContent.Page), Card("mg_carta_al_futuro"), Card("wr_llamar_a_filas") }, With("combat_amulet", "combat_amulet", "combat_amulet"), -1, Dummy("a", 300, Hit(12)), Dummy("b", 300)); state.Target.Statuses.Add(StatusKind.Frozen, 1);
                string Sketch() => string.Join("|", state.Hp, state.Block, state.Mana, state.ManaOwed, state.ChargeNow, state.Soldiers, state.Equipped.Count, state.Dates.Count, state.WrittenLines.Count, state.Pick == null, string.Join(",", state.Hand.Select(c => c.Name + c.Growth)), state.DrawCount, state.DiscardCount, state.ExhaustedCount, string.Join(",", state.Enemies.Select(e => e.Id + e.Hp + ";" + string.Join(".", e.Statuses.Active))));
                var before = Sketch(); var copy = state.Clone(); copy.PlayCard(0); while (copy.Pick != null) copy.Choose(0); copy.EndTurn(); Assert.That(Sketch(), Is.EqualTo(before), card.Name);
            }
        }
        [Test] public void RandomFightsWithEverythingAlwaysGoOn()
        {
            for (var seed = 0; seed < 240; seed++)
            {
                var rng = new System.Random(seed); var hero = (HeroKind)(seed % 3); var own = RunContent.Cards.Where(c => c.ClassId == "neutral" || c.ClassId == RunContent.ClassOf(hero)).ToArray();
                var deck = Enumerable.Range(0, 18 + seed % 30).Select(i => rng.Next(3) == 0 ? own[rng.Next(own.Length)] : StrategyContent.Cards[rng.Next(StrategyContent.Cards.Count)]).Select(c => rng.Next(4) == 0 ? c.Upgrade() : c).Select(c => rng.Next(6) == 0 ? c.WithChroma(ChromaKind.Golden) : c).ToArray();
                var relics = StrategyContent.Relics.Where(r => rng.Next(3) == 0).Select(r => new OwnedRelic(r)).ToArray(); var floor = 1 + seed % 4; var foes = EnemyCatalog.RollEncounter(new PyRandom(seed), floor, "r" + seed, 0, EnemyRoster.Expanded);
                var state = new CombatState(HeroDefinition.OriginalFor(hero), deck, seed, -1, foes, relics: relics);
                for (var turn = 0; turn < 25 && !state.Finished; turn++)
                {
                    for (var play = 0; play < 25 && !state.Finished; play++)
                    {
                        while (state.Pick != null) Assert.That(state.Choose(rng.Next(state.Pick.Options.Count)), Is.True);
                        var options = Enumerable.Range(0, state.Hand.Count).Where(state.CanPlay).ToArray(); if (options.Length == 0 || state.Finished) break;
                        var alive = Enumerable.Range(0, state.Enemies.Count).Where(i => state.Enemies[i].Alive).ToArray(); state.Play(options[rng.Next(options.Length)], alive[rng.Next(alive.Length)]);
                        Assert.That(state.Hand.Count, Is.LessThanOrEqualTo(10)); Assert.That(state.Mana, Is.GreaterThanOrEqualTo(0)); Assert.That(state.Enemies.Any(e => e.Alive) || state.Victory || state.Defeat, Is.True);
                    }
                    while (state.Pick != null) state.Choose(0);
                    if (!state.Finished) Assert.That(state.EndTurn(), Is.True);
                    while (state.Pick != null) state.Choose(0);
                }
            }
        }
    }
}
