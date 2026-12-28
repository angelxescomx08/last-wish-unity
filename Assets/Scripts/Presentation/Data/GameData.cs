using System;
using System.Collections.Generic;
using System.Linq;
using System.Text.RegularExpressions;
using LastWish.Domain;

namespace LastWish.Presentation
{
    /// <summary>Static face data of a card exported from the original (texts, type, keyword summaries, element chips).</summary>
    public sealed class CardInfo
    {
        public string Id, Name, Type, Class, Theme, Target;
        public int Rarity, Cost;
        public string[] Texts;
        public Dictionary<string, string> KeywordText = new Dictionary<string, string>();
        public string[] Badges;
        public (string element, Big stacks, bool all)[] Chips;
        public bool NeedsTarget, HitsAll, Unplayable, Exhaust, Ethereal, PlayOnDraw, PowerTurn;
        public string[] Keywords;
        /// <summary>A fused card: the names of its parts, and the texts of the attack or skill parts of a fused power (they act
        /// on a random enemy when it is played and at the start of each turn). Null for other cards.</summary>
        public string[] Parts, TurnTexts;
        /// <summary>The words on the face when the whole rule does not fit there (null: <see cref="Texts"/>); the explanation always has it all.</summary>
        public string[] Short;
        /// <summary>What an upgrade changes in the words of the card, when its numbers alone do not tell it (El Brujo's chip).</summary>
        public string Change;
        public string[] FaceTexts => Short ?? Texts;
        /// <summary>Details the face has no room for, shown in the explanation (<see cref="UniqueContent"/> cards).</summary>
        public string[] Notes = Array.Empty<string>();
        /// <summary>Aiming it shows how much HP it would take (Golpe Justo needs the exact number).</summary>
        public bool Preview;
        /// <summary>The face of its upgrade, when the number that grows is in the words (null: the same words).</summary>
        public CardInfo Plus;
        internal CardInfo WithTexts(string[] texts, string[] face) { var copy = (CardInfo)MemberwiseClone(); copy.Texts = texts; copy.Short = face; copy.Plus = null; return copy; }
        public bool IsStatus => Type == "STATUS";
        public bool HasKeyword(string k) => KeywordText.ContainsKey(k);
    }

    public sealed class RelicInfo
    {
        public string Tag, Id, Name, Description, Class, Sprite;
        public int Rarity;
    }

    /// <summary>glossary.Term</summary>
    public sealed class Term
    {
        public string Name, Rule, Icon;
        public Rgba Color;
        public Regex Pattern;
        public string[] Lines;
    }

    public sealed class EnemyInfo { public string Ai, Name, Identity, Title, Kind; }

    /// <summary>Everything exported from the Python game by Tools/ExportPresentationData.py.</summary>
    public sealed class GameData
    {
        public Dictionary<string, CardInfo> Cards { get; } = new Dictionary<string, CardInfo>();
        private readonly Dictionary<string, CardInfo> fusedCards = new Dictionary<string, CardInfo>();
        public Dictionary<string, RelicInfo> RelicsByTag { get; } = new Dictionary<string, RelicInfo>();
        public Dictionary<string, EnemyInfo> Enemies { get; } = new Dictionary<string, EnemyInfo>();
        public Dictionary<string, (string name, string synergy)> Pairs { get; } = new Dictionary<string, (string, string)>();
        public Glossary Glossary { get; private set; }

        public static Rgba Color(object o) { var a = Json.Ints(o); return new Rgba(a[0], a[1], a[2]); }

        public static Term ParseTerm(object o)
        {
            var d = Json.Obj(o);
            return new Term
            {
                Name = Json.Str(d.Get("name")), Rule = Json.Str(d.Get("rule")), Icon = Json.Str(d.Get("icon")), Color = Color(d.Get("color")),
                Pattern = new Regex(Json.Str(d.Get("pattern")), RegexOptions.CultureInvariant),
                Lines = Json.Arr(d.Get("lines")).Select(Json.Str).ToArray(),
            };
        }

        public GameData(IAssetSource source)
        {
            foreach (var pair in Json.Obj(Json.Parse(source.ReadText("Data/cards")))) Cards[pair.Key] = ParseCard(pair.Value);
            ApplyCardDesign();
            foreach (var pair in Json.Obj(Json.Parse(source.ReadText("Data/relics")))) RelicsByTag[pair.Key] = ParseRelic(pair.Key, pair.Value);
            // The Unity cards and relics (Domain SynergyContent): faces written by hand in the same format as the export.
            // unique.json: the ones with one-of-a-kind effects (Domain UniqueContent); combo.json: the wild combos (Domain ComboContent);
            // strategy.json: the ones that make whole strategies (Domain StrategyContent); breaker.json: the second lot made to break the game (Domain BreakerContent); legend.json: the third (Domain LegendContent).
            foreach (var file in new[] { "Data/synergy", "Data/unique", "Data/combo", "Data/strategy", "Data/breaker", "Data/legend" })
            {
                var added = Json.Obj(Json.Parse(source.ReadText(file)));
                foreach (var pair in Json.Obj(added.Get("cards"))) Cards[pair.Key] = ParseCard(pair.Value);
                foreach (var pair in Json.Obj(added.Get("relics"))) RelicsByTag[pair.Key] = ParseRelic(pair.Key, pair.Value);
            }
            // the ones that only an event gives and the ones each hero starts with are written once, in the domain
            foreach (var r in EventContent.Relics.Concat(LegendContent.Traits.Values)) RelicsByTag[r.Tag] = new RelicInfo { Tag = r.Tag, Id = r.Id, Name = r.Name, Description = r.Description, Rarity = r.Rarity, Class = r.ClassId, Sprite = r.Name };
            ApplyUpgrades(Json.Obj(Json.Parse(source.ReadText("Data/upgrades"))));
            var enemies = Json.Obj(Json.Parse(source.ReadText("Data/enemies")));
            foreach (var pair in Json.Obj(enemies.Get("enemies")))
            {
                var e = Json.Obj(pair.Value);
                Enemies[pair.Key] = new EnemyInfo { Ai = pair.Key, Name = Json.Str(e.Get("name")), Identity = Json.Str(e.Get("identity")), Title = Json.Str(e.Get("title")), Kind = Json.Str(e.Get("kind")) };
            }
            foreach (var pair in Json.Obj(enemies.Get("pairs")))
            { var p = Json.Obj(pair.Value); Pairs[pair.Key] = (Json.Str(p.Get("name")), Json.Str(p.Get("synergy"))); }
            Glossary = new Glossary(Json.Obj(Json.Parse(source.ReadText("Data/glossary"))));
        }

        private static CardInfo ParseCard(object value)
        {
            var c = Json.Obj(value);
            var info = new CardInfo
            {
                Id = Json.Str(c.Get("id")), Name = Json.Str(c.Get("name")), Type = Json.Str(c.Get("type")), Rarity = Json.Int(c.Get("rarity")),
                Cost = Json.Int(c.Get("cost")), Class = Json.Str(c.Get("class")), Theme = Json.Str(c.Get("theme")), Target = Json.Str(c.Get("target")),
                Texts = Json.Arr(c.Get("texts")).Select(Json.Str).ToArray(), Badges = Json.Arr(c.Get("badges")).Select(Json.Str).ToArray(),
                Chips = Json.Arr(c.Get("chips")).Select(x => { var a = Json.Arr(x); return (Json.Str(a[0]), (Big)Json.Int(a[1]), (bool)a[2]); }).ToArray(),
                NeedsTarget = (bool)c.Get("needs_target"), HitsAll = (bool)c.Get("hits_all"), Unplayable = (bool)c.Get("unplayable"),
                Exhaust = (bool)c.Get("exhaust"), Ethereal = (bool)c.Get("ethereal"), PlayOnDraw = (bool)c.Get("play_on_draw"), PowerTurn = (bool)c.Get("power_turn"),
                Keywords = Json.Arr(c.Get("keywords")).Select(Json.Str).ToArray(),
            };
            foreach (var k in new[] { "combo", "singular", "void", "spoil", "reaction", "fury", "endure" })
                if (c.Get(k) is string text) info.KeywordText[k] = text;
            if (c.Get("notes") != null) info.Notes = Json.Arr(c.Get("notes")).Select(Json.Str).ToArray();
            info.Preview = c.Get("preview") is bool preview && preview;
            string[] Strings(string k) => c.Get(k) == null ? null : Json.Arr(c.Get(k)).Select(Json.Str).ToArray();
            info.Short = Strings("short");
            if (c.Get("upgraded_texts") != null) info.Plus = info.WithTexts(Strings("upgraded_texts"), Strings("upgraded_short"));
            if (c.Get("upgraded_combo") is string better && info.Plus != null) info.Plus.KeywordText = new Dictionary<string, string>(info.KeywordText) { ["combo"] = better };
            return info;
        }

        private static RelicInfo ParseRelic(string tag, object value)
        {
            var r = Json.Obj(value);
            return new RelicInfo { Tag = tag, Id = Json.Str(r.Get("id")), Name = Json.Str(r.Get("name")), Description = Json.Str(r.Get("description")),
                Rarity = Json.Int(r.Get("rarity")), Class = Json.Str(r.Get("class")), Sprite = Json.Str(r.Get("sprite")) };
        }

        /// <summary>What the cards say once upgraded when the numbers inside them go up (Domain <see cref="CardUpgrades"/>): their words, those of their condition and the element they apply.</summary>
        private void ApplyUpgrades(Dictionary<string, object> words)
        {
            foreach (var info in Cards.Values)
            {
                var said = Json.Obj(words.Get(info.Id)); if (said == null && info.Chips.Length == 0) continue;
                string[] Strings(string k) => said?.Get(k) == null ? null : Json.Arr(said.Get(k)).Select(Json.Str).ToArray();
                var plus = info.Plus ?? info.WithTexts(info.Texts, info.Short); if (Strings("texts") is string[] texts) { plus.Texts = texts; plus.Short = Strings("short"); } if (Strings("notes") is string[] notes) plus.Notes = notes; plus.Change = said == null ? null : Json.Str(said.Get("change"));
                plus.KeywordText = new Dictionary<string, string>(plus.KeywordText); if (said != null) foreach (var k in info.KeywordText.Keys) if (said.Get(k) is string text) plus.KeywordText[k] = text;
                plus.Chips = info.Chips.Select(c => (c.element, CardUpgrades.Element(c.stacks), c.all)).ToArray(); info.Plus = plus;
            }
        }

        /// <summary>The Unity design changes (<see cref="CardDesign"/>) on the exported faces: new types and texts.</summary>
        private void ApplyCardDesign()
        {
            foreach (var pair in CardDesign.KindChanges)
                if (Cards.TryGetValue(pair.Key, out var info)) { info.Type = CardDesign.TypeName(pair.Value); if (pair.Value != CardKind.Power) info.PowerTurn = false; }
            foreach (var pair in CardDesign.TextChanges)
                if (Cards.TryGetValue(pair.Key, out var info)) info.Texts = new[] { pair.Value };
        }

        /// <summary>Face data of a deck card (status cards and starter cards included).</summary>
        public CardInfo Card(CardDefinition card)
        {
            if (card != null && card.IsFusion)
            {
                // made once per fused card (the hand, chips and targeting ask every frame)
                // (a part whose upgrade changes its words makes another face)
                var key = card.NumberScale == 100 ? card.Id : card.Id + "*" + card.NumberScale;
                foreach (var part in card.Parts) if (part.Upgraded && Cards.TryGetValue(part.Id, out var known) && known.Plus != null) key += "+" + part.Id;
                if (!fusedCards.TryGetValue(key, out var fused)) fusedCards[key] = fused = FusionFaces.Build(this, card);
                return fused;
            }
            if (card != null && Cards.TryGetValue(card.Id, out var info))
            {
                info = card.Upgraded && info.Plus != null ? info.Plus : info;
                var variant = VariantOf(card);
                if (variant.Length == 0) return info;
                var key = card.Id + (card.Upgraded ? "+" : "") + "|" + variant;
                return variants.TryGetValue(key, out var own) ? own : variants[key] = card.Id == BreakerContent.Chimera ? BreakerFaces.Chimera(this, card, info) : card.Id == BreakerContent.Doll && card.Growth > 0 ? BreakerFaces.Doll(card, info) : StrategyFaces.Variant(card, info);
            }
            if (card != null && card.Id == BreakerContent.GoldOption) return variants.TryGetValue(card.Name, out var sum) ? sum : variants[card.Name] = BreakerFaces.Gold(card);
            if (card != null && card.Id.StartsWith(UniqueContent.LearnedPrefix, StringComparison.Ordinal)) return Learned(card);
            return new CardInfo { Id = card?.Id ?? "?", Name = card?.Name ?? "?", Type = card != null && card.IsAttack ? "ATTACK" : "SKILL", Rarity = card?.Rarity ?? 1,
                Texts = Array.Empty<string>(), Badges = Array.Empty<string>(), Chips = Array.Empty<(string, Big, bool)>(), Keywords = Array.Empty<string>(), Target = "SELF" };
        }
        /// <summary>What makes this copy of a card say something else than the others: the lines of a Página, what a Hechizo Roto is now,
        /// the numbers that Números Locos or the Espejo de Feria changed ("": nothing).</summary>
        public static string VariantOf(CardDefinition card) =>
            card == null || card.IsFusion ? "" : card.Id == BreakerContent.Doll && card.Growth > 0 || card.Id == BreakerContent.Chimera && card.Growth > 0 ? BreakerFaces.VariantOf(card) : card.Id == StrategyContent.Page && card.Growth > 0 ? "p" + card.Growth + "n" + card.NumberScale
            : card.Id == StrategyContent.BrokenSpell && StrategyFaces.Rewritten(card) ? "h" + card.Effects[0].Text + (card.IsAttack ? "a" : "") + card.Block + "/" + card.Draw
            : card.NumberScale != 100 ? "n" + card.NumberScale : "";
        private readonly Dictionary<string, CardInfo> variants = new Dictionary<string, CardInfo>();
        private readonly Dictionary<string, CardInfo> learnedCards = new Dictionary<string, CardInfo>();
        /// <summary>The face of a move learned with the Libro de Monstruos: the card itself carries its words.</summary>
        private CardInfo Learned(CardDefinition card)
        {
            var text = card.Effects != null && card.Effects.Count > 0 ? card.Effects[0].Text : "";
            var key = card.Id + "|" + text;
            if (learnedCards.TryGetValue(key, out var info)) return info;
            var aims = card.IsAttack || text.Contains("aplica ");
            return learnedCards[key] = new CardInfo { Id = card.Id, Name = card.Name, Type = card.IsAttack ? "ATTACK" : "SKILL", Rarity = card.Rarity, Cost = card.Cost, Class = card.ClassId, Theme = card.Theme,
                Texts = string.IsNullOrEmpty(text) ? Array.Empty<string>() : new[] { text }, Badges = Array.Empty<string>(), Chips = Array.Empty<(string, Big, bool)>(), Keywords = Array.Empty<string>(),
                NeedsTarget = aims, Target = aims ? "ENEMY" : "SELF", Notes = new[] { "Aprendida con el Libro de Monstruos: solo dura este combate." } };
        }
        public RelicInfo Relic(string tag) => tag != null && RelicsByTag.TryGetValue(tag, out var r) ? r : null;
    }

    /// <summary>ui/glossary.py data + rich_text rules.</summary>
    public sealed class Glossary
    {
        public Rgba Keyword, Damage, Block, PoisonInk, Mana, BuffTitle, DebuffTitle, FireInk, WaterInk, EarthInk, AirInk, IceInk, ReactionInk, Dim, Body;
        public List<Term> AllTerms { get; } = new List<Term>();
        public Term Shield, ElementsRule, Exhaust, Ethereal, Unplayable;
        public Dictionary<string, Term> StatusTerms { get; } = new Dictionary<string, Term>();
        public Dictionary<string, Term> KeywordTerms { get; } = new Dictionary<string, Term>();
        public Dictionary<string, Term> ReactionTerms { get; } = new Dictionary<string, Term>();
        public Dictionary<string, bool> StatusIsBuff { get; } = new Dictionary<string, bool>();
        public Dictionary<string, string> StatusIcon { get; } = new Dictionary<string, string>();
        public Dictionary<string, string> StatusShort { get; } = new Dictionary<string, string>();
        public Dictionary<string, string> StatusText { get; } = new Dictionary<string, string>();
        public Dictionary<string, string> ReactionIcon { get; } = new Dictionary<string, string>();
        public Dictionary<string, Rgba> ReactionColor { get; } = new Dictionary<string, Rgba>();
        public Dictionary<string, string> ReactionName { get; } = new Dictionary<string, string>();
        public Dictionary<string, string> ReactionText { get; } = new Dictionary<string, string>();
        public string ReactionRule;
        public List<(string a, string b, string reaction)> Reactions { get; } = new List<(string, string, string)>();
        public Dictionary<string, Rgba> ElementColor { get; } = new Dictionary<string, Rgba>();
        public Dictionary<string, (string name, string rule)> KeywordDefs { get; } = new Dictionary<string, (string, string)>();
        public List<(Regex pattern, Rgba color)> RichRules { get; } = new List<(Regex, Rgba)>();
        /// <summary>Spanish status name per engine status (POISON → "Veneno").</summary>
        public Dictionary<StatusKind, string> StatusName { get; } = new Dictionary<StatusKind, string>();
        private List<(Regex pattern, Rgba color)> highlights;

        public Glossary(Dictionary<string, object> d)
        {
            var c = Json.Obj(d.Get("colors"));
            Keyword = GameData.Color(c.Get("KEYWORD")); Damage = GameData.Color(c.Get("DAMAGE")); Block = GameData.Color(c.Get("BLOCK"));
            PoisonInk = GameData.Color(c.Get("POISON_INK")); Mana = GameData.Color(c.Get("MANA")); BuffTitle = GameData.Color(c.Get("BUFF_TITLE"));
            DebuffTitle = GameData.Color(c.Get("DEBUFF_TITLE")); FireInk = GameData.Color(c.Get("FIRE_INK")); WaterInk = GameData.Color(c.Get("WATER_INK"));
            EarthInk = GameData.Color(c.Get("EARTH_INK")); AirInk = GameData.Color(c.Get("AIR_INK")); IceInk = GameData.Color(c.Get("ICE_INK"));
            ReactionInk = GameData.Color(c.Get("REACTION_INK")); Dim = GameData.Color(c.Get("DIM")); Body = GameData.Color(c.Get("BODY"));
            foreach (var t in Json.Arr(d.Get("all_terms"))) AllTerms.Add(GameData.ParseTerm(t));
            Shield = GameData.ParseTerm(d.Get("shield")); ElementsRule = GameData.ParseTerm(d.Get("elements_rule"));
            Exhaust = GameData.ParseTerm(d.Get("exhaust")); Ethereal = GameData.ParseTerm(d.Get("ethereal")); Unplayable = GameData.ParseTerm(d.Get("unplayable"));
            foreach (var p in Json.Obj(d.Get("status_terms"))) StatusTerms[p.Key] = GameData.ParseTerm(p.Value);
            foreach (var p in Json.Obj(d.Get("keyword_terms"))) KeywordTerms[p.Key] = GameData.ParseTerm(p.Value);
            foreach (var p in Json.Obj(d.Get("reaction_terms"))) ReactionTerms[p.Key] = GameData.ParseTerm(p.Value);
            foreach (var p in Json.Obj(d.Get("status_kind"))) StatusIsBuff[p.Key] = (bool)p.Value;
            foreach (var p in Json.Obj(d.Get("status_icon"))) StatusIcon[p.Key] = Json.Str(p.Value);
            foreach (var p in Json.Obj(d.Get("status_short"))) StatusShort[p.Key] = Json.Str(p.Value);
            foreach (var p in Json.Obj(d.Get("status_text"))) StatusText[p.Key] = Json.Str(p.Value);
            foreach (var p in Json.Obj(d.Get("reaction_icon"))) ReactionIcon[p.Key] = Json.Str(p.Value);
            foreach (var p in Json.Obj(d.Get("reaction_color"))) ReactionColor[p.Key] = GameData.Color(p.Value);
            foreach (var p in Json.Obj(d.Get("reaction_names"))) ReactionName[p.Key] = Json.Str(p.Value);
            foreach (var p in Json.Obj(d.Get("reaction_text"))) ReactionText[p.Key] = Json.Str(p.Value);
            ReactionRule = Json.Str(d.Get("reaction_rule"));
            foreach (var r in Json.Arr(d.Get("reactions"))) { var a = Json.Arr(r); Reactions.Add((Json.Str(a[0]), Json.Str(a[1]), Json.Str(a[2]))); }
            foreach (var p in Json.Obj(d.Get("element_color"))) ElementColor[p.Key] = GameData.Color(p.Value);
            foreach (var p in Json.Obj(d.Get("keyword_defs"))) { var k = Json.Obj(p.Value); KeywordDefs[p.Key] = (Json.Str(k.Get("name")), Json.Str(k.Get("rule"))); }
            foreach (var r in Json.Arr(d.Get("rich_rules"))) { var a = Json.Arr(r); RichRules.Add((new Regex(Json.Str(a[0]), RegexOptions.CultureInvariant), GameData.Color(a[1]))); }
            var names = Json.Obj(d.Get("status_names"));
            var map = new Dictionary<string, StatusKind> {
                { "POISON", StatusKind.Poison }, { "MARKED", StatusKind.Marked }, { "WEAK", StatusKind.Weak }, { "VULNERABLE", StatusKind.Vulnerable },
                { "FRAIL", StatusKind.Frail }, { "ENTANGLED", StatusKind.Entangled }, { "STRENGTH", StatusKind.Strength }, { "BLADES", StatusKind.Blades },
                { "FUSE", StatusKind.Fuse }, { "FIRE", StatusKind.Fire }, { "WATER", StatusKind.Water }, { "EARTH", StatusKind.Earth }, { "AIR", StatusKind.Air }, { "FROZEN", StatusKind.Frozen } };
            foreach (var p in names) StatusName[map[p.Key]] = Json.Str(p.Value);
            GlossaryExpansion.Apply(this);
            highlights = AllTerms.Select(t => (t.Pattern, t.Color)).ToList();
        }

        public List<(Regex pattern, Rgba color)> HighlightWords => highlights;

        public string StatusIconOf(string name, bool isBuff = false) => StatusIcon.TryGetValue(name, out var icon) ? icon : isBuff ? "status_buff" : "status_debuff";
        public bool IsBuffStatus(string name, bool fallback = false) => StatusIsBuff.TryGetValue(name, out var b) ? b : fallback;

        public Term StatusTerm(string name, bool? isBuff = null)
        {
            if (StatusTerms.TryGetValue(name, out var term)) return term;
            var buff = StatusIsBuff.TryGetValue(name, out var b) ? b : isBuff ?? false;
            return new Term { Name = name, Rule = buff ? "Mejora temporal." : "Perjuicio temporal.", Icon = StatusIconOf(name, buff), Color = Keyword,
                Pattern = new Regex(Regex.Escape(name)), Lines = Array.Empty<string>() };
        }

        /// <summary>glossary.terms_in: terms mentioned in the texts, first mention first.</summary>
        public List<Term> TermsIn(IEnumerable<string> texts, ICollection<string> exclude = null, bool includeShield = false)
        {
            var joined = string.Join("\n", texts);
            var found = new List<(int pos, int order, Term term)>();
            var order = 0;
            foreach (var term in includeShield ? AllTerms.Concat(new[] { Shield }) : AllTerms)
            {
                order++;
                if (exclude != null && exclude.Contains(term.Name)) continue;
                var m = term.Pattern.Match(joined);
                if (m.Success) found.Add((m.Index, order, term));
            }
            return found.OrderBy(f => f.pos).ThenBy(f => f.order).Select(f => f.term).ToList();
        }

        /// <summary>glossary.status_short</summary>
        public string StatusShortText(string name, Big stacks)
        {
            if (!StatusShort.TryGetValue(name, out var text))
            {
                var rule = StatusText.TryGetValue(name, out var r) ? r : "";
                text = rule.Length > 0 ? rule.Split(new[] { ". " }, StringSplitOptions.None)[0].TrimEnd('.') : (IsBuffStatus(name) ? "mejora" : "perjuicio");
                if (text.Length > 0) text = char.ToLowerInvariant(text[0]) + text.Substring(1);
            }
            return name + " " + stacks + ": " + text.Replace("{n}", stacks.ToString());
        }
    }
}
