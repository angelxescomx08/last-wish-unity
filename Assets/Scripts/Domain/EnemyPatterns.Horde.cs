using System;
using System.Collections.Generic;

namespace LastWish.Domain
{
    /// <summary>
    /// Intent patterns of the horde (<see cref="EnemyCatalog.HordeDefinitions"/>). Every number and Spanish intent text of theirs lives here;
    /// attacks, block and heals are given at floor 1 and scaled by <c>Make</c>. A blow that depends on the fight (<see cref="HordeAim"/>) is
    /// planned with its least value and <c>CombatState.AimHorde</c> keeps it up to date after every card.
    /// </summary>
    public static partial class EnemyPatterns
    {
        private static EnemyIntent HordeNext(EnemyState enemy, IReadOnlyList<EnemyState> enemies)
        {
            HordeRules.SettleFaces(enemy); var profile = EnemyCatalog.Profile(enemy.Definition.Ai); EnemyIntent intent = enemy.Definition.Crowd != null ? CrowdNext(enemy) : null;
            if (intent == null && profile.HasPhase && !enemy.PhaseTwo && enemy.Hp * 2L <= enemy.MaxHp) { enemy.PhaseTwo = true; intent = FairPhase(enemy) ?? HordePhase(enemy, enemies); }
            intent ??= Cycle(enemy, enemy.Step++);
            if (!HasAlly(enemy, enemies)) { intent.AllyBuffs = NoStatuses; intent.AllyBlock = 0; }
            return intent;
        }

        private static IntentExtras Aim(HordeAim aim, Big per, IntentExtras with = null) { var x = with ?? new IntentExtras(); x.Aim = aim; x.AimPer = per; return x; }
        /// <summary>The planned value is what the aim starts from.</summary>
        private static EnemyIntent Aimed(EnemyIntent intent) { intent.Extras.AimBase = intent.Value; intent.Extras.AimHits = intent.Hits; return intent; }
        /// <summary>What a die shows: the same fight always rolls the same.</summary>
        private static int Roll(EnemyState e, int step) { uint h = 2166136261; foreach (var c in e.Id) h = (h ^ c) * 16777619; h = (h ^ (uint)(step * 7919 + e.Floor * 104729)) * 16777619; h ^= h >> 15; return (int)(h % 6) + 1; }

        private static EnemyIntent HordePhase(EnemyState e, IReadOnlyList<EnemyState> enemies)
        {
            var f = e.Floor; StatusAmount Str(int n) => new StatusAmount(StatusKind.Strength, EnemyCatalog.Grow(n, f));
            switch (e.Definition.Ai)
            {
                case "peste": return Make("epidemic", "Epidemia", "Abre todos sus frascos: dobla el Veneno que tengas y gana " + Str(2).Amount + " de Fuerza.", f, block: 10, buffs: new[] { Str(2) }, debuffs: St((StatusKind.Poison, EnemyCatalog.Scale(2, f))), extras: new IntentExtras { DoublePoison = true });
                case "roble": var sap = EnemyCatalog.ScaleLife(2, f); return Make("black_spring", "Primavera Negra", "Florece en negro: se cura, y gana " + sap + " de Savia y " + Str(2).Amount + " de Fuerza.", f, buffs: new[] { Str(2), new StatusAmount(StatusKind.Sap, sap) }, extras: new IntentExtras { HealSelf = EnemyCatalog.ScaleLife(14, f) });
                case "tortuga":
                    var n = Room(e, enemies, "esqueleto", 2);
                    return n > 0 ? Make("wake_the_dead", "Despertar a los Muertos", "Se abren las tumbas de su espalda: levanta " + (n == 1 ? "un Esqueleto" : n + " Esqueletos") + " y gana " + Str(2).Amount + " de Fuerza.", f, buffs: new[] { Str(2) }, extras: Summon("esqueleto", n, .8))
                        : Make("wake_the_dead", "Despertar a los Muertos", "Se abren las tumbas de su espalda: gana " + Str(2).Amount + " de Fuerza y se cubre.", f, block: 14, buffs: new[] { Str(2) });
                case "kraken": return Make("abyss", "Abismo", "Te arrastra al fondo: te agarra 2 cartas y gana " + Str(3).Amount + " de Fuerza.", f, block: 10, buffs: new[] { Str(3) }, extras: new IntentExtras { Swallow = 2 });
                case "mamut": return Make("thaw", "Deshielo", "Recuerda por qué corría: gana Inercia y " + Str(2).Amount + " de Fuerza.", f, block: 12, buffs: new[] { Str(2), new StatusAmount(StatusKind.Inertia, EnemyCatalog.Scale(3, f)) });
                case "invierno": e.Step = 2; return Make("solstice", "Solsticio", "La noche más larga: gana 8 de Nevada y " + Str(3).Amount + " de Fuerza.", f, block: 14, buffs: new[] { Str(3), new StatusAmount(StatusKind.Drift, 8) });
                case "locomotora": return Make("full_steam", "A Todo Vapor", "Echa toda la caldera al fuego: gana " + Str(3).Amount + " de Fuerza y su cuenta pasa a 2.", f, block: 12, buffs: new[] { Str(3) }, extras: new IntentExtras { SetSelf = St((StatusKind.Countdown, 3)) });
                case "toro": return Make("red_hot", "Bronce al Rojo", "El bronce se pone al rojo: gana " + Str(3).Amount + " de Fuerza y 1 de Piel Ardiente.", f, block: 14, buffs: new[] { Str(3), new StatusAmount(StatusKind.Molten, 1) });
                case "recaudador": var tax = EnemyCatalog.ScaleLife(2, f); return Make("foreclosure", "Embargo", "Te embarga: los Impuestos suben " + tax + " y gana " + Str(3).Amount + " de Fuerza.", f, block: 12, buffs: new[] { Str(3), new StatusAmount(StatusKind.Tax, tax) });
                case "gorgona": return Make("thousand_gazes", "Mil Miradas", "Todas sus serpientes te miran a la vez: petrifica 3 cartas y gana " + Str(3).Amount + " de Fuerza.", f, block: 10, buffs: new[] { Str(3) }, extras: new IntentExtras { Swallow = 3 });
                case "obelisco": return Make("open_up", "Abrirse", "Se abre y enseña lo que guarda: gana 2 de Desvío y " + Str(3).Amount + " de Fuerza.", f, block: 10, buffs: new[] { Str(3), new StatusAmount(StatusKind.Parry, 2) });
                case "parca": return Make("the_hour", "Ha Llegado la Hora", "Mira su reloj: ahora le basta con que te quede la mitad de la vida. Gana " + Str(3).Amount + " de Fuerza.", f, block: 14, buffs: new[] { Str(3) }, extras: new IntentExtras { SetSelf = St((StatusKind.Reaping, 50)) });
                case "luna": return Make("red_eclipse", "Eclipse Rojo", "Se tiñe de sangre: gana " + Str(3).Amount + " de Fuerza y su cuenta pasa a 3.", f, block: 14, buffs: new[] { Str(3) }, extras: new IntentExtras { SetSelf = St((StatusKind.Countdown, 4)) });
                case "dios": e.Step = 1; return Make("last_commandment", "El Último Mandamiento", "Lo prohíbe todo a la vez: Ataques, Habilidades y prisas. Gana " + Str(3).Amount + " de Fuerza.", f, block: 12, buffs: new[] { Str(3) },
                    extras: new IntentExtras { SetSelf = St((StatusKind.BanAttacks, EnemyCatalog.Grow(1, f)), (StatusKind.BanSkills, EnemyCatalog.Grow(1, f)), (StatusKind.Vigil, 4)) });
            }
            return null;
        }

        private static EnemyIntent Cycle(EnemyState e, int step) => FairCycle(e, step) ?? HordeCycle(e, step);
        private static EnemyIntent HordeCycle(EnemyState e, int step)
        {
            var f = e.Floor; var s = e.Statuses;
            switch (e.Definition.Ai)
            {
                // ---------------------------------------------------------------- floor 1
                case "espantajo":
                    switch (step % 3)
                    {
                        case 0: return Pecking(e);
                        case 1: return Make("rusty_sickle", "Hoz Oxidada", "Te siega con una hoz oxidada.", f, attack: 10);
                        default: return Make("caw", "Graznido", "Llama a los suyos: gana 2 Cuervos y se cubre.", f, block: 7, buffs: St((StatusKind.Crows, 2)));
                    }
                case "totem": return TotemMove(e, step % 2 == 0 ? "choir" : "three_stares");
                case "gato":
                    switch (step % 3)
                    {
                        case 0: return Make("scratch", "Arañazo Doble", "Dos zarpazos seguidos.", f, attack: 5, hits: 2);
                        case 1: return Make("pounce", "Salto de Gato", "Salta y te cae encima con las uñas por delante.", f, attack: 11);
                        default: return Make("hiss_back", "Erizar el Lomo", "Se eriza y bufa: gana 1 de Fuerza y se cubre.", f, block: 5, buffs: St((StatusKind.Strength, 1)));
                    }
                case "peste":
                    switch (step % 4)
                    {
                        case 0: var dose = EnemyCatalog.Scale(3, f); return Make("prescription", "Receta", "Te receta un frasco entero: Veneno " + dose + ".", f, block: 6, debuffs: St((StatusKind.Poison, dose)));
                        case 1: return Make("lancet", "Lanceta", "Te pincha con el bastón.", f, attack: 11);
                        case 2: return Aimed(Make("censer", "Incensario", "Te da con el incensario: suma el Veneno que tengas.", f, attack: 7, extras: Aim(HordeAim.HeroPoison, 1)));
                        default: return Make("bloodletting", "Sangría", "Se cura 2 de vida por cada Veneno que tengas, y te da un poco más.", f, block: 9, debuffs: St((StatusKind.Poison, EnemyCatalog.Scale(1, f))), extras: new IntentExtras { HealPerPoison = 2 });
                    }
                case "roble":
                    switch (step % 3)
                    {
                        case 0: return Make("branch_slam", "Mazazo de Rama", "Te aplasta con una rama como un tronco.", f, attack: 12);
                        case 1: return Make("roots", "Raíces", "Sus raíces salen debajo de ti: Enredado 1.", f, attack: 5, hits: 2, debuffs: St((StatusKind.Entangled, 1)));
                        default: var more = EnemyCatalog.ScaleLife(1, f); return Make("drink_deep", "Beber Hondo", "Bebe de la tierra: gana " + more + " de Savia y se cubre.", f, block: 12, buffs: St((StatusKind.Sap, more)));
                    }
                // ---------------------------------------------------------------- floor 2
                case "barquero":
                    switch (step % 3)
                    {
                        case 0: var toll = EnemyCatalog.ScaleLife(8, f); return Aimed(Make("toll_oar", "Cobrar el Peaje", "Si llevas " + toll + " de oro, se lo queda y te pega la mitad. Si no, te pega entero.", f, attack: 16, extras: Aim(HordeAim.Toll, 0, new IntentExtras { Toll = toll })));
                        case 1: return Make("oar_sweep", "Golpe de Remo", "Dos golpes con el remo.", f, attack: 4, hits: 2);
                        default: return Make("river_fog", "Niebla del Río", "Trae la niebla: Débil 1 turno. Se cubre.", f, block: 8, debuffs: St((StatusKind.Weak, 1)));
                    }
                case "rape":
                    switch (step % 3)
                    {
                        case 0: return Make("deep_bite", "Mordisco Abisal", "Abre la boca más de lo que parece posible.", f, attack: 10);
                        case 1: return Make("gnash", "Dentelladas", "Tres dentelladas rápidas.", f, attack: 3, hits: 3);
                        default: return Make("false_light", "Luz Falsa", "Su luz te ciega: Frágil 1 turno. Se cubre.", f, block: 8, debuffs: St((StatusKind.Frail, 1)));
                    }
                case "sirena":
                    switch (step % 3)
                    {
                        case 0: return Make("nails", "Uñas de Coral", "Dos arañazos con uñas de coral.", f, attack: 5, hits: 2);
                        case 1: return Make("siren_song", "Canto de Sirena", "Te canta al oído: Vulnerable 1 turno. Se cubre.", f, block: 7, debuffs: St((StatusKind.Vulnerable, 1)));
                        default: return Make("cold_kiss", "Beso Helado", "Se cura tanta vida como te quite.", f, attack: 9, lifesteal: true);
                    }
                case "tortuga":
                    switch (step % 3)
                    {
                        case 0: return Make("beak", "Pico de Hueso", "Estira el cuello y muerde.", f, attack: 14);
                        case 1: return Make("gravequake", "Temblor de Tumbas", "Se deja caer con todo el cementerio encima: Frágil 1 turno.", f, attack: 11, debuffs: St((StatusKind.Frail, 1)));
                        default: return Make("withdraw", "Esconderse", "Se mete en el caparazón: gana 3 Escamas y se cubre.", f, block: 13, buffs: St((StatusKind.Scales, 3)));
                    }
                case "kraken":
                    switch (step % 4)
                    {
                        case 0: return Make("grab", "Agarrar", "Un tentáculo te golpea y se lleva una carta tuya.", f, attack: 10, extras: new IntentExtras { Swallow = 1 });
                        case 1: return Squeeze(e);
                        case 2: return Make("ink_cloud", "Nube de Tinta", "Suelta su tinta: Débil 1 turno, y te quita otra carta en la oscuridad.", f, block: 12, debuffs: St((StatusKind.Weak, 1)), extras: new IntentExtras { Swallow = 1 });
                        default: return Make("maelstrom", "Remolino", "Todos los tentáculos a la vez.", f, attack: 4, hits: 4);
                    }
                // ---------------------------------------------------------------- floor 3
                case "morsa":
                    switch (step % 3)
                    {
                        case 0: return Aimed(Make("icebreaker", "Colmillos Rompehielos", "Embiste contra tu escudo: suma la mitad del que tengas.", f, attack: 9, extras: Aim(HordeAim.Block, 50)));
                        case 1: return Make("bellow", "Bramido", "Ruge hasta que se resquebraja el hielo: gana 2 de Fuerza y se cubre.", f, block: 8, buffs: St((StatusKind.Strength, 2)));
                        default: return Make("belly_flop", "Panzazo", "Se te tira encima: Frágil 1 turno.", f, attack: 7, debuffs: St((StatusKind.Frail, 1)));
                    }
                case "reloj_arena":
                    switch (step % 3)
                    {
                        case 0: return Make("sand_slap", "Bofetón de Arena", "Te cruza la cara con la mano llena de arena.", f, attack: 9);
                        case 1: return Make("sandstorm_hits", "Ráfaga de Arena", "Tres ráfagas que raspan.", f, attack: 3, hits: 3);
                        default: return Make("flip", "Media Vuelta", "Se gira un poco y se cubre: Débil 1 turno.", f, block: 9, debuffs: St((StatusKind.Weak, 1)));
                    }
                case "buho":
                    if (s[StatusKind.Flight] == 0) { e.Step = 0; return Make("take_off", "Alzar el Vuelo", "Bate las alas y vuelve a subir: gana 4 de Vuelo.", f, block: 5, buffs: St((StatusKind.Flight, 4))); }
                    switch (step % 3)
                    {
                        case 0: return Make("talons", "Garras", "Dos zarpazos al pasar.", f, attack: 5, hits: 2);
                        case 1: return Make("swoop", "Caída en Picado", "Se deja caer sobre ti.", f, attack: 12);
                        default: return Make("snow_feathers", "Plumas de Nieve", "Sacude las alas: Congelación 1. Gana 1 de Vuelo.", f, block: 5, buffs: St((StatusKind.Flight, 1)), debuffs: St((StatusKind.Frostbite, 1)));
                    }
                case "mamut":
                    switch (step % 3)
                    {
                        case 0: return Make("tusk_lift", "Colmillada", "Te levanta con los colmillos.", f, attack: 12);
                        case 1: return Make("stampede", "Estampida", "Baja la cabeza y carga.", f, attack: 14);
                        default: var push = EnemyCatalog.Scale(2, f); return Make("trumpet", "Trompetazo", "Levanta la trompa y se da ánimos: gana " + push + " de Inercia y se cubre.", f, block: 12, buffs: St((StatusKind.Inertia, push)));
                    }
                case "invierno":
                    switch (step % 3)
                    {
                        case 0: return Make("frozen_palm", "Palma Helada", "Te aplasta con la mano abierta. Gana 3 de Nevada.", f, attack: 13, buffs: St((StatusKind.Drift, 3)));
                        case 1: return Make("let_it_snow", "Que Nieve", "Levanta las manos y nieva: gana 6 de Nevada y se cubre.", f, block: 13, buffs: St((StatusKind.Drift, 6)));
                        default: return Aimed(Make("endless_blizzard", "Ventisca Eterna", "Sopla toda la nieve que ha juntado: suma por cada Nevada, y la gasta. Congelación 1.", f, attack: 8, debuffs: St((StatusKind.Frostbite, 1)), extras: Aim(HordeAim.Drift, EnemyCatalog.Scale(3, f), new IntentExtras { SetSelf = St((StatusKind.Drift, 0)) })));
                    }
                // ---------------------------------------------------------------- floor 4
                case "dado":
                {
                    var n = Roll(e, step);
                    switch (step % 3)
                    {
                        case 0: return Make("high_roll", "Tirada: " + n, "Ha salido un " + n + ": cuanto más alto, más duele.", f, attack: 4 + 2 * n);
                        case 1: return Make("rolling_dice", "Dados Rodantes: " + n, "Ha salido un " + n + ": golpea " + (n == 1 ? "una vez" : n + " veces") + ".", f, attack: 3, hits: n);
                        default: return n % 2 == 0 ? Make("double_or_nothing", "Doble o Nada: " + n, "Ha salido par: gana 3 de Fuerza y se cubre.", f, block: 8, buffs: St((StatusKind.Strength, EnemyCatalog.Grow(3, f))))
                            : Make("double_or_nothing", "Doble o Nada: " + n, "Ha salido impar: te deja Vulnerable 2 turnos y se cubre.", f, block: 5, debuffs: St((StatusKind.Vulnerable, 2)));
                    }
                }
                case "genio":
                    switch (step % 4)
                    {
                        case 0: var mine = EnemyCatalog.Grow(4, f); return Make("wish_power", "Deseo de Poder", "Te concede 2 de Fuerza. Él se queda " + mine + ".", f, block: 6, buffs: St((StatusKind.Strength, mine)), extras: new IntentExtras { GiveStrength = 2 });
                        case 1: return Make("the_price", "El Precio", "Dos golpes, por las molestias.", f, attack: 5, hits: 2);
                        case 2: var cure = EnemyCatalog.ScaleLife(7, f); return Make("wish_health", "Deseo de Salud", "Te cura " + cure + " de vida, y te deja Vulnerable 2 turnos.", f, block: 8, debuffs: St((StatusKind.Vulnerable, 2)), extras: new IntentExtras { HealHero = cure });
                        default: var coins = EnemyCatalog.ScaleLife(10, f); return Make("wish_wealth", "Deseo de Riqueza", "Te da " + coins + " de oro y te los tira a la cara.", f, attack: 11, extras: new IntentExtras { GiveGold = coins });
                    }
                case "ciempies":
                    switch (step % 4)
                    {
                        case 0: return Make("iron_jaws", "Mandíbulas de Hierro", "Cierra las mandíbulas al rojo.", f, attack: 11);
                        case 1: return Make("burrow", "Excavar", "Se mete bajo el suelo: hasta su próximo turno no le llega ningún golpe.", f, buffs: St((StatusKind.Buried, 1)));
                        case 2: return Make("emerge", "Emerger", "Sale justo debajo de ti.", f, attack: 14, extras: new IntentExtras { SetSelf = St((StatusKind.Buried, 0)) });
                        default: return Make("stoke_joints", "Avivar las Juntas", "Se le encienden las juntas: gana 2 de Fuerza y se cubre.", f, block: 8, buffs: St((StatusKind.Strength, EnemyCatalog.Grow(2, f))));
                    }
                case "locomotora":
                    if (s[StatusKind.Countdown] == 1) return Make("run_over", "Arrollar", "Ya no frena: te pasa por encima.", f, attack: 26, extras: new IntentExtras { SetSelf = St((StatusKind.Countdown, 4)) });
                    return step % 2 == 0 ? Make("piston", "Golpe de Pistón", "Te da con un brazo de acero.", f, attack: 10) : Make("steam_whistle", "Silbato", "Silba y lo llena todo de vapor: Débil 1 turno. Se cubre.", f, block: 13, debuffs: St((StatusKind.Weak, 1)));
                case "toro":
                    switch (step % 3)
                    {
                        case 0: return Make("gore", "Cornada", "Te embiste con los cuernos.", f, attack: 14);
                        case 1: return Make("stamp", "Piafar", "Rasca el suelo y echa vapor: gana 3 de Hervor y se cubre.", f, block: 14, buffs: St((StatusKind.Boil, 3)));
                        default: return Aimed(Make("furnace_breath", "Aliento de Horno", "Abre la boca y suelta todo el calor: suma por cada Hervor, y lo gasta. Ascuas " + EnemyCatalog.Grow(3, f) + ".", f, attack: 9, debuffs: St((StatusKind.Embers, EnemyCatalog.Grow(3, f))), extras: Aim(HordeAim.Boil, EnemyCatalog.Scale(2, f), new IntentExtras { SetSelf = St((StatusKind.Boil, 1)) })));
                    }
                // ---------------------------------------------------------------- the depths
                case "maniqui":
                    switch (step % 3)
                    {
                        case 0: return Aimed(Make("copy_step", "Copiar el Paso", "Golpea una vez por cada Ataque que hayas jugado este turno (como mucho " + HordeRules.MostHits + ").", f, attack: 7, extras: Aim(HordeAim.Attacks, 1)));
                        case 1: return Make("mirror_guard", "Reflejar", "Se pone como tú: gana tanto escudo como tengas.", f, block: 8, extras: new IntentExtras { CopyBlock = true });
                        default: return Make("borrowed_blade", "Hoja Prestada", "Saca una espada que se parece a la tuya.", f, attack: 13);
                    }
                case "enjambre":
                    switch (step % 3)
                    {
                        case 0: return Aimed(Make("thousand_bites", "Mil Mordiscos", "Un mordisco por cada parte del enjambre que quede.", f, attack: 2, hits: 6, extras: Aim(HordeAim.Parts, 1)));
                        case 1: return Make("scatter", "Dispersarse", "Se separa y se vuelve a juntar: gana 1 de Desvío y se cubre.", f, block: 7, buffs: St((StatusKind.Parry, 1)));
                        default: return Aimed(Make("drain_swarm", "Chupar Sangre", "Un picotazo por cada parte que quede. Se cura lo que te quite.", f, attack: 1, hits: 6, extras: Aim(HordeAim.Parts, 1), lifesteal: true));
                    }
                case "cubo":
                    switch (step % 3)
                    {
                        case 0: return Make("engulf_slam", "Engullir", "Se te echa encima entero.", f, attack: 11);
                        case 1: return Aimed(Make("digest", "Digerir", "Hace la digestión contigo: suma por cada carta que tenga dentro, y después las escupe.", f, attack: 7, extras: Aim(HordeAim.Held, EnemyCatalog.Scale(3, f), new IntentExtras { Spit = true })));
                        default: return Make("wobble", "Temblequeo", "Se menea y se cubre. Débil 1 turno.", f, block: 11, debuffs: St((StatusKind.Weak, 1)));
                    }
                case "estrella":
                {
                    var glow = EnemyCatalog.Scale(4, f);
                    if (step >= 4) return Make("supernova", "Estallido Estelar", "Ya no aguanta más: estalla, y encima suelta todo su Rencor.", f, attack: 16, selfDestruct: true);
                    switch (step % 3)
                    {
                        case 0: return Make("meteor_dive", "Caída de Meteoro", "Se lanza contra ti. Gana " + glow + " de Rencor.", f, attack: 9, buffs: St((StatusKind.Grudge, glow)));
                        case 1: return Make("swell", "Hincharse", "Brilla más: gana " + glow * 2 + " de Rencor y se cubre.", f, block: 8, buffs: St((StatusKind.Grudge, glow * 2)));
                        default: return Make("solar_flare", "Llamarada Solar", "Tres lenguas de fuego. Gana " + glow + " de Rencor.", f, attack: 3, hits: 3, buffs: St((StatusKind.Grudge, glow)));
                    }
                }
                case "recaudador":
                    switch (step % 3)
                    {
                        case 0: var due = EnemyCatalog.ScaleLife(6, f); return Make("money_bag", "Saco de Monedas", "Te da con el saco: si te hace daño, se queda " + due + " de oro.", f, attack: 13, extras: new IntentExtras { StealGold = due });
                        case 1: var up = EnemyCatalog.ScaleLife(1, f); return Make("invoice", "Factura", "Te enseña la cuenta: los Impuestos suben " + up + ". Se cubre.", f, block: 14, buffs: St((StatusKind.Tax, up)));
                        default: return Make("sit_down", "Sentarse Encima", "Salta y se te sienta encima.", f, attack: 18);
                    }
                case "gorgona":
                    switch (step % 4)
                    {
                        case 0: return Make("stone_gaze", "Mirada de Piedra", "Petrifica 2 cartas tuyas y deja 2 Heridas en tu pila de robo.", f, block: 8, cards: Wounds(2, "draw"), extras: new IntentExtras { Swallow = 2 });
                        case 1: return Make("claw_rake", "Zarpas de Bronce", "Dos zarpazos.", f, attack: 7, hits: 2);
                        case 2: var bite = EnemyCatalog.Scale(4, f); return Make("viper_hair", "Cabellera de Víboras", "Las serpientes muerden: Veneno " + bite + ". Se cubre.", f, block: 10, debuffs: St((StatusKind.Poison, bite)));
                        default: return Make("tail_sweep", "Coletazo", "Te barre con la cola: Frágil 1 turno.", f, attack: 15, debuffs: St((StatusKind.Frail, 1)));
                    }
                case "obelisco":
                    switch (step % 3)
                    {
                        case 0: return Make("void_beam", "Rayo del Vacío", "Abre el ojo y te mira.", f, attack: 14);
                        case 1: return Make("gravity", "Gravedad", "Todo pesa más: Enredado 1. Se cubre.", f, block: 13, debuffs: St((StatusKind.Entangled, 1)));
                        default: return Make("monolith_fall", "Caída del Monolito", "Sube, se queda quieto y cae: Vulnerable 1 turno.", f, attack: 12, debuffs: St((StatusKind.Vulnerable, 1)));
                    }
                case "parca":
                    switch (step % 3)
                    {
                        case 0: return Aimed(Make("scythe", "Guadaña", "Una siega limpia.", f, attack: 14, extras: Aim(HordeAim.Reap, 3)));
                        case 1: return Make("death_knell", "Toque de Difuntos", "Llama a los suyos: su Siega sube 5, se cura y se cubre.", f, block: 13, buffs: St((StatusKind.Reaping, 5)), extras: new IntentExtras { HealSelf = EnemyCatalog.ScaleLife(8, f) });
                        default: return Aimed(Make("harvest", "Cosecha", "Una vuelta entera de guadaña: dos tajos.", f, attack: 8, hits: 2, extras: Aim(HordeAim.Reap, 3)));
                    }
                case "luna":
                    if (s[StatusKind.Countdown] == 1) return Make("moonfall", "Caída de la Luna", "Se te cae el cielo encima.", f, attack: 40, extras: new IntentExtras { SetSelf = St((StatusKind.Countdown, 6)) });
                    switch (step % 3)
                    {
                        case 0: return Make("lunar_bite", "Mordisco Lunar", "Baja y muerde.", f, attack: 13);
                        case 1: return Make("low_tide", "Marea Baja", "Se lleva la marea y tus fuerzas: Débil 1 turno. Se cubre.", f, block: 13, debuffs: St((StatusKind.Weak, 1)));
                        default: return Make("meteor_rain", "Lluvia de Meteoros", "Se le caen cuatro pedazos.", f, attack: 4, hits: 4);
                    }
                case "dios":
                {
                    // a commandment, and a turn to pay for it: what it forbids holds until the next one
                    var ban = EnemyCatalog.Grow(2, f);
                    switch (step % 6)
                    {
                        case 0: return Make("no_killing", "«No Golpearás»", "Su mandamiento te quema. Hasta el próximo, cada Ataque que juegues le da " + ban + " de Fuerza.", f, attack: 9, block: 8, extras: new IntentExtras { SetSelf = St((StatusKind.BanAttacks, ban), (StatusKind.BanSkills, 0), (StatusKind.Vigil, 0)) });
                        case 2: return Make("no_hiding", "«No Te Cubrirás»", "Su mandamiento te quema. Hasta el próximo, cada Habilidad que juegues le da " + ban + " de Fuerza.", f, attack: 9, block: 8, extras: new IntentExtras { SetSelf = St((StatusKind.BanAttacks, 0), (StatusKind.BanSkills, ban), (StatusKind.Vigil, 0)) });
                        case 4: return Make("no_running", "«No Correrás»", "Su mandamiento te quema. Hasta el próximo, desde tu 5.ª carta de cada turno cada una le da 1 de Fuerza.", f, attack: 9, block: 8, extras: new IntentExtras { SetSelf = St((StatusKind.BanAttacks, 0), (StatusKind.BanSkills, 0), (StatusKind.Vigil, 4)) });
                        case 3: return Make("divine_clap", "Palmada Divina", "Junta las manos contigo en medio.", f, attack: 8, hits: 2);
                        default: return Make("heavy_hand", "Mano Pesada", "Deja caer la mano sobre ti.", f, attack: 16);
                    }
                }
            }
            throw new ArgumentException("Unknown enemy: " + e.Definition.Ai);
        }

        /// <summary>Picotazos: a peck for each crow. With none left it is only him.</summary>
        private static EnemyIntent Pecking(EnemyState e)
        {
            var n = e.Statuses[StatusKind.Crows].Count(100);
            return n > 0 ? Make("pecking", "Picotazos", "Le manda los Cuervos: un picotazo por cada uno.", e.Floor, attack: 3, hits: n) : Make("straw_slap", "Manotazo de Paja", "Sin Cuervos solo le queda la paja.", e.Floor, attack: 4);
        }
        /// <summary>What each face of the totem does: the first strikes, the second covers, the third curses.</summary>
        private static EnemyIntent TotemMove(EnemyState e, string id)
        {
            var n = Math.Max(1, e.Statuses[StatusKind.Faces].Count(3)); var f = e.Floor;
            if (id == "choir") return Make("choir", "Coro de Caras", "Un cabezazo por cada cara que le quede.", f, attack: 4, hits: n);
            return Make("three_stares", "Tres Miradas", "Te mira con todas las caras que le quedan: se cubre" + (n > 1 ? ", Débil 1 turno" : "") + (n > 2 ? " y Frágil 1 turno" : "") + ".", f, block: 4 * n,
                debuffs: n > 2 ? St((StatusKind.Weak, 1), (StatusKind.Frail, 1)) : n > 1 ? St((StatusKind.Weak, 1)) : null, buffs: St((StatusKind.Strength, 1)));
        }
        /// <summary>Estrujar: once, and once more for each card it holds.</summary>
        private static EnemyIntent Squeeze(EnemyState e) => Aimed(Make("squeeze", "Estrujar", "Aprieta: un golpe, y otro más por cada carta tuya que tenga agarrada.", e.Floor, attack: 6, extras: Aim(HordeAim.HeldHits, 1)));

        /// <summary>What changes an intent already planned: crows scared away, a face knocked off, an owl on the ground, a count pushed back.</summary>
        private static void HordeRefresh(EnemyState e)
        {
            if (!EnemyCatalog.IsHorde(e.Definition.Ai) || e.Intent == null) return;
            HordeRules.SettleFaces(e); CrowdRefresh(e);
            if (e.Grounded) { e.Grounded = false; if (e.Definition.Ai != "buho" || e.Statuses[StatusKind.Flight] == 0 && e.Intent.Id != "take_off") e.Intent = Stunned(e.Floor); }
            switch (e.Intent.Id)
            {
                case "pecking": var pecks = Pecking(e); if (pecks.Id != e.Intent.Id || pecks.Hits != e.Intent.Hits) e.Intent = pecks; break;
                case "choir": case "three_stares": var move = TotemMove(e, e.Intent.Id); if (move.Hits != e.Intent.Hits || move.Block != e.Intent.Block) e.Intent = move; break;
                case "run_over": case "moonfall": if (e.Statuses[StatusKind.Countdown] > 1) e.Intent = HordeCycle(e, e.Step++); break;   // pushed back: it has to do something else meanwhile
            }
        }
    }
}
