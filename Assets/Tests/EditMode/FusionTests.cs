using System;
using System.Collections.Generic;
using System.Diagnostics;
using System.Linq;
using LastWish.Domain;
using LastWish.Presentation;
using NUnit.Framework;

namespace LastWish.Tests
{
    /// <summary>La Alquimista's fusions (CardFusion, RunState.Fusion, CombatState.Fusion, FusionScene): every pair of cards and
    /// of relics fuses and works in a fight, fused powers act on a random enemy when played and at each turn start, one card
    /// and one relic fusion per floor unless the Piedra Filosofal, fused things again only with the Uróboros, the room is on
    /// every floor of the menu run and never on the original roster, saves keep fusions, and the worst stacks stay fast.</summary>
    public sealed class FusionTests
    {
        [SetUp] public void ResetTuning() { Tuning.Reset(); Tuning.Current.StartingGold = 2000; }   // enough to buy whatever the test needs
        [TearDown] public void RestoreTuning() => Tuning.Reset();

        private static List<CardDefinition> AllCards()
        {
            var list = RunContent.Cards.Where(c => UniqueContent.CanFuse(c.Id)).ToList();   // a few change shape, grow or must happen only once
            foreach (HeroKind h in Enum.GetValues(typeof(HeroKind)))
                foreach (var c in RunContent.StarterDeck(h)) if (!list.Any(x => x.Id == c.Id)) list.Add(c);
            return list;
        }
        private static CardDefinition Card(string id) => AllCards().First(c => c.Id == id);
        private static HeroDefinition BigHero(HeroKind kind = HeroKind.Warrior) => HeroDefinition.OriginalFor(kind).WithBonuses(0, 40, 4000, 0, 0);
        private static List<EnemyState> Enemies(int k) => new RunState(HeroKind.Warrior, 5 + k % 7, EnemyRoster.Expanded).GenerateEnemies("f1_r" + (k % 5) + "_c" + (k % 3));
        private static EnemyState Dummy(string id, int hp = 10000)
        {
            var enemy = new EnemyState(id, new EnemyDefinition("fixture", "Objetivo", "wraith", hp), 1, hp);
            typeof(EnemyState).GetProperty("Intent").SetValue(enemy, new EnemyIntent(IntentKind.Attack, 0));
            return enemy;
        }
        private static IEnumerable<EffectLayer> AllLayers(CardDefinition f) => (f.Effects ?? (IReadOnlyList<EffectLayer>)Array.Empty<EffectLayer>()).Concat(f.TurnPart?.Effects ?? (IReadOnlyList<EffectLayer>)Array.Empty<EffectLayer>());

        private static void PlayInAFight(CardDefinition f, int k)
        {
            var state = new CombatState(BigHero(), new[] { f }, k, -1, Enemies(k));
            var i = state.Hand.ToList().FindIndex(c => c.Id == f.Id);
            Assert.That(i, Is.GreaterThanOrEqualTo(0), f.Name);
            Assert.That(state.PlayCard(i), Is.True, f.Name);
            var where = state.Hand.Concat(state.DiscardPile).Concat(state.ExhaustPile).Concat(state.ActivePowers).Concat(state.DrawPile).Count(c => c.Id == f.Id);
            if (!f.Name.Contains("Buenas Noticias") && !f.Name.Contains("Clones de Sombra"))   // what it brings may be a Comodín, that is a copy of the last card played, or false copies of itself
                Assert.That(where, Is.EqualTo(1), f.Name + ": the card is in exactly one pile — " + string.Join(" / ", new[] { state.Hand, state.DiscardPile, state.ExhaustPile, state.ActivePowers, state.DrawPile }.Select(p => string.Join(",", p.Select(c => c.Id)))));
            if (f.Kind == CardKind.Power) Assert.That(state.ActivePowers.Any(c => c.Id == f.Id), Is.True, f.Name);
            if (f.TurnPart != null && state.Enemies.Any(e => e.Alive)) Assert.That(state.FusionStrikes.Count, Is.GreaterThan(0), f.Name + ": its attack part acted when played");
            for (var t = 0; t < 2 && !state.Finished; t++)
            {
                state.EndTurn();
                if (f.TurnPart != null && !state.Finished && state.Enemies.Any(e => e.Alive)) Assert.That(state.FusionStrikes.Count, Is.GreaterThan(0), f.Name + ": and at the start of the turn");
                var j = state.Hand.ToList().FindIndex(c => c.Id == f.Id);
                if (j >= 0 && state.CanPlay(j)) state.PlayCard(j);
            }
        }

        // ------------------------------------------------------------------ cards
        [Test] public void EveryPairOfCardsFusesKeepsEveryEffectAndPlaysInAFight()
        {
            var cards = AllCards(); var k = 0;
            Assert.That(cards.All(CardFusion.Fusible), Is.True);
            Assert.That(RunContent.Cards.Where(c => !CardFusion.Fusible(c)).Select(c => c.Id), Is.EquivalentTo(UniqueContent.Cards.Concat(ComboContent.Cards).Where(c => !UniqueContent.CanFuse(c.Id)).Concat(StrategyContent.Cards.Where(c => !StrategyContent.CanFuse(c.Id))).Concat(BreakerContent.Cards.Where(c => !BreakerContent.CanFuse(c.Id))).Concat(LegendContent.Cards.Where(c => !LegendContent.CanFuse(c.Id))).Select(c => c.Id)), "only those");
            for (var i = 0; i < cards.Count; i++)
                for (var j = i; j < cards.Count; j++)
                    foreach (var up in new[] { false, true })
                    {
                        var x = up ? cards[i].Upgrade() : cards[i]; var y = up ? cards[j].Upgrade() : cards[j];
                        var f = CardFusion.Fuse(x, y);
                        var anyPower = x.Kind == CardKind.Power || y.Kind == CardKind.Power; var bothPower = x.Kind == CardKind.Power && y.Kind == CardKind.Power;
                        Assert.That(f.Parts.Count, Is.EqualTo(2));
                        Assert.That(f.Cost, Is.EqualTo(Math.Max(x.Cost, y.Cost)), f.Name);
                        Assert.That(f.Kind == CardKind.Power, Is.EqualTo(anyPower), f.Name);
                        Assert.That(f.TurnPart != null, Is.EqualTo(anyPower && !bothPower), f.Name);
                        Assert.That(AllLayers(f).Count(), Is.EqualTo(CardFusion.LayersOf(x).Count + CardFusion.LayersOf(y).Count), f.Name);
                        foreach (EffectCondition cond in Enum.GetValues(typeof(EffectCondition)))
                        {
                            var mine = AllLayers(f).Where(l => l.Condition == cond).ToList();
                            var parts = CardFusion.LayersOf(x).Concat(CardFusion.LayersOf(y)).Where(l => l.Condition == cond).ToList();
                            Assert.That(mine.Aggregate(Big.Zero, (s, l) => s + l.Damage + l.Block + l.Draw + l.Mana + l.Stacks),
                                Is.EqualTo(parts.Aggregate(Big.Zero, (s, l) => s + l.Damage + l.Block + l.Draw + l.Mana + l.Stacks)), f.Name + " " + cond);
                            Assert.That(mine.Sum(l => l.Commands.Count + l.TurnCommands.Count), Is.EqualTo(parts.Sum(l => l.Commands.Count + l.TurnCommands.Count)), f.Name + " " + cond);
                        }
                        var upgraded = f.Upgrade();
                        Assert.That(upgraded.Upgraded && upgraded.Parts.All(p => p.Upgraded), Is.True, f.Name);
                        var gilded = f.WithChroma(ChromaKind.Golden).WithInnate();
                        Assert.That((gilded.IsFusion, gilded.Chroma, gilded.Innate, gilded.Parts.Count), Is.EqualTo((true, ChromaKind.Golden, true, 2)), f.Name);
                        var back = RunState.LoadCard(RunState.SaveCard(gilded));
                        Assert.That((back.Id, back.Name, back.Chroma, back.Innate), Is.EqualTo((gilded.Id, gilded.Name, gilded.Chroma, gilded.Innate)), f.Name);
                        PlayInAFight(k % 9 == 0 ? f.WithChroma(ChromaKind.Golden) : f, k++);
                    }
        }

        [Test] public void FusionsOfFusionsStayFlatInOrderAndSurviveUpgradesAndSaves()
        {
            var cards = AllCards(); var rng = new Random(7);
            for (var n = 0; n < 200; n++)
            {
                var leaves = Enumerable.Range(0, 3 + rng.Next(28)).Select(_ => cards[rng.Next(cards.Count)]).ToList();
                var f = CardFusion.Fuse(leaves[0], leaves[1]);
                for (var t = 2; t < leaves.Count; t++) f = CardFusion.Fuse(f, leaves[t]);
                var nested = CardFusion.Fuse(CardFusion.Fuse(leaves[0], leaves[1]), leaves.Count > 3 ? CardFusion.FromLeaves(leaves.Skip(2), ChromaKind.None, false) : leaves[2]);
                Assert.That(f.Parts.Select(p => p.Id), Is.EqualTo(leaves.Select(l => l.Id)));
                Assert.That(nested.Id, Is.EqualTo(f.Id), "the id depends on the parts, not on how they were fused");
                Assert.That(f.Id.Length, Is.EqualTo(CardFusion.IdPrefix.Length + 16), "ids do not grow");
                Assert.That(f.Upgrade().Parts.All(p => p.Upgraded), Is.True);
                Assert.That(RunState.LoadCard(RunState.SaveCard(f)).Parts.Select(p => p.Id), Is.EqualTo(f.Parts.Select(p => p.Id)));
                PlayInAFight(f, n);
            }
        }

        [Test] public void AFusedPowerHitsARandomEnemyWhenPlayedAndAtEveryTurnStartAfterTheDraw()
        {
            var f = CardFusion.Fuse(Card("r_reflejos"), Card("ep_golpe_mortal"));
            Assert.That(f.Kind, Is.EqualTo(CardKind.Power)); Assert.That(f.TurnPart.Effects.Sum(l => l.Damage.Count()), Is.EqualTo(32));
            var state = new CombatState(BigHero(HeroKind.Rogue), new[] { f }, 3, -1, new[] { Dummy("a"), Dummy("b") });
            var hp = state.Enemies.Sum(e => e.Hp.Count());
            state.PlayCard(0);
            Assert.That(state.FusionStrikes.Count, Is.EqualTo(1));
            Assert.That(state.Enemies.Sum(e => e.Hp.Count()), Is.LessThan(hp), "it hit when played");
            Assert.That(state.DexterityNow, Is.EqualTo(state.Hero.Dexterity + 1), "and the power part works");
            Assert.That(state.CardsPlayedThisTurn, Is.EqualTo(1), "the turn part is not another card played");
            hp = state.Enemies.Sum(e => e.Hp.Count());
            state.EndTurn();
            Assert.That(state.FusionStrikes.Count, Is.EqualTo(1), "it hit again at the start of the turn"); Assert.That(state.FusionStrikes[0].Power.Id, Is.EqualTo(f.Id));
            Assert.That(state.Enemies.Sum(e => e.Hp.Count()), Is.LessThan(hp));
            var golden = new CombatState(BigHero(HeroKind.Rogue), new[] { f.WithChroma(ChromaKind.Golden) }, 3, -1, new[] { Dummy("a"), Dummy("b") });
            golden.PlayCard(0);
            Assert.That(golden.FusionStrikes.Count, Is.EqualTo(2), "a golden fused power acts twice");
        }

        [Test] public void FusedCardsCloseTheExploitsOfTheirParts()
        {
            var sleight = CardFusion.Fuse(Card("r_juego_de_manos"), Card("r_pinchazo"));
            var state = new CombatState(BigHero(HeroKind.Rogue), new[] { sleight }, 1, -1, Enemies(1));
            state.PlayCard(0);
            Assert.That(state.Hand.Any(c => c.Id == sleight.Id), Is.False, "Juego de Manos never fetches itself back");
            var gild = CardFusion.Fuse(Card("m_bano_de_oro"), Card("a_punio"));
            var g = new CombatState(BigHero(), new[] { gild }, 1, -1, Enemies(1));
            g.PlayCard(0);
            Assert.That(g.ExhaustPile.Any(c => c.Id == gild.Id), Is.True, "Agotar goes with the part that has it");
            var run = new RunState(HeroKind.Warrior, 4, EnemyRoster.Expanded);
            var basic = run.Deck.ToList().FindIndex(c => c.Id.EndsWith("_base", StringComparison.Ordinal));
            run.FuseCards(basic, basic + 1);
            Assert.That(run.Deck.Where(c => c.IsFusion).All(c => !c.Id.EndsWith("_base", StringComparison.Ordinal)), Is.True, "the Lima de Hierro never takes a fused card");
        }

        // ------------------------------------------------------------------ relics
        [Test] public void EveryPairOfRelicsFusesOneGradeUpSavesAndFights()
        {
            var relics = RunContent.Relics.Where(r => !LegendContent.OnPickup.Contains(r.Tag) && r.Tag != LegendContent.Sword).ToList();   // those bring others with them the moment they are taken (LegendContentTests)
            for (var i = 0; i < relics.Count; i++)
                for (var j = i + 1; j < relics.Count; j++)
                {
                    var run = new RunState(HeroKind.Mage, 11 + i, EnemyRoster.Expanded);
                    run.AcquireRelic(new RelicOffer(relics[i], (i + j) % 11 == 0 ? ChromaKind.Golden : ChromaKind.None));
                    run.AcquireRelic(new RelicOffer(relics[j]));
                    var to = Math.Min(3, Math.Max(run.OwnedRelics[0].Multiplier, run.OwnedRelics[1].Multiplier) + 1);
                    var slot = run.FuseRelics(0, 1);
                    Assert.That(slot, Is.Not.Null, relics[i].Tag + " + " + relics[j].Tag);
                    Assert.That(run.RelicSlots.Count, Is.EqualTo(1), relics[i].Tag + " + " + relics[j].Tag);
                    Assert.That(run.OwnedRelics.Select(r => r.Multiplier), Is.All.EqualTo(to), slot.Name);
                    var restored = RunState.FromSave(run.CreateSave());
                    Assert.That(restored.RelicSlots.Count, Is.EqualTo(1)); Assert.That(restored.OwnedRelics.Select(r => r.Multiplier), Is.All.EqualTo(to));
                    var fight = run.CreateCombat(run.GenerateEnemies("f1_r2_c1"));
                    for (var t = 0; t < 3 && !fight.Finished; t++) { if (fight.Hand.Count > 0 && fight.CanPlay(0)) fight.PlayCard(0); fight.EndTurn(); }
                }
        }

        [Test] public void RelicGradesStopAtDiamondAndSpentChargesComeBack()
        {
            var run = new RunState(HeroKind.Warrior, 9, EnemyRoster.Expanded);
            run.AcquireRelic("ankh"); run.OwnedRelics[0].Restore(false, 1); run.AcquireRelic("fire_orb", ChromaKind.Diamond);
            Assert.That(RunState.FusedRelicChroma(run.RelicSlots[0], run.RelicSlots[1]), Is.EqualTo(ChromaKind.Diamond));
            run.FuseRelics(0, 1);
            Assert.That(run.OwnedRelics[0].Active, Is.True, "a spent Ankh gets the uses of its new chroma");
            Assert.That(run.RelicEffect("fire_orb", 2), Is.EqualTo(6), "Diamante is the top");
            var voucher = new RunState(HeroKind.Warrior, 9, EnemyRoster.Expanded);
            voucher.AcquireRelic("voucher"); voucher.Pull(PullKind.Normal); voucher.AcquireRelic("fire_orb"); voucher.FuseRelics(0, 1);
            Assert.That(voucher.OwnedRelics[0].Active, Is.False, "a used Vale stays used");
            Assert.That(RunState.RelicFusionGain(voucher.OwnedRelics[0], ChromaKind.Golden), Is.EqualTo("sin cambio"));
        }

        // ------------------------------------------------------------------ the floor's limits and the two relics
        [Test] public void OneCardAndOneRelicFusionPerFloorUnlessThePiedraFilosofalAndFusionsAgainOnlyWithTheUroboros()
        {
            var run = new RunState(HeroKind.Rogue, 3, EnemyRoster.Expanded);
            run.AcquireRelic("fire_orb"); run.AcquireRelic("scar"); run.AcquireRelic("war_bracer");
            Assert.That(run.FuseCards(0, 1), Is.Not.Null);
            Assert.That(run.CardFusionBlock(1, 2), Is.EqualTo("Ya fusionaste dos cartas en este piso."));
            Assert.That(run.FuseRelics(0, 1), Is.Not.Null, "the relic fusion of the floor is separate");
            Assert.That(run.FuseRelics(0, 1), Is.Null);
            run.AcquireRelic("philosopher_stone");
            Assert.That(run.FuseCards(1, 2), Is.Not.Null, "Piedra Filosofal: no limit");
            Assert.That(run.CardFusionBlock(0, 1), Does.Contain("Uróboros"));
            run.AcquireRelic("ouroboros");
            Assert.That(run.FuseCards(0, 1), Is.Not.Null, "Uróboros: fused again");
            Assert.That(run.FuseRelics(0, 1), Is.Not.Null);
            var next = new RunState(HeroKind.Rogue, 3, EnemyRoster.Expanded); next.FuseCards(0, 1); next.AdvanceFloor();
            Assert.That(next.CardFusionOpen, Is.True, "a new floor, a new fusion");
            Assert.That(FusionContent.Relics.Select(r => r.Id).All(id => !new RunState(HeroKind.Rogue, 3).Offers(id)), Is.True, "the original roster never offers them");
        }

        [Test] public void PricesFollowTheRarityOfEveryPartAndTheShopRelics()
        {
            var run = new RunState(HeroKind.Mage, 2, EnemyRoster.Expanded);
            Assert.That(run.CardFusionPrice(0, 1), Is.EqualTo(RunState.CardFusionBase + RunState.CardFusionPerRarity * 2));
            run.AcquireRelic("member_card");
            Assert.That(run.CardFusionPrice(0, 1, 0), Is.EqualTo((RunState.CardFusionBase + RunState.CardFusionPerRarity * 2) / 2), "Tarjeta de Socio: the first fusion of the room");
            Assert.That(run.CardFusionPrice(0, 1, 1), Is.EqualTo(RunState.CardFusionBase + RunState.CardFusionPerRarity * 2));
            typeof(RunState).GetProperty("Gold").SetValue(run, (Big)10);
            Assert.That(run.FuseCards(0, 1, 1), Is.Null); Assert.That(run.CardFusionBlock(0, 1, 1), Is.EqualTo("No tienes suficiente oro."));
        }

        [Test] public void TheTwoRoomsAreOnEveryFloorOfTheMenuRunAndNothingElseChanges()
        {
            for (var seed = 0; seed < 150; seed++)
            {
                var expanded = new RunState(HeroKind.Mage, seed, EnemyRoster.Expanded); var original = new RunState(HeroKind.Mage, seed);
                Assert.That(original.Map.Nodes.Any(n => n.Kind == RoomKind.Fusion || n.Kind == RoomKind.Packs), Is.False, "parity: the original roster is untouched");
                Assert.That(expanded.Map.Nodes.Zip(original.Map.Nodes, (a, b) => (a.Kind, b.Kind)).Where(d => d.Item1 != d.Item2), Is.EquivalentTo(new[] { (RoomKind.Fusion, RoomKind.Combat), (RoomKind.Packs, original.Map.Nodes.Zip(expanded.Map.Nodes, (a, b) => (a.Kind, b.Kind)).First(d => d.Item2 == RoomKind.Packs).Item1) }), "La Alquimista and the house of packs, and nothing else"); Assert.That(original.Map.Nodes.Zip(expanded.Map.Nodes, (a, b) => (a.Kind, b.Kind)).First(d => d.Item2 == RoomKind.Packs).Item1, Is.EqualTo(RoomKind.Combat).Or.EqualTo(RoomKind.Event), "a fight; on the narrowest floors, one of two events");
                for (var floor = 1; floor <= 4; floor++) { foreach (var kind in new[] { RoomKind.Fusion, RoomKind.Packs, RoomKind.Shop, RoomKind.Gacha }) Assert.That(expanded.Map.Nodes.Count(n => n.Kind == kind), Is.EqualTo(1), kind.ToString()); expanded.AdvanceFloor(); }
            }
        }

        // ------------------------------------------------------------------ performance
        [Test] public void TheWorstStacksStayInsideAFrame()
        {
            var plain = AllCards();
            var watch = Stopwatch.StartNew();
            var mega = CardFusion.FromLeaves(plain, ChromaKind.None, false);
            mega.Upgrade(); RunState.LoadCard(RunState.SaveCard(mega));
            Assert.That(watch.ElapsedMilliseconds, Is.LessThan(50), "a card of every card: build, upgrade, save");
            var combo = CardFusion.FromLeaves(plain.Where(c => c.Kind != CardKind.Power), ChromaKind.Diamond, false);
            var twin = Card("r_sombra_gemela");
            var crown = new OwnedRelic(RunContent.RelicByTag("solitaire_crown"), ChromaKind.Diamond);
            var state = new CombatState(HeroDefinition.OriginalFor(HeroKind.Rogue).WithBonuses(0, 200, 100000, 0, 0), Enumerable.Repeat(twin, 7).Concat(new[] { combo }), 3, -1, Enemies(2), 3, new[] { crown });
            for (var round = 0; round < 3 && state.ComboDoublings < 10; round++)
            {
                for (var guard = 0; guard < 20; guard++) { var i = state.Hand.ToList().FindIndex(c => c.Id == twin.Id); if (i < 0 || !state.CanPlay(i)) break; state.PlayCard(i); }
                if (state.ComboDoublings < 10) state.EndTurn();
            }
            var at = state.Hand.ToList().FindIndex(c => c.Id == combo.Id);
            Assume.That(at >= 0 && state.CanPlay(at));
            watch.Restart(); state.Clone().PlayCard(at); state.PlayCard(at);
            Assert.That(watch.ElapsedMilliseconds, Is.LessThan(120), "Sombra Gemela ×1024, a diamond Corona and every Combo card in one: preview and play");
            var powers = new CombatState(HeroDefinition.OriginalFor(HeroKind.Mage).WithBonuses(0, 200, 100000, 0, 0), Enumerable.Repeat(mega, 6), 4, -1, Enemies(3), 5);
            for (var guard = 0; guard < 10 && powers.Hand.Count > 0 && powers.CanPlay(0); guard++) powers.PlayCard(0);
            watch.Restart(); powers.EndTurn();
            Assert.That(watch.ElapsedMilliseconds, Is.LessThan(50), "turn start with fused powers made of every card");
        }

        // ------------------------------------------------------------------ faces and the room
        private static Art art; private static NullRender render; private static GameData data;
        private static GameContext Game()
        {
            if (art == null) { render = new NullRender(); art = new Art(render, new FileAssets()); art.LoadCore(); data = new GameData(new FileAssets()); }
            return new GameContext(new Canvas(render), art, new SoundPlayer(new SilentAudio(), .7f, 0f), new Preferences(), null) { Data = data };
        }
        private static void Frame(GameContext g, Scene s, float dt = 1 / 30f) { s.Update(dt); g.Canvas.BeginFrame(); s.Draw(g.Canvas); g.Canvas.EndFrame(); }
        private static void Click(Scene s, RectF r) { s.HandleEvent(new InputEvent(EventType.MouseMove, r.CenterX, r.CenterY)); s.HandleEvent(new InputEvent(EventType.MouseDown, r.CenterX, r.CenterY, 1)); s.HandleEvent(new InputEvent(EventType.MouseUp, r.CenterX, r.CenterY, 1)); }

        [Test] public void EveryFusedFaceSaysWhatItsPartsDoAndDraws()
        {
            var g = Game(); var cards = AllCards();
            for (var i = 0; i < cards.Count; i++)
                for (var j = i; j < cards.Count; j++)
                {
                    var f = CardFusion.Fuse(cards[i], cards[j]); var info = g.Data.Card(f);
                    Assert.That(info.Type, Is.EqualTo(CardDesign.TypeName(f.Kind)));
                    if (f.Kind != CardKind.Power)
                    {
                        foreach (var t in g.Data.Card(cards[i]).Texts.Concat(g.Data.Card(cards[j]).Texts).Where(t => !string.IsNullOrEmpty(t))) Assert.That(info.Texts, Does.Contain(t), f.Name);
                        foreach (var key in g.Data.Card(cards[i]).KeywordText.Keys.Concat(g.Data.Card(cards[j]).KeywordText.Keys)) Assert.That(info.KeywordText.ContainsKey(key), Is.True, f.Name);
                    }
                    if (f.TurnPart != null) Assert.That(CardWidget.TurnPartLine(info, f), Does.StartWith(CardWidget.TurnPartPrefix));
                    if ((i + j) % 23 == 0) { g.Canvas.BeginFrame(); CardWidget.Draw(g.Canvas, g, f, 100, 100, default); CardWidget.DrawAt(g.Canvas, g, f, 400, 300, default, 1.3f, 6f, null); Tooltip.Card(g, f, 0, 0); g.Canvas.EndFrame(); }
                }
            Assert.That(FusionFaces.Merge(new[] { "+5 de daño", "+6 de daño", "+2 de escudo", "roba 1" }), Is.EqualTo("+11 de daño, +2 de escudo y roba 1"));
            Assert.That(RunContent.Relics.All(r => g.Data.Relic(r.Tag) != null), Is.True, "every relic has its face");
        }

        [Test] public void TheRoomFusesTwoCardsThenTwoRelicsAndHerSheetFitsBesideThePanel()
        {
            var g = Game(); var run = new RunState(HeroKind.Rogue, 21, EnemyRoster.Expanded);
            run.AcquireRelic("fire_orb"); run.AcquireRelic("ankh"); run.AcquireRelic("panacea");
            var room = new FusionScene(g, run);
            Assert.That(room.Npc.Valid, Is.True, "Resources/Game/Alchemist/alchemist.json + alchemist_96.png");
            Assert.That(room.Npc.Clips.Keys, Is.EquivalentTo(new[] { "idle", "talk", "greet", "cast", "no", "ponder" }));
            Assert.That(room.Npc.Events.ContainsKey("cast"), Is.True);
            Assert.That(room.NpcRect.Right, Is.LessThanOrEqualTo(FusionScene.DeckPanel.X));
            Assert.That(Clips.PngSize("Alchemist/alchemist_halo_96"), Is.EqualTo(Clips.PngSize("Alchemist/alchemist_96")));
            var deck = run.Deck.Count;
            Click(room, room.HitRect(0)); Assert.That(room.First, Is.EqualTo(0));
            Click(room, room.HitRect(3)); Assert.That(room.Current, Is.EqualTo(FusionScene.Phase.Confirm));
            for (var f = 0; f < 10; f++) Frame(g, room);
            Click(room, FusionScene.ConfirmButton); Assert.That(room.Current, Is.EqualTo(FusionScene.Phase.Fusing));
            for (var f = 0; f < 120; f++) Frame(g, room);
            Assert.That(room.Current, Is.EqualTo(FusionScene.Phase.Browse));
            Assert.That(run.Deck.Count, Is.EqualTo(deck - 1)); Assert.That(run.Deck.Count(c => c.IsFusion), Is.EqualTo(1));
            Click(room, room.HitRect(1)); Click(room, room.HitRect(2));
            Assert.That(room.Current, Is.EqualTo(FusionScene.Phase.Browse), "the floor's card fusion is spent");
            room.SwitchTab(FusionScene.Tab.Relics);
            Click(room, room.HitRect(0)); Click(room, room.HitRect(2)); Click(room, FusionScene.ConfirmButton);
            for (var f = 0; f < 120; f++) Frame(g, room);
            Assert.That(run.RelicSlots.Count, Is.EqualTo(2));
            for (var f = 0; f < 600; f++) Frame(g, room, 1 / 20f);
            Click(room, FusionScene.ExitButton); Assert.That(room.Cleared, Is.True);
        }

        [Test] public void EveryLineSheSaysFitsHerBubble()
        {
            var g = Game(); var room = new FusionScene(g, new RunState(HeroKind.Mage, 3, EnemyRoster.Expanded));
            foreach (var pair in AlchemistLines.All)
                foreach (var line in pair.Value)
                {
                    var b = room.Bubble(AlchemistLines.Fill(line, "Corona del Solitario + Piedra Filosofal", 999));
                    Assert.That(b.Box.X, Is.GreaterThanOrEqualTo(16)); Assert.That(b.Box.Right, Is.LessThanOrEqualTo(FusionScene.DeckPanel.X - 14));
                    Assert.That(b.Box.Y, Is.GreaterThanOrEqualTo(96), line);
                }
        }
    }
}
