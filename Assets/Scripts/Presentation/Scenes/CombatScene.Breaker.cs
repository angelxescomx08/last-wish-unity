using System;
using System.Collections.Generic;
using System.Linq;
using LastWish.Domain;

namespace LastWish.Presentation
{
    /// <summary>What the cards and relics of Domain BreakerContent show in the fight: the label, light and history line of each <see cref="UniqueEvent"/> of theirs, and the
    /// Multi, a counter beside the mana that grows, shakes and burns as it climbs (like the mana, it waits for each cast of a golden card).</summary>
    public sealed partial class CombatScene
    {
        private static readonly Rgba MultiInk = new Rgba(255, 96, 84), MultiHot = new Rgba(255, 224, 130), LuckInk = new Rgba(150, 236, 120);

        /// <summary>Like <see cref="UniqueText"/>.</summary>
        private static (string label, Rgba ink, string icon, string title, string line) BreakerText(UniqueEvent e)
        {
            var many = e.Amount != 1;
            switch (e.Kind)
            {
                // el Multi, luck
                case "multi": return ("Multi {1}", MultiInk, "multi", "Multi", "Tu Multi es ahora {1}: multiplica tu próximo Ataque.");
                case "crit": return ("¡CRÍTICO! {1}", MultiHot, "crit", "Crítico", e.Text == "1" ? "Un Crítico: el Ataque hace {1} de daño." : "{2} Críticos en un golpe: el Ataque hace {1} de daño.");
                case "gamble_won": return ("¡TODO! ×{1}", GoldText, "crit", "Todo o Nada", "Con ×{1} mata: todo.");
                case "gamble_lost": return ("Nada…", DebuffText, "crit", "Todo o Nada", "Ni con ×{1} mataría a nadie: el Ataque no hace daño.");
                case "rigged": return ("¡Amañado!", LuckInk, "dice", "Amaño", "La suerte iba a fallar, pero estaba amañada.");
                case "roulette_won": return ("¡Clic! ×{1}", GoldText, "dice", "Ruleta del Verdugo", "No sale el verdugo: tu Multi se multiplica por {1}.");
                case "roulette_lost": return ("¡EL VERDUGO!", BloodInk, "dice", "Ruleta del Verdugo", "Sale el verdugo: pierdes {1} de vida.");
                // mana
                case "mana_doubled": return ("+{1} de maná", ArcaneText, "mana", "Sobrecarga", "Tu maná se multiplica: +{1}.");
                case "shield_melted": return ("Escudo → +{1} de maná", ArcaneText, "mana", "Fundir el Escudo", "Tu escudo se vuelve {1} de maná.");
                case "condensed": return ("+{1} de maná", ArcaneText, "mana", "Condensar", "Le quitas todo {2} a {0}: +{1} de maná.");
                case "invoked": return ("{2}", VioletText, "cards", "Invocar Hechizo", "Aparece en tu mano {2}: este turno cuesta 0.");
                case "brimming": return ("{2} ×{1}", ArcaneText, "mana", "Copa Rebosante", "Te sobra maná: los números de {2} valen {1} veces más.");
                case "coil": return ("+{1} de maná máximo", ArcaneText, "gear", "Bobina de Cobre", "Otros 10 de maná gastados: +{1} de maná máximo.");
                case "reactor": return ("Reactor: {1} de maná", ArcaneText, "gear", "Reactor", "{1} de maná te esperan en el próximo turno.");
                case "lemon_cell": return ("+{1} de Daño", StrengthText, "damage", "Pila de Limón", "El maná que te sobra se suma a tu Daño: +{1}.");
                // cards that get better
                case "dolls": return ("¡Las siete! ×2", GoldText, "block", "Matrioska", "La séptima duplica tu escudo: +{1}.");
                case "smithy": return ("{2}", EmberInk, "weapon", "Herrería Ambulante", "Mejora este combate {2}.");
                case "ascended": return ("¡Ascienden!", GoldText, "status_buff", "Ascensión", "Tus {1} cartas de la mano valen una estrella más este combate.");
                case "cast_steel": return ("¡La Devastadora! {1}", EmberInk, "weapon", "Colada de Acero", "{2} cartas se funden en La Devastadora: {1} de daño.");
                case "wolf_fed": return ("{2}: {1} muertes", BloodInk, "beast", "{2}", "Ya ha matado a {1}.");
                case "wolf_grown": return ("¡{2}!", GoldText, "beast", "{2}", "Se ha convertido para siempre en {2}.");
                case "spark_wise": return ("¡{2}!", GoldText, "fire", "{2}", "Ha aprendido bastante: es {2} para siempre.");
                case "devoured": return ("Devora {2}", BloodInk, "beast", "La Quimera", "Se come {2}: sale de tu mazo y ella gana lo que hacía.");
                case "inflated": return ("{2} ×{1}", GoldText, "coin", "Precio Inflado", "{2} cuesta el doble y sus números valen {1} veces más.");
                case "melt": return ("{2} {1}", GoldText, "forged", "Dos en Una", "Dos iguales se funden: los números de {2} valen {1} de los normales.");
                case "printed": return ("+{1} {2}", ArcaneText, "forged", "Plancha de Imprenta", "{1} copias falsas de {2} entran en tu pila de robo.");
                case "certified": return ("¡Auténtica!", GoldText, "seal", "Certificado de Autenticidad", "{2} es auténtica: se queda en tu mazo.");
                // gold
                case "paid": return ("−{1} de oro", GoldText, "coin", "Pagas", "Pagas {1} de oro.");
                case "sold": return ("+{1} de oro", GoldText, "coin", "Mercado Negro", "Vendes {2} por {1} de oro: sale de tu mazo.");
                case "mercenary": return ("Mercenario: −{1} de oro", GoldText, "coin", "Mercenario", "Cobra {1} de oro y golpea.");
                case "mercenary_gone": return ("El Mercenario se va", DebuffText, "coin", "Mercenario", "Pedía {1} de oro y no los tienes: se va.");
                case "bill_machine": return ("+{1} de oro", GoldText, "coin", "Máquina de Billetes", "La copia falsa te da {1} de oro.");
                case "win_bought": return ("¡COMPRADA!", GoldText, "coin", "Comprar la Victoria", "Todos cobran y se van: ganas el combate.");
                // el Titán, what is given up
                case "max_hp": return ("+{1} de vida máxima", HealText, "heal", "Vida máxima", "Tu vida máxima sube {1} para siempre.");
                case "raised": return ("¡Vuelven {1}!", VioletText, "exhaust", "Día de Muertos", "{1} cartas agotadas vuelven a tu mano: este turno cuestan 0.");
                case "relic_burnt": return ("Sacrificas {2}", BloodInk, "pyre", "Altar de Reliquias", "Entregas {2} para siempre.");
                case "relic_raised": return ("¡{2} ×{1}!", GoldText, "pyre", "Altar de Reliquias", "{2} cuenta ahora {1} veces.");
                case "relic_lent": return ("{2}", GoldText, "bag", "Reliquia Prestada", "Hasta que acabe el combate tienes {2}.");
                case "stomach": return ("+{1} Fuerza y Destreza", StrengthText, "strength", "Estómago de Piedra", "Una carta sale de tu mazo: +{1} de Fuerza y de Destreza para toda la partida.");
                // what each older strategy was missing
                case "promoted": return ("¡Ascenso! +{1}", GoldText, "captain", "Ceremonia de Ascenso", e.Text == "0" ? "{1} Capitanes nuevos." : "{1} ascensos: tienes nuevos Capitanes y {2} Generales.");
                case "all_at_once": return ("{1} golpes", GoldText, "soldier", "Todos a Una", "Tus Soldados golpean {1} veces.");
                case "spring": return ("Carga +{1}", GoldText, "charge", "Resorte", "Tu Carga crece {1}.");
                case "second_hand": return ("Citas {1}", GoldText, "calendar", "Segunda Manecilla", "Tus próximas Citas valen {1}.");
                case "loop": return ("Otra vez en 2 turnos", GoldText, "hourglass", "Bucle Temporal", "La Cita se vuelve a poner para dentro de 2 turnos.");
                case "date_multi": return ("¡Cero! {1}", MultiInk, "calendar", "Tres, Dos, Uno", "Se cumple la Cita: tu Multi se multiplica por {1}.");
                case "absolute_zero": return ("¡CERO ABSOLUTO!", IceText, "frozen", "Cero Absoluto", "Se duplican los elementos de todos, y se congela quien tiene bastante.");
                case "ice_broke": return ("¡Se rompe! {1}", IceText, "ice_store", "Corazón de Glaciar", "{0} se descongela y recibe el doble de lo que guardaba el hielo: −{1} de vida.");
                case "cocktail": return ("Veneno ×{1}", LuckInk, "poison", "Cóctel", "{0} tiene {1} estados malos: su Veneno se multiplica por {1}.");
                case "master_dagger": return ("¡DAGA MAESTRA! {1}", GoldText, "attack_1", "Daga Madre", "La Daga Maestra hace {1} de daño a todos.");
                // locuras
                case "times_table": return ("¡×2 a todo!", VioletText, "status_debuff", "Tabla de Multiplicar", "Se duplican los estados malos de {0}.");
                case "mirror_evils": return ("¡Para ti! ×2", VioletText, "shared_pain", "Espejo de Males", "Tus estados malos pasan a {0}, duplicados.");
                case "equalized": return ("Todo a {1}", GoldText, "status_buff", "Igualar", "Tu Fuerza, tu Destreza y tu Suerte valen {1}.");
                case "rule": return ("{2}", GoldText, "rule", "Regla del turno", "Este turno: {2}.");
                case "echo": return ("¡Eco! {1}", VioletText, "comet", "Eco Lejano", "Lo que sobró del combate anterior cae sobre {0}: −{1} de vida.");
                default: return LegendText(e);
            }
        }

        /// <summary>The words of a rule of Reglas Nuevas.</summary>
        public static string RuleText(TurnRule rule)
        {
            var parts = new List<string>();
            if ((rule & TurnRule.Free) != 0) parts.Add("tus cartas cuestan 0"); if ((rule & TurnRule.Twice) != 0) parts.Add("todo se lanza dos veces");
            if ((rule & TurnRule.Loud) != 0) parts.Add("tu Multi empieza en ×" + BreakerContent.RuleMulti); if ((rule & TurnRule.BlockStrikes) != 0) parts.Add("tu escudo también golpea");
            return string.Join(" y ", parts);
        }

        /// <summary>The amount and the text of an event of these rules, as they are written.</summary>
        private static (string amount, string words) BreakerWords(UniqueEvent e)
        {
            switch (e.Kind)
            {
                case "multi": case "crit": case "melt": case "second_hand": case "date_multi": return (Numbers.Times(e.Amount), e.Text);
                case "rule": return ("", RuleText((TurnRule)e.Amount.Count()));
                case "relic_lent": return ("", e.Text.Split('|')[0]);
                default: return (Numbers.Badge(e.Amount), e.Text);
            }
        }

        private void BreakerLight(UniqueEvent e, IRect? rect, float when)
        {
            void All(Rgba[] light) { foreach (var r in enemyRects) combatFx.Impact(Mid(r), when + 0.1f, light); cues.Add(CombatCue.Hit, when + 0.1f, 2); }
            switch (e.Kind)
            {
                case "multi": Big.TryParse(e.Text, out var before); if (e.Amount >= before) { Soon(when, () => multiPunch = 1f); combatFx.Rise(HeroArea, when, CombatFx.Warm); cues.Add(CombatCue.Buff, when); } break;
                case "win_bought":
                    combatFx.Sigil(HeroFeet, when, CombatFx.Gold); combatFx.Rise(HeroArea, when, CombatFx.Gold);
                    for (var i = 0; i < enemyRects.Count; i++) { var at = when + 0.35f + 0.1f * i; combatFx.Bolt(HeroChest, Mid(enemyRects[i]), at, 0.3f, CombatFx.Gold); combatFx.Impact(Mid(enemyRects[i]), at, CombatFx.Gold); cues.Add(CombatCue.Hit, at, 2); }
                    var (_, _, _, title, line) = BreakerText(e); banners.Add("buff", title, line, 0.1f); break;
                case "absolute_zero": All(CombatFx.Cyan); break;
                case "cocktail": case "times_table": case "mirror_evils": case "condensed": case "ice_broke": case "echo": if (rect.HasValue) { combatFx.Impact(Mid(rect.Value), when, e.Kind == "ice_broke" || e.Kind == "condensed" ? CombatFx.Cyan : CombatFx.Violet); if (e.Kind == "echo" || e.Kind == "ice_broke") combatFx.Slash(rect.Value, when, CombatFx.Violet); } break;
                case "crit": case "gamble_won": case "roulette_won": case "equalized": case "ascended": case "rule": case "dolls": case "win_all": combatFx.Sigil(HeroFeet, when, CombatFx.Gold); cues.Add(CombatCue.Buff, when); break;
                case "roulette_lost": case "relic_burnt": case "devoured": case "mercenary_gone": combatFx.Rise(HeroArea, when, CombatFx.Blood, true); break;
                case "mana_doubled": case "shield_melted": case "invoked": case "brimming": case "coil": case "reactor": case "printed": case "rigged": combatFx.Rise(HeroArea, when, CombatFx.Cyan); cues.Add(CombatCue.Buff, when); break;
                case "raised": case "relic_lent": case "loop": case "second_hand": case "date_multi": combatFx.Sigil(HeroFeet, when, CombatFx.Violet); break;
                default: if (LegendText(e).title.Length > 0) LegendLight(e, rect, when); else combatFx.Rise(HeroArea, when, CombatFx.Gold); break;
            }
            if (e.Kind == "rule") banners.Add("rule", "Regla de este turno", char.ToUpperInvariant(RuleText((TurnRule)e.Amount.Count())[0]) + RuleText((TurnRule)e.Amount.Count()).Substring(1) + ".", when);
            if (e.Kind == "relic_lent") { var tag = e.Text.Split('|').Last(); var relic = Game.Data.Relic(tag); if (relic != null) banners.Add("bag", relic.Name, relic.Description, when, 2.4f); }
            if (FlashOf.TryGetValue(e.Kind, out var power)) powerBar.Flash(power);
        }

        private static readonly Dictionary<string, string> FlashOf = new Dictionary<string, string> { ["reactor"] = "mg_reactor", ["smithy"] = "wr_herreria_ambulante", ["melt"] = "r_dos_en_una", ["mercenary"] = BreakerContent.Mercenary, ["spring"] = "wr_resorte",
            ["loop"] = "mg_bucle_temporal", ["ice_broke"] = BreakerContent.Glacier, ["master_dagger"] = "r_daga_madre", ["rule"] = "m_reglas_nuevas", ["crit"] = "r_dama_de_la_suerte" };

        // ------------------------------------------------------------------ the counter
        private const int MultiCx = 172, MultiCy = 548;
        private static readonly RectF MultiRect = new RectF(MultiCx - 54, MultiCy - 28, 108, 56);
        private float multiPunch, multiSeen = 100f; private Big? shownMulti; private bool? multiMatters;
        private Big ShownMulti => shownMulti ?? state.MultiNow;

        /// <summary>The counter is there when something in this fight moves it.</summary>
        public bool MultiShows
        {
            get
            {
                if (ShownMulti > BreakerContent.One) return true;
                if (!multiMatters.HasValue) multiMatters = state.Hand.Concat(state.DrawPile).Concat(state.DiscardPile).Concat(state.InPlay).Any(c => CardFusion.Leaves(c).Any(l => BreakerContent.Named["multi"].Contains(l.Id))) || relics.Any(r => MultiRelics.Contains(r.Definition.Tag));
                return multiMatters.Value;
            }
        }
        private static readonly HashSet<string> MultiRelics = new HashSet<string> { "metronome", "times_sign", "empty_wallet", "strongbox" };

        private void UpdateMulti(float dt)
        {
            multiPunch = Math.Max(0f, multiPunch - dt * 2.6f); if (state.Hand.Count > 0 && !(multiMatters ?? false) && state.CardsPlayedThisTurn == 0) multiMatters = null;
            multiSeen += ((float)Math.Min(1e6, ShownMulti.ToDouble()) - multiSeen) * Math.Min(1f, dt * 9f);
        }

        private void DrawMulti(Canvas canvas)
        {
            if (!MultiShows) return;
            var now = ShownMulti; var heat = Might(now, BreakerContent.One); var on = now > BreakerContent.One; var beat = on ? 0.5 + 0.5 * Math.Sin(fxTime * (4 + heat)) : 0;
            var grow = 1f + 0.35f * multiPunch * multiPunch; var shake = multiPunch > 0.4f ? (float)Math.Sin(fxTime * 60) * 2f * multiPunch : 0f; var w = MultiRect.W * grow; var h = MultiRect.H * grow; var box = new RectF((float)Math.Floor(MultiCx - w / 2 + shake), (float)Math.Floor(MultiCy - h / 2), (float)Math.Floor(w), (float)Math.Floor(h));
            if (on) Glows.Draw(canvas, Art, MultiCx, MultiCy, 58 + 8 * Math.Min(6, heat), Glows.Scaled(heat >= 3 ? MultiHot : MultiInk, 0.22 + 0.10 * Math.Min(4, heat) * 0.5 + 0.12 * beat + 0.4 * multiPunch));
            PixelUi.Panel(canvas, Art, box); var ink = !on ? new Rgba(150, 140, 160) : heat >= 3 ? MultiHot : MultiInk;
            Txt.OutlinedAt(canvas, Fonts.Get(12), "MULTI", Anchor.MidTop, box.CenterX, box.Y + 9, on ? new Rgba(255, 206, 160) : new Rgba(140, 130, 150));
            var text = Numbers.Times(now); var size = text.Length <= 4 ? 26 : text.Length <= 6 ? 21 : 17; PixelUi.InkText(canvas, Art, text, size, Anchor.Center, box.CenterX, box.Y + 20 + (box.H - 24) / 2, ink, true, true);
            if (on && heat >= 1 && ((int)(fxTime * 12) & 1) == 0) { var at = (fxTime * 37) % 1f; bursts.Burst(box.X + 8 + (box.W - 16) * at, box.Y + 6, 1, heat >= 3 ? CombatFx.Gold : CombatFx.Warm, (20f, 40f + 12f * heat), null, (0.3f, 0.6f), (1.5f, 2.5f), ParticleStyle.Square, 1.5f, -30f); }
        }

        private TooltipContent MultiTooltip()
        {
            if (!MultiShows || !MultiRect.Contains(mouse.x, mouse.y)) return null;
            var lines = new List<string> { "Tus Ataques hacen su daño " + (ShownMulti > BreakerContent.One ? "multiplicado por " + Numbers.Times(ShownMulti).Substring(1) : "normal") + ".", "Primero se suma todo (tu Fuerza, reliquias…) y después se multiplica: juega antes lo que suma.",
                state.MultiHeld ? "Nota Sostenida: tus Ataques no lo gastan y al terminar tu turno solo pierde la mitad." : state.MultiAfterAttack < ShownMulti ? "Cada Ataque gasta la mitad: el siguiente lo deja en " + Numbers.Times(state.MultiAfterAttack) + ". Al terminar tu turno vuelve a ×1." : "Cada Ataque gasta la mitad de lo que pase de ×1. Al terminar tu turno vuelve a ×1." };
            if (state.MultiPeak > BreakerContent.One) { lines.Add(""); lines.Add("El más alto de este combate: " + Numbers.Times(state.MultiPeak) + "."); }
            return new TooltipContent("Multi " + Numbers.Times(ShownMulti)) { Icon = "multi", Accent = MultiInk, Lines = lines };
        }

        // ------------------------------------------------------------------ the choices
        private static (string title, string hint)? BreakerPick(CardPick pick)
        {
            switch (pick.Kind)
            {
                case CommandKind.InflatePrice: return ("Precio Inflado: elige una", "Costará el doble y sus números valdrán " + pick.Amount / 100 + " veces más este combate.");
                case CommandKind.Devour: return ("La Quimera tiene hambre", "Elige qué se come: esa carta sale de tu mazo para siempre y ella gana lo que hacía.");
                case CommandKind.PrintingPlate: return ("Plancha de Imprenta: elige una", "Una copia falsa a tu mano y " + pick.Amount + " a tu pila de robo.");
                case CommandKind.BlankCheck: return ("Cheque en Blanco: ¿cuánto pagas?", "+1 Multi por cada " + pick.Amount + " de oro.");
                case CommandKind.BlackMarket: return ("Mercado Negro: elige qué vendes", "Sale de tu mazo para siempre: " + pick.Amount + " de oro y +1 Multi por cada estrella.");
                case CommandKind.AltarGive: return ("Altar: elige la que sacrificas", "Pierdes esa reliquia para siempre. Después eliges cuál se vuelve dorada.");
                case CommandKind.AltarRaise: return ("Altar: elige la que mejora", "Se vuelve dorada; si ya lo era, de diamante. Es para siempre.");
                case CommandKind.Certify: return ("Certificado: elige una copia", "Pasa a ser auténtica y se queda en tu mazo para siempre.");
                default: return null;
            }
        }
    }
}
