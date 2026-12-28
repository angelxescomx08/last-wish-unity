using System;
using System.Collections.Generic;
using System.Linq;

namespace LastWish.Domain
{
    /// <summary>The moves of the crowd (<c>EnemyCatalog.Crowd</c>): each one turns the code it was written with into an intent of its floor, and says what it does.</summary>
    public static partial class EnemyPatterns
    {
        private static EnemyIntent CrowdNext(EnemyState e)
        {
            var m = EnemyCatalog.CrowdOf(e.Definition.Ai); var phase = m.Phase;
            if (phase != null && !e.PhaseTwo && e.Hp * 2L <= e.MaxHp) { e.PhaseTwo = true; e.Step = 0; e.Statuses.Remove(StatusKind.Slumber); return CrowdMake(e, m, phase); }
            return CrowdTurn(e, m);
        }
        /// <summary>What it does when nothing makes it change: sleep, climb back up, let its count fall, and if not, its routine.</summary>
        private static EnemyIntent CrowdTurn(EnemyState e, CrowdMember m)
        {
            var f = e.Floor; var s = e.Statuses; var one = EnemyCatalog.Grow(1, f);
            if (s[StatusKind.Slumber] > 0)
            {
                var left = s[StatusKind.Slumber] - 1; var heals = EnemyCatalog.ScaleLife(4, f);
                return Make(m.Sleep, "Dormir", "Duerme" + (left > 0 ? "" : " y está a punto de despertarse") + ". Cada turno que lo dejas en paz se cura y gana " + one + " de Fuerza. Si lo golpeas, se despierta en el acto.", f, buffs: new[] { new StatusAmount(StatusKind.Strength, one) },
                    extras: new IntentExtras { HealSelf = heals, SetSelf = new[] { new StatusAmount(StatusKind.Slumber, left) } });
            }
            var wings = m.Starts(StatusKind.Flight);
            if (wings > 0 && s[StatusKind.Flight] <= 0)
            {
                var high = m.Tier == EnemyTier.Normal ? wings : wings + 2 * ++e.Charges; var hits = m.Tier != EnemyTier.Normal;   // the big ones do not fall for it twice so easily
                return Make(m.TakeOff, "Remontar el Vuelo", (hits ? "Vuelve a subir y te golpea de paso" : "Vuelve a subir") + ": gana " + high + " de Vuelo. Se cubre.", f, attack: hits ? 10 : 0, block: 10, buffs: St((StatusKind.Flight, high)));
            }
            if (m.Final != null && s[StatusKind.Countdown] == 1) { var last = CrowdMake(e, m, m.Final); last.Extras = Over(last.Extras, StatusKind.Countdown, m.Starts(StatusKind.Countdown) + 1); return last; }
            if (m.Starts(StatusKind.Shut) > 0) { e.Step++; return CrowdMake(e, m, m.Moves[s[StatusKind.Gaping] > 0 ? 1 : 0]); }
            var step = e.Step++; var order = e.PhaseTwo && m.Order2 != null ? m.Order2 : m.Order;
            return CrowdMake(e, m, order == "R" ? m.Moves[(Roll(e, step) * 31 + step * 17) % m.Moves.Length] : m.Moves[order[step % order.Length] - 'A']);
        }
        private static IntentExtras Over(IntentExtras x, StatusKind kind, Big n) { var y = x.Any ? x : new IntentExtras(); y.SetSelf = y.SetSelf.Concat(new[] { new StatusAmount(kind, n) }).ToArray(); return y; }

        private static readonly Dictionary<StatusKind, string> HarmNames = new Dictionary<StatusKind, string> {
            [StatusKind.Weak] = "Débil", [StatusKind.Frail] = "Frágil", [StatusKind.Vulnerable] = "Vulnerable", [StatusKind.Bleed] = "Sangrado", [StatusKind.Necrosis] = "Necrosis", [StatusKind.Exhaustion] = "Agotamiento", [StatusKind.Frostbite] = "Congelación",
            [StatusKind.Embers] = "Ascuas", [StatusKind.Static] = "Estática", [StatusKind.Poison] = "Veneno" };
        private static readonly Dictionary<StatusKind, string> GainNames = new Dictionary<StatusKind, string> { [StatusKind.Boil] = "Hervor", [StatusKind.Flight] = "Vuelo", [StatusKind.Scales] = "Escamas", [StatusKind.Thorns] = "Pinchos" };
        /// <summary>Statuses counted in turns: they do not grow with the floor.</summary>
        private static bool InTurns(StatusKind k) => k != StatusKind.Embers && k != StatusKind.Static && k != StatusKind.Poison;
        private static string And(List<string> list) => list.Count == 1 ? list[0] : string.Join(", ", list.Take(list.Count - 1)) + " y " + list[list.Count - 1];

        private static EnemyIntent CrowdMake(EnemyState e, CrowdMember m, CrowdMove w)
        {
            var f = e.Floor; var says = new List<string>(); if (w.Text != "") says.Add(w.Text);
            var harm = w.Debuffs.Select(d => new StatusAmount(d.kind, d.kind == StatusKind.Embers ? EnemyCatalog.Grow(d.n, f) : InTurns(d.kind) ? d.n : EnemyCatalog.Scale(d.n, f))).ToArray();
            if (harm.Length > 0) says.Add("Te deja " + And(harm.Select(d => HarmNames[d.Kind] + " " + d.Amount + (InTurns(d.Kind) ? d.Amount == 1 ? " turno" : " turnos" : "")).ToList()) + ".");
            var cards = new List<StatusCardSpawn>(); void Leaves(string id, int n, string one, string many) { if (n <= 0) return; cards.Add(new StatusCardSpawn(id, n, "discard")); says.Add("Mete " + n + " " + (n == 1 ? one : many) + " en tu descarte."); }
            Leaves("status_herida", w.Wounds, "Herida", "Heridas"); Leaves("status_moho", w.Mold, "Moho", "Mohos"); Leaves("status_espora", w.Spores, "Espora", "Esporas");
            IntentExtras x = null; IntentExtras X() => x ??= new IntentExtras();
            if (w.Steal > 0) { X().StealStrength = EnemyCatalog.Grow(w.Steal, f); x.StrengthFallback = EnemyCatalog.Grow(1, f); says.Add("Te roba hasta " + x.StealStrength + " de Fuerza."); }
            if (w.Siphon > 0) { X().SiphonBlockPercent = w.Siphon; says.Add("Se queda el " + w.Siphon + " % de tu escudo."); }
            if (w.Swallow > 0) { X().Swallow = w.Swallow; says.Add("Se traga " + w.Swallow + (w.Swallow == 1 ? " carta" : " cartas") + " de tu descarte."); }
            if (w.Drains) says.Add("Se cura lo que te quite."); if (w.Cleans) { X().Cleanse = true; says.Add("Se libra de todo lo que le hayas puesto."); }
            if (w.Heal > 0) { X().HealSelf = EnemyCatalog.ScaleLife(w.Heal, f); says.Add("Se cura " + x.HealSelf + "."); }
            var buffs = new List<StatusAmount>(); if (w.Strength > 0) buffs.Add(new StatusAmount(StatusKind.Strength, EnemyCatalog.Grow(w.Strength, f)));
            foreach (var g in w.Gains) buffs.Add(new StatusAmount(g.kind, EnemyCatalog.CrowdAmount(g.kind, g.n, f)));
            var gains = buffs.Where(b => b.Kind != StatusKind.Buried).Select(b => b.Amount + " de " + (b.Kind == StatusKind.Strength ? "Fuerza" : GainNames[b.Kind])).ToList(); if (gains.Count > 0) says.Add("Gana " + And(gains) + ".");
            if (buffs.Any(b => b.Kind == StatusKind.Buried)) says.Add("Hasta su próximo turno no le llega ningún golpe.");
            StatusAmount[] friends = null; if (w.AllyStrength > 0) { friends = new[] { new StatusAmount(StatusKind.Strength, EnemyCatalog.Grow(w.AllyStrength, f)) }; says.Add("Si tiene a alguien al lado, le da " + friends[0].Amount + " de Fuerza."); }
            if (w.Sets.Count > 0) X().SetSelf = w.Sets.Select(q => new StatusAmount(q.kind, q.n)).ToArray();
            if (w.Looks != HordeAim.None) { Aim(w.Looks, w.Aim, X()); if (w.Looks == HordeAim.Boil) x.SetSelf = x.SetSelf.Concat(St((StatusKind.Boil, 0))).ToArray(); }
            if ((w.Block > 0 || w.Guard > 0) && !w.Text.Contains("ubre")) says.Add("Se cubre.");
            int guard = w.Guard, block = w.Block; if (guard == 0 && w.Attack == 0 && x == null && friends == null && buffs.Count + harm.Length + cards.Count == 0) { guard = block; block = 0; }   // it only covers itself
            var hits = w.Looks == HordeAim.Parts ? HordeRules.Parts(e) : w.Hits;
            var intent = Make(w.Id, w.Name, string.Join(" ", says), f, w.Attack, hits, guard, block, buffs.Count > 0 ? buffs.ToArray() : null, harm.Length > 0 ? harm : null, friends, cards.Count > 0 ? cards.ToArray() : null, w.AllyBlock, extras: x, lifesteal: w.Drains);
            return w.Looks != HordeAim.None ? Aimed(intent) : intent;
        }

        /// <summary>What wakes it or puts its count back changes what it was going to do.</summary>
        private static void CrowdRefresh(EnemyState e)
        {
            var m = EnemyCatalog.CrowdOf(e.Definition.Ai); if (m == null) return;
            if (e.Woken) { e.Woken = false; if (e.Intent.Id == m.Sleep) e.Intent = CrowdTurn(e, m); }
            else if (m.Final != null && e.Intent.Id == m.Final.Id && e.Statuses[StatusKind.Countdown] > 1) e.Intent = CrowdTurn(e, m);
        }
    }
}
