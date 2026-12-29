using System;
using System.Collections.Generic;
using System.IO;
using System.Linq;
using LastWish.Domain;
using LastWish.Presentation;
using NUnit.Framework;
using static LastWish.Tests.Floor1Kit;

namespace LastWish.Tests
{
    /// <summary>The crowd (user, 2026-12-28: «hay que llegar yo creo que a unos 400»): the enemies written in Tools/SpriteEnemies/roster.json that already have a drawing of their own (the rest wait for theirs: he does not want them made of shared pieces), the ten rules only they have, where they come out and all of them on the screen.</summary>
    public sealed class CrowdTests
    {
        [SetUp] public void ResetTuning() => Tuning.Reset();
        [TearDown] public void RestoreTuning() => Tuning.Reset();

        private static IReadOnlyList<EnemyDefinition> All => EnemyCatalog.CrowdDefinitions;
        private static EnemyProfile Of(string ai) => EnemyCatalog.Profile(ai);
        private static int Home(string ai) => Of(ai).MinFloor;
        private static EnemyState Foe(string ai, int floor = 1) => EnemyCatalog.Create(ai, floor, ai);
        private static CardDefinition Skill(int block = 0, int cost = 0) => new CardDefinition("skill", "Maña", cost, 0, block);
        private static List<CardDefinition> Deck(params CardDefinition[] cards) => Enumerable.Range(0, 30).Select(i => cards[i % cards.Length].Copy()).ToList();
        private static CombatState Against(EnemyState foe, params CardDefinition[] cards) => Fight(new[] { foe }, Deck(cards.Length > 0 ? cards : new[] { Skill() }));
        private static PlayResult Play(CombatState s, string id) { var i = IndexOf(s, id); Assert.That(i, Is.GreaterThanOrEqualTo(0), id); Assert.That(s.Play(i, s.SelectedEnemy).Success, Is.True, id); return s.LastPlay; }
        /// <summary>The rule of somebody who is still in the roster without a drawing: its test wakes up the day it gets one.</summary>
        private static void Waits(params string[] ais) { foreach (var ai in ais) if (All.All(d => d.Ai != ai)) Assert.Ignore(ai + " is still without a drawing"); }
        private static Big Has(EnemyState e, StatusKind kind) => e.Statuses[kind];
        /// <summary>One of them with only that rule on, and nothing else that would get in the way.</summary>
        private static EnemyState With(string ai, StatusKind kind, int n) { var e = Foe(ai); foreach (var k in e.Statuses.Active.ToList()) e.Statuses.Remove(k); e.Statuses.Add(kind, n); return e; }
        private sealed class Purse : IGoldPurse
        {
            public Big Gold { get; private set; } public Purse(int gold) { Gold = gold; }
            public bool Spend(Big amount) { if (amount < 0 || amount > Gold) return false; Gold -= amount; return true; }
            public Big GainGold(Big amount) { Gold += amount; return 0; }
        }

        // ------------------------------------------------------------------ who they are

        [Test] public void NobodyComesInWithoutADrawingOfItsOwn()
        {
            var tools = Path.GetDirectoryName(RepoFile("Tools/SpriteEnemies/kit.py")); foreach (var d in All) { Assert.That(File.Exists(Path.Combine(tools, d.Ai + ".sprite")), Is.True, d.Ai); Assert.That(File.Exists(Path.Combine(tools, d.Ai + ".py")), Is.True, d.Ai + " has its own file, not a shared one"); }
            var everyone = EnemyCatalog.AllDefinitions.ToList(); Assert.That(everyone.Count, Is.EqualTo(129 + All.Count)); Assert.That(EnemyCatalog.AllGroups.Select(g => g.Key).Concat(EnemyCatalog.Pairs.Select(p => p.Key)).Distinct().Count(), Is.EqualTo(EnemyCatalog.AllGroups.Count() + EnemyCatalog.Pairs.Count), "no key twice");
            Assert.That(everyone.Select(d => d.Ai).Distinct().Count(), Is.EqualTo(everyone.Count)); Assert.That(everyone.Select(d => d.Name.ToLowerInvariant()).Distinct().Count(), Is.EqualTo(everyone.Count), "no name twice"); Assert.That(everyone.Select(d => d.AssetId).Distinct().Count(), Is.EqualTo(everyone.Count));
        }

        [Test] public void TheirWordsAreTheirOwnAndWellWritten()
        {
            var taken = new HashSet<string>(RunContent.Cards.Select(c => c.Name)); var names = EnemyCatalog.CrowdStatusNames; Assert.That(names.Count, Is.EqualTo(10));
            var others = EnemyCatalog.HordeStatusNames.Concat(EnemyCatalog.ExpansionStatusNames).Concat(EnemyCatalog.Floor2StatusNames).Concat(EnemyCatalog.Floor3StatusNames).Concat(EnemyCatalog.Floor4StatusNames).Concat(EnemyCatalog.VarietyStatusNames).Select(p => p.Value).ToList();
            foreach (var n in names.Values) Assert.That(taken.Contains(n) || others.Contains(n), Is.False, n);
            foreach (var d in All)
            {
                var p = Of(d.Ai); Assert.That(taken, Does.Not.Contain(d.Name)); Assert.That(p.Title, Does.EndWith(".").Or.EndWith("?").Or.EndWith("!"), d.Ai); Assert.That(string.IsNullOrEmpty(p.Identity), Is.EqualTo(d.Boss), d.Ai);
                foreach (var line in p.Mechanics) Assert.That(line, Does.Not.Contain("{").And.EndWith("."), d.Ai);
                foreach (var floor in new[] { Math.Max(1, p.MinFloor), 7 })
                {
                    var e = Foe(d.Ai, floor);
                    for (var i = 0; i < 14; i++)
                    {
                        var says = e.Intent.Description; Assert.That(says.Trim(), Is.Not.Empty, d.Ai + " " + e.Intent.Id); Assert.That(says, Does.Not.Contain("  ").And.Not.Contain("{").And.Not.Contain(" .").And.Not.Contain(",."), d.Ai + " " + e.Intent.Id);
                        Assert.That(e.Intent.Name, Is.Not.Empty); if (i == 6) e.LoseHp(e.MaxHp * 3 / 5); e.Plan(new StatusSet(), new[] { e });
                    }
                }
            }
        }

        [Test] public void EveryOneOnlyDoesWhatItsPanelKnowsAndABossChangesHalfway()
        {
            foreach (var d in All)
                foreach (var hurt in new[] { false, true })
                {
                    var e = Foe(d.Ai, 6); if (hurt) e.LoseHp(e.MaxHp * 3 / 5); var said = Trace(e, new[] { e }, 16); foreach (var id in said) Assert.That(Of(d.Ai).Moves, Does.Contain(id), d.Ai);
                    Assert.That((Of(d.Ai).HasPhase, e.PhaseTwo()), Is.EqualTo((d.Boss, hurt && d.Boss)), d.Ai); if (!hurt) Assert.That(said.Distinct().Count(), Is.GreaterThanOrEqualTo(Of(d.Ai).StartStatuses.Any(s => s.Kind == StatusKind.Slumber || s.Kind == StatusKind.Shut) ? 1 : 2), d.Ai);
                }
        }

        [Test] public void EveryAttackHurtsAndTheirNumbersGrowWithTheFloor()
        {
            foreach (var d in All)
                foreach (var (low, high) in new[] { (5, 9), (30, 200) })
                {
                    var a = Foe(d.Ai, low); var b = Foe(d.Ai, high); Assert.That(b.MaxHp, Is.GreaterThan(a.MaxHp * 2), d.Ai); var struck = false;
                    for (var i = 0; i < 8; i++)
                    {
                        if (a.Intent.Kind == IntentKind.Attack && b.Intent.Id == a.Intent.Id) { struck = true; Assert.That(b.Intent.Value, Is.GreaterThan(a.Intent.Value), d.Ai + " " + a.Intent.Id); }
                        foreach (var e in new[] { a, b }) { e.Statuses.Remove(StatusKind.Slumber); if (Has(e, StatusKind.Countdown) > 1) e.Statuses.Tick(StatusKind.Countdown); e.Plan(new StatusSet(), new[] { e }); }
                    }
                    Assert.That(struck || Of(d.Ai).Mechanics.Any(m => m.StartsWith("Nunca se sabe")), Is.True, d.Ai);
                }
        }

        // ------------------------------------------------------------------ what only they do

        [Test] public void ManiaLooksAtWhetherTheCardsWereEven()
        {
            var foe = With("sacristan", StatusKind.Quirk, 2); var s = Against(foe, Skill()); Play(s, "skill"); s.EndTurn(); Assert.That(Has(foe, StatusKind.Strength), Is.EqualTo((Big)0), "one card");
            Play(s, "skill"); Play(s, "skill"); s.EndTurn(); Assert.That(Has(foe, StatusKind.Strength), Is.EqualTo((Big)2), "two"); Assert.That(s.EnemyLog[0].QuirkStrength, Is.EqualTo((Big)2));
        }

        [Test] public void GulaEatsTheFreeCardsAndEnvidiaTheDearOnes()
        {
            var glutton = With("gusano_tumba", StatusKind.Gluttony, 4); glutton.LoseHp(20); var s = Against(glutton, Skill(), Skill(0, 1)); var was = glutton.Hp;
            var free = Enumerable.Range(0, s.Hand.Count).First(i => s.Hand[i].Cost == 0); s.Play(free, 0); Assert.That((glutton.Hp, s.LastPlay.Fed[glutton.Id]), Is.EqualTo((was + 4, (Big)4)));
            s.Play(Enumerable.Range(0, s.Hand.Count).First(i => s.Hand[i].Cost == 1), 0); Assert.That(glutton.Hp, Is.EqualTo(was + 4), "she paid for this one");
            var envious = With("caracol", StatusKind.Envy, 5); s = Against(envious, Skill(0, 1), Skill(0, 2)); s.Play(Enumerable.Range(0, s.Hand.Count).First(i => s.Hand[i].Cost == 1), 0); Assert.That(envious.Block, Is.EqualTo((Big)0));
            s.Play(Enumerable.Range(0, s.Hand.Count).First(i => s.Hand[i].Cost == 2), 0); Assert.That((envious.Block, s.LastPlay.Envied[envious.Id]), Is.EqualTo(((Big)5, (Big)5)));
        }

        /// <summary>The Guerrera adds 4 of her own to every Ataque of these tests.</summary>
        [Test] public void AThickHideOnlyFeelsTheHeavyBlowsAndACrackMakesThemWorse()
        {
            var foe = With("lapida_parlante", StatusKind.Thick, 5); var was = foe.Hp; var s = Against(foe, Hit(1), Hit(2, "hard")); Play(s, "hit"); Assert.That(foe.Hp, Is.EqualTo(was - 1)); Play(s, "hard"); Assert.That(foe.Hp, Is.EqualTo(was - 7));
            var glass = With("dama_blanca", StatusKind.Cracked, 3); was = glass.Hp; Play(Against(glass, Hit(4)), "hit"); Assert.That(glass.Hp, Is.EqualTo(was - 11));
        }

        [Test] public void TheFirstBlowOfEachTurnSlipsOff()
        {
            var foe = Foe("ajo_vil"); var was = foe.Hp; var s = Against(foe, Hit(3)); var r = Play(s, "hit"); Assert.That((foe.Hp, r.Parried[foe.Id], r.HeroHits.Count), Is.EqualTo((was, 1, 0)), "dodged, and it does not answer");
            Play(s, "hit"); Assert.That(foe.Hp, Is.EqualTo(was - 7)); s.EndTurn(); was = foe.Hp; Assert.That(Has(foe, StatusKind.Slippery), Is.EqualTo((Big)1)); Play(s, "hit"); Assert.That(foe.Hp, Is.EqualTo(was), "and again");
        }

        [Test] public void SomebodyAsleepWakesWithABlowOrWhenItIsTime()
        {
            Waits("oso"); var foe = Foe("oso", 3); foe.LoseHp(20); var hp = foe.Hp; var s = Against(foe, Skill(), Hit(1)); Assert.That(foe.Intent.Id, Is.EqualTo("oso_sleep")); s.EndTurn();
            Assert.That((foe.Intent.Id, Has(foe, StatusKind.Slumber), Has(foe, StatusKind.Strength), foe.Hp > hp), Is.EqualTo(("oso_sleep", (Big)2, (Big)1, true)), "it dreams");
            Play(s, "skill"); Assert.That(foe.Intent.Id, Is.EqualTo("oso_sleep")); var r = Play(s, "hit"); Assert.That((foe.Intent.Id, Has(foe, StatusKind.Slumber)), Is.EqualTo(("oso_a", (Big)0)), "and now it does not"); Assert.That(r.Ticks.Any(t => t.Item2 == StatusKind.Slumber), Is.True);
            var alone = Foe("oso", 3); s = Against(alone, Skill()); for (var i = 0; i < 3; i++) { Assert.That(alone.Intent.Id, Is.EqualTo("oso_sleep")); s.EndTurn(); } Assert.That((alone.Intent.Id, Has(alone, StatusKind.Strength)), Is.EqualTo(("oso_a", (Big)3)));
        }

        [Test] public void BreakingItsBlockSplashes()
        {
            var foe = With("caracol", StatusKind.Splinters, 6); foe.GainBlock(12); var s = Fight(new[] { foe }, Deck(Hit(4)), false); var hp = s.Hp; Play(s, "hit"); Assert.That(s.Hp, Is.EqualTo(hp)); var r = Play(s, "hit");
            Assert.That((s.Hp, foe.Block), Is.EqualTo((hp - 6, (Big)0))); Assert.That(r.HeroHits.Single().Item3, Is.EqualTo("splinters")); Play(s, "hit"); Assert.That(s.Hp, Is.EqualTo(hp - 6), "there was no block to break");
        }

        [Test] public void ItLooksAtTheCardsSheKeeps()
        {
            var foe = With("sacristan", StatusKind.Prying, 5); var s = Against(foe, Skill()); var left = s.Hand.Count; s.EndTurn(); Assert.That(s.EnemyLog[0].PryBlock, Is.EqualTo((Big)(5 * left))); Assert.That(foe.Block, Is.GreaterThanOrEqualTo((Big)(5 * left)));
        }

        [Test] public void TheOnesLeftFightForAMartyr()
        {
            Waits("portaestandarte", "yeti"); var fallen = Foe("portaestandarte", 3); var friend = EnemyCatalog.Create("yeti", 3, "friend"); var s = Fight(new[] { fallen, friend }, Deck(Huge())); s.SelectEnemy(0); Play(s, "huge");
            Assert.That(fallen.Alive, Is.False); Assert.That(Has(friend, StatusKind.Strength), Is.EqualTo((Big)4)); Assert.That(s.DeathEvents.SelectMany(e => e.Mourners).Single(), Is.EqualTo((friend.Id, (Big)4)));
        }

        [Test] public void TheOnesThatFlyFallAndClimbBack()
        {
            Waits("murcielago_diacono", "cuervo_madre"); var foe = Foe("murcielago_diacono"); var s = Against(foe, Hit(1)); for (var i = 0; i < 3; i++) Play(s, "hit"); Assert.That((Has(foe, StatusKind.Flight), foe.Intent.Id), Is.EqualTo(((Big)0, "stunned")));
            s.EndTurn(); Assert.That(foe.Intent.Id, Is.EqualTo("murcielago_diacono_fly")); s.EndTurn(); Assert.That(Has(foe, StatusKind.Flight), Is.EqualTo((Big)3));
            var boss = Foe("cuervo_madre"); s = Against(boss, Hit(1)); for (var turn = 0; turn < 2; turn++) { while (Has(boss, StatusKind.Flight) > 0) { if (IndexOf(s, "hit") < 0) s.EndTurn(); else Play(s, "hit"); } s.EndTurn(); Assert.That((boss.Intent.Id, boss.Intent.Kind), Is.EqualTo(("cuervo_madre_fly", IntentKind.Attack))); s.EndTurn(); Assert.That(Has(boss, StatusKind.Flight), Is.EqualTo((Big)(6 + 2 * turn)), "each time it costs more"); }
        }

        [Test] public void ACountFallsAndBeginsAgainAndABigBlowPutsItOff()
        {
            Waits("reloj_cuco"); var foe = Foe("reloj_cuco", 3); var s = Against(foe, Skill(), Hit(foe.MaxHp.Count(1000) / 2)); s.EndTurn(); s.EndTurn(); Assert.That((foe.Intent.Id, Has(foe, StatusKind.Countdown)), Is.EqualTo(("reloj_cuco_final", (Big)1)));
            Play(s, "hit"); Assert.That((foe.Intent.Id == "reloj_cuco_final", Has(foe, StatusKind.Countdown)), Is.EqualTo((false, (Big)2)), "pushed back"); s.EndTurn(); Assert.That(foe.Intent.Id, Is.EqualTo("reloj_cuco_final")); s.EndTurn(); Assert.That(Has(foe, StatusKind.Countdown), Is.EqualTo((Big)3), "and once more");
        }

        [Test] public void TheyBorrowTheRulesOfTheOnesTheyTakeAfter()
        {
            Waits("contrabandista", "reno", "marioneta_libre", "rana_cantora"); var box = Foe("contrabandista", 2); Assert.That(box.HidesIntent, Is.True); var s = Against(box, Hit(1)); Play(s, "hit"); Assert.That(box.HidesIntent, Is.False); s.EndTurn(); Assert.That(box.HidesIntent, Is.True, "closed again");
            var runner = Foe("reno", 3); s = Fight(new[] { runner }, Deck(Guard(200)), false); Assert.That(Has(runner, StatusKind.Inertia), Is.EqualTo((Big)2)); Play(s, "guard"); s.EndTurn(); Assert.That(Has(runner, StatusKind.Inertia), Is.EqualTo((Big)0), "stopped");
            var guard = Foe("marioneta_libre", 5); s = Against(guard, Hit(1), Skill()); Play(s, "hit"); Assert.That(Has(guard, StatusKind.OnGuard), Is.EqualTo((Big)1)); Play(s, "skill"); Assert.That(Has(guard, StatusKind.OnGuard), Is.EqualTo((Big)0));
            var frog = Foe("rana_cantora", 2); s = Fight(new[] { frog }, Deck(Skill()), false); var hp = s.Hp; for (var i = 0; i < 4; i++) Play(s, "skill"); Assert.That(s.Hp, Is.LessThan(hp)); Assert.That(Has(frog, StatusKind.Beat), Is.EqualTo((Big)4));
        }

        // ------------------------------------------------------------------ where they come out

        [Test] public void EachOneComesOutOnItsFloors()
        {
            for (var floor = 1; floor <= 6; floor++)
            {
                var met = new HashSet<string>(); var groups = new HashSet<string>(); var elites = new HashSet<string>(); var bosses = new HashSet<string>(EnemyCatalog.BossRoll(floor)); var hall = EnemyCatalog.RosterFloor(floor);
                for (var seed = 1; seed <= 2600; seed++) { foreach (var e in EnemyCatalog.RollEncounter(new PyRandom((uint)(seed * 31 + floor)), floor, "r", 0, EnemyRoster.Expanded)) { met.Add(e.Definition.Ai); groups.Add(e.PairName ?? ""); } if (seed <= 900) elites.Add(EnemyCatalog.RollElite(new PyRandom((uint)seed), floor, "r", 0, EnemyRoster.Expanded)[0].Definition.Ai); }
                bool Here(int min, int max) => min <= hall && hall <= max || min == EnemyCatalog.DeepFloor && floor >= EnemyCatalog.DeepFloor;
                foreach (var d in All)
                {
                    var p = Of(d.Ai); var here = Here(p.MinFloor, p.MaxFloor); if (d.Boss) Assert.That(bosses.Contains(d.Ai), Is.EqualTo(here && (p.MinFloor == hall || p.MinFloor == 5)), d.Ai + " floor " + floor);
                    else if (d.Elite) Assert.That(elites.Contains(d.Ai), Is.EqualTo(p.MinFloor == hall || p.MinFloor == 5 && floor >= 5), d.Ai + " floor " + floor); else if (here) Assert.That(met, Does.Contain(d.Ai), "floor " + floor); else if (p.MinFloor > floor) Assert.That(met, Does.Not.Contain(d.Ai), "floor " + floor);
                }
                foreach (var g in EnemyCatalog.CrowdGroups) Assert.That(groups.Contains(g.Name), Is.EqualTo(Here(g.MinFloor, g.MaxFloor)), g.Key + " floor " + floor);
            }
        }

        [Test] public void EveryFightOfTheirsCanBePlayedToTheEnd()
        {
            for (var n = 0; n < All.Count; n++)
            {
                var d = All[n]; var floor = Home(d.Ai) + n % 3; var foe = Foe(d.Ai, floor); var s = Fight(new[] { foe }, Enumerable.Repeat(Hit(9), 8).Concat(Enumerable.Repeat(Guard(6), 8)).Concat(Enumerable.Repeat(Huge(), 4)).Select(c => c.Copy()).ToList(), true, null, n); s.UsePurse(new Purse(100));
                for (var turn = 0; turn < 40 && !s.Finished; turn++) { for (var i = 0; i < 12 && s.Hand.Count > 0 && s.CanPlay(0) && !s.Finished; i++) s.Play(0, s.SelectedEnemy); s.EndTurn(); } Assert.That(s.Victory, Is.True, d.Ai + " on floor " + floor);
            }
        }

        // ------------------------------------------------------------------ on the screen

        [Test] public void EveryOneHasItsSheetAClipForEachMoveAndSomebodysVoice()
        {
            var game = HordeEnemyTests.Game(); var weight = 0L;
            foreach (var d in All)
            {
                var sheet = game.Art.SheetForEnemy(d.Name); Assert.That((sheet.Id, sheet.HasHalo, sheet.HaloShrink, sheet.Fx != null), Is.EqualTo((d.AssetId, true, 2, true)), d.Ai); Assert.That((sheet.IsBoss, sheet.IsElite), Is.EqualTo((d.Boss || d.Elite, d.Elite)), d.Ai);
                Assert.That(sheet.Animations.Keys, Is.EquivalentTo(new[] { "idle", "attack", "cast", "hurt", "death" }.Concat(d.Boss || d.Elite ? new[] { "heavy" } : new string[0])), d.Ai); Assert.That(sheet.Moves.Keys, Is.EquivalentTo(Of(d.Ai).Moves.Where(m => m != "stunned")), d.Ai);
                foreach (var hurt in new[] { false, true })
                {
                    var e = Foe(d.Ai, 5); if (hurt) e.LoseHp(e.MaxHp * 3 / 5); for (var i = 0; i < 12; i++) { if (e.Intent.Kind == IntentKind.Attack) Assert.That(sheet.StrikeSeconds(sheet.AnimationForMove(e.Intent.Id, "idle")).Length, Is.GreaterThan(0), d.Ai + " " + e.Intent.Id); e.Plan(new StatusSet(), new[] { e }); }
                }
                foreach (var clip in sheet.Strikes.Keys.Append("death")) Assert.That(File.Exists(RepoFile("Assets/Resources/Game/Audio/Enemies/" + sheet.Sounds[clip] + "_0.wav")), Is.True, d.Ai);
                var png = RepoFile("Assets/Resources/Game/Enemies/" + d.AssetId + "_sheet.png"); weight += new FileInfo(png).Length; var head = new byte[24]; using (var f = File.OpenRead(png)) f.Read(head, 0, 24); int W = head[18] << 8 | head[19], H = head[22] << 8 | head[23]; Assert.That(Math.Max(W, H), Is.LessThanOrEqualTo(4096), d.Ai);
                foreach (var a in sheet.Animations) for (var i = 0; i < a.Value.Durations.Length; i++) { var t = a.Value.SecondsUntil(i) + .001f; var c = sheet.Frame(a.Key, t); var l = sheet.Halo(a.Key, t); Assert.That((c.X + c.W <= W, c.Y + c.H <= H, l.X * 2, l.Y * 2, l.W * 2), Is.EqualTo((true, true, c.X, c.Y, c.W)), d.Ai + " " + a.Key); }
            }
            Assert.That(weight, Is.LessThan(60_000_000), "all of them together");
        }

        [Test] public void TheirFightsAndTheirGroupsRunOnTheScreen()
        {
            var g = HordeEnemyTests.Game(); void Frames(CombatScene scene, int n) { for (var i = 0; i < n; i++) { scene.Update(1f / 30f); if (i % 10 == 0) { g.Canvas.BeginFrame(); scene.Draw(g.Canvas); g.Canvas.EndFrame(); } } }
            var fights = All.Select(d => new List<EnemyState> { Foe(d.Ai, 5) }).Concat(EnemyCatalog.CrowdGroups.Select(q => EnemyCatalog.CreateGroup(q.Key, q.MinFloor, "g")));
            foreach (var enemies in fights)
            {
                var where = string.Join("+", enemies.Select(e => e.Definition.Ai)); var run = new RunState(HeroKind.Rogue, 42, EnemyRoster.Expanded); var state = run.CreateCombat(enemies); state.Invincible = true; var scene = new CombatScene(g, state, run.OwnedRelics); Frames(scene, 10);
                for (var turn = 0; turn < 3 && !state.Finished; turn++)
                {
                    for (var k = 0; k < 2; k++) { var i = Enumerable.Range(0, state.Hand.Count).Where(j => state.CanPlay(j)).DefaultIfEmpty(-1).First(); if (i < 0) break; scene.HandleEvent(new InputEvent(EventType.KeyDown, key: Key.D1 + i)); Assert.DoesNotThrow(() => Frames(scene, 20), where + " card"); }
                    foreach (var e in state.Enemies.Where(e => e.Alive)) Assert.DoesNotThrow(() => Tooltip.Intent(g, e, e.HitDamage(state.HeroStatuses), state), where);
                    scene.HandleEvent(new InputEvent(EventType.KeyDown, key: Key.E)); Assert.DoesNotThrow(() => Frames(scene, 120), where + " turn " + turn);
                }
            }
        }

        [Test] public void TheirStatusesAreInTheGlossaryAndEveryMoveIsExplained()
        {
            var ctx = HordeEnemyTests.Game(); var g = ctx.Data.Glossary;
            foreach (var pair in EnemyCatalog.CrowdStatusNames) { Assert.That(g.StatusName[pair.Key], Is.EqualTo(pair.Value)); Assert.That(ctx.Art.HasIcon(g.StatusIconOf(pair.Value)), Is.True, pair.Value + " icon"); Assert.That(g.StatusShortText(pair.Value, 3), Does.Not.Contain("{n}")); Assert.That(g.IsBuffStatus(pair.Value), Is.True, pair.Value); }
            foreach (var d in All)
            {
                var foe = Foe(d.Ai, 5); var s = Fight(new[] { foe }, Deck(Skill(4))); s.UsePurse(new Purse(300));
                for (var i = 0; i < 9 && !s.Finished; i++)
                {
                    var lines = string.Join(" | ", Tooltip.IntentLines(ctx, foe, foe.HitDamage(s.HeroStatuses), s)); Assert.That(lines, Does.Not.Contain("fortalecerse").And.Not.Contain("debilitarte"), d.Ai + " " + foe.Intent.Id);
                    var intent = foe.Intent; s.EndTurn(); Assert.That(ActionBanners.Describe(g, d.Name, intent, s.EnemyLog.First(a => a.Index == 0)).detail, Is.Not.Empty, d.Ai + " " + intent.Id);
                }
            }
        }

        [Test] public void EverythingTheyChangeInTheirTurnIsInTheFilm()
        {
            foreach (var d in All)
            {
                var foe = Foe(d.Ai, 5); var s = Fight(new[] { foe }, Deck(Hit(3), Skill(4))); s.UsePurse(new Purse(300)); s.Filming = true;
                for (var i = 0; i < 8 && foe.Alive && !s.Finished; i++)
                {
                    s.Play(0, 0); s.EndTurn(); if (!foe.Alive || s.Finished) break; var last = s.Film.Last(); Assert.That((last.EnemyHp[0], last.EnemyBlock[0]), Is.EqualTo((foe.Hp, foe.Block)), d.Ai);
                    foreach (var kind in foe.Statuses.Active) Assert.That(last.EnemyStatuses[0][kind], Is.EqualTo(foe.Statuses[kind]), d.Ai + " " + kind); foreach (var kind in last.EnemyStatuses[0].Active) Assert.That(foe.Statuses[kind], Is.EqualTo(last.EnemyStatuses[0][kind]), d.Ai + " " + kind);
                }
            }
        }
    }

    internal static class CrowdProbe
    {
        public static bool PhaseTwo(this EnemyState e) => e.PhaseTwo;
        /// <summary>How many fights of the roster are in Pruebas, after everybody else's: they grow with each batch that gets its drawings.</summary>
        public static int Fights => EnemyCatalog.CrowdDefinitions.Count(d => !d.Boss && !d.Elite) + EnemyCatalog.CrowdGroups.Count;
        public static int Elites => EnemyCatalog.CrowdDefinitions.Count(d => d.Elite);
        public static int Bosses => EnemyCatalog.CrowdDefinitions.Count(d => d.Boss);
        /// <summary>A list of the catalogue without them: who was there before.</summary>
        public static List<string> Before(this IEnumerable<string> ais) => ais.Where(a => EnemyCatalog.CrowdDefinitions.All(d => d.Ai != a)).ToList();
    }
}
