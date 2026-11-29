using System;
using System.Collections.Generic;
using System.Linq;

namespace LastWish.Domain
{
    /// <summary>
    /// The two relics of La Alquimista's fusions (made for the Unity game). Without them a floor allows one card fusion and
    /// one relic fusion, and what is already fused cannot be fused again:
    /// <list type="bullet">
    /// <item>Piedra Filosofal: fuse as many times as you want (each fusion is paid).</item>
    /// <item>Uróboros: fused cards and relics can be fused again, without end.</item>
    /// </list>
    /// Like <see cref="SynergyContent"/>, only the menu run (<see cref="EnemyRoster.Expanded"/>) offers them; their faces
    /// live in Resources/Game/Data/synergy.json and their icons in the relic atlas (Tools/VfxLab/synergy_relic_icons.py).
    /// </summary>
    public static class FusionContent
    {
        public const string PhilosopherStone = "philosopher_stone", Ouroboros = "ouroboros";

        public static readonly IReadOnlyList<RelicDefinition> Relics = Array.AsReadOnly(new[] {
            new RelicDefinition("r_philosopher_stone", "Piedra Filosofal", "En la tienda de La Alquimista puedes fusionar todas las veces que quieras (cada fusión se paga).", 5, PhilosopherStone, "neutral", Array.Empty<string>()),
            new RelicDefinition("r_ouroboros", "Uróboros", "Puedes volver a fusionar cartas y reliquias que ya estén fusionadas, sin límite.", 5, Ouroboros, "neutral", Array.Empty<string>()),
        });

        private static readonly HashSet<string> RelicIds = new HashSet<string>(Relics.Select(r => r.Id));
        public static bool IsRelic(string id) => id != null && RelicIds.Contains(id);
    }
}
