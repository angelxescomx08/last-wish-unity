using System;
using System.Collections.Generic;
using System.IO;
using System.Linq;
using LastWish.Domain;
using LastWish.Presentation;
using NUnit.Framework;

namespace LastWish.Tests
{
    /// <summary>User, 2026-12-25: «podrías hacer la versión ya para jugar en celular»: the whole game with one finger, without a mouse nor keys.</summary>
    public sealed class TouchTests
    {
        private static Art art; private static GameData data; private static Canvas canvas;
        private GameContext game; private SceneManager man; private FingerInput fingers;

        [SetUp] public void Phone() { Tuning.Reset(); Device.Touch = true; Tooltip.Hush = false; }
        [TearDown] public void Computer() { Tuning.Reset(); Device.Touch = Device.Small = false; Tooltip.Hush = false; Touchables.Clear(); }

        private SceneManager On(Scene top = null, RunState run = null)
        {
            if (art == null) { var render = new NullRender(); art = new Art(render, new FileAssets()); art.LoadCore(); data = new GameData(new FileAssets()); canvas = new Canvas(render); }
            game = new GameContext(canvas, art, new SoundPlayer(null), new Preferences(), null) { Data = data }; man = new SceneManager(game, new MainMenuScene(game, false, false)); fingers = new FingerInput(man);
            if (run != null) man.StartRun(run); if (top != null) man.Push(top); Wait(0.1f); return man;
        }
        private GameContext Game() { if (game == null) On(); return game; }
        /// <summary>A frame as the phone makes it: the fingers, the screen, the drawing.</summary>
        private void Frame() { fingers.Update(1 / 60f); man.Update(1 / 60f); game.Time += 1 / 60f; canvas.BeginFrame(); man.Draw(canvas); canvas.EndFrame(); }
        private void Wait(float seconds) { for (var i = 0; i < Math.Ceiling(seconds * 60); i++) Frame(); }
        private void Tap(float x, float y, float held = 0.06f) { fingers.Down(x, y); Wait(held); fingers.Up(x, y); Wait(0.05f); }
        private void Tap(RectF r) => Tap(r.CenterX, r.CenterY);
        private void Drag(float x0, float y0, float x1, float y1, int steps = 12) { fingers.Down(x0, y0); Frame(); for (var i = 1; i <= steps; i++) { fingers.Move(x0 + (x1 - x0) * i / steps, y0 + (y1 - y0) * i / steps); Frame(); } }
        private static void Rich(RunState run, int gold) => typeof(RunState).GetProperty("Gold").SetValue(run, (Big)gold);
        private static CardDefinition Card(string id) => RunContent.Cards.First(c => c.Id == id).Copy();
        private static EnemyState Foe(string ai, int n) => EnemyCatalog.Create(ai, 9, ai + n);
        private CombatScene Fight(string[] hand, params EnemyState[] foes)
        {
            Game(); var state = new CombatState(HeroDefinition.For(HeroKind.Mage), hand.Select(id => Card(id).WithInnate()).Concat(RunContent.StarterDeck(HeroKind.Mage)).ToList(), 7, -1, foes.ToList());
            var scene = new CombatScene(game, state, new List<OwnedRelic>(), floor: 9); On(scene, new RunState(HeroKind.Mage, 5, EnemyRoster.Expanded)); Wait(2.6f); return scene;
        }
        private static (float x, float y) InHand(CombatScene s, string id) { var i = s.State.Hand.ToList().FindIndex(c => c.Id == id); Assert.That(i, Is.GreaterThanOrEqualTo(0), id); var r = Rects(s, "cardRects")[i]; return (r.CenterX, Math.Min(690, r.CenterY)); }
        private static List<IRect> Rects(CombatScene s, string field) => (List<IRect>)typeof(CombatScene).GetField(field, System.Reflection.BindingFlags.Instance | System.Reflection.BindingFlags.NonPublic).GetValue(s);

        // ------------------------------------------------------------------ a fight

        [Test] public void ATapLooksAtACardAndASecondOneOnAnEnemyPlaysIt()
        {
            var s = Fight(new[] { "a_golpe_pesado", "mg_vapor_hirviente" }, Foe("rata", 0), Foe("sapo", 1)); var hp = s.State.Enemies[1].Hp; var (x, y) = InHand(s, "a_golpe_pesado");
            Tap(x, y); Assert.That(s.LookedCard?.Id, Is.EqualTo("a_golpe_pesado")); Assert.That(Tooltip.Shown, Does.Contain("Golpe Pesado")); Assert.That(s.State.Enemies[1].Hp, Is.EqualTo(hp), "only looking"); Assert.That(s.HoldingCard, Is.False);
            Tap(x, y); Assert.That(s.State.Enemies.All(e => e.Hp == e.MaxHp), Is.True, "with two in front it has to be said which"); Assert.That(s.LookedCard?.Id, Is.EqualTo("a_golpe_pesado"));
            Tap(Rects(s, "enemyRects")[1]); Assert.That(s.State.Enemies[1].Hp, Is.LessThan(hp)); Assert.That(s.State.Enemies[0].Hp, Is.EqualTo(s.State.Enemies[0].MaxHp)); Assert.That(s.LookedCard, Is.Null);
        }

        [Test] public void ATappedCardIsPlayedWhenThereIsNothingToChoose()
        {
            var s = Fight(new[] { "a_golpe_pesado" }, Foe("golem", 0)); var hp = s.State.Enemies[0].Hp; var (x, y) = InHand(s, "a_golpe_pesado"); Tap(x, y); Tap(x, y); Assert.That(s.State.Enemies[0].Hp, Is.LessThan(hp)); Wait(1.5f);
            var guard = s.State.Hand.First(c => c.Block > 0); var block = s.State.Block; (x, y) = InHand(s, guard.Id); Tap(x, y); Assert.That(s.State.Block, Is.EqualTo(block)); Tap(x, y); Assert.That(s.State.Block, Is.GreaterThan(block));
        }

        [Test] public void ACardIsDraggedOntoAnEnemyOrOutOfTheHand()
        {
            var s = Fight(new[] { "a_golpe_pesado", "a_furia" }, Foe("rata", 0), Foe("sapo", 1)); var enemy = Rects(s, "enemyRects")[1]; var hp = s.State.Enemies[1].Hp; var (x, y) = InHand(s, "a_golpe_pesado");
            Drag(x, y, enemy.CenterX, enemy.CenterY); Assert.That(s.HoldingCard, Is.True); fingers.Up(enemy.CenterX, enemy.CenterY); Frame(); Assert.That(s.State.Enemies[1].Hp, Is.LessThan(hp)); Assert.That(s.HoldingCard, Is.False); Wait(1.5f);
            var guard = s.State.Hand.First(c => c.Block > 0); var block = s.State.Block; (x, y) = InHand(s, guard.Id); Drag(x, y, x, 300); fingers.Up(x, 300); Frame(); Assert.That(s.State.Block, Is.GreaterThan(block));
            var left = s.State.Hand.Count; var any = s.State.Hand[0]; (x, y) = InHand(s, any.Id); Drag(x, y, x, 380); fingers.Move(x, 680); Frame(); fingers.Up(x, 680); Frame(); Assert.That(s.State.Hand.Count, Is.EqualTo(left), "back in the hand it is not played"); Assert.That(s.HoldingCard, Is.False);
        }

        [Test] public void WithOneEnemyLeftTheCardIsForItWhereverItIsLetGo()
        {
            var s = Fight(new[] { "a_golpe_pesado" }, Foe("golem", 0)); var hp = s.State.Enemies[0].Hp; var (x, y) = InHand(s, "a_golpe_pesado"); Drag(x, y, 300, 260); fingers.Up(300, 260); Frame(); Assert.That(s.State.Enemies[0].Hp, Is.LessThan(hp));
        }

        [Test] public void AFingerThatSlidesAlongTheHandLooksAtEachCard()
        {
            var s = Fight(new[] { "a_golpe_pesado", "a_furia", "mg_llamarada" }, Foe("golem", 0)); var hand = Rects(s, "cardRects").ToList(); var seen = new HashSet<CardDefinition>(); var y = 640f;
            fingers.Down(hand[0].CenterX, y); Frame(); for (var x = (float)hand[0].CenterX; x < hand[hand.Count - 1].CenterX + 10; x += 9) { fingers.Move(x, y); Frame(); seen.Add(s.LookedCard); } fingers.Up(hand[hand.Count - 1].CenterX, y); Frame();
            Assert.That(seen.Count, Is.EqualTo(s.State.Hand.Count)); Assert.That(s.State.Enemies[0].Hp, Is.EqualTo(s.State.Enemies[0].MaxHp)); Assert.That(s.LookedCard, Is.SameAs(s.State.Hand[s.State.Hand.Count - 1]), "it stays up");
        }

        [Test] public void TheEnemiesAreExplainedAndAFingerThatStaysOpensEverything()
        {
            var s = Fight(new[] { "a_golpe_pesado" }, Foe("rata", 0), Foe("sapo", 1)); var enemy = Rects(s, "enemyRects")[1]; Tap(enemy.CenterX, enemy.CenterY - 40); Assert.That(Tooltip.Shown, Does.Contain("Sapo")); Assert.That(s.HasOverlay, Is.False);
            fingers.Down(enemy.CenterX, enemy.CenterY); Wait(0.7f); Assert.That(s.Overlay, Is.InstanceOf<InspectOverlay>()); fingers.Up(enemy.CenterX, enemy.CenterY); Wait(0.2f); Assert.That(s.HasOverlay, Is.True); Tap(4, 700); Assert.That(s.HasOverlay, Is.False);
        }

        [Test] public void TheTurnEndsAndTheSmallButtonsForgiveAFingertip()
        {
            var s = Fight(new[] { "a_golpe_pesado" }, Foe("rata", 0)); var turn = s.State.Turn; Tap(CombatScene.PauseRect.CenterX, CombatScene.PauseRect.Bottom + 14); Assert.That(man.Pause, Is.Not.Null, "14 px under the button"); Tap(PauseMenu.ButtonRect(0).CenterX, PauseMenu.ButtonRect(0).CenterY); Assert.That(man.Pause, Is.Null);
            Tap(CombatScene.MapRect); Assert.That(man.MapPeek, Is.Not.Null); Tap(MapPeek.BackRect); Assert.That(man.MapPeek, Is.Null); Tap(1170, 34); Wait(6); Assert.That(s.State.Turn, Is.EqualTo(turn + 1));
        }

        /// <summary>On a phone what a card says is larger than on a computer, whole, on the screen, and the enemies stay in sight.</summary>
        [Test] public void EveryCardIsExplainedLargeAndWhole()
        {
            On(); canvas.BeginFrame(); var small = new List<string>();
            foreach (var card in RunContent.Cards)
            {
                var content = Tooltip.Card(game, card, 7, 7); var at = Tooltip.DrawIn(canvas, game, content, new RectF(8, 74, 742, 352)); Assert.That(at.X >= 0 && at.Y >= 0 && at.Right <= 1280 && at.Bottom <= 720, Is.True, card.Id + " " + at);
                if (at.Right > 752) small.Add(card.Id);
                foreach (var x in new[] { 60f, 420f, 640f, 1080f }) { var beside = new RectF(x, 270, 140, 190); var tip = Tooltip.Draw(canvas, game, content, (x + 70, 360), beside); Assert.That(tip.X >= 0 && tip.Y >= 0 && tip.Right <= 1280.5f && tip.Bottom <= 720.5f, Is.True, card.Id + " beside " + x + " " + tip); }
            }
            Assert.That(small.Count, Is.LessThan(RunContent.Cards.Count / 8), "nearly none reaches the enemies: " + string.Join(" ", small)); canvas.EndFrame();
        }

        // ------------------------------------------------------------------ the rest of the game

        [Test] public void NothingIsBoughtOrChosenByTheFirstTap()
        {
            On(); var run = new RunState(HeroKind.Mage, 11, EnemyRoster.Expanded); Rich(run, 5000); run.EnterRoom(run.Map.AvailableNodes().First().Id);
            var shop = new ShopScene(game, run); man.StartRun(run); man.Push(shop); Wait(1); var gold = run.Gold;
            Tap(ShopScene.CardRect(0)); Assert.That(run.Gold, Is.EqualTo(gold)); Assert.That(Tooltip.Shown, Does.Contain("Tócala otra vez para comprarla"));
            var other = ShopScene.CardRect(1); Tap(other); Assert.That(run.Gold, Is.EqualTo(gold), "another one is only looked at"); Tap(other); Assert.That(run.Gold, Is.LessThan(gold)); Assert.That(shop.CardSold(1), Is.True); Assert.That(shop.CardSold(0), Is.False);
            man.Pop(); var machine = new GachaScene(game, run); man.Push(machine); Wait(1); gold = run.Gold; Tap(GachaScene.PullButton(PullKind.Normal)); Assert.That(run.Gold, Is.LessThan(gold), "the buttons of the machine act at once"); Assert.That(run.Pulls, Is.EqualTo(1)); man.Pop(); var ev = new EventScene(game, run, run.CurrentRoomId); man.Push(ev); Wait(1.5f); var choice = ev.Layout().Choices[0].Rect; var stage = ev.Session.Stage; Tap(choice.X + 12, choice.Bottom - 6); Assert.That(ev.Session.Stage, Is.SameAs(stage)); Assert.That(ev.Session.Completed, Is.False);
        }

        private static RelicOffer Relic(string id) => new RelicOffer(RunContent.RelicById(id), ChromaKind.None);
        private TreasureScene Chest(params string[] ids) { Game(); var run = new RunState(HeroKind.Mage, 11, EnemyRoster.Expanded); var room = new TreasureScene(game, run, ids.Select(Relic).ToList()); On(room, run); return room; }
        private PackOpeningScene Pack(int picks = 1, CardDefinition card = null)
        {
            Game(); var run = new RunState(HeroKind.Mage, 11, EnemyRoster.Expanded); var cards = card == null ? run.PickPackCards(PackTheme.Magia) : Enumerable.Repeat(card, 5).Select(c => new OfferedCard(c, false)).ToList();
            var pack = new PackOpeningScene(game, cards, "Sobre", PackTheme.Magia, 3, picks > 1 ? ChromaKind.Golden : ChromaKind.None, CardBonus.ForRun(run), LuckReport.For(run), picks, () => cards); On(pack, run); pack.SkipAnimation(); Wait(0.1f); return pack;
        }

        /// <summary>User, 2026-12-26: «cuando doy doble clic en el tesoro, no me lo toma», «al abrir un sobre le doy doble clic a una carta y como que no me la deja tomar».</summary>
        [Test] public void ASecondTapTakesTheRelic()
        {
            var room = Chest("r_interest", "r_vial", "r_clover"); room.SkipIntro(); Wait(0.1f); Tap(room.CardRect(0)); Assert.That(room.Picked, Is.EqualTo(0)); Assert.That(room.State, Is.EqualTo(TreasureScene.Phase.Choosing), "the first is only marked: one tap does not take it");
            Tap(room.CardRect(2)); Assert.That(room.Picked, Is.EqualTo(2)); Assert.That(room.State, Is.EqualTo(TreasureScene.Phase.Choosing)); Tap(room.CardRect(2)); Assert.That(room.State, Is.EqualTo(TreasureScene.Phase.Taking)); Assert.That(room.ChosenRelic.Definition.Id, Is.EqualTo("r_clover"));
            room = Chest("r_vial"); room.SkipIntro(); Wait(0.1f); Tap(room.CardRect(0)); Assert.That(room.State, Is.EqualTo(TreasureScene.Phase.Choosing)); Tap(room.CardRect(0)); Assert.That(room.State, Is.EqualTo(TreasureScene.Phase.Taking));
            room = Chest("r_vial"); Assert.That(room.State, Is.EqualTo(TreasureScene.Phase.Intro)); Tap(room.CardRect(0)); Tap(room.CardRect(0)); Assert.That(room.State, Is.EqualTo(TreasureScene.Phase.Taking), "two taps while the chest opens: there is nothing to choose");
            room = Chest("r_vial", "r_clover"); Tap(room.CardRect(0)); Tap(room.CardRect(0)); Assert.That(room.State, Is.EqualTo(TreasureScene.Phase.Choosing), "with two the first tap only hurries the chest");
        }

        [Test] public void ASecondTapAddsTheCardOfThePack()
        {
            foreach (var y in new[] { 126f, 220f, 308f })     // its head, its middle, its foot (which is left behind when it lifts)
            {
                var pack = Pack(); Tap(480, y); Assert.That(pack.Selected, Is.EqualTo(1)); Assert.That(pack.ChosenCards, Is.Empty); Tap(800, y); Assert.That(pack.Selected, Is.EqualTo(3)); Assert.That(pack.ChosenCards, Is.Empty, "she changed her mind");
                Tap(800, y); Assert.That(pack.ChosenCards.Count, Is.EqualTo(1), "at " + y); Wait(1); Assert.That(man.Top, Is.Not.SameAs(pack), "one card and it closes"); Assert.That(man.Run.Deck.Count, Is.EqualTo(RunContent.StarterDeck(HeroKind.Mage).Count + 1));
            }
            var golden = Pack(2); Tap(480, 220); Tap(480, 220); Assert.That(golden.ChosenCards.Count, Is.EqualTo(1)); Assert.That(golden.Phase, Is.EqualTo("pick")); Tap(480, 220); Assert.That(golden.ChosenCards.Count, Is.EqualTo(1), "the same one is not taken twice"); Tap(800, 220); Tap(800, 220); Assert.That(golden.ChosenCards.Count, Is.EqualTo(2)); Assert.That(golden.Phase, Is.EqualTo("outro"));
        }

        [Test] public void TwoQuickTapsActEvenIfTheFingerSlips()
        {
            var pack = Pack(); fingers.Down(480, 220); Frame(); fingers.Move(500, 236); Frame(); fingers.Up(500, 236); Frame(); fingers.Down(545, 250); Frame(); fingers.Up(545, 250); Wait(0.05f); Assert.That(pack.ChosenCards.Count, Is.EqualTo(1), "between two cards, for the first"); Assert.That(pack.ChosenCard.Id, Is.EqualTo(man.Run.PickPackCards(PackTheme.Magia)[1].Card.Id));
            On(); var run = new RunState(HeroKind.Mage, 11, EnemyRoster.Expanded); Rich(run, 5000); run.EnterRoom(run.Map.AvailableNodes().First().Id); var shop = new ShopScene(game, run); man.StartRun(run); man.Push(shop); Wait(1); var at = ShopScene.CardRect(1);
            fingers.Down(at.CenterX, at.CenterY); fingers.Up(at.CenterX, at.CenterY); fingers.Down(at.CenterX + 9, at.CenterY - 6); fingers.Up(at.CenterX + 9, at.CenterY - 6); Wait(0.05f); Assert.That(shop.CardSold(1), Is.True, "with no frame between them");
        }

        /// <summary>«La ayuda del clic como que interfiere con las acciones a veces»: what is under an explanation is not what the finger wants.</summary>
        [Test] public void ATapOnTheExplanationOnlyClosesIt()
        {
            On(); var run = new RunState(HeroKind.Mage, 11, EnemyRoster.Expanded); Rich(run, 5000); run.EnterRoom(run.Map.AvailableNodes().First().Id); var shop = new ShopScene(game, run); man.StartRun(run); man.Push(shop); Wait(1); var gold = run.Gold;
            Tap(ShopScene.CardRect(1)); Wait(0.5f); var help = Tooltip.Boxes[0]; Assert.That(help.Intersects(ShopScene.PackRect(1)), Is.True, "over the packs"); var pack = ShopScene.PackRect(1); Tap((Math.Max(help.X, pack.X) + Math.Min(help.Right, pack.Right)) / 2, (Math.Max(help.Y, pack.Y) + Math.Min(help.Bottom, pack.Bottom)) / 2); Assert.That(Tooltip.Shown, Is.Null, "closed"); Assert.That(run.Gold, Is.EqualTo(gold)); Assert.That(shop.PackSold(1), Is.False);
            var s = Fight(new[] { "a_golpe_pesado" }, Foe("rata", 0)); var guard = s.State.Hand.First(c => c.Block > 0); var (x, y) = InHand(s, guard.Id); Tap(x, y); Assert.That(s.LookedCard, Is.SameAs(guard)); Wait(0.5f); help = Tooltip.Boxes[0]; var block = s.State.Block; Tap(help.CenterX, help.CenterY); Assert.That(s.State.Block, Is.EqualTo(block), "the hero under it is not touched"); Assert.That(Tooltip.Shown, Is.Null); Assert.That(s.LookedCard, Is.Null);
        }

        /// <summary>While she chooses, an explanation covers neither what it explains nor the others nor the buttons; what does not fit is read with the finger down.</summary>
        [Test] public void TheExplanationsLeaveTheChoicesInSight()
        {
            bool Over(RectF r) => Tooltip.Boxes.Any(b => b.Intersects(r.Inflate(-4, -4))); var tight = new List<string>(); var all = RunContent.Cards.ToList();
            foreach (var card in all)
            {
                var pack = Pack(card: card); fingers.Down(640, 220); Frame(); Frame(); Assert.That(Over(pack.CardRects[2]), Is.False, card.Name); if (pack.CardRects.Append(pack.SkipRect.Value).Append(pack.RerollRect.Value).Any(Over)) tight.Add(card.Name); fingers.Cancel();
            }
            Assert.That(tight.Count, Is.LessThan(all.Count / 50), string.Join(", ", tight)); tight.Clear();
            foreach (var relic in RunContent.Relics)
            {
                var room = Chest("r_interest", relic.Id, "r_clover"); room.SkipIntro(); var at = room.CardRect(1); fingers.Down(at.CenterX, at.CenterY); Frame(); Frame(); Assert.That(Over(at), Is.False, relic.Name); if (Over(room.CardRect(0)) || Over(room.CardRect(2)) || Over(room.TakeRect) || Over(room.SkipRect.Value)) tight.Add(relic.Name); fingers.Cancel();
            }
            Assert.That(tight.Count, Is.LessThan(12), string.Join(", ", tight));
            var rosa = RunContent.Cards.First(c => c.Name == "Rosa de los Vientos"); var held = Pack(card: rosa); fingers.Down(640, 220); Wait(0.2f); var few = Tooltip.Boxes.Sum(b => b.H * b.W); Wait(0.6f); Assert.That(Tooltip.Boxes.Sum(b => b.H * b.W), Is.GreaterThan(few), "the finger that stays reads everything"); fingers.Up(640, 220); Wait(0.1f); Assert.That(held.Selected, Is.EqualTo(-1), "and touches nothing"); Assert.That(Tooltip.Shown, Is.Null);
        }

        [Test] public void AListFollowsTheFingerAndGlides()
        {
            On(); var c = new CollectionScene(game); man.Push(c); Wait(0.3f); var top = c.View.TileRect(0).Y; Drag(640, 500, 640, 300, 6); fingers.Up(640, 300); Wait(0.05f); Assert.That(fingers.Gliding, Is.True); var moved = c.View.TileRect(0).Y; Wait(2); Assert.That(fingers.Gliding, Is.False);
            Assert.That(c.View.TileRect(0).Y, Is.LessThan(moved)); Assert.That(top - c.View.TileRect(0).Y, Is.GreaterThan(200)); Assert.That(c.Open, Is.EqualTo(-1), "sliding opens nothing"); Assert.That(Tooltip.Hush, Is.False);
            Tap(c.View.TileRect(c.View.Shown.Count > 20 ? Enumerable.Range(0, 60).First(i => c.View.TileRect(i).Y > 200) : 0)); Assert.That(c.Open, Is.GreaterThanOrEqualTo(0)); man.HandleEvent(new InputEvent(EventType.KeyDown, key: Key.Escape)); Assert.That(c.Open, Is.EqualTo(-1), "the back button of the phone");
            Tap(120, 116); Assert.That(man.TextBox, Is.Not.Null, "the keyboard opens"); man.Typed("veneno", false); Assert.That(c.View.Query, Is.EqualTo("veneno")); man.Typed("veneno", true); Assert.That(man.TextBox, Is.Null);
        }

        [Test] public void NoScreenNamesTheMouseNorTheKeys()
        {
            On(); var run = new RunState(HeroKind.Mage, 11, EnemyRoster.Expanded); Rich(run, 5000); run.EnterRoom(run.Map.AvailableNodes().First().Id); var tip = Tooltip.Enemy(game, Foe("rata", 0), 3, null); Assert.That(string.Join(" ", tip.Lines), Does.Not.Contain("lic derecho"));
            Assert.That(Tooltip.EnemyQuick(game, Foe("rata", 0), 3).Lines.Any(l => l.Contains("Mantén el dedo")), Is.True); Assert.That(new PileViewer(game, "x", run.Deck).HintText + new PileViewer(game, "x", run.Deck).FooterText, Does.Not.Contain("cursor").And.Not.Contain("clic")); Assert.That(PixelUi.KeycapWidth(art, "Enter"), Is.Zero);
        }

        /// <summary>From the menu to the second room, and then thousands of fingers anywhere: a run is played whole, and nothing breaks.</summary>
        [Test] public void ARunIsPlayedWithTheFingersOnly()
        {
            Tuning.Current.Invincible = true; Tuning.Current.ExtraDamage = 40; On(); Tap(Touchables.Buttons[0]);
            Assert.That(man.Top, Is.InstanceOf<CharacterSelectScene>()); Tap(650, 330); Tap(650, 330); Wait(0.2f); Assert.That(man.Top, Is.InstanceOf<MapScene>()); Assert.That(man.Run.Hero.Name, Is.EqualTo("El Mago"));
            var rooms = 0; var map = (MapScene)man.Top;
            for (var step = 0; step < 1500 && rooms < 3; step++)
            {
                switch (man.Top)
                {
                    case MapScene m: { if (m.HasOverlay) { Tap(4, 400); break; } var next = man.Run.Map.AvailableNodes().OrderBy(n => n.Kind == RoomKind.Combat ? 0 : 1).First(); var r = m.RoomRect(next.Id).Value; Tap(r); Assert.That(man.Top, Is.Not.SameAs(m), "one tap goes in"); rooms++; break; }
                    case CombatScene s:
                        {
                            if (s.HasOverlay) { Tap(640, 380); Tap(4, 4); Wait(0.2f); break; }
                            var i = s.State.Hand.ToList().FindIndex(c => s.State.CanPlay(s.State.Hand.ToList().IndexOf(c)) && s.State.PlayBlock(c) == ""); if (i < 0 || step % 9 == 8) { Tap(1170, 34); Wait(2); break; }
                            var card = s.State.Hand[i]; var at = Rects(s, "cardRects")[i]; var x = at.CenterX; Tap(x, 680); if (s.LookedCard != card) { Wait(0.4f); break; } var foe = Enumerable.Range(0, s.State.Enemies.Count).FirstOrDefault(k => s.State.Enemies[k].Alive);
                            if (game.Data.Card(card).Target == "ENEMY" && foe < Rects(s, "enemyRects").Count) Tap(Rects(s, "enemyRects")[foe]); else Tap(x, 680); Wait(0.6f); break;
                        }
                    case VictoryRewardScene _: { Wait(1); Tap(640, 360); Tap(640, 360); Wait(0.6f); if (man.Top is VictoryRewardScene) { Tap(556, 360); Tap(556, 360); Wait(0.6f); } if (man.Top is VictoryRewardScene) Tap(508, 616); Wait(0.6f); break; }
                    default: { if (!(man.Top is EventScene ev)) { man.Pop(); break; } Wait(1); var lay = ev.Layout(); var r = ev.Session.Completed ? lay.Continue : lay.Choices[lay.Choices.Count - 1].Rect; Tap(r); Tap(r); break; }
                }
            }
            Assert.That(rooms, Is.EqualTo(3), man.Top.GetType().Name); Assert.That(man.Run.Deck.Count, Is.GreaterThan(RunContent.StarterDeck(HeroKind.Mage).Count), "cards of the victories");
        }

        [Test] public void AnyFingerAnywhereBreaksNothing()
        {
            var rng = new Random(20261225); Tuning.Current.Invincible = true;
            for (var round = 0; round < 6; round++)
            {
                On(); var run = new RunState((HeroKind)(round % 3), 100 + round, EnemyRoster.Expanded); Rich(run, 3000); man.StartRun(run); float x = 640, y = 360; var down = false;
                for (var i = 0; i < 1400; i++)
                {
                    var what = rng.Next(12); if (!down && what < 5) { if (rng.Next(3) == 0 && Touchables.Buttons.Count > 0) { var r = Touchables.Buttons[rng.Next(Touchables.Buttons.Count)]; (x, y) = (r.CenterX, r.CenterY); } else if (rng.Next(3) > 0) { x = rng.Next(1280); y = rng.Next(720); } fingers.Down(x, y); down = true; }
                    else if (down && what < 5) { fingers.Up(x, y); down = false; } else if (down && what < 9) { x = Math.Max(0, Math.Min(1279, x + rng.Next(-90, 91))); y = Math.Max(0, Math.Min(719, y + rng.Next(-90, 91))); fingers.Move(x, y); } else if (down && what == 9 && rng.Next(8) == 0) { fingers.Cancel(); down = false; }
                    else if (what == 10 && rng.Next(20) == 0) man.HandleEvent(new InputEvent(EventType.KeyDown, key: Key.Escape)); for (var k = rng.Next(1, 5); k > 0; k--) Frame();
                    if (man.Run == null || man.QuitRequested) break;
                }
            }
        }

        // ------------------------------------------------------------------ what travels to the phone

        private static string Root() { var d = new DirectoryInfo(AppContext.BaseDirectory); while (d != null && !Directory.Exists(Path.Combine(d.FullName, "Assets", "Resources", "Game"))) d = d.Parent; return d?.FullName ?? Directory.GetCurrentDirectory(); }

        [Test] public void WhatTheGameDrawsIsNeverLeftBehind()
        {
            On(); var root = Root(); if (!Directory.Exists(Path.Combine(root, PhoneTextures.Root))) Assert.Ignore("no assets here: " + root); bool Exists(string p) => File.Exists(Path.Combine(root, p));
            var asked = new List<string>(); foreach (var id in new[] { "warrior", "mage", "rogue" }) new HeroSheets(id, art.ReadText("Heroes/" + id), key => { asked.Add(key); return art.Texture(key); });
            foreach (var id in Art.EnemySheetIds.Values) new EnemySheet(id, art.ReadText("Enemies/" + id + "_sheet"), key => { asked.Add(key); return art.Texture(key); });
            Assert.That(asked.Count, Is.GreaterThan(150)); foreach (var key in asked) Assert.That(PhoneTextures.For(PhoneTextures.Root + key + ".png", Exists), Is.EqualTo(PhoneTextures.Way.Compressed), key);
            Assert.That(PhoneTextures.For(PhoneTextures.Root + "Heroes/mage_192.png", Exists), Is.EqualTo(PhoneTextures.Way.Left)); Assert.That(PhoneTextures.For(PhoneTextures.Root + "Enemies/bat_halo.png", Exists), Is.EqualTo(PhoneTextures.Way.Left));
            Assert.That(PhoneTextures.For(PhoneTextures.Root + "Shop/merchant_halo_96.png", Exists), Is.EqualTo(PhoneTextures.Way.Left)); Assert.That(PhoneTextures.For(PhoneTextures.Root + "Ui/kit.png", Exists), Is.EqualTo(PhoneTextures.Way.Exact)); Assert.That(PhoneTextures.For(PhoneTextures.Root + "Cards/Anim/mg_combustion.png", Exists), Is.EqualTo(PhoneTextures.Way.Compressed));
        }

        [Test] public void APhoneKeepsFewEnemiesInItsMemory()
        {
            On(); foreach (var id in Art.EnemySheetIds.Values.Take(20)) art.EnemySheetById(id); var last = Art.EnemySheetIds.Values.Take(20).Last(); art.TrimEnemies(8); Assert.That(art.EnemiesLoaded, Is.LessThanOrEqualTo(8)); var kept = art.EnemySheetById(last); Assert.That(art.EnemySheetById(last), Is.SameAs(kept)); Assert.That(art.EnemySheetById(Art.EnemySheetIds.Values.First()).Texture, Is.Not.Null, "it comes back");
        }
    }
}
