using System;
using System.Collections.Generic;
using System.Linq;
using LastWish.Domain;

namespace LastWish.Presentation
{
    /// <summary>
    /// «Mazo inicial» (user, 2026-12-25: «para armarte tu mazo inicial y ver cómo son las sinergias»): each hero's starting deck, put together from every card of
    /// the game, and the relics she starts with. A click on a card adds it as it is being shown (normal, upgraded, golden…), a click on a relic picks it or puts it
    /// back, the list on the right takes things out, and a run can start from here. It all lives in <see cref="Tuning.SetStartDeck"/> and
    /// <see cref="Tuning.SetStartRelics"/> and is kept with the Pruebas.
    /// </summary>
    public sealed class StartDeckScene : Scene
    {
        private sealed class Row { public string Code; public CardDefinition Card; public RelicOffer Relic; public int N; }
        private sealed class Flight { public CardDefinition Card; public RelicOffer Relic; public RectF From; public float T; }

        private const float FlightT = 0.26f; private const int CardRowH = 27, RelicRowH = 40;
        private static readonly RectF Area = new RectF(20, 66, 912, 618), BackRect = new RectF(20, 14, 132, 38), ListPanel = new RectF(944, 58, 316, 506), ListRect = new RectF(954, 116, 296, 438);
        private static readonly RectF NormalRect = new RectF(944, 572, 154, 38), EmptyRect = new RectF(1106, 572, 154, 38), PlayRect = new RectF(944, 618, 316, 52), NoRelicsRect = new RectF(944, 572, 316, 38);
        private static readonly RectF CardsTab = new RectF(590, 14, 166, 38), RelicsTab = new RectF(766, 14, 166, 38);
        private static readonly Rgba Good = new Rgba(150, 230, 130);
        private readonly DungeonBackdrop backdrop; private readonly CatalogView cards; private CatalogView relicWall;   // the relics, when they are looked at
        private readonly Dictionary<HeroKind, List<CardDefinition>> decks = new Dictionary<HeroKind, List<CardDefinition>>();
        private readonly Dictionary<HeroKind, List<RelicOffer>> chosen = new Dictionary<HeroKind, List<RelicOffer>>();
        private readonly List<Flight> flights = new List<Flight>(); private readonly Dictionary<string, float> pulses = new Dictionary<string, float>();
        private List<Row> rows = new List<Row>(); private Dictionary<string, int> counts = new Dictionary<string, int>();
        private (float x, float y) mouse = (-1, -1); private float time, listScroll, noteT; private string note = "";
        public HeroKind Hero { get; private set; }
        public IReadOnlyList<CardDefinition> Deck => decks[Hero];
        public IReadOnlyList<RelicOffer> Relics => chosen[Hero];
        public bool OnRelics { get; private set; }
        public CatalogView View => OnRelics ? RelicWall : cards;
        private CatalogView RelicWall
        {
            get
            {
                if (relicWall != null) return relicWall;
                relicWall = new CatalogView(Game, Area, 2, relics: true, compact: true) { Count = e => chosen[Hero].Any(r => r.Definition.Id == e.Id) ? 1 : 0 };
                relicWall.ShowClass(RunContent.ClassOf(Hero)); return relicWall;
            }
        }
        private int RowH => OnRelics ? RelicRowH : CardRowH;
        public bool Cleared { get; set; }
        /// <summary>She starts a run with this deck now.</summary>
        public bool Play { get; set; }
        public override bool ShowGoldHud => false;

        public StartDeckScene(GameContext game, HeroKind hero = HeroKind.Rogue) : base(game)
        {
            backdrop = new DungeonBackdrop(Art, 9);
            cards = new CatalogView(game, Area, 5, compact: true) { Count = e => counts.TryGetValue(e.Id, out var n) ? n : 0 };
            foreach (var kind in Characters.All) { decks[kind] = Tuning.Current.StartDeck(kind); chosen[kind] = Tuning.Current.StartRelics(kind).ToList(); }
            ShowHero(hero);
        }

        // ------------------------------------------------------------------ the deck
        /// <summary>"20 cartas y 3 reliquias": what a hero starts with.</summary>
        public static string StartText(HeroKind hero)
        {
            int n = Tuning.Current.StartDeck(hero).Count, m = Tuning.Current.StartRelics(hero).Count;
            return n + (n == 1 ? " carta" : " cartas") + (m == 0 ? "" : " y " + m + (m == 1 ? " reliquia" : " reliquias"));
        }
        public void ShowRelics(bool on)
        {
            if (OnRelics == on) return;
            OnRelics = on; listScroll = 0; flights.Clear(); pulses.Clear(); View.ForgetMouse(); Recount();
        }
        public bool IsNormal => !Tuning.Current.HasStartDeck(Hero);
        public void ShowHero(HeroKind hero)
        {
            Hero = hero; listScroll = 0; flights.Clear(); pulses.Clear(); cards.ShowClass(RunContent.ClassOf(hero)); relicWall?.ShowClass(RunContent.ClassOf(hero));
            var definition = HeroDefinition.OriginalFor(hero); cards.Bonus = new CardBonus(definition.AttackBonus + Tuning.Current.ExtraDamage, definition.Dexterity + Tuning.Current.ExtraDexterity);
            Recount();
        }

        private void Recount()
        {
            var deck = decks[Hero]; Tuning.Current.SetStartRelics(Hero, chosen[Hero]);
            if (OnRelics) rows = chosen[Hero].Select(r => new Row { Code = RunContent.CodeOf(r), Relic = r, N = 1 }).OrderBy(r => r.Relic.Definition.Rarity).ThenBy(r => Catalog.Plain(r.Relic.Definition.Name), StringComparer.Ordinal).ToList();
            else rows = deck.GroupBy(RunContent.CodeOf).Select(g => new Row { Code = g.Key, Card = g.First(), N = g.Count() }).OrderBy(r => r.Card.Kind).ThenBy(r => r.Card.Cost).ThenBy(r => Catalog.Plain(r.Card.Name), StringComparer.Ordinal).ThenBy(r => r.Code, StringComparer.Ordinal).ToList();
            counts = deck.GroupBy(c => c.Id).ToDictionary(g => g.Key, g => g.Count());
            Tuning.Current.SetStartDeck(Hero, deck); ScrollList(0);
        }

        public bool Add(CardDefinition card, int times = 1)
        {
            var deck = decks[Hero]; times = Math.Min(times, Tuning.MaxStartDeck - deck.Count);
            if (times <= 0) { Say("Caben " + Tuning.MaxStartDeck + " cartas como mucho"); Sound.PlayError(); return false; }
            for (var k = 0; k < times; k++) deck.Add(card.Copy());
            pulses[RunContent.CodeOf(card)] = 1f; Recount(); return true;
        }
        /// <summary>One copy of <paramref name="code"/> (or all of them) leaves the deck.</summary>
        public bool Remove(string code, bool all = false)
        {
            var deck = decks[Hero]; var at = deck.FindLastIndex(c => RunContent.CodeOf(c) == code); if (at < 0) return false;
            if (all) deck.RemoveAll(c => RunContent.CodeOf(c) == code); else deck.RemoveAt(at);
            pulses[code] = 1f; Recount(); return true;
        }
        /// <summary>She starts with this relic; the same one again leaves it, and with another chroma it takes its place.</summary>
        public bool Toggle(RelicOffer relic)
        {
            var list = chosen[Hero]; var had = list.FirstOrDefault(r => r.Definition.Id == relic.Definition.Id); if (had != null) list.Remove(had);
            var taken = had == null || had.Chroma != relic.Chroma; if (taken) list.Add(relic);
            pulses[RunContent.CodeOf(relic)] = 1f; Recount(); return taken;
        }
        public void DropRelic(string id) { chosen[Hero].RemoveAll(r => r.Definition.Id == id); Recount(); }
        public void NoRelics() { chosen[Hero].Clear(); listScroll = 0; Recount(); }
        public void Normal() { decks[Hero] = RunContent.StarterDeck(Hero); listScroll = 0; Recount(); }
        public void Clear() { decks[Hero].Clear(); listScroll = 0; Recount(); }
        private void Say(string text) { note = text; noteT = 2.4f; }

        // ------------------------------------------------------------------ input
        private RectF HeroRect(int i) => new RectF(944 + i * 106, 14, 104, 38);
        private float MaxList => Math.Max(0, rows.Count * RowH - ListRect.H);
        private void ScrollList(float dy) => listScroll = Math.Max(0, Math.Min(MaxList, listScroll + dy));
        private RectF RowRect(int i) => new RectF(ListRect.X, ListRect.Y + i * RowH - (float)Math.Round(listScroll), ListRect.W, RowH - 3);
        private static RectF MinusRect(RectF row) => new RectF(row.Right - 58, row.Y + 1, 26, row.H - 2);
        private static RectF PlusRect(RectF row) => new RectF(row.Right - 28, row.Y + 1, 26, row.H - 2);
        private int RowAt((float x, float y) p)
        {
            if (!ListRect.Contains(p)) return -1;
            for (var i = 0; i < rows.Count; i++) if (RowRect(i).Contains(p)) return i;
            return -1;
        }

        public override void HandleEvent(in InputEvent e)
        {
            if (Cleared || Play) return;
            if (e.Type == EventType.MouseMove || e.Type == EventType.MouseDown) mouse = e.Pos;
            if (e.Type == EventType.Wheel && ListPanel.Contains(mouse)) { ScrollList(-e.Travel(RowH * 3)); return; }
            if (e.IsLeftDown && (CardsTab.Contains(e.Pos) || RelicsTab.Contains(e.Pos))) { if (OnRelics != RelicsTab.Contains(e.Pos)) { ShowRelics(!OnRelics); Sound.PlayConfirm(); } return; }
            if (View.HandleEvent(e)) return;
            if (e.IsKey(Key.Escape)) { Leave(); return; }
            if (e.IsKey(Key.Tab)) { ShowHero(Characters.All[(Array.IndexOf(Characters.All, Hero) + 1) % Characters.All.Length]); Sound.PlayConfirm(); return; }
            if (e.IsKey(Key.Return) || e.IsKey(Key.KeypadEnter)) { StartRun(); return; }
            if (e.Type != EventType.MouseDown || e.Button != 1 && e.Button != 3) return;
            var many = e.Shift || Game.Input.Shift;
            var view = View;
            if (view.Hovered >= 0 && OnRelics)
            {
                var relic = new RelicOffer(view.Shown[view.Hovered].Relic, view.Chroma);
                if (e.Button == 3) { if (Relics.Any(r => r.Definition.Id == relic.Definition.Id)) { DropRelic(relic.Definition.Id); Sound.PlayCancel(); } else Sound.PlayError(); }
                else if (Toggle(relic)) { flights.Add(new Flight { Relic = relic, From = view.TileRect(view.Hovered) }); Sound.PlayGachaKeep(); }
                else Sound.PlayCancel();
                return;
            }
            if (view.Hovered >= 0)
            {
                var card = view.Shown[view.Hovered].CardAs(view.Finish);
                if (e.Button == 1) { if (Add(card, many ? 5 : 1)) { flights.Add(new Flight { Card = card, From = view.TileRect(view.Hovered) }); Sound.PlayCardPlay(); } }
                else { var id = card.Id; var code = RunContent.CodeOf(card); if (Remove(code, many) || Deck.LastOrDefault(c => c.Id == id) is CardDefinition other && Remove(RunContent.CodeOf(other), many)) Sound.PlayCancel(); else Sound.PlayError(); }
                return;
            }
            var row = RowAt(e.Pos);
            if (row >= 0)
            {
                var r = RowRect(row); var code = rows[row].Code;
                if (OnRelics) { if (e.Button == 3 || MinusRect(r).Contains(e.Pos) || PlusRect(r).Contains(e.Pos)) { DropRelic(rows[row].Relic.Definition.Id); Sound.PlayCancel(); } return; }
                if (e.Button == 1 && PlusRect(r).Contains(e.Pos)) { if (Add(rows[row].Card, many ? 5 : 1)) Sound.PlayConfirm(); }
                else if (e.Button == 3 || MinusRect(r).Contains(e.Pos)) { Remove(code, many); Sound.PlayCancel(); }
                return;
            }
            if (e.Button != 1) return;
            if (BackRect.Contains(e.Pos)) Leave();
            else if (OnRelics && NoRelicsRect.Contains(e.Pos)) { if (Relics.Count == 0) Sound.PlayError(); else { NoRelics(); Sound.PlayCancel(); } }
            else if (NormalRect.Contains(e.Pos)) { if (IsNormal && Deck.Count > 0) Sound.PlayError(); else { Normal(); Say("El mazo de siempre"); Sound.PlayConfirm(); } }
            else if (EmptyRect.Contains(e.Pos)) { if (Deck.Count == 0) Sound.PlayError(); else { Clear(); Sound.PlayCancel(); } }
            else if (PlayRect.Contains(e.Pos)) StartRun();
            else for (var i = 0; i < Characters.All.Length; i++) if (HeroRect(i).Contains(e.Pos) && Characters.All[i] != Hero) { ShowHero(Characters.All[i]); Sound.PlayConfirm(); return; }
        }

        /// <summary>A tap adds it at once, and it can be taken away again; a finger that stays shows what it does.</summary>
        public override TapStyle TapStyleAt(float x, float y) => TapStyle.Act;
        public override (string text, bool digits)? TextBox => View.Writing ? (View.Query, false) : ((string, bool)?)null;
        public override void Typed(string text, bool done) => View.Typed(text, done);
        private void StartRun() { if (Deck.Count == 0) { Say("Añade al menos una carta"); Sound.PlayError(); return; } Play = true; Sound.PlayConfirm(); }
        private void Leave() { Cleared = true; Sound.PlayCancel(); }

        public override void Update(float dt)
        {
            dt = Math.Min(0.1f, Math.Max(0f, dt)); time += dt; noteT = Math.Max(0, noteT - dt); backdrop.Update(dt); View.Update(dt);
            for (var i = flights.Count - 1; i >= 0; i--) if ((flights[i].T += dt) >= FlightT) flights.RemoveAt(i);
            foreach (var key in pulses.Keys.ToList()) if ((pulses[key] -= dt * 2.6f) <= 0) pulses.Remove(key);
        }

        // ------------------------------------------------------------------ drawing
        public override void Draw(Canvas canvas)
        {
            MenuRoom.Draw(canvas, Art, backdrop, "Mazo inicial", 372);
            PixelUi.Button(canvas, Art, BackRect, "Volver", "bronze", PixelUi.StateOf(BackRect, mouse, false), null, "Esc", time, 0f, 16);
            var view = View; view.Draw(canvas);
            foreach (var (r, label, n, on) in new[] { (CardsTab, "Cartas ", Deck.Count, !OnRelics), (RelicsTab, "Reliquias ", Relics.Count, OnRelics) })
                PixelUi.Button(canvas, Art, r, label + n, on ? "gold" : "bronze", on ? ButtonState.Idle : PixelUi.StateOf(r, mouse, false), null, null, 1f, 0f, 16);
            for (var i = 0; i < Characters.All.Length; i++)
            {
                var kind = Characters.All[i]; var r = HeroRect(i); var on = kind == Hero;
                PixelUi.Button(canvas, Art, r, RunContent.ClassLabel(RunContent.ClassOf(kind)), on ? "gold" : "bronze", on ? ButtonState.Idle : PixelUi.StateOf(r, mouse, false), null, null, 1f, 0f, 15);
            }
            DrawList(canvas);
            if (OnRelics) PixelUi.Button(canvas, Art, NoRelicsRect, "Empezar sin reliquias", "bronze", PixelUi.StateOf(NoRelicsRect, mouse, false, Relics.Count > 0), null, null, time, 0f, 15);
            else
            {
                PixelUi.Button(canvas, Art, NormalRect, "Mazo normal", "bronze", PixelUi.StateOf(NormalRect, mouse, false, !IsNormal || Deck.Count == 0), null, null, time, 0f, 15);
                PixelUi.Button(canvas, Art, EmptyRect, "Vaciar", "bronze", PixelUi.StateOf(EmptyRect, mouse, false, Deck.Count > 0), null, null, time, 0f, 15);
            }
            PixelUi.Button(canvas, Art, PlayRect, "Jugar con este mazo", "gold", PixelUi.StateOf(PlayRect, mouse, false, Deck.Count > 0), "attack_2", null, time, 0f, 18);
            MenuRoom.Label(canvas, Art, view.Shown.Count + (OnRelics ? view.Shown.Count == 1 ? " reliquia" : " reliquias" : view.Shown.Count == 1 ? " carta" : " cartas"), 14, Anchor.MidLeft, 24, 700, MenuRoom.Gilt);
            var keys = OnRelics ? new[] { ("Clic", "elegir o quitar"), ("Tab", "otro héroe"), ("Letras", "buscar") } : new[] { ("Clic", "añadir"), ("Clic der.", "quitar"), ("Shift", "de 5 en 5"), ("Tab", "otro héroe"), ("Letras", "buscar") };
            MenuRoom.Keys(canvas, Art, 930 - MenuRoom.KeysWidth(Art, keys), 700, keys);
            foreach (var f in flights) DrawFlight(canvas, f);
            if (noteT > 0)
            {
                canvas.PushAlpha(Math.Min(1f, noteT / 0.3f)); var w = PixelUi.InkTextWidth(Art, note, 16) + 44; var box = RectF.CenteredInt(476, 650, w, 40);
                PixelUi.Panel(canvas, Art, box); MenuRoom.Label(canvas, Art, note, 16, Anchor.Center, box.CenterX, box.CenterY - 1, Colors.Cream); canvas.PopAlpha();
            }
            var row = RowAt(mouse);
            if (row >= 0 && OnRelics) Tooltip.Draw(canvas, Game, CatalogView.RelicTip(Game, rows[row].Relic.Definition, rows[row].Relic.Chroma), mouse, new RectF(ListPanel.X, RowRect(row).Y, 1200, RowH));
            else if (row >= 0 && mouse.x < MinusRect(RowRect(row)).X)
            { var card = rows[row].Card; var s = cards.Bonus.For(card); Tooltip.Draw(canvas, Game, Tooltip.Card(Game, card, s.BonusDamage, s.BonusBlock), mouse, new RectF(ListPanel.X, RowRect(row).Y, 1200, RowH)); }
            else view.DrawTip(canvas);
        }

        private void DrawList(Canvas canvas)
        {
            PixelUi.Panel(canvas, Art, ListPanel);
            if (OnRelics) DrawRelicHead(canvas); else DrawDeckHead(canvas);
            canvas.PushClip(ListRect);
            for (var pass = 0; pass < 2; pass++) for (var i = 0; i < rows.Count; i++) { var r = RowRect(i); if (r.Bottom < ListRect.Y || r.Y > ListRect.Bottom) continue; if (OnRelics) DrawRelicRow(canvas, rows[i], r, pass); else DrawRow(canvas, rows[i], r, pass); }
            canvas.PopClip();
            if (rows.Count == 0)
            {
                var y = ListRect.Y + 150f;
                foreach (var line in OnRelics ? new[] { Device.Say("Haz clic en una reliquia", "Toca una reliquia"), "para empezar con ella" } : new[] { Device.Say("Haz clic en una carta", "Toca una carta"), "para añadirla al mazo" }) { MenuRoom.Label(canvas, Art, line, 15, Anchor.Center, ListRect.CenterX, y, MenuRoom.Dim); y += 22; }
            }
            if (MaxList > 0)
            {
                var h = Math.Max(30, ListRect.H * ListRect.H / (rows.Count * RowH)); canvas.Fill(new RectF(ListRect.Right + 1, ListRect.Y + (ListRect.H - h) * listScroll / MaxList, 4, h), new Rgba(196, 158, 92));
            }
        }

        private void DrawRelicHead(Canvas canvas)
        {
            var n = Relics.Count;
            MenuRoom.Label(canvas, Art, n + (n == 1 ? " reliquia" : " reliquias"), 20, Anchor.MidLeft, ListPanel.X + 14, ListPanel.Y + 23, MenuRoom.Gilt, true);
            MenuRoom.Label(canvas, Art, n == 0 ? "Empieza sin ninguna, como siempre" : "Las tiene desde el primer piso", 13, Anchor.MidLeft, ListPanel.X + 14, ListPanel.Y + 43, MenuRoom.Dim);
        }

        private void DrawDeckHead(Canvas canvas)
        {
            var deck = Deck; var normal = IsNormal && deck.Count > 0;
            MenuRoom.Label(canvas, Art, deck.Count + (deck.Count == 1 ? " carta" : " cartas"), 20, Anchor.MidLeft, ListPanel.X + 14, ListPanel.Y + 23, MenuRoom.Gilt, true);
            MenuRoom.Label(canvas, Art, deck.Count == 0 ? "vacío" : normal ? "el de siempre" : "mazo propio", 14, Anchor.MidRight, ListPanel.Right - 14, ListPanel.Y + 22, normal || deck.Count == 0 ? MenuRoom.Dim : Good);
            int Of(CardKind kind) => deck.Count(c => c.Kind == kind);
            var x = ListPanel.X + 14;
            foreach (var (kind, icon, tip) in new[] { (CardKind.Attack, "damage", "ataques"), (CardKind.Skill, "block", "habilidades"), (CardKind.Power, "ritual", "poderes") })
            {
                var s = Art.Icon(icon); if (s.Valid) { canvas.BlitRect(s, new RectF(x, ListPanel.Y + 42 - s.H / 2, s.W, s.H), Rgba.White); x += s.W + 4; }
                x = MenuRoom.Label(canvas, Art, Of(kind) + " " + tip, 13, Anchor.MidLeft, x, ListPanel.Y + 41, Colors.Cream).Right + 10;
            }
        }

        private void DrawRelicRow(Canvas canvas, Row row, RectF r, int pass)
        {
            var relic = row.Relic; var minus = RectF.CenteredInt(PlusRect(r).CenterX, r.CenterY, 26, 26);
            if (pass == 0) { DrawRowBox(canvas, row, r, relic.Definition.Rarity); DrawSmall(canvas, minus); return; }
            RelicViewer.DrawRelicIcon(canvas, Art, relic.Definition.Name, 32, r.X + 24, r.CenterY, 1f, relic.Chroma);
            var font = Art.Fonts.Get(14); var name = ChromaFx.Title(relic.Definition.Name, relic.Chroma); var room = (int)(minus.X - r.X - 54);
            MenuRoom.Label(canvas, Art, TextFit.Fit(font, name, room), 14, Anchor.MidLeft, r.X + 46, r.CenterY - 1, relic.Chroma == ChromaKind.None ? Tooltip.RarityInk(relic.Definition.Rarity) : ChromaFx.Style(relic.Chroma).Main);
            MenuRoom.Label(canvas, Art, "-", 15, Anchor.Center, minus.CenterX, minus.CenterY - 1, Colors.Cream);
        }

        private void DrawRowBox(Canvas canvas, Row row, RectF r, int rarity)
        {
            pulses.TryGetValue(row.Code, out var pulse); var over = ListRect.Contains(mouse) && r.Contains(mouse);
            PixelUi.PixelBox(canvas, r, pulse > 0 ? Rgba.Lerp(new Rgba(30, 26, 40), new Rgba(120, 88, 36), pulse) : over ? new Rgba(48, 40, 60) : new Rgba(28, 24, 38), over ? new Rgba(196, 158, 92) : new Rgba(58, 50, 70));
            canvas.Fill(new RectF(r.X + 2, r.Y + 2, 3, r.H - 4), CardWidget.RarityColor(rarity));
        }
        private void DrawSmall(Canvas canvas, RectF b)
        {
            var hot = b.Contains(mouse) && ListRect.Contains(mouse); PixelUi.PixelBox(canvas, b, hot ? new Rgba(120, 44, 48) : new Rgba(16, 12, 22), hot ? MenuRoom.Gilt : new Rgba(84, 74, 96));
        }

        /// <summary>A line of the list: its boxes (pass 0), then its words, so that they are not drawn a box and a word at a time.</summary>
        private void DrawRow(Canvas canvas, Row row, RectF r, int pass)
        {
            var minus = MinusRect(r); var plus = PlusRect(r);
            if (pass == 0)
            {
                DrawRowBox(canvas, row, r, row.Card.Rarity); DrawSmall(canvas, minus); DrawSmall(canvas, plus);
                canvas.Circle((int)r.X + 19, (int)r.CenterY, 9, new Rgba(16, 40, 74)); canvas.Circle((int)r.X + 19, (int)r.CenterY, 7, new Rgba(48, 132, 210)); return;
            }
            var info = Game.Data.Card(row.Card); var cost = info.Unplayable ? "–" : UniqueContent.SpendsAllMana(row.Card) ? "X" : row.Card.Cost.ToString();
            MenuRoom.Label(canvas, Art, cost, 13, Anchor.Center, r.X + 20, r.CenterY - 1, Colors.Cream);
            var right = minus.X - 6; if (row.N > 1) right = MenuRoom.Label(canvas, Art, "×" + row.N, 15, Anchor.MidRight, right, r.CenterY - 1, MenuRoom.Gilt, true).X - 4;
            MenuRoom.Label(canvas, Art, TextFit.Fit(Art.Fonts.Get(14), ChromaFx.Title(row.Card.Name, row.Card.Chroma), (int)(right - r.X - 34)), 14, Anchor.MidLeft, r.X + 32, r.CenterY - 1,
                row.Card.Chroma == ChromaKind.None ? Tooltip.RarityInk(row.Card.Rarity) : ChromaFx.Style(row.Card.Chroma).Main);
            MenuRoom.Label(canvas, Art, "-", 15, Anchor.Center, minus.CenterX, minus.CenterY - 1, Colors.Cream); MenuRoom.Label(canvas, Art, "+", 15, Anchor.Center, plus.CenterX, plus.CenterY - 1, Colors.Cream);
        }

        /// <summary>The card flies from the wall to its line of the list.</summary>
        private void DrawFlight(Canvas canvas, Flight f)
        {
            var code = f.Relic != null ? RunContent.CodeOf(f.Relic) : RunContent.CodeOf(f.Card); var at = rows.FindIndex(r => r.Code == code); var to = at >= 0 ? RowRect(at) : ListRect;
            var ty = Math.Max(ListRect.Y, Math.Min(ListRect.Bottom, to.CenterY)); var k = MathX.Clamp01(f.T / FlightT); k = k * k * (3 - 2 * k);
            var x = f.From.CenterX + (ListRect.X + 60 - f.From.CenterX) * k; var y = f.From.CenterY + (ty - f.From.CenterY) * k - (float)Math.Sin(k * Math.PI) * 40;
            canvas.PushAlpha(k > 0.75f ? (1 - k) * 4 : 1f);
            if (f.Relic != null) RelicViewer.DrawRelicIcon(canvas, Art, f.Relic.Definition.Name, k < 0.5f ? 64 : 32, x, y, 1f, f.Relic.Chroma); else CardWidget.DrawAt(canvas, Game, f.Card, x, y, cards.Bonus.For(f.Card), 1f - 0.75f * k);
            canvas.PopAlpha();
        }
    }
}
