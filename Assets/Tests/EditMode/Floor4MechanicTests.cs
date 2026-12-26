using System.Collections.Generic;
using System.Linq;
using LastWish.Domain;
using NUnit.Framework;
using static LastWish.Tests.Floor1Kit;

namespace LastWish.Tests
{
    /// <summary>Combat rules of the floor-4 expansion: Ascuas, Piel Ardiente, Costra, Presión, Arma, Rescoldo, Festín de Fuego,
    /// Detonar, Infierno, Bocanada, the minions of the forge and the floor-4 rolls.</summary>
    [OriginalFloors]
    public sealed class Floor4MechanicTests
    {
        private static EnemyState Four(string ai, string id = "e0") => EnemyCatalog.Create(ai, 4, id);
        private static CardDefinition[] Many(CardDefinition card, int n) => Enumerable.Repeat(card, n).ToArray();
        private static CardDefinition[] Distinct(int damage, int n) => Enumerable.Range(0, n).Select(i => Hit(damage, "hit" + i)).ToArray();

        [Test] public void EmbersBurnAtTheEndOfTheHerosTurnAndHalve()
        {
            var state = Fight(new[] { Four("yunque") }, Many(Wait(), 10), invincible: false);
            state.HeroStatuses.Add(StatusKind.Embers, 5);
            var hp = state.Hp; var blow = Four("yunque").Intent.Value;
            state.EndTurn();
            Assert.That((state.EmbersBurned, state.EmbersLost), Is.EqualTo((5, 5)));
            Assert.That(state.Hp, Is.EqualTo(hp - 5 - blow));
            Assert.That(state.HeroStatuses[StatusKind.Embers], Is.EqualTo(2));
            state.EndTurn(); Assert.That(state.HeroStatuses[StatusKind.Embers], Is.EqualTo(1));
            state.EndTurn(); Assert.That(state.HeroStatuses[StatusKind.Embers], Is.Zero, "the last one goes out");
            state.EndTurn(); Assert.That((state.EmbersBurned, state.EmbersLost), Is.EqualTo((0, 0)));
        }

        [Test] public void BlockStopsTheEmbersBeforeTheEnemiesHit()
        {
            var state = Fight(new[] { Four("yunque") }, Many(Guard(30), 10), invincible: false);
            state.HeroStatuses.Add(StatusKind.Embers, 6);
            state.PlayCard(0); var hp = state.Hp; var block = state.Block; var blow = state.Enemies[0].Intent.Value;
            Assert.That(block, Is.GreaterThan(6 + blow));
            state.EndTurn();
            Assert.That((state.EmbersBurned, state.EmbersLost, state.Hp), Is.EqualTo((6, 0, hp)));
        }

        [Test] public void MoltenSkinLeavesEmbersOncePerDamagingCard()
        {
            var hound = Four("sabueso");
            var state = Fight(new[] { hound }, Many(Hit(2), 10));
            state.PlayCard(0);
            Assert.That(state.HeroStatuses[StatusKind.Embers], Is.EqualTo(1));
            Assert.That(state.LastPlay.EmbersGained, Is.EqualTo(1));
            hound.GainBlock(100); state.PlayCard(0);
            Assert.That(state.HeroStatuses[StatusKind.Embers], Is.EqualTo(2), "hitting its block also burns");
            var calm = Fight(new[] { Four("sabueso") }, Many(Wait(), 10));
            calm.PlayCard(0); Assert.That(calm.HeroStatuses[StatusKind.Embers], Is.Zero, "a card that does not hurt it is safe");
        }

        [Test] public void CrustOnlyAnswersRepeatedCards()
        {
            var anvil = Four("yunque"); var state = Fight(new[] { anvil }, Distinct(0, 5).Concat(new[] { Wait(), Wait() }), seed: 3);
            foreach (var card in state.Hand.ToList()) if (card.Id != "wait") { state.PlayCard(IndexOf(state, card.Id)); }
            Assert.That(anvil.Block, Is.Zero, "five different cards");
            var same = Four("yunque"); var fight = Fight(new[] { same }, Many(Wait(), 10));
            fight.PlayCard(0); Assert.That(same.Block, Is.Zero);
            fight.PlayCard(0); Assert.That(same.Block, Is.EqualTo(4));
            Assert.That(fight.LastPlay.CrustGains[same.Id], Is.EqualTo(4));
            fight.EndTurn(); fight.PlayCard(0);
            Assert.That(fight.LastPlay.CrustGains, Is.Empty, "a new turn forgets the cards of the last one");
        }

        [Test] public void EveryWoundingCardLetsSomePressureOut()
        {
            var bellows = Four("fuelle"); var state = Fight(new[] { bellows }, Many(Hit(1), 20));
            state.EndTurn();                                   // Tomar Aire: 1 + 4
            Assert.That(bellows.Statuses[StatusKind.Pressure], Is.EqualTo(5));
            state.EndTurn();                                   // Embestida
            Assert.That((bellows.Intent.Id, bellows.Intent.Hits), Is.EqualTo(("flare", 5)));
            state.PlayCard(0); state.PlayCard(0);
            Assert.That(state.LastPlay.PressureLost, Does.Contain(bellows.Id));
            Assert.That((bellows.Statuses[StatusKind.Pressure], bellows.Intent.Hits), Is.EqualTo((3, 3)), "the intent follows it at once");
            state.EndTurn();
            Assert.That(state.EnemyLog.Single().Hits.Count, Is.EqualTo(3));
            Assert.That(bellows.Statuses[StatusKind.Pressure], Is.EqualTo(1));
        }

        [Test] public void BreakingTheWeaponLeavesTheSmithWithHisFists()
        {
            var smith = Four("herrero"); var state = Fight(new[] { smith }, Many(Hit(1), 20));
            state.EndTurn();                                   // Forjar la Espada
            Assert.That((smith.Statuses[StatusKind.Weapon], smith.Intent.Id), Is.EqualTo((5, "soul_sword")));
            smith.GainBlock(500);
            for (var i = 0; i < 4; i++) state.PlayCard(0);
            Assert.That((smith.Statuses[StatusKind.Weapon], smith.Intent.Id), Is.EqualTo((1, "soul_sword")), "hits on its block count too");
            Assert.That(state.LastPlay.WeaponWorn[smith.Id], Is.EqualTo(1));
            state.PlayCard(0);
            Assert.That((smith.Statuses[StatusKind.Weapon], smith.Intent.Id, smith.Intent.Hits), Is.EqualTo((0, "bare_fists", 1)));
            state.EndTurn();
            Assert.That(state.EnemyLog[0].MoveId, Is.EqualTo("bare_fists"));
        }

        [Test] public void AnUnbrokenWeaponStrikesOnceAndIsGone()
        {
            var smith = Four("herrero"); var state = Fight(new[] { smith }, Many(Wait(), 20));
            state.EndTurn(); state.EndTurn();
            Assert.That((state.EnemyLog.Single().MoveId, state.EnemyLog.Single().Hits.Count), Is.EqualTo(("soul_sword", 4)));
            Assert.That(smith.Statuses[StatusKind.Weapon], Is.Zero);
        }

        [Test] public void TheApprenticeStrengthensTheWeaponBeingForged()
        {
            var smith = Four("herrero"); var state = Fight(new[] { smith }, Many(Wait(), 20));
            for (var i = 0; i < 3; i++) state.EndTurn();       // sword forged, sword used, Aprendiz called
            var helper = state.Enemies.Single(e => e.Definition.Ai == "aprendiz");
            Assert.That(helper.PaysGold, Is.False);
            state.EndTurn();                                   // Forjar la Maza (5), then the Aprendiz acts
            Assert.That(smith.Statuses[StatusKind.Weapon], Is.EqualTo(6));
            Assert.That(state.EnemyLog.Single(a => a.Armed != null).Armed, Is.EqualTo(smith.Id));
        }

        [Test] public void TheAshQueenRisesTwiceFromHerAshes()
        {
            var queen = Four("reina_ceniza"); var state = Fight(new[] { queen }, Many(Huge(), 20));
            var reborn = queen.MaxHp * Floor4Rules.RebirthPercent / 100;
            state.PlayCard(0);
            Assert.That((queen.Alive, queen.Hp, queen.Statuses[StatusKind.Cinder]), Is.EqualTo((true, reborn, 1)));
            Assert.That(state.LastPlay.Reborn, Is.EqualTo(new[] { queen.Id }));
            Assert.That(queen.Intent.Id, Is.EqualTo("rebirth"), "she loses the action she had planned");
            Assert.That(state.Victory, Is.False);
            state.EndTurn();
            Assert.That(queen.Statuses[StatusKind.Strength], Is.EqualTo(2));
            Assert.That(state.HeroStatuses[StatusKind.Embers], Is.EqualTo(3));
            state.PlayCard(0); Assert.That((queen.Alive, queen.Statuses[StatusKind.Cinder]), Is.EqualTo((true, 0)));
            state.PlayCard(0); Assert.That((queen.Alive, state.Victory), Is.EqualTo((false, true)), "the third death is the last");
        }

        [Test] public void PoisonAlsoTurnsTheQueenToAshes()
        {
            var queen = Four("reina_ceniza"); var state = Fight(new[] { queen }, Many(Wait(), 20));
            queen.Statuses.Add(StatusKind.Poison, 9999);
            state.EndTurn();
            Assert.That((queen.Alive, queen.Statuses[StatusKind.Cinder]), Is.EqualTo((true, 1)));
            Assert.That(state.EnemyLog.Single().MoveId, Is.EqualTo("rebirth"), "she rises instead of what she had planned");
        }

        [Test] public void TheSalamanderFeedsOnTheHerosEmbers()
        {
            var lizard = Four("salamandra"); var state = Fight(new[] { lizard }, Many(Wait(), 20));
            state.EndTurn(); state.EndTurn();
            Assert.That(lizard.Intent.Id, Is.EqualTo("fire_feast"));
            lizard.LoseHp(40); state.HeroStatuses.Remove(StatusKind.Embers); state.HeroStatuses.Add(StatusKind.Embers, 9); var hp = lizard.Hp;
            state.EndTurn();
            Assert.That(lizard.Hp, Is.EqualTo(hp + EnemyCatalog.Scale(5, 4) + 2 * 4), "9 Ascuas halve to 4 before it eats");
        }

        [Test] public void DetonateAddsTheEmbersThatWillBeLeftAndTheIntentSaysSo()
        {
            var mage = Four("piromante"); var state = Fight(new[] { mage }, Many(Wait(), 20), invincible: false);
            state.EndTurn();                                   // Semillas de Fuego: 7
            Assert.That((mage.Intent.Id, state.HeroStatuses[StatusKind.Embers]), Is.EqualTo(("detonate", 7)));
            var shown = mage.HitDamage(state.HeroStatuses);
            Assert.That(shown, Is.EqualTo(EnemyCatalog.Scale(9, 4) + 3));
            state.EndTurn();
            Assert.That(state.EnemyLog.Single().Hits.Single(), Is.EqualTo(shown), "what was announced is what hits");
        }

        [Test] public void InfernoDoublesTheEmbers()
        {
            var mage = Four("piromante"); var state = Fight(new[] { mage }, Many(Wait(), 20));
            mage.LoseHp(mage.Hp - mage.MaxHp / 2); state.EndTurn();
            Assert.That(mage.Intent.Id, Is.EqualTo("inferno"));
            state.HeroStatuses.Remove(StatusKind.Embers); state.HeroStatuses.Add(StatusKind.Embers, 8);
            state.EndTurn();
            Assert.That(state.HeroStatuses[StatusKind.Embers], Is.EqualTo(8), "8 halve to 4 and double again");
        }

        [Test] public void TheFurnaceBelchesOncePerSwallowedCardAndGivesThemBack()
        {
            var furnace = Four("horno"); var state = Fight(new[] { furnace }, Many(Hit(1), 8).Concat(Many(Huge(), 2)));
            state.PlayCard(IndexOf(state, "hit")); state.EndTurn();
            Assert.That(furnace.SwallowedCards.Count, Is.EqualTo(1));
            Assert.That((furnace.Intent.Id, furnace.Intent.Hits), Is.EqualTo(("fire_belch", 2)));
            while (IndexOf(state, "huge") < 0) state.EndTurn();
            state.PlayCard(IndexOf(state, "huge"));
            Assert.That(furnace.Alive, Is.False);
            Assert.That(state.DeathEvents.Single().ReturnedCards.Count, Is.GreaterThanOrEqualTo(1));
        }

        [Test] public void AnEmberlingLeavesItsLastSpark()
        {
            var state = Fight(new[] { Four("ascuilla", "a"), Four("yunque", "b") }, Many(Huge(), 10));
            state.SelectEnemy(0); state.PlayCard(0);
            Assert.That(state.DeathEvents.Single().EmbersLeft, Is.EqualTo(Floor4Rules.LastSpark));
            Assert.That(state.HeroStatuses[StatusKind.Embers], Is.EqualTo(Floor4Rules.LastSpark));
        }

        [Test] public void TheSlagColossusLosesItsCrustAndBurnsAtHalfHp()
        {
            var colossus = Four("coloso_escoria"); var state = Fight(new[] { colossus }, Many(Wait(), 20));
            colossus.LoseHp(colossus.Hp - colossus.MaxHp / 2); state.EndTurn();
            Assert.That(colossus.Intent.Id, Is.EqualTo("molten_heart"));
            state.EndTurn();
            Assert.That((colossus.Statuses[StatusKind.Crust], colossus.Statuses[StatusKind.Shell], colossus.Statuses[StatusKind.Molten], colossus.Statuses[StatusKind.Strength]),
                Is.EqualTo((0, 0, 2, 3)));
        }

        [Test] public void ThePreviewOfACardNeverTouchesTheRealFight()
        {
            foreach (var ai in new[] { "herrero", "reina_ceniza", "sabueso", "yunque", "fuelle" })
            {
                var enemy = Four(ai); var state = Fight(new[] { enemy }, Many(Huge(), 20)); state.EndTurn();
                var before = (enemy.Hp, enemy.Intent.Id, Weapon: enemy.Statuses[StatusKind.Weapon], Cinder: enemy.Statuses[StatusKind.Cinder], Embers: state.HeroStatuses[StatusKind.Embers]);
                var copy = state.Clone(); copy.PlayCard(0); copy.PlayCard(0); copy.EndTurn();
                Assert.That((enemy.Hp, enemy.Intent.Id, enemy.Statuses[StatusKind.Weapon], enemy.Statuses[StatusKind.Cinder], state.HeroStatuses[StatusKind.Embers]), Is.EqualTo(before), ai);
                Assert.That(state.RepeatedThisTurn(state.Hand[0]), Is.False, ai);
            }
        }

        [Test] public void FloorFourRollsMeetTheForgeAndEarlierFloorsNeverDo()
        {
            var seen = new HashSet<string>(); var trios = 0;
            for (var seed = 1; seed <= 120; seed++)
            {
                var run = new RunState(HeroKind.Warrior, seed, EnemyRoster.Expanded);
                for (var floor = 1; floor <= 4; floor++)
                {
                    var fight = run.GenerateEnemies("a" + seed); var all = fight.Concat(run.GenerateElite("b" + seed)).ToList();
                    if (floor < 4) Assert.That(all.Any(e => EnemyCatalog.IsFloor4(e.Definition.Ai)), Is.False, "floor " + floor);
                    else
                    {
                        foreach (var e in all) { seen.Add(e.Definition.Ai); Assert.That(EnemyCatalog.IsExpansion(e.Definition.Ai) && !EnemyCatalog.IsFloor4(e.Definition.Ai) && !Floor1Kit.Guest(e), Is.False, e.Definition.Ai); }
                        if (fight.Count == 3) trios++;
                    }
                    if (floor < 4) run.AdvanceFloor();
                }
            }
            foreach (var d in EnemyCatalog.Floor4Definitions.Where(d => !d.Boss && EnemyCatalog.Profile(d.Ai).Tier != EnemyTier.Minion)) Assert.That(seen, Does.Contain(d.Ai));
            Assert.That(trios, Is.GreaterThan(3));
        }

        [Test] public void LongFightsKeepTheCapAndNeverBreak()
        {
            foreach (var d in EnemyCatalog.Floor4Definitions)
                foreach (var damage in new[] { 0, 9 })
                {
                    var state = Fight(new[] { Four(d.Ai) }, Distinct(damage, 6).Concat(Many(Hit(damage), 6)), seed: 11);
                    for (var turn = 0; turn < 40 && !state.Finished; turn++)
                    {
                        while (!state.Finished && state.Hand.Count > 0 && state.PlayCard(0)) { }
                        state.EndTurn();
                        Assert.That(state.Enemies.Count(e => e.Alive), Is.LessThanOrEqualTo(EnemyField.MaxAlive), d.Ai);
                        foreach (var e in state.Enemies.Where(e => e.Alive)) Assert.That(EnemyCatalog.Profile(e.Definition.Ai).Moves, Does.Contain(e.Intent.Id), d.Ai);
                    }
                }
        }
    }
}
