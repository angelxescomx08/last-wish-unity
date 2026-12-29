using System;
using System.Collections.Generic;
using System.Linq;
using LastWish.Domain;
using LastWish.Presentation;
using NUnit.Framework;
using static LastWish.Tests.Floor1Kit;

namespace LastWish.Tests
{
    /// <summary>
    /// The horde (user, 2026-12-25: «agrega unos 30 enemigos más y repártelos […] entre jefes, enemigos normales […] élites»): the rule of each of
    /// them (30, and the 10 of the travelling fair of 2026-12-28), where each one comes out, and all of them on the screen.
    /// </summary>
    public sealed class HordeEnemyTests
    {
        [SetUp] public void ResetTuning() => Tuning.Reset();
        [TearDown] public void RestoreTuning() => Tuning.Reset();

        private static EnemyState Foe(string ai, int floor = 1) => EnemyCatalog.Create(ai, floor, ai);
        private static CardDefinition Skill(int block = 0) => new CardDefinition("skill", "Maña", 0, 0, block);
        private static List<CardDefinition> Deck(params CardDefinition[] cards) => Enumerable.Range(0, 30).Select(i => cards[i % cards.Length].Copy()).ToList();
        private static CombatState Against(EnemyState foe, params CardDefinition[] cards) => Fight(new[] { foe }, Deck(cards.Length > 0 ? cards : new[] { Skill() }));
        private static PlayResult Play(CombatState s, string id) { var i = IndexOf(s, id); Assert.That(i, Is.GreaterThanOrEqualTo(0), id); Assert.That(s.Play(i, s.SelectedEnemy).Success, Is.True, id); return s.LastPlay; }
        private sealed class Purse : IGoldPurse
        {
            public Big Gold { get; private set; } public Purse(int gold) { Gold = gold; }
            public bool Spend(Big amount) { if (amount < 0 || amount > Gold) return false; Gold -= amount; return true; }
            public Big GainGold(Big amount) { Gold += amount; return 0; }
        }
        private static void Until(CombatState s, string intent, int most = 12) { for (var i = 0; i < most && s.Enemies[0].Intent.Id != intent; i++) s.EndTurn(); Assert.That(s.Enemies[0].Intent.Id, Is.EqualTo(intent)); }

        // ------------------------------------------------------------------ who they are

        [Test] public void FortyOfThemInEveryTierAndOnEveryFloor()
        {
            var all = EnemyCatalog.HordeDefinitions; Assert.That(all.Count, Is.EqualTo(40));
            Assert.That((all.Count(d => !d.Boss && !d.Elite), all.Count(d => d.Elite), all.Count(d => d.Boss)), Is.EqualTo((24, 9, 7)));
            foreach (var floor in new[] { 1, 2, 3, 4 }) Assert.That(all.Where(d => EnemyCatalog.Profile(d.Ai).MinFloor == floor).Select(d => d.Boss ? 2 : d.Elite ? 1 : 0), Is.EquivalentTo(new[] { 0, 0, 0, 1, 2 }.Concat(floor == 1 ? new[] { 0, 0 } : floor < 4 ? new[] { 0, 0, 1 } : new int[0])), "floor " + floor);
            Assert.That(all.Count(d => EnemyCatalog.Profile(d.Ai).MinFloor == EnemyCatalog.DeepFloor), Is.EqualTo(12));
            Assert.That(EnemyCatalog.AllDefinitions.Select(d => d.Name).Distinct().Count(), Is.EqualTo(EnemyCatalog.AllDefinitions.Count()), "no name twice");
            Assert.That(EnemyCatalog.HordeStatusNames.Values.Distinct().Count(), Is.EqualTo(28)); var names = new HashSet<string>(RunContent.Cards.Select(c => c.Name));
            foreach (var n in EnemyCatalog.HordeStatusNames.Values.Concat(all.Select(d => d.Name)).Concat(all.Select(d => EnemyCatalog.Profile(d.Ai).Identity).Where(i => !string.IsNullOrEmpty(i)))) Assert.That(names, Does.Not.Contain(n), n + " is a card");
        }

        [Test] public void EveryOneFollowsItsRoutine()
        {
            void Cycle(string ai, params string[] ids) { var e = Foe(ai, 5); Assert.That(Trace(e, new[] { e }, ids.Length), Is.EqualTo(ids), ai); }
            Cycle("espantajo", "pecking", "rusty_sickle", "caw", "pecking"); Cycle("totem", "choir", "three_stares", "choir"); Cycle("gato", "scratch", "pounce", "hiss_back", "scratch");
            Cycle("peste", "prescription", "lancet", "censer", "bloodletting", "prescription"); Cycle("roble", "branch_slam", "roots", "drink_deep", "branch_slam");
            Cycle("ciempies", "iron_jaws", "burrow", "emerge", "stoke_joints"); Cycle("estrella", "meteor_dive", "swell", "solar_flare", "meteor_dive", "supernova");
            Cycle("dios", "no_killing", "heavy_hand", "no_hiding", "divine_clap", "no_running", "heavy_hand", "no_killing");
            foreach (var d in EnemyCatalog.HordeDefinitions)
                foreach (var hurt in new[] { false, true })
                {
                    var e = Foe(d.Ai, 6); var first = e.Intent.Id; if (hurt) e.LoseHp(e.MaxHp * 3 / 5);
                    var said = Trace(e, new[] { e }, 14); foreach (var id in said) Assert.That(EnemyCatalog.Profile(d.Ai).Moves, Does.Contain(id), d.Ai);
                    var phase = EnemyCatalog.Profile(d.Ai).HasPhase; Assert.That(e.PhaseTwo, Is.EqualTo(hurt && phase), d.Ai); Assert.That(phase, Is.EqualTo(d.Boss || d.Elite), d.Ai); Assert.That(first, Is.Not.Null);
                }
        }

        // ------------------------------------------------------------------ floor 1

        [Test] public void EveryAttackScaresACrow()
        {
            var foe = Foe("espantajo"); var s = Against(foe, Hit(1), Skill()); Assert.That((foe.Intent.Id, foe.Intent.Hits), Is.EqualTo(("pecking", 4)));
            Play(s, "skill"); Assert.That(foe.Statuses[StatusKind.Crows], Is.EqualTo((Big)4), "a skill scares nobody");
            var r = Play(s, "hit"); Assert.That((foe.Statuses[StatusKind.Crows], foe.Intent.Hits), Is.EqualTo(((Big)3, 3))); Assert.That(r.Ticks, Does.Contain((foe.Id, StatusKind.Crows, (Big)(-1))));
            Until(s, "pecking"); s.EndTurn(); Until(s, "pecking"); while (foe.Statuses[StatusKind.Crows] > 0) { if (IndexOf(s, "hit") < 0) { s.EndTurn(); Until(s, "pecking"); } Play(s, "hit"); } Assert.That((foe.Intent.Id, foe.Intent.Hits), Is.EqualTo(("straw_slap", 1)));
        }

        [Test] public void EachThirdOfItsLifeIsAFace()
        {
            var foe = Foe("totem"); var s = Against(foe, Hit(foe.MaxHp / 3 + 1 is Big b ? (System.Numerics.BigInteger)(int)b.Count(1000) : 20)); Assert.That(foe.Intent.Hits, Is.EqualTo(3));
            Play(s, "hit"); Assert.That((foe.Statuses[StatusKind.Faces], foe.Intent.Hits), Is.EqualTo(((Big)2, 2)));
            foe.Heal(100); s.EndTurn(); Assert.That(foe.Statuses[StatusKind.Faces], Is.EqualTo((Big)2), "a face does not grow back"); Assert.That(foe.Intent.Id, Is.EqualTo("three_stares")); Assert.That(foe.Intent.Debuffs.Length, Is.EqualTo(1));
        }

        [Test] public void NoBlowTakesMoreThanOneLife()
        {
            var foe = Foe("gato"); var s = Against(foe, Huge()); Play(s, "huge"); Assert.That(foe.MaxHp - foe.Hp, Is.EqualTo((foe.MaxHp + 6) / 7));
            for (var i = 0; i < 6; i++) { if (IndexOf(s, "huge") < 0) s.EndTurn(); Play(s, "huge"); }
            Assert.That(s.Victory, Is.True, "seven blows, whatever their size");
        }

        [Test] public void TheDoctorChargesForThePoison()
        {
            var foe = Foe("peste"); var s = Against(foe); s.EndTurn(); var poison = s.HeroStatuses[StatusKind.Poison]; Assert.That(poison, Is.GreaterThan((Big)0));
            Until(s, "censer"); s.HeroStatuses.Set(StatusKind.Poison, 9); s.Play(0, 0); Assert.That(foe.Intent.Value, Is.EqualTo(EnemyCatalog.Scale(7, 1) + 9));
            foe.LoseHp(30); Until(s, "bloodletting"); s.HeroStatuses.Set(StatusKind.Poison, 5); var hp = foe.Hp; s.EndTurn(); Assert.That(foe.Hp - hp, Is.EqualTo((Big)(2 * (5 + 1))), "the dose it has just given counts too");
        }

        [Test] public void SkillsWaterTheOak()
        {
            var foe = Foe("roble"); var s = Against(foe, Hit(20), Skill()); Play(s, "hit"); var hp = foe.Hp; var r = Play(s, "skill");
            Assert.That(foe.Hp - hp, Is.EqualTo(foe.Statuses[StatusKind.Sap])); Assert.That(r.SapHeals[foe.Id], Is.EqualTo(foe.Hp - hp));
        }

        // ------------------------------------------------------------------ floor 2

        [Test] public void TheFerrymanStrikesHalfAsHardIfYouPay()
        {
            var foe = Foe("barquero", 2); var s = Fight(new[] { foe }, Deck(Huge(), Skill()), false); var purse = new Purse(500); s.UsePurse(purse); Play(s, "skill"); var toll = foe.Intent.Extras.Toll; var full = EnemyCatalog.Scale(16, 2);
            Assert.That(foe.Intent.Value, Is.EqualTo(full / 2)); s.EndTurn(); Assert.That((500 - purse.Gold, foe.Statuses[StatusKind.Loot], s.EnemyLog[0].TollPaid), Is.EqualTo((toll, toll, toll)));
            Play(s, "huge"); Assert.That(purse.Gold, Is.EqualTo((Big)500), "and it all comes back");
            var poor = Foe("barquero", 2); var t = Fight(new[] { poor }, null, false); t.UsePurse(new Purse(3)); t.Play(0, 0); Assert.That(poor.Intent.Value, Is.EqualTo(full)); t.EndTurn(); Assert.That((t.Gold, t.EnemyLog[0].TollPaid), Is.EqualTo(((Big)3, Big.Zero)));
        }

        [Test] public void ItsLanternTakesOneManaUnlessItIsPutOut()
        {
            var foe = Foe("rape", 2); var s = Against(foe, Hit(1)); var mana = s.ManaMaximum; s.EndTurn(); Assert.That(s.Mana, Is.EqualTo((Big)mana - 1)); Assert.That(s.EnemyLog[0].Dazzled, Is.True); Assert.That(foe.Statuses[StatusKind.Lantern], Is.EqualTo((Big)2));
            for (var i = 0; i < 2; i++) Play(s, "hit"); Assert.That(foe.Statuses[StatusKind.Lantern], Is.EqualTo((Big)0)); s.EndTurn(); Assert.That(s.Mana, Is.EqualTo((Big)mana)); Assert.That(foe.Statuses[StatusKind.Lantern], Is.EqualTo((Big)2), "it lights it again");
        }

        [Test] public void TheSirenWantsToBeTouched()
        {
            var foe = Foe("sirena", 2); var s = Against(foe, Hit(1), Skill()); Play(s, "hit"); s.EndTurn(); Assert.That(foe.Statuses[StatusKind.Strength], Is.EqualTo((Big)0));
            s.EndTurn(); Assert.That((foe.Statuses[StatusKind.Strength], s.EnemyLog[0].SpiteStrength), Is.EqualTo(((Big)3, (Big)3)));
        }

        [Test] public void ScalesHalveTheBlowsUntilTheyBreak()
        {
            var foe = Foe("tortuga", 2); var s = Against(foe, Hit(6)); var hp = foe.Hp; Assert.That(s.BlowAgainst(s.Hand[0], 0), Is.EqualTo((Big)5), "the card says what it will do"); Play(s, "hit"); Assert.That((hp - foe.Hp, foe.Statuses[StatusKind.Scales]), Is.EqualTo(((Big)5, (Big)5)));
            for (var i = 0; i < 5; i++) foe.Damage(1); hp = foe.Hp; foe.Damage(10); Assert.That(hp - foe.Hp, Is.EqualTo((Big)10));
        }

        [Test] public void TheKrakenLetsGoWhenItIsHurt()
        {
            var foe = Foe("kraken", 2); var s = Against(foe, Hit(2), Hit(60, "axe")); s.EndTurn(); Assert.That((foe.Stomach.Count, foe.Intent.Id), Is.EqualTo((1, "squeeze"))); Play(s, "hit"); Assert.That((foe.Stomach.Count, foe.Intent.Hits), Is.EqualTo((1, 2)));
            if (IndexOf(s, "axe") < 0) s.EndTurn(); var held = foe.Stomach.Count; var r = Play(s, "axe"); Assert.That((foe.Stomach.Count, r.Released[foe.Id], foe.Statuses[StatusKind.Swallowed]), Is.EqualTo((0, held, Big.Zero)));
        }

        // ------------------------------------------------------------------ floor 3

        [Test] public void TheWalrusFeedsOnBlock()
        {
            var foe = Foe("morsa", 3); var s = Against(foe, Skill(20)); var plain = foe.Intent.Value; Play(s, "skill"); Assert.That(foe.Intent.Value, Is.EqualTo(plain + s.Block / 2));
        }

        [Test] public void TheLastGrainTurnsTheHourglass()
        {
            var foe = Foe("reloj_arena", 3); var s = Against(foe); foe.LoseHp(20); foe.Statuses.Set(StatusKind.Sand, 2); Play(s, "skill"); Assert.That(foe.Statuses[StatusKind.Strength], Is.EqualTo((Big)0)); var hp = foe.Hp; var r = Play(s, "skill");
            Assert.That((foe.Statuses[StatusKind.Strength], foe.Statuses[StatusKind.Sand], r.Turned.Single()), Is.EqualTo(((Big)1, (Big)HordeRules.Sand, foe.Id))); Assert.That(foe.Hp, Is.GreaterThan(hp));
        }

        [Test] public void FourBlowsBringTheOwlDown()
        {
            var foe = Foe("buho", 3); var s = Against(foe, Hit(1)); for (var i = 0; i < 4; i++) Play(s, "hit"); Assert.That(foe.Intent.Kind, Is.EqualTo(IntentKind.Stun)); s.EndTurn();
            Assert.That((foe.Intent.Id, foe.Statuses[StatusKind.Flight]), Is.EqualTo(("take_off", Big.Zero))); s.EndTurn(); Assert.That((foe.Intent.Id, foe.Statuses[StatusKind.Flight]), Is.EqualTo(("talons", (Big)4)));
        }

        [Test] public void AFullBlockStopsTheStampede()
        {
            var foe = Foe("mamut", 3); var s = Fight(new[] { foe }, Deck(Skill(500)), false); foe.Intent.GetHashCode(); var t = Fight(new[] { Foe("mamut", 3) }, null, false); var other = t.Enemies[0]; t.EndTurn();
            Assert.That(other.Statuses[StatusKind.Inertia], Is.EqualTo(EnemyCatalog.Scale(2, 3))); Assert.That(other.HitDamage(t.HeroStatuses), Is.EqualTo(other.Intent.Value + other.Statuses[StatusKind.Inertia]));
            foe.Statuses.Set(StatusKind.Inertia, 12); Play(s, "skill"); s.EndTurn(); Assert.That((foe.Statuses[StatusKind.Inertia], s.EnemyLog[0].InertiaLost), Is.EqualTo((Big.Zero, true)));
        }

        [Test] public void TheSnowMeltsWithEachCard()
        {
            var foe = Foe("invierno", 3); var s = Against(foe); Until(s, "endless_blizzard"); var drift = foe.Statuses[StatusKind.Drift]; Assert.That(drift, Is.EqualTo((Big)13)); Play(s, "skill"); Play(s, "skill");
            Assert.That(foe.Statuses[StatusKind.Drift], Is.EqualTo((Big)11)); Assert.That(foe.Intent.Value, Is.EqualTo(EnemyCatalog.Scale(8, 3) + 11 * EnemyCatalog.Scale(3, 3))); s.EndTurn(); Assert.That(foe.Statuses[StatusKind.Drift], Is.EqualTo((Big)0));
        }

        // ------------------------------------------------------------------ floor 4

        [Test] public void TheDieShowsEveryFace()
        {
            var faces = new HashSet<int>(); for (var i = 0; i < 60; i++) { var e = EnemyCatalog.Create("dado", 4, "d" + i); e.Plan(new StatusSet(), new[] { e }); Assert.That(e.Intent.Id, Is.EqualTo("rolling_dice")); faces.Add(e.Intent.Hits); Assert.That(e.Intent.Name, Does.EndWith(": " + e.Intent.Hits)); }
            Assert.That(faces.OrderBy(x => x), Is.EqualTo(new[] { 1, 2, 3, 4, 5, 6 })); var a = EnemyCatalog.Create("dado", 4, "same"); var b = EnemyCatalog.Create("dado", 4, "same"); Assert.That(a.Intent.Value, Is.EqualTo(b.Intent.Value));
        }

        [Test] public void TheDjinnReallyGrantsThem()
        {
            var foe = Foe("genio", 4); var s = Fight(new[] { foe }, null, false); s.UsePurse(new Purse(0)); s.EndTurn(); Assert.That((s.Strength, foe.Statuses[StatusKind.Strength], s.EnemyLog[0].GiftStrength), Is.EqualTo(((Big)2, (Big)4, (Big)2)));
            s.Invincible = true; Until(s, "wish_health"); s.EndTurn(); Assert.That(s.HeroStatuses[StatusKind.Vulnerable], Is.GreaterThan((Big)0)); var before = s.Gold; Until(s, "wish_wealth"); s.EndTurn(); Assert.That((s.Gold - before, s.EnemyLog[0].GiftGold), Is.EqualTo((EnemyCatalog.ScaleLife(10, 4), EnemyCatalog.ScaleLife(10, 4))));
        }

        [Test] public void NothingReachesItUnderTheFloor()
        {
            var foe = Foe("ciempies", 4); var s = Against(foe, Hit(5)); Until(s, "emerge"); Assert.That(foe.Statuses[StatusKind.Buried], Is.EqualTo((Big)1)); var hp = foe.Hp; var r = Play(s, "hit"); Assert.That(foe.Hp, Is.EqualTo(hp)); Assert.That(r.Underground, Is.EqualTo(new[] { foe.Id })); Assert.That(s.BlowAgainst(s.Hand[0], 0), Is.EqualTo((Big)0));
            s.EndTurn(); Assert.That(foe.Statuses[StatusKind.Buried], Is.EqualTo((Big)0)); Play(s, "hit"); Assert.That(foe.Hp, Is.LessThan(hp));
        }

        [Test] public void ABigBlowDelaysTheTrain()
        {
            var foe = Foe("locomotora", 4); var s = Against(foe, Hit(foe.MaxHp.Count(100000) / 2, "axe")); s.EndTurn(); s.EndTurn(); Assert.That((foe.Statuses[StatusKind.Countdown], foe.Intent.Id), Is.EqualTo(((Big)1, "run_over")));
            var r = Play(s, "axe"); Assert.That((foe.Statuses[StatusKind.Countdown], foe.Intent.Id == "run_over"), Is.EqualTo(((Big)2, false))); Assert.That(r.Ticks, Does.Contain((foe.Id, StatusKind.Countdown, (Big)1))); s.EndTurn(); Assert.That(foe.Statuses[StatusKind.Countdown], Is.EqualTo((Big)1).Or.EqualTo((Big)2), "one turn later, or a phase");
            var other = Foe("locomotora", 4); var t = Against(other); Until(t, "run_over"); t.EndTurn(); Assert.That(other.Statuses[StatusKind.Countdown], Is.EqualTo((Big)3)); Until(t, "run_over"); t.EndTurn();
        }

        [Test] public void EveryBlowHeatsTheBull()
        {
            var foe = Foe("toro", 4); var s = Against(foe, Hit(1), Skill()); Play(s, "hit"); Play(s, "hit"); Play(s, "skill"); Assert.That(foe.Statuses[StatusKind.Boil], Is.EqualTo((Big)4)); Until(s, "furnace_breath");
            Assert.That(foe.Intent.Value, Is.EqualTo(EnemyCatalog.Scale(9, 4) + foe.Statuses[StatusKind.Boil] * EnemyCatalog.Scale(2, 4))); s.EndTurn(); Assert.That(foe.Statuses[StatusKind.Boil], Is.EqualTo((Big)1));
        }

        // ------------------------------------------------------------------ the depths

        [Test] public void TheMannequinCopiesEveryAttack()
        {
            var foe = Foe("maniqui", 5); var s = Against(foe, Hit(1)); Assert.That(foe.Intent.Hits, Is.EqualTo(1)); for (var i = 0; i < 3; i++) Play(s, "hit"); Assert.That(foe.Intent.Hits, Is.EqualTo(3)); s.EndTurn(); Assert.That(s.EnemyLog[0].Hits.Count, Is.EqualTo(3));
        }

        [Test] public void AHalvedSwarmBitesHalfAsManyTimes()
        {
            var foe = Foe("enjambre", 5); var s = Against(foe, Hit(1)); Assert.That(foe.Intent.Hits, Is.EqualTo(6)); foe.LoseHp(foe.MaxHp / 2); Play(s, "hit"); Assert.That(foe.Intent.Hits, Is.EqualTo(3)); s.EndTurn(); Assert.That(s.EnemyLog[0].Hits.Count, Is.EqualTo(3));
        }

        [Test] public void TheFirstCardOfEachTurnStaysInTheCube()
        {
            var foe = Foe("cubo", 5); var s = Against(foe, Hit(1), Huge()); var r = Play(s, "hit"); Assert.That((foe.Stomach.Count, r.Gulped[foe.Id], s.DiscardPile.Count), Is.EqualTo((1, "Golpe", 0))); Play(s, "hit"); Assert.That((foe.Stomach.Count, s.DiscardPile.Count), Is.EqualTo((1, 1)));
            s.EndTurn(); Play(s, "hit"); Assert.That((foe.Stomach.Count, foe.Statuses[StatusKind.Swallowed]), Is.EqualTo((2, (Big)2))); if (IndexOf(s, "huge") < 0) s.EndTurn(); Play(s, "huge"); Assert.That(foe.Stomach.Count, Is.EqualTo(0)); Assert.That(s.Victory, Is.True);
        }

        [Test] public void AfterItsDigestionItSpitsThemOut()
        {
            var foe = Foe("cubo", 5); var s = Against(foe, Hit(1)); Play(s, "hit"); s.EndTurn(); Assert.That(foe.Intent.Id, Is.EqualTo("digest")); var plain = foe.Intent.Value; Play(s, "hit"); Assert.That(foe.Intent.Value, Is.EqualTo(plain + EnemyCatalog.Scale(3, 5)), "one card more inside");
            s.EndTurn(); Assert.That((foe.Stomach.Count, s.EnemyLog[0].Spat, foe.Statuses[StatusKind.Swallowed]), Is.EqualTo((0, 2, Big.Zero)));
        }

        [Test] public void TheStarGoesOffByItself()
        {
            var foe = Foe("estrella", 5); var s = Against(foe); Until(s, "supernova"); var grudge = foe.Statuses[StatusKind.Grudge]; Assert.That(grudge, Is.GreaterThan(EnemyCatalog.Scale(20, 5))); s.EndTurn();
            Assert.That((foe.Alive, s.Victory, s.EnemyLog[0].Exploded, s.EnemyLog[0].Hits.Count), Is.EqualTo((false, true, true, 1))); Assert.That(s.DeathEvents.Any(d => d.GrudgeDamage == grudge), Is.True);
        }

        [Test] public void EveryCardHasItsPrice()
        {
            var foe = Foe("recaudador", 5); var s = Fight(new[] { foe }, Deck(Skill(), Huge()), false); var tax = foe.Statuses[StatusKind.Tax]; var purse = new Purse((tax + 1).Count(1000)); s.UsePurse(purse); var hp = s.Hp;
            var r = Play(s, "skill"); Assert.That((purse.Gold, r.Taxed[foe.Id], s.Hp), Is.EqualTo(((Big)1, tax, hp))); r = Play(s, "skill"); Assert.That((purse.Gold, s.Hp, r.HeroHits.Single().kind), Is.EqualTo((Big.Zero, hp - (tax - 1), "tax")));
            if (IndexOf(s, "huge") < 0) s.EndTurn(); Play(s, "huge"); Assert.That(purse.Gold, Is.GreaterThanOrEqualTo(tax + 1));
        }

        [Test] public void TheGorgonTurnsCardsToStone()
        {
            var foe = Foe("gorgona", 5); var s = Against(foe); var all = s.Hand.Count + s.DrawPile.Count; s.EndTurn(); Assert.That(foe.Stomach.Count, Is.EqualTo(2)); Assert.That(s.Hand.Concat(s.DrawPile).Concat(s.DiscardPile).Count(c => c.Id == "status_herida"), Is.EqualTo(2)); Assert.That(all, Is.EqualTo(30));
        }

        [Test] public void TheObeliskEatsWhatYouPutOnIt()
        {
            var foe = Foe("obelisco", 5); var s = Against(foe); foe.Statuses.Add(StatusKind.Weak, 3); foe.Statuses.Add(StatusKind.Vulnerable, 2); foe.Statuses.Add(StatusKind.Fire, 4); var each = foe.Statuses[StatusKind.Hollow]; s.EndTurn();
            Assert.That((foe.Statuses[StatusKind.Weak], foe.Statuses[StatusKind.Fire], foe.Statuses[StatusKind.Strength], s.EnemyLog[0].Eaten), Is.EqualTo((Big.Zero, Big.Zero, each * 3, 3)));
        }

        [Test] public void DeathWaitsForAWeakHero()
        {
            var foe = Foe("parca", 5); var s = new CombatState(Warrior, Deck(Skill()), 42, 100, new[] { foe }) { Invincible = true }; var plain = foe.Intent.Value; Play(s, "skill"); Assert.That(foe.Intent.Value, Is.EqualTo(s.Hp * 100 <= Warrior.MaxHp * 30 ? plain * 3 : plain));
            var weak = Foe("parca", 5); var t = new CombatState(Warrior, Deck(Skill()), 42, Warrior.MaxHp / 4, new[] { weak }) { Invincible = true }; Assert.That(weak.Intent.Value, Is.EqualTo(plain * 3), "from the first turn"); t.EndTurn();
        }

        [Test] public void TheMoonComesDownUnlessPushed()
        {
            var foe = Foe("luna", 5); var s = Against(foe); Until(s, "moonfall"); Assert.That(s.Turn, Is.EqualTo(5)); s.EndTurn(); Assert.That(foe.Statuses[StatusKind.Countdown], Is.EqualTo((Big)5));
            var held = Foe("luna", 5); var t = Against(held, Hit(1)); foreach (var _ in Enumerable.Range(0, 12)) { held.LoseHp(held.MaxHp * 16 / 100); Play(t, "hit"); held.Heal(9999); t.EndTurn(); Assert.That(held.Intent.Id, Is.Not.EqualTo("moonfall")); }
        }

        [Test] public void EachCommandmentForbidsOneThing()
        {
            var foe = Foe("dios", 5); var s = Against(foe, Hit(1), Skill()); s.EndTurn(); var ban = foe.Statuses[StatusKind.BanAttacks]; Assert.That(ban, Is.GreaterThan((Big)0)); Play(s, "skill"); Assert.That(foe.Statuses[StatusKind.Strength], Is.EqualTo((Big)0)); Play(s, "hit"); Assert.That(foe.Statuses[StatusKind.Strength], Is.EqualTo(ban));
            Until(s, "no_hiding"); s.EndTurn(); Assert.That((foe.Statuses[StatusKind.BanAttacks], foe.Statuses[StatusKind.BanSkills]), Is.EqualTo((Big.Zero, ban))); foe.LoseHp(foe.MaxHp / 2 + 1); Until(s, "last_commandment"); s.EndTurn();
            Assert.That(new[] { StatusKind.BanAttacks, StatusKind.BanSkills, StatusKind.Vigil }.All(k => foe.Statuses[k] > 0), Is.True);
        }

        // ------------------------------------------------------------------ where they come out

        [Test] public void EachOneComesOutOnItsFloorAndTheDeepOnesOnlyFromTheFifth()
        {
            var normals = EnemyCatalog.HordeDefinitions.Where(d => !d.Boss && !d.Elite).Select(d => d.Ai).ToList();
            for (var floor = 1; floor <= 8; floor++)
            {
                var met = new HashSet<string>(); var groups = new HashSet<string>(); var elites = new HashSet<string>(); var bosses = new HashSet<string>();
                for (var seed = 1; seed <= 4000; seed++)
                {
                    foreach (var e in EnemyCatalog.RollEncounter(new PyRandom((uint)(seed * 31 + floor)), floor, "r", 0, EnemyRoster.Expanded)) { met.Add(e.Definition.Ai); groups.Add(e.PairName ?? ""); Assert.That(EnemyCatalog.HomeFloor(e.Definition.Ai), Is.LessThanOrEqualTo(floor)); }
                    elites.Add(EnemyCatalog.RollElite(new PyRandom((uint)seed), floor, "r", 0, EnemyRoster.Expanded)[0].Definition.Ai);
                }
                for (var seed = 1; seed <= 240; seed++) { var run = new RunState(HeroKind.Warrior, seed, EnemyRoster.Expanded); for (var f = 1; f < floor; f++) run.AdvanceFloor(); bosses.Add(run.FloorBossKey()); }
                var hall = EnemyCatalog.RosterFloor(floor); bool Here(string ai) { var p = EnemyCatalog.Profile(ai); return p.MinFloor <= hall && hall <= p.MaxFloor || p.MinFloor == 5 && floor >= 5; }
                foreach (var ai in normals) if (Here(ai)) Assert.That(met, Does.Contain(ai), "floor " + floor); else if (floor < 5 && EnemyCatalog.Profile(ai).MinFloor == 5) Assert.That(met, Does.Not.Contain(ai), "floor " + floor);
                foreach (var g in EnemyCatalog.HordeGroups) Assert.That(groups.Contains(g.Name), Is.EqualTo(g.MinFloor <= hall && hall <= g.MaxFloor || g.MinFloor == 5 && floor >= 5), g.Key + " floor " + floor);
                Assert.That(elites.Before().Count(EnemyCatalog.IsHorde), Is.EqualTo((floor < 5 ? 0 : 3) + (hall == 2 || hall == 3 ? 2 : 1)), "floor " + floor); Assert.That(bosses.Before().Count(EnemyCatalog.IsHorde), Is.EqualTo(floor < 5 ? 1 : 4), "floor " + floor);
            }
        }

        [Test] public void TheirNumbersGrowWithTheFloorWithoutACeiling()
        {
            foreach (var d in EnemyCatalog.HordeDefinitions.Where(d => d.Ai != "dado" && d.Ai != "caja"))
                foreach (var (low, high) in new[] { (5, 9), (9, 30), (30, 200) })
                {
                    var a = Foe(d.Ai, low); var b = Foe(d.Ai, high); Assert.That(b.MaxHp, Is.GreaterThan(a.MaxHp * 2), d.Ai);
                    for (var i = 0; i < 6; i++) { if (a.Intent.Kind == IntentKind.Attack) Assert.That(b.Intent.Value, Is.GreaterThan(a.Intent.Value), d.Ai + " " + a.Intent.Id); a.Plan(new StatusSet(), new[] { a }); b.Plan(new StatusSet(), new[] { b }); }
                }
        }

        [Test] public void EveryFightOfTheirsCanBePlayedToTheEnd()
        {
            for (var n = 0; n < 120; n++)
            {
                var d = EnemyCatalog.HordeDefinitions[n % EnemyCatalog.HordeDefinitions.Count]; var floor = Math.Max(EnemyCatalog.Profile(d.Ai).MinFloor, 1 + n / EnemyCatalog.HordeDefinitions.Count * 5); var foe = Foe(d.Ai, floor);
                var s = Fight(new[] { foe }, Many(Hit(9), 8).Concat(Many(Guard(6), 8)).Concat(Many(Huge(), 4)), true, null, n); s.UsePurse(new Purse(100));
                for (var turn = 0; turn < 40 && !s.Finished; turn++) { while (s.Hand.Count > 0 && s.CanPlay(0) && !s.Finished) s.Play(0, s.SelectedEnemy); s.EndTurn(); }
                Assert.That(s.Victory, Is.True, d.Ai + " on floor " + floor);
            }
        }
        private static List<CardDefinition> Many(CardDefinition card, int n) => Enumerable.Range(0, n).Select(_ => card.Copy()).ToList();

        [Test] public void PruebasListsThemAfterTheVarietyOnes()
        {
            const EnemyRoster x = EnemyRoster.Expanded; Assert.That(EnemyCatalog.EncounterTotal(x), Is.EqualTo(123 + CrowdProbe.Fights));
            Assert.That(new[] { 83, 98, 99, 106, 107, 118, 123, 124 + CrowdProbe.Fights }.Select(i => EnemyCatalog.EncounterLabel(i, x)), Is.EqualTo(new[] { "Espantapájaros", "Estrella Caída (piso 5 o más)", "Planta Carnívora", "Eco de Tinta (piso 5 o más)", "Grupo: Maizal Maldito", "Grupo: Fin del Mundo (piso 5 o más)", "Grupo: Tinta y Sangre (piso 5 o más)", "Al azar" }));
            Assert.That((EnemyCatalog.EliteLabel(18, x), EnemyCatalog.EliteLabel(24, x)), Is.EqualTo(("Doctor de la Peste", "Obelisco del Vacío (piso 5 o más)"))); Assert.That((EnemyCatalog.BossLabel(16, x), EnemyCatalog.BossLabel(22, x)), Is.EqualTo(("El Roble Devorador", "El Dios Olvidado (piso 5 o más)")));
            Assert.That(EnemyCatalog.CreateEncounter(118, 5, "r", x).Select(e => e.Definition.Ai), Is.EqualTo(new[] { "estrella", "enjambre" }));
        }

        // ------------------------------------------------------------------ on the screen

        private static GameContext game;
        internal static GameContext Game()
        {
            if (game != null) return game;
            var render = new NullRender(); var art = new Art(render, new FileAssets()); art.LoadCore();
            return game = new GameContext(new Canvas(render), art, new SoundPlayer(null), new Preferences(), null) { Data = new GameData(new FileAssets()) };
        }
        private static CombatScene Scene(List<EnemyState> enemies) { var run = new RunState(HeroKind.Rogue, 42, EnemyRoster.Expanded); var state = run.CreateCombat(enemies); state.Invincible = true; return new CombatScene(Game(), state, run.OwnedRelics); }
        private static void Frames(CombatScene scene, int n) { var g = Game(); for (var i = 0; i < n; i++) { scene.Update(1f / 30f); if (i % 6 == 0) { g.Canvas.BeginFrame(); scene.Draw(g.Canvas); g.Canvas.EndFrame(); } } }

        [Test] public void EveryOneHasItsSheetItsLightAndARowForEachMove()
        {
            foreach (var d in EnemyCatalog.HordeDefinitions)
            {
                var sheet = Game().Art.SheetForEnemy(d.Name); Assert.That(sheet.Id, Is.EqualTo(d.AssetId)); Assert.That(sheet.HasHalo && EnemyAnimator.Styles.ContainsKey(sheet.Id), Is.True, d.Ai); Assert.That((sheet.IsBoss, sheet.IsElite), Is.EqualTo((d.Boss || d.Elite, d.Elite)), d.Ai);
                foreach (var clip in new[] { "idle", "attack", "cast", "hurt", "death" }) Assert.That(sheet.Animations.ContainsKey(clip), Is.True, d.Ai + " " + clip); Assert.That(sheet.Animations.ContainsKey("heavy"), Is.EqualTo(d.Boss || d.Elite), d.Ai);
                Assert.That(sheet.Moves.Keys, Is.EquivalentTo(EnemyCatalog.Profile(d.Ai).Moves.Where(m => m != "stunned")), d.Ai);
                foreach (var hurt in new[] { false, true })
                {
                    var e = Foe(d.Ai, 5); if (hurt) e.LoseHp(e.MaxHp * 3 / 5);
                    for (var i = 0; i < 12; i++) { if (e.Intent.Kind == IntentKind.Attack) Assert.That(sheet.StrikeSeconds(sheet.AnimationForMove(e.Intent.Id, "idle")).Length, Is.GreaterThan(0), d.Ai + " " + e.Intent.Id); e.Plan(new StatusSet(), new[] { e }); }
                }
            }
            Assert.That(Game().Art.SheetForEnemy("Estrella Caída").Terminal, Is.EqualTo(new[] { "nova" }));
        }

        [Test] public void TheirFightsAndTheirGroupsRunOnTheScreen()
        {
            var fights = EnemyCatalog.HordeDefinitions.Select(d => new List<EnemyState> { Foe(d.Ai, 5) }).Concat(EnemyCatalog.HordeGroups.Select(g => EnemyCatalog.CreateGroup(g.Key, g.MinFloor, "g")));
            foreach (var enemies in fights)
            {
                var where = string.Join("+", enemies.Select(e => e.Definition.Ai)); var scene = Scene(enemies); Frames(scene, 20);
                for (var turn = 0; turn < 6 && !scene.State.Finished; turn++)
                {
                    for (var k = 0; k < 3; k++) { var i = Enumerable.Range(0, scene.State.Hand.Count).Where(j => scene.State.CanPlay(j)).DefaultIfEmpty(-1).First(); if (i < 0) break; scene.HandleEvent(new InputEvent(EventType.KeyDown, key: Key.D1 + i)); Assert.DoesNotThrow(() => Frames(scene, 25), where + " card"); }
                    foreach (var e in scene.State.Enemies.Where(e => e.Alive)) Assert.DoesNotThrow(() => Tooltip.Intent(Game(), e, e.HitDamage(scene.State.HeroStatuses), scene.State), where);
                    scene.HandleEvent(new InputEvent(EventType.KeyDown, key: Key.E)); Assert.DoesNotThrow(() => Frames(scene, 150), where + " turn " + turn);
                }
            }
        }

        [Test] public void TheirStatusesAreInTheGlossaryWithIcons()
        {
            var g = Game().Data.Glossary; var art = Game().Art;
            foreach (var pair in EnemyCatalog.HordeStatusNames)
            { Assert.That(g.StatusName[pair.Key], Is.EqualTo(pair.Value)); Assert.That(art.HasIcon(g.StatusIconOf(pair.Value)), Is.True, pair.Value + " icon"); Assert.That(g.StatusShortText(pair.Value, 3), Does.Not.Contain("{n}")); Assert.That(g.IsBuffStatus(pair.Value), Is.True, pair.Value); }
        }

        /// <summary>No rule of theirs may be mute: every blow that depends on the fight says on what, and what that is now.</summary>
        [Test] public void TheTooltipAndTheBannerSayWhatTheyDo()
        {
            var ctx = Game(); var g = ctx.Data.Glossary; var seen = new HashSet<HordeAim>();
            foreach (var d in EnemyCatalog.HordeDefinitions)
            {
                var foe = Foe(d.Ai, 5); var s = Fight(new[] { foe }, Deck(Skill(4))); s.UsePurse(new Purse(300));
                for (var i = 0; i < 9 && !s.Finished; i++)
                {
                    var lines = string.Join(" | ", Tooltip.IntentLines(ctx, foe, foe.HitDamage(s.HeroStatuses), s)); Assert.That(lines, Does.Not.Contain("fortalecerse").And.Not.Contain("debilitarte"), d.Ai + " " + foe.Intent.Id);
                    var x = foe.Intent.Extras; if (x.Aim != HordeAim.None && x.Aim != HordeAim.Toll) { seen.Add(x.Aim); Assert.That(lines.Split('|').Length, Is.GreaterThan(1), d.Ai); }
                    var intent = foe.Intent; s.EndTurn(); Assert.That(ActionBanners.Describe(g, d.Name, intent, s.EnemyLog.First(a => a.Index == 0)).detail, Is.Not.Empty, d.Ai + " " + intent.Id);
                }
            }
            Assert.That(seen.Count, Is.EqualTo(Enum.GetValues(typeof(HordeAim)).Length - 2));
        }

        /// <summary>A rule that changes life or statuses in the enemies' turn must be in the film, or the bars jump to their last value.</summary>
        [Test] public void EverythingTheyChangeInTheirTurnIsInTheFilm()
        {
            foreach (var d in EnemyCatalog.HordeDefinitions)
            {
                var foe = Foe(d.Ai, 5); var s = Fight(new[] { foe }, Deck(Hit(3), Skill(4))); s.UsePurse(new Purse(300)); s.Filming = true;
                for (var i = 0; i < 8 && foe.Alive && !s.Finished; i++)
                {
                    s.Play(0, 0); s.EndTurn(); if (!foe.Alive || s.Finished) break; var last = s.Film.Last(); Assert.That((last.EnemyHp[0], last.EnemyBlock[0] >= 0), Is.EqualTo((foe.Hp, true)), d.Ai);
                    foreach (var kind in foe.Statuses.Active) Assert.That(last.EnemyStatuses[0][kind], Is.EqualTo(foe.Statuses[kind]), d.Ai + " " + kind); foreach (var kind in last.EnemyStatuses[0].Active) Assert.That(foe.Statuses[kind], Is.EqualTo(last.EnemyStatuses[0][kind]), d.Ai + " " + kind);
                }
            }
        }
    }
}
