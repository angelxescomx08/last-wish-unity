using System;
using System.Collections.Generic;
using System.Linq;
using LastWish.Domain;

namespace LastWish.Presentation
{
    /// <summary>
    /// The order in which the fight is told (user, 2026-12-24: «que se entienda todo: cuando atacas, cuando usas una habilidad, un poder»).
    /// The rules resolve a play or the enemies' turn at once; here every change waits for the moment that causes it: a life bar goes down when the
    /// blow lands, the damage of a reaction when its elements clash, and the enemies act one after another, each with its name and its move,
    /// while the intents of those still to act stay over them. What a fighter gains or suffers is written in its own list
    /// (<see cref="FxLayer.AddRow"/>): under an enemy, beside the hero.
    /// </summary>
    public sealed partial class CombatScene
    {
        // ------------------------------------------------------------------ the list of each fighter
        private void HeroRow(string text, Rgba ink, float at, string icon = null, float life = 1.8f) =>
            fx.AddRow("hero", PlayerX + EntityWidget.PlayerW + 24, PlayerY + 126, 7, true, text, ink, life, at, icon);

        /// <summary>A row under an enemy, below its status icons.</summary>
        private void EnemyRow(EnemyState enemy, IRect rect, string text, Rgba ink, float at, string icon = null, float life = 1.6f)
        {
            var icons = 0; foreach (var k in enemy.Statuses.Active) if (k < StatusKind.Fire || k > StatusKind.Air) icons++;
            var perRow = Math.Max(1, Math.Max(rect.W, 124) / EntityWidget.StatusStep);
            var y = rect.Bottom + EntityWidget.EnemyHudDrop + 24 + (icons + perRow - 1) / perRow * EntityWidget.StatusStep;
            y = Math.Min(y, HandAreaY - 8 - 2 * FxLayer.RowH);
            fx.AddRow(enemy.Id, rect.CenterX, y, Math.Max(2, (HandAreaY - 8 - y) / FxLayer.RowH), false, text, ink, life, at, icon);
        }
        private void EnemyRow(string id, string text, Rgba ink, float at, string icon = null)
        {
            var rect = RectOfEnemy(id);
            if (rect.HasValue) foreach (var e in state.Enemies) if (e.Id == id) { EnemyRow(e, rect.Value, text, ink, at, icon); return; }
        }

        // ------------------------------------------------------------------ what waits for its moment after a play
        private sealed class HeldStatus { public string Id; public StatusSet Old; public float At; }
        private readonly List<HeldStatus> heldStatuses = new List<HeldStatus>();
        private readonly List<(Big block, float at)> heldBlock = new List<(Big, float)>();

        /// <summary>The bar of this enemy keeps <paramref name="lost"/> until <paramref name="at"/> seconds from now.</summary>
        private void Hold(string id, Big lost, float at) { if (lost > 0) heldLoss.Add((id, lost, heldClock + Math.Max(0f, at))); }

        /// <summary>A play's losses told by what caused them: the card's own blow when it lands, then each reaction when its elements clash.</summary>
        private void TellReactions(IReadOnlyList<(ReactionEvent ev, float at)> shown, Big[] oldHp, StatusSet[] oldSets, float landsAt, out Big[] own, out float[] lastAt)
        {
            own = new Big[Math.Min(oldHp.Length, EnemyCount)]; lastAt = new float[own.Length];
            for (var i = 0; i < own.Length; i++) { own[i] = Big.Positive(oldHp[i] - E(i).Hp); lastAt[i] = landsAt; }
            foreach (var (ev, at) in shown)
            {
                if (ev.Lost == null) continue;
                var ink = ElementPreview.ReactionColor(Game.Data.Glossary, ev.Kind);
                for (var i = 0; i < own.Length; i++)
                {
                    var lost = view[i] < ev.Lost.Length ? Num.Min(own[i], ev.Lost[view[i]]) : 0;
                    if (E(i).Id == ev.EnemyId) lastAt[i] = Math.Max(lastAt[i], at);
                    if (lost <= 0 || i >= enemyRects.Count) continue;
                    own[i] -= lost; lastAt[i] = Math.Max(lastAt[i], at);
                    Hold(E(i).Id, lost, at);
                    EnemyHit(i, lost, !E(i).Alive && own[i] <= 0, E(i).MaxHp, true, at, false, ink);
                }
                if (ev.Shield > 0 && playerRect.HasValue)
                {
                    var from = ViewOfId(ev.EnemyId); heldBlock.Add((ev.Shield, at + 0.25f));
                    if (from.HasValue && from.Value < enemyRects.Count) combatFx.Bolt(Mid(enemyRects[from.Value]), HeroChest, at + 0.25f, 0.25f, CombatFx.Ward);
                    fx.AddBlockFlash(playerRect.Value, ev.Shield, false, at + 0.25f); combatFx.Shield(HeroFront, at + 0.25f, CombatFx.ShieldMode.Gain); cues.Add(CombatCue.Block, at + 0.25f);
                }
            }
            for (var i = 0; i < own.Length && i < oldSets.Length; i++)
                if (lastAt[i] > 0.05f && !(E(i).Statuses.Active.All(k => E(i).Statuses[k] == oldSets[i][k]) && oldSets[i].Active.All(k => E(i).Statuses[k] == oldSets[i][k])))
                    heldStatuses.Add(new HeldStatus { Id = E(i).Id, Old = oldSets[i], At = lastAt[i] });
        }

        private void UpdateHeld(float dt)
        {
            for (var i = heldStatuses.Count - 1; i >= 0; i--) { heldStatuses[i].At -= dt; if (heldStatuses[i].At <= 0) heldStatuses.RemoveAt(i); }
            for (var i = heldBlock.Count - 1; i >= 0; i--) { var (b, at) = heldBlock[i]; at -= dt; if (at <= 0) heldBlock.RemoveAt(i); else heldBlock[i] = (b, at); }
        }

        // ------------------------------------------------------------------ the enemies' turn, played back
        private const float TurnOpen = 0.3f, AfterMove = 0.42f, ShortestMove = 0.75f;
        private readonly List<(float at, TurnFrame frame)> cuts = new List<(float, TurnFrame)>();
        private TurnFrame shownFrame; private float cutClock, cutsEnd, sinceCuts = 10f;
        /// <summary>What each enemy had announced, until it does it.</summary>
        private readonly Dictionary<string, (EnemyIntent intent, Big damage, float from, float until)> announced = new Dictionary<string, (EnemyIntent, Big, float, float)>();
        private readonly Dictionary<EnemyAnimator, EnemyState> goneStates = new Dictionary<EnemyAnimator, EnemyState>();
        /// <summary>The enemies' turn is being played back: nothing can be played, and a click or a key hurries it.</summary>
        public bool TurnPlaying => shownFrame != null;
        private bool hurry;

        private void UpdateCuts(float dt)
        {
            sinceCuts += dt;
            if (shownFrame == null) return;
            cutClock += dt;
            while (cuts.Count > 0 && cuts[0].at <= cutClock) { shownFrame = cuts[0].frame; cuts.RemoveAt(0); }
            if (cutClock < cutsEnd) return;
            shownFrame = null; cuts.Clear(); announced.Clear(); ablaze.Clear(); sinceCuts = 0f;
            foreach (var anim in goneStates.Keys.Where(a => gone.All(x => x.anim != a)).ToList()) goneStates.Remove(anim);
        }

        private int IndexOfEnemy(EnemyState e) { for (var i = 0; i < state.Enemies.Count; i++) if (ReferenceEquals(state.Enemies[i], e)) return i; return -1; }

        /// <summary>Life, block and statuses to draw for an enemy now: what it had at this point of the enemies' turn, or before a blow that has not
        /// landed yet; null when it is simply what it has.</summary>
        private (Big hp, Big block)? ShownBar(EnemyState e, StatusSet statuses, out StatusSet shown)
        {
            shown = statuses;
            if (shownFrame == null)
            {
                foreach (var h in heldStatuses) if (h.Id == e.Id) shown = shown ?? h.Old;
                return null;
            }
            var k = IndexOfEnemy(e);
            if (k < 0 || k >= shownFrame.EnemyHp.Length) return null;
            shown = shownFrame.EnemyStatuses[k];
            return (shownFrame.EnemyHp[k], shownFrame.EnemyBlock[k]);
        }

        /// <summary>The intent over an enemy: during its turn the one it had announced (grown while it does it), nothing once done; the next one
        /// appears when the hero's turn begins.</summary>
        private (EnemyIntent intent, Big damage, bool acting, float alpha) ShownIntent(EnemyState e)
        {
            if (shownFrame == null) return (e.SeenIntent, e.HidesIntent ? 0 : e.HitDamage(state.HeroStatuses), false, Math.Min(1f, sinceCuts / 0.25f));
            if (!announced.TryGetValue(e.Id, out var a) || cutClock >= a.until) return (null, 0, false, 0f);
            return (a.intent, a.damage, cutClock >= a.from, 1f);
        }
        private bool SomebodyActs { get { foreach (var a in announced.Values) if (cutClock >= a.from && cutClock < a.until) return true; foreach (var b in ablaze.Values) if (cutClock >= b.from && cutClock < b.until) return true; return false; } }

        /// <summary>What changed for the enemies and the hero between two moments, told at <paramref name="at"/>: life lost or won, block, and
        /// each status in its owner's list; what an enemy gives to another flies from it.</summary>
        private void TellChange(TurnFrame a, TurnFrame b, float at, List<EnemyState> before, Dictionary<int, int> toView, int actor, HashSet<int> quiet, Rgba? ink = null, string icon = null)
        {
            var g = Game.Data.Glossary;
            (float x, float y)? from = actor >= 0 && toView.TryGetValue(actor, out var av) && av < enemyRects.Count ? Mid(enemyRects[av]) : ((float, float)?)null;
            for (var k = 0; k < a.EnemyHp.Length && k < b.EnemyHp.Length; k++)
            {
                if (!toView.TryGetValue(k, out var v) || v >= enemyRects.Count || v >= before.Count || a.EnemyHp[k] <= 0) continue;
                var rect = enemyRects[v]; var hp = b.EnemyHp[k] - a.EnemyHp[k];
                if (hp < 0 && !quiet.Contains(v)) EnemyHit(v, -hp, b.EnemyHp[k] <= 0, before[v].MaxHp, true, at, false, ink, false, icon);
                if (hp > 0) { fx.AddGain(rect, hp, HealText, "heal", null, at); combatFx.Rise(rect, at, CombatFx.Toxic); }
                if (b.EnemyHp[k] <= 0) continue;
                var block = b.EnemyBlock[k] - a.EnemyBlock[k];
                if (block > 0)
                {
                    if (k != actor && from.HasValue) combatFx.Bolt(from.Value, Mid(rect), at, 0.22f, CombatFx.Ward);
                    fx.AddGain(rect, block, FxLayer.BlockInk, "block", null, at); combatFx.Shield((rect.CenterX - 34, rect.CenterY), at, CombatFx.ShieldMode.Gain); cues.Add(CombatCue.EnemyGuard, at);
                }
                var row = 0;
                foreach (var kind in b.EnemyStatuses[k].Active)
                {
                    var gain = b.EnemyStatuses[k][kind] - a.EnemyStatuses[k][kind];
                    if (gain <= 0) continue;
                    var name = g.StatusName.TryGetValue(kind, out var n) ? n : kind.ToString(); var buff = g.IsBuffStatus(name);
                    if (row == 0)
                    {
                        if (k != actor && from.HasValue) combatFx.Bolt(from.Value, Mid(rect), at, 0.22f, buff ? CombatFx.Gold : CombatFx.Curse);
                        combatFx.Rise(rect, at, buff ? CombatFx.Gold : CombatFx.Curse, !buff);
                    }
                    EnemyRow(before[v], rect, "+" + gain + " " + name, buff ? StrengthText : StatusInk(g, kind), at + 0.08f * row++, g.StatusIconOf(name, buff));
                }
            }
            var j = 0;
            foreach (var kind in b.Hero.Active)
            {
                var gain = b.Hero[kind] - a.Hero[kind];
                if (gain <= 0) continue;
                var name = g.StatusName.TryGetValue(kind, out var n) ? n : kind.ToString(); var buff = g.IsBuffStatus(name);
                HeroRow("+" + gain + " " + name, buff ? StrengthText : kind == StatusKind.Poison ? Toxic : DebuffText, at + 0.1f + 0.08f * j++, g.StatusIconOf(name, buff));
            }
        }

        // ------------------------------------------------------------------ the Fuego an enemy carries
        /// <summary>It burns once the enemy's turn is over, in a moment of its own (user, 2026-12-25: «no se aprecia ver que el fuego es el que está infligiendo daño al final del
        /// turno»): its badge flares, the flames climb over it and only then the life goes, with the flame beside the number and "Fuego −6" under it.</summary>
        public const float BurnBeat = 0.72f, BurnCatch = 0.2f;
        /// <summary>The enemies whose Fuego is burning them: the light is on them, and it is the fire's.</summary>
        private readonly Dictionary<string, (float from, float until)> ablaze = new Dictionary<string, (float, float)>();
        private bool Ablaze(EnemyState e) => shownFrame != null && ablaze.TryGetValue(e.Id, out var b) && cutClock >= b.from && cutClock < b.until;
        private static readonly Rgba BurnLight = new Rgba(190, 82, 14);

        /// <summary>What the Fuego of enemy <paramref name="k"/> took between two moments (a Rescoldo that rises hides it in the life it gets back).</summary>
        private static Big BurntBy(TurnFrame was, int k)
        {
            var hp = was.EnemyHp[k]; var took = Num.Min(hp, was.EnemyStatuses[k][StatusKind.Fire]);
            return was.EnemyStatuses[k][StatusKind.Undying] > 0 ? Num.Max(0, Num.Min(took, hp - 1)) : took;
        }

        /// <summary>Tells one burn at <paramref name="at"/> and returns when the next thing can happen.</summary>
        private float TellBurn(TurnFrame was, TurnFrame now, int v, EnemyState actor, float at)
        {
            var g = Game.Data.Glossary; var rect = enemyRects[v]; var took = BurntBy(was, now.Actor); var lands = at + BurnCatch;
            combatFx.Blaze(rect, EntityWidget.ElementBadgeAt(rect), at, MightOf("status:" + StatusKind.Fire, was.EnemyStatuses[now.Actor][StatusKind.Fire], 0, 3)); cues.Add(CombatCue.Burn, at);
            if (took > 0) { EnemyHit(v, took, now.EnemyHp[now.Actor] <= 0, actor.MaxHp, true, lands, false, g.FireInk, false, "fire", false); EnemyRow(actor, rect, "Fuego −" + took, g.FireInk, lands, "fire"); }
            ablaze[actor.Id] = (at, at + BurnBeat); cuts.Add((lands, now)); return at + BurnBeat;
        }

        /// <summary>Whether anything changed for anybody between two moments.</summary>
        private static bool Differ(TurnFrame a, TurnFrame b)
        {
            bool Same(StatusSet x, StatusSet y) { foreach (var k in x.Active) if (x[k] != y[k]) return false; foreach (var k in y.Active) if (x[k] != y[k]) return false; return true; }
            if (a.Hp != b.Hp || a.Block != b.Block || a.EnemyHp.Length != b.EnemyHp.Length || !Same(a.Hero, b.Hero)) return true;
            for (var k = 0; k < a.EnemyHp.Length; k++) if (a.EnemyHp[k] != b.EnemyHp[k] || a.EnemyBlock[k] != b.EnemyBlock[k] || !Same(a.EnemyStatuses[k], b.EnemyStatuses[k])) return true;
            return false;
        }

        // ------------------------------------------------------------------ life that has just gone
        /// <summary>The part of each life bar that has just been lost stays lit a moment and then drains (key: enemy id, "" for the hero).</summary>
        private readonly Dictionary<string, (double share, float wait)> lag = new Dictionary<string, (double, float)>();
        private void UpdateLag(float dt)
        {
            Lag("", Big.Share(shownFrame != null ? shownFrame.Hp : state.Hp, state.Hero.MaxHp), dt);
            for (var i = 0; i < EnemyCount; i++)
            {
                var e = E(i); var hp = shownEnemies != null && i < shownEnemies.Count ? shownEnemies[i].hp : ShownBar(e, null, out _)?.hp ?? e.Hp;
                Lag(e.Id, Big.Share(hp, e.MaxHp), dt);
            }
        }
        private void Lag(string id, double now, float dt)
        {
            if (!lag.TryGetValue(id, out var l) || now >= l.share) { lag[id] = (now, 0.35f); return; }
            lag[id] = l.wait > 0 ? (l.share, l.wait - dt) : (Math.Max(now, l.share - Math.Max(0.35, (l.share - now) * 5) * dt), 0f);
        }
        private double LagOf(string id) => lag.TryGetValue(id, out var l) ? l.share : 0;

        // ------------------------------------------------------------------ the card just played
        /// <summary>Between the hero and the enemies: the card played stands there while it does what it says, then goes where it belongs (the discard
        /// pile, her powers, or ashes).</summary>
        private static readonly (float x, float y) PlayStage = (560f, 372f);
        private const float StageScale = 0.7f, StageHold = 0.62f;
        private void ShowPlayed(CardDefinition card, CardPose from, Big dmg, Big blk)
        {
            foreach (var l in leaving) if (l.Go > l.Age) l.Go = l.Age;   // one at a time
            var burn = false; foreach (var c in state.ExhaustPile) burn |= ReferenceEquals(c, card);
            leaving.Add(new Leaving { Card = card, Pose = new CardPose(from.X, from.Y, from.Scale, from.Angle), Dmg = dmg, Blk = blk, Go = StageHold, Burn = burn, Power = card.Kind == CardKind.Power });
        }

        private int burnt, goneSeen;
        private const int MostBurning = 6;
        private static RectF BurnRect(CardPose p) => new RectF(p.X - CardWidget.CardW * p.Scale / 2, p.Y - CardWidget.CardH * p.Scale / 2, CardWidget.CardW * p.Scale, CardWidget.CardH * p.Scale);
        /// <summary>The cards that have left the hand for the ashes, or for good, without being played (a sacrifice, what the Quimera eats): each one burns where it was. They used to vanish.</summary>
        private void BurnFromHand(List<CardDefinition> left)
        {
            var gone = state.GoneForever.Count; var eaten = gone > goneSeen; goneSeen = gone; if (left.Count == 0) return; var sound = false;
            bool Holds(IReadOnlyList<CardDefinition> pile, CardDefinition card) { for (var i = pile.Count - 1; i >= 0; i--) if (ReferenceEquals(pile[i], card)) return true; return false; }
            foreach (var card in left)
            {
                var burning = 0; var shown = false; foreach (var l in leaving) { if (l.Burn) burning++; shown |= ReferenceEquals(l.Card, card); }
                if (shown || burning >= MostBurning || !motion.TryGetValue(card, out var from)) continue;
                if (!Holds(state.ExhaustPile, card) && !(eaten && !Holds(state.DiscardPile, card) && !Holds(state.DrawPile, card) && !Holds(state.ActivePowers, card))) continue;
                var (dmg, blk) = state.CardBonuses(card); leaving.Add(new Leaving { Card = card, Pose = new CardPose(from.X, from.Y - 34, Math.Max(from.Scale, StageScale), from.Angle), Dmg = dmg, Blk = blk, Go = 0, Burn = true });
                if (!sound) { sound = true; Sound.PlayCardAsh(); }
            }
        }
    }
}
