# Ilustraciones animadas de las cartas

> Generado por `Tools/VfxLab/card_art_status.py` a partir de `Assets/Resources/Game/Data/cards.json` y `Assets/Resources/Game/Cards/Anim/anim.json`. No editar a mano: tras exportar animaciones nuevas con `python Tools/VfxLab/export_game_card_art.py`, ejecutar `python Tools/VfxLab/card_art_status.py` (`--check` comprueba que está al día).

Cada ilustración animada mide 88×64 a 12 fps (24 fotogramas, bucle sin costura) con capa emisiva y sigue `docs/art-style.md`. Se hacen por orden: primero las cartas iniciales de cada héroe, luego las del botín. Las que no tienen animación muestran su ilustración fija (`Cards/Art`).

## Resumen

| Clase | Animadas | Iniciales animadas |
|---|---|---|
| Guerrera | 108 / 108 | 3 / 3 |
| Mago | 108 / 108 | 3 / 3 |
| Pícara | 109 / 109 | 3 / 3 |
| Neutral | 74 / 74 | — |
| Estados y fichas | 14 / 14 | — |
| **Total** | **413 / 413** | |

Ilustración fija: 178 / 413 cartas. Las demás usan un fotograma de su animación.

## Guerrera (108 / 108 animadas)

| # | Carta | Id | Tipo | Rareza | Origen | Animada |
|---|---|---|---|---|---|---|
| 1 | Bloqueo | `bloqueo_base` | Habilidad | Común | Inicial | ✅ |
| 2 | Espadazo | `espadazo_base` | Ataque | Común | Inicial | ✅ |
| 3 | Guardia Férrea | `guardia_ferrea_base` | Habilidad | Común | Inicial | ✅ |
| 4 | Cerrar la Guardia | `wr_cerrar_la_guardia` | Habilidad | Común | Escudo | ✅ |
| 5 | Comer Bien | `wr_comer_bien` | Habilidad | Común | Escudo | ✅ |
| 6 | Contener el Brazo | `wr_contener_el_brazo` | Habilidad | Común | Acero | ✅ |
| 7 | Corte Sangriento | `wr_corte_sangriento` | Ataque | Común | Acero | ✅ |
| 8 | Embate Firme | `wr_embate_firme` | Ataque | Común | Acero | ✅ |
| 9 | Escudo de Sangre | `wr_escudo_sangre` | Habilidad | Común | Escudo | ✅ |
| 10 | Golpe Doble | `wr_golpe_doble` | Ataque | Común | Acero | ✅ |
| 11 | Golpe Imprudente | `wr_golpe_imprudente` | Ataque | Común | Acero | ✅ |
| 12 | Hacha de Verdugo | `wr_hacha_de_verdugo` | WEAPON | Común | Acero | ✅ |
| 13 | Herida Abierta | `wr_herida_abierta` | Habilidad | Común | Magia | ✅ |
| 14 | Lanza Larga | `wr_lanza_larga` | WEAPON | Común | Acero | ✅ |
| 15 | Llamar a Filas | `wr_llamar_a_filas` | Habilidad | Común | Escudo | ✅ |
| 16 | Muro de Acero | `wr_muro_acero` | Habilidad | Común | Escudo | ✅ |
| 17 | Postura Firme | `wr_postura_firme` | Habilidad | Común | Escudo | ✅ |
| 18 | Provocar | `wr_provocar` | Habilidad | Común | Escudo | ✅ |
| 19 | Tajo Brutal | `wr_tajo_brutal` | Ataque | Común | Acero | ✅ |
| 20 | Vendaje | `wr_vendaje` | Habilidad | Común | Magia | ✅ |
| 21 | Aferrarse a la Vida | `wr_aferrarse_a_la_vida` | Habilidad | Poco común | Escudo | ✅ |
| 22 | Aplastar | `wr_aplastar` | Ataque | Poco común | Acero | ✅ |
| 23 | Armadura Hecha Añicos | `wr_armadura_hecha_anicos` | Ataque | Poco común | Acero | ✅ |
| 24 | Contrapeso | `wr_contrapeso` | Habilidad | Poco común | Escudo | ✅ |
| 25 | Costuras | `wr_costuras` | Habilidad | Poco común | Escudo | ✅ |
| 26 | Fortaleza Interior | `wr_fortaleza_interior` | Poder | Poco común | Magia | ✅ |
| 27 | Grito de Batalla | `wr_grito_batalla` | Habilidad | Poco común | Magia | ✅ |
| 28 | Grito de Guerra | `m_grito_de_guerra` | Habilidad | Poco común | Magia | ✅ |
| 29 | Hachazo Temerario | `wr_hachazo_temerario` | Ataque | Poco común | Acero | ✅ |
| 30 | Juramento de Sangre | `wr_juramento_de_sangre` | Habilidad | Poco común | Magia | ✅ |
| 31 | Mangual | `wr_mangual` | WEAPON | Poco común | Acero | ✅ |
| 32 | Muro de Escudos | `wr_muro_de_escudos` | Habilidad | Poco común | Escudo | ✅ |
| 33 | Ojo por Ojo | `wr_ojo_por_ojo` | Ataque | Poco común | Acero | ✅ |
| 34 | Puño de Hierro | `wr_puno_hierro` | Ataque | Poco común | Acero | ✅ |
| 35 | Respiro | `wr_respiro` | Habilidad | Poco común | Escudo | ✅ |
| 36 | Rugido | `wr_rugido` | Habilidad | Poco común | Magia | ✅ |
| 37 | Sangre Hirviente | `wr_sangre_hirviente` | Poder | Poco común | Magia | ✅ |
| 38 | Sangría | `wr_sangria` | Habilidad | Poco común | Magia | ✅ |
| 39 | Sed de Batalla | `wr_sed_batalla` | Ataque | Poco común | Acero | ✅ |
| 40 | Soltar el Golpe | `wr_soltar_el_golpe` | Ataque | Poco común | Acero | ✅ |
| 41 | Tragarse el Dolor | `wr_tragarse_el_dolor` | Habilidad | Poco común | Magia | ✅ |
| 42 | Banquete | `wr_banquete` | Ataque | Rara | Acero | ✅ |
| 43 | Cambiar de Arma | `wr_cambiar_de_arma` | Habilidad | Rara | Acero | ✅ |
| 44 | Conjuro de Combate | `m_conjuro` | Ataque | Rara | Magia | ✅ |
| 45 | Coraza Viva | `wr_coraza_viva` | Habilidad | Rara | Escudo | ✅ |
| 46 | Deuda de Sangre | `wr_deuda_de_sangre` | Habilidad | Rara | Magia | ✅ |
| 47 | Dolor Compartido | `wr_dolor_compartido` | Habilidad | Rara | Magia | ✅ |
| 48 | Duelo a Muerte | `wr_duelo_a_muerte` | Habilidad | Rara | Escudo | ✅ |
| 49 | Forjar en Combate | `wr_forjar_en_combate` | Habilidad | Rara | Acero | ✅ |
| 50 | Golpe Pesado | `a_golpe_pesado` | Ataque | Rara | Acero | ✅ |
| 51 | Golpe Total | `a_golpe_total` | Ataque | Rara | Acero | ✅ |
| 52 | Golpe de Escudo | `wr_golpe_escudo` | Ataque | Rara | Acero | ✅ |
| 53 | Guadaña | `wr_guadana` | WEAPON | Rara | Acero | ✅ |
| 54 | Herida que no Cierra | `wr_herida_que_no_cierra` | Habilidad | Rara | Magia | ✅ |
| 55 | Hierro en Bruto | `wr_hierro_en_bruto` | Ataque | Rara | Acero | ✅ |
| 56 | Hoja Sedienta | `wr_hoja_sedienta` | Ataque | Rara | Acero | ✅ |
| 57 | Leva Forzosa | `wr_leva_forzosa` | Habilidad | Rara | Escudo | ✅ |
| 58 | Martillo Sísmico | `wr_martillo_sismico` | Ataque | Rara | Acero | ✅ |
| 59 | Orgullo de Cicatrices | `wr_orgullo_de_cicatrices` | Poder | Rara | Magia | ✅ |
| 60 | Pacto de Hierro | `wr_pacto_hierro` | Habilidad | Rara | Magia | ✅ |
| 61 | Palanca | `wr_palanca` | Habilidad | Rara | Acero | ✅ |
| 62 | Regeneración | `wr_regeneracion` | Poder | Rara | Magia | ✅ |
| 63 | Represalia | `wr_represalia` | Ataque | Rara | Acero | ✅ |
| 64 | Resorte | `wr_resorte` | Poder | Rara | Acero | ✅ |
| 65 | Sacrificio | `wr_sacrificio` | Ataque | Rara | Acero | ✅ |
| 66 | Segunda Piel | `wr_segunda_piel` | Poder | Rara | Escudo | ✅ |
| 67 | Torbellino de Acero | `wr_torbellino_acero` | Ataque | Rara | Acero | ✅ |
| 68 | Torre | `e_torre` | Habilidad | Rara | Escudo | ✅ |
| 69 | Transfusión | `wr_transfusion` | Habilidad | Rara | Magia | ✅ |
| 70 | ¡A la Carga! | `wr_a_la_carga` | Ataque | Rara | Acero | ✅ |
| 71 | Aguantar la Respiración | `wr_aguantar_la_respiracion` | Poder | Épica | Magia | ✅ |
| 72 | Al Borde del Abismo | `wr_al_borde_del_abismo` | Ataque | Épica | Acero | ✅ |
| 73 | Baluarte | `e_baluarte` | Habilidad | Épica | Escudo | ✅ |
| 74 | Ceremonia de Ascenso | `wr_ceremonia_de_ascenso` | Habilidad | Épica | Escudo | ✅ |
| 75 | Colada de Acero | `wr_colada_de_acero` | Habilidad | Épica | Acero | ✅ |
| 76 | Corona de Heridas | `wr_corona_de_heridas` | Ataque | Épica | Acero | ✅ |
| 77 | Despertar del Coloso | `wr_despertar_del_coloso` | Ataque | Épica | Acero | ✅ |
| 78 | Dolor Útil | `wr_dolor_util` | Poder | Épica | Épico | ✅ |
| 79 | Estandarte Clavado | `wr_estandarte_clavado` | Habilidad | Épica | Escudo | ✅ |
| 80 | Furia Desatada | `wr_furia_desatada` | Ataque | Épica | Épico | ✅ |
| 81 | Gran Golpe | `a_gran_golpe` | Ataque | Épica | Acero | ✅ |
| 82 | Gran Muralla | `e_gran_muralla` | Habilidad | Épica | Escudo | ✅ |
| 83 | Herrería Ambulante | `wr_herreria_ambulante` | Poder | Épica | Acero | ✅ |
| 84 | Ira Carmesí | `wr_ira_carmesi` | Ataque | Épica | Épico | ✅ |
| 85 | Latido del Titán | `wr_latido_del_titan` | Poder | Épica | Magia | ✅ |
| 86 | Lección de Dolor | `wr_leccion_de_dolor` | Poder | Épica | Épico | ✅ |
| 87 | Piel de Acero | `wr_piel_acero` | Poder | Épica | Épico | ✅ |
| 88 | Romper el Límite | `wr_romper_el_limite` | Habilidad | Épica | Magia | ✅ |
| 89 | Todo el Arsenal | `wr_todo_el_arsenal` | Ataque | Épica | Acero | ✅ |
| 90 | Verdugo Impaciente | `wr_verdugo_impaciente` | Ataque | Épica | Acero | ✅ |
| 91 | Último Asalto | `wr_ultimo_asalto` | Ataque | Épica | Acero | ✅ |
| 92 | Bastión | `ep_bastion` | Habilidad | Legendaria | Épico | ✅ |
| 93 | Berserker | `wr_berserker` | Poder | Legendaria | Épico | ✅ |
| 94 | Corazón Gigante | `wr_corazon_gigante` | Poder | Legendaria | Épico | ✅ |
| 95 | Doblar Escudo | `wr_doblar_escudo` | Habilidad | Legendaria | Épico | ✅ |
| 96 | Ejecución | `ep_ejecucion` | Ataque | Legendaria | Épico | ✅ |
| 97 | El Martirio | `wr_el_martirio` | Ataque | Legendaria | Acero | ✅ |
| 98 | Escudo Impenetrable | `ep_escudo_impenet` | Habilidad | Legendaria | Épico | ✅ |
| 99 | Golpe Vampírico | `wr_golpe_vampirico` | Ataque | Legendaria | Épico | ✅ |
| 100 | Golpe del Juicio | `wr_golpe_del_juicio` | Ataque | Legendaria | Épico | ✅ |
| 101 | La Última Reina | `wr_la_ultima_reina` | Poder | Legendaria | Épico | ✅ |
| 102 | Maestra de Armas | `wr_maestra_de_armas` | Poder | Legendaria | Épico | ✅ |
| 103 | Moneda de Sangre | `wr_moneda_de_sangre` | Poder | Legendaria | Épico | ✅ |
| 104 | Muralla Infranqueable | `wr_muralla_infranqueable` | Habilidad | Legendaria | Épico | ✅ |
| 105 | Rompemontañas | `wr_rompemontanas` | Ataque | Legendaria | Acero | ✅ |
| 106 | Sin Armadura | `wr_sin_armadura` | Poder | Legendaria | Épico | ✅ |
| 107 | Todos a Una | `wr_todos_a_una` | Ataque | Legendaria | Épico | ✅ |
| 108 | Voluntad de Hierro | `wr_voluntad_hierro` | Poder | Legendaria | Épico | ✅ |

## Mago (108 / 108 animadas)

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
| 9 | Chispa Estudiosa | `mg_chispa_estudiosa` | Ataque | Común | Acero | ✅ |
| 10 | Cometa Lejano | `mg_cometa_lejano` | Ataque | Común | Magia | ✅ |
| 11 | Escudo de Mañana | `mg_escudo_de_manana` | Habilidad | Común | Escudo | ✅ |
| 12 | Fiado | `mg_fiado` | Habilidad | Común | Magia | ✅ |
| 13 | Gota | `mg_gota` | Ataque | Común | Acero | ✅ |
| 14 | Grieta | `mg_grieta` | Ataque | Común | Acero | ✅ |
| 15 | Lengua de Fuego | `mg_lengua_fuego` | Ataque | Común | Acero | ✅ |
| 16 | Marea | `mg_marea` | Habilidad | Común | Escudo | ✅ |
| 17 | Muro de Roca | `mg_muro_roca` | Habilidad | Común | Escudo | ✅ |
| 18 | Picahielo | `mg_picahielo` | Ataque | Común | Acero | ✅ |
| 19 | Piedra | `mg_piedra` | Ataque | Común | Acero | ✅ |
| 20 | Rosa de los Vientos | `mg_rosa_de_los_vientos` | Habilidad | Común | Magia | ✅ |
| 21 | Ráfaga | `mg_rafaga` | Ataque | Común | Acero | ✅ |
| 22 | Tinta Elemental | `mg_tinta_elemental` | Habilidad | Común | Magia | ✅ |
| 23 | Tinta Roja | `mg_tinta_roja` | Habilidad | Común | Acero | ✅ |
| 24 | Visión del Caos | `m_vision_del_caos` | Habilidad | Común | Magia | ✅ |
| 25 | Adelantar el Reloj | `mg_adelantar_el_reloj` | Habilidad | Poco común | Magia | ✅ |
| 26 | Bola de Nieve | `mg_bola_de_nieve` | Ataque | Poco común | Acero | ✅ |
| 27 | Burbuja | `mg_burbuja` | Habilidad | Poco común | Escudo | ✅ |
| 28 | Cadena Arcana | `mg_cadena_arcana` | Habilidad | Poco común | Magia | ✅ |
| 29 | Ciclón | `mg_ciclon` | Ataque | Poco común | Acero | ✅ |
| 30 | Concentración | `m_concentracion` | Habilidad | Poco común | Magia | ✅ |
| 31 | Condensar | `mg_condensar` | Habilidad | Poco común | Magia | ✅ |
| 32 | Envolverse en Llamas | `mg_envolverse_en_llamas` | Habilidad | Poco común | Magia | ✅ |
| 33 | Estalactita | `mg_estalactita` | Ataque | Poco común | Acero | ✅ |
| 34 | Hechizo Menor | `m_hechizo_menor` | Ataque | Poco común | Magia | ✅ |
| 35 | Hechizo Roto | `mg_hechizo_roto` | Habilidad | Poco común | Magia | ✅ |
| 36 | Intereses | `mg_intereses` | Ataque | Poco común | Acero | ✅ |
| 37 | Llamarada | `mg_llamarada` | Ataque | Poco común | Acero | ✅ |
| 38 | Meteoro Perezoso | `mg_meteoro_perezoso` | Ataque | Poco común | Acero | ✅ |
| 39 | Muro de Maná | `e_muro_de_mana` | Habilidad | Poco común | Escudo | ✅ |
| 40 | Ola | `mg_ola` | Ataque | Poco común | Acero | ✅ |
| 41 | Piel de Granito | `mg_piel_granito` | Poder | Poco común | Escudo | ✅ |
| 42 | Quinto Elemento | `mg_quinto_elemento` | Habilidad | Poco común | Magia | ✅ |
| 43 | Runa Trampa | `mg_runa_trampa` | Habilidad | Poco común | Magia | ✅ |
| 44 | Tinta de Plata | `mg_tinta_de_plata` | Habilidad | Poco común | Magia | ✅ |
| 45 | Tres, Dos, Uno | `mg_tres_dos_uno` | Habilidad | Poco común | Magia | ✅ |
| 46 | Vaivén | `mg_vaiven` | Ataque | Poco común | Acero | ✅ |
| 47 | Vapor Hirviente | `mg_vapor_hirviente` | Ataque | Poco común | Acero | ✅ |
| 48 | Arremetida | `a_arremetida` | Ataque | Rara | Acero | ✅ |
| 49 | Avivar | `mg_avivar` | Habilidad | Rara | Magia | ✅ |
| 50 | Barrera Mágica | `m_barrera_magica` | Habilidad | Rara | Magia | ✅ |
| 51 | Bolsillo Dimensional | `mg_bolsillo_dimensional` | Habilidad | Rara | Magia | ✅ |
| 52 | Capa de Hierro | `e_capa_hierro` | Habilidad | Rara | Escudo | ✅ |
| 53 | Corriente Ascendente | `mg_corriente` | Habilidad | Rara | Magia | ✅ |
| 54 | Desbordar | `mg_desbordar` | Ataque | Rara | Acero | ✅ |
| 55 | Diluvio | `mg_diluvio` | Ataque | Rara | Acero | ✅ |
| 56 | Ecuación | `mg_ecuacion` | Habilidad | Rara | Magia | ✅ |
| 57 | Embalse Arcano | `mg_embalse_arcano` | Poder | Rara | Magia | ✅ |
| 58 | Embestida | `a_embestida` | Ataque | Rara | Acero | ✅ |
| 59 | Espiral Arcana | `mg_espiral_arcana` | Ataque | Rara | Acero | ✅ |
| 60 | Familiar de Ceniza | `mg_familiar_de_ceniza` | Poder | Rara | Magia | ✅ |
| 61 | Hacer Añicos | `mg_hacer_anicos` | Ataque | Rara | Acero | ✅ |
| 62 | Huevo de Dragón | `mg_huevo_de_dragon` | Habilidad | Rara | Magia | ✅ |
| 63 | Invocar Hechizo | `mg_invocar_hechizo` | Habilidad | Rara | Magia | ✅ |
| 64 | Números Rojos | `mg_numeros_rojos` | Poder | Rara | Magia | ✅ |
| 65 | Ojo del Huracán | `mg_ojo_huracan` | Poder | Rara | Magia | ✅ |
| 66 | Polimorfia | `mg_polimorfia` | Habilidad | Rara | Magia | ✅ |
| 67 | Página en Blanco | `mg_pagina_en_blanco` | Ataque | Rara | Magia | ✅ |
| 68 | Rayo | `m_rayo` | Ataque | Rara | Magia | ✅ |
| 69 | Rayo de Maná | `mg_rayo_de_mana` | Ataque | Rara | Acero | ✅ |
| 70 | Remolino | `mg_remolino` | Habilidad | Rara | Magia | ✅ |
| 71 | Terremoto | `mg_terremoto` | Ataque | Rara | Acero | ✅ |
| 72 | Tinta Invisible | `mg_tinta_invisible` | Habilidad | Rara | Magia | ✅ |
| 73 | Avalancha | `mg_avalancha` | Ataque | Épica | Épico | ✅ |
| 74 | Cataclismo Perfecto | `mg_cataclismo_perfecto` | Ataque | Épica | Acero | ✅ |
| 75 | Catalizador | `mg_catalizador` | Habilidad | Épica | Magia | ✅ |
| 76 | Chispa Sabia | `mg_chispa_sabia` | Ataque | Épica | Acero | ✅ |
| 77 | Cita Doble | `mg_cita_doble` | Habilidad | Épica | Magia | ✅ |
| 78 | Combustión | `mg_combustion` | Ataque | Épica | Épico | ✅ |
| 79 | Corazón de Glaciar | `mg_corazon_de_glaciar` | Poder | Épica | Magia | ✅ |
| 80 | Corazón Ígneo | `mg_corazon_igneo` | Poder | Épica | Épico | ✅ |
| 81 | Embargo | `mg_embargo` | Habilidad | Épica | Acero | ✅ |
| 82 | Furia | `a_furia` | Ataque | Épica | Acero | ✅ |
| 83 | Intercambio Astral | `mg_intercambio_astral` | Habilidad | Épica | Magia | ✅ |
| 84 | Multi a Crédito | `mg_multi_a_credito` | Poder | Épica | Magia | ✅ |
| 85 | Números Locos | `mg_numeros_locos` | Habilidad | Épica | Magia | ✅ |
| 86 | Sobrecarga | `mg_sobrecarga` | Habilidad | Épica | Magia | ✅ |
| 87 | Tinta de Eco | `mg_tinta_de_eco` | Habilidad | Épica | Épico | ✅ |
| 88 | Ventisca Eterna | `mg_ventisca_eterna` | Poder | Épica | Magia | ✅ |
| 89 | Archimago | `mg_archimago` | Poder | Legendaria | Épico | ✅ |
| 90 | Bancarrota | `mg_bancarrota` | Poder | Legendaria | Épico | ✅ |
| 91 | Bucle Temporal | `mg_bucle_temporal` | Poder | Legendaria | Épico | ✅ |
| 92 | Cero Absoluto | `mg_cero_absoluto` | Habilidad | Legendaria | Épico | ✅ |
| 93 | Convergencia | `mg_convergencia` | Ataque | Legendaria | Épico | ✅ |
| 94 | Descarga | `ep_descarga` | Ataque | Legendaria | Épico | ✅ |
| 95 | Déjà Vu | `mg_deja_vu` | Habilidad | Legendaria | Épico | ✅ |
| 96 | El Día Señalado | `mg_el_dia_senalado` | Poder | Legendaria | Épico | ✅ |
| 97 | Era Glacial | `mg_era_glacial` | Poder | Legendaria | Épico | ✅ |
| 98 | Escudo Arcano | `ep_escudo_arcano` | Habilidad | Legendaria | Épico | ✅ |
| 99 | Gran Conjunción | `mg_gran_conjuncion` | Poder | Legendaria | Épico | ✅ |
| 100 | Grimorio Viviente | `mg_grimorio_viviente` | Poder | Legendaria | Épico | ✅ |
| 101 | Libro de Monstruos | `mg_libro_de_monstruos` | Habilidad | Legendaria | Épico | ✅ |
| 102 | Magia Salvaje | `mg_magia_salvaje` | Poder | Legendaria | Épico | ✅ |
| 103 | Reacción en Cadena | `mg_reaccion_en_cadena` | Poder | Legendaria | Épico | ✅ |
| 104 | Reactor | `mg_reactor` | Poder | Legendaria | Épico | ✅ |
| 105 | Supernova | `mg_supernova` | Ataque | Legendaria | Acero | ✅ |
| 106 | Tinta de Oro | `mg_tinta_de_oro` | Habilidad | Legendaria | Épico | ✅ |
| 107 | Tormenta | `ep_tormenta` | Ataque | Legendaria | Épico | ✅ |
| 108 | Volver Atrás | `mg_volver_atras` | Habilidad | Legendaria | Épico | ✅ |

## Pícara (109 / 109 animadas)

| # | Carta | Id | Tipo | Rareza | Origen | Animada |
|---|---|---|---|---|---|---|
| 1 | Esquiva | `esquiva_base` | Habilidad | Común | Inicial | ✅ |
| 2 | Finta | `finta_base` | Ataque | Común | Inicial | ✅ |
| 3 | Puñalada | `punalada_base` | Ataque | Común | Inicial | ✅ |
| 4 | Abrir la Guardia | `r_abrir_la_guardia` | Ataque | Común | Acero | ✅ |
| 5 | Afilar | `r_afilar` | Habilidad | Común | Magia | ✅ |
| 6 | Bolsillo Ajeno | `r_bolsillo_ajeno` | Ataque | Común | Acero | ✅ |
| 7 | Carta Trampa | `r_carta_trampa` | Ataque | Común | Acero | ✅ |
| 8 | Carterista | `r_carterista` | Habilidad | Común | Magia | ✅ |
| 9 | Chatarra | `r_chatarra` | Habilidad | Común | Magia | ✅ |
| 10 | Copia Barata | `r_copia_barata` | Habilidad | Común | Magia | ✅ |
| 11 | Corte y Guardia | `r_corte_y_guardia` | Ataque | Común | Acero | ✅ |
| 12 | Cuchillada Errante | `r_cuchillada_errante` | Ataque | Común | Acero | ✅ |
| 13 | Deshacerse | `r_deshacerse` | Habilidad | Común | Escudo | ✅ |
| 14 | Ficha de Dominó | `r_ficha_de_domino` | Ataque | Común | Acero | ✅ |
| 15 | Finta Doble | `r_finta_doble` | Habilidad | Común | Escudo | ✅ |
| 16 | Lanzar la Daga | `r_lanzar_la_daga` | Ataque | Común | Acero | ✅ |
| 17 | Lluvia de Dagas | `r_lluvia_de_dagas` | Ataque | Común | Acero | ✅ |
| 18 | Mano Izquierda | `r_mano_izquierda` | Ataque | Común | Acero | ✅ |
| 19 | Marcar Objetivo | `r_marcar_objetivo` | Habilidad | Común | Magia | ✅ |
| 20 | Paso Atrás | `r_paso_atras` | Habilidad | Común | Escudo | ✅ |
| 21 | Pinchazo | `r_pinchazo` | Ataque | Común | Acero | ✅ |
| 22 | Quiebro | `r_quiebro` | Habilidad | Común | Escudo | ✅ |
| 23 | Rodar | `r_rodar` | Habilidad | Común | Escudo | ✅ |
| 24 | Tajo Veloz | `r_tajo_veloz` | Ataque | Común | Acero | ✅ |
| 25 | Tentar a la Suerte | `r_tentar_a_la_suerte` | Habilidad | Común | Magia | ✅ |
| 26 | Tirar y Cortar | `r_tirar_y_cortar` | Ataque | Común | Acero | ✅ |
| 27 | Agilidad | `e_agilidad` | Habilidad | Poco común | Escudo | ✅ |
| 28 | Cambiazo | `r_cambiazo` | Habilidad | Poco común | Escudo | ✅ |
| 29 | Contraataque | `r_contraataque` | Habilidad | Poco común | Escudo | ✅ |
| 30 | Cortar la Baraja | `r_cortar_la_baraja` | Habilidad | Poco común | Magia | ✅ |
| 31 | Corte Rápido | `a_corte_rapido` | Ataque | Poco común | Acero | ✅ |
| 32 | Escudo Reactivo | `e_escudo_reactivo` | Habilidad | Poco común | Escudo | ✅ |
| 33 | Farol | `r_farol` | Habilidad | Poco común | Magia | ✅ |
| 34 | Gemelas Sospechosas | `r_gemelas_sospechosas` | Ataque | Poco común | Acero | ✅ |
| 35 | Golpe Desesperado | `r_golpe_desesperado` | Ataque | Poco común | Acero | ✅ |
| 36 | Golpe de Gracia | `r_golpe_de_gracia` | Ataque | Poco común | Acero | ✅ |
| 37 | Guardia Evasiva | `r_guardia_evasiva` | Habilidad | Poco común | Escudo | ✅ |
| 38 | Hoja Envenenada | `r_hoja_envenenada` | Habilidad | Poco común | Magia | ✅ |
| 39 | Instinto | `a_instinto` | Ataque | Poco común | Acero | ✅ |
| 40 | Juego de Manos | `r_juego_de_manos` | Habilidad | Poco común | Magia | ✅ |
| 41 | Manto Raído | `r_manto_raido` | Habilidad | Poco común | Escudo | ✅ |
| 42 | Muro de Humo | `r_muro_de_humo` | Habilidad | Poco común | Escudo | ✅ |
| 43 | Puñalada Trapera | `r_punalada_trapera` | Ataque | Poco común | Acero | ✅ |
| 44 | Racha | `r_racha` | Ataque | Poco común | Acero | ✅ |
| 45 | Reflejos | `r_reflejos` | Poder | Poco común | Magia | ✅ |
| 46 | Reventar la Ampolla | `r_reventar_la_ampolla` | Habilidad | Poco común | Magia | ✅ |
| 47 | Señuelo | `r_senuelo` | Habilidad | Poco común | Escudo | ✅ |
| 48 | Sombra Esquiva | `r_sombra_esquiva` | Habilidad | Poco común | Escudo | ✅ |
| 49 | Tajo | `a_tajo` | Ataque | Poco común | Acero | ✅ |
| 50 | Veneno | `m_veneno` | Habilidad | Poco común | Magia | ✅ |
| 51 | Amaño | `r_amano` | Habilidad | Rara | Magia | ✅ |
| 52 | Baraja de Cuchillos | `r_baraja_de_cuchillos` | Habilidad | Rara | Magia | ✅ |
| 53 | Capa de Sombras | `r_capa_de_sombras` | Habilidad | Rara | Escudo | ✅ |
| 54 | Compás | `r_compas` | Poder | Rara | Magia | ✅ |
| 55 | Contagio | `r_contagio` | Habilidad | Rara | Magia | ✅ |
| 56 | Corte Afortunado | `r_corte_afortunado` | Ataque | Rara | Acero | ✅ |
| 57 | Cóctel | `r_coctel` | Habilidad | Rara | Magia | ✅ |
| 58 | Dagas Ocultas | `r_dagas_ocultas` | Habilidad | Rara | Magia | ✅ |
| 59 | Desenvainar | `r_desenvainar` | Habilidad | Rara | Magia | ✅ |
| 60 | Desvalijar | `r_desvalijar` | Ataque | Rara | Acero | ✅ |
| 61 | Hacerse la Muerta | `r_hacerse_la_muerta` | Habilidad | Rara | Escudo | ✅ |
| 62 | Hoja Única | `r_hoja_unica` | Ataque | Rara | Acero | ✅ |
| 63 | Mano de Póker | `r_mano_de_poker` | Ataque | Rara | Acero | ✅ |
| 64 | Manos Largas | `r_manos_largas` | Habilidad | Rara | Magia | ✅ |
| 65 | Mercado Negro | `r_mercado_negro` | Habilidad | Rara | Magia | ✅ |
| 66 | Moneda al Aire | `r_moneda_al_aire` | Habilidad | Rara | Magia | ✅ |
| 67 | Plancha de Imprenta | `r_plancha_de_imprenta` | Habilidad | Rara | Magia | ✅ |
| 68 | Rebuscar | `r_rebuscar` | Habilidad | Rara | Magia | ✅ |
| 69 | Ráfaga de Cortes | `r_rafaga_de_cortes` | Ataque | Rara | Acero | ✅ |
| 70 | Tirar los Dados | `r_tirar_los_dados` | Habilidad | Rara | Magia | ✅ |
| 71 | Torbellino | `m_torbellino` | Ataque | Rara | Magia | ✅ |
| 72 | Toxina Madura | `r_toxina_madura` | Habilidad | Rara | Magia | ✅ |
| 73 | Vaciar Bolsillos | `r_vaciar_bolsillos` | Habilidad | Rara | Magia | ✅ |
| 74 | Abanico de Cuchillas | `r_abanico_de_cuchillas` | Ataque | Épica | Acero | ✅ |
| 75 | Astucia | `r_astucia` | Habilidad | Épica | Magia | ✅ |
| 76 | Certificado de Autenticidad | `r_certificado` | Habilidad | Épica | Magia | ✅ |
| 77 | Dama de la Suerte | `r_dama_de_la_suerte` | Poder | Épica | Magia | ✅ |
| 78 | Danza de Sombras | `r_danza_de_sombras` | Poder | Épica | Magia | ✅ |
| 79 | El Plan | `r_el_plan` | Habilidad | Épica | Épico | ✅ |
| 80 | Estilo Propio | `r_estilo_propio` | Habilidad | Épica | Escudo | ✅ |
| 81 | Estocada Oportuna | `r_estocada_oportuna` | Ataque | Épica | Acero | ✅ |
| 82 | Firma Falsa | `r_firma_falsa` | Poder | Épica | Magia | ✅ |
| 83 | Fortuna Audaz | `r_fortuna_audaz` | Poder | Épica | Épico | ✅ |
| 84 | Huella Fantasma | `r_huella_fantasma` | Poder | Épica | Épico | ✅ |
| 85 | Maestra de Dagas | `r_maestra_de_dagas` | Poder | Épica | Épico | ✅ |
| 86 | Moneda con Filo | `r_moneda_con_filo` | Poder | Épica | Acero | ✅ |
| 87 | Número Trece | `r_numero_trece` | Poder | Épica | Épico | ✅ |
| 88 | Preparación | `r_preparacion` | Habilidad | Épica | Magia | ✅ |
| 89 | Pulso Venenoso | `r_pulso_venenoso` | Poder | Épica | Magia | ✅ |
| 90 | Rapiña | `r_rapina` | Poder | Épica | Épico | ✅ |
| 91 | Remate | `r_remate` | Ataque | Épica | Acero | ✅ |
| 92 | Ruleta del Verdugo | `r_ruleta_del_verdugo` | Habilidad | Épica | Magia | ✅ |
| 93 | Sombra Gemela | `r_sombra_gemela` | Poder | Épica | Épico | ✅ |
| 94 | Todo o Nada | `r_todo_o_nada` | Habilidad | Épica | Acero | ✅ |
| 95 | Último Acto | `r_ultimo_acto` | Ataque | Épica | Acero | ✅ |
| 96 | Asesina | `r_asesina` | Poder | Legendaria | Épico | ✅ |
| 97 | Cadena Perfecta | `r_cadena_perfecta` | Poder | Legendaria | Épico | ✅ |
| 98 | Daga Madre | `r_daga_madre` | Poder | Legendaria | Épico | ✅ |
| 99 | Dos en Una | `r_dos_en_una` | Poder | Legendaria | Épico | ✅ |
| 100 | Identidad Falsa | `r_identidad_falsa` | Habilidad | Legendaria | Épico | ✅ |
| 101 | Lluvia de Golpes | `ep_lluvia_de_golpes` | Ataque | Legendaria | Épico | ✅ |
| 102 | Mazo Impecable | `ep_mazo_impecable` | Ataque | Legendaria | Épico | ✅ |
| 103 | Mil Cortes | `r_mil_cortes` | Ataque | Legendaria | Épico | ✅ |
| 104 | Nada que Perder | `r_nada_que_perder` | Poder | Legendaria | Épico | ✅ |
| 105 | Obra Maestra | `r_obra_maestra` | Habilidad | Legendaria | Épico | ✅ |
| 106 | Plaga Eterna | `r_plaga_eterna` | Poder | Legendaria | Épico | ✅ |
| 107 | Ritmo Letal | `r_ritmo_letal` | Poder | Legendaria | Épico | ✅ |
| 108 | Tormenta de Acero | `r_tormenta_de_acero` | Poder | Legendaria | Épico | ✅ |
| 109 | Tormenta de Veneno | `ep_tormenta_veneno` | Habilidad | Legendaria | Épico | ✅ |

## Neutral (74 / 74 animadas)

| # | Carta | Id | Tipo | Rareza | Origen | Animada |
|---|---|---|---|---|---|---|
| 1 | Carrerilla | `m_carrerilla` | Habilidad | Común | Magia | ✅ |
| 2 | Diapasón | `m_diapason` | Habilidad | Común | Magia | ✅ |
| 3 | Garra de la Bestia | `a_garra_de_la_bestia` | Ataque | Común | Acero | ✅ |
| 4 | Nudo en el Pañuelo | `m_nudo_en_el_panuelo` | Habilidad | Común | Magia | ✅ |
| 5 | Parada | `e_parada` | Habilidad | Común | Escudo | ✅ |
| 6 | Puñetazo | `a_punio` | Ataque | Común | Acero | ✅ |
| 7 | Todo Sirve | `e_todo_sirve` | Habilidad | Común | Escudo | ✅ |
| 8 | Visión | `m_vision` | Habilidad | Común | Magia | ✅ |
| 9 | Absorción | `m_absorcion` | Habilidad | Poco común | Magia | ✅ |
| 10 | Atajo | `m_atajo` | Habilidad | Poco común | Magia | ✅ |
| 11 | Brújula Vieja | `m_brujula_vieja` | Habilidad | Poco común | Magia | ✅ |
| 12 | Cola de la Bestia | `e_cola_de_la_bestia` | Habilidad | Poco común | Escudo | ✅ |
| 13 | Colmillo de la Bestia | `a_colmillo_de_la_bestia` | Ataque | Poco común | Acero | ✅ |
| 14 | Crescendo | `a_crescendo` | Ataque | Poco común | Acero | ✅ |
| 15 | Escudo Sólido | `e_escudo_solido` | Habilidad | Poco común | Escudo | ✅ |
| 16 | Filo de las Profundidades | `a_filo_de_las_profundidades` | Ataque | Poco común | Acero | ✅ |
| 17 | Golpe Férreo | `a_golpe_ferreo` | Ataque | Poco común | Acero | ✅ |
| 18 | Guardia Sólida | `e_guardia_solida` | Habilidad | Poco común | Escudo | ✅ |
| 19 | Impulso | `m_impulso` | Habilidad | Poco común | Magia | ✅ |
| 20 | Patada | `a_patada` | Ataque | Poco común | Acero | ✅ |
| 21 | Puño Cerrado | `e_puno_cerrado` | Habilidad | Poco común | Escudo | ✅ |
| 22 | Retribución | `e_retribucion` | Habilidad | Poco común | Escudo | ✅ |
| 23 | Semilla Dormida | `m_semilla_dormida` | Habilidad | Poco común | Escudo | ✅ |
| 24 | Talismán Cosido | `m_talisman_cosido` | Habilidad | Poco común | Magia | ✅ |
| 25 | Vitrina | `a_vitrina` | Ataque | Poco común | Acero | ✅ |
| 26 | Último Cartucho | `a_ultimo_cartucho` | Ataque | Poco común | Acero | ✅ |
| 27 | Acaparar | `m_acaparar` | Habilidad | Rara | Magia | ✅ |
| 28 | Cachorro de Lobo | `a_cachorro_de_lobo` | Ataque | Rara | Acero | ✅ |
| 29 | Comodín | `m_comodin` | Habilidad | Rara | Magia | ✅ |
| 30 | Corazonada | `m_corazonada` | Habilidad | Rara | Magia | ✅ |
| 31 | Dado del Destino | `m_dado_del_destino` | Habilidad | Rara | Magia | ✅ |
| 32 | Espejo de Males | `m_espejo_de_males` | Habilidad | Rara | Magia | ✅ |
| 33 | Fortaleza | `e_fortaleza` | Habilidad | Rara | Escudo | ✅ |
| 34 | Fundir el Escudo | `e_fundir_el_escudo` | Habilidad | Rara | Escudo | ✅ |
| 35 | Golpe Justo | `a_golpe_justo` | Ataque | Rara | Acero | ✅ |
| 36 | Mano Llena | `m_mano_llena` | Habilidad | Rara | Magia | ✅ |
| 37 | Matrioska | `e_matrioska` | Habilidad | Rara | Escudo | ✅ |
| 38 | Mercenario | `m_mercenario` | Poder | Rara | Acero | ✅ |
| 39 | Ojo de la Bestia | `m_ojo_de_la_bestia` | Habilidad | Rara | Magia | ✅ |
| 40 | Precio Inflado | `m_precio_inflado` | Habilidad | Rara | Magia | ✅ |
| 41 | Quemar las Naves | `e_quemar_las_naves` | Habilidad | Rara | Escudo | ✅ |
| 42 | Reliquia Prestada | `m_reliquia_prestada` | Habilidad | Rara | Magia | ✅ |
| 43 | Soborno | `a_soborno` | Ataque | Rara | Acero | ✅ |
| 44 | Torre de Cartas | `a_torre_de_cartas` | Ataque | Rara | Acero | ✅ |
| 45 | Tregua | `e_tregua` | Habilidad | Rara | Escudo | ✅ |
| 46 | Ascensión | `m_ascension` | Habilidad | Épica | Épico | ✅ |
| 47 | Baño de Oro | `m_bano_de_oro` | Habilidad | Épica | Magia | ✅ |
| 48 | Carta de Despedida | `m_carta_de_despedida` | Habilidad | Épica | Épico | ✅ |
| 49 | Cheque en Blanco | `m_cheque_en_blanco` | Habilidad | Épica | Magia | ✅ |
| 50 | Corazón de la Bestia | `e_corazon_de_la_bestia` | Habilidad | Épica | Épico | ✅ |
| 51 | Décima Campanada | `a_decima_campanada` | Ataque | Épica | Acero | ✅ |
| 52 | Herencia Maldita | `m_herencia_maldita` | Habilidad | Épica | Magia | ✅ |
| 53 | Lobo Negro | `a_lobo_negro` | Ataque | Épica | Acero | ✅ |
| 54 | Nota Sostenida | `m_nota_sostenida` | Poder | Épica | Magia | ✅ |
| 55 | Primer Deseo | `m_primer_deseo` | Habilidad | Épica | Épico | ✅ |
| 56 | Reflejo Roto | `m_reflejo_roto` | Habilidad | Épica | Magia | ✅ |
| 57 | Revolver la Ceniza | `m_revolver_la_ceniza` | Habilidad | Épica | Magia | ✅ |
| 58 | Tabla de Multiplicar | `m_tabla_de_multiplicar` | Habilidad | Épica | Magia | ✅ |
| 59 | Todo Cuenta | `m_todo_cuenta` | Habilidad | Épica | Magia | ✅ |
| 60 | Al Cuadrado | `m_al_cuadrado` | Habilidad | Legendaria | Épico | ✅ |
| 61 | Altar de Reliquias | `m_altar_de_reliquias` | Habilidad | Legendaria | Épico | ✅ |
| 62 | Biblioteca Infinita | `m_biblioteca_infinita` | Poder | Legendaria | Épico | ✅ |
| 63 | Comprar la Victoria | `m_comprar_la_victoria` | Habilidad | Legendaria | Épico | ✅ |
| 64 | Día de Muertos | `m_dia_de_muertos` | Habilidad | Legendaria | Épico | ✅ |
| 65 | Esperar al Alba | `e_esperar_al_alba` | Habilidad | Legendaria | Escudo | ✅ |
| 66 | Fenrir | `a_fenrir` | Ataque | Legendaria | Épico | ✅ |
| 67 | Golpe Mortal | `ep_golpe_mortal` | Ataque | Legendaria | Épico | ✅ |
| 68 | Igualar | `m_igualar` | Habilidad | Legendaria | Épico | ✅ |
| 69 | La Quimera | `a_la_quimera` | Ataque | Legendaria | Épico | ✅ |
| 70 | Los Cinco Sellos | `m_los_cinco_sellos` | Habilidad | Legendaria | Épico | ✅ |
| 71 | Pira | `m_pira` | Poder | Legendaria | Épico | ✅ |
| 72 | Poder Oculto | `ep_poder_oculto` | Habilidad | Legendaria | Épico | ✅ |
| 73 | Reglas Nuevas | `m_reglas_nuevas` | Poder | Legendaria | Épico | ✅ |
| 74 | Turno Robado | `m_turno_robado` | Habilidad | Legendaria | Épico | ✅ |

## Estados y fichas (14 / 14 animadas)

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
| 8 | Daga Maestra | `t_daga_maestra` | Ataque | Legendaria | Acero | ✅ |
| 9 | Dragón | `t_dragon` | Ataque | Legendaria | Acero | ✅ |
| 10 | El Gran Golpe | `t_el_gran_golpe` | Poder | Legendaria | Épico | ✅ |
| 11 | La Devastadora | `t_la_devastadora` | Ataque | Legendaria | Épico | ✅ |
| 12 | La Inquebrantable | `t_la_inquebrantable` | Ataque | Legendaria | Acero | ✅ |
| 13 | Sello | `t_sello` | Habilidad | Legendaria | Épico | ✅ |
| 14 | Último Deseo | `t_ultimo_deseo` | Poder | Legendaria | Épico | ✅ |
