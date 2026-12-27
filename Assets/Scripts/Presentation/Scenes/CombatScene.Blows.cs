using System;
using System.Collections.Generic;
using System.Linq;
using LastWish.Domain;

namespace LastWish.Presentation
{
    /// <summary>
    /// What strikes by itself (user, 2026-12-24: «Dagas Ocultas no se ve el ataque del todo claro […] una carta que hace que lluevan cuchillas cada
    /// turno y no se ve como animado»). Every blow the rules mark as thrown by something other than the card (<see cref="CombatState.SideBlows"/>)
    /// flies from what throws it (the pile a Daga Oculta comes out of, the badge of a power, the icon of a relic) and takes its life when it lands;
    /// the powers that act as a turn begins or ends do it one after another, each with its name and what it does (<see cref="CombatState.PowerActs"/>).
    /// </summary>
    public sealed partial class CombatScene
    {
        private const float ThrowFlight = 0.3f, PopTime = 0.22f, RainFall = 0.4f, ActGap = 0.22f;

        // ------------------------------------------------------------------ things that wait for their moment
        private readonly List<(float at, Action act)> soon = new List<(float, Action)>();
        private void Soon(float at, Action act) { if (at <= 0) act(); else soon.Add((at, act)); }
        private void UpdateSoon(float dt)
        {
            for (var i = 0; i < soon.Count; i++) soon[i] = (soon[i].at - dt, soon[i].act);
            foreach (var due in soon.Where(s => s.at <= 0).ToList()) { soon.Remove(due); due.act(); }
        }

        /// <summary>Life an enemy has already lost by the rules that has not been shown yet.</summary>
        private Big HeldOf(string id) { Big sum = 0; foreach (var h in heldLoss) if (h.id == id) sum += h.lost; return sum; }

        // ------------------------------------------------------------------ a card that shows itself as it acts
        private sealed class Pop { public CardDefinition Card; public float Age, X, Y; }
        private readonly List<Pop> pops = new List<Pop>();
        private const float PopLife = 0.6f;
        private void UpdatePops(float dt) { foreach (var p in pops) p.Age += dt; pops.RemoveAll(p => p.Age >= PopLife); }
        private void DrawPops(Canvas canvas)
        {
            foreach (var p in pops)
            {
                if (p.Age < 0) continue;
                var up = MathX.EaseOutCubic(Math.Min(1f, p.Age / PopTime)); var alpha = MathX.Clamp01((PopLife - p.Age) / 0.2f);
                canvas.PushAlpha(alpha); CardWidget.DrawAt(canvas, Game, p.Card, p.X, p.Y + 46 * (1 - up), CardShow.With(0, 0), 0.34f + 0.16f * up, 0f, null); canvas.PopAlpha();
            }
        }

        // ------------------------------------------------------------------ cards that come into her piles
        private sealed class Entering { public CardDefinition Card; public float Age, Stay; public (float x, float y) From, Show, To; }
        private readonly List<Entering> entering = new List<Entering>();
        private const float EnterRise = 0.2f, EnterStay = 0.4f, EnterFlight = 0.32f, EnterStep = 0.07f;
        private const int EnterShown = 6;
        private void UpdateEntering(float dt) { foreach (var e in entering) e.Age += dt; entering.RemoveAll(e => e.Age >= EnterRise + e.Stay + EnterFlight); }
        private void DrawEntering(Canvas canvas)
        {
            foreach (var e in entering)
            {
                if (e.Age < 0) continue;
                var up = MathX.EaseOutCubic(Math.Min(1f, e.Age / EnterRise)); var go = MathX.Clamp01((e.Age - EnterRise - e.Stay) / EnterFlight); go *= go;
                var x = e.From.x + (e.Show.x - e.From.x) * up; var y = e.From.y + (e.Show.y - e.From.y) * up;
                x += (e.To.x - x) * go; y += (e.To.y - y) * go - 60f * (float)Math.Sin(Math.PI * go);
                canvas.PushAlpha(up * (go > 0.85f ? (1f - go) / 0.15f : 1f)); CardWidget.DrawAt(canvas, Game, e.Card, x, y, CardShow.With(0, 0), (0.2f + 0.34f * up) * (1f - 0.6f * go), 8f * go, null); canvas.PopAlpha();
            }
        }

        /// <summary>The cards that have come into her piles (<see cref="CombatState.MadeCards"/>) show their face for a moment and fly in, with how many;
        /// <paramref name="from"/>: who brings them. Returns when they are in.</summary>
        private float TellMade(IEnumerable<MadeCard> made, float at, (float x, float y) from, bool label = true)
        {
            var end = at;
            foreach (var group in made.GroupBy(m => (m.Card.Id, m.Pile)))
            {
                var cards = group.ToList(); var pile = group.Key.Pile; var shown = Math.Min(EnterShown, cards.Count);
                var to = pile == "hand" ? (640f, 640f) : pile == "discard" ? (DiscardX + 34f, DiscardY + 34f) : (DrawX + 34f, DrawY + 34f);
                var stay = EnterStay; var step = shown > 1 ? Math.Min(82f, 330f / (shown - 1)) : 0f;
                for (var k = 0; k < shown; k++)
                    entering.Add(new Entering { Card = cards[k].Card, Age = -end - EnterStep * k, Stay = stay, From = from, Show = (640f + (k - (shown - 1) / 2f) * step, 300f), To = to });
                var landing = end + EnterRise + stay + EnterFlight; cues.Add(CombatCue.Buff, end + 0.05f);
                Soon(landing, () => combatFx.Impact(to, 0f, CombatFx.Steel));
                if (label) fx.AddText(pile == "hand" ? 640 : pile == "discard" ? DiscardX + 30 : DrawX + 30, pile == "hand" ? 560 : pile == "discard" ? DiscardY - 12 : DrawY - 32, "+" + cards.Count + " " + cards[0].Card.Name, HeldInk, 1.3f, landing - 0.1f);
                end = landing + EnterStep * (shown - 1);
            }
            return end;
        }

        // ------------------------------------------------------------------ who throws what
        private enum Throwing { Dagger, Rain, Sky, Bolt, Cut }

        /// <summary>How the blows of a source fly, from where, and in which colours.</summary>
        private (Throwing how, (float x, float y) from, Rgba[] pal) ThrowOf(string source)
        {
            switch (source)
            {
                case CombatState.DaggerId: return (Throwing.Dagger, (DrawX + 34, DrawY - 30), CombatFx.Steel);
                case "r_rapina": return (Throwing.Dagger, (DiscardX + 34, DiscardY + 10), CombatFx.Steel);
                case "r_tormenta_de_acero": case "r_lluvia_de_dagas": return (Throwing.Rain, HeroChest, CombatFx.Steel);
                case "t_ultimo_deseo": return (Throwing.Sky, HeroChest, CombatFx.Violet);
                case "r_numero_trece": return (Throwing.Sky, HeroChest, CombatFx.Blood);
                case "date_meteor": return (Throwing.Sky, HeroChest, CombatFx.Ember);
                case "wr_sin_armadura": return (Throwing.Bolt, HeroChest, CombatFx.Ward);
                case "shared_pain": case "wr_dolor_util": return (Throwing.Bolt, HeroChest, CombatFx.Blood);
                case "r_moneda_con_filo": return (Throwing.Dagger, (76f, 500f), CombatFx.Gold);
                case BreakerContent.Mercenary: return (Throwing.Cut, HeroChest, CombatFx.Gold);
                case BreakerContent.MasterDagger: return (Throwing.Rain, HeroChest, CombatFx.Gold);
                case BreakerContent.Glacier: return (Throwing.Cut, HeroChest, CombatFx.Cyan);
                case CombatState.FlyId: return (Throwing.Dagger, HeroChest, CombatFx.Curse);
                case "wr_muralla_de_espejos": return (Throwing.Bolt, HeroChest, CombatFx.Ward);
                case "mg_pozo_sin_fondo": return (Throwing.Bolt, HeroChest, CombatFx.Cyan);
                case "trait_mage": return (Throwing.Bolt, HeroChest, CombatFx.Violet);
                case "icicle": return (Throwing.Sky, HeroChest, CombatFx.Cyan);
                case "r_pulso_venenoso": case "pocket_cobra": return (Throwing.Cut, HeroChest, CombatFx.Toxic);
                case "m_reglas_nuevas": return (Throwing.Bolt, HeroChest, CombatFx.Ward);
                case "m_la_bestia": case StrategyContent.Scythe: case StrategyContent.Spear: return (Throwing.Cut, HeroChest, source == "m_la_bestia" ? CombatFx.Blood : CombatFx.Gold);
            }
            var icon = RelicIconAt(source);
            if (icon.HasValue) return (source == "throwing_knife" ? Throwing.Dagger : Throwing.Bolt, icon.Value, source == "throwing_knife" ? CombatFx.Steel : source == "storm_orb" ? CombatFx.Cyan : CombatFx.Blood);
            return (Throwing.Dagger, HeroChest, CombatFx.Steel);
        }

        /// <summary>Where a relic shows in the top bar (the button of the collection when it is not among the first ones), or null: not a relic she has.</summary>
        private (float x, float y)? RelicIconAt(string tag)
        {
            if (!relics.Any(r => r.Definition.Tag == tag)) return null;
            for (var i = 0; i < relicRects.Count && i < slots.Count; i++) if (slots[i].Parts.Any(p => p.Definition.Tag == tag)) return (relicRects[i].CenterX, relicRects[i].CenterY);
            return (relicCollectionRect.CenterX, relicCollectionRect.CenterY);
        }

        /// <summary>Sources whose own label already says what happened (<see cref="UniqueText"/>).</summary>
        private static readonly HashSet<string> AlreadyTold = new HashSet<string> { "t_ultimo_deseo", "r_numero_trece", "date_meteor", "shared_pain", "throw_weapon", StrategyContent.Scythe };

        /// <summary>Name on the banner of what threw a blow; null: nothing to say.</summary>
        private string ThrowerName(string source, CardDefinition played)
        {
            if (AlreadyTold.Contains(source) || played != null && CardFusion.Leaves(played).Any(l => l.Id == source)) return null;
            foreach (var r in relics) if (r.Definition.Tag == source) return r.Definition.Name;
            foreach (var p in state.InPlay) if (CardFusion.Leaves(p).Any(l => l.Id == source)) return p.Name;
            return source == CombatState.DaggerId ? "Daga Oculta" : source == CombatState.FlyId ? "Mosca" : LegendContent.IsTrait(source) ? LegendContent.Traits.Values.First(t => t.Tag == source).Name : null;
        }

        // ------------------------------------------------------------------ the blows
        /// <summary>Shows <paramref name="blows"/> from <paramref name="at"/>, each volley after the one before, and returns when the last one lands.
        /// <paramref name="find"/>: the place of an enemy on the screen. <paramref name="landed"/>: when each one takes its life (null: the bars wait
        /// for it, <see cref="Hold"/>). The more there are, the faster they come.</summary>
        private float TellBlows(IReadOnlyList<SideBlow> blows, float at, Func<string, int?> find, CardDefinition played = null, bool named = true, List<(float at, string id, Big lost)> landed = null)
        {
            if (blows.Count == 0) return at;
            var volleys = blows.GroupBy(b => b.Volley).Select(v => v.ToList()).ToList();
            var gap = Math.Max(0.05f, Math.Min(0.24f, 1.6f / volleys.Count)); var last = at; string running = null;
            for (var k = 0; k < volleys.Count; k++)
            {
                var source = volleys[k][0].Source;
                if (OfLegion(source))   // they strike together, in a moment of their own
                {
                    var whole = new List<SideBlow>(volleys[k]); while (k + 1 < volleys.Count && volleys[k + 1][0].Source == source) whole.AddRange(volleys[++k]);
                    if (running != null) at += 0.12f; if (whole[0].Phase == BlowPhase.Play) at = Math.Max(0f, at - RunAhead);
                    last = Math.Max(last, TellLegion(whole, at, find, named, landed)); at += RankGap; running = null; continue;
                }
                var (how, from, pal) = ThrowOf(source);
                if (source != running)
                {
                    if (running != null) at += 0.12f;
                    running = source; var many = 0; while (k + many < volleys.Count && volleys[k + many][0].Source == source) many++;
                    var name = named ? ThrowerName(source, played) : null;
                    if (name != null)
                    {
                        Big sum = 0; for (var j = k; j < k + many; j++) foreach (var b in volleys[j]) sum += b.Lost;
                        banners.Add(source == CombatState.DaggerId ? "attack_2" : "ritual", name + (many > 1 ? " ×" + many : ""),
                            (source == CombatState.DaggerId ? "Se lanza sola al robarla: " : "") + Numbers.FormatInt(sum) + " de daño", at, Math.Max(0.7f, many * gap));
                    }
                    if (RelicIconAt(source) is (float rx, float ry)) combatFx.Impact((rx, ry), at, pal);
                    var power = state.InPlay.FirstOrDefault(p => CardFusion.Leaves(p).Any(l => l.Id == source)); if (power != null) { var id = power.Id; Soon(at, () => powerBar.Flash(id)); }
                }
                var start = at;
                if (source == CombatState.DaggerId)
                {
                    pops.Add(new Pop { Card = hiddenDagger ?? (hiddenDagger = CombatState.HiddenDagger()), Age = -at, X = DrawX + 34 - 26 * (k % 3), Y = DrawY - 34 });
                    cues.Add(CombatCue.Buff, at); start += PopTime; from = (DrawX + 34 - 26 * (k % 3), DrawY - 34);
                }
                var most = volleys[k].Aggregate(Big.Zero, (m, b) => Num.Max(m, b.Lost)); var might = MightOfThrow(source, most, volleys[k].All(b => b.Killed));
                var n = 0;
                foreach (var b in volleys[k])
                {
                    var i = find(b.EnemyId); if (!i.HasValue || i.Value >= enemyRects.Count) continue;
                    var rect = enemyRects[i.Value]; var hitAt = start + (how == Throwing.Rain ? RainFall : how == Throwing.Cut ? 0.12f : ThrowFlight) + 0.06f * n++;
                    switch (how)
                    {
                        case Throwing.Dagger: combatFx.Blade(from, Mid(rect), hitAt, ThrowFlight, pal, might); combatFx.Slash(rect, hitAt, pal, false, k, might); break;
                        case Throwing.Rain: combatFx.BladeRain(rect, hitAt, pal, might); combatFx.Slash(rect, hitAt, pal, k % 2 == 1, k, might * 0.6f); break;
                        case Throwing.Sky: combatFx.Bolt((rect.CenterX - 170, -20), Mid(rect), hitAt, ThrowFlight, pal, might); combatFx.Impact(Mid(rect), hitAt, pal, might); break;
                        case Throwing.Bolt: combatFx.Bolt(from, Mid(rect), hitAt, ThrowFlight, pal, might); combatFx.Slash(rect, hitAt, pal, false, k, might); break;
                        default: combatFx.Slash(rect, hitAt, pal, true, k, might); break;
                    }
                    if (b.Lost > 0)
                    {
                        if (landed != null) landed.Add((hitAt, b.EnemyId, b.Lost)); else Hold(b.EnemyId, b.Lost, hitAt);
                        EnemyHit(i.Value, b.Lost, b.Killed, MaxHpOf(b.EnemyId, b.Lost), true, hitAt, false, null, b.Opened > 0);
                    }
                    else { combatFx.Impact(Mid(rect), hitAt, CombatFx.Ward); cues.Add(CombatCue.EnemyGuard, hitAt); }
                    last = Math.Max(last, hitAt);
                }
                at += gap;
            }
            return last;
        }
        private CardDefinition hiddenDagger;
        private Big MaxHpOf(string id, Big otherwise) { foreach (var e in state.Enemies) if (e.Id == id) return e.MaxHp; return otherwise; }

        // ------------------------------------------------------------------ the powers that act by themselves
        /// <summary>The powers that acted as the turn ended or began, one after another: the badge lights, its name and what it did come up as a banner,
        /// and it reaches whoever it reaches. Returns when they are done; <paramref name="told"/> gets the volleys already shown.</summary>
        private float TellActs(BlowPhase phase, float at, Func<string, int?> find, HashSet<int> told, List<(float at, string id, Big lost)> landed = null)
        {
            var g = Game.Data.Glossary; var acts = state.PowerActs.Where(a => a.Phase == phase).ToList();
            var pace = acts.Count > 4 ? 0.6f : 1f;
            foreach (var act in acts)
            {
                var id = act.Power.Id; var from = BadgeOf(act.Power) ?? CastFrom; Soon(at, () => powerBar.Flash(id));
                var blows = state.SideBlows.Where(b => b.Volley >= act.Volley && b.Volley < act.Volley + act.Volleys).ToList(); foreach (var b in blows) told.Add(b.Volley);
                var end = at + 0.4f * pace; var reach = at + 0.28f; var best = 0f;
                float Grown(string what, Big amount) { var m = MightOf(what + ":" + id, amount, 0, 2); best = Math.Max(best, m); return m; }
                end = Math.Max(end, TellBlows(blows, at + 0.1f, find, act.Power, false, landed));
                foreach (var one in act.Statuses.GroupBy(s => s.enemyId))
                {
                    var i = find(one.Key); if (!i.HasValue || i.Value >= enemyRects.Count) continue;
                    var row = 0; var rect = enemyRects[i.Value];
                    foreach (var (_, kind, gain) in one)
                    {
                        var might = Grown(kind.ToString(), gain);
                        var name = g.StatusName.TryGetValue(kind, out var n) ? n : kind.ToString(); if (kind == StatusKind.Frozen) continue;
                        if (row == 0) { combatFx.Bolt(from, Mid(rect), reach, ThrowFlight, PaletteOf(kind), might); combatFx.Impact(Mid(rect), reach, PaletteOf(kind), might); }
                        EnemyRow(one.Key, "+" + gain + " " + name, StatusInk(g, kind), reach + 0.08f * row++, g.StatusIconOf(name));
                    }
                    end = Math.Max(end, reach + 0.1f);
                }
                if (act.Block > 0 && playerRect.HasValue)
                { fx.AddBlockFlash(playerRect.Value, act.Block, false, at + 0.1f); combatFx.Shield(HeroFront, at + 0.1f, CombatFx.ShieldMode.Gain, Grown("block", act.Block)); cues.Add(CombatCue.Block, at + 0.1f); if (phase == BlowPhase.TurnStart) heldBlock.Add((act.Block, at + 0.1f)); }
                if (act.Strength > 0) { HeroRow("+" + act.Strength + " Fuerza", StrengthText, at + 0.1f, "strength"); combatFx.Rise(HeroArea, at + 0.1f, CombatFx.Gold, false, Grown("strength", act.Strength)); cues.Add(CombatCue.Buff, at + 0.1f); }
                if (act.Healed > 0 && playerRect.HasValue) { fx.AddGain(playerRect.Value, act.Healed, HealText, "heal", null, at + 0.1f); combatFx.Rise(HeroArea, at + 0.1f, CombatFx.Toxic, false, Grown("heal", act.Healed)); }
                if (best > 0) Grows(CardFusion.Leaves(act.Power).First().Id, Math.Max(best, grown.TryGetValue(CardFusion.Leaves(act.Power).First().Id, out var had) ? had : 0));
                if (act.Mana > 0) fx.AddText(ManaCx + 14, ManaCy - ManaR - 14, "+" + act.Mana + " maná", ArcaneText, 1.2f, at + 0.1f);
                if (act.Cards > 0) fx.AddText(DrawX + 30, DrawY - 12, "+" + act.Cards + (act.Cards == 1 ? " carta" : " cartas"), HeldInk, 1.1f, at + 0.1f);
                var next = Math.Max(end, at + 0.45f * pace) + ActGap * pace;
                banners.Add("ritual", act.Power.Name, ActText(act, blows), at, Math.Max(0.3f, next - at - ActionBanners.FadeIn - ActionBanners.FadeOut), true);
                log.Effect(state.Turn - (phase == BlowPhase.TurnEnd ? 1 : 0), "ritual", act.Power.Name, new[] { ActText(act, blows) + "." }, null);
                at = next;
            }
            return at;
        }

        /// <summary>"7 de daño a todos · +4 Fuego · +10 de escudo".</summary>
        private string ActText(PowerAct act, IReadOnlyList<SideBlow> blows)
        {
            var parts = new List<string>(); var g = Game.Data.Glossary;
            if (act.HpLost > 0) parts.Add("pierdes " + act.HpLost + " de vida");
            foreach (var v in blows.GroupBy(b => b.Volley).Take(1))
            {
                var most = v.Aggregate(Big.Zero, (m, b) => Num.Max(m, b.Lost)); var all = blows.Aggregate(Big.Zero, (m, b) => m + b.Lost);
                parts.Add(v.Count() > 1 || act.Volleys == 1 && state.Enemies.Count(e => e.Alive) > 1 && blows.Count > 1 ? Numbers.FormatInt(most) + " de daño a todos" : Numbers.FormatInt(all) + " de daño");
            }
            foreach (var kind in act.Statuses.GroupBy(s => s.kind).Take(2))
                parts.Add("+" + kind.Aggregate(Big.Zero, (m, s) => Num.Max(m, s.gain)) + " de " + (g.StatusName.TryGetValue(kind.Key, out var n) ? n : kind.Key.ToString()) + (kind.Count() > 1 ? " a todos" : ""));
            if (act.Block > 0) parts.Add("+" + act.Block + " de escudo");
            if (act.Strength > 0) parts.Add("+" + act.Strength + " de Fuerza");
            if (act.Healed > 0) parts.Add("+" + act.Healed + " de vida");
            if (act.Mana > 0) parts.Add("+" + act.Mana + " de maná");
            if (act.Cards > 0) parts.Add(act.Cards == 1 ? "robas 1 carta" : "robas " + act.Cards + " cartas");
            return string.Join(" · ", parts);
        }

        private static Rgba[] PaletteOf(StatusKind kind)
        {
            switch (kind)
            {
                case StatusKind.Fire: return CombatFx.Ember; case StatusKind.Water: return CombatFx.Ward; case StatusKind.Earth: return CombatFx.Warm; case StatusKind.Air: return CombatFx.Cyan;
                case StatusKind.Poison: return CombatFx.Toxic; default: return CombatFx.Curse;
            }
        }

        /// <summary>The same moment with what those blows took: the bars go down blow by blow before the enemies act.</summary>
        private static TurnFrame Less(TurnFrame f, int enemy, Big lost)
        {
            var hp = (Big[])f.EnemyHp.Clone(); if (enemy >= 0 && enemy < hp.Length) hp[enemy] = Big.Positive(hp[enemy] - lost);
            return new TurnFrame { Moment = f.Moment, Actor = f.Actor, Blow = f.Blow, Hp = f.Hp, Block = f.Block, Hero = f.Hero, EnemyHp = hp, EnemyBlock = f.EnemyBlock, EnemyStatuses = f.EnemyStatuses };
        }
    }
}
