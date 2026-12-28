using System;
using System.Collections.Generic;
using System.Linq;
using LastWish.Domain;
using LastWish.Presentation;
using NUnit.Framework;

namespace LastWish.Tests
{
    /// <summary>What an upgrade does to the numbers inside a card (Domain <see cref="CardUpgrades"/>, words in Resources/Game/Data/upgrades.json): they go up, the card says them, and the rules use them.</summary>
    public sealed class UpgradeTests
    {
        private static GameContext game;
        private static GameContext Game()
        {
            if (game != null) return game;
            var render = new NullRender(); var art = new Art(render, new FileAssets()); art.LoadCore();
            return game = new GameContext(new Canvas(render), art, new SoundPlayer(null), new Preferences(), null) { Data = new GameData(new FileAssets()) };
        }
        private static IEnumerable<CardDefinition> All => RunContent.Cards.Concat(ComboContent.Tokens).Concat(BreakerContent.Grown).Concat(BreakerContent.Tokens);

        /// <summary>Every number of a card that is not its damage, its block, its draw or its cost, as (what, plain, upgraded).</summary>
        private static IEnumerable<(string what, Big was, Big now, bool said)> Numbers(CardDefinition card)
        {
            var up = card.Upgrade(); if (card.Effects == null) yield break;
            foreach (var (a, b) in card.Effects.Zip(up.Effects, (a, b) => (a, b)))
            {
                yield return ("element", a.Stacks, b.Stacks, true);
                if (a.Condition != EffectCondition.Always) { yield return ("damage of " + a.Condition, a.Damage, b.Damage, true); yield return ("block of " + a.Condition, a.Block, b.Block, true); }
                foreach (var (c, d) in a.Commands.Concat(a.TurnCommands).Zip(b.Commands.Concat(b.TurnCommands), (c, d) => (c, d)))
                {
                    yield return (c.Kind.ToString(), c.Amount, d.Amount, c.Kind != CommandKind.Ink); yield return (c.Kind + " times", c.Times, d.Times, false);
                }
            }
        }
        private static string Said(CardInfo info) => string.Join(" ", info.Texts.Concat(info.KeywordText.Values)) + " " + string.Join(" ", info.Chips.Select(c => c.stacks + " de " + c.element));

        /// <summary>«En lugar de ser 2 de fuego hagan 3»: no card applies the same element once upgraded, and nothing goes down.</summary>
        [Test] public void TheElementOfAnUpgradedCardGoesUp()
        {
            var count = 0;
            foreach (var card in All.Where(c => c.Effects != null))
                foreach (var (a, b) in card.Effects.Zip(card.Upgrade().Effects, (a, b) => (a, b)))
                    if (a.Stacks > 0) { count++; Assert.That(b.Stacks, Is.EqualTo(a.Stacks + Num.Max(1, a.Stacks / 3)), card.Id); }
            Assert.That(count, Is.GreaterThan(20));
        }

        /// <summary>What an upgrade gave before, it still gives; and what the card adds with its condition is never the same.</summary>
        [Test] public void NothingGetsWorse()
        {
            foreach (var card in All)
            {
                var up = card.Upgrade();
                Assert.That(up.Cost <= card.Cost && up.Damage.Value >= card.Damage.Value && up.Block >= card.Block && up.Draw >= card.Draw && up.ManaGain >= card.ManaGain, Is.True, card.Id);
                Assert.That(card.Damage.Value == 0 || up.Damage.Value > card.Damage.Value, Is.True, card.Id);
                if (card.Effects == null) continue; Assert.That(up.Effects.Count, Is.EqualTo(card.Effects.Count), card.Id);
                foreach (var (a, b) in card.Effects.Zip(up.Effects, (a, b) => (a, b)))
                {
                    Assert.That((b.Condition, b.Commands.Count, b.TurnCommands.Count, b.Draw >= a.Draw, b.Mana >= a.Mana), Is.EqualTo((a.Condition, a.Commands.Count, a.TurnCommands.Count, true, true)), card.Id);
                    if (a.Condition != EffectCondition.Always) Assert.That((a.Damage == 0 || b.Damage > a.Damage) && (a.Block == 0 || b.Block > a.Block), Is.True, card.Id + " " + a.Condition);
                }
            }
        }

        /// <summary>The numbers that are written with a word, or as the result of a sum: the card and what it must say.</summary>
        private static readonly Dictionary<string, string> InWords = new Dictionary<string, string> {
            ["r_dagas_ocultas"] = "mete 6 en vez de 4", ["wr_sin_armadura"] = "el triple del", ["r_tirar_los_dados"] = "de 1 a 3 de maná", ["mg_avivar"] = "cuadruplica", ["r_cadena_perfecta"] = "cada tercera carta", ["mg_sobrecarga"] = "triplica", ["mg_invocar_hechizo"] = "una estrella más",
            ["m_precio_inflado"] = "se multiplican por 4", ["r_plancha_de_imprenta"] = "cuatro en tu pila de robo", ["wr_aplastar"] = "la tercera parte", ["mg_tres_dos_uno"] = "se multiplica por 4", ["wr_dolor_compartido"] = "pierden el triple" };

        /// <summary>The card shows the numbers its rule uses, with no «mejora especial» nobody can read.</summary>
        [Test] public void AnUpgradedCardSaysItsNewNumbers()
        {
            var g = Game(); var wrong = new List<string>();
            foreach (var card in All.Where(c => g.Data.Cards.ContainsKey(c.Id)))
            {
                var plain = Said(g.Data.Card(card)); var better = Said(g.Data.Card(card.Upgrade()));
                if (InWords.TryGetValue(card.Id, out var words)) { Assert.That(better, Does.Contain(words)); Assert.That(plain, Does.Not.Contain(words)); continue; }
                foreach (var (what, was, now, said) in Numbers(card))
                    if (said && now != was && !System.Text.RegularExpressions.Regex.IsMatch(better, "(?<![0-9])" + now + "(?![0-9])")) wrong.Add(card.Id + " · " + what + " " + was + "→" + now + ": " + better);
                    else if (now != was && plain == better) wrong.Add(card.Id + " · " + what + " " + was + "→" + now + " no se dice: " + better);
            }
            Assert.That(wrong, Is.Empty, string.Join("\n", wrong));
        }

        /// <summary>User, 2026-12-28: «las cartas que roben, de base roben una, y ya mejoradas pues sí te roben 2 […] si te da 2 de maná, que tenga un efecto negativo en ti, fuerte».
        /// The Épicas and Legendarias that cost mana may draw 2 and then 3; a card that costs mana and only draws gives 2 (Absorción, Concentración).</summary>
        [Test] public void DrawAndManaAreWorkedFor()
        {
            foreach (var card in RunContent.Cards.Where(c => c.Effects != null))
            {
                int Draws(CardDefinition c) => c.Effects.Max(l => l.Draw); Big Mana(CardDefinition c) => c.Effects.Max(l => l.Mana);
                var paid = card.Cost > 0 && (card.Rarity >= 4 || card.Damage.Value == 0 && card.Block == 0); var discards = card.Id == "r_rotacion";
                Assert.That(Draws(card), Is.LessThanOrEqualTo(paid || discards ? 2 : 1), card.Id); Assert.That(Draws(card.Upgrade()), Is.LessThanOrEqualTo((paid || discards ? 2 : 1) + 1), card.Id);
                Assert.That(Mana(card), Is.LessThanOrEqualTo((Big)1), card.Id); Assert.That(Mana(card.Upgrade()), Is.LessThanOrEqualTo((Big)2), card.Id);
                foreach (var command in card.Effects.SelectMany(l => l.Commands).Where(k => k.Kind == CommandKind.ManaOver || k.Kind == CommandKind.CurseDeck || LegendContent.GiftOf(k) == Deed.Mana))
                    if (command.Amount >= 2) Assert.That(new[] { "wr_deuda_de_sangre", "m_contrato_de_estrellas", "m_herencia_maldita", "mg_pedir_la_luna" }, Has.Member(card.Id), "two of mana ask for life, a Herida or a debt");
            }
        }

        /// <summary>An upgrade gives better numbers or a lower cost: both only for the cards whose number is a small thing.</summary>
        [Test] public void AnUpgradeIsStrongerOrCheaper()
        {
            var both = All.Where(c => c.Upgrade().Cost < c.Cost && Numbers(c).Any(n => n.was != n.now)).Select(c => c.Id).ToList(); Assert.That(both.Count, Is.LessThanOrEqualTo(23), string.Join(", ", both));
        }

        [Test] public void EveryUpgradedFaceFitsItsWords()
        {
            var g = Game(); var wrong = new List<string>();
            foreach (var card in All.Where(c => g.Data.Cards.ContainsKey(c.Id)).Select(c => c.Upgrade()))
            {
                var layout = CardWidget.LayoutText(g, card, CardTotals.Damage(card), CardTotals.Block(card), 0);
                if (!layout.Whole || layout.Font != g.Fonts.Card) wrong.Add(card.Id + ": " + Said(g.Data.Card(card)));
            }
            Assert.That(wrong, Is.Empty, string.Join("\n", wrong));
        }

        /// <summary>El Brujo says what changes: a chip for each number, and never two that say the same.</summary>
        [Test] public void ElBrujoSaysWhatChangesInside()
        {
            var g = Game();
            foreach (var card in All.Where(c => g.Data.Cards.ContainsKey(c.Id)))
            {
                var chips = Upgrades.Changes(card, g.Data);
                Assert.That(chips.Count, Is.GreaterThan(0), card.Id); Assert.That(chips.Select(c => c.text).Distinct().Count(), Is.EqualTo(chips.Count), card.Id + ": " + string.Join(" | ", chips.Select(c => c.text)));
                foreach (var chip in chips) Assert.That(g.Art.HasIcon(chip.icon), Is.True, card.Id + " " + chip.icon);
                foreach (var (what, was, now, _) in Numbers(card)) if (was != now) Assert.That(chips.Any(c => c.text != "Mejora especial" && c.icon != "mana" && c.icon != "damage" && c.icon != "block" && c.icon != "draw"), Is.True, card.Id + " " + what);
            }
            var fire = All.First(c => c.Effects != null && c.Effects[0].Element == ElementKind.Fire && c.Effects[0].Stacks == 2);
            Assert.That(Upgrades.Changes(fire, g.Data).Select(c => c.text), Has.Member("Fuego: 2 → 3"));
        }

        /// <summary>A game saved before: its upgraded cards do what they say today, and loading one twice changes nothing more.</summary>
        [Test] public void AnUpgradeOfAnOldSaveIsRaised()
        {
            var raised = 0;
            foreach (var card in RunContent.Cards)
            {
                var now = card.Upgrade(); if (now.Effects == null) continue;
                var saved = RunState.SaveCard(now); Assert.That(Print(RunState.LoadCard(saved)), Is.EqualTo(Print(now)), card.Id);
                if (!Numbers(card).Any(n => n.was != n.now)) continue; raised++;
                var old = RunState.SaveCard(card).effects;
                for (var i = 0; i < old.Length; i++)
                {
                    saved.effects[i].stacks = old[i].stacks; saved.effects[i].commands = old[i].commands; saved.effects[i].turnCommands = old[i].turnCommands;
                    if (old[i].condition != (int)EffectCondition.Always) { saved.effects[i].damage = old[i].damage; saved.effects[i].block = old[i].block; }
                }
                Assert.That(Print(RunState.LoadCard(saved)), Is.EqualTo(Print(now)), card.Id);
            }
            Assert.That(raised, Is.GreaterThan(150));
        }
        private static string Print(CardDefinition c) => c.Cost + " " + c.Damage.Value + " " + c.Block + " " + c.Draw + " " + string.Join(" / ", c.Effects.Select(l => l.Condition + " " + l.Damage + " " + l.Block + " " + l.Draw + " " + l.Mana + " " + l.Element + l.Stacks + " "
            + string.Join(",", l.Commands.Concat(l.TurnCommands).Select(k => k.Kind + ":" + k.Amount + "x" + k.Times))));

        /// <summary>The rules use the new number: the same fight ends differently with the card as its upgrade was before (cheaper, stronger) and as it is now.</summary>
        [Test] public void TheRulesUseTheNewNumbers()
        {
            var same = new List<string>(); var count = 0;
            foreach (var card in RunContent.Cards)
            {
                if (!Numbers(card).Any(n => n.was != n.now)) continue; count++;
                var now = card.Upgrade(); var before = now.WithEffects(now.Effects.Zip(card.Effects, (n, p) => new EffectLayer(n.Condition, n.Condition == EffectCondition.Always ? n.Damage : p.Damage, n.Condition == EffectCondition.Always ? n.Block : p.Block,
                    n.Draw, n.Mana, n.Element, p.Stacks, n.AllEnemies, p.Commands.ToArray(), p.TurnCommands.ToArray(), n.Text)).ToArray());
                if (!Enumerable.Range(0, Scripts).Any(k => Tale(card, before, k) != Tale(card, now, k))) same.Add(card.Id + " " + string.Join(", ", Numbers(card).Where(n => n.was != n.now).Select(n => n.what + " " + n.was + "→" + n.now)));
            }
            Assert.That(count, Is.GreaterThan(100)); Assert.That(same, Is.Empty, string.Join("\n", same));
        }
        private const int Scripts = 12;
        private sealed class Purse : IGoldPurse { public Big Gold { get; set; } public bool Spend(Big amount) { if (amount < 0 || amount > Gold) return false; Gold -= amount; return true; } public Big GainGold(Big amount) { if (amount > 0) Gold += amount; return 0; } }

        /// <summary>What the numbers that a plain fight does not reach need: what is played before the card and after it (a command and its amount, an element, «#» a real card, «@» one that only waits in the hand), and «name=value» for the fight.</summary>
        private static readonly Dictionary<string, (string before, string after)> Needs = new Dictionary<string, (string, string)> {
            ["wr_tajo_brutal"] = ("LoseHp:3", ""), ["wr_postura_firme"] = ("LoseHp:3", ""), ["wr_represalia"] = ("LoseHp:3", ""), ["r_tirar_y_cortar"] = ("DiscardRandom:1", ""), ["r_manto_raido"] = ("DiscardRandom:1", ""),
            ["r_hoja_unica"] = ("deck=small", ""), ["a_furia"] = ("deck=small god=1", ""), ["r_corte_afortunado"] = ("Luck:50", ""), ["wr_dolor_compartido"] = ("", "LoseHp:3"), ["r_compas"] = ("@a_tajo", "a_tajo"), ["r_carterista"] = ("enemy=9", "hit"), ["mg_catalizador"] = ("water", "fire"), ["wr_fortaleza_interior"] = ("hp=30", "Heal:3"),
            ["ep_ejecucion"] = ("enemy=68", ""), ["r_rapina"] = ("", "DiscardRandom:1"), ["r_asesina"] = ("enemy=17", "hit"), ["a_soborno"] = ("", ""), ["r_carta_trampa"] = ("DiscardRandom:9", ""), ["r_manos_largas"] = ("strength=20", ""), ["r_numero_trece"] = ("god=1", ""),
            ["wr_hoja_sedienta"] = ("enemy=14 deck=small", ""), ["mg_quinto_elemento"] = ("fire water", ""), ["mg_cataclismo_perfecto"] = ("fire water earth air", ""), ["mg_supernova"] = ("mana=3", ""), ["r_ultimo_acto"] = ("deck=small", ""), ["a_decima_campanada"] = ("draw all", ""),
            ["mg_tinta_roja"] = ("@mg_pagina_en_blanco", "mg_pagina_en_blanco"), ["mg_tinta_elemental"] = ("fire @mg_pagina_en_blanco", "mg_pagina_en_blanco"), ["mg_meteoro_perezoso"] = ("god=1", ""), ["mg_hacer_anicos"] = ("frozen=1", ""), ["mg_condensar"] = ("fire=6", ""), ["mg_intereses"] = ("Credit:4", ""), ["mg_embargo"] = ("Credit:4", ""),
            ["mg_numeros_rojos"] = ("@5", "mana=0 five"), ["mg_bancarrota"] = ("", "Credit:7 Credit:7"), ["wr_cambiar_de_arma"] = ("#wr_hacha_de_verdugo deck+wr_mangual", ""), ["wr_costuras"] = ("@status_herida", ""), ["wr_orgullo_de_cicatrices"] = ("deck=small SwallowPain:3", ""),
            ["wr_dolor_util"] = ("deck=small", ""), ["wr_muro_de_escudos"] = ("Soldiers:3", ""), ["wr_a_la_carga"] = ("Soldiers:3", ""), ["wr_palanca"] = ("Strength:20", ""), ["mg_ecuacion"] = ("mana=3", ""), ["mg_invocar_hechizo"] = ("mana=3", ""), ["a_vitrina"] = ("relics=2", ""),
            // the third lot
            ["wr_embestida_a_caballo"] = ("Charge:10", ""), ["wr_formacion_tortuga"] = ("Soldiers:3", ""), ["wr_lanzar_el_arma"] = ("#wr_hacha_de_verdugo", ""), ["wr_mil_heridas"] = ("@status_herida", ""), ["mg_varita_de_feria"] = ("god=1", ""),
            ["mg_flecha_de_estrellas"] = ("#mg_archimago", ""), ["r_hilo_de_marioneta"] = ("", "#r_clones_de_sombra"), ["r_tirar_hasta_ganar"] = ("god=1", ""), ["r_sombra_larga"] = ("", "#r_navajazo"), ["a_enviar_la_carta"] = ("", "hurt"), ["m_memorizar"] = ("", "costs"),
            ["wr_todo_el_arsenal"] = ("#wr_hacha_de_verdugo", ""), ["mg_cero_absoluto"] = ("fire=2", ""), ["r_todo_o_nada"] = ("enemy=55", "hit"), ["r_moneda_al_aire"] = ("", ""), ["m_brujula_vieja"] = ("", "") };

        private static string Tale(CardDefinition card, CardDefinition played, int script)
        {
            var hero = card.ClassId == "mage" ? HeroKind.Mage : card.ClassId == "rogue" ? HeroKind.Rogue : HeroKind.Warrior; Needs.TryGetValue(card.Id, out var need); var given = need.before != null;
            CardDefinition Hit(string id, int cost = 0) => new CardDefinition(id, "Golpe", cost, 5, 0); var guard = new CardDefinition("guard", "Guardia", 0, 0, 4);
            CardDefinition Do(string id, CommandKind kind, int amount) => new CardDefinition(id, kind.ToString(), 0, 0, 0, effects: new[] { new EffectLayer(EffectCondition.Always, 0, commands: new[] { new CardCommand(kind, amount) }) });
            var elements = new[] { "fire", "water", "earth", "air" }; var poison = Do("poison", CommandKind.Poison, 6); CardDefinition Of(int e, int stacks) => StrategyContentTests.Element((ElementKind)e, stacks);
            var hand = new List<CardDefinition> { played }; List<string> first = new List<string>(), then = new List<string>(); var set = new Dictionary<string, int>(); var more = new List<CardDefinition>();
            void Read(string words, List<string> order)
            {
                foreach (var word in words.Split(new[] { ' ' }, StringSplitOptions.RemoveEmptyEntries))
                {
                    var at = word.IndexOfAny(new[] { ':', '=', '+' }); var name = at < 0 ? word : word.Substring(0, at); var rest = at < 0 ? "" : word.Substring(at + 1); int.TryParse(rest, out var n); var element = Array.IndexOf(elements, name);
                    if (element >= 0) { hand.Add(Of(element, at < 0 ? 4 : n)); order.Add("el" + element); }
                    else if (word[0] == '@') hand.Add(word == "@5" ? Hit("five", 5) : word == "@status_herida" ? CombatState.StatusCard("status_herida") : RunContent.CardById(word.Substring(1)));
                    else if (word[0] == '#') { hand.Add(RunContent.CardById(word.Substring(1))); order.Add(word.Substring(1)); }
                    else if (name == "draw") { hand.Add(new CardDefinition("draw", "Robar", 0, 0, 0, draw: 9)); order.Add("draw"); }
                    else if (at > 0 && word[at] == ':') { var id = name + (order == first ? "<" : ">") + hand.Count; hand.Add(Do(id, (CommandKind)Enum.Parse(typeof(CommandKind), name), n)); order.Add(id); }
                    else if (at > 0 && word[at] == '+') more.Add(RunContent.CardById(rest)); else if (at > 0 && order == first || name == "god") set[name] = rest == "small" ? 1 : n; else order.Add(word);
                }
            }
            if (given) { Read(need.before, first); Read(need.after, then); }
            else if (script >= 4 && script < 8) { hand.Add(Of(script - 4, 4)); first.Add("el" + (script - 4)); } else if (script > 0) { hand.Add(Hit("first")); first.Add("first"); }
            hand.AddRange(script == 8 || script == 6 ? new[] { poison, Hit("hit"), guard } : script == 11 ? new[] { Hit("heavy", 2), Hit("hit"), guard } : new[] { Hit("hit"), guard, Hit("heavy", 2) });
            int With(string name, int none) => set.TryGetValue(name, out var v) ? v : none; var strength = With("strength", 0);
            var deck = hand.Take(set.ContainsKey("deck") ? Math.Max(5, hand.Count - 2) : hand.Count).Select(c => c.WithInnate()).Concat(more).Concat(set.ContainsKey("deck") ? new CardDefinition[0] : Enumerable.Range(0, 4).SelectMany(_ => new[] { Hit("hit"), guard, Hit("heavy", 2), poison, Of(0, 3) }));
            var life = With("enemy", script == 9 ? 12 : 0); var enemies = new[] { StrategyContentTests.Dummy("a", life > 0 ? life : 1000, StrategyContentTests.Hit(life > 0 ? 9 : 9, life > 0 ? 1 : 2)), StrategyContentTests.Dummy("b", 1000, StrategyContentTests.Hit(7)) };
            if (strength > 0) enemies[0].Statuses.Add(StatusKind.Strength, strength); if (set.ContainsKey("frozen")) enemies[0].Statuses.Add(StatusKind.Frozen, 1);
            var s = new CombatState(HeroDefinition.OriginalFor(hero), deck, 42 + (given ? script : 0), With("hp", script % 2 == 1 && !given ? 25 : -1), enemies, relics: RunContent.Relics.Take(With("relics", 0)).Select(r => new OwnedRelic(r)).ToArray());
            s.UsePurse(new Purse { Gold = 1000 }); s.Invincible = set.ContainsKey("god"); var tale = new System.Text.StringBuilder();
            StrategyContentTests.Set(s, "Mana", 12); if (script >= 2 && !given) StrategyContentTests.Set(s, "Block", script == 3 ? 60 : 8); if (script == 3 || script == 8) StrategyContentTests.Set(s, "Strength", 7);
            void Marks(StatusSet marks) { foreach (StatusKind kind in Enum.GetValues(typeof(StatusKind))) if (marks[kind] != 0) tale.Append(' ').Append(kind).Append(marks[kind]); }
            void Note()
            {
                for (var k = 0; s.Pick != null && k < 20; k++) { tale.Append(s.Pick.Options.Count).Append("? "); if (!s.Choose(0)) break; }
                tale.Append(string.Join(" ", new[] { s.Hp, s.Block, s.Mana, s.Strength, s.MultiNow, s.Soldiers, s.ChargeNow, s.Gold + s.GoldEarned, s.DrawPile.Count, s.DiscardPile.Count, s.ExhaustPile.Count })).Append(' ').Append(string.Join(",", s.Hand.Select(c => c.Id + "·" + c.Cost + "·" + c.Rarity + "·" + (c.Id == card.Id ? 0 : c.Damage.Value))));
                Marks(s.HeroStatuses); foreach (var e in s.Enemies) { tale.Append(" | ").Append(e.Hp).Append(' ').Append(e.Block); Marks(e.Statuses); } tale.Append(s.Defeat ? " muerto" : "").Append(" ; ");
            }
            void Play(string id)
            {
                if (id == "all") { for (var k = 0; k < 40; k++) { var other = s.Hand.ToList().FindIndex(c => c.Id != card.Id && c.Cost == 0); if (other < 0 || s.Finished) break; s.Play(other, 0); } Note(); return; }
                if (id == "costs") { s.EndTurn(); tale.Append(string.Join(",", s.Hand.Select(c => s.CardCost(c)))); return; }   // what the cards of the next hand ask for
                if (id == "hurt")   // once more, with a Herida at the end of the hand
                {
                    var held = (List<CardDefinition>)typeof(CombatState).GetField("hand", System.Reflection.BindingFlags.Instance | System.Reflection.BindingFlags.NonPublic).GetValue(s); held.Clear(); held.Add(played.Copy()); held.Add(CombatState.StatusCard("status_herida")); id = card.Id;
                }
                if (id == "mana=0") { StrategyContentTests.Set(s, "Mana", 0); return; }
                var at = s.Hand.ToList().FindIndex(c => c.Id == id); if (at < 0 || s.Finished || !s.CanPlay(at)) return; s.Play(at, s.Enemies[0].Alive ? 0 : 1); Note();
            }
            foreach (var id in first) Play(id);
            if (!given) { if (script == 8 || script == 6) Play("poison"); if (script == 10) StrategyContentTests.Set(s, "Mana", played.Cost); if (script == 11) { Play("heavy"); Play("hit"); Play("guard"); } }
            if (set.ContainsKey("mana")) StrategyContentTests.Set(s, "Mana", With("mana", 0)); Play(card.Id); if (script == 10 && !given) StrategyContentTests.Set(s, "Mana", 5); foreach (var id in then) Play(id);
            for (var turn = 0; turn < 4 && !s.Finished; turn++)
            {
                foreach (var id in s.Hand.Where(c => c.Id.StartsWith("st_") || c.Id.Contains("herida")).Select(c => c.Id).Concat(new[] { card.Id, "guard", "hit", "heavy", "el0", "poison", "hit", "guard" }).ToList()) Play(id); if (s.Finished) break; s.EndTurn(); Note();
            }
            return tale.ToString();
        }

        /// <summary>A power that does more once upgraded has its own badge; one that only got cheaper shares it.</summary>
        [Test] public void AnUpgradedPowerIsReadApart()
        {
            CardDefinition C(string id) => All.First(c => c.Id == id);
            var strong = All.First(c => c.Effects != null && c.Effects[0].Commands.Any(k => k.Kind == CommandKind.GraniteSkin));
            Assert.That(CardUpgrades.Apart(strong), Is.False); Assert.That(CardUpgrades.Apart(strong.Upgrade()), Is.True);
            Assert.That(CardUpgrades.Apart(C("wr_leccion_de_dolor").Upgrade()), Is.False);
            // each has its own count: with both in play neither goes on announcing itself for ever
            var bar = new PowerBar(); var both = new[] { C("mg_archimago").WithChroma(ChromaKind.Golden), C("mg_archimago").Upgrade() }; Assert.That(PowerBar.Group(both).Select(g => g.copies), Is.EqualTo(new[] { 2, 1 }));
            bar.Sync(both, 0, 0, 400); Assert.That(bar.Pop("mg_archimago"), Is.GreaterThan(0)); for (var i = 0; i < 60; i++) { bar.Update(1 / 60f); bar.Sync(both, 0, 0, 400); }
            Assert.That(bar.Pop("mg_archimago") + bar.Pop("mg_archimago+"), Is.EqualTo(0));
        }
    }
}
