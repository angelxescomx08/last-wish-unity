using System.Collections.Generic;
using System.Linq;
using LastWish.Domain;
using NUnit.Framework;
namespace LastWish.Tests
{
    /// <summary>The cards and relics that make whole strategies (Domain StrategyContent): the Mage's half and what they all share. La Guerrera, La
    /// Pícara and the neutral ones are in <see cref="StrategyArmsTests"/>.</summary>
    public sealed class StrategyContentTests
    {
        internal static OwnedRelic Owned(string tag, ChromaKind chroma = ChromaKind.None) => new OwnedRelic(RunContent.Relics.Single(r => r.Tag == tag), chroma);
        internal static CardDefinition Card(string id) => RunContent.Cards.Concat(ComboContent.Tokens).Single(c => c.Id == id);
        internal static CardDefinition Filler(string id = "filler", int cost = 0, int damage = 0, int block = 0) => new CardDefinition(id, "Carta", cost, damage, block);
        internal static EnemyIntent Hit(int damage, int hits = 1) => new EnemyIntent(IntentKind.Attack, damage, hits, "Golpe", "hit");
        internal static EnemyIntent Wait() => new EnemyIntent(IntentKind.Block, 0);
        internal static void Plan(EnemyState enemy, EnemyIntent intent) => typeof(EnemyState).GetProperty("Intent").SetValue(enemy, intent);
        internal static void Set(CombatState state, string property, int value) => typeof(CombatState).GetProperty(property).SetValue(state, (Big)value);
        internal static EnemyState Dummy(string id = "e", int hp = 1000, EnemyIntent intent = null, bool boss = false)
        { var enemy = new EnemyState(id, new EnemyDefinition("fixture", "Objetivo", "wraith", hp, boss), 1, hp); Plan(enemy, intent ?? Wait()); return enemy; }
        /// <summary>A fight whose opening hand holds <paramref name="cards"/> in that order, over a pile of harmless cards.</summary>
        internal static CombatState Fight(HeroKind hero, CardDefinition[] cards, OwnedRelic[] relics = null, int hp = -1, params EnemyState[] enemies) =>
            new CombatState(HeroDefinition.OriginalFor(hero), cards.Select(c => c.WithInnate()).Concat(Enumerable.Range(0, 12).Select(i => Filler())), 42, hp,
                enemies.Length > 0 ? enemies : new[] { Dummy() }, relics: relics ?? new OwnedRelic[0]);
        internal static CombatState Deck(HeroKind hero, CardDefinition[] deck, OwnedRelic[] relics = null, params EnemyState[] enemies) =>
            new CombatState(HeroDefinition.OriginalFor(hero), deck, 42, -1, enemies.Length > 0 ? enemies : new[] { Dummy() }, relics: relics ?? new OwnedRelic[0]);
        internal static int IndexOf(CombatState state, string id) => state.Hand.ToList().FindIndex(c => c.Id == id);
        internal static void Play(CombatState state, string id, int target = 0)
        { var at = IndexOf(state, id); Assert.That(at, Is.GreaterThanOrEqualTo(0), id + " in hand"); var r = state.Play(at, target); Assert.That(r.Success, Is.True, id + ": " + r.Message); }
        internal static bool Told(CombatState state, string kind) => state.UniqueEvents.Any(e => e.Kind == kind);
        internal static CardDefinition Element(ElementKind e, int stacks = 2) => new CardDefinition("el" + (int)e, "E", 0, 0, 0, effects: new[] { new EffectLayer(EffectCondition.Always, 0, element: e, stacks: stacks) }, kind: CardKind.Skill);
        internal static int Lost(EnemyState e) => (e.MaxHp - e.Hp).Count();
        internal static OwnedRelic[] With(params string[] tags) => tags.Select(t => Owned(t)).ToArray();
        private static readonly CardDefinition Air = Element(ElementKind.Air), Water = Element(ElementKind.Water);
        private static CardDefinition Page(params PageLine[] lines) => lines.Aggregate(Card(StrategyContent.Page), StrategyContent.Write);

        // ------------------------------------------------------------ El Grimorio
        [Test] public void ThePageOfTheDesignDocumentReadsFourTimesAndHitsForSixtyFour()
        {
            var page = Page(PageLine.Red, PageLine.Fire, PageLine.Water, PageLine.Echo, PageLine.Echo);
            Assert.That(StrategyContent.Lines(page), Is.EqualTo(new[] { PageLine.Red, PageLine.Fire, PageLine.Water, PageLine.Echo, PageLine.Echo })); Assert.That(StrategyContent.Readings(StrategyContent.Lines(page)), Is.EqualTo(4));
            var state = Fight(HeroKind.Mage, new[] { page }); Play(state, StrategyContent.Page); Assert.That(1000 - state.EnemyHp, Is.EqualTo(64 + 8), "64, and the 8 of attack of the Mage");
        }
        [Test] public void AnInkIsWrittenForeverAndLeavesTheDeck()
        {
            var run = new RunState(HeroKind.Mage, 5, EnemyRoster.Expanded); run.AddCard(Card(StrategyContent.Page)); foreach (var id in new[] { "mg_tinta_roja", "mg_tinta_elemental", "mg_tinta_invisible" }) run.AddCard(Card(id).WithInnate());
            var cards = run.Deck.Count; var state = run.CreateCombat(new[] { Dummy() }); Play(state, "mg_tinta_roja"); Play(state, "mg_tinta_invisible"); Play(state, "mg_tinta_elemental");
            Assert.That(state.ExhaustPile.Count, Is.EqualTo(3)); Assert.That(run.Deck.Count, Is.EqualTo(cards), "the run changes when the fight is over");
            run.AfterCombat(state); Assert.That(run.Deck.Count, Is.EqualTo(cards - 3)); Assert.That(run.Deck.Any(c => StrategyContent.IsInk(c.Id)), Is.False);
            var page = run.Deck.Single(c => c.Id == StrategyContent.Page); Assert.That(StrategyContent.Lines(page), Is.EqualTo(new[] { PageLine.Red, PageLine.Invisible, PageLine.Fire })); Assert.That(page.Cost, Is.EqualTo(0));
            var loaded = RunState.FromSave(run.CreateSave()).Deck.Single(c => c.Id == StrategyContent.Page); Assert.That(StrategyContent.Lines(loaded), Is.EqualTo(StrategyContent.Lines(page))); Assert.That(loaded.Cost, Is.EqualTo(0));
            Assert.That(StrategyContent.Lines(page.Upgrade()).Count, Is.EqualTo(3), "El Brujo keeps what is written");
        }
        [Test] public void TheElementalInkWritesTheLastElement()
        {
            var state = Fight(HeroKind.Mage, new[] { Card(StrategyContent.Page), Air, Card("mg_tinta_elemental"), Card("mg_tinta_de_plata") });
            Play(state, "el3"); Play(state, "mg_tinta_elemental"); Play(state, "mg_tinta_de_plata");
            Assert.That(StrategyContent.Lines(state.Hand.Single(c => c.Id == StrategyContent.Page)), Is.EqualTo(new[] { PageLine.Air, PageLine.Silver }));
        }
        [Test] public void WithoutAPageOrWithAFullOneTheInkGivesBlockAndStays()
        {
            var state = Fight(HeroKind.Mage, new[] { Card("mg_tinta_roja") }); Play(state, "mg_tinta_roja"); Assert.That(state.Block, Is.EqualTo(5)); Assert.That(state.DiscardPile.Single().Id, Is.EqualTo("mg_tinta_roja")); Assert.That(state.WrittenLines, Is.Empty);
            var full = Page(Enumerable.Repeat(PageLine.Echo, 8).ToArray()); Assert.That(StrategyContent.Write(full, PageLine.Red), Is.SameAs(full));
            var last = Fight(HeroKind.Mage, new[] { full, Card("mg_tinta_roja") }); Play(last, "mg_tinta_roja"); Assert.That(last.SpentInks, Is.Empty); Assert.That(last.Block, Is.EqualTo(5));
        }
        [Test] public void AFullPageOfEchoesIsBoundedAndTheMathIsRight()
        {
            var state = Fight(HeroKind.Mage, new[] { Page(PageLine.Red, PageLine.Echo, PageLine.Echo, PageLine.Echo, PageLine.Echo, PageLine.Echo, PageLine.Echo, PageLine.Echo) }, null, -1, Dummy(hp: 5000));
            Play(state, StrategyContent.Page); Assert.That(5000 - state.EnemyHp, Is.EqualTo(16 + 6 * 128));
        }
        [Test] public void TheLivingGrimoireReadsItselfAfterEveryCardThatCosts()
        {
            var state = Deck(HeroKind.Mage, new[] { Card("mg_grimorio_viviente"), Page(PageLine.Red), Filler("dear", 2, 1), Filler("cheap", 1, 1) }, With("combat_amulet"));
            Play(state, "mg_grimorio_viviente"); state.EndTurn(); var before = state.EnemyHp; Play(state, "cheap"); Assert.That(before - state.EnemyHp, Is.EqualTo(9 + 16 + 6)); before = state.EnemyHp;
            Play(state, "dear"); Assert.That(before - state.EnemyHp, Is.EqualTo(9 + 16 + 6)); Assert.That(state.Hand.Any(c => c.Id == StrategyContent.Page), Is.True, "it stays where it was"); Assert.That(Told(state, "grimoire"), Is.True);
        }
        [Test] public void TheBookmarkGivesAPageAndTheInkwellWritesTwice()
        {
            var run = new RunState(HeroKind.Mage, 5, EnemyRoster.Expanded); run.AcquireRelic("bookmark"); run.AcquireRelic("bookmark"); Assert.That(run.Deck.Count(c => c.Id == StrategyContent.Page), Is.EqualTo(1));
            var open = run.CreateCombat(new[] { Dummy() }); Assert.That(IndexOf(open, StrategyContent.Page), Is.EqualTo(0)); Assert.That(open.CardCost(open.Hand[0]), Is.EqualTo(0));
            var state = Fight(HeroKind.Mage, new[] { Card(StrategyContent.Page), Card("mg_tinta_roja"), Card("mg_tinta_de_plata") }, With("double_inkwell")); Play(state, "mg_tinta_roja"); Play(state, "mg_tinta_de_plata");
            Assert.That(state.WrittenLines, Is.EqualTo(new[] { PageLine.Red, PageLine.Red, PageLine.Silver }));
        }

        // ------------------------------------------------------------ Relojería
        [Test] public void CitasArriveOnTheirDay()
        {
            var foes = new[] { Dummy("a"), Dummy("b") }; var state = Fight(HeroKind.Mage, new[] { Card("mg_carta_al_futuro"), Card("mg_escudo_de_manana"), Card("mg_meteoro_perezoso") }, With("stained_planner"), -1, foes);
            Play(state, "mg_carta_al_futuro"); Play(state, "mg_escudo_de_manana"); Play(state, "mg_meteoro_perezoso"); Assert.That(state.Dates.Select(d => d.Turns), Is.EqualTo(new[] { 1, 2, 2, 3 })); Assert.That(state.HeroStatuses[StatusKind.Dates], Is.EqualTo(4));
            state.EndTurn(); Assert.That(state.Block, Is.EqualTo(14 + 10), "the shield and the Agenda"); Assert.That(state.Mana, Is.EqualTo(3)); Assert.That(state.Hand.Count, Is.EqualTo(5));
            state.EndTurn(); Assert.That(state.Block, Is.EqualTo(14 + 20)); Assert.That(state.Mana, Is.EqualTo(6)); Assert.That(state.Hand.Count, Is.EqualTo(8));
            state.EndTurn(); Assert.That(foes.Select(Lost), Is.EqualTo(new[] { 40, 40 })); Assert.That(state.Dates, Is.Empty); Assert.That(state.HeroStatuses[StatusKind.Dates], Is.EqualTo(0));
        }
        [Test] public void AStolenTurnAndTheClockBringThemCloser()
        {
            var state = Fight(HeroKind.Mage, new[] { Card("mg_meteoro_perezoso"), Card("mg_adelantar_el_reloj"), Card("mg_adelantar_el_reloj"), Card("mg_adelantar_el_reloj"), Card("mg_cometa_lejano") });
            Play(state, "mg_meteoro_perezoso"); Play(state, "mg_cometa_lejano"); Play(state, "mg_adelantar_el_reloj"); Assert.That(state.EnemyHp, Is.EqualTo(1000)); Play(state, "mg_adelantar_el_reloj"); Assert.That(Told(state, "comet"), Is.True);
            Play(state, "mg_adelantar_el_reloj"); Assert.That(Told(state, "date_meteor"), Is.True); Assert.That(state.Dates, Is.Empty);
        }
        [Test] public void OnTheMarkedDayEachOneHappensThreeTimes()
        {
            var state = Deck(HeroKind.Mage, new[] { Card("mg_meteoro_perezoso"), Card("mg_cita_doble"), Card("mg_el_dia_senalado") }, With("energy_stone", "combat_amulet", "combat_amulet", "combat_amulet"));
            Play(state, "mg_meteoro_perezoso"); Play(state, "mg_cita_doble"); Assert.That(state.Dates.Count, Is.EqualTo(2)); Assert.That(state.ExhaustPile, Is.Empty, "it can double them again"); Play(state, "mg_el_dia_senalado");
            state.EndTurn(); Assert.That(1000 - state.EnemyHp, Is.EqualTo(120), "the two of 20 that it brings"); state.EndTurn(); state.EndTurn(); Assert.That(1000 - state.EnemyHp, Is.EqualTo(120 + 240), "two are enough");
            var day = Deck(HeroKind.Mage, new[] { Card("mg_meteoro_perezoso"), Card("mg_meteoro_perezoso"), Card("mg_meteoro_perezoso"), Card("mg_el_dia_senalado") }, With("combat_amulet", "combat_amulet", "combat_amulet"));
            Play(day, "mg_el_dia_senalado"); for (var i = 0; i < 3; i++) Play(day, "mg_meteoro_perezoso"); for (var i = 0; i < 3; i++) day.EndTurn(); Assert.That(1000 - day.EnemyHp, Is.EqualTo(120 + 40 * 9)); Assert.That(Told(day, "marked_day"), Is.True);
        }
        [Test] public void ALateCitaCompletesTheMarkedDay()
        {
            var state = Deck(HeroKind.Mage, new[] { Card("mg_el_dia_senalado"), Card("mg_escudo_de_manana"), Card("mg_escudo_de_manana"), Card("mg_adelantar_el_reloj") }, With("combat_amulet", "combat_amulet"));
            Play(state, "mg_el_dia_senalado"); Play(state, "mg_escudo_de_manana"); Play(state, "mg_escudo_de_manana"); state.EndTurn(); Assert.That(state.Block, Is.EqualTo(2 * 3 * 14), "two today, three times each");
            Play(state, "mg_adelantar_el_reloj"); Assert.That(state.Block, Is.EqualTo(4 * 3 * 14), "and the two of tomorrow");
        }
        [Test] public void TheCuckooPlaysACardOfTheHandNextTurn()
        {
            var state = Deck(HeroKind.Mage, new[] { Filler("bird", 3, 10) }, With("cuckoo_clock")); Assert.That(state.Hand, Is.Empty); Assert.That(state.Dates.Single().Card.Id, Is.EqualTo("bird"));
            Assert.That(state.EnemyHp, Is.EqualTo(1000)); state.EndTurn(); Assert.That(1000 - state.EnemyHp, Is.EqualTo(18)); Assert.That(state.Hand.Concat(state.DiscardPile).Single().Id, Is.EqualTo("bird"), "then it is a card of the deck again");
        }

        // ------------------------------------------------------------ Invierno
        [Test] public void IcePickAndIcicleBiteFrozenEnemies()
        {
            var state = Fight(HeroKind.Mage, new[] { Card("mg_picahielo"), Card("mg_picahielo"), Water, Air }, With("ice_tip")); Play(state, "mg_picahielo"); Assert.That(1000 - state.EnemyHp, Is.EqualTo(15)); Play(state, "el1"); Play(state, "el3");
            var hand = state.Hand.Count; var before = state.EnemyHp; Play(state, "mg_picahielo"); Assert.That(before - state.EnemyHp, Is.EqualTo(15 + 10 + 18)); Assert.That(state.Hand.Count, Is.EqualTo(hand), "one played, one drawn");
            var icicle = Fight(HeroKind.Mage, new[] { Water, Card("mg_estalactita") }); Play(icicle, "el1"); Play(icicle, "mg_estalactita"); Assert.That(1000 - icicle.EnemyHp, Is.EqualTo(30)); Assert.That(icicle.Target.Statuses[StatusKind.Frozen], Is.EqualTo(1));
        }
        [Test] public void ShatterBreaksWhatIsFrozen()
        {
            var foes = new[] { Dummy("a", 200), Dummy("b", 200, null, true) }; var state = Fight(HeroKind.Mage, new[] { Card(StrategyContent.Shatter), Card(StrategyContent.Shatter), Water, Air, Element(ElementKind.Water, 1) }, null, -1, foes);
            Assert.That(state.PlayBlock(Card(StrategyContent.Shatter)), Is.Not.Empty); Play(state, "el1"); Play(state, "el3"); Assert.That(state.Play(IndexOf(state, StrategyContent.Shatter), 1).Message, Is.EqualTo("Ese enemigo no está Congelado"));
            Play(state, StrategyContent.Shatter); Assert.That(foes[0].Hp, Is.EqualTo(200 - 12 - 8 - 100), "12 and her 8, and half its life"); Assert.That(foes[0].Statuses[StatusKind.Frozen], Is.EqualTo(0));
            foes[1].Statuses.Add(StatusKind.Frozen, 1); Play(state, StrategyContent.Shatter, 1); Assert.That(foes[1].Hp, Is.EqualTo(200 - 12 - 8 - 50), "25 % of a boss");
        }
        [Test] public void TheEternalBlizzardWetsTheOthersAndFreezesTheOnesWithAir()
        {
            var foes = new[] { Dummy("a"), Dummy("b"), Dummy("c") }; var state = Fight(HeroKind.Mage, new[] { Card("mg_ventisca_eterna"), Water, Air, Air }, null, -1, foes);
            Play(state, "mg_ventisca_eterna"); Assert.That(foes.Select(f => f.Statuses[StatusKind.Water]), Is.EqualTo(new Big[] { 4, 4, 4 }), "the first gust"); foreach (var foe in foes) foe.Statuses.Remove(StatusKind.Water); Play(state, "el1", 0); Play(state, "el3", 1); Play(state, "el3", 0);
            Assert.That(foes[0].Statuses[StatusKind.Frozen], Is.EqualTo(1)); Assert.That(foes[1].Statuses[StatusKind.Frozen], Is.EqualTo(1), "it had Aire: the water freezes it"); Assert.That(foes[2].Statuses[StatusKind.Water], Is.EqualTo(8), "one wave for each frozen enemy");
        }
        [Test] public void InTheIceAgeOnlyABlowWakesThem()
        {
            var foes = new[] { Dummy("a", 1000, Hit(10)), Dummy("b", 1000, null, true) }; var state = Fight(HeroKind.Mage, new[] { Card("mg_era_glacial"), Water, Air }, With("snowman"), -1, foes);
            Play(state, "mg_era_glacial"); Assert.That(foes.All(f => f.Statuses[StatusKind.Frozen] == 1), Is.True, "everybody"); foes[1].Statuses.Remove(StatusKind.Frozen); Play(state, "el1"); Play(state, "el3"); foes[0].Statuses.Add(StatusKind.Fire, 5); foes[1].Statuses.Add(StatusKind.Frozen, 1);
            state.EndTurn(); Assert.That(state.Hp, Is.EqualTo(state.Hero.MaxHp)); Assert.That(state.Hand.Count, Is.EqualTo(7), "Muñeco de Nieve"); state.EndTurn(); Assert.That(foes[0].Statuses[StatusKind.Frozen], Is.EqualTo(1)); Assert.That(Lost(foes[0]), Is.EqualTo(10), "the fire burns without waking it");
            foes[1].Statuses.Add(StatusKind.Frozen, 1 - foes[1].Statuses[StatusKind.Frozen]); Assert.That(foes[1].Damage(10), Is.EqualTo(20)); foes[0].Damage(3); Assert.That(foes[0].Statuses[StatusKind.Frozen], Is.EqualTo(0));
        }

        // ------------------------------------------------------------ Magia Salvaje
        [Test] public void TheBrokenSpellIsAnotherOneEachTimeItIsDrawn()
        {
            var seen = new HashSet<string>(); var state = Deck(HeroKind.Mage, new[] { Card(StrategyContent.BrokenSpell) }, With("crooked_wand"), Dummy(hp: 100000)); state.Invincible = true;
            for (var i = 0; i < 40; i++)
            {
                var spell = state.Hand.Single(c => c.Id == StrategyContent.BrokenSpell); var layer = spell.Effects.Single(); seen.Add(spell.Damage.Value + "/" + spell.Block + "/" + spell.Draw + "/" + layer.Text);
                Assert.That(state.CardCost(spell), Is.EqualTo(0), "Varita Torcida"); Play(state, StrategyContent.BrokenSpell); state.EndTurn(); if (state.Finished) break;
            }
            Assert.That(seen.Count, Is.GreaterThan(10));
            var plus = Deck(HeroKind.Mage, new[] { Card(StrategyContent.BrokenSpell).Upgrade() }).Hand.Single(); Assert.That((plus.Damage.Value > 0 ? 1 : 0) + (plus.Block > 0 ? 1 : 0) + (plus.Draw > 0 ? 1 : 0) + (plus.Effects[0].Text.Length == 0 ? 0 : plus.Effects[0].Text.Split(';').Length), Is.EqualTo(4));
        }
        [Test] public void PolymorphPutsAnotherEnemyOfTheFirstFloorInItsPlace()
        {
            var boss = Dummy("boss", 200, null, true); var old = EnemyCatalog.Create("golem", 3, "big"); var state = Fight(HeroKind.Mage, new[] { Card("mg_polimorfia"), Card("mg_polimorfia") }, null, -1, old, boss);
            Assert.That(state.Play(IndexOf(state, "mg_polimorfia"), 1).Message, Is.EqualTo("No funciona con jefes ni élites")); Play(state, "mg_polimorfia"); var fresh = state.Enemies[0];
            Assert.That(fresh.Id, Is.Not.EqualTo("big")); Assert.That(EnemyCatalog.FirstFloorNormals, Does.Contain(fresh.Definition.Ai)); Assert.That(fresh.Definition.Ai, Is.Not.EqualTo("golem")); Assert.That(fresh.Hp, Is.EqualTo(fresh.MaxHp)); Assert.That(fresh.Intent, Is.Not.Null);
            Assert.That(state.LastPlay.CastHits.Single(), Is.EqualTo(new[] { 0, 0 }), "nobody was hit"); state.EndTurn(); Assert.That(state.Turn, Is.EqualTo(2));
        }
        [Test] public void CrazyNumbersOnlyGoUpToTheTriple()
        {
            var state = Fight(HeroKind.Mage, new[] { Card("mg_numeros_locos"), Filler("hit", 0, 100), Filler("guard", 0, 0, 100), Card("mg_embargo") }); Play(state, "mg_numeros_locos");
            var hit = state.Hand.Single(c => c.Id == "hit"); Assert.That(hit.Damage.Value.Count(), Is.InRange(100, 300)); Assert.That(hit.Damage.Value.Count(), Is.EqualTo(hit.NumberScale)); Assert.That(state.Hand.Single(c => c.Id == "guard").Block, Is.InRange((Big)100, (Big)300));
            var seize = state.Hand.Single(c => c.Id == "mg_embargo"); Assert.That(seize.Effects[0].Commands[0].Amount, Is.EqualTo(CardDefinition.ScaleNumber(30, seize.NumberScale))); Assert.That(state.HandChanges.Count, Is.GreaterThan(3));
        }
        [Test] public void WildMagicTurnsWhatIsPlayedIntoAnotherCardOfTheClass()
        {
            var state = Fight(HeroKind.Mage, new[] { Card("mg_magia_salvaje"), Card("mg_fiado") }, With("crooked_wand")); Play(state, "mg_magia_salvaje"); Play(state, "mg_fiado");
            var other = state.DiscardPile.Single(); Assert.That(other.ClassId, Is.EqualTo("mage")); Assert.That(other.Id, Is.Not.EqualTo("mg_fiado")); Assert.That(other.Rarity, Is.EqualTo(2)); Assert.That(other.Upgraded, Is.True); Assert.That(state.IsTransformed(other), Is.True); Assert.That(state.CardCost(other), Is.EqualTo(0));
        }
        [Test] public void TheFunhouseMirrorTriplesTwoCards()
        {
            var state = Deck(HeroKind.Mage, new[] { Filler("a", 1, 10), Filler("b", 1, 10), Filler("c", 1, 10) }, With("funhouse_mirror")); Assert.That(state.Hand.Select(c => c.Damage.Value.Count()).OrderBy(d => d), Is.EqualTo(new[] { 10, 30, 30 }));
        }

        // ------------------------------------------------------------ Números Rojos
        [Test] public void TheTabIsPaidTheNextTurn()
        {
            var state = Fight(HeroKind.Mage, new[] { Card("mg_fiado"), Card("mg_intereses") }, With("tab_book")); var hand = state.Hand.Count; Play(state, "mg_fiado"); Assert.That(state.Mana, Is.EqualTo(6)); Assert.That(state.ManaOwed, Is.EqualTo(2)); Assert.That(state.Hand.Count, Is.EqualTo(hand + 1), "Libreta: two cards");
            Play(state, "mg_intereses"); Assert.That(1000 - state.EnemyHp, Is.EqualTo(8 + 12 + 8)); state.EndTurn(); Assert.That(state.Mana, Is.EqualTo(1)); Assert.That(state.ManaOwed, Is.EqualTo(0)); Assert.That(state.HeroStatuses[StatusKind.ManaDebt], Is.EqualTo(0));
        }
        [Test] public void RedNumbersLendFourAndKeepVoidAwake()
        {
            var state = Fight(HeroKind.Mage, new[] { Card("mg_numeros_rojos"), Filler("dear", 6, 1), Filler("more", 1, 1) }); CardDefinition Dear() => state.Hand[IndexOf(state, "dear")]; Assert.That(state.CanPay(Dear()), Is.False); Play(state, "mg_numeros_rojos"); Assert.That(state.CreditCost(Dear()), Is.EqualTo(4));
            Assert.That(state.ReadyMask(Dear()) & 1u << (int)EffectCondition.Void, Is.Not.EqualTo(0u)); Play(state, "dear"); Assert.That(state.Mana, Is.EqualTo(0)); Assert.That(state.ManaOwed, Is.EqualTo(4)); Assert.That(state.CanPlay(IndexOf(state, "more")), Is.False, "four a turn");
            Assert.That(state.ReadyMask(state.Hand[IndexOf(state, "more")]) & 1u << (int)EffectCondition.Void, Is.Not.EqualTo(0u)); state.EndTurn(); Assert.That(state.Mana, Is.EqualTo(0)); Assert.That(state.CreditLeft, Is.EqualTo(4));
        }
        [Test] public void SeizureTurnsTheDebtIntoDamage()
        {
            var foes = new[] { Dummy("a"), Dummy("b") }; var state = Fight(HeroKind.Mage, new[] { Card("mg_fiado"), Card("mg_fiado"), Card("mg_embargo") }, null, -1, foes); Play(state, "mg_fiado"); Play(state, "mg_fiado"); Play(state, "mg_embargo");
            Assert.That(foes.Select(Lost), Is.EqualTo(new[] { 120, 120 })); Assert.That(state.ManaOwed, Is.EqualTo(0)); Assert.That(state.ExhaustPile.Single().Id, Is.EqualTo("mg_embargo"));
        }
        [Test] public void BankruptcyLendsEverythingAndKillsPastTwelve()
        {
            var cards = new[] { Card("mg_bancarrota"), Filler("dear", 15, 1) }; var state = Fight(HeroKind.Mage, cards); Play(state, "mg_bancarrota"); Play(state, "dear"); Assert.That(state.ManaOwed, Is.EqualTo(12)); state.EndTurn(); Assert.That(state.Defeat, Is.False); Assert.That(state.ManaOwed, Is.EqualTo(9), "it pays three and still owes the rest");
            var dead = Fight(HeroKind.Mage, new[] { Card("mg_bancarrota"), Filler("dear", 16, 1) }); Play(dead, "mg_bancarrota"); Play(dead, "dear"); dead.EndTurn(); Assert.That(dead.Defeat, Is.True);
            var sand = Fight(HeroKind.Mage, new[] { Card("mg_bancarrota"), Filler("dear", 16, 1) }, With("counted_sand")); Play(sand, "mg_bancarrota"); Play(sand, "dear"); sand.EndTurn(); Assert.That(sand.Defeat, Is.False, "nobody dies in the first turns of the Arena Contada");
        }
        [Test] public void TheBloodQuillPaysWithLife()
        {
            var state = Fight(HeroKind.Mage, new[] { Card("mg_fiado") }, With("blood_quill")); Play(state, "mg_fiado"); state.EndTurn(); Assert.That(state.Mana, Is.EqualTo(3)); Assert.That(state.Hero.MaxHp - state.Hp, Is.EqualTo(2)); Assert.That(state.ManaOwed, Is.EqualTo(0));
        }

        // ------------------------------------------------------------ the other relics of the Mage
        [Test] public void TheCopperStillDoublesTheSecondReaction()
        {
            var state = Deck(HeroKind.Mage, new[] { Element(ElementKind.Fire), Water, Element(ElementKind.Fire), Water, Element(ElementKind.Fire), Water }, With("copper_still", "energy_stone")); Assert.That(state.Hand.Count, Is.EqualTo(6));
            foreach (var expected in new[] { 8, 24, 32 }) { Play(state, "el0"); Play(state, "el1"); Assert.That(1000 - state.EnemyHp, Is.EqualTo(expected)); }
        }
        [Test] public void FirefliesTheRecordAndTheRobe()
        {
            var jar = Fight(HeroKind.Mage, new[] { Card("mg_carta_al_futuro") }, With("firefly_jar")); Play(jar, "mg_carta_al_futuro"); jar.EndTurn(); Assert.That(jar.Hand.Count, Is.EqualTo(5)); jar.EndTurn(); Assert.That(jar.Hand.Count, Is.EqualTo(10), "three of the Cita and as many as fit for the three mana over");
            var record = Fight(HeroKind.Mage, new[] { Filler("gold", 0, 1).WithChroma(ChromaKind.Diamond) }, With("scratched_record")); Play(record, "gold"); Assert.That(record.Block, Is.EqualTo(12), "two repeats");
            var robe = Fight(HeroKind.Mage, new[] { Filler("hit", 0, 1) }, With("student_robe"), -1, Dummy("a", 1000, Hit(6))); robe.EndTurn(); Assert.That(robe.Hp, Is.EqualTo(robe.Hero.MaxHp), "no attack: 6 of block");
            var bare = Fight(HeroKind.Mage, new[] { Filler("hit", 0, 1) }, With("student_robe"), -1, Dummy("a", 1000, Hit(6))); Play(bare, "hit"); bare.EndTurn(); Assert.That(bare.Hero.MaxHp - bare.Hp, Is.EqualTo(6));
        }
    }
}
