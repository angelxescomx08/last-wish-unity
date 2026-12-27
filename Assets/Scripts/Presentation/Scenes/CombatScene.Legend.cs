using System;
using System.Collections.Generic;
using System.Linq;
using LastWish.Domain;

namespace LastWish.Presentation
{
    /// <summary>What the cards, relics and families of Domain LegendContent show in the fight: the label, light and history line of each <see cref="UniqueEvent"/> of theirs. The relics and
    /// Powers written in the small language all say the same way what they give («+2 de Fuerza», with the name of who gives it).</summary>
    public sealed partial class CombatScene
    {
        private static readonly Rgba CatInk = new Rgba(255, 176, 220), SkyInk = new Rgba(190, 226, 255);

        /// <summary>What a relic or a Power gives by itself: {1} how much, {2} its name.</summary>
        private static (string label, Rgba ink, string icon, string title, string line) DeedText(string deed, bool many)
        {
            (string, Rgba, string, string, string) Say(string what, Rgba ink, string icon) => (what, ink, icon, "{2}", "{2}: " + what + ".");
            switch (deed)
            {
                case "strength": case "strengthtimes": return Say("+{1} de Fuerza", StrengthText, "strength");
                case "dexterity": case "dexteritytimes": return Say("+{1} de Destreza", IronText, "defend");
                case "luck": return Say("+{1} de Suerte", LuckInk, "clover");
                case "power": return Say("+{1} de Daño", StrengthText, "damage");
                case "block": case "blocktimes": return Say("+{1} de escudo", IronText, "block");
                case "heal": return Say("+{1} de vida", HealText, "heal");
                case "mana": return Say("+{1} de maná", ArcaneText, "mana");
                case "maxmana": return Say("+{1} de maná máximo", ArcaneText, "mana");
                case "draw": return Say(many ? "robas {1}" : "robas 1", ArcaneText, "draw");
                case "gold": return Say("+{1} de oro", GoldText, "coin");
                case "poison": case "poisonall": return Say("{1} de Veneno", LuckInk, "poison");
                case "poisontimes": return Say("el Veneno crece", LuckInk, "poison");
                case "fire": return Say("{1} de Fuego", EmberInk, "fire");
                case "water": return Say("{1} de Agua", IceText, "water");
                case "earth": return Say("{1} de Tierra", IronText, "earth");
                case "air": return Say("{1} de Aire", SkyInk, "air");
                case "anyelement": return Say("{1} de un elemento al azar", VioletText, "reaction");
                case "elementtimes": return Say("los elementos crecen", VioletText, "reaction");
                case "soldiers": return Say(many ? "+{1} Soldados" : "+1 Soldado", GoldText, "soldier");
                case "captains": return Say(many ? "+{1} Capitanes" : "+1 Capitán", GoldText, "captain");
                case "daggers": return Say(many ? "+{1} Dagas Ocultas" : "+1 Daga Oculta", ArcaneText, "attack_1");
                case "weak": return Say("{1} de Débil a todos", DebuffText, "weak");
                case "vulnerable": return Say("{1} de Vulnerable a todos", DebuffText, "vulnerable");
                case "mark": return Say("{1} de Marcado", DebuffText, "marked");
                case "losehp": return Say("−{1} de vida", BloodInk, "wound");
                case "encore": return Say("la próxima, otra vez", GoldText, "status_buff");
                case "freenext": return Say("la próxima cuesta 0", ArcaneText, "mana");
                case "advancedates": return Say("tus Citas se acercan", GoldText, "calendar");
                case "nextmana": return Say("+{1} de maná el próximo turno", ArcaneText, "mana");
                case "nextdraw": return Say("robas {1} más el próximo turno", ArcaneText, "draw");
                case "nextmulti": return Say("+{1} Multi el próximo turno", MultiInk, "multi");
                case "attackstwice": return Say("tus Ataques, otra vez", GoldText, "attack_3");
                case "weapon": return Say(many ? "+{1} Armas" : "+1 Arma", EmberInk, "weapon");
                default: return ("", Rgba.White, "ritual", "", "");
            }
        }

        /// <summary>Like <see cref="UniqueText"/>.</summary>
        private static (string label, Rgba ink, string icon, string title, string line) LegendText(UniqueEvent e)
        {
            var many = e.Amount != 1; if (e.Kind.StartsWith("lg_", StringComparison.Ordinal)) return DeedText(e.Kind.Substring(3), many);
            switch (e.Kind)
            {
                // orders, kings and the end of the world
                case "obey": return ("¡OBEDECE!", VioletText, "obeying", "Orden Absoluta", "{0} hará lo que le digas: su próxima acción cae sobre los suyos.");
                case "obey_no": return ("Ya no te obedece", DebuffText, "obeying", "Orden Absoluta", "{0} ya obedeció una vez: no vuelve a caer.");
                case "obeyed": return ("−{1}", VioletText, "obeying", "Orden Absoluta", "{2} golpea a {0} por {1}, sin saber por qué.");
                case "kings_will": return ("¡DE RODILLAS!", GoldText, "general", "Voluntad del Rey", "Los más débiles pierden su acción o caen desmayados.");
                case "checkmate": return ("¡JAQUE MATE!", GoldText, "general", "Jaque Mate", "{0} no tiene a dónde ir.");
                case "requiem": return ("¡Réquiem! {1}", BloodInk, "exhaust", "Réquiem", "Lo das todo: cada enemigo pierde {1} de vida.");
                case "from_the_start": return ("¡Una vez más!", GoldText, "hourglass", "Una Vez Más", "El combate vuelve a empezar para ti: {1} de vida y todas tus cartas de vuelta.");
                // cards
                case "memorized": return ("{1} memorizadas", ArcaneText, "cards", "Memorizar", "Las {1} próximas cartas que robes cuestan 0 ese turno.");
                case "bounty": return ("¡Recompensa! +{1}", GoldText, "coin", "Se Busca", "Cobras {1} de oro por {0}, y tu cartel vale más.");
                case "rest_now": return ("{1} de maná te esperan", ArcaneText, "hourglass", "En un Descanso", "El próximo turno empiezas con {1} de maná más.");
                case "gate": return ("Puerta {1}", BloodInk, "fury", "Las Ocho Puertas", "Abres la puerta número {1}: tu Fuerza se duplica.");
                case "dates_now": return ("¡Ahora!", GoldText, "calendar", "Reloj Parado", many ? "Tus {1} Citas se cumplen ahora, y siguen puestas." : "Tu Cita se cumple ahora, y sigue puesta.");
                case "mana_square": return ("+{1} de maná", ArcaneText, "mana", "Potencia", "Tu maná se multiplica por sí mismo: +{1}.");
                case "heads": return ("¡{1} caras!", GoldText, "coin_flip", "Tirar Hasta Ganar", many ? "{1} caras seguidas antes de la cruz." : "Una cara antes de la cruz.");
                case "heist": return ("¡Es tuya!", GoldText, "bag", "Robo del Siglo", "Al ganar el combate te llevas una reliquia al azar.");
                case "sent": return ("Envías {2}", VioletText, "cards", "Enviar la Carta", "{2} se agota: que la juegue otro.");
                case "good_news": return ("¡Buenas noticias!", GoldText, "cards", "¡Buenas Noticias!", "{1} cartas de cualquier clase entran en tu mano. Y una Herida, en tu descarte.");
                case "random_power": return ("{2}", VioletText, "status_buff", "Fruta Maldita", "Ahora tienes {2} en juego.");
                case "devil_fruit": return ("{2}", VioletText, "status_buff", "Fruta del Mar", "El combate empieza con {2} en juego.");
                case "mirror_deck": return ("+{1} copias", ArcaneText, "forged", "Barajar Dos Mazos", "{1} copias falsas entran en tu pila de robo.");
                case "fair": return ("{1} {2}", LuckInk, "wild", "Varita de Feria", "La varita da {1} {2}.");
                case "swap_piles": return ("¡Otra caja!", VioletText, "cards", "Caja Paradoja", many ? "{1} cartas de tu descarte son ahora tu mano." : "1 carta de tu descarte es ahora tu mano.");
                case "chaos_hand": return ("¡Caos total!", VioletText, "wild", "Caos Total", "{1} cartas de tu mano son otras, y este turno cuestan 0.");
                case "cycle": return ("Vuelve {2}", CatInk, "exhaust", "Ley del Ciclo", "{2} vuelve a tu mano y este turno cuesta 0.");
                case "grown": return ("{2}: {1}", GoldText, "status_buff", "{2}", "La próxima vez vale {1}.");
                // relics
                case "top": return (many ? "Robas {1}" : "Robas 1", GoldText, "draw", "Peonza Eterna", "Te quedaste sin cartas: la peonza sigue girando.");
                case "hundred_cups": return ("¡OTRO TURNO!", GoldText, "hourglass", "Cafetera de Cien Tazas", "Diez cartas en un turno: todo se mueve despacio menos tú.");
                case "couch": return ("+{1} de maná máximo", ArcaneText, "mana", "Sofá del Café", "Seis cartas distintas en un turno: +{1} de maná máximo.");
                case "lobsters": return ("También {2}", CatInk, "forged", "Pareja de Langostas", "La otra {2} de tu mano se juega con ella.");
                case "copy_eye": return ("Copia: {2}", BloodInk, "forged", "Ojo Copiador", "Tienes en la mano una copia falsa de {2}, que cuesta 0.");
                case "shadow": return ("Sombra: {2}", VioletText, "forged", "La Sombra", "Un clon: una copia falsa de {2} que cuesta 0.");
                case "forbidden_scroll": return ("Copia: {2}", VioletText, "forged", "Pergamino Prohibido", "Empiezas con una copia falsa de {2}, que cuesta 0.");
                case "three_eyes": return ("{2} ×2", LuckInk, "status_buff", "Pez de Tres Ojos", "Los números de {2} se duplican este combate.");
                case "forked": return ("+{1} de {2}", VioletText, "reaction", "Varita de Dos Puntas", "La otra punta aplica {1} de {2}.");
                case "bender": return ("¡Doble escudo! +{1}", IronText, "block", "Brazo Doblador", "Tu primer escudo del turno se dobla: +{1}.");
                case "saved_mana": return ("+{1} de maná", ArcaneText, "mana", "Maná Guardado", "El maná que guardaste vuelve: +{1}.");
                case "time_shield": return ("+{1} de vida", GoldText, "hourglass", "Escudo del Tiempo", "El tiempo da la vuelta: recuperas {1} de vida.");
                case "mantle": return ("¡Ni un rasguño!", GoldText, "asleep", "Manto Sagrado", "El primer golpe no te hace nada: {1} de daño que no llega.");
                case "sword": return ("¡CAE LA ESPADA!", BloodInk, "wound", "Espada Colgante", "La espada cae: te quedas en 1 de vida.");
                case "cat_collar": return ("¡Tilín!", GoldText, "heal", "Collar con Cascabel", "Un golpe fatal, y sigues con 1 de vida.");
                case "soul_gem": return ("¡La gema aguanta!", CatInk, "mana", "Gema del Alma", "La gema paga por ti: te quedan {1} de maná máximo.");
                case "nine_lives": return ("¡Otra vida!", GoldText, "heal", "Gato de Nueve Vidas", many ? "Te levantas con toda la vida. Te quedan {1}." : "Te levantas con toda la vida. Solo te queda 1.");
                case "form": return ("¡{2}!", GoldText, "form", "{2}", "Tres de su familia: ahora eres {2}.");
                default: return ("", Rgba.White, "ritual", "", "");
            }
        }

        private void LegendLight(UniqueEvent e, IRect? rect, float when)
        {
            void Everyone(Rgba[] light, int shakes = 2) { foreach (var r in enemyRects) combatFx.Impact(Mid(r), when + 0.1f, light); cues.Add(CombatCue.Hit, when + 0.1f, shakes); }
            switch (e.Kind)
            {
                case "requiem": Everyone(CombatFx.Blood); break;
                case "kings_will": combatFx.Sigil(HeroFeet, when, CombatFx.Gold); Everyone(CombatFx.Gold, 1); break;
                case "checkmate": case "obey": case "obeyed": case "obey_no": if (rect.HasValue) { combatFx.Impact(Mid(rect.Value), when, e.Kind == "checkmate" ? CombatFx.Gold : CombatFx.Violet); cues.Add(e.Kind == "obey" ? CombatCue.Debuff : CombatCue.Hit, when); } break;
                case "form": case "hundred_cups": case "from_the_start": case "nine_lives": case "soul_gem": case "time_shield": case "couch": combatFx.Sigil(HeroFeet, when, CombatFx.Gold); combatFx.Rise(HeroArea, when, CombatFx.Gold); cues.Add(CombatCue.Buff, when); break;
                case "gate": case "sword": case "lg_losehp": combatFx.Rise(HeroArea, when, CombatFx.Blood, true); break;
                case "lg_mana": case "lg_maxmana": case "lg_draw": case "saved_mana": case "mana_square": case "memorized": case "rest_now": case "top": case "mirror_deck": combatFx.Rise(HeroArea, when, CombatFx.Cyan); break;
                case "lg_weak": case "lg_vulnerable": case "lg_poisonall": case "lg_poisontimes": case "lg_fire": case "lg_water": case "lg_earth": case "lg_air": case "lg_anyelement": case "lg_elementtimes":
                    foreach (var r in enemyRects) combatFx.Impact(Mid(r), when, e.Kind.StartsWith("lg_poison", StringComparison.Ordinal) ? CombatFx.Toxic : e.Kind == "lg_fire" ? CombatFx.Ember : e.Kind == "lg_water" ? CombatFx.Cyan : CombatFx.Violet); break;
                case "random_power": case "devil_fruit": case "chaos_hand": case "swap_piles": case "cycle": case "shadow": case "copy_eye": case "forbidden_scroll": combatFx.Sigil(HeroFeet, when, CombatFx.Violet); break;
                default: combatFx.Rise(HeroArea, when, CombatFx.Gold); break;
            }
            if (e.Kind == "form") { var form = LegendContent.Families.FirstOrDefault(f => f.Form == e.Text); if (form != null) banners.Add("form", form.Form, form.Text, when, 2.4f); }
            if (e.Kind.StartsWith("lg_", StringComparison.Ordinal)) foreach (var p in state.InPlay) if (p.Name == e.Text) { powerBar.Flash(p.Id); break; }
        }
    }
}
