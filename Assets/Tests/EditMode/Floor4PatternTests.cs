using System.Collections.Generic;
using System.Linq;
using LastWish.Domain;
using NUnit.Framework;
using static LastWish.Tests.Floor1Kit;

namespace LastWish.Tests
{
    /// <summary>Planned intent sequences of the 15 floor-4 enemies (phases and alternatives) and the catalog of La Forja en Llamas.</summary>
    [OriginalFloors]
    public sealed class Floor4PatternTests
    {
        private static EnemyState Four(string ai, string id = "e0") => EnemyCatalog.Create(ai, 4, id);

        /// <summary>A Herrero always has its weapon ready here: the sequence is the one of a fight where nobody breaks it.</summary>
        private static void Cycle(string ai, params string[] expected)
        {
            var enemy = Four(ai);
            var field = new List<EnemyState> { enemy };
            var seen = new List<EnemyIntent> { enemy.Intent };
            var ids = new List<string> { enemy.Intent.Id };
            while (ids.Count < expected.Length * 2) { enemy.Plan(new StatusSet(), field); ids.Add(enemy.Intent.Id); seen.Add(enemy.Intent); }
            Assert.That(ids, Is.EqualTo(expected.Concat(expected)), ai);
            foreach (var intent in seen)
            {
                Assert.That(intent.Name, Is.Not.Empty, ai + " " + intent.Id);
                Assert.That(intent.Description, Is.Not.Empty, ai + " " + intent.Id);
                Assert.That(EnemyCatalog.Profile(ai).Moves, Does.Contain(intent.Id), ai + " lists " + intent.Id);
            }
        }

        [Test] public void TheCatalogHasFifteenFloorFourEnemies()
        {
            var defs = EnemyCatalog.Floor4Definitions;
            Assert.That(defs.Count, Is.EqualTo(15));
            Assert.That(defs.Count(d => EnemyCatalog.Profile(d.Ai).Tier == EnemyTier.Normal), Is.EqualTo(6));
            Assert.That(defs.Count(d => EnemyCatalog.Profile(d.Ai).Tier == EnemyTier.Minion), Is.EqualTo(3));
            Assert.That(defs.Count(d => d.Elite), Is.EqualTo(3));
            Assert.That(defs.Count(d => d.Boss), Is.EqualTo(3));
            foreach (var list in new[] { EnemyCatalog.AllDefinitions.Select(d => d.Name).ToList(), EnemyCatalog.AllDefinitions.Select(d => d.Ai).ToList() })
                Assert.That(list.Distinct().Count(), Is.EqualTo(list.Count), "names and ais are unique");
            var assets = EnemyCatalog.AllDefinitions.Select(d => d.AssetId).ToList();
            foreach (var d in defs)
            {
                Assert.That(assets.Count(a => a == d.AssetId), Is.EqualTo(1), d.AssetId + " is its own sheet");
                var p = EnemyCatalog.Profile(d.Ai);
                Assert.That((p.MinFloor, p.MaxFloor), Is.EqualTo((4, 4)), d.Ai);
                Assert.That(EnemyCatalog.IsFloor4(d.Ai), Is.True);
                Assert.That(EnemyCatalog.IsFloor3(d.Ai), Is.False);
                Assert.That(p.Title, Is.Not.Empty); Assert.That(p.Mechanics.Count, Is.GreaterThan(0));
                foreach (var ai in p.Summons) Assert.That(EnemyCatalog.Definition(ai), Is.Not.Null);
            }
            Assert.That(EnemyCatalog.IsFloor4("abanderado"), Is.False);
            Assert.That(EnemyCatalog.IsFloor4("espectro"), Is.False);
        }

        [Test] public void EveryEnemyRepeatsItsCycle()
        {
            Cycle("fundidor", "ladle", "stoke", "splash");
            Cycle("sabueso", "ember_bite", "ember_leap", "ember_howl");
            Cycle("yunque", "dead_weight", "temper", "toll");
            Cycle("fuelle", "deep_breath", "nozzle_ram", "flare");
            Cycle("carcelero", "red_chain", "shackles", "drag");
            Cycle("salamandra", "lava_spit", "tail_lash", "fire_feast");
            Cycle("ascuilla", "crackle", "kindle");
            Cycle("coraza", "raise_shield", "empty_slash");
            Cycle("aprendiz", "bring_iron", "hot_tongs");
            Cycle("capataz", "raise_mail", "whip_lash", "crack_whip", "hot_brand");
            Cycle("piromante", "fire_seeds", "detonate", "flame_wall", "meteor");
            Cycle("horno", "feed_fire", "fire_belch", "iron_press");
            Cycle("herrero", "forge_sword", "soul_sword", "call_apprentice", "forge_maul", "soul_maul");
            Cycle("reina_ceniza", "ash_rain", "burning_feathers", "ember_brood", "phoenix_flight");
            Cycle("coloso_escoria", "slag_fists", "cool_crust", "lava_stomp", "crush");
        }

        [Test] public void EveryEnemyHasDifferentAttacks()
        {
            foreach (var d in EnemyCatalog.Floor4Definitions)
            {
                var e = Four(d.Ai); var field = new[] { e }; var attacks = new HashSet<string>();
                for (var i = 0; i < 12; i++) { if (e.Intent.Kind == IntentKind.Attack) attacks.Add(e.Intent.Id); e.Plan(new StatusSet(), field); }
                Assert.That(attacks.Count, Is.GreaterThanOrEqualTo(EnemyCatalog.Profile(d.Ai).Tier == EnemyTier.Minion ? 1 : 2), d.Ai);
            }
        }

        [Test] public void IntentNumbersAndKindsFollowTheTables()
        {
            var smelter = Four("fundidor").Intent;
            Assert.That((smelter.Kind, smelter.Value), Is.EqualTo((IntentKind.Attack, EnemyCatalog.Scale(7, 4))));
            Assert.That(smelter.Debuffs.Single(), Is.EqualTo(new StatusAmount(StatusKind.Embers, 4)));
            Assert.That(Four("sabueso").Statuses[StatusKind.Molten], Is.EqualTo(1));
            Assert.That(Four("yunque").Statuses[StatusKind.Crust], Is.EqualTo(4));
            Assert.That(Four("reina_ceniza").Statuses[StatusKind.Cinder], Is.EqualTo(2));
            Assert.That(Four("coloso_escoria").Statuses[StatusKind.Shell], Is.EqualTo(10));
            Assert.That(Four("capataz").Intent.Extras.Summons.Single(), Is.EqualTo(new SummonSpec("coraza", 1, 1.0, false)));
            var smith = Four("herrero"); var field = new[] { smith };
            Assert.That((smith.Intent.Kind, smith.Intent.Buffs.Single()), Is.EqualTo((IntentKind.Attack, new StatusAmount(StatusKind.Weapon, 5))));
            smith.Plan(new StatusSet(), field);
            Assert.That((smith.Intent.Hits, smith.Intent.Extras.NeedsWeapon), Is.EqualTo((4, true)));
            Assert.That(smith.Intent.Extras.SetSelf.Single(), Is.EqualTo(new StatusAmount(StatusKind.Weapon, 0)), "the weapon is used up");
            Assert.That(EnemyCatalog.Create("coloso_escoria", 1, "x").MaxHp, Is.EqualTo(185), "base HP on floor 1 (Pruebas)");
        }

        [Test] public void PhasesTriggerOnceAtHalfHpAndRestartTheCycle()
        {
            foreach (var (ai, phase, next) in new[] { ("capataz", "overtime", "raise_mail"), ("piromante", "inferno", "fire_seeds"), ("horno", "core_melt", "feed_fire"),
                ("herrero", "melt_souls", "forge_lance"), ("coloso_escoria", "molten_heart", "lava_stomp") })
            {
                var e = Four(ai); var field = new List<EnemyState> { e };
                e.Plan(new StatusSet(), field);
                e.LoseHp(e.Hp - e.MaxHp / 2);
                e.Plan(new StatusSet(), field);
                Assert.That(e.Intent.Id, Is.EqualTo(phase), ai);
                e.Plan(new StatusSet(), field);
                Assert.That(e.Intent.Id, Is.EqualTo(next), ai + " restarts its cycle");
                for (var i = 0; i < 8; i++)
                {
                    e.Plan(new StatusSet(), field); Assert.That(e.Intent.Id, Is.Not.EqualTo(phase), ai + " only once");
                    Assert.That(EnemyCatalog.Profile(ai).Moves, Does.Contain(e.Intent.Id));
                }
            }
        }

        [Test] public void GroupsAndBossFightsOfFloorFour()
        {
            Assert.That(EnemyCatalog.Floor4Groups.Count, Is.EqualTo(6));
            foreach (var g in EnemyCatalog.Floor4Groups)
            {
                var enemies = EnemyCatalog.CreateGroup(g.Key, 4, "g");
                Assert.That(enemies.Count, Is.EqualTo(2), g.Key + ": a pair, so the trio roll has room for a third");
                Assert.That(enemies.Any(e => EnemyCatalog.IsFloor4(e.Definition.Ai)), Is.True, g.Key);
                Assert.That(enemies.All(e => e.PairName == g.Name), Is.True);
                Assert.That(enemies.Any(e => EnemyField.IsLarge(e.Definition)), Is.False, g.Key);
                Assert.That(g.Synergy, Is.Not.Empty);
                Assert.That((g.MinFloor, g.MaxFloor), Is.EqualTo((4, 4)));
            }
            var keys = EnemyCatalog.AllGroups.Select(g => g.Key).Concat(EnemyCatalog.Pairs.Select(p => p.Key)).ToList();
            Assert.That(keys.Distinct().Count(), Is.EqualTo(keys.Count), "every group key is unique");
            foreach (var ai in EnemyCatalog.Floor4Definitions.Where(d => EnemyCatalog.Profile(d.Ai).Tier == EnemyTier.Normal).Select(d => d.Ai))
                Assert.That(EnemyCatalog.Floor4Groups.Any(g => g.Members.Contains(ai)), Is.True, ai + " is in some group");
            Assert.That(EnemyCatalog.FloorBossKeys(4).Before(), Is.EqualTo(new[] { "herrero", "reina_ceniza", "coloso_escoria", "toro" }));
            foreach (var key in EnemyCatalog.FloorBossKeys(4)) Assert.That(EnemyCatalog.CreateBoss(key, 4).Single().Id, Is.EqualTo("boss_f4"));
            Assert.That(EnemyCatalog.FloorElites(4).Before(), Is.EqualTo(new[] { "verdugo", "bruja", "gargola", "minotauro", "escorpion", "capataz", "piromante", "horno", "locomotora" }));
        }

        [Test] public void PruebasListsAddFloorFourAtTheEnd()
        {
            const EnemyRoster x = EnemyRoster.Expanded;
            Assert.That(EnemyCatalog.EncounterTotal(x), Is.EqualTo(123 + CrowdProbe.Fights));
            Assert.That(EnemyCatalog.EncounterLabel(54, x), Is.EqualTo("Grupo: Vanguardia Infernal (piso 3)"));
            Assert.That(EnemyCatalog.EncounterLabel(55, x), Is.EqualTo("Fundidor (piso 4)"));
            Assert.That(EnemyCatalog.EncounterLabel(60, x), Is.EqualTo("Salamandra de Lava (piso 4)"));
            Assert.That(EnemyCatalog.EncounterLabel(61, x), Is.EqualTo("Grupo: Boca del Horno (piso 4)"));
            Assert.That(EnemyCatalog.EncounterLabel(66, x), Is.EqualTo("Grupo: Vigías de Hierro (piso 4)"));
            Assert.That(EnemyCatalog.EncounterLabel(67, x), Is.EqualTo("Vela Maldita"), "then the variety enemies");
            Assert.That(EnemyCatalog.EliteList(x).Count, Is.EqualTo(26 + CrowdProbe.Elites));
            Assert.That(EnemyCatalog.EliteLabel(15, x), Is.EqualTo("Capataz de la Forja (piso 4)"));
            Assert.That(EnemyCatalog.EliteLabel(27 + CrowdProbe.Elites, x), Is.EqualTo("Al azar"));
            Assert.That(EnemyCatalog.BossKeys(x).Count, Is.EqualTo(22 + CrowdProbe.Bosses));
            Assert.That(EnemyCatalog.BossLabel(13, x), Is.EqualTo("El Herrero de Almas (piso 4)"));
            Assert.That(EnemyCatalog.BossLabel(15, x), Is.EqualTo("El Coloso de Escoria (piso 4)"));
            Assert.That(EnemyCatalog.BossLabel(23 + CrowdProbe.Bosses, x), Is.EqualTo("Por semilla"));
            Assert.That(EnemyCatalog.BossFightFloor("reina_ceniza"), Is.EqualTo(4));
        }

        [Test] public void EveryFloorFourEnemyHasASheetWithItsMoves()
        {
            foreach (var d in EnemyCatalog.Floor4Definitions)
            {
                var text = System.IO.File.ReadAllText(RepoFile("Assets/Resources/Game/Enemies/" + d.AssetId + "_sheet.json"));
                var profile = EnemyCatalog.Profile(d.Ai);
                foreach (var move in profile.Moves) Assert.That(text, Does.Contain("\"" + move + "\":"), d.Ai + " " + move);
                Assert.That(text.Contains("\"boss\": true"), Is.EqualTo(EnemyField.IsLarge(d)), d.Ai + " size");
                foreach (var ext in new[] { "_sheet.png", "_sheet.png.meta", "_halo.png", "_halo.png.meta", "_sheet.json.meta" })
                    Assert.That(System.IO.File.Exists(RepoFile("Assets/Resources/Game/Enemies/" + d.AssetId + ext)), Is.True, d.AssetId + ext);
                if (profile.Tier == EnemyTier.Minion) Assert.That(text, Does.Contain("\"spawn\":"), d.Ai + " arrives with a spawn animation");
            }
        }

        [Test] public void FloorFourStatusNamesCollideWithNothing()
        {
            var files = new[] { "Assets/Resources/Game/Data/cards.json", "Assets/Resources/Game/Data/relics.json", "Assets/Resources/Game/Data/enemies.json",
                "Assets/Scripts/Domain/EnemyPatterns.Generated.cs" }.Select(f => (f, System.IO.File.ReadAllText(RepoFile(f)))).ToList();
            var earlier = EnemyCatalog.ExpansionStatusNames.Values.Concat(EnemyCatalog.Floor2StatusNames.Values).Concat(EnemyCatalog.Floor3StatusNames.Values).ToList();
            foreach (var name in EnemyCatalog.Floor4StatusNames.Values)
            {
                Assert.That(earlier, Does.Not.Contain(name));
                var word = new System.Text.RegularExpressions.Regex("(?<![\\wÁÉÍÓÚáéíóúñÑ])" + name + "(?![\\wáéíóúñ])");
                foreach (var (file, text) in files) Assert.That(word.IsMatch(text), Is.False, name + " already appears in " + file);
            }
        }
    }
}
