using System;
using System.Collections.Generic;

namespace LastWish.Domain
{
    /// <summary>
    /// Intent patterns of the floor-4 expansion (hand-written). Every number and Spanish intent text of the floor-4 enemies
    /// lives here; values are given at floor 1 and scaled by <c>Make</c> (×1,45 on floor 4). Same kind rule as floor 1.
    /// </summary>
    public static partial class EnemyPatterns
    {
        private static EnemyIntent Floor4Next(EnemyState enemy, StatusSet hero, IReadOnlyList<EnemyState> enemies)
        {
            var profile = EnemyCatalog.Profile(enemy.Definition.Ai);
            EnemyIntent intent = null;
            if (enemy.RebirthPending) { enemy.RebirthPending = false; intent = Rebirth(enemy.Floor); }
            else if (profile.HasPhase && !enemy.PhaseTwo && enemy.Hp * 2L <= enemy.MaxHp)
            { enemy.PhaseTwo = true; intent = Floor4Phase(enemy, enemies); }
            if (intent == null) intent = Floor4Cycle(enemy, enemy.Step++, enemies);
            if (!HasAlly(enemy, enemies)) { intent.AllyBuffs = NoStatuses; intent.AllyBlock = 0; }
            return intent;
        }

        /// <summary>The one-time 50 % transition of the floor-4 elites and bosses (every one restarts its cycle).</summary>
        private static EnemyIntent Floor4Phase(EnemyState e, IReadOnlyList<EnemyState> enemies)
        {
            var f = e.Floor;
            e.Step = 0;
            switch (e.Definition.Ai)
            {
                case "capataz":
                {
                    var mail = Room(e, enemies, "coraza", 1) >= 1;
                    return Make("overtime", "Horas Extra", mail ? "Nadie descansa: gana 2 de Fuerza y levanta otra Coraza." : "Nadie descansa: gana 2 de Fuerza y se cubre.", f,
                        block: mail ? 0 : 10, buffs: St((StatusKind.Strength, 2)), extras: mail ? Summon("coraza", 1, 1.0) : null);
                }
                case "piromante":
                    return Make("inferno", "Infierno", "Aviva todo lo que sembró: dobla tus Ascuas, gana 2 de Fuerza y se cubre.", f, block: 8,
                        buffs: St((StatusKind.Strength, 2)), extras: new IntentExtras { DoubleEmbers = true });
                case "horno":
                    return Make("core_melt", "Fundir el Núcleo", "Se traga 2 cartas al azar de tu descarte (vuelven cuando muera) y gana 2 de Fuerza.", f,
                        buffs: St((StatusKind.Strength, 2)), extras: new IntentExtras { Swallow = 2 });
                case "herrero":
                    return Make("melt_souls", "Fundir las Almas", "Abre sus faroles y funde las almas en el martillo: gana 3 de Fuerza y se cubre.", f, block: 12,
                        buffs: St((StatusKind.Strength, 3)));
                case "coloso_escoria":
                    return Make("molten_heart", "Corazón Fundido", "Se le cae la costra: pierde Costra y Blindaje, y gana 2 de Piel Ardiente y 3 de Fuerza.", f,
                        buffs: St((StatusKind.Molten, 2), (StatusKind.Strength, 3)), extras: new IntentExtras { SetSelf = St((StatusKind.Crust, 0), (StatusKind.Shell, 0)) });
            }
            return null;
        }

        private static EnemyIntent Floor4Cycle(EnemyState e, int step, IReadOnlyList<EnemyState> enemies)
        {
            var f = e.Floor;
            switch (e.Definition.Ai)
            {
                case "fundidor":
                    switch (step % 3)
                    {
                        case 0: return Make("ladle", "Cazo de Metal", "Te vuelca encima un cazo de metal fundido: Ascuas 4.", f, attack: 7, debuffs: St((StatusKind.Embers, 4)));
                        case 1: return Make("stoke", "Avivar el Horno", "Aviva el horno: gana 1 de Fuerza y se cubre.", f, block: 8, buffs: St((StatusKind.Strength, 1)));
                        default: return Make("splash", "Salpicadura", "Tres salpicaduras de metal al rojo.", f, attack: 3, hits: 3);
                    }
                case "sabueso":
                    switch (step % 3)
                    {
                        case 0: return Make("ember_bite", "Mordisco Ardiente", "Salta y muerde.", f, attack: 9);
                        case 1: return Make("ember_leap", "Salto de Brasas", "Salta sobre ti y te golpea dos veces.", f, attack: 5, hits: 2);
                        default: return Make("ember_howl", "Aullido de Fuego", "Aúlla y su lomo arde más: gana 1 de Piel Ardiente y se cubre.", f, block: 7, buffs: St((StatusKind.Molten, 1)));
                    }
                case "yunque":
                    switch (step % 3)
                    {
                        case 0: return Make("dead_weight", "Caída a Plomo", "Salta y cae con todo su peso.", f, attack: 12);
                        case 1: return Make("temper", "Templarse", "Se encoge y se vuelve un bloque de hierro.", f, guard: 13);
                        default: return Make("toll", "Tañido", "Repica con el cuerno: Débil 1 turno.", f, attack: 6, debuffs: St((StatusKind.Weak, 1)));
                    }
                case "fuelle":
                    switch (step % 3)
                    {
                        case 0: return Make("deep_breath", "Tomar Aire", "Se llena de aire: gana 4 de Presión, da 1 de Fuerza a sus aliados y se cubre.", f, block: 6,
                            buffs: St((StatusKind.Pressure, 4)), allyBuffs: St((StatusKind.Strength, 1)));
                        case 1: return Make("nozzle_ram", "Embestida", "Te embiste con la boquilla por delante.", f, attack: 8);
                        default: return Flare(e);
                    }
                case "carcelero":
                    switch (step % 3)
                    {
                        case 0: return Make("red_chain", "Cadena al Rojo", "Un latigazo con la cadena al rojo: Ascuas 2.", f, attack: 8, debuffs: St((StatusKind.Embers, 2)));
                        case 1: return Make("shackles", "Grilletes", "Te pone los grilletes: Enredado 1 (robas 1 carta menos). Se cubre.", f, block: 8, debuffs: St((StatusKind.Entangled, 1)));
                        default: return Make("drag", "Arrastrar", "Te arranca la mitad de tu escudo, se lo queda y golpea.", f, attack: 8, extras: new IntentExtras { SiphonBlockPercent = 50 });
                    }
                case "salamandra":
                    switch (step % 3)
                    {
                        case 0: return Make("lava_spit", "Escupitajo de Lava", "Te escupe lava: Ascuas 5.", f, attack: 5, debuffs: St((StatusKind.Embers, 5)));
                        case 1: return Make("tail_lash", "Coletazo Ardiente", "Descarga la cola por encima del lomo.", f, attack: 10);
                        default: return Make("fire_feast", "Festín de Fuego", "Se come el fuego que te quema: se cura 5, y 2 más por cada Ascua que tengas. Se cubre.", f, block: 6,
                            extras: new IntentExtras { HealSelf = EnemyCatalog.ScaleLife(5, f), HealPerEmber = 2 });
                    }
                case "ascuilla":
                    return step % 2 == 0 ? Make("crackle", "Chisporroteo", "Se lanza de cabeza contra ti.", f, attack: 4)
                        : Make("kindle", "Avivarse", "Arde con más ganas: gana 1 de Fuerza y se cubre.", f, block: 3, buffs: St((StatusKind.Strength, 1)));
                case "coraza":
                    return step % 2 == 0 ? Make("raise_shield", "Alzar el Escudo", "Alza el escudo: se cubre y da 5 de escudo a sus aliados.", f, guard: 5, allyBlock: 5)
                        : Make("empty_slash", "Tajo Hueco", "Un tajo de una armadura vacía.", f, attack: 6);
                case "aprendiz":
                    return step % 2 == 0 ? Make("bring_iron", "Pasar el Hierro", "Le alcanza hierro a su maestro y se cubre.", f, block: 5)
                        : Make("hot_tongs", "Tenazas Calientes", "Te pincha con un carbón al rojo: Ascuas 1.", f, attack: 4, debuffs: St((StatusKind.Embers, 1)));
                case "capataz":
                {
                    var two = e.PhaseTwo;
                    switch (step % 4)
                    {
                        case 0:
                            if (Room(e, enemies, "coraza", 1) >= 1)
                                return Make("raise_mail", "Levantar Coraza", "Levanta una Coraza Animada (máximo 3 enemigos en pantalla) y se cubre.", f, block: 8, extras: Summon("coraza", 1, 1.0));
                            return Make("double_shift", "Turno Doble", (BudgetLeft(e) ? "No caben más Corazas" : "Ya no le quedan Corazas") + ": se cubre y da 8 de escudo a sus aliados.", f,
                                guard: 11, allyBlock: 8);
                        case 1: return Make("whip_lash", "Latigazos", "Dos latigazos al rojo.", f, attack: two ? 8 : 7, hits: 2);
                        case 2: return Make("crack_whip", "Restallar el Látigo", "Restalla el látigo: gana 1 de Fuerza, da 2 a sus aliados y se cubre.", f, block: 8,
                            buffs: St((StatusKind.Strength, 1)), allyBuffs: St((StatusKind.Strength, 2)));
                        default: return Make("hot_brand", "Marcar a Fuego", "Te marca con el hierro: Ascuas " + (two ? 6 : 5) + ".", f, attack: two ? 12 : 10, debuffs: St((StatusKind.Embers, two ? 6 : 5)));
                    }
                }
                case "piromante":
                {
                    var two = e.PhaseTwo;
                    switch (step % 4)
                    {
                        case 0: return Make("fire_seeds", "Semillas de Fuego", "Sopla brasas sobre ti: Ascuas " + (two ? 9 : 7) + ". Se cubre.", f, block: 8, debuffs: St((StatusKind.Embers, two ? 9 : 7)));
                        case 1: return Make("detonate", "Detonar", "Hace estallar tus Ascuas: golpea con las que te queden de más.", f, attack: two ? 11 : 9, extras: new IntentExtras { EmberBonus = true });
                        case 2: return Make("flame_wall", "Muro de Llamas", "Levanta un muro de llamas: gana 1 de Piel Ardiente y se cubre.", f, block: 13, buffs: St((StatusKind.Molten, 1)));
                        default: return Make("meteor", "Meteoro", "Te deja caer un meteoro: Ascuas 3.", f, attack: two ? 19 : 17, debuffs: St((StatusKind.Embers, 3)));
                    }
                }
                case "horno":
                {
                    var two = e.PhaseTwo;
                    switch (step % 3)
                    {
                        case 0: return Make("feed_fire", "Alimentar el Fuego", "Se traga una carta al azar de tu descarte (vuelve cuando muera) y se cubre.", f, block: 10, extras: new IntentExtras { Swallow = 1 });
                        case 1: return Belch(e);
                        default: return Make("iron_press", "Prensa de Hierro", "Descarga los dos puños a la vez.", f, attack: two ? 17 : 15);
                    }
                }
                case "herrero":
                    if (!e.PhaseTwo)
                        switch (step % 5)
                        {
                            case 0: return Forge("forge_sword", "Forjar la Espada", "Forja una espada de almas y te da un martillazo: gana 5 de Arma. La usará en su próximo turno.", f, 8, 5);
                            case 1: return SoulSword(e);
                            case 2: return CallApprentice(e, enemies);
                            case 3: return Forge("forge_maul", "Forjar la Maza", "Forja una maza de almas y te da un martillazo: gana 5 de Arma. La usará en su próximo turno.", f, 8, 5);
                            default: return SoulMaul(e);
                        }
                    switch (step % 5)
                    {
                        case 0: return Forge("forge_lance", "Forjar la Lanza", "Forja una lanza de almas y te da un martillazo: gana 5 de Arma. La usará en su próximo turno.", f, 10, 5);
                        case 1: return SoulLance(e);
                        case 2: return CallApprentice(e, enemies);
                        case 3: return Forge("forge_sword", "Forjar la Espada", "Forja una espada de almas y te da un martillazo: gana 5 de Arma. La usará en su próximo turno.", f, 10, 5);
                        default: return SoulSword(e);
                    }
                case "reina_ceniza":
                    switch (step % 4)
                    {
                        case 0: return Make("ash_rain", "Lluvia de Ceniza", "Hace llover ceniza ardiente: Ascuas 7 y Débil 1 turno. Se cubre.", f, block: 10, debuffs: St((StatusKind.Embers, 7), (StatusKind.Weak, 1)));
                        case 1: return Make("burning_feathers", "Plumas Ardientes", "Te lanza cuatro plumas en llamas.", f, attack: 5, hits: 4);
                        case 2:
                            if (Room(e, enemies, "ascuilla", 1) >= 1)
                                return Make("ember_brood", "Nidada de Brasas", "Una Ascuilla nace de su vestido (máximo 3 enemigos en pantalla) y ella se cubre.", f, block: 8, extras: Summon("ascuilla", 1, 1.0));
                            return Make("fan_embers", "Abanicar las Brasas", (BudgetLeft(e) ? "No caben más Ascuillas" : "Ya no le quedan Ascuillas") + ": gana 1 de Fuerza, da 1 a sus aliados y se cubre.", f,
                                block: 10, buffs: St((StatusKind.Strength, 1)), allyBuffs: St((StatusKind.Strength, 1)));
                        default: return Make("phoenix_flight", "Vuelo del Fénix", "Abre las alas y se lanza sobre ti: Ascuas 3.", f, attack: 20, debuffs: St((StatusKind.Embers, 3)));
                    }
                case "coloso_escoria":
                    if (!e.PhaseTwo)
                        switch (step % 4)
                        {
                            case 0: return Make("slag_fists", "Puños de Escoria", "Dos puñetazos de roca fundida.", f, attack: 10, hits: 2);
                            case 1: return Make("cool_crust", "Enfriar la Costra", "Se encoge y se enfría: su costra lo cubre.", f, guard: 16);
                            case 2: return Make("lava_stomp", "Pisotón de Lava", "Un pisotón que levanta lava: Ascuas 6.", f, attack: 12, debuffs: St((StatusKind.Embers, 6)));
                            default: return Make("crush", "Aplastar", "Junta los puños y te aplasta.", f, attack: 24);
                        }
                    switch (step % 3)
                    {
                        case 0: return Make("lava_stomp", "Pisotón de Lava", "Un pisotón que levanta lava: Ascuas 7.", f, attack: 13, debuffs: St((StatusKind.Embers, 7)));
                        case 1: return Make("slag_fists", "Puños de Escoria", "Dos puñetazos de roca fundida.", f, attack: 11, hits: 2);
                        default: return Make("crush", "Aplastar", "Junta los puños y te aplasta.", f, attack: 25);
                    }
            }
            throw new ArgumentException("Unknown enemy: " + e.Definition.Ai);
        }

        // ------------------------------------------------------------------ intents that follow a status
        /// <summary>Llamarada: one hit per Presión (at least 1); afterwards Presión goes back to 1. Recalculated before it acts.</summary>
        private static EnemyIntent Flare(EnemyState e) =>
            Make("flare", "Llamarada", "Lo suelta todo en llamas: un golpe por cada Presión que tenga. Después le queda 1.", e.Floor, attack: 4,
                hits: Math.Max(1, e.Statuses[StatusKind.Pressure].Count(100)), extras: new IntentExtras { Dynamic = true, SetSelf = St((StatusKind.Pressure, 1)) });

        /// <summary>Bocanada: one hit, and one more per swallowed card.</summary>
        private static EnemyIntent Belch(EnemyState e) =>
            Make("fire_belch", "Bocanada", "Escupe fuego: un golpe, y uno más por cada carta que tenga dentro (máximo " + Floor4Rules.MaxBelches + ").", e.Floor, attack: e.PhaseTwo ? 6 : 5,
                hits: Math.Min(Floor4Rules.MaxBelches, 1 + e.Statuses[StatusKind.Swallowed].Count(100)), extras: new IntentExtras { Dynamic = true });

        private static EnemyIntent Forge(string id, string name, string description, int f, int attack, int weapon) =>
            Make(id, name, description, f, attack: attack, block: 8, buffs: St((StatusKind.Weapon, weapon)));
        private static IntentExtras Armed(bool pierce = false) =>
            new IntentExtras { Dynamic = true, NeedsWeapon = true, Pierce = pierce, SetSelf = St((StatusKind.Weapon, 0)) };
        private static EnemyIntent SoulSword(EnemyState e) =>
            Make("soul_sword", "Espada de Almas", "Cuatro tajos con la espada que ha forjado. Si le rompes el Arma antes, atacará con los puños.", e.Floor, attack: 6, hits: 4, extras: Armed());
        private static EnemyIntent SoulMaul(EnemyState e) =>
            Make("soul_maul", "Maza de Almas", "Un mazazo con la maza que ha forjado: Frágil 2 turnos. Si le rompes el Arma antes, atacará con los puños.", e.Floor, attack: 25,
                debuffs: St((StatusKind.Frail, 2)), extras: Armed());
        private static EnemyIntent SoulLance(EnemyState e) =>
            Make("soul_lance", "Lanza de Almas", "Una lanzada que atraviesa tu escudo. Si le rompes el Arma antes, atacará con los puños.", e.Floor, attack: 18, extras: Armed(true));
        private static EnemyIntent BareFists(EnemyState e) =>
            Make("bare_fists", "Puños Desnudos", "Le has roto el arma: solo le quedan los puños.", e.Floor, attack: 6);

        private static EnemyIntent CallApprentice(EnemyState e, IReadOnlyList<EnemyState> enemies) =>
            Room(e, enemies, "aprendiz", 1) >= 1
                ? Make("call_apprentice", "Llamar al Aprendiz", "Llama a un Aprendiz de la Forja (máximo 3 enemigos en pantalla) y se cubre.", e.Floor, block: 12, extras: Summon("aprendiz", 1, 1.0))
                : Make("work_bellows", "Darle al Fuelle", (BudgetLeft(e) ? "No caben más Aprendices" : "Ya no le quedan Aprendices") + ": gana 1 de Fuerza y se cubre.", e.Floor, block: 14,
                    buffs: St((StatusKind.Strength, 1)));

        private static EnemyIntent Rebirth(int f) =>
            Make("rebirth", "Renacer", "Renace de sus cenizas: gana 2 de Fuerza, se cubre y te deja Ascuas 3.", f, block: 10, buffs: St((StatusKind.Strength, 2)), debuffs: St((StatusKind.Embers, 3)));

        /// <summary>Floor-4 reactions: an enemy that has just come back rises instead of what it had planned, a broken weapon leaves only
        /// the fists, Llamarada follows the Presión and Bocanada the swallowed cards.</summary>
        private static void Floor4Refresh(EnemyState e)
        {
            if (e.Intent == null) return;
            if (e.RebirthPending) { e.RebirthPending = false; e.Intent = Rebirth(e.Floor); return; }
            var x = e.Intent.Extras;
            if (!x.Dynamic) return;
            if (x.NeedsWeapon) { if (e.Statuses[StatusKind.Weapon] <= 0) e.Intent = BareFists(e); return; }
            var fresh = e.Intent.Id == "flare" ? Flare(e) : e.Intent.Id == "fire_belch" ? Belch(e) : null;
            if (fresh != null && fresh.Hits != e.Intent.Hits) e.Intent = fresh;
        }
    }
}
