using System;
using System.Collections;
using System.Collections.Generic;
using System.Linq;
using System.Reflection;
using LastWish.Domain;
using LastWish.Presentation;
using NUnit.Framework;

namespace LastWish.Tests
{
    /// <summary>User, 2026-12-27: «el tema de los soldados con la guerrera, como que no queda claro el daño […] habría que añadir una especie de animación del soldadito […] como pueden crecer
    /// un montón, pues que haya unos poquitos, para el tema de rendimiento del celular» and «que no haya una especie de hover cuando das clic en el mapa».</summary>
    public sealed class LegionTests
    {
        private const BindingFlags F = BindingFlags.Instance | BindingFlags.NonPublic;
        [SetUp] public void ResetTuning() => Tuning.Reset();
        [TearDown] public void RestoreTuning() { Tuning.Reset(); Device.Touch = Device.Small = false; }
        private static GameContext shared;
        private static GameContext Game()
        {
            if (shared != null) return shared; var render = new NullRender(); var art = new Art(render, new FileAssets()); art.LoadCore();
            return shared = new GameContext(new Canvas(render), art, new SoundPlayer(null), new Preferences(), null) { Data = new GameData(new FileAssets()) };
        }
        private static EnemyState Foe(string ai, int n, double times = 1) => EnemyCatalog.Create(ai, 9, ai + n, times);
        private static Big Ten(int zeros) => System.Numerics.BigInteger.Pow(10, zeros);
        private static CombatState Fight(Big soldiers, string[] cards, params EnemyState[] foes)
        {
            var s = new CombatState(HeroDefinition.For(HeroKind.Warrior), cards.Select(id => RunContent.Cards.First(c => c.Id == id).Copy().WithInnate()).Concat(RunContent.StarterDeck(HeroKind.Warrior)).ToList(), 7, -1, foes.ToList());
            if (soldiers > 0) s.CarrySoldiers(soldiers); typeof(CombatState).GetProperty("Mana").SetValue(s, (Big)9); return s;
        }
        private static void Captains(CombatState s, int n) => typeof(CombatState).GetField("captains", F).SetValue(s, (Big)n);
        private static T Get<T>(object from, string field) => (T)from.GetType().GetField(field, F).GetValue(from);
        private static CombatScene Scene(CombatState s) { var scene = new CombatScene(Game(), s, new List<OwnedRelic>(), floor: 9); for (var i = 0; i < 150; i++) Frame(scene); return scene; }
        private static void Frame(CombatScene scene) { var g = Game(); scene.Update(1 / 60f); g.Canvas.BeginFrame(); scene.Draw(g.Canvas); g.Canvas.EndFrame(); }
        private static List<string> Words(CombatScene scene) => Get<FxLayer>(scene, "fx").Boxes().Select(b => b.text).ToList();
        private static Big Bar(CombatScene scene, EnemyState e) { var got = ((Big hp, Big block)?)typeof(CombatScene).GetMethod("ShownBar", F).Invoke(scene, new object[] { e, null, null }); return got.HasValue ? got.Value.hp : e.Hp + (Big)typeof(CombatScene).GetMethod("HeldOf", F).Invoke(scene, new object[] { e.Id }); }

        // ------------------------------------------------------------------ the rules only take note

        [Test] public void LookingAtThemChangesNothingAndEveryBlowIsNoted()
        {
            foreach (var soldiers in new Big[] { 1, 5, 99, 250, Ten(30) })
            {
                var plain = Fight(soldiers, new string[0], Foe("golem", 0, 400), Foe("rata", 1), Foe("sapo", 2)); Captains(plain, 3); var filmed = plain.Clone(); filmed.Filming = true; plain.EndTurn(); filmed.EndTurn();
                Assert.That(filmed.Enemies.Select(e => e.Hp), Is.EqualTo(plain.Enemies.Select(e => e.Hp)), soldiers + ": the same dice, the same life"); Assert.That((filmed.Hp, filmed.Soldiers), Is.EqualTo((plain.Hp, plain.Soldiers)));
                var blows = filmed.SideBlows.Where(b => b.Source == CombatState.SoldiersId).ToList(); Assert.That(blows.Select(b => b.EnemyId), Is.Unique, "one for each enemy"); Assert.That(blows.Select(b => b.Volley).Distinct().Count(), Is.EqualTo(1), "all at once");
                if (soldiers < 99) Assert.That(blows.Aggregate(Big.Zero, (n, b) => n + b.Count), Is.EqualTo(soldiers));
                Assert.That(blows.Aggregate(Big.Zero, (n, b) => n + b.Lost), Is.EqualTo(filmed.UniqueEvents.Single(e => e.Kind == "soldiers_strike").Amount)); Assert.That(plain.SideBlows, Is.Empty);
            }
        }

        [Test] public void TheCardsThatSendThemSayWhatTheyTookApartFromTheCard()
        {
            foreach (var id in new[] { "wr_a_la_carga", "wr_todos_a_una" })
            {
                var plain = Fight(4, new[] { id }, Foe("golem", 0, 300), Foe("sapo", 1)); var filmed = plain.Clone(); filmed.Filming = true; int At(CombatState s) => s.Hand.ToList().FindIndex(c => c.Id == id); plain.Play(At(plain), 0); filmed.Play(At(filmed), 0);
                Assert.That(filmed.Enemies.Select(e => e.Hp), Is.EqualTo(plain.Enemies.Select(e => e.Hp)), id); var theirs = filmed.SideBlows.Single(b => b.Source == CombatState.SoldiersId); var lost = filmed.Enemies[0].MaxHp - filmed.Enemies[0].Hp;
                Assert.That(theirs.Lost, Is.GreaterThan(Big.Zero)); if (id == "wr_a_la_carga") Assert.That(theirs.Lost, Is.LessThan(lost), "her own blow is hers"); else Assert.That((theirs.Lost, theirs.Count), Is.EqualTo((lost, (Big)36)), "six of them, six times each");
            }
        }

        // ------------------------------------------------------------------ and the screen shows it

        [Test] public void TheLifeGoesWhenTheirSwordsComeDownAndSaysItWasThem()
        {
            var foe = Foe("golem", 0, 300); var s = Fight(5, new string[0], foe); var scene = Scene(s); var hp = foe.Hp; var legion = Get<Legion>(scene, "legion"); scene.HandleEvent(new InputEvent(EventType.KeyDown, key: Key.E));
            int ran = -1, named = -1, wounded = -1, dropped = -1, acted = -1, gone = -1;
            for (var i = 0; i < 900 && (i < 30 || scene.TurnPlaying); i++)
            {
                Frame(scene); var words = Words(scene); if (legion.Count > 0) { if (ran < 0) ran = i; Assert.That(legion.Count, Is.LessThanOrEqualTo(Legion.Most)); } else if (ran >= 0 && gone < 0) gone = i;
                if (named < 0 && words.Contains("Soldados −10")) named = i; if (wounded < 0 && words.Contains("-10")) wounded = i; if (dropped < 0 && scene.TurnPlaying && Bar(scene, foe) == hp - 10) dropped = i;
                if (acted < 0 && scene.TurnPlaying && (bool)typeof(CombatScene).GetProperty("SomebodyActs", F).GetValue(scene)) acted = i;
            }
            Assert.That(ran, Is.InRange(0, 5), "they set off at once"); foreach (var at in new[] { named, wounded, dropped }) Assert.That(at, Is.InRange(ran + 25, ran + 60), "the name, the number and the life, when the first sword comes down");
            Assert.That(acted, Is.GreaterThan(wounded + 10), "and only then does the enemy act"); Assert.That(gone, Is.GreaterThan(0), "nobody stays on the screen");
            var entry = scene.Log.Entries.Single(e => e.Title == "Soldados" && e.Targets.Length > 0); Assert.That((entry.Targets.Single().Hp, entry.Targets.Single().Name), Is.EqualTo(((Big)10, foe.Definition.Name)));
        }

        [Test] public void AFewAreDrawnHoweverManySheLeads()
        {
            Assert.That(Legion.Drawn(new Big[] { 3, 1 }, 6), Is.EqualTo(new[] { 3, 1 }), "all of them, while they are few"); Assert.That(Legion.Drawn(new Big[] { 100, 1 }, 6), Is.EqualTo(new[] { 5, 1 })); Assert.That(Legion.Drawn(new Big[] { 40, 40, 40 }, 6), Is.EqualTo(new[] { 2, 2, 2 }));
            Assert.That(Legion.Drawn(new Big[] { Ten(40), 7, 7 }, 4), Is.EqualTo(new[] { 2, 1, 1 })); Assert.That(Legion.Drawn(new Big[0], 6), Is.Empty);
            foreach (var small in new[] { false, true })
                foreach (var soldiers in new Big[] { 7, 500, Ten(40) })
                {
                    Device.Small = small; var s = Fight(soldiers, new string[0], Foe("golem", 0, 90), Foe("golem", 1, 90), Foe("golem", 2, 90)); Captains(s, 40); var scene = Scene(s); var legion = Get<Legion>(scene, "legion"); scene.HandleEvent(new InputEvent(EventType.KeyDown, key: Key.E)); var most = 0;
                    for (var i = 0; i < 1200 && (i < 60 || scene.TurnPlaying); i++) { Frame(scene); most = Math.Max(most, legion.Count); }
                    Assert.That(most, Is.InRange(1, 2 * (small ? Legion.MostOnAPhone : Legion.Most)), "Soldados and Capitanes, " + soldiers);
                }
        }

        [Test] public void TheyRunForTheCardsToo()
        {
            foreach (var (id, chroma) in new[] { ("wr_a_la_carga", ChromaKind.None), ("wr_a_la_carga", ChromaKind.Golden), ("wr_todos_a_una", ChromaKind.None) })
            {
                var foe = Foe("golem", 0, 900); var s = Fight(5, new[] { id }, foe); var k = s.Hand.ToList().FindIndex(c => c.Id == id); if (chroma != ChromaKind.None) Get<List<CardDefinition>>(s, "hand")[k] = s.Hand[k].WithChroma(chroma); var scene = Scene(s); var legion = Get<Legion>(scene, "legion");
                typeof(CombatScene).GetMethod("DoPlayCard", F).Invoke(scene, new object[] { k, (int?)0 }); var charges = 0; var before = 0; var said = new HashSet<string>(); for (var i = 0; i < 300; i++) { Frame(scene); if (legion.Count > before) charges++; before = legion.Count; foreach (var w in Words(scene)) said.Add(w); }
                Assert.That(charges, Is.EqualTo(chroma == ChromaKind.None ? 1 : s.LastPlay.Casts), id + " " + chroma); Assert.That(said.Any(w => w.StartsWith("Soldados −")), Is.True, id); Assert.That(legion.Count, Is.Zero); Assert.That(Bar(scene, foe), Is.EqualTo(foe.Hp), "the bar ends where the rules do");
            }
        }

        [Test] public void TheOneThatStopsABlowFallsWhenItLands()
        {
            var s = Fight(3, new string[0], Foe("cuervo", 0, 200), Foe("rata", 1, 200)); var scene = Scene(s); var legion = Get<Legion>(scene, "legion"); scene.HandleEvent(new InputEvent(EventType.KeyDown, key: Key.E)); var had = 3; var fell = 0; var blow = -1; var told = -1; var falling = Get<IList>(legion, "runners");
            for (var i = 0; i < 1200 && (i < 30 || scene.TurnPlaying); i++)
            {
                Frame(scene); var shown = Get<TurnFrame>(scene, "shownFrame"); if (shown == null) continue; var left = shown.Hero[StatusKind.Soldiers].Count(); if (left < had) { fell += had - left; had = left; if (blow < 0) blow = i; }
                if (told < 0 && Words(scene).Contains("Cae un Soldado")) told = i; if (told == i) Assert.That(falling.Cast<object>().Any(r => (bool)r.GetType().GetField("Falls").GetValue(r)), Is.True, "he is seen to fall");
            }
            Assert.That(fell, Is.GreaterThan(0)); Assert.That(told, Is.InRange(blow - 1, blow + 2), "with the blow he takes, not as the turn begins"); Assert.That(Get<int>(scene, "fallenTold"), Is.Zero);
        }

        [Test] public void TheirSheetIsSmallAndWhole()
        {
            var meta = Json.Obj(Json.Parse(new FileAssets().ReadText("Heroes/legion_sheet"))); var (w, h) = Clips.PngSize("Heroes/legion_sheet"); int cw = Json.Int(meta.Get("cell_w")), ch = Json.Int(meta.Get("cell_h")); var clips = Json.Obj(meta.Get("animations"));
            Assert.That(clips.Keys, Is.EquivalentTo(new[] { "soldier_run", "soldier_attack", "soldier_fall", "captain_run", "captain_attack" })); Assert.That(h, Is.EqualTo(ch * clips.Count)); Assert.That(w * h, Is.LessThan(512 * 512), "one small picture for a whole army");
            foreach (var clip in clips.Values.Select(Json.Obj)) Assert.That(Json.Int(clip.Get("frames")) * cw, Is.LessThanOrEqualTo(w));
        }

        // ------------------------------------------------------------------ the map

        [Test] public void NothingPopsUpOverTheMapAndTheLegendExplainsIt()
        {
            var g = Game(); foreach (var touch in new[] { false, true })
            {
                Device.Touch = touch; Tooltip.Hush = false; var map = new MapScene(g, new RunState(HeroKind.Warrior, 5, EnemyRoster.Expanded)); void Draw() { Tooltip.Shown = null; g.Canvas.BeginFrame(); map.Draw(g.Canvas); g.Canvas.EndFrame(); } Draw(); var run = Get<RunState>(map, "run");
                foreach (var node in run.Map.Nodes) { var r = map.RoomRect(node.Id).Value; map.HandleEvent(new InputEvent(EventType.MouseMove, r.CenterX, r.CenterY)); Draw(); Assert.That(Tooltip.Shown, Is.Null, node.Id); Assert.That(map.TapKey(r.CenterX, r.CenterY), Is.Null, "one tap goes in"); }
                Assert.That(map.LegendRows.Count, Is.EqualTo(map.LegendKinds().Count)); foreach (var (kind, r) in map.LegendRows.ToList()) { map.HandleEvent(new InputEvent(EventType.MouseMove, r.CenterX, r.CenterY)); Draw(); if (touch) Assert.That(Tooltip.Shown, Does.Contain(MapScene.Labels[kind])); Assert.That(map.TapKey(r.CenterX, r.CenterY), Is.EqualTo("legend:" + kind)); }
            }
        }

        [Test] public void AFingerBesideARoomGoesIntoIt()
        {
            var g = Game(); var run = new RunState(HeroKind.Warrior, 5, EnemyRoster.Expanded); var map = new MapScene(g, run); g.Canvas.BeginFrame(); map.Draw(g.Canvas); g.Canvas.EndFrame(); var node = run.Map.AvailableNodes().First(); var r = map.RoomRect(node.Id).Value; var y = r.Bottom + 12;
            map.HandleEvent(new InputEvent(EventType.MouseDown, r.CenterX, y, 1)); Assert.That(map.SelectedNode, Is.Null, "the mouse is exact"); Device.Touch = true; map.HandleEvent(new InputEvent(EventType.MouseDown, r.CenterX, y, 1)); Assert.That(map.SelectedNode, Is.SameAs(node));
        }
    }
}
