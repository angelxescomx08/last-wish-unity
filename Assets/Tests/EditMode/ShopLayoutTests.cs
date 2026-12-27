using System;
using System.Collections.Generic;
using System.Linq;
using LastWish.Domain;
using LastWish.Presentation;
using NUnit.Framework;

namespace LastWish.Tests
{
    /// <summary>The shop: loose cards and packs. Everything fits its card (whole name, every word of the rule text), prices
    /// never leave their button, the boxes of the room never overlap, purchases charge once and animate (card to the deck, pack rising before it opens), what is on sale
    /// is what it says and every state draws (null renderer, real fonts).</summary>
    public sealed class ShopLayoutTests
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
        private static RunState Run(int gold, HeroKind hero = HeroKind.Rogue, int seed = 5) { var run = new RunState(hero, seed); SetGold(run, gold); return run; }
        private static ShopScene Shop(RunState run, IList<PackOffer> packs = null, IList<CardDefinition> cards = null) => new ShopScene(Game(), run, packs, cards);

        private static bool Inside(RectF inner, RectF outer) => inner.X >= outer.X - 0.01f && inner.Y >= outer.Y - 0.01f && inner.Right <= outer.Right + 0.01f && inner.Bottom <= outer.Bottom + 0.01f;
        private static string Num(int n) => n.ToString("#,0", System.Globalization.CultureInfo.InvariantCulture).Replace(",", " ");
        private static void Click(Scene scene, IRect r) => scene.HandleEvent(new InputEvent(EventType.MouseDown, r.CenterX, r.CenterY, 1));

        [Test] public void DiscountsShowTheOldPriceAndTheVoucherIsForTheMachine()
        {
            var run = Run(400); run.AcquireRelic("voucher"); run.AcquireRelic("member_card");
            var shop = Shop(run); var pack = shop.PackView(0); Assert.That(pack.Price, Is.LessThan(pack.BasePrice)); Assert.That(shop.Panel.PriceLine(pack.Price, pack.BasePrice, run.Gold, pack.Button.W - 20).was, Is.EqualTo(pack.BasePrice.ToString()));
            Assert.That(shop.CardView(0).Price, Is.LessThanOrEqualTo(shop.CardView(0).BasePrice / 2), "half, like the first thing of every shop");
        }

        // ------------------------------------------------------------------ the shop
        [Test] public void TheShopHasTenCardsAndTheHouseTenPacksAllDifferent()
        {
            var sorts = new HashSet<PackTheme>();
            for (var seed = 0; seed < 60; seed++) foreach (HeroKind hero in Enum.GetValues(typeof(HeroKind)))
            {
                var run = new RunState(hero, seed, EnemyRoster.Expanded); run.EnterRoom(run.Map.AvailableNodes().First().Id); var cards = run.PickCardStock(); var packs = run.PickPackStock();
                Assert.That(cards.Count, Is.EqualTo(RunState.StallCards)); Assert.That(cards.Select(c => c.Id).Distinct().Count(), Is.EqualTo(cards.Count)); Assert.That(cards[4].Rarity, Is.GreaterThanOrEqualTo(3), "one is Rara or better");
                Assert.That(cards.All(c => c.ClassId == "neutral" || c.ClassId == RunContent.ClassOf(hero)), Is.True); Assert.That(cards.All(c => run.Offers(c.Id)), Is.True);
                Assert.That(packs.Count, Is.EqualTo(RunState.RoadPacks + RunState.PlainPacks)); var roads = packs.Take(RunState.RoadPacks).ToList(); var plain = packs.Skip(RunState.RoadPacks).ToList();
                Assert.That(roads.All(p => p.Definition.Theme == PackTheme.Medida), Is.True); Assert.That(roads.Select(p => p.Strategy).Distinct().Count(), Is.EqualTo(RunState.RoadPacks), "five strategies to choose from"); Assert.That(plain.Any(p => p.Definition.Theme == PackTheme.Medida), Is.False);
                Assert.That(plain.Select(p => p.Definition.Theme).Distinct().Count(), Is.EqualTo(plain.Count)); sorts.UnionWith(packs.Select(p => p.Definition.Theme));
                Assert.That(run.PickCardStock().Select(c => c.Id + c.Chroma), Is.EqualTo(cards.Select(c => c.Id + c.Chroma)), "always the same in the same room"); Assert.That(run.PickPackStock().Select(p => p.Name + p.Chroma + p.Salt), Is.EqualTo(packs.Select(p => p.Name + p.Chroma + p.Salt)));
                foreach (var pack in roads)
                {
                    var inside = run.PickPackCards(PackTheme.Medida, strategy: pack.Strategy, salt: pack.Salt).Where(c => !c.Lucky).ToList();
                    Assert.That(inside.Count, Is.EqualTo(RunState.PackSize)); Assert.That(inside.All(c => StrategyContent.StrategiesOf(c.Card).Contains(pack.Strategy)), Is.True, pack.Strategy); Assert.That(inside.Any(c => c.Card.Rarity >= 3), Is.True, pack.Strategy + ": one is Rara or better");
                }
            }
            Assert.That(sorts.Count, Is.EqualTo(RunContent.Packs.Count)); var old = new RunState(HeroKind.Mage, 3).PickTraderStock(); Assert.That(old.cards.Count, Is.EqualTo(RunState.ShopCards)); Assert.That(old.packs.All(p => (int)p.Definition.Theme < RunContent.OriginalPacks), Is.True, "the original roster has the original packs");
        }

        [Test] public void EveryPackIsMadeOfWhatItSays()
        {
            for (var seed = 0; seed < 20; seed++) foreach (HeroKind hero in Enum.GetValues(typeof(HeroKind)))
            {
                var run = new RunState(hero, seed, EnemyRoster.Expanded); List<CardDefinition> Open(PackTheme theme) => run.PickPackCards(theme).Where(c => !c.Lucky).Select(c => c.Card).ToList();
                Assert.That(Open(PackTheme.Poderes).All(c => c.Kind == CardKind.Power), Is.True); Assert.That(Open(PackTheme.Heroe).All(c => c.ClassId == RunContent.ClassOf(hero)), Is.True); Assert.That(Open(PackTheme.Epico).All(c => c.Theme == "epico"), Is.True);
            }
            var poison = new RunState(HeroKind.Rogue, 4, EnemyRoster.Expanded); foreach (var id in new[] { "r_coctel", "r_pulso_venenoso", "m_tabla_de_multiplicar", "r_toxina_madura" }) { poison.AddCard(RunContent.CardById(id)); poison.AddCard(RunContent.CardById(id)); }
            for (var k = 0; k < 30; k++) { var pulls = poison.PickPackStock(k).Take(RunState.RoadPacks).Select(p => poison.DeckPull(p.Strategy)).ToList(); Assert.That(pulls, Is.Ordered.Descending, "what goes best with her deck is the first on the shelf"); }
        }

        [Test] public void EveryPackFitsAndSaysHowManyCardsYouKeep()
        {
            foreach (var bag in new[] { false, true })
            {
                var run = Run(200);
                if (bag) run.AcquireRelic("bottomless_bag");
                foreach (var def in RunContent.Packs) foreach (var strategy in def.Theme == PackTheme.Medida ? StrategyContent.StrategyNames.Keys.ToArray() : new[] { "" })
                    foreach (var chroma in new[] { ChromaKind.None, ChromaKind.Golden, ChromaKind.Diamond })
                    {
                        var shop = Shop(run, new[] { new PackOffer(def, chroma, strategy), new PackOffer(def, chroma, strategy) }); var v = shop.PackView(1); var label = def.Name + " " + strategy + " " + chroma + (bag ? " + bolsa" : ""); var slot = (RectF)v.Rect;
                        Assert.That(v.Art.W, Is.GreaterThan(0), label + ": it has its art"); Assert.That(Art().PackArt(def.Theme == PackTheme.Medida ? "medida_" + strategy : PackArt.ThemeKey(def.Theme), chroma).Valid, Is.True, label);
                        Assert.That(Inside(v.Art, slot) && Inside(v.Name, slot) && Inside(v.Button, slot) && Inside(v.Tags.Single().rect, slot), Is.True, label); Assert.That(v.Name.Bottom, Is.LessThanOrEqualTo(v.Button.Y + 1), label); Assert.That(v.Tags[0].rect.Bottom, Is.LessThanOrEqualTo(v.Name.Y), label);
                        StringAssert.StartsWith("Abre " + RunState.PackSize, v.Plain[0], label); StringAssert.EndsWith("te quedas con " + run.PackPicks(chroma) + ".", v.Plain[0], label); Assert.That(v.BasePrice, Is.EqualTo(def.Cost), label);
                    }
            }
            Art Art() => art;
        }

        [Test] public void ACardCostsByItsStarsAndItsChroma()
        {
            var plain = Enumerable.Range(1, 5).Select(s => RunState.CardPrice(RunContent.Cards.First(c => c.Rarity == s && c.Chroma == ChromaKind.None))).ToList(); Assert.That(plain, Is.Ordered.And.Unique);
            var any = RunContent.Cards.First(c => c.Rarity == 2); Assert.That(RunState.CardPrice(any.WithChroma(ChromaKind.Golden)), Is.EqualTo(2 * RunState.CardPrice(any))); Assert.That(RunState.CardPrice(any.WithChroma(ChromaKind.Diamond)), Is.EqualTo(3 * RunState.CardPrice(any)));
        }

        [Test] public void TheRoomBoxesNeverOverlapAndStayOnScreen()
        {
            var boxes = new List<(string name, RectF rect)> { ("deck", ShopScene.DeckCounter), ("pause", PauseMenu.PauseButton), ("exit", ShopScene.ExitButton) };
            for (var i = 0; i < 5; i++) { boxes.Add(("card " + i, ShopScene.CardRect(i))); boxes.Add(("pack " + i, ShopScene.PackRect(i))); }
            foreach (var (name, r) in boxes) Assert.That(Inside(r, new RectF(0, 0, Canvas.Width, Canvas.Height)), Is.True, name);
            for (var i = 0; i < boxes.Count; i++)
                for (var j = i + 1; j < boxes.Count; j++)
                    Assert.That(boxes[i].rect.Intersects(boxes[j].rect), Is.False, boxes[i].name + " / " + boxes[j].name);
            // everything stands on its shelf, the awning is above the first row and the shelves are inside the stall
            Assert.That(ShopScene.AwningY + ShopStall.AwningH * 2, Is.LessThanOrEqualTo(ShopScene.CardRowY), "awning over the cards");
            Assert.That(ShopScene.AwningY, Is.GreaterThanOrEqualTo(96), "awning under the title band");
            Assert.That(ShopScene.ShelfY(ShopScene.CardRect(0)) + ShopStall.PlankH * 2, Is.LessThanOrEqualTo(ShopScene.PackRowY), "first shelf over the packs");
            Assert.That(ShopScene.ShelfY(ShopScene.PackRect(0)) + ShopStall.PlankH * 2, Is.LessThanOrEqualTo(ShopScene.ExitButton.Y), "second shelf over the exit");
            Assert.That(ShopScene.CardRect(0).X, Is.GreaterThan(ShopScene.StallX)); Assert.That(ShopScene.CardRect(4).Right, Is.LessThan(ShopScene.StallX + ShopScene.StallW));
            var v = Shop(Run(100)).CardView(0); Assert.That(Inside(v.Art, v.Rect) && Inside(v.Button, v.Rect), Is.True); Assert.That(v.Art.Bottom, Is.LessThanOrEqualTo(v.Button.Y));
        }

        [TestCase(0, 0, 0)] [TestCase(150, 150, 0)] [TestCase(75, 150, 0)] [TestCase(150, 150, 149)] [TestCase(150, 150, 150)]
        [TestCase(9999, 9999, 0)] [TestCase(123456, 150, 7)] [TestCase(1000000000, 1000000000, 0)] [TestCase(int.MaxValue, int.MaxValue, 0)]
        public void PricesNeverLeaveTheirButton(int price, int basePrice, int gold)
        {
            var run = Run(gold); var shop = Shop(run);
            foreach (var room in new[] { shop.CardView(0).Button.W - 20, shop.PackView(0).Button.W - 20 })
            {
                var (label, size, shortBy, was, width) = shop.Panel.PriceLine(price, basePrice, gold, room);
                Assert.That(width, Is.LessThanOrEqualTo(room));
                if (price == 0) Assert.That(label, Is.EqualTo("¡Gratis!"));
                if (price > 0 && price <= 9999) StringAssert.StartsWith(Num(price), label);
                if (gold < price && price <= 999) Assert.That(shortBy, Is.EqualTo("faltan " + Num(price - gold)));
                if (price < basePrice && basePrice <= 999 && gold >= price) Assert.That(was, Is.EqualTo(Num(basePrice)), "the old price struck through");
                if (price >= basePrice) Assert.That(was, Is.Null);
            }
        }

        [Test] public void BuyingACardChargesOnceAndPutsItInTheDeck()
        {
            var run = Run(400); var shop = Shop(run); var game = Game(); var price = shop.CardPrice(1); var before = run.Deck.Count; var card = shop.Cards[1];
            Click(shop, ShopScene.CardRect(1)); Assert.That(run.Gold, Is.EqualTo(400 - price)); Assert.That(run.Deck.Count, Is.EqualTo(before + 1)); Assert.That(run.Deck.Last().Id, Is.EqualTo(card.Id)); Assert.That(run.Deck.Last().Chroma, Is.EqualTo(card.Chroma)); Assert.That(shop.CardSold(1), Is.True);
            Click(shop, ShopScene.CardRect(1)); Assert.That(run.Gold, Is.EqualTo(400 - price), "a sold card is not charged again"); Assert.That(run.Deck.Count, Is.EqualTo(before + 1));
            for (var t = 0f; t < ShopScene.FlyT + 0.2f; t += 0.05f) { shop.Update(0.05f); game.Canvas.BeginFrame(); shop.Draw(game.Canvas); game.Canvas.EndFrame(); }
            Assert.That(shop.CardView(1).Sold, Is.True);
        }

        [Test] public void APackRisesBeforeItOpensAndTheShopWaitsMeanwhile()
        {
            var run = Run(400); var shop = Shop(run); var price = shop.PackPrice(0);
            Click(shop, ShopScene.PackRect(0));
            Assert.That(run.Gold, Is.EqualTo(400 - price));
            Assert.That(shop.PackSold(0), Is.True);
            Assert.That(shop.SelectedPack, Is.Null, "the pack rises first");
            Assert.That(shop.Busy, Is.True);
            Click(shop, ShopScene.PackRect(1)); Click(shop, ShopScene.CardRect(1)); Click(shop, ShopScene.ExitButton);
            Assert.That(shop.PackSold(1) || shop.CardSold(1), Is.False, "no second purchase while the first pack rises");
            Assert.That(shop.Cleared, Is.False);
            for (var t = 0f; t < ShopScene.PackRiseT + 0.1f; t += 0.05f) shop.Update(0.05f);
            Assert.That(shop.SelectedPack, Is.SameAs(shop.Packs[0]));
            Assert.That(shop.Busy, Is.False);
        }

        [Test] public void TheSceneManagerOpensTheBoughtPack()
        {
            foreach (var theme in new[] { PackTheme.Magia, PackTheme.Medida })
            {
                var game = Game(); var run = new RunState(HeroKind.Rogue, 5, EnemyRoster.Expanded); SetGold(run, 400);
                var manager = new SceneManager(game, new MainMenuScene(game)); manager.StartRun(run);
                var shop = new ShopScene(game, run, new[] { new PackOffer(RunContent.Pack(theme), ChromaKind.None, "veneno") }, null); manager.Push(shop);
                manager.HandleEvent(new InputEvent(EventType.MouseDown, ShopScene.PackRect(0).CenterX, ShopScene.PackRect(0).CenterY, 1));
                manager.Update(0.05f);
                Assert.That(manager.Top, Is.SameAs(shop));
                for (var t = 0f; t < ShopScene.PackRiseT + 0.2f; t += 0.05f) manager.Update(0.05f);
                Assert.That(manager.Top, Is.InstanceOf<PackOpeningScene>()); var open = (PackOpeningScene)manager.Top; open.SkipAnimation(); open.Choose(0); for (var t = 0f; t < 1f; t += 0.05f) manager.Update(0.05f);
                Assert.That(manager.Top, Is.SameAs(shop)); if (theme == PackTheme.Medida) Assert.That(StrategyContent.StrategiesOf(run.Deck.Last()), Has.Member("veneno"));
            }
        }

        [Test] public void WithoutGoldNothingIsBoughtAndTheShortfallShows()
        {
            var run = Run(10); var shop = Shop(run); var before = run.Deck.Count;
            Click(shop, ShopScene.CardRect(0)); Click(shop, ShopScene.PackRect(0));
            Assert.That(run.Gold, Is.EqualTo(10));
            Assert.That(run.Deck.Count, Is.EqualTo(before));
            Assert.That(shop.CardSold(0) || shop.PackSold(0), Is.False);
            var v = shop.PackView(0); Assert.That(v.Affordable, Is.False);
            Assert.That(shop.Panel.PriceLine(v.Price, v.BasePrice, run.Gold, v.Button.W - 20).shortBy, Is.EqualTo("faltan " + (v.Price - 10)));
        }

        [Test] public void EveryStateDrawsWithHoverGoldenOffersAndFlights()
        {
            var game = Game();
            foreach (var (gold, seed, hero) in new[] { (0, 1, HeroKind.Warrior), (99999, 2, HeroKind.Mage), (300, 3, HeroKind.Rogue) })
            {
                var run = new RunState(hero, seed, EnemyRoster.Expanded); SetGold(run, gold);
                var golden = RunContent.Cards.Take(5).Select((d, k) => d.WithChroma((ChromaKind)(k % 3))).ToList();
                var packs = RunContent.Packs.Skip(2).Select((p, k) => new PackOffer(p, (ChromaKind)(k % 3), "multi")).ToList();
                foreach (var shop in new[] { Shop(run), Shop(run, packs, golden) })
                {
                    void Frames(int n) { for (var k = 0; k < n; k++) { shop.Update(0.05f); game.Canvas.BeginFrame(); shop.Draw(game.Canvas); game.Canvas.EndFrame(); } }
                    for (var i = 0; i < 5; i++)
                        foreach (var r in new[] { ShopScene.CardRect(i), ShopScene.PackRect(i) })
                        { shop.HandleEvent(new InputEvent(EventType.MouseMove, r.CenterX, r.CenterY)); Frames(2); }
                    shop.HandleEvent(new InputEvent(EventType.MouseMove, ShopScene.ExitButton.CenterX, ShopScene.ExitButton.CenterY)); Frames(2);
                    for (var i = 0; i < 5; i++) { Click(shop, ShopScene.CardRect(i)); Frames(4); Click(shop, ShopScene.PackRect(i)); Frames(14); shop.SelectedPack = null; }
                    Frames(20);
                }
            }
        }

        [Test] public void TheStallArtFollowsTheStyleRules()
        {
            var awning = ShopStall.Awning(); var plank = ShopStall.Plank();
            Assert.That(awning.Length, Is.EqualTo(ShopStall.AwningW * ShopStall.AwningH));
            Assert.That(plank.Length, Is.EqualTo(ShopStall.PlankW * ShopStall.PlankH));
            Assert.That(ShopStall.AwningW * 2, Is.EqualTo(ShopScene.StallW), "shown ×2 over the whole stall");
            // the rod is solid, the scallops leave gaps at the bottom between stripes, every pixel is opaque or empty
            for (var x = 0; x < ShopStall.AwningW; x++) Assert.That(awning[x].A, Is.EqualTo(255), "rod " + x);
            Assert.That(Enumerable.Range(0, ShopStall.AwningW).Count(x => awning[(ShopStall.AwningH - 1) * ShopStall.AwningW + x].A == 0), Is.GreaterThanOrEqualTo(ShopStall.AwningW / 3), "scallops");
            foreach (var px in awning.Concat(plank)) Assert.That(px.A == 0 || px.A == 255, Is.True);
            Assert.That(awning.Count(p => p.A == 255 && p.R == 7 && p.G == 5 && p.B == 12), Is.GreaterThan(ShopStall.AwningW), "one ink outline");
        }
    }
}
