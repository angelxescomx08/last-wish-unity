using System;
using System.Collections;
using System.Collections.Generic;
using System.IO;
using System.Linq;
using System.Reflection;
using LastWish.Domain;
using LastWish.Presentation;
using NUnit.Framework;

namespace LastWish.Tests
{
    /// <summary>
    /// User, 2026-12-24 (evening): «mostrar en las cartas que meten algo en tu mazo una carta emergente de lo que se mete», «el paréntesis como que confunde»,
    /// «Dagas ocultas no se ve el ataque del todo claro y no sé si pase con otros efectos», «poner las reliquias doradas con un filtro»,
    /// «inicias con mucho dinero y ganar dinero cuesta mucho», «los primeros pisos [son] muy fáciles».
    /// </summary>
    public sealed class EverythingIsShownTests
    {
        private const BindingFlags F = BindingFlags.Instance | BindingFlags.NonPublic | BindingFlags.Public;
        [SetUp] public void ResetTuning() => Tuning.Reset();
        [TearDown] public void RestoreTuning() => Tuning.Reset();

        private static GameContext game;
        private static GameContext Game()
        {
            if (game != null) return game;
            var render = new NullRender(); var art = new Art(render, new FileAssets()); art.LoadCore();
            return game = new GameContext(new Canvas(render), art, new SoundPlayer(null), new Preferences(), null) { Data = new GameData(new FileAssets()) };
        }
        private static CardDefinition Card(string id) => RunContent.Cards.First(c => c.Id == id).Copy();

        // ------------------------------------------------------------------ what a card puts in the deck

        [Test] public void ACardThatBringsCardsShowsThemBesideIt()
        {
            foreach (var (id, made) in new[] { ("r_dagas_ocultas", "t_daga_oculta"), ("r_maestra_de_dagas", "t_daga_oculta"), ("r_lanzar_la_daga", "t_daga_oculta"), ("r_sombra_esquiva", "t_daga_oculta"),
                ("r_baraja_de_cuchillos", "t_daga_oculta"), ("r_desenvainar", "t_daga_oculta"), ("wr_golpe_imprudente", "status_herida"), ("wr_tragarse_el_dolor", "status_herida"), ("wr_el_martirio", "status_herida"),
                ("m_herencia_maldita", "status_herida"), ("wr_dolor_util", "status_herida"), ("mg_huevo_de_dragon", "t_dragon"), ("m_los_cinco_sellos", "t_sello"), ("mg_grimorio_viviente", StrategyContent.Page) })
            {
                var tip = Tooltip.Card(Game(), Card(id), 0);
                Assert.That(tip.Cards.Select(c => c.Card.Id), Does.Contain(made), id);
                Assert.That(tip.Cards.All(c => c.How.Length > 3), Is.True, id);
                var (w, _) = Tooltip.Size(Game(), tip); Assert.That(w, Is.GreaterThan(Tooltip.MainW), id + ": the card has its own column");
            }
            Assert.That(CardMakes.Of(Card("m_primer_deseo")).Select(c => c.Card.Id), Is.EqualTo(new[] { "t_segundo_deseo", "t_ultimo_deseo" }), "a chain shows where it ends");
            Assert.That(Tooltip.Card(Game(), Card("a_golpe_pesado"), 0).Cards, Is.Empty);
        }

        /// <summary>Whatever a card brings when it is played is one of the cards its explanation shows.</summary>
        [Test] public void NoCardBringsSomethingItsExplanationDoesNotShow()
        {
            var wrong = new List<string>();
            foreach (var card in RunContent.Cards)
            {
                var state = Fight(card, out _); var k = state.Hand.ToList().FindIndex(c => c.Id == card.Id); if (k < 0 || !state.CanPlay(k)) continue;
                state.Filming = true; state.Play(k, 0);
                foreach (var made in state.MadeCards) if (CardMakes.Of(card).All(m => m.Card.Id != made.Card.Id) && (card.Id != "m_buenas_noticias" || made.Card.Id == StrategyContent.Wound))   // the others are any card in the game
                        wrong.Add(card.Id + " → " + made.Card.Id);
            }
            Assert.That(wrong.Distinct(), Is.Empty);
        }

        [Test] public void TheRelicsThatBringCardsShowThemToo()
        {
            foreach (var (tag, made) in new[] { ("dagger_pouch", "t_daga_oculta"), ("juggler_sheath", "t_daga_oculta"), ("singular_locket", "t_daga_oculta"), ("cursed_contract", "status_herida"), ("bookmark", StrategyContent.Page) })
            {
                var relic = RunContent.Relics.First(r => r.Tag == tag);
                Assert.That(Tooltip.Relic(Game(), relic, ChromaKind.None).Cards.Select(c => c.Card.Id), Does.Contain(made), tag);
            }
        }

        // ------------------------------------------------------------------ the numbers

        [Test] public void TheSumOfANumberHasItsOwnBoxAndNoParenthesis()
        {
            var card = RunContent.Cards.First(c => c.Damage.Value > 0 && c.Block > 0 && c.TurnPart == null);
            Tooltip.Card(Game(), card, 7, 3).Panels.ForEach(p => Assert.That(p.Title, Does.Not.StartWith("De dónde"), "off until she asks for it (user, 2026-12-25)"));
            Game().Prefs.ShowSums = true; var tip = Tooltip.Card(Game(), card, 7, 3, 0, new[] { ("tu Ataque", (Big)4), ("tu Fuerza", (Big)3) });
            Assert.That(tip.Lines.Any(l => l.Contains(" base") || l.Contains("bonus")), Is.False);
            var sums = tip.Panels.Single(p => p.Title.StartsWith("De dónde sale"));
            Assert.That(sums.Lines[0], Does.Contain(card.Damage.Value + " de la carta + 4 de tu Ataque + 3 de tu Fuerza"));
            Assert.That(sums.Lines[1], Does.Contain(card.Block + " de la carta + 3 de tu Destreza"));
            Assert.That(Tooltip.Card(Game(), card, 0).Panels.Any(p => p.Title.StartsWith("De dónde sale")), Is.False, "nothing is added: nothing to explain"); Game().Prefs.ShowSums = false;
        }

        [Test] public void NoNumberIsExplainedInTheMiddleOfTheEffects()
        {
            foreach (var card in RunContent.Cards)
            {
                var tip = Tooltip.Card(Game(), card, 9, 9); Assert.That(tip.Listed, Is.True);
                Assert.That(tip.Lines.Any(l => l.TrimStart().StartsWith("(")), Is.False, card.Id);
                // "Agotar." has a box of its own: the notes of the card never hang from it
                var bare = tip.Lines.FindIndex(l => l.Length > 0 && !l.Contains(' ') && !l.StartsWith("[["));
                if (bare >= 0 && Game().Data.Card(card).Notes.Length > 0) Assert.That(tip.Lines.IndexOf("  " + Game().Data.Card(card).Notes[0]), Is.LessThan(bare).Or.EqualTo(0), card.Id);
            }
        }

        // ------------------------------------------------------------------ every card leaves a sign

        private static CombatState Fight(CardDefinition card, out HeroKind hero)
        {
            hero = card.ClassId == "mage" ? HeroKind.Mage : card.ClassId == "rogue" ? HeroKind.Rogue : HeroKind.Warrior; var starter = RunContent.StarterDeck(hero);
            var foes = new List<EnemyState> { EnemyCatalog.Create("babosa", 1, "e0", 60), EnemyCatalog.Create("gusano", 1, "e1", 60) };
            var state = new CombatState(HeroDefinition.For(hero), new[] { card.WithInnate(), starter.First(c => c.Block > 0).WithInnate() }.Concat(starter).Concat(starter), 7, -1, foes, relics: new List<OwnedRelic>());
            typeof(CombatState).GetProperty("Mana").SetValue(state, (Big)4); typeof(CombatState).GetProperty("Hp").SetValue(state, (Big)30);
            return state;
        }
        private static T Get<T>(object from, string field) => (T)from.GetType().GetField(field, F).GetValue(from);

        /// <summary>What appears on the screen while <paramref name="act"/> is shown.</summary>
        private sealed class Watch
        {
            public readonly List<string> Words = new List<string>(); public readonly List<(string kind, float x)> Lights = new List<(string, float)>();
            private readonly HashSet<object> seen = new HashSet<object>(); private readonly CombatScene scene;
            private readonly IList lights, words;
            public Watch(CombatScene scene)
            {
                this.scene = scene; lights = Get<IList>(Get<object>(scene, "combatFx"), "list"); words = Get<IList>(Get<object>(scene, "fx"), "effects");
                foreach (var o in lights) seen.Add(o); foreach (var o in words) seen.Add(o); foreach (var b in Get<ActionBanners>(scene, "banners").Active) seen.Add(b);
            }
            public void Look()
            {
                foreach (var o in lights) if (seen.Add(o)) { var r = Get<RectF>(o, "Rect"); Lights.Add((Get<object>(o, "Kind").ToString(), r.W > 0 ? r.CenterX : Get<(float x, float y)>(o, "To").x)); }
                foreach (var o in words) if (seen.Add(o) && Get<string>(o, "Text") is string text) Words.Add(text);
                foreach (var b in Get<ActionBanners>(scene, "banners").Active) if (seen.Add(b)) Words.Add(b.Title + ": " + b.Detail);
            }
            public void Run(float seconds) { for (var t = 0f; t < seconds; t += 1f / 60f) { scene.Update(1f / 60f); Look(); } }
        }
        private static void Draw(CombatScene scene) { var g = Game(); g.Canvas.BeginFrame(); scene.Draw(g.Canvas); g.Canvas.EndFrame(); }

        [TestCase(ChromaKind.None), TestCase(ChromaKind.Golden)] public void EveryCardLeavesASignOnTheScreen(ChromaKind chroma)
        {
            var mute = new List<string>();
            foreach (var card in RunContent.Cards)
            {
                var state = Fight(chroma == ChromaKind.None ? card : card.WithChroma(chroma), out _); var scene = new CombatScene(Game(), state, new List<OwnedRelic>());
                Draw(scene); for (var i = 0; i < 90; i++) scene.Update(1f / 60f); Draw(scene);
                var k = state.Hand.ToList().FindIndex(c => c.Id == card.Id); if (k < 0 || !state.CanPlay(k) || state.PlayBlock(state.Hand[k]) != "") continue;
                var hp = state.Enemies.Select(e => e.Hp).ToArray(); var ids = state.Enemies.Select(e => e.Id).ToArray(); var life = state.Hp; var rects = Get<List<IRect>>(scene, "enemyRects").ToList();
                var watch = new Watch(scene); typeof(CombatScene).GetMethod("DoPlayCard", F).Invoke(scene, new object[] { k, (int?)0 }); watch.Look(); watch.Run(chroma == ChromaKind.None ? 2.5f : 4f);
                if (watch.Words.All(w => w.StartsWith("Lanzamiento") || w.StartsWith("¡x")) && watch.Lights.Count == 0) mute.Add(card.Id + ": nada");
                for (var i = 0; i < ids.Length && i < state.Enemies.Count && i < rects.Count; i++)
                    if (state.Enemies[i].Id == ids[i] && state.Enemies[i].Hp < hp[i] && !watch.Lights.Any(l => (l.kind == "Slash" || l.kind == "Impact" || l.kind == "Blade") && Math.Abs(l.x - rects[i].CenterX) < 90))
                        mute.Add(card.Id + ": golpe que no se ve");
                if (state.PaidLife > 0 && !watch.Words.Any(w => w.StartsWith("Pagas"))) mute.Add(card.Id + ": vida pagada");
                if (state.Hp > life && !watch.Words.Any(w => w.StartsWith("+"))) mute.Add(card.Id + ": vida ganada");
            }
            Assert.That(mute, Is.Empty);
        }

        // ------------------------------------------------------------------ what strikes by itself

        [Test] public void TheRainOfSteelFallsOnEveryEnemyEachTurnAndTakesItsLifeWhenItLands()
        {
            var state = Fight(Card("r_tormenta_de_acero"), out _); var scene = new CombatScene(Game(), state, new List<OwnedRelic>()); Draw(scene); for (var i = 0; i < 90; i++) scene.Update(1f / 60f); Draw(scene);
            typeof(CombatScene).GetMethod("DoPlayCard", F).Invoke(scene, new object[] { state.Hand.ToList().FindIndex(c => c.Id == "r_tormenta_de_acero"), (int?)0 });
            for (var i = 0; i < 120; i++) scene.Update(1f / 60f); Draw(scene);
            var watch = new Watch(scene); typeof(CombatScene).GetMethod("DoEndTurn", F).Invoke(scene, null); watch.Look(); watch.Run(8f);
            var rects = Get<List<IRect>>(scene, "enemyRects");
            foreach (var rect in rects) Assert.That(watch.Lights.Count(l => l.kind == "Blade" && Math.Abs(l.x - rect.CenterX) < 90), Is.GreaterThanOrEqualTo(4));
            Assert.That(watch.Words.Any(w => w.StartsWith("Tormenta de Acero: ")), Is.True);
        }

        [Test] public void TheDaggersThatEnterThePileFlyIntoIt()
        {
            var state = Fight(Card("r_dagas_ocultas"), out _); var scene = new CombatScene(Game(), state, new List<OwnedRelic>()); Draw(scene); for (var i = 0; i < 90; i++) scene.Update(1f / 60f); Draw(scene);
            var watch = new Watch(scene); typeof(CombatScene).GetMethod("DoPlayCard", F).Invoke(scene, new object[] { state.Hand.ToList().FindIndex(c => c.Id == "r_dagas_ocultas"), (int?)null });
            Assert.That(Get<IList>(scene, "entering").Count, Is.EqualTo(3)); Draw(scene); watch.Look(); watch.Run(3f); Draw(scene);
            Assert.That(watch.Words, Does.Contain("+3 Daga Oculta")); Assert.That(Get<IList>(scene, "entering"), Is.Empty);
        }

        // ------------------------------------------------------------------ gold and diamond, the back and the packs

        private static byte[] Picture(string key) => File.ReadAllBytes(Path.Combine(Clips.Root, key + ".png"));
        private static (int w, int h) SizeOf(string key) { var b = Picture(key); int At(int i) => b[i] << 24 | b[i + 1] << 16 | b[i + 2] << 8 | b[i + 3]; return (At(16), At(20)); }

        [Test] public void GoldenAndDiamondRelicsAndPacksHaveTheirOwnPictures()
        {
            foreach (var (plain, chromas) in new[] { ("Relics/relics", new[] { "Relics/relics_golden", "Relics/relics_diamond" }) }
                .Concat(new[] { "acero", "escudo", "magia", "epico" }.Select(t => ("Cards/Packs/pack_" + t, new[] { "Cards/Packs/pack_" + t + "_golden", "Cards/Packs/pack_" + t + "_diamond" }))))
                foreach (var chroma in chromas)
                {
                    Assert.That(SizeOf(chroma), Is.EqualTo(SizeOf(plain)), chroma + ": the same places");
                    Assert.That(Picture(chroma), Is.Not.EqualTo(Picture(plain)), chroma);
                }
            Assert.That(SizeOf("Cards/back"), Is.EqualTo((280, 388)));
        }

        // ------------------------------------------------------------------ money and the first floors

        [Test] public void ARunBeginsWithLittleGoldAndEveryFightPays()
        {
            var run = new RunState(HeroKind.Warrior, 5, EnemyRoster.Expanded);
            Assert.That(run.Gold, Is.EqualTo((Big)Tuning.DefaultStartingGold)); Assert.That(run.Gold, Is.InRange((Big)250, (Big)350), "a themed pull, a pack and a card (user, 2026-12-27: more gold)");
            foreach (var foe in EnemyCatalog.Regulars) Assert.That(run.CombatGold(new[] { EnemyCatalog.Create(foe.Ai, 1, "e") }), Is.InRange((Big)30, (Big)70), foe.Ai + ": some two fights buy a relic");
        }

        [Test] public void ASavedPurseOfBeforeBecomesTheNewOne()
        {
            DevSettings.Apply(Json.Parse("{\"starting_gold\": 2000}")); Assert.That(Tuning.Current.StartingGold, Is.EqualTo(Tuning.DefaultStartingGold));
            DevSettings.Apply(Json.Parse("{\"starting_gold\": 750}")); Assert.That(Tuning.Current.StartingGold, Is.EqualTo(750), "a purse chosen by hand stays");
            DevSettings.Apply(Json.Parse("{\"economy\": 2, \"starting_gold\": 2000}")); Assert.That(Tuning.Current.StartingGold, Is.EqualTo(2000), "also 2 000, when it is chosen now");
        }
    }
}
