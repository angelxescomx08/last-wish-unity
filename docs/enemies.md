# Bestiario

Todos los enemigos del juego: los 19 originales del juego Python, los 17 nuevos del piso 1, los 15 nuevos del piso 2, los 15 nuevos del piso 3, los 15 nuevos del piso 4, los 8 de «más variedad»
(25-12-2026), que se reparten por los cuatro pisos, y los 30 de «la horda» (25-12-2026), con los primeros propios del piso 5 en adelante, los 10 de «la feria» (28-12-2026) y los 271 de «la lista larga» (28-12-2026): **400 en total**.
Abreviaturas de los patrones: **A x** = ataque de x, **A x×n** = n golpes de x, **B x** = gana x de escudo.
Los números son los de diseño: en cada piso la vida y los golpes se multiplican como dice «Cuánto crecen por piso».
Los estados no escalan.

## Contenido activo según la partida

| Partida | Contenido de enemigos |
|---|---|
| Partida del menú (`EnemyRoster.Expanded`) | Piso 1: originales y nuevos del piso 1. Piso 2: originales y nuevos del piso 2; el jefe es uno de los 3 jefes nuevos del piso 2 (ya no el Señor de la Cripta). Piso 3: originales y nuevos del piso 3, con los tríos del original; el jefe es uno de los 3 jefes nuevos del piso 3. Piso 4 (desde el 23-12-2026): originales y nuevos del piso 4, con 3 jefes propios. Pisos 5+: se alternan los enemigos del piso 3 (impares) y del piso 4 (pares), escalados al piso real; el jefe es uno de los tres de esa sala y nunca el último que salió de ella. Desde el 25-12-2026, además: los 8 de «Más variedad», Malas Compañías desde el piso 3 y habilidades de más desde el 5. |
| Pruebas de paridad, `new RunState(héroe, semilla)` (`EnemyRoster.Original`) | Solo los originales, tirada idéntica al motor Python. |

Con `Expanded` solo cambian las tiradas de enemigos (`EnemyCatalog.RosterFloor` dice de qué piso salen). Usan el mismo número de llamadas al generador aleatorio
(también la tirada de trío del piso 3), así que mapas, recompensas, tiendas, sobres y gachapón no cambian.

## Cuánto crecen por piso (2026-12-24)

Regla del usuario: cada piso tiene que costar más que el anterior, cada vez más deprisa y sin un último piso. `Domain/FloorCurve.cs`:

- **Pisos 1-4** (`EarlyLife`, `EarlyBlow`): vida ×1,3, ×1,45, ×1,8 y ×2,4; golpes ×1,2, ×1,4, ×1,65 y ×2 (ver «Cada jugador, su piso»). Hasta el 24-12-2026 eran ×1, ×1,15, ×1,3 y
  ×1,45: con 2.000 de oro inicial, casi un tercio de los combates del primer piso acababa en un turno («los primeros pisos» se sentían «muy fáciles»). El 26-12-2026, durante unas horas, los pisos 2 a 4
  fueron más duros (×1,75, ×2,25 y ×2,9 de vida; ×1,6, ×1,95 y ×2,4 de golpes: ver «Pisos 2 en adelante»).
- **Los combates normales de los primeros pisos** (`FightLife`, `FightBlow`, desde el 25-12-2026) llevan un extra sobre lo anterior: vida +10, +5, +5, +10, +5 y +2 % en
  los pisos 1 a 6; golpes +30, +15, +15, +20, +15 y +10 %. Ni las élites ni los jefes lo llevan. Lo pone `FloorCurve.Toughen` al sortear el combate; el golpe anunciado ya lo
  incluye (`EnemyState.Blow`). Ver «Primeros pisos», más abajo.
- **Desde el piso 5** cada piso multiplica al anterior y los ceros que añade crecen en proporción: la **vida** (con el escudo y las curas,
  `EnemyCatalog.ScaleLife`) sube un 95 % en el piso 5 (un 28 % hasta el 27-12-2026) y el paso siguiente es siempre un 12 % mayor (en potencias de diez); los **golpes**
  (`EnemyCatalog.Scale`), un 55 % (era un 16 %) y un 12 %. Así, hasta un mazo cuyo daño se multiplica solo acaba alcanzado. La vida va por delante a propósito:
  un piso hondo pide un mazo mejor, no mata sin más en un turno.
- **Los jefes** (`BossLife`, `BossBlow`, desde el 27-12-2026) llevan un extra propio: vida +5, +10, +25, +35 y +120 % y golpes 0, +5, +12, +18 y +50 % en los pisos 1 a 5 (el quinto es el último jefe); del sexto en adelante, lo del cuarto.
  Además cada jefe tiene su peso (`BossWeight`), para que los de un mismo piso sean igual de peligrosos: ver «Jefes parejos», más abajo.
- **El oro:** cada enemigo paga 30, y 8 más por cada piso (`RunState.GoldClimb`), más un octavo de su vida (`RunState.EnemyGold`, `LifePerGold`; 20 con los enemigos del juego original), así que desde el primer combate se nota y bajar más
  siempre paga más. Se empieza con 300 (`Tuning.DefaultStartingGold`; 150 hasta el 27-12-2026).

| Piso | Vida | Golpes |
|---:|---:|---:|
| 1 | ×1,45 | ×1,3 |
| 2 | ×1,9 | ×1,7 |
| 3 | ×2,9 | ×2,3 |
| 4 | ×5 | ×3,2 |
| 5 (el último) | ×9,8 | ×5 |
| 6 | ×21 | ×8,1 |
| 8 | ×122 | ×26 |
| 10 | ×1.130 | ×112 |
| 12 | ×18.500 | ×702 |
| 16 | ×5e7 | ×125.000 |
| 20 | ×1,3e13 | ×4,4e8 |
| 30 | ×2e44 | ×1,3e29 |
| 50 | ×1,6e442 | ×1,7e290 |

### Menos robo, menos maná y números más bajos (2026-12-28; lo que hay ahora)

El usuario, tras jugar hasta el piso 2 con la Guerrera: «hay mucho motor de robo y mucho maná», «los números están muy inflados en general», «te puedes curar demasiado» y «vas a tener que volver a balancear el daño de los enemigos». Al bajar
lo que hacen las cartas (`docs/port-status.md`, «Draw and mana are worked for») los enemigos bajan un poco desde el piso 2: vida ×1,45 / ×1,9 / ×2,8 / ×4,6 y golpes ×1,3 / ×1,65 / ×2,2 / ×3 en los pisos 1 a 4 (eran ×2,9 y ×5 de vida en los pisos
3 y 4, y ×1,7 / ×2,3 / ×3,2 de golpe en los pisos 2 a 4); el piso 5 sube +92 y +52 % (+95 y +55) y su jefe lleva ×2 de vida y ×1,45 de golpe encima (×2,2 y ×1,5). El piso 1 no cambia. Partidas nuevas: novato 450, medio 102, experto 90 (±1, ±5 y ±5):

| Supera el piso | Novato | Medio | Experto |
|---:|---:|---:|---:|
| 1 | 90 % | 95 % | 100 % |
| 2 | 61 % | 88 % | 100 % |
| 3 | 26 % | 77 % | 93 % |
| 4 | 11 % | 66 % | 88 % |
| 5 (termina el juego) | 3 % | 51 % | 67 % |

Por héroe (Guerrera, Mago, Pícara) lo terminan: medio 53, 53 y 47 %; experto 57, 67 y 77 %. El experto baja (era el 81 %) porque era quien más exprimía el robo, el maná y el Multi. Con las mismas semillas, los combates que el medio gana en el
primer turno pasan del 20 al 13 % en el piso 2 y del 28 al 21 % en el 3; con la Guerrera, del 14 al 7 % y del 22 al 10 %.

### Cinco pisos y después el modo infinito (2026-12-27, noche)

El usuario: «no deberías poderte pasar el juego la primera vez si eres un novato. Si eres medio, pues sí deberías tal vez pasarte algunas veces si tienes un mazo fuerte. Y ya en modo experto, pues sí deberías ser capaz de pasártelas» y «que ya
sean los primeros 5 niveles […] y ya a partir de ahí que ya sea el modo infinito». El juego acaba con el jefe del piso 5 (`RunState.LastFloor`, `docs/port-status.md`, «The end of the game»). Con la dificultad anterior y ese final, el novato
lo terminaba el 38 % de las veces, el medio el 89 % y el experto el 98 %. Con la de ahora, partidas nuevas: novato 450 (±1), medio 132 (±4), experto 72 (±5):

| Supera el piso | Novato | Medio | Experto |
|---:|---:|---:|---:|
| 1 | 90 % | 98 % | 100 % |
| 2 | 61 % | 92 % | 100 % |
| 3 | 27 % | 82 % | 99 % |
| 4 | 13 % | 67 % | 92 % |
| 5 (termina el juego) | 4 % | 45 % | 81 % |

Por héroe (Guerrera, Mago, Pícara) lo terminan: novato 7, 3 y 3 %; medio 52, 32 y 52 %; experto 79, 79 y 83 %. «Medio» juega con lo mejor que se le ocurre tres veces de cada diez menos que el experto y compra a ojo.

**El modo infinito.** 22 partidas del experto sin parar en el quinto: casi todas acaban entre el piso 6 y el 10, y la mejor llegó al 13.

**Jefes parejos.** Jugando a mano, dos jefes del primer piso quitaban el 40-50 % de la vida y los otros cinco el 10-20 %. Cada mazo que llegó a un jefe peleó contra todos los del piso, y con eso se puso el peso de cada uno. Vida que le quitan
al novato, antes → ahora: Micélida 45 → 40 %, Inquisidor 41 → 31, Roble 19 → 22, Sierpe 18 → 24, Caballero 11 → 24, Lápida 10 → 23, Tejedora 9 → 24; piso 2, de 9-33 % a 21-31; piso 3, de 12-32 a 20-35; piso 4, de 17-35 a 31-34. A la
Micélida se le bajó un poco más después de esa medida. El último jefe era más fácil que las salas de su piso (lo vencía el 90 % de los novatos que llegaban) y ahora es lo más duro de la partida (70 %), con el piso algo más suave.

**El oro.** Lo que se gana en cada piso y lo que queda sin gastar al llegar a su jefe (mediana, el bot medio): 500 y 120 en el primero, 720 y 200, 1.600 y 570, 3.500 y 1.190, y unos 7.000 y 2.400 en el quinto. Todo lo que hay a la venta en un piso
cuesta unos 1.800 (más mejoras, tiradas, fusiones y dorados): al principio hay que elegir y desde el cuarto se puede comprar todo.

### Con descanso entre pisos y mejor botín de jefe (2026-12-27, tarde)

El usuario: «al inicio te cuesta muchísimo». Al pasar de piso se recupera el 30 % de la vida máxima, la Guerrera recupera un 5 % al ganar cada combate y cada jefe deja una carta Épica o Legendaria (de cinco) y un sobre de estrategia (de
cinco). Los multiplicadores de vida y golpes no se tocan. Partidas de 8 pisos, novato 450 (±2), medio 90 (±4), experto 60 (±5):

| Supera el piso | Novato | Medio | Experto |
|---:|---:|---:|---:|
| 1 | 94 % | 98 % | 100 % |
| 2 | 87 % | 97 % | 100 % |
| 3 | 71 % | 96 % | 100 % |
| 5 | 38 % | 89 % | 98 % |
| 8 (la completa) | 10 % | 72 % | 85 % |

Por héroe (Guerrera, Mago, Pícara), el novato supera el piso 3 el 78, 67 y 67 % y completa el 13, 7 y 9 %. Lo que ayuda es el descanso: solo con las cartas y los sobres de jefe, el novato supera el piso 3 el 54 % (55 % antes). Se probó a
endurecer otra vez los pisos desde el quinto (vida 80 %, golpes 42 %): el novato completaba el 6 %, pero también bajaban el medio y el experto, que tienen que poder pasarlo casi siempre; se dejó como estaba. El experto da 85 % en 60 partidas;
el 92 % de la tarde salió de 24.

### Con sobres de estrategia y más oro (2026-12-27, tarde)

Con dos salas que venden, sobres de una estrategia, renovar, tiradas por tema, 300 de oro y 30 por enemigo (`docs/port-status.md`, «Roads»), el novato completaba la partida el doble de veces (12 %). Los pisos 1 a 4 siguen igual; desde el
quinto la vida sube un 70 % (era un 55 %) y los golpes un 38 % (32 %). Partidas de 8 pisos, novato 450 (±2), medio 90 (±4), experto 24 (±5):

| Supera el piso | Novato | Medio | Experto |
|---:|---:|---:|---:|
| 1 | 92 % | 96 % | 100 % |
| 2 | 76 % | 96 % | 100 % |
| 3 | 55 % | 88 % | 96 % |
| 5 | 29 % | 81 % | 96 % |
| 8 (la completa) | 7 % | 67 % | 92 % |

Por héroe (Guerrera, Mago, Pícara): el novato supera el piso 3 el 51, 58 y 57 % y completa el 8, 5 y 9 %; el medio supera el piso 3 el 80, 93 y 90 % y completa el 67, 63 y 70 %. Los bots compran sobres de su estrategia, pero casi no
renuevan: una persona que busque su combo llegará algo más lejos que ellos.

### Quinientas cartas (2026-12-27, mañana)

El usuario: «un bot novato debería no ser tan fácil […] de completarse el juego […] un bot normal pues sí debería llegar con relativa facilidad a pasarse los 3 primeros pisos. Y a un experto más o menos casi siempre debería
poder pasarse todo». Con 501 cartas, 421 reliquias, los héroes repartidos de nuevo y 240 de oro, quien pasaba el piso 4 terminaba la partida: la completaban el 15 % de los novatos y el 76 % de los medios. Los cuatro primeros
pisos no se tocan; desde el quinto la vida sube un 55 % (era un 28 %) y los golpes un 32 % (16 %). Medido con el código final, partidas de 8 pisos, novato 450 (±2), medio 90 (±4), experto 24 (±6):

| Supera el piso | Novato | Medio | Experto |
|---:|---:|---:|---:|
| 1 | 87 % | 99 % | 100 % |
| 2 | 66 % | 94 % | 100 % |
| 3 | 42 % | 87 % | 100 % |
| 5 | 19 % | 80 % | 92 % |
| 8 (la completa) | 6 % | 60 % | 92 % |

Por héroe quedan parejos: el novato supera el piso 3 el 39 % (Guerrera), 45 % (Mago) y 43 % (Pícara) y completa el 5, 6 y 7 %; antes el Mago era el que primero caía. El medio supera el piso 3 el 70, 90 y 100 %
(30 partidas cada uno, ±8). El experto es el bot que piensa el turno entero, prevé lo que vendrá y arma el mazo desde el principio.

### Cada jugador, su piso (2026-12-26, tarde; antes del lote grande)

El usuario: «que se nivele el juego con el nivel de los jugadores […] los primeros 3 pisos […] deberían costarle [a los novatos] relativamente. O sea, no que sea imposible para ellos ganar, pero que les cueste. […] Jugadores
medios deberían llegar relativamente cómodos o morirse en los terceros pisos, y ya los maestros se deberían de poder ser capaces de llegar sólidamente la mayoría de partidas». La curva se calibró con tres bots **después** del
balance general de cartas y reliquias (`docs/port-status.md`), con el Mago a 75 de vida:

- **Novato:** mira una carta por delante y elige por rareza. 300 partidas (±3 puntos).
- **Medio** (nuevo): piensa el turno, pero tres de cada diez jugadas las hace como el novato; elige por rareza y por lo que encaja, y evita las élites si va herido. 72 partidas (±6).
- **Maestro:** piensa el turno entero y planea el mazo. 42 partidas (±7), con una curva un 4-8 % más suave en los pisos 1 a 3.

| Supera el piso | Novato antes → ahora | Medio antes → ahora | Maestro ahora |
|---:|---:|---:|---:|
| 1 | 50 → 63 % | 72 → 89 % | 98 % |
| 2 | 9 → 28 % | 43 → 68 % | 98 % |
| 3 | 3 → 15 % | 25 → 47 % | 90 % |
| 5 | 1 → 6 % | 19 → 40 % | 83 % |
| 8 | 0 → 4 % | 15 → 38 % | 74 % |

El maestro de antes superaba el piso 8 el 73 % de las veces. Con la Guerrera, que es la más fuerte, el de ahora supera el 12 en 14 de 20 partidas; con el Mago y la Pícara no se midió tan abajo. Por héroe, el
medio supera el piso 3 el 54 % (Guerrera), 29 % (Mago) y 58 % (Pícara): el Mago sigue siendo el difícil. Un novato de verdad juega mejor que este bot (ve lo que el enemigo va a hacer y se defiende), así que estos
porcentajes sirven para comparar versiones, no para predecir a una persona.

### Pisos 2 en adelante (2026-12-26, mediodía; ya no está)

El usuario: «sí hay que o subirle el poder a los enemigos o algo así, porque sí hay cartas que están algo fuertes». Los dos últimos lotes de cartas y las mejoras que suben los números de
dentro hicieron más fuerte a la heroína: el bot normal pasaba del piso 4 en adelante sin perder vida, y en las partidas guardadas de los pisos 2 y 3 el usuario tampoco pierde casi nada. El
piso 1 no cambia: ya se subió el día 25 y el novato solo lo supera la mitad de las veces.

Medido con el bot de partidas enteras (red `n1`, 25 partidas por héroe el normal y 60 el novato; ±5 y ±3 puntos), con el Multi ya gastándose. La curva de la prueba subía un poco más que la
definitiva desde el piso 5 (26 y 16 %):

| | Antes | Ahora |
|---|---:|---:|
| Normal: supera el piso 4 | 85 % | 84 % |
| Normal: supera el piso 8 | 80 % | 73 % |
| Novato: supera el piso 1 | 54 % | 54 % |
| Novato: supera el piso 3 | 16 % | 10 % |
| Turnos de un combate normal en los pisos 3 a 6 | 2,3 | 2,7 |
| Turnos del jefe del piso 3 | 4,2 | 5,3 |

La Guerrera del bot casi no lo nota (92 % en los dos casos); el Mago es quien más (84 → 64 %).

### Primeros pisos (2026-12-25)

El usuario: «los primeros pisos, según las estadísticas de una persona, como que son pues fácil, inclusive con el mago». En las partidas guardadas en Supabase, los 72 combates
normales de los pisos 1 a 3 desde finales de noviembre no mataron a nadie, y seis de cada diez del piso 1 acabaron sin perder nada de vida; quien mata son los jefes. Por eso
solo suben los combates normales. Medido con un bot que juega partidas enteras (prueba varias formas de jugar cada turno y termina el combate cuatro veces con cada una; sin sucesos ni
fusiones), las mismas semillas antes y después, 100 partidas con el Mago y 50 con las otras dos (±5 y ±7 puntos):

| | Guerrera | Mago | Pícara |
|---|---:|---:|---:|
| Combates normales del piso 1 sin un rasguño | 57 → 51 % | 54 → 39 % | 73 → 66 % |
| Vida que queda al acabar el piso 1 | 71 → 68 % | 59 → 44 % | 69 → 64 % |
| Supera el piso 1 | 82 → 78 % | 68 → 61 % | 90 → 88 % |
| Supera el piso 3 | 68 → 62 % | 33 → 20 % | 64 → 48 % |

Con un jugador torpe (mira una carta por delante, 400 partidas por héroe), el piso 1 lo superan el 47, 30 y 65 % (antes 55, 45 y 74 %). Al bot lo mata sobre todo la Reina Micélida,
porque no entiende las Esporas. Un golpe del +35 % en el piso 1 dejaba al Mago en el 58 %: por eso se quedó en el 30 %.

Es la cuarta versión de la curva, todas del mismo día. Con la primera (×94 de vida en el piso 20), al subir las cartas épicas y legendarias y las
reliquias, el 42 % de las partidas del bot normal llegaba al piso 21; la segunda empezaba en ×1 en el piso 1. La tercera (pisos 3 y 4 a ×1,9 y ×2,3 de vida, y un 24 % más en el piso 5) se midió con cartas raras y doradas mucho
más frecuentes: al hacerlas raras de verdad (`RunState.BaseRarityWeight`, `Tuning.GoldenChance`), del piso 12 solo pasaba el 20 % de las partidas del bot
normal. Los pisos 1 y 2 se quedan como estaban; del 3 en adelante la cuesta es algo más suave para que una partida llegue igual de lejos que antes.

Medido con los bots, 150 de oro inicial. **Normal**, al jefe en cuanto se puede, 20 partidas por héroe (±11 puntos): supera el piso 1 el 98 %, el 3 el 83 %
y el 12 el 53 % (con la curva y el oro de antes, 100, 100 y 50 %). **Novato**, 60 por héroe: supera el piso 1 el 66 % (antes, 98 %).
En el piso 1 un combate dura 3,3 turnos y el 7 % acaba en uno solo (antes 2,2 y 31 %); el jefe le quita un 19 % de la vida al normal y un 30 % al novato
(antes, 9 % al novato). El oro de los combates de un piso pasa de unos 55 a unos 220.

## Mecánicas nuevas

| Mecánica | Regla |
|---|---|
| **Invocar** (intención «INV») | Añade esbirros al final del turno enemigo. No actúan el turno en que llegan. Nunca hay más de **3 enemigos vivos** en pantalla. Un enemigo grande (élite o jefe) ocupa lo que dos pequeños: formaciones 3 pequeños, 1 grande + 2 pequeños o 2 grandes. Si no cabe nadie, el invocador planifica su acción alternativa, y esa es la intención que ves. Cada invocador tiene un **máximo por combate** (Madre Larva 4, Rey Rata 5, Sierpe 4); después usa siempre la alternativa. |
| **Esbirro** | Enemigo invocado. **No da oro** y su muerte no alimenta Carroña. Los fragmentos del Cieno y la Plañidera resucitada sí dan oro, porque sustituyen a un enemigo del encuentro. |
| **Pinchos** | Tras cada carta tuya que le haga daño (vida o escudo), te inflige tantos puntos como acumulaciones, una vez por carta. Tu escudo lo absorbe. No es un ataque: no lo cambian señuelos ni reliquias de defensa. |
| **Desvío** y **Réplica** | Cada acumulación anula por completo un golpe. Si el golpe desviado fue durante una de tus cartas, al terminarla te devuelve su Réplica. Veneno y Fuego no se desvían. |
| **Blindaje** | Al empezar su turno conserva hasta tantas acumulaciones de escudo en lugar de perderlo. |
| **Carroña** | Cuando muere otro enemigo (que no sea un esbirro invocado) gana tantas acumulaciones de Fuerza y se cura el triple. |
| **Buche** | Las cartas que se ha tragado de tu descarte (o de tu pila de robo si el descarte está vacío). Vuelven a tu descarte cuando muere. |
| **Carga** y **Aturdido** | Prepara un golpe. Toda vida que pierda (cartas, veneno, reacciones) baja la Carga. Si llega a 0 antes de que actúe, queda Aturdido y pierde el golpe preparado. |
| **Vigilancia** | A partir de tu carta número acumulaciones + 1 de cada turno, cada carta que juegues le da 1 de Fuerza. |
| **Robar Fuerza** | Te quita Fuerza y se la queda. Si no tienes, gana una cantidad fija. |
| **Arrancar escudo** | Te quita un porcentaje de tu escudo antes de golpear y se lo queda. |
| **Muda** | Se quita Veneno, Marcado, Débil, Vulnerable, Frágil, Enredado, Congelado y los 4 elementos, y gana escudo por cada acumulación quitada. |
| **División** | Con la mitad de vida o menos planifica Dividirse. Al ejecutarlo muere y salen dos Cienos Menores con la mitad de su vida cada uno. |
| **Fases** | Cada élite nuevo y cada jefe nuevo en solitario cambia una vez al bajar a la mitad de vida. El cambio se aplaza mientras tenga Carga. |
| **Pareja de jefes** | El Sepulturero y la Plañidera reaccionan a la muerte del otro al instante (ver Los Hermanos Lápida). Hay victoria solo cuando caen los dos. |

## Piso 1: enemigos nuevos

### Normales

| Enemigo | Id | Vida | Identidad | Patrón (en bucle) | Hoja |
|---|---|---|---|---|---|
| Madre Larva | `madre_larva` | 44 | Invocadora | Puesta (invoca 1 Larva, B 5) → Escupitajo Pegajoso (A 6, Débil 1) → Puesta. Sin hueco o sin presupuesto: Nutrir Camada (aliados +2 Fuerza, cura 4 a todos). | `broodmother_sheet.png` |
| Erizo de Hueso | `erizo` | 40 | Pinchos (empieza con 2) | Rodar (A 7) → Erizarse (+2 Pinchos, B 6) → Lluvia de Púas (A 3×3) | `bonehog_sheet.png` |
| Sapo Glotón | `sapo` | 50 | Glotón | Lengüetazo (A 5, Débil 1) → Tragar (se traga 1 carta, B 6) → Panzazo (A 12) | `toad_sheet.png` |
| Cuervo Carroñero | `cuervo` | 32 | Carroña 2 | Picoteo (A 3×2) → Graznido (Vulnerable 2) → Picotazo al Ojo (A 9) | `crow_sheet.png` |
| Rata de Cripta | `rata` | 20 | Manada | Mordisco de Manada (A 2 + 1 por otra Rata viva, se recalcula tras cada carta) ×2 → Chillido (+1 Fuerza ella y sus aliados). Solo sale en grupo o invocada. | `rat_sheet.png` |
| Escarabajo Acorazado | `escarabajo` | 36 | Blindaje 12 | Enroscarse (B 8) → Cornada (A 8) → Embestida Acorazada (A 4 + la mitad de su escudo) | `beetle_sheet.png` |
| Cieno Mayor | `cieno` | 54 | División | Engullir (A 9) → Baba Pegajosa (A 5, Enredado 1) → Gelificarse (B 10). Con ≤ 50 %: Dividirse. | `ooze_sheet.png` |

### Esbirros

| Enemigo | Id | Vida | Patrón | Oro | Hoja |
|---|---|---|---|---|---|
| Larva | `larva` | 9 | Roer (A 3) ×2 → Endurecerse (+1 Fuerza, B 3) | No | `larva_sheet.png` |
| Cieno Menor | `cieno_menor` | mitad del Cieno (14 suelto) | Mordisco Viscoso (A 5) → Glóbulo (A 3, Frágil 1) | Sí | `ooze_small_sheet.png` |
| Víbora | `vibora` | 12 | Colmillo Venenoso (A 3, Veneno 2) → Acechar (+1 Fuerza, B 4) | No | `viper_sheet.png` |

### Élites

| Enemigo | Id | Vida | Identidad | Patrón | Fase (≤ 50 %, una vez) | Hoja |
|---|---|---|---|---|---|---|
| Rey Rata | `rey_rata` | 84 | Plaga | Llamar a la Plaga (invoca 2 Ratas de 16 PV, o 1 si solo cabe una; B 6) → Mordisco Real (A 10) → Festín de la Corte (cura 5 a todos, ratas +1 Fuerza) → Latigazo de Colas (A 4×3). Sin hueco: Arenga Real (corte +2 Fuerza, B 6). | Furia de la Plaga: +3 Fuerza y otra Rata | `ratking_sheet.png` |
| Coloso de la Forja | `coloso` | 96 | Golpe cargado | Pisada de Hierro (A 7, B 7) → Avivar la Caldera (Carga 16) → Martillo Pilón (A 24; si le quitas 16 de vida antes, queda Aturdido) | Sobrecalentar (+2 Fuerza, B 10); después Carga 20 y Martillo 28 | `colossus_sheet.png` |
| Duelista Espectral | `duelista` | 80 | Desvío 1, Réplica 6 | En Guardia (+1 Desvío, B 5) → Estocada (A 11) → Finta y Réplica (A 5×2, +1 Desvío) → Flecha (A 13) | Segundo Aliento: +2 Desvío y +2 Fuerza | `duelist_sheet.png` |

### Jefes

**El Gran Inquisidor** (`inquisidor`, 144 PV, `inquisitor_sheet.png`). Empieza con Vigilancia 3, así que castiga desde tu 4.ª carta de cada turno.

- Fase 1: Edicto (Débil 2, B 10) → Confiscación (te roba toda la Fuerza; si no tienes, gana 2; Frágil 2) → Veredicto (A 5×3) → Juicio (te arranca el 50 % del escudo, A 12) → Expiación (2 Heridas en tu pila de robo, B 8).
- Con ≤ 50 %, Auto de Fe: Vigilancia pasa a 2, +2 Fuerza, B 12, y reinicia el ciclo.
- Fase 2: Veredicto → Juicio (A 14) → Confiscación → Hoguera (A 18, 1 Herida en el descarte).
- Combos contra estrategias: Confiscación seguida de Veredicto suma tu Fuerza robada a los 3 golpes. Juicio castiga acumular escudo. Las Heridas atascan la mano. Vigilancia castiga vaciar la mano en un turno.

**La Sierpe Mudapiel** (`sierpe`, 132 PV, `serpent_sheet.png`).

- Fase 1: Llamar a la Nidada (invoca 1 Víbora, B 6; sin hueco Siseo: Víboras +2 Fuerza, B 6) → Colmillos (A 7, Veneno 3) → Constricción (A 10, Enredado 1) → Muda (2 de escudo por acumulación, máx. 30).
- Con ≤ 50 %, Piel Nueva: Muda sin escudo, se cura 15, +2 Fuerza, y reinicia el ciclo.
- Fase 2: Nidada Furiosa (2 Víboras) → Mordisco Letal (A 14, Veneno 4) → Muda → Coletazo (A 4×3).
- Combos contra estrategias: Muda anula el veneno y los elementos acumulados (la estrategia del Mago y la Pícara) y los convierte en escudo. Las Víboras no dan oro.

**Los Hermanos Lápida**: pareja de jefes enlazados (combate `lapida`, hojas `gravedigger_sheet.png` y `mourner_sheet.png`).

| | El Sepulturero (`sepulturero`, 84 PV) | La Plañidera (`planidera`, 64 PV) |
|---|---|---|
| Juntos (ciclo de 3, sincronizado) | Cavar Trinchera (B 8, a ella B 10) → Palazo (A 9) → Réquiem (A 4×2) | Lamento (Débil 1, Frágil 1, a él +1 Fuerza) → Alarido (A 3×2, 1 Herida) → Réquiem (A 4×2) |
| Si cae el otro | Cavar Tumba (Carga 16) → Exhumar: la desentierra con 32/64 PV, una vez por combate. Si le quitas 16 de vida mientras cava, queda Aturdido y no hay resurrección. Después, una vez, Duelo (+3 Fuerza, B 10). | Alma en Pena, al instante: gana la Fuerza de él + 3, se cura 20, B 10. |
| Solo | Palazo Brutal (A 14) → Losa (A 8, Frágil 2) | Grito de Ultratumba (A 7×2) → Maldición (Débil 2, Vulnerable 2) → Llanto Final (A 16) |

- Los dos Réquiem caen el mismo turno: un golpe doble anunciado cada 3 turnos.
- La resucitada vuelve a enlazarse con él, así que también absorbe su alma si después cae el Sepulturero.
- Matarlos el mismo turno evita todas las reacciones.

### Grupos nuevos (piso 1, vida ×0,8)

| Grupo | Clave | Miembros | Sinergia |
|---|---|---|---|
| La Plaga | `plaga` | 3 Ratas de Cripta | Cuantas más quedan vivas, más fuerte muerde cada una. |
| Festín de Carroña | `carrona` | Madre Larva + Cuervo | La Madre te entretiene con su camada; si ella cae, el Cuervo se ceba con su cuerpo. |
| Banquete del Pantano | `pantano` | Sapo + Babosa Ácida | La Babosa corroe tu escudo mientras el Sapo se traga tus cartas. |
| Bandada Hambrienta | `bandada` | Cuervo + Murciélago Vampiro | El Murciélago te desangra; si cae, el Cuervo se alimenta de él. |
| Fortín de Pinchos | `fortin` | Escarabajo + Erizo | El Escarabajo acumula escudo y el Erizo castiga cada carta que lo daña. |
| Cripta Infestada | `cripta` | Gusano de Tumba + 2 Ratas | El Gusano te envenena mientras las ratas muerden en manada. |

### Tiradas del piso 1 con `Expanded`

- **Combate:**
  - Con probabilidad 0,35 sale una pareja o grupo al azar: las 5 parejas originales del piso 1 y los 6 grupos nuevos.
  - Si no, un enemigo suelto entre los 11 normales originales y los 6 normales nuevos (todos salvo la Rata).
- **Élite:** uno de los 5 originales o de los 3 nuevos.
- **Jefe:** se elige por semilla entre Reina Micélida, La Tejedora, Caballero Hueco, El Gran Inquisidor, La Sierpe Mudapiel y Los Hermanos Lápida.

**Pruebas:**
- Combates: 1-11 normales originales, 12-17 parejas originales, 18-24 normales nuevos (incluida la Rata) y 25-30 grupos.
- Élites: 1-5 originales, 6-8 nuevos.
- Jefes: 1-3 originales, 4-6 nuevos.
- Los índices de la expansión (los de los pisos 1, 2 y 3, ver abajo) funcionan en todos los pisos: crean ese contenido en el piso actual, para poder probarlo sin llegar a su piso.

## Piso 2: enemigos nuevos

Solo salen en el piso 2 (`MinFloor = MaxFloor = 2`). Las vidas de esta sección ya son las del piso 2 (base × 1,15);
los números de los patrones son los de base, como en el resto del documento (en el piso 2 se multiplican por 1,15).

### Mecánicas nuevas del piso 2

| Mecánica | Regla |
|---|---|
| **Amparo** | Cada golpe que recibe hace tantos puntos de daño menos como acumulaciones (antes del escudo). Se pierde al empezar el siguiente turno enemigo: protege durante tu turno. Castiga los golpes pequeños y muchos (dagas). |
| **Rito** | Al terminar cada una de sus acciones gana tanta Fuerza como Rito tenía al empezarla (no el turno en que lo consigue). |
| **Rencor** | Al morir te inflige tantos puntos como acumulaciones. Tu escudo lo absorbe; no es un ataque. Mátalo con escudo puesto o antes de que crezca. |
| **Cicatrización** | Al terminar su turno se cura tanto como acumulaciones, salvo si tiene Fuego o Veneno en ese momento. |
| **Cabezas** | Mordisco Múltiple golpea una vez por cabeza. Un solo golpe que le quite 20 o más de vida le corta una (mínimo 2, máximo 8). |
| **Reflejo** | Cada golpe que le quite 15 o más de vida gasta 1 acumulación y te devuelve la mitad de esa vida al terminar tu carta (tu escudo lo absorbe). Fuera de tus cartas no refleja. |
| **Ansia de Sangre** | La primera vez de cada turno que pierdes vida (por cualquier causa) gana tantas acumulaciones de Fuerza. |
| **Sangrado** (perjuicio del héroe) | Pierdes 1 de vida por cada carta que juegues, sin que el escudo lo pare. Baja 1 al final de tu turno. |
| **Necrosis** (perjuicio del héroe) | Tus curaciones no hacen nada (tampoco el exceso convertido en escudo). Baja 1 al final de tu turno. |
| **Ilusiones atadas** | Las Ilusiones se desvanecen en cuanto muere la Ilusionista que las invocó. |
| **Ofrenda Oscura** | Mata a su esbirro con más Fuerza, se queda esa Fuerza más 2 y se cura. Si matas a sus esbirros antes, la intención pasa al instante a Castigo Abisal. |
| **Espejo Maldito** | Te pasa su Veneno, Débil y Vulnerable (las reliquias que bloquean perjuicios siguen funcionando) y pierde su Marcado. |
| **Cosecha de Almas** | Su daño sube 3 por cada esqueleto suyo destruido en el combate; se recalcula tras cada carta. |
| **Robo de vida** | Se cura tanta vida como te quita con ese ataque. |

Sangrado y Necrosis son términos del glosario: se resaltan en las intenciones y explican su regla. El resto de estados nuevos
se explican en los paneles de estado del enemigo, como los del piso 1.

### Normales

| Enemigo | Id | Vida (piso 2) | Identidad | Patrón (en bucle) | Hoja |
|---|---|---|---|---|---|
| Centinela Rúnico | `centinela` | 64 | Amparo | Mazazo Rúnico (A 10) → Runa de Amparo (Amparo 4 a él y a sus aliados, B 6) → Descarga Rúnica (A 5×2) | `sentinel_sheet.png` |
| Fanático del Abismo | `fanatico` | 57 | Rito | Rito Oscuro (Rito 2, B 6; solo el primer turno) → Puñal Ritual (A 7) → Tajo de Sangre (A 3×2) → Puñal Ritual… | `zealot_sheet.png` |
| Sombra Rencorosa | `sombra` | 43 | Rencor (empieza con 6) | Zarpa Umbría (A 7, Débil 1) → Rencor Creciente (+4 Rencor, B 8) → Desgarro (A 4×2) | `shade_sheet.png` |
| Sanguijuela Gigante | `sanguijuela` | 50 | Sangrado | Ventosa (A 6, Sangrado 2) → Succión (A 7, roba vida) → Coágulo (B 10) | `leech_sheet.png` |
| Trol de Cloaca | `trol` | 64 | Cicatrización (empieza con 3) | Garrotazo (A 11) → Lamer Heridas (+1 Cicatrización, B 8) → Zarpazo Doble (A 5×2) | `troll_sheet.png` |
| Ilusionista | `ilusionista` | 46 | Espejismo | Desdoblarse (invoca 1 Ilusión, B 5) → Rayo Prismático (A 10) → Destello Cegador (A 4, Débil 1). Sin hueco o sin presupuesto (4 por combate): Brillo Hipnótico (Débil 1, Vulnerable 1, B 5). | `illusionist_sheet.png` |

### Esbirros

| Enemigo | Id | Vida (piso 2) | Patrón | Oro | Hoja |
|---|---|---|---|---|---|
| Ilusión | `ilusion` | 11 | Golpe Ilusorio (A 5) → Parpadeo (+1 Desvío, sin Réplica). Se desvanece si muere la Ilusionista. | No | `illusion_sheet.png` |
| Esqueleto Alzado | `esqueleto` | 18 | Tajo Oxidado (A 6) → Golpe de Escudo (A 3, B 5) | No | `skeleton_sheet.png` |
| Esquirla de Espejo | `esquirla` | 13 | Rencor 4. Destello Cortante (A 5) → Refractar (+1 Fuerza, B 3) | No | `shard_sheet.png` |

### Élites

| Enemigo | Id | Vida (piso 2) | Identidad | Patrón | Fase (≤ 50 %, una vez) | Hoja |
|---|---|---|---|---|---|---|
| Paladín Caído | `paladin` | 101 | Juramento | Escudo de Fe (Amparo 5, B 10) → Martillo del Juicio (A 14) → Condena (A 6×2, Vulnerable 1) | Juramento Roto: Rito 2 y +2 Fuerza; después Furia Impía (A 5×3) → Martillo del Juicio (A 16) → Grito Profano (Débil 2, B 8) | `paladin_sheet.png` |
| Condesa Carmesí | `condesa` | 96 | Vampiresa (Ansia de Sangre 1) | Beso Carmesí (A 8, roba vida) → Corte Sangrante (A 4×2, Sangrado 2) → Velo de Niebla (B 12, Débil 1) → Dentellada Carmesí (A 12) | Hambre Eterna: se cura 15, +1 Ansia de Sangre, llama a un Murciélago Vampiro (60 % de vida, no da oro); después Beso (A 9) → Corte (A 5×2) → Llamar a la Colonia (otro murciélago, B 8; sin hueco, Velo de Niebla) → Dentellada (A 14) | `countess_sheet.png` |
| Sumo Sacerdote del Abismo | `sacerdote` | 94 | Ofrenda | Llamada al Abismo (invoca un Fanático del Abismo con la mitad de vida, B 6; sin hueco Bendición Abisal: aliados +1 Rito, B 6) → Daga Ceremonial (A 10) → Ofrenda Oscura (sacrifica a su Fanático más fuerte: su Fuerza + 2, se cura 12; sin víctima Castigo Abisal, A 13) → Llamas del Abismo (A 5×2, Débil 1). Como mucho 3 fanáticos por combate. | Ascensión: Rito 2, B 10, y reinicia el ciclo | `highpriest_sheet.png` |

### Jefes (sustituyen al Señor de la Cripta en el piso 2)

**El Nigromante** (`nigromante`, 151 PV, `necromancer_sheet.png`). Invoca Esqueletos Alzados (como mucho 6 por combate).

- Fase 1: Alzar Huesos (2 Esqueletos, o 1 si solo cabe uno, B 8; sin hueco Orden de Hueso: aliados +2 Fuerza, B 8) → Toque Necrótico (A 9, Necrosis 2) → Cosecha de Almas (A 6 + 3 por esqueleto destruido) → Muro de Huesos (B 12, esqueletos B 6).
- Con ≤ 50 %, Danza Macabra: alza hasta 2 Esqueletos, +2 Fuerza, B 12, y reinicia.
- Fase 2: Cosecha de Almas (A 8 + 3 por esqueleto) → Toque Necrótico (A 11, Necrosis 3) → Alzar Huesos.
- Combos contra estrategias: Necrosis anula la curación (la Guerrera y las reliquias de curación); matar esqueletos alimenta la Cosecha, dejarlos vivos te desangra.

**La Hidra de la Cisterna** (`hidra`, 172 PV, `hydra_sheet.png`). Empieza con 3 Cabezas y Cicatrización 5.

- Ciclo: Mordisco Múltiple (A 4 por cabeza; se recalcula al instante si le cortas una) → Aliento Ácido (A 8, Frágil 2) → Sumergirse (B 14).
- A 2/3 de vida, Cabezas Nuevas: +2 Cabezas y +2 Cicatrización. A 1/3, Furia de la Hidra: +2 Cabezas, +2 Fuerza, B 12. Ninguna de las dos avanza su ciclo.
- Combos contra estrategias: la Cicatrización castiga los mazos lentos y el Fuego o el Veneno la detienen (Mago y Pícara); los golpes de 20 o más le cortan cabezas (Guerrera); el Débil reduce cada mordisco.

**La Reina de los Espejos** (`reina_espejos`, 149 PV, `mirrorqueen_sheet.png`). Empieza con Reflejo 2. Invoca Esquirlas de Espejo (como mucho 6).

- Fase 1: Fragmentar (2 Esquirlas, B 6; sin hueco Brillo Prismático: aliados +2 Fuerza, B 6) → Corte Prismático (A 6×2) → Espejo Maldito (te pasa su Veneno, Débil y Vulnerable, +1 Reflejo, B 10) → Rayo Especular (A 15).
- Con ≤ 50 %, Mil Reflejos: +2 Reflejo, +2 Fuerza y una Esquirla, y reinicia.
- Fase 2: Corte Prismático (A 7×2) → Fragmentar → Rayo Especular (A 18) → Espejo Maldito.
- Combos contra estrategias: Reflejo castiga los golpes enormes (gasta sus cargas con golpes de 15 justos antes de descargar los grandes); Espejo Maldito castiga acumular Veneno y perjuicios; las Esquirlas te cortan al romperse (Rencor), así que el daño en área sin escudo sale caro.

### Grupos nuevos (piso 2, vida ×0,8)

| Grupo | Clave | Miembros | Sinergia |
|---|---|---|---|
| Cónclave Abisal | `conclave` | Fanático + Centinela | El Centinela ampara al Fanático mientras su Rito lo hace más fuerte cada turno. |
| Festín de Sangre | `sangre` | Sanguijuela + Murciélago Vampiro | La Sanguijuela te hace sangrar con cada carta y el Murciélago se cura con tu sangre. |
| Teatro de Sombras | `teatro` | Ilusionista + Sombra | Las Ilusiones te distraen mientras la Sombra acumula Rencor. |
| Cloaca Infecta | `cloaca` | Trol + Babosa Ácida | La Babosa corroe tu escudo y el Trol cicatriza sus heridas: quémalo o envenénalo. |
| Coro de Lamentos | `coro` | 2 Sombras | Si las matas a la vez con poco escudo, su Rencor te hará pedazos. |
| Forja Rúnica | `forja` | Centinela + Cráneo Ígneo | El Centinela ampara al Cráneo Ígneo, que no para de atacar. |

### Tiradas del piso 2 con `Expanded`

- **Combate:**
  - Con probabilidad 0,5 (la del original en el piso 2) sale una pareja o grupo: las 6 parejas originales (incluida la Trampa del Tesoro) y los 6 grupos nuevos.
  - Si no, un enemigo suelto entre los 11 normales originales y los 6 normales nuevos del piso 2.
- **Élite:** uno de los 5 originales o de los 3 nuevos del piso 2.
- **Jefe:** uno de los 3 jefes nuevos del piso 2, por semilla (`PyRandom(semilla · primo ^ 0xB0552)`, independiente del jefe del piso 1).

**Pruebas:**
- Combates: 31-36 normales del piso 2 (Centinela, Fanático, Sombra, Sanguijuela, Trol, Ilusionista) y 37-42 grupos del piso 2. Las etiquetas acaban en «(piso 2)».
- Élites: 9-11 (Paladín, Condesa, Sumo Sacerdote).
- Jefes: 7-9 (El Nigromante, La Hidra de la Cisterna, La Reina de los Espejos). La fila se llama «Jefe forzado».

### Balance

Primera pasada medida con simulaciones (`Tools/DomainSmoke` y un arnés que juega la primera carta jugable de los mazos
iniciales, 30-60 semillas × 3 héroes). Con daño extra +4 por carta, los jefes del piso 2 se ganan el 54-67 % de las veces,
frente al 41-82 % de los jefes del piso 1 llevados al piso 2. Los élites nuevos quedan en el rango de los originales; la
Condesa es la más dura para la Guerrera, porque su Ansia de Sangre se alimenta de la vida que ella misma se quita.
La Reina de los Espejos es el jefe que más castiga los mazos de golpes enormes, por diseño. Todos los números están en
`EnemyCatalog.Floor2.cs` y `EnemyPatterns.Floor2.cs`.

## Piso 3: enemigos nuevos

Una ciudadela helada: hielo, acero escarchado, magia del vacío y relojería. Solo salen en el piso 3 (`MinFloor = MaxFloor = 3`).
Las vidas de esta sección ya son las del piso 3 (base × 1,3); los números de los patrones son los de base, como en el resto
del documento (en el piso 3 se multiplican por 1,3).

### Mecánicas nuevas del piso 3

| Mecánica | Regla |
|---|---|
| **Pendón** | Mientras vive, cada golpe de sus aliados hace tantos puntos de daño más como acumulaciones. Los aliados lo muestran como **Inspiración** (suma del Pendón de los demás enemigos vivos). Se recalcula al instante: cuando cae el portador, cuando llega un aliado nuevo y antes de cada acción enemiga. Su propio Pendón no le afecta a él. |
| **Cólera** | Cada golpe que le quita vida le da tanta Fuerza como acumulaciones. Pierde esa Fuerza al terminar su siguiente acción. Los golpes que solo quitan escudo, el Veneno y el Fuego no la activan. Castiga los muchos golpes pequeños. |
| **Perforante** | Los golpes de ese ataque ignoran tu escudo (y no lo gastan). Señuelos y reliquias que cambian el daño recibido siguen funcionando. |
| **Inmortal** | El Rey Liche no baja de 1 de vida mientras viva una Filacteria. Si la Filacteria cae durante una carta, deja de ser Inmortal al terminar esa carta. |
| **Cuerda** | Campanada golpea una vez por acumulación y después la deja en 1. Cada Autómata montado por El Relojero le da 1 al terminar su acción. |
| **Rebobinar** | Recupera toda la vida que perdió desde que empezó tu turno (cartas, veneno, reacciones). Ese turno conviene defenderse en lugar de atacar. |
| **Agotamiento** (perjuicio del héroe) | Empiezas cada turno con 1 de maná menos. Baja 1 al final de tu turno. |
| **Congelación** (perjuicio del héroe) | Al terminar tu turno pierdes 1 de vida por cada carta que te quede en la mano (también Heridas y Moho), sin que el escudo lo pare. Baja 1 al final de tu turno. |
| **Tríos** | Como en el original, en el piso 3 una de cada cuatro peleas de pareja o grupo trae un tercer enemigo (vida ×0,8): uno de los 11 normales originales o de los 6 normales del piso 3 que no esté ya en el grupo. |

Agotamiento y Congelación son términos del glosario: se resaltan en las intenciones y explican su regla. El resto se
explica en los paneles de estado del enemigo.

### Normales

| Enemigo | Id | Vida (piso 3) | Identidad | Patrón (en bucle) | Hoja |
|---|---|---|---|---|---|
| Abanderado Helado | `abanderado` | 59 | Pendón 2 | Asta Helada (A 8) → Alzar el Pendón (+1 Pendón, B 8) → Carga del Pendón (A 5×2). Solo sale acompañado (grupos y tríos). | `bannerman_sheet.png` |
| Bárbaro de la Ventisca | `barbaro` | 67 | Cólera 1 | Hachazo (A 10) → Grito de Guerra (+1 Cólera, B 6) → Torbellino (A 4×3) | `barbarian_sheet.png` |
| Arcanista del Vacío | `arcanista` | 52 | Agotamiento | Drenar Maná (A 6, Agotamiento 1) → Orbe del Vacío (A 11) → Barrera Arcana (B 12) | `voidmage_sheet.png` |
| Cazador Glacial | `cazador` | 57 | Perforante | Jabalina de Hielo (A 8, Perforante) → Acechar en la Nieve (+1 Fuerza, B 6) → Ráfaga de Virotes (A 3×3) | `frosthunter_sheet.png` |
| Ánima Helada | `anima` | 46 | Congelación | Toque Gélido (A 6, Congelación 2) → Velo de Escarcha (B 10, Débil 1) → Carámbanos (A 4×2) | `frostwisp_sheet.png` |
| Ensamblador | `ensamblador` | 54 | Taller | Ensamblar (monta 1 Autómata, B 6; sin hueco o sin presupuesto, 3 por combate: Ajustar Tuercas, aliados +2 Fuerza, B 6) → Llave Inglesa (A 9) → Chispazo (A 5, Frágil 1) | `tinkerer_sheet.png` |

### Esbirros

| Enemigo | Id | Vida (piso 3) | Patrón | Oro | Hoja |
|---|---|---|---|---|---|
| Autómata de Cuerda | `automata` | 18 | Perno (A 3, Perforante) → Dar Cuerda (+1 Fuerza, B 3). Si lo montó El Relojero, le da 1 de Cuerda cada vez que actúa. | No | `automaton_sheet.png` |
| Escudero | `escudero` | 23 | Escudo en Alto (B 5, aliados B 4) → Lanzada (A 5) | No | `squire_sheet.png` |
| Filacteria | `filacteria` | 52 | Pulso Helado (B 6, aliados B 10) → Latido Vital (cura 6 a todos). Mientras viva, El Rey Liche es Inmortal. | Sí la del combate; no la que se forja en la fase | `phylactery_sheet.png` |

### Élites

| Enemigo | Id | Vida (piso 3) | Identidad | Patrón | Fase (≤ 50 %, una vez) | Hoja |
|---|---|---|---|---|---|---|
| Comandante de la Ciudadela | `comandante` | 111 | Mando (Pendón 1) | Llamar a la Guardia (1 Escudero, B 6; sin hueco Formación Cerrada: B 10, aliados B 8) → Estocada de Mando (A 12) → Toque de Corneta (+1 Pendón, B 8) → Lanza Perforante (A 10, Perforante). Como mucho 3 escuderos. | Última Carga: +2 Fuerza, +1 Pendón y otro Escudero; después Estocada A 14 y Lanza A 12 | `commander_sheet.png` |
| Wendigo | `wendigo` | 119 | Hambre (Cólera 1) | Zarpazo Doble (A 5×2) → Aullido Gélido (Congelación 2, Débil 1, B 8) → Devorar (A 11, roba vida) | Hambre Insaciable: se cura 15, +1 Cólera y +2 Fuerza; después Zarpazo A 6×2 y Devorar A 13 | `wendigo_sheet.png` |
| Cronomante | `cronomante` | 114 | Tiempo | Ralentizar (A 8, Agotamiento 1) → Paradoja (A 5×3) → Rebobinar (recupera la vida que le quites ese turno, B 8) → Golpe Anticipado (A 15) | Bucle Temporal: rebobina y +2 Fuerza; después Paradoja A 6×3 y Golpe A 17 | `chronomancer_sheet.png` |

### Jefes (sustituyen al Señor de la Cripta en el piso 3)

**El Rey Liche** (`liche`, 169 PV, `lichking_sheet.png`). El combate empieza con su Filacteria (52 PV, `phylactery_sheet.png`).

- Inmortal: mientras viva la Filacteria no baja de 1 de vida. La Filacteria le da escudo y los cura a los dos.
- Fase 1: Ventisca (A 4×3, Congelación 1) → Lanza Gélida (A 11, Perforante) → Mortaja de Hielo (B 14, Filacteria B 8) → Toque del Vacío (A 8, Agotamiento 1).
- Con ≤ 50 %: si la Filacteria ya cayó, Ritual de la Filacteria (forja otra, una vez, B 12); si no, Furia del Liche (+3 Fuerza, B 12). Reinicia.
- Fase 2: Lanza Gélida (A 13) → Ventisca (A 5×3, Congelación 2) → Toque del Vacío (A 10, Agotamiento 1).
- Combos contra estrategias: Perforante atraviesa el escudo de la Guerrera; Agotamiento te deja cartas sin jugar y Congelación te las cobra. Hay que romper la Filacteria antes de poder rematarlo.

**El Relojero** (`relojero`, 182 PV, `clockmaker_sheet.png`). Empieza con Cuerda 2. Monta Autómatas de Cuerda (como mucho 4).

- Fase 1: Montar Autómatas (2, o 1 si solo cabe uno, B 8; sin hueco Engrasar Engranajes: aliados +2 Fuerza, B 8) → Manecillas (A 6×2) → Detener el Tiempo (Agotamiento 1, B 12) → Campanada (A 4 por cada Cuerda; después le queda 1).
- Con ≤ 50 %, Hora Cero: +2 Fuerza, +2 Cuerda y hasta dos Autómatas. Reinicia.
- Fase 2: el mismo ciclo con Manecillas A 7×2 y Agotamiento 2.
- Combos contra estrategias: cada Autómata vivo le da cuerda cada turno; con dos autómatas vivos, la primera Campanada golpea 6 veces. Sus pernos son Perforantes. Romperlos pronto es la clave.

**La Dragona de Escarcha** (`dragona`, 192 PV, `frostdragon_sheet.png`). Empieza con Blindaje 12.

- Fase 1: Aliento Gélido (A 4×3, Congelación 2) → Garra Perforante (A 11, Perforante) → Plegar las Alas (B 18) → Coletazo Glaciar (A 17).
- Con ≤ 50 %, Furia Glacial: pierde el Blindaje y gana Cólera 2 y +2 Fuerza. Reinicia.
- Fase 2: Aliento Gélido (A 5×3, Congelación 2) → Garra Perforante (A 13) → Coletazo Glaciar (A 19).
- Combos contra estrategias: el Blindaje castiga los mazos lentos y Perforante el escudo; en la fase 2, la Cólera castiga los muchos golpes pequeños (Pícara).

### Grupos nuevos (piso 3, vida ×0,8)

| Grupo | Clave | Miembros | Sinergia |
|---|---|---|---|
| Guardia de la Ciudadela | `guardia` | Abanderado + Cazador | El Pendón se suma a las jabalinas del Cazador, que atraviesan tu escudo. |
| Horda de la Ventisca | `horda` | Abanderado + Bárbaro | El Abanderado inspira al Bárbaro, y cada golpe pequeño que le das al Bárbaro lo enfurece más. |
| Taller del Vacío | `taller` | Ensamblador + Gólem de Musgo | El Gólem cubre al Ensamblador mientras sus Autómatas te disparan. |
| Tormenta Blanca | `tormenta` | Ánima + Arcanista | Con menos maná te quedan más cartas en la mano, y la Congelación te las cobra. |
| Patrulla Helada | `patrulla` | Cazador + Ojo Vigilante | El Ojo te deja Vulnerable y la jabalina del Cazador atraviesa tu escudo. |
| Vanguardia Infernal | `vanguardia` | Abanderado + Diablillo | El Diablillo no para de atacar y cada golpe lleva el Pendón. |

Todos los grupos son parejas, así que la tirada de trío siempre tiene sitio para el tercero.

### Tiradas del piso 3 con `Expanded`

- **Combate:**
  - Con probabilidad 0,6 (la del original en el piso 3) sale una pareja o grupo: las 6 parejas originales y los 6 grupos nuevos.
    Después, con probabilidad 0,25 (la tirada de trío del original), se suma un tercer enemigo de los 11 normales originales y
    los 6 normales del piso 3, sin repetir un miembro.
  - Si no, un enemigo suelto entre los 11 normales originales y los 5 normales del piso 3 que salen solos (todos salvo el Abanderado).
- **Élite:** uno de los 5 originales o de los 3 nuevos del piso 3.
- **Jefe:** uno de los 3 jefes nuevos del piso 3, por semilla (`PyRandom(semilla · primo ^ 0xB0553)`, independiente de los otros pisos).

**Pruebas:**
- Combates: 43-48 normales del piso 3 (Abanderado, Bárbaro, Arcanista, Cazador, Ánima, Ensamblador) y 49-54 grupos del piso 3. Las etiquetas acaban en «(piso 3)».
- Élites: 12-14 (Comandante, Wendigo, Cronomante).
- Jefes: 10-12 (El Rey Liche, El Relojero, La Dragona de Escarcha).

### Balance

Medido con el mismo arnés que el piso 2 (primera carta jugable de los mazos iniciales, 30-40 semillas × 3 héroes).
Con daño extra +4 por carta, los jefes del piso 3 se ganan el 27-35 % de las veces; los jefes de los pisos 1 y 2 llevados al
piso 3, entre el 12 y el 100 %. Con +8 (un mazo algo mejor), 46-58 % frente a 42-100 %. Son algo más duros que la media, como
corresponde al jefe del piso. Los élites nuevos quedan en el rango de los del piso 2. Los grupos nuevos se ganan el 93 % de
las veces, frente al 95 % de las parejas originales; con trío, el 63 % frente al 58 %. Todos los números están en
`EnemyCatalog.Floor3.cs` y `EnemyPatterns.Floor3.cs`.

## Piso 4: enemigos nuevos

La Forja en Llamas (23-12-2026): metal fundido, brasas, ceniza y hierro. Salen en el piso 4 y en los pisos pares siguientes
(`EnemyCatalog.RosterFloor`). Las vidas de esta sección ya son las del piso 4 (base × 1,45); los números de los patrones son los de base,
como en el resto del documento (en el piso 4 se multiplican por 1,45).

### Mecánicas nuevas del piso 4

| Mecánica | Regla |
|---|---|
| **Ascuas** (perjuicio del héroe) | Al terminar tu turno te hacen tanto daño como acumulaciones y se quedan en la mitad. Tu escudo lo para. |
| **Piel Ardiente** | Cada carta tuya que le haga daño te deja tantas Ascuas como acumulaciones. Castiga los muchos golpes pequeños en cartas distintas. |
| **Costra** | Cada carta que repitas en el mismo turno le da tanto escudo como acumulaciones. Castiga los mazos de una sola carta. |
| **Presión** | Llamarada golpea una vez por acumulación y después la deja en 1. Cada carta tuya que le quite vida le baja 1. |
| **Arma** | La que está forjando El Herrero. Cada golpe tuyo que le dé (aunque lo pare su escudo) le quita 1; con 0, el turno siguiente ataca con los puños. |
| **Rescoldo** | Al llegar a 0 de vida renace con el 40 % y gasta 1. Pierde la acción que tenía preparada y gana 2 de Fuerza. |
| **Detonar** | El golpe suma las Ascuas que te queden al actuar (ya reducidas a la mitad). |
| **Buche** | Las cartas que se traga el Horno vuelven a tu descarte cuando muere (la regla del piso 1); cada una es un golpe más de Bocanada. |

Ascuas es un término del glosario: se resalta en las intenciones y explica su regla. El resto se explica en los paneles de
estado del enemigo.

### Normales

| Enemigo | Id | Vida (piso 4) | Identidad | Patrón (en bucle) | Hoja |
|---|---|---|---|---|---|
| Fundidor | `fundidor` | 69 | Metal Fundido | Cazo de Metal (A 7, Ascuas 4) → Avivar el Horno (+1 Fuerza, B 8) → Salpicadura (A 3×3) | `smelter_sheet.png` |
| Sabueso de Brasas | `sabueso` | 60 | Piel Ardiente 1 | Mordisco Ardiente (A 9) → Salto de Brasas (A 5×2) → Aullido de Fuego (+1 Piel Ardiente, B 7) | `emberhound_sheet.png` |
| Yunque Andante | `yunque` | 78 | Costra 4 | Caída a Plomo (A 12) → Templarse (B 13) → Tañido (A 6, Débil 1) | `anvil_sheet.png` |
| Fuelle Viviente | `fuelle` | 58 | Presión 1 | Tomar Aire (+4 Presión, aliados +1 Fuerza, B 6) → Embestida (A 8) → Llamarada (A 4 por cada Presión; después le queda 1) | `bellows_sheet.png` |
| Carcelero de la Forja | `carcelero` | 66 | Cadenas | Cadena al Rojo (A 8, Ascuas 2) → Grilletes (Enredado 1, B 8) → Arrastrar (te quita la mitad del escudo y se lo queda, A 8) | `jailer_sheet.png` |
| Salamandra de Lava | `salamandra` | 63 | Come Fuego | Escupitajo de Lava (A 5, Ascuas 5) → Coletazo Ardiente (A 10) → Festín de Fuego (se cura 5 y 2 más por cada Ascua que tengas, B 6) | `salamander_sheet.png` |

### Esbirros

| Enemigo | Id | Vida (piso 4) | Patrón | Oro | Hoja |
|---|---|---|---|---|---|
| Ascuilla | `ascuilla` | 14 | Chisporroteo (A 4) → Avivarse (+1 Fuerza, B 3). Al morir te deja 2 Ascuas. | No | `cinderling_sheet.png` |
| Coraza Animada | `coraza` | 26 | Alzar el Escudo (B 5, aliados B 5) → Tajo Hueco (A 6) | No | `livingmail_sheet.png` |
| Aprendiz de la Forja | `aprendiz` | 23 | Pasar el Hierro (B 5) → Tenazas Calientes (A 4, Ascuas 1). Cada vez que actúa, el arma que forja su Herrero gana 1. | No | `apprentice_sheet.png` |

### Élites

| Enemigo | Id | Vida (piso 4) | Identidad | Patrón | Fase (≤ 50 %, una vez) | Hoja |
|---|---|---|---|---|---|---|
| Capataz de la Forja | `capataz` | 136 | Látigo | Levantar Coraza (1 Coraza, B 8; sin hueco Turno Doble: B 11, aliados B 8) → Latigazos (A 7×2) → Restallar el Látigo (+1 Fuerza, aliados +2, B 8) → Marcar a Fuego (A 10, Ascuas 5). Como mucho 3 Corazas. | Horas Extra: +2 Fuerza y otra Coraza; después Latigazos A 8×2 y Marcar a Fuego A 12, Ascuas 6 | `foreman_sheet.png` |
| Piromante Ciego | `piromante` | 127 | Semillas | Semillas de Fuego (Ascuas 7, B 8) → Detonar (A 9 más tus Ascuas) → Muro de Llamas (+1 Piel Ardiente, B 13) → Meteoro (A 17, Ascuas 3) | Infierno: dobla tus Ascuas, +2 Fuerza, B 8; después Semillas 9, Detonar A 11 y Meteoro A 19 | `pyromancer_sheet.png` |
| Horno Viviente | `horno` | 147 | Combustible | Alimentar el Fuego (se traga una carta de tu descarte, B 10) → Bocanada (A 5, un golpe más por cada carta dentro, máximo 5) → Prensa de Hierro (A 15) | Fundir el Núcleo: se traga 2 cartas y +2 Fuerza; después Bocanada A 6 y Prensa A 17 | `furnace_sheet.png` |

### Jefes

**El Herrero de Almas** (`herrero`, 253 PV, `soulsmith_sheet.png`).

- Un turno forja el arma (Arma 5) y al siguiente te golpea con ella. Si la rompes antes, solo le quedan los Puños Desnudos (A 6).
- Fase 1: Forjar la Espada (A 8, B 8) → Espada de Almas (A 6×4) → Llamar al Aprendiz (B 12; sin hueco Darle al Fuelle: +1 Fuerza, B 14) → Forjar la Maza (A 8, B 8) → Maza de Almas (A 25, Frágil 2). Como mucho 3 Aprendices.
- Con ≤ 50 %, Fundir las Almas: +3 Fuerza, B 12. Reinicia.
- Fase 2: Forjar la Lanza (A 10, B 8) → Lanza de Almas (A 18, Perforante) → Llamar al Aprendiz → Forjar la Espada (A 10, B 8) → Espada de Almas.
- Combos contra estrategias: el Arma premia los muchos golpes; los mazos de un golpe enorme tienen que aguantar el arma. El Aprendiz la refuerza cada vez que actúa.

**La Reina de Ceniza** (`reina_ceniza`, 156 PV, `ashqueen_sheet.png`). Empieza con Rescoldo 2: hay que matarla tres veces.

- Lluvia de Ceniza (Ascuas 7, Débil 1, B 10) → Plumas Ardientes (A 5×4) → Nidada de Brasas (1 Ascuilla, B 8; sin hueco Abanicar las Brasas: +1 Fuerza, aliados +1, B 10) → Vuelo del Fénix (A 20, Ascuas 3). Como mucho 4 Ascuillas.
- Al caer con Rescoldo, Renacer: vuelve con el 40 % de la vida, +2 Fuerza, B 10 y te deja Ascuas 3.
- Combos contra estrategias: un solo golpe enorme no la mata; hay que guardar recursos para las tres vidas.

**El Coloso de Escoria** (`coloso_escoria`, 268 PV, `slagcolossus_sheet.png`). Empieza con Costra 5 y Blindaje 10.

- Fase 1: Puños de Escoria (A 10×2) → Enfriar la Costra (B 16) → Pisotón de Lava (A 12, Ascuas 6) → Aplastar (A 24).
- Con ≤ 50 %, Corazón Fundido: pierde Costra y Blindaje, gana Piel Ardiente 2 y +3 Fuerza. Reinicia.
- Fase 2: Pisotón de Lava (A 13, Ascuas 7) → Puños de Escoria (A 11×2) → Aplastar (A 25).
- Combos contra estrategias: la Costra castiga repetir la misma carta; en la fase 2, la Piel Ardiente castiga jugar muchas.

### Grupos nuevos (piso 4, vida ×0,8)

| Grupo | Clave | Miembros | Sinergia |
|---|---|---|---|
| Boca del Horno | `fundicion` | Fundidor + Fuelle | El Fuelle da Fuerza al Fundidor cada vez que toma aire. |
| Cuadrilla del Carcelero | `cuadrilla` | Carcelero + Sabueso | El Carcelero te arranca el escudo mientras el Sabueso te quema por cada carta que lo dañe. |
| Yunque y Fuelle | `golpe_y_aire` | Yunque + Fuelle | El Fuelle pide muchas cartas y el Yunque castiga repetirlas. |
| Nido de Lava | `nido_de_lava` | Fundidor + Salamandra | El Fundidor te llena de Ascuas y la Salamandra se cura con ellas. |
| Jauría de Brasas | `jauria` | Sabueso + Sabueso | Las cartas que golpean a todos te queman el doble. |
| Vigías de Hierro | `vigia_hierro` | Ojo Vigilante + Yunque | El Ojo te deja Vulnerable y el Yunque te cae encima. |

### Tiradas del piso 4 con `Expanded`

Las mismas que las del piso 3 (pareja o grupo 0,6; trío 0,25), con los 6 normales, 6 grupos, 3 élites y 3 jefes del piso 4 junto a los
originales. El jefe del piso 4 se elige por semilla (`^ 0xB0554`).

**Pisos 5 en adelante:** se alternan la ciudadela helada (impares) y la forja (pares), escaladas al piso real. El jefe es uno de los
tres de esa sala, por semilla, y nunca el último que salió de ella.

**Pruebas** (en cualquier piso; las etiquetas acaban en «(piso 4)»):
- Combates: 55-60 normales (Fundidor, Sabueso, Yunque, Fuelle, Carcelero, Salamandra) y 61-66 grupos.
- Élites: 15-17 (Capataz, Piromante, Horno).
- Jefes: 13-15 (Herrero, Reina de Ceniza, Coloso de Escoria).

### Balance

Medido con el bot sobre el código real (1.000-1.500 partidas por héroe, con el mazo y la vida con que llega cada una). «Ciudadela» es el
piso 4 de antes, con los enemigos del piso 3 escalados.

| Piso 4 | Muere: ciudadela | Muere: forja | Vida perdida: ciudadela | Vida perdida: forja |
|---|---:|---:|---:|---:|
| Combates | 2,7 % | 2,2 % | 2 % | 2 % |
| Élites (forzados) | 3,2 % | 3,2 % | 3 % | 3 % |
| Jefes | 21,0 % | 15,8 % | 21 % | 21 % |

Por jefe: la Reina 19 %, el Coloso 15 % y el Herrero 13 %; en la ciudadela, el Rey Liche 38 %, la Dragona 16 % y el Relojero 6 %. Los
de la forja quedan más parejos entre sí. Élites: Capataz 3,7 %, Horno 3,3 % y Piromante 2,9 % (los originales, entre 1,7 y 5,3 %). Los
números están en `EnemyCatalog.Floor4.cs` y `EnemyPatterns.Floor4.cs`.

## Más variedad (25-12-2026)

Pedido del usuario: «necesito más variedad de enemigos […] para los diferentes pisos», «que más adelante […] se junten con otros enemigos que son
como diferentes, que tal vez no tengan tanta sinergia» y «a medida que avancen los pisos también verle sumando habilidades un poco más rotas».
Hasta ese día, dos de cada tres combates de un solo enemigo de los pisos 2 a 4 eran de uno de los 11 originales, y del piso 5 en adelante no había nada propio.

Datos en `EnemyCatalog.Variety.cs`, patrones en `EnemyPatterns.Variety.cs`, reglas en `CombatState.Variety.cs`, pruebas en `VarietyEnemyTests`.

### Los 8 normales

Cada uno trae una regla que nadie más tiene. Las cantidades son las de diseño (piso 1) y crecen con el piso, también las que van dentro de un estado.

| Enemigo | Clave | Hoja | Pisos | Vida | Patrón |
|---|---|---|---|---:|---|
| Vela Maldita | `vela` | `candle` | 1-2 | 54 | Pabilo 2. A 9 → A 7 + Frágil 1 → B 6 y +1 Pabilo. |
| Mano Ladrona | `mano` | `hand` | 1-3 | 48 | A 9 (roba 9 de oro) → A 5×2 (5 de oro cada uno) → B 9 y +1 Fuerza → se escapa con el oro. Si no ha robado nada, vuelve a pegar. |
| Medusa de Cloaca | `medusa` | `jellyfish` | 2-3 | 52 | A 9 + Estática 3 → A 6×2 → B 8 + Estática 6. |
| Muñeco Vudú | `vudu` | `voodoo` | 2-4 | 48 | Vudú 50. A 8 → B 5, cura 6 y +25 Vudú → A 7 que atraviesa el escudo y le cuesta 5 de vida. |
| Hombre de Nieve | `nevado` | `snowman` | 3 | 54 | B 8 y +1 Bola de Nieve → A 4 doblado por cada Bola. |
| Grimorio Prohibido | `grimorio` | `grimoire` | 3-4 | 46 | B 10 → A 9 → A 5×2. Después de cada acción, Veto 2 al tipo de carta que más hayas jugado. |
| Gólem de Vidrio | `vidrio` | `glassgolem` | 4 | 46 | Vidrio Templado 40. A 10 → A 3×3 → B 9 y +2 Fuerza. |
| Bombarda Viviente | `bombarda` | `bombard` | 4 | 50 | B 7 y Carga (¼ de su vida) → Cañonazo: la mitad de la vida que tengas (como poco 9) → A 8 + Frágil 1. |

| Estado | Regla |
|---|---|
| **Pabilo** | Al terminar su turno pierde un 8 % de su vida máxima y gana tanta Fuerza como Pabilo tenga. |
| **Botín** | El oro que te ha quitado. Si la matas, vuelve a tu bolsa; si se escapa, se pierde (y una huida no paga oro). Un golpe que tu escudo para del todo no roba. |
| **Estática** (en el héroe) | Al terminar tu turno te hace tanto daño como acumulaciones por cada maná sin gastar (el escudo lo para). Después se va. |
| **Vudú** | Cuando una carta te da escudo, él gana ese tanto por ciento. |
| **Bola de Nieve** | Dobla Lanzar la Bola una vez por acumulación. Si pierde ¼ de su vida o más en un turno, se deshace. |
| **Veto a los Ataques / a las Habilidades** | Cada carta de ese tipo que juegues le da esa Fuerza para su próxima acción. |
| **Vidrio Templado** | No puede perder más de ese tanto por ciento de su vida máxima en un turno. |

### Sus grupos (vida ×0,8; Velatorio ×0,65)

| Grupo | Clave | Miembros | Pisos |
|---|---|---|---|
| Velatorio | `velatorio` | Vela + Acólito | 1-2 |
| Banda de Carteristas | `carteristas` | Mano + Rata + Rata | 1 |
| Charca Electrificada | `charca` | Medusa + Sapo | 2-3 |
| Costurero Maldito | `costurero` | Vudú + Centinela | 2-3 |
| Ventisquero | `ventisquero` | Hombre de Nieve + Ánima | 3 |
| Archivo Prohibido | `archivo` | Grimorio + Arcanista | 3-4 |
| Vidriería | `vidrieria` | Gólem de Vidrio + Fuelle | 4 |
| Batería de Asedio | `bateria` | Bombarda + Carcelero | 4 |

### Malas Compañías (`EnemyCatalog.CreateMix`)

Un combate de dos enemigos (o tres, desde el piso 5) de **sitios distintos** que no tienen nada que ver entre sí: de los pisos ya vistos y de los 11 originales,
nunca dos del mismo sitio. La vida va a ×0,8, y a ×0,6 si son tres. Sale en el 20 % de los combates del piso 3, el 30 % del 4, el 45 % del 5 y el 6 y el 60 %
desde el 7; desde el piso 5, un 35 % de esas veces son tres.

### Habilidades de más (`EnemyTraits`)

En los pisos hondos cada normal y cada élite sabe algo de otro enemigo: **una** habilidad desde el piso 5, **dos** desde el 9 y **tres** desde el 13. Es un estado que
ya existe, a la vista y explicado como siempre: Pinchos, Blindaje, Rencor, Cicatrización, Costra, Cólera, Ansia de Sangre, Rito, Piel Ardiente, Desvío, Vudú o Pabilo; y desde
el piso 9 también Vidrio Templado y renacer una vez (Rescoldo). Los jefes se quedan con sus propias reglas.

### Tiradas

Desde el piso 2, en un combate de un solo enemigo los propios del piso pesan el doble que los 11 originales. `EnemyRoster.Original` no cambia en nada.

**Pruebas:** combates 67-74 los normales y 75-82 los grupos, en el orden de las tablas (detrás van los de la horda).

### Medido

Un bot sencillo (juega lo que más pega), 20 combates por héroe con el mazo de cada piso; media de vida perdida de los tres héroes, sobre 100.

| Piso | Los nuevos, solos | Los que ya había, solos | Malas Compañías |
|---:|---|---|---:|
| 1 | Vela 7, Mano 7 | 1-29 | — |
| 2 | Mano 13, Vela 14, Medusa 19, Vudú 22 | 12-24 | — |
| 3 | Mano 23, Medusa 25, Nieve 30, Grimorio 31, Vudú 34 | 8-47 | 58 |
| 4 | Bombarda 38, Vidrio 43, Grimorio 47, Vudú 48 | 15-46 | 65 |

Los grupos de siempre quitan entre 51 y 68 en esos dos pisos. **Sin medir:** los pisos 5 en adelante con las mezclas y las habilidades de más.

### Dibujo y sonido

Hechos con el editor de sprites del usuario (`github.com/angelxescomx08/sprite-editor`), no con PixelLab, por orden suya. Todo está en `Tools/SpriteEnemies`:
cada enemigo tiene su `.py` (la figura entera de cada cuadro, con su propia postura) y su `.sprite`, que se abre y se retoca en el editor (capa «figura» y
capa «luz», lo que brilla). `enemies.json` dice qué cuadros son cada animación.

```powershell
python Tools/SpriteEnemies/export.py            # del .sprite a la hoja, el halo y el json del juego
python Tools/SpriteEnemies/export.py --check    # lo instalado coincide con los .sprite
python Tools/SpriteEnemies/pack.py candle       # vuelve a dibujar el .sprite desde su .py (pisa los retoques hechos a mano)
python Tools/SpriteEnemies/sounds.py            # sus voces, mezcladas con sonidos que ya tenía el juego
```

## La horda: 30 más (25-12-2026)

Pedido del usuario: «sí agrega unos 30 enemigos más y repártelos», «entre [jefes], enemigos normales […] élites». Son **16 normales, 7 élites y 7 jefes**: cinco en cada piso
del 1 al 4 (3 normales, un élite y un jefe) y diez que solo salen **del piso 5 en adelante** (4 normales, 3 élites y 3 jefes), que hasta ese día no tenía ninguno propio.

Datos en `EnemyCatalog.Horde.cs`, patrones en `EnemyPatterns.Horde.cs`, reglas en `CombatState.Horde.cs` y `HordeRules`, pruebas en `HordeEnemyTests`. Las cantidades son
las de diseño y crecen con el piso. Élites y jefes cambian una vez al bajar a la mitad de vida (**fase**).

### Normales

| Enemigo | Clave | Hoja | Pisos | Vida | Regla y patrón |
|---|---|---|---|---:|---|
| Espantapájaros | `espantajo` | `scarecrow` | 1-2 | 60 | Cuervos 4: A 3 por cuervo (sin cuervos, A 4) → A 10 → +2 Cuervos y B 7. |
| Tótem de Tres Caras | `totem` | `totem` | 1-2 | 56 | Caras 3: A 4 por cara → B 4 por cara, Débil 1 (con 2) y Frágil 1 (con 3), +1 Fuerza. |
| Gato de Siete Vidas | `gato` | `cat` | 1-3 | 49 | Vidas 7. A 5×2 → A 11 → B 5 y +1 Fuerza. |
| Barquero de los Muertos | `barquero` | `ferryman` | 2-3 | 50 | A 16, o la mitad si puedes pagar 8 de oro → A 4×2 → B 8 y Débil 1. |
| Pez Linterna | `rape` | `anglerfish` | 2-3 | 48 | Linterna 2. A 10 → A 3×3 → B 8 y Frágil 1. |
| Sirena de la Cisterna | `sirena` | `siren` | 2 | 48 | Despecho 3. A 5×2 → B 7 y Vulnerable 1 → A 9, se cura lo que quite. |
| Morsa Rompehielos | `morsa` | `walrus` | 3 | 52 | A 9 + la mitad de tu escudo → B 8 y +2 Fuerza → A 7 y Frágil 1. |
| Reloj de Arena | `reloj_arena` | `hourglass` | 3-4 | 42 | Granos 14. A 9 → A 3×3 → B 9 y Débil 1. |
| Búho de Escarcha | `buho` | `frostowl` | 3 | 40 | Vuelo 4. A 5×2 → A 12 → B 5, Congelación 1 y +1 Vuelo. |
| Dado del Diablo | `dado` | `demondie` | 4 | 48 | Sale *n* (1-6): A 4+2*n* → A 3×*n* → par: B 8 y +3 Fuerza; impar: B 5 y Vulnerable 2. |
| Genio de la Lámpara | `genio` | `djinn` | 4 | 48 | Te da 2 de Fuerza (él, 4) y B 6 → A 5×2 → te cura 7, Vulnerable 2 y B 8 → te da 10 de oro y A 11. |
| Ciempiés de Hierro | `ciempies` | `ironcentipede` | 4 | 46 | A 11 → Bajo Tierra → A 14 al salir → B 8 y +2 Fuerza. |
| Maniquí Sin Rostro | `maniqui` | `mannequin` | 5+ | 50 | A 7 por cada Ataque que juegues ese turno (1-6) → B 8 y copia tu escudo → A 13. |
| Enjambre Abisal | `enjambre` | `abyssswarm` | 5+ | 46 | Bandada 6: A 2 por parte → B 7 y Desvío 1 → A 1 por parte, se cura lo que quite. |
| Cubo Gelatinoso | `cubo` | `gelcube` | 5+ | 54 | Gelatina. A 11 → A 7 + 3 por carta dentro, y las escupe → B 11 y Débil 1. |
| Estrella Caída | `estrella` | `fallenstar` | 5+ | 44 | Rencor 6, que crece: A 9 (+4) → B 8 (+8) → A 3×3 (+4) → A 9 (+4) → estalla: A 16 y suelta todo el Rencor. |

### Élites

| Enemigo | Clave | Hoja | Pisos | Vida | Regla y patrón | Fase |
|---|---|---|---|---:|---|---|
| Doctor de la Peste | `peste` | `plaguedoctor` | 1 | 82 | Veneno 3 y B 6 → A 11 → A 7 + tu Veneno → se cura 2 por Veneno, Veneno 1 y B 9. | Dobla tu Veneno, +2 Fuerza. |
| Tortuga Sepulcro | `tortuga` | `tombturtle` | 2 | 86 | Escamas 6. A 14 → A 11 y Frágil 1 → B 13 y +3 Escamas. | Levanta 2 Esqueletos, +2 Fuerza. |
| Mamut Esquelético | `mamut` | `bonemammoth` | 3 | 94 | Inercia. A 12 → A 14 → B 12 y +2 Inercia. | +3 Inercia, +2 Fuerza. |
| Locomotora Infernal | `locomotora` | `hellengine` | 4 | 98 | Cuenta Atrás 3. A 10 ↔ B 13 y Débil 1; con 1, A 26. | +3 Fuerza y cuenta a 2. |
| Recaudador Infernal | `recaudador` | `taxdemon` | 5+ | 92 | Impuestos 2. A 13 (roba 6 de oro) → B 14 y +1 Impuestos → A 18. | +2 Impuestos, +3 Fuerza. |
| Gorgona | `gorgona` | `gorgon` | 5+ | 86 | Se queda 2 cartas, 2 Heridas y B 8 → A 7×2 → Veneno 4 y B 10 → A 15 y Frágil 1. | Se queda 3 cartas, +3 Fuerza. |
| Obelisco del Vacío | `obelisco` | `obelisk` | 5+ | 88 | Hambruna 2. A 14 → B 13 y Enredado 1 → A 12 y Vulnerable 1. | Desvío 2, +3 Fuerza. |

### Jefes

| Jefe | Clave | Hoja | Pisos | Vida | Regla y patrón | Fase |
|---|---|---|---|---:|---|---|
| El Roble Devorador | `roble` | `oak` | 1 | 140 | Savia 2. A 12 → A 5×2 y Enredado 1 → B 12 y +1 Savia. | Cura 14, +2 Savia, +2 Fuerza. |
| El Kraken | `kraken` | `kraken` | 2 | 150 | A 10 y agarra 1 carta → A 6, y otro golpe por carta (máx. 6) → B 12, Débil 1 y agarra 1 → A 4×4. | Agarra 2, +3 Fuerza. |
| El Viejo Invierno | `invierno` | `oldwinter` | 3 | 150 | Nevada 4. A 13 (+3) → B 13 (+6) → A 8 + 3 por Nevada, y la gasta; Congelación 1. | 8 de Nevada, +3 Fuerza. |
| El Toro de Bronce | `toro` | `bronzebull` | 4 | 170 | Hervor 2. A 14 → B 14 (+3) → A 9 + 2 por Hervor, y lo gasta; Ascuas 3. | +3 Fuerza, Piel Ardiente 1. |
| La Parca | `parca` | `reaper` | 5+ | 165 | Siega 30. A 14 → B 13, cura 8 y +5 Siega → A 8×2. | Siega 50, +3 Fuerza. |
| La Luna Caída | `luna` | `moon` | 5+ | 170 | Cuenta Atrás 5. A 13 → B 13 y Débil 1 → A 4×4; con 1, A 40. | +3 Fuerza y cuenta a 3. |
| El Dios Olvidado | `dios` | `oldgod` | 5+ | 170 | Un mandamiento (A 9, B 8) y un golpe (A 16 o A 8×2), por turnos: veto a los Ataques, a las Habilidades o Vigilancia 4. | Los tres a la vez, +3 Fuerza. |

### Sus estados

| Estado | Regla |
|---|---|
| **Cuervos** | Un picotazo por cada uno. Cada carta de Ataque que le haga daño espanta a uno. |
| **Caras** | Hace cada cosa una vez por cara. Pierde una por cada tercio de vida; no la recupera. |
| **Vidas** | Un solo golpe le quita como mucho 1/7 de su vida máxima. El Veneno y el Fuego no son golpes. |
| **Savia** | Se cura eso con cada Habilidad que juegues. |
| **Linterna** | Cada golpe le quita 1. Si le queda alguna al actuar, el turno siguiente tienes 1 de maná menos (Agotamiento). Después la enciende otra vez. |
| **Despecho** | Si en tu turno ningún golpe la toca, gana esa Fuerza. |
| **Escamas** / **Vuelo** | Mientras le queden, los golpes le hacen la mitad; cada golpe que lo toque quita 1. Sin Vuelo cae Aturdido y al turno siguiente vuelve a subir. |
| **Granos** | Baja 1 con cada carta tuya. A 0: +1 Fuerza, se cura y vuelve a 14. |
| **Inercia** | Se suma a cada golpe. Crece si un ataque suyo te quita vida; si lo paras entero, la pierde. |
| **Nevada** / **Hervor** | Se suman a su golpe grande y se gastan. La Nevada baja 1 con cada carta tuya; el Hervor sube 1 con cada golpe que lo toque. |
| **Bajo Tierra** | Ningún golpe le hace nada hasta que sale. El Veneno y el Fuego, sí. |
| **Cuenta Atrás** | Baja 1 cada vez que actúa; con 1 da su golpe más fuerte. Si en un turno pierde el 15 % de su vida, sube 1 (una vez por turno). |
| **Imitación**, **Bandada** | Los golpes de su ataque dependen de tus Ataques de ese turno o de la vida que le quede. |
| **Gelatina** | Se queda la primera carta de cada turno, hasta que hace la digestión o muere. |
| **Impuestos** | Cada carta cuesta ese oro; lo que no pagues es daño (el escudo lo para). Vuelve todo al matarlo (Botín), como el Peaje del Barquero. |
| **Siega** | Con ese tanto por ciento de vida o menos, sus golpes hacen el triple. |
| **Hambruna** | Al actuar se quita sus perjuicios y elementos, y gana esa Fuerza por cada uno distinto. |

Los golpes que dependen del combate (`IntentExtras.Aim`, `HordeAim`) se recalculan después de cada carta y justo antes de caer (`CombatState.AimHorde`): el número que se ve es el que pega.

### Sus grupos

Maizal Maldito `maizal` (Espantapájaros + Cuervo, 1-2), Templo Olvidado `templo_hundido` (Tótem + Escarabajo, 1), Noche de Brujas `noche_de_brujas` (Gato + Acólito, 1-2),
Embarcadero de las Ánimas `embarcadero` (Barquero + Mano, 2-3), Arrecife Hundido `arrecife` (Pez + Sirena, 2), Banquisa Rota `banquisa` (Morsa + Búho, 3), Campanario Parado
`campanario` (Reloj + Ánima, 3), Casino Infernal `casino` (Dado + Diablillo, 4), Bazar en Llamas `bazar` (Genio + Salamandra, 4), Galería Hundida `galeria` (Ciempiés + Fundidor, 4),
Museo de Cera `museo` (Maniquí + Cubo, 5+) y Fin del Mundo `fin_del_mundo` (Estrella + Enjambre, 5+).

### Tiradas

- Los 5 de cada piso entran en las tiradas de su piso (`FloorElites`, `FloorBossKeys`: 9 élites en cada piso y un jefe más en cada uno).
- **Del piso 5 en adelante** se añaden a los de la Ciudadela y la Forja (`EnemyCatalog.Lives`, `EliteRoll`, `BossRoll`): los élites hondos pesan el doble y el jefe nunca es uno de los dos últimos.
- Entran en las Malas Compañías, y `EnemyTraits` aprende de ellos Vidas, Escamas y Savia, y desde el piso 9 Gelatina e Impuestos.
- **Pruebas:** combates 83-98 los normales, 99-110 los grupos y 111 «Al azar»; élites 18-24; jefes 16-22.
- `EnemyRoster.Original` no cambia en nada.

### Medido

El mismo bot sencillo, 10 combates por héroe con vida de sobra (para que el combate acabe); media de vida perdida de los tres héroes. No juega alrededor de las reglas: una
persona que las lea pierde menos.

| Piso | Normales nuevos | Los de siempre | Élite nuevo | Los de siempre | Jefe nuevo | Los de siempre |
|---:|---|---|---|---|---|---|
| 1 | 9-16 | 4-24 | 50 | 39-89 | 122 | 54-394 |
| 2 | 15-23 | 13-28 | 110 | 65-187 | 233 | 190-243 |
| 3 | 17-36 | 14-56 | 163 | 73-184 | 182 | 139-347 |
| 4 | 51-72 | 20-197 | 207 | 134-227 | 331 | 391-400 |
| 5 | 30-131 | 14-189 | 230-257 | 141-228 | 303-405 | 264-390 |

**Sin medir:** partidas enteras, y las mezclas con habilidades de más de los pisos hondos.

### Dibujo

Del editor de sprites, como los 8 de arriba. `kit.py` tiene ahora lienzos grandes (`BIG`), trazos y formas para figuras enteras, y `steps` para escribir cada postura a partir de la
anterior. `pack.py` recorta cada figura a lo que ocupa; en `enemies.json` van `boss`, `elite`, `terminal` y `moves`. Un enemigo alto se pone más adelante en el suelo
(`CombatScene.Settled`), para que la cabeza no tape su nombre ni su intención. Gestos propios: el Ciempiés tiene `dig`, `under` (la tierra que se mueve mientras está Bajo Tierra) y `rise`;
la Estrella, `nova`; el Dios, `cast`, `shield` y `foot`, uno por mandamiento.

## La feria: 10 más (28-12-2026)

Pedido del usuario: «quiero que añadas más enemigos para más variedad, más ataques, diferentes habilidades». Son **8 normales y 2 élites**, y cada uno mira algo que nadie más mira: cuándo pegas, en qué orden
juegas, cuántas cartas, si has visto lo que va a hacer. Se suman a las listas de la horda (`HordeDefinitions`…) y salen con ella. Datos en `EnemyCatalog.Fair.cs`, movimientos en `EnemyPatterns.Fair.cs`,
reglas en `CombatState.Fair.cs` y `HordeRules`, pruebas en `FairEnemyTests` (y las de la horda, que los recorren a todos). Cantidades del piso 1; crecen con la curva.

| Enemigo | Pisos | Vida | Regla | Movimientos |
| --- | --- | --- | --- | --- |
| Planta Carnívora (`planta`, `flytrap`) | 1-2 | 54 | **Cerrada**: los golpes le hacen la mitad. Para morder tiene que abrirse, y abierta (**Fauces Abiertas**) le hacen el doble. | Abrirse 6 → Dentellada 15 (se cura lo que quite y se cierra) |
| Tragaperras Manca (`tragaperras`, `slotmachine`) | 1-4 | 52 | **Rodillos**: 3 cartas seguidas del mismo tipo en un turno cantan premio: 12 de oro (crece con el piso) y queda Aturdida. Cada premio pide una carta más. | Tres Cerezas 4×3 · El Brazo 12 · Luces de Neón (8 de escudo, Vulnerable 1) |
| Cangrejo de Cofre (`cangrejo`, `chestcrab`) | 2-3 | 44 | **Caparazón**: no pierde el escudo entre turnos (empieza con 12). Si un golpe se lo quita todo, queda Aturdido. | Meterse en el Cofre (16 de escudo) · Pinza 11 · Tijeretazo 5×2 y 7 de escudo |
| Sota de Picas (`sota`, `cardjack`) | 2-4 | 46 | **En Guardia** después de cada Ataque tuyo: los golpes le hacen la mitad hasta que juegues otra cosa. | Estocada 11 · Abanico 4×3 · Barajarse (+1 Fuerza, 9 de escudo) |
| Caja Sorpresa (`caja`, `jackbox`) | 3-4 | 48 | **Sorpresa**: no se ve lo que va a hacer (ni suma en el daño previsto) hasta que la toca un golpe en ese turno. Tira un dado. | ¡Bu! 15 · Confeti 5×3 · Risa Enlatada (+2 Fuerza, 10 de escudo) · Flor de Agua 7, Débil 1 y Frágil 1 |
| Guillotina Viviente (`guillotina`, `guillotine`) | 3-4 | 46 | Caída Libre pega el **doble si no tienes escudo** en ese momento (`HordeAim.Bare`). | Caída Libre 11 · Izar (+1 Fuerza, 10 de escudo) · La Cesta 9 y Frágil 1 |
| Corazón Delator (`corazon`, `heart`) | 5+ | 52 | **Latido**: cada 4 cartas que juegas te golpea (3; tu escudo lo para). | Palpitación 13 · Acelerarse (+2 Fuerza, 9 de escudo) · Taquicardia 3×4 |
| Eco de Tinta (`eco`, `inkdouble`) | 5+ | 50 | Devolver el Golpe pega **la mitad del golpe más fuerte** que le hayas dado, hasta 24 (`HordeAim.Echo`). | Devolver 8 · Borrón (11 de escudo, Débil 1) · Brazos de Tinta 6×2 |
| Gigante Bicéfalo (`ettin`), élite | 2 | 90 | Hace dos cosas cada turno. Con la mitad de vida, **Una Menos**: +3 de Fuerza y ya solo golpea. | 12 y 8 de escudo · 7×2 y Frágil 1 · 9 y +2 Fuerza → 15 / 8×2 |
| La Esfinge (`esfinge`, `sphinx`), élite | 3 | 92 | **Acertijo** N (2 a 5): si terminas el turno habiendo jugado justo N cartas queda Aturdida; si no, gana 2 de Fuerza. Otro número cada turno. | Zarpa 15 · Batir de Alas 8×2 · Mirada de Siglos (13 de escudo, Débil 1) · con la mitad, El Último Enigma (+3 Fuerza) |

Grupos: Jardín Hambriento (planta + sapo, pisos 1-2), Timba Clandestina (tragaperras + sota, 2-4), Orilla del Naufragio (cangrejo + rape, 2-3), Juicio Sumarísimo (guillotina + caja, 3-4) y Tinta y Sangre
(corazón + eco, 5+). En Pruebas van detrás de los normales y de los grupos de la horda.

### Medido

Bots del 28-12-2026, 600 partidas del novato (nivel 2) y 120 del medio, ya con los 350 eventos. Vida que quita cada combate: solos, 3-8 % (la media de su piso es 4-5 %); las parejas quedaron en 15-20 %, como las
otras parejas duras (`HpFactor` 0,66 / 0,52 / 0,7 / 0,54 / 0,75). Las élites, 4 % y 10 % (media 4 %). La partida no cambia: el novato llega de media al piso 2,9 (antes 2,95) y el medio alcanza el 5 en el 67 % (antes 68 %).

`EnemyState.SeenIntent` es lo que se enseña de una intención (`EnemyPatterns.Hidden` mientras la caja está cerrada): el dibujo, el tooltip y el daño previsto leen siempre ese. El acertijo cambia la intención en
el momento (`CombatState.AskRiddle`) y la devuelve si juegas una carta de más.

Dibujo: `Tools/SpriteEnemies/<id>.py` con las poses comunes de `fair.py` (el cuerpo se inclina, se estira y cae; cada uno añade su boca, su cuchilla o su muelle cuadro a cuadro); sonidos en `sounds.py`.

## La lista larga: los 400 (28-12-2026)

Pedido del usuario: «hay que llegar yo creo que a unos 400». Las reglas, los nombres y los textos de los 271 que faltaban están escritos en `Tools/SpriteEnemies/roster.json`, pero **un enemigo solo entra en el juego
cuando tiene su propio dibujo** (`<id>.py` y `<id>.sprite`): `Tools/GenerateCrowd.py` deja fuera a los demás y `--left` dice quiénes faltan (hoy, ninguno). Datos en `EnemyCatalog.Crowd.Generated.cs`, movimientos en
`EnemyPatterns.Crowd.cs`, reglas en `CombatState.Crowd.cs`, pruebas en `CrowdTests`.

**Intento rechazado (28-12-2026).** Los 271 se dibujaron primero con una biblioteca de cuerpos, cabezas, sombreros y armas. El usuario: «son como rompecabezas raros», «desentonan mucho con los que había». No
repetirlo: cada uno es una figura entera, con su silueta, en su archivo, y se mira al lado de los que ya había. Con tres así, su respuesta fue «sí se ven mejor».

Cómo se añade uno (la guía entera, en `Tools/SpriteEnemies/GUIDE.md`): escribir `<id>.py` (`CANVAS`, `PALETTE`, `figure(**pose)`, las tablas de poses y al final `CLIPS`, `STRIKES`, `VOICE`, `LIGHT`, `BITS`) → `python look.py check <id>` → `python pack.py <id>` → `python export.py <id>` →
`python Tools/GenerateCrowd.py`. `kit.bend` inclina, agacha o estira la figura entera de una vez y `kit.about` gira puntos de un dibujo alrededor de otro. Su hoja va sin celdas vacías, en colores indexados y con el
halo a mitad de tamaño (unos 250 KB por enemigo); como mucho 4096 px de ancho, lo que aguanta un celular; usan prestada la voz de otro (`VOICE`).

### Los 271, por piso

Tanda 1 (12 normales): aprobada con «sí se ven mejor». Tanda 2 (los otros 259, élites y jefes incluidos): dibujada el 28-12-2026 tras «continúa con todos los enemigos que faltan» y «hazlo en paralelo».
La vida y los golpes de cada movimiento están en `Tools/SpriteEnemies/roster.json`; con `"big"` se dice qué movimientos cuenta el dibujo del golpe grande (si no, los de un solo golpe de 15 o más).

#### Normales del piso 1 (45)

| Enemigo | Pisos | Vida | Regla | Movimientos |
| --- | --- | --- | --- | --- |
| Don Calabaza (`don_calabaza`) | 1 | 45 | — | Truco · Trato · Alumbrarse |
| Ajo Vil (`ajo_vil`) | 1 | 34 | **Escurridizo**: el primer golpe de cada turno no le hace nada. | Aliento de Ajo · Eructo Guardado · Pelarse |
| Mendigo de los Huesos (`mendigo_huesos`) | 1 | 50 | **Reflejo**: te devuelve parte de los 2 primeros golpes grandes que reciba. | Muletazo · Agarrar del Tobillo · Hacerse el Muerto |
| Seta Púgil (`seta_boxeadora`) | 1 | 48 | **Hervor**: gana 1 por cada golpe que lo toque. | Gancho · Uno, Dos · Saltar a la Comba |
| Gato Panteonero (`gato_panteon`) | 1 | 39 | **Escurridizo**: el primer golpe de cada turno no le hace nada. | Zarpazo Vago · Enredarse en los Pies · Lavarse la Cara |
| Lápida Parlante (`lapida_parlante`) | 1 | 53 | **Pellejo Duro**: los golpes de 2 o menos solo le hacen 1. | Caer Encima · Epitafio · Echar Raíces |
| Brujo en Pantuflas (`brujo_pantuflas`) | 1 | 43 | **Sueño**: duerme 2 turnos. Cada uno le da 1 de Fuerza. Si lo golpeas, se despierta en el acto. | Rayo de Mal Humor · Maldición Corta · Bostezar |
| Jardinero Podado (`jardinero`) | 1 | 50 | **Savia**: cada Habilidad que juegues lo cura 4. | Tijeras Grandes · Abono · Regarse |
| Cebolla Triste (`cebolla`) | 1 | 43 | **Vidas**: un solo golpe le quita como mucho 1/5 de su vida. | Hacerte Llorar · Capa Volante · Ponerse Otra Capa |
| Sabandija Coronada (`sabandija_reina`) | 1 | 41 | **Mártir**: al morir, los que queden a su lado ganan 3 de Fuerza. | Cetro Desatascador · Orden de Avance · Chillido Agudo |
| Armario de Sacristía (`armario`) | 1 | 57 | **Cerrada**: los golpes le hacen la mitad hasta que se abre. Abierta, le hacen el doble. | Abrir las Puertas · Portazo de Roble |
| Monaguillo Apagado (`monaguillo`) | 1-2 | 44 | **Manía**: si terminas tu turno con un número par de cartas jugadas (ninguna también cuenta), gana 2 de Fuerza. | Cirio en la Cara · Goteo · Rezar Deprisa |
| Campanero Sordo (`campanero`) | 1-2 | 52 | **Pellejo Duro**: los golpes de 3 o menos solo le hacen 1. | Badajazo · Repique · Tocar a Muerto |
| Lombriz Enterradora (`gusano_tumba`) | 1-2 | 46 | **Gula**: cada carta que juegues sin pagar maná lo cura 4. | Bocado Húmedo · Baba Rancia · Enterrar la Cabeza |
| Gárgola Joven (`gargola_joven`) | 1-2 | 50 | **Envidia**: cada carta de 2 de maná o más que juegues le da 4 de escudo. | Zarpa de Cornisa · Desprenderse · Hacer de Estatua |
| La Dama del Pasillo (`dama_blanca`) | 1-2 | 44 | **Despecho**: si en tu turno no lo golpeas, gana 3 de Fuerza. | Mano Helada · Sollozo · Alejarse |
| Sacristán Avaro (`sacristan`) | 1-2 | 50 | **Envidia**: cada carta de 2 de maná o más que juegues le da 3 de escudo. | Cajazo · Moneda al Ojo · Contar el Cepillo |
| Esqueleto Laudista (`esqueleto_musico`) | 1-2 | 42 | **Imitación**: uno de sus ataques golpea una vez por cada Ataque que juegues ese turno (como mucho 6). | Seguir el Ritmo · Nota Falsa · Afinar |
| Topo Enterrador (`enterrador_topo`) | 1-2 | 48 | — | Palada · Meterse Abajo · Salir por Sorpresa |
| Novia Velada (`novia_velada`) | 1-2 | 46 | **Rito**: gana 1 de Fuerza al terminar cada uno de sus turnos. | Ramo Marchito · Sí Quiero · Bajar el Velo |
| Rata Boticaria (`rata_boticaria`) | 1-2 | 40 | — | Pinchazo · Jarabe · Tomarse la Medicina |
| Candelabro Andante (`candelero`) | 1-2 | 44 | **Bandada**: son 3. Cuanta menos vida le quede, menos golpes da su ataque de grupo. | Tres Quemaduras · Soplo Caliente · Cera Dura |
| Cuervo Notario (`cuervo_notario`) | 1-2 | 38 | **Costra**: si repites una carta en el mismo turno, gana 4 de escudo. | Picotazo Legal · Plumas de Firmar · Letra Pequeña |
| Seta Madre (`seta_madre`) | 1-2 | 54 | **Pinchos**: cada carta tuya que le haga daño te hace 2. | Sombrerazo · Nube de Esporas · Humedad |
| Perro del Cementerio (`perro_cementerio`) | 1-2 | 42 | **Ansia de Sangre**: si pierdes vida, gana 1 de Fuerza. | Dentellada de Guardia · Sacudirte · Aullar a la Tapia |
| Cabra Negra (`cabra_negra`) | 1-2 | 48 | — | Topetazo · Mirada Cuadrada · Rumiar |
| Jabalí del Panteón (`jabali_panteon`) | 1-2 | 56 | **Cólera**: cada golpe que lo hiera le da 1 de Fuerza hasta que actúe. | Colmillo de Costado · Carga Ciega · Revolcarse |
| Araña de Campanario (`arana_iglesia`) | 1-2 | 44 | **Fisgoneo**: al empezar su turno gana 3 de escudo por cada carta que te hayas guardado en la mano. | Punto de Cruz · Red Pegajosa · Subirse al Techo |
| Escarabajo de Oro (`escarabajo_sepulcro`) | 1-2 | 47 | **Blindaje**: conserva hasta 14 de escudo de un turno a otro. | Bolazo Dorado · Ida y Vuelta · Cerrar el Caparazón |
| Polilla de Ropero (`polilla_ropero`) | 1-2 | 36 | **Vuelo**: los golpes le hacen la mitad. Con 3 golpes cae Aturdido, y después vuelve a subir. | Polvo de Alas · Comerse tu Capa · Volver a la Lámpara |
| Ataúd con Prisa (`ataud_andante`) | 1-2 | 55 | — | Tapa Abierta · Portazo · Cerrar por Dentro |
| Confesionario Hambriento (`confesionario`) | 1-2 | 58 | — | Penitencia · Escuchar · Correr la Cortina |
| Órgano Desafinado (`organo_viejo`) | 1-2 | 60 | **Vigilancia**: a partir de tu 4.ª carta de cada turno, cada una más le da 1 de Fuerza. | Acorde Roto · Nota Grave · Llenar los Fuelles |
| Ojo de Cerradura (`ojo_cerradura`) | 1-2 | 42 | **Fisgoneo**: al empezar su turno gana 4 de escudo por cada carta que te hayas guardado en la mano. | Clavar la Mirada · Pestañeo · No Parpadear |
| Fuego Fatuo (`fuego_fatuo`) | 1-2 | 38 | **Pabilo**: cada turno se quema un poco y gana 2 de Fuerza. | Lengua Azul · Extraviarte · Parpadear |
| Araña de Cristal (`arana_cristal`) | 1-2 | 47 | — | Lágrimas de Cristal · Dejarse Caer · Encender las Velas |
| Duende Saqueador (`duende_tumbas`) | 1-2 | 40 | **Astillas**: si un golpe le quita todo el escudo, te hace 5 de daño (tu escudo lo para). | Pico Ajeno · Puñado de Anillos · Esconder el Botín |
| Zarza Rencorosa (`zarza`) | 1-2 | 45 | **Pinchos**: cada carta tuya que le haga daño te hace 2. **Rencor**: al morir te hace 6 de daño (tu escudo lo para). | Enredar · Latigazo Verde · Echar Brotes |
| Charco con Dientes (`charco_vivo`) | 1-2 | 44 | **Gula**: cada carta que juegues sin pagar maná lo cura 3. | Salpicar los Dientes · Tirarte Dentro · Evaporarse un Poco |
| Cocinero de la Cripta (`esqueleto_cocinero`) | 1-2 | 52 | — | Cucharonazo · Plato del Día · Probar la Sopa |
| Sor Carcoma (`monja_carcoma`) | 1-2 | 48 | **Manía**: si terminas tu turno con un número par de cartas jugadas (ninguna también cuenta), gana 2 de Fuerza. | Regla en los Nudillos · Mirada Severa · Pasar las Cuentas |
| Murciélago Diácono (`murcielago_diacono`) | 1-2 | 37 | **Vuelo**: los golpes le hacen la mitad. Con 3 golpes cae Aturdido, y después vuelve a subir. | Beso en el Cuello · Vuelo Rasante · Colgarse |
| Soldado Olvidado (`soldado_olvidado`) | 1-2 | 53 | **Caparazón**: no pierde el escudo. Si un golpe se lo quita todo, queda Aturdido. | Lanza Mellada · Cerrar Filas · Empujón de Escudo |
| Bibliotecario Ciego (`tenebrario`) | 1-2 | 46 | **Veto a los Ataques**: cada Ataque que juegues le da 1 de Fuerza para su próxima acción. | Tomo Pesado · Cita Textual · Cerrar el Libro |
| Payaso de Velatorio (`payaso_velatorio`) | 1-2 | 45 | **Sorpresa**: esconde lo que va a hacer hasta que le aciertas un golpe. | Tarta de Barro · Globo Relleno · Llorar de Risa |

#### Normales del piso 2 (41)

| Enemigo | Pisos | Vida | Regla | Movimientos |
| --- | --- | --- | --- | --- |
| Rana Cantora (`rana_cantora`) | 2 | 48 | **Latido**: baja 1 con cada carta que juegues. Al llegar a 0 te golpea (tu escudo lo para) y vuelve a empezar. | Do de Pecho · Dos Gallos · Hinchar el Buche |
| Cocodrilo de Alcantarilla (`cocodrilo`) | 2 | 58 | **Escamas**: mientras le quede alguna de las 4, los golpes le hacen la mitad. Cada golpe rompe una. | Giro Mortal · Cerrar la Boca · Flotar como un Tronco |
| Sirena Jubilada (`sirena_vieja`) | 2 | 50 | **Savia**: cada Habilidad que juegues lo cura 4. | Peine de Coral · La de Siempre · Arreglarse el Pelo |
| Ermitaño en una Olla (`cangrejo_ermitano`) | 2 | 47 | **Caparazón**: no pierde el escudo. Si un golpe se lo quita todo, queda Aturdido. | Pellizco · Tapadera · Volcar el Caldo |
| Pez Globo (`pez_globo`) | 2 | 42 | **Pinchos**: cada carta tuya que le haga daño te hace 3. | Púas al Aire · Rebotar · Hincharse Más |
| Portero de la Cloaca (`caiman_portero`) | 2 | 57 | **Veto a las Habilidades**: cada Habilidad que juegues le da 1 de Fuerza para su próxima acción. | Reservado el Derecho · Empujón · Cruzarse de Brazos |
| Náufrago Impaciente (`naufrago`) | 2 | 49 | **Vigilancia**: a partir de tu 4.ª carta de cada turno, cada una más le da 1 de Fuerza. | Cocazo · Remo Roto · Hacer Señales |
| Estrella de Mar Matona (`estrella_mar`) | 2 | 46 | **Cicatrización**: se cura 3 al terminar cada uno de sus turnos. | Cinco Bofetadas · Ventosa a Ventosa · Crecer un Brazo |
| Hombre de Musgo (`hombre_musgo`) | 2 | 58 | **Sueño**: duerme 2 turnos. Cada uno le da 1 de Fuerza. Si lo golpeas, se despierta en el acto. **Cicatrización**: se cura 3 al terminar cada uno de sus turnos. | Abrazo Verde · Lodo en los Ojos · Acurrucarse |
| Gusano de Tubería (`gusano_cieno`) | 2 | 44 | — | Mordisco de Grifo · Irse por el Desagüe · Reventón |
| Tortuga Tabernera (`tortuga_tabernera`) | 2 | 55 | **Inercia**: se suma a sus golpes. Crece si te hace daño; si le paras el ataque entero, la pierde. | Bandejazo · Ronda para Todos · Meterse en el Caparazón |
| Mosquito Barón (`mosquito`) | 2 | 38 | **Vuelo**: los golpes le hacen la mitad. Con 3 golpes cae Aturdido, y después vuelve a subir. | Trompa Fina · Tres Picaduras · Zumbar en tu Oído |
| Ladrón del Aljibe (`ladron_aljibe`) | 2 | 40 | **Fisgoneo**: al empezar su turno gana 4 de escudo por cada carta que te hayas guardado en la mano. | Navaja en la Bota · Tirón · Silbar |
| Caracol Fortaleza (`caracol`) | 2 | 60 | **Envidia**: cada carta de 2 de maná o más que juegues le da 5 de escudo. | Arrastrarse Encima · Baba Defensiva · Otro Piso |
| Barril de Ron (`barril`) | 2 | 48 | — | Rodar Sin Querer · Escupir el Tapón · Tambalearse · Hipo |
| Burbuja Rencorosa (`burbuja`) | 2 | 36 | **Rencor**: al morir te hace 9 de daño (tu escudo lo para). | Rebote Blando · Salpicar Jabón · Hincharse de Rabia |
| Sapo con Corona (`sapo_rey`) | 2 | 55 | — | Tributo Real · Salto Protocolario · Hincharse de Orgullo |
| Nenúfar Carnívoro (`nenufar`) | 2 | 44 | **Gula**: cada carta que juegues sin pagar maná lo cura 4. | Pétalo Dentado · Raíz al Tobillo · Abrirse al Sol |
| Fregona Poseída (`fregona`) | 2 | 41 | **Escurridizo**: el primer golpe de cada turno no le hace nada. | Fregar el Suelo Contigo · Resbalón · Escurrirse |
| Nutria Bandolera (`nutria`) | 2 | 42 | **Ansia de Sangre**: si pierdes vida, gana 1 de Fuerza. | Piedra en la Frente · Cuatro Mordisquitos · Flotar Panza Arriba |
| Esponja Rencorosa (`esponja`) | 2 | 49 | **Hambruna**: al actuar se quita todos sus perjuicios y elementos, y gana 1 de Fuerza por cada uno distinto. **Vidrio Templado**: pierde como mucho el 45 % de su vida en un turno. | Escurrirse Sobre Ti · Frotar · Empaparse |
| Párroco Ahogado (`cura_ahogado`) | 2 | 50 | — | Hisopo · Inmersión Completa · Bendecir el Charco |
| Pirata Ahogado (`pirata_ahogado`) | 2-3 | 54 | **Impuestos**: cada carta que juegues te cuesta 3 de oro; si no te llega, lo pagas con vida. Si lo matas, lo recuperas. | Sablazo Salado · Garfio · Beber del Mar |
| Anguila Eléctrica (`anguila`) | 2-3 | 45 | — | Descarga Mojada · Latigazo Eléctrico · Cargarse |
| Buzo de Bronce (`buzo`) | 2-3 | 56 | **Blindaje**: conserva hasta 14 de escudo de un turno a otro. | Puño de Plomo · Manguera · Cerrar la Escotilla |
| Pulpo Escriba (`pulpo_escriba`) | 2-3 | 46 | — | Ocho Tachones · Tintero · Nube de Notas |
| Tiburón de Aljibe (`tiburon`) | 2-3 | 55 | **Siega**: si te queda un 35 % de tu vida o menos, su golpe más temido hace el triple. | Tres Filas de Dientes · Aleta por Delante · Dar Vueltas |
| Medusa Farolera (`medusa_farol`) | 2-3 | 44 | **Linterna**: si no le aciertas 2 golpes antes de que actúe, el turno siguiente tienes 1 de maná menos. | Tentáculo Suelto · Roce Múltiple · Brillar Bajito |
| Mejillón Gigante (`mejillon`) | 2-3 | 52 | **Cerrada**: los golpes le hacen la mitad hasta que se abre. Abierta, le hacen el doble. | Asomarse · Morder y Cerrar |
| Bruja de los Juncos (`bruja_pantano`) | 2-3 | 45 | **Hambruna**: al actuar se quita todos sus perjuicios y elementos, y gana 2 de Fuerza por cada uno distinto. | Caldero al Aire · Escobazo · Probar un Sorbo |
| Monje de la Marea (`monje_marea`) | 2-3 | 47 | **Manía**: si terminas tu turno con un número par de cartas jugadas (ninguna también cuenta), gana 2 de Fuerza. | Palma de Agua · Marea Viva · Respirar Hondo |
| Alabardero de Coral (`soldado_coral`) | 2-3 | 53 | **Pellejo Duro**: los golpes de 4 o menos solo le hacen 1. | Alabarda · Astillas de Arrecife · Crecer una Capa |
| Garza Mortuoria (`garza`) | 2-3 | 40 | — | Pico de Lanza · Dos Pasos · Posarse |
| Libélula de Vidrio (`libelula`) | 2-3 | 39 | **Grietas**: cada golpe le hace 3 más. | Ala Cortante · Pasada Doble · Refractarse |
| Cofre Hundido (`cofre_hundido`) | 2-3 | 50 | **Astillas**: si un golpe le quita todo el escudo, te hace 6 de daño (tu escudo lo para). | Mordisco de Bisagra · Escupir Monedas · Echar el Cerrojo |
| Ancla sin Barco (`ancla`) | 2-3 | 57 | **Rito**: gana 1 de Fuerza al terminar cada uno de sus turnos. | Caer a Plomo · Cadena al Cuello · Clavarse |
| Mascarón de Proa (`mascaron`) | 2-3 | 52 | — | Romper Olas · Astillas de Quilla · Barniz Nuevo |
| Sanguijuela Titulada (`sanguijuela_doctora`) | 2-3 | 43 | — | Extracción · Segunda Opinión · Consulta Llena |
| Coro de Percebes (`coral_cantante`) | 2-3 | 46 | **Bandada**: son 4. Cuanta menos vida le quede, menos golpes da su ataque de grupo. | Coro Entero · Solista · Cerrar Filas de Conchas |
| Caballito de Guerra (`hipocampo`) | 2-3 | 47 | **Cólera**: cada golpe que lo hiera le da 1 de Fuerza hasta que actúe. | Morro de Trompeta · Coletazo Enroscado · Erguirse |
| Contrabandista de Niebla (`contrabandista`) | 2-3 | 48 | **Sorpresa**: esconde lo que va a hacer hasta que le aciertas un golpe. | Trabuco · Caja de Niebla · Declarar en Aduana |

#### Normales del piso 3 (40)

| Enemigo | Pisos | Vida | Regla | Movimientos |
| --- | --- | --- | --- | --- |
| Ballestero de Hielo (`ballestero`) | 3 | 48 | — | Virote a Placer · Tres al Aire · Parapetarse |
| Piquero de Escarcha (`piquero`) | 3 | 53 | **Pellejo Duro**: los golpes de 5 o menos solo le hacen 1. | Picazo · Pisar Fuerte · Hombro con Hombro |
| Tamborilero Congelado (`tamborilero`) | 3 | 45 | **Manía**: si terminas tu turno con un número par de cartas jugadas (ninguna también cuenta), gana 2 de Fuerza. | Redoble · Baquetazo · Tocar a Rebato |
| Chambelán de Hielo (`chambelan`) | 3 | 47 | **Fisgoneo**: al empezar su turno gana 5 de escudo por cada carta que te hayas guardado en la mano. | Vara de Protocolo · No Está en la Agenda · Cerrar Puertas |
| Lobo de la Tormenta (`lobo_blanco`) | 3 | 47 | **Ansia de Sangre**: si pierdes vida, gana 2 de Fuerza. | A la Garganta · Rasgar · Aullarle a la Ventisca |
| Oso Mal Despertado (`oso`) | 3 | 62 | **Sueño**: duerme 3 turnos. Cada uno le da 1 de Fuerza. Si lo golpeas, se despierta en el acto. | Zarpa de Oso · Abrazo de Oso · Rascarse la Espalda |
| Pingüino Sargento (`pinguino`) | 3 | 46 | **Vigilancia**: a partir de tu 4.ª carta de cada turno, cada una más le da 1 de Fuerza. | Bofetada de Aleta · Sable de Hielo · Deslizarse de Panza |
| Reno sin Trineo (`reno`) | 3 | 50 | **Inercia**: se suma a sus golpes. Crece si te hace daño; si le paras el ataque entero, la pierde. | Cornamenta · Coz de Escarcha · Resoplar |
| Muñeco de Jengibre (`muneco_jengibre`) | 3 | 43 | **Vidas**: un solo golpe le quita como mucho 1/6 de su vida. | Bastón de Caramelo · Glaseado en los Ojos · Volver al Horno |
| Cascanueces (`cascanueces`) | 3 | 51 | **Cerrada**: los golpes le hacen la mitad hasta que se abre. Abierta, le hacen el doble. | Abrir la Mandíbula · Cascar |
| Soldadito de Plomo (`soldado_plomo`) | 3 | 49 | **Blindaje**: conserva hasta 16 de escudo de un turno a otro. | Bayoneta · Descarga Cerrada · Ponerse Firme |
| Trineo Rabioso (`trineo`) | 3 | 48 | **Inercia**: se suma a sus golpes. Crece si te hace daño; si le paras el ataque entero, la pierde. | Atropello · Virar · Subir la Cuesta |
| Canalón de Nieve (`gargola_nieve`) | 3 | 50 | — | Escupir Carámbanos · Descolgarse · Helarse el Lomo |
| Estalactita Impaciente (`estalactita`) | 3 | 43 | **Cuenta Atrás**: baja 1 cada vez que actúa. Si en un turno le quitas un 15 % de su vida o más, sube 1. | Gota Helada · Crujir · Caerse por Fin |
| Armadura de Gala (`fantasma_armadura`) | 3 | 56 | **Astillas**: si un golpe le quita todo el escudo, te hace 7 de daño (tu escudo lo para). | Mandoble de Desfile · Guantelete · Bajar la Visera |
| Cetrera de la Torre (`cetrero`) | 3 | 47 | — | Soltar al Halcón · Guante de Cuero · Silbar Corto |
| Arpa Encantada (`arpa`) | 3 | 45 | **Savia**: cada Habilidad que juegues lo cura 5. | Cuerda Rota · Arpegio · Nana |
| Cocinera Real (`cocinera_real`) | 3 | 54 | — | Cuchillo Jamonero · Olla Hirviendo · Probar el Postre |
| Escultura Inacabada (`escultura_hielo`) | 3 | 50 | **Vidrio Templado**: pierde como mucho el 40 % de su vida en un turno. | Cincelazo · Esquirla a Esquirla · Pulirse |
| Yeti Tímido (`yeti`) | 3 | 60 | **Despecho**: si en tu turno no lo golpeas, gana 3 de Fuerza. | Manotazo Peludo · Bola de Pelo · Esconderse Detrás de un Copo |
| Despensa Congelada (`nevera`) | 3 | 58 | — | Portazo Helado · Guardar las Sobras · Bajar la Temperatura |
| Cometa de Papel (`cometa_papel`) | 3 | 37 | **Vuelo**: los golpes le hacen la mitad. Con 4 golpes cae Aturdido, y después vuelve a subir. | Picado de Papel · Rizo · Subir con el Viento |
| Copista Congelado (`copista`) | 3 | 44 | **Imitación**: uno de sus ataques golpea una vez por cada Ataque que juegues ese turno (como mucho 6). | Copia Fiel · Tintero Helado · Pasar Página |
| Gaitero de las Almenas (`gaitero`) | 3 | 49 | **Rito**: gana 1 de Fuerza al terminar cada uno de sus turnos. | Nota Sostenida · Chillido de Gaita · Hinchar el Fuelle de la Gaita |
| Portaestandarte Roto (`portaestandarte`) | 3 | 47 | **Mártir**: al morir, los que queden a su lado ganan 4 de Fuerza. | Asta al Pecho · Ondear · Pisotear la Nieve |
| Minero de Cristal (`minero_hielo`) | 3 | 52 | **Hervor**: gana 1 por cada golpe que lo toque. | Pico al Rojo · Barrenar · Encender el Candil |
| Patinadora Fantasma (`patinadora`) | 3 | 40 | **Escurridizo**: el primer golpe de cada turno no le hace nada. | Cuchilla de Patín · Pirueta · Deslizarse |
| Zorro de Nueve Pelajes (`chacal_nieve`) | 3 | 43 | **Escamas**: mientras le quede alguna de las 4, los golpes le hacen la mitad. Cada golpe rompe una. | Mordisco de Refilón · Colas de Hielo · Mudar |
| Reloj de Cuco (`reloj_cuco`) | 3 | 45 | **Cuenta Atrás**: baja 1 cada vez que actúa. Si en un turno le quitas un 15 % de su vida o más, sube 1. | Tic · Tac · ¡Cucú! |
| Dama de la Corte (`dama_corte`) | 3-4 | 44 | **Gula**: cada carta que juegues sin pagar maná lo cura 4. | Abanicazo · Comentario Hiriente · Reverencia |
| Caja de Música (`caja_musica`) | 3-4 | 46 | **Costra**: si repites una carta en el mismo turno, gana 5 de escudo. | Pirueta Afilada · Nota Repetida · Darse Cuerda |
| Santo de Vidriera (`vidriera`) | 3-4 | 44 | **Grietas**: cada golpe le hace 4 más. | Filo de Colores · Lluvia de Cristales · Dejar Pasar la Luz |
| Espadachín Zurdo (`espadachin_zurdo`) | 3-4 | 48 | **Escurridizo**: el primer golpe de cada turno no le hace nada. | Estocada Zurda · Molinete · Provocar |
| Verdugo Novato (`verdugo_hielo`) | 3-4 | 55 | **Siega**: si te queda un 35 % de tu vida o menos, su golpe más temido hace el triple. | Hachazo de Prácticas · Tropezar con el Hacha · Tomar Aire |
| Bufón Real (`bufon_real`) | 3-4 | 43 | **Sorpresa**: esconde lo que va a hacer hasta que le aciertas un golpe. | Malabares con Cuchillos · Zancadilla · Chiste Malo · Cabriola |
| Espejo Vanidoso (`espejo_mano`) | 3-4 | 41 | **Reflejo**: te devuelve parte de los 2 primeros golpes grandes que reciba. | Reflejo Afilado · Doble Imagen · Empañarse |
| Contable del Rey (`contable`) | 3-4 | 46 | **Impuestos**: cada carta que juegues te cuesta 4 de oro; si no te llega, lo pagas con vida. Si lo matas, lo recuperas. | Ábaco · Embargo Preventivo · Repasar la Suma |
| Chimenea sin Leña (`chimenea`) | 3-4 | 53 | **Piel Ardiente**: cada carta que le haga daño te deja 1 Ascuas. | Pala de Ceniza · Escupir Brasas · Echar Humo |
| Titiritera (`titiritera`) | 3-4 | 46 | — | Tirar del Hilo · Muñeco al Ataque · Liarte |
| Manto Vacío (`manto`) | 3-4 | 42 | **Gelatina**: se queda la primera carta que juegues cada turno. Las recuperas al matarlo. | Abrochar · Mangas Largas · Subir el Cuello |

#### Normales del piso 4 (39)

| Enemigo | Pisos | Vida | Regla | Movimientos |
| --- | --- | --- | --- | --- |
| Fogonero Sin Turno (`fogonero`) | 4 | 56 | **Rito**: gana 2 de Fuerza al terminar cada uno de sus turnos. | Paletada de Carbón · Pala de Plano · Limpiarse el Sudor |
| Yunque Rencoroso (`yunque_rencor`) | 4 | 60 | **Pellejo Duro**: los golpes de 6 o menos solo le hacen 1. | Caerse Encima · Resonar · Aguantar |
| Tenazas Vivas (`tenazas`) | 4 | 48 | — | Apretar · Arrancar de Cuajo · Al Rojo |
| Sabueso de Ceniza (`sabueso_ceniza`) | 4 | 50 | **Fisgoneo**: al empezar su turno gana 5 de escudo por cada carta que te hayas guardado en la mano. | Bocado de Brasa · Dentelladas · Escarbar |
| Tritón Ígneo (`triton`) | 4 | 47 | **Vidrio Templado**: pierde como mucho el 70 % de su vida en un turno. | Lengua Ardiente · Coletazo · Tomar el Fuego |
| Brasa Enfadada (`brasa_viva`) | 4 | 40 | **Hervor**: gana 1 por cada golpe que lo toque. | Estallido Corto · Chispazo · Avivarse |
| Autómata Oxidado (`automata_oxidado`) | 4 | 54 | **Cuenta Atrás**: baja 1 cada vez que actúa. Si en un turno le quitas un 15 % de su vida o más, sube 1. | Paso Uno · Paso Dos · Paso Tres · Paso Cuatro |
| Mosquetera de Vapor (`mosquetero_vapor`) | 4 | 48 | — | Tiro a Quemarropa · Ráfaga · Soltar Vapor |
| Murciélago de Hollín (`murcielago_brasa`) | 4 | 39 | **Vuelo**: los golpes le hacen la mitad. Con 4 golpes cae Aturdido, y después vuelve a subir. | Morder y Volar · Polvo Negro · Aleteo de Hollín |
| Gremlin Mecánico (`gremlin_llave`) | 4 | 43 | **Escurridizo**: el primer golpe de cada turno no le hace nada. | Llave Inglesa · Aflojar Tornillos · Improvisar un Parche |
| Herrera de Medianoche (`herrera`) | 4 | 54 | **Savia**: cada Habilidad que juegues lo cura 6. | Martillazo de Forja · Chispas al Aire · Templar |
| Calderita (`caldera`) | 4 | 52 | **Cólera**: cada golpe que lo hiera le da 1 de Fuerza hasta que actúe. **Piel Ardiente**: cada carta que le haga daño te deja 1 Ascuas. | Válvula Suelta · Escaldar · Silbar como Tetera |
| Condenado Reincidente (`condenado`) | 4 | 50 | **Vidas**: un solo golpe le quita como mucho 1/5 de su vida. | Grilletes · Lamentarse a Gritos · Acostumbrarse |
| Usurero de Azufre (`banquero`) | 4 | 53 | **Envidia**: cada carta de 2 de maná o más que juegues le da 6 de escudo. | Reclamar la Deuda · Cobro en Especie · Contar Monedas |
| Escorpión de Hierro (`escorpion_hierro`) | 4 | 52 | — | Aguijón · Pinzas · Cerrar las Placas |
| Molinillo de Huesos (`molinillo`) | 4 | 47 | — | Cuatro Aspas · Coger Velocidad · Moler |
| Afilador Ambulante (`verdugo_cuchillas`) | 4 | 49 | **Ansia de Sangre**: si pierdes vida, gana 2 de Fuerza. | Pasada Fina · Doble Filo · Rueda de Afilar |
| Cirio Pascual (`vela_magna`) | 4 | 45 | **Pabilo**: cada turno se quema un poco y gana 2 de Fuerza. | Cera Hirviendo · Llamarada · Gotear |
| Cancerbero Cachorro (`cancerbero_cachorro`) | 4 | 51 | — | Tres Mordiscos · Pelearse entre Ellos · Jadear a Coro |
| Excavadora con Hambre (`pala_mecanica`) | 4 | 59 | — | Cucharón · Tragar Escombros · Motor al Ralentí |
| Alquimista de Alquitrán (`nigromante_grasa`) | 4 | 47 | **Hambruna**: al actuar se quita todos sus perjuicios y elementos, y gana 2 de Fuerza por cada uno distinto. | Frasco de Alquitrán · Bastonazo Pegajoso · Oler los Vapores |
| Jabalí de Remaches (`jabali_hierro`) | 4 | 57 | **Inercia**: se suma a sus golpes. Crece si te hace daño; si le paras el ataque entero, la pierde. | Embestida Remachada · Colmillos de Acero · Rascar el Suelo |
| Soldador Ciego (`soldador`) | 4 | 50 | **Linterna**: si no le aciertas 2 golpes antes de que actúe, el turno siguiente tienes 1 de maná menos. | Soplete · Cordón de Soldadura · Bajar la Careta |
| Serpiente de Cadena (`cadena`) | 4 | 49 | **Astillas**: si un golpe le quita todo el escudo, te hace 6 de daño (tu escudo lo para). | Latigazo de Eslabones · Enroscarse a tu Cuello · Hacerse un Ovillo |
| Carcelera de Abajo (`carcelero_abajo`) | 4 | 57 | **Veto a los Ataques**: cada Ataque que juegues le da 1 de Fuerza para su próxima acción. | Manojo de Llaves · Cerrar la Celda · Hacer la Ronda |
| Charco de Lava (`lava`) | 4 | 55 | **Costra**: si repites una carta en el mismo turno, gana 7 de escudo. | Ola Ardiente · Burbuja · Hacer Costra |
| Buitre de Chatarra (`cuervo_hollin`) | 4 | 43 | **Siega**: si te queda un 35 % de tu vida o menos, su golpe más temido hace el triple. **Vuelo**: los golpes le hacen la mitad. Con 2 golpes cae Aturdido, y después vuelve a subir. | Pico de Lata · Garras Oxidadas · Dar Vueltas Arriba |
| Tragafuegos (`tragafuegos`) | 4 | 48 | **Gula**: cada carta que juegues sin pagar maná lo cura 5. | Escupir Fuego · Antorchas Voladoras · Beber Queroseno |
| Mirilla del Horno (`ojo_horno`) | 4 | 45 | — | Cocer por Fuera · Cocer por Dentro · Cerrar la Puertecita · Darte la Vuelta |
| Carnero de Bronce (`estatua_bronce`) | 4 | 54 | **Reflejo**: te devuelve parte de los 1 primeros golpes grandes que reciba. | Cornada de Bronce · Bufido de Vapor · Plantarse |
| Diablillo de Oficina (`diablillo_oficina`) | 4-5 | 46 | **Impuestos**: cada carta que juegues te cuesta 4 de oro; si no te llega, lo pagas con vida. Si lo matas, lo recuperas. | Sellar · Formulario en Triplicado · Vuelva Usted Mañana |
| Metrónomo Tirano (`metronomo`) | 4-5 | 46 | **Manía**: si terminas tu turno con un número par de cartas jugadas (ninguna también cuenta), gana 3 de Fuerza. | Golpe de Compás · Allegro · Andante |
| Cartero Infernal (`demonio_postal`) | 4-5 | 45 | — | Paquete Urgente · Carta Certificada · Doblar la Ruta |
| Genio Quemado (`lampara`) | 4-5 | 44 | **Vigilancia**: a partir de tu 4.ª carta de cada turno, cada una más le da 1 de Fuerza. | Primer Deseo · Segundo Deseo · Tercer Deseo |
| Mago de los Fogones (`hornilla`) | 4-5 | 44 | — | Bola de Fuego · Otra Bola de Fuego · Buscar en el Grimorio |
| Trío de Diablos (`coro_demonios`) | 4-5 | 46 | **Bandada**: son 3. Cuanta menos vida le quede, menos golpes da su ataque de grupo. | A Tres Voces · Agudo Final · Dar la Nota |
| Fénix Cansado (`fenix_viejo`) | 4-5 | 41 | **Vidas**: un solo golpe le quita como mucho 1/4 de su vida. **Cicatrización**: se cura 3 al terminar cada uno de sus turnos. | Pluma Encendida · Picado Perezoso · Bostezar Humo |
| Payaso Detonador (`payaso_tnt`) | 4-5 | 42 | **Cuenta Atrás**: baja 1 cada vez que actúa. Si en un turno le quitas un 15 % de su vida o más, sube 1. **Rencor**: al morir te hace 8 de daño (tu escudo lo para). | Petardo · Confeti con Clavos · ¡Tachán! |
| Sombra sin Aprendiz (`sombra_forja`) | 4-5 | 46 | **Imitación**: uno de sus ataques golpea una vez por cada Ataque que juegues ese turno (como mucho 6). | Repetir la Lección · Martillito · Tomar Apuntes |

#### Normales del piso 5 en adelante (40)

| Enemigo | Pisos | Vida | Regla | Movimientos |
| --- | --- | --- | --- | --- |
| Astronauta sin Nave (`astronauta`) | 5 | 56 | **Blindaje**: conserva hasta 16 de escudo de un turno a otro. | Puñetazo en Gravedad Cero · Plantar la Bandera · Presurizar el Traje |
| Estrella Fugaz (`estrella_fugaz`) | 5 | 41 | **Cuenta Atrás**: baja 1 cada vez que actúa. Si en un turno le quitas un 15 % de su vida o más, sube 1. | Destello · Estela · Impacto |
| Agujero Negro de Bolsillo (`agujero`) | 5 | 50 | **Gelatina**: se queda la primera carta que juegues cada turno. Las recuperas al matarlo. | Horizonte de Sucesos · Marea · Crecer un Poco |
| Astróloga Agorera (`astrologo`) | 5 | 47 | **Manía**: si terminas tu turno con un número par de cartas jugadas (ninguna también cuenta), gana 3 de Fuerza. | Mercurio Retrógrado · Conjunción · Leer el Horóscopo |
| Nebulosa (`medusa_nebulosa`) | 5 | 45 | **Cicatrización**: se cura 5 al terminar cada uno de sus turnos. | Nacer Estrellas · Polvo Cósmico · Extenderse |
| Funcionario del Vacío (`burocrata`) | 5 | 52 | **Veto a las Habilidades**: cada Habilidad que juegues le da 1 de Fuerza para su próxima acción. | Sello de Denegado · Cola Infinita · Pausa para el Café |
| Almohada Enemiga (`almohada`) | 5 | 49 | **Sueño**: duerme 2 turnos. Cada uno le da 1 de Fuerza. Si lo golpeas, se despierta en el acto. | Almohadazo · Nana Interminable · Mullirse |
| Oveja Número Mil (`oveja_contada`) | 5 | 44 | **Vidas**: un solo golpe le quita como mucho 1/6 de su vida. | Saltar la Valla · Topetazo Lanudo · Balar en Sueños |
| Monstruo del Armario (`monstruo_armario`) | 5 | 57 | **Cerrada**: los golpes le hacen la mitad hasta que se abre. Abierta, le hacen el doble. | Abrir la Puerta · Cerrar de Golpe |
| Calcetín Perdido (`calcetin`) | 5 | 40 | **Escurridizo**: el primer golpe de cada turno no le hace nada. | Talonazo · Olor de Años · Volverse del Revés |
| Cubo Imposible (`sudoku`) | 5 | 54 | — | Cara Roja · Cara Azul · Cara Verde · Cara Amarilla |
| Escalera Infinita (`escalera`) | 5 | 53 | **Savia**: cada Habilidad que juegues lo cura 6. | Peldaño que Falta · Caer Rodando · Un Tramo Más |
| Reina de Naipes (`reina_corazones`) | 5 | 48 | **Gula**: cada carta que juegues sin pagar maná lo cura 5. **Siega**: si te queda un 35 % de tu vida o menos, su golpe más temido hace el triple. | Cortar Cabezas · Barajar · Formar la Guardia |
| Conejo con Prisa (`conejo_reloj`) | 5 | 42 | **Rito**: gana 2 de Fuerza al terminar cada uno de sus turnos. | Patada Trasera · Tictac · Mirar el Reloj |
| Signo de Interrogación (`pregunta`) | 5 | 45 | **Sorpresa**: esconde lo que va a hacer hasta que le aciertas un golpe. | ¿Un Golpe? · ¿Un Escudo? · ¿Tres Golpes? · ¿Y Esto? |
| Atrapasueños Roto (`espantasuenos`) | 5 | 43 | — | Pesadilla Suelta · Hilos Tirantes · Tejer |
| Sonámbulo (`sonambulo`) | 5 | 51 | **Sueño**: duerme 3 turnos. Cada uno le da 1 de Fuerza. Si lo golpeas, se despierta en el acto. **Cicatrización**: se cura 2 al terminar cada uno de sus turnos. | Manotazo Dormido · Hablar en Sueños · Roncar |
| Cosa del Desván (`huesped`) | 5 | 50 | **Envidia**: cada carta de 2 de maná o más que juegues le da 7 de escudo. | Demasiados Brazos · Un Brazo Más · Plegarse |
| Profesor de Nada (`profesor`) | 5 | 46 | **Imitación**: uno de sus ataques golpea una vez por cada Ataque que juegues ese turno (como mucho 6). | Examen Sorpresa · Tizazo · Pasar Lista |
| Pez en Traje (`pecera`) | 5 | 48 | **Astillas**: si un golpe le quita todo el escudo, te hace 8 de daño (tu escudo lo para). | Maletinazo · Salpicar · Cambiar el Agua |
| Dominó Fatal (`domino`) | 5 | 47 | — | Seis Doble · Efecto en Cadena · Barajar las Fichas · Blanca Doble |
| Camaleón Cuántico (`camaleon`) | 5 | 43 | **Escurridizo**: el primer golpe de cada turno no le hace nada. **Vidrio Templado**: pierde como mucho el 60 % de su vida en un turno. | Lengua en Dos Sitios · Aparecer Detrás · Dudar |
| Titán de Bolsillo (`titan_miniatura`) | 5 | 55 | **Pellejo Duro**: los golpes de 7 o menos solo le hacen 1. | Lanzarte el Cielo · Pisotón Diminuto · Cargar con Todo |
| Marioneta sin Hilos (`marioneta_libre`) | 5 | 46 | — | Tijeretazo · Baile Descoyuntado · Colgarse de Nada |
| Señor Televisor (`hombre_tv`) | 5 | 49 | **Vigilancia**: a partir de tu 4.ª carta de cada turno, cada una más le da 1 de Fuerza. | Descarga Estática · Anuncios · Subir el Volumen · Cambiar de Canal |
| Vaca Devuelta (`vaca_abducida`) | 5 | 58 | **Cólera**: cada golpe que lo hiera le da 2 de Fuerza hasta que actúe. | Cornada Interestelar · Leche Verde · Mirarte Fijo |
| Sastre de Pieles (`sastre`) | 5 | 47 | **Ansia de Sangre**: si pierdes vida, gana 2 de Fuerza. | Tijeras de Sastre · Pespunte · Probarte el Traje |
| El Que Repite (`repetidor`) | 5 | 42 | **Costra**: si repites una carta en el mismo turno, gana 6 de escudo. | Grito · Grito, Grito · Grito, Grito, Grito · Silencio |
| Jardinero del Fin (`jardinero_huesos`) | 5 | 53 | — | Sembrar · Podar · Regar |
| Cerebro en Frasco (`cerebro`) | 5 | 44 | **Fisgoneo**: al empezar su turno gana 6 de escudo por cada carta que te hayas guardado en la mano. | Migraña · Impulso Eléctrico · Reflexionar |
| Medialuna Gruñona (`luna_gorro`) | 5 | 50 | **Reflejo**: te devuelve parte de los 1 primeros golpes grandes que reciba. | Marea Alta · Lunático · Eclipse |
| Taza de Té Furiosa (`taza`) | 5 | 41 | **Piel Ardiente**: cada carta que le haga daño te deja 2 Ascuas. | Sorbo Ardiente · Cucharillazo · Poner el Platito |
| Mano del Abismo (`abismo_mano`) | 5 | 56 | — | Chasquido · Agarrar · Hundirse · Puñetazo desde Abajo |
| Gaviota Cósmica (`gaviota_cosmica`) | 5 | 40 | **Vuelo**: los golpes le hacen la mitad. Con 4 golpes cae Aturdido, y después vuelve a subir. | Robo al Vuelo · Picotazo Estelar · Graznar |
| Resorte Nervioso (`muelle`) | 5 | 43 | **Pinchos**: cada carta tuya que le haga daño te hace 4. | Boing · Boing, Boing, Boing · Encogerse |
| Óptico Ambulante (`coleccionista_ojos`) | 5 | 48 | — | Gota en el Ojo · Lupa al Sol · Bastón Blanco · Pestañear |
| Pendiente de Ayer (`nota_adhesiva`) | 5 | 39 | **Despecho**: si en tu turno no lo golpeas, gana 4 de Fuerza. | Recordatorio · Fecha Límite · Pegarse |
| Sombra de Otro (`vaho`) | 5 | 45 | **Caparazón**: no pierde el escudo. Si un golpe se lo quita todo, queda Aturdido. | Pisarte la Sombra · Alargarse · Oscurecer |
| Domador de Cometas (`cometa`) | 5 | 51 | **Mártir**: al morir, los que queden a su lado ganan 4 de Fuerza. | Latigazo Celeste · Lluvia de Rocas · Dar Cuerda a los Suyos |
| Pulga Dimensional (`pulga_dimensional`) | 5 | 38 | **Escurridizo**: el primer golpe de cada turno no le hace nada. **Cólera**: cada golpe que lo hiera le da 1 de Fuerza hasta que actúe. | Picar en Otro Plano · Saltos · Desaparecer un Rato |

#### Élites (38)

| Enemigo | Pisos | Vida | Regla | Movimientos |
| --- | --- | --- | --- | --- |
| Mayordomo de la Cripta (`mayordomo`) | 1 | 86 | **Fisgoneo**: al empezar su turno gana 5 de escudo por cada carta que te hayas guardado en la mano. | Bandeja de Plata · Servir el Consomé · Retirar los Platos · Carraspear |
| Viuda de Negro (`viuda`) | 1 | 84 | **Ansia de Sangre**: si pierdes vida, gana 1 de Fuerza. | Beso de Viuda · Ocho Agujas · Tejer el Luto · Banquete de Bodas |
| Jinete sin Cabeza (`jinete`) | 1 | 90 | **Inercia**: se suma a sus golpes. Crece si te hace daño; si le paras el ataque entero, la pierde. | Carga a Ciegas · Sable de Noche · Lanzarte la Calabaza · Encabritarse |
| Panteón Andante (`panteon`) | 1 | 96 | **Pellejo Duro**: los golpes de 4 o menos solo le hacen 1. | Puerta de Mármol · Visita de los Abuelos · Losa Encima · Cerrar con Llave |
| Abadesa Marchita (`abadesa`) | 1 | 82 | **Impuestos**: cada carta que juegues te cuesta 3 de oro; si no te llega, lo pagas con vida. Si lo matas, lo recuperas. | Regla en los Nudillos · Penitencia · Rosario de Hierro · Rezar por Ti |
| Rey de los Cuervos (`espantajo_rey`) | 1 | 85 | **Vuelo**: los golpes le hacen la mitad. Con 3 golpes cae Aturdido, y después vuelve a subir. | Picotazo Real · Bandada · Plumas en los Ojos · Graznar una Orden |
| Carnicero de la Capilla (`carnicero`) | 1 | 94 | **Siega**: si te queda un 35 % de tu vida o menos, su golpe más temido hace el triple. | Hachuela · Gancho · Picar Fino · Limpiarse las Manos |
| Gran Calabaza (`calabaza_mayor`) | 1 | 88 | **Cicatrización**: se cura 4 al terminar cada uno de sus turnos. | Bocado de Calabaza · Escupir Pepitas · Raíces por el Suelo · Echar Brotes |
| Capitán del Naufragio (`capitan`) | 2 | 92 | **Impuestos**: cada carta que juegues te cuesta 3 de oro; si no te llega, lo pagas con vida. Si lo matas, lo recuperas. | Sable de Abordaje · Cañonazo de Popa · Garfio y Sable · Ron para Todos |
| Bogavante Acorazado (`langosta`) | 2 | 95 | **Caparazón**: no pierde el escudo. Si un golpe se lo quita todo, queda Aturdido. | Pinza Mayor · Pinza Menor · Endurecer la Concha · Coletazo de Espuma |
| Diva del Abismo (`sirena_abismo`) | 2 | 86 | **Savia**: cada Habilidad que juegues lo cura 6. | Agudo Imposible · Tridente · Bis · Saludar al Público |
| Tromba de Agua (`elemental_agua`) | 2 | 90 | **Pellejo Duro**: los golpes de 5 o menos solo le hacen 1. **Cicatrización**: se cura 3 al terminar cada uno de sus turnos. | Ola · Remolino de Fondo · Tragar Agua · Subir el Nivel |
| Serpiente de Aljibe (`serpiente_mar`) | 2 | 88 | **Rito**: gana 1 de Fuerza al terminar cada uno de sus turnos. | Constrictora · Colmillo Hondo · Latigazo de Cola · Sumergirse a Medias |
| Ogro de las Compuertas (`ogro_cloaca`) | 2 | 98 | **Cólera**: cada golpe que lo hiera le da 1 de Fuerza hasta que actúe. | Abrir la Compuerta · Manivelazo · Dos Vueltas de Rueda · Cerrar la Compuerta |
| Barca Fantasma (`barca`) | 2 | 90 | **Sorpresa**: esconde lo que va a hacer hasta que le aciertas un golpe. | Abordaje · Red de Pesca · Farol en la Niebla · Remos sin Manos |
| Medusa Coronada (`medusa_reina`) | 2 | 84 | **Pinchos**: cada carta tuya que le haga daño te hace 3. | Tentáculo Real · Cascada de Hilos · Abrazo Transparente · Flotar con Dignidad |
| General de Invierno (`general`) | 3 | 95 | **Blindaje**: conserva hasta 18 de escudo de un turno a otro. | Espadón de Gala · Descarga de la Guardia · Sin Cuartel · Cavar Posiciones |
| Reina de los Carámbanos (`bruja_nieve`) | 3 | 86 | — | Beso de Escarcha · Lluvia de Carámbanos · Cetro Helado · Palacio de Hielo |
| Dientes de Sable (`tigre`) | 3 | 90 | **Ansia de Sangre**: si pierdes vida, gana 2 de Fuerza. | Colmillo Largo · Zarpazo a Zarpazo · Salto · Agazaparse |
| Gigante de Granizo (`gigante_hielo`) | 3 | 100 | **Astillas**: si un golpe le quita todo el escudo, te hace 8 de daño (tu escudo lo para). | Puño de Granizo · Granizada · Aliento Blanco · Rehacerse |
| Maestro de Capilla (`organista`) | 3 | 87 | **Manía**: si terminas tu turno con un número par de cartas jugadas (ninguna también cuenta), gana 3 de Fuerza. | Acorde Mayor · Escala Cromática · Silencio de Negra · Afinar los Tubos |
| Amazona de la Ventisca (`caballera`) | 3 | 92 | — | Lanza en Ristre · Pasada Doble · Coces de Nieve · Reagruparse |
| Gárgola Obispo (`gargola_mayor`) | 3 | 93 | **Reflejo**: te devuelve parte de los 1 primeros golpes grandes que reciba. | Báculo de Piedra · Alas de Sillar · Excomunión · Volverse Estatua |
| Gran Titiritero (`titiritero_mayor`) | 3-4 | 85 | — | Hilo de Seda · Función Doble · Atar de Manos · Saludo Final |
| Matrona del Crisol (`fundidora`) | 4 | 95 | **Piel Ardiente**: cada carta que le haga daño te deja 2 Ascuas. | Cucharón de Hierro Fundido · Moldear a Golpes · Vaciar el Crisol · Enfriar en Agua |
| Dragón Adolescente (`dragon_joven`) | 4 | 98 | **Cólera**: cada golpe que lo hiera le da 1 de Fuerza hasta que actúe. | Llamarada Malhumorada · Coletazo y Portazo · Morder por Morder · Encerrarse en sus Alas |
| Maquinista Maldito (`maquinista`) | 4 | 92 | **Inercia**: se suma a sus golpes. Crece si te hace daño; si le paras el ataque entero, la pierde. | Descarrilar · Biela al Rojo · Silbato de Vapor · Echar el Freno |
| Juez de los Condenados (`juez`) | 4 | 90 | **Veto a los Ataques**: cada Ataque que juegues le da 1 de Fuerza para su próxima acción. | Mazo de la Ley · Agravantes · Artículos Uno, Dos y Tres · Receso |
| Titán de Engranajes (`titan_engranaje`) | 4 | 102 | **Costra**: si repites una carta en el mismo turno, gana 9 de escudo. | Pistón Derecho · Pistón Izquierdo · Triturar · Engrasarse |
| Madre de las Brasas (`salamandra_madre`) | 4 | 94 | **Hervor**: gana 1 por cada golpe que lo toque. | Fogonazo · Coletazo de Lava · Zarpas de Tizón · Incubar |
| Cobradora de Almas (`succubo`) | 4-5 | 86 | **Gula**: cada carta que juegues sin pagar maná lo cura 6. | Látigo de Seda · Contrato Leonino · Cobrar por Adelantado · Reírse Bajito |
| Custodio de la Última Puerta (`custodio`) | 5 | 96 | **Blindaje**: conserva hasta 20 de escudo de un turno a otro. | Llave Maestra · Portazo Final · Tres Cerrojos · Atrancar |
| Devorasueños (`devorasuenos`) | 5 | 90 | **Sueño**: duerme 2 turnos. Cada uno le da 1 de Fuerza. Si lo golpeas, se despierta en el acto. **Rito**: gana 1 de Fuerza al terminar cada uno de sus turnos. | Morder la Almohada · Pesadilla · Ojos en la Oscuridad · Bostezo Enorme |
| Arquitecto Imposible (`arquitecto`) | 5 | 88 | **Vigilancia**: a partir de tu 4.ª carta de cada turno, cada una más le da 1 de Fuerza. | Compás · Mover Tabiques · Reforma Integral · Reforzar los Muros |
| Orfeón de Máscaras (`orfeon`) | 5 | 87 | — | Máscara de Ira · Máscara de Pena · Máscara de Risa · Máscara de Miedo |
| Leviatán de Bañera (`leviatan_bolsillo`) | 5 | 97 | **Escamas**: mientras le quede alguna de las 6, los golpes le hacen la mitad. Cada golpe rompe una. | Tragar el Océano · Aletazo · Chorro a Presión · Sumergirse en Nada |
| Crononauta Perdido (`crononauta`) | 5 | 89 | **Cuenta Atrás**: baja 1 cada vez que actúa. Si en un turno le quitas un 15 % de su vida o más, sube 1. **Escurridizo**: el primer golpe de cada turno no le hace nada. | Golpe de Ayer · Golpe de Mañana · Ajustar la Hora · Ahora |
| Bestia del Tapiz (`bestia_tapiz`) | 5 | 93 | **Vidas**: un solo golpe le quita como mucho 1/9 de su vida. | Garras Bordadas · Hilachas · Coser la Herida · Remendarse Sola |

#### Jefes (28)

| Enemigo | Pisos | Vida | Regla | Movimientos |
| --- | --- | --- | --- | --- |
| El Obispo Enterrado (`obispo`) | 1 | 142 | **Vigilancia**: a partir de tu 4.ª carta de cada turno, cada una más le da 1 de Fuerza. | Báculo · Letanía · Absolución · Homilía Eterna · Misa Negra · Extremaunción |
| El Osario (`coloso_huesos`) | 1 | 152 | **Cicatrización**: se cura 4 al terminar cada uno de sus turnos. | Puñado de Cráneos · Avalancha de Costillas · Encajar una Pieza · Fémur Prestado · Recomponerse · Alud |
| La Madre de los Cuervos (`cuervo_madre`) | 1 | 134 | **Vuelo**: los golpes le hacen la mitad. Con 4 golpes cae Aturdido, y después vuelve a subir. **Siega**: si te queda un 35 % de tu vida o menos, su golpe más temido hace el triple. | Garras en Picado · Nube de Picos · Sacar los Ojos · Extender las Alas · Luto · Festín de Carroña |
| El Jardín Prohibido (`jardin`) | 1 | 146 | **Pinchos**: cada carta tuya que le haga daño te hace 3. | Rosa Maestra · Mil Espinas · Polen Dorado · Abono · Floración · Hora de Cierre |
| El Almirante Ahogado (`almirante`) | 2 | 156 | **Impuestos**: cada carta que juegues te cuesta 3 de oro; si no te llega, lo pagas con vida. Si lo matas, lo recuperas. | Andanada · Sable del Almirante · Salva de Bienvenida · Izar la Mayor · Zafarrancho · Fuego a Discreción |
| La Ballena Pálida (`ballena`) | 2 | 172 | **Pellejo Duro**: los golpes de 5 o menos solo le hacen 1. | Coletazo Blanco · Tragar · Chorro · Panzada · Canto Profundo · Remolino Blanco |
| La Reina de la Ciénaga (`reina_cienaga`) | 2 | 138 | **Hambruna**: al actuar se quita todos sus perjuicios y elementos, y gana 2 de Fuerza por cada uno distinto. | Cetro de Juncos · Enjambre de Mosquitos · Beso de Sapo · Hundir los Pies · Crecida · Tragarte el Fango |
| El Guardián de la Esclusa (`guardian_esclusa`) | 2 | 164 | **Blindaje**: conserva hasta 20 de escudo de un turno a otro. | Compuerta · Presión · Cadenas de Ancla · Cerrar del Todo · Doble Vuelta de Llave · Riada |
| La Tormenta de Abajo (`anguila_madre`) | 2 | 150 | — | Relámpago · Trueno · Descargas · Acumular Carga · Ojo de la Tormenta · Cielo Abierto |
| Lo que Vive en el Pozo (`gemelos_pozo`) | 2 | 154 | **Fisgoneo**: al empezar su turno gana 6 de escudo por cada carta que te hayas guardado en la mano. | Brazo Largo · Muchos Brazos · Tirar de Ti · Hacerse Eco · Salir un Poco Más · Asomarse Entero |
| La Emperatriz del Invierno (`reina_nieves`) | 3 | 152 | — | Cetro de Enero · Tormenta de Cristal · Mirada Bajo Cero · Palacio Interior · Noche Polar · Corazón Helado |
| El Mariscal Sin Ejército (`mariscal`) | 3 | 154 | **Cólera**: cada golpe que lo hiera le da 1 de Fuerza hasta que actúe. | Carga · Fuego Cruzado · Bandera en Alto · Sin Prisioneros · Última Orden · A Muerte |
| El Abuelo de la Montaña (`yeti_rey`) | 3 | 174 | **Sueño**: duerme 2 turnos. Cada uno le da 1 de Fuerza. Si lo golpeas, se despierta en el acto. | Puño de Alud · Rodar Rocas · Rugido · Sacudirse la Nieve · Despertar del Todo · Derrumbar la Cueva |
| La Dramaturga (`dramaturga`) | 3 | 146 | **Imitación**: uno de sus ataques golpea una vez por cada Ataque que juegues ese turno (como mucho 6). **Siega**: si te queda un 35 % de tu vida o menos, su golpe más temido hace el triple. | Primer Acto · Giro Inesperado · Monólogo · Mutis por el Foro · Segundo Acto · Tragedia |
| La Dama Negra (`ajedrez`) | 3 | 155 | — | Diagonal · Gambito · Peones · Enroque · Jaque · Jaque Mate |
| El Gran Circo de Invierno (`oso_circo`) | 3 | 158 | **Sorpresa**: esconde lo que va a hacer hasta que le aciertas un golpe. | Zarpa del Oso · Bicicleta Diminuta · Mazas al Aire · Redoble de Tambor · El Más Difícil Todavía · Triple Mortal |
| El Emperador de Brasas (`emperador_fuego`) | 4 | 166 | **Piel Ardiente**: cada carta que le haga daño te deja 2 Ascuas. | Espada Encendida · Tres Soles · Decreto Ardiente · Ejecución · Arder de Verdad · Mundo en Llamas |
| La Máquina que Piensa (`maquina`) | 4 | 178 | **Cuenta Atrás**: baja 1 cada vez que actúa. Si en un turno le quitas un 15 % de su vida o más, sube 1. | Calcular · Ejecutar · Compilar · Borrar Datos · Aprender de Ti · Optimizar · Conclusión |
| El Dragón del Tesoro (`dragon_oro`) | 4 | 176 | **Envidia**: cada carta de 2 de maná o más que juegues le da 8 de escudo. | Aliento de Oro · Zarpa entre Monedas · Contarte los Huesos · Echarse Encima del Oro · Falta una Moneda · Furia Avara |
| El Consejo de Abajo (`consejo`) | 4 | 160 | **Bandada**: son 3. Cuanta menos vida le quede, menos golpes da su ataque de grupo. | Votación · Moción de Censura · Mano Alzada · Aplazar la Sesión · Estado de Excepción · Unanimidad |
| La Que Forjó el Mundo (`forjador_mundos`) | 4 | 170 | **Rito**: gana 1 de Fuerza al terminar cada uno de sus turnos. | Martillo del Primer Día · Chispas de Estrella · Volver a Fundir · Corregir un Error · Segundo Intento · Borrar y Empezar |
| Cerbero (`cerbero`) | 4 | 172 | **Ansia de Sangre**: si pierdes vida, gana 2 de Fuerza. | Tres Dentelladas · Morder y Sacudir · Ladrido Triple · Enterrar el Hueso · Soltar la Correa · Tirar Cada Una por su Lado |
| El Sol Negro (`sol_negro`) | 5 | 158 | **Reflejo**: te devuelve parte de los 1 primeros golpes grandes que reciba. | Llamarada Fría · Rayos · Eclipse Total · Colapso · Supernova · Ceniza de Estrella |
| La Que Corta los Hilos (`tejedor_destino`) | 5 | 158 | **Siega**: si te queda un 35 % de tu vida o menos, su golpe más temido hace el triple. | Medir · Hilar Fino · Enredar tu Destino · Tijeras · Cambiar de Ovillo · Corte Limpio |
| El Último Lector (`bibliotecario`) | 5 | 154 | **Fisgoneo**: al empezar su turno gana 8 de escudo por cada carta que te hayas guardado en la mano. | Tapa Dura · Fe de Erratas · Pasar Páginas · Leer en Voz Baja · Capítulo Final · Fin |
| El Durmiente (`durmiente`) | 5 | 158 | **Sueño**: duerme 3 turnos. Cada uno le da 1 de Fuerza. Si lo golpeas, se despierta en el acto. | Dar una Vuelta en la Cama · Monstruos de Debajo · Hablar Dormido · Taparse la Cabeza · Pesadilla de las Malas · Medio Despertar |
| El Rey del Revés (`rey_reves`) | 5 | 164 | **Escurridizo**: el primer golpe de cada turno no le hace nada. | Primero el Final · Cinco Golpes, el Quinto Primero · Ley al Revés · Coronarse los Pies · Poner Todo Derecho · Volver a Empezar |
| Lo del Fondo (`fondo`) | 5 | 176 | **Cicatrización**: se cura 6 al terminar cada uno de sus turnos. | Mandíbula de Roca · Cavar · Temblor · Respirar · Abrir los Demás Ojos · Más Abajo |

### Medido con los bots (28-12-2026)

Un duelo nuevo del laboratorio (`foes`): en cada pelea de una partida del jugador medio se prueban además, con ese mismo mazo, varios enemigos del piso. Más de 50.000 peleas. Vida que quitan de media:

| Piso | Normales (antes / nuevos) | Élites | Jefes |
| --- | --- | --- | --- |
| 1 | 2,0 % / 2,6 % | 4,8 / 6,2 | 11,2 / 12,7 |
| 2 | 1,7 / 2,1 | 4,6 / 6,9 | 7,8 / 13,5 |
| 3 | 1,3 / 1,8 | 2,4 / 4,3 | 14,2 / 14,9 |
| 4 | 1,2 / 2,5 | 1,4 / 4,8 | 11,7 / 15,3 |
| 5 | 1,6 / 1,9 | 0,4 / 4,2 | 10,1 / 19,8 |

Son los números de antes del ajuste. Después bajaron 24 que se salían (el que más, el Sol Negro: Reflejo de 3 a 1; también el Mariscal, el Almirante, el Capitán, la Reina de la Ciénaga y el Camaleón) y subieron tres jefes flojos (la Dramaturga, la Reina de las Nieves y la Madre Cuervo). **Reflejo** en un piso hondo mata: con golpes de miles, la mitad de vuelta es una partida; no pasar de 1 desde el piso 3.

La primera tanda, medida aparte: medido con los bots del 28-12-2026 (600 partidas del novato y 120 del medio, con la hoguera puesta): solos quitan al novato entre el 3 y el 9 % de la vida (la media de su piso es 4,5 %). La partida no cambia: el
novato llega de media al piso 3,1 (igual que antes) y el medio alcanza el 5 en el 68 % (antes 62 %, dentro del ruido). El Ajo Vil se alargaba demasiado con quien pega poco: bajó de 40 a 34 de vida y Pelarse de 8 a 5
de escudo; también bajaron Nota Grave (12 a 11) y Desprenderse (6×2 a 5×2).

## Enemigos originales

| Enemigo | Id | Nivel | Vida | Identidad | Patrón | Hoja |
|---|---|---|---|---|---|---|
| Espectro | `espectro` | Normal | 42 | Lamento | Zarpazo Espectral (A 11) ×2 → Lamento (Débil 2, Frágil 1) | `wraith_sheet.png` |
| Babosa Ácida | `babosa` | Normal | 46 | Corrosión | Escupitajo Ácido (A 5, Frágil 2) → Golpe Viscoso (A 10) → Corroer (Vulnerable 2, B 5) | `slime_sheet.png` |
| Gusano de Tumba | `gusano` | Normal | 52 | Veneno | Mordida Pútrida (A 6, Veneno 3) → Enterrarse (B 12) → Bilis | `worm_sheet.png` |
| Ojo Vigilante | `ojo` | Normal | 34 | Debuffs | Mirada Fija → Rayo Ocular (A 8) → Pavor | `eye_sheet.png` |
| Cráneo Ígneo | `craneo` | Normal | 38 | Agresivo | Llamarada (A 7) ×2 → Avivar (+Fuerza) | `skull_sheet.png` |
| Murciélago Vampiro | `murcielago` | Normal | 30 | Robo de vida | Mordisco Vampírico (A 7, roba vida) → Picado (A 3×3) → Chillido | `bat_sheet.png` |
| Seta Explosiva | `seta` | Normal | 28 | Cuenta atrás (Mecha 3) | Nube de Esporas → Hincharse (B 8) → ¡Explosión! (A 24, muere) | `bomb_sheet.png` |
| Gólem de Musgo | `golem` | Normal | 72 | Muro | Muralla (B 10, escudo al aliado) → Puñetazo de Roca (A 13) → Endurecer (B 12) | `golem_sheet.png` |
| Acólito de Ceniza | `acolito` | Normal | 40 | Apoyo | Bendición de Ceniza (Fuerza y cura a aliados) → Incensario (A 6) → Penitencia → Incensario | `acolyte_sheet.png` |
| Diablillo | `diablillo` | Normal | 32 | Muy agresivo | Zarpazos (A 3×3) → Bola de Fuego (A 11, Vulnerable) → Zarpazos → Burla (+Fuerza) | `imp_sheet.png` |
| Mímico | `mimico` | Normal | 60 | Emboscada | Fingir (B 15) → Dentellada (A 18) → Lengüetazo (A 4×3) → Dentellada (A 12) | `mimic_sheet.png` |
| El Verdugo | `verdugo` | Élite | 92 | Ejecución | Sentencia (B 8, Vulnerable) → Hachazo (A 14) → Afilar (B 10) → Decapitar (A 21) | `executioner_sheet.png` |
| Bruja del Pantano | `bruja` | Élite | 80 | Maleficios | Maleficio → Rayo de Ciénaga (A 9) → Caldero Burbujeante (B 10, Moho) → Muñeco Vudú (A 4×3) | `hag_sheet.png` |
| Gárgola | `gargola` | Élite | 84 | Piel de piedra | Petrificar (B 18) → Picado (A 5×3) → Zarpazo de Piedra (A 11) | `gargoyle_sheet.png` |
| Minotauro | `minotauro` | Élite | 100 | Embestida | Escarbar (B 12) → Embestida (A 15, crece cada vez) → Pisotón (A 9) | `minotaur_sheet.png` |
| Escorpión Rey | `escorpion` | Élite | 88 | Veneno letal | Aguijonazo (A 7) → Pinzas (A 5×2) → Caparazón (B 14) → Toxina | `scorpion_sheet.png` |
| Reina Micélida | `micelida` | Jefe | 138 | Esporas y Moho | Lluvia de Esporas (A 6) → Raíces Estranguladoras (A 10) → Brote de Moho (B 12) | `mycelid_sheet.png` |
| La Tejedora | `tejedora` | Jefe | 126 | Debuffs y Banquete | Hilos Pegajosos → Colmillo (A 9) → Capullo de Seda (B 10) → Banquete (A 5×5) | `weaver_sheet.png` |
| Caballero Hueco | `caballero` | Jefe | 150 | Espadas flotantes (Espadas 2) | Danza de Espadas (A 4×2) → Llamar al Acero (B 8) → Estocada Doble (A 8×2) → … → Tajo del Verdugo (A 17) | `knight_sheet.png` |

Reglas originales:
- Los élites y jefes se enfurecen al 50 % de vida (Furia).
- Si cae un miembro de una pareja original, el otro busca Venganza.
- En los pisos 2 y siguientes de las partidas `Original` el jefe es el Señor de la Cripta, que no tiene hoja propia.
- Las secuencias exactas (1368 intenciones) las comprueba `EnemyParityTests` contra el motor Python.

Parejas originales:
- Piso 1: El Culto del Fuego (Acólito + Cráneo), Muro Corrosivo (Gólem + Babosa), Vigía y Cazador (Ojo + Murciélago), Cementerio Podrido (Gusano + Seta) y Procesión de Ceniza (Espectro + Acólito).
- Pisos superiores: Trampa del Tesoro (Mímico + Diablillo).
- Desde el piso 3 hay tríos: una de cada cuatro parejas trae un tercer enemigo suelto.

## Sprites

- **Estilo:** los sprites nuevos (y los que el usuario pida rehacer) siguen `docs/art-style.md`, el estilo aprobado el 27-10-2026. Los generadores de esta sección quedan para regenerar las hojas actuales tal cual.
- Las 17 hojas nuevas del piso 1 las genera `Tools/GenerateEnemyArt.py`, las 15 del piso 2 `Tools/GenerateEnemyArtFloor2.py`
  y las 15 del piso 3 `Tools/GenerateEnemyArtFloor3.py` (Python 3.10+ y Pillow 11+, siempre con el mismo resultado). Los de
  los pisos 2 y 3 importan las primitivas, la validación y el formato del del piso 1 sin cambiarlo.
- Las de los pisos 1, 2 y 3 se han rehecho con el método obligatorio (`docs/art-style.md` §3.1): una página por enemigo en
  `Tools/VfxLab/enemies/<id>.html`, exportada por `Tools/VfxLab/export_enemy_art.py` (las del piso 3 el 28-11-2026). Los
  generadores antiguos se saltan a cualquier enemigo que tenga su página terminada (sin `<meta name="draft">`), así que ya
  no regeneran ninguna hoja.
- Las 15 del piso 4 nacieron en PixelLab (23-12-2026): no tienen generador ni página HTML. Se montan con
  `Tools/PixelLab/pixellab_enemy.py build <id>` desde `Tools/PixelLab/enemies/<id>.json` (`docs/pixellab-workflow.md` §5).
- Las 8 de «Más variedad» y las 30 de «La horda» (25-12-2026) y las 10 de «La feria» (28-12-2026) salen del editor de sprites del usuario: `Tools/SpriteEnemies` (ver esa sección).
- Usan el mismo formato JSON que las 19 originales.
- El generador valida cada hoja: claves y filas, alfa del idle, destello de `hurt` 72/53/23 %, contorno oscuro, y que toda acción salvo `death` y las terminales acabe en el frame 0 del idle.

```powershell
python Tools/GenerateEnemyArt.py                        # regenera las 17 hojas
python Tools/GenerateEnemyArt.py --check                # compara byte a byte con las del repositorio
python Tools/GenerateEnemyArt.py --preview TestResults/enemy-art   # hojas de contacto ×2
python Tools/GenerateEnemyArt.py --styles               # puntos para EnemyAnimator.Styles
python Tools/GenerateEnemyArtFloor2.py                  # regenera las 15 hojas del piso 2 (mismas opciones)
python Tools/GenerateEnemyArtFloor2.py --check
python Tools/GenerateEnemyArtFloor3.py                  # regenera las 15 hojas del piso 3 (mismas opciones)
python Tools/GenerateEnemyArtFloor3.py --check
```

Nunca toca las hojas originales ni las de héroes.

### Enemigos redibujados con el método HTML (`docs/art-style.md` §3.1)

| Enemigo | Página | Hoja | Desde |
|---|---|---|---|
| Espectro | `Tools/VfxLab/enemies/wraith.html` | `wraith_sheet.png` + `wraith_halo.png`, celda 128×96 | 12-11-2026 |
| Babosa Ácida | `Tools/VfxLab/enemies/slime.html` | `slime_sheet.png` + `slime_halo.png`, celda 128×96 | 12-11-2026 |
| Gusano de Tumba | `Tools/VfxLab/enemies/worm.html` | `worm_sheet.png` + `worm_halo.png`, celda 128×96 | 12-11-2026 |
| Ojo Vigilante | `Tools/VfxLab/enemies/eye.html` | `eye_sheet.png` + `eye_halo.png`, celda 144×96 | 12-11-2026 |
| Cráneo Ígneo | `Tools/VfxLab/enemies/skull.html` | `skull_sheet.png` + `skull_halo.png`, celda 128×96 | 12-11-2026 |
| Murciélago Vampiro | `Tools/VfxLab/enemies/bat.html` | `bat_sheet.png` + `bat_halo.png`, celda 152×104 | 27-11-2026 |
| Seta Explosiva | `Tools/VfxLab/enemies/bomb.html` | `bomb_sheet.png` + `bomb_halo.png`, celda 144×100 | 27-11-2026 |
| Gólem de Musgo | `Tools/VfxLab/enemies/golem.html` | `golem_sheet.png` + `golem_halo.png`, celda 144×104 | 27-11-2026 |
| Acólito de Ceniza | `Tools/VfxLab/enemies/acolyte.html` | `acolyte_sheet.png` + `acolyte_halo.png`, celda 144×104 | 27-11-2026 |
| Diablillo | `Tools/VfxLab/enemies/imp.html` | `imp_sheet.png` + `imp_halo.png`, celda 144×100 | 27-11-2026 |
| Mímico | `Tools/VfxLab/enemies/mimic.html` | `mimic_sheet.png` + `mimic_halo.png`, celda 144×100 | 27-11-2026 |
| El Verdugo | `Tools/VfxLab/enemies/executioner.html` | `executioner_sheet.png` + `executioner_halo.png`, celda 184×124 | 27-11-2026 |
| Bruja del Pantano | `Tools/VfxLab/enemies/hag.html` | `hag_sheet.png` + `hag_halo.png`, celda 184×124 | 27-11-2026 |
| Gárgola | `Tools/VfxLab/enemies/gargoyle.html` | `gargoyle_sheet.png` + `gargoyle_halo.png`, celda 192×124 | 27-11-2026 |
| Minotauro | `Tools/VfxLab/enemies/minotaur.html` | `minotaur_sheet.png` + `minotaur_halo.png`, celda 192×124 | 27-11-2026 |
| Escorpión Rey | `Tools/VfxLab/enemies/scorpion.html` | `scorpion_sheet.png` + `scorpion_halo.png`, celda 208×124 | 27-11-2026 |
| Reina Micélida | `Tools/VfxLab/enemies/mycelid.html` | `mycelid_sheet.png` + `mycelid_halo.png`, celda 208×124 | 27-11-2026 |
| La Tejedora | `Tools/VfxLab/enemies/weaver.html` | `weaver_sheet.png` + `weaver_halo.png`, celda 224×124 | 27-11-2026 |
| Caballero Hueco | `Tools/VfxLab/enemies/knight.html` | `knight_sheet.png` + `knight_halo.png`, celda 208×124 (espadas: `knight_blade.png`) | 27-11-2026 |
| Rata de Cripta | `Tools/VfxLab/enemies/rat.html` | `rat_sheet.png` + `rat_halo.png`, celda 128×100 | 27-11-2026 |
| Larva | `Tools/VfxLab/enemies/larva.html` | `larva_sheet.png` + `larva_halo.png`, celda 128×100 | 27-11-2026 |
| Víbora | `Tools/VfxLab/enemies/viper.html` | `viper_sheet.png` + `viper_halo.png`, celda 128×100 | 27-11-2026 |
| Cieno Menor | `Tools/VfxLab/enemies/ooze_small.html` | `ooze_small_sheet.png` + `ooze_small_halo.png`, celda 128×100 | 27-11-2026 |
| Cieno Mayor | `Tools/VfxLab/enemies/ooze.html` | `ooze_sheet.png` + `ooze_halo.png`, celda 160×108 | 27-11-2026 |
| Escarabajo Acorazado | `Tools/VfxLab/enemies/beetle.html` | `beetle_sheet.png` + `beetle_halo.png`, celda 144×108 | 27-11-2026 |
| Erizo de Hueso | `Tools/VfxLab/enemies/bonehog.html` | `bonehog_sheet.png` + `bonehog_halo.png`, celda 144×108 | 27-11-2026 |
| Madre Larva | `Tools/VfxLab/enemies/broodmother.html` | `broodmother_sheet.png` + `broodmother_halo.png`, celda 160×108 | 27-11-2026 |
| Cuervo Carroñero | `Tools/VfxLab/enemies/crow.html` | `crow_sheet.png` + `crow_halo.png`, celda 144×108 | 27-11-2026 |
| Sapo Glotón | `Tools/VfxLab/enemies/toad.html` | `toad_sheet.png` + `toad_halo.png`, celda 160×108 | 27-11-2026 |
| Rey Rata | `Tools/VfxLab/enemies/ratking.html` | `ratking_sheet.png` + `ratking_halo.png`, celda 208×120 | 27-11-2026 |
| Coloso de la Forja | `Tools/VfxLab/enemies/colossus.html` | `colossus_sheet.png` + `colossus_halo.png`, celda 208×120 | 27-11-2026 |
| Duelista Espectral | `Tools/VfxLab/enemies/duelist.html` | `duelist_sheet.png` + `duelist_halo.png`, celda 208×120 | 27-11-2026 |
| El Gran Inquisidor | `Tools/VfxLab/enemies/inquisitor.html` | `inquisitor_sheet.png` + `inquisitor_halo.png`, celda 224×124 | 27-11-2026 |
| La Sierpe Mudapiel | `Tools/VfxLab/enemies/serpent.html` | `serpent_sheet.png` + `serpent_halo.png`, celda 224×124 | 27-11-2026 |
| El Sepulturero | `Tools/VfxLab/enemies/gravedigger.html` | `gravedigger_sheet.png` + `gravedigger_halo.png`, celda 192×124 | 27-11-2026 |
| La Plañidera | `Tools/VfxLab/enemies/mourner.html` | `mourner_sheet.png` + `mourner_halo.png`, celda 192×124 | 27-11-2026 |

Cada página es a la vez el visor (ábrela en el navegador) y la fuente de la hoja. Los brazos, mangas y dedos se escriben
fotograma a fotograma (regla del usuario del 12-11-2026); en los que no tienen brazos, la forma de todo el cuerpo (la Babosa:
lomo, anchos, pie y salpicadura del gel en cada fotograma). Cada hoja conserva los clips, el mapa `moves` y los golpes que ya
esperaba el juego, a 12 fps: reposo 24 (bucle), acciones que acaban en el fotograma 0 del reposo y muerte que acaba vacía
(Espectro: ataque 10, daño 7, habilidad 12, muerte 17; Babosa: ataque 11 con golpe en el 5, escupitajo 10 con golpe en el 5,
habilidad 12, daño 7, muerte 17; Gusano: ataque 10 con golpe en el 4, `burrow` 12, habilidad 12, daño 7, muerte 17; Ojo:
ataque 10 con el rayo en el 4, habilidad 12, daño 7, muerte 17; Cráneo: ataque 10 con la llamarada en el 3, habilidad 12,
daño 7, muerte 17; Murciélago: ataque 11 con mordiscos en el 4 y el 6, daño 7, habilidad 10, muerte 17; Seta: ataque 10 con
golpe en el 3, habilidad 10, `explode` 14 (terminal, revienta en el 5 y acaba vacía), daño 7, muerte 17; Gólem: ataque 10
con golpe en el 4, habilidad 12, daño 7, muerte 17; Acólito: ataque 10 con golpe en el 4, habilidad 12, daño 7, muerte 17;
Diablillo: ataque 12 con zarpazos en el 3, 5 y 7, `fireball` 12 con impacto en el 7, habilidad 12, daño 7, muerte 17;
Mímico: ataque 10 con golpe en el 4, `lick` 12 con latigazos en el 3, 5 y 7, habilidad 12, daño 7, muerte 17; Verdugo:
ataque 10 con golpe en el 4, `behead` 12 con golpe en el 5, `sharpen` 12, habilidad 12; Bruja: ataque 10 con golpe en el 4,
`voodoo` 12 con pinchazos en el 2, 4 y 6, `brew` 12, habilidad 12; Gárgola: ataque 10 con golpe en el 3, `dive` 20 con
picados en el 6, 9 y 12, `petrify` 13, habilidad 12; Minotauro: ataque 10 con golpe en el 5, `charge` 14 con cornada en el
6, `paw` 10, habilidad 12; Escorpión Rey: ataque 10 con pinzas en el 3 y el 5, `sting` 10 con golpe en el 4, `spray` 10 con
golpe en el 5, habilidad 12; Reina Micélida: ataque 10 con golpe en el 3, `spores` 12 con golpe en el 6, habilidad 12;
Tejedora: ataque 10 con golpe en el 3, `feast` 12 con mordiscos en el 3, 5 y 7, `web` 12 con golpe en el 5, habilidad 12;
Caballero Hueco: ataque 10 con golpe en el 4, `double` 10 con tajos en el 3 y el 6, `command` 12 con golpe en el 4 (las
espadas flotantes las sigue lanzando el juego), habilidad 12; los ocho con daño 7 y muerte 17), con halo. La ampliación
del piso 1, todos con daño 7 y muerte 17: Rata, Larva, Víbora y Cieno Menor con ataque 10 (golpe en el 4), habilidad 12
y `spawn` 10 (salen del suelo al invocarlos); Cieno Mayor: ataque 10 (4), habilidad 12 y `split` 14 terminal (revienta
en el 7 y acaba vacío); Escarabajo: ataque 10 (4), `ram` 12 (6), habilidad 12; Erizo: ataque 10 (4), `quills` 10 (3, 5 y
7), habilidad 12; Madre Larva: ataque 10 (4), `lay` 12 (6), habilidad 12; Cuervo: ataque 11 (4 y 6), `gouge` 10 (5),
habilidad 12; Sapo: ataque 10 (4), `tongue` 10 (4), `swallow` 12, habilidad 12. Élites y jefes del piso 1, también con daño
7 y muerte 17: Rey Rata: ataque 10 (4), `tail` 12 (4, 6 y 8), `call` 12 (6), habilidad 12; Coloso: ataque 10 (4), `hammer`
14 (8), `stoke` 12, `stun` 12, habilidad 12; Duelista: ataque 10 (4), `flurry` 10 (3 y 6), `fleche` 12 (6), habilidad 12;
Inquisidor: ataque 12 (3, 5 y 7), `judgment` 12 (7), `pyre` 14 (8), `confiscate` 12, habilidad 12; Sierpe: ataque 10 (4),
`tail` 12 (4, 6 y 8), `constrict` 12 (6), `molt` 14, habilidad 12; Sepulturero: ataque 10 (4), `requiem` 10 (3 y 6), `dig`
12, habilidad 12, `stun` 12; Plañidera: ataque 10 (3 y 6), `wail` 12 (4 y 7), `last` 13 (7), habilidad 12 y `spawn` 12.
Las páginas del 27-11-2026 usan el kit compartido `Tools/VfxLab/enemies/kit.js` (`page.js` y `page.css` para el visor);
los élites y jefes conservan sus claves `boss` y `elite`, y el Caballero Hueco su `blade` (`knight_blade.png`). Pruebas:
`WraithArtTests` y `HtmlEnemyArtTests` (una entrada por enemigo).

```powershell
python Tools/VfxLab/export_enemy_art.py                  # todas las páginas de Tools/VfxLab/enemies (necesita Node)
python Tools/VfxLab/export_enemy_art.py --enemy wraith   # una
python Tools/VfxLab/export_enemy_art.py --check          # las hojas del repositorio coinciden con las páginas
python Tools/VfxLab/export_enemy_art.py --styles         # puntos de partículas para EnemyAnimator.Styles
```
