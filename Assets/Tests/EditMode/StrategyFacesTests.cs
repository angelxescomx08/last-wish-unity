using System;
using System.Linq;
using System.Reflection;
using LastWish.Domain;
using LastWish.Presentation;
using NUnit.Framework;

namespace LastWish.Tests
{
    /// <summary>How the strategy cards and relics look (strategy.json, StrategyFaces, CombatScene.Strategy): their words fit the card, every piece has
    /// its picture, everything they do is said, the cards that change say what they are now, and the choices can be made on screen.</summary>
    public sealed class StrategyFacesTests
    {
        private const BindingFlags F = BindingFlags.Instance | BindingFlags.Static | BindingFlags.NonPublic | BindingFlags.Public;
        private static GameContext game;
        private static GameContext Game()
        {
            if (game != null) return game;
            var render = new NullRender(); var art = new Art(render, new FileAssets()); art.LoadCore();
            return game = new GameContext(new Canvas(render), art, new SoundPlayer(null), new Preferences(), null) { Data = new GameData(new FileAssets()) };
        }
        private static CardDefinition Card(string id) => StrategyContent.Cards.Single(c => c.Id == id);
        private static CardDefinition Page(params PageLine[] lines) => lines.Aggregate(Card(StrategyContent.Page), StrategyContent.Write);

        private static void Fits(GameContext g, CardDefinition card)
        {
            var layout = CardWidget.LayoutText(g, card, CardTotals.Damage(card), CardTotals.Block(card), 0);
            Assert.That(layout.Whole && layout.Lines.Count > 0, Is.True, card.Name + ": " + string.Join(" | ", CardWidget.AbilityLines(g, card, CardTotals.Damage(card), CardTotals.Block(card), 0)));
        }

        [Test] public void EveryFaceFitsItsWords()
        {
            var g = Game();
            foreach (var plain in StrategyContent.Cards) { Fits(g, plain); Fits(g, plain.Upgrade()); }
            Fits(g, Page(PageLine.Red, PageLine.Fire, PageLine.Water, PageLine.Echo, PageLine.Echo));
        }

        [Test] public void EveryFaceAgreesWithItsRules()
        {
            var g = Game();
            foreach (var card in StrategyContent.Cards)
            {
                var info = g.Data.Cards[card.Id]; var type = StrategyContent.IsWeapon(card.Id) ? "WEAPON" : CardDesign.TypeName(card.Kind);
                Assert.That((info.Name, info.Cost, info.Rarity, info.Class, info.Theme, info.Type), Is.EqualTo((card.Name, card.Cost, card.Rarity, card.ClassId, card.Theme, type)), card.Id);
                Assert.That(info.Exhaust, Is.EqualTo(StrategyContent.Exhausts(card.Id)), card.Id); Assert.That(info.Unplayable, Is.False, card.Id);
                foreach (var layer in card.Effects) if (layer.Condition != EffectCondition.Always) Assert.That(info.HasKeyword(layer.Condition.ToString().ToLowerInvariant()), Is.True, card.Id);
            }
            foreach (var relic in StrategyContent.Relics) { var info = g.Data.Relic(relic.Tag); Assert.That((info.Name, info.Description, info.Rarity, info.Class), Is.EqualTo((relic.Name, relic.Description, relic.Rarity, relic.ClassId))); }
        }

        [Test] public void EveryPieceHasItsPicture()
        {
            var g = Game();
            foreach (var card in StrategyContent.Cards) Assert.That(CardArtAnimations.For(g.Art, card.Id), Is.Not.Null, card.Id);
            var atlas = Json.Obj(Json.Parse(g.Art.ReadText("Relics/relics")));
            foreach (var relic in StrategyContent.Relics) Assert.That(atlas.ContainsKey(relic.Name), Is.True, relic.Name);
            foreach (var kind in StrategyContent.StatusNames.Keys) Assert.That(g.Art.HasIcon(g.Data.Glossary.StatusIcon[g.Data.Glossary.StatusName[kind]]), Is.True, kind.ToString());
        }

        /// <summary>Every kind of event the rules tell has its words, and their icon exists.</summary>
        [Test] public void EverythingTheyDoIsSaid()
        {
            var g = Game(); var text = typeof(CombatScene).GetMethod("UniqueText", F); var quiet = new[] { "owe", "charge", "soldiers", "page" };
            foreach (var kind in new[] { "ink", "dry_ink", "page", "grimoire", "double_dates", "marked_day", "date_mana", "date_block", "date_meteor", "date_card", "cuckoo", "blizzard", "shatter", "snowman", "polymorph", "crazy_numbers", "wild", "funhouse",
                "owe", "tab_book", "blood_quill", "debt_mana", "bankrupt", "seize", "equip", "arms_mistress", "throw_weapon", "reap", "wound", "stitches", "scar_pride", "oath_dagger", "charge", "release", "breath", "judgment", "soldiers", "soldiers_strike",
                "soldier_falls", "soldiers_charge", "queen", "forge_copy", "fake_bill", "reprint", "masterpiece", "beast", "ash_urn", "music_box", "knot", "compass", "stir_ashes", "no_options" })
            {
                var (label, _, icon, title, line) = ((string, Rgba, string, string, string))text.Invoke(null, new object[] { new UniqueEvent(kind, "", 1, "x") });
                Assert.That((label.Length > 0 || quiet.Contains(kind)) && title.Length > 0 && line.Length > 0, Is.True, kind); Assert.That(g.Art.HasIcon(icon), Is.True, kind + ": " + icon);
            }
        }

        /// <summary>«Lo de la carta en blanco creo que no lo entendieron»: a Página with something on it says that it is written, and it always fits.</summary>
        [Test] public void AWrittenPageSaysSoAndIsWhole()
        {
            var g = Game(); var kinds = (PageLine[])Enum.GetValues(typeof(PageLine));
            void Look(params PageLine[] lines)
            {
                var page = Page(lines); var layout = CardWidget.LayoutText(g, page, CardTotals.Damage(page), CardTotals.Block(page), 0); Assert.That(layout.Whole, Is.True, string.Join(", ", lines));
                if (lines.Distinct().Count() < 3) Assert.That(g.Data.Card(page).Short[0], Does.StartWith("escrito: "), string.Join(", ", lines));
            }
            foreach (var a in kinds) { Look(a); foreach (var b in kinds) { Look(a, b); foreach (var c in kinds) { Look(a, b, c); Look(a, a, b, b, c, c); } } }
        }

        [Test] public void TheCardsThatChangeSayWhatTheyAreNow()
        {
            var g = Game(); var page = Page(PageLine.Red, PageLine.Red, PageLine.Fire, PageLine.Echo);
            Assert.That(g.Data.Card(page).Texts.Single(), Is.EqualTo("escrito: 6 de daño ×2, 2 de Fuego, Eco")); Assert.That(g.Data.Card(page).Notes[0], Does.Contain("4 de 8")); Assert.That(g.Data.Card(Card(StrategyContent.Page)).Texts.Single(), Does.StartWith("está vacía"));
            Assert.That(GameData.VariantOf(page), Is.Not.EqualTo(GameData.VariantOf(Page(PageLine.Red))), "each one is drawn with its own words");
            var scaled = (CardDefinition)typeof(CardDefinition).GetMethod("Scaled", F).Invoke(Card("mg_embargo"), new object[] { (Big)300 }); Assert.That(g.Data.Card(scaled).Texts[0], Does.Contain("48 de daño")); Assert.That(g.Data.Card(scaled).Notes[0], Does.Contain("300 %"));
            var state = StrategyContentTests.Deck(HeroKind.Mage, new[] { Card(StrategyContent.BrokenSpell) }); var spell = state.Hand.Single(); var info = g.Data.Card(spell);
            Assert.That(string.Join("; ", info.Texts), Is.EqualTo(spell.Effects[0].Text)); Assert.That(info.Type, Is.EqualTo(spell.IsAttack ? "ATTACK" : "SKILL")); Assert.That(CardWidget.TypeOf(g, spell), Is.EqualTo(info.Type)); Assert.That(info.NeedsTarget, Is.EqualTo(spell.Damage.Value > 0 || spell.Effects[0].Element.HasValue));
        }

        [Test] public void AWeaponIsAWeaponAndTheStatusesTellTheirDetails()
        {
            var g = Game(); Assert.That(CardWidget.TypeOf(g, Card(StrategyContent.Spear)), Is.EqualTo("WEAPON")); Assert.That(Tooltip.Card(g, Card(StrategyContent.Spear), 0).Chips.Any(c => c.Text == "Arma"), Is.True);
            var state = StrategyContentTests.Fight(HeroKind.Mage, new[] { Card("mg_carta_al_futuro"), Card("mg_escudo_de_manana"), Card(StrategyContent.CheapCopy), Card("mg_tinta_roja") });
            StrategyContentTests.Play(state, "mg_carta_al_futuro"); StrategyContentTests.Play(state, "mg_escudo_de_manana"); var lines = Tooltip.StrategyLines(state, StatusKind.Dates); Assert.That(lines.Count, Is.EqualTo(3)); Assert.That(lines[0], Does.Contain("Próximo turno: 10 de escudo"));
            var content = new TooltipContent("x"); Tooltip.HandNotes(content, state, Card(StrategyContent.CheapCopy)); Assert.That(content.Lines.Single(), Does.Contain("Escudo de Mañana")); content = new TooltipContent("x"); Tooltip.HandNotes(content, state, Card("mg_tinta_roja")); Assert.That(content.Lines.Single(), Does.Contain("5 de escudo"));
        }

        [Test] public void TheForecastCountsTheSoldados()
        {
            var foe = StrategyContentTests.Dummy("a", 100, StrategyContentTests.Hit(8, 3)); var state = StrategyContentTests.Fight(HeroKind.Warrior, new[] { Card("wr_llamar_a_filas") }, null, -1, foe);
            Assert.That(Tooltip.LossFrom(state, 24), Is.EqualTo(24)); StrategyContentTests.Play(state, "wr_llamar_a_filas"); Assert.That(Tooltip.LossFrom(state, 24), Is.EqualTo(3 + 3 + 8)); var hp = state.Hp; state.EndTurn(); Assert.That(hp - state.Hp, Is.EqualTo(14));
        }

        [Test] public void AChoiceClosesOnlyWithOneOfItsCards()
        {
            var g = Game(); var chosen = -1; var viewer = new PickViewer(g, "t", "h", StrategyContent.Cards.Take(4), default, i => chosen = i); viewer.Draw(g.Canvas);
            viewer.HandleEvent(new InputEvent(EventType.KeyDown, key: Key.Escape)); viewer.HandleEvent(new InputEvent(EventType.MouseDown, 5, 5, 1)); Assert.That(viewer.Dismissed, Is.False); Assert.That(chosen, Is.EqualTo(-1));
            var rect = viewer.Options[2]; viewer.HandleEvent(new InputEvent(EventType.MouseDown, rect.CenterX, rect.CenterY, 1)); Assert.That(viewer.Dismissed, Is.True); Assert.That(chosen, Is.EqualTo(2));
        }

        [Test] public void AShortChoiceWaitsInTheMiddle()
        {
            var g = Game();
            foreach (var n in new[] { 1, 2, 3, 6, 8, 12, 13 })
            {
                var viewer = new PickViewer(g, "t", "h", StrategyContent.Cards.Take(n), default, _ => { }); viewer.Draw(g.Canvas); var rects = viewer.Options.Values.ToList();
                if (n <= 12) Assert.That(rects.Count, Is.EqualTo(n), n + " cards at once");
                if (n <= 6) Assert.That((rects.Min(r => r.X) + rects.Max(r => r.Right)) / 2, Is.EqualTo(640), n + " cards");
            }
        }

        /// <summary>The badges under the hero show the picture of the card: its still one, or the still frame of its animation; a fused power, its first part's.</summary>
        [Test] public void EveryPowerInPlayShowsItsPicture()
        {
            var g = Game();
            foreach (var card in RunContent.Cards.Where(c => c.Kind == CardKind.Power || StrategyContent.IsWeapon(c.Id))) Assert.That(PowerBar.PictureOf(g.Art, card).Valid, Is.True, card.Id);
            Assert.That(PowerBar.PictureOf(g.Art, CardFusion.Fuse(Card("wr_orgullo_de_cicatrices"), RunContent.Cards.First(c => c.Id == "wr_furia_desatada"))).Valid, Is.True);
        }

        [Test] public void HoardingTakesTheWholeReward()
        {
            var g = Game(); var run = new RunState(HeroKind.Rogue, 5, EnemyRoster.Expanded); var cards = run.PickRewardCards("r1"); var scene = new CombatRewardScene(g, run, 10, cards, takesAll: true);
            for (var i = 0; i < 400 && scene.State != VictoryRewardScene.Phase.Choosing; i++) scene.Update(0.05f);
            Assert.That(scene.PrimaryLabel, Is.EqualTo("Añadir las " + cards.Count + " al mazo")); scene.HandleEvent(new InputEvent(EventType.KeyDown, key: Key.Return)); for (var i = 0; i < 200 && !scene.Cleared; i++) scene.Update(0.05f);
            Assert.That(scene.ChosenCards.Count, Is.EqualTo(cards.Count));
        }
    }
}
