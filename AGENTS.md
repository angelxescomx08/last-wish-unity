# Agent instructions

Read README.md and docs/port-status.md before changes.
Use Unity 6000.3.6f1. Code identifiers, comments and filenames are English; UI text is Spanish.
Keep Domain and Application free of UnityEngine and other I/O dependencies.
Visual style: docs/art-style.md is mandatory for every new illustration, sprite, animation and particle effect, and for any redraw the user asks for (user rule 2026-10-27; it replaces the earlier art guidelines, including the code-drawn "Espectro" method of the Python version). Do not redraw existing art on your own; keep the frame ordering and timing of existing sheets and do not warp atlases.
Characters, enemies and their animations (user rules, FINAL, 2026-10-30): they are drawn by code in an HTML page, one complete figure per frame, exactly like Tools/VfxLab/mage_hero.html (the reference for the method and for the design of every character and enemy). Every frame computes the whole figure (body, limbs and what it holds) as ONE label map with one outline; each frame has its own written pose; nothing is tweened or rotated at play time; the same script is run with Node to export the game sheets. Never build or animate from pieces: no limb capsules or tubes, no IK, no per-part polygons, no rigs, no "body + arm and weapon drawn on top". Make a test pose before a full sheet; then always finish the full sheets without stopping to wait for approval (user, 2026-11-28: "siempre acábalos"). See docs/art-style.md section 3.1. Truly frame by frame (user, 2026-11-12): limbs, sleeves and what they hold get their own shape written in every frame (a curved spine with widths, hanging cloth and drag; each finger's angle and hook; smear frames, overlap and follow-through), never a rigid bar or band swinging round a shoulder pivot, which still reads as a puppet piece. Enemies: one page per enemy in Tools/VfxLab/enemies/<sheet id>.html (template wraith.html), exported by Tools/VfxLab/export_enemy_art.py.
Texture atlases use Point filtering, no mipmaps, NPOT scale None, uncompressed, maximum size 8192.
Keep .meta files and Packages/packages-lock.json in version control. Never commit Library, Temp, Logs, UserSettings, TestResults, builds or credentials.
Git (user rule 2026-10-27): work, commit and push directly on main; never create separate branches.
Tests (user rule 2026-11-27): run Unity tests (EditMode, PlayMode) and Tools/Validate.ps1 only when the user asks for them, including before commits and pushes. When they are run, inspect logs and XML results, not just the process-launch exit code; Tools/Validate.ps1 provides extra compile/domain checks and does not replace Unity tests.
Update README.md and docs/port-status.md when migration scope or architecture changes.

## Persistent project memory — 2026-10-31: Unity-only

The user reconfirmed that Last Wish is developed and played exclusively in this Unity project. The Python repository is frozen reference material; never implement game features there.
Events: read docs/events.md and edit docs/events-catalog.json, then run python Tools/GenerateEvents.py (and --check). Track rarity, floors, prerequisites, links, implementation and visual-design status. All 150 current events intentionally have no visual material; do not generate event art without a new request.
