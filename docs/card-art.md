# Ilustraciones animadas de las cartas

> Generado por `Tools/VfxLab/card_art_status.py` a partir de `Assets/Resources/Game/Data/cards.json` y `Assets/Resources/Game/Cards/Anim/anim.json`. No editar a mano: tras exportar animaciones nuevas con `python Tools/VfxLab/export_game_card_art.py`, ejecutar `python Tools/VfxLab/card_art_status.py` (`--check` comprueba que está al día).

Cada ilustración animada mide 88×64 a 12 fps (24 fotogramas, bucle sin costura) con capa emisiva y sigue `docs/art-style.md`. Se hacen por orden: primero las cartas iniciales de cada héroe, luego las del botín. Las que no tienen animación muestran su ilustración fija (`Cards/Art`).

## Resumen

| Clase | Animadas | Iniciales animadas |
|---|---|---|
| Guerrera | 135 / 135 | 3 / 3 |
| Mago | 135 / 135 | 3 / 3 |
| Pícara | 136 / 136 | 3 / 3 |
| Neutral | 107 / 107 | — |
| Estados y fichas | 14 / 14 | — |
| **Total** | **527 / 527** | |

Ilustración fija: 178 / 527 cartas. Las demás usan un fotograma de su animación.

## Guerrera (135 / 135 animadas)

| # | Carta | Id | Tipo | Rareza | Origen | Animada |
|---|---|---|---|---|---|---|
| 1 | Bloqueo | `bloqueo_base` | Habilidad | Común | Inicial | ✅ |
| 2 | Espadazo | `espadazo_base` | Ataque | Común | Inicial | ✅ |
| 3 | Guardia Férrea | `guardia_ferrea_base` | Habilidad | Común | Inicial | ✅ |
| 4 | Cabezazo | `wr_cabezazo` | Ataque | Común | Acero | ✅ |
| 5 | Cerrar la Guardia | `wr_cerrar_la_guardia` | Habilidad | Común | Escudo | ✅ |
| 6 | Comer Bien | `wr_comer_bien` | Habilidad | Común | Escudo | ✅ |
| 7 | Contener el Brazo | `wr_contener_el_brazo` | Habilidad | Común | Acero | ✅ |
| 8 | Corte Sangriento | `wr_corte_sangriento` | Ataque | Común | Acero | ✅ |
| 9 | Embate Firme | `wr_embate_firme` | Ataque | Común | Acero | ✅ |
| 10 | Empellón | `wr_empellon` | Ataque | Común | Acero | ✅ |
| 11 | Escudo de Sangre | `wr_escudo_sangre` | Habilidad | Común | Escudo | ✅ |
| 12 | Golpe Doble | `wr_golpe_doble` | Ataque | Común | Acero | ✅ |
| 13 | Golpe Imprudente | `wr_golpe_imprudente` | Ataque | Común | Acero | ✅ |
| 14 | Golpe de Rebote | `wr_golpe_de_rebote` | Ataque | Común | Acero | ✅ |
| 15 | Hacha de Verdugo | `wr_hacha_de_verdugo` | WEAPON | Común | Acero | ✅ |
| 16 | Herida Abierta | `wr_herida_abierta` | Habilidad | Común | Magia | ✅ |
| 17 | Lanza Larga | `wr_lanza_larga` | WEAPON | Común | Acero | ✅ |
| 18 | Llamar a Filas | `wr_llamar_a_filas` | Habilidad | Común | Escudo | ✅ |
| 19 | Morderse el Labio | `wr_morderse_el_labio` | Habilidad | Común | Escudo | ✅ |
| 20 | Muro de Acero | `wr_muro_acero` | Habilidad | Común | Escudo | ✅ |
| 21 | Postura Firme | `wr_postura_firme` | Habilidad | Común | Escudo | ✅ |
| 22 | Provocar | `wr_provocar` | Habilidad | Común | Escudo | ✅ |
| 23 | Respirar Hondo | `wr_respirar_hondo` | Habilidad | Común | Escudo | ✅ |
| 24 | Tajo Brutal | `wr_tajo_brutal` | Ataque | Común | Acero | ✅ |
| 25 | Toque de Corneta | `wr_toque_de_corneta` | Habilidad | Común | Escudo | ✅ |
| 26 | Vendaje | `wr_vendaje` | Habilidad | Común | Magia | ✅ |
| 27 | Abrir la Cicatriz | `wr_abrir_la_cicatriz` | Habilidad | Poco común | Magia | ✅ |
| 28 | Aferrarse a la Vida | `wr_aferrarse_a_la_vida` | Habilidad | Poco común | Escudo | ✅ |
| 29 | Aplastar | `wr_aplastar` | Ataque | Poco común | Acero | ✅ |
| 30 | Armadura Hecha Añicos | `wr_armadura_hecha_anicos` | Ataque | Poco común | Acero | ✅ |
| 31 | Contrapeso | `wr_contrapeso` | Habilidad | Poco común | Escudo | ✅ |
| 32 | Costuras | `wr_costuras` | Habilidad | Poco común | Escudo | ✅ |
| 33 | Embestida a Caballo | `wr_embestida_a_caballo` | Ataque | Poco común | Acero | ✅ |
| 34 | Formación Tortuga | `wr_formacion_tortuga` | Habilidad | Poco común | Escudo | ✅ |
| 35 | Fortaleza Interior | `wr_fortaleza_interior` | Poder | Poco común | Magia | ✅ |
| 36 | Grito de Batalla | `wr_grito_batalla` | Habilidad | Poco común | Magia | ✅ |
| 37 | Grito de Guerra | `m_grito_de_guerra` | Habilidad | Poco común | Magia | ✅ |
| 38 | Hachazo Temerario | `wr_hachazo_temerario` | Ataque | Poco común | Acero | ✅ |
| 39 | Juramento de Sangre | `wr_juramento_de_sangre` | Habilidad | Poco común | Magia | ✅ |
| 40 | Lanzar el Arma | `wr_lanzar_el_arma` | Ataque | Poco común | Acero | ✅ |
| 41 | Mangual | `wr_mangual` | WEAPON | Poco común | Acero | ✅ |
| 42 | Muro de Escudos | `wr_muro_de_escudos` | Habilidad | Poco común | Escudo | ✅ |
| 43 | Ojo por Ojo | `wr_ojo_por_ojo` | Ataque | Poco común | Acero | ✅ |
| 44 | Puño de Hierro | `wr_puno_hierro` | Ataque | Poco común | Acero | ✅ |
| 45 | Respiro | `wr_respiro` | Habilidad | Poco común | Escudo | ✅ |
| 46 | Rugido | `wr_rugido` | Habilidad | Poco común | Magia | ✅ |
| 47 | Sangre Hirviente | `wr_sangre_hirviente` | Poder | Poco común | Magia | ✅ |
| 48 | Sangría | `wr_sangria` | Habilidad | Poco común | Magia | ✅ |
| 49 | Sed de Batalla | `wr_sed_batalla` | Ataque | Poco común | Acero | ✅ |
| 50 | Segundo Plato | `wr_segundo_plato` | Habilidad | Poco común | Escudo | ✅ |
| 51 | Soltar el Golpe | `wr_soltar_el_golpe` | Ataque | Poco común | Acero | ✅ |
| 52 | Tragarse el Dolor | `wr_tragarse_el_dolor` | Habilidad | Poco común | Magia | ✅ |
| 53 | Armería | `wr_armeria` | Poder | Rara | Acero | ✅ |
| 54 | Banquete | `wr_banquete` | Ataque | Rara | Acero | ✅ |
| 55 | Cambiar de Arma | `wr_cambiar_de_arma` | Habilidad | Rara | Acero | ✅ |
| 56 | Conjuro de Combate | `m_conjuro` | Ataque | Rara | Magia | ✅ |
| 57 | Coraza Viva | `wr_coraza_viva` | Habilidad | Rara | Escudo | ✅ |
| 58 | Cólera Creciente | `wr_colera_creciente` | Poder | Rara | Acero | ✅ |
| 59 | Deuda de Sangre | `wr_deuda_de_sangre` | Habilidad | Rara | Magia | ✅ |
| 60 | Dolor Compartido | `wr_dolor_compartido` | Habilidad | Rara | Magia | ✅ |
| 61 | Duelo a Muerte | `wr_duelo_a_muerte` | Habilidad | Rara | Escudo | ✅ |
| 62 | Forjar en Combate | `wr_forjar_en_combate` | Habilidad | Rara | Acero | ✅ |
| 63 | Golpe Pesado | `a_golpe_pesado` | Ataque | Rara | Acero | ✅ |
| 64 | Golpe Total | `a_golpe_total` | Ataque | Rara | Acero | ✅ |
| 65 | Golpe de Escudo | `wr_golpe_escudo` | Ataque | Rara | Acero | ✅ |
| 66 | Guadaña | `wr_guadana` | WEAPON | Rara | Acero | ✅ |
| 67 | Herida que no Cierra | `wr_herida_que_no_cierra` | Habilidad | Rara | Magia | ✅ |
| 68 | Hierro en Bruto | `wr_hierro_en_bruto` | Ataque | Rara | Acero | ✅ |
| 69 | Hoja Sedienta | `wr_hoja_sedienta` | Ataque | Rara | Acero | ✅ |
| 70 | Leva Forzosa | `wr_leva_forzosa` | Habilidad | Rara | Escudo | ✅ |
| 71 | Martillo Sísmico | `wr_martillo_sismico` | Ataque | Rara | Acero | ✅ |
| 72 | Muro de Hierro | `wr_muro_de_hierro` | Poder | Rara | Escudo | ✅ |
| 73 | Orgullo de Cicatrices | `wr_orgullo_de_cicatrices` | Poder | Rara | Magia | ✅ |
| 74 | Pacto de Hierro | `wr_pacto_hierro` | Habilidad | Rara | Magia | ✅ |
| 75 | Palanca | `wr_palanca` | Habilidad | Rara | Acero | ✅ |
| 76 | Piedra sobre Piedra | `wr_piedra_sobre_piedra` | Habilidad | Rara | Escudo | ✅ |
| 77 | Piel de Gigante | `wr_piel_de_gigante` | Habilidad | Rara | Escudo | ✅ |
| 78 | Pisotón | `wr_pisoton` | Ataque | Rara | Acero | ✅ |
| 79 | Regeneración | `wr_regeneracion` | Poder | Rara | Magia | ✅ |
| 80 | Represalia | `wr_represalia` | Ataque | Rara | Acero | ✅ |
| 81 | Resorte | `wr_resorte` | Poder | Rara | Acero | ✅ |
| 82 | Sacrificio | `wr_sacrificio` | Ataque | Rara | Acero | ✅ |
| 83 | Segunda Piel | `wr_segunda_piel` | Poder | Rara | Escudo | ✅ |
| 84 | Torbellino de Acero | `wr_torbellino_acero` | Ataque | Rara | Acero | ✅ |
| 85 | Torre | `e_torre` | Habilidad | Rara | Escudo | ✅ |
| 86 | Transfusión | `wr_transfusion` | Habilidad | Rara | Magia | ✅ |
| 87 | ¡A la Carga! | `wr_a_la_carga` | Ataque | Rara | Acero | ✅ |
| 88 | ¡Anda la Osa! | `wr_anda_la_osa` | Ataque | Rara | Acero | ✅ |
| 89 | Aguantar la Respiración | `wr_aguantar_la_respiracion` | Poder | Épica | Magia | ✅ |
| 90 | Al Borde del Abismo | `wr_al_borde_del_abismo` | Ataque | Épica | Acero | ✅ |
| 91 | Baluarte | `e_baluarte` | Habilidad | Épica | Escudo | ✅ |
| 92 | Catapulta | `wr_catapulta` | Ataque | Épica | Acero | ✅ |
| 93 | Ceremonia de Ascenso | `wr_ceremonia_de_ascenso` | Habilidad | Épica | Escudo | ✅ |
| 94 | Colada de Acero | `wr_colada_de_acero` | Habilidad | Épica | Acero | ✅ |
| 95 | Corona de Heridas | `wr_corona_de_heridas` | Ataque | Épica | Acero | ✅ |
| 96 | Despertar del Coloso | `wr_despertar_del_coloso` | Ataque | Épica | Acero | ✅ |
| 97 | Dolor Útil | `wr_dolor_util` | Poder | Épica | Épico | ✅ |
| 98 | Estandarte Clavado | `wr_estandarte_clavado` | Habilidad | Épica | Escudo | ✅ |
| 99 | Furia Desatada | `wr_furia_desatada` | Ataque | Épica | Épico | ✅ |
| 100 | Gran Golpe | `a_gran_golpe` | Ataque | Épica | Acero | ✅ |
| 101 | Gran Muralla | `e_gran_muralla` | Habilidad | Épica | Escudo | ✅ |
| 102 | Herrería Ambulante | `wr_herreria_ambulante` | Poder | Épica | Acero | ✅ |
| 103 | Ira Carmesí | `wr_ira_carmesi` | Ataque | Épica | Épico | ✅ |
| 104 | Latido del Titán | `wr_latido_del_titan` | Poder | Épica | Magia | ✅ |
| 105 | Lección de Dolor | `wr_leccion_de_dolor` | Poder | Épica | Épico | ✅ |
| 106 | Mil Heridas | `wr_mil_heridas` | Ataque | Épica | Acero | ✅ |
| 107 | Muralla de Espejos | `wr_muralla_de_espejos` | Poder | Épica | Escudo | ✅ |
| 108 | Piel de Acero | `wr_piel_acero` | Poder | Épica | Épico | ✅ |
| 109 | Romper el Límite | `wr_romper_el_limite` | Habilidad | Épica | Magia | ✅ |
| 110 | Sangre Llama a Sangre | `wr_sangre_llama_a_sangre` | Ataque | Épica | Acero | ✅ |
| 111 | Tensar el Arco | `wr_tensar_el_arco` | Poder | Épica | Acero | ✅ |
| 112 | Todo el Arsenal | `wr_todo_el_arsenal` | Ataque | Épica | Acero | ✅ |
| 113 | Verdugo Impaciente | `wr_verdugo_impaciente` | Ataque | Épica | Acero | ✅ |
| 114 | Voluntarios | `wr_voluntarios` | Poder | Épica | Escudo | ✅ |
| 115 | Último Asalto | `wr_ultimo_asalto` | Ataque | Épica | Acero | ✅ |
| 116 | Bastión | `ep_bastion` | Habilidad | Legendaria | Épico | ✅ |
| 117 | Berserker | `wr_berserker` | Poder | Legendaria | Épico | ✅ |
| 118 | Corazón Gigante | `wr_corazon_gigante` | Poder | Legendaria | Épico | ✅ |
| 119 | Doblar Escudo | `wr_doblar_escudo` | Habilidad | Legendaria | Épico | ✅ |
| 120 | Ejecución | `ep_ejecucion` | Ataque | Legendaria | Épico | ✅ |
| 121 | El Martirio | `wr_el_martirio` | Ataque | Legendaria | Acero | ✅ |
| 122 | Escudo Impenetrable | `ep_escudo_impenet` | Habilidad | Legendaria | Épico | ✅ |
| 123 | Golpe Vampírico | `wr_golpe_vampirico` | Ataque | Legendaria | Épico | ✅ |
| 124 | Golpe del Juicio | `wr_golpe_del_juicio` | Ataque | Legendaria | Épico | ✅ |
| 125 | La Última Reina | `wr_la_ultima_reina` | Poder | Legendaria | Épico | ✅ |
| 126 | Las Ocho Puertas | `wr_las_ocho_puertas` | Habilidad | Legendaria | Épico | ✅ |
| 127 | Maestra de Armas | `wr_maestra_de_armas` | Poder | Legendaria | Épico | ✅ |
| 128 | Mil Puños | `wr_mil_punos` | Ataque | Legendaria | Épico | ✅ |
| 129 | Moneda de Sangre | `wr_moneda_de_sangre` | Poder | Legendaria | Épico | ✅ |
| 130 | Motor de Sangre | `wr_motor_de_sangre` | Poder | Legendaria | Épico | ✅ |
| 131 | Muralla Infranqueable | `wr_muralla_infranqueable` | Habilidad | Legendaria | Épico | ✅ |
| 132 | Rompemontañas | `wr_rompemontanas` | Ataque | Legendaria | Acero | ✅ |
| 133 | Sin Armadura | `wr_sin_armadura` | Poder | Legendaria | Épico | ✅ |
| 134 | Todos a Una | `wr_todos_a_una` | Ataque | Legendaria | Épico | ✅ |
| 135 | Voluntad de Hierro | `wr_voluntad_hierro` | Poder | Legendaria | Épico | ✅ |

## Mago (135 / 135 animadas)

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
| 11 | Dardo Certero | `mg_dardo_certero` | Ataque | Común | Acero | ✅ |
| 12 | Escudo de Mañana | `mg_escudo_de_manana` | Habilidad | Común | Escudo | ✅ |
| 13 | Escudo de Rocío | `mg_escudo_de_rocio` | Habilidad | Común | Escudo | ✅ |
| 14 | Fiado | `mg_fiado` | Habilidad | Común | Magia | ✅ |
| 15 | Gota | `mg_gota` | Ataque | Común | Acero | ✅ |
| 16 | Grieta | `mg_grieta` | Ataque | Común | Acero | ✅ |
| 17 | Lengua de Fuego | `mg_lengua_fuego` | Ataque | Común | Acero | ✅ |
| 18 | Manto de Brasas | `mg_manto_de_brasas` | Habilidad | Común | Escudo | ✅ |
| 19 | Marea | `mg_marea` | Habilidad | Común | Escudo | ✅ |
| 20 | Muro de Roca | `mg_muro_roca` | Habilidad | Común | Escudo | ✅ |
| 21 | Picahielo | `mg_picahielo` | Ataque | Común | Acero | ✅ |
| 22 | Piedra | `mg_piedra` | Ataque | Común | Acero | ✅ |
| 23 | Rosa de los Vientos | `mg_rosa_de_los_vientos` | Habilidad | Común | Magia | ✅ |
| 24 | Ráfaga | `mg_rafaga` | Ataque | Común | Acero | ✅ |
| 25 | Soplo Helado | `mg_soplo_helado` | Ataque | Común | Acero | ✅ |
| 26 | Tinta Elemental | `mg_tinta_elemental` | Habilidad | Común | Magia | ✅ |
| 27 | Tinta Roja | `mg_tinta_roja` | Habilidad | Común | Acero | ✅ |
| 28 | Varita de Feria | `mg_varita_de_feria` | Habilidad | Común | Magia | ✅ |
| 29 | Visión del Caos | `m_vision_del_caos` | Habilidad | Común | Magia | ✅ |
| 30 | Adelantar el Reloj | `mg_adelantar_el_reloj` | Habilidad | Poco común | Magia | ✅ |
| 31 | Aliento de Dragón | `mg_aliento_de_dragon` | Ataque | Poco común | Acero | ✅ |
| 32 | Bola de Nieve | `mg_bola_de_nieve` | Ataque | Poco común | Acero | ✅ |
| 33 | Burbuja | `mg_burbuja` | Habilidad | Poco común | Escudo | ✅ |
| 34 | Cadena Arcana | `mg_cadena_arcana` | Habilidad | Poco común | Magia | ✅ |
| 35 | Ciclón | `mg_ciclon` | Ataque | Poco común | Acero | ✅ |
| 36 | Concentración | `m_concentracion` | Habilidad | Poco común | Magia | ✅ |
| 37 | Condensar | `mg_condensar` | Habilidad | Poco común | Magia | ✅ |
| 38 | Despertador | `mg_despertador` | Habilidad | Poco común | Magia | ✅ |
| 39 | Envolverse en Llamas | `mg_envolverse_en_llamas` | Habilidad | Poco común | Magia | ✅ |
| 40 | Estaca de Roca | `mg_estaca_de_roca` | Ataque | Poco común | Acero | ✅ |
| 41 | Estalactita | `mg_estalactita` | Ataque | Poco común | Acero | ✅ |
| 42 | Hechizo Menor | `m_hechizo_menor` | Ataque | Poco común | Magia | ✅ |
| 43 | Hechizo Roto | `mg_hechizo_roto` | Habilidad | Poco común | Magia | ✅ |
| 44 | Intereses | `mg_intereses` | Ataque | Poco común | Acero | ✅ |
| 45 | Llamarada | `mg_llamarada` | Ataque | Poco común | Acero | ✅ |
| 46 | Meteoro Perezoso | `mg_meteoro_perezoso` | Ataque | Poco común | Acero | ✅ |
| 47 | Muro de Maná | `e_muro_de_mana` | Habilidad | Poco común | Escudo | ✅ |
| 48 | Ola | `mg_ola` | Ataque | Poco común | Acero | ✅ |
| 49 | Piel de Granito | `mg_piel_granito` | Poder | Poco común | Escudo | ✅ |
| 50 | Quinto Elemento | `mg_quinto_elemento` | Habilidad | Poco común | Magia | ✅ |
| 51 | Reflejo Arcano | `mg_reflejo_arcano` | Habilidad | Poco común | Escudo | ✅ |
| 52 | Runa Trampa | `mg_runa_trampa` | Habilidad | Poco común | Magia | ✅ |
| 53 | Tinta de Plata | `mg_tinta_de_plata` | Habilidad | Poco común | Magia | ✅ |
| 54 | Tres, Dos, Uno | `mg_tres_dos_uno` | Habilidad | Poco común | Magia | ✅ |
| 55 | Vaivén | `mg_vaiven` | Ataque | Poco común | Acero | ✅ |
| 56 | Vapor Hirviente | `mg_vapor_hirviente` | Ataque | Poco común | Acero | ✅ |
| 57 | Viento de Cola | `mg_viento_de_cola` | Habilidad | Poco común | Magia | ✅ |
| 58 | Arremetida | `a_arremetida` | Ataque | Rara | Acero | ✅ |
| 59 | Avivar | `mg_avivar` | Habilidad | Rara | Magia | ✅ |
| 60 | Barrera Mágica | `m_barrera_magica` | Habilidad | Rara | Magia | ✅ |
| 61 | Bolsillo Dimensional | `mg_bolsillo_dimensional` | Habilidad | Rara | Magia | ✅ |
| 62 | Capa de Hierro | `e_capa_hierro` | Habilidad | Rara | Escudo | ✅ |
| 63 | Corriente Ascendente | `mg_corriente` | Habilidad | Rara | Magia | ✅ |
| 64 | Desbordar | `mg_desbordar` | Ataque | Rara | Acero | ✅ |
| 65 | Diluvio | `mg_diluvio` | Ataque | Rara | Acero | ✅ |
| 66 | Ecuación | `mg_ecuacion` | Habilidad | Rara | Magia | ✅ |
| 67 | Embalse Arcano | `mg_embalse_arcano` | Poder | Rara | Magia | ✅ |
| 68 | Embestida | `a_embestida` | Ataque | Rara | Acero | ✅ |
| 69 | Esfera en Espiral | `mg_esfera_en_espiral` | Ataque | Rara | Acero | ✅ |
| 70 | Espiral Arcana | `mg_espiral_arcana` | Ataque | Rara | Acero | ✅ |
| 71 | Familiar de Ceniza | `mg_familiar_de_ceniza` | Poder | Rara | Magia | ✅ |
| 72 | Flecha de Estrellas | `mg_flecha_de_estrellas` | Ataque | Rara | Acero | ✅ |
| 73 | Guerra de Nieve | `mg_guerra_de_nieve` | Ataque | Rara | Acero | ✅ |
| 74 | Hacer Añicos | `mg_hacer_anicos` | Ataque | Rara | Acero | ✅ |
| 75 | Huevo de Dragón | `mg_huevo_de_dragon` | Habilidad | Rara | Magia | ✅ |
| 76 | Invocar Hechizo | `mg_invocar_hechizo` | Habilidad | Rara | Magia | ✅ |
| 77 | Masa Crítica | `mg_masa_critica` | Ataque | Rara | Acero | ✅ |
| 78 | Números Rojos | `mg_numeros_rojos` | Poder | Rara | Magia | ✅ |
| 79 | Ojo del Huracán | `mg_ojo_huracan` | Poder | Rara | Magia | ✅ |
| 80 | Pedir la Luna | `mg_pedir_la_luna` | Habilidad | Rara | Magia | ✅ |
| 81 | Polimorfia | `mg_polimorfia` | Habilidad | Rara | Magia | ✅ |
| 82 | Página en Blanco | `mg_pagina_en_blanco` | Ataque | Rara | Magia | ✅ |
| 83 | Rayo | `m_rayo` | Ataque | Rara | Magia | ✅ |
| 84 | Rayo de Maná | `mg_rayo_de_mana` | Ataque | Rara | Acero | ✅ |
| 85 | Remolino | `mg_remolino` | Habilidad | Rara | Magia | ✅ |
| 86 | Segundero | `mg_segundero` | Poder | Rara | Magia | ✅ |
| 87 | Sucesión | `mg_sucesion` | Ataque | Rara | Acero | ✅ |
| 88 | Terremoto | `mg_terremoto` | Ataque | Rara | Acero | ✅ |
| 89 | Tinta Invisible | `mg_tinta_invisible` | Habilidad | Rara | Magia | ✅ |
| 90 | Avalancha | `mg_avalancha` | Ataque | Épica | Épico | ✅ |
| 91 | Caja Paradoja | `mg_caja_paradoja` | Habilidad | Épica | Épico | ✅ |
| 92 | Cataclismo Perfecto | `mg_cataclismo_perfecto` | Ataque | Épica | Acero | ✅ |
| 93 | Catalizador | `mg_catalizador` | Habilidad | Épica | Magia | ✅ |
| 94 | Chispa Sabia | `mg_chispa_sabia` | Ataque | Épica | Acero | ✅ |
| 95 | Cita Doble | `mg_cita_doble` | Habilidad | Épica | Magia | ✅ |
| 96 | Combustión | `mg_combustion` | Ataque | Épica | Épico | ✅ |
| 97 | Corazón de Glaciar | `mg_corazon_de_glaciar` | Poder | Épica | Magia | ✅ |
| 98 | Corazón Ígneo | `mg_corazon_igneo` | Poder | Épica | Épico | ✅ |
| 99 | Embargo | `mg_embargo` | Habilidad | Épica | Acero | ✅ |
| 100 | Furia | `a_furia` | Ataque | Épica | Acero | ✅ |
| 101 | Intercambio Astral | `mg_intercambio_astral` | Habilidad | Épica | Magia | ✅ |
| 102 | Invierno sin Fin | `mg_invierno_sin_fin` | Poder | Épica | Magia | ✅ |
| 103 | Mil Años de Siesta | `mg_mil_anos_de_siesta` | Habilidad | Épica | Escudo | ✅ |
| 104 | Mil Pájaros | `mg_mil_pajaros` | Ataque | Épica | Acero | ✅ |
| 105 | Multi a Crédito | `mg_multi_a_credito` | Poder | Épica | Magia | ✅ |
| 106 | Números Locos | `mg_numeros_locos` | Habilidad | Épica | Magia | ✅ |
| 107 | Pozo sin Fondo | `mg_pozo_sin_fondo` | Poder | Épica | Magia | ✅ |
| 108 | Reloj Parado | `mg_reloj_parado` | Habilidad | Épica | Magia | ✅ |
| 109 | Sobrecarga | `mg_sobrecarga` | Habilidad | Épica | Magia | ✅ |
| 110 | Tinta de Eco | `mg_tinta_de_eco` | Habilidad | Épica | Épico | ✅ |
| 111 | Ventisca Eterna | `mg_ventisca_eterna` | Poder | Épica | Magia | ✅ |
| 112 | Archimago | `mg_archimago` | Poder | Legendaria | Épico | ✅ |
| 113 | Bancarrota | `mg_bancarrota` | Poder | Legendaria | Épico | ✅ |
| 114 | Bucle Temporal | `mg_bucle_temporal` | Poder | Legendaria | Épico | ✅ |
| 115 | Caos Total | `mg_caos_total` | Habilidad | Legendaria | Épico | ✅ |
| 116 | Cero Absoluto | `mg_cero_absoluto` | Habilidad | Legendaria | Épico | ✅ |
| 117 | Convergencia | `mg_convergencia` | Ataque | Legendaria | Épico | ✅ |
| 118 | Descarga | `ep_descarga` | Ataque | Legendaria | Épico | ✅ |
| 119 | Déjà Vu | `mg_deja_vu` | Habilidad | Legendaria | Épico | ✅ |
| 120 | El Día Señalado | `mg_el_dia_senalado` | Poder | Legendaria | Épico | ✅ |
| 121 | Era Glacial | `mg_era_glacial` | Poder | Legendaria | Épico | ✅ |
| 122 | Escudo Arcano | `ep_escudo_arcano` | Habilidad | Legendaria | Épico | ✅ |
| 123 | Gran Conjunción | `mg_gran_conjuncion` | Poder | Legendaria | Épico | ✅ |
| 124 | Grimorio Viviente | `mg_grimorio_viviente` | Poder | Legendaria | Épico | ✅ |
| 125 | Ley del Ciclo | `mg_ley_del_ciclo` | Poder | Legendaria | Épico | ✅ |
| 126 | Libro de Monstruos | `mg_libro_de_monstruos` | Habilidad | Legendaria | Épico | ✅ |
| 127 | Magia Salvaje | `mg_magia_salvaje` | Poder | Legendaria | Épico | ✅ |
| 128 | Movimiento Perpetuo | `mg_movimiento_perpetuo` | Poder | Legendaria | Épico | ✅ |
| 129 | Potencia | `mg_potencia` | Habilidad | Legendaria | Épico | ✅ |
| 130 | Reacción en Cadena | `mg_reaccion_en_cadena` | Poder | Legendaria | Épico | ✅ |
| 131 | Reactor | `mg_reactor` | Poder | Legendaria | Épico | ✅ |
| 132 | Supernova | `mg_supernova` | Ataque | Legendaria | Acero | ✅ |
| 133 | Tinta de Oro | `mg_tinta_de_oro` | Habilidad | Legendaria | Épico | ✅ |
| 134 | Tormenta | `ep_tormenta` | Ataque | Legendaria | Épico | ✅ |
| 135 | Volver Atrás | `mg_volver_atras` | Habilidad | Legendaria | Épico | ✅ |

## Pícara (136 / 136 animadas)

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
| 13 | Dedos Ágiles | `r_dedos_agiles` | Habilidad | Común | Escudo | ✅ |
| 14 | Deshacerse | `r_deshacerse` | Habilidad | Común | Escudo | ✅ |
| 15 | Ficha de Dominó | `r_ficha_de_domino` | Ataque | Común | Acero | ✅ |
| 16 | Finta Doble | `r_finta_doble` | Habilidad | Común | Escudo | ✅ |
| 17 | Lanzar la Daga | `r_lanzar_la_daga` | Ataque | Común | Acero | ✅ |
| 18 | Lluvia de Dagas | `r_lluvia_de_dagas` | Ataque | Común | Acero | ✅ |
| 19 | Mano Izquierda | `r_mano_izquierda` | Ataque | Común | Acero | ✅ |
| 20 | Marcar Objetivo | `r_marcar_objetivo` | Habilidad | Común | Magia | ✅ |
| 21 | Navajazo | `r_navajazo` | Ataque | Común | Acero | ✅ |
| 22 | Paso Atrás | `r_paso_atras` | Habilidad | Común | Escudo | ✅ |
| 23 | Patada Baja | `r_patada_baja` | Ataque | Común | Acero | ✅ |
| 24 | Pinchazo | `r_pinchazo` | Ataque | Común | Acero | ✅ |
| 25 | Quiebro | `r_quiebro` | Habilidad | Común | Escudo | ✅ |
| 26 | Rodar | `r_rodar` | Habilidad | Común | Escudo | ✅ |
| 27 | Tajo Veloz | `r_tajo_veloz` | Ataque | Común | Acero | ✅ |
| 28 | Tentar a la Suerte | `r_tentar_a_la_suerte` | Habilidad | Común | Magia | ✅ |
| 29 | Tirar y Cortar | `r_tirar_y_cortar` | Ataque | Común | Acero | ✅ |
| 30 | Veneno Dulce | `r_veneno_dulce` | Habilidad | Común | Magia | ✅ |
| 31 | Voltereta | `r_voltereta` | Habilidad | Común | Escudo | ✅ |
| 32 | Agilidad | `e_agilidad` | Habilidad | Poco común | Escudo | ✅ |
| 33 | Barrido de Cartas | `r_barrido_de_cartas` | Ataque | Poco común | Acero | ✅ |
| 34 | Bolsa de Trucos | `r_bolsa_de_trucos` | Habilidad | Poco común | Escudo | ✅ |
| 35 | Cambiazo | `r_cambiazo` | Habilidad | Poco común | Escudo | ✅ |
| 36 | Cobrar el Favor | `r_cobrar_el_favor` | Ataque | Poco común | Acero | ✅ |
| 37 | Contraataque | `r_contraataque` | Habilidad | Poco común | Escudo | ✅ |
| 38 | Cortar la Baraja | `r_cortar_la_baraja` | Habilidad | Poco común | Magia | ✅ |
| 39 | Corte Rápido | `a_corte_rapido` | Ataque | Poco común | Acero | ✅ |
| 40 | Doble Filo | `r_doble_filo` | Ataque | Poco común | Acero | ✅ |
| 41 | Escudo Reactivo | `e_escudo_reactivo` | Habilidad | Poco común | Escudo | ✅ |
| 42 | Farol | `r_farol` | Habilidad | Poco común | Magia | ✅ |
| 43 | Gemelas Sospechosas | `r_gemelas_sospechosas` | Ataque | Poco común | Acero | ✅ |
| 44 | Golpe Desesperado | `r_golpe_desesperado` | Ataque | Poco común | Acero | ✅ |
| 45 | Golpe de Gracia | `r_golpe_de_gracia` | Ataque | Poco común | Acero | ✅ |
| 46 | Golpe de Suerte | `r_golpe_de_suerte` | Ataque | Poco común | Acero | ✅ |
| 47 | Guardia Evasiva | `r_guardia_evasiva` | Habilidad | Poco común | Escudo | ✅ |
| 48 | Hoja Envenenada | `r_hoja_envenenada` | Habilidad | Poco común | Magia | ✅ |
| 49 | Instinto | `a_instinto` | Ataque | Poco común | Acero | ✅ |
| 50 | Juego de Manos | `r_juego_de_manos` | Habilidad | Poco común | Magia | ✅ |
| 51 | Manto Raído | `r_manto_raido` | Habilidad | Poco común | Escudo | ✅ |
| 52 | Muro de Humo | `r_muro_de_humo` | Habilidad | Poco común | Escudo | ✅ |
| 53 | Puñalada Trapera | `r_punalada_trapera` | Ataque | Poco común | Acero | ✅ |
| 54 | Reflejos | `r_reflejos` | Poder | Poco común | Magia | ✅ |
| 55 | Retirada a Tiempo | `r_retirada_a_tiempo` | Habilidad | Poco común | Escudo | ✅ |
| 56 | Reventar la Ampolla | `r_reventar_la_ampolla` | Habilidad | Poco común | Magia | ✅ |
| 57 | Rotación | `r_rotacion` | Habilidad | Poco común | Magia | ✅ |
| 58 | Señuelo | `r_senuelo` | Habilidad | Poco común | Escudo | ✅ |
| 59 | Sombra Esquiva | `r_sombra_esquiva` | Habilidad | Poco común | Escudo | ✅ |
| 60 | Tajo | `a_tajo` | Ataque | Poco común | Acero | ✅ |
| 61 | Veneno | `m_veneno` | Habilidad | Poco común | Magia | ✅ |
| 62 | Amaño | `r_amano` | Habilidad | Rara | Magia | ✅ |
| 63 | Baraja de Cuchillos | `r_baraja_de_cuchillos` | Habilidad | Rara | Magia | ✅ |
| 64 | Capa de Sombras | `r_capa_de_sombras` | Habilidad | Rara | Escudo | ✅ |
| 65 | Cartas Voladoras | `r_cartas_voladoras` | Ataque | Rara | Acero | ✅ |
| 66 | Clones de Sombra | `r_clones_de_sombra` | Habilidad | Rara | Magia | ✅ |
| 67 | Compás | `r_compas` | Poder | Rara | Magia | ✅ |
| 68 | Contagio | `r_contagio` | Habilidad | Rara | Magia | ✅ |
| 69 | Corte Afortunado | `r_corte_afortunado` | Ataque | Rara | Acero | ✅ |
| 70 | Cóctel | `r_coctel` | Habilidad | Rara | Magia | ✅ |
| 71 | Dagas Ocultas | `r_dagas_ocultas` | Habilidad | Rara | Magia | ✅ |
| 72 | Desenvainar | `r_desenvainar` | Habilidad | Rara | Magia | ✅ |
| 73 | Desvalijar | `r_desvalijar` | Ataque | Rara | Acero | ✅ |
| 74 | Hacerse la Muerta | `r_hacerse_la_muerta` | Habilidad | Rara | Escudo | ✅ |
| 75 | Hilo de Marioneta | `r_hilo_de_marioneta` | Poder | Rara | Escudo | ✅ |
| 76 | Hoja Única | `r_hoja_unica` | Ataque | Rara | Acero | ✅ |
| 77 | Lluvia de Monedas | `r_lluvia_de_monedas` | Ataque | Rara | Acero | ✅ |
| 78 | Mano de Póker | `r_mano_de_poker` | Ataque | Rara | Acero | ✅ |
| 79 | Manos Largas | `r_manos_largas` | Habilidad | Rara | Magia | ✅ |
| 80 | Mercado Negro | `r_mercado_negro` | Habilidad | Rara | Magia | ✅ |
| 81 | Moneda al Aire | `r_moneda_al_aire` | Habilidad | Rara | Magia | ✅ |
| 82 | Nido de Víboras | `r_nido_de_viboras` | Poder | Rara | Magia | ✅ |
| 83 | Ojo Clínico | `r_ojo_clinico` | Poder | Rara | Magia | ✅ |
| 84 | Plancha de Imprenta | `r_plancha_de_imprenta` | Habilidad | Rara | Magia | ✅ |
| 85 | Racha | `r_racha` | Ataque | Rara | Acero | ✅ |
| 86 | Rebuscar | `r_rebuscar` | Habilidad | Rara | Magia | ✅ |
| 87 | Ráfaga de Cortes | `r_rafaga_de_cortes` | Ataque | Rara | Acero | ✅ |
| 88 | Tirar los Dados | `r_tirar_los_dados` | Habilidad | Rara | Magia | ✅ |
| 89 | Torbellino | `m_torbellino` | Ataque | Rara | Magia | ✅ |
| 90 | Toxina Madura | `r_toxina_madura` | Habilidad | Rara | Magia | ✅ |
| 91 | Vaciar Bolsillos | `r_vaciar_bolsillos` | Habilidad | Rara | Magia | ✅ |
| 92 | Abanico de Cuchillas | `r_abanico_de_cuchillas` | Ataque | Épica | Acero | ✅ |
| 93 | Astucia | `r_astucia` | Habilidad | Épica | Magia | ✅ |
| 94 | Certificado de Autenticidad | `r_certificado` | Habilidad | Épica | Magia | ✅ |
| 95 | Dama de la Suerte | `r_dama_de_la_suerte` | Poder | Épica | Magia | ✅ |
| 96 | Danza de Sombras | `r_danza_de_sombras` | Poder | Épica | Magia | ✅ |
| 97 | El Plan | `r_el_plan` | Habilidad | Épica | Épico | ✅ |
| 98 | Estilo Propio | `r_estilo_propio` | Habilidad | Épica | Escudo | ✅ |
| 99 | Estocada Oportuna | `r_estocada_oportuna` | Ataque | Épica | Acero | ✅ |
| 100 | Firma Falsa | `r_firma_falsa` | Poder | Épica | Magia | ✅ |
| 101 | Fortuna Audaz | `r_fortuna_audaz` | Poder | Épica | Épico | ✅ |
| 102 | Huella Fantasma | `r_huella_fantasma` | Poder | Épica | Épico | ✅ |
| 103 | Invertir en Una Misma | `r_invertir_en_una_misma` | Poder | Épica | Magia | ✅ |
| 104 | Maestra de Dagas | `r_maestra_de_dagas` | Poder | Épica | Épico | ✅ |
| 105 | Manos de Seda | `r_manos_de_seda` | Poder | Épica | Magia | ✅ |
| 106 | Moneda con Filo | `r_moneda_con_filo` | Poder | Épica | Acero | ✅ |
| 107 | Número Trece | `r_numero_trece` | Poder | Épica | Épico | ✅ |
| 108 | Preparación | `r_preparacion` | Habilidad | Épica | Magia | ✅ |
| 109 | Pulso Venenoso | `r_pulso_venenoso` | Poder | Épica | Magia | ✅ |
| 110 | Pólvora en la Manga | `r_polvora_en_la_manga` | Poder | Épica | Magia | ✅ |
| 111 | Rapiña | `r_rapina` | Poder | Épica | Épico | ✅ |
| 112 | Remate | `r_remate` | Ataque | Épica | Acero | ✅ |
| 113 | Ruleta del Verdugo | `r_ruleta_del_verdugo` | Habilidad | Épica | Magia | ✅ |
| 114 | Sombra Gemela | `r_sombra_gemela` | Poder | Épica | Épico | ✅ |
| 115 | Sombra Larga | `r_sombra_larga` | Poder | Épica | Acero | ✅ |
| 116 | Tirar Hasta Ganar | `r_tirar_hasta_ganar` | Habilidad | Épica | Magia | ✅ |
| 117 | Todo o Nada | `r_todo_o_nada` | Habilidad | Épica | Acero | ✅ |
| 118 | Último Acto | `r_ultimo_acto` | Ataque | Épica | Acero | ✅ |
| 119 | Asesina | `r_asesina` | Poder | Legendaria | Épico | ✅ |
| 120 | Cadena Perfecta | `r_cadena_perfecta` | Poder | Legendaria | Épico | ✅ |
| 121 | Cultivo | `r_cultivo` | Habilidad | Legendaria | Épico | ✅ |
| 122 | Daga Madre | `r_daga_madre` | Poder | Legendaria | Épico | ✅ |
| 123 | Dos en Una | `r_dos_en_una` | Poder | Legendaria | Épico | ✅ |
| 124 | Fábrica de Copias | `r_fabrica_de_copias` | Poder | Legendaria | Épico | ✅ |
| 125 | Identidad Falsa | `r_identidad_falsa` | Habilidad | Legendaria | Épico | ✅ |
| 126 | Lluvia de Golpes | `ep_lluvia_de_golpes` | Ataque | Legendaria | Épico | ✅ |
| 127 | Mazo Impecable | `ep_mazo_impecable` | Ataque | Legendaria | Épico | ✅ |
| 128 | Mil Cortes | `r_mil_cortes` | Ataque | Legendaria | Épico | ✅ |
| 129 | Más Rápida que la Vista | `r_mas_rapida_que_la_vista` | Poder | Legendaria | Épico | ✅ |
| 130 | Nada que Perder | `r_nada_que_perder` | Poder | Legendaria | Épico | ✅ |
| 131 | Obra Maestra | `r_obra_maestra` | Habilidad | Legendaria | Épico | ✅ |
| 132 | Plaga Eterna | `r_plaga_eterna` | Poder | Legendaria | Épico | ✅ |
| 133 | Ritmo Letal | `r_ritmo_letal` | Poder | Legendaria | Épico | ✅ |
| 134 | Robo del Siglo | `r_robo_del_siglo` | Ataque | Legendaria | Épico | ✅ |
| 135 | Tormenta de Acero | `r_tormenta_de_acero` | Poder | Legendaria | Épico | ✅ |
| 136 | Tormenta de Veneno | `ep_tormenta_veneno` | Habilidad | Legendaria | Épico | ✅ |

## Neutral (107 / 107 animadas)

| # | Carta | Id | Tipo | Rareza | Origen | Animada |
|---|---|---|---|---|---|---|
| 1 | Carrerilla | `m_carrerilla` | Habilidad | Común | Magia | ✅ |
| 2 | Diapasón | `m_diapason` | Habilidad | Común | Magia | ✅ |
| 3 | Garra de la Bestia | `a_garra_de_la_bestia` | Ataque | Común | Acero | ✅ |
| 4 | Nudo en el Pañuelo | `m_nudo_en_el_panuelo` | Habilidad | Común | Magia | ✅ |
| 5 | Parada | `e_parada` | Habilidad | Común | Escudo | ✅ |
| 6 | Puñetazo | `a_punio` | Ataque | Común | Acero | ✅ |
| 7 | Recepción | `e_recepcion` | Habilidad | Común | Escudo | ✅ |
| 8 | Rosquilla | `m_rosquilla` | Habilidad | Común | Escudo | ✅ |
| 9 | Saque Flotante | `a_saque_flotante` | Ataque | Común | Acero | ✅ |
| 10 | Tirachinas | `a_tirachinas` | Ataque | Común | Acero | ✅ |
| 11 | Todo Sirve | `e_todo_sirve` | Habilidad | Común | Escudo | ✅ |
| 12 | Visión | `m_vision` | Habilidad | Común | Magia | ✅ |
| 13 | Absorción | `m_absorcion` | Habilidad | Poco común | Magia | ✅ |
| 14 | Atajo | `m_atajo` | Habilidad | Poco común | Magia | ✅ |
| 15 | Brújula Vieja | `m_brujula_vieja` | Habilidad | Poco común | Magia | ✅ |
| 16 | Cola de la Bestia | `e_cola_de_la_bestia` | Habilidad | Poco común | Escudo | ✅ |
| 17 | Colmillo de la Bestia | `a_colmillo_de_la_bestia` | Ataque | Poco común | Acero | ✅ |
| 18 | Crescendo | `a_crescendo` | Ataque | Poco común | Acero | ✅ |
| 19 | Enviar la Carta | `a_enviar_la_carta` | Ataque | Poco común | Acero | ✅ |
| 20 | Escudo Sólido | `e_escudo_solido` | Habilidad | Poco común | Escudo | ✅ |
| 21 | Filo de las Profundidades | `a_filo_de_las_profundidades` | Ataque | Poco común | Acero | ✅ |
| 22 | Golpe Férreo | `a_golpe_ferreo` | Ataque | Poco común | Acero | ✅ |
| 23 | Guardia Sólida | `e_guardia_solida` | Habilidad | Poco común | Escudo | ✅ |
| 24 | Impulso | `m_impulso` | Habilidad | Poco común | Magia | ✅ |
| 25 | Líbero | `e_libero` | Habilidad | Poco común | Escudo | ✅ |
| 26 | Memorizar | `m_memorizar` | Habilidad | Poco común | Magia | ✅ |
| 27 | Patada | `a_patada` | Ataque | Poco común | Acero | ✅ |
| 28 | Puño Cerrado | `e_puno_cerrado` | Habilidad | Poco común | Escudo | ✅ |
| 29 | Remate Rápido | `a_remate_rapido` | Ataque | Poco común | Acero | ✅ |
| 30 | Retribución | `e_retribucion` | Habilidad | Poco común | Escudo | ✅ |
| 31 | Semilla Dormida | `m_semilla_dormida` | Habilidad | Poco común | Escudo | ✅ |
| 32 | Talismán Cosido | `m_talisman_cosido` | Habilidad | Poco común | Magia | ✅ |
| 33 | Vitrina | `a_vitrina` | Ataque | Poco común | Acero | ✅ |
| 34 | ¡Gira, Gira! | `a_gira_gira` | Ataque | Poco común | Acero | ✅ |
| 35 | Último Cartucho | `a_ultimo_cartucho` | Ataque | Poco común | Acero | ✅ |
| 36 | Acaparar | `m_acaparar` | Habilidad | Rara | Magia | ✅ |
| 37 | Cachorro de Lobo | `a_cachorro_de_lobo` | Ataque | Rara | Acero | ✅ |
| 38 | Colocación | `m_colocacion` | Habilidad | Rara | Magia | ✅ |
| 39 | Comodín | `m_comodin` | Habilidad | Rara | Magia | ✅ |
| 40 | Corazonada | `m_corazonada` | Habilidad | Rara | Magia | ✅ |
| 41 | Dado del Destino | `m_dado_del_destino` | Habilidad | Rara | Magia | ✅ |
| 42 | En un Descanso | `m_en_un_descanso` | Habilidad | Rara | Magia | ✅ |
| 43 | Espejo de Males | `m_espejo_de_males` | Habilidad | Rara | Magia | ✅ |
| 44 | Fortaleza | `e_fortaleza` | Habilidad | Rara | Escudo | ✅ |
| 45 | Fundir el Escudo | `e_fundir_el_escudo` | Habilidad | Rara | Escudo | ✅ |
| 46 | Golpe Justo | `a_golpe_justo` | Ataque | Rara | Acero | ✅ |
| 47 | Mano Llena | `m_mano_llena` | Habilidad | Rara | Magia | ✅ |
| 48 | Matrioska | `e_matrioska` | Habilidad | Rara | Escudo | ✅ |
| 49 | Muerte Súbita | `a_muerte_subita` | Ataque | Rara | Acero | ✅ |
| 50 | Ojo de la Bestia | `m_ojo_de_la_bestia` | Habilidad | Rara | Magia | ✅ |
| 51 | Ojo que Copia | `m_ojo_que_copia` | Habilidad | Rara | Magia | ✅ |
| 52 | Precio Inflado | `m_precio_inflado` | Habilidad | Rara | Magia | ✅ |
| 53 | Quemar las Naves | `e_quemar_las_naves` | Habilidad | Rara | Escudo | ✅ |
| 54 | Reliquia Prestada | `m_reliquia_prestada` | Habilidad | Rara | Magia | ✅ |
| 55 | Reunir Energía | `m_reunir_energia` | Habilidad | Rara | Magia | ✅ |
| 56 | Se Busca | `a_se_busca` | Ataque | Rara | Acero | ✅ |
| 57 | Soborno | `a_soborno` | Ataque | Rara | Acero | ✅ |
| 58 | Torre de Cartas | `a_torre_de_cartas` | Ataque | Rara | Acero | ✅ |
| 59 | Tregua | `e_tregua` | Habilidad | Rara | Escudo | ✅ |
| 60 | Tres Sables | `a_tres_sables` | Ataque | Rara | Acero | ✅ |
| 61 | Vender un Monorraíl | `m_vender_un_monorrail` | Habilidad | Rara | Magia | ✅ |
| 62 | ¡Buenas Noticias! | `m_buenas_noticias` | Habilidad | Rara | Magia | ✅ |
| 63 | Ascensión | `m_ascension` | Habilidad | Épica | Épico | ✅ |
| 64 | Barajar Dos Mazos | `m_barajar_dos_mazos` | Habilidad | Épica | Magia | ✅ |
| 65 | Baño de Oro | `m_bano_de_oro` | Habilidad | Épica | Magia | ✅ |
| 66 | Carta de Despedida | `m_carta_de_despedida` | Habilidad | Épica | Épico | ✅ |
| 67 | Cheque en Blanco | `m_cheque_en_blanco` | Habilidad | Épica | Magia | ✅ |
| 68 | Cien Poemas | `m_cien_poemas` | Habilidad | Épica | Magia | ✅ |
| 69 | Contrato de Estrellas | `m_contrato_de_estrellas` | Poder | Épica | Magia | ✅ |
| 70 | Corazón de la Bestia | `e_corazon_de_la_bestia` | Habilidad | Épica | Épico | ✅ |
| 71 | Décima Campanada | `a_decima_campanada` | Ataque | Épica | Acero | ✅ |
| 72 | Fruta Maldita | `m_fruta_maldita` | Habilidad | Épica | Épico | ✅ |
| 73 | Grano en el Tablero | `a_grano_en_el_tablero` | Ataque | Épica | Acero | ✅ |
| 74 | Haikú | `m_haiku` | Habilidad | Épica | Magia | ✅ |
| 75 | Herencia Maldita | `m_herencia_maldita` | Habilidad | Épica | Magia | ✅ |
| 76 | Lobo Negro | `a_lobo_negro` | Ataque | Épica | Acero | ✅ |
| 77 | Mercenario | `m_mercenario` | Poder | Épica | Acero | ✅ |
| 78 | Nota Sostenida | `m_nota_sostenida` | Poder | Épica | Magia | ✅ |
| 79 | Orden Absoluta | `m_orden_absoluta` | Habilidad | Épica | Magia | ✅ |
| 80 | Perder la Cabeza | `a_perder_la_cabeza` | Ataque | Épica | Acero | ✅ |
| 81 | Primer Deseo | `m_primer_deseo` | Habilidad | Épica | Épico | ✅ |
| 82 | Reflejo Roto | `m_reflejo_roto` | Habilidad | Épica | Magia | ✅ |
| 83 | Revolver la Ceniza | `m_revolver_la_ceniza` | Habilidad | Épica | Magia | ✅ |
| 84 | Segunda Marcha | `a_segunda_marcha` | Habilidad | Épica | Acero | ✅ |
| 85 | Tabla de Multiplicar | `m_tabla_de_multiplicar` | Habilidad | Épica | Magia | ✅ |
| 86 | Todo Cuenta | `m_todo_cuenta` | Habilidad | Épica | Magia | ✅ |
| 87 | Una Sola Sílaba | `m_una_sola_silaba` | Habilidad | Épica | Magia | ✅ |
| 88 | Voluntad del Rey | `m_voluntad_del_rey` | Habilidad | Épica | Épico | ✅ |
| 89 | Al Cuadrado | `m_al_cuadrado` | Habilidad | Legendaria | Épico | ✅ |
| 90 | Altar de Reliquias | `m_altar_de_reliquias` | Habilidad | Legendaria | Épico | ✅ |
| 91 | Biblioteca Infinita | `m_biblioteca_infinita` | Poder | Legendaria | Épico | ✅ |
| 92 | Comprar la Victoria | `m_comprar_la_victoria` | Habilidad | Legendaria | Épico | ✅ |
| 93 | Día de Muertos | `m_dia_de_muertos` | Habilidad | Legendaria | Épico | ✅ |
| 94 | Esperar al Alba | `e_esperar_al_alba` | Habilidad | Legendaria | Escudo | ✅ |
| 95 | Fenrir | `a_fenrir` | Ataque | Legendaria | Épico | ✅ |
| 96 | Golpe Mortal | `ep_golpe_mortal` | Ataque | Legendaria | Épico | ✅ |
| 97 | Igualar | `m_igualar` | Habilidad | Legendaria | Épico | ✅ |
| 98 | Jaque Mate | `a_jaque_mate` | Ataque | Legendaria | Épico | ✅ |
| 99 | La Quimera | `a_la_quimera` | Ataque | Legendaria | Épico | ✅ |
| 100 | Los Cinco Sellos | `m_los_cinco_sellos` | Habilidad | Legendaria | Épico | ✅ |
| 101 | Pira | `m_pira` | Poder | Legendaria | Épico | ✅ |
| 102 | Poder Oculto | `ep_poder_oculto` | Habilidad | Legendaria | Épico | ✅ |
| 103 | Reglas Nuevas | `m_reglas_nuevas` | Poder | Legendaria | Épico | ✅ |
| 104 | Réquiem | `m_requiem` | Habilidad | Legendaria | Épico | ✅ |
| 105 | Turno Robado | `m_turno_robado` | Habilidad | Legendaria | Épico | ✅ |
| 106 | Una Vez Más | `m_una_vez_mas` | Habilidad | Legendaria | Épico | ✅ |
| 107 | Unidad Dobladora | `m_unidad_dobladora` | Habilidad | Legendaria | Épico | ✅ |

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
