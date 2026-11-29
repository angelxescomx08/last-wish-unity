using System;
using System.Collections.Generic;
using System.Numerics;
using LastWish.Domain;

namespace LastWish.Presentation
{
    /// <summary>card_upgrade.describe_upgrade for the port's upgrade rule (base layer +3 or +1/3, else −1 cost, else +1 draw).</summary>
    public static class Upgrades
    {
        /// <summary>What the card always does (every unconditional layer, the turn part of a fused power included). A fused
        /// card keeps each part's base layer, so its damage and block may sit in different layers: all of them count.</summary>
        private static (BigInteger d, long b, long draw, long mana) Base(CardDefinition c)
        {
            BigInteger d = 0; long b = 0, r = 0, m = 0;
            void Add(CardDefinition card)
            {
                foreach (var l in CardFusion.LayersOf(card))
                    if (l.Condition == EffectCondition.Always) { d += l.Damage; b += l.Block; r += l.Draw; m += l.Mana; }
            }
            Add(c);
            if (c.TurnPart != null) Add(c.TurnPart);
            return (d, b, r, m);
        }
        public static string Describe(CardDefinition card)
        {
            var up = card.Upgrade();
            var (d0, b0, r0, m0) = Base(card); var (d1, b1, r1, m1) = Base(up);
            var parts = new List<string>();
            var dc = up.Cost - card.Cost;
            if (dc != 0) parts.Add(card.Cost + dc >= 0 ? (dc > 0 ? "+" : "") + dc + " de maná" : "coste 0");
            if (d1 != d0) parts.Add("+" + (d1 - d0) + " de daño");
            if (b1 != b0) parts.Add("+" + (b1 - b0) + " de escudo");
            if (r1 != r0) parts.Add("roba " + (r1 - r0) + " más");
            if (m1 != m0) parts.Add("+" + (m1 - m0) + " de maná al jugarla");
            return parts.Count > 0 ? string.Join(", ", parts) : "mejora especial";
        }

        private static readonly Rgba ManaInk = new Rgba(110, 190, 255), DamageInk = new Rgba(255, 120, 90), BlockInk = new Rgba(100, 175, 255),
            DrawInk = new Rgba(140, 230, 120), SpecialInk = new Rgba(190, 140, 255);

        /// <summary>What an upgrade changes, one chip each (icon, Spanish text, colour): El Brujo's confirmation panel.</summary>
        public static List<(string icon, string text, Rgba color)> Changes(CardDefinition card)
        {
            var up = card.Upgrade();
            var (d0, b0, r0, m0) = Base(card); var (d1, b1, r1, m1) = Base(up);
            var list = new List<(string, string, Rgba)>();
            var dc = up.Cost - card.Cost;
            if (dc != 0) list.Add(("mana", card.Cost + dc <= 0 ? "Coste 0" : (dc > 0 ? "+" : "−") + Math.Abs(dc) + " de maná", ManaInk));
            if (d1 != d0) list.Add(("damage", "+" + (d1 - d0) + " de daño", DamageInk));
            if (b1 != b0) list.Add(("block", "+" + (b1 - b0) + " de escudo", BlockInk));
            if (r1 != r0) list.Add(("draw", "Roba " + (r1 - r0) + " más", DrawInk));
            if (m1 != m0) list.Add(("mana", "+" + (m1 - m0) + " de maná al jugarla", ManaInk));
            if (list.Count == 0) list.Add(("buff", "Mejora especial", SpecialInk));
            return list;
        }
    }
}
