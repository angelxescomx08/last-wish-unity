using System;
using System.Collections.Generic;
using System.Linq;

namespace LastWish.Domain
{
    /// <summary>
    /// The relics that only an event gives (user, 2026-12-28: «reliquias especiales como en Slay the Spire, que hay reliquias que solo se pueden conseguir en eventos»): no chest, boss, machine or shop
    /// ever offers one. Each belongs to one story of docs/events-catalog.json and is worth what it asks for. They speak the language of <see cref="LegendRule"/>.
    /// </summary>
    public static class EventContent
    {
        private const string N = "neutral";
        private static readonly Dictionary<string, LegendRule[]> rules = new Dictionary<string, LegendRule[]>();
        private static RelicDefinition Relic(string tag, string name, int rarity, string description, string classId, params LegendRule[] of) { rules[tag] = of; return new RelicDefinition("r_" + tag, name, description, rarity, tag, classId); }
        private static LegendRule On(When when, Deed deed, int amount = 1, Per per = Per.One, int step = 1, int every = 1, int most = 0, int fight = 0, If only = If.Always, int value = 0) => new LegendRule(when, deed, amount, per, step, every, most, fight, only, value);

        public static readonly IReadOnlyList<RelicDefinition> Relics = Array.AsReadOnly(new[] {
            // the first floors
            Relic("rat_ladle", "Cucharón de la Rata", 2, "Al empezar cada combate te curas 3 y ganas 1 de Destreza.", N, On(When.FightStart, Deed.Heal, 3), On(When.FightStart, Deed.Dexterity, 1)),
            Relic("wooden_medal", "Medalla de Madera", 3, "Cada 4 Ataques que juegas en un combate, ganas 1 de Fuerza.", N, On(When.Attack, Deed.Strength, 1, every: 4)),
            Relic("snail_stamp", "Sello del Caracol", 2, "Desde tu tercer turno de cada combate, empiezas cada turno con 8 de escudo.", N, On(When.TurnStart, Deed.Block, 8, only: If.FromTurn, value: 3)),
            Relic("mushroom_robe", "Toga del Champiñón", 3, "Cada enemigo que muere deja 5 de Veneno a todos los demás.", N, On(When.Kill, Deed.PoisonAll, 5)),
            Relic("salt_tear", "Lágrima de Sal", 2, "Cada vez que un golpe te quita vida, ganas 5 de escudo.", N, On(When.Hurt, Deed.Block, 5)),
            Relic("mute_score", "Partitura Muda", 3, "Si terminas un turno sin haber jugado Ataques, empiezas el siguiente con +3 Multi.", N, On(When.TurnEnd, Deed.NextMulti, 3, only: If.NoAttack)),
            Relic("bridal_veil", "Velo de la Difunta", 4, "Cada enemigo que matas te cura 3 y te da 2 de Fuerza hasta que acabe el combate.", N, On(When.Kill, Deed.Heal, 3), On(When.Kill, Deed.Strength, 2)),
            Relic("audit_stamp", "Sello del Auditor", 4, "Cada 5 cartas que juegas en un turno, los enemigos quedan con 2 de Vulnerable.", N, On(When.Card, Deed.Vulnerable, 2, every: 5)),
            Relic("borrowed_minute", "Minuto Repetido", 4, "La primera carta que juegas en cada combate hace que la siguiente se lance 2 veces más.", N, On(When.Card, Deed.Encore, 2, fight: 1)),
            Relic("frozen_applause", "Aplauso Congelado", 4, "Cada 3 cartas de coste 2 o más que juegas en un combate, tu Multi se duplica.", N, On(When.Dear, Deed.MultiTimes, 200, every: 3)),
            Relic("dragon_tear", "Corazón de la Dragona", 5, "Al empezar cada turno, 3 de Fuego y 3 de Agua a todos los enemigos.", N, On(When.TurnStart, Deed.Fire, 3), On(When.TurnStart, Deed.Water, 3)),
            Relic("patched_umbrella", "Paraguas Remendado", 2, "El primer golpe que te quita vida en cada combate te da 12 de escudo.", N, On(When.Hurt, Deed.Block, 12, fight: 1)),
            Relic("honey_jar", "Tarro de Miel Negra", 2, "Al empezar cada combate, todos los enemigos reciben 2 de Débil.", N, On(When.FightStart, Deed.Weak, 2)),
            Relic("chess_pawn", "Peón Ascendido", 3, "Cada 3 Habilidades que juegas en un combate, ganas 1 de Destreza.", N, On(When.Skill, Deed.Dexterity, 1, every: 3)),
            Relic("tin_dog", "Perro de Hojalata", 3, "Al terminar tu turno, muerde a un enemigo al azar: 3 de daño por cada carta que hayas jugado ese turno.", N, On(When.TurnEnd, Deed.Hit, 3, Per.Played)),
            Relic("fair_ticket", "Boleto Capicúa", 3, "Cada 7 cartas que juegas en un combate, ganas 7 de oro.", N, On(When.Card, Deed.Gold, 7, every: 7)),
            Relic("saint_candle", "Vela de San Nadie", 3, "Cada enemigo que muere prende a los demás: 6 de Fuego a todos.", N, On(When.Kill, Deed.Fire, 6)),
            Relic("prompter_rope", "Cuerda del Apuntador", 4, "Si terminas tu turno sin cartas en la mano, empiezas el siguiente con +2 Multi.", N, On(When.TurnEnd, Deed.NextMulti, 2, only: If.EmptyHand)),
            Relic("smith_thumb", "Pulgar del Herrero", 4, "Cada carta de coste 2 o más que juegas te da +2 de Daño hasta que acabe el combate.", N, On(When.Dear, Deed.Power, 2)),
            // the stories that go on from floor to floor
            Relic("ferryman_oar", "Remo del Barquero", 3, "Cada vez que barajas tu descarte, 12 de daño a todos los enemigos y 12 de escudo para ti.", N, On(When.Shuffle, Deed.Area, 12), On(When.Shuffle, Deed.Block, 12)),
            Relic("last_sprout", "Último Brote", 4, "Cada enemigo que matas sube tu vida máxima 1 para siempre.", N, On(When.Kill, Deed.MaxHp, 1)),
            Relic("burnt_contract", "Contrato Quemado", 4, "Cada carta que se agota te da 1 de Fuerza y 3 de escudo.", N, On(When.Burn, Deed.Strength, 1), On(When.Burn, Deed.Block, 3)),
            Relic("faceless_mask", "Máscara sin Rostro", 5, "Al empezar cada turno, una copia falsa de la primera carta de tu mano entra en ella y cuesta 0.", N, On(When.Hand, Deed.CopyLeft, 1)),
            Relic("tower_window", "Ventana de la Torre", 3, "En los turnos impares empiezas con +2 Multi.", N, On(When.TurnStart, Deed.Multi, 2, only: If.OddTurn)),
            Relic("heart_key", "Llave del Corazón", 5, "Si empiezas tu turno con la mitad de la vida o menos, tu Multi se duplica y ganas 10 de escudo.", N, On(When.TurnStart, Deed.MultiTimes, 200, only: If.LowLife), On(When.TurnStart, Deed.Block, 10, only: If.LowLife)),
            Relic("brass_chick", "Polluelo de Latón", 3, "Al empezar cada turno picotea a un enemigo al azar: 9 de daño.", N, On(When.TurnStart, Deed.Hit, 9)),
            Relic("mute_bell", "Campana sin Voz", 3, "La primera vez que matas en cada combate, los demás enemigos quedan con 4 de Débil y 4 de Vulnerable.", N, On(When.Kill, Deed.Weak, 4, fight: 1), On(When.Kill, Deed.Vulnerable, 4, fight: 1)),
            Relic("true_name", "Nombre Devuelto", 4, "Empiezas cada combate con 2 de Fuerza y 2 de Destreza.", N, On(When.FightStart, Deed.Strength, 2), On(When.FightStart, Deed.Dexterity, 2)),
            Relic("north_needle", "Aguja del Norte", 3, "La primera carta de cada turno que cuesta 2 o más te da 6 de escudo.", N, On(When.Dear, Deed.Block, 6, most: 1)),
            Relic("little_shadow", "Sombra Pequeña", 4, "Cada Ataque que juegas, tu sombra golpea también: 5 de daño a un enemigo al azar.", N, On(When.Attack, Deed.Hit, 5)),
            Relic("night_crown", "Corona de la Noche", 5, "Cada 4 Habilidades que juegas en un combate, todos tus Ataques de este turno se lanzan una vez más.", N, On(When.Skill, Deed.AttacksTwice, 1, every: 4)),
            // from the fourth floor on
            Relic("glass_eyelid", "Párpado de Cristal", 4, "Cada enemigo al que matas te da +2 Multi para el próximo turno.", N, On(When.Kill, Deed.NextMulti, 2)),
            Relic("bone_violin", "Violín de Hueso", 4, "Cada 4 Habilidades que juegas en un combate, tu siguiente carta se lanza una vez más.", N, On(When.Skill, Deed.Encore, 1, every: 4)),
            Relic("exile_suitcase", "Maleta del Exilio", 4, "Al empezar cada combate, 1 de escudo por cada carta de tu mazo.", N, On(When.FightStart, Deed.Block, 1, Per.Deck)),
            Relic("clock_heart", "Corazón de Reloj", 5, "Al empezar cada turno, +1 Multi por cada 2 turnos que lleve el combate.", N, On(When.TurnStart, Deed.Multi, 1, Per.Turn, 2)),
            Relic("mountain_tooth", "Diente de la Montaña", 5, "Al terminar tu turno, 1 de daño a todos los enemigos por cada 2 de escudo que tengas.", N, On(When.TurnEnd, Deed.Area, 1, Per.Block, 2)),
            Relic("star_marrow", "Médula de Estrella", 4, "Cada Poder que juegas te da 3 de Fuerza.", N, On(When.PowerCard, Deed.Strength, 3)),
            Relic("moon_gavel", "Mazo del Subastador", 5, "Empiezas cada combate con +1 de Daño por cada 60 de oro que tengas.", N, On(When.Purse, Deed.Power, 1, Per.Gold, 60)),
            Relic("wish_ember", "El Deseo que Quedaba", 5, "Al empezar cada combate, tu Fuerza sube 1 por cada reliquia que lleves.", N, On(When.FightStart, Deed.Strength, 1, Per.Relics)),
            // only on the endless floors
            Relic("spiral_shell", "Caracola Infinita", 4, "Cada 10 cartas que juegas en un combate, tu Multi se duplica.", N, On(When.Card, Deed.MultiTimes, 200, every: 10)),
            Relic("lift_button", "Botón del Ascensor", 4, "Al empezar cada combate, todos los enemigos reciben 4 de Vulnerable.", N, On(When.FightStart, Deed.Vulnerable, 4)),
            Relic("future_bone", "Hueso del Futuro", 4, "Cada vez que barajas tu descarte, ganas 4 de Fuerza.", N, On(When.Shuffle, Deed.Strength, 4)),
            Relic("aging_portrait", "Retrato que Envejece", 5, "Al empezar cada turno, ganas 1 de Fuerza por cada 2 turnos que lleve el combate.", N, On(When.TurnStart, Deed.Strength, 1, Per.Turn, 2)),
            Relic("zero_coin", "Moneda de Cero", 4, "Cada carta de coste 0 que juegas hace 8 de daño a todos los enemigos.", N, On(When.Free, Deed.Area, 8)),
            Relic("other_half", "Tu Otra Mitad", 5, "Cada Poder que juegas hace que tu siguiente carta se lance una vez más.", N, On(When.PowerCard, Deed.Encore, 1)),
            Relic("bottom_stone", "Piedra del Fondo", 5, "Al empezar cada turno, 1 de escudo por cada reliquia que lleves.", N, On(When.TurnStart, Deed.Block, 1, Per.Relics)),
            Relic("night_milk", "Leche de la Noche", 4, "Cada golpe que te quita vida te da 3 de Fuerza.", N, On(When.Hurt, Deed.Strength, 3)),
            Relic("step_pearl", "Perla de los Escalones", 4, "Cada enemigo que matas te da 6 de oro y te cura 4.", N, On(When.Kill, Deed.Gold, 6), On(When.Kill, Deed.Heal, 4)),
            Relic("empty_frame", "Marco Vacío", 5, "Desde tu cuarto turno de cada combate, todos tus Ataques se lanzan una vez más.", N, On(When.TurnStart, Deed.AttacksTwice, 1, only: If.FromTurn, value: 4)),
            Relic("upward_feather", "Pluma que Cae hacia Arriba", 4, "Cada 5 Habilidades que juegas en un combate, tu escudo se duplica.", N, On(When.Skill, Deed.BlockTimes, 200, every: 5)),
            Relic("unborn_star", "Estrella sin Nacer", 5, "Al empezar cada turno, 5 de daño a todos los enemigos por cada Poder que tengas en juego.", N, On(When.TurnStart, Deed.Area, 5, Per.Powers)),
        });
        /// <summary>Only an event gives it.</summary>
        public static bool IsRelic(string tag) => tag != null && rules.ContainsKey(tag);
        /// <summary>What they do, for <see cref="LegendContent.RelicRules"/>.</summary>
        internal static IReadOnlyDictionary<string, LegendRule[]> Rules => rules;
    }
}
