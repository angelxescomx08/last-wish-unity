using System;

namespace LastWish.Domain
{
    /// <summary>Combat rules of the travelling fair (<c>EnemyCatalog.Fair</c>). What a blow does to a plant, a crab, a jack or a box lives in <see cref="HordeRules"/>; with none of them in the fight every hook here is a no-op.</summary>
    public sealed partial class CombatState
    {
        /// <summary>Cards of one kind played in a row in this turn, and their kind.</summary>
        private int kindRun; private CardKind runKind;
        private void CountRun(CardDefinition card) { if (cardsPlayed <= 1 || card.Kind != runKind) kindRun = 0; kindRun++; runKind = card.Kind; }

        private void AfterCardFair(EnemyState enemy, CardDefinition card, PlayResult result)
        {
            var s = enemy.Statuses;
            switch (enemy.Definition.Rule)
            {
                case "tragaperras":
                    if (enemy.Intent.Id == "stunned") break; var needs = FairRules.Prize + enemy.Charges; s.Set(StatusKind.Reels, Num.Max(1, needs - kindRun));
                    if (kindRun < needs) break;
                    enemy.Charges++; kindRun = 0; enemy.Grounded = true; s.Set(StatusKind.Reels, needs + 1); result.Prizes[enemy.Id] = EnemyCatalog.ScaleLife(FairRules.PrizeGold, enemy.Floor); GainGold(result.Prizes[enemy.Id]); break;
                case "sota": if (card.IsAttack) s.Set(StatusKind.OnGuard, 1); else s.Remove(StatusKind.OnGuard); break;
                case "corazon":
                    s.Tick(StatusKind.Beat); if (s[StatusKind.Beat] > 0) break;
                    s.Set(StatusKind.Beat, FairRules.Beat); result.HeroHits.Add((enemy.Id, HitHeroOwnTurn(EnemyCatalog.Scale(FairRules.BeatDamage, enemy.Floor)), "beat")); break;
            }
        }
        /// <summary>The riddle is answered while she has played exactly those cards: one more, and it is not.</summary>
        private void AskRiddle(EnemyState enemy)
        {
            var asked = enemy.Statuses[StatusKind.Riddle]; if (asked <= 0) return; var right = asked == (enemiesAct ? cardsCounted : cardsPlayed);
            if (right && enemy.Puzzled == null) { enemy.Puzzled = enemy.Intent; enemy.Intent = EnemyPatterns.Stunned(enemy.Floor); }
            else if (!right && enemy.Puzzled != null) { enemy.Intent = enemy.Puzzled; enemy.Puzzled = null; }
        }
        private int cardsCounted;

        /// <summary>Once it has acted, or lost its turn: another riddle, the box closed again, the reels at rest, the guard down.</summary>
        private bool AfterActFair(EnemyState enemy)
        {
            var s = enemy.Statuses;
            switch (enemy.Definition.Rule)
            {
                case "esfinge": enemy.Puzzled = null; var last = s[StatusKind.Riddle].Count(9); var next = FairRules.RiddleLeast + random.Next(FairRules.Riddles - 1); if (next >= last) next++; s.Set(StatusKind.Riddle, next); return true;
                case "caja": if (s[StatusKind.Secret] > 0) return false; s.Set(StatusKind.Secret, 1); return true;
                case "tragaperras": var needs = FairRules.Prize + enemy.Charges; if (s[StatusKind.Reels] == needs) return false; s.Set(StatusKind.Reels, needs); return true;
                case "sota": if (s[StatusKind.OnGuard] <= 0) return false; s.Remove(StatusKind.OnGuard); return true;
                default: return false;
            }
        }
    }
}
