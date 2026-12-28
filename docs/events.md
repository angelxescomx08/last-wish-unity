# Eventos de Last Wish — catálogo y seguimiento

350 eventos, 29 historias enlazadas y 12 encuentros de varias etapas. Cada uno se juega en su propia escena, sobre el fondo del piso (`Places.Floor`): quien está en ella y lo que hay delante. Hay 51 reliquias que solo dan los eventos (`Domain/EventRelics.cs`).

La fuente editable es `docs/events-catalog.json`. Ejecuta `python Tools/GenerateEvents.py` para regenerar el catálogo C# y esta lista; `--check` detecta desajustes. `scene` va a `Resources/Game/Data/events.json` (lo lee `EventScene`): `hour` es la luz sobre quien está en ella; `place`, `weather` y `twist` dicen dónde se imaginó y no salen en el juego, porque el fondo es uno por piso; `actor` es una hoja de enemigo o `npc:` y un personaje de sala; `prop`, uno de los objetos de `Tools/SpriteEvents` (o `foe:` y una hoja de enemigo).

## Reglas de aparición y resolución

- Los pisos 1 a 4 tienen sucesos propios. Más de 100 solo salen en los pisos infinitos (`minFloor` 5 o más; los últimos, desde el 20): a partir del piso 5, seis de cada diez salas buscan primero entre ellos.
- Cada sala selecciona una rareza entre las disponibles con pesos 50/28/14/6/2 (Común/Poco común/Raro/Épico/Legendario), y luego un evento de esa rareza. Son pesos de categoría, no porcentajes por evento. La suerte no altera la aparición de sucesos.
- Cada evento aparece una vez por partida. Si se agota el conjunto de eventos independientes del piso, se reutiliza Monedas entre las grietas para que siempre exista un encuentro.
- Las 29 historias enlazadas se desbloquean solo al aceptar la opción indicada. El próximo capítulo tiene prioridad en la siguiente sala de evento de un piso permitido; espera si aún estás demasiado arriba. Puede aparecer en el mismo piso si cumple su mínimo. Si rechazas continuar, no hay más capítulos. En los cuatro relatos con bifurcación, la elección central abre un solo final; el otro no puede aparecer.
- No hay combate obligatorio ni cambios del mapa. Los eventos de varias etapas permiten entrar, decidir y comprar dentro de la misma sala. Salir siempre está disponible; una entrada ya pagada no se devuelve.
- Los sacrificios de vida y vida máxima se validan antes de cobrar; siempre conservas al menos 1. La pérdida de vida máxima es permanente durante la partida y limita tu vida actual. El daño de un fallo tampoco mata.
- Quien juega elige qué carta mejora, pierde, copia o se vuelve dorada, al terminar el evento (`DeckChoice` `upgrade`, `burn`, `copy`, `gild`); no se elimina la última. Las cartas que ofrece un evento son tres, de las estrellas que dice o más, y se queda con una (`offer`).
- Las reliquias de `EventRelics` solo salen de aquí: ni cofres, ni jefes, ni tienda, ni gachapón. No se permite comprar una que ya posees. Los precios de eventos son fijos: no usan descuentos, vales ni multiplicador de oro de Pruebas. Las ganancias sí pasan por el mecanismo normal de intereses.
- Reabrir una sala conserva su sesión, decisiones y resultado. Cada elección se aplica una vez. Las salas usan semillas independientes; abrirlas no consume la aleatoriedad de combate, tienda o mapa.
- `RunState.EventHistory` guarda por partida las decisiones, el piso, la sala y los resultados; `EventFlags` conserva las marcas de las cadenas. No añade guardado en disco (el juego actualmente no guarda partidas).

## Lista de seguimiento

| # | ID | Evento | Rareza | Pisos | Requiere | Enlaza con | Etapas | Escena | Reliquia propia |
|---|---|---|---|---|---|---|---|---|---|
| 1 | `scattered_coins` | Monedas entre las grietas | Común | 1+ | — | — | 1 | crypt, coins | — |
| 2 | `forgotten_chest` | El cofre que respira | Común | 1+ | — | — | 1 | crypt, chest | — |
| 3 | `bottle_vendor` | El vendedor de botellas vacías | Poco común | 1+ | — | — | 1 | street, npc:merchant, stall | — |
| 4 | `blood_altar` | El altar de las ocho gotas | Raro | 1+ | — | — | 1 | cathedral, altar | — |
| 5 | `whispering_well` | El pozo de los susurros | Poco común | 1+ | — | — | 1 | crypt, well | — |
| 6 | `forgetting_pool` | La poza del olvido | Raro | 2+ | — | — | 1 | cistern, pool | — |
| 7 | `relic_peddler` | El buhonero de los bolsillos | Raro | 1+ | — | — | 1 | street, npc:pack_seller, stall | `rabbit_foot` |
| 8 | `masked_bazaar` | El bazar de las tres máscaras | Épico | 1+ | — | — | 2 | theatre, illusionist, mask | — |
| 9 | `weary_guard` | La guardia que aún espera | Común | 1 | — | — | 1 | prison, squire, fire | — |
| 10 | `rat_cook` | El cocinero de las ratas | Poco común | 1 | — | — | 1 | cistern, rat, cauldron | `rat_ladle` |
| 11 | `root_spring` | El manantial de raíces | Común | 1 | — | — | 1 | garden, pool | — |
| 12 | `rusty_training` | El maestro de madera | Poco común | 1 | — | — | 1 | ramparts, mannequin | `wooden_medal` |
| 13 | `spore_garden` | El jardín que escucha | Raro | 1 | — | — | 1 | fungal, mycelid | — |
| 14 | `collapsed_stair` | Los escalones rotos | Común | 1 | — | — | 1 | crypt, basket | — |
| 15 | `bone_scribe` | El escriba de hueso | Común | 2 | — | — | 1 | library, skeleton, books | — |
| 16 | `red_surgeon` | El cirujano carmesí | Raro | 2 | — | — | 1 | laboratory, plaguedoctor | — |
| 17 | `sunken_safe` | La caja de la cisterna | Poco común | 2 | — | — | 1 | cistern, chest | — |
| 18 | `silent_choir` | El coro sin garganta | Raro | 2 | — | — | 1 | cathedral, wraith, organ | `mute_score` |
| 19 | `grieving_statue` | La estatua que llora sal | Poco común | 2 | — | — | 1 | cathedral, statue | `salt_tear` |
| 20 | `crypt_auditor` | El auditor de la cripta | Épico | 2 | — | — | 2 | prison, skeleton, table | `audit_stamp` |
| 21 | `frost_hearth` | La última brasa | Común | 3 | — | — | 1 | citadel, frostwisp, fire | — |
| 22 | `ice_sculptor` | La escultora de hielo | Raro | 3 | — | — | 1 | crystal, mirrorqueen | — |
| 23 | `frozen_caravan` | La caravana inmóvil | Poco común | 3 | — | — | 1 | street, cart | — |
| 24 | `time_vendor` | El vendedor de minutos | Épico | 3 | — | — | 2 | clockwork, clockmaker, clock | `borrowed_minute` |
| 25 | `snow_oracle` | La adivina de nieve | Raro | 3 | — | — | 1 | citadel, wendigo | — |
| 26 | `dragon_scale` | La escama bajo el lago | Legendario | 3 | — | — | 1 | crystal, frostdragon | `iron_heart`, `dragon_tear` |
| 27 | `ember_forge` | La fragua de ceniza | Poco común | 4–6 | — | — | 1 | forge, smelter, foe:anvil | — |
| 28 | `ash_pilgrims` | Los peregrinos de ceniza | Común | 4–6 | — | — | 1 | volcano, zealot, fire | — |
| 29 | `lava_toll` | El peaje de la sangre negra | Raro | 4–6 | — | — | 1 | volcano, imp, scales | — |
| 30 | `star_observatory` | El observatorio enterrado | Épico | 7+ | — | — | 1 | astral, chronomancer, sun | — |
| 31 | `last_wish` | El deseo que queda | Legendario | 7+ | — | — | 1 | astral, djinn, lantern | `wish_ember` |
| 32 | `moon_auction` | La subasta de la luna hueca | Legendario | 1+ | — | — | 2 | theatre, moon, curtain | `iron_heart`, `moon_gavel` |
| 33 | `lost_lantern` | La linterna extraviada | Poco común | 1 | — | lantern_ferryman | 1 | crypt, lantern | — |
| 34 | `lantern_ferryman` | El barquero sin ojos | Raro | 2+ | lantern_found | hidden_dock | 1 | cistern, ferryman, lantern | — |
| 35 | `hidden_dock` | El muelle que no figura | Épico | 3+ | river_crossed | — | 1 | harbor, ferryman, chest | `ferryman_oar` |
| 36 | `pilgrim_seed` | La semilla del peregrino | Común | 1–2 | — | hungry_garden | 1 | garden, mourner | — |
| 37 | `hungry_garden` | La tierra hambrienta | Poco común | 2+ | seed_carried | world_tree | 1 | garden, scarecrow | — |
| 38 | `world_tree` | El árbol del último brote | Épico | 3+ | seed_planted | — | 1 | garden, oak | `last_sprout` |
| 39 | `smiling_lender` | El prestamista sonriente | Poco común | 1+ | — | debt_collector | 1 | street, taxdemon, table | — |
| 40 | `debt_collector` | La sombra que cobra | Raro | 2+ | debt_signed | ledger_burner | 1 | prison, shade | — |
| 41 | `ledger_burner` | La hoguera de los contratos | Épico | 3+ | debt_paid | — | 1 | forge, taxdemon, fire | `burnt_contract` |
| 42 | `cracked_mask` | La máscara partida | Poco común | 1–3 | — | mirror_tailor | 1 | theatre, mask | — |
| 43 | `mirror_tailor` | La costurera de los espejos | Raro | 2+ | mask_taken | faceless_ball | 1 | mirrors, weaver, mirror | — |
| 44 | `faceless_ball` | El baile sin rostros | Épico | 3+ | mask_mended | — | 1 | theatre, mannequin, curtain | `faceless_mask` |
| 45 | `sealed_letter` | La carta sellada | Común | 1–2 | — | imprisoned_courier | 1 | prison, letter | — |
| 46 | `imprisoned_courier` | El mensajero encadenado | Poco común | 2+ | letter_kept | tower_reply | 1 | prison, jailer, cage | — |
| 47 | `tower_reply` | La respuesta de la torre | Raro | 3+ | courier_freed | — | 1 | ramparts, countess | `tower_window` |
| 48 | `red_vow` | El juramento rojo | Raro | 1–3 | — | scar_broker | 1 | entrails, door | — |
| 49 | `scar_broker` | El tratante de cicatrices | Épico | 2+ | blood_sworn | heart_gate | 1 | laboratory, plaguedoctor, scales | — |
| 50 | `heart_gate` | La puerta del corazón | Legendario | 3+ | heart_key | — | 1 | entrails, door | `heart_key` |
| 51 | `pocket_librarian` | La bibliotecaria de bolsillo | Poco común | 1+ | — | — | 1 | library, books | — |
| 52 | `soup_of_echoes` | La sopa de los ecos | Común | 1+ | — | — | 1 | cistern, cauldron | — |
| 53 | `leech_cartographer` | La cartógrafa de sanguijuelas | Raro | 1+ | — | — | 1 | swamp, hag | — |
| 54 | `coin_juggler` | El malabarista de las monedas | Poco común | 1+ | — | — | 1 | theatre, illusionist | — |
| 55 | `memory_laundress` | La lavandera de recuerdos | Raro | 1+ | — | — | 1 | harbor, mourner | — |
| 56 | `nail_shrine` | El santuario de los clavos | Común | 1+ | — | — | 1 | cathedral, shrine | — |
| 57 | `crooked_dentist` | El dentista de los colmillos | Raro | 1+ | — | — | 1 | laboratory, tinkerer, table | — |
| 58 | `starling_market` | El mercado de los estorninos | Épico | 1+ | — | — | 3 | street, crow, stall | — |
| 59 | `three_cups` | Los tres vasos de barro | Poco común | 1+ | — | — | 2 | street, hand, cups | — |
| 60 | `nameless_beggar` | La mendiga que olvidó pedir | Común | 1+ | — | — | 1 | street, acolyte | — |
| 61 | `chalk_children` | Los niños de tiza | Común | 1 | — | — | 1 | street, mirror | — |
| 62 | `rope_basket` | La cesta del techo | Común | 1 | — | — | 1 | crypt, basket | — |
| 63 | `wet_boots` | Las botas junto al charco | Común | 1 | — | — | 1 | swamp, boots | — |
| 64 | `candle_widow` | La viuda de las velas | Poco común | 1 | — | — | 1 | cathedral, candle, shrine | — |
| 65 | `wooden_toll` | El peaje de madera | Común | 1 | — | — | 1 | ramparts, squire, sign | — |
| 66 | `snail_post` | El correo de los caracoles | Poco común | 1 | — | — | 1 | garden, letter | `snail_stamp` |
| 67 | `rust_lottery` | La tómbola oxidada | Raro | 1 | — | — | 1 | airship, automaton | — |
| 68 | `mushroom_trial` | El juicio de los champiñones | Raro | 1 | — | — | 2 | fungal, mycelid, foe:bomb | `mushroom_robe` |
| 69 | `bone_dominoes` | El dominó de los huesos | Común | 2 | — | — | 1 | crypt, skeleton, table | — |
| 70 | `drowned_apothecary` | La boticaria ahogada | Poco común | 2 | — | — | 1 | sunken, siren, cauldron | — |
| 71 | `moth_archive` | El archivo de las polillas | Poco común | 2 | — | — | 1 | library, wraith, books | — |
| 72 | `ferric_confessional` | El confesionario de hierro | Raro | 2 | — | — | 1 | cathedral, paladin, door | — |
| 73 | `corpse_wedding` | La boda de los difuntos | Épico | 2 | — | — | 2 | cathedral, mourner, table | `bridal_veil` |
| 74 | `broken_urns` | Las urnas con etiquetas | Común | 2 | — | — | 1 | crypt, urns | — |
| 75 | `skull_weigher` | La pesadora de cráneos | Raro | 2 | — | — | 1 | boneyard, necromancer, scales | — |
| 76 | `submerged_bell` | La campana sumergida | Poco común | 2 | — | — | 1 | cistern, bell | — |
| 77 | `avalanche_reader` | La lectora de avalanchas | Poco común | 3 | — | — | 1 | citadel, hag | — |
| 78 | `warm_snow` | La nieve tibia | Común | 3 | — | — | 1 | citadel, fire | — |
| 79 | `crystal_organ` | El órgano de cristal | Raro | 3 | — | — | 1 | crystal, organ | — |
| 80 | `frost_tailor` | La sastre de escarcha | Poco común | 3 | — | — | 1 | citadel, weaver | — |
| 81 | `sleepless_sentry` | El centinela insomne | Común | 3 | — | — | 1 | ramparts, sentinel | — |
| 82 | `trapped_thaw` | El deshielo cautivo | Raro | 3 | — | — | 1 | crystal, shard | — |
| 83 | `winter_census` | El censo del invierno | Poco común | 3 | — | — | 1 | library, highpriest, table | — |
| 84 | `frozen_theatre` | El teatro congelado | Épico | 3 | — | — | 3 | theatre, illusion, curtain | `frozen_applause` |
| 85 | `basalt_bakery` | La panadería de basalto | Común | 4–6 | — | — | 1 | forge, foreman, stall | — |
| 86 | `ash_mill` | El molino de ceniza | Poco común | 4–6 | — | — | 1 | volcano, scarecrow | — |
| 87 | `obsidian_optician` | La óptica de obsidiana | Raro | 4–6 | — | — | 1 | mirrors, beetle, mirror | — |
| 88 | `coal_midwife` | La partera del carbón | Raro | 4–6 | — | — | 1 | mine, cinderling, nest | — |
| 89 | `molten_fisher` | El pescador del metal líquido | Poco común | 4–6 | — | — | 1 | forge, walrus | — |
| 90 | `cinder_shrine` | El santuario de las brasas frías | Poco común | 4–6 | — | — | 1 | volcano, altar | — |
| 91 | `salamander_fair` | La feria de las salamandras | Épico | 4–6 | — | — | 2 | volcano, salamander, stall | — |
| 92 | `cracked_anvil` | El yunque agrietado | Común | 4–6 | — | — | 1 | forge, anvil | — |
| 93 | `sulphur_baths` | Los baños de azufre | Poco común | 4–6 | — | — | 1 | volcano, siren, pool | — |
| 94 | `ember_tax` | El impuesto de las brasas | Raro | 4–6 | — | — | 1 | throne, taxdemon, scales | — |
| 95 | `comet_pawnshop` | La casa de empeños del cometa | Raro | 7–9 | — | — | 1 | airship, tinkerer, stall | — |
| 96 | `void_beekeeper` | La apicultora del vacío | Poco común | 7–9 | — | — | 1 | astral, broodmother, hive | — |
| 97 | `falling_library` | La biblioteca que cae | Épico | 7–9 | — | — | 3 | library, grimoire, books | — |
| 98 | `star_marrow` | El tuétano de la estrella | Épico | 7–9 | — | — | 1 | astral, fallenstar | `star_marrow` |
| 99 | `gravity_well` | El pozo de la gravedad | Raro | 7–9 | — | — | 1 | astral, well | — |
| 100 | `moon_shepherd` | El pastor de las lunas pequeñas | Poco común | 7–9 | — | — | 1 | garden, moonlets | — |
| 101 | `horizon_stitcher` | La costurera del horizonte | Épico | 7–9 | — | — | 1 | astral, weaver, mirror | — |
| 102 | `comet_grave` | La tumba del cometa | Legendario | 7–9 | — | — | 1 | boneyard, gravedigger, tomb | `silver_horseshoe` |
| 103 | `forgotten_sun` | El sol olvidado | Legendario | 10+ | — | — | 1 | astral, sun | — |
| 104 | `abyssal_tailor` | El sastre del abismo | Raro | 10+ | — | — | 1 | entrails, reaper | — |
| 105 | `dream_exchange` | La bolsa de los sueños | Épico | 10+ | — | — | 3 | mirrors, oldgod, table | — |
| 106 | `dead_god_table` | La mesa del dios muerto | Legendario | 10+ | — | — | 1 | throne, highpriest, table | — |
| 107 | `upside_down_rain` | La lluvia que asciende | Común | 10+ | — | — | 1 | swamp, pool | — |
| 108 | `eternal_toll` | El peaje de lo eterno | Raro | 10+ | — | — | 1 | ramparts, jailer, sign | — |
| 109 | `last_lighthouse` | El faro sin costa | Poco común | 10+ | — | — | 1 | harbor, chronomancer, beacon | — |
| 110 | `wish_eater` | El devorador de deseos | Épico | 10+ | — | — | 1 | entrails, gelcube | — |
| 111 | `glass_key` | La llave transparente | Poco común | 1–2 | — | glass_lock | 1 | crystal, key | — |
| 112 | `glass_lock` | La cerradura sin puerta | Raro | 2+ | glass_key_kept | glass_stair | 1 | crystal, key | — |
| 113 | `glass_stair` | La escalera de las grietas | Raro | 3+ | glass_lock_opened | glass_sanctum | 1 | crystal, stairs | — |
| 114 | `glass_sanctum` | El santuario que deja ver | Épico | 4+ | glass_stair_mended | — | 1 | cathedral, eye, mirror | `glass_eyelid` |
| 115 | `hollow_violin` | El violín hueco | Común | 1–3 | — | string_mender | 1 | theatre, violin | — |
| 116 | `string_mender` | La remendadora de cuerdas | Poco común | 2+ | violin_carried | buried_concert | 1 | library, weaver, violin | — |
| 117 | `buried_concert` | El concierto enterrado | Raro | 3+ | violin_repaired | final_note | 1 | boneyard, mourner, violin | — |
| 118 | `final_note` | La nota que no termina | Épico | 4+ | concert_played | — | 1 | theatre, siren, violin | `bone_violin` |
| 119 | `caged_ember` | La brasa enjaulada | Poco común | 2–4 | — | ember_nursery | 1 | mine, cage | — |
| 120 | `ember_nursery` | La guardería de las brasas | Raro | 4+ | ember_adopted | walking_furnace | 1 | forge, cinderling, nest | — |
| 121 | `walking_furnace` | El horno caminante | Épico | 6+ | ember_awakened | phoenix_cradle | 1 | volcano, furnace, cage | — |
| 122 | `phoenix_cradle` | La cuna del fénix pequeño | Legendario | 8+ | phoenix_promised | — | 1 | volcano, nest | — |
| 123 | `salt_passport` | El pasaporte de sal | Común | 1–2 | — | customs_of_ash | 1 | harbor, mourner, letter | — |
| 124 | `customs_of_ash` | La aduana de las cenizas | Poco común | 2+ | salt_passport_kept | sunken_embassy | 1 | ramparts, inquisitor, table | — |
| 125 | `sunken_embassy` | La embajada sumergida | Raro | 3+ | salt_visa_paid | exile_return | 1 | sunken, jellyfish, tomb | — |
| 126 | `exile_return` | El regreso de los exiliados | Épico | 4+ | exiles_called | — | 1 | harbor, bannerman, cart | `exile_suitcase` |
| 127 | `borrowed_hour` | La hora prestada | Raro | 3–5 | — | minute_prison | 1 | clockwork, hourglass, clock | — |
| 128 | `minute_prison` | La prisión de los minutos | Raro | 5+ | hour_borrowed | clock_heart | 1 | prison, jailer, clock | — |
| 129 | `clock_heart` | El corazón del reloj | Épico | 7+ | minutes_freed | dawn_debt | 1 | clockwork, clockmaker, clock | — |
| 130 | `dawn_debt` | La deuda del amanecer | Legendario | 9+ | clock_restarted | — | 1 | clockwork, clockmaker, sun | `clock_heart` |
| 131 | `stone_memory` | La piedra que recuerda | Poco común | 4–6 | — | memory_quarry | 1 | mine, mountain | — |
| 132 | `memory_quarry` | La cantera de los recuerdos | Raro | 5+ | stone_memory_kept | sleeping_mountain | 1 | mine, golem, mountain | — |
| 133 | `sleeping_mountain` | La montaña dormida | Épico | 7+ | mountain_face_restored | mountain_verdict | 1 | mine, mountain | — |
| 134 | `mountain_verdict` | El veredicto de la montaña | Legendario | 9+ | mountain_awakened | — | 1 | ramparts, colossus, mountain | `mountain_tooth` |
| 135 | `copper_egg` | El huevo de cobre | Común | 1 | — | brass_incubator | 1 | clockwork, egg | — |
| 136 | `brass_incubator` | La incubadora de latón | Poco común | 2+ | copper_egg_carried | clockwork_chick, silent_bell | 1 | laboratory, tinkerer, egg | — |
| 137 | `clockwork_chick` | El polluelo de cuerda | Raro | 3+ | copper_chick_chosen | — | 1 | clockwork, crow, nest | `brass_chick` |
| 138 | `silent_bell` | La campana sin sonido | Raro | 3+ | copper_bell_chosen | — | 1 | cathedral, bell | `mute_bell` |
| 139 | `stolen_name` | El nombre robado | Poco común | 1–3 | — | name_registry | 1 | street, shade, sign | — |
| 140 | `name_registry` | El registro de las identidades | Raro | 2+ | stolen_name_kept | borrowed_crown, returned_name | 1 | library, highpriest, crown | — |
| 141 | `returned_name` | La persona que vuelve a llamarse | Épico | 3+ | name_return_chosen | — | 1 | garden, squire, chest | `true_name` |
| 142 | `borrowed_crown` | La corona de un nombre prestado | Épico | 3+ | name_crown_chosen | — | 1 | throne, lichking, crown | — |
| 143 | `blind_map` | El mapa de la cartógrafa ciega | Común | 1–3 | — | compass_trial | 1 | library, hag, compass | — |
| 144 | `compass_trial` | La prueba de la brújula | Raro | 2+ | blind_map_kept | treasure_lie, true_north | 1 | ramparts, compass | — |
| 145 | `true_north` | El refugio del norte verdadero | Raro | 3+ | true_north_chosen | — | 1 | garden, fire | `north_needle` |
| 146 | `treasure_lie` | El tesoro de la mentira | Épico | 3+ | treasure_lie_chosen | — | 1 | desert, mimic, coins | — |
| 147 | `orphan_shadow` | La sombra huérfana | Poco común | 2–4 | — | shadow_trial | 1 | street, shade | — |
| 148 | `shadow_trial` | El tribunal de las sombras | Raro | 3+ | orphan_shadow_kept | shadow_crown, shadow_reunion | 1 | throne, wraith, scales | — |
| 149 | `shadow_reunion` | El abrazo de dos siluetas | Épico | 4+ | shadow_reunion_chosen | — | 1 | garden, squire, fire | `little_shadow` |
| 150 | `shadow_crown` | La reina de la noche pequeña | Legendario | 4+ | shadow_crown_chosen | — | 1 | throne, mirrorqueen, crown | `night_crown` |
| 151 | `umbrella_stand` | El paragüero | Poco común | 1+ | — | — | 1 | street, umbrella | `patched_umbrella` |
| 152 | `left_glove_shop` | La tienda de guantes izquierdos | Común | 1–2 | — | — | 1 | street, npc:merchant, stall | — |
| 153 | `queue_for_nothing` | La fila | Común | 1+ | — | — | 1 | citadel, squire, sign | — |
| 154 | `pigeon_tribunal` | La jaula de las palomas mensajeras | Común | 1+ | — | — | 1 | ramparts, crow, cage | — |
| 155 | `puddle_moon` | El charco que tiene luna | Poco común | 1+ | — | — | 1 | garden, pool | — |
| 156 | `honey_hermit` | La ermitaña de la miel negra | Poco común | 1–2 | — | — | 1 | hive, hag, hive | `honey_jar` |
| 157 | `pawn_who_walked` | El peón que siguió andando | Raro | 1+ | — | — | 1 | library, skeleton, chess | `chess_pawn` |
| 158 | `sock_ghost` | El fantasma del calcetín | Común | 1+ | — | — | 1 | crypt, wraith, basket | — |
| 159 | `two_headed_coin` | La moneda de dos caras | Común | 1+ | — | — | 1 | street, rat, coins | — |
| 160 | `rocking_cradle` | La cuna que se mece sola | Poco común | 1+ | — | — | 1 | crypt, nest | — |
| 161 | `spider_embroiderer` | La araña que borda | Poco común | 1–3 | — | — | 1 | theatre, weaver, curtain | — |
| 162 | `echo_translator` | El traductor de ecos | Común | 1+ | — | — | 1 | cistern, bat, well | — |
| 163 | `stuffed_knight` | El caballero de paja | Poco común | 1+ | — | — | 1 | ramparts, scarecrow | — |
| 164 | `dust_census` | La mota número siete mil | Común | 1+ | — | — | 1 | library, acolyte, books | — |
| 165 | `broken_automaton_band` | La banda de un solo músico | Poco común | 1+ | — | — | 1 | theatre, automaton, violin | — |
| 166 | `cat_landlord` | El gato que cobra alquiler | Común | 1+ | — | — | 1 | street, cat, sign | — |
| 167 | `borrowed_shadow_play` | El teatrillo de sombras | Poco común | 1+ | — | — | 1 | theatre, hand, lantern | — |
| 168 | `stair_of_teeth` | El escalón que falta | Común | 1+ | — | — | 1 | mine, stairs | — |
| 169 | `gossiping_portraits` | Los retratos chismosos | Común | 1+ | — | — | 1 | citadel, frame | — |
| 170 | `kindling_child` | La vela que quería ser hoguera | Poco común | 1–3 | — | — | 1 | crypt, candle | — |
| 171 | `penny_wishing_dog` | El perro de hojalata | Raro | 1+ | — | — | 1 | street, cart | `tin_dog` |
| 172 | `upside_library_card` | El libro que te lee | Poco común | 1+ | — | — | 1 | library, grimoire | — |
| 173 | `salt_line` | La raya de sal | Común | 1+ | — | — | 1 | crypt, door | — |
| 174 | `button_king` | El rey de los botones | Común | 1+ | — | — | 1 | throne, ratking, crown | — |
| 175 | `undertaker_apprentice` | La sepulturera novata | Poco común | 1+ | — | — | 1 | boneyard, gravedigger, tomb | — |
| 176 | `music_box_door` | La puerta que pide una canción | Común | 1+ | — | — | 1 | clockwork, door | — |
| 177 | `crossed_swords_sign` | La taberna sin taberna | Común | 1–2 | — | — | 1 | street, ettin, sign | — |
| 178 | `lighthouse_moth` | La polilla enamorada | Poco común | 1–3 | — | — | 1 | ramparts, jellyfish, beacon | — |
| 179 | `wrong_funeral` | El entierro equivocado | Poco común | 1+ | — | — | 1 | cathedral, mourner, tomb | — |
| 180 | `ticket_inspector` | El revisor de billetes | Raro | 1+ | — | — | 1 | mine, sentinel, sign | `fair_ticket` |
| 181 | `gluttonous_door` | La puerta con hambre | Común | 1+ | — | — | 1 | entrails, mimic, door | — |
| 182 | `blindfold_archer` | La arquera vendada | Poco común | 1+ | — | — | 1 | ramparts, frosthunter, sign | — |
| 183 | `fortune_soup` | La sopa de letras | Común | 1+ | — | — | 1 | street, toad, cauldron | — |
| 184 | `nobody_saint` | El santo de nadie | Poco común | 1+ | — | saint_procession | 1 | cathedral, shrine | — |
| 185 | `saint_procession` | La procesión de uno | Raro | 2+ | saint_procession_open | saint_feast | 1 | street, highpriest, lantern | — |
| 186 | `saint_feast` | La fiesta de San Nadie | Épico | 3+ | saint_feast_open | — | 1 | cathedral, npc:merchant, altar | `saint_candle` |
| 187 | `paper_boat` | El barco de papel | Poco común | 1+ | — | letter_shipyard | 1 | cistern, boat | — |
| 188 | `letter_shipyard` | El astillero de las cartas | Raro | 2+ | letter_shipyard_open | small_sea | 1 | harbor, siren, boat | — |
| 189 | `small_sea` | El mar pequeño | Épico | 3+ | small_sea_open | — | 1 | harbor, walrus, boat | — |
| 190 | `cold_forge` | La fragua que se enfrió | Poco común | 2+ | — | hammer_widow | 1 | forge, foe:anvil | — |
| 191 | `hammer_widow` | La viuda del martillo | Raro | 3+ | hammer_widow_open | last_horseshoe | 1 | forge, soulsmith, table | — |
| 192 | `last_horseshoe` | La última herradura | Legendario | 4+ | last_horseshoe_open | — | 1 | volcano, colossus, foe:anvil | `smith_thumb` |
| 193 | `understudy` | La suplente | Poco común | 2+ | — | torn_script | 1 | theatre, illusionist, curtain | — |
| 194 | `torn_script` | El libreto arrancado | Raro | 3+ | torn_script_open | closing_night | 1 | theatre, mannequin, books | — |
| 195 | `closing_night` | La última función | Épico | 4+ | closing_night_open | — | 1 | theatre, mirrorqueen, curtain | `prompter_rope` |
| 196 | `tidal_clerk` | La oficina de las mareas | Común | 2+ | — | — | 1 | sunken, anglerfish, table | — |
| 197 | `toad_choir` | El coro de los sapos barítonos | Poco común | 2+ | — | — | 1 | swamp, toad | — |
| 198 | `drowned_letterbox` | El buzón del fondo | Común | 2+ | — | — | 1 | sunken, well | — |
| 199 | `skeleton_dentures` | El esqueleto sin risa | Común | 2–4 | — | — | 1 | crypt, skeleton, mask | — |
| 200 | `rain_seller` | La vendedora de lluvia | Poco común | 2+ | — | — | 1 | street, hag, umbrella | — |
| 201 | `stolen_corridor` | El pasillo robado | Raro | 2+ | — | — | 1 | mirrors, imp, door | — |
| 202 | `ice_cream_golem` | El gólem de los helados | Común | 2–3 | — | — | 1 | cistern, glassgolem, cart | — |
| 203 | `lamp_of_lies` | La lámpara que solo miente | Poco común | 2+ | — | — | 1 | laboratory, djinn, lantern | — |
| 204 | `crab_hermit_house` | La mudanza del ermitaño | Poco común | 2+ | — | — | 1 | harbor, chestcrab, chest | — |
| 205 | `hourglass_diner` | La cantina de los tres minutos | Común | 2+ | — | — | 1 | clockwork, hourglass, table | — |
| 206 | `weeping_wall` | La pared que llora | Común | 2+ | — | — | 1 | crypt, basket | — |
| 207 | `thief_school` | La escuela de ladrones | Poco común | 2+ | — | — | 1 | street, hand, cups | — |
| 208 | `sleeping_giant_ear` | La oreja del gigante | Poco común | 2+ | — | — | 1 | mine, mountain | — |
| 209 | `grandmother_recipe` | La receta de la abuela | Poco común | 2+ | — | frozen_pantry | 1 | forge, rat, cauldron | — |
| 210 | `frozen_pantry` | La despensa bajo el hielo | Raro | 3+ | frozen_pantry_open | three_bowls | 1 | citadel, wendigo, urns | — |
| 211 | `three_bowls` | Tres platos y uno más | Épico | 4+ | three_bowls_open | — | 1 | forge, ratking, table | — |
| 212 | `glacier_postcards` | Las postales del glaciar | Común | 3+ | — | — | 1 | ramparts, frostwisp, letter | — |
| 213 | `avalanche_choir` | La nieve que contesta | Poco común | 3+ | — | — | 1 | ramparts, snowman, bell | — |
| 214 | `knitted_armor` | La armadura de lana | Poco común | 3+ | — | — | 1 | citadel, walrus, basket | — |
| 215 | `king_of_yesterday` | El rey de ayer | Raro | 3+ | — | — | 1 | throne, livingmail, chair | — |
| 216 | `snowblind_painter` | El pintor ciego de nieve | Poco común | 3+ | — | — | 1 | crystal, illusion, mirror | — |
| 217 | `puppet_garrison` | La guarnición de marionetas | Poco común | 3+ | — | — | 1 | ramparts, voodoo, cage | — |
| 218 | `clock_that_apologizes` | El reloj que pide perdón | Común | 3–5 | — | — | 1 | clockwork, clockmaker, clock | — |
| 219 | `bear_dentist_queue` | La cueva con sala de espera | Común | 3+ | — | — | 1 | ramparts, troll, sign | — |
| 220 | `ice_harp` | El arpa de carámbanos | Raro | 3+ | — | — | 1 | crystal, siren, organ | — |
| 221 | `sled_dogs_union` | El sindicato de los perros de trineo | Poco común | 3+ | — | — | 1 | ramparts, emberhound, cart | — |
| 222 | `mirror_twin_duel` | El duelo de los que se parecen | Raro | 3–4 | — | — | 1 | mirrors, duelist, mirror | — |
| 223 | `cloud_shepherdess` | La pastora de nubes | Poco común | 3+ | — | — | 1 | airship, crow, basket | — |
| 224 | `widow_maker_axe` | El hacha jubilada | Raro | 3+ | — | — | 1 | prison, executioner, table | — |
| 225 | `compass_grave` | La tumba que apunta | Común | 3+ | — | — | 1 | boneyard, compass | — |
| 226 | `polar_night_school` | El maestro de la noche larga | Poco común | 3+ | — | — | 1 | library, apprentice, books | — |
| 227 | `thawed_soldier` | El soldado que descongelaste | Poco común | 3+ | — | — | 1 | citadel, bannerman, fire | — |
| 228 | `lost_and_found_dreams` | La consigna de los sueños | Raro | 3+ | — | — | 1 | citadel, jellyfish, key | — |
| 229 | `glass_orchard` | El huerto de cristal | Poco común | 3+ | — | — | 1 | garden, totem, sun | — |
| 230 | `unfinished_bridge` | El puente a medias | Común | 3+ | — | — | 1 | ramparts, beetle, stairs | — |
| 231 | `tax_on_breath` | El vaho | Común | 3+ | — | — | 1 | street, taxdemon, scales | — |
| 232 | `wolf_who_reads` | La loba que aprende a leer | Poco común | 3+ | — | — | 1 | garden, emberhound, books | — |
| 233 | `hibernating_army` | El ejército que hiberna | Raro | 3+ | — | — | 1 | mine, barbarian, tomb | — |
| 234 | `lava_ferry_school` | La clase de natación | Común | 4+ | — | — | 1 | volcano, salamander, sign | — |
| 235 | `ember_orphanage` | Las cerillas de la inclusa | Poco común | 4+ | — | — | 1 | forge, cinderling, nest | — |
| 236 | `hammer_debt` | La factura del infierno | Poco común | 4+ | — | — | 1 | prison, foreman, table | — |
| 237 | `phoenix_retirement` | El fénix cansado | Épico | 4–6 | — | — | 1 | volcano, ashqueen, nest | — |
| 238 | `molten_mirror_barber` | El barbero de las llamas | Común | 4+ | — | — | 1 | street, imp, mirror | — |
| 239 | `volcano_landlady` | La portera del volcán | Poco común | 4+ | — | — | 1 | volcano, hag, key | — |
| 240 | `black_glass_chapel` | La capilla de obsidiana | Raro | 4+ | — | — | 1 | cathedral, inquisitor, altar | — |
| 241 | `bellows_lullaby` | La canción de los fuelles | Común | 4+ | — | — | 1 | forge, bellows | — |
| 242 | `rust_doctor` | La médica de las máquinas | Poco común | 4+ | — | — | 1 | laboratory, tinkerer, bell | — |
| 243 | `dragon_librarian` | La biblioteca ignífuga | Raro | 4+ | — | — | 1 | library, frostdragon, books | — |
| 244 | `golden_calf_ranch` | El rancho de los becerros | Poco común | 4+ | — | — | 1 | volcano, bronzebull, coins | — |
| 245 | `ash_calligrapher` | La calígrafa de ceniza | Raro | 4+ | — | — | 1 | library, grimoire, table | — |
| 246 | `slag_midwinter` | El día que nevó ceniza | Común | 4+ | — | — | 1 | volcano, slagcolossus, fire | — |
| 247 | `wax_museum_fire` | El museo de cera | Poco común | 4+ | — | — | 1 | theatre, mannequin, mask | — |
| 248 | `lost_spark` | La chispa que se perdió de su incendio | Poco común | 4+ | — | — | 1 | garden, cinderling, lantern | — |
| 249 | `final_tax` | La oficina de lo que sobra | Raro | 4+ | — | — | 1 | citadel, taxdemon, stall | — |
| 250 | `two_suns_quarrel` | La riña de los dos soles | Raro | 4–6 | — | — | 1 | astral, fallenstar, sun | — |
| 251 | `undertow_elevator` | El montacargas | Poco común | 4+ | — | — | 1 | mine, automaton, button | — |
| 252 | `furnace_poet` | El horno que escribía versos | Común | 4+ | — | — | 1 | forge, furnace, letter | — |
| 253 | `tomb_of_the_first` | La tumba de quien llegó primero | Épico | 4+ | — | — | 1 | boneyard, knight, tomb | — |
| 254 | `lullaby_engine` | La máquina de arrullar | Poco común | 4+ | — | — | 1 | clockwork, hellengine, clock | — |
| 255 | `market_of_scales` | El mercado del fuego | Común | 4+ | — | — | 1 | street, npc:merchant, scales | — |
| 256 | `sleepwalking_statue` | La estatua sonámbula | Poco común | 4+ | — | — | 1 | garden, golem, statue | — |
| 257 | `floor_painter` | El que pinta los números | Poco común | 5+ | — | number_strike | 1 | mirrors, apprentice, sign | — |
| 258 | `number_strike` | La huelga de los números | Raro | 6+ | number_strike_open | floor_zero | 1 | library, books | — |
| 259 | `floor_zero` | El piso cero | Legendario | 7+ | floor_zero_open | — | 1 | astral, clockmaker, button | `lift_button` |
| 260 | `other_you_tracks` | Huellas de tu talla | Poco común | 5+ | — | other_you_camp | 1 | desert, boots | — |
| 261 | `other_you_camp` | Quien se quedó | Raro | 6+ | other_you_camp_open | other_you_door | 1 | garden, illusion, fire | — |
| 262 | `other_you_door` | La puerta que elegiste al revés | Legendario | 8+ | other_you_door_open | — | 1 | mirrors, inkdouble, door | `other_half` |
| 263 | `portrait_studio` | El retratista del pasillo | Poco común | 5+ | — | portrait_attic | 1 | theatre, mannequin, frame | — |
| 264 | `portrait_attic` | El desván del cuadro | Raro | 6+ | portrait_attic_open | portrait_party | 1 | citadel, moon, frame | — |
| 265 | `portrait_party` | El cumpleaños del retrato | Legendario | 8+ | portrait_party_open | — | 1 | theatre, countess, table | `aging_portrait` |
| 266 | `infinite_cartographer` | La cartógrafa que no termina | Poco común | 5+ | — | map_other_end | 1 | airship, crow, compass | — |
| 267 | `map_other_end` | La otra punta del mapa | Raro | 7+ | map_other_end_open | map_last_step | 1 | airship, crow, letter | — |
| 268 | `map_last_step` | El escalón de las dos cartógrafas | Legendario | 9+ | map_last_step_open | — | 1 | airship, crow, stairs | `step_pearl` |
| 269 | `star_egg` | El huevo de estrella | Raro | 5+ | — | star_nursery | 1 | astral, jellyfish, egg | — |
| 270 | `star_nursery` | Pataditas | Raro | 7+ | star_nursery_open | star_birth | 1 | volcano, moon, sun | — |
| 271 | `star_birth` | Lo que nace a oscuras | Legendario | 9+ | star_birth_open | — | 1 | astral, fallenstar, sun | `unborn_star` |
| 272 | `first_monster` | El primer monstruo | Raro | 5+ | — | monster_reunion | 1 | crypt, golem, foe:mimic | — |
| 273 | `monster_reunion` | La reunión de antiguos enemigos | Épico | 7+ | monster_reunion_open | monster_frame | 1 | throne, ettin, table | — |
| 274 | `monster_frame` | El hueco en la pared | Legendario | 9+ | monster_frame_open | — | 1 | citadel, golem, frame | `empty_frame` |
| 275 | `coin_worth_nothing` | La moneda que vale cero | Poco común | 5+ | — | nothing_bank | 1 | street, npc:merchant, coins | — |
| 276 | `nothing_bank` | El Banco de Nada | Raro | 6+ | nothing_bank_open | nothing_heir | 1 | citadel, taxdemon, scales | — |
| 277 | `nothing_heir` | La heredera de nada | Legendario | 9+ | nothing_heir_open | — | 1 | throne, lichking, crown | `zero_coin` |
| 278 | `ladder_to_same_room` | La escalera que da a la misma sala | Común | 5+ | — | — | 1 | crystal, stairs | — |
| 279 | `retired_boss_garden` | El huerto del jefe retirado | Poco común | 5+ | — | — | 1 | garden, troll, basket | — |
| 280 | `dungeon_architect` | La arquitecta | Épico | 5+ | — | — | 1 | clockwork, tinkerer, table | — |
| 281 | `sphinx_day_off` | El día libre de la Esfinge | Raro | 5+ | — | — | 1 | desert, sphinx | — |
| 282 | `shell_that_goes_in` | La caracola infinita | Épico | 5+ | — | — | 1 | harbor, tombturtle, shell | `spiral_shell` |
| 283 | `night_dairy` | La lechería de la noche | Raro | 5+ | — | — | 1 | garden, bronzebull, milk | `night_milk` |
| 284 | `falling_feather` | La pluma que cae hacia arriba | Raro | 6+ | — | — | 1 | airship, feather | `upward_feather` |
| 285 | `bone_of_next_year` | El hueso del año que viene | Épico | 6+ | — | — | 1 | boneyard, gravedigger, bone | `future_bone` |
| 286 | `guillotine_therapy` | La guillotina que no quiere bajar | Raro | 5+ | — | — | 1 | theatre, guillotine | — |
| 287 | `card_house` | La casa de naipes | Poco común | 5+ | — | — | 1 | theatre, cardjack, table | — |
| 288 | `jackbox_silence` | La caja que ya no sorprende | Poco común | 5+ | — | — | 1 | theatre, jackbox | — |
| 289 | `tell_tale_neighbors` | El latido del piso de abajo | Poco común | 5+ | — | — | 1 | crypt, heart, door | — |
| 290 | `hall_of_last_words` | El archivo de las últimas palabras | Poco común | 5+ | — | — | 1 | library, acolyte, books | — |
| 291 | `rebel_doors` | La asamblea de las puertas | Común | 5+ | — | — | 1 | mirrors, mimic, door | — |
| 292 | `boss_audition` | La audición | Raro | 7+ | — | — | 1 | theatre, slotmachine, curtain | — |
| 293 | `gravity_strike` | El día que se cayó el techo hacia arriba | Común | 5+ | — | — | 1 | crystal, bat, table | — |
| 294 | `library_unwritten` | Los libros que no escribiste | Raro | 6+ | — | — | 1 | library, grimoire, books | — |
| 295 | `lost_luggage` | Equipaje perdido | Poco común | 5+ | — | — | 1 | harbor, hand, cart | — |
| 296 | `mayor_of_floor` | Elecciones en el piso | Poco común | 5+ | — | — | 1 | citadel, ratking, sign | — |
| 297 | `sword_that_remembers` | La espada que cuenta batallitas | Poco común | 5+ | — | — | 1 | citadel, squire, statue | — |
| 298 | `seed_of_dungeon` | La semilla de mazmorra | Épico | 7+ | — | — | 1 | garden, oak, egg | — |
| 299 | `tower_of_hats` | Los sombreros de los que cayeron | Común | 5+ | — | — | 1 | street, hag, mask | — |
| 300 | `clock_without_hands` | La hora de nadie | Poco común | 6+ | — | — | 1 | clockwork, hourglass, clock | — |
| 301 | `letter_from_surface` | Correo de la superficie | Poco común | 5+ | — | — | 1 | ramparts, crow, letter | — |
| 302 | `fourth_floor_nostalgia` | El museo del piso cuatro | Común | 5+ | — | — | 1 | throne, foreman, table | — |
| 303 | `echo_of_first_fight` | El eco de tu primer combate | Poco común | 5+ | — | — | 1 | crypt, skeleton | — |
| 304 | `spare_parts_heaven` | El cielo de las piezas sueltas | Común | 5+ | — | — | 1 | clockwork, tinkerer, cart | — |
| 305 | `sleep_debt_collector` | El cobrador de sueño | Poco común | 5+ | — | — | 1 | prison, taxdemon, scales | — |
| 306 | `ten_thousand_stairs_race` | La carrera que empezó hace mucho | Poco común | 6+ | — | — | 1 | ramparts, bannerman, stairs | — |
| 307 | `museum_of_your_wounds` | La exposición de tus cicatrices | Raro | 6+ | — | — | 1 | theatre, plaguedoctor, mirror | — |
| 308 | `merchant_of_floors` | El vendedor de pisos | Raro | 6+ | — | — | 1 | street, npc:merchant, sign | — |
| 309 | `choir_of_floors` | Cada piso canta su nota | Raro | 7+ | — | — | 1 | cathedral, highpriest, organ | — |
| 310 | `small_god_lost` | El dios que se perdió | Épico | 7+ | — | — | 1 | sunken, oldgod, shrine | — |
| 311 | `shadow_tax_amnesty` | La amnistía de las sombras | Poco común | 6+ | — | — | 1 | street, shade, scales | — |
| 312 | `abyss_customer_service` | Atención al cliente del abismo | Poco común | 5+ | — | — | 1 | citadel, squire, table | — |
| 313 | `ship_in_the_ceiling` | El barco del techo | Poco común | 5+ | — | — | 1 | airship, ferryman, boat | — |
| 314 | `auction_of_endings` | La subasta de los finales | Raro | 8+ | — | — | 1 | theatre, taxdemon, table | — |
| 315 | `well_with_no_bottom` | El pozo que contesta desde el otro lado | Poco común | 6+ | — | — | 1 | cistern, well | — |
| 316 | `war_of_portraits` | El frente de los cuadros | Poco común | 6+ | — | — | 1 | citadel, commander, frame | — |
| 317 | `last_candle_floor` | El piso que se está apagando | Raro | 8+ | — | — | 1 | cathedral, candle, fire | — |
| 318 | `bottom_rumor` | El rumor del fondo | Raro | 10+ | — | bottom_guard | 1 | mine, ironcentipede, sign | — |
| 319 | `bottom_guard` | La que guarda la silla | Épico | 12+ | bottom_guard_open | bottom_chair | 1 | desert, sentinel, lantern | — |
| 320 | `bottom_chair` | Una silla | Legendario | 14+ | bottom_chair_open | — | 1 | astral, chair | `bottom_stone` |
| 321 | `repeating_floor` | Este piso ya lo has visto | Poco común | 10+ | — | — | 1 | mirrors, weaver, door | — |
| 322 | `your_own_statue` | El monumento a ti | Raro | 10+ | — | — | 1 | throne, gargoyle, statue | — |
| 323 | `train_of_floors` | El tren que atraviesa los pisos | Poco común | 10+ | — | — | 1 | mine, hellengine, lantern | — |
| 324 | `dark_that_asks` | La oscuridad que pregunta | Raro | 10+ | — | — | 1 | astral, abyssswarm, lantern | — |
| 325 | `shop_at_the_end` | La última tienda | Raro | 10+ | — | — | 1 | street, npc:merchant, stall | — |
| 326 | `inventor_of_monsters` | El taller de los monstruos nuevos | Épico | 11+ | — | — | 1 | laboratory, soulsmith, table | — |
| 327 | `eternal_wedding` | La boda que no termina | Poco común | 10+ | — | — | 1 | cathedral, bannerman, table | — |
| 328 | `name_of_the_tower` | Cómo se llama la torre | Épico | 12+ | — | — | 1 | library, highpriest, books | — |
| 329 | `queen_of_ants_letter` | La carta que cruza todos los pisos | Común | 10+ | — | — | 1 | hive, beetle, letter | — |
| 330 | `devil_at_chess` | La partida que se juega con pisos | Raro | 11+ | — | — | 1 | ramparts, demondie, chess | — |
| 331 | `colony_of_heroes` | El pueblo de quienes se quedaron | Poco común | 10+ | — | — | 1 | garden, barbarian, milk | — |
| 332 | `moth_eaten_sky` | El cielo apolillado | Raro | 12+ | — | — | 1 | astral, jellyfish, table | — |
| 333 | `beast_that_carries` | Lo que hay debajo | Épico | 15+ | — | — | 1 | boneyard, tombturtle, mountain | — |
| 334 | `future_heroine` | La que viene detrás | Raro | 15+ | — | — | 1 | crypt, squire, letter | — |
| 335 | `tribunal_of_floors` | Los pisos te devuelven algo | Épico | 15+ | — | — | 1 | throne, inquisitor, scales | — |
| 336 | `sun_factory` | La fábrica de mañanas | Raro | 13+ | — | — | 1 | forge, automaton, sun | — |
| 337 | `card_that_plays_you` | La carta que te juega a ti | Épico | 10+ | — | — | 1 | theatre, cardjack, mask | — |
| 338 | `quiet_floor` | El piso donde no pasa nada | Común | 8+ | — | — | 1 | garden, milk | — |
| 339 | `rain_of_swords` | La lluvia de espadas | Poco común | 7+ | — | — | 1 | ramparts, knight, sign | — |
| 340 | `shared_dream` | El sueño que comparte todo el piso | Poco común | 6+ | — | — | 1 | fungal, mycelid, nest | — |
| 341 | `dragon_kindergarten` | El recreo de los dragones | Poco común | 7+ | — | — | 1 | volcano, frostdragon, egg | — |
| 342 | `ghost_of_floor_boss` | El jefe que ganó | Épico | 9+ | — | — | 1 | throne, executioner, crown | — |
| 343 | `second_hand_miracles` | Milagros de segunda mano | Poco común | 6+ | — | — | 1 | street, highpriest, stall | — |
| 344 | `what_the_lamp_saw` | Lo que vio la linterna | Común | 6+ | — | — | 1 | mine, lantern | — |
| 345 | `cloud_of_unknowing` | El examen que ibas a suspender | Común | 7+ | — | — | 1 | library, acolyte, table | — |
| 346 | `twenty_floors_toast` | El brindis de los que bajan | Épico | 20+ | — | — | 1 | street, ettin, table | — |
| 347 | `author_of_the_wish` | La que pidió el deseo | Legendario | 20+ | — | — | 1 | astral, milk | — |
| 348 | `thousandth_door` | La puerta número mil | Raro | 20+ | — | — | 1 | mirrors, mimic, door | — |
| 349 | `floor_that_waited` | El piso que te estaba esperando | Raro | 12+ | — | — | 1 | garden, totem, bell | — |
| 350 | `wolf_at_the_loom` | La que teje el piso siguiente | Épico | 16+ | — | — | 1 | theatre, weaver, curtain | — |

## Historias enlazadas y finales alternativos

- La linterna extraviada: `lost_lantern` → `lantern_ferryman` → `hidden_dock`.
- La semilla del peregrino: `pilgrim_seed` → `hungry_garden` → `world_tree`.
- El prestamista sonriente: `smiling_lender` → `debt_collector` → `ledger_burner` / `smiling_lender` → `debt_collector` → `ledger_burner`.
- La máscara partida: `cracked_mask` → `mirror_tailor` → `faceless_ball`.
- La carta sellada: `sealed_letter` → `imprisoned_courier` → `tower_reply`.
- El juramento rojo: `red_vow` → `scar_broker` → `heart_gate`.
- La llave transparente: `glass_key` → `glass_lock` → `glass_stair` → `glass_sanctum`.
- El violín hueco: `hollow_violin` → `string_mender` → `buried_concert` → `final_note`.
- La brasa enjaulada: `caged_ember` → `ember_nursery` → `walking_furnace` → `phoenix_cradle`.
- El pasaporte de sal: `salt_passport` → `customs_of_ash` → `sunken_embassy` → `exile_return`.
- La hora prestada: `borrowed_hour` → `minute_prison` → `clock_heart` → `dawn_debt`.
- La piedra que recuerda: `stone_memory` → `memory_quarry` → `sleeping_mountain` → `mountain_verdict`.
- El huevo de cobre: `copper_egg` → `brass_incubator` → `clockwork_chick` / `copper_egg` → `brass_incubator` → `silent_bell`.
- El nombre robado: `stolen_name` → `name_registry` → `returned_name` / `stolen_name` → `name_registry` → `borrowed_crown`.
- El mapa de la cartógrafa ciega: `blind_map` → `compass_trial` → `true_north` / `blind_map` → `compass_trial` → `treasure_lie`.
- La sombra huérfana: `orphan_shadow` → `shadow_trial` → `shadow_reunion` / `orphan_shadow` → `shadow_trial` → `shadow_crown`.
- El santo de nadie: `nobody_saint` → `saint_procession` → `saint_feast`.
- El barco de papel: `paper_boat` → `letter_shipyard` → `small_sea`.
- La fragua que se enfrió: `cold_forge` → `hammer_widow` → `last_horseshoe`.
- La suplente: `understudy` → `torn_script` → `closing_night`.
- La receta de la abuela: `grandmother_recipe` → `frozen_pantry` → `three_bowls`.
- El que pinta los números: `floor_painter` → `number_strike` → `floor_zero`.
- Huellas de tu talla: `other_you_tracks` → `other_you_camp` → `other_you_door`.
- El retratista del pasillo: `portrait_studio` → `portrait_attic` → `portrait_party`.
- La cartógrafa que no termina: `infinite_cartographer` → `map_other_end` → `map_last_step`.
- El huevo de estrella: `star_egg` → `star_nursery` → `star_birth`.
- El primer monstruo: `first_monster` → `monster_reunion` → `monster_frame`.
- La moneda que vale cero: `coin_worth_nothing` → `nothing_bank` → `nothing_heir`.
- El rumor del fondo: `bottom_rumor` → `bottom_guard` → `bottom_chair`.

## Decisiones y consecuencias

### 01. Monedas entre las grietas (`scattered_coins`)

Etapa 1: Una moneda brilla en el suelo. Dos pasos más allá, otra. Y otra. El hilo de oro cruza el corredor y se asoma a una grieta de la que sube un aire tibio, como de boca abierta. Alguien pasó por aquí con el bolsillo roto… o alguien quiere que pienses eso. Del fondo llega un tintineo suave: todavía están cayendo.

- Recoger las monedas cercanas: **+35 de oro**. Recoges solo las que están a la luz, contando en voz baja. Cuando te apartas, la grieta suelta un suspiro largo, decepcionado, y el tintineo se detiene.
- Meter el brazo en la grieta [5 vida]: **+65 de oro**. Metes el brazo hasta el hombro. Tus dedos tocan metal, más metal… y luego algo que también estaba contando monedas. Tiras con fuerza: sales con un buen puñado y con la marca de cinco dientes muy pequeños.
- Seguir el camino: **nada**. Pasas de largo. A tu espalda, una moneda rueda sola hasta el borde y se deja caer.

### 02. El cofre que respira (`forgotten_chest`)

Etapa 1: Hay un cofre en mitad de la sala, sin polvo, sin llave y sin explicación. Su tapa sube y baja muy despacio, al compás de un ronquido. A su lado, una bolsa de cuero y un par de botas vacías cuentan media historia. La otra media, seguramente, está dentro.

- Abrir la tapa (65% éxito): **+70 de oro**. Levantas la tapa entre dos ronquidos. Dentro no hay lengua ni dientes: solo oro, y un cofre que se da la vuelta y sigue durmiendo. Si falla, **−6 de vida**. Levantas la tapa justo cuando despierta. El mordisco es rápido, casi educado; después el cofre se aleja a saltitos, ofendido.
- Recoger la bolsa de al lado: **+20 de oro**. Tomas la bolsa de quien llegó antes que tú. Pesa poco, y las botas parecen mirarte mientras te vas.
- Seguir el camino: **nada**. Te alejas de puntillas. El ronquido no cambia de ritmo hasta que doblas la esquina.

### 03. El vendedor de botellas vacías (`bottle_vendor`)

Etapa 1: Un anciano ha montado su puesto con cien botellas vacías, todas etiquetadas con letra de escuela: «Primavera, detrás del molino», «Cumbre, siete de la mañana», «Cocina de mi madre». Las sacude junto a tu oreja y jura que no están vacías. Hace tanto que no sube a la superficie que solo recuerda cómo era respirar gracias a ellas.

«El aire de aquí abajo ya lo han usado otros. Este lo guardé yo.»

- Comprar aire de primavera [30 oro]: **+20 de vida**. Rompes el lacre y la botella exhala: hierba cortada, lluvia reciente, un perro ladrando lejos. Durante un minuto entero no hay techo sobre tu cabeza, y el cuerpo se acuerda de cómo se cura.
- Comprar aire de cumbre [45 oro]: **+3 de vida máxima**. El frío te llena el pecho hasta donde nunca había llegado el aire. Cuando sueltas el aliento sigues siendo tú, pero cabes un poco más.
- Seguir el camino: **nada**. El anciano asiente sin rencor y vuelve a limpiar el polvo de sus botellas llenas de cielo.

### 04. El altar de las ocho gotas (`blood_altar`)

Etapa 1: Una balanza de piedra ocupa el altar. En un platillo hay ocho hoyuelos del tamaño de una gota; en el otro, monedas de reinos que ya nadie recuerda. No se ve sacerdote, ni dios, ni reglas escritas: solo un surco oscuro que baja por la piedra, gastado por generaciones de manos que hicieron exactamente lo que tú estás pensando.

- Entregar ocho gotas [8 vida]: **+90 de oro**. Cuentas las gotas. A la octava, la balanza se inclina con un golpe seco y las monedas resbalan hacia ti, todavía calientes.
- Dejar una ofrenda de oro [25 oro]: **+18 de vida**. Dejas oro donde otros dejaron sangre. El altar tarda en comprender el cambio, pero acaba devolviéndote algo de lo que les quitó a ellos.
- Vaciar el cuenco del altar [16 vida]: **eliges 1 de 3 cartas de 4★ o más**. Bebes lo que quedaba en el fondo: la voluntad de quienes pagaron de más. Una de sus técnicas se queda contigo.
- Seguir el camino: **nada**. Bajas la manga. El surco de la piedra seguirá esperando: tiene mucha más paciencia que tú.

### 05. El pozo de los susurros (`whispering_well`)

Etapa 1: El brocal está cubierto de nombres tallados, y junto a cada nombre, una cantidad. Al asomarte, el pozo pronuncia el tuyo con la voz de alguien que te quiso. Promete triplicar lo que arrojes. Promete muchas cosas. Lo hace en un susurro tan cercano que tardas en notar que no hay eco: la voz no viene del fondo, sino de justo detrás de tu oído.

«Tírame algo. Lo que sea. Siempre devuelvo.»

- Lanzar una moneda de plata [20 oro] (60% éxito): **+95 de oro**. La moneda cae durante demasiado tiempo. Luego suben tres, girando, mojadas de un agua que no refleja nada. Si falla, **nada**. La moneda cae. Esperas. El pozo carraspea, dice que ya veremos, y tu nombre aparece tallado en el brocal junto a una cifra.
- Escuchar demasiado cerca [4 vida]: **+2 de suerte**. Pegas la oreja a la piedra y dejas que hable. Entre las mentiras hay una verdad pequeña y afilada sobre cómo caen los dados. Al apartarte tienes sangre en el lóbulo.
- Seguir el camino: **nada**. Te alejas mientras el pozo prueba con otras voces, una por una, hasta quedarse sin ninguna que te importe.

### 06. La poza del olvido (`forgetting_pool`)

Etapa 1: El agua está tan quieta que parece un suelo. Cuando te inclinas, no te devuelve el rostro: te devuelve tus cartas, una detrás de otra, abiertas en abanico bajo la superficie. Algunas pesan más de lo que ayudan. Basta con tocar una para que el agua la olvide, y tú con ella. En la orilla hay una copa atada con una cadena, por si alguien prefiere beberse lo que otros dejaron.

- Olvidar una carta [10 oro]: **pierdes una carta que eliges**. Tocas una carta con la yema del dedo y sus colores se corren. Al levantar la mano ya no recuerdas cuál era, solo que ahora caminas con menos peso.
- Beber un recuerdo: **+14 de vida**. Bebes el recuerdo de un verano ajeno: una mesa larga, risas, pan. No es tuyo, pero reconforta como si lo fuera.
- Seguir el camino: **nada**. Remueves el agua con la bota. Las cartas se deshacen en ondas y vuelve a ser solo un charco.

### 07. El buhonero de los bolsillos (`relic_peddler`)

Etapa 1: Su abrigo tiene cuarenta bolsillos y de cada uno asoma una mano. Unas ofrecen anillos, otras llaves, otras se frotan los dedos pidiendo. El buhonero sonríe con aire de disculpa: heredó el negocio, dice, y las manos venían incluidas. Todas mienten sobre lo que venden salvo una, y él ha jurado no decir cuál. Mira muy fijamente un bolsillo de la izquierda mientras lo jura.

«Yo no le digo nada. Pero si yo fuera usted, miraría a la izquierda.»

- Comprar la Pata de Conejo [85 oro]: **reliquia `rabbit_foot`**. Pagas a la mano correcta. Te estrecha los dedos con fuerza, casi con cariño, antes de soltar en tu palma una pata de conejo todavía tibia.
- Cambiar sangre por provisiones [7 vida]: **+55 de oro, +4 de vida**. Una mano muy limpia saca una lanceta; otra, un vendaje. Te pagan bien, y la más pequeña te despide con la mano.
- Seguir el camino: **nada**. Cuarenta manos te dicen adiós. Una de ellas, la de la izquierda, se lleva la palma a la frente.

### 08. El bazar de las tres máscaras (`masked_bazaar`)

Etapa 1: Tres máscaras flotan ante una cortina: una ríe, otra llora, otra no se ha decidido. La entrada cuesta una moneda por cada rostro que hayas olvidado, y la máscara indecisa ya ha hecho la cuenta por ti. Detrás de la cortina se oyen regateos, un organillo y tu propia voz pidiendo que le envuelvan algo para regalo.

«Pase, pase. Usted ya está dentro; solo falta que entre.»

- Pagar entrada y mirar los puestos [20 oro]: **nada**. Pagas y la cortina te pasa por encima como una ola tibia. Al otro lado hay olor a canela y faroles sin llama. Abre otra decisión en esta sala.
- Seguir el camino: **nada**. Decides que hoy tienes suficientes rostros. La máscara que lloraba parece aliviada.

Etapa 2: Los puestos se pliegan a tu paso: el bazar existe solo mientras no has comprado, y ya empieza a desvanecerse por los bordes. Te queda tiempo para un trato, uno solo. La mercader del tónico azul te hace señas; frente a ella, un hombre sin boca enseña cartas que nadie debería saber jugar.

«Una compra. Después, ni usted ni yo habremos estado aquí.»

- Comprar el tónico azul [30 oro]: **+30 de vida**. El tónico sabe a la noche antes de un viaje. Cuando abres los ojos estás en un pasillo vacío, con la botella en la mano y el cuerpo entero.
- Comprar una lección prohibida [40 oro]: **mejoras una carta que eliges**. El hombre sin boca te corrige la mano, el codo, la mirada. Una de tus cartas sale del bazar hablando otro idioma.
- Comprar el lote de las máscaras [90 oro]: **eliges 1 de 3 cartas de 4★ o más**. Tres máscaras vuelcan sus cartas sobre el tapete. Solo podrás quedarte con una; las otras dos ya ríen.
- Salir sin comprar: **nada**. Sales con las manos vacías. El bazar se cierra a tu espalda como un libro que alguien termina.

### 09. La guardia que aún espera (`weary_guard`)

Etapa 1: La guardia lleva la insignia de un rey que murió hace tres siglos. Nadie vino a relevarla, así que siguió. Ha gastado un surco en el suelo de tanto dar la misma vuelta, y cuando te ve se cuadra, avergonzada de que la encuentres sentada. Tiene vendas limpias, dobladas con esmero, y ninguna herida en la que usarlas.

«¿Traes noticias? No hace falta que sean buenas.»

- Escuchar su historia: **+10 de vida**. Le hablas del cielo, del precio del pan, de que ya no hay guerra. Ella te venda mientras escucha y aprieta un poco más de la cuenta cuando le dices que puede irse a casa.
- Pagarle por sus provisiones [20 oro]: **+22 de vida**. Acepta las monedas porque así es un trato y no una limosna. Te deja el botiquín entero y vuelve a su puesto con la espalda más recta.
- Seguir el camino: **nada**. Le devuelves el saludo. Oyes sus pasos reanudar la ronda, exactos, detrás de ti.

### 10. El cocinero de las ratas (`rat_cook`)

Etapa 1: Una rata con gorro de cocinero remueve un caldero sobre un fuego que no está encendido. El caldo se mueve igual. Hay mesas puestas para veinte y ningún cliente, y en la pared, una crítica enmarcada: «Inolvidable». Alguien ha tachado el resto. La rata te señala una silla con el cucharón y espera, con los bigotes temblando de esperanza.

«Hiiic. (Parece decir: hoy es el día.)»

- Comprar un plato [12 oro] (80% éxito): **+18 de vida**. Está bueno. Está escandalosamente bueno. Repites, y la rata se seca los ojos con el delantal. Si falla, **−4 de vida**. Está bueno hasta que algo en el plato te devuelve el mordisco. La rata se tapa la cara con el gorro: otra vez el ingrediente fresco.
- Ayudar a limpiar la cocina [3 vida]: **+30 de oro**. Friegas ollas en las que cabrías de pie y te raspas las manos con el fondo. La rata te paga la jornada completa y te guarda las sobras, por si acaso.
- Pedirle la receta [55 oro]: **reliquia `rat_ladle`**. La rata lo piensa mucho. Al final no te da la receta, que es secreta, sino el cucharón: dice que lo demás se aprende.
- Seguir el camino: **nada**. Te disculpas señalando una prisa inventada. La rata asiente y vuelve a poner tu plato en su sitio, por si vuelves.

### 11. El manantial de raíces (`root_spring`)

Etapa 1: El primer descenso termina en un lugar que no debería existir: raíces gruesas como brazos han roto la bóveda y por ellas baja agua clara, gota a gota, desde un bosque que está encima de todo esto. El sonido es tan amable que tardas en ver las monedas del fondo. Cada una fue un deseo. Casi todas fueron el mismo.

- Beber despacio: **+3 de vida, +3 de vida máxima**. Bebes sin prisa, de rodillas. El agua sabe a hojas y a mañana. Algo echa raíces también dentro de ti.
- Recoger las monedas del fondo: **+30 de oro**. Recoges los deseos de otros. Procuras no leer los nombres grabados en el canto, pero ya has leído dos.
- Seguir el camino: **nada**. Dejas caer tu propia moneda, por costumbre, y sigues bajando.

### 12. El maestro de madera (`rusty_training`)

Etapa 1: Un muñeco de entrenamiento gira sobre su eje y te corrige la postura con una voz prestada. Conserva las marcas de mil alumnos: cortes, quemaduras, un par de corazones con iniciales. Dice que recuerda cada golpe y quién lo dio, y que ninguno volvió para contarle si sirvió de algo. Se coloca en guardia. No tiene cara, pero está claro que te está evaluando.

«Otra vez. El codo. Otra vez.»

- Pagar una lección [25 oro]: **mejoras una carta que eliges**. Te enseña lo que cuesta dinero: por qué fallan los golpes que no fallan. Al salir, tus manos ya no preguntan.
- Practicar sin protección [7 vida]: **mejoras una carta que eliges**. Sin protección se aprende antes, repite, y te lo demuestra cuarenta veces. Terminas con los nudillos abiertos y un movimiento nuevo.
- Retar al maestro en serio (50% éxito): **reliquia `wooden_medal`**. Le arrancas un brazo. Hay un silencio larguísimo y después el muñeco se inclina: nadie había aprobado nunca. Te cuelga una medalla de madera. Si falla, **−9 de vida**. Te tumba tres veces con el mismo movimiento, y las tres te explica cómo lo ha hecho.
- Seguir el camino: **nada**. Haces una reverencia. El muñeco te corrige también la reverencia.

### 13. El jardín que escucha (`spore_garden`)

Etapa 1: Entras en una sala de setas altas como niños y todas se inclinan a la vez hacia ti, como un público cuando se levanta el telón. No tienen ojos. Escuchan. Tu corazón retumba en el silencio esponjoso y los sombreros empiezan a oscilar, muy despacio, siguiendo el compás. Es la primera música que oyen desde que alguien murió aquí, y no quieren que termine.

- Darles de beber sangre [6 vida]: **+3 de suerte**. Dejas caer unas gotas sobre el musgo y el jardín entero se ilumina. Una espora se te posa en la frente: a partir de ahora habrá quien escuche por ti.
- Recoger setas seguras: **+8 de vida**. Recoges las setas que se apartan para que las tomes. Saben a tierra mojada y a siesta.
- Seguir el camino: **nada**. Sales caminando a contratiempo. Las setas tardan en dejar de bailar.

### 14. Los escalones rotos (`collapsed_stair`)

Etapa 1: La escalera se rindió hace años y se llevó consigo a quien bajaba por ella. Entre los bloques asoma una correa de cuero y, tirando un poco de imaginación, una bolsa entera. Las piedras se sostienen unas a otras con un equilibrio de naipes. Cada vez que respiras fuerte, cae un hilo de arena, como si el derrumbe solo estuviera descansando.

- Bajar entre las piedras (75% éxito): **+55 de oro**. Bajas midiendo cada apoyo, sin respirar. La correa cede, la bolsa sale, y el derrumbe entero espera a que estés arriba para venirse abajo aplaudiendo. Si falla, **−4 de vida**. Apoyas el pie en la única piedra que no debías. Sales de un salto, con polvo hasta en los dientes y sin la bolsa.
- Buscar en el borde: **+15 de oro**. Barres el borde con la mano. Unas monedas, un botón de plata y la certeza de haber sido prudente.
- Seguir el camino: **nada**. Dejas la bolsa donde está. Quizá su dueño vuelva; aquí abajo han pasado cosas más raras.

### 15. El escriba de hueso (`bone_scribe`)

Etapa 1: El escriba moja la pluma en su propio tintero, que lleva donde otros llevan el corazón, y escribe sobre costillas con una letra preciosa. Sus estantes no guardan libros sino esqueletos enteros, encuadernados en cuero: las batallas de cada uno, contadas desde dentro. Algunas historias, te advierte, no se leen; se heredan.

«Esta termina mal. Esta también. Esta termina peor, pero enseña muchísimo.»

- Comprar una historia [30 oro]: **eliges 1 de 3 cartas de 3★ o más**. Descuelga tres costillas y te deja elegir. Al leer la última línea, tus manos ya saben hacer lo que cuenta.
- Dictarle tus heridas: **+10 de vida**. Le dictas tus heridas de una en una. Él las escribe y ellas, satisfechas de que alguien haya tomado nota, se van cerrando.
- Seguir el camino: **nada**. El escriba deja una costilla en blanco sobre la mesa y escribe tu nombre en el lomo. Sin prisa.

### 16. El cirujano carmesí (`red_surgeon`)

Etapa 1: El quirófano está impecable, y eso es lo inquietante. El cirujano ordena sus instrumentos por tamaño y te explica, sin que preguntes, que él no corta carne: extrae futuros. El que ibas a tener de anciano, por ejemplo, está muy bien conservado y a cambio puede hacer maravillas con el presente. En los frascos de la pared, pequeñas vidas que no fueron golpean el cristal.

«No dolerá. Dolerá después, cuando debiera haber ocurrido.»

- Entregar una parte de tu futuro [5 vida máxima]: **+20 de vida, mejoras una carta que eliges**. Te saca del costado una tarde junto al mar que ya no vivirás. A cambio, algo en ti se vuelve exacto como un bisturí.
- Comprar una sutura normal [25 oro]: **+18 de vida**. Hoy solo quieres hilo y aguja. El cirujano suspira, te cose con puntadas perfectas y cobra lo justo.
- Seguir el camino: **nada**. Sales de espaldas. En la pared, un frasco vacío ya tiene etiqueta.

### 17. La caja de la cisterna (`sunken_safe`)

Etapa 1: Bajo dos cuerpos de agua negra hay una caja fuerte. Desde la orilla la distingues perfectamente, porque nada la tapa y porque el agua no te refleja a ti: refleja la sala vacía. Alguien dejó una cuerda con un gancho, un cartel que dice «Usen la cuerda» y, clavado en el cartel, un guante de buzo con la mano todavía dentro.

- Bucear hasta el fondo (55% éxito): **+110 de oro**. Bajas, giras, tiras. La puerta se abre con una burbuja enorme, y subes con las manos llenas antes de que lo que respira ahí abajo termine de despertarse. Si falla, **−10 de vida**. A medio camino, algo te sujeta el tobillo con mucha calma. Cuando consigues soltarte ya no te queda aire ni ganas.
- Pescar con una cuerda [5 oro]: **+30 de oro**. Usas la cuerda, como dice el cartel. Pescas una bolsa, una bota y la aprobación silenciosa de un guante.
- Seguir el camino: **nada**. Dejas que el agua guarde lo que guarda. En la superficie, la sala sigue vacía.

### 18. El coro sin garganta (`silent_choir`)

Etapa 1: Treinta difuntos ocupan la sillería del coro, de pie, con la boca abierta. No sale nada. Llevan así desde la última nota de su propio funeral, que quedó a medias porque el organista también se murió. Ensayan, esperan, vuelven a ensayar. Cuando entras, los treinta giran la cabeza hacia tu pecho, donde hay algo que ellos ya no pueden poner: el compás.

- Prestarles tu latido [10 vida]: **+5 de vida máxima**. Marcas el ritmo con el puño sobre el corazón y se lo prestas entero. Cantan. Cuando te devuelven el latido, ha crecido.
- Ofrecer monedas para su funeral [18 oro]: **+15 de vida**. Pagas las velas que faltaban, y las flores. El coro no canta, pero sonríe, y es un poco peor y un poco mejor.
- Dirigirlos hasta el final [18 vida]: **reliquia `mute_score`**. Los llevas nota a nota, dejándote la voz que ellos no tienen. Al acabar, treinta sillas vacías y una partitura en blanco que solo suena si se sabe esperar.
- Seguir el camino: **nada**. Cierras la puerta con cuidado para no estropear el silencio, que ensayan muy bien.

### 19. La estatua que llora sal (`grieving_statue`)

Etapa 1: La estatua representa a una reina que perdió a alguien, y el escultor se tomó el encargo tan en serio que la piedra aún llora. Las lágrimas bajan espesas, blancas de sal, y donde caen las grietas del suelo se han cerrado. A sus pies hay un cuenco vacío. Durante siglos le trajeron ofrendas. Luego los que la recordaban también necesitaron estatuas.

- Llenar el cuenco [20 oro]: **+24 de vida**. Las monedas suenan en el cuenco y la piedra, por un instante, deja de llorar. La última lágrima cae sobre tus heridas y las sella.
- Secar sus lágrimas: **+7 de vida**. Le secas la cara con la manga. No sirve de nada, y ella lo agradece como si hubiera servido.
- Quedarte a llorar con ella [4 vida máxima]: **reliquia `salt_tear`**. Pones nombre a lo que tú también perdiste. Ella te escucha con toda la paciencia de la piedra y al final te confía una lágrima: endurecida, escuece y protege.
- Seguir el camino: **nada**. Inclinas la cabeza. Detrás de ti, el goteo sigue marcando los segundos de alguien.

### 20. El auditor de la cripta (`crypt_auditor`)

Etapa 1: Una mesa cierra el paso, y detrás de ella, un funcionario muerto con manguitos y visera. Todo lo que baja debe ser declarado: el oro, las armas, las intenciones. Lleva once siglos con el mismo expediente y no permite bromas. Sella tres veces el aire, moja la pluma y te mira con las cuencas vacías, esperando que cometas el error de sentarte.

«Nombre, motivo del descenso y causa prevista de la muerte.»

- Aceptar la revisión: **nada**. Te sientas. El auditor abre un libro del tamaño de una lápida exactamente por tu página. Abre otra decisión en esta sala.
- Seguir el camino: **nada**. Declaras que no tienes nada que declarar. «Eso también es un formulario», dice, pero ya estás lejos.

Etapa 2: Tu vida ocupa dos columnas. En la izquierda, lo que tomaste; en la derecha, lo que debes. La tinta de la segunda sigue fresca y al inclinar el libro resbala por la página y gotea en el suelo. El auditor señala la cifra final con un dedo pulido por el uso. No parece disfrutarlo. Tampoco parece que le importe.

«Puede pagar, reclamar o fallecer. Hay ventanilla para las tres.»

- Pagar y recibir el certificado [50 oro]: **+4 de suerte**. El sello cae como una puerta. Tu certificado dice que, a efectos legales, la mala suerte ya no te corresponde.
- Arrancar la página (50% éxito): **+145 de oro**. Arrancas la hoja y corres. En el reverso hay una fianza a tu nombre que nadie te había mencionado. Si falla, **−12 de vida**. La página se retuerce en tu mano y la tinta te sube por los dedos, hirviendo. El auditor anota la agresión.
- Exigir el libro de reclamaciones [14 vida]: **reliquia `audit_stamp`**. Rellenas ochenta folios con la mano dormida. Al terminar, el auditor se quita la visera, se levanta y te cede el sello. Llevaba once siglos esperando a alguien igual de terco.
- Negarse y marcharse: **nada**. Te levantas sin firmar. Tu página queda abierta, y la columna de la derecha sigue goteando.

### 21. La última brasa (`frost_hearth`)

Etapa 1: En el centro de una sala de hielo arde una brasa del tamaño de una uña. Es todo el fuego que queda en este piso, y alrededor se han sentado tantos viajeros a lo largo de los años que el hielo conserva la forma de sus espaldas. Una criatura de escarcha la vigila de lejos, sin acercarse, con la envidia triste de quien no puede tocar lo que cuida.

«No la soples. Está cansada.»

- Comprar leña al guardián [20 oro]: **+18 de vida**. Compras un haz de leña y la brasa, incrédula, se convierte en hoguera. La sala entera gotea de gusto, y el frío te suelta los huesos.
- Calentarte unos instantes: **+8 de vida**. Acercas las manos. Es poquísimo calor, pero lo reparte como si le sobrara.
- Seguir el camino: **nada**. Sigues adelante con el cuello subido. La brasa se queda un momento mirando el sitio donde estabas.

### 22. La escultora de hielo (`ice_sculptor`)

Etapa 1: La escultora trabaja sin modelo, porque el modelo eres tú: en cuanto entras, sus cinceles se mueven solos y del bloque empieza a salir una figura con tu postura, tu arma, tus cicatrices. La figura hace el gesto que mejor te sale, pero lo hace perfecto. Es incómodo verlo. Es lo que podrías ser si no dudaras.

«No te muevas. O muévete mejor.»

- Dejar que talle tu recuerdo [6 vida]: **mejoras una carta que eliges**. Te mide las cicatrices una a una y cobra en ellas. Cuando la figura se derrite, el gesto perfecto te lo llevas puesto.
- Comprar una miniatura [25 oro]: **+2 de suerte**. Compras un copo tallado con doscientas caras distintas. Todas sonríen al girarlo hacia el lado bueno.
- Pedir una réplica exacta [70 oro]: **copias una carta que eliges**. Trabaja toda la noche. Al amanecer hay dos iguales y ni ella sabe ya cuál era la primera.
- Seguir el camino: **nada**. Te vas antes de que termine la cara. Prefieres no saber qué expresión te había puesto.

### 23. La caravana inmóvil (`frozen_caravan`)

Etapa 1: La caravana se detuvo a mitad de una carcajada. Los mercaderes sonríen bajo dos dedos de hielo, con las riendas en la mano y el vino a medio servir; el cochero le está guiñando un ojo a alguien que ya no está. No hubo miedo, eso es seguro. Los carros siguen cargados, y entre las ruedas la nieve no tiene más huellas que las tuyas.

- Romper el hielo con las manos [7 vida]: **+90 de oro**. Golpeas el hielo hasta que cede la lona del segundo carro. Te sangran los nudillos, y uno de los mercaderes, juraría cualquiera, sonríe un poco menos.
- Buscar fuera de los carros: **+25 de oro**. Buscas alrededor, donde cayó lo que nadie echaría en falta. Algo hay. Les das las gracias en voz alta.
- Seguir el camino: **nada**. Pasas entre los carros sin tocar nada. Al fondo, muy despacio, el cochero termina de guiñar el ojo.

### 24. El vendedor de minutos (`time_vendor`)

Etapa 1: Vende minutos. Los lleva en un muestrario de relojero, cada uno en su cajita de terciopelo, y asegura que todos son de primera mano: minutos que alguien desperdició mirando una pared y que él recogió antes de que se enfriaran. Con uno de ellos se puede vivir dos veces el mismo momento. La segunda vez siempre duele, advierte. Pero la segunda vez, además, se sabe.

«¿Cuánto vale un minuto? Depende de cuál le falte.»

- Comprar un minuto [25 oro]: **nada**. Abres la cajita. El reloj de la pared tose, retrocede, y te ves entrar de nuevo por la puerta. Abre otra decisión en esta sala.
- Seguir el camino: **nada**. «Lo entiendo», dice, y se guarda en el muestrario el minuto que acabas de gastar en decidirte.

Etapa 2: Todo ocurre otra vez: la misma puerta, la misma gota cayendo del techo, tu misma duda. Solo que ahora vas un paso por delante de ti. Tienes sesenta segundos ya usados y puedes llevarte de ellos una sola cosa antes de que vuelvan a gastarse. El relojero aparta la mirada, por delicadeza.

«Rápido no. Solo antes.»

- Recordar la técnica [40 oro]: **mejoras una carta que eliges**. Ves tu propio error desde fuera, lento, evidente, casi tierno. No volverás a cometerlo.
- Recordar el número ganador [8 vida]: **+4 de suerte**. Memorizas dónde cae cada cosa. El mundo tiene menos azar cuando ya lo has visto, aunque la cabeza te estalle.
- Quedarte con el minuto [6 vida máxima]: **reliquia `borrowed_minute`**. Cierras el puño y no lo sueltas. El relojero palidece: se supone que eso no se puede hacer. Desde hoy, algo en ti ocurre dos veces.
- Olvidar el minuto: **nada**. Dejas que el minuto se gaste solo, como hacen todos. Por la puerta no entra nadie.

### 25. La adivina de nieve (`snow_oracle`)

Etapa 1: La adivina extiende la mano y deja que los copos se posen en ella sin derretirse. En cada uno, si te acercas, hay una muerte diminuta: una caída, unas fauces, una fiebre tonta. Todas podrían ser la tuya. Las va soplando de una en una con total naturalidad, como quien deshoja una flor. Te pregunta cuál prefieres no tener.

«Esta es bonita. Mira. Casi ni te enteras.»

- Renunciar a uno de tus destinos [4 vida máxima]: **+5 de suerte**. Renuncias a un destino largo y tranquilo. El copo se apaga, y todos los demás, asustados, se apartan un poco de ti.
- Pedir una lectura breve [30 oro]: **+2 de suerte**. Una lectura corta, sin finales. Te dice dónde no poner el pie mañana, y con eso basta.
- Seguir el camino: **nada**. Cierras los ojos al pasar. Un copo se te posa en la mejilla y se derrite. Eso, dicen, es buena señal.

### 26. La escama bajo el lago (`dragon_scale`)

Etapa 1: Bajo el hielo del lago duerme una escama del tamaño de una puerta, y dentro de la escama late un corazón de hierro. Perteneció a la última dragona: la que incendió el mar para que nadie pudiera seguirla. Su fantasma ronda la orilla, transparente, sin fuego ya, y te observa con la curiosidad de quien no recuerda si debería matarte.

«Pequeña cosa caliente. ¿A qué has bajado?»

- Arrancar el corazón del hielo [15 vida]: **reliquia `iron_heart`**. Rompes el hielo con las manos y metes los brazos hasta el fondo. El corazón pesa como una vida entera. Ella te mira hacerlo y no te detiene.
- Vender un fragmento de escama: **+170 de oro**. Arrancas un fragmento de escama del tamaño de tu mano. Vale lo que un caballo. La dragona resopla: lo tiene por justo.
- Contarle a qué has bajado [12 vida]: **reliquia `dragon_tear`**. Le dices la verdad, que es más larga de lo que pensabas. Cuando terminas, la dragona se inclina sobre ti y deja caer una sola lágrima: mitad fuego, mitad mar.
- Seguir el camino: **nada**. Retrocedes sin darle la espalda. El hielo se cierra y, debajo, el corazón sigue contando.

### 27. La fragua de ceniza (`ember_forge`)

Etapa 1: Del herrero solo quedan las manos. El resto se fue convirtiendo en humo, golpe a golpe, hasta que un día no hubo nadie detrás del martillo y el martillo siguió. Flotan sobre el yunque, enormes, con cicatrices preciosas, y hacen un gesto inconfundible: enséñame lo que traes. En las paredes cuelgan las obras de tres mil años. Ninguna está firmada.

- Pagar una nueva técnica [45 oro]: **mejoras una carta que eliges**. Pagas. Las manos toman tu carta, la calientan, la doblan sobre sí misma y te la devuelven con un filo que antes no estaba.
- Cambiar sangre por acero [10 vida]: **mejoras una carta que eliges**. Las manos te piden acero, y el único que tienes corre por dentro. Trabajan con él con un respeto infinito.
- Pedir un baño de oro [120 oro]: **una carta que eliges se vuelve dorada**. Las manos se frotan, encantadas: hace siglos que nadie les pide algo bonito. Funden tus monedas y las vierten sobre una carta hasta que brilla sola.
- Seguir el camino: **nada**. Las manos se despiden agitando los dedos y vuelven al trabajo. El humo parece sonreír.

### 28. Los peregrinos de ceniza (`ash_pilgrims`)

Etapa 1: Veinte peregrinos de ceniza caminan en círculo alrededor de una hoguera. Buscan el lugar donde se apagó el primer fuego del mundo y, como están hechos de lo que sobró, sospechan que lo llevan encima. No tienen prisa ni mapa. Cuando te ven, uno se aparta y deja un hueco en la fila; otro, un hueco junto al fuego. Tú eliges cuál.

«Siéntate. Todo lo que arde descansa.»

- Compartir provisiones [15 oro]: **+20 de vida**. Compartes pan y ellos comparten calor. Al levantarte, tienes las rodillas negras de ceniza y el cuerpo ligero.
- Escuchar sus oraciones: **+2 de suerte**. Escuchas una oración que consiste en una sola palabra repetida hasta que deja de significar y vuelve a significar otra cosa.
- Seguir el camino: **nada**. Caminas con ellos media vuelta y sigues recto. Nadie pierde el paso.

### 29. El peaje de la sangre negra (`lava_toll`)

Etapa 1: El río de lava tiene un puente, y el puente tiene un cobrador. No quiere oro: el oro aquí se derrite. Compra gotas de sangre que no volverás a fabricar, de las primeras, las que tienes desde que naciste. Las guarda en frascos con fecha. Mientras negocia, no aparta la vista de tu pulso, ahí en la muñeca, con el cariño de un coleccionista.

«La del fondo. La vieja. Esa es la que vale.»

- Vender parte de tu vitalidad [6 vida máxima]: **+235 de oro**. Saca una gota tan oscura que parece piedra. No duele nada. Al ponerte de pie, sin embargo, hay un cansancio nuevo que ya no se irá.
- Ofrecer una muestra pequeña [8 vida]: **+80 de oro**. Una muestra corriente, de la que se repone sola. El cobrador paga con desgana y etiqueta el frasco: «normal».
- Ofrecerle una herida que no cierra: **eliges 1 de 3 cartas de 4★ o más, +1 Heridas en tu mazo**. El cobrador aplaude. Te la deja a ti, claro, él solo quería verla; y en pago te abre el cajón de las cosas que nadie reclama.
- Seguir el camino: **nada**. Cruzas por las piedras, saltando. El cobrador te desea buen viaje y buena tensión arterial.

### 30. El observatorio enterrado (`star_observatory`)

Etapa 1: Alguien construyó un observatorio en el lugar más profundo que pudo encontrar. Tardas en entenderlo: el telescopio no apunta hacia arriba. Las estrellas están aquí, cientos, enterradas, y son ellas las que miran hacia la superficie buscando una salida. El astrónomo les lee en voz baja cartas del cielo. Dice que así tardan más en apagarse.

«Se cayeron. Nadie habla de eso. ¿A dónde creías que iban?»

- Compartir tu luz con las estrellas [20 vida]: **+8 de vida máxima, +4 de suerte**. Dejas que una estrella se caliente en tu pecho. Quema como quema la fiebre. Cuando se marcha, te ha dejado encendida una habitación que no sabías que tenías.
- Comprar un mapa del cielo [60 oro]: **+3 de suerte**. El mapa es del cielo de dentro de mil años. Se lee mal, pero acierta.
- Seguir el camino: **nada**. El astrónomo sigue leyendo. Una estrella parpadea dos veces cuando pasas: nada, un saludo.

### 31. El deseo que queda (`last_wish`)

Etapa 1: La lámpara está abollada, sin brillo, sobre un pedestal lleno de marcas de dedos. El genio que sale de ella también. Ha concedido reinos, venganzas y amores, y de todos le quedan quejas. Le resta un único deseo por cumplir antes de ser libre, y te pide, casi te ruega, que sea pequeño. Lo imposible ya se lo pidió otro. Es por eso que existe esta mazmorra.

«Uno. Que sea sencillo, por favor. Que esta vez salga bien.»

- Desear seguir viviendo: **+40 de vida, +12 de vida máxima**. El genio cierra los ojos, sorprendido de que alguien pidiera justamente eso. Cuando los abre, tú respiras más hondo y él, por fin, sonríe.
- Desear una fortuna: **+500 de oro**. Chasquea los dedos con una mueca. El oro cae del techo durante un buen rato. «Lo de siempre», murmura, pero no te lo reprocha.
- Desear que él sea libre: **reliquia `wish_ember`**. Tarda en comprenderlo. Luego se ríe, y es la primera risa que se oye en este piso. Antes de irse deja en tu mano lo que quedaba de su fuego.
- Seguir el camino: **nada**. Posas la lámpara en su sitio. El genio asiente despacio: hacía siglos que nadie se iba sin pedir nada.

### 32. La subasta de la luna hueca (`moon_auction`)

Etapa 1: Hay un teatro excavado en la cara oculta de una luna, y en el teatro, tres sombras que pujan por cosas que todavía no existen: el primer invierno de una guerra, la voz de alguien que nacerá mañana, tu próxima victoria. El subastador, redondo y pálido, golpea la mesa sin mirar. Queda una butaca libre. Tiene tu nombre bordado, y el hilo está gastado.

«¡Lote cuarenta y uno! ¿Quién da algo por lo que aún no ha perdido?»

- Comprar un asiento [30 oro]: **nada**. Te sientas. Las tres sombras se inclinan para saludar. Una de ellas tiene tu manera de cruzar las piernas. Abre otra decisión en esta sala.
- Seguir el camino: **nada**. Retrocedes por el pasillo. «Adjudicado a nadie», canta el subastador, y nadie sonríe, satisfecho.

Etapa 2: El subastador levanta un paño y, por cortesía con quien viene por primera vez, te concede una puja sin rivales. Las sombras guardan las manos bajo la mesa. Sobre el terciopelo hay un corazón de hierro que late, una lección manuscrita que gotea tinta y, apartado, el propio mazo con el que está golpeando. Al ver que lo miras, deja de golpear.

«Eso no está en… Bueno. Todo está en venta.»

- Pujar por el Corazón de Hierro [100 oro]: **reliquia `iron_heart`**. El mazo cae. El corazón deja de latir en la mesa y empieza a hacerlo en tu zurrón, muy cerca del tuyo.
- Pujar con tu sangre por una lección [12 vida]: **+3 de suerte, mejoras una carta que eliges**. Pagas en gotas, y las sombras aplauden con guantes. La lección te arde en las manos hasta que la aprendes.
- Pujar por el mazo del subastador [160 oro]: **reliquia `moon_gavel`**. Se hace un silencio de eclipse. Él mira el mazo, te mira a ti, se encoge de hombros y lo adjudica golpeando la mesa con el puño.
- Abandonar la subasta: **nada**. Te levantas. La butaca se pliega sola y el hilo de tu nombre pierde una puntada.

### 33. La linterna extraviada (`lost_lantern`)

Etapa 1: Una luz tiembla en el recodo, debajo de una mochila vacía. Es una linterna de barco, de las que se cuelgan en la proa, y lleva un nombre grabado en el asa con la letra torcida de quien está aprendiendo a escribir. No hay agua cerca. No hay nadie. Pero la mecha se ha consumido apenas un dedo: quien la dejó aquí esperaba volver enseguida.

- Recoger la linterna: **nada**. La levantas y la llama se endereza, como si reconociera una mano. Apunta, muy ligeramente, hacia abajo. Alguien tiene que estar buscándola. Marca: `lantern_found` → `lantern_ferryman`.
- Vender sus piezas: **+40 de oro**. La desmontas con cuidado y guardas las piezas. El asa, con su nombre, la dejas en el suelo; no has podido venderla.
- Seguir el camino: **nada**. La luz te sigue por la pared durante un buen trecho, hasta que ya no alcanza.

### 34. El barquero sin ojos (`lantern_ferryman`)

Etapa 1: El barquero no tiene ojos, pero en cuanto doblas la esquina se pone en pie y la barca casi vuelca. «Esa luz», dice. Su hija bajaba cada noche a esperarlo al muelle con ella, para que él supiera hacia dónde remar. Una noche subió la niebla. Lleva desde entonces cruzando el mismo canal, de una orilla a la otra, sin luz y sin atreverse a parar.

«La letra del asa es suya. ¿Verdad que está torcida? Dime que está torcida.»

- Entregar la linterna y cruzar: **+12 de vida**. Cuelgas la linterna en la proa. El barquero apoya la mano en el asa, sobre el nombre, y rema sin decir palabra hasta un muelle que no sale en los mapas. Marca: `river_crossed` → `hidden_dock`.
- Aceptar solo una recompensa: **+105 de oro**. Aceptas su oro y le entregas la luz. Él no regatea. Se queda en la orilla acariciando el asa mientras te marchas.
- Seguir el camino: **nada**. Te guardas lo que sabes. A tus espaldas oyes el remo entrar en el agua, otra vez, hacia ningún sitio.

### 35. El muelle que no figura (`hidden_dock`)

Etapa 1: El muelle pertenece a un reino que se hundió con las luces encendidas. Los almacenes siguen llenos: especias, sedas, un trono embalado con paja. Al final de las tablas, sentada con los pies en el agua, hay una niña de niebla. El barquero se arrodilla a su lado y cuelga la linterna entre los dos. No te miran. Hablan muy bajito, y tienen para rato.

«Llévate lo que quieras. Nosotros ya tenemos.»

- Abrir el baúl del capitán: **+110 de oro, eliges 1 de 3 cartas de 4★ o más**. En el baúl del capitán hay oro de tres coronas y un cuaderno de combate que nadie ha vuelto a abrir. Quédate con la página que más te sirva.
- Descansar junto al agua: **+24 de vida, +4 de vida máxima**. Te sientas a la distancia justa para no estorbar. El agua sube y baja, y por primera vez en días no vigilas la puerta.
- Ayudarle a amarrar la barca: **reliquia `ferryman_oar`**. Ya no va a necesitar el remo. Lo saca del agua, lo seca con su manga y te lo entrega con las dos manos. Todavía empuja, aunque no haya río.
- Seguir el camino: **nada**. Te vas sin despedirte, para no interrumpir. La luz del muelle se ve durante muchísimo tiempo.

### 36. La semilla del peregrino (`pilgrim_seed`)

Etapa 1: El peregrino está sentado contra la pared y no va a levantarse. Lo sabe, y no parece importarle demasiado; lo que le preocupa es la semilla que guarda en el puño. Es la última del bosque donde nació. Quería plantarla en el lugar más oscuro que encontrara, para que hubiera un árbol donde menos falta hace, que es siempre donde más falta hace. Le han faltado unos pocos pisos.

«No pesa nada. Prométeme solo que no la plantarás donde haya sol.»

- Guardar la semilla: **nada**. Cierras la mano sobre la suya y prometes. Cuando la abres, la semilla late y el peregrino ha cerrado los ojos con cara de haber llegado. Marca: `seed_carried` → `hungry_garden`.
- Comer la semilla: **+12 de vida**. Se la quitas de los dedos y te la comes. Sabe a bosque entero. Él no dice nada, y ese nada te acompaña un buen rato.
- Seguir el camino: **nada**. Le tapas las piernas con su manta. Él sigue con el puño cerrado, esperando a otra persona.

### 37. La tierra hambrienta (`hungry_garden`)

Etapa 1: La semilla despierta en tu bolsillo y tira de ti. Te lleva a un huerto gris donde no crece nada: surcos rectos, tierra muerta y un espantapájaros que lleva tantos años sin pájaros que habla solo. Cuida el terreno igual. Riega el polvo. Quita malas hierbas que no hay. Cuando ve lo que traes, suelta la regadera.

«¿Es una semilla? ¿De verdad? No me gastes bromas, que soy de paja.»

- Plantarla y regarla con sangre [6 vida]: **nada**. La hundís entre los dos y la riegas con lo único húmedo que tienes. Un brote rojo asoma, los mira y se lanza hacia abajo, piso tras piso. Marca: `seed_planted` → `world_tree`.
- Venderla al jardinero: **+80 de oro**. El espantapájaros te da todo lo que tiene y planta la semilla sin sangre. No prenderá, y él la regará de todos modos.
- Seguir el camino: **nada**. La semilla deja de tirar. En tu bolsillo, muy despacio, se va quedando fría.

### 38. El árbol del último brote (`world_tree`)

Etapa 1: Oyes las hojas antes de verlo. El árbol ha atravesado techos, suelos, mazmorras enteras, y ha seguido bajando hasta volver a encontrarte. En sus ramas hay pájaros que nadie había visto aquí; entre sus raíces, un sombrero de paja y una regadera. Tiene una cara antigua en la corteza, y al verte cruje de alegría. Eres, a todos los efectos, su familia.

«Me dijeron que no buscara el sol. Lo he traído dentro.»

- Comer su fruto: **+25 de vida, +7 de vida máxima**. El fruto sabe a la primera vez que comiste con hambre. Notas cómo se te ensancha el pecho, anillo tras anillo.
- Recoger las semillas de oro: **+190 de oro**. Sacude una rama y llueven semillas de oro. «Estas no se plantan», te avisa, riéndose con toda la copa.
- Pedirle un brote: **reliquia `last_sprout`**. El árbol se queda pensativo y luego te tiende la yema más pequeña de todas. Crecerá contigo, dice, si le das motivos.
- Seguir el camino: **nada**. Apoyas la frente en la corteza. Ninguno de los dos sabe despedirse, así que no lo hacen.

### 39. El prestamista sonriente (`smiling_lender`)

Etapa 1: El prestamista tiene los dientes muy blancos y demasiados. Ha instalado su escritorio en un cruce por el que pasa todo el mundo tarde o temprano, y te recibe como a un viejo cliente. El oro ya está contado, en un montoncito, junto a un contrato de una sola línea: «Me acordaré». Al lado, una pluma que parece tener hambre.

«¿Intereses? ¡Pero si somos amigos! Pongamos… los que hay entre amigos.»

- Firmar el préstamo: **+110 de oro**. Firmas. La pluma bebe un poquito, casi nada. El prestamista sopla la tinta, dobla el papel y lo guarda en el bolsillo equivocado: el tuyo. Marca: `debt_signed` → `debt_collector`.
- Seguir el camino: **nada**. «Volverás», dice sin dejar de sonreír. Lo dice con tanto cariño que resulta peor.

### 40. La sombra que cobra (`debt_collector`)

Etapa 1: El papel se mueve en tu bolsillo. Sale solo, se desdobla en el aire, y de la firma crece un dedo, luego una mano, luego una sombra entera con sombrero que te tiende la palma abierta. Es educada. Ha esperado a que tuvieras algo que perder. A lo lejos, por los pasillos, se oyen otras palmas abriéndose ante otras personas.

«No es nada personal. De hecho, es exactamente lo contrario.»

- Pagar la deuda [95 oro]: **nada**. Cuentas las monedas en su palma. La sombra las sopesa, te extiende un recibo y, bajando la voz, te dice dónde guarda su jefe el libro. Marca: `debt_paid` → `ledger_burner`.
- Pagar con años de vida [5 vida máxima]: **nada**. Te descuenta años con un ábaco. El recibo está escrito en tu sangre, y esa, te confía la sombra, es de las que arden bien. Marca: `debt_paid` → `ledger_burner`.
- Seguir el camino: **nada**. Te das la vuelta y la mano se queda ahí, abierta. No tiene prisa: mañana debes lo mismo.

### 41. La hoguera de los contratos (`ledger_burner`)

Etapa 1: Encuentras el despacho del prestamista por el olor a tinta. Las paredes son contratos, del suelo al techo, miles, y algunos lloran bajito. En el centro, el libro mayor; junto a él, una chimenea encendida, porque hasta los demonios pasan frío. Y tú tienes un recibo, el primero que alguien consigue en mucho tiempo. Un recibo dice «pagado». Un recibo, en ese fuego, lo diría por todos.

«¿Qué llevas en la mano? No. No, no, no. Hablemos. Somos amigos.»

- Quemar tu recibo: **+4 de vida máxima, +4 de suerte**. Lo dejas caer y prende el libro entero. Miles de firmas suben por la chimenea convertidas en chispas, y a ti se te quita un peso que llevabas desde antes del contrato.
- Vender el recibo a su rival: **+240 de oro**. Hay otro prestamista dos pasillos más allá que pagaría una fortuna por ver sudar a este. La paga. Suda.
- Meter la mano y salvar una página [15 vida]: **reliquia `burnt_contract`**. De todos los contratos te quedas con uno a medio quemar: el tuyo. Sigue ardiendo, muy despacio, y todo lo que pierdas le dará de comer.
- Seguir el camino: **nada**. Dejas el recibo en el escritorio, por si alguien tiene más valor. El prestamista se lo come.

### 42. La máscara partida (`cracked_mask`)

Etapa 1: Media sonrisa de porcelana se aferra a la pared, a la altura de tu cara. La otra mitad está hecha añicos en el suelo, y los añicos se mueven un poco, buscándose. Al acercarte, la boca tiembla. No puede hablar con la mitad de los labios, pero se esfuerza tanto por ser entendida que sería cruel fingir que no la oyes: quiere irse contigo. Tiene una fiesta.

- Llevar la máscara [3 vida]: **nada**. Se te engancha a la palma con sus bordes afilados y ya no te suelta. Conoce a una costurera, consigue decir. Cose espejos. Marca: `mask_taken` → `mirror_tailor`.
- Romperla por completo: **+30 de oro**. Terminas lo que otro empezó. Entre los pedazos había oro de repujar. La sonrisa aguanta en su sitio hasta el último golpe.
- Seguir el camino: **nada**. Le deseas suerte. La media sonrisa hace lo que puede por devolverte una entera.

### 43. La costurera de los espejos (`mirror_tailor`)

Etapa 1: El taller está forrado de espejos y ninguno muestra lo mismo. En uno entras; en otro ya te vas; en otro la silla está vacía. La costurera trabaja colgada del techo, con seis agujas y dos manos para el té, remendando un reflejo que se le desgarró a un duque. Te quita la máscara con una delicadeza inesperada y chasquea la lengua: hay trabajo.

«¿Para el baile? Claro que es para el baile. Tú vas a ir, ¿no? Tú ya estás allí.»

- Pagar la reparación [30 oro]: **nada**. Cose las dos mitades con hilo de luna. La máscara mueve los labios, prueba una carcajada, y del reverso cae una tarjeta con tu nombre y una hora imposible. Marca: `mask_mended` → `faceless_ball`.
- Venderle los fragmentos: **+70 de oro**. Vende bien, porque los reflejos rotos escasean. La máscara no protesta; solo te mira con el ojo que le queda.
- Seguir el camino: **nada**. En siete espejos te marchas. En el octavo te quedas a tomar el té.

### 44. El baile sin rostros (`faceless_ball`)

Etapa 1: La orquesta no tiene músicos y los invitados no tienen cara. Tienen la tuya. Trescientas parejas giran con tu rostro bajo máscaras distintas: ahí vas en la infancia, ahí con canas, ahí con la expresión que pones cuando crees que nadie mira. La máscara que reparaste ríe con ganas por fin. Alguien hace una reverencia ante ti y te tiende una mano que conoces.

«¿Me concedes este baile? Me lo debes. Llevo años siguiéndote el paso.»

- Bailar con tu reflejo: **+3 de suerte, mejoras una carta que eliges**. Bailas contigo, y por una vez nadie guía. Al acabar la pieza sabes un paso que no sabías y te sientes, qué raro, en buena compañía.
- Vaciar el guardarropa: **+180 de oro**. El guardarropa está sin vigilar. Trescientos abrigos, trescientos bolsillos, y en todos llevas lo mismo: monedas sueltas y prisa.
- Quitarte la cara un momento [7 vida máxima]: **reliquia `faceless_mask`**. La dejas en una bandeja, como todos. Es un alivio inmenso. Cuando la recuperas pesa menos, y la máscara, agradecida, se viene contigo para siempre.
- Seguir el camino: **nada**. Sales al balcón, y del balcón al pasillo. La música tarda tres salas en acabarse.

### 45. La carta sellada (`sealed_letter`)

Etapa 1: El sobre está en el suelo, en medio del corredor, como si acabara de caerse de una bolsa. Es de buen papel. Lleva un sello de lacre intacto y una dirección escrita con mucha seguridad: una prisión, un número de celda, un nombre. Nunca has oído hablar de esa prisión, pero la tinta aún mancha los dedos. Pesa más de lo que pesa una carta.

- Prometer entregarla: **nada**. Te la guardas en el pecho, sin abrir. A cada piso que bajes, el lacre se pondrá un poco más tibio. Marca: `letter_kept` → `imprisoned_courier`.
- Abrirla y quedarte el adelanto: **+30 de oro**. Rompes el lacre. Dentro hay oro para el mensajero y tres palabras para otra persona. Las lees. Ojalá no las hubieras leído.
- Seguir el camino: **nada**. Das un rodeo para no pisarla. Alguien la recogerá, piensas. Es lo que pensaron todos.

### 46. El mensajero encadenado (`imprisoned_courier`)

Etapa 1: La prisión existe. El destinatario también, aunque apenas: es un mensajero, encerrado por negarse a decir para quién era el último sobre. Ha contado los días en la pared hasta que se le acabó la pared. El carcelero, un hombre práctico, te explica que la puerta se abre con llave o con dinero, y que él ha perdido la llave a propósito.

«¿Correo? Hace once años que no hay correo. Déjame ver el sello. Déjame verlo.»

- Pagar su libertad y entregar la carta [25 oro]: **nada**. Pagas, y la puerta se abre con un quejido de años. El mensajero lee la carta de pie, dos veces, y te entrega la respuesta que llevaba escrita desde el primer día. Marca: `courier_freed` → `tower_reply`.
- Vender la carta al carcelero: **+90 de oro**. El carcelero compra la carta por curiosidad y por maldad. Oyes cómo la lee en voz alta, frente a la celda, mientras subes la escalera.
- Seguir el camino: **nada**. El mensajero no te guarda rencor. Se limita a pedirte que le digas qué tiempo hace.

### 47. La respuesta de la torre (`tower_reply`)

Etapa 1: Al pie de la torre, el sello del mensajero se calienta y, muy arriba, se abre una ventana. Han pasado tantos años que ella ha dejado de peinarse para esperar; baja las escaleras descalza, de tres en tres, y se detiene a un paso de ti sin atreverse a mirar el sobre. Fuera hay luna llena. Dentro, por lo visto, no la ha habido en mucho tiempo.

«¿Está vivo? No me digas lo que pone. Dime solo si la letra tiembla.»

- Entregar la respuesta: **+130 de oro, eliges 1 de 3 cartas de 3★ o más**. Lee, ríe, llora y te llena las manos con lo primero que encuentra: su bolsa y el cuaderno de esgrima de su familia. Elige una lección.
- Pedir auxilio en lugar de oro: **+35 de vida, +2 de suerte**. Te hace sentar, te cura ella misma y te habla de él hasta que amanece. Hay suertes que se contagian.
- Pedirle la vista desde su ventana: **reliquia `tower_window`**. «¿Eso? Me he pasado media vida ahí.» Descuelga la ventana de su marco, la pliega como un pañuelo y te la regala. Ella ya no la necesita.
- Seguir el camino: **nada**. Dejas el sobre en el último escalón y te vas antes de que lo abra. Hay cosas sin testigos.

### 48. El juramento rojo (`red_vow`)

Etapa 1: La puerta está viva. Tiene encías donde debería tener marco y una lengua larga, extendida hasta el suelo como una alfombra de bienvenida. A los lados se amontonan ofrendas: monedas, dientes, un ramo de novia. No amenaza ni promete tesoros. Solo quiere que alguien se acuerde de ella, y ha descubierto que la gente se acuerda mucho mejor de lo que le duele.

«Pon la mano. Solo un momento. Yo no olvido a nadie.»

- Sellar el juramento con sangre [7 vida]: **nada**. Apoyas la palma en la lengua y aprietas. La puerta saborea tu pulso, lo repite dos veces en voz baja, y desde ese instante lo sabe de memoria. Marca: `blood_sworn` → `scar_broker`.
- Recoger las ofrendas abandonadas: **+30 de oro**. Recoges lo que otros dejaron. La puerta te deja hacer, dolida, y procura no mirarte.
- Seguir el camino: **nada**. «Bueno», dice la puerta. Es la palabra más triste que has oído decir a una pared.

### 49. El tratante de cicatrices (`scar_broker`)

Etapa 1: El tratante te toma la mano sin pedir permiso y la gira hacia la luz. Silba. Colecciona cicatrices: las compra, las restaura, las vende a gente que nunca ha hecho nada y quiere parecer que sí. Pero esta no la compraría. Esta, dice, no es una cicatriz, es una cerradura del revés. Y él, casualmente, fue cerrajero antes de ser esto.

«¿Sabes lo que late detrás de una puerta que te recuerda? Yo tampoco. Quiero saberlo.»

- Convertir la cicatriz en llave [4 vida máxima]: **nada**. Trabaja durante horas en tu palma. Cuando termina, una llave de carne late en tu mano y tira, impaciente, hacia un corazón que no es el tuyo. Marca: `heart_key` → `heart_gate`.
- Borrar la marca: **+18 de vida**. Te la borra con un ungüento. La mano deja de dolerte y, muy lejos, una puerta olvida un nombre por primera vez.
- Seguir el camino: **nada**. Cierras el puño. «Avísame si se infecta», dice el tratante. «O si habla.»

### 50. La puerta del corazón (`heart_gate`)

Etapa 1: Bajo todas las puertas hay una puerta. No tiene madera ni piedra: es el corazón de la primera, la que te probó el pulso, y late tan despacio que entre un golpe y el siguiente da tiempo a arrepentirse. La llave se te escapa de la mano y encuentra sola la cerradura. Alguien sacrificó algo aquí para que el resto del mundo tuviera dónde entrar y de dónde salir. Lleva mucho tiempo solo.

«Has venido. Todos dicen que volverán. Has venido.»

- Recuperar lo sacrificado: **+30 de vida, +10 de vida máxima**. La puerta se abre y te devuelve lo que le diste, y lo que le dieron los que no volvieron. No sabía qué hacer con tanto.
- Cambiar el corazón por poder: **+120 de oro, +5 de suerte, mejoras una carta que eliges**. Le pides fuerza y te la da toda, sin guardarse nada. Al salir, el latido suena un poco más hueco.
- Quedarte la llave [20 vida]: **reliquia `heart_key`**. «Entonces vuelve», dice. La llave se te clava en el pecho y gira. Cuando estés a punto de caer, la puerta empujará contigo.
- Seguir el camino: **nada**. Le das las gracias. La puerta se queda entornada, por si acaso, por si te arrepientes.

### 51. La bibliotecaria de bolsillo (`pocket_librarian`)

Etapa 1: La biblioteca cabe en una bota. La bibliotecaria, que mide lo que un pulgar, ha puesto estantes hasta la puntera, una escalera de cerillas y un cartel de «Silencio» que se toma muy a pecho. Presta libros enteros, pero cobra en olvidos: por cada página que entra en tu cabeza, otra tiene que salir. Es una cuestión de espacio, explica, señalando la bota.

«¡Chis! Y límpiese los pies. Está usted pisando el suelo.»

- Comprar un relato de combate [35 oro]: **eliges 1 de 3 cartas de 2★ o más**. Te alcanza tres volúmenes del tamaño de una uña y una lupa. Puedes llevarte uno. Los otros dos se ofenden.
- Donar una carta: **+30 de oro, pierdes una carta que eliges**. Donas una carta que ya no querías recordar. Ella la cataloga, le pone un lomo precioso y te paga con monedas que para ella son bandejas.
- Seguir el camino: **nada**. Te vas de puntillas. Desde dentro de la bota alguien susurra que eso no era de puntillas.

### 52. La sopa de los ecos (`soup_of_echoes`)

Etapa 1: La posada está vacía, pero la olla sigue al fuego y hay un cuenco servido. Al acercar el oído se oyen las voces de los que comieron aquí, una sobre otra, y todas dicen lo mismo, las últimas palabras que pronunció cada uno: «Otro poco». No hay sangre, ni pelea, ni restos. Solo cucharas, muchas, muy gastadas, y un libro de visitas lleno de elogios.

- Comprar una ración [18 oro]: **+16 de vida**. Comes. Es exactamente la sopa que necesitabas. Te levantas antes de pedir más, y te cuesta un esfuerzo que no sabrías explicar.
- Probar la cuchara abandonada: **+7 de vida**. Lames la cuchara de otro. Alcanza para quitar el frío y para oír, muy bajito, a quien la usó por última vez.
- Seguir el camino: **nada**. Tapas la olla. Las voces siguen debajo, amables, invitándote a sentarte.

### 53. La cartógrafa de sanguijuelas (`leech_cartographer`)

Etapa 1: La cartógrafa no dibuja: suelta sus sanguijuelas sobre el pergamino húmedo y ellas, arrastrándose, trazan los caminos. Son infalibles, porque buscan sangre, y todos los caminos de aquí acaban en ella. El mapa de este piso está casi listo, pero se han detenido en el borde, hinchadas de sueño. Para la última línea hace falta algo fresco. Ella te mira el brazo con interés puramente profesional.

«No escogen a cualquiera. Mira qué contentas se han puesto.»

- Alimentar a sus dibujantes [8 vida]: **+3 de suerte**. Te pican, te beben, y dibujan. Entre los trazos aprendes a leer lo que está por salir mal, que resulta que siempre deja un rastro.
- Comprar el margen del mapa [20 oro]: **+70 de oro**. Compras solo el margen, donde ellas garabatean cuando se aburren. Una equis pequeñita marca un escondrijo a diez pasos de aquí.
- Seguir el camino: **nada**. Recoges el brazo. Las sanguijuelas suspiran, si es que eso era un suspiro.

### 54. El malabarista de las monedas (`coin_juggler`)

Etapa 1: Hace malabares con cien monedas y ninguna ha tocado el suelo desde hace, según él, nueve años. Duerme así. Come así. Le pesan los brazos y le brillan los ojos, y a cada persona que pasa le ofrece lo mismo: atrapar la dorada, la que va más rápido, y quedarse con el premio. Lo que quiere, sospechas, es que alguien por fin lo haga y lo deje sentarse.

«¡La dorada! ¡Solo la dorada! Sin prisa. Tengo toda la vida.»

- Apostar por atrapar la moneda dorada [25 oro] (55% éxito): **+130 de oro**. Cierras los dedos y ahí está, vibrando. El malabarista ríe, las demás monedas llueven sobre ti y él se deja caer sentado, feliz. Si falla, **nada**. Cierras los dedos sobre aire. «Casi», dice él, y no sabes cuál de los dos está más decepcionado.
- Ayudar a recoger el sombrero: **+20 de oro**. Sostienes el sombrero mientras la gente que no hay aplaude. Te paga la mitad de la recaudación, que alguien habrá puesto.
- Seguir el camino: **nada**. Ciento una monedas, cuentas al irte. Juraría que ha añadido una con la mirada.

### 55. La lavandera de recuerdos (`memory_laundress`)

Etapa 1: En su palangana cabe un río entero. La lavandera frota nombres, promesas y tardes de domingo, los escurre con brazos de marinera y los tiende en una cuerda que se pierde en la niebla. Algunos salen como nuevos; otros, de tanto lavarlos, ya no se sabe qué eran. Entre la espuma asoman tus cartas. Ella levanta una ceja, y luego otra carta, preguntando.

«Esto no es una mancha, corazón. Esto es que nunca te gustó.»

- Lavar una carta [32 oro]: **+6 de vida, pierdes una carta que eliges**. Le señalas cuál. Tres golpes contra la piedra y se va entera por el desagüe, sin dejar ni cerco. Te seca las manos con su delantal.
- Enjuagarte las manos [8 oro]: **+10 de vida**. El agua está caliente y huele a jabón de casa. Se lleva lo de hoy, que ya era bastante.
- Seguir el camino: **nada**. Pasas por debajo de la ropa tendida. Un recuerdo ajeno te gotea en el hombro: unas vacaciones, creo.

### 56. El santuario de los clavos (`nail_shrine`)

Etapa 1: La madera del santuario ha desaparecido bajo los clavos. Miles, de todos los tamaños, cada uno con una plegaria: que vuelva, que no se entere, que llueva, que no llueva. Los más viejos están oxidados y siguen sosteniendo. Queda un hueco del tamaño de un pulgar y, en una caja, un martillo atado con cuerda y un último clavo, torcido, que nadie ha querido.

- Clavar tu plegaria [3 vida]: **+2 de vida máxima**. Lo enderezas a golpes y te das en el dedo, claro. Pides algo que no dirás a nadie. El clavo entra hasta el fondo y se queda.
- Ordenar las ofrendas caídas: **+25 de oro**. Recoges las limosnas que cayeron, las ordenas y te quedas con las que nadie reclamaría. El santuario cruje, comprensivo.
- Seguir el camino: **nada**. Tocas el hueco con el dedo y lo dejas libre para alguien que lo necesite más.

### 57. El dentista de los colmillos (`crooked_dentist`)

Etapa 1: El sillón tiene correas. El dentista, que tiene una sonrisa preciosa y completamente ajena, te asegura que casi nadie las usa. Implanta suerte: una muela de tahúr, un colmillo de gato negro, el diente de leche de una séptima hija. Solo hay que hacer sitio. En la bandeja, cada instrumento lleva grabado un precio, y en el más grande pone «con cariño».

«Abre. Más. Más. Ahora piensa en un número y no me lo digas.»

- Permitir una extracción imposible [3 vida máxima]: **+4 de suerte**. Tira de algo que no era un diente. Al cerrar la boca notas un sabor metálico y la certeza de que hoy, por una vez, el dado caerá de tu lado.
- Comprar una venda limpia [17 oro]: **+14 de vida**. «Solo una venda», dices. «Cobarde», contesta con ternura, y te la pone de maravilla.
- Seguir el camino: **nada**. Te vas con todos tus dientes. Los cuentas dos veces en el pasillo.

### 58. El mercado de los estorninos (`starling_market`)

Etapa 1: Un abrigo enorme cuelga del aire en mitad de la calle, y del abrigo salen voces. Mil estorninos negocian desde sus bolsillos: compran al alba, venden al ocaso, quiebran, se arruinan, se casan entre ellos. Es, por lo visto, el mercado más antiguo del mundo. El de la solapa, que lleva monóculo, te informa de que la entrada se paga antes de abrir los botones.

«¡Cierra a tres! ¡Abre a cinco! ¡Compro migas, compro migas, COMPRO!»

- Pagar y entrar en el abrigo [15 oro]: **nada**. Pagas, se abren los botones y entras por el pecho. Por dentro las mangas son dos avenidas llenas de plumas y pregones. Abre otra decisión en esta sala.
- Seguir el camino: **nada**. El abrigo se abotona, ofendidísimo. Oyes desplomarse la bolsa.

Etapa 2: El griterío es ensordecedor. A la izquierda, un cartel de cruz verde; a la derecha, un pregonero que afirma vender la única técnica jamás usada dos veces. Se te posa un estornino en cada hombro y tiran de ti en direcciones contrarias. Solo tienes pase para un puesto, y se te está acabando el tiempo, el hombro y la paciencia.

«¡Un puesto! ¡Uno! ¡Lo pone en el forro!»

- Visitar al vendedor de remedios: **nada**. Sigues la manga izquierda hasta el puño. Una boticaria de plumas blancas abre un maletín del que sale olor a eucalipto. Abre otra decisión en esta sala.
- Comprar una técnica al pregonero [35 oro]: **mejoras una carta que eliges**. El pregonero te la grita al oído, entera, en cuatro segundos. Para tu sorpresa, la has entendido.
- Seguir el camino: **nada**. Sales por el bolsillo de atrás, con plumas en el pelo y las orejas zumbando.

Etapa 3: La boticaria es la única que no grita. Te examina con un ojo, luego con el otro, y dispone sobre el mostrador dos frascos: un ungüento hecho con las plumas del último vuelo de cada uno de sus hermanos, y una semilla negra que solo germina en caliente. Acepta monedas, dice, o una muestra. Las monedas las guarda; la muestra, la planta.

«Yo vendo calma. Aquí nadie la compra.»

- Comprar ungüento de plumas [26 oro]: **+28 de vida**. Huele a altura. Te lo extiende por los hombros con el ala y por un momento no pesas nada.
- Cambiar sangre por una semilla [8 vida]: **+4 de vida máxima**. Te tragas la semilla con unas gotas propias. Notas cómo busca sitio, lo encuentra y se instala.
- Seguir el camino: **nada**. Le dejas una miga de pan en el mostrador. Es, con diferencia, su mejor cliente.

### 59. Los tres vasos de barro (`three_cups`)

Etapa 1: Una mano sin dueño baraja tres vasos de barro sobre una mesa plegable. Lo hace muy bien y muy despacio, para que creas que puedes seguirla. Bajo uno hay oro. Bajo otro, un diente. El tercero está vacío y, por alguna razón, es el único que ella protege con el cuerpo. Alrededor hay marcas de sillas arrastradas con prisa.

- Sentarse a la mesa [5 oro]: **nada**. Te sientas. La mano se cruje los nudillos uno a uno, encantada, y empieza otra vez desde el principio. Abre otra decisión en esta sala.
- Comprar el vaso vacío [10 oro]: **+1 de suerte**. La mano duda, pero un trato es un trato. Dentro del vaso vacío está lo que lleva escondiendo toda la noche: un trébol seco.
- Seguir el camino: **nada**. La mano te dice adiós, y luego hace otro gesto que prefieres no interpretar.

Etapa 2: Los vasos se detienen. Casi apostarías la vida a que es el del centro; apostarías la vida entera a que ella quiere que lo creas. Da golpecitos en la mesa con el índice, sin prisa, disfrutando. También, si pones un poco más, está dispuesta a enseñarte dónde estaba mirando todo el mundo mientras ocurría lo importante.

- Apostar por el vaso del centro [15 oro] (35% éxito): **+145 de oro**. Levantas el vaso y el oro se derrama por toda la mesa. La mano se queda rígida y después, deportiva, te aplaude contra el tablero. Si falla, **−5 de vida**. El vaso te muerde. La mano se señala a sí misma, niega con el dedo y te enseña el diente, muy orgullosa.
- Comprar una lección sobre sus trucos [25 oro]: **+2 de suerte**. Te lo enseña a cámara lenta. No era la mano, ni los vasos: eras tú, siempre, mirando donde te apetecía mirar.
- Seguir el camino: **nada**. Te levantas a tiempo. La mano recoge la mesa, se la pone al hombro, y se va andando sobre dos dedos.

### 60. La mendiga que olvidó pedir (`nameless_beggar`)

Etapa 1: La mendiga sostiene el cuenco al revés. No es torpeza: ha olvidado cómo era. Hace tanto que nadie le da nada que el gesto ha perdido el sentido y solo le queda la postura. La gente cree que duerme. Cuando te detienes delante de ella levanta la cabeza, busca en tu cara alguna pista de lo que se hace ahora, y espera, por educación, a que empieces tú.

«Perdona. Había una palabra para esto. Empezaba por… empezaba.»

- Dejar monedas en sus manos [22 oro]: **+2 de suerte**. Le das la vuelta al cuenco y luego le pones las monedas. «¡Gracias!», exclama de pronto. Era esa. La repite hasta que te pierde de vista, y cada una te trae un poco de suerte.
- Sentarte a su lado: **+6 de vida**. Te sientas en el suelo. No hablan de nada, y se les da muy bien.
- Seguir el camino: **nada**. Le sonríes al pasar. Ella anota mentalmente: así también se empieza.

### 61. Los niños de tiza (`chalk_children`)

Etapa 1: Los niños de tiza saltan de losa en losa, planos y contentos, persiguiendo un sol también de tiza. Alguien los dibujó hace mucho y tuvo que irse antes de acabar: al último le falta un brazo, y por eso siempre le toca quedarse. Los demás paran el juego cuando te ven y se empujan unos a otros, a ver quién te lo pide. En el suelo hay un trocito de tiza blanca.

- Completar el dibujo: **+1 de suerte**. Le dibujas el brazo, y ya que estás, una cometa. El griterío no se oye, pero se ve. El sol de tiza te guiña un ojo.
- Buscar su tesoro bajo la baldosa [3 vida]: **+40 de oro**. Te prometen que hay un tesoro bajo su losa. Lo hay: canicas, un botón y las monedas de quien los dibujó. Te rompes dos uñas.
- Seguir el camino: **nada**. Cruzas la calle a la pata coja, por respeto a las casillas.

### 62. La cesta del techo (`rope_basket`)

Etapa 1: De la oscuridad del techo baja una cesta colgada de una cuerda viejísima. Dentro hay una nota: «Por favor, algo de comer. Lo que sea. Llevo un rato». La fecha es de hace cuarenta años, pero la cuerda acaba de moverse. Arriba no se ve nada, ni luz ni agujero. Solo, muy lejos, alguien que carraspea con vergüenza, como quien no quiere molestar.

- Dejar monedas para quien espera arriba [15 oro]: **+18 de vida**. Pones monedas y tu pan. La cesta sube a trompicones, hay un silencio, un crujido de corteza y un «¡oh!». Baja enseguida, llena de vendas limpias.
- Tirar de la cuerda con fuerza (70% éxito): **+55 de oro**. Tiras con todas tus fuerzas y cae una bolsa de oro. También cae un zapato. No subes a comprobarlo. Si falla, **−4 de vida**. Tiras, la cuerda se parte y la cesta te da en la cabeza. Desde arriba llega un «perdón» sincero.
- Seguir el camino: **nada**. Escribes «ánimo» en el reverso de la nota. La cesta se queda bajada un rato, leyendo.

### 63. Las botas junto al charco (`wet_boots`)

Etapa 1: Un par de botas cruza el charco sin nadie dentro. Llegan a la orilla, se sacuden, y se colocan muy juntas contra la pared, con los calcetines doblados encima. De ahí en adelante las huellas siguen, pero descalzas, y se internan en una grieta por la que no cabría una persona. Los calcetines están llenos de monedas. Quien fuera, pensaba volver con los pies secos.

- Vaciar los calcetines: **+25 de oro**. Vacías los calcetines y los doblas otra vez, peor. Las botas dan un paso hacia ti, se lo piensan, y vuelven a la pared.
- Seguir las huellas descalzas [3 vida]: **+13 de vida**. Te descalzas y sigues las huellas por la grieta, raspándote los codos. Hay un refugio diminuto con comida, una manta y nadie.
- Seguir el camino: **nada**. Les das la vuelta para que escurran. Alguien las encontrará mejor de como las dejó.

### 64. La viuda de las velas (`candle_widow`)

Etapa 1: Enciende una vela por cada aventurero que no regresa, y la capilla tiene tanta luz que hace calor. Lleva la cuenta en un cuaderno, con una letra que ya tiembla. No es adivina, insiste, solo previsora. Por eso hay una hilera de velas todavía apagadas, con sus nombres escritos en la cera, preparadas para no andar luego con prisas. La cuarta por la izquierda es la tuya.

«No te asustes, tesoro. También preparé la de tu abuelo y vivió noventa años.»

- Comprar tu vela antes de tiempo [28 oro]: **+3 de vida máxima**. Te la vende a regañadientes y te hace prometer que la gastarás hasta el final. Guardas en la mochila algo que ya no arderá por ti.
- Ayudar a encender las demás: **+5 de vida, +1 de suerte**. Las encienden entre los dos, una a una, diciendo los nombres. No conocías a nadie. Al terminar los echas de menos a todos.
- Seguir el camino: **nada**. Soplas al pasar, sin querer. Ella vuelve a encenderla sin decir nada y tacha algo en el cuaderno.

### 65. El peaje de madera (`wooden_toll`)

Etapa 1: Una barrera pintada a rayas cierra el paso a una pared. No hay puerta ni camino: solo pared. El recaudador, con uniforme impecable y casco grande, te da el alto, te explica las tarifas y, a medida que habla, va mirando de reojo la pared con una duda creciente. Le asignaron este puesto hace seis años. Hubo una puerta, cree recordar. O iba a haberla.

«Son… ocho. Por pasar. A… Mire, son ocho.»

- Pagar el peaje simbólico [8 oro]: **+40 de oro**. Pagas, él levanta la barrera, y los dos miran la pared. Entonces se echa a reír hasta las lágrimas y te devuelve el triple: eres la primera persona que cumple el trámite.
- Desmontar la barrera para él: **+9 de vida**. Desmontan la barrera entre los dos y hacen fuego con ella. El almuerzo era para uno, pero da de sobra.
- Seguir el camino: **nada**. «Que tenga buen viaje», dice. Lo dice muy bien, con mucho oficio.

### 66. El correo de los caracoles (`snail_post`)

Etapa 1: El caracol reparte el correo urgente desde hace doscientos años. Lleva una gorra, una saca y retraso. Sobre su concha se amontonan cartas de amor de gente que ya se casó con otra, avisos de tormentas que ya pasaron, una invitación para ayer. No ha perdido ni una sola, y ese es su orgullo. Ahora mira la cuesta que le queda, te mira a ti, y baja un poquito las antenas.

«Ni el fuego ni la… no, espere. Ni la nieve ni la lluvia ni… Deme un minuto. O dos días.»

- Ordenar las cartas extraviadas [18 oro]: **eliges 1 de 3 cartas de 2★ o más**. Clasificas cartas hasta tener la lengua seca de sellos. En agradecimiento te da a elegir entre tres sobres cuyo destinatario, comprueba, se mudó sin dejar señas.
- Comprar el sello más antiguo [55 oro]: **reliquia `snail_stamp`**. Un sello de cuando la primera carta: vale lo que quieras creer. Quien lo lleva no llega nunca pronto, pero llega siempre.
- Seguir el camino: **nada**. Te da los buenos días. Cuando vuelves la vista, bastante después, está terminando la palabra.

### 67. La tómbola oxidada (`rust_lottery`)

Etapa 1: El bombo gira con un quejido y la taquillera, que es toda engranajes y pintalabios, canta el número otra vez: el mismo de ayer. Solo contiene números que ya salieron. Lejos de verlo como un defecto, sostiene que eso demuestra que son números ganadores. La sala de espera está llena de gente con boleto que se ha ido quedando muy, muy quieta.

«¡El que no juega no pierde! ¡Digo, no gana! ¡Uno de los dos!»

- Comprar un boleto [18 oro] (40% éxito): **+120 de oro**. ¡Tu número! La taquillera se queda sin guion: le tiemblan los muelles, busca la llave de la caja, no la encuentra, y te da la caja. Si falla, **nada**. Cantan otro número. Miras tu boleto. Es el que salió la semana pasada, te consuela.
- Cambiar sangre por un boleto premiado [7 vida]: **+65 de oro**. «Este está premiado seguro», susurra, y te pincha el dedo con la grapadora. Lo está.
- Seguir el camino: **nada**. El bombo sigue girando. Desde fuera se oye cantar tu fecha de nacimiento.

### 68. El juicio de los champiñones (`mushroom_trial`)

Etapa 1: Doce champiñones te rodean antes de que puedas pedir disculpas. Has pisado al embajador. Está bien, dicen, está bien, solo un poco plano, pero hay formas y hay protocolos, y el tribunal ya se ha constituido. Hay peluca. Hay mazo. Hay un dibujante haciendo tu retrato con muy mala intención. El fiscal, un hongo altísimo, se aclara las láminas.

«¿Cómo se declara la bota? Usted no, la bota.»

- Declararte inocente: **nada**. Un murmullo recorre la sala. «Inocente», repite el juez, saboreando la palabra. Se abre la vista. Abre otra decisión en esta sala.
- Pagar una compensación [15 oro]: **+16 de vida**. Pagas la multa y el embajador, algo aplanado, te da un abrazo esponjoso. Las esporas te cierran las heridas.
- Seguir el camino: **nada**. Huyes de la justicia dando saltitos para no reincidir.

Etapa 2: El fiscal lleva veinte minutos hablando y ha hecho llorar a dos setas. Ahora pide una prueba de buena voluntad, algo que conste en acta. El juez sugiere sangre, por tradición; el jurado, que es joven, preferiría una demostración de esgrima. El embajador, desde su camilla, levanta un pedúnculo tembloroso y propone una tercera cosa que hace callar a toda la sala.

«Que ocupe mi cargo. Yo me jubilo.»

- Ofrecer sangre al micelio [6 vida]: **+3 de suerte**. Unas gotas sobre el musgo y el jurado se ablanda. Literalmente. Quedas en libertad y, de paso, con buenos contactos en el subsuelo.
- Recitar tu técnica de memoria [25 oro]: **mejoras una carta que eliges**. Haces tu mejor número. El jurado levanta doce tarjetas y te corrige un detalle del juego de pies con una autoridad asombrosa.
- Aceptar el cargo de embajador [5 vida máxima]: **reliquia `mushroom_robe`**. Te ponen la toga entre vítores. Pica un poco, crece un poco, y a partir de ahora, donde caiga un enemigo, brotarán los tuyos.
- Seguir el camino: **nada**. Apelas. El recurso se resolverá en otoño.

### 69. El dominó de los huesos (`bone_dominoes`)

Etapa 1: Dos esqueletos esperan a un tercero. La partida empezó cuando todavía tenían párpados, y quien iba ganando se levantó un momento, dijo «no toquen nada» y no volvió. No han tocado nada. Las fichas están hechas de los que perdieron en rondas anteriores, y al agitarlas se quejan un poco. Uno de los dos empuja la silla vacía hacia ti con el pie, disimulando.

«No, si no estamos esperando. Estábamos aquí.»

- Jugar una ronda [12 oro] (70% éxito): **+60 de oro**. Colocas la última ficha con un golpe magnífico. Los dos se llevan las manos a la calavera. ¡Siglos, llevaban siglos con la pieza buena enfrente! Si falla, **nada**. Pierdes, y con estilo. Te estrechan la mano hasta desmontarse. «Buena partida», dicen, y vuelven a mirar la silla.
- Reparar la mesa coja: **+25 de oro**. Le metes una falange bajo la pata a la mesa y deja de cojear. Se miran. Habían probado todo menos eso.
- Seguir el camino: **nada**. Prometes volver. «Eso dijo él», contestan a la vez, sin rencor.

### 70. La boticaria ahogada (`drowned_apothecary`)

Etapa 1: La boticaria atiende dentro de una campana de buzo llena de agua negra, con el pelo flotando y las gafas puestas. Se ahogó un martes, explica, y el miércoles tenía el turno de mañana. Los frascos están ordenados por el tipo de asfixia que curan. Hay que hablarle por un tubo. Contesta con burbujas, y las burbujas, al reventar, sueltan las palabras.

«Blub. ¿Con receta? Blub. Es broma. Blub. ¿O no?»

- Comprar una ampolla de aire [28 oro]: **+26 de vida**. Una ampolla de aire del bueno, de antes de la inundación. La abres y tus pulmones se acuerdan de que son dos.
- Donar una muestra para sus estudios [8 vida]: **+70 de oro**. Estudia la sangre de los que aún la usan. Llena tres tubos, los etiqueta, y te paga con lo que cayó al fondo durante años.
- Seguir el camino: **nada**. Golpeas el cristal para despedirte. Ella cuelga el cartel de «Vuelvo enseguida» y no se va a ninguna parte.

### 71. El archivo de las polillas (`moth_archive`)

Etapa 1: El archivo guarda las palabras más peligrosas que se han escrito, y la dirección, muy sensata, contrató polillas. Llevan generaciones comiéndose maldiciones, contratos, cartas de ruptura. Están enormes. En las estanterías ya casi no queda más que encuadernación, pero en el borde de una página, a medio masticar, sobrevive una técnica entera. La polilla que la tenía en turno levanta la vista, con migas de tinta.

- Comprar la página intacta [34 oro]: **mejoras una carta que eliges**. Le compras el bocado. La polilla, resignada, te lo cede y se va a cenar un tratado.
- Dejar que devoren una carta [4 vida]: **+8 de vida, pierdes una carta que eliges**. Abres tu mazo y ellas eligen a pequeños aleteos, haciéndote cosquillas y alguna herida. Lo que se comen deja de pesarte.
- Seguir el camino: **nada**. Apagas la vela al salir. Mil alas se posan a la vez y suena como un libro al cerrarse.

### 72. El confesionario de hierro (`ferric_confessional`)

Etapa 1: El sacerdote es una armadura vacía sentada en un confesionario de hierro. Alguien le enseñó la fórmula y él la cumple, chirriando, sin entender del todo qué es un pecado. Lo que sí entiende es el peso: sabe exactamente cuánto cargas porque él lleva siglos cargando consigo mismo. Al otro lado de la rejilla, dos agujeros oscuros se inclinan hacia ti.

«Suéltalo. No importa qué. Yo tampoco sé qué hacer con ello.»

- Confesar una parte de tu vida [4 vida máxima]: **+4 de suerte**. Le entregas algo que ibas a necesitar más adelante. La armadura lo guarda dentro del pecho, donde hay tanto sitio, y te absuelve con un crujido.
- Dejar una limosna [20 oro]: **+20 de vida**. Dejas unas monedas por el aceite. Te da la bendición corta, que resulta ser la buena.
- Seguir el camino: **nada**. Te levantas sin decir nada. «También cuenta», dice la armadura.

### 73. La boda de los difuntos (`corpse_wedding`)

Etapa 1: Las campanas tocan a boda, pero las toca un esqueleto. Los novios murieron la víspera, cada uno en su casa, y han tardado ciento seis años en volver a encontrarse. Está todo listo: el arroz, las flores, dos familias que ya no se acuerdan de por qué no se hablaban. Solo falta un testigo vivo, porque los muertos, legalmente, no pueden dar fe. Toda la iglesia se gira hacia ti.

«¡Está tibio! ¡Madre, hay alguien tibio!»

- Aceptar la invitación: **nada**. Dices que sí, que claro. Un suspiro de alivio levanta el polvo de los bancos, y una tía te coloca una flor seca en la solapa. Abre otra decisión en esta sala.
- Seguir el camino: **nada**. «Quizá en otra vida», dices, y se ríen todos, muchísimo, con una educación exquisita.

Etapa 2: Los declaran marido y mujer, y ellos, que tenían preparado un discurso, se quedan mirándose. Es el momento de los regalos. La mesa está llena de cosas prácticas: una pala doble, dos lápidas a juego. La novia no te quita el ojo de encima y, cuando el novio se distrae con el vino, te pregunta en voz baja si cuidarías una cosa por ella.

«A mí ya no me hace falta. He vuelto a verlo.»

- Ofrecer un regalo de monedas [35 oro]: **+28 de vida, +2 de suerte**. Dejas las monedas en la bandeja y brindan a tu salud, que buena falta hace. Funciona.
- Entregar una carta: **+90 de oro, pierdes una carta que eliges**. Les regalas una carta tuya para el álbum. La familia del novio, que es la rica, insiste en compensarte.
- Aceptar el velo de la novia [14 vida]: **reliquia `bridal_veil`**. Se lo quita, te lo pone, y por un instante ves lo que ella vio durante ciento seis años de espera. Quien cae a tus pies ya no cae en balde.
- Seguir el camino: **nada**. Te escabulles durante el vals. El arroz que llevas en el pelo no es arroz.

### 74. Las urnas con etiquetas (`broken_urns`)

Etapa 1: Cuatro urnas y tres etiquetas: «Ceniza», «Monedas», «No abrir». Alguien las cambió de sitio, alguien volvió a cambiarlas para corregirlo, y en el suelo hay una cuarta etiqueta con una sola palabra: «Perdón». La que más pesa lleva escrito «Ceniza». La que dice «No abrir» tiene la tapa sujeta con cuerda y, de vez en cuando, estornuda.

- Abrir la urna que pesa más (60% éxito): **+75 de oro**. Pesaba porque era oro. En el fondo hay además una nota dirigida a los sobrinos que preferirías no haber leído. Si falla, **−7 de vida**. La tapa salta y una nube de ceniza cortante, muy antigua y muy enfadada, se te echa encima antes de volver a dormirse.
- Leer las inscripciones sin tocar nada: **+1 de suerte**. Lees las cuatro sin tocarlas. De tanto buscar la mentira aprendes cómo huele.
- Seguir el camino: **nada**. «Salud», dices al pasar. Hay un silencio halagado.

### 75. La pesadora de cráneos (`skull_weigher`)

Etapa 1: Pesa cráneos por encargo. El de un héroe, el de un sabio, el de un cobarde: todos pesan lo mismo, y con ese descubrimiento arruinó su propia carrera. Ahora pesa pensamientos, que sí varían. En el platillo descansa una calavera de oro macizo y en el otro un papelito doblado, y es el papelito el que está abajo. La tasadora te calcula a ojo y arruga la nariz.

«Llevas algo ahí dentro que pesa por seis. ¿No te cansa el cuello?»

- Vender un pensamiento doloroso [5 vida]: **+40 de oro, pierdes una carta que eliges**. Te lo saca por la sien con unas pinzas. Duele como duele lo que estaba enconado. Se queda con la carta, con el peso, y te paga la diferencia.
- Comprar su pequeño contrapeso [40 oro]: **+4 de vida máxima**. Compras el contrapeso que usa para equilibrarlo todo. Lo llevas en el bolsillo y caminas distinto: plantas los pies.
- Seguir el camino: **nada**. La balanza oscila cuando pasas y tarda bastante en decidirse.

### 76. La campana sumergida (`submerged_bell`)

Etapa 1: La campana está hundida hasta el yugo y suena antes de que la cuerda se mueva. Un golpe; luego, el tirón. Un golpe; luego, el tirón. Alguien que lo oyera el tiempo suficiente acabaría por moverse también así, un instante por delante de sí mismo. En la orilla queda un cepillo de limosnas a medio llenar y la ropa bien doblada de un monje.

- Escuchar bajo el agua [8 vida]: **mejoras una carta que eliges**. Te hundes hasta los ojos y escuchas. Al principio es agua. Después es un compás. Cuando sales, medio sin aire, tu mano llega a los sitios antes que tú.
- Recoger el cepillo de limosnas: **+35 de oro**. Vacías el cepillo. La campana suena una vez, y solo entonces se te escapa la moneda que la hace sonar.
- Seguir el camino: **nada**. Te vas al ritmo de unos pasos que aún no has dado.

### 77. La lectora de avalanchas (`avalanche_reader`)

Etapa 1: Lee el futuro en un montón de nieve, y la nieve tiembla cada vez que respiras. Es una ciencia delicada: si el montón se desploma hacia la izquierda, viajes; hacia la derecha, herencias; hacia ti, corre. La vieja no levanta la vista ni la voz. Vive aquí desde que acertó una avalancha con tres días de antelación y nadie le hizo caso.

«Habla bajito. Y no pienses fuerte, que también lo nota.»

- Pagar por una lectura completa [38 oro]: **+3 de suerte**. Lees con ella, capa a capa, hasta el suelo. Hay mucho invierno por delante, pero ahora sabes dónde no pisar.
- Pedir una advertencia pequeña: **+9 de vida**. «Come algo caliente», te lee en un copo. Te da su propia sopa para que la profecía se cumpla.
- Seguir el camino: **nada**. El montón se inclina un poco hacia la derecha al irte. Ella sonríe y no dice nada.

### 78. La nieve tibia (`warm_snow`)

Etapa 1: En medio de la nevada hay un círculo de nieve que está tibia. Tiene la forma de alguien que durmió ahí, de lado, con las rodillas encogidas y un brazo extendido, como si abrazara a otra persona. No queda nadie. El calor sí. No se ha ido en mucho tiempo, y los copos que caen dentro se lo piensan dos veces antes de posarse.

- Descansar en el claro: **+14 de vida**. Te tumbas en el hueco. Es de tu tamaño, o tú del suyo. Al despertar, la nieve también guarda tu forma.
- Excavar bajo el calor [5 vida]: **+60 de oro**. Escarbas donde estaba la almohada. Una bolsa, un anillo que dejas, y las manos moradas de frío de lo que hay más abajo.
- Seguir el camino: **nada**. Rodeas el círculo sin borrarlo. Detrás de ti, sigue siendo la única cama de este piso.

### 79. El órgano de cristal (`crystal_organ`)

Etapa 1: El órgano ocupa toda la pared y está tallado en un solo cristal, salvo por un hueco, justo en el centro del teclado, donde falta una tecla. Quien lo construyó tocó en él una sola pieza, para una sola persona, y después se llevó la tecla para que no sonara nunca más. Al acercarte, los tubos vibran. No quieren música. Quieren pulso.

- Sustituir la tecla con tu pulso [12 vida]: **+6 de vida máxima**. Pones la muñeca donde faltaba la nota. El órgano toca tu vida entera en un acorde, y cuando para, tu corazón ha aprendido a sonar más grande.
- Comprar una partitura incompleta [35 oro]: **eliges 1 de 3 cartas de 3★ o más**. La partitura está incompleta y tiene tres finales posibles. Eliges uno y te lo guardas en los dedos.
- Seguir el camino: **nada**. Cierras la tapa. Un armónico finísimo te acompaña hasta la puerta, dando las gracias por nada.

### 80. La sastre de escarcha (`frost_tailor`)

Etapa 1: Cose con la escarcha que dejan las heridas al cerrarse. No necesita tomar medidas: te mira, chasquea las tenazas, y ya sabe dónde te aprieta la vida. Sus abrigos cuelgan del techo como capullos, y juras que alguno respira. Le encargan trajes de gala, sudarios y, una vez, una bandera. Tus cicatrices, dice, tienen un hilo de primera calidad.

«¿Te lo entallo? Aquí. Y aquí. Uy, aquí hay historia.»

- Dejar que cosa tus cicatrices [24 oro]: **+24 de vida**. Remata lo que te dejaron a medias, con puntada doble y un lazo invisible. Te queda como un guante.
- Venderle una cicatriz profunda [4 vida máxima]: **+135 de oro**. Tira de una cicatriz antigua y la va enrollando en un carrete, metros y metros. No la echarás de menos hasta que haga frío.
- Encargar dos iguales [80 oro]: **copias una carta que eliges**. «¿A juego?» Toma una de tus cartas, la cose por detrás, tira del hilo, y donde había una hay dos.
- Seguir el camino: **nada**. Te sacude una pelusa del hombro antes de dejarte ir. Es escarcha.

### 81. El centinela insomne (`sleepless_sentry`)

Etapa 1: Lleva tanto tiempo despierto que confunde el silencio con un enemigo. Da el alto a las sombras. Da el alto a los ruidos. A ti te lo da cuatro veces, una por cada uno de los que ve. El turno era de doce horas, y al terminar tenía que avisar al siguiente, pero el siguiente era su hermano, y su hermano dormía tan a gusto.

«¡Alto! ¿Quién va? ¿Sigue yendo? ¿Por qué hay cuatro?»

- Vigilar mientras duerme: **+45 de oro**. «Yo vigilo», le dices. Se queda dormido de pie, a mitad del saludo. Cuando despierta, horas después, llora un poco y te da toda su soldada.
- Comprar su manual de guardia [38 oro]: **mejoras una carta que eliges**. Te vende el manual, que se sabe de memoria. Está subrayado entero, menos la página que dice cuándo descansar.
- Seguir el camino: **nada**. Le das la contraseña que se te ocurre. La acepta. Lleva años aceptando cualquiera.

### 82. El deshielo cautivo (`trapped_thaw`)

Etapa 1: Dentro de un bloque de hielo azul hay un deshielo. Es pequeño, del tamaño de un pájaro, y golpea las paredes con todo lo que tiene, que es primavera. Se quedó atrapado al llegar un día antes de tiempo. El guardián del bloque, que no es mala persona, alquila picos a quien quiera intentarlo, y te avisa de que ese hielo muerde y de que ahí dentro también cayeron monedas.

- Liberarlo con las manos [10 vida]: **+8 de vida, +5 de vida máxima**. Lo sacas a puñetazos. Sale disparado, da tres vueltas a la sala, te atraviesa el pecho de pura alegría y se deja una parte dentro.
- Alquilar un pico al guardián [25 oro]: **+105 de oro**. Con el pico vas a por lo tuyo. El deshielo te mira trabajar, apoyado en el cristal, hasta que terminas.
- Seguir el camino: **nada**. Soplas sobre el hielo al pasar. Un poco de vaho, apenas nada. Él lo celebra como si fuera abril.

### 83. El censo del invierno (`winter_census`)

Etapa 1: La escribana del invierno te pregunta cuántas veces has sobrevivido al frío. Tiene la pluma sobre el papel y la respuesta ya escrita, y al parecer no coincide con la tuya: en su lista, tu nombre está tachado. No es una amenaza. Es una errata, dice, o quizá un adelanto, y lo que a ella le molesta no es que vivas sino que no cuadre la suma.

«Aquí pone que usted no llegó. ¿Le importaría aclararlo?»

- Corregir el registro con sangre [7 vida]: **+3 de suerte**. Corriges el registro con tu propia sangre, que es la única tinta que admite enmiendas. La suma cuadra. Algo que te buscaba deja de hacerlo.
- Comprar una copia de tu expediente [20 oro]: **+12 de vida, +1 de suerte**. Compras una copia sellada de tu expediente. Leer que sobreviviste, con fecha y firma, resulta sorprendentemente reparador.
- Seguir el camino: **nada**. Dejas la cuenta sin cuadrar. Ella pone un signo de interrogación junto a tu nombre y lo subraya.

### 84. El teatro congelado (`frozen_theatre`)

Etapa 1: El telón es un muro de hielo y dentro, congelados a mitad del gesto, están los actores. La función era tan buena que nadie quiso que terminara, y alguien con poder suficiente concedió el deseo. El público sigue en las butacas, blanco de escarcha, con las manos a un palmo de distancia: iban a aplaudir. La taquillera, la única que puede moverse, te ofrece el papel que falta.

«Falta el último acto. Siempre ha faltado el último acto.»

- Comprar entrada y subir al escenario [20 oro]: **nada**. Subes. El suelo cruje bajo los focos y el telón empieza a sudar. Alguien, dentro del hielo, te da la entrada con la mirada. Abre otra decisión en esta sala.
- Seguir el camino: **nada**. Buscas la salida entre las butacas. Tres mil personas quietas te dejan pasar.

Etapa 2: El director, a medio derretir, te apunta el texto desde la concha. Puedes hacer de protagonista, que sangra de verdad en la escena quinta; o de tramoyista, que no sale en los carteles pero cobra. A lo lejos, en el gallinero, cae la primera gota. Suena como un aplauso muy tímido.

«¡A sus puestos! ¡Y no mires al hielo, que te mira!»

- Interpretar al héroe herido [6 vida]: **nada**. Te clavan el puñal de atrezo, que no es de atrezo. Nadie en la sala respira, aunque eso ya era así. Abre otra decisión en esta sala.
- Interpretar al tramoyista: **+110 de oro**. Subes decorados, bajas lunas, haces llover. Cobras en monedas de taquilla, todas con la misma fecha.
- Seguir el camino: **nada**. Haces mutis por el foro. El apuntador sigue leyendo tus frases a la silla vacía.

Etapa 3: Dices la última línea y el hielo se parte de arriba abajo. Los actores caen de rodillas, el telón se derrumba en agua y durante un segundo no pasa nada. Entonces, después de noventa años, tres mil pares de manos terminan de juntarse. El estruendo es tan grande que el aire mismo se queda quieto, sólido, brillante, a tu alcance.

«Saluda. ¡Saluda, por lo que más quieras, que se nos van!»

- Guardar el recuerdo: **+2 de suerte, mejoras una carta que eliges**. Te quedas con el gesto exacto con el que moriste en escena. En combate funciona aún mejor.
- Aceptar las flores del público: **+30 de vida, +3 de vida máxima**. Las flores llevan noventa años cortadas y huelen a recién nacidas. Con los brazos llenos de ellas no duele nada.
- Atrapar el aplauso [60 oro]: **reliquia `frozen_applause`**. Cierras las manos sobre él antes de que se deshaga. Vibra. Quien sepa esperar el momento oirá otra vez a los tres mil.
- Seguir el camino: **nada**. Bajas del escenario mientras siguen aplaudiendo. No van a parar en mucho tiempo.

### 85. La panadería de basalto (`basalt_bakery`)

Etapa 1: El panadero hornea piedra. Panes de basalto, con su corteza y su corte en cruz, que vende con un folleto de instrucciones y, los domingos, con un cincel. La receta es de su abuela, que tuvo diecisiete hijos y ninguna harina. Dentro la miga está tierna. Dentro siempre está tierna, insiste, el problema de la gente es que se rinde en la corteza.

«Dale con ganas. Si no se rompe es que hoy no tenías hambre.»

- Comprar pan recién roto [24 oro]: **+22 de vida**. Te lo abre él de un cabezazo. La miga humea y sabe a cocina de una casa con diecisiete hijos.
- Romper un pan de ayer [7 vida]: **+75 de oro**. El de ayer cuesta más. Te dejas los nudillos, pero dentro hay un monedero: alguien lo perdió en la masa y lleva años sin atreverse a preguntar.
- Seguir el camino: **nada**. Te mete un panecillo en la bolsa a traición. No lo descubrirás hasta que alguien te la intente robar y se rompa el pie.

### 86. El molino de ceniza (`ash_mill`)

Etapa 1: Las aspas giran sin viento. El molino muele promesas incumplidas, y como nunca faltan, no ha parado desde que lo construyeron. El molinero, un saco de paja con sombrero, las distingue por el ruido: las de amor crujen, las de dieta son casi polvo, las de «mañana te llamo» llegan a carretadas. Con la harina hace emplastos. También muele, si se lo pides, cosas que prometías usar.

«Tráeme lo que ibas a hacer y no hiciste. Aquí se aprovecha todo.»

- Moler una carta [15 oro]: **+55 de oro, pierdes una carta que eliges**. Metes la carta entre las piedras. Suena a disculpa. El molinero pesa la harina y te paga: era de la fina.
- Comprar harina medicinal [16 oro]: **+19 de vida**. Te hace un emplasto con promesas de «ya se te pasará». Resulta que al molerlas se cumplen.
- Seguir el camino: **nada**. Prometes volver. Una de las aspas da un tirón, contenta.

### 87. La óptica de obsidiana (`obsidian_optician`)

Etapa 1: La óptica gradúa la vista hacia delante. Con sus lentes se ve el próximo error que vas a cometer, muy nítido, a todo color, y por lo general unos segundos tarde. No enseñan a evitarlo: eso, dice, es otro departamento. En el cartel de letras de la pared pone, de mayor a menor, «NO», «ENTRES», «AHÍ», «no», «no», «no».

«¿Mejor así… o así? ¿Con remordimiento o sin él?»

- Comprar lentes para ver el próximo error [55 oro]: **+4 de suerte**. Son caras y te quedan bien. Miras el pasillo: tres errores, uno de ellos estupendo. Esquivas dos.
- Probar lentes demasiado afiladas [10 vida]: **+6 de vida, +3 de suerte**. Las de muestra tienen el borde sin pulir y te cortan el puente de la nariz. A cambio ves algo con total claridad: hay que descansar más.
- Seguir el camino: **nada**. En el cristal del escaparate te ves marcharte. Tropezarás con el escalón. Tropiezas con el escalón.

### 88. La partera del carbón (`coal_midwife`)

Etapa 1: La partera sostiene en el delantal una brasa que tiene minutos de vida. Asiste a las vetas de carbón, que paren poco y de noche, y esta ha venido con frío, que es lo peor que puede pasarle a una brasa. La acuna, le sopla, le canta una nana sobre incendios. Todavía no late. Necesita que alguien vivo le explique, piel con piel, cómo se hace.

«Ponla ahí, contra el pecho. Sin miedo. Quema menos que un hijo.»

- Prestar calor de tu cuerpo [13 vida]: **+6 de vida máxima**. La sostienes hasta que te marca y hasta que, de pronto, late. La partera se ríe. Tu corazón, por imitación o por orgullo, sale de allí más fuerte.
- Comprar una piedra tibia [27 oro]: **+25 de vida**. Compras una piedra que estuvo junto a la madre toda la noche. Se queda tibia el tiempo justo.
- Seguir el camino: **nada**. Le deseas un gran incendio. Es, en su oficio, lo más bonito que se puede decir.

### 89. El pescador del metal líquido (`molten_fisher`)

Etapa 1: El río es de metal líquido y él pesca en la orilla, sentado sobre un cubo, con una caña hecha del hueso de su pierna buena. La otra también es buena, aclara: es que el hueso de esta era más flexible. Pica poco. Lo que pica suele venir ya fundido en lingotes, en espadas o en campanas. Una vez sacó una bañera. No quiere hablar de la bañera.

«Chis. Que se asusta el hierro.»

- Comprar un turno con la caña [28 oro] (55% éxito): **+200 de oro**. El sedal se tensa, el cubo vuelca, tiran entre los dos… ¡oro! Colea tres veces antes de enfriarse. Si falla, **−10 de vida**. El sedal se tensa, se suelta, y te salpica un latigazo de metal al rojo. «Ese era grande», dice, mirando el río y no a ti.
- Recoger la chatarra de la orilla: **+50 de oro**. Rebuscas en la orilla lo que él devuelve por pequeño. Cucharas, sobre todo. Se venden.
- Seguir el camino: **nada**. Te sientas un rato a mirar el agua que no es agua. No pica nada. Se está bien.

### 90. El santuario de las brasas frías (`cinder_shrine`)

Etapa 1: Las brasas del santuario están frías y encendidas a la vez. No queman la piel: queman la primera idea que se les acerca. Los fieles vienen a dejar aquí sus obsesiones, sus canciones pegadizas, los nombres de quien no los quiso. Por eso todos salen con esa cara de descanso. El suelo está cubierto de papelitos chamuscados que ya no dicen nada, y es precioso.

- Ofrecer una carta: **+12 de vida, pierdes una carta que eliges**. Acercas la carta y arde por el dibujo, no por el papel. En el hueco que deja cabe, por fin, un poco de silencio.
- Dejar una moneda en cada brasa [40 oro]: **+3 de suerte**. Una moneda en cada brasa, y a cada una le pides algo distinto. Alguna escuchará; son muchas.
- Seguir el camino: **nada**. Pasas deprisa, pensando en algo que no te importaría perder. Llegas al otro lado sin saber en qué ibas pensando.

### 91. La feria de las salamandras (`salamander_fair`)

Etapa 1: Hay cola para entrar en un horno. Son salamandras, con cestas, con niños, con un globo de lava atado a la muñeca. Es la feria de las brasas, la única noche del año en que el calor es perfecto, y a las visitas de sangre tibia les venden un permiso especial, un sombrero de amianto y una mirada de lástima. Dentro suena un acordeón.

«¿De fuera? Ay, qué pena. ¿Y vives siempre a esa temperatura?»

- Comprar un permiso de visitante [18 oro]: **nada**. Te calan el sombrero hasta las orejas y te empujan adentro. Un sello en la mano dice: UNA COMPRA, NO TOCAR LAS BRASAS. Abre otra decisión en esta sala.
- Seguir el camino: **nada**. Te quedas mirando desde fuera, con la cara colorada. Una niña te regala una chispa.

Etapa 2: Dentro todo es naranja. Un herrero dobla metal con los dientes para que lo vean los críos; enfrente, una criadora tiene una caja llena de salamandras recién nacidas que piden de comer a gritos. Los dos te han visto el sello. Los dos sacan pecho. El herrero asegura que lo suyo dura para siempre. La criadora no dice nada: te pone una en la mano.

«¡Al rico temple! ¡Al rico temple! ¡Señora, no se lo coma!»

- Pedir una lección al herrero [40 oro]: **mejoras una carta que eliges**. Te presta el martillo y te lleva la mano. Un golpe, dos. En el tercero ya no te la llevaba.
- Comprar el alimento de las crías [60 oro]: **+15 de vida, +5 de vida máxima**. Compras un cubo entero y te dejan darles de comer. Después te pasan por encima, una por una, dejándote un calor que se queda a vivir.
- Seguir el camino: **nada**. Te quitas el sombrero al salir. Por dentro pone «Vuelve, tibio».

### 92. El yunque agrietado (`cracked_anvil`)

Etapa 1: Al yunque se le ha abierto una grieta de lado a lado y cada vez que alguien lo golpea, llora. Ha aguantado cuatro mil espadas, dos guerras y un matrimonio, y se niega a que lo jubilen. Un golpe exacto lo soldaría; uno torpe lo partiría en dos, y quizá hiciera saltar la bolsa que el dueño guarda debajo. El dueño mira hacia otro lado. No se atreve ni a mirar ni a pedirlo.

«No me trates de usted. Pega.»

- Intentar reparar el yunque (70% éxito): **mejoras una carta que eliges**. Un golpe. Uno solo, limpio, donde había que darlo. La grieta se cierra con un suspiro y el yunque insiste en devolverte el favor. Si falla, **−8 de vida**. El martillo rebota y una esquirla te cruza el brazo. «No pasa nada», dice el yunque, que es quien más lo siente.
- Venderle una muestra de tu sangre [6 vida]: **+70 de oro**. El dueño te compra un vaso de sangre para templar. Dice que la tuya tiene mucho hierro, y es un piropo.
- Seguir el camino: **nada**. Le pones la mano encima. Está caliente todavía. Aguantará otro día, y luego otro.

### 93. Los baños de azufre (`sulphur_baths`)

Etapa 1: El encargado reparte toallas que no proyectan sombra y zapatillas que no hacen ruido. El agua burbujea en siete pozas, cada una con un cartel: «Rodillas», «Penas leves», «Penas», «Lo de tu padre». Huele a huevo y a milagro. Los clientes habituales, con el vapor hasta la barbilla, te saludan sin abrir los ojos. Alguno lleva dentro más tiempo del que parece prudente.

«El primer cuarto de hora cuesta. Después ya no querrás dinero.»

- Pagar por el baño completo [35 oro]: **+32 de vida**. Pruebas las siete. En la última lloras un poco, lo normal. Sales como si te hubieran planchado por dentro.
- Sumergir solo las manos: **+11 de vida**. Metes las manos y te las devuelve nuevas. Al resto de ti le entra envidia.
- Seguir el camino: **nada**. Devuelves la toalla. Tu sombra, que se había quedado sentada en el banco, te sigue a regañadientes.

### 94. El impuesto de las brasas (`ember_tax`)

Etapa 1: Todo corazón encendido debe contribuir al mantenimiento de la caldera. Lo dice la ley, y la ley la lleva él, en una carpeta que echa humo. El recaudador se seca la frente, te coloca un termómetro bajo el brazo y calcula. Arde usted muy por encima de la media, te informa con reproche. En la ventanilla de al lado, un alma ya casi apagada pide una devolución.

«¿Algo que deducir? ¿Hijos, hipoteca, muertes parciales?»

- Pagar con vitalidad [5 vida máxima]: **+215 de oro**. Le entregas unos cuantos grados. La máquina se atasca, retumba, y resulta que te correspondía una devolución histórica.
- Pagar con monedas [42 oro]: **+3 de suerte**. Pagas en monedas, redondeando hacia arriba. El recaudador se conmueve: te pone un sello que solo tienen seis personas.
- Seguir el camino: **nada**. Presentas un formulario que no existe. Se lo queda. Lo estudiará.

### 95. La casa de empeños del cometa (`comet_pawnshop`)

Etapa 1: La casa de empeños viaja en la cola de un cometa y abre cada setenta y seis años, diez minutos. El tasador compra las cosas justo antes de que existan: es cuando están más baratas. En el escaparate hay la primera palabra de un niño que nacerá, una guerra sin estrenar y un paraguas. Tu recibo ya está sobre el mostrador, firmado, y sí, es tu letra.

«¡Otra vez por aquí! Digo… es la primera vez, claro.»

- Empeñar una porción de tu futuro [7 vida máxima]: **+300 de oro**. Empeñas unos años de los del final, que siempre parecen los más baratos. Te da el doble de lo que esperabas y la mitad de lo que valían.
- Comprar una predicción usada [60 oro]: **+4 de suerte**. Una predicción de segunda mano, con el lomo gastado. Ya se cumplió una vez y le tomó el gusto.
- Seguir el camino: **nada**. «Nos vemos», dice, y consulta la fecha exacta en su libro.

### 96. La apicultora del vacío (`void_beekeeper`)

Etapa 1: Sus abejas recolectan el silencio que hay entre las estrellas, y con él hacen una miel que no refleja ninguna luz. Trabajan sin zumbar. La apicultora se comunica con ellas quedándose callada de distintas maneras, y tarda un momento en acordarse de cómo se habla contigo. Hay que mudar una colmena, consigue decir. Pesa como pesa una casa vacía.

«… … perdona. Quería decir hola.»

- Comprar un tarro de miel oscura [40 oro]: **+35 de vida**. La untas en pan. No sabe a nada, y es la primera vez en semanas que nada sabe tan bien.
- Ayudar a trasladar una colmena [12 vida]: **+5 de vida máxima**. Cargas la colmena a la espalda. Cada abeja te clava un segundo de silencio. Al dejarla en el suelo, notas que el pecho te retumba más hondo.
- Seguir el camino: **nada**. Se despiden callándose a la vez. Es, sin duda, lo mejor de la conversación.

### 97. La biblioteca que cae (`falling_library`)

Etapa 1: La biblioteca cae. Muy despacio, estante a estante, hacia un cielo que hay debajo, y con ella caen las mesas, las lámparas y tres lectores que ni se han dado cuenta. La archivera pasa flotando y te ofrece un ancla de lectura: una cadena, un gancho y un cojín. Sin ancla, explica mientras se aleja, uno empieza un libro aquí y lo termina en otra parte.

«Silencio, por favor. Y agárrese.»

- Alquilar un ancla [22 oro]: **nada**. Te enganchas a la sección de Historia. Abajo, las estrellas pasan páginas. Abre otra decisión en esta sala.
- Seguir el camino: **nada**. Subes la escalera más deprisa de lo que cae. Por poco.

Etapa 2: Los volúmenes pasan junto a ti con las páginas abiertas como alas. Uno te enseña los dientes: prohíbe ser leído. Otro ruega, avergonzado, que nadie lo recuerde. Entre los dos flota el índice general, gordo y tranquilo, un libro que no ha dado un problema en su vida. Tu cadena cruje. Hay tiempo para abrir uno, y el que muerde te está mirando.

«El tercero no se presta. El tercero elige.»

- Abrir el libro prohibido [8 vida]: **nada**. Le metes la mano en la boca y lo abres por la fuerza. Se rinde en la página cuarenta y uno, que está en blanco, y te ofrece la pluma. Abre otra decisión en esta sala.
- Copiar el índice seguro: **+70 de oro, eliges 1 de 3 cartas de 2★ o más**. El índice te lleva con paciencia hasta tres técnicas bien catalogadas y un billete que alguien usó de marcapáginas.
- Seguir el camino: **nada**. Sueltas el gancho y te impulsas en Filosofía, que aguanta más de lo que parece.

Etapa 3: La página en blanco late bajo la pluma. Está dispuesta a creerse cualquier cosa que escribas, pero solo una y solo hoy. Podrías corregir algo que haces, y lo harías mejor. Podrías tachar algo que llevas, y no lo habrías llevado nunca. El libro, que tanto mordía, cierra los ojos y espera como quien espera en el dentista.

- Reescribir tu técnica: **+3 de suerte, mejoras una carta que eliges**. Escribes cómo tendría que haber sido. La tinta se seca, y así es como es.
- Borrar una carta: **+30 de vida, pierdes una carta que eliges**. Tachas una carta con tres líneas firmes. Se te quita un dolor de espalda que no habías relacionado.
- Escribir tu propia técnica [14 vida]: **eliges 1 de 3 cartas de 4★ o más**. Escribes, tachas, vuelves a escribir. Quedan tres versiones, y las tres son mejores que tú. Quédate con una.
- Seguir el camino: **nada**. Escribes «continuará» y cierras el libro con cuidado de no pillarle la lengua.

### 98. El tuétano de la estrella (`star_marrow`)

Etapa 1: La estrella cayó hace tanto que se ha hecho piedra, y hoy, sin que nadie la tocara, se ha partido en dos. Por dentro aún está tibia. Le queda tuétano, una pasta de luz espesa que tiembla cuando te acercas. Un minero ronda con una carretilla; paga por lascas y no hace preguntas. La estrella no dice nada, pero tiene cara, y la cara es de haberte estado esperando.

«Duele menos si alguien se lo come. Eso decía mi madre, que era un sol.»

- Beber su último calor [16 vida]: **+20 de vida, +8 de vida máxima**. Bebes su último calor de rodillas. Te abrasa la garganta y te enciende el resto. Ella se apaga sonriendo.
- Vender una lasca al minero: **+190 de oro**. El minero te cambia una lasca por oro sin mirarte a los ojos. La lasca seguía tibia.
- Roer el hueso [22 vida]: **reliquia `star_marrow`**. Te llevas el hueso, no la carne: es donde guardaba la fuerza. Por las noches, en tu mochila, alumbra un poco.
- Seguir el camino: **nada**. Le cierras los ojos. Se le abren. Le caes bien.

### 99. El pozo de la gravedad (`gravity_well`)

Etapa 1: Las monedas caen hacia arriba. Una sale del brocal, sube girando y se pierde en el techo; luego otra. En lo alto, donde tendría que estar el fondo, cuelga una cesta llena. No hay truco: el pozo está bien, lo que está al revés es todo lo demás. Al asomarte, el pelo se te va hacia abajo, que es hacia arriba, y tu estómago pide que por favor alguien lo aclare.

- Saltar hacia la cesta (55% éxito): **+240 de oro**. Saltas. Subes. Caes. Aterrizas en la cesta con los pies en el techo y las manos llenas, y bajas agarrándote a tu propia sombra. Si falla, **−18 de vida**. Saltas en la única dirección que no era. El suelo, que hoy era pared, te recibe con todo.
- Recoger lo que flota cerca: **+60 de oro**. Te quedas en el borde cazando monedas al vuelo, como quien caza polillas.
- Seguir el camino: **nada**. Te vas sin separar las suelas del suelo, si es que lo es.

### 100. El pastor de las lunas pequeñas (`moon_shepherd`)

Etapa 1: El pastor lleva un rebaño de lunas del tamaño de un puño. Pastan oscuridad, balan en cuarto creciente, y cada noche cuenta que estén todas. Hoy falta una. La has traído tú, sin saberlo, enredada en la sombra: tira de ella hacia el rebaño, tan pequeña, tan llena. El pastor se quita el sombrero de paja y espera, sin querer meterte prisa.

«Es la Tres. Siempre se me va detrás de la gente triste. O de la contenta, no la entiendo.»

- Devolver la luna al rebaño: **+3 de suerte**. La desenredas con cuidado y sale rodando hacia las demás. Todas balan. El pastor te silba una melodía que, desde hoy, espanta las malas noches.
- Comprar una campanilla lunar [55 oro]: **+24 de vida, +3 de vida máxima**. Te vende una campanilla lunar. Al sonar no se oye nada, pero el cuerpo se sosiega como un establo.
- Seguir el camino: **nada**. Le das cuerda a tu sombra y la luna, feliz, se queda en ella hasta la puerta.

### 101. La costurera del horizonte (`horizon_stitcher`)

Etapa 1: Entre este pasillo y el siguiente hay una grieta, y por la grieta se ve lo que hay entre los pasillos, que es mejor no mirar. La costurera la va cerrando con hilo negro. Lleva cosido medio mundo. Pero al llegar tú se ha detenido: tu reflejo se ha quedado al otro lado, dando golpecitos, moviendo los labios, y la aguja no sabe si cerrar con él dentro.

«¿Es tuyo? Dice que sí. Pero claro, eso diría cualquiera.»

- Dejar que cosa tu reflejo al cuerpo [75 oro]: **+7 de vida máxima**. Lo pesca con la aguja y te lo cose al cuerpo, puntada a puntada. Ahora son dos a la hora de aguantar los golpes.
- Cederle el reflejo de una herida [4 vida máxima]: **+2 de suerte, mejoras una carta que eliges**. Le das el reflejo de una herida, no el tuyo entero. Con él hace un hilo finísimo y te borda un gesto en la muñeca.
- Coser dos cartas del mismo hilo [110 oro]: **copias una carta que eliges**. «Eso es fácil», dice. Dobla la noche por la mitad con tu carta en medio y, al abrirla, hay una a cada lado.
- Seguir el camino: **nada**. Cruzas la grieta de un salto. Abajo, algo levanta la vista.

### 102. La tumba del cometa (`comet_grave`)

Etapa 1: La lápida no tiene nombre: tiene una órbita. Debajo duerme el cometa que trajo la noche a estos pisos, y el enterrador, que lo vio caer de niño, lo ha cuidado desde entonces. Se jubila mañana. Se nota que quiere que alguien vea lo que hay antes de que la tierra se lo quede. Alrededor, los del velatorio dejaron ofrendas. Con las prisas, y con el miedo, casi no se despidieron.

«Una vez cada mil años, y me tocó a mí. Fíjate. Yo iba a ser panadero.»

- Pagar por el legado del cometa [120 oro]: **reliquia `silver_horseshoe`**. Abre la losa. En la piedra negra hay encajada una herradura de plata, y nadie sabrá nunca de qué caballo. Te la da con las dos manos.
- Quedarte con las ofrendas del velatorio [15 vida]: **+260 de oro**. Recoges lo que dejaron. El frío que sale de la fosa te muerde los dedos hasta el hueso, y el enterrador cava en silencio.
- Seguir el camino: **nada**. Se quedan un rato mirando la tumba. «Era precioso», dice. «No te lo puedes ni imaginar.»

### 103. El sol olvidado (`forgotten_sun`)

Etapa 1: Cabe en una habitación y casi no alumbra. Es un sol viejo, retirado, que se quedó aquí cuando pusieron otro, y desde entonces espera que alguien se acuerde de su nombre. Ha olvidado casi todo lo demás: a qué hora se salía, qué hacía la gente con tanta luz. Al acercar las manos no quema. Zumba. Es una palabra muy larga, repetida muy bajito, a ver si suena.

«¿Te suena de algo? Empezaba por la mañana.»

- Recordar su nombre en voz alta: **+35 de vida, +10 de vida máxima**. Lo dices. No sabes cómo lo sabías, pero lo dices en voz alta, y en los diez pisos de encima, durante un segundo, amanece.
- Recoger sus últimas monedas de luz: **+420 de oro**. Le caen monedas de luz como a los árboles las hojas. Recoges las que puedes. Cada una vale un mediodía.
- Pedirle que dore tu mazo: **una carta que eliges se vuelve dorada**. «¿Eso hacía yo?», pregunta. Apoya un rayo sobre una de tus cartas y se acuerda. Vaya si se acuerda.
- Seguir el camino: **nada**. Le das las buenas noches. Es lo que hacía la gente. Se le ilumina la cara, muchísimo.

### 104. El sastre del abismo (`abyssal_tailor`)

Etapa 1: El descenso deja un hueco. No se nota al vestirse, pero está: un sitio, más o menos bajo las costillas, por donde se ha ido saliendo algo en cada piso. El sastre lo ve desde lejos. Corta con guadaña y cose con lo que haya, y para un remiendo así solo sirve hilo del mismo cuerpo. Deja la herramienta apoyada en la pared, para no incomodarte, y saca el alfiletero.

«Brazos arriba. Calma, que hoy he venido a coser.»

- Entregar un hilo de tu vitalidad [6 vida máxima]: **+40 de vida, mejoras una carta que eliges**. Saca un hilo larguísimo de algún lugar de tu espalda. Pasa la aguja. Donde había hueco hay ahora un pespunte, y tu mano, no sabes por qué, ha aprendido a no temblar.
- Comprar un remiendo pequeño [35 oro]: **+28 de vida**. Un parche. Discreto, en gris. Te aguantará unos cuantos pisos más.
- Seguir el camino: **nada**. «Ya te lo haré», dice, y guarda la aguja. No es una amenaza. Tiene apuntada la fecha.

### 105. La bolsa de los sueños (`dream_exchange`)

Etapa 1: La campana suena y el parqué enloquece. Los corredores compran pesadillas antes de que ocurran, venden siestas a futuro, se arruinan en un parpadeo. En la pizarra, los sueños de volar caen; los de llegar tarde al colegio, estables. Nadie aquí ha dormido en siglos: sería información privilegiada. Queda un minuto para el cierre y una licencia de un solo día.

«¿Usted sueña? ¡Tenemos a alguien que sueña! ¡CIERREN LAS PUERTAS!»

- Comprar una licencia de intercambio [25 oro]: **nada**. Te cuelgan la licencia del cuello. Cuarenta corredores se giran a la vez y te miran la frente, donde guardas la mercancía. Abre otra decisión en esta sala.
- Seguir el camino: **nada**. Bostezas al salir, sin querer. Oyes desplomarse tres mercados.

Etapa 2: Te rodean. Un corredor de ojeras profundas quiere tu sueño más antiguo, aquel de la casa que no era tu casa, y pagará lo que pidas. Otro, con un maletín esposado a la muñeca, vende uno completamente vacío, sin estrenar: una noche entera en la que no pasará nada. Aquí abajo, te explica con un hilo de voz, eso no tiene precio. Pero tiene precio.

«No le escuches. ¿Aquella casa tenía escalera? Dime que tenía escalera.»

- Vender tu sueño antiguo [10 vida]: **+190 de oro**. Te lo sacan por el oído, larguísimo. Tenía escalera. El corredor llora de gusto y apunta en tu cuenta una fortuna; ahora hay que gastarla. Abre otra decisión en esta sala.
- Comprar el sueño vacío [80 oro]: **+18 de vida, +7 de vida máxima**. Lo desdoblas y te lo pones. Ocho horas de nada, limpias como una sábana. Te despiertas con más vida de la que cabía.
- Seguir el camino: **nada**. Te vas con todos tus sueños. Uno se te ha quedado mirando la pizarra y hay que tirar de él.

Etapa 3: Tienes saldo y la campana está a punto de sonar por última vez. El corredor de las ojeras ha tomado cariño a tu cuenta y te aconseja, cosa que no hace nunca: o una técnica soñada, de las que solo salen dormidos y que él ha conseguido despertar, o un despertar tranquilo, con luz en la ventana y olor a café. Ya no quedan muchos.

«Compra. Lo que sea. Aquí el que cierra con saldo no despierta.»

- Comprar una técnica soñada [65 oro]: **+3 de suerte, mejoras una carta que eliges**. La has hecho mil veces en sueños. Hoy, por fin, el cuerpo también se acuerda al despertar.
- Comprar un despertar tranquilo [40 oro]: **+42 de vida**. Hay luz. Hay café. Alguien canturrea en la habitación de al lado. Dura lo que dura, y basta.
- Seguir el camino: **nada**. La campana suena. Tu saldo, dicen, se destinará a la beneficencia: a los que sueñan con números.

### 106. La mesa del dios muerto (`dead_god_table`)

Etapa 1: La mesa es tan larga que el otro extremo se pierde. El plato sigue lleno, humeante, aunque quien iba a comérselo murió antes de que existiera la mazmorra, o murió y por eso existe. El sacristán, viejísimo, retira cada noche los platos y cada mañana vuelve a servir. Hay una sola silla libre. Hace siglos que cepilla el terciopelo, por si acaso.

«La cena está servida. La cena siempre está servida. Por favor.»

- Probar el alimento imposible [24 vida]: **+12 de vida máxima, +4 de suerte**. Comes. No hay palabras para el sabor, porque las palabras son posteriores. Te destroza por dentro y luego, con calma, te vuelve a hacer más grande.
- Vender los cubiertos al sacristán: **+360 de oro**. El sacristán te vende los cubiertos uno a uno, llorando de alivio. Sin cubiertos, dice, no puede haber cena.
- Bendecir la mesa [9 vida máxima]: **eliges 1 de 3 cartas de 5★ o más**. Dices unas palabras. Las que te salen. El sacristán se arrodilla, y del plato, muy despacio, se alzan tres cartas que nadie había pedido.
- Seguir el camino: **nada**. Empujas la silla bajo la mesa. El sacristán suspira y vuelve a cepillar el terciopelo.

### 107. La lluvia que asciende (`upside_down_rain`)

Etapa 1: Aquí la lluvia sube. Las gotas se desprenden del suelo, tiemblan un momento a la altura de las rodillas y se van hacia el techo, llevándose cosas: polvo, hojas, el cansancio de los que pasan. Es agradable y un poco triste, como que te peinen. Arriba, en la oscuridad, debe de haber un charco inmenso lleno de todo lo que la gente ya no podía más.

- Permanecer bajo la lluvia: **+20 de vida**. Te quedas sin mover ni un músculo. Gota a gota se llevan los golpes, las prisas, el nudo del cuello.
- Buscar monedas entre las gotas [8 vida]: **+90 de oro**. Entre las gotas suben también monedas. Hay que saltar, y algunas gotas, las de tristezas serias, cortan.
- Seguir el camino: **nada**. Cruzas con la boca abierta, como en la infancia. Te sabe la lluvia a otra gente.

### 108. El peaje de lo eterno (`eternal_toll`)

Etapa 1: El cobrador te conoce. Te ha cobrado en todas tus otras vidas: la que se quedó en casa, la que se equivocó de puerta en el segundo piso, la que ganó. Tiene los recibos, atados con una goma, y se los pasa por el pulgar como una baraja. Solo le falta uno. Es esta, dice, la que estás viviendo ahora, y procura que no se le note que es su preferida.

«En la doce me invitaste a cenar. No espero que te acuerdes.»

- Ceder una parte de esta vida [8 vida máxima]: **+360 de oro, +2 de suerte**. Le dejas un trozo de esta, de los buenos. Lo pega en el álbum con mucho cuidado y te abre la barrera de par en par.
- Comprar un recibo de otra vida [65 oro]: **+4 de suerte**. Le compras el recibo de una vida que salió bien. Se te pega algo.
- Seguir el camino: **nada**. «Pasa», dice. «Ya me lo pagarás en la siguiente.» Y lo apunta, sonriendo.

### 109. El faro sin costa (`last_lighthouse`)

Etapa 1: El faro no tiene costa. Hubo mar, dice el guardián, y barcos, y un pueblo; se fueron secando en ese orden. Él sigue subiendo los trescientos escalones porque una noche, hace mucho, vio una luz contestar a lo lejos. Desde entonces ilumina pasillos que ya no existen, por si por alguno viene alguien. Hoy, al dar la vuelta el haz, te ha encontrado a ti. No sabe qué hacer con las manos.

«¡Barco! Digo… ¡persona! ¡Persona a la vista!»

- Comprar aceite para el faro [50 oro]: **+38 de vida, +2 de suerte**. Compras aceite para cien noches. Se sientan arriba a verlo girar y, muy lejos, algo parpadea. «¿Lo has visto?» Lo has visto.
- Mantener la lámpara encendida [7 vida]: **+80 de oro**. Duerme él mientras tú le das a la manivela toda la noche. Al alba te paga el sueldo de un farero, con atrasos.
- Seguir el camino: **nada**. Haces señales con la linterna desde el pasillo. El faro te contesta hasta que dejas de verlo.

### 110. El devorador de deseos (`wish_eater`)

Etapa 1: No tiene boca. Tiene, donde debería, una superficie lisa y expectante. El devorador se alimenta de deseos y no es cruel: pide el más pequeño que te quede, uno que no vayas a echar de menos, y promete no tocar los demás. Dentro de su cuerpo translúcido flotan los de otros. Un poni. Que se acabe la guerra. Que me mire. Todos brillan un poco, todavía sin digerir.

«(No dice nada. Pero lo pide por favor.)»

- Entregar un deseo de vivir [7 vida máxima]: **+6 de suerte, mejoras una carta que eliges**. Le das uno de esos de «quiero llegar a viejo». Lo saborea entero. A cambio, por el camino que deja, corre por ti una claridad afilada.
- Alimentarlo con monedas [55 oro]: **+40 de vida**. Las monedas también son deseos, si se piensa. Las acepta, hace una burbuja de contento, y te envuelve un momento en algo tibio.
- Pedirle que devuelva uno [18 vida]: **eliges 1 de 3 cartas de 4★ o más**. Metes el brazo hasta el fondo y sacas un puñado de deseos ajenos a medio cumplir. Tres quieren irse contigo. Elige.
- Seguir el camino: **nada**. Deseas, muy flojito, que encuentre algo de cenar. Se le ilumina toda la gelatina.

### 111. La llave transparente (`glass_key`)

Etapa 1: Solo se ve cuando la tienes en la palma. En el suelo no hay nada; en tu mano, una llave de cristal tan fina que da miedo respirar. El diente se inclina hacia abajo, siempre hacia abajo, como la aguja de una brújula que supiera algo. A dos pasos hay un hombre con lupa y saco que lleva todo el día buscándola a gatas. Todavía no te ha visto.

- Guardar la llave: **nada**. Cierras el puño y se templa contra tu piel. Desde ese instante, cada cerradura junto a la que pasas suelta un pequeño chasquido, decepcionada de no ser ella. Marca: `glass_key_kept` → `glass_lock`.
- Venderla al buscador de vidrio: **+45 de oro**. El buscador de vidrio la levanta, la pierde, la encuentra, la pierde. Te paga antes de volver a perderla.
- Seguir el camino: **nada**. La dejas donde estaba. Es decir: dejas la mano abierta y esperas no pisarla.

### 112. La cerradura sin puerta (`glass_lock`)

Etapa 1: La cerradura flota en el aire, a la altura del pecho, sin puerta alrededor. Por el ojo se ve otro lugar: andamios, luz, alguien que silba mientras trabaja. Están construyendo una escalera. Oyes el martillo, muy limpio, golpeando cristal. La llave vibra tanto en tu mano que canta, y al otro lado el silbido se interrumpe, como si quien trabaja hubiera levantado la cabeza.

«¿Trae la llave? ¡Llevamos esperándola desde los cimientos!»

- Abrir y dejar una ofrenda [22 oro]: **nada**. La llave gira y se deshace, y la cerradura con ella. Dejas algo para los obreros. Donde había aire, ahora empieza un escalón. Marca: `glass_lock_opened` → `glass_stair`.
- Cambiar la llave por un remedio: **+24 de vida**. Pasas la llave por la rendija y a cambio te pasan un frasco. «Para el camino», dicen. El silbido vuelve, un poco más triste.
- Seguir el camino: **nada**. Miras un rato por el ojo de la cerradura. Alguien, al otro lado, también.

### 113. La escalera de las grietas (`glass_stair`)

Etapa 1: Los escalones aparecen cuando los pisas y desaparecen cuando dudas. Bajo tus pies se ven los pisos que ya cruzaste, uno encima de otro, llenos de lucecitas que resultan ser las cosas que hiciste en ellos. Es hermoso. También se está rompiendo: en el último tramo hay una grieta que crece con cada paso, y los obreros, abajo, se han quitado el casco y te miran.

«¡Eso solo se pega con algo vivo! ¡Lo sentimos! ¡No venía en los planos!»

- Sellar la grieta con sangre [9 vida]: **nada**. Apoyas la mano abierta y aprietas hasta que sangra. La grieta bebe, se cierra, y queda en el cristal una huella roja, suspendida, que alguien reconocerá. Marca: `glass_stair_mended` → `glass_sanctum`.
- Vender los escalones sueltos: **+130 de oro**. Desmontas los escalones sueltos y los vendes por piezas. Nadie te lo reprocha. Se vuelven a poner el casco.
- Seguir el camino: **nada**. Bajas de espaldas. Los escalones aguantan justo hasta el último, por educación.

### 114. El santuario que deja ver (`glass_sanctum`)

Etapa 1: Desde aquí se ve todo. No en el sentido poético: se ven, una por una, todas las puertas que decidiste no abrir, y lo que había detrás. Un tesoro. Un amigo. Nada. Una muerte tonta. El guardián, que es sobre todo un ojo, reconoce la huella roja de tu mano y no baja la mirada, porque no puede. Pero la suaviza. Te deja llevarte algo, para que mirar no haya sido solo mirar.

«Escogiste bien casi siempre. Es mucho decir. Yo he visto todos los casi.»

- Conservar la claridad: **+5 de suerte, mejoras una carta que eliges**. Ves tu propia mano, mil veces, en mil decisiones, y entiendes por qué unas salieron y otras no. No se olvida.
- Pedir un cuerpo menos frágil: **+28 de vida, +8 de vida máxima**. Le pides un cuerpo que se rompa menos. Lo piensa, te mira por dentro y te endurece donde el cristal se endurece: en frío, y para siempre.
- Pedir que te preste su mirada [20 vida]: **reliquia `glass_eyelid`**. Se arranca un párpado, transparente, y te lo pone. Duele. A partir de ahora, cada enemigo que caiga te enseñará por dónde entrar al siguiente.
- Seguir el camino: **nada**. Cierras los ojos para salir. Es la única puerta que él no había visto.

### 115. El violín hueco (`hollow_violin`)

Etapa 1: El estuche está forrado de terciopelo y conserva un nombre bordado: el de una intérprete a la que enterraron muy abajo, con su público. El violín está hueco. Todos lo están, pero este de otra manera: si acercas el oído se oye el aire entrar y salir. Si acercas el arco, las cuerdas se rompen antes de que las roces, una a una, como diciendo que no, que contigo no, que ella.

- Llevar el instrumento a reparar: **nada**. Cierras el estuche y te lo echas a la espalda. Pesa muy poco. De vez en cuando, al bajar un escalón, se le escapa una nota. Marca: `violin_carried` → `string_mender`.
- Vender el estuche: **+32 de oro**. Vendes el estuche por el terciopelo. El violín lo dejas sobre el banco, y tiene frío, y no sabes cómo lo sabes.
- Seguir el camino: **nada**. Cierras la tapa. El aire de dentro se queda conteniéndose hasta que te vas.

### 116. La remendadora de cuerdas (`string_mender`)

Etapa 1: La remendadora reconoce el violín por la espalda, como se reconoce a la gente. Lo toma, le pone la mejilla en la madera y se queda así un rato largo. Ella vino, dice. La última vez. Dejó pagada la mano de obra, porque ya sabía que no iba a poder tocar después, y pidió que cuando alguien lo trajera no se le preguntara nada. Falta el material. Las cuerdas de verdad no las regala nadie.

«Se rompen solas, ¿verdad? No es mal carácter. Es luto.»

- Pagar por nuevas cuerdas [24 oro]: **nada**. Compras tripa de luna y pelo de tormenta. Encorda, afina, y a la primera nota el violín se gira en sus manos, señalando abajo. Marca: `violin_repaired` → `buried_concert`.
- Aceptar monedas por el instrumento: **+75 de oro**. «Entonces me lo quedo yo», dice, y te lo paga bien. Lo cuelga en la pared, donde nadie lo toque. Eso también es cuidar.
- Seguir el camino: **nada**. Le prometes volver con el dinero. Ella le habla bajito al violín para que no se haga ilusiones.

### 117. El concierto enterrado (`buried_concert`)

Etapa 1: Las tumbas están dispuestas en semicírculo, como butacas. En la primera fila, las familias; en el gallinero, los que se colaron. Están todos, enterrados mirando al escenario, porque así lo pidieron. La partitura sigue en el atril, abierta por la última página, y a la última página le falta alguien: una nota al margen, de su puño y letra, dice que el final tiene que tocarlo una persona viva.

«Chis. Va a empezar. Lleva mucho tiempo yendo a empezar.»

- Tocar para los ausentes [8 vida]: **nada**. Tocas. No sabías. El arco te abre los dedos y la música sale igual, y cuando te pierdes, una mano helada se posa en la tuya y te lleva al compás siguiente. Marca: `concert_played` → `final_note`.
- Cobrar por devolver el violín: **+140 de oro**. Cobras por la devolución y dejas el instrumento en el atril. Nadie abuchea. No abuchear, en un público así, es terrible.
- Seguir el camino: **nada**. Apagas las velas del escenario. Desde las tumbas alguien pide, en voz baja, que por favor las dejes.

### 118. La nota que no termina (`final_note`)

Etapa 1: Está en pie en mitad de la nada, con el pelo suelto y el violín ya en el hombro, y hay una nota suspendida en el aire delante de ella: la última, la que no llegó a terminar. Lleva brillando ahí todos estos años. No la deja caer porque, cuando caiga, se habrá acabado la canción. Te ha oído tocar. Te hace sitio a su lado.

«Ayúdame a decidir qué se queda. No puede ser todo. Nunca es todo.»

- Recordar la técnica de sus manos: **mejoras una carta que eliges, eliges 1 de 3 cartas de 4★ o más**. Que se queden las manos. Te enseña la digitación imposible del último compás, despacio, tres veces, y después te regala un cuaderno para que sigas.
- Recordar su serenidad: **+36 de vida, +4 de suerte**. Que se quede la calma con la que lo tocaba. Baja el arco. La nota cae, y no se rompe: se posa.
- Que se quede el violín [6 vida máxima]: **reliquia `bone_violin`**. «¿Conmigo dentro?», pregunta, y se ríe. Le das un poco de tu voz para que tenga donde vivir. El violín pesa lo mismo. Ahora respira contigo.
- Seguir el camino: **nada**. Aplaudes. Es lo único que nadie había podido hacer. Ella saluda, y saluda otra vez, y luego ya no está.

### 119. La brasa enjaulada (`caged_ember`)

Etapa 1: En una jaula apagada, un pájaro de carbón picotea los barrotes. Tic. Tic. Tic. Le han dicho que es un fénix y él se lo ha creído, pero le faltan siglos para arder y nadie le ha explicado cómo se empieza. Cada mañana, cuenta el vendedor, se pone de pie en el palo, abre las alas, aprieta mucho los ojos… y tose un poco de hollín. No se rinde. Es descorazonador. No se rinde.

«Barato me lo quedé. Me da no sé qué tirarlo. Usted tiene cara de sala grande.»

- Comprar y llevar la jaula [18 oro]: **nada**. Abres la jaula y se te mete bajo la ropa, contra el pulso, a dormir. Está frío como una piedra. Ronca. Habrá que buscarle un sitio más caliente. Marca: `ember_adopted` → `ember_nursery`.
- Comprar solo la ceniza del fondo [10 oro]: **+13 de vida**. Compras la ceniza del fondo, que es buena para las heridas. El pájaro te mira marchar y se pone de pie en el palo, por si te das la vuelta.
- Seguir el camino: **nada**. Tic. Tic. Tic. Se oye durante todo el pasillo.

### 120. La guardería de las brasas (`ember_nursery`)

Etapa 1: Hay cunas de piedra en hilera y en cada una arde algo pequeño. La cuidadora camina entre ellas con las manos vendadas, ajustando mantas de ceniza, susurrando números: a esta le faltan dos noches, esta ya dice chispa. Coge a tu pájaro sin sorpresa, le abre el pico, le mira las plumas. No está enfermo. Es que nunca ha visto a nadie vivo de cerca. No sabe a qué tiene que parecerse.

«Enséñale tú. Yo ya no tengo dónde quemarme.»

- Darle parte de tu calor [10 vida]: **nada**. Lo aprietas contra el pecho hasta que duele y no lo sueltas. Se remueve. Tose. Y entonces, entre tus dedos, muy sorprendido, arde. Marca: `ember_awakened` → `walking_furnace`.
- Dejarlo al cuidado de la guardería: **+110 de oro**. Se queda en la cuna del fondo, con las demás. La cuidadora te paga lo justo. El pájaro, desde la manta, sigue tus pasos con la cabeza.
- Seguir el camino: **nada**. Lo dejas dormir. Al irte, le oyes hacer ruido a propósito.

### 121. El horno caminante (`walking_furnace`)

Etapa 1: El suelo tiembla con un ritmo de pasos y por la curva aparece un horno. Camina. Cruje, gotea, pide paso. Dentro de su vientre se han fundido campanas, coronas y la primera espada, y hace mucho que nada le sorprende; pero ve a tu pájaro, tan pequeño, ardiendo tan mal, y frena en seco. Se agacha todo lo que puede. Abre la puertecita. Dentro, le enseña, se puede morir sin miedo.

«TODOS ARDEN. LO DIFÍCIL ES LO OTRO. VOLVER. ESO LO ENSEÑO YO.»

- Prometer una parte de tu vitalidad [5 vida máxima]: **nada**. Sostener su fuego mientras aprende te cuesta años, y no los cuentas. El horno te entrega una cuna de ceniza. «PARA CUANDO TE TOQUE A TI SOLTARLO», dice. Marca: `phoenix_promised` → `phoenix_cradle`.
- Vender el pájaro al fogonero: **+230 de oro**. El fogonero paga una barbaridad por un fénix aprendiz. El pájaro no entiende que es una venta: se despide de ti contentísimo, creyendo que es un juego.
- Seguir el camino: **nada**. El horno espera un buen rato con la puerta abierta. Luego sigue andando, despacio, por si cambias de idea.

### 122. La cuna del fénix pequeño (`phoenix_cradle`)

Etapa 1: Esta mañana el pájaro no se ha levantado. Se ha metido solo en la cuna, ha dado tres vueltas, como los perros, y se ha convertido en ceniza sin hacer ruido. Has esperado. No se te ocurría otra cosa. Y ahora la ceniza se mueve, y del montoncito sale una llama que no es pequeña, que no tose, que llena la sala entera de un color que no tenía nombre. Te mira. Sabe quién eres.

- Dejar que la llama te restaure: **+40 de vida, +13 de vida máxima**. Se te posa en el pecho y arde, y todo lo que entregaste por el camino vuelve, uno a uno, con intereses de sol.
- Guardar una pluma de su primer vuelo: **+260 de oro, +6 de suerte**. Da su primer vuelo, de verdad esta vez, por toda la bóveda. Al pasar te deja una pluma, y por donde pasó llueve oro.
- Ofrecerle una de tus cartas: **una carta que eliges se vuelve dorada**. La sostienes en alto y el pájaro la atraviesa de lado a lado. No se quema. Se queda así, dorada, encendida, con forma de alas.
- Seguir el camino: **nada**. Sales sin hacer ruido. Detrás de ti, alguien aprieta mucho los ojos y prueba a ver si también sabe cantar.

### 123. El pasaporte de sal (`salt_passport`)

Etapa 1: La viajera se está deshaciendo. Es de sal, y aquí hay humedad; empezó por los dedos. Tiene la maleta abierta y ordena los documentos con lo que le queda de manos, para que al menos eso llegue seco. La embajada de su país sigue abierta, asegura, aunque el país ya no, y está bajo el agua, claro. Si alguien llevara el pasaporte, podrían sellarlo. Y si está sellado, es que existió.

«En la foto salgo fatal. Pero soy yo. Lo pone ahí: soy yo.»

- Guardar el pasaporte seco: **nada**. Lo envuelves en tu camisa seca y lo guardas junto al pecho. Ella mira cómo lo haces, muy atenta, y entonces, tranquila, se deja ir. Queda un montoncito blanco. Marca: `salt_passport_kept` → `customs_of_ash`.
- Comprar su bolsa de provisiones [12 oro]: **+15 de vida**. Le compras las provisiones, que ya no va a necesitar. Insiste en envolvértelas bonito. Tarda, con esas manos.
- Seguir el camino: **nada**. Le tapas la maleta para que no entre agua. «Gracias», dice. «Alguien vendrá.»

### 124. La aduana de las cenizas (`customs_of_ash`)

Etapa 1: La aduana está hecha de ceniza y el inspector también, así que nadie tose. Abre el pasaporte, lo huele, comprueba la foto. El sello de sal es auténtico y es, por lo tanto, un problema: figura con once años de retraso, tres multas y una petición de asilo que él mismo denegó el día que empezó. Fue su primera firma. No la ha olvidado. Procura que no se le note en la voz.

«Falta el visado de salida. No me mire así. Yo no hice las fronteras. Yo solo… estaba aquí.»

- Pagar el visado atrasado [26 oro]: **nada**. Pagas los años de retraso. Él los cuenta mal a propósito, a tu favor, y estampa el visado con tanta fuerza que se le deshace un poco la mano. Marca: `salt_visa_paid` → `sunken_embassy`.
- Vender el documento al inspector: **+80 de oro**. Te lo compra. Cuando sales lo ves guardarlo bajo llave y sacarlo otra vez, para mirar la foto.
- Seguir el camino: **nada**. Retiras el pasaporte del mostrador. El inspector asiente, aliviado de no tener que decidirlo hoy.

### 125. La embajada sumergida (`sunken_embassy`)

Etapa 1: El agua llena las habitaciones hasta el techo y no moja nada: ni las cortinas, ni los archivos, ni a la embajadora, que sigue en su despacho con las gafas puestas. Lleva la cuenta de los exiliados en un mapa con chinchetas. Hay muchas. Están muy lejos unas de otras. Tiene escrito el mensaje para llamarlos a todos, corto, precioso, pero bajo el agua hace falta aliento para decirlo, y ella gastó el suyo.

«Son solo tres palabras. Llevo treinta años con ellas en la boca.»

- Prestar tu aliento al mensaje [9 vida]: **nada**. Se lo prestas todo. Las tres palabras salen de tu pecho en una burbuja enorme que sube, atraviesa el techo, el piso, el mundo. En el mapa, una chincheta se mueve. Marca: `exiles_called` → `exile_return`.
- Cobrar por devolver el pasaporte: **+140 de oro**. Entregas el pasaporte y cobras el servicio. Lo sella. Existió. La embajadora vuelve a mirar el mapa y tú ya buscas la salida.
- Seguir el camino: **nada**. Le enderezas una chincheta torcida. Ella te lo agradece como si hubieras traído a alguien.

### 126. El regreso de los exiliados (`exile_return`)

Etapa 1: Han venido todos. El muelle está lleno de gente que se abraza con cuidado, porque aún están un poco hechos de sal, de humo, de papel. En medio, con una maleta nueva, está ella. Tiene manos. Las mira, las cierra, las abre. Alguien ha izado una bandera que tú habías tomado por un trapo, y la embajadora, sin gafas, llora encima de un mapa en el que ya solo queda una chincheta.

«¡Ven, ven, que te enseño! Mira: diez. Tengo diez dedos.»

- Aceptar el regalo de la embajadora: **+170 de oro, eliges 1 de 3 cartas de 4★ o más**. La embajadora te condecora y, como no quedan medallas, te da el tesoro nacional, que son cuatro cosas, y las danzas de guerra del país. Aprende una.
- Pedir descansar entre los retornados: **+30 de vida, +7 de vida máxima**. Esa noche duermes entre ellos, en el suelo, con treinta mantas encima y una canción que nadie recuerda entera. Entre todos, sí.
- Aceptar su vieja maleta: **reliquia `exile_suitcase`**. «Yo ya no la quiero ver.» Está gastada y pesa. Cuanto más metas en ella, descubrirás, más te protege: eso lo aprendió cruzando el mundo.
- Seguir el camino: **nada**. Te vas mientras cantan. En el mapa, alguien quita la última chincheta y no la pone en ningún sitio.

### 127. La hora prestada (`borrowed_hour`)

Etapa 1: El reloj no tiene agujas; se le cayeron de cansancio. Dentro, muy quieta, hay una hora entera que no es suya: una de verano, larga, de las de después de comer. Alguien la dejó en prenda y no ha vuelto. El reloj te la ofrece prestada con una condición que repite tres veces, porque la última persona a la que se lo dijo no escuchaba: hay que devolverla entera. Entera. Entera.

«Le tengo cariño. Se oyen las chicharras, si se acerca uno.»

- Aceptar la hora prestada [20 oro]: **nada**. Aceptas. La hora se te mete en el bolsillo, calentita, zumbando. Media escalera más abajo notas que ya le falta un minuto, y luego otro. Se están escapando. Marca: `hour_borrowed` → `minute_prison`.
- Comprar un segundo suelto [24 oro]: **+2 de suerte**. Compras un segundo suelto. Nunca sabes cuándo te hará falta, y justo por eso funciona.
- Seguir el camino: **nada**. El reloj vuelve a cerrar la tapa. Las chicharras se callan.

### 128. La prisión de los minutos (`minute_prison`)

Etapa 1: Ahí están, los sesenta. En celdas del tamaño de un puño, caminando en círculos, porque un minuto no sabe hacer otra cosa. Los han ido pillando uno a uno: por vagancia, por escándalo, por pasarse. El alcaide es puntualísimo. Acepta fianzas, por lo legal, aunque si prefieres olvidarte del asunto tiene presupuesto para indemnizar a los afectados. Uno de los minutos ha pegado la cara a la reja y te hace señas.

«El treinta y siete es reincidente. Siempre quiere durar más.»

- Comprar la libertad de los minutos [38 oro]: **nada**. Pagas, y salen en tropel, y se atropellan, y se te suben encima. Juntos otra vez, señalan todos al mismo sitio: abajo, donde algo ha dejado de latir. Marca: `minutes_freed` → `clock_heart`.
- Cambiar la promesa por una indemnización: **+150 de oro**. Firmas la renuncia. El alcaide te paga y apaga la luz. A oscuras, sesenta pasitos siguen dando vueltas.
- Seguir el camino: **nada**. Consultas la hora, por reflejo. En todas las celdas se paran a la vez.

### 129. El corazón del reloj (`clock_heart`)

Etapa 1: El corazón del reloj de la mazmorra es del tamaño de una casa y se ha parado. No está roto: se le ha olvidado cómo empieza una hora. Sabe alargar una vieja, estirarla, hacerla durar meses, y por eso aquí abajo siempre es la misma noche. El relojero le ha hablado, le ha gritado, le ha leído calendarios. Tus sesenta minutos se asoman al bolsillo, se miran entre ellos, y luego te miran a ti.

«No necesita cuerda. Necesita a alguien que todavía tenga mañana.»

- Cederle un poco de tu tiempo vital [6 vida máxima]: **nada**. Pones la mano sobre el metal y le das unos cuantos de los tuyos, de los de más adelante. Se estremece. Tic. Un silencio horrible. Tac. Marca: `clock_restarted` → `dawn_debt`.
- Vender sus engranajes: **+250 de oro**. Vendes los engranajes sueltos. Los que quedan se acomodan. Seguirá siendo de noche; ya estabas acostumbrándote.
- Seguir el camino: **nada**. Apoyas la oreja. Dentro, muy al fondo, alguien ensaya el número uno.

### 130. La deuda del amanecer (`dawn_debt`)

Etapa 1: Devuelves la hora. Entera. La pones en el suelo y los sesenta minutos se colocan en fila, muy formales, y pasan, uno detrás de otro, como no habían pasado nunca. Y al terminar el último, por el fondo del corredor, donde no hay ventana ni cielo ni ninguna razón para ello, empieza a haber luz. Amanece. En la mazmorra. Los monstruos salen a la puerta, despeinados, a mirarlo.

«Se me había olvidado que era así. Naranja. ¡Era naranja!»

- Recuperar el tiempo con vida: **+45 de vida, +14 de vida máxima**. El reloj te devuelve en vida todo lo que no gastaste huyendo. Resulta que era muchísimo.
- Aprender de las horas que no viviste: **+180 de oro, +5 de suerte, mejoras una carta que eliges**. Te enseña las horas que no viviste, todas, y lo que habrías aprendido en cada una. Elige qué te quedas.
- Quedarte con el primer latido [20 vida]: **reliquia `clock_heart`**. El primero, el que le diste tú. Sigue acelerándose. Mientras dure una pelea, dice el relojero, se te oirá cada vez más.
- Seguir el camino: **nada**. Lo miras hasta que es de día del todo. Después, sin prisa por primera vez, bajas.

### 131. La piedra que recuerda (`stone_memory`)

Etapa 1: Un guijarro te llama por tu nombre. No el que usas: el de antes, el que te iban a poner. Está en medio del camino, redondo, gris, idéntico a todos los demás, y habla con la voz de quien se despierta de la siesta. Ha soñado contigo. Ha soñado también con otras piedras que soñaban lo mismo, y con una muy grande en la que encajan todas. No sabe dónde está. Abajo. Pesa hacia abajo.

«¿Ya eres mayor? Qué rápido. Yo cerré un momento los ojos.»

- Llevar la piedra contigo: **nada**. Te lo metes en el bolsillo. Está tibio, y de vez en cuando murmura. No siempre sobre ti, pero casi siempre. Marca: `stone_memory_kept` → `memory_quarry`.
- Venderla como pisapapeles: **+65 de oro**. Lo vendes como pisapapeles a un señor muy serio. Al darte la vuelta le oyes decir: «¿Cómo me has llamado?».
- Seguir el camino: **nada**. «Bueno», bosteza. «Pasa luego.» Para una piedra, luego son mil años.

### 132. La cantera de los recuerdos (`memory_quarry`)

Etapa 1: Los canteros no sacan mármol: sacan recuerdos. Los arrancan de un muro que late despacio, los cepillan y los apilan con una etiqueta. «Lluvia, larga.» «Primer pájaro.» «Peso de alguien dormido.» En lo alto del muro hay un rostro inmenso a medio excavar, con los ojos cerrados y un hueco justo en la frente. El guijarro se ha puesto a temblar en tu bolsillo. Tiene exactamente esa forma.

«Cuidado con ese. Es de cuando no había nadie. Es el más pesado.»

- Pagar para reconstruir el rostro [35 oro]: **nada**. Pagas los andamios y a tres hombres con cincel. El guijarro entra en su sitio con un clic suavísimo. El rostro frunce el ceño, como quien está a punto de acordarse. Marca: `mountain_face_restored` → `sleeping_mountain`.
- Cambiar la piedra por otra menos pesada: **+28 de vida**. Cambias el guijarro por un canto liso que no dice nada. Descansas mejor. Descansas muchísimo mejor. Es eso lo que inquieta.
- Seguir el camino: **nada**. El rostro no abre los ojos, pero cuando te vas, el guijarro canturrea en su idioma y el muro le sigue.

### 133. La montaña dormida (`sleeping_mountain`)

Etapa 1: La montaña cabe en una cámara. Se plegó para dormir, hace tanto que encima le crecieron países, y sueña con el cielo, porque le gustaba tocarlo. Su rostro ya está completo. Reconoce el guijarro, reconoce tu olor, pero no consigue despertar: ha dormido tan hondo que no se encuentra el pulso. Del sueño le caen monedas, una cada tanto, de cuando los hombres dejaban ofrendas en la cumbre.

«Mmm. Cinco minutitos. Cinco minutitos más.»

- Prestar tu pulso a la piedra [16 vida]: **nada**. Pones la muñeca en la suya, que es un barranco, y aguantas. Late tan lento que casi te detiene. Y de golpe la cámara entera respira. «Ya voy», dice la montaña. «Ya voy. Espérame abajo.» Marca: `mountain_awakened` → `mountain_verdict`.
- Recoger las monedas de sus sueños: **+210 de oro**. Recoges las ofrendas sin hacer ruido. Se da la vuelta en sueños y, tres pisos más arriba, se cae un reino.
- Seguir el camino: **nada**. La arropas con un poco de grava. Sonríe. Hay un corrimiento de tierras.

### 134. El veredicto de la montaña (`mountain_verdict`)

Etapa 1: Ha abierto los ojos. Son dos lagos. Se ha puesto en pie con muchísimo cuidado, para no tirar nada, y ha bajado a buscarte. No ofrece tesoros, explica: lo que tiene valor en una montaña es que no se va. Ha visto pasar a todo el mundo. Tú eres la primera persona que se paró a recoger una piedra, y ella, que no tiene prisa ninguna, ha pensado en el modo de agradecértelo durante todo el camino.

«PUEDO DARTE PESO. O FILO. O UN DIENTE. TENGO MUCHOS.»

- Aceptar la paciencia de la piedra: **+38 de vida, +12 de vida máxima**. Peso, entonces. Te apoya un dedo en la frente. A partir de hoy los golpes tendrán que pedirte permiso.
- Aceptar el filo del recuerdo: **+6 de suerte, mejoras una carta que eliges**. Filo. Te cuenta cómo parte la piedra el hielo: esperando dentro. No se te olvidará nunca.
- Aceptar el diente: **reliquia `mountain_tooth`**. Se lo quita con dos dedos y se desprende un acantilado. «LO QUE TE PROTEJA, QUE TAMBIÉN MUERDA», dice.
- Seguir el camino: **nada**. Le das las gracias. Tarda un rato en contestar. Un siglo, calculas; y será «de nada».

### 135. El huevo de cobre (`copper_egg`)

Etapa 1: Toc, toc, toc. El huevo es de cobre y golpea desde dentro con mucha educación. Está atornillado, no puesto. Alrededor del ecuador lleva grabada una dirección, la de una incubadora que ya no sale en ningún plano, y debajo, en letra más pequeña: «No agitar. No abrir. Hablarle». Te arrodillas, por probar, y le dices hola. Los golpes se detienen. Después contesta, más deprisa: toc, toc-toc, toc.

- Llevar el huevo a la incubadora: **nada**. Lo envuelves en la capa y echas a andar. A las diez salas golpea al ritmo de tus pasos. A las veinte, si te paras, protesta. Marca: `copper_egg_carried` → `brass_incubator`.
- Venderlo por su metal: **+38 de oro**. Lo vendes a peso. En la balanza sigue contestando a todo el que habla cerca.
- Seguir el camino: **nada**. Le dices adiós. Toc. Muy bajito. Toc.

### 136. La incubadora de latón (`brass_incubator`)

Etapa 1: La incubadora es una habitación pequeña, forrada de latón, llena de tictacs. La cuidadora se ajusta los lentes, ausculta el huevo y se le escapa una sonrisa. Ahí dentro, explica, todavía no hay nada decidido: hay ganas. Si le das calor, saldrá un pájaro. Si le das monedas, saldrá una campana. No hay respuesta buena. Los dos te querrán, cada cual a su modo: uno haciendo ruido y la otra dejando de hacerlo.

«Se ha acostumbrado a tus pasos. Mira, mira: si te mueves, se gira.»

- Ofrecer calor para que nazca un pájaro [6 vida]: **nada**. Lo abrazas hasta que el cobre quema. Dentro algo se despereza, choca con la cáscara, dice «pi», se asusta de haberlo dicho y lo repite. Marca: `copper_chick_chosen` → `clockwork_chick`.
- Ofrecer monedas para que nazca una campana [24 oro]: **nada**. Las echas por la ranura una a una. Dentro, el metal se vuelve hueco, redondo, y suena una nota tan limpia que nadie se atreve a hablar. Marca: `copper_bell_chosen` → `silent_bell`.
- Seguir el camino: **nada**. Lo dejas en su nido de tornillos. La cuidadora le explicará, dice, que a veces la gente tiene que bajar.

### 137. El polluelo de cuerda (`clockwork_chick`)

Etapa 1: Algo cae del techo, choca contra una columna, pide perdón a la columna y corre hacia ti con las dos patas a la vez. Es de latón. Ha crecido muchísimo, es decir, ahora mide un palmo. Te ha buscado por tres pisos preguntando a todo el mundo por unos pasos así, y así, y los imita: son los tuyos. Lleva en el pico una piececita brillante que ha pulido él mismo y no sabe si dártela ya o esperar.

«¡Pi! ¡PI! ¡Pi-pi, toc, toc-toc, toc!»

- Aceptar su pequeño regalo: **+18 de vida, +6 de vida máxima**. Te la mete él mismo en el pecho, por donde cree que hace falta. Y sí: algo que llevaba tiempo cojeando dentro echa a andar.
- Aprender el movimiento de sus alas: **+45 de oro, mejoras una carta que eliges**. Bate las alas para que lo veas. No vuela. Pero hay en el movimiento un truco de muelles tan bueno que te lo aprendes entero.
- Llevártelo contigo: **reliquia `brass_chick`**. Da tres vueltas sobre tu hombro, como los perros, y se instala. No sabe pelear. Nadie se ha atrevido a decírselo, y a los enemigos menos.
- Seguir el camino: **nada**. Le dices que ahora no puedes. Asiente muy serio. Cuando miras atrás te está siguiendo a veinte pasos, disimulando.

### 138. La campana sin sonido (`silent_bell`)

Etapa 1: La campana que nació del huevo ha crecido y se ha buscado una torre. Se balancea sola, muy contenta de verte, y no hace el menor ruido. Pero todo lo de alrededor se calla con ella: el goteo, el viento, tu propia respiración. Y cada vez que vibra, a alguien, en algún lugar, se le cae una moneda del bolsillo y va a parar aquí. Se ha juntado un buen montón. No se le ocurría qué más regalarte.

- Dejarla sonar una vez para ti: **+180 de oro**. Un último toque en tu honor. No oyes nada. Llueven monedas durante medio minuto y, en el piso de arriba, un montón de gente se palpa los bolsillos.
- Escuchar lo que calla: **+12 de vida, +4 de suerte**. Escuchas lo que calla. Es una cosa muy sencilla. Se te queda en la cara una calma que da suerte.
- Pedirle un cascabel: **reliquia `mute_bell`**. Se sacude hasta soltar uno, su hijo mayor. Cuando alguien caiga ante ti, no sonará, y los demás sentirán que el silencio se les echa encima.
- Seguir el camino: **nada**. Le pones la mano en el bronce. Vibra largo rato, sin sonido. Es exactamente así como suena echar de menos.

### 139. El nombre robado (`stolen_name`)

Etapa 1: La placa está en el suelo y dice tu nombre antes de que llegues a leerlo. Luego dice otro. Luego se disculpa: no es por ti, es que lleva tanto tiempo sin dueño que prueba con todos. A unos pasos, alguien camina en círculos preguntando a las paredes si lo conocen. No tiene rostro, o lo tiene muy borrado, como las monedas viejas. Saluda con la mano a quien no debe y espera, por si acaso.

«Perdona, ¿tú sabes quién soy? No pasa nada si no. Solo pregunto.»

- Prometer devolver el nombre: **nada**. Le prometes que volverás con su nombre. «Qué bien», dice. «¿El de quién?» La placa, en tu mano, señala hacia abajo, a donde guardan los perdidos. Marca: `stolen_name_kept` → `name_registry`.
- Vender la placa sin leer el reverso: **+48 de oro**. La vendes sin darle la vuelta. En el reverso ponía «si me encuentras».
- Seguir el camino: **nada**. Le dices que se parece a alguien. Le dura la alegría todo el pasillo.

### 140. El registro de las identidades (`name_registry`)

Etapa 1: El registro tiene un cajón para cada nombre perdido, y los cajones susurran. La funcionaria localiza el tuyo, el de la placa, sin mirar. Hay un pequeño problema: es un buen nombre. Es un nombre de reyes. Hay una corona vacante, ahí, sobre el cojín, que lo aceptaría esta misma tarde, y la corona no pregunta de quién era antes. Un nombre solo puede usarse una vez. Ella deja los dos formularios delante de ti y mira por la ventana.

«Yo no opino. Solo archivo. Pero archivo con mucha intención.»

- Pagar para devolver el nombre [28 oro]: **nada**. Firmas la devolución. La funcionaria, que no opina, se suena la nariz, y manda un aviso a alguien que lleva años sin recibir ninguno. Marca: `name_return_chosen` → `returned_name`.
- Reclamar la corona a tu nombre [8 vida]: **nada**. Pones la mano sobre la corona y te la muerde. Comprueba la sangre. Piensa. Con tu voz, dentro de tu cabeza, dice el nombre de otro, y suena estupendamente. Marca: `name_crown_chosen` → `borrowed_crown`.
- Seguir el camino: **nada**. Empujas el cajón. «Hasta mañana», dice el nombre. A todos les dice lo mismo.

### 141. La persona que vuelve a llamarse (`returned_name`)

Etapa 1: Lo pronuncias. Una sola vez, bien claro. Y es como mirar un cuadro mientras lo limpian: aparecen las cejas, la nariz rota de un partido, una sonrisa torcida; aparece una persona entera, que se toca la cara y dice «ah». Luego se echa a reír. Luego se acuerda de todo de golpe, también de lo malo, y te agarra del brazo hasta que pasa. Y luego se acuerda de dónde lo había escondido.

«¡Me llamo…! ¡ME LLAMO! Espera, dilo tú otra vez. Es que me gusta cómo lo dices.»

- Aceptar parte de sus ahorros: **+170 de oro, eliges 1 de 3 cartas de 4★ o más**. Bajo la tercera losa: sus ahorros y las técnicas de cuando era alguien. «Media para cada uno», decide. Elige la tuya.
- Pedir que recuerde una bendición: **+5 de vida máxima, +3 de suerte**. Se acuerda también de una bendición de su abuela. Empieza mal, vuelve a empezar. Al terminar hay dos pares de ojos rojos y un pecho más ancho.
- Pedirle que diga el tuyo: **reliquia `true_name`**. Se queda pensando y lo dice despacio, como quien coloca algo en su sitio. Nunca lo habías oído así. Desde ahora entrarás en cada pelea sabiendo quién eres.
- Seguir el camino: **nada**. Te vas mientras se lo repite a un arbusto, a una estatua, a un pájaro. El pájaro parece impresionado.

### 142. La corona de un nombre prestado (`borrowed_crown`)

Etapa 1: La corona te llama por el nombre que tomaste y todo el salón se pone en pie. Hay cortesanos, hay trompetas, hay un trono frío que se ajusta solo a tu espalda. Es muy fácil. Todos lo dicen: qué fácil, qué natural, como si hubieras nacido con él. En la última fila, alguien sin rostro aplaude también, con muchas ganas, sin saber a quién. La corona te sugiere que firmes algo.

«Una ley. La que quieras. Se cumplirá. Es lo único que sé hacer.»

- Promulgar una técnica: **+4 de suerte, mejoras una carta que eliges**. Decretas que cierto golpe tuyo acierta. Se redacta, se sella, se cuelga en la puerta. Es ley.
- Vender el derecho al trono: **+280 de oro**. Vendes el derecho al trono al primer duque que pasa. La corona, que ya se había encariñado contigo, cambia de nombre sin mirar atrás.
- Abdicar y exigir el tesoro real [6 vida máxima]: **eliges 1 de 3 cartas de 5★ o más**. «Nadie había abdicado nunca con tan buenos modales.» La corona te descuenta el nombre, con un trocito de ti pegado, y manda abrir la cámara.
- Seguir el camino: **nada**. Dejas la corona en el cojín. El nombre se te queda en la lengua un rato, como el sabor de algo que no era tuyo.

### 143. El mapa de la cartógrafa ciega (`blind_map`)

Etapa 1: La cartógrafa no ve y sus mapas son los mejores que existen, porque no se cree nada. Mide con cuerda, con pasos, con el eco. Pero en este se ha quedado atascada: en el mismo punto exacto le salen dos sitios. En uno hay un refugio. En el otro, un tesoro. Los dos no caben. Uno de los dos miente, y ella ya no tiene piernas para bajar a preguntarle a la única brújula que lo sabría.

«Pasa el dedo por aquí. ¿Lo notas? El papel está nervioso.»

- Llevar el mapa hasta la brújula: **nada**. Te lo enrolla, te lo ata con un nudo suyo y te hace repetir las indicaciones hasta que las dice contigo. En tu mochila, los dos destinos siguen discutiendo. Marca: `blind_map_kept` → `compass_trial`.
- Comprar solo el margen ilustrado [8 oro]: **+1 de suerte**. Le compras el margen, con sus ballenas y sus vientos soplones. Uno de los vientos te guiña un ojo. Será a favor.
- Seguir el camino: **nada**. «No importa», dice. «Ya se decidirá solo.» Le pone un peso encima, para que no se vuele ninguno.

### 144. La prueba de la brújula (`compass_trial`)

Etapa 1: La brújula está en lo alto de una piedra y tiene dos agujas que no se hablan. Una señala un refugio que existe. La otra señala un tesoro que existe solo mientras alguien crea en él, y tiembla, porque sabe que sostenerlo cuesta. El mapa se desenrolla solo. Los dos destinos laten en el mismo punto. Hay que elegir en cuál crees, y la brújula, que es muy recta, te avisa: lo que elijas será lo que haya.

- Elegir el norte verdadero [18 oro]: **nada**. Crees en el sitio aburrido y verdadero. La otra aguja suspira y se apaga. En el papel, junto al refugio, aparece dibujada una chimenea con humo. Marca: `true_north_chosen` → `true_north`.
- Elegir el tesoro imposible [6 vida]: **nada**. Crees en el tesoro con todas tus fuerzas y una gota de sangre, que es como se cree en estas cosas. En el papel, el refugio se borra. El oro brilla tanto que calienta. Marca: `treasure_lie_chosen` → `treasure_lie`.
- Seguir el camino: **nada**. Enrollas el mapa. Las agujas vuelven a darse la espalda.

### 145. El refugio del norte verdadero (`true_north`)

Etapa 1: Está exactamente donde dijo. Una puerta que cierra, una chimenea, dos camas hechas, una mesa puesta para alguien que no fuera desconfiado. El guardián se marchó hace años, pero dejó leña cortada, un manual muy usado y una nota: «Pasa, pasa. Sabía que vendrías». Pone eso. No pone a quién. Afuera, la nieve empieza a caer, y es la primera vez, en todo el descenso, que se oye desde dentro.

- Descansar sin prisa: **+36 de vida, +5 de vida máxima**. Duermes. Eso es todo. Duermes hasta que se te acaba el sueño, y al despertar todavía hay brasas.
- Estudiar el manual del guardián: **+2 de suerte, mejoras una carta que eliges**. El manual es de quien vivió cuarenta años en un cruce de caminos y no perdió un solo combate. Los comentarios al margen son mejores aún.
- Descolgar la aguja de la puerta: **reliquia `north_needle`**. Es la que falta en la brújula, y la dejó aquí para quien llegara. No señala el norte: te señala a ti, y con eso basta para no perder el equilibrio.
- Seguir el camino: **nada**. Echas un leño para quien venga y cierras bien. Has dejado una nota. Pone: «Pasa, pasa».

### 146. El tesoro de la mentira (`treasure_lie`)

Etapa 1: El cofre existe porque lo estás mirando. Es magnífico, es absurdo, rebosa oro hasta las rodillas, y en cuanto apartas la vista lo oyes dudar. Las monedas de los bordes ya empiezan a olvidar de qué son. Tienes el tiempo que aguantes sin parpadear, y te lloran los ojos. Dentro de la mentira, muy al fondo, hay una más pequeña, casi una broma, hecha un ovillo. Esa parece llevarse bien consigo misma.

«Soy de verdad. Soy de verdad. Soy de verdad. ¿A que sí?»

- Agarrar las monedas sin parpadear (70% éxito): **+290 de oro**. Coges a dos manos, sin pestañear, llorando a mares. Sales por la puerta con los ojos como platos y el oro, de puro convencido, se queda siendo oro. Si falla, **−12 de vida**. Parpadeas. Un parpadeo pequeñísimo. El oro recuerda que era cristal y se rompe todo a la vez.
- Conservar una mentira pequeña: **+4 de suerte**. Metes en el bolsillo la mentira pequeña: «Hoy todo sale bien». No es verdad. Casi nunca se nota.
- Creértelo del todo [20 vida]: **eliges 1 de 3 cartas de 5★ o más**. Cierras los ojos y sigues viéndolo. Eso no se lo esperaba nadie, y menos el cofre. Cuando los abres quedan tres cartas en el fondo, verdaderas de pura fe.
- Seguir el camino: **nada**. Te das la vuelta. A tu espalda, algo enorme y dorado deja de fingir y se echa a dormir.

### 147. La sombra huérfana (`orphan_shadow`)

Etapa 1: Una sombra pequeña prueba a seguirte. No se le da bien: se te adelanta, se tropieza con la tuya, pide perdón encogiéndose. No tiene cuerpo. Lo tuvo, se despistó un momento, y al volver la cabeza ya no estaba. Ha intentado pegarse a una farola, a un perro, a una señora que gritó. Señala con el brazo hacia abajo, donde hay un tribunal para estos casos. No le dejan entrar sin acompañante.

«(Se señala. Te señala. Junta las dos manos.)»

- Acompañar a la sombra: **nada**. Le ofreces el hueco que queda a tu izquierda. Tarda un poco en tomarle el paso. A la tercera sala ya da saltitos cuando los das tú. Marca: `orphan_shadow_kept` → `shadow_trial`.
- Comprar una vela para despedirla [16 oro]: **+15 de vida**. Le compras una vela para que no se despida a oscuras. Se sienta delante, muy recta, y la mira hasta que se consume. A ti te descansa verla.
- Seguir el camino: **nada**. Aprietas el paso. Al volverte no hay ninguna sombra. Ni siquiera la tuya, durante un segundo: se había quedado con ella.

### 148. El tribunal de las sombras (`shadow_trial`)

Etapa 1: El tribunal son doce sombras altísimas y ninguna luz. La pequeña se esconde detrás de tu pierna. Hay dos posibilidades, dictaminan sin mover los labios que no tienen: buscar el cuerpo que la perdió, que es caro y puede que no la quiera; o declararla heredera de una noche sin dueño que hay por ahí, una noche entera, con sus estrellas, para ella sola. Entonces se inclinan los doce y se lo preguntan a ti.

«¿Quién habla por la menor?»

- Financiar la búsqueda de su cuerpo [32 oro]: **nada**. Pagas la búsqueda. Doce sombras salen a la vez por debajo de la puerta. Vuelven con una dirección: hay alguien que lleva años sin atreverse a salir de día. Marca: `shadow_reunion_chosen` → `shadow_reunion`.
- Apadrinar su corona de oscuridad [4 vida máxima]: **nada**. Hablas por ella. Tu pulso avala la corona, y te lo quitan de donde se quitan estas cosas. La pequeña te mira. Mira a los doce. Se pone, muy despacio, derecha. Marca: `shadow_crown_chosen` → `shadow_crown`.
- Seguir el camino: **nada**. «Se aplaza», dicen. La pequeña te sigue hasta la puerta y se queda en el umbral, justo donde acaba la luz.

### 149. El abrazo de dos siluetas (`shadow_reunion`)

Etapa 1: Él está sentado de espaldas a la ventana, como cada día. La pequeña se queda quieta. Ha crecido, él también, ya no tienen la misma forma. Pasa un rato terrible. Entonces él levanta una mano, por probar; y la sombra, en la pared, levanta la suya. Un poco tarde. Un poco torcida. Él la baja. Ella la baja. Se ríe él, y a ella se le mueven los hombros. No los mires demasiado, que es suyo.

«Pensé que se había ido por algo que hice.»

- Aceptar un refugio junto a ambos: **+32 de vida, +7 de vida máxima**. Te hacen sitio en el banco. Al sol se está bien. Hay sombra justa para tres.
- Aceptar su pequeño legado: **+160 de oro**. Guardaba, en un tarro, algo de dinero para el día que ella volviera. «Pues ya está», dice, y te lo da entero, y la suerte también.
- Quedarte con el trozo que sobra: **reliquia `little_shadow`**. Como ha crecido, le sobra un poco por los bordes. Ella misma lo recorta y te lo cose al talón. Es pequeño, es fiel y pega cuando pegas.
- Seguir el camino: **nada**. Te vas por el lado de la luz. Al cruzar la puerta, en la pared, dos manos te dicen adiós.

### 150. La reina de la noche pequeña (`shadow_crown`)

Etapa 1: Su noche mide lo que un dormitorio y tiene de todo: luna, grillos, un poco de frío para que apetezca la manta. La gobierna muy bien. Han venido a vivir a ella los que no tenían otra: un sonámbulo, dos lechuzas, todas las sombras que se despistaron. Cuando te ve en la puerta baja del trono corriendo, se acuerda de que es reina, frena, y termina de llegar despacio, con la barbilla alta. Le tiembla.

«Te reconozco. Fuiste la primera persona que me dejó un hueco.»

- Pedir la memoria de su ascenso: **+5 de suerte, mejoras una carta que eliges**. Te cuenta cómo se hace para ser alguien cuando no había nadie. Es, bien mirado, la técnica más difícil que te han enseñado.
- Pedir que proteja tu latido: **+25 de vida, +11 de vida máxima**. Ordena a la noche que cuide de tu corazón. Se te apaga el ruido del pecho, y en su lugar hay grillos.
- Jurarle lealtad [7 vida máxima]: **reliquia `night_crown`**. Te arrodillas y ella se ríe por primera vez, y se le cae la corona, y te la pone a ti. Hay otra, dice. Hay muchas. Es de noche: hay las que quieras.
- Seguir el camino: **nada**. Le haces una reverencia. Ella te la devuelve y luego, cuando cree que no miras, te imita los andares.

### 151. El paragüero (`umbrella_stand`)

Etapa 1: Llueve dentro de la mazmorra, y solo en este pasillo. En la esquina hay un paragüero con un único paraguas, lleno de parches de colores distintos, y una nota atada al mango: «Es de todos. Devuélvelo cuando pare». Miras hacia arriba. No tiene pinta de que vaya a parar nunca.

- Llevarte el paraguas [9 vida]: **reliquia `patched_umbrella`**. Sales a la lluvia a buscarlo y descubres que no es agua: son agujas finísimas. Vuelves empapada/o de pinchazos, pero el paraguas se abre con un aplauso.
- Remendar uno de sus parches: **+12 de vida**. Coses el agujero más grande con hilo de tu capa. Esperas debajo a que se seque, y ese rato sin hacer nada te sienta mejor que dormir.
- Correr entre las gotas: **nada**. Corres. Detrás de ti el paraguas se cierra solo, con la dignidad de quien está acostumbrado a esperar.

### 152. La tienda de guantes izquierdos (`left_glove_shop`)

Etapa 1: Cuatrocientos guantes cuelgan del techo como murciélagos dormidos, y todos son de la mano izquierda. El tendero, manco de la derecha, no ve dónde está el problema. Lleva once años sin una queja: quien pierde una mano por aquí suele perder siempre la misma, y sale muy contento con un solo guante a mitad de precio.

«¿Izquierda o izquierda?»

- Comprar uno forrado de lana [25 oro]: **+20 de vida**. Te lo pones y la mano deja de doler. Luego deja de doler el brazo. Luego recuerdas que no sabías que te dolía.
- Venderle tu guante derecho: **+40 de oro**. Lo sostiene como quien ve el mar por primera vez. Te paga sin regatear y lo cuelga aparte, bajo una campana de cristal.
- Decir que eres zurda/o: **nada**. Se le ilumina la cara. Se le apaga cuando entiende que era una excusa para irte.

### 153. La fila (`queue_for_nothing`)

Etapa 1: Diecisiete personas esperan en fila india delante de una pared. Nadie sabe para qué es la fila, pero todos coinciden en que avanza. El último te hace un hueco con amabilidad. El primero lleva tanto tiempo aquí que le ha crecido musgo en los hombros, y aun así, cuando te mira, lo hace con un poco de envidia: tú todavía crees que puedes marcharte.

«Si pierdes el turno, tienes que volver a empezar.»

- Vender tu lugar en la fila: **+45 de oro**. Un recién llegado te paga por estar un puesto más cerca de la pared. Se dan la mano, felices los dos, y ninguno sabe por qué.
- Colarte hasta la pared (55% éxito): **eliges 1 de 3 cartas de 3★ o más**. Tocas la piedra y la piedra cede: era una puerta. Detrás hay un estante con lo que esperaban todos, y nadie te sigue porque todavía no es su turno. Si falla, **−10 de vida**. Diecisiete codos te devuelven al final, uno por uno y por orden de llegada.
- No esperar: **nada**. Te vas. La fila avanza un puesto, y alguien, emocionado, empieza a llorar.

### 154. La jaula de las palomas mensajeras (`pigeon_tribunal`)

Etapa 1: Las palomas del castillo llevan treinta años sin cartas que repartir y se han aficionado a leerlas. En la pared de la jaula han clavado las mejores: amenazas, recetas, una declaración de amor con faltas de ortografía. Un cuervo hace de cartero suplente y te mira la bolsa con esperanza. ¿No llevarás nada escrito?

«Aunque sea la lista de la compra.»

- Escribirles una carta larga: **+2 de suerte**. Les cuentas tu viaje desde el principio. A mitad de la segunda página hay un silencio de cuarenta palomas conteniendo el aliento. Te meten una pluma blanca en el pelo, para la suerte.
- Robar el anillo de una pata [4 vida]: **+55 de oro**. El anillo es de oro y el pico también. Te llevas las dos cosas: una en el bolsillo y la otra en la mano.
- Cerrar bien la jaula: **nada**. Se ofenden. No están encerradas: están en su despacho.

### 155. El charco que tiene luna (`puddle_moon`)

Etapa 1: En medio del patio cubierto hay un charco, y en el charco, una luna. Miras al techo: piedra. Miras el charco: luna, un poco menguante, con su halo y todo. Cuando metes un dedo la imagen tiembla y, muy arriba, detrás de toneladas de roca, algo enorme se queja en voz baja, como quien nota un dedo frío en la nuca.

- Beberte la luna [6 vida]: **+4 de vida máxima**. Sabe a leche y a campana. Durante un rato caminas a oscuras sin tropezar, y luego dejas de notarlo, que es la forma que tienen las cosas de volverse tuyas.
- Pedirle un favor en voz baja: **+3 de suerte**. «Bueno», dice el charco, después de pensarlo. No aclara qué favor ha entendido.
- Taparlo para que no se congele: **nada**. Dejas una tabla encima. Por la rendija sale un hilo de luz que te acompaña hasta la puerta.

### 156. La ermitaña de la miel negra (`honey_hermit`)

Etapa 1: Vive con sus abejas en un hueco del muro y hace una miel negra como tinta. Las abejas son viejas y vuelan despacio; ella también. Dice que la miel buena calma, y que la suya calma demasiado: su última visita probó una cucharada hace seis años y ahí sigue, sentada en el rincón, con una sonrisa y una telaraña en el sombrero.

«Para ti, una gota. Para tus enemigos, el tarro entero.»

- Llevarte un tarro [70 oro]: **reliquia `honey_jar`**. Lo envuelve en tres trapos y un consejo: no te chupes los dedos. Todo lo que respire cerca de la tapa se va a sentir un poco cansado.
- Probar una gota: **+16 de vida**. El mundo se vuelve blando por las esquinas. Cuando reaccionas ha pasado media hora, te han trenzado el pelo y no te duele nada.
- Meter la mano en la colmena [7 vida]: **+70 de oro**. Las abejas pican despacio, pero pican todas. Entre los panales, alguien escondió sus ahorros pensando que nadie sería tan bruto.
- Dejarla con sus abejas: **nada**. «Vuelve cuando no puedas dormir», dice. No sabes si es una invitación.

### 157. El peón que siguió andando (`pawn_who_walked`)

Etapa 1: Dos esqueletos juegan al ajedrez desde antes de morirse. La partida se atascó hace un siglo, porque un peón blanco llegó al final del tablero y, en vez de coronarse, siguió caminando: bajó de la mesa, cruzó la sala y ahora vive debajo de un armario. Los jugadores no se atreven a mirar. Sin él no hay partida, y sin partida no hay motivo para seguir aquí.

«Dile que… dile que nos equivocamos de color.»

- Convencer al peón de que venga contigo [10 vida]: **reliquia `chess_pawn`**. Meter el brazo bajo un armario centenario tiene su precio. El peón te escucha, asiente y se te sube al hombro. Quiere ver qué hay al otro lado del tablero.
- Ocupar su casilla un rato: **eliges 1 de 3 cartas de 2★ o más**. Te mueven dos veces y te comen una. Los esqueletos ríen por primera vez en décadas y te regalan una jugada que tenían guardada.
- Volcar el rey sin querer: **nada**. «Tablas», dicen los dos a la vez, aliviadísimos, y vuelven a colocar las piezas.

### 158. El fantasma del calcetín (`sock_ghost`)

Etapa 1: Aparece un fantasma con cadenas, un aullido estupendo y un solo calcetín. Interrumpe el aullido a la mitad. Explica que murió poniéndose el otro, que así no se puede asustar a nadie con seriedad y que lleva generaciones buscándolo en este mismo cesto. En el cesto hay cientos de calcetines. Ninguno hace pareja con ninguno.

«Era gris. Gris como… bueno, como ese no.»

- Regalarle uno de los tuyos: **+2 de suerte**. No hace juego. Se lo pone, da dos pasos, se mira los pies y se echa a llorar de la manera más silenciosa que has visto. Al desaparecer deja el aire templado.
- Ordenar el cesto por parejas: **+35 de oro**. Tardas una hora y no hay ni una pareja. Pero en el fondo, dentro de un calcetín infantil, alguien guardaba sus monedas.
- Asustarte por cortesía: **nada**. Das un grito bastante convincente. Él te hace una reverencia profunda, de profesional a público.

### 159. La moneda de dos caras (`two_headed_coin`)

Etapa 1: Una rata con chaleco lanza una moneda al aire y la recoge sin mirar. Siempre sale cara. Te enseña los dos lados: cara y cara. No es trampa, dice, es sinceridad. Ella la tira, y tú apuestas a que esta vez saldrá cruz. Alrededor se ha juntado un corro de ratas que ya han visto a mucha gente apostar por la cruz, y aplauden igual cada vez.

«Algún día saldrá. Yo quiero estar delante.»

- Apostar por la cruz [15 oro] (30% éxito): **+90 de oro**. La moneda cae de canto, rueda, tropieza con un hueso y se queda de pie. Nadie respira. Luego cae hacia atrás y enseña una cruz que no estaba. La rata te abraza. Si falla, **nada**. Cara. El corro aplaude con cariño: nadie se lo tomará en cuenta.
- Apostar por la cara: **+20 de oro**. «Bah», dice la rata, y te paga lo justo. El corro se dispersa. Eres la primera persona aburrida del día.
- Guardar tu dinero: **nada**. La moneda sigue subiendo y bajando a tu espalda: cara, cara, cara, cara.

### 160. La cuna que se mece sola (`rocking_cradle`)

Etapa 1: La cuna se mece sin que nadie la toque. Dentro no hay un niño: hay un nido de llaves, trapos y botones, cuidadosamente arropado. En el respaldo alguien fue tallando rayitas, una por noche. Son tantas que las últimas ya dan la vuelta y pisan a las primeras. Cuando dejas de mirarla, la cuna se para. Cuando vuelves a mirar, disimula.

- Mecerla tú un rato: **+14 de vida**. El vaivén te encuentra el pulso y lo pone en orden. Descubres que estabas tarareando una canción que nadie te ha enseñado.
- Llevarte los botones de plata [5 vida]: **+60 de oro**. Uno por uno. Con cada botón, la cuna se mece un poco más deprisa. Con el último, te muerde.
- Tallar una rayita más: **nada**. Hoy también cuenta. La cuna da dos vaivenes cortos, que podrían ser las gracias.

### 161. La araña que borda (`spider_embroiderer`)

Etapa 1: Las demás arañas de su especie tejen trampas. Esta borda. Lleva media vida con un telón enorme en el que ha ido poniendo a todos los que pasaron por aquí: el herrero que cantaba, la ladrona que volvió a devolver una cuchara, un perro. Al final del telón hay un trozo de tela sin bordar, a tu altura, y la silueta ya está marcada con tiza.

«No te muevas. Te estoy sacando el lado bueno.»

- Posar para ella: **+3 de suerte**. Tardas lo que tarda una vela. Al terminar te enseña el resultado: sales más valiente de lo que recuerdas. Decides creer al telón.
- Pedirle que te remiende [30 oro]: **+24 de vida**. Sus patas trabajan tan deprisa que solo oyes un siseo. Te queda una costura preciosa en el costado, con iniciales y todo.
- Cortar la figura del que te persigue: **pierdes una carta que eliges**. En una esquina del telón encuentras algo tuyo que no te gusta. Le das las tijeras. Ella suspira y deshace el hilo.
- Pasar por debajo del telón: **nada**. Te sigue con ocho ojos. Mañana bordará a alguien que no quiso quedarse.

### 162. El traductor de ecos (`echo_translator`)

Etapa 1: En la cisterna los ecos no repiten lo que dices, sino lo que quisiste decir. Un murciélago viejísimo se gana la vida traduciéndolos a los que se quedan pálidos junto al agua. Por unas monedas te explica lo que acabas de confesarle a la pared sin darte cuenta. Por unas cuantas más, promete olvidarlo.

«Has dicho “hola”. La pared ha oído “tengo miedo”. Son diez monedas.»

- Pagar la traducción completa [18 oro]: **+3 de suerte**. Te lo cuenta todo, con sus comas. Resulta que tienes más esperanza de la que parece. Es una buena noticia y duele un poco.
- Gritar tu nombre: **+10 de vida**. El eco tarda. Luego vuelve, y no viene solo: lo repiten muchas voces, muy lejos, como si te estuvieran esperando para cenar.
- Callarte con mucho cuidado: **nada**. «También el silencio se traduce», dice el murciélago. Pero te deja ir sin cobrártelo.

### 163. El caballero de paja (`stuffed_knight`)

Etapa 1: Alguien rellenó de paja una armadura de verdad y la dejó de guardia en la almena. Con los años la paja se tomó en serio el trabajo. Da el alto con la voz seca, pide un salvoconducto y, cuando no lo tienes, no sabe qué viene después: nadie le contó esa parte. Se le mueve la visera con el viento, como si tragara saliva.

«¿Y ahora qué hago?»

- Enseñarle a saludar: **+2 de suerte**. Practican hasta que le sale. Cuando te vas, saluda. Cuando ya no se te ve, saluda otra vez, por si acaso.
- Batirte con él para que aprenda [8 vida]: **mejoras una carta que eliges**. Golpea torpe y sin rendirse, que es lo que más enseña. Al final los dos han corregido la postura, y él se guarda tu consejo entre la paja.
- Registrarle el peto: **+45 de oro**. Dentro, entre la paja, están los sueldos de cuarenta años. Nunca supo que eran para él. Le dejas una moneda y se la explicas.
- Firmarle un salvoconducto: **nada**. Lo escribes tú misma/o, lo firmas tú misma/o y te lo entregas a ti misma/o. Todo en orden. Puede pasar.

### 164. La mota número siete mil (`dust_census`)

Etapa 1: Un monje cuenta el polvo. No por castigo: por vocación. En un rayo de luz que baja de una rendija ha identificado seis mil novecientas noventa y nueve motas, todas con nombre, y ha llenado con ellas cuatro libros. Entras, levantas una nube y el monje cierra los ojos muy despacio, como quien oye caer una vajilla.

«…Una. Dos. Tres.»

- Ayudarle a volver a contar: **+15 de vida**. Es el trabajo más inútil y más tranquilo del mundo. Llegas hasta la dos mil y pico respirando al ritmo de la luz.
- Bautizar una mota con tu nombre: **+2 de suerte**. La anota con letra pequeña. Desde hoy hay algo tuyo flotando en un rayo de sol, y eso, aquí abajo, es casi una propiedad.
- Salir sin respirar: **nada**. Lo consigues por muy poco. El monje va por la ciento cuatro.

### 165. La banda de un solo músico (`broken_automaton_band`)

Etapa 1: El autómata toca el violín, el bombo y los platillos a la vez. Le falta el resto de la banda: en el escenario quedan las siluetas de polvo de otros cinco. Cada tanto deja un hueco en la melodía, justo donde entraba la trompeta, y gira la cabeza hacia una silla vacía. Espera cuatro compases. Sigue solo.

- Silbar la parte de la trompeta: **+3 de suerte**. Te sale regular. Él corrige el tempo para que parezca que lo haces bien, y al acabar te golpea la espalda con un platillo.
- Darle cuerda del todo [6 vida]: **eliges 1 de 3 cartas de 3★ o más**. La llave quema. Durante tres minutos toca por seis, y de tanta música se te queda una pegada en las manos: ya no se te olvidará cómo iba.
- Pasar el sombrero por él: **+40 de oro**. No hay público, pero al volver la gorra pesa. Las siluetas de polvo siempre dejaban propina.
- Aplaudir desde la puerta: **nada**. Hace una reverencia a cada una de las sillas. A la tuya también, aunque nunca llegaste a sentarte.

### 166. El gato que cobra alquiler (`cat_landlord`)

Etapa 1: En la puerta hay un cartel: «Este rincón tiene dueño». El dueño es un gato. Alquila el único trozo de suelo caliente de todo el nivel, una losa que da sobre las cocinas, y no acepta cualquier cosa. Rechaza tu moneda con una pata. Rechaza un trozo de queso. Mira fijamente el cordón de tu bota.

«Mrau.»

- Darle el cordón: **+18 de vida**. Trato hecho. Duermes como una piedra sobre una piedra tibia, con un peso ronroneando encima de las costillas.
- Ofrecerle cazar juntos: **+30 de oro, +1 de suerte**. Vuelven con tres ratones y una bolsa de monedas que uno de ellos no quiso explicar. Te toca la bolsa. Los ratones, dice con la mirada, son demasiado para una/un principiante.
- Respetar la propiedad privada: **nada**. El gato asiente, muy serio. Ojalá todos fueran así.

### 167. El teatrillo de sombras (`borrowed_shadow_play`)

Etapa 1: Una mano sin dueño hace sombras chinescas delante de una linterna: un conejo, un cisne, un perro que ladra. Luego hace una figura con tu pelo y tu manera de andar. La figura camina por la pared, dobla una esquina que no existe y encuentra algo que la hace agacharse. La mano se detiene ahí. Es lo bastante buena para saber cuándo cortar.

- Pedirle que siga la historia [20 oro]: **+4 de suerte**. La sombra se levanta con algo entre los dedos y sonríe. No ves qué es. Pero ahora sabes que estará ahí, y eso cambia la manera de doblar las esquinas.
- Ponerle tu mano al lado: **eliges 1 de 3 cartas de 2★ o más**. Hacen un pájaro entre las dos. Sale volando de la pared y deja caer lo que llevaba en el pico.
- Apagar la linterna [6 vida]: **+75 de oro**. En la oscuridad, la mano te aprieta el cuello con mucha educación. Cuando vuelve la luz, tú tienes su anillo y ella tiene la razón.
- Decirle adiós con la mano: **nada**. Te devuelve el saludo. Es, con diferencia, a quien mejor le sale.

### 168. El escalón que falta (`stair_of_teeth`)

Etapa 1: La escalera tiene treinta escalones, y al bajarla cuentas veintinueve. Vuelves a subir: treinta. Bajas: veintinueve. En algún punto del camino hay un escalón que solo existe cuando subes, y a juzgar por los zapatos sueltos del fondo, mucha gente se enteró de golpe.

- Bajar con los ojos cerrados (60% éxito): **+80 de oro**. Tu pie encuentra el escalón que no está, y debajo del escalón que no está hay una caja con los ahorros de alguien que también sabía contar. Si falla, **−8 de vida**. Veintisiete, veintiocho, veintin…
- Probarte los zapatos del fondo: **+12 de vida**. Son de tu número. Sus dueños los dejaron calientes, o alguien los calienta por las noches.
- Bajar por la barandilla: **nada**. Ni veintinueve ni treinta: cero. A veces la respuesta es no contar.

### 169. Los retratos chismosos (`gossiping_portraits`)

Etapa 1: En la galería, los retratos dejan de hablar en cuanto entras. Demasiado tarde: has oído tu nombre. La marquesa del marco dorado se abanica. El general finge que siempre ha mirado hacia la ventana. Solo el busto del rincón, que nunca aprendió a disimular, te sostiene la mirada y mueve los labios sin sonido: «Diles algo jugoso».

- Inventarte un escándalo: **+50 de oro**. Improvisas un duque, dos gemelos y una sopera. La marquesa, encantada, deja caer un pendiente pintado que al tocar el suelo suena a oro.
- Preguntar qué decían de ti: **+2 de suerte**. Hay un silencio incómodo. Luego, a regañadientes, el general admite que era algo bueno.
- Darles la vuelta a todos: **nada**. Seis cuadros de cara a la pared. El cuchicheo sigue, pero ahora parece la lluvia.

### 170. La vela que quería ser hoguera (`kindling_child`)

Etapa 1: Una vela se te planta delante con los puños en las caderas. Quiere ser una hoguera. Ha preguntado y le han dicho que es cuestión de tamaño, pero no le parece un argumento. Mide menos que tu mano y se ha gastado ya media vida en discutirlo. Necesita que alguien, solo una vez, le dé algo grande que quemar.

«Una cosa. La que tú quieras. Pero grande.»

- Darle una carta de tu mazo: **+8 de vida, pierdes una carta que eliges**. Arde con tanto orgullo que la sala entera se vuelve de oro. Por un momento es exactamente lo que dijo que era.
- Contarle que ya alumbra: **+2 de suerte**. «¿Tanto?», pregunta. Le señalas tu sombra en la pared, enorme. Se queda un rato mirándola sin decir nada.
- Soplar [5 vida]: **+45 de oro**. Alguien tenía que enseñarle el miedo. Se enfada, te quema las cejas y sale corriendo; donde estaba, la cera guardaba tres monedas viejas.
- Desearle suerte: **nada**. «No necesito suerte. Necesito leña.» Tiene toda la razón.

### 171. El perro de hojalata (`penny_wishing_dog`)

Etapa 1: En un carro de chatarra hay un perro hecho con latas de conserva. Le falta la cuerda. En el lomo todavía se lee «Sardinas en aceite» y en el collar, a punzón, un nombre: «Bobi, el bueno». Lo hizo alguien con pocas herramientas y mucho tiempo. Al levantarlo, algo suelto suena dentro, a la altura del pecho.

- Darle cuerda hasta que ladre [11 vida]: **reliquia `tin_dog`**. La llave te abre la palma, pero no paras. Tose óxido, estira una pata, estira la otra. Te muerde la bota. Ya no se separa de ti.
- Sacar lo que suena: **+55 de oro**. Es una moneda grande, puesta ahí con intención. Lo dejas otra vez en el carro. Al alejarte procuras no oír lo callado que está.
- Taparlo de la lluvia: **nada**. Le echas una lona por encima. Las latas se oxidan, sobre todo las que esperan.

### 172. El libro que te lee (`upside_library_card`)

Etapa 1: Abres el libro y el libro te abre a ti. No duele: es como cuando alguien que te conoce bien te mira medio segundo de más. Pasa tus páginas con curiosidad, subraya un par de cosas de tu infancia y frunce la encuadernación al llegar a la parte en que bajaste aquí. Está claro que no aprueba el argumento, pero quiere saber cómo sigue.

«El segundo acto flojea. ¿Me dejas tocar una cosa?»

- Dejar que corrija una página: **mejoras una carta que eliges**. Tacha una frase tuya y escribe otra encima. Al cerrarlo, hay algo que ahora haces mejor y no sabrías decir desde cuándo.
- Pedirle que arranque un capítulo [6 vida]: **pierdes una carta que eliges**. Lo hace de un tirón, como una tirita. Lo dobla en forma de barco y te pregunta si quieres quedártelo. Le dices que no.
- Cerrarlo antes del final: **nada**. «Bah», dice, ahogado. «Ya me lo contarán.»

### 173. La raya de sal (`salt_line`)

Etapa 1: Alguien trazó una raya de sal en el umbral, muy recta, y dejó escrito en la pared: «NO LA PISES». Debajo, con otra letra: «Yo la pisé y no pasó nada». Debajo, con una tercera letra, muy pequeña y muy apretada: «Todavía».

- Cruzarla de un salto: **+40 de oro**. Limpio. Al otro lado encuentras las pertenencias de los dos que escribieron: la cautela dejó la bolsa llena y la valentía, solo las botas.
- Reparar la raya donde se ha borrado: **+3 de suerte**. Usas la sal de tus provisiones. Del otro lado de la puerta, algo que estaba apoyado en la madera deja de estarlo.
- Pisarla (50% éxito): **eliges 1 de 3 cartas de 3★ o más**. No pasa nada. Durante un rato no pasa nada. Luego, en tu bolsillo, hay algo que no estaba. Si falla, **−12 de vida**. «Todavía» era ahora.
- Darte la vuelta: **nada**. Escribes debajo: «Hoy tampoco». Alguien lo agradecerá.

### 174. El rey de los botones (`button_king`)

Etapa 1: Le quitaron el reino, el palacio y los pantalones, por este orden. Le quedan una corona de latón y una caja con ciento doce botones, que son sus súbditos. Te los presenta uno por uno: el Duque de Nácar, la Viuda, el Que Falta. Lleva las cuentas con justicia. Hoy hay audiencia, y tú traes una casaca con cinco botones que nadie ha censado.

«¿Son leales?»

- Jurarle lealtad con un botón: **+3 de suerte**. El botón nuevo recibe un título y una ventana con vistas. Tú recibes una bendición real, que consiste en un golpecito con una cuchara.
- Comprarle la corona [25 oro]: **+25 de oro, eliges 1 de 3 cartas de 2★ o más**. «La corona no se vende», dice, y te la vende. A cambio te regala los secretos de Estado: caben en una carta. Las monedas te las devuelve; no sabría qué hacer con súbditos tan grandes.
- Hacer una reverencia y salir de espaldas: **nada**. Es lo correcto. Los botones, desde la caja, tintinean con aprobación.

### 175. La sepulturera novata (`undertaker_apprentice`)

Etapa 1: Es su primer día y ya ha cavado una tumba de más. No puede rellenarla, dice el reglamento, porque una tumba abierta tiene que usarse. Tampoco puede volver al taller con una tumba sin usar. Te mide de reojo con la pala. No lo hace con mala intención: es que eres justo de la talla.

«Solo un ratito. Para el informe.»

- Tumbarte un momento: **+22 de vida**. Es más cómoda de lo que parece. Oyes la hierba crecer hacia abajo. Cuando te ayuda a salir estás descansada/o, llena/o de tierra y oficialmente muerta/o en un formulario.
- Enterrar ahí algo tuyo: **+1 de suerte, pierdes una carta que eliges**. Bajas al hoyo algo que ya no quieres cargar. Ella dice unas palabras preciosas, sobre todo para ser las primeras.
- Buscar en las tumbas usadas [8 vida]: **+85 de oro**. Los vecinos no protestan. Solo te agarran un poco del tobillo, por educación.
- Prestarle tu firma: **nada**. Firmas como «Cliente satisfecho». Le tiemblan las manos de la emoción.

### 176. La puerta que pide una canción (`music_box_door`)

Etapa 1: La cerradura no tiene agujero, sino una manivela y once púas de metal. Al girarla suena media canción de cuna. La otra media la tienes que poner tú. Se ve que muchos lo han intentado: la madera está llena de puñetazos y, en una esquina, hay un pentagrama arañado con una uña.

- Cantar lo que falta: **+50 de oro**. No sabes la letra, así que te la inventas: va de alguien que vuelve a casa. La puerta se abre un palmo, lo justo para una mano y una bolsa.
- Forzarla con la hoja [6 vida]: **eliges 1 de 3 cartas de 2★ o más**. Cede con una nota desafinada. Dentro hay una habitación de niño, impecable, y sobre la almohada un regalo sin abrir. Llega con muchos años de retraso.
- Tararear el principio y marcharte: **nada**. La puerta la sigue tarareando toda la noche, por si vuelves con el final.

### 177. La taberna sin taberna (`crossed_swords_sign`)

Etapa 1: Hay un letrero de taberna, dos taburetes y un olor buenísimo a estofado. Taberna no hay: se la llevaron, dice el portero, un gigante con dos cabezas que siguen trabajando porque nadie les ha avisado. Una cabeza te da la bienvenida. La otra te dice que no puedes entrar así vestida/o. Las dos esperan que obedezcas.

«Pase usted.» «¡De eso nada!»

- Sentarte en un taburete: **+16 de vida**. Te traen un plato vacío y te lo comes despacio. Es absurdo lo bien que sienta. La cabeza simpática te guiña un ojo.
- Hacer que discutan entre ellas: **+55 de oro**. Basta con preguntar quién es el jefe. Cuando recuerdan que existes ya tienes el bote de las propinas y tres esquinas de ventaja.
- Volver mejor vestida/o otro día: **nada**. «¿Lo ves?», dice una. «Ya has espantado a otra», dice la otra.

### 178. La polilla enamorada (`lighthouse_moth`)

Etapa 1: Una medusa de luz flota junto al viejo faro del patio, y alrededor de la medusa, desde hace semanas, da vueltas una polilla. La medusa finge no darse cuenta. Con cada vuelta la polilla se quema un poco una punta del ala. Con cada vuelta, la medusa brilla un poco menos fuerte, por si acaso.

- Apagar el faro del patio: **+20 de vida, +1 de suerte**. Sin otra luz con la que compararse, la medusa parece una estrella. La polilla se posa por fin. La oscuridad está llena de cosas que descansan, y tú también.
- Quedarte con el polvo de sus alas [5 vida]: **+65 de oro**. Es plateado y pesa. Los joyeros lo pagan bien y no preguntan. La medusa te suelta un calambrazo que te mereces.
- Dejar que se arreglen solas: **nada**. Miras una vuelta más. En esta, la medusa se ha acercado un poco.

### 179. El entierro equivocado (`wrong_funeral`)

Etapa 1: Entras tarde a un entierro y todos se vuelven a mirarte con alivio: faltaba quien dijera unas palabras. Te empujan con dulzura hasta el ataúd. No conoces al difunto. Por lo que ves en los bancos, los demás tampoco. Una mujer de velo larguísimo te aprieta el brazo y te susurra que hables con el corazón, y que hables alto, que él oía mal.

«Era como un hermano para usted, ¿verdad?»

- Hablar de alguien que sí perdiste: **+3 de vida máxima**. Al principio finges. Luego no. Cuando terminas nadie se mueve, y sientes que una cosa vieja, dentro de ti, por fin tiene sitio.
- Heredar: **+60 de oro**. El testamento dice «a quien venga». El notario te entrega una bolsa y un pésame. Del ataúd sale un golpecito, que todos fingen no oír.
- Salir caminando hacia atrás: **nada**. «Siempre se van los mejores», dice alguien. No está claro si habla de ti.

### 180. El revisor de billetes (`ticket_inspector`)

Etapa 1: En esta galería no ha pasado nunca un tren. Hay andén, hay reloj, hay un letrero que dice «Todos los destinos» y hay un revisor de piedra que te pide el billete. Tú no tienes. Él tampoco tiene tren, así que están en paz, y sin embargo ahí sigue, con la mano extendida y una paciencia de granito.

«Sin billete no se puede no viajar.»

- Comprar el billete capicúa [60 oro]: **reliquia `fair_ticket`**. Número 7117. Te lo pica con ceremonia. A lo lejos, y esto lo oís los dos, suena un silbato.
- Viajar sin billete [7 vida]: **+50 de oro, +1 de suerte**. Saltas a la vía. No hay tren, pero algo te atropella igual, con puntualidad. Entre las traviesas hay años de monedas aplastadas.
- Esperar en el andén: **nada**. Se sientan juntos. Durante un rato, el que no llega no es el tren: es la prisa.

### 181. La puerta con hambre (`gluttonous_door`)

Etapa 1: La puerta tiene bisagras, picaporte y aliento. Lleva mucho tiempo sin que nadie la cruce y ha desarrollado apetito. No es mala, te explica con la cerradura llena: abre si le das algo, y si no, abre también, pero mastica. En el suelo hay una pala, medio sombrero y una nota de disculpa muy sincera.

«¿Qué me traes?»

- Alimentarla con monedas [20 oro]: **eliges 1 de 3 cartas de 3★ o más**. Las traga una por una, con los ojos cerrados. Luego hipa y escupe algo que se le había quedado entre los dientes desde el verano.
- Cruzar deprisa [9 vida]: **+75 de oro**. Pasas. Casi toda. Dentro, en lo que resulta ser su estómago, están los bolsos de los que pasaron menos deprisa.
- Prometerle un postre: **nada**. Espera ilusionada junto al marco. Tendrás que dar un rodeo la próxima vez, por vergüenza.

### 182. La arquera vendada (`blindfold_archer`)

Etapa 1: Dispara con los ojos vendados y no falla nunca, porque nunca dice a qué apunta. La flecha sale, ella escucha dónde se clava y entonces anuncia: «Ahí». En la diana hay polvo. Alrededor de la diana hay cientos de aciertos: un clavo suelto, una pluma, la sombra de una mosca. Te tiende el arco. Quiere saber qué sueles buscar tú.

«No pienses adónde. Piensa en cuando ya haya llegado.»

- Disparar a ciegas: **mejoras una carta que eliges**. La flecha se pierde en la oscuridad. Pasan tres segundos larguísimos. Luego suena un «clac» y en tu cabeza algo encaja con el mismo ruido.
- Sostener la diana [8 vida]: **+5 de suerte**. Se clava a un dedo de tu oreja, y otra, y otra. Al final estás perfilada/o en la madera y casi entera/o. «Tienes mucha suerte», dice. «Llévatela.»
- Preguntar si de verdad no ve: **nada**. Se baja la venda. Debajo hay otra venda.

### 183. La sopa de letras (`fortune_soup`)

Etapa 1: El sapo remueve una sopa en la que flotan letras de masa. Dice que se come y que se lee, pero que en ese orden no sirve de nada. En tu plato, las letras se juntan despacio, chocan, se arrepienten y vuelven a empezar. Empieza a leerse algo. La primera palabra es «CUANDO».

«Rápido, que se ablanda.»

- Leer antes de comer: **+3 de suerte**. «CUANDO DUDES, IZQUIERDA». Las letras se hunden en cuanto lo entiendes, como si se quitaran un peso de encima.
- Comer antes de leer: **+17 de vida**. Está buenísima. Notas una frase entera bajando hacia el estómago, y durante el resto del día tendrás la sensación de saber algo que no sabes.
- Cambiarle una letra: **nada**. Empujas una E con la cuchara. Ahora dice «CUANTO». El sapo te cobra igual con la mirada.

### 184. El santo de nadie (`nobody_saint`)

Etapa 1: En una hornacina hay un santo sin placa. Tiene las manos abiertas, la cara gastada de tanto besarla y ni una vela encendida. Una beata que barre te explica, bajito, que era el santo de las cosas pequeñas: los botones perdidos, el pan que no se quema. La gente dejó de tener cosas pequeñas que pedirle y se le fue olvidando el nombre. A él también.

«Si te lo cruzas por ahí, dile que aquí lo barremos.»

- Encenderle una vela [15 oro]: **+8 de vida**. La llama tarda en decidirse. Cuando prende, la cara gastada parece girarse un poco hacia ti, y notas en la espalda el peso amable de alguien que ha decidido acompañarte. Marca: `saint_procession_open` → `saint_procession`.
- Vaciar el cepillo de las limosnas: **+60 de oro**. Solo hay monedas pequeñas, claro. Al salir se te cae un botón de la capa. Luego otro.
- Santiguarte por si acaso: **nada**. Lo haces mal, al revés. La beata sonríe: así lo hacía él.

### 185. La procesión de uno (`saint_procession`)

Etapa 1: Por la calle baja una procesión entera: estandartes, incienso, campanillas. La forma un solo hombre que corre de un puesto a otro para que no quede ninguno vacío. Va sudando. Al ver la llamita que te acompaña desde la hornacina se queda quieto con el estandarte en una mano y la campanilla en la otra, y por primera vez la procesión hace silencio.

«¿Lo trae usted? ¿De verdad que lo trae?»

- Llevar tú el estandarte: **+3 de suerte**. Entre dos cunde mucho más. A mitad de la calle se abre una ventana, y luego otra. Alguien tira flores. Eran las del comedor, pero son flores. Marca: `saint_feast_open` → `saint_feast`.
- Venderle la llama: **+140 de oro**. Te da todo lo que lleva encima y sigue corriendo, feliz. La llama se vuelve a mirarte una sola vez.
- Verla pasar: **nada**. Pasa delante de ti durante veinte minutos, y eso que es uno. Tiene mérito.

### 186. La fiesta de San Nadie (`saint_feast`)

Etapa 1: La capilla está llena. Han traído botones, agujas, un pan perfectamente dorado; han traído cosas tan pequeñas que hay que explicarlas. En el altar le han puesto una placa nueva, y como nadie recordaba el nombre, han escrito «El Nuestro». La llama salta de tu hombro a la vela grande, y todas las demás se encienden a la vez, sin mecha, por simpatía.

«Llévese una, por favor. Hoy sobran.»

- Llevarte la vela: **reliquia `saint_candle`**. No quema a quien la lleva. A lo demás, sí: la primera sombra que se te acerca al salir se prende como papel, y todas sus amigas detrás.
- Pedirle una cosa pequeña: **+25 de vida, +6 de vida máxima**. Pides dormir bien. Es una cosa pequeñísima. Llevabas tanto tiempo sin ella que se te doblan las rodillas.
- Dejar un botón en el altar: **nada**. No pides nada. En el gremio de los santos eso se comenta durante años.

### 187. El barco de papel (`paper_boat`)

Etapa 1: Por el canal baja un barco de papel, muy bien plegado, con un botón por timón. Encalla en tu bota. En la vela alguien escribió con letra redonda: «Para el mar. Si te lo encuentras, dale un empujón». Miras el canal. Queda agua para un buen rato, pero mar, lo que se dice mar, aquí abajo no hay.

- Llevártelo hasta encontrar uno: **+2 de suerte**. Lo pones a secar dentro de la capa. Pesa como un barco de papel y te ocupa la cabeza como uno de verdad. Marca: `letter_shipyard_open` → `letter_shipyard`.
- Darle un empujón: **+12 de vida**. Lo ves alejarse hasta que la oscuridad se lo traga. Sigues oyéndolo un rato, plas, plas, y se te va deshaciendo un nudo que tenías en el cuello.
- Desplegarlo: **eliges 1 de 3 cartas de 2★ o más**. Por dentro no es una carta: es una página arrancada de un manual de esgrima. Los niños usan lo que tienen a mano.
- Quitarlo de tu bota: **nada**. Lo dejas en la orilla, apuntando hacia abajo. Hacia donde vaya el agua.

### 188. El astillero de las cartas (`letter_shipyard`)

Etapa 1: En el muelle seco, una sirena repara barcos de papel. Hay cientos en las estanterías, esperando turno, con sus velas de letra redonda: «Para el mar», «Para mi hermano», «Para quien lo encuentre». Pasa el dedo por los pliegues del tuyo y silba. Botón por timón: ya no se hacen así. Dice que el mar existe. Dice que está más abajo de lo que la gente cree y que casi siempre se llega sin querer.

«Este ha visto agua mala. Pero flota, que es lo suyo.»

- Pagar la reparación [35 oro]: **+15 de vida**. Lo encera, le endereza la vela y le pone una lámpara del tamaño de una semilla. A ti te da una palmada en el casco, sin querer, por costumbre. Marca: `small_sea_open` → `small_sea`.
- Cambiarlo por otro más nuevo: **eliges 1 de 3 cartas de 3★ o más**. «Como quieras», dice la sirena, y te da uno de papel caro, lleno de instrucciones para hacer daño. El viejo lo guarda en la estantería más alta, donde no llega la humedad.
- Mirarla trabajar: **nada**. Pliega, moja, sopla. Pliega, moja, sopla. Es casi una marea.

### 189. El mar pequeño (`small_sea`)

Etapa 1: Está al final de una escalera de servicio, detrás de una puerta sin llave. Es un mar. Mide lo que una habitación, pero tiene olas, tiene horizonte y tiene una morsa que alquila sillas. En la orilla, muy ordenados, descansan los barcos de papel que ya llegaron. Faltaba uno: hay un hueco entre los demás, y tiene justo la forma del tuyo.

«Ya era hora. La niña del timón de botón venía a preguntar todos los domingos.»

- Botar el barco: **+40 de vida, +8 de vida máxima**. Sube la primera ola, baja la segunda y a la tercera ya no lo distingues de los otros. La morsa apunta la hora. Tú te sientas en una silla y nadie te la cobra.
- Bucear bajo la línea del horizonte [16 vida]: **una carta que eliges se vuelve dorada**. El fondo está lleno de timones: botones, corchos, medallas. Subes con un puñado de sol en la mano, y lo que toca se queda dorado.
- Guardarlo tú: **nada**. La morsa no dice nada. Mueve un poco los otros barcos para que no se note el hueco.

### 190. La fragua que se enfrió (`cold_forge`)

Etapa 1: El yunque está helado y el fuelle, lleno de nidos. Sobre la mesa hay una espada a medio hacer y, a su lado, un guante de cuero al que le falta el pulgar. La carta que lo explica está clavada con un clavo torcido: «Me lo dejé en el último golpe. Si alguien enciende esto, que lo busque. No me va a crecer otro».

- Encender la fragua [7 vida]: **mejoras una carta que eliges**. Soplas hasta marearte. El hierro pasa del negro al cereza y te explica por el camino para qué sirve el calor. Entre las brasas no hay ningún pulgar, pero sí huellas de botas grandes, camino abajo. Marca: `hammer_widow_open` → `hammer_widow`.
- Llevarte la espada sin terminar: **+70 de oro**. Pesa mal y corta peor. El trapero la compra por el mango.
- Soplar un poco y dejarlo: **nada**. Una brasa abre un ojo, te mira y lo vuelve a cerrar. Cinco minutos más.

### 191. La viuda del martillo (`hammer_widow`)

Etapa 1: La herrera trabaja con el martillo de su marido, que es demasiado grande para ella y al que ella no piensa cambiar. Te escucha sin parar de golpear. Sí, el pulgar. Lo tuvo años en la repisa, dando golpecitos por las noches: no sabía estarse quieto. Al final se fue. Ella cree que baja a la fragua grande, la del fondo, a terminar algo que dejó a medias.

«Si lo encuentras no me lo traigas. Pregúntale si le falta mucho.»

- Darle al martillo por ella [10 vida]: **+1 de Fuerza para siempre**. Tres golpes. Al cuarto entiendes de qué estaba enamorada. Sales con los brazos temblando y algo en ellos que no se va a ir. Marca: `last_horseshoe_open` → `last_horseshoe`.
- Encargarle un trabajo [75 oro]: **mejoras una carta que eliges**. Ni mira el dinero. Mira la hoja, escupe a un lado y en diez minutos la deja como debió ser desde el principio.
- Dejarla golpear: **nada**. El ritmo te sigue por el pasillo. Es un corazón grande, y anda buscando su pulgar.

### 192. La última herradura (`last_horseshoe`)

Etapa 1: En la fragua grande hay un caballo de hierro del tamaño de una iglesia. Le falta una herradura. Sobre el yunque, sosteniendo el clavo con un cuidado infinito, está el pulgar: solo, ridículo, valentísimo. No puede golpear y sostener a la vez. Lleva años esperando a que alguien traiga la otra mano. El caballo aguarda con la pata levantada, sin una queja.

- Dar tú el último golpe [18 vida]: **reliquia `smith_thumb`**. Suena una nota limpísima. El caballo baja la pata y el suelo entero suspira. El pulgar se frota en tu guante, busca el hueco, y se queda a vivir donde hacía falta.
- Preguntarle si le falta mucho: **+220 de oro**. El pulgar se lo piensa y señala hacia arriba, hacia una casa que tú conoces. Te paga con el jornal de todos estos años. Ella sabrá qué hacer cuando lo vea entrar.
- Sujetar solo el clavo: **nada**. Mejor no. El pulgar se aparta para dejarte sitio y luego, con delicadeza, vuelve a ocupar el suyo.

### 193. La suplente (`understudy`)

Etapa 1: La primera actriz no va a venir. Lo sabe el director, lo sabe el tramoyista y lo sabe el público, que son tres esqueletos muy arreglados. Al verte entrar por la puerta de servicio, el director da un gritito. ¿Sabes hablar? ¿Sabes morirte? Con eso basta. Te ponen un vestido con seis alfileres, y un señor metido en un agujero del suelo te susurra que tranquila/tranquilo, que él te lo sopla todo.

«¡Eres clavada/o! ¡Clavadísima/o! ¿A quién? ¡Da igual!»

- Salir a escena: **+50 de oro**. No sabes la obra. La voz del agujero sí: te va dejando las palabras en la boca, una a una, como quien alimenta a un pájaro. Los esqueletos lloran. Tú también, y no estaba en el papel. Marca: `torn_script_open` → `torn_script`.
- Cobrar por adelantado y salir por detrás: **+75 de oro**. Oyes el aplauso desde la calle. Se lo están dando a la silla que has dejado vacía. Tiene más presencia que tú.
- Hacer de público: **+14 de vida**. Con cuatro, dice el director, ya es un lleno. Hay una butaca cómoda, y el primer acto tiene una siesta muy bonita.
- Decir que solo buscabas el baño: **nada**. «¡Esa frase es del segundo acto!», grita, emocionado.

### 194. El libreto arrancado (`torn_script`)

Etapa 1: El señor del agujero ha bajado a buscarte. Es el apuntador. Fuera de su agujero parece más pequeño. Trae el libreto de la obra y le falta la última página: nadie recuerda cómo acaba, y por eso la representan todas las noches y todas las noches cae el telón antes de tiempo. Él la tuvo en la mano. La perdió por mirar a la primera actriz.

«Yo sé lo que dicen todos. Lo que no sé es lo que pasa.»

- Escribir tú el final: **+3 de suerte**. Lo lees en voz alta. El apuntador mueve los labios contigo, medio segundo después, por deformación. «Es triste», dice. Y luego: «No. Es justo». Marca: `closing_night_open` → `closing_night`.
- Buscar la página original (60% éxito): **eliges 1 de 3 cartas de 4★ o más**. Está detrás de un baúl, pegada con chicle. El final verdadero tiene un duelo larguísimo, y tú te quedas con el duelo. Si falla, **−10 de vida**. Está detrás de un baúl. El baúl también está detrás de un baúl. El tercero se te cae encima.
- Decirle que improvise: **nada**. Se pone blanco. Eso, para un apuntador, es una palabrota.

### 195. La última función (`closing_night`)

Etapa 1: Lleno absoluto: once esqueletos, y uno ha venido de otra ciudad. La primera actriz ha vuelto. Está entre cajas, mirándote con tu vestido puesto, y no parece enfadada: parece alguien que ve su casa desde la acera de enfrente. Falta un minuto. El apuntador, en su agujero, se ha puesto corbata.

«Hazlo tú. A mí nunca me creyeron el final.»

- Cederle el escenario: **reliquia `prompter_rope`**. Dice tu final como si lo acabara de pensar. Cuando cae el telón nadie aplaude: se han quedado sin manos de tanto apretarlas. El apuntador te regala la cuerda con la que marcaba las pausas. Ya sabe lo que pasa.
- Interpretarlo tú [14 vida]: **+90 de oro, eliges 1 de 3 cartas de 4★ o más**. Te mueres de verdad durante tres segundos. El público lo nota. Los once se ponen de pie, y del que vino de otra ciudad solo se pone de pie la mitad.
- Bajar el telón antes de tiempo: **nada**. Un suspiro recorre la sala. Mañana habrá función.

### 196. La oficina de las mareas (`tidal_clerk`)

Etapa 1: Un pez abisal con manguitos lleva el registro de las mareas. Cada ola que entra se apunta; cada ola que sale, se tacha. Las cuentas no cuadran desde el martes: hay una ola de más. Tiene que ser, te explica, que alguien la trajo pegada a la ropa. Los dos miran el charco que se está formando a tus pies.

«Firme aquí, aquí, y aquí, y escurra la capa allí.»

- Devolver la ola: **+16 de vida**. Retuerces la capa y la ola, pequeña y avergonzada, sale corriendo hacia las demás. Notas las piernas mucho más ligeras.
- Falsificar el registro: **+65 de oro**. «Mejor así», dice el pez, y te paga por el favor con lo que había en caja. En algún lugar habrá una playa con una ola menos.
- Culpar al martes: **nada**. El pez lo medita. Lo apunta. Siempre le ha caído mal el martes.

### 197. El coro de los sapos barítonos (`toad_choir`)

Etapa 1: Dieciocho sapos ensayan un réquiem en la charca. Les falta el decimonoveno, el solista, que se fue con una garza. Lo dicen así y luego se quedan callados un momento, para que entiendas que no fue romántico. El funeral es esta noche. La partitura tiene una sola nota, larguísima, muy grave, y nadie se atreve a sostenerla.

«¿Usted qué es, contralto?»

- Sostener la nota [8 vida]: **+4 de vida máxima**. Te quedas sin aire, y luego sin nada, y la nota sigue. Cuando paras tienes el pecho más grande por dentro. Los sapos se miran: así la daba él.
- Cobrarles por la entrada: **+60 de oro**. Vendes catorce localidades entre mosquitos. Se comen a la mitad del público en el intermedio, pero para entonces ya habían pagado.
- Guardar silencio con ellos: **nada**. Es un silencio en si bemol. Muy sentido.

### 198. El buzón del fondo (`drowned_letterbox`)

Etapa 1: En el fondo del pozo hay un buzón. No se ve desde arriba, pero se oye: de tanto en tanto la tapa golpea y sube una burbuja. En las burbujas hay palabras sueltas. Pescas una con las manos y estalla: «querida». La siguiente dice «aunque». Llevan años saliendo desordenadas, y arriba nadie ha conseguido juntar una frase.

- Bajar a buscar las cartas [9 vida]: **+80 de oro, +1 de suerte**. El agua está más fría que la muerte y dura lo mismo. Sacas un fajo atado con cinta: son de alguien que pedía perdón por escrito y adjuntaba el dinero.
- Contestar: **+3 de suerte**. Escribes «te perdono» y lo dejas caer. Durante un minuto no sube nada. Después el pozo entero se llena de burbujas, y todas dicen lo mismo.
- Escuchar una más: **nada**. «Mañana», dice la última. Es una buena palabra para irse.

### 199. El esqueleto sin risa (`skeleton_dentures`)

Etapa 1: Se ha tragado la mandíbula. Sabe dónde está, porque la ve bajar costilla por costilla, pero no llega. Intenta explicártelo por señas, y como los gestos de un esqueleto se parecen todos, tardas un buen rato en comprender que no te está amenazando. En las cuencas vacías hay una vergüenza inmensa. Hoy tenía una cita.

- Meter la mano y sacársela: **+3 de suerte**. Está por la cuarta costilla, atascada, riéndose sola. Se la encajas de un golpe. «Gracias», dice. «Llevaba así desde el postre.»
- Prestarle una máscara [15 oro]: **eliges 1 de 3 cartas de 2★ o más**. Elige la del bigote. Le queda tan bien que te paga con lo único que tenía preparado para impresionar a alguien: un truco de cartas.
- Hacerle una caricatura: **nada**. La mira. Se señala. Se dobla de la risa, y la mandíbula baja otra costilla.

### 200. La vendedora de lluvia (`rain_seller`)

Etapa 1: Trae la lluvia en frascos, por orígenes: del mar, de abril, de encima de una boda. Cuando destapa uno para enseñártelo, se nubla un metro cuadrado. Te cuenta que la gente compra sobre todo la de cuando eran niños, y que esa es la más difícil de encontrar, porque hay que ir a buscarla a casa del cliente y siempre se resiste.

«Esta es de un domingo. Huélala. Huélala con cuidado.»

- Comprar la de tu infancia [40 oro]: **+30 de vida**. Cae sobre ti y solo sobre ti. Oyes una ventana, un perro, a alguien que te llama a comer. Cuando escampa estás empapada/o, y como nueva/o.
- Venderle una tormenta [8 vida]: **+95 de oro**. Aprietas los puños y piensas en quien te hizo bajar aquí. Llena tres frascos con lo que te sale. «Esto no lo pongo en el escaparate», dice, y te paga el doble.
- Oler la del domingo: **nada**. Era verdad: hay que hacerlo con cuidado. Te vas antes de que se te ocurra quedarte.

### 201. El pasillo robado (`stolen_corridor`)

Etapa 1: Donde el mapa marca un pasillo no hay pasillo. Hay una pared lisa, un marco vacío y un diablillo silbando con las manos en la espalda. Asoma, por debajo de su capa, un trozo de antorcha encendida. Luego, una baldosa. No sabe dónde vender un pasillo; se lo llevó porque estaba abierto, y ahora pesa, y además hay gente dentro.

«¿Qué pasillo?»

- Comprárselo [55 oro]: **+1 de suerte, eliges 1 de 3 cartas de 4★ o más**. Lo despliega de un tirón. Salen, parpadeando, un guardia y dos criadas que llevaban desde ayer andando recto. El guardia te da las gracias con lo mejor que sabe hacer.
- Quitárselo a la fuerza [11 vida]: **+115 de oro**. Muerde. En el forcejeo el pasillo se abre por la mitad y te cae encima una vitrina. Las vitrinas, por suerte, estaban llenas.
- Seguir silbando con él: **nada**. Les sale una melodía decente. Por debajo de la capa, alguien hace los coros.

### 202. El gólem de los helados (`ice_cream_golem`)

Etapa 1: Alguien construyó un gólem de cristal para guardar un tesoro. Se terminó el tesoro. El gólem, que no sabe estar de brazos cruzados, empuja ahora un carrito de helados por los túneles más fríos del nivel, donde nadie en su sano juicio compraría uno. En el carrito hay un solo sabor. Se llama «Frío».

«¿BARQUILLO?»

- Comprar un barquillo [8 oro]: **+14 de vida, +1 de suerte**. Es exactamente lo que promete. Te duele la frente, luego la nariz, luego dejas de tener heridas y pasas a tener frío. Ha merecido la pena por ver su cara.
- Contarle qué sabores existen: **+45 de oro**. Fresa. Limón. Lo que pasa es que ahora quiere saber a qué sabe «limón», y mientras se lo explicas te llena los bolsillos de cambio.
- Decir que estás a dieta: **nada**. «OH», dice, y empuja el carrito hacia la oscuridad. La campanilla suena una vez, pequeñísima.

### 203. La lámpara que solo miente (`lamp_of_lies`)

Etapa 1: El genio de la lámpara no concede deseos: los niega, con mucho detalle. Está bajo una maldición muy concreta que le obliga a mentir siempre, y lo lleva lo mejor que puede. «Bienvenida, estoy encantado de no verte», te saluda. «No tengo nada que darte. No está debajo de la alfombra. Y sobre todo no levantes la alfombra.»

«Eres la persona más lista que ha entrado hoy.»

- Levantar la alfombra: **+70 de oro**. «Qué chasco, no hay nada», dice, radiante. Tardas un segundo en acordarte de las reglas y dos en cerrar la bolsa.
- Preguntarle cómo vas a morir: **+4 de suerte**. Te lo cuenta entero, con pelos y señales, y es horrible. Sales de allí silbando: acabas de saber exactamente lo que no te va a pasar.
- Pedirle que te niegue la fuerza [9 vida]: **mejoras una carta que eliges**. «No pienso enseñarte nada», grita, y te lo enseña a golpes.
- Decirle que mientes tú: **nada**. Se queda quieto. Echa humo por las orejas. Lo dejas dando vueltas a la frase como un perro con su cola.

### 204. La mudanza del ermitaño (`crab_hermit_house`)

Etapa 1: El cangrejo se ha quedado pequeño el cofre. O el cofre se le ha quedado grande: lo explica con las pinzas, y el detalle se pierde. El caso es que hoy se muda. Tiene alineados en el muelle un casco, una sopera, un reloj de pared y el cofre viejo, lleno todavía de unas monedas que nunca supo para qué servían, y que hacían un ruido molestísimo al andar.

- Ayudarle a elegir: **+12 de vida, +2 de suerte**. Se prueba la sopera. Se mira en un charco. Se la prueba otra vez con la tapa puesta. Aplaudes, y él aplaude también, que para algo tiene pinzas.
- Quedarte con lo del cofre viejo: **+85 de oro**. Le haces un favor. Lo entiende a su manera: la próxima vez que haga ruido al andar será por gusto.
- Ofrecerle tu casco [5 vida]: **+1 de Destreza para siempre**. Le queda perfecto. Tú aprendes a la fuerza a moverte sin casco, que es otra manera de llevarlo.
- Pasar de lado, como él: **nada**. Le hace muchísima gracia que lo intentes.

### 205. La cantina de los tres minutos (`hourglass_diner`)

Etapa 1: En esta cantina se paga por tiempo. Tres minutos, y lo que te quepa. El reloj de arena que hace de camarero te coloca el plato, la servilleta y una mirada severa, y se da la vuelta. En la mesa de al lado, un hombre lleva dos minutos y medio decidiendo el vino.

«Empieza ya.»

- Comer como si no hubiera un mañana [20 oro]: **+28 de vida**. No respiras, no hablas, no usas cubiertos. Al sonar la campana tienes salsa en las cejas y la vida entera por delante.
- Hacer trampa con la arena (55% éxito): **+90 de oro**. Un dedo en el cuello del reloj. Tres minutos se convierten en veinte, y revendes las sobras a la cola de la puerta. Si falla, **−9 de vida**. El reloj se da cuenta. Los relojes siempre se dan cuenta. Te descuenta los minutos de otra parte.
- Pedir solo la cuenta: **nada**. Llega en un segundo exacto. Asciende a un segundo.

### 206. La pared que llora (`weeping_wall`)

Etapa 1: Una de las paredes llora. No es humedad: es llanto, con sus pausas, con sus sorbos. Los vecinos han puesto una cesta debajo y un cartel que dice «Se le pasará». La fecha del cartel es de hace dos siglos. Si pegas la oreja, entre sollozo y sollozo se oye que intenta contar algo y que siempre se le rompe la voz en la misma palabra.

- Quedarte a escuchar: **+3 de vida máxima**. Tarda toda la noche. La palabra era un nombre. Cuando por fin lo dice entero, la piedra se seca, se templa y te sostiene la espalda.
- Vender las lágrimas: **+55 de oro**. Los perfumistas las usan para fijar el aroma. Pagan bien, y preguntan si la pared está triste de verdad, porque la fingida no sirve.
- Cambiar la cesta: **nada**. Esta ya estaba llena. Es poco, pero es lo que hay que hacer.

### 207. La escuela de ladrones (`thief_school`)

Etapa 1: Examen final. En la mesa hay un cascabel cosido a un abrigo, y dentro del abrigo una bolsa. Hay que sacarla sin que suene. La maestra es una mano enguantada que corrige con golpecitos. Tres alumnos suspendidos te miran desde un banco: al primero le falta la confianza, al segundo la bolsa y al tercero, no quieres mirar qué le falta.

«…» (chasquea los dedos: te toca)

- Presentarte al examen (60% éxito): **+110 de oro**. El cascabel no suena ni cuando la mano aplaude. Matrícula, y la bolsa es el premio. Si falla, **−8 de vida**. Tin.
- Robarle el reloj a la maestra [7 vida]: **+1 de Destreza para siempre**. Te pilla, claro. Te deja un cardenal en cada nudillo y, debajo de los cardenales, unos dedos nuevos.
- Devolver lo que llevas en la manga: **nada**. La mano se detiene. Se mira. Le faltaba un anillo, y ni ella se había enterado. Te pone un sobresaliente.

### 208. La oreja del gigante (`sleeping_giant_ear`)

Etapa 1: El túnel termina en una oreja. Es del tamaño de una puerta y pertenece a alguien que duerme desde antes de que hubiera túneles. Los mineros la usan de confesionario: han dejado un taburete, unas velas y una libreta de turnos. Según la libreta, el gigante no despierta con los gritos. Despierta con los susurros, y solo si son verdad.

- Susurrarle algo verdadero [9 vida]: **+1 de Fuerza para siempre**. El suelo entero toma aire. No despierta, pero sonríe, y la sonrisa le sube por el túnel y te levanta del taburete. Tardas en notar que ya no te pesa la espada.
- Contarle un chiste: **+3 de suerte**. Tarda diez minutos en entenderlo. Luego toda la montaña suelta una risa por la nariz y te caen encima un trébol y un minero.
- Rebuscar en la cera: **+75 de oro**. No preguntes. Todo lo que se cae en la mina rueda hacia el mismo sitio, y llevaba siglos rodando.
- Bajar la voz: **nada**. Pasas de puntillas. Oyes que el gigante murmura en sueños un nombre, y no es el tuyo, pero casi.

### 209. La receta de la abuela (`grandmother_recipe`)

Etapa 1: Tres ratas discuten alrededor de una olla. Tienen la receta de su abuela, escrita en la corteza de un queso, pero alguien se comió la esquina donde ponía el ingrediente principal. Han probado con todo: tomillo, hollín, una bota. Sabe bien. No sabe a la abuela. La más pequeña, que casi no la conoció, prueba cada intento con los ojos cerrados y dice que no con la cabeza.

«Tú viajas. Si lo encuentras, ¿te acordarás de nosotras?»

- Prometer que lo buscarás: **+15 de vida**. Te sirven un plato para el camino. Está riquísimo, y las tres te miran comerlo con una esperanza que no te deja repetir. Marca: `frozen_pantry_open` → `frozen_pantry`.
- Echar lo que llevas en el bolsillo [10 oro]: **+3 de suerte**. Una moneda, una pelusa, medio corcho. La olla hace «blup». La mayor prueba, frunce el hocico y dice: «Casi». Nadie había dicho «casi» en años.
- Decir que le falta sal: **nada**. Tres pares de ojos. La abuela decía lo mismo de todo. Te despiden con un respeto nuevo.

### 210. La despensa bajo el hielo (`frozen_pantry`)

Etapa 1: En la despensa helada del castillo, un ser altísimo y flaco vigila los tarros. No come nada desde que lo encerraron: se lo prometió a la cocinera, una rata viejísima que le contaba cuentos mientras removía. Guarda un tarro sin etiqueta junto al pecho. Al decirle para qué has venido, se le ablandan las garras. «Esto iba siempre lo último», susurra. «Cuando ya no miraba nadie.»

«Decía que si se enteraban dejaría de funcionar.»

- Aceptar el tarro [8 vida]: **+2 de suerte**. Está tan frío que te quema las palmas. No lo abras hasta llegar, te pide. Y pide otra cosa: que le lleves noticias de la pequeña. Marca: `three_bowls_open` → `three_bowls`.
- Llevarte la despensa entera: **+120 de oro**. Jamones, licores, especias de tres reinos. El vigilante no te detiene. Cierra la puerta por dentro y vuelve a abrazarse el pecho, donde ya no tiene nada.
- Sentarte con él un rato: **nada**. Te cuenta un cuento de la cocinera. Lo cuenta mal y se disculpa en cada página.

### 211. Tres platos y uno más (`three_bowls`)

Etapa 1: Las ratas han bajado la olla hasta aquí para no perder tiempo. Abres el tarro: está vacío. Hay solo una nota con letra temblona: «Se enfría si tardan en sentarse juntas». Las tres la leen. Las tres se miran. La mayor pone la mesa sin decir palabra, coloca un plato, otro, otro y, después de pensarlo, uno más para ti. La más pequeña prueba. Cierra los ojos. No dice que no.

- Sentarte a la mesa: **+50 de vida, +10 de vida máxima**. No vuelve a hablarse en toda la cena. No hace falta. Cuando te levantas, el mundo sigue siendo el de antes, pero tú ocupas más sitio en él.
- Comer deprisa y seguir: **+25 de vida, copias una carta que eliges**. Te guardas la receta. Resulta que funciona con cualquier cosa: basta con hacerla para dos.
- Dejar el cuarto plato para el vigilante: **nada**. La pequeña lo tapa con otro plato, para que llegue caliente, y sale corriendo hacia arriba.

### 212. Las postales del glaciar (`glacier_postcards`)

Etapa 1: En la pared de hielo alguien ha ido metiendo postales. Se leen desde fuera, un poco torcidas: «Todo bien. Hace frío». «Todo bien. Hace más frío». «Todo bien. He conocido a alguien». A partir de ahí hay dos letras distintas en cada postal. La última está a medio congelar, y el lápiz sigue dentro del hielo, apuntando al siguiente renglón.

- Escribir la que sigue: **+3 de suerte**. «Todo bien», pones, porque es lo que se pone. Un copo de luz aterriza en la punta del lápiz y, con mucho cuidado, le añade un corazón.
- Romper el hielo [7 vida]: **+95 de oro**. Detrás de las postales había una mochila, y en la mochila, el dinero para el billete de vuelta. Dos billetes.
- Leerlas hasta el final: **nada**. «Todo bien» son muchas cosas. Te las llevas todas puestas.

### 213. La nieve que contesta (`avalanche_choir`)

Etapa 1: Un muñeco de nieve te hace señas para que no hables. Señala el alud, quieto sobre sus cabezas como una ola que se lo está pensando. Señala la campana de aviso, y niega con la cabeza. Luego saca de alguna parte un abanico de cartas y, en absoluto silencio, reparte. Lleva un montón de tiempo esperando rival.

- Jugar una partida muda [25 oro]: **+1 de suerte, eliges 1 de 3 cartas de 3★ o más**. Gana él. Lo sabes porque se le ensancha la sonrisa de carbón. Te regala la carta con la que te ganó, que es la manera elegante de presumir.
- Tocar la campana [12 vida]: **+135 de oro**. El alud baja, educado y total. Cuando sales a la superficie el paisaje es otro, y donde estaba el muñeco hay un sombrero, y donde estaba el refugio, una caja fuerte abierta por el golpe.
- Irte de puntillas: **nada**. Cruje un poco. El muñeco se tapa los ojos. No pasa nada.

### 214. La armadura de lana (`knitted_armor`)

Etapa 1: La morsa teje armaduras. De lana, sí. No paran las espadas, admite, pero ¿tú sabes lo que hace una espada cuando se encuentra un punto de arroz bien prieto? Se lo piensa. Mucha gente vive gracias a ese segundo en que la espada se lo piensa. Te toma medidas con la mirada y elige un color que no te favorece en absoluto.

«Levanta los brazos. Más. Como si te rindieras.»

- Encargarle un jersey [60 oro]: **+1 de Destreza para siempre**. Pica en el cuello y te queda largo de mangas. La primera hoja que te roza duda, y en ese segundo ya no estás donde estabas.
- Sostenerle la madeja: **+20 de vida**. Es un trabajo de dos horas que consiste en estar quieta/o y caliente mientras alguien te cuenta su vida. Tendrían que darlo en los hospitales.
- Tirar del hilo suelto [5 vida]: **+75 de oro**. Tiras y tiras. Se deshace una armadura, dos, un tapiz, y por fin asoma lo que envolvían. La morsa te clava una aguja, sin rencor y hasta el fondo.
- Decir que tienes calor: **nada**. «Eso dicen todos», contesta, y empieza la bufanda.

### 215. El rey de ayer (`king_of_yesterday`)

Etapa 1: En el trono hay una armadura vacía que gobierna ayer. Dicta leyes para ayer, recibe embajadores de ayer y mañana mandará ajusticiar a los traidores de ayer. No es que esté loca: es que el calendario del castillo se congeló. Te concede audiencia. Puedes pedir lo que quieras, siempre que sea algo que ya haya pasado.

«Concedido. Fue concedido. Lo habré concedido.»

- Pedir que ayer descansaras: **+35 de vida**. «Concedido.» Y ayer, que tú recuerdas perfectamente como una pesadilla, resulta que dormiste. Se te nota en la cara.
- Pedir que ayer te entrenaras [12 vida]: **mejoras una carta que eliges**. Aparecen las agujetas de golpe. Y con ellas, lo aprendido.
- Pedir que ayer fueras rica/o [4 vida máxima]: **+190 de oro**. Lo fuiste. Un poco mayor también, por lo visto: la riqueza de ayer cansa como cualquier otra.
- Arrancar una hoja del calendario: **nada**. La armadura se levanta, desorientada. «Hoy», dice, como quien prueba una fruta. Se le cae la corona.

### 216. El pintor ciego de nieve (`snowblind_painter`)

Etapa 1: El hielo le quemó los ojos y desde entonces pinta mejor. Trabaja con los dedos sobre una lámina transparente y te pide que le describas lo que hay delante. Le dices: una montaña, una torre, unas nubes. «No», contesta, «lo que hay». Vuelves a mirar. Tardas. Hay una montaña que tiene miedo, una torre que presume y una nube con forma de nada en absoluto.

- Describirte a ti misma/o: **+2 de suerte, mejoras una carta que eliges**. Es lo más difícil que has hecho en toda la semana. Él pinta sin interrumpirte. En el retrato llevas la espada en la otra mano, y al probarla así entiendes por qué.
- Comprarle un cuadro para revenderlo [45 oro] (65% éxito): **+170 de oro**. El primer marchante que te cruzas se echa a llorar y te paga sin contar. Si falla, **nada**. El primer marchante que te cruzas lo sostiene del revés, y también del derecho. No hay diferencia. Al menos es ligero.
- Decirle que es precioso: **nada**. «Eso no es lo que hay», dice. Pero sonríe.

### 217. La guarnición de marionetas (`puppet_garrison`)

Etapa 1: Cuando los soldados desertaron, el capitán talló otros. Son de madera, llevan uniforme y cumplen a rajatabla. Luego el capitán también se fue. Los muñecos siguen con el cambio de guardia, la revista y la corneta, y por la noche, cuando creen que nadie los ve, uno saca los hilos del bolsillo y los demás se los van probando, a ver qué se siente.

- Pasarles revista: **+40 de oro, +2 de suerte**. Corriges un botón, alisas una solapa y dices «descansen». Setenta suspiros de madera. Alguien te entrega la paga del capitán, que no la había reclamado.
- Cortar los hilos [9 vida]: **+2 de suerte, pierdes una carta que eliges**. Se los quitas de las manos y los quemas. Entre las cenizas se va también una costumbre tuya que nunca habías decidido tener.
- Enrolarte una noche [6 vida]: **eliges 1 de 3 cartas de 3★ o más**. Imaginaria, frío y una sopa de serrín. Al amanecer te licencian con honores y con un secreto de cuartel.
- Saludar y seguir: **nada**. Setenta manos a setenta sienes. Toc.

### 218. El reloj que pide perdón (`clock_that_apologizes`)

Etapa 1: Este reloj da la hora y se disculpa. «Las cinco. Lo siento.» No puede evitarlo: cada minuto que marca es uno que alguien pierde, y él lo sabe, porque los oye caer dentro. El relojero le ha quitado la campana, le ha tapado la boca y le ha puesto un paño encima. Se lo oye igual, por debajo, muy educado. «Las cinco y uno. Lo siento muchísimo.»

- Perdonarlo: **+18 de vida, +1 de suerte**. Tarda en entenderlo. Da las cinco y dos sin decir nada más, y el relojero, que llevaba años con dolor de cabeza, te besa las manos.
- Pedirle unos minutos de vuelta [30 oro]: **+4 de vida máxima**. Rebusca en su caja. Te devuelve cuatro, un poco arrugados, y uno que no era tuyo pero que nadie ha reclamado.
- Preguntarle la hora: **nada**. «Tarde», dice. «Perdona.»

### 219. La cueva con sala de espera (`bear_dentist_queue`)

Etapa 1: En la cueva del trol hay sillas, revistas viejas y un cartel: «Se le comerá por orden de llegada». Delante de ti esperan un caballero, dos cabras y una señora con un pastel. Nadie protesta. El caballero te deja su asiento. La señora comenta que el trol va con retraso porque tiene el estómago delicado, y que en el fondo da pena.

- Llevarle una infusión: **+45 de oro, +12 de vida**. «¿Para mí?», dice el trol, y se le cae el babero. La consulta se suspende por hoy. Las cabras te invitan a merendar.
- Colarte [10 vida]: **eliges 1 de 3 cartas de 3★ o más**. «Yo solo era una pregunta», gritas, y entras. Sales por el otro lado de la cueva un poco masticada/o y con lo que el caballero anterior ya no iba a necesitar.
- Dar tu turno a la señora del pastel: **nada**. Te lo agradece muchísimo. Demasiado, si lo piensas.

### 220. El arpa de carámbanos (`ice_harp`)

Etapa 1: Los carámbanos cuelgan por tamaños y la sirena de las cumbres los toca con una cuchara. Suena como si alguien se acordara de ti. Pero se está derritiendo: con cada nota cae una gota, y hoy es el primer día templado en un siglo. Le quedan, calcula, dos canciones. Está decidiendo cuáles.

«Una es para mí. La otra puede ser para ti, si la pides bien.»

- Pedir una de cuna: **+40 de vida**. No llegas al final. Te despiertas con la cara apoyada en un charco tibio, y del techo cuelga un solo carámbano, el más pequeño, que ella no ha querido tocar.
- Pedir una de guerra [10 vida]: **+1 de Fuerza para siempre**. La cuchara golpea como un tambor. El hielo estalla en la última nota y las esquirlas te dejan en la piel una partitura diminuta que late cuando te enfadas.
- Que toque las dos para ella: **nada**. Te sientas a escuchar. En la segunda, sin mirarte, mete tu nombre.

### 221. El sindicato de los perros de trineo (`sled_dogs_union`)

Etapa 1: Los perros del trineo están en huelga. Piden pescado los jueves, que se deje de decir «vida de perros» como si fuera algo malo y que el amo pruebe a tirar un rato. El amo lleva tres días sentado en el trineo, con el látigo sobre las rodillas y una dignidad que se le está llenando de nieve. Una perra negra que echa humo por la nariz te cede la palabra.

«Guau.» (el resto de la asamblea asiente)

- Mediar en el conflicto: **+70 de oro, +1 de suerte**. Pescado los martes y los jueves, y el amo tira en las cuestas. Lo firman con la pata. Descubres que se te da bien, y que a los mediadores se les paga.
- Ponerte los arneses [8 vida]: **mejoras una carta que eliges**. Tiras un kilómetro. Te arden las piernas. La perra corre a tu lado, corrigiéndote el paso con el hombro, y a la vuelta ya no corres como antes.
- Donar a la caja de resistencia: **nada**. La caja es un gorro. Lo pasan sin mirarte, para no comprometerte.

### 222. El duelo de los que se parecen (`mirror_twin_duel`)

Etapa 1: Dos espadachines idénticos se baten desde el alba porque uno es el reflejo del otro y ya nadie sabe cuál. El que gane, han acordado, será el de verdad. Pero no gana ninguno, claro. Se detienen al verte, jadeando al mismo tiempo, y te ofrecen el arma por la empuñadura, los dos a la vez, con la misma mano. No. Con la mano contraria.

«Decídalo usted. Rápido, que se nos está pasando el valor.»

- Decir que los dos: **+4 de suerte**. Bajan la espada. Uno se ríe, y un instante después se ríe el otro, y por primera vez no ha sido a la vez. Se dan la mano como dos desconocidos.
- Batirte con uno [12 vida]: **eliges 1 de 3 cartas de 4★ o más**. Aprendes su estocada porque te la clava. El otro, al verlo, suelta un «¡ay!» y se lleva la mano al mismo sitio.
- Romper el espejo [7 vida]: **+120 de oro**. Se acabó el problema. En el hueco había una bolsa, y en el suelo un espadachín solo, que te da las gracias mirando a un lado, donde ya no hay nadie.
- Declarar un empate: **nada**. «Eso ya lo teníamos», dicen.

### 223. La pastora de nubes (`cloud_shepherdess`)

Etapa 1: Baja del techo una escalera de cuerda. Arriba, entre las vigas, una pastora guarda un rebaño de nubes pequeñas que se le colaron por una ventana en otoño. Son dóciles, pero comen: esta semana se han comido una bandera, el humo de cuatro cocinas y parte de su voz, así que te lo explica con las manos. Hay que ordeñarlas antes de que lluevan.

- Ayudar con el ordeño: **+20 de vida, +1 de suerte**. Hay que ser paciente y no pensar en cosas pesadas. Sale una leche fría que sabe a altura. Te bebes un cubo entero.
- Esquilar una [30 oro]: **+1 de Destreza para siempre**. La lana de nube no abriga: aligera. Te haces unas plantillas. A partir de ahora vas a llegar medio segundo antes a todas partes.
- Preguntar cuál es la negra: **nada**. Señala una, al fondo, castigada. Relampaguea un poquito, avergonzada.

### 224. El hacha jubilada (`widow_maker_axe`)

Etapa 1: El verdugo se jubila. Hay una tarta. El hacha, colgada en la pared con un lazo, no lo lleva tan bien: gotea, vibra, pregunta con un zumbido si mañana de verdad que nada. El verdugo se ha quitado la capucha y resulta que tiene cara de panadero. Busca a alguien que se quede con ella. Alguien que no la use mucho, pero que tampoco la deje sola.

«Le gustan los sitios secos y que le hables.»

- Adoptar el hacha [13 vida]: **eliges 1 de 3 cartas de 4★ o más**. Te prueba en el brazo, por conocerte. Luego se acomoda en tu espalda con un suspiro de acero. El verdugo se queda mirando el hueco en la pared mucho rato.
- Comer tarta: **+24 de vida**. Es buenísima. La ha hecho él. En la carrera equivocada se pierden muchos talentos.
- Comprarle la capucha [40 oro]: **+3 de suerte**. Por dentro, bordado, pone: «Perdona». Lo pone cientos de veces, en letra pequeñita.
- Brindar por él: **nada**. «Por los que se fueron», dice. Hay un silencio larguísimo. «Hala, otro trozo.»

### 225. La tumba que apunta (`compass_grave`)

Etapa 1: En el cementerio de los exploradores las tumbas no miran al este, como manda la costumbre. Cada una apunta hacia donde quería llegar el que está dentro. Hay lápidas mirando a mares que se secaron, a ciudades inventadas y, muchas, a casa. Una, la más nueva, gira despacio sobre sí misma, chirriando. Ese no lo tenía claro.

- Señalarle un rumbo: **+3 de suerte**. Clavas un palo para que se quede quieta. Has elegido por él, y a lo mejor te equivocas. Pero el chirrido cesa, y del suelo sube algo parecido a un bostezo.
- Seguir la dirección de la más antigua [8 vida]: **+110 de oro**. Doscientos pasos sobre hielo delgado y ahí está: lo que buscaba. Se quedó a doscientos pasos. Es una caja, y no es lo importante de esta historia.
- Ver adónde apuntas tú: **nada**. Te colocas derecha, con los brazos pegados. Luego, por si acaso, das medio giro.

### 226. El maestro de la noche larga (`polar_night_school`)

Etapa 1: Aquí la noche dura seis meses y el maestro aprovecha para dar una sola clase. Va por la mitad. Trata de cómo encender una vela. Lleva tres meses explicando la cera, y en los pupitres solo queda un aprendiz, abrigadísimo, que toma apuntes de todo, incluidas las toses. En la pizarra pone: «Mañana, la mecha».

«Siéntese. Aún está a tiempo de no haber entendido nada.»

- Quedarte hasta la mecha [6 vida]: **+1 de suerte, mejoras una carta que eliges**. Pierdes la noción del tiempo y la de los pies. Pero cuando por fin acerca la llama, y prende, lo entiendes. No la vela. Todo lo demás.
- Copiar los apuntes [20 oro]: **eliges 1 de 3 cartas de 3★ o más**. «Página cuatrocientos: tos.» Entre toses hay oro. El aprendiz te cobra poco, porque ya le duele la mano.
- Encender una vela: **nada**. Se hace un silencio espantoso. Tres meses. El aprendiz cierra el cuaderno muy despacio.

### 227. El soldado que descongelaste (`thawed_soldier`)

Etapa 1: Te sientas junto a una columna de hielo a encender un fuego, y al rato la columna dice «gracias». Se deshace, gotea, tose. Es un abanderado de una guerra que terminó hace trescientos años. Pregunta quién ganó. Te mira con tantas ganas de que hayan sido los suyos que te das cuenta de que no se te ocurre siquiera qué bandos había.

«Dígamelo deprisa. Así, como quien arranca una venda.»

- Decirle que ganaron los suyos: **+3 de suerte**. Llora, se ríe, te abraza con la bandera y te empapa. No sabes si has mentido. Nadie vivo lo sabe.
- Decirle que terminó: **+15 de vida, +2 de vida máxima**. «Terminó», repite. Se sienta. Extiende las manos hacia el fuego, una y luego la otra. «Entonces ya puedo tener frío.»
- Pedirle la paga atrasada a medias: **+130 de oro**. Trescientos años de sueldo más dietas. El tesorero de piedra del castillo lo comprueba dos veces y, crujiendo, paga.
- Apagar el fuego: **nada**. Te mira, comprende y se coloca otra vez en posición. «Avíseme», dice, ya con la barba blanca.

### 228. La consigna de los sueños (`lost_and_found_dreams`)

Etapa 1: Consigna de sueños olvidados al despertar. Los guardan en taquillas, por fecha, y laten un poco a través del metal. La encargada es una cosa luminosa que flota y habla bajito para no despertar a ninguno. Te entrega una llave sin que se la pidas. Es de una taquilla pequeña, abollada, con una pegatina de un dragón. La fecha es de cuando tenías seis años.

- Abrirla: **+6 de vida máxima**. Volabas. Eso era todo. Volabas muy bajito, por un pasillo, y no te sorprendía. Lo recuerdas entero y ya no se te va a volver a olvidar.
- Abrir la de otra persona [9 vida]: **eliges 1 de 3 cartas de 4★ o más**. Es una pesadilla de alguien muy hábil. Sales con el corazón en la boca y las manos sabiendo hacer una cosa que no deberían.
- Devolver la llave: **+80 de oro**. «Casi nadie la devuelve», susurra. Hay una gratificación para esos casos. Lleva tu nombre desde hace mucho.
- Pegar otra pegatina: **nada**. Un caballo, esta vez. Para que el dragón no esté solo.

### 229. El huerto de cristal (`glass_orchard`)

Etapa 1: Los manzanos son de cristal y dan manzanas de cristal. Un tótem con tres caras vigila el huerto: una ríe, otra duerme y la tercera no te quita ojo. La fruta no se come, se escucha. Dentro de cada manzana quedó encerrado el ruido del día en que maduró. Acercas una a la oreja: niños, una carreta, alguien que grita que ya está la cena.

- Llevarte la que tiene una risa [25 oro]: **+22 de vida, +1 de suerte**. La llevas en el bolsillo. Cada vez que choca con algo se ríe, y contra eso no hay dolor que aguante mucho.
- Romper la más grande [8 vida]: **+125 de oro**. Contenía una tormenta. Cuando amaina, el suelo está lleno de semillas de cristal, y los vidrieros se las disputan.
- Sacudir una rama: **nada**. Suena un verano entero. Las tres caras, por una vez, cierran los ojos.

### 230. El puente a medias (`unfinished_bridge`)

Etapa 1: Los escarabajos albañiles construyen un puente desde este lado del abismo. Desde el otro lado, hace años, también empezaron uno. Se ve en la niebla, precioso, apuntando un poco más a la izquierda. Falta poco para que los dos equipos se den cuenta. El capataz te enseña el plano con orgullo, y tú buscas la manera de decírselo.

- Decírselo: **+35 de oro, +2 de suerte**. El capataz mira el plano. Mira el abismo. Mira el plano. «Haremos una curva», dice al fin, y es la mejor idea que ha tenido nadie en esta obra.
- Saltar de uno al otro (65% éxito): **+120 de oro, +1 de suerte**. Vuelas un instante larguísimo. Al otro lado te reciben con vítores y con el jornal de la semana: eres la primera/el primero en estrenar el puente. Si falla, **−13 de vida**. La diferencia era de dos metros. Tú saltaste uno y medio.
- Admirar la obra: **nada**. «Sólida, ¿eh?» Muy sólida. Solidísima.

### 231. El vaho (`tax_on_breath`)

Etapa 1: Con el frío, el aliento se ve, y lo que se ve se puede gravar. Un recaudador con balanza pesa el vaho de los transeúntes. La gente cruza la plaza conteniendo la respiración, morada, saludándose con la cabeza. Un niño suelta una carcajada y su padre, pálido, busca la cartera. El recaudador te mira la boca.

- Pagar por respirar [25 oro]: **+20 de vida, +2 de suerte**. Pagas por adelantado un minuto entero y respiras tan hondo, tan despacio y tan a la vista de todos que la plaza se detiene a mirar. Alguien aplaude. Alguien, sin querer, suspira.
- Cruzar sin respirar [6 vida]: **+60 de oro**. Llegas al otro lado viendo estrellas. En la esquina, los que apostaban por ti te pasan tu parte.
- Pedirle un recibo: **nada**. «¿Por qué concepto?» No te sale la palabra sin soltar vaho. Te vas con las mejillas infladas.

### 232. La loba que aprende a leer (`wolf_who_reads`)

Etapa 1: Una loba está sentada frente a un libro abierto, con una pata sobre la página para que el viento no la pase. Va muy despacio. Gruñe las consonantes. Al verte se avergüenza, pero no se va: te señala con el hocico una palabra, una sola, que lleva toda la tarde sin poder. Es un cuento. Salen un bosque, una abuela y un lobo. Todavía no ha llegado al final.

- Leérselo en voz alta: **+14 de vida, +2 de suerte**. Cambias el final sobre la marcha. La loba te mira. Mira el libro. Sabe contar páginas, y sabe que faltan. Te lame la mano de todas formas.
- Enseñarle esa palabra: **mejoras una carta que eliges**. Es «hambre». La repite diez veces, cada vez mejor. A cambio te enseña lo suyo: cómo se espera, y cuándo se salta.
- Cerrarle el libro con suavidad: **nada**. «Este no», le dices. Rebuscas y le dejas otro, uno de barcos.

### 233. El ejército que hiberna (`hibernating_army`)

Etapa 1: Ochocientos guerreros duermen en nichos, envueltos en pieles. El trato con su diosa era que despertarían para la última batalla. La que los cuida, la única que se quedó despierta por sorteo, tiene ya el pelo blanco y se aburre a muerte. Te enseña el cuerno. Es enorme. Lo limpia todas las mañanas. No lo ha tocado nunca, pero lo limpia de una manera que da un poco de miedo.

«¿Y si la última batalla fuera… una pequeña?»

- Hacerle el relevo una noche: **+10 de vida, eliges 1 de 3 cartas de 3★ o más**. Duerme por primera vez en cuarenta años. Tú vigilas ochocientos sueños, y al alba uno de ellos, sin abrir los ojos, te enseña un golpe.
- Soplar el cuerno flojito [11 vida]: **+1 de Fuerza para siempre**. Es apenas un hilo de sonido. Ochocientas manos se cierran a la vez sobre ochocientas empuñaduras. La tuya también. Luego todo vuelve a dormirse, menos lo de tu mano.
- Registrar los nichos: **+140 de oro**. Se durmieron con el botín puesto. La vigilante mira para otro lado: es lo más emocionante que le ha pasado.
- Contarle qué tiempo hace fuera: **nada**. Quiere saberlo todo. Hasta el tipo de nube.

### 234. La clase de natación (`lava_ferry_school`)

Etapa 1: Una salamandra da clases de natación en el lago de lava. Tiene silbato, tiene toalla y no tiene alumnos: los que había no pasaron del primer largo. No comprende la falta de interés. Te ofrece una clase de prueba gratis, te asegura que lo importante es relajarse y añade, tras un silencio, que lo de respirar tampoco ayuda tanto como dicen.

«¡Sin miedo! ¡El miedo flota, tú también!»

- Meter un pie [9 vida]: **+1 de Fuerza para siempre**. Un segundo. Un segundo eterno. Cuando lo sacas, la bota ha desaparecido y el pie, endurecido como una herradura, pisa el mundo de otra manera.
- Hacer solo el calentamiento: **+20 de vida**. Brazos arriba, giros de cuello, respirar por la nariz. Sales sudada/o y como nueva/o. «El agua, otro día», concede.
- Decir que acabas de comer: **nada**. «¡Dos horas de digestión!», grita. «¡Aquí la espero!» Y la espera.

### 235. Las cerillas de la inclusa (`ember_orphanage`)

Etapa 1: En la inclusa de las brasas acuestan a las cerillas en cajas de veinte. Hay una que no puede dormir: tiene miedo de encenderse sin querer. La celadora, una brasa gorda y paciente, le ha explicado mil veces que para eso ha nacido. «Ya», dice la cerilla, «pero es que solo es una vez». La celadora no tiene respuesta para eso. Te mira a ti.

«¿Merece la pena? Usted que ha visto luz de cerca.»

- Decirle que sí: **+10 de vida, +3 de suerte**. Se queda pensando. Luego te pregunta cómo es una sombra. Le haces un perro con las manos contra la pared, a la luz de sus hermanas mayores, y se duerme antes de que ladre.
- Decirle que no lo sabes: **+4 de vida máxima**. «Yo tampoco», dice, aliviada. «Creía que era la única.» Se acurruca contra tu mano y te deja en la palma un calorcito que no se apaga.
- Llevarte la caja [6 vida]: **+40 de oro, eliges 1 de 3 cartas de 3★ o más**. Veinte cerillas, veinte oportunidades. La celadora no te grita. Hubieras preferido que te gritara.
- Soplarle un beso: **nada**. Con cuidado. Muy de lejos.

### 236. La factura del infierno (`hammer_debt`)

Etapa 1: El capataz de la forja te entrega una factura a tu nombre. Concepto: calor. Has estado usando su calor desde que entraste en el piso, y no poco, a juzgar por el sudor. Firma el recibo un tal «Horno Número Seis», que se asoma por una puerta lateral y confirma con la cabeza que sí, que eras tú, que te recuerda perfectamente.

- Pagar [45 oro]: **mejoras una carta que eliges**. «¿Tan fácil?», dice el capataz, y se queda sin saber dónde poner las manos. Por educación, el Horno Número Seis te retoca la hoja.
- Pagar en especie [12 vida]: **+160 de oro**. Un turno de doce horas en la boca del horno. Sales con las cejas de menos y con tu primer sueldo. Resulta que no pagaban nada mal: es que nadie llegaba vivo a cobrar.
- Reclamar por exceso de calor (50% éxito): **+120 de oro**. El capataz lee la hoja de reclamaciones. Nunca había visto una. Se la quiere quedar de recuerdo y te paga por ella. Si falla, **−11 de vida**. «Tiene razón», dice el Horno Número Seis. «Le quito un poco.» Y te quita un poco.
- Hacerte la fría/el frío: **nada**. Tiritas con mucho arte. El Horno Número Seis, ofendido, da un portazo.

### 237. El fénix cansado (`phoenix_retirement`)

Etapa 1: Va por la vida número mil cuarenta y uno y está harta. Nacer, arder, nacer. Ha hecho cuentas: ha dado el primer paso mil cuarenta y una veces, y nadie recuerda ninguno. En el nido hay una manta, un termo y un cartel que dice «Se traspasa». No quiere dinero. Quiere que alguien se quede hasta el final y luego, cuando vuelva a ser un polluelo ridículo, se lo cuente todo.

«No me digas que brillé mucho. Dime si tuve frío.»

- Quedarte hasta el final [15 vida]: **+9 de vida máxima, +2 de suerte**. Arde despacio, como quien apaga una luz al salir. Le sujetas el ala. Horas después, una cosa pelada y húmeda pía entre las cenizas, y tú, con la voz rota, empiezas: «No tuviste frío».
- Tomar una pluma antes de que arda: **una carta que eliges se vuelve dorada**. Te la da ella misma. «Total, me crecen otras.» Lo que la pluma roza se vuelve de oro.
- Decirle que descanse: **nada**. Se ríe. Es un sonido como de leña seca. «Eso hago, criatura. Eso es lo que hago.»

### 238. El barbero de las llamas (`molten_mirror_barber`)

Etapa 1: El diablillo peina el fuego. Tiene seis hogueras en la sala de espera, leyendo revistas que no les duran nada, y a una séptima en la silla, muy nerviosa, que quiere un cambio. Te ofrece asiento. Cortar no puede cortarte, porque se le ha olvidado cómo se trata a la gente sólida, pero asegura que un poco de volumen le vendría bien a cualquiera.

«¿Lo de siempre?» (no se conocen de nada)

- Pedir algo atrevido [7 vida]: **+4 de suerte**. Sales con el pelo humeante y peinado hacia arriba. Es absurdo y te queda de maravilla. El mundo, al verte, decide portarse un poco mejor.
- Barrer los recortes: **+85 de oro**. En el suelo de esta barbería, los mechones se enfrían y se vuelven cobre. Nadie los había barrido nunca.
- Pedir solo una revista: **nada**. Página treinta y uno. No: ceniza.

### 239. La portera del volcán (`volcano_landlady`)

Etapa 1: El volcán es un edificio de alquiler. En el primero viven los humos; en el segundo, los temblores, que ponen la música altísima; en el ático no vive nadie desde la última erupción. La portera, con rulos, friega la escalera de basalto y te cuenta lo del ático en voz baja, como si el volcán pudiera oírla. Enseña una llave. Está caliente.

«Vistas al cielo y una explosión cada doscientos años. ¿Es usted de sueño profundo?»

- Pasar una noche en el ático (70% éxito): **+45 de vida, +3 de vida máxima**. Se ve el cielo. El de verdad, con estrellas y todo. Lloras un poco, duermes nueve horas y a la mañana siguiente la portera te sube un café. Si falla, **+60 de oro, −16 de vida**. Se ve el cielo. Se ve cada vez más de cerca. La portera, desde abajo, grita que la fianza te la devuelve.
- Subirles las quejas a los temblores [8 vida]: **+1 de Destreza para siempre**. Abren la puerta bailando. No quieres, pero bailas. A la hora ya no hay suelo que consiga tirarte.
- Dejar propina a la portera: **nada**. La mete en el escote. «A usted la aviso cuando vaya a pasar.»

### 240. La capilla de obsidiana (`black_glass_chapel`)

Etapa 1: En la capilla de obsidiana no se reza: se confiesa el futuro. El inquisidor, sin hierro ni hoguera, solo pregunta qué vas a hacer mal. Los fieles hacen cola para absolverse de cosas que aún no han pasado, y salen ligeros, peligrosísimos. El reflejo de la pared negra se adelanta un poco a ti: ya está arrodillado.

«Con calma. Todavía eres inocente. Aprovechemos.»

- Confesar una venganza [10 vida]: **+1 de Fuerza para siempre**. La cuentas con detalle: el golpe, el nombre. «Absuelta/o», dice. Al salir notas el brazo suelto, como si ya no tuviera que pedir permiso.
- Confesar un robo: **+130 de oro**. «¿Cuánto?» Dices una cifra. Te absuelve. Te das la vuelta y el cepillo de la capilla está abierto, a la altura justa de tu mano. Sería feo mentirle a un inquisidor.
- Confesar que tienes miedo: **+2 de suerte, pierdes una carta que eliges**. Es lo único que no necesita perdón, dice, y te quita de las manos otra cosa, que sí.
- Decir que te portarás bien: **nada**. En la pared, tu reflejo tose.

### 241. La canción de los fuelles (`bellows_lullaby`)

Etapa 1: El fuelle grande de la sala de máquinas ronca. Con cada ronquido, el fuego de treinta hornos sube y baja, y toda la planta trabaja al compás de su siesta. Los fogoneros van en calcetines. Si se despierta, sopla; y si sopla con el susto del despertar, adiós planta. Llevas las botas de clavos. Todos te están mirando las botas.

- Quitártelas y tumbarte a su lado: **+30 de vida**. Es como dormir contra el costado de una ballena. Treinta fogoneros en calcetines velan tu sueño, porque ahora también dependen de él.
- Robar la caja mientras duerme (60% éxito): **+180 de oro**. Un ronquido, un paso. Un ronquido, un paso. La última moneda la sacas justo cuando se da la vuelta. Si falla, **−14 de vida**. Estornudaste tú. No fue ni el fuelle. Estornudaste tú.
- Andar al compás del ronquido: **nada**. Cruzas la planta como si bailaras. Un fogonero te lanza un beso mudo.

### 242. La médica de las máquinas (`rust_doctor`)

Etapa 1: En esta consulta solo atienden máquinas. Hay un reloj con arritmia, un molinillo que ha dejado de comer y una caja de música con la voz tomada. La doctora te ausculta por no hacerte el feo, apoya la oreja y se incorpora despacio. «Criatura», dice, «tú llevas años funcionando con una pieza que no es tuya».

«No duele quitarla. Duele lo que estaba tapando.»

- Quitarla: **+5 de vida máxima, pierdes una carta que eliges**. Es una culpa pequeña, de latón, perfectamente encajada. Al sacarla se oye un clic, y algo que llevaba años forzado empieza a girar solo.
- Pedir un ajuste general [55 oro]: **+10 de vida, mejoras una carta que eliges**. Aprieta aquí, engrasa allá. «Vuelve a los diez mil kilómetros», te dice, y anota tu número de serie.
- Donar una pieza al reloj [9 vida]: **+5 de suerte**. Le das un latido. El reloj lo prueba. Tic. Te mira como solo miran los que te deben una vida entera.
- Sentarte en la sala de espera: **nada**. El molinillo apoya la cabeza en tu hombro. Está muy flojito.

### 243. La biblioteca ignífuga (`dragon_librarian`)

Etapa 1: Al dragón de hielo lo han contratado de bibliotecario en el piso de los incendios, y es feliz. Presta libros a quien sepa devolverlos. Los de esta sala están escritos en placas de bronce porque los de papel, dice con un escalofrío, aquí son «lecturas de un solo uso». Te mira las manos por si están pegajosas. Te pide el carné. Le basta con que hayas leído algo alguna vez y te acuerdes.

«Chissst. Los de Historia se despiertan enfadados.»

- Pedir un manual de combate [70 oro]: **eliges 1 de 3 cartas de 4★ o más**. Pesa como una puerta. Lo lees de pie, porque sentada/o te aplastaría. Te lo sella en el dorso de la mano para que no pierdas la página.
- Pedir una novela: **+24 de vida, +1 de suerte**. Es de amor, y es malísima, y no puedes parar. Dos horas después levantas la vista: el dragón la está leyendo por encima de tu hombro, muy quieto, para no gotearte.
- Devolver un libro ajeno: **+60 de oro, +2 de suerte**. Lo encontraste tirado hace dos pisos. Ciento diez años de retraso. El dragón lo abraza, y te da a ti la recompensa que tenía prometida.
- Hablar en voz normal: **nada**. El silencio que se hace pesa toneladas. Sales sobre las puntas de los pies.

### 244. El rancho de los becerros (`golden_calf_ranch`)

Etapa 1: En este rancho crían becerros de oro. Son mansos, pesan muchísimo y no hay forma de que coman pasto. El toro de bronce que los vigila tiene un problema de personalidad: de joven lo adoraron, y no lo ha superado. Se coloca de perfil. Sube una pezuña a una roca. Espera. Al rato te mira de reojo, por ver si ya te has arrodillado.

- Adorarlo un poquito: **+70 de oro, +2 de suerte**. Una genuflexión rápida y un «oh». Se le empañan los ojos de metal. Uno de los becerros, emocionado, suelta una bosta. También es de oro.
- Ordeñar una vaca de oro [7 vida]: **+30 de vida, +1 de suerte**. Es lento, es caliente y es exactamente lo que imaginas. Lo que llena el cubo brilla, espeso, y te deja como nueva/o por dentro.
- Llevarte un becerro [14 vida]: **+210 de oro**. Pesa como una mala decisión. A los cien metros, el toro te alcanza. A los doscientos, te suelta. El becerro, muy digno, se queda contigo hasta el prestamista.
- Decir que eres de otra religión: **nada**. «¿Y cómo es él?», pregunta el toro, dolido. «¿Es más alto?»

### 245. La calígrafa de ceniza (`ash_calligrapher`)

Etapa 1: Escribe con el dedo sobre una bandeja de ceniza caliente. Una palabra, la mira, sopla, y otra. Dice que solo vale la pena escribir lo que se puede borrar de un soplido, porque obliga a decirlo bien. Lleva buscando una palabra desde antes de quedarse calva. La tiene, cree, a tres soplidos de distancia. Le gustaría ver cómo escribes tú.

- Escribir tu nombre: **+2 de suerte, +1 de Destreza para siempre**. Te corrige la muñeca. Otra vez. Otra. A la décima, el trazo sale solo, sin ti, y la ceniza se queda quieta como si le diera pena moverse.
- Escribir el nombre de tu enemigo [8 vida]: **eliges 1 de 3 cartas de 4★ o más**. Ella lo lee, asiente y no sopla: te deja soplar a ti. Hace muchísimo frío durante un instante.
- Soplar por ella: **+90 de oro**. La ceniza se levanta entera y, debajo, en el fondo de la bandeja, hay monedas de todos los que le compraron palabras y no volvieron a recogerlas.
- No interrumpirla: **nada**. Sopla. Escribe. Sopla. Le faltan dos.

### 246. El día que nevó ceniza (`slag_midwinter`)

Etapa 1: Nieva ceniza, y el coloso de escoria, que no ha visto nieve en su vida, sale a jugar. Hace una bola del tamaño de una casa. Mira alrededor, buscando con quién. Los demás habitantes del piso han cerrado las ventanas. Solo quedas tú en mitad de la plaza, y a él se le ilumina la cara, que en su caso es literal.

«¿PUEDO?»

- Hacer un muñeco con él: **+16 de vida, +2 de suerte**. Tres bolas, dos piedras, una chimenea por nariz. Lo mira con la cabeza ladeada. «SE PARECE A MÍ», dice, y se lo dice al muñeco.
- Guerra de bolas [10 vida]: **mejoras una carta que eliges**. Un solo impacto. Es suficiente. Pero en el vuelo, que es largo, tienes tiempo de corregir tres errores de tu postura.
- Cerrar tú también la ventana: **nada**. No tienes ventana. Te haces la muerta/el muerto. Te cubre con una manta de ceniza, preocupadísimo.

### 247. El museo de cera (`wax_museum_fire`)

Etapa 1: ¿A quién se le ocurre un museo de cera en el piso del fuego? Las figuras gotean. La reina ya no tiene nariz, el héroe se ha ido inclinando hasta apoyarse en el villano, y el director corre de una a otra con un abanico. Lo peor es que mejoran: ahora que se están deshaciendo, todas parecen a punto de decir algo.

- Ayudar con el abanico: **+55 de oro, +10 de vida**. Salvan a la reina, a un caballo y medio parlamento. El director te da un pase vitalicio. Al museo le quedan, calculas, tres días de vida.
- Dejar que te saquen un molde [9 vida]: **copias una carta que eliges**. Cera hirviendo, pajita en la nariz, veinte minutos. Sales con una copia de lo mejor que tienes. La figura se te queda mirando, y ya gotea.
- Quedarte con los ojos de cristal: **+115 de oro**. Era lo único que no se iba a derretir. Los llevas en un pañuelo. Notas que miran.
- Escuchar lo que dicen: **nada**. Te acercas mucho a la boca del héroe. «Calor», dice. Bueno. Era de esperar.

### 248. La chispa que se perdió de su incendio (`lost_spark`)

Etapa 1: Una chispa pequeñísima vaga entre los rosales de hierro. Se soltó de la mano de su incendio en una esquina y ahora no lo ve por ninguna parte. No llora, porque se apagaría. Te enseña cómo era: abre los bracitos todo lo que puede. Grande. Rojo. Con una risa así. Tú sabes perfectamente cuál es. Todo el piso sabe cuál es.

- Llevarla en tu lámpara: **+40 de oro, +3 de suerte**. Se duerme contra el cristal. Tres calles después la lámpara se calienta de golpe, y una pared entera de fuego se agacha, con un cuidado imposible, y te la recibe con las dos manos.
- Enseñarle a arder sola [7 vida]: **eliges 1 de 3 cartas de 3★ o más**. Un ramita. Un papel. «¿Así?» Así. Al irse ya da luz para leer, y te ha enseñado ella a ti a empezar por poco.
- Soplarle hacia donde se oye el rugido: **nada**. Va dando saltitos. Cada rosal que toca florece un segundo.

### 249. La oficina de lo que sobra (`final_tax`)

Etapa 1: Ventanilla única: «Se compra lo que ya no necesite». Un demonio con visera verde tasa lo que le vas poniendo encima. Por el primer amor, poco: hay mucha oferta. Por el olor de la casa de tus abuelos ofrece una cifra que te corta la respiración. No insiste. Solo la escribe en un papel, le da la vuelta y lo empuja hacia ti con un dedo.

«Piénselo. La mayoría no nota nada al principio.»

- Venderle el olor [7 vida máxima]: **+320 de oro**. Firmas. No notas nada. Horas después, al pasar junto a una cocina, te detienes sin saber por qué, y tampoco lo sabrás mañana.
- Venderle una carta: **+90 de oro, pierdes una carta que eliges**. «Esto no vale nada», dice, contentísimo, y te paga de más. Es la primera vez que alguien le cae bien.
- Venderle una mala costumbre [20 oro]: **+3 de suerte**. «Uy, eso tiene un coste de reciclaje.» Pagas con gusto. Al salir te das cuenta de que ya no te muerdes las uñas.
- Dar la vuelta al papel: **nada**. La cifra te sigue hasta la puerta. No mires atrás.

### 250. La riña de los dos soles (`two_suns_quarrel`)

Etapa 1: En el pozo de ventilación hay dos soles pequeños que no se hablan. Uno sale cuando el otro se pone, y se cruzan todas las tardes mirando cada uno para su lado. Una estrella caída hace de intermediaria: lleva recados. Los recados son cada vez más cortos. El de hoy dice «Bien», y la estrella no se atreve a entregarlo.

- Cambiar el recado: **+15 de vida, +4 de suerte**. Escribes: «Te echo de menos a las seis de la tarde». Aquella tarde, por primera vez en mucho tiempo, tarda en anochecer. Tarda muchísimo.
- Entregarlo tal cual [11 vida]: **+185 de oro**. El resplandor te tira de espaldas. Cuando recuperas la vista llueven pepitas: los soles, cuando gritan, sueltan oro.
- Colocarte en medio [16 vida]: **una carta que eliges se vuelve dorada**. Te atraviesan los dos a la vez. Una de tus cartas se queda con el color exacto de la discusión.
- Mirar al suelo: **nada**. Tienes dos sombras. No se llevan bien.

### 251. El montacargas (`undertow_elevator`)

Etapa 1: El montacargas tiene un ascensorista de hojalata y un solo botón, que dice «Más». No indica más qué. El ascensorista lo limpia con la manga y te invita a entrar con un gesto antiguo. Desde abajo, por el hueco, sube un aire que no huele a azufre ni a piedra: huele a sitio donde todavía no ha estado nadie.

«Hay quien se baja en el cuarto. Yo no juzgo.»

- Pulsar «Más» una vez [8 vida]: **eliges 1 de 3 cartas de 4★ o más**. Una sacudida. La puerta se abre a un pasillo que no está en el mapa, con una sola cosa en el suelo, puesta para ti. Vuelve a cerrarse antes de que veas quién la ha puesto.
- Engrasarle las poleas: **+75 de oro, +1 de suerte**. Treinta años chirriando. Cuando lo oye bajar en silencio, el ascensorista se quita la gorra. Dentro guardaba la recaudación.
- Preguntarle hasta dónde llega: **nada**. Se encoge de hombros con un chasquido. «Hasta ahora siempre ha llegado.»

### 252. El horno que escribía versos (`furnace_poet`)

Etapa 1: El horno grande ha dejado de fundir. Ahora escribe. Ha llenado las paredes de versos a carbonilla, casi todos sobre una nube que vio una vez, por una rendija, durante cuatro segundos. No sabe si rima. No sabe si las nubes son así siempre o si aquella era especial. Los obreros, en paro, los leen con la gorra en la mano.

«ERA BLANCA. PONGO “BLANCA” ONCE VECES. ¿ES MUCHO?»

- Contarle cómo son las demás: **+12 de vida, +2 de suerte**. Se lo cuentas todo: las de tormenta, las de aborregado, las rosas. El horno no escribe nada. Arde muy bajito, para no perderse palabra.
- Decirle que once está bien: **+70 de oro**. «LO SABÍA», dice. Te firma un ejemplar en una plancha de cobre. El cobre está a buen precio.
- Leer uno en voz alta: **nada**. Te tiembla la voz en la séptima «blanca». No lo esperabas.

### 253. La tumba de quien llegó primero (`tomb_of_the_first`)

Etapa 1: Es una tumba con tu nombre. No parecido: el tuyo. La fecha es de hace doscientos años. A su lado, un caballero con la armadura picada hace guardia, y al verte se arrodilla con un crujido larguísimo. Explica que aquella/aquel llegó hasta aquí sola/o. Que dijo que otra/otro vendría. Que dejó algo por si tenía frío.

«Me pidió que no le dijera cómo murió. Solo que casi.»

- Ponerte su capa [5 vida máxima]: **+1 de Fuerza para siempre, +1 de Destreza para siempre**. Te queda perfecta. Tiene los remiendos justo donde los habrías hecho tú. El caballero se levanta, te mira la espalda y se tapa la cara un momento.
- Leer su diario [8 vida]: **+2 de suerte, eliges 1 de 3 cartas de 4★ o más**. «Si lees esto», empieza, «agáchate en el tercer pasillo». La letra es la tuya. Los chistes malos también.
- Llevarte las ofrendas: **+190 de oro**. Nadie te lo reprocha: técnicamente son tuyas. El caballero, eso sí, cuenta en voz baja las que dejas.
- Dejar flores: **nada**. Pones una. Sientes algo rarísimo en la nuca, como cuando alguien, desde lejos, te da las gracias.

### 254. La máquina de arrullar (`lullaby_engine`)

Etapa 1: Fue una locomotora de guerra. Ahora mece cunas. Alguien le cambió la caldera por una cajita de música, y desde entonces va y viene por diez metros de vía, muy despacio, con doce cunas enganchadas donde iban los cañones. Duermen crías de todo: diablillos, larvas, un cachorro de gárgola. De vez en cuando, en sueños, la máquina intenta arrancar.

- Tumbarte en la última cuna: **+32 de vida**. Te cuelgan los pies. Da igual. Al tercer vaivén la gárgola te pasa una garra por encima, y ya no hay guerra en ninguna parte.
- Echarle carbón [12 vida]: **+1 de Fuerza para siempre**. Recuerda. Durante diez metros es lo que fue: un rugido, una estrella roja, un miedo antiguo. Luego llora una cría, y se detiene en seco. Lo que ha rugido, eso sí, se te ha quedado dentro.
- Arropar a la gárgola: **nada**. Es como tapar un adoquín. El adoquín sonríe.

### 255. El mercado del fuego (`market_of_scales`)

Etapa 1: Aquí el calor se vende al peso. Un cucurucho de brasas, dos monedas; una hoguera mediana, veinte; un incendio, a consultar. El vendedor lame el dedo, lo levanta y te hace un precio según el frío que traigas. Te mira. Te mira otra vez. Baja la voz: a ti, dice, te lo tendría que regalar, pero tiene familia.

- Un cucurucho de brasas [12 oro]: **+18 de vida**. Se comen con palillos. Bajan crepitando, y a los pies, que tenías olvidados, les vuelve el nombre.
- Vender tu fiebre [8 vida]: **+125 de oro**. «¡Pero si esto es de primera!» La extrae con unas pinzas, la envuelve en papel de estraza y le pone tres ceros. Te quedas helada/o y rica/o.
- Regatear por deporte: **nada**. Bajan hasta un precio al que ninguno de los dos quiere. Se dan la mano, satisfechos.

### 256. La estatua sonámbula (`sleepwalking_statue`)

Etapa 1: Todas las noches la estatua del fundador baja del pedestal, da un paseo por los jardines de hierro y vuelve antes del amanecer. Todos lo saben y nadie se lo dice. Le han ido quitando de en medio los escalones, los setos, un estanque. Esta noche va directa hacia el borde del cráter, con los brazos extendidos, y tú eres la única/el único que está despierta/o.

- Tomarla de la mano [6 vida]: **+2 de vida máxima, +3 de suerte**. La mano pesa, pero sigue la tuya. Dais la vuelta despacio, como una pareja muy mayor. En el pedestal suspira y, sin despertarse, te besa la frente.
- Preguntarle dónde está el oro: **+145 de oro**. Los sonámbulos contestan siempre. Detrás de la tercera columna, tercera baldosa, no se lo digas a mi mujer.
- Avisar a gritos: **nada**. Se despierta. Mira sus pies, mira el cráter, mira a todos asomados a las ventanas. Qué vergüenza. No volverá a pasear.

### 257. El que pinta los números (`floor_painter`)

Etapa 1: Un muchacho en lo alto de una escalera pinta el número del piso. Le quedó torcido. Lo borra. Te confiesa que el contrato decía «cuatro números, trabajo de una tarde», y que eso fue hace mucho. Al principio los hacía con sombra y filete dorado. Ahora los hace deprisa, porque ya oye, por debajo, cómo se está formando el siguiente.

«¿Usted sabe cuál viene después del que viene después?»

- Sujetarle la escalera: **+3 de suerte**. Mientras pinta te explica el truco: no mires el número entero, solo la primera curva. Es un consejo de pintor y sirve para todo. Marca: `number_strike_open` → `number_strike`.
- Pintar tú el siguiente [10 vida]: **+2 de Destreza para siempre**. La brocha tira de ti como un perro. Cuando terminas, el número está vivo, y la muñeca te ha quedado suelta de una forma nueva.
- Venderle un número que no conozca: **+150 de oro**. Te lo inventas. Suena bien. El chico se lo repite en voz baja con los ojos húmedos: por fin uno que no sabía.
- Decirle que está recto: **nada**. No lo está. Los dos lo saben. Sonríe igual.

### 258. La huelga de los números (`number_strike`)

Etapa 1: Los números se han plantado. El siete no quiere ir antes del ocho; el nueve exige que haya algo grande después de él, y no «otra vez el uno, qué humillación». En esta planta no se puede contar nada: ni las monedas, ni los golpes, ni los años. El muchacho de la brocha corre de uno a otro con vasos de agua. Lo ha intentado todo menos pedir perdón.

«Diles algo. A mí me ven y se ponen en fila para no mirarme.»

- Pedir perdón en nombre de todos: **+30 de vida**. «Por usaros para medir lo que falta», dices, «en vez de lo que hay». Se hace un silencio sin cantidad. El cero, que estaba al fondo, da un paso adelante. Marca: `floor_zero_open` → `floor_zero`.
- Aprovechar que nadie cuenta: **+260 de oro**. Te llenas los bolsillos. ¿Cuánto es? Nadie puede decirlo. Cuando los números vuelvan al trabajo será muchísimo.
- Contar hasta tres: **nada**. Te sale «uno, pez, martes». Lo dejas.

### 259. El piso cero (`floor_zero`)

Etapa 1: Entre dos pisos hay uno que nadie pintó. Es pequeño y tiene una alfombra. El ascensorista que lo atiende se levanta deprisa y se abrocha el uniforme: eres la primera visita. En la pared hay un tablero con botones hasta donde alcanza la vista, y todos están gastados menos uno, brillante, sin número, a la altura de la mano de un niño. El cero, que ha venido contigo, tira de tu manga.

«Ese no baja ni sube. Ese es para que esperen los demás.»

- Llevarte el botón: **reliquia `lift_button`**. Sale con un «pop». A partir de ahora, cuando lo aprietes, todo lo que tengas delante se quedará un segundo sin saber en qué piso está.
- Pulsarlo: **mejoras todo el mazo**. No pasa nada. Durante mucho rato no pasa nada. Es el primer descanso que ha habido en toda la torre, y cuando acaba descubres que has tenido tiempo para afilarlo todo.
- Quedarte un momento en la alfombra: **nada**. Aquí no cuenta. Por eso cuenta tanto.

### 260. Huellas de tu talla (`other_you_tracks`)

Etapa 1: Alguien pasó por aquí hace poco. Las huellas son de tu número, con el tacón gastado por el mismo lado. Hay restos de una hoguera, y junto a la hoguera, tu comida favorita a medio terminar. Ha dejado la mitad. No parece descuido: está tapada con un plato, y en el plato, con el dedo, ha escrito «come».

- Comer: **+35 de vida**. Está tibia todavía. Lleva pimienta de más, como te gusta y como nunca te atreves a pedir. Cuando levantas la vista, la ceniza de la hoguera señala una dirección. Marca: `other_you_camp_open` → `other_you_camp`.
- Seguir las huellas en silencio [12 vida]: **eliges 1 de 3 cartas de 4★ o más**. Caminas sobre sus pasos y, pisando donde pisó ella/él, aprendes cómo entra en las habitaciones. Al amanecer las huellas se interrumpen. Se dio cuenta.
- Borrarlas: **nada**. Con una rama, hacia atrás. Al terminar ves que detrás de ti alguien ha hecho lo mismo con las tuyas.

### 261. Quien se quedó (`other_you_camp`)

Etapa 1: Está sentada/o de espaldas, afilando tu arma. La suya, perdón. No se gira. Dice que en su versión subiste tú, que les tocó elegir una puerta y eligieron distinto; que desde entonces baja sin prisa, dejando la mitad de todo por si acaso. No parece un fantasma. Parece alguien que ha dormido bien. Da unas palmaditas en el tronco, a su lado.

«No me cuentes lo que hiciste. Cuéntame lo que casi.»

- Contárselo: **+7 de vida máxima**. Hablan hasta que no queda leña. Se ríen en los mismos sitios. Donde tú te callas, ella/él asiente. Al despedirse no se abrazan: se cambian de guantes. Marca: `other_you_door_open` → `other_you_door`.
- Pedirle que entrenen [16 vida]: **+2 de Fuerza para siempre**. Es insoportable: sabe adónde vas antes que tú. Hasta que dejas de saberlo tú también, y entonces, por fin, la/lo rozas. «Eso», dice, encantada/o. «Eso no lo hacía yo.»
- Quedarte entre los árboles: **nada**. Se queda un rato mirando hacia donde estás. Luego parte el pan y deja la mitad en el tronco.

### 262. La puerta que elegiste al revés (`other_you_door`)

Etapa 1: Es la puerta. La de entonces. Hay dos, en realidad, una al lado de la otra, y tú estás delante de una y ella/él delante de la otra. Esta vez nadie la/os persigue. Pueden mirarse. Te ha crecido el pelo; a ella/él, la paciencia. Desde el otro lado de la madera se oye la misma lluvia. «A la de tres», dice, y la/os dos saben que ninguna/o de la/os dos va a contar.

- Cruzar junta/os la misma: **reliquia `other_half`**. No caben. Caben. Hay un instante en que son demasiada/os, y luego una/o sola/o que hace las cosas dos veces, sin esfuerzo, como quien camina con los dos pies.
- Cambiarse la puerta: **+8 de vida máxima, una carta que eliges se vuelve dorada**. Ella/Él entra por la tuya; tú, por la suya. Al otro lado huele a sitio donde fuiste feliz por poco. Algo en tu mazo se vuelve de oro, como se vuelven las cosas que pudieron no pasar.
- Contar hasta tres: **nada**. Uno. Dos. Ninguna/o de la/os dos lo dice.

### 263. El retratista del pasillo (`portrait_studio`)

Etapa 1: «Retratos al momento», dice el letrero. El artista te hace sentar, te pide que no parpadees y pinta en un minuto escaso. Eres tú, clavada/o. Lo raro son los demás cuadros apilados contra la pared: también son tú, en este mismo taburete, con la misma ropa. En cada uno estás un poco más cansada/o. El último todavía está fresco.

«Viene usted mucho. Hace bien. La luz de hoy es buenísima.»

- Encargarle uno que no envejezca [80 oro]: **+3 de suerte**. Se queda mirando el lienzo, incómodo. «Envejecer tiene que envejecer alguien», dice. Lo envuelve con mucho cordel. Pesa más que un cuadro. Marca: `portrait_attic_open` → `portrait_attic`.
- Comprar los viejos [40 oro]: **+28 de vida, +1 de suerte**. Los pones en fila. Sonríes en todos. Es una sonrisa que no conocías: la de alguien que ha vuelto a sentarse.
- Parpadear a propósito: **nada**. «¡Ay, no!» En el retrato sales con los ojos cerrados. Es, con mucho, en el que mejor te ves.

### 264. El desván del cuadro (`portrait_attic`)

Etapa 1: El paquete se queja. Lo abres: el retrato tiene una cana, una cicatriz que tú no tienes y cara de haber dormido fatal. Todo lo que te ha pasado desde entonces le ha pasado a él. En la sala hay otros cuadros vueltos hacia la pared, y sobre ellos vela una luna de yeso, de las que se cuelgan para que los retratos no se asusten de noche.

«Pregunta si puede sentarse. Se lo pintaron de pie.»

- Pintarle una silla [8 vida]: **+1 de Destreza para siempre**. No sabes dibujar. Te sale una silla con cinco patas. El retrato se sienta con un cuidado enorme, suspira, y a ti se te quita un dolor de espalda que creías que era tuyo. Marca: `portrait_party_open` → `portrait_party`.
- Darle otra noche mala: **+230 de oro**. Hay quien paga por colgar en su casa el cansancio ajeno. El marchante no te mira a los ojos. El cuadro, sí.
- Volverlo hacia la pared: **nada**. No se queja más. Eso es lo que no te deja dormir.

### 265. El cumpleaños del retrato (`portrait_party`)

Etapa 1: Han venido todos. La/os tú del taburete, la/os de antes, la/os de casi: decenas de retratos bajados de sus marcos, con copas en la mano y la pintura cuarteada. En la cabecera, en su silla de cinco patas, está el tuyo, viejísimo. Tiene el pelo blanco y una expresión que no le habías visto a tu propia cara. Está contento. Pide silencio con una cucharilla.

«Quiero brindar por quien sí se movió.»

- Brindar: **reliquia `aging_portrait`**. Te regala lo que ha ido guardando: todos los años que te ha ahorrado, bien doblados. No son para hacerse vieja/o. Son para usarlos deprisa, uno por uno, cuando te haga falta.
- Ocupar un rato su silla [6 vida máxima]: **+30 de vida, +2 de Fuerza para siempre**. Él sale a bailar. Tú aguantas el marco. Se ve muy bien el mundo desde ahí, quieto, un poco plano. Cuando vuelve viene despeinado y te devuelve el sitio con una fuerza que no recordabas haber prestado.
- Irte sin despedirte: **nada**. Toda/os levantan la copa. Ellas/Ellos también se fueron así.

### 266. La cartógrafa que no termina (`infinite_cartographer`)

Etapa 1: El mapa le sale por la ventana. Es una tira de papel que baja por el pozo del ascensor, y ella dibuja de rodillas, con tres lápices en el pelo. Empezó por el principio, claro, qué error: cada vez que acaba un piso hay otro. Ha hecho cálculos. Si dibujara un poco más deprisa que la torre, terminaría. Si dibujara un poco más despacio, al menos cenaría.

«Toma, sujeta la punta. ¿Has visto alguna pared que sea la última?»

- Bajar la punta del mapa: **+15 de vida, +2 de suerte**. Te la atas a la cintura. Cada vez que doblas una esquina notas un tironcito: es ella, apuntándola. Marca: `map_other_end_open` → `map_other_end`.
- Venderle un atajo: **+170 de oro**. Le cuentas el pasillo que hace una ese. Lo dibuja con lágrimas de alivio: llevaba semanas sin una ese.
- Doblar la tira en acordeón: **nada**. Así ocupa menos. Ella lo mira como si le hubieras ordenado la vida.

### 267. La otra punta del mapa (`map_other_end`)

Etapa 1: El tirón de la cintura afloja. Hay otra tira de papel, y sube. Sube desde abajo, dibujada con otra letra, y al final hay otra cartógrafa, de rodillas, con tres lápices en el pelo. Ella empezó por el final. Qué error, dice: cada vez que acaba un piso hay otro antes. Las dos tiras quedan a un palmo. Encajan. Falta exactamente un piso, y es este.

«No te muevas. Creo que eres la única/el único que lo ha visto entero.»

- Dejar que te lo pregunten todo: **+4 de suerte**. Cuántas baldosas. Dónde gotea. De qué color es el miedo en esa esquina. Contestas durante horas, y mientras contestas, el piso se queda quieto por primera vez. Marca: `map_last_step_open` → `map_last_step`.
- Dibujarlo tú [12 vida]: **eliges 1 de 3 cartas de 5★ o más**. Te tiembla el pulso. Cuando cierras la última línea, el papel se vuelve carta entre tus manos. Hay técnicas que solo existen dibujadas.
- Atar las dos puntas: **nada**. No es riguroso. Aguanta.

### 268. El escalón de las dos cartógrafas (`map_last_step`)

Etapa 1: Se han casado. O algo parecido: han pegado los mapas y viven en la costura. Reciben los jueves. Te enseñan el resultado extendido sobre la mesa, y es una espiral, siempre lo ha sido, y en el centro hay un escalón marcado con una cruz. «Ahí se sentó alguien a descansar», explica una. «Y todo lo demás», dice la otra, «se fue construyendo alrededor para no despertarla».

- Llevarte la perla del escalón: **reliquia `step_pearl`**. Es lo que queda cuando muchísima gente se apoya un segundo en el mismo sitio. Cada vez que algo termine cerca de ti, te devolverá un poco de aliento.
- Sentarte en el escalón: **+60 de vida, +10 de vida máxima**. Un minuto. La torre entera baja la voz. Debajo de ti la piedra está hundida con la forma exacta de estar cansada/o.
- Pedir una copia: **nada**. «¿A qué escala?», preguntan las dos, con los ojos brillantes. Huyes.

### 269. El huevo de estrella (`star_egg`)

Etapa 1: En un nido de alambre hay un huevo que no pesa. Arrimas la oreja: dentro hay un ruido como de mar encendiendo cerillas. La cosa luminosa que lo cuida no es su madre, aclara con un parpadeo; se lo encontró, igual que tú. Las estrellas ponen los huevos donde no molesten y luego se apagan. Alguien tiene que sentarse encima mil años. O caminar con él mucho rato.

«No le hables del sol. Se pone competitivo.»

- Llevarlo contigo: **+4 de vida máxima**. Lo metes dentro de la ropa, contra las costillas. Al principio está frío. Al tercer pasillo ya no sabes cuál de los dos está calentando al otro. Marca: `star_nursery_open` → `star_nursery`.
- Asomarte por la grieta [11 vida]: **una carta que eliges se vuelve dorada**. Un vistazo de nada. Te quedas viendo manchas toda la tarde, y una de tus cartas ya no volverá a ser del color que era.
- Taparlo con tu capa: **nada**. El nido se queda un poco más oscuro. Dentro, algo se da la vuelta y se acomoda.

### 270. Pataditas (`star_nursery`)

Etapa 1: Da patadas. Cada patada es una sombra nueva en la pared, tuya, saltando. Te sientas porque ya no puedes ir de pie, y una luna vieja que pasaba por allí se ofrece a mirarte. Tiene mucha experiencia en cosas que giran. Apoya la cara fría en tu pecho y escucha. «Viene de fuegos», dice. «Va a tener que ser aquí no, pero pronto.»

«Cuando empuje, no empujes tú. Tú, cuéntale algo.»

- Contarle quién eres: **+30 de vida, +2 de suerte**. Empiezas por el nombre y se te va la noche. De vez en cuando, una patada en los sitios importantes. Marca: `star_birth_open` → `star_birth`.
- Pedirle fuerzas prestadas [5 vida máxima]: **+2 de Fuerza para siempre**. No sabe negarse, es muy pequeña. Te da un puñado. Notas los brazos llenos de luz y un poco de vergüenza.
- Decirle que espere: **nada**. Espera. Hace un esfuerzo grandísimo, y espera.

### 271. Lo que nace a oscuras (`star_birth`)

Etapa 1: Es una sala enorme, sin techo ni fondo, y no hay ni una luz. Aquí. Aquí tiene que ser. La cáscara se abre sin ruido. Lo que sale no brilla todavía: es solo una cosa redonda y tibia que te busca la mano. Entonces te ve. Y como lo primero que ve eres tú, y como nadie le ha dicho todavía cómo son las cosas, se enciende para verte mejor.

- Dejarla ir: **+50 de vida, +12 de vida máxima, +3 de suerte**. Sube despacio, mirando hacia atrás. Desde ahora, en todos los pisos de más abajo, habrá una rendija por la que entre algo de luz, y sabrás de quién es.
- Llevarte la cáscara: **reliquia `unborn_star`**. Se queda contigo el sitio donde estuvo. Late todavía. Cada poder que aprendas lo dejarás ahí, para que lo caliente.
- Cubrirle los ojos: **nada**. Un momento. Que no lo vea todo el primer día.

### 272. El primer monstruo (`first_monster`)

Etapa 1: Está jubilado. Es un golem pequeño, gastado por los bordes, sentado delante de una puerta que ya no guarda nada. Dice que fue el primero: el que ponían justo a la entrada para que los nuevos aprendieran. Miles de héroes lo tumbaron. Se acuerda de todos. Te mira largo rato, entrecerrando las piedras, y levanta un dedo. «Tú dudaste», dice. «Tú me pediste perdón.»

«¿Sigues haciéndolo? No lo dejes. Nos gustaba.»

- Pedirle perdón otra vez: **+25 de vida, +2 de suerte**. «No hay de qué», contesta, y se le caen dos piedrecitas de la cara. Se las guardas en el bolsillo. Marca: `monster_reunion_open` → `monster_reunion`.
- Pedirle la revancha [14 vida]: **+90 de oro, +1 de Fuerza para siempre**. Esta vez gana él. Tarda, porque es lento, pero gana, y baila un poco, y tú sigues en el suelo riéndote con la nariz rota.
- Preguntarle qué guardaba: **nada**. Se gira a mirar la puerta. Se encoge de hombros. «El principio», dice.

### 273. La reunión de antiguos enemigos (`monster_reunion`)

Etapa 1: Una vez al año se juntan todos los que venciste. Hay canapés. El Rey Rata lleva una corbata, la viuda ha tejido servilletas y en la puerta te dan una pegatina para que escribas tu nombre. Al entrar se hace el silencio. Luego alguien empieza a dar golpes en la mesa, despacio, y se suman todos, y tardas en comprender que es un aplauso. El golem te ha guardado sitio.

«¡Que hable!» «¡Que no hable!» (es la misma persona)

- Pronunciar unas palabras: **+6 de vida máxima**. «Yo también tenía miedo», empiezas. Es un discurso muy corto. Un esqueleto se suena con el mantel. Marca: `monster_frame_open` → `monster_frame`.
- Dejar que te den consejos [14 vida]: **mejoras todo el mazo**. Uno por uno te enseñan por dónde fallaste, con ejemplos prácticos. Duele muchísimo. Nadie te conoce mejor. Al terminar no queda una carta tuya que no hayan corregido.
- Llenarte los bolsillos de canapés: **nada**. El Rey Rata te descubre. Te pasa los suyos por debajo de la mesa.

### 274. El hueco en la pared (`monster_frame`)

Etapa 1: En el pasillo de la reunión hay un retrato de cada uno. Entre el del Rey Rata y el de la viuda hay un marco vacío con una placa: «La/El que vino después». Lo limpian todas las semanas. El golem carraspea arena. No es que te estén echando, dice. Es que un día, dentro de muchísimos pisos, alguien llegará hasta ti con las manos temblando, y estaría bien que tuvieras dónde esperarlo.

- Llevarte el marco: **reliquia `empty_frame`**. Lo cargas a la espalda, vacío. Mientras no estés dentro, eres de quienes todavía golpean. A partir de cierto momento de cada pelea, los demás del pasillo te echan una mano.
- Posar un momento [6 vida máxima]: **+2 de Fuerza para siempre, +2 de Destreza para siempre**. Te quedas quieta/o. Pasa alguien, muy joven, y te mira con espanto. Tú, sin saber por qué, le dejas ganar en tu cabeza. Al bajar traes puesto todo lo que ellos sabían.
- Colgar un cartel de «Ahora vuelvo»: **nada**. El golem se ríe. Es la primera vez. Se le cae media ceja.

### 275. La moneda que vale cero (`coin_worth_nothing`)

Etapa 1: En el mercado de este piso circula una moneda que vale cero. Todo el mundo la quiere. Los ricos la enmarcan; los pobres se la prestan unos a otros sin apuntarlo. Un tendero te la enseña con un guante puesto. «Con esta», dice, «no se puede comprar nada. ¿Sabe usted lo que descansa?». Pide por ella todo lo que llevas encima. Luego lo piensa mejor: la mitad.

- Comprarla [120 oro]: **+3 de suerte**. Pesa como una moneda. Suena como una moneda. La gastas en el puesto de al lado, en una conversación, y te la devuelven de cambio. Marca: `nothing_bank_open` → `nothing_bank`.
- Venderle la tuya más fea: **+140 de oro**. La mira por delante, por detrás. «Casi», dice, impresionado. «Le falta poquísimo para no valer nada.» Te la compra como pieza de estudio.
- Preguntarle a cuánto está: **nada**. «A cero. Pero ayer estaba a cero.» Parece preocupado.

### 276. El Banco de Nada (`nothing_bank`)

Etapa 1: Mármol, columnas, un silencio carísimo. Aquí se custodia nada, y hay muchísima. Las cámaras acorazadas están repletas de estantes vacíos, numerados. El director te acompaña a ver la tuya: ha ido creciendo, con los intereses. Es una habitación grande, limpia y sin una sola cosa que hacer. Se te aflojan los hombros. El director sonríe: ahí es donde firman todos.

«Podemos ofrecerle un crédito. Usted nos debería nada, a plazos.»

- Abrir la caja más pequeña: **una reliquia al azar de 3★ o más**. Alguien se equivocó y guardó algo. Está al fondo, solo, avergonzadísimo de existir. El director aparta la vista mientras te lo llevas. Marca: `nothing_heir_open` → `nothing_heir`.
- Quedarte un rato en la tuya: **+45 de vida**. Nadie llama. No se te ocurre nada. Cuando sales han pasado diez minutos y tú has cumplido, por dentro, una semana entera de vacaciones.
- Atracar el banco [15 vida]: **+280 de oro**. «¡Esto es un atraco!» El personal levanta las manos, conmovido. Es la primera vez que alguien cree que tienen algo. Hacen una colecta entre todos.
- Cerrar la cuenta: **nada**. Te devuelven nada. Lo cuentas delante de ellos.

### 277. La heredera de nada (`nothing_heir`)

Etapa 1: El fundador del Banco de Nada ha muerto, o al menos ha dejado de hacer cosas, que en su caso es lo mismo. En el testamento te lo deja todo. El notario lee la lista en blanco durante cuarenta minutos, con emoción. Al fondo, en un trono, el difunto sigue sentado con la corona puesta, y te guiña una cuenca. Ha sido una vida larguísima. No le sobra ni le falta.

«Gástalo todo. Es lo único que no se acaba.»

- Aceptar la herencia: **reliquia `zero_coin`**. Es la primera moneda que acuñó. No vale nada, así que se puede tirar tantas veces como quieras; y cada vez que se tira algo que no cuesta nada, algo, en alguna parte, se rompe.
- Repartirla: **+9 de vida máxima, +4 de suerte**. Le das un poco de nada a cada uno. La gente sale del palacio con los brazos llenos y la cara lisa. Cuando ya no te queda, te das cuenta de que tú también.
- Impugnar el testamento: **nada**. El notario mira el papel en blanco. «¿Qué línea?»

### 278. La escalera que da a la misma sala (`ladder_to_same_room`)

Etapa 1: Subes por la escalera y llegas a esta sala. La bajas y llegas a esta sala. La tercera vez dejas una moneda en el suelo para comprobarlo, y al volver hay dos. Piensas. Subes otra vez, y otra. Es lo más parecido a un sueldo que has tenido en tu vida.

- Seguir subiendo [9 vida]: **+190 de oro**. Al vigésimo viaje te fallan las rodillas. Miras el montón de monedas. Al lado, muy ordenadas, hay veinte pares de rodillas marcadas en el polvo.
- Sentarte a esperarte (60% éxito): **eliges 1 de 3 cartas de 4★ o más**. Al rato entras tú, cansadísima/o, y te ves sentada/o. Se dan un susto idéntico. La/El que llegaba te entrega lo que traía y se va corriendo escaleras abajo. Si falla, **−14 de vida**. Entras tú, y la/el que entra no pregunta. Golpea primero. Es lo que habrías hecho.
- Llevarte solo la tuya: **nada**. Es la de la izquierda. O la otra.

### 279. El huerto del jefe retirado (`retired_boss_garden`)

Etapa 1: Lo reconoces por la cicatriz: era el jefe de un piso. Ahora cultiva calabacines. Lleva sombrero de paja y habla a las plantas con la misma voz con la que antes prometía desollarte. Te enseña el huerto. Aquí tenía el trono, allí los calabozos. Las barras de las celdas vienen de maravilla para los frijoles. Lo único que echa de menos es la música: antes, cuando él entraba, sonaba.

«Tú llegas y suena. Yo ahora llego y… pepinos.»

- Tararearle su música: **+15 de vida, +3 de suerte**. Pam, pam, PAM. Se quita el sombrero. Se yergue. Durante ocho compases, los calabacines tienen motivos para temblar.
- Ayudar con la cosecha: **+35 de vida**. La tierra se te mete en las uñas y te saca otra cosa de la cabeza. Te llena un cesto con lo mejor, y te prohíbe pagarlo con una mirada antigua.
- Pedirle el secreto de su golpe [15 vida]: **eliges 1 de 3 cartas de 5★ o más**. «¿Este?», dice, y lo hace, con el azadón. Destroza el gallinero. Después de tantos años, y con las botas de goma, sigue siendo impecable.
- Pisar un pepino: **nada**. Lentamente, se quita el sombrero. Corres.

### 280. La arquitecta (`dungeon_architect`)

Etapa 1: Está asomada a los planos con un compás en la boca. Es quien dibuja los pisos. Le pidieron cuatro y los entregó a tiempo, y entonces alguien, por ver, le dijo «¿y después?». No supo decir que no se podía. Pide perdón por el tercer sótano, que lo hizo con fiebre. Pregunta, sin mirarte, cuál te ha gustado. Es la primera vez que puede preguntárselo a alguien que ha llegado.

«No mientas. Pero empieza por algo bueno.»

- Decirle cuál te gustó: **+2 de suerte, una reliquia al azar de 2★ o más**. El de la ventana con luna, dices. Se le mancha el plano. Busca en un cajón, bajo tres tazas: iba a poner esto en aquella sala, y al final pensó que nadie se daría cuenta.
- Pedir una habitación para ti [90 oro]: **+50 de vida**. La dibuja en una esquina, a lápiz. Existe. Tiene una cama, una lámpara y una puerta que solo se abre desde dentro.
- Corregirle una trampa [12 vida]: **+1 de Fuerza para siempre, +1 de Destreza para siempre**. «Aquí el pincho sale tarde», le dices. Lo prueba contigo. Tenías razón. Lo prueba otra vez, por gusto profesional.
- Preguntar cuántos quedan: **nada**. Mira el rollo de papel. Mira el compás. «¿Quedar?», repite, como si fuera una palabra de otro idioma.

### 281. El día libre de la Esfinge (`sphinx_day_off`)

Etapa 1: La Esfinge ha puesto un cartel: «Hoy no». Se ha quitado el tocado y se rasca detrás de la oreja con la pata de atrás, sin ninguna majestad. Lleva cuatro mil años haciendo preguntas y nadie, nunca, le ha preguntado nada a ella. No es un acertijo, dice. No hay premio, dice. Solo lo comenta, así, al aire, mirando mucho hacia otro lado.

- Preguntarle cómo está: **+8 de vida máxima**. Abre la boca. La cierra. Hay un silencio de dunas. Luego habla hasta que se pone el sol, y nunca, en cuatro mil años, alguien le había sujetado la mirada tanto rato.
- Preguntarle por dónde se gana [10 vida]: **+2 de suerte, eliges 1 de 3 cartas de 4★ o más**. «Por la izquierda», contesta en el acto, y se tapa la boca con las dos zarpas. ¡Era tan fácil! ¡Contestar era tan fácil!
- Preguntarle dónde guarda el premio: **+220 de oro**. Suspira. «Debajo», dice. Se levanta. Todo este tiempo ha estado sentada encima.
- Respetar el cartel: **nada**. Pasas de puntillas. «¿No quieres saber nada?», dice una voz pequeñita a tu espalda.

### 282. La caracola infinita (`shell_that_goes_in`)

Etapa 1: En la orilla de este piso, que no tiene mar, hay una caracola del tamaño de un puño. La tortuga que la custodia te invita a mirar por el agujero: la espiral da una vuelta, y otra, y otra, y al fondo, muy pequeña, hay una playa sin mar con una tortuga, y alguien agachado mirando por una caracola. Le ves la nuca. Se está rascando donde a ti te pica.

«Si vas a gritar, grita algo amable. Te vas a oír mucho rato.»

- Llevártela [12 vida]: **reliquia `spiral_shell`**. Hay que tirar fuerte, y muy adentro alguien tira también. A partir de hoy todo lo que hagas muchas veces seguidas se irá enroscando, y cada vuelta sonará el doble que la anterior.
- Gritar algo amable: **+28 de vida, +3 de suerte**. «¡Vas bien!» Esperas. Al rato, desde el otro lado, muy bajito y con tu voz, te llega: «¡Tú también!».
- Dejarla donde estaba: **nada**. La/El de dentro la deja también. Se han puesto de acuerdo sin hablar.

### 283. La lechería de la noche (`night_dairy`)

Etapa 1: De madrugada, en el establo, ordeñan la oscuridad. Sale negra, espesa, con algunas estrellas que luego hay que colar. El toro que la da se está muy quieto y mira lejos. La lechera, una mujer hecha solo de manos, te explica que no quita el dolor: lo aprovecha. Que quien la bebe, cuando le pegan, en vez de caer se acuerda de quién es.

«Con el estómago vacío no. Con el corazón vacío, menos.»

- Beberte el cubo [6 vida máxima]: **reliquia `night_milk`**. Baja fría y se queda despierta. Los golpes van a seguir doliéndote. Pero desde esta noche, cada uno te va a dejar dentro algo con lo que contestar.
- Un vaso, con las estrellas: **+30 de vida, +2 de suerte**. Crujen un poco. Te vas con los dientes brillantes y sueño atrasado de hace años resuelto.
- Acariciar al toro: **nada**. Tiene el lomo helado. Cierra los ojos. Durante un segundo es de noche en todas partes.

### 284. La pluma que cae hacia arriba (`falling_feather`)

Etapa 1: Una pluma cae despacio, hacia arriba. Atraviesa la sala, roza el techo y sigue. Al rato vuelve a aparecer por el suelo. En el centro hay una balanza con un letrero: «Pese aquí lo que le pesa». En un platillo no hay nada. En el otro, muescas de uñas. La pluma pasa por delante de tu cara, sube, y no tiene ninguna prisa por ser atrapada.

- Atraparla a la tercera [13 vida]: **reliquia `upward_feather`**. Saltas y fallas. Saltas y fallas. La tercera vez no saltas: abres la mano y esperas debajo del suelo. Cuando la llevas encima, todo lo que te protege aprende a subir también.
- Subirte a la balanza: **+25 de vida, pierdes una carta que eliges**. El platillo baja con estrépito. No eres tú, es lo que traes. Dejas ahí lo que hace que la aguja tiemble, y al bajar das un saltito sin querer.
- Soplarle: **nada**. Baja. Es decir, sube más despacio. Es decir, déjala.

### 285. El hueso del año que viene (`bone_of_next_year`)

Etapa 1: El enterrador desentierra cosas que todavía no han pasado. Hay que hacerlo con cuidado, porque se rompen. Te enseña la cosecha: una corona que nadie ha llevado, los zapatos de un niño que nacerá en marzo, y un hueso. «Este es suyo», dice. «El de la pierna. De aquí a muchos años.» Está perfectamente sano. Tiene una mella muy bonita, de algo que se ve que sobreviviste.

«Se lo iba a guardar. Pero ya que está.»

- Llevártelo [12 vida]: **reliquia `future_bone`**. Dos fémures izquierdos: uno que anda y otro que ya anduvo. Cada vez que vuelvas a empezar desde el principio, el segundo le contará al primero cómo iba.
- Preguntar por la mella: **+3 de vida máxima, +4 de suerte**. Se ríe. «Fue por presumir», dice, y no suelta más. Sales de allí más tranquila/o que en años: vas a seguir viva/o y vas a seguir siendo tonta/o.
- Volver a enterrarlo: **nada**. Echas la tierra tú. El enterrador pone una crucecita con la fecha en blanco.

### 286. La guillotina que no quiere bajar (`guillotine_therapy`)

Etapa 1: La sala está llena. El condenado, resignado. El verdugo tira de la cuerda, y la guillotina no baja. Otra vez. Nada. Se oye, en el silencio, una vocecita metálica: «Es que me da cosa». Lleva semanas así. Han llamado a un afilador, a un sacerdote y por fin a ti, que tienes cara de haber cortado cosas y de haber dormido regular después.

«¿Y si se me queda mirando?»

- Escucharla: **+5 de vida máxima, +3 de suerte**. Le cuentas la primera vez. Le cuentas la segunda, que fue peor. La hoja tiembla un poco. El condenado, desde abajo, asiente. Al final nadie corta nada: se van los tres a cenar.
- Enseñarle a hacerlo rápido [14 vida]: **+2 de Fuerza para siempre**. «Sin pensar», dices, «con todo el peso», y le enseñas. Te sale perfecto. Demasiado. El silencio que queda es de los que se recuerdan.
- Ayudar al condenado a escapar: **+240 de oro**. No era pobre, el hombre. Era, de hecho, el dueño del teatro.
- Decirle que cierre los ojos: **nada**. «No tengo párpados», contesta. Es verdad. Pobre.

### 287. La casa de naipes (`card_house`)

Etapa 1: La sota vive en una casa de naipes de once pisos. La ha construido ella, y también ella es parte: por las noches ocupa su hueco en el segundo, sujetando el dormitorio. Hoy quería salir a pasear, y necesita que alguien ocupe su sitio. Solo una hora. Basta con ponerse de perfil y no estornudar. Desde el tejado, un rey con bigote te vigila los hombros.

«Si notas un temblor, son los treses. Son muy nerviosos.»

- Ocupar su sitio [9 vida]: **+1 de suerte, eliges 1 de 3 cartas de 4★ o más**. La hora más larga de tu vida. Te pica la nariz desde el minuto dos. Al volver, la sota trae las mejillas rojas, un ramo de tréboles y una carta para ti, de las que no están en la baraja.
- Sacar la carta de abajo del todo (55% éxito): **eliges 1 de 3 cartas de 5★ o más**. Un tirón limpio. Los once pisos se quedan en el aire, sorprendidos, y vuelven a posarse. El rey del bigote aplaude. Si falla, **−12 de vida, +1 Heridas en tu mazo**. Es tristísimo el ruido que hacen cincuenta y dos vecinos al caer. Una de las esquinas se te clava.
- Contener el aliento y pasar: **nada**. Los treses te miran, a punto de llorar. Pasas.

### 288. La caja que ya no sorprende (`jackbox_silence`)

Etapa 1: Saltó, gritó «¡BU!» y no se asustó nadie. Fue hace meses. Desde entonces la caja sorpresa no se atreve a abrirse del todo. Te oye llegar. Se levanta un dedo de tapa. «No mire», dice. «Es que ya sabe lo que hay.» Dentro se oye cómo se ensaya bajito, sin público: bu. Bu. ¿Bu?

«¿Con acento en la u?»

- Girar la manivela y hacerte la tonta/el tonto: **+15 de vida, +3 de suerte**. Tarareas. Miras las uñas. «¡BU!» Das tal salto que te golpeas con una viga, y no estabas actuando. Se ríe tanto que se le sale un muelle.
- Asustarla tú [8 vida]: **+160 de oro, +1 de suerte**. La abres de golpe y gritas. Hay un silencio. Luego, desde el fondo: «Otra vez». Lo que ha soltado del susto son los ahorros del camerino.
- Enseñarle otro truco [60 oro]: **copias una carta que eliges**. «Y ahora», le explicas, «no sales». Se queda pensándolo. Lo prueba. Es terrorífico. A cambio te enseña el suyo: cómo hacer que una cosa salga dos veces.
- Decirle que ya sabes lo que hay: **nada**. «Ya», dice. La tapa baja sola.

### 289. El latido del piso de abajo (`tell_tale_neighbors`)

Etapa 1: Los vecinos se quejan de un latido. Viene de debajo de las tablas, a todas horas, y cuando alguien está mintiendo va más deprisa. El edificio entero se ha vuelto sincero por agotamiento. Ha habido tres divorcios, dos bodas y un señor que ha confesado un crimen que ni siquiera se había descubierto. Ahora se han callado todos. Te miran. Has dicho que solo pasabas por aquí.

«Pum. Pum. Pum, pum, pum.»

- Decir la verdad: **+6 de vida máxima**. Que buscas algo. Que no sabes el qué. Que a veces, cuando ganas, tampoco lo sabes. El latido se va haciendo lento, y luego un vecino te trae una silla.
- Levantar las tablas [13 vida]: **+2 de Fuerza para siempre**. Está ahí, enorme, cansadísimo de oírlo todo. Lo sostienes un minuto para que descanse. Al ponerlo de nuevo en su sitio, el tuyo ha aprendido su manera de golpear.
- Jugar a las cartas con ellos: **+230 de oro**. Imposible perder. Cada vez que uno miente con la mano, tiemblan los vasos.
- Repetir que solo pasabas: **nada**. Pumpumpumpumpum. Te abren la puerta para que salgas.

### 290. El archivo de las últimas palabras (`hall_of_last_words`)

Etapa 1: Aquí guardan las últimas palabras de todos los que se quedaron por el camino. Hay menos frases célebres de lo que uno pensaría. Mucho «espera». Mucho «no pasa nada». Un «creo que ya sé cómo va». El archivero te cuenta, orgulloso, que el cajón más grande es el de los que preguntaron por otra persona. Hay un cajón vacío, con tu letra inicial. Lo engrasa de vez en cuando.

«Sin prisa. Solo comprobamos que abra.»

- Dejar escritas unas buenas: **+4 de suerte**. Tachas cinco. La sexta te hace reír. El archivero la lee, se le mueve la barriga y la guarda en el cajón equivocado, a propósito, para que haya que volver a buscarla.
- Leer las de los grandes guerreros [9 vida]: **eliges 1 de 3 cartas de 4★ o más**. «Por la izquierda.» «Dobla la rodilla.» «Ahora lo veo.» Los últimos consejos siempre llegan tarde para el que los da.
- Cerrar tu cajón: **nada**. Chirría un poco. Mejor. Que cueste.

### 291. La asamblea de las puertas (`rebel_doors`)

Etapa 1: Las puertas del piso están reunidas. Han salido de sus marcos y discuten en corro, muy tiesas. Están hartas: todo el mundo las cruza y nadie se queda. Una trampilla propone abrirse solo los días pares. Una puerta secreta pide la palabra y nadie la ve. Votan. Eres la única persona de la sala, y la única que ha entrado sin llamar.

«Que hable la que nos ha dejado abiertas toda la noche.»

- Pedir perdón y cerrar todas: **+22 de vida, +2 de suerte**. Una por una, con la mano plana, sin golpe. Crujen de gusto. La puerta secreta, conmovida, se deja ver un instante, y qué cosa más bonita.
- Ofrecerte de marco [10 vida]: **+2 de Destreza para siempre**. Se apoyan en ti por turnos. Pesan. Aprendes a sostener lo que se te viene encima y, mejor todavía, a apartarte justo cuando ya no hace falta.
- Salir por la ventana: **nada**. Las ventanas toman nota.

### 292. La audición (`boss_audition`)

Etapa 1: Buscan jefe para el próximo piso. En la sala de espera hay una hidra con currículum, un vampiro muy pálido de nervios y una máquina tragaperras que asegura tener «mucho aguante». El jurado va con retraso. Cuando te ven, con el arma en la mano, hasta arriba de polvo y con esa manera de respirar, se miran entre ellos. Uno deja el lápiz. «Perdone», dice, «¿podría usted… volver a entrar?».

«Con más sombra. ¡Eso! ¡Que se note que lleva horas esperando!»

- Hacer la prueba [12 vida]: **+90 de oro, +2 de Fuerza para siempre**. Ruges. Al fondo se cae un foco. El vampiro aplaude, sincero, y la máquina tragaperras retira su candidatura. Te ofrecen el puesto: despacho con foso. Dices que lo pensarás, y ellos te adelantan la primera paga.
- Preparar a la hidra: **+4 de suerte**. «Una cabeza habla, las otras miran», le aconsejas. Consigue el papel. Dentro de dos pisos, cuando la encuentres, una de las cabezas te guiñará un ojo.
- Decir que venías a arreglar el telón: **nada**. Es la segunda vez en tu vida que esa frase te salva.

### 293. El día que se cayó el techo hacia arriba (`gravity_strike`)

Etapa 1: La gravedad ha cambiado de opinión. Los muebles están en el techo, y sentada a la mesa, cabeza abajo, una familia de murciélagos termina de cenar encantada: por primera vez, todo está bien puesto. Te saludan. Te preguntan qué haces ahí colgada/o. Tardas un segundo, y se te sube la sangre a la cabeza, en admitir que tienen un argumento.

«Baje, baje. Quiero decir: suba.»

- Cenar con ellos: **+32 de vida**. El truco es tragar con decisión. De postre hay un flan que cae hacia ti con una elegancia que ningún flan ha tenido jamás.
- Recoger lo que se ha caído al techo [9 vida]: **+180 de oro**. Trepas. Allí arriba está todo lo que la gente perdió hacia el lado equivocado: llaves, dientes y muchísima calderilla.
- Esperar a que cambie: **nada**. Cambia. Los oyes gritar a todos, incluido el flan.

### 294. Los libros que no escribiste (`library_unwritten`)

Etapa 1: En esta sala están los libros que ibas a escribir. Los reconoces por el lomo: aquel que empezaste a los quince, el de los barcos, el que solo era un título. Están terminados. Alguien, en algún sitio donde tenías más tiempo, los acabó todos. Uno está muy gastado. Lo han prestado muchísimo. En la ficha hay cientos de nombres, y al lado de cada uno, a lápiz, la misma palabra: «gracias».

- Leer el final del de los barcos: **+20 de vida, +7 de vida máxima**. Llegan. No todos, pero llegan. Cierras el libro contra el pecho y respiras como si hubieras estado conteniendo el aire desde los quince años.
- Leer el manual que nunca hiciste [10 vida]: **mejoras todo el mazo**. Es buenísimo. Está lleno de cosas que ya sabías y no te habías dicho. Cuando lo devuelves a la estantería, todo lo que llevas en el mazo ha entendido una frase más.
- Firmar los ejemplares: **+250 de oro**. Por lo visto, firmados valen el doble. Te duele la mano. Es un dolor buenísimo.
- Buscar el que todavía estás a tiempo: **nada**. Hay un hueco en el estante. Justo de ese grosor.

### 295. Equipaje perdido (`lost_luggage`)

Etapa 1: En la cinta giran maletas que nadie ha recogido. Un guante sin dueño las va acomodando. Aquí llega, tarde o temprano, todo lo que se quedó en un piso cuando su dueño murió en el siguiente. Hay una mochila con un osito. Hay una espada con una etiqueta que dice «frágil». Y pasa, muy despacio, una bolsa vieja que tú creías haber dejado en casa.

- Recoger la tuya: **+20 de vida, una reliquia al azar de 2★ o más**. Dentro está lo que metiste el primer día, cuando no sabías nada: un abrigo que no abriga, tres velas y una cosa rarísima que alguien coló sin decírtelo, con un beso dibujado en el papel.
- Llevarte la espada frágil [9 vida]: **eliges 1 de 3 cartas de 4★ o más**. Se te rompe en las manos, claro. Pero en los pedazos se ve perfectamente cómo la usaba.
- Reclamar tres que no son tuyas: **+210 de oro**. El guante te mira. Bueno, se queda quieto. Te las entrega sin una palabra, y tú sabes que lo sabe.
- Dejar el osito sentado: **nada**. Mirando hacia la puerta. Por si acaso.

### 296. Elecciones en el piso (`mayor_of_floor`)

Etapa 1: Hoy se elige alcalde. Solo hay un candidato, un rey rata con doce colas y doce opiniones, y va perdiendo. Las encuestas dan ganador a «Nadie», que promete no hacer nada y tiene fama de cumplir. Como forastera/forastero imparcial te han puesto a contar los votos. Las papeletas están masticadas. Hay una con un dibujo de ti, bastante favorecedor.

«Un voto suyo y habrá queso. Doce votos y habrá doce quesos.»

- Contar honradamente: **+4 de suerte**. Gana «Nadie» por amplia mayoría. El rey rata llora por turnos. Tú sales con la conciencia tranquila, que es una cosa que aquí abajo no pesa y da muchísima suerte.
- Contar con cariño: **+240 de oro**. «Doce por doce, me llevo doce…» El nuevo alcalde te nombra tesorera/tesorero durante quince minutos. Son quince minutos muy provechosos.
- Aceptar los votos del dibujo [12 vida]: **+1 de Fuerza para siempre, +1 de Destreza para siempre**. Eres alcaldesa/alcalde hasta la hora de comer. Inauguras una fuente, evitas un golpe de Estado y das otro. Se aprende muchísimo.
- Votar en blanco: **nada**. Es un voto para «Nadie». Te lo agradece no apareciendo.

### 297. La espada que cuenta batallitas (`sword_that_remembers`)

Etapa 1: Está clavada en una piedra y no hay manera de que se calle. «Yo estuve en la toma de Aguasnegras», dice. «Entonces sí que se luchaba.» El escudero que la vigila tiene cera en los oídos y una sonrisa fija. Ya la han sacado siete elegidos; todos la han devuelto. Es buenísima cortando. Pero cuenta el final antes que el principio, y siempre es el mismo final.

«¿Les he hablado de Aguasnegras?»

- Preguntarle por la noche anterior: **+5 de vida máxima, +2 de suerte**. Se queda callada. Nadie le había preguntado por la noche anterior. «Hacía frío», dice por fin. «Cantaron.» Y luego, bajito, te canta lo que cantaron.
- Dejar que te enseñe Aguasnegras [13 vida]: **eliges 1 de 3 cartas de 5★ o más**. Hay que reconocer que en la práctica es mucho mejor historia. Terminas de rodillas, sin aliento, repitiendo un tajo de hace cuatrocientos años.
- Ponerte cera: **nada**. El escudero te hace sitio y te ofrece la caja.

### 298. La semilla de mazmorra (`seed_of_dungeon`)

Etapa 1: Es del tamaño de una nuez y, si la agitas, dentro se oyen pasos. El viejo roble la sostiene entre dos raíces. Así empezó todo, dice: alguien enterró una y se olvidó de no regarla. De esta saldría otra torre, con sus pisos, sus lámparas, sus monstruos asustados del primer día. Alguien bajaría por ella. Alguien como tú, o como tú antes. Las raíces se abren un poco.

«Yo no decido. Solo doy sombra.»

- Plantarla [8 vida máxima]: **+4 de suerte, mejoras todo el mazo**. La tierra se la traga y, muy abajo, se enciende una antorchita. En ese mismo instante sabes hacer todas las cosas un poco mejor, porque acabas de tener que imaginar cómo se las enseñarías a otra.
- Abrirla [16 vida]: **una reliquia al azar de 4★ o más**. Se parte como una granada. Todos los cofres que iba a tener esa torre se quedan en uno, diminuto, en la palma de tu mano.
- Guardarla: **+2 de suerte, +1 de Fuerza para siempre**. En el bolsillo, oyes pasos. De noche, alguien pequeñísimo gana su primera pelea, y tú aprietas el puño con él.
- Dejarla en sus raíces: **nada**. El roble cierra la mano despacio. «Quizá la próxima», dice. Siempre dice eso.

### 299. Los sombreros de los que cayeron (`tower_of_hats`)

Etapa 1: En el perchero hay un sombrero por cada hechicero que pasó de aquí y no volvió. La vieja del guardarropa los cepilla los lunes. Algunos todavía tienen ideas: al ponértelos se te ocurre algo, siempre lo mismo, lo último que pensó su dueño. La mayoría pensó en comida. Uno, puntiagudo y quemado por el ala, pensó en ti. No te conocía. Pensó en la siguiente.

«Ese no lo toque si no va a llorar un poco.»

- Ponerte el puntiagudo [7 vida]: **eliges 1 de 3 cartas de 4★ o más**. «Que no lo haga como yo», pensó, y a continuación, con todo detalle, pensó cómo lo había hecho. Te secas los ojos. Vas a hacerlo de otra manera.
- Ponerte el del cocinero: **+34 de vida**. Se te ocurre un guiso. Es una idea tan completa que quita el hambre.
- Dejar tu gorro un rato: **nada**. Para que no estén tan solos. Lo recoges al salir: ahora huele a tomillo y a trueno.

### 300. La hora de nadie (`clock_without_hands`)

Etapa 1: El reloj de la plaza no tiene agujas. La gente se detiene debajo, mira hacia arriba y se queda quieta, sin saber si llega tarde. Algunos llevan ahí tanto que les han puesto bufanda. El relojero las quitó una noche, explica el reloj de arena que lo sustituye, porque a las cuatro y diez de la tarde fue feliz y no quiso que nadie se lo pasara de largo.

«Todavía son. Mire. Todavía son.»

- Quedarte hasta que sean: **+40 de vida, +4 de vida máxima**. No sabes cuánto rato pasa, y esa es la gracia. En algún momento el sol entra por una grieta, alguien se ríe, y sí: son las cuatro y diez.
- Ponerle tus dedos de agujas [11 vida]: **+2 de Destreza para siempre**. Marcas el tiempo con las manos y la plaza echa a andar de golpe. Entre un segundo y otro ves una rendija. Cabes de sobra.
- Mirar tu propio reloj: **nada**. También. Vaya. También.

### 301. Correo de la superficie (`letter_from_surface`)

Etapa 1: Un cuervo agotado te entrega un sobre. Ha tardado tantos pisos que se le han puesto blancas las plumas. Es de tu casa. Dice que el tejado aguanta, que la gata tuvo tres, que alguien preguntó por ti en el mercado y que no hace falta que contestes. Al final, donde siempre ponen «vuelve», han puesto otra cosa. Han puesto: «Cuéntanos hasta dónde llegaste».

- Contestar: **+5 de vida máxima, +3 de suerte**. Escribes el número del piso y lo miras. Escribes: «Y sigo». El cuervo se mete la carta bajo el ala, suspira y echa a andar escaleras arriba. Volar, dice, ya no.
- Leerla en voz alta: **+45 de vida**. Al tercer renglón hay alguien más escuchando, en la oscuridad. Luego otro. Cuando terminas, un gruñido muy bajo pregunta cómo se llamaban los gatitos.
- Guardarla para una noche peor [10 oro]: **+1 de Fuerza para siempre**. Pagas al cuervo por el silencio. En el bolsillo, sin abrir, calienta como un ladrillo sacado del horno.
- Darle agua al cuervo: **nada**. Bebe. Bebe muchísimo. «Hay otra», confiesa, «pero esa llegará cuando llegue».

### 302. El museo del piso cuatro (`fourth_floor_nostalgia`)

Etapa 1: Aquí han reconstruido el piso cuatro para los que lo echan de menos. Hay lava de papel, un horno que da calorcito y un jefe disfrazado que te amenaza con cariño. Los visitantes, que han bajado veinte y treinta pisos más, se pasean emocionados. «Aquí creí que se acababa», dice uno. «Aquí creí que me moría», dice otra. Se ríen los dos. Se dan la mano sin conocerse.

«¡Prepárate a morir! (La tienda está a la derecha.)»

- Enfrentarte al jefe disfrazado [8 vida]: **+150 de oro, +1 de suerte**. Pone todo de su parte. Tú, casi nada. Le dejas un golpe bueno al final para que lo cuente en casa, y el museo te da el sueldo de figurante.
- Tocar el horno: **+26 de vida, +2 de vida máxima**. Es el de verdad. Lo trajeron entero. Está tibio, y en la puerta alguien ha arañado una fecha y una inicial que podría ser la tuya.
- Comprar una postal: **nada**. «Estuve en el final», dice. Hay un montoncito así de alto.

### 303. El eco de tu primer combate (`echo_of_first_fight`)

Etapa 1: Oyes una pelea torpe al doblar la esquina: un golpe, un tropiezo, una disculpa. Eres tú. Es la primera, la del primer piso, que se quedó aquí resonando porque nadie la cerró. El esqueleto de entonces hace su papel sin ganas. La/El tú de entonces agarra la espada como si fuera una escoba. En dos turnos va a ganar por pura suerte, y todavía no lo sabe.

- Corregirle la postura: **mejoras una carta que eliges**. Le mueves un codo. No te ve, pero lo nota. A muchos pisos de distancia, tu codo de ahora encuentra por fin el sitio que llevaba buscando desde siempre.
- Quedarte a ver cómo gana: **+22 de vida, +3 de suerte**. Gana. Se queda mirando el montón de huesos con la boca abierta. Luego da un saltito. Habías olvidado por completo lo del saltito.
- Aplaudir muy bajo: **nada**. La/El tú de entonces se gira hacia la esquina. «¿Hola?» No contestas. Te acuerdas de aquel aplauso.

### 304. El cielo de las piezas sueltas (`spare_parts_heaven`)

Etapa 1: Tornillos que sobraron. La pieza que no encajaba y que alguien guardó «por si acaso». La llave de algo. Todas terminan aquí, en cajones con terciopelo, y una inventora con lupa las va presentando unas a otras. Asegura que cada una encaja con otra del mundo, y que su trabajo es la paciencia. Esta mañana se han encontrado dos. Todavía hay confeti.

«¿Traes algo que no sabes para qué sirve? Yo no pregunto. Yo sonrío.»

- Donar lo que te sobra: **+3 de suerte, pierdes una carta que eliges**. Es esa carta. Sí, esa. La inventora la gira, la prueba con una bisagra y con un silbato, y de pronto, con el botón de un abrigo: clic.
- Buscar tu pieza [70 oro]: **una reliquia al azar de 2★ o más**. Seis horas y catorce cajones. Cuando la encuentras no encaja con nada tuyo. Te la llevas por si acaso.
- Desearle suerte al silbato: **nada**. Todavía está solo. Tiene buen carácter. No tardará.

### 305. El cobrador de sueño (`sleep_debt_collector`)

Etapa 1: Debes once mil cuatrocientas horas de sueño. El cobrador trae el detalle: aquella noche en el piso dos, las guardias, las veces que dijiste «cinco minutos» y te levantaste. No se enfada. Extiende un colchón en mitad del pasillo, lo sacude y pone el despachador de números. Hay intereses, dice, pero se pueden pagar roncando.

«Firme aquí con los ojos cerrados.»

- Pagar una parte: **+55 de vida**. Caes. No sueñas. En algún momento alguien te tapa los pies. Cuando abres los ojos el cobrador está durmiendo en el suelo a tu lado, con la carpeta de almohada.
- Vender tus sueños de hoy: **+200 de oro**. Se los lleva en un frasco. Esa noche apagas la luz y no hay nada detrás, ni siquiera oscuridad. Es barato para ser descanso y caro para ser dinero.
- Declararte insomne profesional [12 vida]: **+2 de Destreza para siempre**. Te hacen una prueba: ocho horas de pie en una cuerda. La superas. El certificado viene con unas ojeras preciosas y con reflejos de gato.
- Pedir un aplazamiento: **nada**. «Cinco minutos», dices. Él apunta otra raya.

### 306. La carrera que empezó hace mucho (`ten_thousand_stairs_race`)

Etapa 1: Te adelanta un corredor. Lleva dorsal. Luego otro, luego una señora con cántaro. La carrera consiste en llegar al fondo, y como no hay fondo nadie ha ganado ni perdido, y hay un ambiente estupendo. En el puesto de avituallamiento te dan agua y te cuentan que la salida fue hace noventa años. El que va primero acaba de pasar. Es el que va último. No se ha dado cuenta.

«¡Ánimo, que solo queda!»

- Correr un tramo [10 vida]: **+1 de Fuerza para siempre, +1 de Destreza para siempre**. Al principio te duelen las piernas. Después te duelen a la vez que a todos, y eso resulta ser algo completamente distinto.
- Vender agua: **+190 de oro**. En carreras infinitas, el negocio está en el agua. Lo sabe hasta la señora del cántaro, que resulta ser tu competencia y tu mejor clienta.
- Sostener la cinta de meta: **nada**. La sostienes un rato, aunque no venga nadie. Pasan todos por debajo, encantados.

### 307. La exposición de tus cicatrices (`museum_of_your_wounds`)

Etapa 1: «Entrada gratuita para la/el artista.» En las vitrinas están todas tus heridas, cada una con su foco: la de la rata, la del borde de la mesa, aquella tan fea del piso tres. El comisario, con su máscara de pájaro, habla en susurros. El público lleva horas delante de una pequeñita, en la rodilla, de cuando tenías siete años. «Fíjese», dice alguien, secándose los ojos. «Fíjese cómo cerró.»

«Es una obra que habla, sobre todo, de lo que pasó después.»

- Firmar el libro de visitas: **+8 de vida máxima**. «Gracias por venir», pones. Es lo mismo que has querido decirle toda la vida a tu cuerpo.
- Vender una: **+260 de oro**. Un coleccionista se queda con la del hombro. Al quitártela, el brazo sube más arriba. Pero cuando llueve echas de menos algo, y no sabes el qué.
- Donar una pieza nueva [16 vida]: **+2 de Fuerza para siempre**. Aquí mismo, en directo. Hay desmayos, hay ovación. El comisario retira un jarrón para hacerle sitio.
- Preguntar por el baño: **nada**. «Sala siete. Todo recto por la adolescencia.»

### 308. El vendedor de pisos (`merchant_of_floors`)

Etapa 1: «Pisos con encanto.» El vendedor lleva las llaves de seis plantas enteras colgadas del cinturón y te las va enseñando en maquetas. Esta tiene mucha luz, si te gusta el fuego. Esta es tranquila: los inquilinos murieron todos. Te explica que comprar uno sale a cuenta, porque el que tienes debajo ya no te lo encuentras. Baja la voz. Hay uno que no tiene en catálogo. Es donde vivía él.

«No tiene nada de especial. Se oía a los vecinos.»

- Comprar el suyo y devolvérselo [200 oro]: **+10 de vida máxima, +5 de suerte**. Se queda con la llave en la mano sin saber qué hacer con la otra mano. Cierra el puesto. Por primera vez en muchos años tiene adonde no llegar tarde.
- Comprar una maqueta [90 oro]: **una reliquia al azar de 3★ o más**. En el desván de la casita hay un baúl, y el baúl, cosa rara en una maqueta, es de tamaño natural.
- Decir que solo mirabas: **nada**. «Como todos», dice, y sopla el polvo de un piso que tenía un río.

### 309. Cada piso canta su nota (`choir_of_floors`)

Etapa 1: El sacerdote ha descubierto que cada piso, si pegas la oreja, zumba. El primero es un do, gastado de tanta gente. El cuarto, un fa con humo. Lleva años bajando para apuntarlos, y la partitura ya da la vuelta a la capilla. Cree que es una canción. Cree que, cuando la tenga entera, alguien se pondrá en pie en algún sitio. Le falta la nota de este piso. Le falta porque eres tú la que lo está pisando.

«Quieta/o. Quieta/o. Respire normal. ¡Eso era!»

- Dejar que te apunte: **+20 de vida, +4 de suerte**. Es una nota rara, un poco desafinada, y todo lo que hay antes, al oírla, cobra sentido. Se la oyes tararear por el pasillo toda la noche.
- Tocar lo que lleva escrito [14 vida]: **+2 de Fuerza para siempre**. Pisas los pedales. Los pisos responden uno a uno, desde arriba, como puertas que se abren de golpe. Cuando llega al tuyo tienes los puños cerrados y ganas de que venga alguien.
- Contener la respiración: **nada**. Un silencio. Lo apunta también. «Los silencios», dice, «son lo más difícil».

### 310. El dios que se perdió (`small_god_lost`)

Etapa 1: Es un dios pequeño, de los de bolsillo, y lo dejaron olvidado en una mudanza de pueblo. Desde entonces baja buscando a los suyos. Ha preguntado en cada piso. Nadie le reza, claro, si nadie sabe qué hace: era el dios de que no se apagara el horno por la noche. Se pone de puntillas para verte la cara. Pregunta si por casualidad horneas.

«Hago milagros de este tamaño. Mira. ¿Lo has visto? Hay que fijarse.»

- Creer en él: **+6 de vida máxima, +1 de Fuerza para siempre**. No tienes horno. Se te ocurre, en cambio, una cosa que tampoco quieres que se apague por la noche, y se la encargas. Se le hincha el pecho. Se le hincha tantísimo.
- Pedirle un milagro de su tamaño: **+30 de vida, copias una carta que eliges**. Cierra los puños, se pone rojo. ¡Pop! Ahora hay dos de una de tus cartas. Él está más sorprendido que tú.
- Venderlo en el mercado de reliquias: **+330 de oro**. Lo envuelven bien. Desde dentro del papel, una vocecita pregunta si queda mucho para llegar a casa.
- Indicarle el camino de arriba: **nada**. «¡Gracias!», dice, y empieza a subir el primer escalón. Le llega por el pecho.

### 311. La amnistía de las sombras (`shadow_tax_amnesty`)

Etapa 1: Hoy, y solo hoy, las sombras pueden pedir el divorcio. Hay cola en el juzgado. La mayoría no quiere irse, pero sí decir un par de cosas. La tuya se pone delante de ti, por primera vez, y se aclara la garganta. Que siempre andas demasiado deprisa. Que ya podrías mirar alguna vez hacia abajo. Que lo del charco no te lo perdona. Se le quiebra un poco la voz.

«Y que duermes con la luz apagada. ¿Tú sabes cómo se está ahí?»

- Pedirle perdón: **+25 de vida, +3 de suerte**. Dejas una vela encendida. Se sientan pared con pared. No firma nada. A partir de entonces, cuando algo te ataca por la espalda, hay alguien que ya estaba mirando.
- Repartir los bienes: **+170 de oro, +1 de suerte**. Te quedas tú con el ruido y ella con la silueta. Salen del juzgado cada una por un lado, y a los tres pasos se esperan.
- Ofrecerle turnarse [12 vida]: **+2 de Destreza para siempre**. Una hora en el suelo, plana, pegada a los pies de alguien. Se aprende a pasar por debajo de las puertas. Se aprende muchísimo.
- Saltar por encima: **nada**. Salta ella también. Aterrizan juntas. No se puede estar enfadada con quien aterriza así.

### 312. Atención al cliente del abismo (`abyss_customer_service`)

Etapa 1: «Su grito es importante para nosotros.» El abismo ha abierto una ventanilla porque se le acumulaban las reclamaciones de la gente que lo mira. Un muchacho con auriculares anota la tuya. ¿El abismo le devolvió la mirada? ¿Diría usted que fue una mirada amable, neutra o devoradora? Por la rendija de detrás se ve el abismo de verdad, retorciéndose las manos.

«Le paso con el departamento correspondiente. Es también el abismo.»

- Poner la mejor puntuación: **+60 de oro, +4 de suerte**. «¿De verdad?», se oye desde el fondo, con un eco tremendo. El muchacho se quita los auriculares. Dice que nunca, en toda su carrera.
- Pedir una compensación: **una reliquia al azar de 2★ o más**. El protocolo contempla un detalle de cortesía. El detalle sube desde muy abajo, colgado de un hilo, y tarda cuarenta minutos.
- Pedir hablar con el responsable [15 vida]: **eliges 1 de 3 cartas de 5★ o más**. Te asomas. Se asoma. Se sostienen la mirada. En algún momento uno de los dos aprende algo del otro, y el abismo parpadea primero.
- Colgar: **nada**. Tuuu. Tuuu. Tuuu, dice el vacío.

### 313. El barco del techo (`ship_in_the_ceiling`)

Etapa 1: Hay un barco navegando por el techo. Se ve la quilla, el timón y, de vez en cuando, un ancla que baja rozando los muebles. El barquero que vive debajo ya ni se inmuta: recoge lo que se les cae. Hoy ha sido un catalejo, dos naranjas y un marinero, que está sentado a la mesa tomando caldo y pregunta, muy educadamente, por qué vives en el fondo.

«Agárrate al ancla cuando pase. O no. Aquí abajo también hay caldo.»

- Agarrarte al ancla [13 vida]: **+240 de oro**. Media hora de travesía sobre un mar que nunca has visto. Te bajan con una paga, la cara quemada por el sol y arena en las botas.
- Quedarte al caldo: **+42 de vida**. El marinero cuenta que arriba dicen que esto es un arrecife. Que se ven luces. Que a veces, en las noches claras, se oye cantar.
- Devolver el catalejo: **nada**. Lo lanzas hacia arriba. No cae. Alguien grita «¡gracias!» en un idioma con viento.

### 314. La subasta de los finales (`auction_of_endings`)

Etapa 1: Lote catorce: un final feliz, poco uso, con perro. Lote quince: una muerte heroica, incluye clima. El subastador va por el dieciséis, que es un sobre cerrado con tu nombre. Se hace el silencio. Hay cuatro paletas en alto. No reconoces a nadie, y sin embargo todos te miran con cariño, como a la/al protagonista de algo que ya han leído.

«Doscientos por el sobre. ¿Alguien más? ¿Nadie? ¿Usted?»

- Comprarlo sin abrir [180 oro]: **+9 de vida máxima, +4 de suerte**. Lo quemas en el candelabro, delante de todos. Hay un grito ahogado, una pausa, y luego la sala entera se pone de pie.
- Vender tu final: **+380 de oro**. El del fondo se lo lleva. Lo abre, lo lee, se sonroja y lo cierra enseguida. «Muy bonito», dice, y ya no puede volver a mirarte a los ojos.
- Pujar por la muerte heroica [18 vida]: **una carta que eliges se vuelve dorada**. La estrenas ahí mismo y te sobra. Con lo que ha quedado del clima, una de tus cartas se ha puesto de un color que solo existe al final de las historias.
- Llevarte al perro: **nada**. El perro ya estaba decidido. Mueve la cola. Se queda con el lote catorce, que es lo justo.

### 315. El pozo que contesta desde el otro lado (`well_with_no_bottom`)

Etapa 1: Tiras una piedra al pozo y esperas el «plof». Esperas. Te sientas. Sacas algo de comer. Al rato, desde arriba, desde el agujero del techo que no habías visto, cae una piedra y te da en la cabeza. Es la tuya. Viene con una nota atada, escrita deprisa: «¿Podrían dejar de tirar piedras? Tenemos niños».

- Tirar una carta de disculpa: **+4 de suerte**. Media hora después cae la respuesta, con un dibujo infantil: un monigote agachado junto a un pozo, saludando. Hay una nube encima. La nube es tuya; la has pintado tú al soplar.
- Tirar monedas [40 oro]: **+210 de oro**. «¡Ah, bueno!», dice la nota siguiente, y con ella caen las de vuelta. Se ve que allí las devaluaron y son, según dicen, «cosas redondas de los de arriba».
- Saltar [17 vida]: **una reliquia al azar de 3★ o más**. Caes, caes y caes, y aterrizas en el mismo borde del que saltaste. Traes en la mano algo que has tenido que agarrar por el camino.
- Frotarte la cabeza: **nada**. Un chichón. Merecido.

### 316. El frente de los cuadros (`war_of_portraits`)

Etapa 1: En el salón de batallas, los cuadros han entrado en guerra. Los húsares del lienzo grande saltan al bodegón y se atrincheran detrás de una sandía. Los pastores resisten. Al comandante lo pintaron señalando hacia la derecha y no puede señalar otra cosa, así que su ejército lleva tres semanas avanzando hacia la derecha, contra la pared. Tiene los ojos llenos de lágrimas al óleo.

«¡A la derecha, valientes! ¡Por lo que más quieran, que alguien gire el cuadro!»

- Girar el cuadro: **+110 de oro, +3 de suerte**. El ejército entero ve por primera vez la izquierda. Hay un prado. Rompen filas. La paz se firma sobre la sandía.
- Entrar en la batalla [14 vida]: **eliges 1 de 3 cartas de 4★ o más, +1 de Fuerza para siempre**. El óleo se te mete en los pulmones. Sales por el marco de al lado, condecorada/o, oliendo a trementina, y durante días lo que golpeas se queda con pinceladas.
- Comerte la sandía: **nada**. Sabe a barniz. Los pastores se rinden.

### 317. El piso que se está apagando (`last_candle_floor`)

Etapa 1: Este piso ya casi no está. Le quedan una pared, media lámpara y una vela que corre de una esquina a otra, sosteniéndolo a base de ir a mirarlo. Lo que ella deja de ver se borra. No puede dormir, no puede pestañear. Te lo cuenta sin dejar de correr. Aquí hubo un baile, dice. Aquí se escondían los niños. Aquí, por favor, sigue mirando aquí mientras voy allí.

«No hace falta que lo quieras. Con que lo mires.»

- Quedarte mirando mientras duerme [12 vida]: **+9 de vida máxima**. Toda la noche con los ojos abiertos. Te lagrimean, te arden. Cuando la vela despierta el piso tiene una ventana más. No era de aquí: es de una casa que tú conociste.
- Memorizarlo y seguir: **+20 de vida, +2 de suerte, eliges 1 de 3 cartas de 4★ o más**. Lo repites por el pasillo: baile, niños, lámpara. A tu espalda se apaga del todo, sin ruido. Pero tú vas haciendo esquina con él dentro.
- Cerrar los ojos: **nada**. Un segundo. Al abrirlos falta media lámpara.

### 318. El rumor del fondo (`bottom_rumor`)

Etapa 1: En este cruce se cuenta que hay fondo. Lo dicen en voz muy baja, con la cara que pone la gente al hablar de un pueblo donde nunca han estado. El ciempiés minero vio una vez a alguien que volvía de él. Subía sin prisa, con las manos en los bolsillos. «¿Y qué hay?», le preguntaron. Se lo pensó cuatro escalones. «Una silla», dijo.

«Una silla. Fíjese usted. Y nosotros cavando.»

- Preguntar por dónde: **+25 de vida, +3 de suerte**. Señala con las cien patas a la vez. Es como si un campo de trigo te indicara el camino. No hay pérdida: hay que bajar cuando ya no apetezca y sin esperar nada. Marca: `bottom_guard_open` → `bottom_guard`.
- Cavar con él un turno [14 vida]: **+300 de oro**. La veta no se acaba. Nada aquí se acaba, y a él, dice, eso es justo lo que le quita el sueño.
- Decir que no hay fondo: **nada**. «Claro, claro», dice, y te da la razón con una ternura insoportable.

### 319. La que guarda la silla (`bottom_guard`)

Etapa 1: Hay una centinela en mitad de nada, con un farol. Detrás de ella el suelo es distinto, más quieto. No te pide contraseña ni te apunta con la lanza. Te pregunta si estás cansada/o, y si al decir que no estás mintiendo. Solo se pasa cansada/o. A los otros, a los que traen prisa, les dice que es por allí, y los pobres van.

«No es un examen. Es que la silla es pequeña y la prisa ocupa muchísimo.»

- Decir que sí, que estás cansada/o: **+45 de vida**. Es la primera vez que lo dices en voz alta. La lanza baja. Te aparta el pelo de la cara con un gesto que no esperabas de alguien de piedra. Marca: `bottom_chair_open` → `bottom_chair`.
- Batirte con ella [18 vida]: **+2 de Fuerza para siempre, +1 de Destreza para siempre**. Lo entiende: hay cansancios que solo salen así. Te deja pelear hasta que se te caen los brazos. «Ahora sí», dice. Pero ya no quieres pasar. Quieres volver a hacerlo.
- Decir que estás perfectamente: **nada**. «Por allí», señala, sin ironía ninguna.

### 320. Una silla (`bottom_chair`)

Etapa 1: Es verdad. Hay una silla. De madera, de cocina, con una pata calzada con un papel doblado. No hay trono ni monstruo ni voz. La torre entera descansa sobre este punto, tan ligera, y lo que la sostiene es que alguien, de vez en cuando, llega y se sienta. Desdoblas el papel de la pata. Pone: «Cojea un poco. Te acostumbras». Y debajo, miles de firmas, y un lápiz.

- Sentarte: **+99 de vida, +15 de vida máxima, +5 de suerte**. Te sientas. Eso es todo. Muy arriba, en el primer piso, a alguien que acaba de llegar se le pasa el miedo de golpe y no sabe por qué.
- Llevarte la piedra que la calza: **reliquia `bottom_stone`**. Debajo del papel había una piedrecita. Es el fondo. Cabe en la mano. Mientras la lleves tendrás dónde apoyar todo lo que has ido recogiendo.
- Firmar: **mejoras todo el mazo**. Buscas un hueco. Lees algunas: hay letras de niño, hay una huella de rata, hay una que se parece a la tuya. Al poner tu nombre, todo lo que sabes hacer se coloca en su sitio.
- Mirar un poco más: **nada**. No hay nada más. No hacía falta.

### 321. Este piso ya lo has visto (`repeating_floor`)

Etapa 1: Sabes lo que hay detrás de esa puerta. Una araña que teje, un cuadro torcido, una gotera en re. Abres. Una araña que teje, un cuadro torcido, una gotera en re. La araña tampoco levanta la vista. «Se están acabando los pisos», comenta. «Han empezado a repetir. Yo cambio un hilo cada vez, por si alguien se fija.»

«¿Cuál he cambiado hoy? Sin prisa. Tienes varias vidas.»

- Buscar el hilo (60% éxito): **+5 de suerte, eliges 1 de 3 cartas de 4★ o más**. El tercero por la izquierda: es azul. Deja caer la labor. Ocho patas se tapan ocho ojos. «Diecinueve años», dice. «Diecinueve años cambiando un hilo.» Si falla, **+10 de vida**. No lo encuentras. «No pasa nada», dice, y es evidente que pasa. Te ofrece un té, igual que las otras veces.
- Enderezar el cuadro: **+280 de oro**. Detrás hay un hueco con lo que han ido dejando las que lo enderezaron antes. Tomas un poco. Dejas un poco. Lo vuelves a torcer.
- Cerrar y volver a abrir: **nada**. Una araña que teje, un cuadro torcido, una gotera en mi bemol. Vaya.

### 322. El monumento a ti (`your_own_statue`)

Etapa 1: Han levantado una estatua tuya. Es enorme y no se parece: te han puesto una mandíbula que no tienes y una mirada muy noble hacia un punto donde no hay nada. Los niños trasgo hacen excursiones. La guía explica que la heroína/el héroe jamás dudó. Una gárgola anciana, posada en tu hombro de mármol, te reconoce y arquea una ceja. No dice nada. Está esperando a ver qué haces.

- Contar la verdad: **+7 de vida máxima, +3 de suerte**. «Dudó todo el rato», dices. Hay un murmullo. Un niño con la rodilla vendada levanta la mano. «¿Y cómo se baja dudando?» Se quedan hablando hasta que se hace de noche.
- Cobrar por los derechos de imagen: **+350 de oro**. Con retroactividad. La guía te lleva a la tienda de recuerdos y, sin mirarte, te da la caja. Hay un llavero contigo. Te lo quedas.
- Aprender de la estatua [13 vida]: **+2 de Fuerza para siempre**. Imitas la postura. Es ridícula. La aguantas. A la hora empieza a serlo menos, y cuando bajas del pedestal algo de mármol se viene contigo.
- Decir que no eres tú: **nada**. «Se nota», dice la guía, muy amable. «Ella/Él era más alta/o.»

### 323. El tren que atraviesa los pisos (`train_of_floors`)

Etapa 1: El silbato suena debajo de tus pies. El suelo se abre con educación y sale un tren vertical, de abajo arriba, con las luces encendidas y todos los pasajeros sentados en las paredes. Para un minuto. Son los que ya terminaron, dice el revisor: vuelven a casa. Hay un asiento libre junto a una ventanilla. Alguien ha dejado encima un ramo pequeño, para que no lo ocupen.

«El suyo es, sí. No caduca. ¿Hoy?»

- «Hoy no»: **+2 de suerte, +1 de Fuerza para siempre, +1 de Destreza para siempre**. Se quita la gorra. Había una apuesta en la cabina, y acaba de ganarla. El tren arranca hacia arriba, y desde una ventanilla una mujer que no conoces te dice adiós como si te conociera.
- Pedir que lleven un recado: **+40 de vida, +4 de vida máxima**. «Que estoy comiendo bien.» El revisor lo apunta palabra por palabra. Te pide que lo repitas, porque se le ha metido algo en el ojo.
- Vaciar el vagón de carga [12 vida]: **+340 de oro**. Llevan lo que no han podido gastar. A donde van no hace falta, así que hasta te ayudan a bajarlo.
- Oler el ramo: **nada**. Es de las flores de la puerta de tu casa. Lo vuelves a dejar en el asiento.

### 324. La oscuridad que pregunta (`dark_that_asks`)

Etapa 1: La antorcha se apaga y la oscuridad, por una vez, no aprovecha. Está muy cerca. Notas que quiere decir algo y que le cuesta. Lleva toda la eternidad oyendo gritar a la gente cuando ella llega, y ha pensado, dice con mil vocecitas que no se ponen de acuerdo, ha pensado que a lo mejor, si preguntaba antes. ¿Puedo? ¿Puedo estar aquí contigo?

«no tenemos frío no mordemos bueno un poco»

- Decirle que sí: **+8 de vida máxima, +3 de suerte**. Se sienta. Es blanda. Pasan los minutos y, sin dientes y sin nombre, la oscuridad resulta ser exactamente lo que hay dentro de una manta.
- Preguntarle qué ve [10 vida]: **+3 de Destreza para siempre**. Lo ve todo. Te presta el truco un rato: consiste en no mirar, sino en estar. Cuando vuelve la luz te mueves como si las paredes te avisaran.
- Encender otra antorcha: **+270 de oro**. «ah bueno», dice, y se va encogiendo hacia los rincones. Por donde ella estaba queda el suelo lleno de lo que la gente soltó al correr.
- No contestar: **nada**. Se quedan esperando. No sabes quién se duerme antes.

### 325. La última tienda (`shop_at_the_end`)

Etapa 1: En la vitrina hay polvo y un solo artículo. El tendero está dormido con la mejilla sobre el mostrador. Al sonar la campanilla se levanta de un brinco, se peina con los dedos, te da la bienvenida, tira un perchero, vuelve a darte la bienvenida. Eres la primera visita desde que abrió. Lo ha estado guardando para ti. Bueno: para quien fuera. Pero ahora que te ve, para ti.

«¿Se lo envuelvo? Tengo papel. Compré muchísimo papel.»

- Comprarlo [220 oro]: **una reliquia al azar de 4★ o más**. Lo envuelve tan bien que da pena abrirlo. Sale a la puerta a despedirte. Sigue saludando mucho después de que dobles la esquina: lo sabes por la campanilla.
- Preguntarle cómo va el negocio: **+15 de vida, +4 de suerte**. «Estupendamente», dice, y se le escapa la verdad por los ojos. Se toman algo. Al irte, coloca en la puerta un cartel recién escrito: «Ha venido alguien».
- Llevártelo sin pagar [11 vida]: **+2 Heridas en tu mazo, una reliquia al azar de 3★ o más**. No te persigue. Se queda en la puerta con el papel de regalo en las manos. Eso se clava dos veces.
- Prometer volver: **nada**. «¡Claro! ¡Cuando quiera! ¡Estamos siempre!»

### 326. El taller de los monstruos nuevos (`inventor_of_monsters`)

Etapa 1: Se le han acabado los monstruos. Ha puesto tentáculos a todo lo que se dejaba, y ya ni él se asusta. En la mesa hay bocetos arrugados: «¿Un ganso?». Al verte entrar se le ilumina la cara cansada y te pide, por favor, algo de verdad. Tú que vienes de ahí fuera. ¿Qué te da miedo, miedo? No grites. Dilo flojito. Tiene un lápiz.

«Que no sea la muerte. Ya la hice. Se quedó en nada.»

- Decírselo: **+7 de vida máxima, mejoras una carta que eliges**. Deja de dibujar a media frase. Se quita las gafas. «Eso no lo voy a hacer», dice, y rompe la hoja en pedazos muy pequeños. Luego te enseña algo que sirve contra ello.
- Proponerle el ganso: **+5 de suerte**. Lo dibuja por no hacerte un feo. Lo mira. Lo mira otra vez, de lejos. «Dios mío», susurra. Hoy no dormirá nadie.
- Dejar que te use de modelo [18 vida]: **+3 de Fuerza para siempre**. Cuatro horas sin moverte. El monstruo que le sale tiene tu cara cuando no puedes más. Es, con muchísima diferencia, el que más miedo da, y ahora sabes cómo se pone.
- Decir que nada: **nada**. Apunta «nada». Lo subraya. Empieza a dibujar un cuarto vacío, y te vas deprisa.

### 327. La boda que no termina (`eternal_wedding`)

Etapa 1: Llevan bailando treinta y un años. Se casaron, fue precioso, y a la hora de despedirse nadie quiso ser el primero en irse. Los novios tienen el pelo blanco. El vals es siempre el mismo, pero lo tocan cada vez más despacio. Queda tarta, no se sabe cómo. La madrina te pone una copa en la mano y te suplica, sin dejar de sonreír, que te inventes una excusa para todos.

«Una buena. Que no ofenda. ¡Mi marido lleva mal zapato desde el primer día!»

- Bailar el último vals: **+50 de vida, +3 de suerte**. Les pides la pista. Bailas sola/o, fatal, con muchísimo sentimiento, y cuando la música para la dejas parada. Hay un silencio larguísimo. Alguien, bendito sea, empieza a buscar su abrigo.
- Dar un discurso: **+280 de oro**. Hablas del amor, del tiempo y de los pies. La colecta de los invitados, agradecidos, no cabe en el sombrero.
- Quedarte una pieza más [4 vida máxima]: **+3 de suerte, copias una carta que eliges**. Una más, solo una. Cuando te das cuenta ha amanecido tres veces. Has aprendido lo que saben los novios: que las cosas buenas se hacen dos veces.
- Robar un trozo de tarta: **nada**. Sigue esponjosa. No preguntes.

### 328. Cómo se llama la torre (`name_of_the_tower`)

Etapa 1: Han descubierto que la torre tiene nombre y que, si se le llama, responde. Han probado con miles. Los monjes van por la letra M. El abad, agotado, te invita a decir uno cualquiera, el primero que se te venga a la boca. Entonces te das cuenta de que la has llamado muchas veces, a gritos, tropezando, con la frente apoyada en una pared; y que, cada vez, algo te sostuvo.

«No hace falta que sea bonito. Los bonitos ya los hemos gastado.»

- Llamarla como tú la llamas: **+40 de vida, +10 de vida máxima**. Es un insulto. Es un insulto cariñosísimo. Toda la piedra se estremece, y una baldosa bajo tus pies se calienta despacio, como una mejilla. Los monjes tachan cuatro mil páginas.
- Decirle el de quien echas de menos: **+6 de suerte**. No contesta. Pero esa noche, en tu cuarto, la gotera no suena.
- Gritarle que pare [15 vida]: **mejoras todo el mazo**. «NO SÉ», dice. Es una voz enorme y muy joven. «NO SÉ CÓMO.» Y del susto, o de la pena, o por compensarte, te da todo lo que tiene a mano.
- Decir «Torre»: **nada**. «Ese fue el primero que probamos», suspira el abad.

### 329. La carta que cruza todos los pisos (`queen_of_ants_letter`)

Etapa 1: Los escarabajos pasan un papelito de pata en pata. Cruza toda la torre: sale de la de arriba y tardará siglos en llegar a la de abajo. Está prohibido leerlo, así que se lo saben todos. «Dice que está bien», te resume uno. «Que si la otra está bien también.» Por el camino, cada uno le ha añadido una rayita. Ya es más rayitas que carta.

«Hoy me toca a mí. Llevo la vida entera entrenando para estos cuatro metros.»

- Llevarla tú un tramo: **+15 de vida, +4 de suerte**. Bajas diez pisos en un día. En la siguiente posta no quieren creerte. Hay fiesta. Hay discurso. Nadie en la historia del correo había ido tan lejos con ella en la mano.
- Alfombrarle el camino [60 oro]: **+6 de vida máxima**. Cuatro metros de tela roja. Los recorre tan despacio, tan tieso, que se hace de noche, y ninguno de los que miran se mueve.
- Añadir una rayita: **nada**. La tuya. Con un puntito.

### 330. La partida que se juega con pisos (`devil_at_chess`)

Etapa 1: Dos cosas muy grandes juegan a algo muy lento. El tablero es la torre. Llevas un rato sospechándolo: ese pasillo que se cerró, aquel cofre tan oportuno. Uno mueve monstruos; el otro te mueve a ti. No se han dado cuenta de que estás en la mesa, entre las tazas, escuchando. El que juega contigo está a punto de hacer una tontería con tal de no perderte. El otro lo sabe.

«Le tienes cariño a esa pieza.» «Cállate y tira.»

- Moverte tú [14 vida]: **+2 de Fuerza para siempre, +1 de Destreza para siempre**. Das un paso. Uno solo, a la izquierda. Arriba se hace un silencio de catedral. «¿Has sido tú?», pregunta uno. «No», dice el otro. «Yo tampoco.»
- Escuchar la estrategia: **+2 de suerte, eliges 1 de 3 cartas de 5★ o más**. Hablan de ti con números. Pero al final, cuando el otro va por té, el tuyo se inclina hacia el tablero y dice bajísimo: «Por la derecha hay menos».
- Robarles la apuesta: **+390 de oro**. Es una montaña de monedas del tamaño de ruedas. Te llevas una rodando. Se culparán entre ellos durante doscientos años.
- Volver a tu casilla: **nada**. A tiempo. El dedo baja, enorme, delicadísimo, y se posa sobre tu cabeza.

### 331. El pueblo de quienes se quedaron (`colony_of_heroes`)

Etapa 1: Aquí el camino se ensancha y hay casas. Son de quienes, al llegar a este piso, se dieron cuenta de que ya no recordaban por qué bajaban y decidieron que no era mala noticia. Hay una guerrera que hace queso. Hay un mago que solo enciende chimeneas. Te sacan una silla sin preguntar. Es muy fácil quedarse, te avisan, y te lo avisan de verdad, poniéndote pan delante.

«La casa azul está libre. Lo digo por decir. Tiene parra.»

- Pasar la noche: **+70 de vida**. Una cama con sábanas. Un grillo. Por la mañana hay un segundo, con la mano en la puerta de la casa azul, del que no hablarás nunca.
- Pelear en las fiestas del pueblo [13 vida]: **+2 de Fuerza para siempre**. Son peleas de broma. La guerrera del queso te tira al suelo ocho veces y te levanta nueve. Cuánto sabe esta gente que ya no necesita saberlo.
- Dejarles tus cosas de más: **+5 de suerte, pierdes una carta que eliges**. Te quitan un peso y lo cuelgan en la entrada, donde los demás. Es el perchero más triste y más alegre del mundo.
- No sentarte: **nada**. «Haces bien», dice la guerrera. Te mete el pan en la bolsa.

### 332. El cielo apolillado (`moth_eaten_sky`)

Etapa 1: Alguien colgó un cielo en este piso para que la gente no se angustiara, y se lo han comido las polillas. Por los agujeros se ve lo que hay detrás. No es piedra. No es oscuridad. Hay una sastra zurciendo, con la boca llena de alfileres, que te pide por señas que no mires, y por señas, después, que mires si quieres pero que no se lo cuentes a nadie.

- Ayudar a zurcir: **+6 de vida máxima, +1 de Destreza para siempre**. Puntadas pequeñas, de dentro afuera. Coses una estrella un poco torcida. Desde abajo, un niño la señala: esa, dice, esa es la mía.
- Mirar [15 vida]: **+3 de suerte, una carta que eliges se vuelve dorada**. Bueno. Ahora lo sabes. Una de tus cartas lo sabe también, y brilla con toda la discreción de la que es capaz. No se lo cuentas a nadie.
- Darle un alfiler: **nada**. Se le había caído. Eran siete; con seis no hay cielo que aguante.

### 333. Lo que hay debajo (`beast_that_carries`)

Etapa 1: El suelo sube y baja. Muy despacio. Llevas quince pisos notándolo sin querer notarlo. Aquí, por fin, hay un sitio donde la piedra se convierte en piel, y donde pone la mano la gente que pasa. Está gastado y tibio. Algo inmenso camina debajo de toda la torre, llevándola a cuestas, y hace tanto que nadie le habla que ha creído, todo este tiempo, que iba solo.

- Decirle que van muchos: **+40 de vida, +12 de vida máxima**. Se detiene. La torre entera se detiene. En cada piso, a la vez, a alguien se le cae una taza. Luego reanuda la marcha, y el paso es otro: el de quien vuelve a casa acompañado.
- Preguntarle si pesa: **+3 de Fuerza para siempre**. «Lo justo», contesta una voz que oyes con los huesos. Y te explica cómo se hace, porque no es cuestión de fuerza: es ir pensando en los de arriba.
- Pedirle que los deje aquí [20 vida]: **+3 de suerte, una reliquia al azar de 4★ o más**. Lo piensa medio día. «No sé si hay aquí», dice. Pero sacude un poco el lomo, y de una grieta antiquísima cae una cosa que alguien perdió antes de que hubiera pisos.
- Dejar la mano un rato: **nada**. Sube y baja. Sube y baja.

### 334. La que viene detrás (`future_heroine`)

Etapa 1: Encuentras a una muchacha dormida en un rincón, abrazada a una espada que le queda grande. Ha llegado hasta aquí. Tiene tu mapa: el tuyo, el que tiraste en el piso seis, planchado con las manos y lleno de anotaciones. En los márgenes ha ido escribiendo «aquí descansó», «aquí se equivocó y siguió», «por aquí no pasó, no sé por qué». Está a punto de alcanzarte. No quieres despertarla.

- Dejarle una pista: **+6 de suerte**. Corriges una anotación. Donde ponía «no sé por qué», escribes: «Porque olía a sopa y me dio pena». Añades: «Tú entra».
- Dejarle una carta tuya: **+9 de vida máxima, pierdes una carta que eliges, +1 de Fuerza para siempre**. La metes entre sus dedos. Es de las buenas. Se queda contigo, en el sitio donde iba, una cosa que pesa muchísimo menos y tira muchísimo más.
- Leer sus notas [8 vida]: **mejoras todo el mazo**. Te ha estudiado mejor de lo que tú te conoces. En la página once hay una lista: «Cosas que haría yo distintas». Las lees todas. Tiene razón en todas.
- Taparla con tu capa: **nada**. Tendrás frío un piso o dos. Ella, al despertar, no sabrá explicarlo.

### 335. Los pisos te devuelven algo (`tribunal_of_floors`)

Etapa 1: Los han convocado a todos. Quince pisos sentados en bancada, incómodos, con sus humedades y sus lámparas. Se te acusa de haber pasado. La sala murmura. Pero cuando le toca declarar al primero, un pasillo viejo y sin gracia, se levanta y dice que él quería, si puede ser, aportar una cosa a favor. Y luego se levanta otro. Y el cuarto, llorando brasas.

«Que conste en acta que todos quieren hablar a la vez.»

- Escucharlos: **+14 de vida máxima, +4 de suerte**. «Barrió un poco», dice el tercero. «Pidió perdón a una puerta», dice el octavo. Dura horas. Absuelta/o. Más que absuelta/o: te dan las gracias por escrito.
- Aceptar la indemnización: **+520 de oro**. Por daños, perjuicios y goteras. El juez firma sin leer. El primer piso te mete además, a escondidas, su moneda de los domingos.
- Declararte culpable [20 vida]: **+2 de Fuerza para siempre, +2 de Destreza para siempre**. «Pasé», dices. «Y volvería a pasar.» El mazo cae. La condena es seguir. Se ponen todos en pie, y juraría que era eso lo que esperaban oír.
- Acogerte a tu derecho a callar: **nada**. El silencio de quince pisos juntos se parece muchísimo a un abrazo.

### 336. La fábrica de mañanas (`sun_factory`)

Etapa 1: Aquí se fabrican las mañanas. Salen por la cinta, una detrás de otra, todavía calientes, y unos autómatas les ponen el gallo, la niebla y el olor a pan. La del jueves tiene una abolladura. El encargado te confiesa que nunca han visto ninguna puesta: las mandan hacia arriba por un tubo, y de allí jamás ha vuelto nadie a decir si gustan.

«¿Usted las ha usado? ¿De verdad? ¿Y… y qué tal?»

- Contarles una entera: **+30 de vida, +5 de suerte**. Paras la cadena de producción cuarenta minutos. Escuchan con las pinzas quietas. Al llegar a lo del pan, uno, el que pone el pan, tiene que sentarse.
- Llevarte la abollada [120 oro]: **+9 de vida máxima, mejoras una carta que eliges**. Con descuento por defecto de fábrica. La abres esa misma noche. Tiene la abolladura justo a las siete, y a las siete, exactamente, todo se para un ratito para ti.
- Hacer un turno en la fundición [16 vida]: **+420 de oro**. Se cobra muy bien. Se suda luz. Sales de noche, claro: es la única hora a la que no se fabrica.
- Decir que madrugar no es lo tuyo: **nada**. La cinta se detiene. Se hace un silencio horrible.

### 337. La carta que te juega a ti (`card_that_plays_you`)

Etapa 1: Hay una mano enorme, y en la mano, abiertas en abanico, están tú y otras cuatro. No te puedes mover. Tampoco hace falta: tienes un coste, unos números y una descripción cortísima. La de al lado, una estocada muy vista, te cuenta que la vida aquí es sencilla. Esperas, te eligen, haces lo tuyo una vez y te vas a descansar con las demás. «A ti no te sueltan nunca», añade, con un poco de envidia.

«Es porque sales al principio y siempre arreglas algo.»

- Leer tu descripción: **+8 de vida máxima, +2 de suerte**. Son nueve palabras. Hace tiempo que sospechabas las seis primeras. Las tres últimas te las guardas.
- Que te jueguen [15 vida]: **eliges 1 de 3 cartas de 5★ o más, +1 de Fuerza para siempre**. Sientes los dedos, el vuelo, el golpe. Todo lo que eres, de una vez, y luego el silencio del descarte. Vuelves barajada/o y con la certeza física de cómo se siente cada una de las tuyas.
- Tachar tu coste [11 vida]: **una carta que eliges se vuelve dorada**. Con la uña. Cuesta. La estocada de al lado mira hacia otro lado, silbando. Donde estaba el número ahora hay un brillo.
- Ponerte boca abajo: **nada**. «Ah, ¿eso se puede?», dicen las otras cuatro.

### 338. El piso donde no pasa nada (`quiet_floor`)

Etapa 1: En este piso no pasa nada. Hay una mesa, una silla, un vaso de agua. Buscas la trampa. Miras debajo de la mesa. Golpeas las paredes con los nudillos y las paredes contestan que son paredes. Pasa una hora. El agua es agua. Empiezas a ponerte nerviosísima/o y entonces, en algún momento que no sabrías señalar, dejas de hacerlo.

- Beberte el agua: **+45 de vida**. Agua. Fresca. Ya está. Te sientas un rato con el vaso vacío entre las manos. Qué poco hacía falta.
- Ordenar tu mazo sobre la mesa: **pierdes una carta que eliges**. Las pones todas en fila, a la luz. Hay una que miras, y vuelves a mirar, y comprendes que llevas muchos pisos cargando con ella por costumbre.
- Lavarte la cara [5 oro]: **+3 de suerte**. Dejas una moneda en el sitio del vaso, porque algo hay que dejar. En el fondo del agua, tu cara te mira tranquila, y da gusto verla.
- Irte antes de que pase algo: **nada**. No pasa nada. Es lo que ha pasado.

### 339. La lluvia de espadas (`rain_of_swords`)

Etapa 1: El parte del tiempo anuncia espadas, con claros por la tarde. En el soportal, un caballero espera con un paraguas de hierro a que escampe. Caen de punta, desde un sitio altísimo, y se quedan temblando en el barro. Cada una es de alguien, explica. Cuando un héroe suelta la suya para siempre, sube. Y claro, luego baja.

«Esa de ahí era de un amigo. Mire qué bien cae. Siempre cayó bien.»

- Salir a recoger la de su amigo [15 vida]: **+4 de vida máxima, +1 de Fuerza para siempre**. Quince pasos de ida, quince de vuelta, y el cielo entero afilado. El caballero la toma con las dos manos. A ti te deja, a cambio, el paraguas de su silencio, y otra cosa que era de los dos.
- Vender las que queden de pie: **+250 de oro**. Con claros por la tarde sales con un carro. No son tuyas. No son de nadie. Pero procuras no leer lo que llevan grabado.
- Aprender cómo caen [11 vida]: **eliges 1 de 3 cartas de 5★ o más**. Sentada en el soportal, horas, hasta que ves por qué unas se clavan y otras no. Entonces sales, sin paraguas, y ninguna te toca.
- Esperar a los claros: **nada**. Escampa a las cinco. Huele a hierro mojado. Es bonito.

### 340. El sueño que comparte todo el piso (`shared_dream`)

Etapa 1: Los hongos duermen todos a la vez y sueñan todos lo mismo, porque por debajo son uno. Hay un hueco en el musgo, con forma de persona, todavía tibio. Si te tumbas, entras. El sueño de hoy, te cuenta el que hace de portero sin despertarse, va de una casa enorme donde nadie cierra con llave. Hay sitio. Siempre hay sitio, se va añadiendo.

«pasa pasa quítate los zapatos no quítatelos da igual»

- Tumbarte: **+38 de vida, +3 de vida máxima**. Eres ochocientos. Tienes ochocientos pares de no-manos y ningún secreto. Cuando despiertas y vuelves a ser una/o sola/o, los dedos te parecen poquísimos.
- Añadirle una habitación: **+5 de suerte**. Sueñas la tuya, la de cuando eras pequeña. A la mañana siguiente todos los hongos del piso dicen saber dónde está la galleta escondida.
- Arrancar el que hace de portero [12 vida]: **+230 de oro**. Vale su peso. El grito es silencioso y te llega por las plantas de los pies, y todavía, algunas noches, por las plantas de los pies, te vuelve a llegar.
- Descalzarte y pasar de puntillas: **nada**. Ochocientas sonrisas, sin despertarse, te siguen.

### 341. El recreo de los dragones (`dragon_kindergarten`)

Etapa 1: Es la hora del recreo. Diecisiete dragones de tamaño perro ruedan por el patio incendiándose unos a otros. La maestra, una dragona de hielo con gafas, los apaga por turnos sin alzar la voz. Hay uno solo en la valla. Le sale escarcha en vez de fuego, y los demás se ríen. La maestra te mira, mira al pequeño, y dice en tono casual que ella no puede intervenir. Es la norma.

«Pero si pasara alguien. Alguien grande. Con espada.»

- Pedirle que te enfríe la espada: **+2 de suerte, mejoras una carta que eliges**. «¿Yo?» Tú, sí. Sopla con los ojos cerrados. La hoja se cubre de flores blancas. Diecisiete dragones, con la boca abierta, hacen cola para pedirle que le haga lo mismo a su merienda.
- Jugar a pillar [14 vida]: **+2 de Destreza para siempre**. Te pillan todos. Sin cejas, sin mangas y con agujetas en la risa, aprendes a girar en el aire, que hasta hoy creías imposible.
- Guardar las escamas que se les caen: **+240 de oro**. Mudan muchísimo a esta edad. La maestra finge que limpia las gafas.
- Sentarte con él en la valla: **nada**. No dicen nada. Les cae una nevada pequeñita.

### 342. El jefe que ganó (`ghost_of_floor_boss`)

Etapa 1: Este es el que te mató. En otra bajada, en una que no salió. Lleva desde entonces sentado en su trono sin entender por qué no se siente mejor. Cuando apareces en la puerta, viva/o, con el pelo distinto, se pone en pie tan deprisa que se le cae la corona. No va a por el arma. Va a por una silla. Tiene, por lo que se ve, preparado un discurso.

«Te gané. ¿Y luego qué? A ver. Dímelo tú. ¿Luego qué?»

- Sentarte a escucharlo: **+10 de vida máxima, +2 de suerte**. Nadie le dijo que después habría que seguir desayunando. Al terminar te pregunta si volverías a perder. Le dices que probablemente. Se ríe. Llora. No sabe hacer las dos cosas a la vez, y las hace.
- Pedirle que te enseñe cómo lo hizo [20 vida]: **eliges 1 de 3 cartas de 5★ o más, +1 de Fuerza para siempre**. Despacio, golpe a golpe, sin llegar al último. «Aquí bajaste la guardia», dice, y aparta el filo con un cuidado inmenso. No la bajarás más.
- Recoger la corona del suelo: **+420 de oro**. No te detiene. «Pesa», avisa. «No es metáfora. Pesa de verdad.»
- Cerrar la puerta: **nada**. Oyes, al otro lado, que vuelve a colocar la silla en su sitio. Por si acaso.

### 343. Milagros de segunda mano (`second_hand_miracles`)

Etapa 1: «Funcionan casi siempre.» El sacerdote ambulante vende milagros usados, con garantía de una semana: una curación con una leve cojera, un pan multiplicado por uno coma cinco, un agua convertida en vino barato. Los compra a los santos cuando se jubilan. Hay uno sin etiqueta, en una caja de zapatos. No se acuerda de qué hace. Se lo dieron aún tibio.

«Si se le para, dele un golpecito. Si no se para… avíseme.»

- Comprar la caja de zapatos [110 oro]: **una reliquia al azar de 3★ o más**. La abres con el brazo muy estirado. Resulta que hacía aparecer lo que más falta hace en ese momento, y que en ese momento era esto.
- Comprar la curación [45 oro]: **+60 de vida**. Y sí, cojeas. Pero cojeas con muchísima salud, y a los dos pisos se te pasa.
- El vino barato [15 oro]: **+2 de suerte, +1 de Fuerza para siempre**. El primer trago es un error y el segundo es una idea. Con el tercero convences a una columna de que se aparte.
- Regatear con un santo jubilado: **nada**. Está dormido detrás del puesto. Levita un poco.

### 344. Lo que vio la linterna (`what_the_lamp_saw`)

Etapa 1: Encuentras una linterna encendida en el suelo. No hay nadie. La llama está agitada, y si te arrimas proyecta en la pared lo último que alumbró: unas botas que corren, una mano que la suelta, un techo. Luego nada, horas de nada. Y luego, y esto la linterna lo repite muchas veces, como quien no se lo cree, la misma mano, volviendo a por ella. Falta un trozo de la historia. Llegas tú.

- Alumbrar a tu alrededor: **+160 de oro, +2 de suerte**. A veinte pasos hay unas botas puestas. Su dueño duerme como un tronco, con el tesoro por almohada. Se despierta, te ve con su linterna en la mano, y te da la mitad sin que digas una palabra.
- Contarle tú lo que has visto: **+24 de vida, +3 de suerte**. La acercas a tus ojos. La llama se va quedando quieta, quieta. Al día siguiente, en la pared, también sales tú.
- Dejarla encendida: **nada**. Alguien vuelve. Lo dijo ella.

### 345. El examen que ibas a suspender (`cloud_of_unknowing`)

Etapa 1: Es el sueño de siempre: hay un examen, no has estudiado, no encuentras el aula. Solo que hoy la encuentras. El pupitre tiene tu nombre. Hay una sola pregunta y todo el tiempo del mundo. El vigilante, un novicio con cara de no haber dormido, te desea suerte moviendo los labios. Le das la vuelta a la hoja. «¿Por qué sigues?»

- Contestar en serio: **+6 de vida máxima, +2 de suerte**. Pides otra hoja. Pides otra. El novicio, que tiene prohibido leer por encima del hombro, lee por encima del hombro, y en la cuarta deja de disimular.
- Copiar del de al lado [9 vida]: **eliges 1 de 3 cartas de 4★ o más**. En el pupitre de al lado hay un guerrero enorme, mordiendo el lápiz. Ha dibujado una llave de lucha. Contra todo pronóstico, es una respuesta excelente.
- Entregarlo en blanco: **+28 de vida**. «¿Seguro?» Seguro. El novicio lo mira por delante y por detrás. Te pone un diez. Sales a la calle y hace sol, como hacía siempre después.
- Buscar otra aula: **nada**. Todas son la del sueño. En ninguna llevas pantalones.

### 346. El brindis de los que bajan (`twenty_floors_toast`)

Etapa 1: Hay una taberna, y la taberna está abierta, y en la barra hay veinte copas servidas. Una por piso. El gigante de las dos cabezas te las va señalando: la primera sabe a miedo; la quinta, a haberse perdido; la número doce es agua, porque hay pisos de los que solo se sale bebiendo agua. La última está vacía. Esa, dice una cabeza, la pones tú. «¡Que la ponga ella/él!», grita la otra, llorando a mares.

«Veinte.» «¡VEINTE!»

- Beberlas todas: **+60 de vida, +15 de vida máxima**. Una por una, sin prisa, con los nombres. Al final de la barra no estás borracha/o: estás entera/o. Hacía muchos pisos que no estaban toda/os en el mismo sitio.
- Llenar la última [20 vida]: **+5 de suerte, +3 de Fuerza para siempre**. Lo que cae en la copa no es vino. Las dos cabezas, por primera vez en su vida, se callan a la vez. Luego la levantan.
- Invitar a la casa [150 oro]: **una reliquia al azar de 5★ o más**. Salen de debajo de las mesas, de detrás de las cortinas, del techo. Todos los que te han ido viendo pasar. Traían, entre todos, un regalo. Llevaban veinte pisos haciendo colecta.
- Dejar la ronda pagada: **nada**. Para quien llegue después. Sabrá a quién darle las gracias; y si no lo sabe, mejor.

### 347. La que pidió el deseo (`author_of_the_wish`)

Etapa 1: Hay una mesa, una vela y una carta a medio escribir. La letra es de niña. «Querida quien sea: mi deseo es que haya un sitio que no se acabe nunca, y que haya sustos pero no de los malos, y que alguien baje a verlo.» Hay un borrón. «Si puede ser, que no baje sin nadie.» La silla está tibia. Al lado del tintero han dejado un segundo vaso de leche, y nadie lo ha tocado. Es para ti. Siempre ha sido para ti.

- Beberte la leche y contestar: **+99 de vida, +12 de vida máxima**. «Querida: es enorme. Hay sustos. Ninguno de los malos era malo del todo.» Mojas la pluma. «No he bajado sin nadie.»
- Añadir un deseo: **+2 de Fuerza para siempre, mejoras todo el mazo**. Escribes debajo, con letra pequeña, una sola línea. La vela da un respingo. En algún sitio alguien, dormida, sonríe y se da la vuelta. Todo lo que llevas encima brilla un segundo como recién estrenado.
- Guardarte la carta: **+9 de suerte, una carta que eliges se vuelve dorada**. La doblas por donde ya estaba doblada. No tendrías que llevártela, pero alguien tiene que saber de memoria por qué existe esto.
- Soplar la vela: **nada**. No. Mejor que se quede encendida.

### 348. La puerta número mil (`thousandth_door`)

Etapa 1: Es la puerta número mil. Lo sabes porque lleva un lazo. La puerta, nerviosa, carraspea con las bisagras. Han preparado algo entre todas, dice. Has cruzado novecientas noventa y nueve, y de esas has cerrado con cuidado seiscientas doce, has dado portazo a treinta y una y a las demás las dejaste abiertas, que es como más les gusta. Se han acordado de cada una. Detrás se oyen cuchicheos y alguien que pide silencio.

«No es una trampa. Bueno. Un poquito, por la tradición.»

- Entrar: **+40 de vida, una reliquia al azar de 4★ o más**. «¡SORPRESA!» Novecientas noventa y nueve puertas en una sala. Se abren todas a la vez, y la corriente te despeina, te levanta y te deja en brazos una cosa envuelta con el lazo.
- Pedir perdón por los portazos: **+10 de vida máxima, +4 de suerte**. Treinta y una puertas dicen que no fue nada. Una dice que sí que fue, y que gracias. Le pasas la mano por la madera, por donde se astilló.
- Hacer la trampa de rodillas [16 vida]: **+200 de oro, +3 de Destreza para siempre**. Un pincho, por la tradición. Lo esquivas a medias, por la tradición. Aplauden con los pomos.
- Llamar antes: **nada**. Toc, toc. Se oye un suspiro de novecientas noventa y nueve cerraduras. Es la primera vez que alguien llama.

### 349. El piso que te estaba esperando (`floor_that_waited`)

Etapa 1: Este piso lo construyeron antes que ningún otro y nunca llegó nadie. Lleva encendidas las luces desde el principio. Ha practicado: tiene un susto preparado, un tesoro modesto, un pasillo con buenas vistas. Al oírte en la puerta se le caen dos cuadros de los nervios. Un tótem que hace de mayordomo se inclina y te dice, muy bajito, que por favor te asustes aunque no sea para tanto.

«Lo ha ensayado solo. No sabe si se hace así.»

- Asustarte de corazón: **+30 de vida, +8 de vida máxima**. Sale una sábana de detrás de una cortina. Gritas. Gritas con el alma, te llevas las manos a la cara, te apoyas en la pared, y la pared, debajo de tu mano, tiembla de felicidad.
- Buscar el tesoro modesto: **+120 de oro, una reliquia al azar de 3★ o más**. Está en el cofre, en mitad de la sala, con un lazo. Es lo mejor que tenía. Lo ha envuelto muchas veces.
- Enseñarle a dar miedo [15 vida]: **+2 de Fuerza para siempre**. «Más despacio. Ahora, silencio. Ahora.» Aprende rápido. Demasiado rápido. La última prueba la pasas corriendo, y con una fuerza en las piernas que no conocías.
- Decir que vendrás más tarde: **nada**. Todas las luces bajan un poco. «Claro», dice el mayordomo. «Sin prisa.»

### 350. La que teje el piso siguiente (`wolf_at_the_loom`)

Etapa 1: Llegas demasiado pronto. El piso que viene está a medio tejer: hay una escalera sin peldaños, una lámpara sin luz y un monstruo sin cara que espera sentado, con las manos en las rodillas. La tejedora se lleva el susto de su vida. Nadie había bajado tan deprisa. Se tapa la labor con el cuerpo, como quien cubre un regalo, y con dos patas libres te hace gestos de que cierres los ojos.

«¡No está! ¡No está! ¡Diez minutos! ¿Tú qué prefieres, fosos?»

- Cerrar los ojos: **+35 de vida, +5 de suerte**. Oyes la lanzadera, un estornudo, un «ay». Cuando te da permiso hay un piso entero, y al fondo, donde podría haber un foso, ha puesto un banco.
- Elegirle la cara al monstruo: **+9 de vida máxima, +2 de suerte**. Le pones una nariz grande y ojos de buena persona. Se mira las manos. Se toca. Cuando se encuentren, más abajo, tardará muchísimo en levantar el garrote.
- Tejer un trozo [17 vida]: **copias una carta que eliges, +1 de Fuerza para siempre, +1 de Destreza para siempre**. Hilo de noche, hilo de piedra. Tejes lo que sabes, y sale dos veces: una en la pared y otra, con la misma puntada, en tu mazo.
- Decirle que fosos no: **nada**. «Fosos no», apunta. «¿Pinchos?»

