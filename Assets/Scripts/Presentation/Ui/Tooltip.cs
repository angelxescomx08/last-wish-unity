using System;
using System.Collections.Generic;
using System.Linq;
using System.Numerics;
using System.Text;
using System.Text.RegularExpressions;
using LastWish.Domain;

namespace LastWish.Presentation
{
    /// <summary>A small glossary box under the main panel.</summary>
    public sealed class TooltipPanel
    {
        public string Title; public List<string> Lines; public string Icon; public Rgba Color; public string Tag = ""; public string Key = "";
        public TooltipPanel(string title, IEnumerable<string> lines, string icon, Rgba color, string tag = "", string key = "")
        { Title = title; Lines = new List<string>(lines ?? Array.Empty<string>()); Icon = icon; Color = color; Tag = tag ?? ""; Key = key ?? ""; }
    }

    /// <summary>A labelled chip under the title (card rarity, type, cost, class): its colour tints the box and the text;
    /// <see cref="Gem"/> draws the rarity gem, <see cref="Icon"/> a UI icon before the text.</summary>
    public readonly struct TooltipChip
    {
        public readonly string Text, Icon; public readonly Rgba Color; public readonly bool Gem;
        public TooltipChip(string text, Rgba color, string icon = null, bool gem = false) { Text = text ?? ""; Color = color; Icon = icon; Gem = gem; }
    }

    public sealed class TooltipContent
    {
        public string Title; public List<string> Lines = new List<string>(); public string Icon; public string Subtitle = ""; public string Tag = "";
        public Rgba? Accent; public List<TooltipPanel> Panels = new List<TooltipPanel>();
        /// <summary>Chips drawn under the title instead of the small subtitle line (cards: rarity, type, cost, class).</summary>
        public List<TooltipChip> Chips = new List<TooltipChip>();
        /// <summary>Cards shown beside the box, each with how it comes in (<see cref="CardMakes"/>).</summary>
        public List<CardMakes.Made> Cards = new List<CardMakes.Made>();
        /// <summary>Each line of the body is one effect: it gets its icon (or a dot) and some air, so that it is clear where it ends.</summary>
        public bool Listed;
        /// <summary>Title in the bold face, coloured like <see cref="Accent"/>, with a 2 px frame of that colour (cards).</summary>
        public bool Bold;
        public TooltipContent(string title) { Title = title ?? ""; }

        /// <summary>The same tooltip (title, chips, colours, panels) with other body lines (Warlock, purge).</summary>
        public TooltipContent WithLines(List<string> lines) =>
            new TooltipContent(Title) { Lines = lines, Icon = Icon, Subtitle = Subtitle, Tag = Tag, Accent = Accent, Panels = Panels, Chips = Chips, Bold = Bold, Cards = Cards, Listed = Listed };

        /// <summary>Every visible string (searches and the layout cache key).</summary>
        public string AllText()
        {
            var sb = new StringBuilder();
            void Add(string s) { if (!string.IsNullOrEmpty(s)) sb.Append(Tooltip.StripIcon(s)).Append('\n'); }
            Add(Title); Add(Subtitle); Add(Tag); foreach (var c in Chips) Add(c.Text); foreach (var l in Lines) Add(l);
            foreach (var p in Panels) { Add(p.Title); Add(p.Tag); foreach (var l in p.Lines) Add(l); }
            foreach (var m in Cards) { Add(m.How); Add(m.Card.Name); }
            return sb.ToString();
        }

        internal string Key()
        {
            var sb = new StringBuilder();
            sb.Append(Title).Append('\u0001').Append(Icon).Append('\u0001').Append(Subtitle).Append('\u0001').Append(Tag).Append('\u0001').Append(Accent?.ToString()).Append(Bold ? "\u0001B" : "").Append(Listed ? "\u0001L" : "");
            foreach (var m in Cards) sb.Append('\u0006').Append(m.Card.Id).Append(m.Card.Upgraded ? "+" : "").Append(m.How);
            foreach (var c in Chips) sb.Append('\u0005').Append(c.Text).Append('\u0001').Append(c.Icon).Append('\u0001').Append(c.Color.ToString()).Append(c.Gem ? "g" : "");
            foreach (var l in Lines) sb.Append('\u0002').Append(l);
            foreach (var p in Panels)
            {
                sb.Append('\u0003').Append(p.Title).Append('\u0001').Append(p.Icon).Append('\u0001').Append(p.Color.ToString()).Append('\u0001').Append(p.Tag);
                foreach (var l in p.Lines) sb.Append('\u0002').Append(l);
            }
            return sb.ToString();
        }
    }

    /// <summary>ui/tooltip.py: content builders and the stacked renderer (layouts cached by content).</summary>
    public static class Tooltip
    {
        private static readonly Regex IconPrefix = new Regex(@"^\[\[(\w+)\]\]\s*");
        public static string StripIcon(string line) => IconPrefix.Replace(line, "");

        public static readonly Dictionary<string, string> CardClassLabel = new Dictionary<string, string>
        { ["neutral"] = "Neutral", ["warrior"] = "La Guerrera", ["mage"] = "El Mago", ["rogue"] = "La Pícara" };
        private static readonly Dictionary<string, string> TypeName = new Dictionary<string, string> { ["ATTACK"] = "Ataque", ["SKILL"] = "Habilidad", ["POWER"] = "Poder", ["WEAPON"] = "Arma", ["STATUS"] = "Estado" };
        private static readonly Dictionary<string, string> TypeIcon = new Dictionary<string, string> { ["ATTACK"] = "damage", ["SKILL"] = "block", ["POWER"] = "ritual", ["WEAPON"] = "attack_3", ["STATUS"] = "junk_card" };
        private static readonly string[] HeroTimedDebuffs = { "Débil", "Vulnerable", "Frágil", "Sangrado", "Necrosis", "Agotamiento", "Congelación" };

        private static TooltipPanel TermPanel(Term term, string tag = "")
        {
            var lines = new List<string> { term.Rule }; lines.AddRange(term.Lines ?? Array.Empty<string>());
            return new TooltipPanel(term.Name, lines, term.Icon, term.Color, tag);
        }

        private static void AddGlossary(Glossary g, TooltipContent content, bool includeShield = false)
        {
            var have = new HashSet<string>();
            foreach (var p in content.Panels) have.Add(string.IsNullOrEmpty(p.Key) ? p.Title : p.Key);
            var texts = new List<string> { content.Title }; texts.AddRange(content.Lines);
            foreach (var p in content.Panels) texts.AddRange(p.Lines);
            foreach (var term in g.TermsIn(texts, have, includeShield))
            {
                if (have.Contains(term.Name)) continue;
                content.Panels.Add(TermPanel(term)); have.Add(term.Name);
            }
        }

        private static string Sentence(string text) => char.ToUpperInvariant(text[0]) + text.Substring(1) + (text.EndsWith(".") ? "" : ".");

        // ------------------------------------------------------------------ cards
        private static readonly (string key, EffectCondition cond)[] KeywordOrder =
        { ("combo", EffectCondition.Combo), ("endure", EffectCondition.Endure), ("fury", EffectCondition.Fury), ("reaction", EffectCondition.Reaction),
          ("singular", EffectCondition.Singular), ("spoil", EffectCondition.Spoil), ("void", EffectCondition.Void) };

        /// <summary>What a card does, one effect per line; the sums of its numbers in a box of their own (<paramref name="damageFrom"/>, <paramref name="blockFrom"/>: what
        /// adds to the card's, by name; without them, her Ataque and her Destreza); and the cards it brings, beside.</summary>
        public static TooltipContent Card(GameContext game, CardDefinition card, Big bonusDamage, Big bonusBlock = default, uint active = 0,
            IReadOnlyList<(string name, Big n)> damageFrom = null, IReadOnlyList<(string name, Big n)> blockFrom = null)
        {
            var g = game.Data.Glossary; var info = game.Data.Card(card);
            var mask = CardTotals.Normalize(card, active);
            var type = CardWidget.TypeOf(game, card);
            var cost = info.Unplayable ? "Injugable" : "Coste: " + CostText(card) + " maná";
            var typeName = TypeName.TryGetValue(type, out var tn) ? tn : type;
            var className = CardClassLabel.TryGetValue(card.ClassId ?? "neutral", out var cl) ? cl : "Neutral";
            var rarity = Math.Max(1, Math.Min(5, card.Rarity));
            var content = new TooltipContent(ChromaFx.Title(card.Name, card.Chroma))
            {
                Icon = TypeIcon.TryGetValue(type, out var ti) ? ti : null,
                Subtitle = typeName + "  ·  " + cost + "  ·  " + className,
                Accent = RarityInk(rarity), Bold = true, Tag = RunContent.ClassLabel(card.ClassId ?? "neutral"),
                Chips = CardChips(card, type, typeName, info.Unplayable), Listed = true, Cards = CardMakes.Of(card),
            };
            var lines = content.Lines;
            var dmg = CardTotals.Damage(card, mask); var blk = CardTotals.Block(card, mask); var sums = new List<string>();
            if (dmg > 0)
            {
                lines.Add("[[damage]]Inflige " + Numbers.FormatInt(dmg + bonusDamage) + " de daño a un enemigo.");
                if (bonusDamage > 0) sums.Add(SumLine("damage", dmg, bonusDamage, "de daño", damageFrom, "tu Ataque"));
            }
            if (blk > 0)
            {
                lines.Add("[[block]]Gana " + Numbers.FormatInt(blk + bonusBlock) + " de escudo.");
                if (bonusBlock > 0) sums.Add(SumLine("block", blk, bonusBlock, "de escudo", blockFrom, "tu Destreza"));
            }
            var draw = CardTotals.Draw(card, mask);
            if (draw > 0) lines.Add("[[draw]]Roba " + draw + " carta" + (draw > 1 ? "s" : "") + ".");
            var texts = info.Texts ?? Array.Empty<string>();
            var mana = CardTotals.Mana(card, mask); if (mana > 0) lines.Add("[[mana]]Ganas " + mana + " de maná.");
            foreach (var (element, stacks, all) in CardWidget.ElementsUnsaid(info, texts))
            {
                lines.Add("[[" + g.StatusIconOf(element) + "]]Aplica " + stacks + " de " + element + (all ? " a todos los enemigos" : "") + ".");
            }
            var anyText = false;
            foreach (var t in texts) if (!string.IsNullOrEmpty(t)) { lines.Add(Sentence(t)); anyText = true; }
            // the notes go with what the card does, before the bare keywords ("Agotar."), which have a box of their own
            var tail = lines.Count; while (tail > 1 && !lines[tail - 1].Contains(' ')) tail--;
            lines.InsertRange(tail, info.Notes.Select(n => "  " + n));
            // what it does more when its condition is met belongs to what the card does; what the word means is in its box below (user, 2026-12-25)
            foreach (var (key, cond) in KeywordOrder)
                if (info.KeywordText.TryGetValue(key, out var also) && g.KeywordTerms.TryGetValue(key, out var word)) lines.Insert(tail++, "[[" + word.Icon + "]]" + word.Name + ": " + also + "." + ((mask & CardTotals.Bit(cond)) != 0 ? " ¡Activo!" : ""));
            if (UniqueContent.SpendsAllMana(card)) lines.Add("  Coste X: gasta todo el maná que tengas.");
            if (card.Id == UniqueContent.Seed) lines.Add("Combates ganados: " + card.Growth + " de " + UniqueContent.SeedWins + ".");
            if (card.Id == ComboContent.Thirsty && card.Growth > 0) lines.Add("Enemigos que ha matado: " + card.Growth + " (+" + card.Growth * ComboContent.ThirstOf(card) + " de daño).");
            if (info.PlayOnDraw || card.PlayOnDraw) lines.Add("Se juega sola al robarla y desaparece.");
            if (card.Innate) lines.Add("Marcada: empieza cada combate en tu mano.");
            if (dmg == 0 && blk == 0 && draw == 0 && !anyText && info.Chips.Length == 0)
                lines.Add(type == "POWER" ? "Poder permanente: efecto especial." : "Efecto especial.");
            if (PowerText.Multiplies.Contains(card.Id)) lines.Add("Cada copia lo vuelve a duplicar: ×2, ×4, ×8… (una dorada cuenta como 2 copias).");
            if (card.TurnPart != null)
            {
                // a fused power: what its attack or skill parts do, and when
                var turn = CardWidget.TurnPartLine(info, card);
                lines.Add(turn.Replace(CardWidget.TurnPartPrefix, "Al jugarla y al empezar cada turno, a un enemigo al azar: "));
                lines.Add("  No cuenta como carta jugada; le suman tu Fuerza y tu Ataque.");
            }
            if (card.IsFusion) lines.Add("  Fusión de: " + string.Join(", ", card.Parts.Select(p => p.Name)) + ".");
            if (type == "POWER") lines.Add("  Poder: al jugarla queda activa todo el combate, junto a tu héroe.");
            if (type == "WEAPON") lines.Add("  Arma: al jugarla queda equipada. Al equipar otra, esta va al descarte.");

            if (sums.Count > 0 && game.Prefs.ShowSums) content.Panels.Add(new TooltipPanel(sums.Count == 1 ? "De dónde sale el número" : "De dónde salen los números", sums, null, new Rgba(188, 180, 160), "", "sums"));
            foreach (var (key, cond) in KeywordOrder)
            {
                if (!info.KeywordText.ContainsKey(key) || !g.KeywordTerms.TryGetValue(key, out var term)) continue;
                var on = (mask & CardTotals.Bit(cond)) != 0;
                content.Panels.Add(new TooltipPanel(term.Name, new[] { term.Rule }, term.Icon, on ? new Rgba(150, 240, 140) : term.Color, on ? "¡Activo!" : ""));
            }
            if (info.Exhaust) content.Panels.Add(TermPanel(g.Exhaust));
            if (info.Unplayable) content.Panels.Add(TermPanel(g.Unplayable));
            if (info.Ethereal) content.Panels.Add(TermPanel(g.Ethereal));
            if (card.Chroma != ChromaKind.None)
            {
                var st = ChromaFx.Style(card.Chroma);
                content.Panels.Add(new TooltipPanel(st.Name, new[] { st.CardNote }, "singular", new Rgba(255, 222, 120)));
            }
            AddGlossary(g, content); ReactionGuide(g, info, content);
            return content;
        }

        /// <summary>Every card that has to do with the elements carries the whole guide of the reactions (user, 2026-12-25: «siempre en las cartas de elementos poner la guía»), the ones of
        /// its own elements first and the others dimmed. The boxes of each element and of each reaction no longer repeat them.</summary>
        private static void ReactionGuide(Glossary g, CardInfo info, TooltipContent content)
        {
            var own = new List<ElementKind>(); foreach (var e in ElementPreview.Order) if (info.Chips.Any(c => c.element == ElementPreview.Name(e)) || content.Panels.Any(p => p.Title == ElementPreview.Name(e))) own.Add(e);
            var speaks = content.Panels.Any(p => p.Title == g.ElementsRule.Name || g.ReactionTerms.Values.Any(r => r.Name == p.Title) || g.KeywordTerms.TryGetValue("reaction", out var word) && p.Title == word.Name) || content.Lines.Any(l => l.Contains("elemento") || l.Contains("ongela")); if (own.Count == 0 && !speaks) return;
            var first = content.Panels.FindIndex(p => p.Title == g.ElementsRule.Name || own.Any(e => ElementPreview.Name(e) == p.Title) || g.ReactionTerms.Values.Any(r => r.Name == p.Title)); if (first < 0) first = content.Panels.Count;
            content.Panels.RemoveAll(p => p.Title == g.ElementsRule.Name || g.ReactionTerms.Values.Any(r => r.Name == p.Title));
            for (var i = 0; i < content.Panels.Count; i++) if (own.Any(e => ElementPreview.Name(e) == content.Panels[i].Title)) { var p = content.Panels[i]; content.Panels[i] = new TooltipPanel(p.Title, p.Lines.Take(1), p.Icon, p.Color, p.Tag, p.Key); }
            var rows = new List<string> { "Dos elementos distintos en un enemigo se gastan y reaccionan con la suma de los dos:" };
            var applied = own.Where(e => info.Chips.Any(c => c.element == ElementPreview.Name(e))).ToList(); if (applied.Count > 0) own = applied;   // the ones it applies, before the ones it only names
            foreach (var mine in new[] { true, false }) foreach (var (a, b, reaction, does) in Guide)
                if ((own.Count == 0 || own.Contains(a) || own.Contains(b)) == mine) rows.Add("[[" + ElementPreview.ReactionIcon(g, reaction) + "]]" + (mine ? "" : "  ") + ElementPreview.Name(a) + " + " + ElementPreview.Name(b) + " = " + CombatLog.ReactionName(g, reaction) + ": " + does + ".");
            content.Panels.Insert(Math.Min(first, content.Panels.Count), new TooltipPanel(GuideTitle, rows, g.ElementsRule.Icon, g.ElementsRule.Color));
        }
        public const string GuideTitle = "Guía de reacciones";
        private static readonly (ElementKind a, ElementKind b, ReactionKind reaction, string does)[] Guide =
        {
            (ElementKind.Fire, ElementKind.Water, ReactionKind.Steam, "daño igual al doble de la suma"), (ElementKind.Fire, ElementKind.Earth, ReactionKind.Magma, "pierde su escudo y recibe Vulnerable 2"),
            (ElementKind.Fire, ElementKind.Air, ReactionKind.Wildfire, "esa suma de Fuego a todos los enemigos"), (ElementKind.Water, ElementKind.Earth, ReactionKind.Mud, "ganas el triple de la suma como escudo"),
            (ElementKind.Water, ElementKind.Air, ReactionKind.Freeze, "pierde su próxima acción (jefes y élites: mitad de daño)"), (ElementKind.Earth, ElementKind.Air, ReactionKind.Sandstorm, "Débil 1 a todos los enemigos"),
        };

        /// <summary>"12 de daño = 5 de la carta + 4 de tu Ataque + 3 de tu Fuerza".</summary>
        private static string SumLine(string icon, Big own, Big bonus, string what, IReadOnlyList<(string name, Big n)> from, string otherwise)
        {
            var sb = new StringBuilder("[[" + icon + "]]" + Numbers.FormatInt(own + bonus) + " " + what + " = " + Numbers.FormatInt(own) + " de la carta"); Big rest = bonus;
            foreach (var (name, n) in from ?? new[] { (otherwise, bonus) })
            { if (n <= 0 || rest <= 0) continue; var part = Num.Min(n, rest); rest -= part; sb.Append(" + ").Append(Numbers.FormatInt(part)).Append(" de ").Append(name); }
            if (rest > 0) sb.Append(" + ").Append(Numbers.FormatInt(rest)).Append(" de tus reliquias y cartas");
            return sb.Append('.').ToString();
        }

        /// <summary>Title and frame colour of a card tooltip by rarity: the rarity colours of the card frames, bright enough to read.</summary>
        public static Rgba RarityInk(int rarity)
        {
            switch (Math.Max(1, Math.Min(5, rarity)))
            {
                case 1: return new Rgba(222, 212, 194);
                case 2: return new Rgba(116, 226, 136);
                case 3: return new Rgba(112, 176, 255);
                case 4: return new Rgba(200, 128, 255);
                default: return new Rgba(255, 196, 72);
            }
        }

        private static readonly Dictionary<string, Rgba> TypeInk = new Dictionary<string, Rgba>
        { ["ATTACK"] = new Rgba(240, 112, 98), ["SKILL"] = new Rgba(104, 176, 255), ["POWER"] = new Rgba(194, 134, 255), ["WEAPON"] = new Rgba(240, 190, 110), ["STATUS"] = new Rgba(160, 196, 96) };
        public static readonly Rgba ManaChip = new Rgba(110, 196, 255), ClassChip = new Rgba(196, 184, 160), UnplayableChip = new Rgba(170, 160, 160);

        /// <summary>The chips of a card tooltip: rarity (gem + "Legendaria"…), type and cost — always one row (the class is the
        /// title's tag).</summary>
        public static List<TooltipChip> CardChips(CardDefinition card, string type, string typeName, bool unplayable)
        {
            var rarity = Math.Max(1, Math.Min(5, card.Rarity));
            return new List<TooltipChip>
            {
                new TooltipChip(RunContent.RarityLabel(rarity), RarityInk(rarity), null, true),
                new TooltipChip(typeName, TypeInk.TryGetValue(type, out var c) ? c : ClassChip, TypeIcon.TryGetValue(type, out var i) ? i : null),
                unplayable ? new TooltipChip("Injugable", UnplayableChip, "unplayable") : new TooltipChip("Coste " + CostText(card), ManaChip, "mana"),
            };
        }

        /// <summary>The cost in words: X for the cards that spend all the mana.</summary>
        private static string CostText(CardDefinition card) => UniqueContent.SpendsAllMana(card) ? "X" : card.Cost.ToString();

        /// <summary>card_rule_lines: the card's own effect sentences (status-card panels).</summary>
        public static List<string> CardRuleLines(GameContext game, CardDefinition card)
        {
            var list = new List<string>();
            foreach (var t in game.Data.Card(card).Texts) if (!string.IsNullOrEmpty(t)) list.Add(Sentence(t));
            return list;
        }

        // ------------------------------------------------------------------ enemies and intents
        private static readonly Dictionary<string, string> CardPile = new Dictionary<string, string> { ["draw"] = "tu pila de robo", ["discard"] = "tu pila de descarte", ["hand"] = "tu mano" };

        public static string AttackIcon(Big total) => total < 8 ? "attack_1" : total < 16 ? "attack_2" : total < 26 ? "attack_3" : "attack_4";
        public static string IntentIcon(EnemyIntent it, Big? hitDamage = null)
        {
            if (it.Kind == IntentKind.Attack) return AttackIcon((hitDamage ?? it.Value) * Math.Max(1, it.Hits));
            switch (it.Kind)
            {
                case IntentKind.Block: return "defend"; case IntentKind.Buff: return "buff"; case IntentKind.Debuff: return "debuff";
                case IntentKind.Summon: return "ritual"; case IntentKind.Stun: return "unplayable"; default: return "unknown";
            }
        }
        public static Rgba IntentAccent(EnemyIntent it)
        {
            switch (it.Kind)
            {
                case IntentKind.Attack: return new Rgba(255, 120, 100); case IntentKind.Block: return new Rgba(120, 180, 255);
                case IntentKind.Buff: return new Rgba(130, 200, 255); case IntentKind.Debuff: return new Rgba(220, 150, 255);
                default: return new Rgba(190, 190, 200);
            }
        }
        private static string StatusNameOf(Glossary g, StatusKind k) => g.StatusName.TryGetValue(k, out var n) ? n : k.ToString();

        private static string DamageBreakdown(Glossary g, EnemyState enemy, StatusSet hero)
        {
            var parts = new List<string>();
            var strength = enemy.Statuses[StatusKind.Strength];
            if (strength != 0) parts.Add("+" + strength + " Fuerza" + (enemy.RageStrength > 0 ? " (" + Num.Min(strength, enemy.RageStrength) + (enemy.Statuses[StatusKind.Rage] > 0 ? " de Cólera)" : " del Veto)") : ""));
            var inspired = enemy.Statuses[StatusKind.Inspired];
            if (inspired != 0) parts.Add("+" + inspired + " Inspiración");
            var run = enemy.Statuses[StatusKind.Inertia];
            if (run != 0) parts.Add("+" + run + " Inercia");
            if (enemy.SeenIntent.Extras.EmberBonus && hero != null && Floor4Rules.EmbersWhenEnemiesAct(hero) > 0) parts.Add("+" + Floor4Rules.EmbersWhenEnemiesAct(hero) + " Ascuas");
            if (enemy.Statuses[StatusKind.Weak] > 0) parts.Add("Débil −25 %");
            var water = enemy.Statuses[StatusKind.Water];
            if (water != 0) parts.Add("−" + water + " Agua");
            if (enemy.Statuses[StatusKind.Frozen] > 0) parts.Add(enemy.Definition.Boss || enemy.Definition.Elite ? "Congelado: mitad" : "Congelado: no actúa");
            if (hero != null && hero[StatusKind.Vulnerable] > 0) parts.Add("tu Vulnerable +50 %");
            return parts.Count > 0 ? "  Base " + enemy.Blow + " por golpe · " + string.Join(" · ", parts) : "";
        }

        public static List<string> IntentLines(GameContext game, EnemyState enemy, Big? hitDamage, CombatState player)
        {
            var g = game.Data.Glossary; var it = enemy.SeenIntent; var lines = new List<string>();
            if (it.Kind == IntentKind.Attack)
            {
                var dmg = hitDamage ?? it.Value; var hits = Math.Max(1, it.Hits); var total = dmg * hits;
                var icon = AttackIcon(total);
                lines.Add(hits > 1 ? "[[" + icon + "]]Te atacará " + hits + " veces de " + dmg + " de daño (" + total + " de daño en total)." : "[[" + icon + "]]Te atacará por " + dmg + " de daño.");
                var note = DamageBreakdown(g, enemy, player?.HeroStatuses);
                if (note.Length > 0) lines.Add(note);
                if (it.Extras.Pierce) lines.Add("[[damage]]Perforante: atraviesa tu escudo.");
                if (player != null)
                {
                    var stopped = it.Extras.Pierce ? 0 : Num.Min(player.Block, total); var lost = total - stopped;
                    if (stopped > 0) lines.Add("  Tu escudo para " + stopped + ": perderías " + lost + " de vida.");
                    else if (it.Extras.Pierce && player.Block > 0) lines.Add("  Tu escudo no lo para: perderías " + lost + " de vida.");
                    if (player.Hp > 0 && lost >= player.Hp) lines.Add(it.Extras.Pierce ? "[[lethal]]¡Este ataque te matará: el escudo no sirve!" : "[[lethal]]¡Este ataque te matará si no te proteges!");
                }
            }
            else if (it.Kind == IntentKind.Block) lines.Add("[[defend]]Ganará " + it.Value + " de escudo.");
            else if (it.Kind == IntentKind.Buff && (it.Buffs == null || it.Buffs.Length == 0) && !it.Extras.Flee && it.Extras.Forbid <= 0 && it.Extras.SetSelf.Length == 0 && !it.Extras.CopyBlock && it.Extras.HealPerPoison <= 0 && it.Extras.HealSelf <= 0 && !it.Extras.Cleanse && (it.AllyBuffs == null || it.AllyBuffs.Length == 0)) lines.Add("[[buff]]Va a fortalecerse.");
            else if (it.Kind == IntentKind.Debuff && (it.Debuffs == null || it.Debuffs.Length == 0) && it.Extras.Swallow <= 0 && it.Extras.SiphonBlockPercent <= 0 && it.Extras.StealStrength <= 0 && (it.Cards == null || it.Cards.Length == 0)) lines.Add("[[debuff]]Va a debilitarte.");
            else if (it.Kind == IntentKind.Unknown) lines.Add("[[unknown]]No se sabe qué hará.");
            else if (it.Kind == IntentKind.Stun) lines.Add("[[unplayable]]Está Aturdido: pierde su turno.");
            ExpansionIntentLines(game, enemy, player, lines);
            if (it.Block > 0) lines.Add("[[defend]]Ganará " + it.Block + " de escudo.");
            if (it.Buffs != null) foreach (var b in it.Buffs) lines.Add(b.Kind == StatusKind.Buried ? "[[mud]]Se meterá bajo el suelo: hasta su próximo turno no le llegará ningún golpe." : "[[buff]]Ganará " + b.Amount + " de " + StatusNameOf(g, b.Kind) + ".");
            if (it.Debuffs != null) foreach (var d in it.Debuffs) lines.Add("[[debuff]]Te aplicará " + d.Amount + " de " + StatusNameOf(g, d.Kind) + ".");
            if (it.Cards != null)
                foreach (var c in it.Cards)
                {
                    var label = CombatState.StatusCard(c.Id)?.Name ?? c.Id;
                    if (c.Count > 1 && !label.EndsWith("s")) label += "s";
                    lines.Add("[[cards]]Meterá " + c.Count + " " + label + " en " + (CardPile.TryGetValue(c.Pile, out var pile) ? pile : c.Pile) + ".");
                }
            if (it.Lifesteal) lines.Add("[[heal]]Se curará tanta vida como te quite.");
            if (it.AllyBlock > 0) lines.Add("[[defend]]Dará " + it.AllyBlock + " de escudo a su compañero.");
            if (it.AllyBuffs != null) foreach (var b in it.AllyBuffs) lines.Add("[[buff]]Dará " + b.Amount + " de " + StatusNameOf(g, b.Kind) + " a sus aliados.");
            if (it.HealAllies > 0) lines.Add("[[heal]]Curará " + it.HealAllies + " de vida a cada aliado (y a sí mismo).");
            if (it.SelfDestruct) lines.Add("[[fuse]]Después de atacar, explota y muere.");
            return lines;
        }

        private static string EnemyName(string ai, int count)
        {
            var name = EnemyCatalog.Definition(ai).Name;
            if (count == 1) return name;
            var words = name.Split(' ');
            words[0] = words[0].EndsWith("s") ? words[0] : words[0] + "s";
            return string.Join(" ", words);
        }

        /// <summary>Lines of the expansion intent extras (summons, Strength theft, block siphon, molt, swallow, split, revival, Carga).</summary>
        private static void ExpansionIntentLines(GameContext game, EnemyState enemy, CombatState player, List<string> lines)
        {
            var it = enemy.SeenIntent; var x = it.Extras;
            if (!x.Any) return;
            foreach (var s in x.Summons)
                lines.Add("[[ritual]]Invocará " + (s.Count == 1 ? "1 " : s.Count + " ") + EnemyName(s.Ai, s.Count) + " (máximo 3 enemigos en pantalla).");
            if (x.SplitInto != null) lines.Add("[[ritual]]Se partirá en dos " + EnemyName(x.SplitInto, 2) + " con la mitad de su vida cada uno.");
            if (x.ReviveAi != null) lines.Add("[[ritual]]Desenterrará a " + EnemyCatalog.Definition(x.ReviveAi).Name + " con la mitad de su vida.");
            if (x.StealStrength > 0)
            {
                var have = player?.Strength ?? 0;
                lines.Add(have > 0 ? "[[strength]]Te robará " + (x.StealStrength == int.MaxValue ? "toda tu Fuerza" : Num.Min(have, x.StealStrength) + " de Fuerza") + " (ahora " + have + ")."
                    : "[[strength]]Te robaría Fuerza; como no tienes, ganará " + x.StrengthFallback + ".");
            }
            if (x.SiphonBlockPercent > 0)
            {
                var taken = (player?.Block ?? 0) * x.SiphonBlockPercent / 100;
                lines.Add("[[block]]Te arrancará el " + x.SiphonBlockPercent + " % de tu escudo y se lo quedará" + (player != null ? " (ahora " + taken + ")." : "."));
            }
            if (x.Cleanse) lines.Add(x.CleanseBlockPerStack > 0
                ? "[[buff]]Se librará de sus perjuicios y elementos: +" + x.CleanseBlockPerStack + " de escudo por acumulación (máx. " + x.CleanseBlockCap + ")."
                : "[[buff]]Se librará de sus perjuicios y elementos.");
            if (x.HealSelf > 0) lines.Add("[[heal]]Se curará " + x.HealSelf + " de vida.");
            if (x.HealPerEmber > 0)
            {
                var embers = player != null ? Floor4Rules.EmbersWhenEnemiesAct(player.HeroStatuses) : 0;
                lines.Add("[[heal]]Se curará " + x.HealPerEmber + " más por cada Ascua que te quede" + (embers > 0 ? " (ahora " + x.HealPerEmber * embers + ")." : "."));
            }
            if (x.StealGold > 0) lines.Add("[[coin]]Te quitará " + x.StealGold + " de oro por cada golpe que te haga daño" + (player != null ? " (llevas " + player.Gold + ")." : "."));
            if (x.Flee) lines.Add("[[coin]]Se escapará con " + enemy.Statuses[StatusKind.Loot] + " de oro tuyo. Mátala antes y lo recuperas.");
            if (x.SelfHarm > 0) lines.Add("[[shared_pain]]Él perderá " + x.SelfHarm + " de vida.");
            if (x.LifePercent > 0) lines.Add("[[lethal]]Te hará tanto daño como la mitad de la vida que tengas" + (player != null ? " (ahora " + player.Hp + ")." : "."));
            if (x.Forbid > 0) lines.Add("[[seal]]Después prohibirá lo que más juegues este turno" + (player != null ? " (ahora mismo, " + (player.MostPlayed == StatusKind.BanSkills ? "las Habilidades" : "los Ataques") + ")" : "") + ": +" + x.Forbid + " de Fuerza por cada carta de ese tipo.");
            HordeIntentLines(enemy, player, x, lines);
            if (x.EmberBonus) lines.Add("[[fire]]Suma a su golpe las Ascuas que te queden cuando actúe.");
            if (x.DoubleEmbers) lines.Add("[[fire]]Doblará las Ascuas que te queden.");
            if (x.NeedsWeapon)
            {
                var weapon = enemy.Statuses[StatusKind.Weapon];
                lines.Add("[[attack_3]]Dale " + weapon + (weapon == 1 ? " golpe" : " golpes") + " antes de que actúe para romperle el arma: solo le quedarán los puños.");
            }
            if (x.Swallow > 0) lines.Add("[[cards]]Se tragará " + x.Swallow + " carta" + (x.Swallow > 1 ? "s" : "") + " de tu descarte (vuelven al matarlo).");
            if (x.ReturnDebuffs) lines.Add("[[debuff]]Te pasará su Veneno, Débil y Vulnerable (y perderá su Marcado).");
            if (x.Rewind)
            {
                var back = Big.Positive(enemy.HpAtTurnStart - enemy.Hp);
                lines.Add("[[hourglass]]Rebobinará: recuperará toda la vida que le quites este turno" + (back > 0 ? " (ahora " + back + ")." : "."));
            }
            if (x.Devour)
            {
                var victim = player != null ? EnemyPatterns.DevourVictim(enemy, player.Enemies) : null;
                lines.Add("[[strength]]Sacrificará a su esbirro más fuerte" + (victim != null ? " (" + victim.Definition.Name + ")" : "") + ": se quedará su Fuerza más " + x.DevourStrength
                    + " y se curará " + x.DevourHeal + ".");
            }
            foreach (var s in x.SetSelf)
                if (x.NeedsWeapon && s.Kind == StatusKind.Weapon) continue;   // said above
                else if (s.Kind == StatusKind.Focus) lines.Add("[[hourglass]]Preparará un golpe con Carga " + s.Amount + ".");
                else if (s.Kind == StatusKind.Buried) lines.Add("[[mud]]Saldrá del suelo: volverás a poder golpearlo.");
                else if (s.Kind == StatusKind.Countdown) lines.Add("[[calendar]]Su " + StatusNameOf(game.Data.Glossary, s.Kind) + " pasará a " + (s.Amount - 1) + ".");
                else if (s.Amount <= 0 && enemy.Statuses[s.Kind] <= 0) continue;
                else if (s.Amount <= 0) lines.Add("[[buff]]Perderá su " + StatusNameOf(game.Data.Glossary, s.Kind) + ".");
                else lines.Add("[[buff]]Pasará a tener " + s.Amount + " de " + StatusNameOf(game.Data.Glossary, s.Kind) + ".");
            if (x.ConsumesFocus)
            {
                var focus = enemy.Statuses[StatusKind.Focus];
                lines.Add(focus > 0 ? "[[hourglass]]Quítale " + focus + " de vida antes de que actúe para aturdirlo." : "[[hourglass]]Golpe preparado.");
            }
        }

        /// <summary>Lines of the horde: what its blow looks at (and what that is now), the toll, the wishes.</summary>
        private static void HordeIntentLines(EnemyState enemy, CombatState player, IntentExtras x, List<string> lines)
        {
            string Now(Big amount) => player != null ? " (ahora " + amount + ")." : ".";
            var s = enemy.Statuses;
            switch (x.Aim)
            {
                case HordeAim.Block: lines.Add("[[block]]Suma a su golpe la mitad del escudo que tengas" + Now((player?.Block ?? 0) * x.AimPer / 100)); break;
                case HordeAim.Reap: lines.Add("[[lethal]]Con un " + s[StatusKind.Reaping] + " % de vida o menos, te hará el triple."); break;
                case HordeAim.Drift: lines.Add("[[frozen]]Suma " + x.AimPer + " por cada Nevada" + Now(s[StatusKind.Drift] * x.AimPer)); break;
                case HordeAim.Boil: lines.Add("[[steam]]Suma " + x.AimPer + " por cada Hervor" + Now(s[StatusKind.Boil] * x.AimPer)); break;
                case HordeAim.Held: lines.Add("[[cards]]Suma " + x.AimPer + " por cada carta tuya que tenga dentro" + Now(enemy.SwallowedCards.Count * x.AimPer)); break;
                case HordeAim.HeroPoison: lines.Add("[[poison]]Suma a su golpe el Veneno que tengas" + Now((player?.HeroStatuses[StatusKind.Poison] ?? 0) * x.AimPer)); break;
                case HordeAim.Bare: lines.Add("[[block]]Si no tienes escudo cuando le toque, pegará el doble."); break;
                case HordeAim.Echo: lines.Add("[[duel]]Pega la mitad del golpe más fuerte que le hayas dado, hasta " + EnemyCatalog.Scale(FairRules.EchoMost, enemy.Floor) + Now(enemy.Heaviest / 2)); break;
                case HordeAim.HeldHits: lines.Add("[[cards]]Un golpe más por cada carta tuya que tenga agarrada."); break;
                case HordeAim.Parts: lines.Add("[[sandstorm]]Cuanta más vida le quites, menos veces golpeará."); break;
                case HordeAim.Attacks: lines.Add("[[wild]]Un golpe por cada Ataque que juegues este turno."); break;
            }
            if (x.Toll > 0) lines.Add("[[coin]]Se quedará " + x.Toll + " de oro y te pegará la mitad" + (player == null ? "." : player.Gold >= x.Toll ? " (llevas " + player.Gold + ")." : ". Llevas " + player.Gold + ": te pegará entero."));
            if (x.DoublePoison) lines.Add("[[poison]]Doblará el Veneno que tengas" + Now(player?.HeroStatuses[StatusKind.Poison] ?? 0));
            if (x.HealPerPoison > 0) lines.Add("[[heal]]Se curará " + x.HealPerPoison + " por cada Veneno que tengas" + Now((player?.HeroStatuses[StatusKind.Poison] ?? 0) * x.HealPerPoison));
            if (x.Spit && enemy.SwallowedCards.Count > 0) lines.Add("[[cards]]Después escupirá tus cartas en tu descarte.");
            if (x.CopyBlock) lines.Add("[[block]]Ganará tanto escudo como tengas tú" + Now(player?.Block ?? 0));
            if (x.GiveStrength > 0) lines.Add("[[strength]]Te dará " + x.GiveStrength + " de Fuerza para todo el combate.");
            if (x.HealHero > 0) lines.Add("[[heal]]Te curará " + x.HealHero + " de vida.");
            if (x.GiveGold > 0) lines.Add("[[coin]]Te dará " + x.GiveGold + " de oro.");
        }

        private static List<TooltipPanel> IntentPanels(GameContext game, EnemyState enemy)
        {
            var list = new List<TooltipPanel>();
            if (enemy.SeenIntent.Cards == null) return list;
            foreach (var c in enemy.SeenIntent.Cards)
            {
                var card = CombatState.StatusCard(c.Id);
                if (card != null) list.Add(new TooltipPanel(card.Name, CardRuleLines(game, card), "cards", new Rgba(170, 230, 110), "Carta de estado"));
            }
            return list;
        }

        private static readonly Dictionary<IntentKind, string> IntentTitle = new Dictionary<IntentKind, string>
        { [IntentKind.Attack] = "Va a atacar", [IntentKind.Block] = "Va a defenderse", [IntentKind.Buff] = "Va a fortalecerse", [IntentKind.Debuff] = "Va a debilitarte", [IntentKind.Unknown] = "Intención desconocida",
          [IntentKind.Summon] = "Va a invocar", [IntentKind.Stun] = "Está aturdido" };

        public static TooltipContent Intent(GameContext game, EnemyState enemy, Big? hitDamage, CombatState player)
        {
            var it = enemy.SeenIntent;
            var content = new TooltipContent(!string.IsNullOrEmpty(it.Name) ? it.Name : IntentTitle[it.Kind])
            {
                Icon = IntentIcon(it, hitDamage), Subtitle = "Intención de " + enemy.Definition.Name + "  ·  ocurre al terminar tu turno",
                Lines = IntentLines(game, enemy, hitDamage, player), Accent = IntentAccent(it),
            };
            if (!string.IsNullOrEmpty(it.Description)) content.Lines.Add("  " + it.Description);
            content.Panels.AddRange(IntentPanels(game, enemy));
            foreach (var c in it.Cards ?? Array.Empty<StatusCardSpawn>())
                if (CombatState.StatusCard(c.Id) is CardDefinition junk && content.Cards.All(m => m.Card.Id != junk.Id)) content.Cards.Add(new CardMakes.Made(junk, "Mete " + c.Count + " en " + (CardPile.TryGetValue(c.Pile, out var pile) ? pile : "tu mazo")));
            AddGlossary(game.Data.Glossary, content);
            return content;
        }

        public static TooltipPanel StatusPanel(GameContext game, string name, Big stacks, bool onPlayer = false)
        {
            var g = game.Data.Glossary; var buff = g.IsBuffStatus(name);
            var term = g.StatusTerm(name, buff);
            var lines = new List<string>();
            if (!string.IsNullOrEmpty(term.Rule)) lines.Add(term.Rule);
            lines.AddRange(term.Lines ?? Array.Empty<string>());
            if (onPlayer && Array.IndexOf(HeroTimedDebuffs, name) >= 0) lines.Add("  Dura " + stacks + " turno" + (stacks != 1 ? "s" : "") + " (baja 1 al final de tu turno).");
            return new TooltipPanel(name + " " + stacks, lines, term.Icon, buff ? g.BuffTitle : g.DebuffTitle, buff ? "Mejora" : "Perjuicio", name);
        }

        public static TooltipContent Status(GameContext game, string name, Big stacks, bool onPlayer = false)
        {
            var p = StatusPanel(game, name, stacks, onPlayer);
            return new TooltipContent(p.Title) { Lines = p.Lines, Icon = p.Icon, Subtitle = game.Data.Glossary.IsBuffStatus(name) ? "Mejora" : "Perjuicio", Accent = p.Color };
        }

        public static string Identity(GameContext game, EnemyState enemy)
        {
            var profile = EnemyCatalog.Profile(enemy.Definition.Ai);
            if (profile != null) return profile.Identity.Length > 0 ? profile.Identity + ": " + profile.Title : profile.Title;
            if (enemy.Definition.Boss) return "";
            return game.Data.Enemies.TryGetValue(enemy.Definition.Ai, out var e) && !string.IsNullOrEmpty(e.Identity) ? e.Identity + ": " + e.Title : "";
        }

        /// <summary>Pair / group / minion line of the inspect tooltip.</summary>
        public static string PairLine(EnemyState enemy)
        {
            if (!enemy.PaysGold) return "  Esbirro invocado: no da oro.";
            if (string.IsNullOrEmpty(enemy.PairName)) return null;
            if (!EnemyCatalog.IsExpansion(enemy.Definition.Ai)) return "  Pareja: " + enemy.PairName + ". Si cae su pareja, buscará Venganza.";
            var fight = EnemyCatalog.AllBossEncounters.FirstOrDefault(b => b.Linked && b.Name == enemy.PairName);
            if (fight != null) return "  Pareja: " + fight.Name + ". " + fight.Synergy;
            return "  Grupo: " + enemy.PairName + ".";
        }

        public static TooltipContent Enemy(GameContext game, EnemyState enemy, Big? hitDamage, CombatState player)
        {
            var g = game.Data.Glossary; var it = enemy.SeenIntent;
            var lines = new List<string> { "Vida: " + enemy.Hp + " / " + enemy.MaxHp };
            var identity = Identity(game, enemy);
            if (identity.Length > 0) lines.Add(identity);
            var profile = EnemyCatalog.Profile(enemy.Definition.Ai);
            if (profile != null) foreach (var m in profile.Mechanics) lines.Add("  " + m);
            var pairLine = PairLine(enemy);
            if (pairLine != null) lines.Add(pairLine);
            if (enemy.Block > 0) lines.Add("Bloqueo: " + enemy.Block + " (absorbe el próximo daño)");
            var intentLines = IntentLines(game, enemy, hitDamage, player);
            if (!string.IsNullOrEmpty(it.Description)) intentLines.Add("  " + it.Description);
            var panels = new List<TooltipPanel> { new TooltipPanel(!string.IsNullOrEmpty(it.Name) ? "Intención: " + it.Name : "Intención", intentLines, IntentIcon(it, hitDamage), IntentAccent(it)) };
            foreach (var k in enemy.Statuses.Active) panels.Add(StatusPanel(game, StatusNameOf(g, k), enemy.Statuses[k]));
            panels.AddRange(IntentPanels(game, enemy));
            var boss = enemy.Definition.Boss; var elite = enemy.Definition.Elite;
            var content = new TooltipContent(enemy.Definition.Name)
            {
                Lines = lines, Tag = boss ? "JEFE" : elite ? "ÉLITE" : "", Subtitle = boss ? "Jefe del piso" : elite ? "Élite del piso: suelta una reliquia" : "Enemigo", Panels = panels,
            };
            AddGlossary(g, content);
            return content;
        }

        public const int QuickMaxStatuses = 5;
        public static string InspectHint => Device.Say("  Clic derecho (o mantener pulsado): ver todo", "  Mantén el dedo encima para verlo todo");

        public static string IntentSummary(GameContext game, EnemyState enemy, Big? hitDamage)
        {
            var g = game.Data.Glossary; var it = enemy.SeenIntent; var parts = new List<string>();
            if (it.Kind == IntentKind.Attack)
            {
                var dmg = hitDamage ?? it.Value; var hits = Math.Max(1, it.Hits);
                parts.Add(hits > 1 ? "ataca " + dmg + "×" + hits + " (" + dmg * hits + " de daño)" : "ataca " + dmg + " de daño");
            }
            else if (it.Kind == IntentKind.Block && it.Value > 0) parts.Add("+" + it.Value + " de escudo");
            else if (it.Kind == IntentKind.Buff && (it.Buffs == null || it.Buffs.Length == 0)) parts.Add("se fortalece");
            else if (it.Kind == IntentKind.Debuff && (it.Debuffs == null || it.Debuffs.Length == 0)) parts.Add("te debilita");
            else if (it.Kind == IntentKind.Unknown) parts.Add("¿?");
            if (it.Block > 0) parts.Add("+" + it.Block + " de escudo");
            // The original formats these pairs as "{n} {k}" over (name, n) tuples: name first, then the number.
            if (it.Buffs != null && it.Buffs.Length > 0) { var s = new List<string>(); foreach (var b in it.Buffs) s.Add(StatusNameOf(g, b.Kind) + " " + b.Amount); parts.Add("gana " + string.Join(", ", s)); }
            if (it.Debuffs != null && it.Debuffs.Length > 0) { var s = new List<string>(); foreach (var b in it.Debuffs) s.Add(StatusNameOf(g, b.Kind) + " " + b.Amount); parts.Add("te aplica " + string.Join(", ", s)); }
            if (it.Cards != null && it.Cards.Length > 0) { var s = new List<string>(); foreach (var c in it.Cards) s.Add(c.Count + " carta(s)"); parts.Add("mete " + string.Join(", ", s)); }
            if (it.HealAllies > 0 || it.Lifesteal) parts.Add("se cura");
            if (it.SelfDestruct) parts.Add("¡explota!");
            var head = !string.IsNullOrEmpty(it.Name) ? it.Name + ": " : "";
            return "[[" + IntentIcon(it, hitDamage) + "]]" + head + (parts.Count > 0 ? string.Join(" · ", parts) : "actúa");
        }

        private static List<string> QuickStatusLines(GameContext game, StatusSet statuses)
        {
            var g = game.Data.Glossary;
            var kinds = new List<StatusKind>(statuses.Active);
            var elements = new List<StatusKind>(); var rest = new List<StatusKind>();
            foreach (var k in kinds) (g.ElementColor.ContainsKey(StatusNameOf(g, k)) ? elements : rest).Add(k);
            elements.AddRange(rest);
            var lines = new List<string>();
            for (var i = 0; i < Math.Min(QuickMaxStatuses, elements.Count); i++)
            {
                var name = StatusNameOf(g, elements[i]);
                lines.Add("[[" + g.StatusIconOf(name, g.IsBuffStatus(name)) + "]]" + g.StatusShortText(name, statuses[elements[i]]));
            }
            if (elements.Count > QuickMaxStatuses) lines.Add("  … y " + (elements.Count - QuickMaxStatuses) + " más");
            return lines;
        }

        public static TooltipContent EnemyQuick(GameContext game, EnemyState enemy, Big? hitDamage)
        {
            var lines = new List<string> { "Vida " + enemy.Hp + "/" + enemy.MaxHp + (enemy.Block > 0 ? "  ·  Escudo " + enemy.Block : ""), IntentSummary(game, enemy, hitDamage) };
            lines.AddRange(QuickStatusLines(game, enemy.Statuses)); lines.Add(InspectHint);
            var boss = enemy.Definition.Boss; var elite = enemy.Definition.Elite;
            return new TooltipContent(enemy.Definition.Name)
            {
                Lines = lines, Tag = boss ? "JEFE" : elite ? "ÉLITE" : "",
                Subtitle = boss ? "Jefe del piso" : elite ? "Élite" : !enemy.PaysGold ? "Esbirro"
                    : !string.IsNullOrEmpty(enemy.PairName) ? (EnemyCatalog.IsExpansion(enemy.Definition.Ai) ? "Grupo: " : "Pareja: ") + enemy.PairName : "Enemigo",
            };
        }

        /// <summary>HP the hero would lose to <paramref name="incoming"/> attack damage: Perforante attacks ignore the block.</summary>
        public static Big LossFrom(CombatState state, Big incoming)
        {
            Big pierce = 0;
            foreach (var e in state.Enemies)
                if (e.Alive && e.SeenIntent != null && e.SeenIntent.Kind == IntentKind.Attack && e.SeenIntent.Extras.Pierce && state.CanHit(e)) pierce += e.HitDamage(state.HeroStatuses) * Math.Max(1, e.SeenIntent.Hits);
            pierce = Num.Max(0, Num.Min(pierce, incoming));
            var lost = state.GlassLoss(pierce + Big.Positive(incoming - pierce - state.Block));   // Corazón de Cristal
            if (state.Soldiers > 0) lost = Num.Min(lost, LossBehindSoldiers(state));               // La Legión
            if (state.CannotDie) lost = Num.Min(lost, Big.Positive(state.Hp - 1));                // Aferrarse a la Vida, Arena Contada
            return lost;
        }

        /// <summary>What gets through when a Soldado steps in on every blow that beats the block.</summary>
        private static Big LossBehindSoldiers(CombatState state)
        {
            Big block = state.Block, through = 0; var soldiers = state.Soldiers;
            foreach (var e in state.Enemies)
            {
                if (!e.Alive || e.SeenIntent == null || e.SeenIntent.Kind != IntentKind.Attack || !state.CanHit(e)) continue;
                var blow = e.HitDamage(state.HeroStatuses);
                for (var hit = 0; hit < Math.Max(1, e.SeenIntent.Hits); hit++)
                {
                    var stopped = e.SeenIntent.Extras.Pierce ? 0 : Num.Min(block, blow); block -= stopped; var left = blow - stopped;
                    if (left > 0 && soldiers > 0) { soldiers--; left = Big.Positive(left - StrategyContent.SoldierBlock); }
                    through += left;
                }
            }
            return state.GlassLoss(through);
        }

        public static TooltipContent PlayerQuick(GameContext game, CombatState state, Big incoming)
        {
            var lines = new List<string> { "Vida " + state.Hp + "/" + state.Hero.MaxHp + (state.Block != 0 ? "  ·  Escudo " + state.Block : "") };
            if (incoming != 0)
            {
                var lost = LossFrom(state, incoming);
                lines.Add("[[" + AttackIcon(incoming) + "]]Daño entrante: " + incoming + " → pierdes " + lost);
                if (state.Hp > 0 && lost >= state.Hp) lines.Add("[[lethal]]¡Letal! Consigue escudo o mata a quien ataca.");
            }
            if (state.InPlay.Count > 0) lines.Add("[[ritual]]Poderes: " + PowerText.Summary(state.InPlay));
            lines.AddRange(QuickStatusLines(game, state.HeroStatuses)); lines.Add(InspectHint);
            return new TooltipContent(state.Hero.Name) { Lines = lines, Subtitle = "Tu héroe" };
        }

        public static TooltipContent Player(GameContext game, CombatState state, Big incoming, int luck)
        {
            var g = game.Data.Glossary;
            var lines = new List<string> { "Vida: " + state.Hp + " / " + state.Hero.MaxHp };
            lines.Add(state.Block > 0 ? "[[block]]Bloqueo: " + state.Block + " (absorbe el próximo daño recibido)." : "Sin bloqueo activo.");
            if (incoming != 0)
            {
                var lost = LossFrom(state, incoming);
                lines.Add("[[" + AttackIcon(incoming) + "]]Daño entrante: " + incoming + " de daño; perderías " + lost + " de vida.");
                if (state.Hp > 0 && lost >= state.Hp) lines.Add("[[lethal]]¡Letal! Consigue escudo o mata a quien ataca.");
            }
            if (luck > 0) lines.Add("Suerte: " + luck + " -- más cartas y reliquias doradas, y reliquias de mayor rareza.");
            var content = new TooltipContent(state.Hero.Name) { Lines = lines, Subtitle = "Tu héroe" };
            foreach (var (card, copies) in PowerBar.Group(state.InPlay))
                content.Panels.Add(PowerPanel(game, card, copies, state));
            foreach (var k in state.HeroStatuses.Active)
            {
                var panel = StatusPanel(game, StatusNameOf(g, k), state.HeroStatuses[k], true); var more = StrategyLines(state, k);
                content.Panels.Add(more.Count == 0 ? panel : new TooltipPanel(panel.Title, panel.Lines.Concat(more), panel.Icon, panel.Color, panel.Tag, panel.Key));
            }
            AddGlossary(g, content);
            return content;
        }

        /// <summary>What a status of the hero is about right now: the Citas one by one, what the Soldados stop, what the debt will leave.</summary>
        public static List<string> StrategyLines(CombatState state, StatusKind kind)
        {
            var lines = new List<string>();
            if (kind == StatusKind.Dates) foreach (var d in state.Dates.Take(8)) lines.Add("  " + (d.Turns == 1 ? "Próximo turno" : "En " + d.Turns + " turnos") + ": " + DateText(d) + ".");
            if (kind == StatusKind.Dates && state.Dates.Count > 8) lines.Add("  … y " + (state.Dates.Count - 8) + " más.");
            if (kind == StatusKind.ManaDebt && state.Bankrupt) lines.Add("  Bancarrota: si terminas un turno debiendo más de " + state.BankruptLimit + ", mueres.");
            if (kind == StatusKind.Beast) lines.Add(state.BeastPieces >= StrategyContent.BeastWhole ? "  La Bestia está completa." : "  Piezas: " + state.BeastPieces + " de " + StrategyContent.BeastWhole + ".");
            if (kind == StatusKind.FightLuck) { lines.Add("  Tu Suerte ahora: " + state.LuckNow + "."); if (state.CanCrit) lines.Add("  Críticos: " + PowerText.CritText(state)); }
            if (kind == StatusKind.Form) foreach (var form in state.Forms) lines.Add("  " + form.Form + ": " + form.Text);
            if (kind == StatusKind.RuleOfTurn) lines.Add("  Este turno: " + CombatScene.RuleText(state.Rule) + ".");
            if (kind == StatusKind.Captains && state.CaptainBlow > BreakerContent.CaptainDamage) lines.Add("  Con tu Fuerza, cada uno golpea por " + state.CaptainBlow + ".");
            if (kind == StatusKind.Gamble) lines.Add("  Si mata, hará ×" + state.GambleTimes + ".");
            if (kind == StatusKind.Dates && state.DateForce > BreakerContent.One) lines.Add("  Segunda Manecilla: valen " + Numbers.Times(state.DateForce) + ".");
            if (kind == StatusKind.Soldiers && state.SoldiersThatStay > 0) lines.Add("  Los que sigan vivos te acompañarán al siguiente combate.");
            return lines;
        }

        private static string DateText(Appointment d)
        {
            switch (d.Kind)
            {
                case DateKind.Mana: return "+" + d.Amount + " de maná y robas " + d.Amount;
                case DateKind.Block: return d.Amount + " de escudo";
                case DateKind.Meteor: return d.Amount + " de daño a todos";
                case DateKind.Multi: return "tu Multi " + Numbers.Times(d.Amount);
                case DateKind.Comet: return "un cometa hace " + d.Amount + " de daño";
                default: return "se juega " + d.Card.Name;
            }
        }

        /// <summary>What a card of the hand is in this fight besides what it says: a false copy, one that changed, one that costs credit.</summary>
        public static void HandNotes(TooltipContent content, CombatState state, CardDefinition card)
        {
            if (state.IsForged(card)) content.Lines.Add("Copia falsa: se agota al jugarla.");
            if (state.IsTransformed(card)) content.Lines.Add("Se ha transformado: cuesta menos hasta que la juegues.");
            var credit = state.CreditCost(card);
            if (credit > 0) content.Lines.Add("Te falta maná: quedarás a deber " + credit + ".");
            if (card.Id == BreakerContent.GoldInk) { if (!state.CanGildPage) content.Lines.Add("Ahora no tienes una Página que mejorar: te dará " + StrategyContent.DryInkBlock + " de escudo y seguirá en tu mazo."); }
            else if (StrategyContent.IsInk(card.Id) && !state.CanWrite) content.Lines.Add("Ahora no tienes una Página con sitio: te dará " + StrategyContent.DryInkBlock + " de escudo y seguirá en tu mazo.");
            if (card.Id == StrategyContent.CheapCopy) content.Lines.Add(state.LastForgeable != null ? "Ahora copiaría " + state.LastForgeable.Name + "." : "Aún no has jugado ninguna carta que copiar.");
            if (card.Id == BreakerContent.Victory) content.Lines.Add("Ahora cuesta " + state.VictoryPrice(card) + " de oro.");
            if (card.Id == "a_vitrina") content.Lines.Add("Tienes " + state.RelicCount + (state.RelicCount == 1 ? " reliquia." : " reliquias."));
            if (card.Id == "wr_palanca") content.Lines.Add("Ahora daría +" + state.Strength / (card.Upgraded ? BreakerContent.LeverStrength - 1 : BreakerContent.LeverStrength) + " Multi.");
            if (card.IsAttack && state.CanCrit) content.Lines.Add("[[crit]]Crítico: " + PowerText.CritText(state));
            if (BreakerContent.IsWolf(card.Id)) content.Lines.Add("Ha matado a " + card.Growth + (card.Growth == 1 ? " enemigo." : " enemigos."));
            if (card.Id == BreakerContent.Spark || card.Id == BreakerContent.WiseSpark) content.Lines.Add("La has jugado " + card.Growth + (card.Growth == 1 ? " vez." : " veces."));
            if (card.Id == "wr_el_martirio") content.Lines.Add("Ahora tienes " + state.WoundCount + (state.WoundCount == 1 ? " Herida." : " Heridas."));
        }

        // ------------------------------------------------------------------ powers
        public static readonly Rgba PowerColor = new Rgba(178, 120, 245);

        /// <summary>Hover on a power badge: what it does now with every copy, how copies stack, its state this turn.</summary>
        public static TooltipContent Power(GameContext game, CardDefinition card, int copies, CombatState state)
        {
            var content = new TooltipContent(ChromaFx.Title(card.Name, card.Chroma))
            {
                Icon = StrategyContent.IsWeapon(card.Id) ? "weapon" : "ritual", Cards = CardMakes.Of(card), Subtitle = StrategyContent.IsWeapon(card.Id) ? "Arma equipada" : "Poder  ·  activo todo el combate", Tag = copies > 1 ? "×" + copies : "",
                Accent = PowerColor, Lines = PowerText.Lines(game, card, copies, state),
            };
            AddGlossary(game.Data.Glossary, content);
            return content;
        }

        public static TooltipPanel PowerPanel(GameContext game, CardDefinition card, int copies, CombatState state) =>
            new TooltipPanel(ChromaFx.Title(card.Name, card.Chroma), PowerText.Lines(game, card, copies, state), StrategyContent.IsWeapon(card.Id) ? "weapon" : "ritual", PowerColor,
                copies > 1 ? "×" + copies : StrategyContent.IsWeapon(card.Id) ? "ARMA" : "PODER", "power:" + card.Id);

        // ------------------------------------------------------------------ relics, piles, mana
        public static TooltipContent Relic(GameContext game, RelicDefinition relic, ChromaKind chroma, bool active = true)
        {
            var lines = new List<string> { relic.Description, "Rareza: " + RunContent.RarityLabel(relic.Rarity) };
            if (relic.ClassId != "neutral" && CardClassLabel.TryGetValue(relic.ClassId, out var cl)) lines.Add("Solo para " + cl);
            if (chroma != ChromaKind.None) lines.Add(ChromaFx.Style(chroma).RelicNote);
            lines.Add(""); lines.Add(active ? "Estado: Activo" : "Estado: Agotado");
            var content = new TooltipContent(ChromaFx.Title(relic.Name, chroma)) { Lines = lines, Subtitle = "Reliquia", Cards = CardMakes.OfRelic(relic.Tag) };
            AddFamilies(game, content, relic.Tag); AddGlossary(game.Data.Glossary, content);
            return content;
        }
        /// <summary>The families of a relic (Domain RelicFamily): how many she has and what the third one makes of her.</summary>
        private static void AddFamilies(GameContext game, TooltipContent content, string tag)
        {
            foreach (var family in LegendContent.FamiliesOf(tag))
            {
                if (content.Panels.Any(p => p.Title == family.Name)) continue; var have = game.Run?.PiecesOf(family) ?? 0; var done = have >= RelicFamily.Needs;
                content.Panels.Add(new TooltipPanel(family.Name, new[] { "Con " + RelicFamily.Needs + " reliquias de " + family.Name + " te transformas en " + family.Form + ": " + char.ToLowerInvariant(family.Text[0]) + family.Text.Substring(1) }, "form", NewFormOverlay.LightOf(family.Id), done ? "¡Lo eres!" : have > 0 ? "Tienes " + have + " de " + RelicFamily.Needs : ""));
            }
        }
        public static TooltipContent Relic(GameContext game, OwnedRelic relic) => Relic(game, relic.Definition, relic.Chroma, relic.Active);

        /// <summary>A relic of the list: one relic, or relics fused together (every part with its effect and state).</summary>
        public static TooltipContent Relic(GameContext game, RelicSlot slot)
        {
            if (!slot.Fused) return Relic(game, slot.Main);
            var lines = new List<string>();
            foreach (var p in slot.Parts)
            {
                lines.Add(ChromaFx.Title(p.Definition.Name, p.Chroma) + ": " + p.Definition.Description + (p.Active ? "" : " (Agotada)"));
            }
            if (slot.Chroma != ChromaKind.None) lines.Add(ChromaFx.Style(slot.Chroma).RelicNote);
            lines.Add(""); lines.Add("Fusionadas por La Alquimista: cuentan como una sola reliquia.");
            var content = new TooltipContent(slot.Name) { Lines = lines, Subtitle = "Reliquia fusionada" };
            foreach (var p in slot.Parts) foreach (var made in CardMakes.OfRelic(p.Definition.Tag)) if (content.Cards.All(m => m.Card.Id != made.Card.Id)) content.Cards.Add(made);
            foreach (var p in slot.Parts) AddFamilies(game, content, p.Definition.Tag);
            AddGlossary(game.Data.Glossary, content);
            return content;
        }

        public static TooltipContent Pile(string label, int count, bool isDraw, IList<string> nextCards = null)
        {
            if (isDraw)
            {
                var lines = new List<string> { count + " carta(s) restantes.", Device.Say("Haz clic para ver las cartas.", "Mantén el dedo para leer esto; tócala para ver las cartas."), "", "Cuando se agota se baraja la pila de descarte y se convierte en la nueva pila." };
                if (nextCards != null && nextCards.Count > 0)
                {
                    lines.Add(""); lines.Add("Catalejo · próximas cartas:");
                    for (var i = 0; i < nextCards.Count; i++) lines.Add("  " + (i + 1) + ". " + nextCards[i]);
                }
                return new TooltipContent("Pila de Robo") { Icon = "draw", Lines = lines };
            }
            return new TooltipContent("Pila de Descarte")
            {
                Icon = "spoil", Lines = new List<string> { count + " carta(s) descartadas.", Device.Say("Haz clic para ver las cartas.", "Mantén el dedo para leer esto; tócala para ver las cartas."), "", "Se baraja en la pila de robo cuando ésta se queda sin cartas." },
            };
        }

        public static TooltipContent Mana(Big current, Big maximum) => new TooltipContent("Maná")
        { Icon = "mana", Lines = new List<string> { "Disponible: " + current + " / " + maximum, "", "Recurso para jugar cartas. Se recarga completamente al inicio de cada turno." } };

        // ------------------------------------------------------------------ renderer
        public const int MainW = 318, PanelW = 318, Pad = 9, Gap = 3, StackGap = 5, Corner = 5, OffX = 18, OffY = -6, IconW = 28;
        /// <summary>Chip height, gaps between chips and rows, text padding (cards).</summary>
        public const int ChipH = 22, ChipGap = 5, ChipRowGap = 4, ChipPad = 7;
        // opaque: the cards and the room behind a tooltip never show through its text
        private static readonly Rgba Bg = new Rgba(16, 13, 26), PanelBg = new Rgba(22, 18, 34), Accent0 = new Rgba(215, 180, 75);

        private struct Row { public Sprite Icon; public bool HasIcon, Dot, First; public RichLine Line; public int Indent; }
        private sealed class Head { public Sprite Icon; public bool HasIcon; public int TitleX; public string Tag; public FontFace TagFont; public List<string> Lines = new List<string>(); public FontFace Font; public Rgba Color; public int H; }
        private sealed class Block { public bool Main; public Head Head; public List<RichLine> Sub; public List<Row> Rows; public int H; public Rgba Accent; public Rgba Color; public bool Bold;
            public List<(TooltipChip chip, RectF rect)> Chips = new List<(TooltipChip, RectF)>(); public int ChipsH; }
        private sealed class Layout { public List<List<Block>> Columns = new List<List<Block>>(); public int W, H, Dropped; public bool Hidden; public List<(CardMakes.Made made, RichLine[] how, float scale)> Cards = new List<(CardMakes.Made, RichLine[], float)>(); }

        private static readonly Dictionary<string, Layout> layouts = new Dictionary<string, Layout>();
        private static readonly Queue<string> layoutOrder = new Queue<string>();

        private static List<Row> Body(GameContext game, List<string> lines, FontFace font, int width, Rgba baseColor, bool listed = false)
        {
            var g = game.Data.Glossary; var rows = new List<Row>();
            foreach (var original in lines)
            {
                if (original == "") { rows.Add(new Row()); continue; }
                var raw = original; Sprite icon = default; var hasIcon = false;
                var m = IconPrefix.Match(raw);
                if (m.Success) { icon = game.Art.Icon(m.Groups[1].Value); hasIcon = icon.Valid; raw = raw.Substring(m.Length); }
                var dim = raw.StartsWith("  ");
                var dot = listed && !hasIcon && !dim;
                var indent = listed ? 21 : hasIcon ? icon.W + 5 : dim ? 8 : 0;
                var parts = RichText.Lines(g, raw.Trim(), font, width - indent, dim ? g.Dim : baseColor);
                for (var k = 0; k < parts.Length; k++) rows.Add(new Row { Icon = icon, HasIcon = hasIcon && k == 0, Dot = dot && k == 0, First = listed && k == 0 && !dim && rows.Count > 0, Line = parts[k], Indent = indent });
            }
            return rows;
        }
        private static int RowH(Row r) => Math.Max(r.Line.Height, r.HasIcon ? r.Icon.H - 2 : 0);
        private static int BodyHeight(List<Row> rows) { var h = 0; foreach (var r in rows) h += r.Line == null ? Gap * 2 : RowH(r) + Gap + (r.First ? EffectGap : 0); return h; }
        private const int EffectGap = 5, CardColumn = 150;

        private static List<string> WordWrap(string text, FontFace font, int maxW)
        {
            var lines = new List<string>(); var current = "";
            foreach (var word in text.Split(new[] { ' ', '\n', '\t' }, StringSplitOptions.RemoveEmptyEntries))
            {
                var test = (current + " " + word).Trim();
                if (font.Width(test) <= maxW) current = test;
                else { if (current.Length > 0) lines.Add(current); current = word; }
            }
            if (current.Length > 0) lines.Add(current);
            if (lines.Count == 0) lines.Add(text);
            return lines;
        }

        private static Head MakeHead(GameContext game, string title, string icon, string tag, Rgba color, FontFace titleFont, FontFace tagFont, int width)
        {
            var h = new Head { Font = titleFont, Color = color, TagFont = tagFont, Tag = string.IsNullOrEmpty(tag) ? null : tag };
            if (!string.IsNullOrEmpty(icon)) { h.Icon = game.Art.Icon(icon); h.HasIcon = h.Icon.Valid; }
            h.TitleX = h.HasIcon ? IconW + 6 : 0;
            var room = width - h.TitleX - (h.Tag != null ? tagFont.Width(h.Tag) + 8 : 0);
            if (!string.IsNullOrEmpty(title)) h.Lines = WordWrap(title, titleFont, room);
            h.H = Math.Max(h.HasIcon ? IconW : 0, h.Lines.Count * titleFont.Height);
            return h;
        }

        private static Rgba Dim(Rgba c, double k) => new Rgba((int)(c.R * k), (int)(c.G * k), (int)(c.B * k));

        private static Block MeasureMain(GameContext game, TooltipContent content)
        {
            var f = game.Fonts; var inner = MainW - Pad * 2;
            var accent = content.Accent ?? Accent0;
            var b = new Block { Main = true, Accent = accent, Bold = content.Bold };
            b.Head = MakeHead(game, content.Title, content.Icon, content.Tag, accent, content.Bold ? f.Bold(16) : f.Get(16), content.Bold ? f.Get(13) : f.Get(11), inner);
            if (content.Chips.Count > 0)
            {
                PlaceChips(game, content.Chips, inner, b.Chips, out b.ChipsH);
                b.Sub = new List<RichLine>();
            }
            else b.Sub = string.IsNullOrEmpty(content.Subtitle) ? new List<RichLine>() : new List<RichLine>(RichText.Lines(game.Data.Glossary, content.Subtitle, f.Get(11), inner, new Rgba(160, 152, 138)));
            b.Rows = Body(game, content.Lines, f.Get(13), inner, game.Data.Glossary.Body, content.Listed);
            var h = Pad * 2 + b.Head.H; foreach (var s in b.Sub) h += s.Height; if (b.Sub.Count > 0) h += 2;
            if (b.ChipsH > 0) h += 6 + b.ChipsH;
            if (b.Rows.Count > 0) h += 10 + BodyHeight(b.Rows);
            b.H = h;
            return b;
        }

        /// <summary>Width of a chip: padding, gem or icon, the ink-outlined label.</summary>
        public static int ChipWidth(Art art, TooltipChip chip)
        {
            var w = ChipPad * 2 + PixelUi.InkTextWidth(art, chip.Text, 13, chip.Gem);
            if (chip.Gem) w += 12; else if (!string.IsNullOrEmpty(chip.Icon) && art.Icon(chip.Icon).Valid) w += art.Icon(chip.Icon).W + 3;
            return w;
        }

        /// <summary>Chips left to right, wrapping to a new row when the next one does not fit (rects relative to the body's top-left).</summary>
        private static void PlaceChips(GameContext game, List<TooltipChip> chips, int width, List<(TooltipChip, RectF)> placed, out int height)
        {
            float x = 0, y = 0;
            foreach (var chip in chips)
            {
                var w = Math.Min(width, ChipWidth(game.Art, chip));
                if (x > 0 && x + w > width) { x = 0; y += ChipH + ChipRowGap; }
                placed.Add((chip, new RectF(x, y, w, ChipH)));
                x += w + ChipGap;
            }
            height = chips.Count > 0 ? (int)y + ChipH : 0;
        }

        /// <summary>The chip rects of a tooltip's main box, relative to its top-left (layout tests).</summary>
        public static List<RectF> ChipRects(GameContext game, TooltipContent content)
        {
            var main = MeasureMain(game, content); var list = new List<RectF>();
            var top = Pad + main.Head.H + 6;
            foreach (var (_, r) in main.Chips) list.Add(r.Move(Pad, top));
            return list;
        }

        /// <summary>The rarity chip of a card (gem + "Legendaria"…), also shown under the cards offered in rewards and packs.</summary>
        public static TooltipChip RarityChip(int rarity) => new TooltipChip(RunContent.RarityLabel(Math.Max(1, Math.Min(5, rarity))), RarityInk(rarity), null, true);

        /// <summary>A chip centred on (cx, cy); returns its rect.</summary>
        public static RectF DrawChipCentered(Canvas canvas, Art art, TooltipChip chip, float cx, float cy)
        {
            var w = ChipWidth(art, chip);
            var r = new RectF((float)Math.Floor(cx - w / 2f), (float)Math.Floor(cy - ChipH / 2f), w, ChipH);
            DrawChip(canvas, art, chip, r);
            return r;
        }

        public static void DrawChip(Canvas canvas, Art art, TooltipChip chip, RectF r)
        {
            var c = chip.Color;
            PixelUi.PixelBox(canvas, r, Glows.Scaled(c, 0.2), Glows.Scaled(c, 0.78), Glows.Scaled(c, 0.34));
            var x = r.X + ChipPad;
            if (chip.Gem)
            {
                float gx = (float)Math.Floor((x + 4) / 2) * 2 - 4, gy = (float)Math.Floor(r.CenterY / 2) * 2 - 4;
                canvas.Fill(new RectF(gx + 2, gy, 4, 8), Colors.Ink); canvas.Fill(new RectF(gx, gy + 2, 8, 4), Colors.Ink);
                canvas.Fill(new RectF(gx + 2, gy + 2, 4, 4), c); canvas.Fill(new RectF(gx + 2, gy + 2, 2, 2), Glows.Scaled(c, 1.5));
                x += 12;
            }
            else if (!string.IsNullOrEmpty(chip.Icon))
            {
                var icon = art.Icon(chip.Icon);
                if (icon.Valid) { canvas.Blit(icon, x - 1, (float)Math.Floor(r.CenterY - icon.H / 2f)); x += icon.W + 3; }
            }
            PixelUi.InkText(canvas, art, chip.Text, 13, Anchor.MidLeft, x, r.CenterY - 1, Glows.Scaled(c, 1.18), false, chip.Gem);
        }

        private static Block MeasurePanel(GameContext game, TooltipPanel panel)
        {
            var f = game.Fonts; var inner = PanelW - Pad * 2;
            var b = new Block { Color = panel.Color };
            b.Head = MakeHead(game, panel.Title, panel.Icon, panel.Tag, panel.Color, f.Get(14), f.Get(11), inner);
            b.Rows = Body(game, panel.Lines, f.Get(12), inner, new Rgba(214, 208, 196));
            b.H = Pad * 2 - 2 + b.Head.H + (b.Rows.Count > 0 ? 4 + BodyHeight(b.Rows) : 0);
            return b;
        }

        /// <summary>The boxes in two columns as low as they can be, from <paramref name="room"/> px on, each one where it first fits: the explanation of a card in the hand leaves the enemies
        /// and what the card would do to them in sight. Null: they do not fit.</summary>
        private static List<List<Block>> Low(Block main, List<Block> panels, int room, int limit)
        {
            for (var most = room; most <= limit; most += 24)
            {
                var columns = new List<List<Block>> { new List<Block> { main } }; var tall = new List<int> { main.H }; if (main.H > most) continue; var fits = true;
                foreach (var b in panels)
                {
                    var at = tall.FindIndex(h => h + StackGap + b.H <= most); if (at < 0 && columns.Count < 2 && b.H <= most) { columns.Add(new List<Block>()); tall.Add(-StackGap); at = 1; }
                    if (at < 0) { fits = false; break; } columns[at].Add(b); tall[at] += StackGap + b.H;
                }
                if (fits) return columns;
            }
            return null;
        }

        private static Layout Build(GameContext game, TooltipContent content, int screenH, int room = 0, int columns = 2, bool compact = false)
        {
            var key = content.Key() + "\u0004" + screenH + "/" + room + "/" + columns + (compact ? "c" : "");
            if (layouts.TryGetValue(key, out var hit)) return hit;
            var main = MeasureMain(game, content);
            var layout = new Layout();
            layout.Columns.Add(new List<Block> { main });
            var colH = main.H; var hidden = 0; var limit = screenH - 8; var panels = content.Panels.Select(p => MeasurePanel(game, p)).ToList();
            var low = room > 0 ? Low(main, panels, room, limit) : null; if (low != null) { layout.Columns = low; panels.Clear(); }
            foreach (var b in panels)
            {
                if (colH + StackGap + b.H > limit && layout.Columns.Count < columns) { layout.Columns.Add(new List<Block>()); colH = -StackGap; }
                if (colH + StackGap + b.H > limit - 30) { hidden++; continue; }
                layout.Columns[layout.Columns.Count - 1].Add(b); colH += StackGap + b.H;
            }
            if (content.Cards.Count > 0)
            {
                var some = content.Cards.Take(3).ToList(); var scale = some.Count == 1 ? 1f : some.Count == 2 ? 0.9f : 0.72f; var tall = 0;
                foreach (var made in some)
                {
                    var how = RichText.Lines(game.Data.Glossary, made.How + ":", game.Fonts.Get(13), CardColumn - 14, new Rgba(236, 224, 196)); layout.Cards.Add((made, how, scale));
                    tall += how.Sum(l => l.Height) + 12 + (int)(CardWidget.CardH * scale) + 10;
                }
                if (compact && tall > limit) { layout.Cards.Clear(); hidden++; } else { layout.W = CardColumn + 6; layout.H = tall; }
            }
            layout.Hidden = hidden > 0; layout.Dropped = hidden;
            var last = layout.Columns.Count - 1; if (compact) for (var c = 0; c < layout.Columns.Count; c++) if (layout.Columns[c].Sum(b => b.H + StackGap) < layout.Columns[last].Sum(b => b.H + StackGap)) last = c;   // where there is most room
            if (hidden > 0) layout.Columns[last].Add(MeasurePanel(game, new TooltipPanel("+" + hidden + " más", new[] { Device.Say("Clic derecho para verlo todo.", "Mantén el dedo para verlo todo.") }, "unknown", new Rgba(176, 170, 160))));
            foreach (var col in layout.Columns) { var h = 0; foreach (var b in col) h += b.H; h += StackGap * (col.Count - 1); layout.H = Math.Max(layout.H, h); }
            layout.W += MainW * layout.Columns.Count + 6 * (layout.Columns.Count - 1);
            layouts[key] = layout; layoutOrder.Enqueue(key);
            if (layoutOrder.Count > (Device.Touch ? 200 : 48)) layouts.Remove(layoutOrder.Dequeue());
            return layout;
        }

        public static (int w, int h) Size(GameContext game, TooltipContent content) { var l = Build(game, content, Canvas.Height); return (l.W, l.H); }

        private static void DrawBox(Canvas canvas, RectF rect, Rgba bg, Rgba border)
        {
            canvas.Rect(rect, bg, 0, Corner);
            canvas.Rect(rect, border, 1, Corner);
            var hl = new Rgba(Math.Min(255, border.R + 40), Math.Min(255, border.G + 40), Math.Min(255, border.B + 40));
            canvas.Line(rect.X + Corner, rect.Y + 1, rect.Right - Corner - 1, rect.Y + 1, hl);
        }

        private static int DrawHead(Canvas canvas, Head head, int x, int y, int width)
        {
            if (head.HasIcon)
            {
                int iw = head.Icon.W * 2, ih = head.Icon.H * 2;
                canvas.BlitRect(head.Icon, new RectF(x - 2, y + head.H / 2 - ih / 2, iw, ih), Rgba.White);
            }
            var ty = y + (head.H - head.Lines.Count * head.Font.Height) / 2;
            foreach (var s in head.Lines) { head.Font.Draw(canvas, s, x + head.TitleX, ty, head.Color); ty += head.Font.Height; }
            if (head.Tag != null) head.TagFont.Draw(canvas, head.Tag, x + width - head.TagFont.Width(head.Tag), y + head.H / 2 - head.TagFont.Height / 2, new Rgba(210, 200, 180));
            return y + head.H;
        }

        private static void DrawRows(Canvas canvas, List<Row> rows, int x, int y)
        {
            foreach (var r in rows)
            {
                if (r.Line == null) { y += Gap * 2; continue; }
                if (r.First) y += EffectGap;
                var rh = RowH(r);
                if (r.Dot) { var dy = y + r.Line.Height / 2 - 2; canvas.Fill(new RectF(x + 5, dy, 4, 4), new Rgba(214, 180, 104)); canvas.Fill(new RectF(x + 5, dy, 2, 2), new Rgba(255, 236, 180)); }
                if (r.HasIcon) canvas.Blit(r.Icon, x - 1, y + rh / 2 - r.Icon.H / 2);
                r.Line.Draw(canvas, x + r.Indent, y + (rh - r.Line.Height) / 2);
                y += rh + Gap;
            }
        }

        private static void DrawLayout(Canvas canvas, GameContext game, Layout layout, int tx, int ty, int? second = null)
        {
            for (var c = 0; c < layout.Columns.Count; c++)
            {
                var x = c == 1 && second.HasValue ? second.Value : tx + c * (MainW + 6); var y = ty;
                foreach (var b in layout.Columns[c])
                {
                    if (b.Main)
                    {
                        var box = new RectF(x, y, MainW, b.H);
                        DrawBox(canvas, box, Bg, Dim(b.Accent, 0.85));
                        if (b.Bold) canvas.Rect(box.Inflate(-1, -1), Dim(b.Accent, 0.7), 1, Corner);   // 2 px rarity frame
                        var cy = DrawHead(canvas, b.Head, x + Pad, y + Pad, MainW - Pad * 2);
                        if (b.ChipsH > 0)
                        {
                            cy += 6;
                            foreach (var (chip, r) in b.Chips) DrawChip(canvas, game.Art, chip, r.Move(x + Pad, cy));
                            cy += b.ChipsH;
                        }
                        foreach (var s in b.Sub) { s.Draw(canvas, x + Pad, cy + 1); cy += s.Height; }
                        if (b.Rows.Count > 0)
                        {
                            cy += 5;
                            canvas.Line(x + Pad, cy, x + MainW - Pad, cy, Dim(b.Accent, 0.45));
                            cy += 5;
                            DrawRows(canvas, b.Rows, x + Pad, cy);
                        }
                        y += b.H + StackGap;
                    }
                    else
                    {
                        DrawBox(canvas, new RectF(x, y, PanelW, b.H), PanelBg, Dim(b.Color, 0.55));
                        var cy = DrawHead(canvas, b.Head, x + Pad, y + Pad - 2, PanelW - Pad * 2);
                        if (b.Rows.Count > 0) DrawRows(canvas, b.Rows, x + Pad, cy + 4);
                        y += b.H + StackGap;
                    }
                }
            }
            if (layout.Cards.Count == 0) return;
            var cx = tx + layout.Columns.Count * (MainW + 6); var top = ty;
            foreach (var (made, how, scale) in layout.Cards)
            {
                var head = how.Sum(l => l.Height) + 8; DrawBox(canvas, new RectF(cx, top, CardColumn, head), PanelBg, new Rgba(150, 128, 84)); var hy = top + 4;
                foreach (var line in how) { line.Draw(canvas, cx + (CardColumn - line.Width) / 2, hy); hy += line.Height; }
                var h = (int)(CardWidget.CardH * scale); top += head + 4;
                CardWidget.DrawAt(canvas, game, made.Card, cx + CardColumn / 2, top + h / 2, CardShow.With(0, 0), scale, 0f, null);
                top += h + 10;
            }
        }

        private static string shown;
        /// <summary>What was explained in this frame (null: nothing). A tap on something that has an explanation shows it first (<see cref="FingerInput"/>).</summary>
        public static string Shown { get => shown; set { shown = value; boxes.Clear(); about = null; } }
        /// <summary>On a phone: where the explanation of this frame is, and what it explains.</summary>
        private static readonly List<RectF> boxes = new List<RectF>(); private static RectF? about;
        public static IReadOnlyList<RectF> Boxes => boxes;
        /// <summary>The explanation on screen hides this point: a finger there is for the explanation, not for what is under it (what it explains itself is never hidden to the finger).</summary>
        public static bool Hides(float x, float y)
        {
            if (shown == null || about.HasValue && about.Value.Contains(x, y)) return false;
            foreach (var r in boxes) if (r.Contains(x, y)) return true; return false;
        }
        /// <summary>A list is sliding under the finger: nothing is explained meanwhile.</summary>
        public static bool Hush { get; set; }
        /// <summary>On a phone the letters of an explanation are up to this many times as large.</summary>
        public const float TouchZoom = 1.5f;

        /// <summary>On a phone: where an explanation goes and how large. <see cref="Second"/>: its second column goes apart, from there on (canvas px).</summary>
        private sealed class Spot { public Layout Layout; public float Zoom, X, Y; public float? Second; public RectF Rect => new RectF(X, Y, Second.HasValue ? Second.Value + MainW * Zoom - X : Layout.W * Zoom, Layout.H * Zoom); }
        private static string spotKey; private static Spot spotHit;

        private static RectF Paint(Canvas canvas, GameContext game, Spot s)
        {
            canvas.PushTransform(Mat2D.Scale(s.Zoom, s.Zoom).Then(Mat2D.Translate(s.X, s.Y))); DrawLayout(canvas, game, s.Layout, 0, 0, s.Second.HasValue ? (int)((s.Second.Value - s.X) / s.Zoom) : (int?)null); canvas.PopTransform();
            for (var c = 0; c < s.Layout.Columns.Count; c++)
            {
                var h = -StackGap; foreach (var b in s.Layout.Columns[c]) h += b.H + StackGap;
                boxes.Add(new RectF(c == 1 && s.Second.HasValue ? s.Second.Value : s.X + c * (MainW + 6) * s.Zoom, s.Y, MainW * s.Zoom, h * s.Zoom));
            }
            if (s.Layout.Cards.Count > 0) boxes.Add(new RectF(s.X + s.Layout.Columns.Count * (MainW + 6) * s.Zoom, s.Y, CardColumn * s.Zoom, s.Layout.H * s.Zoom));
            return s.Rect;
        }

        /// <summary>As large as it fits in <paramref name="area"/>, against its left or its right side and as near <paramref name="y"/> as it can be; null when it does not fit at
        /// <paramref name="least"/> times its size.</summary>
        private static Spot Large(GameContext game, TooltipContent content, RectF area, bool left, float y, float least)
        {
            for (var zoom = TouchZoom; zoom >= least - 0.001f; zoom -= 0.05f)
            {
                int w = (int)(area.W / zoom), h = (int)(area.H / zoom); if (w < MainW || h < 60) continue;
                var layout = Build(game, content, h + 8, w >= MainW * 2 + 6 ? 120 : 0); if (layout.W > w || layout.H > h || layout.Hidden) continue;
                float tw = layout.W * zoom, th = layout.H * zoom;
                return new Spot { Layout = layout, Zoom = zoom, X = (float)Math.Floor(left ? area.X : area.Right - tw), Y = (float)Math.Floor(Math.Max(area.Y, Math.Min(y, area.Bottom - th))) };
            }
            return null;
        }

        /// <summary>A finger stays on what is explained: it says everything, wherever it fits. Otherwise what does not fit in the free strip of a screen is left for then («+1 más»).</summary>
        public static bool Held { get; set; }

        /// <summary>In a free strip of the screen, in as many columns as it takes and beside what it explains (<paramref name="of"/>). Whole if it fits; if not, without the boxes that do not.</summary>
        private static Spot Spread(GameContext game, TooltipContent content, RectF area, RectF of)
        {
            Layout At(float zoom, bool whole)
            {
                int w = (int)(area.W / zoom), h = (int)(area.H / zoom); if (w < MainW + (content.Cards.Count > 0 ? CardColumn + 6 : 0) || h < 60) return null;
                var layout = Build(game, content, whole ? h + 8 : h - 24, 0, Math.Min(4, (w - (content.Cards.Count > 0 ? CardColumn + 6 : 0) + 6) / (MainW + 6)), !whole); return layout.W > w || layout.H > h || whole && layout.Hidden ? null : layout;
            }
            Spot Put(Layout layout, float zoom)
            {
                float tw = layout.W * zoom, th = layout.H * zoom; var side = area.Right <= of.X || area.X >= of.Right;
                var x = side ? area.Right <= of.X ? area.Right - tw : area.X : Math.Max(area.X, Math.Min(of.CenterX - tw / 2f, area.Right - tw));
                var y = side ? Math.Max(area.Y, Math.Min(of.Y, area.Bottom - th)) : area.CenterY < of.CenterY ? area.Bottom - th : area.Y;
                return new Spot { Layout = layout, Zoom = zoom, X = (float)Math.Floor(x), Y = (float)Math.Floor(y) };
            }
            for (var zoom = TouchZoom; zoom >= 0.999f; zoom -= 0.05f) if (At(zoom, true) is Layout all) return Put(all, zoom);
            var fewest = At(1f, false); if (fewest == null) return null;
            for (var zoom = 1.25f; zoom >= 1.049f; zoom -= 0.05f) if (At(zoom, false) is Layout some && some.Dropped <= fewest.Dropped) return Put(some, zoom);
            return Put(fewest, 1f);
        }

        /// <summary>One column on each side of what it explains.</summary>
        private static Spot Around(GameContext game, TooltipContent content, RectF left, RectF right, float y, float least)
        {
            if (content.Cards.Count > 0) return null;
            for (var zoom = TouchZoom; zoom >= least - 0.001f; zoom -= 0.05f)
            {
                int w = (int)(Math.Min(left.W, right.W) / zoom), h = (int)(left.H / zoom); if (w < MainW || h < 60) continue;
                var layout = Build(game, content, h + 8); if (layout.H > h || layout.Hidden || layout.Columns.Count != 2) continue;
                return new Spot { Layout = layout, Zoom = zoom, X = (float)Math.Floor(left.Right - MainW * zoom), Y = (float)Math.Floor(Math.Max(left.Y, Math.Min(y, left.Bottom - layout.H * zoom))), Second = (float)Math.Floor(right.X) };
            }
            return null;
        }

        /// <summary>On a phone: in the free strip of the screen if it has one (<paramref name="clear"/>), else on the side of what it explains that has more room, and never over it.</summary>
        private static RectF DrawForFinger(Canvas canvas, GameContext game, TooltipContent content, (float x, float y) finger, RectF? beside, float floor, RectF? clear)
        {
            const float edge = 6f, gap = 10f; var of = beside ?? new RectF(finger.x - 44, finger.y - 44, 88, 88); about = beside;
            if (Held) clear = null; var key = content.Key() + "\u0005" + of + floor + clear; if (key == spotKey) return Paint(canvas, game, spotHit);
            Spot Find()
            {
                Spot s; if (clear.HasValue && (s = Spread(game, content, clear.Value, of)) != null) return s;
                var tall = Math.Min(floor, Canvas.Height - edge) - edge; var left = new RectF(edge, edge, Math.Max(0, of.X - gap - edge), tall); var right = new RectF(of.Right + gap, edge, Math.Max(0, Canvas.Width - edge - of.Right - gap), tall);
                var (first, second) = right.W >= left.W ? (right, left) : (left, right);
                Spot Side(float least) => Large(game, content, first, first.X > of.X, of.Y, least) ?? Large(game, content, second, second.X > of.X, of.Y, least);
                if ((s = Side(1.25f) ?? Side(1f) ?? Around(game, content, left, right, of.Y, 0.9f) ?? Side(0.8f)) != null) return s;
                // too much for one side (a guide and the cards it makes): over whatever is there, away from the finger
                return Large(game, content, new RectF(edge, edge, Canvas.Width - 2 * edge, Canvas.Height - 2 * edge), finger.x > Canvas.Width / 2f, of.Y, 1f);
            }
            var spot = Find(); if (spot == null) return new RectF(edge, edge, Canvas.Width - 2 * edge, Canvas.Height - 2 * edge);
            spotKey = key; spotHit = spot; return Paint(canvas, game, spot);
        }

        /// <summary>On a phone: the explanation of a card of the hand, in the part of the screen that is hers (<paramref name="area"/>), so the enemies stay in sight.</summary>
        public static RectF DrawIn(Canvas canvas, GameContext game, TooltipContent content, RectF area)
        {
            if (Hush) return area; Shown = content.Key();
            var spot = Large(game, content, area, true, area.Y, 1.1f) ?? Large(game, content, new RectF(area.X, area.Y, area.W, Canvas.Height - 6 - area.Y), true, area.Y, 1f)
                ?? Large(game, content, new RectF(6, 6, Canvas.Width - 12, Canvas.Height - 12), true, area.Y, 0.8f);
            return spot != null ? Paint(canvas, game, spot) : area;
        }

        /// <summary>draw_tooltip: near the cursor or beside <paramref name="beside"/>, kept on screen; returns its rect. <paramref name="floor"/>: on a phone, it stays over this line (the buttons of the screen). <paramref name="clear"/>:
        /// on a phone, the strip of the screen where it covers nothing that can be chosen.</summary>
        public static RectF Draw(Canvas canvas, GameContext game, TooltipContent content, (float x, float y) mouse, RectF? beside = null, int room = 0, float floor = Canvas.Height, RectF? clear = null)
        {
            if (Device.Touch) { if (Hush) return new RectF(mouse.x, mouse.y, 0, 0); Shown = content.Key(); return DrawForFinger(canvas, game, content, mouse, beside, floor, clear); }
            int sw = Canvas.Width, sh = Canvas.Height;
            var layout = Build(game, content, sh, room);
            int tx, ty;
            if (beside.HasValue)
            {
                var b = beside.Value;
                tx = b.Right + 8 + layout.W <= sw - 4 ? (int)b.Right + 8 : (int)b.X - layout.W - 8;
                ty = (int)Math.Min(b.Y, sh - 4 - layout.H);
                if (room > 0 && layout.Columns.Count == 2 && layout.Cards.Count == 0 && b.Right + 8 + layout.W > sw - 4 && b.Right + 8 + MainW <= sw - 4 && b.X - MainW - 8 >= 4)
                {   // there is no room for both on its right: one on each side (on the left they would cover her gold and her mana)
                    ty = Math.Max(4, ty); DrawLayout(canvas, game, layout, (int)b.Right + 8, ty, (int)b.X - MainW - 8); return new RectF(b.Right + 8, ty, MainW, layout.H);
                }
            }
            else
            {
                tx = (int)mouse.x + OffX; ty = (int)mouse.y + OffY;
                if (tx + layout.W > sw - 4) tx = (int)mouse.x - layout.W - OffX;
                if (ty + layout.H > sh - 4) ty = sh - 4 - layout.H;
            }
            tx = Math.Max(4, Math.Min(tx, sw - 4 - layout.W)); ty = Math.Max(4, ty);
            DrawLayout(canvas, game, layout, tx, ty);
            return new RectF(tx, ty, layout.W, layout.H);
        }

        /// <summary>The whole stack drawn with its top-left at (x, y) (inspect panel / log detail).</summary>
        public static (int w, int h) DrawAt(Canvas canvas, GameContext game, TooltipContent content, int x, int y, int screenH = 1 << 20)
        {
            var layout = Build(game, content, screenH);
            DrawLayout(canvas, game, layout, x, y);
            return (layout.W, layout.H);
        }
    }
}
