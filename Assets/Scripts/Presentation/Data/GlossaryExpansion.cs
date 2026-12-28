using System;
using System.Text.RegularExpressions;
using LastWish.Domain;

namespace LastWish.Presentation
{
    /// <summary>
    /// Glossary entries of the floor-1, floor-2 and floor-3 expansions (Data/glossary.json is exported from the Python game and
    /// is not edited). The new enemy statuses only get status data (shown by the status panels of an enemy); "Aturdido",
    /// "Esbirro" and the hero debuffs of floors 2 and 3 ("Sangrado", "Necrosis", "Agotamiento", "Congelación") are real
    /// glossary terms, highlighted in texts.
    /// </summary>
    public static class GlossaryExpansion
    {
        private sealed class StatusEntry
        {
            public StatusKind Kind; public string Icon, Short, Rule; public bool Debuff;
        }

        private static readonly StatusEntry[] Statuses = {
            new StatusEntry { Kind = StatusKind.Thorns, Icon = "damage", Short = "te hace {n} por carta que lo dañe",
                Rule = "Cada carta tuya que le haga daño te inflige tantos puntos de daño como acumulaciones (una vez por carta). No es un ataque: tus reliquias de defensa no lo cambian." },
            new StatusEntry { Kind = StatusKind.Shell, Icon = "tower", Short = "conserva hasta {n} de escudo",
                Rule = "Al empezar su turno conserva hasta tantas acumulaciones de escudo en lugar de perderlo." },
            new StatusEntry { Kind = StatusKind.Carrion, Icon = "fury", Short = "+{n} de Fuerza si muere otro enemigo",
                Rule = "Cada vez que muere otro enemigo que no sea un esbirro gana tantas acumulaciones de Fuerza y se cura el triple." },
            new StatusEntry { Kind = StatusKind.Swallowed, Icon = "cards", Short = "{n} cartas tuyas tragadas",
                Rule = "Cartas que se ha tragado de tu mazo. Vuelven a tu descarte cuando muere." },
            new StatusEntry { Kind = StatusKind.Focus, Icon = "hourglass", Short = "quítale {n} de vida para aturdirlo",
                Rule = "Prepara un golpe. Si pierde tantos PV como acumulaciones antes de actuar, queda Aturdido y pierde su turno." },
            new StatusEntry { Kind = StatusKind.Parry, Icon = "endure", Short = "desvía {n} golpes",
                Rule = "Anula por completo el próximo golpe que recibe (una acumulación por golpe). Si fue durante una de tus cartas, al terminarla te devuelve su Réplica." },
            new StatusEntry { Kind = StatusKind.Vigil, Icon = "combo", Short = "tras {n} cartas en un turno, +1 de Fuerza por carta",
                Rule = "A partir de tu carta número acumulaciones + 1 de cada turno, cada carta que juegues le da 1 de Fuerza." },
        };

        private static readonly StatusEntry[] Floor2Statuses = {
            new StatusEntry { Kind = StatusKind.Ward, Icon = "defend", Short = "cada golpe le hace {n} menos",
                Rule = "Cada golpe que recibe hace tantos puntos de daño menos como acumulaciones. Se pierde al empezar su siguiente turno." },
            new StatusEntry { Kind = StatusKind.Ritual, Icon = "ritual", Short = "+{n} de Fuerza al terminar su turno",
                Rule = "Al terminar cada uno de sus turnos gana tanta Fuerza como acumulaciones (no el turno en que lo consigue)." },
            new StatusEntry { Kind = StatusKind.Grudge, Icon = "lethal", Short = "te hace {n} al morir",
                Rule = "Cuando muere te inflige tantos puntos de daño como acumulaciones. Tu escudo lo absorbe. No es un ataque." },
            new StatusEntry { Kind = StatusKind.Regen, Icon = "heal", Short = "se cura {n} al terminar su turno",
                Rule = "Al terminar su turno se cura tantos PV como acumulaciones, salvo si tiene Fuego o Veneno." },
            new StatusEntry { Kind = StatusKind.Heads, Icon = "attack_3", Short = "muerde {n} veces",
                Rule = "Mordisco Múltiple golpea una vez por cabeza. Un solo golpe que le quite 20 o más de vida le corta una (mínimo 2)." },
            new StatusEntry { Kind = StatusKind.Reflect, Icon = "void", Short = "devuelve {n} golpes grandes",
                Rule = "Cada golpe que le quite 15 o más de vida gasta 1 acumulación y te devuelve la mitad de esa vida al terminar tu carta. Tu escudo lo absorbe." },
            new StatusEntry { Kind = StatusKind.Thirst, Icon = "strength", Short = "+{n} de Fuerza si pierdes vida",
                Rule = "La primera vez de cada turno que pierdes vida (por cualquier causa) gana tanta Fuerza como acumulaciones." },
            new StatusEntry { Kind = StatusKind.Bleed, Icon = "fury", Debuff = true, Short = "pierdes 1 de vida por carta",
                Rule = "Mientras lo tengas, pierdes 1 de vida por cada carta que juegues (ignora el escudo). Baja 1 al final de tu turno." },
            new StatusEntry { Kind = StatusKind.Necrosis, Icon = "unplayable", Debuff = true, Short = "no puedes curarte",
                Rule = "Mientras la tengas, tus curaciones no hacen nada. Baja 1 al final de tu turno." },
        };

        private static readonly StatusEntry[] Floor3Statuses = {
            new StatusEntry { Kind = StatusKind.Banner, Icon = "helmet", Short = "sus aliados hacen +{n} por golpe",
                Rule = "Mientras viva, cada golpe de sus aliados hace tantos puntos de daño más como acumulaciones (Inspiración). Mátalo y se acaba." },
            new StatusEntry { Kind = StatusKind.Inspired, Icon = "status_buff", Short = "+{n} de daño por golpe",
                Rule = "Cada uno de sus golpes hace tantos puntos de daño más como acumulaciones. Se lo da el Pendón de un aliado mientras ese aliado viva." },
            new StatusEntry { Kind = StatusKind.Rage, Icon = "fury", Short = "+{n} de Fuerza por golpe que lo hiera",
                Rule = "Cada golpe que le quite vida le da tanta Fuerza como acumulaciones. Pierde esa Fuerza al terminar su siguiente acción. Pégale pocas veces y fuerte." },
            new StatusEntry { Kind = StatusKind.Undying, Icon = "ethereal", Short = "no baja de 1 de vida",
                Rule = "No puede bajar de 1 de vida mientras viva su Filacteria. Rómpela primero." },
            new StatusEntry { Kind = StatusKind.Spring, Icon = "gear", Short = "Campanada golpea {n} veces",
                Rule = "Campanada golpea una vez por acumulación y después le deja 1. Cada Autómata suyo que actúa le da 1 más." },
            new StatusEntry { Kind = StatusKind.Exhaustion, Icon = "mana", Debuff = true, Short = "1 de maná menos al empezar el turno",
                Rule = "Mientras lo tengas, empiezas cada turno con 1 de maná menos. Baja 1 al final de tu turno." },
            new StatusEntry { Kind = StatusKind.Frostbite, Icon = "frozen", Debuff = true, Short = "pierdes 1 de vida por carta en la mano",
                Rule = "Mientras la tengas, al terminar tu turno pierdes 1 de vida por cada carta que te quede en la mano (ignora el escudo). Baja 1 al final de tu turno." },
        };

        private static readonly StatusEntry[] Floor4Statuses = {
            new StatusEntry { Kind = StatusKind.Weapon, Icon = "attack_3", Short = "su arma aguanta {n} golpes más",
                Rule = "El arma que está forjando. Cada golpe tuyo que le dé, aunque lo pare su escudo, le quita 1. Si llega a 0 antes de que ataque, peleará con los puños." },
            new StatusEntry { Kind = StatusKind.Cinder, Icon = "ritual", Short = "renacerá {n} veces",
                Rule = "Cuando su vida llega a 0 renace con el 40 % y gasta 1. En lugar de lo que iba a hacer, se levanta de sus cenizas y gana Fuerza." },
            new StatusEntry { Kind = StatusKind.Crust, Icon = "earth", Short = "+{n} de escudo si repites una carta",
                Rule = "Cada vez que juegas una carta que ya habías jugado este turno, gana tanto escudo como acumulaciones. Varía tus cartas." },
            new StatusEntry { Kind = StatusKind.Molten, Icon = "magma", Short = "te deja {n} Ascuas por carta que lo dañe",
                Rule = "Cada carta tuya que le haga daño te deja tantas Ascuas como acumulaciones (una vez por carta). Pégale con pocas cartas." },
            new StatusEntry { Kind = StatusKind.Pressure, Icon = "steam", Short = "Llamarada golpea {n} veces",
                Rule = "Llamarada golpea una vez por acumulación y después le deja 1. Cada carta tuya que le quite vida le baja 1." },
            new StatusEntry { Kind = StatusKind.Embers, Icon = "fire", Debuff = true, Short = "{n} de daño al terminar tu turno",
                Rule = "Al terminar tu turno te hacen tantos puntos de daño como acumulaciones (tu escudo lo para) y se quedan en la mitad." },
        };

        /// <summary>The variety enemies (EnemyCatalog.Variety).</summary>
        private static readonly StatusEntry[] VarietyStatuses = {
            new StatusEntry { Kind = StatusKind.Wick, Icon = "heat", Short = "se quema y gana {n} de Fuerza cada turno",
                Rule = "Al terminar su turno pierde un 8 % de su vida máxima y gana tanta Fuerza como acumulaciones. Puede consumirse solo." },
            new StatusEntry { Kind = StatusKind.Loot, Icon = "coin", Short = "te ha quitado {n} de oro",
                Rule = "Oro tuyo. Si la matas lo recuperas; si se escapa, lo pierdes." },
            new StatusEntry { Kind = StatusKind.Voodoo, Icon = "shared_pain", Short = "copia el {n} % del escudo que ganes",
                Rule = "Cada vez que una carta te da escudo, él gana ese tanto por ciento." },
            new StatusEntry { Kind = StatusKind.Avalanche, Icon = "frozen", Short = "su lanzamiento se dobla {n} veces",
                Rule = "Lanzar la Bola hace el doble de daño por cada acumulación. Si en un turno le quitas un cuarto de su vida o más, las pierde todas." },
            new StatusEntry { Kind = StatusKind.BanAttacks, Icon = "seal", Short = "+{n} de Fuerza por cada Ataque que juegues",
                Rule = "Ha prohibido tus Ataques: cada uno que juegues le da tanta Fuerza como acumulaciones. La gasta en su próxima acción." },
            new StatusEntry { Kind = StatusKind.BanSkills, Icon = "seal", Short = "+{n} de Fuerza por cada Habilidad que juegues",
                Rule = "Ha prohibido tus Habilidades: cada una que juegues le da tanta Fuerza como acumulaciones. La gasta en su próxima acción." },
            new StatusEntry { Kind = StatusKind.Tempered, Icon = "tower", Short = "pierde como mucho el {n} % de su vida por turno",
                Rule = "Por fuerte que le pegues, en un turno no puede perder más que ese tanto por ciento de su vida máxima." },
            new StatusEntry { Kind = StatusKind.Static, Icon = "reaction", Debuff = true, Short = "{n} de daño por cada maná que te sobre",
                Rule = "Al terminar tu turno te hace tantos puntos de daño como acumulaciones por cada maná que no hayas gastado (tu escudo lo para). Después se va." },
        };

        /// <summary>The horde (EnemyCatalog.Horde).</summary>
        private static readonly StatusEntry[] HordeStatuses = {
            new StatusEntry { Kind = StatusKind.Crows, Icon = "beast", Short = "un picotazo por cada uno: {n}",
                Rule = "Picotazos golpea una vez por cada acumulación. Cada carta de Ataque que le haga daño espanta a uno." },
            new StatusEntry { Kind = StatusKind.Faces, Icon = "tower", Short = "golpea y se cubre {n} veces",
                Rule = "Hace cada cosa una vez por cara. Pierde una por cada tercio de vida que le quites, y ya no la recupera." },
            new StatusEntry { Kind = StatusKind.Lives, Icon = "heal", Short = "un golpe le quita como mucho 1/{n} de su vida",
                Rule = "Por fuerte que sea, un golpe le quita como mucho una de sus 7 vidas: una séptima parte de su vida máxima. El Veneno y el Fuego no cuentan como golpes." },
            new StatusEntry { Kind = StatusKind.Sap, Icon = "clover", Short = "se cura {n} con cada Habilidad que juegues",
                Rule = "Cada vez que juegas una Habilidad recupera tanta vida como acumulaciones." },
            new StatusEntry { Kind = StatusKind.Lantern, Icon = "dawn", Short = "{n} golpes para apagarla",
                Rule = "Cada golpe que lo toque le quita 1. Si le queda alguna cuando actúa, el turno siguiente tienes 1 de maná menos. Después la vuelve a encender." },
            new StatusEntry { Kind = StatusKind.Spite, Icon = "fury", Short = "+{n} de Fuerza si no la golpeas",
                Rule = "Si en tu turno ningún golpe la toca, gana tanta Fuerza como acumulaciones." },
            new StatusEntry { Kind = StatusKind.Scales, Icon = "helmet", Short = "los golpes le hacen la mitad ({n} por romper)",
                Rule = "Mientras le quede alguna, los golpes le hacen la mitad de daño. Cada golpe que la toque rompe una." },
            new StatusEntry { Kind = StatusKind.Flight, Icon = "air", Short = "los golpes le hacen la mitad ({n} para tirarlo)",
                Rule = "Mientras le quede algo, los golpes le hacen la mitad de daño. Cada golpe que lo toque le quita 1; al quedarse sin nada cae Aturdido y pierde su turno." },
            new StatusEntry { Kind = StatusKind.Sand, Icon = "hourglass", Short = "{n} cartas para darse la vuelta",
                Rule = "Baja 1 con cada carta que juegues. Al llegar a 0 gana Fuerza, se cura y vuelve a empezar." },
            new StatusEntry { Kind = StatusKind.Inertia, Icon = "combo", Short = "+{n} de daño en cada golpe",
                Rule = "Se suma a cada uno de sus golpes. Crece cuando un ataque suyo te quita vida; si paras uno entero, la pierde toda." },
            new StatusEntry { Kind = StatusKind.Drift, Icon = "frozen", Short = "{n} de nieve para su Ventisca",
                Rule = "Ventisca Eterna suma a su golpe por cada acumulación y las gasta. Cada carta que juegues derrite 1." },
            new StatusEntry { Kind = StatusKind.Buried, Icon = "mud", Short = "no le llega ningún golpe",
                Rule = "Está bajo el suelo: tus golpes no le hacen nada. En su próximo turno sale. El Veneno y el Fuego sí le hacen daño." },
            new StatusEntry { Kind = StatusKind.Countdown, Icon = "calendar", Short = "faltan {n} turnos",
                Rule = "Baja 1 cada vez que actúa, y con 1 da su golpe más fuerte. Si en un turno le quitas un 15 % de su vida máxima o más, sube 1 (una vez por turno)." },
            new StatusEntry { Kind = StatusKind.Boil, Icon = "steam", Short = "{n} de calor para su Aliento",
                Rule = "Gana 1 por cada golpe que lo toque. Aliento de Horno suma a su golpe por cada acumulación y lo gasta." },
            new StatusEntry { Kind = StatusKind.Mimicry, Icon = "wild", Short = "copia tus Ataques",
                Rule = "Copiar el Paso golpea una vez por cada Ataque que hayas jugado ese turno, como mucho 6." },
            new StatusEntry { Kind = StatusKind.Swarm, Icon = "sandstorm", Short = "un golpe por cada 1/{n} de vida que le quede",
                Rule = "Sus ataques dan tantos golpes como partes de su vida le queden." },
            new StatusEntry { Kind = StatusKind.Gel, Icon = "hoard", Short = "se queda tu primera carta de cada turno",
                Rule = "La primera carta que juegas cada turno se le queda dentro. Las recuperas en tu descarte cuando hace la digestión o cuando muere." },
            new StatusEntry { Kind = StatusKind.Tax, Icon = "debt", Short = "{n} de oro por cada carta que juegues",
                Rule = "Cada carta que juegues te quita ese oro. Lo que no puedas pagar es daño (tu escudo lo para). Si lo matas, recuperas lo pagado." },
            new StatusEntry { Kind = StatusKind.Reaping, Icon = "lethal", Short = "triple daño si te queda un {n} % de vida",
                Rule = "Si te queda ese tanto por ciento de tu vida máxima o menos, sus golpes hacen el triple." },
            new StatusEntry { Kind = StatusKind.Hollow, Icon = "void", Short = "+{n} de Fuerza por cada estado que se coma",
                Rule = "Al actuar se quita todos sus perjuicios y elementos, y gana tanta Fuerza como acumulaciones por cada uno distinto." },
            // the travelling fair
            new StatusEntry { Kind = StatusKind.Shut, Icon = "helmet", Short = "los golpes le hacen la mitad",
                Rule = "Está cerrada: los golpes le hacen la mitad de daño, hasta que se abra." },
            new StatusEntry { Kind = StatusKind.Gaping, Icon = "vulnerable", Short = "los golpes le hacen el doble",
                Rule = "Tiene las fauces abiertas: los golpes le hacen el doble de daño. Cuando muerda, se cerrará." },
            new StatusEntry { Kind = StatusKind.Reels, Icon = "coin_flip", Short = "faltan {n} cartas seguidas del mismo tipo",
                Rule = "Cartas seguidas del mismo tipo (Ataque, Habilidad o Poder) que te faltan en este turno para el premio: oro para ti, y ella pierde el turno. Cada premio pide una más." },
            new StatusEntry { Kind = StatusKind.Husk, Icon = "block", Short = "conserva su escudo; si se lo rompes, Aturdido",
                Rule = "No pierde el escudo entre turnos. Si un golpe se lo quita todo, queda Aturdido y pierde su turno." },
            new StatusEntry { Kind = StatusKind.OnGuard, Icon = "duel", Short = "los golpes le hacen la mitad",
                Rule = "Los golpes le hacen la mitad de daño. Se pone En Guardia después de cada carta de Ataque tuya y deja de estarlo cuando juegas otra cosa." },
            new StatusEntry { Kind = StatusKind.Secret, Icon = "unknown", Short = "no se ve lo que va a hacer",
                Rule = "Esconde su intención. El primer golpe que la toque en tu turno te deja verla." },
            new StatusEntry { Kind = StatusKind.Beat, Icon = "heal", Short = "en {n} cartas te golpea",
                Rule = "Baja 1 con cada carta que juegues. Al llegar a 0 te golpea (tu escudo lo para) y vuelve a 4." },
            new StatusEntry { Kind = StatusKind.Riddle, Icon = "rule", Short = "juega exactamente {n} cartas este turno",
                Rule = "Si terminas tu turno habiendo jugado exactamente ese número de cartas, queda Aturdida. Si no, gana 2 de Fuerza y pregunta otra cosa." },
        };

        /// <summary>What only the crowd has (Domain EnemyCatalog.Crowd).</summary>
        private static readonly StatusEntry[] CrowdStatuses = {
            new StatusEntry { Kind = StatusKind.Quirk, Icon = "rule", Short = "+{n} de Fuerza si juegas un número par de cartas",
                Rule = "Si terminas tu turno habiendo jugado un número par de cartas (ninguna también cuenta), gana tanta Fuerza como acumulaciones." },
            new StatusEntry { Kind = StatusKind.Gluttony, Icon = "heal", Short = "se cura {n} con cada carta sin coste",
                Rule = "Cada carta que juegues sin pagar maná lo cura tanto como acumulaciones." },
            new StatusEntry { Kind = StatusKind.Envy, Icon = "block", Short = "+{n} de escudo por carta de 2 de maná o más",
                Rule = "Cada carta que te cueste 2 de maná o más le da tanto escudo como acumulaciones." },
            new StatusEntry { Kind = StatusKind.Thick, Icon = "tower", Short = "los golpes de {n} o menos le hacen 1",
                Rule = "Los golpes que hacen tanto daño como acumulaciones o menos solo le hacen 1. Uno fuerte vale más que muchos flojos." },
            new StatusEntry { Kind = StatusKind.Martyr, Icon = "banner", Short = "al morir da {n} de Fuerza a los demás",
                Rule = "Cuando muere, los enemigos que queden a su lado ganan tanta Fuerza como acumulaciones." },
            new StatusEntry { Kind = StatusKind.Slippery, Icon = "air", Short = "esquiva tu próximo golpe",
                Rule = "El primer golpe de cada turno no le hace nada. Empieza por uno pequeño." },
            new StatusEntry { Kind = StatusKind.Slumber, Icon = "asleep", Short = "duerme {n} turnos más, o hasta que lo golpees",
                Rule = "Está dormido: no hace nada, pero cada turno se cura un poco y gana Fuerza. Un golpe lo despierta en el acto." },
            new StatusEntry { Kind = StatusKind.Splinters, Icon = "damage", Short = "te hace {n} si le rompes el escudo",
                Rule = "Si un golpe le quita todo el escudo, te hace tanto daño como acumulaciones (tu escudo lo para)." },
            new StatusEntry { Kind = StatusKind.Prying, Icon = "cards", Short = "+{n} de escudo por carta que te guardes",
                Rule = "Al empezar su turno gana tanto escudo como acumulaciones por cada carta que te quede en la mano." },
            new StatusEntry { Kind = StatusKind.Cracked, Icon = "vulnerable", Short = "cada golpe le hace {n} más",
                Rule = "Está lleno de grietas: cada golpe tuyo le hace tanto daño de más como acumulaciones." },
        };

        /// <summary>What the cards of Domain UniqueContent leave on an enemy (Duelo, Runa, Cometa, Encadenado: shown as marks) and
        /// on the hero.</summary>
        private static readonly StatusEntry[] UniqueStatuses = {
            new StatusEntry { Kind = StatusKind.Duel, Icon = "duel", Debuff = true, Short = "solo él y tú se pueden golpear",
                Rule = "Hasta tu próximo turno, solo este enemigo puede golpearte y tus golpes solo le hacen daño a él." },
            new StatusEntry { Kind = StatusKind.Rune, Icon = "rune", Debuff = true, Short = "antes de atacar recibe {n}",
                Rule = "La próxima vez que ataque, antes del primer golpe recibe tantos puntos de daño como acumulaciones. Después la runa desaparece." },
            new StatusEntry { Kind = StatusKind.Comet, Icon = "comet", Debuff = true, Short = "le cae un cometa en {n} turnos",
                Rule = "Un cometa viene hacia él: cae al empezar tu turno, dentro de tantos turnos como marca." },
            new StatusEntry { Kind = StatusKind.Linked, Icon = "chain", Debuff = true, Short = "comparte la mitad de lo que recibe",
                Rule = "Este turno, la mitad del daño y de los elementos que reciba también los recibe el otro enemigo encadenado." },
            new StatusEntry { Kind = StatusKind.Debt, Icon = "debt", Debuff = true, Short = "si no matas a nadie, pierdes {n} de vida",
                Rule = "Si al terminar este turno no ha muerto ningún enemigo, al empezar el siguiente pierdes tanta vida como acumulaciones (te deja al menos en 1)." },
            new StatusEntry { Kind = StatusKind.Hidden, Icon = "ethereal", Short = "nadie te ataca este turno",
                Rule = "Te haces la muerta: los enemigos no pueden golpearte este turno. En el siguiente no podrás jugar Ataques." },
            new StatusEntry { Kind = StatusKind.Still, Icon = "unplayable", Debuff = true, Short = "no puedes jugar Ataques",
                Rule = "Sigues en el suelo: este turno no puedes jugar Ataques." },
            new StatusEntry { Kind = StatusKind.Truce, Icon = "truce", Short = "nadie puede golpear",
                Rule = "Hasta tu próximo turno nadie puede hacer daño con golpes: ni tú ni los enemigos." },
            new StatusEntry { Kind = StatusKind.Standard, Icon = "banner", Short = "aguanta {n} de daño por ti",
                Rule = "Tu estandarte: los enemigos lo golpean a él. Aguanta tanto daño como acumulaciones y, mientras siga en pie, tienes más Fuerza." },
        };

        /// <summary>What the cards of Domain ComboContent leave on the hero.</summary>
        private static readonly StatusEntry[] ComboStatuses = {
            new StatusEntry { Kind = StatusKind.Dawn, Icon = "dawn", Short = "ganas el combate en {n} turnos",
                Rule = "Baja 1 al empezar cada uno de tus turnos. Cuando llega a 0, ganas el combate." },
            new StatusEntry { Kind = StatusKind.Conjunction, Icon = "conjunction", Short = "{n} de 6 reacciones distintas",
                Rule = "Reacciones distintas que has provocado en este combate. Con las 6 (Vapor, Magma, Incendio, Barro, Congelar y Tormenta de Arena) lo ganas." },
            new StatusEntry { Kind = StatusKind.Clinging, Icon = "cling", Short = "no bajas de 1 de vida",
                Rule = "Hasta tu próximo turno, nada te quita el último punto de vida." },
            new StatusEntry { Kind = StatusKind.SharedPain, Icon = "shared_pain", Short = "si pierdes vida, todos pierden más",
                Rule = "Hasta tu próximo turno, cada vez que pierdas vida todos los enemigos pierden esa vida multiplicada por este número." },
            new StatusEntry { Kind = StatusKind.Heat, Icon = "heat", Short = "tu Huevo de Dragón: {n} de Fuego",
                Rule = "El calor de tu Huevo de Dragón: sube con el Fuego que apliques mientras esté en tu mano. Con 6 nace (4 si está mejorado)." },
            new StatusEntry { Kind = StatusKind.Encore, Icon = "coin_flip", Short = "tu siguiente carta, {n} veces más",
                Rule = "La siguiente carta que juegues este turno se lanza tantas veces más como acumulaciones." },
            new StatusEntry { Kind = StatusKind.ClosedHand, Icon = "fist", Short = "no descartas tu mano",
                Rule = "Al terminar este turno conservas toda tu mano." },
        };

        /// <summary>What the cards of Domain StrategyContent leave on the hero (the tooltip of each one adds its details: <see cref="Tooltip.StrategyLines"/>).</summary>
        private static readonly StatusEntry[] StrategyStatuses = {
            new StatusEntry { Kind = StatusKind.Dates, Icon = "calendar", Short = "{n} efectos con fecha",
                Rule = "Una Cita ocurre sola al empezar uno de tus próximos turnos." },
            new StatusEntry { Kind = StatusKind.ManaDebt, Icon = "tab", Debuff = true, Short = "empiezas el próximo turno con {n} de maná menos",
                Rule = "Maná que gastaste sin tenerlo. Se descuenta al empezar tu próximo turno; lo que no puedas pagar lo sigues debiendo." },
            new StatusEntry { Kind = StatusKind.HeldArm, Icon = "held_arm", Short = "tu próximo Ataque se guarda como Carga",
                Rule = "Tu siguiente Ataque de este turno no golpea: el daño que haría se suma a tu Carga." },
            new StatusEntry { Kind = StatusKind.Charge, Icon = "charge", Short = "{n} de daño guardado",
                Rule = "Tu Carga: daño guardado para más tarde. Dura todo el combate. Soltar el Golpe suma el doble y la gasta entera; Golpe del Juicio la usa sin gastarla." },
            new StatusEntry { Kind = StatusKind.Soldiers, Icon = "soldier", Short = "{n} pelean por ti",
                Rule = "Al terminar tu turno, cada Soldado hace 2 de daño a un enemigo al azar. Si un golpe atraviesa tu escudo, uno se pone delante, para hasta 5 y cae." },
            new StatusEntry { Kind = StatusKind.Beast, Icon = "beast", Short = "{n} piezas: algo despierta en ti",
                Rule = "Llevas varias Piezas de la Bestia distintas en el mazo. Con 3, tus Ataques golpean una vez más por la mitad de su daño. Con las 5, las piezas cuestan 0 y vuelven a tu mano cada turno." },
            new StatusEntry { Kind = StatusKind.Hoarding, Icon = "hoard", Short = "te llevas toda la recompensa",
                Rule = "Si ganas este combate, te llevas todas las cartas de la recompensa." },
        };

        /// <summary>What the cards of Domain BreakerContent leave on the hero, and the ice an enemy keeps.</summary>
        private static readonly StatusEntry[] BreakerStatuses = {
            new StatusEntry { Kind = StatusKind.Everything, Icon = "multi", Short = "tu próxima carta usa tu Multi en todo",
                Rule = "La próxima carta que juegues usa tu Multi en todo: daño, escudo, cura, Veneno, elementos, Soldados, Carga y oro. Se pierde al terminar el turno." },
            new StatusEntry { Kind = StatusKind.FightLuck, Icon = "clover", Short = "+{n} de Suerte este combate",
                Rule = "Suerte que has ganado en este combate: mejora tus tiradas y, si tus Ataques pueden ser Críticos, su probabilidad." },
            new StatusEntry { Kind = StatusKind.Rigged, Icon = "dice", Short = "tu próxima tirada sale a tu favor",
                Rule = "La próxima moneda, tirada o Crítico que fuera a fallar este turno sale a tu favor." },
            new StatusEntry { Kind = StatusKind.Gamble, Icon = "crit", Short = "tu próximo Ataque mata o no hace nada",
                Rule = "Tu próximo Ataque multiplica su daño si con eso mata a alguien. Si no, no hace nada." },
            new StatusEntry { Kind = StatusKind.Captains, Icon = "captain", Short = "{n} golpean por 20 y traen Soldados",
                Rule = "Al terminar tu turno, cada Capitán hace 20 de daño a un enemigo al azar. Al empezar el siguiente, trae 1 Soldado." },
            new StatusEntry { Kind = StatusKind.Generals, Icon = "general", Short = "duplican tus Soldados cada turno",
                Rule = "Al empezar tu turno, cada General duplica tus Soldados." },
            new StatusEntry { Kind = StatusKind.Burnt, Icon = "pyre", Short = "+{n} Multi al empezar cada turno",
                Rule = "Cartas que se han agotado desde que encendiste la Pira: cada turno empiezas con +1 Multi por cada una." },
            new StatusEntry { Kind = StatusKind.RuleOfTurn, Icon = "rule", Short = "este turno manda una regla nueva",
                Rule = "Reglas Nuevas: una regla distinta cada turno." },
            new StatusEntry { Kind = StatusKind.IceStore, Icon = "ice_store", Debuff = true, Short = "guarda {n}: al descongelarse recibe el doble",
                Rule = "El hielo guarda el daño que le haces mientras está Congelado. Al descongelarse lo recibe otra vez, al doble." },
        };

        /// <summary>What the cards and relics of Domain LegendContent leave on the hero, and the order an enemy has to obey.</summary>
        private static readonly StatusEntry[] LegendStatuses = {
            new StatusEntry { Kind = StatusKind.Form, Icon = "form", Short = "te has transformado",
                Rule = "Llevas 3 reliquias o más de una misma familia: te has convertido en otra cosa." },
            new StatusEntry { Kind = StatusKind.SecondGear, Icon = "second_gear", Short = "tus Ataques se lanzan {n} más",
                Rule = "Este turno, cada Ataque que juegues se lanza una vez más por cada 1." },
            new StatusEntry { Kind = StatusKind.Asleep, Icon = "asleep", Short = "ningún golpe te alcanza",
                Rule = "Hasta tu próximo turno, los golpes de los enemigos no te hacen nada." },
            new StatusEntry { Kind = StatusKind.Libero, Icon = "libero", Short = "robas {n} por golpe bloqueado",
                Rule = "Hasta tu próximo turno, cada golpe que bloquees entero te hace robar 1 carta más al empezarlo." },
            new StatusEntry { Kind = StatusKind.SavedMana, Icon = "mana", Short = "+{n} de maná el próximo turno",
                Rule = "Maná que has guardado: lo tendrás al empezar tu próximo turno, aunque pase de tu máximo." },
            new StatusEntry { Kind = StatusKind.SavedMulti, Icon = "multi", Short = "+{n} Multi el próximo turno",
                Rule = "Energía que has reunido: tu próximo turno empieza con ese Multi de más." },
            new StatusEntry { Kind = StatusKind.SavedCards, Icon = "draw", Short = "robas {n} más el próximo turno",
                Rule = "Cartas de más que robarás al empezar tu próximo turno." },
            new StatusEntry { Kind = StatusKind.Obeying, Icon = "obeying", Debuff = true, Short = "su próxima acción cae sobre los suyos",
                Rule = "Tiene que obedecer: en su próximo turno golpea a los demás enemigos, o a sí mismo si está solo, y no te hace nada." },
        };

        private static Regex WordPattern(string name) =>
            new Regex("(?<![\\wÁÉÍÓÚáéíóúñÑ])(" + Regex.Escape(name) + ")(?![\\wáéíóúñ])", RegexOptions.CultureInvariant);

        private static Term Register(Glossary g, StatusEntry s, string name)
        {
            g.StatusName[s.Kind] = name;
            g.StatusIcon[name] = s.Icon;
            g.StatusIsBuff[name] = !s.Debuff;
            g.StatusShort[name] = s.Short;
            g.StatusText[name] = s.Rule;
            var term = new Term { Name = name, Rule = s.Rule, Icon = s.Icon, Color = g.Keyword, Pattern = WordPattern(name), Lines = Array.Empty<string>() };
            g.StatusTerms[name] = term;
            return term;
        }

        public static void Apply(Glossary g)
        {
            foreach (var s in Statuses) Register(g, s, EnemyCatalog.ExpansionStatusNames[s.Kind]);
            foreach (var s in Floor2Statuses)
            {
                var term = Register(g, s, EnemyCatalog.Floor2StatusNames[s.Kind]);
                if (s.Debuff) g.AllTerms.Add(term);   // hero debuffs: highlighted in intent texts, with their panel
            }
            foreach (var s in Floor3Statuses)
            {
                var term = Register(g, s, EnemyCatalog.Floor3StatusNames[s.Kind]);
                if (s.Debuff) g.AllTerms.Add(term);
            }
            foreach (var s in Floor4Statuses)
            {
                var term = Register(g, s, EnemyCatalog.Floor4StatusNames[s.Kind]);
                if (s.Debuff) g.AllTerms.Add(term);
            }
            foreach (var s in VarietyStatuses)
            {
                var term = Register(g, s, EnemyCatalog.VarietyStatusNames[s.Kind]);
                if (s.Debuff) g.AllTerms.Add(term);
            }
            foreach (var s in HordeStatuses) Register(g, s, EnemyCatalog.HordeStatusNames[s.Kind]);
            foreach (var s in CrowdStatuses) Register(g, s, EnemyCatalog.CrowdStatusNames[s.Kind]);
            foreach (var s in UniqueStatuses) Register(g, s, UniqueContent.StatusNames[s.Kind]);
            foreach (var s in ComboStatuses) Register(g, s, ComboContent.StatusNames[s.Kind]);
            foreach (var s in StrategyStatuses) Register(g, s, StrategyContent.StatusNames[s.Kind]);
            foreach (var s in BreakerStatuses) Register(g, s, BreakerContent.StatusNames[s.Kind]);
            foreach (var s in LegendStatuses) Register(g, s, LegendContent.StatusNames[s.Kind]);
            g.AllTerms.Add(new Term { Name = "Multi", Rule = "Multiplica el daño de tus Ataques. Empieza cada turno en ×1. Solo vale para el primer Ataque que juegues: lo gasta entero y vuelve a ×1, igual que al terminar tu turno. Primero se suma y después se multiplica.", Icon = "multi", Color = g.Keyword, Pattern = WordPattern("Multi"), Lines = Array.Empty<string>() });
            g.AllTerms.Add(new Term { Name = "Crítico", Rule = "Un Ataque que hace el doble de daño. Cada 100 de Suerte es un Crítico seguro, y lo que sobra es la probabilidad de uno más.", Icon = "crit", Color = g.Keyword,
                Pattern = new Regex("(?<![\\wÁÉÍÓÚáéíóúñÑ])(Críticos?)(?![\\wáéíóúñ])", RegexOptions.CultureInvariant), Lines = Array.Empty<string>() });
            var stunned = EnemyCatalog.ExpansionTermNames[0]; var minion = EnemyCatalog.ExpansionTermNames[1];
            g.AllTerms.Add(new Term { Name = stunned, Rule = "Pierde su próximo turno.", Icon = "unplayable", Color = g.Keyword, Pattern = WordPattern(stunned), Lines = Array.Empty<string>() });
            g.AllTerms.Add(new Term { Name = minion, Rule = "Enemigo invocado durante el combate. No da oro. Nunca hay más de 3 enemigos en pantalla.",
                Icon = "ritual", Color = g.Keyword, Pattern = WordPattern(minion), Lines = Array.Empty<string>() });
        }
    }
}
