using System.Collections;
using System.Collections.Generic;
using System.Linq;
using LastWish.Domain;
using LastWish.Presentation;
using NUnit.Framework;
using UnityEngine.TestTools;

using Key = LastWish.Presentation.Key;

namespace LastWish.Tests
{
    /// <summary>The strategy cards and relics (Domain StrategyContent) on screen in Unity: every card is dealt and what can be played is
    /// played with the keyboard, the ones that ask get an answer, and captures go to TestResults/ for visual review.</summary>
    public sealed class StrategyCardTests
    {
        private static CombatScene scene;

        private static CardDefinition Card(string id) => RunContent.Cards.First(c => c.Id == id);
        private static OwnedRelic Relic(string tag) => new OwnedRelic(RunContent.Relics.Single(r => r.Tag == tag));
        /// <summary>Mana to spare, so that the hands can be emptied.</summary>
        private static List<OwnedRelic> Rich(params string[] tags) => Enumerable.Repeat("combat_amulet", 9).Concat(tags).Select(Relic).ToList();
        private static List<EnemyState> Foes(string prefix = "g") => EnemyCatalog.CreateGroup(EnemyCatalog.Floor4Groups.First().Key, 4, prefix);

        private static IEnumerator Open(HeroKind hero, IEnumerable<string> cards, List<OwnedRelic> relics, int hp, List<EnemyState> enemies)
        {
            var manager = GameDriver.Manager;
            manager.StartRun(new RunState(hero, 42, EnemyRoster.Expanded));
            var state = new CombatState(HeroDefinition.OriginalFor(hero), cards.Select(Card), 42, hp, enemies, relics: relics) { Invincible = true };
            scene = new CombatScene(GameDriver.Game.Context, state, relics, false);
            manager.Push(scene);
            yield return GameDriver.Seconds(1.7f);                  // the opening hand is dealt
        }

        private static IEnumerator Play(string id, string capture = null)
        {
            var before = scene.State.CardsPlayedCombat;
            for (var attempt = 0; attempt < 4 && scene.State.CardsPlayedCombat == before; attempt++)   // a real mouse over the Game view lets the aim go
            {
                var at = scene.State.Hand.ToList().FindIndex(c => c.Id == id);
                Assert.That(at, Is.GreaterThanOrEqualTo(0), id + " in hand");
                GameDriver.Key(Key.D1 + at); GameDriver.Key(Key.Return);
                yield return GameDriver.Seconds(0.8f);
            }
            if (scene.State.Pick == null) yield break;
            yield return GameDriver.Seconds(1.0f);                  // the options open once the play is over
            if (capture != null) GameDriver.Capture(capture);
            var options = scene.State.Pick.Options.Count; Assert.That(options, Is.GreaterThan(0), id + " asks something");
            for (var attempt = 0; attempt < 4 && scene.State.Pick != null; attempt++) { GameDriver.Key(Key.D1); yield return GameDriver.Seconds(0.7f); }
            Assert.That(scene.State.Pick, Is.Null, id + ": the first option was taken with its number");
        }

        /// <summary>The cards of a class, five at a time, with two turns to play them.</summary>
        private static IEnumerator DealAndPlay(HeroKind hero, string name, params string[] classes)
        {
            yield return GameDriver.Boot();
            var played = new HashSet<string>(); var all = StrategyContent.Cards.Where(c => classes.Contains(c.ClassId)).Select(c => c.Id).ToArray();
            for (var page = 0; page * 5 < all.Length; page++)
            {
                var hand = all.Skip(page * 5).Take(5).ToArray();
                yield return Open(hero, hand, Rich(), 60, Foes());
                foreach (var id in hand) Assert.That(CardArtAnimations.For(GameDriver.Game.Context.Art, id), Is.Not.Null, id + " is animated");
                GameDriver.Capture("strategy-hand-" + name + "-" + (page + 1));
                for (var turn = 0; turn < 2 && !scene.State.Finished; turn++)
                {
                    for (var n = 0; n < 6 && !scene.State.Finished; n++)
                    {
                        var at = Enumerable.Range(0, scene.State.Hand.Count).Where(scene.State.CanPlay).DefaultIfEmpty(-1).First();
                        if (at < 0) break;
                        var id = scene.State.Hand[at].Id; var before = scene.State.CardsPlayedCombat;
                        yield return Play(id, "strategy-pick-" + id);
                        Assert.That(scene.State.CardsPlayedCombat, Is.GreaterThan(before), id + " was played with the keyboard");
                        played.Add(id);
                    }
                    if (turn == 0) GameDriver.Capture("strategy-played-" + name + "-" + (page + 1));
                    if (scene.State.Finished) break;
                    GameDriver.Key(Key.E); yield return GameDriver.Seconds(2.6f);
                }
            }
            Assert.That(played.Count(StrategyContent.IsCard), Is.GreaterThan(all.Length * 2 / 3), "most of them could be played: " + string.Join(", ", played));
        }

        [UnityTest] public IEnumerator EveryWarriorStrategyCardIsDealtAndPlayed() { yield return DealAndPlay(HeroKind.Warrior, "warrior", "warrior"); }
        [UnityTest] public IEnumerator EveryMageStrategyCardIsDealtAndPlayed() { yield return DealAndPlay(HeroKind.Mage, "mage", "mage"); }
        [UnityTest] public IEnumerator EveryRogueAndNeutralStrategyCardIsDealtAndPlayed() { yield return DealAndPlay(HeroKind.Rogue, "rogue", "rogue", "neutral"); }

        [UnityTest]
        public IEnumerator TheFiveBeastPiecesWakeItUp()
        {
            yield return GameDriver.Boot();
            var pieces = StrategyContent.Cards.Where(c => StrategyContent.IsBeastPiece(c.Id)).Select(c => c.Id).ToArray();
            yield return Open(HeroKind.Warrior, pieces, Rich(), 60, Foes());
            foreach (var id in pieces) if (scene.State.Hand.Any(c => c.Id == id) && !scene.State.Finished) yield return Play(id);
            GameDriver.Capture("strategy-beast-1");
            Assert.That(scene.State.HeroStatuses[StatusKind.Beast], Is.EqualTo(StrategyContent.BeastWhole), "all of it is awake");
            if (scene.State.Finished) yield break;
            GameDriver.Key(Key.E); yield return GameDriver.Seconds(3.2f);
            GameDriver.Capture("strategy-beast-2");
            if (!scene.State.Finished) Assert.That(scene.State.Hand.Any(c => StrategyContent.IsBeastPiece(c.Id)), Is.True, "its pieces come back every turn");
        }

        [UnityTest]
        public IEnumerator TheMistressTheLegionAndTheHoarderOnScreen()
        {
            yield return GameDriver.Boot();
            yield return Open(HeroKind.Warrior, new[] { "wr_lanza_larga", "wr_mangual", "wr_maestra_de_armas", "wr_llamar_a_filas", "wr_cerrar_la_guardia" }, Rich(), 60, Foes());
            foreach (var id in new[] { "wr_maestra_de_armas", "wr_lanza_larga", "wr_mangual", "wr_llamar_a_filas", "wr_cerrar_la_guardia" }) yield return Play(id);
            GameDriver.Capture("strategy-arms-1");
            Assert.That(scene.State.InPlay.Count(c => StrategyContent.IsWeapon(c.Id)), Is.EqualTo(2), "both weapons at once");
            GameDriver.Key(Key.E); yield return GameDriver.Seconds(3.4f);
            GameDriver.Capture("strategy-arms-2");

            yield return Open(HeroKind.Rogue, new[] { "m_acaparar", "m_los_cinco_sellos", "m_mano_llena", "e_puno_cerrado" }, Rich(), 60, Foes("h"));
            yield return Play("m_acaparar"); yield return Play("m_los_cinco_sellos"); yield return Play("m_mano_llena");
            Assert.That(scene.State.Victory, Is.True, "the seals win the fight");
            yield return GameDriver.Until(() => !(GameDriver.Manager.Top is CombatScene), 12, "the fight closes with its reward");
            yield return GameDriver.Seconds(2.5f);
            GameDriver.Capture("strategy-hoard-reward");
        }
    }
}
