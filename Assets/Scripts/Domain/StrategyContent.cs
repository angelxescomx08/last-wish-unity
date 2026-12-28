using System;
using System.Collections.Generic;
using System.Linq;

namespace LastWish.Domain
{
    /// <summary>A line of the Página en Blanco. The numbers are saved inside <see cref="CardDefinition.Growth"/>: never renumber them.</summary>
    public enum PageLine { Red = 1, Fire = 2, Water = 3, Earth = 4, Air = 5, Silver = 6, Invisible = 7, Echo = 8, RedPlus = 9, FirePlus = 10, WaterPlus = 11, EarthPlus = 12, AirPlus = 13 }

    /// <summary>
    /// The cards and relics that make whole strategies, each one with its own way to break the game (user, 2026-12-23: "varios tipos de
    /// estrategias que puedan romper el juego de maneras muy distintas, como en el Isaac… que tengas que saber cómo"):
    /// <list type="bullet">
    /// <item>El Mago: the Grimorio (a card the player writes), Relojería (effects with a date), Invierno, Magia Salvaje, Números Rojos (mana owed);</item>
    /// <item>La Guerrera: the Arsenal (equipped weapons), El Martirio (Heridas as fuel), La Carga (blows kept for later), La Legión (Soldados);</item>
    /// <item>La Pícara: La Falsificadora (false copies);</item>
    /// <item>neutral: La Bestia (pieces that transform her together), El Acaparador (huge decks) and support for everything.</item>
    /// </list>
    /// Their rules live in <see cref="CombatState"/> (CombatState.Strategy.cs, .Arms.cs and .Picks.cs) and their faces in
    /// Resources/Game/Data/strategy.json. Like <see cref="ComboContent"/>, only the menu run offers them.
    /// </summary>
    public static class StrategyContent
    {
        // ------------------------------------------------------------------ ids the rules ask for
        public const string Page = "mg_pagina_en_blanco", BrokenSpell = "mg_hechizo_roto", Shatter = "mg_hacer_anicos";
        public const string Spear = "wr_lanza_larga", Axe = "wr_hacha_de_verdugo", Mace = "wr_mangual", Scythe = "wr_guadana";
        public const string CheapCopy = "r_copia_barata", Wound = "status_herida";

        // ------------------------------------------------------------------ numbers
        /// <summary>The Página holds this many lines. An ink that finds no room (or no Página) gives this much block and stays in the deck.</summary>
        public const int PageLines = 8, DryInkBlock = 5, RedInkDamage = 6, ElementInkStacks = 2, BetterRedInk = 9, BetterElementInk = 3;
        /// <summary>One more than the kinds of line: what is written is a number in this base.</summary>
        private const int InkBase = 14;
        /// <summary>The line an upgraded Tinta writes instead of <paramref name="code"/>.</summary>
        internal static int BetterInk(int code) => code == (int)PageLine.Red ? (int)PageLine.RedPlus : code == (int)PageLine.Fire ? (int)PageLine.FirePlus : code;
        /// <summary>El Día Señalado: Citas on one turn that make each of them happen three times. Most Citas waiting at once.</summary>
        public const int MarkedDates = 2, MaxDates = 64;
        /// <summary>Hacer Añicos: percent of the maximum life of a boss or an elite.</summary>
        public const int BigShatterPercent = 25;
        /// <summary>Números Rojos: mana she may spend without having it, each turn. Bancarrota: owing more than this at the end of a turn kills.</summary>
        public const int BankruptcyLimit = 12, CreditGift = 1;
        public const int SpearShare = 2, AxeDamage = 8, AxeCost = 2, MaceDamage = 3, BetterAxe = 12, BetterMace = 5;
        /// <summary>The number of the Hacha de Verdugo or the Mangual (0: the other Armas have none).</summary>
        public static int ArmNumber(CardDefinition arm) => arm.Id == Axe ? arm.Upgraded ? BetterAxe : AxeDamage : arm.Id == Mace ? arm.Upgraded ? BetterMace : MaceDamage : 0;
        /// <summary>Soldados: what each one strikes for at the end of the turn, what it stops when it steps in, and the most she can lead.</summary>
        public const int SoldierDamage = 2, SoldierBlock = 5, SoldiersApart = 99;
        /// <summary>La Bestia: pieces that make the attacks hit again, pieces that wake her whole.</summary>
        public const int BeastWakes = 3, BeastWhole = 5;
        public const int LibraryMax = 3, LibraryCards = 15, BetterLibraryCards = 12, WildEffects = 3;
        public const int CuckooTurns = 1, FistCharge = 20, PlannerBlock = 10, IceTip = 18, TabDraw = 1, StudentBlock = 12, LanternTurn = 4, LanternBlock = 7, MortarBlock = 10, AshCards = 2, MusicTurn = 3;

        // ------------------------------------------------------------------ cards
        private static CardCommand Do(CommandKind kind, int amount = 0, int times = 1) => new CardCommand(kind, amount, times);
        private static EffectLayer Base(string text, int damage = 0, int block = 0, int draw = 0, params CardCommand[] c) => new EffectLayer(EffectCondition.Always, damage, block, draw, commands: c, text: text);
        private static CardDefinition Card(string classId, string id, string name, int cost, int rarity, string theme, CardKind kind, string text,
            int damage = 0, int block = 0, int draw = 0, bool plus = false, params CardCommand[] c) =>
            Layered(classId, id, name, cost, rarity, theme, kind, plus, Base(text, damage, block, draw, c));
        private static CardDefinition Layered(string classId, string id, string name, int cost, int rarity, string theme, CardKind kind, bool plus, params EffectLayer[] layers) =>
            new CardDefinition(id, plus ? name + "+" : name, cost, layers[0].Damage, layers[0].Block, layers[0].Draw, 0, plus, rarity, classId, theme, effects: layers, kind: kind);

        private const string W = "warrior", M = "mage", R = "rogue", N = "neutral";
        private const CardKind Attack = CardKind.Attack, Skill = CardKind.Skill, Power = CardKind.Power;

        public static readonly IReadOnlyList<CardDefinition> Cards = Array.AsReadOnly(new[] {
            // El Mago · El Grimorio: the inks leave the deck and stay written
            Card(M, Page, "Página en Blanco", 1, 3, "magia", Attack, "está vacía: las cartas de Tinta escriben en ella", 8, c: Do(CommandKind.ReadPage)),
            Card(M, "mg_tinta_roja", "Tinta Roja", 1, 1, "acero", Skill, "escribe en tu Página en Blanco: 6 de daño", c: Do(CommandKind.Ink, (int)PageLine.Red)),
            Card(M, "mg_tinta_elemental", "Tinta Elemental", 1, 1, "magia", Skill, "escribe en tu Página en Blanco: aplica 2 de tu último elemento", block: 5, c: Do(CommandKind.Ink, (int)PageLine.Fire)),
            Card(M, "mg_tinta_de_plata", "Tinta de Plata", 1, 2, "magia", Skill, "escribe en tu Página en Blanco: roba 1 carta", c: Do(CommandKind.Ink, (int)PageLine.Silver)),
            Card(M, "mg_tinta_invisible", "Tinta Invisible", 0, 3, "magia", Skill, "escribe en tu Página en Blanco: cuesta 1 menos", c: Do(CommandKind.Ink, (int)PageLine.Invisible)),
            Card(M, "mg_tinta_de_eco", "Tinta de Eco", 0, 4, "epico", Skill, "escribe en tu Página en Blanco: repite todo lo que hay encima de esta línea", block: 6, c: Do(CommandKind.Ink, (int)PageLine.Echo)),
            Card(M, "mg_grimorio_viviente", "Grimorio Viviente", 2, 5, "epico", Power, "si no tienes Página, te da una; cada vez que juegas otra carta de 1 de maná o más, tu Página se lee sola y gratis", c: Do(CommandKind.LivingGrimoire)),
            // El Mago · Relojería: Citas, effects with a date
            Card(M, "mg_carta_al_futuro", "Carta al Futuro", 1, 1, "magia", Skill, "Cita en 2 turnos: +2 de maná y roba 2", c: Do(CommandKind.DateMana, 2, 2)),
            Card(M, "mg_escudo_de_manana", "Escudo de Mañana", 1, 1, "escudo", Skill, "Cita en 1 turno y otra en 2: 14 de escudo cada una", c: new[] { Do(CommandKind.DateBlock, 14, 1), Do(CommandKind.DateBlock, 14, 2) }),
            Card(M, "mg_meteoro_perezoso", "Meteoro Perezoso", 1, 2, "acero", Attack, "Cita en 3 turnos: 34 de daño a todos", c: Do(CommandKind.DateMeteor, 34, 3)),
            Card(M, "mg_adelantar_el_reloj", "Adelantar el Reloj", 0, 2, "magia", Skill, "todas tus Citas se adelantan 1 turno", draw: 1, c: Do(CommandKind.AdvanceDates)),
            Card(M, "mg_cita_doble", "Cita Doble", 0, 4, "magia", Skill, "duplica todas tus Citas pendientes", c: Do(CommandKind.DoubleDates)),
            Card(M, "mg_el_dia_senalado", "El Día Señalado", 2, 5, "epico", Power, "dos Citas en 1 turno: 20 de daño a todos cada una; si 2 Citas o más caen el mismo turno, cada una ocurre 3 veces", c: new[] { Do(CommandKind.MarkedDay), Do(CommandKind.DateMeteor, 20, 1), Do(CommandKind.DateMeteor, 20, 1) }),
            // El Mago · Invierno
            Layered(M, "mg_picahielo", "Picahielo", 1, 1, "acero", Attack, false,
                new EffectLayer(EffectCondition.Always, 7, element: ElementKind.Water, stacks: 2, commands: new[] { Do(CommandKind.IceBite, 10) }, text: "aplica 2 de Agua; si está Congelado, 10 de daño más y roba 1")),
            Layered(M, "mg_estalactita", "Estalactita", 2, 2, "acero", Attack, false,
                new EffectLayer(EffectCondition.Always, 11, element: ElementKind.Air, stacks: 2, text: "aplica 2 de Aire"), new EffectLayer(EffectCondition.Reaction, 11, text: "+11 de daño")),
            Card(M, Shatter, "Hacer Añicos", 1, 3, "acero", Attack, "solo si está Congelado: pierde el 50 % de su vida máxima (jefes y élites, el 25 %) y se descongela", 12, c: Do(CommandKind.Shatter, 50)),
            Card(M, "mg_ventisca_eterna", "Ventisca Eterna", 0, 4, "magia", Power, "cada vez que congelas a un enemigo, los demás reciben 4 de Agua. Al jugarla, 4 de Agua a todos", c: Do(CommandKind.EternalBlizzard, 4)),
            Card(M, "mg_era_glacial", "Era Glacial", 1, 5, "epico", Power, "congela a todos; los enemigos normales Congelados no despiertan hasta que los golpees, y jefes y élites Congelados reciben el doble de daño", c: Do(CommandKind.IceAge)),
            // El Mago · Magia Salvaje: nothing stays what it was
            Card(M, BrokenSpell, "Hechizo Roto", 1, 2, "magia", Skill, "cada vez que la robas se reescribe con 3 efectos al azar", c: Do(CommandKind.BrokenSpell, WildEffects)),
            Card(M, "mg_polimorfia", "Polimorfia", 0, 3, "magia", Skill, "cambia a un enemigo normal por otro al azar del piso 1. Agotar", c: Do(CommandKind.Polymorph)),
            Card(M, "mg_numeros_locos", "Números Locos", 0, 4, "magia", Skill, "los números de cada carta de tu mano suben al azar, hasta el triple, este combate", c: Do(CommandKind.CrazyNumbers)),
            Card(M, "mg_magia_salvaje", "Magia Salvaje", 1, 5, "epico", Power, "cada carta que juegas se convierte en otra mejorada al azar de tu clase, de una rareza más, que cuesta 1 menos este combate", c: Do(CommandKind.WildMagic)),
            // El Mago · Números Rojos: mana owed, paid when the next turn starts
            Card(M, "mg_fiado", "Fiado", 0, 1, "magia", Skill, "+2 de maná; debes 2 de maná", c: Do(CommandKind.Credit, 2)),
            Card(M, "mg_intereses", "Intereses", 1, 2, "acero", Attack, "6 de daño más por cada maná que debas", 8, c: Do(CommandKind.Interest, 6)),
            Card(M, "mg_numeros_rojos", "Números Rojos", 1, 3, "magia", Power, "cada turno puedes gastar hasta 4 de maná que no tienes: lo quedas a deber. Mientras debas, Vacío siempre se activa", c: Do(CommandKind.RedNumbers, 4)),
            Card(M, "mg_embargo", "Embargo", 0, 4, "acero", Skill, "inflige a todos 30 de daño por cada maná que debas y dejas de deber. Agotar", c: Do(CommandKind.Seize, 30)),
            Card(M, "mg_bancarrota", "Bancarrota", 0, 5, "epico", Power, "puedes deber todo el maná que quieras; si terminas un turno debiendo más de 12, mueres", draw: 1, c: Do(CommandKind.Bankruptcy)),

            // La Guerrera · El Arsenal: a weapon stays equipped until another one takes its place
            Card(W, Spear, "Lanza Larga", 1, 1, "acero", Skill, "tus Ataques a un enemigo le hacen la mitad de su daño a otro", draw: 1, c: Do(CommandKind.Equip)),
            Card(W, Axe, "Hacha de Verdugo", 1, 1, "acero", Skill, "tus Ataques de 2 de maná o más hacen 8 de daño más", draw: 1, c: Do(CommandKind.Equip)),
            Card(W, Mace, "Mangual", 1, 2, "acero", Skill, "tus Ataques golpean una vez más por 3", draw: 1, c: Do(CommandKind.Equip)),
            Card(W, Scythe, "Guadaña", 1, 3, "acero", Skill, "cuando un Ataque mata, el daño que sobra pasa a otro enemigo y robas 1", draw: 1, c: Do(CommandKind.Equip)),
            Card(W, "wr_cambiar_de_arma", "Cambiar de Arma", 0, 3, "acero", Skill, "equipa gratis un Arma de tu robo o descarte; la que sueltas sale volando: 22 de daño", c: Do(CommandKind.SwapWeapon, 22)),
            Card(W, "wr_maestra_de_armas", "Maestra de Armas", 1, 5, "epico", Power, "equipas 3 Armas al azar y llevas a la vez todas las que hayas equipado en este combate", c: Do(CommandKind.ArmsMistress, 3)),
            // La Guerrera · El Martirio: her Heridas are the fuel
            Card(W, "wr_golpe_imprudente", "Golpe Imprudente", 1, 1, "acero", Attack, "mete 1 Herida en tu descarte", 12, c: Do(CommandKind.Wound, 1)),
            Card(W, "wr_tragarse_el_dolor", "Tragarse el Dolor", 0, 2, "magia", Skill, "+1 de maná; mete 2 Heridas en tu pila de robo", c: new[] { Do(CommandKind.ManaOver, 1), Do(CommandKind.SwallowPain, 2) }),
            Card(W, "wr_costuras", "Costuras", 1, 2, "escudo", Skill, "agota las Heridas de tu mano: 6 de escudo y roba 1 por cada una", c: Do(CommandKind.StitchWounds, 6)),
            Card(W, "wr_orgullo_de_cicatrices", "Orgullo de Cicatrices", 1, 3, "magia", Power, "cada vez que robas una Herida, +2 de Fuerza", c: Do(CommandKind.ScarPride, 2)),
            Card(W, "wr_dolor_util", "Dolor Útil", 1, 4, "epico", Power, "tus Heridas se pueden jugar: cuestan 0 y hacen 14 de daño a un enemigo al azar. Mete 2 en tu pila de robo", c: new[] { Do(CommandKind.UsefulPain, 14), Do(CommandKind.SwallowPain, 2) }),
            Card(W, "wr_el_martirio", "El Martirio", 1, 5, "acero", Attack, "mete 2 Heridas en tu descarte; 8 de daño a todos por cada Herida de tu pila de robo, tu mano y tu descarte", c: new[] { Do(CommandKind.Wound, 2), Do(CommandKind.Martyrdom, 8) }),
            // La Guerrera · La Carga: the blow she keeps
            Card(W, "wr_contener_el_brazo", "Contener el Brazo", 0, 1, "acero", Skill, "tu siguiente Ataque de este turno no golpea: su daño se guarda como Carga", block: 5, c: Do(CommandKind.HoldArm)),
            Card(W, "wr_cerrar_la_guardia", "Cerrar la Guardia", 1, 1, "escudo", Skill, "6 de Carga", block: 7, c: Do(CommandKind.Charge, 6)),
            Card(W, "wr_soltar_el_golpe", "Soltar el Golpe", 1, 2, "acero", Attack, "suma el doble de tu Carga y la gasta", 4, c: Do(CommandKind.ReleaseCharge)),
            Card(W, "wr_aguantar_la_respiracion", "Aguantar la Respiración", 0, 4, "magia", Power, "12 de Carga; si terminas tu turno sin haber golpeado a nadie, tu Carga se duplica", draw: 1, c: new[] { Do(CommandKind.Charge, 12), Do(CommandKind.HoldBreath) }),
            Card(W, "wr_golpe_del_juicio", "Golpe del Juicio", 2, 5, "epico", Attack, "10 de Carga; luego duplica tu Carga y la inflige a todos los enemigos, sin gastarla", c: new[] { Do(CommandKind.Charge, 10), Do(CommandKind.Judgment) }),
            // La Guerrera · La Legión: Soldados that strike for her and fall for her
            Card(W, "wr_llamar_a_filas", "Llamar a Filas", 1, 1, "escudo", Skill, "llegan 2 Soldados", c: Do(CommandKind.Soldiers, 2)),
            Card(W, "wr_muro_de_escudos", "Muro de Escudos", 1, 2, "escudo", Skill, "3 de escudo más por cada Soldado", block: 5, c: Do(CommandKind.ShieldWall, 3)),
            Layered(W, "wr_juramento_de_sangre", "Juramento de Sangre", 0, 2, "magia", Skill, false,
                Base("pierdes 4 de vida y llegan 2 Soldados", c: new[] { Do(CommandKind.LoseHp, 4), Do(CommandKind.Soldiers, 2) }), new EffectLayer(EffectCondition.Fury, 0, commands: new[] { Do(CommandKind.Soldiers, 1) }, text: "llega 1 más")),
            Card(W, "wr_a_la_carga", "¡A la Carga!", 1, 3, "acero", Attack, "cada Soldado golpea ahora por 7 más tu Fuerza", 6, c: Do(CommandKind.SoldiersCharge, 7)),
            Card(W, "wr_la_ultima_reina", "La Última Reina", 1, 5, "epico", Power, "llegan 4 Soldados; tus Soldados golpean con tu Fuerza, cada enemigo que muere se levanta como uno más y los que sigan vivos te acompañan al siguiente combate", c: new[] { Do(CommandKind.Soldiers, 4), Do(CommandKind.LastQueen) }),

            // La Pícara · La Falsificadora: a false copy leaves the fight when played
            Card(R, CheapCopy, "Copia Barata", 0, 1, "magia", Skill, "mete en tu mano una copia falsa de la última carta que jugaste", c: Do(CommandKind.CheapCopy)),
            Card(R, "r_gemelas_sospechosas", "Gemelas Sospechosas", 1, 2, "acero", Attack, "10 de daño más por cada carta repetida que tengas en la mano", 9, c: Do(CommandKind.Twins, 10)),
            Card(R, "r_firma_falsa", "Firma Falsa", 0, 4, "magia", Power, "tus copias falsas cuestan 0; mete en tu mano una de otra carta que tengas en ella", c: Do(CommandKind.FalseSignature)),
            Card(R, "r_obra_maestra", "Obra Maestra", 0, 5, "epico", Skill, "elige una carta de tu mano: las demás se convierten en copias falsas de ella, que cuestan 0 este turno. Agotar", c: Do(CommandKind.Masterpiece)),

            // Neutral · La Bestia: the cards only say what they are
            Card(N, "a_garra_de_la_bestia", "Garra de la Bestia", 0, 1, "acero", Attack, "Pieza de la Bestia", 5),
            Card(N, "a_colmillo_de_la_bestia", "Colmillo de la Bestia", 1, 2, "acero", Attack, "te curas 2. Pieza de la Bestia", 7, c: Do(CommandKind.Heal, 2)),
            Card(N, "e_cola_de_la_bestia", "Cola de la Bestia", 1, 2, "escudo", Skill, "Pieza de la Bestia", block: 6, draw: 1),
            Card(N, "m_ojo_de_la_bestia", "Ojo de la Bestia", 0, 3, "magia", Skill, "roba 1; si es un Ataque, cuesta 0 este turno. Pieza de la Bestia", c: Do(CommandKind.EyeDraw, 1)),
            Card(N, "e_corazon_de_la_bestia", "Corazón de la Bestia", 1, 4, "epico", Skill, "te curas 12. Pieza de la Bestia. Agotar", c: Do(CommandKind.Heal, 12)),
            // Neutral · El Acaparador: the bigger the deck, the better
            Card(N, "e_todo_sirve", "Todo Sirve", 1, 1, "escudo", Skill, "1 de escudo más por cada 4 cartas de tu mazo", block: 5, c: Do(CommandKind.HoardBlock, 4)),
            Card(N, "a_torre_de_cartas", "Torre de Cartas", 2, 3, "acero", Attack, "2 de daño por cada carta de tu mazo", c: Do(CommandKind.CardTower)),
            Card(N, "m_acaparar", "Acaparar", 0, 3, "magia", Skill, "si ganas este combate, te llevas todas las cartas de la recompensa. Agotar", draw: 1, c: Do(CommandKind.HoardReward)),
            Card(N, "m_biblioteca_infinita", "Biblioteca Infinita", 1, 5, "epico", Power, "cada turno robas 1 carta más por cada 15 cartas de tu mazo (máximo 3)", c: Do(CommandKind.InfiniteLibrary, 15)),
            // Neutral · support
            Card(N, "m_nudo_en_el_panuelo", "Nudo en el Pañuelo", 0, 1, "magia", Skill, "guarda una carta de tu mano: vuelve en tu siguiente turno y cuesta 1 menos", c: Do(CommandKind.Knot, 1)),
            Card(N, "m_brujula_vieja", "Brújula Vieja", 0, 2, "magia", Skill, "elige 1 de 4 cartas al azar de tu pila de robo: va a tu mano", c: Do(CommandKind.Compass, 4)),
            Card(N, "m_revolver_la_ceniza", "Revolver la Ceniza", 0, 4, "magia", Skill, "devuelve a tu mano una carta agotada. Agotar", draw: 1, c: Do(CommandKind.StirAshes)),
        });

        /// <summary>El Brujo's version of the cards whose number sits in their rule (the others get cheaper or draw one more).</summary>
        private static readonly Dictionary<string, CardDefinition> Plus = new[] {
            Card(M, "mg_escudo_de_manana", "Escudo de Mañana", 1, 1, "escudo", Skill, "", plus: true, c: new[] { Do(CommandKind.DateBlock, 19, 1), Do(CommandKind.DateBlock, 19, 2) }),
            Card(M, "mg_meteoro_perezoso", "Meteoro Perezoso", 1, 2, "acero", Attack, "", plus: true, c: Do(CommandKind.DateMeteor, 46, 3)),
            Card(M, BrokenSpell, "Hechizo Roto", 1, 2, "magia", Skill, "", plus: true, c: Do(CommandKind.BrokenSpell, WildEffects + 1)),
            Card(M, "mg_embargo", "Embargo", 0, 4, "acero", Skill, "", plus: true, c: Do(CommandKind.Seize, 42)),
            Card(W, "wr_llamar_a_filas", "Llamar a Filas", 1, 1, "escudo", Skill, "", plus: true, c: Do(CommandKind.Soldiers, 3)),
            Card(W, "wr_el_martirio", "El Martirio", 1, 5, "acero", Attack, "", plus: true, c: new[] { Do(CommandKind.Wound, 2), Do(CommandKind.Martyrdom, 11) }),
            Card(W, "wr_a_la_carga", "¡A la Carga!", 1, 3, "acero", Attack, "", 9, plus: true, c: Do(CommandKind.SoldiersCharge, 10)),
            Card(N, "e_corazon_de_la_bestia", "Corazón de la Bestia", 1, 4, "epico", Skill, "", plus: true, c: Do(CommandKind.Heal, 18)),
            Card(N, "m_brujula_vieja", "Brújula Vieja", 0, 2, "magia", Skill, "", plus: true, c: Do(CommandKind.Compass, 6)),
        }.ToDictionary(c => c.Id);

        /// <summary>The upgraded card, or null when the generic rule applies.</summary>
        internal static CardDefinition UpgradeOf(CardDefinition card) =>
            card.IsFusion || card.Upgraded || card.NumberScale != 100 || !Plus.TryGetValue(card.Id, out var plus) ? null : plus.WithMarks(card);

        // ------------------------------------------------------------------ relics
        private static RelicDefinition Relic(string id, string name, string description, int rarity, string tag, string classId = N) =>
            new RelicDefinition(id, name, description, rarity, tag, classId);

        public static readonly IReadOnlyList<RelicDefinition> Relics = Array.AsReadOnly(new[] {
            Relic("r_bookmark", "Marcapáginas", "Al obtenerla, ganas una Página en Blanco si no tienes. Empiezas cada combate con ella en la mano y cuesta 0.", 2, Bookmark, M),
            Relic("r_double_inkwell", "Tintero Doble", "La primera Tinta que juegas cada turno escribe su línea dos veces.", 4, "double_inkwell", M),
            Relic("r_stained_planner", "Agenda Manchada", "Cada vez que se cumple una Cita, ganas 10 de escudo.", 2, "stained_planner", M),
            Relic("r_cuckoo_clock", "Reloj de Cuco", "Al empezar cada combate, una carta al azar de tu mano se juega gratis como Cita para tu próximo turno y robas otra.", 3, "cuckoo_clock", M),
            Relic("r_ice_tip", "Punta de Hielo", "Tus Ataques contra enemigos Congelados hacen 18 de daño más.", 1, "ice_tip", M),
            Relic("r_snowman", "Muñeco de Nieve", "La primera vez cada turno que un enemigo pierde su acción por estar Congelado, robas 1 carta.", 3, "snowman", M),
            Relic("r_crooked_wand", "Varita Torcida", "Las cartas que se transforman en combate cuestan 0 la primera vez que las juegas.", 3, "crooked_wand", M),
            Relic("r_funhouse_mirror", "Espejo de Feria", "Al empezar cada combate, los números de 2 cartas al azar de tu mazo se triplican hasta que acabe.", 5, "funhouse_mirror", M),
            Relic("r_tab_book", "Libreta de Fiado", "La primera vez cada turno que quedas a deber maná, robas 1 carta.", 2, "tab_book", M),
            Relic("r_blood_quill", "Pluma de Sangre", "Al empezar tu turno, tu deuda de maná se paga con vida: 1 por cada maná.", 4, "blood_quill", M),
            Relic("r_copper_still", "Alambique de Cobre", "La segunda reacción que provocas cada turno ocurre 2 veces.", 3, "copper_still", M),
            Relic("r_firefly_jar", "Tarro de Luciérnagas", "Si empiezas tu turno con más maná que tu máximo, robas 1 carta por cada 1 de más.", 3, "firefly_jar", M),
            Relic("r_scratched_record", "Disco Rayado", "Cada vez que una carta se juega sola o se repite, ganas 6 de escudo.", 2, "scratched_record", M),
            Relic("r_student_robe", "Bata de Estudiante", "Si terminas tu turno sin haber jugado Ataques, ganas 12 de escudo.", 1, "student_robe", M),

            Relic("r_twin_scabbard", "Cinto de Dos Vainas", "Empiezas cada combate con un Arma al azar equipada y puedes llevar 2 a la vez.", 4, "twin_scabbard", W),
            Relic("r_thorn_rosary", "Rosario de Espinas", "Cada Herida que robas te hace robar otra carta.", 3, "thorn_rosary", W),
            Relic("r_bandaged_fist", "Puño Vendado", "Empiezas cada combate con 20 de Carga.", 2, "bandaged_fist", W),
            Relic("r_recruit_drum", "Tambor de Reclutas", "Empiezas cada combate con 2 Soldados.", 1, "recruit_drum", W),
            Relic("r_roll_of_fallen", "Lista de Caídos", "Cada vez que cae un Soldado, ganas 2 de Fuerza ese combate.", 4, "roll_of_fallen", W),
            Relic("r_lead_knuckles", "Nudillos de Plomo", "Tu Fuerza cuenta el triple en tu primer Ataque de cada turno.", 3, "lead_knuckles", W),
            Relic("r_mortar", "Argamasa", "La primera vez cada turno que ganas 10 de escudo o más de una vez, robas 1 carta.", 2, "mortar", W),
            Relic("r_oath_dagger", "Daga del Juramento", "Cada vez que pierdes vida por tus cartas, todos los enemigos pierden 5 veces eso.", 5, "oath_dagger", W),

            Relic("r_fake_bill", "Billete Falso", "Al empezar cada combate, mete en tu mano una copia falsa de una carta al azar de tu mazo, que cuesta 0.", 2, "fake_bill", R),
            Relic("r_pocket_press", "Imprenta de Bolsillo", "Tus copias falsas ya no se agotan al jugarlas: van a tu descarte.", 4, "pocket_press", R),

            Relic("r_beast_collar", "Collar de la Bestia", "Cuenta como una Pieza de la Bestia.", 4, "beast_collar"),
            Relic("r_wheelbarrow", "Carretilla", "Cada vez que añades una carta a tu mazo, ganas 10 de oro y 2 de vida máxima.", 3, Wheelbarrow),
            Relic("r_ash_urn", "Urna de Cenizas", "Cada 2 cartas que se agotan en un combate, ganas 1 de maná y robas 1 carta.", 3, "ash_urn"),
            Relic("r_vigil_lantern", "Farol de Vigilia", "Desde el turno 4 de cada combate, empiezas tu turno con 7 de escudo.", 2, "vigil_lantern"),
            Relic("r_dowsing_rod", "Vara de Zahorí", "Tus recompensas traen más cartas de la estrategia que más llevas en el mazo.", 4, DowsingRod),
            Relic("r_music_box", "Caja de Música", "Tus reliquias que actúan al empezar el combate actúan otra vez cada 3 turnos.", 5, "music_box"),
        });
        public const string Bookmark = "bookmark", Wheelbarrow = "wheelbarrow", DowsingRod = "dowsing_rod";
        public const int WheelbarrowGold = 10, WheelbarrowHp = 2, DowsedCards = 2;

        private static readonly HashSet<string> CardIds = new HashSet<string>(Cards.Select(c => c.Id));
        private static readonly HashSet<string> RelicIds = new HashSet<string>(Relics.Select(r => r.Id));
        public static bool IsCard(string id) => id != null && CardIds.Contains(id);
        public static bool IsRelic(string id) => id != null && RelicIds.Contains(id);

        // ------------------------------------------------------------------ what the rules ask about a card
        private static readonly HashSet<string> Weapons = new HashSet<string> { Spear, Axe, Mace, Scythe };
        /// <summary>Arma: played, it stays equipped (the screen calls its type "Arma").</summary>
        public static bool IsWeapon(string cardId) => cardId != null && Weapons.Contains(cardId);
        public static readonly IReadOnlyList<string> BeastPieces = Array.AsReadOnly(new[] {
            "a_garra_de_la_bestia", "a_colmillo_de_la_bestia", "e_cola_de_la_bestia", "m_ojo_de_la_bestia", "e_corazon_de_la_bestia" });
        /// <summary>A weapon that no deck holds (Cinto de Dos Vainas).</summary>
        internal static int WeaponCount => WeaponCards.Length;
        internal static CardDefinition NewWeapon(int index) => WeaponCards[index].Copy();
        private static readonly CardDefinition[] WeaponCards = Cards.Where(c => IsWeapon(c.Id)).ToArray();
        public static bool IsBeastPiece(string cardId) => cardId != null && BeastPieces.Contains(cardId);
        public static bool IsInk(string cardId) => cardId != null && cardId.StartsWith("mg_tinta_", StringComparison.Ordinal);

        private static readonly HashSet<string> ExhaustIds = new HashSet<string> {
            "mg_polimorfia", "mg_embargo", "r_obra_maestra", "e_corazon_de_la_bestia", "m_acaparar", "m_revolver_la_ceniza" };
        /// <summary>Agotar: the card leaves the fight when played.</summary>
        public static bool Exhausts(string cardId) => cardId != null && ExhaustIds.Contains(cardId);

        /// <summary>Cards La Alquimista cannot melt with another: the ones the rules know by name (Página, inks, Armas, pieces of the Bestia),
        /// the ones that change shape, the ones that ask the player to choose and the ones a fused power would repeat every turn.</summary>
        private static readonly HashSet<string> Unfusible = new HashSet<string>(BeastPieces.Concat(Weapons)) {
            Page, "mg_tinta_roja", "mg_tinta_elemental", "mg_tinta_de_plata", "mg_tinta_invisible", "mg_tinta_de_eco", BrokenSpell, Shatter, "mg_cita_doble", "mg_polimorfia",
            "mg_numeros_locos", "mg_embargo", "wr_cambiar_de_arma", "wr_golpe_del_juicio", CheapCopy, "r_obra_maestra", "m_acaparar", "m_nudo_en_el_panuelo", "m_brujula_vieja", "m_revolver_la_ceniza" };
        public static bool CanFuse(string cardId) => cardId == null || !Unfusible.Contains(cardId);

        private static readonly HashSet<CommandKind> Numbers = new HashSet<CommandKind> {
            CommandKind.LoseHp, CommandKind.Heal, CommandKind.Strength, CommandKind.Mana, CommandKind.Strike, CommandKind.Area, CommandKind.RawArea, CommandKind.RawHit, CommandKind.MageArea,
            CommandKind.RandomHit, CommandKind.HideDaggers, CommandKind.ElementSwing, CommandKind.DrawBlades, CommandKind.Bribe,
            CommandKind.EyeForEye, CommandKind.ShatterArmor, CommandKind.BloodDebt, CommandKind.Forge, CommandKind.Comet, CommandKind.RuneTrap, CommandKind.FlameCloak, CommandKind.ArcaneLink,
            CommandKind.Overflow, CommandKind.FamiliarAct, CommandKind.LeftHand, CommandKind.TrapCard, CommandKind.StealStrength, CommandKind.Thirteen, CommandKind.HandCharm, CommandKind.CurseDeck,
            CommandKind.WindRose, CommandKind.FifthElement, CommandKind.FireAll, CommandKind.BurstBoil, CommandKind.CoinToss, CommandKind.PokerHand, CommandKind.Supernova, CommandKind.BurnShips, CommandKind.LastWish,
            CommandKind.DateMana, CommandKind.DateBlock, CommandKind.DateMeteor, CommandKind.IceBite, CommandKind.EternalBlizzard, CommandKind.ManaOver, CommandKind.Credit, CommandKind.Interest, CommandKind.RedNumbers,
            CommandKind.Seize, CommandKind.SwapWeapon, CommandKind.Wound, CommandKind.SwallowPain, CommandKind.StitchWounds, CommandKind.UsefulPain, CommandKind.Martyrdom, CommandKind.Charge, CommandKind.Soldiers,
            CommandKind.ShieldWall, CommandKind.SoldiersCharge, CommandKind.Twins, CommandKind.EyeDraw, CommandKind.Convergence, CommandKind.FireHeart, CommandKind.LifeShare, CommandKind.Rage };
        /// <summary>The amount of this command is the size of an effect (Números Locos changes it), not a condition, a place or a divisor.</summary>
        internal static bool HasNumber(CommandKind kind) => Numbers.Contains(kind) || BreakerContent.HasNumber(kind);
        /// <summary>The same for a command: the ones of <see cref="LegendContent"/> say what they are in their other number.</summary>
        internal static bool HasNumber(CardCommand c) => c.Kind >= CommandKind.Act ? LegendContent.HasNumber(c) : HasNumber(c.Kind);

        // ------------------------------------------------------------------ the Página
        /// <summary>What is written on a Página en Blanco, from the first line to the last (nothing for any other card).</summary>
        public static List<PageLine> Lines(CardDefinition card)
        {
            var lines = new List<PageLine>();
            if (card == null || card.Id != Page) return lines;
            for (var rest = card.Growth; rest > 0 && lines.Count < PageLines; rest /= InkBase)
                if (Enum.IsDefined(typeof(PageLine), rest % InkBase)) lines.Add((PageLine)(rest % InkBase));
            return lines;
        }

        /// <summary>The Página en Blanco, or one of the Tintas that write in it.</summary>
        public static bool IsPageOrInk(string id) => id == Page || id != null && id.StartsWith("mg_tinta_", StringComparison.Ordinal);

        /// <summary>The same Página with one more line at the bottom (full: itself).</summary>
        public static CardDefinition Write(CardDefinition page, PageLine line)
        {
            var lines = Lines(page);
            if (page.Id != Page || lines.Count >= PageLines) return page;
            var place = 1; for (var i = 0; i < lines.Count; i++) place *= InkBase;
            var written = page.WithGrowth(page.Growth + (int)line * place);
            return line == PageLine.Invisible ? written.WithCost(written.Cost - 1) : written;
        }

        /// <summary>The words of a line ("6 de daño", "2 de Fuego", "Eco").</summary>
        public static string LineText(PageLine line)
        {
            switch (line)
            {
                case PageLine.Red: return RedInkDamage + " de daño";
                case PageLine.Fire: return ElementInkStacks + " de Fuego";
                case PageLine.Water: return ElementInkStacks + " de Agua";
                case PageLine.Earth: return ElementInkStacks + " de Tierra";
                case PageLine.Air: return ElementInkStacks + " de Aire";
                case PageLine.RedPlus: return BetterRedInk + " de daño";
                case PageLine.FirePlus: return BetterElementInk + " de Fuego";
                case PageLine.WaterPlus: return BetterElementInk + " de Agua";
                case PageLine.EarthPlus: return BetterElementInk + " de Tierra";
                case PageLine.AirPlus: return BetterElementInk + " de Aire";
                case PageLine.Silver: return "roba 1";
                case PageLine.Invisible: return "cuesta 1 menos";
                default: return "Eco";
            }
        }

        /// <summary>How many times the lines that do something are read in all (each Eco doubles what is above it).</summary>
        public static int Readings(IReadOnlyList<PageLine> lines) => 1 << lines.Count(l => l == PageLine.Echo);

        // ------------------------------------------------------------------ strategies (Vara de Zahorí)
        private static readonly Dictionary<string, string[]> Named = new Dictionary<string, string[]> {
            ["grimorio"] = new[] { Page, "mg_tinta_roja", "mg_tinta_elemental", "mg_tinta_de_plata", "mg_tinta_invisible", "mg_tinta_de_eco", "mg_grimorio_viviente" },
            ["relojeria"] = new[] { "mg_carta_al_futuro", "mg_escudo_de_manana", "mg_meteoro_perezoso", "mg_adelantar_el_reloj", "mg_cita_doble", "mg_el_dia_senalado", "mg_cometa_lejano" },
            ["invierno"] = new[] { "mg_picahielo", "mg_estalactita", Shatter, "mg_ventisca_eterna", "mg_era_glacial" },
            ["salvaje"] = new[] { BrokenSpell, "mg_polimorfia", "mg_numeros_locos", "mg_magia_salvaje" },
            ["deuda"] = new[] { "mg_fiado", "mg_intereses", "mg_numeros_rojos", "mg_embargo", "mg_bancarrota" },
            ["arsenal"] = new[] { Spear, Axe, Mace, Scythe, "wr_cambiar_de_arma", "wr_maestra_de_armas" },
            ["martirio"] = new[] { "wr_golpe_imprudente", "wr_tragarse_el_dolor", "wr_costuras", "wr_orgullo_de_cicatrices", "wr_dolor_util", "wr_el_martirio", "m_herencia_maldita" },
            ["carga"] = new[] { "wr_contener_el_brazo", "wr_cerrar_la_guardia", "wr_soltar_el_golpe", "wr_aguantar_la_respiracion", "wr_golpe_del_juicio" },
            ["legion"] = new[] { "wr_llamar_a_filas", "wr_muro_de_escudos", "wr_juramento_de_sangre", "wr_a_la_carga", "wr_la_ultima_reina" },
            ["falsificadora"] = new[] { CheapCopy, "r_gemelas_sospechosas", "r_firma_falsa", "r_obra_maestra", "r_mano_de_poker", "m_reflejo_roto" },
            ["bestia"] = BeastPieces.ToArray(),
            ["acaparador"] = new[] { "e_todo_sirve", "a_torre_de_cartas", "m_acaparar", "m_biblioteca_infinita" },
            ["cadenas"] = new[] { "wr_hierro_en_bruto", "r_el_plan", "m_primer_deseo" },
            ["azar"] = new[] { "r_racha", "r_moneda_al_aire", "m_dado_del_destino", "r_farol" },
        };
        private static readonly Dictionary<string, List<string>> NamedOf = Named.Concat(BreakerContent.Named).Concat(LegendContent.Named).Concat(StrategyPaths.Cards).SelectMany(p => p.Value.Select(id => (id, p.Key))).GroupBy(p => p.id).ToDictionary(g => g.Key, g => g.Select(p => p.Key).ToList());

        /// <summary>The strategies a card belongs to: the ones it was made for and the ones its keywords, elements and commands tell.</summary>
        public static HashSet<string> StrategiesOf(CardDefinition card)
        {
            var found = new HashSet<string>();
            if (card == null) return found;
            foreach (var leaf in CardFusion.Leaves(card))
            {
                if (NamedOf.TryGetValue(leaf.Id, out var named)) found.UnionWith(named);
                if (leaf.Cost == 0 && leaf.ClassId == "rogue" && leaf.Kind != CardKind.Status) found.Add("cero");
                if (leaf.Effects == null) continue;
                foreach (var layer in leaf.Effects)
                {
                    if (layer.Condition != EffectCondition.Always) found.Add(layer.Condition == EffectCondition.Reaction ? "elementos" : layer.Condition.ToString().ToLowerInvariant());
                    if (layer.Element.HasValue && layer.Stacks > 0) found.Add("elementos");
                    foreach (var command in layer.Commands) if ((command.Kind == CommandKind.Act ? StrategyOf(LegendRule.Unfold(command.Times).deed) : StrategyOf(command.Kind)) is string of) found.Add(of);
                    foreach (var command in layer.TurnCommands) if (StrategyOf(command.Kind) is string of) found.Add(of);
                }
            }
            return found;
        }

        private static string StrategyOf(Deed deed)
        {
            switch (deed)
            {
                case Deed.Strength: case Deed.StrengthTimes: return "fuerza";
                case Deed.Heal: return "cura";
                case Deed.Weak: case Deed.Vulnerable: case Deed.Mark: return "males";
                default: return null;
            }
        }
        private static string StrategyOf(CommandKind kind)
        {
            switch (kind)
            {
                case CommandKind.Poison: case CommandKind.PoisonAll: case CommandKind.PoisonBlade: case CommandKind.PoisonDouble: case CommandKind.Contagion: case CommandKind.BurstBoil: case CommandKind.EternalPlague: return "veneno";
                case CommandKind.HideDaggers: case CommandKind.DaggerMaster: case CommandKind.DrawBlades: case CommandKind.KnifeDeck: return "dagas";
                case CommandKind.FanFlames: case CommandKind.Combustion: case CommandKind.CombustionAll: case CommandKind.FireHeart: case CommandKind.Archmage: case CommandKind.Catalyst: case CommandKind.Convergence:
                case CommandKind.GraniteSkin: case CommandKind.HurricaneEye: case CommandKind.WindRose: case CommandKind.FifthElement: case CommandKind.Conjunction: case CommandKind.ElementSwing: return "elementos";
                case CommandKind.LoseHp: case CommandKind.Berserker: case CommandKind.SecondSkin: case CommandKind.IronWill: case CommandKind.BoilingBlood: case CommandKind.SharePain: case CommandKind.CheaperByPain: case CommandKind.BloodCoin: return "fury";
                case CommandKind.ShieldBash: case CommandKind.DoubleBlock: case CommandKind.RetainBlock: case CommandKind.LivingArmor: case CommandKind.SteelSkin: case CommandKind.BlockToStrength: return "endure";
                case CommandKind.DiscardRandom: case CommandKind.DiscardBlock: case CommandKind.DiscardAttackArea: case CommandKind.EmptyPockets: case CommandKind.Scavenge: case CommandKind.NothingToLose: case CommandKind.TrapCard: return "spoil";
                case CommandKind.TwinShadow: case CommandKind.ComboAlways: case CommandKind.PerfectChain: case CommandKind.Flurry: return "combo";
                case CommandKind.Bribe: case CommandKind.Pickpocket: case CommandKind.Loot: return "oro";
                case CommandKind.Strength: case CommandKind.DoubleStrength: return "fuerza";
                case CommandKind.Heal: case CommandKind.Lifesteal: case CommandKind.HealArea: return "cura";
                case CommandKind.WeakenAll: case CommandKind.Mark: return "males";
                default: return null;
            }
        }

        /// <summary>The strategy a deck holds the most cards of (at least two; "" when it has none). Ties: the first by name.</summary>
        public static string MainStrategy(IEnumerable<CardDefinition> deck) => StrategiesIn(deck).FirstOrDefault() ?? "";

        /// <summary>The strategies a deck holds at least two cards of, the ones with most cards first.</summary>
        public static List<string> StrategiesIn(IEnumerable<CardDefinition> deck) => deck.SelectMany(StrategiesOf).GroupBy(s => s).Select(g => (name: g.Key, count: g.Count())).Where(g => g.count >= 2)
            .OrderByDescending(g => g.count).ThenBy(g => g.name, StringComparer.Ordinal).Select(g => g.name).ToList();

        /// <summary>The strategies a Sobre a Medida can be made for, by the word the player reads on their cards.</summary>
        public static readonly IReadOnlyDictionary<string, string> StrategyNames = new Dictionary<string, string> {
            ["grimorio"] = "Página y Tintas", ["relojeria"] = "Citas", ["invierno"] = "Hielo", ["salvaje"] = "Magia Salvaje", ["deuda"] = "Maná a Deber", ["arsenal"] = "Armas", ["martirio"] = "Heridas",
            ["carga"] = "Carga", ["legion"] = "Soldados", ["falsificadora"] = "Copias", ["bestia"] = "La Bestia", ["multi"] = "Multi", ["mana"] = "Mucho Maná", ["crecer"] = "Cartas que crecen", ["suerte"] = "Suerte",
            ["oro"] = "Oro", ["titan"] = "Vida Máxima", ["sacrificio"] = "Sacrificio", ["veneno"] = "Veneno", ["dagas"] = "Dagas", ["elementos"] = "Elementos", ["fury"] = "Furia", ["endure"] = "Aguante",
            ["spoil"] = "Despojo", ["combo"] = "Combo", ["singular"] = "Singular", ["void"] = "Vacío",
            ["fuerza"] = "Fuerza", ["escudo"] = "Escudo", ["cura"] = "Curarse", ["remate"] = "Rematar", ["mano"] = "Tu mano", ["rafaga"] = "Muchas cartas", ["acaparador"] = "Mazo enorme", ["males"] = "Estados malos",
            ["cero"] = "Coste 0", ["azar"] = "Azar", ["engano"] = "Engaño",
        };

        // ------------------------------------------------------------------ statuses of these rules
        public static readonly IReadOnlyDictionary<StatusKind, string> StatusNames = new Dictionary<StatusKind, string> {
            [StatusKind.Dates] = "Citas", [StatusKind.ManaDebt] = "Maná a Deber", [StatusKind.HeldArm] = "Brazo Contenido", [StatusKind.Charge] = "Carga Acumulada",
            [StatusKind.Soldiers] = "Soldados", [StatusKind.Beast] = "La Bestia", [StatusKind.Hoarding] = "Acaparando",
        };
    }
}
