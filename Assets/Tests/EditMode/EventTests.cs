using System;
using System.Collections.Generic;
using System.Linq;
using LastWish.Domain;
using LastWish.Presentation;
using NUnit.Framework;

namespace LastWish.Tests
{
    public sealed class EventTests
    {
        [SetUp] public void Reset() => Tuning.Reset();
        [TearDown] public void Restore() => Tuning.Reset();
        private static RunState Run(long seed = 42) => new RunState(HeroKind.Warrior, seed);

        [Test] public void CatalogHasThreeHundredFiftyUniqueEventsWithSomethingToReadAndExitChoices()
        {
            Assert.That(EventCatalog.All.Count, Is.EqualTo(350));
            Assert.That(EventCatalog.All.Select(e => e.Id).Distinct().Count(), Is.EqualTo(350)); Assert.That(EventCatalog.All.Select(e => e.Name).Distinct().Count(), Is.EqualTo(350));
            foreach (var e in EventCatalog.All)
            {
                Assert.That(e.Rarity, Is.InRange(1, 5));
                foreach (var stage in e.Stages)
                {
                    Assert.That(stage.Body.Length, Is.InRange(220, 440), e.Id + ": a story, not a line");
                    foreach (var c in stage.Choices) Assert.That(c.Success.Text.Length, Is.InRange(c.IsExit ? 20 : 50, 330), e.Id + ": " + c.Label);
                }
                foreach (var stage in e.Stages)
                    Assert.That(stage.Choices.Any(c => c.IsExit), Is.True, e.Id);
                foreach (var c in e.Stages.SelectMany(s => s.Choices))
                    if (c.NextEventId.Length > 0) Assert.That(EventCatalog.Find(c.NextEventId), Is.Not.Null);
            }
        }

        [Test] public void SameSeedAndRoomReturnSameEventAndSessionWithoutRerolls()
        {
            var a = Run(); var b = Run();
            var first = a.OpenEvent("room");
            Assert.That(first.Definition.Id, Is.EqualTo(b.OpenEvent("room").Definition.Id));
            Assert.That(a.OpenEvent("room"), Is.SameAs(first));
            first.Choose(first.Stage.Choices.Count - 1);
            Assert.That(a.OpenEvent("room"), Is.SameAs(first));
            Assert.That(first.Choose(0), Is.False);
        }

        [Test] public void PurchasesAreAtomicAndCannotBeRepeated()
        {
            var run = Run(); run.Spend(run.Gold);
            var session = run.OpenEvent("sale", "bottle_vendor");
            var hp = run.Hp;
            Assert.That(session.Choose(0), Is.False);
            Assert.That(run.Hp, Is.EqualTo(hp)); Assert.That(session.Completed, Is.False);
            run.GainGold(100);
            Assert.That(session.Choose(0), Is.True);
            Assert.That(run.Gold, Is.EqualTo(70));
            Assert.That(session.Choose(0), Is.False); Assert.That(run.Gold, Is.EqualTo(70));
        }

        [Test] public void SheChoosesTheCardThatIsImprovedCopiedGildedOrLeftBehind()
        {
            var run = Run(); var teacher = run.OpenEvent("wood", "rusty_training"); var before = run.Deck.Select(c => c.Name).ToList(); Assert.That(teacher.Choose(1), Is.True);
            Assert.That(run.Deck.Select(c => c.Name), Is.EqualTo(before), "nothing changes until she has chosen"); var choice = run.NextChoice(); Assert.That((choice.Kind, choice.Count), Is.EqualTo(("upgrade", 1)));
            Assert.That(run.ApplyChoice(choice.Kind, new[] { 3, 4 }), Is.EqualTo(2)); Assert.That(run.Deck[3].Upgraded, Is.True); Assert.That(RunState.CanChoose("upgrade", run.Deck[3]), Is.False, "once only"); Assert.That(run.ApplyChoice("upgrade", new[] { 3 }), Is.Zero);
            var size = run.Deck.Count; run.ApplyChoice("copy", new[] { 3 }); Assert.That(run.Deck.Count, Is.EqualTo(size + 1)); Assert.That(run.Deck.Last().Name, Is.EqualTo(run.Deck[3].Name));
            run.ApplyChoice("gild", new[] { 0 }); Assert.That(run.Deck[0].Chroma, Is.EqualTo(ChromaKind.Golden)); Assert.That(run.ApplyChoice("gild", new[] { 0 }), Is.Zero);
            run.ApplyChoice("burn", new[] { 0 }); Assert.That(run.Deck.Count, Is.EqualTo(size)); Assert.That(new[] { "burn", "upgrade", "copy", "gild" }.All(DeckChoice.Must), Is.True); Assert.That(DeckChoice.Must("remove"), Is.False);
        }

        [Test] public void AnEventOffersThreeCardsOfTheStarsItSays()
        {
            for (var seed = 0; seed < 12; seed++)
            {
                var run = Run(seed); run.EnterRoom(run.Map.AvailableNodes().First().Id); var altar = run.OpenEvent("blood", "blood_altar"); Assert.That(altar.Choose(2), Is.True); var offer = run.NextChoice(); Assert.That((offer.Offer, offer.Count), Is.EqualTo((true, 4)));
                var cards = run.PickEventCards(offer); Assert.That(cards.Count, Is.EqualTo(3)); Assert.That(cards.All(c => c.Card.Rarity >= 4), Is.True); Assert.That(run.PickEventCards(offer).Select(c => c.Card.Id), Is.EqualTo(cards.Select(c => c.Card.Id)), "the same ones however many times she looks");
            }
        }

        [Test] public void TheRelicsOfTheEventsComeFromNowhereElse()
        {
            var given = EventCatalog.All.SelectMany(e => e.Stages).SelectMany(s => s.Choices).Select(c => c.Success.Relic).Where(r => r.Length > 0).ToList();
            foreach (var relic in EventContent.Relics) { Assert.That(given.Count(g => g == relic.Tag), Is.EqualTo(1), relic.Name); Assert.That(RunContent.Relics.Count(r => r.Tag == relic.Tag || r.Name == relic.Name), Is.EqualTo(1), relic.Name); Assert.That(LegendContent.RelicRules[relic.Tag], Is.Not.Empty, relic.Name + " does something"); }
            foreach (HeroKind hero in Enum.GetValues(typeof(HeroKind))) Assert.That(new RunState(hero, 5, EnemyRoster.Expanded).RelicPool().Any(r => EventContent.IsRelic(r.Tag)), Is.False);
        }

        [Test] public void EveryRelicOfAnEventCanBeCarriedIntoAFight()
        {
            foreach (var relic in EventContent.Relics)
            {
                var run = new RunState(HeroKind.Warrior, 9, EnemyRoster.Expanded); run.AcquireRelic(relic.Tag); var fight = run.CreateCombat(new[] { EnemyCatalog.Create("golem", 1, "a"), EnemyCatalog.Create("golem", 1, "b") }.ToList());
                for (var turn = 0; turn < 4 && !fight.Finished; turn++) { for (var n = 0; n < 6 && fight.Hand.Count > 0 && !fight.Finished; n++) fight.PlayCard(0); if (!fight.EndTurn()) break; }
                Assert.That(fight.Finished || fight.Turn > 1, Is.True, relic.Name);
            }
        }

        /// <summary>User, 2026-12-28: «que haya eventos especiales para los pisos infinitos».</summary>
        [Test] public void TheEndlessFloorsHaveEventsOfTheirOwn()
        {
            Assert.That(EventCatalog.All.Count(e => e.Deep), Is.GreaterThanOrEqualTo(100)); Assert.That(EventCatalog.All.Any(e => e.Deep && e.MinFloor >= 20), Is.True);
            int Deep(int floor) { var n = 0; for (var seed = 1; seed <= 200; seed++) { var run = Run(seed); typeof(RunState).GetProperty("Floor").SetValue(run, floor); if (run.OpenEvent("room").Definition.Deep) n++; } return n; }
            Assert.That(Deep(4), Is.Zero); Assert.That(Deep(5), Is.InRange(120, 190), "most of them, not all"); Assert.That(Deep(20), Is.InRange(120, 195));
        }

        [Test] public void WhatAnEventLeavesInHerStaysForTheWholeRun()
        {
            var run = Run(); typeof(RunState).GetProperty("Floor").SetValue(run, 15); run.Heal(int.MaxValue); var beast = run.OpenEvent("b", "beast_that_carries"); Assert.That(beast.Choose(1), Is.True); Assert.That(run.StoryStrength, Is.EqualTo(3));
            var foe = EnemyCatalog.Create("golem", 1, "a"); Assert.That(run.CreateCombat(new[] { foe }.ToList()).HeroStatuses[StatusKind.Strength], Is.EqualTo((Big)3));
            ((HashSet<string>)typeof(RunState).GetField("eventFlags", System.Reflection.BindingFlags.NonPublic | System.Reflection.BindingFlags.Instance).GetValue(run)).Add("floor_zero_open"); var zero = run.OpenEvent("z", "floor_zero"); Assert.That(zero.Choose(1), Is.True); Assert.That(run.Deck.All(c => c.Upgraded), Is.True, "the whole deck");
            var owned = run.OwnedRelics.Count; var architect = run.OpenEvent("a", "dungeon_architect"); Assert.That(architect.Choose(0), Is.True); Assert.That(run.OwnedRelics.Count, Is.EqualTo(owned + 1)); Assert.That(run.OwnedRelics.Last().Definition, Is.SameAs(architect.Given)); Assert.That(architect.Given.Rarity, Is.GreaterThanOrEqualTo(2)); Assert.That(EventContent.IsRelic(architect.Given.Tag), Is.False);
            var kept = Run(); typeof(RunState).GetProperty("StoryStrength").SetValue(kept, 4); typeof(RunState).GetProperty("StoryDexterity").SetValue(kept, 2); var again = RunState.FromSave(kept.CreateSave()); Assert.That((again.StoryStrength, again.StoryDexterity), Is.EqualTo((4, 2)));
        }

        /// <summary>"cansad{a|o}": an event speaks to the Guerrera and the Pícara one way and to the Mago the other, and nobody reads the braces.</summary>
        [Test] public void AnEventSpeaksToWhoeverPlaysIt()
        {
            Assert.That(EventWords.For("Bailas sol{a|o}, y {la heroína|el héroe} duda.", HeroKind.Rogue), Is.EqualTo("Bailas sola, y la heroína duda.")); Assert.That(EventWords.For("Bailas sol{a|o}, y {la heroína|el héroe} duda.", HeroKind.Mage), Is.EqualTo("Bailas solo, y el héroe duda."));
            var told = 0;
            foreach (HeroKind hero in Enum.GetValues(typeof(HeroKind))) foreach (var e in EventCatalog.All)
            {
                var read = EventWords.For(e, hero); if (!ReferenceEquals(read, e)) told++; Assert.That((read.Id, read.Stages.Count, e.Name.IndexOf('{')), Is.EqualTo((e.Id, e.Stages.Count, -1)));
                for (var s = 0; s < e.Stages.Count; s++) foreach (var (c, of) in read.Stages[s].Choices.Zip(e.Stages[s].Choices, (c, of) => (c, of)))
                {
                    foreach (var text in new[] { read.Stages[s].Body, read.Stages[s].Line, c.Label, c.Success.Text, c.Failure?.Text ?? "" }) Assert.That(text.IndexOfAny(new[] { '{', '}', '|' }), Is.EqualTo(-1), e.Id + ": " + text);
                    Assert.That((c.GoldCost, c.HpCost, c.MaxHpCost, c.SuccessPercent, c.SetFlag, c.NextEventId, c.NextStage, c.IsExit), Is.EqualTo((of.GoldCost, of.HpCost, of.MaxHpCost, of.SuccessPercent, of.SetFlag, of.NextEventId, of.NextStage, of.IsExit)));
                    Assert.That((c.Success.Gold, c.Success.Heal, c.Success.MaxHp, c.Success.Luck, c.Success.Relic, c.Success.Strength, c.Success.Gift), Is.EqualTo((of.Success.Gold, of.Success.Heal, of.Success.MaxHp, of.Success.Luck, of.Success.Relic, of.Success.Strength, of.Success.Gift)));
                }
            }
            Assert.That(told, Is.GreaterThan(60));
        }

        [Test] public void SacrificeCannotKillAndDoesNotPartiallyPay()
        {
            var run = Run(); var session = run.OpenEvent("blood", "blood_altar");
            run.ApplyCombatVictory(8, Array.Empty<EnemyState>());
            var gold = run.Gold;
            Assert.That(session.Choose(0), Is.False);
            Assert.That(run.Hp, Is.EqualTo(8)); Assert.That(run.Gold, Is.EqualTo(gold));
            run.Heal(1); Assert.That(session.Choose(0), Is.True);
            Assert.That(run.Hp, Is.EqualTo(1)); Assert.That(run.Gold, Is.EqualTo(gold + session.LastEffect.Gold));
        }

        [Test] public void ChainOnlyUnlocksOnAcceptedChoiceAndWaitsForItsFloor()
        {
            var run = Run();
            Assert.Throws<InvalidOperationException>(() => run.OpenEvent("locked", "lantern_ferryman"));
            var first = run.OpenEvent("start", "lost_lantern"); first.Choose(0);
            Assert.That(run.EventFlags.Contains("lantern_found"), Is.True);
            Assert.Throws<InvalidOperationException>(() => run.OpenEvent("early", "lantern_ferryman"));
            run.AdvanceFloor();
            var next = run.OpenEvent("river");
            Assert.That(next.Definition.Id, Is.EqualTo("lantern_ferryman"));
            next.Choose(next.Stage.Choices.Count - 1);
            Assert.That(run.OpenEvent("later").Definition.Id, Is.Not.EqualTo("lantern_ferryman"));
            Assert.That(run.EventHistory.Count, Is.EqualTo(2));
            Assert.That(Run().EventFlags, Is.Empty);
        }

        [Test] public void MultiStageMerchantChargesOnceAndHasDifferentChoicesAfterwards()
        {
            var run = Run(); var session = run.OpenEvent("tent", "masked_bazaar");
            var gold = run.Gold; Assert.That(session.Choose(0), Is.True);
            Assert.That(session.Completed, Is.False); Assert.That(session.StageIndex, Is.EqualTo(1));
            Assert.That(run.Gold, Is.EqualTo(gold - 20));
            Assert.That(session.Choose(0), Is.True); Assert.That(session.Completed, Is.True);
            Assert.That(run.Gold, Is.EqualTo(gold - 50));
        }

        [Test] public void RandomOutcomesAreDeterministicAndInvalidInputDoesNotConsumeThem()
        {
            var a = Run(); var b = Run();
            var x = a.OpenEvent("well", "whispering_well"); var y = b.OpenEvent("well", "whispering_well");
            Assert.That(x.Choose(-1), Is.False); Assert.That(x.Choose(99), Is.False);
            x.Choose(0); y.Choose(0);
            Assert.That(a.Gold, Is.EqualTo(b.Gold)); Assert.That(a.Hp, Is.EqualTo(b.Hp));
            Assert.That(x.Message, Is.EqualTo(y.Message));
        }

        [Test] public void GoldRewardsUseExistingInterestMechanic()
        {
            var run = Run(); run.AcquireRelic("compound_interest");
            var gold = run.Gold; var session = run.OpenEvent("coins", "scattered_coins");
            session.Choose(0);
            Assert.That(run.Gold, Is.EqualTo(gold + session.LastEffect.Gold + (gold + session.LastEffect.Gold) / 10));
        }

        [Test] public void ChoicesCannotEmptyDeckOrSellOwnedRelicsAgain()
        {
            var run = Run(); run.AdvanceFloor(); var altar = run.OpenEvent("forget", "forgetting_pool");
            while (run.Deck.Count > 1) { run.GainGold(10000); run.PurgeCard(0); }
            Assert.That(altar.Choose(0), Is.False); Assert.That(run.Deck.Count, Is.EqualTo(1));
            run.AcquireRelic("rabbit_foot");
            var merchant = run.OpenEvent("seller", "relic_peddler");
            Assert.That(merchant.Choose(0), Is.False);
        }

        [Test] public void PermanentVitalitySacrificeSurvivesOtherMaxHpRewards()
        {
            var run = Run(); run.AdvanceFloor();
            var max = run.MaxHp; var surgeon = run.OpenEvent("surgeon", "red_surgeon");
            Assert.That(surgeon.Choose(0), Is.True); Assert.That(run.MaxHp, Is.EqualTo(max - 5));
            run.AcquireRelic("iron_heart");
            Assert.That(run.MaxHp, Is.EqualTo(max + 30));
            Assert.That(run.Hp, Is.LessThanOrEqualTo(run.MaxHp));
        }

        [Test] public void HeroSheetAndCombatIncludeEventVitalityAndLuckChanges()
        {
            var render = new NullRender(); var art = new Art(render, new FileAssets()); art.LoadCore();
            var game = new GameContext(new Canvas(render), art, new SoundPlayer(null), new Preferences(), null)
                { Data = new GameData(new FileAssets()) };
            var run = Run();
            run.OpenEvent("spring", "root_spring").Choose(0);
            run.OpenEvent("luck", "spore_garden").Choose(0);
            run.AdvanceFloor(); run.OpenEvent("surgeon", "red_surgeon").Choose(0);
            var sheet = HeroSheetData.For(game, run);
            Assert.That(sheet.Stat("hp").Value, Is.EqualTo(run.MaxHp));
            Assert.That(sheet.Stat("luck").Value, Is.EqualTo(run.Luck));
            Assert.That(sheet.Stat("hp").Sources.Sum(s => s.Amount.Count()) + run.Hero.MaxHp, Is.EqualTo(run.MaxHp));
            Assert.That(sheet.Stat("luck").Sources.Sum(s => s.Amount.Count()) + run.Hero.Luck, Is.EqualTo(run.Luck));
            var combat = run.CreateCombat(run.GenerateEnemies("fight"));
            Assert.That(combat.Hero.MaxHp, Is.EqualTo(run.MaxHp));
            Assert.That(combat.Hero.Luck, Is.EqualTo(run.Luck));
        }

        [Test] public void AnOpenStoryNamesItsNextChapterAndWaitsForItsFloor()
        {
            var run = Run();
            Assert.That(run.PendingStories, Is.Empty); Assert.That(run.NextStory, Is.Null);
            run.OpenEvent("start", "lost_lantern").Choose(0);
            var story = run.PendingStories.Single();
            Assert.That(story.EventId, Is.EqualTo("lantern_ferryman"));
            Assert.That(story.StoryName, Is.EqualTo("La linterna extraviada"));
            Assert.That(story.FromName, Is.EqualTo("La linterna extraviada"));
            Assert.That((story.Chapter, story.Chapters, story.MinFloor), Is.EqualTo((2, 3, 2)));
            Assert.That(story.Ready, Is.False); Assert.That(run.NextStory, Is.Null);
            run.AdvanceFloor();
            Assert.That(run.NextStory.EventId, Is.EqualTo("lantern_ferryman"));
            var next = run.OpenEvent("river");
            Assert.That(next.Definition.Id, Is.EqualTo("lantern_ferryman"));
            Assert.That(run.PendingStories, Is.Empty, "the chapter opened: nothing waits any more");
        }

        [Test] public void DecliningAStoryLeavesNothingPendingAndTheFirstReadyChapterComesFirst()
        {
            var run = Run();
            var lantern = run.OpenEvent("lantern", "lost_lantern");
            lantern.Choose(lantern.Stage.Choices.Count - 1);
            Assert.That(run.PendingStories, Is.Empty);
            run.AdvanceFloor();
            StoryKit.Follow(run, "violin", "hollow_violin");
            StoryKit.Follow(run, "ember", "caged_ember");
            Assert.That(run.PendingStories.Select(s => s.EventId), Is.EqualTo(new[] { "string_mender", "ember_nursery" }));
            Assert.That(run.PendingStories.Select(s => s.Ready), Is.EqualTo(new[] { true, false }));
            Assert.That(run.NextStory.EventId, Is.EqualTo("string_mender"));
            Assert.That(run.OpenEvent("next").Definition.Id, Is.EqualTo("string_mender"), "the map's marker tells the truth");
        }

        [Test] public void EveryLinkedEventIsALaterChapterOfAStoryThatCanOpen()
        {
            foreach (var e in EventCatalog.All)
            {
                var first = EventCatalog.Find(EventStories.FirstChapter(e.Id));
                Assert.That(first.RequiredFlag, Is.Empty, e.Id + ": a story starts with an event anyone can meet");
                Assert.That(EventStories.Chapters(e.Id), Is.GreaterThanOrEqualTo(EventStories.Chapter(e.Id)), e.Id);
                Assert.That(EventStories.Chapter(e.Id) > 1, Is.EqualTo(e.RequiredFlag.Length > 0), e.Id + ": chapters 2+ are the flagged events");
                foreach (var c in e.Stages.SelectMany(s => s.Choices).Where(c => c.NextEventId.Length > 0))
                    Assert.That(c.SetFlag, Is.EqualTo(EventCatalog.Find(c.NextEventId).RequiredFlag), e.Id + " -> " + c.NextEventId + ": the choice must unlock the chapter it promises");
            }
            Assert.That(EventStories.Chapter("lantern_ferryman"), Is.EqualTo(2));
            Assert.That(EventStories.Chapters("lost_lantern"), Is.EqualTo(3));
            Assert.That(EventStories.Chapter("glass_sanctum"), Is.EqualTo(4));
        }

        [Test] public void DecliningChainDoesNotUnlockAndOldFloorSessionsCannotCharge()
        {
            var run = Run(); var lantern = run.OpenEvent("lantern", "lost_lantern");
            lantern.Choose(lantern.Stage.Choices.Count - 1);
            var stale = run.OpenEvent("merchant", "bottle_vendor");
            var gold = run.Gold; run.AdvanceFloor();
            Assert.That(stale.Choose(0), Is.False); Assert.That(run.Gold, Is.EqualTo(gold));
            Assert.Throws<InvalidOperationException>(() => run.OpenEvent("locked", "lantern_ferryman"));
        }

        [Test] public void EveryEligibleChoiceOnEveryFloorCanBeResolvedAndAlwaysAllowsLeaving()
        {
            foreach (var definition in EventCatalog.All)
            {
                for (var choice = 0; choice < definition.Stages[0].Choices.Count; choice++)
                {
                    var run = Run();
                    for (var floor = 1; floor < definition.MinFloor; floor++) run.AdvanceFloor();
                    // Complete each prerequisite through its real event choice, on a separate room.
                    Unlock(run, definition);
                    run.GainGold(10000);
                    var session = run.OpenEvent(definition.Id, definition.Id);
                    session.Choose(choice);
                    while (!session.Completed) session.Choose(session.Stage.Choices.Count - 1);
                    Assert.That(run.Hp, Is.InRange((Big)1, run.MaxHp), definition.Id);
                    Assert.That(run.Deck.Count, Is.GreaterThanOrEqualTo(1), definition.Id);
                }
            }
        }

        private static void Unlock(RunState run, EventDefinition definition)
        {
            if (definition.RequiredFlag.Length == 0 || run.EventFlags.Contains(definition.RequiredFlag)) return;
            var parent = EventCatalog.All.First(e => e.Stages.SelectMany(s => s.Choices).Any(c => c.SetFlag == definition.RequiredFlag));
            Unlock(run, parent);
            // The test may already be on a later floor: replay the predecessor on its supported floor.
            typeof(RunState).GetProperty("Floor").SetValue(run, parent.MinFloor);
            run.GainGold(1000); run.Heal(int.MaxValue);
            var session = run.OpenEvent("unlock_" + parent.Id, parent.Id);
            session.Choose(parent.Stages[0].Choices.ToList().FindIndex(c => c.SetFlag == definition.RequiredFlag));
            typeof(RunState).GetProperty("Floor").SetValue(run, definition.MinFloor);
        }
    }
}
