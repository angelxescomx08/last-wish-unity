# Last Wish - Unity

**Último Deseo**, migrado desde el proyecto Python/Pygame a **Unity 6.3 LTS,
6000.3.6f1**. Todas las pantallas, reglas y efectos del original están portados a
C#; el estado y las diferencias conocidas están en `docs/port-status.md`.

## Abrir y jugar

1. Agrega esta carpeta (`C:/Users/USER/Desktop/web/unity/last-wish-unity`) en Unity Hub.
2. Ábrela con **6000.3.6f1** y espera la importación inicial.
3. Elige **Last Wish > Jugar** en el menú superior (abre `Assets/Scenes/Bootstrap.unity`
   y pulsa Play en la pestaña Game).

El juego se dibuja al ejecutarse: la pestaña **Scene** se ve vacía antes de Play.
La pantalla de carga aparece al pulsar Play o al abrir una build. El juego no
necesita Python.

## La partida

Igual que el original: menú (Jugar, Colección, Cómo se juega, Ajustes, Pruebas, Salir) → elegir personaje y
semilla → mapa por pisos con combate, élite, tesoro, tienda y sobres, suceso, Brujo,
gachapón, altar de purga y jefe → recompensas → siguiente piso. **El juego termina al vencer al jefe del piso 5**: una
pantalla cuenta la partida y deja elegir entre terminar ahí o seguir en el **modo infinito**, sin último piso y cada vez
más duro (`RunState.Ending.cs`, `RunWonScene`; pruebas: `EndingTests`). La vida, el oro, el
mazo y las reliquias pasan de sala en sala.

**La partida se guarda sola** cada vez que vuelves al mapa y cada vez que ganas un combate, antes de su recompensa (`run.json`, junto a las preferencias; lo dice
«Partida guardada» abajo a la izquierda). **Pausa · Esc > Guardar y salir** vuelve al menú, y **Continuar** la abre otro día tal como estaba: en el mapa, en la
recompensa del combate ganado o, si saliste dentro de una sala, en el mapa antes de esa sala. Al morir, abandonar o terminar el
juego se borra. Empezar una partida nueva con otra guardada pregunta antes, y las que arrancan desde **Pruebas > Mazo inicial** no se guardan. Código:
`Domain/RunSave.cs`, `Presentation/Data/RunStore.cs`, `SceneManager`; pruebas: `SavedRunTests`.

Cada piso es un lugar distinto, el mismo desde su primera sala hasta su jefe (también en la tienda, los sucesos y las recompensas), y se dibuja solo con la semilla de la partida, así que no se repiten: la cripta, la cisterna, la ciudadela helada y la forja en los cuatro
primeros, y desde el quinto otros veinticuatro (biblioteca, pantano, barco volador, puerto, colmena, mina, teatro, laboratorio, prisión, entrañas de una bestia…). A cada piso se le sortean
aparte la forma, lo que le ha pasado, el clima, la pieza grande que hay en sus combates, el color y la luz: más de 321 millones de combinaciones. Código: `Assets/Scripts/Presentation/Places`; pruebas: `PlacesTests`.

En el combate, el enemigo que recibe más daño (Vulnerable, Marcado, Tierra…) lleva una etiqueta sobre la vida («+50 %»), y al señalar una carta se ve cuánta vida le quitaría a cada uno. Código:
`Scenes/CombatScene.Openings.cs` y `Domain/WeakPoints.cs`; pruebas: `OpeningsTests`. En **Ajustes** se puede activar la explicación de dónde sale cada número.

El juego se explica solo: la primera vez que sale algo (el primer combate, cada sala del mapa, la Página en Blanco, los elementos) se abre una página ilustrada, una sola vez, y en el combate salen
notas cortas con las palabras de las cartas. La guía entera está en el menú y en la pausa (**Cómo se juega**, con una lista para el combate y otra para las salas; desde una sala se abre por la suya); se apaga
en Ajustes. Código: `Ui/Guide.cs`, `Scenes/CombatScene.Notes.cs`; pruebas: `GuideTests`.

Mejorar una carta sube también sus números de dentro: el elemento que pone (2 → 3 de Fuego), lo que añade su Combo o su Furia y el número de su regla. El Brujo dice cada cambio antes de cobrar, y una carta ya mejorada la puede dorar y después hacer de diamante
(`Domain/RunState.Brew.cs`): para eso sirve el oro de los últimos pisos.
Código: `Domain/CardUpgrades.cs` y `Data/upgrades.json` (los textos); pruebas: `UpgradeTests`.
**El robo y el maná se trabajan** (28-12-2026): una carta que roba da 1 y mejorada 2; una que da maná, 1 y mejorada 2, y las que dan más cobran vida, una Herida o una deuda. Las Épicas y Legendarias que cuestan maná pueden robar 2 y 3. Mejorar sube los números **o** baja el coste, nunca las dos cosas (salvo unas pocas en las que el número es lo de menos). El maná que ganas siempre se suma, también por encima del máximo. Pruebas: `UpgradeTests`, `ComboContentTests.ManaIsWonWithTheManaFull`.

Para probar cosas: **Colección** enseña todas las cartas y reliquias con filtros (héroe, tipo, rareza, mecánica) y búsqueda al escribir. En **Pruebas** se
cambian los stats, las probabilidades y los enemigos, con un botón para restablecerlo todo; y desde ahí **Mazo inicial** elige las cartas y las
reliquias con las que empieza cada héroe y arranca una partida con ellas. Código: `CatalogView`, `CollectionScene`, `StartDeckScene`, `DevSettingsScene`; pruebas: `TryingThingsOutTests`.

## Controles (los del original)

| Acción | Control |
|---|---|
| Jugar una carta | Arrastrarla fuera de la mano (o clic para sujetarla y clic de nuevo); sobre un enemigo si apunta a uno |
| Mapa en combate | botón «Piso N» o M; se cierra con M, Esc o clic derecho |
| Teclado | 1–9 toma una carta, ←/→/Tab cambia de objetivo, Enter/Espacio la juega |
| Cancelar | Clic derecho o Esc |
| Terminar turno | Botón o E |
| Ver todo de un enemigo / del héroe | Clic derecho, mantener pulsado o I |
| Elementos y reacciones (Mago) | Botón R o tecla R |
| Historial del combate | Tira de la izquierda: rueda, arrastrar o tocar |
| Hoja del héroe | Botón del casco o C |
| Pausa | Botón o Esc |
| Música, efectos, FPS, pantalla completa, ritmo del combate | Ajustes, en el menú o en la pausa sin salir de la partida (`Ui/SettingsPanel.cs`) |

## En el celular (Android)

**Last Wish > Crear APK para Android** genera `Builds/Android/UltimoDeseo.apk` (ignorada por Git): pásala al celular, ábrela y acepta instalar apps de ese origen.
Hace falta el módulo de Android de Unity. La primera vez tarda, porque prepara todas las imágenes; al acabar el proyecto vuelve a Windows y `Logs/android-build.txt` dice cómo fue.
Android 7.1 o posterior, de 64 bits. Se juega con el celular acostado:

| Acción | Con el dedo |
|---|---|
| Mirar una carta | Tocarla, o deslizar el dedo por la mano: crece, se explica y se ve lo que haría a cada enemigo |
| Jugarla | Arrastrarla hasta el enemigo o hacia arriba; o, ya mirada, tocar al enemigo o tocarla otra vez |
| Ver qué es algo | Tocarlo una vez: se marca y se explica. Tocar la explicación solo la cierra |
| Elegirlo | Tocarlo otra vez. Dos toques seguidos lo hacen al momento (una reliquia, una carta de un sobre, comprar, entrar en una sala, una decisión) |
| Ver todo de un enemigo o del héroe | Dejar el dedo encima |
| Listas | Deslizar |
| Acercar la pantalla | Pellizcar con dos dedos; vuelve sola al cambiar de pantalla |
| Pausa / volver | Botón del engranaje o el Atrás del celular |

En el editor se prueba con **Window > General > Device Simulator**, que cuenta como un celular.

## Estructura

```text
Assets/Scripts/Domain/        Reglas C# puras (sin UnityEngine): combate, cartas, reliquias, enemigos (originales y de los pisos 1 y 2), run
Assets/Scripts/Presentation/  Escenas, UI y efectos del original sobre un lienzo virtual 1280×720 (C# puro)
Assets/Scripts/Runtime/       Unity: GameBootstrap (bucle de main.py), backend de dibujo, entrada, audio, archivos
Assets/Editor/                Importador de pixel art, configuración y build
Assets/Resources/Game/        PNG, metadatos, fuentes y audio originales
Assets/Scenes/Bootstrap.unity Escena de entrada
Assets/Tests/EditMode/        Reglas y paridad con el motor Python
Assets/Tests/PlayMode/        El juego completo con entrada simulada y capturas
Tools/                        Exportadores desde el repositorio Python y validación sin editor
supabase/                     Telemetría de poder: Supabase local (Docker), esquema SQL y pruebas
```

El backend de Unity mete todo el frame en una sola malla dinámica (submallas solo
al cambiar de textura o de mezcla) ejecutada por un command buffer; las caras de
carta se componen una vez en texturas fuera de pantalla y se reutilizan, y el
lienzo se presenta escalado a la ventana con bandas negras como el `Viewport`
original. En estado estable no se reserva memoria por frame.

## Pruebas y build

En Unity: **Window > General > Test Runner**, pestañas EditMode y PlayMode. Las
pruebas PlayMode guardan capturas del lienzo en `TestResults/`.
**Last Wish > Build Windows** genera `Builds/Windows/LastWish.exe` (ignorado por Git). La APK de Android, en «En el celular».

```powershell
$editor = 'C:/Program Files/Unity/Hub/Editor/6000.3.6f1/Editor/Unity.exe'
$project = (Get-Location).Path
& $editor -batchmode -nographics -projectPath $project -executeMethod LastWish.Editor.ProjectSetup.Configure -quit -logFile Logs/import.log
& $editor -batchmode -nographics -projectPath $project -runTests -testPlatform EditMode -testResults TestResults/editmode.xml -logFile Logs/editmode.log
& $editor -batchmode -projectPath $project -runTests -testPlatform PlayMode -testResults TestResults/playmode.xml -logFile Logs/playmode.log
```

Los comandos de tests no llevan `-quit`: el Test Runner cierra el editor. Revisa
los XML y los logs, no solo el código de salida. `Tools/Validate.ps1` compila todo
contra las DLL de Unity y ejecuta los casos del dominio con .NET; no sustituye al
Test Runner.

Herramientas opcionales de migración (se ejecutan con el Python del repositorio original):

```powershell
python Tools/ExportPythonCatalog.py --source-dir RUTA_PYTHON --output docs/migration/python-catalog.json
python Tools/ExportNumericCards.py --source-dir RUTA_PYTHON --output-dir .
python Tools/ExportEnemyPatterns.py --source-dir RUTA_PYTHON --output-dir .
python Tools/ImportPythonAssets.py --source-dir RUTA_PYTHON
python Tools/ExportPresentationData.py --source-dir RUTA_PYTHON
python Tools/ExportCardFx.py --source-dir RUTA_PYTHON
python Tools/ExportPixelFonts.py --source-dir RUTA_PYTHON
```

La letra de las cartas (Jersey 15 y Jersey 10, licencia OFL) se genera aparte con `Tools/ExportCardFonts.py`.

Efectos de sonido (cuarta vuelta, 12-12-2026; método en `docs/pixellab-workflow.md` §8): **todos** salen de tomas de
PixelLab, también el gachapón, la interfaz, las cartas y la mejora del Brujo. Los premios se montan con notas de un kit
de instrumentos de PixelLab (`kit_*`: glockenspiel, marimba, arpa, campana, coro, metales, golpe grave, brillo) afinadas a
la tonalidad de la música. `Tools/GenerateGachaAudio.py`, `GenerateUiAudio.py` y `GenerateFeedbackAudio.py` quedan como
método anterior: ejecutarlos sobrescribiría los efectos actuales.

```powershell
python Tools/PixelLab/pixellab_sfx.py fetch all         # vuelve a bajar las tomas de PixelLab (no se suben al repositorio)
python Tools/PixelLab/pixellab_sfx.py build all         # escribe todos los efectos
python Tools/PixelLab/pixellab_sfx.py build all --check # comprueba que coinciden con la configuración
python Tools/PixelLab/pixellab_sfx.py preview           # Tools/PixelLab/sfx/preview.html: escenas y efectos, antes y ahora
```

Los sonidos propios de cada enemigo (sus golpes y su muerte) están en `Tools/PixelLab/sfx/enemies.json` y se escriben en
`Assets/Resources/Game/Audio/Enemies/`; `build enemies` o `build Enemies/bat_*` los rehacen.

El arte original se conserva sin redibujar. Consulta `THIRD_PARTY_NOTICES.md`.

## Telemetría de poder

Cada partida registra qué hacen las cartas, las reliquias y los encuentros (jugadas, daño y
bloqueo por maná, vida perdida frente a la media del piso, elecciones, jefes que matan) y la
guarda en Supabase para consultarla con SQL. Durante el combate solo se suman enteros; el JSON
se escribe en disco en segundo plano y se sube sin bloquear el juego, incluso sin conexión.

```powershell
powershell -ExecutionPolicy Bypass -File Tools/Telemetry/LocalSupabase.ps1 start   # Docker Desktop + Node.js
```

Studio local: <http://127.0.0.1:54323>. Consultas, métricas y paso a producción: `docs/telemetry.md`.

## Estilo visual

Todo el arte nuevo sigue **`docs/art-style.md`** (decisión del 27-10-2026, sustituye a las pautas anteriores): pixel art
pequeño y nítido con la luz en una capa aparte, noche fría con magia cian/violeta y acentos cálidos, estrellas de 4
puntas, motas y bucles de anticipación → impacto → disipación. Incluye el prompt original, la paleta, la técnica de
dibujo y cómo se hacen las partículas.

![Estilo de referencia](docs/screenshots/estilo-referencia-ilustraciones.png)

## Ilustraciones de las cartas

Cada carta tiene su propia ilustración en la ventana del marco (`Cards/Art/<id>.png`, 44×32 píxeles a ×4),
en lugar del icono genérico de su tipo. Se componen con tiles CC0 de Dungeon Crawl Stone Soup (los mismos de
los iconos genéricos) y efectos de píxel; Espora y Moho conservan su arte original:

```powershell
python Tools/GenerateCardArt.py            # escribe las 176 ilustraciones y la lista "art" de Cards/layout.json
python Tools/GenerateCardArt.py --check    # comprueba que coinciden con el repositorio
python Tools/GenerateCardArt.py --only a_tajo --preview TestResults/card-art   # hoja de contacto para revisar
```

Lee los tiles del repositorio Python (`--source-dir`, por defecto `../../python/last-wish`).

### Ilustraciones animadas (cartas básicas de los tres héroes y todas las de la Pícara y la Guerrera)

Puñalada, Esquiva y Finta (Pícara), Proyectil Arcano, Égida y Chispa Ígnea (Mago) y Espadazo, Bloqueo y Guardia Férrea
(Guerrera) tienen ilustración animada en el juego (88×64, 24 fotogramas a 12 fps; las de la Pícara son las del VFX Lab,
`Tools/VfxLab/rogue_art.py`; las del Mago, `Tools/VfxLab/mage_art.py`, son el hechizo en sí, y las de la Guerrera,
`Tools/VfxLab/warrior_art.py`, su espada y su escudo, sin personaje) en la ventana de arte de la carta normal, con un
halo de luz aditivo y destellos y motas en vivo. Se ven en la mano (también inclinadas y al sostenerlas), el mazo,
recompensas y tienda; donde la carta es una imagen fija (vuelo al robar, apertura de sobres) se ve su fotograma fijo.
El marco, el texto y los números no cambian.

Todo el botín de la Pícara también la tiene (3-11-2026: sus 66 cartas están animadas; sin personaje: sus dagas, sus
cartas, sus venenos, su humo, su capa, sus botas y sus dados). `Tools/VfxLab/rogue_pool_art.py`: Pinchazo, Tajo Veloz, Lanzar la Daga, Lluvia de Dagas, Cuchillada Errante,
Marcar Objetivo, Abrir la Guardia, Corte y Guardia, Afilar y Carterista. `Tools/VfxLab/rogue_pool_art_2.py`: Chatarra,
Deshacerse, Finta Doble, Quiebro, Tirar y Cortar, Hoja Envenenada, Veneno, Muro de Humo, Contraataque y Golpe de
Gracia. `Tools/VfxLab/rogue_pool_art_3.py`: Corte Rápido, Tajo, Puñalada Trapera, Golpe Desesperado, Instinto, Juego de
Manos, Manto Raído, Reflejos, Escudo Reactivo y Guardia Evasiva. `Tools/VfxLab/rogue_pool_art_4.py`: Agilidad, Señuelo,
Sombra Esquiva, Capa de Sombras, Corte Afortunado, Hoja Única, Ráfaga de Cortes, Tirar los Dados, Torbellino y Dagas
Ocultas (las tres poco comunes que quedaban y siete raras). `Tools/VfxLab/rogue_pool_art_5.py`: Paso Atrás, Rodar,
Rebuscar, Vaciar Bolsillos, Abanico de Cuchillas, Astucia, Danza de Sombras, Estilo Propio, Estocada Oportuna, Fortuna
Audaz, Maestra de Dagas y Preparación. `Tools/VfxLab/rogue_pool_art_6.py`: Rapiña, Sombra Gemela, Asesina, Cadena
Perfecta, Lluvia de Golpes, Mazo Impecable, Mil Cortes, Nada que Perder, Ritmo Letal, Tormenta de Acero y Tormenta de
Veneno. Con eso la Pícara tiene sus 66 cartas animadas (72 de 178 en todo el juego).

Todo el botín de la Guerrera también (8-11-2026: sus 50 cartas están animadas; sin personaje: su espada, su escudo,
su hacha, su cuerno, su guantelete, su yelmo vacío en un poste, su coraza en un soporte, su martillo, y su vida como
un corazón de cristal). Su vocabulario se repite en todas: perder vida = una gota de su sangre que cae desde arriba;
Furia = esa sangre en el arma (runas y aura carmesí); Aguante = el escudo que ya tiene (contorno azul tenue) y un pulso
dorado desde su gema; Fuerza = cheurones carmesí que suben; curarse = cruces verdes y el corazón que se llena; escudo
= el rombo azul del juego. `Tools/VfxLab/warrior_pool_art.py`: las 9 comunes (Corte Sangriento, Embate Firme, Escudo de
Sangre, Golpe Doble, Herida Abierta, Muro de Acero, Postura Firme, Tajo Brutal, Vendaje). `warrior_pool_art_2.py`: las 10
poco comunes (Fortaleza Interior, Grito de Batalla, Grito de Guerra, Hachazo Temerario, Puño de Hierro, Respiro, Rugido,
Sangre Hirviente, Sangría, Sed de Batalla). `warrior_pool_art_3.py`: las 14 raras (Conjuro de Combate, Coraza Viva,
Golpe Pesado, Golpe Total, Golpe de Escudo, Martillo Sísmico, Pacto de Hierro, Regeneración, Represalia, Sacrificio,
Segunda Piel, Torbellino de Acero, Torre, Transfusión). `warrior_pool_art_4.py`: las 6 épicas y 8 legendarias (Baluarte,
Furia Desatada, Gran Golpe, Gran Muralla, Ira Carmesí, Piel de Acero, Bastión, Berserker, Doblar Escudo, Ejecución,
Escudo Impenetrable, Golpe Vampírico, Muralla Infranqueable, Voluntad de Hierro). En total, 119 de 178 cartas animadas.

Después, el botín del Mago y el resto (27-11-2026): ya están animadas las 178 cartas del juego. El Mago no aparece en sus
cartas; cada dibujo es el hechizo. Una carga de elemento es su glifo sobre el sigilo enemigo (llama, gota, piedra, remolino,
en las tintas del juego), una reacción junta dos glifos y estalla en rosa, y Vacío vacía su fila de cristales de maná y
despierta un anillo violeta. `Tools/VfxLab/mage_pool_art.py`: las 12 comunes y el vocabulario compartido;
`mage_pool_art_2.py`: las 9 poco comunes; `mage_pool_art_3.py`: las 11 raras; `mage_pool_art_4.py`: las 10 épicas y
legendarias. `Tools/VfxLab/neutral_art.py`: las 13 neutrales (Parada, Puñetazo, Visión, Absorción, Escudo Sólido, Golpe
Férreo, Guardia Sólida, Impulso, Patada, Retribución, Fortaleza, Golpe Mortal, Poder Oculto). `Tools/VfxLab/status_art.py`:
los estados y la ficha (Daga Oculta, Espora, Herida, Moho).

```powershell
python Tools/VfxLab/export_game_card_art.py           # escribe Cards/Anim (hojas, halos y anim.json)
python Tools/VfxLab/export_game_card_art.py --check   # comprueba que coinciden con el generador
python Tools/VfxLab/card_art_status.py                # rehace docs/card-art.md (qué cartas ya están animadas)
```

La lista de todas las cartas con su estado (animada o no) está en `docs/card-art.md`, generada a partir de
`Data/cards.json` y `Cards/Anim/anim.json`.

Código: `Presentation/Cards/CardArtAnimation.cs`. Pruebas: `CardArtAnimationTests` (EditMode), `RogueCardArtTests`,
`RogueLootCardArtTests`, `MageCardArtTests` y `WarriorCardArtTests` (PlayMode, capturas `TestResults/rogue-*.png`,
`TestResults/rogue-loot-*.png`, `TestResults/mage-*.png` y `TestResults/warrior-*.png`). Una carta nueva con animación solo necesita su entrada en el exportador.

### La Pícara en combate (sprite en el estilo de sus cartas)

La hoja de la Pícara (`Heroes/rogue_96|192`, halo `rogue_halo_96`, `rogue.json`) está redibujada en el estilo de
`docs/art-style.md`: la pícara encapuchada de Esquiva como **una sola silueta** escaneada fila a fila (nunca por
piezas), a 12 fps. Reposo de 2 s; ataque = Puñalada, guardia = Esquiva, habilidad = Finta; daño y muerte (de
rodillas, la daga clavada en el suelo). En combate, el reposo del héroe gira con su propio ciclo.

```powershell
python Tools/VfxLab/export_hero_art.py --preview TestResults/rogue-hero-preview   # escribe la hoja + GIFs
python Tools/VfxLab/export_hero_art.py --check                                   # coincide con el generador y es una sola masa
```

Pruebas: `RogueHeroArtTests` (EditMode: tiempos, eventos, halo; PlayMode: capturas `TestResults/rogue-hero-*.png`).

> **Pendiente de rehacer (30-10-2026):** la hoja de la Pícara lleva el brazo y la daga dibujados encima del cuerpo,
> que cuenta como técnica por piezas y el usuario la prohibió; se rehará con el método del Mago (`docs/art-style.md` §3.1).

### El Mago en combate (dibujado con código en HTML)

`Tools/VfxLab/mage_hero.html` es a la vez la página para verlo (ábrela en el navegador: reposo, ataque, guardia, daño,
habilidad y muerte, con halo y cada fotograma a tamaño de combate) y la fuente de su hoja (`Heroes/mage_96|192`, halo
`mage_halo_96`, `mage.json`). Cada fotograma dibuja con código la figura entera —sombrero, cara en sombra con ojos
cian, pelo plateado, túnica azul con ribetes dorados, capa, la manga que cuelga de la esclavina, la mano y el bastón con
su cristal— como **una sola silueta** con un único contorno, con su pose escrita en una tabla; no hay piezas ni nada que
gire al reproducir. Ataque = Proyectil Arcano (el rayo sale del cristal), guardia = Égida (cúpula hexagonal), habilidad
= círculo rúnico; muerte de rodillas apoyado en el bastón. Es el método obligatorio para todos los personajes y enemigos
(`docs/art-style.md` §3.1).

```powershell
python Tools/VfxLab/export_hero_art.py --hero mage --preview TestResults/mage-hero-preview   # necesita Node
python Tools/VfxLab/export_hero_art.py --check
```

Pruebas: `MageHeroArtTests` (EditMode y PlayMode, capturas `TestResults/mage-hero-*.png`).

### La Guerrera en combate (dibujada con código en HTML)

`Tools/VfxLab/warrior_hero.html` (31-10-2026) es la página para verla y la fuente de su hoja (`Heroes/warrior_96|192`,
halo `warrior_halo_96`, `warrior.json`), con el mismo método que el Mago. Cada fotograma dibuja la figura entera como
**una sola silueta**: yelmo cerrado con visera en T (los ojos cian brillan dentro: la cara queda cubierta como la del
Mago y la Pícara), penacho carmesí, trenza platino, hombreras y peto de acero con ribetes dorados, tabardo carmesí,
escarcelas, grebas, escudo heater carmesí en el brazo lejano y espada larga con runas; sin capa. Ataque = Espadazo
(corte ascendente con media luna cian), guardia = Bloqueo / Guardia Férrea (alza el escudo y crece de él un escudo de
placas de luz), habilidad = Furia (aura carmesí); muerte de rodillas sobre la espada clavada. Sustituye a la hoja
anterior (72 columnas, sin halo).

```powershell
python Tools/VfxLab/export_hero_art.py --hero warrior --preview TestResults/warrior-hero-preview   # necesita Node
python Tools/VfxLab/export_hero_art.py --check
```

Pruebas: `WarriorHeroArtTests` (EditMode y PlayMode, capturas `TestResults/warrior-hero-*.png`).

### Héroes hechos con PixelLab (30-11-2026, en uso)

La Guerrera, La Pícara y El Mago tienen un diseño nuevo hecho con PixelLab (cara visible, brazos pegados al cuerpo,
mismo tamaño que los originales) y es el que carga el juego: `Heroes/<id>_new_96|192`, halo `<id>_new_halo_96`, con
`<id>.json` apuntando a ellos. Las hojas originales de arriba siguen en el repositorio sin cambios (`git checkout` del
`.json` las vuelve a poner). Método, prompts y lecciones: `docs/pixellab-workflow.md`; cada héroe tiene su
configuración en `Tools/PixelLab/heroes/<id>.json` (objeto de PixelLab, tomas, frames de cada fila).

```powershell
python Tools/PixelLab/pixellab_hero.py fetch warrior          # descarga las tomas de PixelLab que falten
python Tools/PixelLab/pixellab_hero.py build warrior          # monta e instala la hoja, el halo y warrior.json
python Tools/PixelLab/pixellab_hero.py build warrior --check  # lo instalado coincide con la configuración
```

`Tools/PixelLab/preview.html?hero=warrior|rogue|mage` muestra cada animación original y la nueva lado a lado.
Los tests del arte de los héroes (`*HeroArtTests`) siguen describiendo las hojas originales.

### Enemigos hechos con PixelLab (30-11-2026, en uso)

Los 66 enemigos de los pisos 1 a 3 tienen hojas nuevas hechas con PixelLab (los 15 del piso 4 nacieron allí): el mismo diseño de cada uno, redibujado (frame 0 del reposo
original pasado por `edit-images-v2`, misma pose, tamaño y colores) y todas sus filas animadas otra vez con las mismas
filas, frames, tiempos y eventos. El juego carga `Enemies/<id>_new_sheet` y `<id>_new_halo` porque `<id>_sheet.json`
apunta a ellos; las hojas y páginas HTML originales siguen en el repositorio (`git checkout` del `.json` las vuelve a
poner). Método: `docs/pixellab-workflow.md` §5; cada enemigo tiene su configuración en `Tools/PixelLab/enemies/<id>.json`.

```powershell
python Tools/PixelLab/pixellab_enemy.py fetch all          # descarga las tomas de PixelLab que falten
python Tools/PixelLab/pixellab_enemy.py build all          # monta e instala las hojas, los halos y los json
python Tools/PixelLab/pixellab_enemy.py build all --check  # lo instalado coincide con las configuraciones
```

Pruebas: `HtmlEnemyArtTests` y `WraithArtTests` (EditMode).

### Personajes de las salas hechos con PixelLab (30-11-2026, en uso)

El Mercader de la tienda, La Alquimista y El Brujo tienen hojas nuevas hechas con PixelLab con el mismo método: su
diseño redibujado (sin el borde cian) y sus seis filas animadas de nuevo, con los mismos frames, tiempos, anclas y
evento de la habilidad. El juego carga `Shop/merchant_new_96`, `Alchemist/alchemist_new_96` y `Warlock/warlock_new_96`
(con sus halos); las páginas HTML y hojas originales siguen en el repositorio. Método: `docs/pixellab-workflow.md` §6;
configuración en `Tools/PixelLab/npcs/<id>.json`.

```powershell
python Tools/PixelLab/pixellab_npc.py build all          # monta e instala las hojas, los halos y los json
python Tools/PixelLab/pixellab_npc.py build all --check  # lo instalado coincide con las configuraciones
```

### Música hecha con PixelLab (30-11-2026, en uso)

Dos pistas en bucle: una para el menú principal (`menu`) y otra para toda la partida (`game`), en
`Assets/Resources/Game/Audio/Music/`. Al empezar una partida o volver al menú se cruzan durante 3 s. Si falta una
pista suena el tema original (`last_wish_theme.wav`, que se conserva). Método: `docs/pixellab-workflow.md` §7; estilos,
tomas y las pistas alternativas por etapa en `Tools/PixelLab/music/tracks.json`.

```powershell
python Tools/PixelLab/pixellab_music.py fetch all     # baja las tomas de PixelLab (no se suben al repositorio)
python Tools/PixelLab/pixellab_music.py preview       # Tools/PixelLab/music/preview.html, para escucharlas
python Tools/PixelLab/pixellab_music.py build all     # corta los bucles de menu y game, iguala el volumen, escribe los .ogg
```

### Enemigos dibujados con código en HTML

Los enemigos se rehacen con el mismo método que los héroes, una página por enemigo en `Tools/VfxLab/enemies/`. El primero
es **el Espectro** (12-11-2026, `wraith.html`): una sola silueta por fotograma con capucha, vacío con ojos de ectoplasma,
capa que se deshace en jirones, llama del alma y mangas de campana con garras de hueso; las mangas y los dedos tienen su
propia forma en cada fotograma (barrido, tela que llega tarde), nada de piezas que giran. Reposo, Zarpazo Espectral,
daño, Lamento y muerte que se disuelve, con halo. **La Babosa Ácida** (`slime.html`): gel oscuro con núcleo de ácido y un
yelmo oxidado hundido en la coronilla; Golpe Viscoso, Escupitajo Ácido, Corroer, daño y muerte que se derrite. **El Gusano
de Tumba** (`worm.html`, con su mortaja y su boca de lamprea), **el Ojo Vigilante** (`eye.html`, una celada con un ojo
magenta y tentáculos) y **el Cráneo Ígneo** (`skull.html`, yelmo con cuernos y melena de fuego). Desde el 27-11-2026 las
páginas nuevas comparten `Tools/VfxLab/enemies/kit.js` (rasterizado, contorno, luz de borde, lomos curvos con anchos,
efectos y la API de fotogramas que lee el exportador), `page.js` y `page.css` (el visor); cada página sigue dibujando su
figura entera en cada fotograma. Con el kit: **el Murciélago Vampiro** (`bat.html`, alas con brazo, muñeca y tres dedos por
fotograma), **la Seta Explosiva** (`bomb.html`, sombrero con verrugas y mecha encendida; su explosión acaba vacía), **el
Gólem de Musgo** (`golem.html`), **el Acólito de Ceniza** (`acolyte.html`, máscara de porcelana e incensario con cadena),
**el Diablillo** (`imp.html`) y **el Mímico** (`mimic.html`); también los élites y jefes originales: **el Verdugo**
(`executioner.html`), **la Bruja del Pantano** (`hag.html`), **la Gárgola** (`gargoyle.html`), **el Minotauro**
(`minotaur.html`), **el Escorpión Rey** (`scorpion.html`), **la Reina Micélida** (`mycelid.html`), **la Tejedora**
(`weaver.html`) y **el Caballero Hueco** (`knight.html`; sus espadas flotantes `knight_blade.png` las sigue moviendo el
juego). De la ampliación del piso 1: **la Rata de Cripta**, **la Larva**, **la Víbora** y **el Cieno Menor** (los
esbirros salen del suelo con su clip `spawn`), **el Cieno Mayor** (se divide en dos y acaba vacío), **el Escarabajo
Acorazado**, **el Erizo de Hueso**, **la Madre Larva**, **el Cuervo Carroñero** y **el Sapo Glotón**, y sus élites y jefes:
**el Rey Rata**, **el Coloso de la Forja**, **el Duelista Espectral**, **el Gran Inquisidor**, **la Sierpe Mudapiel**, **el
Sepulturero** y **la Plañidera** (sale de la tumba cuando la desentierra su hermano). Del piso 2 (27-11-2026): **el
Centinela Rúnico**, **el Fanático del Abismo**, **la Sombra Rencorosa**, **la Sanguijuela Gigante**, **el Trol de Cloaca**,
**el Ilusionista** y **la Ilusión**, **el Esqueleto Alzado** y **la Esquirla de Espejo** (los esbirros con su `spawn`), y sus
élites y jefes: **el Paladín Caído**, **la Condesa Carmesí**, **el Sumo Sacerdote del Abismo**, **el Nigromante**, **la Hidra
de la Cisterna** y **la Reina de los Espejos**. Del piso 3 (28-11-2026): **el Abanderado Helado**, **el Bárbaro de la
Ventisca**, **el Arcanista del Vacío**, **el Cazador Glacial**, **el Ánima Helada**, **el Ensamblador**, **el Autómata de
Cuerda**, **el Escudero** y **la Filacteria** (los esbirros con su `spawn`), y sus élites y jefes: **el Comandante de la
Ciudadela**, **el Wendigo**, **el Cronomante**, **el Rey Liche**, **el Relojero** y **la Dragona de Escarcha**. Ya no queda
ningún enemigo con hoja antigua; una página que solo tiene la pose de prueba lleva `<meta name="draft">` y el exportador no
la escribe. Los
generadores antiguos (`Tools/GenerateEnemyArt*.py`) se saltan a los enemigos que ya tienen página terminada, para no pisar
sus hojas.

```powershell
python Tools/VfxLab/export_enemy_art.py --enemy wraith --preview TestResults/enemy-preview   # necesita Node
python Tools/VfxLab/export_enemy_art.py --check
```

Pruebas: `WraithArtTests` y `HtmlEnemyArtTests` (EditMode).

## VFX Lab (prueba de efectos y cartas de la Pícara)

Escena aislada en `Assets/VfxLab` para validar partículas brillantes en pixel art (inspiración Core Keeper/Noita)
sin tocar el juego: un proyectil arcano cian por capas (núcleo, halo, chispas, estelas, impacto) y las tres cartas
básicas de la Pícara con ilustraciones animadas nuevas y partículas. Funciona sobre el Built-in Render Pipeline del
proyecto: capa de píxeles 640×360 HDR, bloom propio separado del núcleo nítido, luz 2D simulada y *pooling*.

- **Last Wish > VFX Lab > Jugar VFX Lab** — 1-3 o clic juegan cartas, Espacio lanza, S prueba de estrés, B bloom, T cámara lenta.
- **Last Wish > VFX Lab > Construir y capturar fotogramas** — capturas en `TestResults/vfxlab/`.
- Arte: `python Tools/VfxLab/generate_vfxlab_art.py`. Detalle, parámetros y pendientes: `docs/vfx-lab.md`.

## Cartas y reliquias de combos

La partida del menú ofrece 7 cartas y 7 reliquias que no existen en el original. Cada pieza sirve sola, y combinadas
entre sí o con cartas y reliquias que ya había abren combos infinitos o exponenciales:

| Combo | Piezas nuevas | Con qué rompe |
|---|---|---|
| Sangría infinita | Herida que no Cierra, Sanguijuela | Voluntad de Hierro, Guantelete de Púas, Berserker |
| Desbordamiento | Fuente de Hierro | Corazón de Titán, Cáliz Carmesí, Rodela Gastada |
| Eco elemental | Piedra de Eco, Vaivén | Ojo del Huracán, Orbe de Tormenta, Archimago |
| Plaga | Toxina Madura, Contagio | Veneno de Escorpión, Colmillo de Víbora |
| Tormenta de dagas | Funda de Malabarista, Desenvainar | Maestra de Dagas, Ráfaga de Cortes, Cadena Perfecta |
| El Usurero | Soborno, Monedero de Cuero | Interés Compuesto |
| Toque de Midas | Baño de Oro, Crisol | Cartas de Diamante, Prisma |
| El Solitario | Corona del Solitario | un mazo de 8 cartas o menos |

Las reglas están en `Assets/Scripts/Domain/SynergyContent.cs` y `CombatState.Synergy.cs`; las caras, en
`Assets/Resources/Game/Data/synergy.json`. Las pruebas de paridad siguen con el contenido original (`EnemyRoster.Original`),
que no las ofrece. Detalle en `docs/port-status.md`. Arte:

```powershell
python Tools/VfxLab/export_game_card_art.py        # ilustraciones animadas (synergy_art.py incluido)
python Tools/VfxLab/synergy_relic_icons.py         # iconos de las reliquias en Relics/relics.png
python Tools/VfxLab/synergy_relic_icons.py --check
```

## Cartas y reliquias de efectos únicos

40 cartas (10 de la Guerrera, 10 del Mago, 10 de la Pícara y 10 neutrales) y 12 reliquias que hacen algo que ninguna otra
pieza hace. Solo las ofrece la partida del menú. Algunas:

- **Guerrera:** Provocar (el enemigo deja su plan y te ataca), Duelo a Muerte (solo ese enemigo y tú se pueden golpear),
  Estandarte Clavado (lo atacan a él), Sin Armadura (el escudo que ganarías es daño).
- **Mago:** Cometa Lejano (24 de daño dentro de 2 turnos), Cadena Arcana (dos enemigos comparten daño y elementos), Volver
  Atrás (tu vida de hace 2 turnos), Libro de Monstruos (aprendes el ataque de un enemigo como carta).
- **Pícara:** Mano Izquierda (cuenta las cartas a su izquierda), Carta Trampa (hace daño al descartarla), Hacerse la Muerta,
  Número Trece (cada 13 cartas, 40 a todos), Identidad Falsa (tu mano pasa a ser de otra clase).
- **Neutrales:** Semilla Dormida (florece en una Legendaria tras 5 combates), Dado del Destino, Tregua, Comodín, Carta de
  Despedida (deja una carta para tu próxima partida), Turno Robado.
- **Reliquias:** Mapa Rasgado (saltarse una sala por piso), Jaula Vacía (un enemigo vencido pelea a tu lado), Termómetro Loco,
  Guante sin Dedos, Vela al Revés, Ábaco Quemado, Balanza Rota (pagas con oro no morir), Pata de Mono, Máscara Partida (las
  cartas de otra clase) y otras.

Reglas en `Domain/UniqueContent.cs`, `CombatState.Unique.cs` y `RunState.Unique.cs`; caras, notas y descripciones en
`Resources/Game/Data/unique.json`. No se fusionan en la Alquimista: Comodín, Semilla Dormida, Carta de Despedida, Turno Robado,
Herencia Maldita, Bolsillo Dimensional, Identidad Falsa, Tregua y Hacerse la Muerta. Detalle en `docs/port-status.md`. Arte:

```powershell
python Tools/VfxLab/export_game_card_art.py                # las 40 ilustraciones animadas (unique_art.py .. unique_art_4.py)
python Tools/VfxLab/unique_relic_icons.py [--check]        # los iconos de las 12 reliquias y de las tres máscaras
python Tools/VfxLab/unique_status_icons.py [--check]       # los iconos de Duelo, Runa, Cometa, Encadenado, Deuda, Tregua y Estandarte
```

Pruebas: `UniqueContentTests` (una por pieza, combates al azar, guardados) y `UniqueFacesTests` (textos que caben, arte, previsión
de daño), EditMode.

## Cartas y reliquias de ultra combo, cadenas y victorias

38 cartas (9 por héroe y 11 neutrales), 8 cartas que solo se crean en combate y 15 reliquias para romper el juego de maneras
distintas. Solo las ofrece la partida del menú.

- **Ultra combo (cuestan 0 y piden una condición):** Al Borde del Abismo (20 % de vida o menos), Cataclismo Perfecto (los 4
  elementos en un turno), Último Acto (la pila de robo vacía) hacen 60 a todos; Décima Campanada (décima carta del turno), 99.
- **Cadenas (cada carta mete la siguiente en la pila de robo):** Primer Deseo → Segundo Deseo → Último Deseo (50 a todos cada
  turno); El Plan → La Infiltración → El Gran Golpe (todo cuesta 0); Hierro en Bruto → Hoja Templada → La Inquebrantable (30 de
  daño por 1 de maná, y vuelve cada turno).
- **Ganar sin vencer a nadie:** Los Cinco Sellos (los 5 en la mano), Gran Conjunción (las 6 reacciones), Esperar al Alba (5 turnos).
- **Que crecen o se arriesgan:** Espiral Arcana, Supernova, Racha, Moneda al Aire, Hoja Sedienta (crece toda la partida), Huevo de
  Dragón, Déjà Vu, Moneda de Sangre, Dolor Compartido, Romper el Límite, Mano de Póker, Plaga Eterna.
- **Apoyo para llegar a las condiciones:** Atajo, Corazonada, Mano Llena, Puño Cerrado, Carrerilla, Reflejo Roto, Cortar la Baraja,
  Quemar las Naves, Rosa de los Vientos, Quinto Elemento, Embalse Arcano, Aferrarse a la Vida, Contrapeso.
- **Reliquias:** Llave Falsa (salta una condición por combate), Lámpara Olvidada (la cadena va a tu mano), Fénix de Papel, Ofrenda
  Previa, Embudo de Cristal, Tercera Mano, Rueda Perpetua, Corazón de Cristal, Arena Contada, Vendaje Negro, Cinturón de Cicatrices,
  Atlas Elemental, Quintaesencia, Moneda Trucada y Guantes de Crupier.

Reglas en `Domain/ComboContent.cs` y `CombatState.Combo.cs`; caras, notas y descripciones en `Resources/Game/Data/combo.json`;
avisos en `Scenes/CombatScene.Combo.cs`. Detalle y medidas del bot en `docs/port-status.md`. Arte:

```powershell
python Tools/VfxLab/export_game_card_art.py                # las 46 ilustraciones animadas (combo_art.py .. combo_art_4.py)
python Tools/VfxLab/combo_relic_icons.py [--check]         # los iconos de las 15 reliquias
python Tools/VfxLab/combo_status_icons.py [--check]        # los iconos de Alba, Conjunción, Aferrado, Dolor Compartido, Calor, moneda, puño y sello
```

Pruebas: `ComboContentTests` (una por pieza y combates al azar) y `ComboFacesTests` (textos que caben, arte, avisos, previsión) en EditMode;
`ComboCardTests` en PlayMode (se reparten y juegan todas en pantalla y se gana con los Sellos y con el Alba).

## Cartas y reliquias de estrategias

65 cartas (27 del Mago, 22 de la Guerrera, 4 de la Pícara y 12 neutrales) y 30 reliquias repartidas en doce estrategias: cada una
rompe el juego por un camino distinto y hay que juntar sus piezas y saber usarlas. Con ellas cada clase tenía 92 cartas y había 48
neutrales (hoy son más: ver «Cartas y reliquias para romper el juego»). Solo las ofrece la partida del menú.

- **El Grimorio (Mago):** la Página en Blanco empieza vacía y las Tintas escriben en ella para toda la partida; las de Eco la
  hacen repetirse. **Relojería:** Citas que ocurren turnos después; tres el mismo día ocurren tres veces. **Invierno:** congelar y
  romper el hielo. **Magia Salvaje:** cartas que cambian de efecto, de número o de enemigo. **Números Rojos:** gastar maná que no
  se tiene; quien acaba el turno debiendo más de 9 con Bancarrota, muere.
- **El Arsenal (Guerrera):** Armas que se equipan y cambian todos sus Ataques. **El Martirio:** llenarse el mazo de Heridas y darles
  uso. **La Carga:** guardar el golpe y soltarlo de una vez. **La Legión:** Soldados que pegan cada turno y paran golpes por ella.
- **La Falsificadora (Pícara):** copias falsas de sus propias cartas.
- **La Bestia (neutral):** cinco piezas; con tres distintas en juego despierta, con las cinco no hay quien la pare. **El
  Acaparador:** cuanto más grande el mazo, mejor.
- **Apoyo:** Nudo en el Pañuelo, Brújula Vieja y Revolver la Ceniza dejan elegir una carta (`PickViewer`: clic o su número).

Reglas en `Domain/StrategyContent.cs` y `CombatState.Strategy.cs`, `.Arms.cs` y `.Picks.cs`; textos en
`Resources/Game/Data/strategy.json`; avisos y elección de cartas en `Scenes/CombatScene.Strategy.cs`; las caras que cambian (la Página, el Hechizo Roto,
los números cambiados) en `Presentation/Data/StrategyFaces.cs`. Detalle y medidas del bot en `docs/port-status.md`. Arte:

```powershell
python Tools/VfxLab/export_game_card_art.py                # las 65 ilustraciones animadas (strategy_art.py .. strategy_art_5.py)
python Tools/VfxLab/strategy_relic_icons.py [--check]      # los iconos de las 30 reliquias
python Tools/VfxLab/strategy_status_icons.py [--check]     # los iconos de Citas, maná a deber, Carga, Soldados, La Bestia…
```

Pruebas: `StrategyContentTests` y `StrategyArmsTests` (una por pieza y combates al azar) y `StrategyFacesTests` (textos que caben, arte, avisos)
en EditMode; `StrategyCardTests` en PlayMode (se reparten y juegan en pantalla, se elige una carta y despierta La Bestia).

## Cartas y reliquias para romper el juego

72 cartas (24 neutrales, 15 del Mago, 16 de la Guerrera y 17 de la Pícara) y 33 reliquias diseñadas con el usuario y aprobadas el 25-12-2026
(«son para romper el juego»). Ninguna roba cartas. Con ellas la Guerrera tiene 108 cartas, el Mago 107, la Pícara 109 y hay 72 neutrales. Solo las
ofrece la partida del menú.

- **El Multi:** un contador junto al maná que multiplica el daño de los Ataques. Empieza cada turno en ×1; primero se suma todo y después se
  multiplica. Solo vale para un golpe: el primer Ataque que juegues lo gasta entero, así que se guarda para el que más pega. Lo suben Diapasón, Crescendo, Palanca, Ecuación, Compás, Cheque en Blanco, Pira…; Al Cuadrado lo multiplica por sí mismo, Todo Cuenta
  lo lleva al escudo, las curas, el Veneno, los elementos, los Soldados, la Carga y el oro, y con Nota Sostenida los Ataques no lo gastan y al terminar el turno solo pierde la mitad.
- **Maná sin techo:** Sobrecarga, Reactor, Rayo de Maná, Condensar, Invocar Hechizo, Fundir el Escudo, Multi a Crédito.
- **Cartas que crecen y cartas que crean otras mejores:** Matrioska, Cachorro de Lobo → Lobo Negro → Fenrir, Chispa Estudiosa → Chispa Sabia,
  Herrería Ambulante, Ascensión, La Quimera (se come otra carta para siempre), Colada de Acero → La Devastadora, Dos en Una, Precio Inflado.
- **Suerte:** Dama de la Suerte (Críticos: el doble, con tu Suerte como probabilidad), Tentar a la Suerte, Ruleta del Verdugo, Amaño, Todo o Nada.
- **Oro como arma:** Cheque en Blanco, Moneda con Filo, Mercenario, Mercado Negro y Comprar la Victoria (paga 500 y gana el combate; el precio se
  duplica cada vez y contra un jefe cuesta el triple).
- **El Titán (Guerrera):** la vida máxima es la fuerza: Comer Bien, Banquete, Aplastar, Corazón Gigante, Latido del Titán.
- **El sacrificio:** Pira, Día de Muertos, Altar de Reliquias, Vitrina, Reliquia Prestada.
- **Apoyo a lo que ya había:** Capitanes y Generales para La Legión, Resorte y Rompemontañas para La Carga, Corona de Heridas, Todo el Arsenal, Bucle
  Temporal y Tres, Dos, Uno para las Citas, Bola de Nieve, Corazón de Glaciar y Cero Absoluto para el hielo, Tinta de Oro, Cóctel y Pulso Venenoso,
  Daga Madre, Certificado de Autenticidad.

Reglas en `Domain/BreakerContent.cs`, `CombatState.Multi.cs`, `CombatState.Breaker.cs` y `RunState.Breaker.cs`; textos en
`Resources/Game/Data/breaker.json`; el contador, los avisos y las elecciones en `Scenes/CombatScene.Breaker.cs`; las caras que cambian en
`Presentation/Data/BreakerFaces.cs`. Detalle y medidas en `docs/port-status.md`. Arte:

```powershell
python Tools/VfxLab/export_game_card_art.py --only breaker_art_3   # solo las de un módulo (breaker_art.py .. breaker_art_6.py: 77 ilustraciones)
python Tools/VfxLab/breaker_relic_icons.py [--check]               # los iconos de las 33 reliquias (después: python Tools/GildRelics.py)
python Tools/VfxLab/breaker_status_icons.py [--check]              # los iconos de Multi, Crítico, Capitán, General, Pira, regla, hielo y dado
```

Pruebas: `BreakerContentTests` (una por pieza, los ejemplos del diseño y combates al azar con todo mezclado) y `BreakerFacesTests` (textos que caben,
arte, avisos, el contador, las elecciones y la segunda recompensa del Gemelo Malvado) en EditMode.

## Transformaciones, reliquias que traen reliquias y daño infinito

114 cartas (33 neutrales y 27 de cada héroe) y 163 reliquias (27-12-2026). Con ellas hay **501 cartas** y **421 reliquias**. Solo las ofrece la partida del menú.

- **Transformaciones.** Ocho familias de reliquias: Gato, Ángel, Demonio, Libro, Ninja, Robot, Pirata y Comilón. Con tres de la misma familia la heroína se transforma y gana una regla para toda la partida (Rey de los
  Gatos: cada golpe suelta una Mosca que hace la mitad; Leviatán: la Fuerza se duplica cada turno; La Dobladora: Fuerza, Destreza y Carga ganadas, al doble…). Cada reliquia dice de qué familia es y cuántas llevas; quien
  empieza una familia ve más reliquias de ella.
- **Daño infinito con cualquiera.** Guerrera: Motor de Sangre + Sangre Llama a Sangre y una sanguijuela. Mago: Movimiento Perpetuo con cartas de elementos distintos. Pícara: Más Rápida que la Vista con cartas de coste 0.
  Cualquiera: un mazo diminuto con la Peonza Eterna (con la mano vacía, roba). Con Grano en el Tablero o Sucesión, además, el daño crece en cada vuelta.
- **Reliquias que traen reliquias:** Suscripción Mensual, Espada Colgante, Una Caja Dentro de Otra, Visión Doble, Compostera, Cabeza de Jefe, Robo del Siglo. Al llegar se enseñan en un aviso.
- **Mazos diminutos o enormes:** el Incinerador deja quemar cartas sin límite en el altar, la Compostera paga una reliquia cada 5 y el Estante Vacío sube la vida; en el otro extremo, cartas y reliquias que cuentan
  el tamaño del mazo. Con Tocar Fondo, la Fuerza, la Carga y el Multi nunca bajan.
- **Reliquias de nacimiento:** cada héroe empieza con una ligera (Petaca Abollada, Rueda de Cerillas, Monedero Ajeno). Todos tienen 3 de maná.
- **Quemar una carta** dura medio segundo: el fuego la recorre con un frente ondulado y suelta brasas (`Fx/CardBurn.cs`). Lo usan el altar, las tijeras y las cartas que se agotan.

Reglas en `Domain/LegendContent.cs`, `LegendRelics.cs`, `LegendRules.cs` (el pequeño idioma en que están escritas casi todas), `CombatState.Legend.cs` y `RunState.Legend.cs`; textos en `Resources/Game/Data/legend.json`;
avisos en `Ui/NewsOverlays.cs`. Detalle y medidas en `docs/port-status.md` y `docs/enemies.md`. Arte:

```powershell
python Tools/VfxLab/export_game_card_art.py --only legend_art      # y legend_art_2 (Guerrera), _3 (Mago), _4 (Pícara)
python Tools/VfxLab/legend_relic_icons.py [--check]                # los iconos de las 163 reliquias (después: python Tools/GildRelics.py)
python Tools/VfxLab/legend_status_icons.py [--check]
```

Pruebas: `LegendContentTests` (los combates y los infinitos), `LegendRunTests` (la partida, las familias, los avisos y el fuego) y `LegendFacesTests` (los textos).

## Caminos: sobres de estrategia, gachapón por temas y renovar

Para que se pueda buscar un combo concreto entre 501 cartas y 421 reliquias (27-12-2026):

- **Dos salas que venden.** La **Tienda del Viajero** tiene diez cartas sueltas (una Rara o mejor y dos de las estrategias que ya llevas, si las hay) y dice bajo la carta con cuál combina. La **Casa de Sobres**, de Don Sobre, tiene
  cinco sobres de estrategia y cinco de los de siempre. Cada héroe tiene 18 o 19 estrategias con sobre propio (38 en total); un sobre de estrategia siempre trae al menos una Rara o mejor.
- **Los sobres tiran hacia tu mazo sin asegurarte nada.** El de una estrategia cualquiera sale en 1 de cada 4 visitas; con tres cartas suyas, en la mitad; con el mazo armado en torno a ella, en unas 7 de cada 10. Pesan más las cartas
  raras, las mejoradas y las doradas (`RunState.DeckPull`, `PackWeight`).
- **Renovar todo:** cambia lo que hay a la venta por 20 de oro, luego 35, 50… En la siguiente visita vuelve a 20.
- **El gachapón** tiene una tirada general (60), la estelar (190) y tres de un tema (90): una estrategia o una de las ocho familias. Tres de cada cuatro tiradas temáticas traen algo del tema; al señalarla se ven sus reliquias.
  Cada tirada sube un 35 % las siguientes (era un 50 %).
- **Más oro:** se empieza con 300 (240) y cada enemigo paga 30 más un octavo de su vida (20). A cambio, los pisos crecen un poco más deprisa desde el quinto (`FloorCurve`; medidas en `docs/enemies.md`).

Reglas en `Domain/StrategyPaths.cs` (de qué camino es cada carta y reliquia, su nombre y su frase), `RunState.Shop.cs`; pantallas en `ShopScene`, `GachaScene` y `Data/Roads.cs` (los colores). Arte:

```powershell
python Tools/VfxLab/export_shop_packs.py [--check]    # los sobres: uno por estrategia, con el icono de su reliquia
python Tools/VfxLab/pack_seller.py [--check]          # Don Sobre
python Tools/VfxLab/map_icons.py [--check]            # el icono de la Casa de Sobres en el mapa
```

Pruebas: `RoadsTests` y `ShopLayoutTests`.

## La Alquimista: fusiones de cartas y reliquias

La partida del menú tiene en cada piso una sala nueva, **la Alquimista** (icono del matraz rosa en el mapa). Allí se fusionan
dos cartas del mazo en una o dos reliquias en una, pagando oro:

- **Cartas:** la carta fusionada hace todo lo que hacían las dos, en orden y como una sola jugada (un golpe con la Fuerza
  una vez). Cuesta lo que la más cara, tiene la mayor rareza y la mejor croma, y se mejora entera en el Brujo. Un poder fusionado
  con ataques o habilidades queda como poder y su parte de ataque o habilidad actúa **sobre un enemigo al azar** al jugarla y al
  empezar cada turno, después de robar.
- **Reliquias:** las dos siguen funcionando y suben un grado de croma sobre la mejor (Normal → Dorada ×2 → Diamante ×3, el
  tope). Las que no escalan (Panacea, Antídoto…) quedan igual y la tienda lo avisa; un Ankh gastado recupera usos.
- **Límites:** una fusión de cartas y una de reliquias por piso, y lo ya fusionado no se vuelve a fusionar. Dos reliquias
  legendarias nuevas los quitan: **Piedra Filosofal** (fusiones sin límite) y **Uróboros** (se puede fusionar lo fusionado,
  para siempre).
- **Precio:** cartas 75 + 25 por cada punto de rareza de todas sus partes; reliquias 100 por cada punto. Le afectan la Máscara
  del Ladrón y la Tarjeta de Socio, y la Hucha cuenta la sala como tienda.

Una jugada nunca resuelve más de 4096 capas (lanzamientos × repeticiones de Combo y Despojo × partes de turno), para que las
combinaciones extremas (Sombra Gemela, Corona del Solitario, fusiones de todo el mazo) quepan en un fotograma; lo que pasa de ahí se
resuelve de una vez, multiplicado, sin perder nada.
Reglas en `Domain/CardFusion.cs`, `RunState.Fusion.cs`, `CombatState.Fusion.cs` y `FusionContent.cs`; la sala en
`Presentation/Scenes/FusionScene.cs`. En Pruebas, «Todas las salas: la Alquimista» la abre en cada combate. Arte:

```powershell
python Tools/VfxLab/export_alchemist_art.py [--check] [--preview DIR]   # La Alquimista, dibujada con código en alchemist.html (Node)
python Tools/VfxLab/map_icons.py [--check]                              # el icono de la sala en el mapa
python Tools/VfxLab/synergy_relic_icons.py [--check]                    # los iconos de la Piedra Filosofal y el Uróboros
```

Pruebas: `FusionTests` (EditMode): todas las parejas de cartas y de reliquias, fusiones profundas, límites, la sala y tiempos.

## Enemigos nuevos del piso 1

La partida del menú añade al piso 1 diecisiete enemigos que no existen en el original:
- 7 normales, 3 esbirros invocables y 3 élites.
- 4 jefes repartidos en 3 combates, uno de ellos la pareja Los Hermanos Lápida.
- 6 grupos nuevos.

Mecánicas nuevas:
- Invocación con un máximo de 3 enemigos en pantalla. Los esbirros no dan oro.
- Pinchos, Desvío, Blindaje, Carroña, Buche, Carga/Aturdido y Vigilancia.
- Combos de jefe contra estrategias: robar Fuerza, arrancar escudo, mudar el veneno y los elementos, castigar jugar muchas cartas.

Las pruebas de paridad siguen usando el contenido original (`EnemyRoster.Original`). El bestiario completo está en `docs/enemies.md`.
Las hojas de sprites nuevas se generan así:

```powershell
python Tools/GenerateEnemyArt.py           # escribe las 17 hojas (Python 3.11 + Pillow 11)
python Tools/GenerateEnemyArt.py --check   # comprueba que coinciden con el repositorio
```
Desde el 27-11-2026 las 17 están dibujadas con código en `Tools/VfxLab/enemies/` y las escribe
`Tools/VfxLab/export_enemy_art.py`; este generador las salta.

## Enemigos nuevos del piso 2

La partida del menú también tiene un piso 2 propio, con quince enemigos que no existen en el original:
- 6 normales, 3 esbirros y 3 élites.
- 3 jefes nuevos (El Nigromante, La Hidra de la Cisterna y La Reina de los Espejos), que sustituyen al Señor de la Cripta.
- 6 grupos nuevos, mezclados con los enemigos originales.

Mecánicas nuevas:
- Amparo, Rito, Rencor, Cicatrización, Cabezas, Reflejo y Ansia de Sangre en los enemigos.
- Sangrado y Necrosis, dos perjuicios nuevos para el héroe.
- Ilusiones que desaparecen con su invocadora y sacrificios de esbirros (Ofrenda Oscura).
- Combos de jefe contra estrategias: anular la curación, castigar los golpes enormes, devolver el veneno y los perjuicios, y regenerarse salvo con Fuego o Veneno.

En Pruebas, los índices nuevos (combates 31-42, élites 9-11 y jefes 7-9) fuerzan ese contenido también en los pisos 1 y 3.
Detalle y números en `docs/enemies.md`.

```powershell
python Tools/GenerateEnemyArtFloor2.py           # escribe las 15 hojas del piso 2 (Python 3.10+ y Pillow 11+)
python Tools/GenerateEnemyArtFloor2.py --check   # comprueba que coinciden con el repositorio
```
Desde el 27-11-2026 las 15 están dibujadas con código en `Tools/VfxLab/enemies/` (`export_enemy_art.py`); este generador
las salta.

## Enemigos nuevos del piso 3

El piso 3 de la partida del menú es una ciudadela helada con quince enemigos nuevos:
- 6 normales (uno, el Abanderado, solo sale acompañado), 3 esbirros y 3 élites.
- 3 jefes nuevos (El Rey Liche con su Filacteria, El Relojero y La Dragona de Escarcha), que sustituyen al Señor de la Cripta.
- 6 grupos nuevos, mezclados con los enemigos originales. Una de cada cuatro peleas de pareja trae un tercer enemigo, como en el original.

Mecánicas nuevas:
- Pendón (aura que da Inspiración a los aliados), Cólera, Inmortal y Cuerda en los enemigos.
- Ataques Perforantes que ignoran el escudo y Rebobinar, que recupera la vida perdida en tu turno.
- Agotamiento y Congelación, dos perjuicios nuevos para el héroe: menos maná, y vida perdida por cada carta que te quede en la mano.

En Pruebas, los índices del piso 3 (combates 43-54, élites 12-14 y jefes 10-12) fuerzan ese contenido en cualquier piso. Detalle y números en `docs/enemies.md`.

```powershell
python Tools/GenerateEnemyArtFloor3.py           # escribe las 15 hojas del piso 3 (Python 3.10+ y Pillow 11+)
python Tools/GenerateEnemyArtFloor3.py --check   # comprueba que coinciden con el repositorio
```
Desde el 28-11-2026 las 15 están dibujadas con código en `Tools/VfxLab/enemies/` (`export_enemy_art.py`); este generador
las salta.

## Enemigos nuevos del piso 4

El piso 4 de la partida del menú es la Forja en Llamas (23-12-2026), con quince enemigos nuevos hechos en PixelLab:
- 6 normales, 3 esbirros y 3 élites.
- 3 jefes: El Herrero de Almas, La Reina de Ceniza y El Coloso de Escoria.
- 6 grupos nuevos, mezclados con los enemigos originales y con los tríos del piso 3.

Mecánicas nuevas:
- Ascuas, un perjuicio para el héroe: queman al terminar tu turno (el escudo lo para) y se quedan en la mitad.
- Piel Ardiente (quema a quien lo daña), Costra (se endurece si repites cartas) y Presión (se deshincha si le quitas vida).
- Un arma que se rompe a golpes antes de que el Herrero la use, y una reina que renace dos veces.

Desde el piso 5 se alternan la ciudadela (pisos impares) y la forja (pares), cada vez más fuertes y sin repetir el último jefe de cada
sala. En Pruebas, los índices del piso 4 (combates 55-66, élites 15-17 y jefes 13-15) fuerzan ese contenido en cualquier piso. Detalle y
números en `docs/enemies.md`.

```powershell
python Tools/PixelLab/pixellab_enemy.py build soulsmith --check   # comprueba una hoja del piso 4 con su configuración
```

## Más variedad de enemigos

Ocho enemigos normales más (25-12-2026), repartidos por los cuatro pisos y dibujados con el editor de sprites propio: Vela Maldita, Mano Ladrona, Medusa de
Cloaca, Muñeco Vudú, Hombre de Nieve, Grimorio Prohibido, Gólem de Vidrio y Bombarda Viviente. Desde el piso 3 hay combates de enemigos de sitios distintos
(Malas Compañías) y desde el 5 cada enemigo trae habilidades de más. En Pruebas son los combates 67-82. Detalle en `docs/enemies.md`.

Y otros treinta el mismo día (`docs/enemies.md`, «La horda»): 16 normales, 7 élites y 7 jefes. Cinco en cada piso del 1 al 4 y diez que solo salen del piso 5 en adelante, entre
ellos tres jefes: La Parca, La Luna Caída y El Dios Olvidado. Cada uno trae una regla que nadie más tiene. Con ellos hay 119 enemigos.

Y diez de «La feria» (28-12-2026; `docs/enemies.md`), cada uno pendiente de algo que nadie más mira: la planta que solo se deja herir cuando abre la boca, la tragaperras que paga tres cartas iguales seguidas, la caja que esconde lo que va a hacer, la guillotina que castiga ir sin escudo, la Esfinge que pide un número exacto de cartas… 129 enemigos en total.

```powershell
python Tools/SpriteEnemies/export.py --check   # las hojas instaladas coinciden con los .sprite
```

Los Soldados y Capitanes de La Guerrera también salen del editor de sprites (`soldier.sprite`, `captain.sprite`). Corren, saltan y golpean cuando atacan; se dibujan 6 como mucho, 4 en el
celular, aunque haya miles.

```powershell
python Tools/SpriteEnemies/legion.py export --check
```

## Capturas

Renderizadas con el verificador fuera de línea a partir de los mismos comandos de
dibujo que ejecuta Unity:

![Menú](docs/screenshots/menu.png)

![Combate: apuntar una carta](docs/screenshots/combat.png)

![Turno enemigo](docs/screenshots/enemy-turn.png)

![Mapa](docs/screenshots/map.png)

![Tienda](docs/screenshots/shop.png)

![Gachapón](docs/screenshots/gacha.png)

La sala del Brujo (04-11-2026) tiene su interfaz propia y a El Brujo animado junto a su caldero: tu mazo con el precio de
cada mejora como botón, la tarifa por rareza, «Ver mejoras» (V) y, al elegir una carta, un panel «Ahora → Mejorada» con lo
que cambia en fichas grandes. Al confirmar, El Brujo grita el conjuro, alza el bastón y un rayo verde convierte la carta.
Habla y reacciona como el Mercader (saluda, comenta, niega si falta oro, se acaricia la barba). Arte en
`Tools/VfxLab/warlock.html` (`python Tools/VfxLab/export_warlock_art.py [--check]`).

![El Brujo](docs/screenshots/warlock.png)

La sala del tesoro (07-11-2026) tiene su interfaz propia: un cofre dibujado por código que tiembla, se abre con un
destello dorado y deja subir las reliquias hasta sus tarjetas (la reliquia flotando en un nicho del color de su rareza, su
nombre, etiquetas de rareza, croma y clase, y su texto con los colores del glosario). Se elige con clic, 1–N o ← →; otro clic, el doble clic o «Tomar»
(Enter) la lleva volando al contador de reliquias y «Omitir» (O) las deja todas; el Pico de Minero y la Ganzúa muestran el
oro que dieron.

![Sala del tesoro](docs/screenshots/treasure.png)

**La hoguera** (28-12-2026, pedida por el usuario: «un lugar que sea como una hoguera para descansar […] para recuperar vida»): hay una en cada piso de la partida del menú. Descansar devuelve el 30 % de la
vida y solo se puede una vez; quien se va sin descansar la encuentra encendida en el mapa hasta que acabe el piso. Reglas en `Domain/RunState.Camp.cs`, escena en `Scenes/CampScene.cs` (el fuego se dibuja por
código y el héroe se sienta: `Heroes/<héroe>_rest.png`, de `Tools/PixelLab/pixellab_rest.py`), sonidos en `Tools/GenerateCampAudio.py`, pruebas en `CampTests`.

Cartas (04-11-2026): al pasar el ratón por una carta de la mano crece sin cambiar de texto (misma letra, mismas líneas,
mismo coste y daño; se dibuja al doble de resolución para que se vea nítida). La explicación de la carta es opaca, con el
nombre y el marco del color de su rareza y fichas con la rareza («Legendaria»…), el tipo y el coste; la clase va a la
derecha del nombre. En las recompensas y al abrir sobres cada carta lleva su rareza debajo.

![Carta en la mano con su explicación](docs/screenshots/card-hover.png)

Recompensas por pasos (08-11-2026): al ganar, una fila de pasos bajo el título dice qué hay y por dónde vas —«Oro →
Carta» en combates normales, «Oro → Carta → Reliquia» en élites y «Oro → Carta → Sobre → Reliquia» en jefes— y cada paso sale
solo: el oro se cuenta y sus monedas vuelan al contador; un clic elige una carta y otro (o Enter) la añade al mazo, que
tiene su placa arriba a la izquierda, u «Omitir» (O); después la reliquia, que es opcional: «Tomar reliquia» (Enter) la
lleva al contador de reliquias y «Omitir» la deja. **Un jefe** (27-12-2026) deja elegir una de cinco cartas, todas Épicas o Legendarias, y uno de cinco
sobres de estrategia, gratis y con al menos una Épica (`RunState.PickBossCards`, `PickBossPacks`); luego, una de las tres reliquias o ninguna.

**La vida:** al pasar de piso se recupera el 30 % de la vida máxima (`RunState.FloorRest`), y la Guerrera recupera un 5 % al ganar cada combate (`LegendContent.HotBlood`), para que
pueda pagar sus cartas de sangre. La placa «Vida» de la recompensa y la barra del mapa lo enseñan.

![Recompensa de élite: elegir carta](docs/screenshots/reward.png)

![Recompensa de jefe: elegir un sobre](docs/screenshots/boss-reward.png)

![Final del juego: seguir en el modo infinito o terminar](docs/screenshots/run-won.png)

![Ajustes desde la partida](docs/screenshots/settings.png)

![Menú con una partida guardada](docs/screenshots/menu-continue.png)

## Eventos con decisiones

Hay 350 eventos con decisiones, rarezas, restricciones por piso, vendedores extraños, sacrificios de vida y vida máxima, riesgos y 29 historias enlazadas; cuatro tienen finales alternativos. Más de 100 solo salen en los pisos infinitos (del 5 en adelante; seis de cada diez salas de evento miran primero ahí) y 51 reliquias solo se consiguen en un evento. Algunos tienen varias decisiones en la misma sala. Se manejan con clic o ↑/↓, 1–3 y Enter. La lista completa, recompensas, enlaces y seguimiento de imágenes está en [docs/events.md](docs/events.md). Cada evento se juega en su propia escena (28-12-2026, `EventTheatre`): un lugar con su hora y su tiempo, quien está en él, lo que tiene delante (55 objetos animados de `Tools/SpriteEvents`), el héroe que entra andando, lo que dicen en un bocadillo y lo que se paga y se gana volando de uno a otro. Debajo, la historia se escribe letra a letra y cada opción es una tarjeta con su coste, su recompensa y su riesgo; las bloqueadas dicen por qué. Un evento puede dejarte elegir una carta para mejorarla, copiarla, dorarla o perderla, ofrecer 1 de 3 cartas raras, mejorar todo el mazo, dar una reliquia al azar o dejar Fuerza o Destreza para siempre.

Las historias que quedan abiertas se ven en el mapa (04-11-2026): un panel «Historias» a la izquierda del plano con cada historia pendiente, su capítulo y dónde sigue («En el próximo evento», «Tras la historia anterior» o «Desde el piso N»), y un pergamino sobre cada sala de evento donde puede aparecer el capítulo siguiente. Al elegir una opción que continúa, el resultado dice en qué piso sigue.

![Evento](docs/screenshots/event.png)

`python Tools/GenerateEvents.py --check` verifica que lista y programación coinciden con el catálogo editable.
