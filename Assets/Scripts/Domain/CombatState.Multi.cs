using System;
using System.Collections.Generic;
using System.Linq;

namespace LastWish.Domain
{
    /// <summary>
    /// The Multi of <see cref="BreakerContent"/>: what the damage of her Ataques is multiplied by. It begins every turn at ×1 and goes back to it when the turn ends, and every
    /// Ataque spends half of what it passed ×1 by (user, 2026-12-26: "está rotísimo… que dure todo el turno"), so the first blow after raising it is the big one; it is
    /// kept in hundredths (100 is ×1). First everything a blow adds is added (Strength, relics, Marcado…) and then it is multiplied, by the Multi and by the Críticos. What
    /// something else throws while an Ataque resolves (a relic, a power) does not carry it. <see cref="EnemyState.Force"/> is what the enemies apply.
    /// </summary>
    public sealed partial class CombatState
    {
        private Big multi = BreakerContent.One, multiPeak = BreakerContent.One, force = BreakerContent.One;
        /// <summary>The Críticos of the cast that resolves (hundredths), and what Todo o Nada makes of this play.</summary>
        private Big critForce = BreakerContent.One, gambleForce = BreakerContent.One;
        /// <summary>The card whose blows carry the Multi now (null: none), and whether it uses it for everything it does (Todo Cuenta).</summary>
        private CardDefinition striking;
        private bool strikingAll;
        private int playDepth, everything, sustains, chains, beats, ladies, rigged, gambles, gambleTimes, critsNow, critsCombat, luckBonus;
        private bool sureCrits, trying;
        private Big recordBlow, bestBlow;

        // ------------------------------------------------------------------ what the screen reads
        /// <summary>The Multi now, in hundredths (100: ×1).</summary>
        public Big MultiNow => multi;
        /// <summary>Her Ataques do not spend it (Nota Sostenida).</summary>
        public bool MultiHeld => sustains > 0 || Floored;
        /// <summary>What an Ataque that does not raise it would leave of it, in hundredths.</summary>
        public Big MultiAfterAttack => MultiHeld || multi <= BreakerContent.One ? multi : Spent(multi, multi);
        /// <summary>The highest Multi of this fight, in hundredths.</summary>
        public Big MultiPeak => multiPeak;
        /// <summary>Suerte in this fight: the run's and what the fight has added.</summary>
        public int LuckNow => Few((long)Hero.Luck + luckBonus);
        public int LuckBonus => luckBonus;
        /// <summary>Her Ataques can be Críticos (Dama de la Suerte, Dado de Marfil).</summary>
        public bool CanCrit => ladies > 0 || HasRelic("ivory_die") || HasRelic("cat_eye") || HasRelic("jackpot");
        /// <summary>Críticos every Ataque lands for sure and the chance (0–99) of one more.</summary>
        public (int sure, int chance) CritOdds { get { var luck = CanCrit ? (long)LuckNow * Math.Max(1, ladies) : 0; return (Few(luck / 100), (int)(luck % 100)); } }
        /// <summary>What a Crítico multiplies by.</summary>
        public int CritTimes => 2 + RelicPower("glass_eye");
        /// <summary>Críticos of the last play (0: none), for the screen.</summary>
        public int CritsNow => critsNow;
        /// <summary>The next card uses the Multi for everything (Todo Cuenta).</summary>
        public int EverythingLeft => everything;
        /// <summary>The next Ataque is all or nothing: what it would be multiplied by (0: it is not).</summary>
        public int GambleTimes => gambles > 0 ? gambleTimes : 0;
        /// <summary>The next coin, roll or Crítico is hers.</summary>
        public int RiggedLeft => rigged;
        /// <summary>The hardest blow of this fight, for the Libro de Récords.</summary>
        public Big BestBlow { get { var most = bestBlow; foreach (var e in enemies) most = Num.Max(most, e.Heaviest); return most; } }
        /// <summary>The Libro de Récords: her first Ataque of the fight does at least this (0: no book, or it was already used).</summary>
        public Big RecordFloor => attackPlayedCombat ? 0 : recordBlow * RelicPower(BreakerContent.RecordBook) / 2;
        /// <summary>The hardest blow of the run so far.</summary>
        public void CarryRecord(Big blow) => recordBlow = Big.Positive(blow);

        // ------------------------------------------------------------------ the counter
        private static Big Multiplied(Big amount, Big percent) => percent == BreakerContent.One ? amount : amount * percent / BreakerContent.One;

        private void SetMulti(Big now)
        {
            multi = Num.Max(BreakerContent.One, now); multiPeak = Num.Max(multiPeak, multi); EffectVersion++;
            if (striking != null) SetForce(StrikingForce());
        }

        /// <summary>+n Multi (Signo de Multiplicar: ×(n + 1)).</summary>
        private void AddMulti(Big n)
        {
            if (n <= 0) return;
            var before = multi; var sign = RelicPower("times_sign");
            if (sign <= 0) SetMulti(multi + n * BreakerContent.One); else { var grown = multi; for (var k = 0; k < Num.Min(sign, 8); k++) grown *= n + 1; SetMulti(grown); }
            Tell("multi", null, multi, before.Save());
        }

        /// <summary>The Multi at <paramref name="percent"/> of what it is (300: three times).</summary>
        private void TimesMulti(Big percent)
        {
            if (percent == BreakerContent.One) return;
            var before = multi; SetMulti(Multiplied(multi, percent)); Tell("multi", null, multi, before.Save());
        }

        /// <summary>What a card adds to the Multi before its own blow lands (Último Asalto, Corona de Heridas).</summary>
        private Big MultiBefore(CardDefinition card)
        {
            if (card?.Effects == null) return 0;
            Big more = UniqueContent.TotalOf(card, CommandKind.LastAssault); if (more > 0) more *= Big.Positive(Hero.MaxHp - Hp) * 100 / Hero.MaxHp / BreakerContent.AssaultLife;
            var wounds = UniqueContent.TotalOf(card, CommandKind.WoundCrown); if (wounds > 0) more += wounds * (hand.Count(c => c.Id == StrategyContent.Wound) + discard.Count(c => c.Id == StrategyContent.Wound));
            return more;
        }
        private Big After(Big more) { if (more <= 0) return multi; var sign = RelicPower("times_sign"); if (sign <= 0) return multi + more * BreakerContent.One; var grown = multi; for (var k = 0; k < Num.Min(sign, 8); k++) grown *= more + 1; return grown; }

        /// <summary>The factor of a card's own blows if it were played now, Críticos aside (100 for one that is no Ataque). What it adds to the Multi before striking counts.</summary>
        public Big ForceOf(CardDefinition card)
        {
            if (card == null || !card.IsAttack && everything <= 0) return BreakerContent.One;
            var m = After(MultiBefore(card)); var mask = ActiveConditions(card); return Multiplied(FinishesWith(card, mask) ? Multiplied(m, m) : m, LegendForce(card, mask));
        }
        /// <summary>The factor of the block a card gives if it were played now (Altavoz, Todo Cuenta).</summary>
        public Big BlockForceOf(CardDefinition card) => BlockForce(After(MultiBefore(card)), everything > 0);
        private Big BlockForce(Big m, bool all)
        {
            if (all) return m;
            var speaker = RelicPower("loudspeaker"); return speaker <= 0 ? BreakerContent.One : BreakerContent.One + (m - BreakerContent.One) * speaker / 2;
        }

        private static bool FinishesWith(CardDefinition card, uint mask)
        {
            if (card?.Effects == null) return false;
            for (var i = 0; i < card.Effects.Count; i++) if (Active(card.Effects[i], mask)) for (var j = 0; j < card.Effects[i].Commands.Count; j++) if (card.Effects[i].Commands[j].Kind == CommandKind.Finisher) return true;
            return false;
        }

        // ------------------------------------------------------------------ while a card resolves
        private Big StrikingForce()
        {
            var m = FinishesWith(resolvingCard, resolvingMask) ? Multiplied(multi, multi) : multi;
            return Multiplied(Multiplied(Multiplied(m, critForce), gambleForce), LegendForce(resolvingCard, resolvingMask));
        }
        /// <summary>Every enemy applies this factor to the blows it takes from now on. Returns the one before.</summary>
        private Big SetForce(Big now) { var before = force; if (before == now) return before; force = now; foreach (var enemy in enemies) enemy.Force = now; return before; }

        /// <summary>The state of a play that another one interrupts (a card played for free in the middle of it).</summary>
        private (CardDefinition card, bool all, Big crit, Big gamble, Big force, Big spending) SaveStrike() => (striking, strikingAll, critForce, gambleForce, force, spending);
        private void RestoreStrike((CardDefinition card, bool all, Big crit, Big gamble, Big force, Big spending) was)
        { striking = was.card; strikingAll = was.all; critForce = was.crit; gambleForce = was.gamble; spending = was.spending; SetForce(was.card == null ? BreakerContent.One : was.force); }

        /// <summary>From here on the blows are this card's (null: nobody's).</summary>
        private void BeginStrike(CardDefinition card, bool fromHand = false)
        {
            critForce = gambleForce = BreakerContent.One; strikingAll = false;
            if (card == null) { striking = null; SetForce(BreakerContent.One); foreach (var e in enemies) e.AtLeast = 0; return; }
            if (everything > 0) { everything--; strikingAll = true; HeroStatuses.Set(StatusKind.Everything, everything); }
            striking = card.IsAttack || strikingAll ? card : null;
            if (fromHand && card.IsAttack && gambles > 0)
            {
                gambles--; HeroStatuses.Set(StatusKind.Gamble, gambles); var wins = trying || gambleWins;
                gambleForce = wins ? gambleTimes * BreakerContent.One : 0; Tell(wins ? "gamble_won" : "gamble_lost", null, gambleTimes);
            }
            var least = card.IsAttack ? RecordFloor : 0; if (least > 0) foreach (var e in enemies) e.AtLeast = least;
        }
        private bool gambleWins;

        /// <summary>Todo o Nada: whether four times the damage of this Ataque would kill anybody (played on a copy, with the same lots).</summary>
        private void TryGamble(int index)
        {
            gambleWins = false; if (gambles <= 0 || trying || !hand[index].IsAttack) return;
            var trial = Clone(); trial.sureCrits = sureCrits; trial.trying = true; var alive = enemies.Count(e => e.Alive);
            trial.PlayCard(index); gambleWins = trial.enemies.Count(e => e.Alive) < alive || trial.Victory;
        }

        /// <summary>Before each cast: the Multi the card brings with it and its Críticos.</summary>
        private void AimStrike()
        {
            if (playDepth <= 0) return;
            AddMulti(MultiBefore(resolvingCard));
            critForce = BreakerContent.One; if (striking == null) return;
            if (resolvingCard.IsAttack) critForce = RollCrit();
            SetForce(StrikingForce()); if (resolvingCard.IsAttack) spending = multi;
        }

        /// <summary>The Multi the last cast of the Ataque that resolves struck with (hundredths; 0: none did).</summary>
        private Big spending;
        /// <summary>An Ataque has been played: it takes half of what the Multi it used passed ×1 by. What it raised itself stays whole; the Nota Sostenida spares it all.</summary>
        private void SpendMulti(CardDefinition card)
        {
            var used = spending; spending = 0;
            if (MultiHeld || used <= BreakerContent.One || card == null || !card.IsAttack) return;
            multi = Spent(multi, used); EffectVersion++;
        }
        private static Big Spent(Big now, Big used) { var over = used - BreakerContent.One; var left = now - (over - over / 2); return left < BreakerContent.LeastMulti ? BreakerContent.One : left; }

        /// <summary>The factor of one Ataque: the sure Críticos and, with luck, one more.</summary>
        private Big RollCrit()
        {
            if (!CanCrit) return BreakerContent.One;
            var (sure, chance) = CritOdds; var crits = sure;
            if (chance > 0 && !sureCrits && random.NextDouble() * 100 < chance || UseRig()) crits++;
            if (crits <= 0) return BreakerContent.One;
            critsNow += crits; critsCombat += crits; Big factor = BreakerContent.One; var times = CritTimes;
            if (crits <= 64) for (var k = 0; k < crits; k++) factor *= times; else factor *= Big.Scaled(Math.Pow(10, crits * Math.Log10(times) % 1), Math.Floor(crits * Math.Log10(times)));
            Tell("crit", null, factor, crits.ToString()); GainLuck(crits * RelicPower("lucky_sock", BreakerContent.SockLuck)); Wake(When.Crit, crits);
            return factor;
        }

        /// <summary>Todo Cuenta: an amount of the card that resolves, by the Multi.</summary>
        private Big Everything(Big amount) => strikingAll && playDepth > 0 ? Multiplied(amount, multi) : amount;
        /// <summary>The block of a card: the Altavoz lets half of the Multi through, Todo Cuenta all of it.</summary>
        private Big Shielding(Big amount) => playDepth <= 0 ? amount : Multiplied(amount, BlockForce(multi, strikingAll));

        // ------------------------------------------------------------------ luck
        private void GainLuck(int more)
        {
            if (more <= 0) return;
            luckBonus = Few((long)luckBonus + more); HeroStatuses.Set(StatusKind.FightLuck, luckBonus); EffectVersion++;
        }
        /// <summary>Amaño: the lot that is about to be drawn goes her way.</summary>
        private bool UseRig()
        {
            if (rigged <= 0) return false;
            rigged--; HeroStatuses.Set(StatusKind.Rigged, rigged); Tell("rigged"); return true;
        }
        /// <summary>Rolls of the luck: 1 and the ones the Suerte (each 20 one more, up to 4) and the Dado de Hueso add.</summary>
        private int LuckyRolls() => Num.Min(4, 1 + LuckNow / 20 + (random.NextDouble() < LuckNow % 20 / 20.0 ? 1 : 0)) + RelicPower("bone_die");

        // ------------------------------------------------------------------ turns
        /// <summary>The turn is over: the Multi goes back to ×1 (Nota Sostenida: it only loses half).</summary>
        private void SettleMulti()
        {
            everything = gambles = gambleTimes = rigged = 0; foreach (var kind in new[] { StatusKind.Everything, StatusKind.Gamble, StatusKind.Rigged }) HeroStatuses.Remove(kind);
            if (Floored) return; Big kept = BreakerContent.One; if (sustains > 0) kept = Num.Max(kept, multi - multi / Big.PowerOfTwo(sustains));
            if (kept != multi) { multi = kept; EffectVersion++; }
        }

        /// <summary>The Multi a turn begins with: everything that adds first.</summary>
        private void StartTurnMulti()
        {
            AddMulti(RelicPower("metronome"));
            if (credits > 0) AddMulti(owed / BreakerContent.CreditMana * credits);
            if (purse != null && Gold <= 0) AddMulti(RelicPower("empty_wallet", BreakerContent.EmptyPurse));
            if (pyres > 0) AddMulti(burnt * pyres);
            if ((rule & TurnRule.Loud) != 0) AddMulti(BreakerContent.RuleMulti - 1);
        }
    }
}
