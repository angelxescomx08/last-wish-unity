using System;
using System.Collections.Generic;
using System.Linq;
using LastWish.Domain;

namespace LastWish.Presentation
{
    /// <summary>
    /// An event. Above, the story happens (<see cref="EventTheatre"/>: the place, she, whoever is there, the thing, what they say and what her choice does); below, on the left it is told, written as it is read,
    /// and on the right there is a card per choice, whose costs, rewards and risk are pixel chips with icons. After a choice, what happened and what changed.
    /// All payments and outcomes belong to the domain session; this screen only reads it. A card to choose or to win is asked for when the event is over (<see cref="DeckChoice"/>).
    /// </summary>
    public sealed class EventScene : Scene
    {
        // ------------------------------------------------------------------ layout
        public const int StoryX = 36, StoryW = 612, ColX = 664, ColW = 580, StatusX = 16, StatusY = 62, StatusW = 300;
        /// <summary>The band of the panels: they start under the feet of whoever is on the stage and, when there is a lot to say, a little higher.</summary>
        public const int AreaTop = 300, RestTop = 384, AreaBottom = 694, StoryMinH = 150;
        public const int CardH = 76, CompactH = 46, Gap = 8, ChipH = 24, ChipGap = 8, BodyLine = 28, SmallLine = 22, BodySize = 20, TitleX = 788;
        private const int TitleMaxW = 660, ContinueW = 248, ContinueH = 48;
        private const float AppearT = 0.32f, StaggerT = 0.07f, Letters = 95f;

        private static readonly Rgba Ink = Colors.Ink, Cream = Colors.Cream, Dim = new Rgba(186, 176, 160), Faint = new Rgba(132, 124, 116),
            Gilt = new Rgba(255, 214, 120), Violet = new Rgba(170, 100, 255), Lilac = new Rgba(222, 200, 255),
            Gain = new Rgba(120, 226, 116), Loss = new Rgba(255, 112, 96), Risk = new Rgba(244, 188, 76), Story = new Rgba(190, 140, 255),
            Upgrade = new Rgba(108, 182, 255), Purge = new Rgba(255, 150, 70), Short = new Rgba(255, 140, 118);
        private static readonly string[] RarityNames = { "común", "poco común", "raro", "épico", "legendario" };

        /// <summary>A cost, reward, risk or story tag: icon (Art.Icon name, may be null), text and colour.</summary>
        public struct Chip
        {
            public string Icon, Text; public Rgba Color;
            /// <summary>What hovering the chip shows: a card (and its upgrade) or a relic.</summary>
            public CardDefinition Card, After; public RelicDefinition Relic;
            public Chip(string icon, string text, Rgba color) { Icon = icon; Text = text; Color = color; Card = null; After = null; Relic = null; }
            public bool HasPreview => Card != null || Relic != null;
        }

        /// <summary>A text piece in a chip row: a chip or a plain label ("Si falla:").</summary>
        public struct Piece
        {
            public Chip Chip; public bool Label; public RectF Rect;
        }

        /// <summary>One choice card: where it is, what it says and what it costs, gives and risks.</summary>
        public sealed class ChoiceView
        {
            public int Index; public RectF Rect; public bool Compact, Blocked; public string Label, Reason = "";
            public Chip? Cost; public List<Piece> Pieces = new List<Piece>(); public List<string> Note = new List<string>();
            public RectF LabelRect, CostRect, ReasonRect; public float NoteY;
        }

        /// <summary>What the screen shows for the current state of the session (tests: every box fits).</summary>
        public sealed class EventLayout
        {
            public string Title; public int TitleSize; public RectF TitleRect; public string Ribbon;
            public RectF Story; public List<string> Previous = new List<string>(), Body = new List<string>();
            public List<ChoiceView> Choices = new List<ChoiceView>();
            public bool Result; public RectF ResultPanel, GainsPanel; public string ResultTitle = ""; public int ResultTitleSize = 20; public Chip? Outcome;
            public List<string> ResultLines = new List<string>(); public List<Piece> ResultPieces = new List<Piece>(); public RectF Continue;
            public float ResultHeaderH, ResultTextY;
            public float ContentBottom;
        }

        private readonly RunState run;
        private readonly BurstParticles fx;
        private int selected, hovered = -1, shakeIndex = -1;
        private float time, appear, shake, feedbackT;
        private string feedback = "";
        private string previous = "";
        private (Big gold, Big hp, Big maxHp, int luck) before;
        private float told;
        private (float x, float y) mouse = (-1, -1);
        private EventLayout layout; private string layoutKey;
        public EventSession Session { get; }
        public EventTheatre Stage { get; }
        public bool Cleared { get; set; }
        /// <summary>The whole text is on the screen.</summary>
        public bool Told => told * Letters >= TextLength;
        private int TextLength { get { var lay = Layout(); return (lay.Result ? lay.ResultLines : lay.Body).Sum(l => l.Length); } }

        public EventScene(GameContext game, RunState run, string roomId) : base(game)
        {
            this.run = run; Session = run.OpenEvent(roomId);
            var seed = (int)(Hash(Session.Definition.Id) & 0x7fffffff);
            fx = new BurstParticles(300, seed); Stage = new EventTheatre(game, run, Session.Definition);
            before = Snapshot(); if (!Session.Completed) Stage.Say(Session.Stage.Line);
            selected = FirstOpen();
        }

        /// <summary>The first choice the hero can take (the focus starts there; leaving is always possible).</summary>
        private int FirstOpen()
        {
            if (Session.Completed) return 0;
            for (var i = 0; i < Session.Stage.Choices.Count; i++) if (Session.BlockReason(i).Length == 0) return i;
            return 0;
        }

        private static uint Hash(string s) { var h = 2166136261u; foreach (var ch in s) { h ^= ch; h *= 16777619u; } return h; }
        private (Big, Big, Big, int) Snapshot() => (run.Gold, run.Hp, run.MaxHp, run.Luck);
        private static float Clamp01(float t) => t < 0 ? 0 : t > 1 ? 1 : t;
        private static float Smooth(float t) { t = Clamp01(t); return t * t * (3 - 2 * t); }

        // ------------------------------------------------------------------ input
        public override void HandleEvent(in InputEvent e)
        {
            if (e.Type == EventType.MouseMove) mouse = (e.X, e.Y);
            if (Cleared || e.Repeat) return;
            var lay = Layout();
            var (ex, ey) = (e.X, e.Y); if (!Told && e.IsLeftDown && !lay.Choices.Any(c => c.Rect.Contains(ex, ey)) && !(Session.Completed && lay.Continue.Contains(e.X, e.Y))) { told = 1000; Stage.Hurry(); return; }   // it is all told at once
            if (Session.Completed)
            {
                if (e.Type == EventType.MouseMove) { var over = lay.Continue.Contains(e.X, e.Y) ? 0 : -1; if (over != hovered && over >= 0) Sound.PlayNav(); hovered = over; }
                if (e.IsConfirmKey || e.IsLeftDown && lay.Continue.Contains(e.X, e.Y)) { Sound.PlayConfirm(); Cleared = true; }
                return;
            }
            var count = Session.Stage.Choices.Count;
            if (e.Type == EventType.MouseMove)
            {
                var over = -1;
                foreach (var c in lay.Choices) if (c.Rect.Contains(e.X, e.Y)) over = c.Index;
                if (over >= 0 && over != hovered) { Sound.PlayNav(); selected = over; }
                hovered = over;
                return;
            }
            if (e.IsKey(Key.Down) || e.IsKey(Key.Tab)) { selected = (selected + 1) % count; Sound.PlayNav(); }
            else if (e.IsKey(Key.Up)) { selected = (selected + count - 1) % count; Sound.PlayNav(); }
            else if (e.Type == EventType.KeyDown && e.Digit >= 1 && e.Digit <= count) Choose(e.Digit - 1);
            else if (e.IsConfirmKey) Choose(selected);
            else if (e.IsLeftDown)
                foreach (var c in lay.Choices) if (c.Rect.Contains(e.X, e.Y)) { Choose(c.Index); break; }
        }

        /// <summary>On a phone the first tap points at the choice (and shows its cards); there is no way back from the second.</summary>
        public override bool Slides(float x, float y) => false;
        public override string TapKey(float x, float y)
        {
            var lay = Layout(); if (Session.Completed) return null; foreach (var p in lay.Choices.SelectMany(c => c.Pieces)) if (!p.Label && p.Chip.HasPreview && p.Rect.Contains(x, y)) return "piece:" + p.Rect.X + "/" + p.Rect.Y;
            foreach (var c in lay.Choices) if (c.Rect.Contains(x, y)) return "choice:" + c.Index; return null;
        }

        private void Choose(int index)
        {
            if (index < 0 || index >= Session.Stage.Choices.Count) return;
            var blocked = Session.BlockReason(index);
            if (blocked.Length > 0)
            {
                feedback = ReasonText(Session.Stage.Choices[index], blocked); feedbackT = 2.2f; shakeIndex = index; shake = 1f; selected = index;
                Sound.PlayError(); return;
            }
            var card = Layout().Choices.FirstOrDefault(c => c.Index == index)?.Rect ?? new RectF(ColX, AreaTop, ColW, CardH);
            before = Snapshot(); if (!Session.Choose(index)) return;
            if (Session.LastChoice.IsExit) Sound.PlayConfirm(); else if (Session.LastSucceeded) Sound.PlayReward(); else Sound.PlayError();
            fx.Burst(card.X + 30, card.Y + 22, 18, new[] { Rgba.White, Lilac, Violet }, (60f, 220f), null, (0.3f, 0.6f), (1.5f, 3f), ParticleStyle.Spark, 3f);
            previous = Session.Completed ? "" : Session.Message; Stage.Play(Session.LastChoice, Session.LastEffect, Session.LastSucceeded, Session.Completed, Session.Given);
            selected = FirstOpen(); hovered = -1; appear = 0; told = 0; layoutKey = null;
            if (Session.Completed) Celebrate(); else Stage.Next(Session.Stage.Line);
        }

        /// <summary>Sparks on the result panel in the colours of what changed.</summary>
        private void Celebrate()
        {
            var lay = Layout(); var p = lay.ResultPanel;
            var palette = new List<Rgba> { Rgba.White };
            if (run.Gold > before.gold) palette.Add(Gilt);
            if (run.Hp > before.hp || run.MaxHp > before.maxHp || run.Luck > before.luck) palette.Add(Gain);
            if (run.Hp < before.hp) palette.Add(Loss);
            if (palette.Count == 1) palette.Add(Lilac);
            fx.Burst(p.CenterX, p.Y + 30, 34, palette.ToArray(), (90f, 320f), ((float)Math.PI * 1.05f, (float)Math.PI * 1.95f), (0.4f, 0.9f), (2f, 3.5f), ParticleStyle.Square, 2.2f, 220f);
        }

        // ------------------------------------------------------------------ simulation
        public override void Closed() => Stage.Release();
        public override void Update(float dt)
        {
            dt = Math.Min(0.1f, Math.Max(0f, dt));
            time += dt; appear += dt; if (Stage.Arrived || Session.StageIndex > 0) told += dt;
            shake = Math.Max(0f, shake - dt * 3f); feedbackT = Math.Max(0f, feedbackT - dt); Stage.Update(dt);
            fx.Update(dt);
        }

        // ------------------------------------------------------------------ texts and chips
        private string RarityText => (Session.Definition.Deep ? "Suceso del infinito  ·  " : "Suceso ") + RarityNames[Math.Max(1, Math.Min(5, Session.Definition.Rarity)) - 1];

        private static RelicDefinition RelicDef(string id) => RunContent.RelicById(id) ?? RunContent.RelicByTag(id);
        private static string RelicName(string id) => RelicDef(id)?.Name ?? "una reliquia";

        /// <summary>What an effect gives or takes, as chips (gold, life, max life, luck, cards, relics).</summary>
        public List<Chip> EffectChips(EventEffect e)
        {
            var list = new List<Chip>();
            if (e == null) return list;
            if (e.Gold > 0) list.Add(new Chip("coin", "+" + e.Gold + " oro", Gain));
            if (e.Heal > 0) list.Add(new Chip("heal", "+" + e.Heal + " vida", Gain));
            if (e.MaxHp > 0) list.Add(new Chip("heal", "+" + e.MaxHp + " vida máx.", Gain));
            if (e.Luck > 0) list.Add(new Chip("clover", "+" + e.Luck + " suerte", Gain));
            if (e.Strength > 0) list.Add(new Chip("strength", "+" + e.Strength + " de Fuerza para siempre", Gain));
            if (e.Dexterity > 0) list.Add(new Chip("block", "+" + e.Dexterity + " de Destreza para siempre", Gain));
            if (e.Damage > 0) list.Add(new Chip("fury", "hasta −" + e.Damage + " vida", Loss));
            if (e.UpgradeAll) list.Add(new Chip("buff", "Mejora todo tu mazo", Upgrade));
            if (e.Upgrade) list.Add(new Chip("buff", "Mejora la carta que elijas", Upgrade));
            if (e.Gild) list.Add(new Chip("buff", "Dora la carta que elijas", Gilt));
            if (e.Copy) list.Add(new Chip("draw", "Copia la carta que elijas", Gain));
            if (e.Remove) list.Add(new Chip("exhaust", "Pierdes la carta que elijas", Purge));
            if (e.Card > 0) list.Add(new Chip("draw", OfferText(e.Card), CardWidget.RarityColor(Math.Max(2, e.Card))));
            if (e.Wounds > 0) list.Add(new Chip("fury", e.Wounds == 1 ? "1 Herida en tu mazo" : e.Wounds + " Heridas en tu mazo", Loss));
            if (e.Gift > 0) list.Add(new Chip("bag", GiftText(e.Gift), Gilt));
            if (e.Relic.Length > 0) list.Add(new Chip("bag", "Reliquia: " + RelicName(e.Relic), Gilt) { Relic = RelicDef(e.Relic) });
            return list;
        }

        private static readonly string[] AtLeast = { "", "1 de 3 cartas", "1 de 3 cartas poco comunes o mejores", "1 de 3 cartas raras o mejores", "1 de 3 cartas épicas o mejores", "1 de 3 cartas legendarias" };
        private static readonly string[] GiftLeast = { "", "", " poco común o mejor", " rara o mejor", " épica o mejor", " legendaria" };
        public static string GiftText(int stars) => "Una reliquia al azar" + GiftLeast[Math.Max(1, Math.Min(5, stars))];
        public static string OfferText(int stars) => "Elige " + AtLeast[Math.Max(1, Math.Min(5, stars))];

        /// <summary>The price of a choice (at most one per choice in the catalogue).</summary>
        public static Chip? CostChip(EventChoice c)
        {
            if (c.GoldCost > 0) return new Chip("coin", "−" + c.GoldCost + " oro", Loss);
            if (c.HpCost > 0) return new Chip("fury", "−" + c.HpCost + " vida", Loss);
            if (c.MaxHpCost > 0) return new Chip("fury", "−" + c.MaxHpCost + " vida máx.", Loss);
            return null;
        }

        private static Chip? StoryChip(EventChoice c)
        {
            if (c.NextStage >= 0) return new Chip("combo", "Continúa", Story);
            if (c.NextEventId.Length > 0 || c.SetFlag.Length > 0) return new Chip("spoil", "Sigue la historia", Story);
            return null;
        }

        private string ReasonText(EventChoice c, string reason)
        {
            if (c.GoldCost > run.Gold) return "Te faltan " + (c.GoldCost - run.Gold) + " de oro.";
            return reason;
        }

        // ------------------------------------------------------------------ layout
        private RectF Text(Canvas canvas, string text, int size, Anchor anchor, float x, float y, Rgba color, bool shadow = false, bool bold = false)
        {
            if (string.IsNullOrEmpty(text)) return new RectF(x, y, 0, 0);
            var font = bold ? Fonts.Bold(size) : Fonts.Get(size); var k = font.Scale;
            var r = Txt.Place(font.Width(text) + 2 * k, font.Height + 2 * k, anchor, x, y);
            float ox = (float)Math.Floor(r.X) + k, oy = (float)Math.Floor(r.Y) + k;
            if (shadow) foreach (var dx in new[] { -1, 0, 1 }) font.Draw(canvas, text, ox + dx * k, oy + 2 * k, Ink);
            foreach (var (dx, dy) in Ring) font.Draw(canvas, text, ox + dx * k, oy + dy * k, Ink);
            font.Draw(canvas, text, ox, oy, color);
            return r;
        }

        private static readonly (int dx, int dy)[] Ring = { (-1, -1), (0, -1), (1, -1), (-1, 0), (1, 0), (-1, 1), (0, 1), (1, 1) };

        public int TextWidth(string text, int size, bool bold = false) { var f = bold ? Fonts.Bold(size) : Fonts.Get(size); return f.Width(text) + 2 * f.Scale; }
        private int TextHeight(int size, bool bold = false) { var f = bold ? Fonts.Bold(size) : Fonts.Get(size); return f.Height + 2 * f.Scale; }
        public int ChipWidth(Chip c) => TextWidth(c.Text, 13) + 16 + (c.Icon != null && Art.Icon(c.Icon).Valid ? Art.Icon(c.Icon).W + 4 : 0);

        /// <summary>Flow chips (and labels) left to right in rows of <paramref name="width"/>; returns the rows used.</summary>
        private int Flow(List<Piece> pieces, float x, float y, float width)
        {
            if (pieces.Count == 0) return 0;
            float cx = x; var rows = 1;
            for (var i = 0; i < pieces.Count; i++)
            {
                var p = pieces[i];
                var w = p.Label ? TextWidth(p.Chip.Text, 13) : ChipWidth(p.Chip);
                if (cx > x && cx + w > x + width) { cx = x; y += ChipH + 6; rows++; }
                p.Rect = new RectF(cx, y, Math.Min(w, width), ChipH);
                pieces[i] = p;
                cx += w + ChipGap;
            }
            return rows;
        }

        /// <summary>The layout of the current state (cached until the stage, the outcome or the hero's numbers change).</summary>
        public EventLayout Layout()
        {
            var key = Session.StageIndex + "|" + Session.Completed + "|" + run.Gold + "|" + run.Hp + "|" + run.MaxHp + "|" + run.Deck.Count + "|" + run.OwnedRelics.Count;
            if (layout != null && key == layoutKey) return layout;
            layoutKey = key;
            var def = Session.Definition; var lay = new EventLayout();
            // title band
            lay.TitleSize = TextWidth(def.Name, 30, true) <= TitleMaxW ? 30 : 20;
            lay.Title = TextFit.Fit(Fonts.Bold(lay.TitleSize), def.Name, TitleMaxW);
            lay.TitleRect = Txt.Place(TextWidth(lay.Title, lay.TitleSize, true), TextHeight(lay.TitleSize, true), Anchor.Center, TitleX, 30);
            lay.Ribbon = RarityText + "  ·  Piso " + Session.Floor + (def.Stages.Count > 1 ? "  ·  Parte " + (Session.StageIndex + 1) + " de " + def.Stages.Count : "") + (def.RequiredFlag.Length > 0 ? "  ·  Capítulo " + EventStories.Chapter(def.Id) : "");
            Place(lay, RestTop); var over = lay.ContentBottom - AreaBottom; if (over <= 0) return layout = lay;
            var kept = (lay.Title, lay.TitleSize, lay.TitleRect, lay.Ribbon); lay = new EventLayout(); (lay.Title, lay.TitleSize, lay.TitleRect, lay.Ribbon) = kept; Place(lay, Math.Max(AreaTop, RestTop - (float)Math.Ceiling(over / 2) * 2)); return layout = lay;
        }

        /// <summary>Lay the column out from <paramref name="top"/> (story and choices, or the result).</summary>
        private void Place(EventLayout lay, float top)
        {
            var inner = StoryW - 48;
            float y = top;
            if (!Session.Completed)
            {
                // story panel: what the previous step settled (multi-stage events), a rule, then the story
                if (previous.Length > 0) lay.Previous = TextFit.Wrap(Fonts.Get(13), previous, inner - 28);
                lay.Body = TextFit.Wrap(Fonts.Get(BodySize), Session.Stage.Body, inner);
                var h = 22 + lay.Body.Count * BodyLine + 22;
                if (lay.Previous.Count > 0) h += lay.Previous.Count * SmallLine + 16;
                lay.Story = new RectF(StoryX, y, StoryW, Math.Max(StoryMinH, h));
                for (var i = 0; i < Session.Stage.Choices.Count; i++)
                {
                    var view = BuildChoice(i, y);
                    lay.Choices.Add(view);
                    y = view.Rect.Bottom + Gap;
                }
                lay.ContentBottom = Math.Max(lay.Story.Bottom, y - Gap); lay.Story.H = lay.ContentBottom - lay.Story.Y;   // both columns end together
            }
            else
            {
                BuildResult(lay, top);
                lay.ContentBottom = Math.Max(lay.ResultPanel.Bottom, lay.Continue.Bottom);
            }
        }

        private ChoiceView BuildChoice(int i, float y)
        {
            var c = Session.Stage.Choices[i]; var reason = Session.BlockReason(i);
            var v = new ChoiceView { Index = i, Label = c.Label, Blocked = reason.Length > 0, Reason = reason.Length > 0 ? ReasonText(c, reason) : "", Cost = CostChip(c) };
            var gains = EffectChips(c.Success); var story = StoryChip(c);
            if (story.HasValue) gains.Add(story.Value);
            v.Compact = c.IsExit && gains.Count == 0 && !v.Cost.HasValue && c.SuccessPercent == 100;
            var x = ColX + 52; var width = ColW - 52 - 24;
            v.LabelRect = Txt.Place(TextWidth(c.Label, 16, true), TextHeight(16, true), Anchor.MidLeft, x, y + (v.Compact ? CompactH / 2 : 21));
            if (v.Cost.HasValue)
            {
                var cw = ChipWidth(v.Cost.Value);
                v.CostRect = new RectF(ColX + ColW - 20 - cw, y + 9, cw, ChipH);
            }
            if (v.Compact) { v.Rect = new RectF(ColX, y, ColW, CompactH); return v; }
            if (c.SuccessPercent < 100) v.Pieces.Add(new Piece { Chip = new Chip("unknown", c.SuccessPercent + " % de éxito", Risk) });
            foreach (var g in gains) v.Pieces.Add(new Piece { Chip = g });
            if (c.SuccessPercent < 100)
            {
                var fail = EffectChips(c.Failure);
                v.Pieces.Add(new Piece { Label = true, Chip = new Chip(null, fail.Count == 0 ? "Si falla: nada." : "Si falla:", Dim) });
                foreach (var f in fail) v.Pieces.Add(new Piece { Chip = f });
            }
            var rowY = y + 40;
            var rows = Flow(v.Pieces, x, rowY, width);
            float bottom;
            if (rows == 0)
            {
                // nothing countable happens: the story says what it does
                v.Note = TextFit.Wrap(Fonts.Get(13), c.Success.Text, width); v.NoteY = rowY;
                bottom = rowY + v.Note.Count * SmallLine;
            }
            else bottom = rowY + rows * (ChipH + 6) - 6;
            if (v.Blocked)
            {
                v.ReasonRect = new RectF(x, bottom + 5, Math.Min(width, TextWidth(v.Reason, 13) + 22), 20);
                bottom = v.ReasonRect.Bottom;
            }
            v.Rect = new RectF(ColX, y, ColW, Math.Max(CardH, bottom + 12 - y));
            return v;
        }

        private void BuildResult(EventLayout lay, float top)
        {
            var choice = Session.LastChoice; var effect = Session.LastEffect;
            var inner = StoryW - 48;
            lay.Result = true;
            var chosen = choice?.Label ?? Session.Definition.Name; lay.ResultTitleSize = TextWidth(chosen, 20, true) <= inner ? 20 : 16; lay.ResultTitle = TextFit.Fit(Fonts.Bold(lay.ResultTitleSize), chosen, inner);
            if (choice != null && choice.SuccessPercent < 100)
                lay.Outcome = Session.LastSucceeded ? new Chip("buff", "¡Éxito!", Gain) : new Chip("lethal", "Ha fallado", Loss);
            lay.ResultLines = TextFit.Wrap(Fonts.Get(BodySize), effect?.Text ?? Session.Message, inner);
            // what changed: the hero's numbers, then the cards and relics the session names
            var pieces = new List<Piece>();
            void Add(string icon, string text, Rgba color, CardDefinition card = null, RelicDefinition relic = null)
                => pieces.Add(new Piece { Chip = new Chip(icon, text, color) { Card = card, Relic = relic } });
            string Signed(Big d) => d > 0 ? "+" + d : "−" + -d;
            var dg = run.Gold - before.gold; var dh = run.Hp - before.hp; var dm = run.MaxHp - before.maxHp; var dl = run.Luck - before.luck;
            if (dg != 0) Add("coin", Signed(dg) + " oro", dg > 0 ? Gain : Loss);
            if (dm != 0) Add("heal", Signed(dm) + " vida máx.", dm > 0 ? Gain : Loss);
            if (dh != 0) Add(dh > 0 ? "heal" : "fury", Signed(dh) + " vida", dh > 0 ? Gain : Loss);
            if (dl != 0) Add("clover", Signed(dl) + " suerte", dl > 0 ? Gain : Loss);
            if (effect != null && !(choice?.IsExit ?? true))
            {
                if (effect.Strength > 0) Add("strength", "+" + effect.Strength + " de Fuerza para siempre", Gain); if (effect.Dexterity > 0) Add("block", "+" + effect.Dexterity + " de Destreza para siempre", Gain); if (effect.UpgradeAll) Add("buff", "Todo tu mazo ha mejorado", Upgrade);
                if (effect.Upgrade) Add("buff", "Ahora eliges qué carta mejorar", Upgrade); if (effect.Gild) Add("buff", "Ahora eliges qué carta dorar", Gilt); if (effect.Copy) Add("draw", "Ahora eliges qué carta copiar", Gain); if (effect.Remove) Add("exhaust", "Ahora eliges qué carta dejar", Purge);
                if (effect.Card > 0) Add("draw", "Ahora eliges tu carta", Gain); if (effect.Wounds > 0) Add("fury", effect.Wounds == 1 ? "1 Herida en tu mazo" : effect.Wounds + " Heridas en tu mazo", Loss);
                if (Session.Given != null && (effect.Relic.Length > 0 || effect.Gift > 0)) Add("bag", "Reliquia: " + Session.Given.Name, Gilt, null, Session.Given);
            }
            if (choice != null && Session.LastSucceeded && (choice.NextEventId.Length > 0 || choice.SetFlag.Length > 0))
            {
                // where the next chapter waits (the map marks it too)
                PendingStory next = null;
                foreach (var story in run.PendingStories) if (story.EventId == choice.NextEventId) next = story;
                Add("spoil", next == null ? "La historia continuará"
                    : next.Ready ? "La historia continuará en otra sala de evento" : "La historia continuará en el piso " + next.MinFloor, Story);
            }
            var titleH = TextHeight(20, true);
            var headerH = 12 + titleH + (lay.Outcome.HasValue ? ChipH + 8 : 0) + 8;
            lay.ResultHeaderH = headerH;
            var y = top + 8 + headerH + 16;
            lay.ResultTextY = y;
            y += lay.ResultLines.Count * BodyLine + 20;
            lay.ResultPanel = new RectF(StoryX, top, StoryW, Math.Max(StoryMinH, y - top));
            // on the right, what has changed and the way on
            if (pieces.Count == 0) pieces.Add(new Piece { Label = true, Chip = new Chip(null, "Nada más cambia.", Dim) });
            var rows = Flow(pieces, ColX + 24, top + 56, ColW - 48); lay.ResultPieces = pieces;
            lay.GainsPanel = new RectF(ColX, top, ColW, 56 + rows * (ChipH + 6) - 6 + 22);
            lay.Continue = new RectF(ColX + ColW / 2 - ContinueW / 2, lay.GainsPanel.Bottom + 18, ContinueW, ContinueH);
        }

        /// <summary>The card of choice <paramref name="index"/> (tests click it).</summary>
        public RectF ChoiceRect(int index) => Layout().Choices.First(c => c.Index == index).Rect;
        public RectF ContinueRect => Layout().Continue;

        // ------------------------------------------------------------------ drawing
        public override void Draw(Canvas canvas)
        {
            var lay = Layout();
            Stage.Draw(canvas); canvas.BlitRect(Dark(), new RectF(0, 270, Canvas.Width, Canvas.Height - 270), Rgba.White);
            DrawBand(canvas, lay);
            if (lay.Result) DrawResult(canvas, lay);
            else { DrawStory(canvas, lay); foreach (var c in lay.Choices) DrawChoice(canvas, c); }
            DrawStatus(canvas); Stage.DrawBubble(canvas);
            fx.Draw(canvas, Art);
            DrawHints(canvas);
            DrawFeedback(canvas);
            DrawPreview(canvas, lay);
        }

        /// <summary>The chip under the mouse that has something to show (a card or a relic), if any.</summary>
        public Piece? HoveredChip(EventLayout lay)
        {
            IEnumerable<Piece> pieces = lay.Result ? lay.ResultPieces : lay.Choices.SelectMany(c => c.Pieces);
            foreach (var p in pieces) if (!p.Label && p.Chip.HasPreview && p.Rect.Contains(mouse)) return p;
            return null;
        }

        /// <summary>Hovering a card chip shows the card (and its upgrade); a relic chip shows the relic's tooltip.</summary>
        private void DrawPreview(Canvas canvas, EventLayout lay)
        {
            var hit = HoveredChip(lay); if (!hit.HasValue) return;
            var chip = hit.Value.Chip; var at = hit.Value.Rect;
            if (chip.Relic != null)
            {
                if (Game.Data == null) return;
                // an offered relic is not "active" yet: drop the state line of the owned-relic tooltip
                var content = Tooltip.Relic(Game, chip.Relic, ChromaKind.None);
                var state = content.Lines.FindIndex(l => l.StartsWith("Estado:", StringComparison.Ordinal));
                if (state >= 0) { content.Lines.RemoveAt(state); if (state > 0 && content.Lines[state - 1].Length == 0) content.Lines.RemoveAt(state - 1); }
                Tooltip.Draw(canvas, Game, content, mouse, at, clear: lay.Result || lay.Choices.Count == 0 ? (RectF?)null : new RectF(8, 100, lay.Choices[0].Rect.X - 24, 600));   // on a phone, over the picture: the choices stay in sight
                return;
            }
            var box = PreviewBox(chip, at);
            PixelUi.Panel(canvas, Art, box);
            var bonus = CardBonus.ForRun(run);
            var cy = box.Y + 16;
            if (chip.After != null)
            {
                CardWidget.Draw(canvas, Game, chip.Card, box.X + 16, cy, bonus.For(chip.Card));
                Text(canvas, "→", 20, Anchor.Center, box.X + 16 + CardWidget.CardW + 20, cy + CardWidget.CardH / 2f, Upgrade, true);
                CardWidget.Draw(canvas, Game, chip.After, box.X + 16 + CardWidget.CardW + 40, cy, bonus.For(chip.After));
            }
            else CardWidget.Draw(canvas, Game, chip.Card, box.X + 16, cy, bonus.For(chip.Card));
        }

        /// <summary>Where a card preview goes: under the chip when it fits, else over it; always on screen.</summary>
        public static RectF PreviewBox(Chip chip, RectF at)
        {
            var w = 32 + CardWidget.CardW + (chip.After != null ? CardWidget.CardW + 40 : 0); var h = 32 + CardWidget.CardH;
            var x = Math.Max(8, Math.Min(Canvas.Width - 8 - w, (float)Math.Floor(at.CenterX - w / 2f)));
            var below = at.Bottom + 8; var above = at.Y - 8 - h;
            var y = at.CenterY < Canvas.Height / 2f ? (below + h <= Canvas.Height - 8 ? below : above) : (above >= 8 ? above : below);
            return new RectF(x, Math.Max(8, y), w, h);
        }

        /// <summary>The floor of the stage goes into the dark, where the story is told.</summary>
        private Sprite Dark() => new Sprite(Art.Procedural("event_dark", 1, 90, () =>
        {
            var px = new Rgba[90];
            for (var y = 0; y < 90; y++) px[y] = new Rgba(7, 5, 12, (int)(244 * MathX.Clamp01(y / 24.0) * MathX.Clamp01(y / 24.0)));
            return px;
        }));

        private Sprite Band() => new Sprite(Art.Procedural("event_band", 1, 96, () =>
        {
            var px = new Rgba[96];
            for (var y = 0; y < 96; y++) px[y] = new Rgba(6, 4, 12, (int)(220 * Math.Pow(1 - y / 96.0, 1.4)));
            return px;
        }));

        private void DrawBand(Canvas canvas, EventLayout lay)
        {
            canvas.BlitRect(Band(), new RectF(0, 0, Canvas.Width, 96), Rgba.White);
            Text(canvas, lay.Title, lay.TitleSize, Anchor.Center, TitleX, 30, Lilac, true, true);
            PixelUi.Ribbon(canvas, Art, TitleX, 70, lay.Ribbon, 13);
        }

        /// <summary>A box with notched 2 px corners, a 2 px edge and an optional light top row.</summary>
        private static void PixelBox(Canvas canvas, RectF r, Rgba fill, Rgba edge, Rgba? light = null)
        {
            r = new RectF((float)Math.Floor(r.X), (float)Math.Floor(r.Y), (float)Math.Floor(r.W), (float)Math.Floor(r.H));
            canvas.Fill(new RectF(r.X + 2, r.Y, r.W - 4, 2), edge); canvas.Fill(new RectF(r.X + 2, r.Bottom - 2, r.W - 4, 2), edge);
            canvas.Fill(new RectF(r.X, r.Y + 2, 2, r.H - 4), edge); canvas.Fill(new RectF(r.Right - 2, r.Y + 2, 2, r.H - 4), edge);
            canvas.Fill(new RectF(r.X + 2, r.Y + 2, r.W - 4, r.H - 4), fill);
            if (light.HasValue) canvas.Fill(new RectF(r.X + 2, r.Y + 2, r.W - 4, 2), light.Value);
        }

        /// <summary>A 2 px frame just outside <paramref name="r"/> with notched corners (hover, selection).</summary>
        private static void Halo2(Canvas canvas, RectF r, Rgba color)
        {
            r = r.Inflate(8, 8);
            canvas.Fill(new RectF(r.X + 4, r.Y, r.W - 8, 2), color); canvas.Fill(new RectF(r.X + 4, r.Bottom - 2, r.W - 8, 2), color);
            canvas.Fill(new RectF(r.X, r.Y + 4, 2, r.H - 8), color); canvas.Fill(new RectF(r.Right - 2, r.Y + 4, 2, r.H - 8), color);
            canvas.Fill(new RectF(r.X + 2, r.Y + 2, 2, 2), color); canvas.Fill(new RectF(r.Right - 4, r.Y + 2, 2, 2), color);
            canvas.Fill(new RectF(r.X + 2, r.Bottom - 4, 2, 2), color); canvas.Fill(new RectF(r.Right - 4, r.Bottom - 4, 2, 2), color);
        }

        /// <summary>A dithered rule two art pixels high (every other 2 px block lit).</summary>
        private static void DitherRule(Canvas canvas, float x, float y, float w, Rgba color)
        {
            for (var px = (int)x; px < x + w - 1; px += 4) canvas.Fill(new RectF(px, (float)Math.Floor(y / 2) * 2, 2, 2), color);
        }

        private void DrawChip(Canvas canvas, Piece p, float alpha = 1f)
        {
            if (p.Label) { Text(canvas, p.Chip.Text, 13, Anchor.MidLeft, p.Rect.X, p.Rect.CenterY - 1, p.Chip.Color); return; }
            var c = p.Chip; var r = p.Rect;
            PixelBox(canvas, r, Glows.Scaled(c.Color, 0.2).WithAlpha(235), Glows.Scaled(c.Color, 0.8), Glows.Scaled(c.Color, 0.34).WithAlpha(235));
            var x = r.X + 8;
            var icon = c.Icon != null ? Art.Icon(c.Icon) : default;
            if (icon.Valid) { canvas.BlitRect(icon, new RectF(x, (float)Math.Floor(r.CenterY - icon.H / 2f), icon.W, icon.H), Rgba.White.WithAlpha((int)(255 * alpha))); x += icon.W + 4; }
            Text(canvas, c.Text, 13, Anchor.MidLeft, x, r.CenterY - 1, Glows.Scaled(c.Color, 1.3));
        }

        private float Appear(float delay) => Smooth((appear - delay) / AppearT);

        /// <summary>The lines of the story as they are told: letter by letter.</summary>
        private void Tell(Canvas canvas, List<string> lines, float x, float y)
        {
            var left = (int)(told * Letters);
            foreach (var line in lines) { if (left <= 0) return; Text(canvas, line.Length <= left ? line : line.Substring(0, left), BodySize, Anchor.MidLeft, x, y + BodyLine / 2f - 1, Cream); left -= line.Length; y += BodyLine; }
        }

        private void DrawStory(Canvas canvas, EventLayout lay)
        {
            var k = Appear(0f);
            canvas.PushAlpha(k);
            var rise = (int)Math.Round((1 - k) * 6) * 2;
            var r = lay.Story.Move(0, rise);
            PixelUi.Panel(canvas, Art, r);
            float y = r.Y + 22;
            if (lay.Previous.Count > 0)
            {
                var scroll = Art.Icon("spoil");
                if (scroll.Valid) canvas.BlitRect(scroll, new RectF(r.X + 24, (float)Math.Floor(y + SmallLine / 2f - scroll.H / 2f - 1), scroll.W, scroll.H), Rgba.White);
                foreach (var line in lay.Previous) { Text(canvas, line, 13, Anchor.MidLeft, r.X + 24 + 22, y + SmallLine / 2f - 1, Gilt); y += SmallLine; }
                y += 6;
                DitherRule(canvas, r.X + 24, y, r.W - 48, new Rgba(120, 96, 64));
                y += 10;
            }
            Tell(canvas, lay.Body, r.X + 24, y);
            canvas.PopAlpha();
        }

        private void DrawChoice(Canvas canvas, ChoiceView v)
        {
            var k = Appear(0.08f + StaggerT * v.Index);
            if (k <= 0.01f) return;
            var focus = v.Index == selected && !v.Blocked; var hover = v.Index == hovered;
            var dx = v.Index == shakeIndex && shake > 0 ? (float)Math.Round(Math.Sin(shake * 40) * 3 * shake) * 2 : 0f;
            var lift = focus ? -2 : 0; var rise = (int)Math.Round((1 - k) * 6) * 2;
            var r = v.Rect.Move(dx, lift + rise);
            canvas.PushAlpha(k);
            if (focus) Halo2(canvas, r, new Rgba(255, 222, 140));
            else if (v.Index == selected) Halo2(canvas, r, new Rgba(170, 120, 110));
            PixelUi.Panel(canvas, Art, r);
            var inner = r.Inflate(-16, -16);
            canvas.Fill(inner, v.Blocked ? new Rgba(30, 20, 26, 90) : focus ? new Rgba(120, 70, 190, 72) : new Rgba(70, 46, 110, v.Compact ? 24 : 40));
            if (focus) canvas.Fill(new RectF(inner.X, inner.Y, 4, inner.H), Violet);
            // number, label, cost
            PixelUi.Keycap(canvas, Art, r.X + 30, v.LabelRect.CenterY + lift + rise, (v.Index + 1).ToString());
            var labelColor = v.Blocked ? Dim : focus ? new Rgba(255, 240, 210) : Cream;
            Text(canvas, v.Label, 16, Anchor.MidLeft, v.LabelRect.X, v.LabelRect.CenterY - 1 + lift + rise, labelColor, false, true);
            if (v.Compact)
            {
                var arrow = Art.Icon("combo");
                if (arrow.Valid) canvas.BlitRect(arrow, new RectF(r.Right - 24 - arrow.W * 2, (float)Math.Floor(r.CenterY - arrow.H), arrow.W * 2, arrow.H * 2), focus ? Rgba.White : new Rgba(170, 160, 150));
            }
            if (v.Cost.HasValue) DrawChip(canvas, new Piece { Chip = v.Cost.Value, Rect = v.CostRect.Move(dx, lift + rise) });
            foreach (var p in v.Pieces) { var q = p; q.Rect = p.Rect.Move(dx, lift + rise); DrawChip(canvas, q); }
            var ny = v.NoteY + lift + rise;
            foreach (var line in v.Note) { Text(canvas, line, 13, Anchor.MidLeft, v.LabelRect.X, ny + SmallLine / 2f - 1, Dim); ny += SmallLine; }
            if (v.Blocked)
            {
                var rr = v.ReasonRect.Move(dx, lift + rise);
                var no = Art.Icon("unplayable"); var tx = rr.X;
                if (no.Valid) { canvas.BlitRect(no, new RectF(tx, (float)Math.Floor(rr.CenterY - no.H / 2f), no.W, no.H), Rgba.White); tx += no.W + 6; }
                Text(canvas, v.Reason, 13, Anchor.MidLeft, tx, rr.CenterY - 1, Short);
                canvas.Fill(r.Inflate(-8, -8), new Rgba(8, 6, 14, 70));
            }
            canvas.PopAlpha();
        }

        private void DrawResult(Canvas canvas, EventLayout lay)
        {
            var k = Appear(0f);
            canvas.PushAlpha(k);
            var rise = (int)Math.Round((1 - k) * 6) * 2;
            var r = lay.ResultPanel.Move(0, rise);
            var col = lay.Outcome.HasValue ? lay.Outcome.Value.Color : Violet;
            PixelUi.Panel(canvas, Art, r);
            var inner = r.Inflate(-16, -16);
            var headerH = lay.ResultHeaderH;
            canvas.Fill(new RectF(inner.X, inner.Y, inner.W, headerH), Glows.Scaled(col, 0.26).WithAlpha(150));
            DitherRule(canvas, inner.X, inner.Y + headerH, inner.W, Glows.Scaled(col, 0.3).WithAlpha(150));
            canvas.Fill(new RectF(inner.X + 4, inner.Y + headerH + 4, inner.W - 8, 2), Glows.Scaled(col, 0.7));
            float y = r.Y + 12 + 8;
            Text(canvas, lay.ResultTitle, lay.ResultTitleSize, Anchor.MidTop, r.CenterX, y, Cream, true, true);
            y += TextHeight(20, true) + 4;
            if (lay.Outcome.HasValue)
            {
                var o = lay.Outcome.Value; var w = ChipWidth(o);
                DrawChip(canvas, new Piece { Chip = o, Rect = new RectF((float)Math.Floor(r.CenterX - w / 2f), y, w, ChipH) });
            }
            y = lay.ResultTextY + rise;
            Tell(canvas, lay.ResultLines, r.X + 24, y);
            var g = lay.GainsPanel.Move(0, rise); PixelUi.Panel(canvas, Art, g); Text(canvas, "Lo que cambia", 16, Anchor.MidTop, g.CenterX, g.Y + 20, Gilt, false, true);
            // the chips are laid out from the left; centre each row in the panel
            foreach (var row in lay.ResultPieces.GroupBy(p => p.Rect.Y))
            {
                var list = row.ToList(); var left = list.Min(p => p.Rect.X); var right = list.Max(p => p.Rect.Right);
                var shift = (float)Math.Floor((g.CenterX - (left + right) / 2f) / 2) * 2;
                foreach (var p in list) { var q = p; q.Rect = p.Rect.Move(shift, rise); DrawChip(canvas, q); }
            }
            canvas.PopAlpha();
            var b = lay.Continue; var hov = hovered == 0;
            if (hov) Halo2(canvas, b.Move(0, -1), new Rgba(255, 226, 140));
            canvas.PushAlpha(Appear(0.15f));
            PixelUi.Button(canvas, Art, b, "Continuar", "gold", hov ? ButtonState.Hover : ButtonState.Idle, null, "Enter", time, 0f, 16);
            canvas.PopAlpha();
        }

        /// <summary>The hero: life (with the price of the focused choice blinking) and luck.</summary>
        private void DrawStatus(Canvas canvas)
        {
            var plate = new RectF(StatusX, StatusY, StatusW, 40);
            PixelUi.Panel(canvas, Art, plate);
            var bar = new IRect((int)plate.X + 38, (int)plate.CenterY - 7, 120, 14);
            var ratio = Big.Share(run.Hp, run.MaxHp);
            canvas.Rect(bar, new Rgba(50, 14, 18), 0, 3);
            canvas.Rect(new RectF(bar.X, bar.Y, (int)(bar.W * ratio), bar.H), new Rgba(200, 46, 52), 0, 3);
            Big loss = 0;
            if (!Session.Completed && selected >= 0 && selected < Session.Stage.Choices.Count && Session.BlockReason(selected).Length == 0)
                loss = Num.Min(run.Hp - 1, Session.Stage.Choices[selected].HpCost);
            if (loss > 0 && run.MaxHp > 0)
            {
                var after = (int)(bar.W * Big.Share(run.Hp - loss, run.MaxHp)); var full = (int)(bar.W * ratio);
                var kk = 0.5 + 0.5 * Math.Sin(time * 6.0);
                canvas.Fill(new RectF(bar.X + after, bar.Y + 2, Math.Max(2, full - after), bar.H - 4), new Rgba((int)(170 + 85 * kk), (int)(60 + 90 * kk), (int)(60 + 60 * kk)));
            }
            canvas.Rect(bar, new Rgba(14, 8, 12), 1, 3);
            var heart = Art.Icon("heal");
            if (heart.Valid) canvas.BlitRect(heart, new RectF(plate.X + 14, (float)Math.Floor(plate.CenterY - heart.H / 2f), heart.W, heart.H), Rgba.White);
            Txt.OutlinedAt(canvas, Fonts.Get(11), Numbers.Pair(run.Hp, run.MaxHp), Anchor.Center, bar.CenterX, bar.CenterY, Cream);
            if (loss > 0) Text(canvas, "−" + loss, 13, Anchor.MidLeft, bar.Right + 6, plate.CenterY - 1, Short);
            var clover = Art.Icon("clover");
            var luckText = "Suerte " + run.Luck; var lx = plate.Right - 18 - TextWidth(luckText, 13) - 20;
            if (clover.Valid) canvas.BlitRect(clover, new RectF(lx, (float)Math.Floor(plate.CenterY - clover.H / 2f), clover.W, clover.H), Rgba.White);
            Text(canvas, luckText, 13, Anchor.MidLeft, lx + 20, plate.CenterY - 1, new Rgba(170, 236, 150));
        }

        /// <summary>Key hints, right-aligned under the column.</summary>
        private void DrawHints(Canvas canvas)
        {
            const float y = 706; var hints = !Told ? new[] { ("Clic", "Leer todo de una vez") } : Session.Completed ? new[] { ("Enter", "Continuar") } : new[] { ("1-" + Session.Stage.Choices.Count, "Elegir"), ("Enter", "Confirmar") };
            float x = ColX + ColW;
            if (Device.Touch) Text(canvas, !Told ? "Toca el texto para leerlo entero" : Session.Completed ? "" : "Toca una opción para mirarla y tócala otra vez para elegirla", 13, Anchor.MidRight, x, y - 1, Dim);
            else for (var i = hints.Length - 1; i >= 0; i--)
            {
                var (key, label) = hints[i];
                var t = Text(canvas, label, 13, Anchor.MidRight, x, y - 1, Dim);
                var kw = PixelUi.KeycapWidth(Art, key);
                PixelUi.Keycap(canvas, Art, t.X - kw / 2f - 2, y, key);
                x = t.X - kw - 18;
            }
        }

        private void DrawFeedback(Canvas canvas)
        {
            if (feedbackT <= 0) return;
            canvas.PushAlpha(Math.Min(1f, feedbackT / 0.3f));
            var w = TextWidth(feedback, 16) + 48;
            var box = RectF.CenteredInt(ColX + ColW / 2f, 664, w, 40);
            PixelUi.Panel(canvas, Art, box);
            Text(canvas, feedback, 16, Anchor.Center, box.CenterX, box.CenterY - 1, Short);
            canvas.PopAlpha();
        }
    }
}
