using System;
using System.Collections.Generic;
using System.Linq;
using LastWish.Domain;

namespace LastWish.Presentation
{
    /// <summary>What the cards and relics of Domain UniqueContent show in the fight: a label, a light and a history line for each
    /// thing they do by themselves (<see cref="CombatState.UniqueEvents"/>), the enemy that acts in the middle of a play, the
    /// hand cards that change, the captive of the Jaula Vacía beside the hero and the charged element of the Termómetro Loco.</summary>
    public sealed partial class CombatScene
    {
        private static readonly Rgba ArcaneText = new Rgba(143, 241, 255), VioletText = new Rgba(199, 155, 255), GoldText = new Rgba(255, 214, 90), WoundText = new Rgba(255, 110, 96);
        private EnemyAnimator ally; private bool allyTried; private int fallenTold;
        /// <summary>HP a comet, the ally… took from each enemy at the start of the turn (shown when it lands, like fused powers).</summary>
        private const float CometFlight = 0.4f;

        /// <summary>Label, colour, status icon, history title and history line of an event ({0}: the enemy, {1}: the amount, {2}: the text).</summary>
        private static (string label, Rgba ink, string icon, string title, string line) UniqueText(UniqueEvent e)
        {
            switch (e.Kind)
            {
                case "comet": return ("¡Cometa!", VioletText, "comet", "Cometa Lejano", "Cae sobre {0}: −{1} de vida.");
                case "rune": return ("¡Runa!", VioletText, "rune", "Runa Trampa", "Estalla cuando {0} va a atacar: −{1} de vida.");
                case "cloak": return ("¡Arde!", new Rgba(255, 170, 80), "fire", "Envolverse en Llamas", "{0} te golpea y se quema: −{1} de vida.");
                case "cloak_out": return ("Te quemas", new Rgba(255, 170, 80), "fire", "Envolverse en Llamas", "Nadie te golpeó: pierdes {1} de vida.");
                case "banner": return ("Estandarte −{1}", StrengthText, "banner", "Estandarte Clavado", "{0} golpea el estandarte: −{1}.");
                case "banner_fall": return ("¡Cae el estandarte!", WoundText, "banner", "Cae el estandarte", "Pierdes la Fuerza que te daba.");
                case "debt": return ("Deuda de Sangre", WoundText, "debt", "Deuda de Sangre", "No murió nadie: la deuda te cuesta {1} de vida.");
                case "debt_paid": return ("¡Deuda saldada!", HealText, "debt", "Deuda de Sangre", "Ha caído un enemigo: no debes nada.");
                case "forge": return ("¡Forjada! +{1}", GoldText, "strength", "Forjar en Combate", "{2} hace {1} de daño más todo el combate.");
                case "pocket": return ("Al bolsillo", ArcaneText, "hand_cards", "Bolsillo Dimensional", "Guardas {1} cartas para tu próximo turno.");
                case "pocket_back": return ("¡Vuelven!", ArcaneText, "hand_cards", "Bolsillo Dimensional", "Vuelven a tu mano {1} cartas guardadas.");
                case "familiar": return ("Familiar", VioletText, "ritual", "Familiar de Ceniza", "Aplica {1} de {2} a {0}.");
                case "swap_life": return ("¡Intercambio!", VioletText, "heal", "Intercambio Astral", "Cambias tu porcentaje de vida con {0}.");
                case "turn_back": return ("+{1} de vida", HealText, "hourglass", "Volver Atrás", "Tu vida vuelve a ser la de hace 2 turnos: +{1}.");
                case "learned": return ("¡Aprendida!", VioletText, "cards", "Libro de Monstruos", "Aprendes {2} de {0}: es una carta tuya este combate.");
                case "trap": return ("¡Trampa! {1}", StrengthText, "spoil", "Carta Trampa", "Salta al descartarla: {1} de daño a un enemigo al azar.");
                case "bluff_hit": return ("¡Farol!", GoldText, "cards", "Farol", "Sale {2}: se juega gratis.");
                case "bluff_miss": return ("Farol fallido", DebuffText, "cards", "Farol", "Sale {2}: la descartas.");
                case "steal": return ("+{1} Fuerza robada", StrengthText, "strength", "Manos Largas", "Le robas {1} de Fuerza a {0}.");
                case "loot": return ("¡Desvalijado!", GoldText, "bag", "Desvalijar", "La recompensa del combate trae una carta más, Rara o mejor.");
                case "thirteen": return ("¡TRECE!", WoundText, "combo", "Número Trece", "La carta número 13: {1} de daño a todos.");
                case "ghost": return ("{2}", ArcaneText, "ethereal", "Huella Fantasma", "Se repite sola: {2}.");
                case "exact": return ("¡JUSTO!", GoldText, "mana", "Golpe Justo", "{0} cae en 0 exacto: recuperas todo tu maná.");
                case "die": return ("Dado: {1}", GoldText, "clover", "Dado del Destino", "Sale un {1}. " + DieText(e.Amount.Count(), e.Text));
                case "stolen_turn": return ("¡Turno robado!", GoldText, "hourglass", "Turno Robado", "Juegas otro turno.");
                case "rag_doll": return ("¡Muñeco de Trapo!", VioletText, "status_debuff", "Muñeco de Trapo", "El perjuicio se lo queda {0}.");
                case "doomed_mail": return ("¡Aún en pie!", GoldText, "block", "Cota del Condenado", "Tu escudo se rompe y te quedas en 1 de vida.");
                case "broken_scale": return ("−{1} de oro", GoldText, "coin", "Balanza Rota", "Pagas {1} de oro por seguir con vida.");
                case "ally": return ("{2}", ArcaneText, "attack_2", "Jaula Vacía", "{2} golpea a {0}: −{1} de vida.");
                case "foreign_deck": return ("Baraja de Otro", VioletText, "cards", "Baraja de Otro", "{2}");
                default: return ComboText(e);
            }
        }

        private static string DieText(int roll, string worth)
        {
            var at = worth.IndexOf('·'); var (shield, mana) = at < 0 ? ("8", "2") : (worth.Substring(0, at), worth.Substring(at + 1));
            switch (roll)
            {
                case 1: return "Pierdes 6 de vida."; case 2: return "Descartas una carta."; case 3: return "Ganas " + shield + " de escudo."; case 4: return "Robas 2 cartas.";
                case 5: return "+" + mana + " de maná."; default: return "Ganas " + shield + " de escudo, robas 2 y +" + mana + " de maná.";
            }
        }

        private static string Fill(string text, UniqueEvent e, string enemy)
        {
            var words = e.Text;
            if (e.Kind == "familiar" && Enum.TryParse<ElementKind>(e.Text, out var element)) words = ElementPreview.Name(element);
            if (e.Kind == "foreign_deck") { var two = e.Text.Split('|'); words = two.Length == 2 ? "Este combate, " + two[0] + " es " + two[1] + "." : e.Text; }
            if (e.Kind == "polymorph" || e.Kind == "wild") words = PairText(e);
            var (amount, own) = BreakerWords(e); if (e.Kind == "rule" || e.Kind == "relic_lent") words = own;
            return text.Replace("{0}", enemy).Replace("{1}", amount.Length > 0 ? amount : e.Amount.ToString()).Replace("{2}", words);
        }

        private bool Later(int at)
        {
            for (var k = at + 1; k < state.UniqueEvents.Count; k++) if (state.UniqueEvents[k].Kind == state.UniqueEvents[at].Kind && state.UniqueEvents[k].TurnStart == state.UniqueEvents[at].TurnStart) return true;
            return false;
        }

        /// <summary>Labels, lights and history lines of the events: the ones of the play or of the enemies' turn at
        /// <paramref name="at"/>, the ones of the hero's new turn from <paramref name="turnStartAt"/>.</summary>
        private void ShowUnique(float at, float turnStartAt, IReadOnlyList<EnemyState> before = null, Func<string, float?> actedAt = null)
        {
            int early = 0, late = 0;
            for (var n = 0; n < state.UniqueEvents.Count; n++)
            {
                var e = state.UniqueEvents[n]; if (e.Kind == "multi" && Later(n)) continue;   // only where it ends up
                var (label, ink, icon, title, line) = UniqueText(e);
                if (title.Length == 0) continue; title = Fill(title, e, "");
                if (e.Kind == "soldiers_strike") { log.Effect(state.Turn - 1, icon, title, new[] { Fill(line, e, "") }, StruckByLegion()); continue; }   // it is said over each enemy
                var fell = e.Kind == "soldier_falls" && fallenTold > 0; if (fell) fallenTold--;   // he has been seen to fall, with that blow
                var name = e.EnemyId.Length > 0 ? NameOfEnemy(e.EnemyId) : "";
                var when = e.TurnStart ? turnStartAt + 0.22f * late++ : (actedAt != null && e.EnemyId.Length > 0 ? actedAt(e.EnemyId) : null) ?? at + 0.12f * early++;
                IRect? rect = e.EnemyId.Length > 0 ? RectOf(e.EnemyId, before) : null;
                var onHero = !rect.HasValue || e.Kind == "steal" || e.Kind == "banner";
                if (label.Length > 0 && !fell)
                {
                    if (onHero) HeroRow(Fill(label, e, name), ink, when, icon);
                    else foreach (var foe in state.Enemies) if (foe.Id == e.EnemyId) { EnemyRow(foe, rect.Value, Fill(label, e, name), ink, when, icon); break; }
                }
                log.Effect(state.Turn - (e.TurnStart || before == null ? 0 : 1), icon, title, new[] { Fill(line, e, name) }, null);
                if (!fell) UniqueLight(e, rect, when);
                if (e.Kind == "thirteen") powerBar.Flash("r_numero_trece");
                if (e.Kind == "ghost") powerBar.Flash("r_huella_fantasma");
                if (e.Kind == "familiar") powerBar.Flash("mg_familiar_de_ceniza");
                if (e.Kind == "stolen_turn") banners.Add("buff", "¡Turno robado!", "Juegas otra vez. Los enemigos actuarán dos veces después.", 0.1f);
                if (e.Kind == "ally") ally?.Play("attack", Math.Max(0f, when - 0.3f));
            }
        }

        /// <summary>What happened as the fight began (the echo of the last one, the Multi she starts with, the first rule), once everybody is in their place.</summary>
        private void ShowOpening()
        {
            var opening = state.UniqueEvents.ToList(); if (opening.Count == 0 || state.Turn > 1) return;
            Soon(0.15f, () => { if (state.UniqueEvents.SequenceEqual(opening)) ShowUnique(0.1f, 0.1f); });
        }

        private IRect? RectOf(string id, IReadOnlyList<EnemyState> before)
        {
            if (before == null) return RectOfEnemy(id);
            for (var i = 0; i < before.Count && i < enemyRects.Count; i++) if (before[i].Id == id) return enemyRects[i];
            return null;
        }

        /// <summary>The light of an event: what falls from the sky, what flies from the hero, what rises round her.</summary>
        private void UniqueLight(UniqueEvent e, IRect? rect, float when)
        {
            switch (e.Kind)
            {
                case "comet" when rect.HasValue:
                    combatFx.Bolt((rect.Value.CenterX - 190, -30), Mid(rect.Value), when + CometFlight, CometFlight, CombatFx.Violet);
                    combatFx.Impact(Mid(rect.Value), when + CometFlight, CombatFx.Warm); cues.Add(CombatCue.Hit, when + CometFlight, 2); break;
                case "rune" when rect.HasValue: combatFx.Impact(Mid(rect.Value), when, CombatFx.Violet); break;
                case "cloak" when rect.HasValue: combatFx.Bolt(HeroChest, Mid(rect.Value), when + 0.2f, 0.2f, CombatFx.Warm); combatFx.Impact(Mid(rect.Value), when + 0.2f, CombatFx.Warm); break;
                case "familiar" when rect.HasValue: combatFx.Bolt(CastFrom, Mid(rect.Value), when + 0.24f, 0.24f, CombatFx.Violet); break;
                case "ally" when rect.HasValue:
                    combatFx.Bolt((AllyAt.x + 30, AllyAt.y - 70), Mid(rect.Value), when + 0.25f, 0.25f, CombatFx.Cyan); combatFx.Slash(rect.Value, when + 0.25f, CombatFx.Cyan); cues.Add(CombatCue.Hit, when + 0.25f, 1); break;
                case "exact": case "loot": case "forge": case "bluff_hit": combatFx.Rise(HeroArea, when, CombatFx.Gold); cues.Add(CombatCue.Buff, when); break;
                case "turn_back": case "swap_life": combatFx.Sigil(HeroFeet, when, CombatFx.Cyan); combatFx.Rise(HeroArea, when, CombatFx.Cyan); break;
                case "stolen_turn": combatFx.Sigil(HeroFeet, when, CombatFx.Gold); break;
                case "ghost": combatFx.Rise(HeroArea, when, CombatFx.Cyan); break;
                case "doomed_mail": combatFx.Shield(HeroFront, when, CombatFx.ShieldMode.Break); break;
                case "broken_scale": combatFx.Rise(HeroArea, when, CombatFx.Gold); break;
                case "debt": case "cloak_out": case "banner_fall": combatFx.Rise(HeroArea, when, CombatFx.Blood, true); break;
                case "rag_doll" when rect.HasValue: combatFx.Bolt(HeroChest, Mid(rect.Value), when + 0.22f, 0.22f, CombatFx.Curse); break;
                default: ComboLight(e, rect, when); break;
            }
        }

        /// <summary>Verdugo Impaciente: the enemy that survived plays its move at once, with its blows on the hero.</summary>
        private void ShowInstant(PlayResult result, IReadOnlyList<EnemyIntent> planned, float delay)
        {
            if (result.Instant.Count == 0) return;
            var at = delay + 0.45f; var blows = new List<Blow>(); Big lostTotal = 0; float? wound = null;
            foreach (var action in result.Instant)
            {
                var v = ViewOf(action.Index);
                if (!v.HasValue) continue;
                var intent = v.Value < planned.Count && !action.Stunned ? planned[v.Value] : EnemyPatterns.Stunned(1);
                var (icon, title, detail) = ActionBanners.Describe(Game.Data.Glossary, E(v.Value).Definition.Name, intent, action);
                banners.Add(icon, title, detail, delay);
                (float, float)? from = v.Value < enemyRects.Count ? Mid(enemyRects[v.Value]) : ((float, float)?)null;
                var times = new[] { at };
                if (enemyAnims.TryGetValue(v.Value, out var anim) && !anim.Dead)
                {
                    var name = anim.Sheet.AnimationForMove(action.MoveId, intent.Kind == IntentKind.Attack ? "attack" : "cast");
                    if (Array.IndexOf(anim.Sheet.Terminal, name) < 0) anim.Play(name, at, Math.Max(1, action.Hits.Count));
                    var strikes = anim.StrikeTimes(name, Math.Max(1, action.Hits.Count)).Select(t => at + t).ToArray();
                    if (strikes.Length > 0) times = strikes;
                    foreach (var t in times) cues.AddNamed(StrikeSound(anim.Sheet, name), t);
                }
                Big lostNow = 0;
                for (var j = 0; j < action.Hits.Count; j++)
                {
                    var t = times[Math.Min(j, times.Length - 1)]; var lost = action.Hits[j];
                    blows.Add(new Blow(t, lost, from)); lostTotal += lost; lostNow += lost;
                    if (lost <= 0) continue;
                    wound = wound ?? t;
                    if (playerRect.HasValue) fx.AddHitFlash(playerRect.Value, lost, (j - (action.Hits.Count - 1) / 2f) * NumberStep, t, false, true);
                }
                AnnounceExtras(action, times[times.Length - 1], from);
                log.Enemy(state.Turn, icon, title, detail, lostNow, E(v.Value).Definition.Name, Array.Empty<LogTarget>());
                at = times[times.Length - 1] + 0.4f;
            }
            if (lostTotal > 0 && wound.HasValue) HurtHero(wound.Value, state.Hp <= 0);
            HeroBlows(blows, false);
        }

        /// <summary>Hand cards that became others (Comodín, Identidad Falsa, Forjar): the new one takes the place of the old one.</summary>
        private void MoveChangedCards()
        {
            foreach (var (from, to) in state.HandChanges)
            {
                if (!motion.TryGetValue(from, out var pose)) continue;
                motion.Remove(from); deals.Remove(from); motion[to] = pose;
                var gilt = false; foreach (var g in state.CardsGilded) gilt |= ReferenceEquals(g.to, to);
                bursts.Burst(pose.X, pose.Y - 40, gilt ? 14 : 10, gilt ? CardDeal.TrailGold : CardDeal.Trail, (40f, 160f), null, (0.25f, 0.55f), (1.5f, 2.5f), ParticleStyle.Spark, 3.0f, 0f, 30f);
            }
        }

        // ------------------------------------------------------------------ the captive of the Jaula Vacía
        private static readonly (float x, float y) AllyAt = (122, 300);

        private void UpdateAlly(float dt)
        {
            if (state.Ally == null) return;
            if (!allyTried)
            {
                allyTried = true;
                var sheet = Art.SheetForEnemy(state.Ally.Definition.Name);
                if (sheet != null) ally = new EnemyAnimator(sheet, 71, 0.6f);
                banners.Add("buff", "¡" + state.Ally.Definition.Name + " pelea a tu lado!", "Jaula Vacía: al acabar cada uno de tus turnos golpea a un enemigo al azar (" + state.Ally.Damage + " de daño).", 0.6f);
            }
            ally?.Update(dt);
        }

        /// <summary>It stands behind her, facing the enemies.</summary>
        private void DrawAlly(Canvas canvas) => ally?.DrawMirrored(canvas, Art, AllyAt);

        // ------------------------------------------------------------------ Termómetro Loco
        private static readonly IRect ChargeRect = new IRect(118, 578, 46, 36);

        private void DrawCharge(Canvas canvas)
        {
            var element = state.ChargedElement;
            if (!element.HasValue) return;
            var ink = ElementPreview.Ink(Game.Data.Glossary, element.Value); var pulse = 0.5 + 0.5 * Math.Sin(fxTime * 4);
            Glows.Draw(canvas, Art, ChargeRect.CenterX, ChargeRect.CenterY, 34, Glows.Scaled(ink, 0.25 + 0.2 * pulse));
            PixelUi.Panel(canvas, Art, ChargeRect);
            var icon = Art.Icon(ElementPreview.Icon(element.Value));
            if (icon.Valid) canvas.BlitRect(icon, new RectF(ChargeRect.X + 4, ChargeRect.CenterY - icon.H / 2, icon.W, icon.H), Rgba.White);
            Txt.OutlinedAt(canvas, Fonts.Get(14), "×2", Anchor.MidRight, ChargeRect.Right - 5, ChargeRect.CenterY, ink);
        }

        private TooltipContent ChargeTooltip()
        {
            var element = state.ChargedElement;
            if (!element.HasValue || !ChargeRect.Contains(mouse.x, mouse.y)) return null;
            var next = ElementPreview.Order[((int)element.Value + 1) % 4];
            return new TooltipContent("Termómetro Loco") { Icon = ElementPreview.Icon(element.Value), Lines = new List<string> {
                "Elemento cargado este turno: " + ElementPreview.Name(element.Value) + ". Tus cartas aplican el doble.", "Próximo turno: " + ElementPreview.Name(next) + "." } };
        }
    }
}
