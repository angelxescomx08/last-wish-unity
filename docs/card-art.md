# Ilustraciones animadas de las cartas

> Generado por `Tools/VfxLab/card_art_status.py` a partir de `Assets/Resources/Game/Data/cards.json` y `Assets/Resources/Game/Cards/Anim/anim.json`. No editar a mano: tras exportar animaciones nuevas con `python Tools/VfxLab/export_game_card_art.py`, ejecutar `python Tools/VfxLab/card_art_status.py` (`--check` comprueba que está al día).

Cada ilustración animada mide 88×64 a 12 fps (24 fotogramas, bucle sin costura) con capa emisiva y sigue `docs/art-style.md`. Se hacen por orden: primero las cartas iniciales de cada héroe, luego las del botín. Las que no tienen animación muestran su ilustración fija (`Cards/Art`).

## Resumen

| Clase | Animadas | Iniciales animadas |
|---|---|---|
| Guerrera | 61 / 61 | 3 / 3 |
| Mago | 56 / 56 | 3 / 3 |
| Pícara | 79 / 79 | 3 / 3 |
| Neutral | 25 / 25 | — |
| Estados y fichas | 4 / 4 | — |
| **Total** | **225 / 225** | |

Ilustración fija: 178 / 225 cartas. Las demás usan un fotograma de su animación.

## Guerrera (61 / 61 animadas)

| # | Carta | Id | Tipo | Rareza | Origen | Animada |
|---|---|---|---|---|---|---|
| 1 | Bloqueo | `bloqueo_base` | Habilidad | Común | Inicial | ✅ |
| 2 | Espadazo | `espadazo_base` | Ataque | Común | Inicial | ✅ |
| 3 | Guardia Férrea | `guardia_ferrea_base` | Habilidad | Común | Inicial | ✅ |
| 4 | Corte Sangriento | `wr_corte_sangriento` | Ataque | Común | Acero | ✅ |
| 5 | Embate Firme | `wr_embate_firme` | Ataque | Común | Acero | ✅ |
| 6 | Escudo de Sangre | `wr_escudo_sangre` | Habilidad | Común | Escudo | ✅ |
| 7 | Golpe Doble | `wr_golpe_doble` | Ataque | Común | Acero | ✅ |
| 8 | Herida Abierta | `wr_herida_abierta` | Habilidad | Común | Magia | ✅ |
| 9 | Muro de Acero | `wr_muro_acero` | Habilidad | Común | Escudo | ✅ |
| 10 | Postura Firme | `wr_postura_firme` | Habilidad | Común | Escudo | ✅ |
| 11 | Provocar | `wr_provocar` | Habilidad | Común | Escudo | ✅ |
| 12 | Tajo Brutal | `wr_tajo_brutal` | Ataque | Común | Acero | ✅ |
| 13 | Vendaje | `wr_vendaje` | Habilidad | Común | Magia | ✅ |
| 14 | Armadura Hecha Añicos | `wr_armadura_hecha_anicos` | Ataque | Poco común | Acero | ✅ |
| 15 | Fortaleza Interior | `wr_fortaleza_interior` | Poder | Poco común | Magia | ✅ |
| 16 | Grito de Batalla | `wr_grito_batalla` | Habilidad | Poco común | Magia | ✅ |
| 17 | Grito de Guerra | `m_grito_de_guerra` | Habilidad | Poco común | Magia | ✅ |
| 18 | Hachazo Temerario | `wr_hachazo_temerario` | Ataque | Poco común | Acero | ✅ |
| 19 | Ojo por Ojo | `wr_ojo_por_ojo` | Ataque | Poco común | Acero | ✅ |
| 20 | Puño de Hierro | `wr_puno_hierro` | Ataque | Poco común | Acero | ✅ |
| 21 | Respiro | `wr_respiro` | Habilidad | Poco común | Escudo | ✅ |
| 22 | Rugido | `wr_rugido` | Habilidad | Poco común | Magia | ✅ |
| 23 | Sangre Hirviente | `wr_sangre_hirviente` | Poder | Poco común | Magia | ✅ |
| 24 | Sangría | `wr_sangria` | Habilidad | Poco común | Magia | ✅ |
| 25 | Sed de Batalla | `wr_sed_batalla` | Ataque | Poco común | Acero | ✅ |
| 26 | Conjuro de Combate | `m_conjuro` | Ataque | Rara | Magia | ✅ |
| 27 | Coraza Viva | `wr_coraza_viva` | Habilidad | Rara | Escudo | ✅ |
| 28 | Deuda de Sangre | `wr_deuda_de_sangre` | Habilidad | Rara | Magia | ✅ |
| 29 | Duelo a Muerte | `wr_duelo_a_muerte` | Habilidad | Rara | Escudo | ✅ |
| 30 | Forjar en Combate | `wr_forjar_en_combate` | Habilidad | Rara | Acero | ✅ |
| 31 | Golpe Pesado | `a_golpe_pesado` | Ataque | Rara | Acero | ✅ |
| 32 | Golpe Total | `a_golpe_total` | Ataque | Rara | Acero | ✅ |
| 33 | Golpe de Escudo | `wr_golpe_escudo` | Ataque | Rara | Acero | ✅ |
| 34 | Herida que no Cierra | `wr_herida_que_no_cierra` | Habilidad | Rara | Magia | ✅ |
| 35 | Martillo Sísmico | `wr_martillo_sismico` | Ataque | Rara | Acero | ✅ |
| 36 | Pacto de Hierro | `wr_pacto_hierro` | Habilidad | Rara | Magia | ✅ |
| 37 | Regeneración | `wr_regeneracion` | Poder | Rara | Magia | ✅ |
| 38 | Represalia | `wr_represalia` | Ataque | Rara | Acero | ✅ |
| 39 | Sacrificio | `wr_sacrificio` | Ataque | Rara | Acero | ✅ |
| 40 | Segunda Piel | `wr_segunda_piel` | Poder | Rara | Escudo | ✅ |
| 41 | Torbellino de Acero | `wr_torbellino_acero` | Ataque | Rara | Acero | ✅ |
| 42 | Torre | `e_torre` | Habilidad | Rara | Escudo | ✅ |
| 43 | Transfusión | `wr_transfusion` | Habilidad | Rara | Magia | ✅ |
| 44 | Baluarte | `e_baluarte` | Habilidad | Épica | Escudo | ✅ |
| 45 | Estandarte Clavado | `wr_estandarte_clavado` | Habilidad | Épica | Escudo | ✅ |
| 46 | Furia Desatada | `wr_furia_desatada` | Ataque | Épica | Épico | ✅ |
| 47 | Gran Golpe | `a_gran_golpe` | Ataque | Épica | Acero | ✅ |
| 48 | Gran Muralla | `e_gran_muralla` | Habilidad | Épica | Escudo | ✅ |
| 49 | Ira Carmesí | `wr_ira_carmesi` | Ataque | Épica | Épico | ✅ |
| 50 | Lección de Dolor | `wr_leccion_de_dolor` | Poder | Épica | Épico | ✅ |
| 51 | Piel de Acero | `wr_piel_acero` | Poder | Épica | Épico | ✅ |
| 52 | Verdugo Impaciente | `wr_verdugo_impaciente` | Ataque | Épica | Acero | ✅ |
| 53 | Bastión | `ep_bastion` | Habilidad | Legendaria | Épico | ✅ |
| 54 | Berserker | `wr_berserker` | Poder | Legendaria | Épico | ✅ |
| 55 | Doblar Escudo | `wr_doblar_escudo` | Habilidad | Legendaria | Épico | ✅ |
| 56 | Ejecución | `ep_ejecucion` | Ataque | Legendaria | Épico | ✅ |
| 57 | Escudo Impenetrable | `ep_escudo_impenet` | Habilidad | Legendaria | Épico | ✅ |
| 58 | Golpe Vampírico | `wr_golpe_vampirico` | Ataque | Legendaria | Épico | ✅ |
| 59 | Muralla Infranqueable | `wr_muralla_infranqueable` | Habilidad | Legendaria | Épico | ✅ |
| 60 | Sin Armadura | `wr_sin_armadura` | Poder | Legendaria | Épico | ✅ |
| 61 | Voluntad de Hierro | `wr_voluntad_hierro` | Poder | Legendaria | Épico | ✅ |

## Mago (56 / 56 animadas)

| # | Carta | Id | Tipo | Rareza | Origen | Animada |
|---|---|---|---|---|---|---|
| 1 | Chispa Ígnea | `chispa_ignea_base` | Ataque | Común | Inicial | ✅ |
| 2 | Proyectil Arcano | `proyectil_base` | Ataque | Común | Inicial | ✅ |
| 3 | Égida | `egida_base` | Habilidad | Común | Inicial | ✅ |
| 4 | Bola de Fuego | `mg_bola_fuego` | Ataque | Común | Acero | ✅ |
| 5 | Brisa | `mg_brisa` | Habilidad | Común | Magia | ✅ |
| 6 | Chispa | `m_chispa` | Ataque | Común | Magia | ✅ |
| 7 | Chispa Arcana | `mg_chispa_arcana` | Ataque | Común | Acero | ✅ |
| 8 | Cometa Lejano | `mg_cometa_lejano` | Ataque | Común | Magia | ✅ |
| 9 | Gota | `mg_gota` | Ataque | Común | Acero | ✅ |
| 10 | Grieta | `mg_grieta` | Ataque | Común | Acero | ✅ |
| 11 | Lengua de Fuego | `mg_lengua_fuego` | Ataque | Común | Acero | ✅ |
| 12 | Marea | `mg_marea` | Habilidad | Común | Escudo | ✅ |
| 13 | Muro de Roca | `mg_muro_roca` | Habilidad | Común | Escudo | ✅ |
| 14 | Piedra | `mg_piedra` | Ataque | Común | Acero | ✅ |
| 15 | Ráfaga | `mg_rafaga` | Ataque | Común | Acero | ✅ |
| 16 | Visión del Caos | `m_vision_del_caos` | Habilidad | Común | Magia | ✅ |
| 17 | Burbuja | `mg_burbuja` | Habilidad | Poco común | Escudo | ✅ |
| 18 | Cadena Arcana | `mg_cadena_arcana` | Habilidad | Poco común | Magia | ✅ |
| 19 | Ciclón | `mg_ciclon` | Ataque | Poco común | Acero | ✅ |
| 20 | Concentración | `m_concentracion` | Habilidad | Poco común | Magia | ✅ |
| 21 | Envolverse en Llamas | `mg_envolverse_en_llamas` | Habilidad | Poco común | Magia | ✅ |
| 22 | Hechizo Menor | `m_hechizo_menor` | Ataque | Poco común | Magia | ✅ |
| 23 | Llamarada | `mg_llamarada` | Ataque | Poco común | Acero | ✅ |
| 24 | Muro de Maná | `e_muro_de_mana` | Habilidad | Poco común | Escudo | ✅ |
| 25 | Ola | `mg_ola` | Ataque | Poco común | Acero | ✅ |
| 26 | Piel de Granito | `mg_piel_granito` | Poder | Poco común | Escudo | ✅ |
| 27 | Runa Trampa | `mg_runa_trampa` | Habilidad | Poco común | Magia | ✅ |
| 28 | Vaivén | `mg_vaiven` | Ataque | Poco común | Acero | ✅ |
| 29 | Vapor Hirviente | `mg_vapor_hirviente` | Ataque | Poco común | Acero | ✅ |
| 30 | Arremetida | `a_arremetida` | Ataque | Rara | Acero | ✅ |
| 31 | Avivar | `mg_avivar` | Habilidad | Rara | Magia | ✅ |
| 32 | Barrera Mágica | `m_barrera_magica` | Habilidad | Rara | Magia | ✅ |
| 33 | Bolsillo Dimensional | `mg_bolsillo_dimensional` | Habilidad | Rara | Magia | ✅ |
| 34 | Capa de Hierro | `e_capa_hierro` | Habilidad | Rara | Escudo | ✅ |
| 35 | Corriente Ascendente | `mg_corriente` | Habilidad | Rara | Magia | ✅ |
| 36 | Desbordar | `mg_desbordar` | Ataque | Rara | Acero | ✅ |
| 37 | Diluvio | `mg_diluvio` | Ataque | Rara | Acero | ✅ |
| 38 | Embestida | `a_embestida` | Ataque | Rara | Acero | ✅ |
| 39 | Familiar de Ceniza | `mg_familiar_de_ceniza` | Poder | Rara | Magia | ✅ |
| 40 | Ojo del Huracán | `mg_ojo_huracan` | Poder | Rara | Magia | ✅ |
| 41 | Rayo | `m_rayo` | Ataque | Rara | Magia | ✅ |
| 42 | Remolino | `mg_remolino` | Habilidad | Rara | Magia | ✅ |
| 43 | Terremoto | `mg_terremoto` | Ataque | Rara | Acero | ✅ |
| 44 | Avalancha | `mg_avalancha` | Ataque | Épica | Épico | ✅ |
| 45 | Catalizador | `mg_catalizador` | Habilidad | Épica | Magia | ✅ |
| 46 | Combustión | `mg_combustion` | Ataque | Épica | Épico | ✅ |
| 47 | Corazón Ígneo | `mg_corazon_igneo` | Poder | Épica | Épico | ✅ |
| 48 | Furia | `a_furia` | Ataque | Épica | Acero | ✅ |
| 49 | Intercambio Astral | `mg_intercambio_astral` | Habilidad | Épica | Magia | ✅ |
| 50 | Archimago | `mg_archimago` | Poder | Legendaria | Épico | ✅ |
| 51 | Convergencia | `mg_convergencia` | Ataque | Legendaria | Épico | ✅ |
| 52 | Descarga | `ep_descarga` | Ataque | Legendaria | Épico | ✅ |
| 53 | Escudo Arcano | `ep_escudo_arcano` | Habilidad | Legendaria | Épico | ✅ |
| 54 | Libro de Monstruos | `mg_libro_de_monstruos` | Habilidad | Legendaria | Épico | ✅ |
| 55 | Tormenta | `ep_tormenta` | Ataque | Legendaria | Épico | ✅ |
| 56 | Volver Atrás | `mg_volver_atras` | Habilidad | Legendaria | Épico | ✅ |

## Pícara (79 / 79 animadas)

| # | Carta | Id | Tipo | Rareza | Origen | Animada |
|---|---|---|---|---|---|---|
| 1 | Esquiva | `esquiva_base` | Habilidad | Común | Inicial | ✅ |
| 2 | Finta | `finta_base` | Ataque | Común | Inicial | ✅ |
| 3 | Puñalada | `punalada_base` | Ataque | Común | Inicial | ✅ |
| 4 | Abrir la Guardia | `r_abrir_la_guardia` | Ataque | Común | Acero | ✅ |
| 5 | Afilar | `r_afilar` | Habilidad | Común | Magia | ✅ |
| 6 | Carta Trampa | `r_carta_trampa` | Ataque | Común | Acero | ✅ |
| 7 | Carterista | `r_carterista` | Habilidad | Común | Magia | ✅ |
| 8 | Chatarra | `r_chatarra` | Habilidad | Común | Magia | ✅ |
| 9 | Corte y Guardia | `r_corte_y_guardia` | Ataque | Común | Acero | ✅ |
| 10 | Cuchillada Errante | `r_cuchillada_errante` | Ataque | Común | Acero | ✅ |
| 11 | Deshacerse | `r_deshacerse` | Habilidad | Común | Escudo | ✅ |
| 12 | Finta Doble | `r_finta_doble` | Habilidad | Común | Escudo | ✅ |
| 13 | Lanzar la Daga | `r_lanzar_la_daga` | Ataque | Común | Acero | ✅ |
| 14 | Lluvia de Dagas | `r_lluvia_de_dagas` | Ataque | Común | Acero | ✅ |
| 15 | Mano Izquierda | `r_mano_izquierda` | Ataque | Común | Acero | ✅ |
| 16 | Marcar Objetivo | `r_marcar_objetivo` | Habilidad | Común | Magia | ✅ |
| 17 | Paso Atrás | `r_paso_atras` | Habilidad | Común | Escudo | ✅ |
| 18 | Pinchazo | `r_pinchazo` | Ataque | Común | Acero | ✅ |
| 19 | Quiebro | `r_quiebro` | Habilidad | Común | Escudo | ✅ |
| 20 | Rodar | `r_rodar` | Habilidad | Común | Escudo | ✅ |
| 21 | Tajo Veloz | `r_tajo_veloz` | Ataque | Común | Acero | ✅ |
| 22 | Tirar y Cortar | `r_tirar_y_cortar` | Ataque | Común | Acero | ✅ |
| 23 | Agilidad | `e_agilidad` | Habilidad | Poco común | Escudo | ✅ |
| 24 | Cambiazo | `r_cambiazo` | Habilidad | Poco común | Escudo | ✅ |
| 25 | Contraataque | `r_contraataque` | Habilidad | Poco común | Escudo | ✅ |
| 26 | Corte Rápido | `a_corte_rapido` | Ataque | Poco común | Acero | ✅ |
| 27 | Escudo Reactivo | `e_escudo_reactivo` | Habilidad | Poco común | Escudo | ✅ |
| 28 | Farol | `r_farol` | Habilidad | Poco común | Magia | ✅ |
| 29 | Golpe Desesperado | `r_golpe_desesperado` | Ataque | Poco común | Acero | ✅ |
| 30 | Golpe de Gracia | `r_golpe_de_gracia` | Ataque | Poco común | Acero | ✅ |
| 31 | Guardia Evasiva | `r_guardia_evasiva` | Habilidad | Poco común | Escudo | ✅ |
| 32 | Hoja Envenenada | `r_hoja_envenenada` | Habilidad | Poco común | Magia | ✅ |
| 33 | Instinto | `a_instinto` | Ataque | Poco común | Acero | ✅ |
| 34 | Juego de Manos | `r_juego_de_manos` | Habilidad | Poco común | Magia | ✅ |
| 35 | Manto Raído | `r_manto_raido` | Habilidad | Poco común | Escudo | ✅ |
| 36 | Muro de Humo | `r_muro_de_humo` | Habilidad | Poco común | Escudo | ✅ |
| 37 | Puñalada Trapera | `r_punalada_trapera` | Ataque | Poco común | Acero | ✅ |
| 38 | Reflejos | `r_reflejos` | Poder | Poco común | Magia | ✅ |
| 39 | Señuelo | `r_senuelo` | Habilidad | Poco común | Escudo | ✅ |
| 40 | Sombra Esquiva | `r_sombra_esquiva` | Habilidad | Poco común | Escudo | ✅ |
| 41 | Tajo | `a_tajo` | Ataque | Poco común | Acero | ✅ |
| 42 | Veneno | `m_veneno` | Habilidad | Poco común | Magia | ✅ |
| 43 | Capa de Sombras | `r_capa_de_sombras` | Habilidad | Rara | Escudo | ✅ |
| 44 | Contagio | `r_contagio` | Habilidad | Rara | Magia | ✅ |
| 45 | Corte Afortunado | `r_corte_afortunado` | Ataque | Rara | Acero | ✅ |
| 46 | Dagas Ocultas | `r_dagas_ocultas` | Habilidad | Rara | Magia | ✅ |
| 47 | Desenvainar | `r_desenvainar` | Habilidad | Rara | Magia | ✅ |
| 48 | Desvalijar | `r_desvalijar` | Ataque | Rara | Acero | ✅ |
| 49 | Hacerse la Muerta | `r_hacerse_la_muerta` | Habilidad | Rara | Escudo | ✅ |
| 50 | Hoja Única | `r_hoja_unica` | Ataque | Rara | Acero | ✅ |
| 51 | Manos Largas | `r_manos_largas` | Habilidad | Rara | Magia | ✅ |
| 52 | Rebuscar | `r_rebuscar` | Habilidad | Rara | Magia | ✅ |
| 53 | Ráfaga de Cortes | `r_rafaga_de_cortes` | Ataque | Rara | Acero | ✅ |
| 54 | Tirar los Dados | `r_tirar_los_dados` | Habilidad | Rara | Magia | ✅ |
| 55 | Torbellino | `m_torbellino` | Ataque | Rara | Magia | ✅ |
| 56 | Toxina Madura | `r_toxina_madura` | Habilidad | Rara | Magia | ✅ |
| 57 | Vaciar Bolsillos | `r_vaciar_bolsillos` | Habilidad | Rara | Magia | ✅ |
| 58 | Abanico de Cuchillas | `r_abanico_de_cuchillas` | Ataque | Épica | Acero | ✅ |
| 59 | Astucia | `r_astucia` | Habilidad | Épica | Magia | ✅ |
| 60 | Danza de Sombras | `r_danza_de_sombras` | Poder | Épica | Magia | ✅ |
| 61 | Estilo Propio | `r_estilo_propio` | Habilidad | Épica | Escudo | ✅ |
| 62 | Estocada Oportuna | `r_estocada_oportuna` | Ataque | Épica | Acero | ✅ |
| 63 | Fortuna Audaz | `r_fortuna_audaz` | Poder | Épica | Épico | ✅ |
| 64 | Huella Fantasma | `r_huella_fantasma` | Poder | Épica | Épico | ✅ |
| 65 | Maestra de Dagas | `r_maestra_de_dagas` | Poder | Épica | Épico | ✅ |
| 66 | Número Trece | `r_numero_trece` | Poder | Épica | Épico | ✅ |
| 67 | Preparación | `r_preparacion` | Habilidad | Épica | Magia | ✅ |
| 68 | Rapiña | `r_rapina` | Poder | Épica | Épico | ✅ |
| 69 | Sombra Gemela | `r_sombra_gemela` | Poder | Épica | Épico | ✅ |
| 70 | Asesina | `r_asesina` | Poder | Legendaria | Épico | ✅ |
| 71 | Cadena Perfecta | `r_cadena_perfecta` | Poder | Legendaria | Épico | ✅ |
| 72 | Identidad Falsa | `r_identidad_falsa` | Habilidad | Legendaria | Épico | ✅ |
| 73 | Lluvia de Golpes | `ep_lluvia_de_golpes` | Ataque | Legendaria | Épico | ✅ |
| 74 | Mazo Impecable | `ep_mazo_impecable` | Ataque | Legendaria | Épico | ✅ |
| 75 | Mil Cortes | `r_mil_cortes` | Ataque | Legendaria | Épico | ✅ |
| 76 | Nada que Perder | `r_nada_que_perder` | Poder | Legendaria | Épico | ✅ |
| 77 | Ritmo Letal | `r_ritmo_letal` | Poder | Legendaria | Épico | ✅ |
| 78 | Tormenta de Acero | `r_tormenta_de_acero` | Poder | Legendaria | Épico | ✅ |
| 79 | Tormenta de Veneno | `ep_tormenta_veneno` | Habilidad | Legendaria | Épico | ✅ |

## Neutral (25 / 25 animadas)

| # | Carta | Id | Tipo | Rareza | Origen | Animada |
|---|---|---|---|---|---|---|
| 1 | Parada | `e_parada` | Habilidad | Común | Escudo | ✅ |
| 2 | Puñetazo | `a_punio` | Ataque | Común | Acero | ✅ |
| 3 | Visión | `m_vision` | Habilidad | Común | Magia | ✅ |
| 4 | Absorción | `m_absorcion` | Habilidad | Poco común | Magia | ✅ |
| 5 | Escudo Sólido | `e_escudo_solido` | Habilidad | Poco común | Escudo | ✅ |
| 6 | Golpe Férreo | `a_golpe_ferreo` | Ataque | Poco común | Acero | ✅ |
| 7 | Guardia Sólida | `e_guardia_solida` | Habilidad | Poco común | Escudo | ✅ |
| 8 | Impulso | `m_impulso` | Habilidad | Poco común | Magia | ✅ |
| 9 | Patada | `a_patada` | Ataque | Poco común | Acero | ✅ |
| 10 | Retribución | `e_retribucion` | Habilidad | Poco común | Escudo | ✅ |
| 11 | Semilla Dormida | `m_semilla_dormida` | Habilidad | Poco común | Escudo | ✅ |
| 12 | Talismán Cosido | `m_talisman_cosido` | Habilidad | Poco común | Magia | ✅ |
| 13 | Último Cartucho | `a_ultimo_cartucho` | Ataque | Poco común | Acero | ✅ |
| 14 | Comodín | `m_comodin` | Habilidad | Rara | Magia | ✅ |
| 15 | Dado del Destino | `m_dado_del_destino` | Habilidad | Rara | Magia | ✅ |
| 16 | Fortaleza | `e_fortaleza` | Habilidad | Rara | Escudo | ✅ |
| 17 | Golpe Justo | `a_golpe_justo` | Ataque | Rara | Acero | ✅ |
| 18 | Soborno | `a_soborno` | Ataque | Rara | Acero | ✅ |
| 19 | Tregua | `e_tregua` | Habilidad | Rara | Escudo | ✅ |
| 20 | Baño de Oro | `m_bano_de_oro` | Habilidad | Épica | Magia | ✅ |
| 21 | Carta de Despedida | `m_carta_de_despedida` | Habilidad | Épica | Épico | ✅ |
| 22 | Herencia Maldita | `m_herencia_maldita` | Habilidad | Épica | Magia | ✅ |
| 23 | Golpe Mortal | `ep_golpe_mortal` | Ataque | Legendaria | Épico | ✅ |
| 24 | Poder Oculto | `ep_poder_oculto` | Habilidad | Legendaria | Épico | ✅ |
| 25 | Turno Robado | `m_turno_robado` | Habilidad | Legendaria | Épico | ✅ |

## Estados y fichas (4 / 4 animadas)

Cartas que meten los enemigos (Espora, Moho, Herida) o que crean otras cartas (Daga Oculta).

| # | Carta | Id | Tipo | Rareza | Origen | Animada |
|---|---|---|---|---|---|---|
| 1 | Daga Oculta | `t_daga_oculta` | Ataque | Común | — | ✅ |
| 2 | Espora | `status_espora` | Estado | Común | — | ✅ |
| 3 | Herida | `status_herida` | Estado | Común | — | ✅ |
| 4 | Moho | `status_moho` | Estado | Común | — | ✅ |
