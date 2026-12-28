using System;
using System.Collections.Generic;
using System.Linq;
using System.Text;
using System.Text.RegularExpressions;
using LastWish.Domain;

namespace LastWish.Presentation
{
    /// <summary>How the cards of a <see cref="CatalogView"/> are shown (and taken): as they are found, upgraded, golden or diamond.</summary>
    public enum Finish { Normal, Plus, Golden, Diamond }

    /// <summary>One card or relic of the game, with the words it is found by.</summary>
    public sealed class CatalogEntry
    {
        public CardDefinition Card; public RelicDefinition Relic; public string Id, Name, ClassId, Type; public int Rarity, Cost;
        /// <summary>Not a card of the runs: another card, a relic or an enemy makes it (how, in <see cref="How"/>).</summary>
        public bool Made; public string How = "";
        /// <summary>What it does, without accents (<see cref="Rules"/>), and that with its name, class, rarity and type (<see cref="Words"/>).</summary>
        public string Rules, Words;
        /// <summary>One bit per <see cref="Catalog.Mechanics"/> it works with.</summary>
        public uint Mechanics;
        private readonly CardDefinition[] finished = new CardDefinition[4];

        public CardDefinition CardAs(Finish finish) => finished[(int)finish] ?? (finished[(int)finish] = finish == Finish.Normal ? Card : finish == Finish.Plus ? Card.Upgrade()
            : Card.WithChroma(finish == Finish.Golden ? ChromaKind.Golden : ChromaKind.Diamond));
    }

    /// <summary>Everything there is in the game, once each, in the order it is shown: by hero, by rarity, by name.</summary>
    public static class Catalog
    {
        private static GameData loadedFor;
        private static List<CatalogEntry> cards, relics;
        public static readonly string[] ClassOrder = { "warrior", "mage", "rogue", "neutral" };

        public static IReadOnlyList<CatalogEntry> Cards(GameContext game) { Load(game); return cards; }
        public static IReadOnlyList<CatalogEntry> Relics(GameContext game) { Load(game); return relics; }

        /// <summary>Lower case and without accents: «Vacío» is found by typing "vacio".</summary>
        public static string Plain(string text)
        {
            var sb = new StringBuilder((text ?? "").Length);
            foreach (var c in (text ?? "").ToLowerInvariant())
            {
                switch (c)
                {
                    case 'á': sb.Append('a'); break; case 'é': sb.Append('e'); break; case 'í': sb.Append('i'); break; case 'ó': sb.Append('o'); break;
                    case 'ú': case 'ü': sb.Append('u'); break; case 'ñ': sb.Append('n'); break; default: sb.Append(c); break;
                }
            }
            return sb.ToString();
        }

        private static void Load(GameContext game) => Prepare(game, int.MaxValue);

        private static IEnumerator<CatalogEntry> work;
        /// <summary>Reads the next <paramref name="entries"/> cards and relics, if there are any left. The main menu does a few per frame, so that the collection opens at once.</summary>
        public static void Prepare(GameContext game, int entries)
        {
            if (game.Data == null) return;
            if (!ReferenceEquals(loadedFor, game.Data)) { loadedFor = game.Data; cards = relics = null; work = Build(game).GetEnumerator(); }
            while (work != null && entries-- > 0) if (!work.MoveNext()) work = null;
        }
        /// <summary>Everything has been read.</summary>
        public static bool Ready => cards != null && work == null;

        private static IEnumerable<CatalogEntry> Build(GameContext game)
        {
            var known = new HashSet<string>(); var allCards = new List<CatalogEntry>(); var allRelics = new List<CatalogEntry>();
            foreach (var card in RunContent.Cards.Concat(RunContent.StarterCards)) if (known.Add(card.Id)) { allCards.Add(EntryOf(game, card)); yield return allCards[allCards.Count - 1]; }
            foreach (var relic in RunContent.Relics) if (!UniqueContent.IsMaskVariant(relic.Id)) { var own = EntryOf(game, relic); if (EventContent.IsRelic(relic.Tag)) own.How = "Solo se consigue en un suceso"; allRelics.Add(own); yield return allRelics[allRelics.Count - 1]; }
            foreach (var (made, by) in RunContent.Cards.SelectMany(c => CardMakes.Of(c).Select(m => (m, "La crea la carta " + c.Name))).Concat(RunContent.Relics.SelectMany(r => CardMakes.OfRelic(r.Tag).Select(m => (m, "La crea la reliquia " + r.Name)))))
            {
                if (!known.Add(made.Card.Id)) continue;
                var e = EntryOf(game, made.Card); e.Made = true; e.How = by; allCards.Add(e); yield return e;
            }
            relics = Sorted(allRelics); cards = Sorted(allCards);
        }

        private static List<CatalogEntry> Sorted(List<CatalogEntry> list) => list.OrderBy(e => e.Made).ThenBy(e => Math.Max(0, Array.IndexOf(ClassOrder, e.ClassId))).ThenBy(e => e.Rarity).ThenBy(e => Plain(e.Name), StringComparer.Ordinal).ToList();

        private static CatalogEntry EntryOf(GameContext game, CardDefinition card)
        {
            var e = new CatalogEntry { Card = card, Id = card.Id, Name = card.Name, ClassId = card.ClassId ?? "neutral", Rarity = Math.Max(1, Math.Min(5, card.Rarity)), Cost = card.Cost, Type = CardWidget.TypeOf(game, card) };
            Describe(e, Tooltip.Card(game, card, 0)); return e;
        }
        private static CatalogEntry EntryOf(GameContext game, RelicDefinition relic)
        {
            var e = new CatalogEntry { Relic = relic, Id = relic.Id, Name = relic.Name, ClassId = relic.ClassId ?? "neutral", Rarity = Math.Max(1, Math.Min(5, relic.Rarity)), Type = "RELIC" };
            Describe(e, Tooltip.Relic(game, relic, ChromaKind.None)); return e;
        }
        private static void Describe(CatalogEntry e, TooltipContent tip)
        {
            // the glossary explains a word with others («Fuego… con Agua»): only its titles say what the card itself does
            e.Rules = Plain((e.Relic != null ? e.Relic.Description : string.Join("\n", tip.Lines.Select(Tooltip.StripIcon))) + "\n" + string.Join("\n", tip.Panels.Select(p => p.Title)) + "\n" + string.Join("\n", tip.Cards.Select(m => m.Card.Name)));
            e.Words = Plain(e.Name + "\n" + RunContent.ClassLabel(e.ClassId) + "\n" + RunContent.RarityLabel(e.Rarity) + "\n" + string.Join("\n", tip.Chips.Select(c => c.Text)) + "\n") + e.Rules;
            for (var k = 0; k < Mechanics.Length; k++) if (Mechanics[k].words.IsMatch(e.Rules)) e.Mechanics |= 1u << k;
        }

        /// <summary>What decks are built around: the icons of the filter bar, each with the words of its rule.</summary>
        public static readonly (string icon, string label, Regex words)[] Mechanics = new[] {
            ("poison", "Veneno", @"\bveneno"), ("fire", "Fuego", @"\bfuego"), ("water", "Agua", @"\bagua\b"), ("earth", "Tierra", @"\btierra"), ("air", "Aire", @"\baire\b"),
            ("reaction", "Reacciones", @"\breaccion"), ("combo", "Combo", @"\bcombo"), ("fury", "Furia", @"\bfuria"), ("endure", "Aguante", @"\baguante"), ("void", "Vacío", @"\bvacio"),
            ("singular", "Singular", @"\bsingular"), ("spoil", "Despojo", @"\bdespojo"), ("strength", "Fuerza", @"\bfuerza"), ("blades", "Dagas", @"\bdagas?\b"), ("weapon", "Armas", @"\barmas?\b"),
            ("soldier", "Soldados", @"\bsoldados?\b"), ("charge", "Carga", @"\bcargas?\b"), ("wound", "Heridas", @"\bheridas?\b"), ("exhaust", "Agotar", @"\bagota"),
            ("draw", "Robar cartas", @"\brobar?s?\b"), ("mana", "Maná", @"\bmana\b"), ("heal", "Recuperar vida", @"\b(cura|recupera)"), ("coin", "Oro", @"\boro\b"),
        }.Select(m => (m.Item1, m.Item2, new Regex(m.Item3, RegexOptions.CultureInvariant))).ToArray();
    }

    /// <summary>
    /// A wall of every card (or relic) of the game with its filters: hero, type, rarity, what it works with, and whatever the player types.
    /// The collection and the starting deck (user, 2026-12-25) are two screens round this one.
    /// </summary>
    public sealed class CatalogView
    {
        private sealed class Chip
        {
            public RectF Rect; public string Label, Icon, Tip; public int Gem; public Rgba Ink; public Func<bool> On; public Action Press;
        }

        public const int BarH = 30, RowGap = 6;
        private const int CardPitchY = CardWidget.CardH + 22, RelicH = 104, RelicGap = 10, Pad = 12;
        private const int ReadyPerFrame = 3, StartsPerFrame = 2, OnTheirWay = 6, KeepLoaded = 90;   // cards painted per frame, pictures asked for per frame and at a time, and cards with their pictures in memory
        private static readonly Rgba Gilt = new Rgba(252, 214, 112), Dim = new Rgba(190, 180, 160), Iron = new Rgba(24, 20, 32, 236), IronOn = new Rgba(74, 54, 26, 244), Edge = new Rgba(84, 74, 96);
        private static readonly (string id, string label)[] Classes = { (null, "Todas"), ("warrior", "Guerrera"), ("mage", "Mago"), ("rogue", "Pícara"), ("neutral", "Neutral") };
        private static readonly (string type, string label, string icon)[] Types = { ("ATTACK", "Ataque", "damage"), ("SKILL", "Habilidad", "block"), ("POWER", "Poder", "ritual"), ("WEAPON", "Arma", "attack_3") };
        private static readonly (Finish finish, string label, string tip)[] Finishes = { (Finish.Normal, "Normal", "Como sale en las recompensas"), (Finish.Plus, "+", "Mejorada"), (Finish.Golden, "×2", "Dorada: su efecto ocurre 2 veces"), (Finish.Diamond, "×3", "De diamante: su efecto ocurre 3 veces") };

        private readonly GameContext game; private readonly bool relics, compact, withMade; private readonly int columns;
        private readonly List<Chip> chips = new List<Chip>();
        private readonly HashSet<(string, Finish)> ready = new HashSet<(string, Finish)>();
        private RectF searchBox, clearBox;
        /// <summary>The box of the search was clicked: on a phone its keyboard opens.</summary>
        public bool Writing { get; private set; }
        public void Typed(string text, bool done) { var clean = text.Replace("\n", "").TrimStart(); if (clean.Length > 28) clean = clean.Substring(0, 28); if (clean != Query) { Search(clean); blink = 0; } if (done) Writing = false; }
        private (float x, float y) mouse = (-1, -1);
        private float scroll, scrollShown, time, blink; private float? grab; private int budget, starts, asks;

        public RectF Area { get; }
        public RectF Grid { get; }
        public string ClassId { get; private set; }
        public Finish Finish { get; private set; }
        public string Query { get; private set; } = "";
        public readonly HashSet<string> TypesOn = new HashSet<string>();
        public readonly HashSet<int> RaritiesOn = new HashSet<int>(), MechanicsOn = new HashSet<int>();
        public bool OnlyMade { get; private set; }
        public List<CatalogEntry> Shown { get; private set; } = new List<CatalogEntry>();
        public IReadOnlyList<CatalogEntry> All { get; }
        public int Hovered { get; private set; } = -1;
        /// <summary>A number on the corner of a tile (how many are in the deck); 0 shows nothing.</summary>
        public Func<CatalogEntry, int> Count { get; set; }
        /// <summary>What the hero of the screen adds to a card.</summary>
        public CardBonus Bonus { get; set; } = CardBonus.None;

        private Art Art => game.Art;

        public CatalogView(GameContext game, RectF area, int columns, bool relics = false, bool compact = false, bool withMade = false)
        {
            this.game = game; this.relics = relics; this.compact = compact; this.columns = columns; this.withMade = withMade; Area = area;
            All = (relics ? Catalog.Relics(game) : Catalog.Cards(game)).Where(e => withMade || !e.Made).ToList();
            Grid = new RectF(area.X, area.Y + 2 * (BarH + RowGap) + 4, area.W, area.H - 2 * (BarH + RowGap) - 4);
            BuildBar(); Refresh();
        }

        // ------------------------------------------------------------------ the filter bar
        private void Add(ref float x, float y, string label, Rgba ink, Func<bool> on, Action press, string icon = null, string tip = null, int gem = 0, int least = 0, int gap = 4)
        {
            var sprite = icon != null ? Art.Icon(icon) : default; var iconW = sprite.Valid ? sprite.W + (label != null ? 5 : 0) : 0;
            var w = Math.Max(least, (label != null ? PixelUi.InkTextWidth(Art, label, 14) : 0) + iconW + (gem > 0 ? 10 : 0) + (label != null ? 16 : 10));
            chips.Add(new Chip { Rect = new RectF(x, y, w, BarH), Label = label, Icon = icon, Ink = ink, On = on, Press = press, Tip = tip, Gem = gem });
            x += w + gap;
        }

        private void BuildBar()
        {
            float x = Area.X, y = Area.Y;
            foreach (var (id, label) in Classes) Add(ref x, y, label, Colors.Cream, () => ClassId == id && !OnlyMade, () => { ClassId = id; OnlyMade = false; });
            if (withMade && !relics) Add(ref x, y, "Creadas", Colors.Cream, () => OnlyMade, () => { OnlyMade = !OnlyMade; ClassId = null; }, tip: "Las que no se encuentran: las crean otras cartas o reliquias");
            x += 12;
            if (!relics)
            {
                foreach (var (type, label, icon) in Types)
                    Add(ref x, y, compact ? null : label, Colors.Cream, () => TypesOn.Contains(type), () => Toggle(TypesOn, type), icon, compact ? label : null, 0, 30);
                x += 12;
            }
            for (var r = 1; r <= 5; r++) { var rarity = r; Add(ref x, y, null, CardWidget.RarityColor(r), () => RaritiesOn.Contains(rarity), () => Toggle(RaritiesOn, rarity), null, RunContent.RarityLabel(r), r, 30); }
            // second row: what is typed, what it works with and how it is shown
            y += BarH + RowGap; x = Area.X;
            var finishes = Finishes.Where(f => !relics || f.finish != Finish.Plus).ToArray();
            var finishW = finishes.Sum(f => FinishWidth(f.label) + 4) - 4;
            searchBox = new RectF(x, y, compact ? 168 : 300, BarH); clearBox = new RectF(searchBox.Right - 28, y + 3, 24, 24); x = searchBox.Right + 10;
            var pitch = (int)Math.Min(30, (Area.Right - finishW - 10 - x) / Catalog.Mechanics.Length);
            for (var k = 0; k < Catalog.Mechanics.Length; k++)
            {
                var index = k; var (icon, label, _) = Catalog.Mechanics[k]; var n = All.Count(e => (e.Mechanics >> index & 1) != 0); if (n == 0) continue;
                chips.Add(new Chip { Rect = new RectF(x, y, pitch - 2, BarH), Icon = icon, Ink = Colors.Cream, On = () => MechanicsOn.Contains(index), Press = () => Toggle(MechanicsOn, index), Tip = label + " · " + n + (relics ? " reliquias" : " cartas") });
                x += pitch;
            }
            x = Area.Right - finishW;
            foreach (var (finish, label, tip) in finishes) Add(ref x, y, label, finish == Finish.Golden ? Gilt : finish == Finish.Diamond ? new Rgba(150, 226, 255) : finish == Finish.Plus ? new Rgba(150, 230, 130) : Colors.Cream, () => Finish == finish, () => Finish = finish, tip: tip, least: FinishWidth(label));
        }
        private int FinishWidth(string label) => Math.Max(34, PixelUi.InkTextWidth(Art, label, 14) + 16);

        private static void Toggle<T>(HashSet<T> set, T value) { if (!set.Remove(value)) set.Add(value); }

        public bool Filtered => ClassId != null || OnlyMade || TypesOn.Count > 0 || RaritiesOn.Count > 0 || MechanicsOn.Count > 0 || Query.Length > 0;
        public void ClearFilters() { ClassId = null; OnlyMade = false; TypesOn.Clear(); RaritiesOn.Clear(); MechanicsOn.Clear(); Query = ""; Refresh(); }
        public void ShowClass(string classId) { ClassId = classId; OnlyMade = false; Refresh(); }
        public void Search(string text) { Query = text ?? ""; Refresh(); }
        public void Show(Finish finish) { Finish = finish; Refresh(); }
        public void Refresh()
        {
            var words = Catalog.Plain(Query).Split(new[] { ' ' }, StringSplitOptions.RemoveEmptyEntries);
            var wanted = 0u; foreach (var m in MechanicsOn) wanted |= 1u << m;
            Shown = All.Where(e => (!OnlyMade || e.Made) && (ClassId == null || e.ClassId == ClassId && !e.Made) && (TypesOn.Count == 0 || TypesOn.Contains(e.Type)) && (RaritiesOn.Count == 0 || RaritiesOn.Contains(e.Rarity))
                && (e.Mechanics & wanted) == wanted && words.All(e.Words.Contains)).ToList();
            scroll = scrollShown = 0; Hovered = -1; UpdateHover();
        }

        // ------------------------------------------------------------------ the wall
        private int PitchY => relics ? RelicH + RelicGap : CardPitchY;
        private float PitchX => (Grid.W - 22) / columns;
        private int Rows => (Shown.Count + columns - 1) / columns;
        private float MaxScroll => Math.Max(0, Rows * PitchY + Pad * 2 - (relics ? RelicGap : 0) - Grid.H);
        private RectF Track => new RectF(Grid.Right - 12, Grid.Y, 12, Grid.H);
        private RectF Thumb { get { var h = Math.Max(36f, Track.H * Grid.H / Math.Max(1, Rows * PitchY + Pad * 2)); return new RectF(Track.X, Track.Y + (Track.H - h) * (MaxScroll <= 0 ? 0 : scrollShown / MaxScroll), Track.W, Math.Min(h, Track.H)); } }

        /// <summary>Where entry <paramref name="i"/> of <see cref="Shown"/> is drawn now (it may be out of sight).</summary>
        public RectF TileRect(int i)
        {
            var x = Grid.X + i % columns * PitchX; var y = Grid.Y + Pad + i / columns * PitchY - scrollShown;
            return relics ? new RectF((float)Math.Floor(x), (float)Math.Floor(y), (int)PitchX - RelicGap, RelicH) : new RectF((float)Math.Floor(x + (PitchX - CardWidget.CardW) / 2), (float)Math.Floor(y), CardWidget.CardW, CardWidget.CardH);
        }
        public void ScrollBy(float dy) => scroll = Math.Max(0, Math.Min(MaxScroll, scroll + dy));
        private void ScrollTo(float y) { scroll = Math.Max(0, Math.Min(MaxScroll, y)); }

        private void UpdateHover()
        {
            var was = Hovered; Hovered = -1;
            if (!grab.HasValue && Grid.Contains(mouse) && !Track.Contains(mouse))
                for (var i = 0; i < Shown.Count; i++) { var r = TileRect(i); if (r.Bottom < Grid.Y) continue; if (r.Y > Grid.Bottom) break; if (r.Contains(mouse)) { Hovered = i; break; } }
            if (Hovered >= 0 && Hovered != was) game.Sound.PlayNav();
        }
        public void ForgetMouse() { mouse = (-1, -1); Hovered = -1; grab = null; }

        /// <summary>The filters, the search and the scroll take what is theirs; true when the event is spent. A click on a card is left to the screen (<see cref="Hovered"/>).</summary>
        public bool HandleEvent(in InputEvent e)
        {
            switch (e.Type)
            {
                case EventType.MouseMove:
                    mouse = e.Pos;
                    if (grab.HasValue) { var t = Thumb; ScrollTo((e.Y - grab.Value - Track.Y) / Math.Max(1f, Track.H - t.H) * MaxScroll); scrollShown = scroll; }
                    UpdateHover(); return false;
                case EventType.Wheel: if (!Area.Contains(mouse)) return false; ScrollBy(-e.Travel(PitchY * 0.5f)); return true;
                case EventType.MouseUp: if (e.Button == 1 && grab.HasValue) { grab = null; return true; } return false;
                case EventType.MouseDown:
                    mouse = e.Pos; UpdateHover();
                    if (e.Button != 1) return false;
                    if (Query.Length > 0 && clearBox.Contains(e.Pos)) { Search(""); game.Sound.PlayCancel(); return true; }
                    foreach (var chip in chips) if (chip.Rect.Contains(e.Pos)) { chip.Press(); Refresh(); game.Sound.PlayConfirm(); return true; }
                    if (Shown.Count == 0 && ClearButton.Contains(e.Pos)) { ClearFilters(); game.Sound.PlayConfirm(); return true; }
                    if (MaxScroll > 0 && Track.Contains(e.Pos)) { var t = Thumb; if (!t.Contains(e.Pos)) { ScrollTo((e.Y - t.H / 2 - Track.Y) / Math.Max(1f, Track.H - t.H) * MaxScroll); scrollShown = scroll; t = Thumb; } grab = e.Y - t.Y; return true; }
                    Writing = searchBox.Contains(e.Pos); return Writing;
                case EventType.Text:
                    // no need to click the box first: typing searches
                    if (char.IsControl(e.Char) || Query.Length >= 28 || e.Char == ' ' && (Query.Length == 0 || Query.EndsWith(" ", StringComparison.Ordinal))) return false;
                    Search(Query + e.Char); blink = 0; return true;
                case EventType.KeyDown:
                    switch (e.Key)
                    {
                        case Key.Backspace: if (Query.Length == 0) return false; Search(Query.Substring(0, Query.Length - 1)); blink = 0; return true;
                        case Key.Escape: if (Query.Length == 0) return false; Search(""); game.Sound.PlayCancel(); return true;
                        case Key.Up: ScrollBy(-PitchY); return true;
                        case Key.Down: ScrollBy(PitchY); return true;
                        case Key.PageUp: ScrollBy(-Grid.H + PitchY / 2); return true;
                        case Key.PageDown: ScrollBy(Grid.H - PitchY / 2); return true;
                        case Key.Home: ScrollTo(0); return true;
                        case Key.End: ScrollTo(MaxScroll); return true;
                    }
                    return false;
            }
            return false;
        }

        public void Update(float dt)
        {
            time += dt; blink += dt; budget = ReadyPerFrame; starts = StartsPerFrame; asks = OnTheirWay;
            if (!relics) CardArtAnimations.Trim(Art, KeepLoaded, game.Time);
            scrollShown += (scroll - scrollShown) * Math.Min(1f, dt * 14f); if (Math.Abs(scroll - scrollShown) < 0.5f) scrollShown = scroll;
            UpdateHover();
        }

        // ------------------------------------------------------------------ drawing
        private RectF ClearButton => RectF.CenteredInt(Grid.CenterX, Grid.Y + 190, 210, 42);

        public void Draw(Canvas canvas)
        {
            DrawSearch(canvas); if (Device.Touch) { Touchables.Button(canvas, searchBox); foreach (var chip in chips) Touchables.Button(canvas, chip.Rect); }
            for (var pass = 0; pass < 3; pass++) foreach (var chip in chips) DrawChip(canvas, chip, pass);   // boxes, icons and words, each with its texture
            canvas.PushClip(Grid);
            for (var i = 0; i < Shown.Count; i++)
            {
                var r = TileRect(i); if (r.Bottom < Grid.Y - 30) continue; if (r.Y > Grid.Bottom + 30) break;
                if (relics) DrawRelic(canvas, Shown[i], r, i == Hovered); else DrawCard(canvas, Shown[i], r, i == Hovered);
            }
            canvas.PopClip();
            if (Shown.Count == 0)
            {
                PixelUi.InkText(canvas, Art, relics ? "Ninguna reliquia es así" : "Ninguna carta es así", 20, Anchor.Center, Grid.CenterX, Grid.Y + 140, Colors.Cream);
                PixelUi.Button(canvas, Art, ClearButton, "Quitar filtros", "bronze", PixelUi.StateOf(ClearButton, mouse, false), null, null, time, 0f, 16);
            }
            if (MaxScroll > 0)
            {
                canvas.Fill(Track.Inflate(-4, 0), new Rgba(10, 8, 14, 200));
                Touchables.Grip(canvas, Thumb); var over = grab.HasValue || Track.Contains(mouse); PixelUi.PixelBox(canvas, Thumb, over ? new Rgba(196, 150, 72) : new Rgba(140, 106, 56), new Rgba(40, 26, 14), over ? Gilt : new Rgba(196, 158, 92));
            }
        }

        private void DrawSearch(Canvas canvas)
        {
            PixelUi.PixelBox(canvas, searchBox, new Rgba(12, 10, 18, 240), Query.Length > 0 ? Gilt : Edge);
            var font = Art.Fonts.Get(14); var room = (int)searchBox.W - 22 - (Query.Length > 0 ? 24 : 0); var text = Query;
            while (text.Length > 0 && font.Width(text) > room) text = text.Substring(1);   // the end of what is typed is what matters
            var r = text.Length > 0 ? Txt.DrawAt(canvas, font, text, Anchor.MidLeft, searchBox.X + 10, searchBox.CenterY - 1, Colors.Cream)
                : Txt.DrawAt(canvas, font, Device.Touch ? "Toca para buscar" : compact ? "Escribe para buscar" : "Escribe para buscar: veneno, daga…", Anchor.MidLeft, searchBox.X + 10, searchBox.CenterY - 1, new Rgba(140, 130, 124));
            if (Query.Length > 0)
            {
                if (blink % 1f < 0.55f) canvas.Fill(new RectF(r.Right + 2, searchBox.Y + 7, 2, BarH - 14), Gilt);
                Txt.DrawAt(canvas, Art.Fonts.Get(16), "×", Anchor.Center, clearBox.CenterX, clearBox.CenterY - 1, clearBox.Contains(mouse) ? Gilt : Dim);
            }
        }

        private void DrawChip(Canvas canvas, Chip chip, int pass)
        {
            var on = chip.On(); var over = chip.Rect.Contains(mouse) && !grab.HasValue; var r = chip.Rect.Move(0, over && !on ? -1 : 0);
            if (pass == 0)
            {
                PixelUi.PixelBox(canvas, r, on ? IronOn : Iron, on ? Gilt : over ? new Rgba(170, 144, 96) : Edge, on ? new Rgba(120, 90, 40) : (Rgba?)null);
                if (chip.Gem > 0) Gem(canvas, r.CenterX, r.CenterY, chip.Ink);
                return;
            }
            if (chip.Gem > 0 || pass == 1 && chip.Icon == null || pass == 2 && chip.Label == null) return;
            var icon = chip.Icon != null ? Art.Icon(chip.Icon) : default; var textW = chip.Label != null ? PixelUi.InkTextWidth(Art, chip.Label, 14) : 0;
            var x = (float)Math.Floor(r.CenterX) - ((icon.Valid ? icon.W + (chip.Label != null ? 5 : 0) : 0) + textW) / 2;
            if (pass == 1) { if (icon.Valid) canvas.BlitRect(icon, new RectF(x, (float)Math.Floor(r.CenterY) - icon.H / 2, icon.W, icon.H), on || over || chip.Label != null ? Rgba.White : new Rgba(214, 208, 214)); return; }
            MenuRoom.Label(canvas, Art, chip.Label, 14, Anchor.MidLeft, x + (icon.Valid ? icon.W + 5 : 0), r.CenterY - 1, on ? Gilt : chip.Ink);
        }

        /// <summary>The rarity gem of the card frames, two pixels to a step.</summary>
        private static void Gem(Canvas canvas, float cx, float cy, Rgba color)
        {
            cx = (float)Math.Floor(cx); cy = (float)Math.Floor(cy);
            for (var k = -4; k <= 3; k++) { var half = (k < 0 ? 5 + k : 4 - k) * 2; canvas.Fill(new RectF(cx - half - 2, cy + k * 2, half * 2 + 4, 2), Colors.Ink); }
            for (var k = -3; k <= 2; k++) { var half = (k < 0 ? 4 + k : 3 - k) * 2; canvas.Fill(new RectF(cx - half, cy + k * 2, half * 2, 2), k < 0 ? Glows.Scaled(color, 1.25) : color); }
            canvas.Fill(new RectF(cx - 2, cy - 4, 2, 2), Rgba.White);
        }

        private void DrawCard(Canvas canvas, CatalogEntry e, RectF r, bool over)
        {
            // its pictures come in the background and its face is painted when they are here: until then it lies face down, and nothing waits for it
            var key = (e.Id, Finish); var card = e.CardAs(Finish);
            if (!Arrived(e.Id) || !ready.Contains(key) && budget-- <= 0) { CardWidget.DrawBack(canvas, Art, r, new Rgba(120, 112, 130)); return; }
            ready.Add(key);
            if (over) Glows.Draw(canvas, Art, r.CenterX, r.CenterY, 150, Glows.Scaled(CardWidget.RarityColor(e.Rarity), 0.5));
            CardWidget.Draw(canvas, game, card, r.X, r.Y, Bonus.For(card), calm: !over);
            if (over) PixelUi.Frame2(canvas, r.Inflate(-4, -4), Gilt);
            var n = Count?.Invoke(e) ?? 0; if (n > 0) DrawCount(canvas, r.Right - 6, r.Y + 6, n);
        }

        /// <summary>Its pictures are here; if not, they are asked for, a few at a time.</summary>
        private bool Arrived(string id) => CardArtAnimations.IsLoaded(Art, id) || asks-- > 0 && (CardArtAnimations.IsWaiting(Art, id) || starts-- > 0) && CardArtAnimations.Request(Art, id, game.Time);

        private void DrawCount(Canvas canvas, float cx, float cy, int n)
        {
            var text = "×" + n; var w = Math.Max(32, PixelUi.InkTextWidth(Art, text, 16, true) + 10); var box = RectF.CenteredInt(cx - w / 2 + 8, cy, w, 26);
            PixelUi.PixelBox(canvas, box, new Rgba(150, 40, 44), Gilt, new Rgba(206, 78, 70)); MenuRoom.Label(canvas, Art, text, 16, Anchor.Center, box.CenterX, box.CenterY - 1, Colors.Cream, true);
        }

        /// <summary>The chroma relics and cards are being shown with.</summary>
        public ChromaKind Chroma => Finish == Finish.Golden ? ChromaKind.Golden : Finish == Finish.Diamond ? ChromaKind.Diamond : ChromaKind.None;

        private void DrawRelic(Canvas canvas, CatalogEntry e, RectF r, bool over)
        {
            var ink = CardWidget.RarityColor(e.Rarity);
            var taken = (Count?.Invoke(e) ?? 0) > 0;
            PixelUi.PixelBox(canvas, r, taken ? new Rgba(70, 40, 30, 244) : over ? new Rgba(40, 32, 46, 244) : Iron, over || taken ? Gilt : new Rgba(ink.R / 2 + 20, ink.G / 2 + 16, ink.B / 2 + 24));
            var niche = new RectF(r.X + 10, r.Y + 14, 76, 76); PixelUi.PixelBox(canvas, niche, new Rgba(10, 8, 16), new Rgba(60, 50, 72));
            canvas.PushClip(niche.Inflate(-4, -4)); Glows.Draw(canvas, Art, niche.CenterX, niche.CenterY, 46, Glows.Scaled(ink, 0.55)); canvas.PopClip();
            RelicViewer.DrawRelicIcon(canvas, Art, e.Name, 64, niche.CenterX, niche.CenterY, 1f, Chroma);
            var x = niche.Right + 12; var w = (int)(r.Right - 10 - x); var bold = Art.Fonts.Bold(16);
            var name = ChromaFx.Title(e.Name, Chroma); if (PixelUi.InkTextWidth(Art, name, 16, true) > w) name = e.Name;
            MenuRoom.Label(canvas, Art, TextFit.Fit(bold, name, w - 2), 16, Anchor.MidLeft, x, r.Y + 20, Tooltip.RarityInk(e.Rarity), true);
            var font = Art.Fonts.Get(13); var lines = RichText.Lines(game.Data.Glossary, e.Relic.Description, font, w, Colors.Cream); var most = (int)((r.Bottom - 8 - (r.Y + 34)) / font.LineSize);
            for (var k = 0; k < Math.Min(most, lines.Length); k++)
            {
                if (k == most - 1 && lines.Length > most) { Txt.DrawAt(canvas, font, "…", Anchor.TopLeft, x + Math.Min(w - 12, lines[k].Width + 3), r.Y + 34 + k * font.LineSize, Dim); }
                lines[k].Draw(canvas, x, r.Y + 34 + k * font.LineSize);
            }
            if (taken)
            {
                var w2 = PixelUi.InkTextWidth(Art, "Elegida", 13) + 14; var tag = new RectF(niche.CenterX - w2 / 2, r.Bottom - 20, w2, 20);
                PixelUi.PixelBox(canvas, tag, new Rgba(150, 40, 44), Gilt, new Rgba(206, 78, 70)); MenuRoom.Label(canvas, Art, "Elegida", 13, Anchor.Center, tag.CenterX, tag.CenterY - 1, Colors.Cream);
            }
        }

        /// <summary>What the mouse is on: the filter's name, or the whole explanation of a card or relic.</summary>
        public void DrawTip(Canvas canvas)
        {
            foreach (var chip in chips)
                if (chip.Tip != null && chip.Rect.Contains(mouse)) { Tooltip.Draw(canvas, game, new TooltipContent(chip.Tip), mouse); return; }
            if (Hovered >= 0 && Hovered < Shown.Count && Math.Abs(scroll - scrollShown) < 40) Tooltip.Draw(canvas, game, TipOf(Shown[Hovered]), mouse);
        }
        /// <summary>A relic that nobody owns yet: its explanation without the state.</summary>
        public static TooltipContent RelicTip(GameContext game, RelicDefinition relic, ChromaKind chroma)
        { var tip = Tooltip.Relic(game, relic, chroma); return tip.WithLines(tip.Lines.Where(l => l.Length > 0 && !l.StartsWith("Estado:", StringComparison.Ordinal)).ToList()); }
        public TooltipContent TipOf(CatalogEntry e)
        {
            if (e.Relic != null) return RelicTip(game, e.Relic, Chroma);
            var card = e.CardAs(Finish); var s = Bonus.For(card); var content = Tooltip.Card(game, card, s.BonusDamage, s.BonusBlock);
            if (!string.IsNullOrEmpty(e.How)) content.Lines.Add("  " + e.How + ".");
            return content;
        }
    }
}
