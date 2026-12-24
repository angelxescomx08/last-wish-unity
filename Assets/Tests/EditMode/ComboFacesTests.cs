using System;
using System.Linq;
using System.Reflection;
using LastWish.Domain;
using LastWish.Presentation;
using NUnit.Framework;

namespace LastWish.Tests
{
    /// <summary>How the combo cards and relics look (combo.json, CombatScene.Combo): their words fit the card, every piece (the tokens
    /// too) has its picture, everything they do by themselves is said, and the forecast knows about the Corazón de Cristal.</summary>
    public sealed class ComboFacesTests
    {
        private const BindingFlags F = BindingFlags.Instance | BindingFlags.Static | BindingFlags.NonPublic | BindingFlags.Public;
        private static GameContext game;
        private static GameContext Game()
        {
            if (game != null) return game;
            var render = new NullRender(); var art = new Art(render, new FileAssets()); art.LoadCore();
            return game = new GameContext(new Canvas(render), art, new SoundPlayer(null), new Preferences(), null) { Data = new GameData(new FileAssets()) };
        }
        private static CardDefinition[] All => ComboContent.Cards.Concat(ComboContent.Tokens).ToArray();

        [Test] public void EveryFaceFitsItsWords()
        {
            var g = Game(); var zone = Json.Obj(Json.Obj(g.Art.CardLayout.Get("zones")).Get("text"));
            double N(string key) => Json.Num(zone[key]);
            int w = MathX.Round((N("x1") - N("x0")) * CardWidget.CardW), h = MathX.Round((N("y1") - N("y0")) * CardWidget.CardH);
            var font = g.Fonts.Bold(Math.Max(8, MathX.Round(CardWidget.CardH * 0.052)));
            foreach (var plain in All)
                foreach (var card in new[] { plain, plain.Upgrade() })
                {
                    var lines = CardWidget.AbilityLines(g, card, CardTotals.Damage(card), CardTotals.Block(card), 0)
                        .Sum(line => RichText.Lines(g.Data.Glossary, line, font, w, Rgba.White).Count());
                    Assert.That(lines * font.LineSize, Is.InRange(1, h), card.Name + ": " + string.Join(" | ", CardWidget.AbilityLines(g, card, CardTotals.Damage(card), CardTotals.Block(card), 0)));
                }
        }

        [Test] public void EveryFaceAgreesWithItsRules()
        {
            var g = Game();
            foreach (var card in All)
            {
                var info = g.Data.Cards[card.Id];
                Assert.That((info.Name, info.Cost, info.Rarity, info.Class, info.Theme, info.Type), Is.EqualTo((card.Name, card.Cost, card.Rarity, card.ClassId, card.Theme, CardDesign.TypeName(card.Kind))), card.Id);
                Assert.That(info.Exhaust, Is.EqualTo(ComboContent.Exhausts(card.Id)), card.Id); Assert.That(info.Unplayable, Is.EqualTo(ComboContent.Unplayable(card.Id)), card.Id);
            }
            foreach (var relic in ComboContent.Relics) { var info = g.Data.Relic(relic.Tag); Assert.That((info.Name, info.Description, info.Rarity, info.Class), Is.EqualTo((relic.Name, relic.Description, relic.Rarity, relic.ClassId))); }
        }

        [Test] public void EveryPieceHasItsPicture()
        {
            var g = Game();
            foreach (var card in All) Assert.That(CardArtAnimations.For(g.Art, card.Id), Is.Not.Null, card.Id);
            var atlas = Json.Obj(Json.Parse(g.Art.ReadText("Relics/relics")));
            foreach (var relic in ComboContent.Relics) Assert.That(atlas.ContainsKey(relic.Name), Is.True, relic.Name);
            var glossary = g.Data.Glossary;
            foreach (var kind in ComboContent.StatusNames.Keys) Assert.That(g.Art.HasIcon(glossary.StatusIcon[glossary.StatusName[kind]]), Is.True, kind.ToString());
        }

        /// <summary>Every kind of event the rules tell has its words, and their icon exists.</summary>
        [Test] public void EverythingTheyDoIsSaid()
        {
            var g = Game(); var text = typeof(CombatScene).GetMethod("UniqueText", F);
            foreach (var kind in new[] { "win_seals", "win_conjunction", "win_dawn", "seals", "chain", "wish", "sword_back", "hatch", "deja_vu", "fifth", "spiral", "streak", "streak_end", "coin_heads", "coin_tails", "poker", "cut", "dealer",
                "thirst", "blood_coin", "shared_pain", "tutor", "mirror", "shortcut", "burn_ships", "false_key", "phoenix", "offering", "sand" })
            {
                var (label, _, icon, title, line) = ((string, Rgba, string, string, string))text.Invoke(null, new object[] { new UniqueEvent(kind, "", 1, "x") });
                Assert.That(label.Length > 0 && title.Length > 0 && line.Length > 0, Is.True, kind); Assert.That(g.Art.HasIcon(icon), Is.True, kind + ": " + icon);
            }
        }

        [Test] public void TheForecastKnowsTheGlassHeartAndWhoCannotDie()
        {
            EnemyState Foe() { var e = new EnemyState("a", new EnemyDefinition("fixture", "Objetivo", "wraith", 100), 1, 100); typeof(EnemyState).GetProperty("Intent").SetValue(e, new EnemyIntent(IntentKind.Attack, 40, 1, "Golpe", "hit")); return e; }
            CombatState Of(string relic, params CardDefinition[] cards) => new CombatState(HeroDefinition.OriginalFor(HeroKind.Mage), cards.Concat(Enumerable.Range(0, 10).Select(i => new CardDefinition("filler", "Carta", 0, 0, 0))), 42, -1, new[] { Foe() },
                relics: relic == null ? new OwnedRelic[0] : new[] { new OwnedRelic(ComboContent.Relics.Single(r => r.Tag == relic)) });
            Assert.That(Tooltip.LossFrom(Of(null), 40), Is.EqualTo(40)); Assert.That(Tooltip.LossFrom(Of("glass_heart"), 40), Is.EqualTo(80)); Assert.That(Tooltip.LossFrom(Of("counted_sand"), 400), Is.EqualTo(59), "60 of life: one stays");
        }
    }
}
