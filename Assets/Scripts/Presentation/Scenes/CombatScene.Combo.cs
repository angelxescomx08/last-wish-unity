using System.Collections.Generic;
using LastWish.Domain;

namespace LastWish.Presentation
{
    /// <summary>What the cards and relics of Domain ComboContent show in the fight: the label, light and history line of each
    /// <see cref="UniqueEvent"/> of theirs, and the banner of a fight won by other means.</summary>
    public sealed partial class CombatScene
    {
        private static readonly Rgba BloodInk = new Rgba(255, 92, 92), EmberInk = new Rgba(255, 170, 80);

        /// <summary>Like <see cref="UniqueText"/>: label, colour, icon, history title and line ({0}: the enemy, {1}: the amount, {2}: the text).</summary>
        private static (string label, Rgba ink, string icon, string title, string line) ComboText(UniqueEvent e)
        {
            switch (e.Kind)
            {
                case "win_seals": return ("¡LOS CINCO SELLOS!", GoldText, "seal", "Los Cinco Sellos", "Los tienes todos en la mano: ganas el combate.");
                case "win_conjunction": return ("¡GRAN CONJUNCIÓN!", VioletText, "conjunction", "Gran Conjunción", "Has provocado las 6 reacciones: ganas el combate.");
                case "win_dawn": return ("¡AMANECE!", GoldText, "dawn", "Esperar al Alba", "Sigues en pie al amanecer: ganas el combate.");
                case "seals": return ("5 Sellos en tu mazo", GoldText, "seal", "Los Cinco Sellos", "5 Sellos entran en tu pila de robo. Júntalos en la mano.");
                case "chain": return ("{2}", GoldText, "chain", "Cadena", "La siguiente carta de la cadena ya está contigo: {2}.");
                case "wish": return ("Último Deseo", VioletText, "ritual", "Último Deseo", "{1} de daño a todos.");
                case "sword_back": return ("Vuelve a tu mano", ArcaneText, "attack_3", "La Inquebrantable", "La espada vuelve a tu mano.");
                case "hatch": return ("¡Nace el Dragón!", EmberInk, "heat", "Huevo de Dragón", "El huevo se abre: tienes un Dragón en la mano.");
                case "deja_vu": return ("Déjà Vu ×{1}", ArcaneText, "hourglass", "Déjà Vu", "Se repiten {1} cartas de tu turno anterior.");
                case "fifth": return ("¡Otra vez!", VioletText, "reaction", "Quinto Elemento", "La última reacción se repite en {0}.");
                case "spiral": return ("Espiral: {1}", VioletText, "damage", "Espiral Arcana", "La próxima vez hará {1} de daño base y costará 1 más.");
                case "streak": return ("¡Cara! {1}", GoldText, "coin_flip", "Racha", "Sale cara: vuelve a tu mano con {1} de daño base.");
                case "streak_end": return ("Cruz", DebuffText, "coin_flip", "Racha", "Sale cruz: la racha termina y va al descarte.");
                case "coin_heads": return ("¡Cara!", GoldText, "coin_flip", "Moneda al Aire", "Sale cara: tu siguiente carta se lanza {1} veces más.");
                case "coin_tails": return ("Cruz: robas 1", GoldText, "coin_flip", "Moneda al Aire", "Sale cruz: robas 1 carta.");
                case "poker": return ("¡{2}!", GoldText, "cards", "Mano de Póker", "{2}: −{1} de vida para {0}.");
                case "cut": return ("Pila de robo: {1}", ArcaneText, "deck", "Cortar la Baraja", "Tu descarte es ahora tu pila de robo: {1} cartas.");
                case "dealer": return ("+{1} de maná", GoldText, "mana", "Guantes de Crupier", "Tu pila de robo se vacía: +{1} de maná.");
                case "thirst": return ("¡Más sed! +{1}", BloodInk, "strength", "Hoja Sedienta", "Ha matado: hace {1} de daño más el resto de la partida.");
                case "blood_coin": return ("−{1} de vida", BloodInk, "debt", "Moneda de Sangre", "Pagas {1} de vida por el maná que falta.");
                case "shared_pain": return ("Dolor Compartido", BloodInk, "shared_pain", "Dolor Compartido", "Todos los enemigos reciben {1} de daño.");
                case "tutor": return ("{2}", ArcaneText, "draw", "Corazonada", "Traes a tu mano {2}.");
                case "mirror": return ("Copia: {2}", ArcaneText, "cards", "Reflejo Roto", "Copias {2}: la copia se agotará al jugarla.");
                case "shortcut": return ("{2}: −{1}", ArcaneText, "mana", "Atajo", "{2} cuesta {1} menos el resto del combate.");
                case "burn_ships": return ("{1} cartas al fuego", EmberInk, "exhaust", "Quemar las Naves", "Se agotan {1} cartas de tu descarte.");
                case "false_key": return ("¡Llave Falsa!", GoldText, "unplayable", "Llave Falsa", "Juegas la carta sin cumplir su condición.");
                case "phoenix": return ("¡Renace!", EmberInk, "heat", "Fénix de Papel", "{2} vuelve a tu mano en lugar de agotarse.");
                case "offering": return ("{2}", VioletText, "ritual", "Ofrenda Previa", "Empiezas el combate con {2} en juego.");
                case "sand": return ("La arena cobra", BloodInk, "hourglass", "Arena Contada", "Pierdes {1} de vida.");
                default: return StrategyText(e);
            }
        }

        private void ComboLight(UniqueEvent e, IRect? rect, float when)
        {
            switch (e.Kind)
            {
                case "win_seals": case "win_dawn": case "win_conjunction":
                    var light = e.Kind == "win_conjunction" ? CombatFx.Violet : CombatFx.Gold;
                    combatFx.Sigil(HeroFeet, when, light); combatFx.Rise(HeroArea, when, light);
                    for (var i = 0; i < enemyRects.Count; i++)
                    {
                        var at = when + 0.35f + 0.1f * i; var mid = Mid(enemyRects[i]);
                        combatFx.Bolt((mid.x, -40), mid, at, 0.3f, light); combatFx.Impact(mid, at, light); cues.Add(CombatCue.Hit, at, 2);
                    }
                    var (_, _, _, title, line) = ComboText(e); banners.Add("buff", title, line, 0.1f);
                    break;
                case "wish":
                    foreach (var r in enemyRects) { combatFx.Bolt((r.CenterX, -30), Mid(r), when + 0.3f, 0.3f, CombatFx.Violet); combatFx.Impact(Mid(r), when + 0.3f, CombatFx.Violet); }
                    cues.Add(CombatCue.Hit, when + 0.3f, 2); powerBar.Flash("t_ultimo_deseo"); break;
                case "shared_pain": foreach (var r in enemyRects) combatFx.Impact(Mid(r), when + 0.1f, CombatFx.Blood); break;
                case "poker": case "fifth": if (rect.HasValue) combatFx.Impact(Mid(rect.Value), when, e.Kind == "poker" ? CombatFx.Gold : CombatFx.Violet); break;
                case "hatch": case "phoenix": combatFx.Rise(HeroArea, when, CombatFx.Warm); cues.Add(CombatCue.Buff, when); break;
                case "seals": case "streak": case "coin_heads": case "chain": case "thirst": case "dealer": case "false_key":
                    combatFx.Rise(HeroArea, when, CombatFx.Gold); cues.Add(CombatCue.Buff, when); break;
                case "deja_vu": combatFx.Sigil(HeroFeet, when, CombatFx.Cyan); break;
                case "offering": combatFx.Sigil(HeroFeet, when, CombatFx.Violet); break;
                case "sword_back": combatFx.Rise(HeroArea, when, CombatFx.Cyan); break;
                case "coin_tails": combatFx.Rise(HeroArea, when, CombatFx.Gold); break;
                case "blood_coin": case "sand": combatFx.Rise(HeroArea, when, CombatFx.Blood, true); break;
                default: StrategyLight(e, rect, when); break;
            }
        }
    }
}
