# Migration status — 2026-10-19

Unity: standalone repository `C:/Users/USER/Desktop/web/unity/last-wish-unity`.
Python: separate repository `C:/Users/USER/Desktop/web/python/last-wish`.
Engine: Unity 6000.3.6f1, Built-in renderer, Input System 1.17.

The goal is the original game, screen by screen and rule by rule. Every module of
the Python `src/presentation`, `src/application` and `src/domain` packages and the
`main.py` scene manager now has a C# counterpart.

## Coverage

| Python | C# | Notes |
|---|---|---|
| `domain/*`, `application/*` (rules) | `Assets/Scripts/Domain` | Combat, 165 cards, 7 keywords, elements/reactions, 156 relic tags, chromas, 19 enemies + pairs/trios, elites, bosses, map, run economy, luck, gacha, warlock, purge, deck choices, Pruebas (`Tuning`). |
| — (new content, not in Python) | `Domain/EnemyRoster.cs`, `EnemyCatalog.Floor1.cs`, `EnemyPatterns.Floor1.cs`, `CombatState.Expansion.cs` | Floor-1 expansion: 17 enemies (7 normals, 3 minions, 3 elites, 4 bosses in 3 fights incl. the linked pair Los Hermanos Lápida), 6 groups, summons with an on-screen cap, 7 statuses, Invocar/Aturdido intents. Bestiary: `docs/enemies.md`. |
| — (new content, not in Python) | `Domain/EnemyCatalog.Floor2.cs`, `EnemyPatterns.Floor2.cs`, `CombatState.Floor2.cs` | Floor-2 expansion: 15 enemies (6 normals, 3 minions, 3 elites, 3 bosses that replace the Señor de la Cripta on floor 2), 6 groups, 7 enemy statuses and 2 hero debuffs (Sangrado, Necrosis), bound minions, Ofrenda Oscura, Espejo Maldito. Bestiary: `docs/enemies.md`. |
| — (new content, not in Python) | `Domain/EnemyCatalog.Floor3.cs`, `EnemyPatterns.Floor3.cs`, `CombatState.Floor3.cs` | Floor-3 expansion: 15 enemies (6 normals, 3 minions, 3 elites, 3 bosses that replace the Señor de la Cripta on floor 3), 6 groups, the original trio roll, 5 enemy statuses (Pendón/Inspiración aura, Cólera, Inmortal, Cuerda) and 2 hero debuffs (Agotamiento, Congelación), Perforante attacks, Rebobinar. Bestiary: `docs/enemies.md`. |
| — (new content, not in Python) | `Domain/EnemyCatalog.Floor4.cs`, `EnemyPatterns.Floor4.cs`, `CombatState.Floor4.cs` | Floor-4 expansion: 15 enemies born in PixelLab (6 normals, 3 minions, 3 elites, 3 bosses), 6 groups, 5 enemy statuses (Arma, Rescoldo, Costra, Piel Ardiente, Presión) and 1 hero debuff (Ascuas). Bestiary: `docs/enemies.md`. |
| `application/combat_log.py`, `play_preview.py` | `Presentation/Combat/CombatLog.cs`, `ElementPreview.cs` | Pure; the preview plays the card on `CombatState.Clone()` with the same random stream. |
| `main.py` `SceneManager` | `Presentation/SceneManager.cs` | Every transition, pause menu, hero sheet (C / button), gold counter with interest notes, deck-choice auto-open, Dado Cargado reroll. |
| `scenes/*` (17 screens) | `Presentation/Scenes/*` | Menu, settings, Pruebas, character select, map, combat, rewards, treasure, shop, packs, event, boss reward, warlock, gacha, purge, deck choice, death. |
| `ui/*` | `Presentation/Ui/*`, `Presentation/Combat/*`, `Presentation/Cards/*` | Card faces, tooltips, glossary/rich text, HUD kit, mana orb, entity widgets, intents, targeting arrow, action banners, history strip + detail, inspect panel, element wheel/preview, hero sheet, viewers, pause menu, gold HUD, luck badge, loading screen. |
| `fx/*` | `Presentation/Fx/*` | Particles/bursts, chroma, ready keywords, card deal, card burn, enemy animator (styles, floating swords), hero fx, reaction show, dungeon backdrop. |
| `infrastructure/*` | `Presentation/Core/*`, `Runtime/*` | Asset metadata, fonts (pixel bitmap faces), sounds, preferences, dev settings, viewport. |

Removed on purpose: the earlier Unity-only checkpoint save and "Continuar" (the
original has no save; its main menu never offers it), the uGUI screens, and the
`Application` assembly (its battle session is now the combat scene).

## Architecture

```text
Domain (pure C#)  ←  Presentation (pure C#, draws through IRenderBackend)  ←  Runtime (Unity)
```

* `Presentation` reproduces pygame drawing on a virtual 1280×720 `Canvas`: sprites,
  rects, circles, polygons, text, clips, transforms, tints and the blend modes the
  original uses (alpha, `BLEND_RGB_ADD`, multiply, masked add). pygame quirks are kept
  where they show on screen (draw calls ignore alpha on the display surface,
  `BLEND_RGB_ADD` ignores alpha, SRCALPHA overwrite, `Rect` centre rounding,
  banker's rounding, wheel = MOUSEWHEEL + buttons 4/5).
* `Runtime/UnityRenderBackend` appends every quad/triangle of a frame to one dynamic
  mesh (sub-meshes split only by texture/blend) executed by one command buffer;
  clipping is done on the CPU. Offscreen targets compose static card faces once
  (LRU cache) so a card in hand is one quad. Steady state allocates nothing.
* `Runtime/GameBootstrap` is `main.py`: loading screen between startup steps, then
  input → `SceneManager.Update` → draw into a 1280×720 `RenderTexture` presented
  aspect-fit with black bars (bilinear like `smoothscale`, nearest at native size).
  Mouse positions are converted like `viewport.to_virtual`.
* Art keeps the original PNGs: hero sheets (96/192 px), the 19 original enemy sheets (plus the 17 floor-1, 15 floor-2 and 15 floor-3 generated expansion sheets and the 15 floor-4 PixelLab sheets), kit,
  icons, relics, card frames/art, packs, gacha, dungeon room. `Editor/PixelArtImporter`
  imports everything under `Resources/Game` with Point filtering, no mipmaps, NPOT
  None, uncompressed, max 8192 (card faces/packs/back: bilinear, as the original
  smoothscales them).

Small domain additions for presentation (rules unchanged, tests green):

* `SeededRandom` reproduces `new System.Random(seed)` exactly with a copyable state,
  so `CombatState.Clone()` previews use the stream the real play will use.
* Each card of a fight is its own object (`CardDefinition.Copy`, like the original's
  `copy.copy`), so the hand animation tracks cards by identity.
* Hero Fuerza is also mirrored into the hero statuses (its badge), Cadena Rota makes
  enemy junk ethereal, enemy sheets carry the idle bounds used by history portraits.
* The combat scene keeps the original's enemy list semantics (the dead are dropped
  after each enemy turn) for slots, targeting, history and victory gold.

## Floor-1 enemy expansion (beyond the original)

* `EnemyRoster { Original, Expanded }` on `RunState`. `Original` is the default and is
  what every parity test builds (`new RunState(hero, seed)`), so the Python behaviour is
  untouched; the menu run (`SceneManager.TCharSelect`) uses `Expanded`, which only
  changes the floor-1 enemy, elite and boss rolls (same random calls, so maps,
  rewards, shops, packs and gacha are identical). Floor 2 has its own expansion (below); floors 3+ run the original code.
* The generated files (`EnemyDefinitions/EnemyPatterns.Generated.cs`) are not edited:
  the expansion is hand-written partial classes merged by `EnemyCatalog.AllDefinitions`
  and routed in `EnemyPatterns.Next` / `ReactToDeaths` only for expansion ais.
* Summons: `EnemyField` caps the field at 3 alive (a large enemy counts as 2); arrivals
  join at the end of the enemy turn, are planned at step 0, do not act that turn and
  minions pay no victory gold. Each summoner has a per-combat budget and minion deaths
  do not feed Carroña.
* Presentation: `Combat/EnemyFormation` (3 small, 1 large, 1 large + 2 small, 2 large;
  original fights keep their coordinates), summon arrival animation
  (`EnemyAnimator.Appear`), new intent kinds, status entries and glossary terms
  (`Data/GlossaryExpansion.cs`, the exported JSON is not edited), banners, history
  entries and callouts (¡ATURDIDO!, ¡CAVA SU TUMBA!, ¡ALMA EN PENA!, ¡SE VA A DIVIDIR!).
* Art: the 17 sheets are generated by `Tools/GenerateEnemyArt.py` (deterministic,
  Pillow) in the exact JSON format of the original sheets; `--check` verifies them.
* Status cards without art draw no placeholder icon instead of looking up a missing
  `Cards/Placeholder/status` texture.

## Floor-2 enemy expansion (beyond the original)

* Same pattern as floor 1, in three hand-written partial files: `EnemyCatalog.Floor2.cs` (definitions, profiles with
  `MinFloor = MaxFloor = 2`, groups, boss fights, `Floor2Rules`), `EnemyPatterns.Floor2.cs` (intents; routed from
  `ExpansionNext` by `EnemyCatalog.IsFloor2`) and `CombatState.Floor2.cs` (rules). `EnemyCatalog.Profiles` holds both floors;
  `ExpansionDefinitions`/`Groups`/`BossEncounters` stay floor-1 only and `AllGroups`/`AllBossEncounters`/`AllDefinitions` add floor 2.
* `Expanded` rolls floor 2 from the originals plus the floor-2 content (same random calls); the floor-2 boss is a seeded
  choice among its 3 fights (`FloorBossKeys(2)`, salt `0xB0552`). Floors 3+ and the `Original` roster are unchanged.
  Pruebas indices of the expansion (encounters 18-42, elites 6-11, bosses 4-9) work on floors 1 and 2.
* `StatusKind` gained `Ward, Ritual, Grudge, Regen, Heads, Reflect, Thirst, Bleed, Necrosis` (appended). Amparo and the
  Reflejo/Cabezas bookkeeping live in `EnemyState.Damage`; Rito and Cicatrización run at the end of an enemy's action;
  Amparo is cleared at the start of the enemy phase; Sangrado/Necrosis tick with the hero's timed debuffs; Necrosis stops
  `HealHero`; Rencor and bound Ilusiones are handled in `HandleEnemyDeaths` (which now also refreshes the floor-2 dynamic
  intents after counting the dead); Ansia de Sangre feeds once per hero turn after cards and at the turn start.
* An enemy with Desvío and no Réplica (Ilusión) parries without answering (no zero-damage "Réplica" hit).
* Presentation: `Art.EnemySheetIds` and `EnemyAnimator.Styles` cover the 15 sheets, `GlossaryExpansion` registers the new
  statuses (Sangrado and Necrosis are glossary terms), tooltips/banners/history describe the new intents and actions,
  hero hits from Reflejo, Sangrado and Rencor are shown like Pinchos, death effects after the enemy turn are now shown too.
* Art: `Tools/GenerateEnemyArtFloor2.py` imports the floor-1 generator (primitives, validation, JSON format) and writes the
  15 sheets; `--check` verifies them byte for byte.

## Floor-3 enemy expansion (beyond the original)

* Same pattern again: `EnemyCatalog.Floor3.cs` (definitions, profiles with `MinFloor = MaxFloor = 3`, groups, boss fights,
  `Floor3Rules`, `LastExpandedFloor = 3`), `EnemyPatterns.Floor3.cs` (intents, routed by `EnemyCatalog.IsFloor3`, and the
  auras) and `CombatState.Floor3.cs` (rules). `Profiles`, `AllGroups`, `AllBossEncounters` and `AllDefinitions` add floor 3.
* `Expanded` rolls floor 3 from the originals plus the floor-3 content with the original call sequence of floor 3, trio roll
  included (pair chance 0.6, trio chance 0.25; the third enemy comes from the original regulars and the floor-3 normals that
  are not members). The floor-3 boss is a seeded choice among its 3 fights (salt `0xB0553`). The `Original` roster is
  unchanged. Pruebas indices of the expansion (encounters 18-66, elites 6-17, bosses 4-15) work on every floor.
* `CreateBoss` supports a boss with escorts that are not linked (El Rey Liche + Filacteria: ids `boss_f3`, `boss_f3_e1`).
* `StatusKind` gained `Banner, Inspired, Rage, Undying, Spring, Exhaustion, Frostbite` (appended). `EnemyPatterns.Floor3Auras`
  recomputes Inspiración (from the Pendón of the other living enemies; `HitDamage` adds it) and Inmortal (`LoseHp` keeps 1 HP)
  at combat start, after every card, death, reaction and arrival and before each enemy acts; it is a no-op without those
  statuses, so the original fights are untouched. Cólera's Strength is added in `EnemyState.Damage` and removed after the
  enemy's next action; Perforante passes `pierce` to `HitHero`; Rebobinar heals up to `HpAtTurnStart`; Congelación costs HP
  before the hand is discarded; Agotamiento lowers the mana of the turn start; Autómatas wind up their Relojero.
* Presentation: sheets and styles of the 15 enemies, the 7 statuses in `GlossaryExpansion` (Agotamiento and Congelación are
  glossary terms), tooltips (Perforante, Rebobinar with its current amount, Inspiración and Cólera in the damage breakdown,
  "Perderá su Blindaje"), the incoming-loss preview and lethal glow count Perforante (`Tooltip.LossFrom`), banners for the new
  action fields, floating texts and history for Cólera, Congelación, Agotamiento, Rebobinar and Cuerda.
* Art: `Tools/GenerateEnemyArtFloor3.py` (same kit and validation) writes the 15 sheets; `--check` verifies them.

## Per-card illustrations (beyond the original)

* The original gives every card without art the icon of its type (sword, kite shield, orb)
  or, for elemental cards, a generated element backdrop. Now every card has its own picture
  in the frame's art window: `Cards/Art/<id>.png`, listed in `Cards/layout.json` "art", so
  `CardWidget.DrawIllustration` takes its existing own-art path (cover-fit, clipped); element
  chips are still drawn over it (a plaque on the bar of the frame since 2026-12-25, see "The element of a card and the Fuego that burns").
  The frame, text and stat zones are unchanged.
* `Tools/GenerateCardArt.py` (deterministic, Pillow) writes the 176 pictures: a 44x32 recipe
  per card (the window's aspect) saved x4 like the two original status pictures (Espora, Moho,
  untouched). Recipes combine a dithered backdrop, Dungeon Crawl Stone Soup tiles (CC0, read
  from the Python repository; spell icons are cropped from their bevel and screened) and pixel
  effects. `--check` verifies the files and that no two pictures are identical.
* The type placeholders and the element backdrop stay as fallbacks for cards without art.

## Rogue hero sheet (beyond the original)

* La Pícara's combat sheet is redrawn in `docs/art-style.md` by `Tools/VfxLab/rogue_hero_art.py` (one row-scanned
  mass, never assembled from pieces) and baked by `Tools/VfxLab/export_hero_art.py`: 96 px cells (x2 sheet for combat),
  24 columns, 12 fps (idle 24 = 2 s, attack 10, guard 9, hurt 7, cast 12, death 17 held), strike frame 4, cast frame 6,
  plus an additive halo sheet (`HeroSheets.DrawHalo`, the stand-in for bloom) drawn in combat, hero select and menus.
* The combat hero idle runs on its own cycle (`heroIdleTime`), and hero select wraps each hero's idle separately, so a
  2 s loop no longer gets cut at the warrior's 1.6 s. HeroFx uses the arcane palettes and the authored guard/kneel cues.
* El Mago's sheet (2026-10-30) is drawn by code in `Tools/VfxLab/mage_hero.html`: its `<script id="mage-art">`
  computes every frame as one complete figure (body, sleeve, hand and staff in one label map with one outline,
  one written pose per frame, nothing tweened or rotated) and the page shows it animated in a browser.
  `Tools/VfxLab/mage_hero_html.py` runs that script with Node for `export_hero_art.py` (same layout, frame counts
  and events as the rogue: bolt on frame 4, cast frame 6; halo sheet). The exporter bakes every styled hero
  (`--hero` picks one; `BORDER_OK` lets the mage's bolt leave the cell) and checks the whole figure is one region.
  CombatScene gives the mage the authored guard/kneel cues. This HTML method is mandatory for every character and
  enemy (docs/art-style.md 3.1); the rogue's sheet still draws her arm and dagger as pieces and must be redone.
* La Guerrera's sheet (2026-10-31) uses the same method: `Tools/VfxLab/warrior_hero.html` (`<script id="warrior-art">`:
  closed helmet with a T visor, plume, braid, armour, tabard, heater shield on the far arm and long sword, no cape, all
  one label map) through `Tools/VfxLab/warrior_hero_html.py` (`--hero warrior`; `BORDER_OK` for the slash on attack
  frames 3-4). Same layout, counts and events as the mage (slash on frame 4, Furia on frame 6) plus a halo sheet; it
  replaces the old 72-column sheet. CombatScene's UI/enemy idle clock no longer reads the warrior's idle length: it is
  the original's fixed 1.6 s (`IdleCycle`). HeroFx keeps her warm palette with the authored guard/kneel cues.

## Hero sheets made with PixelLab (2026-11-30, active)

* La Guerrera, La Pícara and El Mago have new designs made with PixelLab (user rule 2026-11-30: characters and their
  animations are made this way from now on; method in `docs/pixellab-workflow.md`). The game loads
  `Heroes/<id>_new_96|192` and `<id>_new_halo_96`: each `<id>.json` points at them; the original sheets above are kept
  unchanged and come back with a `git checkout` of the json.
* `Tools/PixelLab/pixellab_hero.py` (`place`, `resize`, `fetch`, `build [--check]`) rebuilds them from
  `Tools/PixelLab/heroes/<id>.json` (PixelLab object, the chosen take per row, prompts) and
  `Tools/PixelLab/originals/<id>.json` (original rows, 83/84 ms timing, events): same 24-column layout and frame
  counts, actions end on the base pose, white hit flash on hurt/death, halo from cyan/white/warm/violet pixels, ground
  contact per frame, strike/cast points re-measured.
* `*HeroArtTests` still describe the original sheets and may fail while the PixelLab sheets are active.

## Enemy sheets made with PixelLab (2026-11-30, active)

* All 66 enemy sheets were redone with PixelLab at the user's request. Each design is the same enemy redrawn (idle
  frame 0 of the original sheet through `POST /v2/edit-images-v2`, same pose, bounding box and colours, so anchors,
  shadows, `EnemyFxStyle` points and events still fit) and every row is animated again (`import_object` +
  `animate_object`: `pixminimax` idle, `v3` actions with the base as end frame, hurt, death; terminal rows dissolve;
  `spawn` is a sinking take played backwards). Same cells, rows, frame counts, 83/84 ms timing, events and moves.
* The game loads `Enemies/<id>_new_sheet` and `<id>_new_halo`: each `<id>_sheet.json` points at them and keeps the
  original names under `original`; the HTML pages and the original sheets are kept unchanged and come back with a
  `git checkout` of the json.
* `Tools/PixelLab/pixellab_enemy.py` (`design`, `animate`, `fetch`, `review`, `build [--check]`) rebuilds them from
  `Tools/PixelLab/enemies/<id>.json` and the copies of the original jsons in `Tools/PixelLab/enemy_originals/`;
  method and prompt rules in `docs/pixellab-workflow.md` section 5.
* `HtmlEnemyArtTests` and `WraithArtTests` check the PixelLab sheets since 2026-12-23 (see "EditMode suite back to green").

## Music made with PixelLab (2026-11-30, active)

* The single looping theme is replaced by two tracks (user: one for the main menu, one for the rest, with a smooth
  transition): `Game/Audio/Music/menu.ogg` (main menu, hero select, settings from the menu) and `game.ogg` (the whole
  run). `Presentation/Core/Music.cs` (`MusicTracks.For`) picks the track from the scene stack and `SceneManager.Update`
  hands it to `SoundPlayer.SetMusic`. A first version had one track per stage; the user found it changed too much, and
  those tracks stay in the config as alternatives (not installed).
* `IAudioBackend.StartMusic(volume)` became `PlayMusic(track, volume, resume)`; `UnityAudio` crossfades on two streamed
  sources (3 s, equal-power curves), resumes the menu track where it was left, starts the game track from the top each
  run, and falls back to `last_wish_theme.wav` for a missing track. The test fakes (`SilentAudio`, `RecordingAudio`)
  implement the new method.
* `Tools/PixelLab/pixellab_music.py` (`compose`, `loop`, `fetch`, `build [--check]`, `preview`) rebuilds the tracks from
  `Tools/PixelLab/music/tracks.json`: PixelLab song + seamless-loop takes, the loop body cut and seam-blended, loudness
  matched to the original theme (−18.2 LUFS); `build all` builds the `active` tracks only. Method in
  `docs/pixellab-workflow.md` section 7.

## Sound effects made with PixelLab (2026-11-30, active)

* Every effect of `SoundPlayer.Effects` (42 cues, 124 clips: combat, menus and map, El Brujo, La Alquimista, gachapón) is
  now made from PixelLab sound effects (user: attacks, cards, taking a card, gachapón and fusions should feel satisfying
  and "adictivos"). Same names, same number of variants and the same ordered variants (weights, crank steps, rising
  rocks, one stinger per rarity, bounces, hop with or without sparkles), so no game code changed; the `.meta` files and
  GUIDs are kept. The clips they replace were made by `Tools/GenerateFeedbackAudio.py` and `Tools/GenerateGachaAudio.py`,
  which stay as the previous method (running them would overwrite the PixelLab clips; their `--check` now reports them
  as different).
* `Tools/PixelLab/pixellab_sfx.py` (`make`, `fetch`, `pick`, `review`, `levels`, `build [--check]`, `preview`) rebuilds
  them from `Tools/PixelLab/sfx/effects.json` (prompts, PixelLab takes, which take or mix of takes is each variant, level
  and shaping). Each take is mixed to mono, started on its first sound or, for impacts, on its main transient (the scene
  plays the cue on the contact frame), cut where it falls 54 dB under its peak or capped with a fade, optionally given a
  faster decay, time-fitted (`upgrade_cast` 0.34 s, `fusion_swirl` 0.55 s, `gacha_churn` 1.654 s with its hush,
  `gacha_tease`), pitch-stepped (`gacha_crank`, `gacha_wobble`, `gacha_bounce`, the three UI earcons), and shifted up to
  2 semitones toward the key of `Music/game.ogg` (E; tonal cues only). Levels match the clip each one replaces on the
  K-weighted loudest 50 ms (`level_k`), with half-way trims where the new clip is much denser; peaks stay under 0.42
  (look-ahead limiter). `GachaSoundTests`' clip rules (format, silent ends, peak, DC, churn length, rarer = longer and
  louder, KA-CHUNK over the last tooth) hold. Method, research and design rules: `docs/pixellab-workflow.md` section 8.
* `Tools/PixelLab/sfx/preview.html` has whole scenes mixed at the game's timing (a fight per hero, both room shows, the
  purge, the five pulls, menus and rewards), before and after, and every effect with its clips, the previous ones and the
  candidate takes. Raw takes, previous clips and mixes are not committed (`fetch`, `build`, `preview` recreate them).
* Second round (user, same day): the pack opening, the upgrade, choosing a card, the gachapón (except collecting the
  relic), the purge burn and the card tap were redone with clean, mid-range, musical prompts (the liked cues measured that
  way; the disliked ones were noisy or only shimmer above 5 kHz). New cues in `SoundPlayer.Effects`: `card_lift`
  (`CombatScene.PickCard`, was `confirm`), `card_play` (playing a card and each golden replay, was `card`), `card_draw`
  (every card dealt into the hand, `CombatCue.Draw` scheduled with its deal delay, five rising steps),
  `card_burn` (the purge, was `death`; `SkipBurn` stops it), `attack_warrior` / `attack_rogue` / `attack_mage`
  (`CombatCue.HeroAttack`: the blows of the hero's cards; `SoundPlayer.HeroAttack` is set by the combat scene from its hero
  id; other damage keeps the generic `attack`).
* Per-enemy sounds: `Game/Audio/Enemies/<sheet>_<animation>_<0|1>.wav` for each of the 137 animations with strikes and
  `<sheet>_death_0.wav` for the 66 sheets (`Tools/PixelLab/sfx/enemies.json`). `SoundCues.AddNamed` plays them on every strike
  time of the enemy's move and on its death (fallback: the generic death), `SoundPlayer.Preload` loads them when the fight
  starts (summons included) and `UnityAudio.Variants` loads any sound outside `Effects` the first time it is asked for.
  Enemy sounds use the combat voice limit. `GachaSoundTests.EveryEnemyHasItsOwnStrikeAndDeathSounds` checks the files.
  Every effect and enemy clip is imported with Preload Audio Data and Load In Background (2026-12-22), so its first play
  does not read the disk on the main thread (`CardArtAnimationTests.EveryEffectIsPreloadedInTheBackground`).
* Third pass (user: none of the interface sounds pleased; the gachapón made by code "sonaba bonito, esa clase de sonido era
  la que quería"): the gachapón is restored from `Tools/GenerateGachaAudio.py` (byte-identical to before; it no longer writes
  `gacha_keep`/`gacha_stash`, which stay PixelLab), El Brujo's `upgrade_cast`/`upgrade` from `Tools/GenerateFeedbackAudio.py`
  (which now writes only those two), and `nav`, `confirm`, `cancel`, `error`, `card`, `card_lift`, `card_play`, `card_draw`,
  `reward`, `open_pack`, `card_burn` are synthesized by the new `Tools/GenerateUiAudio.py` with the same kit and palette
  (`--check`, `--preview DIR`). These carry `made_by` in `effects.json`, so `pixellab_sfx.py` skips them.
* Fourth pass (2026-12-12, active; user: the effects "salieron muy mal"; important moments such as fusions and the
  gachapón should be addictive, attacks and damage to the hero should make sense; music untouched): **every** effect is
  PixelLab again, the code generators are no longer used (running them would overwrite the clips; their `--check` reports
  differences) and no cue carries `made_by`. Rewards are composed from a PixelLab instrument kit (`kit_celesta` =
  glockenspiel, `kit_marimba`, `kit_harp`, `kit_bell`, `kit_choir`, `kit_brass`, `kit_boom`, `kit_shimmer`; config entries
  with `variants: 0`, never installed) tuned to exact notes of the game's key (E F# A B D) from their measured fundamental:
  the crank, the capsule's rocks and each card drawn climb that scale; the five rarities grow from two glockenspiel notes
  to a run with brass, choir, bell and two low booms; fusion and upgrade are boom + burst + arpeggio + choir + shimmer.
  Hero blows have three weights per hero (two takes each, a low boom under medium and heavy); wounds are darker and
  low-passed. New cues `poison` (`CombatCue.Poison`, HP lost to poison at turn start) and `self_wound`
  (`CombatCue.SelfWound`, HP paid by her own cards), both falling back to the light wound. The 203 enemy sounds keep their
  identities with cleaner prompts and new takes. Round 3 configs, takes and clips: `Tools/PixelLab/sfx/round3/` (not
  committed). EditMode (.NET 8, cloud): `GachaSoundTests` 22/22 and `FusionTests` 13/13 pass.

## Room NPC sheets made with PixelLab (2026-11-30, active)

* El Mercader (shop), La Alquimista (fusions) and El Brujo (upgrades) were redone the same way: design redrawn from the
  original idle frame 0 without the cyan rim, six rows animated again with the base as start and end frame (talk loops
  back into it). Same 96 px cells, rows, frame counts and timing; the room anchors and ground are the original ones,
  `anchors.top` is re-measured over every frame and the `cast` event keeps its frame with its point moved to the glow.
* The game loads `<folder>/<id>_new_96` and `<id>_new_halo_96` (`Shop/merchant.json`, `Alchemist/alchemist.json`,
  `Warlock/warlock.json` point at them and keep the original names under `original`).
* `Tools/PixelLab/pixellab_npc.py` (`design`, `animate`, `fetch`, `review`, `build [--check]`) rebuilds them from
  `Tools/PixelLab/npcs/<id>.json` and `Tools/PixelLab/npc_originals/`; method in `docs/pixellab-workflow.md` section 6.

## Enemies drawn by code (beyond the original, 2026-11-12)

* Enemies are being redrawn with the heroes' HTML method (docs/art-style.md 3.1), one page per enemy in
  `Tools/VfxLab/enemies/<sheet id>.html`. The first is El Espectro (`wraith.html`): one label map per frame, one outline,
  facing the hero (cyan rim in front, violet behind), hovering over the shadow line (row 93), 128x96 cells. Its sleeves
  and fingers are written frame by frame (a curved spine with widths, hanging cloth and a trailing bell, each finger's
  angle and hook; smear, overlap and follow-through): the user rejected a sleeve that swings round the shoulder like a
  puppet piece. Clips at 12 fps: idle 24, attack 10 (strike on frame 4), hurt 7, cast 12 (Lamento, strike on frame 6),
  death 17 dissolving into an empty frame.
* `Tools/VfxLab/export_enemy_art.py` runs the page's script with Node and writes the usual enemy sheet
  (`<id>_sheet.png` native cells, `<id>_sheet.json` with anchor, rows, durations, strike events, top and portrait box)
  plus `<id>_halo.png` (same cells). It validates every frame (inside the cell, above the shadow line, one 4-connected
  mass except the dissolving death, actions ending on idle frame 0, the death ending empty); `--check`, `--preview`,
  `--styles` (cue points for `EnemyAnimator.Styles`).
* `EnemySheet` reads an optional `halo` (`HaloTexture`, `HaloGain`, `Halo(animation, elapsed)`); `EnemyAnimator.Draw`
  adds it over the frame (`DrawHalo`, additive, scaled by the canvas alpha and the arrival fade). Older sheets have no
  halo and draw exactly as before. The wraith's `EnemyAnimator.Styles` points follow the new art.
* La Babosa Ácida (`slime.html`, 12-11-2026): a dark teal gel mound with an acid core, a rusty helmet sunk in its crown
  (eyes in the visor slit). Each frame writes the gel's spine, widths, foot, trail and splat (smooth union), and where
  the helmet rides (seated on the computed gel top, whole pixels, tilt per frame). Clips kept from the old sheet: idle
  24, attack 11 (Golpe Viscoso, strike 5), spit 10 (Escupitajo Ácido, strike 5), cast 12 (Corroer), hurt 7, death 17;
  `moves` slam/spit/corrode/vengeance. 128x96 cells, anchor (78, 93); its Styles points were re-exported.
* El Gusano de Tumba (`worm.html`, 128x96, anchor (80, 93)): grave, mound and worm in one label map; per frame the body
  spine and widths, where the head looks (absolute angle), the mouth, the shroud's tip and strips. Clips idle 24, attack
  10 (strike 4), burrow 12, cast 12 (Bilis), hurt 7, death 17; moves bite/burrow/bile/vengeance.
* El Ojo Vigilante (`eye.html`, 144x96 for the beam, anchor (102, 93)): iron sallet, visor-eyelid, one magenta eye, five
  tentacles written per frame (swing, curl, length, trailing tip). Clips idle 24, attack 10 (Rayo Ocular, strike 4), cast
  12 (Mirada Fija / Pavor), hurt 7, death 17; moves beam/stare/dread/vengeance.
* El Cráneo Ígneo (`skull.html`, 128x96, anchor (86, 93)): skull, jaw (opening per frame) and horned broken helm in one
  label map; the fire mane is drawn behind it without an outline, every tongue recomputed per frame. Clips idle 24, attack
  10 (Llamarada, strike 3), cast 12 (Avivar), hurt 7, death 17; moves flame/stoke/vengeance. The Styles points of all four
  were re-exported (`--styles`).
* Shared kit (27-11-2026): `Tools/VfxLab/enemies/kit.js` holds what every page repeated (palette, Bayer raster, outline,
  rims with a top-only option for membranes and cloth, curved spines with widths, strokes, filled regions, the floor cut,
  the dissolve, the effects and `animation()`, the frame/export API: idle loop, actions that end on idle frame 0, death and
  terminal clips that end empty, silhouettes and lost pixels for the one-mass check). `page.js`/`page.css` are the shared
  viewer. A page that loads `<script src="kit.js">` gets the kit in front of its script when the exporter runs Node; the
  drawing of every frame stays in the page. A page with `<meta name="draft">` (only the test pose shown to the user) is
  skipped by the exporter. The exporter now also requires terminal clips (the Seta's `explode`) to end empty.
* Original normals on the kit (27-11-2026): `bat` (152x104, anchor (94, 100); attack 11 with bites on 4 and 6, hurt 7,
  cast 10, death 17), `bomb` (144x100, (84, 96); attack 10 strike 3, cast 10, terminal `explode` 14 strike 5 ending empty,
  hurt 7, death 17), `golem` (144x104, (86, 100); attack 10 strike 4, cast 12, hurt 7, death 17), `acolyte` (144x104,
  (90, 100); attack 10 strike 4, cast 12, hurt 7, death 17), `imp` (144x100, (90, 96); attack 12 strikes 3/5/7, fireball 12
  strike 7, cast 12, hurt 7, death 17), `mimic` (144x100, (84, 96); attack 10 strike 4, lick 12 strikes 3/5/7, cast 12,
  hurt 7, death 17). Their `EnemyAnimator.Styles` points come from `--styles`; palettes and particles kept.
* Original elites and bosses on the kit (27-11-2026): `executioner` (184x124, anchor (112, 120); attack 10 strike 4,
  behead 12 strike 5, sharpen 12, cast 12), `hag` (184x124, (118, 120); attack 10 strike 4, voodoo 12 strikes 2/4/6,
  brew 12, cast 12), `gargoyle` (192x124, (120, 120); attack 10 strike 3, dive 20 strikes 6/9/12, petrify 13, cast 12),
  `minotaur` (192x124, (120, 120); attack 10 strike 5, charge 14 strike 6, paw 10, cast 12), `scorpion` (208x124,
  (126, 120); attack 10 strikes 3/5, sting 10 strike 4, spray 10 strike 5, cast 12), `mycelid` (208x124, (128, 120);
  attack 10 strike 3, spores 12 strike 6, cast 12), `weaver` (224x124, (138, 120); attack 10 strike 3, feast 12 strikes
  3/5/7, web 12 strike 5, cast 12) and `knight` (208x124, (126, 120); attack 10 strike 4, double 10 strikes 3/6, command
  12 strike 4 with `blades: true`, cast 12); all with idle 24, hurt 7 and death 17. The `boss`/`elite` keys, the move maps
  and the knight's `blade` (`knight_blade.png`, 52 px, 16 rotations) are kept; the game still times the knight's
  `command` volleys itself (`BladeFirst`/`BladeGap`/`BladeFlight`). The exporter now copies every event key, not only
  `strikes`. Styles points from `--styles`, `ShadowW` about 7 times the page's shadow radius; palettes and particles kept.
* Floor-1 expansion normals and minions on the kit (27-11-2026), from the test poses already shown: `rat`, `larva`,
  `viper` and `ooze_small` (128x100; attack 10 strike 4, cast 12, hurt 7, death 17 and `spawn` 10: the minion comes up
  out of the floor, cut by the floor line, and ends on idle frame 0), `ooze` (160x108; attack 10 strike 4, cast 12,
  terminal `split` 14 strike 7: a waist pinches it in two, the frame where the lobes part is marked `apart` and skips the
  one-mass check, it ends empty), `beetle` (144x108; attack 10/4, ram 12/6, cast 12), `bonehog` (144x108; attack 10/4,
  quills 10 strikes 3/5/7, cast 12), `broodmother` (160x108; attack 10/4, lay 12/6, cast 12), `crow` (144x108; attack 11
  strikes 4/6, gouge 10/5, cast 12) and `toad` (160x108; attack 10/4, tongue 10/4, swallow 12, cast 12). Move maps
  kept; Styles points from `--styles` and `ShadowW` about 7 times the page's shadow radius. kit.js adds `arcs`, `bite`,
  `drops` and `hole`.
* Floor-1 elites and bosses on the kit (27-11-2026): `ratking` (208x120, anchor (124, 116); attack 10/4, tail 12 strikes
  4/6/8 with the tail knot written per frame (`whip`), call 12/6, cast 12), `colossus` (208x120, (120, 116); attack 10/4,
  hammer 14/8, stoke 12, stun 12, cast 12), `duelist` (208x120, (128, 116); attack 10/4, flurry 10 strikes 3/6, fleche 12/6,
  cast 12), `inquisitor` (224x124, (132, 120); attack 12 strikes 3/5/7, judgment 12/7, pyre 14/8 with the fire column at the
  hero, confiscate 12, cast 12), `serpent` (224x124, (132, 120); attack 10/4, tail 12 strikes 4/6/8 and constrict 12/6 with
  the tail curve written per frame (`lash`), molt 14, cast 12), `gravedigger` (192x124, (116, 120); attack 10/4, requiem 10
  strikes 3/6, dig 12, cast 12, stun 12) and `mourner` (192x124, (116, 120); attack 10 strikes 3/6, wail 12 strikes 4/7, last
  13/7, cast 12, spawn 12: she rises out of the grave). All with hurt 7 and death 17; `boss`/`elite` keys and move maps kept.
* The whole of floor 2 on the kit (27-11-2026), from test poses shown to the user first: normals and minions `sentinel`
  (160x116; attack 10/4 two-fist slam, burst 11 strikes 4/7, cast 12 ward rune), `zealot` (144x108; attack 10/4, slash 11
  strikes 3/6, cast 12, spawn 10 out of an abyss rift), `shade` (144x108, floats; attack 10/4, rend 11 strikes 3/6, cast 12),
  `leech` (160x108; attack 10/4, drain 12/5, cast 12 clot), `troll` (160x116; attack 11/5 club, claws 11 strikes 3/6, cast 12
  lick wounds), `illusionist` (144x108; attack 10/4 prism beam, flash 10/4, split 11/6 leaving its image behind, cast 12),
  `illusion` (128x100; attack 10/4, cast 12 blink, spawn 10; bands of rows slip as a glitching image), `skeleton` (128x100;
  attack 10/4, bash 10/4 with the shield swung in front, cast 12, spawn 10 clawing out of the floor) and `shard` (128x100,
  floats; attack 10/4, cast 12, spawn 10); elites `paladin` (208x120; attack 11/5, condemn 11 strikes 3/6, fury 12 strikes
  3/6/9, oath 12, cast 12 shield in front), `countess` (208x120; attack 10/4, cuts 11 strikes 3/6, bite 11/5, hunger 12, cast
  12) and `highpriest` (208x120; attack 10/4, flames 11 strikes 4/7, call 11/6, offering 12/7, cast 12 floating); bosses
  `necromancer` (224x124; attack 10/4, harvest 12/7, raise 12/6, dance 12, cast 12 bone wall), `hydra` (240x124; attack 12
  strikes 3/5/7, breath 12/6, submerge 12, grow 12, cast 12) and `mirrorqueen` (224x124; attack 10 strikes 3/6, ray 12/7,
  shatter 12/6, mirror 12, cast 12). All with idle 24, hurt 7 and death 17; clip names, move maps and `boss`/`elite` keys
  kept from the old sheets. `kit.js` `keep()` now seeds on the nearest pixel when the seed falls on a gap or under the floor
  (a figure rising out of it); no finished sheet changed (`export_enemy_art.py --check` passes on every page). The old
  generators (`Tools/GenerateEnemyArt*.py`) skip every enemy with a finished page, so they can no longer overwrite those
  sheets. `EnemyAnimator.Styles` points and `ShadowW` come from `--styles`; `HtmlEnemyArtTests` has the 15 new specs (50
  enemies). The Unity tests were not run for this change (user rule 2026-11-27: only when asked).
* The whole of floor 3 on the kit (28-11-2026), from test poses made first (the user asked to always finish them without
  waiting): normals and minions `bannerman` (144x112; attack 10/4 pole brought down like a lance, charge 11 strikes 3/6,
  cast 12 the banner raised; the cloth is sampled with its wave per frame and the pole slides through the fist), `barbarian`
  (160x116; attack 10/5, whirl 12 strikes 3/6/9 with the axe swung behind the back, `axeBack`, cast 12 war cry), `voidmage`
  (144x108; attack 10/5 the orb thrown, drain 11/5, cast 12 hexagon ward), `frosthunter` (144x108; attack 11/5, volley 12
  strikes 3/6/9, the crossbow's string and bolt per frame, cast 12 crouched in snow), `frostwisp` (128x100, floats; attack
  10/4, icicles 11 strikes 3/6, cast 12), `tinkerer` (144x104; attack 10/4, spark 10/5, build 12/7, cast 12 the backpack gear
  spun up), `automaton` (128x100; attack 10/4, cast 12 wind-up, spawn 10 assembled in a flash), `squire` (128x100; attack
  10/4, cast 12 shield up, spawn 10 running in) and `phylactery` (128x100, floats; attack 10/5, beat 11, cast 12, spawn 10 out
  of an ice crack, the glass cracks in the death); elites `commander` (208x120; attack 11/5, lance 12/6, call 12, bugle 12
  with the rapier sheathed, cast 12), `wendigo` (208x124; attack 11/5 bite, claws 12 strikes 3/6, howl 12, hunger 12, cast
  12) and `chronomancer` (208x120; attack 11/5, paradox 12 strikes 3/6/9, future 12/7, rewind 12, cast 12); bosses
  `lichking` (224x128; attack 11/6, blizzard 12 strikes 4/6/8, touch 11/5, rite 12, cast 12), `clockmaker` (224x128; attack
  12 strikes 4/7, chime 14 strikes 3/5/7/9/11, stop 12, build 12/7, cast 12; it topples on its face in the death) and
  `frostdragon` (240x128; attack 11/5, breath 13 strikes 4/6/8, tail 12/6, fury 12, cast 12 wings folded; the wings ride on
  the chest of each frame). All with idle 24, hurt 7 and death 17; clip names, move maps and `boss`/`elite` keys kept from
  the old sheets. No enemy has an old sheet any more; `HtmlEnemyArtTests` has the 15 new specs (65 enemies). The Unity tests
  were not run for this change (user rule 2026-11-27: only when asked).
* Tests: `WraithArtTests` (EditMode, 7) and `HtmlEnemyArtTests` (EditMode, one case per redrawn enemy: sheet, clips,
  timing, strikes, moves, cells, halo, actions, boss/elite keys and the knight's blades; 35 enemies, 210 cases; 50
  enemies and 300 cases with floor 2; 65 enemies and 390 cases with floor 3). `SheetsWithoutAHaloDrawNoLight` now picks any sheet
  not redrawn yet. EditMode 700/700 and PlayMode 36/36 in batch mode (27-11-2026, after the whole floor-1 expansion; the portrait check accepts 16 px tall minions).
* Fix found by the PlayMode run: `CardWidget`'s static card-face cache and `HeroSheet`'s fade layer kept render targets
  made by an earlier backend; in a new boot their ids named other textures (`InvalidCastException` in
  `UnityRenderBackend.EndFrame`). Both now forget their surfaces when the canvas has a different backend.

## Contact shadows (beyond the original)

* Heroes and enemies stand on a pixel-art contact shadow (`Presentation/Fx/GroundShadow.cs`, 2026-10-31): a flat
  dithered ellipse in three tones of a cold near-black, in art pixels (x2 in combat), centred on the line the soles stand
  on. The original's shadows (`HeroFx.Shadow`, the enemy animator's concentric ellipses) peaked at alpha ~40 and the
  menu's was a fixed ellipse 18 px above the feet; the dungeon floors are almost black where the figures stand, so they
  looked like floating.
* Hero sheets carry `ground` metadata (`export_hero_art.ground`: per frame, the centre and width of the figure's last
  four rows of silhouette, native px, plus the ground line y = 94). `HeroSheets.GroundAt` / `DrawShadow` put the shadow
  under the feet of the current frame, mirrored with the sprite, `ShadowMargin` (26 px) wider than the feet, over a faint
  cold floor light (`GroundShadow.FloorLight`, additive). Used by the combat hero and `Looks.Hero(shadow: true)` (main
  menu). The exporter now keeps PNGs whose pixels did not change, so re-exporting only touches the JSON.
* `EnemyAnimator` draws its coloured floor glow first and the shadow on top (`ShadowW` x 0.8 wide). Enemy HP bars and
  statuses go `EntityWidget.EnemyHudDrop` (10 px) lower (`DrawEnemy(hudDrop:)`; the element preview bubble follows), so
  the feet no longer stand on the bar and the shadow shows, the same gap as the hero's. Tests: `GroundShadowTests`.

## Floor map (beyond the original)

* The map is no longer the original's flat coloured boxes on a grid (user, 2026-10-31: it did not fit the art).
  `Presentation/Map/MapArt.cs` builds the plan of the crypt seen from above (`MapPlan`: per art pixel rock / floor /
  corridor / stairs / hall / rug, the room that owns it, the north-wall faces) and paints it in the art style
  (`MapArt.FloorPlan`). `MapScene` draws it x2 inside a kit panel, cached per layout (`MapPlan.Signature` keys the
  `Art.Procedural` textures, so a floor is painted once), then per room its fog (`MapArt.Fog`, rooms out of reach) or
  its rune circle (`MapArt.RuneRing`, rooms you can enter), additive lights (cyan pulse, crimson boss hall, lit torches
  in the rooms you went through), the room icons and a "you are here" gem (`Map/MapIcons.cs`, atlas and halo from
  `Tools/VfxLab/map_icons.py`), a legend of the floor's room kinds whose rows explain them (since 2026-12-27; before, a
  tooltip per room). Cells are 40-72 px, multiples of 8; the plan fits 680x614 under the header for every grid up to 12x8.
* Hover and clicks use the chambers' rects; only reachable rooms take a click (`SelectedNode`, unchanged).
  `MapScene.Labels` now reads "Élite", "Jefe", "Gachapón" (nothing else used it); `FillAvail` is gone. Tests:
  `MapArtTests` (EditMode).

## Animated card illustrations (beyond the original)

* The rogue's basic cards (Puñalada, Esquiva, Finta) show the animated illustrations of the VFX Lab
  in the normal card frame. `Tools/VfxLab/export_game_card_art.py` bakes them into
  `Resources/Game/Cards/Anim`: a 6x4 grid of lit colour frames (x2, 176x128, 2 px edge gutter
  against bilinear bleed), a native-size halo sheet (blurred emissive, the stand-in for bloom)
  and `anim.json` (fps, grid, still frame, twinkle colours). `--check` verifies them.
* `CardArtAnimations.For(art, id)` (Presentation/Cards/CardArtAnimation.cs) loads that metadata
  once per `Art` (`Art.ReadText`); the sheet and halo of a card load when it is first drawn (2026-12-22: all 370 textures,
  533 MB, used to load in one frame with the first card shown). `MapScene.Update` calls `CardArtAnimations.PreloadNext`,
  which loads one missing texture of the deck per frame, so a fight opens with its hand ready. `CardWidget.Draw`/`DrawAt` compose a *hollow* face (a
  `FaceKey.Hollow` variant whose art window is left transparent) and draw, before it and inside
  the same tilt transform, the current frame, the additive halo and a few deterministic
  twinkles and motes; the opaque frame hides the window margin, so nothing is clipped. Cached
  faces used directly (deal flight, pack reveal, power bar, burn) show the still frame.
* The clock is `GameContext.Time` plus a phase from the card id (FNV-1a), so copies animate in
  step and cards rebuilt every frame (upgrade previews) never jump. Additive light ignores the
  canvas alpha and tint, so it is scaled by `Canvas.Alpha` and dimmed for unplayable cards.
* The mage's basic cards (Proyectil Arcano, Égida, Chispa Ígnea) are animated the same way since 2026-10-30,
  drawn by `Tools/VfxLab/mage_art.py` (the spell itself, no character; fire ramp for Chispa Ígnea) and listed in
  the same exporter; `MageCardArtTests` (PlayMode) captures the mage's deck and hand.
* The warrior's basic cards (Espadazo, Bloqueo, Guardia Férrea) followed on 2026-10-31, drawn by
  `Tools/VfxLab/warrior_art.py` (her runed longsword and crimson heater shield, no character); `WarriorCardArtTests`
  (PlayMode) captures her deck and hand. `docs/card-art.md` (generated by `Tools/VfxLab/card_art_status.py`, `--check`)
  lists every card and whether it is animated yet.
* Ten of the rogue's common loot cards followed on 2026-11-03 (Pinchazo, Tajo Veloz, Lanzar la Daga, Lluvia de Dagas,
  Cuchillada Errante, Marcar Objetivo, Abrir la Guardia, Corte y Guardia, Afilar, Carterista), drawn by
  `Tools/VfxLab/rogue_pool_art.py` (her runed daggers and what they touch, no character); `RogueLootCardArtTests`
  (PlayMode) adds them to a rogue deck and captures the deck viewer and a hand (`TestResults/rogue-loot-*.png`).
* Ten more the same day, drawn by `Tools/VfxLab/rogue_pool_art_2.py`: the five commons left that read without a
  character (Chatarra, Deshacerse, Finta Doble, Quiebro, Tirar y Cortar) and five uncommons (Hoja Envenenada, Veneno,
  Muro de Humo, Contraataque, Golpe de Gracia). The rogue has 23 of 66 cards animated; `docs/card-art.md` keeps the
  list. Paso Atrás and Rodar (commons) are left for later: they need her figure.
* A third ten followed, all uncommons, drawn by `Tools/VfxLab/rogue_pool_art_3.py`: Corte Rápido, Tajo, Puñalada
  Trapera, Golpe Desesperado, Instinto, Juego de Manos, Manto Raído, Reflejos, Escudo Reactivo and Guardia Evasiva
  (33 of 66 rogue cards animated; Agilidad, Señuelo and Sombra Esquiva are the uncommons left). With 39 animated cards
  two ids landed on the same phase (997 steps), so `CardArtAnimation.Phase` now uses 1000003 steps: all 178 cards of
  the game get distinct phases (`PhasesComeFromTheIdAndDiffer`).
* A fourth ten, drawn by `Tools/VfxLab/rogue_pool_art_4.py`: the three uncommons left (Agilidad, Señuelo, Sombra
  Esquiva) and seven rares (Capa de Sombras, Corte Afortunado, Hoja Única, Ráfaga de Cortes, Tirar los Dados,
  Torbellino, Dagas Ocultas). 43 of 66 rogue cards animated, 49 of 178 in all; left for her: Paso Atrás and Rodar
  (need her figure), and the rares Rebuscar and Vaciar Bolsillos, then the epics and legendaries. Tirar los Dados is the
  first card whose static faces use a frame other than 0 (`still` 16 in `anim.json`: the die showing 3 and the mana).
  `CardArtAnimationTests.FortyRogueLootCardsAreAnimated` now allows rares; `RogueLootCardArtTests` (PlayMode) adds the
  ten to the deck and takes one more scrolled capture (`rogue-loot-deck-scrolled-last`).
* The rest of her cards followed the same evening, 23 in two modules: `Tools/VfxLab/rogue_pool_art_5.py` (Paso Atrás and
  Rodar drawn with her boots, no figure; Rebuscar, Vaciar Bolsillos and eight epics) and `rogue_pool_art_6.py` (the last
  two epics and the nine legendaries). All 66 rogue cards are animated now (72 of 178 cards). Static faces of Astucia,
  Lluvia de Golpes, Tormenta de Acero and Tormenta de Veneno use a later `still` frame (8, 5, 6, 12) because frame 0 is
  their quiet start. `CardArtAnimationTests.EveryRogueCardIsAnimated` checks every rogue card (loot from
  `RunContent.Cards` plus her starter deck); `RogueLootCardArtTests` (PlayMode) puts the 63 loot cards in her deck and
  takes three more scrolled captures (`rogue-loot-deck-scrolled-rares-1..3`).
* All 47 warrior loot cards followed on 2026-11-08, in four modules by rarity: `Tools/VfxLab/warrior_pool_art.py`
  (the 9 commons and the warrior's shared vocabulary), `warrior_pool_art_2.py` (10 uncommons), `warrior_pool_art_3.py`
  (14 rares) and `warrior_pool_art_4.py` (6 epics, 8 legendaries). No figure: her sword and shield plus the rest of her
  kit drawn as single silhouettes (greataxe, war horn, gauntlet, her empty helm on a post, her cuirass on a stand, war
  hammer, an iron pact tablet) and her life as a crystal heart. One picture per mechanic on every card: losing HP = a drop
  of her blood falling from above; Furia = that blood on the weapon (crimson runes and aura); Aguante = her existing block
  as a faint blue outline plus a gold pulse from the shield's gem; Fuerza = rising crimson chevrons; healing = green
  crosses and the heart filling; block = the game's blue diamond ward; draw = a card flipping up; mana = the blue crystal.
  All 50 warrior cards are animated (119 of 178 cards). Enemy sigils turn a whole number of times per loop
  (`warrior_pool_art.foe_sigil`). `CardArtAnimationTests` gains `WarriorLoot`, `EveryWarriorCardIsAnimated`,
  `TheWarriorLootCardsAreAnimated` and `TheWarriorLootCardsAreDrawnBehindAHollowFaceToo` (fresh face costs 124..170);
  `WarriorLootCardArtTests` (PlayMode, captures `TestResults/warrior-loot-*.png`) compiles and has not been run yet
  (it takes captures).
* The last 59 cards followed on 2026-11-27, so all 178 cards are animated. The 42 mage loot cards are in four modules by
  rarity: `Tools/VfxLab/mage_pool_art.py` (12 commons plus the mage's shared vocabulary), `mage_pool_art_2.py`
  (9 uncommons), `mage_pool_art_3.py` (11 rares) and `mage_pool_art_4.py` (10 epics and legendaries). There is no figure;
  each picture is the spell. One picture per mechanic: an element stack is its glyph over the enemy sigil in the game's
  element inks (flame, drop, faceted stone, swirl), a reaction pulls two glyphs together and bursts in `REACTION_INK`
  pink, Vacío drains her row of mana crystals and wakes a violet ring round it, and three sigils mean all enemies. The
  13 neutral cards are in `neutral_art.py` and the status cards and the token (Daga Oculta, Espora, Herida, Moho) in
  `status_art.py`: one object or gesture each (buckler, wrapped fist, crystal ball, mace, tower shield, boot, rising
  wall, stone egg, toadstool, wounded card, mould on a mana crystal). `CardArtAnimationTests` gains `MageLoot`,
  `Neutral` and `Status`, `EveryMageCardIsAnimated`, `EveryNeutralCardIsAnimated` (it also checks that every card of
  `RunContent.Cards` is animated), `TheStatusCardsAndTheTokenAreAnimated` and
  `TheMageLootNeutralAndStatusCardsAreDrawnBehindAHollowFaceToo` (fresh face costs 171..229). The old "not animated
  yet" checks are gone: `CardsWithoutASheetAreUnchanged` draws a made-up card with no sheet. EditMode 704/704 and
  PlayMode 36/36 in batch mode. `export_game_card_art.py --check` reports 3 pixel-drifted sheets that predate this
  change (`r_capa_de_sombras`, its halo, `r_maestra_de_dagas`: 8 pixels each); they were left as committed.
* Cards without an entry would keep `Cards/Art` (unchanged, `GenerateCardArt.py --check` still passes); since
  2026-11-27 every card has one.

## Gachapón sounds (beyond the original)

(Since 2026-11-30 the clips are made with PixelLab, see "Sound effects made with PixelLab"; the cues, their order and
timing below are unchanged.)
The original machine borrowed sounds from other screens (the menu tick for the crank and
the capsule rocking, the card swish for the KA-CHUNK and the bounces, the pack tear for
the capsule, confirm/cancel for keeping and declining). Now every beat has its own cue,
synthesized by `Tools/GenerateGachaAudio.py` (stdlib only, deterministic; `--check`
verifies the files, `--preview DIR` mixes whole pulls at the scene's timing) into
`Resources/Game/Audio/gacha_*.wav` with the same import settings as the other effects.
Levels are set by loudness against the existing effects (nav −34 dB … win −21 dB).

Second pass (user: "brillante tipo gacha", more addictive): FM bells, glockenspiel bars,
a Freeverb-style hall, risers and a 50 ms hush before the KA-CHUNK, and celebrations that
grow with the rarity (Común ding-ding → Legendaria timpani roll, brass short-short-long,
choir, bell chord and a 2 s shower of coins and sparkles; −24 dB → −18 dB). Notes are
"open" (D E G A B, no third) so they shine over the D minor theme; only the Legendaria
resolves to D major. The crank bell climbs D E G A B D with the ticks, the capsule rocks
climb D E G A D'.

| Moment (`GachaScene`) | Cue (variants) | Notes |
|---|---|---|
| Pay (`StartPull`) | `gacha_coin_toss` (3) | flick + spinning coin ring; replaces `purchase` |
| Coin in the slot | `gacha_coin_slot` (3) | clink, rattle down inside, landing, bulbs chime |
| Crank starts | `gacha_churn` (2) | tumbling capsules + riser, exactly as long as the crank until the KA-CHUNK; `Advance` stops it with a 40 ms fade |
| 12 crank ticks | `gacha_crank` (6, by step) | ratchet tooth, pitch climbs 7.5 semitones over the turn |
| Electric arcs | `gacha_zap` (3) | garnish: normal voice limit, 110 ms apart, small arcs at 55 % gain |
| Épica+ tease | `gacha_tease` (2) | reverse swell sucked into the glass |
| KA-CHUNK | `gacha_thunk` (3) | latch + heavy drop |
| Out of the chute | `gacha_pop` (3) | flap opens, capsule plops, flap swings back |
| Two bounces | `gacha_bounce` (2, by bounce) | hollow plastic, something rattles inside; the second is higher and softer |
| Hop to the stage | `gacha_hop` (2) | whoosh; with a sparkle run from Poco común |
| Capsule rocks (once per tier) | `gacha_wobble` (5, by rock) | two knocks + a chime D5 E5 F5 G5 A5: the rarer, the higher it climbs |
| Capsule opens | `gacha_open` (3) + `gacha_tier` (5, by rarity) | snap and sparkles, then one stinger per rarity (Legendaria ends on a D major bloom with confetti) |
| Golden relic | `gacha_golden` (1) | shimmering ring after the reveal |
| Quedármela / lands in the counter | `gacha_keep` (3) / `gacha_stash` (3) | rising swoosh, then click-into-place + ding |
| Rechazar | `gacha_dust` (3) | soft crumble, not a failure buzz |
| Hover a button you can press | `nav` | like the shop; silent during the show |

`SoundPlayer` gained ordered variants (`StepVariant`), per-cue gain, `Stop` (new
`IAudioBackend.Stop`; `UnityAudio` fades the voice out in `Tick`), a single effect list
(`SoundPlayer.Effects`, loaded by `UnityAudio` up to the first missing variant), and up to
`GachaVoices` = 6 voices for the show (everything else keeps the original limit of 3).
Pending important cues keep their variant (`gacha_tier`, `gacha_stash` wait for a voice).
## Combat feedback on screen (beyond the original, 2026-11-29)
User: it was not clear who did what to whom: powers on yourself, enemy blows, skills on yourself or on the enemies; a fused
power with an attack seemed to hit the hero. The rules were right (a probe over all 3 498 power + card fusions: their attack
parts only ever hit enemies and their block always goes to the hero; the only HP a hero loses is what her own cards say,
e.g. Sangre Hirviente's 2 per turn or "pierdes 3 de vida"), but nothing on screen said it. `Presentation/Fx/CombatFx.cs` now
draws, each on the frame it belongs to (like `SoundCues`):
* **Her blows and spells:** a bolt from her blade (strike frame) or her hand (the cast's release, then 0.24 s of flight) to each
  enemy it touches, then a crescent slash in her colour (warrior warm, rogue violet, mage cyan), a ring of light for a spell
  or a curse, a blue spark when the enemy's block took it all. Skills that only give statuses (Veneno, Débil, elements) throw
  a bolt too, and arrows sink round the enemy when its labels show.
* **On herself:** a shield emblem rises in front of her when she gains block; arrows rise round her (gold) for a buff, sink
  (violet) for a curse; a power puts a rune circle and a column of light at her feet with "Poder: <name>".
* **Enemy blows:** a red streak from the attacker to her on its strike time; if her shield holds it flashes with a clang and
  "¡Bloqueado!", the blow that breaks it splits it in two halves that fall away; a wound slashes her, pulses the screen's
  edges red and shakes it (4–8 px by weight). Curses fly as a violet streak.
* **Start of her turn:** after the enemies, the poison (green, "Veneno") and her own powers' costs ("Coste: <power>", never
  shown as an enemy's blow), then each fused power's part: a pink bolt from its badge with its name, the hit, its sound and
  the HP on the enemy's bar held until it lands (`heldLoss`), block from a skill part as her shield. The end-turn button waits
  for them. Domain additions for this: `CombatState.TurnStartPoison`, `TurnStartSelfLoss` and `FusionStrike.BlockGained`.
* **Numbers** (`FxLayer`): ink-outlined, size 24 (32 from 30), one frame bigger then a hop; warm white for damage dealt, red for
  damage taken, blue with the shield icon for block; multi-hit numbers 38 px apart; every floating label has an ink outline.
## Combat feedback audio (beyond the original, 2026-11-28)
(Since 2026-11-30 the clips are made with PixelLab, see "Sound effects made with PixelLab"; the cues, weights and
scheduling below are unchanged.)
User: the combat feedback sounds were "no del todo bueno". The original's combat cues are soft felt-and-wood taps (a blow,
a wound and a shield all read as the same muffled knock), and they played when the card resolved: the blow's sound came
a third of a second before the hero's strike frame showed it, the enemy turn played one wound sound at the start for
every blow, and a blow your shield stopped made no sound at all.
* `Tools/GenerateFeedbackAudio.py` (stdlib only, deterministic, reuses `GenerateGachaAudio.py`'s synth kit and mastering;
  `--check`, `--preview DIR`) rewrites `card`, `attack`, `hit`, `block`, `death`, `end_turn` (their `.meta` and GUIDs kept)
  and adds `guard_hit`, `guard_break`, `enemy_guard`, `buff`, `debuff`, `reaction`, `upgrade_cast`, `upgrade`,
  `fusion_swirl`, `fusion`. Every cue starts on its impact. What you deal is bright (crack, blade edge, thump, crunch);
  what you take is darker and meatier with a short sour sting; shields are metal (a clang when it holds, a shatter when it
  breaks); buffs, reactions, upgrades and fusions are short stingers in D with open fifths, like the gachapón.
* `attack` and `hit` have three weights with two takes each (6 clips, variant 2 × weight + take; `SoundPlayer.PlayWeighted`,
  `WeightVariant`): `BlowWeight` is light, medium from 12 HP or a fifth of the target's max HP, heavy from 30 or 40 %.
  Heavier blows are lower, longer and up to 3 dB louder, with a sub boom and a little room.
* `SoundCues` (`Presentation/Core`) schedules sounds on the combat scene's own clock, so they pause and go with it.
  `CombatScene` plays each blow on the frame its flash shows: the hero's blows on her strike frame, kills on the blow,
  every enemy blow on its strike time (clang if the shield held, shatter on the blow that breaks it, then the wound by its
  weight), Pinchos/Réplica/Rencor/poison/Congelación when their numbers show, a dull `enemy_guard` when a card's blow only
  takes an enemy's block, `reaction` on the clash of El Mago's reactions, `buff` when a card gives the hero a buff and
  `debuff` when an enemy curses her. Combat cues may use `CombatVoices` = 5 voices (menus keep 3).

## Gachapón interface (beyond the original, 2026-11-03)

User: the relic name spilled out of its box, the buttons did not look like the game, the odds table read poorly and some
texts got lost over the rays and the room. `GachaScene` now draws its whole interface with the HUD kit and outlined text;
the machine, capsules, show timing, sounds, rules and hit areas of the pull buttons are unchanged.

* **Every label is outlined** in ink one font pixel thick (`Text`, 2 px on the ×2 faces), so nothing is lost over the
  rays, the glass or the window.
* **Top bar:** bold pink "Gachapón" with a drop shadow, the rule on a crimson ribbon, and an iron plate with the bag and
  the number of relics left of the pause buttons (`RelicCounter`, where kept relics fly; the number ticks up and the plate
  flashes in the tier colour when the relic lands).
* **Pull cards** (`PullButton(kind)`, same rects for clicks): iron panel (violet with twinkling stars for the stellar one),
  the machine's capsule (silver / gold), name + key cap, note, and the price *is* the button: bronze (normal) or gold
  (stellar) kit button with the coin icon and "405 oro". Short of gold: grey button with "faltan N" in red. Free: "¡Gratis!".
  Big prices shrink (`PriceLine`: drop "oro", then the small face) and never leave the button (`PriceRoom`). Hover lifts the
  card and draws a 2 px gold frame; during the show the cards sink into the dark instead of turning see-through.
* **Odds panel** (`OddsBox`): iron panel, gold title, clover + "Suerte N ▲", one row per rarity with a small code-drawn
  capsule in the machine's tier colours (`gacha.json` `tier_colors` / `tier_light`), the name in its colour, and per
  column the percentage over a 60×8 pixel bar (ink frame, dark track, fill with a light top row); 0 shows a dim "0%",
  luck raises show a green ▲; "Tiradas hechas: N · precio ×1.5" in the footer.
* **Reveal panel** (`RevealLayout(relic, duplicate)` → `RevealCard`): opaque iron panel sized to the name (348–412 px,
  always clear of the machine and the right column), tier-tinted header with the name in the chunky face, tags for rarity
  (with its capsule), chroma ("Dorada · efectos ×2") and "¡Repetida!", then the description wrapped to at most four lines.
  Golden/diamond relics keep their halo and get a pulsing frame with stars *on the frame* (the old sheen and twinkles
  crossed the text). Buttons: gold "Quedármela" + Enter, bronze "Rechazar" + R, "No se devuelve el oro" under it.
* "Haz clic para abrir" + Espacio key cap and the "¡No tienes oro suficiente!" plate are outlined too; `Salir` is a bronze
  kit button.
* Tests: `GachaLayoutTests` (EditMode, 14): every relic × chroma × repeat fits its panel (whole name in the chunky face,
  every word, ≤ 4 lines, clear of the machine, the column and the bottom), the room's boxes never overlap, prices from 0
  to `int.MaxValue` fit their button, every phase of 24 pulls draws (null renderer) and a hero without gold sees what is
  missing. Unity: EditMode 348/348. The README capture was re-rendered with the offline renderer.

## Event interface (beyond the original, 2026-11-04)

User: the event screen looked odd and out of place, its buttons had no real design and some texts could not be read
(flat background, plain rectangles, dim 12-px lines and a story that could run into the result line). `EventScene`
now draws the room with the game's look; the event rules, the domain session and the scene manager are unchanged
(only `EventSession.LastChoice` / `LastSucceeded` / `LastEffect`, read-only, were added so the result can say how it went).

* **Room:** the dungeon backdrop (torches, rain) under a dark violet focus and vignette; a title band with the event's
  name in the bold face (lilac, drop shadow, violet glow) and a crimson ribbon "Suceso épico · Piso N". Every label is
  outlined in ink like the gachapón.
* **Plate (left):** iron panel with a code-drawn arch (`EventPortal`, native pixels ×2, `docs/art-style.md` rules: stone
  ramps lit from the upper left, bevelled voussoirs and courses, one ink outline, Bayer-dithered violet opening, rim light
  on the inner edge and the steps, keystone gem in the event's rarity colour; paint + light layers). The "?" rune of the
  map's event room floats in the opening; motes rise and four-point stars twinkle. Under it: the rarity tag and, for
  multi-stage events / story chapters, "Parte N de M" / "Continúa una historia". Épico and Legendario plates get a pulsing
  frame. It stands in until each event has its own illustration (still pending in `docs/events.md`).
* **Story (right):** iron panel, 16-px cream text wrapped to the column; after a step of a multi-stage event, what that
  step settled is shown above the story in gold with the scroll icon.
* **Choice cards** (`Layout().Choices`, `ChoiceRect(i)`): iron panel per choice with its key cap, the label in the bold
  face and the price on the right as a red chip (coin / blood drop + "−20 oro", "−5 vida", "−3 vida máx."). Under it,
  chips with icons for what it gives (green: oro, vida, vida máx., suerte, carta nueva; blue "Mejora Espadazo"; orange
  "Pierdes Puñalada"; gold "Reliquia: …"; violet "Continúa" / "Sigue la historia"), and for risky choices an amber
  "65 % de éxito" chip plus "Si falla:" and its chips. Exits are a short card with gold chevrons. Hover / focus lifts the
  card, tints it violet with a violet edge and a 2-px gold frame; the focus starts on the first choice you can take.
  Blocked choices are dimmed and say why in red ("Te faltan 55 de oro."); trying one shakes the card, plays the error
  sound and shows the reason in a plate. Hovering a card chip shows the card (and its upgrade, before → after); hovering
  a relic chip shows the relic tooltip (without the owned-relic "Estado" line).
* **Result:** a panel with the chosen option as title, "¡Éxito!" / "Ha fallado" for risky choices, the outcome text and
  chips for what actually changed (gold, life, max life, luck from a before/after snapshot, so interest and healing caps
  show the real numbers; "Mejorada: …", "Eliminada: …", "Nueva carta: …", "Reliquia: …" with hover previews; "La historia
  continuará"), sparks in the colours of what changed, and a gold "Continuar" button + Enter.
* **Footer:** hero plate with the life bar (the focused choice's life price blinks on it, "−7") and luck; key caps
  "1-3 Elegir · Enter Confirmar". Panels appear with a short rise and fade, choice cards one after another.
* Layout: plate and column are centred between the title band and the footer; a column shorter than the plate sits in its
  middle. Everything comes from `Layout()` (cached per state), shared by drawing, clicks and tests.
* Tests: `EventLayoutTests` (EditMode, 13): every stage of the 150 events (166, reached through their real choices) fits
  its boxes (whole title clear of the pause buttons and the gold counter, every word of the story, cards in the column
  and in order, label clear of the price, chips inside their card and not overlapping); a poor, hurt hero sees why each
  blocked choice is blocked and can always leave; every result fits its panel, keeps every word and lists the real gold /
  life change; every phase draws with hover and previews; clicks, Continue, keys, a blocked choice that changes nothing,
  multi-stage "previous" text, chip texts, huge amounts. `EventFlowTests` (PlayMode) clicks the cards through
  `ChoiceRect`. The README capture was rendered with the offline renderer.

## Shop interface (beyond the original, 2026-11-04)

(The relics left for the room of the machine and the shop has cards and packs since 2026-12-26: «Two rooms that sell…». The room, the stall and El Mercader are the ones described here.)

User: improve the shop's interface (after the event room). `ShopScene` now draws the room with the game's look; stock,
prices (Máscara del Ladrón, Tarjeta de Socio, Vale de Descuento), purchases, telemetry and the scene manager's pack flow
are unchanged, except that a bought pack first rises for `PackRiseT` (0.5 s) before `SelectedPack` is set and the pack
opens (the shop takes no clicks meanwhile, `Busy`).

* **Room:** the dungeon backdrop under a warm focus and vignette; title band with "Tienda del Viajero" in the bold face
  (gold, drop shadow, warm glow) and the crimson ribbon "Cada objeto se vende una sola vez"; the relic counter plate left of
  the pause buttons (`RelicCounter`, as in the gachapón).
* **Stall** (`ShopStall`, code-drawn in native pixels ×2 with the `docs/art-style.md` rules): a crimson and bone striped
  awning on a wooden rod with scallops and a gold hem, two oak shelves (lit top face, grain, nails, iron brackets) the
  offer cards stand on, and the velvet cushion the relics rest on.
* **Offer cards** (`RelicRect(i)` / `PackRect(i)`, `RelicView(i)` / `PackView(i)` → `OfferView`): iron panel; the relic
  floats on its cushion in a niche lit in its rarity colour (golden relics: sheen inside the niche only), or the pack art;
  the name in the bold face; tags with a gem for the rarity, the pack theme (Ataque / Defensa / Magia / Épico) and the
  chroma ("Dorada ×2", "Dorado"); the price *is* the kit button (bronze, gold for golden offers) with the coin and "150 oro"
  in the chunky face; under a dotted rule the rule text colour-coded with the glossary (`RichText`), or for packs "Abre 5
  cartas de ataque y te quedas con N." (`PackPicks`: golden 2, Bolsa sin Fondo 3). Short of gold: grey button with "faltan
  N" in red; discounts show the old price struck through; free: "¡Gratis!" (`PriceLine`, never leaves the button). Hover
  lifts the card with a 2-px gold frame; golden offers keep their halo and get a pulsing frame with stars on the frame.
* **Buying:** coins burst from the button; a relic flies from its niche to the relic counter (`FlyT`, the number ticks up and
  the plate flashes); a pack rises to the middle of the screen, growing in its theme's light, then opens. Sold offers dim
  with a crimson "¡Vendido!" ribbon where the price was; refusals shake the card and show the reason in a plate.
* Footer: the luck badge (unchanged) and a bronze "Salir" kit button.
* **El Mercader** (user, same day: "agrégale un vendedor que diga cosas aleatoriamente al comprar o al hacer cosas"):
  the shopkeeper stands left of the stall (`MerchantX`, `MerchantGround`; the stall moved right: cards 312 px from x 272).
  Drawn by code with the mandatory character method in `Tools/VfxLab/merchant.html` (one silhouette per frame: huge
  backpack with bedroll and a lantern that glows warm, long patched teal coat, belt and coin pouch, amber scarf over the
  mouth, eyes glowing amber under a wide pilgrim hat with a feather, clasped hands) and exported by
  `Tools/VfxLab/export_merchant_art.py` (Node) to `Resources/Game/Shop/merchant_96.png`, `merchant_halo_96.png`,
  `merchant.json` (rows, anchors: mouth, lantern, top, ground). Warm floor light and contact shadow, the lantern's glow
  flickers.
* **He moves** (user, same day: "anima al vendedor que como que está muy estático"): six animations at 12 fps, one complete
  pose per frame — `idle` (24, loop: breathing, the lantern swinging on its hook, scarf tail, feather and hem in the draught,
  a blink), `talk` (12, loop: the hand opens towards you and beats twice, nods, the scarf moves over the mouth), `greet`
  (14: tips his hat), `thanks` (14: hand on the chest and a bow, the lantern swinging behind), `no` (14: eyes closed,
  shakes his head, wags a finger) and `coins` (24: flips a coin, follows it with his eyes and catches it). Every reaction
  starts and ends on idle frame 0 (the approved pose; the exporter checks it pixel by pixel and also fails when a part of
  the drawing comes loose from the figure). `MerchantPose` decides what plays: each new line starts its reaction once
  (`MerchantSpeech.ReactionOf`: entering → greet, sales and sold out → thanks, refusals and sold offers → no), reactions
  play to their end unless another reaction interrupts, he talks while the line is typed and the talk loop finishes its
  cycle before idle, and after 7–12 idle seconds he flips a coin (a new line interrupts it).
* **He talks** (`MerchantSpeech`, `MerchantLines`, `Presentation/Scenes/ShopMerchant.cs`): a cream paper speech bubble
  with an ink edge and a tail towards his face, typed out at 40 letters/s, held 4.2 s, faded. He greets you, thanks you for
  each purchase (golden offers, the voucher and emptying the shop have their own lines), refuses when you are short ("Te
  faltan N de oro…"), answers clicks on sold offers, sometimes comments on the offer under the mouse (45 %, never within
  5 s of another line, never twice for the same offer in a row) and chats after 12–19 quiet seconds. No line comes back
  while it is one of the last three; lines never name the item with a gendered word.
* Shared helpers moved to `PixelUi`: `InkText` / `InkTextWidth` (outlined labels), `PixelBox`, `Frame2`.
* Tests: `ShopLayoutTests` (EditMode, 19): every relic (156) × chroma fits its card (whole name, tags in one row over the
  price, every word of its rule text, ≤ 4 lines inside the card), every pack × chroma (with and without Bolsa sin Fondo)
  fits and says how many cards you keep, the room's boxes never overlap and the cards stand on the shelves, prices from 0 to
  `int.MaxValue` fit their button (shortfall, old price, "¡Gratis!"), a relic is charged once and flies, a pack rises
  before it opens and blocks other clicks, the scene manager opens it, no gold buys nothing, discounts and the voucher,
  every state draws, and the stall art keeps the style rules. The README capture was re-rendered with the offline renderer.

## Warlock interface (beyond the original, 2026-11-04)

User: "en la UI del brujo hay cosas que no parecen como con el diseño del juego, mejórala y ponle un NPC brujo animado que
interactúe como lo hace el de la tienda, animado y que se entienda, porque hay letras que no se ven tanto". The old screen
was the generic collection viewer (flat panel, thin grey text, flat buttons). `WarlockScene` (now in its own file,
`Presentation/Scenes/WarlockScene.cs`) draws the room with the language of the shop, gachapón and events; the rules are
unchanged (`RunState.UpgradePrice` / `BuyUpgrade`, one upgrade per card). Domain addition: `RunState.UpgradePriceFor(rarity)`
and `UpgradeDiscount` (Martillo del Herrero) for the price list.

* **Room:** the dungeon backdrop under a green focus and vignette; title band "El Brujo" in the bold face (pale green,
  drop shadow, green glow) and the crimson ribbon "Mejora tus cartas a cambio de oro"; the plate "Mejoradas N/M" left of the
  pause buttons (`Counter`, flashes after an upgrade); the gold counter at its usual top-right place (it was bottom right).
* **Price list** (`Tariffs`, `TariffList()`): iron panel "Tarifa por mejora" with one row per rarity (gem, name in its
  colour, coin and price from `UpgradePriceFor`); with the Martillo del Herrero the old price is struck through and a green
  note says it halves them.
* **Deck** (`DeckPanel`, `Viewport`, `Tile(i)` → `TileView`): iron panel "Tu mazo · N cartas" with two whole rows of six
  cards at once (`TileW` 148, `TileH` 240), scrolled with the wheel, the bar (drag or page) and ↑ ↓ PgUp PgDn Home End,
  smoothly. Under each card its price *is* the bronze kit button (coin + "75 oro" in the chunky face, `PriceLine` shrinks
  and never leaves it); short of gold: grey button with the price in red and a light veil on the card; upgraded cards
  get a green "Mejorada" tag instead. Hover lifts the card with a 2-px frame and shows the card tooltip with "Al mejorarla:
  …" and the price. The "Ver mejoras" kit button (or V) shows every card as it will be (gold while on, with "Así quedarán
  al mejorarlas" in the header).
* **Confirmation** (`Confirmation()` → `ConfirmView`): the deck side dims (El Brujo stays visible) and an iron panel opens:
  "Mejorar <carta>", the card now and upgraded side by side at ×1.25 under "Ahora" / "Mejorada" tags with three chevrons
  between them, the changes as big chips with icons (`Upgrades.Changes`: "+3 de daño", "+3 de escudo", "−1 de maná",
  "Roba 1 más", "Mejora especial"), the gold button "Mejorar · coin · 75 oro · Enter" and the bronze "Cancelar · Esc", and
  "Tienes N de oro · no se puede deshacer" or, short of gold, "Te faltan N de oro" in red (the button is grey and shakes).
  Escape, the cancel button or a click outside the panel cancel; clicks on El Brujo's side do not.
* **The upgrade show** (`Phase.Upgrading`, reworked 2026-11-28 with `Presentation/Fx/ForgeFx.cs`): while El Brujo raises
  his staff (`cast`) the old card lifts, trembles and gives off green motes, and six stars circle the veiled new card,
  closing in; on the release frame (`events.cast` in `warlock.json`) the flame bursts and a green bolt with a star head
  arcs over the panel to the new card (`BoltT` 0.30 s, `upgrade_cast`). On impact (`upgrade`): a short panel flash, the card
  pops on a spring (`ForgeFx.Pop`, +13 % at 0.15 s) and jolts, a ring of points races out with a second ring and thrown
  stars, a light sweep crosses the card, each change chip hops and flashes in turn, motes rise and "¡Mejorada!" jumps in;
  the old card dims. After `HoldT` (or a click / Enter once the bolt has landed) the room comes back, the plate counts the
  upgrade and the card glows in the grid. The gold is charged once, when you confirm. The chips and the "Al mejorarla"
  line (`Upgrades.Changes` / `Describe`) add up every unconditional layer, the turn part of a fused power included: a fused
  card keeps each part's base layer, so before this an upgraded Bloqueo / Espadazo only listed the shield.
* **El Brujo** (code-drawn with the mandatory character method, `Tools/VfxLab/warlock.html` +
  `Tools/VfxLab/export_warlock_art.py` (Node) → `Resources/Game/Warlock/warlock_96.png`, `warlock_halo_96.png`,
  `warlock.json`): deep plum hood whose long tip droops back to a little gold bell, shadowed face with green eyes and a
  crooked nose, long bone-white beard with a gold ring, moss-fur mantle and cuffs, plum robe with green runes on the hem,
  rope belt with a glowing vial, curled slippers, and a gnarled staff held by the far hand with a cage of roots round a
  green ghost flame (the green of the map's cauldron icon). Six animations at 12 fps, one complete pose per frame: `idle`
  (24, loop: breathing, the flame flickering and shedding motes, beard, hood tip and hem in the draught, a blink), `talk`
  (12, loop: the palm opens towards you and beats twice, nods, the beard moves), `greet` (14: a little green flame lights
  in his palm and he bows his head), `cast` (18: staff raised and tilted, the other hand reaching out, the flame swells and
  bursts with a ring of runes on frame 8), `no` (14: eyes closed, head shake, wagging finger) and `ponder` (24: strokes his
  beard twice; a spark leaves the flame). Every animation starts and ends on idle frame 0 and no part comes loose
  (checked by the exporter); `feet` in the JSON measure the slippers, not the staff. He stands left of the deck
  (`NpcX` 140, `NpcGround` 642) with green floor light, a contact shadow (and a small one under the staff) and the flame's
  glow, by his **cauldron** (`WarlockCauldron`, code-drawn: iron pot on three legs with rivets and green brew, live green
  flames and bubbles).
* **He talks and reacts** (`WarlockCue`, `WarlockLines`, `WarlockSpeech`, `WarlockPose` in `WarlockNpc.cs`): he greets you
  (greet), comments sometimes on the card under the mouse (normal, rare, already upgraded, too expensive), explains when
  you pick one, shouts a spell when you confirm (cast), refuses when you are short or the card is already upgraded (no),
  answers a cancel, chats after quiet spells, strokes his beard when idle 7–12 s, and says goodbye (greet) when nothing is
  left to upgrade.
* **Shared NPC code** (`Presentation/Scenes/Npc.cs`): `NpcSheet` (was `MerchantSheet`: named anchors and events from the
  JSON), `NpcSpeech<TCue>`, `NpcPose` (fidget clip as a parameter) and `SpeechBubble` (layout + drawing). El Mercader uses
  them unchanged (`MerchantSpeech`, `MerchantPose`, `MerchantSheet.Load`), so both characters behave the same way.
* Tests: `WarlockLayoutTests` (EditMode, 18) — see below. The README capture `docs/screenshots/warlock.png` was rendered
  with the offline renderer.

## Treasure interface (beyond the original, 2026-11-07)

User: "mejora el diseño y la interfaz [de los tesoros] para que encaje con el juego". The old room was a flat colour, plain
rectangles with the relic's name and text (no picture of the relic) and flat "Tomar" / "Omitir" boxes. `TreasureScene`
(now in its own file, `Presentation/Scenes/TreasureScene.cs`) draws the room with the language of the shop, gachapón, events
and El Brujo; the rules are unchanged (`RunState.PickTreasureRelics`, Llave Maestra, and the scene manager acquiring
`ChosenRelic` when the room clears).

* **Room:** the dungeon backdrop under a warm focus and vignette; title band "Sala del Tesoro" in the bold face (gold, drop
  shadow, warm glow) and the crimson ribbon "Una reliquia te espera" / "Elige una de las N reliquias" / "El cofre está
  vacío"; the relic counter plate left of the pause buttons (`RelicCounter`, like the shop and the gachapón).
* **The chest** (`TreasureChest`, code-drawn in native pixels ×2 with the `docs/art-style.md` rules and the look of the map's
  treasure icon): dark oak planks, a domed lid, two gold straps with rivets, a gold rim, a lock plate with its keyhole, iron
  feet. Four complete frames, each one label map with one ink outline: closed, ajar (lid lifted 2 and 5 px, gold light in the
  gap) and open (the lid stands back showing its inner face, lit from below by a heap of coins); the body never moves. Paint
  + light layers; a contact shadow, warm floor light and a soft column of light (`TreasureChest.Beam`) rising to the cards.
* **The show** (`Phase.Intro`): the lock glints, the chest rattles harder, the lid opens in two beats (`OpenAt`) with a
  flash, a burst of coins and sparks; each relic rises out of the chest along an arc with a trail in its rarity colour
  (`RiseT`, `Stagger`) and lands in its card with a burst; its card fades in as it arrives. Warm motes keep rising from the
  open chest. Any click or key only hurries the show to its end (it never takes or skips).
* **Cards** (`Layout()` → `TreasureLayout` with `RelicCardView`s from `RelicCards.Build`, shared with the victory rewards since
  2026-11-08; 360 / 330 / 300 / 262 px wide for 1–4 relics): iron panel; the relic
  at 96 px (×3) floating and bobbing in a niche lit in its rarity colour, with a pool of light under it and four-point stars;
  the name in one size for the whole row (the chunky 20 when every name fits, else bold 16); tags with a gem for the rarity,
  the chroma ("Dorada ×2") and the class ("Solo Pícara") centred in one row; the rule text colour-coded with the glossary
  (`RichText`), centred; every card as tall as the longest text. Golden / diamond relics keep their halo, the sheen in the
  niche and a pulsing frame with stars. With several relics each card has its key cap (1–N); the chosen one gets a pulsing
  gold frame and a bobbing gold arrow, the others step back under a veil, and "Elegida: <name>" sits left of the buttons.
  Hovering a card shows the relic tooltip beside it only when it adds something (glossary terms, a class relic), never the
  "Estado" line of owned relics.
* **Choosing:** click a card or press 1–N / ← → / Tab to pick; "Tomar" (gold kit button, bag icon, Enter) takes the chosen
  relic: it flies to the relic counter (`FlyT`, the number ticks up and the plate flashes) while the others sink back into
  the chest and the lid closes; "Omitir" (bronze, O) leaves them all. A click or Enter while leaving ends the room at once.
  An empty chest (no relic left in the pool) says so and only offers "Continuar".
* **Pico de Minero / Ganzúa:** the gold they added when the room was entered (`RunState.EnterRoomRelics`) shows in a plate
  beside the chest ("+45 oro", the relics' names).
* Sounds reuse the gachapón cues that fit: `gacha_open` when the lid opens, `gacha_tier` (best rarity) when the first relic
  lands, `gacha_golden` for golden offers, `gacha_keep` / `gacha_stash` for taking, `gacha_thunk` when the lid closes,
  `cancel` for skipping, `nav` for hover and picking.
* Tests: `TreasureLayoutTests` (EditMode, 15) — see below. The README capture `docs/screenshots/treasure.png` was rendered
  with the offline renderer.

## Victory rewards by steps (beyond the original, 2026-11-08)

User: "en los élites que se mejore la interfaz por pasos para elegir la carta y la reliquia tomarla si quieres porque la
interfaz como que está rara y no se entiende al ganar; supongo que podría estar igual en los jefes". The old elite reward put
"¡VICTORIA!", the gold, a flat "RELIQUIA OBTENIDA" box and the cards on one plain green page (the relic was always given);
the boss reward was three bare phases on dark red. Both are now one stepped screen, `VictoryRewardScene`
(`Presentation/Scenes/VictoryReward.cs`), with two thin subclasses in `RewardScenes.cs`: `CombatRewardScene` (normal fights
and elites; `BossRewardScene` moved there from `BossAndWarlockScenes.cs`). Normal fights use it too, so every reward looks
the same.

* **Room:** dungeon backdrop with a coloured focus (gold for normal fights, crimson for elites, deep red for bosses), title
  band "¡Victoria!" / "¡Élite derrotada!" / "¡Jefe derrotado!" in the bold face, ribbon "Paso 2 de 3 · Elige una carta";
  the relic plate (`RelicCounter`) and a new deck plate (`DeckCounter`, "Mazo N") in the top left corner, where taken relics
  and cards land.
* **Step tracker** under the ribbon: one plate per step joined by dotted links with a chevron — "Oro → Carta" (normal),
  "Oro → Carta → Reliquia" (elite; no relic step when the elite's relic pool is empty), "Oro → Carta → Sobre → Reliquia"
  (boss; until 2026-12-27, "Oro → Sobre épico → Reliquia"). Each plate has the step's icon in a badge, its number and name, and a line under it: what to do (current, gold
  frame that pulses), "Pendiente" (upcoming), or what came of it once done (green tick: "+45 oro +4 interés", the card or
  relic taken, "Omitida"). Hovering a done card / relic plate shows that card / relic.
* **Gold** (`Phase.Intro`, `IntroT`): already counted by the domain; its plate pops and six coins fly to the gold counter,
  then the next step comes in. A click or key only hurries any arrival, never picks or skips.
* **Card step:** heading "Elige una carta para tu mazo" + one line (elite: "más probabilidad de ser raras"); the cards at
  1.0 with the rarity chip and the key cap (1–N) under each, the luck badge bottom left. A click picks a card (it lifts with
  a gold frame and arrow, the others are tinted darker), a second click or Enter adds it ("Añadir al mazo", gold, deck
  icon; off and grey — "Elige una carta" — until one is picked, a refused press says why and shakes the cards); Enter with
  nothing picked picks the first; ← → Tab change; "Omitir" (bronze, O) skips. The added card flies to the deck plate
  (`FlyT`), whose number goes up.
* **Relic step:** the relic cards of the treasure room (`RelicCards`, extracted from `TreasureScene`: niche lit in the
  rarity colour, name, rarity / chroma / class tags, colour-coded text; golden halo and frame). Elite: "Trofeo de la élite —
  Tómala o déjala: es opcional", already picked, "Tomar reliquia" (Enter) or "Omitir" (O): **the elite's relic is optional
  now** (`CombatRewardScene.TookRelic`; the scene manager acquires it only when taken). Boss: pick 1 of 3 (click, 1–3) and
  take it, or "Omitir": **the boss relic can be left too**. The taken relic flies to the relic plate.
* **Pack step (boss; with a single pack, the original roster's):** the epic pack floats in violet light with rising stars; "Abrir sobre" (Enter, or a click on the
  pack) sets `OpenPackRequested`; the scene manager opens `PackOpeningScene` and, when it closes, calls
  `BossRewardScene.PackDone(chosenCards)`: the tracker shows the card kept (or "Omitida") and the deck plate flashes.
* **Leaving:** the screen closes by itself when the last step ends (`Cleared`); the scene manager adds the chosen card
  (`ChosenCard`), the relic if taken, and for bosses advances the floor as before. Empty offers say so and only offer
  "Continuar".
* Sounds: `purchase` (gold), `card` (cards arrive / land), `reward` (card taken), `gacha_tier` / `gacha_golden` (relics
  arrive), `gacha_keep` / `gacha_stash` (relic taken / lands), `open_pack`, `cancel`, `nav`, `error`.
* Tests: `VictoryRewardTests` (EditMode, 22) — see below. `CardHoverAndTooltipTests.TheCombatRewardShowsTheRarityUnderEveryCard`
  now hurries the gold step first. README captures `docs/screenshots/reward.png` (elite, card picked) and
  `docs/screenshots/boss-reward.png` (boss relic step) were rendered with the offline renderer.

## Golden replay shows every cast (beyond the original, 2026-11-04)

* User: "La carta de veneno a todos los enemigos no se está aplicando en dorada dos veces" (and asked whether other ×2/×3
  effects fail too). The rules were right: an audit of every card (normal vs golden vs diamond, fresh enemies and with
  every keyword condition on) found every effect resolving once per cast; the only differences are random targets,
  stacking elements/Earth/Strength between casts, reactions and caps (hand 10, mana max). The screen was the problem:
  the replay of a golden/diamond play only stepped HP and block, so Veneno (and any status, element, Fuerza or mana)
  jumped to its final value on cast 1 and cast 2 looked empty.
* `PlayResult` now also records, per cast, each enemy's statuses (`CastEnemyStatuses`), the hero's (`CastHeroStatuses`)
  and the mana (`CastMana`); `MergeTail` keeps the last cast equal to the fight as it ends. `CombatScene` draws them cast
  by cast (`shownStatuses`, `shownHeroStatuses`, `ShownMana`; `EntityWidget.DrawEnemy(statuses:)` /
  `DrawPlayer(statusesShown:)`), so a golden Tormenta de Veneno goes 0 → 5 → 10 and the mana orb fills step by step.
* Every cast (and every normal card) floats what it added: "+5 Veneno" with the status icon over each enemy, under the
  damage number (`AnnounceStatusGains`; enemy buffs and Congelado keep their own labels), and "+N Fuerza" over the hero
  (`AnnounceHeroGains`).

## Open stories on the map (beyond the original, 2026-11-04)

* User: "las historias que tienen continuación que tengan una forma visual de ver que la tienes pendiente".
* Domain: `RunState.PendingStories` lists each open story in the order its chapters come (`PendingStory`: next chapter,
  story name = its first chapter, the chapter that left it open, chapter N of M, first floor, `Ready` = an event room on
  this floor opens it); `RunState.NextStory` is the one the next event room opens. `EventStories` reads the catalog's
  `NextEventId` links as stories (first chapter, chapter number, longest length).
* Map: a "Historias" panel left of the plan (mirror of the legend): scroll, story name, "Capítulo 2 de 3" and where it
  continues ("En el próximo evento" in gold on a warm plate, "Tras la historia anterior", or "Desde el piso N" dimmed);
  long lists end with "… y N más". While a chapter can open on this floor, every unvisited event room carries the scroll
  on its icon (warm light, bobbing where you can go, dimmed in the fog) and its tooltip says "Aquí sigue tu historia: …".
* Event result: "La historia continuará en el piso N" / "… en otra sala de evento".
* Tests: `ChromaTests` (+3: poison storm per cast, mana/hero snapshots, every card's statuses ×2/×3 and last snapshot =
  real fight), `GoldenReplayTests` (4, real `CombatScene`), `EventTests` (+3: open story, order and declining, every
  linked event is a later chapter whose choice sets the flag it needs), `StoryMarkerTests` (5: panel, markers, tooltip,
  long lists inside the panel, event chip). Unity EditMode 408/408.

## Card hover and card tooltip (beyond the original, 2026-11-04)

* User: "cuando se hace hover en una carta como que el texto cambia […] coste, texto, daño" and "que se vea mejor el texto
  en la explicación y agregar la calidad de la carta, legendaria o así".
* **Hover no longer changes the text.** The hand laid a hovered card out again at 1.3× (and an aimed one at 1.1×): other
  pixel-font sizes, other line breaks, the name in the tiny face, a bigger cost and damage. Now every card of the hand
  area (fan, hover, aim, deal, cast stage, leaving ghosts) is laid out at 1.0 (`CombatScene.HandFace`) and only resized.
  `CardWidget.DrawAt(faceScale:)` = the layout size; a face shown bigger than its layout is rendered at ×2
  (`CardWidget.ResFor`; since 2026-12-24 every face is laid out at 1.0 and rendered at ×2, or ×4 when shown bigger): `ComposeFace` lays out in face pixels under a ×2 transform into a target twice as big
  (`FaceKey.Res`; clips mapped through it, `PushFaceClip`), so the hovered card shows exactly the same glyphs and lines,
  sharp. `CardPose.Face` and the face tween are gone. Other screens keep their faces as they were.
* **Card tooltip** (`Tooltip.Card`, used by the hand, rewards, packs, deck viewers, purge and El Brujo): opaque boxes (the
  cards behind used to show through the text); the title in the bold face and the box frame (2 px) in the rarity colour
  (`Tooltip.RarityInk`: Común stone, Poco común green, Rara blue, Épica violet, Legendaria gold); under the title one row of
  chips (`TooltipContent.Chips`, `TooltipChip`, drawn like the shop tags): the rarity with its gem ("Legendaria", bold),
  the type with its icon and the cost with the mana icon ("Coste 2" / "Injugable"); the class ("Guerrera", "Pícara",
  "Mago", "Neutral") is the title's tag in the 16 px face. The 8 px grey subtitle is no longer drawn for cards.
  `TooltipContent.WithLines` keeps chips and colours when El Brujo and the purge add their own lines.
* **Rarity under the offered cards:** the combat reward and the pack pick draw the rarity chip under every card
  (`Tooltip.RarityChip`, `RarityTags`), and the card tooltip opens beside the hovered card instead of following the mouse.
  "Omitir"/"Terminar" and "Volver a tirar" moved down 12/10 px to make room.
* Tests: `CardHoverAndTooltipTests` (EditMode, 17) — see below.

## Card design changes (beyond the original)

`Domain/CardDesign.cs` holds the Unity-only design changes; the exported
`NumericCards.Generated.cs` and `Data/cards.json` stay as exported (the parity tests keep
checking them), and `RunContent.Cards` / `GameData` apply the changes on top.

* A power must keep acting between turns: **Poder Oculto** (draw 4) and **Concentración**
  (draw 2) only acted once, so they are skills (`KindChanges`).
* **Sombra Gemela** multiplies: each copy in play (a golden one counts twice) doubles the
  Combo of the first Combo card of the turn again: 1 copy ×2, golden ×4, golden + normal ×8
  (`CombatState.ComboMultiplier`, capped at 2^`MaxComboDoublings`). `PlayResult.ComboTimes`
  feeds "¡COMBO ×4!" and the history. Face text: "Tu primer Combo de cada turno se duplica."

## Combo cards and relics (beyond the original, 2026-11-28)

Seven cards and seven relics made for the Unity game (`Domain/SynergyContent.cs`, rules in
`Domain/CombatState.Synergy.cs`). Each piece is worth taking alone; combined with each other or with existing cards and
relics they open infinite or exponential combos. Only the menu run (`EnemyRoster.Expanded`) offers them
(`RunState.Offers`); the original roster keeps the Python pools, so the parity tests roll the same cards and relics.
`RunContent.Cards` / `RunContent.Relics` list them after the exported ones; their faces are in
`Resources/Game/Data/synergy.json` (same format as the export, loaded by `GameData`).

| Combo | New pieces | Existing pieces it feeds on |
|---|---|---|
| Sangría infinita | **Herida que no Cierra** (warrior skill, 0: lose 2, draw 1; Furia: back to the hand), **Sanguijuela** (warrior relic: each HP lost to your cards heals 1) | Voluntad de Hierro (net 0 per loop), Guantelete de Púas, Berserker, Escudo del Mártir, Copa de Sangre |
| Desbordamiento | **Fuente de Hierro** (warrior relic: end of turn, heal half your block) | Corazón de Titán (overheal → double block), Cáliz Carmesí, Rodela Gastada, Doblar Escudo |
| Eco elemental | **Piedra de Eco** (mage relic: after a reaction the enemy keeps 1 of the element that set it off), **Vaivén** (mage attack, 0: 3 damage, 1 of the element that reacts — Water on Fire, else Fire; Reacción: draw 1) | Ojo del Huracán, Orbe de Tormenta, Piel de Granito, Archimago, Convergencia |
| Plaga | **Toxina Madura** (rogue skill: apply as much Veneno as the target has), **Contagio** (rogue skill: 3 Veneno, then copy it to another enemy) | Veneno de Escorpión on Marcado (×3 per Toxina), Colmillo de Víbora, Corona del Rey Ladrón, summoners |
| Tormenta de dagas | **Funda de Malabarista** (rogue relic: 2 Dagas Ocultas each fight; drawn daggers count as cards played), **Desenvainar** (rogue skill: draw 2, +1 per Daga Oculta drawn, at most 10 more) | Maestra de Dagas, Ráfaga de Cortes, Cadena Perfecta, Guante de Seda, Reloj de Bolsillo Robado |
| El Usurero | **Soborno** (neutral attack: 3 + 1 per 100 gold carried; gain 2 gold), **Monedero de Cuero** (neutral relic: 3 gold at the end of each turn) | Interés Compuesto (10 % of all your gold on every gain) |
| Toque de Midas | **Baño de Oro** (neutral skill, Agotar: the priciest plain card of the hand turns golden for the fight), **Crisol** (neutral relic: first card drawn each fight is golden; each golden play gilds the next draw) | Cartas de Diamante (diamond instead), Prisma, Dado de Veinte Caras |
| El Solitario | **Corona del Solitario** (neutral relic: the first card of each turn is cast once more; with a deck of 8 or fewer, every card) | altar de purga, Tijeras del Sastre, Lima de Hierro, Espejo Singular |

* Gold won during a fight by these pieces is paid at once into the run (`IGoldPurse`, implemented by `RunState`), so
  Interés Compuesto pays on each gain and the gold counter moves in combat. Previews (`CombatState.Clone`) get a detached
  purse. The rest of the fight's gold (Carterista, Guante de Ladrón, victory) is still paid at the end, as before.
* Baño de Oro replaces the hand card with its golden copy (`CombatState.CardsGilded`); the combat scene moves the old
  card's pose to the new one with a gold burst. Herida que no Cierra returns from the discard to the hand.
* Art: animated illustrations in `Tools/VfxLab/synergy_art.py` (exported by `export_game_card_art.py`) and relic icons
  in `Tools/VfxLab/synergy_relic_icons.py`, which adds them to `Relics/relics.png` (512×352 now) and `relics.json`.
  `Tools/ImportPythonAssets.py` rebuilds the atlas from the originals only: run the icon script after it.
* Tests: `SynergyComboTests` (EditMode, 15): each piece, the loops and multipliers, gold and interest, previews, pools.

## One-of-a-kind cards and relics (beyond the original, 2026-12-22)

Forty cards (10 warrior, 10 mage, 10 rogue, 10 neutral) and twelve relics whose effect no other piece of the game has
(`Domain/UniqueContent.cs`). Rules: `Domain/CombatState.Unique.cs` (fights) and `Domain/RunState.Unique.cs` (between
rooms). Only the menu run (`EnemyRoster.Expanded`) offers them, so the parity tests roll the same pools. Names, texts,
notes and relic descriptions are in `Resources/Game/Data/unique.json`: `texts` is the whole rule (tooltips) and `short`
the few words that fit the card.

* Every notice of these rules is a `UniqueEvent` (`CombatState.UniqueEvents`); `Presentation/Scenes/CombatScene.Unique.cs`
  turns each kind into its label, light and history line. `HandChanges` tells the scene which hand cards became others
  (Identidad Falsa, Comodín, Forjar en Combate).
* New statuses at the end of `StatusKind` (saves store the numbers): Duelo, Runa, Cometa, Encadenado, Deuda, Oculta,
  Inmóvil, Tregua, Estandarte. The damage forecast skips the enemies that cannot hit (`CombatState.CanHit`) and takes
  the banner's life off first.
* Turno Robado: `EndTurn` starts another turn and owes one enemy turn (`EnemyTurnsOwed`), paid at the next end of turn.
  Verdugo Impaciente makes the survivor act inside the play (`PlayResult.Instant`).
* Numbers the design left open: Duelo a Muerte also gives 6 block and Manos Largas 5; Cadena Arcana against a single enemy
  deals 8; Ojo por Ojo stays between 5 and 40; a card learned from an enemy hits for 40 at most; Familiar de Ceniza and the
  caged ally act at the start of the turn; Desvalijar adds at most 2 cards per fight.
* Not fusible: Comodín, Semilla Dormida, Carta de Despedida, Turno Robado, Herencia Maldita, Bolsillo Dimensional,
  Identidad Falsa, Tregua, Hacerse la Muerta and the learned cards (`UniqueContent.CanFuse`).
* Run: Mapa Rasgado (`RunState.SkipRoom`, the "Saltar una sala" button of the map), Jaula Vacía (`CagedAi`), Semilla Dormida
  (`CardDefinition.Growth`), curses, and two relic choices shown by `TreasureScene` (`DeckChoice` "paw" and "mask"). The Máscara
  Partida becomes one of three masks (`split_mask_warrior`, `_mage`, `_rogue`), which are never offered. The save keeps growth,
  the skipped floor and the cage. Carta de Despedida leaves `farewell.json` beside the preferences (`Data/Farewell.cs`); the next
  run spends it.
* Art: `Tools/VfxLab/unique_art.py` .. `unique_art_4.py` (illustrations), `unique_relic_icons.py` (relic icons; the atlas is
  512×384 now) and `unique_status_icons.py` (14×14 status icons in `Ui/icons.png`). After `Tools/ImportPythonAssets.py`, which
  copies the originals over both atlases, run `synergy_relic_icons.py` and these two again.
* Tests: `UniqueContentTests` (EditMode, one per piece, plus 240 random fights whose previews must match the plays, saves,
  pools and upgrades) and `UniqueFacesTests` (words that fit, art, forecast). Domain and Presentation compile against
  netstandard2.1 with C# 9.

## Ultra combo, chain and win-the-fight cards (beyond the original, 2026-12-23)

Thirty-eight cards (9 warrior, 9 mage, 9 rogue, 11 neutral), eight cards only a fight makes and fifteen relics
(`Domain/ComboContent.cs`; rules in `Domain/CombatState.Combo.cs`), made so that a run can break the game in different ways.
Only the menu run (`EnemyRoster.Expanded`) offers them. Names, texts, notes and relic descriptions are in
`Resources/Game/Data/combo.json`; labels, lights and history lines in `Presentation/Scenes/CombatScene.Combo.cs`.

* Conditional cards ("solo si…"): `CombatState.UnmetCondition` says why a card cannot be played now (the card is dimmed and the
  tooltip gives the reason). Llave Falsa lets one through per fight.
* Chains: `CommandKind.NextLink` puts the next card of `ComboContent.Links` in a random place of the draw pile (Lámpara Olvidada: in
  the hand). A link of an upgraded card comes upgraded. The links, the seals and the dragon are tokens: no reward, pack or shop
  offers them, they do not fuse and they leave with the fight.
* Other ways to win (`CheckWins`): five Sellos in the hand, the six reactions with Gran Conjunción in play, the dawn. The enemies
  left fall at once (`EnemyState.Vanquish`), bosses that rise again included.
* New statuses at the end of `StatusKind` (saves store the numbers): Dawn, Conjunction, Clinging, SharedPain, Heat, Encore,
  ClosedHand. `RunSave` keeps `carriedStrength` (Cinturón de Cicatrices) and the growth of Hoja Sedienta.
* Moneda de Sangre: `CombatState.CanPay` / `BloodCost`; the card shows its cost in red when it would be paid with HP.
* Forecast: the damage preview counts Corazón de Cristal (`GlassLoss`) and Aferrarse a la Vida / Arena Contada (`CannotDie`).
* Huevo de Dragón stays in the hand at the end of the turn and hatches with 6 Fuego applied while it waits (4 upgraded). The first
  version asked for 10 and was discarded every turn: it hatched in fewer than 1 % of the bot's fights; now in 7 % of them.
* Not fusible: `ComboContent.Unfusible` (the conditional cards, the first link of each chain, Los Cinco Sellos, the egg, Hoja
  Sedienta, Espiral Arcana, Racha…) and every token.
* **Existing bug fixed:** `GainMana(0)` cut the mana above the maximum (Deuda de Sangre, Forjar en Combate…) when a basic card was
  played. The mana over the maximum now stays until the end of the turn.
* Measured with the bot of the balance pass (1,200 runs per hero, floors 1-5; it does not plan combos): with the new pieces in the
  pool the average run is about as strong as before (floor 4 reached by 53 / 38 / 43 % of warriors / mages / rogues; 58 / 41 / 46 %
  before) and nothing crashed; the few fights that hit the bot's 200-turn limit are the bot giving up on a parrying or shielded
  enemy (9 of 3,600 runs, 17 before). A hero that starts with all of his new pieces clears floor 5 in
  99 / 88 / 61 % of the runs. Strongest alone: Corazón de Cristal, level with Corona del Solitario, Ankh and Fuente de Hierro. A loose
  conditional card meets its condition in 4-17 % of the bot's fights; Los Cinco Sellos wins 1-3 % of them and Esperar al Alba 1-3 %.
* Art: `Tools/VfxLab/combo_art.py` .. `combo_art_4.py` (46 illustrations), `combo_relic_icons.py`, `combo_status_icons.py`. After
  `Tools/ImportPythonAssets.py` run the synergy and unique scripts and then these two.
* Tests: `ComboContentTests` (one per piece, plus random fights whose previews must match the plays) and `ComboFacesTests` (words that
  fit and agree with the rules, a picture for every piece, a notice for every event, forecast) in EditMode; `ComboCardTests` in
  PlayMode (every card dealt and played with the keyboard, the seals and the dawn win, captures `TestResults/combo-*.png`). In
  Unity on 2026-12-23: EditMode 1084/1084 and PlayMode 44/44.

## Strategy cards (beyond the original, 2026-12-23)

Sixty-five cards (27 mage, 22 warrior, 4 rogue, 12 neutral) and thirty relics (`Domain/StrategyContent.cs`) in twelve strategies that
break the game in different ways and have to be built on purpose. Every class has now 92 cards and there are 48 neutral ones (336 with
the status cards and tokens). Only the menu run (`EnemyRoster.Expanded`) offers them. Names, texts, notes and relic descriptions are in
`Resources/Game/Data/strategy.json`; labels, lights and history lines in `Presentation/Scenes/CombatScene.Strategy.cs`.

* Rules by file: `CombatState.Strategy.cs` (Grimorio, Citas, Invierno, Magia Salvaje, Números Rojos, La Bestia, El Acaparador),
  `CombatState.Arms.cs` (Armas, Heridas, Carga, Soldados), `CombatState.Picks.cs` (cards that ask, false copies).
* **Página en Blanco** keeps its lines in `CardDefinition.Growth` (base 9, up to 8 lines), so a save keeps what was written. Ecos double
  the readings (`StrategyContent.Readings`). With no Página the ink gives block and stays in the deck.
* **Citas** (`Appointment`): what happens N turns later. The comets of `UniqueContent` are Citas too now. Three the same turn with El Día
  Señalado in play happen three times each.
* **Mana she owes** (`StatusKind.ManaDebt`) is paid out of the next turn's mana. Bancarrota kills whoever ends the turn over 9.
* **Armas** (`CombatState.Equipped`, `InPlay`): out of the piles while they are equipped, one at a time (all of them with Maestra de Armas).
* **Soldados** hit at the end of her turn; when a blow gets through the block one steps in, stops part of it and falls. The forecast counts them (`Tooltip.LossBehindSoldiers`). With
  La Última Reina the ones alive follow her (`RunSave.carriedSoldiers`).
* **False copies** are marked per card in the fight (`CombatState.IsForged`) and exhaust when played.
* **Cards that ask** (Obra Maestra, Nudo en el Pañuelo, Brújula Vieja, Revolver la Ceniza, Cambiar de Arma): `CombatState.Pick` and
  `Choose(int)`; nothing else can be played meanwhile. `PickViewer` shows the options: click or number.
* **Cards that change** (Página, Hechizo Roto, Números Locos, Espejo de Feria): `Presentation/Data/StrategyFaces.cs` writes the face they have
  now and `GameData.VariantOf` keeps one cached face per content.
* New statuses at the end of `StatusKind` (saves store the numbers): Dates, ManaDebt, HeldArm, Charge, Soldiers, Beast, Hoarding.
* Not fusible: the weapons, the Beast's pieces and the cards listed in `StrategyContent.Unfusible`.
* The badges of the powers in play show the still frame of the animation when the card has no still picture (`PowerBar.PictureOf`); the
  purse is hidden while a list or a choice covers the fight.
* Measured with the bot of the balance pass (it does not plan strategies; 600 runs per hero, floors 1-5): with the new pieces in the pool
  floor 4 is reached by 55 / 35 / 45 % of warriors / mages / rogues (49 / 38 / 40 % before) and floor 6 by 39 / 15 / 20 % (33 / 15 /
  16 %); no crashes and no more fights without end than before. Starting with one extra piece (200 runs each), the ones that help
  the bot most are Hechizo Roto, Espejo de Feria, Tambor de Reclutas, Colmillo de la Bestia, Golpe Imprudente and Mangual (+9 to +23 points
  on floor 4); the ones that hurt it, because they need a plan, Bancarrota (−11), ¡A la Carga! (−8) and Obra Maestra (−7). Starting
  with a whole strategy: La Bestia (five loose pieces to find in a run) clears floor 5 in 95-97 % of the runs with any hero; El Grimorio, El
  Martirio and La Legión lift theirs to 36 / 46 / 46 %; Relojería, Invierno and Números Rojos sink the bot (5-10 %), which plays them
  without waiting for their moment.
* Art: `Tools/VfxLab/strategy_art.py` .. `strategy_art_5.py` (65 illustrations), `strategy_relic_icons.py`, `strategy_status_icons.py`. After
  `Tools/ImportPythonAssets.py` run the synergy, unique and combo scripts and then these two.
* Tests: `StrategyContentTests` and `StrategyArmsTests` (each piece and 240 random fights with everything mixed), `StrategyFacesTests` (words
  that fit and agree with the rules, a picture for every piece, words for every event, choices) in EditMode; `StrategyCardTests` in PlayMode
  (every card dealt and played with the keyboard, choices answered, the Beast awake, the whole reward, captures
  `TestResults/strategy-*.png`). In Unity on 2026-12-23: EditMode 1149/1149 and PlayMode 49/49.

## Balance pass from simulated runs (2026-12-23)

A bot played the real domain code (21,600 runs by the user's other tool, 310,000 more giving one extra card or relic). The user
approved these changes after seeing the numbers:

* **Every hero has 3 mana** (`HeroDefinition.OriginalFor`; they had 2, 4 and 3). La Guerrera reached floor 4 in 23 % of the
  runs against 60 % and 47 %, and could not pay her ten cards of cost 3.
* **Floors 4+ keep the enemies, groups, elites and bosses of floor 3**, scaled to the real floor (`EnemyCatalog.RosterFloor`);
  floor 4 got its own enemies the same day (see "Floor-4 enemy expansion"). They went back to the original enemies and the Señor de la Cripta, so floor 4 was easier than floor 3. From floor 4 on the boss
  is never the one of the floor before. Pruebas indices of the expansion work on every floor. `EnemyRoster.Original` is unchanged.
* **Sed de Batalla** heals half of the damage (it healed all of it). Changed by hand in `NumericCards.Generated.cs` and
  `Resources/Game/Data/cards.json`: running `Tools/ExportNumericCards.py` or `Tools/ImportPythonAssets.py` again would undo it
  (`SedDeBatallaHealsHalfTheDamageDone` would fail).

| Bot, 1,000 runs each | Reaches floor 4: before | after | Clears floors 3 / 4 / 5: before | after |
|---|---:|---:|---|---|
| La Guerrera | 23 % | 58 % | 52 / 82 / 85 % | 75 / 77 / 82 % |
| El Mago | 60 % | 40 % | 67 / 84 / 84 % | 53 / 57 / 68 % |
| La Pícara | 47 % | 47 % | 57 / 73 / 76 % | 57 / 56 / 61 % |

* Tests: `PythonOriginal` gives the parity fixtures the heroes and the card of the Python game; new
  `LaterFloorsAlternateTheCitadelAndTheForgeAndGrowWithTheFloor` and `SedDeBatallaHealsHalfTheDamageDone`.

## Numbers without a ceiling, steeper floors and stronger weak cards (2026-12-24)

Three decisions of the user after the study with the three bots: every number must be able to reach monstrous values («como Balatro»), the
enemies must grow faster and faster so that each floor costs more than the last, and **nothing strong is made weaker**: what was weak goes up.

* **`Domain/Big.cs`** is the type of every amount: life, block, damage, Strength, mana, charge, soldiers, statuses, intents, card numbers, gold
  and prices. Exact whole numbers up to 10^15, then sixteen digits and an exponent, up to 10^(10^308); above that, `Big.Infinite`. It follows the integer rules (a
  division drops the fraction). There is **no conversion back to int**: counts (cards, draws, hits, turns, casts, luck) stay `int` and an
  amount becomes a count with `Count(most)`, which says it may be cut. Use `Num.Max/Min`, `Big.Share` for bars, `Part`/`Times` for fractions.
  New rules must not cap an amount.
* **Ceilings removed:** 99 Soldados and Armadura Hecha Añicos 100 (the first ones act one by one, the rest in one blow), Sombra Gemela ×1024, Supernova,
  Cinturón de Cicatrices 20, Ojo por Ojo 40 (its minimum of 5 stays), Libro de Monstruos 40, Coraza Viva 30, Hierro Fundido 15, Hucha 15,
  Guante de Ladrón 10, Números Locos, 64 Citas (above that the equal ones merge). Still limited because they are counts or room on
  the screen: 10 cards in the hand, 3 enemies, draws, the 8 lines of the Página, 2 cards of Desvalijar, 4 of Fuerza of Manos Largas.
* **Saves:** `RunSave` keeps the old whole numbers and adds `bigGold`, `bigHp`… as text (`Big.Save`/`TryParse`); older checkpoints open. **Telemetry**
  columns are integers: `PowerTracker` cuts what does not fit.
* **On screen** (`Ui/Numbers.cs`): every digit below a million in texts, then `1.2M`, `3.4T`, `5.67e45` from 10^15 and `1e123.4K` when the exponent
  is what matters. `Badge` (block, intents), `Tiny` (status icons, mana orb, circles of a card), `Pair` (life bars). A long block
  number grows away from the bar, a card whose text no longer fits uses the narrow face, a blow of a thousand is drawn bigger and one of a million in gold.
* **`Domain/FloorCurve.cs`:** floors 1-4 have their own values (harder since the evening of 2026-12-24); from floor 5 each floor multiplies the last and the zeros it adds grow in proportion. Life
  (`EnemyCatalog.ScaleLife`: life, block, healing) climbs faster than the blows (`Scale`). Numbers and measures in `docs/enemies.md`.
  The gold of a fight is 20 per enemy and an eighth of its life, so deeper floors pay more.
* **Stronger** (changed by hand also in `NumericCards.Generated.cs`, `RelicCatalog.Generated.cs`, `cards.json` and `relics.json`: the exporters would undo it):

| What | Before | Now |
|---|---|---|
| Archimago | 3 mana | 2 mana, and the reactions are twice as strong |
| Tormenta de Veneno | 5 Veneno to all | then it doubles their Veneno |
| Sin Armadura | 3 mana, the block is damage | 2 mana, twice the block |
| Voluntad de Hierro | no more than 1 life lost | and each time +1 Fuerza |
| Identidad Falsa | they cost 1 less | they cost 0 |
| Relojería | | Carta al Futuro +3 mana and draw 3; Escudo de Mañana 10 (14); Meteoro 30 (40); Adelantar el Reloj draws 1; Cita Doble no longer Agotar; El Día Señalado 2 mana |
| Invierno | | Picahielo applies 2 Agua (with the Estalactita the freeze is in the set) and +10; Estalactita 11 +11; Hacer Añicos 50 % (25 % bosses); Ventisca 1 mana; Era Glacial 2 |
| Carga | | Soltar el Golpe adds twice the Carga; Cerrar la Guardia 7 and 6; Aguantar la Respiración doubles it; Golpe del Juicio 2 mana, no Agotar |
| Arsenal | | every Arma draws 1 when played; Hacha +8; Mangual 4; Cambiar de Arma 15; Maestra de Armas 2 mana |
| Magia Salvaje | | the power costs 1 and gives upgraded cards; Hechizo Roto 3 effects (4); Números Locos only go up; Polimorfia 1 mana |
| Números Rojos | | Fiado +3; Intereses 6; Números Rojos 4; Embargo 10 (15); Bancarrota 1 mana and dies above 12 |
| Grimorio Viviente | cards of 2 mana | cards of 1 mana |
| Relics | | Ábaco Quemado 16 mana and 1 a turn; Vela al Revés no longer draws less; Corazón de Piedra +60; Reloj de Cuco 2 turns and draws 1; Agenda 5; Punta de Hielo 6; Libreta 3; Puño Vendado 12 |
| La Pícara | 70 life, 2 Destreza | 80 and 3 |

* Tests: `BigTests`, `HugeNumbersTests` (rules, saves, the whole combat screen with numbers up to infinity), `FloorCurveTests`, `StrongerCardsTests`.
  `PythonOriginal` gives the fixtures the old Archimago and skips Tormenta de Veneno and the golden Hierro Fundido.

## Rarity you can feel: second balance pass (2026-12-24)

User: «que las cartas más poderosas se sientan como satisfactorias y poderosas, que sean clave para ganar partidas […] que cada vez se vaya notando más el
poder», and the relics the same: the common ones noticeable, the powerful ones decisive. Nothing was made weaker. 144 cards and 178 relics
changed; every number is in the C# lists and in the JSON next to it (by hand also in the `*.Generated.cs` files: the exporters would undo it).

**How it was measured.** One card or relic at a time is added to 1,266 decks that the normal bot built in real runs, and the same fights are
played with and without it, at a depth where that deck wins about one fight in four. The number is how many points it adds to the chance of winning.

| Rarity | Cards before | Cards now | Relics before | Relics now |
|---|---:|---:|---:|---:|
| 1★ | 0 | +2 | −2 | +1.5 |
| 2★ | 0 | −1 | −1 | +2.5 |
| 3★ | −1 | +2 | −1 | +3.5 |
| 4★ | −1 | +7 | −1 | +4.5 |
| 5★ | 0 | +15 | +4 | +12 |

45 of the 47 legendary cards add 5 points or more alone in a random deck (before, 6), and none is dead weight. The relics that act outside a fight (gold,
shop, gachapon, forge) count as 0 here, so the averages of the relics are higher in play.

* **What makes a card strong deep down:** a flat number stops mattering, so the rare ones now take a share of the life (`CommandKind.LifeShare`: Golpe Mortal
  15 %, Verdugo Impaciente 10 %), finish off wounded enemies (Ejecución below 30 %), multiply Strength (Gran Golpe ×5, `HeavyArm`), grow with every use
  or turn (Furia +24, `Rage`; Tormenta de Acero +4 a turn; Plaga Eterna doubles the Veneno) or pay every turn. Commons keep plain numbers, only bigger.
* **Relics:** the epic and legendary ones that worked once a fight work every turn (Reloj Roto, Llave Falsa, Lente Prismática, Fénix de Papel, Talismán
  del Último Aliento…). Hierro Fundido counts in every attack, Lanza de Ruptura goes past the block (`EnemyState.Open`), Escudo Espectral returns
  every fight with half her life, Cinturón de Cicatrices keeps all the Strength, Corazón Desbocado grows by half every turn.
* **Dagas Ocultas** hit for 6 and no longer take the place of a card: whoever draws one draws another card (at most `DaggersPerDraw` in a draw).
  Desenvainar now throws 3 of them.
* **The curve of the floors** was steepened for the stronger decks (`docs/enemies.md`).
* **Faces:** every card has a short text that fits; `UniqueFacesTests.EveryFaceFitsItsWords` checks all of them, normal and upgraded.
* Tests: `StrongerCardsTests`, `StrongerRelicsTests`. `PythonOriginal` lists the original cards and relics that no longer follow the Python fixtures.

## Floor-4 enemy expansion, "La Forja en Llamas" (beyond the original, 2026-12-23)

User: "agrega todos los que puedas, genera su comportamiento y diferentes ataques y sus sprites".

* Same pattern as floors 2 and 3: `EnemyCatalog.Floor4.cs` (definitions, profiles with `MinFloor = MaxFloor = 4`, groups, boss
  fights, `Floor4Rules`, `LastExpandedFloor = 4`), `EnemyPatterns.Floor4.cs` (intents, routed by `EnemyCatalog.IsFloor4`) and
  `CombatState.Floor4.cs` (rules). With no floor-4 enemy in the fight every hook is a no-op; `EnemyRoster.Original` is unchanged.
* `EnemyCatalog.RosterFloor(f)`: floors 1-4 their own content; above, odd floors the citadel and even floors the forge.
  `RunState.FloorBossKey`: from floor 5 on, one of the three fights of the hall and never the last one of that hall. The seeds of
  floors 1-3 roll what they rolled before.
* `StatusKind` gained `Weapon, Cinder, Crust, Molten, Pressure, Embers` (appended). Ascuas burn at the end of the hero's turn
  (`HitHeroDirect`, block absorbs) and halve; `StatusSet.EmbersSettled` tells the intents shown during the hero's turn that Detonar
  will find only half of them.
* Arma loses 1 per hit that reaches the smith (`Floor4Rules.AfterTouch`), at 0 `Floor4Refresh` changes the armed blow for Puños
  Desnudos. Rescoldo is checked in `EnemyState` when HP reaches 0: no death event, no gold, its action becomes Renacer.
* Costra counts repetitions by card id within the turn (`playedIds`, cloned with the state, so the previews match).
* Presentation: `EnemyAnimator.Styles` and `Art.EnemySheetIds` cover the 15 sheets, `CombatFx` has an ember palette, glossary, tooltips,
  banners and history describe the new statuses and actions. 46 PixelLab sounds (77 clips) in `Audio/Enemies/`.
* Art: PixelLab only (`Tools/PixelLab/enemies/<id>.json` with `"new": true`; `docs/pixellab-workflow.md` section 5).
* Difficulty measured with the bot against the previous floor 4 (`docs/enemies.md`, "Piso 4", Balance).
* Tests: `Floor4PatternTests`, `Floor4MechanicTests`, `Floor4PresentationTests` (EditMode) and `Floor4EnemyTests` (PlayMode).

## EditMode suite back to green (2026-12-23)

141 cases had been failing since the PixelLab sheets (2026-11-30) and Vaivén (2026-11-28). In the Unity editor
(2026-12-23) EditMode passes 985/985 and PlayMode 36/36, including `Floor2EnemyTests`, `Floor3EnemyTests` and
`WarriorLootCardArtTests`, with no errors or warnings in the console.

* Two mistakes of the game, found by the tests: the strike sparks of the Arcanista del Vacío and the Filacteria burst on their own
  bodies (`EnemyAnimator.Styles`, `Claw` had been read off the idle pose; both pages now give the point of the blow), and the
  ability's light of the three heroes left from the topmost pixel of the frame instead of the burst (`cast_point`: 16 px too
  high for the mage; now `sheet.cast.point` in `Tools/PixelLab/heroes/<id>.json`).
* Tests brought up to date: the enemy and hero art tests check the PixelLab sheets; the golden/diamond test lists the cards whose
  second cast does not add the same again (Vaivén, Contagio, the marks, Desbordar) and the ones that need their moment, and
  fails if that list stops being true; `AGoldenCometFallsTwice` is new.
* `HeroSheetPixelsTests` (new, EditMode) reads the hero sheets: the shadow spans the feet of every frame, and the sparks start
  on the light drawn there.

## La Alquimista: card and relic fusions (beyond the original, 2026-11-28)

User: fuse cards and relics so their power fuses, in a special shop, for gold; every fusion must work; a power fused with
an attack or a skill makes that part act on a random enemy (when played and every turn); one card fusion and one relic fusion
per floor; two relics lift the limits; relic grades stop at Diamante; a ceiling on what one play resolves; a new merchant
drawn like the others, with her map icon and the relic icons.

* **Room:** `RoomKind.Fusion` (appended). Only the menu run (`EnemyRoster.Expanded`) has it: after `RunMap.Generate`,
  `RunState.GenerateMap` turns one combat room of the middle rows (preferably not on the shop's or the warlock's row) into it,
  chosen by its own `PyRandom("fusion:seed:floor")`, so every other room and every seed of the floor are unchanged and the
  original roster (parity tests) never sees it. Pruebas `FusionRooms` opens it from every combat room.
* **Cards** (`Domain/CardFusion.cs`): a fused card keeps its plain parts (`CardDefinition.Parts`, always flat: fusing a fusion
  adds its parts) and plays all their layers in order as one card; the starter cards without layers get equivalent ones
  (`LayersOf`). Cost = the highest part, rarity = the highest, class = the first not neutral, chroma = the best of the two
  (kept on the fused card; Cartas de Diamante applies), innate if either was, upgraded when every part is (`Upgrade` upgrades
  every part; El Brujo's price is the fused card's rarity). Id = `fusion:` + 64-bit FNV-1a of the parts' ids (fixed length,
  the same for the same parts). Type: Power if any part is a power, else Attack if any part is an attack, else Skill.
* **Fused powers with attacks or skills:** those parts become `CardDefinition.TurnPart` (one card made of them, cost 0).
  `CombatState.ResolveTurnPart` resolves it on a random living enemy once per cast when the power is played (inside the play,
  so the cast replay shows it) and at the start of every turn after the hand is drawn (`FusedTurnParts`, after
  `AfterHandDrawn`, so hand-reading effects work). It is not a card played (no Combo, no "first attack" relics:
  `resolvingCard` is null, so only Orbe de Fuego, Brasero and Escalera add), Fuerza/Débil/Vulnerable apply, Void never
  activates, mana it gains at the turn start may exceed the maximum (`manaOverflow`, like the Batería Arcana). Deaths go
  through `CheckRelicDeaths`, `SpreadPoison`, `ReactToDeaths`, `HandleEnemyDeaths`. `FusionStrikes` lists the hits for the scene.
* **Fixes the fusions needed:** Juego de Manos skips any card with the `SleightOfHand` command (a fused one would fetch itself
  back for free); Agotar is decided by the parts (`CardFusion.Exhausts`; a fused power never exhausts); fused ids never end in
  `_base`, so the Lima de Hierro never takes one.
* **Relics** (`Domain/RunState.Fusion.cs`): the parts stay in `OwnedRelics` (every effect asks for its own tag) and are
  promoted to one grade over the best of the two (`OwnedRelic.Promote`, Diamante at most); `RelicSlots` groups them for the
  lists (`RelicSlot`: counters, viewer, combat HUD, tooltip). A spent Ankh / Escudo Espectral gets the uses of its new chroma, a
  used Vale stays used. `FusionUnchangedTags` lists the 33 relics whose effect does not grow (on/off, pickup-only, the Vale and
  the two fusion relics); `RelicFusionGain` says "×2", "2 usos" or "sin cambio".
* **Limits and prices:** one card fusion and one relic fusion per floor (`CardFusionFloor`, `RelicFusionFloor`); fused things
  only again with the Uróboros; the Piedra Filosofal lifts the floor limit (`FusionContent`, legendary, neutral, menu run only,
  faces in `Data/synergy.json`, icons in `Relics/relics.png` by `synergy_relic_icons.py`). Prices: cards 75 + 25 × the rarity of
  every part, relics 100 × it; Máscara del Ladrón, Tarjeta de Socio (first fusion of the room), Hucha (counts as a shop).
* **Ceiling:** `CombatState.MaxResolutionsPerPlay` = 4096 layer resolutions per play (casts × Combo/Despojo repeats × turn
  parts) and the same per turn start; `RepeatCondition` reads only the layers of its condition (`CardDefinition.LayersFor`,
  computed once); `Upgrade()` is memoized on the (immutable) card; fused faces are built once per id (`GameData.Card`).
* **Checkpoint:** `RunSave` version 3 (2 still loads): fused cards save their parts, relics their fusion group, the floors of
  the last fusions.
* **Faces** (`Presentation/Data/FusionFaces.cs`, `CardWidget`): texts of the parts in order, keyword lines merged ("+5 de daño"
  + "+6 de daño" = "+11 de daño"), the target of the part that aims, the parts' still illustrations as slanted panes (up to four,
  "+N" for more; 2026-11-29: each picture covers the window and leans towards its pane, the two sides interleave in a Bayer 4×4
  dither along the cut with the fusion's pink light, and `CardWidget.DrawFusionSeams` draws live over the face a crackle along
  each seam whose bends jump 12 times a second, motes running down it and a star that flares now and then, deterministic per
  card id, dimmed on unplayable cards), up to 10 lines with the narrow pixel face when they do not fit; a fused power adds
  "Al jugarla y cada turno, al azar: …" (`TurnPartLine`). The tooltip lists the parts; `PowerText` describes fused powers.
* **La Alquimista** (`Tools/VfxLab/alchemist.html` → `export_alchemist_art.py` → `Resources/Game/Alchemist`): drawn with the
  mandatory method (one label map per frame, one outline): teal head wrap with brass goggles and a knot whose tail hangs behind,
  plum braid, shadowed face with pink eyes, indigo coat with a high collar, leather apron and pocket, belt with a buckle and a
  vial, boots, the sleeve written per frame as a curved spine with its widths and the cloth that drags under it, the hand
  holding a round flask of glowing pink brew. Six clips like El Brujo: idle 24, talk 12, greet 14, cast 18 (the fusion, burst
  on frame 9), no 14, ponder 24; halo sheet. Her alembic is code-drawn (`AlchemistAlembic`). Lines, speech and pose in
  `AlchemistNpc.cs`; the room in `FusionScene.cs` (tabs Cartas / Reliquias, pick two, "A + B → result" with notes and price,
  the fusion show). Map icon "Fusion" in `map_icons.py`.
* **The fusion show** (reworked 2026-11-28, `ForgeFx`): while she lifts the flask the two things lift, tremble and give off
  pink motes, motes run along the paths they will fly and stars close in on the veiled result; on the release frame they
  fly (`FlyT` 0.5 s, `fusion_swirl`) on two curves, the first over the top and the second under, accelerating, shrinking,
  turning ±16° and leaving two pink afterimages, gone just before they meet. On impact (`fusion`): a short panel flash, the
  result pops and jolts, two rings, thrown stars, a light sweep, motes and "¡Fusionada!" jumps in. Relics fly the same way
  (scaled and turned with a canvas transform).
* Tests: `FusionTests` (EditMode, 13): every card pair (16 471, plain and upgraded) fuses, keeps every effect and plays in a
  fight; deep fusions; fused powers on play and at the turn start; the exploits closed; every relic pair (13 530) fuses one
  grade up, saves and fights; Diamante is the top; limits and the two relics; prices; the room on every floor and never on
  the original roster; time budgets for the worst stacks; every fused face; the room's flow; her lines fit.

## Active powers on screen (beyond the original)

The "PODERES ACTIVOS" row of tiny cards is replaced by Slay the Spire-style badges under
the hero's statuses (`Combat/PowerBar.cs`): one badge per card with its art, "×N" for copies
(golden 2, diamond 3), a gold rim for chromas, a pop with "+N" when a power or a copy
arrives, and a flash when it acts (turn-start powers when your turn begins, Piel de Acero at
the end of the turn, Sombra Gemela when it multiplies). Hovering a badge shows
`Tooltip.Power` beside it with the card at full size: what it does with the copies in play
and live numbers (`Ui/PowerText.cs`, one line per power), how copies stack (add, multiply,
or "no suman"), and its state this turn (Sombra Gemela ready/used, Ritmo Letal, Cadena
Perfecta count). The hero quick look lists the powers, the inspect panel has one panel per
power, and power cards say they stay next to the hero.

## A fight that can be followed (beyond the original, 2026-12-24)

* User: «el texto [de las cartas] siento que cambia de tamaño y no sale completo […] no queda del todo claro lo que está haciendo
  el usuario o lo que están haciendo los enemigos sobre ti […] sobre todo con cosas locas como el mago […] que haya indicadores
  visuales que se agrupen de manera correcta donde tengan que ir».
* **One kind of letter on every card.** The rules text is always `FontRegistry.Card` (Jersey 15, OFL; `Tools/ExportCardFonts.py`), drawn
  at half size on faces that are always rendered at ×2 or ×4. `CardWidget.LayoutText` centres it in the panel, makes the rows beside
  the damage and block circles narrower and never leaves a tiny word alone; `AbilityLines` writes short sentences ("32 de daño.",
  "8 de escudo."). Every card, upgraded, golden or diamond and with every keyword lit, fits whole in those letters
  (`CombatClarityTests`); only fused cards and absurd numbers may use `CardSmall` (Jersey 10), and so do the names that do not fit
  the plate. A met keyword (Combo, Vacío…) is lit instead of being replaced by "¡Combo activo!".
* **Sharp in any window.** `GameBootstrap.TargetScale` draws the 1280×720 canvas at a whole multiple (×1–×3) that covers the window
  and reduces it; at 1080p it used to be stretched from 720p.
* **The enemies act one after another.** `CombatState.Filming` keeps a `TurnFrame` (`Domain/TurnFilm.cs`) at every moment of
  `EndTurn` (poison, frozen, each blow, each action, the close). `CombatScene.Flow` plays them back: the one that acts is lit from
  below (red attack, blue block, gold buff, violet curse) and the others are dimmed; its banner says what it does while it does it;
  the life, block and statuses on screen are those of that moment, so each number falls with its blow; the others keep the intent
  they had announced and the next intents appear when the hero's turn begins. A click or a key plays it three times faster.
* **What is lost is seen.** The part of a life bar that has just gone stays lit a moment (`LagOf`), and it goes when the blow lands
  or the elements of a reaction clash (`Hold`, `TellReactions`), not when the rules resolve the play.
* **Each fighter has its own list.** Statuses gained or suffered are rows with their icon under each enemy and beside the hero
  (`FxLayer.AddRow`, `EnemyRow`, `HeroRow`); numbers and shouts look for a free place, so no word covers another
  (`FxLayer.Boxes` for the tests). The banners sit between the hero and the enemies, two at most, never the same one twice.
* **Reactions** go one at a time on each enemy: the element it carried leaves its badge, the new one arrives from the hero's side, they
  clash, and the icon on its disc, the name and the result belong to that enemy. A golden card waits for the reactions of a cast
  before the next one (`PlanCasts`). The element an enemy carries only tints the floor; an enemy about to react is lit and beats.
* **The card played stands between the fighters** while it does what it says, then goes to the discard pile, to the powers row or to
  ashes (`ShowPlayed`).
* The toad's hurt pose had a stray stick drawn over its mouth: erased from `Enemies/toad_new_sheet.png`.

## Everything that acts is seen, and money and floors from the start (beyond the original, 2026-12-24, evening)

* User: «poner las reliquias doradas con un filtro · mostrar en las cartas que meten algo en tu mazo una carta emergente de lo que se mete · el paréntesis
  [de la destreza o la fuerza] como que confunde […] y no sepas dónde acaba el efecto · el diseño de la parte de atrás de las cartas está feo, igual me
  gustaría un rediseño de los sobres · Dagas Ocultas igual no se ve el ataque del todo claro […] una carta que hace que lluevan cuchillas cada turno y no
  se ve como animado · inicias con mucho dinero y ganar dinero cuesta mucho · los primeros pisos [son] muy fáciles».
* **Golden relics** have their own sheets, `Relics/relics_golden.png` and `relics_diamond.png` (same places as `relics.png`), baked by
  `Tools/GildRelics.py`: run it again whenever an icon changes. `Art.Relic(name, chroma)` and `RelicViewer.DrawRelicIcon(…, chroma)` draw them everywhere.
* **Back of the cards and packs:** new pictures (`Tools/PixelLab/card_back.py`, prompts in `docs/pixellab-workflow.md`); packs have golden and diamond
  versions and are drawn at whole multiples (`PackArt.Fit`). The draw and discard piles carry the same star.
* **Cards that bring cards:** `Domain/CardMakes.cs` says which cards a card or a relic brings; every tooltip shows them at full size beside the box with how they
  come in («Mete 3 en tu pila de robo:»), chains to their end, and the intent of an enemy shows the junk it will leave. When it happens
  (`CombatState.MadeCards`) the new cards show their face in the middle of the screen and fly into the pile (`CombatScene.TellMade`).
  `EverythingIsShownTests` plays every card: nothing may bring a card that `CardMakes` does not know.
* **The explanation of a card** (`Tooltip.Card`, `TooltipContent.Listed`) is a list: one effect per row, with its icon or a dot and air between them. The sum of
  a number is no longer a parenthesis in the middle of the effects but a box of its own, «De dónde sale el número»: «12 de daño = 5 de la carta + 4 de tu
  Ataque + 3 de tu Fuerza».
* **What strikes by itself is seen** (`Domain/SideBlows.cs`, `CombatScene.Blows.cs`). The rules mark every blow that is not the card's own (`Throw`) with who throws
  it; it flies from there (a Daga Oculta comes out of the draw pile face up and is thrown, Tormenta de Acero rains blades on every enemy, a relic shoots from
  its icon) and the life bar falls when it lands. The powers that act as a turn begins or ends (`PowerAct`) do it one after another, each with its badge lit, its
  name and what it did.
* **No card is mute.** The life a card costs her (it was never shown), what she heals, Destreza, Ataque, the mana and the draws of each cast of a golden card and
  the frost of Era Glacial are told; a card that moves nothing on the screen (Afilar, Hoja Envenenada, Turno Robado…) says its name and what it does
  (`TellQuiet`). `EverythingIsShownTests.EveryCardLeavesASignOnTheScreen` plays every card, plain and golden.
* **Money:** a run begins with 150 gold (it was 2 000) and every enemy pays 20 plus an eighth of its life (it was only the eighth: some 6 per fight on floor 1,
  now some 28). A purse of 2 000 saved by Pruebas before this change becomes 150 (`DevSettings.Apply`, key `economy`).
* **The first floors** are harder (`FloorCurve.EarlyLife`, `EarlyBlow`; `docs/enemies.md`). No card and no relic was weakened. The tests that compare the enemies with
  the Python original, or with their design numbers, use `[OriginalFloors]`.

## The floor in sight, plays that pile up, effects that grow and rare things that are rare (beyond the original, 2026-12-24, night)

* User: «para ver el piso en donde estás en combate · que puedas seleccionar cartas aun cuando hay animación de otra jugándose, simplemente que se apilen
  las animaciones · que los efectos que se vayan mejorando se vea visualmente que van mejorando, como la lluvia de cuchillos · hay que bajar las
  probabilidades de cartas raras y doradas junto con reliquias porque salen muchas».
* **The floor** is on the map button in the top bar of the fight («Piso N», `CombatScene.MapRect`, `PauseMenu.DrawMapButton`). It, or the key M, opens the map over the fight
  (`MapPeek`, user, 2026-12-25: «sigo sin ver un botón como para ver el mapa en combate»): the real `MapScene` in `Peek` mode, to look at, with her life of now, her relics and her
  deck; no room can be entered and the fight waits. M, Esc, a right click or «Volver al combate» go back. The buttons of a run are drawn by `SceneManager` over the scene, so
  whatever a scene puts in the bar is checked against them (`FlowAndGrowthTests.NothingInTheTopBarCoversAnythingElse`).
* **Nobody waits for an animation.** A golden card that is still being replayed steps back, small and half as fast again, when another card is played
  (`CombatScene.StepBack`, `behind`): only the last card played decides what the bars show, and what the ones behind have yet to take stays on the bars (`Hold`) until
  each cast lands, so a bar never climbs back. Each `Sequence` keeps its own copy of what the rules said (`Blows`, `Reactions`, `At`): the next play writes over
  the state's lists. Reactions of two cards on one enemy queue (`reactionsUntil`). At the start of her turn the hand arrives `HandWhilePowers` after the enemies,
  while her powers are still acting, and can already be used (`Picks`). Ending the turn is remembered until what is being shown is over (`AskEndTurn`, «TERMINANDO…»,
  ×1.8), and picking a card takes it back. Only the enemies' own turn and the end of the fight still wait.
* **What grows is seen growing** (`CombatScene.Growth.cs`). Every blow, volley, shield, status and buff is compared with what its card says when it is new (with
  the Ataque and Destreza the hero is born with) or, for a power, with the first time it acted in this fight. `Might` is how many times it has doubled (0-5) and
  goes to `CombatFx`: Tormenta de Acero rains 6 blades and 4 more each time it doubles, bigger, golden and then red-hot; a Daga Oculta brings others in a fan; a
  blow cuts more times, crossed and wider; a spell opens more rings; a shield and the arrows of a status are bigger and more; from twice as strong a wave runs along the
  ground and from four times the screen shakes. The badge of a power gets a golden stud each time it doubles (`PowerBar.Studs`), red-hot from the fourth.
* **Rare is rare.** `RunState.BaseRarityWeight` is 54/20/6/1.4/0.3 (it was 50/28/14/6/2) and the stellar pull 0/60/25/7/2: with the luck a hero is born with, Rara or
  better goes from about 34 of each hundred to about 16, for cards, shop, chests, packs and the gacha. Goldens: 2 % of cards and 3 % of relics and packs
  (`Tuning.GoldenChance`; they were 5, 8 and 6). The relics of an elite and a boss roll with 5 and 15 more luck (`WonRelicLuck`). How many relics a floor gives has not
  changed, nor has the rarity of the events (`EventRarityWeight`). Tests that compare with the Python original use `[OriginalOdds]`.
* **The climb** is a little softer from floor 3 on, so that a run gets as far as before without those cards (`docs/enemies.md`). Floors 1 and 2 are the same.
* `Editor/PixelArtImporter` imports the packs with hard edges: it was still smoothing them, as the old ones needed.

## Trying things out: reset, starting deck and collection (beyond the original, 2026-12-25)

* User: «quiero que en el apartado que te permite cambiar las estadísticas haya un botón como de reseteo […] para ir probando cómo funcionan diferentes cartas; añadirle un
  selector de cartas para empezar y ver cómo son las sinergias […]; un apartado para ver la colección y otro para armarte tu mazo inicial».
* **Pruebas** (`DevSettingsScene`, laid out again with the kit): the button «Restablecer todo (N)» (key R) puts every knob back to normal play and becomes «Deshacer»; a knob away
  from its value is marked in gold and has its own arrow back (Supr on the selected one). `Tuning.ResetValues` keeps the starting decks, which have their own reset.
* **Mazo inicial** (`StartDeckScene`, from Pruebas): each hero's starting deck out of any card of any hero, normal, upgraded, golden or diamond, up to 200 cards
  (`Tuning.MaxStartDeck`). Click adds, right click takes out, Shift by fives; «Mazo normal», «Vaciar» and «Jugar con este mazo», which starts a run at once
  (`SceneManager.BeginMenuRun`). An empty deck, or the very cards she always has, is her normal start. The decks are `Tuning.StartDeck` / `SetStartDeck`, saved in `dev_settings.json`
  (`start_decks`) by the code of each card (`RunContent.CodeOf` / `FromCode`: `a_furia`, `a_furia+`, `a_furia+:golden`). `RunState` deals the deck, the character
  selection says who does not start as always, and such a run counts as `tuned` in the telemetry.
* **Starting relics**, in the same screen (user: «ponlas»): any relic, one of each, normal, golden or diamond (`Tuning.StartRelics` / `SetStartRelics`, `start_relics` in the file,
  `RunContent.RelicFromCode`). `RunState` gives them before it draws the first map, with everything they do when they are picked up, and she starts with full life.
* **Colección** (`CollectionScene`, from the main menu and from Pruebas): every card and relic of the game. A click opens a card large, as it is and upgraded; ←→ go to the next.
* Both screens are round `CatalogView`: filters by hero, type, rarity and 23 mechanics (`Catalog.Mechanics`: a regular expression on the rule text), how the card is shown, and a search
  that needs no click: typing searches, accents do not matter. `Catalog` lists everything by itself, so a new card or relic appears there with nothing else to do; what is only
  created by others (`CardMakes`) is under «Creadas». A face is painted the first time it is seen, three per frame, so scrolling never stops.
* **It opens at once and does not stop** (user: «el rendimiento de la colección baja mucho al abrirlo»). Opening it used to read 556 entries and load 62 MB of illustrations in seven
  frames, and as much again for every row scrolled. Now the main menu reads the catalogue, three entries per frame (`Catalog.Prepare`); the illustrations come in the background
  (`ITextureStreaming`, `UnityRenderBackend.Request`: `Resources.LoadAsync`), two asked for per frame and six on their way, and a card lies face down until its own is here; the
  ones not seen for longest are let go over 90 (`CardArtAnimations.Trim`), so the whole wall is never in memory. A golden card in the wall shines without sparks (`calm`) until the
  mouse is on it, and the words of these screens have one shadow instead of a whole outline (`MenuRoom.Label`): Pruebas went from 9541 quads per frame to 3129, the golden wall
  from more than 470 batches to about 160.

## On a phone (beyond the original, 2026-12-25)

User: «podrías hacer la versión ya para jugar en celular». Android, ARM64, IL2CPP, landscape. The same screens, rules and canvas (1280×720, aspect-fit); what changes hangs from `Device.Touch`
(fingers) and `Device.Small` (little memory), which `GameBootstrap` sets from `UnityEngine.Device.Application.isMobilePlatform` (the Device Simulator counts) or on the first touch.

* **Fingers** (`Presentation/Core/Fingers.cs`, pure): `FingerInput` turns one finger into the mouse events the screens know. Landing = pointing; a tap = a click, but where there is an explanation
  (`Tooltip.Shown`) or a `Scene.TapKey`, the first tap only shows it (`TapStyle`: LookFirst by default; LookAndAct in the rewards, where picking can be changed; Act in the collection, the starting deck and the
  piles). A finger that stays only looks. Sliding sends `Wheel` events with `Pixels` (`InputEvent.Travel`), then glides; `Tooltip.Hush` meanwhile. `Touchables` collects the buttons as they are drawn, so a tap
  up to 26 px beside one goes to it; cards are solid (never snapped away) and modal panels call `Clear`.
* **A fight** takes the fingers itself (`Scene.OnFinger`, `CombatScene.Touch.cs`): slide along the hand to look, drag up to play, or tap an enemy / the card again; long press inspects.
* **Reading**: explanations are drawn 1–1.5 times as large, as large as they fit beside what they explain (`Tooltip.DrawForFinger`); the card of the hand that is up is 1.5× and its explanation stays on the hero's side
  (`DrawIn`). Key caps are not drawn and hints speak of touching (`Device.Say`). Two fingers enlarge the canvas (`Runtime/TouchBridge.cs`, `Viewport`, up to 2.5×). `Scene.TextBox` opens the phone's keyboard.
* **Memory**: `Presentation/Data/PhoneTextures.cs` + `PixelArtImporter`, only while the active target is Android: the big sheets go in ASTC 4×4 (a quarter; mean error under 3/255), and the sheets that a PixelLab one
  replaced are left behind (32 px). A phone keeps 8 enemies (`Art.TrimEnemies`) and 110 animated cards. `GetVersion` is not raised on purpose: nothing changes on the computer. The first APK writes the Android settings in the
  `.meta` of every sheet and sound (they are kept in version control, so the next ones are quick).
* **APK**: `Assets/Editor/AndroidBuild.cs` (menu, or a file `Temp/build-android.request`), icon in `Assets/Icon`. Signed with the debug key of the computer that builds it.
* Tests: `TouchTests` (a run of three rooms played only with taps, random fingers over every screen, every card explained inside the screen, no used sheet left behind).
* Not done: there is no saved run (the original has none), so closing the app ends it; iOS.

## What a card says and what an enemy suffers (beyond the original, 2026-12-25)

* User: «que cuando le vayas a infligir más daño a un enemigo por algún efecto como Vulnerable se te marque de alguna forma […] es información útil para planear sus turnos»,
  «hay cartas que en la descripción no te salen lo que hace la carta completa», «de dónde salen los números siento que sobra» and «siempre en las cartas de elementos poner la guía».
* **The rules know it** (`Domain/WeakPoints.cs`): an enemy says what makes every blow hurt it more (`Weaknesses`: Vulnerable, Marcado, Tierra, Cristal de Escarcha, Era Glacial), and as blows land it adds up what each
  one gave (`Opened`; `PlayResult.CastOpened` per cast, `SideBlow.Opened`). `BlowAgainst(card, target)` is what one blow would do before the block. No rule changed.
* **The screen** (`CombatScene.Openings`): a tag over the life bar of whoever suffers more ("+50 %", "+3", hover: why); with a card under the pointer or in the hand, over each enemy it would hit the life it would take, orange when
  a weak point adds to it, a skull when it kills and its block when it only takes that, and the piece of the bar it would take; pointing at one, the card shows its real number and the bubble says how much each weak point adds; and the number that
  jumps is orange with the broken shield. It is the play itself on a copy of the fight (`ElementPreview.Preview`); if it drew lots and other lots give something else (`Uncertain`), nothing is promised.
* **The whole card**: the face and the explanation say the elements it applies, the mana it gives and its keywords (`Reacción: +1 de maná`); the box below only says what the word means. 132 faces had shorter words than the rule and now
  carry the whole rule; the ones where it does not fit were written again (two were wrong: Moneda de Sangre said 3 of life for 2 and Contagio left out its 8 of Veneno).
* **Guide of reactions** in the explanation of every card that applies or names an element, the ones of its own element first. It replaces the box of each reaction and the lists inside the box of each element.
* **Where a number comes from** is an option of Ajustes, off by default (`Preferences.ShowSums`).
* The explanation of a card of the hand stays below the life bars, in two columns and, when there is no room at its right, one on each side of the card (`Tooltip.Low`).
* `OpeningsTests` (9 EditMode cases).

## The element of a card and the Fuego that burns (beyond the original, 2026-12-25)

User: "meterlo ahí y que tape la animación de la carta queda un poco extraño" and "con el fuego no se aprecia ver que el fuego es el que está infligiendo daño al final del turno".

* **A plaque on the bar of the frame** (`CardWidget.DrawElementPlaques`, `Plaques`, `Applies`): each element a card applies is said on a small plaque in its colour, mounted on the bar between the picture and the
  words: icon, name and how much ("Fuego +3"). It takes under 7 % of the picture's height, at its foot, and the words start under it. Two elements (a fused card) are two plaques with icon and "+3"; three or four, icon and number;
  the same element twice is one with the sum. It also reads the rules that apply an element by themselves (Convergencia, Gran Conjunción, Corazón Ígneo, Ventisca Eterna, Dragón); what depends on a condition
  ("Vacío: +2 de Agua") and "a todos" are only in the text. A first version, a small gem in the left rail, was rejected the same evening: "se sigue sin ver mucho y como que no se entiende".
  The live light of a fused card stops at the plaque.
* **The Fuego has a moment of its own.** The rules are the same; the film of the enemies' turn has two more moments (`TurnMoment.Burned`, `Settled`): the enemy's move ends (`Acted`), its Fuego burns it (`Burned`), then what it
  still does (`Settled`: Rito, Cicatrización…). An enemy without Fuego has the frames of before. `CombatScene.TellBurn` plays it in 0.72 s (`BurnBeat`): the element badge flares, a spark jumps from it, flames climb
  over the enemy (`CombatFx.Blaze`, painted by code from seven tongues, higher as the stacks double, two fires side by side under a big boss) with an ember light on the floor, and 0.2 s later the life goes, with
  the flame icon beside the number, "Fuego −6" in its list and the `card_burn` sound instead of a weapon's. The history has one "Fuego" entry per turn with who burned.
* The poison of an enemy is also named now ("Veneno −5", its icon beside the number), and the stacks on the element badge are bold and lighter.
* `FuegoBurnsTests` (6 EditMode cases).

## The places of the floors (beyond the original, 2026-12-25)

* User: «quiero que armes los fondos de los diferentes pisos para que haya variedad, pero que haya diferentes formas, o sea que en los pisos infinitos vaya cambiando […] que no se
  repitan». Every floor from the second on used the dungeon room, and the crypt of floor 1 was one picture.
* User, later: «agrega más lugares y más variantes, que llegue a millones», «tonos y eso».
* **One background for each floor** (user, 2026-12-28: «que los fondos sean una vez por piso […] y no esté cambiando, porque se hace un poquito pesado de que cambie a cada rato […] que dure todo el piso y ya»):
  `Places.Floor` gives the same place, architecture, weather, colour, light and great thing to every room of a floor, its boss, its shop and its events included. Before, each room drew its own form, weather and great thing.
* **They are painted by the game**, not stored: `PlacePainter` (`Presentation/Places`) draws each one from a seed, 640 native px wide and ×2, with the rules of `docs/art-style.md`
  (Bayer dithering, light from the upper left, light apart from paint). There are 28 places (`Place`), each with its own architecture in four forms and a great hall (`Hall`, a fifth form any floor can get; until 2026-12-28 it was only for the boss): crypt, cistern,
  citadel, forge, library, crystal cave, moonlit garden, ramparts, sunken temple, clockwork, astral void, volcano, desert tomb, cathedral, theatre, swamp, laboratory, prison, airship, hive, dragon boneyard,
  night street, throne room, hall of mirrors, mine, fungal forest, entrails of a beast and harbour. Windows, skies, horizons, columns, floors, fires, colours and things come from the seed too.
* **Which place** (`Places.Of`): floors 1-4 are where their enemies live (crypt, cistern, citadel, forge). From floor 5 on, odd floors (the citadel's enemies) go through the 16 cold places and even ones
  through the 12 hot ones, in an order of each run, and none comes back until its round is over (the first that returns, on floor 26 or later). This never ends.
* **What else is drawn, each thing apart** (`PlacePlan`): what has happened to the place (`Twist`: flooded, overgrown, frozen, haunted, crystal, burning, webbed, gilded, shattered, enchanted, toxic, buried) and, from
  floor 5 on, a second thing on top (`Second`, only pairs that can go `Together`); its colour (`Mood`, its own or one of 12 round the wheel) and its light (`Hour`: natural, vivid, faded, dusk, moonlit, blood,
  golden, jade, violet, ashen); its form, its weather (`Weather`, 13 and none, only the ones that make sense there) and the great thing that stands in it (`Landmark`, 24 and none:
  fountain, meteor, portal, bell, treasure…; only behind the fights: the shop, the events and the rest have their own things there, and are the same room without it).
* **How often**: a third of floors 1-4 are transformed, half of floor 5 and up to 90 % further down, and all from the second round on; two things at once go from 10 % on floor 5 to 70 % on floor 25. A place never returns
  transformed as the last time. No great thing comes back in twenty-four floors.
* **How many**: `Places.Combinations` = 321 571 250 floors anyone would call different, and on top of each the layout, windows, sky, horizon, floor, fires and small things of its seed.
  Measured over 2400 rooms (60 runs of 40 floors): none equal to another; the two most alike differ in 18 % of the picture, and half of them in 63 % or more from their nearest one.
* **Who asks for it**: the fights (`Backdrops.ForFight`); the reward, the shop, the events (`EventTheatre`) and the other rooms (`Backdrops.ForRoom`), behind their own dark. The crypt drawn by hand (`Dungeon/Floor1`) is the whole first floor of one run
  of each four. The menu keeps the dungeon room. Where each event was imagined (`place`, `weather`, `twist` in `docs/events-catalog.json`) stays in the catalog and is not shown.
* **What moves** (`PlaceBackdrop`): flames, glows, clouds, auroras, birds, fish, falls of water, lava and sand, gears, clocks, pendulums, kelp, books, fog, rain, snow and the air of each place. It only depends on the time.
* **Reading the fight**: the wall is darker behind the names and the intents, and a little behind the figures (`Calm`); nothing hot is under the feet (y 137-157).
* **Cost**: about 50 ms per picture in .NET, outside the main thread: the map paints the floor once, when it opens on it (`MapScene.PaintAhead`), and all its rooms use the same pictures. A frame costs the same as before (about 2100 quads and 130
  batches). The textures of a room go when its screen closes (`Scene.Closed`, `ITextureStreaming.Unload`).
* To add a place: a value of `Place`, its method in `PlacePainter`, and its list in `Places` (cold or hot). A weather, a landmark or a twist: its value and its case in `PlacePainter.Marks` (`Blow`, `Stand`) or in `Transform`; `Combinations` counts it alone.

## The game explains itself, and harder first floors (beyond the original, 2026-12-25)

User: «no entendieron bien del todo el tema de la fusión de cartas […] lo de la carta en blanco […] el tema de las habilidades también» and «los primeros pisos […] como que
son pues fácil, inclusive con el mago».

* **The guide** (`Ui/Guide.cs`): seven pages (`Guide.Lessons`: how to fight, the three kinds of card, the words of the cards, the rules of each enemy, elements, fusion, the Página
  en Blanco), each with a picture made of the real cards and sprites and at most five lines. `SceneManager.Explain` opens a page the first time its subject comes out: the first
  fight (two pages), the first visit to La Alquimista, the first Página or Tinta in the deck, two elements in the deck. Any usual way out closes it at once. The whole book opens from
  the main menu, the pause (**Cómo se juega**) and La Alquimista (**¿Cómo funciona?**). A new page only needs its `Lesson`, its picture in `GuideOverlay` and its line in `Explain`.
* **Notes in the fight** (`CombatScene.Notes.cs`): the first time a card with Combo, Vacío, Furia…, Agotar, Etérea or a Poder is in the hand, a note on the floor says it with that card
  («Si ya jugaste otra carta este turno, Finta hace también esto: +4 de escudo»). One at a time, two per fight; a touch takes it away and it blocks nothing.
* **The rule of an enemy** is announced as the fight begins: the bosses always, the normal ones the first two times they are met (elites, pairs and groups already were).
* What was explained is kept in `preferences.json` (`Preferences.Seen`, `Guide.FirstTime`); **Ajustes → «Explicar cada cosa la primera vez»** turns it off, and on again from zero. A
  `new Preferences()` (tests, tools) explains nothing; the file of a player does.
* **Texts**: La Alquimista says what she will do before she is paid, with the sum («Daño 18 = 6 + 4 de las cartas + 8 de tu Ataque, que se suma una sola vez»); the empty Página says
  that the Tintas write on it and the written one begins with «escrito:»; the Tintas name the Página en Blanco.
* **First floors**: only the plain fights are harder (`FloorCurve.FightLife`, `FightBlow`, `EnemyState.Edge`; numbers in `docs/enemies.md`).
* Tests: `GuideTests`, `FloorCurveTests`, `StrategyFacesTests`.

## The horde: 30 more enemies (beyond the original, 2026-12-25)

User: «sí agrega unos 30 enemigos más y repártelos», bosses, normals and elites. 89 → 119 enemies: 16 normals, 7 elites and 7 bosses, five for each of floors 1 to 4 and ten
that only come out from floor 5 on. Tables, statuses and measures: docs/enemies.md, «La horda».

* **Rules**: `EnemyCatalog.Horde.cs` (data, 12 groups, where they live: `Lives`, `EliteRoll`, `BossRoll`), `EnemyPatterns.Horde.cs`, `CombatState.Horde.cs`; what a blow does to them is in
  `HordeRules` (called by `EnemyState.Damage`). 20 new `StatusKind`s, at the end of the enum. A blow that depends on the fight declares `IntentExtras.Aim` and `AimHorde` keeps its intent up to date.
* **Shown**: every status that moves with a card is in `PlayResult.Ticks` (`HordeRules.Ticking`) and `CombatScene.ShowHordePlay` writes it beside its owner; what they do in their own turn is in
  `EnemyAction` and `AnnounceHorde`. `EnemyAnimator.Resting` is the loop an enemy goes back to (El Ciempiés, Bajo Tierra).
* **Tall enemies** stand nearer to the front (`CombatScene.Settled`) so that the head does not cover the name and the intent; it moves a few of the older ones some pixels too.
* **Bosses from floor 5**: those of the hall plus the three of the depths, never one of the last two (`RunState.FloorBossKey`). The boss of a given seed changes on every floor.
* Verified outside Unity: 1369 EditMode tests in .NET, the netstandard2.1 build and the software renderer. **Not done**: opened in the editor, whole runs measured.

## More enemies, strangers together and abilities that pile up (beyond the original, 2026-12-25)

* User: «necesito más variedad de enemigos» for the different floors, later mixed with others «que tal vez no tengan tanta sinergia», and «habilidades un poco más rotas» as the floors go down.
* **8 normals** (`EnemyCatalog.Variety.cs`, `EnemyPatterns.Variety.cs`, `CombatState.Variety.cs`): vela, mano, medusa, vudu, nevado, grimorio, vidrio and bombarda, each with a rule of its own, and 8 groups.
  81 → 89 enemies. The full tables are in docs/enemies.md, «Más variedad».
* **Malas Compañías** (`CreateMix`): from floor 3, two or three enemies of different places. **`EnemyTraits`**: from floor 5 normals and elites carry one more status of another enemy, two from 9, three from 13.
* **Rolls**: from floor 2 the floor's own enemies weigh double in single fights. `EnemyRoster.Original` is untouched (parity).
* **What a move does to its owner** (the wick, the needle, the flight) happens in `AfterActVariety`, after the `Acted` frame and in a frame of its own, so that the attack is seen whole first.
* An enemy that flees (`EnemyState.Fled`) is out of the fight but not dead: no gold, no death triggers, and the fight is won if nobody else is left.
* **Art**: made with the user's own sprite editor, not PixelLab (user, 2026-12-25): `Tools/SpriteEnemies` (`<id>.py` → `pack.py` → `<id>.sprite` → `export.py` → the game's sheet, halo and json). Voices: `sounds.py`.
* Verified outside Unity: 1327 EditMode tests in .NET, the netstandard2.1 build and the software renderer. Not opened in the editor yet. Floors 5+ have not been measured with the bots.

## Breaking the game: the Multi, 72 cards and 33 relics (beyond the original, 2026-12-26)

User: «diseñame más cartas y más reliquias para todas las clases […] son para romper el juego […] multipliquen cosas como stats […] abusar de maná […] cartas que generan otras cartas
que sean más poderosas», no more drawing. The designs were shown first and approved as they were («yo veo bien todos los apartados […] prográmalos»). 24 neutral, 15 mage, 16 warrior and 17 rogue
cards, five more that only come out of others (`BreakerContent.Grown`, `Tokens`) and 33 relics. Only the menu run offers them. Data: `Domain/BreakerContent.cs`; words: `Data/breaker.json`.

* **The Multi** (`CombatState.Multi.cs`): kept in hundredths (`BreakerContent.One` = 100 = ×1; `Numbers.Times` writes it), so that ×1,5 is exact. Everything is added first (Fuerza, relics) and then multiplied. It starts
  every turn at ×1 (Nota Sostenida: half of it stays; Metrónomo, Multi a Crédito, Pira, Cartera Vacía and Caja Fuerte start it higher). The blows that are not a card's own (`Throw`: powers, relics, soldiers) don't carry it, but
  Todo Cuenta (`Everything()`) takes it for one card to block, heals, Veneno, elements, Soldados, Carga and gold, and the Altavoz takes half of it to the block. `CardBonuses` counts it: the number on the card is the number of the blow.
* **Críticos**: ×2 (Ojo de Vidrio ×3) over the Multi, with Suerte as the chance (over 100 % there are double ones); only with Dama de la Suerte or the Dado de Marfil. A preview only counts the sure ones (`sureCrits` on the clones).
* **Todo o Nada** plays the blow on a clone first (`TryGamble`) to know whether it kills.
* **Grown for the run** (`RunState.Breaker.cs`, saved in `RunSave`): the pup and the spark (`CardDefinition.Growth`), La Quimera (`CombatState.Digest`: damage, block and commands of what it ate; from cards of X, Agotar or that can't be fused
  only the numbers), the maximum life won, the price of Comprar la Victoria, the best blow (Libro de Récords), what was left over (Eco Lejano). Cards that leave for good go through `GoneForever` and `SettleDeck`, never under `MinDeck`.
* **Created cards** go through `Create`/`Making` and `CardMakes` (the explanations show them); the Huevo de Cuco gilds them there (`Hatched`).
* **Order of Dos en Una**: pairs melt when a card reaches the hand (×3 numbers, the cheaper cost); `Unfusible` lists what never fuses in La Alquimista (choices, whole-hand cards, the ones that grow).
* **Seen**: `CombatScene.Breaker.cs` has the words, the light and the history line of every event (`BreakerText`; a test asks for all of them), the counter by the mana (`DrawMulti`: red over ×8 or so, sparks, a punch when it grows, a
  tooltip) and the choices (`BreakerPick`). What happens as a fight begins (the echo, the first Multi, the first rule) is shown by `ShowOpening`. The relics lent or sacrificed in the fight change the relic bar at once. The guide has a page
  (`Guide.Multi`), which opens in the first fight where the counter shows.
* **Gemelo Malvado**: one more enemy in plain fights (`WithTwin`) and a second card step in the reward (`CombatRewardScene(second:)`; the tracker says «Otra carta»).
* «Cuenta Atrás» of the design is **Tres, Dos, Uno**: an enemy status already had that name.
* **Measured** with the lot in the pool (`RunBot`, a middling player, 60 runs per hero, before → now): floor 1 passed W 70 → 73 %, M 50 → 48, R 83 → 82; floor 2 53 → 55, 22 → 22, 57 → 55; floor 3 53 → 48, 15 → 15, 38 → 35.
  The same within the noise (about ±6): being there, it does not make a run easier or harder.
* **Starting with a whole strategy** (a better player that tries its turns out, 40 runs, floor 4 passed): Warrior 63 % → El Titán 83, cards that grow 88, the Multi cards alone 50; Rogue 45 % → gold 70, luck 50; Mage 23 % → mana 20
  (78 % instead of 53 on floor 1). So the loose Multi cards need something that keeps the Multi, and the mage's engines are still not felt by a bot that does not wait for its moment. Also tried and level with the start: ice, chain reactions, Veneno, Dagas.
* **Raised after measuring** (the designs had less): Reactor costs 1 (2), Sobrecarga costs 0 (1) and upgraded triples, Rayo de Maná 8 per mana (6), Ecuación doubles from 4 (5), Reacción en Cadena ×2 (×1,5), Cero Absoluto freezes from 6
  (10), the Daga Maestra does twice the five (once), and the twin of Gemelo Malvado comes with 40 % of its life (with a whole one 92 % of floor 1 fell to 30 %; now it is 57, still a gamble).
* **Harder to find after measuring**, with the same effect: alone, these relics took a warrior past floor 3 in 92-100 % of 24 runs (67 % without them): Metrónomo is Legendaria (Rara), Talla Gigante Épica (Rara) and Cuaderno de Prácticas Rara (Común).
* Art: `Tools/VfxLab/breaker_art.py` .. `breaker_art_6.py` (77 illustrations; `export_game_card_art.py --only <module>` draws only some), `breaker_relic_icons.py`, `breaker_status_icons.py`, then `Tools/GildRelics.py`.
* Tests: `BreakerContentTests`, `BreakerFacesTests`; the counts of the older tests were raised. Verified outside Unity: 1465 EditMode tests in .NET, the netstandard2.1 build and the software renderer. Not opened in the editor yet.


## Quicker taps, a page for every room and upgrades that raise what is inside (beyond the original, 2026-12-26)

User: «cuando doy doble clic en el tesoro, no me lo toma automáticamente», «dándole doble clic […] para que se sienta bien rápido el juego», «la ayuda del clic […] interfiere con las acciones»
(on the phone; the mouse was fine), «agregar tutoriales a los que faltan […] solo una vez […] y que se pueda volver a ver» and «que también puedan subir números internos […] en lugar de ser 2 de fuego
hagan 3 […] y así con todas».

* **Two taps always act** (`Core/Fingers.cs`): the second tap within `Twice` seconds and `Near` pixels of the first acts even if the finger slipped or an explanation is over the thing. A tap on an explanation
  only closes it (`Mode.Shut`). Where there is no list to drag (`Scene.Slides`) a tap forgives `Slip` pixels. A finger that stays only reads.
* **The treasure** takes the relic with the second click (`TreasureScene.Picked`); **a pack** marks a card with the first click and adds it with the second (`PackOpeningScene.Selected`; ← →, 1–N, Tab, Enter, O).
* **The explanation keeps off the choices** (`Tooltip.Draw(…, clear)`): a screen says which strip is free (`TipArea`) and the boxes go there, in columns, or at both sides (`Spot`, `Spread`, `Around`); what does not fit is «+N más».
* **The guide has a page for every room** (`Lesson.Room`): map, reward, treasure, shop, El Brujo, La Alquimista, events, gachapón, purge. One picture and three points. `SceneManager.RoomPage` says which one goes with
  a screen; it opens on the first visit (the reward, when its cards are out), never two groups of pages in the same screen (`explained`), and the pause menu opens the book on it. The book has two lists, Combate and Salas.
* **Upgrades** (`Domain/CardUpgrades.cs`): they give what they gave (+3 or a third of the damage and the block, 1 less mana or a card) and now also raise by a third the element, what the condition adds and the number of the
  rule, or lower it when it is a «por cada N». `Grows` and `Shrinks` have the kinds with an amount, `Hidden` the ones whose number lives in the rule (amount 0: the plain card; the rule reads `Or(n, plain)`). Lost life and
  Heridas never go up. 98 of 401 cards have no number to raise and only get cheaper or draw one more.
* **Their words** are in `Data/upgrades.json` (id → `texts`, `short`, `notes`, the text of a condition, `change` for El Brujo when the numbers alone do not tell it); `GameData.ApplyUpgrades` builds `CardInfo.Plus` with them.
  A new card with a number in its rule needs its kind in `CardUpgrades` and its words there; the tests ask for both.
* **Powers**: an upgraded power that does more has its own badge (`CardUpgrades.Apart`), and `PowerText` writes its numbers with `V(plain, upgraded)`.
* **Saved games**: a card upgraded before this gets the new numbers when it is loaded (`CardUpgrades.Renew`), so it does what it says.
* Tests: `UpgradeTests` (the card says its numbers, they fit, nothing gets worse, and each rule is played with the old and the new number and must end differently), `GuideTests`, `TouchTests`, `TreasureLayoutTests`,
  `CardHoverAndTooltipTests`. Verified outside Unity: 1483 EditMode tests in .NET, the netstandard2.1 build and the software renderer. **Not done**: opened in the editor, a real phone, balance with the bots.

## Two rooms that sell, a Multi that is spent and harder floors (beyond the original, 2026-12-26)

User: «una tienda aparte que venda cartas y sobres […] y el otro que sería de puras reliquias, que serían los gachapones […] una variedad de sobres, unos 5 y unas cartas», «multi está rotísimo […] que dure
todo el turno […] y aparte hay cartas que cuestan 0», «sí hay que o subirle el poder a los enemigos» and «como que se mete otra carta».

* **The shop** (`RunState.PickTraderStock`, `ShopScene`): five loose cards of the hero (all different, the last one Rara or better) and five packs, all different. A card costs 40, 60, 110, 180 or 300 by its
  stars, twice as much golden and three times diamond (`RunState.CardPrice`); it goes to the deck at once. Máscara del Ladrón and Tarjeta de Socio count as before.
* **Three new packs** (`PackTheme`): Sobre de Poderes (only Poderes, 100), Sobre del Héroe (no neutral cards, 90) and Sobre a Medida (120): cards of one strategy, the one the deck holds the most cards of, or
  any if it has none (`RunState.TailoredStrategy`, `StrategyContent.StrategyNames`). `PackOffer.Strategy` carries it to `PickPackCards`. Their art is made by `Tools/VfxLab/export_shop_packs.py [--check]` from the
  Sobre de Magia. The original roster keeps its four packs (`RunContent.OriginalPacks`) and `PickShopStock` keeps parity with Python.
* **Relics are only in the machine, by pulls** (user, the same afternoon: «nada más son con tiradas, no compradas»): none is sold as it is, neither here nor in `GachaScene`. For a few hours the room of the
  machine had three in sight at 150 (`RelicShowcase`, removed). The Vale de Descuento now pays for one pull of either kind (after the free one of the Moneda de Dos Caras), and the Tarjeta de Socio halves the first
  purchase of each shop and the first fusion of each Alquimista, which its text now says.
* **The Multi is spent** (`CombatState.SpendMulti`): every Ataque takes half of what the Multi it struck with passed ×1 by; under ×1,1 it is ×1. A card cast twice spends once, and what the card itself raises stays.
  **Nota Sostenida** now also keeps the Ataques from spending it (`MultiHeld`). The counter says where the next Ataque leaves it (`MultiAfterAttack`), and the page of the guide has a new id so that it is shown again.
* **Harder floors** (`FloorCurve`): the first is as it was; life ×1,75, ×2,25 and ×2,9 on floors 2 to 4 (×1,6, ×1,8, ×2,05), blows ×1,6, ×1,95 and ×2,4 (×1,5, ×1,65, ×1,85), and from the fifth +23 % and +14 % a floor
  that keep growing (20 and 12).
* **A card that turns into another is told** (`ChangedCardOverlay`): the Semilla Dormida, the wolf and the Chispa Estudiosa open a notice with the old card and the new one after the fight; it was a small line one
  could miss, and an unknown Legendaria was in the deck.
* **Fixed**: two copies of the same power, one of them upgraded, shared a counter in the bar and the «+N» of one kept jumping (`PowerBar.KeyOf`); the page of the map said that the rooms one does not choose are lost
  when leaving them: they are lost when the boss falls.
* **No card is duplicated**: 290,000 random plays (every card, plain, upgraded and golden, with random relics) never left a card in two places nor made one that its text does not say. A golden Poder is cast twice.
* Measured with the bots, see `docs/enemies.md`. Tests: `ShopLayoutTests` (both rooms), `MerchantTests`, `TouchTests`, `BreakerContentTests`, `GuideTests`, `UpgradeTests`. Verified outside Unity with .NET and the
  software renderer.

## A general balance and floors for each kind of player (beyond the original, 2026-12-26)

User: «haz un análisis […] de lo que está fuerte, de lo que está débil […] sí va tocando aplicar nerfeos y tal vez buffos […] reliquias y cartas» and «que se nivele el juego con el nivel de los
jugadores […] los primeros 3 pisos […] que les cueste [a los novatos] […] jugadores medios deberían llegar relativamente cómodos o morirse en los terceros pisos, y ya los maestros […] llegar sólidamente la mayoría de
partidas». So this once strong things were made weaker; from here on the rule of «Numbers without a ceiling» stands (raise what is weak).

* **Measured first**: every card (396) and relic (255) alone, plain and upgraded or golden, in the small deck of the first floors, 60 fights each at the height where that deck starts to lose, played by a novice (one card
  ahead) and by a master (whole turns, a planned deck). Epic and legendary ones stood out little over the rest: the mean of a Rara was that of a Común. The ones that came out weak were measured again among six cards of their own
  strategy (40 fights): what is good there was left alone (Quemar las Naves, Pira, Todo el Arsenal, Nota Sostenida, Corazón de la Bestia…).
* **What was made weaker**: only what was far above its rarity for *both* players. What only a master makes shine stays (Colada de Acero, Los Cinco Sellos, Números Locos, Esperar al Alba). Nothing of the mage, the one who
  falls first. Mercenario (Épica now; 12, was 25), Maestra de Dagas (costs 2, hides 2), Último Asalto 10 (20), the chain of Hierro en Bruto 10 and 22 (14 and 30), Racha (Rara now; 2, was 3), Verdugo Impaciente 34 (42), Desenvainar
  draws 1 (2), Contagio 6 (8), Mangual 3 (4), Ficha de Dominó and Lanzar la Daga 3 (4), Sin Armadura ×2 (×3), Ejecución 40 and 25 % (50 and 30 %), Mazo Impecable 42 (55).
  Relics: Corazón de Piedra +60 (+120), Fuente de Hierro a quarter (half), Bote de Pegamento ×2 (×3), Farol de Vigilia 7 (14), Frasco de Veneno 2 (3), Saco de Arena 5 (8), Brasero 5 (8), Lanza de Ruptura 6 (10), Péndulo 4 (6),
  Pañuelo Envenenado 3 (4), Corazón de Titán 4 (5).
* **What was made stronger**: some seventy cards weak alone and weak in their strategy, above all Raras and Épicas, with a higher number, a little block or one mana less, never with more draw («ya hay bastante robo»). Cards that
  did nothing without another piece now bring a little of it: Ceremonia de Ascenso and Todos a Una bring 2 Soldados, Rompemontañas 15 de Carga, Resorte 8, Cóctel 3 de Veneno, Dama de la Suerte 10 de Suerte. Thirteen relics too
  (Quintaesencia ×2, Daga del Juramento ×5, Hilo de Araña 24…). El Mago begins with 75 of life (60).
* **The floors** (`FloorCurve`): life ×1,3, ×1,45, ×1,8, ×2,4 and blows ×1,2, ×1,4, ×1,65, ×2 on floors 1 to 4; from the fifth +28 % and +16 % a floor that keep growing (they were 23 and 14). The first three came down a little
  because what carried a new player through them is weaker now; the climb after them is steeper.
* **How far each one gets** is in `docs/enemies.md` («Cada jugador, su piso»).
* **Saved games**: `RunSave.balance` says under which numbers a checkpoint was made; an older one gets the new numbers of the cards in `Domain/Rebalance.cs`, so that they do what they say (chroma, growth and being upgraded stay), and
  a relic that gives less life than before no longer makes the checkpoint invalid. The next time the numbers of a card change: raise `Rebalance.Current` and add its id to `Changed`.
* Fixed on the way: the page of an active Cadena Perfecta and the note of an upgraded Palanca counted with the numbers of the plain card.
* Tests: `RebalanceTests`; the numbers of a good many tests; `PythonOriginal` leaves out of the parity fixtures what changed. Verified outside Unity with .NET and the software renderer.

## The Soldados are seen striking, and the map takes one tap (beyond the original, 2026-12-27)

User: «el tema de los soldados con la guerrera, como que no queda claro el daño, como cuando antes estaba el fuego […] habría que añadir una especie de
animación del soldadito […] como pueden crecer un montón, pues que haya unos poquitos, para el tema de rendimiento del celular», and «que no haya una especie
de hover cuando das clic en el mapa, porque como está […] al lado qué significa cada icono, y sí molesta».

* **What was wrong:** the blows of the Soldados were a plain «−4» over each enemy with the same ring of light, mixed with the first enemy's move, and «Cae un
  Soldado» was written as the turn began, before any blow. Soldados were never drawn.
* **They strike in a moment of their own** (`Fx/Legion.cs`, `CombatScene.Legion.cs`): a few run out from behind her, leap on whoever they strike and bring the
  sword down; then the life goes, with the helmet beside the number and «Soldados −6» under the enemy. The first enemy acts once they are done (about one
  second more at the end of the turn; a click or a tap hurries it like the rest). A banner says how many there are and what they took.
  The Capitanes do the same, bigger and in gold, and so do the cards that send them (¡A la Carga!, Todos a Una), golden ones cast by cast.
* **Few, however many she leads:** at most 6 on screen per charge, 4 on a phone (`Legion.Most`, `MostOnAPhone`); up to that number, exactly the ones there are.
  All come from one 720×320 sheet (`Heroes/legion_sheet`), so they are drawn in one batch. The number is always the whole of what they took.
* **The one that stops a blow for her** steps in with his shield up and falls when that blow lands, and only then «Cae un Soldado» is written.
* Rules: nothing changes, not even the dice. `CombatState.Went` / `TellRanks` note the Soldados as one `SideBlow` per enemy (`SoldiersId`, with `Count`: how many went for
  it). The history says who they struck.
* Art: `Tools/SpriteEnemies/legion.py` draws `soldier.sprite` and `captain.sprite` (the user's editor) and exports the sheet:
  `python Tools/SpriteEnemies/legion.py export [--check]`. After retouching a .sprite in the editor only `export` is needed; `pack` draws them again.
* **The map:** nothing pops up over the rooms and one tap (or click) goes in; a fingertip that falls just beside a lit room is for that room. What each kind of
  room is can be read by pointing at its row of the legend.
* `LegionTests` (9 EditMode cases).

## Transformations, relics that bring relics and endless damage (beyond the original, 2026-12-27)

User: «más cartas y más reliquias […] llegar a las 500 […] combos locos […] transformaciones […] que se pueda romper el juego […] cada clase debería poder llegar a daño infinito de alguna manera», the purse («en el primer gachapón te
cuesta muchísimo»), the heroes («se siente que pega muy poquito al mago […] siempre tengan el mismo maná base») and the burning of a card («la siento un poco más lenta […] no me gusta tanto»).

* **The lot**: 114 cards (33 neutral, 27 per hero) and 163 relics, so there are 501 and 421. Almost all are written in a small language (`Domain/LegendRules.cs`: `When`, `Deed`, `Per`, `If`), one line each, folded into the one number a
  `CardCommand` has free so that saved cards find it again; the enums are append only. What the language cannot say is in `CombatState.Legend.cs` and `RunState.Legend.cs`.
* **Families**: eight (`LegendContent.Families`, 8 to 11 relics each, old relics too). The third piece transforms her (`RunState.Forms`, `CombatState.Forms`, status `Form`); a family already begun is offered more often (`RunState.Called`).
* **Endless damage**: `LegendContentTests` plays the loop of each hero 400 cards long: Motor de Sangre + Sangre Llama a Sangre with a leech, Movimiento Perpetuo with four elements, Más Rápida que la Vista with cards of cost 0, and
  a tiny deck with the Peonza Eterna for anybody. A blow that grows by itself (Grano en el Tablero, Sucesión) beats a wall of a million millions in one turn.
* **Relics that come by themselves** (`RunState.Gift`, `Give`): `Gifts` and `NewForm` wait until the screen is quiet and `SceneManager.TellNews` opens `RelicGiftOverlay` / `NewFormOverlay` once.
* **The heroes** (`HeroDefinition.ExpandedFor`, only the runs of the menu): Guerrera 100 of life, 6 of Daño, 4 of Destreza, 4 of Suerte; Mago 80, 8, 3, 6; Pícara 90, 6, 3, 8; all 3 of mana. Each one is born with a trait
  (`LegendContent.Traits`): 1 of Fuerza; 2 of block a turn, 2 of Fuego on everybody with the first Ataque of the turn and 4 of damage to all with each reaction; a card with the third one she plays.
* **The purse**: 240 of gold (`Tuning.DefaultStartingGold`, it was 150); saved Pruebas with the old amount move to the new one (`economy` 3).
* **The floors** climb faster from the fifth: +55 % of life and +32 % of blows (28 and 16). With so much to choose from, whoever passed the fourth finished the run. See docs/enemies.md («Quinientas cartas»).
* **Six old cards raised** (`Rebalance.Current` 2): Mano Llena costs 1, Vitrina 4 a relic, Todo el Arsenal 16, Meteoro Perezoso 40, Embargo 30, Fundir el Escudo one mana every 6.
* **The fire** (`Fx/CardBurn.cs`): half a second, a wavy front with a white rim, flames, scorched paper, embers and ash, and its own sound (`card_ash`). The altar burns the card where she was looking at it, a tap ends it, and with the
  Incinerador it goes straight to the next one. It used to be eaten in squares for more than two seconds.
* Art: `Tools/VfxLab/legend_kit.py` and `legend_art*.py`, `legend_relic_icons.py`, `legend_status_icons.py` (docs/art-style.md §3.2).
* Tests: `LegendContentTests`, `LegendRunTests`, `LegendFacesTests`. Verified outside Unity with .NET and the software renderer; the Unity test runner has not been used for this lot.

## Roads: packs of a strategy, themed pulls and changing what is on sale (beyond the original, 2026-12-27)

User: «que haya sobres por estrategia […] que estén separadas las que venden cartas y los que venden sobres […] unas 5 o así para que sí tengas opción de elegir», of Balatro «tú reroleas y buscas», the machine «uno general, más barato
[…] y luego otros más específicos, temáticos […] un poquito más caros», «siento que no va a alcanzar [el oro]», and of the packs «un poquito más probable que te aparezcan los que van relacionados con cartas tuyas, sobre todo si tienes
cartas potentes […] que se note, pero que no sea como asegurado».

* **Two rooms** (`ShopKind`, one `ShopScene`): the traveller's shop sells ten loose cards (`RunState.PickCardStock`: the fifth Rara or better, the next two of her strategies if she has any) and the house of packs (`RoomKind.Packs`,
  placed like La Alquimista's room in the place of a fight, `RunState.PlaceRoom`) five packs of a strategy over five of the others (`PickPackStock`). Before, one shop in four had a loose card of hers; now nine in ten.
* **Strategies** (`Domain/StrategyPaths.cs`): 38 with a pack; each hero has 18 or 19 with seven cards or more. Between 18 and 25 cards of each hero are of none (they were 84 to 99): the plainest ones. A pack of a strategy costs 120 and
  always brings a Rara or better. `PackOffer.Salt` makes two packs of the same strategy on the same floor different.
* **They lean to her deck** (`DeckPull`, `PackWeight`): weight 1 with nothing (24 % of the visits), 53 % with three cards, 65 % with a single Legendaria of it, some 70 % with a deck built around it. Never certain.
* **Changing everything** (`RerollPrice`): 20, 35, 50… of gold, as many times as she can pay; the next visit begins at 20 again. The key is R.
* **The machine** (`PullRoads`, `PullKind.Themed`): general 60, stellar 190, three themes at 90, that are strategies of relics or families; three of every four themed pulls are of the theme. Each pull raises the rest by 35 % (`PullCost`).
  Pointing at a theme shows its relics; on a phone, the first tap. The table of odds moved to the left.
* **Gold**: 300 to begin with (`economy` 4 moves an untouched purse) and 30 for each enemy (`ExpandedGoldPerEnemy`). The original roster keeps its prices, its gold and its mixed shop. With it the floors climb a little faster from the
  fifth: +70 % of life and +38 % of blows (they were 55 and 32 that morning). See docs/enemies.md («Con sobres de estrategia y más oro»).
* **Art**: `Tools/VfxLab/pack_seller.py` draws Don Sobre, a living pack (six animations, one whole figure per frame); `export_shop_packs.py` makes the 114 packs of strategies from the Sobre de Magia, tinted (`Data/Roads.cs`) and sealed with
  the icon of a relic (`StrategyPaths.FaceOf`); a teal awning; the icon of the room in `map_icons.py`.
* The guide has a page for each room that sells, and the machine's is shown again. Tests: `RoadsTests`, `ShopLayoutTests`. Verified outside Unity with .NET and the software renderer.

## What a boss leaves, and the life she gets back (beyond the original, 2026-12-27)

User: «cuando pases de piso sí deberías de curarte y con la guerrera debería haber algo como para recuperarte porque hay cartas que te van a hacer daño […] una vez por combate un poquito», and «que el jefe te deje elegir entre 5
cartas y entre 5 sobres con estrategia […] obviamente gratis».

* **A new floor** gives back 30 % of her maximum life (`RunState.FloorRest`, before the relics that act on a new floor; `RestedOnFloor` says how much). The map opens with the bar filling and «+30 de vida» beside the floor
  (`MapScene.Rested`). The original roster gives nothing.
* **The Guerrera's trait** (Sangre Caliente) also gives back 5 % of her maximum life on winning a fight (`LegendContent.HotBlood`, in `ApplyCombatVictory`): what one or two of her cards of blood cost. With 8 % a novice passed the second
  floor with her 93 times of 100 and with the others 85.
* **The reward screen has a plate for her life** (`LifeCounter`): what the victory gave back (`HealedByVictory`: this, Poción de Sangre, Chicle…) goes in while she looks; until now it was only seen in the next fight.
* **The boss's five cards** (`PickBossCards`): Épicas or Legendarias of any kind, what its pack used to bring, now on the table. The relics and rules that touch a reward count here too (Lupa del Tasador, Desvalijar, luck, Acaparar), up to
  eight cards.
* **The boss's five packs** (`PickBossPacks`): all of a strategy, they lean to her deck like the ones on sale, may be golden, and are better: one Épica at least and 15 of luck more (`PackOffer.Least`, `Luck`). One is chosen
  (a tap looks, the second opens) and opened as always. `SceneManager.TBossReward` settles the pack when it closes and the card and the relic when the screen does.
* Tests: `VictoryRewardTests`. Verified outside Unity with .NET and the software renderer.

## What playing 150 runs by hand and by plan found (2026-12-27)

User: «que juegues partidas tú, no el bot». The three faults of the game seen while playing are mended:

* **A play that never ended.** Moneda al Aire (above all fused, or made into three by Dos en Una) can say "the next card is cast N more times" to itself, turn after turn, until one card is cast
  millions of times: the rules kept a picture of every cast and ran out of memory. A play now resolves `MaxResolutionsPerPlay` (4096) casts at most, keeps `PlayResult.MostShown` (24) apart to be
  shown, and the replay of many casts speeds up, so that it lasts about as long as eight (`GoldenReplayTests.AStackedRepeatNeitherHangsNorTakesForever`).
* **Vara de Zahorí** changed the epic cards that a boss promises for common ones of her strategy: `DowseCards` now asks for the same least rarity (`VictoryRewardTests.TheDowsingRodKeepsWhatTheBossPromises`).
* **«Agotar. Agotar.»** on Fruta Maldita, Réquiem and Una Vez Más (`LegendFacesTests.NoFaceSaysTheSameWordTwice`).

## The end of the game, the infinite mode, and a warlock that gilds (beyond the original, 2026-12-27)

User: «realmente el juego no deberías podértelo pasar a la primera […] hay que dejar establecidos que ya que sean los primeros 5 niveles […] y ya a partir de ahí que ya sea el modo infinito» and «que el oro sí te sirva, que no se te
quede gastado».

* **The boss of the fifth floor ends the game** (`RunState.LastFloor`, `Won`, `OnLastFloor`, `Endless`, in `RunState.Ending.cs`; only in the menu's runs). After its reward, `RunWonScene` tells the run (floors, fights, turns, cards,
  relics, gold) and asks: «Seguir: modo infinito» (`SceneManager.NextFloor`, floors without a last one) or «Terminar aquí» (the menu). It comes once. The map says «PISO 3 DE 5» and then «PISO 7 · INFINITO» (`MapScene.FloorText`), and the
  defeat how much was left (`DeathScene.Where`). `RunSave` keeps `won`, `fightsWon`, `turnsPlayed`; the telemetry sends `"won": true` (the outcome stays `quit` or `death`).
* **The difficulty** has been set again for five floors, and the bosses evened out: `FloorCurve` (`EarlyLife`, `EarlyBlow`, `BossLife`, `BossBlow`, `BossWeight`) and docs/enemies.md, with the three bots.
* **Gold:** each enemy pays 8 more a floor (`GoldClimb`). The Brujo has a third thing to sell, for the gold of the late floors: a card already improved becomes **golden**, and a golden one, **diamond** (`RunState.Brew.cs`: `NextBrew`,
  `BrewPrice`: 220, 300, 420, 600 and 850 by rarity, the diamond three times that, 30 % more after each one, half with the hammer relic).
* **The roads that fell behind** in 788 runs are stronger (`Rebalance` 3): poison, Dagas Ocultas (6 → 9), the hand of the Pícara, false copies, the shield and the dates of the Maga, and some strength. Nothing came down. Their words are in
  the `Data/*.json` of each card and `CardUpgrades` lifts the new numbers too.
* Tests: `EndingTests`, `WarlockLayoutTests`, `FloorCurveTests`, `RebalanceTests`.

## The settings, in the middle of a run (beyond the original, 2026-12-27)

User: «una opción para configurar el juego desde la pantalla, para editar el audio, mostrar los FPS, todo […] cuando estás jugando».

* The pause has «Ajustes» (`PauseAction.Settings`). `Ui/SettingsPanel.cs` is the same panel there and in the main menu: music and effects (bars that can be dragged, or − and +), show the FPS, their limit (30, 60, 120, 144 or none), full
  screen (only in a build for a computer: `GameContext.SetFullscreen`), the pace of the fights (×1, ×1.5, ×2: it multiplies the time of `CombatScene`, nothing else), explaining each thing the first time and where the numbers come from.
  Everything changes at once and is saved on closing; Esc goes back to the pause.
* `GameBootstrap` applies the limit of FPS and the full screen. Tests: `SettingsTests`, `OpeningsTests`.

## A run can be left and gone on with another day (beyond the original, 2026-12-27)

User: «haz eso de guardar la partida, creo que es importante». The original never kept a run.

* **One file, `run.json`** (`Presentation/Data/RunStore.cs`), written by itself when she is back on the map and something has happened (`SceneManager.KeepWhatChanged`), on the final screen, and the moment she wins a fight (`TCombat`, with its `Spoils`: the same reward opens
  again, `OpenSpoils`). Leaving a fight or a shop half way goes on from the map, before that room, with the same enemies and the same goods (they come from the seed). «Partida guardada» says it for a moment in the lower left corner. It goes away with the run: defeat, abandoning or «Terminar aquí».
* **The menu** has «Continuar» with the run that waits (hero, floor, life, gold, cards) and «Partida nueva», which asks first; nothing is lost until the new one is on its map. **The pause** has «Guardar y salir»; from inside a room it says
  what will happen. The runs of Pruebas > Mazo inicial are not kept and do not touch the one that waits (`NewKept(false)`).
* **What is kept** is the `RunSave` of the rules as text, by its fields; one with its usual value is left out, so a new field needs nothing in `RunStore` and older files open. New in it: the rooms of the floor as they are (a later version of
  the game may draw them another way), the events seen and their open stories, what an event took from her life, and the amounts of the cards past what an `int` holds.
* **It costs the frame nothing:** only `RunState.CreateSave` runs on the loop that draws (0.05 ms with 40 cards, about 1 ms with 1000, .NET); the text and the file are made by another thread (`ILaterStorage`, `FileStorage.WriteLater`: the last
  text of each name wins, reading or deleting sees what waits, and it is flushed when the game closes or a phone puts it to sleep).
* The maps of the floors left behind used to stay in the stack of screens; now they go (`NextFloor`), which matters in the infinite mode.
* `SavedRunTests.ARunComesBackExactlyAsItWas` lives 90 runs at random and compares **every field of `RunState` by reflection**: something new that a run remembers and is not in `RunSave` fails there. What is worked out again, or only tells the
  screen what has just happened, goes into its list `Passing`.
* Telemetry: each sitting is sent as a run of its own; `kept_id` is the name they share and `sitting` its number.

## Draw and mana are worked for (beyond the original, 2026-12-28)

The user, after playing up to floor 2 with La Guerrera: «hay mucho motor de robo y mucho maná», «los números están muy inflados en general», «que las cartas que roben de base roben una, y que ya mejoradas pues sí te roben 2», «si te da 2 de maná, que tenga un
efecto negativo en ti, fuerte», the Multi «solo para el primer golpe», and «te puedes curar demasiado». 189 cards and 19 relics changed. It replaces «no nerfees cosas».

* **Bug fixed: mana won with the mana full** (`CombatState.GainMana`). The cards of the original stopped at the maximum, so with 3 of 3 they gave nothing (Pacto de Hierro, Grito de Guerra, Descarga, the Combo of Tajo Veloz…), while the newer ones went over it. Now all of them add
  (`ComboContentTests.ManaIsWonWithTheManaFull`). `manaOverflow` is gone: it was the exception to that rule.
* **Draw**: 1, and 2 once upgraded. Épicas and Legendarias that cost mana draw 2 and 3, and so do the two that cost 1 and only draw (2, then free). `CardUpgrades.Worked` says what an upgrade adds to the draw, the mana or the price of a card.
* **Mana**: 1, and 2 once upgraded. Who gives 2 from the start asks for life (Deuda de Sangre, Contrato de Estrellas), a Herida for the whole run (Herencia Maldita) or a debt (Pedir la Luna).
* **Upgrades** (`CardUpgrades.Improves`): better numbers **or** 1 less mana. They used to do both when the damage was in the rule (Golpe Total: 1 mana and 16 → 0 mana and 21), and every free skill drew one more card. `Slight` lists the 23 whose number is a small thing: they keep both.
* **The Multi** (`SpendMulti`): the first Ataque takes all of it, however many blows it has. Raising it again pays for one more. Nota Sostenida still holds it. Counter, guide and glossary say so.
* **La Guerrera heals less**: her cards about a third less (Transfusión, Golpe Vampírico and Sin Armadura half of what they did, Ejecución 10 instead of 20) and her relics (Sanguijuela 4, Venda de Campaña 3, Colmillo 2, Copa +2, Fuente de Hierro a sixth of the block…). The 5 % of Sangre Caliente stays: he asked for it.
* **The heaviest numbers** come down 15-25 % (Gran Golpe 46 → 34, Gran Muralla 42 → 34, Hachazo Temerario 30 → 24, Furia 32 → 26…).
* **Relics of draw and mana**: Botas Silenciosas 2 cards and 1 mana (3 and 2), Gafas Gruesas, Venda Empapada, Gema de Sangre, Garfio, Libreta de Fiado and Muñeco de Nieve 1 card (2), Reloj de Arena 2 (3), Bufanda Roja 2 and 1 (3 and 2), Rueda Perpetua 1 mana (2), Guantes de Crupier 2 (3), Arca Rebosante one for every 20 cards (15).
* **Endless damage** is still there for each hero; the Mage needs Movimiento Perpetuo upgraded (`LegendContentTests`).
* **Enemies**: a little softer from floor 2 on (docs/enemies.md, «Menos robo, menos maná y números más bajos»).
* A run saved before takes the new numbers when it is loaded (`Rebalance.Current` = 4); a Hoja Sedienta keeps what its kills gave it.

## Heroes as plain bases, events that are played, and a fair of enemies (beyond the original, 2026-12-28)

User: «ni el mago ni el otro me gustaría que tuvieran habilidades […] solo me gustaría que fueran así bases», «puedes consultar el mapa y salirte», «a los eventos les pongas animaciones bonitas […] que tengan más texto»,
«reliquias especiales como en Slay the Spire», «añadas más enemigos», «otros 200 [eventos]» and «eventos especiales para los pisos infinitos».

* **Heroes**: what each one had by birth is now a light relic she starts with (`LegendContent.Traits`), with no draw and no mana: Petaca Abollada (5 % of her life on winning), Rueda de Cerillas (2 of a random element to everybody at the
  start) and Monedero Ajeno (5 more gold a fight). `RunState.ShownRelics` puts it first. Their stats moved with the bots: 105/6/5/4, 85/10/4/6 and 90/6/4/8 (life, damage, block, luck).
* **The map** opens from any room with its button or M, as many times as she wants (`SceneManager.OpenMap`, `MapPeek`), and gives back the room as it was.
* **Events are played** (`EventTheatre`, above; `EventScene`, below): the place of the floor, who is there under a light of its own (an enemy or a room's character, that answers with its own clips), what stands in front of her (55 animated things of
  `Tools/SpriteEvents/props.py`: a loop, a change, a loop after), the hero walking in, a speech bubble, and coins, drops, hearts and clovers flying between them; a relic or a card rises among rays. The story writes itself, a click finishes it.
* **350 events** (`docs/events-catalog.json`): the 150 of before written again and 200 new ones, 29 stories. `EventDefinition.Deep` (from floor 5): 120 of them, up to floor 20; on those floors six rooms of ten look first among them.
  New results: `Upgrade`, `Remove`, `Copy` and `Gild` let her choose the card (`DeckChoice`), `Card` offers one of three of at least those stars, `Strength`/`Dexterity` stay for the whole run (`RunState.StoryStrength`), `Gift` is a relic
  at random, `UpgradeAll` improves the deck and `Wounds` leaves Heridas in it. Gold was raised by 60 to 100 % with depth.
* **51 relics that only an event gives** (`Domain/EventRelics.cs`), twelve of them on the endless floors; never in a pool, a chest or a machine. The collection says so.
* **The fair**: ten enemies (8 normals, elites of floors 2 and 3) drawn in the user's sprite editor, see docs/enemies.md («La feria»). `EnemyState.SeenIntent` is what may be shown of an intent.
* Tests: `EventTests`, `EventLayoutTests` (every stage and every result of the 350 fits its boxes), `EventExpansionTests`, `FairEnemyTests`, `HordeEnemyTests` (they go over the 40), `FlowAndGrowthTests` (the map from every room).

## Power telemetry (beyond the original)

Tracks the power of cards, relics and encounters from real runs and stores it in Supabase
(`docs/telemetry.md`, in Spanish).

* `Domain/PowerTracker` + `PowerRecords`: pure C#. Only adds integers during play. It records each fight
  (room, encounter key, enemies, turns, HP lost, deck and relics at the start), each card played
  (plays, mana paid, HP removed by the play, block gained), card/relic offers and picks, and relic origins.
  Runs changed by Pruebas are flagged `tuned`. `ContentHash` fingerprints card/relic/enemy numbers.
* `Presentation/Telemetry`: `PowerJson` (compact schema-1 JSON), `ITelemetrySink`, and
  `GameContext.Track` (a telemetry error switches it off for the run, never breaks the game).
  `SceneManager` starts/ends the tracker and checkpoints the run when back on the map; `CombatScene.Turns`
  reports plays; `ShopScene` and `GachaScene` report offers and purchases.
* `Runtime/SupabaseTelemetry`: config (`Resources/Telemetry/telemetry.json`, overridden by
  `persistentDataPath/telemetry_config.json`), a disk queue written on a background task
  (`TelemetryOutbox`: current/outbox/rejected), and uploads with `UnityWebRequest` to
  `rest/v1/rpc/ingest_run` from a coroutine that only runs while files are waiting. PlayMode tests set
  `SupabaseTelemetry.Suppressed`.
* `supabase/`: local stack config, migration (raw `telemetry` schema, idempotent `public.ingest_run`,
  `analytics` power views with Wilson intervals and per hero/floor/room baselines) and pgTAP tests.
  Neither schema is exposed through the Data API. `Tools/Telemetry/LocalSupabase.ps1` starts it and
  connects the game. `ProjectSettings` allows HTTP for the local stack; the code only uses plain HTTP for loopback.

## Verification

* EditMode (domain): **132/132** in Unity batchmode and with the offline NUnit runner
  (`Tools/Validate.ps1`): the 100 original cases (parity fixtures against the Python
  engine for cards, powers, enemies, relics, RNG and runs, plus combat-view tests) and
  32 floor-1 expansion cases (`Floor1PatternTests`, `Floor1MechanicTests`: every new
  pattern and phase, summons + cap + budget, minion gold, Pinchos, Desvío, Blindaje,
  Carroña, Buche, stolen Strength/block, Muda, Carga/Aturdido, Vigilancia, División,
  the paired bosses, the expanded roster and the sheets).
* `CardDesignTests` (8) and `PowerUiTests` (10, a real `CombatScene` driven headless with the
  real assets: badges, hover tooltip, card preview, pop, every power's text in the pixel font).
* `GachaSoundTests` (21 EditMode cases; the EditMode assembly and `Tools/DomainSmoke` now also
  compile `LastWish.Presentation`): clips on disk (variants, mono 16-bit, silent ends, no DC,
  unique .meta guids, the churn ends on the KA-CHUNK, rarer stingers longer and louder),
  `SoundPlayer` rules (step variants, voice limits, arc spacing and gain, a waiting stinger keeps
  its rarity, stop, mute/missing/no backend) and a real `GachaScene` with a null renderer and a
  recording mixer, frame by frame: every beat of 42 pulls (tiers 1–5, golden) at its time,
  keep/decline, skipping, clicking the capsule, hover ticks, no gold, 6000 random steps.
* `GachaLayoutTests` (14 EditMode cases): the gachapón interface — reveal panel of every relic, non-overlapping boxes,
  prices that fit their button, every phase drawn, the shortfall shown.
* `EventLayoutTests` (13 EditMode cases): the event room — every stage and result of the 150 events fits its boxes,
  blocked choices explain themselves, every phase draws with hover previews, mouse and keys.
* `ShopLayoutTests` (19 EditMode cases): the shop — every relic and pack fits its card, prices fit their button, boxes and
  shelves, purchases (charged once, relic flight, pack rise and opening), discounts, every state drawn, stall art.
* `GoldenReplayTests` (4) and `StoryMarkerTests` (5) EditMode cases: golden/diamond casts drawn one by one (statuses,
  labels, mana orb) and the open-story panel, map scrolls and event chip.
* `MerchantTests` (13 EditMode cases): the shopkeeper's sheet (six animations, frames, loops, 12 fps) and place (every pose
  left of the stall), every line fits its bubble with the longest names, his reactions (greeting, sale, golden, voucher,
  refusal, sold, sold out), occasional hover comments, idle chatter without repeats, typing/holding/fading, the animation
  of every cue, hat tip / bow / head shake in the shop (interrupting each other), talking that ends only at the end of a
  cycle and goes back to idle frame 0, the coin flip now and then and lines interrupting it, every state drawn.
* `WarlockLayoutTests` (18 EditMode cases): El Brujo's room — his sheet (six animations, 12 fps, cast event, anchors) and
  place with the cauldron left of the deck, cauldron art rules, every line fits its bubble with the longest card name, cue
  → reaction, non-overlapping boxes, every card of the game (three heroes) fits its tile and its confirmation panel (title,
  both cards, chips, button), prices 0…`int.MaxValue` fit, the price list and the Martillo del Herrero, pick → confirm →
  show (charged once, cannot be skipped before the bolt lands, comes back alone), skipping with click / Enter, cancelling
  three ways, no gold (shake, "no", exactly enough), goodbye after the last upgrade, toggle / scrolling / exit, the scene
  manager (pause button hidden while the panel is open, Escape closes it first), occasional hover comments, beard stroking
  when quiet, every state drawn.
* `TreasureLayoutTests` (15 EditMode cases): the treasure room — every relic (156) × chroma fits its card with 1–4 relics on
  offer (whole name, rarity first, tags in one row, every word of the rule text inside the card), one name size and height
  per room, non-overlapping boxes (cards over the open chest, arrow under the ribbon, buttons, the Pico de Minero / Ganzúa
  plate), the chest opens closed → ajar → ajar → open before you can choose and a click or key only hurries it, picking and
  taking with the mouse and the keys (1–N, ← → Tab, Enter, O), skipping, leaving at once, the scene manager gives the taken
  relic once (and none when skipping), the empty chest, the bonus gold (golden ×2), useful tooltips only, every phase drawn,
  and the chest art rules (transparent corners, one ink outline, one silhouette, the body never moves, light only on paint).
* `VictoryRewardTests` (22 EditMode cases): the stepped victory rewards — the steps of normal fights, elites (with and
  without a relic) and bosses with the gold done from the start; clicks and keys during the intro only hurry it and a choice
  never times out; a click picks a card and a second click adds it, the gold button stays off until a pick, 1–N / ← → / Tab
  / Enter / O, Enter with nothing picked picks the first, skipping, hurrying the flight; the elite's relic preselected and
  optional (taken or left, by key, button or click); the boss pack request, `PackDone` with a card / with none, choosing or
  leaving the boss relic; empty offers only continue; the real `SceneManager` adds exactly the card and (only if taken) the
  relic, opens the boss pack, comes back and advances the floor; layout (1–7 cards, every relic × chroma × 1–3 above the
  buttons, tracker under the title); every phase drawn with and without data; 1 000 random inputs per scene.
* `CardHoverAndTooltipTests` (17 EditMode cases): every card of the game composed at ×2 and ×4 draws the same pieces at
  twice the place (same glyphs, fonts, colours); `ResFor`; `DrawAt` resizes the face it was told to lay out; a real
  `CombatScene` hovering every card, aiming and cancelling never shows a face laid out at 1.1/1.3 (only 1.0, ×2 or ×4) and the
  hovered card still grows to 1.3×; the hovered face uses the resting face's glyphs; every card tooltip (all cards, starters,
  status cards) names its rarity first with its colour, type and cost on one row inside the box, class as the tag; five
  rarity colours; every tooltip quad is opaque; `WithLines` keeps the chips; the reward (with and without an elite relic)
  and the pack pick (with reroll) draw a rarity chip under each card, centred, clear of the buttons.
* `CombatClarityTests` (8 EditMode cases): every card (normal, upgraded, golden, diamond; with and without its keywords met) is written
  whole and in the same letters, and whole with 28-digit numbers; in real fights of the three heroes no word covers another,
  during the plays and the enemies' turn; the enemies act one at a time and in order, with the intent they had announced, and
  the life shown falls blow by blow to the real one; three enemies take under 6 s and a click cuts it to about a third; a reaction
  keeps the bar until its elements clash; a banner is never repeated; a golden card waits for its reactions.
* `TryingThingsOutTests` (15 EditMode cases): every card and relic × finish comes back from its code; every relic can be the first one, and all of them at once; a run starts with the player's deck and the others with theirs; fights with 1 and 200 cards; what is saved
  and what a broken file does; reset, undo and the arrow of each knob, with no box over another; the collection has everything once; filters, search and scroll to the end; adding and
  taking out; from the menu to the map with the new deck; and, with a backend that takes its time, that nothing waits for a picture, that no more than a part of the wall is kept and that nothing is drawn with a texture already let go.
* `PlacesTests` (9 EditMode cases): every value of every draw comes out, goes with its place and changes the picture; 120 floors of five runs never repeat a place next to itself nor inside a round; what comes back is transformed; every room of a floor has the
  same background and no two floors do; every place, form and great hall has no hole, has something behind each window and is dark behind the names; the same seed paints the same room and only time moves it;
  a fight lets its textures go.
* `FlowAndGrowthTests` (11 EditMode cases): no box of the top bar covers another; the map opens over a fight and goes back in every way without the fight moving; cards played at four moments of a golden replay never wait and no bar ever climbs back or ends on a wrong
  number; four golden cards replay at once; ending the turn waits and a card takes it back; a card can be picked while her powers act; no card looks grown the first
  time; Tormenta de Acero grows turn after turn; how often rare and golden things come over 400 seeds; a boss leaves better relics.
* `Tools/DomainSmoke` also plays 975 floor-1 fights, 1002 floor-2 fights and 1305 floor-3 fights with the expanded roster
  (summons, splits, trios, cap never above 3).
* Floor-2 expansion: 41 EditMode cases (`Floor2PatternTests`, `Floor2MechanicTests`, `Floor2PresentationTests`: every
  pattern, phase and Hydra stage, Pruebas lists, sheets and moves, name collisions, Amparo, Rito, Rencor, Sangrado, robo de
  vida, Cicatrización, bound Ilusiones, Cabezas, Reflejo, Espejo Maldito, Ansia de Sangre, Necrosis, Cosecha de Almas,
  Ofrenda Oscura, summons at the cap, previews, the floor-2 rolls, and a headless `CombatScene` fighting every floor-2
  enemy, group and boss with hover/inspect). Run with the offline NUnit runner (223/223 with the rest of the suite);
  `Floor2EnemyTests` (PlayMode, captures `f2-*.png`) still has to be run in Unity.
* Floor-3 expansion: 37 EditMode cases (`Floor3PatternTests`, `Floor3MechanicTests`, `Floor3PresentationTests`: every
  pattern and phase, the Lich's two phase moves, Pruebas lists, sheets and moves, name collisions, Pendón and its arrivals,
  Cólera, Perforante, Agotamiento, Congelación, Rebobinar, Inmortal, Cuerda, the cap, previews, the floor-3 rolls with trios,
  floors 1-2 untouched, and a headless `CombatScene` fighting every floor-3 enemy, group and boss). Offline runner: 260/260
  with the rest of the suite; the EditMode tests also compile against netstandard2.1. `Floor3EnemyTests` (PlayMode, captures
  `f3-*.png`) still has to be run in Unity.
* Warrior loot card art (2026-11-08): `export_game_card_art.py --check` and `card_art_status.py --check` OK on the
  project; Unity EditMode 483/483 (`CardArtAnimationTests` 17 cases).
* All C# (Domain, Presentation, Runtime, Editor, tests) compiles against the Unity
  6000.3.6f1 assemblies with no errors.
* Offline renderer: the presentation's draw commands rasterised and compared side
  by side with pygame screenshots of the same scenes (menu, cards, map, shop, reward,
  treasure, pack opening, gacha phases, combat idle/hover/aim/play/enemy turn/new turn).
* Autoplay smoke: the real `SceneManager` driven from the menu through a run (combats,
  rewards, shop, purge, gacha, treasure, event, death) drawing every frame, no errors.
* PlayMode tests (`Assets/Tests/PlayMode`) boot `Bootstrap.unity`, drive the game with
  injected input (menu → selection → map → combat → play → end turn → pause → hero
  sheet), mouse aiming, and fight every enemy and pair with its sheet, saving canvas
  captures to `TestResults/`. `ExpansionEnemyTests` fights every new enemy, group and
  boss fight, fills the field with summons (Madre Larva, Rey Rata), splits the Cieno,
  revives the Plañidera and checks that formation HUDs never overlap
  (captures `x-*.png`). Run in Unity 6000.3.6f1 batchmode.

## Known differences

* Python's `hash()`-salted event text is replaced by CRC32 of the room id (stable).
* Victory rewards (2026-11-08): the elite's relic and the boss relic are optional ("Omitir"); the original always gave the
  elite's relic and made you take a boss relic.
* Resizing the window behaves like the original viewport (aspect-fit, letterbox).
* `docs/performance/README.md` measured the previous uGUI version and is kept as history.

Screenshots in `docs/screenshots/` come from the offline renderer of the C# drawing
code (the same commands Unity executes), not from the Unity editor.

## The fire of each floor, and the first batch of the long list (2026-12-28)

* **Campfire** (`RoomKind.Camp`, `RunState.Camp`, `Scenes/CampScene`): one per floor of the menu run; a rest gives back 30 % of her life, once; leaving without resting keeps it lit until the floor is over, also in a saved run. `CampTests`.
* **400 enemies** (user, 2026-12-28: «hay que llegar yo creo que a unos 400»): the 271 of `Tools/SpriteEnemies/roster.json`, each one drawn whole in its own file (`<id>.py`, `<id>.sprite`), go into `EnemyCatalog.Crowd.Generated.cs` with `Tools/GenerateCrowd.py`: 205 normals, 38 elites, 28 bosses and 34 groups.
  Ten new statuses (Manía, Gula, Envidia, Pellejo Duro, Mártir, Escurridizo, Sueño, Astillas, Fisgoneo, Grietas). `look.py` shows and checks a drawing, frames are remembered on disk (`kit.rendered`) and several enemies can be packed at once. Somebody so tall that its head reaches its own name has a dark plate behind it (`EntityWidget.DrawEnemy`, `covered`). `CrowdTests`, docs/enemies.md «La lista larga».

## The windows and the relics in their case (2026-12-28)

User: «hay unos botones de cerrar sobre todo y de confirmar en algunos lados, y cuando ves las reliquias, que no se ven bien; y también el tema de mostrar las reliquias que se ve un poquito más bonito».

* `CollectionViewer<T>` (deck, piles, choices, altar) is drawn with the kit: panel, `PixelUi.Heading`, `PixelUi.ScrollBar` and one button of the kit (`CloseLabel`, `CloseStyle`, `CloseReady`, `CloseButton`).
* **Relics** (`Ui/RelicViewer`): a glass case with oak shelves (`ShopStall.PlankSprite`), each relic lit in the colour of its rarity; beside it the sheet of the chosen one (`SheetOf`), its text up to 1.5× on a phone. Touching a relic in a fight opens the case on it.
* **Choices** (`DeckChoiceScene`): "Confirmar" is large, golden and in the middle of the foot; off until she has chosen what she has to; "Ninguna" when she may choose none. The altar shows its price with a coin and asks with two large buttons.
* **Phone**: `PixelUi.LabelSize` writes the word of a button of 40 px or more twice as big when it fits. "Salir" and "Volver" are 42–46 px tall everywhere.
* `WindowTests`.

## Event expansion (2026-10-31)

Unity-only feature: the four passive gold event texts are replaced by 50 selectable events. Pure C# definitions/sessions and RunState.Events own floor/rarity selection, six three-chapter chains, multi-stage encounters, nonlethal sacrifices, atomic costs, deterministic risks and per-run history. EventScene integrates decisions and results with the existing map; the scene manager no longer gives a second gold reward. The JSON design source generates C# data and the complete tracking list (docs/events.md), with all art marked pending. EditMode EventTests and PlayMode EventFlowTests cover domain rules and map/event interaction. Unity-only development was reconfirmed by the user on 2026-10-31.

## Second event batch: 100 additional events (2026-10-31)

The catalog now contains 150 events. The original 50 definitions are preserved unchanged. The second batch adds 60 independent encounters and 10 four-event stories: six linear and four with mutually exclusive endings. Eight new encounters contain multiple stages (12 total). New floor bands include 7–9 and 10+, with late stories ending on floors 8–9 or deeper. All choices run through the existing pure C# event engine; no new art or runtime mechanics were added. GenerateEvents derives totals and story paths from the data. EventExpansionTests checks every stage path, floor selection, link reachability, acyclic stories, exit choices and exclusive endings. All 150 visual designs remain pending.
