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
        /// <summary>It explains a room of the floor (the second list of the book) and not the fight.</summary>
        public bool Room;
    }

    /// <summary>
    /// What the game explains to somebody who has just arrived (user, 2026-12-25: «no entendieron bien del todo el tema de la fusión de cartas», «lo de la carta en
    /// blanco creo que no lo entendieron también», «el tema de las habilidades»). Each page opens by itself the first time it is needed
    /// (<see cref="SceneManager"/>), once in a lifetime (<see cref="Preferences.Seen"/>), and all of them can be read again from the pause menu, the main menu and
    /// the "?" of La Alquimista. The words of the cards and the rules of the enemies come as notes that never stop the fight (<see cref="CombatScene"/>).
    /// Since 2026-12-26 every room has its own page too («agregar tutoriales a los que faltan […] al tesoro y al mejora, creo, y bueno, todo en general […] solo una
    /// vez para que no se haga pesado ni repetitivo […] y que se pueda volver a ver»): one page, three points, and never two pages in a row in the same room.
    /// Every number here is read from the rules, so that a page cannot say something the game no longer does.
    /// </summary>
    public static class Guide
    {
        public const string Fight = "combate", Cards = "cartas", Words = "palabras", Enemies = "enemigos", Elements = "elementos", Fusion = "fusion", Page = "pagina", Multi = "multi_2",
            Route = "mapa", Spoils = "recompensa", Treasure = "tesoro", Upgrade = "mejorar", Shop = "tienda_3", Packs = "sobres", Event = "evento", Gacha = "gachapon_2", Purge = "purga", Camp = "hoguera";
        private static readonly Rgba Gold = new Rgba(246, 204, 92), Pink = new Rgba(255, 150, 206), Violet = new Rgba(199, 170, 255), Sky = new Rgba(150, 214, 255), Coral = new Rgba(255, 150, 120), Green = new Rgba(150, 226, 150), Teal = new Rgba(110, 226, 206);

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
                    ("attack_1", "Solo vale para un golpe: el primer Ataque que juegues lo gasta entero. Guárdalo para el que más pega."),
                    ("endure", "Al terminar tu turno vuelve a ×1. Algunas cartas y reliquias lo suben cada turno."),
                    ("ritual", "Los poderes y las reliquias que pegan por su cuenta no lo usan."),
                } },
            new Lesson { Id = Route, Room = true, Title = "El mapa", Icon = "banner", Ink = Sky, Lead = "Empiezas abajo y el jefe del piso espera arriba. Tú eliges por dónde ir y cuándo enfrentarte a él.",
                Points = new[] {
                    ("combo", "Puedes entrar en cualquier sala iluminada, y volver más tarde a por las que dejaste. Cada sala que visitas ilumina las que están unidas a ella."),
                    ("lethal", "Son 5 pisos. Vencer al jefe te lleva al siguiente, y las salas que no visitaste se pierden. Después puedes seguir en modo infinito."),
                    ("heal", "Llegas a cada combate con la vida que te quede. Al pasar de piso recuperas el " + RunState.FloorRest + " %, y en la hoguera, otro " + RunState.CampRest + " %. Las élites son más duras, pero dan una reliquia."),
                    ("unknown", "La lista «Salas» dice qué es cada icono. La partida se guarda sola al volver al mapa: puedes salir y seguir otro día."),
                } },
            new Lesson { Id = Spoils, Room = true, Title = "La recompensa", Icon = "draw", Ink = Gold, Lead = "Al ganar un combate cobras oro y eliges una carta. Se queda en tu mazo toda la partida.",
                Points = new[] {
                    ("deck", "Si ninguna te ayuda, omítelas. Con un mazo pequeño, tus mejores cartas te salen más a menudo."),
                    ("bag", "Las élites dan, además, una reliquia. Los jefes, una reliquia y un sobre: tú eliges su estrategia."),
                    ("fist", "Haz clic en una para marcarla y otra vez para llevártela. Con doble clic es tuya al momento.|Un toque te explica la carta y dos seguidos se la llevan."),
                } },
            new Lesson { Id = Treasure, Room = true, Title = "El tesoro y las reliquias", Icon = "bag", Ink = Gold, Lead = "Del cofre te llevas una sola reliquia. Te ayuda en todos los combates que quedan.",
                Points = new[] {
                    ("mana", "Una reliquia no se juega ni cuesta maná: hace sola lo que pone, cada vez que toca."),
                    ("crit", "Si sale Dorada hace el doble, y si es de Diamante, el triple."),
                    ("fist", "Haz clic en una para marcarla y otra vez para llevártela. Las que ya tienes se ven arriba en el combate y en el mapa.|Un toque la explica y dos seguidos se la llevan. Las que ya tienes se ven arriba en el combate y en el mapa."),
                } },
            new Lesson { Id = Shop, Room = true, Title = "La tienda", Icon = "coin", Ink = Gold, Lead = "Cambia tu oro por cartas sueltas: te llevas justo la que ves.",
                Points = new[] {
                    ("deck", "Cuanto más rara es una carta, más cuesta. Las doradas cuestan el doble, y hacen el doble."),
                    ("singular", "Bajo una carta sale el nombre de tu estrategia cuando combina con lo que ya llevas."),
                    ("dice", "«Renovar todo» cambia las diez cartas por otras. Cada vez cuesta un poco más, y en la próxima tienda vuelve a empezar barato."),
                    ("coin", "El oro que no gastes sigue contigo en el siguiente piso. No hace falta comprar algo cada vez."),
                } },
            new Lesson { Id = Packs, Room = true, Title = "La Casa de Sobres", Icon = "cards", Ink = Teal, Lead = "Un sobre abre " + RunState.PackSize + " cartas y te quedas con 1. Si es dorado, con 2.",
                Points = new[] {
                    ("singular", "Los de arriba son de una sola estrategia. Cuanto más lleves de una, más fácil es que salga su sobre: dirá «Va con tu mazo»."),
                    ("fist", "¿Todavía sin camino? Elige una estrategia que te guste y abre dos o tres sobres suyos: así empieza un combo."),
                    ("deck", "Los de abajo son los de siempre: ataques, defensa, magia, Poderes o cartas de tu clase."),
                    ("dice", "¿No está la que buscas? «Renovar todo» trae otros sobres."),
                } },
            new Lesson { Id = Upgrade, Room = true, Title = "Mejorar cartas", Icon = "forged", Ink = Green, Lead = "El Brujo mejora tus cartas a cambio de oro. La mejora dura toda la partida.",
                Points = new[] {
                    ("buff", "Suben los números de la carta: su daño, su escudo, el elemento que pone, lo que añade su Combo o su Furia. Si no pega ni cubre, casi siempre cuesta además 1 menos."),
                    ("coin", "Cada carta se mejora una vez, y cuanto más rara es, más cuesta. Mejora todas las que puedas pagar."),
                    ("singular", "Antes de pagar la ves como es ahora y como quedará. Empieza por las que juegas en cada combate."),
                } },
            new Lesson { Id = Fusion, Room = true, Title = "Fusionar cartas", Icon = "conjunction", Ink = Pink, Lead = "Eliges dos cartas de tu mazo y La Alquimista las convierte en una sola.",
                Points = new[] {
                    ("cards", "La carta nueva hace lo de las dos cada vez que la juegas. Es como jugar dos cartas con una."),
                    ("mana", "Cuesta el maná de la más cara de las dos, no la suma."),
                    ("exhaust", "Las dos originales desaparecen de tu mazo. No se puede deshacer."),
                    ("coin", "Cuesta oro. En cada piso puedes fusionar dos cartas y, aparte, dos reliquias."),
                } },
            new Lesson { Id = Event, Room = true, Title = "Los sucesos", Icon = "unknown", Ink = Violet, Lead = "Alguien te cuenta algo y tú decides. Cada opción dice antes lo que ganas y lo que pierdes.",
                Points = new[] {
                    ("dice", "Si una opción lleva un tanto por ciento, puede salir mal: ese es el riesgo que corres."),
                    ("spoil", "«Sigue la historia» quiere decir que lo que hagas volverá en otro suceso, a veces varios pisos después."),
                    ("exhaust", "Algunas piden vida, oro o una carta. Pon el ratón sobre una ficha para ver de qué carta o reliquia habla.|Algunas piden vida, oro o una carta. Toca una ficha para ver de qué carta o reliquia habla."),
                } },
            new Lesson { Id = Gacha, Room = true, Title = "El gachapón", Icon = "dice", Ink = Pink, Lead = "Pagas, giras la manivela y sale una cápsula con una reliquia al azar.",
                Points = new[] {
                    ("singular", "La tirada general es la más barata y trae de todo. Las de un tema cuestan algo más, pero 3 de cada 4 veces sale algo suyo."),
                    ("clover", "Cuanta más Suerte tengas, más fácil es que salga una rara. Las probabilidades de ahora se ven en la sala."),
                    ("coin", "Cada tirada sube el precio de todas las siguientes, también en los próximos pisos."),
                    ("void", "Si no la quieres puedes rechazarla, pero el oro no vuelve."),
                } },
            new Lesson { Id = Purge, Room = true, Title = "El altar de purga", Icon = "pyre", Ink = Coral, Lead = "Pagas por quemar una carta de tu mazo. No vuelve en toda la partida.",
                Points = new[] {
                    ("deck", "¿Para qué? Cada turno robas el mismo número de cartas: sin las flojas, te salen antes las buenas."),
                    ("attack_1", "Suele convenir empezar por los ataques y los escudos básicos con los que empezaste."),
                    ("coin", "Solo una carta por altar, y cada carta que quemas encarece la siguiente."),
                } },
            new Lesson { Id = Camp, Room = true, Title = "La hoguera", Icon = "heal", Ink = Coral, Lead = "Descansa junto al fuego y recupera el " + RunState.CampRest + " % de tu vida. Hay una en cada piso.",
                Points = new[] {
                    ("heal", "Solo da para un descanso, y lo que pase de tu vida máxima se pierde. Úsala cuando te falte bastante."),
                    ("combo", "¿Todavía no te hace falta? Elige «Más tarde»: el fuego te espera en el mapa hasta que venzas al jefe."),
                    ("lethal", "Buen momento para descansar: antes de una élite o del jefe del piso."),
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
        private const int PageW = 820, PageH = 612, PageY = 54, ListW = 262, PictureH = 226;
        private static readonly Rgba Cream = Colors.Cream, Dim = new Rgba(186, 176, 170), Body = new Rgba(232, 224, 208);
        private readonly GameContext game; private readonly IReadOnlyList<Lesson> pages; private readonly HeroKind hero; private readonly IReadOnlyList<CardDefinition> deck;
        private EventProp campfire; private int at; private float t, shown; private (float x, float y) mouse = (-1, -1); private bool pressed;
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
        public RectF Panel => Book ? new RectF(640 - (PageW + ListW) / 2, PageY, PageW + ListW, PageH) : new RectF(640 - PageW / 2, PageY, PageW, PageH);
        private RectF PageRect => new RectF(Panel.Right - PageW, Panel.Y, PageW, PageH);
        public RectF NextButton { get { var p = PageRect; return new RectF(p.CenterX - 130, p.Bottom - 66, 260, 44); } }
        /// <summary>The two lists of the book: the fight and the rooms.</summary>
        public RectF Tab(bool rooms) => new RectF(Panel.X + 22 + (rooms ? (ListW - 20) / 2 : 0), Panel.Y + 52, (ListW - 32) / 2, 42);
        /// <summary>The button of a page in the list of its own kind.</summary>
        public RectF ListRow(int i) => new RectF(Panel.X + 22, Panel.Y + 101 + pages.Take(i).Count(p => p.Room == pages[i].Room) * 45, ListW - 26, 44);
        public bool Listed(int i) => Book && pages[i].Room == Current.Room;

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
            if (Book) foreach (var rooms in new[] { false, true }) if (Tab(rooms).Contains(e.Pos)) { if (Current.Room != rooms) Turn(pages.ToList().FindIndex(p => p.Room == rooms)); return; }
            if (Book) for (var i = 0; i < pages.Count; i++) if (Listed(i) && ListRow(i).Contains(e.Pos)) { Turn(i); return; }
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
            if (!Book) { PixelUi.InkText(canvas, art, "Lo tienes siempre en", 13, Anchor.MidLeft, page.X + 40, next.CenterY - 9, Dim); PixelUi.InkText(canvas, art, "Pausa · Cómo se juega", 13, Anchor.MidLeft, page.X + 40, next.CenterY + 9, Dim); }
        }

        private void DrawList(Canvas canvas)
        {
            var art = game.Art; PixelUi.InkText(canvas, art, "Cómo se juega", 18, Anchor.Center, Panel.X + 10 + ListW / 2f, Panel.Y + 33, Cream, true, true);
            foreach (var rooms in new[] { false, true }) { var tab = Tab(rooms); var open = Current.Room == rooms; PixelUi.Button(canvas, art, tab, rooms ? "Salas" : "Combate", open ? "gold" : "bronze", open ? ButtonState.Hover : PixelUi.StateOf(tab, mouse, pressed), null, null, shown, 0f, 14); }
            for (var i = 0; i < pages.Count; i++)
            {
                if (!Listed(i)) continue;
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
        private CardShow Bonus => new CardShow { BonusDamage = HeroDefinition.ExpandedFor(hero).AttackBonus, BonusBlock = HeroDefinition.ExpandedFor(hero).Dexterity };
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
                case Guide.Route: DrawRoute(canvas, r); break;
                case Guide.Spoils:
                {
                    var three = Three(); for (var i = 0; i < 3; i++) if (i != 1) Card(canvas, three[i], cx - 230 + i * 156, cy + 6, 0.8f);
                    Glows.Draw(canvas, game.Art, cx - 74, cy, 130, Glows.Scaled(new Rgba(120, 90, 30), 0.8 + 0.2 * Math.Sin(t * 2.4))); Card(canvas, three[1], cx - 74, cy, 1f);
                    Arrow(canvas, cx + 176, cy, lesson.Ink); Big(canvas, "deck", cx + 262, cy - 20, 5); Label(canvas, "A tu mazo", cx + 262, cy + 42, lesson.Ink); PixelUi.InkText(canvas, game.Art, "una de las tres", 13, Anchor.Center, cx + 262, cy + 64, Body);
                    break;
                }
                case Guide.Treasure:
                    for (var i = 0; i < 3; i++)
                    {
                        var chroma = (ChromaKind)i; var x = cx + (i - 1) * 220; var ink = i == 0 ? Cream : i == 1 ? new Rgba(255, 208, 96) : new Rgba(150, 226, 255);
                        Glows.Draw(canvas, game.Art, x, cy - 20, 92, Glows.Scaled(ink, 0.30 + 0.06 * Math.Sin(t * 2.4 + i))); var s = game.Art.Relic(Shown.Name, chroma); canvas.Blit(s, (float)Math.Floor(x - s.W * 1.5f), (float)Math.Floor(cy - 24 - s.H * 1.5f), 3);
                        Label(canvas, i == 0 ? "Normal" : ChromaFx.Style(chroma).Name, x, cy + 50, ink); PixelUi.InkText(canvas, game.Art, i == 0 ? "hace lo que pone" : i == 1 ? "lo hace doble" : "lo hace triple", 13, Anchor.Center, x, cy + 72, Body);
                    }
                    break;
                case Guide.Shop:
                {
                    var cards = Three(); for (var i = 0; i < 3; i++) Card(canvas, cards[i], cx - 270 + i * 128, cy, 0.8f); Arrow(canvas, cx + 104, cy, lesson.Ink);
                    Glows.Draw(canvas, game.Art, cx + 220, cy, 110, Glows.Scaled(new Rgba(120, 90, 30), 0.8 + 0.2 * Math.Sin(t * 2.4))); Big(canvas, "deck", cx + 220, cy - 14, 5); Label(canvas, "directa a tu mazo", cx + 220, cy + 56, Cream);
                    break;
                }
                case Guide.Packs:
                    PackArt.Draw(canvas, game.Art, Roads.PackKey(game.Art, PackTheme.Medida, "veneno"), 150, cx - 250, cy, ChromaKind.None, t); Arrow(canvas, cx - 140, cy, lesson.Ink);
                    for (var i = 0; i < RunState.PackSize; i++) { var x = cx - 68 + i * 52; var up = i == 2; canvas.Fill(new RectF(x - 21, cy - 32 - (up ? 14 : 0), 42, 62), new Rgba(10, 8, 16)); canvas.Fill(new RectF(x - 19, cy - 30 - (up ? 14 : 0), 38, 58), up ? new Rgba(214, 164, 62) : new Rgba(72, 58, 92)); canvas.Fill(new RectF(x - 15, cy - 26 - (up ? 14 : 0), 30, 24), up ? new Rgba(96, 62, 24) : new Rgba(44, 36, 60)); }
                    Label(canvas, RunState.PackSize + " cartas", cx + 36, cy - 76, Cream); Label(canvas, "te quedas con 1", cx + 36, cy + 56, lesson.Ink);
                    Glows.Draw(canvas, game.Art, cx + 270, cy - 6, 70, Glows.Scaled(Roads.Color("veneno"), 0.4)); Label(canvas, "todas de", cx + 270, cy - 20, Cream); Label(canvas, StrategyContent.StrategyNames["veneno"], cx + 270, cy + 8, Roads.Color("veneno"));
                    break;
                case Guide.Upgrade:
                {
                    var card = Improvable(); var up = card.Upgrade(); Card(canvas, card, cx - 250, cy); Arrow(canvas, cx - 140, cy, lesson.Ink);
                    Glows.Draw(canvas, game.Art, cx - 28, cy, 130, Glows.Scaled(new Rgba(40, 110, 50), 0.8 + 0.2 * Math.Sin(t * 2.4))); Card(canvas, up, cx - 28, cy); var changes = Upgrades.Changes(card, game.Data);
                    for (var i = 0; i < changes.Count; i++) { var y = cy + (i - (changes.Count - 1) / 2f) * 40; Big(canvas, changes[i].icon, cx + 96, y, 2); PixelUi.InkText(canvas, game.Art, changes[i].text, 16, Anchor.MidLeft, cx + 120, y, changes[i].color, true, true); }
                    break;
                }
                case Guide.Event: DrawEvent(canvas, r); break;
                case Guide.Gacha: DrawGacha(canvas, r); break;
                case Guide.Purge:
                {
                    var weak = RunContent.StarterDeck(hero).First(c => c.IsAttack); Card(canvas, weak, cx - 210, cy); Arrow(canvas, cx - 90, cy, lesson.Ink);
                    Glows.Draw(canvas, game.Art, cx + 24, cy, 100, Glows.Scaled(new Rgba(150, 60, 20), 0.8 + 0.2 * Math.Sin(t * 5))); Big(canvas, "pyre", cx + 24, cy, 6); Arrow(canvas, cx + 130, cy, lesson.Ink);
                    Big(canvas, "deck", cx + 250, cy - 20, 5); Label(canvas, "Mazo más pequeño", cx + 250, cy + 42, lesson.Ink); PixelUi.InkText(canvas, game.Art, "lo bueno sale antes", 13, Anchor.Center, cx + 250, cy + 64, Body);
                    break;
                }
                case Guide.Camp:
                {
                    var id = hero == HeroKind.Mage ? "mage" : hero == HeroKind.Rogue ? "rogue" : "warrior"; var ground = cy + 62; var (row, column) = CampScene.SeatAt(id, 60 + t);
                    Glows.Draw(canvas, game.Art, cx - 60, ground - 40, 130, Glows.Scaled(new Rgba(150, 76, 24), 0.8 + 0.12 * Math.Sin(t * 7)));
                    canvas.Blit(new Sprite(game.Art.Texture("Heroes/" + id + "_rest"), column * 96, row * 96, 96, 96), cx - 270, ground - 188, 2); (campfire ??= new EventProp(game.Art, "fire")).Draw(canvas, cx - 50, ground, t, -1);
                    Arrow(canvas, cx + 80, cy, lesson.Ink); Big(canvas, "heal", cx + 220, cy - 20, 5); Label(canvas, "+" + RunState.CampRest + " % de vida", cx + 220, cy + 42, lesson.Ink); PixelUi.InkText(canvas, game.Art, "una vez por piso", 13, Anchor.Center, cx + 220, cy + 64, Body);
                    break;
                }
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

        /// <summary>The relic of the pictures: a common one.</summary>
        private static RelicDefinition Shown => RunContent.RelicById("r_vial") ?? RunContent.Relics[0];
        /// <summary>A card of the hero whose upgrade raises a number inside it, not only its damage.</summary>
        private CardDefinition Improvable() => deck.Concat(RunContent.StarterDeck(hero)).FirstOrDefault(c => !c.IsFusion && !c.Upgraded && c.Damage.Value > 0 && Upgrades.Changes(c, game.Data).Count is int n && n > 1 && n < 5) ?? RunContent.CardById(hero == HeroKind.Warrior ? "wr_tajo_brutal" : hero == HeroKind.Rogue ? "finta_base" : "chispa_ignea_base");
        /// <summary>Three cards of the hero, as a fight offers them.</summary>
        private CardDefinition[] Three() => new[] { 1, 3, 2 }.Select(rarity => RunContent.Cards.First(c => c.ClassId == RunContent.ClassOf(hero) && c.Rarity == rarity && c.IsAttack == (rarity != 2))).ToArray();

        /// <summary>A small floor: where she stands, the rooms she can reach, the ones that were left behind and the boss.</summary>
        private void DrawRoute(Canvas canvas, RectF r)
        {
            MapIcons icons; try { icons = roomIcons ?? (roomIcons = MapIcons.Load(game.Art)); } catch (Exception) { return; }
            float cx = r.CenterX, low = r.Bottom - 34, mid = r.CenterY + 2, top = r.Y + 34; var line = new Rgba(120, 104, 140); var lit = new Rgba(120, 206, 255);
            var rooms = new[] { ("Combat", cx - 60f, low, 1), ("Event", cx + 60f, low, 0), ("Elite", cx - 130f, mid, 2), ("Shop", cx, mid, 2), ("Treasure", cx + 130f, mid, 0), ("Boss", cx, top, 0) };
            void Road(int a, int b, bool open) { var (_, ax, ay, _) = rooms[a]; var (_, bx, by, _) = rooms[b]; for (var k = 4; k <= 16; k++) { var u = k / 20f; canvas.Fill(new RectF((float)Math.Floor(ax + (bx - ax) * u) - 2, (float)Math.Floor(ay + (by - ay) * u) - 2, 4, 4), open ? Glows.Scaled(lit, 0.6 + 0.4 * Math.Sin(t * 4 - k * 0.6)) : line); } }
            Road(0, 2, true); Road(0, 3, true); Road(1, 3, false); Road(1, 4, false); Road(2, 5, false); Road(3, 5, false); Road(4, 5, false);
            foreach (var (name, x, y, state) in rooms)
            {
                if (state == 2) Glows.Draw(canvas, game.Art, x, y, 44, Glows.Scaled(lit, 0.45 + 0.15 * Math.Sin(t * 4))); canvas.Fill(new RectF(x - 22, y - 22, 44, 44), new Rgba(12, 9, 18)); PixelUi.Frame2(canvas, new RectF(x - 22, y - 22, 44, 44), state == 2 ? lit : state == 1 ? new Rgba(255, 208, 96) : line);
                var s = icons.Icon(name); canvas.Blit(s, x - s.W, y - s.H, 2);
            }
            var marker = icons.Icon(MapIcons.Marker); canvas.Blit(marker, cx - 60 - marker.W, low - 50 - (float)Math.Floor(3 * Math.Sin(t * 4)), 2);
            Label(canvas, "Estás aquí", cx - 176, low, new Rgba(255, 208, 96)); Label(canvas, "Puedes ir a cualquiera", cx - 268, mid, lit); Label(canvas, "El jefe del piso", cx + 118, top, new Rgba(255, 140, 120));
        }
        private MapIcons roomIcons;

        /// <summary>Two choices of an event with what they give and take.</summary>
        private void DrawEvent(Canvas canvas, RectF r)
        {
            var art = game.Art; var good = new Rgba(140, 226, 140); var bad = new Rgba(255, 140, 120); var risk = new Rgba(255, 208, 96);
            var choices = new[] { ("Beber de la fuente", new[] { ("heal", "+20 vida", good), ("dice", "70 % de éxito", risk) }), ("Vender un recuerdo", new[] { ("coin", "+60 oro", good), ("heal", "−4 vida máx.", bad) }), ("Seguir la voz", new[] { ("spoil", "Sigue la historia", new Rgba(199, 170, 255)) }) };
            for (var i = 0; i < choices.Length; i++)
            {
                var box = new RectF(r.X + 70, r.Y + 20 + i * 64, r.W - 140, 54); var on = i == (int)(t / 1.6f) % 3; PixelUi.PixelBox(canvas, box, new Rgba(30, 22, 40, 240), on ? new Rgba(255, 208, 96) : new Rgba(110, 90, 130), new Rgba(48, 38, 60, 240));
                PixelUi.InkText(canvas, art, choices[i].Item1, 16, Anchor.MidLeft, box.X + 18, box.CenterY, Cream, true, true); var x = box.X + 270;
                foreach (var (icon, text, ink) in choices[i].Item2) { var s = art.Icon(icon); canvas.Blit(s, x, (float)Math.Floor(box.CenterY - s.H), 2); x += s.W * 2 + 6; PixelUi.InkText(canvas, art, text, 14, Anchor.MidLeft, x, box.CenterY, ink, true, true); x += PixelUi.InkTextWidth(art, text, 14) + 24; }
            }
        }

        private static string Share(double odds) => (odds * 100 < 1 ? (odds * 100).ToString("0.0", System.Globalization.CultureInfo.InvariantCulture).Replace('.', ',') : Math.Round(odds * 100).ToString()) + " %";
        /// <summary>The machine and what a normal pull gives with no luck, read from the rules.</summary>
        private void DrawGacha(Canvas canvas, RectF r)
        {
            var art = game.Art; var machine = art.Texture("Gacha/machine"); var glass = art.Texture("Gacha/glass"); var drop = art.Texture("Gacha/capsule");
            if (machine == null || drop == null) return;
            canvas.Blit(new Sprite(machine, 0, 0, 128, 186), r.X + 54, r.Y + 20); var small = art.Texture("Gacha/capsule_small");
            if (small != null) for (var k = 0; k < 24; k++) { var row = k / 6; canvas.Blit(new Sprite(small, k * 5 % 6 * 16, 0, 16, 16), r.X + 54 + 15 + k % 6 * 16 + (row % 2) * 3, r.Y + 20 + 96 - row * 13); }
            if (glass != null) canvas.Blit(new Sprite(glass, 0, 0, 128, 186), r.X + 54, r.Y + 20);
            var odds = RunState.PullOdds(PullKind.Normal, 0); var names = new[] { "Común", "Poco común", "Rara", "Épica", "Legendaria" };
            for (var i = 0; i < 5; i++)
            {
                var x = r.X + 260 + i * 104; var y = r.Y + 92; if (i == 4) Glows.Draw(canvas, art, x, y, 56, Glows.Scaled(CardWidget.RarityColor(5), 0.4 + 0.1 * Math.Sin(t * 3)));
                canvas.Blit(new Sprite(drop, i * 22, 0, 22, 22), x - 22, y - 22, 2); PixelUi.InkText(canvas, art, names[i], 13, Anchor.Center, x, y + 42, CardWidget.RarityColor(i + 1), true); PixelUi.InkText(canvas, art, Share(odds[i + 1]), 16, Anchor.Center, x, y + 64, Cream, true, true);
            }
            Label(canvas, "Lo que puede salir", r.X + 468, r.Y + 34, Dim);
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
            Looks.Hero(canvas, art, HeroDefinition.ExpandedFor(hero).Name, 192, t, r.X + 210, ground + 18, shadow: true);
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
