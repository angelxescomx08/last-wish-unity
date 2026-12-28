# CLAUDE.md

This is the active Last Wish project (Unity 6000.3.6f1, C#). User rule (2026-10-25): every new
feature, card, relic or enemy is built here, never in the Python repository
(`C:/Users/USER/Desktop/web/python/last-wish`), which is the frozen original used only as a
reference and as the source of the parity exporters in `Tools/`.

Read `AGENTS.md`, `README.md` and `docs/port-status.md` before changes; `docs/enemies.md` for
enemies. Code in English, on-screen text in Spanish.

Git: commit and push directly to `main`; the user does not want separate branches (rule of 2026-10-27).

Art: every new picture, sprite, animation or particle effect follows `docs/art-style.md`, the visual style the user
approved on 2026-10-27 (the rogue's animated card illustrations); it replaces the earlier art guidelines.

**Characters, enemies and their animations (user rules, FINAL, 2026-10-30): they are drawn by code in an HTML page, one complete figure per frame, exactly like Tools/VfxLab/mage_hero.html (the reference for the method and for the design of every character and enemy). Every frame computes the whole figure (body, limbs and what it holds) as ONE label map with one outline; each frame has its own written pose; nothing is tweened or rotated at play time; the same script is run with Node to export the game sheets. Never build or animate from pieces: no limb capsules or tubes, no IK, no per-part polygons, no rigs, no "body + arm and weapon drawn on top". Show the user a test pose before a full sheet. See docs/art-style.md section 3.1.** The user has had to repeat the no-pieces rule many times: do not propose it again in any form. **Truly frame by frame (user, 2026-11-12, on the first Espectro test: «el brazo sí parece como pieza movible»): every frame writes the SHAPE of each arm/sleeve (curved spine, widths, hanging cloth, trailing bell) and of each finger, with smear frames, overlap and follow-through; never a rigid band that swings round the shoulder. Enemies: `Tools/VfxLab/enemies/<sheet id>.html` (template `wraith.html`) + `Tools/VfxLab/export_enemy_art.py` (docs/art-style.md 3.1, docs/enemies.md).**

**New enemies (user, 2026-12-25): never PixelLab; they are drawn for the user's own sprite editor in `Tools/SpriteEnemies` (`<id>.py` → `pack.py` → `<id>.sprite` → `export.py`), one complete figure per frame as above. Vela Maldita (`candle`) is the look the user approved. Do not `pack.py` an enemy whose `.sprite` the user has retouched. See docs/enemies.md, «Más variedad».**

Compiler notes: Unity compiles against .NET Standard 2.1, so .NET 6+ APIs (e.g. `FirstOrDefault(predicate, default)`)
fail in Unity even if a net8/net9 build passes; check new code against netstandard2.1. Code that uses a Unity module
(UnityWebRequest, Physics, ...) also needs that module in `Packages/manifest.json` (`com.unity.modules.*`).
Unity's real compiler output is in `Library/Bee/tundra.log.json`.
Domain, Presentation and the tests are separate assemblies in Unity (`.asmdef`): an `internal` member of Domain does not exist for the screens (the tests see it through `Domain/AssemblyInfo.cs`). A build outside Unity must compile them as separate projects that reference each other, or it passes while Unity fails (it happened from 11bdcee to e9574dd, 2026-12-26).

## Numbers without a ceiling — 2026-12-24

User rule: «absolutamente todos los números tienen que llegar a números altos», like Balatro. Every amount (life, block, damage, Strength, mana, statuses, gold, prices…) is a `Domain/Big.cs`; only counts (cards, draws, hits, turns, luck) are `int`. Never cap an amount, never convert one to int except with `Count(most)`, and print it through `Presentation/Ui/Numbers.cs`. Enemies follow `Domain/FloorCurve.cs`: harder and harder, faster and faster, with no last floor. The user does not want strong things made weaker («no nerfees cosas»): raise what is weak, above all what is hard to get. (On 2026-12-26 he asked for one general balance with nerfs: only what was far above its rarity for a novice and for a master alike came down.) Rarity must be felt: epic and legendary cards and relics decide runs, commons are noticed from the first fight. Details in docs/port-status.md.

## A fight that can be followed — 2026-12-24

User rule: every card is written whole and always in the same letters (`CardWidget.LayoutText`, `FontRegistry.Card`): when a new card does not fit, shorten its `short` text, never the letters. Everything a play or an enemy does is shown when it happens and beside whoever it happens to: a status is a row in its owner's list (`HeroRow` / `EnemyRow`), a number uses `FxLayer` (it looks for a free place), a rule or an enemy's move is a banner. Never write free text over a fighter. A new rule that changes life, block or statuses in the enemies' turn must fall inside a `CombatState.Shoot` frame, or it will jump to its final value. `CombatClarityTests` guards all this. Details in docs/port-status.md.
A blow that is not the card's own (a power, a relic, a card that throws itself) goes through `CombatState.Throw(enemy, amount, source)`, never `enemy.Damage` alone, and its source gets its flight in `CombatScene.ThrowOf`; a card created in a fight goes through `Making(card, pile)` and into `CardMakes`, so that the explanations show it. When a relic icon changes, run `Tools/GildRelics.py`. `EverythingIsShownTests` guards this: no card may be mute.
The player never waits for an animation: never drop or block an input because something is being shown (except in the enemies' own turn); let it pile up, and hold on the bars what has not landed yet (`Hold`, `StepBack`). What grows is seen growing: a new effect passes its `Might` (`CombatScene.Growth.cs`) to `CombatFx`. `FlowAndGrowthTests` guards both.
What her Soldados and Capitanes strike is seen as theirs (user, 2026-12-27): its `SideBlow` has the source `CombatState.SoldiersId` or `CaptainsId`, and `CombatScene.TellLegion` sends a few of them to do it (`Fx/Legion.cs`: 6 at most, 4 on a phone, however many she leads). `LegionTests` guards it.
On the map nothing pops up over a room and one tap goes in (user, 2026-12-27); the legend explains the rooms.

## Breaking the game — 2026-12-26

User: «son para romper el juego», things that multiply, and «ya hay bastante robo»: new cards do not draw. The Multi (`CombatState.Multi.cs`, kept in hundredths, `Numbers.Times`) multiplies the blows of
the cards, after every sum; what hits by itself goes through `Throw` and does not carry it. A card or relic that moves it goes into `BreakerContent.Named["multi"]` or `CombatScene.MultiRelics`, or its counter
will not show. What the rules do by themselves is a `Tell(kind…)` with its words in `CombatScene.Breaker.cs` (`BreakerFacesTests` asks for them). Broken combos have to be looked for, not handed out.

## Transformations, relics that bring relics, endless damage — 2026-12-27

User: about 500 cards and 400-500 relics, «combos locos», transformations, and «cada clase debería poder llegar a daño infinito de alguna manera». Domain `LegendContent` (cards), `LegendRelics` (relics, families, traits),
`LegendRules` (the small language: `When`, `Deed`, `Per`, `If`; append only, they are folded into saved cards), `CombatState.Legend.cs`, `RunState.Legend.cs`; words in `Data/legend.json`.
A new relic of this kind is one line of `On(When…, Deed…)`; only what the language cannot say has a rule of its own. Each hero's endless combo has a test in `LegendContentTests`: a balance change must not break it.
All heroes always have the same mana (3): even them out with the other stats or with their trait (`LegendContent.Traits`, bound to the fight like a relic, never in the bag nor in a pool: `IsTrait`).
Cards that wink at a series do it with their name and what they do, never with its characters, logos or drawings.
Relics that come by themselves go through `RunState.Gift` / `Give`, so that `SceneManager.TellNews` shows them (`Ui/NewsOverlays.cs`); a card that leaves for good burns with `Fx/CardBurn.cs` (half a second; he found the old one slow).
Bots: see «Five floors», below; it replaces the older goals.

## Roads: looking for a strategy — 2026-12-27

User: with so many cards and relics there must be a way «de facilitar ir por una estrategia […] solo encaminar». A shop of loose cards and, apart, a house of packs (`RoomKind.Packs`, `ShopKind`), a general and cheaper pull and
themed ones, everything on sale to change for a price that climbs, and more gold. `Domain/StrategyPaths.cs` holds the roads: **every new card or relic goes into at least one** (a card that its commands do not already give away, by hand
in `Cards`; a relic in `OfRelics`), or no pack or machine will ever lean to it. A new strategy needs its name (`StrategyNames`), its `Hints`, its `Faces`, its colour (`Roads`) and its pack (`export_shop_packs.py`): `RoadsTests` asks for all.
What goes with her deck comes out more often, above all with powerful cards, but is never certain («que se note, pero que no sea como asegurado»): `DeckPull`, `PackWeight`, `PullWeight`.

A new floor gives back part of her life and the Guerrera a little on winning each fight (user, 2026-12-27: at the beginning «te cuesta muchísimo»); a boss leaves one of five cards and one of five packs of a strategy. Life that comes
back outside a fight is always shown (`VictoryRewardScene.LifeCounter`, `MapScene.Rested`).

## Five floors, then the infinite mode — 2026-12-27

User: a novice must not finish the game the first time («sí te debería de costar un poquito avanzar hasta el piso 3»), a middling player sometimes, with a strong deck, and an expert should be able to. The boss of floor 5 ends it
(`RunState.LastFloor`, `RunWonScene`); after it the infinite mode. Bots to keep: novice about 5 %, middling 35-45 %, expert 80-90 % (measure after any big lot: docs/enemies.md, «Cinco pisos»). The bosses of a floor are as dangerous as
each other (`FloorCurve.BossWeight`): a new boss needs its weight. Gold is short at first and enough for everything by the fourth floor, and there must always be something to spend it on (`RunState.Brew.cs`).
A new setting goes into `Ui/SettingsPanel.cs`, which the menu and the pause share.
The run is kept by itself on the map and gone on with from the menu (`Data/RunStore.cs`, user, 2026-12-27: «creo que es importante»): whatever new a run remembers goes into `RunSave`, or `SavedRunTests` fails. He updates the game every
day, so an older file must always open: only add fields to `RunSave`, never rename or reuse one, and keep enums append-only.

## Event expansion — 2026-10-31

Persistent user preference reconfirmed: Unity only, at C:/Users/USER/Desktop/web/unity/last-wish-unity. The Python project remains frozen reference material.

150 events: docs/events-catalog.json is the editable source, Tools/GenerateEvents.py generates Domain/EventCatalog.Generated.cs and docs/events.md. Domain/EventDefinition.cs holds immutable data and room sessions; RunState.Events.cs owns deterministic selection, flags, history, payments and rewards. Presentation/Scenes/EventScene.cs provides text decisions, stages and outcomes. No event artwork exists yet. Read docs/events.md for rarity weights, 16 linked stories (four with alternate endings), floor ranges and sacrifice rules. MaxHp subtracts the permanent event sacrifice penalty separately from positive bonuses. Event rewards settle in the session; SceneManager must not award the old EventGold again.
Open stories (2026-11-04): `RunState.PendingStories` / `NextStory` and `EventStories` (EventDefinition.cs) feed the map's "Historias" panel and the scroll on event rooms (MapScene) and the event result chip; a new linked event only needs its `NextEventId` + matching `SetFlag` (EventTests checks the pair).

## Golden / diamond replay — 2026-11-04

The rules cast a card `CastCount` times; `PlayResult` records each cast (HP, block, draws, enemy and hero statuses, mana) and `CombatScene` replays them one by one. Anything new a card changes that the player should see per cast must be recorded there too, or it will jump to its final value on the first cast (the bug the user reported with Tormenta de Veneno). `ChromaTests.EveryGoldenOrDiamondCardAddsItsStatusesOncePerCast` guards the rules side.
A card can be cast thousands of times (repeats stack without end): a play resolves at most `MaxResolutionsPerPlay`, and only the first `PlayResult.MostShown` casts are kept apart to be shown
(`Shown`, not `Casts`, is what the screens loop over; the last one takes with it what the rest did, and all of them take about as long as eight). 2026-12-27: without it the game hung.
