using System;

namespace LastWish.Domain
{
    /// <summary>Intent patterns of the travelling fair (<c>EnemyCatalog.Fair</c>); same rules as the horde's.</summary>
    public static partial class EnemyPatterns
    {
        /// <summary>What is seen of a closed box.</summary>
        public static readonly EnemyIntent Hidden = new EnemyIntent(IntentKind.Unknown, 0, 1, "¿Qué será?", "hidden", "No sabes qué va a hacer. Aciértale un golpe y lo verás.");

        private static EnemyIntent FairPhase(EnemyState e)
        {
            var f = e.Floor; var three = new StatusAmount(StatusKind.Strength, EnemyCatalog.Grow(3, f));
            switch (e.Definition.Ai)
            {
                case "ettin": return Make("one_less", "Una Menos", "Una de las dos cabezas se calla para siempre. La otra gana " + three.Amount + " de Fuerza.", f, block: 12, buffs: new[] { three });
                case "esfinge": return Make("last_enigma", "El Último Enigma", "Deja de jugar: gana " + three.Amount + " de Fuerza y se cubre.", f, block: 13, buffs: new[] { three });
                default: return null;
            }
        }

        /// <summary>The move of an enemy of the fair (null: it is not one).</summary>
        private static EnemyIntent FairCycle(EnemyState e, int step)
        {
            var f = e.Floor; StatusAmount Str(int n) => new StatusAmount(StatusKind.Strength, EnemyCatalog.Grow(n, f));
            switch (e.Definition.Ai)
            {
                case "planta":
                    return e.Statuses[StatusKind.Gaping] <= 0
                        ? Make("unfurl", "Abrirse", "Abre las fauces y te salpica: hasta que muerda, tus golpes le hacen el doble.", f, attack: 6, extras: new IntentExtras { SetSelf = St((StatusKind.Shut, 0), (StatusKind.Gaping, 1)) })
                        : Make("chomp", "Dentellada", "Te muerde con todo, se cura lo que te quite y vuelve a cerrarse.", f, attack: 15, extras: new IntentExtras { SetSelf = St((StatusKind.Gaping, 0), (StatusKind.Shut, 1)) }, lifesteal: true);
                case "tragaperras":
                    switch (step % 3)
                    {
                        case 0: return Make("cherries", "Tres Cerezas", "Escupe tres fichas seguidas.", f, attack: 4, hits: 3);
                        case 1: return Make("one_arm", "El Brazo", "Te da con la palanca, que es lo único que le queda.", f, attack: 12);
                        default: return Make("neon", "Luces de Neón", "Te deslumbra: Vulnerable 1 turno. Se cubre.", f, block: 8, debuffs: St((StatusKind.Vulnerable, 1)));
                    }
                case "cangrejo":
                    switch (step % 3)
                    {
                        case 0: return Make("dig_in", "Meterse en el Cofre", "Se esconde y echa el cerrojo.", f, guard: 16);
                        case 1: return Make("pincer", "Pinza", "Te agarra con la pinza grande.", f, attack: 11);
                        default: return Make("snip_snap", "Tijeretazo", "Dos pinzadas, y se cubre.", f, attack: 5, hits: 2, block: 7);
                    }
                case "sota":
                    switch (step % 3)
                    {
                        case 0: return Make("pike_thrust", "Estocada de Picas", "Una estocada limpia, de escuela.", f, attack: 11);
                        case 1: return Make("card_fan", "Abanico Cortante", "Te lanza tres cartas de canto.", f, attack: 4, hits: 3);
                        default: return Make("shuffle_up", "Barajarse", "Se baraja y vuelve a salir: gana " + Str(1).Amount + " de Fuerza y se cubre.", f, block: 9, buffs: new[] { Str(1) });
                    }
                case "ettin":
                    if (e.PhaseTwo) return step % 2 == 0 ? Make("grief_club", "Mazazo de Duelo", "Te golpea llorando.", f, attack: 15) : Make("grief_flail", "Pataleta", "Da golpes sin mirar.", f, attack: 8, hits: 2);
                    switch (step % 3)
                    {
                        case 0: return Make("both_heads", "Dos Opiniones", "Una cabeza te golpea y la otra se cubre.", f, attack: 12, block: 8);
                        case 1: return Make("argue", "Discusión", "Discuten a golpes y tú estás en medio: Frágil 1 turno.", f, attack: 7, hits: 2, debuffs: St((StatusKind.Frail, 1)));
                        default: return Make("agree", "Por Fin de Acuerdo", "Los dos quieren lo mismo: golpea y gana " + Str(2).Amount + " de Fuerza.", f, attack: 9, buffs: new[] { Str(2) });
                    }
                case "caja":
                    switch (Roll(e, step))
                    {
                        case 1: case 2: return Make("boo", "¡Bu!", "Salta del todo y te da con la cabeza.", f, attack: 15);
                        case 3: case 4: return Make("sharp_confetti", "Confeti Afilado", "Suelta el confeti, que corta.", f, attack: 5, hits: 3);
                        case 5: return Make("canned_laughter", "Risa Enlatada", "Se ríe hasta que se la cree: gana " + Str(2).Amount + " de Fuerza y se cubre.", f, block: 10, buffs: new[] { Str(2) });
                        default: return Make("squirting_flower", "Flor de Agua", "Te invita a oler la flor: Débil 1 y Frágil 1 turno.", f, attack: 7, debuffs: St((StatusKind.Weak, 1), (StatusKind.Frail, 1)));
                    }
                case "guillotina":
                    switch (step % 3)
                    {
                        case 0: return Aimed(Make("drop_blade", "Caída Libre", "Suelta la cuchilla. Si no tienes escudo cuando cae, pega el doble.", f, attack: 11, extras: Aim(HordeAim.Bare, 2)));
                        case 1: return Make("hoist", "Izar la Cuchilla", "Vuelve a subirla: gana " + Str(1).Amount + " de Fuerza y se cubre.", f, block: 10, buffs: new[] { Str(1) });
                        default: return Make("basket", "La Cesta", "Te enseña dónde caerás: Frágil 1 turno.", f, attack: 9, debuffs: St((StatusKind.Frail, 1)));
                    }
                case "esfinge":
                    switch (step % 3)
                    {
                        case 0: return Make("lion_paw", "Zarpa de León", "Se aburre de esperar y te da un zarpazo.", f, attack: 15);
                        case 1: return Make("wing_beat", "Batir de Alas", "Dos golpes de ala.", f, attack: 8, hits: 2);
                        default: return Make("age_old_stare", "Mirada de Siglos", "Te mira como si ya supiera la respuesta: Débil 1 turno. Se cubre.", f, block: 13, debuffs: St((StatusKind.Weak, 1)));
                    }
                case "corazon":
                    switch (step % 3)
                    {
                        case 0: return Make("thump", "Palpitación", "Un solo latido, enorme.", f, attack: 13);
                        case 1: return Make("quicken", "Acelerarse", "Se pone nervioso: gana " + Str(2).Amount + " de Fuerza y se cubre.", f, block: 9, buffs: new[] { Str(2) });
                        default: return Make("tachycardia", "Taquicardia", "Cuatro latidos seguidos.", f, attack: 3, hits: 4);
                    }
                case "eco":
                    switch (step % 3)
                    {
                        case 0: return Aimed(Make("give_back", "Devolver el Golpe", "Te devuelve la mitad del golpe más fuerte que le hayas dado, hasta " + EnemyCatalog.Scale(FairRules.EchoMost, f) + ".", f, attack: 8, extras: Aim(HordeAim.Echo, 1)));
                        case 1: return Make("blot", "Borrón", "Se deshace en una mancha: Débil 1 turno. Se cubre.", f, block: 11, debuffs: St((StatusKind.Weak, 1)));
                        default: return Make("ink_arms", "Brazos de Tinta", "Le salen dos brazos más, y los usa.", f, attack: 6, hits: 2);
                    }
                default: return null;
            }
        }
    }
}
