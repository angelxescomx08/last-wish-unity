using System;
using System.Collections.Generic;
using System.Linq;
using LastWish.Domain;
using LastWish.Presentation;
using NUnit.Framework;

namespace LastWish.Tests
{
    /// <summary>User, 2026-12-25: «que cuando le vayas a infligir más daño a un enemigo por algún efecto como vulnerable se te marque de alguna forma», «hay cartas que en la descripción
    /// no te salen lo que hace la carta completa», «de dónde salen los números siento que sobra» and «siempre en las cartas de elementos poner la guía».</summary>
    public sealed class OpeningsTests
    {
        private static GameContext shared;
        private static GameContext Game()
        {
            if (shared != null) return shared; var render = new NullRender(); var art = new Art(render, new FileAssets()); art.LoadCore();
            return shared = new GameContext(new Canvas(render), art, new SoundPlayer(null), new Preferences(), null) { Data = new GameData(new FileAssets()) };
        }
        [TearDown] public void Reset() => Tuning.Reset();
        private static CardDefinition Card(string id) => RunContent.Cards.First(c => c.Id == id).Copy();
        private static CombatState Fight(HeroKind hero, IEnumerable<string> hand, params EnemyState[] foes) =>
            new CombatState(HeroDefinition.For(hero), hand.Select(id => Card(id).WithInnate()).Concat(RunContent.StarterDeck(hero)).ToList(), 7, -1, foes.ToList());
        private static EnemyState Foe(string ai, int n, params (StatusKind kind, int stacks)[] with) { var e = EnemyCatalog.Create(ai, 9, ai + n); foreach (var (k, s) in with) e.Statuses.Add(k, s); return e; }
        private static int InHand(CombatState s, string id) => s.Hand.ToList().FindIndex(c => c.Id == id);

        // ------------------------------------------------------------------ the rules say what the weak points add

        [Test] public void WhatAnEnemySuffersOfMoreIsWhatTheRulesDo()
        {
            var s = Fight(HeroKind.Warrior, new[] { "a_golpe_pesado", "a_furia" }, Foe("rata", 0), Foe("sapo", 1, (StatusKind.Vulnerable, 2)), Foe("cuervo", 2, (StatusKind.Vulnerable, 1), (StatusKind.Marked, 4), (StatusKind.Earth, 3)));
            Assert.That(s.Enemies[0].Weaknesses(), Is.Empty); Assert.That(CombatScene.WeakText(s.Enemies[1].Weaknesses()), Is.EqualTo("+50 %")); Assert.That(CombatScene.WeakText(s.Enemies[2].Weaknesses()), Is.EqualTo("+50 % +7"));
            var i = InHand(s, "a_golpe_pesado"); var card = s.Hand[i]; var plain = s.BlowAgainst(card, 0); Assert.That(plain, Is.EqualTo(card.Damage.Value + s.CardBonuses(card).damage));
            Assert.That(s.BlowAgainst(card, 1), Is.EqualTo(plain * 3 / 2)); Assert.That(s.BlowAgainst(card, 2), Is.EqualTo(plain * 3 / 2 + 7));
            foreach (var target in new[] { 0, 1, 2 })
            {
                var says = ElementPreview.Preview(s, i, target); var of = says.Enemies[target]; Assert.That(says.Uncertain, Is.False); Assert.That(of.HpLoss, Is.EqualTo(s.BlowAgainst(card, target))); Assert.That(of.Opened, Is.EqualTo(of.HpLoss - plain)); Assert.That(of.Weak.Count, Is.EqualTo(new[] { 0, 1, 3 }[target]));
                var real = s.Clone(); var before = real.Enemies[target].Hp; var played = real.Play(i, target); Assert.That(before - real.Enemies[target].Hp, Is.EqualTo(of.HpLoss), "it was true"); Assert.That(played.CastOpened.Single()[target], Is.EqualTo(of.Opened));
            }
            Assert.That(s.Enemies.All(e => e.OpenedInAll == 0), Is.True, "looking changes nothing");
        }

        [Test] public void EveryBlowOfEveryCardAddsUp()
        {
            foreach (var card in RunContent.Cards.Where(c => c.Kind != CardKind.Power))
            {
                CombatState With(bool weak) { var s = Fight(HeroKind.Warrior, new[] { card.Id }, weak ? Foe("golem", 0, (StatusKind.Vulnerable, 3)) : Foe("golem", 0)); return s; }
                var a = With(false); var b = With(true); var i = InHand(b, card.Id); if (i < 0 || !b.CanPlay(i)) continue; var plain = a.Enemies[0].Hp; a.Play(InHand(a, card.Id), 0); plain -= a.Enemies[0].Hp; var hp = b.Enemies[0].Hp; b.Play(i, 0); var raised = hp - b.Enemies[0].Hp;
                if (a.Enemies[0].Alive && b.Enemies[0].Alive && b.SideBlows.Count == 0) Assert.That(raised - plain, Is.LessThanOrEqualTo(b.Enemies[0].OpenedInAll), card.Id + ": what it takes of more is noted"); if (plain == 0 && raised == 0) Assert.That(b.Enemies[0].Opened(WeakPoint.Vulnerable), Is.EqualTo((Big)0).Or.GreaterThan((Big)0));
            }
        }

        [Test] public void WhatDependsOnLuckIsNotPromised()
        {
            var s = Fight(HeroKind.Rogue, new[] { "r_cuchillada_errante", "r_pinchazo" }, Foe("rata", 0), Foe("sapo", 1), Foe("cuervo", 2)); Assert.That(ElementPreview.Preview(s, InHand(s, "r_cuchillada_errante"), null).Uncertain, Is.True); Assert.That(ElementPreview.Preview(s, InHand(s, "r_pinchazo"), 1).Uncertain, Is.False);
        }

        // ------------------------------------------------------------------ and the screen shows it

        [Test] public void TheTagTheForecastAndTheCardSayIt()
        {
            var g = Game(); var s = Fight(HeroKind.Warrior, new[] { "a_golpe_pesado" }, Foe("rata", 0), Foe("sapo", 1, (StatusKind.Vulnerable, 2))); var scene = new CombatScene(g, s, new List<OwnedRelic>(), floor: 9);
            void Frame() { scene.Update(1 / 60f); g.Canvas.BeginFrame(); scene.Draw(g.Canvas); g.Canvas.EndFrame(); } for (var i = 0; i < 150; i++) Frame();
            Assert.That(scene.OpenTags.Select(t => t.enemy), Is.EqualTo(new[] { 1 })); var tag = scene.OpenTags[0].rect; Assert.That(tag.Y, Is.GreaterThan(200)); Assert.That(tag.Bottom, Is.LessThan(302), "over the life bar");
            scene.HandleEvent(new InputEvent(EventType.MouseMove, tag.CenterX, tag.CenterY)); Frame(); var tip = (TooltipContent)typeof(CombatScene).GetMethod("GetTooltip", System.Reflection.BindingFlags.Instance | System.Reflection.BindingFlags.NonPublic).Invoke(scene, null);
            Assert.That(tip.Title, Is.EqualTo("Recibe más daño")); Assert.That(tip.Lines[0], Does.Contain("Vulnerable: +50 %"));
        }

        [Test] public void TheExplanationOfACardOfTheHandLeavesTheEnemiesInSight()
        {
            var g = Game(); g.Canvas.BeginFrame(); foreach (var card in RunContent.Cards) foreach (var x in new[] { 210f, 460f, 560f, 700f, 900f })
            {
                var beside = new RectF(x, 465, 185, 250); var tip = Tooltip.Draw(g.Canvas, g, Tooltip.Card(g, card, 7, 7), (0, 0), beside, 412); var made = CardMakes.Of(card).Count > 0;
                Assert.That(tip.Y, Is.GreaterThanOrEqualTo(made ? 4 : 240), card.Id + " at " + x); Assert.That(tip.Bottom, Is.LessThanOrEqualTo(720), card.Id);
            }
            g.Canvas.EndFrame();
        }

        // ------------------------------------------------------------------ a card says all it does

        [Test] public void TheDescriptionHasEverythingTheCardDoes()
        {
            var g = Game(); foreach (var card in RunContent.Cards)
            {
                var info = g.Data.Card(card); var tip = Tooltip.Card(g, card, 0); var face = string.Join("\n", CardWidget.AbilityLines(g, card, CardTotals.Damage(card), CardTotals.Block(card), 0)); var said = string.Join("\n", tip.Lines);
                foreach (var pair in info.KeywordText) { var word = g.Data.Glossary.KeywordTerms[pair.Key].Name + ": " + pair.Value; Assert.That(said, Does.Contain(word), card.Id); Assert.That(face, Does.Contain(word), card.Id); }
                foreach (var (element, stacks, all) in info.Chips) { Assert.That(said.ToLowerInvariant(), Does.Contain(("aplica " + stacks + " de " + element).ToLowerInvariant()), card.Id); Assert.That(face.ToLowerInvariant(), Does.Contain(("aplica " + stacks + " de " + element).ToLowerInvariant()), card.Id); }
                if (card.ManaGain > 0) Assert.That(said, Does.Contain("Ganas " + card.ManaGain + " de maná"), card.Id); if (info.Exhaust) Assert.That(face, Does.Contain("Agotar"), card.Id);
            }
        }

        /// <summary>A face that says it shorter never says another number (Moneda de Sangre said 3 for 2) nor forgets one that matters (Contagio forgot its 8 of Veneno).</summary>
        [Test] public void TheShortWordsSayTheSameNumbers()
        {
            var g = Game(); string[] Numbers(IEnumerable<string> lines) => System.Text.RegularExpressions.Regex.Matches(string.Join(" ", lines), @"\d+").Cast<System.Text.RegularExpressions.Match>().Select(m => m.Value).Distinct().ToArray();
            foreach (var card in RunContent.Cards) foreach (var c in new[] { card, card.Upgrade() }) { var info = g.Data.Card(c); if (info.Short == null) continue; foreach (var n in Numbers(info.Short)) Assert.That(Numbers(info.Texts).Concat(new[] { "1", "2" }), Does.Contain(n), c.Name + " says a number that is not its own"); }
            Assert.That(CardWidget.AbilityLines(g, Card("wr_moneda_de_sangre"), 0, 0, 0)[0], Does.Contain("2 de vida")); Assert.That(string.Join(" ", CardWidget.AbilityLines(g, Card("r_contagio"), 0, 0, 0)), Does.Contain("9 de Veneno"));
        }

        [Test] public void EveryCardOfElementsHasTheGuide()
        {
            var g = Game(); var names = ElementPreview.Names; var seen = 0; foreach (var card in RunContent.Cards)
            {
                var info = g.Data.Card(card); var tip = Tooltip.Card(g, card, 0); var elemental = info.Chips.Length > 0 || info.KeywordText.ContainsKey("reaction") || tip.Panels.Any(p => names.Contains(p.Title)) || tip.Lines.Any(l => l.Contains("elemento") || l.Contains("ongela")); var guide = tip.Panels.Where(p => p.Title == Tooltip.GuideTitle).ToList();
                if (elemental) { seen++; Assert.That(guide.Count, Is.EqualTo(1), card.Id); Assert.That(guide[0].Lines.Count, Is.EqualTo(7), "the rule and the six reactions"); foreach (var name in g.Data.Glossary.ReactionName.Values) Assert.That(guide[0].Lines.Any(l => l.Contains("= " + name + ":")), Is.True, name); }
                if (info.Chips.Length > 0 && guide.Count > 0) Assert.That(guide[0].Lines[1], Does.Contain(info.Chips[0].element), card.Id + ": the ones of its element first"); Assert.That(tip.Panels.Count(p => g.Data.Glossary.ReactionName.Values.Contains(p.Title)), Is.Zero, card.Id + " does not explain a reaction twice");
            }
            Assert.That(seen, Is.GreaterThan(30));
        }

        // ------------------------------------------------------------------ the option

        [Test] public void TheSumsAreAnOptionThatStartsOff()
        {
            Assert.That(new Preferences().ShowSums, Is.False); var storage = new Kept(); var prefs = new Preferences { ShowSums = true, ShowFps = true }; prefs.Save(storage); var back = Preferences.Load(storage); Assert.That((back.ShowSums, back.ShowFps), Is.EqualTo((true, true)));
            storage.Text = "{\"show_fps\": true}"; Assert.That(Preferences.Load(storage).ShowSums, Is.False, "the preferences of before");
            var g = Game(); g.Prefs.ShowSums = false; g.Prefs.ShowFps = false; var scene = new SettingsScene(g); g.Canvas.BeginFrame(); scene.Draw(g.Canvas); g.Canvas.EndFrame(); while (scene.Panel.Selected != SettingsPanel.Row.Sums) scene.HandleEvent(new InputEvent(EventType.KeyDown, key: Key.Down)); scene.HandleEvent(new InputEvent(EventType.KeyDown, key: Key.Return));
            Assert.That((g.Prefs.ShowSums, g.Prefs.ShowFps), Is.EqualTo((true, false))); scene.HandleEvent(new InputEvent(EventType.KeyDown, key: Key.Return)); Assert.That(g.Prefs.ShowSums, Is.False);
        }
        private sealed class Kept : IStorage { public string Text; public string Read(string name) => Text; public void Write(string name, string text) => Text = text; public void Delete(string name) => Text = null; }
    }
}
