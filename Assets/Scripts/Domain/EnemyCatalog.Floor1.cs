using System;
using System.Collections.Generic;
using System.Linq;

namespace LastWish.Domain
{
    /// <summary>
    /// The floor-1 expansion (hand-written; the generated catalog is never touched): 17 enemies, 6 groups,
    /// 3 boss fights (one of them two linked bosses) and the roster-aware rolls and Pruebas lists.
    /// </summary>
    public static partial class EnemyCatalog
    {
        private static IReadOnlyList<EnemyDefinition> expansionDefinitions;
        private static Dictionary<string, EnemyProfile> profiles;
        private static IReadOnlyList<EncounterGroup> groups;
        private static IReadOnlyList<BossEncounter> bossEncounters;

        /// <summary>The 17 new enemies: 7 normals, 3 minions, 3 elites and 4 bosses.</summary>
        public static IReadOnlyList<EnemyDefinition> ExpansionDefinitions => expansionDefinitions ??= Array.AsReadOnly(new[] {
            new EnemyDefinition("madre_larva", "Madre Larva", "broodmother", 44),
            new EnemyDefinition("erizo", "Erizo de Hueso", "bonehog", 40),
            new EnemyDefinition("sapo", "Sapo Glotón", "toad", 50),
            new EnemyDefinition("cuervo", "Cuervo Carroñero", "crow", 32),
            new EnemyDefinition("rata", "Rata de Cripta", "rat", 20),
            new EnemyDefinition("escarabajo", "Escarabajo Acorazado", "beetle", 36),
            new EnemyDefinition("cieno", "Cieno Mayor", "ooze", 54),
            new EnemyDefinition("larva", "Larva", "larva", 9),
            new EnemyDefinition("cieno_menor", "Cieno Menor", "ooze_small", 14),
            new EnemyDefinition("vibora", "Víbora", "viper", 12),
            new EnemyDefinition("rey_rata", "Rey Rata", "ratking", 84, false, true),
            new EnemyDefinition("coloso", "Coloso de la Forja", "colossus", 96, false, true),
            new EnemyDefinition("duelista", "Duelista Espectral", "duelist", 80, false, true),
            new EnemyDefinition("inquisidor", "El Gran Inquisidor", "inquisitor", 144, true),
            new EnemyDefinition("sierpe", "La Sierpe Mudapiel", "serpent", 132, true),
            new EnemyDefinition("sepulturero", "El Sepulturero", "gravedigger", 84, true),
            new EnemyDefinition("planidera", "La Plañidera", "mourner", 64, true),
        });

        /// <summary>The 19 original definitions first, then the floor-1 expansion, then floors 2, 3 and 4.</summary>
        public static IEnumerable<EnemyDefinition> AllDefinitions => Definitions.Concat(ExpansionDefinitions).Concat(Floor2Definitions).Concat(Floor3Definitions).Concat(Floor4Definitions).Concat(VarietyDefinitions).Concat(HordeDefinitions).Concat(CrowdDefinitions);

        /// <summary>Spanish names of the expansion statuses (no collisions with cards, relics, identities or intents).</summary>
        public static readonly IReadOnlyDictionary<StatusKind, string> ExpansionStatusNames = new Dictionary<StatusKind, string> {
            [StatusKind.Thorns] = "Pinchos", [StatusKind.Shell] = "Blindaje", [StatusKind.Carrion] = "Carroña", [StatusKind.Swallowed] = "Buche",
            [StatusKind.Focus] = "Carga", [StatusKind.Parry] = "Desvío", [StatusKind.Vigil] = "Vigilancia",
        };
        /// <summary>The only two glossary terms the expansion adds (they are highlighted in texts).</summary>
        public static readonly IReadOnlyList<string> ExpansionTermNames = Array.AsReadOnly(new[] { "Aturdido", "Esbirro" });

        private static StatusAmount[] S(params (StatusKind k, int n)[] list) => list.Select(p => new StatusAmount(p.k, p.n)).ToArray();
        private static string[] L(params string[] a) => a;

        private static Dictionary<string, EnemyProfile> BuildProfiles()
        {
            var list = new[] {
                new EnemyProfile { Ai = "madre_larva", Tier = EnemyTier.Normal, SoloPool = true, Identity = "Invocadora", Title = "Pone Larvas sin parar; si no caben más, fortalece y cura a su camada.",
                    Mechanics = L("Invoca Larvas (nunca hay más de 3 enemigos en pantalla; como mucho 4 por combate).", "Las Larvas no dan oro."),
                    Summons = L("larva"), SummonBudget = 4, Moves = L("lay", "feed", "spit") },
                new EnemyProfile { Ai = "erizo", Tier = EnemyTier.Normal, SoloPool = true, Identity = "Pinchos", Title = "Cada carta tuya que lo dañe te devuelve daño. Más cartas, más pinchazos.",
                    Mechanics = L("Pinchos: cada carta tuya que le haga daño te hace tanto daño como Pinchos tenga (una vez por carta)."),
                    StartStatuses = S((StatusKind.Thorns, 2)), Moves = L("roll", "bristle", "quills") },
                new EnemyProfile { Ai = "sapo", Tier = EnemyTier.Normal, SoloPool = true, Identity = "Glotón", Title = "Se traga cartas de tu descarte; las recuperas al matarlo.",
                    Mechanics = L("Buche: las cartas que se traga vuelven a tu descarte cuando muere."), Moves = L("tongue", "swallow", "belly") },
                new EnemyProfile { Ai = "cuervo", Tier = EnemyTier.Normal, SoloPool = true, Identity = "Carroña", Title = "Cada vez que muere otro enemigo gana Fuerza y se cura. Mátalo primero.",
                    Mechanics = L("Carroña: cuando muere otro enemigo gana 2 de Fuerza y se cura 6 (los esbirros invocados no lo alimentan)."),
                    StartStatuses = S((StatusKind.Carrion, 2)), Moves = L("peck", "caw", "gouge") },
                new EnemyProfile { Ai = "rata", Tier = EnemyTier.Normal, SoloPool = false, Identity = "Manada", Title = "Muerde más fuerte cuantas más ratas siguen vivas.",
                    Mechanics = L("Manada: +1 de daño por cada otra Rata viva."), Moves = L("pack_bite", "squeak") },
                new EnemyProfile { Ai = "escarabajo", Tier = EnemyTier.Normal, SoloPool = true, Identity = "Blindaje", Title = "Conserva su escudo entre turnos y embiste con él. Rómpelo de golpe.",
                    Mechanics = L("Blindaje: al empezar su turno conserva hasta 12 de escudo en lugar de perderlo."),
                    StartStatuses = S((StatusKind.Shell, 12)), Moves = L("curl", "horn", "ram") },
                new EnemyProfile { Ai = "cieno", Tier = EnemyTier.Normal, SoloPool = true, Identity = "División", Title = "Al bajar a la mitad de vida se parte en dos Cienos Menores.",
                    Mechanics = L("División: con la mitad de vida o menos se parte en dos Cienos Menores con la mitad de su vida cada uno (sí dan oro)."),
                    Spawns = L("cieno_menor"), Moves = L("engulf", "sticky", "gel", "split") },
                new EnemyProfile { Ai = "larva", Tier = EnemyTier.Minion, Identity = "Camada", Title = "Débil, pero gana Fuerza si la dejas vivir.",
                    Mechanics = L("Esbirro invocado: no da oro."), Moves = L("gnaw", "harden") },
                new EnemyProfile { Ai = "cieno_menor", Tier = EnemyTier.Minion, Identity = "Fragmento", Title = "Un pedazo de Cieno: poca vida, pero muerde.",
                    Mechanics = L("Fragmento del Cieno Mayor: sí da oro."), Moves = L("nibble", "glob") },
                new EnemyProfile { Ai = "vibora", Tier = EnemyTier.Minion, Identity = "Nidada", Title = "Cría de la Sierpe: envenena con cada mordisco.",
                    Mechanics = L("Esbirro invocado: no da oro."), Moves = L("venom_fang", "lurk") },
                new EnemyProfile { Ai = "rey_rata", Tier = EnemyTier.Elite, HasPhase = true, Identity = "Plaga", Title = "Llama a su manada de ratas y las fortalece. Sin ratas, es mucho más débil.",
                    Mechanics = L("Invoca Ratas de Cripta (máximo 3 enemigos en pantalla; como mucho 5 por combate); las ratas invocadas no dan oro.", "Con la mitad de vida: Furia de la Plaga (+3 de Fuerza y otra Rata)."),
                    Summons = L("rata"), SummonBudget = 5, Moves = L("call_swarm", "rally", "royal_bite", "court_feast", "tail_whip", "plague_fury") },
                new EnemyProfile { Ai = "coloso", Tier = EnemyTier.Elite, HasPhase = true, Identity = "Golpe cargado", Title = "Carga un Martillo Pilón enorme: quítale vida mientras se concentra y quedará aturdido.",
                    Mechanics = L("Carga: tras Avivar la Caldera, si le quitas tanta vida como su Carga antes de que actúe, queda Aturdido y pierde el Martillo Pilón.", "Con la mitad de vida: Sobrecalentar (Carga 20, Martillo 28)."),
                    Moves = L("iron_step", "stoke", "pile_driver", "stunned", "overheat") },
                new EnemyProfile { Ai = "duelista", Tier = EnemyTier.Elite, HasPhase = true, Riposte = 6, Identity = "Desvío", Title = "Desvía el primer golpe tras ponerse en guardia y te responde. Abre con golpes pequeños.",
                    Mechanics = L("Desvío: anula por completo el próximo golpe que recibe; si fue durante una de tus cartas, al terminarla te responde con 6 de daño (Réplica).", "Con la mitad de vida: Segundo Aliento (2 Desvío y 2 de Fuerza)."),
                    StartStatuses = S((StatusKind.Parry, 1)), Moves = L("en_garde", "lunge", "feint", "fleche", "second_wind") },
                new EnemyProfile { Ai = "inquisidor", Tier = EnemyTier.Boss, HasPhase = true, Title = "Castiga jugar muchas cartas, confisca tu Fuerza y te arranca el escudo.",
                    Mechanics = L("Vigilancia: desde tu 4.ª carta de cada turno, cada carta que juegues le da 1 de Fuerza.", "Con la mitad de vida: Auto de Fe (castiga desde tu 3.ª carta)."),
                    StartStatuses = S((StatusKind.Vigil, 3)), Moves = L("edict", "confiscate", "verdict", "judgment", "expiation", "auto_de_fe", "pyre") },
                new EnemyProfile { Ai = "sierpe", Tier = EnemyTier.Boss, HasPhase = true, Title = "Invoca víboras y muda la piel para librarse de tu veneno y tus elementos.",
                    Mechanics = L("Muda: se quita todos sus perjuicios y elementos y los convierte en escudo.", "Invoca Víboras (no dan oro; como mucho 4 por combate).", "Con la mitad de vida: Piel Nueva (se libra de todo y se cura)."),
                    Summons = L("vibora"), SummonBudget = 4, Moves = L("brood", "hiss", "fangs", "constrict", "molt", "new_skin", "brood_frenzy", "death_bite", "tail") },
                new EnemyProfile { Ai = "sepulturero", Tier = EnemyTier.Boss, Title = "Protege a su hermana y la desentierra si cae.",
                    Mechanics = L("Si cae La Plañidera, cava su tumba y al turno siguiente la desentierra con la mitad de su vida (una vez por combate). Quítale 16 de vida mientras cava (Carga) para impedirlo."),
                    Spawns = L("planidera"), Moves = L("dig_in", "shovel", "requiem", "dig_grave", "exhume", "stunned", "grief", "shovel_heavy", "slab") },
                new EnemyProfile { Ai = "planidera", Tier = EnemyTier.Boss, Title = "Debilita al héroe y fortalece a su hermano.",
                    Mechanics = L("Si cae El Sepulturero, absorbe su alma: gana su Fuerza más 3 y se cura."),
                    Moves = L("lament", "wail", "requiem", "soul_drain", "banshee", "curse", "last_wail") },
            };
            var all = list.ToDictionary(p => p.Ai);
            foreach (var p in BuildFloor2Profiles()) all.Add(p.Ai, p);
            foreach (var p in BuildFloor3Profiles()) all.Add(p.Ai, p);
            foreach (var p in BuildFloor4Profiles()) all.Add(p.Ai, p);
            foreach (var p in BuildVarietyProfiles()) all.Add(p.Ai, p);
            foreach (var p in BuildHordeProfiles().Concat(BuildFairProfiles()).Concat(BuildCrowdProfiles())) all.Add(p.Ai, p);
            return all;
        }

        /// <summary>Profiles of the expansion enemies (floors 1-4) by ai.</summary>
        public static IReadOnlyDictionary<string, EnemyProfile> Profiles => profiles ??= BuildProfiles();
        /// <summary>The expansion profile, or null for the original enemies.</summary>
        public static EnemyProfile Profile(string ai) => ai != null && Profiles.TryGetValue(ai, out var p) ? p : null;
        public static bool IsExpansion(string ai) => ai != null && Profiles.ContainsKey(ai);

        public static IReadOnlyList<EncounterGroup> Groups => groups ??= Array.AsReadOnly(new[] {
            new EncounterGroup { Key = "plaga", Name = "La Plaga", Members = L("rata", "rata", "rata"), Synergy = "Tres Ratas de Cripta: cuantas más quedan vivas, más fuerte muerde cada una." },
            new EncounterGroup { Key = "carrona", Name = "Festín de Carroña", Members = L("madre_larva", "cuervo"), Synergy = "La Madre Larva te entretiene con su camada; si ella cae, el Cuervo se ceba con su cuerpo." },
            new EncounterGroup { Key = "pantano", Name = "Banquete del Pantano", Members = L("sapo", "babosa"), Synergy = "La Babosa corroe tu escudo mientras el Sapo se traga tus cartas." },
            new EncounterGroup { Key = "bandada", Name = "Bandada Hambrienta", Members = L("cuervo", "murcielago"), Synergy = "El Murciélago te desangra; si cae, el Cuervo se alimenta de él." },
            new EncounterGroup { Key = "fortin", Name = "Fortín de Pinchos", Members = L("escarabajo", "erizo"), Synergy = "El Escarabajo acumula escudo y el Erizo castiga cada carta que lo daña." },
            new EncounterGroup { Key = "cripta", Name = "Cripta Infestada", Members = L("gusano", "rata", "rata"), Synergy = "El Gusano te envenena mientras las ratas muerden en manada." },
        });

        /// <summary>Floor-1 boss fights of the expanded roster: the 3 originals, then the 3 new ones.</summary>
        public static IReadOnlyList<BossEncounter> BossEncounters => bossEncounters ??= Array.AsReadOnly(new[] {
            new BossEncounter { Key = "micelida", Name = "Reina Micélida", Members = L("micelida") },
            new BossEncounter { Key = "tejedora", Name = "La Tejedora", Members = L("tejedora") },
            new BossEncounter { Key = "caballero", Name = "Caballero Hueco", Members = L("caballero") },
            new BossEncounter { Key = "inquisidor", Name = "El Gran Inquisidor", Members = L("inquisidor") },
            new BossEncounter { Key = "sierpe", Name = "La Sierpe Mudapiel", Members = L("sierpe") },
            new BossEncounter { Key = "lapida", Name = "Los Hermanos Lápida", Members = L("sepulturero", "planidera"), Linked = true, HpFactor = 1.0,
                Synergy = "El Sepulturero protege a La Plañidera y la desentierra si cae; si cae él, ella absorbe su fuerza. Mátalos juntos." },
        });

        public static EncounterGroup Group(string key) => AllGroups.FirstOrDefault(g => g.Key == key) ?? throw new ArgumentException("Unknown group: " + key);
        public static BossEncounter BossFight(string key) => AllBossEncounters.FirstOrDefault(b => b.Key == key) ?? throw new ArgumentException("Unknown boss: " + key);

        // ------------------------------------------------------------ roster lists
        /// <summary>The normal enemies of the first floor, the original ones and the new ones (Polimorfia).</summary>
        public static IEnumerable<string> FirstFloorNormals => Regulars.Select(d => d.Ai).Concat(NewSoloOrder);
        private static readonly string[] NewSoloOrder = { "madre_larva", "erizo", "sapo", "cuervo", "rata", "escarabajo", "cieno" };
        private static readonly string[] NewElites = { "rey_rata", "coloso", "duelista" };

        /// <summary>Pruebas elite list: 1-5 originals, 6-8 floor 1, 9-11 floor 2, 12-14 floor 3, 15-17 floor 4, 18-24 the horde (floors 1 to 4 and the three of the depths).</summary>
        public static IReadOnlyList<string> EliteList(EnemyRoster roster) => Check(roster) == EnemyRoster.Original ? EliteOrder
            : EliteOrder.Concat(NewElites).Concat(Floor2Elites).Concat(Floor3Elites).Concat(Floor4Elites).Concat(HordeElites).Concat(CrowdElites).ToList();
        /// <summary>Pruebas boss list: 1-6 the floor-1 fights (3 originals, 3 new), 7-9 the floor-2 fights, 10-12 the floor-3 fights, 13-15 the floor-4 fights, 16-22 the horde's (floors 1 to 4 and the three of the depths).</summary>
        public static IReadOnlyList<string> BossKeys(EnemyRoster roster) => Check(roster) == EnemyRoster.Original ? Floor1Bosses : AllBossEncounters.Select(b => b.Key).ToList();

        private static EnemyRoster Check(EnemyRoster roster) =>
            Enum.IsDefined(typeof(EnemyRoster), roster) ? roster : throw new ArgumentOutOfRangeException(nameof(roster));

        /// <summary>
        /// Pruebas encounter list: 1-11 original regulars, 12-17 original pairs, 18-24 floor-1 regulars, 25-30 floor-1 groups,
        /// 31-36 floor-2 regulars, 37-42 floor-2 groups, 43-48 floor-3 regulars, 49-54 floor-3 groups, 55-60 floor-4 regulars, 61-66 floor-4 groups, and then the variety enemies and their groups, and the horde's normals and groups (floors in order).
        /// </summary>
        public static int EncounterTotal(EnemyRoster roster) => Check(roster) == EnemyRoster.Original ? EncounterCount
            : EncounterCount + NewSoloOrder.Length + Groups.Count + Floor2SoloOrder.Length + Floor2Groups.Count + Floor3SoloOrder.Length + Floor3Groups.Count
                + Floor4SoloOrder.Length + Floor4Groups.Count + VarietySoloOrder.Length + VarietyGroups.Count + HordeSoloOrder.Length + HordeGroups.Count + CrowdSolos.Length + CrowdGroups.Count;

        /// <summary>What an expanded Pruebas index after the originals names: a solo ai or a group key, and its floor.</summary>
        private static (string solo, EncounterGroup group, int floor) ExpandedEntry(int index)
        {
            var k = index - EncounterCount - 1;
            var floors = new[] { (NewSoloOrder, Groups), (Floor2SoloOrder, Floor2Groups), (Floor3SoloOrder, Floor3Groups), (Floor4SoloOrder, Floor4Groups) };
            for (var f = 0; f < floors.Length; f++)
            {
                var (solos, groupList) = floors[f];
                if (k < solos.Length) return (solos[k], null, f + 1);
                k -= solos.Length;
                if (k < groupList.Count) return (null, groupList[k], f + 1);
                k -= groupList.Count;
            }
            if (k < VarietySoloOrder.Length) return (VarietySoloOrder[k], null, Profile(VarietySoloOrder[k]).MinFloor);
            k -= VarietySoloOrder.Length;
            if (k < VarietyGroups.Count) return (null, VarietyGroups[k], VarietyGroups[k].MinFloor);
            k -= VarietyGroups.Count;
            if (k < HordeSoloOrder.Length) return (HordeSoloOrder[k], null, Profile(HordeSoloOrder[k]).MinFloor);
            k -= HordeSoloOrder.Length;
            if (k < HordeGroups.Count) return (null, HordeGroups[k], HordeGroups[k].MinFloor);
            k -= HordeGroups.Count;
            if (k < CrowdSolos.Length) return (CrowdSolos[k], null, Profile(CrowdSolos[k]).MinFloor);
            k -= CrowdSolos.Length;
            if (k < CrowdGroups.Count) return (null, CrowdGroups[k], CrowdGroups[k].MinFloor);
            throw new ArgumentOutOfRangeException(nameof(index));
        }

        private static string FloorSuffix(int floor) => floor >= DeepFloor ? " (piso " + floor + " o más)" : floor >= 2 ? " (piso " + floor + ")" : "";

        public static string EncounterLabel(int index, EnemyRoster roster)
        {
            if (Check(roster) == EnemyRoster.Original || index <= EncounterCount) return EncounterLabel(index);
            if (index > EncounterTotal(roster)) return "Al azar";
            var (solo, group, floor) = ExpandedEntry(index);
            return (solo != null ? Definition(solo).Name : "Grupo: " + group.Name) + FloorSuffix(floor);
        }

        public static List<EnemyState> CreateEncounter(int index, int floor, string roomId, EnemyRoster roster)
        {
            if (Check(roster) == EnemyRoster.Original || index <= EncounterCount) return CreateEncounter(index, floor, roomId);
            var (solo, group, _) = ExpandedEntry(index);
            return solo != null ? new List<EnemyState> { Create(solo, floor, roomId + "_e0") } : CreateGroup(group.Key, floor, roomId);
        }

        public static string EliteLabel(int index, EnemyRoster roster)
        {
            var list = EliteList(roster);
            return index >= 1 && index <= list.Count ? Definition(list[index - 1]).Name + FloorSuffix(EliteFloor(list[index - 1])) : "Al azar";
        }

        public static string BossLabel(int index, EnemyRoster roster)
        {
            if (Check(roster) == EnemyRoster.Original) return BossLabel(index);
            var fights = AllBossEncounters.ToList();
            return index >= 1 && index <= fights.Count ? fights[index - 1].Name + FloorSuffix(BossFightFloor(fights[index - 1].Key)) : "Por semilla";
        }

        /// <summary>
        /// enemy_roster.roll_encounter with the roster: each of floors 1-4 has its own expanded pool and the floors above alternate
        /// those of floors 3 and 4 (<see cref="RosterFloor"/>; same rng calls, trio roll included). Any expanded Pruebas index works on every floor.
        /// </summary>
        public static List<EnemyState> RollEncounter(PyRandom rng, int floor, string roomId, int forced, EnemyRoster roster) =>
            Check(roster) == EnemyRoster.Original || floor < 1 ? RollEncounter(rng, floor, roomId, forced) : FloorCurve.Toughen(RollExpanded(rng, floor, roomId, forced, roster), floor);

        private static List<EnemyState> RollExpanded(PyRandom rng, int floor, string roomId, int forced, EnemyRoster roster)
        {
            var pool = RosterFloor(floor);
            if (forced >= 1 && forced <= EncounterTotal(roster)) return CreateEncounter(forced, floor, roomId, roster);
            if (MixChance(floor) > 0 && rng.Random() < MixChance(floor)) return EnemyTraits.Give(rng, CreateMix(rng, floor, roomId), floor);   // Malas Compañías
            if (rng.Random() < PairChance(floor))
            {
                var keys = Pairs.Where(p => p.MinFloor <= floor).Select(p => p.Key).Concat(AllGroups.Where(g => Lives(g.MinFloor, g.MaxFloor, floor)).Select(g => g.Key))
                    .OrderBy(k => k, StringComparer.Ordinal).ToList();
                var key = rng.Choice(keys);
                var pair = Pairs.FirstOrDefault(p => p.Key == key);
                var enemies = pair != null ? CreatePair(key, floor, roomId) : CreateGroup(key, floor, roomId);
                if (rng.Random() < TrioChance(floor))   // the trio roll of the original (it only succeeds from floor 3)
                {
                    var members = pair != null ? new[] { pair.FirstAi, pair.SecondAi } : Group(key).Members.ToArray();
                    enemies.Add(Create(rng.Choice(TrioPool(floor, members)), floor, roomId + "_e2", PairHpFactor));
                }
                return EnemyTraits.Give(rng, enemies, floor);
            }
            // from floor 2 on the floor's own enemies weigh twice: the 11 of the first floor were most of what one met (user, 2026-12-25)
            var own = Profiles.Values.Where(p => p.SoloPool && p.Tier == EnemyTier.Normal && Lives(p.MinFloor, p.MaxFloor, floor)).Select(p => p.Ai).ToList();
            var ais = Regulars.Select(d => d.Ai).Concat(own).Concat(pool > 1 ? own : new List<string>()).OrderBy(a => a, StringComparer.Ordinal).ToList();
            var ai = rng.Choice(ais);
            return EnemyTraits.Give(rng, new List<EnemyState> { Create(ai, floor, roomId + "_e0") }, floor);
        }

        /// <summary>Gemelo Malvado: another enemy of the floor joins a plain fight.</summary>
        internal static void AddTwin(PyRandom rng, List<EnemyState> enemies, int floor, string id)
        {
            var twin = Create(rng.Choice(TrioPool(Math.Max(1, floor), enemies.Select(e => e.Definition.Ai).ToArray())), floor, id, BreakerContent.TwinLife);
            FloorCurve.Toughen(new List<EnemyState> { twin }, floor); enemies.Add(twin);
        }

        public static List<EnemyState> RollElite(PyRandom rng, int floor, string roomId, int forced, EnemyRoster roster)
        {
            if (Check(roster) == EnemyRoster.Original || floor < 1) return RollElite(rng, floor, roomId, forced);
            var list = EliteList(roster);
            var ai = forced >= 1 && forced <= list.Count ? list[forced - 1] : rng.Choice(EliteRoll(floor).ToList());
            var elite = new List<EnemyState> { Create(ai, floor, roomId + "_elite") };
            return forced >= 1 && forced <= list.Count ? elite : EnemyTraits.Give(rng, elite, floor);
        }

        // ------------------------------------------------------------ creation
        /// <summary>The enemy with its HP and starting statuses, without an intent yet.</summary>
        public static EnemyState CreateUnplanned(string ai, int floor, string id, double hpFactor = 1, Big? exactHp = null)
        {
            var definition = Definition(ai);
            var hp = Num.Max(1, exactHp ?? ScaleLife(definition.BaseHp, floor).Part(hpFactor));
            var enemy = new EnemyState(id, definition, Math.Max(1, floor), hp);
            if (ai == "seta") enemy.Statuses.Add(StatusKind.Fuse, 3);
            if (ai == "caballero") enemy.Statuses.Add(StatusKind.Blades, 2);
            var profile = Profile(ai);
            if (profile != null)
            {
                foreach (var s in profile.StartStatuses) enemy.Statuses.Add(s.Kind, StartAmount(ai, s, floor));
                if (definition.Rule == "cangrejo" || definition.Crowd != null && definition.Crowd.Starts(StatusKind.Husk) > 0) enemy.GainBlock(ScaleLife(12, floor));   // it comes in its chest
                enemy.Riposte = Scale(profile.Riposte, floor);
            }
            return enemy;
        }

        /// <summary>A pair or trio of the expansion: no vengeance link, re-planned with the whole group.</summary>
        public static List<EnemyState> CreateGroup(string key, int floor, string prefix)
        {
            var group = Group(key);
            var enemies = new List<EnemyState>();
            for (var i = 0; i < group.Members.Count; i++)
            {
                var e = Create(group.Members[i], floor, prefix + "_e" + i, group.HpFactor);
                e.PairName = group.Name; enemies.Add(e);
            }
            foreach (var enemy in enemies) { enemy.Step = 0; enemy.Plan(new StatusSet(), enemies); }
            return enemies;
        }

        /// <summary>
        /// A floor boss fight; the original bosses keep their id "boss_f&lt;floor&gt;". A boss with escorts (El Rey Liche and its
        /// Filacteria) keeps that id and its escorts get "boss_f&lt;floor&gt;_e&lt;n&gt;"; linked bosses are "_e0" and "_e1".
        /// </summary>
        public static List<EnemyState> CreateBoss(string key, int floor)
        {
            var fight = BossFight(key);
            if (!fight.Linked && fight.Members.Count == 1) return new List<EnemyState> { Create(fight.Members[0], floor, "boss_f" + floor, fight.HpFactor) };
            if (!fight.Linked)
            {
                var party = new List<EnemyState>();
                for (var i = 0; i < fight.Members.Count; i++) party.Add(Create(fight.Members[i], floor, i == 0 ? "boss_f" + floor : "boss_f" + floor + "_e" + i, fight.HpFactor));
                foreach (var enemy in party) { enemy.Step = 0; enemy.Plan(new StatusSet(), party); }
                return party;
            }
            var enemies = new List<EnemyState>();
            for (var i = 0; i < fight.Members.Count; i++)
            {
                var e = Create(fight.Members[i], floor, "boss_f" + floor + "_e" + i, fight.HpFactor);
                e.PairName = fight.Name; enemies.Add(e);
            }
            enemies[0].PartnerId = enemies[1].Id; enemies[1].PartnerId = enemies[0].Id;
            foreach (var enemy in enemies) { enemy.Step = 0; enemy.Plan(new StatusSet(), enemies); }
            return enemies;
        }

        /// <summary>A summoned, split or revived enemy; the combat plans it (step 0) after it arrives.</summary>
        internal static EnemyState CreateSummon(string ai, int floor, string id, string summonerId, double hpFactor, bool paysGold, Big? exactHp = null)
        {
            var enemy = CreateUnplanned(ai, floor, id, hpFactor, exactHp);
            enemy.Summoned = true; enemy.SummonerId = summonerId; enemy.PaysGold = paysGold;
            enemy.Bound = Profile(ai)?.BoundToSummoner ?? false;
            return enemy;
        }
    }
}
