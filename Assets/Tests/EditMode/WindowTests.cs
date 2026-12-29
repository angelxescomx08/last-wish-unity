using System;
using System.Collections.Generic;
using System.Linq;
using System.Reflection;
using LastWish.Domain;
using LastWish.Presentation;
using NUnit.Framework;

namespace LastWish.Tests
{
    /// <summary>
    /// User, 2026-12-28: «hay unos botones de cerrar sobre todo y de confirmar en algunos lados, y cuando ves las reliquias, que no se ven bien; y también el tema de mostrar las
    /// reliquias que se ve un poquito más bonito». Every window has a button of the kit, tall enough for a finger and with a word that can be read; the relics stand in a case with
    /// the sheet of one beside it.
    /// </summary>
    public sealed class WindowTests
    {
        private const BindingFlags F = BindingFlags.Instance | BindingFlags.Static | BindingFlags.NonPublic | BindingFlags.Public;
        private bool touch, small;
        [SetUp] public void Before() { Tuning.Reset(); touch = Device.Touch; small = Device.Small; }
        [TearDown] public void After() { Tuning.Reset(); Device.Touch = touch; Device.Small = small; }

        private static GameContext game;
        private static GameContext Game()
        {
            if (game != null) return game;
            var render = new NullRender(); var art = new Art(render, new FileAssets()); art.LoadCore();
            return game = new GameContext(new Canvas(render), art, new SoundPlayer(null), new Preferences(), null) { Data = new GameData(new FileAssets()) };
        }
        private static void On(bool phone) => Device.Touch = Device.Small = phone;
        private static RunState Run(int gold = 900) { var run = new RunState(HeroKind.Rogue, 11, EnemyRoster.Expanded); run.GainGold(gold); return run; }
        private static List<RelicDefinition> EveryRelic() => RunContent.Relics.ToList();
        private static bool Inside(RectF a, RectF b) => a.X >= b.X - 0.01f && a.Y >= b.Y - 0.01f && a.Right <= b.Right + 0.01f && a.Bottom <= b.Bottom + 0.01f;
        private static string Words(string text) => new string((text ?? "").Where(c => !char.IsWhiteSpace(c)).ToArray());
        private static void Draw(Action<Canvas> what) { var g = Game(); g.Time += 0.05f; g.Canvas.BeginFrame(); what(g.Canvas); g.Canvas.EndFrame(); }
        private static InputEvent Press(Key key) => new InputEvent(EventType.KeyDown, key: key);
        private static InputEvent Tap(RectF r) => new InputEvent(EventType.MouseDown, r.CenterX, r.CenterY, 1);
        private static IReadOnlyDictionary<int, IRect> Places(RelicViewer v) => (IReadOnlyDictionary<int, IRect>)typeof(CollectionViewer<RelicSlot>).GetField("ItemRects", F).GetValue(v);

        /// <summary>The sheet says every word of every relic, in every colour, on a phone and on a computer, inside its panel.</summary>
        [Test] public void EveryRelicIsWholeOnItsSheet([Values(true, false)] bool phone)
        {
            On(phone); var bad = new List<string>(); var least = 9f; RectF sheet = RelicViewer.Sheet;
            foreach (var chroma in new[] { ChromaKind.None, ChromaKind.Golden, ChromaKind.Diamond })
            {
                var defs = EveryRelic(); var viewer = new RelicViewer(Game(), defs.Select(d => new OwnedRelic(d, chroma)));
                for (var i = 0; i < defs.Count; i++)
                {
                    var s = viewer.SheetOf(i); var name = defs[i].Name + " " + chroma; least = Math.Min(least, s.Zoom);
                    if (!s.Whole) bad.Add(name + ": cut"); if (Words(string.Concat(s.Lines.SelectMany(l => l.Runs.Select(r => r.text)))) != Words(defs[i].Description)) bad.Add(name + ": words");
                    if (Words(string.Concat(s.NameLines)) != Words(defs[i].Name)) bad.Add(name + ": name");
                    if (s.Lines.Any(l => l.Width * s.Zoom > sheet.W - 30)) bad.Add(name + ": wide"); if (s.TextY + s.TextH > sheet.Bottom - 44) bad.Add(name + ": under the foot");
                    if (s.Tags.Count == 0) bad.Add(name + ": no rarity"); if (s.Terms.Count > 0 && s.Terms.Sum(t => 30 + t.lines.Count * 18) > s.Extra.H) bad.Add(name + ": terms");
                    if (s.Card != null && s.CardScale < 0.5f) bad.Add(name + ": tiny card " + s.CardScale);
                }
            }
            Assert.That(bad, Is.Empty); Assert.That(least, Is.GreaterThanOrEqualTo(phone ? 1.1f : 1f), "the letter of the sheet");
        }

        [Test] public void ATouchThePointerAndTheArrowsShowARelic()
        {
            On(false); var slots = EveryRelic().Take(40).Select(d => new RelicSlot(new[] { new OwnedRelic(d) })).ToList(); var v = new RelicViewer(Game(), slots); Draw(v.Draw);
            var rects = Places(v); Assert.That(rects.Count, Is.GreaterThanOrEqualTo(24), "four shelves of six"); Assert.That(v.Selected, Is.Zero);
            v.HandleEvent(new InputEvent(EventType.MouseMove, rects[8].CenterX, rects[8].CenterY)); Assert.That(v.Selected, Is.EqualTo(8), "the pointer");
            v.HandleEvent(new InputEvent(EventType.MouseMove, 1000, 400)); Assert.That(v.Selected, Is.EqualTo(8), "it stays while she reads");
            v.HandleEvent(Tap(rects[3])); Assert.That(v.Selected, Is.EqualTo(3), "a touch"); Assert.That(v.Dismissed, Is.False);
            v.HandleEvent(Press(Key.Right)); v.HandleEvent(Press(Key.Down)); Assert.That(v.Selected, Is.EqualTo(10)); v.HandleEvent(Press(Key.Up)); v.HandleEvent(Press(Key.Left)); Assert.That(v.Selected, Is.EqualTo(3));
            for (var k = 0; k < 9; k++) v.HandleEvent(Press(Key.Down)); Assert.That(v.Selected, Is.EqualTo(39), "to the last one"); Draw(v.Draw); Assert.That(Places(v).ContainsKey(39), Is.True, "and it is in sight");
            v.HandleEvent(Tap(v.CloseButton)); Assert.That(v.Dismissed, Is.True);
            Assert.That(new RelicViewer(Game(), slots, 30).Selected, Is.EqualTo(30)); Assert.That(new RelicViewer(Game(), slots, -1).Selected, Is.Zero); var none = new RelicViewer(Game(), new RelicSlot[0]); Draw(none.Draw); none.HandleEvent(Press(Key.Right)); Draw(none.Draw);
        }

        /// <summary>Every kind of slot draws: spent, golden, two and four relics in one.</summary>
        [Test] public void FusedAndColouredRelicsDraw([Values(true, false)] bool phone)
        {
            On(phone); var d = EveryRelic(); OwnedRelic R(int i, ChromaKind c = ChromaKind.None) => new OwnedRelic(d[i], c);
            var slots = new[] { new RelicSlot(new[] { R(0), R(1, ChromaKind.Golden) }), new RelicSlot(new[] { R(2), R(3), R(4), R(5) }), new RelicSlot(new[] { R(6, ChromaKind.Diamond) }), new RelicSlot(new[] { R(7, ChromaKind.Golden) }) };
            for (var i = 0; i < slots.Length; i++) { var v = new RelicViewer(Game(), slots, i); for (var k = 0; k < 6; k++) { v.Update(0.05f); Draw(v.Draw); } Assert.That(v.SheetOf(i).Lines, Is.Not.Empty); }
        }

        /// <summary>The buttons that close or confirm: 44 px tall or more, inside their window, and with a large word on a phone.</summary>
        [Test] public void TheButtonsOfTheWindowsAreLargeAndLegible()
        {
            On(true); var g = Game(); var run = Run(); RectF T(Type t, string f, object of = null) => t.GetField(f, F).GetValue(of) is IRect r ? (RectF)r : (RectF)t.GetField(f, F).GetValue(of);
            var deck = new PileViewer(g, "Tu mazo", run.Deck, CardBonus.ForRun(run)); var inspect = new InspectOverlay(g, Tooltip.Card(g, run.Deck[0], 1, 1)); var wheel = new ElementWheelOverlay(g);
            var buttons = new List<(string what, RectF at, string word)> { ("the piles", deck.CloseButton, "Cerrar"), ("the relics", new RelicViewer(g, run.RelicSlots).CloseButton, "Cerrar"), ("what it is", T(typeof(InspectOverlay), "closeRect", inspect), "Cerrar"),
                ("elements", T(typeof(ElementWheelOverlay), "closeRect", wheel), "Cerrar"), ("the shop", ShopScene.ExitButton, "Salir"), ("the warlock", WarlockScene.ExitButton, "Salir"), ("the alchemist", FusionScene.ExitButton, "Salir"), ("the machine", GachaScene.ExitButton, "Salir"),
                ("the map", MapPeek.BackRect, "Volver al combate"), ("the collection", T(typeof(CollectionScene), "BackRect"), "Volver"), ("the deck to start", T(typeof(StartDeckScene), "BackRect"), "Volver") };
            foreach (var (what, at, word) in buttons)
            {
                Assert.That(at.H, Is.GreaterThanOrEqualTo(42), what); Assert.That(Inside(at, new RectF(0, 0, 1280, 720)), Is.True, what);
                Assert.That(PixelUi.LabelSize(g.Art, at, word, 0, 16), Is.EqualTo(24), what + ": the word");
            }
            On(false); Assert.That(PixelUi.LabelSize(g.Art, ShopScene.ExitButton, "Salir", 0, 16), Is.EqualTo(16), "a computer keeps the size it is given");
        }

        /// <summary>In a fight the case opens on the relic she touched; the gold is not drawn over a window.</summary>
        [Test] public void TouchingARelicInAFightOpensTheCaseOnIt()
        {
            On(true); var g = Game(); var run = Run(); foreach (var id in new[] { "r_vial", "r_clover", "r_interest" }) run.AcquireRelic(new RelicOffer(RunContent.RelicById(id))); Assert.That(run.RelicSlots.Count, Is.GreaterThanOrEqualTo(2));
            var state = run.CreateCombat(new List<EnemyState> { EnemyCatalog.Create("rata", 0, "rata0") }); var fight = new CombatScene(g, state, run.OwnedRelics, false, run.RelicSlots); for (var k = 0; k < 90; k++) { fight.Update(1 / 60f); Draw(fight.Draw); }
            var icons = (List<IRect>)typeof(CombatScene).GetField("relicRects", F).GetValue(fight); Assert.That(icons.Count, Is.GreaterThanOrEqualTo(1)); var last = icons.Count - 1; Assert.That(fight.ShowGoldHud, Is.True);
            fight.HandleEvent(new InputEvent(EventType.MouseMove, icons[last].CenterX, icons[last].CenterY)); fight.HandleEvent(Tap(icons[last])); fight.HandleEvent(new InputEvent(EventType.MouseUp, icons[last].CenterX, icons[last].CenterY, 1)); fight.Update(1 / 60f);
            Assert.That(fight.Overlay, Is.InstanceOf<RelicViewer>()); Assert.That(((RelicViewer)fight.Overlay).Selected, Is.EqualTo(last)); Assert.That(fight.ShowGoldHud, Is.False);
        }

        /// <summary>"Confirmar" waits until she has chosen what she has to; when she may choose none, it says so.</summary>
        [Test] public void ConfirmingWaitsForWhatHasToBeChosen()
        {
            On(true); var g = Game(); var run = Run(); object Grid(DeckChoiceScene s) => typeof(DeckChoiceScene).GetField("grid", F).GetValue(s);
            T Of<T>(DeckChoiceScene s, string name) { var grid = Grid(s); return (T)grid.GetType().GetProperty(name, F).GetValue(grid); }
            var must = new DeckChoiceScene(g, run, "upgrade", 1); Draw(must.Draw); var button = Of<IRect>(must, "CloseButton"); Assert.That(button.H, Is.GreaterThanOrEqualTo(44)); Assert.That(button.CenterX, Is.EqualTo(640).Within(1));
            Assert.That(Of<bool>(must, "CloseReady"), Is.False); must.HandleEvent(Tap(button)); Assert.That(must.Cleared, Is.False);
            must.Toggle(0); Assert.That(Of<bool>(must, "CloseReady"), Is.True); Assert.That(Of<string>(must, "CloseLabel"), Is.EqualTo("Confirmar")); Draw(must.Draw); must.HandleEvent(Tap(button)); Assert.That(must.Cleared, Is.True);
            var may = new DeckChoiceScene(g, run, "remove", 2); Assert.That(Of<string>(may, "CloseLabel"), Is.EqualTo("Ninguna")); Assert.That(Of<bool>(may, "CloseReady"), Is.True);
            may.Toggle(0); Assert.That(Of<string>(may, "CloseLabel"), Is.EqualTo("Confirmar")); Draw(may.Draw); may.Toggle(0); var cards = run.Deck.Count; may.HandleEvent(Tap(button)); Assert.That(may.Cleared, Is.True); Assert.That(run.Deck.Count, Is.EqualTo(cards));
        }

        /// <summary>The question before a card burns: two large buttons side by side, inside the panel, and each does what it says.</summary>
        [Test] public void TheAltarAsksWithTwoLargeButtons([Values(true, false)] bool phone)
        {
            On(phone); var g = Game(); var run = Run(); var altar = new PurgeScene(g, run); void Show() { for (var k = 0; k < 3; k++) { altar.Update(0.05f); Draw(altar.Draw); } } T Get<T>(string f) => (T)typeof(PurgeScene).GetField(f, F).GetValue(altar);
            Show(); var cards = run.Deck.Count; void Ask() { altar.Select(0); Show(); }
            Ask(); RectF yes = Get<IRect>("confirmRect"), no = Get<IRect>("cancelRect"), panel = Get<IRect>("PanelRect");
            foreach (var b in new[] { yes, no }) { Assert.That(b.H, Is.GreaterThanOrEqualTo(48)); Assert.That(Inside(b, panel.Inflate(-16, -16)), Is.True, b.ToString()); }
            Assert.That(yes.Right, Is.LessThan(no.X)); altar.HandleEvent(Tap(no)); Show(); Assert.That(run.Deck.Count, Is.EqualTo(cards));
            Ask(); altar.HandleEvent(Tap(yes)); Show(); Assert.That(run.Deck.Count, Is.EqualTo(cards - 1));
        }
    }
}
