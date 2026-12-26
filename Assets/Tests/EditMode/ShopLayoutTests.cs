using System;
using System.Collections.Generic;
using System.Linq;
using LastWish.Domain;
using LastWish.Presentation;
using NUnit.Framework;

namespace LastWish.Tests
{
    /// <summary>The two rooms that sell: the shop (loose cards and packs) and the relics in sight beside the machine. Everything fits its card (whole name, every word of the rule text), prices
    /// never leave their button, the boxes of the rooms never overlap, purchases charge once and animate (card to the deck, relic to the counter, pack rising before it opens), what is on sale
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
        private static RelicShowcase Showcase(RunState run, params RelicOffer[] relics) => new RelicShowcase(Game(), run, relics.Length == 0 ? null : relics);

        private static bool Inside(RectF inner, RectF outer) => inner.X >= outer.X - 0.01f && inner.Y >= outer.Y - 0.01f && inner.Right <= outer.Right + 0.01f && inner.Bottom <= outer.Bottom + 0.01f;
        /// <summary>The letters of a text without its spaces (rich text splits punctuation into runs of its own).</summary>
        private static string Words(string text) => new string((text ?? "").Where(c => !char.IsWhiteSpace(c)).ToArray());
        private static string Shown(OfferView v) => Words(string.Concat(v.Lines.SelectMany(l => l.Runs.Select(r => r.text))) + string.Concat(v.Plain));
        private static string Num(int n) => n.ToString("#,0", System.Globalization.CultureInfo.InvariantCulture).Replace(",", " ");
        private static void Click(Scene scene, IRect r) => scene.HandleEvent(new InputEvent(EventType.MouseDown, r.CenterX, r.CenterY, 1));

        // ------------------------------------------------------------------ the relics in sight beside the machine
        [Test] public void EveryRelicFitsItsCardInEveryChroma()
        {
            var run = Run(200);
            foreach (var def in RunContent.Relics)
                foreach (var chroma in new[] { ChromaKind.None, ChromaKind.Golden, ChromaKind.Diamond })
                {
                    var v = Showcase(run, new RelicOffer(def, chroma)).View(0); var label = def.Name + " " + chroma; var card = ((RectF)v.Rect).Inflate(-12, -12);
                    Assert.That(v.Title, Is.EqualTo(def.Name), label); Assert.That(Shown(v), Is.EqualTo(Words(def.Description)), label + ": every word"); Assert.That(v.Tags.Count, Is.EqualTo(chroma == ChromaKind.None ? 1 : 2), label);
                    Assert.That(Inside(v.Art, card) && Inside(v.Name, card) && Inside(v.Button, card), Is.True, label); Assert.That(v.Name.X, Is.GreaterThanOrEqualTo(v.Art.Right), label + ": name right of the art"); Assert.That(v.Name.Bottom, Is.LessThanOrEqualTo(v.Tags.Min(t => t.rect.Y)), label + ": name over the tags");
                    foreach (var t in v.Tags) { Assert.That(Inside(t.rect, card), Is.True, label + ": tag " + t.text); Assert.That(t.rect.Bottom, Is.LessThanOrEqualTo(v.Button.Y), label + ": tag over the price"); }
                    Assert.That(v.Text.Y, Is.GreaterThan(v.Button.Bottom), label + ": text under the price"); Assert.That(v.Lines.Count, Is.InRange(1, 3), label); Assert.That(v.Lines.All(l => l.Width <= v.Text.W), Is.True, label + ": lines inside the column");
                    Assert.That(v.Text.Y + (v.Lines.Count - 1) * OfferPanel.DescLine + 16, Is.LessThanOrEqualTo(v.Rect.Bottom - 6), label + ": text inside the card");
                }
        }

        [Test] public void TheRelicsStandBetweenTheMachineAndItsButtons()
        {
            for (var i = 0; i < RunState.ShowcaseRelics; i++)
            {
                var r = (RectF)RelicShowcase.RectOf(i); Assert.That(Inside(r, new RectF(0, 100, Canvas.Width, Canvas.Height - 100)), Is.True); Assert.That(r.X, Is.GreaterThanOrEqualTo(530), "right of the machine");
                foreach (var other in new[] { GachaScene.PullButton(PullKind.Normal), GachaScene.PullButton(PullKind.Stellar), GachaScene.OddsBox, GachaScene.ExitButton }) Assert.That(r.Intersects(other), Is.False);
                if (i > 0) Assert.That(r.Y, Is.GreaterThan(RelicShowcase.RectOf(i - 1).Bottom));
            }
        }

        [Test] public void BuyingARelicInSightChargesOnceAndFliesToTheCounter()
        {
            var run = Run(400); var game = Game(); var room = new GachaScene(game, run); var card = RelicShowcase.RectOf(1); var price = room.Showcase.Price; Assert.That(room.Showcase.Relics.Count, Is.EqualTo(RunState.ShowcaseRelics));
            Click(room, card); Assert.That(run.Gold, Is.EqualTo(400 - price)); Assert.That(run.OwnedRelics.Single().Definition.Id, Is.EqualTo(room.Showcase.Relics[1].Definition.Id)); Assert.That(room.Showcase.Sold(1), Is.True);
            Click(room, card); Assert.That(run.Gold, Is.EqualTo(400 - price), "a sold relic is not charged again"); Assert.That(run.OwnedRelics.Count, Is.EqualTo(1));
            for (var t = 0f; t < RelicShowcase.FlyT + 0.3f; t += 0.05f) { room.Update(0.05f); game.Canvas.BeginFrame(); room.Draw(game.Canvas); game.Canvas.EndFrame(); }
            Assert.That(room.Showcase.Flying, Is.EqualTo(-1)); typeof(RunState).GetProperty("Gold").SetValue(run, (Big)90); Click(room, RelicShowcase.RectOf(0)); Assert.That(room.Showcase.Sold(0), Is.False, "she cannot pay it");
            Assert.That(room.StartPull(PullKind.Normal), Is.True); Click(room, RelicShowcase.RectOf(0)); Assert.That(run.OwnedRelics.Count, Is.EqualTo(1), "while the machine turns nothing else is sold");
        }

        [Test] public void DiscountsShowTheOldPriceAndTheVoucherMakesOneRelicFree()
        {
            var run = Run(400); run.AcquireRelic("voucher"); run.AcquireRelic("member_card"); var relics = Showcase(run); var v = relics.View(0);
            Assert.That(v.Price, Is.Zero); Assert.That(relics.Panel.PriceLine(v.Price, v.BasePrice, run.Gold, v.Button.W - 20).label, Is.EqualTo("¡Gratis!"));
            Assert.That(relics.Buy(0), Is.Null); Assert.That(run.Gold, Is.EqualTo(400)); Assert.That(relics.View(1).Price, Is.GreaterThan((Big)RunState.RelicPrice / 2), "the voucher is spent, and it was the first purchase");
            var shop = Shop(run); var pack = shop.PackView(0); Assert.That(pack.Price, Is.LessThan(pack.BasePrice)); Assert.That(shop.Panel.PriceLine(pack.Price, pack.BasePrice, run.Gold, pack.Button.W - 20).was, Is.EqualTo(pack.BasePrice.ToString()));
            Assert.That(shop.CardView(0).Price, Is.LessThanOrEqualTo(shop.CardView(0).BasePrice / 2), "half, like the first thing of every shop");
        }

        // ------------------------------------------------------------------ the shop
        [Test] public void TheShopHasFiveCardsAndFivePacksAllDifferent()
        {
            var tailored = 0; var sorts = new HashSet<PackTheme>();
            for (var seed = 0; seed < 60; seed++) foreach (HeroKind hero in Enum.GetValues(typeof(HeroKind)))
            {
                var run = new RunState(hero, seed, EnemyRoster.Expanded); run.EnterRoom(run.Map.AvailableNodes().First().Id); var (cards, packs) = run.PickTraderStock(); var again = run.PickTraderStock();
                Assert.That(cards.Count, Is.EqualTo(RunState.ShopCards)); Assert.That(cards.Select(c => c.Id).Distinct().Count(), Is.EqualTo(cards.Count)); Assert.That(cards.Last().Rarity, Is.GreaterThanOrEqualTo(3), "one is Rara or better");
                Assert.That(cards.All(c => c.ClassId == "neutral" || c.ClassId == RunContent.ClassOf(hero)), Is.True); Assert.That(cards.All(c => run.Offers(c.Id)), Is.True);
                Assert.That(packs.Count, Is.EqualTo(RunState.ShopPacks)); Assert.That(packs.Select(p => p.Definition.Theme).Distinct().Count(), Is.EqualTo(packs.Count)); sorts.UnionWith(packs.Select(p => p.Definition.Theme));
                Assert.That(again.cards.Select(c => c.Id + c.Chroma), Is.EqualTo(cards.Select(c => c.Id + c.Chroma))); Assert.That(again.packs.Select(p => p.Definition.Id + p.Chroma + p.Strategy), Is.EqualTo(packs.Select(p => p.Definition.Id + p.Chroma + p.Strategy)));
                foreach (var pack in packs.Where(p => p.Definition.Theme == PackTheme.Medida))
                {
                    tailored++; Assert.That(StrategyContent.StrategyNames.ContainsKey(pack.Strategy), Is.True, pack.Strategy); var inside = run.PickPackCards(PackTheme.Medida, strategy: pack.Strategy).Where(c => !c.Lucky).ToList();
                    Assert.That(inside.Count, Is.EqualTo(RunState.PackSize)); Assert.That(inside.All(c => StrategyContent.StrategiesOf(c.Card).Contains(pack.Strategy)), Is.True, pack.Strategy);
                }
            }
            Assert.That(tailored, Is.GreaterThan(60)); Assert.That(sorts.Count, Is.EqualTo(RunContent.Packs.Count)); Assert.That(new RunState(HeroKind.Mage, 3).PickTraderStock().packs.All(p => (int)p.Definition.Theme < RunContent.OriginalPacks), Is.True, "the original roster keeps its packs");
        }

        [Test] public void EveryPackIsMadeOfWhatItSays()
        {
            for (var seed = 0; seed < 20; seed++) foreach (HeroKind hero in Enum.GetValues(typeof(HeroKind)))
            {
                var run = new RunState(hero, seed, EnemyRoster.Expanded); List<CardDefinition> Open(PackTheme theme) => run.PickPackCards(theme).Where(c => !c.Lucky).Select(c => c.Card).ToList();
                Assert.That(Open(PackTheme.Poderes).All(c => c.Kind == CardKind.Power), Is.True); Assert.That(Open(PackTheme.Heroe).All(c => c.ClassId == RunContent.ClassOf(hero)), Is.True); Assert.That(Open(PackTheme.Epico).All(c => c.Theme == "epico"), Is.True);
            }
            var poison = new RunState(HeroKind.Rogue, 4, EnemyRoster.Expanded); foreach (var id in new[] { "r_coctel", "r_pulso_venenoso", "m_tabla_de_multiplicar", "r_toxina_madura" }) poison.AddCard(RunContent.CardById(id));
            var offers = Enumerable.Range(0, 40).Select(k => { var r = new RunState(HeroKind.Rogue, k, EnemyRoster.Expanded); foreach (var c in poison.Deck.Skip(9)) { r.AddCard(c); r.AddCard(c); } return r.PickTraderStock().packs.FirstOrDefault(p => p.Definition.Theme == PackTheme.Medida); }).Where(p => p != null).ToList();
            Assert.That(offers, Is.Not.Empty); Assert.That(offers.All(p => p.Strategy == "veneno"), Is.True, "the strategy her deck holds the most cards of");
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
                        Assert.That(v.Art.W, Is.GreaterThan(0), label + ": it has its art"); Assert.That(Art().PackArt(PackArt.ThemeKey(def.Theme), chroma).Valid, Is.True, label);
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
            foreach (var room in new[] { shop.CardView(0).Button.W - 20, shop.PackView(0).Button.W - 20, Showcase(run).View(0).Button.W - 20 })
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
                var room = new GachaScene(game, run, 3, RunContent.Relics.Take(3).Select((d, k) => new RelicOffer(d, (ChromaKind)k)).ToList());
                for (var i = 0; i < 3; i++) { var r = RelicShowcase.RectOf(i); room.HandleEvent(new InputEvent(EventType.MouseMove, r.CenterX, r.CenterY)); Click(room, r); for (var k = 0; k < 6; k++) { room.Update(0.05f); game.Canvas.BeginFrame(); room.Draw(game.Canvas); game.Canvas.EndFrame(); } }
            }
        }

        [Test] public void TheStallArtFollowsTheStyleRules()
        {
            var awning = ShopStall.Awning(); var plank = ShopStall.Plank(); var cushion = ShopStall.Cushion();
            Assert.That(awning.Length, Is.EqualTo(ShopStall.AwningW * ShopStall.AwningH));
            Assert.That(plank.Length, Is.EqualTo(ShopStall.PlankW * ShopStall.PlankH));
            Assert.That(ShopStall.AwningW * 2, Is.EqualTo(ShopScene.StallW), "shown ×2 over the whole stall");
            // the rod is solid, the scallops leave gaps at the bottom between stripes, every pixel is opaque or empty
            for (var x = 0; x < ShopStall.AwningW; x++) Assert.That(awning[x].A, Is.EqualTo(255), "rod " + x);
            Assert.That(Enumerable.Range(0, ShopStall.AwningW).Count(x => awning[(ShopStall.AwningH - 1) * ShopStall.AwningW + x].A == 0), Is.GreaterThanOrEqualTo(ShopStall.AwningW / 3), "scallops");
            foreach (var px in awning.Concat(plank).Concat(cushion)) Assert.That(px.A == 0 || px.A == 255, Is.True);
            Assert.That(awning.Count(p => p.A == 255 && p.R == 7 && p.G == 5 && p.B == 12), Is.GreaterThan(ShopStall.AwningW), "one ink outline");
        }
    }
}
