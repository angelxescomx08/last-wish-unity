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
    /// <summary>The ultra combo, chain and win-the-fight cards (Domain ComboContent) on screen in Unity: every one is dealt and what can be
    /// played is played with the keyboard, three fights are won without beating anybody, and captures go to TestResults/ for visual review.</summary>
    public sealed class ComboCardTests
    {
        private static CombatScene scene;

        private static CardDefinition Card(string id) => RunContent.Cards.Concat(ComboContent.Tokens).First(c => c.Id == id);
        private static OwnedRelic Relic(string tag) => new OwnedRelic(RunContent.Relics.Single(r => r.Tag == tag));
        /// <summary>Mana to spare, so that the hands can be emptied.</summary>
        private static List<OwnedRelic> Rich(params string[] tags) => Enumerable.Repeat("combat_amulet", 9).Concat(tags).Select(Relic).ToList();

        private static IEnumerator Open(HeroKind hero, IEnumerable<string> cards, List<OwnedRelic> relics, int hp, List<EnemyState> enemies)
        {
            var manager = GameDriver.Manager;
            manager.StartRun(new RunState(hero, 42, EnemyRoster.Expanded));
            var state = new CombatState(HeroDefinition.OriginalFor(hero), cards.Select(Card), 42, hp, enemies, relics: relics) { Invincible = true };
            scene = new CombatScene(GameDriver.Game.Context, state, relics, false);
            manager.Push(scene);
            yield return GameDriver.Seconds(1.7f);                  // the opening hand is dealt
        }

        private static IEnumerator Play(string id)
        {
            var before = scene.State.CardsPlayedCombat;
            for (var attempt = 0; attempt < 4 && scene.State.CardsPlayedCombat == before; attempt++)   // a real mouse over the Game view lets the aim go
            {
                var at = scene.State.Hand.ToList().FindIndex(c => c.Id == id);
                Assert.That(at, Is.GreaterThanOrEqualTo(0), id + " in hand");
                GameDriver.Key(Key.D1 + at); GameDriver.Key(Key.Return);
                yield return GameDriver.Seconds(0.9f);
            }
        }

        /// <summary>The hero's nine cards, the neutral ones and what they turn into, five at a time, with two turns to play them.</summary>
        private static IEnumerator DealAndPlay(HeroKind hero)
        {
            yield return GameDriver.Boot();
            var played = new HashSet<string>(); var name = hero.ToString().ToLowerInvariant();
            var all = ComboContent.Cards.Concat(ComboContent.Tokens).Where(c => c.ClassId == name || c.ClassId == "neutral").Select(c => c.Id).ToArray();
            for (var page = 0; page * 5 < all.Length; page++)
            {
                var hand = all.Skip(page * 5).Take(5).ToArray();
                yield return Open(hero, hand, Rich(), 12, EnemyCatalog.CreateGroup(EnemyCatalog.Floor4Groups.First().Key, 4, "g"));
                foreach (var id in hand) Assert.That(CardArtAnimations.For(GameDriver.Game.Context.Art, id), Is.Not.Null, id + " is animated");
                GameDriver.Capture("combo-hand-" + name + "-" + (page + 1));
                for (var turn = 0; turn < 2 && !scene.State.Finished; turn++)
                {
                    for (var n = 0; n < 7 && !scene.State.Finished; n++)
                    {
                        var at = Enumerable.Range(0, scene.State.Hand.Count).Where(scene.State.CanPlay).DefaultIfEmpty(-1).First();
                        if (at < 0) break;
                        var id = scene.State.Hand[at].Id; var before = scene.State.CardsPlayedCombat;
                        yield return Play(id);
                        Assert.That(scene.State.CardsPlayedCombat, Is.GreaterThan(before), id + " was played with the keyboard");
                        played.Add(id);
                    }
                    if (scene.State.Finished) break;
                    GameDriver.Key(Key.E); yield return GameDriver.Seconds(2.6f);
                }
            }
            Assert.That(played.Count(id => ComboContent.IsCard(id) || ComboContent.IsToken(id)), Is.GreaterThan(13), "most of them could be played: " + string.Join(", ", played));
        }

        [UnityTest] public IEnumerator EveryWarriorComboCardIsDealtAndPlayed() { yield return DealAndPlay(HeroKind.Warrior); }
        [UnityTest] public IEnumerator EveryMageComboCardIsDealtAndPlayed() { yield return DealAndPlay(HeroKind.Mage); }
        [UnityTest] public IEnumerator EveryRogueComboCardIsDealtAndPlayed() { yield return DealAndPlay(HeroKind.Rogue); }

        [UnityTest]
        public IEnumerator TheSealsTheReactionsAndTheDawnWinTheFight()
        {
            yield return GameDriver.Boot();
            yield return Open(HeroKind.Warrior, new[] { "m_los_cinco_sellos", "e_puno_cerrado", "m_mano_llena" }, Rich(), 60, EnemyCatalog.CreateBoss("reina_ceniza", 4));
            yield return Play("m_los_cinco_sellos");
            GameDriver.Capture("combo-seals-1");
            yield return Play("m_mano_llena");
            GameDriver.Capture("combo-seals-2");
            Assert.That(scene.State.Victory, Is.True, "the five seals win, even against a boss that rises again");
            yield return GameDriver.Until(() => !(GameDriver.Manager.Top is CombatScene), 12, "the fight closes with its reward");

            yield return Open(HeroKind.Rogue, new[] { "e_esperar_al_alba", "e_puno_cerrado" }, Rich(), 60, EnemyCatalog.CreateGroup(EnemyCatalog.Floor4Groups.First().Key, 4, "g"));
            yield return Play("e_esperar_al_alba");
            GameDriver.Capture("combo-dawn-1");
            for (var turn = 0; turn < 5 && !scene.State.Finished; turn++) { GameDriver.Key(Key.E); yield return GameDriver.Seconds(3.2f); }
            GameDriver.Capture("combo-dawn-2");
            Assert.That(scene.State.Victory, Is.True, "the dawn wins");
        }
    }
}
