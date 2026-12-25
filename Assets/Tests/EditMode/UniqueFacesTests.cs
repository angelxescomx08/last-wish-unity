using System;
using System.Linq;
using System.Reflection;
using LastWish.Domain;
using LastWish.Presentation;
using NUnit.Framework;

namespace LastWish.Tests
{
    /// <summary>How the one-of-a-kind cards and relics look (unique.json, CombatScene.Unique): their words fit the card, every
    /// piece has its picture, and the damage forecast knows about the banner, the duel, the truce and the rune.</summary>
    public sealed class UniqueFacesTests
    {
        private const BindingFlags F = BindingFlags.Instance | BindingFlags.NonPublic | BindingFlags.Public;
        private static GameContext game;
        private static GameContext Game()
        {
            if (game != null) return game;
            var render = new NullRender(); var art = new Art(render, new FileAssets()); art.LoadCore();
            return game = new GameContext(new Canvas(render), art, new SoundPlayer(null), new Preferences(), null) { Data = new GameData(new FileAssets()) };
        }
        private static CardDefinition Card(string id) => RunContent.Cards.Single(c => c.Id == id);

        /// <summary>In the usual letters, or in the narrow ones the card falls back to when it has more to say.</summary>
        [Test] public void EveryFaceFitsItsWords()
        {
            var g = Game(); var zone = Json.Obj(Json.Obj(g.Art.CardLayout.Get("zones")).Get("text"));
            double N(string key) => Json.Num(zone[key]);
            int w = MathX.Round((N("x1") - N("x0")) * CardWidget.CardW), h = MathX.Round((N("y1") - N("y0")) * CardWidget.CardH);
            var font = g.Fonts.Bold(Math.Max(8, MathX.Round(CardWidget.CardH * 0.052))); var small = g.Fonts.Tiny(Math.Max(8, MathX.Round(CardWidget.CardH * 0.052)));
            var over = new System.Collections.Generic.List<string>();
            foreach (var plain in RunContent.Cards.Concat(UniqueContent.Cards).GroupBy(c => c.Id).Select(c => c.First()))
                foreach (var card in new[] { plain, plain.Upgrade() })
                {
                    var words = CardWidget.AbilityLines(g, card, CardTotals.Damage(card), CardTotals.Block(card), 0);
                    var usual = words.Sum(line => RichText.Lines(g.Data.Glossary, line, font, w, Rgba.White).Count()); var narrow = words.Sum(line => RichText.Lines(g.Data.Glossary, line, small, w, Rgba.White).Count());
                    if (usual < 1 || usual * font.LineSize > h && narrow * small.LineSize > h) over.Add(card.Id + " " + card.Name + ": " + string.Join(" | ", words));
                }
            System.IO.File.WriteAllLines("/tmp/over.txt", over);
            Assert.That(over, Is.Empty);
        }

        [Test] public void EveryPieceHasItsPicture()
        {
            var g = Game();
            foreach (var card in UniqueContent.Cards) Assert.That(CardArtAnimations.For(g.Art, card.Id), Is.Not.Null, card.Id);
            foreach (var kind in new[] { "ataque", "habilidad" })
                Assert.That(CardArtAnimations.For(g.Art, UniqueContent.LearnedPrefix + kind), Is.SameAs(CardArtAnimations.For(g.Art, "mg_libro_de_monstruos")), "a learned card shows the book");
            var atlas = Json.Obj(Json.Parse(g.Art.ReadText("Relics/relics")));
            foreach (var relic in UniqueContent.Relics) Assert.That(atlas.ContainsKey(relic.Name), Is.True, relic.Name);
            var glossary = g.Data.Glossary;
            foreach (var kind in UniqueContent.StatusNames.Keys)
                Assert.That(g.Art.HasIcon(glossary.StatusIcon[glossary.StatusName[kind]]), Is.True, kind.ToString());
        }

        [Test] public void TheForecastKnowsWhatStopsABlow()
        {
            EnemyState Foe(string id) { var e = new EnemyState(id, new EnemyDefinition("fixture", "Objetivo", "wraith", 100, false), 1, 100); typeof(EnemyState).GetProperty("Intent").SetValue(e, new EnemyIntent(IntentKind.Attack, 8, 2, "Golpe", "hit")); return e; }
            int Shown(params string[] played)
            {
                var foes = new[] { Foe("a"), Foe("b") };
                var state = new CombatState(HeroDefinition.OriginalFor(HeroKind.Mage), played.Select(id => Card(id).WithInnate()).Concat(Enumerable.Range(0, 10).Select(i => new CardDefinition("filler", "Carta", 0, 0, 0))), 42, -1, foes, relics: new OwnedRelic[0]);
                typeof(CombatState).GetProperty("Mana").SetValue(state, (Big)9);
                foreach (var id in played) Assert.That(state.Play(state.Hand.ToList().FindIndex(c => c.Id == id), 0).Success, Is.True, id);
                return ((Big)typeof(CombatScene).GetMethod("IncomingDamage", F).Invoke(new CombatScene(Game(), state, new OwnedRelic[0]), null)).Count();
            }
            Assert.That(Shown(), Is.EqualTo(32), "two enemies, two blows of 8 each");
            Assert.That(Shown("wr_duelo_a_muerte"), Is.EqualTo(16), "only the rival");
            Assert.That(Shown("wr_estandarte_clavado"), Is.EqualTo(8), "20 of life stop three blows");
            Assert.That(Shown("e_tregua"), Is.EqualTo(0));
            Assert.That(Shown("r_hacerse_la_muerta"), Is.EqualTo(0));
        }
    }
}
