using System;
using System.Collections.Generic;
using System.Linq;
using LastWish.Domain;
using LastWish.Presentation;
using NUnit.Framework;

namespace LastWish.Tests
{
    /// <summary>User, 2026-12-25: «quiero que armes los fondos de los diferentes pisos para que haya variedad, pero que haya diferentes formas, o sea que en los pisos infinitos vaya cambiando […] que no se repitan»; and on 2026-12-28: «que los fondos sean una vez por piso […] que dure todo el piso y ya».</summary>
    public sealed class PlacesTests
    {
        private sealed class Recorder : IRenderBackend, ITextureStreaming
        {
            private readonly NullRender render = new NullRender(); public readonly Dictionary<string, (int w, int h, Rgba[] px)> Painted = new Dictionary<string, (int, int, Rgba[])>(); public readonly List<(string part, Blend blend, float x, float y, float u, float v)> Quads = new List<(string, Blend, float, float, float, float)>();
            public Tex WhiteTexture => render.WhiteTexture; public Tex LoadTexture(string key) => render.LoadTexture(key); public bool Request(string key) => true; public void Unload(string key) => Painted.Remove(key);
            public Tex CreateTexture(string key, int width, int height, Rgba[] pixels, bool smooth = false) { if (key.StartsWith("place_")) Painted[key] = (width, height, pixels); return render.CreateTexture(key, width, height, pixels, smooth); }
            public void BeginFrame() { }
            public void Quad(Tex tex, float u0, float v0, float u1, float v1, float x0, float y0, float x1, float y1, float x2, float y2, float x3, float y3, Rgba color, Blend blend) => Quads.Add((tex?.Key == null ? null : tex.Key.Substring(tex.Key.LastIndexOf('_') + 1), blend, x0, y0, u0, v0));
            public void Triangle(float x0, float y0, float x1, float y1, float x2, float y2, Rgba color, Blend blend) { }
            public void TexTriangle(Tex tex, float x0, float y0, float u0, float v0, float x1, float y1, float u1, float v1, float x2, float y2, float u2, float v2, Rgba color, Blend blend) { }
            public Tex CreateTarget(string key, int width, int height) => render.CreateTarget(key, width, height);
            public void ReleaseTarget(Tex target) { }
            public void BeginTarget(Tex target) { }
            public void EndTarget() { }
            public void SetClip(RectF? clip) { }
            public void EndFrame() { }
            public Rgba[] Part(string name) => Painted.Single(p => p.Key.EndsWith("_" + name)).Value.px;
        }

        private static Art art; private static Recorder render;
        [SetUp] public void Load() { if (art == null) { render = new Recorder(); art = new Art(render, new FileAssets()); art.LoadCore(); } render.Painted.Clear(); render.Quads.Clear(); }
        [TearDown] public void Reset() => Tuning.Reset();
        private static readonly Place[] Every = (Place[])Enum.GetValues(typeof(Place));
        private static Rgba[] Paint(PlacePlan plan, out Rgba[] sky) { render.Painted.Clear(); var b = new PlaceBackdrop(art, plan); var room = render.Part("room"); sky = render.Part("sky"); b.Release(); Assert.That(render.Painted, Is.Empty, "nothing of it stays"); return room; }
        private static double Apart(Rgba[] a, Rgba[] b) { var n = 0; for (var i = 0; i < a.Length; i++) if (Math.Abs(a[i].R - b[i].R) + Math.Abs(a[i].G - b[i].G) + Math.Abs(a[i].B - b[i].B) + Math.Abs(a[i].A - b[i].A) > 24) n++; return n / (double)a.Length; }

        // ------------------------------------------------------------------ which place is each floor

        [Test] public void TheEndlessFloorsNeverStopChanging()
        {
            foreach (var seed in new long[] { 1, 5, 42, 990017, 123456789012 })
            {
                var floors = Enumerable.Range(1, 120).Select(f => Places.Of(seed, f)).ToArray(); Assert.That(floors.Take(4).Select(f => f.place), Is.EqualTo(new[] { Place.Crypt, Place.Cistern, Place.Citadel, Place.Forge }), "where their enemies live");
                for (var i = 1; i < floors.Length; i++) Assert.That(floors[i].place, Is.Not.EqualTo(floors[i - 1].place), seed + " floor " + (i + 1)); Assert.That(floors.Skip(4).Take(20).Select(f => f.place).Distinct().Count(), Is.EqualTo(20)); Assert.That(floors.Take(24).Select(f => f.place).Distinct().Count(), Is.EqualTo(24), "twenty new places before the first one comes back");
                foreach (var odd in new[] { 0, 1 }) foreach (var round in floors.Skip(4).Where((f, i) => i % 2 == odd).GroupBy(f => f.lap)) Assert.That(round.Select(f => f.place).Distinct().Count(), Is.EqualTo(round.Count()), "a place never comes twice in the same round");
                Assert.That(floors.Select(f => f.place).Distinct().Count(), Is.EqualTo(Places.Kinds)); Assert.That(Places.Of(seed, 77), Is.EqualTo(Places.Of(seed, 77)));
            }
            Assert.That(Enumerable.Range(0, 40).Select(s => Places.Of(s, 5).place).Distinct().Count(), Is.GreaterThan(4), "and each run has its own order");
        }

        [Test] public void APlaceComesBackTransformed()
        {
            var seen = new Dictionary<Place, PlacePlan>(); for (var f = 1; f <= 60; f++)
            {
                var plan = Places.Floor(42, f); if (plan.Lap > 0) Assert.That(plan.Twist, Is.Not.EqualTo(Twist.None), plan.ToString()); if (plan.Twist != Twist.None) Assert.That(Places.TwistsOf(plan.Place), Does.Contain(plan.Twist));
                if (seen.TryGetValue(plan.Place, out var before) && plan.Lap > 0) { Assert.That(plan.Seed, Is.Not.EqualTo(before.Seed)); Assert.That(plan.Twist, Is.Not.EqualTo(before.Twist), plan.ToString()); Assert.That(plan.Mood, Is.Not.EqualTo(before.Mood)); } seen[plan.Place] = plan;
            }
            var first = Places.Floor(42, 5); var back = Enumerable.Range(6, 60).Select(f => Places.Floor(42, f)).First(p => p.Place == first.Place); Assert.That(Apart(Paint(first, out _), Paint(back, out _)), Is.GreaterThan(0.6), "nobody would take one for the other");
        }

        [Test] public void ChanceReachesEveryFloor()
        {
            foreach (var floor in new[] { 1, 2, 3, 4, 5, 6, 9 })
            {
                var rooms = Enumerable.Range(0, 300).Select(s => Places.Floor(s * 7919L + 3, floor)).ToList(); Assert.That(rooms.Select(r => (r.Place, r.Twist, r.Form, r.Hall)).Distinct().Count(), Is.GreaterThan(floor <= 4 ? 18 : 60), "floor " + floor);
                Assert.That(rooms.Count(r => r.Twist != Twist.None) / 300.0, Is.InRange(floor <= 4 ? 0.24 : 0.4, floor <= 4 ? 0.44 : 0.72)); Assert.That(rooms.Count(r => Math.Abs(r.Mood.hue) > 16) / 300.0, Is.InRange(0.18, floor == 2 ? 0.95 : 0.72), "water has the colour of its depth, the others their own"); Assert.That(rooms.Select(r => r.Hall ? PlacePlan.Forms : r.Form).Distinct().Count(), Is.EqualTo(PlacePlan.Forms + 1), "the four rooms of a place and its great hall");
            }
        }

        /// <summary>«Agrega más lugares y más variantes, que llegue a millones», «tonos y eso».</summary>
        [Test] public void EverythingIsDrawnApart()
        {
            Assert.That(Every.Length, Is.EqualTo(28)); Assert.That(Places.Kinds, Is.EqualTo(28)); Assert.That(Places.Combinations, Is.GreaterThan(100_000_000L));
            var rooms = Enumerable.Range(0, 4000).Select(i => Places.Floor(i * 7919L + 3, 1 + i % 40)).ToList(); foreach (Hour h in Enum.GetValues(typeof(Hour))) Assert.That(rooms.Count(r => r.Hour == h), Is.GreaterThan(100), h.ToString()); foreach (Weather w in Enum.GetValues(typeof(Weather))) Assert.That(rooms.Count(r => r.Weather == w), Is.GreaterThan(60), w.ToString());
            foreach (Landmark l in Enum.GetValues(typeof(Landmark))) Assert.That(rooms.Count(r => r.Landmark == l), Is.GreaterThan(60), l.ToString()); foreach (Twist t in Enum.GetValues(typeof(Twist))) Assert.That(rooms.Count(r => r.Twist == t), Is.GreaterThan(60), t.ToString()); Assert.That(rooms.Select(r => (int)Math.Round(r.Mood.hue / (360.0 / 13))).Distinct().Count(), Is.EqualTo(13));
            Assert.That(rooms.All(r => r.Weather == Weather.Still || Places.WeathersOf(r.Place).Contains(r.Weather)), Is.True); Assert.That(rooms.Where(r => r.Second != Twist.None).All(r => Places.Together(r.Twist, r.Second) && Places.TwistsOf(r.Place).Contains(r.Second)), Is.True); Assert.That(rooms.Count(r => r.Second != Twist.None && r.Floor > 25), Is.GreaterThan(rooms.Count(r => r.Second != Twist.None && r.Floor <= 15) * 2), "the deeper, the more has happened");
            Assert.That(rooms.Select(r => (r.Place, r.Hall ? PlacePlan.Forms : r.Form, r.Twist, r.Second, r.Weather, r.Landmark, r.Hour, (int)r.Mood.hue / 14)).Distinct().Count(), Is.GreaterThan(3950), "of four thousand floors hardly any share even what can be named");
            for (var seed = 0; seed < 20; seed++) Assert.That(Enumerable.Range(1, 24).Select(f => Places.Floor(seed, f).Landmark).Where(l => l != Landmark.None).GroupBy(l => l).All(g => g.Count() == 1), Is.True, "nothing great comes back in twenty-four floors");
        }

        [Test] public void EachThingChangesThePicture()
        {
            PlacePlan Plan(Twist a = Twist.None, Twist b = Twist.None, Weather w = Weather.Still, Landmark l = Landmark.None, Hour h = Hour.Natural, float hue = 0) => new PlacePlan(Place.Prison, 77, 9, 1, 1, false, (hue, 1, 1), a, b, w, l, h); int moving; Rgba[] Look(PlacePlan p) { render.Painted.Clear(); var b = new PlaceBackdrop(art, p); var room = render.Part("room"); moving = b.PieceCount * 1000 + b.ParticleCount; for (var i = 0; i < 60; i++) b.Update(1 / 30f); moving = b.PieceCount * 1000 + b.ParticleCount; b.Release(); return room; }
            var plain = Look(Plan()); var still = moving; foreach (Twist t in Enum.GetValues(typeof(Twist))) if (t != Twist.None) { var one = Look(Plan(t)); Assert.That(Apart(one, plain), Is.GreaterThan(0.006), t.ToString()); var with = t == Twist.Webbed ? Twist.Haunted : Twist.Webbed; Assert.That(Apart(Look(Plan(t, with)), one), Is.GreaterThan(0.006), t + " and " + with); }
            foreach (Landmark l in Enum.GetValues(typeof(Landmark))) if (l != Landmark.None) { var room = Look(Plan(l: l)); Assert.That(Apart(room, plain), Is.GreaterThan(moving == still ? 0.004 : 0.001), l.ToString()); } foreach (Weather w in Enum.GetValues(typeof(Weather))) if (w != Weather.Still) { var room = Look(Plan(w: w)); Assert.That(moving != still || Apart(room, plain) > 0.02, Is.True, w.ToString()); }
            foreach (Hour h in Enum.GetValues(typeof(Hour))) if (h != Hour.Natural) Assert.That(Apart(Look(Plan(h: h)), plain), Is.GreaterThan(h == Hour.Vivid ? 0.05 : 0.12), h.ToString()); Assert.That(Apart(Look(Plan(hue: 120)), plain), Is.GreaterThan(0.2));
        }

        /// <summary>«Que los fondos sean una vez por piso […] y no esté cambiando, porque se hace un poquito pesado […] que dure todo el piso y ya».</summary>
        [Test] public void AFloorIsOnePlaceFromItsFirstRoomToItsBoss()
        {
            var run = new RunState(HeroKind.Mage, 42, EnemyRoster.Expanded); string fights = null, others = null;
            foreach (var node in run.Map.Nodes) { var plan = Places.For(run, node).ToString(); if (Places.IsFight(node.Kind)) { if (fights == null) fights = plan; Assert.That(plan, Is.EqualTo(fights), node.Id); } else { if (others == null) others = plan; Assert.That(plan, Is.EqualTo(others), node.Id); } }
            Assert.That(run.Map.Nodes.Any(n => n.Kind == RoomKind.Boss), Is.True); Assert.That(others, Is.Not.Null);
            for (var f = 1; f <= 30; f++)
            {
                PlacePlan fight = Places.Floor(42, f), other = Places.Floor(42, f, quiet: true); Assert.That(other.Landmark, Is.EqualTo(Landmark.None), "the shop and the events have their own things in the middle");
                Assert.That((other.Place, other.Seed, other.Form, other.Hall, other.Twist, other.Second, other.Weather, other.Hour, other.Mood), Is.EqualTo((fight.Place, fight.Seed, fight.Form, fight.Hall, fight.Twist, fight.Second, fight.Weather, fight.Hour, fight.Mood)));
                if (f % 6 == 0) Assert.That(Apart(Paint(fight, out _), Paint(other, out _)), Is.LessThan(0.08), "floor " + f + ": the same room, without what stands in the middle of its fights");
            }
            var seeds = new HashSet<ulong>(); for (var f = 1; f <= 60; f++) Assert.That(seeds.Add(Places.Floor(42, f).Seed), Is.True); foreach (var f in new[] { 1, 3, 5, 8 }) Assert.That(Apart(Paint(Places.Floor(42, f), out _), Paint(Places.Floor(42, f + 1), out _)), Is.GreaterThan(0.3), "and the next one is another");
        }

        // ------------------------------------------------------------------ how they are painted

        [Test] public void EveryRoomIsWholeAndQuietBehindTheWords()
        {
            var many = 0; foreach (var place in Every) for (var form = 0; form <= PlacePlan.Forms; form++)
            {
                many++; var of = Places.TwistsOf(place); var weathers = Places.WeathersOf(place); var plan = new PlacePlan(place, (ulong)(form * 977 + (int)place * 31 + 5), 5, 0, form, form == PlacePlan.Forms, (many * 47 % 360 - 180, 1, 1), form == 0 ? Twist.None : of[many % of.Count], Twist.None, weathers[many % weathers.Count], (Landmark)(many % 25), (Hour)(many % 10)); var room = Paint(plan, out var sky); double words = 0; var n = 0;
                for (var y = 28; y < 232; y++) for (var x = 0; x < 640; x++) { var c = room[y * 640 + x]; if (c.A == 0) { Assert.That(y, Is.LessThan(140), plan + " a hole in the floor"); c = sky[y * 640 + x]; Assert.That(c.A, Is.EqualTo(255), plan + " a hole with nothing behind"); } if (x >= 396 && y >= 34 && y < 62) { words += c.R * 0.3 + c.G * 0.59 + c.B * 0.11; n++; } }
                Assert.That(words / n, Is.LessThan(74), plan + ": the names of the enemies are read over it");
            }
        }

        [Test] public void TheSameSeedPaintsTheSameRoomAndOnlyTimeMovesIt()
        {
            var canvas = new Canvas(render); List<(string, Blend, float, float, float, float)> Frame(PlaceBackdrop b) { render.Quads.Clear(); canvas.BeginFrame(); b.Draw(canvas); canvas.EndFrame(); return render.Quads.ToList(); }
            foreach (var place in Every)
            {
                var plan = new PlacePlan(place, 99, 6, 1, (int)place, false, (40, 1, 1), Places.TwistsOf(place)[(int)place % 8], Twist.None, Places.WeathersOf(place)[(int)place % 5], (Landmark)(1 + (int)place % 24), (Hour)((int)place % 10)); var a = new PlaceBackdrop(art, plan); var one = render.Part("room"); render.Painted.Clear(); for (var k = 0; k < 9; k++) Places.Ahead(new PlacePlan(Place.Astral, (ulong)k + 5000)); var b = new PlaceBackdrop(art, plan); Assert.That(render.Part("room"), Is.EqualTo(one), place + ": painted again, the same");
                for (var i = 0; i < 40; i++) { a.Update(1 / 30f); b.Update(1 / 30f); } var fa = Frame(a); Assert.That(fa, Is.EqualTo(Frame(b)), place.ToString()); Assert.That(fa.All(q => q.Item3 % 2 == 0 && q.Item4 % 2 == 0), Is.True, place + ": whole native pixels"); Assert.That(a.PieceCount + a.ParticleCount, Is.GreaterThan(8), place + " is alive");
                int sky = fa.FindIndex(q => q.Item1 == "sky"), room = fa.FindIndex(q => q.Item1 == "room"), halo = fa.FindIndex(q => q.Item1 == "halo"); Assert.That(sky < room && room < halo, Is.True); Assert.That(fa[halo].Item2, Is.EqualTo(Blend.Add)); a.Update(0.7f); Assert.That(Frame(a), Is.Not.EqualTo(fa), place + " moves"); render.Painted.Clear();
            }
        }

        [Test] public void AFightIsInItsRoomAndLetsItGo()
        {
            var data = new GameData(new FileAssets()); var game = new GameContext(new Canvas(render), art, new SoundPlayer(null), new Preferences(), null) { Data = data }; var m = new SceneManager(game, new MainMenuScene(game, false, false)); var run = new RunState(HeroKind.Rogue, 7, EnemyRoster.Expanded); m.StartRun(run); m.Update(0.02f);
            ((MapScene)m.Top).SelectedNode = run.Map.AvailableNodes().First(n => n.Kind == RoomKind.Combat); m.Update(0.02f); Assert.That(m.Top, Is.InstanceOf<CombatScene>()); for (var i = 0; i < 5; i++) { m.Update(0.02f); game.Canvas.BeginFrame(); m.Draw(game.Canvas); game.Canvas.EndFrame(); }
            var plan = Places.For(run, run.CurrentRoom); Assert.That(plan.Place, Is.EqualTo(Place.Crypt)); Assert.That(Places.IsDrawnCrypt(plan), Is.False, "this run paints its crypt"); Assert.That(render.Painted.Count, Is.EqualTo(4)); m.Pop(); Assert.That(render.Painted, Is.Empty, "its textures go with it");
            var shop = new ShopScene(game, run); Assert.That(render.Painted.Values.Max(p => p.h), Is.GreaterThanOrEqualTo(360), "the other rooms of the floor fill the screen"); shop.Closed(); Assert.That(render.Painted, Is.Empty);
            Assert.That(Enumerable.Range(0, 200).Count(s => Places.IsDrawnCrypt(Places.Floor(s, 1))), Is.InRange(25, 80), "the crypt drawn by hand is the first floor of some runs"); Assert.That(Enumerable.Range(0, 200).Any(s => Places.IsDrawnCrypt(Places.Floor(s, 2))), Is.False);
            var drawn = Enumerable.Range(0, 200).First(s => Places.IsDrawnCrypt(Places.Floor(s, 1))); run = new RunState(HeroKind.Rogue, drawn, EnemyRoster.Expanded); run.EnterRoom(run.Map.AvailableNodes().First().Id); Assert.That(Backdrops.ForFight(art, Places.For(run, run.CurrentRoom)), Is.InstanceOf<CryptBackdrop>()); Assert.That(Backdrops.ForRoom(art, run, 1), Is.InstanceOf<CryptBackdrop>(), "and then it is in all its rooms");
        }
    }
}
