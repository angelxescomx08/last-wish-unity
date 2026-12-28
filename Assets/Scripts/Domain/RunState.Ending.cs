namespace LastWish.Domain
{
    /// <summary>
    /// Where the game ends (user, 2026-12-27: «hay que dejar establecidos que ya que sean los primeros 5 niveles […] y ya a partir de ahí que ya sea el modo infinito»). Whoever beats the boss of the fifth floor has
    /// finished it and chooses between leaving there and going on down, where there is no last floor (<see cref="FloorCurve"/>). Only in the menu's runs: the original roster never had an end.
    /// </summary>
    public sealed partial class RunState
    {
        public const int LastFloor = 5;
        /// <summary>The boss of the last floor has fallen: the game is finished, whatever comes after.</summary>
        public bool Won { get; private set; }
        /// <summary>Beyond the end: floors without a last one.</summary>
        public bool Endless => Roster == EnemyRoster.Expanded && Floor > LastFloor;
        /// <summary>The floor whose boss is the last one.</summary>
        public bool OnLastFloor => Roster == EnemyRoster.Expanded && Floor == LastFloor;
        /// <summary>What the final screen tells: fights won, turns they took and what beat her.</summary>
        public int FightsWon { get; private set; }
        public int TurnsPlayed { get; private set; }

        private void NoteVictory(int? turns, bool boss)
        {
            FightsWon = Clamp((long)FightsWon + 1); TurnsPlayed = Clamp((long)TurnsPlayed + System.Math.Max(0, turns ?? 0));
            if (boss && OnLastFloor) Won = true;
        }
    }
}
