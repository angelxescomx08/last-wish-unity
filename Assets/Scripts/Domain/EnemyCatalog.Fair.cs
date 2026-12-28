using System;
using System.Collections.Generic;

namespace LastWish.Domain
{
    /// <summary>
    /// The travelling fair (user, 2026-12-28: «quiero que añadas más enemigos para más variedad, más ataques, diferentes habilidades»): 8 normals and 2 elites that join the horde
    /// (<see cref="HordeDefinitions"/>) and come out with it. Each one looks at something nobody else does: when you strike, in what order you play, how many cards, what you have seen.
    /// Their moves are in <c>EnemyPatterns.Fair</c> and their rules in <c>CombatState.Fair</c>; drawn in Tools/SpriteEnemies like the rest.
    /// </summary>
    public static partial class EnemyCatalog
    {
        private static readonly EnemyDefinition[] FairDefinitions = {
            new EnemyDefinition("planta", "Planta Carnívora", "flytrap", 54),
            new EnemyDefinition("tragaperras", "Tragaperras Manca", "slotmachine", 52),
            new EnemyDefinition("cangrejo", "Cangrejo de Cofre", "chestcrab", 44),
            new EnemyDefinition("sota", "Sota de Picas", "cardjack", 46),
            new EnemyDefinition("ettin", "Gigante Bicéfalo", "ettin", 90, false, true),
            new EnemyDefinition("caja", "Caja Sorpresa", "jackbox", 48),
            new EnemyDefinition("guillotina", "Guillotina Viviente", "guillotine", 46),
            new EnemyDefinition("esfinge", "La Esfinge", "sphinx", 92, false, true),
            new EnemyDefinition("corazon", "Corazón Delator", "heart", 52),
            new EnemyDefinition("eco", "Eco de Tinta", "inkdouble", 50),
        };
        private static readonly string[] FairSolos = { "planta", "tragaperras", "cangrejo", "sota", "caja", "guillotina", "corazon", "eco" }, FairElites = { "ettin", "esfinge" };

        /// <summary>Spanish names of their statuses.</summary>
        private static readonly (StatusKind kind, string name)[] FairStatusNames = {
            (StatusKind.Shut, "Cerrada"), (StatusKind.Gaping, "Fauces Abiertas"), (StatusKind.Reels, "Rodillos"), (StatusKind.Husk, "Caparazón"), (StatusKind.OnGuard, "En Guardia"),
            (StatusKind.Secret, "Sorpresa"), (StatusKind.Beat, "Latido"), (StatusKind.Riddle, "Acertijo"),
        };

        private static IEnumerable<EnemyProfile> BuildFairProfiles() => new[] {
            new EnemyProfile { Ai = "planta", Tier = EnemyTier.Normal, SoloPool = true, MinFloor = 1, MaxFloor = 2, Identity = "Paciente",
                Title = "Cerrada casi no le haces daño. Pero para morderte tiene que abrirse, y abierta recibe el doble.",
                Mechanics = L("Cerrada: los golpes le hacen la mitad.", "Fauces Abiertas: los golpes le hacen el doble, y su próximo mordisco es muy fuerte."), StartStatuses = S((StatusKind.Shut, 1)), Moves = L("unfurl", "chomp") },
            new EnemyProfile { Ai = "tragaperras", Tier = EnemyTier.Normal, SoloPool = true, MinFloor = 1, MaxFloor = 4, Identity = "Avara",
                Title = "Juega 3 cartas seguidas del mismo tipo y canta premio: suelta oro y pierde el turno. Cada premio pide una carta más.",
                Mechanics = L("Rodillos: cuántas cartas seguidas del mismo tipo (Ataque, Habilidad o Poder) te faltan para el premio.", "Con el premio suelta oro y queda Aturdida."), StartStatuses = S((StatusKind.Reels, 3)), Moves = L("cherries", "one_arm", "neon") },
            new EnemyProfile { Ai = "cangrejo", Tier = EnemyTier.Normal, SoloPool = true, MinFloor = 2, MaxFloor = 3, Identity = "Bien Guardado",
                Title = "El escudo no se le va nunca. Rómpeselo entero y se queda sin saber qué hacer.",
                Mechanics = L("Caparazón: conserva el escudo de un turno a otro.", "Si un golpe se lo quita todo, queda Aturdido."), StartStatuses = S((StatusKind.Husk, 1)), Moves = L("dig_in", "pincer", "snip_snap") },
            new EnemyProfile { Ai = "sota", Tier = EnemyTier.Normal, SoloPool = true, MinFloor = 2, MaxFloor = 4, Identity = "Esgrimista",
                Title = "Después de cada Ataque se pone En Guardia. Juega otra cosa en medio y vuelve a abrirse.",
                Mechanics = L("En Guardia: los golpes le hacen la mitad. Se pone después de cada carta de Ataque y la baja con cualquier otra."), Moves = L("pike_thrust", "card_fan", "shuffle_up") },
            new EnemyProfile { Ai = "ettin", Tier = EnemyTier.Elite, HasPhase = true, MinFloor = 2, MaxFloor = 2, Identity = "Dos Opiniones",
                Title = "Tiene dos cabezas y hace dos cosas a la vez. Con la mitad de vida pierde una, y la otra se enfada.",
                Mechanics = L("Cada turno golpea y además se cubre, te debilita o gana Fuerza.", "Con la mitad de vida: Una Menos (gana 3 de Fuerza y ya solo golpea)."), Moves = L("both_heads", "argue", "agree", "one_less", "grief_club", "grief_flail") },
            new EnemyProfile { Ai = "caja", Tier = EnemyTier.Normal, SoloPool = true, MinFloor = 3, MaxFloor = 4, Identity = "No Mires",
                Title = "No sabes qué va a salir de ella hasta que le das un golpe.",
                Mechanics = L("Sorpresa: esconde lo que va a hacer. El primer golpe que la toque en tu turno la abre un poco y lo ves."), StartStatuses = S((StatusKind.Secret, 1)), Moves = L("boo", "sharp_confetti", "canned_laughter", "squirting_flower") },
            new EnemyProfile { Ai = "guillotina", Tier = EnemyTier.Normal, SoloPool = true, MinFloor = 3, MaxFloor = 4, Identity = "Sin Piedad",
                Title = "Si no tienes escudo cuando cae la cuchilla, pega el doble. Un poco basta.",
                Mechanics = L("Caída Libre hace el doble de daño si en ese momento no te queda escudo."), Moves = L("drop_blade", "hoist", "basket") },
            new EnemyProfile { Ai = "esfinge", Tier = EnemyTier.Elite, HasPhase = true, MinFloor = 3, MaxFloor = 3, Identity = "Acertijos",
                Title = "Te pide un número exacto de cartas. Termina el turno habiendo jugado justo esas y no sabe qué contestar.",
                Mechanics = L("Acertijo: si en tu turno juegas exactamente ese número de cartas, queda Aturdida.", "Si no aciertas, gana 2 de Fuerza.", "Con la mitad de vida: El Último Enigma (gana 3 de Fuerza)."), StartStatuses = S((StatusKind.Riddle, 3)), Moves = L("lion_paw", "wing_beat", "age_old_stare", "last_enigma") },
            new EnemyProfile { Ai = "corazon", Tier = EnemyTier.Normal, SoloPool = true, MinFloor = DeepFloor, MaxFloor = NoLastFloor, Identity = "Bajo las Tablas",
                Title = "Late al ritmo de tus cartas. Cada cuatro, lo oyes tan fuerte que duele.",
                Mechanics = L("Latido: baja 1 con cada carta que juegues. Al llegar a 0 te golpea (tu escudo lo para) y vuelve a 4."), StartStatuses = S((StatusKind.Beat, FairRules.Beat)), Moves = L("thump", "quicken", "tachycardia") },
            new EnemyProfile { Ai = "eco", Tier = EnemyTier.Normal, SoloPool = true, MinFloor = DeepFloor, MaxFloor = NoLastFloor, Identity = "Te Conoce",
                Title = "Aprende de cómo le pegas y te lo devuelve: la mitad de tu golpe más fuerte, hasta un máximo.",
                Mechanics = L("Devolver el Golpe pega la mitad del golpe más fuerte que le hayas dado en el combate, hasta un máximo."), Moves = L("give_back", "blot", "ink_arms") },
        };

        private static readonly EncounterGroup[] FairGroups = {
            new EncounterGroup { Key = "jardin", Name = "Jardín Hambriento", Members = L("planta", "sapo"), HpFactor = .66, MinFloor = 1, MaxFloor = 2, Synergy = "Mientras la Planta está Cerrada, el Sapo aprovecha. Cuando se abre, tienes que elegir a cuál pegar." },
            new EncounterGroup { Key = "timba", Name = "Timba Clandestina", Members = L("tragaperras", "sota"), HpFactor = .52, MinFloor = 2, MaxFloor = 4, Synergy = "La Tragaperras quiere cartas iguales seguidas. La Sota, que las alternes. No puedes contentar a las dos." },
            new EncounterGroup { Key = "naufragio", Name = "Orilla del Naufragio", Members = L("cangrejo", "rape"), HpFactor = .7, MinFloor = 2, MaxFloor = 3, Synergy = "Romper el Caparazón cuesta golpes, y apagar la Linterna también." },
            new EncounterGroup { Key = "juicio", Name = "Juicio Sumarísimo", Members = L("guillotina", "caja"), HpFactor = .54, MinFloor = 3, MaxFloor = 4, Synergy = "La Guillotina te pide escudo y la Caja no te dice si lo vas a necesitar." },
            new EncounterGroup { Key = "tinta_y_sangre", Name = "Tinta y Sangre", Members = L("corazon", "eco"), HpFactor = .75, MinFloor = DeepFloor, MaxFloor = NoLastFloor, Synergy = "Muchas cartas despiertan al Corazón; un golpe enorme, al Eco." },
        };
    }

    /// <summary>Numbers of the fair.</summary>
    public static class FairRules
    {
        /// <summary>Cards in a row of one kind for the first prize, and the gold of each one; cards between two beats and what a beat does; the most El Eco gives back.</summary>
        public const int Prize = 3, PrizeGold = 12, Beat = 4, BeatDamage = 3, EchoMost = 24;
        /// <summary>The riddles go from two cards to five.</summary>
        public const int RiddleLeast = 2, Riddles = 4;
    }
}
