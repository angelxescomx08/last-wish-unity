using System;
using System.Collections.Generic;
using System.Linq;
using LastWish.Domain;

namespace LastWish.Presentation
{
    /// <summary>What the cards and relics of Domain StrategyContent show in the fight: the label, light and history line of each
    /// <see cref="UniqueEvent"/> of theirs, the enemy that becomes another one (Polimorfia), and the cards that ask the player to choose.</summary>
    public sealed partial class CombatScene
    {
        private static readonly Rgba IceText = new Rgba(150, 225, 255), IronText = new Rgba(226, 214, 190);

        /// <summary>Like <see cref="UniqueText"/>. An empty label: only the history tells it (the "+N" of the hero's statuses is already on screen).</summary>
        private static (string label, Rgba ink, string icon, string title, string line) StrategyText(UniqueEvent e)
        {
            var many = e.Amount != 1;
            switch (e.Kind)
            {
                // El Grimorio, Relojería
                case "ink": return ("Escrito: {2}", VioletText, "quill", "Tu Página", "Escribes en tu Página: {2}" + (many ? " (×{1})." : "."));
                case "dry_ink": return ("Sin Página: escudo", ArcaneText, "quill", "Tinta", "No tienes una Página con sitio: la tinta te da escudo y sigue en tu mazo.");
                case "page": return (many ? "¡Eco ×{1}!" : "", VioletText, "quill", "Página en Blanco", many ? "Tu Página se lee: los Ecos la leen {1} veces." : "Tu Página hace lo que tiene escrito.");
                case "grimoire": return ("¡Se lee sola!", VioletText, "quill", "Grimorio Viviente", "Tu Página se lee sola y gratis.");
                case "double_dates": return ("Citas: {1}", GoldText, "calendar", "Cita Doble", "Ahora tienes {1} Citas pendientes.");
                case "marked_day": return ("¡EL DÍA SEÑALADO!", GoldText, "calendar", "El Día Señalado", "{1} Citas el mismo turno: cada una ocurre 3 veces.");
                case "date_mana": return ("Cita: +{1} de maná", ArcaneText, "calendar", "Cita", "Tu carta llega: +{1} de maná y robas {1}.");
                case "date_block": return ("Cita: {1} de escudo", ArcaneText, "calendar", "Cita", "Llega tu escudo: {1}.");
                case "date_meteor": return ("¡Meteoro! {1}", EmberInk, "calendar", "Meteoro Perezoso", "Por fin cae: {1} de daño a todos.");
                case "date_card": return ("Cita: {2}", GoldText, "calendar", "Reloj de Cuco", "Se juega sola: {2}.");
                case "cuckoo": return ("{2}: en {1} turnos", GoldText, "calendar", "Reloj de Cuco", "{2} se jugará sola y gratis dentro de {1} turnos.");
                // Invierno
                case "blizzard": return ("¡Ventisca!", IceText, "frozen", "Ventisca Eterna", "{0} se congela y moja a los demás.");
                case "shatter": return ("¡AÑICOS! {1}", IceText, "frozen", "Hacer Añicos", "{0} se rompe: −{1} de vida.");
                case "snowman": return ("Robas {1}", IceText, "frozen", "Muñeco de Nieve", "El hielo le quita la acción a un enemigo: robas {1}.");
                // Magia Salvaje
                case "polymorph": return ("¡Polimorfia!", VioletText, "wild", "Polimorfia", "{2}.");
                case "crazy_numbers": return ("¡Números locos!", VioletText, "wild", "Números Locos", "Cambian los números de tus cartas de la mano.");
                case "wild": return ("{2}", VioletText, "wild", "Magia Salvaje", "Este combate, {2}.");
                case "funhouse": return ("{2} ×3", VioletText, "wild", "Espejo de Feria", "Los números de {2} se triplican este combate.");
                // Números Rojos
                case "owe": return ("", BloodInk, "tab", "Maná a deber", "Quedas a deber {1} de maná.");
                case "tab_book": return ("Robas {1}", GoldText, "tab", "Libreta de Fiado", "Primera deuda del turno: robas {1}.");
                case "blood_quill": return ("Deuda: −{1} de vida", BloodInk, "quill", "Pluma de Sangre", "Pagas tu deuda con {1} de vida.");
                case "debt_mana": return ("Deuda: −{1} de maná", BloodInk, "tab", "Maná a deber", "Pagas {1} de maná de lo que debías.");
                case "bankrupt": return ("¡BANCARROTA!", BloodInk, "tab", "Bancarrota", "Terminas el turno debiendo {1} de maná: lo pagas con la vida.");
                case "seize": return ("¡Embargo! {1}", GoldText, "tab", "Embargo", "Tu deuda se convierte en {1} de daño a todos.");
                // El Arsenal
                case "equip": return ("Equipada: {2}", IronText, "weapon", "Arma equipada", "Llevas {2}.");
                case "arms_mistress": return ("Armas: {1}", GoldText, "weapon", "Maestra de Armas", "Llevas {1} Armas a la vez.");
                case "throw_weapon": return ("¡Vuela! {1}", IronText, "weapon", "Cambiar de Arma", "La que sueltas sale volando: {1} de daño a un enemigo al azar.");
                case "reap": return ("¡Siega!", GoldText, "weapon", "Guadaña", "{0} cae: robas 1" + (e.Amount > 0 ? " y los {1} de daño que sobran pasan a otro." : "."));
                // El Martirio
                case "wound": return ("+{1} Herida" + (many ? "s" : ""), BloodInk, "wound", "Herida", many ? "Entran {1} Heridas en tu mazo de este combate." : "Entra 1 Herida en tu mazo de este combate.");
                case "stitches": return ("Heridas cosidas: {1}", HealText, "wound", "Costuras", "Agotas {1} Herida" + (many ? "s" : "") + " de tu mano.");
                case "scar_pride": return ("¡Orgullo!", StrengthText, "wound", "Orgullo de Cicatrices", "Robas una Herida: +{1} de Fuerza.");
                case "oath_dagger": return ("¡Juramento! {1}", BloodInk, "strength", "Daga del Juramento", "Tu sangre la paga {0}: −{1} de vida.");
                // La Carga
                case "charge": return ("", GoldText, "charge", "Carga", "Guardas {1} de Carga.");
                case "release": return ("¡SUELTA {1}!", GoldText, "charge", "Soltar el Golpe", "Sueltas el doble de tu Carga: {1} de daño más.");
                case "breath": return ("Carga +{1}", GoldText, "charge", "Aguantar la Respiración", "No golpeaste a nadie: tu Carga crece {1}.");
                case "judgment": return ("¡JUICIO! {1}", GoldText, "charge", "Golpe del Juicio", "Tu Carga cae sobre todos: {1} de daño a cada uno.");
                // La Legión
                case "soldiers": return ("", IronText, "soldier", "Soldados", many ? "Llegan {1} Soldados." : "Llega 1 Soldado.");
                case "soldiers_strike": return ("Soldados: {1}", IronText, "soldier", "Soldados", "Tus Soldados quitan {1} de vida.");
                case "soldier_falls": return ("Cae un Soldado", BloodInk, "soldier", "Soldados", "Un Soldado se pone delante: para {1} y cae.");
                case "soldiers_charge": return ("¡A la Carga! ×{1}", GoldText, "soldier", "¡A la Carga!", "Golpean tus {1} Soldados.");
                case "queen": return ("¡Se levanta!", VioletText, "soldier", "La Última Reina", "{0} se levanta como Soldado tuyo.");
                // La Falsificadora
                case "forge_copy": return ("Copia: {2}", ArcaneText, "forged", "Copia Barata", "Tienes en la mano una copia falsa de {2}.");
                case "fake_bill": return ("Copia: {2}", ArcaneText, "forged", "Billete Falso", "Empiezas con una copia falsa de {2}.");
                case "reprint": return ("¡Como nueva!", ArcaneText, "forged", "Imprenta de Bolsillo", "La copia falsa no se agota: va a tu descarte.");
                case "masterpiece": return ("¡Obra Maestra!", GoldText, "forged", "Obra Maestra", "{1} cartas de tu mano son ahora copias falsas de {2}.");
                // La Bestia, support and the other relics
                case "beast": return (e.Amount >= StrategyContent.BeastWhole ? "¡LA BESTIA DESPIERTA!" : "Algo despierta en ti…", BloodInk, "beast", "La Bestia",
                    e.Amount >= StrategyContent.BeastWhole ? "Llevas sus 5 piezas: cuestan 0 y vuelven a tu mano cada turno. Tus Ataques golpean una vez más." : "Llevas {1} piezas distintas: tus Ataques golpean una vez más por la mitad de su daño.");
                case "ash_urn": return ("+{1} de maná", EmberInk, "exhaust", "Urna de Cenizas", "Dos cartas agotadas más: +{1} de maná y robas {1}.");
                case "music_box": return ("♪ Otra vez ♪", GoldText, "ritual", "Caja de Música", "Las reliquias del principio del combate actúan otra vez.");
                case "knot": return ("{2}: hasta luego", ArcaneText, "hand_cards", "Nudo en el Pañuelo", "{2} vuelve en tu próximo turno y cuesta {1} menos.");
                case "compass": return ("{2}", ArcaneText, "draw", "Brújula Vieja", "Traes a tu mano {2}.");
                case "stir_ashes": return ("¡{2} vuelve!", EmberInk, "exhaust", "Revolver la Ceniza", "{2} vuelve a tu mano desde las cartas agotadas.");
                case "no_options": return ("No hay ninguna", DebuffText, "cards", "Sin opciones", "No hay ninguna carta que elegir.");
                default: return BreakerText(e);
            }
        }

        private void StrategyLight(UniqueEvent e, IRect? rect, float when)
        {
            void All(Rgba[] light, bool falls)
            {
                foreach (var r in enemyRects) { if (falls) combatFx.Bolt((r.CenterX - 120, -30), Mid(r), when + 0.35f, 0.35f, light); combatFx.Impact(Mid(r), when + (falls ? 0.35f : 0.1f), light); }
                cues.Add(CombatCue.Hit, when + (falls ? 0.35f : 0.1f), 2);
            }
            switch (e.Kind)
            {
                case "date_meteor": All(CombatFx.Ember, true); break;
                case "judgment": All(CombatFx.Gold, true); break;
                case "seize": All(CombatFx.Gold, false); break;
                case "soldiers_strike": break;   // they are seen (TellLegion)
                case "shatter": case "blizzard": if (rect.HasValue) { combatFx.Impact(Mid(rect.Value), when, CombatFx.Cyan); if (e.Kind == "shatter") combatFx.Slash(rect.Value, when, CombatFx.Cyan); } break;
                case "polymorph": case "queen": if (rect.HasValue) { combatFx.Impact(Mid(rect.Value), when, CombatFx.Violet); bursts.Burst(rect.Value.CenterX, rect.Value.CenterY, 26, CombatFx.Violet, (60f, 220f), null, (0.35f, 0.8f), (2f, 4f), ParticleStyle.Square, 2.5f); } break;
                case "oath_dagger": case "reap": case "release": if (rect.HasValue) combatFx.Slash(rect.Value, when, e.Kind == "oath_dagger" ? CombatFx.Blood : CombatFx.Gold); break;
                case "marked_day": case "beast": case "music_box": case "masterpiece": combatFx.Sigil(HeroFeet, when, e.Kind == "beast" ? CombatFx.Blood : CombatFx.Gold); cues.Add(CombatCue.Buff, when); break;
                case "ink": case "page": case "grimoire": case "wild": case "crazy_numbers": case "funhouse": combatFx.Sigil(HeroFeet, when, CombatFx.Violet); break;
                case "date_mana": case "date_block": case "date_card": case "cuckoo": case "forge_copy": case "compass": case "snowman": combatFx.Rise(HeroArea, when, CombatFx.Cyan); break;
                case "breath": case "charge": case "soldiers": case "arms_mistress": case "equip": case "ash_urn": case "stir_ashes": combatFx.Rise(HeroArea, when, CombatFx.Gold); break;
                case "blood_quill": case "debt_mana": case "bankrupt": case "wound": case "soldier_falls": combatFx.Rise(HeroArea, when, CombatFx.Blood, true); break;
                default: BreakerLight(e, rect, when); break;
            }
            if (e.Kind == "beast") { var (_, _, _, title, line) = StrategyText(e); banners.Add("buff", title, line.Replace("{1}", e.Amount.ToString()), when); }
            if (e.Kind == "grimoire") powerBar.Flash("mg_grimorio_viviente");
            if (e.Kind == "marked_day") powerBar.Flash("mg_el_dia_senalado");
            if (e.Kind == "queen") powerBar.Flash("wr_la_ultima_reina");
            if (e.Kind == "wild") powerBar.Flash("mg_magia_salvaje");
        }

        /// <summary>The words of an event that carries two names ("antes|después…").</summary>
        private static string PairText(UniqueEvent e)
        {
            var names = e.Text.Split('|');
            return names.Length < 2 ? e.Text : names[0] + " es ahora " + names[1];
        }

        /// <summary>Polimorfia: the new enemy takes the place, the box and the slot of the old one, and nothing that one had lost is shown as a blow.</summary>
        private void SwapPolymorphed(Big[] oldHp, Big[] oldBlock, StatusSet[] oldStatuses, List<EnemyState> before)
        {
            foreach (var e in state.UniqueEvents)
            {
                if (e.Kind != "polymorph") continue;
                var names = e.Text.Split('|'); var i = ViewOfId(e.EnemyId);
                if (names.Length < 3 || !i.HasValue) continue;
                var enemy = E(i.Value); var old = names[2];
                if (slotOf.TryGetValue(old, out var slot)) { slotOf.Remove(old); slotOf[enemy.Id] = slot; }
                animById.Remove(old);
                var sheet = Art.SheetForEnemy(enemy.Definition.Name);
                if (sheet != null) { animById[enemy.Id] = new EnemyAnimator(sheet, 53 + 7 * i.Value, 0.2f); Sound.Preload(EnemySounds(sheet)); }
                SyncEnemyAnims(null);
                if (i.Value < oldHp.Length) { oldHp[i.Value] = enemy.Hp; oldBlock[i.Value] = enemy.Block; oldStatuses[i.Value] = CopyOf(enemy.Statuses); before[i.Value] = enemy; }
            }
        }

        private TooltipContent HeroStatusTooltip(string name, Big stacks)
        {
            var content = Tooltip.Status(Game, name, stacks, true);
            foreach (var pair in Game.Data.Glossary.StatusName) if (pair.Value == name) content.Lines.AddRange(Tooltip.StrategyLines(state, pair.Key));
            return content;
        }

        // ------------------------------------------------------------------ cards that ask
        private static (string title, string hint) PickText(CardPick pick)
        {
            if (BreakerPick(pick) is (string, string) own) return own;
            switch (pick.Kind)
            {
                case CommandKind.Masterpiece: return ("Obra Maestra: elige una", "Las demás cartas de tu mano se convertirán en copias falsas de ella.");
                case CommandKind.Knot: return ("Nudo en el Pañuelo: elige una", "Vuelve a tu mano en tu próximo turno y cuesta " + pick.Amount + " menos.");
                case CommandKind.Compass: return ("Brújula Vieja: elige una", "Va a tu mano. Las demás se quedan en tu pila de robo.");
                case CommandKind.StirAshes: return ("Revolver la Ceniza: elige una", "Vuelve a tu mano desde las cartas agotadas.");
                default: return ("Cambiar de Arma: elige una", "La equipas gratis. La que llevas sale volando: " + pick.Amount + " de daño.");
            }
        }

        /// <summary>A card asked: once the play is over, its options cover the fight until the player clicks one (or presses its number).</summary>
        private void OpenPick()
        {
            if (overlay != null || state.Pick == null || PresentationBusy || enemyPhase > 0) return;
            var (title, hint) = PickText(state.Pick);
            play.Cancel(); overlay = new PickViewer(Game, title, hint, state.Pick.Options, CombatBonus(), ChooseCard, state.Pick.Options.Any(o => state.RelicOf(o) != null) ? "reliquias" : state.Pick.Options.Any(o => o.Id == BreakerContent.GoldOption) ? "opciones" : "cartas") { RelicOf = state.RelicOf };
            Sound.PlayCard();
        }

        private void ChooseCard(int option)
        {
            var oldHp = HpView(); var oldBlock = state.Block; var oldHero = CopyOf(state.HeroStatuses);
            if (!state.Choose(option)) return;
            Sound.PlayCardPlay(); MoveChangedCards(); dealPlan.Clear();
            ShowUnique(0.1f, 0.1f);
            for (var i = 0; i < Math.Min(oldHp.Length, EnemyCount); i++)
            {
                var lost = oldHp[i] - E(i).Hp;
                if (lost <= 0 || i >= enemyRects.Count) continue;
                combatFx.Bolt(HeroChest, Mid(enemyRects[i]), 0.35f, 0.3f, CombatFx.Warm); combatFx.Slash(enemyRects[i], 0.35f, CombatFx.Warm);
                EnemyHit(i, lost, !E(i).Alive, E(i).MaxHp, true, 0.35f, true);
            }
            if (state.Block > oldBlock && playerRect.HasValue) { fx.AddBlockFlash(playerRect.Value, state.Block - oldBlock, heroFx == null); combatFx.Shield(HeroFront, 0.06f, CombatFx.ShieldMode.Gain); Sound.PlayBlock(); }
            AnnounceHeroGains(oldHero, state.HeroStatuses, 0.1f);
        }
    }

    /// <summary>The options of a card that asks the player to choose: it closes only when one is chosen (a click, or its number).</summary>
    public sealed class PickViewer : PileViewer
    {
        private readonly Action<int> chosen; private readonly string hint;
        public override string CloseLabel => "";
        /// <summary>The relic an option stands for (Altar de Reliquias); null: it is a card.</summary>
        public Func<CardDefinition, OwnedRelic> RelicOf;
        public override string FooterText => Device.Touch ? "Toca una para verla y tócala otra vez para elegirla" : "Haz clic en una" + (Items.Count > 1 ? " o pulsa su número (1-" + Math.Min(9, Items.Count) + ")" : "");
        public override string HintText => hint;
        public override bool CloseOnOutsideClick => false;
        /// <summary>Where each option is drawn (tests).</summary>
        public IReadOnlyDictionary<int, IRect> Options => ItemRects;

        public PickViewer(GameContext game, string title, string hint, IEnumerable<CardDefinition> cards, CardBonus bonus, Action<int> chosen, string noun = "cartas") : base(game, title, cards, bonus, noun)
        {
            this.hint = hint; this.chosen = chosen; CloseRect = new IRect(-20, -20, 1, 1);
            int columns = Math.Max(1, Math.Min(Items.Count, Viewport.W / TileWidth)), rows = (Items.Count + columns - 1) / columns;
            if (rows * TileHeight > Viewport.H) return;                    // a long list scrolls like any other
            int w = columns * TileWidth, h = rows * TileHeight;            // a short one waits in the middle
            Viewport = new IRect(Panel.CenterX - w / 2, Viewport.Y + (Viewport.H - h) / 2, w, h); Recount();
        }

        private void Take(int i) { if (Dismissed || i < 0 || i >= Items.Count) return; Dismissed = true; chosen(i); }

        public override void HandleEvent(in InputEvent e)
        {
            if (e.Type == EventType.KeyDown && e.Digit >= 1 && e.Digit <= 9) { Take(e.Digit - 1); return; }
            if (e.Type == EventType.KeyDown && e.Key == Key.Escape) return;   // it has to be one of them
            base.HandleEvent(e);
        }

        protected override void OnClick(in InputEvent e) { foreach (var pair in ItemRects) if (pair.Value.Contains(e.X, e.Y)) { Take(pair.Key); return; } }

        protected override void DrawItem(Canvas canvas, CardDefinition item, IRect rect, int index)
        {
            var hot = rect.Contains(MousePos.x, MousePos.y);
            if (hot) PixelUi.Frame2(canvas, new RectF(rect.X + 16, rect.Y + 40, CardWidget.CardW + 8, CardWidget.CardH + 8), Glows.Scaled(new Rgba(255, 222, 140), 0.85 + 0.2 * Math.Sin(Game.Time * 4)));
            if (RelicOf?.Invoke(item) is OwnedRelic relic) DrawRelic(canvas, relic, rect); else base.DrawItem(canvas, item, rect, index);
            if (index < 9) PixelUi.Keycap(canvas, Game.Art, rect.X + 20 + CardWidget.CardW / 2f, rect.Y + 24, (index + 1).ToString());
        }

        private void DrawRelic(Canvas canvas, OwnedRelic relic, IRect rect)
        {
            var box = new IRect(rect.X + 20, rect.Y + 44, CardWidget.CardW, CardWidget.CardH); PixelUi.Panel(canvas, Game.Art, box); var cx = box.CenterX;
            RelicViewer.DrawRelicIcon(canvas, Game.Art, relic.Definition.Name, 64, cx, box.Y + 58, 1f, relic.Chroma); var font = Game.Fonts.Get(14); var y = box.Y + 104;
            foreach (var line in RelicViewer.CardWrap(ChromaFx.Title(relic.Definition.Name, relic.Chroma), font, box.W - 14).Take(3)) { Txt.OutlinedAt(canvas, font, line, Anchor.MidTop, cx, y, CardWidget.RarityColor(relic.Definition.Rarity)); y += 18; }
        }
        protected override TooltipContent TooltipOf(CardDefinition item) => RelicOf?.Invoke(item) is OwnedRelic relic ? Tooltip.Relic(Game, relic) : base.TooltipOf(item);
    }
}
