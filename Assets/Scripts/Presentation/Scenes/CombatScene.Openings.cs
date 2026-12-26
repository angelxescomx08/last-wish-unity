using System;
using System.Collections.Generic;
using LastWish.Domain;

namespace LastWish.Presentation
{
    /// <summary>
    /// Who will take more damage, and how much (user, 2026-12-25: «que cuando le vayas a infligir más daño a un enemigo por algún efecto como vulnerable se te marque de
    /// alguna forma porque no se ve eso y es información útil para el jugador para planear sus turnos»):
    /// an enemy that suffers more carries a tag over its life bar ("+50 %", "+3"); a card under the pointer or in the hand says over each enemy it would hit what life it would
    /// take, in <see cref="OpenInk"/> when its weak points add to it, and the bar shows it; the card that points at one shows its real number, and the bubble below says why.
    /// </summary>
    public sealed partial class CombatScene
    {
        /// <summary>The colour of the damage that a weak point makes bigger, everywhere: the tag, the forecast, the number of the card and the one that jumps.</summary>
        public static readonly Rgba OpenInk = new Rgba(255, 176, 56);
        /// <summary>The explanation of a card of the hand stays under the life bars, so the enemies and what it would do to them are in sight.</summary>
        private const int TooltipTop = 308;
        private static readonly Rgba PlainInk = new Rgba(255, 238, 210);

        public static string WeakName(WeakPoint k) => k == WeakPoint.Vulnerable ? "Vulnerable" : k == WeakPoint.Marked ? "Marcado" : k == WeakPoint.Earth ? "Tierra" : k == WeakPoint.Brittle ? "Cristal de Escarcha" : k == WeakPoint.IceAge ? "Era Glacial" : "Corazón de Cristal";
        public static string WeakIcon(WeakPoint k) => k == WeakPoint.Vulnerable ? "vulnerable" : k == WeakPoint.Marked ? "marked" : k == WeakPoint.Earth ? "earth" : k == WeakPoint.Glass ? "damage" : "frozen";

        /// <summary>"+50 %", "+3", "+50 % +3": what every blow does of more.</summary>
        public static string WeakText(IReadOnlyList<Weakness> of)
        {
            double share = 1; Big flat = 0; foreach (var w in of) { share *= 1 + w.Percent / 100.0; flat += w.Flat; }
            var percent = (int)Math.Round((share - 1) * 100); return (percent > 0 ? "+" + percent + " %" : "") + (percent > 0 && flat > 0 ? " " : "") + (flat > 0 ? "+" + Numbers.Badge(flat) : "");
        }

        /// <summary>What the weak points of an enemy added to a play, all its casts together.</summary>
        private static Big OpenedBy(PlayResult result, int domain) { Big sum = 0; foreach (var cast in result.CastOpened) if (domain < cast.Length) sum += cast[domain]; return sum; }

        // ------------------------------------------------------------------ what the card in question would do
        private readonly List<PlayPreview> forecasts = new List<PlayPreview>(); private int forecastSig; private bool forecastValid;

        /// <summary>What the card under the pointer or in the hand would do to enemy <paramref name="i"/> (null: nothing, or it depends on luck). A card that aims is tried on each one.</summary>
        private EnemyPreview Forecast(int i)
        {
            if (TurnPlaying || state.Finished || sequence != null || !E(i).Alive) return null; var (index, card) = ConsideredCard(); if (card == null) return null;
            var aims = KindOf(Info(card)) == TargetKind.Enemy; if (play.Active && aims && play.Aiming && play.Target.HasValue && play.Target != i) return null;   // it points at another
            var preview = ForecastOf(index.Value, aims ? i : -1); var domain = view[i]; if (preview == null || preview.Uncertain || domain >= preview.Enemies.Count) return null;
            var of = preview.Enemies[domain]; return of.HpLoss > 0 || of.BlockLoss > 0 ? of : null;
        }
        private PlayPreview ForecastOf(int index, int target)
        {
            var sig = PlaySignature(index); if (!forecastValid || sig != forecastSig) { forecasts.Clear(); forecastSig = sig; forecastValid = true; }
            var slot = target + 1; while (forecasts.Count <= slot) forecasts.Add(null); return forecasts[slot] ?? (forecasts[slot] = ElementPreview.Preview(state, index, target < 0 ? null : Domain(target)) ?? Nothing);
        }
        private static readonly PlayPreview Nothing = new PlayPreview();

        /// <summary>The life the bar of an enemy says it would lose.</summary>
        private Big ForecastLoss(int i) => Forecast(i)?.HpLoss ?? 0;

        /// <summary>The tag of an enemy that suffers more and what the card would take from it, over its life bar.</summary>
        private void DrawOpening(Canvas canvas, int i, EnemyState enemy, IRect rect, StatusSet statuses)
        {
            if (TurnPlaying) return; var weak = enemy.Weaknesses(statuses); var of = Forecast(i); if (weak.Count == 0 && of == null) return;
            var raised = of != null && of.Opened > 0; var y = rect.Bottom + 1 + EntityWidget.EnemyHudDrop;
            if (weak.Count > 0) { openTags.Add((i, EntityWidget.DrawWeakTag(canvas, Art, rect.CenterX, y, WeakText(weak), weak.ConvertAll(w => WeakIcon(w.Kind)), raised, fxTime))); y -= EntityWidget.WeakTagH + 1; }
            if (of == null) return;
            var size = raised && play.Active ? 32 : 24; var blocked = of.HpLoss <= 0; var text = "−" + Numbers.Badge(blocked ? of.BlockLoss : of.HpLoss); var hop = raised ? (float)Math.Round(1.5 + 1.5 * Math.Sin(fxTime * 6)) : 0f;
            var icon = of.Killed && Art.HasIcon("lethal") ? Art.Icon("lethal") : blocked && Art.HasIcon("block") ? Art.Icon("block") : default; var w = PixelUi.InkTextWidth(Art, text, size, true) + (icon.Valid ? icon.W + 3 : 0);
            var x = (float)Math.Floor(rect.CenterX - w / 2f); var middle = y - size * 0.4f - hop; if (icon.Valid) { canvas.Blit(icon, x, (float)Math.Floor(middle - icon.H / 2f), 1); x += icon.W + 3; }
            PixelUi.InkText(canvas, Art, text, size, Anchor.MidLeft, x, middle, blocked ? FxLayer.BlockInk : raised ? OpenInk : PlainInk, true, true);
        }
        private readonly List<(int enemy, IRect rect)> openTags = new List<(int, IRect)>();
        /// <summary>The tags of the enemies that suffer more, as drawn (tests).</summary>
        public IReadOnlyList<(int enemy, IRect rect)> OpenTags => openTags;

        /// <summary>Hovering a tag says where it comes from.</summary>
        private TooltipContent OpeningTooltip()
        {
            foreach (var (i, rect) in openTags)
            {
                if (i >= EnemyCount || !rect.Inflate(4, 4).Contains(mouse.x, mouse.y)) continue; var weak = E(i).Weaknesses(); if (weak.Count == 0) return null;
                var content = new TooltipContent("Recibe más daño") { Icon = WeakIcon(weak[0].Kind), Accent = OpenInk, Subtitle = "Cada golpe tuyo a " + E(i).Definition.Name + ": " + WeakText(weak) };
                foreach (var w in weak) content.Lines.Add("[[" + WeakIcon(w.Kind) + "]]" + WeakName(w.Kind) + ": " + (w.Percent > 0 ? "+" + w.Percent + " % de daño" : "+" + w.Flat + " de daño por golpe") + ".");
                content.Lines.Add("  Al señalar una carta de daño verás cuánto le quitaría."); return content;
            }
            return null;
        }

        /// <summary>The damage number of the card that points at an enemy is what it will do to it.</summary>
        private void AimedNumber(ref CardShow show, CardDefinition card, int? target)
        {
            var domain = Domain(target); if (!domain.HasValue || KindOf(Info(card)) != TargetKind.Enemy) return; var printed = CardTotals.Damage(card, show.Ready); if (printed <= 0) return;
            var blow = state.BlowAgainst(card, domain.Value); if (blow <= 0) return; var before = printed + show.BonusDamage; show.Open = blow > before; show.BonusDamage = blow - printed;
        }
    }
}
