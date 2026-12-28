using System;
using System.Collections.Generic;
using System.Linq;
using System.Reflection;
using LastWish.Domain;
using LastWish.Presentation;
using NUnit.Framework;
using static LastWish.Tests.Floor1Kit;

namespace LastWish.Tests
{
    /// <summary>
    /// The 8 variety enemies (user, 2026-12-25: «necesito más variedad de enemigos», «sumando habilidades un poco más rotas para que vayan
    /// escalando»): the rule of each one, their groups, the Malas Compañías, the extra abilities of the deep floors, and all of it on the screen.
    /// </summary>
    public sealed class VarietyEnemyTests
    {
        [SetUp] public void ResetTuning() => Tuning.Reset();
        [TearDown] public void RestoreTuning() => Tuning.Reset();

        private static EnemyState Foe(string ai, int floor = 1) => EnemyCatalog.Create(ai, floor, ai);
        private static List<CardDefinition> Many(CardDefinition card, int n = 20) => Enumerable.Range(0, n).Select(_ => card.Copy()).ToList();
        private static void Play(CombatState s, string id) { var i = IndexOf(s, id); Assert.That(i, Is.GreaterThanOrEqualTo(0), id); Assert.That(s.Play(i, s.SelectedEnemy).Success, Is.True, id); }
        private sealed class Purse : IGoldPurse
        {
            public Big Gold { get; private set; } public Purse(int gold) { Gold = gold; }
            public bool Spend(Big amount) { if (amount < 0 || amount > Gold) return false; Gold -= amount; return true; }
            public Big GainGold(Big amount) { Gold += amount; return 0; }
        }

        // ------------------------------------------------------------------ the rules

        [Test] public void EveryOneFollowsItsRoutine()
        {
            void Cycle(string ai, params string[] ids) { var e = Foe(ai, 4); Assert.That(Trace(e, new[] { e }, ids.Length), Is.EqualTo(ids), ai); }
            Cycle("vela", "wax_breath", "hot_wax", "flare_up", "wax_breath");
            Cycle("mano", "snatch", "long_fingers", "count_coins", "snatch", "long_fingers");   // it does not leave with empty hands
            Cycle("medusa", "sting", "tentacle_lash", "discharge", "sting");
            Cycle("vudu", "pin_stab", "restitch", "needle_heart", "pin_stab");
            Cycle("nevado", "roll_ball", "throw_ball", "roll_ball", "throw_ball");
            Cycle("grimorio", "forbid", "ink_bite", "razor_pages", "forbid");
            Cycle("vidrio", "glass_fist", "glass_rain", "stoke_core", "glass_fist");
            Cycle("bombarda", "load", "cannonade", "recoil_kick", "load");
            foreach (var d in EnemyCatalog.VarietyDefinitions) { var e = Foe(d.Ai, 4); foreach (var id in Trace(e, new[] { e }, 12)) Assert.That(EnemyCatalog.Profile(d.Ai).Moves, Does.Contain(id), d.Ai); }
        }

        [Test] public void TheCandleBurnsItsLifeAndHitsHarder()
        {
            var candle = Foe("vela"); var s = Fight(new[] { candle }); var max = candle.MaxHp;
            s.EndTurn();
            Assert.That((candle.MaxHp - candle.Hp, candle.Statuses[StatusKind.Strength]), Is.EqualTo((max * 8 / 100, (Big)2)));
            Assert.That((s.EnemyLog[0].WickBurned, s.EnemyLog[0].WickStrength), Is.EqualTo((max * 8 / 100, (Big)2)));
            for (var i = 0; i < 20 && candle.Alive; i++) s.EndTurn();
            Assert.That(candle.Alive, Is.False, "left alone it goes out by itself"); Assert.That(s.Victory, Is.True);
            Assert.That(candle.Statuses[StatusKind.Strength], Is.GreaterThan((Big)20), "but by then it hits like a boss");
        }

        [Test] public void TheHandTakesGoldAndGivesItBackWhenItFalls()
        {
            var hand = Foe("mano"); var s = Fight(new[] { hand }, Many(Huge()), false); var purse = new Purse(50); s.UsePurse(purse);
            var each = hand.Intent.Extras.StealGold; s.EndTurn();
            Assert.That((purse.Gold, hand.Statuses[StatusKind.Loot], s.EnemyLog[0].GoldStolen), Is.EqualTo((50 - each, each, each)));
            Play(s, "huge");
            Assert.That((hand.Alive, purse.Gold, s.GoldPaid), Is.EqualTo((false, (Big)50, (Big)0)), "hers already: not a gain of the fight");
            Assert.That(s.DeathEvents.Single().GoldReturned, Is.EqualTo(each));
        }

        [Test] public void TheHandGetsAwayWithTheGoldOnItsFourthTurn()
        {
            var hand = Foe("mano"); var s = Fight(new[] { hand }, null, false); var purse = new Purse(500); s.UsePurse(purse);
            for (var i = 0; i < 3; i++) s.EndTurn();
            var loot = hand.Statuses[StatusKind.Loot]; Assert.That(loot, Is.GreaterThan((Big)0)); Assert.That(hand.Intent.Extras.Flee, Is.True);
            s.EndTurn();
            Assert.That((hand.Alive, hand.Fled, hand.PaysGold, s.Victory), Is.EqualTo((false, true, false, true)));
            Assert.That(purse.Gold, Is.EqualTo(500 - loot)); Assert.That(s.EnemyLog[0].Fled, Is.True);
        }

        [Test] public void ABlockedHandStealsNothingAndAnEmptyPurseLosesNothing()
        {
            var hand = Foe("mano"); var s = Fight(new[] { hand }, Many(Guard(200)), false); var purse = new Purse(50); s.UsePurse(purse);
            Play(s, "guard"); s.EndTurn(); Assert.That((purse.Gold, hand.Statuses[StatusKind.Loot]), Is.EqualTo(((Big)50, (Big)0)));
            var poor = Foe("mano"); var t = Fight(new[] { poor }, null, false); t.UsePurse(new Purse(0)); t.EndTurn(); Assert.That(poor.Statuses[StatusKind.Loot], Is.EqualTo((Big)0));
        }

        [Test] public void StaticChargesTheManaThatIsLeft()
        {
            var fish = Foe("medusa", 2); var s = Fight(new[] { fish }, Many(new CardDefinition("one", "Uno", 1, 0, 0)), false); s.EndTurn();
            var charge = s.HeroStatuses[StatusKind.Static]; Assert.That(charge, Is.GreaterThan((Big)0));
            Play(s, "one"); var left = s.Mana; var hp = s.Hp; fish.Statuses.Add(StatusKind.Frozen, 1); s.EndTurn();
            Assert.That((s.StaticMana, s.StaticDealt, s.StaticLost, hp - s.Hp), Is.EqualTo((left, charge * left, charge * left, charge * left)));
            Assert.That(s.HeroStatuses[StatusKind.Static], Is.EqualTo((Big)0), "it goes");
        }

        [Test] public void SpendingEverythingLeavesTheStaticWithNothing()
        {
            var fish = Foe("medusa", 2); var s = Fight(new[] { fish }, Many(new CardDefinition("one", "Uno", 1, 0, 0)), false); s.EndTurn();
            while (s.Mana > 0) Play(s, "one"); var hp = s.Hp; fish.Statuses.Add(StatusKind.Frozen, 1); s.EndTurn();
            Assert.That((s.StaticDealt, hp - s.Hp), Is.EqualTo(((Big)0, (Big)0)));
        }

        [Test] public void TheDollCopiesTheBlockOfACard()
        {
            var doll = Foe("vudu", 2); var s = Fight(new[] { doll }, Many(Guard(10))); var before = s.Block; Play(s, "guard"); var gained = s.Block - before;
            Assert.That((doll.Block, s.LastPlay.VoodooGains[doll.Id]), Is.EqualTo((gained / 2, gained / 2)));
            s.EndTurn(); s.EndTurn(); Assert.That(doll.Statuses[StatusKind.Voodoo], Is.EqualTo((Big)75), "Remendarse tightens the knot");
        }

        [Test] public void TheNeedleGoesThroughTheBlockAndHurtsTheDollToo()
        {
            var doll = Foe("vudu", 2); var s = Fight(new[] { doll }, Many(Guard(300)), false); s.EndTurn(); s.EndTurn(); Assert.That(doll.Intent.Id, Is.EqualTo("needle_heart"));
            Play(s, "guard"); var hp = s.Hp; var own = doll.Hp; var harm = doll.Intent.Extras.SelfHarm; s.EndTurn();
            Assert.That(s.Hp, Is.LessThan(hp)); Assert.That((own - doll.Hp, s.EnemyLog[0].SelfHarm), Is.EqualTo((harm, harm)));
            doll.LoseHp(doll.Hp - 1); s.EndTurn(); s.EndTurn(); s.EndTurn(); Assert.That(doll.Alive, Is.True, "it never kills itself");
        }

        [Test] public void TheSnowballDoublesUntilItComesApart()
        {
            var man = Foe("nevado", 3); var s = Fight(new[] { man }, Many(Hit(3)).Concat(Many(Huge(), 0)));
            s.EndTurn(); var first = man.Intent.Value; s.EndTurn(); s.EndTurn(); var second = man.Intent.Value; s.EndTurn(); s.EndTurn(); var third = man.Intent.Value;
            Assert.That((second, third), Is.EqualTo((first * 2, first * 4)));
            man.LoseHp(man.MaxHp / 4 + 1); Play(s, "hit");
            Assert.That((man.Statuses[StatusKind.Avalanche], man.Intent.Value), Is.EqualTo(((Big)0, first / 2)), "a quarter of its life in one turn");
            Assert.That(s.LastPlay.BallsBroken, Is.EqualTo(new[] { man.Id }));
        }

        [Test] public void TheBookForbidsWhatIsPlayedMost()
        {
            var attack = new CardDefinition("atk", "Ataque", 0, 1, 0); var skill = Guard(1); var book = Foe("grimorio", 3); var s = Fight(new[] { book }, Many(attack, 10).Concat(Many(skill, 10)));
            Assert.That(attack.IsAttack && skill.Kind == CardKind.Skill, Is.True);
            s.EndTurn(); Assert.That(book.Statuses[StatusKind.BanAttacks], Is.EqualTo((Big)2), "attacks on a tie");
            while (IndexOf(s, "atk") < 0 || IndexOf(s, "guard") < 0) s.EndTurn();
            var strength = book.Statuses[StatusKind.Strength]; var banned = book.Statuses[StatusKind.BanAttacks] > 0 ? "atk" : "guard";
            Play(s, banned); Assert.That((book.Statuses[StatusKind.Strength] - strength, s.LastPlay.BanGains[book.Id]), Is.EqualTo(((Big)2, (Big)2)));
            Play(s, banned == "atk" ? "guard" : "atk"); Assert.That(book.Statuses[StatusKind.Strength] - strength, Is.EqualTo((Big)2), "the other type is free");
            s.EndTurn(); Assert.That(book.Statuses[StatusKind.Strength], Is.EqualTo((Big)0), "spent with its next action");
        }

        [Test] public void TheBookReadsTheTurn()
        {
            var book = Foe("grimorio", 3); var s = Fight(new[] { book }, Many(Guard(1), 20)); Play(s, "guard"); Assert.That(s.MostPlayed, Is.EqualTo(StatusKind.BanSkills));
            s.EndTurn(); Assert.That((book.Statuses[StatusKind.BanSkills], book.Statuses[StatusKind.BanAttacks], s.EnemyLog[0].Forbidden), Is.EqualTo(((Big)2, (Big)0, (StatusKind?)StatusKind.BanSkills)));
        }

        [Test] public void TemperedGlassBreaksOnlySoMuchEachTurn()
        {
            var golem = Foe("vidrio", 4); var s = Fight(new[] { golem }, Many(Huge())); var cap = golem.MaxHp * 40 / 100;
            Play(s, "huge"); Assert.That(golem.MaxHp - golem.Hp, Is.EqualTo(cap)); Play(s, "huge"); Assert.That(golem.MaxHp - golem.Hp, Is.EqualTo(cap), "not a scratch more this turn");
            s.EndTurn(); Play(s, "huge"); s.EndTurn(); Play(s, "huge"); Assert.That((golem.Alive, s.Victory), Is.EqualTo((false, true)), "the third turn ends it");
        }

        [Test] public void TheBombardTakesHalfOfTheLifeSheHasLeft()
        {
            var gun = Foe("bombarda", 4); var s = Fight(new[] { gun }, Many(Guard(500)), false); s.EndTurn();
            Assert.That((gun.Intent.Id, gun.Intent.Value), Is.EqualTo(("cannonade", s.Hp / 2)));
            var hp = s.Hp; Play(s, "guard"); s.EndTurn(); Assert.That(s.Hp, Is.EqualTo(hp), "block stops it");
        }

        [Test] public void TheBombardJamsWhenItIsHitWhileItLoads()
        {
            var gun = Foe("bombarda", 4); var s = Fight(new[] { gun }, Many(Hit((int)(gun.MaxHp.ToDouble() / 4) + 60)), false); s.EndTurn(); Assert.That(gun.Statuses[StatusKind.Focus], Is.EqualTo(gun.MaxHp / 4));
            Play(s, "hit"); Assert.That(gun.Intent.Kind, Is.EqualTo(IntentKind.Stun)); var hp = s.Hp; s.EndTurn(); Assert.That(s.Hp, Is.EqualTo(hp));
        }

        [Test] public void APreviewNeverTouchesTheRealFight()
        {
            foreach (var d in EnemyCatalog.VarietyDefinitions)
            {
                var foe = Foe(d.Ai, 4); var s = Fight(new[] { foe }, Many(Hit(30), 8).Concat(Many(Guard(9), 8))); s.EndTurn(); s.EndTurn();
                var was = (foe.Hp, foe.Block, foe.Statuses[StatusKind.Strength], foe.Intent); var copy = s.Clone(); foreach (var id in new[] { "hit", "guard" }) if (IndexOf(copy, id) >= 0) copy.Play(IndexOf(copy, id), 0); copy.EndTurn();
                Assert.That((foe.Hp, foe.Block, foe.Statuses[StatusKind.Strength], foe.Intent), Is.EqualTo(was), d.Ai);
            }
        }

        // ------------------------------------------------------------------ who comes out

        [Test] public void TwoNewOnesOnEachFloorAndEveryOneIsMet()
        {
            Assert.That(EnemyCatalog.VarietyDefinitions.GroupBy(d => EnemyCatalog.Profile(d.Ai).MinFloor).OrderBy(g => g.Key).Select(g => (g.Key, g.Count())), Is.EqualTo(new[] { (1, 2), (2, 2), (3, 2), (4, 2) }));
            var met = new HashSet<string>(); var groups = new HashSet<string>();
            for (var seed = 1; seed <= 250; seed++) for (var floor = 1; floor <= 4; floor++)
            {
                var fight = EnemyCatalog.RollEncounter(new PyRandom((uint)(seed * 10 + floor)), floor, "r", 0, EnemyRoster.Expanded);
                foreach (var e in fight) { if (e.PairName != EnemyCatalog.MixName) Assert.That(EnemyCatalog.IsVariety(e.Definition.Ai) && EnemyCatalog.Profile(e.Definition.Ai).MinFloor > floor, Is.False, e.Definition.Ai + " on floor " + floor); met.Add(e.Definition.Ai); }
                groups.Add(fight[0].PairName ?? "");
            }
            foreach (var d in EnemyCatalog.VarietyDefinitions) Assert.That(met, Does.Contain(d.Ai));
            foreach (var g in EnemyCatalog.VarietyGroups) Assert.That(groups, Does.Contain(g.Name));
        }

        /// <summary>From floor 2 on, two out of three single fights used to be one of the 11 of the first floor.</summary>
        [Test] public void TheFirstElevenNoLongerFillTheOtherFloors()
        {
            foreach (var floor in new[] { 2, 3, 4 })
            {
                int alone = 0, old = 0;
                for (var seed = 1; seed <= 1500; seed++)
                {
                    var fight = EnemyCatalog.RollEncounter(new PyRandom((uint)(seed * 7 + floor)), floor, "r", 0, EnemyRoster.Expanded);
                    if (fight.Count > 1) continue; alone++; if (!EnemyCatalog.IsExpansion(fight[0].Definition.Ai)) old++;
                }
                Assert.That(old * 100 / alone, Is.InRange(12, 35), "floor " + floor);
            }
        }

        [Test] public void StrangersMeetFromTheThirdFloorOn()
        {
            foreach (var floor in new[] { 1, 2, 3, 4, 5, 9 })
            {
                var mixes = 0; var trios = 0;
                for (var seed = 1; seed <= 400; seed++)
                {
                    var fight = EnemyCatalog.RollEncounter(new PyRandom((uint)(seed * 13 + floor)), floor, "r", 0, EnemyRoster.Expanded);
                    if (fight[0].PairName != EnemyCatalog.MixName) continue; mixes++; if (fight.Count == 3) trios++;
                    Assert.That(fight.Count, Is.InRange(2, EnemyField.MaxAlive)); Assert.That(fight.Select(e => EnemyCatalog.HomeFloor(e.Definition.Ai)).Distinct().Count(), Is.EqualTo(fight.Count), "each one from another floor");
                    Assert.That(fight.All(e => EnemyCatalog.HomeFloor(e.Definition.Ai) <= floor && !e.Definition.Boss && !e.Definition.Elite), Is.True);
                }
                Assert.That(mixes / 400.0, Is.EqualTo(EnemyCatalog.MixChance(floor)).Within(.08), "floor " + floor); Assert.That(trios > 0, Is.EqualTo(floor >= 5), "floor " + floor);
            }
        }

        [Test] public void DeepEnemiesKnowSomethingOfAnother()
        {
            Assert.That(new[] { 1, 4, 5, 8, 9, 13, 40 }.Select(EnemyTraits.Count), Is.EqualTo(new[] { 0, 0, 1, 1, 2, 3, 3 }));
            foreach (var floor in new[] { 4, 5, 9, 13 })
            {
                var kinds = new HashSet<StatusKind>();
                for (var seed = 1; seed <= 120; seed++)
                    foreach (var fight in new[] { EnemyCatalog.RollEncounter(new PyRandom((uint)seed), floor, "r", 0, EnemyRoster.Expanded), EnemyCatalog.RollElite(new PyRandom((uint)seed), floor, "r", 0, EnemyRoster.Expanded) })
                        foreach (var e in fight)
                        {
                            var born = EnemyCatalog.Create(e.Definition.Ai, floor, "x"); var extra = e.Statuses.Active.Where(k => born.Statuses[k] == 0).ToList();
                            Assert.That(extra.Count, Is.EqualTo(EnemyTraits.Count(floor)), e.Definition.Ai + " on floor " + floor); kinds.UnionWith(extra);
                        }
                if (floor >= 5) Assert.That(kinds.Count, Is.GreaterThanOrEqualTo(10)); Assert.That(kinds.Contains(StatusKind.Cinder), Is.EqualTo(floor >= EnemyTraits.BrokenFloor));
            }
            Assert.That(EnemyCatalog.Grow(1, 4), Is.EqualTo((Big)1)); Assert.That(EnemyCatalog.Grow(1, 12), Is.GreaterThan((Big)2)); Assert.That(EnemyCatalog.Grow(2, 60), Is.GreaterThan((Big)1000000));
        }

        [Test] public void TheTraitsPlayWholeFights()
        {
            for (var seed = 1; seed <= 60; seed++)
            {
                var floor = 5 + seed % 12; var fight = EnemyCatalog.RollEncounter(new PyRandom((uint)seed), floor, "r", 0, EnemyRoster.Expanded);
                var s = Fight(fight, Many(Hit(5), 8).Concat(Many(Guard(6), 8)).Concat(Many(Huge(), 4)), true, null, seed);
                for (var turn = 0; turn < 25 && !s.Finished; turn++) { while (s.Hand.Count > 0 && s.CanPlay(0) && !s.Finished) s.Play(0, s.SelectedEnemy); s.EndTurn(); }
                Assert.That(s.Victory, Is.True, "floor " + floor + " seed " + seed + ": " + string.Join(", ", fight.Select(e => e.Definition.Ai + " " + e.Hp + "/" + e.MaxHp)));
            }
        }

        [Test] public void PruebasListsThemAtTheEnd()
        {
            const EnemyRoster x = EnemyRoster.Expanded; Assert.That(EnemyCatalog.EncounterTotal(x), Is.EqualTo(123 + CrowdProbe.Fights));
            Assert.That(new[] { 67, 69, 74, 75, 82, 124 + CrowdProbe.Fights }.Select(i => EnemyCatalog.EncounterLabel(i, x)), Is.EqualTo(new[] { "Vela Maldita", "Medusa de Cloaca (piso 2)", "Bombarda Viviente (piso 4)", "Grupo: Velatorio", "Grupo: Batería de Asedio (piso 4)", "Al azar" }));
            Assert.That(EnemyCatalog.CreateEncounter(76, 1, "r", x).Select(e => e.Definition.Ai), Is.EqualTo(new[] { "mano", "rata", "rata" }));
        }

        // ------------------------------------------------------------------ on the screen

        private static GameContext game;
        private static GameContext Game()
        {
            if (game != null) return game;
            var render = new NullRender(); var art = new Art(render, new FileAssets()); art.LoadCore();
            return game = new GameContext(new Canvas(render), art, new SoundPlayer(null), new Preferences(), null) { Data = new GameData(new FileAssets()) };
        }
        private static CombatScene Scene(List<EnemyState> enemies, bool invincible = true)
        { var run = new RunState(HeroKind.Rogue, 42, EnemyRoster.Expanded); var state = run.CreateCombat(enemies); state.Invincible = invincible; return new CombatScene(Game(), state, run.OwnedRelics); }
        private static void Frames(CombatScene scene, int n) { var g = Game(); for (var i = 0; i < n; i++) { scene.Update(1f / 30f); if (i % 6 == 0) { g.Canvas.BeginFrame(); scene.Draw(g.Canvas); g.Canvas.EndFrame(); } } }

        [Test] public void EveryOneHasItsSheetItsLightAndARowForEachMove()
        {
            foreach (var d in EnemyCatalog.VarietyDefinitions)
            {
                var sheet = Game().Art.SheetForEnemy(d.Name); Assert.That(sheet.Id, Is.EqualTo(d.AssetId)); Assert.That(sheet.HasHalo && !sheet.IsBoss && EnemyAnimator.Styles.ContainsKey(sheet.Id), Is.True, d.Ai);
                foreach (var clip in new[] { "idle", "attack", "cast", "hurt", "death" }) Assert.That(sheet.Animations.ContainsKey(clip), Is.True, d.Ai + " " + clip);
                foreach (var move in EnemyCatalog.Profile(d.Ai).Moves) Assert.That(sheet.Moves.ContainsKey(move) && sheet.Animations.ContainsKey(sheet.Moves[move]), Is.True, d.Ai + " " + move);
                var e = Foe(d.Ai, 4); for (var i = 0; i < 9; i++) { if (e.Intent.Kind == IntentKind.Attack) Assert.That(sheet.StrikeSeconds(sheet.AnimationForMove(e.Intent.Id, "idle")).Length, Is.GreaterThan(0), d.Ai + " " + e.Intent.Id); e.Plan(new StatusSet(), new[] { e }); }
            }
            Assert.That(Game().Art.SheetForEnemy("Mano Ladrona").Terminal, Is.EqualTo(new[] { "flee" }));
        }

        [Test] public void TheirFightsAndTheirGroupsRunOnTheScreen()
        {
            var fights = EnemyCatalog.VarietyDefinitions.Select(d => new List<EnemyState> { Foe(d.Ai, 4) }).Concat(EnemyCatalog.VarietyGroups.Select(g => EnemyCatalog.CreateGroup(g.Key, g.MinFloor, "g"))).Concat(Enumerable.Range(1, 6).Select(k => EnemyTraits.Give(new PyRandom((uint)k), EnemyCatalog.CreateMix(new PyRandom((uint)k), 9, "m"), 9)));
            foreach (var enemies in fights)
            {
                var where = string.Join("+", enemies.Select(e => e.Definition.Ai)); var scene = Scene(enemies); Frames(scene, 20);
                for (var turn = 0; turn < 5 && !scene.State.Finished; turn++)
                {
                    for (var k = 0; k < 2; k++) { var i = Enumerable.Range(0, scene.State.Hand.Count).Where(j => scene.State.CanPlay(j)).DefaultIfEmpty(-1).First(); if (i < 0) break; scene.HandleEvent(new InputEvent(EventType.KeyDown, key: Key.D1 + i)); scene.HandleEvent(new InputEvent(EventType.KeyDown, key: Key.Return)); Assert.DoesNotThrow(() => Frames(scene, 24), where); }
                    foreach (var e in scene.State.Enemies.Where(e => e.Alive)) Assert.DoesNotThrow(() => Tooltip.Intent(Game(), e, e.HitDamage(scene.State.HeroStatuses), scene.State), where);
                    scene.HandleEvent(new InputEvent(EventType.KeyDown, key: Key.E)); Assert.DoesNotThrow(() => Frames(scene, 150), where + " turn " + turn);
                }
            }
        }

        [Test] public void TheirStatusesAreInTheGlossaryWithIcons()
        {
            var g = Game().Data.Glossary; var art = Game().Art;
            foreach (var pair in EnemyCatalog.VarietyStatusNames)
            {
                var debuff = EnemyCatalog.VarietyHeroDebuffs.Contains(pair.Key); Assert.That(g.StatusName[pair.Key], Is.EqualTo(pair.Value)); Assert.That(art.HasIcon(g.StatusIconOf(pair.Value)), Is.True, pair.Value + " icon");
                Assert.That(g.StatusShortText(pair.Value, 3), Does.Not.Contain("{n}")); Assert.That(g.IsBuffStatus(pair.Value), Is.EqualTo(!debuff), pair.Value); Assert.That(g.AllTerms.Any(t => t.Name == pair.Value), Is.EqualTo(debuff), pair.Value);
            }
        }

        [Test] public void TheTooltipAndTheBannerSayWhatTheyDo()
        {
            var ctx = Game(); var g = ctx.Data.Glossary;
            List<string> Lines(string ai, int turns, out EnemyState foe, out CombatState s) { foe = Foe(ai, 4); s = Fight(new[] { foe }); s.UsePurse(new Purse(300)); for (var i = 0; i < turns; i++) s.EndTurn(); return Tooltip.IntentLines(ctx, foe, foe.Intent.Kind == IntentKind.Attack ? foe.HitDamage(s.HeroStatuses) : (Big?)null, s); }
            string Said(string ai, int turns) => string.Join(" | ", Lines(ai, turns, out _, out _));
            Assert.That(Said("mano", 0), Does.Contain("de oro por cada golpe que te haga daño (llevas 300)"));
            Assert.That(Said("grimorio", 0), Does.Contain("Después prohibirá lo que más juegues este turno (ahora mismo, los Ataques): +2 de Fuerza"));
            Assert.That(Said("bombarda", 1), Does.Contain("la mitad de la vida que tengas (ahora 100)").And.Contain("para aturdirlo"));
            Assert.That(Said("vudu", 2), Does.Contain("Él perderá")); Assert.That(Said("vudu", 2), Does.Contain("Perforante"));
            var thief = Foe("mano", 1); var f = Fight(new[] { thief }, null, false); f.UsePurse(new Purse(300)); for (var i = 0; i < 3; i++) f.EndTurn(); var lines = string.Join(" | ", Tooltip.IntentLines(ctx, thief, null, f));
            Assert.That(lines, Does.Contain("Se escapará con " + thief.Statuses[StatusKind.Loot] + " de oro tuyo")); Assert.That(lines, Does.Not.Contain("fortalecerse"));
            var going = thief.Intent; f.EndTurn(); Assert.That(ActionBanners.Describe(g, "Mano Ladrona", going, f.EnemyLog[0]).detail, Does.Contain("¡se escapa con tu oro!").And.Not.Contain("explota"));
            var candle = Foe("vela"); var c = Fight(new[] { candle }); var blow = candle.Intent; c.EndTurn(); Assert.That(ActionBanners.Describe(g, "Vela Maldita", blow, c.EnemyLog[0]).detail, Does.Contain("su llama le quema"));
        }

        /// <summary>A rule that changes life or statuses in the enemies' turn must be in the film, or the bars jump to their last value.</summary>
        [Test] public void WhatTheyDoToThemselvesHasItsOwnMoment()
        {
            var candle = Foe("vela"); var s = Fight(new[] { candle }); s.Filming = true; s.EndTurn();
            var acted = s.Film.Single(f => f.Moment == TurnMoment.Acted); var after = s.Film.Single(f => f.Moment == TurnMoment.Settled);
            Assert.That(acted.EnemyHp[0] - after.EnemyHp[0], Is.EqualTo(s.EnemyLog[0].WickBurned), "after its move, not in the middle of it"); Assert.That(after.EnemyHp[0], Is.EqualTo(candle.Hp));
        }
    }
}
