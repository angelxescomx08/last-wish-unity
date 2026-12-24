# Ilustraciones animadas de las cartas

> Generado por `Tools/VfxLab/card_art_status.py` a partir de `Assets/Resources/Game/Data/cards.json` y `Assets/Resources/Game/Cards/Anim/anim.json`. No editar a mano: tras exportar animaciones nuevas con `python Tools/VfxLab/export_game_card_art.py`, ejecutar `python Tools/VfxLab/card_art_status.py` (`--check` comprueba que está al día).

Cada ilustración animada mide 88×64 a 12 fps (24 fotogramas, bucle sin costura) con capa emisiva y sigue `docs/art-style.md`. Se hacen por orden: primero las cartas iniciales de cada héroe, luego las del botín. Las que no tienen animación muestran su ilustración fija (`Cards/Art`).

## Resumen

| Clase | Animadas | Iniciales animadas |
|---|---|---|
| Guerrera | 92 / 92 | 3 / 3 |
| Mago | 92 / 92 | 3 / 3 |
| Pícara | 92 / 92 | 3 / 3 |
| Neutral | 48 / 48 | — |
| Estados y fichas | 12 / 12 | — |
| **Total** | **336 / 336** | |

Ilustración fija: 178 / 336 cartas. Las demás usan un fotograma de su animación.

## Guerrera (92 / 92 animadas)

| # | Carta | Id | Tipo | Rareza | Origen | Animada |
|---|---|---|---|---|---|---|
| 1 | Bloqueo | `bloqueo_base` | Habilidad | Común | Inicial | ✅ |
| 2 | Espadazo | `espadazo_base` | Ataque | Común | Inicial | ✅ |
| 3 | Guardia Férrea | `guardia_ferrea_base` | Habilidad | Común | Inicial | ✅ |
| 4 | Cerrar la Guardia | `wr_cerrar_la_guardia` | Habilidad | Común | Escudo | ✅ |
| 5 | Contener el Brazo | `wr_contener_el_brazo` | Habilidad | Común | Acero | ✅ |
| 6 | Corte Sangriento | `wr_corte_sangriento` | Ataque | Común | Acero | ✅ |
| 7 | Embate Firme | `wr_embate_firme` | Ataque | Común | Acero | ✅ |
| 8 | Escudo de Sangre | `wr_escudo_sangre` | Habilidad | Común | Escudo | ✅ |
| 9 | Golpe Doble | `wr_golpe_doble` | Ataque | Común | Acero | ✅ |
| 10 | Golpe Imprudente | `wr_golpe_imprudente` | Ataque | Común | Acero | ✅ |
| 11 | Hacha de Verdugo | `wr_hacha_de_verdugo` | WEAPON | Común | Acero | ✅ |
| 12 | Herida Abierta | `wr_herida_abierta` | Habilidad | Común | Magia | ✅ |
| 13 | Lanza Larga | `wr_lanza_larga` | WEAPON | Común | Acero | ✅ |
| 14 | Llamar a Filas | `wr_llamar_a_filas` | Habilidad | Común | Escudo | ✅ |
| 15 | Muro de Acero | `wr_muro_acero` | Habilidad | Común | Escudo | ✅ |
| 16 | Postura Firme | `wr_postura_firme` | Habilidad | Común | Escudo | ✅ |
| 17 | Provocar | `wr_provocar` | Habilidad | Común | Escudo | ✅ |
| 18 | Tajo Brutal | `wr_tajo_brutal` | Ataque | Común | Acero | ✅ |
| 19 | Vendaje | `wr_vendaje` | Habilidad | Común | Magia | ✅ |
| 20 | Aferrarse a la Vida | `wr_aferrarse_a_la_vida` | Habilidad | Poco común | Escudo | ✅ |
| 21 | Armadura Hecha Añicos | `wr_armadura_hecha_anicos` | Ataque | Poco común | Acero | ✅ |
| 22 | Contrapeso | `wr_contrapeso` | Habilidad | Poco común | Escudo | ✅ |
| 23 | Costuras | `wr_costuras` | Habilidad | Poco común | Escudo | ✅ |
| 24 | Fortaleza Interior | `wr_fortaleza_interior` | Poder | Poco común | Magia | ✅ |
| 25 | Grito de Batalla | `wr_grito_batalla` | Habilidad | Poco común | Magia | ✅ |
| 26 | Grito de Guerra | `m_grito_de_guerra` | Habilidad | Poco común | Magia | ✅ |
| 27 | Hachazo Temerario | `wr_hachazo_temerario` | Ataque | Poco común | Acero | ✅ |
| 28 | Juramento de Sangre | `wr_juramento_de_sangre` | Habilidad | Poco común | Magia | ✅ |
| 29 | Mangual | `wr_mangual` | WEAPON | Poco común | Acero | ✅ |
| 30 | Muro de Escudos | `wr_muro_de_escudos` | Habilidad | Poco común | Escudo | ✅ |
| 31 | Ojo por Ojo | `wr_ojo_por_ojo` | Ataque | Poco común | Acero | ✅ |
| 32 | Puño de Hierro | `wr_puno_hierro` | Ataque | Poco común | Acero | ✅ |
| 33 | Respiro | `wr_respiro` | Habilidad | Poco común | Escudo | ✅ |
| 34 | Rugido | `wr_rugido` | Habilidad | Poco común | Magia | ✅ |
| 35 | Sangre Hirviente | `wr_sangre_hirviente` | Poder | Poco común | Magia | ✅ |
| 36 | Sangría | `wr_sangria` | Habilidad | Poco común | Magia | ✅ |
| 37 | Sed de Batalla | `wr_sed_batalla` | Ataque | Poco común | Acero | ✅ |
| 38 | Soltar el Golpe | `wr_soltar_el_golpe` | Ataque | Poco común | Acero | ✅ |
| 39 | Tragarse el Dolor | `wr_tragarse_el_dolor` | Habilidad | Poco común | Magia | ✅ |
| 40 | Cambiar de Arma | `wr_cambiar_de_arma` | Habilidad | Rara | Acero | ✅ |
| 41 | Conjuro de Combate | `m_conjuro` | Ataque | Rara | Magia | ✅ |
| 42 | Coraza Viva | `wr_coraza_viva` | Habilidad | Rara | Escudo | ✅ |
| 43 | Deuda de Sangre | `wr_deuda_de_sangre` | Habilidad | Rara | Magia | ✅ |
| 44 | Dolor Compartido | `wr_dolor_compartido` | Habilidad | Rara | Magia | ✅ |
| 45 | Duelo a Muerte | `wr_duelo_a_muerte` | Habilidad | Rara | Escudo | ✅ |
| 46 | Forjar en Combate | `wr_forjar_en_combate` | Habilidad | Rara | Acero | ✅ |
| 47 | Golpe Pesado | `a_golpe_pesado` | Ataque | Rara | Acero | ✅ |
| 48 | Golpe Total | `a_golpe_total` | Ataque | Rara | Acero | ✅ |
| 49 | Golpe de Escudo | `wr_golpe_escudo` | Ataque | Rara | Acero | ✅ |
| 50 | Guadaña | `wr_guadana` | WEAPON | Rara | Acero | ✅ |
| 51 | Herida que no Cierra | `wr_herida_que_no_cierra` | Habilidad | Rara | Magia | ✅ |
| 52 | Hierro en Bruto | `wr_hierro_en_bruto` | Ataque | Rara | Acero | ✅ |
| 53 | Hoja Sedienta | `wr_hoja_sedienta` | Ataque | Rara | Acero | ✅ |
| 54 | Martillo Sísmico | `wr_martillo_sismico` | Ataque | Rara | Acero | ✅ |
| 55 | Orgullo de Cicatrices | `wr_orgullo_de_cicatrices` | Poder | Rara | Magia | ✅ |
| 56 | Pacto de Hierro | `wr_pacto_hierro` | Habilidad | Rara | Magia | ✅ |
| 57 | Regeneración | `wr_regeneracion` | Poder | Rara | Magia | ✅ |
| 58 | Represalia | `wr_represalia` | Ataque | Rara | Acero | ✅ |
| 59 | Sacrificio | `wr_sacrificio` | Ataque | Rara | Acero | ✅ |
| 60 | Segunda Piel | `wr_segunda_piel` | Poder | Rara | Escudo | ✅ |
| 61 | Torbellino de Acero | `wr_torbellino_acero` | Ataque | Rara | Acero | ✅ |
| 62 | Torre | `e_torre` | Habilidad | Rara | Escudo | ✅ |
| 63 | Transfusión | `wr_transfusion` | Habilidad | Rara | Magia | ✅ |
| 64 | ¡A la Carga! | `wr_a_la_carga` | Ataque | Rara | Acero | ✅ |
| 65 | Aguantar la Respiración | `wr_aguantar_la_respiracion` | Poder | Épica | Magia | ✅ |
| 66 | Al Borde del Abismo | `wr_al_borde_del_abismo` | Ataque | Épica | Acero | ✅ |
| 67 | Baluarte | `e_baluarte` | Habilidad | Épica | Escudo | ✅ |
| 68 | Despertar del Coloso | `wr_despertar_del_coloso` | Ataque | Épica | Acero | ✅ |
| 69 | Dolor Útil | `wr_dolor_util` | Poder | Épica | Épico | ✅ |
| 70 | Estandarte Clavado | `wr_estandarte_clavado` | Habilidad | Épica | Escudo | ✅ |
| 71 | Furia Desatada | `wr_furia_desatada` | Ataque | Épica | Épico | ✅ |
| 72 | Gran Golpe | `a_gran_golpe` | Ataque | Épica | Acero | ✅ |
| 73 | Gran Muralla | `e_gran_muralla` | Habilidad | Épica | Escudo | ✅ |
| 74 | Ira Carmesí | `wr_ira_carmesi` | Ataque | Épica | Épico | ✅ |
| 75 | Lección de Dolor | `wr_leccion_de_dolor` | Poder | Épica | Épico | ✅ |
| 76 | Piel de Acero | `wr_piel_acero` | Poder | Épica | Épico | ✅ |
| 77 | Romper el Límite | `wr_romper_el_limite` | Habilidad | Épica | Magia | ✅ |
| 78 | Verdugo Impaciente | `wr_verdugo_impaciente` | Ataque | Épica | Acero | ✅ |
| 79 | Bastión | `ep_bastion` | Habilidad | Legendaria | Épico | ✅ |
| 80 | Berserker | `wr_berserker` | Poder | Legendaria | Épico | ✅ |
| 81 | Doblar Escudo | `wr_doblar_escudo` | Habilidad | Legendaria | Épico | ✅ |
| 82 | Ejecución | `ep_ejecucion` | Ataque | Legendaria | Épico | ✅ |
| 83 | El Martirio | `wr_el_martirio` | Ataque | Legendaria | Acero | ✅ |
| 84 | Escudo Impenetrable | `ep_escudo_impenet` | Habilidad | Legendaria | Épico | ✅ |
| 85 | Golpe Vampírico | `wr_golpe_vampirico` | Ataque | Legendaria | Épico | ✅ |
| 86 | Golpe del Juicio | `wr_golpe_del_juicio` | Ataque | Legendaria | Épico | ✅ |
| 87 | La Última Reina | `wr_la_ultima_reina` | Poder | Legendaria | Épico | ✅ |
| 88 | Maestra de Armas | `wr_maestra_de_armas` | Poder | Legendaria | Épico | ✅ |
| 89 | Moneda de Sangre | `wr_moneda_de_sangre` | Poder | Legendaria | Épico | ✅ |
| 90 | Muralla Infranqueable | `wr_muralla_infranqueable` | Habilidad | Legendaria | Épico | ✅ |
| 91 | Sin Armadura | `wr_sin_armadura` | Poder | Legendaria | Épico | ✅ |
| 92 | Voluntad de Hierro | `wr_voluntad_hierro` | Poder | Legendaria | Épico | ✅ |

## Mago (92 / 92 animadas)

| # | Carta | Id | Tipo | Rareza | Origen | Animada |
|---|---|---|---|---|---|---|
| 1 | Chispa Ígnea | `chispa_ignea_base` | Ataque | Común | Inicial | ✅ |
| 2 | Proyectil Arcano | `proyectil_base` | Ataque | Común | Inicial | ✅ |
| 3 | Égida | `egida_base` | Habilidad | Común | Inicial | ✅ |
| 4 | Bola de Fuego | `mg_bola_fuego` | Ataque | Común | Acero | ✅ |
| 5 | Brisa | `mg_brisa` | Habilidad | Común | Magia | ✅ |
| 6 | Carta al Futuro | `mg_carta_al_futuro` | Habilidad | Común | Magia | ✅ |
| 7 | Chispa | `m_chispa` | Ataque | Común | Magia | ✅ |
| 8 | Chispa Arcana | `mg_chispa_arcana` | Ataque | Común | Acero | ✅ |
| 9 | Cometa Lejano | `mg_cometa_lejano` | Ataque | Común | Magia | ✅ |
| 10 | Escudo de Mañana | `mg_escudo_de_manana` | Habilidad | Común | Escudo | ✅ |
| 11 | Fiado | `mg_fiado` | Habilidad | Común | Magia | ✅ |
| 12 | Gota | `mg_gota` | Ataque | Común | Acero | ✅ |
| 13 | Grieta | `mg_grieta` | Ataque | Común | Acero | ✅ |
| 14 | Lengua de Fuego | `mg_lengua_fuego` | Ataque | Común | Acero | ✅ |
| 15 | Marea | `mg_marea` | Habilidad | Común | Escudo | ✅ |
| 16 | Muro de Roca | `mg_muro_roca` | Habilidad | Común | Escudo | ✅ |
| 17 | Picahielo | `mg_picahielo` | Ataque | Común | Acero | ✅ |
| 18 | Piedra | `mg_piedra` | Ataque | Común | Acero | ✅ |
| 19 | Rosa de los Vientos | `mg_rosa_de_los_vientos` | Habilidad | Común | Magia | ✅ |
| 20 | Ráfaga | `mg_rafaga` | Ataque | Común | Acero | ✅ |
| 21 | Tinta Elemental | `mg_tinta_elemental` | Habilidad | Común | Magia | ✅ |
| 22 | Tinta Roja | `mg_tinta_roja` | Habilidad | Común | Acero | ✅ |
| 23 | Visión del Caos | `m_vision_del_caos` | Habilidad | Común | Magia | ✅ |
| 24 | Adelantar el Reloj | `mg_adelantar_el_reloj` | Habilidad | Poco común | Magia | ✅ |
| 25 | Burbuja | `mg_burbuja` | Habilidad | Poco común | Escudo | ✅ |
| 26 | Cadena Arcana | `mg_cadena_arcana` | Habilidad | Poco común | Magia | ✅ |
| 27 | Ciclón | `mg_ciclon` | Ataque | Poco común | Acero | ✅ |
| 28 | Concentración | `m_concentracion` | Habilidad | Poco común | Magia | ✅ |
| 29 | Envolverse en Llamas | `mg_envolverse_en_llamas` | Habilidad | Poco común | Magia | ✅ |
| 30 | Estalactita | `mg_estalactita` | Ataque | Poco común | Acero | ✅ |
| 31 | Hechizo Menor | `m_hechizo_menor` | Ataque | Poco común | Magia | ✅ |
| 32 | Hechizo Roto | `mg_hechizo_roto` | Habilidad | Poco común | Magia | ✅ |
| 33 | Intereses | `mg_intereses` | Ataque | Poco común | Acero | ✅ |
| 34 | Llamarada | `mg_llamarada` | Ataque | Poco común | Acero | ✅ |
| 35 | Meteoro Perezoso | `mg_meteoro_perezoso` | Ataque | Poco común | Acero | ✅ |
| 36 | Muro de Maná | `e_muro_de_mana` | Habilidad | Poco común | Escudo | ✅ |
| 37 | Ola | `mg_ola` | Ataque | Poco común | Acero | ✅ |
| 38 | Piel de Granito | `mg_piel_granito` | Poder | Poco común | Escudo | ✅ |
| 39 | Quinto Elemento | `mg_quinto_elemento` | Habilidad | Poco común | Magia | ✅ |
| 40 | Runa Trampa | `mg_runa_trampa` | Habilidad | Poco común | Magia | ✅ |
| 41 | Tinta de Plata | `mg_tinta_de_plata` | Habilidad | Poco común | Magia | ✅ |
| 42 | Vaivén | `mg_vaiven` | Ataque | Poco común | Acero | ✅ |
| 43 | Vapor Hirviente | `mg_vapor_hirviente` | Ataque | Poco común | Acero | ✅ |
| 44 | Arremetida | `a_arremetida` | Ataque | Rara | Acero | ✅ |
| 45 | Avivar | `mg_avivar` | Habilidad | Rara | Magia | ✅ |
| 46 | Barrera Mágica | `m_barrera_magica` | Habilidad | Rara | Magia | ✅ |
| 47 | Bolsillo Dimensional | `mg_bolsillo_dimensional` | Habilidad | Rara | Magia | ✅ |
| 48 | Capa de Hierro | `e_capa_hierro` | Habilidad | Rara | Escudo | ✅ |
| 49 | Corriente Ascendente | `mg_corriente` | Habilidad | Rara | Magia | ✅ |
| 50 | Desbordar | `mg_desbordar` | Ataque | Rara | Acero | ✅ |
| 51 | Diluvio | `mg_diluvio` | Ataque | Rara | Acero | ✅ |
| 52 | Embalse Arcano | `mg_embalse_arcano` | Poder | Rara | Magia | ✅ |
| 53 | Embestida | `a_embestida` | Ataque | Rara | Acero | ✅ |
| 54 | Espiral Arcana | `mg_espiral_arcana` | Ataque | Rara | Acero | ✅ |
| 55 | Familiar de Ceniza | `mg_familiar_de_ceniza` | Poder | Rara | Magia | ✅ |
| 56 | Hacer Añicos | `mg_hacer_anicos` | Ataque | Rara | Acero | ✅ |
| 57 | Huevo de Dragón | `mg_huevo_de_dragon` | Habilidad | Rara | Magia | ✅ |
| 58 | Números Rojos | `mg_numeros_rojos` | Poder | Rara | Magia | ✅ |
| 59 | Ojo del Huracán | `mg_ojo_huracan` | Poder | Rara | Magia | ✅ |
| 60 | Polimorfia | `mg_polimorfia` | Habilidad | Rara | Magia | ✅ |
| 61 | Página en Blanco | `mg_pagina_en_blanco` | Ataque | Rara | Magia | ✅ |
| 62 | Rayo | `m_rayo` | Ataque | Rara | Magia | ✅ |
| 63 | Remolino | `mg_remolino` | Habilidad | Rara | Magia | ✅ |
| 64 | Terremoto | `mg_terremoto` | Ataque | Rara | Acero | ✅ |
| 65 | Tinta Invisible | `mg_tinta_invisible` | Habilidad | Rara | Magia | ✅ |
| 66 | Avalancha | `mg_avalancha` | Ataque | Épica | Épico | ✅ |
| 67 | Cataclismo Perfecto | `mg_cataclismo_perfecto` | Ataque | Épica | Acero | ✅ |
| 68 | Catalizador | `mg_catalizador` | Habilidad | Épica | Magia | ✅ |
| 69 | Cita Doble | `mg_cita_doble` | Habilidad | Épica | Magia | ✅ |
| 70 | Combustión | `mg_combustion` | Ataque | Épica | Épico | ✅ |
| 71 | Corazón Ígneo | `mg_corazon_igneo` | Poder | Épica | Épico | ✅ |
| 72 | Embargo | `mg_embargo` | Habilidad | Épica | Acero | ✅ |
| 73 | Furia | `a_furia` | Ataque | Épica | Acero | ✅ |
| 74 | Intercambio Astral | `mg_intercambio_astral` | Habilidad | Épica | Magia | ✅ |
| 75 | Números Locos | `mg_numeros_locos` | Habilidad | Épica | Magia | ✅ |
| 76 | Tinta de Eco | `mg_tinta_de_eco` | Habilidad | Épica | Épico | ✅ |
| 77 | Ventisca Eterna | `mg_ventisca_eterna` | Poder | Épica | Magia | ✅ |
| 78 | Archimago | `mg_archimago` | Poder | Legendaria | Épico | ✅ |
| 79 | Bancarrota | `mg_bancarrota` | Poder | Legendaria | Épico | ✅ |
| 80 | Convergencia | `mg_convergencia` | Ataque | Legendaria | Épico | ✅ |
| 81 | Descarga | `ep_descarga` | Ataque | Legendaria | Épico | ✅ |
| 82 | Déjà Vu | `mg_deja_vu` | Habilidad | Legendaria | Épico | ✅ |
| 83 | El Día Señalado | `mg_el_dia_senalado` | Poder | Legendaria | Épico | ✅ |
| 84 | Era Glacial | `mg_era_glacial` | Poder | Legendaria | Épico | ✅ |
| 85 | Escudo Arcano | `ep_escudo_arcano` | Habilidad | Legendaria | Épico | ✅ |
| 86 | Gran Conjunción | `mg_gran_conjuncion` | Poder | Legendaria | Épico | ✅ |
| 87 | Grimorio Viviente | `mg_grimorio_viviente` | Poder | Legendaria | Épico | ✅ |
| 88 | Libro de Monstruos | `mg_libro_de_monstruos` | Habilidad | Legendaria | Épico | ✅ |
| 89 | Magia Salvaje | `mg_magia_salvaje` | Poder | Legendaria | Épico | ✅ |
| 90 | Supernova | `mg_supernova` | Ataque | Legendaria | Acero | ✅ |
| 91 | Tormenta | `ep_tormenta` | Ataque | Legendaria | Épico | ✅ |
| 92 | Volver Atrás | `mg_volver_atras` | Habilidad | Legendaria | Épico | ✅ |

## Pícara (92 / 92 animadas)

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
| 9 | Copia Barata | `r_copia_barata` | Habilidad | Común | Magia | ✅ |
| 10 | Corte y Guardia | `r_corte_y_guardia` | Ataque | Común | Acero | ✅ |
| 11 | Cuchillada Errante | `r_cuchillada_errante` | Ataque | Común | Acero | ✅ |
| 12 | Deshacerse | `r_deshacerse` | Habilidad | Común | Escudo | ✅ |
| 13 | Finta Doble | `r_finta_doble` | Habilidad | Común | Escudo | ✅ |
| 14 | Lanzar la Daga | `r_lanzar_la_daga` | Ataque | Común | Acero | ✅ |
| 15 | Lluvia de Dagas | `r_lluvia_de_dagas` | Ataque | Común | Acero | ✅ |
| 16 | Mano Izquierda | `r_mano_izquierda` | Ataque | Común | Acero | ✅ |
| 17 | Marcar Objetivo | `r_marcar_objetivo` | Habilidad | Común | Magia | ✅ |
| 18 | Paso Atrás | `r_paso_atras` | Habilidad | Común | Escudo | ✅ |
| 19 | Pinchazo | `r_pinchazo` | Ataque | Común | Acero | ✅ |
| 20 | Quiebro | `r_quiebro` | Habilidad | Común | Escudo | ✅ |
| 21 | Rodar | `r_rodar` | Habilidad | Común | Escudo | ✅ |
| 22 | Tajo Veloz | `r_tajo_veloz` | Ataque | Común | Acero | ✅ |
| 23 | Tirar y Cortar | `r_tirar_y_cortar` | Ataque | Común | Acero | ✅ |
| 24 | Agilidad | `e_agilidad` | Habilidad | Poco común | Escudo | ✅ |
| 25 | Cambiazo | `r_cambiazo` | Habilidad | Poco común | Escudo | ✅ |
| 26 | Contraataque | `r_contraataque` | Habilidad | Poco común | Escudo | ✅ |
| 27 | Cortar la Baraja | `r_cortar_la_baraja` | Habilidad | Poco común | Magia | ✅ |
| 28 | Corte Rápido | `a_corte_rapido` | Ataque | Poco común | Acero | ✅ |
| 29 | Escudo Reactivo | `e_escudo_reactivo` | Habilidad | Poco común | Escudo | ✅ |
| 30 | Farol | `r_farol` | Habilidad | Poco común | Magia | ✅ |
| 31 | Gemelas Sospechosas | `r_gemelas_sospechosas` | Ataque | Poco común | Acero | ✅ |
| 32 | Golpe Desesperado | `r_golpe_desesperado` | Ataque | Poco común | Acero | ✅ |
| 33 | Golpe de Gracia | `r_golpe_de_gracia` | Ataque | Poco común | Acero | ✅ |
| 34 | Guardia Evasiva | `r_guardia_evasiva` | Habilidad | Poco común | Escudo | ✅ |
| 35 | Hoja Envenenada | `r_hoja_envenenada` | Habilidad | Poco común | Magia | ✅ |
| 36 | Instinto | `a_instinto` | Ataque | Poco común | Acero | ✅ |
| 37 | Juego de Manos | `r_juego_de_manos` | Habilidad | Poco común | Magia | ✅ |
| 38 | Manto Raído | `r_manto_raido` | Habilidad | Poco común | Escudo | ✅ |
| 39 | Muro de Humo | `r_muro_de_humo` | Habilidad | Poco común | Escudo | ✅ |
| 40 | Puñalada Trapera | `r_punalada_trapera` | Ataque | Poco común | Acero | ✅ |
| 41 | Racha | `r_racha` | Ataque | Poco común | Acero | ✅ |
| 42 | Reflejos | `r_reflejos` | Poder | Poco común | Magia | ✅ |
| 43 | Reventar la Ampolla | `r_reventar_la_ampolla` | Habilidad | Poco común | Magia | ✅ |
| 44 | Señuelo | `r_senuelo` | Habilidad | Poco común | Escudo | ✅ |
| 45 | Sombra Esquiva | `r_sombra_esquiva` | Habilidad | Poco común | Escudo | ✅ |
| 46 | Tajo | `a_tajo` | Ataque | Poco común | Acero | ✅ |
| 47 | Veneno | `m_veneno` | Habilidad | Poco común | Magia | ✅ |
| 48 | Baraja de Cuchillos | `r_baraja_de_cuchillos` | Habilidad | Rara | Magia | ✅ |
| 49 | Capa de Sombras | `r_capa_de_sombras` | Habilidad | Rara | Escudo | ✅ |
| 50 | Contagio | `r_contagio` | Habilidad | Rara | Magia | ✅ |
| 51 | Corte Afortunado | `r_corte_afortunado` | Ataque | Rara | Acero | ✅ |
| 52 | Dagas Ocultas | `r_dagas_ocultas` | Habilidad | Rara | Magia | ✅ |
| 53 | Desenvainar | `r_desenvainar` | Habilidad | Rara | Magia | ✅ |
| 54 | Desvalijar | `r_desvalijar` | Ataque | Rara | Acero | ✅ |
| 55 | Hacerse la Muerta | `r_hacerse_la_muerta` | Habilidad | Rara | Escudo | ✅ |
| 56 | Hoja Única | `r_hoja_unica` | Ataque | Rara | Acero | ✅ |
| 57 | Mano de Póker | `r_mano_de_poker` | Ataque | Rara | Acero | ✅ |
| 58 | Manos Largas | `r_manos_largas` | Habilidad | Rara | Magia | ✅ |
| 59 | Moneda al Aire | `r_moneda_al_aire` | Habilidad | Rara | Magia | ✅ |
| 60 | Rebuscar | `r_rebuscar` | Habilidad | Rara | Magia | ✅ |
| 61 | Ráfaga de Cortes | `r_rafaga_de_cortes` | Ataque | Rara | Acero | ✅ |
| 62 | Tirar los Dados | `r_tirar_los_dados` | Habilidad | Rara | Magia | ✅ |
| 63 | Torbellino | `m_torbellino` | Ataque | Rara | Magia | ✅ |
| 64 | Toxina Madura | `r_toxina_madura` | Habilidad | Rara | Magia | ✅ |
| 65 | Vaciar Bolsillos | `r_vaciar_bolsillos` | Habilidad | Rara | Magia | ✅ |
| 66 | Abanico de Cuchillas | `r_abanico_de_cuchillas` | Ataque | Épica | Acero | ✅ |
| 67 | Astucia | `r_astucia` | Habilidad | Épica | Magia | ✅ |
| 68 | Danza de Sombras | `r_danza_de_sombras` | Poder | Épica | Magia | ✅ |
| 69 | El Plan | `r_el_plan` | Habilidad | Épica | Épico | ✅ |
| 70 | Estilo Propio | `r_estilo_propio` | Habilidad | Épica | Escudo | ✅ |
| 71 | Estocada Oportuna | `r_estocada_oportuna` | Ataque | Épica | Acero | ✅ |
| 72 | Firma Falsa | `r_firma_falsa` | Poder | Épica | Magia | ✅ |
| 73 | Fortuna Audaz | `r_fortuna_audaz` | Poder | Épica | Épico | ✅ |
| 74 | Huella Fantasma | `r_huella_fantasma` | Poder | Épica | Épico | ✅ |
| 75 | Maestra de Dagas | `r_maestra_de_dagas` | Poder | Épica | Épico | ✅ |
| 76 | Número Trece | `r_numero_trece` | Poder | Épica | Épico | ✅ |
| 77 | Preparación | `r_preparacion` | Habilidad | Épica | Magia | ✅ |
| 78 | Rapiña | `r_rapina` | Poder | Épica | Épico | ✅ |
| 79 | Sombra Gemela | `r_sombra_gemela` | Poder | Épica | Épico | ✅ |
| 80 | Último Acto | `r_ultimo_acto` | Ataque | Épica | Acero | ✅ |
| 81 | Asesina | `r_asesina` | Poder | Legendaria | Épico | ✅ |
| 82 | Cadena Perfecta | `r_cadena_perfecta` | Poder | Legendaria | Épico | ✅ |
| 83 | Identidad Falsa | `r_identidad_falsa` | Habilidad | Legendaria | Épico | ✅ |
| 84 | Lluvia de Golpes | `ep_lluvia_de_golpes` | Ataque | Legendaria | Épico | ✅ |
| 85 | Mazo Impecable | `ep_mazo_impecable` | Ataque | Legendaria | Épico | ✅ |
| 86 | Mil Cortes | `r_mil_cortes` | Ataque | Legendaria | Épico | ✅ |
| 87 | Nada que Perder | `r_nada_que_perder` | Poder | Legendaria | Épico | ✅ |
| 88 | Obra Maestra | `r_obra_maestra` | Habilidad | Legendaria | Épico | ✅ |
| 89 | Plaga Eterna | `r_plaga_eterna` | Poder | Legendaria | Épico | ✅ |
| 90 | Ritmo Letal | `r_ritmo_letal` | Poder | Legendaria | Épico | ✅ |
| 91 | Tormenta de Acero | `r_tormenta_de_acero` | Poder | Legendaria | Épico | ✅ |
| 92 | Tormenta de Veneno | `ep_tormenta_veneno` | Habilidad | Legendaria | Épico | ✅ |

## Neutral (48 / 48 animadas)

| # | Carta | Id | Tipo | Rareza | Origen | Animada |
|---|---|---|---|---|---|---|
| 1 | Carrerilla | `m_carrerilla` | Habilidad | Común | Magia | ✅ |
| 2 | Garra de la Bestia | `a_garra_de_la_bestia` | Ataque | Común | Acero | ✅ |
| 3 | Nudo en el Pañuelo | `m_nudo_en_el_panuelo` | Habilidad | Común | Magia | ✅ |
| 4 | Parada | `e_parada` | Habilidad | Común | Escudo | ✅ |
| 5 | Puñetazo | `a_punio` | Ataque | Común | Acero | ✅ |
| 6 | Todo Sirve | `e_todo_sirve` | Habilidad | Común | Escudo | ✅ |
| 7 | Visión | `m_vision` | Habilidad | Común | Magia | ✅ |
| 8 | Absorción | `m_absorcion` | Habilidad | Poco común | Magia | ✅ |
| 9 | Atajo | `m_atajo` | Habilidad | Poco común | Magia | ✅ |
| 10 | Brújula Vieja | `m_brujula_vieja` | Habilidad | Poco común | Magia | ✅ |
| 11 | Cola de la Bestia | `e_cola_de_la_bestia` | Habilidad | Poco común | Escudo | ✅ |
| 12 | Colmillo de la Bestia | `a_colmillo_de_la_bestia` | Ataque | Poco común | Acero | ✅ |
| 13 | Escudo Sólido | `e_escudo_solido` | Habilidad | Poco común | Escudo | ✅ |
| 14 | Golpe Férreo | `a_golpe_ferreo` | Ataque | Poco común | Acero | ✅ |
| 15 | Guardia Sólida | `e_guardia_solida` | Habilidad | Poco común | Escudo | ✅ |
| 16 | Impulso | `m_impulso` | Habilidad | Poco común | Magia | ✅ |
| 17 | Patada | `a_patada` | Ataque | Poco común | Acero | ✅ |
| 18 | Puño Cerrado | `e_puno_cerrado` | Habilidad | Poco común | Escudo | ✅ |
| 19 | Retribución | `e_retribucion` | Habilidad | Poco común | Escudo | ✅ |
| 20 | Semilla Dormida | `m_semilla_dormida` | Habilidad | Poco común | Escudo | ✅ |
| 21 | Talismán Cosido | `m_talisman_cosido` | Habilidad | Poco común | Magia | ✅ |
| 22 | Último Cartucho | `a_ultimo_cartucho` | Ataque | Poco común | Acero | ✅ |
| 23 | Acaparar | `m_acaparar` | Habilidad | Rara | Magia | ✅ |
| 24 | Comodín | `m_comodin` | Habilidad | Rara | Magia | ✅ |
| 25 | Corazonada | `m_corazonada` | Habilidad | Rara | Magia | ✅ |
| 26 | Dado del Destino | `m_dado_del_destino` | Habilidad | Rara | Magia | ✅ |
| 27 | Fortaleza | `e_fortaleza` | Habilidad | Rara | Escudo | ✅ |
| 28 | Golpe Justo | `a_golpe_justo` | Ataque | Rara | Acero | ✅ |
| 29 | Mano Llena | `m_mano_llena` | Habilidad | Rara | Magia | ✅ |
| 30 | Ojo de la Bestia | `m_ojo_de_la_bestia` | Habilidad | Rara | Magia | ✅ |
| 31 | Quemar las Naves | `e_quemar_las_naves` | Habilidad | Rara | Escudo | ✅ |
| 32 | Soborno | `a_soborno` | Ataque | Rara | Acero | ✅ |
| 33 | Torre de Cartas | `a_torre_de_cartas` | Ataque | Rara | Acero | ✅ |
| 34 | Tregua | `e_tregua` | Habilidad | Rara | Escudo | ✅ |
| 35 | Baño de Oro | `m_bano_de_oro` | Habilidad | Épica | Magia | ✅ |
| 36 | Carta de Despedida | `m_carta_de_despedida` | Habilidad | Épica | Épico | ✅ |
| 37 | Corazón de la Bestia | `e_corazon_de_la_bestia` | Habilidad | Épica | Épico | ✅ |
| 38 | Décima Campanada | `a_decima_campanada` | Ataque | Épica | Acero | ✅ |
| 39 | Herencia Maldita | `m_herencia_maldita` | Habilidad | Épica | Magia | ✅ |
| 40 | Primer Deseo | `m_primer_deseo` | Habilidad | Épica | Épico | ✅ |
| 41 | Reflejo Roto | `m_reflejo_roto` | Habilidad | Épica | Magia | ✅ |
| 42 | Revolver la Ceniza | `m_revolver_la_ceniza` | Habilidad | Épica | Magia | ✅ |
| 43 | Biblioteca Infinita | `m_biblioteca_infinita` | Poder | Legendaria | Épico | ✅ |
| 44 | Esperar al Alba | `e_esperar_al_alba` | Habilidad | Legendaria | Escudo | ✅ |
| 45 | Golpe Mortal | `ep_golpe_mortal` | Ataque | Legendaria | Épico | ✅ |
| 46 | Los Cinco Sellos | `m_los_cinco_sellos` | Habilidad | Legendaria | Épico | ✅ |
| 47 | Poder Oculto | `ep_poder_oculto` | Habilidad | Legendaria | Épico | ✅ |
| 48 | Turno Robado | `m_turno_robado` | Habilidad | Legendaria | Épico | ✅ |

## Estados y fichas (12 / 12 animadas)

Cartas que meten los enemigos (Espora, Moho, Herida) o que crean otras cartas (Daga Oculta).

| # | Carta | Id | Tipo | Rareza | Origen | Animada |
|---|---|---|---|---|---|---|
| 1 | Daga Oculta | `t_daga_oculta` | Ataque | Común | — | ✅ |
| 2 | Espora | `status_espora` | Estado | Común | — | ✅ |
| 3 | Herida | `status_herida` | Estado | Común | — | ✅ |
| 4 | Moho | `status_moho` | Estado | Común | — | ✅ |
| 5 | Hoja Templada | `t_hoja_templada` | Ataque | Épica | Acero | ✅ |
| 6 | La Infiltración | `t_la_infiltracion` | Habilidad | Épica | Escudo | ✅ |
| 7 | Segundo Deseo | `t_segundo_deseo` | Habilidad | Épica | Épico | ✅ |
| 8 | Dragón | `t_dragon` | Ataque | Legendaria | Acero | ✅ |
| 9 | El Gran Golpe | `t_el_gran_golpe` | Poder | Legendaria | Épico | ✅ |
| 10 | La Inquebrantable | `t_la_inquebrantable` | Ataque | Legendaria | Acero | ✅ |
| 11 | Sello | `t_sello` | Habilidad | Legendaria | Épico | ✅ |
| 12 | Último Deseo | `t_ultimo_deseo` | Poder | Legendaria | Épico | ✅ |
