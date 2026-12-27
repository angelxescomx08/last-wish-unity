using System.Collections.Generic;
using System.Linq;

namespace LastWish.Domain
{
    /// <summary>The cards a card or a relic brings into the fight (Dagas Ocultas, a Herida, the next one of a chain…): the tooltips show them, so that
    /// nobody has to guess what "mete una Daga Oculta" means.</summary>
    public static class CardMakes
    {
        /// <summary>A card that comes in, and how: "Mete 3 en tu pila de robo".</summary>
        public readonly struct Made
        {
            public readonly CardDefinition Card; public readonly string How;
            public Made(CardDefinition card, string how) { Card = card; How = how; }
        }

        private const string Draw = " en tu pila de robo", Discard = " en tu descarte";

        public static List<Made> Of(CardDefinition card)
        {
            var list = new List<Made>(); if (card == null) return list;
            foreach (var leaf in CardFusion.Leaves(card)) Add(list, leaf, 0);
            return list;
        }

        private static void Add(List<Made> list, CardDefinition card, int depth)
        {
            void Put(CardDefinition made, string how)
            {
                if (list.Any(m => m.Card.Id == made.Id)) return;
                list.Add(new Made(made, how));
                if (depth < 3) Add(list, made, depth + 1);   // a chain shows where it ends
            }
            if (card.Id == ComboContent.Egg) Put(ComboContent.Hatch(card), "Nace");
            if (card.Id == "mg_grimorio_viviente") Put(StrategyContent.Cards.First(c => c.Id == StrategyContent.Page).Copy(), "Te da");
            if (card.Effects == null) return;
            foreach (var layer in card.Effects)
                foreach (var command in layer.Commands.Concat(layer.TurnCommands))
                {
                    var n = command.Amount; var mete = layer.Condition == EffectCondition.Always ? "Mete " : "Con " + (layer.Condition == EffectCondition.Combo ? "Combo" : layer.Condition.ToString()) + ", mete ";
                    switch (command.Kind)
                    {
                        case CommandKind.HideDaggers: Put(CombatState.HiddenDagger(), mete + n + Draw); break;
                        case CommandKind.DrawBlades: Put(CombatState.HiddenDagger(), "Lanza " + n); break;
                        case CommandKind.KnifeDeck: Put(CombatState.HiddenDagger(), "Mete 1 por carta" + Draw); break;
                        case CommandKind.NextLink: Put(ComboContent.Link(n.Count(), card.Upgraded), depth == 0 ? "Mete" + Draw : "Que a su vez mete"); break;
                        case CommandKind.FiveSeals: Put(ComboContent.NewSeal(), "Mete " + ComboContent.Seals + Draw); break;
                        case CommandKind.Wound: Put(CombatState.StatusCard(StrategyContent.Wound), "Mete " + n + Discard); break;
                        case CommandKind.SwallowPain: Put(CombatState.StatusCard(StrategyContent.Wound), "Mete " + n + Draw); break;
                        case CommandKind.DominoCopy: Put(card.WithChroma(ChromaKind.None), "Mete otra" + Discard); break;
                        case CommandKind.Nest: if (card.Growth < BreakerContent.DollSteps - 1) Put(card.WithChroma(ChromaKind.None).Scaled(200).WithGrowth(card.Growth + 1), "Dentro hay otra"); break;
                        case CommandKind.CastSteel: Put(BreakerContent.Tokens[0].Copy(), "Forja"); break;
                        case CommandKind.MotherDagger: Put(CombatState.HiddenDagger(), "Cada 5 de estas"); Put(BreakerContent.Tokens[1].Copy(), "Sale una"); break;
                        case CommandKind.Hunt: if (card.Id == BreakerContent.Pup) Put(BreakerContent.Grown[0].Copy(), "Se convierte en"); else if (card.Id == BreakerContent.Wolf) Put(BreakerContent.Grown[1].Copy(), "Y después en"); break;
                        case CommandKind.Study: if (card.Id == BreakerContent.Spark) Put(BreakerContent.Grown[2].Copy(), "Se convierte en"); break;
                        case CommandKind.GoldenInk: Put(StrategyContent.Cards.First(c => c.Id == StrategyContent.Page).WithChroma(ChromaKind.Golden), "Vuelve dorada tu"); break;
                        case CommandKind.GoodNews: Put(CombatState.StatusCard(StrategyContent.Wound), "Mete 1" + Discard); break;
                        case CommandKind.Act:
                            var (deed, _, _, _, _) = LegendRule.Unfold(command.Times);
                            if (deed == Deed.Daggers) Put(CombatState.HiddenDagger(), mete + n + Draw); else if (deed == Deed.Wounds) Put(CombatState.StatusCard(StrategyContent.Wound), mete + n + Discard); break;
                        case CommandKind.CurseDeck: Put(CombatState.StatusCard(StrategyContent.Wound), "Mete 1 en tu mazo"); break;
                    }
                }
        }

        /// <summary>The cards a relic brings.</summary>
        public static List<Made> OfRelic(string tag)
        {
            var list = new List<Made>();
            switch (tag)
            {
                case "dagger_pouch": case "juggler_sheath": list.Add(new Made(CombatState.HiddenDagger(), "Mete 4" + Draw)); break;
                case "sharp_sheath": case "twin_daggers": case "fox_tail": case "pocket_sharpener": list.Add(new Made(CombatState.HiddenDagger(), "Mejora esta carta")); break;
                case "singular_locket": list.Add(new Made(CombatState.HiddenDagger(), "Te da 1 cada turno")); break;
                case "cursed_contract": list.Add(new Made(CombatState.StatusCard(StrategyContent.Wound), "Mete 1" + Draw)); break;
                case "obsidian_dagger": list.Add(new Made(CombatState.HiddenDagger(), "Mejora esta carta")); break;
                case "magic_pencil": list.Add(new Made(StrategyContent.Cards.First(c => c.Id == StrategyContent.Page).Copy(), "Mejora esta carta")); break;
                case "steel_rain": list.Add(new Made(CombatState.HiddenDagger(), "Mete 1" + Draw)); break;
                case "bookmark": list.Add(new Made(StrategyContent.Cards.First(c => c.Id == StrategyContent.Page).Copy(), "Te da")); break;
            }
            return list;
        }
    }
}
