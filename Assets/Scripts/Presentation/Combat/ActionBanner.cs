using System;
using System.Collections.Generic;
using LastWish.Domain;

namespace LastWish.Presentation
{
    /// <summary>ui/action_banner.py: one banner per acting enemy ("Caballero Hueco usa Danza de Espadas — 2 golpes · …").</summary>
    public sealed class ActionBanners
    {
        public const float FadeIn = 0.12f, Hold = 2.1f, FadeOut = 0.25f;
        /// <summary>Between the hero and the enemies, under the top bar: over nobody, never under the hand.</summary>
        public const int Width = 292, CenterX = 505, MaxShown = 2;
        private static readonly Dictionary<string, string> PileName = new Dictionary<string, string> { ["draw"] = "tu pila de robo", ["discard"] = "tu descarte", ["hand"] = "tu mano" };
        private static readonly Dictionary<IntentKind, string> Generic = new Dictionary<IntentKind, string>
        { [IntentKind.Attack] = "ataca", [IntentKind.Block] = "se defiende", [IntentKind.Buff] = "se fortalece", [IntentKind.Debuff] = "te debilita", [IntentKind.Unknown] = "actúa",
          [IntentKind.Summon] = "invoca", [IntentKind.Stun] = "está aturdido" };

        public sealed class Banner
        {
            public string Icon, Title, Detail; public float Delay, Age, Hold = ActionBanners.Hold;
            /// <summary>Tied to a moment of the enemies' turn: it never waits for the others.</summary>
            public bool Timed;
            public float Alpha
            {
                get
                {
                    var t = Age - Delay;
                    if (t < 0) return 0f;
                    if (t < FadeIn) return t / FadeIn;
                    if (t < FadeIn + Hold) return 1f;
                    return Math.Max(0f, 1f - (t - FadeIn - Hold) / FadeOut);
                }
            }
            public bool Done => Age - Delay >= FadeIn + Hold + FadeOut;
        }

        private static string Plural(string word, int n) => n == 1 || word.EndsWith("s") ? word : word + "s";
        private static string NameOf(Glossary g, StatusKind k) => g.StatusName.TryGetValue(k, out var n) ? n : k.ToString();

        /// <summary>describe_action: (icon, title, detail) for what one enemy just did.</summary>
        public static (string icon, string title, string detail) Describe(Glossary g, string enemyName, EnemyIntent intent, EnemyAction action)
        {
            var move = intent.Name;
            var title = !string.IsNullOrEmpty(move) ? enemyName + " usa " + move : enemyName + " " + (Generic.TryGetValue(intent.Kind, out var v) ? v : "actúa");
            var parts = new List<string>();
            if (intent.Kind == IntentKind.Attack && action.Hits.Count > 0)
            {
                var n = action.Hits.Count; Big lost = 0; foreach (var h in action.Hits) lost += h;
                var hits = n + " " + (n == 1 ? "golpe" : "golpes");
                parts.Add(lost == 0 ? hits + " · ¡todo bloqueado!" : hits + " · pierdes " + lost + " de vida");
            }
            else if (intent.Kind == IntentKind.Block && intent.Value > 0) parts.Add("gana " + intent.Value + " de escudo");
            if (intent.Block > 0) parts.Add("gana " + intent.Block + " de escudo");
            if (intent.Buffs != null) foreach (var b in intent.Buffs) parts.Add(b.Kind == StatusKind.Buried ? "se mete bajo el suelo" : "gana " + b.Amount + " de " + NameOf(g, b.Kind));
            foreach (var d in action.Debuffs) parts.Add("te aplica " + d.Amount + " de " + NameOf(g, d.Kind));
            foreach (var c in action.Cards)
            {
                var label = Plural(CombatState.StatusCard(c.Id)?.Name ?? c.Id, c.Count);
                parts.Add("mete " + c.Count + " " + label + " en " + (PileName.TryGetValue(c.Pile, out var p) ? p : c.Pile));
            }
            if (intent.AllyBlock > 0) parts.Add("da " + intent.AllyBlock + " de escudo a su compañero");
            if (intent.AllyBuffs != null) foreach (var b in intent.AllyBuffs) parts.Add("da " + b.Amount + " de " + NameOf(g, b.Kind) + " a sus aliados");
            if (action.Healed > 0) parts.Add(action.Rewound > 0 ? "rebobina el tiempo: recupera " + action.Healed + " de vida" : "recupera " + action.Healed + " de vida");
            if (action.Fled) parts.Add("¡se escapa con tu oro!");
            else if (action.Exploded) parts.Add("¡explota y muere!");
            if (action.Stunned) parts.Add("pierde su turno");
            if (action.StrengthStolen > 0) parts.Add("te roba " + action.StrengthStolen + " de Fuerza");
            if (action.StrengthGained > 0) parts.Add("no tenías Fuerza: gana " + action.StrengthGained);
            if (action.BlockStolen > 0) parts.Add("te arranca " + action.BlockStolen + " de escudo");
            if (action.Cleansed > 0) parts.Add("se libra de " + action.Cleansed + " acumulaciones");
            foreach (var card in action.Swallowed) parts.Add("se traga " + card);
            if (action.Split) parts.Add("se divide en dos");
            if (action.Revived != null) parts.Add("¡desentierra a su hermana!");
            else if (action.Summoned.Count > 0) parts.Add("invoca " + action.Summoned.Count + " " + (action.Summoned.Count == 1 ? "esbirro" : "esbirros"));
            if (action.SummonBlocked) parts.Add("no cabe nadie más");
            if (action.DebuffsReturned > 0) parts.Add("te devuelve sus perjuicios");
            if (action.Devoured != null) parts.Add("sacrifica a un esbirro y gana " + action.DevouredStrength + " de Fuerza");
            if (action.RitualStrength > 0) parts.Add("su Rito le da " + action.RitualStrength + " de Fuerza");
            if (action.Regenerated > 0) parts.Add("cicatriza " + action.Regenerated + " de vida");
            if (action.Pierced > 0) parts.Add("atraviesa tu escudo (" + action.Pierced + ")");
            if (action.RageSpent > 0) parts.Add(intent.Extras.Forbid > 0 ? "gasta los " + action.RageSpent + " de Fuerza del Veto" : "descarga " + action.RageSpent + " de Fuerza de su Cólera");
            if (action.GoldStolen > 0) parts.Add("te roba " + action.GoldStolen + " de oro");
            if (action.Forbidden.HasValue) parts.Add(action.Forbidden == StatusKind.BanSkills ? "prohíbe tus Habilidades" : "prohíbe tus Ataques");
            if (action.SelfHarm > 0) parts.Add("él pierde " + action.SelfHarm + " de vida");
            if (action.WickBurned > 0) parts.Add("su llama le quema " + action.WickBurned + " de vida" + (action.WickStrength > 0 ? " y le da " + action.WickStrength + " de Fuerza" : ""));
            if (action.SpiteStrength > 0) parts.Add("nadie la ha tocado: gana " + action.SpiteStrength + " de Fuerza");
            if (action.QuirkStrength > 0) parts.Add("jugaste un número par de cartas: gana " + action.QuirkStrength + " de Fuerza");
            if (action.PryBlock > 0) parts.Add("mira tu mano: gana " + action.PryBlock + " de escudo");
            if (action.RiddleStrength > 0) parts.Add("nadie ha resuelto su acertijo: gana " + action.RiddleStrength + " de Fuerza");
            if (action.Eaten > 0) parts.Add("se come " + action.Eaten + (action.Eaten == 1 ? " estado" : " estados") + " y gana " + action.EatenStrength + " de Fuerza");
            if (action.TollPaid > 0) parts.Add("cobra " + action.TollPaid + " de oro y pega la mitad");
            if (action.GiftStrength > 0) parts.Add("te da " + action.GiftStrength + " de Fuerza");
            if (action.GiftHeal > 0) parts.Add("te cura " + action.GiftHeal + " de vida");
            if (action.GiftGold > 0) parts.Add("te da " + action.GiftGold + " de oro");
            if (action.Spat > 0) parts.Add("escupe " + action.Spat + (action.Spat == 1 ? " carta" : " cartas") + " a tu descarte");
            if (action.Dazzled) parts.Add("su Linterna te deja con 1 de maná menos");
            if (action.InertiaGained > 0) parts.Add("te alcanza: gana " + action.InertiaGained + " de Inercia");
            if (action.InertiaLost) parts.Add("lo paras en seco: pierde su Inercia");
            if (action.WoundUp != null) parts.Add("da cuerda al Relojero");
            if (action.Armed != null) parts.Add("refuerza el arma del Herrero");
            return (Tooltip.IntentIcon(intent), title, string.Join(" · ", parts));
        }

        private static readonly Rgba TitleInk = new Rgba(246, 220, 150);
        public readonly int Top;
        private readonly List<Banner> items = new List<Banner>();
        public ActionBanners(int top = 78) { Top = top; }
        public IReadOnlyList<Banner> Active => items;
        public void Clear() => items.Clear();
        /// <summary>The same words are never up twice: a rule that is already waiting or on show is not repeated.</summary>
        public void Add(string icon, string title, string detail = "", float delay = 0f, float hold = Hold, bool timed = false)
        {
            if (!timed) foreach (var b in items) if (b.Title == title && b.Detail == (detail ?? "")) return;
            items.Add(new Banner { Icon = icon, Title = title, Detail = detail ?? "", Delay = delay, Hold = hold, Timed = timed });
        }

        public void Update(float dt)
        {
            var shown = 0;
            foreach (var b in items)
            {
                if (b.Age + dt >= b.Delay && !b.Timed && shown >= MaxShown) { b.Age = Math.Min(b.Age + dt, b.Delay - 0.001f); continue; }   // two at a time
                b.Age += dt; if (b.Age >= b.Delay) shown++;
            }
            items.RemoveAll(b => b.Done);
        }

        public void Draw(Canvas canvas, Art art, Glossary g)
        {
            var y = Top; const int cx = CenterX;
            var titleFont = art.Fonts.Get(16); var detailFont = art.Fonts.Get(13);
            foreach (var b in items)
            {
                var a = b.Alpha;
                if (a <= 0) continue;
                var hasIcon = art.HasIcon(b.Icon);
                var icon = hasIcon ? art.Icon(b.Icon) : default;
                var iconW = hasIcon ? icon.W * 2 + 6 : 0;
                var textMax = Width - iconW - 24;
                var titles = RichText.Lines(g, b.Title, titleFont, textMax, TitleInk);
                RichLine[] details = b.Detail.Length > 0 ? RichText.Lines(g, b.Detail, detailFont, textMax, new Rgba(230, 224, 212), true) : Array.Empty<RichLine>();
                var shownLines = Math.Min(6, details.Length);
                var textW = 0; foreach (var line in titles) textW = Math.Max(textW, line.Width);
                for (var k = 0; k < shownLines; k++) textW = Math.Max(textW, details[k].Width);
                var w = Math.Min(Width, Math.Max(180, textW + iconW + 24));
                var lineH = detailFont.LineSize;
                var titleH = titleFont.LineSize * titles.Length; var h = shownLines > 0 ? titleH + 17 + lineH * shownLines : titleH + 19;
                var slide = (int)((1 - Math.Min(1.0, a * 1.2)) * -10);
                var panel = new IRect(cx - w / 2, y + slide, w, h);
                canvas.PushAlpha(a);
                canvas.Rect(panel, new Rgba(12, 8, 20, 215), 0, 6);
                canvas.Rect(panel, new Rgba(150, 110, 70), 1, 6);
                var x = panel.X + 12;
                if (hasIcon)
                {
                    var ih = icon.H * 2;
                    canvas.Blit(icon, x - 2, panel.Y + h / 2 - ih / 2, 2);
                    x += icon.W * 2 + 6;
                }
                for (var k = 0; k < titles.Length; k++) foreach (var (text, _, rx) in titles[k].Runs) titleFont.Draw(canvas, text, x + rx, panel.Y + (shownLines > 0 ? 5 : 9) + k * titleFont.LineSize, TitleInk);
                for (var k = 0; k < shownLines; k++) details[k].Draw(canvas, x, panel.Y + 7 + titleH + k * lineH);
                canvas.PopAlpha();
                y += h + 6;
            }
        }
    }
}
