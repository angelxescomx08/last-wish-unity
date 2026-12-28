using System;
using System.Collections.Generic;
using System.Linq;

namespace LastWish.Domain
{
    /// <summary>
    /// The cards and relics with one-of-a-kind effects (made for the Unity game, user 2026-12-22: "más diferentes de todo").
    /// Each one does something no other piece does: it changes what an enemy is about to do, lands two turns later, spends
    /// all the mana, counts its place in the hand, only works when discarded, charges a price later or reaches the next run.
    /// Their rules live in <see cref="CombatState"/> (CombatState.Unique.cs) and <see cref="RunState"/> (RunState.Unique.cs);
    /// their faces in Resources/Game/Data/unique.json. Like <see cref="SynergyContent"/>, only the menu run offers them.
    /// </summary>
    public static class UniqueContent
    {
        // ------------------------------------------------------------------ ids the rules ask for
        public const string Joker = "m_comodin", Seed = "m_semilla_dormida", Trap = "r_carta_trampa", Charm = "m_talisman_cosido",
            LastRound = "a_ultimo_cartucho", FarewellCard = "m_carta_de_despedida", LearnedPrefix = "t_aprendida_";
        public const string TornMap = "torn_map", EmptyCage = "empty_cage", MonkeyPaw = "monkey_paw", SplitMask = "split_mask", MaskPrefix = "split_mask_";

        // ------------------------------------------------------------------ numbers
        /// <summary>Ojo por Ojo: least and most damage it copies from the enemy's announced attack.</summary>
        public const int EyeMin = 5;
        /// <summary>Armadura Hecha Añicos: block per shard and damage of each shard.</summary>
        public const int ShardBlock = 5, ShardsApart = 100;
        public const int BannerHp = 20, BannerStrength = 2, DebtHp = 8;
        public const int CometTurns = 2, CloakFire = 3, CloakDamage = 9, LonelyChain = 12;
        public const int StealCap = 6, ThirteenCards = 13, SeedWins = 5;
        /// <summary>Ábaco Quemado: mana for the whole fight. Balanza Rota: gold per HP.</summary>
        public const int AbacusMana = 20, GoldPerHp = 5;
        /// <summary>Jaula Vacía: the captive hits for this + <see cref="CageDamagePerFloor"/> per floor.</summary>
        public const int CageDamage = 6, CageDamagePerFloor = 3;

        // ------------------------------------------------------------------ cards
        private static CardCommand Do(CommandKind kind, int amount = 0) => new CardCommand(kind, amount);

        private static CardDefinition Card(string id, string name, int cost, int rarity, string classId, string theme, CardKind kind, string text,
            int damage = 0, int block = 0, int draw = 0, bool plus = false, CardCommand[] turn = null, params CardCommand[] commands) =>
            new CardDefinition(id, plus ? name + "+" : name, cost, damage, block, draw, 0, plus, rarity, classId, theme,
                effects: new[] { new EffectLayer(EffectCondition.Always, damage, block, draw, commands: commands, turnCommands: turn, text: text) }, kind: kind);

        private static CardDefinition Warrior(string id, string name, int cost, int rarity, string theme, CardKind kind, string text, int damage = 0, int block = 0, int draw = 0, params CardCommand[] c) =>
            Card(id, name, cost, rarity, "warrior", theme, kind, text, damage, block, draw, false, null, c);
        private static CardDefinition Mage(string id, string name, int cost, int rarity, string theme, CardKind kind, string text, int damage = 0, int block = 0, int draw = 0, params CardCommand[] c) =>
            Card(id, name, cost, rarity, "mage", theme, kind, text, damage, block, draw, false, null, c);
        private static CardDefinition Rogue(string id, string name, int cost, int rarity, string theme, CardKind kind, string text, int damage = 0, int block = 0, int draw = 0, params CardCommand[] c) =>
            Card(id, name, cost, rarity, "rogue", theme, kind, text, damage, block, draw, false, null, c);
        private static CardDefinition Any(string id, string name, int cost, int rarity, string theme, CardKind kind, string text, int damage = 0, int block = 0, int draw = 0, params CardCommand[] c) =>
            Card(id, name, cost, rarity, "neutral", theme, kind, text, damage, block, draw, false, null, c);

        public static readonly IReadOnlyList<CardDefinition> Cards = Array.AsReadOnly(new[] {
            // La Guerrera: she bets with her own body
            Warrior("wr_provocar", "Provocar", 0, 1, "escudo", CardKind.Skill, "el enemigo deja lo que iba a hacer y te ataca", block: 8, c: Do(CommandKind.Taunt)),
            Warrior("wr_ojo_por_ojo", "Ojo por Ojo", 1, 2, "acero", CardKind.Attack, "inflige el daño que ese enemigo anuncia este turno (mínimo 5)", c: Do(CommandKind.EyeForEye)),
            Warrior("wr_armadura_hecha_anicos", "Armadura Hecha Añicos", 1, 2, "acero", CardKind.Attack, "rompe todo tu escudo: por cada 5, golpea por 7 a un enemigo al azar", block: 5, c: Do(CommandKind.ShatterArmor, 7)),
            Warrior("wr_duelo_a_muerte", "Duelo a Muerte", 2, 3, "escudo", CardKind.Skill, "hasta tu próximo turno, solo ese enemigo y tú se pueden golpear", block: 15, c: Do(CommandKind.Duel)),
            Warrior("wr_deuda_de_sangre", "Deuda de Sangre", 0, 3, "magia", CardKind.Skill, "+2 de maná; si no matas a nadie este turno, luego pierdes 8 de vida", c: new[] { Do(CommandKind.ManaOver, 2), Do(CommandKind.BloodDebt, DebtHp) }),
            Warrior("wr_forjar_en_combate", "Forjar en Combate", 0, 3, "acero", CardKind.Skill, "gasta tu maná: por cada uno, tu mejor Ataque en mano hace 15 más todo el combate", c: Do(CommandKind.Forge, 15)),
            Warrior("wr_verdugo_impaciente", "Verdugo Impaciente", 2, 4, "acero", CardKind.Attack, "y le quita el 10 % de su vida máxima; si no lo mata, ese enemigo actúa al instante y pierde su próximo turno", 26, c: new[] { Do(CommandKind.LifeShare, 10), Do(CommandKind.InstantFoe) }),
            Warrior("wr_leccion_de_dolor", "Lección de Dolor", 1, 4, "epico", CardKind.Power, "tu primer Ataque de cada turno hace al menos el daño del último golpe que te hirió", block: 8, draw: 1, c: Do(CommandKind.PainLesson)),
            Warrior("wr_estandarte_clavado", "Estandarte Clavado", 2, 4, "escudo", CardKind.Skill, "planta un estandarte de 20 de vida: lo atacan a él y te da 2 de Fuerza", c: Do(CommandKind.PlantBanner)),
            Warrior("wr_sin_armadura", "Sin Armadura", 1, 5, "epico", CardKind.Power, "ya no ganas escudo: el doble del que ganarías es daño a todos los enemigos, y te curas la cuarta parte", c: Do(CommandKind.BareArmor)),

            // El Mago: time and space
            Mage("mg_cometa_lejano", "Cometa Lejano", 1, 1, "magia", CardKind.Attack, "dentro de 2 turnos le cae un cometa: 28 de daño", c: Do(CommandKind.Comet, 28)),
            Mage("mg_runa_trampa", "Runa Trampa", 1, 2, "magia", CardKind.Skill, "la próxima vez que ese enemigo ataque, antes recibe 18 de daño", c: Do(CommandKind.RuneTrap, 18)),
            Mage("mg_envolverse_en_llamas", "Envolverse en Llamas", 1, 2, "magia", CardKind.Skill, "ardes: el primero que te golpee recibe 9 de daño; si nadie lo hace, pierdes 3 de vida", block: 8, c: Do(CommandKind.FlameCloak, CloakFire)),
            Mage("mg_cadena_arcana", "Cadena Arcana", 1, 2, "magia", CardKind.Skill, "lo une a otro: este turno comparten la mitad del daño y los elementos (solo: 12 de daño)", c: Do(CommandKind.ArcaneLink, LonelyChain)),
            Mage("mg_bolsillo_dimensional", "Bolsillo Dimensional", 0, 3, "magia", CardKind.Skill, "guarda el resto de tu mano: vuelve entera en tu próximo turno", draw: 1, c: Do(CommandKind.Pocket)),
            Mage("mg_desbordar", "Desbordar", 0, 3, "acero", CardKind.Attack, "gasta tu maná: por cada uno, 7 de daño a todos y 1 de otro elemento", c: Do(CommandKind.Overflow, 7)),
            Card("mg_familiar_de_ceniza", "Familiar de Ceniza", 1, 3, "mage", "magia", CardKind.Power, "al empezar tu turno, tu familiar aplica 2 de tu último elemento a un enemigo al azar",
                turn: new[] { Do(CommandKind.FamiliarAct, 2) }),
            Mage("mg_intercambio_astral", "Intercambio Astral", 1, 4, "magia", CardKind.Skill, "ese enemigo y tú se cambian el porcentaje de vida (no con jefes). Agotar", c: Do(CommandKind.SwapLife)),
            Mage("mg_volver_atras", "Volver Atrás", 1, 5, "epico", CardKind.Skill, "tu vida vuelve a ser la de hace 2 turnos. Agotar", block: 12, draw: 1, c: Do(CommandKind.TurnBack)),
            Mage("mg_libro_de_monstruos", "Libro de Monstruos", 1, 5, "epico", CardKind.Skill, "aprende lo que prepara un enemigo: lo ganas como carta de 0 de maná. Agotar", c: Do(CommandKind.LearnMove)),

            // La Pícara: she steals, bluffs and cheats
            Rogue("r_mano_izquierda", "Mano Izquierda", 1, 1, "acero", CardKind.Attack, "+3 de daño por cada carta a su izquierda en tu mano", 3, c: Do(CommandKind.LeftHand, 3)),
            Rogue(Trap, "Carta Trampa", 0, 1, "acero", CardKind.Attack, "Injugable. Al descartarla con un efecto, 12 de daño a un enemigo al azar", c: Do(CommandKind.TrapCard, 12)),
            Rogue("r_cambiazo", "Cambiazo", 0, 2, "escudo", CardKind.Skill, "cambia tu escudo por el de ese enemigo", c: Do(CommandKind.SwapBlock)),
            Rogue("r_farol", "Farol", 0, 2, "magia", CardKind.Skill, "revela tu próxima carta: si es un Ataque se juega gratis; si no, la descartas", c: Do(CommandKind.Bluff)),
            Rogue("r_manos_largas", "Manos Largas", 1, 3, "magia", CardKind.Skill, "roba hasta 6 de Fuerza a ese enemigo", block: 7, c: Do(CommandKind.StealStrength, StealCap)),
            Rogue("r_hacerse_la_muerta", "Hacerse la Muerta", 1, 3, "escudo", CardKind.Skill, "nadie te ataca este turno; en el siguiente no puedes jugar Ataques", draw: 1, c: Do(CommandKind.PlayDead)),
            Rogue("r_desvalijar", "Desvalijar", 1, 3, "acero", CardKind.Attack, "si lo mata, tu recompensa trae una carta más y mejor rareza", 14, c: Do(CommandKind.Loot)),
            Rogue("r_numero_trece", "Número Trece", 1, 4, "epico", CardKind.Power, "cada 13 cartas que juegues, 32 de daño a todos", c: Do(CommandKind.Thirteen, 32)),
            Rogue("r_huella_fantasma", "Huella Fantasma", 2, 4, "epico", CardKind.Power, "la última carta que juegas cada turno se repite sola al empezar el siguiente", c: Do(CommandKind.GhostStep)),
            Rogue("r_identidad_falsa", "Identidad Falsa", 0, 5, "epico", CardKind.Skill, "cambia el resto de tu mano por cartas mejoradas de otra clase; este turno cuestan 0", c: Do(CommandKind.FalseIdentity)),

            // Neutral: they break the rules
            Any(LastRound, "Último Cartucho", 0, 2, "acero", CardKind.Attack, "solo se puede jugar si es la última carta de tu mano", 18),
            Any(Charm, "Talismán Cosido", 0, 2, "magia", CardKind.Skill, "Injugable. Mientras esté en tu mano, tus Ataques hacen 3 de daño más", c: Do(CommandKind.HandCharm, 3)),
            Any(Seed, "Semilla Dormida", 1, 2, "escudo", CardKind.Skill, "tras ganar 5 combates con ella en tu mazo, florece en una Legendaria", block: 7),
            Any("a_golpe_justo", "Golpe Justo", 1, 3, "acero", CardKind.Attack, "si lo deja en 0 exacto, sin daño de sobra, recuperas todo tu maná", 14, c: Do(CommandKind.ExactKill)),
            Any("m_dado_del_destino", "Dado del Destino", 0, 3, "magia", CardKind.Skill, "tira 1d6: −6 de vida · descarta 1 · 8 de escudo · roba 1 · +1 de maná · los tres últimos", c: Do(CommandKind.DestinyDie)),
            Any("e_tregua", "Tregua", 1, 3, "escudo", CardKind.Skill, "hasta tu próximo turno nadie puede golpear: ni tú ni los enemigos. Agotar", c: Do(CommandKind.Truce)),
            Any(Joker, "Comodín", 0, 3, "magia", CardKind.Skill, "en tu mano es siempre una copia de la última carta que jugaste"),
            Any("m_herencia_maldita", "Herencia Maldita", 0, 4, "magia", CardKind.Skill, "+2 de maná; mete una Herida en tu mazo para el resto de la partida", draw: 1, c: Do(CommandKind.CurseDeck, 2)),
            Any(FarewellCard, "Carta de Despedida", 0, 4, "epico", CardKind.Skill, "si mueres en este combate, tu próxima partida empieza con tu última carta jugada. Agotar", draw: 1, c: Do(CommandKind.Farewell)),
            Any("m_turno_robado", "Turno Robado", 0, 5, "epico", CardKind.Skill, "juegas otro turno al acabar este. Agotar", c: Do(CommandKind.StolenTurn)),
        });

        /// <summary>El Brujo's version of the cards whose number sits in their rule (the generic upgrade would only make them
        /// cheaper, or do nothing for an Injugable one). The new number is in the face's <c>upgraded_texts</c>.</summary>
        private static readonly Dictionary<string, CardDefinition> Plus = new[] {
            Card("wr_ojo_por_ojo", "Ojo por Ojo", 1, 2, "warrior", "acero", CardKind.Attack, "", plus: true, commands: Do(CommandKind.EyeForEye, 6)),
            Card("mg_cometa_lejano", "Cometa Lejano", 1, 1, "mage", "magia", CardKind.Attack, "", plus: true, commands: Do(CommandKind.Comet, 38)),
            Card("mg_runa_trampa", "Runa Trampa", 1, 2, "mage", "magia", CardKind.Skill, "", plus: true, commands: Do(CommandKind.RuneTrap, 25)),
            Card("mg_desbordar", "Desbordar", 0, 3, "mage", "acero", CardKind.Attack, "", plus: true, commands: Do(CommandKind.Overflow, 10)),
            Card("wr_forjar_en_combate", "Forjar en Combate", 0, 3, "warrior", "acero", CardKind.Skill, "", plus: true, commands: Do(CommandKind.Forge, 20)),
            Card(Trap, "Carta Trampa", 0, 1, "rogue", "acero", CardKind.Attack, "", plus: true, commands: Do(CommandKind.TrapCard, 18)),
            Card(Charm, "Talismán Cosido", 0, 2, "neutral", "magia", CardKind.Skill, "", plus: true, commands: Do(CommandKind.HandCharm, 5)),
            Card(Joker, "Comodín", 0, 3, "neutral", "magia", CardKind.Skill, "", plus: true),
        }.ToDictionary(c => c.Id);

        /// <summary>The upgraded card, or null when the generic rule applies.</summary>
        internal static CardDefinition UpgradeOf(CardDefinition card) =>
            card.IsFusion || card.Upgraded || !Plus.TryGetValue(card.Id, out var plus) ? null : plus.WithMarks(card);

        // ------------------------------------------------------------------ relics
        private static RelicDefinition Relic(string id, string name, string description, int rarity, string tag, string classId = "neutral", params string[] cardClasses) =>
            new RelicDefinition(id, name, description, rarity, tag, classId, cardClasses);

        public static readonly IReadOnlyList<RelicDefinition> Relics = Array.AsReadOnly(new[] {
            Relic("r_torn_map", "Mapa Rasgado", "Una vez por piso puedes saltarte una sala del mapa (nunca la del jefe).", 2, TornMap),
            Relic("r_rag_doll", "Muñeco de Trapo", "El primer perjuicio que te ponen cada turno se lo lleva quien te lo puso.", 3, "rag_doll"),
            Relic("r_foreign_deck", "Baraja de Otro", "Al empezar cada combate, la carta de menor rareza de tu mazo se cambia por una Épica o Legendaria al azar de tu clase hasta que acabe.", 3, "foreign_deck"),
            Relic("r_empty_cage", "Jaula Vacía", "El primer enemigo normal que matas en cada piso pelea a tu lado en el siguiente combate.", 3, EmptyCage),
            Relic("r_mad_thermometer", "Termómetro Loco", "Cada turno hay un elemento cargado (Fuego, Agua, Tierra, Aire): tus cartas aplican el triple de él.", 3, "mad_thermometer", "mage"),
            Relic("r_fingerless_glove", "Guante sin Dedos", "La carta más a la izquierda de tu mano cuesta 1 menos y la más a la derecha, 1 más.", 3, "fingerless_glove", "rogue"),
            Relic("r_doomed_mail", "Cota del Condenado", "Si tienes escudo, un golpe fatal te deja en 1 de vida y rompe todo tu escudo.", 4, "doomed_mail", "warrior"),
            Relic("r_upside_candle", "Vela al Revés", "Ya no descartas tu mano al terminar el turno, y cada turno robas 1 carta más.", 4, "upside_candle"),
            Relic("r_burnt_abacus", "Ábaco Quemado", "Empiezas cada combate con 20 de maná, pero ya no se recarga: solo ganas 2 cada turno.", 4, "burnt_abacus"),
            Relic("r_broken_scale", "Balanza Rota", "Si algo te mataría, pagas 5 de oro por cada punto de vida que te falte y te quedas en 1.", 5, "broken_scale"),
            Relic("r_monkey_paw", "Pata de Mono", "Al obtenerla, eliges 1 de 3 reliquias Legendarias y pierdes otra de las tuyas al azar.", 5, MonkeyPaw),
            Relic("r_split_mask", "Máscara Partida", "Al obtenerla, eliges otra clase: sus cartas también te salen en sobres y recompensas.", 5, SplitMask),
            // what the Máscara Partida becomes once a class is chosen (never offered by themselves)
            Relic("r_split_mask_warrior", "Máscara de la Guerrera", "Las cartas de la Guerrera también te salen en sobres y recompensas.", 5, MaskPrefix + "warrior", "neutral", "warrior"),
            Relic("r_split_mask_mage", "Máscara del Mago", "Las cartas del Mago también te salen en sobres y recompensas.", 5, MaskPrefix + "mage", "neutral", "mage"),
            Relic("r_split_mask_rogue", "Máscara de la Pícara", "Las cartas de la Pícara también te salen en sobres y recompensas.", 5, MaskPrefix + "rogue", "neutral", "rogue"),
        });

        private static readonly HashSet<string> CardIds = new HashSet<string>(Cards.Select(c => c.Id));
        private static readonly HashSet<string> RelicIds = new HashSet<string>(Relics.Select(r => r.Id));
        public static bool IsCard(string id) => id != null && CardIds.Contains(id);
        public static bool IsRelic(string id) => id != null && RelicIds.Contains(id);
        /// <summary>The three masks a Máscara Partida can become: no reward, shop or gachapón ever offers them.</summary>
        public static bool IsMaskVariant(string id) => id != null && id.StartsWith("r_" + MaskPrefix, StringComparison.Ordinal);

        // ------------------------------------------------------------------ what the rules ask about a card
        private static readonly HashSet<string> ExhaustIds = new HashSet<string> {
            "mg_intercambio_astral", "mg_volver_atras", "mg_libro_de_monstruos", "e_tregua", FarewellCard, "m_turno_robado" };
        /// <summary>Agotar: the card leaves the fight when played.</summary>
        public static bool Exhausts(string cardId) => cardId != null && ExhaustIds.Contains(cardId);

        /// <summary>Cards La Alquimista cannot melt with another: they change shape, grow, or would repeat every turn inside a
        /// fused power something meant to happen once.</summary>
        private static readonly HashSet<string> Unfusible = new HashSet<string> {
            Joker, Seed, FarewellCard, "m_turno_robado", "m_herencia_maldita", "mg_bolsillo_dimensional", "r_identidad_falsa", "e_tregua", "r_hacerse_la_muerta" };
        public static bool CanFuse(string cardId) => cardId == null || !Unfusible.Contains(cardId) && ComboContent.CanFuse(cardId) && StrategyContent.CanFuse(cardId) && BreakerContent.CanFuse(cardId) && LegendContent.CanFuse(cardId);

        /// <summary>Injugable by itself (a fusion with another card can be played and keeps the effect).</summary>
        public static bool Unplayable(string cardId) => cardId == Trap || cardId == Charm || ComboContent.Unplayable(cardId);

        /// <summary>X cards: they cost all the mana the hero has.</summary>
        public static bool SpendsAllMana(CardDefinition card) => Has(card, CommandKind.Overflow) || Has(card, CommandKind.Forge) || Has(card, CommandKind.Supernova) || Has(card, CommandKind.Equation) || Has(card, CommandKind.Invoke);

        internal static bool Has(CardDefinition card, CommandKind kind) => AmountOf(card, kind) >= 0;

        /// <summary>The amount of the first command of that kind (−1: the card has none).</summary>
        internal static Big AmountOf(CardDefinition card, CommandKind kind)
        {
            if (card?.Effects == null) return -1;
            for (var i = 0; i < card.Effects.Count; i++)
            {
                var commands = card.Effects[i].Commands;
                for (var j = 0; j < commands.Count; j++) if (commands[j].Kind == kind) return commands[j].Amount;
            }
            return -1;
        }

        /// <summary>The sum of that command over a card (a fusion can hold several).</summary>
        internal static Big TotalOf(CardDefinition card, CommandKind kind)
        {
            if (card?.Effects == null) return 0;
            Big total = 0;
            for (var i = 0; i < card.Effects.Count; i++)
            {
                var commands = card.Effects[i].Commands;
                for (var j = 0; j < commands.Count; j++) if (commands[j].Kind == kind) total += commands[j].Amount;
            }
            return total;
        }

        // ------------------------------------------------------------------ statuses of these rules
        /// <summary>Spanish names of the statuses that show these effects (the glossary explains them).</summary>
        public static readonly IReadOnlyDictionary<StatusKind, string> StatusNames = new Dictionary<StatusKind, string> {
            [StatusKind.Duel] = "Duelo", [StatusKind.Rune] = "Runa", [StatusKind.Comet] = "Cometa", [StatusKind.Linked] = "Encadenado",
            [StatusKind.Debt] = "Deuda", [StatusKind.Hidden] = "Oculta", [StatusKind.Still] = "Inmóvil", [StatusKind.Truce] = "Tregua", [StatusKind.Standard] = "Estandarte",
        };
    }
}
