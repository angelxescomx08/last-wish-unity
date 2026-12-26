using System;
using System.Collections.Generic;
using System.Linq;
using LastWish.Domain;

namespace LastWish.Presentation
{
    /// <summary>
    /// The relics in sight in the room of the machine, one above another beside it: what each one is and what it costs, for whoever does not want to leave it to the capsules
    /// (user, 2026-12-26: «el otro que sería de puras reliquias, que serían los gachapones»). The scene tells it what is under the pointer and draws it while the machine is still.
    /// </summary>
    public sealed class RelicShowcase
    {
        public const int X = 544, Y = 122, W = 396, H = 170, Gap = 8;
        public const float FlyT = 0.6f;
        public static IRect RectOf(int i) => new IRect(X, Y + i * (H + Gap), W, H);

        private readonly GameContext game; private readonly RunState run; private readonly OfferPanel panel;
        private readonly List<RelicOffer> relics; private readonly HashSet<int> sold = new HashSet<int>(); private readonly ChoiceRecord choice;
        private int purchases, flying = -1, shaking = -1; private float flyT, shakeT, time;

        public RelicShowcase(GameContext game, RunState run, IList<RelicOffer> stock = null)
        {
            this.game = game; this.run = run; panel = new OfferPanel(game); relics = (stock ?? run.PickShowcase()).ToList();
            choice = game.Track(p => p.OfferRelics(run, "shop", relics.Select(r => r.Definition)));
        }

        public IReadOnlyList<RelicOffer> Relics => relics;
        public bool Sold(int i) => sold.Contains(i);
        /// <summary>The relic on its way to the counter (−1: none), which does not count it yet.</summary>
        public int Flying => flying;
        public Big Price => run.ShopOfferPrice(RunState.RelicPrice, true, purchases);
        public OfferView View(int i) => panel.Relic(relics[i], RectOf(i), Price, RunState.RelicPrice, run.Gold, sold.Contains(i));
        public OfferPanel Panel => panel;
        public int At(float x, float y) { for (var i = 0; i < relics.Count; i++) if (RectOf(i).Contains(x, y)) return i; return -1; }

        /// <summary>Buys it, or says why not (null: bought).</summary>
        public string Buy(int i)
        {
            var price = Price;
            if (sold.Contains(i) || run.Gold < price) { shaking = i; shakeT = 0.35f; game.Sound.PlayError(); return sold.Contains(i) ? "Esa ya es tuya." : "Te faltan " + Numbers.FormatGold(price - run.Gold) + " de oro."; }
            if (price == 0) run.UseVoucher();
            run.Spend(price); purchases++; sold.Add(i); run.AcquireRelic(relics[i]); var bought = relics[i].Definition;
            game.Track(p => { p.Pick(choice, bought.Id); p.RelicGained(run, bought, "shop"); });
            flying = i; flyT = 0; game.Sound.PlayPurchase(); return null;
        }

        /// <summary>True on the frame the relic reaches the counter.</summary>
        public bool Update(float dt)
        {
            time += dt; shakeT = Math.Max(0f, shakeT - dt); if (flying < 0) return false;
            flyT += dt; if (flyT < FlyT) return false;
            flying = -1; return true;
        }

        public void Draw(Canvas canvas, int hovered, bool busy)
        {
            for (var i = 0; i < relics.Count; i++)
                panel.DrawRelic(canvas, View(i), relics[i], hovered == i && !busy && !sold.Contains(i), busy, flying == i, shaking == i && shakeT > 0 ? (float)Math.Round(Math.Sin(shakeT * 60) * 3 * shakeT / 0.35f) * 2 : 0f, run.Gold, time, i * 1.3f);
        }

        public void DrawFlight(Canvas canvas, float toX, float toY)
        {
            if (flying < 0) return; var from = View(flying).Art; var u = flyT / FlyT; u = u > 1 ? 1 : 1 - (1 - u) * (1 - u) * (1 - u);
            float x0 = from.CenterX, y0 = from.CenterY - 6; var x = x0 + (toX - x0) * u; var y = y0 + (toY - y0) * u - 90 * (float)Math.Sin(Math.PI * u);
            Glows.Draw(canvas, game.Art, x, y, 40, Glows.Scaled(CardWidget.RarityColor(relics[flying].Definition.Rarity), 0.6));
            RelicViewer.DrawRelicIcon(canvas, game.Art, relics[flying].Definition.Name, (int)Math.Round((64 - 34 * u) / 2) * 2, x, y, 1f, relics[flying].Chroma);
        }

        /// <summary>On a phone: what the relic she has tapped is, large, and that a second tap buys it.</summary>
        public void DrawLooked(Canvas canvas, int i)
        {
            if (i < 0 || sold.Contains(i) || game.Data == null) return; var v = View(i); var content = CatalogView.RelicTip(game, relics[i].Definition, relics[i].Chroma);
            content.Lines.Add("[[coin]]" + (v.Affordable ? "Tócala otra vez para comprarla: " + (v.Price == 0 ? "gratis" : v.Price + " de oro") + "." : "Te faltan " + (v.Price - run.Gold) + " de oro."));
            Tooltip.Draw(canvas, game, content, (v.Rect.CenterX, v.Rect.CenterY), (RectF)v.Rect, clear: new RectF(8, 60, X - 20, Canvas.Height - 68));
        }
    }
}
