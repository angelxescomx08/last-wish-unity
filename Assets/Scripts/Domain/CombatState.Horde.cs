using System;
using System.Collections.Generic;
using System.Linq;

namespace LastWish.Domain
{
    /// <summary>What a blow of the horde looks at before it lands.</summary>
    public enum HordeAim { None, Block, Toll, Reap, Drift, Boil, Held, HeldHits, Parts, Attacks, HeroPoison,
        /// <summary>The hero has no block (La Guillotina); half of the heaviest blow it has taken (El Eco).</summary>
        Bare, Echo }

    /// <summary>
    /// Combat rules of the horde: what each card does to them (crows, sap, sand, snow, taxes, the first card of the turn that stays in El Cubo),
    /// the blows that depend on the fight, what they do as they act and once they have acted. Escamas, Vuelo, Vidas, Linterna, Hervor and Bajo
    /// Tierra live in <see cref="EnemyState.Damage"/>. With none of them in the fight every hook here is a no-op.
    /// </summary>
    public sealed partial class CombatState
    {
        /// <summary>The enemies are acting: the cards of the turn that ended are the ones that count.</summary>
        private bool enemiesAct;
        /// <summary>Statuses that tick with each card, as they were before it (one row per enemy).</summary>
        private Big[][] ticksBefore;

        private void SnapshotHorde()
        {
            ticksBefore = null; foreach (var enemy in enemies) enemy.UnderHits = 0;
            if (!enemies.Any(e => HordeRules.Ticking.Any(k => e.Statuses[k] > 0))) return;
            ticksBefore = enemies.Select(e => HordeRules.Ticking.Select(k => e.Statuses[k]).ToArray()).ToArray();
        }

        /// <summary>After a card (enemies still alive).</summary>
        private void AfterCardHorde(PlayResult result, CardDefinition card, (Big hp, int hits)[] snapshot)
        {
            foreach (var enemy in enemies) if (enemy.UnderHits > 0) result.Underground.Add(enemy.Id); CountRun(card);
            for (var i = 0; i < enemies.Count && !Defeat; i++)
            {
                var enemy = enemies[i]; if (!enemy.Alive || enemy.Fresh) continue; var s = enemy.Statuses;
                var touched = i < snapshot.Length && (enemy.Hp < snapshot[i].hp || enemy.DamagingHits > snapshot[i].hits);
                if (s[StatusKind.Crows] > 0 && card.IsAttack && touched) s.Tick(StatusKind.Crows);
                HordeRules.SettleFaces(enemy);
                if (s[StatusKind.Sap] > 0 && card.Kind == CardKind.Skill) { var healed = enemy.Heal(s[StatusKind.Sap]); if (healed > 0) result.SapHeals[enemy.Id] = healed; }
                if (s[StatusKind.Drift] > 0) s.Tick(StatusKind.Drift);
                if (s[StatusKind.Sand] > 0) { s.Tick(StatusKind.Sand); if (s[StatusKind.Sand] == 0) TurnOver(enemy, result); }
                if (s[StatusKind.Countdown] > 0 && !enemy.Pushed && HordeRules.Shaken(enemy)) { enemy.Pushed = true; s.Add(StatusKind.Countdown, 1); }
                if (enemy.Definition.Ai == "kraken" && enemy.Stomach.Count > 0 && HordeRules.Shaken(enemy)) result.Released[enemy.Id] = LetGo(enemy);
                if (s[StatusKind.Gel] > 0 && cardsPlayed == 1) KeepCard(enemy, card, result);
                if (s[StatusKind.Tax] > 0) Charge(enemy, s[StatusKind.Tax], result);
                AfterCardFair(enemy, card, result); AfterCardCrowd(enemy, result);
            }
            if (ticksBefore == null) return;
            for (var i = 0; i < enemies.Count && i < ticksBefore.Length; i++)
            {
                if (!enemies[i].Alive) continue;
                for (var k = 0; k < HordeRules.Ticking.Count; k++) { var kind = HordeRules.Ticking[k]; var change = enemies[i].Statuses[kind] - ticksBefore[i][k]; if (change != 0 && !result.Turned.Contains(enemies[i].Id)) result.Ticks.Add((enemies[i].Id, kind, change)); }
            }
            ticksBefore = null;
        }

        /// <summary>The last grain fell: the hourglass turns over, stronger, and the count begins again.</summary>
        private void TurnOver(EnemyState enemy, PlayResult result)
        {
            enemy.Statuses.Add(StatusKind.Strength, EnemyCatalog.Grow(1, enemy.Floor)); enemy.Heal(EnemyCatalog.ScaleLife(3, enemy.Floor)); enemy.Statuses.Set(StatusKind.Sand, HordeRules.Sand); result.Turned.Add(enemy.Id);
        }
        /// <summary>El Kraken lets go of every card it held.</summary>
        private int LetGo(EnemyState enemy)
        { var n = enemy.Stomach.Count; discard.AddRange(enemy.Stomach); enemy.Stomach.Clear(); enemy.Statuses.Remove(StatusKind.Swallowed); return n; }
        /// <summary>Gelatina: the first card of the turn stays inside (the ones that leave the fight by themselves do not).</summary>
        private void KeepCard(EnemyState enemy, CardDefinition card, PlayResult result)
        {
            var at = discard.FindLastIndex(c => ReferenceEquals(c, card)); if (at < 0 || card.Id.StartsWith("status_", StringComparison.Ordinal)) return;
            discard.RemoveAt(at); enemy.Stomach.Add(card); enemy.Statuses.Add(StatusKind.Swallowed, 1); result.Gulped[enemy.Id] = card.Name;
        }
        /// <summary>Impuestos: each card costs that much gold, and what she cannot pay is damage (her block stops it).</summary>
        private void Charge(EnemyState enemy, Big tax, PlayResult result)
        {
            var paid = Num.Min(Gold, tax);
            if (paid > 0 && purse != null && purse.Spend(paid)) { enemy.Statuses.Add(StatusKind.Loot, paid); result.Taxed[enemy.Id] = paid; EffectVersion++; } else paid = 0;
            if (paid < tax) result.HeroHits.Add((enemy.Id, HitHeroOwnTurn(tax - paid), "tax"));
        }

        /// <summary>Blows that depend on the fight: their intent follows it after every card and right before it lands.</summary>
        private void AimHorde()
        {
            foreach (var enemy in enemies)
            {
                if (enemy.Alive && enemy.Intent != null) AskRiddle(enemy);
                var intent = enemy.Intent; if (!enemy.Alive || intent == null || intent.Extras.Aim == HordeAim.None) continue;
                var x = intent.Extras; var value = x.AimBase; var hits = x.AimHits; var s = enemy.Statuses;
                switch (x.Aim)
                {
                    case HordeAim.Block: value += Block * x.AimPer / 100; break;
                    case HordeAim.Bare: if (Block <= 0) value *= x.AimPer; break;
                    case HordeAim.Echo: value = Num.Max(value, Num.Min(EnemyCatalog.Scale(FairRules.EchoMost, enemy.Floor), enemy.Heaviest / 2)); break;
                    case HordeAim.Toll: if (Gold >= x.Toll) value = Num.Max(1, value / 2); break;
                    case HordeAim.Reap: if (Hp * 100 <= Hero.MaxHp * s[StatusKind.Reaping]) value *= x.AimPer; break;
                    case HordeAim.Drift: value += s[StatusKind.Drift] * x.AimPer; break;
                    case HordeAim.Boil: value += s[StatusKind.Boil] * x.AimPer; break;
                    case HordeAim.Held: value += enemy.Stomach.Count * x.AimPer; break;
                    case HordeAim.HeroPoison: value += HeroStatuses[StatusKind.Poison] * x.AimPer; break;
                    case HordeAim.HeldHits: hits = Math.Min(HordeRules.MostHits, 1 + enemy.Stomach.Count); break;
                    case HordeAim.Parts: hits = HordeRules.Parts(enemy); break;
                    case HordeAim.Attacks: hits = Math.Max(1, Math.Min(HordeRules.MostHits, enemiesAct ? attacksCounted : attacksThisTurn)); break;
                }
                if (value != intent.Value || hits != intent.Hits) enemy.Intent = intent.With(value, hits);
            }
        }

        /// <summary>Before its move: what it carries turns into Strength, and the one nobody looked at remembers it.</summary>
        private void BeforeActHorde(EnemyState enemy, EnemyAction action)
        {
            BeforeActCrowd(enemy, action); var hollow = enemy.Statuses[StatusKind.Hollow];
            if (hollow > 0)
            {
                var kinds = 0; foreach (var kind in Cleansed) if (enemy.Statuses[kind] > 0) { kinds++; enemy.Statuses.Remove(kind); }
                if (kinds > 0) { action.Eaten = kinds; action.EatenStrength = hollow * kinds; enemy.Statuses.Add(StatusKind.Strength, action.EatenStrength); }
            }
            if (enemy.Statuses[StatusKind.Riddle] > 0) { action.RiddleStrength = EnemyCatalog.Grow(2, enemy.Floor); enemy.Statuses.Add(StatusKind.Strength, action.RiddleStrength); }   // nobody has answered
            var spite = enemy.Statuses[StatusKind.Spite];
            if (spite > 0 && !enemy.Struck) { enemy.Statuses.Add(StatusKind.Strength, spite); action.SpiteStrength = spite; }
        }

        /// <summary>El Barquero takes his coin before he strikes.</summary>
        private void PayToll(EnemyState enemy, IntentExtras x, EnemyAction action)
        {
            if (x.Toll <= 0 || Gold < x.Toll || purse == null || !purse.Spend(x.Toll)) return;
            enemy.Statuses.Add(StatusKind.Loot, x.Toll); action.TollPaid = x.Toll; EffectVersion++;
        }

        /// <summary>The effects of the move itself: what they give, what they copy, what they heal.</summary>
        private void AfterEffectsHorde(EnemyState enemy, IntentExtras x, EnemyAction action)
        {
            if (x.DoublePoison) { var poison = HeroStatuses[StatusKind.Poison]; if (poison > 0 && !BlocksDebuff(StatusKind.Poison, poison, enemy)) { HeroStatuses.Add(StatusKind.Poison, poison); action.Debuffs.Add(new StatusAmount(StatusKind.Poison, poison)); } }
            if (x.HealPerPoison > 0) action.Healed += enemy.Heal(x.HealPerPoison * HeroStatuses[StatusKind.Poison]);
            if (x.CopyBlock) enemy.GainBlock(Block);
            if (x.Spit && enemy.Stomach.Count > 0) action.Spat = LetGo(enemy);
            if (x.GiveStrength > 0) { var was = Strength; GainStrength(x.GiveStrength); action.GiftStrength = Strength - was; }
            if (x.HealHero > 0) { var was = Hp; HealHero(x.HealHero); action.GiftHeal = Hp - was; }
            if (x.GiveGold > 0) { var was = Gold; GainGold(x.GiveGold); action.GiftGold = Num.Max(0, Gold - was); }
        }

        /// <summary>Once its move is over: the lantern that nobody put out, the run that was stopped or not, the count.</summary>
        private bool AfterActHorde(EnemyState enemy, EnemyAction action)
        {
            var any = enemy.Alive && AfterActFair(enemy) | AfterActCrowd(enemy); if (!enemy.Alive || action.Stunned) return any;
            var s = enemy.Statuses; var ai = enemy.Definition.Rule;
            if (ai == "rape")
            {
                if (s[StatusKind.Lantern] > 0 && !BlocksDebuff(StatusKind.Exhaustion, 1, enemy)) { HeroStatuses.Add(StatusKind.Exhaustion, 1); action.Dazzled = true; any = true; }
                if (s[StatusKind.Lantern] != HordeRules.Lantern) { s.Set(StatusKind.Lantern, HordeRules.Lantern); any = true; }
            }
            if (ai == "mamut" && action.Hits.Count > 0)
            {
                var hurt = false; foreach (var lost in action.Hits) if (lost > 0) hurt = true;
                if (hurt) { action.InertiaGained = EnemyCatalog.Scale(2, enemy.Floor); s.Add(StatusKind.Inertia, action.InertiaGained); any = true; }
                else if (s[StatusKind.Inertia] > 0) { s.Remove(StatusKind.Inertia); action.InertiaLost = true; any = true; }
            }
            if (s[StatusKind.Countdown] > 1) { s.Tick(StatusKind.Countdown); any = true; }
            enemy.Pushed = false; return any;
        }
    }
}
