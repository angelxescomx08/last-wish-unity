namespace LastWish.Domain
{
    /// <summary>
    /// The fire of each floor (user, 2026-12-28: «agregar un lugar que sea como una hoguera para descansar […] para recuperar vida, porque te van desgastando los enemigos»): she rests there once.
    /// If she leaves without resting it stays lit until the floor is over, so it is never wasted by looking.
    /// </summary>
    public sealed partial class RunState
    {
        /// <summary>How much of her life a rest gives back, in percent.</summary>
        public const int CampRest = 30;
        /// <summary>The floor whose fire she has been to and left for later.</summary>
        public int KeptCampFloor { get; private set; }
        /// <summary>What resting now would give back.</summary>
        public Big CampHeal => Num.Min(Big.Positive(MaxHp - Hp), Num.Max(1, MaxHp * CampRest / 100));

        /// <summary>She rests by the fire of the room she is in: it is spent. What she got back (0: there was nothing to heal and the fire is still there).</summary>
        public Big RestAtCamp()
        {
            if (IsDead || CurrentRoom?.Kind != RoomKind.Camp || !CurrentRoom.Visited || CampSpent) return 0;
            var before = Hp; Heal(CampHeal); if (Hp > before) spentCamp = CurrentRoomId; return Hp - before;
        }
        /// <summary>She has already rested by the fire of the room she is in.</summary>
        public bool CampSpent => spentCamp != null && spentCamp == CurrentRoomId;
        private string spentCamp;

        /// <summary>She leaves the fire. Without having rested, it waits for her on the map.</summary>
        public void LeaveCamp()
        {
            if (CurrentRoom?.Kind != RoomKind.Camp || CampSpent) return;
            KeptCampFloor = Floor; Map.Reopen(CurrentRoomId);
        }
    }
}
