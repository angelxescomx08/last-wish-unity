using System;
using System.Collections.Generic;
using System.Linq;
using LastWish.Domain;

namespace LastWish.Presentation
{
    /// <summary>
    /// Her Soldados and Capitanes strike in a moment of their own (user, 2026-12-27: «el tema de los soldados […] no queda claro el daño, como cuando antes estaba el fuego»):
    /// a few of them run out and leap on whoever they strike (<see cref="Legion"/>), and only when the swords come down does the life go, with their helmet beside the number and
    /// "Soldados −6" under the enemy. It is the same at the end of her turn and when a card sends them. The one that stops a blow for her falls when that blow lands.
    /// </summary>
    public sealed partial class CombatScene
    {
        private Legion legion;
        private const float RankGap = 0.3f;
        /// <summary>A card that sends them does not wait for its own blow to end: they are already running.</summary>
        private const float RunAhead = 0.42f;
        private static bool OfLegion(string source) => source == CombatState.SoldiersId || source == CombatState.CaptainsId;

        /// <summary>What is drawn of an enemy, down to its feet: where a sword has to come down (its place on the screen is as tall for a rat as for an ogre).</summary>
        private RectF BodyOf(int i)
        {
            var r = enemyRects[i]; if (!enemyAnims.TryGetValue(i, out var anim)) return r;
            var s = anim.Sheet; float ground = r.Bottom + 6, tall = Math.Max(40, Math.Min(ground - TopBarH - 40, s.Anchor.y - s.IdleBox.y * s.Scale));
            return new RectF(r.CenterX - s.Anchor.x + s.IdleBox.x * s.Scale, ground - tall, Math.Max(40, s.IdleBox.w * s.Scale), tall);
        }

        /// <summary>Shows one charge of them from <paramref name="at"/>; returns when its last sword comes down.</summary>
        private float TellLegion(IReadOnlyList<SideBlow> blows, float at, Func<string, int?> find, bool named, List<(float at, string id, Big lost)> landed)
        {
            var captain = blows[0].Source == CombatState.CaptainsId; var name = captain ? "Capitanes" : "Soldados"; var icon = captain ? "captain" : "soldier"; var ink = captain ? GoldText : IronText;
            var foes = blows.GroupBy(b => b.EnemyId).Select(g => (id: g.Key, view: find(g.Key), count: g.Aggregate(Big.Zero, (n, b) => n + b.Count), lost: g.Aggregate(Big.Zero, (n, b) => n + b.Lost),
                opened: g.Any(b => b.Opened > 0), killed: g.Any(b => b.Killed))).Where(f => f.view.HasValue && f.view.Value < enemyRects.Count).ToList();
            if (foes.Count == 0) return at;
            legion.Load(); var first = at + legion.StrikeAfter; var last = first; Big all = 0, sum = 0; foreach (var f in foes) { all += f.count; sum += f.lost; }
            if (!captain && blows[0].Phase == BlowPhase.Play) all = Num.Max(1, Num.Min(all, state.Soldiers));   // Todos a Una: each one strikes many times
            var drawn = Legion.Drawn(foes.Select(f => f.count).ToList(), all.Count(Device.Small ? Legion.MostOnAPhone : Legion.Most));
            if (named) banners.Add(icon, name + (all > 1 ? " ×" + Numbers.FormatInt(all) : ""), Numbers.FormatInt(sum) + " de daño", at, legion.StrikeAfter + 0.5f);
            for (var k = 0; k < foes.Count; k++)
            {
                var f = foes[k]; var i = f.view.Value; var body = BodyOf(i); var lands = first + 0.04f * k; var might = MightOfThrow(blows[0].Source, f.lost, f.killed);
                for (var j = 0; j < drawn[k]; j++)
                {
                    var t = lands + Legion.Rank * j; last = Math.Max(last, t); legion.Charge(captain, (HeroFeet.x + 40, HeroFeet.y), body, t - legion.StrikeAfter, j);
                    if (f.lost > 0) combatFx.Slash(body, t, captain ? CombatFx.Gold : CombatFx.Steel, j % 2 == 1, j, j == 0 ? might : 0f); else combatFx.Impact(body.Center, t, CombatFx.Ward);
                    if (j > 0 && j < 3) cues.Add(f.lost > 0 ? CombatCue.Attack : CombatCue.EnemyGuard, t);
                }
                if (f.lost <= 0) { cues.Add(CombatCue.EnemyGuard, lands); continue; }   // its block took it all
                if (landed != null) landed.Add((lands, f.id, f.lost)); else Hold(f.id, f.lost, lands);
                EnemyHit(i, f.lost, f.killed, MaxHpOf(f.id, f.lost), true, lands, false, null, f.opened, icon);
                foreach (var e in state.Enemies) if (e.Id == f.id) EnemyRow(e, enemyRects[i], name + " −" + f.lost, ink, lands, icon);
            }
            return last;
        }

        /// <summary>Between two moments of an enemy's turn one of them stopped a blow for her: he falls when it lands. Returns how many did.</summary>
        private int TellFallen(TurnFrame was, TurnFrame now, float at)
        {
            var fell = (was.Hero[StatusKind.Soldiers] - now.Hero[StatusKind.Soldiers]).Count(); if (fell <= 0) return 0;
            legion.Fall((HeroFeet.x + 100, HeroFeet.y + 4), at); HeroRow(fell == 1 ? "Cae un Soldado" : "Caen " + fell + " Soldados", BloodInk, at, "soldier"); return fell;
        }

        /// <summary>Who her Soldados struck as her turn ended, for the history.</summary>
        private LogTarget[] StruckByLegion() => state.SideBlows.Where(b => b.Phase == BlowPhase.TurnEnd && b.Source == CombatState.SoldiersId)
            .Select(b => (b, e: state.Enemies.FirstOrDefault(x => x.Id == b.EnemyId))).Where(x => x.e != null).Select(x => new LogTarget { Name = x.e.Definition.Name, Portrait = x.e.Definition.Name, EnemyId = x.e.Id, Hp = x.b.Lost, Died = x.b.Killed }).ToArray();
    }
}
