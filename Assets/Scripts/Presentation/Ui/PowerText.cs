using System;
using System.Collections.Generic;
using System.Linq;
using LastWish.Domain;

namespace LastWish.Presentation
{
    /// <summary>What an active power does right now, in Spanish with live numbers: its effect for the copies in play
    /// (a golden one counts twice), how copies stack, and its state this turn. Used by the power badges and the hero panel.</summary>
    public static class PowerText
    {
        /// <summary>The power being told is upgraded: its number is the better one (<see cref="CardUpgrades"/>).</summary>
        private static bool better;
        private static long V(long plain, long upgraded) => better ? upgraded : plain;
        private static string Times(Big n) => n == 1 ? "1 vez" : n + " veces";
        private static string Cards(Big n) => n == 1 ? "1 carta" : n + " cartas";

        private static readonly Dictionary<string, Func<int, CombatState, string>> Effects = new Dictionary<string, Func<int, CombatState, string>>
        {
            ["mg_piel_granito"] = (n, s) => "Cada reacción que provoques te da " + V(4, 6) * n + " de escudo.",
            ["wr_segunda_piel"] = (n, s) => "Cada vez que pierdes vida, ganas " + V(5, 7) * n + " de escudo.",
            ["r_reflejos"] = (n, s) => "+" + V(1, 2) * n + " de Destreza durante este combate: tus cartas dan más escudo.",
            ["r_danza_de_sombras"] = (n, s) => "Tus Combos se activan aunque no hayas jugado otra carta antes.",
            ["mg_ojo_huracan"] = (n, s) => "Cada reacción que provoques te hace robar " + Cards(n) + ".",
            ["wr_sangre_hirviente"] = (n, s) => (n == 1 ? "Al inicio de tu turno " : "Al inicio de tu turno, " + n + " veces: ") + "pierdes 2 de vida y ganas " + V(1, 2) + " de Fuerza.",
            ["wr_fortaleza_interior"] = (n, s) => "Cada vez que te curas, ganas " + V(2, 3) * n + " de escudo.",
            ["wr_regeneracion"] = (n, s) => "Al inicio de tu turno te curas " + V(2, 4) * n + ".",
            ["r_ritmo_letal"] = (n, s) => n == 1 ? "La primera carta de cada turno cuesta 0." : "Las " + n + " primeras cartas de cada turno cuestan 0.",
            ["r_tormenta_de_acero"] = (n, s) => "Al inicio de cada turno inflige " + (s != null ? s.SteelStormNow(better) : (Big)V(7, 10)) * n + " de daño a todos los enemigos, y " + V(4, 6) * n + " más cada turno.",
            ["r_rapina"] = (n, s) => "Cada carta que descartes inflige " + V(8, 11) * n + " de daño a un enemigo al azar.",
            ["r_maestra_de_dagas"] = (n, s) => "Cada Daga Oculta que robes mete " + n + " más en tu pila de robo, y las siguientes hacen " + V(1, 2) * n + " de daño más.",
            ["r_sombra_gemela"] = (n, s) => "La primera carta de cada turno que active su Combo lo activa " + Times(Multiplier(n)) + ".",
            ["r_fortuna_audaz"] = (n, s) => (n == 1 ? "Al inicio de cada turno" : "Al inicio de cada turno, " + n + " tiradas") + ": 50 % roba 1 carta, 50 % gana " + V(4, 7) + " de escudo.",
            ["r_nada_que_perder"] = (n, s) => n == 1 ? "Al inicio de cada turno, tras robar: descarta una carta al azar y roba 2."
                : "Al inicio de cada turno, tras robar, " + n + " veces: descarta una carta al azar y roba 2.",
            ["r_cadena_perfecta"] = (n, s) => (better ? "Cada tercera" : "Cada cuarta") + " carta que juegues en un turno se lanza " + Times(n) + " más.",
            ["r_asesina"] = (n, s) => "Tus ataques rematan a los enemigos que queden por debajo del " + V(35, 45) + " % de vida.",
            ["mg_corazon_igneo"] = (n, s) => "Al inicio de tu turno, +" + V(4, 5) * n + " de Fuego a todos los enemigos.",
            ["mg_archimago"] = (n, s) => "Tus reacciones afectan a todos los enemigos y son " + (better ? "cuatro veces más" : "el triple de") + " fuertes.",
            ["wr_piel_acero"] = (n, s) => "Al final de tu turno ganas " + V(10, 14) * n + " de escudo.",
            ["wr_berserker"] = (n, s) => "Cada vez que pierdes vida, +" + V(2, 3) * n + " de Fuerza.",
            ["wr_voluntad_hierro"] = (n, s) => "Al inicio de tu turno pierdes 1 de vida. Tus propios efectos no te quitan más de 1 de vida cada vez, y entonces ganas " + V(2, 3) + " de Fuerza.",
            ["wr_leccion_de_dolor"] = (n, s) => "Tu primer Ataque de cada turno hace al menos tanto daño como el último golpe que te quitó vida" + (s != null && s.LastPain > 0 ? " (ahora " + s.LastPain + ")." : "."),
            ["wr_moneda_de_sangre"] = (n, s) => "Si te falta maná para jugar una carta, pagas " + ComboContent.BloodPrice + " de vida por cada uno que falte (nunca el último punto de vida).",
            ["mg_embalse_arcano"] = (n, s) => "El maná que no gastes en tu turno pasa al siguiente" + (s != null && s.Mana > 0 ? " (ahora " + s.Mana + ")." : "."),
            ["mg_gran_conjuncion"] = (n, s) => "Cuando hayas provocado " + ComboContent.ConjunctionNeeds + " reacciones distintas en este combate, lo ganas.",
            ["r_plaga_eterna"] = (n, s) => "El Veneno de los enemigos ya no baja: cada turno se multiplica por " + (n + 1) + ".",
            ["t_el_gran_golpe"] = (n, s) => "Tus cartas cuestan 0 el resto del combate (las de coste X siguen gastando tu maná).",
            ["t_ultimo_deseo"] = (n, s) => "Al final de cada turno, " + (long)ComboContent.WishDamage * n + " de daño a todos los enemigos.",
            ["mg_grimorio_viviente"] = (n, s) => "Cada vez que juegas otra carta de 1 de maná o más, tu Página en Blanco se lee sola " + (n == 1 ? "" : Times(n) + " ") + "y gratis.",
            ["mg_el_dia_senalado"] = (n, s) => "Si " + StrategyContent.MarkedDates + " Citas o más caen el mismo turno, cada una ocurre " + (1 + 2L * n) + " veces.",
            ["mg_ventisca_eterna"] = (n, s) => "Cada vez que congelas a un enemigo, los demás reciben " + V(4, 5) * n + " de Agua.",
            ["mg_era_glacial"] = (n, s) => "Los enemigos normales Congelados no despiertan hasta que los golpees (el Fuego no los despierta). Los jefes y élites Congelados reciben el doble de daño.",
            ["mg_magia_salvaje"] = (n, s) => "Cada carta que juegas se convierte en otra mejorada al azar de tu clase, de una rareza más y que cuesta 1 menos, hasta que acabe el combate.",
            ["mg_numeros_rojos"] = (n, s) => "Cada turno puedes gastar hasta " + V(4, 6) * n + " de maná que no tienes: lo pagas en el siguiente. Mientras debas, Vacío siempre se activa.",
            ["mg_bancarrota"] = (n, s) => "Puedes deber todo el maná que quieras. Si terminas un turno debiendo más de " + (s != null ? s.BankruptLimit : (Big)V(StrategyContent.BankruptcyLimit, 16)) + ", mueres" + (s != null && s.ManaOwed > 0 ? " (ahora debes " + s.ManaOwed + ")." : "."),
            ["wr_maestra_de_armas"] = (n, s) => "Llevas a la vez todas las Armas que equipes en este combate.",
            ["wr_orgullo_de_cicatrices"] = (n, s) => "Cada vez que robas una Herida, +" + V(2, 3) * n + " de Fuerza.",
            ["wr_dolor_util"] = (n, s) => "Tus Heridas se pueden jugar: cuestan 0 y hacen " + V(14, 18) * n + " de daño a un enemigo al azar.",
            ["wr_aguantar_la_respiracion"] = (n, s) => "Si terminas tu turno sin haber golpeado a nadie, tu Carga se multiplica por " + Big.PowerOfTwo(n) + (s != null && s.ChargeNow > 0 ? " (ahora " + s.ChargeNow + ")." : "."),
            ["wr_la_ultima_reina"] = (n, s) => "Cada enemigo que muere se levanta como " + (n == 1 ? "Soldado tuyo" : n + " Soldados tuyos") + ". Tus Soldados golpean con tu Fuerza, y los que sigan vivos al ganar te acompañan al siguiente combate.",
            ["r_firma_falsa"] = (n, s) => "Tus copias falsas cuestan 0.",
            ["m_biblioteca_infinita"] = (n, s) => "Cada turno robas " + (s == null ? "1 carta más por cada " + V(StrategyContent.LibraryCards, StrategyContent.BetterLibraryCards) + " de tu mazo (máximo 3)." : Cards((long)n * Math.Min(StrategyContent.LibraryMax, s.StartingDeckSize / (int)V(StrategyContent.LibraryCards, StrategyContent.BetterLibraryCards))) + " más: 1 por cada " + V(StrategyContent.LibraryCards, StrategyContent.BetterLibraryCards) + " de tu mazo (máximo 3)."),
            [StrategyContent.Spear] = (n, s) => "Tus Ataques a un enemigo le hacen la mitad de su daño a otro" + (n > 1 ? ", " + Times(n) : "") + ".",
            [StrategyContent.Axe] = (n, s) => "Tus Ataques de 2 de maná o más hacen " + V(StrategyContent.AxeDamage, StrategyContent.BetterAxe) * n + " de daño más.",
            [StrategyContent.Mace] = (n, s) => "Tus Ataques golpean " + (n == 1 ? "una vez" : Times(n)) + " más por " + V(StrategyContent.MaceDamage, StrategyContent.BetterMace) + ", y cada golpe suma tu Fuerza.",
            [StrategyContent.Scythe] = (n, s) => "Cuando un Ataque mata, el daño que sobra pasa a otro enemigo" + (n > 1 ? " multiplicado por " + n : "") + " y robas " + Cards(n) + ".",
            ["m_nota_sostenida"] = (n, s) => "Tus Ataques no gastan tu Multi. Al terminar tu turno solo pierde " + (n == 1 ? "la mitad." : "una de cada " + Big.PowerOfTwo(n) + " partes."),
            ["mg_reaccion_en_cadena"] = (n, s) => "Cada reacción que provoques multiplica tu Multi por " + Big.PowerOfTwo(n) + " ese turno. Tu Multi también vale para el daño de tus reacciones.",
            ["r_compas"] = (n, s) => "Cada Combo que actives da +" + V(1, 2) * n + " Multi este turno.",
            ["mg_reactor"] = (n, s) => "Al terminar tu turno, el maná que no gastaste se multiplica por " + Big.PowerOfTwo(n) + " y pasa al siguiente" + (s != null && s.Mana > 0 ? " (ahora " + s.Mana * Big.PowerOfTwo(n) + ")." : "."),
            ["mg_multi_a_credito"] = (n, s) => "Empiezas cada turno con +" + n + " Multi por cada 2 de maná que debas" + (s != null && s.ManaOwed > 1 ? " (ahora +" + s.ManaOwed / BreakerContent.CreditMana * n + ")." : "."),
            ["wr_herreria_ambulante"] = (n, s) => "Al empezar tu turno, la carta más a la izquierda de tu mano sube " + (n == 1 ? "un nivel" : n + " niveles") + " de mejora este combate, sin máximo.",
            ["r_dos_en_una"] = (n, s) => "Dos cartas iguales en tu mano se funden en una con sus números por " + 3L * n + " y el coste de la más barata.",
            ["r_dama_de_la_suerte"] = (n, s) => "Tus Ataques pueden ser Críticos: hacen " + (s != null && s.CritTimes > 2 ? s.CritTimes + " veces su daño" : "el doble") + ". " + (s == null ? "La probabilidad es tu Suerte." : CritText(s)),
            ["r_moneda_con_filo"] = (n, s) => "Cada vez que ganas oro en combate, un enemigo al azar recibe " + (n == 1 ? "ese mismo daño." : n + " veces ese daño."),
            [BreakerContent.Mercenary] = (n, s) => "Al terminar tu turno cobra " + (s != null && s.MercenaryFee > 0 ? s.MercenaryFee : BreakerContent.MercenaryFee) + " de oro y golpea a un enemigo. Cada turno cobra y pega el doble. Si no puedes pagarle, se va.",
            ["wr_corazon_gigante"] = (n, s) => "Tu vida y tu vida máxima valen " + Big.PowerOfTwo(n) + " veces lo normal hasta que acabe el combate.",
            ["wr_latido_del_titan"] = (n, s) => "Tienes " + n + " de Fuerza por cada " + V(BreakerContent.HeartStep, BreakerContent.BetterHeartStep) + " de vida máxima" + (s != null ? " (ahora " + s.Hero.MaxHp / V(BreakerContent.HeartStep, BreakerContent.BetterHeartStep) * n + ")" : "") + ". Si sube, la Fuerza también.",
            ["m_pira"] = (n, s) => "Cada carta que se agote da +" + n + " Multi, ahora y al empezar cada turno" + (s != null && s.Burnt > 0 ? " (cada turno +" + s.Burnt + ")." : "."),
            ["wr_resorte"] = (n, s) => "Al terminar tu turno, tu Carga crece " + (n == 1 ? "la mitad" : "el " + 50L * n + " %") + " de la que tengas.",
            ["mg_bucle_temporal"] = (n, s) => "Cuando se cumple una Cita, se vuelve a poner " + (n == 1 ? "" : Times(n) + " ") + "para dentro de 2 turnos.",
            [BreakerContent.Glacier] = (n, s) => "El daño que hagas a un enemigo Congelado se acumula: al descongelarse, lo recibe otra vez, multiplicado por " + 2L * n + ".",
            ["r_pulso_venenoso"] = (n, s) => "Cada " + V(BreakerContent.PulseCards, BreakerContent.BetterPulseCards) + " cartas que juegues, el Veneno de todos los enemigos actúa " + (n == 1 ? "" : Times(n) + " ") + "al momento, sin bajar.",
            ["r_daga_madre"] = (n, s) => "Cada 5 Dagas Ocultas que lances, la siguiente es una Daga Maestra: hace " + (n == 1 ? "el doble" : 2 * n + " veces el") + " daño de esas 5 juntas, a todos.",
            ["m_reglas_nuevas"] = (n, s) => "Al empezar cada turno " + (n == 1 ? "sale una regla al azar" : "salen " + n + " reglas al azar") + ": tus cartas cuestan 0, todo se lanza dos veces, tu Multi empieza en ×4 o tu escudo también golpea.",
            ["wr_sin_armadura"] = (n, s) => "Ya no ganas escudo: " + (better ? "el triple del" : "el doble del") + " que ganarías es daño a todos los enemigos, y te curas la cuarta parte.",
            // the third lot (Domain LegendContent): lines that wait for something to happen
            ["m_contrato_de_estrellas"] = (n, s) => "Al empezar cada turno pierdes " + 3L * n + " de vida: es el precio del deseo.",
            ["wr_voluntarios"] = (n, s) => "Cada 2 Habilidades que juegas, " + (V(1, 2) * n == 1 ? "llega 1 Soldado." : "llegan " + V(1, 2) * n + " Soldados."),
            ["wr_colera_creciente"] = (n, s) => "Cada Ataque que juegas te da " + V(1, 2) * n + " de Fuerza.",
            ["wr_armeria"] = (n, s) => "Al empezar cada turno, " + (n == 1 ? "un Arma al azar entra" : n + " Armas al azar entran") + " en tu mano y " + (n == 1 ? "cuesta 0." : "cuestan 0."),
            ["wr_muro_de_hierro"] = (n, s) => "Cada golpe que bloqueas entero te da " + V(2, 3) * n + " de Fuerza.",
            ["wr_muralla_de_espejos"] = (n, s) => "Cada vez que ganas escudo, el " + V(50, 66) * n + " % golpea a un enemigo al azar.",
            ["wr_tensar_el_arco"] = (n, s) => "Cada Habilidad que juegas te da " + V(5, 6) * n + " de Carga.",
            ["wr_motor_de_sangre"] = (n, s) => "Cada vez que pierdes vida por tus cartas robas " + Cards(n) + ", y una de cada dos veces ganas " + n + " de maná.",
            ["mg_segundero"] = (n, s) => "Cada Cita que se cumple te da " + n + " de maná y robas " + Cards(n) + ".",
            ["mg_invierno_sin_fin"] = (n, s) => "Al empezar cada turno, " + V(3, 4) * n + " de Agua a todos los enemigos.",
            ["mg_pozo_sin_fondo"] = (n, s) => "Al terminar tu turno, " + V(9, 12) * n + " de daño a todos por cada maná que te sobre" + (s != null && s.Mana > 0 ? " (ahora " + s.Mana * V(9, 12) * n + ")." : "."),
            ["mg_movimiento_perpetuo"] = (n, s) => "Cada reacción que provocas te da " + V(1, 2) * n + " de maná y robas " + Cards(V(1, 2) * n) + ".",
            ["mg_ley_del_ciclo"] = (n, s) => "Al empezar cada turno, " + (n == 1 ? "una de tus cartas agotadas vuelve" : n + " de tus cartas agotadas vuelven") + " a tu mano y ese turno " + (n == 1 ? "cuesta 0." : "cuestan 0."),
            ["r_nido_de_viboras"] = (n, s) => "Cada 4 cartas que juegas, " + V(5, 6) * n + " de Veneno a todos los enemigos.",
            ["r_ojo_clinico"] = (n, s) => "Cada Crítico te hace robar " + Cards(n) + ".",
            ["r_hilo_de_marioneta"] = (n, s) => "Cada copia falsa que juegas te da " + V(7, 9) * n + " de escudo.",
            ["r_sombra_larga"] = (n, s) => "Cada Combo que activas sube tu Daño " + V(1, 2) * n + " hasta que acabe el combate" + (s != null ? " (ahora " + s.AttackBonusNow + ")." : "."),
            ["r_invertir_en_una_misma"] = (n, s) => "Al empezar cada turno, tu Daño sube " + V(1, 2) * n + " por cada 100 de oro que tengas" + (s != null ? " (ahora " + s.Gold / 100 * V(1, 2) * n + ")." : "."),
            ["r_manos_de_seda"] = (n, s) => "Cada 3 cartas de coste 0 que juegas, +" + n + " de maná.",
            ["r_polvora_en_la_manga"] = (n, s) => "Cada 2 cartas que descartas en tu turno, robas " + Cards(n) + ".",
            ["r_mas_rapida_que_la_vista"] = (n, s) => "Cada carta de coste 0 que juegas te hace robar " + Cards(n) + ".",
            ["r_fabrica_de_copias"] = (n, s) => "Al empezar cada turno, " + 2L * n + " copias falsas de la carta de más a la izquierda de tu mano entran en ella y cuestan 0.",
            ["mg_familiar_de_ceniza"] = (n, s) => (n == 1 ? "Al inicio de tu turno" : "Al inicio de tu turno, " + Times(n)) + ", tu familiar aplica " + V(2, 3) + " de tu último elemento a un enemigo al azar.",
            ["r_numero_trece"] = (n, s) => "Cada 13 cartas que juegues en el combate, " + V(32, 42) * n + " de daño a todos los enemigos.",
            ["r_huella_fantasma"] = (n, s) => "La última carta que juegas cada turno se repite sola " + (n == 1 ? "" : Times(n) + " ") + "al empezar el siguiente (menos los Poderes y las de Agotar).",
        };

        /// <summary>On/off powers: more copies add nothing.</summary>
        public static readonly HashSet<string> NoStack = new HashSet<string> { "r_danza_de_sombras", "r_asesina", "mg_archimago", "wr_voluntad_hierro", "wr_leccion_de_dolor", "wr_sin_armadura",
            "wr_moneda_de_sangre", "mg_embalse_arcano", "mg_gran_conjuncion", "t_el_gran_golpe",
            "mg_era_glacial", "mg_magia_salvaje", "mg_bancarrota", "wr_maestra_de_armas", "r_firma_falsa" };
        /// <summary>Each copy multiplies instead of adding.</summary>
        public static readonly HashSet<string> Multiplies = new HashSet<string> { "r_sombra_gemela" };
        /// <summary>Powers that act at the end of your turn.</summary>
        public static readonly HashSet<string> AtTurnEnd = new HashSet<string> { "wr_piel_acero", "t_ultimo_deseo", "wr_aguantar_la_respiracion" };
        /// <summary>The six reactions in the order of <see cref="ReactionKind"/>.</summary>
        private static readonly string[] ReactionNames = { "Vapor", "Magma", "Incendio", "Barro", "Congelar", "Tormenta de Arena" };

        /// <summary>What the Suerte is worth in Críticos now: "2 seguros y un 40 % de uno más".</summary>
        public static string CritText(CombatState s)
        {
            var (sure, chance) = s.CritOdds;
            if (sure == 0) return "Con " + s.LuckNow + " de Suerte, el " + chance + " % de las veces.";
            return "Con " + s.LuckNow + " de Suerte, " + (sure == 1 ? "uno seguro" : sure + " seguros") + (chance > 0 ? " y un " + chance + " % de uno más." : ".");
        }
        public static bool Known(string id) => id != null && Effects.ContainsKey(id);
        public static Big Multiplier(int copies) => Big.PowerOfTwo(Math.Max(0, copies));
        /// <summary>The power acts by itself at the start of each of your turns.</summary>
        public static bool ActsAtTurnStart(CardDefinition card) => card?.TurnPart != null || card?.Effects != null && card.Effects.Any(e => e.TurnCommands.Count > 0);

        /// <summary>The effect line with the numbers of <paramref name="copies"/> copies.</summary>
        public static string Effect(GameContext game, CardDefinition card, int copies, CombatState state)
        {
            var n = Math.Max(1, copies);
            if (card.IsFusion)
            {
                // a fused power: the line of each power part, then what its attack or skill part does every turn
                var lines = card.Parts.Where(p => p.Kind == CardKind.Power).Select(p => Effect(game, p, n, state)).ToList();
                var turn = game?.Data != null ? CardWidget.TurnPartLine(game.Data.Card(card), card) : null;
                if (turn != null) lines.Add(n > 1 ? turn + " (×" + n + ")" : turn);
                return string.Join(" ", lines);
            }
            if (Effects.TryGetValue(card.Id, out var line)) { better = CardUpgrades.Apart(card); return line(n, state); }
            var texts = game?.Data?.Card(card).Texts?.Where(t => !string.IsNullOrEmpty(t)).ToList() ?? new List<string>();
            var text = texts.Count > 0 ? string.Join(" ", texts.Select(t => char.ToUpperInvariant(t[0]) + t.Substring(1) + (t.EndsWith(".") ? "" : "."))) : "Efecto permanente.";
            return n > 1 ? text + " (×" + n + ")" : text;
        }

        /// <summary>How copies add up, or null when there is only one and nothing to say.</summary>
        public static string Stacking(CardDefinition card, int copies)
        {
            var golden = card.Chroma != ChromaKind.None ? " (una " + (card.Chroma == ChromaKind.Diamond ? "de diamante cuenta como 3" : "dorada cuenta como 2") + ")" : "";
            if (Multiplies.Contains(card.Id))
                return copies > 1 ? "Copias activas: " + copies + golden + ". Cada copia duplica: " + string.Join(" → ", Enumerable.Range(1, Math.Min(copies, 4)).Select(k => "×" + Multiplier(k))) + (copies > 4 ? " → …" : "") + "."
                    : "Cada copia más lo vuelve a duplicar (×2, ×4, ×8…).";
            if (copies <= 1) return null;
            if (NoStack.Contains(card.Id)) return "Copias activas: " + copies + golden + ". Más copias no suman efecto.";
            return "Copias activas: " + copies + golden + ". Cada copia suma su efecto.";
        }

        /// <summary>What it is doing this turn, or when it acts.</summary>
        public static string State(CardDefinition card, int copies, CombatState state)
        {
            switch (card.Id)
            {
                case "r_sombra_gemela":
                    if (state == null) return null;
                    return state.ComboDoublingUsed ? "Ya lo usaste este turno: vuelve en tu próximo turno."
                        : "Listo: tu próxima carta con Combo lo activará " + Times(state.ComboMultiplier) + ".";
                case "r_ritmo_letal":
                    if (state == null) return null;
                    return state.CardsPlayedThisTurn < copies ? "Listo: tu próxima carta cuesta 0." : "Ya se aplicó este turno.";
                case "r_cadena_perfecta":
                    if (state == null) return null;
                    var played = state.CardsPlayedThisTurn; var step = CardUpgrades.Apart(card) ? 3 : 4; var next = (played / step + 1) * step;
                    return "Cartas jugadas este turno: " + played + ". La carta número " + next + " se lanzará " + Times(copies) + " más.";
            }
            if (state != null && card.Id == "r_numero_trece")
            {
                var left = UniqueContent.ThirteenCards - state.CardsPlayedCombat % UniqueContent.ThirteenCards;
                return "Cartas jugadas en el combate: " + state.CardsPlayedCombat + ". " + (left == 1 ? "¡La siguiente es la número 13!" : "Faltan " + left + " para el golpe.");
            }
            if (state != null && card.Id == "mg_gran_conjuncion")
                return "Reacciones: " + state.ReactionsSeenCount + " de " + ComboContent.ConjunctionNeeds + ". " + (state.ReactionsSeenCount >= ComboContent.ConjunctionNeeds ? "¡Completa!"
                    : "Puedes provocar: " + string.Join(", ", ReactionNames.Where((_, i) => (state.ReactionsSeen & 1 << i) == 0)) + ".");
            if (state != null && card.Id == "r_pulso_venenoso")
            { var step = CardUpgrades.Apart(card) ? BreakerContent.BetterPulseCards : BreakerContent.PulseCards; var left = step - state.CardsPlayedCombat % step; return left == 1 ? "¡La siguiente carta lo activa!" : "Faltan " + left + " cartas."; }
            if (state != null && card.Id == "r_daga_madre")
            { var (count, sum) = state.DaggersKept; return count >= BreakerContent.MasterDaggers ? "¡La siguiente es la Daga Maestra! " + sum * copies + " de daño a todos." : "Dagas lanzadas: " + count + " de " + BreakerContent.MasterDaggers + (sum > 0 ? " (" + sum + " de daño)." : "."); }
            if (state != null && card.Id == "m_reglas_nuevas" && state.Rule != TurnRule.None) return "Este turno: " + CombatScene.RuleText(state.Rule) + ".";
            if (state != null && card.Id == "r_huella_fantasma")
                return state.GhostCard != null ? "Al empezar tu próximo turno se repetirá " + state.GhostCard.Name + "." : "Este turno aún no has jugado ninguna carta que pueda repetir.";
            if (StrategyContent.IsWeapon(card.Id)) return "Arma equipada: sigue contigo hasta que equipes otra.";
            if (AtTurnEnd.Contains(card.Id) || card.IsFusion && card.Parts.Any(p => AtTurnEnd.Contains(p.Id))) return "Se activa al final de cada turno.";
            return ActsAtTurnStart(card) ? "Se activa al inicio de cada turno." : "Activo durante todo el combate.";
        }

        /// <summary>All the lines of a power, effect first.</summary>
        public static List<string> Lines(GameContext game, CardDefinition card, int copies, CombatState state)
        {
            var lines = new List<string> { Effect(game, card, copies, state) };
            var stacking = Stacking(card, copies); if (stacking != null) lines.Add(stacking);
            var now = State(card, copies, state); if (now != null) lines.Add("  " + now);
            return lines;
        }

        /// <summary>"Sombra Gemela ×2, Rapiña" for the quick look at the hero.</summary>
        public static string Summary(IReadOnlyList<CardDefinition> powers) =>
            string.Join(", ", PowerBar.Group(powers).Select(p => p.card.Name + (p.copies > 1 ? " ×" + p.copies : "")));
    }
}
