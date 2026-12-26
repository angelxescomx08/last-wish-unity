using System;
using System.Collections.Generic;
using System.Linq;
using LastWish.Domain;

namespace LastWish.Presentation
{
    /// <summary>One page of the guide: a picture made with the game's own cards and icons, and a few short sentences.</summary>
    public sealed class Lesson
    {
        public string Id, Title, Lead, Icon; public Rgba Ink; public (string icon, string text)[] Points = Array.Empty<(string, string)>();
        /// <summary>The points are short: two columns.</summary>
        public bool Columns;
    }

    /// <summary>
    /// What the game explains to somebody who has just arrived (user, 2026-12-25: «no entendieron bien del todo el tema de la fusión de cartas», «lo de la carta en
    /// blanco creo que no lo entendieron también», «el tema de las habilidades»). Each page opens by itself the first time it is needed
    /// (<see cref="SceneManager"/>), once in a lifetime (<see cref="Preferences.Seen"/>), and all of them can be read again from the pause menu, the main menu and
    /// the "?" of La Alquimista. The words of the cards and the rules of the enemies come as notes that never stop the fight (<see cref="CombatScene"/>).
    /// Every number here is read from the rules, so that a page cannot say something the game no longer does.
    /// </summary>
    public static class Guide
    {
        public const string Fight = "combate", Cards = "cartas", Words = "palabras", Enemies = "enemigos", Elements = "elementos", Fusion = "fusion", Page = "pagina", Multi = "multi";
        private static readonly Rgba Gold = new Rgba(246, 204, 92), Pink = new Rgba(255, 150, 206), Violet = new Rgba(199, 170, 255), Sky = new Rgba(150, 214, 255), Coral = new Rgba(255, 150, 120), Green = new Rgba(150, 226, 150);

        public static readonly IReadOnlyList<Lesson> Lessons = new[] {
            new Lesson { Id = Fight, Title = "Cómo se pelea", Icon = "attack_2", Ink = Gold, Lead = "Juega cartas con tu maná y termina el turno. Entonces actúan los enemigos.",
                Points = new[] {
                    ("mana", "Cada carta cuesta el maná que pone arriba a la izquierda. Cada turno vuelves a tener todo tu maná."),
                    ("attack_3", "Encima de cada enemigo se ve lo que hará cuando termines el turno: cuánto te va a pegar, si se cubre o si se hace más fuerte."),
                    ("block", "El escudo para los golpes antes que tu vida, pero se va al empezar tu siguiente turno. Cúbrete cuando te vayan a pegar."),
                    ("hand_cards", "Al terminar el turno descartas la mano y robas otra. No hace falta guardar cartas."),
                } },
            new Lesson { Id = Cards, Title = "Tres tipos de carta", Icon = "cards", Ink = Coral, Lead = "El tipo dice qué pasa con la carta después de jugarla.",
                Points = new[] {
                    ("attack_2", "Ataque: hace daño. Después va al descarte y la volverás a robar."),
                    ("status_buff", "Habilidad: no pega. Te cubre, roba cartas, debilita al enemigo o prepara lo siguiente. También va al descarte."),
                    ("ritual", "Poder: se queda encendido junto a tu héroe hasta que acabe el combate. Solo hay que jugarlo una vez, así que cuanto antes, mejor."),
                } },
            new Lesson { Id = Words, Title = "Las palabras de las cartas", Icon = "combo", Ink = Gold, Columns = true,
                Lead = "Combo, Vacío, Furia… son condiciones. La carta siempre hace lo normal; si además cumples la condición, hace también lo que pone detrás." },
            new Lesson { Id = Enemies, Title = "Las reglas de cada enemigo", Icon = "lethal", Ink = Coral, Lead = "Casi todos los enemigos tienen una regla propia. Leerla cambia cómo conviene jugar.",
                Points = new[] {
                    ("status_buff", "Los iconos de debajo de su vida son sus reglas y sus estados, con cuántas acumulaciones tiene."),
                    ("ritual", "Pon el ratón sobre el enemigo para leer qué hace cada uno.|Toca al enemigo para leer qué hace cada uno."),
                    ("buff", "La primera vez que te cruzas con un enemigo, su regla sale también en un aviso."),
                } },
            new Lesson { Id = Elements, Title = "Elementos y reacciones", Icon = "reaction", Ink = new Rgba(255, 150, 220), Columns = true,
                Lead = "Pon un elemento sobre un enemigo y luego otro distinto: los dos se gastan y reaccionan. Cuantas más acumulaciones, más fuerte." },
            new Lesson { Id = Fusion, Title = "Fusionar cartas", Icon = "conjunction", Ink = Pink, Lead = "Eliges dos cartas de tu mazo y La Alquimista las convierte en una sola.",
                Points = new[] {
                    ("cards", "La carta nueva hace lo de las dos cada vez que la juegas. Es como jugar dos cartas con una."),
                    ("mana", "Cuesta el maná de la más cara de las dos, no la suma."),
                    ("exhaust", "Las dos originales desaparecen de tu mazo. No se puede deshacer."),
                    ("coin", "Cuesta oro. En cada piso puedes fusionar dos cartas y, aparte, dos reliquias."),
                } },
            new Lesson { Id = Page, Title = "La Página en Blanco", Icon = "quill", Ink = Violet, Lead = "Es un hechizo que escribes tú. Empieza vacía y las cartas de Tinta le añaden efectos.",
                Points = new[] {
                    ("quill", "Juega una Tinta y su efecto queda escrito en tu Página para el resto de la partida. La Tinta se gasta: sale de tu mazo."),
                    ("attack_2", "Cada vez que juegas la Página hace su daño y después todo lo que tiene escrito, de arriba abajo. Caben " + StrategyContent.PageLines + " líneas."),
                    ("singular", "Cuantas más Tintas consigas, mejor: con una de Eco, todo lo que tiene encima se repite."),
                    ("block", "Hacen falta las dos cosas. Sin una Página en el mazo, una Tinta solo te da " + StrategyContent.DryInkBlock + " de escudo."),
                } },
            new Lesson { Id = Multi, Title = "El Multi", Icon = "multi", Ink = Gold, Lead = "Multiplica el daño de tus Ataques. Empieza en ×1 y lo ves junto a tu maná.",
                Points = new[] {
                    ("multi", "Primero súbelo y después pega: con ×3, un Ataque de 8 hace 24."),
                    ("endure", "Al terminar tu turno vuelve a ×1. Algunos poderes y reliquias te dejan empezar más arriba."),
                    ("crit", "Un Crítico hace el doble, y eso se multiplica por tu Multi. La probabilidad es tu Suerte."),
                    ("ritual", "Los poderes y las reliquias que pegan por su cuenta no lo usan."),
                } },
        };
        public static Lesson Of(string id) => Lessons.First(l => l.Id == id);

        /// <summary>The first time (and only then, and only if the player wants to be told), true; from then on it is known.</summary>
        public static bool FirstTime(GameContext game, string what, int times = 1)
        {
            var prefs = game.Prefs; if (!prefs.Teach) return false;
            prefs.Seen.TryGetValue(what, out var seen); if (seen >= times) return false;
            prefs.Seen[what] = seen + 1; prefs.Save(game.Storage); return true;
        }
        public static bool Pending(GameContext game, string what) => game.Prefs.Teach && !game.Prefs.Seen.ContainsKey(what);

        /// <summary>The words of the cards, one per line: what each one asks for.</summary>
        public static readonly (string key, string icon, string name, string asks)[] Keywords = {
            ("combo", "combo", "Combo", "ya jugaste otra carta este turno."), ("void", "void", "Vacío", "al jugarla te quedas con 0 de maná."),
            ("endure", "endure", "Aguante", "tienes escudo al jugarla."), ("fury", "fury", "Furia", "ya perdiste vida este turno."),
            ("spoil", "spoil", "Despojo", "ya descartaste una carta este turno."), ("singular", "singular", "Singular", "empezaste el combate sin cartas repetidas en el mazo."),
            ("reaction", "reaction", "Reacción", "al jugarla provocas una reacción de elementos."),
        };

        /// <summary>The points of a page, with what only the glossary knows filled in.</summary>
        public static List<(string icon, string text)> PointsOf(Lesson lesson, Glossary g)
        {
            if (lesson.Id == Words) return Keywords.Select(k => (k.icon, k.name + ": " + k.asks)).Concat(new[] { ("dawn", "Cuando la condición se cumple, la palabra se enciende en la carta.") }).ToList();
            if (lesson.Id == Elements) return g.ReactionText.OrderBy(p => p.Key, StringComparer.Ordinal).Select(p => (g.ReactionIcon.TryGetValue(p.Key, out var i) ? i : "reaction", p.Value)).ToList();
            return lesson.Points.Select(p => { var at = p.text.IndexOf('|'); return (p.icon, at < 0 ? p.text : Device.Say(p.text.Substring(0, at), p.text.Substring(at + 1))); }).ToList();
        }
    }

    /// <summary>
    /// The guide on the screen: some pages one after another ("Entendido"), or the whole book with its list on the left. Nothing moves behind it; any of the usual
    /// ways out closes it, at once.
    /// </summary>
    public sealed class GuideOverlay : IOverlay
    {
        private const int PageW = 820, PageH = 596, ListW = 262, PictureH = 226;
        private static readonly Rgba Cream = Colors.Cream, Dim = new Rgba(186, 176, 170), Body = new Rgba(232, 224, 208);
        private readonly GameContext game; private readonly IReadOnlyList<Lesson> pages; private readonly HeroKind hero; private readonly IReadOnlyList<CardDefinition> deck;
        private int at; private float t, shown; private (float x, float y) mouse = (-1, -1); private bool pressed;
        public bool Book { get; }
        public bool Dismissed { get; private set; }
        public Lesson Current => pages[at];
        public int Count => pages.Count;

        public GuideOverlay(GameContext game, IEnumerable<string> ids = null, HeroKind hero = HeroKind.Warrior, IEnumerable<CardDefinition> deck = null, string open = null)
        {
            this.game = game; Book = ids == null; pages = (Book ? Guide.Lessons : ids.Select(Guide.Of)).ToList(); this.hero = hero; this.deck = (deck ?? RunContent.StarterDeck(hero)).ToList();
            if (open != null) for (var i = 0; i < pages.Count; i++) if (pages[i].Id == open) at = i;
        }

        // ------------------------------------------------------------------ geometry
        public RectF Panel => Book ? new RectF(640 - (PageW + ListW) / 2, 62, PageW + ListW, PageH) : new RectF(640 - PageW / 2, 62, PageW, PageH);
        private RectF PageRect => new RectF(Panel.Right - PageW, Panel.Y, PageW, PageH);
        public RectF NextButton { get { var p = PageRect; return new RectF(p.CenterX - 130, p.Bottom - 66, 260, 44); } }
        public RectF ListRow(int i) => new RectF(Panel.X + 22, Panel.Y + 74 + i * 56, ListW - 26, 46);

        // ------------------------------------------------------------------ input
        public void HandleEvent(in InputEvent e)
        {
            if (Dismissed) return;
            if (e.Type == EventType.MouseMove || e.Type == EventType.MouseDown) mouse = e.Pos;
            if (e.IsLeftUp) pressed = false;
            if (e.Type == EventType.KeyDown && !e.Repeat)
            {
                if (e.Key == Key.Escape) { Dismissed = true; return; }
                if (e.IsConfirmKey || e.Key == Key.Right && !Book) { Next(); return; }
                if (Book && (e.Key == Key.Down || e.Key == Key.Up)) Turn(((at + (e.Key == Key.Down ? 1 : -1)) % pages.Count + pages.Count) % pages.Count);
                else if (!Book && e.Key == Key.Left && at > 0) Turn(at - 1);
            }
            if (e.IsRightDown) { Dismissed = true; return; }
            if (!e.IsLeftDown) return;
            pressed = true;
            if (NextButton.Contains(e.Pos)) { Next(); return; }
            if (Book) for (var i = 0; i < pages.Count; i++) if (ListRow(i).Contains(e.Pos)) { Turn(i); return; }
            if (!Panel.Contains(e.Pos) && shown > 0.3f) Dismissed = true;   // a click that was already on its way does not throw it away unread
        }
        private void Next() { if (Book || at + 1 >= pages.Count) Dismissed = true; else Turn(at + 1); }
        private void Turn(int to) { if (to == at) return; at = to; t = 0; game.Sound.PlayNav(); }

        public void Update(float dt) { dt = Math.Max(0f, Math.Min(dt, 0.1f)); t += dt; shown += dt; }

        // ------------------------------------------------------------------ drawing
        public void Draw(Canvas canvas)
        {
            var art = game.Art; var a = Math.Min(1f, shown / 0.14f); var page = PageRect; var lesson = Current;
            canvas.Fill(new RectF(0, 0, Canvas.Width, Canvas.Height), new Rgba(5, 6, 14, (int)(205 * a)));
            PixelUi.Panel(canvas, art, Panel);
            canvas.Fill(Panel.Inflate(-16, -16), new Rgba(14, 10, 18, 170));
            if (Book) DrawList(canvas);
            PixelUi.InkText(canvas, art, lesson.Title, 26, Anchor.Center, page.CenterX, page.Y + 40, lesson.Ink, true, true);
            if (!Book && pages.Count > 1) PixelUi.InkText(canvas, art, at + 1 + " de " + pages.Count, 13, Anchor.MidRight, page.Right - 30, page.Y + 40, Dim);
            var y = page.Y + 68; var lead = game.Fonts.Get(16);
            foreach (var line in RichText.Lines(game.Data.Glossary, lesson.Lead, lead, PageW - 110, Cream, true)) { line.Draw(canvas, page.CenterX - line.Width / 2f, y); y += lead.LineSize + 2; }
            var picture = new RectF(page.X + 34, y + 8, PageW - 68, PictureH);
            canvas.Fill(picture, new Rgba(24, 18, 32, 220)); PixelUi.Frame2(canvas, picture, Glows.Scaled(lesson.Ink, 0.45));
            canvas.PushClip(picture); DrawPicture(canvas, lesson, picture); canvas.PopClip();
            DrawPoints(canvas, lesson, new RectF(page.X + 44, picture.Bottom + 14, PageW - 88, page.Bottom - 74 - picture.Bottom - 14));
            var last = Book || at + 1 >= pages.Count; var next = NextButton;
            PixelUi.Button(canvas, art, next, Book ? "Cerrar" : last ? "Entendido" : "Siguiente", "gold", PixelUi.StateOf(next, mouse, pressed), null, "Enter", shown, 0f, 18);
        }

        private void DrawList(Canvas canvas)
        {
            var art = game.Art; PixelUi.InkText(canvas, art, "Cómo se juega", 18, Anchor.Center, Panel.X + 10 + ListW / 2f, Panel.Y + 42, Cream, true, true);
            for (var i = 0; i < pages.Count; i++)
            {
                var r = ListRow(i); var on = i == at;
                PixelUi.Button(canvas, art, r, pages[i].Title, on ? "gold" : "bronze", on ? ButtonState.Hover : PixelUi.StateOf(r, mouse, pressed), pages[i].Icon, null, shown, 0f, 14);
            }
        }

        /// <summary>The points of the page and how tall they are (a test checks that all of them fit).</summary>
        public float DrawPoints(Canvas canvas, Lesson lesson, RectF area, bool measure = false)
        {
            var g = game.Data.Glossary; var points = Guide.PointsOf(lesson, g); var font = game.Fonts.Get(lesson.Columns ? 14 : 16);
            var columns = lesson.Columns ? 2 : 1; var gap = 26; var w = (area.W - gap * (columns - 1)) / columns; var rows = (points.Count + columns - 1) / columns; var bottom = area.Y;
            for (var c = 0; c < columns; c++)
            {
                var y = area.Y; var x = area.X + c * (w + gap);
                for (var i = c * rows; i < Math.Min(points.Count, (c + 1) * rows); i++)
                {
                    var icon = game.Art.Icon(points[i].icon); var lines = RichText.Lines(g, points[i].text, font, (int)w - 46, Body, true); var h = Math.Max(icon.H * 2, lines.Length * font.LineSize);
                    if (!measure)
                    {
                        canvas.Blit(icon, x + 18 - icon.W, y + h / 2f - icon.H, 2);
                        for (var k = 0; k < lines.Length; k++) lines[k].Draw(canvas, x + 46, y + (h - lines.Length * font.LineSize) / 2f + k * font.LineSize);
                    }
                    y += h + (lesson.Columns ? 7 : 9);
                }
                bottom = Math.Max(bottom, y);
            }
            return bottom - area.Y;
        }
        /// <summary>Room between the picture and the button.</summary>
        public (float need, float room) Fit(Canvas canvas, Lesson lesson)
        {
            var lead = game.Fonts.Get(16); var y = PageRect.Y + 68 + RichText.Lines(game.Data.Glossary, lesson.Lead, lead, PageW - 110, Cream, true).Length * (lead.LineSize + 2) + 8 + PictureH + 14;
            var room = PageRect.Bottom - 74 - y; return (DrawPoints(canvas, lesson, new RectF(PageRect.X + 44, y, PageW - 88, room), true), room);
        }

        // ------------------------------------------------------------------ pictures
        private CardShow Bonus => new CardShow { BonusDamage = HeroDefinition.OriginalFor(hero).AttackBonus, BonusBlock = HeroDefinition.OriginalFor(hero).Dexterity };
        private CardShow ShowOf(CardDefinition card) => new CardShow { BonusDamage = card.Damage.Value > 0 ? Bonus.BonusDamage : 0, BonusBlock = card.Block > 0 ? Bonus.BonusBlock : 0 };
        private void Card(Canvas canvas, CardDefinition card, float x, float y, float scale = 1f, uint ready = 0) { var show = ShowOf(card); show.Ready = ready; CardWidget.DrawAt(canvas, game, card, x, y, show, scale); }
        private void Label(Canvas canvas, string text, float x, float y, Rgba ink) => PixelUi.InkText(canvas, game.Art, text, 14, Anchor.Center, x, y, ink, true, true);
        private void Big(Canvas canvas, string icon, float x, float y, int scale) { var s = game.Art.Icon(icon); canvas.Blit(s, (float)Math.Floor(x - s.W * scale / 2f), (float)Math.Floor(y - s.H * scale / 2f), scale); }
        private void Plus(Canvas canvas, float x, float y, Rgba ink) { canvas.Fill(new RectF(x - 12, y - 2, 24, 4), ink); canvas.Fill(new RectF(x - 2, y - 12, 4, 24), ink); }
        private void Arrow(Canvas canvas, float x, float y, Rgba ink)
        {
            for (var k = 0; k < 3; k++)
            {
                var c = Glows.Scaled(ink, 0.35 + 0.65 * Math.Max(0, Math.Sin(t * 4 - k * 0.9)));
                for (var i = 0; i < 6; i++) { canvas.Fill(new RectF(x - 18 + k * 14 + i * 2, y - 12 + i * 2, 4, 2), c); canvas.Fill(new RectF(x - 18 + k * 14 + i * 2, y + 10 - i * 2, 4, 2), c); }
            }
        }

        private void DrawPicture(Canvas canvas, Lesson lesson, RectF r)
        {
            float cx = r.CenterX, cy = r.CenterY;
            switch (lesson.Id)
            {
                case Guide.Fight: DrawFight(canvas, r); break;
                case Guide.Cards:
                {
                    var starter = RunContent.StarterDeck(hero); var power = RunContent.Cards.Where(c => c.Kind == CardKind.Power && c.ClassId == RunContent.ClassOf(hero)).OrderBy(c => c.Rarity).ThenBy(c => c.Id, StringComparer.Ordinal).First();
                    var three = new[] { (starter.First(c => c.IsAttack), "Ataque", new Rgba(255, 130, 110)), (starter.First(c => c.Kind == CardKind.Skill), "Habilidad", new Rgba(140, 220, 150)), (power, "Poder", new Rgba(150, 180, 255)) };
                    for (var i = 0; i < 3; i++) { var x = cx + (i - 1) * 226; Card(canvas, three[i].Item1, x - 38, cy, 1f); Label(canvas, three[i].Item2, x + 74, cy, three[i].Item3); }
                    break;
                }
                case Guide.Words:
                {
                    var card = RunContent.StarterCards.First(c => c.Id == "finta_base"); var bit = CardTotals.Bit(EffectCondition.Combo);
                    Card(canvas, card, cx - 210, cy + 8, 0.94f); Label(canvas, "Es tu primera carta", cx - 70, cy - 24, Dim); PixelUi.InkText(canvas, game.Art, "solo hace lo normal", 13, Anchor.Center, cx - 70, cy, Body);
                    Card(canvas, card, cx + 96, cy + 8, 0.94f, bit); Label(canvas, "Ya jugaste otra", cx + 252, cy - 24, lesson.Ink); PixelUi.InkText(canvas, game.Art, "además hace el Combo", 13, Anchor.Center, cx + 252, cy, Body);
                    break;
                }
                case Guide.Enemies: DrawEnemy(canvas, r, lesson.Ink); break;
                case Guide.Elements:
                    Big(canvas, "fire", cx - 220, cy - 16, 4); Label(canvas, "Fuego", cx - 220, cy + 50, new Rgba(255, 128, 72)); Plus(canvas, cx - 132, cy - 10, Cream);
                    Big(canvas, "water", cx - 44, cy - 16, 4); Label(canvas, "Agua", cx - 44, cy + 50, new Rgba(110, 176, 255)); Arrow(canvas, cx + 64, cy - 10, lesson.Ink);
                    Glows.Draw(canvas, game.Art, cx + 200, cy - 14, 84, new Rgba(110, 70, 100)); Big(canvas, "steam", cx + 200, cy - 16, 5); Label(canvas, "¡Vapor!", cx + 200, cy + 50, new Rgba(236, 236, 246));
                    break;
                case Guide.Fusion:
                {
                    var (a, b) = FusionPair(deck); var made = CardFusion.Fuse(a, b);
                    Card(canvas, a, cx - 258, cy); Plus(canvas, cx - 164, cy, lesson.Ink); Card(canvas, b, cx - 70, cy); Arrow(canvas, cx + 46, cy, lesson.Ink);
                    Glows.Draw(canvas, game.Art, cx + 164, cy, 130, Glows.Scaled(new Rgba(110, 30, 80), 0.8 + 0.2 * Math.Sin(t * 2.4)));
                    Card(canvas, made, cx + 164, cy); Label(canvas, "Una sola", cx + 294, cy - 24, lesson.Ink); PixelUi.InkText(canvas, game.Art, "hace lo de", 13, Anchor.Center, cx + 294, cy, Body); PixelUi.InkText(canvas, game.Art, "las dos", 13, Anchor.Center, cx + 294, cy + 18, Body);
                    break;
                }
                case Guide.Multi:
                {
                    var up = BreakerContent.Cards.First(c => c.Id == "m_diapason"); var hit = RunContent.StarterDeck(hero).First(c => c.IsAttack); var plain = CardTotals.Damage(hit) + ShowOf(hit).BonusDamage; var beat = 1 + 0.12 * Math.Max(0, Math.Sin(t * 3));
                    Card(canvas, up, cx - 268, cy); Arrow(canvas, cx - 160, cy, lesson.Ink); Glows.Draw(canvas, game.Art, cx - 78, cy, 70, Glows.Scaled(new Rgba(120, 80, 20), beat)); Big(canvas, "multi", cx - 94, cy, 3); PixelUi.InkText(canvas, game.Art, "2", 40, Anchor.MidLeft, cx - 66, cy, lesson.Ink, true, true);
                    Plus(canvas, cx + 2, cy, lesson.Ink); Card(canvas, hit, cx + 102, cy); Arrow(canvas, cx + 214, cy, lesson.Ink); PixelUi.InkText(canvas, game.Art, (plain * 2).ToString(), 40, Anchor.Center, cx + 300, cy - 8, new Rgba(255, 150, 120), true, true); PixelUi.InkText(canvas, game.Art, "en vez de " + plain, 14, Anchor.Center, cx + 300, cy + 28, Body, true);
                    break;
                }
                case Guide.Page:
                {
                    var page = StrategyContent.Cards.First(c => c.Id == StrategyContent.Page); var ink = StrategyContent.Cards.First(c => c.Id == "mg_tinta_roja");
                    Card(canvas, page, cx - 258, cy); Plus(canvas, cx - 164, cy, lesson.Ink); Card(canvas, ink, cx - 70, cy); Arrow(canvas, cx + 46, cy, lesson.Ink);
                    Glows.Draw(canvas, game.Art, cx + 164, cy, 130, Glows.Scaled(new Rgba(80, 50, 130), 0.8 + 0.2 * Math.Sin(t * 2.4)));
                    Card(canvas, StrategyContent.Write(page, PageLine.Red), cx + 164, cy); Label(canvas, "Escrita", cx + 294, cy - 24, lesson.Ink); PixelUi.InkText(canvas, game.Art, "para toda", 13, Anchor.Center, cx + 294, cy, Body); PixelUi.InkText(canvas, game.Art, "la partida", 13, Anchor.Center, cx + 294, cy + 18, Body);
                    break;
                }
            }
        }

        /// <summary>An attack and a card of another kind of that deck (or of a starting one), so that the picture shows two different things together.</summary>
        public static (CardDefinition, CardDefinition) FusionPair(IReadOnlyList<CardDefinition> deck)
        {
            var can = deck.Where(c => CardFusion.Fusible(c) && !c.IsFusion).ToList(); var a = can.FirstOrDefault(c => c.IsAttack); var b = can.FirstOrDefault(c => c.Kind == CardKind.Skill && c.Block > 0) ?? can.FirstOrDefault(c => a != null && c.Id != a.Id);
            if (a != null && b != null) return (a, b);
            var starter = RunContent.StarterDeck(HeroKind.Warrior); return (starter.First(c => c.IsAttack), starter.First(c => c.Kind == CardKind.Skill));
        }

        private void DrawFight(Canvas canvas, RectF r)
        {
            var art = game.Art; var ground = r.Bottom - 34;
            canvas.Fill(new RectF(r.X, ground - 8, r.W, r.Bottom - ground + 8), new Rgba(38, 30, 48));
            Looks.Hero(canvas, art, HeroDefinition.OriginalFor(hero).Name, 192, t, r.X + 210, ground + 18, shadow: true);
            var sheet = art.SheetForEnemy("Espectro"); if (sheet != null) Stand(canvas, sheet, r.X + 540, ground);
            Big(canvas, "attack_2", r.X + 628, r.Y + 72, 2); PixelUi.InkText(canvas, art, "8", 20, Anchor.MidLeft, r.X + 648, r.Y + 71, Cream, true, true);
            PixelUi.InkText(canvas, art, "Te va a pegar 8", 14, Anchor.Center, r.X + 646, r.Y + 102, new Rgba(255, 150, 130), true);
            Big(canvas, "block", r.X + 292, r.Y + 98, 3); PixelUi.InkText(canvas, art, "Con 6 de escudo", 14, Anchor.MidLeft, r.X + 322, r.Y + 88, new Rgba(150, 200, 255), true); PixelUi.InkText(canvas, art, "solo pierdes 2", 14, Anchor.MidLeft, r.X + 322, r.Y + 108, Body, true);
        }

        private void DrawEnemy(Canvas canvas, RectF r, Rgba ink)
        {
            var art = game.Art; var ground = r.Bottom - 56; var d = EnemyCatalog.Definition("gato"); var g = game.Data.Glossary; var name = g.StatusName[StatusKind.Lives]; var icon = g.StatusIconOf(name, true);
            var sheet = art.SheetForEnemy(d.Name); if (sheet != null) Stand(canvas, sheet, r.X + 170, ground);
            canvas.Fill(new RectF(r.X + 106, ground + 8, 128, 8), Colors.HpFill); Big(canvas, icon, r.X + 122, ground + 34, 2); PixelUi.InkText(canvas, art, "7", 13, Anchor.MidLeft, r.X + 138, ground + 40, Cream, true);
            Arrow(canvas, r.X + 268, ground + 32, ink);
            var box = new RectF(r.X + 316, r.Y + 52, r.W - 350, 122); PixelUi.PixelBox(canvas, box, new Rgba(16, 12, 24, 240), Glows.Scaled(ink, 0.8), new Rgba(40, 32, 50, 240));
            PixelUi.InkText(canvas, art, name + " 7", 16, Anchor.TopLeft, box.X + 14, box.Y + 10, Colors.TextAccent, true, true); var font = game.Fonts.Get(14); var y = box.Y + 38;
            foreach (var line in RichText.Lines(g, g.StatusTerm(name, true).Rule, font, (int)box.W - 28, Body, true)) { line.Draw(canvas, box.X + 14, y); y += font.LineSize; }
        }

        private void Stand(Canvas canvas, EnemySheet sheet, float x, float ground)
        { var f = sheet.Frame("idle", (float)MathX.PyMod(t, Math.Max(0.1f, sheet.Seconds("idle")))); canvas.Blit(f, (float)Math.Floor(x - sheet.Anchor.x), (float)Math.Floor(ground - sheet.Anchor.y), sheet.Scale); }
    }
}
