using System;
using System.Collections.Generic;
using System.Linq;
using LastWish.Domain;
using LastWish.Presentation;
using NUnit.Framework;

namespace LastWish.Tests
{
    /// <summary>Event room interface (2026-12-28 redesign, <see cref="EventTheatre"/> above and the panels below): every stage and every result of the 350 events fits its boxes
    /// (title, story, choice cards, chips, result panels), nothing overlaps, every phase draws and the cards answer the mouse
    /// and the keys (null renderer, real fonts).</summary>
    public sealed class EventLayoutTests
    {
        private static Art art;
        private static NullRender render;
        private static GameData data;

        [SetUp] public void ResetTuning() => Tuning.Reset();
        [TearDown] public void RestoreTuning() => Tuning.Reset();

        private static GameContext Game()
        {
            if (art == null) { render = new NullRender(); art = new Art(render, new FileAssets()); art.LoadCore(); data = new GameData(new FileAssets()); }
            return new GameContext(new Canvas(render), art, new SoundPlayer(new SilentAudio(), .7f, 0f), new Preferences(), null) { Data = data };
        }

        private static void SetGold(RunState run, int gold) => typeof(RunState).GetProperty("Gold").SetValue(run, (Big)gold);
        private static void SetHp(RunState run, int hp) => typeof(RunState).GetProperty("Hp").SetValue(run, (Big)hp);

        /// <summary>A run where <paramref name="def"/> can open: its floor and its story flag reached through the real parent events.</summary>
        private static RunState RunFor(EventDefinition def, long seed = 42, HeroKind hero = HeroKind.Warrior)
        {
            var run = new RunState(hero, seed);
            Unlock(run, def);
            typeof(RunState).GetProperty("Floor").SetValue(run, def.MinFloor);
            return run;
        }

        /// <summary>The event room of <paramref name="def"/> (the session is opened first so the room shows that event).</summary>
        private static EventScene Open(RunState run, EventDefinition def)
        {
            run.OpenEvent("room", def.Id);
            return new EventScene(Game(), run, "room");
        }

        private static void Unlock(RunState run, EventDefinition def)
        {
            if (def.RequiredFlag.Length == 0 || run.EventFlags.Contains(def.RequiredFlag)) return;
            var parent = EventCatalog.All.First(e => e.Stages.SelectMany(s => s.Choices).Any(c => c.SetFlag == def.RequiredFlag));
            Unlock(run, parent);
            typeof(RunState).GetProperty("Floor").SetValue(run, parent.MinFloor);
            SetGold(run, 5000); run.Heal(int.MaxValue);
            var session = run.OpenEvent("unlock_" + parent.Id, parent.Id);
            session.Choose(parent.Stages[0].Choices.ToList().FindIndex(c => c.SetFlag == def.RequiredFlag));
        }

        /// <summary>One scene per reachable stage of <paramref name="def"/> (following the choices that lead on).</summary>
        private static IEnumerable<(EventScene scene, RunState run)> Stages(EventDefinition def, int gold = 5000, int hp = -1)
        {
            var paths = new Queue<List<int>>(); paths.Enqueue(new List<int>()); var seen = new HashSet<int>();
            while (paths.Count > 0)
            {
                var path = paths.Dequeue();
                var run = RunFor(def); SetGold(run, 5000);
                var scene = Open(run, def);
                Assert.That(scene.Session.Definition.Id, Is.EqualTo(def.Id));
                foreach (var pick in path) scene.Session.Choose(pick);
                if (scene.Session.Completed || !seen.Add(scene.Session.StageIndex)) continue;
                SetGold(run, gold); if (hp > 0) SetHp(run, Math.Min(hp, run.MaxHp.Count()));
                yield return (scene, run);
                var stage = scene.Session.Stage;
                for (var i = 0; i < stage.Choices.Count; i++)
                    if (stage.Choices[i].NextStage >= 0) paths.Enqueue(path.Concat(new[] { i }).ToList());
            }
        }

        private static string Words(IEnumerable<string> lines) => string.Join(" ", string.Join(" ", lines).Split(new[] { ' ', '\n' }, StringSplitOptions.RemoveEmptyEntries));
        private static bool Inside(RectF inner, RectF outer) => inner.X >= outer.X - 0.01f && inner.Y >= outer.Y - 0.01f && inner.Right <= outer.Right + 0.01f && inner.Bottom <= outer.Bottom + 0.01f;
        private static readonly RectF Column = new RectF(EventScene.ColX, EventScene.AreaTop, EventScene.ColW, EventScene.AreaBottom - EventScene.AreaTop);

        private static readonly RectF Told = new RectF(EventScene.StoryX, EventScene.AreaTop, EventScene.StoryW, EventScene.AreaBottom - EventScene.AreaTop);

        private static void AssertChoices(EventScene scene, string label)
        {
            var lay = scene.Layout();
            Assert.That(lay.Title, Is.EqualTo(scene.Session.Definition.Name), label + ": whole title");
            Assert.That(lay.TitleRect.X, Is.GreaterThan(PauseMenu.MapButtonRect(scene).Value.Right + 4), label + ": title clear of the pause and hero buttons");
            Assert.That(lay.TitleRect.Right, Is.LessThan(1268 - 160), label + ": title clear of the gold counter");
            Assert.That(Words(lay.Body), Is.EqualTo(Words(new[] { scene.Session.Stage.Body })), label + ": every word of the story");
            Assert.That(Inside(lay.Story, Told), Is.True, label + ": story " + lay.Story);
            Assert.That(lay.Choices.Count, Is.EqualTo(scene.Session.Stage.Choices.Count), label);
Assert.That(lay.Story.H, Is.GreaterThanOrEqualTo(44 + lay.Body.Count * EventScene.BodyLine + (lay.Previous.Count > 0 ? lay.Previous.Count * EventScene.SmallLine + 16 : 0)), label + ": the story fits its panel");
            var previous = new RectF(EventScene.ColX, 0, EventScene.ColW, EventScene.AreaTop);
            foreach (var c in lay.Choices)
            {
                var name = label + " #" + (c.Index + 1);
                Assert.That(Inside(c.Rect, Column), Is.True, name + ": card on screen " + c.Rect);
                Assert.That(c.Rect.Y, Is.GreaterThanOrEqualTo(previous.Bottom), name + ": below the box before it");
                previous = c.Rect;
                var inner = c.Rect.Inflate(-24, -10);
                Assert.That(Inside(c.LabelRect, inner), Is.True, name + ": label inside");
                if (c.Cost.HasValue)
                {
                    Assert.That(Inside(c.CostRect, inner), Is.True, name + ": cost inside");
                    Assert.That(c.LabelRect.Right, Is.LessThan(c.CostRect.X - 8), name + ": label clear of the cost");
                }
                foreach (var p in c.Pieces) Assert.That(Inside(p.Rect, inner), Is.True, name + ": chip " + p.Chip.Text + " inside");
                for (var i = 0; i < c.Pieces.Count; i++)
                    for (var j = i + 1; j < c.Pieces.Count; j++)
                        Assert.That(c.Pieces[i].Rect.Intersects(c.Pieces[j].Rect), Is.False, name + ": chips " + c.Pieces[i].Chip.Text + " / " + c.Pieces[j].Chip.Text);
                if (c.Blocked) Assert.That(Inside(c.ReasonRect, inner) && c.Reason.Length > 0, Is.True, name + ": reason inside");
                if (c.Note.Count > 0) Assert.That(c.NoteY + c.Note.Count * EventScene.SmallLine, Is.LessThanOrEqualTo(c.Rect.Bottom - 8), name + ": note inside");
                Assert.That(c.Pieces.Count > 0 || c.Note.Count > 0 || c.Compact, Is.True, name + ": says what it does");
            }
        }

        [Test] public void EveryStageOfEveryEventFitsItsBoxes()
        {
            var stages = 0;
            foreach (var def in EventCatalog.All)
                foreach (var (scene, _) in Stages(def))
                { AssertChoices(scene, def.Id + " stage " + scene.Session.StageIndex); stages++; }
            Assert.That(stages, Is.EqualTo(EventCatalog.All.Sum(d => d.Stages.Count)), "every stage reached");
        }

        [Test] public void PoorAndHurtHeroesSeeWhyAChoiceIsBlocked()
        {
            var blocked = 0;
            foreach (var def in EventCatalog.All)
                foreach (var (scene, run) in Stages(def, 0, 1))
                {
                    AssertChoices(scene, def.Id + " poor");
                    foreach (var c in scene.Layout().Choices)
                    {
                        Assert.That(c.Blocked, Is.EqualTo(scene.Session.BlockReason(c.Index).Length > 0), def.Id);
                        if (!c.Blocked) continue;
                        blocked++;
                        var choice = scene.Session.Stage.Choices[c.Index];
                        if (choice.GoldCost > 0) Assert.That(c.Reason, Is.EqualTo("Te faltan " + choice.GoldCost + " de oro."), def.Id);
                    }
                    Assert.That(scene.Layout().Choices.Any(c => !c.Blocked), Is.True, def.Id + ": leaving is always possible");
                }
            Assert.That(blocked, Is.GreaterThan(100));
        }

        [Test] public void EveryResultFitsItsPanelAndListsWhatChanged()
        {
            foreach (var def in EventCatalog.All)
                for (var i = 0; i < def.Stages[0].Choices.Count; i++)
                {
                    var run = RunFor(def); SetGold(run, 5000);
                    var scene = Open(run, def);
                    var label = def.Id + " #" + (i + 1);
                    var gold = run.Gold; var hp = run.Hp;
                    scene.HandleEvent(new InputEvent(EventType.KeyDown, key: Key.D1 + i));
                    if (!scene.Session.Completed) continue;
                    var lay = scene.Layout();
                    Assert.That(lay.Result, Is.True, label);
                    Assert.That(Inside(lay.ResultPanel, Told), Is.True, label + ": panel " + lay.ResultPanel);
                    Assert.That(Inside(lay.Continue, Column), Is.True, label + ": continue " + lay.Continue);
                    Assert.That(Inside(lay.GainsPanel, Column), Is.True, label); Assert.That(lay.Continue.Y, Is.GreaterThan(lay.GainsPanel.Bottom), label); Assert.That(lay.ResultTextY + lay.ResultLines.Count * EventScene.BodyLine, Is.LessThanOrEqualTo(lay.ResultPanel.Bottom - 12), label);
                    Assert.That(lay.ResultTitle, Is.EqualTo(EventWords.For(def.Stages[0].Choices[i].Label, run.HeroKind)), label + ": whole title");
                    Assert.That(Words(lay.ResultLines), Is.EqualTo(Words(new[] { scene.Session.LastEffect.Text })), label + ": every word of the outcome");
                    foreach (var p in lay.ResultPieces) Assert.That(Inside(p.Rect, lay.GainsPanel.Inflate(-24, -16)), Is.True, label + ": " + p.Chip.Text);
                    var texts = lay.ResultPieces.Select(p => p.Chip.Text).ToList();
                    if (run.Gold != gold) Assert.That(texts, Has.Some.EqualTo((run.Gold > gold ? "+" : "−") + Math.Abs((run.Gold - gold).Count()) + " oro"), label);
                    if (run.Hp != hp) Assert.That(texts, Has.Some.EndsWith(Math.Abs((run.Hp - hp).Count()) + " vida"), label);
                    if (def.Stages[0].Choices[i].SuccessPercent < 100) Assert.That(lay.Outcome.HasValue, Is.True, label + ": risky choices say how it went");
                }
        }

        [Test] public void EveryPhaseDrawsWithHoverAndPreviews()
        {
            var game = Game();
            foreach (var def in EventCatalog.All)
            {
                var run = RunFor(def); SetGold(run, 5000);
                var scene = Open(run, def);
                for (var step = 0; step < 4 && !scene.Session.Completed; step++)
                {
                    var lay = scene.Layout();
                    foreach (var c in lay.Choices)
                    {
                        scene.HandleEvent(new InputEvent(EventType.MouseMove, c.Rect.CenterX, c.Rect.CenterY));
                        foreach (var p in c.Pieces.Where(p => p.Chip.HasPreview))
                        {
                            scene.HandleEvent(new InputEvent(EventType.MouseMove, p.Rect.CenterX, p.Rect.CenterY));
                            Assert.That(scene.HoveredChip(lay).HasValue, Is.True, def.Id + ": " + p.Chip.Text);
                            if (p.Chip.Card != null)
                            {
                                var box = EventScene.PreviewBox(p.Chip, p.Rect);
                                Assert.That(Inside(box, new RectF(0, 0, Canvas.Width, Canvas.Height)), Is.True, def.Id + ": preview on screen");
                            }
                            game.Canvas.BeginFrame(); scene.Draw(game.Canvas); game.Canvas.EndFrame();
                        }
                    }
                    for (var t = 0; t < 6; t++) { scene.Update(0.08f); game.Canvas.BeginFrame(); scene.Draw(game.Canvas); game.Canvas.EndFrame(); }
                    var next = lay.Choices.FindIndex(c => scene.Session.Stage.Choices[c.Index].NextStage >= 0);
                    scene.HandleEvent(new InputEvent(EventType.KeyDown, key: Key.D1 + (next >= 0 ? next : 0)));
                }
                for (var t = 0; t < 6; t++) { scene.Update(0.08f); game.Canvas.BeginFrame(); scene.Draw(game.Canvas); game.Canvas.EndFrame(); }
                Assert.That(scene.Session.Completed, Is.True, def.Id);
            }
        }

        [Test] public void ClickingACardChoosesItAndContinueLeaves()
        {
            var def = EventCatalog.Find("scattered_coins");
            var run = RunFor(def); SetGold(run, 10);
            var scene = Open(run, def);
            var card = scene.ChoiceRect(0);
            scene.HandleEvent(new InputEvent(EventType.MouseMove, card.CenterX, card.CenterY));
            scene.HandleEvent(new InputEvent(EventType.MouseDown, card.CenterX, card.CenterY, 1));
            Assert.That(scene.Session.Completed, Is.True);
            Assert.That(run.Gold, Is.EqualTo(10 + def.Stages[0].Choices[0].Success.Gold));
            Assert.That(scene.Cleared, Is.False);
            var button = scene.ContinueRect;
            scene.HandleEvent(new InputEvent(EventType.MouseDown, button.X - 4, button.Y - 4, 1));
            Assert.That(scene.Cleared, Is.False, "outside the button");
            scene.HandleEvent(new InputEvent(EventType.MouseDown, button.CenterX, button.CenterY, 1));
            Assert.That(scene.Cleared, Is.True);
        }

        [Test] public void ABlockedChoiceExplainsItselfAndChangesNothing()
        {
            var def = EventCatalog.Find("relic_peddler");
            var run = RunFor(def); SetGold(run, 30);
            var scene = Open(run, def);
            var card = scene.ChoiceRect(0);
            scene.HandleEvent(new InputEvent(EventType.MouseDown, card.CenterX, card.CenterY, 1));
            scene.HandleEvent(new InputEvent(EventType.KeyDown, key: Key.Return));
            Assert.That(scene.Session.Completed, Is.False);
            Assert.That(run.Gold, Is.EqualTo(30));
            Assert.That(run.OwnedRelics.Count, Is.Zero);
            Assert.That(scene.Layout().Choices[0].Reason, Is.EqualTo("Te faltan 55 de oro."));
        }

        [Test] public void KeysMoveTheFocusAndConfirmTheFocusedChoice()
        {
            var def = EventCatalog.Find("forgotten_chest");
            var run = RunFor(def); SetGold(run, 0);
            var scene = Open(run, def);
            scene.HandleEvent(new InputEvent(EventType.KeyDown, key: Key.Down));
            scene.HandleEvent(new InputEvent(EventType.KeyDown, key: Key.Down));
            scene.HandleEvent(new InputEvent(EventType.KeyDown, key: Key.Up));
            scene.HandleEvent(new InputEvent(EventType.KeyDown, key: Key.Return));
            Assert.That(scene.Session.Completed, Is.True);
            Assert.That(scene.Session.LastChoice.Label, Is.EqualTo("Recoger la bolsa de al lado"));
            Assert.That(run.Gold, Is.EqualTo(def.Stages[0].Choices[1].Success.Gold));
            scene.HandleEvent(new InputEvent(EventType.KeyDown, key: Key.Return));
            Assert.That(scene.Cleared, Is.True);
        }

        [Test] public void MultiStageEventsShowWhatTheLastStepSettled()
        {
            var def = EventCatalog.Find("masked_bazaar");
            var run = RunFor(def); SetGold(run, 100);
            var scene = Open(run, def);
            Assert.That(scene.Layout().Previous, Is.Empty);
            scene.HandleEvent(new InputEvent(EventType.KeyDown, key: Key.D1));
            Assert.That(scene.Session.StageIndex, Is.EqualTo(1));
            var lay = scene.Layout();
            Assert.That(Words(lay.Previous), Is.EqualTo(Words(new[] { def.Stages[0].Choices[0].Success.Text })));
            Assert.That(lay.Choices.Count, Is.EqualTo(def.Stages[1].Choices.Count));
            AssertChoices(scene, "bazaar stage 2");
        }

        [Test] public void ChipsNameTheCardAndRelicAtStake()
        {
            var bazaar = EventCatalog.Find("masked_bazaar"); var scene = Open(RunFor(bazaar), bazaar);
            Assert.That(scene.EffectChips(new EventEffect("x", upgrade: true)).Single().Text, Is.EqualTo("Mejora la carta que elijas"));
            var relic = scene.EffectChips(new EventEffect("x", relic: "rabbit_foot")).Single();
            Assert.That(relic.Relic, Is.Not.Null); Assert.That(relic.Text, Is.EqualTo("Reliquia: " + relic.Relic.Name));
            var all = scene.EffectChips(new EventEffect("x", gold: 5, heal: 6, maxHp: 7, luck: 8, damage: 9, remove: true, card: 4, copy: true, gild: true, wounds: 2));
            Assert.That(all.Select(c => c.Text), Is.EqualTo(new[] { "+5 oro", "+6 vida", "+7 vida máx.", "+8 suerte", "hasta −9 vida", "Dora la carta que elijas", "Copia la carta que elijas", "Pierdes la carta que elijas", "Elige 1 de 3 cartas épicas o mejores", "2 Heridas en tu mazo" }));
            Assert.That(EventScene.CostChip(new EventChoice("a", new EventEffect("x"), goldCost: 1000000)).Value.Text, Is.EqualTo("−1000000 oro"));
        }

        [Test] public void EveryEventHasSomebodyOrSomethingInIt()
        {
            var game = Game(); var scenes = EventSceneInfo.All(game.Art); Assert.That(scenes.Keys, Is.EquivalentTo(EventCatalog.All.Select(e => e.Id)));
            var sheets = System.IO.Directory.GetFiles(System.IO.Path.Combine(Clips.Root, "Events"), "*.png").Select(System.IO.Path.GetFileNameWithoutExtension).ToList();
            foreach (var pair in scenes)
            {
                Assert.That(pair.Value.Actor != null || pair.Value.Prop != null, Is.True, pair.Key); var prop = pair.Value.Prop; if (prop == null || prop.StartsWith("foe:")) continue;
                Assert.That(sheets, Has.Member(prop)); Assert.That(sheets, Has.Member(prop + "_halo"));
            }
            Assert.That(sheets.Where(s => !s.EndsWith("_halo")), Is.EquivalentTo(scenes.Values.Select(s => s.Prop).Where(p => p != null && !p.StartsWith("foe:")).Distinct()), "nothing is left over");
            Assert.That(scenes.Values.Select(s => s.Actor).Distinct().Count(), Is.GreaterThan(50));
        }

        [Test] public void TheThingChangesOnceAndStaysChanged()
        {
            Assert.That(EventProp.At(0, -1), Is.EqualTo((0, 0))); Assert.That(EventProp.At(1.6f, -1).row, Is.Zero); Assert.That(EventProp.At(9, 0), Is.EqualTo((1, 0))); Assert.That(EventProp.At(9, .45f), Is.EqualTo((1, 5)));
            for (var t = .51f; t < 6; t += .1f) { var (row, column) = EventProp.At(9, t); Assert.That(row, Is.EqualTo(2)); Assert.That(column, Is.InRange(0, EventProp.Cells - 1)); }
        }

        [Test] public void WhatSheChoosesHappensOnTheStage()
        {
            var def = EventCatalog.Find("bottle_vendor"); var run = RunFor(def); SetGold(run, 200); var scene = Open(run, def); Assert.That(scene.Stage.Line, Is.EqualTo(def.Stages[0].Line)); Assert.That(scene.Stage.HasActor && scene.Stage.HasProp, Is.True);
            Assert.That(scene.Told, Is.False); scene.HandleEvent(new InputEvent(EventType.MouseDown, 200, 460, 1)); Assert.That(scene.Told, Is.True, "a click on the text tells it all"); Assert.That(scene.Session.Completed, Is.False);
            var card = scene.ChoiceRect(0); scene.HandleEvent(new InputEvent(EventType.MouseDown, card.CenterX, card.CenterY, 1)); Assert.That(scene.Stage.Flying, Is.GreaterThan(3), "the coins she pays"); for (var i = 0; i < 90; i++) scene.Update(1 / 20f); Assert.That(scene.Stage.Flying, Is.Zero); Assert.That(scene.Stage.HeroAnim, Is.EqualTo("idle"));
            def = EventCatalog.Find("corpse_wedding"); run = RunFor(def); SetGold(run, 200); scene = Open(run, def); scene.HandleEvent(new InputEvent(EventType.KeyDown, key: Key.D1)); Assert.That(scene.Stage.Line, Is.EqualTo(def.Stages[1].Line));
            scene.HandleEvent(new InputEvent(EventType.KeyDown, key: Key.D3)); for (var i = 0; i < 40; i++) scene.Update(1 / 20f); Assert.That(scene.Stage.PrizeRelic.Tag, Is.EqualTo("bridal_veil")); Assert.That(run.HasRelic("bridal_veil"), Is.True);
        }

        [Test] public void WhatIsSaidIsNeverOffTheScreen()
        {
            foreach (var def in EventCatalog.All)
            {
                if (def.Stages[0].Line.Length == 0) continue; var run = RunFor(def); var scene = Open(run, def); scene.Stage.Hurry(); scene.Stage.Say(def.Stages[0].Line); scene.Update(.1f); var view = scene.Stage.Bubble();
                Assert.That(Inside(view.Box, new RectF(330, 90, Canvas.Width - 340, EventTheatre.GroundY - 90)), Is.True, def.Id + ": " + view.Box);
            }
        }

        [TestCase(0)] [TestCase(1)] [TestCase(999)] [TestCase(int.MaxValue)]
        public void HugeAmountsStillFitTheCard(int gold)
        {
            var def = EventCatalog.Find("relic_peddler");
            var run = RunFor(def); SetGold(run, gold);
            var scene = Open(run, def);
            AssertChoices(scene, "gold " + gold);
        }
    }
}
