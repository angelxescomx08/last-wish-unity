using System;
using System.Collections.Generic;
using System.Linq;

namespace LastWish.Domain
{
    /// <summary>
    /// The floor-4 expansion, "La Forja en Llamas" (hand-written): 15 enemies (6 normals, 3 minions, 3 elites, 3 bosses),
    /// 6 groups and 3 boss fights. Only <see cref="EnemyRoster.Expanded"/> rolls them, on the floors whose
    /// <see cref="RosterFloor"/> is 4.
    /// </summary>
    public static partial class EnemyCatalog
    {
        private static IReadOnlyList<EnemyDefinition> floor4Definitions;
        private static IReadOnlyList<EncounterGroup> floor4Groups;
        private static IReadOnlyList<BossEncounter> floor4BossEncounters;

        /// <summary>The 15 floor-4 enemies: 6 normals, 3 minions, 3 elites and 3 bosses.</summary>
        public static IReadOnlyList<EnemyDefinition> Floor4Definitions => floor4Definitions ??= Array.AsReadOnly(new[] {
            new EnemyDefinition("fundidor", "Fundidor", "smelter", 48),
            new EnemyDefinition("sabueso", "Sabueso de Brasas", "emberhound", 42),
            new EnemyDefinition("yunque", "Yunque Andante", "anvil", 54),
            new EnemyDefinition("fuelle", "Fuelle Viviente", "bellows", 40),
            new EnemyDefinition("carcelero", "Carcelero de la Forja", "jailer", 46),
            new EnemyDefinition("salamandra", "Salamandra de Lava", "salamander", 44),
            new EnemyDefinition("ascuilla", "Ascuilla", "cinderling", 10),
            new EnemyDefinition("coraza", "Coraza Animada", "livingmail", 18),
            new EnemyDefinition("aprendiz", "Aprendiz de la Forja", "apprentice", 16),
            new EnemyDefinition("capataz", "Capataz de la Forja", "foreman", 94, false, true),
            new EnemyDefinition("piromante", "Piromante Ciego", "pyromancer", 88, false, true),
            new EnemyDefinition("horno", "Horno Viviente", "furnace", 102, false, true),
            new EnemyDefinition("herrero", "El Herrero de Almas", "soulsmith", 175, true),
            new EnemyDefinition("reina_ceniza", "La Reina de Ceniza", "ashqueen", 108, true),
            new EnemyDefinition("coloso_escoria", "El Coloso de Escoria", "slagcolossus", 185, true),
        });

        /// <summary>Spanish names of the floor-4 statuses (no collisions with cards, relics, identities, intents or floors 1-3).</summary>
        public static readonly IReadOnlyDictionary<StatusKind, string> Floor4StatusNames = new Dictionary<StatusKind, string> {
            [StatusKind.Weapon] = "Arma", [StatusKind.Cinder] = "Rescoldo", [StatusKind.Crust] = "Costra", [StatusKind.Molten] = "Piel Ardiente",
            [StatusKind.Pressure] = "Presión", [StatusKind.Embers] = "Ascuas",
        };
        /// <summary>The hero debuff of floor 4: a real glossary term, highlighted in intent texts.</summary>
        public static readonly IReadOnlyList<StatusKind> Floor4HeroDebuffs = Array.AsReadOnly(new[] { StatusKind.Embers });

        private const string EmbersRule = "Ascuas: al terminar tu turno te hacen tanto daño como acumulaciones (tu escudo lo para) y se quedan en la mitad.";
        private const string MoltenRule = "Piel Ardiente: cada carta tuya que le haga daño te deja tantas Ascuas como Piel Ardiente tenga.";

        private static IEnumerable<EnemyProfile> BuildFloor4Profiles() => new[] {
            new EnemyProfile { Ai = "fundidor", Tier = EnemyTier.Normal, SoloPool = true, MinFloor = 4, MaxFloor = 4, Identity = "Metal Fundido",
                Title = "Te echa metal fundido encima: guarda algo de escudo para el final de tu turno.",
                Mechanics = L(EmbersRule), Moves = L("ladle", "stoke", "splash") },
            new EnemyProfile { Ai = "sabueso", Tier = EnemyTier.Normal, SoloPool = true, MinFloor = 4, MaxFloor = 4, Identity = "Lomo Ardiente",
                Title = "Quema a quien lo toca. Mátalo con pocas cartas que peguen fuerte.",
                Mechanics = L(MoltenRule, EmbersRule), StartStatuses = S((StatusKind.Molten, 1)), Moves = L("ember_bite", "ember_leap", "ember_howl") },
            new EnemyProfile { Ai = "yunque", Tier = EnemyTier.Normal, SoloPool = true, MinFloor = 4, MaxFloor = 4, Identity = "Hierro Macizo",
                Title = "Golpearlo siempre igual lo endurece: juega cartas distintas.",
                Mechanics = L("Costra: cada carta que repitas en el mismo turno le da tanto escudo como Costra tenga."),
                StartStatuses = S((StatusKind.Crust, 4)), Moves = L("dead_weight", "temper", "toll") },
            new EnemyProfile { Ai = "fuelle", Tier = EnemyTier.Normal, SoloPool = true, MinFloor = 4, MaxFloor = 4, Identity = "Resuello",
                Title = "Se hincha y luego lo suelta todo en llamas. Pínchalo antes con muchas cartas.",
                Mechanics = L("Presión: Llamarada golpea una vez por Presión; después vuelve a 1.", "Cada carta tuya que le quite vida le baja 1 de Presión."),
                StartStatuses = S((StatusKind.Pressure, 1)), Moves = L("deep_breath", "nozzle_ram", "flare") },
            new EnemyProfile { Ai = "carcelero", Tier = EnemyTier.Normal, SoloPool = true, MinFloor = 4, MaxFloor = 4, Identity = "Cadenas",
                Title = "Te encadena y te arranca el escudo. No lo dejes para el final.",
                Mechanics = L("Arrastrar te quita la mitad del escudo antes de golpear y se lo queda.", EmbersRule), Moves = L("red_chain", "shackles", "drag") },
            new EnemyProfile { Ai = "salamandra", Tier = EnemyTier.Normal, SoloPool = true, MinFloor = 4, MaxFloor = 4, Identity = "Come Fuego",
                Title = "Te cubre de Ascuas y se alimenta de ellas: cuantas más tengas, más se cura.",
                Mechanics = L("Festín de Fuego la cura más cuantas más Ascuas tengas.", EmbersRule), Moves = L("lava_spit", "tail_lash", "fire_feast") },
            new EnemyProfile { Ai = "ascuilla", Tier = EnemyTier.Minion, MinFloor = 4, MaxFloor = 4, Identity = "Última Chispa",
                Title = "Un trozo de carbón con mal genio. Al romperse te salpica.",
                Mechanics = L("Esbirro invocado: no da oro.", "Al morir te deja 2 Ascuas."), Moves = L("crackle", "kindle") },
            new EnemyProfile { Ai = "coraza", Tier = EnemyTier.Minion, MinFloor = 4, MaxFloor = 4, Identity = "Armadura Vacía",
                Title = "Una armadura sin nadie dentro que protege a su capataz.",
                Mechanics = L("Esbirro invocado: no da oro."), Moves = L("raise_shield", "empty_slash") },
            new EnemyProfile { Ai = "aprendiz", Tier = EnemyTier.Minion, MinFloor = 4, MaxFloor = 4, Identity = "Ayudante",
                Title = "Le alcanza el hierro a su maestro: con él, las armas del Herrero aguantan más golpes.",
                Mechanics = L("Esbirro invocado: no da oro.", "Cada vez que actúa, el arma que forja su Herrero gana 1 de Arma."), Moves = L("hot_tongs", "bring_iron") },
            new EnemyProfile { Ai = "capataz", Tier = EnemyTier.Elite, HasPhase = true, MinFloor = 4, MaxFloor = 4, Identity = "Látigo",
                Title = "Levanta Corazas vacías y las azuza a latigazos. Rompe su cuadrilla antes de que haga horas extra.",
                Mechanics = L("Invoca Corazas Animadas (no dan oro; como mucho 3 por combate).", EmbersRule,
                    "Con la mitad de vida: Horas Extra (+2 de Fuerza y otra Coraza)."),
                Summons = L("coraza"), SummonBudget = 3, Moves = L("raise_mail", "double_shift", "whip_lash", "crack_whip", "hot_brand", "overtime") },
            new EnemyProfile { Ai = "piromante", Tier = EnemyTier.Elite, HasPhase = true, MinFloor = 4, MaxFloor = 4, Identity = "Semillas",
                Title = "Siembra Ascuas en ti y luego las hace estallar. Cúbrete el turno en que anuncia Detonar.",
                Mechanics = L(EmbersRule, "Detonar suma a su golpe las Ascuas que te queden.", MoltenRule,
                    "Con la mitad de vida: Infierno (dobla tus Ascuas y gana 2 de Fuerza)."),
                Moves = L("fire_seeds", "detonate", "flame_wall", "meteor", "inferno") },
            new EnemyProfile { Ai = "horno", Tier = EnemyTier.Elite, HasPhase = true, MinFloor = 4, MaxFloor = 4, Identity = "Combustible",
                Title = "Se traga tus cartas para alimentar su fuego: cada una es un golpe más. Mátalo y las recuperas.",
                Mechanics = L("Buche: guarda las cartas que se traga; vuelven a tu descarte cuando muera.", "Bocanada golpea una vez, y una más por cada carta que tenga dentro (máximo 5).",
                    "Con la mitad de vida: Fundir el Núcleo (se traga 2 cartas y gana 2 de Fuerza)."),
                Moves = L("feed_fire", "fire_belch", "iron_press", "core_melt") },
            new EnemyProfile { Ai = "herrero", Tier = EnemyTier.Boss, HasPhase = true, MinFloor = 4, MaxFloor = 4,
                Title = "Un turno forja el arma y al siguiente te golpea con ella. Rómpela a golpes antes de que la use.",
                Mechanics = L("Arma: cada golpe tuyo que le dé (aunque lo pare su escudo) le quita 1. Si llega a 0, ataca con los puños.",
                    "Su Aprendiz refuerza el arma cada vez que actúa.", "Lanza de Almas ignora tu escudo.",
                    "Con la mitad de vida: Fundir las Almas (+3 de Fuerza y empieza a forjar la lanza)."),
                Summons = L("aprendiz"), SummonBudget = 3,
                Moves = L("forge_sword", "soul_sword", "call_apprentice", "work_bellows", "forge_maul", "soul_maul", "forge_lance", "soul_lance", "bare_fists", "melt_souls") },
            new EnemyProfile { Ai = "reina_ceniza", Tier = EnemyTier.Boss, MinFloor = 4, MaxFloor = 4,
                Title = "Hay que matarla tres veces: renace de sus cenizas, cada vez más furiosa. Guarda fuerzas para el final.",
                Mechanics = L("Rescoldo: al llegar a 0 de vida renace con el 40 % y gasta 1. Pierde su acción y gana 2 de Fuerza.", EmbersRule,
                    "Invoca Ascuillas (no dan oro; como mucho 4 por combate)."),
                StartStatuses = S((StatusKind.Cinder, 2)), Summons = L("ascuilla"), SummonBudget = 4,
                Moves = L("ash_rain", "burning_feathers", "ember_brood", "fan_embers", "phoenix_flight", "rebirth") },
            new EnemyProfile { Ai = "coloso_escoria", Tier = EnemyTier.Boss, HasPhase = true, MinFloor = 4, MaxFloor = 4,
                Title = "Una montaña de escoria: se endurece si repites cartas. A la mitad se le cae la costra y todo él quema.",
                Mechanics = L("Costra: cada carta que repitas en el mismo turno le da tanto escudo como Costra tenga.", "Blindaje: al empezar su turno conserva hasta 10 de escudo.",
                    EmbersRule, "Con la mitad de vida: Corazón Fundido (pierde Costra y Blindaje, y gana 2 de Piel Ardiente y 3 de Fuerza)."),
                StartStatuses = S((StatusKind.Crust, 5), (StatusKind.Shell, 10)),
                Moves = L("slag_fists", "cool_crust", "lava_stomp", "crush", "molten_heart") },
        };

        public static bool IsFloor4(string ai) => ai != null && Profiles.TryGetValue(ai, out var p) && p.MinFloor == 4 && !IsVariety(ai);

        /// <summary>The floor-4 groups (vida ×0,8, no vengeance link). Like on floor 3, a quarter of them get a third enemy.</summary>
        public static IReadOnlyList<EncounterGroup> Floor4Groups => floor4Groups ??= Array.AsReadOnly(new[] {
            new EncounterGroup { Key = "fundicion", Name = "Boca del Horno", Members = L("fundidor", "fuelle"), MinFloor = 4, MaxFloor = 4,
                Synergy = "Cada vez que el Fuelle toma aire da Fuerza al Fundidor. Baja la Presión del Fuelle o te lloverá fuego por dos lados." },
            new EncounterGroup { Key = "cuadrilla", Name = "Cuadrilla del Carcelero", Members = L("carcelero", "sabueso"), MinFloor = 4, MaxFloor = 4,
                Synergy = "El Carcelero te encadena y te arranca el escudo mientras el Sabueso te quema por cada carta que lo dañe." },
            new EncounterGroup { Key = "golpe_y_aire", Name = "Yunque y Fuelle", Members = L("yunque", "fuelle"), MinFloor = 4, MaxFloor = 4,
                Synergy = "El Fuelle pide muchas cartas y el Yunque castiga repetirlas: elige bien a quién le pegas con cada una." },
            new EncounterGroup { Key = "nido_de_lava", Name = "Nido de Lava", Members = L("fundidor", "salamandra"), MinFloor = 4, MaxFloor = 4,
                Synergy = "El Fundidor te llena de Ascuas y la Salamandra se cura con ellas." },
            new EncounterGroup { Key = "jauria", Name = "Jauría de Brasas", Members = L("sabueso", "sabueso"), MinFloor = 4, MaxFloor = 4,
                Synergy = "Dos Sabuesos: las cartas que golpean a todos te queman el doble." },
            new EncounterGroup { Key = "vigia_hierro", Name = "Vigías de Hierro", Members = L("ojo", "yunque"), MinFloor = 4, MaxFloor = 4,
                Synergy = "El Ojo te deja Vulnerable y el Yunque te cae encima con todo su peso." },
        });

        /// <summary>Floor-4 boss fights of the expanded roster.</summary>
        public static IReadOnlyList<BossEncounter> Floor4BossEncounters => floor4BossEncounters ??= Array.AsReadOnly(new[] {
            new BossEncounter { Key = "herrero", Name = "El Herrero de Almas", Members = L("herrero") },
            new BossEncounter { Key = "reina_ceniza", Name = "La Reina de Ceniza", Members = L("reina_ceniza") },
            new BossEncounter { Key = "coloso_escoria", Name = "El Coloso de Escoria", Members = L("coloso_escoria") },
        });

        private static readonly string[] Floor4SoloOrder = { "fundidor", "sabueso", "yunque", "fuelle", "carcelero", "salamandra" };
        private static readonly string[] Floor4Elites = { "capataz", "piromante", "horno" };
    }

    /// <summary>Per-hit rules and numbers of the floor-4 statuses.</summary>
    public static class Floor4Rules
    {
        /// <summary>Share of its maximum HP an enemy with Rescoldo comes back with.</summary>
        public const int RebirthPercent = 40;
        /// <summary>Most hits of Bocanada (one, plus one per swallowed card).</summary>
        public const int MaxBelches = 5;
        /// <summary>Ascuas an Ascuilla leaves on the hero when it dies.</summary>
        public const int LastSpark = 2;

        /// <summary>After a hit reached the enemy (its block or its HP): the weapon it is forging loses 1.</summary>
        internal static void AfterTouch(EnemyState enemy)
        {
            var weapon = enemy.Statuses[StatusKind.Weapon];
            if (weapon <= 0) return;
            enemy.Statuses.Set(StatusKind.Weapon, weapon - 1);
            enemy.WeaponWorn++;
        }

        /// <summary>The Ascuas the hero will have when the enemies act: they halve at the end of the hero's turn, after burning.</summary>
        public static Big EmbersWhenEnemiesAct(StatusSet hero) => hero.EmbersSettled ? hero[StatusKind.Embers] : hero[StatusKind.Embers] / 2;
    }
}
