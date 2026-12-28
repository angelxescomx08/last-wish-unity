using System;
using System.Collections.Generic;
using System.Linq;
using LastWish.Domain;
using LastWish.Presentation;
using NUnit.Framework;

namespace LastWish.Tests
{
    /// <summary>
    /// The roads (2026-12-27): strategies with their own packs, machines that lean to a theme, a shop of cards apart from the house of packs, both with everything on sale to change for a price that climbs, and the gold
    /// for it. The rules and the screens (null renderer, real fonts and assets).
    /// </summary>
    public sealed class RoadsTests
    {
        private static GameContext game;
        private static GameContext Game()
        {
            if (game != null) return game;
            var render = new NullRender(); var art = new Art(render, new FileAssets()); art.LoadCore();
            return game = new GameContext(new Canvas(render), art, new SoundPlayer(new SilentAudio(), .7f, 0f), new Preferences(), null) { Data = new GameData(new FileAssets()) };
        }
        [SetUp] public void ResetTuning() => Tuning.Reset();
        [TearDown] public void RestoreTuning() { Tuning.Reset(); Device.Touch = Device.Small = false; }

        private static readonly HeroKind[] Heroes = { HeroKind.Warrior, HeroKind.Mage, HeroKind.Rogue };
        private static RunState New(HeroKind hero = HeroKind.Rogue, int seed = 5, int gold = 5000, params string[] cards)
        { var run = new RunState(hero, seed, EnemyRoster.Expanded); foreach (var id in cards) run.AddCard(RunContent.CardById(id)); typeof(RunState).GetProperty("Gold").SetValue(run, (Big)gold); return run; }
        private static readonly string[] Poison = { "r_coctel", "r_pulso_venenoso", "r_toxina_madura", "m_tabla_de_multiplicar" };
        private static void Draw(Scene s, int n = 1) { var c = Game().Canvas; for (var i = 0; i < n; i++) { s.Update(1f / 60f); c.BeginFrame(); s.Draw(c); c.EndFrame(); } }
        private static void Click(Scene s, IRect r) => s.HandleEvent(new InputEvent(EventType.MouseDown, r.CenterX, r.CenterY, 1));
        private static void Point(Scene s, IRect r) => s.HandleEvent(new InputEvent(EventType.MouseMove, r.CenterX, r.CenterY));
        private static bool Inside(RectF a, RectF b) => a.X >= b.X - .01f && a.Y >= b.Y - .01f && a.Right <= b.Right + .01f && a.Bottom <= b.Bottom + .01f;

        // ------------------------------------------------------------------ the roads
        [Test] public void EveryRoadHasItsNameItsWordsItsPictureAndItsColour()
        {
            var g = Game(); var all = StrategyContent.StrategyNames.Keys.Concat(StrategyPaths.Relics.Keys).Distinct().ToList(); var names = all.Select(StrategyPaths.NameOf).ToList();
            Assert.That(names.All(n => n.Length > 0), Is.True); Assert.That(names.Distinct().Count(), Is.EqualTo(names.Count), "two roads never have the same name");
            foreach (var road in all)
            {
                var hint = StrategyPaths.HintOf(road); Assert.That(hint, Does.EndWith("."), road); Assert.That(hint.Length, Is.InRange(20, 76), road); var face = RunContent.RelicByTag(StrategyPaths.FaceOf(road)); Assert.That(face, Is.Not.Null, road); Assert.That(g.Art.Relic(face.Name, ChromaKind.None).Valid, Is.True, road);
                Assert.That(TextFit.WrapLimited(g.Fonts.Get(13), hint, GachaScene.RoadPanel.W - 36, 2), Is.EqualTo(TextFit.WrapLimited(g.Fonts.Get(13), hint, GachaScene.RoadPanel.W - 36, 9)), road + ": read whole on the machine");
            }
            foreach (var road in StrategyPaths.Relics) foreach (var tag in road.Value) Assert.That(RunContent.RelicByTag(tag), Is.Not.Null, road.Key + ": " + tag);
            Assert.That(StrategyContent.StrategyNames.Keys.Select(Roads.Color).Distinct().Count(), Is.EqualTo(StrategyContent.StrategyNames.Count), "each strategy has a colour of its own");
        }
        [Test] public void EveryHeroHasManyRoadsAndAlmostEveryCardIsInOne()
        {
            foreach (var hero in Heroes)
            {
                var run = New(hero); var pool = RunContent.ForHero(hero).ToList(); var roads = run.CardRoads(); Assert.That(roads.Count, Is.GreaterThanOrEqualTo(15), hero.ToString());
                foreach (var road in roads) Assert.That(pool.Count(c => StrategyContent.StrategiesOf(c).Contains(road)), Is.GreaterThanOrEqualTo(StrategyPaths.LeastCards), hero + ": " + road);
                Assert.That(pool.Count(c => !StrategyContent.StrategiesOf(c).Any(StrategyContent.StrategyNames.ContainsKey)), Is.LessThan(pool.Count / 8), hero + ": only the plainest cards are of none");
            }
            var known = RunContent.Relics.Count(r => !EventContent.IsRelic(r.Tag) && StrategyPaths.RoadsOf(r.Tag).Count > 0); Assert.That(known, Is.GreaterThan((RunContent.Relics.Count - EventContent.Relics.Count) * 9 / 10));
        }

        // ------------------------------------------------------------------ what is on sale
        [Test] public void TheShopKnowsWhatGoesWithHerDeck()
        {
            for (var seed = 0; seed < 40; seed++)
            {
                var run = New(HeroKind.Rogue, seed, 5000, Poison); var mine = StrategyContent.StrategiesIn(run.Deck).Take(3).ToList(); Assert.That(mine, Does.Contain("veneno"));
                Assert.That(run.PickCardStock().Count(c => run.RoadInCommon(c) != ""), Is.GreaterThanOrEqualTo(2));
            }
            var none = New(HeroKind.Mage, 3); Assert.That(none.PickCardStock().Count, Is.EqualTo(RunState.StallCards)); Assert.That(none.RoadInCommon(RunContent.CardById("mg_ola")), Is.EqualTo(""), "her first deck is of no strategy");
        }
        /// <summary>«Un poquito más probable […] sobre todo si tienes cartas potentes con esa estrategia o si es como que se está armando tu mazo en torno de eso […] que se note, pero que no sea como asegurado» (user, 2026-12-27).</summary>
        [Test] public void ThePacksLeanToWhatHerDeckIsBuiltAroundButNeverPromiseIt()
        {
            const int n = 500; double Share(Func<RunState, IEnumerable<string>> on, params string[] cards) => Enumerable.Range(0, n).Count(seed => on(New(HeroKind.Rogue, seed, 5000, cards)).Contains("veneno")) / (double)n;
            IEnumerable<string> Packs(RunState r) => r.PickPackStock().Select(p => p.Strategy); IEnumerable<string> Machines(RunState r) => r.PullRoads(); var built = Poison.Concat(new[] { "r_contagio", "r_nido_de_viboras", "r_plaga_eterna" }).ToArray();
            double none = Share(Packs), some = Share(Packs, "m_veneno", "r_hoja_envenenada", "r_contagio"), strong = Share(Packs, "m_veneno", "r_hoja_envenenada", "r_contagio", "r_plaga_eterna"), all = Share(Packs, built);
            Assert.That(none, Is.InRange(.15, .33)); Assert.That(some, Is.InRange(none + .12, .65)); Assert.That(strong, Is.GreaterThan(some + .04), "a powerful one pulls more"); Assert.That(all, Is.InRange(.6, .85), "it shows, but it is not certain");
            double cold = Share(Machines), warm = Share(Machines, built); Assert.That(cold, Is.LessThan(.18)); Assert.That(warm, Is.InRange(.45, .8));
            Assert.That(RunState.PackWeight(0), Is.EqualTo(1)); Assert.That(RunState.PackWeight(1000), Is.LessThanOrEqualTo(6)); var run = New(HeroKind.Rogue, 1, 0, "m_veneno"); var plain = run.DeckPull("veneno"); var golden = New(HeroKind.Rogue, 1); golden.AddCard(RunContent.CardById("m_veneno").WithChroma(ChromaKind.Golden)); Assert.That(golden.DeckPull("veneno"), Is.GreaterThan(plain * 1.9));
        }
        [Test] public void ChangingEverythingCostsMoreEachTimeAndBringsOtherThings()
        {
            foreach (var kind in new[] { ShopKind.Cards, ShopKind.Packs })
            {
                var run = New(HeroKind.Rogue, 8, 5000, Poison); var shop = new ShopScene(Game(), run, kind); Draw(shop, 3); var seen = new HashSet<string>(); var paid = 0; string What() => string.Join("|", kind == ShopKind.Cards ? shop.Cards.Select(c => c.Id) : shop.Packs.Select(p => p.Name + p.Salt)); seen.Add(What());
                Click(shop, kind == ShopKind.Cards ? ShopScene.CardRect(0) : ShopScene.PackRect(9, kind)); Draw(shop, 60); shop.SelectedPack = null; var gold = run.Gold; Assert.That(kind == ShopKind.Cards ? shop.CardSold(0) : shop.PackSold(9), Is.True);
                for (var k = 0; k < 4; k++)
                {
                    var price = RunState.RerollBase + RunState.RerollStep * k; Assert.That(shop.RerollPrice, Is.EqualTo((Big)price)); if (k % 2 == 0) Click(shop, ShopScene.RerollButton); else shop.HandleEvent(new InputEvent(EventType.KeyDown, key: Key.R));
                    paid += price; Assert.That(run.Gold, Is.EqualTo(gold - paid)); Assert.That(shop.Rerolls, Is.EqualTo(k + 1)); Assert.That(seen.Add(What()), Is.True, "other things"); Assert.That(shop.CardSold(0) || shop.PackSold(9), Is.False, "and nothing sold among them"); Draw(shop, 30);
                }
                Assert.That(new ShopScene(Game(), run, kind).RerollPrice, Is.EqualTo((Big)RunState.RerollBase), "the next visit begins again");
                var poor = New(HeroKind.Rogue, 8, 19); var closed = new ShopScene(Game(), poor, kind); var before = kind == ShopKind.Cards ? closed.Cards[0].Id : closed.Packs[0].Name; Assert.That(closed.Reroll(), Is.False); Assert.That(poor.Gold, Is.EqualTo((Big)19)); Assert.That(kind == ShopKind.Cards ? closed.Cards[0].Id : closed.Packs[0].Name, Is.EqualTo(before)); Draw(closed, 3);
            }
            Assert.That(new ShopScene(Game(), new RunState(HeroKind.Mage, 2)).CanReroll, Is.False, "the original roster's shop is as it was");
        }
        [Test] public void TwoPacksOfTheSameStrategyAreNotTheSamePack()
        {
            var run = New(HeroKind.Mage, 12, 5000, "mg_picahielo", "mg_estalactita", "mg_ventisca_eterna"); var opened = new HashSet<string>(); for (var k = 0; k < 8; k++) { var pack = run.PickPackStock(k)[0]; opened.Add(string.Join("|", run.PickPackCards(PackTheme.Medida, strategy: "elementos", salt: pack.Salt).Select(c => c.Card.Id))); }
            Assert.That(opened.Count, Is.GreaterThan(6));
        }

        // ------------------------------------------------------------------ the machine
        [Test] public void TheMachineHasACheapPullAndThreeThemes()
        {
            foreach (var hero in Heroes) for (var seed = 0; seed < 25; seed++)
            { var run = New(hero, seed); var roads = run.PullRoads(); Assert.That(roads.Count, Is.EqualTo(RunState.RoadPulls)); Assert.That(roads.Distinct().Count(), Is.EqualTo(roads.Count)); Assert.That(run.PullRoads(), Is.EqualTo(roads)); foreach (var road in roads) Assert.That(run.RelicPool().Count(r => StrategyPaths.Relics[road].Contains(r.Tag)), Is.GreaterThanOrEqualTo(StrategyPaths.LeastRelics)); }
            var cats = Enumerable.Range(0, 200).Count(seed => { var run = New(HeroKind.Rogue, seed); run.AcquireRelic("cat_tail"); run.AcquireRelic("cat_paw"); return run.PullRoads().Contains("family:cat"); }); Assert.That(cats, Is.InRange(80, 185), "a family one piece short calls loudly");
            var fresh = New(HeroKind.Warrior); Assert.That((fresh.GachaPrice(PullKind.Normal), fresh.GachaPrice(PullKind.Themed), fresh.GachaPrice(PullKind.Stellar)), Is.EqualTo(((Big)60, (Big)90, (Big)190)), "the general one is the cheapest"); fresh.Pull(PullKind.Normal); Assert.That(fresh.GachaPrice(PullKind.Normal), Is.EqualTo((Big)80));
            var old = new RunState(HeroKind.Warrior, 5); Assert.That(old.PullRoads(), Is.Empty); Assert.That(old.GachaPrice(PullKind.Normal), Is.EqualTo(RunState.PullPrice(PullKind.Normal, 0)));
        }
        [Test] public void ThreeOfEveryFourThemedPullsAreOfTheTheme()
        {
            var tags = StrategyPaths.Relics["veneno"]; int hers = 0, plain = 0; const int n = 1200;
            for (var seed = 0; seed < n; seed++) { if (tags.Contains(New(HeroKind.Rogue, seed).Pull(PullKind.Themed, "veneno").Relic.Definition.Tag)) hers++; if (tags.Contains(New(HeroKind.Rogue, seed).Pull(PullKind.Normal).Relic.Definition.Tag)) plain++; }
            Assert.That(hers / (double)n, Is.InRange(0.71, 0.82)); Assert.That(plain / (double)n, Is.LessThan(0.08));
        }
        [Test] public void EnemiesPayForAllThat()
        {
            var foes = new[] { EnemyCatalog.Create("rata", 1, "a"), EnemyCatalog.Create("sapo", 1, "b") }; Big life = 0; foreach (var e in foes) life += e.MaxHp / RunState.LifePerGold;
            Assert.That(New().CombatGold(foes), Is.EqualTo(2 * RunState.ExpandedGoldPerEnemy + life)); Assert.That(new RunState(HeroKind.Rogue, 5).CombatGold(foes), Is.EqualTo(2 * RunState.GoldPerEnemy + life));
        }

        // ------------------------------------------------------------------ the screens
        [Test] public void EverythingFitsInBothStalls()
        {
            foreach (var kind in new[] { ShopKind.Cards, ShopKind.Packs }) foreach (var hero in Heroes) foreach (var touch in new[] { false, true })
            {
                Device.Touch = Device.Small = touch; var run = New(hero, 21, touch ? 5000 : 70, hero == HeroKind.Rogue ? Poison : new string[0]); var shop = new ShopScene(Game(), run, kind); Draw(shop, 2); var boxes = new List<(string name, RectF rect)> { ("deck", ShopScene.DeckCounter), ("exit", ShopScene.ExitButton), ("reroll", ShopScene.RerollButton) };
                for (var i = 0; i < 10; i++)
                {
                    var v = kind == ShopKind.Cards ? shop.CardView(i) : shop.PackView(i); boxes.Add((v.Title, v.Rect)); Assert.That(Inside(v.Art, v.Rect) && Inside(v.Button, v.Rect), Is.True, v.Title); Assert.That(v.Art.W, Is.GreaterThan(0), v.Title);
                    if (kind == ShopKind.Packs) { Assert.That(Inside(v.Name, v.Rect) && Inside(v.Tags[0].rect, v.Rect), Is.True, v.Title); Assert.That(v.Tags[0].rect.Bottom, Is.LessThanOrEqualTo(v.Name.Y + 1)); }
                    else if (v.Tags.Count > 0) { var t = v.Tags[0].rect; Assert.That(t.X >= v.Rect.X && t.Right <= v.Rect.Right, Is.True, v.Tags[0].text); Assert.That(t.Y, Is.GreaterThanOrEqualTo(v.Button.Bottom)); Assert.That(t.Bottom, Is.LessThanOrEqualTo(i < 5 ? ShopScene.PackRowY : ShopScene.ExitButton.Y)); }
                    Point(shop, v.Rect); Draw(shop);
                }
                for (var a = 0; a < boxes.Count; a++) { Assert.That(Inside(boxes[a].rect, new RectF(0, 0, Canvas.Width, Canvas.Height)), Is.True, boxes[a].name); for (var b = a + 1; b < boxes.Count; b++) Assert.That(boxes[a].rect.Intersects(boxes[b].rect), Is.False, boxes[a].name + " / " + boxes[b].name); }
                Point(shop, ShopScene.RerollButton); Draw(shop);
            }
        }
        [Test] public void TheMachineShowsWhatEachThemeHasInside()
        {
            foreach (var hero in Heroes)
            {
                var run = New(hero, 4, 100000); var room = new GachaScene(Game(), run); Draw(room, 2); var boxes = Enumerable.Range(0, 3).Select(i => GachaScene.PullButton(PullKind.Themed, i)).Concat(new[] { GachaScene.PullButton(PullKind.Normal), GachaScene.PullButton(PullKind.Stellar), GachaScene.OddsBox, GachaScene.ExitButton, GachaScene.RelicCounter, GachaScene.RoadPanel }).ToList();
                for (var a = 0; a < boxes.Count; a++) { Assert.That(boxes[a].Bottom, Is.LessThanOrEqualTo(Canvas.Height)); for (var b = a + 1; b < boxes.Count; b++) Assert.That(((RectF)boxes[a]).Intersects(boxes[b]), Is.False, a + " / " + b); }
                for (var i = 0; i < 3; i++) { Point(room, GachaScene.PullButton(PullKind.Themed, i)); Draw(room, 2); var c = GachaScene.PullButton(PullKind.Themed, i); Assert.That(room.TapKey(c.CenterX, c.CenterY), Is.EqualTo("road" + i), "a finger looks first"); }
                var one = GachaScene.PullButton(PullKind.Normal); Assert.That(room.TapKey(one.CenterX, one.CenterY), Is.Null); Click(room, GachaScene.PullButton(PullKind.Themed, 1)); Assert.That(room.Result.Kind, Is.EqualTo(PullKind.Themed)); Draw(room, 30); room.SkipToReveal(); Draw(room, 2); room.Keep(); Draw(room, 60); Assert.That(run.OwnedRelics.Count, Is.GreaterThanOrEqualTo(1));
            }
        }
        [Test] public void DonSobreKeepsTheHouseOfPacks()
        {
            var shop = new ShopScene(Game(), New(HeroKind.Mage, 6), ShopKind.Packs); var sheet = shop.Merchant; Assert.That(sheet.Valid, Is.True); Assert.That(sheet.Clips.Keys, Is.EquivalentTo(MerchantSheet.Load(Game().Art).Clips.Keys)); Assert.That(shop.MerchantRect.Right, Is.LessThan(ShopScene.StallX + 60)); Assert.That(PackSellerLines.All.Keys, Is.EquivalentTo(MerchantLines.All.Keys));
            var longest = StrategyContent.StrategyNames.Values.OrderByDescending(n => n.Length).First(); foreach (var line in PackSellerLines.All.Values.SelectMany(l => l)) { var bubble = shop.Bubble(MerchantLines.Fill(line, longest, 1234)); Assert.That(bubble.Box.X, Is.GreaterThanOrEqualTo(0), line); Assert.That(bubble.Box.Right, Is.LessThanOrEqualTo(ShopScene.StallX), line); Assert.That(bubble.Box.Y, Is.GreaterThan(ShopScene.DeckCounter.Bottom), line); }
        }
        [Test] public void EachRoomOfTheMapOpensItsOwnStall()
        {
            foreach (var (kind, stall) in new[] { (RoomKind.Shop, ShopKind.Cards), (RoomKind.Packs, ShopKind.Packs) })
            {
                var run = New(HeroKind.Warrior, 9); var m = new SceneManager(Game(), new MainMenuScene(Game(), false, false)); m.StartRun(run); var map = (MapScene)m.Top; typeof(MapRoom).GetProperty("Available").SetValue(run.Map.Nodes.First(n => n.Kind == kind), true); map.SelectedNode = run.Map.Nodes.First(n => n.Kind == kind);
                for (var i = 0; i < 5; i++) m.Update(1f / 60f); Assert.That(m.Top, Is.InstanceOf<ShopScene>()); Assert.That(((ShopScene)m.Top).Kind, Is.EqualTo(stall)); Assert.That(MapScene.Labels.ContainsKey(kind) && MapScene.Descriptions.ContainsKey(kind) && MapScene.LegendOrder.Contains(kind), Is.True);
            }
            Assert.That(MapIcons.Load(Game().Art).Has("Packs"), Is.True);
        }
    }
}
