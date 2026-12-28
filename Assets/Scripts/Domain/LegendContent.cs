using System;
using System.Collections.Generic;
using System.Linq;

namespace LastWish.Domain
{
    /// <summary>
    /// The third lot made to break the game (user, 2026-12-27: «hay que llegar a las 500 […] la idea es que haya combos locos […] que pueda escalar esto infinitamente, hasta exponenciales […]
    /// busca también transformaciones […] si sabes cómo hacerlo, para tener turnos infinitos […] cartas que te permitan robar de manera infinita bajo alguna condición […] cada clase debería poder
    /// llegar a daño infinito de alguna manera […] romper el juego de comprar un montón de reliquias, tener poquitas cartas o muchas»), with nods to the series and games she likes.
    /// <list type="bullet">
    /// <item>Most of its cards and relics are lines of a small language (<see cref="LegendRule"/>: when, what, how much, for each what); the rest have a rule of their own.</item>
    /// <item>Endless draw: Peonza Eterna, Una Sola Sílaba, Más Rápida que la Vista, Motor de Sangre, Movimiento Perpetuo. Endless turns: Cafetera de Cien Tazas.</item>
    /// <item>Families (<see cref="Families"/>): three relics of one of them and she becomes something else.</item>
    /// <item>Relics that break the run and not the fight: burning, melting and pulling without end, relics that bring relics, tiny decks and huge ones.</item>
    /// </list>
    /// The rules are in <see cref="CombatState"/> (CombatState.Legend.cs) and in RunState.Legend.cs; the faces in Resources/Game/Data/legend.json. Like <see cref="BreakerContent"/>, only the menu run offers them.
    /// </summary>
    public static partial class LegendContent
    {
        // ------------------------------------------------------------------ numbers
        public const int SmallDeck = 17, SmallestDeck = 8, CupCards = 10, CompostCards = 5, SwordChance = 3, NineLives = 9, BountyDamage = 4, SacredPercent = 200, MantleTurns = 3, MoneyStep = 60, WinnerCards = 4, SwarmShare = 2, FormMaxHp = 50, SoyBlows = 5, SoyShare = 3;
        public const string Bounty = "a_se_busca", Grain = "a_grano_en_el_tablero", Sequence = "mg_sucesion", Heist = "r_robo_del_siglo", Gates = "wr_las_ocho_puertas", Law = "wr_sangre_llama_a_sangre";

        // ------------------------------------------------------------------ how a card is written
        private const string W = "warrior", M = "mage", R = "rogue", N = "neutral", Steel = "acero", Shield = "escudo", Magic = "magia", Epic = "epico";
        private const CardKind Attack = CardKind.Attack, Skill = CardKind.Skill, Power = CardKind.Power;
        private static readonly Dictionary<string, string[]> words = new Dictionary<string, string[]>();
        /// <summary>The rule of each card as it is written, one line for each layer, with {0}, {1}… where the amounts of its commands go: its face says the numbers it has, improved or not.</summary>
        public static IReadOnlyDictionary<string, string[]> Words => words;
        /// <summary>A line of <see cref="Words"/> with the numbers of these commands.</summary>
        public static string Say(string line, IReadOnlyList<CardCommand> commands) => Agree(string.Format(line, commands.Select(c => (object)c.Amount.ToString()).ToArray()));
        /// <summary>«llega 1 Soldado», «llegan 2 Soldados»: an upgrade must not leave the line in the singular.</summary>
        private static string Agree(string text) => System.Text.RegularExpressions.Regex.Replace(System.Text.RegularExpressions.Regex.Replace(text, @"\bllega (?!1 )(\d)", "llegan $1"), @"\b(?!1 )(\d+) (carta|Soldado|Herida)\b", "$1 $2s");

        private static CardCommand Do(CommandKind kind, int amount = 0, int times = 1) => new CardCommand(kind, amount, times);
        /// <summary>One thing the card does: what, how much, for each what and only if.</summary>
        private static CardCommand A(Deed deed, int amount = 1, Per per = Per.One, int step = 1, If only = If.Always, int value = 0) => new CardCommand(CommandKind.Act, amount, LegendRule.Fold(deed, per, step, only, value));
        /// <summary>A line of <see cref="Vows"/> that stays until the fight is over.</summary>
        private static CardCommand V(int number, int amount = 1) => new CardCommand(CommandKind.Vow, amount, number);
        private static CardDefinition Card(string classId, string id, string name, int cost, int rarity, string theme, CardKind kind, string text, int damage = 0, int block = 0, int draw = 0, ElementKind? element = null, int stacks = 0, bool all = false,
            EffectLayer more = null, params CardCommand[] c)
        {
            words[id] = more == null ? new[] { text } : new[] { text, more.Text };
            var first = new EffectLayer(EffectCondition.Always, damage, block, draw, element: element, stacks: stacks, allEnemies: all, commands: c, text: Say(text, c));
            var layers = more == null ? new[] { first } : new[] { first, new EffectLayer(more.Condition, more.Damage, more.Block, more.Draw, commands: more.Commands.ToArray(), text: Say(more.Text, more.Commands)) };
            return new CardDefinition(id, name, cost, damage, block, draw, 0, false, rarity, classId, theme, effects: layers, kind: kind);
        }
        private static EffectLayer Also(EffectCondition condition, string text, int damage = 0, int block = 0, int draw = 0, params CardCommand[] c) => new EffectLayer(condition, damage, block, draw, commands: c, text: text);

        /// <summary>What the Powers of the lot promise. The number is what a saved card remembers: a line never changes its place.</summary>
        public static readonly IReadOnlyDictionary<int, LegendRule> Vows = new Dictionary<int, LegendRule> {
            [1] = new LegendRule(When.TurnStart, Deed.LoseHp), [2] = new LegendRule(When.Skill, Deed.Soldiers, every: 2), [3] = new LegendRule(When.Attack, Deed.Strength), [4] = new LegendRule(When.Hand, Deed.Weapon),
            [5] = new LegendRule(When.Blocked, Deed.Strength), [6] = new LegendRule(When.Shield, Deed.Hit, 1, Per.Event, 100), [7] = new LegendRule(When.Skill, Deed.Charge), [8] = new LegendRule(When.Pain, Deed.Draw),
            [9] = new LegendRule(When.Pain, Deed.Mana, every: 2), [10] = new LegendRule(When.Date, Deed.Mana), [11] = new LegendRule(When.Date, Deed.Draw), [12] = new LegendRule(When.TurnStart, Deed.Water),
            [13] = new LegendRule(When.TurnEnd, Deed.Area, 1, Per.Mana), [14] = new LegendRule(When.Reaction, Deed.Mana), [15] = new LegendRule(When.Reaction, Deed.Draw), [16] = new LegendRule(When.Hand, Deed.Raise),
            [17] = new LegendRule(When.Card, Deed.PoisonAll, every: 4), [18] = new LegendRule(When.Crit, Deed.Draw), [19] = new LegendRule(When.Forged, Deed.Block), [20] = new LegendRule(When.Combo, Deed.Power),
            [21] = new LegendRule(When.TurnStart, Deed.Power, 1, Per.Gold, 100), [22] = new LegendRule(When.Free, Deed.Mana, every: 3), [23] = new LegendRule(When.Discard, Deed.Draw, every: 2), [24] = new LegendRule(When.Free, Deed.Draw),
            [25] = new LegendRule(When.Hand, Deed.CopyLeft),
        };

        // ------------------------------------------------------------------ cards
        public static readonly IReadOnlyList<CardDefinition> Cards = Array.AsReadOnly(new[] {
            // Neutral: the net, the hundred poems, the wanted posters, the doughnuts…
            Card(N, "a_tirachinas", "Tirachinas", 0, 1, Steel, Attack, "+{0} de daño por cada carta que ya hayas jugado este turno", 3, c: A(Deed.More, 2, Per.Played)),
            Card(N, "m_rosquilla", "Rosquilla", 0, 1, Shield, Skill, "te curas {0}; si quedas con la vida llena, +{1} de maná", c: new[] { A(Deed.Heal, 4), A(Deed.Mana, 1, only: If.FullLife) }),
            Card(N, "a_saque_flotante", "Saque Flotante", 1, 1, Steel, Attack, "aplica {0} de Vulnerable a todos", 6, c: A(Deed.Vulnerable, 1)),
            Card(N, "e_recepcion", "Recepción", 1, 1, Shield, Skill, "el próximo turno robas {0} carta más", block: 7, c: A(Deed.NextDraw, 1)),
            Card(N, "a_remate_rapido", "Remate Rápido", 1, 2, Steel, Attack, "hace el doble si la última carta que jugaste fue una Habilidad", 8, c: A(Deed.Force, 200, only: If.AfterSkill)),
            Card(N, "m_colocacion", "Colocación", 1, 3, Magic, Skill, "la próxima carta que juegues este turno se lanza una vez más", block: 4, c: A(Deed.Encore, 1)),
            Card(N, "e_libero", "Líbero", 1, 2, Shield, Skill, "hasta tu próximo turno, cada golpe que bloquees entero te hace robar {0} carta más al empezarlo", block: 8, c: Do(CommandKind.Libero, 1)),
            Card(N, "a_gira_gira", "¡Gira, Gira!", 1, 2, Steel, Attack, "{0} de daño a todos; si solo queda un enemigo, golpea dos veces más", c: new[] { A(Deed.BlowAll, 5), A(Deed.Blow, 5, only: If.OneEnemy), A(Deed.Blow, 5, only: If.OneEnemy) }),
            Card(N, "a_enviar_la_carta", "Enviar la Carta", 0, 2, Steel, Attack, "agota la carta de más a la derecha de tu mano; si era una Herida o una carta de estado, golpea otra vez por {0} y robas 1", 5, c: Do(CommandKind.SendCard, 12)),
            Card(N, "m_memorizar", "Memorizar", 1, 2, Magic, Skill, "las {0} próximas cartas de tu pila de robo cuestan 0 el turno en que las robes", block: 8, c: Do(CommandKind.Memorize, 3)),
            Card(N, "m_haiku", "Haikú", 1, 4, Magic, Skill, "{0} de escudo, {1} de daño a todos y {2} de cura; con un mazo de 17 cartas o menos, dos veces",
                c: new[] { A(Deed.Block, 5), A(Deed.Area, 7), A(Deed.Heal, 5), A(Deed.Block, 5, only: If.SmallDeck, value: SmallDeck), A(Deed.Area, 7, only: If.SmallDeck, value: SmallDeck), A(Deed.Heal, 5, only: If.SmallDeck, value: SmallDeck) }),
            Card(N, "a_muerte_subita", "Muerte Súbita", 1, 3, Steel, Attack, "hace el triple si es la última carta de tu mano", 15, c: A(Deed.Force, 300, only: If.LastCard)),
            Card(N, "a_tres_sables", "Tres Sables", 2, 3, Steel, Attack, "golpea otra vez por {0} y una tercera por {1}", 7, c: new[] { A(Deed.Blow, 7), A(Deed.Blow, 14) }),
            Card(N, Bounty, "Se Busca", 1, 3, Steel, Attack, "si mata, ganas {0} de oro y hace 4 más de daño para siempre", 10, c: Do(CommandKind.Bounty, 12)),
            Card(N, "m_en_un_descanso", "En un Descanso", 0, 3, Magic, Skill, "guardas todo el maná que te queda: el próximo turno tienes {0} más por cada uno", c: Do(CommandKind.RestNow, 2)),
            Card(N, "m_buenas_noticias", "¡Buenas Noticias!", 1, 3, Magic, Skill, "{0} cartas al azar de cualquier clase entran en tu mano y este turno cuestan 0; una Herida va a tu descarte", c: Do(CommandKind.GoodNews, 2)),
            Card(N, "m_vender_un_monorrail", "Vender un Monorraíl", 1, 3, Magic, Skill, "ganas {0} de oro por cada enemigo vivo y todos reciben {1} de Débil", c: new[] { A(Deed.Gold, 8, Per.Enemies), A(Deed.Weak, 2) }),
            Card(N, "m_ojo_que_copia", "Ojo que Copia", 0, 3, Magic, Skill, "una copia falsa de la última carta que jugaste entra en tu mano y cuesta 0", c: Do(CommandKind.CopyPlayed)),
            Card(N, "m_reunir_energia", "Reunir Energía", 1, 3, Magic, Skill, "si este turno no has jugado Ataques, empiezas el próximo con +{0} Multi", block: 6, c: A(Deed.NextMulti, 2, only: If.NoAttack)),
            Card(N, "m_una_sola_silaba", "Una Sola Sílaba", 0, 4, Magic, Skill, "robas cartas hasta sacar una que cueste maná", c: Do(CommandKind.DrawUntilCosts)),
            Card(N, "m_cien_poemas", "Cien Poemas", 1, 4, Magic, Skill, "+{0} Multi por cada 8 cartas de tu mazo", c: A(Deed.Multi, 1, Per.Deck, 8)),
            Card(N, Grain, "Grano en el Tablero", 0, 4, Steel, Attack, "cada vez que la juegas, su daño se duplica hasta que acabe el combate", 2, c: Do(CommandKind.GrowSelf, 200)),
            Card(N, "a_perder_la_cabeza", "Perder la Cabeza", 1, 4, Steel, Attack, "hace cuatro veces su daño si no te quedan ni maná ni cartas en la mano", 12, c: A(Deed.Force, 400, only: If.NothingLeft)),
            Card(N, "a_segunda_marcha", "Segunda Marcha", 0, 4, Steel, Skill, "pierdes {0} de vida; este turno tus Ataques se lanzan una vez más", c: new[] { A(Deed.LoseHp, 4), A(Deed.AttacksTwice, 1) }),
            Card(N, "m_orden_absoluta", "Orden Absoluta", 1, 4, Magic, Skill, "un enemigo te obedece: su próxima acción es golpear a los suyos con todo, o a sí mismo si está solo. Cada enemigo solo cae una vez", c: Do(CommandKind.Obey)),
            Card(N, "m_contrato_de_estrellas", "Contrato de Estrellas", 0, 4, Magic, Power, "+{0} de maná y +{1} Multi ahora; desde el próximo turno, pierdes {2} de vida al empezar cada uno", c: new[] { A(Deed.Mana, 3), A(Deed.Multi, 3), V(1, 2) }),
            Card(N, "m_voluntad_del_rey", "Voluntad del Rey", 1, 4, Epic, Skill, "los enemigos normales con menos del doble de tu vida pierden su próxima acción; los que no lleguen a la mitad de la tuya, caen", c: Do(CommandKind.KingsWill)),
            Card(N, "m_fruta_maldita", "Fruta Maldita", 1, 4, Epic, Skill, "pone en juego un Poder al azar de cualquier clase; no puedes curarte este turno. Agotar", c: Do(CommandKind.RandomPower)),
            Card(N, "m_barajar_dos_mazos", "Barajar Dos Mazos", 1, 4, Magic, Skill, "una copia falsa de cada carta de tu pila de robo entra en ella. Agotar", c: Do(CommandKind.MirrorDeck)),
            Card(N, "m_requiem", "Réquiem", 1, 5, Epic, Skill, "te quedas en 1 de vida; todos los enemigos pierden {0} veces la vida que perdiste. Agotar", c: Do(CommandKind.Requiem, 2)),
            Card(N, "a_jaque_mate", "Jaque Mate", 2, 5, Epic, Attack, "si el enemigo tiene 3 estados malos distintos o más, cae; si es un jefe, pierde la mitad de la vida que le queda", 16, c: Do(CommandKind.Checkmate, 3)),
            Card(N, "m_una_vez_mas", "Una Vez Más", 3, 5, Epic, Skill, "el combate vuelve a empezar para ti: recuperas la vida con la que entraste, todas tus cartas vuelven a tu pila de robo y robas {0}. Agotar", c: Do(CommandKind.FromTheStart, 5)),
            Card(N, "m_unidad_dobladora", "Unidad Dobladora", 2, 5, Epic, Skill, "se doblan tu Fuerza, tu Destreza, tu escudo, tu Carga y tu Multi. Agotar",
                c: new[] { A(Deed.StrengthTimes, 200), A(Deed.DexterityTimes, 200), A(Deed.BlockTimes, 200), A(Deed.ChargeTimes, 200), A(Deed.MultiTimes, 200) }),

            // La Guerrera
            Card(W, "wr_morderse_el_labio", "Morderse el Labio", 0, 1, Shield, Skill, "pierdes {0} de vida", block: 4, draw: 1, c: A(Deed.LoseHp, 2)),
            Card(W, "wr_toque_de_corneta", "Toque de Corneta", 1, 1, Shield, Skill, "llega {0} Soldado", block: 6, c: A(Deed.Soldiers, 1)),
            Card(W, "wr_respirar_hondo", "Respirar Hondo", 1, 1, Shield, Skill, "{0} de Carga", block: 7, c: A(Deed.Charge, 8)),
            Card(W, "wr_empellon", "Empellón", 1, 1, Steel, Attack, "+{0} de daño por cada 4 de escudo que tengas", 7, c: A(Deed.More, 1, Per.Block, 4)),
            Card(W, "wr_cabezazo", "Cabezazo", 0, 1, Steel, Attack, "pierdes {0} de vida", 8, c: A(Deed.LoseHp, 3)),
            Card(W, "wr_golpe_de_rebote", "Golpe de Rebote", 1, 1, Steel, Attack, "", 6, 5),
            Card(W, "wr_embestida_a_caballo", "Embestida a Caballo", 1, 2, Steel, Attack, "+{0} de daño por cada 2 de Carga, sin gastarla", 8, c: A(Deed.More, 1, Per.Charge, 2)),
            Card(W, "wr_formacion_tortuga", "Formación Tortuga", 1, 2, Shield, Skill, "+{0} de escudo por cada Soldado", block: 7, c: A(Deed.MoreBlock, 2, Per.Soldiers)),
            Card(W, "wr_lanzar_el_arma", "Lanzar el Arma", 1, 2, Steel, Attack, "+{0} de daño por cada Arma que lleves equipada", 10, c: A(Deed.More, 8, Per.Weapons)),
            Card(W, "wr_abrir_la_cicatriz", "Abrir la Cicatriz", 0, 2, Magic, Skill, "+{0} de Fuerza; {1} Herida va a tu descarte", c: new[] { A(Deed.Strength, 2), A(Deed.Wounds, 1) }),
            Card(W, "wr_segundo_plato", "Segundo Plato", 1, 2, Shield, Skill, "te curas {0} y tu vida máxima sube {1} para siempre", c: new[] { A(Deed.Heal, 6), A(Deed.MaxHp, 2) }),
            Card(W, "wr_anda_la_osa", "¡Anda la Osa!", 1, 3, Steel, Attack, "aplica {0} de Vulnerable a todos", 7, c: A(Deed.Vulnerable, 2)),
            Card(W, "wr_piedra_sobre_piedra", "Piedra sobre Piedra", 1, 3, Shield, Skill, "cada vez que la juegas, su escudo se duplica hasta que acabe el combate", block: 6, c: Do(CommandKind.GrowSelf, 200)),
            Card(W, "wr_voluntarios", "Voluntarios", 2, 4, Shield, Power, "cada 2 Habilidades que juegas llega {0} Soldado", c: V(2, 1)),
            Card(W, "wr_colera_creciente", "Cólera Creciente", 1, 3, Steel, Power, "cada Ataque que juegas te da {0} de Fuerza", c: V(3, 1)),
            Card(W, "wr_pisoton", "Pisotón", 2, 3, Steel, Attack, "a todos: {0} de daño por cada 8 de vida máxima que tengas", c: A(Deed.BlowAll, 1, Per.MaxHp, 8)),
            Card(W, "wr_piel_de_gigante", "Piel de Gigante", 1, 3, Shield, Skill, "+{0} de escudo por cada 12 de vida máxima", block: 4, c: A(Deed.MoreBlock, 1, Per.MaxHp, 12)),
            Card(W, "wr_armeria", "Armería", 1, 3, Steel, Power, "al empezar cada turno, un Arma al azar entra en tu mano y cuesta 0", c: V(4, 1)),
            Card(W, "wr_muro_de_hierro", "Muro de Hierro", 1, 3, Shield, Power, "cada golpe que bloqueas entero te da {0} de Fuerza", c: V(5, 2)),
            Card(W, "wr_muralla_de_espejos", "Muralla de Espejos", 1, 4, Shield, Power, "cada vez que ganas escudo, el {0} % golpea a un enemigo al azar", c: V(6, 50)),
            Card(W, "wr_tensar_el_arco", "Tensar el Arco", 1, 4, Steel, Power, "cada Habilidad que juegas te da {0} de Carga", c: V(7, 5)),
            Card(W, "wr_catapulta", "Catapulta", 2, 4, Steel, Attack, "{0} de Carga; después suelta toda tu Carga contra todos los enemigos", c: Do(CommandKind.Catapult, 16)),
            Card(W, "wr_mil_heridas", "Mil Heridas", 1, 4, Steel, Attack, "+{0} de daño por cada Herida que tengas en cualquier parte", 8, c: A(Deed.More, 5, Per.Wounds)),
            Card(W, Law, "Sangre Llama a Sangre", 0, 4, Steel, Attack, "pierdes {0} de vida; si te queda más de la mitad, vuelve a tu mano", 4, c: new[] { A(Deed.LoseHp, 3), Do(CommandKind.ReturnHealthy) }),
            Card(W, "wr_motor_de_sangre", "Motor de Sangre", 1, 5, Epic, Power, "cada vez que pierdes vida por tus cartas robas {0} carta, y una de cada dos veces ganas {1} de maná", c: new[] { V(8, 1), V(9, 1) }),
            Card(W, Gates, "Las Ocho Puertas", 0, 5, Epic, Skill, "tu Fuerza se duplica (al menos +{0}); pierdes 2 de vida, y el doble cada vez que la juegas este combate", c: Do(CommandKind.EightGates, 2)),
            Card(W, "wr_mil_punos", "Mil Puños", 2, 5, Epic, Attack, "golpea además {0} por cada Ataque que ya hayas jugado este combate", 4, c: A(Deed.Strikes, 4, Per.AttacksFight)),

            // El Mago
            Card(M, "mg_escudo_de_rocio", "Escudo de Rocío", 1, 1, Shield, Skill, "", block: 8, element: ElementKind.Water, stacks: 2),
            Card(M, "mg_dardo_certero", "Dardo Certero", 1, 1, Steel, Attack, "", 8, draw: 1),
            Card(M, "mg_manto_de_brasas", "Manto de Brasas", 1, 1, Shield, Skill, "", block: 6, element: ElementKind.Fire, stacks: 2, all: true),
            Card(M, "mg_soplo_helado", "Soplo Helado", 1, 1, Steel, Attack, "", 7, element: ElementKind.Water, stacks: 3),
            Card(M, "mg_varita_de_feria", "Varita de Feria", 0, 1, Magic, Skill, "al azar: {0} de daño, {0} de escudo, 2 de maná o robas 2 cartas", c: Do(CommandKind.Fair, 10)),
            Card(M, "mg_despertador", "Despertador", 0, 2, Magic, Skill, "Cita en 1 turno: +{0} de maná y robas {0}", c: Do(CommandKind.DateMana, 1)),
            Card(M, "mg_guerra_de_nieve", "Guerra de Nieve", 1, 3, Steel, Attack, "golpea dos veces más por {0}", 3, element: ElementKind.Water, stacks: 2, c: new[] { A(Deed.Blow, 3), A(Deed.Blow, 3) }),
            Card(M, "mg_aliento_de_dragon", "Aliento de Dragón", 2, 2, Steel, Attack, "{0} de daño a todos", element: ElementKind.Fire, stacks: 3, all: true, c: A(Deed.BlowAll, 9)),
            Card(M, "mg_viento_de_cola", "Viento de Cola", 0, 2, Magic, Skill, "", draw: 1, element: ElementKind.Air, stacks: 1, all: true),
            Card(M, "mg_reflejo_arcano", "Reflejo Arcano", 1, 2, Shield, Skill, "", block: 6, element: ElementKind.Air, stacks: 2, more: Also(EffectCondition.Reaction, "+6 de escudo", block: 6)),
            Card(M, "mg_estaca_de_roca", "Estaca de Roca", 1, 2, Steel, Attack, "", 7, element: ElementKind.Earth, stacks: 3, more: Also(EffectCondition.Reaction, "+7 de daño", 7)),
            Card(M, "mg_esfera_en_espiral", "Esfera en Espiral", 1, 3, Steel, Attack, "", 9, element: ElementKind.Air, stacks: 3, more: Also(EffectCondition.Reaction, "+12 de daño", 12)),
            Card(M, Sequence, "Sucesión", 0, 3, Steel, Attack, "cada vez que la juegas, su próximo daño es la suma de los dos últimos", 2, c: Do(CommandKind.Fibonacci)),
            Card(M, "mg_segundero", "Segundero", 1, 3, Magic, Power, "cada Cita que se cumple te da {0} de maná y robas {1} carta", c: new[] { V(10, 1), V(11, 1) }),
            Card(M, "mg_pedir_la_luna", "Pedir la Luna", 0, 3, Magic, Skill, "+{0} de maná; quedas a deber {1} para tu próximo turno", c: new[] { A(Deed.Mana, 6), A(Deed.Owe, 5) }),
            Card(M, "mg_flecha_de_estrellas", "Flecha de Estrellas", 1, 3, Steel, Attack, "+{0} de daño por cada Poder que tengas en juego", 12, c: A(Deed.More, 5, Per.Powers)),
            Card(M, "mg_masa_critica", "Masa Crítica", 2, 3, Steel, Attack, "+{0} de daño por cada 1 de elemento que tenga el enemigo", 12, c: A(Deed.More, 2, Per.Elements)),
            Card(M, "mg_mil_pajaros", "Mil Pájaros", 2, 4, Steel, Attack, "golpea {0} más por cada 1 de maná máximo que tengas", 6, element: ElementKind.Air, stacks: 2, c: A(Deed.Strikes, 6, Per.MaxMana)),
            Card(M, "mg_invierno_sin_fin", "Invierno sin Fin", 1, 4, Magic, Power, "al empezar cada turno, {0} de Agua a todos los enemigos", c: V(12, 3)),
            Card(M, "mg_reloj_parado", "Reloj Parado", 1, 4, Magic, Skill, "todas tus Citas se cumplen ahora, y siguen puestas", block: 13, c: Do(CommandKind.DatesNow)),
            Card(M, "mg_pozo_sin_fondo", "Pozo sin Fondo", 1, 4, Magic, Power, "al terminar tu turno, {0} de daño a todos por cada maná que te sobre", c: V(13, 9)),
            Card(M, "mg_caja_paradoja", "Caja Paradoja", 1, 4, Epic, Skill, "tu mano y tu descarte se cambian el sitio", c: Do(CommandKind.SwapPiles)),
            Card(M, "mg_mil_anos_de_siesta", "Mil Años de Siesta", 2, 4, Shield, Skill, "ningún golpe te alcanza hasta tu próximo turno, y ese turno tienes +{1} de maná y robas {2} más. Agotar", c: new[] { Do(CommandKind.Sleep, 1), A(Deed.NextMana, 2), A(Deed.NextDraw, 2) }),
            Card(M, "mg_movimiento_perpetuo", "Movimiento Perpetuo", 1, 5, Epic, Power, "cada reacción que provocas te da {0} de maná y robas {1} cartas", c: new[] { V(14, 2), V(15, 2) }),
            Card(M, "mg_potencia", "Potencia", 1, 5, Epic, Skill, "el maná que te queda se multiplica por sí mismo. Agotar", c: Do(CommandKind.ManaSquare)),
            Card(M, "mg_caos_total", "Caos Total", 2, 5, Epic, Skill, "las demás cartas de tu mano se convierten en otras al azar, que este turno cuestan 0", c: Do(CommandKind.ChaosHand)),
            Card(M, "mg_ley_del_ciclo", "Ley del Ciclo", 1, 5, Epic, Power, "al empezar cada turno, {0} de tus cartas agotadas vuelve a tu mano y ese turno cuesta 0", c: V(16, 1)),

            // La Pícara
            Card(R, "r_dedos_agiles", "Dedos Ágiles", 0, 1, Shield, Skill, "", block: 3, more: Also(EffectCondition.Combo, "roba 1", draw: 1)),
            Card(R, "r_navajazo", "Navajazo", 0, 1, Steel, Attack, "", 3, more: Also(EffectCondition.Combo, "+3 de daño", 3)),
            Card(R, "r_patada_baja", "Patada Baja", 1, 1, Steel, Attack, "aplica {0} de Débil a todos", 7, c: A(Deed.Weak, 1)),
            Card(R, "r_voltereta", "Voltereta", 1, 1, Shield, Skill, "", block: 6, more: Also(EffectCondition.Combo, "+{0} de Destreza este combate", c: A(Deed.Dexterity, 1))),
            Card(R, "r_veneno_dulce", "Veneno Dulce", 1, 1, Magic, Skill, "aplica {0} de Veneno", block: 4, c: A(Deed.Poison, 6)),
            Card(R, "r_rotacion", "Rotación", 0, 2, Magic, Skill, "descarta la carta de más a la izquierda de tu mano", draw: 2, c: Do(CommandKind.Rotate)),
            Card(R, "r_barrido_de_cartas", "Barrido de Cartas", 1, 2, Steel, Attack, "{0} de daño a todos", more: Also(EffectCondition.Spoil, "roba 1", draw: 1), c: A(Deed.BlowAll, 6)),
            Card(R, "r_doble_filo", "Doble Filo", 1, 2, Steel, Attack, "golpea otra vez por {0}", 5, c: A(Deed.Blow, 5)),
            Card(R, "r_bolsa_de_trucos", "Bolsa de Trucos", 1, 2, Shield, Skill, "esconde {0} Dagas Ocultas en tu pila de robo", block: 6, c: A(Deed.Daggers, 2)),
            Card(R, "r_golpe_de_suerte", "Golpe de Suerte", 1, 2, Steel, Attack, "+{0} de daño por cada 4 de Suerte que tengas", 6, c: A(Deed.More, 1, Per.Luck, 4)),
            Card(R, "r_retirada_a_tiempo", "Retirada a Tiempo", 1, 2, Shield, Skill, "el próximo turno tienes +{0} de maná", block: 8, c: A(Deed.NextMana, 1)),
            Card(R, "r_cobrar_el_favor", "Cobrar el Favor", 1, 2, Steel, Attack, "ganas {0} de oro", 9, c: A(Deed.Gold, 8)),
            Card(R, "r_clones_de_sombra", "Clones de Sombra", 1, 3, Magic, Skill, "{0} copias falsas de la carta de más a la izquierda de tu mano entran en ella y cuestan 0", c: A(Deed.CopyLeft, 2)),
            Card(R, "r_lluvia_de_monedas", "Lluvia de Monedas", 1, 3, Steel, Attack, "a todos: {0} de daño y otro golpe de {1} por cada 25 de oro que tengas", c: new[] { A(Deed.BlowAll, 4), A(Deed.BlowAll, 1, Per.Gold, 25) }),
            Card(R, "r_cartas_voladoras", "Cartas Voladoras", 1, 3, Steel, Attack, "golpea {0} más por cada carta que te quede en la mano", 3, c: A(Deed.Strikes, 3, Per.Hand)),
            Card(R, "r_nido_de_viboras", "Nido de Víboras", 1, 3, Magic, Power, "cada 4 cartas que juegas, {0} de Veneno a todos los enemigos", c: V(17, 5)),
            Card(R, "r_ojo_clinico", "Ojo Clínico", 1, 3, Magic, Power, "+{0} de Suerte; cada Crítico te hace robar {1} carta", c: new[] { A(Deed.Luck, 16), V(18, 1) }),
            Card(R, "r_hilo_de_marioneta", "Hilo de Marioneta", 1, 3, Shield, Power, "cada copia falsa que juegas te da {0} de escudo", c: V(19, 7)),
            Card(R, "r_tirar_hasta_ganar", "Tirar Hasta Ganar", 0, 4, Magic, Skill, "lanzas la moneda hasta que salga cruz: +{0} Multi por cada cara", c: Do(CommandKind.FlipUntil, 1)),
            Card(R, "r_sombra_larga", "Sombra Larga", 1, 4, Steel, Power, "cada Combo que activas sube tu Daño {0} hasta que acabe el combate", c: V(20, 1)),
            Card(R, "r_invertir_en_una_misma", "Invertir en Una Misma", 1, 4, Magic, Power, "al empezar cada turno, tu Daño sube {0} por cada 100 de oro que tengas", c: V(21, 1)),
            Card(R, "r_manos_de_seda", "Manos de Seda", 1, 4, Magic, Power, "cada 3 cartas de coste 0 que juegas, +{0} de maná", c: V(22, 1)),
            Card(R, "r_polvora_en_la_manga", "Pólvora en la Manga", 1, 4, Magic, Power, "cada 2 cartas que descartas en tu turno, robas {0}", c: V(23, 1)),
            Card(R, "r_cultivo", "Cultivo", 1, 5, Epic, Skill, "el Veneno de todos los enemigos se triplica. Agotar", c: A(Deed.PoisonTimes, 300)),
            Card(R, "r_mas_rapida_que_la_vista", "Más Rápida que la Vista", 1, 5, Epic, Power, "cada carta de coste 0 que juegas te hace robar {0}", c: V(24, 1)),
            Card(R, "r_fabrica_de_copias", "Fábrica de Copias", 1, 5, Epic, Power, "al empezar cada turno, {0} copias falsas de la carta de más a la izquierda de tu mano entran en ella y cuestan 0", c: V(25, 2)),
            Card(R, Heist, "Robo del Siglo", 2, 5, Epic, Attack, "si mata, te llevas una reliquia al azar al ganar el combate. Agotar", 14, c: Do(CommandKind.StealRelic, 1)),
        });

        private static readonly HashSet<string> ExhaustIds = new HashSet<string> { "m_una_vez_mas", "m_rosquilla", "m_fruta_maldita", "m_barajar_dos_mazos", "m_requiem", "m_unidad_dobladora", "mg_mil_anos_de_siesta", "mg_potencia", "r_cultivo", Heist };
        /// <summary>Agotar: the card leaves the fight when played.</summary>
        public static bool Exhausts(string cardId) => cardId != null && ExhaustIds.Contains(cardId);
        /// <summary>Cards La Alquimista cannot melt with another: the ones that change by being played, and the ones a fused power would repeat every turn without a brake.</summary>
        private static readonly HashSet<string> Unfusible = new HashSet<string> {
            Bounty, Grain, Sequence, Heist, Gates, Law, "wr_piedra_sobre_piedra", "m_una_vez_mas", "m_fruta_maldita", "m_barajar_dos_mazos", "m_requiem", "m_unidad_dobladora", "mg_mil_anos_de_siesta", "mg_potencia", "r_cultivo", "mg_caja_paradoja", "mg_caos_total",
            "m_en_un_descanso", "m_una_sola_silaba", "a_enviar_la_carta", "r_rotacion", "m_contrato_de_estrellas" };
        public static bool CanFuse(string cardId) => cardId == null || !Unfusible.Contains(cardId);

        // ------------------------------------------------------------------ what an upgrade gives
        private static Big Third(Big n, int least) => n + Num.Max(least, n / 3);
        /// <summary>A card of the lot that costs nothing and prints nothing gets a better number, when it has one to better, instead of a card.</summary>
        internal static CardDefinition UpgradeOf(CardDefinition card)
        {
            if (card.IsFusion || card.Upgraded || card.Cost > 0 || card.Damage.Value > 0 || card.Block > 0 || card.Effects == null || !IsCard(card.Id)) return null;
            var layers = card.Effects.Select((l, i) => CardUpgrades.Better(l, i == 0, 0)).ToArray(); if (!layers.Zip(card.Effects, (a, b) => a.Commands.Zip(b.Commands, (x, y) => x.Amount > y.Amount).Any(up => up)).Any(up => up)) return null;
            return new CardDefinition(card.Id, card.Name + "+", card.Cost, 0, 0, card.Draw, card.ManaGain, true, card.Rarity, card.ClassId, card.Theme, effects: layers, kind: card.Kind).WithMarks(card);
        }
        internal static CardCommand Better(CardCommand c)
        {
            if (c.Kind == CommandKind.Act) { var act = LegendRule.Unfold(c.Times); return new CardCommand(c.Kind, Raised(act.deed, c.Amount), c.Times); }
            return Vows.TryGetValue(c.Times, out var vow) ? new CardCommand(c.Kind, Raised(vow.Deed, c.Amount), c.Times) : c;
        }
        /// <summary>A price, a share and a count of cards or mana stay as they are; every other number goes up by a third, and at least by 1 (2 a blow).</summary>
        private static Big Raised(Deed deed, Big amount)
        {
            if (LegendRule.IsPrice(deed) || LegendRule.IsShare(deed) || LegendRule.IsCount(deed)) return amount;
            return Third(amount, amount >= 4 && (deed == Deed.Blow || deed == Deed.BlowAll || deed == Deed.Area || deed == Deed.Hit || deed == Deed.Block || deed == Deed.Heal) ? 2 : 1);
        }
        /// <summary>The amount of this command is the size of something: what triples the numbers of a card changes it.</summary>
        internal static bool HasNumber(CardCommand c)
        {
            if (c.Kind == CommandKind.SendCard || c.Kind == CommandKind.Catapult || c.Kind == CommandKind.Fair || c.Kind == CommandKind.Bounty) return true;
            var deed = c.Kind == CommandKind.Act ? LegendRule.Unfold(c.Times).deed : Vows.TryGetValue(c.Times, out var vow) ? vow.Deed : Deed.Force;
            return !LegendRule.IsPrice(deed) && !LegendRule.IsShare(deed) && !LegendRule.IsCount(deed);
        }

        private static readonly HashSet<string> CardIds = new HashSet<string>(Cards.Select(c => c.Id));
        public static bool IsCard(string id) => id != null && CardIds.Contains(id);

        /// <summary>The names of the statuses of the lot.</summary>
        public static readonly IReadOnlyDictionary<StatusKind, string> StatusNames = new Dictionary<StatusKind, string> {
            [StatusKind.Form] = "Transformación", [StatusKind.SecondGear] = "Segunda Marcha", [StatusKind.Asleep] = "Intocable", [StatusKind.Libero] = "Líbero", [StatusKind.SavedMana] = "Maná Guardado",
            [StatusKind.SavedMulti] = "Energía Reunida", [StatusKind.SavedCards] = "Cartas Guardadas", [StatusKind.Obeying] = "Obediencia" };

        /// <summary>The strategies they belong to (the Sobre a Medida and the Vara de Zahorí ask).</summary>
        public static readonly IReadOnlyDictionary<string, string[]> Named = new Dictionary<string, string[]> {
            ["multi"] = new[] { "m_cien_poemas", "m_reunir_energia", "m_contrato_de_estrellas", "m_unidad_dobladora", "r_tirar_hasta_ganar" },
            ["mana"] = new[] { "mg_potencia", "mg_pozo_sin_fondo", "mg_mil_pajaros", "m_en_un_descanso", "mg_movimiento_perpetuo" },
            ["crecer"] = new[] { Bounty, Grain, Sequence, "wr_piedra_sobre_piedra" },
            ["falsificadora"] = new[] { "r_clones_de_sombra", "r_fabrica_de_copias", "r_hilo_de_marioneta", "m_ojo_que_copia", "m_barajar_dos_mazos" },
            ["suerte"] = new[] { "r_golpe_de_suerte", "r_ojo_clinico", "r_tirar_hasta_ganar" },
            ["oro"] = new[] { Bounty, "m_vender_un_monorrail", "r_cobrar_el_favor", "r_lluvia_de_monedas", "r_invertir_en_una_misma" },
            ["titan"] = new[] { "wr_segundo_plato", "wr_pisoton", "wr_piel_de_gigante" },
            ["sacrificio"] = new[] { "mg_ley_del_ciclo", "a_enviar_la_carta" },
            ["legion"] = new[] { "wr_toque_de_corneta", "wr_formacion_tortuga", "wr_voluntarios" },
            ["carga"] = new[] { "wr_respirar_hondo", "wr_embestida_a_caballo", "wr_tensar_el_arco", "wr_catapulta" },
            ["martirio"] = new[] { "wr_abrir_la_cicatriz", "wr_mil_heridas", "a_enviar_la_carta" },
            ["arsenal"] = new[] { "wr_lanzar_el_arma", "wr_armeria" },
            ["relojeria"] = new[] { "mg_despertador", "mg_segundero", "mg_reloj_parado" },
            ["invierno"] = new[] { "mg_soplo_helado", "mg_guerra_de_nieve", "mg_invierno_sin_fin" },
            ["salvaje"] = new[] { "mg_varita_de_feria", "mg_caos_total", "m_buenas_noticias" },
            ["deuda"] = new[] { "mg_pedir_la_luna" },
            ["veneno"] = new[] { "r_veneno_dulce", "r_nido_de_viboras", "r_cultivo" },
            ["dagas"] = new[] { "r_bolsa_de_trucos" },
            ["combo"] = new[] { "r_dedos_agiles", "r_navajazo", "r_voltereta", "r_sombra_larga" },
        };
    }
}
