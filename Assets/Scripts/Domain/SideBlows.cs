using System.Collections.Generic;
using System.Linq;

namespace LastWish.Domain
{
    /// <summary>When something struck by itself: during a play, as the hero's turn ends or as it begins.</summary>
    public enum BlowPhase { Play, TurnEnd, TurnStart }

    /// <summary>A blow that is not the card's own: a Daga Oculta that comes out, the rain of a power, a relic that throws a knife. The screen shows
    /// each one with what threw it; the rules do not need them.</summary>
    public sealed class SideBlow
    {
        /// <summary>Id of the card or power, or tag of the relic, it comes from.</summary>
        public string Source; public string EnemyId; public Big Lost; /* damage its weak points added */ public Big Opened; public bool Killed; public BlowPhase Phase;
        /// <summary>Blows of one volley land together (a rain on everybody). Cast: which cast of a golden card it belongs to.</summary>
        public int Volley, Cast;
        /// <summary>How many struck in it: her Soldados are told as one blow for each enemy, however many they are.</summary>
        public Big Count = 1;
    }

    /// <summary>What a power did by itself as a turn began or ended, for the screen: what it gave the hero and the statuses it left.</summary>
    public sealed class PowerAct
    {
        public CardDefinition Power; public BlowPhase Phase; public Big Block, Strength, Mana, Healed, HpLost; public int Cards;
        /// <summary>Statuses each enemy gained: enemy id, status, how many.</summary>
        public List<(string enemyId, StatusKind kind, Big gain)> Statuses = new List<(string, StatusKind, Big)>();
        /// <summary>First volley and number of volleys it threw (<see cref="CombatState.SideBlows"/>).</summary>
        public int Volley, Volleys;
        /// <summary>Whether there is anything to show.</summary>
        public bool Any => Block > 0 || Strength > 0 || Mana > 0 || Healed > 0 || HpLost > 0 || Cards > 0 || Statuses.Count > 0 || Volleys > 0;
    }

    /// <summary>A card that something has just put into the hero's piles; <see cref="Actor"/>: index of the enemy that did it (-1: the hero).</summary>
    public readonly struct MadeCard
    {
        public readonly CardDefinition Card; public readonly string Pile; public readonly int Actor; public readonly BlowPhase Phase;
        public MadeCard(CardDefinition card, string pile, int actor, BlowPhase phase) { Card = card; Pile = pile; Actor = actor; Phase = phase; }
    }

    public sealed partial class CombatState
    {
        private List<MadeCard> madeCards = new List<MadeCard>(); private int maker = -1;
        /// <summary>The cards that came into her piles in the last play or turn change ("draw", "discard" or "hand"; only while <see cref="Filming"/>).</summary>
        public IReadOnlyList<MadeCard> MadeCards => madeCards;
        private CardDefinition Making(CardDefinition card, string pile) { if (Filming) madeCards.Add(new MadeCard(card, pile, maker, blowPhase)); return card; }

        private List<SideBlow> sideBlows = new List<SideBlow>(); private List<PowerAct> powerActs = new List<PowerAct>();
        private int volley, castNow; private BlowPhase blowPhase;
        /// <summary>The blows of the last play or turn that something threw by itself, in order (only while <see cref="Filming"/>).</summary>
        public IReadOnlyList<SideBlow> SideBlows => sideBlows;
        /// <summary>What the powers did by themselves in the last turn change, in order (only while <see cref="Filming"/>).</summary>
        public IReadOnlyList<PowerAct> PowerActs => powerActs;
        /// <summary>The blows of a new play or turn change start here.</summary>
        private void ClearBlows(BlowPhase phase) { sideBlows.Clear(); powerActs.Clear(); madeCards.Clear(); PaidLife = Mended = 0; blowPhase = phase; castNow = 0; }

        /// <summary>Life her own cards and powers took from her, and life she got back, in the last play or turn change.</summary>
        public Big PaidLife { get; private set; }
        public Big Mended { get; private set; }

        private string acting;   // the power that acts as the turn begins
        private string Thrower => acting ?? resolvingCard?.Id ?? "cut";

        /// <summary>A blow thrown by <paramref name="source"/>; null: the card's own, told with it.</summary>
        private Big Throw(EnemyState enemy, Big amount, string source, bool together = false)
        {
            // what is not the card's own does not carry her Multi, nor the floor of the Libro de Récords
            var others = source != null && (acting != null || resolvingCard == null || source != resolvingCard.Id); var strike = others ? SetForce(BreakerContent.One) : force; var least = enemy.AtLeast; if (others) enemy.AtLeast = 0;
            var opened = enemy.OpenedInAll; var lost = enemy.Damage(amount); if (others) { SetForce(strike); enemy.AtLeast = least; }
            if (!Filming || source == null) return lost;
            sideBlows.Add(new SideBlow { Source = source, EnemyId = enemy.Id, Lost = lost, Opened = enemy.OpenedInAll - opened, Killed = !enemy.Alive, Phase = blowPhase, Volley = together ? volley : ++volley, Cast = castNow });
            return lost;
        }

        /// <summary>Source of the blows of her Soldados and of her Capitanes.</summary>
        public const string SoldiersId = "soldiers", CaptainsId = "captains";
        /// <summary><paramref name="count"/> of her Soldados have gone for <paramref name="enemy"/>, that had <paramref name="hp"/>. It only takes note for the screen: the rules do not change.</summary>
        private void Went(ref List<SideBlow> ranks, EnemyState enemy, Big count, Big hp, Big opened)
        {
            if (!Filming || count <= 0) return;
            ranks = ranks ?? new List<SideBlow>(); var blow = ranks.Find(b => b.EnemyId == enemy.Id);
            if (blow == null) ranks.Add(blow = new SideBlow { Source = SoldiersId, EnemyId = enemy.Id, Phase = blowPhase, Cast = castNow, Count = 0 });
            blow.Count += count; blow.Lost += Big.Positive(hp - enemy.Hp); blow.Opened += enemy.OpenedInAll - opened; blow.Killed = !enemy.Alive;
        }
        /// <summary>The blows of one charge, that land together.</summary>
        private void TellRanks(List<SideBlow> ranks)
        {
            if (ranks == null) return; volley++;
            foreach (var blow in ranks) { blow.Volley = volley; sideBlows.Add(blow); }
        }

        private PowerAct BeginAct(CardDefinition power, out StatusSet[] before)
        {
            before = null; if (!Filming) return null;
            before = enemies.Select(e => CopyOf(e.Statuses)).ToArray();
            return new PowerAct { Power = power, Phase = blowPhase, Block = Block, Strength = Strength, Mana = Mana, Healed = Hp, Cards = drawnToHand, Volley = volley + 1 };
        }
        private void EndAct(PowerAct act, StatusSet[] before)
        {
            if (act == null) return;
            var hp = act.Healed; act.Healed = Big.Positive(Hp - hp); act.HpLost = Big.Positive(hp - Hp); act.Block = Big.Positive(Block - act.Block); act.Strength = Big.Positive(Strength - act.Strength);
            act.Mana = Big.Positive(Mana - act.Mana); act.Cards = drawnToHand - act.Cards; act.Volleys = volley + 1 - act.Volley;
            for (var i = 0; i < before.Length && i < enemies.Count; i++)
                foreach (var kind in enemies[i].Statuses.Active)
                { var gain = enemies[i].Statuses[kind] - before[i][kind]; if (gain > 0 && enemies[i].Alive) act.Statuses.Add((enemies[i].Id, kind, gain)); }
            if (act.Any) powerActs.Add(act);
        }
    }
}
