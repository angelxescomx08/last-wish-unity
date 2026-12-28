using System.Collections.Generic;
using System.Linq;
using LastWish.Domain;

namespace LastWish.Tests
{
    /// <summary>
    /// What the balance changed after the port, as the Python game has it, so the parity fixtures keep checking every other
    /// rule: the heroes' mana (2, 4 and 3 there; 3 for everybody here since 2026-12-23), Sed de Batalla, which healed all
    /// the damage it did (half of it here), and the cards and relics that got stronger on 2026-12-24.
    /// </summary>
    internal static class PythonOriginal
    {
        public static HeroDefinition Hero(HeroKind kind) =>
            HeroDefinition.OriginalFor(kind).WithBonuses(0, kind == HeroKind.Warrior ? -1 : kind == HeroKind.Mage ? 1 : 0, 0);

        /// <summary>Cards with other numbers since 2026-12-24 (the rarer ones were too weak): the fixtures of the original prove nothing
        /// about them. What they do now is checked in <c>StrongerCardsTests</c>.</summary>
        private static readonly HashSet<string> Cards = new HashSet<string> {
            "a_arremetida", "a_embestida", "a_furia", "a_golpe_pesado", "a_golpe_total", "a_gran_golpe",
            "e_baluarte", "e_capa_hierro", "e_fortaleza", "e_gran_muralla", "e_torre", "ep_bastion",
            "ep_descarga", "ep_ejecucion", "ep_escudo_arcano", "ep_escudo_impenet", "ep_golpe_mortal", "ep_lluvia_de_golpes",
            "ep_mazo_impecable", "ep_tormenta", "ep_tormenta_veneno", "m_barrera_magica", "m_conjuro", "m_rayo",
            "mg_archimago", "mg_avalancha", "mg_avivar", "mg_catalizador", "mg_combustion", "mg_convergencia",
            "mg_corazon_igneo", "mg_diluvio", "mg_ojo_huracan", "mg_terremoto", "r_abanico_de_cuchillas", "r_asesina", "r_astucia", "r_cadena_perfecta",
            "r_capa_de_sombras", "r_corte_afortunado", "r_dagas_ocultas", "r_danza_de_sombras", "r_estilo_propio", "r_estocada_oportuna",
            "r_hoja_unica", "r_maestra_de_dagas", "r_mil_cortes", "r_preparacion", "r_rafaga_de_cortes", "r_rapina", "r_rebuscar",
            "r_ritmo_letal", "r_sombra_gemela", "r_tormenta_de_acero", "wr_berserker", "wr_doblar_escudo", "wr_furia_desatada",
            "wr_martillo_sismico", "wr_muralla_infranqueable", "wr_pacto_hierro", "wr_piel_acero", "wr_represalia", "wr_segunda_piel",
            // 2026-12-26, the general balance (docs/port-status.md)
            "a_patada", "ep_poder_oculto", "m_grito_de_guerra", "mg_corriente", "mg_ola", "r_lanzar_la_daga", "wr_coraza_viva", "wr_embate_firme",
            "wr_fortaleza_interior", "wr_golpe_escudo", "wr_hachazo_temerario", "wr_herida_abierta", "wr_muro_acero", "wr_sacrificio",
            "wr_tajo_brutal",
            "r_tirar_los_dados", "r_vaciar_bolsillos", "wr_torbellino_acero", "wr_transfusion", "wr_voluntad_hierro",
            // 2026-12-27, the roads that fell behind
            "m_veneno", "r_hoja_envenenada", "wr_rugido", "wr_puno_hierro", "wr_sangre_hirviente", "mg_piel_granito", "e_muro_de_mana",
            // 2026-12-28, less draw, less mana, less healing and smaller numbers
            "m_vision", "m_absorcion", "wr_grito_batalla", "mg_remolino", "a_corte_rapido", "a_tajo", "e_escudo_reactivo", "r_tajo_veloz", "wr_vendaje", "wr_respiro", "wr_ira_carmesi", "wr_golpe_vampirico", "wr_regeneracion",
            "wr_corte_sangriento", "wr_escudo_sangre" };
        public static bool Reborn(string id) => Cards.Contains(id);

        /// <summary>The same for the relics that act in a fight (<c>StrongerRelicsTests</c>).</summary>
        private static readonly HashSet<string> Relics = new HashSet<string> {
            "fire", "r_anchor", "r_antidote", "r_arcane_battery", "r_archmage_cloak", "r_balance_bracelet",
            "r_bandage", "r_banner", "r_berserker_helm", "r_blank_grimoire", "r_blood_cup", "r_blood_gem",
            "r_blood_rune", "r_blood_skin", "r_boots", "r_bracer", "r_brazier", "r_breach_spear",
            "r_broken_chain", "r_brooch", "r_capuche", "r_cauldron", "r_chess_piece", "r_clock",
            "r_coin", "r_crimson_chalice", "r_cursed_contract", "r_d20", "r_dandelion", "r_empty_bowl",
            "r_fang", "r_fang_necklace", "r_field_bandage", "r_folding_knife", "r_fox_tail", "r_frost_amulet",
            "r_frost_crystal", "r_griffin_feather", "r_harlequin_mask", "r_hook", "r_hourglass", "r_iron_fang",
            "r_knife", "r_last_breath", "r_lava_stone", "r_legion_banner", "r_lesser_fount", "r_magic_deck",
            "r_mana_vial", "r_marble_bag", "r_martyr_shield", "r_mist_flask", "r_molten_iron", "r_monk_wraps",
            "r_notched_axe", "r_oil_lamp", "r_old_scroll", "r_panacea", "r_pendulum", "r_phoenix_feather",
            "r_pocket", "r_pocket_sharpener", "r_pointy_hat", "r_poisoned_scarf", "r_pouch", "r_prism",
            "r_prismatic_lens", "r_pumice", "r_racing_heart", "r_rag_sack", "r_ragged_cape", "r_ribbon",
            "r_ring_of_four", "r_sandbag", "r_scar", "r_scarf", "r_scorpion_venom", "r_seashell",
            "r_shackle", "r_sheath", "r_spiked_gauntlet", "r_split", "r_spyglass", "r_stairway",
            "r_stolen_watch", "r_storm_orb", "r_thief_glove", "r_thief_king_crown", "r_thorn_crown", "r_thread",
            "r_tidy_pile", "r_tinder", "r_titan", "r_touchstone", "r_twin_daggers", "r_unique_piece",
            "r_vial", "r_volcano_ember", "r_votive_candle", "r_war_drum", "r_war_horn", "r_water_clock",
            "r_stone_heart", "r_whetstone", "r_white_flag", "r_willow_wand", "r_witch_broom", "r_wristguard" };
        public static bool RebornRelic(string id) => Relics.Contains(id);

        public static CardDefinition Card(CardDefinition card) =>
            card.Id != "wr_sed_batalla" ? card
            : new CardDefinition(card.Id, card.Name, card.Cost, 10, 0, 0, 0, false, card.Rarity, card.ClassId, card.Theme,
                effects: new[] { new EffectLayer(EffectCondition.Always, 10, commands: new[] { new CardCommand(CommandKind.Lifesteal, 1) }) }, kind: card.Kind);
    }
}
