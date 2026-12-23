using System;
using System.Collections.Generic;
using System.Linq;

namespace LastWish.Domain
{
    /// <summary>
    /// Cards and relics made for the Unity game (not in the Python original). Each piece is worth taking on its own; put
    /// together with other cards and relics they open infinite or exponential combos:
    /// <list type="bullet">
    /// <item>Sangría infinita: Herida que no Cierra + Sanguijuela + Voluntad de Hierro (Guantelete de Púas, Berserker…).</item>
    /// <item>Desbordamiento: Fuente de Hierro + Corazón de Titán (Cáliz Carmesí, Doblar Escudo, Rodela Gastada).</item>
    /// <item>Eco elemental: Piedra de Eco + Vaivén (Ojo del Huracán, Orbe de Tormenta, Archimago).</item>
    /// <item>Plaga: Toxina Madura + Contagio (Veneno de Escorpión, Colmillo de Víbora, Corona del Rey Ladrón).</item>
    /// <item>Tormenta de dagas: Funda de Malabarista + Desenvainar (Maestra de Dagas, Ráfaga de Cortes, Cadena Perfecta).</item>
    /// <item>El Usurero: Soborno + Monedero de Cuero (Interés Compuesto).</item>
    /// <item>Toque de Midas: Baño de Oro + Crisol (Cartas de Diamante, Prisma).</item>
    /// <item>El Solitario: Corona del Solitario and a deck of 8 cards or fewer.</item>
    /// </list>
    /// Only the menu run (<see cref="EnemyRoster.Expanded"/>) offers them; the original roster keeps the Python pools, so its
    /// parity tests see the same rolls. Their faces live in Resources/Game/Data/synergy.json.
    /// </summary>
    public static class SynergyContent
    {
        public static readonly IReadOnlyList<CardDefinition> Cards = Array.AsReadOnly(new[] {
            new CardDefinition("wr_herida_que_no_cierra", "Herida que no Cierra", 0, 0, 0, 1, 0, false, 3, "warrior", "magia", effects: new[] {
                new EffectLayer(EffectCondition.Always, 0, 0, 1, 0, commands: new[] { new CardCommand(CommandKind.LoseHp, 2) }, text: "pierdes 2 de vida"),
                new EffectLayer(EffectCondition.Fury, 0, commands: new[] { new CardCommand(CommandKind.ReturnToHand) }, text: "vuelve a tu mano") }, kind: CardKind.Skill),
            new CardDefinition("mg_vaiven", "Vaivén", 0, 3, 0, 0, 0, false, 2, "mage", "acero", effects: new[] {
                new EffectLayer(EffectCondition.Always, 3, commands: new[] { new CardCommand(CommandKind.ElementSwing, 1) }, text: "aplica 1 del elemento que reacciona con el suyo (o Fuego)"),
                new EffectLayer(EffectCondition.Reaction, 0, 0, 1) }, kind: CardKind.Attack),
            new CardDefinition("r_toxina_madura", "Toxina Madura", 1, 0, 0, 0, 0, false, 3, "rogue", "magia", effects: new[] {
                new EffectLayer(EffectCondition.Always, 0, commands: new[] { new CardCommand(CommandKind.PoisonDouble) }, text: "aplica tanto Veneno como ya tenga el objetivo") }, kind: CardKind.Skill),
            new CardDefinition("r_contagio", "Contagio", 1, 0, 0, 0, 0, false, 3, "rogue", "magia", effects: new[] {
                new EffectLayer(EffectCondition.Always, 0, commands: new[] { new CardCommand(CommandKind.Poison, 3), new CardCommand(CommandKind.Contagion) }, text: "aplica 3 de Veneno; luego copia su Veneno a otro enemigo al azar") }, kind: CardKind.Skill),
            new CardDefinition("r_desenvainar", "Desenvainar", 1, 0, 0, 0, 0, false, 3, "rogue", "magia", effects: new[] {
                new EffectLayer(EffectCondition.Always, 0, commands: new[] { new CardCommand(CommandKind.DrawBlades, 2) }, text: "roba 2; por cada Daga Oculta que robes así, roba 1 más (máx. 10)") }, kind: CardKind.Skill),
            new CardDefinition("a_soborno", "Soborno", 1, 3, 0, 0, 0, false, 3, "neutral", "acero", effects: new[] {
                new EffectLayer(EffectCondition.Always, 3, commands: new[] { new CardCommand(CommandKind.Bribe, 2) }, text: "+1 de daño por cada 100 de oro que tengas; ganas 2 de oro") }, kind: CardKind.Attack),
            new CardDefinition("m_bano_de_oro", "Baño de Oro", 1, 0, 0, 0, 0, false, 4, "neutral", "magia", effects: new[] {
                new EffectLayer(EffectCondition.Always, 0, commands: new[] { new CardCommand(CommandKind.Gild) }, text: "la carta más cara de tu mano se vuelve dorada este combate") }, kind: CardKind.Skill),
        });

        public static readonly IReadOnlyList<RelicDefinition> Relics = Array.AsReadOnly(new[] {
            new RelicDefinition("r_leech", "Sanguijuela", "Cada vez que pierdes vida por tus cartas, te curas 1.", 4, "leech", "warrior", Array.Empty<string>()),
            new RelicDefinition("r_iron_fount", "Fuente de Hierro", "Al final de tu turno, te curas la mitad de tu escudo.", 4, "iron_fount", "warrior", Array.Empty<string>()),
            new RelicDefinition("r_echo_stone", "Piedra de Eco", "Cuando provocas una reacción, el enemigo se queda con 1 del elemento que la provocó.", 4, "echo_stone", "mage", Array.Empty<string>()),
            new RelicDefinition("r_juggler_sheath", "Funda de Malabarista", "Al empezar cada combate, mete 2 Dagas Ocultas en tu pila de robo. Tus Dagas Ocultas cuentan como carta jugada.", 4, "juggler_sheath", "rogue", Array.Empty<string>()),
            new RelicDefinition("r_leather_purse", "Monedero de Cuero", "Al final de cada turno de combate, ganas 3 de oro.", 2, "leather_purse", "neutral", Array.Empty<string>()),
            new RelicDefinition("r_crucible", "Crisol", "Tu primera carta robada en cada combate es dorada. Cuando juegas una carta dorada, la siguiente que robes también lo es.", 5, "crucible", "neutral", Array.Empty<string>()),
            new RelicDefinition("r_solitaire_crown", "Corona del Solitario", "Tu primera carta de cada turno se lanza una vez más. Si tu mazo tiene 8 cartas o menos, todas.", 5, "solitaire_crown", "neutral", Array.Empty<string>()),
        });

        /// <summary>Corona del Solitario casts every card again while the fight's deck has this many cards or fewer.</summary>
        public const int SolitaireDeck = 8;
        /// <summary>Soborno: +1 damage per this much gold.</summary>
        public const int BribeGoldPerDamage = 100;
        /// <summary>Desenvainar draws at most this many extra cards for the Dagas Ocultas it finds.</summary>
        public const int DrawBladesBonus = 10;

        private static readonly HashSet<string> CardIds = new HashSet<string>(Cards.Select(c => c.Id));
        private static readonly HashSet<string> RelicIds = new HashSet<string>(Relics.Select(r => r.Id));

        public static bool IsCard(string id) => id != null && CardIds.Contains(id);
        public static bool IsRelic(string id) => id != null && RelicIds.Contains(id);
        /// <summary>Agotar: the card leaves the fight when played (Baño de Oro).</summary>
        public static bool Exhausts(string cardId) => cardId == "m_bano_de_oro";
    }

    /// <summary>Where gold won during a fight goes at once (Soborno, Monedero de Cuero): the run's purse, so Interés Compuesto
    /// pays on every gain. <see cref="GainGold"/> returns the interest paid.</summary>
    public interface IGoldPurse
    {
        int Gold { get; }
        int GainGold(int amount);
        /// <summary>Pays <paramref name="amount"/> if there is enough (Balanza Rota).</summary>
        bool Spend(int amount);
    }
}
