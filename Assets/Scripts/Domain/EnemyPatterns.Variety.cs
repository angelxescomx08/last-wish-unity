using System;
using System.Collections.Generic;

namespace LastWish.Domain
{
    /// <summary>
    /// Intent patterns of the variety enemies (<see cref="EnemyCatalog.VarietyDefinitions"/>). Every number and Spanish intent text of theirs
    /// lives here; attacks, block and heals are given at floor 1 and scaled by <c>Make</c>. What they do through a status grows too
    /// (<see cref="EnemyCatalog.Grow"/>, <see cref="EnemyCatalog.Scale"/>), so they are still themselves on a deep floor.
    /// </summary>
    public static partial class EnemyPatterns
    {
        private static EnemyIntent VarietyNext(EnemyState enemy, IReadOnlyList<EnemyState> enemies)
        {
            var intent = VarietyCycle(enemy, enemy.Step++);
            if (!HasAlly(enemy, enemies)) { intent.AllyBuffs = NoStatuses; intent.AllyBlock = 0; }
            return intent;
        }

        private static EnemyIntent VarietyCycle(EnemyState e, int step)
        {
            var f = e.Floor;
            switch (e.Definition.Ai)
            {
                case "vela":
                    switch (step % 3)
                    {
                        case 0: return Make("wax_breath", "Soplo de Cera", "Te sopla encima su propia llama.", f, attack: 9);
                        case 1: return Make("hot_wax", "Cera Caliente", "Te salpica de cera hirviendo: Frágil 1 turno.", f, attack: 7, debuffs: St((StatusKind.Frail, 1)));
                        default: var wick = EnemyCatalog.Grow(1, f); return Make("flare_up", "Avivar la Llama", "Su llama crece: gana " + wick + " de Pabilo y se cubre.", f, block: 6, buffs: St((StatusKind.Wick, wick)));
                    }
                case "mano":
                    switch (step % 4)
                    {
                        case 0: return Snatch(f);
                        case 1: var bit = EnemyCatalog.ScaleLife(5, f); return Make("long_fingers", "Dedos Largos", "Dos tirones: cada uno que te haga daño te quita " + bit + " de oro.", f, attack: 5, hits: 2, extras: new IntentExtras { StealGold = bit });
                        case 2: return Make("count_coins", "Contar Monedas", "Se pone a contar tu oro: gana 1 de Fuerza y se cubre. Al turno siguiente se irá con él.", f, block: 9, buffs: St((StatusKind.Strength, 1)));
                        default:
                            if (e.Statuses[StatusKind.Loot] > 0) return Make("smoke_out", "Bomba de Humo", "Desaparece con todo tu oro. ¡Mátala antes de que acabe este turno!", f, extras: new IntentExtras { Flee = true });
                            e.Step = 1; return Snatch(f);   // it does not leave with empty hands
                    }
                case "medusa":
                    switch (step % 3)
                    {
                        case 0: var few = EnemyCatalog.Scale(3, f); return Make("sting", "Picadura Eléctrica", "Te pica y te deja cargado: Estática " + few + ".", f, attack: 9, debuffs: St((StatusKind.Static, few)));
                        case 1: return Make("tentacle_lash", "Latigazo de Tentáculos", "Dos latigazos con los tentáculos.", f, attack: 6, hits: 2);
                        default: var many = EnemyCatalog.Scale(6, f); return Make("discharge", "Descarga", "Suelta toda su corriente: Estática " + many + ". Se cubre.", f, block: 8, debuffs: St((StatusKind.Static, many)));
                    }
                case "vudu":
                    switch (step % 3)
                    {
                        case 0: return Make("pin_stab", "Alfilerazo", "Te clava un alfiler tan largo como él.", f, attack: 8);
                        case 1: return Make("restitch", "Remendarse", "Se cose las heridas y aprieta el lazo: gana 25 de Vudú.", f, block: 5, buffs: St((StatusKind.Voodoo, 25)), extras: new IntentExtras { HealSelf = EnemyCatalog.ScaleLife(6, f) });
                        default: var harm = EnemyCatalog.ScaleLife(5, f); return Make("needle_heart", "Aguja en el Corazón", "Se clava la aguja él, y te duele a ti: atraviesa tu escudo. Él pierde " + harm + " de vida.", f, attack: 7,
                            extras: new IntentExtras { Pierce = true, SelfHarm = harm });
                    }
                case "nevado":
                    return step % 2 == 0 ? Make("roll_ball", "Hacer la Bola", "Hace rodar la bola y la dobla de tamaño: gana 1 de Bola de Nieve y se cubre.", f, block: 8, buffs: St((StatusKind.Avalanche, 1))) : ThrowBall(e);
                case "grimorio":
                {
                    var veto = EnemyCatalog.Grow(2, f); const string rule = "Después prohíbe el tipo de carta que más hayas jugado este turno.";
                    switch (step % 3)
                    {
                        case 0: return Make("forbid", "Página en Blanco", "Se abre y te lee: se cubre. " + rule, f, block: 10, extras: new IntentExtras { Forbid = veto });
                        case 1: return Make("ink_bite", "Mordisco de Tinta", "Se cierra de golpe sobre ti. " + rule, f, attack: 9, extras: new IntentExtras { Forbid = veto });
                        default: return Make("razor_pages", "Hojas Cortantes", "Dos páginas afiladas como cuchillas. " + rule, f, attack: 5, hits: 2, extras: new IntentExtras { Forbid = veto });
                    }
                }
                case "vidrio":
                    switch (step % 3)
                    {
                        case 0: return Make("glass_fist", "Puño de Vidrio", "Descarga el puño contra el suelo.", f, attack: 10);
                        case 1: return Make("glass_rain", "Lluvia de Esquirlas", "Sacude el brazo y te llueven esquirlas.", f, attack: 3, hits: 3);
                        default: var heat = EnemyCatalog.Grow(2, f); return Make("stoke_core", "Avivar el Núcleo", "Aviva el horno que lleva dentro: gana " + heat + " de Fuerza y se cubre.", f, block: 9, buffs: St((StatusKind.Strength, heat)));
                    }
                case "bombarda":
                    switch (step % 3)
                    {
                        case 0: var load = Num.Max(1, e.MaxHp / 4); return Make("load", "Cargar", "Se traga una bala de hierro y se le enciende la mecha: disparará al turno siguiente. Quítale " + load + " de vida mientras tanto y se atascará.", f, block: 7,
                            extras: new IntentExtras { SetSelf = St((StatusKind.Focus, load)) });
                        case 1: return Make("cannonade", "Cañonazo", "Un cañonazo que hace tanto daño como la mitad de la vida que tengas. Tu escudo lo para.", f, attack: 9, extras: new IntentExtras { ConsumesFocus = true, LifePercent = 50 });
                        default: return Make("recoil_kick", "Coz de Retroceso", "Te arrolla con el retroceso: Frágil 1 turno.", f, attack: 8, debuffs: St((StatusKind.Frail, 1)));
                    }
            }
            throw new ArgumentException("Unknown enemy: " + e.Definition.Ai);
        }

        private static EnemyIntent Snatch(int f)
        {
            var gold = EnemyCatalog.ScaleLife(9, f);
            return Make("snatch", "Zarpazo Ladrón", "Te echa la zarpa a la bolsa: si te hace daño, te quita " + gold + " de oro.", f, attack: 9, extras: new IntentExtras { StealGold = gold });
        }

        /// <summary>Lanzar la Bola: its damage doubles once per Bola de Nieve. Recalculated before it acts (the ball may have come apart).</summary>
        private static EnemyIntent ThrowBall(EnemyState e)
        {
            var intent = Make("throw_ball", "Lanzar la Bola", "Te lanza la bola: su daño se dobla una vez por cada Bola de Nieve que tenga.", e.Floor, attack: 4, extras: new IntentExtras { Dynamic = true });
            intent.Value *= Big.PowerOfTwo(e.Statuses[StatusKind.Avalanche]);
            return intent;
        }

        /// <summary>A snowball that came apart, and the blow that follows it.</summary>
        private static void VarietyRefresh(EnemyState e)
        {
            if (VarietyRules.BallComesApart(e)) e.Statuses.Remove(StatusKind.Avalanche);
            if (e.Intent == null || !e.Intent.Extras.Dynamic || e.Intent.Id != "throw_ball") return;
            var fresh = ThrowBall(e); if (fresh.Value != e.Intent.Value) e.Intent = fresh;
        }
    }
}
