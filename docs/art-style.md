# Guía de estilo visual de Last Wish (obligatoria)

> **Regla del usuario (27-10-2026):** el estilo de las ilustraciones animadas de las cartas básicas de la Pícara
> (Puñalada, Esquiva, Finta) es el estilo de **todo** el juego. Esta guía **sustituye** a las pautas de arte
> anteriores: el método «Espectro»/sprites dibujados por código de la versión Python
> (`python/last-wish/docs/code-drawn-sprites.md`, `docs/visual-design.md`) y el look de los generadores de enemigos
> `Tools/GenerateEnemyArt*.py`. Todo arte nuevo —cartas, enemigos, jefes, personajes, efectos, fondos, iconos— y todo
> redibujo que pida el usuario se hace con ella, para que enemigos, personajes y cartas se vean como una sola cosa.
> El arte que ya existe se queda hasta que el usuario pida rehacerlo (sus generadores siguen sirviendo para
> regenerarlo tal cual).
>
> **Personajes y sus animaciones (regla del usuario, 30-11-2026): se hacen con PixelLab siguiendo
> `docs/pixellab-workflow.md` (`Tools/PixelLab/pixellab_hero.py`, `pixellab_enemy.py`).** Así están ya La Guerrera,
> La Pícara y El Mago (`Heroes/<id>_new_*`), los 66 enemigos (`Enemies/<id>_new_*`) y los personajes de las salas
> (El Mercader, La Alquimista y El Brujo, `pixellab_npc.py`). El método de abajo (código en
> HTML, una figura completa por fotograma, como `Tools/VfxLab/mage_hero.html`; nunca por piezas; reglas del
> 30-10-2026, §3.1) queda como fuente de las hojas originales de los héroes y de los enemigos.

Referencias aprobadas (mirarlas antes de dibujar):

| Qué | Archivo |
|---|---|
| Las tres ilustraciones, fotogramas clave ×1,5 | `docs/screenshots/estilo-referencia-ilustraciones.png` |
| La mano real en combate (GIF, 125 ms por fotograma) | `docs/screenshots/estilo-referencia-mano.gif` |
| Partículas: proyectil arcano cian (anticipación → vuelo → impacto → disipación) | `docs/screenshots/estilo-referencia-particulas.png` |
| Código del arte aprobado | `Tools/VfxLab/rogue_art.py`, `Tools/VfxLab/pixelkit.py` |
| Cartas básicas del Mago (hechizos sin personaje, rampa de fuego) | `Tools/VfxLab/mage_art.py` |
| Cartas básicas de la Guerrera (su espada y su escudo, sin personaje) | `Tools/VfxLab/warrior_art.py` |
| Cartas del botín de la Pícara (sus dagas, cartas, venenos, humo, capa, botas y dados, sin personaje) | `Tools/VfxLab/rogue_pool_art.py`, `_2.py` … `_6.py` |
| Cartas del botín de la Guerrera (su equipo, su vida como corazón de cristal, sin personaje) | `Tools/VfxLab/warrior_pool_art.py`, `_2.py` … `_4.py` |
| Cartas del botín del Mago (cada dibujo es el hechizo: glifos de elemento, reacciones, Vacío) | `Tools/VfxLab/mage_pool_art.py`, `_2.py` … `_4.py` |
| Cartas neutrales, estados y fichas (un objeto o un gesto, sin personaje) | `Tools/VfxLab/neutral_art.py`, `Tools/VfxLab/status_art.py` |
| Qué cartas tienen ya ilustración animada (lista generada) | `docs/card-art.md` (`Tools/VfxLab/card_art_status.py`) |
| Hojas del juego | `Assets/Resources/Game/Cards/Anim/` |
| **Personajes y enemigos: método y diseño obligatorios (§3.1)** — ábrelo en el navegador | `Tools/VfxLab/mage_hero.html` → `Assets/Resources/Game/Heroes/mage*` |
| La Guerrera en combate: mismo método (yelmo con visera en T, escudo, sin capa) | `Tools/VfxLab/warrior_hero.html` → `Assets/Resources/Game/Heroes/warrior*` |
| La Pícara en combate: hecha por piezas, pendiente de rehacer con el método del Mago | `Tools/VfxLab/rogue_hero_art.py` |
| **Enemigos: el Espectro** (primer enemigo con el método; mangas y garras escritas fotograma a fotograma) | `Tools/VfxLab/enemies/wraith.html` → `Assets/Resources/Game/Enemies/wraith_*` (`export_enemy_art.py`) |
| Enemigos sin brazos con el método: Babosa Ácida, Gusano de Tumba, Ojo Vigilante, Cráneo Ígneo | `Tools/VfxLab/enemies/slime.html`, `worm.html`, `eye.html`, `skull.html` |
| Enemigos sobre el kit compartido (`kit.js`, `page.js`, `page.css`): Murciélago Vampiro, Seta Explosiva, Gólem de Musgo, Acólito de Ceniza, Diablillo, Mímico | `Tools/VfxLab/enemies/bat.html`, `bomb.html`, `golem.html`, `acolyte.html`, `imp.html`, `mimic.html` |
| Élites y jefes originales sobre el kit: Verdugo, Bruja del Pantano, Gárgola, Minotauro, Escorpión Rey, Reina Micélida, Tejedora, Caballero Hueco | `Tools/VfxLab/enemies/executioner.html`, `hag.html`, `gargoyle.html`, `minotaur.html`, `scorpion.html`, `mycelid.html`, `weaver.html`, `knight.html` |
| Ampliación del piso 1 sobre el kit (normales y esbirros): Rata de Cripta, Larva, Víbora, Cieno Menor, Cieno Mayor, Escarabajo Acorazado, Erizo de Hueso, Madre Larva, Cuervo Carroñero, Sapo Glotón | `Tools/VfxLab/enemies/rat.html`, `larva.html`, `viper.html`, `ooze_small.html`, `ooze.html`, `beetle.html`, `bonehog.html`, `broodmother.html`, `crow.html`, `toad.html` |
| Élites y jefes del piso 1 sobre el kit: Rey Rata, Coloso de la Forja, Duelista Espectral, El Gran Inquisidor, La Sierpe Mudapiel, El Sepulturero, La Plañidera | `Tools/VfxLab/enemies/ratking.html`, `colossus.html`, `duelist.html`, `inquisitor.html`, `serpent.html`, `gravedigger.html`, `mourner.html` |

---

## 1. El prompt original

Texto exacto, pegado por el usuario el 30-10-2026 (sustituye a la reconstrucción que había aquí):

> Actúa como un **Senior Technical Artist, Pixel Art VFX Artist y Unity Graphics Engineer**, especializado en videojuegos 2D con efectos visuales de alta calidad, similares a los de **Core Keeper, Noita y otros videojuegos pixel art modernos**.
>
> Estoy desarrollando un videojuego **100% 2D en Unity utilizando C#**. Quiero implementar efectos visuales espectaculares, con partículas luminosas, animaciones fluidas, colores vibrantes y una estética pixel art coherente.
>
> ### Objetivo principal
>
> Diseñar e implementar un sistema profesional de VFX 2D que consiga efectos visualmente atractivos, con iluminación, partículas, brillos y animaciones que se integren perfectamente en un mundo pixel art.
>
> No quiero partículas genéricas de Unity ni efectos visuales simples. Busco resultados pulidos, con personalidad, profundidad visual y calidad de producción.
>
> ### 1. Técnicas de partículas
>
> Utiliza las técnicas más adecuadas para conseguir efectos de calidad:
>
> - Unity Particle System configurado exclusivamente para el plano XY.
> - Partículas basadas en sprites pixel art.
> - Sprite sheets con animaciones de partículas.
> - Emisión, velocidad, tamaño y rotación controlados mediante curvas.
> - Color over Lifetime y Size over Lifetime.
> - Sub Emitters para explosiones, impactos y efectos secundarios.
> - Particle Trails y Trail Renderer cuando sean apropiados.
> - Ruido y movimiento orgánico para simular magia, fuego, energía y electricidad.
> - Partículas secundarias para chispas, humo, residuos y destellos.
>
> ### 2. Iluminación y shaders
>
> Aprovecha las capacidades gráficas de Unity 2D:
>
> - Universal Render Pipeline (URP) con 2D Renderer.
> - Shader Graph para crear materiales personalizados.
> - Bloom mediante HDR y postprocesamiento.
> - Light2D para iluminación dinámica.
> - Shaders aditivos para partículas luminosas.
> - Máscaras, gradientes, distorsión y animaciones procedurales cuando aporten valor.
> - Control del brillo y de los colores sin perder la estética pixel art.
>
> El brillo debe verse espectacular, pero sin convertir el efecto en una mancha borrosa.
>
> ### 3. Estética pixel art
>
> Respeta las siguientes reglas:
>
> - Mantener una resolución visual consistente.
> - Evitar filtrado bilineal en los sprites pixel art.
> - Utilizar Point Filtering cuando corresponda.
> - Conservar siluetas de píxeles definidas.
> - Combinar núcleos pixelados con halos luminosos suaves.
> - Evitar que los efectos parezcan gráficos 3D o partículas genéricas.
> - Mantener coherencia entre sprites, iluminación y animaciones.
>
> ### 4. Principios de diseño profesional de VFX
>
> Aplica principios de animación y efectos visuales:
>
> - Anticipation.
> - Impact.
> - Follow-through.
> - Dissipation.
> - Timing y spacing.
> - Squash and stretch cuando corresponda.
> - Contraste de tamaño, velocidad y luminosidad.
> - Jerarquía visual entre partículas principales y secundarias.
> - Variación controlada para evitar movimientos artificiales.
>
> Cada efecto debe tener una secuencia visual clara: **anticipación → acción principal → impacto → disipación**.
>
> ### 5. Arquitectura e implementación en Unity
>
> Cuando te solicite crear un efecto:
>
> 1. Analiza primero el resultado visual deseado.
> 2. Propón la técnica más apropiada para Unity 2D.
> 3. Define la estructura de GameObjects y componentes.
> 4. Proporciona el código C# necesario.
> 5. Especifica los valores recomendados del Particle System.
> 6. Describe los shaders y materiales necesarios.
> 7. Explica cómo configurar la iluminación y el Bloom.
> 8. Implementa optimizaciones de rendimiento.
> 9. Indica cómo convertir el resultado en un prefab reutilizable.
>
> Prioriza soluciones mantenibles, modulares y eficientes.
>
> Utiliza object pooling cuando sea conveniente y evita asignaciones innecesarias durante la ejecución.
>
> ### 6. Calidad visual
>
> Quiero que los efectos tengan las siguientes características:
>
> - Partículas brillantes con núcleos definidos.
> - Chispas con movimiento dinámico.
> - Estelas luminosas atractivas.
> - Explosiones con varias capas de partículas.
> - Animaciones orgánicas y no repetitivas.
> - Colores intensos y armoniosos.
> - Buena legibilidad incluso cuando aparecen múltiples efectos simultáneamente.
> - Integración natural con escenarios pixel art.
>
> ### 7. Criterios técnicos
>
> No propongas sistemas 3D cuando una solución 2D sea suficiente.
>
> No utilices herramientas externas innecesarias.
>
> No dependas exclusivamente de Bloom para conseguir un buen resultado: el efecto debe ser visualmente atractivo incluso sin postprocesamiento.
>
> Distingue claramente entre técnicas que Unity ofrece de forma nativa y soluciones que requieren shaders o implementaciones personalizadas.
>
> ### 8. Forma de trabajar
>
> Cuando te pida implementar un efecto, no te limites a explicar conceptos.
>
> Quiero soluciones concretas, configuraciones precisas, código funcional y recomendaciones visuales.
>
> Si existen varias técnicas, compara sus ventajas en términos de calidad visual, rendimiento y complejidad.
>
> **Prioridad final: calidad visual excepcional, coherencia pixel art, rendimiento y facilidad de reutilización.**
>
> Mi objetivo es conseguir efectos que parezcan diseñados por un artista profesional de VFX para videojuegos 2D, no simplemente partículas configuradas con los valores predeterminados de Unity.

Notas para este proyecto: Last Wish usa el **Built-in Render Pipeline, sin URP** (no hay 2D Renderer, Shader Graph,
Light2D ni Volume). Por eso el juego hornea la luz en las hojas y añade un halo aditivo y partículas vivas (§4.1),
y el VFX Lab hace su propio HDR, bloom y luz 2D simulada (§4.2). No se cambia de pipeline sin que el usuario lo pida.

La primera petición de arte con este prompt (cartas de la Pícara) fue, literal:

> «quiero que hagas los sprites de las cartas basicas de picara y no sigas los lineamientos que estan en el proyecto
> porque como que he visto que no quedan bien esto es una prueba, deben estar animados tener particulas brillantes y
> bonitas»

Aclaración posterior del usuario: de las cartas solo se quería **la imagen del cuadro** (la ilustración), no un marco
nuevo; el marco, el texto y los números de la carta del juego no cambian.

---

## 2. El estilo

### 2.1 Principios

1. **Pixel art de verdad, pequeño y nítido.** Se dibuja a resolución nativa (una ilustración de carta mide 88×64) y se
   escala por enteros al exportar (×2). Nada de antialias, degradados suaves ni escalados fraccionarios en la pintura.
2. **Dos capas por fotograma: pintura y luz.** La *base* es pintura opaca que se lee sola; la *emisiva* es luz (RGB
   sobre negro, valores > 1 permitidos) y **solo emite lo mágico**: runas, filos encantados, estrellas, chispas,
   motas, ojos, ventanas encendidas. El metal, la ropa y el fondo no emiten.
3. **Se lee sin brillo.** La base debe funcionar sin halo ni bloom (silueta clara, contraste de valores). La luz
   añade magia, no forma.
4. **Escenas, no iconos.** Cada imagen es una escena pequeña con fondo propio (cielo nocturno con luna y tejados,
   bruma teal, nebulosa violeta) y una viñeta suave hacia `ink`. Una idea por imagen, el sujeto centrado y ocupando
   ~50–60 % del ancho.
5. **Noche fría + magia cian/violeta + chispas cálidas.** Los valores oscuros dominan; la magia es el punto más
   brillante; un acento cálido pequeño (ventanas, brasas) da contraste de temperatura.
6. **Movimiento con intención.** Todo bucle tiene **reposo (flotación) → anticipación → impacto → disipación**.

### 2.2 Paleta (`rogue_art.K`)

| Rampa | Tonos (oscuro → claro) | Uso |
|---|---|---|
| ink | `#07050c` | contorno, viñeta, negros |
| night | `#0b0817` `#120d24` `#1b1436` `#271d4a` | cielos nocturnos |
| teal | `#070d16` `#0c1726` `#11243a` `#1a3550` | bruma fría (defensa, sigilo) |
| vio | `#0e0718` `#1a0c2c` `#281242` `#3a1a5c` | fondos arcanos |
| moon | `#6f63b8` `#a69be6` `#e2dcff` | luna, estrellas lejanas |
| steel | `#3d435c` `#646d8c` `#98a2c0` `#cdd5ec` `#f4f7ff` | metal (5 pasos, luz arriba-izquierda) |
| grip / guard | `#2a1638` `#4a2a66` `#6e4493` / `#4b3f78` `#7a6cb0` `#b6abe0` | empuñaduras, guardas |
| cyan (magia) | `#0d3550` `#137ea3` `#2fc4e6` `#8ff1ff` `#e6feff` | runas, estelas, chispas |
| violet (magia) | `#2d1346` `#55248a` `#8a47cf` `#c79bff` `#f0e0ff` | fantasmas, sombras mágicas |
| body / scarf | `#0c0814` `#171025` `#241838` / `#3a1a5e` `#5d2a92` `#8f50d0` | figuras en sombra, telas |
| rim | `#58dcff` (cian) `#3a2163` (violeta) | luz de borde en siluetas oscuras |
| cálidos | `#f2b35e` `#a8603a`, oro `#8a6a3a` | ventanas, brasas, detalles |

Luces de la capa emisiva (`rogue_art.L`): cian `(0.25, 0.85, 1.0)`, blanco, violeta `(0.6, 0.3, 1.0)`, azul
`(0.2, 0.45, 1.0)`, cálido `(1.0, 0.6, 0.25)`. Los núcleos van a **blanco**; el color vive en los bordes.

Personajes y enemigos nuevos usan estas mismas rampas (un color propio por criatura como acento, p. ej. veneno verde,
fuego naranja, siempre en rampa de 4–5 pasos con el mismo contraste) para que todo parezca del mismo mundo.

Rampa de fuego (`mage_art.KM`, Chispa Ígnea): `#3d0f14` `#8f2419` `#d9531e` `#f5973a` `#ffd47a` `#fff6dc` (borde oscuro →
núcleo), humo `#2a2233` `#3d3348`; luces `fire` `(1.0, 0.42, 0.1)` y `ember` `(1.0, 0.68, 0.3)`. El fuego no lleva
contorno `ink`: su borde es el rojo oscuro tramado.

### 2.3 Reglas de pintura

- **Luz arriba-izquierda**, sombra abajo-derecha; metal con brillo especular de 1–2 px.
- **Contorno** `ink` de 1 px por fuera de la silueta (`outline_mask = dilate(m) & ~m`); en figuras oscuras, **luz de
  borde** cian de 1 px en el lado iluminado.
- **Degradados y transparencias con tramado ordenado** Bayer 4×4 (`Canvas.put(..., alpha<1)` tramado), nunca mezcla
  suave en la base. Los halos de la base son discos concéntricos tramados (p. ej. el halo de la luna).
- La mezcla suave solo existe en la **luz** (capa emisiva, halo del juego, bloom del laboratorio).
- **Estrella de 4 puntas** (`star4`): núcleo blanco de 1 px, brazos cian que se apagan hacia fuera, diagonales cortas si
  el brazo mide ≥ 3. Es la firma del estilo: impactos, puntas de filo, destellos.
- **Motas** (`motes`): puntos de 1 px que suben ondulando y se encienden/apagan con `sin(πu)`; las más brillantes se
  vuelven cruces de 5 px.
- **Imágenes residuales** violetas/cian (fantasmas tramados) para movimiento rápido; **líneas de velocidad** de
  1 px detrás de lo que se mueve; **medialunas** de barrido con cabeza brillante y cola que se adelgaza.
- Polvo y aterrizajes con `dust0/dust1`, sin emisión.

### 2.4 Animación

- **12 fps, bucle de 24 fotogramas (2 s)** para ilustraciones; acciones de personajes/enemigos con la misma cadencia.
- **Bucle sin costura**: todo lo periódico es función de `t = f / FRAMES` con un número **entero** de ciclos por bucle;
  las posiciones aleatorias salen de `np.random.default_rng(semilla)` fija (el arte es determinista).
- **Curvas**: `ease_out` cúbico para impactos y llegadas, `ease_in_out` (smoothstep) para recogidas; nada lineal en
  lo que tiene peso.
- **Estructura** (ejemplo Puñalada): flotación suave → la daga se recoge hacia atrás (anticipación) → estocada rápida
  con líneas de velocidad y estrella en la punta (impacto) → chispas que caen y reflejo que recorre el filo
  (disipación) → vuelta al reposo.
- Los efectos de luz parpadean (ventanas, runas) con fases distintas para que la escena respire.

---

## 3. Técnica: cómo se dibuja

Python 3.10+ con **numpy y Pillow**, sin editor de imágenes. El kit está en `Tools/VfxLab/pixelkit.py`:

| API | Para qué |
|---|---|
| `Canvas(w, h)` | lienzo float RGBA (`px`), rejillas `x`, `y` y matriz Bayer `B` |
| `poly`, `rect`, `disc`, `line`, `pixel` | máscaras booleanas a resolución nativa |
| `put(mask, color, alpha, mode='dither')` | **pintura**: alfa < 1 se trama (pixel art) |
| `add(mask, light, alpha)` | **luz** aditiva (capa emisiva) |
| `dilate`, `erode`, `shift` | contornos, bordes y desplazamientos de máscaras |
| `hexc`, `mix` | colores |
| `BitmapFont` | texto con las fuentes pixel del juego (`Resources/Game/Fonts`) |
| `save_sheet` | hojas de fotogramas |

Receta de un fotograma (`rogue_art.punalada_frame(f)` es el modelo):

```python
def mi_frame(f):
    t = f / FRAMES
    c, g = Canvas(AW, AH), Canvas(AW, AH)          # c = pintura, g = luz
    gradient_bg(c, K['night0'], K['night2'], K['night1'])   # 1. fondo
    ...                                             # 2. escena (luna, tejados, bruma)
    ...                                             # 3. sujeto: máscara → put por tonos → contorno → luz de borde
    star4(c, g, x, y, arm=3)                        # 4. efectos: cada uno pinta en c y emite en g
    motes(c, g, t, seed=5, count=10, area=(...), col_a=K['cyan3'], col_b=K['violet3'], light=L['cyan'])
    vignette(c)
    return c, g
```

`render(id)` devuelve las listas `(frames, glows)`. Para una pieza nueva: un módulo como `rogue_art.py` con su
`<id>_frame`, registrado en los exportadores (abajo).

**Cartas de hechizo sin personaje** (`mage_art.py`, 30-10-2026: Proyectil Arcano, Égida, Chispa Ígnea). El usuario pidió
la técnica de la Pícara **sin figuras armadas por piezas** (la figura de Esquiva lo es): cada imagen es el hechizo,
como la daga de Puñalada. Proyectil Arcano = orbe cian en un círculo rúnico vertical que gira → se recoge (aplasta) →
sale disparado como cometa (estela cian→violeta, anillo de pulso, líneas de velocidad) → estalla en el cielo (estrella,
anillo de choque, chispas, esquirlas violetas) → se vuelve a formar con motas que convergen. Égida = escudo de
cometa con un sigilo arcano (cristal, anillo y rayos con runas), dentro de una cúpula; una flecha maldita violeta
llega (la cúpula se ilumina de ese lado), choca (destello de toda la red hexagonal y onda de celdas, retroceso,
chispas que rebotan) y sale dando vueltas. Chispa Ígnea = llama flotante sobre un círculo de brasas → se encoge →
bola de fuego en parábola con brasas y humo → aterriza (abanico de lenguas, chispas) y deja **dos llamas** en el suelo
(las 2 de Fuego) que arden durante el bucle y se apagan; la llama de casa se reaviva. La llama se pinta por capas
escaladas (rojo, naranja, amarillo, núcleo blanco) con lenguas laterales y trozos que se desprenden de la punta.

**Cartas de la Guerrera sin personaje** (`warrior_art.py`, 31-10-2026: Espadazo, Bloqueo, Guardia Férrea). El sujeto es
su equipo, el de su sprite (`warrior_hero.html`): la espada larga con runas cian (carmesí con Fuerza/Furia), guarda y
pomo dorados con gema cian y empuñadura carmesí, y el escudo heater carmesí con borde de acero, ribete dorado, espada
dorada y gema cian. Rampas propias en `warrior_art.KW` (carmesí `#25070f`→`#ff7464`, oro `#5e4626`→`#f4dc9c`, placas
de luz `#1e2b48`→`#a9c8f2`); el golpe de metal da chispas cálidas, la magia sigue en cian. Espadazo = espada en guardia
ante una muralla con un estandarte carmesí que ondea → se echa atrás (motas que convergen, destello en la punta) →
tajo de arriba abajo con media luna cian gruesa → golpe en el suelo (destello, grietas con luz cian, anillo de choque,
esquirlas de piedra, chispas que rebotan, polvo, temblor de 1 px) → sube de nuevo. Bloqueo = escudo clavado en el suelo
de una cripta con haz de luz; un hacha enemiga (filo con brillo violeta) asoma por la derecha, se echa atrás (destello)
y baja (imágenes residuales); el escudo se prepara (contorno azul acero), recibe el golpe (cara encendida, se encoge y
retrocede 3 px arañando el suelo), dos contornos de escudo se expanden (gana escudo) y las chispas rebotan en el suelo.
Guardia Férrea = espada clavada tras el escudo sobre un estrado con círculo de runas; 8 placas de luz orbitan, se
alejan cargándose, se cierran de golpe en un baluarte en arco (juntas que destellan, anillo, polvo, temblor) y, con la
guardia en pie (Aguante), un pulso dorado sube del escudo a la empuñadura: las runas se vuelven carmesí, estrella roja
y chevrones que suben (Fuerza); las placas se deshacen en motas y vuelven a orbitar.

**Diez cartas del botín de la Pícara sin personaje** (`rogue_pool_art.py`, 3-11-2026: las comunes que se leen sin
figura). El sujeto son sus dagas con runas (las de Puñalada y Finta, `rogue_art.dagger_labels`) y lo que tocan; cada
una tiene un escenario propio para que la mano no se vea repetida, y lo que la carta hace se ve en la escena (los 2
enemigos al azar, el Combo, el escudo que se pierde). Pinchazo = estilete fino que prende al vuelo una hoja de otoño
delante de la luna llena (la hoja se queda ensartada y luego cae). Tajo Veloz = sobre los tejados con viento, la daga se
echa atrás y cruza en media luna cian con imágenes residuales violetas; del corte sube una gota de maná azul (Combo: +1
de maná). Lanzar la Daga = callejón de ladrillos con farol: la daga gira en el aire, se clava en un cartel de «se
busca», tiembla, se deshace en humo violeta que vuelve a casa y allí se rehace (la Daga Oculta). Lluvia de Dagas =
grieta violeta en el cielo; dos andanadas caen sobre dos sigilos del empedrado (2 enemigos), se quedan clavadas
(anillo de choque, chispas, polvo) y se funden en motas. Cuchillada Errante = cripta con tres sigilos flotantes: una
ruleta elige uno, la daga va hasta él por un camino ondulado con estela punteada, lo rompe, la ruleta elige otro y
repite (Combo), y vuelve. Marcar Objetivo = mira carmesí (anillo, cuatro marcas que se cierran con un pulso, ojo en
rombo) sobre una ciudad en ruinas; tres dagas lanzadas le dan y cada golpe suelta «+» carmesí (el daño extra).
Abrir la Guardia = el escudo redondo de un enemigo con una barrera azul (su escudo); la estocada le da en el umbo, se
agrieta, estalla en cuatro trozos con astillas y la barrera se hace añicos azules; luego vuelve a aparecer. Corte y
Guardia = dos dagas cruzadas ante un ventanal con luz de luna; una corta en media luna por encima, vuelve y el choque
levanta un rombo de luz azul (gana escudo). Afilar = la punta raspa una piedra de afilar en tres pasadas con chispas
cálidas, las runas se cargan más en cada una y la hoja alzada destella (el +6 del siguiente golpe). Carterista = puesto
de mercado de noche: la daga corta el cordel de una bolsa, cae, revienta y las monedas giran y salen volando hacia
arriba; bajan una bolsa nueva. Colores nuevos en `rogue_pool_art.KR` (hojas, ladrillo, papel, maná `#4b93ff`, tejas);
el azul del escudo (barrera enemiga, rombo de Corte y Guardia) es la rampa `blue` de `card_frame.py` (`#0f2550`→`#c2e4ff`).

**Otras diez del botín de la Pícara** (`rogue_pool_art_2.py`, 3-11-2026, mismo planteamiento; importa las ayudas de
`rogue_pool_art.py`). Las cartas que se juegan o se tiran aparecen como cartas pequeñas: dorso violeta con borde dorado
y runa cian, o cara clara si es la carta que se descarta (`paint_card`, que se estrecha al girar); al cortarlas o
quemarlas se consumen desde el corte con borde de brasas (`burn_away`). Chatarra = una carta descartada cae sobre un
montón de chatarra (broquel roto, espada clavada con el puño arriba, engranaje, botella, cadena, trapo carmesí), el
montón tiembla, sale una carta que sube a la mano (roba 1) y sube una gota de maná (Despojo). Deshacerse = una carta
flota sobre un puente de noche; la daga la parte en media luna, las mitades arden en brasas violetas que giran hacia
el centro y forman un rombo azul con cuatro puntos (4 de escudo). Finta Doble = dos dagas fantasma violetas llegan desde
los lados y se cruzan delante de la de verdad (rombo azul, 3 de escudo); con el Combo, una se vuelve cian y va a uno de
dos sigilos elegido al azar. Quiebro = en el adarve, una flecha llega hacia la daga, un giro de la hoja la desvía entre
chispas y un rombo azul (6 de escudo) y, con el Combo, sube una carta (roba 1). Tirar y Cortar = una carta lanzada al
aire se corta y arde en naranja; la hoja toma la luz naranja de Despojo y raja un poste de entrenamiento con una X
(naranja y cian), astillas y la marca del corte. Hoja Envenenada = estantes de boticario; la punta se hunde en un
cuenco de veneno que burbujea, sale verde con tres cargas que se encienden en las runas y tres gotas que caen; la capa
se va con un destello. Veneno = pantano de noche; un frasco vuela, estalla sobre el sigilo del enemigo (charco y nube
verde que sube) y, con el Combo, un segundo frasco. Muro de Humo = una bomba con la mecha encendida estalla en un muro
de humo; dos flechas se quedan dentro con chispas azules (14 de escudo) y rueda otra bomba. Contraataque = en la arena
con antorchas, el hacha del atacante baja contra la daga, que la para del todo (rombo azul) y responde con una media
luna que sube por el mango hasta su mano (estrella carmesí: 3 de daño). Golpe de Gracia = campo de batalla bajo una luna
con bruma roja; la daga se clava en un yelmo caído con ojos rojos, se parte en dos, el alma sale como humo rojo y sube
la gota de maná (si lo matas, +1 de maná). Rampas nuevas en `rogue_pool_art_2.K2`: naranja de Despojo `#4a1a06`→`#ffd08a`,
veneno `#0c2410`→`#e2ffb0`, humo `#16121f`→`#8a809e`, vidrio. Quedan por hacer Paso Atrás y Rodar (necesitan su figura).

**Tercera tanda del botín de la Pícara** (`rogue_pool_art_3.py`, 3-11-2026, todas poco comunes). Corte Rápido = en un
dojo con biombos, dos cortes en X atraviesan un fardo de paja colgado; cae la parte de abajo, suben una carta (roba 1)
y otra con el Combo, y bajan un fardo nuevo. Tajo = en un muelle de noche, una media luna raja en diagonal una caja; la
tapa resbala al agua (salpicadura), sube una carta y salen «+» carmesí (Combo: +5). Puñalada Trapera = un desgarro de
sombra se abre en un callejón por detrás del sigilo de un enemigo; la daga sale de él (solo se ve lo que asoma), apuñala
y vuelve a apuñalar con luz carmesí (Combo). Golpe Desesperado = templo en ruinas; una carta se quema como precio y sus
brasas entran en la hoja, que tiembla con un aura carmesí y runas rojas, y un golpe enorme agrieta una columna y le
arranca un trozo (temblor, escombros, polvo); la piedra se recompone al final. Instinto = bosque de noche con ojos
rojos; un abanico de cinco cartas (su mano) se enciende carta a carta y cada una manda su luz a la hoja, que gira y
golpea al sigilo. Juego de Manos = mesa de juego con tapete granate y vela; la carta de arriba del descarte se levanta,
desaparece en humo violeta, cruza como estela de estrellas y reaparece al otro lado como carta de su mano. Manto Raído =
en un campanario con viento, su capa cuelga sola de una clavija (cuello recogido, capucha caída a la espalda, broche
dorado, bajo en jirones, agujeros); para una flecha tras un rombo azul y, con Despojo, sus desgarros brillan en naranja
y sube un segundo rombo. Reflejos = cueva con estalactitas y cristales; el tiempo se ralentiza (todo más azul) y la daga
parte en el aire tres gotas que caen; queda un círculo de runas azul con chevrones que suben (el poder: +1 de
destreza). Escudo Reactivo = una trampa con cara tallada dispara un virote; justo antes, un broquel de luz con anillo de
runas y red de hexágonos se abre en la punta de la daga, ondea con el golpe y el virote se astilla; suben una carta y una
gota de maná (Combo). Guardia Evasiva = claro con niebla; dos dagas cruzadas levantan un rombo grande que para dos
flechas de los sigilos enemigos y, con el Combo, una bruma pálida los apaga y aparecen chevrones azules hacia abajo
(pegan menos). Ayudas nuevas: `card_rot` (carta girada, para el abanico y el descarte), `plus_marks`, `rising_card`,
`ward_rings`, `slash_line`, `straw_bundle`, `crate`, `rift`, `pillar`, `cloak_mask`, `drop_mask`, `rune_buckler`; rampas
`K3` (paja, agua, tapete, tela de la capa, piedra del templo).

**Cuarta tanda del botín de la Pícara** (`rogue_pool_art_4.py`, 3-11-2026: las tres poco comunes que quedaban y siete
raras). Agilidad = sus botas solas (cuero oscuro, vuelta violeta con una runa cosida, hebilla) en una cuerda floja entre
dos torres; llega una flecha, se agachan (la cuerda se comba), saltan por encima con imágenes residuales y al caer sube
un rombo azul (7 de escudo); con el Combo, otra flecha, otro salto más alto y un rombo mayor. Señuelo = un espantapájaros
de paja con su capucha y su bufanda violeta en un campo (destello violeta que atrae la mirada); rombo azul (5 de
escudo), el sigilo de un enemigo dispara un rayo carmesí, revienta la paja y el rayo, ya violeta, se curva hasta el
sigilo del otro enemigo, que se agrieta. Sombra Esquiva = un farol en un poste proyecta la sombra de la daga en el muro
(cada sillar toma un tono por su distancia a la luz: nada de luz tramada); llega una flecha, la daga se hunde en su
sombra (contorno violeta), la flecha se clava en el poste y la daga vuelve a salir con un rombo (7 de escudo); con el
Combo la sombra se despega del muro como carta y entra en la pila de robo (Daga Oculta). Capa de Sombras = su capa de
noche flota sola (capucha caída, broche dorado, forro de estrellas, ribete dorado); se abre en alas, dentro se forma un
rombo azul (8 de escudo) y se cierra; el reloj de arena gira (empieza tu turno), su onda fría rompe contra la capa (no
pasa más allá de su sombra) y, al abrirse otra vez, el rombo sigue ahí. Corte Afortunado = plaza con pozo de los deseos
(tejadillo, cubo); salta una moneda que gira y, de cara, enseña un trébol de cuatro hojas verde (la Suerte); su oro entra
en las runas, que se vuelven doradas, y la estocada es un crítico: estrella dorada enorme, aspa dorada y «+» dorados.
Hoja Única = sala de espejos; los dos espejos laterales reflejan la daga (la copia en los tonos fríos del vidrio), se
agrietan y estallan en esquirlas; lo que había en ellos entra en la única hoja, que se enciende en violeta (Singular,
el color del aviso del juego), cae de punta sobre el sigilo del suelo (anillos de choque, «+» violetas) y los espejos se
vuelven a platear de arriba abajo. Ráfaga de Cortes = patio con un gong de bronce; arriba, las tres cartas jugadas este
turno se encienden una a una y cada una manda su luz a un corte que raja el gong; la cuarta es esta carta, que se suma a
la fila, y su corte es carmesí; el gong se balancea con las marcas brillando. Tirar los Dados = garito con lámpara; el
cubilete tiembla y vuelca un dado que rueda y cae en 1; un trébol de cuatro hojas (la tirada extra de la Suerte) lo
hace rodar otra vez y cae en 3: los puntos se vuelven azules y suben tres gotas de maná; el dado vuelve al cubilete en
humo violeta. Es la primera carta cuyo fotograma fijo no es el 0 (`still` 16: el dado con el 3 y el maná). Torbellino =
páramo con menhires; la daga gira hasta levantar un embudo de viento (franjas en espiral que giran, sin tramado) y
cabalga a su alrededor, por detrás y por delante; el embudo avanza hasta el sigilo, lo corta y su viento se vuelve un
rombo (8 de daño, 5 de escudo); con el Combo crece, lo acompaña una segunda hoja carmesí, otro golpe con «+» y un rombo
mayor. Dagas Ocultas = desván con ventana redonda y luz de luna; dos copias de sombra se despegan de la daga, se pliegan
en cartas con una daga dibujada y entran en la pila de robo de la caja; con el Combo, una tercera en cian. Ayudas nuevas:
`comet` (rayo con estela que se afila), `draw_pile`, `boot_mask`/`paint_boot`/`boots`, `decoy_masks`/`paint_decoy`,
`shadow_of`, `warm_wall`, `lantern`, `starry_cloak`, `hourglass`, `lucky_coin`, `gold_runes`, `well`, `mirror_frame`,
`reflection`, `gong`, `die_in_air`/`die_landed`, `dice_cup`, `funnel`, `hidden_card`; rampas `K4` (cuero de las botas,
saco, hueso de los dados, vidrio, bronce, forro de la capa, brezo) y la luz verde `LUCK` del trébol.

**Quinta y sexta tanda: el resto de la Pícara** (`rogue_pool_art_5.py` y `rogue_pool_art_6.py`, 3-11-2026; con ellas
están animadas sus 66 cartas). Paso Atrás y Rodar, que se habían dejado por necesitar su figura, se hacen con sus botas
(como Agilidad): no hace falta dibujarla. Las cartas que se descartan o se roban por tipo se pintan con el color de su
tipo (`type_card`, `kind_card_rot`: carmesí con espada = ataque, azul con escudo = habilidad, violeta con estrella =
poder); las caras claras de papel giradas parecían papeles o una mano. Los poderes dejan un círculo de runas en el suelo
(`power_ring`) y el Combo es el signo de dos cheurones en el verde del aviso del juego (`combo_sign`, `K5['combo*']`,
`LC`). Paso Atrás = bosque de bambú; sus botas saltan un paso atrás y el tajo carmesí de un enemigo raja el suelo donde
estaban (rombo de 3). Rodar = pasillo con antorchas; rueda (una bola de su capa con una franja dorada que gira) bajo una
flecha; al caer se le escapa una carta (descarte al azar), sube otra y un rombo pequeño. Rebuscar = sótano con un cofre;
la daga hurga y saca una carta de cada tipo. Vaciar Bolsillos = desván; su zurrón se vuelca, las cuatro cartas de su mano
caen al descarte con las monedas, cuatro dorsos suben de la pila de robo al mismo sitio y se dan la vuelta. Abanico de
Cuchillas = la daga se abre en un abanico de siete hojas que vuelan a los tres sigilos; con Singular, rombo violeta y
carta. Astucia = un zorro dibujado en estrellas sobre el bosque guiña un ojo y caen dos estrellas que son cartas.
Danza de Sombras = su daga y dos sombras bailan en un salón bajo el signo del Combo, que se enciende para siempre.
Estilo Propio = su gorro de bufón en un escenario para un rayo tras un rombo grande (12); con Singular suenan sus
cascabeles en violeta y salen dos cartas. Estocada Oportuna = placas de hierro giran alrededor de un enemigo; la daga
espera el hueco y entra por él; con Combo, una carta. Fortuna Audaz = moneda de la fortuna en un templo; en cada turno
cae del lado de la carta (sube una carta) o del escudo (rombo de 4). Maestra de Dagas = mandala de ocho dagas; una Daga
Oculta robada pasa por su núcleo y salen dos (una a la mano, otra a la pila). Preparación = mesa de mapas; la punta toca
la gema de maná de la siguiente carta y se le cae un maná. Rapiña = cada carta que cae al montón de descartes sale como
una hoja de sombra hacia uno de dos sigilos al azar. Sombra Gemela = la daga y su gemela de sombra cortan la misma media
luna una tras otra y el signo del Combo sale dos veces. Asesina = un corte baja la barra de vida del enemigo por debajo
de la marca de la calavera y un tajo carmesí de ejecución rompe su sigilo. Cadena Perfecta = cinco eslabones se encienden
con cinco cartas; el quinto es de oro y su carta sale dos veces. Lluvia de Golpes = tres ataques del descarte llaman, uno
por uno, una lluvia de dagas sobre los tres enemigos. Mazo Impecable = las cuatro cartas de su mano enseñan gemas baratas,
se encienden en oro y cae una hoja dorada enorme (temblor); con Combo, un tajo carmesí y «+». Mil Cortes = bajo una luna
de sangre las cartas del descarte destellan una tras otra y cada una es un corte en uno de dos enemigos. Nada que Perder
= una ruleta elige una carta de su mano, arde en un brasero (`mage_art.flame`) y salen dos cartas del humo. Ritmo Letal =
un metrónomo en una torre del reloj; en el primer golpe del turno a la carta se le cae un maná. Tormenta de Acero = una
nube de tormenta llueve dagas sobre los tres enemigos; con Singular la segunda lluvia es violeta y más fuerte. Tormenta
de Veneno = una nube verde sobre un pantano llueve veneno y los sigilos se vuelven verdes y burbujean. Cuatro de ellas
usan un fotograma fijo distinto del 0 (`still`): Astucia 8, Lluvia de Golpes 5, Tormenta de Acero 6, Tormenta de Veneno
12. Ayudas nuevas: `enemy_sigil`, `type_card`/`type_glyph`, `kind_card_rot`, `power_ring`, `falling_card`, `combo_sign`,
`tube` y `jester_cap`, `cloak_ball`, `chest`, `satchel`, `fortune_coin`, `big_card`, `ghost_blade`, `hp_bar`, `skull`,
`chain_link`, `ground_sigil`, `metronome`, `brazier`; rampas `K5` (Combo, bambú, cofre) y `K6` (cadena, sangre, tormenta).

**El botín de la Guerrera** (`warrior_pool_art.py` … `warrior_pool_art_4.py`, 8-11-2026: con ellos están animadas sus 50
cartas). Sin figura: su espada y su escudo (los de `warrior_art.py`) y el resto de su equipo dibujado como una sola
silueta cada uno: su hacha de guerra (`greataxe`), su cuerno (`war_horn`), su guantelete solo (`gauntlet`, sin brazo), su
yelmo cerrado con visera en T y penacho, vacío sobre un poste (`helm`), su coraza en un soporte (`cuirass`, con escamas
que crecen), su martillo (`warhammer`) y una tablilla de hierro encadenada (`iron_tablet`). Su vida es un corazón de
cristal en un engaste dorado (`life_heart`: la parte roja es la vida que tiene, el resto cristal oscuro; grieta = herida).
Un dibujo por mecánica, igual en todas sus cartas: **perder vida** = una gota de su sangre que cae desde arriba (su mano,
fuera del cuadro) y salpica (`blood_drop`, `drip`, `splash`); **Furia** = esa sangre en el arma: runas carmesí y un aura
carmesí que parpadea (`blood_aura`); **Aguante** = el escudo que ya tiene, un contorno azul tenue que respira
(`faint_ward`), y un pulso dorado que sale de la gema del escudo (`gold_pulse`); **Fuerza** = cheurones carmesí que suben
(`rising_chevrons`); **curarse** = cruces verdes que suben (`heal_crosses`, el verde de las curas del juego) y el corazón que
se llena; **escudo** = el rombo azul (`ward_rings`); **robar** = una carta que sube girando; **maná** = el cristal azul;
**inicio/fin de turno** = el reloj de arena que gira; **poder** = el círculo de runas en el suelo. Los sigilos enemigos
giran un número entero de vueltas por bucle (`foe_sigil`). Comunes: Corte Sangriento (bajo una luna roja su sangre cae
en la guarda, las runas se vuelven carmesí y una media luna carmesí raja un sigilo), Embate Firme (tras su escudo el pulso
dorado carga la espada, que embiste un portón de roble; «+» dorados), Escudo de Sangre (tres gotas sobre el escudo en una
cripta, venas carmesí y un rombo grande con borde carmesí), Golpe Doble (dos tajos, abajo y arriba, abollan un peto
enemigo en su soporte), Herida Abierta (dos gotas bajan por el filo hasta una pila de piedra y cada salpicadura es una
carta), Muro de Acero (paveses de hierro brotan del suelo y paran las flechas; el pulso dorado da Fuerza), Postura Firme
(en un acantilado con tormenta el escudo se clava en la roca; con su sangre, un segundo rombo), Tajo Brutal (con su sangre
en la hoja, un tajo carmesí corta el estandarte enemigo, que vuelve a desenrollarse) y Vendaje (una venda se enrolla en su
corazón agrietado y lo sella; el pulso del escudo cura más). Poco comunes: Fortaleza Interior (su corazón en la ventana de
una torre sobre el círculo; la cura cae dentro y las almenas levantan un rombo), Grito de Batalla (su cuerno suena en la
muralla y dos cartas salen del sonido), Grito de Guerra (el grito de su estandarte llega a tres sigilos y cada uno le
devuelve un cristal de maná), Hachazo Temerario (el hacha alzada gotea su sangre y parte un tótem enemigo; sale otro),
Puño de Hierro (el guantelete golpea un bloque marcado; cheurones desde los nudillos), Respiro (campamento: las brasas se
vuelven verdes y llenan el corazón; el escudo apoyado en la espada da un rombo), Rugido (su yelmo en un poste en la arena;
con su sangre la visera se enciende carmesí y ruge: tres cheurones), Sangre Hirviente (un cáliz de su sangre sobre el
círculo; gira el reloj, hierve, se derrama una gota y sube un cheurón del vapor), Sangría (su sangre corre por el canal de
un altar hasta la espada clavada, que se llena de carmesí desde la punta; tres cheurones) y Sed de Batalla (en un
cementerio la espada atraviesa un sigilo y su vida vuelve por la hoja a su corazón). Raras: Conjuro de Combate (en un
círculo de menhires la punta dibuja un anillo de runas y dispara un rayo; rombo en el escudo), Coraza Viva (lo que le falta
al corazón fluye a su coraza y le crecen escamas), Golpe Pesado (en una cantera un golpe lento parte un bloque; la magia
enemiga lo vuelve a juntar), Golpe Total (en un cruce de caminos la espada da una vuelta entera por tres sigilos), Golpe de
Escudo (en un puente con niebla el rombo se pliega en el escudo, que embiste y estalla en azul), Martillo Sísmico (el
martillo golpea el cañón, las grietas corren y la roca brota bajo tres sigilos; el pulso dorado da dos cheurones), Pacto de
Hierro (su sangre en la tablilla, las runas arden, caen las cadenas y sube un cristal de maná), Regeneración (enredaderas
florecen alrededor del corazón en unas ruinas; gira el reloj y cura), Represalia (un rayo enemigo le saca sangre, que se
duplica en la hoja y vuelve como tajo carmesí), Sacrificio (bajo un ventanal rojo el corazón vierte su sangre en la espada,
que vuela contra un sigilo; con Furia sube una carta), Segunda Piel (su corazón en una malla de acero; cuando pierde una
gota la malla da un rombo), Torbellino de Acero (en dunas de noche la espada gira como un disco por tres sigilos; con Furia,
una cruz verde por golpe), Torre (bloques de piedra se apilan en una torre tras el escudo) y Transfusión (el rombo se vacía
como luz azul por un serpentín de vidrio hasta el corazón y se vuelve verde). Épicas y legendarias, a lo grande: Baluarte
(seis escudos de luz se traban alrededor del suyo en un paso nevado), Furia Desatada (entre ruinas en llamas cuatro cortes
y, con Furia, dos más en carmesí), Gran Golpe (la espada alzada llama a una hoja colosal de luz que cae sobre un sigilo),
Gran Muralla (una muralla con torres se alza en ola por la llanura), Ira Carmesí (bajo un sol negro su sangre arde en la
espada; la mitad vuelve en verde), Piel de Acero (se acaba el reloj y el acero líquido cubre su coraza), Bastión (un
castillo entero se alza tras el escudo, ondean las banderas), Berserker (cada gota sobre su yelmo pintado de guerra
enciende la visera y sube un cheurón), Doblar Escudo (sobre un lago helado el reflejo del escudo sale del hielo y el rombo
se duplica), Ejecución (un tajo vacía la barra de vida enemiga, se enciende la calavera y su vida vuelve al corazón),
Escudo Impenetrable (una flecha, una bola de fuego y un hacha se rompen contra la cúpula), Golpe Vampírico (el tajo manda un
enjambre de murciélagos de sangre al corazón, que se llena), Muralla Infranqueable (en una ventisca el rombo se sella en oro
y no se va al girar el reloj) y Voluntad de Hierro (su corazón enjaulado en hierro: las gotas grandes se rompen en los
barrotes y solo pasa una gota pequeña).

**El botín del Mago** (`mage_pool_art.py` … `mage_pool_art_4.py`, 27-11-2026: con ellos están animadas sus 45 cartas).
Sin figura, como sus cartas básicas: cada dibujo es el hechizo. Un dibujo por mecánica, igual en todas: **elemento en un
enemigo** = su glifo sobre el sigilo, uno por carga (Fuego = una llama, Agua = una gota, Tierra = una piedra facetada,
Aire = un remolino; `elem_glyph`, `elem_pips`) en las tintas del juego (`FIRE_INK`, `WATER_INK`, `EARTH_INK`,
`AIR_INK`); **reacción** = los dos glifos se atraen y estallan en el rosa de `REACTION_INK` con un anillo, una estrella y
chispas (`reaction_burst`), y luego su efecto (vapor, barro, tormenta de arena…); **Vacío** (quedarse con 0 de maná) = su
fila de cristales de maná se vacía y despierta un anillo violeta alrededor (`mana_row`, `spend`); **todos los enemigos** =
tres sigilos; escudo, robar y maná como en el resto (rombo azul, carta que sube, cristal azul); **poder** = el círculo de
runas. Escenarios propios: su torre (`wizard_tower`), un cañón de noche (`night_badlands`), un acantilado sobre el mar
(`sea_cliff`), un páramo con viento (`windy_heath`), una cueva que gotea, el santuario arcano (`arcane_hall`) y una
tormenta (`storm_sky`). Comunes (`mage_pool_art.py`, con el vocabulario compartido): Bola de Fuego, Brisa, Chispa, Chispa
Arcana, Gota, Grieta, Lengua de Fuego, Marea, Muro de Roca, Piedra, Ráfaga y Visión del Caos. Poco comunes (`_2`):
Burbuja, Ciclón, Concentración, Hechizo Menor, Llamarada, Muro de Maná, Ola, Piel de Granito y Vapor Hirviente. Raras
(`_3`): Arremetida (tres anillos rúnicos y una lanza de luz que los atraviesa), Avivar (una ráfaga duplica las llamas del
sigilo), Barrera Mágica (paneles de cristal brotan del suelo), Capa de Hierro (su capa de escamas se cierra fila a fila),
Corriente Ascendente (una corriente de aire sube cartas y un cristal), Diluvio (lluvia sobre tres sigilos y, con Vacío,
un torrente en cada uno), Embestida (un carnero espectral carga), Ojo del Huracán (un huracán visto desde arriba lanza una
carta en cada reacción), Rayo, Remolino y Terremoto. Épicas y legendarias (`_4`): Avalancha (cada piedra del sigilo llama
a una roca que baja rodando por la ladera), Catalizador (un cristal rosa marca el sigilo y la reacción estalla dos
veces), Combustión (las llamas se hunden en los sigilos, que explotan uno tras otro; con Vacío, los tres), Corazón Ígneo
(un corazón de fuego late y cada sigilo prende una llama), Furia (un círculo carmesí en el cielo escupe un meteoro),
Archimago (los cuatro elementos giran como una corona; la reacción salta en arcos rosas a los otros sigilos),
Convergencia (cuatro orbes desde cuatro puertas, en orden, y dos reacciones), Descarga (la tormenta de una esfera de cristal
se descarga en un rayo; dos cartas), Escudo Arcano (una cúpula de celdas hexagonales se monta desde el suelo; dos cartas) y
Tormenta (el viento cierra su rombo mientras dos rayos caen sobre el sigilo).

**Cartas neutrales, estados y fichas** (`neutral_art.py`, `status_art.py`, 27-11-2026: con ellas están animadas las 178
cartas del juego). Sin figura: un objeto o un gesto, dibujado entero en cada fotograma, sobre los escenarios de la
Pícara y la Guerrera; el daño cae en el sigilo carmesí, el escudo es el rombo azul y robar, la carta que sube. Neutrales:
Parada (un tajo carmesí muere en una rodela de acero), Puñetazo (un puño vendado golpea el sigilo), Visión (se abre un ojo
en la niebla de una bola de cristal y salen dos cartas), Absorción (un remolino violeta se traga las motas y suelta tres
cartas), Escudo Sólido (un escudo de roble se gira, brilla su hierro y sale una carta), Golpe Férreo (una maza de hierro
cae sobre el sigilo delante de la forja), Guardia Sólida (tres flechas se clavan en un escudo de torre en la muralla),
Impulso (una estela azul cruza el páramo y frena en el rombo), Patada (una bota se levanta del tatami y clava la suela
en el sigilo), Retribución (cada carta del descarte manda una esquirla y el rombo gana un anillo por carta), Fortaleza
(una muralla con almenas sube hilada a hilada y se vuelve a hundir), Golpe Mortal (una calavera carmesí marca el sigilo y
un tajo lo parte en dos) y Poder Oculto (un huevo de piedra se agrieta, se abre sobre un corazón de cristal y suelta
cuatro cartas). Estados y fichas: Daga Oculta (la carta sube del mazo, su marca salta de sigilo en sigilo, se vuelve la
daga y vuela al elegido), Espora (una seta del pantano revienta en esporas verdes que gotean tres gotas de veneno),
Herida (una carta inerte con un tajo que late y sangra despacio) y Moho (el moho cubre su cristal de maná, apaga su luz,
se seca y se deshace; el cristal vuelve a encenderse).

**Cartas y reliquias de combos** (`synergy_art.py`, `synergy_relic_icons.py`, 28-11-2026: las 7 cartas y 7 reliquias de
`Domain/SynergyContent.cs`). Las cartas usan el mismo vocabulario que el botín: Herida que no Cierra (una carta con un tajo
sangra dos gotas en su corazón de cristal y sale una carta; con el aura de Furia la carta da una vuelta dejando gotas y
vuelve a su sitio), Vaivén (un péndulo de runas cuyo peso es Fuego al ir y Agua al volver; cada paso sobre el sigilo
provoca una reacción y una carta, y el sigilo se queda con el elemento que la provocó), Toxina Madura (un frasco grande
vierte una gota madura y cada burbuja del sigilo se parte en dos), Contagio (una gota envenena un sigilo y un zarcillo
verde lleva el veneno al otro), Desenvainar (las cartas saltan del mazo una tras otra; cada Daga Oculta vuela al sigilo y
levanta la siguiente, hasta que una carta normal corta la cadena), Soborno (una moneda pesada con corona sale de su bolsa
contra el sigilo y dos monedas pequeñas vuelven a la bolsa) y Baño de Oro (un crisol vierte oro fundido sobre una carta,
que brilla y sube dorada a la mano; otra carta ocupa su sitio). Las reliquias son iconos de 32×32 como los originales
(un objeto, contorno de tinta, luz arriba a la izquierda, fondo transparente): una sanguijuela con sangre, una fuente de
hierro con un chorro verde, una piedra con espiral y ondas de eco rosas, una funda con tres empuñaduras, un monedero con
monedas, un crisol con una carta dorada y una corona de plata con una sola gema.

**Cartas y reliquias de efectos únicos** (`unique_art.py`, `unique_art_2.py`, `unique_art_3.py`, `unique_art_4.py`,
`unique_relic_icons.py`, `unique_status_icons.py`, 22-12-2026: las 40 cartas y 12 reliquias de `Domain/UniqueContent.cs`). Cada
ilustración cuenta la regla entera en cada vuelta, con el vocabulario de siempre (sigilo = enemigo, corazón = su vida, rombo azul =
escudo, galones = Fuerza, cristal = maná):

- Guerrera: Provocar (el cuerno rompe el plan que flota sobre el sigilo y este embiste el escudo), Ojo por Ojo (un ojo rojo da un
  latigazo; uno dorado se abre y devuelve el mismo), Armadura Hecha Añicos (el escudo estalla y cada esquirla busca un sigilo), Duelo
  a Muerte (una cúpula de luz donde mueren las flechas de los demás), Deuda de Sangre (una gota firma un contrato y saltan tres
  cristales), Forjar en Combate (tres martillazos, un cristal en cada uno), Verdugo Impaciente (el hacha cae y el ojo del sigilo
  contesta), Lección de Dolor (el tajo del corazón sube a la espada), Estandarte Clavado (las flechas se quedan en la tela) y Sin
  Armadura (el rombo azul se quiebra en cuchillas rojas).
- Mago: Cometa Lejano (dos relojes se apagan mientras se acerca una estrella), Runa Trampa, Envolverse en Llamas (una capa vacía que
  arde), Cadena Arcana (el golpe corre por los eslabones), Bolsillo Dimensional (un remolino guarda el abanico y lo devuelve),
  Desbordar (un cristal lanza cuatro ondas, una por elemento), Familiar de Ceniza (un pájaro de ceniza con brasas dentro),
  Intercambio Astral (la vida y el vacío se cruzan por un ocho de estrellas), Volver Atrás (un reloj al revés; las gotas suben al
  corazón) y Libro de Monstruos (la tinta del ataque cae en la página y sale hecha carta). Las cartas aprendidas usan esta última.
- Pícara: Mano Izquierda, Carta Trampa (la carta se abre en un cepo), Cambiazo (dos escudos como en el trile), Farol, Manos Largas (un
  guante con cuerda se lleva los galones), Hacerse la Muerta (la mirada del sigilo barre una capa sobre una losa), Desvalijar,
  Número Trece (trece marcas en una esfera), Huella Fantasma (la silueta cian de la carta repite el golpe) e Identidad Falsa (la
  máscara gira y las cartas cambian de color).
- Neutrales: Último Cartucho, Talismán Cosido, Semilla Dormida (cinco anillos y una flor dorada), Golpe Justo (la barra llega a 0
  exacto y los cristales se encienden), Dado del Destino, Tregua (dos espadas y una bandera en la nieve; el ojo se duerme), Comodín
  (el gorro sobre una carta que cambia de cara), Herencia Maldita, Carta de Despedida (el sobre lacrado sale volando) y Turno Robado
  (un reloj de arena que se da la vuelta antes de tiempo).

Las reliquias siguen el patrón de las de combos (32×32); la Máscara Partida tiene además tres versiones enteras, una por clase. Los
estados nuevos llevan iconos propios de 14×14 en `Ui/icons.png`.

**Ultra combo, cadenas y victorias** (`combo_art.py` .. `combo_art_4.py`, `combo_relic_icons.py`, `combo_status_icons.py`, 23-12-2026:
las 38 cartas, 8 cartas de combate y 15 reliquias de `Domain/ComboContent.cs`). Mismo vocabulario, con cuatro añadidos: **la
estrella de cinco puntas es un deseo** (las tres cartas de la cadena enseñan arriba las tres estrellas y cuántas van encendidas),
**el disco de piedra con runa es un Sello**, **la moneda enseña una estrella (cara) o una calavera (cruz)** y **ganar el combate es luz
dorada que llena la escena** (la puerta que se abre, el sol, el pilar). Las piezas comunes están en `combo_art.py` (`burst`, `ring`),
`combo_art_3.py` (`face_coin`, `suit_card`) y `combo_art_4.py` (`wish_star`, `seal`); úsalas para cartas nuevas de estas familias.

**Estrategias** (`strategy_art.py` .. `strategy_art_5.py`, `strategy_relic_icons.py`, `strategy_status_icons.py`, 23-12-2026: las 65
cartas y 30 reliquias de `Domain/StrategyContent.cs`). Cada estrategia tiene su objeto, siempre igual, para reconocerla en la mano:

- **Grimorio:** pergamino con una línea ondulada por tinta (`sheet`, `writing`); la tinta oscura, nunca aclarada por la luz, para que se lea.
- **Relojería:** reloj de aro dorado (`clock`) y hoja de calendario con banda roja (`leaf`); una Cita es una gema o una chincheta.
- **Invierno:** un congelado es su sigilo dentro de un bloque de hielo que se ve por dentro (`ice_block`); romper es `shatter_panes`.
- **Magia Salvaje:** remolino de cuatro colores y signos que no paran (`wild_sign`). **Números Rojos:** el maná que se debe es el
  mismo cristal en carmesí, y su hueco si aún no se debe (`red_drop`); los números van en `digits` (3×5).
- **Arsenal:** `lance`, `headsman`, `flail` y `reaper`, colocadas por ejes locales (`axes`). **Martirio:** una Herida es siempre la carta
  carmesí con el corte abierto (`wound`); cosida, con puntadas de oro. **Carga:** bola de luz dorada con dos bandas (`charge`).
- **Legión:** un Soldado es un yelmo sobre un escudo con su lanza, en azul espectral y sin cuerpo debajo (`soldado`).
- **Falsificadora:** la copia falsa tiene el borde a trozos, la tinta apagada y gotea (`card(false=1)`).
- **La Bestia:** nunca se ve entera: pelaje negro violáceo, marfil y ojo rojo con pupila dorada (`FUR`, `IVORY`, `beast_eye`).

**Para romper el juego** (`breaker_art.py` .. `breaker_art_6.py`, `breaker_relic_icons.py`, `breaker_status_icons.py`, 26-12-2026: las 77 cartas y
33 reliquias de `Domain/BreakerContent.cs`). Los mismos objetos de cada estrategia (la carta falsa, el Soldado, la Carga, el hielo, la Herida, el
reloj) y estos nuevos:

- **El Multi:** una × gruesa de oro con el corazón carmesí (`times`), con su número al lado (`multi`); crece cuando él crece y es gris si no cuenta.
- **Lo que se duplica** se ve dos veces: el cristal se parte en dos, cada soldado saca otro de detrás, cada signo se vuelve dos. Los números, en `number`.
- **Lo que crece toda la partida** enseña sus edades: las muñecas en fila, el cachorro con la sombra del lobo que será (`wolf`, tres pelajes), las estrellas
  sobre la carta (`gold_star`). **Lo que se crea** sale de algo: la prensa, el crisol, el círculo, la máquina.
- **Suerte:** trébol (`clover`), ruleta y dado (`big_dice`), siempre en verde y oro. **Titán:** el corazón de cristal cada vez más grande.
- **Los estados malos** llevan un signo fijo (`ill`): gota verde (Veneno), llama, espada violeta partida (Débil) y escudo rojo roto (Vulnerable).
- **Capitán:** el yelmo y el escudo del Soldado en oro, con penacho carmesí y capa (`captain`); el General lleva corona (solo en su icono).

---

### 3.1 Personajes, enemigos y sus animaciones: método y diseño obligatorios
> **Desde el 30-11-2026 los personajes se hacen con PixelLab: `docs/pixellab-workflow.md`.** Esta sección describe el
> método anterior, que sigue siendo la fuente de las hojas originales de los héroes y de los enemigos existentes.

> **Regla del usuario (30-10-2026):** «que a fuerzas sea así […] quiero que sea este para todas las animaciones y el
> diseño de personajes y enemigos». El método con el que se hizo El Mago (`Tools/VfxLab/mage_hero.html`) es el
> **único** permitido para cualquier personaje, enemigo, jefe o figura animada, y su diseño es el del juego.
> Antes ya había dicho: «no uses eso porque se ve muy mal […] ya lo había aclarado muchas veces que funciona mal esa
> técnica» (la técnica por piezas, prohibida abajo).

**Referencia:** `Tools/VfxLab/mage_hero.html`. Ábrelo en el navegador: el Mago animado (reposo, ataque, guardia, daño,
habilidad, muerte), con su halo y cada fotograma a tamaño de combate. Ese mismo archivo es la fuente de las hojas del
juego (`Assets/Resources/Game/Heroes/mage*`).

#### Prohibido (técnica por piezas, sin excepciones)

- Unir partes sueltas: cápsulas o tubos por extremidad, IK de brazos o piernas, polígonos por pieza, barridos de
  miembros apilados, *rigs* con articulaciones o cadenas rígidas.
- **«Masa + brazo y arma encima»**: un brazo como tubo del hombro a la mano y un arma rígida dibujados encima del
  cuerpo, con su propio contorno. Así estaba el primer Mago de este método y la hoja actual de la Pícara
  (`rogue_hero_art.py`); el usuario lo rechazó el 30-10-2026.
- Animar moviendo o girando partes por separado, o interpolando ángulos de brazos y armas entre poses.
- Copiar la figura de la carta Esquiva (`rogue_art.figure_parts`, un polígono por extremidad).
- Volver a proponer la técnica por piezas en cualquier forma, ni «solo para el brazo».

Historial de rechazos: La Guerrera (dos veces), primer sprite de la Pícara (cápsulas + IK, 27-10-2026), Pícara y Mago
con brazo y arma encima (30-10-2026).

#### El método: dibujar con código en una página HTML, una figura completa por fotograma

Todo es un programa en JavaScript dentro de una página HTML (`<script id="mage-art">` en `mage_hero.html`); no hay
dibujos a mano ni piezas montadas.

1. **Mapa de zonas de la figura entera** (`figure(p)`). En cada fotograma se recorren los 96×96 píxeles y se decide a
   qué parte pertenece cada uno, fila a fila según su altura sobre el suelo: sombrero (se estrecha hacia la punta, que
   se dobla y se mece), ala, cabeza redonda, cara, pelo, esclavina, torso, faja, túnica (se ensancha y su bajo sigue a
   los pies), botas, capa detrás. Las extremidades y lo que sostiene son **zonas del mismo mapa**: la manga se calcula
   como un paño que cuelga de la esclavina (borde de arriba recto, el de abajo cayendo en campana hacia el puño), la
   mano cierra sobre el bastón y el bastón con su cuna y su cristal también es zona del mapa. Todo queda conectado en
   una sola silueta (lo que quedara suelto se descarta).
2. **Pintado** (`paint`). Cada zona con su rampa de color (oscuro → claro), luz desde arriba a la izquierda, tramado
   Bayer entre tonos, **un único contorno** oscuro de 1 px alrededor de toda la figura, luz de borde cian en los bordes
   de delante y de arriba y violeta detrás, sombra de la manga sobre el cuerpo, ribetes dorados, runas.
3. **Dos capas**: pintura (se lee sola) + luz emisiva solo en lo mágico (cristal, ojos, gema, runas). El halo del juego
   es esa luz difuminada y sumada (no hay bloom).
4. **Cada fotograma tiene su pose completa escrita en una tabla** (`POSES`: posición, agacharse, inclinarse, cabeceo,
   dónde está la mano, ángulo del bastón, brillo del cristal, viento de la tela…). La figura se dibuja entera desde
   cero en cada fotograma; al reproducir no se interpola nada ni se gira ninguna pieza. El reposo respira y mueve la
   tela como deformación de toda la figura.
5. **Efectos por fotograma** con el vocabulario de las cartas (estrellas de 4 puntas, motas, chispas, líneas de
   velocidad, imágenes residuales, orbe y rayo, cúpula de hexágonos, círculo rúnico), anticipación → impacto →
   disipación.
6. **Exportación con el mismo código**: `Tools/VfxLab/mage_hero_html.py` ejecuta el script de la página con Node y
   `export_hero_art.py` hace las hojas (×1 y ×2), el halo, el JSON con eventos y la validación (cada fotograma, con su
   arma, es **una sola región conectada**; las acciones terminan en el fotograma 0 del reposo). La página y el juego no
   pueden quedar distintos.

#### El diseño de personajes y enemigos

- **Celda nativa de 96×96** (jefes y élites pueden usar una mayor), suelas en la fila 93; los héroes miran a la
  derecha y los enemigos hacia el héroe. Hoja ×2 para combate.
- **Proporciones chibi**: cabeza grande (unos 15 px en una figura de ~80), cuerpo compacto, silueta clara que se lee a
  tamaño de combate.
- **Silueta oscura** en rampas frías (night, vio, teal o el azul del Mago) con luz arriba a la izquierda, un único
  contorno `#07050c`, luz de borde cian `#58dcff` delante y arriba y violeta `#3a2163` detrás.
- **Cara en sombra con ojos que brillan** (cian en los héroes; cada enemigo con su color de acento).
- **Un acento propio por personaje** en rampa de 4–5 pasos (Mago: túnica azul, faja violeta y ribetes dorados; Pícara:
  violeta; enemigos: veneno verde, fuego naranja, hielo…) y pocos detalles dorados.
- **Solo lo mágico emite luz** (ojos, cristales, runas, gemas, hechizos).
- **Animación a 12 fps**: reposo de 24 fotogramas (2 s) en bucle sin costura; acciones cortas (ataque ~10, guardia ~9,
  daño ~7, habilidad ~12) que vuelven al fotograma 0 del reposo; muerte (~17) que se queda en su último fotograma;
  eventos de golpe y lanzamiento en el JSON; halo aditivo.
- **Cada acción usa el vocabulario de sus cartas o de sus movimientos** (Mago: Proyectil Arcano, Égida, círculo
  rúnico; Pícara: Puñalada, Esquiva, Finta; enemigos: sus golpes y hechizos con el mismo lenguaje de efectos).

#### Cómo hacer un personaje o enemigo nuevo

1. Copiar `mage_hero.html` como plantilla y cambiar el mapa de zonas (`figure`), el pintado y las tablas de poses.
2. Abrirlo en el navegador y mirarlo fotograma a fotograma.
3. **Hacer primero una pose de prueba** (la página publicada vale) y después acabar siempre la hoja entera sin pararse a
   esperar el visto bueno (usuario, 28-11-2026: «siempre acábalos»).
4. Exportar con un adaptador como `mage_hero_html.py` (Node) desde `export_hero_art.py`, y pruebas como
   `MageHeroArtTests`. **Enemigos:** una página por enemigo en `Tools/VfxLab/enemies/<id de hoja>.html` (plantilla:
   `wraith.html`, con `<script id="<id>-art">`) y `python Tools/VfxLab/export_enemy_art.py --enemy <id>`, que escribe
   `<id>_sheet.png`, `<id>_halo.png` y `<id>_sheet.json` en el formato de hoja de enemigo que ya lee el juego; pruebas
   como `WraithArtTests`.

#### Fotograma a fotograma de verdad: brazos y mangas sin pinta de pieza (regla del usuario, 12-11-2026)

Al ver la primera prueba del Espectro: «el brazo sí parece como pieza movible […] quiero evitar que parezcan como muñecos
con piezas movibles, me gustaría más frame por frame». La manga era una banda recta del hombro a la mano que giraba
alrededor del hombro: aunque fuera parte del mapa de zonas, se leía como una pieza de muñeco. Desde entonces:

- **Cada fotograma escribe la forma de cada brazo**, no un ángulo: la manga es un lomo curvo (cuatro puntos por
  fotograma) con su grosor en el hombro, en medio y en la campana, la tela que cuelga del lado de abajo y el **arrastre**
  de la campana (`fa`/`ba` en `POSES`: `p`, `w`, `sag`, `drag`). Se dibuja como discos a lo largo del lomo, sin barra
  recta ni pivote visible: la manga sale del cuerpo sin junta.
- **Cada dedo se escribe por fotograma** (ángulo, gancho y largo propios; `f`): la mano cambia de forma de un fotograma
  a otro (se cierra al cargar, se abre en abanico al golpear, se curva después), no es un abanico rígido que gira.
- **Principios de animación a mano:** anticipación, fotograma de barrido (*smear*: la manga se estira y adelgaza a lo
  largo del golpe con los dedos detrás), impacto, y tela que llega tarde, se pasa y se asienta (*overlap* /
  *follow-through*). Cuando la tela se queda atrás asoma la muñeca de hueso entre la campana y la mano.
- En el reposo, el brazo no se mueve en bloque: la campana se retrasa respecto al cuerpo con saltos enteros y un dedo se
  flexiona de vez en cuando.
- Vale para todo personaje y enemigo nuevo (y para lo que lleven en la mano: armas, bastones, colas, alas).

#### Lecciones de la revisión del Espectro (12-11-2026)

Lo que salió mal en los primeros renders y cómo se corrigió; revisarlo antes de dar por buena cualquier figura nueva.

- **Lo pequeño que cuelga tiene que leerse a ×2.** El grillete con su cadena en la muñeca parecía un palo o un bastón;
  la cadena cruzada en el pecho ensuciaba. Se quitaron: a este tamaño basta un detalle con identidad (la llama del alma).
- **Garras finas y separadas.** Dedos gruesos con hueso claro se fundían en un guante blanco. Ahora cada dedo es un trazo
  fino (radio de 0,85 a 0,3), hueso más oscuro con luz solo en la punta, y la punta se fuerza 4-conectada.
- **Una manga del mismo color que el cuerpo desaparece.** Rampa propia algo más clara, pliegue de arriba iluminado, borde
  de abajo oscuro y línea de tinta donde cruza el cuerpo, pero no en el hombro: ahí se vería una junta.
- **Nada de transparencia tramada a bajo alfa encima de la pintura.** El ectoplasma del bajo salió como una línea
  punteada. Se pinta con una rampa continua (tela → ectoplasma), como los jirones.
- **La cara se queda limpia.** La luz rebotada abajo del vacío parecía una boca sonriente, y las motas que la capucha
  aspira dibujaban una sonrisa dentro. El vacío es negro con los ojos; los efectos no se pintan dentro de la cara.
- **Los efectos no tapan la cara ni parecen interfaz.** El destello del Lamento centrado en la cara la ocultaba; va en el
  borde delantero de la capucha. Los anillos alrededor del pecho parecían una mira: en el cuerpo, estrellas y chispas.
- **La luz de lo que está detrás no atraviesa la figura.** La capa de luz es aditiva: antes de pintar se borra la luz que
  quede bajo la silueta (las medialunas detrás de la capucha se transparentaban).
- **Sin contornos fantasma de la pose anterior.** La imagen residual dibujada como contorno parecía garabatos; el barrido
  (*smear*) y las líneas de velocidad bastan.
- **La disolución no es una línea recta.** Con solo el tramado salía una raya; el borde se ondula a dos frecuencias más el
  tramado, solo brillan los píxeles del borde de verdad, y las motas nacen en un fotograma y suben en los siguientes (no
  aparecen al azar en cada uno).
- **Conectividad.** Las puntas de 1 px (capucha, garras) se soltaban: grosor mínimo de 0,62 y trazos 4-conectados. La
  comprobación de «una sola masa» se siembra desde un píxel del centro del cuerpo, no desde toda la capa: una mota
  arrancada del bajo cuenta como suelta. Los jirones muy doblados se rompían en puntos: cada fila se compara con el tramo
  hasta la siguiente.
- **Cuando la tela se queda atrás, la mano no se separa:** asoma una muñeca de hueso desde dentro de la campana.
- **Tamaño y celda.** La primera versión (~70 px de alto) se veía pequeña junto a los héroes: escala del cuerpo `Z = 1.1`
  para quedar a la altura del Mago. Las chispas, las medialunas y las ondas de un enemigo que se lanza llegaban al borde de
  96 px: celda de 128×96 con sitio delante, y el círculo de runas a dos filas del borde de abajo.

**Estado (31-10-2026):** El Mago y la Guerrera, hechos con este método y en el juego (`mage_hero.html`,
`warrior_hero.html`). **El Mercader** (vendedor de la tienda, 04-11-2026): `Tools/VfxLab/merchant.html` +
`export_merchant_art.py` → `Resources/Game/Shop/merchant*`; animado el mismo día («anima al vendedor, está muy
estático»): reposo de 24 fotogramas (respira, el farol se balancea, bufanda y pluma con la corriente, parpadeo), hablar
(12, en bucle), saludar quitándose el sombrero, dar las gracias con una reverencia, negar con el dedo y moneda (lanza y
atrapa una moneda cuando la tienda está tranquila; **Don Sobre**, el de la Casa de Sobres, 27-12-2026: `pack_seller.py`, un sobre vivo que se dibuja entero en cada fotograma y al hablar despega la solapa). Cada fotograma es una pose completa; todas las reacciones empiezan y
terminan en el fotograma 1 del reposo (la pose aprobada) y el exportador lo comprueba píxel a píxel. El farol cuelga
recto y se mueve en píxeles enteros aunque el cuerpo se incline. **El Brujo** (sala de mejoras, 04-11-2026):
`Tools/VfxLab/warlock.html` + `export_warlock_art.py` → `Resources/Game/Warlock/warlock*`; capucha ciruela con la punta
caída y un cascabel de oro, cara en sombra con ojos verdes y nariz ganchuda, barba con anillo, manto de musgo, túnica con
runas, frasco verde y bastón nudoso (lo sostiene la mano lejana, que es parte de la misma silueta) con una jaula de raíces
y una llama fantasma verde. Reposo 24, hablar 12, saludar (llamita en la palma), conjurar 18 (alza el bastón; el destello
del fotograma 8 es el evento `cast` que la sala usa para lanzar el rayo), negar y pensar (se acaricia la barba). El
exportador mide los pies con las babuchas y el bajo, no con el bastón. Se enseñó la pose de prueba al usuario antes de la
hoja. **La Alquimista** (sala de fusiones, 28-11-2026): `Tools/VfxLab/alchemist.html` + `export_alchemist_art.py` →
`Resources/Game/Alchemist/alchemist*`; turbante verde azulado con gafas de latón y un nudo cuya cola cuelga atrás, trenza
ciruela, cara en sombra con ojos rosados, abrigo índigo de cuello alto, mandil de cuero con bolsillo, cinturón con hebilla y
frasco, botas; la manga es un lomo curvo escrito por pose (hombro → codo → mano, con sus anchos y la tela que cuelga bajo el
antebrazo) y la mano sujeta por el cuello un matraz de brebaje rosa (su acento, el rosa de las reacciones), que se mantiene a
nivel cuando el matraz se inclina. Mismas seis animaciones que El Brujo; fusionar 18 (dos motas, cian y violeta, caen al
matraz, lo alza sobre la cabeza y estalla en el fotograma 9, el evento `cast`). Su alambique se dibuja con código
(`AlchemistAlembic`). Pose de prueba revisada antes de exportar la hoja entera. **El Espectro** (12-11-2026, el primer enemigo): `Tools/VfxLab/enemies/wraith.html` +
`export_enemy_art.py` → `Resources/Game/Enemies/wraith_sheet|halo.png` y `wraith_sheet.json` (sustituye a la hoja vieja de
la versión Python). Capucha con la punta doblada hacia atrás, vacío con ojos de ectoplasma, esclavina rasgada, capa que se
deshace en siete jirones que gotean, llama del alma en el pecho, mangas de campana y garras de hueso; mira al héroe (borde
cian delante, violeta detrás) y flota. Celda 128×96 (necesita sitio delante para la estocada y el lamento), sombra en la
fila 93. Reposo 24, ataque 10 (Zarpazo Espectral, golpe en el 4), daño 7, habilidad 12 (Lamento, en el 6), muerte 17
que se disuelve y acaba vacía. El usuario aprobó el diseño con la pose de prueba y pidió los brazos fotograma a fotograma
(arriba). **La Babosa Ácida** (12-11-2026): `Tools/VfxLab/enemies/slime.html` → `slime_sheet|halo.png`; gel oscuro en rampa
teal con un núcleo de ácido verde lima que late, un yelmo oxidado (bacinete con la punta hacia atrás y un agujero comido por
el ácido) hundido en la coronilla, con los ojos en la rendija de la visera y ácido que rezuma por ella. Sin brazos: en cada
fotograma se escribe la forma de todo el gel (lomo, anchos, pie, estela y salpicadura). Golpe Viscoso (se aplasta, salta, se
vuelca como una ola con el yelmo en la cresta, se despanzurra), Escupitajo Ácido (el núcleo sube por la garganta y el
glóbulo sale por la visera), Corroer (hierve, aliento de vapor ácido y costra de espuma), daño y muerte que se derrite en un
charco que hierve hasta desaparecer. **El Gusano de Tumba** (`worm.html`): sale de un montículo de tierra con una lápida
detrás (todo en el mismo mapa), cuerpo anillado de carne pálida con el vientre de placas, la cabeza envuelta en una mortaja
raída (punta doblada atrás y tres tiras que llegan tarde) con la cara en sombra, ojos de bilis amarilla y boca de lamprea con
dientes de hueso; cada fotograma escribe el lomo, los anchos, hacia dónde mira la cabeza y cuánto abre la boca. Mordida
Pútrida, Enterrarse (`burrow`: se zambulle, el montículo se agita y sale cubierto de tierra), Bilis (un trago le sube por el
cuerpo y vomita un chorro en arco que humea en el suelo), daño y muerte (se desploma y la tumba se deshace en polvo).
**El Ojo Vigilante** (`eye.html`, celda 144×96 por el rayo): una celada de hierro con cola y un remate, ribetes dorados, la
visera se abre como un párpado sobre un único ojo magenta con pupila de rendija; cinco tentáculos de carne oscura con su
forma escrita en cada fotograma (giro, curva, largo y arrastre de la punta). Rayo Ocular, Mirada Fija/Pavor (ondas de la
mirada), daño (chispas de acero) y muerte (el ojo revienta, la celada cae, rebota y se deshace). **El Cráneo Ígneo**
(`skull.html`): cráneo dentro de un yelmo roto con cuernos, cuencas en sombra con brasas, mandíbula con su apertura escrita
en cada fotograma y una melena de fuego sin contorno (rampa de la Chispa Ígnea) cuyas lenguas se calculan de nuevo en cada
fotograma, detrás de la figura. Llamarada (toma aire, cono de fuego, humo entre los dientes), Avivar (ruge, la melena crece,
ascuas en espiral), daño y muerte (el fuego se apaga en humo, cae, rebota y se consume en ascuas). **Lote del 27-11-2026**,
sobre el kit compartido `Tools/VfxLab/enemies/kit.js` (rasterizado Bayer, contorno, luz de borde, lomos curvos con anchos,
trazos, regiones, disolución, efectos y la API de fotogramas; el exportador lo antepone al script de la página; `page.js` y
`page.css` son el visor común): **el Murciélago Vampiro** (`bat.html`, celda 152×104): cuerpo de pelo con gola, cabeza
grande con orejas, hocico con colmillos y ojos de sangre; cada ala escribe en su fotograma el brazo, la muñeca, tres dedos
(ángulo, largo, gancho), el pulgar y la membrana festoneada entre ellos; reposo de tres aletazos (ocho dibujos por aletazo),
Mordisco Vampírico (dos mordiscos, 4 y 6), Chillido (arcos de sonido), daño y muerte boca arriba. **La Seta Explosiva**
(`bomb.html`): sombrero abombado con verrugas, láminas, pie que se aplasta y se estira con la cara en su sombra y mecha con
chispa; Salto, Nube de Esporas, ¡Explosión! (terminal: revienta en el 5 y acaba vacía), daño y muerte que se marchita.
**El Gólem de Musgo** (`golem.html`): torso de roca, cabeza hundida entre dos hombros de peña, visera con ojos, runa verde
en el pecho, musgo con hebras; brazos como lomos con hombro, antebrazo y puño escritos por fotograma; Puñetazo de Roca,
Muralla (golpea el suelo y brotan losas), daño y muerte que se desmorona. **El Acólito de Ceniza** (`acolyte.html`):
capucha puntiaguda con máscara de porcelana, túnica de ceniza con estola y bordado de brasas, manga y cadena con incensario
(la cadena se curva y arrastra en cada fotograma; detrás de la espalda solo se ve donde no hay nada delante); Incensario,
Bendición de Ceniza (círculo de brasas), daño y muerte de rodillas en ceniza. **El Diablillo** (`imp.html`): cabeza
grande con cuernos y sonrisa, alas, brazos con garras, piernas y cola con pala escritas por fotograma; Zarpazos (3, 5 y 7),
Bola de Fuego (revienta en el 7), Burla, daño y muerte. **El Mímico** (`mimic.html`): arcón cuya tapa es la mandíbula,
dientes en los dos bordes, ojos dentro de la boca y lengua; Dentellada, Lengüetazo (3, 5 y 7), Fingir, daño y muerte. **Élites y jefes originales (27-11-2026)**, también sobre el kit: **el Verdugo** (`executioner.html`,
celda 184×124): capucha roja con los ojos en sus agujeros, torso desnudo, mandil de cuero y un hacha a dos manos que va
donde la dejan los puños; Hachazo y Decapitar con barridos de la hoja (Decapitar muerde el suelo), Afilar (piedra y
chispas), Sentencia, daño y muerte de rodillas sobre el hacha. **La Bruja del Pantano** (`hag.html`): sombrero de pico
doblado, nariz ganchuda, chal, faldas raídas, bastón nudoso con calavera y caldero a los pies; Rayo de Ciénaga, Muñeco Vudú
(tres pinchazos con una aguja de hueso), Caldero Burbujeante, Maleficio (círculo de runas), daño y muerte hundida en sus
faldas. **La Gárgola** (`gargoyle.html`): demonio de piedra agazapado, alas con muñeca y dedos escritos por fotograma, ámbar
en las grietas; Zarpazo de Piedra, Picado (vuela y cae tres veces), Petrificar (se envuelve en las alas y se vuelve piedra
gris), Despertar, daño y muerte en escombros. **El Minotauro** (`minotaur.html`): cabeza de toro con aro, joroba,
taparrabos y pezuñas; Pisotón (onda y polvo), Embestida (cada zancada del galope dibujada), Escarbar, Furia, daño y muerte
sobre los puños. **El Escorpión Rey** (`scorpion.html`): caparazón con corona de oro, ocho patas, pinzas que se abren en
cada fotograma y cola arqueada; Pinzas (dos mordiscos), Aguijonazo, Toxina (chorro de veneno), Caparazón, daño y muerte con
las patas dobladas. **La Reina Micélida** (`mycelid.html`): sombrero carmesí con manchas que brillan, velo de encaje y
brazos de dedos de raíz; Raíces Estranguladoras (brotan del suelo bajo el héroe), Lluvia de Esporas, Brote de Moho (anillo
y setitas), daño y muerte que se marchita. **La Tejedora** (`weaver.html`, celda 224×124): abdomen con marca carmesí, ocho
ojos, colmillos y ocho patas con cadera, rodilla alta y punta por fotograma; Colmillo, Banquete (tres mordiscos), Hilos
Pegajosos, Capullo de Seda, daño y muerte con las patas encogidas. **El Caballero Hueco** (`knight.html`): armadura vacía
con yelmo cerrado y penacho, sobrevesta carmesí rota y brasas en la rendija y las juntas; Tajo del Verdugo, Doble tajo
(hacia arriba y de vuelta hacia abajo), Danza de espadas (saluda y apunta; las espadas flotantes las mueve el juego),
Llamar al acero (clava la espada, anillo de fuego), daño y muerte de rodillas sobre la espada. **Ampliación del piso 1,
normales y esbirros (27-11-2026)**, sobre el kit y desde la pose de prueba que ya se había enseñado: **la Rata de
Cripta** (`rat.html`): Mordisco de Manada (salta con la boca abierta), Chillido (se alza sobre las patas de atrás) y
Aparición (sale por una grieta del suelo con el hocico por delante cuando la llama el Rey Rata); **la Larva**
(`larva.html`): Roer, Endurecerse (la savia le inunda las venas) y Aparición (sale retorciéndose del suelo); **la Víbora**
(`viper.html`): Colmillo Venenoso (recoge el cuello en S y lo suelta), Acechar (sisea pegada a sus vueltas) y Aparición;
**el Cieno Menor** (`ooze_small.html`): Mordisco Viscoso con seudópodo, Hervir y Aparición (un charco que se recoge en un
montículo); **el Cieno Mayor** (`ooze.html`): Engullir, Gelificarse y ¡Dividirse! (una cintura lo corta en dos, revienta
en el fotograma 8 y acaba vacío: `split` es terminal); **el Escarabajo Acorazado** (`beetle.html`): Cornada, Embestida
Acorazada (cada zancada de la carga) y Enroscarse; **el Erizo de Hueso** (`bonehog.html`): Rodar (hecho una bola), Lluvia
de Púas (tres andanadas de dardos de hueso) y Erizarse; **la Madre Larva** (`broodmother.html`): Escupitajo Pegajoso (un
pegote de savia que vuela y revienta), Puesta (le sale un huevo por la punta del abdomen) y Alimentar; **el Cuervo
Carroñero** (`crow.html`): Picoteo (dos picotazos), Picotazo al Ojo (despega y se cierne) y Graznido; y **el Sapo Glotón**
(`toad.html`): Panzazo (salta y cae de barriga), Lengüetazo, Tragar (la lengua atrapa una carta y los ojos se le hunden
para tragarla) y Croar. Todos con daño y una muerte que se deshace desde el suelo; los esbirros conservan su clip
`spawn`, que empieza con la figura saliendo del suelo (el corte del suelo la recorta) y acaba en el fotograma 0 del
reposo. El kit suma `arcs` (chillidos, graznidos), `bite` (dos medialunas que se cierran), `drops` (sangre, savia, gel) y
`hole` (la grieta de la que sale un esbirro). **Élites y jefes del piso 1 (27-11-2026)**: **el Rey Rata** (`ratking.html`):
Mordisco Real, Latigazo de Colas (el nudo de colas le pasa por encima del lomo y restalla tres veces; cada fotograma escribe
dónde está el nudo y dónde caen las puntas), Llamar a la Plaga (golpea el suelo con el cetro y se abren ojos rojos) y
Festín de la Corte; **el Coloso de la Forja** (`colossus.html`): Pisada de Hierro, Martillo Pilón (se echa el martillo al
hombro con la caldera al blanco y lo clava en el suelo), Avivar la Caldera, Aturdido (la caldera casi se apaga, estrellas) y
Rugido de la Forja; **el Duelista Espectral** (`duelist.html`): Estocada, Finta y Réplica, Flecha (corre con la hoja tendida,
cada zancada dibujada) y En Guardia (saludo con la empuñadura); **el Gran Inquisidor** (`inquisitor.html`): Veredicto (tres
golpes de incensario con la cadena detrás), Juicio (un sello le arranca el escudo al héroe y vuela al libro), Hoguera (una
columna de fuego bajo el héroe), Confiscación (cierra el libro de golpe) y Edicto; **la Sierpe Mudapiel** (`serpent.html`):
Colmillos, Coletazo (la cola le pasa por encima y restalla tres veces), Constricción (la cola corre por el suelo y se enrosca
al héroe), Muda (revienta fuera de la piel vieja) y Llamar a la Nidada; **el Sepulturero** (`gravedigger.html`): Palazo,
Réquiem (palazo y estocada con la pala), Cavar (dos paladas de tierra por encima del hombro), Duelo y Aturdido; y **la
Plañidera** (`mourner.html`): Réquiem (dos zarpazos), Alarido (dos gritos), Llanto Final, Lamento y Aparición (sale de la tumba
cuando la desentierra su hermano). Los jefes conservan `boss` (y `elite` el Rey Rata, el Coloso y el Duelista). Lección: una
cabeza que se alza con el pose (`hd` hacia arriba) se despega del cuello si la figura no lo tiene; el Sepulturero lleva un
cuello flaco en el mapa y el Inquisidor no alza la cabeza más de un píxel. Los jirones del bajo de la Plañidera que la onda
deja sueltos se recortan al dibujar el vestido (son parte del deshilachado, no una pieza perdida). Una página que solo
tiene la pose de prueba lleva `<meta name="draft">` y el exportador no la escribe. **El piso 2 entero (27-11-2026)**,
desde las poses de prueba que se enseñaron al usuario: **el Centinela Rúnico** (`sentinel.html`: torso de sillares con la
runa del pecho, brazos de piedra con las runas a lo largo; Mazo Rúnico con los dos puños contra el suelo, Estallido Rúnico,
Runa de Guarda dibujada en el aire), **el Fanático del Abismo** (`zealot.html`: Daga Ritual, Tajo de Sangre, Rito Oscuro;
sale de una grieta del abismo y se hunde en ella al morir), **la Sombra Rencorosa** (`shade.html`, flota: Garra Umbría,
Desgarrar con un brazo y luego el otro, Rencor Creciente con el corazón que late), **la Sanguijuela Gigante**
(`leech.html`: Ventosa, Drenar con la sangre que le corre hasta la cola, Coágulo con la piel encostrada), **el Trol de
Cloaca** (`troll.html`: Garrotazo, Doble Zarpazo, Lamer Heridas), **el Ilusionista** (`illusionist.html`: Rayo Prismático,
Destello Cegador, Dividirse dejando atrás su imagen, Brillo Hipnótico), **la Ilusión** (`illusion.html`: su copia lavanda
con franjas que se desplazan como una imagen que falla), **el Esqueleto Alzado** (`skeleton.html`: Tajo Oxidado, Golpe de
Escudo con la rodela por delante, Venganza; sale del suelo arañando y se desploma en un montón de huesos), **la Esquirla de
Espejo** (`shard.html`, flota y gira: Destello Cortante, Refractar), **el Paladín Caído** (`paladin.html`: Martillo del
Juicio, Condenar, Furia Impía con tres golpes, Juramento Roto, Escudo de Fe con el escudo por delante; muere hincado sobre
el martillo), **la Condesa Carmesí** (`countess.html`: Beso Carmesí, Corte Sangrante, Mordisco Carmesí con los colmillos,
Hambre Eterna con la capa abierta como alas, Velo de Niebla), **el Sumo Sacerdote del Abismo** (`highpriest.html`: Castigo,
Llamas del Abismo, Llamada del Abismo levantando el báculo del suelo, Ofrenda Oscura, Bendición flotando), **el Nigromante**
(`necromancer.html`: Toque Necrótico, Cosecha de Almas, Alzar Huesos con manos que salen del suelo, Danza Macabra, Muro de
Huesos), **la Hidra de la Cisterna** (`hydra.html`: Mil Mordiscos con tres cabezas por turnos, Aliento Ácido, Sumergirse,
Nuevas Cabezas, Venganza; las cabezas caen al agua una a una al morir) y **la Reina de los Espejos** (`mirrorqueen.html`:
Corte Prismático, Rayo Especular, Estallido lanzando las esquirlas del abanico, Espejo Maldito, Mil Reflejos). Lecciones:
un yelmo o una cabeza que se alza con la pose necesita un gorjal o un cuello en el mapa (el Paladín perdía el yelmo); los
jirones que cuelgan de un cuerpo empiezan dentro de él, no en su borde; una barra fina inclinada (las costillas) necesita
1,5 unidades de grueso para seguir unida; una figura que sale del suelo o se hunde en él (`sink`, `buried`) entierra también
los pies; `keep()` siembra en el píxel más cercano si la semilla cae en un hueco o bajo el suelo. **El piso 3 entero
(28-11-2026)**, desde poses de prueba (el usuario pidió acabarlas siempre sin esperar su visto bueno): **el Abanderado
Helado** (`bannerman.html`: Golpe de Asta, Carga del Estandarte con dos estocadas, Alzar Estandarte; la tela se muestrea
con su onda en cada fotograma y el asta se desliza por el puño), **el Bárbaro de la Ventisca** (`barbarian.html`: Tajo de
Hacha, Torbellino con el hacha pasando por detrás de la espalda, Grito de Guerra), **el Arcanista del Vacío**
(`voidmage.html`: Orbe del Vacío lanzado, Drenar Maná, Barrera Arcana hexagonal; muere hundiéndose en el vacío), **el
Cazador Glacial** (`frosthunter.html`: la cuerda y el virote de la ballesta en cada fotograma; Jabalina de Hielo, Ráfaga
de Virotes, Acecho en la Nieve), **el Ánima Helada** (`frostwisp.html`, flota: Toque Gélido, Carámbanos, Velo de
Escarcha), **el Ensamblador** (`tinkerer.html`: Llave Inglesa, Chispa, Ensamblar de rodillas, Puesta a Punto con el
engranaje de la mochila), **el Autómata de Cuerda** (`automaton.html`: Disparo de Perno, Dar Cuerda; aparece montado en un
destello), **el Escudero** (`squire.html`: Estocada de Lanza, Escudo en Alto; llega corriendo), **la Filacteria**
(`phylactery.html`, flota: Venganza, Latido Vital, Pulso Frío; sale de una grieta de hielo y el cristal se agrieta al
morir), **el Comandante de la Ciudadela** (`commander.html`: Estocada de Mando, Lanza Perforante, Llamada a la Guardia,
Toque de Corneta con el estoque envainado, Cerrar Filas), **el Wendigo** (`wendigo.html`: Devorar, Garras Gemelas, Aullido
Helado, Hambre Infinita), **el Cronomante** (`chronomancer.html`: Ralentizar, Paradoja, Golpe del Futuro, Rebobinar), **el
Rey Liche** (`lichking.html`: Lanza de Escarcha, Ventisca, Toque del Vacío, Rito de la Filacteria, Mortaja de Hielo), **el
Relojero** (`clockmaker.html`: la caja del reloj es el cuerpo y la esfera la cara; Agujas del Reloj, Campanada de cinco
golpes, Detener el Tiempo, Construir Autómatas, Aceitar Engranajes; muere desplomándose de bruces) y **la Dragona de
Escarcha** (`frostdragon.html`: alas con la membrana entre los huesos de cada fotograma, como la Gárgola; Garra Perforante,
Aliento de Escarcha, Cola de Glaciar, Furia Glacial, Plegar Alas). Lecciones: las alas van montadas sobre el pecho de cada
fotograma (si el cuerpo se hunde y las alas no, se sueltan); un cuello corto suelta la cabeza cuando la pose la levanta (el
Autómata); una figura baja o tumbada necesita un multiplicador de `fadeUp` menor (50-65) para no vaciarse antes del último
fotograma; lo que la figura alza (asta, aguja, báculo) se desliza por el puño para no tocar el borde de la celda. Ya no
queda ningún enemigo con hoja antigua. Pendiente de rehacer con el método: la Pícara (su hoja actual dibuja el brazo y la
daga encima del cuerpo, `rogue_hero_art.py`).

**Lecciones de la Babosa (12-11-2026), para cuerpos sin brazos:** el gel es un lomo con anchos unido al pie con una unión
suave (sin juntas); una ola demasiado estrecha parecía un gusano: la masa se conserva (los anchos crecen cuando se estira).
Lo rígido que lleva encima (el yelmo) se asienta sobre la superficie calculada del gel en cada fotograma, en píxeles enteros
y con su inclinación escrita, y el gel lo cubre con un labio mojado; si no, flota separado. La parte hundida no se pinta como
una caja oscura: solo una sombra bajo la línea del gel. Un núcleo con lóbulos parecía un corazón: casi elíptico. La
disolución con ruido fino deja confeti: ruido grueso y fuera los píxeles con menos de dos vecinos.

**Lecciones del Gusano, el Ojo y el Cráneo (12-11-2026):** lo fino (tentáculos de 2 px, puntas) recibe la luz de borde por
los dos lados y se vuelve cian entero: en las partes finas, un brillo de su propia rampa en vez del borde cian. El polvo y el
humo tramados a bajo alfa se ven como una rejilla sobre el escenario: bocanadas pequeñas y sólidas. Una disolución con
huecos por todas partes dibuja anillos brillantes: se deshace desde el suelo hacia arriba con la línea ondulada y solo brilla
el borde donde ya se ha deshecho (comparado con el mapa antes de disolver). Una cabeza que gira con el cuello (ángulo
relativo) se volvía loca en las poses dobladas: el fotograma escribe hacia dónde mira la cabeza (ángulo absoluto). La cara
tapada necesita una abertura clara (un óvalo en la mortaja, la visera) y la boca solo se abre si la mandíbula baja de verdad.
El fuego que crece (Avivar) tiene un tope para no salir de la celda.

**Enemigos con el método (12-11-2026):** miran hacia el héroe, así que el borde cian va en su lado izquierdo y el violeta
detrás; los que flotan no pisan: la sombra del juego va en la fila 93 y el bajo flota encima. Celda de 96×96 si basta y
más ancha o alta si un golpe o un hechizo la necesita (todo dentro, nada toca el borde). Las acciones acaban en el
fotograma 0 del reposo; la muerte termina en un fotograma vacío (el juego deja de dibujar al enemigo al acabarla). El
halo (`<id>_halo.png`) lo suma `EnemyAnimator.DrawHalo`; los puntos de partículas de `EnemyAnimator.Styles` salen de
`export_enemy_art.py --styles`.

**Cara cubierta (regla del usuario, 31-10-2026):** la cara en sombra con ojos que brillan solo tiene sentido si algo la
cubre (el sombrero del Mago, la capucha de la Pícara, el yelmo con visera de la Guerrera). Una cara descubierta y oscura
«se ve rara»: a todo personaje con cara en sombra dale algo que la tape. Y no todos llevan capa: la Guerrera no.

**Sombras de contacto (usuario, 31-10-2026: «parece que flotan»):** todo personaje y enemigo pisa una sombra en
pixel art (`Presentation/Fx/GroundShadow.cs`): elipse plana en tinta casi negra fría `(10, 6, 18)`, tres tonos (alfa
110/172/228) con tramado Bayer 4×4 hacia el borde, en píxeles del arte (×2 en combate), centrada en la línea donde
apoyan las suelas. Los suelos de las mazmorras son casi negros donde están las figuras, así que a los héroes se les pone
antes una luz de suelo tenue y fría `(32, 40, 62)` (suelo iluminado con una mancha oscura); los enemigos ya tienen su
resplandor de color, y la sombra va encima de él. Para los héroes, el exportador mide los pies en cada fotograma
(`ground` en el JSON) y la sombra los sigue (estocada, retroceso, rodillas). Nunca una elipse fija «al centro de la
celda»: no coincide con el sprite.

**El mapa del piso (usuario, 31-10-2026: «desencaja del arte actual»):** el mapa ya no son cajas planas de colores, es
la **planta de la cripta vista desde arriba** (`Presentation/Map/MapArt.cs`), pintada por código en píxeles del arte
(×2) con la paleta nocturna: roca con ruido y contorno de tinta; cada sala, una cámara tallada en su celda con muro norte
de ladrillo (canto iluminado arriba, pie en sombra) y suelo de losas con juntas y oclusión al oeste y al norte (la luz
viene de arriba a la izquierda); pasillos solo entre salas conectadas; escaleras que suben desde el borde inferior hasta
la entrada; el jefe espera en un salón con dos pilares y alfombra carmesí. Encima: las salas a las que aún no puedes
llegar se hunden en sombra (la planta oscurecida un 58 % hacia la tinta, se sigue leyendo), las que puedes elegir
tienen un **círculo de runas cian** en el suelo y una luz que late, las que ya pasaste tienen sus dos antorchas
encendidas y el salón del jefe una luz carmesí. Cada sala lleva su **icono** (`Tools/VfxLab/map_icons.py` →
`Resources/Game/Map/map_icons*.png`, 16×16 nativos, el del jefe 20×20): espadas cruzadas, cráneo con cuernos, cráneo
con corona, cofre, bolsa con moneda, lápida con «?» violeta, caldero, máquina de cápsulas, altar con llama y una gema
que marca dónde estás; mismo contorno, rampas y tramado, y sus partes emisivas brillan en las salas elegibles (hoja de
halo, `Blend.Add`). A la derecha, la leyenda «Salas» con los tipos del piso; al pasar el ratón, qué hay en la sala.
Las celdas miden múltiplos de 8 px para que la trama Bayer no se corte, y la cámara nunca es más estrecha que su icono.

### 3.2 El kit de los dibujos cortos (`legend_kit.py`, 27-12-2026)

Los 163 iconos y las 114 ilustraciones del lote de las transformaciones salen de un mismo idioma: un dibujo es una línea de piezas separadas por «;» (polígono, elipse, caja, trazo, anillo, arco, estrella, corazón, gota,
cruz) con su paleta. En mayúscula la pieza lleva su contorno de tinta; en minúscula es un detalle pintado encima. Las coordenadas son las de un icono de 32×32; en una carta (88×64) el mismo dibujo se mueve, gira y
crece fotograma a fotograma, con la luz, las motas y la viñeta de `rogue_art`. La luz viene de arriba a la izquierda y las paletas son las de §2.2. Sirve para objetos y efectos; los personajes siguen el §3.1. Nada copia
personajes, logos ni dibujos de otras obras: un guiño está en el nombre y en lo que hace la carta.

## 4. Partículas

### 4.1 En el juego (lienzo propio, sin HDR)

El juego dibuja en su lienzo de 1280×720 (`Presentation`), sin bloom. La luz se simula así
(`Presentation/Cards/CardArtAnimation.cs`):

1. **Fotograma ya iluminado**: base + emisivo × 0,6, y lo que pasa de 1 se empuja hacia blanco (× 0,5).
2. **Halo**: el emisivo difuminado a dos radios (σ 1,4 y 4,0 px nativos) en una hoja aparte, dibujado con
   `Blend.Add` a ganancia 0,5. Es el sustituto del bloom.
3. **Partículas vivas**, encima del fotograma y debajo del marco:
   - 3 **destellos** (estrella de 4 puntas: núcleo `lerp(color, blanco, 0,65)`, brazos de 1–3 unidades), periodo
     1,25 + 0,4·i s, visibles el 55 % del ciclo con envolvente `sin(πu/0,55)^1,5`;
   - 4 **motas** de 1 unidad que suben la mitad de la ventana ondulando ±2 unidades, periodo 2,1 + 0,35·i s,
     envolvente `sin(πu)`.
   - **Unidad = un píxel del arte nativo** a la escala en que se ve la carta (nunca medios píxeles).
   - **Deterministas**: posición = hash(id, ranura, ciclo); nada de `Random` por fotograma.
   - `Blend.Add` ignora el alfa del lienzo: se multiplica a mano por `Canvas.Alpha` y se apaga a 0,35 en cartas
     injugables.
   - Pocas: ≤ 12 quads por carta.
4. **Reloj**: `GameContext.Time` + una fase sacada del id (FNV-1a, en 1000003 pasos: cada carta del juego tiene la suya), para que las copias vayan juntas y lo que se
   reconstruye cada fotograma no salte.

Enemigos y personajes nuevos siguen el mismo esquema: hoja iluminada + hoja de halo (`Blend.Add`) + partículas del
sistema de efectos del juego (`Presentation/Fx`, con *pooling*), con la paleta y las formas de esta guía.

### 4.2 Con cámaras y partículas de Unity (VFX Lab)

`Assets/VfxLab` demuestra el estilo con HDR real (Built-in RP, Gamma, sin URP); detalle en `docs/vfx-lab.md`.

- **Capa de píxeles** 640×360 ARGBHalf: 1 texel = 1 píxel de arte; la presentación la sube con *sharp-bilinear*.
- **Bloom propio separado del núcleo**: umbral 1,15 con rodilla 0,35, intensidad 0,85, 6 niveles; los valores HDR > 1
  se blanquean (*hot white* 0,45) para que el núcleo se vea blanco aunque se apague el bloom.
- **Capas de un efecto**: *Core* (núcleo ×5 parpadeante), *Glow* (halo tramado), *Sparks* (chispas con gravedad,
  arrastre y estela de 1 px), *Trails* (estela de píxeles con ruido + `TrailRenderer` de 2 px), *Impact* (destello
  animado, anillo de 44 puntos, esquirlas que giran) y disipación (subemisor de ascuas al morir las chispas, 45 %,
  motas con ruido).
- **Un atlas** (`vfx_atlas.png`, 8×8 celdas de 16 px, PPU 16: tamaño 1 = 16 px exactos) y **materiales compartidos**
  (aditivo HDR, aditivo suave posterizado + Bayer, alfa tramado).
- **Tamaño sobre la vida con fotogramas del atlas** (estrella de 7 px → punto de 1 px), no escalando el quad.
- **Intensidad HDR por partícula** en *Custom Data* `Custom1.x` (curva sobre la vida), leída en el shader como
  `TEXCOORD0.z`.
- **Luz 2D simulada** (`DstColor One` + 8 % aditivo) con presupuesto global para que varias no quemen la imagen.
- **Legibilidad con muchos efectos**: si otro impacto ocurrió hace < 0,12 s se omiten destello y halo.
- **Tiempos del proyectil**: anticipación 0,38 s (coincide con el impulso de la Pícara) → vuelo 0,30 s en arco con
  aceleración → impacto → disipación ~1,5 s; el objetivo reacciona 0,05 s después del impacto.
- *Pooling* (`VfxPool`) y emisión manual a lo largo del recorrido (sin ráfagas al reutilizar objetos).


### 4.3 Fondos de los pisos

Los pinta el juego con `PlacePainter` (C#, 640 px nativos de ancho, ×2) con estas mismas reglas; no se guardan como imagen. Un lugar nuevo tiene **arquitectura propia** (no es otro
color de uno que ya existe), cuatro formas y una gran sala. El fondo es uno por piso: dura de la primera sala al jefe, así que tiene que aguantar muchas miradas sin cansar. Lo vistoso va en el centro (x 190-370) y en los bordes; detrás de los nombres de los enemigos (x > 372, y < 66) la pared
queda oscura, y bajo los pies (y 137-157) no hay nada brillante. Las luces de lo que está en el cielo usan `EmitFar`, para que no atraviesen lo que tienen delante.
La pieza grande del piso (`Landmark`, solo en los combates) se apoya en y 149-153, entre la heroína y los enemigos, y mide de 45 a 75 px. Todos los colores de un lugar pasan por `C`, `Ramp` o `Stuff`, que les dan el tono y la
luz del piso; solo quedan fijos el fuego, la tinta y el oro.

---

## 5. Criterios de calidad (lista de comprobación)

- [ ] Píxeles nítidos a la escala de juego; ningún medio píxel; contorno y luz de borde presentes.
- [ ] Se lee **sin** halo/bloom; con él, la magia brilla sin saturar ni tapar la forma.
- [ ] Partículas variadas (estrellas, motas, chispas, estelas, polvo) y pocas.
- [ ] El bucle tiene anticipación → impacto → disipación y no tiene costura.
- [ ] Paleta de §2.2 (o una rampa nueva con el mismo contraste) y núcleos blancos.
- [ ] Legible con muchas cartas/efectos a la vez (mano completa, prueba de estrés).
- [ ] **Inspeccionado a ojo**: GIF de vista previa y captura del juego real. Nunca se da por bueno sin mirarlo.

---

## 6. Flujo de trabajo y verificación

```powershell
python Tools/VfxLab/generate_vfxlab_art.py --preview TestResults/vfxlab-art    # arte + GIF por carta (laboratorio)
python Tools/VfxLab/export_game_card_art.py --preview TestResults/card-anim    # hojas del juego + GIF de la ventana
python Tools/VfxLab/export_game_card_art.py --check                            # el repositorio coincide con el generador
python Tools/VfxLab/card_art_status.py                                          # rehace docs/card-art.md (qué cartas están animadas)
python Tools/VfxLab/export_hero_art.py --preview TestResults/hero-preview       # hojas de la Pícara y el Mago + GIFs
python Tools/VfxLab/export_hero_art.py --hero mage                               # solo uno (el Mago necesita Node)
# Tools/VfxLab/mage_hero.html: ábrelo en el navegador para ver el Mago animado; es la fuente de su hoja
python Tools/VfxLab/export_hero_art.py --check                                 # hoja = generador; una sola masa
python Tools/VfxLab/map_icons.py --check                                       # iconos del mapa = generador
python Tools/VfxLab/synergy_relic_icons.py --check                             # iconos de las reliquias de combos en el atlas
python Tools/VfxLab/unique_relic_icons.py --check                              # iconos de las reliquias de efectos únicos en el atlas
python Tools/VfxLab/unique_status_icons.py --check                             # iconos de los estados de efectos únicos
python Tools/VfxLab/combo_relic_icons.py --check                               # iconos de las reliquias de ultra combo en el atlas
python Tools/VfxLab/combo_status_icons.py --check                              # iconos de los estados de ultra combo
python Tools/VfxLab/export_enemy_art.py --enemy wraith --preview TestResults/enemy-preview   # enemigos HTML (Node)
python Tools/VfxLab/export_enemy_art.py --check                                # hojas = páginas; una sola masa
python Tools/VfxLab/export_enemy_art.py --styles                               # puntos para EnemyAnimator.Styles
```

1. Dibujar/ajustar en el módulo de arte, mirar el GIF fotograma a fotograma.
2. Exportar al juego y, si el usuario pide las pruebas, mirar las capturas reales: pruebas PlayMode `RogueCardArtTests` → `TestResults/rogue-hand-*.png`,
   `MageCardArtTests` → `TestResults/mage-hand-*.png`, `WarriorCardArtTests` → `TestResults/warrior-hand-*.png` y
   `RogueLootCardArtTests` → `TestResults/rogue-loot-*.png`, `WarriorLootCardArtTests` → `TestResults/warrior-loot-*.png`
   (mano, carta sostenida, mazo). Para una pieza nueva, una prueba
   igual con capturas.
3. Pruebas EditMode y PlayMode completas, solo cuando el usuario las pida (AGENTS.md).

Con el editor abierto: `Temp/vfxlab-tests.request` con `EditMode` o `PlayMode` (opcionalmente seguido de una clase)
hace que Unity importe lo cambiado, recompile, ejecute y deje el resultado en `TestResults/remote-*.txt`.
