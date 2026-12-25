# Personajes y animaciones con PixelLab (método vigente)

> **Regla del usuario (30-11-2026):** los héroes se rehicieron con PixelLab (La Guerrera, La Pícara y El Mago) y las
> siguientes sesiones deben usar **este mismo método** para personajes y sus animaciones. Sustituye, para el trabajo
> nuevo, al método de dibujar por código en una página HTML (`docs/art-style.md` §3.1, `Tools/VfxLab/*_hero.html`),
> que sigue siendo la fuente de las hojas originales que ya están en el repositorio.

Herramienta: `Tools/PixelLab/pixellab_hero.py`. Cada héroe tiene su configuración en `Tools/PixelLab/heroes/<id>.json`
con el objeto de PixelLab, las tomas generadas (id y número de frames), los prompts exactos que funcionaron y qué
frames de qué toma van en cada fila de la hoja. Con eso cualquier sesión puede volver a descargar y montar las hojas
idénticas (`build --check` lo comprueba).

## 0. Lo que hace falta

- **MCP de PixelLab** en `~/.kiro/settings/mcp.json`:
  `"pixellab": { "url": "https://api.pixellab.ai/mcp", "headers": { "Authorization": "Bearer ${PIXELLAB_API_TOKEN}" } }`.
  El token está en la variable de entorno de usuario `PIXELLAB_API_TOKEN`; nunca lo escribas en archivos ni lo
  imprimas. Si Kiro no ve la variable, hay que reiniciarlo.
- **Suscripción nivel 2 o superior** (desde el 30-11-2026: 5000 generaciones al mes y 10 trabajos a la vez). En el plan
  de prueba solo corre un trabajo a la vez y no hay audio.
- Python con `numpy`, `Pillow` y `scipy`, y `curl`.
- Antes de gastar, `get_balance`. Un héroe completo con un par de repeticiones cuesta unas 35-45 generaciones.

Carpetas de `Tools/PixelLab/`:

| Ruta | Qué es |
|---|---|
| `pixellab_hero.py` | `place`, `resize`, `fetch`, `build [--check]` (ver §4) |
| `heroes/<id>.json` | Configuración del héroe: objeto, tomas, prompts y frames de cada fila |
| `originals/<id>.json` | Metadatos del héroe original (filas, tiempos, eventos). **No se editan**: de aquí salen el número de frames y la duración |
| `bases/<id>_96.png` | Pose base que se importó a PixelLab (celda de 96 px) |
| `frames/<id>/<toma>/NN.png` | Frames descargados de cada toma |
| `previews/<id>_sheet.png` | La hoja montada como se ve en el juego (sprite + halo sobre el azul de la mazmorra) |
| `preview.html?hero=<id>` | Cada animación original y la nueva, lado a lado, a 12 fps |
| `pixellab_sfx.py`, `sfx/effects.json` | Efectos de sonido (ver §8) |
| `sfx/preview.html` | Escenas y efectos para escuchar, antes y ahora |

## 1. Diseño: la pose base

1. **Candidatos.** El primero se hizo con `create_image_pixflux` (72×72, `view: side`, `direction: east`, contorno de un
   color, sombreado y detalle medios, `color_image` con la paleta de los héroes). Los siguientes, con
   `create_image_pro_from_style` usando como imagen de estilo las bases de los héroes ya hechos (96×96 → 4 candidatos por
   10 generaciones), para que todos parezcan del mismo juego. Haz dos llamadas con prompts distintos y elige entre 8.
2. **Requisitos del prompt** (todos vienen de quejas del usuario):
   - Cuerpo entero, mirando a la derecha, vista lateral de tres cuartos, como los otros héroes.
   - **La cara se ve** («no se le ve la cara, está raro»).
   - **Brazos pegados al cuerpo, nada que sobresalga** («no se ve bien con el brazo sobresalido»).
   - «Same size, proportions and pixel art style as the heroes in the style images».
   - **No añadir por código bordes de luz cian** (rim light): el usuario lo vio como «una luz rara azul del lado derecho».
3. **Colocar en la celda:** `python Tools/PixelLab/pixellab_hero.py place <id> <candidato.png>` deja la figura con las
   plantas en la fila 93 y los pies centrados donde los tenía el héroe original → `bases/<id>_96.png`.
4. **Mismo tamaño que el original** («el tamaño ya no es el mismo»): compara alto y píxeles de figura con
   `Assets/Resources/Game/Heroes/<id>_96.png`. Si la masa difiere más de ~10 %, redibújala a escala con
   `python Tools/PixelLab/pixellab_hero.py resize <id> <base.png> "<descripción>"` (usa `POST /v2/resize` de PixelLab,
   1 generación; ajusta la masa a la del original). Nunca escales pixel art con vecino más cercano por un factor no
   entero. Revisa los tres héroes juntos a la misma escala antes de animar.

Tamaños actuales (alto / píxeles de figura): Pícara 66 / 1616 (original 66 / 1645), Guerrera 72 / 1532 (68 / 1612),
Mago 74 / 2173 (85 / 1993; el sombrero del original era más alto).

## 2. Animaciones

1. `import_object` con la base (gratis; sube el PNG con `get_upload_url` + `curl -F file=@...`) → `object_id`.
2. Una llamada a `animate_object` por fila, todas en paralelo (`wait_for_jobs` para esperar). `keep_first_frame: true`,
   así el frame 0 de cada toma es la pose base y se guardan `frame_count + 1` frames.

| Fila | Modo | `frame_count` | Notas |
|---|---|---|---|
| idle | `pixminimax` | 24 | `end_frame_base64` = la base, o sin él si la toma se desliza (pasó con el Mago) |
| attack | `v3` | 10 | `end_frame_base64` = la base para que vuelva a la postura |
| guard | `v3` | 8 | |
| hurt | `v3` | 6 | el destello blanco lo pone el montaje, no PixelLab |
| cast | `v3` | 12 | |
| death | `v3` | 16 | |

`end_frame_base64` no admite URL: pega el PNG en base64 (unos 4-6 KB para 96 px). El último frame guardado de una toma
con frame final a veces llega estropeado; da igual, el montaje lo sustituye por la base.

**Reglas para escribir los prompts** (los exactos de cada héroe están en su `heroes/<id>.json`):

- Empieza con «Facing right» / «Side view, facing right» y termina con «Feet stay on the same ground line, no camera
  movement».
- **Di siempre que el cuerpo no cambia de color**: «her armor/robe keeps exactly the same colors in every frame, never
  white, pale, blue-lit or glowing; the light stays in the air / on the weapon». Sin esto `v3` ilumina el cuerpo de
  blanco o azul en los golpes y las habilidades.
- «There is only one sword/staff»: si no, a veces duplica el arma.
- En daño y muerte, «no glow, no flash».
- En el ataque describe el efecto en el aire (arco, proyectil) y la vuelta a la postura inicial.
- **Reposo** («se ve como a cámara lenta y casi sin movimiento»): 24 frames distintos a la velocidad del juego (12 fps),
  nunca pocas poses repetidas. Pide respiración visible («chest and shoulders rise and fall about two pixels»), cabeza y
  tela moviéndose, «normal speed», «feet locked on the ground at the same spot, no zoom, no crouching, no sliding» y
  «one breathing cycle that ends exactly in the starting pose». No apliques filtros que devuelvan píxeles al color de la
  base: anulan el movimiento del torso.

Costes con 96 px: `v3` de 10 frames = 2 generaciones, de 16 = 3; `pixminimax` de 24, unas 3-4; `import_object` gratis;
`create_image_pro_from_style` 10 por llamada; `resize` 1.

## 3. Revisar cada toma (obligatorio antes de montar)

Descarga con `fetch` y mira los frames a ×2 junto a la fila original. Defectos que han salido y qué hacer:

| Defecto | Qué hacer |
|---|---|
| El cuerpo se pone blanco, azul o rosa en algún frame | Repetir con la frase de colores más fuerte, o saltar ese frame |
| Se gira de frente a la cámara | Repetir con «She stays in profile, never facing the viewer» |
| Arma duplicada o que desaparece | Repetir con «only one …», o elegir otros frames |
| No vuelve a la postura | `end_frame_base64` = base; o montar ida y vuelta solo si el movimiento es pequeño |
| Reposo que se desliza o se hunde | Medir el rectángulo de la figura en los 24 frames (los pies no deben moverse más de 1 px) y repetir |
| PixMiniMax tiñe de rosa un brillo cian (espada, cristal) | `fix_pink` en la fila idle de la configuración: devuelve el rosa a cian dentro de un recuadro |
| Manchas sueltas, copias fantasma | El montaje quita las manchas oscuras sueltas; las copias fantasma exigen repetir |

Repetir una toma cuesta 1-3 generaciones: es mejor que arreglar a mano. Guarda en la configuración la toma elegida
(`animations`), su prompt (`prompts`) y por qué (`note`).

## 4. Montar e instalar la hoja

En `heroes/<id>.json`, `sheet` dice para cada fila de qué toma salen los frames (`from`) y cuáles (`frames`):

- idle: 24 frames (el 0 es la base).
- attack 9, guard 8, hurt 6 y cast 11 frames de la toma: el montaje añade la base al final (10, 9, 7 y 12).
- death: 17 frames, el último repetido para que quede quieto.
- El golpe del ataque debe caer en el índice 4 (`strike_frame`) y el estallido de la habilidad en el 6 (`cast_frame`).

```bash
python Tools/PixelLab/pixellab_hero.py fetch <id>          # descarga las tomas que falten
python Tools/PixelLab/pixellab_hero.py build <id>          # monta e instala
python Tools/PixelLab/pixellab_hero.py build <id> --check  # comprueba que lo instalado coincide (exit 1 si no)
```

`build` escribe `Assets/Resources/Game/Heroes/<id>_new_96.png`, `<id>_new_192.png` (×2 vecino más cercano) y
`<id>_new_halo_96.png`, y reescribe `<id>.json` a partir de `originals/<id>.json`:

- **Filas y tiempos** idénticos al original: 24/10/9/7/12/17 frames a 83/84 ms.
- **Acciones**: ataque, guardia, daño y habilidad terminan en la base píxel a píxel.
- **Destello**: daño y muerte empiezan con el destello blanco que usan todos los héroes.
- **Limpieza**: quita las piezas sueltas oscuras (en reposo, daño y muerte, todo lo que no esté pegado a la figura).
- **Halo**: la luz difuminada de los píxeles cian, blancos, cálidos y violetas, sin contar los destellos.
- **Sombra**: contacto con el suelo por frame (`ground`), medido igual que `Tools/VfxLab/export_hero_art.py`.
- **Eventos**: `strike_point` en el borde derecho del golpe y `cast_point` en el centro del destello de la habilidad, medido a
  ojo en su frame y escrito en la configuración (`sheet.cast.point`): el píxel más alto puede ser una mota suelta.

Luego mira `previews/<id>_sheet.png` y `preview.html?hero=<id>`, y prueba en Unity (los PNG nuevos se importan solos
con `Assets/Editor/PixelArtImporter.cs`).

**Volver al original:** `git checkout Assets/Resources/Game/Heroes/<id>.json`. Las hojas originales nunca se tocan.
Los tests del arte de los héroes (`WarriorHeroArtTests` y similares, `GroundShadowTests`) comprueban las hojas nuevas desde el
23-12-2026, y `HeroSheetPixelsTests` compara la sombra y los puntos de los destellos con los píxeles dibujados: si una hoja se
rehace y falla, hay que volver a medir sus puntos. Solo se corren cuando el usuario lo pide.

## 5. Enemigos (30-11-2026)

Los 66 enemigos (normales, esbirros, élites y jefes) se rehicieron con PixelLab a petición del usuario («actualiza a los
enemigos todos sus sprites con pixel lab ai»). Herramienta: `Tools/PixelLab/pixellab_enemy.py`; configuración por
enemigo en `Tools/PixelLab/enemies/<id>.json` (diseño, objeto, tomas con su prompt exacto, qué toma va en cada fila y por
qué se repitió alguna, en `note`).

| Ruta | Qué es |
|---|---|
| `enemy_originals/<id>_sheet.json` | Copia del json original (filas, frames, tiempos, eventos, `moves`). **No se edita** |
| `enemy_designs/<id>.png` | Lo que devolvió PixelLab al redibujar la pose base (lienzo cuadrado) |
| `enemy_bases/<id>.png` | La pose base redibujada, en la celda original y en el mismo sitio |
| `enemy_frames/<id>/<toma>/NN.png` | Frames descargados de cada toma |
| `previews/enemies/<id>_sheet.png` | La hoja montada sobre el azul de la mazmorra con su halo |

**Diseño: mismo enemigo, redibujado.** No se inventaron diseños nuevos: el frame 0 del reposo de la hoja original se
redibuja con `POST /v2/edit-images-v2` (`edit_with_text`, 10 generaciones, una imagen por llamada) pidiendo la misma
pose, silueta, tamaño, colores y orientación (mira a la izquierda, hacia los héroes). La caja de la figura no cambia, así
que el ancla, la sombra, los puntos de partículas de `EnemyFxStyle` y los eventos siguen valiendo. Con varias imágenes
en una llamada el resultado sale peor (más plano); con un lienzo cuadrado mucho más ancho que la figura a veces dibuja
una segunda copia en el hueco: `place_design` se queda solo con lo que toca la figura original.

**Animaciones.** `import_object` con la base y una toma por fila, en el lienzo de la celda original (hasta 240×128):
reposo con `pixminimax` de 24 frames y frame final = base; acciones `v3` con frame final = base; daño `v3` de 6;
muerte `v3` de 16; filas terminales (`explode` de la Seta, `split` del Cieno Mayor) sin frame final; aparición (`spawn`)
= una toma de «se hunde en el suelo» montada al revés. Las descripciones salen de las de las páginas HTML de cada
enemigo, en inglés, con las reglas de §2 y además:

- «No effects are drawn in the empty air around it…»: el juego ya pone sus partículas; sin esto `v3` dibuja orbes,
  medialunas y nubes enormes. Lo que queda suelto lejos de la figura lo borra el montaje.
- Daño: «it recoils… Only the creature moves and nothing else is drawn: no slash, spark, star…». Con «takes a hit»
  dibuja una estrella o un tajo blanco encima.
- Muerte: «It collapses during the first half of the animation and then lies still» (si no, a veces no cae hasta el
  último frame).
- Reposo: nada de «glow» en el prompt (con él el cuerpo se pone blanco cada pocos frames).

**Montaje** (`build`): filas y tiempos del original; las acciones terminan en la base; daño y muerte empiezan con el
destello blanco; la muerte y las filas terminales se disuelven con un tramado ordenado y acaban en un frame vacío, como
los originales; un golpe único se recoloca para que el frame que más se acerca al héroe caiga en el índice del evento;
los frames en que PixelLab ilumina todo el cuerpo se cambian por el más cercano que no lo está; en daño y muerte se
borra lo blanco que queda fuera de la silueta. `review <id>` monta una hoja de contacto en `Tools/PixelLab/review/` (no
se sube) y avisa de brillo raro, efectos blancos grandes y muertes que no caen.

```bash
python Tools/PixelLab/pixellab_enemy.py design  <ids>          # redibuja la pose base (10 generaciones cada una)
python Tools/PixelLab/pixellab_enemy.py animate <ids>          # importa y lanza las tomas que no tienen id
python Tools/PixelLab/pixellab_enemy.py fetch   <ids>          # descarga lo que falte
python Tools/PixelLab/pixellab_enemy.py review  <ids>          # hoja de contacto y avisos
python Tools/PixelLab/pixellab_enemy.py build   all            # instala Enemies/<id>_new_sheet|_new_halo y el json
python Tools/PixelLab/pixellab_enemy.py build   all --check    # lo instalado coincide con la configuración
```

`build` escribe `Assets/Resources/Game/Enemies/<id>_new_sheet.png` y `<id>_new_halo.png` y reescribe `<id>_sheet.json`
desde la copia original (`sheet`, `halo.sheet`, `top_native`, `idle_bbox_native`, `generator` y `original`). Volver al
original: `git checkout Assets/Resources/Game/Enemies/<id>_sheet.json` (las hojas originales no se tocan). `HtmlEnemyArtTests` y
`WraithArtTests` comprueban las hojas nuevas desde el 23-12-2026; solo se corren cuando el usuario lo pide.
**Ojo:** `Tools/VfxLab/export_enemy_art.py` (también con `--styles`) reescribe los json y deja puestas las hojas originales; para
sacar solo los puntos, usar `--out` con otra carpeta.

Si el redibujo deja la figura más alta o más baja que la original, `shift: [dx, dy]` en la configuración mueve la base y
todos los frames al montar (la Larva subió 15 px en el redibujo; varios grandes bajaban 2-3 px por debajo de la línea de
la sombra).

Coste real (30-11-2026): 2332 generaciones para los 66, con unas 20 tomas repetidas.

### Enemigos nacidos en PixelLab (23-12-2026, los 15 del piso 4)

No tienen hoja anterior: la configuración lleva `"new": true`, el json de `enemy_originals/<id>_sheet.json` se escribe a mano (celda, filas,
tiempos, eventos y `moves`) y `build` instala `<id>_sheet.png` y `<id>_halo.png`, sin `_new`.

- **Diseño:** `create_image_pro_from_style` con 4 imágenes de estilo de `enemy_bases/` (enemigos ya aprobados) a 128×128. Da 4 candidatos;
  se elige uno (`design.candidate`). Muchos miran a la derecha: se voltean (`design.mirrored`).
- **Animación:** `animate_image_pixminimax` (12-24 frames, primer y último frame = base, vista lateral, dirección oeste) mueve mucho mejor
  que `animate_image` v3 y cuesta 1-2 generaciones por toma. Con v3 varios ataques salían quietos o con el cuerpo deformado.
- **Prompt:** aquí el fuego y la luz se piden dentro de la animación («throws volleys of burning feathers»), y `keep_effects` los conserva.
  Lo que llega al borde izquierdo de la celda se disuelve con `fade_edge`.
- **Daño:** «is hit» dibuja estrellas de impacto; se eligen a mano los frames sin ellas (`frames`).
- **Muerte de figuras que arden:** `keep_lit`, porque el filtro de frames iluminados las cambiaba por la figura de pie.
- Élites y jefes necesitan `"boss": true` en el json de la hoja para salir a su tamaño.
- Límite de PixelLab: 20 trabajos a la vez; lo que se pasa se rechaza y hay que volver a lanzarlo.

Coste real: unas 395 generaciones para los 15 (154 de diseños y 241 de animaciones y 46 sonidos).

## 6. Personajes de las salas (30-11-2026)

El Mercader (tienda), La Alquimista (fusiones) y El Brujo (mejoras) se rehicieron igual que los enemigos, a petición
del usuario («ahora con los npc de las tiendas»). Herramienta: `Tools/PixelLab/pixellab_npc.py` (usa las funciones de
`pixellab_enemy.py`); configuración en `Tools/PixelLab/npcs/<id>.json` (`meta` = el json del juego que sustituye, p. ej.
`Shop/merchant`); copias de los json originales en `npc_originals/`, bases en `npc_bases/`, frames en `npc_frames/`,
vistas previas en `previews/npcs/`.

- **Diseño**: el frame 0 del reposo original redibujado con `edit-images-v2` (misma pose, ropa, colores y caja; miran
  a la derecha). El prompt pide quitar el borde cian del lado derecho, como en los héroes («luz rara azul»).
- **Tomas**: reposo `pixminimax` de 24; las filas de 18 o más frames (`cast`, `coins`, `ponder`) con `pixminimax`; el
  resto `v3`; todas con frame final = base, porque en las salas cada clip empieza y acaba en el frame 0 del reposo.
  `talk` es un bucle: su último frame lleva de vuelta a la base. La moneda del Mercader (`coins`) es parte del dibujo:
  esa fila conserva lo que vuela suelto (`keep_effects`).
- **Montaje**: mismas filas y tiempos; las anclas de la sala (`mouth`, `lantern`, `flask`, `staff`, `hand`) y el suelo
  se quedan como en el original; `top` se vuelve a medir sobre todos los frames (el bocadillo nunca tapa el bastón o el
  matraz en alto); el evento `cast` conserva su frame (la toma se recoloca para que su pose más alta caiga ahí) y su
  punto pasa al brillo más cercano en ese frame.

```bash
python Tools/PixelLab/pixellab_npc.py design|animate|fetch|review <ids|all>
python Tools/PixelLab/pixellab_npc.py build all [--check]   # <carpeta>/<id>_new_96.png, <id>_new_halo_96.png y el json
```

Lo que salió mal y cómo se arregló: el primer saludo del Mercader levantaba el sombrero muy por encima de la cabeza (`top`
subía 18 px) y se repitió pidiendo que el sombrero no se separe de la cabeza; en la moneda, PixelLab dibujó una forma de
luz azul pálida sobre el farol en la mitad de los frames, y pedir «no light cone» la empeoró (dibujó conos): `fix_blue`,
en la fila, devuelve esa zona desde la base en los frames afectados. Coste: 70 generaciones los tres.

Volver al original: `git checkout` del json (`Assets/Resources/Game/Shop/merchant.json`, `Alchemist/alchemist.json`,
`Warlock/warlock.json`).

## 7. Música (30-11-2026)

El usuario pidió renovar la banda sonora, empezando por la música (antes sonaba siempre `last_wish_theme.wav`).
Primero se hizo una pista por etapa (mapa y combates de cada piso, élites, jefes, cada sala…); el usuario dijo que
cambiaba demasiado: quiere **una pista para el menú principal y otra para toda la partida, con una transición suave**.
Esas dos son las que suenan; las de la primera prueba quedan en la configuración como alternativas para escuchar.
Herramienta: `Tools/PixelLab/pixellab_music.py`; configuración en `Tools/PixelLab/music/tracks.json` (estilo de cada
pista, ids de PixelLab, qué tomas se hicieron bucle, qué bucle está instalado y `active`, las que suenan). Las tomas en
bruto (`music/takes/`, MP3) no se suben: `fetch` las vuelve a bajar.

| Pista | Cuándo suena |
|---|---|
| `menu` | Menú principal, elegir héroe y los ajustes abiertos desde el menú |
| `game` | Toda la partida: mapa, combates, salas, recompensas y fin de partida |

Al empezar una partida o volver al menú las dos pistas se cruzan durante 3 s con curvas de igual potencia (el volumen
no baja a la mitad del cruce). El menú sigue por donde se quedó al volver; la pista de la partida empieza desde el
principio en cada partida. El código: `Presentation/Core/Music.cs` (`MusicTracks.For`, qué pista toca según la pila de
pantallas), `SoundPlayer.SetMusic` y `UnityAudio.PlayMusic` (dos fuentes de audio en streaming). Si falta una pista
suena el tema original.

**Cómo se hace una pista**: `compose` (`POST /v2/music`, instrumental, 10 generaciones, dos tomas de unos 120 s) →
`loop` sobre una toma (`POST /v2/music/{id}/loop`, 4 generaciones, dos tomas con `loop_start_s`/`loop_end_s`) →
`build`: corta el cuerpo del bucle (sin la intro ni el final), funde 60 ms del final con lo que suena justo antes del
punto de vuelta (la decodificación del MP3 puede correr unas milésimas el punto), iguala el volumen al del tema original
(−18,2 LUFS, pico ≤ −1 dB) y escribe `Assets/Resources/Game/Audio/Music/<id>.ogg` (Vorbis; el importador lo deja en
streaming). `preview` escribe `Tools/PixelLab/music/preview.html` para escuchar en el navegador cada etapa: sus dos
tomas, sus dos bucles y lo que suena en el juego, en bucle continuo.

**Escoger por oído**: no se puede escuchar desde aquí. De la pista general se hicieron bucles de sus dos tomas y el
instalado se escogió midiendo (el de volumen más parejo), así que la decisión real es del usuario en `preview.html`:

```bash
# usar el otro bucle ya hecho de una pista
#   tracks.json: "use": 2   y luego
python Tools/PixelLab/pixellab_music.py build <id>
# hacer bucle de la otra toma (4 generaciones)
python Tools/PixelLab/pixellab_music.py loop <id> --take 2 --add && python Tools/PixelLab/pixellab_music.py build <id>
# poner una alternativa como pista general: tracks.json "active": ["menu", "<id>"] y en Music.cs su id

# rehacer la pista con otro estilo: cambiar "style" en tracks.json, borrar sus "takes" y "loops"
python Tools/PixelLab/pixellab_music.py compose <id> && python Tools/PixelLab/pixellab_music.py loop <id>
python Tools/PixelLab/pixellab_music.py build all [--check]   # solo las de "active"
```

Reglas de los estilos (de la guía de PixelLab): una o dos frases que den un papel a cada instrumento, el ánimo y el
tempo; nada de listas de etiquetas ni nombres de artistas; lo que no debe sonar va en `exclude` (por defecto voces,
fundido final, guitarra eléctrica, batería moderna y EDM). Todas comparten el principio de `style_base` (música de
fondo en bucle de un juego de cartas roguelike de fantasía oscura, instrumentos de muestras cálidos al estilo de 16
bits), para que suenen al mismo juego.

## 8. Efectos de sonido (30-11-2026)

El usuario pidió rehacer con PixelLab los efectos de sonido (ataques, cartas, tomar una carta nueva, gachapón, fusionar)
para que todo se sienta satisfactorio, intuitivo y «adictivo», investigando antes qué funciona. Están hechos los 42 efectos
de `SoundPlayer.Effects` (124 clips) con los mismos nombres, el mismo número de variantes y el mismo orden de las variantes
ordenadas, así que el código del juego no cambió. Costó unas 296 generaciones (1 por toma de hasta 1,6 s).

### Qué dice la investigación y cómo se aplicó

| Hallazgo | Fuente | En los efectos |
|---|---|---|
| Ni poco ni demasiado: sin efectos y con efectos extremos se juega menos y peor que con una dosis media o alta | [Kao 2020, *The Effects of Juiciness in an Action RPG*](https://www.researchgate.net/publication/339467686_The_Effects_of_Juiciness_in_an_Action_RPG) | Lo frecuente (pasar el ratón, jugar una carta, cada diente de la manivela) es corto y suave; lo grande se reserva para lo raro |
| Motiva que el éxito sea graduado y que acción y resultado se lean juntos | [Kao et al., CHI 2024](https://dl.acm.org/doi/10.1145/3613904.3642656) | Tres pesos de golpe según el daño; cada rareza suena más larga, más rica y más fuerte; lo que haces suena brillante y lo que recibes, sordo y oscuro |
| La anticipación y el clímax liberan dopamina en sitios distintos: la espera también es premio | [Salimpoor et al. 2011, *Nature Neuroscience*](https://www.nature.com/articles/nn.2726) | Subidas antes del premio (manivela que sube de tono, cápsulas cada vez más rápidas, balanceos que suben de nota, la luz que se aspira), un silencio corto y luego un final brillante |
| Alegría = más agudo, más rápido, más brillante; tristeza o amenaza = más grave y descendente | [Juslin y Laukka 2003](https://pubmed.ncbi.nlm.nih.gov/12956543) | Premios que suben; la maldición y «volver» bajan; el error es grave y apagado |
| Lo consonante agrada por su espectro armónico | [McDermott et al. 2010](https://pmc.ncbi.nlm.nih.gov/articles/PMC2885564/) | Premios con campanas, glockenspiel y caja de música, y llevados hasta 2 semitonos hacia la tonalidad de la música de la partida (Mi) para no chocar con ella |
| Los sonidos musicales y estructurados se reconocen mejor que tonos sueltos | [Brewster et al. 1993](https://eprints.gla.ac.uk/3257/1/CHI4493.pdf) | Los cuatro sonidos de interfaz (pasar, aceptar, volver, error) salen de una sola toma cada uno, con variantes a ±0,25-0,6 semitonos: siempre el mismo signo |
| Lo más desagradable está entre 2 y 5 kHz con aspereza | [Kumar et al. 2012](https://pubmed.ncbi.nlm.nih.gov/23055488) | Se mide esa banda al elegir; el nivel se iguala con ponderación K (la del oído), para que un brillo de monedas no suene más fuerte que un golpe sordo |
| Sonidos de premio en algo que no es premio engañan al jugador | [Dixon et al. 2014](https://pmc.ncbi.nlm.nih.gov/articles/PMC4225056/) | Honestos: la Común es un ding pequeño, rechazar suena suave pero no celebra, el tamaño del sonido sigue al del premio |
| La repetición cansa | [game audio, variación de tomas](https://www.gamedeveloper.com/audio/the-power-of-pitch-shifting) | Tomas distintas en rotación para lo físico (cartas, golpes, monedas, polvo) |
| Un desfase de unos 20 ms entre imagen y sonido ya se nota | [Frontiers in Psychology 2015](https://www.frontiersin.org/articles/10.3389/fpsyg.2015.00736) | Los impactos empiezan en su golpe principal (se corta lo que haya antes), porque la escena los lanza en el frame del contacto |

### Cómo se hace un efecto

Configuración: `Tools/PixelLab/sfx/effects.json`. Cada efecto tiene `use` (para qué es), `prompts` (texto y segundos; un
prompt reescrito ocupa el `slot` del anterior y este queda `retired`, con sus tomas aún elegibles), las `takes` de
PixelLab, `pick` (qué toma es cada variante) o `derive` + `pick_layers` (variantes mezcladas de capas con pasos de tono:
manivela, balanceo, botes y sonidos de interfaz), `level_k`, `trim_db`, `max_s`, `kind` (`impact` empieza en el golpe
principal), `decay`, `fit`, `hush`, `delay_s`, `tune`.

```bash
python Tools/PixelLab/pixellab_sfx.py make <ids>          # genera las tomas que falten (POST /v2/sound-effects)
python Tools/PixelLab/pixellab_sfx.py review <ids>        # Tools/PixelLab/review/sfx/<id>.png: espectrograma y medidas
python Tools/PixelLab/pixellab_sfx.py pick <ids> --force  # propuesta automática (luego se revisa a mano)
python Tools/PixelLab/pixellab_sfx.py build <ids>         # escribe los WAV; build all --check comprueba
python Tools/PixelLab/pixellab_sfx.py preview             # Tools/PixelLab/sfx/preview.html
```

`levels` ya se ejecutó: guarda en `level_k` el nivel (ponderación K, los 50 ms más fuertes) de cada clip que se sustituyó
(copia en `sfx/old/`, sin subir), así la mezcla con la música queda como estaba. Después hubo recortes de medio camino
(`trim_db`) donde el clip nuevo es mucho más denso o más ralo. Las reglas de `GachaSoundTests` (formato, extremos en
silencio, pico ≤ 0,43, sin DC, churn de 1,654 s, cada rareza más larga y más fuerte que la anterior, el KA-CHUNK por encima
del último diente) las comprueba `build`.

**Escoger por oído**: desde aquí no se puede escuchar. Las tomas se eligieron midiendo (transitorio, caída, densidad, bandas,
notas y dirección de la melodía) y mirando los espectrogramas; la decisión real es del usuario en `preview.html`: cambiar
el número de toma en `pick` (o `pick_layers`) y `build <efecto>`.

### Segunda ronda (30-11-2026): lo que dijo el usuario

Al escuchar la primera ronda: **no le gustaron** abrir sobre, mejorar cartas (Brujo), elegir cartas, el gachapón entero, la
quema de la purga y el «tap» al jugar y al arrastrar una carta. **Sí le gustó** recoger la reliquia (`gacha_keep` y
`gacha_stash`). Y pidió los sonidos que se habían propuesto: robar cartas y sonidos propios de cada héroe y de cada enemigo.

Lo que se dedujo comparando las medidas: los dos que le gustaron son **claros, musicales y con cuerpo en los medios**
(250 Hz-2 kHz: una subida de notas limpias, un acorde cálido); los que no, eran **ruidosos y densos** (rasgados, chispazos,
paredes de sonido) o **solo brillo por encima de 5 kHz** (el modelo hace casi todas las «chispas», monedas y campanillas
así, y suenan finas y chillonas). Por eso:

- Prompts nuevos para lo que no gustó: limpios, musicales, «warm, mid-range», «like a music box or a celesta», «not
  shrill». Los prompts rechazados quedan con `"old": true` (sus tomas ya no se eligen; `review` y `preview` no las
  enseñan); los de una ronda intermedia, solo `retired`.
- `"clean": true` en esos efectos: la elección premia tonalidad y medios y castiga ruido, densidad y lo que sea solo agudos.
- Efectos nuevos (en `SoundPlayer.Effects`): `card_lift` (coger una carta para arrastrarla; antes sonaba «aceptar»),
  `card_play` (jugarla: el soplido de la tercera ronda con el golpe mágico suave de la segunda debajo; antes, el toque de
  carta), `card_draw` (cada carta que llega a la mano, cinco pasos que suben un semitono), `card_burn` (la purga; antes, la
  muerte de enemigo; se corta si se salta la quema), `attack_warrior` / `attack_rogue` / `attack_mage` (los golpes de las
  cartas de cada héroe: espada larga, dagas, hechizos arcanos; tres pesos × dos tomas).
- Sonidos propios de los 66 enemigos: `Tools/PixelLab/sfx/enemies.json`, `Game/Audio/Enemies/<hoja>_<animación>_<n>.wav`
  (las 137 animaciones que golpean; dos variantes a 0,6 semitonos que se alternan) y `<hoja>_death_0.wav`. El combate toca
  el de la animación en cada frame de golpe, encima de la herida o el escudo de la heroína, y el de muerte cuando ese
  enemigo cae. Salían como paredes de sonido (79 de 203): llevan `decay` (golpes rápidos, muertes que se apagan).
- `make`, `pick`, `build`, `review` aceptan `game`, `enemies` o un prefijo (`Enemies/bat_*`).

Costó 878 generaciones (quedan 1075 hasta el 30-12).

### Tercera vuelta (30-11-2026): el estilo del gachapón hecho por código

El usuario: los sonidos de interacción (pasar el ratón, aceptar, volver, error) no le gustaba ninguno y apenas notaba el
cambio; **«antes el gachapón sonaba bonito, esa clase de sonido era la que quería»**, y los efectos que había nombrado
seguían feos. Ese gachapón era el sintetizado por código (`Tools/GenerateGachaAudio.py`: glockenspiel, celesta, campanas FM,
notas «abiertas» de Re, una sala suave). Así que esos efectos ya **no se hacen con PixelLab**:

| Efectos | Los hace |
|---|---|
| Todo el gachapón menos recoger la reliquia (restaurado, idéntico al de antes) | `Tools/GenerateGachaAudio.py` |
| `gacha_keep`, `gacha_stash` (recoger la reliquia, lo único de PixelLab que le gustó del gachapón) | PixelLab |
| `upgrade_cast`, `upgrade` (El Brujo, restaurados) | `Tools/GenerateFeedbackAudio.py` (solo esos dos) |
| `nav`, `confirm`, `cancel`, `error`, `card`, `card_lift`, `card_play`, `card_draw`, `reward`, `open_pack`, `card_burn` (nuevos, con el mismo kit y paleta que el gachapón) | `Tools/GenerateUiAudio.py` |
| Golpes, escudos, heridas, muertes, héroes, enemigos, viaje, compra, victoria, fusión | PixelLab (no se comentaron) |

En `effects.json` esos efectos llevan `"made_by"`: `pixellab_sfx.py` no los construye, no los comprueba ni los elige, y
`preview.html` dice quién los hace. Cada generador tiene su `--check`.

### Cuarta vuelta (12-12-2026): todo con PixelLab, premios compuestos y afinados

El usuario: los efectos «salieron muy mal»; quería que lo importante (fusiones, gachapón) fuera **adictivo** y que los
ataques y el daño a la heroína **tuvieran sentido**; «obviamente usa pixel ia»; la música no se toca. Se rehicieron los
51 efectos del juego y los 203 de enemigos (unas 740 generaciones). Ningún efecto lleva ya `made_by`: los tres
generadores por código quedan como método anterior y **no se ejecutan** (sobrescribirían los WAV).

**Kit de instrumentos** (efectos `kit_*` de `effects.json`, `variants: 0`, nunca se instalan): notas sueltas y golpes de
PixelLab que muchos efectos comparten, para que el juego suene con una sola paleta. `kit_celesta` es en realidad un
glockenspiel (registro natural ~La6), `kit_marimba` (~Si4-Do5), `kit_harp` (~Mi3-La3), `kit_bell` (~Re#4), `kit_choir`,
`kit_brass` (acordes en Mi), `kit_boom` (graves) y `kit_shimmer` (colas de brillo, siempre bajas y con paso bajo).
Las capas que vienen de un kit llevan `source`; `note` («E6», o una clase como «E» para la octava más cercana) mide la
fundamental de la toma y la lleva a esa nota exacta, y `semitones` añade el intervalo de cada variante. `pick` elige para
cada nota la toma más clara y más cercana (menos de unos 3 semitonos de desplazamiento suena natural).

**Escala**: la de `Music/game.ogg` (Mi, con Re natural): Mi Fa# La Si Re. Todo lo que sube va por ella.

| Momento | Cómo está hecho |
|---|---|
| Manivela (`gacha_crank`) | clic de trinquete que sube 1 semitono por paso + glockenspiel Mi6 Fa#6 La6 Si6 Re7 Mi7 debajo |
| Balanceos de la cápsula, cartas robadas | traqueteo o roce + glockenspiel Mi6 Fa#6 La6 Si6 Re7; los dos últimos balanceos con brillo |
| Rarezas (`gacha_tier`) | Común: dos notas. Poco común: tres + arpa. Rara: cinco + arpa + brillo. Épica: seis + golpe grave + coro + campana. Legendaria: seis + marimba grave + metales + coro + campana + dos golpes graves + brillo. Cada una más larga y más fuerte |
| Dorada | campana Mi4 + glockenspiel Mi6 Si6 Mi7 + brillo |
| Fusión, mejora del Brujo | golpe grave + estallido propio + arpegio Mi6 La6 Si6 Mi7 + coro que se apaga + brillo |
| Aceptar / volver | marimba Si4 → Mi5 (sube) / Mi5 → Si4 (baja) |
| Compra, recompensa, sobre | monedas / chasquido / desgarro propios + dos o tres notas que suben |
| Golpes de la heroína | tres pesos por héroe (espada, dagas, hechizo), dos tomas por peso, golpe grave debajo del medio y del fuerte |
| Golpes recibidos | sordos y oscuros (paso bajo a 7 kHz), tres pesos; veneno y Furia tienen sonido propio (`poison`, `self_wound`) |
| Enemigos | las mismas identidades con prompts más limpios («one short, clean, punchy hit, mid-range and not shrill») y tomas nuevas |

Elección por medidas (no se puede escuchar desde aquí): todas las tomas puntúan contra aspereza (2-5 kHz), solo agudos,
paredes de sonido y demasiados golpes, y a favor del cuerpo en medios. Para oírlo: `preview.html` (escenas ahora/antes y
cada efecto con sus tomas) y la página publicada «Efectos de sonido de Last Wish». Lo de la tercera vuelta (configs,
tomas y clips) está en `Tools/PixelLab/sfx/round3/`, sin subir.

Comandos nuevos: `make … --budget S` deja de encolar tras S segundos y termina las que están en marcha (las shells que
cortan los procesos al acabar pierden lo que estaba en vuelo); `recover --since <ISO>` recupera de la biblioteca de
PixelLab las tomas de esta ronda que se pagaron pero no se guardaron.

### Quinta tanda (23-12-2026): los 15 enemigos del piso 4

46 efectos nuevos en `sfx/enemies.json` con el mismo método de la cuarta vuelta (golpe corto, medios, `decay`), que dan 77 clips
`Game/Audio/Enemies/<hoja>_<animación>_<n>.wav` y `<hoja>_death_0.wav`.

### Lo que hace el modelo (para la próxima vez)

- Devuelve WAV estéreo de 44,1 kHz y 16 bits, un poco más corto de lo pedido (0,46 s para 0,5 s).
- **Llena toda la duración pedida**: un golpe pedido a 1,2 s sale como una pared de 1 s. Pide la duración real y añade
  «followed by silence» o «then a quick decay to silence»; aun así los golpes vienen densos y se les da `decay`.
- Las fanfarrias de 2,2 s salen planas y cortadas al final; pedida a 3 s con «rings out and slowly fades away» decae.
- Monedas, chispas y destellos salen casi solo por encima de 5 kHz. Para la compra se reescribió el prompt (bolsa de cuero
  y campanilla de tienda) para que tenga cuerpo.
- «The hit is the very first thing heard» no basta: a veces hay un barrido antes; por eso `kind: impact`.
- Rubber Band (tono y tempo en ffmpeg) retiene los últimos ~50 ms: se le pasa silencio detrás.
- «Sparkling», «bright», «chime», monedas y destellos dan casi siempre algo solo por encima de 5 kHz. Para que tenga cuerpo
  hay que pedirlo: «warm, mid-range», un instrumento concreto (celesta, caja de música, marimba) y «not shrill».
- A veces una toma vuelve en silencio («came back silent»): no se cobra ni se guarda; se repite (mejor algo más larga).
- Un golpe de criatura suele traer voz (gruñido, chillido); para los enemigos se quiso así.
- Una nota pedida «soft, round attack» sale como un tono casi puro (una sinusoide). Para un instrumento de verdad hay que
  pedir el golpe: «struck with a hard mallet», «plucked firmly».
- El coro llena los 3 s pedidos a volumen constante: lleva `decay` por capa para que se apague.
- Un proceso en segundo plano no sobrevive a la shell del equipo de Cowork: generar por tandas con `--budget`.

## 8 bis. Reverso de las cartas y sobres (24-12-2026)

`create_image_pro`, unas 100 generaciones. Las tomas elegidas están en `Tools/PixelLab/cards/` y `Tools/PixelLab/card_back.py` hace con ellas todo lo que
usa el juego: `Cards/back.png`, los cuatro sobres con su versión dorada y de diamante, y los iconos de las pilas de robo y descarte (el mismo dibujo).

- **Reverso** (140×194): reverso de una carta de fantasía oscura, cuero violeta casi negro con runas apenas visibles, marco de oro fino con una gema
  violeta en cada esquina y, en el centro, una estrella cian de ocho puntas dentro de un anillo de oro; simétrico y sin letras. Tres tomas, una elegida.
- **Sobres** (100×170, 4 tomas de cada uno): sobre cerrado de un juego de cartas de fantasía oscura, de hierro con cantoneras, los bordes de arriba y abajo
  engarzados, dos cintas cruzadas y su emblema en el centro, sin letras. Acero = dos espadas sobre un escudo redondo, cinta carmesí; Escudo = escudo con flor
  de lis, cinta verde; Magia = cristales azules en un anillo de runas, cinta azul; Épico = de lujo, de oro con alas, corona y gema violeta.
- Se dibujan siempre a tamaños enteros (×1 en la tienda, ×2 al abrirlos), con el filtro de punto: a tamaños intermedios se veían borrosos.

## 9. Historial (30-11-2026)

- Primera prueba: animar al guerrero original con PixelLab manteniendo el diseño → «muy parecido, no igual». El usuario
  pidió un diseño nuevo porque el anterior tenía el brazo sobresalido y no se le veía la cara.
- Guerrera nueva con borde cian añadido por código → «luz rara azul»: se quitó y se volvió a animar.
- Reposo de 8 poses ×3 con filtro de estabilización → «a cámara lenta, solo se mueven las piernas»: ahora 24 frames sin
  filtro.
- Pícara a 76 px y Guerrera delgada → «el tamaño ya no es el mismo»: se redibujaron a la masa de los originales con
  `/v2/resize` y se reanimaron.
- Mago: el primer reposo con frame final se deslizaba 4 px y se hundía 2 px; el bueno es el que se hizo sin frame final.
