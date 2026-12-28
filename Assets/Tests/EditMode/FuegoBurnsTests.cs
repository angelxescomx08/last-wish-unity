using System.Collections.Generic;
using System.Linq;
using System.Reflection;
using LastWish.Domain;
using LastWish.Presentation;
using NUnit.Framework;

namespace LastWish.Tests
{
    /// <summary>User, 2026-12-25: «meterlo ahí y que tape la animación de la carta queda un poco extraño» and «se sigue sin ver mucho y como que no se entiende» (the element of a card is a plaque on the bar of its frame, with its name) and «con el fuego no se aprecia ver que
    /// el fuego es el que está infligiendo daño al final del turno» (it burns in a moment of its own, with its flames, its icon and its name).</summary>
    public sealed class FuegoBurnsTests
    {
        private const BindingFlags F = BindingFlags.Instance | BindingFlags.NonPublic;
        [SetUp] public void ResetTuning() => Tuning.Reset();
        [TearDown] public void RestoreTuning() => Tuning.Reset();
        private static GameContext shared;
        private static GameContext Game()
        {
            if (shared != null) return shared; var render = new NullRender(); var art = new Art(render, new FileAssets()); art.LoadCore();
            return shared = new GameContext(new Canvas(render), art, new SoundPlayer(null), new Preferences(), null) { Data = new GameData(new FileAssets()) };
        }
        private static EnemyState Foe(string ai, int n, params (StatusKind kind, int stacks)[] with) { var e = EnemyCatalog.Create(ai, 3, ai + n); foreach (var (k, s) in with) e.Statuses.Add(k, s); return e; }
        private static CombatState Fight(params EnemyState[] foes) => new CombatState(HeroDefinition.For(HeroKind.Mage), RunContent.StarterDeck(HeroKind.Mage).ToList(), 7, -1, foes.ToList());

        // ------------------------------------------------------------------ the rules leave it a moment of its own

        [Test] public void TheFuegoHasItsOwnMomentAndTakesWhatItTook()
        {
            var plain = Fight(Foe("rata", 0, (StatusKind.Fire, 6)), Foe("sapo", 1), Foe("cuervo", 2, (StatusKind.Fire, 9), (StatusKind.Frozen, 1))); var filmed = plain.Clone(); filmed.Filming = true; plain.EndTurn(); filmed.EndTurn();
            Assert.That(filmed.Enemies.Select(e => e.Hp), Is.EqualTo(plain.Enemies.Select(e => e.Hp)), "looking changes nothing"); Assert.That(filmed.Hp, Is.EqualTo(plain.Hp));
            var film = filmed.Film.ToList(); TurnMoment[] Of(int actor) => film.Where(f => f.Actor == actor && f.Moment != TurnMoment.Blow).Select(f => f.Moment).ToArray();
            Assert.That(Of(0), Is.EqualTo(new[] { TurnMoment.Acted, TurnMoment.Burned, TurnMoment.Settled })); Assert.That(Of(1), Is.EqualTo(new[] { TurnMoment.Acted }), "no Fuego, no fire"); Assert.That(Of(2), Is.EqualTo(new[] { TurnMoment.Frozen, TurnMoment.Burned }));
            foreach (var (actor, fire) in new[] { (0, 6), (2, 9) })
            {
                var at = film.FindIndex(f => f.Actor == actor && f.Moment == TurnMoment.Burned); Assert.That(film[at - 1].EnemyHp[actor] - film[at].EnemyHp[actor], Is.EqualTo((Big)fire));
                for (var k = 0; k < 3; k++) if (k != actor) Assert.That(film[at].EnemyHp[k], Is.EqualTo(film[at - 1].EnemyHp[k]), "and nothing else happens then");
            }
        }

        // ------------------------------------------------------------------ and the screen tells it

        [Test] public void TheScreenSaysThatItWasTheFuego()
        {
            var g = Game(); var s = Fight(Foe("rata", 0, (StatusKind.Fire, 6)), Foe("cuervo", 1, (StatusKind.Poison, 5))); var hp = s.Enemies[0].Hp; var scene = new CombatScene(g, s, new List<OwnedRelic>(), floor: 9);
            void Frame() { scene.Update(1 / 60f); g.Canvas.BeginFrame(); scene.Draw(g.Canvas); g.Canvas.EndFrame(); } for (var i = 0; i < 150; i++) Frame();
            var fx = (FxLayer)typeof(CombatScene).GetField("fx", F).GetValue(scene); var ablaze = typeof(CombatScene).GetMethod("Ablaze", F); var bar = typeof(CombatScene).GetMethod("ShownBar", F); var enemy = s.Enemies[0];
            Big Shown() { var got = ((Big hp, Big block)?)bar.Invoke(scene, new object[] { enemy, null, null }); return got.HasValue ? got.Value.hp : enemy.Hp; }
            scene.HandleEvent(new InputEvent(EventType.KeyDown, key: Key.E)); int first = -1, last = -1, named = -1, wounded = -1, sick = -1, dropped = -1;
            for (var i = 0; i < 900 && (i < 30 || scene.TurnPlaying); i++)
            {
                Frame(); var words = fx.Boxes().Select(b => b.text).ToList();
                if ((bool)ablaze.Invoke(scene, new object[] { enemy })) { if (first < 0) first = i; last = i; }
                if (named < 0 && words.Contains("Fuego −6")) named = i; if (wounded < 0 && words.Contains("-6")) wounded = i; if (sick < 0 && words.Contains("Veneno −5")) sick = i; if (dropped < 0 && scene.TurnPlaying && Shown() == hp - 6) dropped = i;
            }
            Assert.That(first, Is.GreaterThan(0), "it burns"); Assert.That(last - first, Is.GreaterThan(30), "long enough to be seen"); foreach (var at in new[] { named, wounded, dropped }) Assert.That(at, Is.InRange(first + 5, last), "the name, the number and the life, once the flames have caught");
            Assert.That(sick, Is.GreaterThan(last), "the poison of the next one is told by its name too"); var entry = scene.Log.Entries.Single(e => e.Title == "Fuego"); Assert.That(entry.Targets.Single().Hp, Is.EqualTo((Big)6)); Assert.That(entry.Targets.Single().Name, Is.EqualTo(enemy.Definition.Name));
        }

        [Test] public void ItKillsAndNobodyIsLeftOnFire()
        {
            var g = Game(); var dying = Foe("rata", 0, (StatusKind.Fire, 40000)); var s = Fight(dying, Foe("sapo", 1, (StatusKind.Fire, 2))); var scene = new CombatScene(g, s, new List<OwnedRelic>(), floor: 9); var life = dying.Hp;
            void Frame() { scene.Update(1 / 60f); g.Canvas.BeginFrame(); scene.Draw(g.Canvas); g.Canvas.EndFrame(); } for (var i = 0; i < 150; i++) Frame();
            scene.HandleEvent(new InputEvent(EventType.KeyDown, key: Key.E)); for (var i = 0; i < 900 && (i < 30 || scene.TurnPlaying); i++) Frame();
            Assert.That(dying.Alive, Is.False); Assert.That(scene.TurnPlaying, Is.False); var entry = scene.Log.Entries.Single(e => e.Title == "Fuego"); Assert.That(entry.Targets.Select(t => (t.Hp, t.Died)), Is.EqualTo(new[] { (life, true), ((Big)2, false) }), "never more than the life it had");
            Assert.That(((System.Collections.ICollection)typeof(CombatScene).GetField("ablaze", F).GetValue(scene)).Count, Is.Zero);
        }

        // ------------------------------------------------------------------ the element of a card

        private static IEnumerable<CardDefinition> Elemental(GameContext g)
        {
            foreach (var card in RunContent.Cards.Concat(ComboContent.Tokens).Where(c => CardWidget.Applies(g, c).Count > 0)) foreach (var c in new[] { card, card.Upgrade(), card.WithChroma(ChromaKind.Golden), card.WithChroma(ChromaKind.Diamond) }) yield return c;
            CardDefinition C(string id) => RunContent.Cards.First(c => c.Id == id); var two = CardFusion.Fuse(C("mg_bola_fuego"), C("mg_ola")); yield return two; yield return CardFusion.Fuse(two, C("mg_piedra")); yield return CardFusion.Fuse(two, CardFusion.Fuse(C("mg_piedra"), C("mg_rafaga")));
        }

        [Test] public void ThePlaqueOfACardLeavesItsPictureAndItsWordsAlone()
        {
            var g = Game(); foreach (var card in Elemental(g))
            {
                var plaques = CardWidget.Plaques(g, card); Assert.That(plaques, Is.Not.Empty); var (_, y0, _, y1) = g.Art.CardArtZone(card.Rarity);
                for (var k = 0; k < plaques.Count; k++)
                {
                    var r = plaques[k].rect; Assert.That(r.X, Is.GreaterThanOrEqualTo(12), card.Id); Assert.That(r.Right, Is.LessThanOrEqualTo(CardWidget.CardW - 12), card.Id + ": inside the card"); if (k > 0) Assert.That(r.X, Is.GreaterThan(plaques[k - 1].rect.Right), "none covers another");
                    Assert.That(y1 * CardWidget.CardH - (r.Y - 1), Is.LessThanOrEqualTo((y1 - y0) * CardWidget.CardH * 0.07), card.Id + ": on the bar of the frame, not on the picture");
                    Assert.That(g.Fonts.Card.Width(plaques[k].said) / 2f + 14, Is.LessThan(r.W - 2), card.Id + ": its words fit");
                }
                // the first line is written from its capitals down: they start under the plaque
                var layout = CardWidget.LayoutText(g, card, card.Damage.Value, card.Block, 0); var top = layout.Lines.Min(l => l.y) + layout.Font.Ascent - (layout.Font.LineSize - 5); Assert.That(top / 2f, Is.GreaterThanOrEqualTo(CardWidget.PlaqueY + CardWidget.PlaqueH), card.Id);
            }
        }

        [Test] public void EveryElementACardAppliesIsSaidOnItsPlaque()
        {
            var g = Game(); var seen = 0; foreach (var card in RunContent.Cards)
            {
                var info = g.Data.Card(card); var plaques = CardWidget.Plaques(g, card); foreach (var (element, _, _) in info.Chips) Assert.That(plaques.Select(p => p.element), Does.Contain(element), card.Id); seen += plaques.Count;
                if (plaques.Count == 1 && info.Chips.Length == 1) Assert.That(plaques[0].said, Is.EqualTo(info.Chips[0].element + " +" + info.Chips[0].stacks), "with its name");
            }
            Assert.That(seen, Is.GreaterThan(20)); CardDefinition C(string id) => RunContent.Cards.First(c => c.Id == id); string[] Said(CardDefinition c) => CardWidget.Plaques(g, c).Select(p => p.said).ToArray();
            Assert.That(Said(CardFusion.Fuse(C("mg_bola_fuego"), C("mg_lengua_fuego"))), Is.EqualTo(new[] { "Fuego +4" }), "the same element twice is said once"); Assert.That(Said(CardFusion.Fuse(C("mg_bola_fuego"), C("mg_ola"))), Is.EqualTo(new[] { "+3", "+1" }));
            Assert.That(Said(CardFusion.Fuse(CardFusion.Fuse(C("mg_bola_fuego"), C("mg_ola")), CardFusion.Fuse(C("mg_piedra"), C("mg_rafaga")))), Is.EqualTo(new[] { "3", "1", "2", "1" }));
            // the ones that apply it with a rule of their own; what depends on a condition is not promised
            Assert.That(Said(C("mg_convergencia")), Is.EqualTo(new[] { "7", "7", "7", "7" })); Assert.That(Said(C("mg_gran_conjuncion")), Is.EqualTo(new[] { "2", "2", "2", "2" })); Assert.That(Said(C("mg_corazon_igneo")), Is.EqualTo(new[] { "Fuego +4" })); Assert.That(Said(C("mg_ventisca_eterna")), Is.EqualTo(new[] { "Agua +4" }));
            Assert.That(Said(ComboContent.Tokens.First(c => c.Id == ComboContent.Dragon)), Is.EqualTo(new[] { "Fuego +3" })); Assert.That(Said(C("mg_chispa_arcana")), Is.EqualTo(new[] { "Fuego +2" })); Assert.That(Said(C("a_furia")), Is.Empty);
        }

        /// <summary>The plaque is what the rules do: every sure element a card of the Mago leaves on an enemy that had none is on it, with that number.</summary>
        [Test] public void ThePlaqueIsWhatTheRulesDo()
        {
            var g = Game(); var tried = 0; foreach (var id in new[] { "mg_bola_fuego", "mg_ola", "mg_piedra", "mg_ciclon", "mg_ventisca_eterna" })
            {
                var s = new CombatState(HeroDefinition.For(HeroKind.Mage), new[] { RunContent.Cards.First(c => c.Id == id).Copy().WithInnate() }.Concat(RunContent.StarterDeck(HeroKind.Mage)).ToList(), 7, -1, new List<EnemyState> { Foe("golem", 0) }); var k = s.Hand.ToList().FindIndex(c => c.Id == id);
                var plaque = CardWidget.Applies(g, s.Hand[k]).Single(); s.Play(k, 0); var kind = ElementPreview.StatusOf(ElementPreview.Order.First(e => ElementPreview.Name(e) == plaque.element)); Assert.That(s.Enemies[0].Statuses[kind], Is.EqualTo(plaque.stacks), id); tried++;
            }
            Assert.That(tried, Is.EqualTo(5));
        }
    }
}
