using System;
using System.Collections.Generic;
using System.Linq;
using System.Numerics;
using LastWish.Domain;

namespace LastWish.Presentation
{
    public sealed partial class CombatScene
    {
        // ------------------------------------------------------------------ hand fan
        private static List<(int x, int y)> CardPositions(int count)
        {
            var list = new List<(int, int)>(count);
            if (count == 0) return list;
            var areaW = CardAreaX1 - CardAreaX0;
            var step = Math.Min(CardWidget.CardW + CardGap, (areaW - CardWidget.CardW) / (double)Math.Max(1, count - 1));
            var totalW = CardWidget.CardW + step * (count - 1);
            var startX = CardAreaX0 + (areaW - totalW) / 2;
            for (var i = 0; i < count; i++) list.Add((MathX.Round(startX + i * step), CardY));
            return list;
        }

        /// <summary>_hand_layout: a gentle fan; the hovered card grows, stands straight and rises; its neighbours slide away.</summary>
        private static Dictionary<int, CardPose> HandLayout(int count, int? hovered, int? held)
        {
            var indices = new List<int>();
            for (var i = 0; i < count; i++) if (i != held) indices.Add(i);
            var slots = CardPositions(indices.Count);
            var mid = (indices.Count - 1) / 2.0;
            int? hoveredK = hovered.HasValue && indices.Contains(hovered.Value) ? indices.IndexOf(hovered.Value) : (int?)null;
            var poses = new Dictionary<int, CardPose>();
            for (var k = 0; k < indices.Count; k++)
            {
                var i = indices[k]; var x = slots[k].x;
                var off = k - mid;
                double cx = x + CardWidget.CardW / 2.0;
                if (hoveredK.HasValue)
                {
                    var d = k - hoveredK.Value;
                    if (d == 0) { poses[i] = new CardPose((float)cx, 718 - CardWidget.CardH * HoverScale / 2, HoverScale, 0f); continue; }
                    if (Math.Abs(d) <= 2) cx += Math.Sign(d) * NeighbourPush / Math.Abs(d);
                }
                var angle = Math.Max(-MaxTilt, Math.Min(MaxTilt, -off * TiltStep));
                poses[i] = new CardPose((float)cx, (float)(HandBaseY + Math.Min(14.0, off * off * 1.2)), 1f, (float)angle);
            }
            return poses;
        }

        private static IRect PoseRect(CardPose pose)
        {
            var (w, h) = CardWidget.CardSize(pose.Scale);
            return new IRect(MathX.Round(pose.X) - w / 2, MathX.Round(pose.Y) - h / 2, w, h);
        }

        private int? HeldIndex()
        {
            var card = play.Active ? play.Card : null;
            return card.HasValue && card.Value < state.Hand.Count ? card : null;
        }

        private CardPose SpawnPose()
        {
            float x, y;
            if (drawPileRect.HasValue) { x = drawPileRect.Value.CenterX; y = drawPileRect.Value.CenterY; }
            else { x = DrawX + 40; y = DrawY + 40; }
            return new CardPose(x, y, 0.3f, 0f);
        }

        private HashSet<int> WaitingIndices()
        {
            var set = new HashSet<int>();
            for (var i = 0; i < state.Hand.Count; i++) if (deals.TryGetValue(state.Hand[i], out var d) && d.Waiting) set.Add(i);
            return set;
        }

        private HashSet<int> DealingIndices()
        {
            var set = new HashSet<int>();
            for (var i = 0; i < state.Hand.Count; i++) if (deals.ContainsKey(state.Hand[i])) set.Add(i);
            return set;
        }

        private Dictionary<int, CardPose> TargetPoses()
        {
            var held = HeldIndex();
            var hovered = held.HasValue ? null : hoveredCard;
            var waiting = WaitingIndices();
            var order = new List<int>();
            for (var i = 0; i < state.Hand.Count; i++) if (!waiting.Contains(i)) order.Add(i);
            var sub = HandLayout(order.Count, hovered.HasValue && order.Contains(hovered.Value) ? order.IndexOf(hovered.Value) : (int?)null,
                held.HasValue && order.Contains(held.Value) ? order.IndexOf(held.Value) : (int?)null);
            var poses = new Dictionary<int, CardPose>();
            foreach (var pair in sub) poses[order[pair.Key]] = pair.Value;
            foreach (var i in waiting) poses[i] = SpawnPose();
            if (held.HasValue)
            {
                if (play.Aiming || play.ByKey) poses[held.Value] = new CardPose(AimCenter.x, AimCenter.y, AimScale, 0f);
                else poses[held.Value] = new CardPose(play.Pointer.x, play.Pointer.y, 1f, 0f);
            }
            return poses;
        }

        private static Rgba[] TrailOf(CardDefinition card) => card.Chroma != ChromaKind.None ? CardDeal.TrailGold : CardDeal.Trail;

        /// <summary>_fly_card: move a dealt card along its arc; false once it has landed.</summary>
        private bool FlyCard(CardDefinition key, CardPose pose, CardPose goal, Deal deal, float dt)
        {
            deal.Advance(dt);
            if (deal.Waiting)
            {
                pose.X = deal.Start.x; pose.Y = deal.Start.y; pose.Scale = CardDeal.StartScale; pose.Angle = CardDeal.StartAngle;
                return true;
            }
            if (deal.Done)
            {
                deals.Remove(key);
                pose.X = goal.X; pose.Y = goal.Y; pose.Scale = goal.Scale; pose.Angle = goal.Angle;
                bursts.Burst(goal.X, goal.Y - 40, 8, TrailOf(key), (40f, 140f), null, (0.2f, 0.45f), (1.5f, 2.5f), ParticleStyle.Spark, 3.0f, 0f, 30f);
                return false;
            }
            var (x, y, scale, angle) = CardDeal.Pose(deal.Progress, deal.Start, (goal.X, goal.Y, goal.Scale, goal.Angle));
            if (dt > 0)
            {
                float vx = (x - pose.X) / dt, vy = (y - pose.Y) / dt;
                for (var k = 0; k < 2; k++)
                    bursts.Emit(x + rng.UniformF(-14, 14), y + rng.UniformF(-20, 20), -vx * 0.08f + rng.UniformF(-30, 30), -vy * 0.08f + rng.UniformF(-30, 30),
                        rng.UniformF(0.25f, 0.5f), TrailOf(key), rng.UniformF(1.5f, 3.0f), ParticleStyle.Square, 2.5f);
            }
            pose.X = x; pose.Y = y; pose.Scale = scale; pose.Angle = angle;
            return true;
        }

        private readonly HashSet<CardDefinition> liveKeys = new HashSet<CardDefinition>();
        private readonly List<CardDefinition> staleKeys = new List<CardDefinition>();

        private void AdvanceCards(float dt)
        {
            var poses = TargetPoses();
            var held = HeldIndex();
            var k = 1f - (float)Math.Exp(-Ease * dt);
            var kHeld = 1f - (float)Math.Exp(-EaseHeld * dt);
            var fresh = 0;
            for (var i = 0; i < state.Hand.Count; i++)
            {
                var key = state.Hand[i];
                if (!motion.TryGetValue(key, out var pose))
                {
                    pose = motion[key] = SpawnPose();
                    float delay;
                    if (dealPlan.Count > 0) { delay = dealPlan[0]; dealPlan.RemoveAt(0); } else delay = fresh * CardDeal.DealStagger;
                    cues.Add(CombatCue.Draw, delay, fresh);   // each card of the draw a step higher
                    fresh++;
                    deals[key] = new Deal(delay, (pose.X, pose.Y));
                }
                var goal = poses[i];
                if (deals.TryGetValue(key, out var deal) && FlyCard(key, pose, goal, deal, dt)) continue;
                var f = i == held ? kHeld : k;
                pose.X += (goal.X - pose.X) * f;
                pose.Y += (goal.Y - pose.Y) * f;
                pose.Scale = goal.Scale;
                pose.Angle += (goal.Angle - pose.Angle) * f;
            }
            liveKeys.Clear(); foreach (var c in state.Hand) liveKeys.Add(c);
            staleKeys.Clear(); foreach (var key in motion.Keys) if (!liveKeys.Contains(key)) staleKeys.Add(key);
            BurnFromHand(staleKeys); foreach (var key in staleKeys) motion.Remove(key);
            staleKeys.Clear(); foreach (var key in deals.Keys) if (!liveKeys.Contains(key)) staleKeys.Add(key);
            foreach (var key in staleKeys) deals.Remove(key);
            float dx, dy;
            if (discPileRect.HasValue) { dx = discPileRect.Value.CenterX; dy = discPileRect.Value.CenterY; } else { dx = DiscardX + 40; dy = DiscardY + 40; }
            foreach (var ghost in leaving)
            {
                var p = ghost.Pose; ghost.Age += dt;
                if (ghost.Age < ghost.Go) { p.X += (PlayStage.x - p.X) * k; p.Y += (PlayStage.y - p.Y) * k; p.Scale += (StageScale - p.Scale) * k; p.Angle += (0f - p.Angle) * k; continue; }
                if (ghost.Burn)
                {
                    ghost.Fire?.Shed(bursts, rng, BurnRect(p), ghost.Age - ghost.Go, dt); p.Angle += (0f - p.Angle) * Math.Min(1f, k * 1.6f);
                    continue;
                }
                var (tx, ty) = ghost.Power && BadgeOf(ghost.Card) is (float bx, float by) ? (bx, by) : ghost.Power ? HeroFeet : (dx, dy);
                p.X += (tx - p.X) * k; p.Y += (ty - p.Y) * k; p.Scale += ((ghost.Power ? 0.15f : 0.25f) - p.Scale) * k; p.Angle += (0f - p.Angle) * k;
            }
            leaving.RemoveAll(g => g.Age >= g.Go + (g.Burn ? CardBurn.Seconds : LeaveSeconds));
        }

        private CardPose HeldPose()
        {
            var held = HeldIndex();
            if (!held.HasValue) return null;
            return motion.TryGetValue(state.Hand[held.Value], out var p) ? p : TargetPoses()[held.Value];
        }

        // ------------------------------------------------------------------ playing a card
        private Big[] HpView() { var a = new Big[EnemyCount]; for (var i = 0; i < a.Length; i++) a[i] = E(i).Hp; return a; }
        private Big[] ToView(Big[] domain, Big[] fallback = null)
        {
            if (domain == null) return fallback ?? Array.Empty<Big>();
            var a = new Big[EnemyCount];
            for (var i = 0; i < a.Length; i++) a[i] = view[i] < domain.Length ? domain[view[i]] : 0;
            return a;
        }

        private void DoPlayCard(int cardIdx, int? targetView)
        {
            var oldHp = HpView();
            var oldBlk = new Big[EnemyCount]; for (var i = 0; i < oldBlk.Length; i++) oldBlk[i] = E(i).Block;
            var oldStatus = new List<Big[]>(); for (var i = 0; i < EnemyCount; i++) oldStatus.Add(CombatLog.Snapshot(E(i)));
            var oldSets = StatusesNow(); var oldHero = CopyOf(state.HeroStatuses); var oldMana = state.Mana; var oldMulti = state.MultiNow;
            var oldBlock = state.Block; var oldLife = state.Hp; var oldDex = state.DexterityNow; var oldAttack = state.AttackBonusNow;
            var signs = fx.Count + combatFx.Count + banners.Active.Count; var held = state.Hand.ToList();
            var played = cardIdx >= 0 && cardIdx < state.Hand.Count ? state.Hand[cardIdx] : null;
            var isAttack = played != null && ReadyDamage(played) > 0;
            var ready = played != null ? Ready(played, targetView) : 0u; var face = isAttack ? ReadyDamage(played) + state.CardBonuses(played).Item1 : (Big)0;   // what it says now, to see how much it has grown
            play.Cancel();
            CardPose playedPose = null;
            if (played != null) motion.TryGetValue(played, out playedPose);
            var bonuses = played != null ? Bonuses(played) : (Big.Zero, Big.Zero);
            var cost = played != null ? Num.Min(state.Mana, state.CardCost(played)) : 0;     // power telemetry: mana paid (the Moneda de Sangre pays the rest with life)
            var names = new List<string>(); var before = new List<EnemyState>();
            var planned = new List<EnemyIntent>();
            for (var i = 0; i < EnemyCount; i++) { names.Add(E(i).Definition.Name); before.Add(E(i)); planned.Add(E(i).Intent); }

            var result = state.Play(cardIdx, Domain(targetView));
            if (!result.Success) { ShowError(result.Message); return; }
            feedbackTime = 0f;
            hoveredCard = null; hurry = false;
            Sound.PlayCardPlay();
            StepBack();   // the golden card that was still going on makes room
            if (played != null) { motion.Remove(played); deals.Remove(played); }
            MoveChangedCards();   // Baño de Oro, Comodín, Identidad Falsa, Forjar: the new card takes the place of the old one
            SwapPolymorphed(oldHp, oldBlk, oldSets, before);
            var blockGained = state.Block - oldBlock;
            Game.Track(p => p.CardPlayed(played, cost, result, blockGained));
            var action = isAttack ? "attack" : blockGained > 0 ? "guard" : "cast";
            // a cast that hits (a spell, a fused power's attack part): its bolt leaves her hand on the cast's release and lands later
            var struck = false; var afflicted = new bool[EnemyCount];   // afflicted: the card gave it a status (Veneno, Débil, an element…)
            for (var i = 0; i < Math.Min(oldHp.Length, EnemyCount); i++)
            {
                afflicted[i] = i < oldSets.Length && Gained(oldSets[i], E(i).Statuses);
                struck |= E(i).Hp < oldHp[i] || i < oldBlk.Length && E(i).Block < oldBlk[i] || afflicted[i];
            }
            var spell = !isAttack && action == "cast" && struck && heroFx != null;
            var spellAt = spell ? heroFx.CastSeconds + SpellFlight : 0f;
            PlanCasts(result, action); PlanDraws(result);
            if (result.Combo && playerRect.HasValue)
                fx.AddText(playerRect.Value.CenterX, playerRect.Value.Y + 8, result.ComboTimes > 1 ? "¡COMBO ×" + result.ComboTimes + "!" : "¡COMBO!", new Rgba(90, 235, 180), result.ComboTimes > 1 ? 1.5f : 1.1f);
            if (result.Combo && result.ComboTimes > 1) powerBar.Flash("r_sombra_gemela");
            foreach (var (flag, label, color) in new[] { (result.Singular, "¡SINGULAR!", new Rgba(185, 140, 255)), (result.Void, "¡VACÍO!", new Rgba(90, 170, 255)),
                (result.Spoil, "¡DESPOJO!", new Rgba(240, 150, 60)), (result.Reaction, "¡REACCIÓN!", new Rgba(255, 130, 205)) })
                if (flag && playerRect.HasValue) fx.AddText(playerRect.Value.CenterX, playerRect.Value.Y + 8, label, color, 1.1f);
            var reacted = result.Casts > 1 ? null : AnnounceReactions(isAttack ? ReactionDelay : spell ? spellAt : 0.1f);
            var landsAt = isAttack && heroFx != null ? heroSheets.StrikeSeconds : spell ? spellAt : 0.1f;
            ShowExpansionPlay(result, landsAt); ShowUnique(landsAt, landsAt); ShowInstant(result, planned, landsAt);
            if (played != null)
            {
                var viewResult = ViewResult(result);
                log.Add(CombatLog.HeroEntry(Game, state.Turn, played, viewResult, names, before, blockGained, state.Reactions, oldStatus, targetView, state.Hero.Name));
            }
            if (played != null && played.Kind == CardKind.Power)
            {
                // a power on herself: a rune circle at her feet, a column of light and its name over her
                var fused = played.TurnPart != null;
                combatFx.Sigil(HeroFeet, 0.08f, fused ? CombatFx.Fusion : CombatFx.Violet);
                HeroRow("Poder: " + played.Name, fused ? FusionText : PowerInk, 0.3f, "ritual");
            }

            TellMade(state.MadeCards, 0.3f, CastFrom);
            TellHerself(oldLife, oldDex, oldAttack);
            if (result.Casts > 1 && played != null)
            {
                if (fx.Count + combatFx.Count + banners.Active.Count == signs && !struck && !Gained(oldHero, state.HeroStatuses) && !result.CastDrawn.Any(n => n > 0)
                    && !result.CastPlayerBlock.Any(b => b != oldBlock) && !result.CastMana.Any(m => m > oldMana - cost)) TellQuiet(played);
                TellFetched(result, held);
                var start = playedPose != null ? new CardPose(playedPose.X, playedPose.Y, playedPose.Scale, playedPose.Angle) : new CardPose(640f, 600f, 1f, 0f);
                sequence = new Sequence { Card = played, Dmg = bonuses.Item1, Blk = bonuses.Item2, Result = result, Attack = isAttack, Action = action, Start = start, PrevBlock = oldBlock, PrevHp = (Big[])oldHp.Clone(),
                    PrevStatuses = oldSets, PrevHero = oldHero, Face = face, Ready = ready, At = castAt.ToList(), Blows = state.SideBlows.ToList(), Reactions = state.Reactions.ToList() };
                castEnemies = new List<(Big, Big)>(); for (var i = 0; i < oldHp.Length; i++) castEnemies.Add((oldHp[i], oldBlk[i]));
                shownPlayerBlock = oldBlock;
                // statuses and mana also wait for their cast (a golden Tormenta de Veneno: 5, then 10)
                shownStatuses = oldSets; shownHeroStatuses = oldHero; shownMana = Big.Positive(oldMana - cost); shownMulti = oldMulti;
                UpdateHeldLoss(0f);
                return;
            }
            if (played != null && playedPose != null)
                ShowPlayed(played, playedPose, bonuses.Item1, bonuses.Item2);
            PlayHeroAction(action);
            var manaGained = state.Mana - Big.Positive(oldMana - cost);
            if (manaGained > 0) fx.AddText(ManaCx + 14, ManaCy - ManaR - 14, "+" + manaGained + " maná", ArcaneText, 1.2f, 0.15f);
            if (result.CastDrawn.Count > 0 && result.CastDrawn[0] > 0) fx.AddText(DrawX + 30, DrawY - 12, "+" + result.CastDrawn[0] + (result.CastDrawn[0] == 1 ? " carta" : " cartas"), HeldInk, 1.1f, DrawAfterCast);
            var delay = heroAction == "attack" && heroFx != null ? heroSheets.StrikeSeconds : spell ? spellAt : 0f;
            TellReactions(reacted, oldHp, oldSets, delay, out var own, out var lastAt);
            // what something else threw (a Daga Oculta that came out, a relic, Rapiña) is not the card's own blow
            for (var i = 0; i < own.Length; i++) foreach (var b in state.SideBlows) if (b.EnemyId == E(i).Id) own[i] = Big.Positive(own[i] - b.Lost);
            var ownBlow = own.Any(o => o > 0) || lastAt.Any(t => t > delay); var thrownAt = ownBlow ? delay + 0.2f : delay;
            TellBlows(state.SideBlows, thrownAt, ViewOfId, played);
            foreach (var (b, _) in heldBlock) blockGained -= b;   // what the reactions give comes with them
            if (blockGained > 0 && playerRect.HasValue)
            {
                fx.AddBlockFlash(playerRect.Value, blockGained, heroFx == null);
                combatFx.Shield(HeroFront, 0.06f, CombatFx.ShieldMode.Gain, MightOfBlock(played, ready, blockGained));   // the block is hers: a shield rises in front of her
                Sound.PlayBlock();
            }
            for (var i = 0; i < Math.Min(oldHp.Length, EnemyCount); i++)
            {
                var dmg = own[i];
                if (dmg > 0 && i < enemyRects.Count)
                { HeroStrike(enemyRects[i], delay, isAttack, false, MightOfBlow(played, ready, face, dmg)); Hold(E(i).Id, dmg, delay); EnemyHit(i, dmg, !E(i).Alive && lastAt[i] <= delay && !state.SideBlows.Any(b => b.Killed && b.EnemyId == E(i).Id), E(i).MaxHp, true, delay, true, null, OpenedBy(result, view[i]) > 0); }
                else if (dmg <= 0 && lastAt[i] > delay && i < enemyRects.Count) HeroStrike(enemyRects[i], delay, isAttack, false);   // it only brought the reaction
                else if ((isAttack || spell) && i < oldBlk.Length && E(i).Block < oldBlk[i])   // its block took it all
                {
                    if (i < enemyRects.Count) HeroStrike(enemyRects[i], delay, isAttack, true);
                    cues.Add(CombatCue.EnemyGuard, delay);
                }
                else if (spell && afflicted[i] && i < enemyRects.Count && !state.SideBlows.Any(b => b.EnemyId == E(i).Id)) HeroStrike(enemyRects[i], delay, false, false);   // a curse she throws
            }
            AnnounceStatusGains(oldSets, StatusesNow(), delay, lastAt);
            AnnounceHeroGains(oldHero, state.HeroStatuses, delay);
            UpdateHeldLoss(0f);
            TellFetched(result, held); if (fx.Count + combatFx.Count + banners.Active.Count == signs) TellQuiet(played);
        }

        /// <summary>What a card costs or gives the hero herself besides statuses, block and mana: the life she pays or gets back, Destreza and Ataque.</summary>
        private void TellHerself(Big oldLife, Big oldDex, Big oldAttack)
        {
            if (!playerRect.HasValue) return;
            const float at = 0.12f;
            if (state.PaidLife > 0)
            {
                fx.AddHitFlash(playerRect.Value, state.PaidLife, NumberStep / 2f, at, false, true); HeroRow("Pagas " + state.PaidLife + " de vida", SelfCostInk, at, "fury");
                cues.Add(CombatCue.SelfWound, at); combatFx.Rise(HeroArea, at, CombatFx.Blood, true);
            }
            var gained = Num.Max(state.Mended, state.Hp - oldLife);   // Intercambio Astral moves it without healing
            if (gained > 0) { fx.AddGain(playerRect.Value, gained, HealText, "heal", null, at + 0.1f); combatFx.Rise(HeroArea, at + 0.1f, CombatFx.Toxic); }
            var dex = state.DexterityNow - oldDex; var attack = state.AttackBonusNow - oldAttack;
            if (dex > 0) HeroRow("+" + dex + " Destreza", StrengthText, at + 0.1f, "block");
            if (attack > 0) HeroRow("+" + attack + " Ataque", StrengthText, at + 0.1f, "damage");
            if (dex > 0 || attack > 0) { cues.Add(CombatCue.Buff, at + 0.1f); combatFx.Rise(HeroArea, at + 0.1f, CombatFx.Gold); }
        }

        /// <summary>Cards that came to her hand by another way than the plain draw (Rebuscar, Juego de Manos): how many.</summary>
        private void TellFetched(PlayResult result, List<CardDefinition> held)
        {
            var told = 0; foreach (var n in result.CastDrawn) told += n;
            var came = state.Hand.Count(c => !held.Contains(c)) - told - state.MadeCards.Count(m => m.Pile == "hand");
            if (came > 0 && told == 0 && state.Hand.Count >= held.Count) fx.AddText(DrawX + 30, DrawY - 12, "+" + came + (came == 1 ? " carta" : " cartas"), HeldInk, 1.1f, DrawAfterCast);
        }

        /// <summary>A card whose effect moves nothing on the screen (it changes a rule, waits for something or found nothing to work on) says so
        /// itself: its name and what it does, and a light round her.</summary>
        private void TellQuiet(CardDefinition played)
        {
            if (played == null) return;
            var texts = Game.Data.Card(played)?.Texts ?? Array.Empty<string>();
            var said = string.Join(". ", texts.Where(t => !string.IsNullOrEmpty(t) && t.Contains(' ')).Select(t => char.ToUpperInvariant(t[0]) + t.Substring(1).TrimEnd('.')));
            banners.Add(played.IsAttack ? "damage" : "ritual", played.Name, said, 0.1f, 1.6f);
            combatFx.Rise(HeroArea, 0.1f, CombatFx.Violet); cues.Add(CombatCue.Buff, 0.1f);
        }

        // ------------------------------------------------------------------ statuses a card adds
        private static StatusSet CopyOf(StatusSet set) { var copy = new StatusSet(); copy.CopyFrom(set); return copy; }
        /// <summary>Whether any status of <paramref name="after"/> is higher than in <paramref name="before"/>.</summary>
        private static bool Gained(StatusSet before, StatusSet after)
        {
            if (after == null) return false;
            foreach (var kind in after.Active) if (after[kind] > (before != null ? before[kind] : 0)) return true;
            return false;
        }
        /// <summary>Copies of every shown enemy's statuses (display order).</summary>
        private StatusSet[] StatusesNow() { var a = new StatusSet[EnemyCount]; for (var i = 0; i < a.Length; i++) a[i] = CopyOf(E(i).Statuses); return a; }
        /// <summary>A cast's per-enemy statuses (engine order) in display order.</summary>
        private StatusSet[] StatusView(StatusSet[] domain)
        {
            var a = new StatusSet[EnemyCount];
            for (var i = 0; i < a.Length; i++) a[i] = domain != null && view[i] < domain.Length ? domain[view[i]] : CopyOf(E(i).Statuses);
            return a;
        }

        private static Rgba StatusInk(Glossary g, StatusKind kind)
        {
            switch (kind)
            {
                case StatusKind.Poison: return Toxic;
                case StatusKind.Fire: return g.FireInk;
                case StatusKind.Water: return g.WaterInk;
                case StatusKind.Earth: return g.EarthInk;
                case StatusKind.Air: return g.AirInk;
                default: return DebuffText;
            }
        }

        /// <summary>
        /// "+5 Veneno" over every enemy a card (or one cast of a golden card) gave a status or an element, under the damage
        /// number. Enemy buffs (Vigilancia, Cólera…) and Congelado (the reaction show says it) have their own labels.
        /// </summary>
        private void AnnounceStatusGains(StatusSet[] before, StatusSet[] after, float delay, float[] lastAt = null)
        {
            if (after == null) return;
            var g = Game.Data.Glossary;
            for (var i = 0; i < after.Length && i < enemyRects.Count && i < EnemyCount; i++)
            {
                var now = after[i]; if (now == null) continue;
                var was = before != null && i < before.Length ? before[i] : null;
                var rect = enemyRects[i]; var row = 0; var poisoned = false;
                var might = 0f;
                foreach (var kind in now.Active)
                {
                    var gain = now[kind] - (was != null ? was[kind] : 0);
                    if (gain > 0 && kind != StatusKind.Frozen) might = Math.Max(might, MightOf("status:" + kind, gain, 0, 3));
                    if (gain > 0 && kind == StatusKind.Frozen && !state.Reactions.Any(r => r.EnemyId == E(i).Id))   // frozen by a power, with no reaction to show it
                    {
                        var iceAt = (lastAt != null ? lastAt[i] : delay) + 0.1f; combatFx.Impact(Mid(rect), iceAt, CombatFx.Cyan);
                        EnemyRow(E(i), rect, "¡Congelado!", g.IceInk, iceAt, "frozen"); cues.Add(CombatCue.Reaction, iceAt); row++;
                    }
                    if (gain <= 0 || kind == StatusKind.Frozen) continue;
                    var name = g.StatusName.TryGetValue(kind, out var n) ? n : kind.ToString();
                    if (g.IsBuffStatus(name)) continue;
                    EnemyRow(E(i), rect, "+" + gain + " " + name, StatusInk(g, kind), (lastAt != null ? lastAt[i] : delay) + 0.08f * row, g.StatusIconOf(name));
                    poisoned |= kind == StatusKind.Poison; row++;
                }
                if (row > 0) combatFx.Rise(rect, (lastAt != null ? lastAt[i] : delay) + 0.04f, poisoned ? CombatFx.Toxic : CombatFx.Curse, true, might);   // it is weakened: arrows sink round it
            }
        }

        /// <summary>"+1 Fuerza" over the hero for what a card (or one cast) gave her.</summary>
        private void AnnounceHeroGains(StatusSet before, StatusSet after, float delay)
        {
            if (after == null || !playerRect.HasValue) return;
            var g = Game.Data.Glossary; var row = 0; bool buffed = false, cursed = false; var might = 0f;
            foreach (var kind in after.Active)
            {
                var gain = after[kind] - (before != null ? before[kind] : 0);
                if (gain <= 0) continue;
                might = Math.Max(might, MightOf("hero:" + kind, gain, 0, 2));
                var name = g.StatusName.TryGetValue(kind, out var n) ? n : kind.ToString();
                var buff = g.IsBuffStatus(name);
                HeroRow("+" + gain + " " + name, buff ? StrengthText : DebuffText, delay + 0.08f * row, g.StatusIconOf(name, buff));
                buffed |= buff; cursed |= !buff; row++;
            }
            if (buffed) { cues.Add(CombatCue.Buff, delay + 0.05f); combatFx.Rise(HeroArea, delay + 0.05f, CombatFx.Gold, false, might); }   // she grows stronger: arrows rise round her
            if (cursed) combatFx.Rise(HeroArea, delay + 0.05f, CombatFx.Curse, true);
        }

        private static readonly Rgba ThornText = new Rgba(255, 150, 110), ParryText = new Rgba(120, 240, 220), StrengthText = new Rgba(255, 190, 90),
            BleedText = new Rgba(235, 70, 80), VanishText = new Rgba(200, 170, 255), FrostText = new Rgba(150, 215, 255), ClockText = new Rgba(235, 205, 120), EmberText = new Rgba(255, 150, 60);

        /// <summary>Ansia de Sangre since the last card or end of turn: "+N Fuerza" over each thirsty enemy.</summary>
        private void ShowThirst(float delay)
        {
            foreach (var (id, strength) in state.ThirstFeeds)
            {
                EnemyRow(id, "+" + strength + " Fuerza (Ansia)", BleedText, delay, "strength");
                log.Effect(state.Turn, "strength", NameOfEnemy(id) + " gana " + strength + " de Fuerza", new[] { "Ansia de Sangre: has perdido vida este turno." }, null);
            }
        }

        private IRect? RectOfEnemy(string id)
        {
            for (var i = 0; i < EnemyCount && i < enemyRects.Count; i++) if (E(i).Id == id) return enemyRects[i];
            return null;
        }
        /// <summary>It dodges the first blow of each turn (Escurridizo): what it did was not to parry.</summary>
        private bool Slips(string id) { foreach (var e in state.Enemies) if (e.Id == id) foreach (var s in EnemyCatalog.Profile(e.Definition.Ai)?.StartStatuses ?? Array.Empty<StatusAmount>()) if (s.Kind == StatusKind.Slippery) return true; return false; }
        private string NameOfEnemy(string id) { foreach (var e in state.Enemies) if (e.Id == id) return e.Definition.Name; return ""; }

        /// <summary>Floating label, history title and icon of each kind of non-attack hit on the hero.</summary>
        private static (string label, string title, string icon) HeroHitText(string kind)
        {
            switch (kind)
            {
                case "thorns": return ("Pinchos", "Pinchos de ", "damage");
                case "reflect": return ("¡Reflejo!", "Reflejo de ", "void");
                case "bleed": return ("Sangrado", "Sangrado", "fury");
                case "beat": return ("¡Late!", "Latido de ", "heal");
                case "splinters": return ("¡Astillas!", "Astillas de ", "damage");
                case "tax": return ("Impuestos sin pagar", "Impuestos de ", "debt");
                default: return ("¡Réplica!", "Réplica de ", "damage");
            }
        }

        /// <summary>
        /// Pinchos / Réplica / Reflejo / Sangrado hits on the hero, Desvío, Vigilancia, cut heads, Ansia de Sangre and death
        /// effects (returned cards, Carroña, Rencor, vanished Ilusiones) of a card.
        /// </summary>
        private void ShowExpansionPlay(PlayResult result, float delay)
        {
            var hitDelay = delay + 0.25f; Big lostTotal = 0; var k = 0;
            var blows = new List<Blow>();
            foreach (var (id, lost, kind) in result.HeroHits)
            {
                var source = kind == "bleed" ? null : RectOfEnemy(id);   // Pinchos, Réplica, Reflejo come back from the enemy
                if (lost > 0 || kind != "bleed") blows.Add(new Blow(hitDelay + 0.07f * blows.Count, lost, source.HasValue ? Mid(source.Value) : ((float, float)?)null));
                var (label, title, icon) = HeroHitText(kind);
                if (playerRect.HasValue)
                {
                    var pr = playerRect.Value;
                    HeroRow(label + (lost > 0 ? " −" + lost : ": lo para tu escudo"), kind == "bleed" ? BleedText : ThornText, hitDelay, icon);
                    if (lost > 0) fx.AddHitFlash(pr, lost, (k - (result.HeroHits.Count - 1) / 2f) * NumberStep, hitDelay, false, true);
                }
                log.Effect(state.Turn, icon, kind == "bleed" ? title : title + NameOfEnemy(id), new[] { lost > 0 ? "Pierdes " + lost + " de vida." : kind == "bleed" ? "No pierdes vida." : "Tu escudo lo para." }, null);
                lostTotal += lost; k++;
            }
            if (lostTotal > 0) HurtHero(hitDelay, state.Hp <= 0);
            HeroBlows(blows, false);
            foreach (var pair in result.HeadsCut)
            {
                var rect = RectOfEnemy(pair.Key);
                if (rect.HasValue) fx.AddText(rect.Value.CenterX, rect.Value.Y + 14, pair.Value > 1 ? "¡" + pair.Value + " cabezas cortadas!" : "¡Cabeza cortada!", StrengthText, 1.3f, delay);
                log.Effect(state.Turn, "attack_3", "Le cortas " + (pair.Value > 1 ? pair.Value + " cabezas" : "una cabeza") + " a " + NameOfEnemy(pair.Key),
                    new[] { "Un golpe de " + Floor2Rules.HeadCut + " o más le corta una cabeza: muerde una vez menos." }, null);
            }
            ShowThirst(delay + 0.3f);
            foreach (var pair in result.Parried)
            {
                var rect = RectOfEnemy(pair.Key);
                if (rect.HasValue) fx.AddText(rect.Value.CenterX, rect.Value.Y + 14, Slips(pair.Key) ? "¡Lo esquiva!" : pair.Value > 1 ? "¡Desvío x" + pair.Value + "!" : "¡Desvío!", ParryText, 1.2f, delay);
            }
            foreach (var id in result.VigilGains)
            {
                EnemyRow(id, "+1 Fuerza (Vigilancia)", StrengthText, delay + 0.2f, "strength");
                log.Effect(state.Turn, "combo", NameOfEnemy(id) + " gana 1 de Fuerza", new[] { "Vigilancia: castiga jugar muchas cartas en un turno." }, null);
            }
            foreach (var pair in result.RageGains)
            {
                EnemyRow(pair.Key, "+" + pair.Value + " Fuerza (Cólera)", StrengthText, delay + 0.2f, "strength");
                log.Effect(state.Turn, "fury", NameOfEnemy(pair.Key) + " gana " + pair.Value + " de Fuerza",
                    new[] { "Cólera: cada golpe que le quita vida lo enfurece hasta el final de su siguiente acción." }, null);
            }
            ShowForgePlay(result, delay);
            ShowVarietyPlay(result, delay);
            ShowHordePlay(result, delay);
            ShowDeathEvents(delay + 0.4f);
        }

        /// <summary>Floor 4 after a card: weapons worn or broken, rebirths, Costra, Presión and the Ascuas of Piel Ardiente.</summary>
        private void ShowForgePlay(PlayResult result, float delay)
        {
            foreach (var pair in result.WeaponWorn)
            {
                var broken = false; foreach (var e in state.Enemies) broken |= e.Id == pair.Key && e.Statuses[StatusKind.Weapon] <= 0;
                var rect = RectOfEnemy(pair.Key);
                if (rect.HasValue) fx.AddText(rect.Value.CenterX, rect.Value.Y + 14, broken ? "¡Arma rota!" : "−" + pair.Value + " Arma", broken ? ParryText : StrengthText, broken ? 1.6f : 1.1f, delay + 0.1f);
                if (broken) log.Effect(state.Turn, "attack_3", "Rompes el arma de " + NameOfEnemy(pair.Key), new[] { "Su próximo ataque será con los puños." }, null);
            }
            foreach (var id in result.Reborn)
            {
                var rect = RectOfEnemy(id);
                if (rect.HasValue)
                {
                    fx.AddText(rect.Value.CenterX, rect.Value.Y + 14, "¡Renace!", EmberText, 1.8f, delay + 0.2f);
                    combatFx.Rise(rect.Value, delay + 0.2f, CombatFx.Ember);
                }
                log.Effect(state.Turn, "ritual", NameOfEnemy(id) + " renace", new[] { "Rescoldo: vuelve con el 40 % de su vida. En su turno se levantará de sus cenizas." }, null);
            }
            foreach (var pair in result.CrustGains)
            {
                EnemyRow(pair.Key, "+" + pair.Value + " escudo (Costra)", ClockText, delay + 0.2f, "block");
                log.Effect(state.Turn, "earth", NameOfEnemy(pair.Key) + " gana " + pair.Value + " de escudo", new[] { "Costra: has repetido una carta este turno." }, null);
            }
            foreach (var id in result.PressureLost)
            {
                EnemyRow(id, "−1 Presión", ParryText, delay + 0.2f);
            }
            if (result.EmbersGained > 0) ShowEmbersGained(result.EmbersGained, delay + 0.3f, "Piel Ardiente: tocarlo quema.");
        }

        /// <summary>The variety enemies after a card: the block the doll copied, the Strength of a forbidden card and the snowball that came apart.</summary>
        private void ShowVarietyPlay(PlayResult result, float delay)
        {
            foreach (var pair in result.VoodooGains)
            {
                EnemyRow(pair.Key, "+" + pair.Value + " escudo (Vudú)", VanishText, delay + 0.2f, "shared_pain");
                log.Effect(state.Turn, "shared_pain", NameOfEnemy(pair.Key) + " gana " + pair.Value + " de escudo", new[] { "Vudú: copia parte del escudo que te dan tus cartas." }, null);
            }
            foreach (var pair in result.BanGains)
            {
                EnemyRow(pair.Key, "+" + pair.Value + " Fuerza (Veto)", StrengthText, delay + 0.2f, "seal");
                log.Effect(state.Turn, "seal", NameOfEnemy(pair.Key) + " gana " + pair.Value + " de Fuerza", new[] { "Veto: has jugado una carta de las que te prohibió. La gastará en su próxima acción." }, null);
            }
            foreach (var id in result.BallsBroken)
            {
                var rect = RectOfEnemy(id);
                if (rect.HasValue) { fx.AddText(rect.Value.CenterX, rect.Value.Y + 14, "¡Bola deshecha!", ParryText, 1.6f, delay + 0.1f); combatFx.Impact(Mid(rect.Value), delay + 0.1f, CombatFx.Ward); }
                log.Effect(state.Turn, "frozen", "Le deshaces la bola a " + NameOfEnemy(id), new[] { "Le has quitado un cuarto de su vida en un turno: tiene que empezar otra." }, null);
            }
        }

        /// <summary>The horde after a card: every status that moved, the life the sap gave back, the hourglass that turned over, the cards let go or
        /// kept, the gold it charged and the blows that found nobody.</summary>
        private void ShowHordePlay(PlayResult result, float delay)
        {
            var g = Game.Data.Glossary;
            foreach (var (id, kind, change) in result.Ticks)
            {
                var name = g.StatusName.TryGetValue(kind, out var n) ? n : kind.ToString(); var good = kind == StatusKind.Beat ? change > 0 : kind == StatusKind.Countdown || kind == StatusKind.Boil ? change > 0 == (kind == StatusKind.Countdown) : change < 0 && kind != StatusKind.Sand;
                EnemyRow(id, (change > 0 ? "+" : "−") + (change > 0 ? change : -change) + " " + name, good ? ParryText : StrengthText, delay + 0.15f, g.StatusIconOf(name, true));
            }
            foreach (var pair in result.SapHeals)
            {
                EnemyRow(pair.Key, "+" + pair.Value + " de vida (Savia)", HealText, delay + 0.2f, "clover");
                log.Effect(state.Turn, "clover", NameOfEnemy(pair.Key) + " se cura " + pair.Value, new[] { "Savia: has jugado una Habilidad." }, null);
            }
            foreach (var pair in result.Fed)
            {
                EnemyRow(pair.Key, "+" + pair.Value + " de vida (Gula)", HealText, delay + 0.2f, "heal");
                log.Effect(state.Turn, "heal", NameOfEnemy(pair.Key) + " se cura " + pair.Value, new[] { "Gula: has jugado una carta sin pagar maná." }, null);
            }
            foreach (var pair in result.Envied)
            {
                EnemyRow(pair.Key, "+" + pair.Value + " escudo (Envidia)", ClockText, delay + 0.2f, "block");
                log.Effect(state.Turn, "block", NameOfEnemy(pair.Key) + " gana " + pair.Value + " de escudo", new[] { "Envidia: has jugado una carta cara." }, null);
            }
            foreach (var id in result.Turned)
            {
                var rect = RectOfEnemy(id);
                if (rect.HasValue) { fx.AddText(rect.Value.CenterX, rect.Value.Y + 14, "¡Se da la vuelta!", StrengthText, 1.6f, delay + 0.15f); combatFx.Rise(rect.Value, delay + 0.15f, CombatFx.Gold); }
                log.Effect(state.Turn, "hourglass", NameOfEnemy(id) + " se da la vuelta", new[] { "Se le han acabado los Granos: gana Fuerza, se cura y vuelve a empezar." }, null);
            }
            foreach (var pair in result.Released)
            {
                var rect = RectOfEnemy(pair.Key);
                if (rect.HasValue) { fx.AddText(rect.Value.CenterX, rect.Value.Y + 14, "¡Suelta tus cartas!", ParryText, 1.8f, delay + 0.15f); combatFx.Impact(Mid(rect.Value), delay + 0.15f, CombatFx.Ward); }
                HeroRow("+" + pair.Value + (pair.Value == 1 ? " carta" : " cartas") + " a tu descarte", ParryText, delay + 0.25f, "cards");
                log.Effect(state.Turn, "cards", NameOfEnemy(pair.Key) + " suelta tus cartas", new[] { "Le has hecho mucho daño en un turno. Están en tu descarte." }, null);
            }
            foreach (var pair in result.Gulped)
            {
                EnemyRow(pair.Key, "Se queda " + pair.Value, HeldInk, delay + 0.2f, "hoard");
                log.Effect(state.Turn, "hoard", NameOfEnemy(pair.Key) + " se queda " + pair.Value, new[] { "Gelatina: es la primera carta de tu turno. La recuperas al matarlo." }, null);
            }
            foreach (var pair in result.Prizes)
            {
                var rect = RectOfEnemy(pair.Key); if (rect.HasValue) { fx.AddText(rect.Value.CenterX, rect.Value.Y + 14, "¡PREMIO!", GoldText, 1.8f, delay + 0.1f); combatFx.Rise(rect.Value, delay + 0.1f, CombatFx.Gold); }
                HeroRow("+" + pair.Value + " de oro", GoldText, delay + 0.25f, "coin"); log.Effect(state.Turn, "coin", NameOfEnemy(pair.Key) + " canta premio", new[] { "Has jugado cartas del mismo tipo seguidas: suelta " + pair.Value + " de oro y queda Aturdida. La próxima vez pedirá una más." }, null);
            }
            foreach (var pair in result.Taxed)
            {
                HeroRow("−" + pair.Value + " de oro (Impuestos)", GoldText, delay + 0.2f, "debt");
                log.Effect(state.Turn, "debt", "Pagas " + pair.Value + " de oro", new[] { "Impuestos de " + NameOfEnemy(pair.Key) + ". Si lo matas, los recuperas." }, null);
            }
            foreach (var id in result.Underground)
            {
                var rect = RectOfEnemy(id);
                if (rect.HasValue) fx.AddText(rect.Value.CenterX, rect.Value.Y + 14, "¡Está Bajo Tierra!", ParryText, 1.4f, delay);
            }
        }

        /// <summary>The horde in its own turn: the toll, the wishes, the light that dazzles and the run it gathers or loses.</summary>
        private void AnnounceHorde(EnemyAction action, float at, (float x, float y)? from)
        {
            var id = action.Index >= 0 && action.Index < state.Enemies.Count ? state.Enemies[action.Index].Id : null;
            if (action.TollPaid > 0) { HeroRow("−" + action.TollPaid + " de oro (Peaje)", GoldText, at, "coin"); if (from.HasValue) combatFx.Bolt(HeroChest, from.Value, at, 0.26f, CombatFx.Gold); }
            if (action.GiftStrength > 0) HeroRow("+" + action.GiftStrength + " de Fuerza", StrengthText, at + 0.1f, "strength");
            if (action.GiftHeal > 0 && playerRect.HasValue) { fx.AddGain(playerRect.Value, action.GiftHeal, HealText, "heal", null, at + 0.1f); combatFx.Rise(HeroArea, at + 0.1f, CombatFx.Toxic); }
            if (action.GiftGold > 0) HeroRow("+" + action.GiftGold + " de oro", GoldText, at + 0.1f, "coin");
            if (action.Spat > 0) HeroRow("+" + action.Spat + (action.Spat == 1 ? " carta" : " cartas") + " a tu descarte", ParryText, at + 0.1f, "cards");
            if (action.Dazzled) HeroRow("¡Deslumbrado!", DebuffText, at + 0.2f, "dawn");
            if (id == null) return;
            if (action.SpiteStrength > 0) EnemyRow(id, "¡Despecho!", StrengthText, at, "fury");
            if (action.QuirkStrength > 0) EnemyRow(id, "¡Número par!", StrengthText, at, "rule");
            if (action.PryBlock > 0) EnemyRow(id, "+" + action.PryBlock + " escudo (Fisgoneo)", ClockText, at, "cards");
            if (action.RiddleStrength > 0) EnemyRow(id, "¡Sin respuesta!", StrengthText, at, "unknown");
            if (action.Eaten > 0) EnemyRow(id, "Se come " + action.Eaten + (action.Eaten == 1 ? " estado" : " estados"), StrengthText, at, "void");
            if (action.InertiaLost) EnemyRow(id, "¡Lo has frenado!", ParryText, at + 0.2f, "combo");
        }

        private void ShowEmbersGained(Big amount, float at, string why)
        {
            HeroRow("+" + amount + (amount == 1 ? " Ascua" : " Ascuas"), EmberText, at, "fire");
            log.Effect(state.Turn, "fire", "Te quedan " + amount + (amount == 1 ? " Ascua más" : " Ascuas más"), new[] { why }, null);
        }

        private void ShowDeathEvents(float delay)
        {
            Big grudgeLost = 0; var g = 0;
            foreach (var ev in state.DeathEvents)
            {
                if (ev.Dispelled)
                {
                    var rect = RectOfEnemy(ev.EnemyId);
                    if (rect.HasValue) fx.AddText(rect.Value.CenterX, rect.Value.Y + 14, "¡Se desvanece!", VanishText, 1.2f, delay);
                }
                if (ev.GrudgeDamage > 0)
                {
                    if (playerRect.HasValue)
                    {
                        var pr = playerRect.Value;
                        HeroRow("¡Rencor!" + (ev.GrudgeLost > 0 ? " −" + ev.GrudgeLost : ""), ThornText, delay, "lethal");
                        if (ev.GrudgeLost > 0) fx.AddHitFlash(pr, ev.GrudgeLost, g * 18, delay, false, true);
                    }
                    log.Effect(state.Turn, "lethal", "Rencor de " + NameOfEnemy(ev.EnemyId), new[] { ev.GrudgeLost > 0 ? "Al morir te hace " + ev.GrudgeDamage + ": pierdes " + ev.GrudgeLost + " de vida." : "Al morir te hace " + ev.GrudgeDamage + ": tu escudo lo para." }, null);
                    grudgeLost += ev.GrudgeLost; g++;
                }
                if (ev.GoldReturned > 0)
                {
                    HeroRow("+" + ev.GoldReturned + " de oro", GoldText, delay, "coin");
                    log.Effect(state.Turn, "coin", "Recuperas " + ev.GoldReturned + " de oro", new[] { "Era lo que te había robado " + NameOfEnemy(ev.EnemyId) + "." }, null);
                }
                if (ev.EmbersLeft > 0) ShowEmbersGained(ev.EmbersLeft, delay, "La última chispa de " + NameOfEnemy(ev.EnemyId) + ".");
                if (ev.ReturnedCards.Count > 0)
                {
                    fx.AddText(DiscardX + 30, DiscardY - 20, "+" + ev.ReturnedCards.Count + (ev.ReturnedCards.Count == 1 ? " carta" : " cartas"), HealText, 1.2f, delay);
                    log.Effect(state.Turn, "cards", "Recuperas " + string.Join(", ", ev.ReturnedCards), new[] { "Vuelven a tu descarte desde el buche de " + NameOfEnemy(ev.EnemyId) + "." }, null);
                }
                foreach (var (friend, strength) in ev.Mourners)
                {
                    EnemyRow(friend, "+" + strength + " Fuerza (Mártir)", StrengthText, delay, "banner");
                    log.Effect(state.Turn, "banner", NameOfEnemy(friend) + " gana " + strength + " de Fuerza", new[] { "Mártir: pelea por " + NameOfEnemy(ev.EnemyId) + "." }, null);
                }
                foreach (var (feeder, strength, healed) in ev.Carrion)
                {
                    EnemyRow(feeder, "+" + strength + " Fuerza (Carroña)" + (healed > 0 ? " y +" + healed + " de vida" : ""), StrengthText, delay, "strength");
                    log.Effect(state.Turn, "fury", NameOfEnemy(feeder) + " se ceba", new[] { "Carroña: gana " + strength + " de Fuerza y se cura " + healed + "." }, null);
                }
            }
            if (grudgeLost > 0 && heroHurts.Count == 0) HurtHero(delay, state.Hp <= 0);
            if (grudgeLost > 0) HeroBlows(new List<Blow> { new Blow(delay, grudgeLost) }, false);
        }

        /// <summary>HP the hero lost to Rencor in the deaths of the last card or enemy turn.</summary>
        private Big GrudgeLostNow() { Big n = 0; foreach (var ev in state.DeathEvents) n += ev.GrudgeLost; return n; }

        /// <summary>The play's per-cast snapshots in display order (the original's list has no dead enemies from earlier turns).</summary>
        private PlayResult ViewResult(PlayResult result)
        {
            var r = new PlayResult { Success = result.Success, Message = result.Message, Combo = result.Combo, Singular = result.Singular, Void = result.Void, Spoil = result.Spoil,
                Reaction = result.Reaction, Fury = result.Fury, Endure = result.Endure, Casts = result.Casts, ComboTimes = result.ComboTimes };
            r.CastDrawn.AddRange(result.CastDrawn); r.CastPlayerBlock.AddRange(result.CastPlayerBlock);
            foreach (var a in result.CastHits) r.CastHits.Add(ToView(a));
            foreach (var a in result.CastEnemyHp) r.CastEnemyHp.Add(ToView(a));
            foreach (var a in result.CastEnemyBlock) r.CastEnemyBlock.Add(ToView(a));
            return r;
        }

        // ------------------------------------------------------------------ golden replay
        private void PlanDraws(PlayResult result)
        {
            var plan = new List<float>();
            var drawn = result.CastDrawn.Count > 0 ? result.CastDrawn : new List<int> { 0 };
            for (var k = 0; k < drawn.Count; k++)
            {
                var at = result.Casts > 1 ? CastTime(k) + DrawAfterGoldenCast : DrawAfterCast;
                for (var j = 0; j < drawn[k]; j++) plan.Add(at + j * CardDeal.DealStagger);
            }
            dealPlan.Clear(); dealPlan.AddRange(plan);
        }

        /// <summary>When each cast of a golden card starts: the next one waits until the reactions of this one have been seen. Many casts come faster and faster, so that
        /// all of them take about as long as eight.</summary>
        private void PlanCasts(PlayResult result, string action)
        {
            castAt.Clear(); var at = CastIntro; var gap = Math.Max(CastGap, HeroSeconds(action) + 0.04f); var from = 0; gap *= Math.Min(1f, 8f / Math.Max(1, result.Shown));
            for (var k = 0; k < result.Shown; k++)
            {
                castAt.Add(at);
                var to = k < result.CastReactions.Count ? Math.Min(result.CastReactions[k], state.Reactions.Count) : from;
                var most = 0; var each = new Dictionary<string, int>();
                for (var i = from; i < to; i++) { each.TryGetValue(state.Reactions[i].EnemyId, out var n); each[state.Reactions[i].EnemyId] = n + 1; most = Math.Max(most, n + 1); }
                at += Math.Max(gap, most * ReactionStep(most * result.Casts)); from = Math.Max(from, to);
            }
        }

        /// <summary>Seconds between two reactions of one enemy: the more there are, the faster they come.</summary>
        private static float ReactionStep(int total) => Math.Max(0.4f, Math.Min(ReactionShow.Step, 4f / Math.Max(1, total)));

        private float CastTime(int k)
        {
            return castAt.Count == 0 ? CastIntro : castAt[Math.Min(k, castAt.Count - 1)];
        }

        private void AdvanceSequence(float dt)
        {
            for (var i = behind.Count - 1; i >= 0; i--) if (Advance(behind[i], dt)) behind.RemoveAt(i);
            if (sequence == null || !Advance(sequence, dt)) return;
            sequence = null; ForgetCast();
        }

        /// <summary>The bars show again what the rules say.</summary>
        private void ForgetCast() { castEnemies = null; shownPlayerBlock = null; shownStatuses = null; shownHeroStatuses = null; shownMana = null; shownMulti = null; if (heldLoss.Count == 0) shownEnemies = null; }

        /// <summary>One frame of a golden card's replay; true when it is over.</summary>
        private bool Advance(Sequence seq, float dt)
        {
            seq.T += dt * seq.Rate;
            seq.Pulse = Math.Max(0f, seq.Pulse - dt * 3f);
            var result = seq.Result;
            while (seq.Fired < result.Shown && seq.T >= seq.TimeOf(seq.Fired)) { FireCast(seq, seq.Fired); seq.Fired++; }
            var outro = seq.Behind ? 0.35f : Math.Max(CastOutro, HeroSeconds(seq.Action) + 0.04f);
            if (seq.T < seq.TimeOf(result.Shown - 1) + outro) return false;
            leaving.Add(new Leaving { Card = seq.Card, Pose = new CardPose(seq.Place.x, seq.Place.y, seq.Size, 0f), Dmg = seq.Dmg, Blk = seq.Blk });
            return true;
        }

        /// <summary>Seconds from a cast of <paramref name="seq"/> to its blow.</summary>
        private float LandsAfter(Sequence seq) => heroFx == null ? 0f : seq.Attack ? heroSheets.StrikeSeconds : seq.Action == "cast" ? heroFx.CastSeconds + SpellFlight : 0f;

        /// <summary>
        /// Another card has been played while a golden one was still being replayed: nobody waits (user, 2026-12-24: «que puedas seleccionar cartas aun
        /// cuando hay animación de otra jugándose, simplemente que se apilen las animaciones»). The old one steps back, small, and its casts go on faster;
        /// what they have yet to take stays on the bars until each one lands.
        /// </summary>
        private void StepBack()
        {
            if (sequence == null) return;
            var seq = sequence; sequence = null; ForgetCast(); seq.Behind = true; seq.Rate = 1.5f; behind.Add(seq);
            for (var i = 0; i < behind.Count; i++) { var back = behind.Count - i; behind[i].Place = (CastStage.x - 60f - 62f * back, CastStage.y - 34f); behind[i].Size = 0.56f; }
            for (var k = seq.Fired; k < seq.Result.Shown; k++)
            {
                var hits = k < seq.Result.CastHits.Count ? ToView(seq.Result.CastHits[k]) : Array.Empty<Big>();
                for (var i = 0; i < hits.Length && i < EnemyCount; i++) Hold(E(i).Id, hits[i], (seq.TimeOf(k) - seq.T) / seq.Rate + LandsAfter(seq));
            }
        }

        /// <summary>The number a shown cast says: the last one stands for all that came after it too.</summary>
        private static int Told(PlayResult result, int k) => k + 1 >= result.Shown ? Math.Max(k + 1, result.Casts) : k + 1;

        private void FireCast(Sequence seq, int k)
        {
            var result = seq.Result; var n = result.Casts; var leads = !seq.Behind;   // only the last card played decides what the bars show
            var (x, y) = seq.Place;
            seq.Pulse = 1f;
            bursts.Burst(x, y, 26 + 14 * Math.Min(k, 8), Gold, (120f, 420f), null, (0.4f, 0.9f), (2f, 5f), ParticleStyle.Square, 2.5f, 0f, 40f);
            bursts.Burst(x, y, 16, Gold2, (250f, 520f), null, (0.2f, 0.4f), (1.5f, 2.5f), ParticleStyle.Spark, 3.0f, 0f, 30f);
            bursts.Burst(x, y, 6, Gold3, (10f, 80f), null, (0.4f, 0.7f), (20f, 34f), ParticleStyle.Glow, 3.0f, 0f, 20f);
            fx.AddText(x, y - 120, "Lanzamiento " + Told(result, k) + "/" + n, new Rgba(255, 214, 90), 0.9f);
            if (k > 0)
            {
                Sound.PlayCardPlay();
                if (playerRect.HasValue) fx.AddText(playerRect.Value.CenterX, playerRect.Value.Y - 34, "¡x" + Told(result, k) + "!", new Rgba(255, 210, 80), 1.0f);
            }
            var block = k < result.CastPlayerBlock.Count ? result.CastPlayerBlock[k] : seq.PrevBlock;
            var gained = block - seq.PrevBlock;
            seq.PrevBlock = block; if (leads) shownPlayerBlock = block;
            var reacted = AnnounceReactions(seq.Attack ? ReactionDelay : 0.1f, k > 0 && k - 1 < result.CastReactions.Count ? result.CastReactions[k - 1] : 0, k < result.CastReactions.Count ? result.CastReactions[k] : int.MaxValue, true, n, seq.Reactions);
            if (leads || heroAction == null) PlayHeroAction(seq.Action);
            if (gained > 0 && playerRect.HasValue) { fx.AddBlockFlash(playerRect.Value, gained); combatFx.Shield(HeroFront, 0.06f, CombatFx.ShieldMode.Gain, MightOfBlock(seq.Card, seq.Ready, gained)); Sound.PlayBlock(); }
            var hpAfter = k < result.CastEnemyHp.Count ? ToView(result.CastEnemyHp[k]) : Array.Empty<Big>();
            var blkAfter = k < result.CastEnemyBlock.Count ? ToView(result.CastEnemyBlock[k]) : Array.Empty<Big>();
            var shownBefore = seq.Bars ?? castEnemies;
            var hits = k < result.CastHits.Count ? ToView(result.CastHits[k]) : Array.Empty<Big>();
            var thrown = seq.Blows.Where(b => b.Cast == k).ToList();
            for (var i = 0; i < hits.Length && i < EnemyCount; i++) foreach (var b in thrown) if (b.EnemyId == E(i).Id) hits[i] = Big.Positive(hits[i] - b.Lost);
            bool BlockOnly(int i) => hits[i] <= 0 && !thrown.Any(b => i < EnemyCount && b.EnemyId == E(i).Id) && shownBefore != null && i < shownBefore.Count && i < blkAfter.Length && blkAfter[i] < shownBefore[i].Item2;
            var struck = false; for (var i = 0; i < hits.Length; i++) struck |= hits[i] > 0 || BlockOnly(i);
            var spell = !seq.Attack && seq.Action == "cast" && struck && heroFx != null;   // a golden spell: each cast's bolt leaves on the release
            var delay = seq.Attack && heroFx != null ? heroSheets.StrikeSeconds : spell ? heroFx.CastSeconds + SpellFlight : 0f;
            if (hpAfter.Length > 0 && blkAfter.Length > 0)
            {
                seq.Bars = new List<(Big, Big)>();
                for (var i = 0; i < Math.Min(hpAfter.Length, blkAfter.Length); i++) seq.Bars.Add((hpAfter[i], blkAfter[i]));
                if (leads) castEnemies = seq.Bars;
            }
            for (var i = 0; i < hits.Length; i++)
                if (hits[i] > 0 && i < enemyRects.Count)
                {
                    var killed = i < hpAfter.Length && hpAfter[i] <= 0 && 0 < seq.PrevHp[i];
                    HeroStrike(enemyRects[i], delay, seq.Attack, false, MightOfBlow(seq.Card, seq.Ready, seq.Face, hits[i])); if (leads) Hold(E(i).Id, hits[i], delay);
                    EnemyHit(i, hits[i], killed, i < EnemyCount ? E(i).MaxHp : hits[i], false, delay, true, null, i < EnemyCount && k < result.CastOpened.Count && view[i] < result.CastOpened[k].Length && result.CastOpened[k][view[i]] > 0);
                }
                else if ((seq.Attack || spell) && BlockOnly(i))
                {
                    if (i < enemyRects.Count) HeroStrike(enemyRects[i], delay, seq.Attack, true);
                    cues.Add(CombatCue.EnemyGuard, delay);   // this cast only took block
                }
            TellBlows(thrown, struck ? delay + 0.2f : delay, ViewOfId, seq.Card, true, leads ? null : new List<(float, string, Big)>());   // the bars of one behind already wait (StepBack)
            if (hpAfter.Length > 0) seq.PrevHp = hpAfter;
            if (k < result.CastEnemyStatuses.Count)
            {
                var statuses = StatusView(result.CastEnemyStatuses[k]);
                var last = new float[EnemyCount];   // what a reaction leaves is told with that reaction
                for (var i = 0; i < last.Length; i++) { last[i] = delay; foreach (var (ev, at) in reacted) if (E(i).Id == ev.EnemyId) last[i] = Math.Max(last[i], at); }
                AnnounceStatusGains(seq.PrevStatuses, statuses, delay, last);
                seq.PrevStatuses = statuses; if (leads) shownStatuses = statuses;
            }
            if (k < result.CastHeroStatuses.Count)
            {
                var hero = result.CastHeroStatuses[k];
                AnnounceHeroGains(seq.PrevHero, hero, delay);
                seq.PrevHero = hero; if (leads) shownHeroStatuses = hero;
            }
            if (k < result.CastMana.Count)
            {
                var more = result.CastMana[k] - (seq.PrevMana ?? shownMana ?? result.CastMana[k]); seq.PrevMana = result.CastMana[k]; if (leads) shownMana = result.CastMana[k];
                if (more > 0) fx.AddText(ManaCx + 14, ManaCy - ManaR - 14, "+" + more + " maná", ArcaneText, 1.2f, 0.15f);
            }
            if (k < result.CastMulti.Count && leads) { if (result.CastMulti[k] > ShownMulti) multiPunch = 1f; shownMulti = result.CastMulti[k]; }
            if (k < result.CastDrawn.Count && result.CastDrawn[k] > 0) fx.AddText(DrawX + 30, DrawY - 12, "+" + result.CastDrawn[k] + (result.CastDrawn[k] == 1 ? " carta" : " cartas"), HeldInk, 1.1f, DrawAfterGoldenCast);
        }

        // ------------------------------------------------------------------ hero animation
        private void PlayHeroAction(string name)
        {
            if (heroAction == "death") return;
            if (HeroSeconds(name) > 0)
            {
                heroAction = name; heroActionTime = 0f;
                heroFx?.Play(name);
            }
        }

        private void AdvanceHeroAnimation(float dt)
        {
            if (heroAction == null)
            {
                idleTime = (float)MathX.PyMod(idleTime + dt, IdleCycle);
                heroIdleTime = (float)MathX.PyMod(heroIdleTime + dt, heroIdleCycle > 0 ? heroIdleCycle : 1.6);
                return;
            }
            heroActionTime += dt;
            if (heroAction == "death") return;
            if (heroActionTime >= HeroSeconds(heroAction)) { heroAction = null; heroActionTime = 0f; idleTime = 0f; heroIdleTime = 0f; }
        }

        // ------------------------------------------------------------------ reactions, banners
        /// <summary>The reactions of the last play (or of one cast): on each enemy one after another, on different enemies at the same time; returns when
        /// each one clashes. The first times it sees a reaction, the player gets its rule.</summary>
        private readonly Dictionary<string, float> reactionsUntil = new Dictionary<string, float>();
        private List<(ReactionEvent ev, float at)> AnnounceReactions(float delay = 0f, int first = 0, int end = int.MaxValue, bool withDamage = false, int casts = 1, IReadOnlyList<ReactionEvent> of = null)
        {
            var g = Game.Data.Glossary; var told = new List<(ReactionEvent, float)>();
            var list = of ?? state.Reactions; var perEnemy = new Dictionary<string, int>(); var total = new Dictionary<string, int>();
            for (var k = first; k < Math.Min(end, list.Count); k++) { var id = list[k].EnemyId; total.TryGetValue(id, out var n); total[id] = n + 1; }
            for (var k = first; k < Math.Min(end, list.Count); k++)
            {
                var ev = list[k]; var i = ViewOfId(ev.EnemyId);
                perEnemy.TryGetValue(ev.EnemyId, out var n); perEnemy[ev.EnemyId] = n + 1;
                var step = ReactionStep(total[ev.EnemyId] * casts); var at = delay + step * n;
                if (reactionsUntil.TryGetValue(ev.EnemyId, out var until) && until - fxTime > at) { at = until - fxTime; if (at > delay + 1.2f) step = Math.Min(step, 0.4f); }   // those of the card before are still on it
                reactionsUntil[ev.EnemyId] = fxTime + at + step; told.Add((ev, at + ReactionShow.Clash));
                if (!i.HasValue || i.Value >= enemyRects.Count) continue;
                var rect = enemyRects[i.Value]; var last = perEnemy[ev.EnemyId] == total[ev.EnemyId];
                var summary = !withDamage && ev.Kind == ReactionKind.Steam ? "" : CombatLog.ReactionSummary(ev.Kind, ev.Strong);   // its number falls by itself
                reactionShow.Add((rect.CenterX, rect.CenterY - 6), ev.Kind, ev.First, ev.Second, summary, at, last ? ReactionShow.Life : ReactionShow.Clash + step);
                cues.Add(CombatCue.Reaction, at + ReactionShow.Clash);
                reactionsExplained.TryGetValue(ev.Kind, out var seen);
                if (seen < 2)
                {
                    reactionsExplained[ev.Kind] = seen + 1;
                    var key = ElementPreview.ReactionKey(ev.Kind);
                    var text = g.ReactionText.TryGetValue(key, out var tx) ? tx : "";
                    var cut = text.IndexOf(": ", StringComparison.Ordinal);
                    var head = cut >= 0 ? text.Substring(0, cut) : text; var rest = cut >= 0 ? text.Substring(cut + 2) : text;
                    if (rest.Length > 0) rest = char.ToUpperInvariant(rest[0]) + rest.Substring(1);
                    banners.Add(ElementPreview.ReactionIcon(g, ev.Kind), CombatLog.ReactionName(g, ev.Kind) + ": " + head, rest, at + ReactionShow.Clash);
                }
                if (!E(i.Value).Alive) holdTime = Math.Max(holdTime, at + ReactionShow.Clash + 0.7f);
            }
            return told;
        }

        /// <summary>What an enemy's action did besides its blows; <paramref name="from"/> is where the enemy stands (its curses
        /// fly from there to the hero). Returns when the cards it brings are in their pile.</summary>
        private float AnnounceExtras(EnemyAction action, float at, (float x, float y)? from = null, bool told = false)
        {
            if (!playerRect.HasValue) return at;
            var end = at;
            var g = Game.Data.Glossary;
            if (action.Debuffs.Count > 0 || action.Cards.Count > 0)
            {
                // a curse on the hero: a violet streak from the enemy, then arrows sink round her
                if (from.HasValue) combatFx.Bolt(from.Value, HeroChest, at + 0.1f, 0.22f, CombatFx.Curse);
                combatFx.Rise(HeroArea, at + 0.1f, action.Cards.Count > 0 && action.Debuffs.Count == 0 ? CombatFx.Toxic : CombatFx.Curse, true);
            }
            if (action.Debuffs.Count > 0) cues.Add(CombatCue.Debuff, at + 0.1f);
            if (!told)   // the played back turn tells every status by itself
                for (var j = 0; j < action.Debuffs.Count; j++)
                {
                    var d = action.Debuffs[j]; var name = g.StatusName.TryGetValue(d.Kind, out var nm) ? nm : d.Kind.ToString();
                    HeroRow("+" + d.Amount + " " + name, DebuffText, at + 0.1f * j, g.StatusIconOf(name));
                }
            for (var j = 0; j < action.Cards.Count; j++)
            {
                var c = action.Cards[j];
                HeroRow("+" + c.Count + " " + (CardNamesEs.TryGetValue(c.Id, out var cn) ? cn : c.Id) + (c.Pile == "draw" ? " a tu pila de robo" : c.Pile == "hand" ? " a tu mano" : " a tu descarte"), Toxic, at + 0.15f, "junk_card");
            }
            if (action.Cards.Count > 0) end = TellMade(state.MadeCards.Where(m => m.Actor == action.Index), at + 0.1f, from ?? HeroChest, false);
            if (action.GoldStolen > 0) { HeroRow("−" + action.GoldStolen + " de oro", GoldText, at + 0.1f, "coin"); if (from.HasValue) combatFx.Bolt(HeroChest, from.Value, at + 0.1f, 0.26f, CombatFx.Gold); }
            AnnounceHorde(action, at + 0.1f, from);
            if (action.WoundUp != null)
            {
                var maker = RectOfEnemy(action.WoundUp);
                if (maker.HasValue && !told) EnemyRow(action.WoundUp, "+1 Cuerda", ClockText, at + 0.2f);
            }
            if (action.Armed != null)
            {
                var smith = RectOfEnemy(action.Armed);
                if (smith.HasValue && !told) EnemyRow(action.Armed, "+1 Arma", ClockText, at + 0.2f);
            }
            if (action.Rewound > 0 || action.RageSpent > 0)
            {
                var actor = action.Index >= 0 && action.Index < state.Enemies.Count ? state.Enemies[action.Index] : null;
                var rect = actor != null ? RectOfEnemy(actor.Id) : null;
                if (rect.HasValue && action.Rewound > 0) fx.AddText(rect.Value.CenterX, rect.Value.Y + 14, "¡Rebobina!", ClockText, 1.4f, at);
            }
            if (action.RitualStrength > 0 || action.DevouredStrength > 0)
            {
                var actor = action.Index >= 0 && action.Index < state.Enemies.Count ? state.Enemies[action.Index] : null;
                var rect = actor != null ? RectOfEnemy(actor.Id) : null;
                if (rect.HasValue)
                {
                    if (action.DevouredStrength > 0) fx.AddText(rect.Value.CenterX, rect.Value.Y + 14, "¡Ofrenda!", BleedText, 1.4f, at);
                    if (action.RitualStrength > 0) fx.AddText(rect.Value.CenterX, rect.Value.Y + 14, "¡Rito!", StrengthText, 1.2f, at + 0.2f);
                }
            }
            return end;
        }

        // ------------------------------------------------------------------ who does what to whom (CombatFx)
        /// <summary>A spell bolt's flight from the hero's hand to an enemy; the wave of a melee blow flies at most
        /// <see cref="BlowFlight"/> and lands on the strike frame; an enemy blow's streak lands on its strike time.</summary>
        private const float NumberStep = 38f, SpellFlight = 0.24f, BlowFlight = 0.12f, EnemyFlight = 0.14f, FusionFlight = 0.3f, FusionGap = 0.3f;
        private static readonly Rgba PowerInk = new Rgba(210, 170, 255), HeldInk = new Rgba(150, 210, 255);
        private (float x, float y) HeroCenter => (PlayerX + EntityWidget.PlayerW / 2f, PlayerY + EntityWidget.PlayerH / 2f);
        private (float x, float y) HeroChest => (HeroCenter.x + 6, HeroCenter.y - 6);
        /// <summary>Where her shield shows: in front of her, towards the enemies.</summary>
        private (float x, float y) HeroFront => (HeroCenter.x + 62, HeroCenter.y + 2);
        private (float x, float y) HeroFeet => (HeroCenter.x, HeroCenter.y + 92);
        private RectF HeroArea => new RectF(PlayerX + 24, PlayerY + 16, EntityWidget.PlayerW - 48, EntityWidget.PlayerH - 24);
        private (float x, float y) StrikeFrom => heroFx != null ? (HeroCenter.x + heroFx.StrikePoint.x, HeroCenter.y + heroFx.StrikePoint.y) : HeroChest;
        private (float x, float y) CastFrom => heroFx != null ? (HeroCenter.x + heroFx.CastPoint.x, HeroCenter.y + heroFx.CastPoint.y) : HeroChest;
        private Rgba[] HeroPalette => heroId == "mage" ? CombatFx.Cyan : heroId == "rogue" ? CombatFx.Violet : CombatFx.Warm;
        private static (float x, float y) Mid(IRect r) => (r.CenterX, r.Y + r.H * 0.42f);

        /// <summary>The hero's blow (melee) or spell reaching the enemy at <paramref name="r"/> at <paramref name="at"/>: a bolt from
        /// her blade or hand, then a slash across it (a ring of light for a spell, a blue spark when its block took it all).</summary>
        private void HeroStrike(IRect r, float at, bool melee, bool blockOnly, float might = 0f)
        {
            combatFx.Bolt(melee ? StrikeFrom : CastFrom, Mid(r), at, melee ? BlowFlight : SpellFlight, HeroPalette, might);
            if (blockOnly) combatFx.Impact(Mid(r), at, CombatFx.Ward);
            else if (melee) combatFx.Slash(r, at, HeroPalette, false, 0, might);
            else combatFx.Impact(Mid(r), at, HeroPalette, might);
        }

        /// <summary>One blow on the hero: when it lands, how much HP it took and where it came from (null: no attacker shown).</summary>
        private readonly struct Blow
        {
            public readonly float T; public readonly Big Lost; public readonly (float x, float y)? From;
            public Blow(float t, Big lost, (float x, float y)? from = null) { T = t; Lost = lost; From = from; }
        }

        /// <summary>The blows on the hero, each on its strike frame: a red streak from the attacker; if her shield holds, it
        /// flashes with a clang and "¡Bloqueado!"; the blow that breaks it shatters it; a wound slashes her, pulses the screen's
        /// edges red, shakes it and sounds by its weight. <paramref name="shield"/>: she had block before the first blow.</summary>
        private void HeroBlows(List<Blow> blows, bool shield)
        {
            blows.Sort((a, b) => a.T.CompareTo(b.T));
            var k = 0;
            foreach (var b in blows)
            {
                if (b.From.HasValue) combatFx.Bolt(b.From.Value, HeroChest, b.T, EnemyFlight, CombatFx.Blood);
                if (b.Lost <= 0)
                {
                    cues.Add(CombatCue.GuardHit, b.T); combatFx.Shield(HeroFront, b.T, CombatFx.ShieldMode.Hold);
                    fx.AddText(HeroFront.x, HeroFront.y - 40, "¡Bloqueado!", HeldInk, 0.9f, b.T, "block");
                    shield = true; continue;
                }
                if (shield) { cues.Add(CombatCue.GuardBreak, b.T); combatFx.Shield(HeroFront, b.T, CombatFx.ShieldMode.Break); shield = false; }
                var w = SoundPlayer.BlowWeight(b.Lost, state.Hero.MaxHp);
                cues.Add(CombatCue.Hit, b.T, w);
                if (b.From.HasValue) combatFx.Slash(HeroArea, b.T, CombatFx.Blood, true, k++);
                combatFx.Hurt(b.T, w);
            }
        }

        /// <summary>Fused powers' HP losses at the start of the turn stay on the enemies' bars until their bolts land.</summary>
        private void UpdateHeldLoss(float dt)
        {
            if (heldLoss.Count > 0) { heldClock += dt; heldLoss.RemoveAll(h => h.at <= heldClock); }
            if (heldLoss.Count == 0) heldClock = 0;
            if (shownFrame != null) return;   // the enemies' turn has its own picture
            if (heldLoss.Count == 0) { shownEnemies = castEnemies; return; }
            heldView.Clear();
            for (var i = 0; i < EnemyCount; i++)
            {
                var e = E(i); var (hp, block) = castEnemies != null && i < castEnemies.Count ? castEnemies[i] : (e.Hp, e.Block);
                heldView.Add((hp + HeldOf(e.Id), block));
            }
            shownEnemies = heldView;
        }
        private readonly List<(Big, Big)> heldView = new List<(Big, Big)>();

        /// <summary>The badge of <paramref name="power"/> under the hero (where its turn part leaves from), if it is shown.</summary>
        private (float x, float y)? BadgeOf(CardDefinition power)
        {
            foreach (var b in powerBar.Badges) if (b.Card.Id == power.Id) return (b.Rect.CenterX, b.Rect.CenterY);
            return null;
        }

        /// <summary>Enemy <paramref name="i"/> (display index of the rects and animators) loses <paramref name="dmg"/> HP on the
        /// frame <paramref name="delay"/> seconds away: flash, hurt or death animation and the blow's sound, all on that frame.</summary>
        private void EnemyHit(int i, Big dmg, bool killed, Big maxHp, bool hold = true, float delay = 0f, bool heroBlow = false, Rgba? ink = null, bool open = false, string icon = null, bool sound = true)
        {
            var rect = enemyRects[i];
            enemyAnims.TryGetValue(i, out var anim);
            fx.AddHitFlash(rect, dmg, 0, delay, anim == null, false, ink ?? (open ? OpenInk : (Rgba?)null), icon ?? (open && ink == null ? "vulnerable" : null));   // a weak point made it bigger
            if (sound) cues.Add(heroBlow ? CombatCue.HeroAttack : CombatCue.Attack, delay, SoundPlayer.BlowWeight(dmg, maxHp));   // her card: her own weapon
            if (killed)
            {
                if (anim != null) anim.Play("death", delay); else fx.AddDeathFlash(rect, delay);
                if (anim != null) cues.AddNamed(DeathSound(anim.Sheet), delay + 0.04f, "death"); else cues.Add(CombatCue.Death, delay + 0.04f);
                if (hold) holdTime = Math.Max(holdTime, KillHold + delay);
            }
            else anim?.Play("hurt", delay);
        }

        /// <summary>_sync_enemy_anims: display index → animator; animators of enemies that left the list finish in their old slot.</summary>
        private void SyncEnemyAnims(List<EnemyState> before)
        {
            var current = new HashSet<string>(); for (var i = 0; i < EnemyCount; i++) current.Add(E(i).Id);
            if (before != null)
                foreach (var enemy in before)
                {
                    if (current.Contains(enemy.Id) || !animById.TryGetValue(enemy.Id, out var anim)) continue;
                    if (anim.Busy) { gone.Add((anim, slotOf.TryGetValue(enemy.Id, out var s) ? s : 0)); goneStates[anim] = enemy; }
                    else animById.Remove(enemy.Id);
                }
            PlaceArrivals();
            enemyAnims.Clear();
            for (var i = 0; i < EnemyCount; i++) if (animById.TryGetValue(E(i).Id, out var a)) enemyAnims[i] = a;
        }

        /// <summary>Delay before each arriving enemy shows up (set by the enemy turn: after its summoner's move).</summary>
        private readonly Dictionary<string, float> arrivalDelay = new Dictionary<string, float>();

        /// <summary>Summons, split fragments and revived bosses: a slot of their size and an animator that appears on cue.</summary>
        private void PlaceArrivals()
        {
            var taken = new HashSet<int>(); var dying = new HashSet<int>();
            for (var i = 0; i < EnemyCount; i++) if (slotOf.TryGetValue(E(i).Id, out var s)) taken.Add(s);
            foreach (var (anim, slot) in gone) if (anim.Busy) dying.Add(slot);
            for (var i = 0; i < EnemyCount; i++)
            {
                var enemy = E(i);
                if (slotOf.ContainsKey(enemy.Id)) continue;
                var domainIndex = view[i];
                var sheet = Art.SheetForEnemy(enemy.Definition.Name);
                var large = sheet != null && sheet.IsBoss;
                var preferred = -1;
                if (enemy.SummonerId != null && slotOf.TryGetValue(enemy.SummonerId, out var own))
                {
                    var summoner = state.Enemies.FirstOrDefault(e => e.Id == enemy.SummonerId);
                    if (summoner != null && !summoner.Alive) preferred = own;   // split fragments stand where the ooze was
                }
                var slot = formation.Pick(large, taken, dying, preferred);
                if (slot < 0) slot = formation.AnyOfSize(large);
                slotOf[enemy.Id] = slot; taken.Add(slot);
                if (sheet == null || animById.ContainsKey(enemy.Id)) continue;
                var anim = new EnemyAnimator(sheet, 31 + 17 * domainIndex, 0.47f * domainIndex);
                anim.Appear(arrivalDelay.TryGetValue(enemy.Id, out var d) ? d : 0.4f);
                animById[enemy.Id] = anim;
            }
            arrivalDelay.Clear();
        }

        private void AnnounceVengeance()
        {
            for (var i = 0; i < EnemyCount; i++)
            {
                var enemy = E(i);
                if (TurnPlaying || !enemy.Alive || i >= enemyRects.Count || !Callouts.TryGetValue(enemy.Intent.Id, out var callout)) continue;
                if (!avenging.Add(enemy.Id + "/" + enemy.Intent.Id + "/" + state.Turn)) continue;
                var rect = enemyRects[i];
                fx.AddText(rect.CenterX, rect.Y + 14, callout.text, callout.color, 1.6f, VengeanceDelay);
                if (enemyAnims.TryGetValue(i, out var anim) && !anim.Busy) anim.Play(callout.anim, VengeanceDelay);
                if (enemy.Intent.Id == "stunned") log.Effect(state.Turn, "unplayable", enemy.Definition.Name + " queda Aturdido", new[] { "Le quitaste toda la Carga: pierde su turno." }, null);
            }
        }

        /// <summary>Intents that change on the spot and get a callout over the enemy (once per enemy, intent and turn).</summary>
        private static readonly Dictionary<string, (string text, Rgba color, string anim)> Callouts = new Dictionary<string, (string, Rgba, string)>
        {
            ["vengeance"] = ("¡VENGANZA!", new Rgba(255, 90, 70), "cast"),
            ["stunned"] = ("¡ATURDIDO!", new Rgba(150, 220, 255), "hurt"),
            ["dig_grave"] = ("¡CAVA SU TUMBA!", new Rgba(220, 180, 110), "cast"),
            ["soul_drain"] = ("¡ALMA EN PENA!", new Rgba(190, 150, 255), "cast"),
            ["split"] = ("¡SE VA A DIVIDIR!", new Rgba(240, 120, 220), "hurt"),
        };

        private void AnnouncePair()
        {
            for (var i = 0; i < EnemyCount; i++)
            {
                var e = E(i);
                if (e.Definition.Elite && Game.Data.Enemies.TryGetValue(e.Definition.Ai, out var d))
                    banners.Add("buff", "¡Élite! " + d.Name, d.Identity + ": " + d.Title, 0.4f);
            }
            var names = new HashSet<string>(); for (var i = 0; i < EnemyCount; i++) if (!string.IsNullOrEmpty(E(i).PairName)) names.Add(E(i).PairName);
            foreach (var pair in Game.Data.Pairs.Values)
                if (names.Contains(pair.name)) banners.Add("buff", "¡Pareja! " + pair.name, pair.synergy, 0.4f);
            foreach (var group in EnemyCatalog.AllGroups)
                if (names.Contains(group.Name)) banners.Add("buff", (group.Members.Count >= 3 ? "¡Trío! " : "¡Pareja! ") + group.Name, group.Synergy, 0.4f);
            foreach (var fight in EnemyCatalog.AllBossEncounters)
                if (fight.Linked && names.Contains(fight.Name)) banners.Add("buff", "¡Pareja de jefes! " + fight.Name, fight.Synergy, 0.4f);
            for (var i = 0; i < EnemyCount; i++)
            {
                var profile = EnemyCatalog.Profile(E(i).Definition.Ai);
                if (profile != null && profile.Tier == EnemyTier.Elite) banners.Add("buff", "¡Élite! " + E(i).Definition.Name, profile.Identity + ": " + profile.Title, 0.4f, 4.5f);
                // a boss always says its rule, and a normal enemy the first two times it is met (user, 2026-12-25: «no entendieron […] el tema de las habilidades»)
                else if (E(i).Definition.Boss && RuleOf(E(i).Definition.Ai) is string rule) banners.Add("lethal", E(i).Definition.Name, rule, 0.4f, 5f);
                else if (!E(i).Definition.Elite && RuleOf(E(i).Definition.Ai) is string own && Guide.FirstTime(Game, "enemigo:" + E(i).Definition.Ai, 2)) banners.Add("status_buff", E(i).Definition.Name, own, 0.4f, 5f);
            }
        }

        /// <summary>The rule of an enemy in one or two sentences.</summary>
        private string RuleOf(string ai)
        {
            var title = EnemyCatalog.Profile(ai)?.Title ?? (Game.Data.Enemies.TryGetValue(ai, out var d) ? d.Title : null); return string.IsNullOrEmpty(title) ? null : title;
        }

        // ------------------------------------------------------------------ history of the enemy turn
        private void LogEnemyTurn(int turn, Dictionary<int, EnemyIntent> intents, Dictionary<int, string> names, HashSet<int> frozen, List<EnemyState> before, Func<int, int?> toView)
        {
            var g = Game.Data.Glossary; var hero = state.Hero.Name;
            string Nm(StatusKind k) => g.StatusName.TryGetValue(k, out var n) ? n : k.ToString();
            foreach (var action in state.EnemyLog)
            {
                var v = toView(action.Index);
                if (!v.HasValue || !intents.TryGetValue(v.Value, out var intent)) continue;
                var name = names.TryGetValue(v.Value, out var nm) ? nm : "";
                var (icon, title, detail) = ActionBanners.Describe(g, name, intent, action);
                var actor = v.Value < before.Count ? before[v.Value] : null;
                var targets = new List<LogTarget>();
                Big lost = 0; foreach (var h in action.Hits) lost += h;
                if (action.Hits.Count > 0 || action.Debuffs.Count > 0 || action.Cards.Count > 0)
                    targets.Add(new LogTarget { Name = hero, Portrait = CombatLog.Hero, Hp = lost, Statuses = action.Debuffs.Select(d => (Nm(d.Kind), d.Amount)).ToArray(), Blocked = action.Hits.Count > 0 && lost == 0 });
                var allyBuffs = intent.AllyBuffs ?? Array.Empty<StatusAmount>();
                if (intent.AllyBlock > 0 || allyBuffs.Length > 0)
                    foreach (var ally in before)
                        if (ally != actor && ally.Hp > 0)
                            targets.Add(new LogTarget { Name = ally.Definition.Name, Portrait = ally.Definition.Name, Block = intent.AllyBlock, Statuses = allyBuffs.Select(b => (Nm(b.Kind), b.Amount)).ToArray(), EnemyId = ally.Id });
                var ownBlock = intent.Block + (intent.Kind == IntentKind.Block ? intent.Value : 0);
                var buffs = intent.Buffs ?? Array.Empty<StatusAmount>();
                if (actor != null && (ownBlock > 0 || buffs.Length > 0 || action.Healed != 0 || action.Exploded) && !targets.Any(t => t.EnemyId == actor.Id))
                    targets.Add(new LogTarget { Name = name, Portrait = name, Block = ownBlock, Healed = action.Healed, Statuses = buffs.Select(b => (Nm(b.Kind), b.Amount)).ToArray(), Died = action.Exploded, EnemyId = actor.Id });
                log.Enemy(turn, icon, title, detail, lost, name, targets.ToArray());
            }
            var frozenSorted = frozen.ToList(); frozenSorted.Sort();
            foreach (var i in frozenSorted)
            {
                var e = i < before.Count ? before[i] : null;
                log.Effect(turn, "frozen", (names.TryGetValue(i, out var nm) ? nm : "") + " está Congelado", new[] { "Pierde su turno." },
                    e != null ? new[] { new LogTarget { Name = e.Definition.Name, Portrait = e.Definition.Name, EnemyId = e.Id } } : null);
            }
            var burnt = new List<LogTarget>();   // the Fuego of each one, once its turn was over
            for (var f = 1; f < state.Film.Count; f++)
            {
                var frame = state.Film[f]; if (frame.Moment != TurnMoment.Burned) continue; var took = BurntBy(state.Film[f - 1], frame.Actor); var e = state.Enemies[frame.Actor];
                if (took > 0) burnt.Add(new LogTarget { Name = e.Definition.Name, Portrait = e.Definition.Name, EnemyId = e.Id, Hp = took, Died = frame.EnemyHp[frame.Actor] <= 0 });
            }
            if (burnt.Count > 0) log.Effect(turn, "fire", "Fuego", new[] { "Quema a quien lo lleva cuando termina su turno: pierde tanta vida como Fuego tenga." }, burnt.ToArray());
            foreach (var ev in state.Reactions)
            {
                EnemyState e = null; foreach (var x in state.Enemies) if (x.Id == ev.EnemyId) { e = x; break; }
                var rn = CombatLog.ReactionName(g, ev.Kind);
                log.Effect(state.Turn, ElementPreview.ReactionIcon(g, ev.Kind), "¡" + rn + "!", new[] { "En " + (e != null ? e.Definition.Name : "") + ": " + CombatLog.ReactionSummary(ev.Kind, ev.Strong) + "." },
                    e != null ? new[] { new LogTarget { Name = e.Definition.Name, Portrait = e.Definition.Name, Reactions = new[] { rn }, EnemyId = e.Id, Died = !e.Alive } } : null);
            }
            log.Turn(state.Turn);
        }

        // ------------------------------------------------------------------ end of turn
        /// <summary>Her powers act before she draws, but she does not wait for them: the hand arrives while they do.</summary>
        private const float HandWhilePowers = 0.35f;
        private void DoEndTurn()
        {
            var oldHp = state.Hp; var oldBlock = state.Block;
            var before = new List<EnemyState>(); for (var i = 0; i < EnemyCount; i++) before.Add(E(i));
            var oldEnemyHps = before.Select(e => e.Hp).ToArray();
            var intents = new Dictionary<int, EnemyIntent>(); var names = new Dictionary<int, string>(); var threat = new Dictionary<int, Big>();
            for (var i = 0; i < before.Count; i++) { if (before[i].Alive) { intents[i] = before[i].Intent; threat[i] = before[i].HitDamage(state.HeroStatuses); } names[i] = before[i].Definition.Name; }
            var opening = new TurnFrame { Hp = oldHp, Block = oldBlock, Hero = CopyOf(state.HeroStatuses), EnemyHp = state.Enemies.Select(e => e.Hp).ToArray(), EnemyBlock = state.Enemies.Select(e => e.Block).ToArray(), EnemyStatuses = state.Enemies.Select(e => CopyOf(e.Statuses)).ToArray() };
            var domainToView = new Dictionary<int, int>(); for (var i = 0; i < view.Count; i++) domainToView[view[i]] = i;
            int? ToBefore(int domainIndex) => domainToView.TryGetValue(domainIndex, out var v) ? v : (int?)null;

            play.Cancel();
            Sound.PlayEndTurn();
            foreach (var card in state.Hand)
                if (motion.TryGetValue(card, out var pose) && !deals.ContainsKey(card))
                {
                    var (d, b) = Bonuses(card);
                    leaving.Add(new Leaving { Card = card, Pose = new CardPose(pose.X, pose.Y, pose.Scale, pose.Angle), Dmg = d, Blk = b });
                }
            var frozen = new HashSet<int>();
            for (var i = 0; i < before.Count; i++)
            {
                var e = before[i];
                if (e.Alive && e.Statuses[StatusKind.Frozen] > 0 && !(e.Definition.Boss || e.Definition.Elite)) frozen.Add(i);
            }
            powerBar.FlashWhere(c => PowerText.AtTurnEnd.Contains(c.Id));
            state.EndTurn();
            var keepsHand = RelicTotal("upside_candle", 1) > 0;   // Vela al Revés: the hand stays where it is
            if (keepsHand) leaving.RemoveAll(l => l.Age <= 0 && state.Hand.Contains(l.Card));
            foreach (var a in state.EnemyLog)   // a broken Carga (poison before acting) turns the planned blow into Aturdido
            {
                var vi = ToBefore(a.Index);
                if (a.Stunned && vi.HasValue && intents.ContainsKey(vi.Value)) intents[vi.Value] = EnemyPatterns.Stunned(before[vi.Value].Floor);
            }
            // the original drops the dead from its enemy list after the enemies act
            view.Clear(); for (var i = 0; i < state.Enemies.Count; i++) if (state.Enemies[i].Alive) view.Add(i);
            var g = Game.Data.Glossary;
            // fused powers whose attack or skill part acted on a random enemy as the turn began (shown once the enemies are done)
            foreach (var s in state.FusionStrikes)
                log.Effect(state.Turn, "ritual", s.Power.Name, new[] { "Al empezar tu turno actúa sobre " + s.EnemyName + (s.HpLost > 0 ? ": −" + s.HpLost + " de vida" : "") + (s.Killed ? ". Cae." : ".") +
                    (s.BlockGained > 0 ? " Ganas " + s.BlockGained + " de escudo." : "") }, null);
            var frost = state.FrostbiteLost;
            if (frost > 0)
            {
                if (playerRect.HasValue)
                {
                    var pr = playerRect.Value;
                    HeroRow("Congelación −" + frost, FrostText, 0.05f, "frozen");
                    fx.AddHitFlash(pr, frost, 0, 0.05f, false, true);
                }
                log.Effect(state.Turn - 1, "frozen", "Congelación", new[] { "Te quedaban cartas en la mano al terminar el turno: pierdes " + frost + " de vida." }, null);
            }
            var burned = state.EmbersLost; var emberAt = frost > 0 ? 0.25f : 0.05f;
            if (state.EmbersBurned > 0)
            {
                if (playerRect.HasValue)
                {
                    var pr = playerRect.Value;
                    HeroRow("Ascuas " + state.EmbersBurned, EmberText, emberAt, "fire");
                    if (burned > 0) fx.AddHitFlash(pr, burned, frost > 0 ? NumberStep : 0, emberAt, false, true);
                }
                log.Effect(state.Turn - 1, "fire", "Ascuas", new[] { burned > 0 ? "Te queman al terminar el turno: " + state.EmbersBurned + " de daño, pierdes " + burned + " de vida."
                    : "Te queman al terminar el turno: tu escudo para los " + state.EmbersBurned + " de daño.", "Se quedan en la mitad." }, null);
            }
            var zapped = state.StaticLost; var zapAt = state.EmbersBurned > 0 ? emberAt + 0.3f : emberAt;
            if (state.StaticDealt > 0)
            {
                if (playerRect.HasValue)
                {
                    var pr = playerRect.Value;
                    HeroRow("Estática " + state.StaticDealt, FrostText, zapAt, "reaction"); combatFx.Rise(HeroArea, zapAt, CombatFx.Ward);
                    if (zapped > 0) fx.AddHitFlash(pr, zapped, 0, zapAt, false, true);
                }
                log.Effect(state.Turn - 1, "reaction", "Estática", new[] { "Te sobraba maná (" + state.StaticMana + "): " + state.StaticDealt + " de daño. " + (zapped > 0 ? "Pierdes " + zapped + " de vida." : "Tu escudo lo para.") }, null);
            }
            LogEnemyTurn(state.Turn - 1, intents, names, frozen, before, ToBefore);
            if (state.ManaExhausted > 0)
            {
                                log.Effect(state.Turn, "mana", "Agotamiento", new[] { "Empiezas el turno con " + state.ManaExhausted + " de maná menos." }, null);
            }
            var grudgeLost = GrudgeLostNow();
            MoveChangedCards();
            var kept = keepsHand ? new HashSet<CardDefinition>(state.Hand) : new HashSet<CardDefinition>();
            foreach (var card in motion.Keys.ToList()) if (!kept.Contains(card)) motion.Remove(card);
            deals.Clear();

            // ---- the enemies act one after another: each blow on its strike, each effect after its move (see CombatScene.Flow)
            var film = state.Film; var exploded = new HashSet<int>();
            foreach (var a in state.EnemyLog) if (a.Exploded || a.Split) { var vi = ToBefore(a.Index); if (vi.HasValue) exploded.Add(vi.Value); }
            var blows = new List<Blow>(); Big shownSum = 0; var animsBefore = new Dictionary<int, EnemyAnimator>(enemyAnims); var actedAt = new Dictionary<string, float>();
            banners.Clear(); cuts.Clear(); announced.Clear(); ablaze.Clear(); cutClock = 0f; shownFrame = null;
            var T = state.StaticDealt > 0 ? zapAt + 0.4f : burned > 0 || state.EmbersBurned > 0 ? emberAt + 0.4f : frost > 0 ? 0.4f : TurnOpen; var fallen = false; var last = opening;
            int? BeforeOf(string id) { var at = before.FindIndex(e => e.Id == id); return at < 0 ? (int?)null : at; }
            var told = new HashSet<int>(); var landed = film.Count > 0 ? new List<(float at, string id, Big lost)>() : null;
            var closing = TellActs(BlowPhase.TurnEnd, 0.15f, BeforeOf, told, landed); fallenTold = 0;
            closing = Math.Max(closing, TellBlows(state.SideBlows.Where(b => b.Phase == BlowPhase.TurnEnd && !told.Contains(b.Volley)).ToList(), told.Count > 0 ? closing : 0.15f, BeforeOf, null, true, landed));
            if (closing > 0.15f) T = Math.Max(T, closing + 0.25f);
            if (film.Count > 0)
            {
                shownFrame = opening; var began = opening;
                foreach (var (at, id, lost) in landed.OrderBy(l => l.at)) { began = Less(began, state.Enemies.ToList().FindIndex(e => e.Id == id), lost); cuts.Add((at, began)); }
                TellChange(began, film[0], 0.2f, before, domainToView, -1, exploded); cuts.Add((T - 0.05f, film[0])); last = film[0];
                for (var f = 1; f < film.Count && !fallen; f++)
                {
                    var frame = film[f]; var vi = frame.Actor >= 0 ? ToBefore(frame.Actor) : null;
                    if (frame.Moment == TurnMoment.Close) { cuts.Add((T, frame)); TellChange(last, frame, T, before, domainToView, -1, exploded); last = frame; continue; }
                    if (!vi.HasValue || vi.Value >= before.Count) continue;
                    var v = vi.Value; var actor = before[v]; animsBefore.TryGetValue(v, out var anim); var rect = v < enemyRects.Count ? enemyRects[v] : (IRect?)null;
                    if (frame.Moment == TurnMoment.Suffered)
                    {
                        TellChange(last, frame, T, before, domainToView, -1, exploded, Toxic, "poison"); cues.Add(CombatCue.Poison, T);
                        var sick = last.EnemyHp[frame.Actor] - frame.EnemyHp[frame.Actor]; if (sick > 0 && rect.HasValue) EnemyRow(actor, rect.Value, "Veneno −" + sick, Toxic, T, "poison"); if (rect.HasValue) combatFx.Rise(rect.Value, T, CombatFx.Toxic, true);
                        cuts.Add((T, frame)); last = frame; if (frame.EnemyHp[frame.Actor] <= 0) announced[actor.Id] = (intents.TryGetValue(v, out var dead) ? dead : null, 0, 99f, T); T += 0.45f; continue;
                    }
                    if (frame.Moment == TurnMoment.Frozen)
                    {
                        announced[actor.Id] = (intents.TryGetValue(v, out var iced) ? iced : null, threat.TryGetValue(v, out var it) ? it : 0, 99f, T);
                        if (rect.HasValue) fx.AddText(rect.Value.CenterX, rect.Value.CenterY, "¡Congelado!", g.IceInk, 1.2f, T, "frozen");
                        TellChange(last, frame, T + 0.2f, before, domainToView, -1, exploded); cuts.Add((T + 0.2f, frame)); last = frame; T += 0.6f; continue;
                    }
                    if (frame.Moment == TurnMoment.Burned) { if (rect.HasValue) T = TellBurn(last, frame, v, actor, T); else cuts.Add((T, frame)); last = frame; continue; }
                    if (frame.Moment == TurnMoment.Settled) { if (Differ(last, frame)) { TellChange(last, frame, T, before, domainToView, frame.Actor, exploded); TellOwnHarm(frame.Actor, actor, rect, T); cuts.Add((T, frame)); T += AfterMove; } last = frame; continue; }
                    // a whole action: its blows, then what it leaves
                    var action = state.EnemyLog.FirstOrDefault(a => a.Index == frame.Actor); if (action == null) continue;
                    intents.TryGetValue(v, out var intent); intent = intent ?? actor.Intent;
                    var hits = 0; while (f + hits < film.Count && film[f + hits].Moment == TurnMoment.Blow && film[f + hits].Actor == frame.Actor) hits++;
                    var start = T; var times = Array.Empty<float>(); var effectAt = start + 0.4f;
                    if (anim != null)
                    {
                        var move = anim.Sheet.AnimationForMove(action.MoveId, intent.Kind == IntentKind.Attack ? "attack" : "cast");
                        if (action.Exploded && Array.IndexOf(anim.Sheet.Terminal, move) < 0) move = "death";
                        anim.Play(move, start, Math.Max(1, hits));
                        times = anim.StrikeTimes(move, Math.Max(1, hits)).Select(t => start + t).ToArray();
                        foreach (var t in times) cues.AddNamed(StrikeSound(anim.Sheet, move), t);   // its own bite, slash or spell on every strike
                        effectAt = times.Length > 0 ? times[times.Length - 1] + 0.05f : start + anim.Seconds(move) * 0.5f + 0.05f;
                        foreach (var id in action.Summoned) arrivalDelay[id] = effectAt;
                        if (action.Revived != null) arrivalDelay[action.Revived] = start + anim.Seconds(move) + 0.1f;
                    }
                    (float, float)? from = rect.HasValue ? Mid(rect.Value) : ((float, float)?)null; var wounded = false;
                    for (var j = 0; j < hits; j++)
                    {
                        var cut = film[f + j]; var t = times.Length > 0 ? times[Math.Min(j, times.Length - 1)] : start + 0.15f + 0.14f * j; var lost = j < action.Hits.Count ? action.Hits[j] : 0;
                        cuts.Add((t, cut)); blows.Add(new Blow(t, lost, from)); shownSum += lost; fallenTold += TellFallen(last, cut, t);
                        TellChange(last, cut, t, before, domainToView, frame.Actor, exploded); last = cut;   // Espinas, a decoy, the flames of her cloak
                        if (lost > 0 && playerRect.HasValue) fx.AddHitFlash(playerRect.Value, lost, (j - (hits - 1) / 2f) * NumberStep, t, heroFx == null && j == 0, true);
                        if (lost > 0 && !wounded || cut.Hp <= 0 && !fallen) { HurtHero(t, cut.Hp <= 0); wounded = true; }
                        fallen |= cut.Hp <= 0; effectAt = Math.Max(effectAt, t + 0.05f);
                    }
                    f += hits;
                    if (f < film.Count && film[f].Actor == frame.Actor && film[f].Moment == TurnMoment.Acted) { TellChange(last, film[f], effectAt, before, domainToView, frame.Actor, exploded); cuts.Add((effectAt, film[f])); last = film[f]; } else f--;
                    var broughtAt = AnnounceExtras(action, effectAt, from, true); actedAt[actor.Id] = times.Length > 0 ? times[0] : effectAt;
                    var next = Math.Max(Math.Max(effectAt + AfterMove, broughtAt), start + ShortestMove);
                    announced[actor.Id] = (action.Stunned ? EnemyPatterns.Stunned(actor.Floor) : intent, threat.TryGetValue(v, out var dmgOf) ? dmgOf : 0, start - 0.1f, next - 0.1f);
                    var (icon, title, detail) = ActionBanners.Describe(g, names[v], intent, action);
                    banners.Add(icon, title, detail, start, Math.Max(0.3f, next - start - ActionBanners.FadeIn - ActionBanners.FadeOut), true);
                    T = next;
                }
                for (var i = 0; i < before.Count; i++) if (intents.TryGetValue(i, out var waiting) && !announced.ContainsKey(before[i].Id)) announced[before[i].Id] = (waiting, threat[i], 99f, T);
            }
            // her turn begins once the enemies are done: poison, the costs of her powers, then her fused powers' parts
            var turnStartAt = state.StolenTurn ? 0.35f : film.Count > 0 ? T + 0.1f : EnemyPhaseTime;
            if (film.Count > 0) cutsEnd = turnStartAt;
            enemyPhase = state.StolenTurn ? 0.5f : turnStartAt; heldLoss.Clear(); heldClock = 0; reactionsUntil.Clear(); endQueued = false;
            // her powers act one after another, then she draws, and the Dagas Ocultas she draws throw themselves
            var actsEnd = TellActs(BlowPhase.TurnStart, turnStartAt + 0.1f, BeforeOf, told); var acted = state.PowerActs.Any(a => a.Phase == BlowPhase.TurnStart);
            foreach (var act in state.PowerActs.Where(a => a.Phase == BlowPhase.TurnStart && a.Statuses.Count > 0))
                for (var i = 0; i < state.Enemies.Count && i < last.EnemyStatuses.Length; i++)
                    if (act.Statuses.Any(s => s.enemyId == state.Enemies[i].Id) && !heldStatuses.Any(h => h.Id == state.Enemies[i].Id)) heldStatuses.Add(new HeldStatus { Id = state.Enemies[i].Id, Old = last.EnemyStatuses[i], At = turnStartAt + 0.38f });
            var dealAt = state.StolenTurn ? DrawAfterCast : acted ? Math.Min(actsEnd, turnStartAt + HandWhilePowers) : turnStartAt;
            dealPlan.Clear(); for (var j = 0; j < state.Hand.Count - motion.Count; j++) dealPlan.Add(dealAt + j * CardDeal.DealStagger);
            var loose = state.SideBlows.Where(b => b.Phase == BlowPhase.TurnStart && !told.Contains(b.Volley)).ToList();
            var looseEnd = TellBlows(loose, (acted ? actsEnd : dealAt) + 0.15f, BeforeOf);
            var mended = state.Mended - state.PowerActs.Aggregate(Big.Zero, (sum, a) => sum + a.Healed) - state.EnemyLog.Aggregate(Big.Zero, (sum, a) => sum + a.GiftHeal);   // what a relic or a status gave back
            if (mended > 0 && playerRect.HasValue) { fx.AddGain(playerRect.Value, mended, HealText, "heal", null, turnStartAt + 0.1f); combatFx.Rise(HeroArea, turnStartAt + 0.1f, CombatFx.Toxic); }
            TellMade(state.MadeCards.Where(m => m.Actor < 0 && m.Phase != BlowPhase.Play), loose.Count > 0 ? looseEnd : dealAt + 0.1f, (DrawX + 34, DrawY - 34));
            if (acted) enemyPhase = Math.Max(enemyPhase, actsEnd); if (loose.Count > 0) enemyPhase = Math.Max(enemyPhase, looseEnd + 0.1f);
            Big ThrownAt(string id) { Big sum = 0; foreach (var b in state.SideBlows) if (b.Phase == BlowPhase.TurnStart && b.EnemyId == id) sum += b.Lost; return sum; }
            ShowDeathEvents(turnStartAt - 0.1f); ShowThirst(turnStartAt); AnnounceReactions(turnStartAt + 0.2f);
            if (state.ManaExhausted > 0) fx.AddText(ManaCx, ManaCy - ManaR - 14, "Agotamiento −" + state.ManaExhausted, FrostText, 1.3f, turnStartAt);
            ShowUnique(0.2f, turnStartAt, before, id => actedAt.TryGetValue(id, out var t) ? t : (float?)null);
            // what the fused powers and a comet took as her turn began is shown when their bolts land
            var fusionLoss = new Dictionary<string, Big>();
            foreach (var s in state.FusionStrikes) { fusionLoss.TryGetValue(s.EnemyId, out var sum); fusionLoss[s.EnemyId] = sum + s.HpLost; }
            foreach (var e in state.UniqueEvents) if (e.Kind == "comet") { fusionLoss.TryGetValue(e.EnemyId, out var sum); fusionLoss[e.EnemyId] = sum + e.Amount; }
            var selfLost = state.TurnStartSelfLoss; var poisonLost = state.TurnStartPoison;
            for (var i = 0; i < before.Count; i++)
            {
                if (i >= enemyRects.Count) continue;
                var enemy = before[i]; var k = IndexOfEnemy(enemy); var old = film.Count > 0 && k >= 0 && k < last.EnemyHp.Length ? last.EnemyHp[k] : oldEnemyHps[i];
                fusionLoss.TryGetValue(enemy.Id, out var later); later += ThrownAt(enemy.Id);
                var lostNow = old - enemy.Hp - later; var at = film.Count > 0 ? turnStartAt + 0.05f : 0f;
                if (lostNow > 0 && !exploded.Contains(i)) { EnemyHit(i, lostNow, !enemy.Alive && later == 0, enemy.MaxHp, true, at); Hold(enemy.Id, lostNow, at); }
                else if (enemy.Hp + later > old && old > 0) fx.AddGain(enemyRects[i], enemy.Hp + later - old, HealText, "heal", null, at);
            }
            foreach (var i in exploded)
                if (i < enemyRects.Count)
                {
                    var at = actedAt.TryGetValue(before[i].Id, out var t) ? t : 0f; if (animsBefore.TryGetValue(i, out var gone)) cues.AddNamed(before[i].Fled ? StrikeSound(gone.Sheet, "flee") : DeathSound(gone.Sheet), at, "death"); else cues.Add(CombatCue.Death, at);
                    holdTime = Math.Max(holdTime, at + 1.2f);
                }
            ShowFusionStrikes(before, Math.Max(acted ? actsEnd : 0f, turnStartAt + (selfLost > 0 || poisonLost > 0 ? 0.35f : 0.1f)));
            SyncEnemyAnims(before);

            // what the hero lost: each enemy blow on its strike (above), then at the start of her turn the poison and her own powers'
            // costs (Sangre Hirviente, a fused part's "pierdes N de vida"), each named, never mistaken for an enemy's blow
            var dmg = oldHp - state.Hp;
            var poisonAt = turnStartAt; var selfAt = turnStartAt + (poisonLost > 0 ? 0.2f : 0f);
            var other = Big.Positive(dmg - shownSum - grudgeLost - frost - burned - zapped - poisonLost - selfLost); var otherAt = film.Count > 0 ? T : 0.2f;
            if (dmg > 0 && playerRect.HasValue)
            {
                var pr = playerRect.Value;
                if (other > 0) fx.AddHitFlash(pr, other, 0, otherAt, false, true);
                if (poisonLost > 0) { fx.AddHitFlash(pr, poisonLost, -NumberStep / 2f, poisonAt, false, true, Toxic); HeroRow("Veneno −" + poisonLost, Toxic, poisonAt, "poison"); }
                if (selfLost > 0) { fx.AddHitFlash(pr, selfLost, NumberStep / 2f, selfAt, false, true); HeroRow(SelfCostLabel() + " −" + selfLost, SelfCostInk, selfAt, "fury"); }
            }
            if (dmg > 0 && (heroHurts.Count == 0 || state.Hp <= 0 && !fallen))
            {
                var at = frost > 0 && !fallen && shownSum == 0 ? 0.05f : burned > 0 && shownSum == 0 ? emberAt : zapped > 0 && shownSum == 0 ? zapAt : other > 0 ? otherAt : poisonLost > 0 ? poisonAt : selfLost > 0 ? selfAt : 0.05f;
                HurtHero(at, state.Hp <= 0);
            }
            // her block, clangs, shatters and wounds on the strike frames; Rencor sounds with its death event
            HeroBlows(blows, oldBlock > 0);
            if (frost > 0) { cues.Add(CombatCue.Hit, 0.05f, SoundPlayer.BlowWeight(frost, state.Hero.MaxHp)); combatFx.Hurt(0.05f, 0); }
            if (burned > 0) { cues.Add(CombatCue.Hit, emberAt, SoundPlayer.BlowWeight(burned, state.Hero.MaxHp)); combatFx.Hurt(emberAt, 0); combatFx.Rise(HeroArea, emberAt, CombatFx.Ember); }
            if (zapped > 0) { cues.Add(CombatCue.Hit, zapAt, SoundPlayer.BlowWeight(zapped, state.Hero.MaxHp)); combatFx.Hurt(zapAt, 0); }
            if (other > 0 && blows.Count == 0) { cues.Add(CombatCue.Hit, otherAt, SoundPlayer.BlowWeight(other, state.Hero.MaxHp)); combatFx.Hurt(otherAt, 0); }
            if (poisonLost > 0) { cues.Add(CombatCue.Poison, poisonAt); combatFx.Hurt(poisonAt, 0); combatFx.Rise(HeroArea, poisonAt, CombatFx.Toxic, true); }
            if (selfLost > 0) { cues.Add(CombatCue.SelfWound, selfAt); combatFx.Rise(HeroArea, selfAt, CombatFx.Blood, true); }
            UpdateHeldLoss(0f);
        }

        private static readonly Rgba SelfCostInk = new Rgba(255, 150, 120);

        /// <summary>What an enemy does to itself once its move is over: the wick of the candle, the needle in the doll.</summary>
        private void TellOwnHarm(int index, EnemyState actor, IRect? rect, float at)
        {
            var action = state.EnemyLog.FirstOrDefault(a => a.Index == index); if (action == null || !rect.HasValue) return;
            if (action.WickBurned > 0) { EnemyRow(actor, rect.Value, "Pabilo −" + action.WickBurned, EmberText, at, "heat"); combatFx.Rise(rect.Value, at, CombatFx.Ember); }
            if (action.SelfHarm > 0) EnemyRow(actor, rect.Value, "Aguja −" + action.SelfHarm, BleedText, at, "shared_pain");
        }

        /// <summary>Who took her HP at the start of the turn: her powers that cost life, by name.</summary>
        private string SelfCostLabel()
        {
            var names = new List<string>();
            foreach (var p in state.InPlay)
            {
                var costs = false;
                foreach (var layer in CardFusion.LayersOf(p)) foreach (var c in layer.TurnCommands) costs |= c.Kind == CommandKind.BoilingBlood || c.Kind == CommandKind.LoseHp;
                if (p.TurnPart?.Effects != null) foreach (var layer in p.TurnPart.Effects) foreach (var c in layer.Commands) costs |= c.Kind == CommandKind.LoseHp;
                if (costs && !names.Contains(p.Name)) names.Add(p.Name);
            }
            foreach (var e in state.UniqueEvents) if (e.TurnStart && (e.Kind == "debt" || e.Kind == "cloak_out" || e.Kind == "sand" || e.Kind == "blood_quill")) names.Add(e.Kind == "debt" ? "Deuda de Sangre" : e.Kind == "sand" ? "Arena Contada" : e.Kind == "blood_quill" ? "Pluma de Sangre" : "Fuego");
            return names.Count == 0 ? "Coste de tus poderes" : names.Count == 1 ? "Coste: " + names[0] : "Coste de " + names.Count + " poderes";
        }

        /// <summary>Fused powers acting as her turn begins: from each power's badge a pink bolt flies to the enemy it picked,
        /// with its name over the badge; the hit, its sound and the HP on the enemy's bar wait for the bolt. Block from a skill
        /// part rises as her shield. Her turn (the input) starts once they are done.</summary>
        private void ShowFusionStrikes(List<EnemyState> before, float at0)
        {
            var k = 0; var last = at0;
            foreach (var s in state.FusionStrikes)
            {
                var at = at0 + FusionGap * k++; last = at;
                var from = BadgeOf(s.Power) ?? CastFrom;
                fx.AddText(from.x, from.y - 28, s.Power.Name, FusionText, 1.2f, at - FusionFlight);
                var vi = before.FindIndex(e => e.Id == s.EnemyId);
                if (vi >= 0 && vi < enemyRects.Count)
                {
                    var rect = enemyRects[vi];
                    combatFx.Bolt(from, Mid(rect), at, FusionFlight, CombatFx.Fusion);
                    if (s.HpLost > 0)
                    {
                        combatFx.Slash(rect, at, CombatFx.Fusion);
                        EnemyHit(vi, s.HpLost, s.Killed, before[vi].MaxHp, true, at);
                        Hold(s.EnemyId, s.HpLost, at);
                    }
                    else combatFx.Impact(Mid(rect), at, CombatFx.Fusion);
                }
                if (s.BlockGained > 0 && playerRect.HasValue)
                {
                    fx.AddBlockFlash(playerRect.Value, s.BlockGained, false, at);
                    combatFx.Shield(HeroFront, at, CombatFx.ShieldMode.Gain);
                    cues.Add(CombatCue.Block, at);
                }
            }
            foreach (var e in state.UniqueEvents)   // Cometa Lejano: its number waits for the fall
            {
                if (e.Kind != "comet") continue;
                var vi = before.FindIndex(x => x.Id == e.EnemyId); var at = at0 + CometFlight + FusionGap * k++; last = at;
                if (vi < 0 || vi >= enemyRects.Count || e.Amount <= 0) continue;
                EnemyHit(vi, e.Amount, !before[vi].Alive, before[vi].MaxHp, true, at); Hold(e.EnemyId, e.Amount, at);
            }
            if (k > 0) enemyPhase = Math.Max(enemyPhase, last + 0.2f);
        }
    }
}
