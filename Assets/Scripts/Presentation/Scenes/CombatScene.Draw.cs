using System;
using System.Collections.Generic;
using System.Numerics;
using LastWish.Domain;

namespace LastWish.Presentation
{
    public sealed partial class CombatScene
    {
        public override void Draw(Canvas canvas)
        {
            var (dx, dy) = reactionShow.ShakeOffset();
            var (wx, wy) = combatFx.ShakeOffset();   // a wound shakes it too
            dx += wx; dy += wy;
            if (dx == 0 && dy == 0) { DrawFrame(canvas); return; }
            canvas.Fill(new RectF(0, 0, Canvas.Width, Canvas.Height), new Rgba(0, 0, 0));   // a reaction hit: the screen shakes a little
            canvas.PushTranslate(dx, dy);
            DrawFrame(canvas);
            canvas.PopTransform();
        }

        private void DrawFrame(Canvas canvas)
        {
            backdrop.Draw(canvas);
            DrawTopBar(canvas);
            DrawBattlefield(canvas);
            logStrip.Draw(canvas, Art);
            DrawHandArea(canvas);
            DrawLeaving(canvas); DrawPops(canvas); DrawEntering(canvas);
            DrawNote(canvas);
            DrawCastStage(canvas);
            bursts.Draw(canvas, Art);
            combatFx.Draw(canvas);
            reactionShow.Draw(canvas, Art, Game.Data.Glossary);
            banners.Draw(canvas, Art, Game.Data.Glossary);
            fx.Draw(canvas);
            combatFx.DrawScreen(canvas);
            if (feedbackTime > 0) Txt.DrawAt(canvas, Fonts.Get(16), feedbackText, Anchor.Center, 640, HandAreaY - 48, new Rgba(245, 165, 125));
            DrawTargets(canvas);
            DrawElementPreview(canvas);
            DrawHeldCard(canvas);
            if (play.Active) DrawTargetingHint(canvas); else if (Device.Touch) DrawFingerHint(canvas);

            if (overlay != null) overlay.Draw(canvas);
            else if (!play.Active && DrawLogDetail(canvas)) { }
            else if (!play.Active)
            {
                var tooltip = GetTooltip();
                if (tooltip != null)
                {
                    RectF? beside = null;
                    if (hoveredCard.HasValue && hoveredCard.Value < cardRects.Count) beside = cardRects[hoveredCard.Value];
                    if (!beside.HasValue && !hoveredDetail.HasValue)
                    {
                        if (hoveredEnemy.HasValue && hoveredEnemy.Value < enemyRects.Count) beside = enemyRects[hoveredEnemy.Value];
                        else if (hoveredPlayer && playerRect.HasValue) beside = playerRect.Value;
                    }
                    if (HoveredPower.HasValue) beside = powerBar.Badges[HoveredPower.Value].Rect;
                    var tip = Device.Touch && hoveredCard.HasValue ? Tooltip.DrawIn(canvas, Game, tooltip, HandTipArea) : Tooltip.Draw(canvas, Game, tooltip, mouse, beside, hoveredCard.HasValue ? Canvas.Height - TooltipTop : 0);
                    DrawPowerCard(canvas, tip);
                }
            }
        }

        // ------------------------------------------------------------------ top bar
        private void DrawTopBar(Canvas canvas)
        {
            PixelUi.Topbar(canvas, Art, TopBarH);
            var t = idleTime;
            var shownRelics = new List<RelicSlot>(5);
            for (var i = 0; i < Math.Min(5, slots.Count); i++) shownRelics.Add(slots[i]);
            Hud.DrawRelics(canvas, Art, shownRelics, 184, 10, hoveredRelic, fxTime, relicRects);
            PixelUi.Button(canvas, Art, relicCollectionRect, "Reliquias (" + slots.Count + ")", "bronze", PixelUi.StateOf(relicCollectionRect, mouse, mouseDown), "bag", null, t, 0, 14);
            PixelUi.Panel(canvas, Art, drawInfoRect);
            var count = Math.Min(state.CardsPerTurn, CombatState.HandMaxSize);
            float x = drawInfoRect.X + 12;
            var font = Fonts.Get(14);
            foreach (var (iconName, text) in new[] { ("draw", "Robo " + count), ("hand_cards", "Mano " + CombatState.HandMaxSize) })
            {
                if (Art.HasIcon(iconName))
                {
                    var icon = Art.Icon(iconName); var r = Txt.Place(icon.W * 2, icon.H * 2, Anchor.MidLeft, x, drawInfoRect.CenterY);
                    canvas.Blit(icon, r.X, r.Y, 2); x += icon.W * 2 + 3;
                }
                var lr = Txt.OutlinedAt(canvas, font, text, Anchor.MidLeft, x, drawInfoRect.CenterY, Colors.Cream);
                x += lr.W + 16;
            }
            Hud.DrawTurnCounter(canvas, Art, state.Turn, TurnX, 34);
            var rect = new IRect(EndTurnX, EndTurnY, EndTurnW, EndTurnH);
            endTurnRect = Hud.DrawEndTurn(canvas, Art, rect, rect.Contains(mouse.x, mouse.y), mouseDown, enemyPhase <= 0 && !endQueued, NothingToPlay, t, endQueued);
        }

        // ------------------------------------------------------------------ battlefield
        private IRect BossRect(EnemyAnimator anim, EnemyFormation.Place place)
        {
            var height = Math.Max(120, anim.Sheet.Anchor.y - anim.Sheet.Top - 4);
            var top = Math.Max(TopBarH + 60, place.Y - height);
            return new IRect(place.X - place.W / 2, top, place.W, place.Y - 6 - top);
        }

        /// <summary>Whether its drawing goes higher than the place of its name.</summary>
        private static bool Covers(EnemyAnimator anim, EnemyFormation.Place place, int name) => AnchorOf(place, place.Large && anim.Sheet.IsBoss).y - (anim.Sheet.Anchor.y - anim.Sheet.Top) < name - 4;

        /// <summary>A small enemy, from where its name goes down to its feet.</summary>
        private static IRect SmallRect(EnemyFormation.Place place) => new IRect(place.X, EnemyFormation.SmallY, EntityWidget.EnemyW, place.Y + EntityWidget.EnemyH - EnemyFormation.SmallY);

        /// <summary>The ground point an animator stands on in that place.</summary>
        private static (float x, float y) AnchorOf(EnemyFormation.Place place, bool large) =>
            large ? (place.X, place.Y) : (place.X + EntityWidget.EnemyW / 2, place.Y + EntityWidget.EnemyH + 6);

        private EnemyFormation.Place PlaceOf(string id, int fallback)
        {
            var slot = slotOf.TryGetValue(id, out var s) ? s : fallback;
            animById.TryGetValue(id, out var anim); return Settled(formation.Places[Math.Max(0, Math.Min(slot, formation.Places.Count - 1))], anim);
        }

        /// <summary>A tall enemy stands nearer to the front of the floor, so that its head does not cover its own name and what it is about to do.</summary>
        private static EnemyFormation.Place Settled(EnemyFormation.Place place, EnemyAnimator anim)
        {
            if (anim == null) return place; var large = place.Large && anim.Sheet.IsBoss; var tall = anim.Sheet.Anchor.y - anim.Sheet.Top;
            var nearer = Math.Max(0, Math.Min(large ? 88 : 70, tall - (large ? 200 : 160))); return nearer == 0 ? place : new EnemyFormation.Place(place.Large, place.X, place.Y + nearer, place.W);
        }

        private void DrawBattlefield(Canvas canvas)
        {
            canvas.Line(0, HandAreaY, Canvas.Width, HandAreaY, Colors.PanelBorder);
            enemyRects.Clear(); openTags.Clear();
            var lethal = !TurnPlaying && Tooltip.LossFrom(state, IncomingDamage()) >= state.Hp && state.Hp > 0;   // Perforante ignores the block
            var busy = SomebodyActs;
            var t = idleTime;
            foreach (var (anim, slot) in gone)
            {
                var place = Settled(formation.Places[Math.Max(0, Math.Min(slot, formation.Places.Count - 1))], anim);
                anim.Draw(canvas, Art, AnchorOf(place, anim.Sheet.IsBoss && place.Large));
                // it falls during the enemies' turn: until then it still has its bar
                if (!goneStates.TryGetValue(anim, out var fallen)) continue;
                var bar = ShownBar(fallen, null, out var had); if (!bar.HasValue && HeldOf(fallen.Id) > 0) bar = (HeldOf(fallen.Id), 0);   // it has not fallen yet on the screen
                if (!bar.HasValue || bar.Value.hp <= 0) continue;
                var was = ShownIntent(fallen); var at = anim.Sheet.IsBoss && place.Large ? BossRect(anim, place) : SmallRect(place);
                EntityWidget.DrawEnemy(canvas, Art, Game.Data.Glossary, fallen, at.X, at.Y, false, false, null, false, (at.W, at.H), was.damage, false, t, null, bar, EntityWidget.EnemyHudDrop, had, was.intent, was.alpha, was.acting, LagOf(fallen.Id));
            }
            ReactionTargets();
            var g = Game.Data.Glossary;
            for (var i = 0; i < EnemyCount; i++)
            {
                var enemy = E(i);
                var place = PlaceOf(enemy.Id, i);
                int ex = place.X, ey = place.Y;
                if (place.Large) { ex = place.X - EntityWidget.EnemyW / 2; ey = EnemyY; }
                DrawEnemyFloor(canvas, i, enemy, place);
                (Big, Big)? shown = shownEnemies != null && i < shownEnemies.Count ? shownEnemies[i] : ((Big, Big)?)null;
                var statuses = shownStatuses != null && i < shownStatuses.Length ? shownStatuses[i] : null;   // golden replay: cast by cast
                var bar = ShownBar(enemy, statuses, out statuses); if (bar.HasValue) shown = bar;
                var plan = ShownIntent(enemy); var burns = Ablaze(enemy); var dim = busy && !plan.acting && !burns; if (dim) canvas.PushTint(new Rgba(150, 150, 168));   // the light is on the one that acts
                if (plan.acting) ElementPreview.DrawElementFloor(canvas, place.Large ? place.X : place.X + EntityWidget.EnemyW / 2, place.Large ? place.Y : place.Y + EntityWidget.EnemyH + 6, ActorLight(plan.intent.Kind), fxTime, place.Large ? 230 : 160);
                else if (burns) ElementPreview.DrawElementFloor(canvas, place.Large ? place.X : place.X + EntityWidget.EnemyW / 2, place.Large ? place.Y : place.Y + EntityWidget.EnemyH + 6, BurnLight, fxTime, place.Large ? 230 : 160, true);
                var aliveShown = shown.HasValue ? shown.Value.Item1 > 0 : enemy.Alive;
                enemyAnims.TryGetValue(i, out var anim);
                if (anim != null && anim.Hidden) aliveShown = false;   // a summon that has not arrived yet
                while (enemyHitboxes.Count <= i) enemyHitboxes.Add(new EntityHitboxes());
                var boxes = enemyHitboxes[i]; boxes.Clear();
                var hit = plan.damage; var attacking = lethal && plan.intent != null && plan.intent.Kind == IntentKind.Attack;
                IRect rect; var loss = aliveShown ? ForecastLoss(i) : 0;
                if (anim != null && anim.Sheet.IsBoss && place.Large)
                {
                    rect = BossRect(anim, place);
                    anim.Draw(canvas, Art, (place.X, place.Y));
                    if (aliveShown) rect = EntityWidget.DrawEnemy(canvas, Art, g, enemy, rect.X, rect.Y, false, false, null, false, (rect.W, rect.H), hit, attacking, t, boxes, shown, EntityWidget.EnemyHudDrop, statuses, plan.intent, plan.alpha, plan.acting, LagOf(enemy.Id), loss, Covers(anim, place, rect.Y));
                }
                else if (anim != null)
                {
                    rect = place.Large ? new IRect(ex, ey, EntityWidget.EnemyW, EntityWidget.EnemyH) : SmallRect(place);
                    anim.Draw(canvas, Art, (rect.CenterX, rect.Bottom + 6));
                    if (aliveShown) rect = EntityWidget.DrawEnemy(canvas, Art, g, enemy, rect.X, rect.Y, false, false, null, false, (rect.W, rect.H), hit, attacking, t, boxes, shown, EntityWidget.EnemyHudDrop, statuses, plan.intent, plan.alpha, plan.acting, LagOf(enemy.Id), loss, Covers(anim, place, rect.Y));
                }
                else rect = EntityWidget.DrawEnemy(canvas, Art, g, enemy, ex, ey, false, false, null, true, null, hit, attacking, t, boxes, shown, EntityWidget.EnemyHudDrop, statuses, plan.intent, plan.alpha, plan.acting, LagOf(enemy.Id), loss);
                if (dim) canvas.PopTint();
                enemyRects.Add(rect); if (aliveShown && enemy.Alive) DrawOpening(canvas, i, enemy, rect, statuses);
                if (reactHints.TryGetValue(i, out var hint) && boxes.Element.HasValue && enemy.Alive)
                    ElementPreview.DrawReactHint(canvas, Art, g, boxes.Element.Value, hint, fxTime);
            }
            while (enemyHitboxes.Count > EnemyCount) enemyHitboxes.RemoveAt(enemyHitboxes.Count - 1);
            DrawAlly(canvas);
            legion.Draw(canvas);
            DrawPlayer(canvas);
            DrawPowers(canvas);
        }

        private void DrawPlayer(Canvas canvas)
        {
            (float, float) center = (PlayerX + EntityWidget.PlayerW / 2f, PlayerY + EntityWidget.PlayerH / 2f);
            if (!hasHeroSprites) heroFx?.DrawShadow(canvas, Art, center);
            var loss = shownEnemies == null && !TurnPlaying ? Tooltip.LossFrom(state, IncomingDamage()) : 0;
            if (hasHeroSprites)
            {
                var frame = heroSheets.Frame(heroAction ?? "idle", heroAction != null ? heroActionTime : heroIdleTime, 192, out var scale);
                int w = (int)(frame.W * scale), h = (int)(frame.H * scale);
                var r = IRect.AtCenter(PlayerX + EntityWidget.PlayerW / 2, PlayerY + EntityWidget.PlayerH / 2, w, h);
                // the contact shadow follows her feet frame by frame (lunge, step back, kneel)
                heroSheets.DrawShadow(canvas, Art, heroAction ?? "idle", heroAction != null ? heroActionTime : heroIdleTime, new RectF(r.X, r.Y, w, h));
                canvas.Blit(frame, r.X, r.Y, scale);
                heroSheets.DrawHalo(canvas, heroAction ?? "idle", heroAction != null ? heroActionTime : heroIdleTime, new RectF(r.X, r.Y, w, h));
            }
            playerRect = EntityWidget.DrawPlayer(canvas, Art, Game.Data.Glossary, state, PlayerX, PlayerY, null, !hasHeroSprites, loss, idleTime, playerHitboxes, HeroBlockShown(), shownFrame != null ? shownFrame.Hero : shownHeroStatuses, shownFrame?.Hp, LagOf(""));
            heroFx?.Draw(canvas, Art, center);
        }

        /// <summary>The hero's block on screen: of this point of the enemies' turn, of the cast being replayed, or without what a reaction has yet to give.</summary>
        private Big? HeroBlockShown()
        {
            if (shownFrame != null) return shownFrame.Block;
            if (shownPlayerBlock.HasValue || heldBlock.Count == 0) return shownPlayerBlock;
            var b = state.Block; foreach (var (held, _) in heldBlock) b -= held;
            return Big.Positive(b);
        }

        /// <summary>The light under the enemy that acts: red when it strikes, blue when it guards, violet when it curses, gold when it grows.</summary>
        private static Rgba ActorLight(IntentKind kind) => kind == IntentKind.Attack ? new Rgba(150, 34, 26) : kind == IntentKind.Block ? new Rgba(24, 60, 130) : kind == IntentKind.Debuff ? new Rgba(96, 34, 130) : new Rgba(130, 92, 20);

        /// <summary>Power badges under the hero's statuses, like Slay the Spire's buffs (hover → what each does now).</summary>
        private void DrawPowers(Canvas canvas)
        {
            const int maxW = EntityWidget.PlayerW + 40;
            var statuses = playerHitboxes.Statuses.Count;
            var rows = statuses == 0 ? 0 : (statuses - 1) / Math.Max(1, maxW / EntityWidget.StatusStep) + 1;
            var y = PlayerY + EntityWidget.PlayerH + 23 + rows * EntityWidget.StatusStep + (rows > 0 ? 6 : 0);
            powerBar.Sync(state.InPlay, PlayerX, y, maxW);
            powerBar.Draw(canvas, Art, HoveredPower, fxTime);
        }

        private int? HoveredPower => hoveredDetail.HasValue && hoveredDetail.Value.Owner == PowerOwner && hoveredDetail.Value.J < powerBar.Badges.Count ? hoveredDetail.Value.J : (int?)null;

        /// <summary>The hovered power's card beside its tooltip (what you played to get it).</summary>
        private void DrawPowerCard(Canvas canvas, RectF tip)
        {
            var i = HoveredPower; if (!i.HasValue) return;
            var (w, h) = CardWidget.CardSize(1f);
            var x = tip.Right + 8 + w <= Canvas.Width - 4 ? tip.Right + 8 : tip.X - 8 - w;
            var y = Math.Max(TopBarH + 4, Math.Min(Canvas.Height - h - 4, tip.Y));
            canvas.BlitRect(CardWidget.Face(Game, powerBar.Badges[i.Value].Card, default), new RectF((int)x, (int)y, w, h), Rgba.White);
        }

        // ------------------------------------------------------------------ hand area
        /// <summary>_hand_shade: black ramp darkening downwards; the top 26 rows are a warm glow (SRCALPHA lines overwrite).</summary>
        private Sprite HandShade(int h)
        {
            return new Sprite(Art.Procedural("combat_hand_shade_" + h, 1, h, () =>
            {
                var px = new Rgba[h];
                for (var y = 0; y < h; y++) px[y] = new Rgba(0, 0, 0, (int)(10 + 70 * Math.Pow(y / (double)Math.Max(1, h - 1), 1.5)));
                for (var y = 0; y < Math.Min(26, h); y++) px[y] = new Rgba(255, 190, 110, (int)(22 * (1 - y / 26.0)));
                return px;
            }));
        }

        private void DrawHandArea(Canvas canvas)
        {
            var bg = new IRect(0, HandAreaY, Canvas.Width, Canvas.Height - HandAreaY);
            canvas.Fill(bg, Colors.BgCardArea);
            canvas.BlitRect(HandShade(bg.H), bg, Rgba.White);
            PixelUi.Trim(canvas, Art, HandAreaY);
            orb.Draw(canvas, Art, ManaCx, ManaCy, ShownMana, state.ManaMaximum);
            DrawCharge(canvas); DrawMulti(canvas);

            var hand = state.Hand;
            var poses = TargetPoses();
            var held = HeldIndex();
            var dealing = DealingIndices();
            cardRects.Clear();
            for (var i = 0; i < hand.Count; i++) cardRects.Add(PoseRect(poses[i]));
            cardDrawOrder.Clear();
            for (var i = 0; i < hand.Count; i++) if (i != held && !dealing.Contains(i)) cardDrawOrder.Add(i);
            var hovered = held.HasValue ? null : hoveredCard;
            if (hovered.HasValue && cardDrawOrder.Remove(hovered.Value)) cardDrawOrder.Add(hovered.Value);
            foreach (var i in cardDrawOrder)
            {
                var card = hand[i];
                var pose = motion.TryGetValue(card, out var p) ? p : SpawnPose();
                CardWidget.DrawAt(canvas, Game, card, pose.X, pose.Y, HandShow(card), pose.Scale, pose.Angle,
                    i == hovered ? CardWidget.RarityColor(card.Rarity) : (Rgba?)null);
            }
            DrawDealt(canvas, dealing);
            var waiting = WaitingIndices().Count;
            drawPileRect = Hud.DrawPile(canvas, Art, true, state.DrawPile.Count + waiting, DrawX, DrawY, hoveredDrawPile);
            discPileRect = Hud.DrawPile(canvas, Art, false, state.DiscardPile.Count, DiscardX, DiscardY, hoveredDiscPile);
            if (ElementsRelevant())
                PixelUi.Button(canvas, Art, ElementsButtonRect, "", "bronze", PixelUi.StateOf(ElementsButtonRect, mouse, mouseDown), "reaction", "R", idleTime, 0, 14);
            PixelUi.Button(canvas, Art, handCollectionRect, "Mano " + (hand.Count - waiting) + "/" + CombatState.HandMaxSize, "bronze",
                PixelUi.StateOf(handCollectionRect, mouse, mouseDown), "hand_cards", null, idleTime, 0, 14);
        }

        private void DrawDealt(Canvas canvas, HashSet<int> dealing)
        {
            var hand = state.Hand;
            var order = new List<int>(dealing); order.Sort();
            foreach (var i in order)
            {
                var card = hand[i];
                if (!deals.TryGetValue(card, out var deal) || !motion.TryGetValue(card, out var pose) || deal.Waiting) continue;
                var show = HandShow(card); show.Ready = 0;
                var u = deal.Progress;
                if (u < CardDeal.FlipEnd)
                    CardDeal.Draw(canvas, Art, CardWidget.Face(Game, card, show), (pose.X, pose.Y, pose.Scale, pose.Angle), u);
                else
                    CardWidget.DrawAt(canvas, Game, card, pose.X, pose.Y, show, pose.Scale, pose.Angle, null);
            }
        }

        private void DrawTargetingHint(Canvas canvas)
        {
            string text;
            if (play.Kind == TargetKind.Enemy)
                text = play.KeyboardAim ? "←/→ cambia de objetivo  ·  Enter para jugar  ·  ESC para cancelar"
                    : Device.Touch ? "Suéltala sobre un enemigo" : play.Sticky ? "Haz clic en un enemigo  ·  Clic derecho para cancelar" : "Suelta sobre un enemigo  ·  Vuelve a la mano para cancelar";
            else if (play.ByKey) text = "Enter para jugar  ·  ESC para cancelar";
            else if (play.Armed) text = !play.Sticky ? "Suelta para jugar la carta" : "Haz clic para jugar la carta";
            else if (Device.Touch) text = "Llévala hacia arriba para jugarla";
            else text = "Arrástrala fuera de la mano para jugarla  ·  Clic derecho para cancelar";
            Txt.DrawAt(canvas, Fonts.Get(15), text, Anchor.Center, 640, TopBarH + 16, TargetingColor);
        }

        private void DrawLeaving(Canvas canvas)
        {
            foreach (var l in leaving)
            {
                if (l.Burn && l.Age > l.Go) { (l.Fire = l.Fire ?? new CardBurn(CardWidget.Face(Game, l.Card, CardShow.With(l.Dmg, l.Blk)), burnt++, 28)).Draw(canvas, Art, BurnRect(l.Pose), l.Age - l.Go); continue; }
                CardWidget.DrawAt(canvas, Game, l.Card, l.Pose.X, l.Pose.Y, CardShow.With(l.Dmg, l.Blk), l.Pose.Scale, l.Pose.Angle, null);
            }
        }

        private void DrawHeldCard(Canvas canvas)
        {
            var held = HeldIndex(); var pose = HeldPose();
            if (!held.HasValue || pose == null) return;
            var card = state.Hand[held.Value];
            var ready = play.Armed || play.Aiming && play.Target.HasValue;
            var show = HandShow(card, play.Target); show.Unaffordable = false; if (play.Aiming) AimedNumber(ref show, card, play.Target);
            var rect = CardWidget.DrawAt(canvas, Game, card, pose.X, pose.Y, show, pose.Scale, 0f, ready ? Playable : Held);
            if (play.Aiming) Targeting.DrawArrow(canvas, Art, ((int)rect.X + (int)rect.W / 2, rect.Y + 6), ArrowEnd(), play.Target.HasValue, fxTime);
        }

        private (float x, float y) ArrowEnd()
        {
            var target = play.Target;
            if (play.KeyboardAim && target.HasValue && target.Value < enemyRects.Count) { var r = enemyRects[target.Value]; return (r.CenterX, r.CenterY); }
            return play.Pointer;
        }

        private void DrawTargets(Canvas canvas)
        {
            if (!play.Active) return;
            var t = fxTime;
            if (play.Kind == TargetKind.Enemy)
            {
                var target = play.Target;
                if (play.Aiming && target.HasValue && target.Value < enemyRects.Count) Targeting.DrawReticle(canvas, enemyRects[target.Value], Targeting.ReticleEnemy, t);
            }
            else if (play.Armed)
            {
                if (play.Kind == TargetKind.AllEnemies)
                {
                    for (var i = 0; i < Math.Min(EnemyCount, enemyRects.Count); i++) if (E(i).Alive) Targeting.DrawReticle(canvas, enemyRects[i], Targeting.ReticleEnemy, t);
                }
                else if (playerRect.HasValue) Targeting.DrawReticle(canvas, playerRect.Value, Targeting.ReticleSelf, t);
            }
        }

        private void DrawCastStage(Canvas canvas)
        {
            foreach (var old in behind) DrawCast(canvas, old);
            if (sequence != null) DrawCast(canvas, sequence);
        }

        private void DrawCast(Canvas canvas, Sequence seq)
        {
            var u = Math.Min(1f, seq.T / CastIntro); u = 1f - (1f - u) * (1f - u) * (1f - u);
            var start = seq.Start;
            var x = start.X + (seq.Place.x - start.X) * u; var y = start.Y + (seq.Place.y - start.Y) * u;
            var scale = start.Scale + (seq.Size - start.Scale) * u + 0.14f * seq.Pulse;
            CardWidget.DrawAt(canvas, Game, seq.Card, x, y, CardShow.With(seq.Dmg, seq.Blk), scale, start.Angle * (1f - u), null);
        }

        // ------------------------------------------------------------------ tooltips
        private TooltipContent GetTooltip()
        {
            var detail = DetailTooltip();
            if (detail != null) return detail;
            var opening = hoveredCard.HasValue ? null : OpeningTooltip(); if (opening != null) return opening;
            if (hoveredCard.HasValue && hoveredCard.Value < state.Hand.Count)
            {
                var card = state.Hand[hoveredCard.Value];
                var (dmg, blk) = Bonuses(card);
                var shown = Tooltip.Card(Game, card, dmg, blk, Ready(card),
                    new[] { ("tu Ataque", state.AttackBonusNow + RelicTotal("fire_orb", 4)), ("tu Fuerza", state.Strength) }, new[] { ("tu Destreza", state.DexterityNow) }); Tooltip.HandNotes(shown, state, card);
                return shown;
            }
            if (hoveredEnemy.HasValue && hoveredEnemy.Value < EnemyCount)
            {
                var enemy = E(hoveredEnemy.Value);
                return Tooltip.EnemyQuick(Game, enemy, enemy.HitDamage(state.HeroStatuses));
            }
            if (hoveredRelic.HasValue && hoveredRelic.Value < slots.Count) return Tooltip.Relic(Game, slots[hoveredRelic.Value]);
            if (drawInfoRect.Contains(mouse.x, mouse.y))
                return new TooltipContent("Cartas por turno")
                {
                    Lines = new List<string> { "5 cartas base", "+" + (state.CardsPerTurn - 5) + " por reliquias", "El robo se limita al espacio libre en la mano", "y a las cartas disponibles en robo y descarte." },
                };
            if (hoveredPlayer) return Tooltip.PlayerQuick(Game, state, IncomingDamage());
            var charge = ChargeTooltip() ?? MultiTooltip(); if (charge != null) return charge;
            if (hoveredMana) return Tooltip.Mana(ShownMana, state.ManaMaximum);
            if (hoveredDrawPile) return Tooltip.Pile("ROBO", state.DrawPile.Count, true, state.SpyglassCards());
            if (hoveredDiscPile) return Tooltip.Pile("DESCARTE", state.DiscardPile.Count, false);
            return null;
        }

        private TooltipContent DetailTooltip()
        {
            if (!hoveredDetail.HasValue) return null;
            var d = hoveredDetail.Value;
            if (d.Intent && d.Owner < EnemyCount)
            {
                var enemy = E(d.Owner);
                return enemy.Alive ? Tooltip.Intent(Game, enemy, enemy.HitDamage(state.HeroStatuses), state) : null;
            }
            if (d.Intent) return null;
            if (d.Owner == PowerOwner)
            {
                if (d.J >= powerBar.Badges.Count) return null;
                var badge = powerBar.Badges[d.J];
                return Tooltip.Power(Game, badge.Card, badge.Copies, state);
            }
            if (d.Owner >= 0)
            {
                if (d.Owner >= enemyHitboxes.Count) return null;
                var shown = enemyHitboxes[d.Owner].Statuses;
                return d.J < shown.Count ? Tooltip.Status(Game, shown[d.J].Name, shown[d.J].Stacks) : null;
            }
            return d.J < playerHitboxes.Statuses.Count ? HeroStatusTooltip(playerHitboxes.Statuses[d.J].Name, playerHitboxes.Statuses[d.J].Stacks) : null;
        }

        // ------------------------------------------------------------------ history detail
        private void DrawLogCard(Canvas canvas, CardDefinition card, int x, int y)
        {
            var (w, h) = CardWidget.CardSize(0.7f);
            canvas.BlitRect(CardWidget.Face(Game, card, default), new RectF(x, y, w, h), Rgba.White);
        }

        private bool DrawLogDetail(Canvas canvas)
        {
            var entry = logStrip.ShownEntry();
            if (entry == null) return false;
            var t = fxTime;
            foreach (var target in entry.Targets)
            {
                if (target.Portrait == CombatLog.Hero) { if (playerRect.HasValue) Targeting.DrawReticle(canvas, playerRect.Value, Targeting.ReticleSelf, t); continue; }
                for (var k = 0; k < EnemyCount; k++)
                    if (E(k).Id == target.EnemyId && E(k).Alive) { if (k < enemyRects.Count) Targeting.DrawReticle(canvas, enemyRects[k], new Rgba(255, 90, 70), t); break; }
            }
            if (entry.Kind == "enemy")
                for (var k = 0; k < EnemyCount; k++)
                    if (E(k).Definition.Name == entry.Source && E(k).Alive) { if (k < enemyRects.Count) Targeting.DrawReticle(canvas, enemyRects[k], Targeting.ReticleEnemy, t); break; }
            logDetail.Layout(Game, entry, CardWidget.CardSize(0.7f));
            var tile = logStrip.TileRect(entry) ?? logStrip.Rect;
            var x = logStrip.Rect.Right + 8;
            var y = Math.Max(TopBarH + 4, Math.Min(Canvas.Height - logDetail.H - 4, tile.CenterY - logDetail.H / 2));
            logDetail.Draw(canvas, Game, x, y, Portrait, DrawLogCard);
            return true;
        }

        // ------------------------------------------------------------------ Mage elements
        private (int? index, CardDefinition card) ConsideredCard()
        {
            var held = HeldIndex();
            var idx = held ?? hoveredCard;
            if (!idx.HasValue || idx.Value < 0 || idx.Value >= state.Hand.Count) return (null, null);
            return (idx, state.Hand[idx.Value]);
        }

        private static bool HasBadges(CardInfo info) => info.Badges != null && info.Badges.Length > 0;

        private void ReactionTargets()
        {
            reactHints.Clear();
            var (_, card) = ConsideredCard();
            if (card == null || !HasBadges(Info(card))) return;
            ElementPreview.ReactingEnemies(Game, state, card, reactDomain);
            foreach (var pair in reactDomain) { var v = ViewOf(pair.Key); if (v.HasValue) reactHints[v.Value] = pair.Value; }
        }

        private void DrawEnemyFloor(Canvas canvas, int i, EnemyState enemy, EnemyFormation.Place place)
        {
            var held = enemy.Alive ? ElementPreview.Held(enemy) : null;
            var hasHint = reactHints.TryGetValue(i, out var hint);
            if (!held.HasValue && !hasHint || TurnPlaying) return;   // in their turn the only light is under the one that acts
            enemyAnims.TryGetValue(i, out var anim);
            int fx0, fy0, width;
            if (anim != null && anim.Sheet.IsBoss && place.Large) { fx0 = place.X; fy0 = place.Y; width = Math.Min(220, place.W - 10); }
            else { fx0 = place.X + EntityWidget.EnemyW / 2; fy0 = place.Y + EntityWidget.EnemyH + (anim != null ? 6 : 0); width = 150; }
            var g = Game.Data.Glossary;
            var color = hasHint ? ElementPreview.ReactionColor(g, hint) : ElementPreview.Ink(g, held.Value.Item1);
            // the element it carries tints the floor; an enemy about to react is lit, and beats
            var k = hasHint ? 0.5 + 0.14 * Math.Sin(fxTime * 6.0) : 0.26;
            ElementPreview.DrawElementFloor(canvas, fx0, fy0, new Rgba((int)(color.R * k), (int)(color.G * k), (int)(color.B * k)), fxTime, width, hasHint);
            if (hasHint) ElementPreview.DrawElementFloor(canvas, fx0, fy0, new Rgba((int)(color.R * .25), (int)(color.G * .25), (int)(color.B * .25)), fxTime, width * 2 / 3, true);
        }

        private PlayPreview ElementPreviewFor(int index, int? targetView)
        {
            var h = unchecked(PlaySignature(index) * 31 + (targetView ?? -1)); if (!previewValid || previewSig != h) { previewSig = h; previewValid = true; previewCached = ElementPreview.Preview(state, index, Domain(targetView)); }
            return previewCached;
        }

        /// <summary>Everything a preview of that card depends on.</summary>
        private int PlaySignature(int index)
        {
            unchecked
            {
                var h = 17;
                void Mix(int v) => h = h * 31 + v;
                Mix(index); Mix(state.Hand.Count); Mix(state.Block.GetHashCode()); Mix(state.Hp.GetHashCode()); Mix(System.Runtime.CompilerServices.RuntimeHelpers.GetHashCode(state.Hand[index]));
                Mix(state.Mana.GetHashCode()); Mix(state.CardsPlayedThisTurn); Mix(state.Turn); Mix(state.EffectVersion);
                for (var i = 0; i < EnemyCount; i++)
                {
                    var e = E(i); Mix(e.Hp.GetHashCode()); Mix(e.Block.GetHashCode());
                    foreach (var k in e.Statuses.Active) { Mix((int)k); Mix(e.Statuses[k].GetHashCode()); }
                }
                return h;
            }
        }

        private void DrawElementPreview(Canvas canvas)
        {
            if (!play.Active) return;
            var (index, card) = ConsideredCard();
            if (card == null) return;
            var targets = new List<int>(); int? chosen;
            if (play.Kind == TargetKind.Enemy && play.Aiming && play.Target.HasValue) { targets.Add(play.Target.Value); chosen = play.Target; }
            else if (play.Kind == TargetKind.AllEnemies && play.Armed) { for (var i = 0; i < EnemyCount; i++) targets.Add(i); chosen = null; }
            else return;
            var said = HasBadges(Info(card)) || Info(card).Preview; var preview = ElementPreviewFor(index.Value, chosen);
            if (preview == null || !said && preview.Uncertain) return;
            var g = Game.Data.Glossary;
            var info = Info(card);
            var keyword = preview.ReactionKeyword && info.KeywordText.TryGetValue("reaction", out var kt) ? kt : "";
            foreach (var i in targets)
            {
                if (i >= EnemyCount || i >= enemyRects.Count) continue;
                var di = view[i];
                if (di >= preview.Enemies.Count) continue;
                var ep = preview.Enemies[di];
                var rows = chosen.HasValue ? ElementPreview.Rows(g, ep, keyword) : ElementPreview.Rows(g, ep, compact: true);
                if (rows.Count == 0 || !said && (ep.Weak.Count == 0 || !chosen.HasValue)) continue;   // a plain blow is said by its number and the bar
                var rect = enemyRects[i];
                var accent = ep.Reactions.Count > 0 ? ElementPreview.ReactionColor(g, ep.Reactions[0].Kind) : !said ? OpenInk : ep.After.HasValue ? ElementPreview.Ink(g, ep.After.Value.element) : new Rgba(200, 190, 220);
                ElementPreview.DrawBubble(canvas, Art, rect.CenterX, rect.Bottom + 46 + EntityWidget.EnemyHudDrop, rows, accent, fxTime, HandAreaY - 4);
            }
        }
    }
}
