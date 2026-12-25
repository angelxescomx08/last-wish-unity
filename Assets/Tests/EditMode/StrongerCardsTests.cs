using System.Linq;
using LastWish.Domain;
using LastWish.Presentation;
using NUnit.Framework;
using static LastWish.Tests.StrategyContentTests;

namespace LastWish.Tests
{
    /// <summary>What was made stronger on 2026-12-24 because the bots found it weak (docs/port-status.md): nothing was made weaker.</summary>
    public sealed class StrongerCardsTests
    {
        [Test] public void TheArchimagoTriplesEveryReactionAndSharesItWithEveryone()
        {
            var foes = new[] { Dummy("a"), Dummy("b") }; var state = Fight(HeroKind.Mage, new[] { Card("mg_archimago"), Element(ElementKind.Fire), Element(ElementKind.Water) }, null, -1, foes);
            Play(state, "mg_archimago"); Assert.That(state.Mana, Is.EqualTo(2)); Play(state, "el0"); var before = foes.Select(Lost).ToArray(); Play(state, "el1");
            var burst = state.Reactions.Single(); Assert.That(burst.Kind, Is.EqualTo(ReactionKind.Steam)); Assert.That(burst.Strong, Is.EqualTo(burst.Stacks * 3));
            Assert.That(Lost(foes[1]) - before[1], Is.EqualTo((burst.Stacks * 6).Count()), "the other one takes it too"); Assert.That(CombatLog.ReactionSummary(burst.Kind, burst.Strong), Is.EqualTo(burst.Stacks * 6 + " de daño"));
        }

        [Test] public void AnArmaDrawsACardWhenItIsEquipped()
        {
            foreach (var id in new[] { StrategyContent.Spear, StrategyContent.Axe, StrategyContent.Mace, StrategyContent.Scythe })
            { var state = Fight(HeroKind.Warrior, new[] { Card(id) }); var hand = state.Hand.Count; Play(state, id); Assert.That(state.Hand.Count, Is.EqualTo(hand), id + ": one played, one drawn"); }
        }

        [Test] public void TheClockAndTheCuckooDrawACard()
        {
            var clock = Fight(HeroKind.Mage, new[] { Card("mg_adelantar_el_reloj") }); var hand = clock.Hand.Count; Play(clock, "mg_adelantar_el_reloj"); Assert.That(clock.Hand.Count, Is.EqualTo(hand));
            Assert.That(Fight(HeroKind.Mage, new CardDefinition[0], With("cuckoo_clock")).Hand.Count, Is.EqualTo(Fight(HeroKind.Mage, new CardDefinition[0]).Hand.Count), "the card it takes is drawn again");
        }

        [Test] public void TheCitasDoubleAsOftenAsSheLikes()
        {
            var state = Fight(HeroKind.Mage, new[] { Card("mg_meteoro_perezoso"), Card("mg_cita_doble"), Card("mg_cita_doble"), Card("mg_cita_doble") }, With("combat_amulet", "combat_amulet", "combat_amulet", "combat_amulet"));
            Play(state, "mg_meteoro_perezoso"); for (var i = 0; i < 3; i++) Play(state, "mg_cita_doble"); Assert.That(state.Dates.Count, Is.EqualTo(8)); Assert.That(state.ExhaustPile, Is.Empty);
        }

        [Test] public void ACoupleOfHeroNumbersWentUp()
        {
            Assert.That(HeroDefinition.OriginalFor(HeroKind.Rogue).MaxHp, Is.EqualTo(80)); Assert.That(HeroDefinition.OriginalFor(HeroKind.Rogue).Dexterity, Is.EqualTo(3));
            var run = new RunState(HeroKind.Warrior, 3); var before = run.MaxHp; run.AcquireRelic("stone_heart"); Assert.That(run.MaxHp - before, Is.EqualTo(120));
        }

        [Test] public void TheHeaviestBlowsNeverGetOld()
        {
            var deadly = Fight(HeroKind.Warrior, new[] { Card("ep_golpe_mortal") }, null, -1, Dummy(hp: 1000000)); Play(deadly, "ep_golpe_mortal"); Assert.That(1000000 - deadly.EnemyHp, Is.EqualTo(40 + 4 + 150000), "and 15 % of its life");
            var end = Fight(HeroKind.Warrior, new[] { Card("ep_ejecucion") }, null, 50, Dummy(hp: 75)); Play(end, "ep_ejecucion"); Assert.That(end.Victory, Is.True, "21 left of 75: under 30 %"); Assert.That(end.Hp, Is.EqualTo(70));
            var arm = Fight(HeroKind.Warrior, new[] { Card("a_gran_golpe") }); Set(arm, "Strength", 100); Play(arm, "a_gran_golpe"); Assert.That(1000 - arm.EnemyHp, Is.EqualTo(46 + 4 + 500), "her Strength five times");
            var rage = Deck(HeroKind.Mage, new[] { Card("a_furia") }); for (var i = 0; i < 3; i++) { var before = rage.EnemyHp; Play(rage, "a_furia"); Assert.That(before - rage.EnemyHp, Is.EqualTo(32 + 8 + 24 * i), "use " + i); rage.EndTurn(); }
        }

        [Test] public void ThePowersThatGrow()
        {
            var steel = Deck(HeroKind.Rogue, new[] { Card("r_tormenta_de_acero"), Filler("same"), Filler("same") }); Play(steel, "r_tormenta_de_acero"); foreach (var expected in new[] { 7, 11, 15 }) { var before = steel.EnemyHp; steel.EndTurn(); Assert.That(before - steel.EnemyHp, Is.EqualTo(expected)); }
            var will = Deck(HeroKind.Warrior, new[] { Card("wr_voluntad_hierro") }, null, Dummy(intent: Wait())); Play(will, "wr_voluntad_hierro"); will.EndTurn(); Plan(will.Target, Wait()); will.EndTurn(); Assert.That((will.Strength, will.Hp), Is.EqualTo(((Big)4, (Big)98)), "one of life, two of Strength, every turn");
            var rhythm = Deck(HeroKind.Rogue, new[] { Card("r_ritmo_letal"), Filler("dear", 3), Filler("dear", 3) }); Play(rhythm, "r_ritmo_letal"); rhythm.EndTurn(); Assert.That(rhythm.CardCost(rhythm.Hand[0]), Is.EqualTo(0)); Play(rhythm, "dear"); Assert.That(rhythm.CardCost(rhythm.Hand[0]), Is.EqualTo(3));
        }

        [Test] public void TheEpicAndTheLegendaryCardsDoMoreThanTheOthersForTheirMana()
        {
            double Worth(CardDefinition c) { var l = c.Effects.First(); return (double)(l.Damage + l.Block).Count() / System.Math.Max(1, c.Cost); }
            var plain = RunContent.Cards.Where(c => c.Effects != null && c.Effects.Count == 1 && c.Cost > 0 && c.Effects[0].Commands.Count == 0 && c.Effects[0].TurnCommands.Count == 0 && !c.Effects[0].Element.HasValue && c.Effects[0].Draw == 0 && c.Effects[0].Mana == 0 && (c.Damage.Value > 0 || c.Block > 0)).ToArray();
            double Best(int from, int to) => plain.Where(c => c.Rarity >= from && c.Rarity <= to).Select(Worth).DefaultIfEmpty(0).Max(); double Least(int from, int to) => plain.Where(c => c.Rarity >= from && c.Rarity <= to).Select(Worth).DefaultIfEmpty(999).Min();
            Assert.That(Least(4, 5), Is.GreaterThan(Best(1, 2))); Assert.That(Least(5, 5), Is.GreaterThan(Best(4, 4)));
        }
    }
}
