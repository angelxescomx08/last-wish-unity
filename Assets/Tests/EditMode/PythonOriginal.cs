using LastWish.Domain;

namespace LastWish.Tests
{
    /// <summary>
    /// What the balance changed after the port, as the Python game has it, so the parity fixtures keep checking every other
    /// rule: the heroes' mana (2, 4 and 3 there; 3 for everybody here since 2026-12-23) and Sed de Batalla, which healed all
    /// the damage it did (half of it here).
    /// </summary>
    internal static class PythonOriginal
    {
        public static HeroDefinition Hero(HeroKind kind) =>
            HeroDefinition.OriginalFor(kind).WithBonuses(0, kind == HeroKind.Warrior ? -1 : kind == HeroKind.Mage ? 1 : 0, 0);

        public static CardDefinition Card(CardDefinition card) => card.Id != "wr_sed_batalla" ? card
            : new CardDefinition(card.Id, card.Name, card.Cost, 10, 0, 0, 0, false, card.Rarity, card.ClassId, card.Theme,
                effects: new[] { new EffectLayer(EffectCondition.Always, 10, commands: new[] { new CardCommand(CommandKind.Lifesteal, 1) }) }, kind: card.Kind);
    }
}
