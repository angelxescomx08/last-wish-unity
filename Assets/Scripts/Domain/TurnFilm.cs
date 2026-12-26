using System.Collections.Generic;
using System.Linq;

namespace LastWish.Domain
{
    /// <summary>A moment of the enemies' turn: before anybody acts, an enemy after its poison, one that loses its turn frozen, after
    /// each of its blows, when it has finished, once the Fuego it carries has burned it (its turn is over: a moment of its own, never mixed
    /// with its move) and after what it still does then, and when all of them have.</summary>
    public enum TurnMoment { Open, Suffered, Frozen, Blow, Acted, Burned, Settled, Close }

    /// <summary>What everybody had at one moment of the enemies' turn. The rules resolve the turn at once; the screen plays it back one
    /// enemy after another, so it needs to know what each one changed.</summary>
    public sealed class TurnFrame
    {
        public TurnMoment Moment;
        /// <summary>Index in <see cref="CombatState.Enemies"/> of the one that acts (-1: nobody) and which of its blows this is.</summary>
        public int Actor = -1, Blow = -1;
        public Big Hp, Block; public StatusSet Hero;
        public Big[] EnemyHp, EnemyBlock; public StatusSet[] EnemyStatuses;
    }

    public sealed partial class CombatState
    {
        /// <summary>Set by the screen: the enemies' turn leaves its <see cref="Film"/> and every reaction says what it took. Previews and
        /// simulated fights do without it.</summary>
        public bool Filming { get; set; }
        private List<TurnFrame> film = new List<TurnFrame>();
        public IReadOnlyList<TurnFrame> Film => film;

        private void Shoot(TurnMoment moment, EnemyState actor = null, int blow = -1)
        {
            if (!Filming) return;
            film.Add(new TurnFrame
            {
                Moment = moment, Actor = actor != null ? enemies.IndexOf(actor) : -1, Blow = blow, Hp = Hp, Block = Block, Hero = CopyOf(HeroStatuses),
                EnemyHp = enemies.Select(e => e.Hp).ToArray(), EnemyBlock = enemies.Select(e => e.Block).ToArray(), EnemyStatuses = enemies.Select(e => CopyOf(e.Statuses)).ToArray(),
            });
        }
    }
}
