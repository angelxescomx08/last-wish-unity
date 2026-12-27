using System;
using System.Collections.Generic;
using System.IO;
using System.Linq;
using LastWish.Domain;
using LastWish.Presentation;
using NUnit.Framework;

namespace LastWish.Tests
{
    /// <summary>Animated card illustrations (Cards/Anim, Tools/VfxLab/export_game_card_art.py): metadata and sheets, the
    /// clock, and how CardWidget draws them (animation behind a hollow face, still frame on cached faces), headless.</summary>
    public sealed class CardArtAnimationTests
    {
        private static readonly string[] Rogue = { "punalada_base", "esquiva_base", "finta_base" };
        private static readonly string[] Mage = { "proyectil_base", "egida_base", "chispa_ignea_base" };
        private static readonly string[] Warrior = { "espadazo_base", "bloqueo_base", "guardia_ferrea_base" };
        private static readonly string[] RogueLoot =
        new[] {
            "r_pinchazo", "r_tajo_veloz", "r_lanzar_la_daga", "r_lluvia_de_dagas", "r_cuchillada_errante",
            "r_marcar_objetivo", "r_abrir_la_guardia", "r_corte_y_guardia", "r_afilar", "r_carterista",
            "r_chatarra", "r_deshacerse", "r_finta_doble", "r_quiebro", "r_tirar_y_cortar",
            "r_hoja_envenenada", "m_veneno", "r_muro_de_humo", "r_contraataque", "r_golpe_de_gracia",
            "a_corte_rapido", "a_tajo", "r_punalada_trapera", "r_golpe_desesperado", "a_instinto",
            "r_juego_de_manos", "r_manto_raido", "r_reflejos", "e_escudo_reactivo", "r_guardia_evasiva",
            "e_agilidad", "r_senuelo", "r_sombra_esquiva", "r_capa_de_sombras", "r_corte_afortunado",
            "r_hoja_unica", "r_rafaga_de_cortes", "r_tirar_los_dados", "m_torbellino", "r_dagas_ocultas",
            "r_paso_atras", "r_rodar", "r_rebuscar", "r_vaciar_bolsillos", "r_abanico_de_cuchillas", "r_astucia",
            "r_danza_de_sombras", "r_estilo_propio", "r_estocada_oportuna", "r_fortuna_audaz", "r_maestra_de_dagas",
            "r_preparacion", "r_rapina", "r_sombra_gemela", "r_asesina", "r_cadena_perfecta", "ep_lluvia_de_golpes",
            "ep_mazo_impecable", "r_mil_cortes", "r_nada_que_perder", "r_ritmo_letal", "r_tormenta_de_acero",
            "ep_tormenta_veneno", "r_toxina_madura", "r_contagio", "r_desenvainar",
            "r_mano_izquierda", "r_carta_trampa", "r_cambiazo", "r_farol", "r_manos_largas",
            "r_hacerse_la_muerta", "r_desvalijar", "r_numero_trece", "r_huella_fantasma", "r_identidad_falsa",
            "r_cortar_la_baraja", "r_racha", "r_reventar_la_ampolla", "r_moneda_al_aire", "r_mano_de_poker",
            "r_baraja_de_cuchillos", "r_ultimo_acto", "r_el_plan", "r_plaga_eterna",
            "r_copia_barata", "r_gemelas_sospechosas", "r_firma_falsa", "r_obra_maestra",
            "r_compas", "r_remate", "r_dos_en_una", "r_ficha_de_domino", "r_plancha_de_imprenta", "r_dama_de_la_suerte",
            "r_tentar_a_la_suerte", "r_ruleta_del_verdugo", "r_amano", "r_todo_o_nada", "r_moneda_con_filo",
            "r_mercado_negro", "r_bolsillo_ajeno", "r_coctel", "r_pulso_venenoso", "r_daga_madre", "r_certificado",
        }.Concat(LegendContent.Cards.Where(c => c.ClassId == "rogue").Select(c => c.Id)).ToArray();
        private static readonly string[] WarriorLoot =
        new[] {
            "wr_corte_sangriento", "wr_embate_firme", "wr_escudo_sangre", "wr_golpe_doble", "wr_herida_abierta",
            "wr_muro_acero", "wr_postura_firme", "wr_tajo_brutal", "wr_vendaje",
            "wr_fortaleza_interior", "wr_grito_batalla", "m_grito_de_guerra", "wr_hachazo_temerario", "wr_puno_hierro",
            "wr_respiro", "wr_rugido", "wr_sangre_hirviente", "wr_sangria", "wr_sed_batalla",
            "m_conjuro", "wr_coraza_viva", "a_golpe_pesado", "a_golpe_total", "wr_golpe_escudo", "wr_martillo_sismico",
            "wr_pacto_hierro", "wr_regeneracion", "wr_represalia", "wr_sacrificio", "wr_segunda_piel",
            "wr_torbellino_acero", "e_torre", "wr_transfusion",
            "e_baluarte", "wr_furia_desatada", "a_gran_golpe", "e_gran_muralla", "wr_ira_carmesi", "wr_piel_acero",
            "ep_bastion", "wr_berserker", "wr_doblar_escudo", "ep_ejecucion", "ep_escudo_impenet", "wr_golpe_vampirico",
            "wr_muralla_infranqueable", "wr_voluntad_hierro", "wr_herida_que_no_cierra",
            "wr_provocar", "wr_ojo_por_ojo", "wr_armadura_hecha_anicos", "wr_duelo_a_muerte", "wr_deuda_de_sangre",
            "wr_forjar_en_combate", "wr_verdugo_impaciente", "wr_leccion_de_dolor", "wr_estandarte_clavado", "wr_sin_armadura",
            "wr_aferrarse_a_la_vida", "wr_contrapeso", "wr_dolor_compartido", "wr_hierro_en_bruto", "wr_hoja_sedienta",
            "wr_al_borde_del_abismo", "wr_romper_el_limite", "wr_despertar_del_coloso", "wr_moneda_de_sangre",
            "wr_lanza_larga", "wr_hacha_de_verdugo", "wr_mangual", "wr_guadana", "wr_cambiar_de_arma",
            "wr_maestra_de_armas", "wr_golpe_imprudente", "wr_tragarse_el_dolor", "wr_costuras", "wr_orgullo_de_cicatrices",
            "wr_dolor_util", "wr_el_martirio", "wr_contener_el_brazo", "wr_cerrar_la_guardia", "wr_soltar_el_golpe",
            "wr_aguantar_la_respiracion", "wr_golpe_del_juicio", "wr_llamar_a_filas", "wr_muro_de_escudos",
            "wr_juramento_de_sangre", "wr_a_la_carga", "wr_la_ultima_reina",
            "wr_palanca", "wr_ultimo_asalto", "wr_herreria_ambulante", "wr_colada_de_acero", "wr_comer_bien",
            "wr_aplastar", "wr_banquete", "wr_corazon_gigante", "wr_latido_del_titan", "wr_leva_forzosa",
            "wr_ceremonia_de_ascenso", "wr_todos_a_una", "wr_resorte", "wr_rompemontanas", "wr_corona_de_heridas",
            "wr_todo_el_arsenal",
        }.Concat(LegendContent.Cards.Where(c => c.ClassId == "warrior").Select(c => c.Id)).ToArray();
        private static readonly string[] MageLoot =
        new[] {
            "mg_bola_fuego", "mg_brisa", "m_chispa", "mg_chispa_arcana", "mg_gota", "mg_grieta", "mg_lengua_fuego",
            "mg_marea", "mg_muro_roca", "mg_piedra", "mg_rafaga", "m_vision_del_caos",
            "mg_burbuja", "mg_ciclon", "m_concentracion", "m_hechizo_menor", "mg_llamarada", "e_muro_de_mana", "mg_ola",
            "mg_piel_granito", "mg_vapor_hirviente",
            "a_arremetida", "mg_avivar", "m_barrera_magica", "e_capa_hierro", "mg_corriente", "mg_diluvio", "a_embestida",
            "mg_ojo_huracan", "m_rayo", "mg_remolino", "mg_terremoto",
            "mg_archimago", "mg_avalancha", "mg_catalizador", "mg_combustion", "mg_convergencia", "mg_corazon_igneo",
            "ep_descarga", "ep_escudo_arcano", "a_furia", "ep_tormenta", "mg_vaiven",
            "mg_cometa_lejano", "mg_runa_trampa", "mg_envolverse_en_llamas", "mg_cadena_arcana", "mg_bolsillo_dimensional",
            "mg_desbordar", "mg_familiar_de_ceniza", "mg_intercambio_astral", "mg_volver_atras", "mg_libro_de_monstruos",
            "mg_rosa_de_los_vientos", "mg_quinto_elemento", "mg_embalse_arcano", "mg_espiral_arcana", "mg_huevo_de_dragon",
            "mg_cataclismo_perfecto", "mg_deja_vu", "mg_supernova", "mg_gran_conjuncion",
            "mg_pagina_en_blanco", "mg_tinta_roja", "mg_tinta_elemental", "mg_tinta_de_plata", "mg_tinta_invisible",
            "mg_tinta_de_eco", "mg_grimorio_viviente", "mg_carta_al_futuro", "mg_escudo_de_manana", "mg_meteoro_perezoso",
            "mg_adelantar_el_reloj", "mg_cita_doble", "mg_el_dia_senalado", "mg_picahielo", "mg_estalactita",
            "mg_hacer_anicos", "mg_ventisca_eterna", "mg_era_glacial", "mg_hechizo_roto", "mg_polimorfia",
            "mg_numeros_locos", "mg_magia_salvaje", "mg_fiado", "mg_intereses", "mg_numeros_rojos", "mg_embargo",
            "mg_bancarrota",
            "mg_ecuacion", "mg_reaccion_en_cadena", "mg_sobrecarga", "mg_rayo_de_mana", "mg_reactor", "mg_condensar",
            "mg_invocar_hechizo", "mg_multi_a_credito", "mg_chispa_estudiosa", "mg_bucle_temporal", "mg_tres_dos_uno",
            "mg_bola_de_nieve", "mg_corazon_de_glaciar", "mg_cero_absoluto", "mg_tinta_de_oro",
        }.Concat(LegendContent.Cards.Where(c => c.ClassId == "mage").Select(c => c.Id)).ToArray();
        private static readonly string[] Neutral =
        new[] {
            "e_parada", "a_punio", "m_vision", "m_absorcion", "e_escudo_solido", "a_golpe_ferreo", "e_guardia_solida",
            "m_impulso", "a_patada", "e_retribucion", "e_fortaleza", "ep_golpe_mortal", "ep_poder_oculto", "a_soborno", "m_bano_de_oro",
            "a_ultimo_cartucho", "m_talisman_cosido", "m_semilla_dormida", "a_golpe_justo", "m_dado_del_destino",
            "e_tregua", "m_comodin", "m_herencia_maldita", "m_carta_de_despedida", "m_turno_robado",
            "m_carrerilla", "e_puno_cerrado", "m_atajo", "m_corazonada", "e_quemar_las_naves", "m_mano_llena", "m_reflejo_roto",
            "a_decima_campanada", "m_primer_deseo", "e_esperar_al_alba", "m_los_cinco_sellos",
            "a_garra_de_la_bestia", "a_colmillo_de_la_bestia", "e_cola_de_la_bestia", "m_ojo_de_la_bestia",
            "e_corazon_de_la_bestia", "e_todo_sirve", "a_torre_de_cartas", "m_acaparar", "m_biblioteca_infinita",
            "m_nudo_en_el_panuelo", "m_brujula_vieja", "m_revolver_la_ceniza",
            "m_diapason", "a_crescendo", "m_al_cuadrado", "m_nota_sostenida", "m_todo_cuenta", "m_precio_inflado",
            "e_fundir_el_escudo", "e_matrioska", "a_cachorro_de_lobo", "m_ascension", "a_la_quimera",
            "m_cheque_en_blanco", "m_comprar_la_victoria", "m_mercenario", "m_pira", "m_dia_de_muertos", "a_vitrina",
            "m_altar_de_reliquias", "m_reliquia_prestada", "m_igualar", "m_reglas_nuevas", "m_tabla_de_multiplicar",
            "m_espejo_de_males", "a_filo_de_las_profundidades",
        }.Concat(LegendContent.Cards.Where(c => c.ClassId == "neutral").Select(c => c.Id)).ToArray();
        // the cards combat puts in the deck: the status cards (CombatState.StatusCard), the Daga Oculta token and what the
        // chains, the seals and the dragon's egg turn into (ComboContent.Tokens), and what the pup and the spark grow into and the
        // two blades that are forged (BreakerContent.Grown, Tokens)
        private static readonly string[] Status =
        {
            "t_daga_oculta", "status_espora", "status_herida", "status_moho", "t_hoja_templada", "t_la_inquebrantable",
            "t_la_infiltracion", "t_el_gran_golpe", "t_segundo_deseo", "t_ultimo_deseo", "t_sello", "t_dragon",
            "a_lobo_negro", "a_fenrir", "mg_chispa_sabia", "t_la_devastadora", "t_daga_maestra",
        };
        private static readonly string[] Starters = Rogue.Concat(Mage).Concat(Warrior).ToArray();
        private static readonly string[] All =
            Starters.Concat(RogueLoot).Concat(WarriorLoot).Concat(MageLoot).Concat(Neutral).Concat(Status).ToArray();

        private sealed class Recorder : IRenderBackend
        {
            public readonly List<(string tex, Blend blend, string target, Rgba color, float x0, float y0, float x1, float y1)> Quads =
                new List<(string, Blend, string, Rgba, float, float, float, float)>();
            private readonly Stack<string> targets = new Stack<string>();
            private int next = 1;
            public Tex WhiteTexture { get; } = new Tex(0, "white", 1, 1);
            public readonly List<string> Loaded = new List<string>();
            public Tex LoadTexture(string key) { Loaded.Add(key); var (w, h) = Clips.PngSize(key); return new Tex(next++, key, w, h); }
            public Tex CreateTexture(string key, int width, int height, Rgba[] pixels, bool smooth = false) => new Tex(next++, key, width, height, smooth);
            public void BeginFrame() { }
            public void Quad(Tex tex, float u0, float v0, float u1, float v1, float x0, float y0, float x1, float y1, float x2, float y2, float x3, float y3, Rgba color, Blend blend)
            {
                var xs = new[] { x0, x1, x2, x3 }; var ys = new[] { y0, y1, y2, y3 };
                Quads.Add((tex?.Key, blend, targets.Count > 0 ? targets.Peek() : null, color, xs.Min(), ys.Min(), xs.Max(), ys.Max()));
            }
            public void Triangle(float x0, float y0, float x1, float y1, float x2, float y2, Rgba color, Blend blend) { }
            public void TexTriangle(Tex tex, float x0, float y0, float u0, float v0, float x1, float y1, float u1, float v1, float x2, float y2, float u2, float v2, Rgba color, Blend blend) { }
            public Tex CreateTarget(string key, int width, int height) => new Tex(next++, key, width, height, false, true);
            public void ReleaseTarget(Tex target) { }
            public void BeginTarget(Tex target) => targets.Push(target.Key);
            public void EndTarget() => targets.Pop();
            public void SetClip(RectF? clip) { }
            public void EndFrame() { }
        }

        private static (GameContext g, Recorder render) Game()
        {
            var render = new Recorder(); var art = new Art(render, new FileAssets()); art.LoadCore();
            return (new GameContext(new Canvas(render), art, new SoundPlayer(null), new Preferences(), null) { Data = new GameData(new FileAssets()) }, render);
        }
        private static CardDefinition Starter(HeroKind hero, string id) => RunContent.StarterDeck(hero).First(c => c.Id == id);
        // a cost nobody else shows, so the static face cache (shared by every test) composes a fresh face
        private static CardShow Fresh(int cost) => new CardShow { Cost = cost };

        // ------------------------------------------------------------------ metadata and sheets

        [Test] public void EveryHeroStarterCardIsAnimated()
        {
            var (g, _) = Game();
            Assert.That(CardArtAnimations.Ids(g.Art), Is.EquivalentTo(All),
                "the starter cards, every hero's loot, the neutral cards, the status cards and the token");
            var deck = RunContent.StarterDeck(HeroKind.Rogue).Select(c => c.Id).Distinct();
            Assert.That(deck, Is.EquivalentTo(Rogue), "every basic rogue card has its animation");
            Assert.That(RunContent.StarterDeck(HeroKind.Mage).Select(c => c.Id).Distinct(), Is.EquivalentTo(Mage),
                "every basic mage card has its animation");
            Assert.That(RunContent.StarterDeck(HeroKind.Warrior).Select(c => c.Id).Distinct(), Is.EquivalentTo(Warrior),
                "every basic warrior card has its animation");
            foreach (var id in All)
            {
                var anim = CardArtAnimations.For(g.Art, id);
                Assert.That((anim.Frames, anim.Fps, anim.Duration), Is.EqualTo((24, 12f, 2f)), id);
                Assert.That(anim.Still, Is.InRange(0, anim.Frames - 1), id);
            }
            Assert.That(CardArtAnimations.For(g.Art, "no_such_card"), Is.Null, "a card without a sheet has no animation");
            Assert.That(CardArtAnimations.For(g.Art, null), Is.Null);
            Assert.That(CardArtAnimations.For(null, "punalada_base"), Is.Null);
        }

        [Test] public void EveryFrameAndHaloFitsItsSheet()
        {
            var (g, _) = Game();
            foreach (var id in All)
            {
                var anim = CardArtAnimations.For(g.Art, id);
                foreach (var key in new[] { id, id + "_halo" })
                    Assert.That(File.Exists(Path.Combine(Clips.Root, CardArtAnimations.Folder + key + ".png")), Is.True, key);
                for (var i = 0; i < anim.Frames; i++)
                {
                    foreach (var s in new[] { anim.Frame(i), anim.Halo(i) })
                    {
                        Assert.That(s.X >= 0 && s.Y >= 0 && s.X + s.W <= s.Texture.Width && s.Y + s.H <= s.Texture.Height, Is.True, id + " frame " + i);
                        Assert.That(s.W * 64, Is.EqualTo(s.H * 88), "the 88x64 illustration aspect");
                    }
                    Assert.That((anim.Frame(i).W, anim.Frame(i).H), Is.EqualTo((anim.Halo(i).W * 2, anim.Halo(i).H * 2)), "colour x2, halo native");
                }
                Assert.That(anim.Frame(anim.Frames).X, Is.EqualTo(anim.Frame(0).X), "frames wrap");
                Assert.That(anim.Frame(-1).X, Is.EqualTo(anim.Frame(anim.Frames - 1).X));
                Assert.That(anim.Frame(1).X - anim.Frame(0).X, Is.GreaterThan(anim.Frame(0).W), "a gutter between frames (no bilinear bleed)");
            }
        }

        [Test] public void EveryRogueCardIsAnimated()
        {
            var (g, _) = Game();
            var loot = RunContent.Cards.Where(c => c.ClassId == "rogue").Select(c => c.Id).ToArray();
            var starters = RunContent.StarterDeck(HeroKind.Rogue).Select(c => c.Id).Distinct().ToArray();
            Assert.That(loot.Length + starters.Length, Is.EqualTo(136), "the rogue's 136 cards (133 loot + 3 starters)");
            foreach (var id in loot.Concat(starters))
                Assert.That(CardArtAnimations.For(g.Art, id), Is.Not.Null, id + " has its animated illustration");
            Assert.That(RogueLoot, Is.EquivalentTo(loot), "the list here is every loot card she can find");
        }

        [Test] public void TheRogueLootCardsAreAnimated()
        {
            var (g, _) = Game();
            foreach (var id in RogueLoot)
            {
                var card = RunContent.Cards.FirstOrDefault(c => c.Id == id);
                Assert.That(card, Is.Not.Null, id + " is a real card");
                Assert.That(card.ClassId, Is.EqualTo("rogue"), id + ": a rogue card");
                Assert.That(card.Rarity, Is.InRange(1, 5), id + ": from her loot, common to legendary");
                Assert.That(RunContent.StarterDeck(HeroKind.Rogue).Any(c => c.Id == id), Is.False, id + " is not a starter card");
                var anim = CardArtAnimations.For(g.Art, id);
                Assert.That(anim, Is.Not.Null, id);
                Assert.That((anim.Frames, anim.Fps, anim.Duration), Is.EqualTo((24, 12f, 2f)), id);
                Assert.That(anim.Still, Is.InRange(0, anim.Frames - 1), id);
            }
        }

        [Test] public void EveryWarriorCardIsAnimated()
        {
            var (g, _) = Game();
            var loot = RunContent.Cards.Where(c => c.ClassId == "warrior").Select(c => c.Id).ToArray();
            var starters = RunContent.StarterDeck(HeroKind.Warrior).Select(c => c.Id).Distinct().ToArray();
            Assert.That(loot.Length + starters.Length, Is.EqualTo(135), "the warrior's 135 cards (132 loot + 3 starters)");
            foreach (var id in loot.Concat(starters))
                Assert.That(CardArtAnimations.For(g.Art, id), Is.Not.Null, id + " has its animated illustration");
            Assert.That(WarriorLoot, Is.EquivalentTo(loot), "the list here is every loot card she can find");
        }

        [Test] public void TheWarriorLootCardsAreAnimated()
        {
            var (g, _) = Game();
            foreach (var id in WarriorLoot)
            {
                var card = RunContent.Cards.FirstOrDefault(c => c.Id == id);
                Assert.That(card, Is.Not.Null, id + " is a real card");
                Assert.That(card.ClassId, Is.EqualTo("warrior"), id + ": a warrior card");
                Assert.That(card.Rarity, Is.InRange(1, 5), id + ": from her loot, common to legendary");
                Assert.That(RunContent.StarterDeck(HeroKind.Warrior).Any(c => c.Id == id), Is.False, id + " is not a starter card");
                var anim = CardArtAnimations.For(g.Art, id);
                Assert.That(anim, Is.Not.Null, id);
                Assert.That((anim.Frames, anim.Fps, anim.Duration), Is.EqualTo((24, 12f, 2f)), id);
                Assert.That(anim.Still, Is.InRange(0, anim.Frames - 1), id);
            }
        }

        [Test] public void EveryMageCardIsAnimated()
        {
            var (g, _) = Game();
            var loot = RunContent.Cards.Where(c => c.ClassId == "mage").Select(c => c.Id).ToArray();
            var starters = RunContent.StarterDeck(HeroKind.Mage).Select(c => c.Id).Distinct().ToArray();
            Assert.That(loot.Length + starters.Length, Is.EqualTo(134), "the mage's 134 cards (131 loot + 3 starters)");
            foreach (var id in loot.Concat(starters))
                Assert.That(CardArtAnimations.For(g.Art, id), Is.Not.Null, id + " has its animated illustration");
            Assert.That(MageLoot, Is.EquivalentTo(loot), "the list here is every loot card she can find");
            foreach (var id in MageLoot)
                Assert.That(RunContent.StarterDeck(HeroKind.Mage).Any(c => c.Id == id), Is.False, id + " is not a starter card");
        }

        [Test] public void EveryNeutralCardIsAnimated()
        {
            var (g, _) = Game();
            var neutral = RunContent.Cards.Where(c => c.ClassId == "neutral").Select(c => c.Id).ToArray();
            Assert.That(neutral, Is.EquivalentTo(Neutral), "the 105 cards any hero can find");
            foreach (var id in Neutral)
            {
                var anim = CardArtAnimations.For(g.Art, id);
                Assert.That(anim, Is.Not.Null, id);
                Assert.That((anim.Frames, anim.Fps, anim.Duration), Is.EqualTo((24, 12f, 2f)), id);
            }
            var classes = RunContent.Cards.Select(c => c.ClassId).Distinct();
            Assert.That(classes, Is.SubsetOf(new[] { "rogue", "warrior", "mage", "neutral" }));
            foreach (var card in RunContent.Cards)
                Assert.That(CardArtAnimations.For(g.Art, card.Id), Is.Not.Null, card.Id + ": every card of the pool is animated");
        }

        [Test] public void TheStatusCardsAndTheTokenAreAnimated()
        {
            var (g, _) = Game();
            Assert.That(ComboContent.Tokens.Select(c => c.Id), Is.SubsetOf(Status), "every token the combo cards make");
            foreach (var id in Status)
            {
                if (id.StartsWith("status_", StringComparison.Ordinal))
                    Assert.That(CombatState.StatusCard(id).Id, Is.EqualTo(id), id + " is a real status card");
                var anim = CardArtAnimations.For(g.Art, id);
                Assert.That(anim, Is.Not.Null, id);
                Assert.That((anim.Frames, anim.Fps, anim.Duration), Is.EqualTo((24, 12f, 2f)), id);
                Assert.That(anim.Still, Is.InRange(0, anim.Frames - 1), id);
            }
        }

        // ------------------------------------------------------------------ loading (2026-12-22: the first card shown loaded all 370 textures)

        private static List<string> Sheets(Recorder render) => render.Loaded.Where(k => k.StartsWith(CardArtAnimations.Folder, StringComparison.Ordinal)).ToList();

        [Test] public void DrawingACardLoadsOnlyItsOwnSheets()
        {
            var (g, render) = Game();
            Assert.That(CardArtAnimations.Ids(g.Art).Count, Is.EqualTo(All.Length));
            Assert.That(Sheets(render), Is.Empty, "reading the metadata loads no texture");
            CardWidget.Draw(g.Canvas, g, Starter(HeroKind.Rogue, "punalada_base"), 100, 300, Fresh(9001));
            Assert.That(Sheets(render), Is.EquivalentTo(new[] { "Cards/Anim/punalada_base", "Cards/Anim/punalada_base_halo" }));
            for (var i = 0; i < 100; i++) CardWidget.Draw(g.Canvas, g, Starter(HeroKind.Rogue, "punalada_base"), 100, 300, Fresh(9001));
            Assert.That(Sheets(render).Count, Is.EqualTo(2), "once");
        }

        [Test] public void PreloadingLoadsOneTextureAtATimeUntilTheDeckIsReady()
        {
            foreach (var hero in new[] { HeroKind.Warrior, HeroKind.Mage, HeroKind.Rogue })
            {
                var (g, render) = Game();
                var deck = RunContent.StarterDeck(hero).ToList();
                var ids = deck.Select(c => c.Id).Distinct().ToList();
                for (var step = 1; step <= ids.Count * 2; step++)
                {
                    Assert.That(CardArtAnimations.PreloadNext(g.Art, deck), Is.True, hero + " step " + step);
                    Assert.That(Sheets(render).Count, Is.EqualTo(step), "one per call");
                }
                Assert.That(CardArtAnimations.PreloadNext(g.Art, deck), Is.False, "nothing left");
                Assert.That(Sheets(render), Is.EquivalentTo(ids.SelectMany(id => new[] { "Cards/Anim/" + id, "Cards/Anim/" + id + "_halo" })));
            }
            var (other, _) = Game();
            Assert.That(CardArtAnimations.PreloadNext(other.Art, null), Is.False);
            Assert.That(CardArtAnimations.PreloadNext(other.Art, new List<CardDefinition>()), Is.False);
        }

        [Test] public void PreloadingAFusedCardLoadsItsParts()
        {
            var (g, render) = Game();
            var parts = new[] { RunContent.Cards.First(c => c.Id == "a_tajo"), RunContent.Cards.First(c => c.Id == "e_agilidad") };
            var fused = CardFusion.Fuse(parts[0], parts[1]);
            while (CardArtAnimations.PreloadNext(g.Art, new[] { fused })) { }
            Assert.That(Sheets(render), Is.EquivalentTo(parts.SelectMany(c => new[] { "Cards/Anim/" + c.Id, "Cards/Anim/" + c.Id + "_halo" })));
        }

        [Test] public void TheMapGetsTheDeckReadyWithoutLoadingTwoSheetsInAFrame()
        {
            var (g, render) = Game();
            var run = new RunState(HeroKind.Mage, 7, EnemyRoster.Expanded); var map = new MapScene(g, run);
            var deck = run.Deck.Select(c => c.Id).Distinct().Count();
            for (var frame = 0; frame < deck * 2 + 5; frame++)
            {
                var before = Sheets(render).Count;
                map.Update(1f / 60f); g.Canvas.BeginFrame(); map.Draw(g.Canvas); g.Canvas.EndFrame();
                Assert.That(Sheets(render).Count - before, Is.LessThanOrEqualTo(frame == 0 ? 0 : 1), "frame " + frame);
            }
            Assert.That(Sheets(render).Count, Is.EqualTo(deck * 2), "the deck and nothing else");
        }

        /// <summary>The first Play of a clip must not read the disk on the main thread.</summary>
        [Test] public void EveryEffectIsPreloadedInTheBackground()
        {
            var metas = Directory.GetFiles(Clips.AudioDir, "*.wav.meta").Concat(Directory.GetFiles(Path.Combine(Clips.AudioDir, "Enemies"), "*.wav.meta"))
                .Where(f => !f.EndsWith("last_wish_theme.wav.meta", StringComparison.Ordinal)).ToList();
            Assert.That(metas.Count, Is.GreaterThan(400));
            foreach (var meta in metas)
            {
                var text = File.ReadAllText(meta);
                Assert.That(text.Contains("preloadAudioData: 1") && text.Contains("loadInBackground: 1"), Is.True, Path.GetFileName(meta));
            }
        }

        // ------------------------------------------------------------------ clock

        [Test] public void TheClockLoopsAndSurvivesAnyTime()
        {
            var (g, _) = Game();
            var anim = CardArtAnimations.For(g.Art, "punalada_base");
            Assert.That(anim.FrameAt(0), Is.EqualTo(0));
            Assert.That(anim.FrameAt(1 / 12.0 + 1e-6), Is.EqualTo(1));
            Assert.That(anim.FrameAt(23 / 12.0 + 1e-6), Is.EqualTo(23));
            Assert.That(anim.FrameAt(2.0 + 1e-6), Is.EqualTo(0), "24 frames at 12 fps loop every 2 s");
            Assert.That(anim.FrameAt(-1 / 12.0 + 1e-6), Is.EqualTo(23), "negative time wraps backwards");
            foreach (var t in new[] { double.NaN, double.PositiveInfinity, double.NegativeInfinity, 1e9, -1e9, 1e18, double.MaxValue, -double.MaxValue })
                Assert.That(anim.FrameAt(t), Is.InRange(0, 23), t.ToString());
            var seen = new HashSet<int>();
            for (var i = 0; i < 1000; i++) seen.Add(anim.FrameAt(i / 120.0));
            Assert.That(seen.Count, Is.EqualTo(24), "every frame is shown");
        }

        [Test] public void PhasesComeFromTheIdAndDiffer()
        {
            var (g1, _) = Game(); var (g2, _) = Game();
            var phases = All.Select(id => CardArtAnimations.For(g1.Art, id).Phase).ToArray();
            Assert.That(All.Select(id => CardArtAnimations.For(g2.Art, id).Phase), Is.EqualTo(phases), "same id, same phase (no jump when a card is rebuilt)");
            Assert.That(phases.Distinct().Count(), Is.EqualTo(All.Length), "different cards do not animate in step");
            Assert.That(phases.All(p => p >= 0 && p < 2f), Is.True);
            Assert.That(CardArtAnimation.StableHash("punalada_base"), Is.EqualTo(CardArtAnimation.StableHash("punalada_base")));
            Assert.That(CardArtAnimation.StableHash(null), Is.EqualTo(CardArtAnimation.StableHash("")));
        }

        // ------------------------------------------------------------------ drawing

        [Test] public void TheAnimationIsDrawnBehindAHollowFace()
        {
            var (g, render) = Game();
            var card = Starter(HeroKind.Rogue, "punalada_base");
            g.Time = 0.5f;
            CardWidget.Draw(g.Canvas, g, card, 100, 300, Fresh(41));
            var screen = render.Quads.Where(q => q.target == null).ToList();
            var art = screen.FindIndex(q => q.tex == "Cards/Anim/punalada_base");
            var halo = screen.FindIndex(q => q.tex == "Cards/Anim/punalada_base_halo");
            var face = screen.FindIndex(q => q.tex != null && q.tex.StartsWith("card_face_"));
            Assert.That(art, Is.GreaterThanOrEqualTo(0), "the frame is drawn");
            Assert.That((screen[art].blend, screen[halo].blend), Is.EqualTo((Blend.Alpha, Blend.Add)));
            Assert.That(art < halo && halo < face, Is.True, "art, light, then the face over them");
            var composed = render.Quads.Where(q => q.target != null).ToList();
            Assert.That(composed, Is.Not.Empty, "a fresh face was composed");
            Assert.That(composed.Any(q => q.tex != null && (q.tex.StartsWith("Cards/Anim/") || q.tex.StartsWith("Cards/Art/"))), Is.False,
                "the hollow face leaves the art window empty");
        }

        [Test] public void TheMageAndWarriorCardsAreDrawnBehindAHollowFaceToo()
        {
            foreach (var id in Mage.Concat(Warrior))
            {
                var (g, render) = Game();
                g.Time = 0.75f;
                var hero = Mage.Contains(id) ? HeroKind.Mage : HeroKind.Warrior;
                var cost = 47 + Array.IndexOf(Mage.Concat(Warrior).ToArray(), id);   // 47..52: a fresh face per card
                CardWidget.DrawAt(g.Canvas, g, Starter(hero, id), 640, 600, Fresh(cost), 1.3f, 6f);
                var screen = render.Quads.Where(q => q.target == null).ToList();
                var art = screen.FindIndex(q => q.tex == "Cards/Anim/" + id);
                var halo = screen.FindIndex(q => q.tex == "Cards/Anim/" + id + "_halo");
                var face = screen.FindIndex(q => q.tex != null && q.tex.StartsWith("card_face_"));
                Assert.That(art >= 0 && art < halo && halo < face, Is.True, id + ": art, light, then the face over them");
                Assert.That(render.Quads.Any(q => q.tex == "Cards/Art/" + id), Is.False, id + ": the old still is not used");
            }
        }

        [Test] public void TheRogueLootCardsAreDrawnBehindAHollowFaceToo()
        {
            for (var i = 0; i < RogueLoot.Length; i++)
            {
                var id = RogueLoot[i];
                var (g, render) = Game();
                g.Time = 1.25f;
                CardWidget.DrawAt(g.Canvas, g, RunContent.Cards.First(c => c.Id == id), 640, 600, Fresh(61 + i), 1.3f, -4f);   // 61..123
                var screen = render.Quads.Where(q => q.target == null).ToList();
                var art = screen.FindIndex(q => q.tex == "Cards/Anim/" + id);
                var halo = screen.FindIndex(q => q.tex == "Cards/Anim/" + id + "_halo");
                var face = screen.FindIndex(q => q.tex != null && q.tex.StartsWith("card_face_"));
                Assert.That(art >= 0 && art < halo && halo < face, Is.True, id + ": art, light, then the face over them");
                Assert.That(render.Quads.Any(q => q.tex == "Cards/Art/" + id), Is.False, id + ": the old still is not used");
            }
        }

        [Test] public void TheWarriorLootCardsAreDrawnBehindAHollowFaceToo()
        {
            for (var i = 0; i < WarriorLoot.Length; i++)
            {
                var id = WarriorLoot[i];
                var (g, render) = Game();
                g.Time = 0.9f;
                CardWidget.DrawAt(g.Canvas, g, RunContent.Cards.First(c => c.Id == id), 640, 600, Fresh(124 + i), 1.3f, 5f);   // 124..170: a fresh face per card
                var screen = render.Quads.Where(q => q.target == null).ToList();
                var art = screen.FindIndex(q => q.tex == "Cards/Anim/" + id);
                var halo = screen.FindIndex(q => q.tex == "Cards/Anim/" + id + "_halo");
                var face = screen.FindIndex(q => q.tex != null && q.tex.StartsWith("card_face_"));
                Assert.That(art >= 0 && art < halo && halo < face, Is.True, id + ": art, light, then the face over them");
                Assert.That(render.Quads.Any(q => q.tex == "Cards/Art/" + id), Is.False, id + ": the old still is not used");
            }
        }

        private static CardDefinition StatusOrToken(string id) => id.StartsWith("status_", StringComparison.Ordinal)
            ? CombatState.StatusCard(id)
            : new CardDefinition(id, "Daga Oculta", 0, 0, 0, playOnDraw: true, kind: CardKind.Attack);

        [Test] public void TheMageLootNeutralAndStatusCardsAreDrawnBehindAHollowFaceToo()
        {
            var cards = MageLoot.Concat(Neutral).Select(id => RunContent.Cards.First(c => c.Id == id))
                .Concat(Status.Select(StatusOrToken)).ToArray();
            for (var i = 0; i < cards.Length; i++)
            {
                var id = cards[i].Id;
                var (g, render) = Game();
                g.Time = 1.1f;
                CardWidget.DrawAt(g.Canvas, g, cards[i], 640, 600, Fresh(171 + i), 1.3f, 3f);   // 171..229: a fresh face per card
                var screen = render.Quads.Where(q => q.target == null).ToList();
                var art = screen.FindIndex(q => q.tex == "Cards/Anim/" + id);
                var halo = screen.FindIndex(q => q.tex == "Cards/Anim/" + id + "_halo");
                var face = screen.FindIndex(q => q.tex != null && q.tex.StartsWith("card_face_"));
                Assert.That(art >= 0 && art < halo && halo < face, Is.True, id + ": art, light, then the face over them");
                Assert.That(render.Quads.Any(q => q.tex == "Cards/Art/" + id), Is.False, id + ": the old still is not used");
            }
        }

        [Test] public void TiltedAndScaledHandCardsAnimateToo()
        {
            var (g, render) = Game();
            var card = Starter(HeroKind.Rogue, "finta_base");
            CardWidget.DrawAt(g.Canvas, g, card, 640, 600, Fresh(42), 1.3f, -8f);
            var screen = render.Quads.Where(q => q.target == null).ToList();
            var art = screen.FindIndex(q => q.tex == "Cards/Anim/finta_base");
            var face = screen.FindIndex(q => q.tex != null && q.tex.StartsWith("card_face_"));
            Assert.That(art >= 0 && art < face, Is.True);
        }

        [Test] public void CachedFacesShowTheStillFrame()
        {
            var (g, render) = Game();
            var card = Starter(HeroKind.Rogue, "esquiva_base");
            CardWidget.Face(g, card, Fresh(43));
            var composed = render.Quads.Where(q => q.target != null).ToList();
            var anim = CardArtAnimations.For(g.Art, "esquiva_base");
            Assert.That(composed.Count(q => q.tex == "Cards/Anim/esquiva_base"), Is.EqualTo(1), "the deal flight and pack reveal show the new art");
            Assert.That(composed.Any(q => q.tex == "Cards/Art/esquiva_base"), Is.False, "the old still is not used");
            Assert.That(composed.Any(q => q.blend == Blend.Add), Is.False, "no live light inside a cached face");
            Assert.That(anim.Frame(anim.Still).Texture.Key, Is.EqualTo("Cards/Anim/esquiva_base"));
        }

        [Test] public void CardsWithoutASheetAreUnchanged()
        {
            var (g, render) = Game();
            var card = new CardDefinition("test_sin_animacion", "Prueba", 1, 5, 0, kind: CardKind.Attack);   // no sheet, no still
            CardWidget.Draw(g.Canvas, g, card, 100, 300, Fresh(44));
            Assert.That(render.Quads.Any(q => q.tex != null && q.tex.StartsWith("Cards/Anim/")), Is.False, "nothing animated is drawn");
            Assert.That(render.Quads.Any(q => q.target == null), Is.True, "the card is still drawn");
        }

        [Test] public void UnaffordableAndFadingCardsDimTheLight()
        {
            Rgba HaloColor(bool unaffordable, float alpha)
            {
                var (g, render) = Game();
                g.Canvas.PushAlpha(alpha);
                CardWidget.Draw(g.Canvas, g, Starter(HeroKind.Rogue, "punalada_base"), 100, 300, new CardShow { Cost = 45, Unaffordable = unaffordable });
                g.Canvas.PopAlpha();
                var halo = render.Quads.Where(q => q.tex == "Cards/Anim/punalada_base_halo").ToList();
                return halo.Count == 0 ? Rgba.Black : halo[0].color;
            }
            var normal = HaloColor(false, 1f); var dim = HaloColor(true, 1f); var faded = HaloColor(false, 0f);
            Assert.That(normal.R, Is.EqualTo(MathX.Round(255 * CardArtAnimation.HaloGain)));
            Assert.That(dim.R, Is.LessThan(normal.R / 2), "an unplayable card glows much less");
            Assert.That(faded, Is.EqualTo(Rgba.Black), "additive light follows the canvas alpha (it ignores it otherwise)");
        }

        [Test] public void ParticlesStayInsideTheArtWindowAtEveryMoment()
        {
            var (g, render) = Game();
            var card = Starter(HeroKind.Rogue, "esquiva_base");
            var z = g.Art.CardArtZone(card.Rarity);
            float x0 = MathX.Round(z.x0 * CardWidget.CardW) + 100, y0 = MathX.Round(z.y0 * CardWidget.CardH) + 300;
            float x1 = x0 + MathX.Round((z.x1 - z.x0) * CardWidget.CardW), y1 = y0 + MathX.Round((z.y1 - z.y0) * CardWidget.CardH);
            var counts = new List<int>();
            for (var i = 0; i < 2000; i++)
            {
                render.Quads.Clear();
                g.Time = i * 0.017f;
                CardWidget.Draw(g.Canvas, g, card, 100, 300, Fresh(46));
                var sparks = render.Quads.Where(q => q.target == null && q.tex == "white" && q.blend == Blend.Add).ToList();
                counts.Add(sparks.Count);
                foreach (var q in sparks)
                    Assert.That(q.x0 >= x0 && q.y0 >= y0 && q.x1 <= x1 && q.y1 <= y1, Is.True, $"t={g.Time}: ({q.x0},{q.y0})-({q.x1},{q.y1}) outside the window");
            }
            Assert.That(counts.Max(), Is.InRange(1, 13), "a few twinkles and motes, never a flood");
            Assert.That(counts.Distinct().Count(), Is.GreaterThan(3), "they come and go");
        }
    }
}
