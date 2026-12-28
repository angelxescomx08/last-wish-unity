using System;
using System.Collections.Generic;
using System.Linq;

namespace LastWish.Domain
{
    /// <summary>
    /// The horde (user, 2026-12-25: «agrega […] unos 30 enemigos más y repártelos», bosses, normals and elites): 16 normals, 7 elites and 7
    /// bosses drawn in the user's own sprite editor (Tools/SpriteEnemies). Five for each of floors 1 to 4 (3 normals, an elite and a boss) and
    /// ten that only come out from floor 5 on, which had none of its own. Each one brings a rule nobody else has. Here too: their 12 groups.
    /// </summary>
    public static partial class EnemyCatalog
    {
        /// <summary>First floor of the enemies of the depths, and no last one.</summary>
        public const int DeepFloor = 5, NoLastFloor = int.MaxValue;
        private static IReadOnlyList<EnemyDefinition> hordeDefinitions;
        private static IReadOnlyList<EncounterGroup> hordeGroups;
        private static IReadOnlyList<BossEncounter> hordeBossEncounters;

        public static IReadOnlyList<EnemyDefinition> HordeDefinitions => hordeDefinitions ??= Array.AsReadOnly(new[] {
            new EnemyDefinition("espantajo", "Espantapájaros", "scarecrow", 60),
            new EnemyDefinition("totem", "Tótem de Tres Caras", "totem", 56),
            new EnemyDefinition("gato", "Gato de Siete Vidas", "cat", 49),
            new EnemyDefinition("peste", "Doctor de la Peste", "plaguedoctor", 82, false, true),
            new EnemyDefinition("roble", "El Roble Devorador", "oak", 140, true),
            new EnemyDefinition("barquero", "Barquero de los Muertos", "ferryman", 50),
            new EnemyDefinition("rape", "Pez Linterna", "anglerfish", 48),
            new EnemyDefinition("sirena", "Sirena de la Cisterna", "siren", 48),
            new EnemyDefinition("tortuga", "Tortuga Sepulcro", "tombturtle", 86, false, true),
            new EnemyDefinition("kraken", "El Kraken", "kraken", 150, true),
            new EnemyDefinition("morsa", "Morsa Rompehielos", "walrus", 52),
            new EnemyDefinition("reloj_arena", "Reloj de Arena", "hourglass", 42),
            new EnemyDefinition("buho", "Búho de Escarcha", "frostowl", 40),
            new EnemyDefinition("mamut", "Mamut Esquelético", "bonemammoth", 94, false, true),
            new EnemyDefinition("invierno", "El Viejo Invierno", "oldwinter", 150, true),
            new EnemyDefinition("dado", "Dado del Diablo", "demondie", 48),
            new EnemyDefinition("genio", "Genio de la Lámpara", "djinn", 48),
            new EnemyDefinition("ciempies", "Ciempiés de Hierro", "ironcentipede", 46),
            new EnemyDefinition("locomotora", "Locomotora Infernal", "hellengine", 98, false, true),
            new EnemyDefinition("toro", "El Toro de Bronce", "bronzebull", 170, true),
            new EnemyDefinition("maniqui", "Maniquí Sin Rostro", "mannequin", 50),
            new EnemyDefinition("enjambre", "Enjambre Abisal", "abyssswarm", 46),
            new EnemyDefinition("cubo", "Cubo Gelatinoso", "gelcube", 54),
            new EnemyDefinition("estrella", "Estrella Caída", "fallenstar", 44),
            new EnemyDefinition("recaudador", "Recaudador Infernal", "taxdemon", 92, false, true),
            new EnemyDefinition("gorgona", "Gorgona", "gorgon", 86, false, true),
            new EnemyDefinition("obelisco", "Obelisco del Vacío", "obelisk", 88, false, true),
            new EnemyDefinition("parca", "La Parca", "reaper", 165, true),
            new EnemyDefinition("luna", "La Luna Caída", "moon", 170, true),
            new EnemyDefinition("dios", "El Dios Olvidado", "oldgod", 170, true),
        }.Concat(FairDefinitions).ToArray());
        private static readonly string[] HordeSoloOrder = new[] { "espantajo", "totem", "gato", "barquero", "rape", "sirena", "morsa", "reloj_arena", "buho", "dado", "genio", "ciempies", "maniqui", "enjambre", "cubo", "estrella" }.Concat(FairSolos).ToArray();
        /// <summary>Their elites, floor by floor: one for each of floors 1 to 4 and the three of the depths.</summary>
        private static readonly string[] HordeElites = new[] { "peste", "tortuga", "mamut", "locomotora", "recaudador", "gorgona", "obelisco" }.Concat(FairElites).ToArray();
        private static HashSet<string> hordeAis;
        public static bool IsHorde(string ai) => ai != null && (hordeAis ??= new HashSet<string>(HordeDefinitions.Concat(CrowdDefinitions).Select(d => d.Ai))).Contains(ai);
        /// <summary>Not one of the fifteen or so each floor was born with: the variety enemies and the horde.</summary>
        public static bool IsGuest(string ai) => IsVariety(ai) || IsHorde(ai);

        /// <summary>Spanish names of their statuses, and of the fair's (no collisions with cards, relics, identities, intents or other floors).</summary>
        public static readonly IReadOnlyDictionary<StatusKind, string> HordeStatusNames = FairStatusNames.Select(s => new KeyValuePair<StatusKind, string>(s.kind, s.name)).Concat(new Dictionary<StatusKind, string> {
            [StatusKind.Crows] = "Cuervos", [StatusKind.Faces] = "Caras", [StatusKind.Lives] = "Vidas", [StatusKind.Sap] = "Savia", [StatusKind.Lantern] = "Linterna", [StatusKind.Spite] = "Despecho",
            [StatusKind.Scales] = "Escamas", [StatusKind.Flight] = "Vuelo", [StatusKind.Sand] = "Granos", [StatusKind.Inertia] = "Inercia", [StatusKind.Drift] = "Nevada", [StatusKind.Buried] = "Bajo Tierra",
            [StatusKind.Countdown] = "Cuenta Atrás", [StatusKind.Boil] = "Hervor", [StatusKind.Mimicry] = "Imitación", [StatusKind.Swarm] = "Bandada", [StatusKind.Gel] = "Gelatina", [StatusKind.Tax] = "Impuestos",
            [StatusKind.Reaping] = "Siega", [StatusKind.Hollow] = "Hambruna",
        }).ToDictionary(s => s.Key, s => s.Value);

        private const string CountdownRule = "Cuenta Atrás: baja 1 cada vez que actúa. Si en un turno le quitas un 15 % de su vida o más, sube 1.";
        private static IEnumerable<EnemyProfile> BuildHordeProfiles() => new[] {
            // ---- floor 1
            new EnemyProfile { Ai = "espantajo", Tier = EnemyTier.Normal, SoloPool = true, MinFloor = 1, MaxFloor = 2, Identity = "Amo de los Cuervos",
                Title = "No espanta a los cuervos: trabajan para él. Cada Ataque que le aciertes espanta a uno.",
                Mechanics = L("Cuervos: Picotazos golpea una vez por cada uno.", "Cada Ataque tuyo que le haga daño espanta a uno."),
                StartStatuses = S((StatusKind.Crows, 4)), Moves = L("pecking", "straw_slap", "rusty_sickle", "caw") },
            new EnemyProfile { Ai = "totem", Tier = EnemyTier.Normal, SoloPool = true, MinFloor = 1, MaxFloor = 2, Identity = "Tres Caras",
                Title = "Una muerde, otra llora y otra maldice. Cada tercio de vida que le quites tira una cara, y con ella lo que hacía.",
                Mechanics = L("Caras: golpea y se cubre una vez por cara.", "Pierde una por cada tercio de su vida, y no la recupera."),
                StartStatuses = S((StatusKind.Faces, 3)), Moves = L("choir", "three_stares") },
            new EnemyProfile { Ai = "gato", Tier = EnemyTier.Normal, SoloPool = true, MinFloor = 1, MaxFloor = 3, Identity = "Siete Vidas",
                Title = "Ningún golpe le quita más de una vida: valen más siete golpes pequeños que uno enorme.",
                Mechanics = L("Vidas: un solo golpe le quita como mucho una séptima parte de su vida.", "El Veneno y el Fuego no entienden de vidas."),
                StartStatuses = S((StatusKind.Lives, 7)), Moves = L("scratch", "pounce", "hiss_back") },
            new EnemyProfile { Ai = "peste", Tier = EnemyTier.Elite, HasPhase = true, MinFloor = 1, MaxFloor = 1, Identity = "Médico Sin Cura",
                Title = "Te contagia y luego se cobra la visita: cuanto más Veneno tengas, más pega y más se cura.",
                Mechanics = L("Incensario suma a su golpe el Veneno que tengas.", "Sangría lo cura por cada Veneno que tengas.", "Con la mitad de vida: Epidemia (dobla tu Veneno y gana 2 de Fuerza)."),
                Moves = L("prescription", "lancet", "censer", "bloodletting", "epidemic") },
            new EnemyProfile { Ai = "roble", Tier = EnemyTier.Boss, HasPhase = true, MinFloor = 1, MaxFloor = 1,
                Title = "Creció sobre un cementerio y aprendió a comer. Tus Habilidades le dan de beber.",
                Mechanics = L("Savia: cada Habilidad que juegues lo cura tanto como Savia tenga.", "Raíces te deja Enredado: robas una carta menos.", "Con la mitad de vida: Primavera Negra (se cura, y gana Savia y 2 de Fuerza)."),
                StartStatuses = S((StatusKind.Sap, 2)), Moves = L("branch_slam", "roots", "drink_deep", "black_spring") },
            // ---- floor 2
            new EnemyProfile { Ai = "barquero", Tier = EnemyTier.Normal, SoloPool = true, MinFloor = 2, MaxFloor = 3, Identity = "Peaje",
                Title = "Cobra por adelantado: si llevas para el Peaje, te lo quita y pega la mitad. Si no llevas, reza.",
                Mechanics = L("Peaje: si tienes ese oro se lo queda y el golpe baja a la mitad.", "Si lo matas, recuperas todo lo que te ha cobrado."), Moves = L("toll_oar", "oar_sweep", "river_fog") },
            new EnemyProfile { Ai = "rape", Tier = EnemyTier.Normal, SoloPool = true, MinFloor = 2, MaxFloor = 3, Identity = "Luz Falsa",
                Title = "Su luz te hipnotiza: si no se la apagas a golpes, el turno siguiente tienes 1 de maná menos.",
                Mechanics = L("Linterna: cada golpe que le aciertes le quita 1.", "Si le queda alguna cuando actúa, te deja con 1 de maná menos. Después la vuelve a encender."),
                StartStatuses = S((StatusKind.Lantern, 2)), Moves = L("deep_bite", "gnash", "false_light") },
            new EnemyProfile { Ai = "sirena", Tier = EnemyTier.Normal, SoloPool = true, MinFloor = 2, MaxFloor = 2, Identity = "Celosa",
                Title = "No soporta que la ignoren. Si pasas un turno sin golpearla, lo pagas.",
                Mechanics = L("Despecho: si en tu turno ningún golpe la toca, gana tanta Fuerza como Despecho tenga."), StartStatuses = S((StatusKind.Spite, 3)), Moves = L("nails", "siren_song", "cold_kiss") },
            new EnemyProfile { Ai = "tortuga", Tier = EnemyTier.Elite, HasPhase = true, MinFloor = 2, MaxFloor = 2, Identity = "Escamas",
                Title = "Mientras le queden Escamas, tus golpes le hacen la mitad. Rómpeselas con muchos golpes pequeños.",
                Mechanics = L("Escamas: mientras tenga alguna, los golpes le hacen la mitad. Cada golpe que la toque rompe una.", "Invoca Esqueletos Alzados (no dan oro; como mucho 2 por combate).", "Con la mitad de vida: Despertar a los Muertos (2 Esqueletos y 2 de Fuerza)."),
                StartStatuses = S((StatusKind.Scales, 6)), Summons = L("esqueleto"), SummonBudget = 2, Moves = L("beak", "gravequake", "withdraw", "wake_the_dead") },
            new EnemyProfile { Ai = "kraken", Tier = EnemyTier.Boss, HasPhase = true, MinFloor = 2, MaxFloor = 2,
                Title = "Te agarra las cartas con los tentáculos. Hazle daño de verdad en un turno y las suelta todas.",
                Mechanics = L("Buche: las cartas que te agarra no vuelven hasta que las suelta o muere.", "Si en un turno le quitas un 15 % de su vida o más, las suelta todas.", "Estrujar golpea una vez más por cada carta que tenga (como mucho 6 golpes).", "Con la mitad de vida: Abismo (agarra 2 y gana 3 de Fuerza)."),
                Moves = L("grab", "squeeze", "ink_cloud", "maelstrom", "abyss") },
            // ---- floor 3
            new EnemyProfile { Ai = "morsa", Tier = EnemyTier.Normal, SoloPool = true, MinFloor = 3, MaxFloor = 3, Identity = "Rompehielos",
                Title = "Cuanto más escudo tengas, más fuerte embiste. Cúbrete lo justo o mátala antes.",
                Mechanics = L("Colmillos Rompehielos suma a su golpe la mitad del escudo que tengas."), Moves = L("icebreaker", "belly_flop", "bellow") },
            new EnemyProfile { Ai = "reloj_arena", Tier = EnemyTier.Normal, SoloPool = true, MinFloor = 3, MaxFloor = 4, Identity = "Cuenta Granos",
                Title = "Cada carta que juegas es un grano. Cuando se acaban se da la vuelta, más fuerte y más sano.",
                Mechanics = L("Granos: baja 1 con cada carta que juegues.", "Al llegar a 0 gana 1 de Fuerza, se cura y vuelve a 14."), StartStatuses = S((StatusKind.Sand, 14)), Moves = L("sand_slap", "sandstorm_hits", "flip") },
            new EnemyProfile { Ai = "buho", Tier = EnemyTier.Normal, SoloPool = true, MinFloor = 3, MaxFloor = 3, Identity = "En el Aire",
                Title = "Volando solo le haces la mitad. Bájalo a golpes: si cae, pierde el turno.",
                Mechanics = L("Vuelo: mientras tenga, los golpes le hacen la mitad. Cada golpe que lo toque le quita 1.", "Si se queda sin Vuelo cae Aturdido, y al turno siguiente vuelve a subir."),
                StartStatuses = S((StatusKind.Flight, 4)), Moves = L("talons", "swoop", "snow_feathers", "take_off", "stunned") },
            new EnemyProfile { Ai = "mamut", Tier = EnemyTier.Elite, HasPhase = true, MinFloor = 3, MaxFloor = 3, Identity = "Estampida",
                Title = "Cada embestida que te alcanza lo lanza más fuerte. Párale una entera con escudo y se frena en seco.",
                Mechanics = L("Inercia: se suma a cada uno de sus golpes.", "Si un ataque suyo te quita vida, gana más. Si lo paras entero, la pierde toda.", "Con la mitad de vida: Deshielo (gana Inercia y 2 de Fuerza)."), Moves = L("tusk_lift", "stampede", "trumpet", "thaw") },
            new EnemyProfile { Ai = "invierno", Tier = EnemyTier.Boss, HasPhase = true, MinFloor = 3, MaxFloor = 3,
                Title = "La nieve se amontona hasta que te la echa encima. Cada carta que juegas derrite un poco.",
                Mechanics = L("Nevada: cada carta que juegues le quita 1.", "Ventisca Eterna suma a su golpe 3 por cada Nevada, y las gasta.", "Con la mitad de vida: Solsticio (8 de Nevada y 3 de Fuerza)."),
                StartStatuses = S((StatusKind.Drift, 4)), Moves = L("frozen_palm", "let_it_snow", "endless_blizzard", "solstice") },
            // ---- floor 4
            new EnemyProfile { Ai = "dado", Tier = EnemyTier.Normal, SoloPool = true, MinFloor = 4, MaxFloor = 4, Identity = "Azar",
                Title = "Cada turno sale una cara distinta: del 1 al 6. Mira lo que ha salido antes de decidir.",
                Mechanics = L("Tirada pega más cuanto más alto salga.", "Dados Rodantes golpea tantas veces como lo que salga.", "Doble o Nada: con par gana Fuerza; con impar te deja Vulnerable."), Moves = L("high_roll", "rolling_dice", "double_or_nothing") },
            new EnemyProfile { Ai = "genio", Tier = EnemyTier.Normal, SoloPool = true, MinFloor = 4, MaxFloor = 4, Identity = "Tres Deseos",
                Title = "Te concede tres deseos de verdad: Fuerza, vida y oro. Y se los cobra.",
                Mechanics = L("Deseo de Poder: tú ganas 2 de Fuerza y él, 4.", "Deseo de Salud: te cura y te deja Vulnerable.", "Deseo de Riqueza: te da oro y un golpe."), Moves = L("wish_power", "wish_health", "wish_wealth", "the_price") },
            new EnemyProfile { Ai = "ciempies", Tier = EnemyTier.Normal, SoloPool = true, MinFloor = 4, MaxFloor = 4, Identity = "Excavador",
                Title = "Se mete bajo el suelo, donde no le llega ningún golpe, y sale debajo de ti. Aprovecha para cubrirte.",
                Mechanics = L("Bajo Tierra: no le afecta ningún golpe. Al turno siguiente emerge con uno muy fuerte."), Moves = L("iron_jaws", "burrow", "emerge", "stoke_joints") },
            new EnemyProfile { Ai = "locomotora", Tier = EnemyTier.Elite, HasPhase = true, MinFloor = 4, MaxFloor = 4, Identity = "Sin Frenos",
                Title = "Cuando la cuenta llega a 1, te arrolla. Dale fuerte en un turno y la retrasas.",
                Mechanics = L(CountdownRule, "Con 1 te Arrolla, y la cuenta vuelve a 3.", "Con la mitad de vida: A Todo Vapor (3 de Fuerza y la cuenta a 2)."), StartStatuses = S((StatusKind.Countdown, 3)), Moves = L("piston", "steam_whistle", "run_over", "full_steam") },
            new EnemyProfile { Ai = "toro", Tier = EnemyTier.Boss, HasPhase = true, MinFloor = 4, MaxFloor = 4,
                Title = "Cada golpe que le das lo calienta, y todo ese calor sale por su boca. Mejor pocos y fuertes.",
                Mechanics = L("Hervor: gana 1 por cada golpe que lo toque.", "Aliento de Horno suma a su golpe 2 por cada Hervor, y lo gasta.", "Con la mitad de vida: Bronce al Rojo (3 de Fuerza y 1 de Piel Ardiente)."),
                StartStatuses = S((StatusKind.Boil, 2)), Moves = L("gore", "stamp", "furnace_breath", "red_hot") },
            // ---- from floor 5 on
            new EnemyProfile { Ai = "maniqui", Tier = EnemyTier.Normal, SoloPool = true, MinFloor = DeepFloor, MaxFloor = NoLastFloor, Identity = "Imitador",
                Title = "Hace lo que tú: golpea tantas veces como Ataques hayas jugado este turno.",
                Mechanics = L("Imitación: Copiar el Paso golpea una vez por cada Ataque que juegues ese turno (como mucho 6).", "Reflejar gana tanto escudo como tengas tú."), StartStatuses = S((StatusKind.Mimicry, 1)), Moves = L("copy_step", "mirror_guard", "borrowed_blade") },
            new EnemyProfile { Ai = "enjambre", Tier = EnemyTier.Normal, SoloPool = true, MinFloor = DeepFloor, MaxFloor = NoLastFloor, Identity = "Mil Bocas",
                Title = "Golpea una vez por cada sexto de vida que le quede. Cuantos menos sean, menos muerden.",
                Mechanics = L("Bandada: sus ataques dan un golpe por cada sexta parte de vida que le quede."), StartStatuses = S((StatusKind.Swarm, 6)), Moves = L("thousand_bites", "drain_swarm", "scatter") },
            new EnemyProfile { Ai = "cubo", Tier = EnemyTier.Normal, SoloPool = true, MinFloor = DeepFloor, MaxFloor = NoLastFloor, Identity = "Digestión",
                Title = "La primera carta que juegas cada turno se le queda pegada dentro. Empieza por la que menos te importe.",
                Mechanics = L("Gelatina: se queda la primera carta que juegues cada turno. Las recuperas todas al matarlo.", "Digerir pega más por cada carta que tenga dentro, y después las escupe a tu descarte."), StartStatuses = S((StatusKind.Gel, 1)), Moves = L("engulf_slam", "digest", "wobble") },
            new EnemyProfile { Ai = "estrella", Tier = EnemyTier.Normal, SoloPool = true, MinFloor = DeepFloor, MaxFloor = NoLastFloor, Identity = "A Punto de Estallar",
                Title = "Cada turno brilla más, y al morir lo suelta todo. Mátala pronto y con escudo.",
                Mechanics = L("Rencor: al morir te hace tanto daño como Rencor tenga (tu escudo lo para). Crece cada turno.", "En su quinto turno estalla sola."), StartStatuses = S((StatusKind.Grudge, 6)), Moves = L("meteor_dive", "swell", "solar_flare", "supernova") },
            new EnemyProfile { Ai = "recaudador", Tier = EnemyTier.Elite, HasPhase = true, MinFloor = DeepFloor, MaxFloor = NoLastFloor, Identity = "Todo se Paga",
                Title = "Cada carta que juegas te cuesta oro. Cuando no te quede, la pagas con vida.",
                Mechanics = L("Impuestos: cada carta que juegues te quita ese oro; lo que no puedas pagar es daño (tu escudo lo para).", "Si lo matas, recuperas todo lo que te ha cobrado.", "Con la mitad de vida: Embargo (sube los Impuestos y gana 3 de Fuerza)."),
                StartStatuses = S((StatusKind.Tax, 2)), Moves = L("money_bag", "sit_down", "invoice", "foreclosure") },
            new EnemyProfile { Ai = "gorgona", Tier = EnemyTier.Elite, HasPhase = true, MinFloor = DeepFloor, MaxFloor = NoLastFloor, Identity = "Ojos de Piedra",
                Title = "Su mirada vuelve piedra tus cartas y te deja Heridas en su lugar. No dejes que te mire muchas veces.",
                Mechanics = L("Mirada de Piedra se queda 2 cartas (vuelven cuando muera) y mete 2 Heridas en tu pila de robo.", "Con la mitad de vida: Mil Miradas (3 cartas y 3 de Fuerza)."), Moves = L("stone_gaze", "claw_rake", "tail_sweep", "viper_hair", "thousand_gazes") },
            new EnemyProfile { Ai = "obelisco", Tier = EnemyTier.Elite, HasPhase = true, MinFloor = DeepFloor, MaxFloor = NoLastFloor, Identity = "Traga Estados",
                Title = "Los estados que le pones se los come: cada uno distinto le da Fuerza. Contra él, golpes limpios.",
                Mechanics = L("Hambruna: al actuar se quita todos sus perjuicios y elementos, y gana 2 de Fuerza por cada uno distinto.", "Con la mitad de vida: Abrirse (2 de Desvío y 3 de Fuerza)."), StartStatuses = S((StatusKind.Hollow, 2)), Moves = L("void_beam", "monolith_fall", "gravity", "open_up") },
            new EnemyProfile { Ai = "parca", Tier = EnemyTier.Boss, HasPhase = true, MinFloor = DeepFloor, MaxFloor = NoLastFloor,
                Title = "Tiene paciencia hasta que te ve débil. Con poca vida, sus golpes hacen el triple.",
                Mechanics = L("Siega: si te queda ese tanto por ciento de vida o menos, sus golpes hacen el triple.", "Con la mitad de vida: Ha Llegado la Hora (la Siega sube a 50 y gana 3 de Fuerza)."), StartStatuses = S((StatusKind.Reaping, 30)), Moves = L("scythe", "harvest", "death_knell", "the_hour") },
            new EnemyProfile { Ai = "luna", Tier = EnemyTier.Boss, HasPhase = true, MinFloor = DeepFloor, MaxFloor = NoLastFloor,
                Title = "Cada turno está más cerca. Cuando la cuenta llega a 1 se te cae encima. Empújala a golpes.",
                Mechanics = L(CountdownRule, "Con 1 cae entera sobre ti, y la cuenta vuelve a 5.", "Con la mitad de vida: Eclipse Rojo (3 de Fuerza y la cuenta a 3)."), StartStatuses = S((StatusKind.Countdown, 5)), Moves = L("lunar_bite", "meteor_rain", "low_tide", "moonfall", "red_eclipse") },
            new EnemyProfile { Ai = "dios", Tier = EnemyTier.Boss, HasPhase = true, MinFloor = DeepFloor, MaxFloor = NoLastFloor,
                Title = "Dicta mandamientos: no golpear, no cubrirte o no correr. Romperlos le da Fuerza.",
                Mechanics = L("Veto: cada carta prohibida que juegues le da Fuerza para su próxima acción.", "Vigilancia: desde tu 5.ª carta, cada una le da 1 de Fuerza.", "Con la mitad de vida: El Último Mandamiento (los tres a la vez y 3 de Fuerza)."), Moves = L("no_killing", "heavy_hand", "no_hiding", "divine_clap", "no_running", "last_commandment") },
        };

        /// <summary>Their groups: two that make each other worse.</summary>
        public static IReadOnlyList<EncounterGroup> HordeGroups => hordeGroups ??= Array.AsReadOnly(new[] {
            new EncounterGroup { Key = "maizal", Name = "Maizal Maldito", Members = L("espantajo", "cuervo"), MinFloor = 1, MaxFloor = 2, Synergy = "El Espantapájaros entretiene mientras el Cuervo espera a que alguien caiga para comérselo." },
            new EncounterGroup { Key = "templo_hundido", Name = "Templo Olvidado", Members = L("totem", "escarabajo"), MinFloor = 1, MaxFloor = 1, Synergy = "Tienes que elegir: tirarle caras al Tótem o romperle el escudo al Escarabajo antes de que embista." },
            new EncounterGroup { Key = "noche_de_brujas", Name = "Noche de Brujas", Members = L("gato", "acolito"), MinFloor = 1, MaxFloor = 2, Synergy = "El Acólito le devuelve al Gato las vidas que le vas quitando." },
            new EncounterGroup { Key = "embarcadero", Name = "Embarcadero de las Ánimas", Members = L("barquero", "mano"), HpFactor = .7, MinFloor = 2, MaxFloor = 3, Synergy = "Uno te cobra el Peaje y la otra te vacía la bolsa: sin oro, el Barquero pega entero." },
            new EncounterGroup { Key = "arrecife", Name = "Arrecife Hundido", Members = L("rape", "sirena"), HpFactor = .6, MinFloor = 2, MaxFloor = 2, Synergy = "Los dos quieren tus golpes: el Pez para apagar su Linterna y la Sirena para no enfadarse." },
            new EncounterGroup { Key = "banquisa", Name = "Banquisa Rota", Members = L("morsa", "buho"), HpFactor = .7, MinFloor = 3, MaxFloor = 3, Synergy = "El Búho te obliga a cubrirte y la Morsa se alimenta de tu escudo." },
            new EncounterGroup { Key = "campanario", Name = "Campanario Parado", Members = L("reloj_arena", "anima"), HpFactor = .75, MinFloor = 3, MaxFloor = 3, Synergy = "El Ánima te cobra las cartas que te guardas y el Reloj, las que juegas." },
            new EncounterGroup { Key = "casino", Name = "Casino Infernal", Members = L("dado", "diablillo"), MinFloor = 4, MaxFloor = 4, Synergy = "El Diablillo no para de atacar y el Dado nunca sabes cuánto pegará." },
            new EncounterGroup { Key = "bazar", Name = "Bazar en Llamas", Members = L("genio", "salamandra"), HpFactor = .75, MinFloor = 4, MaxFloor = 4, Synergy = "El Genio te cura para que la Salamandra tenga más que quemar." },
            new EncounterGroup { Key = "galeria", Name = "Galería Hundida", Members = L("ciempies", "fundidor"), HpFactor = .7, MinFloor = 4, MaxFloor = 4, Synergy = "Mientras el Ciempiés está Bajo Tierra, el Fundidor te llena de Ascuas." },
            new EncounterGroup { Key = "museo", Name = "Museo de Cera", Members = L("maniqui", "cubo"), MinFloor = DeepFloor, MaxFloor = NoLastFloor, Synergy = "El Cubo se queda tu primera carta y el Maniquí copia las demás." },
            new EncounterGroup { Key = "fin_del_mundo", Name = "Fin del Mundo", Members = L("estrella", "enjambre"), MinFloor = DeepFloor, MaxFloor = NoLastFloor, Synergy = "Si matas a la Estrella te estalla encima, y si no la matas, también." },
        }.Concat(FairGroups).ToArray());

        /// <summary>Their boss fights: one for each of floors 1 to 4 and the three of the depths.</summary>
        public static IReadOnlyList<BossEncounter> HordeBossEncounters => hordeBossEncounters ??= Array.AsReadOnly(
            HordeDefinitions.Where(d => d.Boss).Select(d => new BossEncounter { Key = d.Ai, Name = d.Name, Members = L(d.Ai) }).ToArray());
        /// <summary>The boss fights of the horde that belong to that floor (<see cref="DeepFloor"/>: the ones of the depths).</summary>
        private static IEnumerable<string> HordeBosses(int floor) => HordeBossEncounters.Concat(CrowdBossEncounters).Where(b => Profile(b.Key).MinFloor == floor).Select(b => b.Key);
        private static IEnumerable<string> HordeElitesOf(int floor) => HordeElites.Concat(CrowdElites).Where(a => Profile(a).MinFloor == floor);

        /// <summary>Whether something that lives on floors <paramref name="min"/> to <paramref name="max"/> comes out on that one: the floors past the
        /// fourth take turns with what lives on floors 3 and 4, and besides have the enemies of the depths.</summary>
        private static bool Lives(int min, int max, int floor) { var hall = RosterFloor(floor); return min <= hall && hall <= max || min >= DeepFloor && min <= floor && floor <= max; }

        /// <summary>Elites an expanded floor rolls. From the fifth on, the ones of the depths weigh double: they are what is new there.</summary>
        public static IReadOnlyList<string> EliteRoll(int floor)
        {
            var list = FloorElites(RosterFloor(floor)); if (floor < DeepFloor) return list;
            var deep = HordeElitesOf(DeepFloor).ToList(); return list.Concat(deep).Concat(deep).ToList();
        }
        /// <summary>Bosses an expanded floor picks from: those of its hall and, from the fifth on, the ones of the depths too.</summary>
        public static IReadOnlyList<string> BossRoll(int floor) => floor < DeepFloor ? FloorBossKeys(floor) : FloorBossKeys(RosterFloor(floor)).Concat(HordeBosses(DeepFloor)).ToList();

        /// <summary>How much of a starting status an enemy of that floor has: the amounts that are life, gold or damage grow like them.</summary>
        private static Big StartAmount(string ai, StatusAmount s, int floor)
        {
            if (IsCrowd(ai)) return CrowdAmount(s.Kind, s.Amount, floor);
            switch (s.Kind)
            {
                case StatusKind.Wick: return Grow(s.Amount, floor);
                case StatusKind.Sap: case StatusKind.Tax: return ScaleLife(s.Amount, floor);
                case StatusKind.Hollow: case StatusKind.Spite: return Grow(s.Amount, floor);
                case StatusKind.Grudge: return IsHorde(ai) ? Scale(s.Amount, floor) : s.Amount;
                default: return s.Amount;
            }
        }
    }

    /// <summary>Numbers and per-hit rules of the horde.</summary>
    public static class HordeRules
    {
        /// <summary>Losing this share of its maximum life in one turn makes El Kraken let go and pushes a Cuenta Atrás back.</summary>
        public const int BigBlowPercent = 15;
        /// <summary>Grains in the hourglass, blows to put the lantern out, and the most blows of Copiar el Paso, Estrujar and the like.</summary>
        public const int Sand = 14, Lantern = 2, MostHits = 6;
        /// <summary>Statuses that change while the hero plays: the screen shows each change beside its owner.</summary>
        public static readonly IReadOnlyList<StatusKind> Ticking = Array.AsReadOnly(new[] { StatusKind.Crows, StatusKind.Faces, StatusKind.Lantern, StatusKind.Scales, StatusKind.Flight, StatusKind.Sand, StatusKind.Drift, StatusKind.Countdown, StatusKind.Boil, StatusKind.Reels, StatusKind.OnGuard, StatusKind.Beat, StatusKind.Slumber });

        /// <summary>What a blow does before it finds the block: nothing under the floor, half through Escamas, in the air, shut or on guard, and twice into an open mouth.</summary>
        internal static Big Soften(EnemyState enemy, Big amount) =>
            enemy.Statuses[StatusKind.Gaping] > 0 ? amount * 2 : enemy.Statuses[StatusKind.Scales] > 0 || enemy.Statuses[StatusKind.Flight] > 0 || enemy.Statuses[StatusKind.Shut] > 0 || enemy.Statuses[StatusKind.OnGuard] > 0 ? (amount + 1) / 2 : amount;
        /// <summary>Vidas: a blow takes one of them at most.</summary>
        internal static Big OneLife(EnemyState enemy, Big amount)
        { var lives = enemy.Statuses[StatusKind.Lives]; return lives > 0 ? Num.Min(amount, Num.Max(1, (enemy.MaxHp + lives - 1) / lives)) : amount; }

        /// <summary>After a blow reached it (its block or its life).</summary>
        internal static void AfterTouch(EnemyState enemy, Big absorbed)
        {
            var s = enemy.Statuses;
            if (s[StatusKind.Husk] > 0 && absorbed > 0 && enemy.Block <= 0) enemy.Grounded = true;   // the shell is broken
            if (s[StatusKind.Secret] > 0) s.Remove(StatusKind.Secret);
            if (s[StatusKind.Scales] > 0) s.Tick(StatusKind.Scales);
            if (s[StatusKind.Lantern] > 0) s.Tick(StatusKind.Lantern);
            if (s[StatusKind.Boil] > 0) s.Add(StatusKind.Boil, 1);
            if (s[StatusKind.Flight] > 0) { s.Tick(StatusKind.Flight); if (s[StatusKind.Flight] == 0) enemy.Grounded = true; }
        }
        /// <summary>It has lost a big share of its life since the hero's turn began.</summary>
        internal static bool Shaken(EnemyState enemy) => (enemy.HpAtTurnStart - enemy.Hp) * 100 >= enemy.MaxHp * BigBlowPercent;
        /// <summary>The faces a totem has left with the life it has (they never come back).</summary>
        internal static void SettleFaces(EnemyState enemy)
        {
            var faces = enemy.Statuses[StatusKind.Faces]; if (faces <= 0 || !enemy.Alive) return;
            enemy.Statuses.Set(StatusKind.Faces, Num.Min(faces, Num.Max(1, (3 * enemy.Hp + enemy.MaxHp - 1) / enemy.MaxHp)));
        }
        /// <summary>Blows of a swarm: one for each part of its life that is left.</summary>
        internal static int Parts(EnemyState enemy) { var n = enemy.Statuses[StatusKind.Swarm]; return Math.Max(1, ((n * enemy.Hp + enemy.MaxHp - 1) / enemy.MaxHp).Count(20)); }
    }
}
