# Dibujar un enemigo de la lista larga

Lee esto entero antes de escribir una línea. El usuario ya rechazó 271 enemigos hechos con piezas compartidas: «son como rompecabezas raros», «desentonan mucho con los que había», «lo he repetido mucho». Los que aprobó («sí se ven mejor») son los de abajo.

## La regla que manda
- **Cada enemigo es una figura entera, con su propia silueta, en su propio archivo.** Nada de cuerpos, cabezas, sombreros, brazos ni armas compartidos entre enemigos, ni una función «cuerpo de humano» que uses en varios. Puedes copiar la *técnica* de otro archivo; nunca su figura con otros colores.
- Cada fotograma tiene su pose escrita en tablas (`AT`, `CT`, `HT`, `DT`). Nada de girar un brazo suelto como una aguja de reloj: cambia todo el cuerpo a la vez (se inclina, se agacha, se estira) y el brazo cambia de forma.
- Tiene que reconocerse en negro, solo por su contorno, y no parecerse a ninguno de los que ya hay ni a los otros de tu grupo.

## Qué mirar antes
1. Los que ya hay: `/home/claude/work/ref/ya_hay_n.png` (normales), `ya_hay_e.png` (élites), `ya_hay_b.png` (jefes).
2. Tres archivos completos como modelo de cómo se escribe y de cuánta calidad se espera: `gargola_joven.py` (animal con alas), `sacristan.py` (persona con ropa) y, según lo que te toque, `gusano_tumba.py`, `organo_viejo.py` (objeto con cara), `caracol.py`, `escarabajo_sepulcro.py`, `dama_blanca.py` (flota), `don_calabaza.py`.
3. `kit.py`: `ramp`, `Fig` (`form`, `limb`, `orb`, `slab`, `stroke`, `eye`, `teeth`, `robe`, `flat`, `glow`, `smoke`), `steps`, `sway`, `bend`, `about`, `ring`, `curve`, `tongue`, `jet`, `blast`, `sweep`, `bolt`, `dust`, `sparks`. No edites `kit.py`.
4. Su ficha: `python look.py card <id>` (nombre, qué dice de él, sus golpes). El dibujo cuenta esa broma y su ataque se parece a lo que dicen sus golpes.

## Cómo es un archivo
`import kit; CANVAS = (ancho, alto, x de los pies, y del suelo); kit.canvas(*CANVAS); from kit import *` → rampas propias (de 4 a 6 tonos, de oscuro a claro, con las sombras frías) → `PALETTE` (todas las rampas de cosas sólidas) → `BASE = dict(...)` con la pose entera → `figure(**kw)` que dibuja la criatura completa y acaba en `f.p = p; return f` → `idle/attack/cast/hurt/death(i)` → `CLIPS = dict(idle=(idle, 24), attack=(attack, 10), cast=(cast, 12), hurt=(hurt, 7), death=(death, 17)); STRIKES = dict(attack=[5]); VOICE, LIGHT, BITS = 'voz', RAMPA_DE_LUZ, RAMPA_DEL_CUERPO`.

- Mira hacia la **izquierda** (la heroína está ahí) y ataca hacia la izquierda. Pies en `GROUND`, centrados en `CX`.
- **Tamaño de pie**: normales de 65 a 105 px de alto y de 55 a 115 de ancho; élites de 95 a 130 de alto; jefes de 120 a 150 de alto. `CANVAS` con sitio de sobra (el papel se recorta solo): p. ej. `(248, 150, 152, 130)` un normal, `(300, 176, 184, 156)` una élite, `(340, 200, 206, 178)` un jefe.
- **Reposo** (24): bucle con vida: respira todo el cuerpo, algo llega tarde (cola, tela, pelo, llaves), parpadea una vez, y hace un gesto suyo.
- **Ataque** (10): `0` igual que `idle(0)`; 1-3 se recoge hacia atrás (cada vez más); 4 el salto o el golpe a medias, con el cuerpo estirado; 5 el impacto (`blast`, `dust`, `sweep`), muy a la izquierda y con todo el cuerpo metido; 6 se queda; 7-9 vuelve. `STRIKES` dice el fotograma del impacto.
- **Habilidad** (12): `0` y `11` iguales que `idle(0)`; cuenta su golpe defensivo o mágico (se esconde, se cubre, bebe, crece) con su luz propia en 4-8.
- **Daño** (7): el 0 y el 1 son el golpe (el programa los ilumina): sale despedido a la derecha, y el 6 es `idle(0)`.
- **Muerte** (17): los dos primeros como el daño, luego se rinde *a su manera* (se apaga, se desinfla, se desmorona, se le cae el sombrero) y queda en el suelo; `f.gone = {11: .10, 12: .27, 13: .47, 14: .68, 15: .90, 16: 9}.get(i, 0)` lo desvanece.
- **Élites y jefes** llevan además `heavy=(heavy, 14)`: su golpe grande, con más preparación, más recorrido y un impacto mayor (`STRIKES['heavy'] = [8]` o el que sea), y `HEAVY_VOICE = '...'` (el nombre completo de un sonido: `ls ../../Assets/Resources/Game/Audio/Enemies | grep _0.wav`). Más detalle, más capas y más presencia que un normal.
- `VOICE`: el nombre de un enemigo viejo que suene parecido (tiene que tener `<voz>_attack_0.wav` y `<voz>_death_0.wav`).

## Lo que se ve mal (comprobado)
- **Brazos y piernas de salchicha.** Un brazo es *un solo* `f.limb` con 4 o 5 puntos y anchos distintos (hombro, antebrazo, muñeca), o mejor una `f.form` con su manga; nunca dos tubos con una junta en el codo. Las patas de insecto, con muslo grueso y espinilla fina (`escarabajo_sepulcro.py`).
- **La cara tapada** por el brazo, el sombrero o un efecto. La cara se ve en todos los fotogramas menos si se esconde a propósito. Ojos claros en un hueco oscuro (`f.eye` sobre una cuenca con `f.flat`).
- **El brazo levantado delante de la cabeza**: dibújalo antes que la cabeza (`sacristan.py`, `back`).
- Un `form` cuyo contorno se cruza consigo mismo deja un agujero: escribe los puntos en orden, sin cruces.
- Quitar píxeles sueltos (tramado) a una figura sólida la llena de tinta: para oscurecerla cambia el color.
- Superficies lisas y vacías: mete pliegues, costuras, manchas, grietas, remaches, textura (`tex`), y un par de brillos. Pero que se lea primero la forma.
- Todo del mismo tono. Un color dominante, uno de acento y un punto de luz. Que cada enemigo de tu grupo tenga otra gama.
- Cosas flotando sin sentido, manos que no agarran lo que llevan, pies que no tocan el suelo, armas que cambian de tamaño.
- Barras o anillos de luz encima de la figura: detrás (`* (~f.solid)`).

## Cómo trabajar
1. Un enemigo cada vez. Primero **una pose quieta** (`figure()`), míralo grande al lado de los aprobados: `python look.py zoom 4 <id> gargola_joven cat -o <id>` y abre `/tmp/look/<id>.png` con Read. Sé duro: ¿se entiende qué es?, ¿tiene gracia?, ¿parece del mismo juego? Corrige hasta que sí; suele hacer falta más de una vuelta.
2. Escribe las poses y mira **todos los fotogramas**: `python look.py sheet <id>` (`/tmp/look/<id>.png`). Amplía el ataque, la habilidad y la muerte (`sheet <id> attack cast -z 2`).
3. `python look.py check <id>` tiene que decir `OK`.
4. No toques nada más: ni `kit.py`, ni `roster.json`, ni `enemies.json`, ni las hojas del juego, ni `pack.py`/`export.py`, ni git. Si un texto de su ficha no encaja con el dibujo, dilo al final con el texto nuevo (en español, corto, con la misma gracia; el código de después de `|` no cambia).
5. Nada de personajes, marcas ni caras de personas reales; todo inventado.

## Si eres un ayudante con una lista
- Un enemigo detrás de otro: acaba uno del todo (`check` en `OK` y mirado con tus ojos) antes de empezar el siguiente.
- Hay otros dibujando a la vez en esta carpeta: crea solo tus `<id>.py`, no toques ningún otro archivo ni uses git. La máquina tiene 2 núcleos para todos: nada de bucles pesados.
- Lo primero que haces con tu lista es decidir en una frase por enemigo su silueta, su postura, su color dominante y su manera de moverse, de forma que ninguno se parezca a otro de la lista ni a los de `ya_hay_*.png`. Mira también los que ya hayan dejado los demás (`ls -t *.py`).
- Respuesta final, solo esto: por cada id, `OK` o qué le falta y una línea de qué es; y los textos de su ficha que cambiarías para que encajen con el dibujo.
- Buenos ejemplos de los ayudantes de antes: `monaguillo.py`, `enterrador_topo.py`, `cangrejo_ermitano.py`, `cofre_hundido.py`, `hombre_musgo.py`, `pirata_ahogado.py`, `arana_iglesia.py`. Ese es el nivel, y ese humor.
