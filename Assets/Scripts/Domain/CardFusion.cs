using System;
using System.Collections.Generic;
using System.Linq;
using System.Numerics;

namespace LastWish.Domain
{
    /// <summary>
    /// Two cards of the deck made into one (La Alquimista's room, <see cref="RunState.FuseCards"/>). The fused card keeps the
    /// plain cards it was made of (<see cref="CardDefinition.Parts"/>, always a flat list: fusing a fusion again with the
    /// Uróboros adds its parts) and plays all their effect layers in order as one card:
    /// <list type="bullet">
    /// <item>cost: the highest of its parts; rarity: the highest; class: the first that is not neutral;</item>
    /// <item>type: Power if any part is a power, else Attack if any part is an attack, else Skill;</item>
    /// <item>a power fused with attacks or skills keeps those parts as its <see cref="CardDefinition.TurnPart"/>: they act on a
    /// random enemy when the card is played and again at the start of every turn, after the hand is drawn;</item>
    /// <item>chroma: the best of the two cards (kept on the fused card); innate if either was; upgraded when every part is
    /// (upgrading it upgrades every part that is not).</item>
    /// </list>
    /// The layers are merged once here, so playing a fused card costs no more than playing its parts.
    /// </summary>
    public static class CardFusion
    {
        public const string IdPrefix = "fusion:";

        /// <summary>Status cards and the tokens (Daga Oculta, learned moves) never sit in a deck, and a few cards change shape, grow or
        /// must happen only once (<see cref="UniqueContent.CanFuse"/>); everything else can be fused.</summary>
        public static bool Fusible(CardDefinition card) => card != null && !card.PlayOnDraw && card.Kind != CardKind.Status
            && !card.Id.StartsWith("status_", StringComparison.Ordinal) && card.Id != "t_daga_oculta"
            && UniqueContent.CanFuse(card.Id) && !card.Id.StartsWith(UniqueContent.LearnedPrefix, StringComparison.Ordinal);

        /// <summary>The plain cards of <paramref name="card"/> (itself when it is not a fusion).</summary>
        public static IReadOnlyList<CardDefinition> Leaves(CardDefinition card) => card.Parts ?? new[] { card };

        /// <summary>Fuse <paramref name="a"/> and <paramref name="b"/> (in that order).</summary>
        public static CardDefinition Fuse(CardDefinition a, CardDefinition b)
        {
            if (!Fusible(a) || !Fusible(b)) throw new ArgumentException("Card cannot be fused");
            var chroma = (ChromaKind)Math.Max((int)a.Chroma, (int)b.Chroma);
            return FromLeaves(Leaves(a).Concat(Leaves(b)), chroma, a.Innate || b.Innate);
        }

        /// <summary>The fused card made of <paramref name="leaves"/> (plain cards, at least two).</summary>
        public static CardDefinition FromLeaves(IEnumerable<CardDefinition> leaves, ChromaKind chroma, bool innate)
        {
            var list = leaves.ToArray();
            if (list.Length < 2 || list.Any(l => l == null || l.IsFusion || !Fusible(l))) throw new ArgumentException("A fusion needs two or more plain cards");
            var hasPower = list.Any(l => l.Kind == CardKind.Power);
            var played = hasPower ? list.Where(l => l.Kind == CardKind.Power).ToArray() : list;
            var turn = hasPower ? list.Where(l => l.Kind != CardKind.Power).ToArray() : Array.Empty<CardDefinition>();
            var kind = hasPower ? CardKind.Power : list.Any(l => l.Kind == CardKind.Attack) ? CardKind.Attack : CardKind.Skill;
            var id = IdOf(list); var name = NameOf(list);
            var card = Build(id, name, list.Max(l => l.Cost), played, list, kind, chroma, innate);
            CardDefinition turnPart = null;
            if (turn.Length > 0)
                turnPart = Build(id + ":turno", name, 0, turn, turn, turn.Any(l => l.Kind == CardKind.Attack) ? CardKind.Attack : CardKind.Skill, ChromaKind.None, false);
            card.AttachFusion(list, turnPart);
            return card;
        }

        private static CardDefinition Build(string id, string name, int cost, CardDefinition[] layered, CardDefinition[] all, CardKind kind, ChromaKind chroma, bool innate)
        {
            var layers = layered.SelectMany(LayersOf).ToArray();
            BigInteger damage = 0; long block = 0, draw = 0, mana = 0;
            foreach (var l in layers)
                if (l.Condition == EffectCondition.Always)
                { damage += l.Damage; block += l.Block; draw += l.Draw; mana += l.Mana; }
            var rarity = all.Max(l => l.Rarity);
            var classId = all.Select(l => l.ClassId).FirstOrDefault(c => c != "neutral") ?? "neutral";
            return new CardDefinition(id, name, cost, damage, (int)Math.Min(int.MaxValue, block), (int)Math.Min(100, draw), (int)Math.Min(100, mana),
                all.All(l => l.Upgraded), rarity, classId, all[0].Theme ?? "acero", effects: layers, kind: kind, chroma: chroma, innate: innate);
        }

        /// <summary>A card's effect layers; the starter cards that still use the plain fields get the equivalent layers.</summary>
        public static IReadOnlyList<EffectLayer> LayersOf(CardDefinition card)
        {
            if (card.Effects != null) return card.Effects;
            var layers = new List<EffectLayer>
            {
                new EffectLayer(EffectCondition.Always, card.Damage.Value, card.Block, card.Draw, card.ManaGain,
                    card.FireStacks > 0 ? ElementKind.Fire : (ElementKind?)null, card.FireStacks),
            };
            if (card.ComboBlock > 0) layers.Add(new EffectLayer(EffectCondition.Combo, 0, card.ComboBlock));
            if (card.EndureStrength > 0) layers.Add(new EffectLayer(EffectCondition.Endure, 0, commands: new[] { new CardCommand(CommandKind.Strength, card.EndureStrength) }));
            return layers;
        }

        /// <summary>The fused card with every part upgraded (its chroma and innate flag kept).</summary>
        internal static CardDefinition Upgrade(CardDefinition card) => FromLeaves(card.Parts.Select(p => p.Upgrade()), card.Chroma, card.Innate);

        /// <summary>"A / B" for two parts, "A y 3 más" for more (the full list is in the card's explanation).</summary>
        public static string NameOf(IReadOnlyList<CardDefinition> leaves) =>
            leaves.Count == 2 ? leaves[0].Name + " / " + leaves[1].Name : leaves[0].Name + " y " + (leaves.Count - 1) + " más";

        /// <summary>A fixed-length id from the parts in order (64-bit FNV-1a): ids do not grow with each fusion, and two fused
        /// cards made of the same cards share it (like a card and its upgrade).</summary>
        public static string IdOf(IReadOnlyList<CardDefinition> leaves)
        {
            unchecked
            {
                var h = 14695981039346656037UL;
                foreach (var leaf in leaves)
                {
                    foreach (var ch in leaf.Id) { h ^= ch; h *= 1099511628211UL; }
                    h ^= '+'; h *= 1099511628211UL;
                }
                return IdPrefix + h.ToString("x16");
            }
        }

        /// <summary>Exhausted when played (Agotar): any part that exhausts (Baño de Oro), unless the fusion is a power.</summary>
        public static bool Exhausts(CardDefinition card) => card.Kind != CardKind.Power && Leaves(card).Any(l => SynergyContent.Exhausts(l.Id) || UniqueContent.Exhausts(l.Id) || ComboContent.Exhausts(l.Id) || StrategyContent.Exhausts(l.Id));
    }
}
