using System;
using System.Collections.Generic;
using System.Linq;
using LastWish.Domain;

namespace LastWish.Presentation
{
    public interface IAssetSource
    {
        /// <summary>Text of a JSON asset (key without extension, e.g. "Ui/kit").</summary>
        string ReadText(string key);
    }

    /// <summary>One animation row (sprite_loader.HeroAnimation).</summary>
    public sealed class SpriteAnimation
    {
        public int Row { get; }
        public float[] Durations { get; }
        public bool Loop { get; }
        public float Total { get; }
        public SpriteAnimation(int row, float[] durations, bool loop)
        { Row = row; Durations = durations; Loop = loop; Total = durations.Sum(); }
        public int FrameAt(float elapsed)
        {
            var t = Math.Max(0f, elapsed);
            if (Loop && Total > 0) t %= Total;
            else if (t >= Total) return Durations.Length - 1;
            for (var i = 0; i < Durations.Length; i++)
            {
                if (t < Durations[i] - 1e-9f) return i;
                t -= Durations[i];
            }
            return Durations.Length - 1;
        }
        public float SecondsUntil(int frame) { float s = 0; for (var i = 0; i < Math.Min(frame, Durations.Length); i++) s += Durations[i]; return s; }
    }

    /// <summary>A hero's sheets (192 px combat, 96 px small) and timing events.</summary>
    public sealed class HeroSheets
    {
        public string Id { get; }
        public int Cell { get; }
        public Dictionary<string, SpriteAnimation> Animations { get; } = new Dictionary<string, SpriteAnimation>();
        public int? StrikeFrame { get; }
        public (float x, float y)? StrikePoint { get; }
        public int? CastFrame { get; }
        public (float x, float y)? CastPoint { get; }
        /// <summary>Strength of the additive halo sheet (0 when the hero has none).</summary>
        public float HaloGain { get; }
        public bool HasHalo => haloTex != null;
        private readonly Dictionary<int, (Tex tex, int columns, int split)> sheets = new Dictionary<int, (Tex, int, int)>();
        private readonly Tex haloTex;
        private readonly int haloCell, haloColumns;
        /// <summary>Metadata coordinates are in the hero's native 96 px canvas.</summary>
        public const int NativeCell = 96;
        /// <summary>How much wider than the feet a hero's shadow is (native px).</summary>
        public const int ShadowMargin = 26;
        private readonly float groundY = 94f;
        private readonly Dictionary<string, (float x, float w)[]> ground = new Dictionary<string, (float x, float w)[]>();

        public HeroSheets(string id, string json, Func<string, Tex> load)
        {
            Id = id;
            var meta = Json.Obj(Json.Parse(json));
            Cell = Json.Int(meta.Get("cell"), 192);
            var pack = Json.Obj(meta.Get("pack"));
            foreach (var pair in Json.Obj(meta.Get("sheets")))
            {
                var info = Json.Obj(pack.Get(pair.Key));
                sheets[int.Parse(pair.Key)] = (load(Json.Str(pair.Value)), Json.Int(info.Get("columns")), Json.Int(info.Get("split"), 1));
            }
            foreach (var pair in Json.Obj(meta.Get("animations")))
            {
                var a = Json.Obj(pair.Value);
                Animations[pair.Key] = new SpriteAnimation(Json.Int(a.Get("row")), Json.Nums(a.Get("durations_ms")).Select(ms => (float)(ms / 1000.0)).ToArray(), (bool)a.Get("loop"));
            }
            var events = Json.Obj(meta.Get("events"));
            var attack = Json.Obj(events.Get("attack")); var cast = Json.Obj(events.Get("cast"));
            if (attack?.Get("strike_frame") != null) StrikeFrame = Json.Int(attack.Get("strike_frame"));
            var sp = Json.Nums(attack?.Get("strike_point")); if (sp != null && sp.Length == 2) StrikePoint = ((float)sp[0], (float)sp[1]);
            if (cast?.Get("cast_frame") != null) CastFrame = Json.Int(cast.Get("cast_frame"));
            var cp = Json.Nums(cast?.Get("cast_point")); if (cp != null && cp.Length == 2) CastPoint = ((float)cp[0], (float)cp[1]);
            // optional soft light of the emissive layer (Tools/VfxLab/export_hero_art.py): one native cell per frame
            var halo = Json.Obj(meta.Get("halo"));
            if (Json.Str(halo?.Get("sheet")) != null)
            {
                haloTex = load(Json.Str(halo.Get("sheet")));
                haloCell = Math.Max(1, Json.Int(halo.Get("cell"), 96));
                haloColumns = Math.Max(1, Json.Int(halo.Get("columns"), 1));
                HaloGain = (float)Json.Num(halo.Get("gain"), 0.5);
            }
            // optional floor contact per frame (export_hero_art.ground): the line under the soles, the feet's centre and width
            var floor = Json.Obj(meta.Get("ground"));
            if (floor != null)
            {
                groundY = (float)Json.Num(floor.Get("y"), 94);
                foreach (var pair in Json.Obj(floor.Get("frames")) ?? new Dictionary<string, object>())
                {
                    var list = Json.Arr(pair.Value);
                    if (list == null) continue;
                    var cells = new (float x, float w)[list.Count];
                    for (var i = 0; i < list.Count; i++)
                    {
                        var xw = Json.Nums(list[i]);
                        cells[i] = xw != null && xw.Length == 2 ? ((float)xw[0], (float)xw[1]) : (NativeCell / 2f, 20f);
                    }
                    ground[pair.Key] = cells;
                }
            }
        }

        public bool HasGround => ground.Count > 0;

        /// <summary>Where the feet touch the floor in <paramref name="animation"/> at <paramref name="elapsed"/> (native px:
        /// centre x, ground line y, width of the feet); null when the sheet has no ground metadata.</summary>
        public (float x, float y, float w)? GroundAt(string animation, float elapsed)
        {
            var name = Animations.ContainsKey(animation) ? animation : "idle";
            if (!ground.TryGetValue(name, out var cells) || cells.Length == 0 || !Animations.ContainsKey(name)) return null;
            var f = Math.Max(0, Math.Min(Animations[name].FrameAt(elapsed), cells.Length - 1));
            return (cells[f].x, groundY, cells[f].w);
        }

        /// <summary>The contact shadow (over a faint floor light) under the feet of the frame drawn in <paramref name="dst"/>
        /// (any size), mirrored with it, a little wider than the feet. Drawn before the sprite. Sheets without ground metadata
        /// get one under the middle of the cell.</summary>
        public void DrawShadow(Canvas canvas, Art art, string animation, float elapsed, RectF dst, bool flip = false, float alpha = 1f)
        {
            var k = dst.W / NativeCell;
            var (gx, gy, gw) = GroundAt(animation, elapsed) ?? (NativeCell / 2f, 94f, 20f);
            var x = dst.X + (flip ? NativeCell - gx : gx) * k;
            GroundShadow.Draw(canvas, art, x, dst.Y + gy * k, (gw + ShadowMargin) * k, Math.Max(1, (int)Math.Round(k)), alpha, GroundShadow.FloorLight);
        }

        /// <summary>The halo cell of <paramref name="animation"/> at <paramref name="elapsed"/> (default when the hero has none).</summary>
        public Sprite Halo(string animation, float elapsed)
        {
            if (haloTex == null) return default;
            var anim = Animations[Animations.ContainsKey(animation) ? animation : "idle"];
            var frame = anim.FrameAt(elapsed);
            return new Sprite(haloTex, frame % haloColumns * haloCell, (anim.Row + frame / haloColumns) * haloCell, haloCell, haloCell);
        }

        /// <summary>Adds the halo over a sprite drawn at <paramref name="dst"/>; additive light ignores the canvas alpha and tint,
        /// so it is scaled by both here.</summary>
        public void DrawHalo(Canvas canvas, string animation, float elapsed, RectF dst, bool flip = false, Rgba? tint = null)
        {
            var s = Halo(animation, elapsed);
            if (!s.Valid) return;
            var t = tint ?? Rgba.White;
            var k = MathX.Clamp01(canvas.Alpha) * HaloGain * Math.Max(t.R, Math.Max(t.G, t.B)) / 255f;
            var v = MathX.Round(255 * k);
            if (v <= 2) return;
            canvas.BlitFlipped(s, dst, flip, false, new Rgba(v, v, v), Blend.Add);
        }

        public float Seconds(string name) => Animations.TryGetValue(name, out var a) ? a.Total : 0f;
        public float StrikeSeconds => StrikeFrame.HasValue && Animations.TryGetValue("attack", out var a) ? a.SecondsUntil(StrikeFrame.Value) : 0f;
        public float CastSeconds => CastFrame.HasValue && Animations.TryGetValue("cast", out var a) ? a.SecondsUntil(CastFrame.Value) : 0f;
        /// <summary>Weapon contact offset from the centre of the 192 px sprite (metadata uses the 96 px canvas).</summary>
        public (float x, float y)? StrikeOffset => StrikePoint.HasValue ? (2 * StrikePoint.Value.x - 96, 2 * StrikePoint.Value.y - 96) : ((float, float)?)null;
        public (float x, float y)? CastOffset => CastPoint.HasValue ? (2 * CastPoint.Value.x - 96, 2 * CastPoint.Value.y - 96) : ((float, float)?)null;

        /// <summary>The frame of <paramref name="animation"/> at <paramref name="elapsed"/>, from the sheet whose cell divides <paramref name="size"/>.</summary>
        public Sprite Frame(string animation, float elapsed, int size, out float scale)
        {
            var name = Animations.ContainsKey(animation) ? animation : "idle";
            var anim = Animations[name];
            var fit = sheets.Keys.Where(c => size % c == 0).ToList();
            var cell = fit.Count > 0 ? fit.Max() : Cell;
            var (tex, columns, split) = sheets[cell];
            var frame = anim.FrameAt(elapsed);
            var row = anim.Row * split + frame / columns; var col = frame % columns;
            scale = size / (float)cell;
            return new Sprite(tex, col * cell, row * cell, cell, cell);
        }
    }

    /// <summary>infrastructure/enemy_sprites.EnemySheet: native cells drawn ×scale.</summary>
    public sealed class EnemySheet
    {
        public string Id { get; }
        public int CellW { get; }
        public int CellH { get; }
        public int Scale { get; }
        public (int w, int h) Size => (CellW * Scale, CellH * Scale);
        public (int x, int y) Anchor { get; }
        public Dictionary<string, SpriteAnimation> Animations { get; } = new Dictionary<string, SpriteAnimation>();
        public Dictionary<string, int[]> Strikes { get; } = new Dictionary<string, int[]>();
        public Dictionary<string, bool> BladeEvents { get; } = new Dictionary<string, bool>();
        public Dictionary<string, string> Moves { get; } = new Dictionary<string, string>();
        public bool IsBoss { get; }
        public bool IsElite { get; }
        public int Top { get; }
        /// <summary>Opaque bounds of idle frame 0 in native px (x, y, w, h): the combat-log portrait.</summary>
        public (int x, int y, int w, int h) IdleBox { get; }
        public string[] Terminal { get; }
        public Tex Texture { get; }
        public Tex BladeTexture { get; }
        public int BladeSize { get; }
        public int BladeRotations { get; }
        /// <summary>Soft light of the sheet's emissive layer, same cells (enemies drawn by code in Tools/VfxLab/enemies/*.html
        /// have one; the older sheets do not). Added over the sprite, the game has no bloom.</summary>
        public Tex HaloTexture { get; }
        public float HaloGain { get; }
        public bool HasHalo => HaloTexture != null;
        /// <summary>The light travels at half its size (it is a blur): how many times smaller its cells are.</summary>
        public int HaloShrink { get; } = 1;
        /// <summary>Whose sound each clip makes, when it is not its own (VOICE in its file of Tools/SpriteEnemies).</summary>
        public Dictionary<string, string> Sounds { get; } = new Dictionary<string, string>();
        /// <summary>Colours and places of its sparks, when they come with the sheet and not in <see cref="EnemyAnimator.Styles"/>.</summary>
        public EnemyFxStyle Fx { get; }
        private readonly int columns;
        /// <summary>Animations that do not begin a row of their own (the sheets of the crowd have no empty cells): their first cell.</summary>
        private readonly Dictionary<string, int> first = new Dictionary<string, int>();
        public Dictionary<string, object> Meta { get; }

        public EnemySheet(string id, string json, Func<string, Tex> load)
        {
            Id = id; Meta = Json.Obj(Json.Parse(json));
            CellW = Json.Int(Meta.Get("cell_w")); CellH = Json.Int(Meta.Get("cell_h")); Scale = Math.Max(1, Json.Int(Meta.Get("scale"), 2));
            Texture = load("Enemies/" + System.IO.Path.GetFileNameWithoutExtension(Json.Str(Meta.Get("sheet"))));
            foreach (var pair in Json.Obj(Meta.Get("animations")))
            {
                var a = Json.Obj(pair.Value);
                Animations[pair.Key] = new SpriteAnimation(Json.Int(a.Get("row")), Json.Nums(a.Get("durations_ms")).Select(ms => (float)(ms / 1000.0)).ToArray(), (bool)a.Get("loop"));
            }
            columns = Math.Max(1, Json.Int(Meta.Get("columns"), 24)); foreach (var pair in Json.Obj(Meta.Get("animations"))) { var a = Json.Obj(pair.Value); if (a.Get("first") != null) first[pair.Key] = Json.Int(a.Get("first")); }
            var fx = Json.Obj(Meta.Get("fx")); if (fx != null) Fx = EnemyFxStyle.Read(fx);
            var sounds = Json.Obj(Meta.Get("sounds")); if (sounds != null) foreach (var pair in sounds) Sounds[pair.Key] = Json.Str(pair.Value);
            var anchor = Json.Ints(Meta.Get("anchor"));
            Anchor = anchor != null ? (anchor[0] * Scale, anchor[1] * Scale) : (CellW / 2 * Scale, CellH * Scale);
            var events = Json.Obj(Meta.Get("events"));
            if (events != null)
                foreach (var pair in events)
                {
                    var ev = Json.Obj(pair.Value); if (ev == null) continue;
                    var s = Json.Ints(ev.Get("strikes")); if (s != null) Strikes[pair.Key] = s;
                    if (ev.Get("blades") is bool b) BladeEvents[pair.Key] = b;
                }
            var moves = Json.Obj(Meta.Get("moves"));
            if (moves != null) foreach (var pair in moves) Moves[pair.Key] = Json.Str(pair.Value);
            IsBoss = Meta.Get("boss") is bool boss && boss; IsElite = Meta.Get("elite") is bool elite && elite;
            Top = Json.Int(Meta.Get("top_native")) * Scale;
            var box = Json.Ints(Meta.Get("idle_bbox_native"));
            IdleBox = box != null && box.Length == 4 ? (box[0], box[1], box[2] - box[0], box[3] - box[1]) : (0, 0, CellW, CellH);
            var terminal = Json.Arr(Meta.Get("terminal"));
            Terminal = terminal == null ? Array.Empty<string>() : terminal.Select(Json.Str).Where(Animations.ContainsKey).ToArray();
            var blade = Json.Obj(Meta.Get("blade"));
            if (blade != null)
            {
                BladeTexture = load("Enemies/" + System.IO.Path.GetFileNameWithoutExtension(Json.Str(blade.Get("sheet"))));
                BladeSize = Json.Int(blade.Get("size")); BladeRotations = Json.Int(blade.Get("rotations"));
            }
            var halo = Json.Obj(Meta.Get("halo"));
            if (Json.Str(halo?.Get("sheet")) != null)
            {
                HaloTexture = load("Enemies/" + System.IO.Path.GetFileNameWithoutExtension(Json.Str(halo.Get("sheet"))));
                HaloGain = (float)Json.Num(halo.Get("gain"), 0.55); HaloShrink = Math.Max(1, Json.Int(halo.Get("shrink"), 1));
            }
        }
        private (int x, int y) Cell(string name, int frame) { if (!first.TryGetValue(name, out var f)) return (frame, Animations[name].Row); f += frame; return (f % columns, f / columns); }

        public float Seconds(string animation) => Animations.TryGetValue(animation, out var a) ? a.Total : 0f;
        public Sprite Frame(string animation, float elapsed)
        {
            var name = Animations.ContainsKey(animation) ? animation : "idle";
            var anim = Animations[name];
            var frame = anim.FrameAt(elapsed);
            var (x, y) = Cell(name, frame); return new Sprite(Texture, x * CellW, y * CellH, CellW, CellH);
        }
        /// <summary>The halo cell of <paramref name="animation"/> at <paramref name="elapsed"/> (default when the sheet has none).</summary>
        public Sprite Halo(string animation, float elapsed)
        {
            if (HaloTexture == null) return default;
            var name = Animations.ContainsKey(animation) ? animation : "idle";
            var anim = Animations[name];
            var (x, y) = Cell(name, anim.FrameAt(elapsed)); int w = CellW / HaloShrink, h = CellH / HaloShrink; return new Sprite(HaloTexture, x * w, y * h, w, h);
        }
        public Sprite Portrait()
        {
            var idle = Animations.TryGetValue("idle", out var a) ? a.Row : 0;
            return new Sprite(Texture, IdleBox.x, idle * CellH + IdleBox.y, IdleBox.w, IdleBox.h);
        }
        public Sprite Blade(int rotation) => new Sprite(BladeTexture, (rotation % Math.Max(1, BladeRotations)) * BladeSize, 0, BladeSize, BladeSize);
        public float[] StrikeSeconds(string animation)
        {
            if (!Animations.TryGetValue(animation, out var anim)) return Array.Empty<float>();
            if (!Strikes.TryGetValue(animation, out var frames)) frames = animation == "attack" ? new[] { 3 } : Array.Empty<int>();
            return frames.Where(f => f >= 0 && f <= anim.Durations.Length).Select(anim.SecondsUntil).ToArray();
        }
        public string AnimationForMove(string moveId, string fallback) =>
            moveId != null && Moves.TryGetValue(moveId, out var name) && Animations.ContainsKey(name) ? name : fallback;
    }

    /// <summary>All art and metadata of the game, loaded once (the infrastructure layer of the original).</summary>
    public sealed class Art
    {
        private readonly IRenderBackend backend;
        private readonly IAssetSource source;
        private readonly Dictionary<string, Tex> textures = new Dictionary<string, Tex>();
        private readonly Dictionary<string, (int x, int y, int w, int h, int[] slice)> kit = new Dictionary<string, (int, int, int, int, int[])>();
        private readonly Dictionary<string, (int x, int y, int w, int h)> icons = new Dictionary<string, (int, int, int, int)>();
        private readonly Dictionary<string, (int x, int y, int w, int h)> relics = new Dictionary<string, (int, int, int, int)>();
        private readonly Dictionary<string, HeroSheets> heroes = new Dictionary<string, HeroSheets>();
        private readonly Dictionary<string, EnemySheet> enemies = new Dictionary<string, EnemySheet>();
        private readonly HashSet<string> cardArt = new HashSet<string>();
        public FontRegistry Fonts { get; private set; }
        public Dictionary<string, object> CardLayout { get; private set; }
        public Dictionary<string, object> Dungeon { get; private set; }
        public Dictionary<string, object> Gacha { get; private set; }
        public Tex KitTexture { get; private set; }
        public Tex IconTexture { get; private set; }
        public Tex RelicTexture { get; private set; }
        public int KitScale { get; private set; } = 2;

        public static readonly Dictionary<string, string> EnemySheetIds = new Dictionary<string, string> {
            { "Espectro", "wraith" }, { "Reina Micélida", "mycelid" }, { "La Tejedora", "weaver" }, { "Caballero Hueco", "knight" },
            { "Babosa Ácida", "slime" }, { "Gusano de Tumba", "worm" }, { "Ojo Vigilante", "eye" }, { "Cráneo Ígneo", "skull" },
            { "Murciélago Vampiro", "bat" }, { "Seta Explosiva", "bomb" }, { "Gólem de Musgo", "golem" }, { "Acólito de Ceniza", "acolyte" },
            { "Diablillo", "imp" }, { "Mímico", "mimic" }, { "El Verdugo", "executioner" }, { "Bruja del Pantano", "hag" },
            { "Gárgola", "gargoyle" }, { "Minotauro", "minotaur" }, { "Escorpión Rey", "scorpion" },
        };
        static Art()
        {
            // the sheets of the expansion floors (1-3: Tools/GenerateEnemyArt*.py, redrawn with PixelLab; 4: born in
            // Tools/PixelLab/pixellab_enemy.py), keyed by the Spanish name like the originals
            foreach (var d in LastWish.Domain.EnemyCatalog.ExpansionDefinitions) EnemySheetIds[d.Name] = d.AssetId;
            foreach (var d in LastWish.Domain.EnemyCatalog.Floor2Definitions) EnemySheetIds[d.Name] = d.AssetId;
            foreach (var d in LastWish.Domain.EnemyCatalog.Floor3Definitions) EnemySheetIds[d.Name] = d.AssetId;
            foreach (var d in LastWish.Domain.EnemyCatalog.Floor4Definitions) EnemySheetIds[d.Name] = d.AssetId;
            foreach (var d in LastWish.Domain.EnemyCatalog.VarietyDefinitions) EnemySheetIds[d.Name] = d.AssetId;   // Tools/SpriteEnemies
            foreach (var d in LastWish.Domain.EnemyCatalog.HordeDefinitions) EnemySheetIds[d.Name] = d.AssetId;
            foreach (var d in LastWish.Domain.EnemyCatalog.CrowdDefinitions) EnemySheetIds[d.Name] = d.AssetId;
        }
        public static readonly Dictionary<string, string> HeroIds = new Dictionary<string, string> {
            { "La Guerrera", "warrior" }, { "El Guerrero", "warrior" }, { "El Mago", "mage" }, { "La Pícara", "rogue" }, { "El Pícaro", "rogue" },
        };

        public Art(IRenderBackend backend, IAssetSource source) { this.backend = backend; this.source = source; }

        public Tex Texture(string key)
        {
            if (!textures.TryGetValue(key, out var tex)) textures[key] = tex = backend.LoadTexture(key);
            return tex;
        }

        /// <summary>Asks for a texture without stopping the frame: true when it can be drawn at once.</summary>
        public bool Request(string key) => textures.ContainsKey(key) || !(backend is ITextureStreaming streaming) || streaming.Request(key);
        /// <summary>Lets a texture go; it is loaded again if it is ever drawn. A backend that cannot keeps it.</summary>
        public bool Unload(string key)
        {
            if (!(backend is ITextureStreaming streaming)) return false;
            textures.Remove(key); streaming.Unload(key); return true;
        }

        /// <summary>Text of a JSON asset (key without extension), for metadata outside <see cref="LoadCore"/> (Cards/Anim/anim).</summary>
        public string ReadText(string key) => source.ReadText(key);

        /// <summary>Loads the small always-needed assets (fonts, kit, icons, relics, metadata).</summary>
        public void LoadCore()
        {
            BitmapFont F(string key) => new BitmapFont(key, Texture("Fonts/" + key), source.ReadText("Fonts/" + key));
            Fonts = new FontRegistry(F("lw8"), F("lw16"), F("lw8b"), F("lw16b"), F("tiny5"), F("jersey15"), F("jersey10"));
            KitTexture = Texture("Ui/kit");
            var kitMeta = Json.Obj(Json.Parse(source.ReadText("Ui/kit")));
            KitScale = Json.Int(kitMeta.Get("scale"), 2);
            foreach (var pair in Json.Obj(kitMeta.Get("pieces")))
            {
                var p = Json.Obj(pair.Value); var r = Json.Ints(p.Get("rect"));
                kit[pair.Key] = (r[0], r[1], r[2], r[3], Json.Ints(p.Get("slice")));
            }
            IconTexture = Texture("Ui/icons");
            foreach (var pair in Json.Obj(Json.Obj(Json.Parse(source.ReadText("Ui/icons"))).Get("icons")))
            { var r = Json.Ints(pair.Value); icons[pair.Key] = (r[0], r[1], r[2], r[3]); }
            RelicTexture = Texture("Relics/relics");
            foreach (var pair in Json.Obj(Json.Parse(source.ReadText("Relics/relics"))))
            { var r = Json.Ints(pair.Value); relics[pair.Key] = (r[0], r[1], r[2], r[3]); }
            CardLayout = Json.Obj(Json.Parse(source.ReadText("Cards/layout")));
            foreach (var id in Json.Arr(CardLayout.Get("art"))) cardArt.Add(Json.Str(id));
            Dungeon = Json.Obj(Json.Parse(source.ReadText("Dungeon/dungeon")));
            Gacha = Json.Obj(Json.Parse(source.ReadText("Gacha/gacha")));
        }

        // ---------------------------------------------------------------- kit
        public bool HasKitPiece(string name) => kit.ContainsKey(name);
        public Sprite KitPiece(string name)
        {
            if (!kit.TryGetValue(name, out var p)) return default;
            return new Sprite(KitTexture, p.x, p.y, p.w, p.h);
        }
        public (int w, int h) KitSize(string name) => kit.TryGetValue(name, out var p) ? (p.w, p.h) : (0, 0);

        /// <summary>ui_kit.kit_slice drawn at <paramref name="dst"/>: corners kept, edges and centre tiled at native scale.</summary>
        public void DrawKitSlice(Canvas canvas, string name, RectF dst, int scale = 2, Rgba? tint = null)
        {
            if (!kit.TryGetValue(name, out var p) || dst.W <= 0 || dst.H <= 0) return;
            var color = tint ?? Rgba.White;
            var sl = p.slice ?? new[] { 0, 0, 0, 0 };
            int left = sl[0], top = sl[1], right = sl[2], bottom = sl[3];
            var nativeW = Math.Max(1, (int)Math.Round(dst.W / scale, MidpointRounding.ToEven));
            var threeSlice = top == 0 && bottom == 0;
            var builtW = Math.Max(nativeW, left + right);
            var builtH = threeSlice ? p.h : Math.Max(Math.Max(1, (int)Math.Round(dst.H / scale, MidpointRounding.ToEven)), top + bottom);
            var sx = dst.W / builtW; var sy = dst.H / builtH;
            int midW = p.w - left - right, midH = p.h - top - bottom;
            var cols = new[] { (0, left, 0, left), (left, midW, left, builtW - left - right), (p.w - right, right, builtW - right, right) };
            var rows = new[] { (0, top, 0, top), (top, midH, top, builtH - top - bottom), (p.h - bottom, bottom, builtH - bottom, bottom) };
            foreach (var (srcX, srcW, dstX, dstW) in cols)
                foreach (var (srcY, srcH, dstY, dstH) in rows)
                {
                    if (srcW <= 0 || srcH <= 0 || dstW <= 0 || dstH <= 0) continue;
                    for (var y = 0; y < dstH; y += srcH)
                        for (var x = 0; x < dstW; x += srcW)
                        {
                            var w = Math.Min(srcW, dstW - x); var h = Math.Min(srcH, dstH - y);
                            canvas.BlitRect(new Sprite(KitTexture, p.x + srcX, p.y + srcY, w, h),
                                new RectF(dst.X + (dstX + x) * sx, dst.Y + (dstY + y) * sy, w * sx, h * sy), color);
                        }
                }
        }

        // ---------------------------------------------------------------- icons / relics
        public bool HasIcon(string name) => name != null && icons.ContainsKey(name);
        public Sprite Icon(string name)
        {
            if (name == null || !icons.TryGetValue(name, out var r)) return default;
            return new Sprite(IconTexture, r.x, r.y, r.w, r.h);
        }
        public Sprite Relic(string name) => Relic(name, ChromaKind.None);
        /// <summary>The icon of a relic; a golden or diamond one is made of gold or of diamond (Tools/GildRelics.py).</summary>
        public Sprite Relic(string name, ChromaKind chroma)
        {
            if (name == null || !relics.TryGetValue(name, out var r)) return default;
            var sheet = chroma == ChromaKind.Golden ? Texture("Relics/relics_golden") : chroma == ChromaKind.Diamond ? Texture("Relics/relics_diamond") : RelicTexture;
            return new Sprite(sheet, r.x, r.y, r.w, r.h);
        }

        // ---------------------------------------------------------------- cards
        public static string RarityKey(int rarity)
        {
            switch (rarity) { case 2: return "UNCOMMON"; case 3: return "RARE"; case 4: return "EPIC"; case 5: return "LEGENDARY"; default: return "COMMON"; }
        }
        public Sprite CardFrame(int rarity)
        {
            var info = Json.Obj(Json.Obj(CardLayout.Get("frames")).Get(RarityKey(rarity)));
            return info == null ? default : new Sprite(Texture(Json.Str(info.Get("file"))));
        }
        public (double x0, double y0, double x1, double y1) CardArtZone(int rarity)
        {
            var art = Json.Obj(Json.Obj(Json.Obj(CardLayout.Get("frames")).Get(RarityKey(rarity))).Get("art"));
            return (Json.Num(art.Get("x0")), Json.Num(art.Get("y0")), Json.Num(art.Get("x1")), Json.Num(art.Get("y1")));
        }
        public Dictionary<string, object> CardZone(string name) => Json.Obj(Json.Obj(CardLayout.Get("zones")).Get(name));
        /// <summary>A closed pack; golden and diamond ones have their metal and leather made of it (Tools/PixelLab/card_back.py).</summary>
        public Sprite PackArt(string theme, ChromaKind chroma = ChromaKind.None)
        {
            var rel = Json.Str(Json.Obj(CardLayout.Get("packs")).Get(theme));
            return rel == null ? default : new Sprite(Texture(chroma == ChromaKind.None ? rel : rel + "_" + ChromaFx.Suffix(chroma)));
        }
        public Sprite CardBack => new Sprite(Texture("Cards/back"));
        public bool HasCardArt(string cardId) => cardId != null && cardArt.Contains(cardId);
        public Sprite CardArt(string cardId) => HasCardArt(cardId) ? new Sprite(Texture("Cards/Art/" + cardId)) : default;
        private static readonly HashSet<string> PlaceholderTypes = new HashSet<string> { "attack", "skill", "power" };
        /// <summary>The generic icon of a card type without art (fallback; every catalog card has its own art); status cards have none.</summary>
        public Sprite CardPlaceholder(string type)
        {
            var key = (type ?? "").ToLowerInvariant();
            return PlaceholderTypes.Contains(key) ? new Sprite(Texture("Cards/Placeholder/" + key)) : default;
        }

        // ---------------------------------------------------------------- sheets
        public HeroSheets Hero(string id)
        {
            if (id == null) return null;
            if (!heroes.TryGetValue(id, out var sheets)) heroes[id] = sheets = new HeroSheets(id, source.ReadText("Heroes/" + id), Texture);
            return sheets;
        }
        public static string HeroIdFor(string playerName) => playerName != null && HeroIds.TryGetValue(playerName, out var id) ? id : null;
        public EnemySheet EnemySheetById(string id)
        {
            if (id == null) return null;
            if (!enemies.TryGetValue(id, out var sheet)) enemies[id] = sheet = new EnemySheet(id, source.ReadText("Enemies/" + id + "_sheet"), Texture);
            enemyOrder.Remove(id); enemyOrder.Add(id); return sheet;
        }
        private readonly List<string> enemyOrder = new List<string>();   // the last asked for, last
        public int EnemiesLoaded => enemies.Count;
        /// <summary>Lets go of the enemies that were asked for longest ago until only <paramref name="keep"/> are left: a phone has no room for all of them. They are read again when they come back.
        /// Only between fights: a scene holds the sheets it draws.</summary>
        public void TrimEnemies(int keep)
        {
            while (enemies.Count > keep && enemyOrder.Count > 0)
            {
                var id = enemyOrder[0]; enemyOrder.RemoveAt(0); if (!enemies.TryGetValue(id, out var sheet)) continue;
                enemies.Remove(id); foreach (var tex in new[] { sheet.Texture, sheet.HaloTexture, sheet.BladeTexture }) if (tex != null) Unload(tex.Key);
            }
        }
        public EnemySheet SheetForEnemy(string name) => name != null && EnemySheetIds.TryGetValue(name, out var id) ? EnemySheetById(id) : null;

        /// <summary>Procedural texture cache (soft glows, vignettes, etc.).</summary>
        public Tex Procedural(string key, int w, int h, Func<Rgba[]> build, bool smooth = false)
        {
            if (!textures.TryGetValue(key, out var tex)) textures[key] = tex = backend.CreateTexture(key, w, h, build(), smooth);
            return tex;
        }
    }
}
