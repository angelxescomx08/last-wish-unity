using System;
using System.Collections.Generic;
using System.Linq;

namespace LastWish.Domain
{
    /// <summary>
    /// The variety enemies (user, 2026-12-25: «necesito más variedad de enemigos»): 8 normals, two for each of floors 1 to 4, drawn in the
    /// user's own sprite editor (Tools/SpriteEnemies). Each one brings a rule nobody else has, and the rules get more broken floor by floor.
    /// Most of them live on more than one floor. Here too: their 8 groups, the Malas Compañías (enemies of different floors that have
    /// nothing to do with each other, from floor 3 on) and the extra abilities of the deep floors (<see cref="EnemyTraits"/>).
    /// </summary>
    public static partial class EnemyCatalog
    {
        private static IReadOnlyList<EnemyDefinition> varietyDefinitions;
        private static IReadOnlyList<EncounterGroup> varietyGroups;

        public static IReadOnlyList<EnemyDefinition> VarietyDefinitions => varietyDefinitions ??= Array.AsReadOnly(new[] {
            new EnemyDefinition("vela", "Vela Maldita", "candle", 54),
            new EnemyDefinition("mano", "Mano Ladrona", "hand", 48),
            new EnemyDefinition("medusa", "Medusa de Cloaca", "jellyfish", 52),
            new EnemyDefinition("vudu", "Muñeco Vudú", "voodoo", 48),
            new EnemyDefinition("nevado", "Hombre de Nieve", "snowman", 54),
            new EnemyDefinition("grimorio", "Grimorio Prohibido", "grimoire", 46),
            new EnemyDefinition("vidrio", "Gólem de Vidrio", "glassgolem", 46),
            new EnemyDefinition("bombarda", "Bombarda Viviente", "bombard", 50),
        });
        private static readonly string[] VarietySoloOrder = { "vela", "mano", "medusa", "vudu", "nevado", "grimorio", "vidrio", "bombarda" };
        public static bool IsVariety(string ai) => ai != null && Array.IndexOf(VarietySoloOrder, ai) >= 0;

        /// <summary>Spanish names of their statuses (no collisions with cards, relics, identities, intents or other floors).</summary>
        public static readonly IReadOnlyDictionary<StatusKind, string> VarietyStatusNames = new Dictionary<StatusKind, string> {
            [StatusKind.Wick] = "Pabilo", [StatusKind.Loot] = "Botín", [StatusKind.Voodoo] = "Vudú", [StatusKind.Avalanche] = "Bola de Nieve",
            [StatusKind.BanAttacks] = "Veto a los Ataques", [StatusKind.BanSkills] = "Veto a las Habilidades", [StatusKind.Tempered] = "Vidrio Templado", [StatusKind.Static] = "Estática",
        };
        /// <summary>The hero debuff they bring: a real glossary term, highlighted in intent texts.</summary>
        public static readonly IReadOnlyList<StatusKind> VarietyHeroDebuffs = Array.AsReadOnly(new[] { StatusKind.Static });

        private static IEnumerable<EnemyProfile> BuildVarietyProfiles() => new[] {
            new EnemyProfile { Ai = "vela", Tier = EnemyTier.Normal, SoloPool = true, MinFloor = 1, MaxFloor = 2, Identity = "Se Consume",
                Title = "Cada turno arde un poco más: pierde vida, pero pega más fuerte. O la apagas ya, o aguantas hasta que se acabe.",
                Mechanics = L("Pabilo: al terminar su turno pierde un " + VarietyRules.WickPercent + " % de su vida máxima y gana tanta Fuerza como Pabilo tenga."),
                StartStatuses = S((StatusKind.Wick, 2)), Moves = L("wax_breath", "hot_wax", "flare_up") },
            new EnemyProfile { Ai = "mano", Tier = EnemyTier.Normal, SoloPool = true, MinFloor = 1, MaxFloor = 3, Identity = "Ladrona",
                Title = "Te roba oro con cada golpe que no pares y en su cuarto turno se escapa con él. Mátala antes y lo recuperas todo.",
                Mechanics = L("Botín: el oro que te ha quitado. Si la matas, vuelve a tu bolsa.", "Si tu escudo para el golpe, no te roba nada."),
                Moves = L("snatch", "long_fingers", "count_coins", "smoke_out") },
            new EnemyProfile { Ai = "medusa", Tier = EnemyTier.Normal, SoloPool = true, MinFloor = 2, MaxFloor = 3, Identity = "Estática",
                Title = "Te carga de electricidad: el maná que no gastes te lo cobra en daño. No te guardes nada.",
                Mechanics = L(StaticRule), Moves = L("sting", "tentacle_lash", "discharge") },
            new EnemyProfile { Ai = "vudu", Tier = EnemyTier.Normal, SoloPool = true, MinFloor = 2, MaxFloor = 4, Identity = "Vudú",
                Title = "Es tu muñeco: el escudo que ganas tú, lo gana él. Mátalo atacando, no cubriéndote.",
                Mechanics = L("Vudú: cuando una carta te da escudo, él gana ese tanto por ciento.", "Aguja en el Corazón ignora tu escudo; a él también le cuesta vida."),
                StartStatuses = S((StatusKind.Voodoo, 50)), Moves = L("pin_stab", "restitch", "needle_heart") },
            new EnemyProfile { Ai = "nevado", Tier = EnemyTier.Normal, SoloPool = true, MinFloor = 3, MaxFloor = 3, Identity = "Alud",
                Title = "Su bola de nieve pega el doble cada vez que la hace más grande. Pégale fuerte en un solo turno y se le deshace.",
                Mechanics = L("Bola de Nieve: su lanzamiento se dobla una vez por acumulación.", "Si en un turno le quitas un cuarto de su vida o más, la bola se le deshace y empieza de cero."),
                Moves = L("roll_ball", "throw_ball") },
            new EnemyProfile { Ai = "grimorio", Tier = EnemyTier.Normal, SoloPool = true, MinFloor = 3, MaxFloor = 4, Identity = "Censura",
                Title = "Se fija en lo que más juegas y te lo prohíbe para el turno siguiente. Cambia de plan o engáñalo.",
                Mechanics = L("Cada vez que actúa prohíbe el tipo de carta que más hayas jugado ese turno: Ataques o Habilidades.", "Veto: cada carta prohibida que juegues le da esa Fuerza para su próxima acción."),
                Moves = L("forbid", "ink_bite", "razor_pages") },
            new EnemyProfile { Ai = "vidrio", Tier = EnemyTier.Normal, SoloPool = true, MinFloor = 4, MaxFloor = 4, Identity = "Vidrio Templado",
                Title = "Por fuerte que le pegues, solo se rompe un poco cada turno. Lo que te sobre, úsalo para cubrirte.",
                Mechanics = L("Vidrio Templado: no puede perder más de ese tanto por ciento de su vida en un turno."),
                StartStatuses = S((StatusKind.Tempered, 40)), Moves = L("glass_fist", "glass_rain", "stoke_core") },
            new EnemyProfile { Ai = "bombarda", Tier = EnemyTier.Normal, SoloPool = true, MinFloor = 4, MaxFloor = 4, Identity = "Cañonazo",
                Title = "Un turno se carga y al siguiente te quita la mitad de tu vida de un cañonazo. Atáscala o cúbrete.",
                Mechanics = L("Cañonazo: hace tanto daño como la mitad de la vida que tengas (tu escudo lo para).",
                    "Carga: si le quitas tanta vida como su Carga antes de que dispare, se atasca y pierde el turno."),
                Moves = L("load", "cannonade", "recoil_kick", "stunned") },
        };
        private const string StaticRule = "Estática: al terminar tu turno te hace tanto daño como acumulaciones por cada maná que no hayas gastado (tu escudo lo para). Después se va.";

        /// <summary>Their groups: one of them and somebody who makes it worse.</summary>
        public static IReadOnlyList<EncounterGroup> VarietyGroups => varietyGroups ??= Array.AsReadOnly(new[] {
            new EncounterGroup { Key = "velatorio", Name = "Velatorio", Members = L("vela", "acolito"), MinFloor = 1, MaxFloor = 2, HpFactor = .65,
                Synergy = "El Acólito cura a la Vela y le da Fuerza: arde más turnos, y cada uno pega más." },
            new EncounterGroup { Key = "carteristas", Name = "Banda de Carteristas", Members = L("mano", "rata", "rata"), MinFloor = 1, MaxFloor = 1,
                Synergy = "Las ratas te entretienen mientras la Mano se escapa con tu oro." },
            new EncounterGroup { Key = "charca", Name = "Charca Electrificada", Members = L("medusa", "sapo"), MinFloor = 2, MaxFloor = 3,
                Synergy = "El Sapo se traga tus cartas: con menos que jugar te sobra maná, y la Estática te lo cobra." },
            new EncounterGroup { Key = "costurero", Name = "Costurero Maldito", Members = L("vudu", "centinela"), MinFloor = 2, MaxFloor = 3,
                Synergy = "El Centinela ampara al Muñeco, que además copia tu escudo: a golpes pequeños no cae." },
            new EncounterGroup { Key = "ventisquero", Name = "Ventisquero", Members = L("nevado", "anima"), MinFloor = 3, MaxFloor = 3,
                Synergy = "Ella te congela la mano mientras él hace la bola cada vez más grande." },
            new EncounterGroup { Key = "archivo", Name = "Archivo Prohibido", Members = L("grimorio", "arcanista"), MinFloor = 3, MaxFloor = 4,
                Synergy = "El Arcanista te deja sin maná y el Grimorio te prohíbe lo poco que puedes jugar." },
            new EncounterGroup { Key = "vidrieria", Name = "Vidriería", Members = L("vidrio", "fuelle"), MinFloor = 4, MaxFloor = 4,
                Synergy = "El Gólem no se puede romper deprisa, y mientras tanto el Fuelle le da Fuerza." },
            new EncounterGroup { Key = "bateria", Name = "Batería de Asedio", Members = L("bombarda", "carcelero"), MinFloor = 4, MaxFloor = 4,
                Synergy = "El Carcelero te arranca el escudo justo antes del cañonazo." },
        });

        // ------------------------------------------------------------ Malas Compañías
        public const string MixName = "Malas Compañías";
        /// <summary>How often a fight is made of enemies of different floors that have nothing to do with each other.</summary>
        public static double MixChance(int floor) => floor < 3 ? 0 : floor == 3 ? .2 : floor == 4 ? .3 : floor <= 6 ? .45 : .6;
        public static double MixTrioChance(int floor) => floor < 5 ? 0 : .35;

        /// <summary>The floor an enemy comes from (the 11 of the original game: 0).</summary>
        public static int HomeFloor(string ai) => Profile(ai)?.MinFloor ?? 0;
        /// <summary>Every normal enemy a mixed fight of that floor can bring: the ones of the floors already seen.</summary>
        public static IEnumerable<string> MixPool(int floor) => Regulars.Select(d => d.Ai).Concat(Profiles.Values.Where(p => p.Tier == EnemyTier.Normal && p.MinFloor <= floor).Select(p => p.Ai));

        public static List<EnemyState> CreateMix(PyRandom rng, int floor, string prefix)
        {
            var count = rng.Random() < MixTrioChance(floor) ? 3 : 2; var picked = new List<string>();
            while (picked.Count < count)
            {
                var homes = new HashSet<int>(picked.Select(HomeFloor));   // each one from another place
                picked.Add(rng.Choice(MixPool(floor).Where(a => !homes.Contains(HomeFloor(a))).OrderBy(a => a, StringComparer.Ordinal).ToList()));
            }
            var enemies = picked.Select((ai, i) => Create(ai, floor, prefix + "_e" + i, count == 3 ? .6 : PairHpFactor)).ToList();
            foreach (var enemy in enemies) { enemy.PairName = MixName; enemy.Step = 0; enemy.Plan(new StatusSet(), enemies); }
            return enemies;
        }
    }

    /// <summary>
    /// The deep floors reuse the enemies of floors 3 and 4, so there each one also knows something of another (user, 2026-12-25: «a medida
    /// que avancen los pisos también verle sumando habilidades un poco más rotas para que vayan escalando»): one more ability from floor 5,
    /// two from floor 9 and three from floor 13. They are the statuses of other enemies, shown and explained like always. Bosses keep their own rules.
    /// </summary>
    public static class EnemyTraits
    {
        public const int FirstFloor = 5, BrokenFloor = 9;
        public static int Count(int floor) => floor < FirstFloor ? 0 : Math.Min(3, 1 + (floor - FirstFloor) / 4);

        private static readonly (StatusKind kind, Func<int, Big> amount)[] Known = {
            (StatusKind.Thorns, f => EnemyCatalog.Scale(1, f)), (StatusKind.Shell, f => EnemyCatalog.ScaleLife(10, f)), (StatusKind.Grudge, f => EnemyCatalog.Scale(6, f)),
            (StatusKind.Regen, f => EnemyCatalog.ScaleLife(2, f)), (StatusKind.Crust, f => EnemyCatalog.ScaleLife(3, f)), (StatusKind.Rage, f => EnemyCatalog.Grow(1, f)),
            (StatusKind.Thirst, f => EnemyCatalog.Grow(1, f)), (StatusKind.Ritual, f => EnemyCatalog.Grow(1, f)), (StatusKind.Molten, f => EnemyCatalog.Grow(1, f)),
            (StatusKind.Parry, f => 1), (StatusKind.Voodoo, f => 50), (StatusKind.Wick, f => EnemyCatalog.Grow(2, f)),
            (StatusKind.Lives, f => 7), (StatusKind.Scales, f => 4), (StatusKind.Sap, f => EnemyCatalog.ScaleLife(1, f)),   // of the horde
        };
        /// <summary>What only the deepest ones know.</summary>
        private static readonly (StatusKind kind, Func<int, Big> amount)[] Broken = { (StatusKind.Tempered, f => 50), (StatusKind.Cinder, f => 1), (StatusKind.Gel, f => 1), (StatusKind.Tax, f => EnemyCatalog.ScaleLife(1, f)) };

        public static List<EnemyState> Give(PyRandom rng, List<EnemyState> enemies, int floor)
        {
            var count = Count(floor); if (count == 0) return enemies;
            var pool = floor >= BrokenFloor ? Known.Concat(Broken).ToArray() : Known;
            foreach (var enemy in enemies)
                for (var i = 0; i < count; i++)
                {
                    var open = pool.Where(t => enemy.Statuses[t.kind] == 0).ToList(); if (open.Count == 0) break;
                    var (kind, amount) = rng.Choice(open); enemy.Statuses.Add(kind, amount(floor));
                }
            return enemies;
        }
    }

    /// <summary>Numbers and per-hit rules of the variety enemies.</summary>
    public static class VarietyRules
    {
        /// <summary>Share of its maximum life a wick burns every turn.</summary>
        public const int WickPercent = 8;
        /// <summary>Losing one part in this many of its maximum life in a turn breaks the snowball.</summary>
        public const int BallBreak = 4;

        /// <summary>Vidrio Templado: the life it can still lose this turn.</summary>
        internal static Big Room(EnemyState enemy) => Num.Max(0, Num.Max(1, enemy.MaxHp * enemy.Statuses[StatusKind.Tempered] / 100) - Num.Max(0, enemy.HpAtTurnStart - enemy.Hp));
        /// <summary>It has lost a quarter of its life since the hero's turn began.</summary>
        internal static bool BallComesApart(EnemyState enemy) => enemy.Statuses[StatusKind.Avalanche] > 0 && (enemy.HpAtTurnStart - enemy.Hp) * BallBreak >= enemy.MaxHp;
    }
}
