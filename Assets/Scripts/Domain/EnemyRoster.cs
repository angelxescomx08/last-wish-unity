using System;
using System.Collections.Generic;

namespace LastWish.Domain
{
    /// <summary>
    /// Which content a run rolls. <see cref="Original"/> reproduces the Python game exactly (parity tests);
    /// <see cref="Expanded"/> adds the enemies, groups and bosses of floors 1-4 (the floors above alternate those of floors 3 and 4)
    /// and offers the Unity cards and relics of <see cref="SynergyContent"/> in rewards, packs, shops, treasures and the gachapón.
    /// </summary>
    public enum EnemyRoster { Original, Expanded }

    public enum EnemyTier { Normal, Minion, Elite, Boss }

    /// <summary>Inspect-panel data and rules of an expansion enemy (the original enemies have none).</summary>
    public sealed class EnemyProfile
    {
        public string Ai { get; internal set; }
        /// <summary>Identity name (empty for bosses, like the originals).</summary>
        public string Identity { get; internal set; } = "";
        public string Title { get; internal set; } = "";
        /// <summary>Spanish lines of the inspect panel.</summary>
        public IReadOnlyList<string> Mechanics { get; internal set; } = Array.Empty<string>();
        public EnemyTier Tier { get; internal set; }
        /// <summary>Can be rolled alone by the random encounter pool.</summary>
        public bool SoloPool { get; internal set; }
        public int MinFloor { get; internal set; } = 1;
        public int MaxFloor { get; internal set; } = 1;
        /// <summary>One transition the first time it plans at half HP or less.</summary>
        public bool HasPhase { get; internal set; }
        public IReadOnlyList<StatusAmount> StartStatuses { get; internal set; } = Array.Empty<StatusAmount>();
        /// <summary>Réplica damage per parried hit (unscaled).</summary>
        public int Riposte { get; internal set; }
        /// <summary>Small enemies it adds with summon intents.</summary>
        public IReadOnlyList<string> Summons { get; internal set; } = Array.Empty<string>();
        /// <summary>Most minions it can summon in one fight (0 = it does not summon); afterwards it uses its alternative.</summary>
        public int SummonBudget { get; internal set; }
        /// <summary>Other enemies its intents can bring (split fragments, a revived partner): preloaded with the fight.</summary>
        public IReadOnlyList<string> Spawns { get; internal set; } = Array.Empty<string>();
        /// <summary>Every intent id it can plan.</summary>
        public IReadOnlyList<string> Moves { get; internal set; } = Array.Empty<string>();
        /// <summary>A minion that vanishes when the enemy that summoned it dies (Ilusión).</summary>
        public bool BoundToSummoner { get; internal set; }
        /// <summary>Inmortal: it never drops below 1 HP while an enemy with this ai is alive (El Rey Liche and its Filacteria).</summary>
        public string UndyingWhile { get; internal set; }
    }

    /// <summary>A pair or trio of the expansion (no vengeance link).</summary>
    public sealed class EncounterGroup
    {
        public string Key { get; internal set; }
        public string Name { get; internal set; }
        public string Synergy { get; internal set; }
        public IReadOnlyList<string> Members { get; internal set; }
        public int MinFloor { get; internal set; } = 1;
        public int MaxFloor { get; internal set; } = 1;
        public double HpFactor { get; internal set; } = 0.8;
    }

    /// <summary>A boss fight: one boss, or two linked bosses.</summary>
    public sealed class BossEncounter
    {
        public string Key { get; internal set; }
        public string Name { get; internal set; }
        public string Synergy { get; internal set; } = "";
        public IReadOnlyList<string> Members { get; internal set; }
        public bool Linked { get; internal set; }
        public double HpFactor { get; internal set; } = 1.0;
    }

    public readonly struct SummonSpec
    {
        public string Ai { get; }
        public int Count { get; }
        public double HpFactor { get; }
        public bool PaysGold { get; }
        public SummonSpec(string ai, int count, double hpFactor, bool paysGold) { Ai = ai; Count = count; HpFactor = hpFactor; PaysGold = paysGold; }
    }

    /// <summary>Expansion effects of an intent; immutable after planning (shared with play previews).</summary>
    public sealed class IntentExtras
    {
        public static readonly IntentExtras None = new IntentExtras();
        public SummonSpec[] Summons { get; internal set; } = Array.Empty<SummonSpec>();
        /// <summary>Hero Strength it takes (<see cref="Big.Infinite"/> = all of it).</summary>
        public Big StealStrength { get; internal set; }
        /// <summary>Strength it gains when the hero had none to steal.</summary>
        public Big StrengthFallback { get; internal set; }
        /// <summary>Percent of the hero's block it takes before hitting.</summary>
        public int SiphonBlockPercent { get; internal set; }
        public bool Cleanse { get; internal set; }
        public Big CleanseBlockPerStack { get; internal set; }
        public Big CleanseBlockCap { get; internal set; }
        /// <summary>Cards it swallows from the discard pile.</summary>
        public int Swallow { get; internal set; }
        /// <summary>Own statuses set to an exact value.</summary>
        public StatusAmount[] SetSelf { get; internal set; } = Array.Empty<StatusAmount>();
        public Big HealSelf { get; internal set; }
        /// <summary>The prepared blow: losing all the Carga before it acts stuns the enemy.</summary>
        public bool ConsumesFocus { get; internal set; }
        public string SplitInto { get; internal set; }
        public int SplitCount { get; internal set; }
        public string ReviveAi { get; internal set; }
        /// <summary>The value is recalculated after every card (Manada, Embestida Acorazada).</summary>
        public bool Dynamic { get; internal set; }
        /// <summary>Ofrenda Oscura: it kills its strongest minion, takes its Strength (+ <see cref="DevourStrength"/>) and heals.</summary>
        public bool Devour { get; internal set; }
        public Big DevourHeal { get; internal set; }
        public Big DevourStrength { get; internal set; }
        /// <summary>Espejo Maldito: its Veneno, Débil and Vulnerable go to the hero (Marcado is just removed).</summary>
        public bool ReturnDebuffs { get; internal set; }
        /// <summary>Perforante: the hits of this attack ignore the hero's block.</summary>
        public bool Pierce { get; internal set; }
        /// <summary>Rebobinar: it heals all the HP it lost since the hero's turn began.</summary>
        public bool Rewind { get; internal set; }
        /// <summary>It strikes with the weapon it forged: with no Arma left it becomes Puños Desnudos.</summary>
        public bool NeedsWeapon { get; internal set; }
        /// <summary>Detonar: every hit adds the Ascuas the hero has left.</summary>
        public bool EmberBonus { get; internal set; }
        /// <summary>Festín de Fuego: HP it heals for each Ascua on the hero (besides <see cref="HealSelf"/>).</summary>
        public Big HealPerEmber { get; internal set; }
        /// <summary>Infierno: it doubles the hero's Ascuas.</summary>
        public bool DoubleEmbers { get; internal set; }
        /// <summary>La Mano Ladrona: gold each of its hits takes when it hurts, and leaving with all of it.</summary>
        public Big StealGold { get; internal set; }
        public bool Flee { get; internal set; }
        /// <summary>El Muñeco Vudú: life it loses with this blow (it never kills it).</summary>
        public Big SelfHarm { get; internal set; }
        /// <summary>La Bombarda: the blow is this percent of the life the hero has when it lands, and never less than the value it was planned with.</summary>
        public int LifePercent { get; internal set; }
        /// <summary>El Grimorio Prohibido: after acting it forbids the type of card the hero played most; each one of them gives it this much Strength.</summary>
        public Big Forbid { get; internal set; }
        /// <summary>The horde: what its blow looks at (<see cref="HordeAim"/>), how much each one counts, and the blow it was planned with.</summary>
        public HordeAim Aim { get; internal set; }
        public Big AimPer { get; internal set; }
        internal Big AimBase; internal int AimHits = 1;
        /// <summary>El Barquero: gold he takes to strike half as hard.</summary>
        public Big Toll { get; internal set; }
        /// <summary>El Genio: what he gives the hero.</summary>
        public Big GiveStrength { get; internal set; }
        public Big GiveGold { get; internal set; }
        public Big HealHero { get; internal set; }
        /// <summary>El Doctor de la Peste: he doubles the hero's Veneno, or heals this much for each one.</summary>
        public bool DoublePoison { get; internal set; }
        public Big HealPerPoison { get; internal set; }
        /// <summary>El Maniquí: it gains as much block as the hero has.</summary>
        public bool CopyBlock { get; internal set; }
        /// <summary>El Cubo: after the blow it spits out every card it held.</summary>
        public bool Spit { get; internal set; }
        public bool Any => this != None;
    }

    /// <summary>The on-screen cap: at most 3 enemies alive, and the mix must fit a formation.</summary>
    public static class EnemyField
    {
        public const int MaxAlive = 3;
        /// <summary>A large enemy (boss sheet) takes the room of two small ones.</summary>
        public static bool IsLarge(EnemyDefinition d) => d.Boss || d.Elite;
        /// <summary>Formations: 0 large + up to 3 small, 1 large + up to 2 small, 2 large alone.</summary>
        public static bool Fits(int large, int small) => small >= 0 && (large == 0 ? small <= 3 : large == 1 ? small <= 2 : large == 2 && small == 0);

        /// <summary>How many more enemies of that size fit, counting alive enemies and arrivals already queued this turn.</summary>
        public static int Free(IEnumerable<EnemyState> alive, IEnumerable<EnemyDefinition> queued, bool large)
        {
            int l = 0, s = 0;
            if (alive != null) foreach (var e in alive) if (e.Alive) { if (IsLarge(e.Definition)) l++; else s++; }
            if (queued != null) foreach (var d in queued) { if (IsLarge(d)) l++; else s++; }
            var n = 0;
            while (n < MaxAlive && (large ? Fits(l + n + 1, s) : Fits(l, s + n + 1))) n++;
            return n;
        }
    }

    /// <summary>What happened when an enemy died (returned swallowed cards, Carroña feeding).</summary>
    public sealed class EnemyDeathEvent
    {
        public string EnemyId { get; internal set; }
        /// <summary>Rencor: the damage it dealt to the hero when it died and the HP the hero lost (block absorbs it).</summary>
        public Big GrudgeDamage { get; internal set; }
        public Big GrudgeLost { get; internal set; }
        /// <summary>An Ilusión that vanished because its summoner died.</summary>
        public bool Dispelled { get; internal set; }
        /// <summary>Ascuas an Ascuilla left on the hero when it broke.</summary>
        public Big EmbersLeft { get; internal set; }
        /// <summary>Stolen gold that came back when the thief fell.</summary>
        public Big GoldReturned { get; internal set; }
        public List<string> ReturnedCards { get; } = new List<string>();
        /// <summary>Mártir: who fights harder for the one that fell.</summary>
        public List<(string id, Big strength)> Mourners { get; } = new List<(string, Big)>();
        public List<(string feederId, Big strength, Big healed)> Carrion { get; } = new List<(string, Big, Big)>();
    }
}
