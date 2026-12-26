using System;
using LastWish.Domain;

namespace LastWish.Presentation
{
    /// <summary>
    /// A fight with the fingers (user, 2026-12-25: «podrías hacer la versión ya para jugar en celular»). A finger on the hand looks: the card under it grows, says all it does and what
    /// it would do to each enemy, and sliding along the hand goes from card to card. To play it: drag it up (onto an enemy if it aims), or tap an enemy, or tap the card again.
    /// A tap on anybody explains it, and a finger that stays opens the whole explanation. The rest of the screen is the mouse of <see cref="FingerInput"/>.
    /// </summary>
    public sealed partial class CombatScene
    {
        private enum Touching { None, Hand, Card, Body, Floor }
        private Touching touching = Touching.None;
        private (float x, float y) touchStart; private bool touchMoved, touchInspected; private int touchWho; private CardDefinition touchCard, touchWas;
        /// <summary>A finger this far above where it landed takes the card out of the hand.</summary>
        private const float LiftBy = 46f;

        /// <summary>The card of the hand that is being looked at (it stays up after the finger leaves it), or null.</summary>
        public CardDefinition LookedCard => hoveredCard.HasValue && hoveredCard.Value < state.Hand.Count ? state.Hand[hoveredCard.Value] : null;
        /// <summary>Where the explanation of a card of the hand goes on a phone: the hero's side, over the hand; the enemies are on the other one.</summary>
        private static RectF HandTipArea => new RectF(8, TopBarH + 6, 742, 718 - CardWidget.CardH * HoverScale - 6 - (TopBarH + 6));

        private bool OnHand((float x, float y) p) => CardAt(p).HasValue || p.y >= HandAreaY + 24 && p.x > CardAreaX0 - 30 && p.x < CardAreaX1 + 30 && state.Hand.Count > 0;

        /// <summary>The card of the hand nearest to a finger that slides along it: the one that is up does not hide its neighbours.</summary>
        private int? CardAlong(float x)
        {
            int? best = null; var near = float.MaxValue; var poses = HandLayout(state.Hand.Count, null, null);
            foreach (var pair in poses) { if (deals.TryGetValue(state.Hand[pair.Key], out var d) && d.Waiting) continue; var way = Math.Abs(pair.Value.X - x); if (way < near) { near = way; best = pair.Key; } }
            return near < CardWidget.CardW ? best : null;
        }

        private void Look(int? card)
        {
            var was = hoveredCard; ClearHover(); hoveredCard = card; if (card.HasValue && card != was) Sound.PlayNav();
        }

        public override bool OnFinger(FingerPhase phase, float x, float y)
        {
            var p = (x, y);
            if (phase == FingerPhase.Down)
            {
                touching = Touching.None; if (!play.Active && TouchNote(x, y)) return true; if (overlay != null || !HandFree || state.Pick != null || PresentationBusy && FightOver) return false;
                if (y < TopBarH || logStrip.Rect.Contains(x, y) || play.Active) { play.Cancel(); return false; }
                touchStart = p; touchMoved = touchInspected = false; touchWas = LookedCard; mouse = p;
                if (enemyPhase > 0 && state.Turn > 1 && !OnHand(p)) return false;   // the enemies are only hurried
                if (OnHand(p) && !OnSmallThings(p))
                {
                    var i = CardAt(p) ?? CardAlong(x); if (!i.HasValue) return false;
                    touching = Touching.Hand; touchCard = state.Hand[i.Value]; Look(i); return true;
                }
                if (y >= HandAreaY) return false;                                       // the piles, the mana, the buttons
                var who = InspectableAt(p); touching = who.HasValue ? Touching.Body : Touching.Floor; touchWho = who ?? -2; return true;
            }
            var far = Math.Abs(x - touchStart.x) + Math.Abs(y - touchStart.y) > FingerInput.Slop; touchMoved |= far;
            switch (phase)
            {
                case FingerPhase.Move: FingerMoved(p); break;
                case FingerPhase.Up: FingerMoved(p); FingerLifted(p); touching = Touching.None; break;
                case FingerPhase.Cancel: play.Cancel(); touching = Touching.None; break;
            }
            return true;
        }

        /// <summary>The buttons that lie over the area of the hand.</summary>
        private bool OnSmallThings((float x, float y) p) => ((RectF)handCollectionRect).Inflate(12, 16).Contains(p) || ElementsRelevant() && ((RectF)ElementsButtonRect).Inflate(16, 16).Contains(p);

        private void FingerMoved((float x, float y) p)
        {
            mouse = p;
            if (touching == Touching.Card) { play.Move(p, EnemyFor(p)); return; }
            if (touching != Touching.Hand) return;
            if (p.y < touchStart.y - LiftBy && p.y < HandAreaY + 90)
            {
                var index = IndexOf(touchCard); if (!index.HasValue) { touching = Touching.None; return; }
                PickCard(index.Value, touchStart); if (!play.Active) { touching = Touching.None; Look(index); return; }   // it cannot be played, and it has said why
                touching = Touching.Card; play.Move(p, EnemyFor(p)); return;
            }
            if (!touchMoved) return; var along = CardAlong(p.x); if (!along.HasValue || along == hoveredCard) return;
            touchCard = state.Hand[along.Value]; Look(along);
        }

        /// <summary>Whom the card under the finger is for: the enemy there, or the only one there is wherever the finger lets go of it.</summary>
        private int? EnemyFor((float x, float y) p)
        {
            var there = EnemyAt(p); if (there.HasValue || p.y >= HandAreaY) return there; var alive = AliveViews(); return alive.Count == 1 ? alive[0] : (int?)null;
        }

        private int? IndexOf(CardDefinition card) { for (var i = 0; i < state.Hand.Count; i++) if (ReferenceEquals(state.Hand[i], card)) return i; return null; }

        private void FingerLifted((float x, float y) p)
        {
            var tapped = !touchMoved && !touchInspected;
            switch (touching)
            {
                case Touching.Card:
                    var card = touchCard; Finish(play.Release(p, EnemyFor(p))); play.Cancel(); hoveredCard = IndexOf(card); break;   // back in the hand it is still the one she looks at
                case Touching.Hand:
                    if (tapped && ReferenceEquals(touchCard, touchWas)) PlayLooked(null); break;
                case Touching.Body:
                    if (!tapped) break;
                    if (touchWas != null && TakesTarget(touchWas, touchWho)) { PlayLooked(touchWho); break; }
                    Look(null); hoveredDetail = DetailNear(p); if (hoveredDetail.HasValue) break; if (touchWho >= 0) hoveredEnemy = touchWho; else hoveredPlayer = true; break;
                case Touching.Floor:
                    if (!tapped) break; Look(null); hoveredDetail = DetailNear(p); break;
            }
        }

        /// <summary>The card she looks at is played by tapping this one: an enemy if it hurts them, herself if it is for her.</summary>
        private bool TakesTarget(CardDefinition card, int who) { var kind = KindOf(Info(card)); return kind == TargetKind.Self ? who == -1 : who >= 0 && who < EnemyCount && E(who).Alive; }

        /// <summary>Plays the card she looks at, on <paramref name="who"/>, or by tapping the card itself: alone in front of her there is nothing to choose.</summary>
        private void PlayLooked(int? who)
        {
            var index = hoveredCard ?? IndexOf(touchWas); if (!index.HasValue) return; var card = state.Hand[index.Value];
            var target = who >= 0 ? who : null; var aims = KindOf(Info(card)) == TargetKind.Enemy; var alive = AliveViews();
            if (aims && !target.HasValue) { if (alive.Count != 1) { Look(index); askTarget = 1.4f; return; } target = alive[0]; }
            PickCard(index.Value, null); if (!play.Active) { Look(index); return; }
            play.Cancel(); Finish(new PlayRequest(index.Value, aims ? target : null)); ClearHover();
        }
        private float askTarget;

        public override void WhileHeld(float seconds)
        {
            if (touching != Touching.Body || touchMoved || touchInspected || seconds < LongPress) return;
            touchInspected = true; OpenInspect(touchWho); touching = Touching.None;
        }

        /// <summary>An intent, a status or a power near a fingertip.</summary>
        private Detail? DetailNear((float x, float y) p)
        {
            var hit = DetailAt(p); for (var ring = 8; !hit.HasValue && ring <= 16; ring += 8)
                for (var k = 0; !hit.HasValue && k < 8; k++) hit = DetailAt((p.x + ring * (float)Math.Cos(k * Math.PI / 4), p.y + ring * (float)Math.Sin(k * Math.PI / 4)));
            return hit;
        }

        /// <summary>What she can do with the card she looks at, at the feet of the enemies.</summary>
        private void DrawFingerHint(Canvas canvas)
        {
            if (overlay != null || LookedCard == null || !HandFree) return; var card = LookedCard; if (!CanPlayNow(card)) return;
            var text = KindOf(Info(card)) == TargetKind.Enemy && AliveViews().Count > 1 ? "Toca a un enemigo o arrástrala hasta él" : "Tócala otra vez o arrástrala hacia arriba";
            var color = askTarget > 0 && (int)(askTarget * 8) % 2 == 0 ? Rgba.White : TargetingColor;
            Txt.OutlinedAt(canvas, Fonts.Get(15), text, Anchor.Center, 1000, HandAreaY - 22, color);
        }

        public override string TapKey(float x, float y) => (overlay as ITapped)?.KeyAt(x, y);
        /// <summary>The piles open at once; a finger that stays on them reads what they are.</summary>
        public override TapStyle TapStyleAt(float x, float y) =>
            overlay == null && (drawPileRect.HasValue && drawPileRect.Value.Contains(x, y) || discPileRect.HasValue && discPileRect.Value.Contains(x, y)) ? TapStyle.Act : TapStyle.LookFirst;
    }
}
