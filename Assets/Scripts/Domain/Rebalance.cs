using System.Collections.Generic;

namespace LastWish.Domain
{
    /// <summary>
    /// The general balance of 2026-12-26 (user: «haz un análisis […] de lo que está fuerte, de lo que está débil […] sí va tocando aplicar nerfeos y tal vez buffos»): what was far above its rarity
    /// for any player got weaker, and what was useless alone and in the deck of its own strategy got stronger. A checkpoint keeps every number of its cards, so a game saved before must take the
    /// new ones, or the card would not do what it says. The second one (2026-12-27) only helps what nobody used: the hand full, the relics on show, the whole arsenal, the lazy meteor, the seizure and the melted shield.
    /// The third (the same day) lifts the roads that won the least of 788 runs: poison, daggers, the hand of the Pícara, false copies, the shield of the Maga and her dates.
    /// </summary>
    internal static class Rebalance
    {
        /// <summary>One more each time the numbers of some cards change; their ids go in <see cref="Changed"/>.</summary>
        public const int Current = 3;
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
            "m_veneno", "ep_tormenta_veneno", "r_hoja_envenenada", "wr_rugido", "wr_puno_hierro", "wr_sangre_hirviente", "mg_piel_granito", "e_muro_de_mana", "ep_escudo_arcano", "r_veneno_dulce", "r_nido_de_viboras", "r_hilo_de_marioneta", "r_fabrica_de_copias", "wr_colera_creciente", "mg_reloj_parado", "m_memorizar", "a_muerte_subita", "e_puno_cerrado", "r_reventar_la_ampolla", "r_plaga_eterna", "wr_contrapeso", "r_gemelas_sospechosas", "mg_escudo_de_manana", "mg_el_dia_senalado", "mg_cometa_lejano" };
        public static bool Touched(string id) => id != null && Changed.Contains(id);

        /// <summary>The card of a checkpoint made under an older balance, with the numbers it has now. Its chroma, its growth and being upgraded stay.</summary>
        internal static CardDefinition Renew(CardDefinition saved, int balance)
        {
            if (balance >= Current || saved.IsFusion || !Touched(saved.Id)) return saved;
            var plain = RunContent.CardById(saved.Id);
            return plain == null ? saved : (saved.Upgraded && !plain.Upgraded ? plain.Upgrade() : plain).WithMarks(saved);
        }
    }
}
