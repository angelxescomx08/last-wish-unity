using System;
using System.Collections.Generic;
using System.Linq;

namespace LastWish.Domain
{
    /// <summary>
    /// The cards and relics made to break the game in different ways (user, 2026-12-23: "que se pueda romper el juego de diferentes
    /// maneras, efectos ultra únicos"):
    /// <list type="bullet">
    /// <item>free cards that hit everybody very hard, but only when a condition is met (Último Acto, Al Borde del Abismo…);</item>
    /// <item>chains: a card puts the next one in the draw pile until the last one changes the fight (Primer Deseo, El Plan…);</item>
    /// <item>other ways to win a fight: the five seals in the hand, the six reactions, five turns alive;</item>
    /// <item>effects that multiply (Supernova, Racha, Espiral Arcana, Romper el Límite, Déjà Vu);</item>
    /// <item>and the support that makes them reachable, useful by itself for what already exists.</item>
    /// </list>
    /// Their rules live in <see cref="CombatState"/> (CombatState.Combo.cs) and their faces in Resources/Game/Data/combo.json. Like
    /// <see cref="UniqueContent"/>, only the menu run offers them.
    /// </summary>
    public static class ComboContent
    {
        // ------------------------------------------------------------------ ids the rules ask for
        public const string Edge = "wr_al_borde_del_abismo", Cataclysm = "mg_cataclismo_perfecto", LastAct = "r_ultimo_acto", TenthBell = "a_decima_campanada";
        public const string Egg = "mg_huevo_de_dragon", Thirsty = "wr_hoja_sedienta";
        /// <summary>Cards that only exist inside a fight: the later links of the chains, the dragon and the seals.</summary>
        public const string Seal = "t_sello", Dragon = "t_dragon", Unbreakable = "t_la_inquebrantable", TokenPrefix = "t_";

        // ------------------------------------------------------------------ numbers
        /// <summary>Al Borde del Abismo: life left, in percent. Décima Campanada: its place in the turn.</summary>
        public const int EdgePercent = 30, TenthCard = 10;
        public const int Seals = 5, SealBlock = 8, DawnTurns = 5;
        /// <summary>Gran Conjunción: different reactions that win the fight.</summary>
        public const int ConjunctionNeeds = 5;
        /// <summary>Moneda de Sangre: life per missing mana. Hoja Sedienta: damage per kill, for the rest of the run.</summary>
        public const int BloodPrice = 2, ThirstDamage = 4;
        /// <summary>What a Hoja Sedienta gains with each kill (more once upgraded).</summary>
        public static int ThirstOf(CardDefinition card) { var n = UniqueContent.AmountOf(card, CommandKind.Thirst); return n > 0 ? n.Count() : ThirstDamage; }
        public const int WishDamage = 50, FifthBonus = 5, SharedPain = 2, CoinCasts = 2;
        /// <summary>Arena Contada: turns she cannot die, first turn it charges for them and its price. Embudo de Cristal: extra mana counted.</summary>
        public const int SandTurns = 5, SandDebtTurn = 10, SandDebt = 8, FunnelMana = 4, DealerMana = 3;

        // ------------------------------------------------------------------ cards
        private static CardCommand Do(CommandKind kind, int amount = 0) => new CardCommand(kind, amount);
        private static CardDefinition Card(string classId, string id, string name, int cost, int rarity, string theme, CardKind kind, string text,
            int damage = 0, int block = 0, int draw = 0, bool plus = false, params CardCommand[] c) =>
            new CardDefinition(id, plus ? name + "+" : name, cost, damage, block, draw, 0, plus, rarity, classId, theme,
                effects: new[] { new EffectLayer(EffectCondition.Always, damage, block, draw, commands: c, text: text) }, kind: kind);

        private const string W = "warrior", M = "mage", R = "rogue", N = "neutral";
        private const CardKind Attack = CardKind.Attack, Skill = CardKind.Skill, Power = CardKind.Power;

        public static readonly IReadOnlyList<CardDefinition> Cards = Array.AsReadOnly(new[] {
            // La Guerrera: her life is the fuel
            Card(W, "wr_aferrarse_a_la_vida", "Aferrarse a la Vida", 1, 2, "escudo", Skill, "hasta tu próximo turno no bajas de 1 de vida. Agotar", block: 8, c: Do(CommandKind.Cling)),
            Card(W, "wr_contrapeso", "Contrapeso", 1, 2, "escudo", Skill, "gana 1 de Fuerza por cada 6 de escudo que tengas", c: Do(CommandKind.BlockToStrength, 6)),
            Card(W, "wr_dolor_compartido", "Dolor Compartido", 0, 3, "magia", Skill, "hasta tu próximo turno, cuando pierdas vida, todos los enemigos pierden el doble", c: Do(CommandKind.SharePain, 1)),
            Card(W, "wr_hierro_en_bruto", "Hierro en Bruto", 1, 3, "acero", Attack, "mete Hoja Templada en tu pila de robo. Agotar", 6, c: Do(CommandKind.NextLink, 0)),
            Card(W, Thirsty, "Hoja Sedienta", 1, 3, "acero", Attack, "cada vez que mata, hace 4 de daño más el resto de la partida", 13, c: Do(CommandKind.Thirst)),
            Card(W, Edge, "Al Borde del Abismo", 0, 4, "acero", Attack, "solo con el 30 % de vida o menos: 100 de daño a todos", c: Do(CommandKind.Area, 100)),
            Card(W, "wr_romper_el_limite", "Romper el Límite", 1, 4, "magia", Skill, "pierdes un cuarto de tu vida y duplicas tu Fuerza (al menos +8)", c: Do(CommandKind.DoubleStrength, 8)),
            Card(W, "wr_despertar_del_coloso", "Despertar del Coloso", 7, 4, "acero", Attack, "80 de daño a todos; cuesta 1 menos por cada vez que perdiste vida en este combate", c: new[] { Do(CommandKind.Area, 80), Do(CommandKind.CheaperByPain) }),
            Card(W, "wr_moneda_de_sangre", "Moneda de Sangre", 1, 5, "epico", Power, "si te falta maná, pagas 2 de vida por cada uno", c: Do(CommandKind.BloodCoin)),

            // El Mago: everything he starts keeps growing
            Card(M, "mg_rosa_de_los_vientos", "Rosa de los Vientos", 0, 1, "magia", Skill, "aplica 1 del primer elemento que te falte este turno", draw: 1, c: Do(CommandKind.WindRose, 1)),
            Card(M, "mg_quinto_elemento", "Quinto Elemento", 1, 2, "magia", Skill, "repite en ese enemigo tu última reacción, con 5 más de fuerza", c: Do(CommandKind.FifthElement, FifthBonus)),
            Card(M, "mg_embalse_arcano", "Embalse Arcano", 1, 3, "magia", Power, "el maná que no gastes pasa a tu siguiente turno", c: Do(CommandKind.Reservoir)),
            Card(M, "mg_espiral_arcana", "Espiral Arcana", 0, 3, "acero", Attack, "cada vez que la juegas, dobla su daño y cuesta 1 más este combate", 6, c: Do(CommandKind.Spiral)),
            Card(M, Egg, "Huevo de Dragón", 0, 3, "magia", Skill, "Injugable. Se queda en tu mano y se calienta con el Fuego que apliques: con 6 nace un Dragón", c: Do(CommandKind.EggWarms, 6)),
            Card(M, Cataclysm, "Cataclismo Perfecto", 0, 4, "acero", Attack, "solo si aplicaste los 4 elementos este turno: 200 de daño a todos", c: Do(CommandKind.MageArea, 200)),
            Card(M, "mg_deja_vu", "Déjà Vu", 0, 5, "epico", Skill, "al empezar tu próximo turno se repiten gratis todas las cartas que juegues en este. Agotar", c: Do(CommandKind.DejaVu)),
            Card(M, "mg_supernova", "Supernova", 0, 5, "acero", Attack, "gasta tu maná: 4 de daño a todos, y se dobla por cada uno", c: Do(CommandKind.Supernova, 4)),
            Card(M, "mg_gran_conjuncion", "Gran Conjunción", 2, 5, "epico", Power, "aplica 2 de cada elemento a todos; cuando hayas provocado 5 reacciones distintas en este combate, ganas el combate", c: new[] { Do(CommandKind.Conjunction), Do(CommandKind.Convergence, 2) }),

            // La Pícara: she plays with the odds and with the deck
            Card(R, "r_cortar_la_baraja", "Cortar la Baraja", 0, 2, "magia", Skill, "cambia tu pila de robo por tu descarte", c: Do(CommandKind.CutDeck)),
            Card(R, "r_racha", "Racha", 0, 3, "acero", Attack, "lanza una moneda: si sale cara, vuelve a tu mano con el doble de daño", 2, c: Do(CommandKind.Streak)),
            Card(R, "r_reventar_la_ampolla", "Reventar la Ampolla", 1, 2, "magia", Skill, "aplica 6 de Veneno y le hace tanto daño como Veneno tenga", c: Do(CommandKind.BurstBoil, 6)),
            Card(R, "r_moneda_al_aire", "Moneda al Aire", 0, 3, "magia", Skill, "cara: tu siguiente carta se lanza 2 veces más. Cruz: robas 1 carta", c: Do(CommandKind.CoinToss, CoinCasts)),
            Card(R, "r_mano_de_poker", "Mano de Póker", 1, 3, "acero", Attack, "daño según tu mano: pareja 18, trío 38, full 58, póker 80", c: Do(CommandKind.PokerHand)),
            Card(R, "r_baraja_de_cuchillos", "Baraja de Cuchillos", 1, 3, "magia", Skill, "descarta tu mano y mete 1 Daga Oculta en tu pila de robo por cada carta", draw: 3, c: Do(CommandKind.KnifeDeck)),
            Card(R, LastAct, "Último Acto", 0, 4, "acero", Attack, "solo si tu pila de robo está vacía: 100 de daño a todos", c: Do(CommandKind.Area, 100)),
            Card(R, "r_el_plan", "El Plan", 0, 4, "epico", Skill, "mete La Infiltración en tu pila de robo. Agotar", draw: 2, c: Do(CommandKind.NextLink, 2)),
            Card(R, "r_plaga_eterna", "Plaga Eterna", 2, 5, "epico", Power, "aplica 6 de Veneno a todos; el Veneno de los enemigos ya no baja: se duplica cada turno", c: Do(CommandKind.EternalPlague, 6)),

            // Neutral: wishes, seals and the ways to get there
            Card(N, "m_carrerilla", "Carrerilla", 0, 1, "magia", Skill, "si ya jugaste 3 cartas este turno, roba 1 más", draw: 1, c: Do(CommandKind.Sprint, 3)),
            Card(N, "e_puno_cerrado", "Puño Cerrado", 0, 2, "escudo", Skill, "este turno no descartas tu mano al terminar", block: 6, c: Do(CommandKind.CloseFist)),
            Card(N, "m_atajo", "Atajo", 0, 2, "magia", Skill, "la carta más cara de tu mano cuesta 1 menos el resto del combate", c: Do(CommandKind.Shortcut, 1)),
            Card(N, "m_corazonada", "Corazonada", 0, 3, "magia", Skill, "trae a tu mano la carta de mayor rareza de tu pila de robo", c: Do(CommandKind.Tutor)),
            Card(N, "e_quemar_las_naves", "Quemar las Naves", 0, 3, "escudo", Skill, "agota todo tu descarte: 3 de escudo por cada carta", c: Do(CommandKind.BurnShips, 3)),
            Card(N, "m_mano_llena", "Mano Llena", 1, 3, "magia", Skill, "roba hasta tener 10 cartas en la mano", c: Do(CommandKind.FillHand)),
            Card(N, "m_reflejo_roto", "Reflejo Roto", 0, 4, "magia", Skill, "copia la carta a su derecha; la copia cuesta 0 este turno y se agota al jugarla", c: Do(CommandKind.Mirror)),
            Card(N, TenthBell, "Décima Campanada", 0, 4, "acero", Attack, "solo si es tu décima carta del turno (o más): 250 de daño a todos", c: Do(CommandKind.Area, 250)),
            Card(N, "m_primer_deseo", "Primer Deseo", 0, 4, "epico", Skill, "mete Segundo Deseo en tu pila de robo. Agotar", draw: 1, c: Do(CommandKind.NextLink, 4)),
            Card(N, "e_esperar_al_alba", "Esperar al Alba", 2, 5, "escudo", Skill, "si sigues con vida dentro de 5 turnos, ganas el combate. Agotar", c: Do(CommandKind.AwaitDawn)),
            Card(N, "m_los_cinco_sellos", "Los Cinco Sellos", 2, 5, "epico", Skill, "mete 5 Sellos en tu pila de robo: se quedan en tu mano y, con los 5, ganas el combate. Agotar", c: Do(CommandKind.FiveSeals)),
        });

        /// <summary>The links of the chains, in order: <see cref="CommandKind.NextLink"/> names the next one by its place here.</summary>
        private static readonly CardDefinition[] Links = {
            Card(W, "t_hoja_templada", "Hoja Templada", 1, 4, "acero", Attack, "mete La Inquebrantable en tu pila de robo. Agotar", 10, c: Do(CommandKind.NextLink, 1)),
            Card(W, Unbreakable, "La Inquebrantable", 1, 5, "acero", Attack, "vuelve a tu mano al empezar cada turno", 22),
            Card(R, "t_la_infiltracion", "La Infiltración", 0, 4, "escudo", Skill, "mete El Gran Golpe en tu pila de robo. Agotar", block: 14, c: Do(CommandKind.NextLink, 3)),
            Card(R, "t_el_gran_golpe", "El Gran Golpe", 2, 5, "epico", Power, "el resto del combate, tus cartas cuestan 0", c: Do(CommandKind.AllFree)),
            Card(N, "t_segundo_deseo", "Segundo Deseo", 2, 4, "epico", Skill, "mete Último Deseo en tu pila de robo. Agotar", block: 12, c: Do(CommandKind.NextLink, 5)),
            Card(N, "t_ultimo_deseo", "Último Deseo", 3, 5, "epico", Power, "al final de cada turno, 50 de daño a todos", c: Do(CommandKind.LastWish, WishDamage)),
        };
        private static readonly CardDefinition SealCard = Card(N, Seal, "Sello", 0, 5, "epico", Skill, "Injugable. Al robarlo, 8 de escudo y roba 1. Se queda en tu mano: con 5, ganas el combate");
        private static readonly CardDefinition DragonCard = Card(M, Dragon, "Dragón", 0, 5, "acero", Attack, "40 de daño a todos y 3 de Fuego a cada uno", c: new[] { Do(CommandKind.MageArea, 40), Do(CommandKind.FireAll, 3) });

        /// <summary>The cards that only a fight makes (no reward, pack or shop offers them, and they never reach the deck).</summary>
        public static readonly IReadOnlyList<CardDefinition> Tokens = Array.AsReadOnly(Links.Concat(new[] { SealCard, DragonCard }).ToArray());

        internal static CardDefinition Link(int index, bool upgraded) { var card = Links[index]; return (upgraded ? card.Upgrade() : card).Copy(); }
        internal static CardDefinition NewSeal() => SealCard.Copy();
        internal static CardDefinition Hatch(CardDefinition egg)
        { var dragon = egg.Upgraded ? DragonCard.Upgrade() : DragonCard; return egg.Chroma == ChromaKind.None ? dragon.Copy() : dragon.WithChroma(egg.Chroma); }

        /// <summary>El Brujo's version of the cards whose number sits in their rule.</summary>
        private static readonly Dictionary<string, CardDefinition> Plus = new[] {
            Card(W, Edge, "Al Borde del Abismo", 0, 4, "acero", Attack, "", plus: true, c: Do(CommandKind.Area, 140)),
            Card(M, "mg_rosa_de_los_vientos", "Rosa de los Vientos", 0, 1, "magia", Skill, "", draw: 1, plus: true, c: Do(CommandKind.WindRose, 2)),
            Card(M, Egg, "Huevo de Dragón", 0, 3, "magia", Skill, "", plus: true, c: Do(CommandKind.EggWarms, 4)),
            Card(M, Cataclysm, "Cataclismo Perfecto", 0, 4, "acero", Attack, "", plus: true, c: Do(CommandKind.MageArea, 280)),
            Card(M, "mg_supernova", "Supernova", 0, 5, "acero", Attack, "", plus: true, c: Do(CommandKind.Supernova, 6)),
            Card(R, "r_cortar_la_baraja", "Cortar la Baraja", 0, 2, "magia", Skill, "", block: 5, plus: true, c: Do(CommandKind.CutDeck)),
            Card(R, "r_reventar_la_ampolla", "Reventar la Ampolla", 1, 2, "magia", Skill, "", plus: true, c: Do(CommandKind.BurstBoil, 10)),
            Card(R, "r_mano_de_poker", "Mano de Póker", 1, 3, "acero", Attack, "", plus: true, c: Do(CommandKind.PokerHand, 12)),
            Card(R, "r_moneda_al_aire", "Moneda al Aire", 0, 3, "magia", Skill, "", plus: true, c: Do(CommandKind.CoinToss, CoinCasts + 1)),
            Card(R, LastAct, "Último Acto", 0, 4, "acero", Attack, "", plus: true, c: Do(CommandKind.Area, 140)),
            Card(N, "m_atajo", "Atajo", 0, 2, "magia", Skill, "", plus: true, c: Do(CommandKind.Shortcut, 2)),
            Card(N, "e_quemar_las_naves", "Quemar las Naves", 0, 3, "escudo", Skill, "", plus: true, c: Do(CommandKind.BurnShips, 5)),
            Card(N, TenthBell, "Décima Campanada", 0, 4, "acero", Attack, "", plus: true, c: Do(CommandKind.Area, 350)),
            Card(M, Dragon, "Dragón", 0, 5, "acero", Attack, "", plus: true, c: new[] { Do(CommandKind.MageArea, 55), Do(CommandKind.FireAll, 4) }),
        }.ToDictionary(c => c.Id);

        /// <summary>The upgraded card, or null when the generic rule applies.</summary>
        internal static CardDefinition UpgradeOf(CardDefinition card) =>
            card.IsFusion || card.Upgraded || !Plus.TryGetValue(card.Id, out var plus) ? null : plus.WithMarks(card);

        // ------------------------------------------------------------------ relics
        private static RelicDefinition Relic(string id, string name, string description, int rarity, string tag, string classId = N) =>
            new RelicDefinition(id, name, description, rarity, tag, classId);

        public static readonly IReadOnlyList<RelicDefinition> Relics = Array.AsReadOnly(new[] {
            Relic("r_third_hand", "Tercera Mano", "Al terminar tu turno conservas las 2 cartas más a la derecha de tu mano.", 3, "third_hand"),
            Relic("r_false_key", "Llave Falsa", "Una vez por turno puedes jugar una carta de «solo si…» sin cumplir su condición.", 4, "false_key"),
            Relic("r_old_lamp", "Lámpara Olvidada", "La siguiente carta de una cadena (Deseos, El Plan, Hierro en Bruto) va directa a tu mano y cuesta 0 ese turno.", 4, "old_lamp"),
            Relic("r_paper_phoenix", "Fénix de Papel", "La primera carta que se agota al jugarla cada turno vuelve a tu mano.", 4, "paper_phoenix"),
            Relic("r_early_offering", "Ofrenda Previa", "Al empezar cada combate, 2 Poderes al azar de tu mazo se juegan solos y gratis.", 4, "early_offering"),
            Relic("r_crystal_funnel", "Embudo de Cristal", "Tus cartas de coste X cuentan 4 de maná más del que gastas.", 4, "crystal_funnel"),
            Relic("r_perpetual_wheel", "Rueda Perpetua", "Cada vez que barajas tu descarte en la pila de robo, ganas 2 de maná y robas 2 cartas.", 5, "perpetual_wheel"),
            Relic("r_glass_heart", "Corazón de Cristal", "Tus Ataques hacen el doble de daño, pero los golpes enemigos te quitan el doble de vida.", 5, "glass_heart"),
            Relic("r_counted_sand", "Arena Contada", "En los 5 primeros turnos de cada combate no puedes morir y ganas 1 de maná más. Desde el turno 10 pierdes 8 de vida por turno.", 5, "counted_sand"),
            Relic("r_black_bandage", "Vendaje Negro", "Con la mitad de la vida o menos, tus cartas cuestan 1 menos.", 4, "black_bandage", W),
            Relic("r_scar_belt", "Cinturón de Cicatrices", "Al ganar un combate guardas toda tu Fuerza para el siguiente.", 5, ScarBelt, W),
            Relic("r_elemental_atlas", "Atlas Elemental", "La primera vez que provocas cada tipo de reacción en un combate, ganas 1 de maná y robas 1 carta.", 4, "elemental_atlas", M),
            Relic("r_quintessence", "Quintaesencia", "Al reaccionar, el enemigo conserva el elemento que ya tenía. Tus reacciones son el doble de fuertes.", 5, "quintessence", M),
            Relic("r_loaded_coin", "Moneda Trucada", "La primera moneda que lanzas cada turno siempre sale cara.", 3, "loaded_coin", R),
            Relic("r_dealer_gloves", "Guantes de Crupier", "La primera vez cada turno que tu pila de robo se queda vacía, ganas 3 de maná.", 4, "dealer_gloves", R),
        });
        public const string ScarBelt = "scar_belt";

        private static readonly HashSet<string> CardIds = new HashSet<string>(Cards.Select(c => c.Id));
        private static readonly HashSet<string> TokenIds = new HashSet<string>(Tokens.Select(c => c.Id));
        private static readonly HashSet<string> RelicIds = new HashSet<string>(Relics.Select(r => r.Id));
        public static bool IsCard(string id) => id != null && CardIds.Contains(id);
        public static bool IsToken(string id) => id != null && TokenIds.Contains(id);
        public static bool IsRelic(string id) => id != null && RelicIds.Contains(id);

        // ------------------------------------------------------------------ what the rules ask about a card
        private static readonly HashSet<string> ExhaustIds = new HashSet<string> {
            "wr_aferrarse_a_la_vida", "wr_hierro_en_bruto", "t_hoja_templada", "mg_deja_vu", "r_el_plan", "t_la_infiltracion", "m_primer_deseo", "t_segundo_deseo",
            "e_esperar_al_alba", "m_los_cinco_sellos" };
        /// <summary>Agotar: the card leaves the fight when played.</summary>
        public static bool Exhausts(string cardId) => cardId != null && ExhaustIds.Contains(cardId);

        /// <summary>Cards La Alquimista cannot melt with another: the ones with a condition (a fused power would strike every turn
        /// without it), the chains, the seals, the ones that change during the fight and the ones that must happen only once.</summary>
        private static readonly HashSet<string> Unfusible = new HashSet<string> {
            Edge, Cataclysm, LastAct, TenthBell, "wr_hierro_en_bruto", "r_el_plan", "m_primer_deseo", "m_los_cinco_sellos", Egg, Thirsty, "mg_espiral_arcana", "r_racha",
            "mg_deja_vu", "e_esperar_al_alba", "m_reflejo_roto" };
        public static bool CanFuse(string cardId) => cardId == null || !Unfusible.Contains(cardId) && !TokenIds.Contains(cardId);

        /// <summary>Injugable by itself.</summary>
        public static bool Unplayable(string cardId) => cardId == Egg || cardId == Seal;

        // ------------------------------------------------------------------ statuses of these rules
        public static readonly IReadOnlyDictionary<StatusKind, string> StatusNames = new Dictionary<StatusKind, string> {
            [StatusKind.Dawn] = "Alba", [StatusKind.Conjunction] = "Conjunción", [StatusKind.Clinging] = "Aferrada", [StatusKind.SharedPain] = "Dolor Compartido",
            [StatusKind.Heat] = "Calor", [StatusKind.Encore] = "Bis", [StatusKind.ClosedHand] = "Mano Cerrada",
        };
    }
}
