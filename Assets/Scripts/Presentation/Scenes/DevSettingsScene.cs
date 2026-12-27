using System;
using System.Collections.Generic;
using System.Globalization;
using System.Linq;
using LastWish.Domain;

namespace LastWish.Presentation
{
    /// <summary>infrastructure/dev_settings.py: dev_settings.json (invalid values fall back to the defaults).</summary>
    public static class DevSettings
    {
        public const string File = "dev_settings.json";
        private static object Num(object v, object fallback, double lo, double hi, bool integer)
        {
            if (!(v is long) && !(v is double)) return fallback;
            var d = Json.Num(v);
            if (double.IsNaN(d) || double.IsInfinity(d)) return fallback;
            d = Math.Max(lo, Math.Min(hi, d));
            return integer ? (object)(int)d : d;
        }
        /// <summary>Goes up when the starting purse changes: a saved one that nobody touched by hand follows it.</summary>
        private const int Economy = 4;
        private const int OldStartingGold = 2000;
        private static readonly int[] SmallerPurses = { 150, 240 };
        public static void Apply(object raw)
        {
            Tuning.Reset();
            var data = Json.Obj(raw); if (data == null) return;
            var t = Tuning.Current;
            var chances = Json.Obj(data.Get("chroma_chances"));
            if (chances != null) foreach (var pair in chances) if (pair.Value is long || pair.Value is double) t.ChromaChances[pair.Key] = (double)Num(pair.Value, 0.0, 0, 1, false);
            t.AllClassCards = data.Get("all_class_cards") is bool a && a;
            t.Invincible = data.Get("invincible") is bool b && b;
            t.StartingGold = (int)Num(data.Get("starting_gold"), t.StartingGold, 0, 1000000, true);
            if (data.Get("economy") == null && t.StartingGold == OldStartingGold) t.StartingGold = Tuning.DefaultStartingGold;   // saved before the purse got smaller, and never touched by hand
            if ((double)Num(data.Get("economy"), 1.0, 0, 100, false) < Economy && Array.IndexOf(SmallerPurses, t.StartingGold) >= 0) t.StartingGold = Tuning.DefaultStartingGold;   // and before it got a little bigger
            t.GoldMultiplier = (double)Num(data.Get("gold_multiplier"), 1.0, 0, 100, false);
            t.ExtraMana = (int)Num(data.Get("extra_mana"), 0, 0, 20, true);
            t.ExtraDraw = (int)Num(data.Get("extra_draw"), 0, 0, 20, true);
            t.ExtraMaxHp = (int)Num(data.Get("extra_max_hp"), 0, 0, 10000, true);
            t.ExtraLuck = (int)Num(data.Get("extra_luck"), 0, 0, 1000, true);
            t.ExtraDamage = (int)Num(data.Get("extra_damage"), 0, 0, 10000, true);
            t.ExtraDexterity = (int)Num(data.Get("extra_dexterity"), 0, 0, 10000, true);
            t.ForcedBoss = (int)Num(data.Get("forced_boss"), 0, 0, EnemyCatalog.BossKeys(EnemyRoster.Expanded).Count, true);
            t.ForcedEncounter = (int)Num(data.Get("forced_encounter"), 0, 0, 99, true);
            t.BossRooms = data.Get("boss_rooms") is bool c && c;
            t.ForcedElite = (int)Num(data.Get("forced_elite"), 0, 0, EnemyCatalog.EliteList(EnemyRoster.Expanded).Count, true);
            t.EliteRooms = data.Get("elite_rooms") is bool d && d;
            t.GachaRooms = data.Get("gacha_rooms") is bool e && e;
            t.FusionRooms = data.Get("fusion_rooms") is bool f && f;
            var decks = Json.Obj(data.Get("start_decks"));   // the cards by their code (RunContent.CodeOf); one that the game no longer has is left out
            if (decks != null) foreach (var hero in Characters.All) if (decks.Get(RunContent.ClassOf(hero)) is List<object> codes) t.SetStartDeck(hero, codes.Select(c => RunContent.FromCode(c as string)));
            var relics = Json.Obj(data.Get("start_relics"));
            if (relics != null) foreach (var hero in Characters.All) if (relics.Get(RunContent.ClassOf(hero)) is List<object> codes) t.SetStartRelics(hero, codes.Select(c => RunContent.RelicFromCode(c as string)));
        }
        public static void Load(IStorage storage)
        {
            try { var text = storage?.Read(File); if (text == null) { Tuning.Reset(); return; } Apply(Json.Parse(text)); }
            catch (Exception) { Tuning.Reset(); }
        }
        public static void Save(IStorage storage)
        {
            var t = Tuning.Current;
            storage?.Write(File, Json.Write(new Dictionary<string, object> {
                { "chroma_chances", t.ChromaChances.ToDictionary(p => p.Key, p => (object)p.Value) }, { "all_class_cards", t.AllClassCards },
                { "economy", Economy }, { "starting_gold", t.StartingGold }, { "gold_multiplier", t.GoldMultiplier }, { "invincible", t.Invincible },
                { "extra_mana", t.ExtraMana }, { "extra_draw", t.ExtraDraw }, { "extra_max_hp", t.ExtraMaxHp }, { "extra_luck", t.ExtraLuck },
                { "extra_damage", t.ExtraDamage }, { "extra_dexterity", t.ExtraDexterity }, { "forced_boss", t.ForcedBoss },
                { "forced_encounter", t.ForcedEncounter }, { "boss_rooms", t.BossRooms }, { "forced_elite", t.ForcedElite },
                { "elite_rooms", t.EliteRooms }, { "gacha_rooms", t.GachaRooms }, { "fusion_rooms", t.FusionRooms },
                { "start_decks", Characters.All.Where(t.HasStartDeck).ToDictionary(h => RunContent.ClassOf(h), h => (object)t.StartDeck(h).Select(c => (object)RunContent.CodeOf(c)).ToList()) },
                { "start_relics", Characters.All.Where(h => t.StartRelics(h).Count > 0).ToDictionary(h => RunContent.ClassOf(h), h => (object)t.StartRelics(h).Select(r => (object)RunContent.CodeOf(r)).ToList()) } }));
        }
    }

    public enum DevAction { None, StartDeck, Collection }

    /// <summary>
    /// "Pruebas" (scenes/dev_settings_scene.py), laid out again on 2026-12-25: every knob says when it is not at its normal value and has its own way back to it, and one
    /// button puts them all back (and undoes it). From here the player also puts together a starting deck (<see cref="StartDeckScene"/>) and opens the collection.
    /// </summary>
    public sealed class DevSettingsScene : Scene
    {
        private enum Kind { Percent, Number, Toggle, Action }
        private sealed class Row
        {
            public string Label; public Kind Kind; public string Attr = ""; public double Step = 1, Lo, Hi; public string Fmt = "{}";
            public string ChromaKind = ""; public int Column; public string[] Labels;
        }
        private static readonly Rgba On = new Rgba(150, 230, 130), Off = new Rgba(196, 140, 132), Changed = new Rgba(252, 214, 112);
        private const int RowW = 604, RowH = 35, RowGap = 41, Top = 118, BigStep = 10, LeftX = 24, RightX = 652;
        private static readonly RectF BackRect = new RectF(24, 14, 150, 40), ResetRect = new RectF(956, 14, 300, 40);
        private static readonly RectF DeckRect = new RectF(LeftX, Top + 8 * RowGap + 8, 298, 48), CollectionRect = new RectF(LeftX + 306, Top + 8 * RowGap + 8, 298, 48);
        private static readonly string[] SectionTitles = { "Probabilidades y partida", "Stats del héroe y enemigos" };
        private static readonly Dictionary<string, string> KindLabel = new Dictionary<string, string> { { "card", "cartas" }, { "relic", "reliquias" }, { "pack", "sobres" } };
        private static readonly Tuning Usual = new Tuning();
        private readonly List<Row> rows; private readonly DungeonBackdrop backdrop;
        private int selected; private float time; private bool pressed; private (float x, float y) mouse = (-1, -1);
        private Tuning undo;
        private readonly List<RectF> rowRects = new List<RectF>();
        private readonly List<(RectF minus, RectF plus, RectF back)?> buttons = new List<(RectF, RectF, RectF)?>();
        public bool Cleared { get; set; }
        /// <summary>Another screen to open over this one.</summary>
        public DevAction Requested { get; set; }

        public DevSettingsScene(GameContext game) : base(game) { rows = BuildRows(); backdrop = new DungeonBackdrop(Art, 13); Place(); }

        private static List<Row> BuildRows()
        {
            const EnemyRoster roster = EnemyRoster.Expanded;   // the menu run uses the floor-1 and floor-2 expansion
            var bosses = Enumerable.Range(0, EnemyCatalog.BossKeys(roster).Count + 1).Select(i => EnemyCatalog.BossLabel(i, roster)).ToArray();
            var encounters = Enumerable.Range(0, EnemyCatalog.EncounterTotal(roster) + 1).Select(i => EnemyCatalog.EncounterLabel(i, roster)).ToArray();
            var elites = Enumerable.Range(0, EnemyCatalog.EliteList(roster).Count + 1).Select(i => EnemyCatalog.EliteLabel(i, roster)).ToArray();
            var list = new List<Row>();
            foreach (var kind in Tuning.ChromaKinds)
                list.Add(new Row { Label = "Probabilidad " + KindLabel[kind] + " " + (kind == "pack" ? "dorado" : "dorada") + "s", Kind = Kind.Percent, ChromaKind = kind });
            list.AddRange(new[] {
                new Row { Label = "Cartas de todas las clases", Kind = Kind.Toggle, Attr = "all_class_cards" },
                new Row { Label = "Oro inicial (nueva partida)", Kind = Kind.Number, Attr = "starting_gold", Step = 250, Lo = 0, Hi = 99750 },
                new Row { Label = "Multiplicador de oro", Kind = Kind.Number, Attr = "gold_multiplier", Step = 0.5, Lo = 0, Hi = 20, Fmt = "x{g}" },
                new Row { Label = "Invencible", Kind = Kind.Toggle, Attr = "invincible" },
                new Row { Label = "Todas las salas: la Alquimista", Kind = Kind.Toggle, Attr = "fusion_rooms" },
                new Row { Label = "Mazo inicial", Kind = Kind.Action, Attr = "deck" },
                new Row { Label = "Colección", Kind = Kind.Action, Attr = "collection" },
                new Row { Label = "Suerte extra", Kind = Kind.Number, Attr = "extra_luck", Step = 1, Lo = 0, Hi = 200, Fmt = "+{}", Column = 1 },
                new Row { Label = "Daño extra", Kind = Kind.Number, Attr = "extra_damage", Step = 1, Lo = 0, Hi = 999, Fmt = "+{}", Column = 1 },
                new Row { Label = "Destreza extra", Kind = Kind.Number, Attr = "extra_dexterity", Step = 1, Lo = 0, Hi = 999, Fmt = "+{}", Column = 1 },
                new Row { Label = "HP máximo extra", Kind = Kind.Number, Attr = "extra_max_hp", Step = 25, Lo = 0, Hi = 1000, Fmt = "+{}", Column = 1 },
                new Row { Label = "Maná extra por combate", Kind = Kind.Number, Attr = "extra_mana", Step = 1, Lo = 0, Hi = 10, Fmt = "+{}", Column = 1 },
                new Row { Label = "Cartas extra por turno", Kind = Kind.Number, Attr = "extra_draw", Step = 1, Lo = 0, Hi = 10, Fmt = "+{}", Column = 1 },
                new Row { Label = "Jefe forzado", Kind = Kind.Number, Attr = "forced_boss", Step = 1, Lo = 0, Hi = bosses.Length - 1, Column = 1, Labels = bosses },
                new Row { Label = "Enemigos de los combates", Kind = Kind.Number, Attr = "forced_encounter", Step = 1, Lo = 0, Hi = encounters.Length - 1, Column = 1, Labels = encounters },
                new Row { Label = "Élite de las salas élite", Kind = Kind.Number, Attr = "forced_elite", Step = 1, Lo = 0, Hi = elites.Length - 1, Column = 1, Labels = elites },
                new Row { Label = "Todas las salas: el jefe", Kind = Kind.Toggle, Attr = "boss_rooms", Column = 1 },
                new Row { Label = "Todas las salas: élite", Kind = Kind.Toggle, Attr = "elite_rooms", Column = 1 },
                new Row { Label = "Todas las salas: gachapón", Kind = Kind.Toggle, Attr = "gacha_rooms", Column = 1 },
                new Row { Label = "Restablecer todo", Kind = Kind.Action, Attr = "reset", Column = 1 },
                new Row { Label = "Volver", Kind = Kind.Action, Attr = "back", Column = 1 },
            });
            return list;
        }

        // ------------------------------------------------------------------ the knobs
        private static bool GetBool(Tuning t, string attr)
        {
            switch (attr)
            {
                case "all_class_cards": return t.AllClassCards; case "invincible": return t.Invincible; case "boss_rooms": return t.BossRooms;
                case "elite_rooms": return t.EliteRooms; case "gacha_rooms": return t.GachaRooms; case "fusion_rooms": return t.FusionRooms; default: return false;
            }
        }
        private static void SetBool(string attr, bool v)
        {
            var t = Tuning.Current;
            switch (attr)
            {
                case "all_class_cards": t.AllClassCards = v; break; case "invincible": t.Invincible = v; break; case "boss_rooms": t.BossRooms = v; break;
                case "elite_rooms": t.EliteRooms = v; break; case "gacha_rooms": t.GachaRooms = v; break; case "fusion_rooms": t.FusionRooms = v; break;
            }
        }
        private static double GetNumber(Tuning t, string attr)
        {
            switch (attr)
            {
                case "starting_gold": return t.StartingGold; case "gold_multiplier": return t.GoldMultiplier; case "extra_luck": return t.ExtraLuck;
                case "extra_damage": return t.ExtraDamage; case "extra_dexterity": return t.ExtraDexterity; case "extra_max_hp": return t.ExtraMaxHp;
                case "extra_mana": return t.ExtraMana; case "extra_draw": return t.ExtraDraw; case "forced_boss": return t.ForcedBoss;
                case "forced_encounter": return t.ForcedEncounter; case "forced_elite": return t.ForcedElite; default: return 0;
            }
        }
        private static void SetNumber(string attr, double v)
        {
            var t = Tuning.Current; var i = (int)v;
            switch (attr)
            {
                case "starting_gold": t.StartingGold = i; break; case "gold_multiplier": t.GoldMultiplier = v; break; case "extra_luck": t.ExtraLuck = i; break;
                case "extra_damage": t.ExtraDamage = i; break; case "extra_dexterity": t.ExtraDexterity = i; break; case "extra_max_hp": t.ExtraMaxHp = i; break;
                case "extra_mana": t.ExtraMana = i; break; case "extra_draw": t.ExtraDraw = i; break; case "forced_boss": t.ForcedBoss = i; break;
                case "forced_encounter": t.ForcedEncounter = i; break; case "forced_elite": t.ForcedElite = i; break;
            }
        }

        private static bool IsChanged(Row row)
        {
            switch (row.Kind)
            {
                case Kind.Percent: return Math.Abs(Tuning.ChromaChance(ChromaKind.Golden, row.ChromaKind) - Tuning.DefaultChromaChance(ChromaKind.Golden, row.ChromaKind)) > 1e-9;
                case Kind.Number: return GetNumber(Tuning.Current, row.Attr) != GetNumber(Usual, row.Attr);
                case Kind.Toggle: return GetBool(Tuning.Current, row.Attr) != GetBool(Usual, row.Attr);
                default: return false;
            }
        }
        /// <summary>How many knobs are away from normal play.</summary>
        public int ChangedCount => rows.Count(IsChanged);

        private void ResetRow(int index)
        {
            var row = rows[index]; if (!IsChanged(row)) return;
            if (row.Kind == Kind.Percent) Tuning.Current.ChromaChances.Remove(Tuning.ChromaKey(ChromaKind.Golden, row.ChromaKind));
            else if (row.Kind == Kind.Number) SetNumber(row.Attr, GetNumber(Usual, row.Attr));
            else SetBool(row.Attr, GetBool(Usual, row.Attr));
            undo = null; Sound.PlayCancel();
        }

        /// <summary>Everything back to normal play; pressed again, the values there were come back. The starting decks have their own reset.</summary>
        public void ResetAll()
        {
            if (ChangedCount > 0) { undo = Tuning.Current.Clone(); Tuning.ResetValues(); Sound.PlayConfirm(); }
            else if (undo != null) { Tuning.Replace(undo); undo = null; Sound.PlayConfirm(); }
            else Sound.PlayError();
        }

        private static string FormatG(double v) => v.ToString("0.############", CultureInfo.InvariantCulture);

        private static string ValueText(Row row)
        {
            switch (row.Kind)
            {
                case Kind.Percent: return MathX.Round(Tuning.ChromaChance(ChromaKind.Golden, row.ChromaKind) * 100) + " %";
                case Kind.Toggle: return GetBool(Tuning.Current, row.Attr) ? "Sí" : "No";
                case Kind.Number:
                    var value = GetNumber(Tuning.Current, row.Attr);
                    if (row.Labels != null) return value >= 0 && value < row.Labels.Length ? row.Labels[(int)value] : value.ToString(CultureInfo.InvariantCulture);
                    var text = row.Fmt.Contains("{g}") ? FormatG(value) : ((int)value).ToString();
                    return row.Fmt.Replace("{g}", text).Replace("{}", text);
                default: return "";
            }
        }

        private void Adjust(int index, int direction)
        {
            var row = rows[index];
            if (row.Kind == Kind.Percent)
            {
                var current = MathX.Round(Tuning.ChromaChance(ChromaKind.Golden, row.ChromaKind) * 100);
                var value = Math.Max(0, Math.Min(100, MathX.Round((current + 5 * direction) / 5.0) * 5));
                Tuning.Current.ChromaChances[Tuning.ChromaKey(ChromaKind.Golden, row.ChromaKind)] = value / 100.0;
            }
            else if (row.Kind == Kind.Number) SetNumber(row.Attr, Math.Max(row.Lo, Math.Min(row.Hi, GetNumber(Tuning.Current, row.Attr) + row.Step * direction)));
            else if (row.Kind == Kind.Toggle) SetBool(row.Attr, !GetBool(Tuning.Current, row.Attr));
            else return;
            undo = null; Sound.PlayNav();
        }

        private void Activate(int index)
        {
            var row = rows[index];
            if (row.Kind == Kind.Toggle) Adjust(index, 1);
            else if (row.Kind != Kind.Action) return;
            else if (row.Attr == "reset") ResetAll();
            else if (row.Attr == "back") Leave();
            else { Requested = row.Attr == "deck" ? DevAction.StartDeck : DevAction.Collection; undo = null; Sound.PlayConfirm(); }
        }

        private void Leave() { if (!Cleared) { Cleared = true; Sound.PlayCancel(); } }

        // ------------------------------------------------------------------ input
        public override void HandleEvent(in InputEvent e)
        {
            if (Cleared || Requested != DevAction.None) return;
            if (e.Type == EventType.MouseMove || e.Type == EventType.MouseDown) mouse = e.Pos;
            if (e.Type == EventType.KeyDown)
            {
                var step = e.Shift ? BigStep : 1;
                if (e.Key == Key.Up) Select(selected - 1);
                else if (e.Key == Key.Down) Select(selected + 1);
                else if (e.Key == Key.Left) Adjust(selected, -step);
                else if (e.Key == Key.Right) Adjust(selected, step);
                else if (e.Key == Key.Backspace || e.Key == Key.Delete) ResetRow(selected);
                else if (e.Key == Key.R && !e.Repeat) ResetAll();
                else if (e.IsConfirmKey) Activate(selected);
                else if (e.Key == Key.Escape) Leave();
            }
            else if (e.Type == EventType.MouseMove) { for (var i = 0; i < rowRects.Count; i++) if (rowRects[i].Contains(e.Pos) && i != selected) Select(i); }
            else if (e.IsLeftDown) { pressed = true; Click(e.Pos, e.Shift); }
            else if (e.IsLeftUp) pressed = false;
        }

        private void Select(int index)
        {
            index = (index % rows.Count + rows.Count) % rows.Count;
            if (index != selected) { selected = index; Sound.PlayNav(); }
        }

        private void Click((float x, float y) pos, bool shift)
        {
            for (var i = 0; i < rowRects.Count; i++)
            {
                if (!rowRects[i].Contains(pos)) continue;
                selected = i;
                var b = buttons[i];
                if (b.HasValue)
                {
                    var step = shift || Game.Input.Shift ? BigStep : 1;
                    if (b.Value.minus.Contains(pos)) { Adjust(i, -step); return; }
                    if (b.Value.plus.Contains(pos)) { Adjust(i, step); return; }
                    if (b.Value.back.Contains(pos) && IsChanged(rows[i])) { ResetRow(i); return; }
                }
                Activate(i); return;
            }
        }

        // ------------------------------------------------------------------ layout and drawing
        /// <summary>Where a knob or button is, by its name ("extra_luck", "reset", "deck", or the chroma it is about: "card").</summary>
        public RectF RectOf(string attr) => rowRects[rows.FindIndex(r => r.Attr == attr || r.Attr == "" && r.ChromaKind == attr)];
        /// <summary>The button that puts one knob back.</summary>
        public RectF BackRectOf(string attr) => buttons[rows.FindIndex(r => r.Attr == attr || r.Attr == "" && r.ChromaKind == attr)].Value.back;

        private void Place()
        {
            var slots = new[] { 0, 0 };
            foreach (var row in rows)
            {
                if (row.Kind == Kind.Action) { rowRects.Add(row.Attr == "deck" ? DeckRect : row.Attr == "collection" ? CollectionRect : row.Attr == "reset" ? ResetRect : BackRect); buttons.Add(null); continue; }
                var rect = new RectF(row.Column == 0 ? LeftX : RightX, Top + slots[row.Column]++ * RowGap, RowW, RowH); rowRects.Add(rect);
                var wide = row.Labels != null ? 74 : 0;
                buttons.Add((new RectF(rect.Right - 196 - wide, rect.Y + 4, 27, 27), new RectF(rect.Right - 35, rect.Y + 4, 27, 27), new RectF(rect.Right - 232 - wide, rect.Y + 4, 27, 27)));
            }
        }

        private static IEnumerable<string> LuckPreviewLines()
        {
            foreach (var kind in Characters.All)
            {
                var hero = HeroDefinition.ExpandedFor(kind);
                var luck = Tuning.HeroLuck(hero.Luck);
                var weights = Enumerable.Range(1, 5).Select(t => RunState.RarityWeight(t, luck)).ToArray(); var total = weights.Sum();
                var boost = RunState.LuckChromaMultiplier(luck);
                var cardG = Math.Min(1.0, Tuning.ChromaChance(ChromaKind.Golden, "card") * boost);
                var relicG = Math.Min(1.0, Tuning.ChromaChance(ChromaKind.Golden, "relic") * boost);
                yield return hero.Name + " · suerte " + luck;
                yield return "Legendaria " + Pct1(weights[4] / total) + " %  ·  Épica " + Pct1(weights[3] / total) + " %  ·  Rara " + Pct1(weights[2] / total)
                    + " %  ·  Dorada: carta " + MathX.Round(cardG * 100) + " %, reliquia " + MathX.Round(relicG * 100) + " %";
            }
        }
        private static string Pct1(double v) => (v * 100).ToString("0.0", CultureInfo.InvariantCulture);

        public override void Update(float dt) { dt = Math.Min(0.1f, Math.Max(0f, dt)); time += dt; backdrop.Update(dt); }

        /// <summary>The bent arrow of "back to normal", in the pixels of the interface.</summary>
        private Sprite BackArrow() => new Sprite(Art.Procedural("dev_back_arrow", 10, 9, () =>
        {
            var map = new[] { "...#......", "..##......", ".#######..", "..##....#.", "...#.....#", ".........#", ".........#", "........#.", "..######.." };
            var px = new Rgba[90]; for (var y = 0; y < 9; y++) for (var x = 0; x < 10; x++) px[y * 10 + x] = map[y][x] == '#' ? Rgba.White : new Rgba(0, 0, 0, 0);
            return px;
        }));

        public override void Draw(Canvas canvas)
        {
            MenuRoom.Draw(canvas, Art, backdrop, "Pruebas", 565);
            MenuRoom.Label(canvas, Art, SectionTitles[0], 17, Anchor.MidLeft, LeftX + 2, Top - 20, MenuRoom.Gilt, true);
            MenuRoom.Label(canvas, Art, SectionTitles[1], 17, Anchor.MidLeft, RightX + 2, Top - 20, MenuRoom.Gilt, true);
            for (var pass = 0; pass < 2; pass++) for (var i = 0; i < rows.Count; i++) if (rows[i].Kind != Kind.Action) DrawKnob(canvas, i, pass);   // the boxes, then the words: two textures, not two per box
            for (var i = 0; i < rows.Count; i++) if (rows[i].Kind == Kind.Action) DrawAction(canvas, i);
            DrawDeckNote(canvas);
            var y = DeckRect.Bottom + 40; var k = 0;
            MenuRoom.Label(canvas, Art, "Lo que sale con esta suerte", 14, Anchor.MidLeft, LeftX + 2, y, MenuRoom.Gilt);
            foreach (var line in LuckPreviewLines()) { MenuRoom.Label(canvas, Art, line, 13, Anchor.MidLeft, LeftX + (k % 2 == 0 ? 2 : 14), y + 20 + k * 17 + k / 2 * 4, k % 2 == 0 ? Colors.Cream : MenuRoom.Dim); k++; }
            MenuRoom.Label(canvas, Art, "El oro, el HP y el mazo cuentan al empezar partida; los stats, en el próximo combate.", 13, Anchor.MidLeft, RightX + 2, Top + 12 * RowGap + 12, MenuRoom.Dim);
            var keys = new[] { ("←→", "ajustar"), ("Shift", "×10"), ("Supr", "valor normal"), ("R", "restablecer todo"), ("Esc", "guardar y volver") };
            MenuRoom.Keys(canvas, Art, 1256 - MenuRoom.KeysWidth(Art, keys), 700, keys);
        }

        private void DrawAction(Canvas canvas, int i)
        {
            var row = rows[i]; var r = rowRects[i]; var sel = i == selected; var n = ChangedCount;
            var state = sel ? pressed && r.Contains(mouse) ? ButtonState.Press : ButtonState.Hover : ButtonState.Idle;
            if (sel) PixelUi.Frame2(canvas, r.Move(0, state == ButtonState.Press ? 2 : -1), new Rgba(220, 200, 160));
            switch (row.Attr)
            {
                case "back": PixelUi.Button(canvas, Art, r, "Volver", "bronze", state, null, "Esc", time, 0f, 16); break;
                case "reset":
                    var canUndo = n == 0 && undo != null; var label = n > 0 ? "Restablecer todo (" + n + ")" : canUndo ? "Deshacer" : "Todo en su valor normal";
                    PixelUi.Button(canvas, Art, r, label, n > 0 ? "gold" : "bronze", n == 0 && !canUndo ? ButtonState.Off : state, null, n > 0 || canUndo ? "R" : null, time, 0f, 16);
                    break;
                case "deck": PixelUi.Button(canvas, Art, r, "Mazo inicial", "gold", state, "deck", null, time, 0f, 18); break;
                default: PixelUi.Button(canvas, Art, r, "Colección", "bronze", state, "cards", null, time, 0f, 18); break;
            }
        }

        /// <summary>Under the button: which heroes start with a deck of the player's.</summary>
        private void DrawDeckNote(Canvas canvas)
        {
            var own = Characters.All.Where(Tuning.Current.HasOwnStart).Select(h => RunContent.ClassLabel(RunContent.ClassOf(h)) + " " + StartDeckScene.StartText(h)).ToList();
            MenuRoom.Label(canvas, Art, own.Count == 0 ? "Los tres héroes empiezan como siempre" : TextFit.Fit(Fonts.Get(13), "Propio: " + string.Join(" · ", own), 598), 13, Anchor.MidLeft, LeftX + 2, DeckRect.Bottom + 14, own.Count == 0 ? MenuRoom.Dim : On);
        }

        private void DrawKnob(Canvas canvas, int i, int pass)
        {
            var row = rows[i]; var rect = rowRects[i]; var sel = i == selected; var changed = IsChanged(row); var (minus, plus, back) = buttons[i].Value;
            if (pass == 0)
            {
                PixelUi.PixelBox(canvas, rect, sel ? new Rgba(54, 42, 28, 240) : new Rgba(24, 20, 32, 232), sel ? new Rgba(220, 180, 96) : changed ? new Rgba(150, 116, 56) : new Rgba(66, 58, 78));
                if (changed) { canvas.Fill(new RectF(rect.X + 2, rect.Y + 2, 3, rect.H - 4), Changed); Small(canvas, back); }
                Small(canvas, minus); Small(canvas, plus); return;
            }
            MenuRoom.Label(canvas, Art, row.Label, 15, Anchor.MidLeft, rect.X + 14, rect.CenterY - 1, sel || changed ? Colors.Cream : new Rgba(216, 206, 186));
            MenuRoom.Label(canvas, Art, "-", 17, Anchor.Center, minus.CenterX, minus.CenterY - 1, Colors.Cream); MenuRoom.Label(canvas, Art, "+", 17, Anchor.Center, plus.CenterX, plus.CenterY - 1, Colors.Cream);
            if (changed) { var s = BackArrow(); canvas.BlitRect(s, RectF.CenteredInt(back.CenterX, back.CenterY, s.W, s.H).Inflate(s.W / 2, s.H / 2), Changed); }
            var value = ValueText(row); var room = plus.X - minus.Right - 8; var size = 16; while (size > 12 && PixelUi.InkTextWidth(Art, value, size) > room) size--;
            var color = changed ? Changed : row.Kind == Kind.Toggle ? (GetBool(Tuning.Current, row.Attr) ? On : Off) : Colors.Cream;
            MenuRoom.Label(canvas, Art, TextFit.Fit(Fonts.Get(size), value, (int)room), size, Anchor.Center, (minus.Right + plus.X) / 2, rect.CenterY - 1, color);
        }
        private void Small(Canvas canvas, RectF r)
        {
            var hot = r.Contains(mouse); PixelUi.PixelBox(canvas, r, hot ? new Rgba(120, 44, 48) : new Rgba(12, 10, 18), hot ? MenuRoom.Gilt : new Rgba(92, 80, 104));
        }

        public override bool ShowGoldHud => false;
    }
}
