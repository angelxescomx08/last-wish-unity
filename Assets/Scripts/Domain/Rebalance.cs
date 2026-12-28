using System.Collections.Generic;

namespace LastWish.Domain
{
    /// <summary>
    /// The general balance of 2026-12-26 (user: «haz un análisis […] de lo que está fuerte, de lo que está débil […] sí va tocando aplicar nerfeos y tal vez buffos»): what was far above its rarity
    /// for any player got weaker, and what was useless alone and in the deck of its own strategy got stronger. A checkpoint keeps every number of its cards, so a game saved before must take the
    /// new ones, or the card would not do what it says. The second one (2026-12-27) only helps what nobody used: the hand full, the relics on show, the whole arsenal, the lazy meteor, the seizure and the melted shield.
    /// The third (the same day) lifts the roads that won the least of 788 runs: poison, daggers, the hand of the Pícara, false copies, the shield of the Maga and her dates.
    /// The fourth (2026-12-28, user: «los números están muy inflados en general […] el robo y el maná son muy fuertes») is the first that lowers nearly everything.
    /// </summary>
    internal static class Rebalance
    {
        /// <summary>One more each time the numbers of some cards change; their ids go in <see cref="Changed"/>.</summary>
        public const int Current = 4;
        private static readonly HashSet<string> Changed = new HashSet<string> {
            "a_cachorro_de_lobo", "a_embestida", "a_patada", "a_soborno", "a_ultimo_cartucho", "a_vitrina", "e_capa_hierro", "e_fundir_el_escudo", "e_gran_muralla", "e_torre", "ep_bastion", "ep_ejecucion", "ep_mazo_impecable",
            "ep_poder_oculto", "m_barrera_magica", "m_brujula_vieja", "m_dado_del_destino", "m_espejo_de_males", "m_grito_de_guerra", "m_mano_llena", "m_mercenario", "m_semilla_dormida", "m_tabla_de_multiplicar", "m_todo_cuenta",
            "m_turno_robado", "mg_bucle_temporal", "mg_cadena_arcana", "mg_condensar", "mg_convergencia", "mg_corriente", "mg_deja_vu", "mg_embargo", "mg_envolverse_en_llamas", "mg_hacer_anicos", "mg_intercambio_astral", "mg_meteoro_perezoso",
            "mg_ojo_huracan", "mg_ola", "mg_quinto_elemento", "mg_reaccion_en_cadena", "mg_runa_trampa", "mg_supernova", "mg_tinta_de_eco", "mg_tinta_elemental", "mg_volver_atras", "r_amano", "r_astucia",
            "r_cadena_perfecta", "r_coctel", "r_contagio", "r_dama_de_la_suerte", "r_desenvainar", "r_ficha_de_domino", "r_lanzar_la_daga", "r_maestra_de_dagas", "r_plancha_de_imprenta", "r_pulso_venenoso", "r_racha",
            "wr_a_la_carga", "wr_aferrarse_a_la_vida", "wr_armadura_hecha_anicos", "wr_cambiar_de_arma", "wr_ceremonia_de_ascenso", "wr_comer_bien", "wr_contener_el_brazo", "wr_coraza_viva", "wr_deuda_de_sangre",
            "wr_doblar_escudo", "wr_duelo_a_muerte", "wr_embate_firme", "wr_forjar_en_combate", "wr_fortaleza_interior", "wr_golpe_escudo", "wr_hachazo_temerario", "wr_herida_abierta", "wr_hoja_sedienta",
            "wr_leccion_de_dolor", "wr_mangual", "wr_muro_acero", "wr_pacto_hierro", "wr_palanca", "wr_represalia", "wr_resorte", "wr_rompemontanas", "wr_romper_el_limite", "wr_sacrificio", "wr_sin_armadura",
            "wr_tajo_brutal", "wr_todo_el_arsenal", "wr_todos_a_una", "wr_transfusion", "wr_ultimo_asalto", "wr_verdugo_impaciente",
            // the third one: the roads that fell behind in the 788 runs played by hand and by the bots on 2026-12-27
            "m_veneno", "ep_tormenta_veneno", "r_hoja_envenenada", "wr_rugido", "wr_puno_hierro", "wr_sangre_hirviente", "mg_piel_granito", "e_muro_de_mana", "ep_escudo_arcano", "r_veneno_dulce", "r_nido_de_viboras", "r_hilo_de_marioneta", "r_fabrica_de_copias", "wr_colera_creciente", "mg_reloj_parado", "m_memorizar", "a_muerte_subita", "e_puno_cerrado", "r_reventar_la_ampolla", "r_plaga_eterna", "wr_contrapeso", "r_gemelas_sospechosas", "mg_escudo_de_manana", "mg_el_dia_senalado", "mg_cometa_lejano",
            // the fourth (2026-12-28): one card drawn and one mana won, two once upgraded; better numbers or a lower cost, never both; La Guerrera heals less and the heaviest blows weigh less
            "a_arremetida", "a_corte_rapido", "a_decima_campanada", "a_furia", "a_gira_gira", "a_golpe_justo", "a_golpe_pesado", "a_golpe_total", "a_gran_golpe", "a_instinto", "a_perder_la_cabeza", "a_tajo",
            "a_torre_de_cartas", "e_baluarte", "e_corazon_de_la_bestia", "e_escudo_reactivo", "e_esperar_al_alba", "e_fortaleza", "e_retribucion", "ep_descarga", "ep_golpe_mortal", "ep_lluvia_de_golpes", "m_absorcion", "m_biblioteca_infinita",
            "m_buenas_noticias", "m_carrerilla", "m_carta_de_despedida", "m_cien_poemas", "m_conjuro", "m_contrato_de_estrellas", "m_en_un_descanso", "m_haiku", "m_herencia_maldita", "m_nudo_en_el_panuelo", "m_ojo_de_la_bestia", "m_requiem",
            "m_vision", "m_vision_del_caos", "mg_aliento_de_dragon", "mg_archimago", "mg_avivar", "mg_bancarrota", "mg_brisa", "mg_carta_al_futuro", "mg_cataclismo_perfecto", "mg_catalizador", "mg_ciclon", "mg_combustion",
            "mg_corazon_igneo", "mg_dardo_certero", "mg_diluvio", "mg_familiar_de_ceniza", "mg_fiado", "mg_mil_anos_de_siesta", "mg_movimiento_perpetuo", "mg_numeros_locos", "mg_numeros_rojos", "mg_pedir_la_luna", "mg_pozo_sin_fondo", "mg_remolino",
            "mg_terremoto", "mg_tres_dos_uno", "mg_varita_de_feria", "mg_ventisca_eterna", "r_abanico_de_cuchillas", "r_afilar", "r_asesina", "r_baraja_de_cuchillos", "r_barrido_de_cartas", "r_compas", "r_cuchillada_errante", "r_el_plan",
            "r_estilo_propio", "r_estocada_oportuna", "r_invertir_en_una_misma", "r_lluvia_de_dagas", "r_lluvia_de_monedas", "r_marcar_objetivo", "r_mil_cortes", "r_numero_trece", "r_rafaga_de_cortes", "r_rapina", "r_rebuscar", "r_reflejos",
            "r_sombra_larga", "r_tajo_veloz", "r_tirar_los_dados", "r_tormenta_de_acero", "r_toxina_madura", "r_ultimo_acto", "wr_aguantar_la_respiracion", "wr_al_borde_del_abismo", "wr_banquete", "wr_berserker", "wr_cabezazo", "wr_catapulta",
            "wr_corte_sangriento", "wr_despertar_del_coloso", "wr_dolor_compartido", "wr_dolor_util", "wr_escudo_sangre", "wr_estandarte_clavado", "wr_furia_desatada", "wr_golpe_imprudente", "wr_golpe_vampirico", "wr_grito_batalla", "wr_hacha_de_verdugo", "wr_herida_que_no_cierra",
            "wr_ira_carmesi", "wr_juramento_de_sangre", "wr_latido_del_titan", "wr_martillo_sismico", "wr_muralla_de_espejos", "wr_muro_de_hierro", "wr_orgullo_de_cicatrices", "wr_piel_acero", "wr_pisoton", "wr_regeneracion", "wr_respiro", "wr_sangria",
            "wr_sed_batalla", "wr_segunda_piel", "wr_segundo_plato", "wr_torbellino_acero", "wr_tragarse_el_dolor", "wr_vendaje", "wr_voluntad_hierro", "wr_voluntarios" };
        public static bool Touched(string id) => id != null && Changed.Contains(id);

        /// <summary>The card of a checkpoint made under an older balance, with the numbers it has now. Its chroma, its growth and being upgraded stay.</summary>
        internal static CardDefinition Renew(CardDefinition saved, int balance)
        {
            if (balance >= Current || saved.IsFusion || !Touched(saved.Id)) return saved;
            var plain = RunContent.CardById(saved.Id);
            if (plain == null) return saved;
            var now = saved.Upgraded && !plain.Upgraded ? plain.Upgrade() : plain;
            return (saved.Id == ComboContent.Thirsty ? now.WithExtraDamage((Big)ComboContent.ThirstOf(now) * saved.Growth) : now).WithMarks(saved);   // what a Hoja Sedienta killed stays in it
        }
    }
}
