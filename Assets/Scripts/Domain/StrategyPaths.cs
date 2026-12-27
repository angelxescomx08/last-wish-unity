using System;
using System.Collections.Generic;
using System.Linq;

namespace LastWish.Domain
{
    /// <summary>
    /// The roads a run can be led down (user, 2026-12-27: «que hubiera una manera […] de facilitar ir por una estrategia […] solo encaminar, para que puedan buscar específicamente algo»):
    /// the strategies of the cards that none of the lots had named, and the ones of the relics, for the packs of a strategy and the themed pulls of the machine. A card or relic can be of several.
    /// The words the player reads are in <see cref="StrategyContent.StrategyNames"/> (cards and relics) and <see cref="RelicOnly"/>.
    /// </summary>
    public static class StrategyPaths
    {
        /// <summary>Cards by hand, over what <see cref="StrategyContent.StrategiesOf"/> reads in their commands.</summary>
        internal static readonly IReadOnlyDictionary<string, string[]> Cards = new Dictionary<string, string[]> {
            ["fuerza"] = new[] { "m_igualar", "m_unidad_dobladora", "wr_puno_hierro", "wr_rugido", "wr_sangria", "wr_sangre_hirviente", "wr_contrapeso", "wr_orgullo_de_cicatrices", "wr_palanca", "wr_colera_creciente", "wr_muro_de_hierro",
                "a_gran_golpe", "wr_estandarte_clavado", "wr_romper_el_limite", "wr_berserker", "wr_rompemontanas", "wr_las_ocho_puertas", "wr_golpe_doble", "wr_mil_punos", "a_tres_sables", "a_gira_gira", "wr_latido_del_titan" },
            ["escudo"] = new[] { "e_parada", "e_guardia_solida", "e_escudo_solido", "e_fortaleza", "e_libero", "e_retribucion", "e_quemar_las_naves", "e_fundir_el_escudo", "e_todo_sirve", "m_todo_cuenta", "e_muro_de_mana", "mg_piel_granito", "mg_escudo_de_manana",
                "ep_escudo_arcano", "e_capa_hierro", "r_contraataque", "r_cambiazo", "r_hilo_de_marioneta", "r_capa_de_sombras", "r_muro_de_humo", "wr_empellon", "wr_fortaleza_interior", "wr_armadura_hecha_anicos", "wr_contrapeso", "wr_golpe_escudo", "wr_coraza_viva", "wr_transfusion",
                "wr_piedra_sobre_piedra", "wr_piel_acero", "wr_muralla_de_espejos", "wr_doblar_escudo", "wr_muralla_infranqueable", "wr_sin_armadura", "wr_muro_de_hierro", "e_gran_muralla", "e_torre", "ep_bastion", "wr_muro_de_escudos", "wr_formacion_tortuga" },
            ["cura"] = new[] { "wr_vendaje", "wr_sed_batalla", "wr_respiro", "wr_fortaleza_interior", "wr_transfusion", "wr_regeneracion", "wr_segundo_plato", "ep_ejecucion", "wr_golpe_vampirico", "m_rosquilla", "m_haiku", "a_colmillo_de_la_bestia", "e_corazon_de_la_bestia", "m_todo_cuenta" },
            ["remate"] = new[] { "a_se_busca", "a_golpe_justo", "m_voluntad_del_rey", "ep_golpe_mortal", "a_jaque_mate", "m_requiem", "a_decima_campanada", "a_cachorro_de_lobo", "mg_cataclismo_perfecto", "mg_bancarrota", "r_golpe_de_gracia", "r_asesina", "r_desvalijar", "r_carterista",
                "r_robo_del_siglo", "r_todo_o_nada", "r_ultimo_acto", "wr_verdugo_impaciente", "ep_ejecucion", "wr_al_borde_del_abismo", "wr_deuda_de_sangre", "wr_segundo_plato", "wr_guadana", "wr_la_ultima_reina", "wr_hoja_sedienta" },
            ["mano"] = new[] { "a_ultimo_cartucho", "a_muerte_subita", "a_perder_la_cabeza", "m_mano_llena", "m_talisman_cosido", "e_puno_cerrado", "m_comodin", "m_memorizar", "m_nudo_en_el_panuelo", "m_atajo", "mg_bolsillo_dimensional", "mg_ley_del_ciclo", "mg_caja_paradoja",
                "r_mano_izquierda", "r_cartas_voladoras", "r_rotacion", "r_golpe_desesperado" },
            ["rafaga"] = new[] { "a_tirachinas", "m_carrerilla", "a_decima_campanada", "m_cien_poemas", "m_una_sola_silaba", "m_mano_llena", "a_remate_rapido", "e_recepcion", "m_memorizar", "mg_deja_vu", "mg_magia_salvaje", "mg_movimiento_perpetuo", "r_numero_trece", "r_pulso_venenoso",
                "r_nido_de_viboras", "r_mas_rapida_que_la_vista", "r_manos_de_seda", "r_ritmo_letal", "wr_motor_de_sangre", "wr_mil_punos", "wr_colera_creciente" },
            ["acaparador"] = new[] { "m_vision_del_caos", "m_cien_poemas", "m_brujula_vieja", "m_corazonada" },
            ["males"] = new[] { "a_saque_flotante", "m_espejo_de_males", "m_tabla_de_multiplicar", "m_vender_un_monorrail", "a_jaque_mate", "r_patada_baja", "r_coctel", "r_marcar_objetivo", "wr_anda_la_osa" },
            ["cero"] = new[] { "r_manos_de_seda", "r_mas_rapida_que_la_vista", "r_preparacion", "r_ritmo_letal", "r_identidad_falsa", "m_atajo", "m_memorizar", "a_tirachinas" },
            ["azar"] = new[] { "r_ruleta_del_verdugo", "r_fortuna_audaz", "r_tirar_hasta_ganar", "m_fruta_maldita", "m_reglas_nuevas", "m_buenas_noticias", "mg_caos_total", "mg_varita_de_feria", "mg_numeros_locos", "mg_polimorfia" },
            ["engano"] = new[] { "e_tregua", "m_orden_absoluta", "m_voluntad_del_rey", "m_turno_robado", "mg_runa_trampa", "mg_envolverse_en_llamas", "mg_cadena_arcana", "mg_intercambio_astral", "mg_mil_anos_de_siesta", "mg_volver_atras", "mg_libro_de_monstruos",
                "r_senuelo", "r_hacerse_la_muerta", "r_manos_largas", "r_contraataque", "r_cambiazo", "wr_provocar", "wr_duelo_a_muerte", "wr_aferrarse_a_la_vida", "wr_ojo_por_ojo", "wr_estandarte_clavado", "wr_leccion_de_dolor" },
            ["crecer"] = new[] { "a_furia", "a_filo_de_las_profundidades", "wr_hierro_en_bruto", "r_el_plan", "m_primer_deseo", "wr_forjar_en_combate" },
            ["sacrificio"] = new[] { "m_revolver_la_ceniza" },
            ["fury"] = new[] { "wr_morderse_el_labio", "wr_cabezazo", "wr_represalia", "wr_motor_de_sangre", "wr_sangre_llama_a_sangre", "wr_las_ocho_puertas", "wr_romper_el_limite", "wr_al_borde_del_abismo", "a_segunda_marcha" },
        };

        /// <summary>What a relic is good for. The families (<see cref="LegendContent.Families"/>) are roads too, by their own list.</summary>
        private static readonly Dictionary<string, string[]> OfRelics = new Dictionary<string, string[]> {
            ["multi"] = new[] { "metronome", "times_sign", "loudspeaker", "strongbox", "empty_wallet", "rebel_mask", "goat_skull", "song_book", "ankle_weights", "bent_antenna", "great_treasure", "blue_saxophone", "domino_line", "black_belt", "jackpot", "thieves_guild", "snowball_dice", "rock_bottom", "obsidian_dagger" },
            ["fuerza"] = new[] { "scar", "champion_belt", "racing_heart", "blood_skin", "fang_necklace", "torn_banner", "war_drum", "legion_banner", "lead_knuckles", "double_edge", "bottomless_rage", "victory_flag", "rusty_weight", "scoreboard", "bonsai", "hundred_poems", "straw_hat", "halo", "tin_whistle",
                "cat_paw", "plain_can", "magic_mushroom", "titan_blood", "anvil_heart", "gladiator_net", "scar_belt", "black_whetstone", "eight_keys", "even_scale", "panacea", "stone_stomach", "rock_bottom", "shadow_veil" },
            ["escudo"] = new[] { "anchor", "war_bracer", "ragged_cape", "oil_lamp", "sandbag", "chess_piece", "tidy_pile", "spider_thread", "empty_bowl", "balance_bracelet", "worn_roundel", "molten_iron", "iron_fount", "mortar", "wooden_shield", "bender_arm", "phalanx", "martyr_shield", "dented_plate",
                "doomed_mail", "candle_wings", "rubber_duck", "steam_whistle", "vigil_lantern", "student_robe", "wool_scarf", "mirror_shard", "giant_buckle", "anvil_heart", "scab", "last_breath", "evasion_brooch", "rag_shoes", "thread_spool", "broken_chain", "millennium_pod" },
            ["cura"] = new[] { "blood_potion", "dandelion", "phoenix_feather", "iron_fang", "blood_cup", "titan_heart", "blood_gem", "crimson_chalice", "field_bandage", "leech", "iron_fount", "grail", "noodle_bowl", "leftover_sandwich", "pacifier", "rubber_duck", "time_shield", "antidote", "laurel_leaf", "blood_drops", "belt_pouch" },
            ["titan"] = new[] { "iron_heart", "vitality_amulet", "wild_fruit", "veteran_medal", "laurel_leaf", "stone_heart", "giant_size", "spare_heart", "pink_donut", "magic_mushroom", "giant_buckle", "titan_blood", "empty_shelf", "wheelbarrow", "grail", "phoenix_feather", "leftover_sandwich" },
            ["mana"] = new[] { "combat_amulet", "eternal_fount", "broken_clock", "cursed_contract", "mana_vial", "arcane_battery", "empty_bowl", "burnt_abacus", "crystal_funnel", "brimming_cup", "lemon_cell", "firefly_jar", "copper_coil", "mana_tide", "ley_line", "mana_leaf", "dew_vial", "signed_pact", "nine_volts",
                "orange_couch", "popcorn", "master_pick", "dealer_gloves", "counted_sand", "lesser_fount", "dynamo", "grief_seed", "peaked_hat", "tab_book", "blood_quill", "iou" },
            ["suerte"] = new[] { "seven_leaf_clover", "silver_horseshoe", "rabbit_foot", "lucky_sock", "ivory_die", "glass_eye", "cat_eye", "lucky_button", "slot_machine", "jackpot", "rascal_boots", "straw_hat", "golden_egg", "lucky_coin", "bone_die" },
            ["azar"] = new[] { "bone_die", "loaded_coin", "d20", "lucky_coin", "funhouse_mirror", "three_eyed_fish", "foreign_deck", "devil_fruit", "mad_thermometer", "bottled_storm", "crooked_wand", "chaos", "hanging_sword" },
            ["oro"] = new[] { "gold_ring", "thief_mask", "compound_interest", "leaky_purse", "canteen", "miner_pick", "piggy_bank", "grinning_skull", "member_card", "hunting_trophy", "leather_purse", "broken_scale", "money_power", "wanted_poster", "sea_compass", "wheelbarrow", "strongbox", "empty_wallet",
                "golden_egg", "thief_glove", "lockpick", "bill_machine", "slot_machine", "belt_pouch", "market_card", "thieves_guild" },
            ["acaparador"] = new[] { "hundred_poems", "overflowing_ark", "wheelbarrow", "photocopier", "magic_deck", "perpetual_wheel", "tidy_pile", "domino_line", "chaos", "appraiser_lens", "evil_twin" },
            ["chico"] = new[] { "eternal_top", "solitaire_crown", "black_belt", "bonsai", "incinerator", "compost_bin", "empty_shelf", "stone_stomach", "tailor_scissors", "iron_file", "singular_mirror", "singular_locket", "unique_piece" },
            ["sacrificio"] = new[] { "ash_urn", "ember_urn", "paper_phoenix", "compost_bin", "empty_shelf", "stone_stomach", "incinerator" },
            ["crecer"] = new[] { "exercise_book", "pet_book", "living_reliquary", "cuckoo_egg", "hairball", "spare_heart", "touchstone", "old_lamp", "portable_anvil", "smith_hammer", "record_book", "crooked_wand" },
            ["rafaga"] = new[] { "silk_glove", "sandbag", "stairway", "stolen_watch", "mana_vial", "hundred_cups", "popcorn", "noodle_bowl", "prank_manual", "scoreboard", "blue_saxophone", "jarred_void", "dew_vial", "orange_couch", "lobsters", "master_pick", "snowball_dice", "broken_clock", "copy_eye" },
            ["cero"] = new[] { "karuta_box", "marked_pack", "double_bottom", "fastest_hand", "silk_glove", "copy_eye", "stolen_watch", "old_scroll", "fake_bill" },
            ["mano"] = new[] { "eternal_top", "spider_thread", "third_hand", "upside_candle", "glue_pot", "fingerless_glove", "lobsters", "marked_cards" },
            ["robo"] = new[] { "broken_totem", "energy_stone", "silent_boots", "hourglass", "spyglass", "magic_deck", "perpetual_wheel", "upside_candle", "overflowing_ark", "thick_glasses", "grief_seed", "popcorn", "smoke_bomb", "ankle_weights", "dark_stain", "karuta_box", "bookworm_lamp", "eternal_top",
                "soaked_bandage", "blood_pump", "blank_grimoire", "seer_ball", "ink_blot", "mana_leaf", "torn_pocket", "grappling_hook", "marked_pack" },
            ["males"] = new[] { "votive_candle", "shackle", "smelly_song", "folding_knife", "black_silk", "scorpion_venom", "mist_flask", "witch_broom", "cauldron", "rag_doll", "monk_wraps", "panacea" },
            ["engano"] = new[] { "royal_eye", "frost_amulet", "empty_cage", "thorn_crown", "capuche", "holy_mantle", "holy_wafer", "white_flag", "monk_wraps", "rag_doll", "time_shield" },
            ["remate"] = new[] { "grief_seed", "tin_whistle", "hairball", "wanted_poster", "dandelion", "distant_echo", "fang_necklace", "victory_flag", "recruit_boots", "viper_fang", "thief_king_crown", "belt_pouch" },
            ["golpe"] = new[] { "fire_orb", "whetstone", "one_eye", "perfect_sight", "sacred_heart", "glass_heart", "soy_milk", "war_horn", "breach_spear", "volley_net", "bowling_ball", "brimstone", "record_book", "pentagram", "crow_feather", "pendulum", "apprentice_ring", "broken_greatsword", "bottomless_rage" },
            ["revivir"] = new[] { "spectral_shield", "ankh", "nine_lives", "cat_collar", "soul_gem", "broken_scale", "doomed_mail", "counted_sand", "last_breath", "time_shield" },
            ["doradas"] = new[] { "crucible", "diamond_cards", "prism", "d20", "cuckoo_egg", "golden_egg", "bottomless_bag", "living_reliquary" },
            ["reliquias"] = new[] { "great_treasure", "monthly_box", "box_in_box", "double_vision", "hanging_sword", "boss_head", "treasure_map", "stuck_lever", "two_faced_coin", "voucher", "money_back", "string_coin", "broken_crown", "last_certificate", "master_key", "living_reliquary", "antiquary_seal" },
            ["veneno"] = new[] { "poison_vial", "viper_fang", "scorpion_venom", "poisoned_scarf", "thief_king_crown", "pocket_cobra", "toxic_crown", "snake_oil", "rusty_dagger", "hollow_ring", "fox_tail" },
            ["dagas"] = new[] { "dagger_pouch", "sharp_sheath", "twin_daggers", "fox_tail", "pocket_sharpener", "singular_locket", "juggler_sheath", "obsidian_dagger", "steel_rain", "thread_spool" },
            ["combo"] = new[] { "evasion_brooch", "throwing_knife", "duelist_scarf", "crimson_ribbon", "harlequin_mask", "poisoned_scarf", "hollow_ring", "shadow_veil" },
            ["spoil"] = new[] { "rag_sack", "grappling_hook", "torn_pocket", "split_dagger", "marble_bag", "mist_flask", "thief_glove", "rag_shoes", "loaded_sleeve" },
            ["falsificadora"] = new[] { "fake_bill", "pocket_press", "bill_machine", "puppet", "false_teeth", "forbidden_scroll", "copy_eye" },
            ["elementos"] = new[] { "tinder", "seashell", "pumice", "griffin_feather", "willow_wand", "pointy_hat", "lava_stone", "witch_broom", "cauldron", "volcano_ember", "storm_orb", "prismatic_lens", "ring_of_four", "echo_stone", "mad_thermometer", "elemental_atlas", "quintessence", "copper_still", "element_wheel",
                "copper_wand", "bottled_storm", "forked_wand", "seer_ball", "dynamo", "jarred_void", "exponent", "mirror_shard" },
            ["relojeria"] = new[] { "stained_planner", "cuckoo_clock", "second_hand", "handless_clock", "frozen_clock", "star_map" },
            ["invierno"] = new[] { "frost_crystal", "ice_tip", "snowman", "icicle", "snow_globe", "frozen_clock", "frost_amulet" },
            ["fury"] = new[] { "spiked_gauntlet", "torn_banner", "notched_axe", "martyr_shield", "berserker_helm", "blood_rune", "leech", "soaked_bandage", "black_bandage", "oath_dagger", "blood_drops", "blood_pump", "eight_keys", "red_scarf", "goat_skull", "field_bandage", "signed_pact", "dark_stain" },
            ["martirio"] = new[] { "thorn_rosary", "blood_medals", "scab", "black_taper", "cursed_contract", "broken_chain" },
            ["carga"] = new[] { "bandaged_fist", "old_spring", "lead_ballast", "iron_lung", "rock_bottom" },
            ["legion"] = new[] { "recruit_drum", "roll_of_fallen", "marshal_baton", "recruit_boots", "dented_horn", "general_tricorne", "phalanx" },
            // too few to have a machine of their own; the machine leans to them when her deck is of them
            ["grimorio"] = new[] { "bookmark", "double_inkwell", "magic_pencil" }, ["arsenal"] = new[] { "twin_scabbard", "black_whetstone" }, ["endure"] = new[] { "wristguard", "war_drum" }, ["void"] = new[] { "water_clock", "blank_grimoire", "lesser_fount" },
            ["deuda"] = new[] { "tab_book", "blood_quill", "iou" }, ["salvaje"] = new[] { "crooked_wand", "funhouse_mirror" }, ["bestia"] = new[] { "beast_collar" }, ["singular"] = new[] { "singular_mirror", "unique_piece", "singular_locket" },
        };
        /// <summary>The words of the roads that only relics have; the rest are in <see cref="StrategyContent.StrategyNames"/>.</summary>
        public static readonly IReadOnlyDictionary<string, string> RelicOnly = new Dictionary<string, string> {
            ["chico"] = "Mazo pequeño", ["robo"] = "Robar cartas", ["golpe"] = "Ataques", ["revivir"] = "No morir", ["doradas"] = "Cartas doradas", ["reliquias"] = "Más reliquias",
        };
        private const string FamilyMark = "family:";
        /// <summary>A pack or a machine of a road needs this many things to choose from: with fewer it would always bring the same.</summary>
        public const int LeastCards = RunState.PackSize + 2, LeastRelics = 5;

        /// <summary>Every road of the relics: the strategies and the families («family:cat»), with their tags.</summary>
        public static readonly IReadOnlyDictionary<string, IReadOnlyList<string>> Relics = OfRelics.Select(p => (p.Key, (IReadOnlyList<string>)p.Value)).Concat(LegendContent.Families.Select(f => (FamilyMark + f.Id, f.Tags))).ToDictionary(p => p.Item1, p => p.Item2);
        private static readonly Dictionary<string, List<string>> RelicRoads = Relics.SelectMany(p => p.Value.Select(tag => (tag, road: p.Key))).GroupBy(p => p.tag).ToDictionary(g => g.Key, g => g.Select(p => p.road).ToList());
        public static IReadOnlyList<string> RoadsOf(string relicTag) => relicTag != null && RelicRoads.TryGetValue(relicTag, out var roads) ? roads : (IReadOnlyList<string>)Array.Empty<string>();
        public static bool IsFamily(string road) => road != null && road.StartsWith(FamilyMark, StringComparison.Ordinal);
        /// <summary>What the player reads: «Veneno», «Mazo pequeño», «Gato».</summary>
        public static string NameOf(string road)
        {
            if (string.IsNullOrEmpty(road)) return "";
            if (IsFamily(road)) return LegendContent.Families.FirstOrDefault(f => f.Id == road.Substring(FamilyMark.Length))?.Name ?? "";
            return StrategyContent.StrategyNames.TryGetValue(road, out var name) || RelicOnly.TryGetValue(road, out name) ? name : "";
        }
        /// <summary>What a road is about, in one sentence: read before paying for one of its packs or its pulls.</summary>
        public static string HintOf(string road)
        {
            if (IsFamily(road)) { var f = LegendContent.Families.First(x => x.Id == road.Substring(FamilyMark.Length)); return "Con " + RelicFamily.Needs + " reliquias de esta familia te transformas en " + f.Form + "."; }
            return road != null && Hints.TryGetValue(road, out var hint) ? hint : "";
        }
        private static readonly Dictionary<string, string> Hints = new Dictionary<string, string> {
            ["multi"] = "Suben tu Multi, que multiplica el daño de tus Ataques.", ["fuerza"] = "Suben tu Fuerza: cada golpe pega más.", ["escudo"] = "Mucho escudo, y formas de convertirlo en daño.", ["cura"] = "Te curan, y sacan partido de cada cura.",
            ["titan"] = "Suben tu vida máxima y pegan según la que tengas.", ["mana"] = "Más maná, y en qué gastarlo.", ["suerte"] = "Suben tu Suerte y tus golpes Críticos.", ["azar"] = "Dados, monedas y sorpresas: puede salir algo enorme.", ["oro"] = "Ganan oro en los combates, o pegan con él.",
            ["acaparador"] = "Cuantas más cartas lleves en el mazo, mejor.", ["chico"] = "Cuantas menos cartas lleves en el mazo, mejor.", ["sacrificio"] = "Entregan algo a cambio: una carta, tu escudo, una reliquia.", ["crecer"] = "Se hacen más fuertes con el uso, o se convierten en otras.",
            ["rafaga"] = "Premian jugar muchas cartas en el mismo turno.", ["mano"] = "Dependen de tu mano: llena, vacía o la última carta.", ["males"] = "Debilitan y marcan a los enemigos, y se aprovechan de ello.", ["cero"] = "Cartas gratis, y premios por jugarlas.",
            ["engano"] = "Evitan golpes, o hacen que el enemigo se equivoque.", ["remate"] = "Acaban con los enemigos, y cobran por cada uno.", ["veneno"] = "Ponen Veneno y lo multiplican.", ["dagas"] = "Meten Dagas Ocultas en tu pila de robo y las afilan.",
            ["combo"] = "Hacen más si ya jugaste otra carta este turno.", ["spoil"] = "Despojo: hacen más si ya descartaste una carta.", ["falsificadora"] = "Copias falsas de tus cartas, que cuestan 0.", ["elementos"] = "Fuego, Agua, Tierra y Aire: dos distintos reaccionan.",
            ["relojeria"] = "Dejan Citas que se cumplen en turnos futuros.", ["invierno"] = "Congelan a los enemigos y los hacen añicos.", ["fury"] = "Pierdes vida a propósito para pegar mucho más.", ["endure"] = "Aguante: hacen más si tienes escudo.", ["martirio"] = "Se hacen fuertes con las Heridas de tu mazo.",
            ["carga"] = "Juntan Carga y la sueltan en un solo golpe.", ["legion"] = "Reclutan Soldados que pelean y paran golpes por ti.", ["grimorio"] = "Escriben en tu Página en Blanco hasta hacer un hechizo tuyo.", ["arsenal"] = "Equipan Armas, y cada una pega a su manera.",
            ["void"] = "Vacío: hacen más si te dejan sin maná.", ["deuda"] = "Dan maná ahora y lo cobran después.", ["salvaje"] = "Cambian solas: cada vez hacen otra cosa.", ["bestia"] = "Las piezas de la Bestia: júntalas todas.", ["singular"] = "Hacen más si tu mazo no repite cartas.",
            ["robo"] = "Te hacen robar más cartas.", ["golpe"] = "Hacen más fuertes tus Ataques.", ["revivir"] = "Te salvan cuando un golpe te mataría.", ["doradas"] = "Traen cartas doradas, o las hacen mejores.", ["reliquias"] = "Te consiguen más reliquias.",
        };
        /// <summary>The relic whose picture stands for a road (the button of its machine, the seal of its pack).</summary>
        public static string FaceOf(string road) => road != null && Faces.TryGetValue(road, out var tag) ? tag : Relics.TryGetValue(road ?? "", out var tags) ? tags[0] : "";
        private static readonly Dictionary<string, string> Faces = new Dictionary<string, string> {
            ["multi"] = "times_sign", ["fuerza"] = "champion_belt", ["escudo"] = "wooden_shield", ["cura"] = "blood_potion", ["titan"] = "iron_heart", ["mana"] = "mana_vial", ["suerte"] = "seven_leaf_clover", ["azar"] = "d20", ["oro"] = "gold_ring", ["acaparador"] = "magic_deck", ["chico"] = "eternal_top",
            ["sacrificio"] = "ash_urn", ["crecer"] = "exercise_book", ["rafaga"] = "domino_line", ["cero"] = "karuta_box", ["mano"] = "third_hand", ["robo"] = "spyglass", ["males"] = "shackle", ["engano"] = "royal_eye", ["remate"] = "tin_whistle", ["golpe"] = "whetstone", ["revivir"] = "ankh", ["doradas"] = "crucible",
            ["reliquias"] = "great_treasure", ["veneno"] = "poison_vial", ["dagas"] = "twin_daggers", ["combo"] = "harlequin_mask", ["spoil"] = "rag_sack", ["falsificadora"] = "pocket_press", ["elementos"] = "element_wheel", ["relojeria"] = "handless_clock", ["invierno"] = "frost_crystal", ["fury"] = "berserker_helm",
            ["martirio"] = "thorn_rosary", ["carga"] = "bandaged_fist", ["legion"] = "legion_banner", ["grimorio"] = "bookmark", ["arsenal"] = "twin_scabbard", ["endure"] = "wristguard", ["void"] = "water_clock", ["deuda"] = "tab_book", ["salvaje"] = "crooked_wand", ["bestia"] = "beast_collar", ["singular"] = "unique_piece",
            [FamilyMark + "cat"] = "cat_paw", [FamilyMark + "angel"] = "halo", [FamilyMark + "demon"] = "pentagram", [FamilyMark + "book"] = "song_book", [FamilyMark + "ninja"] = "village_band", [FamilyMark + "robot"] = "bent_antenna", [FamilyMark + "pirate"] = "straw_hat", [FamilyMark + "glutton"] = "pink_donut",
        };
    }
}
