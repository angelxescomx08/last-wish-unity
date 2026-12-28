namespace LastWish.Domain
{
    /// <summary>Combat rules only the crowd has (<c>EnemyCatalog.Crowd</c>). What a blow does to a thick hide, a crack or somebody asleep lives in <see cref="CrowdRules"/>; with none of them in the fight every hook here is a no-op.</summary>
    public sealed partial class CombatState
    {
        /// <summary>What the card being played cost, and the cards left in her hand when the turn ended.</summary>
        private Big costPlayed; private int heldCounted;

        private void AfterCardCrowd(EnemyState enemy, PlayResult result)
        {
            var s = enemy.Statuses;
            if (s[StatusKind.Gluttony] > 0 && costPlayed <= 0) { var healed = enemy.Heal(s[StatusKind.Gluttony]); if (healed > 0) result.Fed[enemy.Id] = healed; }
            if (s[StatusKind.Envy] > 0 && costPlayed >= CrowdRules.Dear) { enemy.GainBlock(s[StatusKind.Envy]); result.Envied[enemy.Id] = s[StatusKind.Envy]; }
            if (enemy.SplinterHits > 0) { var n = enemy.SplinterHits; enemy.SplinterHits = 0; for (var i = 0; i < n && !Defeat; i++) result.HeroHits.Add((enemy.Id, HitHeroOwnTurn(s[StatusKind.Splinters]), "splinters")); }
        }

        private void BeforeActCrowd(EnemyState enemy, EnemyAction action)
        {
            var s = enemy.Statuses;
            if (s[StatusKind.Quirk] > 0 && cardsCounted % 2 == 0) { action.QuirkStrength = s[StatusKind.Quirk]; s.Add(StatusKind.Strength, action.QuirkStrength); }
            if (s[StatusKind.Prying] > 0 && heldCounted > 0) { action.PryBlock = s[StatusKind.Prying] * heldCounted; enemy.GainBlock(action.PryBlock); }
        }

        /// <summary>It is as slippery as ever once it has acted.</summary>
        private static bool AfterActCrowd(EnemyState enemy)
        {
            enemy.SplinterHits = 0; if (enemy.Definition.Crowd == null || enemy.Definition.Crowd.Starts(StatusKind.Slippery) <= 0 || enemy.Statuses[StatusKind.Slippery] > 0) return false;
            enemy.Statuses.Set(StatusKind.Slippery, 1); return true;
        }

        /// <summary>Mártir: the ones left beside it fight harder.</summary>
        private void OnDeathCrowd(EnemyState dead, EnemyDeathEvent ev)
        {
            var n = dead.Statuses[StatusKind.Martyr]; if (n <= 0) return;
            foreach (var friend in enemies) if (friend != dead && friend.Alive) { friend.Statuses.Add(StatusKind.Strength, n); ev.Mourners.Add((friend.Id, n)); }
        }
    }

    /// <summary>Per-hit rules of the crowd.</summary>
    public static class CrowdRules
    {
        /// <summary>A card of this much mana is an expensive one (Envidia).</summary>
        public const int Dear = 2;
        /// <summary>A blow before it finds the block: a crack makes it worse, and what does not get through a thick hide only scratches it.</summary>
        internal static Big Hide(EnemyState enemy, Big amount)
        {
            var s = enemy.Statuses; amount += s[StatusKind.Cracked];
            return s[StatusKind.Thick] > 0 && amount <= s[StatusKind.Thick] ? 1 : amount;
        }
        internal static void AfterTouch(EnemyState enemy, Big absorbed)
        {
            var s = enemy.Statuses;
            if (s[StatusKind.Splinters] > 0 && absorbed > 0 && enemy.Block <= 0) enemy.SplinterHits++;
            if (s[StatusKind.Slumber] > 0) { s.Remove(StatusKind.Slumber); enemy.Woken = true; }
        }
    }
}
