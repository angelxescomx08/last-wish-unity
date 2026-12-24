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
            foreach (var key in staleKeys) motion.Remove(key);
            staleKeys.Clear(); foreach (var key in deals.Keys) if (!liveKeys.Contains(key)) staleKeys.Add(key);
            foreach (var key in staleKeys) deals.Remove(key);
            float dx, dy;
            if (discPileRect.HasValue) { dx = discPileRect.Value.CenterX; dy = discPileRect.Value.CenterY; } else { dx = DiscardX + 40; dy = DiscardY + 40; }
            foreach (var ghost in leaving)
            {
                var p = ghost.Pose; ghost.Age += dt;
                p.X += (dx - p.X) * k; p.Y += (dy - p.Y) * k; p.Scale += (0.25f - p.Scale) * k; p.Angle += (0f - p.Angle) * k;
            }
            leaving.RemoveAll(g => g.Age >= LeaveSeconds);
        }

        private CardPose HeldPose()
        {
            var held = HeldIndex();
            if (!held.HasValue) return null;
            return motion.TryGetValue(state.Hand[held.Value], out var p) ? p : TargetPoses()[held.Value];
        }

        // ------------------------------------------------------------------ playing a card
        private int[] HpView() { var a = new int[EnemyCount]; for (var i = 0; i < a.Length; i++) a[i] = E(i).Hp; return a; }
        private int[] ToView(int[] domain, int[] fallback = null)
        {
            if (domain == null) return fallback ?? Array.Empty<int>();
            var a = new int[EnemyCount];
            for (var i = 0; i < a.Length; i++) a[i] = view[i] < domain.Length ? domain[view[i]] : 0;
            return a;
        }

        private void DoPlayCard(int cardIdx, int? targetView)
        {
            var oldHp = HpView();
            var oldBlk = new int[EnemyCount]; for (var i = 0; i < oldBlk.Length; i++) oldBlk[i] = E(i).Block;
            var oldStatus = new List<int[]>(); for (var i = 0; i < EnemyCount; i++) oldStatus.Add(CombatLog.Snapshot(E(i)));
            var oldSets = StatusesNow(); var oldHero = CopyOf(state.HeroStatuses); var oldMana = state.Mana;
            var oldBlock = state.Block;
            var played = cardIdx >= 0 && cardIdx < state.Hand.Count ? state.Hand[cardIdx] : null;
            var isAttack = played != null && ReadyDamage(played) > 0;
            play.Cancel();
            CardPose playedPose = null;
            if (played != null) motion.TryGetValue(played, out playedPose);
            var bonuses = played != null ? Bonuses(played) : (BigInteger.Zero, 0L);
            var cost = played != null ? Math.Min(state.Mana, state.CardCost(played)) : 0;     // power telemetry: mana paid (the Moneda de Sangre pays the rest with life)
            var names = new List<string>(); var before = new List<EnemyState>();
            var planned = new List<EnemyIntent>();
            for (var i = 0; i < EnemyCount; i++) { names.Add(E(i).Definition.Name); before.Add(E(i)); planned.Add(E(i).Intent); }

            var result = state.Play(cardIdx, Domain(targetView));
            if (!result.Success) { ShowError(result.Message); return; }
            feedbackTime = 0f;
            hoveredCard = null;
            Sound.PlayCardPlay();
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
            PlanDraws(result, action);
            if (result.Combo && playerRect.HasValue)
                fx.AddText(playerRect.Value.CenterX, playerRect.Value.Y - 10, result.ComboTimes > 1 ? "¡COMBO ×" + result.ComboTimes + "!" : "¡COMBO!", new Rgba(90, 235, 180), result.ComboTimes > 1 ? 1.5f : 1.1f);
            if (result.Combo && result.ComboTimes > 1) powerBar.Flash("r_sombra_gemela");
            var shownCount = result.Combo ? 1 : 0;
            foreach (var (flag, label, color) in new[] { (result.Singular, "¡SINGULAR!", new Rgba(185, 140, 255)), (result.Void, "¡VACÍO!", new Rgba(90, 170, 255)),
                (result.Spoil, "¡DESPOJO!", new Rgba(240, 150, 60)), (result.Reaction, "¡REACCIÓN!", new Rgba(255, 130, 205)) })
                if (flag && playerRect.HasValue) { fx.AddText(playerRect.Value.CenterX, playerRect.Value.Y - 10 - 24 * shownCount, label, color, 1.1f); shownCount++; }
            AnnounceReactions(isAttack ? ReactionDelay : spell ? spellAt : 0.1f);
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
                fx.AddText(HeroCenter.x, HeroCenter.y - 50, "Poder: " + played.Name, fused ? FusionText : PowerInk, 1.4f, 0.1f);
            }

            if (result.Casts > 1 && played != null)
            {
                var start = playedPose != null ? new CardPose(playedPose.X, playedPose.Y, playedPose.Scale, playedPose.Angle) : new CardPose(640f, 600f, 1f, 0f);
                sequence = new Sequence { Card = played, Dmg = bonuses.Item1, Blk = bonuses.Item2, Result = result, Attack = isAttack, Action = action, Start = start, PrevBlock = oldBlock, PrevHp = (int[])oldHp.Clone(),
                    PrevStatuses = oldSets, PrevHero = oldHero };
                shownEnemies = new List<(int, int)>(); for (var i = 0; i < oldHp.Length; i++) shownEnemies.Add((oldHp[i], oldBlk[i]));
                shownPlayerBlock = oldBlock;
                // statuses and mana also wait for their cast (a golden Tormenta de Veneno: 5, then 10)
                shownStatuses = oldSets; shownHeroStatuses = oldHero; shownMana = Math.Max(0, oldMana - cost);
                return;
            }
            if (played != null && playedPose != null)
                leaving.Add(new Leaving { Card = played, Pose = new CardPose(playedPose.X, playedPose.Y, playedPose.Scale, playedPose.Angle), Dmg = bonuses.Item1, Blk = bonuses.Item2 });
            PlayHeroAction(action);
            if (blockGained > 0 && playerRect.HasValue)
            {
                fx.AddBlockFlash(playerRect.Value, blockGained, heroFx == null);
                combatFx.Shield(HeroFront, 0.06f, CombatFx.ShieldMode.Gain);   // the block is hers: a shield rises in front of her
                Sound.PlayBlock();
            }
            var delay = heroAction == "attack" && heroFx != null ? heroSheets.StrikeSeconds : spell ? spellAt : 0f;
            for (var i = 0; i < Math.Min(oldHp.Length, EnemyCount); i++)
            {
                var dmg = oldHp[i] - E(i).Hp;
                if (dmg > 0 && i < enemyRects.Count) { HeroStrike(enemyRects[i], delay, isAttack, false); EnemyHit(i, dmg, !E(i).Alive, E(i).MaxHp, true, delay, true); }
                else if ((isAttack || spell) && i < oldBlk.Length && E(i).Block < oldBlk[i])   // its block took it all
                {
                    if (i < enemyRects.Count) HeroStrike(enemyRects[i], delay, isAttack, true);
                    cues.Add(CombatCue.EnemyGuard, delay);
                }
                else if (spell && afflicted[i] && i < enemyRects.Count) HeroStrike(enemyRects[i], delay, false, false);   // a curse she throws
            }
            AnnounceStatusGains(oldSets, StatusesNow(), delay);
            AnnounceHeroGains(oldHero, state.HeroStatuses, delay);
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
        private void AnnounceStatusGains(StatusSet[] before, StatusSet[] after, float delay)
        {
            if (after == null) return;
            var g = Game.Data.Glossary;
            for (var i = 0; i < after.Length && i < enemyRects.Count && i < EnemyCount; i++)
            {
                var now = after[i]; if (now == null) continue;
                var was = before != null && i < before.Length ? before[i] : null;
                var rect = enemyRects[i]; var row = 0; var poisoned = false;
                foreach (var kind in now.Active)
                {
                    var gain = (long)now[kind] - (was != null ? was[kind] : 0);
                    if (gain <= 0 || kind == StatusKind.Frozen) continue;
                    var name = g.StatusName.TryGetValue(kind, out var n) ? n : kind.ToString();
                    if (g.IsBuffStatus(name)) continue;
                    fx.AddText(rect.CenterX, rect.Y + 50 + StatusLabelStep * row, "+" + gain + " " + name, StatusInk(g, kind), 1.1f, delay + 0.08f * row, g.StatusIconOf(name));
                    poisoned |= kind == StatusKind.Poison; row++;
                }
                if (row > 0) combatFx.Rise(rect, delay + 0.04f, poisoned ? CombatFx.Toxic : CombatFx.Curse, true);   // it is weakened: arrows sink round it
            }
        }

        /// <summary>"+1 Fuerza" over the hero for what a card (or one cast) gave her.</summary>
        private void AnnounceHeroGains(StatusSet before, StatusSet after, float delay)
        {
            if (after == null || !playerRect.HasValue) return;
            var g = Game.Data.Glossary; var r = playerRect.Value; var row = 0; bool buffed = false, cursed = false;
            foreach (var kind in after.Active)
            {
                var gain = (long)after[kind] - (before != null ? before[kind] : 0);
                if (gain <= 0) continue;
                var name = g.StatusName.TryGetValue(kind, out var n) ? n : kind.ToString();
                var buff = g.IsBuffStatus(name);
                fx.AddText(r.CenterX, r.Y + 40 + StatusLabelStep * row, "+" + gain + " " + name, buff ? StrengthText : DebuffText, 1.1f, delay + 0.08f * row, g.StatusIconOf(name, buff));
                buffed |= buff; cursed |= !buff; row++;
            }
            if (buffed) { cues.Add(CombatCue.Buff, delay + 0.05f); combatFx.Rise(HeroArea, delay + 0.05f, CombatFx.Gold); }   // she grows stronger: arrows rise round her
            if (cursed) combatFx.Rise(HeroArea, delay + 0.05f, CombatFx.Curse, true);
        }
        private const int StatusLabelStep = 22;

        private static readonly Rgba ThornText = new Rgba(255, 150, 110), ParryText = new Rgba(120, 240, 220), StrengthText = new Rgba(255, 190, 90),
            BleedText = new Rgba(235, 70, 80), VanishText = new Rgba(200, 170, 255), FrostText = new Rgba(150, 215, 255), ClockText = new Rgba(235, 205, 120), EmberText = new Rgba(255, 150, 60);

        /// <summary>Ansia de Sangre since the last card or end of turn: "+N Fuerza" over each thirsty enemy.</summary>
        private void ShowThirst(float delay)
        {
            foreach (var (id, strength) in state.ThirstFeeds)
            {
                var rect = RectOfEnemy(id);
                if (rect.HasValue) fx.AddText(rect.Value.CenterX, rect.Value.Y - 8, "+" + strength + " Fuerza", BleedText, 1.2f, delay);
                log.Effect(state.Turn, "strength", NameOfEnemy(id) + " gana " + strength + " de Fuerza", new[] { "Ansia de Sangre: has perdido vida este turno." }, null);
            }
        }

        private IRect? RectOfEnemy(string id)
        {
            for (var i = 0; i < EnemyCount && i < enemyRects.Count; i++) if (E(i).Id == id) return enemyRects[i];
            return null;
        }
        private string NameOfEnemy(string id) { foreach (var e in state.Enemies) if (e.Id == id) return e.Definition.Name; return ""; }

        /// <summary>Floating label, history title and icon of each kind of non-attack hit on the hero.</summary>
        private static (string label, string title, string icon) HeroHitText(string kind)
        {
            switch (kind)
            {
                case "thorns": return ("Pinchos", "Pinchos de ", "damage");
                case "reflect": return ("¡Reflejo!", "Reflejo de ", "void");
                case "bleed": return ("Sangrado", "Sangrado", "fury");
                default: return ("¡Réplica!", "Réplica de ", "damage");
            }
        }

        /// <summary>
        /// Pinchos / Réplica / Reflejo / Sangrado hits on the hero, Desvío, Vigilancia, cut heads, Ansia de Sangre and death
        /// effects (returned cards, Carroña, Rencor, vanished Ilusiones) of a card.
        /// </summary>
        private void ShowExpansionPlay(PlayResult result, float delay)
        {
            var hitDelay = delay + 0.25f; var lostTotal = 0; var k = 0;
            var blows = new List<Blow>();
            foreach (var (id, lost, kind) in result.HeroHits)
            {
                var source = kind == "bleed" ? null : RectOfEnemy(id);   // Pinchos, Réplica, Reflejo come back from the enemy
                if (lost > 0 || kind != "bleed") blows.Add(new Blow(hitDelay + 0.07f * blows.Count, lost, source.HasValue ? Mid(source.Value) : ((float, float)?)null));
                var (label, title, icon) = HeroHitText(kind);
                if (playerRect.HasValue)
                {
                    var pr = playerRect.Value;
                    fx.AddText(pr.CenterX, pr.Y - 20 - 22 * k, label, kind == "bleed" ? BleedText : ThornText, 1.1f, hitDelay);
                    if (lost > 0) fx.AddHitFlash(pr, lost, (k - (result.HeroHits.Count - 1) / 2f) * NumberStep, hitDelay, false, true);
                }
                log.Effect(state.Turn, icon, kind == "bleed" ? title : title + NameOfEnemy(id), new[] { lost > 0 ? "Pierdes " + lost + " de vida." : kind == "bleed" ? "No pierdes vida." : "Tu escudo lo para." }, null);
                lostTotal += lost; k++;
            }
            if (lostTotal > 0) { pendingHeroHurt = hitDelay; pendingHeroName = state.Hp > 0 ? "hurt" : "death"; }
            HeroBlows(blows, false);
            foreach (var pair in result.HeadsCut)
            {
                var rect = RectOfEnemy(pair.Key);
                if (rect.HasValue) fx.AddText(rect.Value.CenterX, rect.Value.Y - 30, pair.Value > 1 ? "¡" + pair.Value + " cabezas cortadas!" : "¡Cabeza cortada!", StrengthText, 1.3f, delay);
                log.Effect(state.Turn, "attack_3", "Le cortas " + (pair.Value > 1 ? pair.Value + " cabezas" : "una cabeza") + " a " + NameOfEnemy(pair.Key),
                    new[] { "Un golpe de " + Floor2Rules.HeadCut + " o más le corta una cabeza: muerde una vez menos." }, null);
            }
            ShowThirst(delay + 0.3f);
            foreach (var pair in result.Parried)
            {
                var rect = RectOfEnemy(pair.Key);
                if (rect.HasValue) fx.AddText(rect.Value.CenterX, rect.Value.Y - 30, pair.Value > 1 ? "¡Desvío x" + pair.Value + "!" : "¡Desvío!", ParryText, 1.2f, delay);
            }
            foreach (var id in result.VigilGains)
            {
                var rect = RectOfEnemy(id);
                if (rect.HasValue) fx.AddText(rect.Value.CenterX, rect.Value.Y - 8, "+1 Fuerza", StrengthText, 1.1f, delay + 0.2f);
                log.Effect(state.Turn, "combo", NameOfEnemy(id) + " gana 1 de Fuerza", new[] { "Vigilancia: castiga jugar muchas cartas en un turno." }, null);
            }
            foreach (var pair in result.RageGains)
            {
                var rect = RectOfEnemy(pair.Key);
                if (rect.HasValue) fx.AddText(rect.Value.CenterX, rect.Value.Y - 8, "+" + pair.Value + " Fuerza (Cólera)", StrengthText, 1.1f, delay + 0.2f);
                log.Effect(state.Turn, "fury", NameOfEnemy(pair.Key) + " gana " + pair.Value + " de Fuerza",
                    new[] { "Cólera: cada golpe que le quita vida lo enfurece hasta el final de su siguiente acción." }, null);
            }
            ShowForgePlay(result, delay);
            ShowDeathEvents(delay + 0.4f);
        }

        /// <summary>Floor 4 after a card: weapons worn or broken, rebirths, Costra, Presión and the Ascuas of Piel Ardiente.</summary>
        private void ShowForgePlay(PlayResult result, float delay)
        {
            foreach (var pair in result.WeaponWorn)
            {
                var broken = false; foreach (var e in state.Enemies) broken |= e.Id == pair.Key && e.Statuses[StatusKind.Weapon] <= 0;
                var rect = RectOfEnemy(pair.Key);
                if (rect.HasValue) fx.AddText(rect.Value.CenterX, rect.Value.Y - 30, broken ? "¡Arma rota!" : "−" + pair.Value + " Arma", broken ? ParryText : StrengthText, broken ? 1.6f : 1.1f, delay + 0.1f);
                if (broken) log.Effect(state.Turn, "attack_3", "Rompes el arma de " + NameOfEnemy(pair.Key), new[] { "Su próximo ataque será con los puños." }, null);
            }
            foreach (var id in result.Reborn)
            {
                var rect = RectOfEnemy(id);
                if (rect.HasValue)
                {
                    fx.AddText(rect.Value.CenterX, rect.Value.Y - 34, "¡Renace!", EmberText, 1.8f, delay + 0.2f);
                    combatFx.Rise(rect.Value, delay + 0.2f, CombatFx.Ember);
                }
                log.Effect(state.Turn, "ritual", NameOfEnemy(id) + " renace", new[] { "Rescoldo: vuelve con el 40 % de su vida. En su turno se levantará de sus cenizas." }, null);
            }
            foreach (var pair in result.CrustGains)
            {
                var rect = RectOfEnemy(pair.Key);
                if (rect.HasValue) fx.AddText(rect.Value.CenterX, rect.Value.Y - 8, "+" + pair.Value + " escudo (Costra)", ClockText, 1.2f, delay + 0.2f);
                log.Effect(state.Turn, "earth", NameOfEnemy(pair.Key) + " gana " + pair.Value + " de escudo", new[] { "Costra: has repetido una carta este turno." }, null);
            }
            foreach (var id in result.PressureLost)
            {
                var rect = RectOfEnemy(id);
                if (rect.HasValue) fx.AddText(rect.Value.CenterX, rect.Value.Y - 8, "−1 Presión", ParryText, 1.1f, delay + 0.2f);
            }
            if (result.EmbersGained > 0) ShowEmbersGained(result.EmbersGained, delay + 0.3f, "Piel Ardiente: tocarlo quema.");
        }

        private void ShowEmbersGained(int amount, float at, string why)
        {
            if (playerRect.HasValue) fx.AddText(playerRect.Value.CenterX, playerRect.Value.Y - 20, "+" + amount + (amount == 1 ? " Ascua" : " Ascuas"), EmberText, 1.2f, at);
            log.Effect(state.Turn, "fire", "Te quedan " + amount + (amount == 1 ? " Ascua más" : " Ascuas más"), new[] { why }, null);
        }

        private void ShowDeathEvents(float delay)
        {
            var grudgeLost = 0; var g = 0;
            foreach (var ev in state.DeathEvents)
            {
                if (ev.Dispelled)
                {
                    var rect = RectOfEnemy(ev.EnemyId);
                    if (rect.HasValue) fx.AddText(rect.Value.CenterX, rect.Value.Y - 20, "¡Se desvanece!", VanishText, 1.2f, delay);
                }
                if (ev.GrudgeDamage > 0)
                {
                    if (playerRect.HasValue)
                    {
                        var pr = playerRect.Value;
                        fx.AddText(pr.CenterX, pr.Y - 40 - 22 * g, "¡Rencor!", ThornText, 1.2f, delay);
                        if (ev.GrudgeLost > 0) fx.AddHitFlash(pr, ev.GrudgeLost, g * 18, delay, false, true);
                    }
                    log.Effect(state.Turn, "lethal", "Rencor de " + NameOfEnemy(ev.EnemyId), new[] { ev.GrudgeLost > 0 ? "Al morir te hace " + ev.GrudgeDamage + ": pierdes " + ev.GrudgeLost + " de vida." : "Al morir te hace " + ev.GrudgeDamage + ": tu escudo lo para." }, null);
                    grudgeLost += ev.GrudgeLost; g++;
                }
                if (ev.EmbersLeft > 0) ShowEmbersGained(ev.EmbersLeft, delay, "La última chispa de " + NameOfEnemy(ev.EnemyId) + ".");
                if (ev.ReturnedCards.Count > 0)
                {
                    fx.AddText(DiscardX + 30, DiscardY - 20, "+" + ev.ReturnedCards.Count + (ev.ReturnedCards.Count == 1 ? " carta" : " cartas"), HealText, 1.2f, delay);
                    log.Effect(state.Turn, "cards", "Recuperas " + string.Join(", ", ev.ReturnedCards), new[] { "Vuelven a tu descarte desde el buche de " + NameOfEnemy(ev.EnemyId) + "." }, null);
                }
                foreach (var (feeder, strength, healed) in ev.Carrion)
                {
                    var rect = RectOfEnemy(feeder);
                    if (rect.HasValue) fx.AddText(rect.Value.CenterX, rect.Value.Y - 8, "+" + strength + " Fuerza" + (healed > 0 ? " +" + healed : ""), StrengthText, 1.2f, delay);
                    log.Effect(state.Turn, "fury", NameOfEnemy(feeder) + " se ceba", new[] { "Carroña: gana " + strength + " de Fuerza y se cura " + healed + "." }, null);
                }
            }
            if (grudgeLost > 0 && !pendingHeroHurt.HasValue) { pendingHeroHurt = delay; pendingHeroName = state.Hp > 0 ? "hurt" : "death"; }
            if (grudgeLost > 0) HeroBlows(new List<Blow> { new Blow(delay, grudgeLost) }, false);
        }

        /// <summary>HP the hero lost to Rencor in the deaths of the last card or enemy turn.</summary>
        private int GrudgeLostNow() { var n = 0; foreach (var ev in state.DeathEvents) n += ev.GrudgeLost; return n; }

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
        private void PlanDraws(PlayResult result, string action)
        {
            var plan = new List<float>();
            var drawn = result.CastDrawn.Count > 0 ? result.CastDrawn : new List<int> { 0 };
            for (var k = 0; k < drawn.Count; k++)
            {
                var at = result.Casts > 1 ? CastTime(k, action) + DrawAfterGoldenCast : DrawAfterCast;
                for (var j = 0; j < drawn[k]; j++) plan.Add(at + j * CardDeal.DealStagger);
            }
            dealPlan.Clear(); dealPlan.AddRange(plan);
        }

        private float CastTime(int k, string action = null)
        {
            if (action == null && sequence != null) action = sequence.Action;
            var duration = action != null ? HeroSeconds(action) : 0f;
            return CastIntro + k * Math.Max(CastGap, duration + 0.04f);
        }

        private void AdvanceSequence(float dt)
        {
            var seq = sequence; if (seq == null) return;
            seq.T += dt;
            seq.Pulse = Math.Max(0f, seq.Pulse - dt * 3f);
            var result = seq.Result;
            while (seq.Fired < result.Casts && seq.T >= CastTime(seq.Fired)) { FireCast(seq.Fired); seq.Fired++; }
            var outro = Math.Max(CastOutro, HeroSeconds(seq.Action) + 0.04f);
            if (seq.T >= CastTime(result.Casts - 1) + outro)
            {
                leaving.Add(new Leaving { Card = seq.Card, Pose = new CardPose(CastStage.x, CastStage.y, 0.95f, 0f), Dmg = seq.Dmg, Blk = seq.Blk });
                sequence = null; shownEnemies = null; shownPlayerBlock = null; shownStatuses = null; shownHeroStatuses = null; shownMana = null;
            }
        }

        private void FireCast(int k)
        {
            var seq = sequence; var result = seq.Result; var n = result.Casts;
            var (x, y) = CastStage;
            seq.Pulse = 1f;
            bursts.Burst(x, y, 26 + 14 * k, Gold, (120f, 420f), null, (0.4f, 0.9f), (2f, 5f), ParticleStyle.Square, 2.5f, 0f, 40f);
            bursts.Burst(x, y, 16, Gold2, (250f, 520f), null, (0.2f, 0.4f), (1.5f, 2.5f), ParticleStyle.Spark, 3.0f, 0f, 30f);
            bursts.Burst(x, y, 6, Gold3, (10f, 80f), null, (0.4f, 0.7f), (20f, 34f), ParticleStyle.Glow, 3.0f, 0f, 20f);
            fx.AddText(x, y - 120, "Lanzamiento " + (k + 1) + "/" + n, new Rgba(255, 214, 90), 0.9f);
            if (k > 0)
            {
                Sound.PlayCardPlay();
                if (playerRect.HasValue) fx.AddText(playerRect.Value.CenterX, playerRect.Value.Y - 34, "¡x" + (k + 1) + "!", new Rgba(255, 210, 80), 1.0f);
            }
            var block = k < result.CastPlayerBlock.Count ? result.CastPlayerBlock[k] : seq.PrevBlock;
            var gained = block - seq.PrevBlock;
            seq.PrevBlock = block; shownPlayerBlock = block;
            PlayHeroAction(seq.Action);
            if (gained > 0 && playerRect.HasValue) { fx.AddBlockFlash(playerRect.Value, gained); combatFx.Shield(HeroFront, 0.06f, CombatFx.ShieldMode.Gain); Sound.PlayBlock(); }
            var hpAfter = k < result.CastEnemyHp.Count ? ToView(result.CastEnemyHp[k]) : Array.Empty<int>();
            var blkAfter = k < result.CastEnemyBlock.Count ? ToView(result.CastEnemyBlock[k]) : Array.Empty<int>();
            var shownBefore = shownEnemies;
            var hits = k < result.CastHits.Count ? ToView(result.CastHits[k]) : Array.Empty<int>();
            bool BlockOnly(int i) => hits[i] <= 0 && shownBefore != null && i < shownBefore.Count && i < blkAfter.Length && blkAfter[i] < shownBefore[i].Item2;
            var struck = false; for (var i = 0; i < hits.Length; i++) struck |= hits[i] > 0 || BlockOnly(i);
            var spell = !seq.Attack && seq.Action == "cast" && struck && heroFx != null;   // a golden spell: each cast's bolt leaves on the release
            var delay = seq.Attack && heroFx != null ? heroSheets.StrikeSeconds : spell ? heroFx.CastSeconds + SpellFlight : 0f;
            if (hpAfter.Length > 0 && blkAfter.Length > 0)
            {
                shownEnemies = new List<(int, int)>();
                for (var i = 0; i < Math.Min(hpAfter.Length, blkAfter.Length); i++) shownEnemies.Add((hpAfter[i], blkAfter[i]));
            }
            for (var i = 0; i < hits.Length; i++)
                if (hits[i] > 0 && i < enemyRects.Count)
                {
                    var killed = i < hpAfter.Length && hpAfter[i] <= 0 && 0 < seq.PrevHp[i];
                    HeroStrike(enemyRects[i], delay, seq.Attack, false);
                    EnemyHit(i, hits[i], killed, i < EnemyCount ? E(i).MaxHp : hits[i], false, delay, true);
                }
                else if ((seq.Attack || spell) && BlockOnly(i))
                {
                    if (i < enemyRects.Count) HeroStrike(enemyRects[i], delay, seq.Attack, true);
                    cues.Add(CombatCue.EnemyGuard, delay);   // this cast only took block
                }
            if (hpAfter.Length > 0) seq.PrevHp = hpAfter;
            if (k < result.CastEnemyStatuses.Count)
            {
                var statuses = StatusView(result.CastEnemyStatuses[k]);
                AnnounceStatusGains(seq.PrevStatuses, statuses, delay);
                seq.PrevStatuses = statuses; shownStatuses = statuses;
            }
            if (k < result.CastHeroStatuses.Count)
            {
                var hero = result.CastHeroStatuses[k];
                AnnounceHeroGains(seq.PrevHero, hero, delay);
                seq.PrevHero = hero; shownHeroStatuses = hero;
            }
            if (k < result.CastMana.Count) shownMana = result.CastMana[k];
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
        private void AnnounceReactions(float delay = 0f)
        {
            var g = Game.Data.Glossary;
            var perEnemy = new Dictionary<string, int>();
            foreach (var ev in state.Reactions)
            {
                var i = ViewOfId(ev.EnemyId);
                if (!i.HasValue || i.Value >= enemyRects.Count) continue;
                perEnemy.TryGetValue(ev.EnemyId, out var n); perEnemy[ev.EnemyId] = n + 1;
                var rect = enemyRects[i.Value];
                var at = delay + 0.55f * n;
                reactionShow.Add((rect.CenterX, rect.CenterY - 10), ev.Kind, ev.First, ev.Second, CombatLog.ReactionSummary(ev.Kind, ev.Stacks), at);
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
        }

        private void AnnounceActions(IReadOnlyList<EnemyAction> actions, Dictionary<int, EnemyIntent> intents, Dictionary<int, string> names, Func<int, int?> toView)
        {
            banners.Clear();
            var k = 0;
            foreach (var action in actions)
            {
                var v = toView(action.Index);
                if (!v.HasValue || !intents.ContainsKey(v.Value)) continue;
                var (icon, title, detail) = ActionBanners.Describe(Game.Data.Glossary, names.TryGetValue(v.Value, out var nm) ? nm : "", intents[v.Value], action);
                banners.Add(icon, title, detail, 0.12f * k); k++;
            }
        }

        /// <summary>What an enemy's action did besides its blows; <paramref name="from"/> is where the enemy stands (its curses
        /// fly from there to the hero).</summary>
        private void AnnounceExtras(EnemyAction action, float at, (float x, float y)? from = null)
        {
            if (!playerRect.HasValue) return;
            var g = Game.Data.Glossary;
            float x = playerRect.Value.CenterX + 60, y = playerRect.Value.Y + 70;
            if (action.Debuffs.Count > 0 || action.Cards.Count > 0)
            {
                // a curse on the hero: a violet streak from the enemy, then arrows sink round her
                if (from.HasValue) combatFx.Bolt(from.Value, HeroChest, at + 0.1f, 0.22f, CombatFx.Curse);
                combatFx.Rise(HeroArea, at + 0.1f, action.Cards.Count > 0 && action.Debuffs.Count == 0 ? CombatFx.Toxic : CombatFx.Curse, true);
            }
            if (action.Debuffs.Count > 0) cues.Add(CombatCue.Debuff, at + 0.1f);
            for (var j = 0; j < action.Debuffs.Count; j++)
            {
                var d = action.Debuffs[j];
                fx.AddText(x, y - 18 * j, (g.StatusName.TryGetValue(d.Kind, out var nm) ? nm : d.Kind.ToString()) + " " + d.Amount, DebuffText, 1.3f, at + 0.1f * j);
            }
            for (var j = 0; j < action.Cards.Count; j++)
            {
                var c = action.Cards[j];
                fx.AddText(x, y - 18 * (action.Debuffs.Count + j), "+" + c.Count + " " + (CardNamesEs.TryGetValue(c.Id, out var cn) ? cn : c.Id), Toxic, 1.4f, at + 0.15f);
            }
            if (action.WoundUp != null)
            {
                var maker = RectOfEnemy(action.WoundUp);
                if (maker.HasValue) fx.AddText(maker.Value.CenterX, maker.Value.Y - 8, "+1 Cuerda", ClockText, 1.1f, at + 0.2f);
            }
            if (action.Armed != null)
            {
                var smith = RectOfEnemy(action.Armed);
                if (smith.HasValue) fx.AddText(smith.Value.CenterX, smith.Value.Y - 8, "+1 Arma", ClockText, 1.1f, at + 0.2f);
            }
            if (action.Rewound > 0 || action.RageSpent > 0)
            {
                var actor = action.Index >= 0 && action.Index < state.Enemies.Count ? state.Enemies[action.Index] : null;
                var rect = actor != null ? RectOfEnemy(actor.Id) : null;
                if (rect.HasValue && action.Rewound > 0) fx.AddText(rect.Value.CenterX, rect.Value.Y - 30, "¡Rebobina! +" + action.Rewound, ClockText, 1.4f, at + 0.1f);
            }
            if (action.RitualStrength > 0 || action.DevouredStrength > 0)
            {
                var actor = action.Index >= 0 && action.Index < state.Enemies.Count ? state.Enemies[action.Index] : null;
                var rect = actor != null ? RectOfEnemy(actor.Id) : null;
                if (rect.HasValue)
                {
                    if (action.DevouredStrength > 0) fx.AddText(rect.Value.CenterX, rect.Value.Y - 30, "¡Ofrenda! +" + action.DevouredStrength + " Fuerza", BleedText, 1.4f, at + 0.1f);
                    if (action.RitualStrength > 0) fx.AddText(rect.Value.CenterX, rect.Value.Y - 8, "+" + action.RitualStrength + " Fuerza (Rito)", StrengthText, 1.2f, at + 0.35f);
                }
            }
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
        private void HeroStrike(IRect r, float at, bool melee, bool blockOnly)
        {
            combatFx.Bolt(melee ? StrikeFrom : CastFrom, Mid(r), at, melee ? BlowFlight : SpellFlight, HeroPalette);
            if (blockOnly) combatFx.Impact(Mid(r), at, CombatFx.Ward);
            else if (melee) combatFx.Slash(r, at, HeroPalette);
            else combatFx.Impact(Mid(r), at, HeroPalette);
        }

        /// <summary>One blow on the hero: when it lands, how much HP it took and where it came from (null: no attacker shown).</summary>
        private readonly struct Blow
        {
            public readonly float T; public readonly int Lost; public readonly (float x, float y)? From;
            public Blow(float t, int lost, (float x, float y)? from = null) { T = t; Lost = lost; From = from; }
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
                    fx.AddText(HeroFront.x, HeroFront.y - 50, "¡Bloqueado!", HeldInk, 0.9f, b.T, "block");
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
            if (heldLoss.Count == 0)
            {
                if (heldShown) { heldShown = false; heldClock = 0; if (sequence == null) shownEnemies = null; }
                return;
            }
            heldClock += dt;
            heldLoss.RemoveAll(h => h.at <= heldClock);
            if (sequence != null) return;
            if (heldLoss.Count == 0) { heldShown = false; heldClock = 0; shownEnemies = null; return; }
            heldView.Clear();
            for (var i = 0; i < EnemyCount; i++)
            {
                var e = E(i); var extra = 0;
                foreach (var h in heldLoss) if (h.id == e.Id) extra += h.lost;
                heldView.Add((e.Hp + extra, e.Block));
            }
            shownEnemies = heldView; heldShown = true;
        }
        private readonly List<(int, int)> heldView = new List<(int, int)>();

        /// <summary>The badge of <paramref name="power"/> under the hero (where its turn part leaves from), if it is shown.</summary>
        private (float x, float y)? BadgeOf(CardDefinition power)
        {
            foreach (var b in powerBar.Badges) if (b.Card.Id == power.Id) return (b.Rect.CenterX, b.Rect.CenterY);
            return null;
        }

        /// <summary>Enemy <paramref name="i"/> (display index of the rects and animators) loses <paramref name="dmg"/> HP on the
        /// frame <paramref name="delay"/> seconds away: flash, hurt or death animation and the blow's sound, all on that frame.</summary>
        private void EnemyHit(int i, int dmg, bool killed, int maxHp, bool hold = true, float delay = 0f, bool heroBlow = false)
        {
            var rect = enemyRects[i];
            enemyAnims.TryGetValue(i, out var anim);
            fx.AddHitFlash(rect, dmg, 0, delay, anim == null);
            cues.Add(heroBlow ? CombatCue.HeroAttack : CombatCue.Attack, delay, SoundPlayer.BlowWeight(dmg, maxHp));   // her card: her own weapon
            if (killed)
            {
                if (anim != null) anim.Play("death", delay); else fx.AddDeathFlash(rect, delay);
                if (anim != null) cues.AddNamed(DeathSound(anim.Sheet), delay + 0.04f, "death"); else cues.Add(CombatCue.Death, delay + 0.04f);
                if (hold) holdTime = KillHold + delay;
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
                    if (anim.Busy) gone.Add((anim, slotOf.TryGetValue(enemy.Id, out var s) ? s : 0));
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
                if (!enemy.Alive || i >= enemyRects.Count || !Callouts.TryGetValue(enemy.Intent.Id, out var callout)) continue;
                if (!avenging.Add(enemy.Id + "/" + enemy.Intent.Id + "/" + state.Turn)) continue;
                var rect = enemyRects[i];
                fx.AddText(rect.CenterX, rect.Y - 46, callout.text, callout.color, 1.6f, VengeanceDelay);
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
                if (profile != null && profile.Tier == EnemyTier.Elite) banners.Add("buff", "¡Élite! " + E(i).Definition.Name, profile.Identity + ": " + profile.Title, 0.4f);
            }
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
                var lost = action.Hits.Sum();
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
            foreach (var ev in state.Reactions)
            {
                EnemyState e = null; foreach (var x in state.Enemies) if (x.Id == ev.EnemyId) { e = x; break; }
                var rn = CombatLog.ReactionName(g, ev.Kind);
                log.Effect(state.Turn, ElementPreview.ReactionIcon(g, ev.Kind), "¡" + rn + "!", new[] { "En " + (e != null ? e.Definition.Name : "") + ": " + CombatLog.ReactionSummary(ev.Kind, ev.Stacks) + "." },
                    e != null ? new[] { new LogTarget { Name = e.Definition.Name, Portrait = e.Definition.Name, Reactions = new[] { rn }, EnemyId = e.Id, Died = !e.Alive } } : null);
            }
            log.Turn(state.Turn);
        }

        // ------------------------------------------------------------------ end of turn
        private void DoEndTurn()
        {
            var oldHp = state.Hp; var oldBlock = state.Block;
            var before = new List<EnemyState>(); for (var i = 0; i < EnemyCount; i++) before.Add(E(i));
            var oldEnemyHps = before.Select(e => e.Hp).ToArray();
            var intents = new Dictionary<int, EnemyIntent>(); var names = new Dictionary<int, string>();
            for (var i = 0; i < before.Count; i++) { if (before[i].Alive) intents[i] = before[i].Intent; names[i] = before[i].Definition.Name; }
            var domainToView = new Dictionary<int, int>(); for (var i = 0; i < view.Count; i++) domainToView[view[i]] = i;
            int? ToBefore(int domainIndex) => domainToView.TryGetValue(domainIndex, out var v) ? v : (int?)null;

            play.Cancel();
            Sound.PlayEndTurn();
            enemyPhase = EnemyPhaseTime;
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
            foreach (var i in frozen)
                if (i < enemyRects.Count)
                {
                    var rect = enemyRects[i];
                    fx.AddText(rect.CenterX, rect.CenterY, "¡Congelado!", g.IceInk, 1.4f, 0.3f, "frozen");
                }
            AnnounceReactions(1.4f);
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
                    fx.AddText(pr.CenterX, pr.Y - 20, "Congelación", FrostText, 1.2f, 0.05f);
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
                    fx.AddText(pr.CenterX, pr.Y - 42, "Ascuas " + state.EmbersBurned, EmberText, 1.2f, emberAt);
                    if (burned > 0) fx.AddHitFlash(pr, burned, frost > 0 ? NumberStep : 0, emberAt, false, true);
                }
                log.Effect(state.Turn - 1, "fire", "Ascuas", new[] { burned > 0 ? "Te queman al terminar el turno: " + state.EmbersBurned + " de daño, pierdes " + burned + " de vida."
                    : "Te queman al terminar el turno: tu escudo para los " + state.EmbersBurned + " de daño.", "Se quedan en la mitad." }, null);
            }
            LogEnemyTurn(state.Turn - 1, intents, names, frozen, before, ToBefore);
            if (state.ManaExhausted > 0)
            {
                fx.AddText(ManaCx, ManaCy - ManaR - 14, "Agotamiento −" + state.ManaExhausted, FrostText, 1.3f, 1.2f);
                log.Effect(state.Turn, "mana", "Agotamiento", new[] { "Empiezas el turno con " + state.ManaExhausted + " de maná menos." }, null);
            }
            var grudgeLost = GrudgeLostNow();
            ShowDeathEvents(1.0f); ShowThirst(1.6f);
            MoveChangedCards();
            var kept = keepsHand ? new HashSet<CardDefinition>(state.Hand) : new HashSet<CardDefinition>();
            foreach (var card in motion.Keys.ToList()) if (!kept.Contains(card)) motion.Remove(card);
            deals.Clear();
            var drawAt = state.StolenTurn ? DrawAfterCast : DrawAfterEnemyTurn;
            dealPlan.Clear(); for (var j = 0; j < state.Hand.Count - motion.Count; j++) dealPlan.Add(drawAt + j * CardDeal.DealStagger);
            AnnounceActions(state.EnemyLog, intents, names, ToBefore);

            // animated enemies act out their move; each hit lands on its strike
            float? strike = null;
            var hitTimes = new List<(float t, int lost)>();
            var blows = new List<Blow>();   // every blow on the hero with its attacker, for the streaks, shield and wound
            var k = 0;
            var animsBefore = new Dictionary<int, EnemyAnimator>(enemyAnims);
            foreach (var action in state.EnemyLog)
            {
                var vi = ToBefore(action.Index);
                if (!vi.HasValue || !animsBefore.TryGetValue(vi.Value, out var anim) || !intents.ContainsKey(vi.Value)) continue;
                var delay = 0.14f * k; k++;
                var fallback = intents[vi.Value].Kind == IntentKind.Attack ? "attack" : "cast";
                var name = anim.Sheet.AnimationForMove(action.MoveId, fallback);
                if (action.Exploded && Array.IndexOf(anim.Sheet.Terminal, name) < 0) name = "death";
                var hits = Math.Max(1, action.Hits.Count);
                anim.Play(name, delay, hits);
                var times = anim.StrikeTimes(name, hits).Select(t => delay + t).ToArray();
                foreach (var t in times) cues.AddNamed(StrikeSound(anim.Sheet, name), t);   // its own bite, slash or spell on every strike
                var cue = (times.Length > 0 ? times[0] : delay + anim.Seconds(name) * 0.5f) + 0.05f;
                foreach (var id in action.Summoned) arrivalDelay[id] = cue;
                if (action.Revived != null) arrivalDelay[action.Revived] = delay + anim.Seconds(name) + 0.1f;
                (float, float)? from = vi.Value < enemyRects.Count ? Mid(enemyRects[vi.Value]) : ((float, float)?)null;
                if (action.Hits.Count > 0 && times.Length > 0)
                {
                    strike = strike.HasValue ? Math.Min(strike.Value, times[0]) : times[0];
                    for (var j = 0; j < action.Hits.Count; j++)
                    {
                        var t = times[Math.Min(j, times.Length - 1)];
                        hitTimes.Add((t, action.Hits[j])); blows.Add(new Blow(t, action.Hits[j], from));
                    }
                }
                AnnounceExtras(action, times.Length > 0 ? times[times.Length - 1] : delay + 0.5f, from);
            }
            foreach (var action in state.EnemyLog)
            {
                var vi = ToBefore(action.Index);
                if (vi.HasValue && animsBefore.ContainsKey(vi.Value)) continue;
                (float, float)? from = vi.HasValue && vi.Value < enemyRects.Count ? Mid(enemyRects[vi.Value]) : ((float, float)?)null;
                AnnounceExtras(action, 0.2f, from);
                for (var j = 0; j < action.Hits.Count; j++) blows.Add(new Blow(0.15f + 0.12f * j, action.Hits[j], from));
            }
            var lastBlow = 0f; foreach (var b in blows) lastBlow = Math.Max(lastBlow, b.T);
            // her turn begins once the enemies are done: poison, the costs of her powers, then her fused powers' parts
            var turnStartAt = state.StolenTurn ? 0.35f : Math.Max(EnemyPhaseTime, lastBlow + 0.35f);
            if (state.StolenTurn) enemyPhase = 0.5f;
            ShowUnique(0.2f, turnStartAt, before);
            var exploded = new HashSet<int>();
            foreach (var a in state.EnemyLog) if (a.Exploded || a.Split) { var vi = ToBefore(a.Index); if (vi.HasValue) exploded.Add(vi.Value); }
            // _enemy_hit still works on the old indices here: rects and animators are re-keyed by SyncEnemyAnims below; what the
            // fused powers took at the start of the turn is shown later, when their bolts land
            var fusionLoss = new Dictionary<string, int>();
            foreach (var s in state.FusionStrikes) { fusionLoss.TryGetValue(s.EnemyId, out var sum); fusionLoss[s.EnemyId] = sum + s.HpLost; }
            foreach (var e in state.UniqueEvents) if (e.Kind == "comet") { fusionLoss.TryGetValue(e.EnemyId, out var sum); fusionLoss[e.EnemyId] = sum + e.Amount; }
            for (var i = 0; i < before.Count; i++)
            {
                if (i >= enemyRects.Count) continue;
                var old = oldEnemyHps[i]; var enemy = before[i];
                fusionLoss.TryGetValue(enemy.Id, out var later);
                var lostNow = old - enemy.Hp - later;
                if (lostNow > 0 && !exploded.Contains(i)) EnemyHit(i, lostNow, !enemy.Alive && later == 0, enemy.MaxHp);
                else if (enemy.Hp + later > old) { var rect = enemyRects[i]; fx.AddText(rect.CenterX, rect.Y + 20, "+" + (enemy.Hp + later - old), HealText, 1.2f, 0.55f); }
            }
            foreach (var i in exploded)
                if (i < enemyRects.Count)
                {
                    if (animsBefore.TryGetValue(i, out var gone)) Sound.PlayNamed(DeathSound(gone.Sheet), "death"); else Sound.PlayDeath();
                    holdTime = Math.Max(holdTime, 1.2f);
                }
            var selfLost = state.TurnStartSelfLoss; var poisonLost = state.TurnStartPoison;
            ShowFusionStrikes(before, turnStartAt + (selfLost > 0 || poisonLost > 0 ? 0.35f : 0.1f));
            SyncEnemyAnims(before);

            // what the hero lost: each enemy blow on its strike, then at the start of her turn the poison and her own powers'
            // costs (Sangre Hirviente, a fused part's "pierdes N de vida"), each named, never mistaken for an enemy's blow
            var dmg = oldHp - state.Hp;
            var shown = hitTimes.Where(h => h.lost > 0).ToList();
            var shownSum = shown.Sum(h => h.lost);
            var poisonAt = turnStartAt; var selfAt = turnStartAt + (poisonLost > 0 ? 0.2f : 0f);
            var other = Math.Max(0, dmg - shownSum - grudgeLost - frost - burned - poisonLost - selfLost);   // e.g. a blow of an enemy without a sheet
            var otherAt = shown.Count > 0 ? shown.Max(h => h.t) + 0.25f : (strike ?? 0.2f);
            var firstWound = shown.Count > 0 ? shown.Min(h => h.t) : frost > 0 ? 0.05f : burned > 0 ? emberAt : other > 0 ? otherAt : poisonLost > 0 ? poisonAt : selfAt;
            var reaction = state.Hp > 0 ? "hurt" : "death";
            if (dmg > 0)
            {
                if (firstWound > 0) { pendingHeroHurt = firstWound; pendingHeroName = reaction; }
                else PlayHeroAction(reaction);
            }
            if (dmg > 0 && playerRect.HasValue)
            {
                var pr = playerRect.Value;
                for (var j = 0; j < shown.Count; j++) fx.AddHitFlash(pr, shown[j].lost, (j - (shown.Count - 1) / 2f) * NumberStep, shown[j].t, heroFx == null && j == 0, true);
                if (other > 0) fx.AddHitFlash(pr, other, 0, otherAt, false, true);
                if (poisonLost > 0)
                {
                    fx.AddHitFlash(pr, poisonLost, -NumberStep / 2f, poisonAt, false, true);
                    fx.AddText(pr.CenterX + 60, pr.Y + 50, "Veneno", Toxic, 1.1f, poisonAt, "poison");
                }
                if (selfLost > 0)
                {
                    fx.AddHitFlash(pr, selfLost, NumberStep / 2f, selfAt, false, true);
                    fx.AddText(HeroCenter.x, HeroCenter.y - 40, SelfCostLabel(), SelfCostInk, 1.5f, selfAt, "fury");
                }
            }
            // her block, clangs, shatters and wounds on the strike frames; Rencor sounds with its death event
            HeroBlows(blows, oldBlock > 0);
            if (frost > 0) { cues.Add(CombatCue.Hit, 0.05f, SoundPlayer.BlowWeight(frost, state.Hero.MaxHp)); combatFx.Hurt(0.05f, 0); }
            if (burned > 0) { cues.Add(CombatCue.Hit, emberAt, SoundPlayer.BlowWeight(burned, state.Hero.MaxHp)); combatFx.Hurt(emberAt, 0); combatFx.Rise(HeroArea, emberAt, CombatFx.Ember); }
            if (other > 0 && blows.Count == 0) { cues.Add(CombatCue.Hit, otherAt, SoundPlayer.BlowWeight(other, state.Hero.MaxHp)); combatFx.Hurt(otherAt, 0); }
            if (poisonLost > 0) { cues.Add(CombatCue.Poison, poisonAt); combatFx.Hurt(poisonAt, 0); combatFx.Rise(HeroArea, poisonAt, CombatFx.Toxic, true); }
            if (selfLost > 0) { cues.Add(CombatCue.SelfWound, selfAt); combatFx.Rise(HeroArea, selfAt, CombatFx.Blood, true); }
        }

        private static readonly Rgba SelfCostInk = new Rgba(255, 150, 120);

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
            heldLoss.Clear(); heldClock = 0;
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
                        heldLoss.Add((s.EnemyId, s.HpLost, at));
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
                EnemyHit(vi, e.Amount, !before[vi].Alive, before[vi].MaxHp, true, at); heldLoss.Add((e.EnemyId, e.Amount, at));
            }
            if (k > 0) enemyPhase = Math.Max(enemyPhase, last + 0.2f);
        }
    }
}
