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
    /// User, 2026-12-24: «el texto se cambia de tamaño y no sale completo […] no queda claro lo que está haciendo el usuario o lo que están haciendo
    /// los enemigos sobre ti […] que haya indicadores visuales que se agrupen de manera correcta donde tengan que ir». Every card is written whole
    /// and in the same letters; no word of the fight covers another; the enemies act one after another and each change is shown when its cause is.
    /// </summary>
    public sealed class CombatClarityTests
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
        private static IEnumerable<CardDefinition> EveryCard()
        {
            foreach (var c in RunContent.Cards) yield return c;
            foreach (var hero in new[] { HeroKind.Warrior, HeroKind.Mage, HeroKind.Rogue })
                foreach (var c in RunContent.StarterDeck(hero).GroupBy(c => c.Id).Select(x => x.First())) yield return c;
        }
        private static CardDefinition Card(string id) => EveryCard().First(c => c.Id == id).Copy();

        // ------------------------------------------------------------------ the text of the cards

        [Test] public void EveryCardIsWrittenWholeAndInTheSameLetters()
        {
            var g = Game(); var bad = new List<string>();
            foreach (var card in EveryCard())
                foreach (var (how, c) in new[] { ("normal", card), ("mejorada", card.Upgrade()), ("dorada", card.WithChroma(ChromaKind.Golden)), ("diamante", card.WithChroma(ChromaKind.Diamond)) })
                    foreach (var mask in new[] { 0u, uint.MaxValue })
                    {
                        var layout = CardWidget.LayoutText(g, c, c.Damage.Value, c.Block, mask);
                        if (!layout.Whole || layout.Lines.Count > 0 && layout.Font != g.Fonts.Card) bad.Add(card.Id + " (" + how + ", " + layout.Lines.Count + " líneas)");
                    }
            Assert.That(bad.Distinct(), Is.Empty, string.Join(", ", bad.Distinct()));
        }

        [Test] public void TheTextStaysWholeWithMonstrousNumbers()
        {
            var g = Game(); var huge = Big.One * 1234567890 * 1234567890 * 1234567890; var cut = new List<string>();
            foreach (var card in EveryCard())
                if (!CardWidget.LayoutText(g, card, card.Damage.Value > 0 ? huge : 0, card.Block > 0 ? huge : 0, uint.MaxValue).Whole) cut.Add(card.Id);
            Assert.That(cut, Is.Empty);
        }

        // ------------------------------------------------------------------ the fight

        private static CombatScene Fight(HeroKind hero, string[] foes, params string[] cards)
        {
            var run = new RunState(hero, 42, EnemyRoster.Expanded);
            var enemies = foes.Select((id, i) => EnemyCatalog.Create(id, 1, id + i)).ToList();
            var state = run.CreateCombat(enemies);
            var scene = new CombatScene(Game(), state, run.OwnedRelics);
            Frames(scene, 40);
            var hand = (List<CardDefinition>)typeof(CombatState).GetField("hand", F).GetValue(state);
            hand.Clear(); foreach (var id in cards) hand.Add(Card(id));
            typeof(CombatState).GetProperty("Mana").SetValue(state, (Big)20);
            Frames(scene, 30);
            return scene;
        }
        private static void Draw(CombatScene scene) { var g = Game(); g.Canvas.BeginFrame(); scene.Draw(g.Canvas); g.Canvas.EndFrame(); }
        private static void Frames(CombatScene scene, int n, Action each = null) { for (var i = 0; i < n; i++) { scene.Update(1f / 60f); if (each != null || i % 10 == 0) Draw(scene); each?.Invoke(); } }
        private static void Play(CombatScene scene, int index, int? target) => typeof(CombatScene).GetMethod("DoPlayCard", F).Invoke(scene, new object[] { index, target });
        private static void EndTurn(CombatScene scene) => typeof(CombatScene).GetMethod("DoEndTurn", F).Invoke(scene, null);
        private static T Get<T>(CombatScene scene, string field) => (T)typeof(CombatScene).GetField(field, F).GetValue(scene);
        private static TurnFrame Shown(CombatScene scene) => Get<TurnFrame>(scene, "shownFrame");

        private static void NoWordCoversAnother(CombatScene scene, string when)
        {
            var boxes = Get<FxLayer>(scene, "fx").Boxes();
            for (var i = 0; i < boxes.Count; i++)
                for (var j = i + 1; j < boxes.Count; j++)
                {
                    var (a, b) = (boxes[i].box, boxes[j].box);
                    var over = Math.Min(Math.Min(a.Right, b.Right) - Math.Max(a.X, b.X), Math.Min(a.Bottom, b.Bottom) - Math.Max(a.Y, b.Y));
                    Assert.That(over, Is.LessThanOrEqualTo(3f), when + ": «" + boxes[i].text + "» y «" + boxes[j].text + "»");
                }
        }

        [Test] public void NoWordOfTheFightCoversAnother()
        {
            foreach (var (hero, cards) in new[] {
                (HeroKind.Mage, new[] { "mg_convergencia", "mg_desbordar", "mg_avalancha", "mg_familiar_de_ceniza" }),
                (HeroKind.Warrior, new[] { "a_furia", "wr_voluntad_hierro", "e_baluarte" }),
                (HeroKind.Rogue, new[] { "ep_tormenta_veneno", "r_contagio", "r_maestra_de_dagas" }) })
            {
                var scene = Fight(hero, new[] { "sapo", "escarabajo", "rata" }, cards);
                foreach (var id in cards)
                {
                    var k = scene.State.Hand.ToList().FindIndex(c => c.Id == id); if (k < 0 || scene.State.Finished) continue;
                    Play(scene, k, 0); Frames(scene, 50, () => NoWordCoversAnother(scene, id));
                }
                Frames(scene, 200, () => NoWordCoversAnother(scene, hero.ToString()));
                if (scene.State.Finished) continue;
                EndTurn(scene); Frames(scene, 360, () => NoWordCoversAnother(scene, hero + ", turno enemigo"));
            }
        }

        [Test] public void TheEnemiesActOneAfterAnotherAndLifeFallsWithEachBlow()
        {
            var scene = Fight(HeroKind.Warrior, new[] { "rata", "cuervo", "sapo" }, "a_furia");
            var state = scene.State; var full = state.Hp; var intents = state.Enemies.Select(e => e.Intent).ToList(); var order = new List<string>(); var lives = new List<Big> { full };
            var ask = typeof(CombatScene).GetMethod("ShownIntent", F);
            EndTurn(scene);
            Assert.That(state.Hp, Is.LessThan(full), "the rules have already resolved the turn");
            Assert.That(scene.TurnPlaying, Is.True); Assert.That(Shown(scene).Hp, Is.EqualTo(full), "but no blow has landed on the screen");
            for (var i = 0; i < 1200 && scene.TurnPlaying; i++)
            {
                scene.Update(1f / 60f); if (i % 6 == 0) Draw(scene);
                if (!scene.TurnPlaying) break;
                var acting = new List<string>();
                for (var k = 0; k < state.Enemies.Count; k++)
                {
                    var (intent, _, acts, _) = ((EnemyIntent, Big, bool, float))ask.Invoke(scene, new object[] { state.Enemies[k] });
                    if (acts) acting.Add(state.Enemies[k].Id);
                    if (intent != null) Assert.That(intent, Is.SameAs(intents[k]), "over an enemy, what it had announced; never yet what it will do next turn");
                }
                Assert.That(acting.Count, Is.LessThanOrEqualTo(1), "one at a time");
                if (acting.Count == 1 && (order.Count == 0 || order[order.Count - 1] != acting[0])) order.Add(acting[0]);
                var hp = Shown(scene).Hp; Assert.That(hp, Is.LessThanOrEqualTo(lives[lives.Count - 1])); if (hp != lives[lives.Count - 1]) lives.Add(hp);
            }
            Assert.That(order, Is.EqualTo(state.Enemies.Select(e => e.Id)), "all three, in their order");
            Assert.That(lives.Count, Is.GreaterThan(2), "a step down for every blow"); Assert.That(lives[lives.Count - 1], Is.EqualTo(state.Hp));
        }

        [Test] public void NothingIsPlayedWhileTheEnemiesActAndAClickHurriesThem()
        {
            float Seconds(bool click)
            {
                var scene = Fight(HeroKind.Warrior, new[] { "rata", "cuervo", "sapo" }, "a_furia"); EndTurn(scene); var t = 0f;
                if (click) { Frames(scene, 6); t += .1f; scene.HandleEvent(new InputEvent(EventType.MouseDown, 640, 300, 1)); }
                while (scene.TurnPlaying && t < 30f) { scene.Update(1f / 60f); t += 1f / 60f; }
                return t;
            }
            var calm = Seconds(false); var hurried = Seconds(true);
            Assert.That(calm, Is.LessThan(6f), "three enemies"); Assert.That(hurried, Is.LessThan(calm * .55f));
        }

        [Test] public void AReactionTakesItsLifeWhenItsElementsClash()
        {
            var scene = Fight(HeroKind.Mage, new[] { "sapo", "escarabajo" }, "mg_convergencia"); var toad = scene.State.Enemies[0];
            toad.Statuses.Add(StatusKind.Fire, 2); Frames(scene, 5); var hp = toad.Hp; Play(scene, 0, 0);
            Assert.That(toad.Hp, Is.LessThan(hp)); var held = Get<List<(string id, Big lost, float at)>>(scene, "heldLoss");
            Assert.That(held.Where(h => h.id == toad.Id).Aggregate(Big.Zero, (n, h) => n + h.lost), Is.EqualTo(hp - toad.Hp), "the bar still shows it all");
            Frames(scene, 240); Assert.That(held.Any(h => h.id == toad.Id), Is.False);
        }

        [Test] public void ABannerIsNeverRepeatedNorCut()
        {
            var banners = new ActionBanners(); banners.Add("buff", "Vapor: Fuego + Agua", "Regla"); banners.Add("buff", "Vapor: Fuego + Agua", "Regla", .5f);
            Assert.That(banners.Active.Count, Is.EqualTo(1));
            var g = Game();
            foreach (var d in EnemyCatalog.Definitions.Concat(EnemyCatalog.ExpansionDefinitions).Concat(EnemyCatalog.Floor2Definitions).Concat(EnemyCatalog.Floor3Definitions).Concat(EnemyCatalog.Floor4Definitions)) Assert.That(RichText.Lines(g.Data.Glossary, d.Name + " usa un movimiento de nombre largo", g.Fonts.Get(16), ActionBanners.Width - 60, Rgba.White).Length, Is.InRange(1, 3), d.Name);
        }

        [Test] public void AGoldenCardWaitsForTheReactionsOfItsFirstCast()
        {
            var scene = Fight(HeroKind.Mage, new[] { "sapo", "escarabajo" }); Frames(scene, 200); var hand = (List<CardDefinition>)typeof(CombatState).GetField("hand", F).GetValue(scene.State);
            hand.Add(Card("mg_convergencia").WithChroma(ChromaKind.Golden)); foreach (var e in scene.State.Enemies) e.Statuses.Add(StatusKind.Fire, 2); Frames(scene, 5);
            Play(scene, 0, 0); var starts = Get<List<float>>(scene, "castAt");
            Assert.That(starts.Count, Is.EqualTo(2)); Assert.That(starts[1] - starts[0], Is.GreaterThan(1.2f), "two reactions on each enemy, one after another");
            var show = Get<ReactionShow>(scene, "reactionShow");
            Frames(scene, 330, () => NoWordCoversAnother(scene, "dorada")); Assert.That(show.Busy, Is.False);
        }
    }
}
