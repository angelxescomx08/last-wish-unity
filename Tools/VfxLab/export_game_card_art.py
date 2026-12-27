#!/usr/bin/env python3
"""Exports the animated card illustrations to the game (Last Wish, Unity port): the rogue's basic cards (rogue_art.py,
the VFX Lab art) and all her loot cards (rogue_pool_art.py .. rogue_pool_art_6.py), the mage's (mage_art.py) and the
warrior's (warrior_art.py) basic cards, the warrior's and the mage's loot cards (warrior_pool_art.py ..,
mage_pool_art.py ..), the neutral cards (neutral_art.py), the status cards and tokens (status_art.py) the Unity
combo cards (synergy_art.py), the one-of-a-kind cards (unique_art.py .. unique_art_4.py) and the ultra combo, chain and
win-the-fight cards with their tokens (combo_art.py .. combo_art_4.py) and the strategy cards (strategy_art.py ..
strategy_art_5.py), the ones made to break the game (breaker_art.py .. breaker_art_6.py) and the third lot (legend_art.py .. legend_art_4.py, drawn with legend_kit.py).

The game draws cards on its own canvas without HDR or bloom, so each illustration is baked into two sheets:
  Assets/Resources/Game/Cards/Anim/<card id>.png       colour frames, already lit (base + emissive, hot cores to white), x2
  Assets/Resources/Game/Cards/Anim/<card id>_halo.png  soft light around the magic (blurred emissive), native size, drawn
                                                       additively by the game (its stand-in for bloom)
plus Assets/Resources/Game/Cards/Anim/anim.json with the grid, timing, the frame used by static faces and the colours of
the live twinkles. Frames sit in a grid with an edge-extended gutter, so bilinear sampling never bleeds between frames.

Usage:
  python Tools/VfxLab/export_game_card_art.py                  # write into the project
  python Tools/VfxLab/export_game_card_art.py --check          # exit 1 if the files on disk differ from a fresh export
  python Tools/VfxLab/export_game_card_art.py --preview DIR    # also a GIF per card (art window only)
Needs Python 3.10+, numpy and Pillow.
"""
import argparse
import io
import json
import os
import sys

import numpy as np
from PIL import Image, ImageFilter

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)

import breaker_art    # noqa: E402
import breaker_art_2  # noqa: E402
import breaker_art_3  # noqa: E402
import breaker_art_4  # noqa: E402
import breaker_art_5  # noqa: E402
import breaker_art_6  # noqa: E402
import legend_art  # noqa: E402
import legend_art_2  # noqa: E402
import legend_art_3  # noqa: E402
import legend_art_4  # noqa: E402
import combo_art    # noqa: E402
import combo_art_2  # noqa: E402
import combo_art_3  # noqa: E402
import combo_art_4  # noqa: E402
import mage_art     # noqa: E402
import mage_pool_art  # noqa: E402
import mage_pool_art_2  # noqa: E402
import mage_pool_art_3  # noqa: E402
import mage_pool_art_4  # noqa: E402
import neutral_art  # noqa: E402
import rogue_art    # noqa: E402
import rogue_pool_art  # noqa: E402
import rogue_pool_art_2  # noqa: E402
import rogue_pool_art_3  # noqa: E402
import rogue_pool_art_4  # noqa: E402
import rogue_pool_art_5  # noqa: E402
import rogue_pool_art_6  # noqa: E402
import warrior_art  # noqa: E402
import warrior_pool_art  # noqa: E402
import warrior_pool_art_2  # noqa: E402
import warrior_pool_art_3  # noqa: E402
import warrior_pool_art_4  # noqa: E402
import status_art  # noqa: E402
import strategy_art    # noqa: E402
import strategy_art_2  # noqa: E402
import strategy_art_3  # noqa: E402
import strategy_art_4  # noqa: E402
import strategy_art_5  # noqa: E402
import synergy_art  # noqa: E402
import unique_art  # noqa: E402
import unique_art_2  # noqa: E402
import unique_art_3  # noqa: E402
import unique_art_4  # noqa: E402

ROOT = os.path.abspath(os.path.join(HERE, '..', '..'))
FPS = 12
SCALE = 2          # colour frames are stored x2 (176x128), the size of the other card illustrations
PAD = 2            # edge-extended gutter around every frame (texels of the stored sheet)
COLUMNS = 6
EMISSIVE_GAIN = 0.6

# art module, its id -> game card id, the frame shown on static faces (deal flight, pack reveal…), twinkle and mote
# colours of the live particles
CARDS = [
    (rogue_art, 'punalada', 'punalada_base', 0, (150, 240, 255), (90, 200, 255)),
    (rogue_art, 'esquiva', 'esquiva_base', 0, (200, 170, 255), (120, 220, 255)),
    (rogue_art, 'finta', 'finta_base', 0, (150, 240, 255), (190, 140, 255)),
    (mage_art, 'proyectil', 'proyectil_base', 0, (150, 240, 255), (190, 140, 255)),
    (mage_art, 'egida', 'egida_base', 0, (150, 240, 255), (120, 220, 255)),
    (mage_art, 'chispa_ignea', 'chispa_ignea_base', 0, (255, 214, 150), (255, 140, 60)),
    (warrior_art, 'espadazo', 'espadazo_base', 0, (150, 240, 255), (244, 220, 156)),
    (warrior_art, 'bloqueo', 'bloqueo_base', 0, (255, 224, 176), (120, 220, 255)),
    (warrior_art, 'guardia_ferrea', 'guardia_ferrea_base', 0, (169, 200, 242), (255, 116, 100)),
    (rogue_pool_art, 'pinchazo', 'r_pinchazo', 0, (150, 240, 255), (205, 213, 236)),
    (rogue_pool_art, 'tajo_veloz', 'r_tajo_veloz', 0, (150, 240, 255), (75, 147, 255)),
    (rogue_pool_art, 'lanzar_la_daga', 'r_lanzar_la_daga', 0, (150, 240, 255), (199, 155, 255)),
    (rogue_pool_art, 'lluvia_de_dagas', 'r_lluvia_de_dagas', 0, (199, 155, 255), (150, 240, 255)),
    (rogue_pool_art, 'cuchillada_errante', 'r_cuchillada_errante', 0, (199, 155, 255), (150, 240, 255)),
    (rogue_pool_art, 'marcar_objetivo', 'r_marcar_objetivo', 0, (255, 116, 100), (199, 155, 255)),
    (rogue_pool_art, 'abrir_la_guardia', 'r_abrir_la_guardia', 0, (194, 228, 255), (242, 179, 94)),
    (rogue_pool_art, 'corte_y_guardia', 'r_corte_y_guardia', 0, (150, 240, 255), (124, 196, 255)),
    (rogue_pool_art, 'afilar', 'r_afilar', 0, (255, 224, 176), (150, 240, 255)),
    (rogue_pool_art, 'carterista', 'r_carterista', 0, (244, 220, 156), (199, 155, 255)),
    (rogue_pool_art_2, 'chatarra', 'r_chatarra', 0, (199, 155, 255), (75, 147, 255)),
    (rogue_pool_art_2, 'deshacerse', 'r_deshacerse', 0, (199, 155, 255), (124, 196, 255)),
    (rogue_pool_art_2, 'finta_doble', 'r_finta_doble', 0, (199, 155, 255), (150, 240, 255)),
    (rogue_pool_art_2, 'quiebro', 'r_quiebro', 0, (255, 224, 176), (124, 196, 255)),
    (rogue_pool_art_2, 'tirar_y_cortar', 'r_tirar_y_cortar', 0, (255, 208, 138), (150, 240, 255)),
    (rogue_pool_art_2, 'hoja_envenenada', 'r_hoja_envenenada', 0, (226, 255, 176), (143, 224, 74)),
    (rogue_pool_art_2, 'veneno', 'm_veneno', 0, (226, 255, 176), (143, 224, 74)),
    (rogue_pool_art_2, 'muro_de_humo', 'r_muro_de_humo', 0, (194, 228, 255), (138, 128, 158)),
    (rogue_pool_art_2, 'contraataque', 'r_contraataque', 0, (150, 240, 255), (255, 116, 100)),
    (rogue_pool_art_2, 'golpe_de_gracia', 'r_golpe_de_gracia', 0, (255, 116, 100), (75, 147, 255)),
    (rogue_pool_art_3, 'corte_rapido', 'a_corte_rapido', 0, (150, 240, 255), (176, 144, 76)),
    (rogue_pool_art_3, 'tajo', 'a_tajo', 0, (150, 240, 255), (255, 116, 100)),
    (rogue_pool_art_3, 'punalada_trapera', 'r_punalada_trapera', 0, (199, 155, 255), (255, 116, 100)),
    (rogue_pool_art_3, 'golpe_desesperado', 'r_golpe_desesperado', 0, (255, 116, 100), (255, 208, 138)),
    (rogue_pool_art_3, 'instinto', 'a_instinto', 0, (150, 240, 255), (244, 220, 156)),
    (rogue_pool_art_3, 'juego_de_manos', 'r_juego_de_manos', 0, (199, 155, 255), (244, 220, 156)),
    (rogue_pool_art_3, 'manto_raido', 'r_manto_raido', 0, (194, 228, 255), (240, 130, 42)),
    (rogue_pool_art_3, 'reflejos', 'r_reflejos', 0, (150, 240, 255), (194, 228, 255)),
    (rogue_pool_art_3, 'escudo_reactivo', 'e_escudo_reactivo', 0, (194, 228, 255), (75, 147, 255)),
    (rogue_pool_art_3, 'guardia_evasiva', 'r_guardia_evasiva', 0, (194, 228, 255), (150, 240, 255)),
    (rogue_pool_art_4, 'agilidad', 'e_agilidad', 0, (194, 228, 255), (199, 155, 255)),
    (rogue_pool_art_4, 'senuelo', 'r_senuelo', 0, (199, 155, 255), (255, 116, 100)),
    (rogue_pool_art_4, 'sombra_esquiva', 'r_sombra_esquiva', 0, (199, 155, 255), (242, 179, 94)),
    (rogue_pool_art_4, 'capa_de_sombras', 'r_capa_de_sombras', 0, (194, 228, 255), (199, 155, 255)),
    (rogue_pool_art_4, 'corte_afortunado', 'r_corte_afortunado', 0, (244, 220, 156), (143, 224, 74)),
    (rogue_pool_art_4, 'hoja_unica', 'r_hoja_unica', 0, (240, 224, 255), (140, 196, 230)),
    (rogue_pool_art_4, 'rafaga_de_cortes', 'r_rafaga_de_cortes', 0, (150, 240, 255), (244, 220, 156)),
    (rogue_pool_art_4, 'tirar_los_dados', 'r_tirar_los_dados', 16, (195, 231, 255), (143, 224, 74)),  # still: the 3
    (rogue_pool_art_4, 'torbellino', 'm_torbellino', 0, (150, 240, 255), (255, 116, 100)),
    (rogue_pool_art_4, 'dagas_ocultas', 'r_dagas_ocultas', 0, (199, 155, 255), (150, 240, 255)),
    (rogue_pool_art_5, 'paso_atras', 'r_paso_atras', 0, (194, 228, 255), (150, 240, 255)),
    (rogue_pool_art_5, 'rodar', 'r_rodar', 0, (199, 155, 255), (242, 179, 94)),
    (rogue_pool_art_5, 'rebuscar', 'r_rebuscar', 0, (244, 220, 156), (199, 155, 255)),
    (rogue_pool_art_5, 'vaciar_bolsillos', 'r_vaciar_bolsillos', 0, (199, 155, 255), (244, 220, 156)),
    (rogue_pool_art_5, 'abanico', 'r_abanico_de_cuchillas', 0, (150, 240, 255), (199, 155, 255)),
    (rogue_pool_art_5, 'astucia', 'r_astucia', 8, (240, 224, 255), (166, 155, 230)),        # still: the fox lit
    (rogue_pool_art_5, 'danza_de_sombras', 'r_danza_de_sombras', 0, (200, 255, 232), (199, 155, 255)),
    (rogue_pool_art_5, 'estilo_propio', 'r_estilo_propio', 0, (194, 228, 255), (244, 220, 156)),
    (rogue_pool_art_5, 'estocada_oportuna', 'r_estocada_oportuna', 0, (150, 240, 255), (60, 230, 170)),
    (rogue_pool_art_5, 'fortuna_audaz', 'r_fortuna_audaz', 0, (244, 220, 156), (79, 149, 230)),
    (rogue_pool_art_5, 'maestra_de_dagas', 'r_maestra_de_dagas', 0, (240, 224, 255), (150, 240, 255)),
    (rogue_pool_art_5, 'preparacion', 'r_preparacion', 0, (195, 231, 255), (242, 179, 94)),
    (rogue_pool_art_6, 'rapina', 'r_rapina', 0, (240, 224, 255), (255, 116, 100)),
    (rogue_pool_art_6, 'sombra_gemela', 'r_sombra_gemela', 0, (150, 240, 255), (60, 230, 170)),
    (rogue_pool_art_6, 'asesina', 'r_asesina', 0, (255, 116, 100), (199, 155, 255)),
    (rogue_pool_art_6, 'cadena_perfecta', 'r_cadena_perfecta', 0, (244, 220, 156), (150, 240, 255)),
    (rogue_pool_art_6, 'lluvia_de_golpes', 'ep_lluvia_de_golpes', 5, (150, 240, 255), (255, 116, 100)),  # still: the rain
    (rogue_pool_art_6, 'mazo_impecable', 'ep_mazo_impecable', 0, (244, 220, 156), (75, 147, 255)),
    (rogue_pool_art_6, 'mil_cortes', 'r_mil_cortes', 0, (255, 116, 100), (200, 58, 64)),
    (rogue_pool_art_6, 'nada_que_perder', 'r_nada_que_perder', 0, (255, 224, 176), (199, 155, 255)),
    (rogue_pool_art_6, 'ritmo_letal', 'r_ritmo_letal', 0, (244, 220, 156), (79, 149, 230)),
    (rogue_pool_art_6, 'tormenta_de_acero', 'r_tormenta_de_acero', 6, (150, 240, 255), (199, 155, 255)),  # still: rain
    (rogue_pool_art_6, 'tormenta_de_veneno', 'ep_tormenta_veneno', 12, (226, 255, 176), (143, 224, 74)),  # still: rain
    (warrior_pool_art, 'corte_sangriento', 'wr_corte_sangriento', 0, (255, 116, 100), (199, 155, 255)),
    (warrior_pool_art, 'embate_firme', 'wr_embate_firme', 0, (244, 220, 156), (143, 196, 230)),
    (warrior_pool_art, 'escudo_sangre', 'wr_escudo_sangre', 0, (194, 228, 255), (255, 116, 100)),
    (warrior_pool_art, 'golpe_doble', 'wr_golpe_doble', 0, (150, 240, 255), (255, 224, 176)),
    (warrior_pool_art, 'herida_abierta', 'wr_herida_abierta', 0, (255, 116, 100), (199, 155, 255)),
    (warrior_pool_art, 'muro_acero', 'wr_muro_acero', 0, (169, 200, 242), (255, 116, 100)),
    (warrior_pool_art, 'postura_firme', 'wr_postura_firme', 0, (194, 228, 255), (255, 116, 100)),
    (warrior_pool_art, 'tajo_brutal', 'wr_tajo_brutal', 0, (255, 116, 100), (199, 155, 255)),
    (warrior_pool_art, 'vendaje', 'wr_vendaje', 0, (120, 236, 120), (255, 224, 176)),
    (warrior_pool_art_2, 'fortaleza_interior', 'wr_fortaleza_interior', 0, (120, 236, 120), (124, 196, 255)),
    (warrior_pool_art_2, 'grito_batalla', 'wr_grito_batalla', 0, (244, 220, 156), (255, 116, 100)),
    (warrior_pool_art_2, 'grito_guerra', 'm_grito_de_guerra', 0, (195, 231, 255), (255, 116, 100)),
    (warrior_pool_art_2, 'hachazo_temerario', 'wr_hachazo_temerario', 0, (150, 240, 255), (255, 116, 100)),
    (warrior_pool_art_2, 'puno_hierro', 'wr_puno_hierro', 0, (255, 224, 176), (255, 116, 100)),
    (warrior_pool_art_2, 'respiro', 'wr_respiro', 0, (120, 236, 120), (255, 179, 94)),
    (warrior_pool_art_2, 'rugido', 'wr_rugido', 0, (255, 116, 100), (255, 224, 176)),
    (warrior_pool_art_2, 'sangre_hirviente', 'wr_sangre_hirviente', 0, (255, 116, 100), (244, 220, 156)),
    (warrior_pool_art_2, 'sangria', 'wr_sangria', 0, (255, 116, 100), (199, 155, 255)),
    (warrior_pool_art_2, 'sed_batalla', 'wr_sed_batalla', 0, (255, 116, 100), (120, 236, 120)),
    (warrior_pool_art_3, 'conjuro_combate', 'm_conjuro', 0, (150, 240, 255), (124, 196, 255)),
    (warrior_pool_art_3, 'coraza_viva', 'wr_coraza_viva', 0, (169, 200, 242), (124, 196, 255)),
    (warrior_pool_art_3, 'golpe_pesado', 'a_golpe_pesado', 0, (150, 240, 255), (255, 224, 176)),
    (warrior_pool_art_3, 'golpe_total', 'a_golpe_total', 0, (150, 240, 255), (205, 213, 236)),
    (warrior_pool_art_3, 'golpe_escudo', 'wr_golpe_escudo', 0, (194, 228, 255), (124, 196, 255)),
    (warrior_pool_art_3, 'martillo_sismico', 'wr_martillo_sismico', 0, (150, 240, 255), (255, 116, 100)),
    (warrior_pool_art_3, 'pacto_hierro', 'wr_pacto_hierro', 0, (255, 116, 100), (195, 231, 255)),
    (warrior_pool_art_3, 'regeneracion', 'wr_regeneracion', 0, (120, 236, 120), (255, 208, 230)),
    (warrior_pool_art_3, 'represalia', 'wr_represalia', 0, (255, 116, 100), (199, 155, 255)),
    (warrior_pool_art_3, 'sacrificio', 'wr_sacrificio', 0, (255, 116, 100), (199, 155, 255)),
    (warrior_pool_art_3, 'segunda_piel', 'wr_segunda_piel', 0, (194, 228, 255), (255, 116, 100)),
    (warrior_pool_art_3, 'torbellino_acero', 'wr_torbellino_acero', 0, (150, 240, 255), (120, 236, 120)),
    (warrior_pool_art_3, 'torre', 'e_torre', 0, (194, 228, 255), (205, 213, 236)),
    (warrior_pool_art_3, 'transfusion', 'wr_transfusion', 0, (124, 196, 255), (120, 236, 120)),
    (warrior_pool_art_4, 'baluarte', 'e_baluarte', 0, (169, 200, 242), (232, 238, 255)),
    (warrior_pool_art_4, 'furia_desatada', 'wr_furia_desatada', 0, (255, 116, 100), (255, 176, 74)),
    (warrior_pool_art_4, 'gran_golpe', 'a_gran_golpe', 0, (150, 240, 255), (205, 213, 236)),
    (warrior_pool_art_4, 'gran_muralla', 'e_gran_muralla', 0, (194, 228, 255), (205, 213, 236)),
    (warrior_pool_art_4, 'ira_carmesi', 'wr_ira_carmesi', 0, (255, 116, 100), (120, 236, 120)),
    (warrior_pool_art_4, 'piel_acero', 'wr_piel_acero', 0, (169, 200, 242), (242, 179, 94)),
    (warrior_pool_art_4, 'bastion', 'ep_bastion', 0, (194, 228, 255), (244, 220, 156)),
    (warrior_pool_art_4, 'berserker', 'wr_berserker', 0, (255, 116, 100), (200, 58, 64)),
    (warrior_pool_art_4, 'doblar_escudo', 'wr_doblar_escudo', 0, (194, 228, 255), (106, 166, 200)),
    (warrior_pool_art_4, 'ejecucion', 'ep_ejecucion', 0, (255, 116, 100), (120, 236, 120)),
    (warrior_pool_art_4, 'escudo_impenetrable', 'ep_escudo_impenet', 0, (194, 228, 255), (255, 176, 74)),
    (warrior_pool_art_4, 'golpe_vampirico', 'wr_golpe_vampirico', 0, (255, 116, 100), (120, 236, 120)),
    (warrior_pool_art_4, 'muralla_infranqueable', 'wr_muralla_infranqueable', 0, (244, 220, 156), (232, 238, 255)),
    (warrior_pool_art_4, 'voluntad_hierro', 'wr_voluntad_hierro', 0, (169, 200, 242), (255, 116, 100)),
    (mage_pool_art, 'bola_fuego', 'mg_bola_fuego', 10, (255, 214, 150), (255, 128, 72)),
    (mage_pool_art, 'brisa', 'mg_brisa', 10, (232, 253, 255), (170, 236, 240)),
    (mage_pool_art, 'chispa', 'm_chispa', 10, (255, 214, 150), (255, 128, 72)),
    (mage_pool_art, 'chispa_arcana', 'mg_chispa_arcana', 8, (150, 240, 255), (199, 155, 255)),
    (mage_pool_art, 'gota', 'mg_gota', 12, (212, 236, 255), (110, 176, 255)),
    (mage_pool_art, 'grieta', 'mg_grieta', 12, (242, 220, 174), (214, 168, 100)),
    (mage_pool_art, 'lengua_fuego', 'mg_lengua_fuego', 8, (255, 214, 150), (255, 128, 72)),
    (mage_pool_art, 'marea', 'mg_marea', 8, (212, 236, 255), (110, 176, 255)),
    (mage_pool_art, 'muro_roca', 'mg_muro_roca', 8, (242, 220, 174), (124, 196, 255)),
    (mage_pool_art, 'piedra', 'mg_piedra', 10, (242, 220, 174), (214, 168, 100)),
    (mage_pool_art, 'rafaga', 'mg_rafaga', 10, (232, 253, 255), (170, 236, 240)),
    (mage_pool_art, 'vision_caos', 'm_vision_del_caos', 6, (199, 155, 255), (255, 150, 220)),
    (mage_pool_art_2, 'burbuja', 'mg_burbuja', 8, (212, 236, 255), (124, 196, 255)),
    (mage_pool_art_2, 'ciclon', 'mg_ciclon', 8, (232, 253, 255), (170, 236, 240)),
    (mage_pool_art_2, 'concentracion', 'm_concentracion', 0, (150, 226, 255), (199, 155, 255)),
    (mage_pool_art_2, 'hechizo_menor', 'm_hechizo_menor', 10, (199, 155, 255), (150, 240, 255)),
    (mage_pool_art_2, 'llamarada', 'mg_llamarada', 10, (255, 214, 150), (255, 128, 72)),
    (mage_pool_art_2, 'muro_mana', 'e_muro_de_mana', 12, (150, 226, 255), (124, 196, 255)),
    (mage_pool_art_2, 'ola', 'mg_ola', 10, (212, 236, 255), (110, 176, 255)),
    (mage_pool_art_2, 'piel_granito', 'mg_piel_granito', 14, (242, 220, 174), (124, 196, 255)),
    (mage_pool_art_2, 'vapor_hirviente', 'mg_vapor_hirviente', 8, (255, 150, 220), (110, 176, 255)),
    (mage_pool_art_3, 'arremetida', 'a_arremetida', 10, (150, 240, 255), (199, 155, 255)),
    (mage_pool_art_3, 'avivar', 'mg_avivar', 12, (255, 214, 150), (170, 236, 240)),
    (mage_pool_art_3, 'barrera_magica', 'm_barrera_magica', 10, (150, 240, 255), (124, 196, 255)),
    (mage_pool_art_3, 'capa_hierro', 'e_capa_hierro', 10, (232, 238, 255), (124, 196, 255)),
    (mage_pool_art_3, 'corriente', 'mg_corriente', 8, (232, 253, 255), (150, 226, 255)),
    (mage_pool_art_3, 'diluvio', 'mg_diluvio', 10, (212, 236, 255), (110, 176, 255)),
    (mage_pool_art_3, 'embestida', 'a_embestida', 8, (199, 155, 255), (214, 168, 100)),
    (mage_pool_art_3, 'ojo_huracan', 'mg_ojo_huracan', 0, (232, 253, 255), (255, 150, 220)),
    (mage_pool_art_3, 'rayo', 'm_rayo', 12, (150, 240, 255), (124, 196, 255)),
    (mage_pool_art_3, 'remolino', 'mg_remolino', 4, (232, 253, 255), (255, 150, 220)),
    (mage_pool_art_3, 'terremoto', 'mg_terremoto', 12, (242, 220, 174), (214, 168, 100)),
    (mage_pool_art_4, 'archimago', 'mg_archimago', 0, (255, 150, 220), (199, 155, 255)),
    (mage_pool_art_4, 'avalancha', 'mg_avalancha', 10, (242, 220, 174), (214, 168, 100)),
    (mage_pool_art_4, 'catalizador', 'mg_catalizador', 6, (255, 150, 220), (199, 155, 255)),
    (mage_pool_art_4, 'combustion', 'mg_combustion', 0, (255, 214, 150), (255, 128, 72)),
    (mage_pool_art_4, 'convergencia', 'mg_convergencia', 0, (255, 150, 220), (170, 236, 240)),
    (mage_pool_art_4, 'corazon_igneo', 'mg_corazon_igneo', 0, (255, 214, 150), (255, 128, 72)),
    (mage_pool_art_4, 'descarga', 'ep_descarga', 8, (150, 240, 255), (199, 155, 255)),
    (mage_pool_art_4, 'escudo_arcano', 'ep_escudo_arcano', 10, (150, 240, 255), (124, 196, 255)),
    (mage_pool_art_4, 'furia', 'a_furia', 9, (255, 116, 100), (255, 176, 74)),
    (mage_pool_art_4, 'tormenta', 'ep_tormenta', 7, (150, 240, 255), (110, 176, 255)),
    (neutral_art, 'absorcion', 'm_absorcion', 10, (199, 155, 255), (150, 240, 255)),
    (neutral_art, 'escudo_solido', 'e_escudo_solido', 8, (232, 238, 255), (124, 196, 255)),
    (neutral_art, 'fortaleza', 'e_fortaleza', 10, (194, 228, 255), (205, 213, 236)),
    (neutral_art, 'golpe_ferreo', 'a_golpe_ferreo', 0, (255, 208, 138), (255, 176, 74)),
    (neutral_art, 'golpe_mortal', 'ep_golpe_mortal', 4, (255, 116, 100), (200, 58, 64)),
    (neutral_art, 'guardia_solida', 'e_guardia_solida', 12, (194, 228, 255), (205, 213, 236)),
    (neutral_art, 'impulso', 'm_impulso', 8, (194, 228, 255), (124, 196, 255)),
    (neutral_art, 'parada', 'e_parada', 0, (232, 238, 255), (255, 116, 100)),
    (neutral_art, 'patada', 'a_patada', 9, (232, 238, 255), (199, 155, 255)),
    (neutral_art, 'poder_oculto', 'ep_poder_oculto', 14, (199, 155, 255), (150, 240, 255)),
    (neutral_art, 'punio', 'a_punio', 9, (255, 208, 138), (255, 176, 74)),
    (neutral_art, 'retribucion', 'e_retribucion', 14, (194, 228, 255), (124, 196, 255)),
    (neutral_art, 'vision', 'm_vision', 5, (199, 155, 255), (150, 240, 255)),
    (status_art, 'daga_oculta', 't_daga_oculta', 7, (199, 155, 255), (150, 240, 255)),
    (status_art, 'espora', 'status_espora', 12, (226, 255, 176), (143, 224, 74)),
    (status_art, 'herida', 'status_herida', 0, (255, 116, 100), (200, 58, 64)),
    (status_art, 'moho', 'status_moho', 9, (164, 176, 82), (150, 226, 255)),
    (synergy_art, 'herida_que_no_cierra', 'wr_herida_que_no_cierra', 0, (255, 116, 100), (199, 155, 255)),
    (synergy_art, 'vaiven', 'mg_vaiven', 4, (255, 150, 220), (110, 176, 255)),
    (synergy_art, 'toxina_madura', 'r_toxina_madura', 12, (226, 255, 176), (143, 224, 74)),
    (synergy_art, 'contagio', 'r_contagio', 13, (226, 255, 176), (143, 224, 74)),
    (synergy_art, 'desenvainar', 'r_desenvainar', 6, (199, 155, 255), (150, 240, 255)),
    (synergy_art, 'soborno', 'a_soborno', 8, (244, 220, 156), (255, 176, 74)),
    (synergy_art, 'bano_de_oro', 'm_bano_de_oro', 14, (244, 220, 156), (255, 208, 138)),
    # one-of-a-kind cards: warrior
    (unique_art, 'provocar', 'wr_provocar', 17, (255, 224, 150), (255, 116, 100)),
    (unique_art, 'ojo_por_ojo', 'wr_ojo_por_ojo', 14, (255, 224, 150), (255, 116, 100)),
    (unique_art, 'armadura_hecha_anicos', 'wr_armadura_hecha_anicos', 12, (150, 240, 255), (236, 240, 255)),
    (unique_art, 'duelo_a_muerte', 'wr_duelo_a_muerte', 9, (150, 240, 255), (255, 224, 150)),
    (unique_art, 'deuda_de_sangre', 'wr_deuda_de_sangre', 14, (110, 176, 255), (255, 116, 100)),
    (unique_art, 'forjar_en_combate', 'wr_forjar_en_combate', 5, (255, 176, 74), (110, 176, 255)),
    (unique_art, 'verdugo_impaciente', 'wr_verdugo_impaciente', 14, (255, 116, 100), (236, 240, 255)),
    (unique_art, 'leccion_de_dolor', 'wr_leccion_de_dolor', 15, (255, 224, 150), (255, 116, 100)),
    (unique_art, 'estandarte_clavado', 'wr_estandarte_clavado', 5, (255, 116, 100), (255, 224, 150)),
    (unique_art, 'sin_armadura', 'wr_sin_armadura', 11, (255, 116, 100), (110, 176, 255)),
    # one-of-a-kind cards: mage
    (unique_art_2, 'cometa_lejano', 'mg_cometa_lejano', 14, (150, 240, 255), (199, 155, 255)),
    (unique_art_2, 'runa_trampa', 'mg_runa_trampa', 11, (199, 155, 255), (255, 116, 100)),
    (unique_art_2, 'envolverse_en_llamas', 'mg_envolverse_en_llamas', 13, (255, 176, 74), (199, 155, 255)),
    (unique_art_2, 'cadena_arcana', 'mg_cadena_arcana', 7, (199, 155, 255), (150, 240, 255)),
    (unique_art_2, 'bolsillo_dimensional', 'mg_bolsillo_dimensional', 5, (199, 155, 255), (150, 240, 255)),
    (unique_art_2, 'desbordar', 'mg_desbordar', 5, (110, 176, 255), (255, 176, 74)),
    (unique_art_2, 'familiar_de_ceniza', 'mg_familiar_de_ceniza', 12, (255, 176, 74), (200, 196, 208)),
    (unique_art_2, 'intercambio_astral', 'mg_intercambio_astral', 7, (255, 116, 100), (199, 155, 255)),
    (unique_art_2, 'volver_atras', 'mg_volver_atras', 10, (150, 240, 255), (255, 224, 150)),
    (unique_art_2, 'libro_de_monstruos', 'mg_libro_de_monstruos', 17, (199, 155, 255), (255, 116, 100)),
    # one-of-a-kind cards: rogue
    (unique_art_3, 'mano_izquierda', 'r_mano_izquierda', 12, (150, 240, 255), (255, 224, 150)),
    (unique_art_3, 'carta_trampa', 'r_carta_trampa', 10, (255, 116, 100), (236, 240, 255)),
    (unique_art_3, 'cambiazo', 'r_cambiazo', 8, (150, 240, 255), (255, 224, 150)),
    (unique_art_3, 'farol', 'r_farol', 10, (255, 224, 150), (255, 116, 100)),
    (unique_art_3, 'manos_largas', 'r_manos_largas', 7, (150, 240, 255), (255, 116, 100)),
    (unique_art_3, 'hacerse_la_muerta', 'r_hacerse_la_muerta', 9, (150, 240, 255), (199, 155, 255)),
    (unique_art_3, 'desvalijar', 'r_desvalijar', 16, (255, 224, 150), (150, 240, 255)),
    (unique_art_3, 'numero_trece', 'r_numero_trece', 13, (255, 116, 100), (150, 240, 255)),
    (unique_art_3, 'huella_fantasma', 'r_huella_fantasma', 14, (150, 240, 255), (255, 116, 100)),
    (unique_art_3, 'identidad_falsa', 'r_identidad_falsa', 0, (255, 224, 150), (199, 155, 255)),
    # one-of-a-kind cards: neutral
    (unique_art_4, 'ultimo_cartucho', 'a_ultimo_cartucho', 14, (255, 176, 74), (255, 224, 150)),
    (unique_art_4, 'talisman_cosido', 'm_talisman_cosido', 1, (255, 116, 100), (255, 224, 150)),
    (unique_art_4, 'semilla_dormida', 'm_semilla_dormida', 15, (255, 224, 150), (150, 236, 150)),
    (unique_art_4, 'golpe_justo', 'a_golpe_justo', 12, (255, 224, 150), (110, 176, 255)),
    (unique_art_4, 'dado_del_destino', 'm_dado_del_destino', 17, (255, 224, 150), (199, 155, 255)),
    (unique_art_4, 'tregua', 'e_tregua', 12, (236, 240, 255), (199, 155, 255)),
    (unique_art_4, 'comodin', 'm_comodin', 8, (255, 224, 150), (199, 155, 255)),
    (unique_art_4, 'herencia_maldita', 'm_herencia_maldita', 14, (255, 116, 100), (110, 176, 255)),
    (unique_art_4, 'carta_de_despedida', 'm_carta_de_despedida', 11, (255, 224, 150), (199, 155, 255)),
    (unique_art_4, 'turno_robado', 'm_turno_robado', 19, (255, 224, 150), (255, 116, 100)),
    (combo_art, 'aferrarse_a_la_vida', 'wr_aferrarse_a_la_vida', 17, (255, 224, 150), (255, 116, 100)),
    (combo_art, 'contrapeso', 'wr_contrapeso', 13, (110, 176, 255), (255, 116, 100)),
    (combo_art, 'dolor_compartido', 'wr_dolor_compartido', 12, (255, 116, 100), (255, 116, 100)),
    (combo_art, 'hierro_en_bruto', 'wr_hierro_en_bruto', 6, (255, 176, 74), (255, 224, 150)),
    (combo_art, 'hoja_sedienta', 'wr_hoja_sedienta', 15, (255, 116, 100), (255, 116, 100)),
    (combo_art, 'al_borde_del_abismo', 'wr_al_borde_del_abismo', 12, (255, 116, 100), (255, 116, 100)),
    (combo_art, 'romper_el_limite', 'wr_romper_el_limite', 14, (255, 116, 100), (255, 116, 100)),
    (combo_art, 'despertar_del_coloso', 'wr_despertar_del_coloso', 14, (255, 176, 74), (255, 224, 150)),
    (combo_art, 'moneda_de_sangre', 'wr_moneda_de_sangre', 14, (255, 116, 100), (110, 176, 255)),
    (combo_art, 'hoja_templada', 't_hoja_templada', 17, (150, 236, 255), (255, 176, 74)),
    (combo_art, 'la_inquebrantable', 't_la_inquebrantable', 18, (255, 224, 150), (150, 236, 255)),
    (combo_art_2, 'rosa_de_los_vientos', 'mg_rosa_de_los_vientos', 15, (150, 236, 255), (255, 224, 150)),
    (combo_art_2, 'quinto_elemento', 'mg_quinto_elemento', 3, (255, 150, 220), (199, 155, 255)),
    (combo_art_2, 'embalse_arcano', 'mg_embalse_arcano', 17, (110, 176, 255), (150, 236, 255)),
    (combo_art_2, 'espiral_arcana', 'mg_espiral_arcana', 17, (199, 155, 255), (150, 236, 255)),
    (combo_art_2, 'huevo_de_dragon', 'mg_huevo_de_dragon', 17, (255, 176, 74), (255, 224, 150)),
    (combo_art_2, 'cataclismo_perfecto', 'mg_cataclismo_perfecto', 10, (255, 176, 74), (150, 236, 255)),
    (combo_art_2, 'deja_vu', 'mg_deja_vu', 17, (150, 236, 255), (255, 224, 150)),
    (combo_art_2, 'supernova', 'mg_supernova', 14, (255, 176, 74), (199, 155, 255)),
    (combo_art_2, 'gran_conjuncion', 'mg_gran_conjuncion', 12, (255, 150, 220), (199, 155, 255)),
    (combo_art_2, 'dragon', 't_dragon', 12, (255, 176, 74), (255, 224, 150)),
    (combo_art_3, 'cortar_la_baraja', 'r_cortar_la_baraja', 8, (255, 224, 150), (199, 155, 255)),
    (combo_art_3, 'racha', 'r_racha', 12, (255, 224, 150), (150, 236, 255)),
    (combo_art_3, 'reventar_la_ampolla', 'r_reventar_la_ampolla', 8, (150, 236, 120), (150, 236, 255)),
    (combo_art_3, 'moneda_al_aire', 'r_moneda_al_aire', 10, (255, 224, 150), (199, 155, 255)),
    (combo_art_3, 'mano_de_poker', 'r_mano_de_poker', 12, (255, 224, 150), (255, 116, 100)),
    (combo_art_3, 'baraja_de_cuchillos', 'r_baraja_de_cuchillos', 6, (150, 236, 255), (199, 155, 255)),
    (combo_art_3, 'ultimo_acto', 'r_ultimo_acto', 13, (255, 224, 150), (150, 236, 255)),
    (combo_art_3, 'el_plan', 'r_el_plan', 18, (255, 224, 150), (255, 116, 100)),
    (combo_art_3, 'plaga_eterna', 'r_plaga_eterna', 5, (150, 236, 120), (150, 236, 120)),
    (combo_art_3, 'la_infiltracion', 't_la_infiltracion', 12, (199, 155, 255), (150, 236, 255)),
    (combo_art_3, 'el_gran_golpe', 't_el_gran_golpe', 17, (255, 224, 150), (150, 236, 255)),
    (combo_art_4, 'carrerilla', 'm_carrerilla', 12, (255, 224, 150), (150, 236, 255)),
    (combo_art_4, 'puno_cerrado', 'e_puno_cerrado', 6, (110, 176, 255), (255, 224, 150)),
    (combo_art_4, 'atajo', 'm_atajo', 14, (255, 224, 150), (150, 236, 255)),
    (combo_art_4, 'corazonada', 'm_corazonada', 18, (255, 150, 220), (255, 224, 150)),
    (combo_art_4, 'quemar_las_naves', 'e_quemar_las_naves', 6, (255, 176, 74), (255, 224, 150)),
    (combo_art_4, 'mano_llena', 'm_mano_llena', 15, (255, 224, 150), (150, 236, 255)),
    (combo_art_4, 'reflejo_roto', 'm_reflejo_roto', 15, (150, 236, 255), (199, 155, 255)),
    (combo_art_4, 'decima_campanada', 'a_decima_campanada', 15, (255, 224, 150), (199, 155, 255)),
    (combo_art_4, 'primer_deseo', 'm_primer_deseo', 12, (255, 224, 150), (150, 236, 255)),
    (combo_art_4, 'esperar_al_alba', 'e_esperar_al_alba', 15, (255, 224, 150), (255, 176, 74)),
    (combo_art_4, 'los_cinco_sellos', 'm_los_cinco_sellos', 13, (255, 224, 150), (255, 224, 150)),
    (combo_art_4, 'segundo_deseo', 't_segundo_deseo', 14, (255, 224, 150), (110, 176, 255)),
    (combo_art_4, 'ultimo_deseo', 't_ultimo_deseo', 12, (255, 224, 150), (199, 155, 255)),
    (combo_art_4, 'sello', 't_sello', 3, (255, 224, 150), (110, 176, 255)),
    (strategy_art, 'pagina_en_blanco', 'mg_pagina_en_blanco', 12, (255, 224, 150), (199, 155, 255)),
    (strategy_art, 'tinta_roja', 'mg_tinta_roja', 14, (255, 116, 100), (255, 224, 150)),
    (strategy_art, 'tinta_elemental', 'mg_tinta_elemental', 21, (255, 176, 74), (110, 176, 255)),
    (strategy_art, 'tinta_de_plata', 'mg_tinta_de_plata', 19, (205, 216, 238), (199, 155, 255)),
    (strategy_art, 'tinta_invisible', 'mg_tinta_invisible', 8, (199, 155, 255), (255, 224, 150)),
    (strategy_art, 'tinta_de_eco', 'mg_tinta_de_eco', 14, (199, 155, 255), (150, 236, 255)),
    (strategy_art, 'grimorio_viviente', 'mg_grimorio_viviente', 14, (199, 155, 255), (255, 224, 150)),
    (strategy_art, 'carta_al_futuro', 'mg_carta_al_futuro', 20, (150, 236, 255), (199, 155, 255)),
    (strategy_art, 'escudo_de_manana', 'mg_escudo_de_manana', 18, (110, 176, 255), (255, 224, 150)),
    (strategy_art, 'meteoro_perezoso', 'mg_meteoro_perezoso', 8, (255, 176, 74), (255, 224, 150)),
    (strategy_art, 'adelantar_el_reloj', 'mg_adelantar_el_reloj', 7, (255, 224, 150), (199, 155, 255)),
    (strategy_art, 'cita_doble', 'mg_cita_doble', 12, (255, 224, 150), (199, 155, 255)),
    (strategy_art, 'el_dia_senalado', 'mg_el_dia_senalado', 5, (255, 224, 150), (199, 155, 255)),
    (strategy_art_2, 'picahielo', 'mg_picahielo', 10, (190, 234, 255), (199, 155, 255)),
    (strategy_art_2, 'estalactita', 'mg_estalactita', 17, (190, 234, 255), (255, 150, 220)),
    (strategy_art_2, 'hacer_anicos', 'mg_hacer_anicos', 13, (190, 234, 255), (255, 116, 100)),
    (strategy_art_2, 'ventisca_eterna', 'mg_ventisca_eterna', 10, (190, 234, 255), (110, 176, 255)),
    (strategy_art_2, 'era_glacial', 'mg_era_glacial', 6, (190, 234, 255), (255, 224, 150)),
    (strategy_art_2, 'hechizo_roto', 'mg_hechizo_roto', 4, (255, 150, 220), (150, 236, 255)),
    (strategy_art_2, 'polimorfia', 'mg_polimorfia', 0, (255, 150, 220), (199, 155, 255)),
    (strategy_art_2, 'numeros_locos', 'mg_numeros_locos', 20, (255, 224, 150), (255, 150, 220)),
    (strategy_art_2, 'magia_salvaje', 'mg_magia_salvaje', 9, (255, 150, 220), (150, 236, 255)),
    (strategy_art_2, 'fiado', 'mg_fiado', 12, (255, 116, 100), (110, 176, 255)),
    (strategy_art_2, 'intereses', 'mg_intereses', 13, (255, 116, 100), (255, 224, 150)),
    (strategy_art_2, 'numeros_rojos', 'mg_numeros_rojos', 16, (255, 116, 100), (110, 176, 255)),
    (strategy_art_2, 'embargo', 'mg_embargo', 12, (255, 116, 100), (255, 224, 150)),
    (strategy_art_2, 'bancarrota', 'mg_bancarrota', 14, (255, 116, 100), (110, 176, 255)),
    (strategy_art_3, 'lanza_larga', 'wr_lanza_larga', 9, (255, 116, 100), (255, 224, 150)),
    (strategy_art_3, 'hacha_de_verdugo', 'wr_hacha_de_verdugo', 10, (255, 116, 100), (110, 176, 255)),
    (strategy_art_3, 'mangual', 'wr_mangual', 3, (255, 224, 150), (255, 116, 100)),
    (strategy_art_3, 'guadana', 'wr_guadana', 10, (255, 116, 100), (199, 155, 255)),
    (strategy_art_3, 'cambiar_de_arma', 'wr_cambiar_de_arma', 14, (255, 224, 150), (255, 116, 100)),
    (strategy_art_3, 'maestra_de_armas', 'wr_maestra_de_armas', 3, (255, 224, 150), (255, 116, 100)),
    (strategy_art_3, 'golpe_imprudente', 'wr_golpe_imprudente', 9, (255, 116, 100), (255, 224, 150)),
    (strategy_art_3, 'tragarse_el_dolor', 'wr_tragarse_el_dolor', 17, (255, 116, 100), (110, 176, 255)),
    (strategy_art_3, 'costuras', 'wr_costuras', 9, (255, 224, 150), (110, 176, 255)),
    (strategy_art_3, 'orgullo_de_cicatrices', 'wr_orgullo_de_cicatrices', 19, (255, 116, 100), (255, 224, 150)),
    (strategy_art_3, 'dolor_util', 'wr_dolor_util', 4, (255, 116, 100), (199, 155, 255)),
    (strategy_art_3, 'el_martirio', 'wr_el_martirio', 9, (255, 116, 100), (255, 224, 150)),
    (strategy_art_4, 'contener_el_brazo', 'wr_contener_el_brazo', 13, (255, 224, 150), (255, 116, 100)),
    (strategy_art_4, 'cerrar_la_guardia', 'wr_cerrar_la_guardia', 18, (255, 224, 150), (110, 176, 255)),
    (strategy_art_4, 'soltar_el_golpe', 'wr_soltar_el_golpe', 13, (255, 224, 150), (255, 116, 100)),
    (strategy_art_4, 'aguantar_la_respiracion', 'wr_aguantar_la_respiracion', 17, (255, 224, 150), (150, 236, 255)),
    (strategy_art_4, 'golpe_del_juicio', 'wr_golpe_del_juicio', 13, (255, 224, 150), (255, 116, 100)),
    (strategy_art_4, 'llamar_a_filas', 'wr_llamar_a_filas', 18, (190, 234, 255), (255, 224, 150)),
    (strategy_art_4, 'muro_de_escudos', 'wr_muro_de_escudos', 10, (110, 176, 255), (255, 224, 150)),
    (strategy_art_4, 'juramento_de_sangre', 'wr_juramento_de_sangre', 18, (255, 116, 100), (190, 234, 255)),
    (strategy_art_4, 'a_la_carga', 'wr_a_la_carga', 9, (190, 234, 255), (255, 116, 100)),
    (strategy_art_4, 'la_ultima_reina', 'wr_la_ultima_reina', 20, (255, 224, 150), (190, 234, 255)),
    (strategy_art_5, 'copia_barata', 'r_copia_barata', 15, (199, 155, 255), (255, 224, 150)),
    (strategy_art_5, 'gemelas_sospechosas', 'r_gemelas_sospechosas', 17, (199, 155, 255), (150, 236, 255)),
    (strategy_art_5, 'firma_falsa', 'r_firma_falsa', 16, (255, 224, 150), (199, 155, 255)),
    (strategy_art_5, 'obra_maestra', 'r_obra_maestra', 19, (255, 224, 150), (199, 155, 255)),
    (strategy_art_5, 'garra_de_la_bestia', 'a_garra_de_la_bestia', 12, (255, 116, 100), (199, 155, 255)),
    (strategy_art_5, 'colmillo_de_la_bestia', 'a_colmillo_de_la_bestia', 2, (255, 116, 100), (199, 155, 255)),
    (strategy_art_5, 'cola_de_la_bestia', 'e_cola_de_la_bestia', 11, (110, 176, 255), (199, 155, 255)),
    (strategy_art_5, 'ojo_de_la_bestia', 'm_ojo_de_la_bestia', 17, (255, 116, 100), (255, 224, 150)),
    (strategy_art_5, 'corazon_de_la_bestia', 'e_corazon_de_la_bestia', 5, (255, 116, 100), (150, 236, 120)),
    (strategy_art_5, 'todo_sirve', 'e_todo_sirve', 17, (255, 224, 150), (110, 176, 255)),
    (strategy_art_5, 'torre_de_cartas', 'a_torre_de_cartas', 11, (255, 224, 150), (255, 116, 100)),
    (strategy_art_5, 'acaparar', 'm_acaparar', 15, (255, 224, 150), (199, 155, 255)),
    (strategy_art_5, 'biblioteca_infinita', 'm_biblioteca_infinita', 4, (255, 224, 150), (199, 155, 255)),
    (strategy_art_5, 'nudo_en_el_panuelo', 'm_nudo_en_el_panuelo', 12, (199, 155, 255), (255, 224, 150)),
    (strategy_art_5, 'brujula_vieja', 'm_brujula_vieja', 18, (255, 224, 150), (255, 116, 100)),
    (strategy_art_5, 'revolver_la_ceniza', 'm_revolver_la_ceniza', 18, (255, 176, 74), (199, 155, 255)),
    (breaker_art, 'diapason', 'm_diapason', 16, (255, 224, 150), (150, 236, 255)),
    (breaker_art, 'crescendo', 'a_crescendo', 15, (255, 224, 150), (255, 116, 100)),
    (breaker_art, 'al_cuadrado', 'm_al_cuadrado', 18, (255, 224, 150), (199, 155, 255)),
    (breaker_art, 'nota_sostenida', 'm_nota_sostenida', 4, (255, 224, 150), (255, 116, 100)),
    (breaker_art, 'todo_cuenta', 'm_todo_cuenta', 19, (255, 224, 150), (199, 155, 255)),
    (breaker_art, 'palanca', 'wr_palanca', 14, (255, 224, 150), (255, 116, 100)),
    (breaker_art, 'ultimo_asalto', 'wr_ultimo_asalto', 14, (255, 116, 100), (255, 224, 150)),
    (breaker_art, 'ecuacion', 'mg_ecuacion', 18, (150, 236, 255), (255, 224, 150)),
    (breaker_art, 'reaccion_en_cadena', 'mg_reaccion_en_cadena', 19, (255, 150, 220), (255, 224, 150)),
    (breaker_art, 'compas', 'r_compas', 17, (170, 240, 110), (255, 224, 150)),
    (breaker_art, 'remate', 'r_remate', 15, (255, 224, 150), (199, 155, 255)),
    (breaker_art_2, 'sobrecarga', 'mg_sobrecarga', 16, (150, 236, 255), (199, 155, 255)),
    (breaker_art_2, 'rayo_de_mana', 'mg_rayo_de_mana', 13, (150, 236, 255), (199, 155, 255)),
    (breaker_art_2, 'reactor', 'mg_reactor', 14, (150, 236, 255), (255, 224, 150)),
    (breaker_art_2, 'condensar', 'mg_condensar', 17, (150, 236, 255), (255, 224, 150)),
    (breaker_art_2, 'invocar_hechizo', 'mg_invocar_hechizo', 18, (199, 155, 255), (255, 224, 150)),
    (breaker_art_2, 'multi_a_credito', 'mg_multi_a_credito', 17, (255, 224, 150), (255, 116, 100)),
    (breaker_art_2, 'precio_inflado', 'm_precio_inflado', 17, (255, 224, 150), (150, 236, 255)),
    (breaker_art_2, 'fundir_el_escudo', 'e_fundir_el_escudo', 10, (255, 224, 150), (150, 236, 255)),
    (breaker_art_2, 'cheque_en_blanco', 'm_cheque_en_blanco', 17, (255, 224, 150), (170, 240, 110)),
    (breaker_art_2, 'moneda_con_filo', 'r_moneda_con_filo', 14, (255, 224, 150), (255, 116, 100)),
    (breaker_art_2, 'comprar_la_victoria', 'm_comprar_la_victoria', 15, (255, 224, 150), (199, 155, 255)),
    (breaker_art_2, 'mercenario', 'm_mercenario', 19, (255, 224, 150), (255, 116, 100)),
    (breaker_art_2, 'mercado_negro', 'r_mercado_negro', 16, (255, 224, 150), (199, 155, 255)),
    (breaker_art_2, 'bolsillo_ajeno', 'r_bolsillo_ajeno', 16, (255, 224, 150), (255, 116, 100)),
    (breaker_art_3, 'matrioska', 'e_matrioska', 20, (110, 176, 255), (255, 224, 150)),
    (breaker_art_3, 'cachorro_de_lobo', 'a_cachorro_de_lobo', 15, (150, 236, 255), (255, 224, 150)),
    (breaker_art_3, 'lobo_negro', 'a_lobo_negro', 5, (199, 155, 255), (255, 224, 150)),
    (breaker_art_3, 'fenrir', 'a_fenrir', 12, (200, 234, 255), (255, 116, 100)),
    (breaker_art_3, 'chispa_estudiosa', 'mg_chispa_estudiosa', 15, (255, 176, 74), (255, 224, 150)),
    (breaker_art_3, 'chispa_sabia', 'mg_chispa_sabia', 5, (255, 176, 74), (199, 155, 255)),
    (breaker_art_3, 'herreria_ambulante', 'wr_herreria_ambulante', 17, (255, 224, 150), (255, 176, 74)),
    (breaker_art_3, 'ascension', 'm_ascension', 18, (255, 224, 150), (199, 155, 255)),
    (breaker_art_3, 'la_quimera', 'a_la_quimera', 6, (255, 224, 150), (255, 116, 100)),
    (breaker_art_3, 'colada_de_acero', 'wr_colada_de_acero', 15, (255, 176, 74), (255, 224, 150)),
    (breaker_art_3, 'la_devastadora', 't_la_devastadora', 11, (255, 224, 150), (255, 116, 100)),
    (breaker_art_3, 'dos_en_una', 'r_dos_en_una', 17, (255, 224, 150), (199, 155, 255)),
    (breaker_art_3, 'ficha_de_domino', 'r_ficha_de_domino', 10, (255, 224, 150), (199, 155, 255)),
    (breaker_art_3, 'plancha_de_imprenta', 'r_plancha_de_imprenta', 20, (199, 155, 255), (255, 224, 150)),
    (breaker_art_3, 'certificado', 'r_certificado', 17, (255, 224, 150), (199, 155, 255)),
    (breaker_art_3, 'filo_de_las_profundidades', 'a_filo_de_las_profundidades', 20, (150, 236, 255), (200, 234, 255)),
    (breaker_art_4, 'dama_de_la_suerte', 'r_dama_de_la_suerte', 17, (170, 240, 110), (255, 224, 150)),
    (breaker_art_4, 'tentar_a_la_suerte', 'r_tentar_a_la_suerte', 17, (170, 240, 110), (255, 224, 150)),
    (breaker_art_4, 'ruleta_del_verdugo', 'r_ruleta_del_verdugo', 18, (255, 224, 150), (255, 116, 100)),
    (breaker_art_4, 'amano', 'r_amano', 15, (255, 224, 150), (199, 155, 255)),
    (breaker_art_4, 'todo_o_nada', 'r_todo_o_nada', 17, (255, 224, 150), (170, 240, 110)),
    (breaker_art_4, 'comer_bien', 'wr_comer_bien', 17, (255, 224, 150), (170, 240, 110)),
    (breaker_art_4, 'aplastar', 'wr_aplastar', 10, (255, 116, 100), (255, 224, 150)),
    (breaker_art_4, 'banquete', 'wr_banquete', 15, (255, 224, 150), (255, 116, 100)),
    (breaker_art_4, 'corazon_gigante', 'wr_corazon_gigante', 19, (255, 116, 100), (255, 224, 150)),
    (breaker_art_4, 'latido_del_titan', 'wr_latido_del_titan', 10, (255, 116, 100), (255, 224, 150)),
    (breaker_art_5, 'pira', 'm_pira', 16, (255, 176, 74), (199, 155, 255)),
    (breaker_art_5, 'dia_de_muertos', 'm_dia_de_muertos', 17, (255, 176, 74), (255, 150, 220)),
    (breaker_art_5, 'vitrina', 'a_vitrina', 3, (255, 224, 150), (199, 155, 255)),
    (breaker_art_5, 'altar_de_reliquias', 'm_altar_de_reliquias', 17, (255, 224, 150), (199, 155, 255)),
    (breaker_art_5, 'reliquia_prestada', 'm_reliquia_prestada', 14, (255, 224, 150), (150, 236, 255)),
    (breaker_art_5, 'leva_forzosa', 'wr_leva_forzosa', 20, (200, 234, 255), (255, 224, 150)),
    (breaker_art_5, 'ceremonia_de_ascenso', 'wr_ceremonia_de_ascenso', 16, (255, 224, 150), (200, 234, 255)),
    (breaker_art_5, 'todos_a_una', 'wr_todos_a_una', 11, (200, 234, 255), (255, 224, 150)),
    (breaker_art_5, 'resorte', 'wr_resorte', 15, (255, 224, 150), (255, 116, 100)),
    (breaker_art_5, 'rompemontanas', 'wr_rompemontanas', 12, (255, 224, 150), (255, 116, 100)),
    (breaker_art_5, 'corona_de_heridas', 'wr_corona_de_heridas', 17, (255, 116, 100), (255, 224, 150)),
    (breaker_art_5, 'todo_el_arsenal', 'wr_todo_el_arsenal', 14, (255, 116, 100), (255, 224, 150)),
    (breaker_art_6, 'bucle_temporal', 'mg_bucle_temporal', 9, (199, 155, 255), (150, 236, 255)),
    (breaker_art_6, 'tres_dos_uno', 'mg_tres_dos_uno', 19, (255, 224, 150), (199, 155, 255)),
    (breaker_art_6, 'bola_de_nieve', 'mg_bola_de_nieve', 13, (200, 234, 255), (150, 236, 255)),
    (breaker_art_6, 'corazon_de_glaciar', 'mg_corazon_de_glaciar', 12, (200, 234, 255), (255, 116, 100)),
    (breaker_art_6, 'cero_absoluto', 'mg_cero_absoluto', 17, (200, 234, 255), (150, 236, 255)),
    (breaker_art_6, 'tinta_de_oro', 'mg_tinta_de_oro', 19, (255, 224, 150), (199, 155, 255)),
    (breaker_art_6, 'coctel', 'r_coctel', 17, (170, 240, 110), (199, 155, 255)),
    (breaker_art_6, 'pulso_venenoso', 'r_pulso_venenoso', 16, (170, 240, 110), (199, 155, 255)),
    (breaker_art_6, 'daga_madre', 'r_daga_madre', 18, (199, 155, 255), (255, 224, 150)),
    (breaker_art_6, 'daga_maestra', 't_daga_maestra', 3, (199, 155, 255), (255, 224, 150)),
    (breaker_art_6, 'igualar', 'm_igualar', 15, (255, 224, 150), (170, 240, 110)),
    (breaker_art_6, 'reglas_nuevas', 'm_reglas_nuevas', 15, (255, 224, 150), (199, 155, 255)),
    (breaker_art_6, 'tabla_de_multiplicar', 'm_tabla_de_multiplicar', 20, (170, 240, 110), (199, 155, 255)),
    (breaker_art_6, 'espejo_de_males', 'm_espejo_de_males', 14, (199, 155, 255), (170, 240, 110)),
]
# the third lot says of itself what each card needs (legend_kit.Gallery)
CARDS += [(module, *card) for module in (legend_art, legend_art_2, legend_art_3, legend_art_4) for card in module.CARDS]


def lit(base, glow):
    """What the lab composite shows without bloom: base + emissive, values over 1 pushed towards white."""
    hdr = base.px[..., :3] + np.clip(glow.px[..., :3], 0, 4) * EMISSIVE_GAIN
    hot = np.clip(hdr.max(axis=2, keepdims=True) - 1, 0, None) * 0.5
    return np.clip(np.clip(hdr, 0, 1) + hot, 0, 1)


def halo(glow):
    """Soft light around the magic: the emissive layer blurred at two radii (drawn additively, no bloom in the game)."""
    e = np.clip(glow.px[..., :3], 0, 2.5) / 2.5
    im = Image.fromarray((e * 255).astype(np.uint8))
    near = np.asarray(im.filter(ImageFilter.GaussianBlur(1.4)), float) / 255
    far = np.asarray(im.filter(ImageFilter.GaussianBlur(4.0)), float) / 255
    return np.clip(near * 0.9 + far * 1.1, 0, 1)


def sheet(frames, scale, pad):
    """Frames (h, w, 3 floats) in a COLUMNS-wide grid; each cell = frame x scale with an edge-extended gutter."""
    up = [np.repeat(np.repeat(f, scale, 0), scale, 1) for f in frames]
    fh, fw = up[0].shape[:2]
    ch, cw = fh + 2 * pad, fw + 2 * pad
    rows = (len(up) + COLUMNS - 1) // COLUMNS
    out = np.zeros((rows * ch, COLUMNS * cw, 4), np.uint8)
    for i, f in enumerate(up):
        cell = np.pad(f, ((pad, pad), (pad, pad), (0, 0)), mode='edge')
        r, c = divmod(i, COLUMNS)
        out[r * ch:(r + 1) * ch, c * cw:(c + 1) * cw, :3] = (cell * 255 + 0.5).astype(np.uint8)
        out[r * ch:(r + 1) * ch, c * cw:(c + 1) * cw, 3] = 255
    return Image.fromarray(out, 'RGBA'), (cw, ch), (fw, fh)


def png_bytes(image):
    buf = io.BytesIO()
    image.save(buf, 'PNG', optimize=True)
    return buf.getvalue()


def build(only=None, known=None):
    """{relative path: bytes} of every exported file. only = the cards to draw; the others keep what anim.json (known) says of them."""
    files = {}
    meta = {'fps': FPS, 'columns': COLUMNS, 'pad': PAD, 'cards': {}}
    for module, art_id, card_id, still, spark, mote in CARDS:
        if only is not None and card_id not in only:
            if card_id in known:
                meta['cards'][card_id] = known[card_id]
            continue
        frames, glows = module.render(art_id)
        colour, cell, size = sheet([lit(b, g) for b, g in zip(frames, glows)], SCALE, PAD)
        light, hcell, hsize = sheet([halo(g) for g in glows], 1, PAD)
        files[card_id + '.png'] = png_bytes(colour)
        files[card_id + '_halo.png'] = png_bytes(light)
        meta['cell'], meta['frame'] = list(cell), list(size)
        meta['halo_cell'], meta['halo_frame'] = list(hcell), list(hsize)
        meta['cards'][card_id] = {'frames': len(frames), 'still': still, 'spark': list(spark), 'mote': list(mote)}
    files['anim.json'] = (json.dumps(meta, indent=2, ensure_ascii=False) + '\n').encode('utf-8')
    return files


def write_preview(out_dir):
    os.makedirs(out_dir, exist_ok=True)
    for module, art_id, card_id, *_ in CARDS:
        frames, glows = module.render(art_id)
        imgs = []
        for b, g in zip(frames, glows):
            c = lit(b, g)
            hl = np.asarray(Image.fromarray((halo(g) * 255).astype(np.uint8)).resize((c.shape[1], c.shape[0]), Image.BILINEAR), float) / 255
            px = np.clip(c + hl * 0.55, 0, 1)
            imgs.append(Image.fromarray((px * 255).astype(np.uint8)).resize((c.shape[1] * 4, c.shape[0] * 4), Image.NEAREST))
        imgs[0].save(os.path.join(out_dir, card_id + '.gif'), save_all=True, append_images=imgs[1:], duration=1000 // FPS, loop=0)


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument('--root', default=ROOT, help='Unity project root')
    ap.add_argument('--check', action='store_true', help='compare with the files on disk instead of writing')
    ap.add_argument('--preview', default=None, help='also write GIF previews here')
    ap.add_argument('--only', default=None, help='draw only the cards of this module (e.g. breaker_art_3) or this comma-separated list of card ids')
    args = ap.parse_args()
    out = os.path.join(args.root, 'Assets', 'Resources', 'Game', 'Cards', 'Anim')
    only = known = None
    if args.only:
        only = {c[2] for c in CARDS if c[0].__name__ == args.only or c[2] in args.only.split(',')}
        with open(os.path.join(out, 'anim.json'), encoding='utf-8') as f:
            known = json.load(f)['cards']
    files = build(only, known)
    if args.check:
        bad = []
        for name, data in files.items():
            path = os.path.join(out, name)
            if not os.path.exists(path):
                bad.append(name + ' (missing)')
            elif name.endswith('.png'):
                if not np.array_equal(np.asarray(Image.open(path).convert('RGBA')), np.asarray(Image.open(io.BytesIO(data)).convert('RGBA'))):
                    bad.append(name)
            elif open(path, 'rb').read().replace(b'\r\n', b'\n') != data:
                bad.append(name)
        print('OK' if not bad else 'Differs: ' + ', '.join(bad))
        return 1 if bad else 0
    os.makedirs(out, exist_ok=True)
    for name, data in files.items():
        with open(os.path.join(out, name), 'wb') as f:
            f.write(data)
    if args.preview:
        write_preview(args.preview)
    print('Card animations written to', out)
    return 0


if __name__ == '__main__':
    sys.exit(main())
