using System;
using System.Collections.Generic;
using System.Linq;

namespace LastWish.Domain
{
    /// <summary>
    /// The second lot of cards and relics made to break the game (user, 2026-12-25: «recuerda que son para romper el juego. Haz unos que multipliquen cosas como stats […]
    /// cartas que generan otras cartas que sean más poderosas […] ya hay bastante robo, entonces ir tirando por otro lado como multiplicadores»). None of them draws cards.
    /// <list type="bullet">
    /// <item>the Multi: a counter that multiplies the damage of her Ataques. It begins every turn at ×1 and each Ataque spends half of what it passes ×1 by; what adds goes first, what multiplies after;</item>
    /// <item>mana without a ceiling; cards that get better (Matrioska, the wolf, Quimera…); Dos en Una (equal cards melt into one three times as strong);</item>
    /// <item>luck and Críticos; gold as a weapon; El Titán (maximum life as a weapon); relics and cards given up;</item>
    /// <item>the big card that each older strategy was missing, and a few that change whatever strategy she has.</item>
    /// </list>
    /// Their rules live in <see cref="CombatState"/> (CombatState.Multi.cs and CombatState.Breaker.cs) and in RunState.Breaker.cs; their faces in Resources/Game/Data/breaker.json.
    /// Like <see cref="StrategyContent"/>, only the menu run offers them.
    /// </summary>
    public static class BreakerContent
    {
        // ------------------------------------------------------------------ ids the rules ask for
        public const string Doll = "e_matrioska", Pup = "a_cachorro_de_lobo", Wolf = "a_lobo_negro", Fenrir = "a_fenrir", Spark = "mg_chispa_estudiosa", WiseSpark = "mg_chispa_sabia";
        public const string Chimera = "a_la_quimera", Devastator = "t_la_devastadora", MasterDagger = "t_daga_maestra", Check = "m_cheque_en_blanco", Victory = "m_comprar_la_victoria", Snowball = "mg_bola_de_nieve";
        public const string GoldInk = "mg_tinta_de_oro", Certificate = "r_certificado", Altar = "m_altar_de_reliquias", Edge = "a_filo_de_las_profundidades", Mercenary = "m_mercenario", Glacier = "mg_corazon_de_glaciar", Domino = "r_ficha_de_domino";
        /// <summary>What stands for an amount of gold (<see cref="Check"/>) or for a relic (<see cref="Altar"/>) when the player chooses among them: never a card of a deck.</summary>
        public const string GoldOption = "t_oro", RelicOption = "t_reliquia:";

        // ------------------------------------------------------------------ numbers
        /// <summary>The Multi and everything that multiplies are kept in hundredths: 100 is ×1.</summary>
        public const int One = 100;
        /// <summary>A Multi an Ataque leaves under this is ×1: the counter shows tenths.</summary>
        public const int LeastMulti = 110;
        public const int LeverStrength = 5, AssaultLife = 10, EquationMana = 4, ChainPercent = 200, MotherTimes = 2; public const double TwinLife = 0.4; public const int CreditMana = 2, VaultGold = 200, EmptyPurse = 3;
        public const int DollSteps = 7, PupKills = 3, WolfKills = 5, FenrirDamage = 12, WolfDamage = 25, WiseCasts = 20;
        public const int MeltPercent = 300, GluePercent = 200, DevourLayers = 24;
        public const int MasterDaggers = 5, PulseCards = 3, BetterPulseCards = 2, CoilMana = 10, SpareHeartPercent = 5, SpareHeartLeast = 3;
        public const int CaptainSoldiers = 4, CaptainDamage = 20, GeneralCaptains = 3, LoopTurns = 2, DateGrowth = 50, IcicleDamage = 10, PencilStep = 2, MarshalSoldiers = 4;
        public const int MercenaryFee = 10, BossPrice = 3, GreatFeast = 20, HeartStep = 25, BetterHeartStep = 20, SizeStep = 20, EdgeFloors = 2, RuleMulti = 4, IvoryLuck = 15, SockLuck = 3, BillGold = 5, MedalStrength = 2;

        // ------------------------------------------------------------------ cards
        private static CardCommand Do(CommandKind kind, int amount = 0, int times = 1) => new CardCommand(kind, amount, times);
        private static EffectLayer Base(string text, int damage = 0, int block = 0, params CardCommand[] c) => new EffectLayer(EffectCondition.Always, damage, block, commands: c, text: text);
        private static CardDefinition Card(string classId, string id, string name, int cost, int rarity, string theme, CardKind kind, string text, int damage = 0, int block = 0, bool plus = false, params CardCommand[] c) =>
            Layered(classId, id, name, cost, rarity, theme, kind, plus, Base(text, damage, block, c));
        private static CardDefinition Layered(string classId, string id, string name, int cost, int rarity, string theme, CardKind kind, bool plus, params EffectLayer[] layers) =>
            new CardDefinition(id, plus ? name + "+" : name, cost, layers[0].Damage, layers[0].Block, layers[0].Draw, 0, plus, rarity, classId, theme, effects: layers, kind: kind);
        private static EffectLayer Combo(string text, params CardCommand[] c) => new EffectLayer(EffectCondition.Combo, 0, commands: c, text: text);

        private const string W = "warrior", M = "mage", R = "rogue", N = "neutral", Steel = "acero", Shield = "escudo", Magic = "magia", Epic = "epico";
        private const CardKind Attack = CardKind.Attack, Skill = CardKind.Skill, Power = CardKind.Power;

        public static readonly IReadOnlyList<CardDefinition> Cards = Array.AsReadOnly(new[] {
            // El Multi: first it adds, then it multiplies
            Card(N, "m_diapason", "Diapasón", 0, 1, Magic, Skill, "+1 Multi", c: Do(CommandKind.Multi, 1)),
            Card(N, "a_crescendo", "Crescendo", 1, 2, Steel, Attack, "después, +1 Multi por cada Ataque que hayas jugado este turno, contando este", 8, c: Do(CommandKind.Crescendo, 1)),
            Card(N, "m_al_cuadrado", "Al Cuadrado", 2, 5, Epic, Skill, "tu Multi se multiplica por sí mismo. Agotar", c: Do(CommandKind.SquareMulti)),
            Card(N, "m_nota_sostenida", "Nota Sostenida", 1, 4, Magic, Power, "tus Ataques no gastan tu Multi, y al terminar tu turno solo pierde la mitad", c: Do(CommandKind.SustainMulti)),
            Card(N, "m_todo_cuenta", "Todo Cuenta", 1, 4, Magic, Skill, "la próxima carta que juegues usa tu Multi en todo: escudo, cura, Veneno, elementos, Soldados, Carga y oro", block: 8, c: Do(CommandKind.EverythingCounts)),
            Card(W, "wr_palanca", "Palanca", 1, 3, Steel, Skill, "+1 Multi por cada 5 de Fuerza que tengas", block: 7, c: Do(CommandKind.Lever, LeverStrength)),
            Card(W, "wr_ultimo_asalto", "Último Asalto", 2, 4, Steel, Attack, "antes, +1 Multi por cada 10 % de vida que te falte", 10, c: Do(CommandKind.LastAssault, 1)),
            Card(M, "mg_ecuacion", "Ecuación", 0, 3, Magic, Skill, "gasta todo tu maná: +1 Multi por cada uno; si gastaste 4 o más, tu Multi además se duplica", c: Do(CommandKind.Equation, EquationMana)),
            Card(M, "mg_reaccion_en_cadena", "Reacción en Cadena", 1, 5, Epic, Power, "cada reacción duplica tu Multi ese turno; tu Multi también vale para el daño de las reacciones", block: 10, c: Do(CommandKind.ChainReaction)),
            Card(R, "r_compas", "Compás", 1, 3, Magic, Power, "cada Combo que actives da +1 Multi", c: Do(CommandKind.Beat)),
            Layered(R, "r_remate", "Remate", 1, 4, Steel, Attack, false, Base("", 10), Combo("tu Multi cuenta dos veces", Do(CommandKind.Finisher))),

            // Maná sin techo
            Card(M, "mg_sobrecarga", "Sobrecarga", 0, 4, Magic, Skill, "duplica el maná que te queda. Agotar", c: Do(CommandKind.DoubleMana, 2)),
            Card(M, "mg_rayo_de_mana", "Rayo de Maná", 1, 3, Steel, Attack, "8 de daño por cada maná que te quede", c: Do(CommandKind.ManaBolt, 8)),
            Card(M, "mg_reactor", "Reactor", 1, 5, Epic, Power, "al terminar tu turno, el maná que no gastaste se duplica y pasa al siguiente", c: Do(CommandKind.Reactor)),
            Card(M, "mg_condensar", "Condensar", 0, 2, Magic, Skill, "quita todo un elemento a un enemigo: +1 de maná por cada 3 que tuviera", block: 5, c: Do(CommandKind.Condense, 3)),
            Card(M, "mg_invocar_hechizo", "Invocar Hechizo", 0, 3, Magic, Skill, "gasta todo tu maná: crea una carta de Mago al azar de tantas estrellas como maná gastes, que este turno cuesta 0; con 6 o más, sale dorada", c: Do(CommandKind.Invoke)),
            Card(M, "mg_multi_a_credito", "Multi a Crédito", 1, 4, Magic, Power, "empiezas cada turno con +1 Multi por cada 2 de maná que debas", c: Do(CommandKind.CreditMulti)),
            Card(N, "m_precio_inflado", "Precio Inflado", 0, 3, Magic, Skill, "elige una carta de tu mano: cuesta el doble y sus números se triplican este combate", c: Do(CommandKind.InflatePrice, 300)),
            Card(N, "e_fundir_el_escudo", "Fundir el Escudo", 0, 3, Shield, Skill, "pierdes todo tu escudo: +1 de maná por cada 8", c: Do(CommandKind.MeltShield, 8)),

            // Cartas que se hacen mejores
            Card(N, Doll, "Matrioska", 1, 3, Shield, Skill, "pone en tu mano otra Matrioska con el doble de escudo, que se va si no la juegas; la séptima duplica todo tu escudo", block: 5, c: Do(CommandKind.Nest)),
            Card(N, Pup, "Cachorro de Lobo", 1, 3, Steel, Attack, "al matar a 3 enemigos se convierte para siempre en Lobo Negro y, con 5 más, en Fenrir", 12, c: Do(CommandKind.Hunt)),
            Card(M, Spark, "Chispa Estudiosa", 0, 1, Steel, Attack, "cada vez que la juegas hace 1 más para siempre; a la vez número 20 es Chispa Sabia", 3, c: Do(CommandKind.Study)),
            Card(W, "wr_herreria_ambulante", "Herrería Ambulante", 1, 4, Steel, Power, "al empezar tu turno, la carta más a la izquierda de tu mano sube un nivel de mejora este combate, sin máximo", c: Do(CommandKind.Smithy)),
            Card(N, "m_ascension", "Ascensión", 1, 4, Epic, Skill, "cada carta de tu mano se convierte en otra al azar con una estrella más este combate; las Legendarias se vuelven doradas. Agotar", c: Do(CommandKind.Ascend)),
            Card(N, Chimera, "La Quimera", 1, 5, Epic, Attack, "devora una carta de tu mano, que sale de tu mazo para siempre: gana su daño, su escudo y sus efectos el resto de la partida", 10, c: Do(CommandKind.Devour)),
            Card(W, "wr_colada_de_acero", "Colada de Acero", 2, 4, Steel, Skill, "agota toda tu mano y forja La Devastadora: un Ataque de coste 0 con el daño y el escudo de todas esas cartas, al doble", c: Do(CommandKind.CastSteel)),

            // Dos en Una: equal cards of the hand melt together
            Card(R, "r_dos_en_una", "Dos en Una", 1, 5, Epic, Power, "cuando tienes dos cartas iguales en la mano, se funden en una con el triple de números y el coste de la más barata", c: Do(CommandKind.TwoInOne)),
            Card(R, Domino, "Ficha de Dominó", 0, 1, Steel, Attack, "pone otra Ficha de Dominó en tu descarte este combate", 3, c: Do(CommandKind.DominoCopy)),
            Card(R, "r_plancha_de_imprenta", "Plancha de Imprenta", 1, 3, Magic, Skill, "elige una carta de tu mano: pone una copia falsa en tu mano y tres en tu pila de robo", c: Do(CommandKind.PrintingPlate, 3)),

            // Suerte y Críticos
            Card(R, "r_dama_de_la_suerte", "Dama de la Suerte", 1, 4, Magic, Power, "+10 de Suerte este combate; tus Ataques pueden ser Críticos: hacen el doble. La probabilidad es tu Suerte", c: new[] { Do(CommandKind.Luck, 10), Do(CommandKind.LadyLuck) }),
            Layered(R, "r_tentar_a_la_suerte", "Tentar a la Suerte", 0, 1, Magic, Skill, false, Base("+10 de Suerte este combate", c: Do(CommandKind.Luck, 10)), Combo("10 más", Do(CommandKind.Luck, 10))),
            Card(R, "r_ruleta_del_verdugo", "Ruleta del Verdugo", 0, 4, Magic, Skill, "cinco de cada seis veces, tu Multi se triplica; la otra, pierdes la mitad de tu vida", c: Do(CommandKind.Roulette, 3)),
            Card(R, "r_amano", "Amaño", 1, 3, Magic, Skill, "la próxima moneda, tirada o Crítico de este turno sale a tu favor", block: 8, c: Do(CommandKind.Rig)),
            Card(R, "r_todo_o_nada", "Todo o Nada", 0, 4, Steel, Skill, "tu próximo Ataque hace cuatro veces su daño si con eso mata; si no, no hace nada", c: Do(CommandKind.AllOrNothing, 4)),

            // El oro como arma
            Card(N, Check, "Cheque en Blanco", 0, 4, Magic, Skill, "paga el oro que quieras: +1 Multi por cada 50. Agotar", c: Do(CommandKind.BlankCheck, 50)),
            Card(R, "r_moneda_con_filo", "Moneda con Filo", 1, 4, Steel, Power, "cada vez que ganas oro en combate, un enemigo al azar recibe ese mismo daño", c: Do(CommandKind.CoinBlade)),
            Card(N, Victory, "Comprar la Victoria", 0, 5, Epic, Skill, "paga 500 de oro y ganas el combate; cada vez que la usas, el precio se duplica para toda la partida, y contra jefes cuesta el triple", c: Do(CommandKind.BuyVictory, 500)),
            Card(N, Mercenary, "Mercenario", 1, 4, Steel, Power, "al terminar tu turno cobra 10 de oro y hace 12 de daño a un enemigo; cada turno cobra y pega el doble, y si no puedes pagarle se va", c: Do(CommandKind.Mercenary, 12)),
            Card(R, "r_mercado_negro", "Mercado Negro", 0, 3, Magic, Skill, "vende una carta de tu mano, que sale de tu mazo para siempre: 15 de oro y +1 Multi por cada estrella que tenga", c: Do(CommandKind.BlackMarket, 15)),
            Layered(R, "r_bolsillo_ajeno", "Bolsillo Ajeno", 1, 1, Steel, Attack, false, Base("", 8), Combo("3 de oro por cada carta que hayas jugado este turno, contando esta", Do(CommandKind.PocketGold, 3))),

            // El Titán: her maximum life is the weapon
            Card(W, "wr_comer_bien", "Comer Bien", 1, 1, Shield, Skill, "te curas 7; si ya tienes la vida llena, +1 de vida máxima para siempre", c: Do(CommandKind.EatWell, 7)),
            Card(W, "wr_aplastar", "Aplastar", 2, 2, Steel, Attack, "hace de daño la cuarta parte de tu vida máxima", c: Do(CommandKind.Crush, 4)),
            Card(W, "wr_banquete", "Banquete", 1, 3, Steel, Attack, "si mata, +4 de vida máxima para siempre; si era una élite o un jefe, +20", 14, c: Do(CommandKind.Feast, 4)),
            Card(W, "wr_corazon_gigante", "Corazón Gigante", 2, 5, Epic, Power, "duplica tu vida y tu vida máxima hasta que acabe el combate", c: Do(CommandKind.GiantHeart)),
            Card(W, "wr_latido_del_titan", "Latido del Titán", 1, 4, Magic, Power, "ganas 1 de Fuerza por cada 25 de vida máxima; si tu vida máxima sube, la Fuerza también", c: Do(CommandKind.TitanBeat)),

            // Reliquias y sacrificios
            Card(N, "m_pira", "Pira", 1, 5, Epic, Power, "cada carta que se agote sube en 1 tu Multi, ahora y al empezar cada turno, hasta que acabe el combate", c: Do(CommandKind.Pyre)),
            Card(N, "m_dia_de_muertos", "Día de Muertos", 3, 5, Epic, Skill, "todas tus cartas agotadas vuelven a tu mano (hasta 10) y este turno cuestan 0. Agotar", c: Do(CommandKind.DayOfTheDead)),
            Card(N, "a_vitrina", "Vitrina", 1, 2, Steel, Attack, "3 de daño por cada reliquia que tengas", c: Do(CommandKind.Showcase, 3)),
            Card(N, Altar, "Altar de Reliquias", 1, 5, Epic, Skill, "sacrifica una de tus reliquias para siempre: otra que elijas se vuelve dorada; si ya lo era, de diamante. Agotar", c: Do(CommandKind.AltarGive)),
            Card(N, "m_reliquia_prestada", "Reliquia Prestada", 1, 3, Magic, Skill, "hasta que acabe el combate tienes una reliquia Legendaria al azar. Agotar", c: Do(CommandKind.LendRelic)),

            // Refuerzos: La Legión, La Carga, El Martirio, El Arsenal
            Card(W, "wr_leva_forzosa", "Leva Forzosa", 2, 3, Shield, Skill, "duplica tus Soldados", c: Do(CommandKind.Levy)),
            Card(W, "wr_ceremonia_de_ascenso", "Ceremonia de Ascenso", 1, 4, Shield, Skill, "llegan 2 Soldados; cada 4 Soldados se vuelven 1 Capitán, que golpea por 20 y trae 1 Soldado cada turno; cada 3 Capitanes, 1 General, que duplica tus Soldados cada turno", c: new[] { Do(CommandKind.Soldiers, 2), Do(CommandKind.Promotion) }),
            Card(W, "wr_todos_a_una", "Todos a Una", 2, 5, Epic, Attack, "llegan 2 Soldados; cada Soldado golpea tantas veces como Soldados tengas", c: new[] { Do(CommandKind.Soldiers, 2), Do(CommandKind.AllAtOnce) }),
            Card(W, "wr_resorte", "Resorte", 1, 3, Steel, Power, "8 de Carga; al terminar tu turno, tu Carga crece la mitad de la que tengas", c: new[] { Do(CommandKind.Charge, 8), Do(CommandKind.ChargeSpring) }),
            Card(W, "wr_rompemontanas", "Rompemontañas", 2, 5, Steel, Attack, "15 de Carga; hace de daño tu Fuerza multiplicada por tu Carga y gasta la Carga", c: new[] { Do(CommandKind.Charge, 15), Do(CommandKind.MountainBreaker) }),
            Card(W, "wr_corona_de_heridas", "Corona de Heridas", 1, 4, Steel, Attack, "antes, +1 Multi por cada Herida en tu mano y en tu descarte", 12, c: Do(CommandKind.WoundCrown, 1)),
            Card(W, "wr_todo_el_arsenal", "Todo el Arsenal", 2, 4, Steel, Attack, "golpea una vez con cada Arma que hayas equipado este combate: 12 de daño y el efecto de cada una", c: Do(CommandKind.WholeArsenal, 12)),
            // Refuerzos: Relojería, Invierno, El Grimorio
            Card(M, "mg_bucle_temporal", "Bucle Temporal", 1, 5, Epic, Power, "cuando se cumple una Cita, se vuelve a poner para dentro de 2 turnos", c: Do(CommandKind.TimeLoop)),
            Card(M, "mg_tres_dos_uno", "Tres, Dos, Uno", 1, 2, Magic, Skill, "Cita en 2 turnos: ese turno tu Multi se multiplica por 3", c: Do(CommandKind.DateMulti, 300, 2)),
            Card(M, Snowball, "Bola de Nieve", 1, 2, Steel, Attack, "cada vez que un enemigo se congela, dobla su daño hasta que acabe el combate", 6, c: Do(CommandKind.Snowball)),
            Card(M, Glacier, "Corazón de Glaciar", 1, 4, Magic, Power, "el daño que hagas a un enemigo Congelado se acumula: al descongelarse, lo recibe otra vez, al doble", c: Do(CommandKind.GlacierHeart)),
            Card(M, "mg_cero_absoluto", "Cero Absoluto", 2, 5, Epic, Skill, "duplica todos los elementos de todos los enemigos; después se congela quien tenga 6 o más de alguno", c: Do(CommandKind.AbsoluteZero, 6)),
            Card(M, GoldInk, "Tinta de Oro", 1, 5, Epic, Skill, "escribe en tu Página en Blanco: la vuelve dorada para siempre; si ya lo es, de diamante", c: Do(CommandKind.GoldenInk)),
            // Refuerzos: Veneno, Dagas, La Falsificadora
            Card(R, "r_coctel", "Cóctel", 1, 3, Magic, Skill, "aplica 3 de Veneno; luego el Veneno de ese enemigo se multiplica por el número de estados malos distintos que tenga", c: new[] { Do(CommandKind.Poison, 3), Do(CommandKind.Cocktail) }),
            Card(R, "r_pulso_venenoso", "Pulso Venenoso", 1, 4, Magic, Power, "cada 3 cartas que juegues, el Veneno de todos los enemigos actúa al momento, sin bajar", c: Do(CommandKind.PoisonPulse)),
            Card(R, "r_daga_madre", "Daga Madre", 1, 5, Epic, Power, "cada 5 Dagas Ocultas que lances, la siguiente es una Daga Maestra: hace el doble del daño de esas 5 juntas, a todos", c: Do(CommandKind.MotherDagger)),
            Card(R, Certificate, "Certificado de Autenticidad", 1, 4, Magic, Skill, "elige una copia falsa de tu mano: pasa a ser auténtica y se queda en tu mazo para siempre. Agotar", c: Do(CommandKind.Certify)),

            // Locuras sueltas
            Card(N, "m_igualar", "Igualar", 2, 5, Epic, Skill, "tu Fuerza, tu Destreza y tu Suerte pasan a valer lo que la más alta de las tres hasta que acabe el combate. Agotar", c: Do(CommandKind.Equalize)),
            Card(N, "m_reglas_nuevas", "Reglas Nuevas", 1, 5, Epic, Power, "al empezar cada turno sale una regla al azar: tus cartas cuestan 0, todo se lanza dos veces, tu Multi empieza en ×4 o tu escudo también golpea", c: Do(CommandKind.NewRules)),
            Card(N, "m_tabla_de_multiplicar", "Tabla de Multiplicar", 1, 4, Magic, Skill, "duplica todos los estados malos de un enemigo", block: 7, c: Do(CommandKind.TimesTable)),
            Card(N, "m_espejo_de_males", "Espejo de Males", 1, 3, Magic, Skill, "los estados malos que tengas pasan a un enemigo, duplicados", block: 8, c: Do(CommandKind.MirrorOfEvils)),
            Card(N, Edge, "Filo de las Profundidades", 1, 2, Steel, Attack, "se duplica cada 2 pisos que bajas", 7, c: Do(CommandKind.DeepEdge)),
        });

        /// <summary>El Brujo's version of the cards whose number sits in their rule, and of the ones that would otherwise draw a card.</summary>
        private static readonly Dictionary<string, CardDefinition> Plus = new[] {
            Card(N, "m_diapason", "Diapasón", 0, 1, Magic, Skill, "", plus: true, c: Do(CommandKind.Multi, 2)),
            Card(M, "mg_ecuacion", "Ecuación", 0, 3, Magic, Skill, "", plus: true, c: Do(CommandKind.Equation, 3)),
            Card(M, "mg_rayo_de_mana", "Rayo de Maná", 1, 3, Steel, Attack, "", plus: true, c: Do(CommandKind.ManaBolt, 12)),
            Card(M, "mg_sobrecarga", "Sobrecarga", 0, 4, Magic, Skill, "", plus: true, c: Do(CommandKind.DoubleMana, 3)),
            Card(M, "mg_condensar", "Condensar", 0, 2, Magic, Skill, "", block: 8, plus: true, c: Do(CommandKind.Condense, 2)),
            Card(M, "mg_invocar_hechizo", "Invocar Hechizo", 0, 3, Magic, Skill, "", plus: true, c: Do(CommandKind.Invoke, 1)),
            Card(N, "m_precio_inflado", "Precio Inflado", 0, 3, Magic, Skill, "", plus: true, c: Do(CommandKind.InflatePrice, 400)),
            Card(N, "e_fundir_el_escudo", "Fundir el Escudo", 0, 3, Shield, Skill, "", plus: true, c: Do(CommandKind.MeltShield, 5)),
            Layered(R, "r_tentar_a_la_suerte", "Tentar a la Suerte", 0, 1, Magic, Skill, true, Base("", c: Do(CommandKind.Luck, 15)), Combo("", Do(CommandKind.Luck, 15))),
            Card(R, "r_ruleta_del_verdugo", "Ruleta del Verdugo", 0, 4, Magic, Skill, "", plus: true, c: Do(CommandKind.Roulette, 4)),
            Card(R, "r_todo_o_nada", "Todo o Nada", 0, 4, Steel, Skill, "", plus: true, c: Do(CommandKind.AllOrNothing, 6)),
            Card(N, Check, "Cheque en Blanco", 0, 4, Magic, Skill, "", plus: true, c: Do(CommandKind.BlankCheck, 35)),
            Card(N, Victory, "Comprar la Victoria", 0, 5, Epic, Skill, "", plus: true, c: Do(CommandKind.BuyVictory, 350)),
            Card(N, Mercenary, "Mercenario", 1, 4, Steel, Power, "", plus: true, c: Do(CommandKind.Mercenary, 18)),
            Card(R, "r_mercado_negro", "Mercado Negro", 0, 3, Magic, Skill, "", plus: true, c: Do(CommandKind.BlackMarket, 25)),
            Card(W, "wr_comer_bien", "Comer Bien", 1, 1, Shield, Skill, "", plus: true, c: Do(CommandKind.EatWell, 12)),
            Card(W, "wr_aplastar", "Aplastar", 2, 2, Steel, Attack, "", plus: true, c: Do(CommandKind.Crush, 3)),
            Card(N, "a_vitrina", "Vitrina", 1, 2, Steel, Attack, "", plus: true, c: Do(CommandKind.Showcase, 4)),
            Card(W, "wr_todo_el_arsenal", "Todo el Arsenal", 2, 4, Steel, Attack, "", plus: true, c: Do(CommandKind.WholeArsenal, 17)),
        }.ToDictionary(c => c.Id);

        /// <summary>The upgraded card, or null when the generic rule applies.</summary>
        internal static CardDefinition UpgradeOf(CardDefinition card)
        {
            if (card.IsFusion || card.Upgraded) return null;
            if (card.Id == Fenrir) return FenrirOf(card.Growth, true).WithMarks(card);
            return card.NumberScale != 100 || !Plus.TryGetValue(card.Id, out var plus) ? null : plus.WithMarks(card);
        }

        // ------------------------------------------------------------------ what some cards become
        private static readonly CardDefinition WolfCard = Card(N, Wolf, "Lobo Negro", 1, 4, Steel, Attack, "también a otro enemigo; con 5 muertes más se convierte para siempre en Fenrir", WolfDamage, c: new[] { Do(CommandKind.PackHunt), Do(CommandKind.Hunt) });
        private static readonly CardDefinition WiseCard = Card(M, WiseSpark, "Chispa Sabia", 0, 4, Steel, Attack, "golpea a todos y se lanza dos veces; cada vez que la juegas hace 1 más para siempre", 3, c: new[] { Do(CommandKind.Study), Do(CommandKind.WholePack) });
        private static CardDefinition FenrirOf(int kills, bool upgraded) =>
            Card(N, Fenrir, "Fenrir", 1, 5, Epic, Attack, "12 de daño por cada enemigo que haya matado", Math.Max(1, kills) * (upgraded ? FenrirDamage + 4 : FenrirDamage), plus: upgraded, c: Do(CommandKind.Hunt)).WithGrowth(kills);
        private static readonly CardDefinition DevastatorCard = Card(W, Devastator, "La Devastadora", 0, 5, Epic, Attack, "el doble del daño y del escudo de todo lo que se fundió en ella", 1);
        private static readonly CardDefinition MasterCard = new CardDefinition(MasterDagger, "Daga Maestra", 0, 0, 0, rarity: 5, classId: R, theme: Steel, kind: Attack);

        /// <summary>The forms some cards of the deck reach: no reward, pack or shop offers them, but they stay in the deck.</summary>
        public static readonly IReadOnlyList<CardDefinition> Grown = Array.AsReadOnly(new[] { WolfCard, FenrirOf(PupKills + WolfKills, false), WiseCard });
        /// <summary>The cards that only a fight makes.</summary>
        public static readonly IReadOnlyList<CardDefinition> Tokens = Array.AsReadOnly(new[] { DevastatorCard, MasterCard });
        internal static CardDefinition Forged(Big damage, Big block)
        {
            var layer = new EffectLayer(EffectCondition.Always, Num.Max(1, damage), block, text: DevastatorCard.Effects[0].Text);
            return new CardDefinition(Devastator, DevastatorCard.Name, 0, layer.Damage, block, rarity: 5, classId: W, theme: Epic, effects: new[] { layer }, kind: Attack);
        }

        /// <summary>Kills the pup and the wolf ask for; <paramref name="half"/>: with the Libro de Mascotas.</summary>
        public static int KillsFor(string id, bool half) => id == Pup ? half ? (PupKills + 1) / 2 : PupKills : (half ? (PupKills + 1) / 2 + (WolfKills + 1) / 2 : PupKills + WolfKills);
        public static int CastsFor(bool half) => half ? WiseCasts / 2 : WiseCasts;

        /// <summary>The wolf after <paramref name="kills"/> more: stronger, or already another animal. <see cref="CardDefinition.Growth"/> counts what it has killed.</summary>
        internal static CardDefinition Fed(CardDefinition card, int kills, bool half)
        {
            if (kills <= 0 || !IsWolf(card.Id)) return card;
            var total = (int)Math.Min(1000000000, (long)card.Growth + kills); var scale = card.NumberScale;
            var id = card.Id == Fenrir || total >= KillsFor(Wolf, half) ? Fenrir : total >= KillsFor(Pup, half) || card.Id == Wolf ? Wolf : Pup;
            if (id == card.Id && id != Fenrir) return card.WithGrowth(total);
            var next = id == Fenrir ? FenrirOf(total, card.Upgraded) : card.Upgraded ? WolfCard.Upgrade() : WolfCard;
            next = next.WithMarks(card).WithGrowth(total); if (scale != 100) next = next.Scaled(scale);
            return card.Cost != 1 ? next.WithCost(card.Cost) : next;
        }

        /// <summary>The spark after <paramref name="casts"/> more. <see cref="CardDefinition.Growth"/> counts them.</summary>
        internal static CardDefinition Taught(CardDefinition card, int casts, bool half)
        {
            if (casts <= 0 || card.Id != Spark && card.Id != WiseSpark) return card;
            var total = (int)Math.Min(1000000000, (long)card.Growth + casts);
            if (card.Id == WiseSpark || total < CastsFor(half)) return card.WithExtraDamage(casts).WithGrowth(total);
            Big printed = 0; foreach (var layer in card.Effects) if (layer.Condition == EffectCondition.Always) printed += layer.Damage;
            var wise = (card.Upgraded ? WiseCard.Upgrade() : WiseCard).WithMarks(card); var has = wise.Effects[0].Damage;
            return wise.WithExtraDamage(printed + casts - has).WithGrowth(total);
        }
        public static bool IsWolf(string id) => id == Pup || id == Wolf || id == Fenrir;
        /// <summary>What a card that grows for the whole run turns into (null: it does not).</summary>
        public static string GrowsInto(string id) => id == Pup ? Wolf : id == Wolf ? Fenrir : id == Spark ? WiseSpark : null;

        // ------------------------------------------------------------------ relics
        private static RelicDefinition Relic(string id, string name, string description, int rarity, string tag, string classId = N) => new RelicDefinition(id, name, description, rarity, tag, classId);

        public static readonly IReadOnlyList<RelicDefinition> Relics = Array.AsReadOnly(new[] {
            Relic("r_metronome", "Metrónomo", "Al empezar cada turno, +1 Multi.", 5, "metronome"),
            Relic("r_times_sign", "Signo de Multiplicar", "Todo lo que suma Multi pasa a multiplicarlo: +1 es ×2, +2 es ×3 y así.", 5, "times_sign"),
            Relic("r_loudspeaker", "Altavoz", "La mitad de lo que tu Multi pase de ×1 también vale para tus cartas de escudo.", 3, "loudspeaker"),
            Relic("r_copper_coil", "Bobina de Cobre", "Cada 10 de maná que gastes en un combate, +1 de maná máximo hasta que acabe.", 4, "copper_coil", M),
            Relic("r_brimming_cup", "Copa Rebosante", "Si tienes más maná que tu máximo al jugar una carta, sus números se duplican.", 4, "brimming_cup"),
            Relic("r_lemon_cell", "Pila de Limón", "El maná que te sobre al terminar el turno se suma a tu Daño hasta que acabe el combate.", 3, "lemon_cell", M),
            Relic("r_cuckoo_egg", "Huevo de Cuco", "Las cartas que se crean en combate nacen doradas.", 5, "cuckoo_egg"),
            Relic("r_exercise_book", "Cuaderno de Prácticas", "Cada combate que ganas, tus cartas básicas hacen 1 de daño y dan 1 de escudo más, para siempre.", 3, ExerciseBook),
            Relic("r_pet_book", "Libro de Mascotas", "Las cartas que crecen o se transforman piden la mitad.", 3, PetBook),
            Relic("r_glue_pot", "Bote de Pegamento", "Al empezar tu turno, la primera pareja de cartas iguales de tu mano se funde en una con el doble de números.", 4, "glue_pot"),
            Relic("r_ivory_die", "Dado de Marfil", "Tus Ataques pueden ser Críticos. Empiezas cada combate con 15 más de Suerte.", 3, "ivory_die", R),
            Relic("r_glass_eye", "Ojo de Vidrio", "Tus Críticos hacen el triple en lugar del doble.", 4, "glass_eye", R),
            Relic("r_lucky_sock", "Calcetín de la Suerte", "Cada Crítico te da 3 de Suerte hasta que acabe el combate.", 2, "lucky_sock", R),
            Relic("r_empty_wallet", "Cartera Vacía", "Mientras tengas 0 de oro, empiezas cada turno con +3 Multi.", 3, "empty_wallet"),
            Relic("r_strongbox", "Caja Fuerte", "Empiezas el primer turno de cada combate con +1 Multi por cada 200 de oro que tengas.", 4, "strongbox"),
            Relic("r_giant_size", "Talla Gigante", "Tus Ataques hacen 1 de daño más por cada 20 de vida máxima.", 4, "giant_size", W),
            Relic("r_spare_heart", "Corazón de Sobra", "Cada combate que ganas, tu vida máxima sube un 5 % (al menos 3), para siempre.", 5, SpareHeart, W),
            Relic("r_stone_stomach", "Estómago de Piedra", "Cada vez que una carta sale de tu mazo para siempre, 1 de Fuerza y 1 de Destreza más para toda la partida.", 3, StoneStomach),
            Relic("r_living_reliquary", "Relicario Viviente", "Al llegar a cada piso, una de tus reliquias al azar se vuelve dorada; si ya lo era, de diamante.", 5, Reliquary),
            Relic("r_marshal_baton", "Bastón de Mariscal", "Al empezar tu turno llega 1 Soldado por cada 4 que tengas.", 4, "marshal_baton", W),
            Relic("r_old_spring", "Muelle Viejo", "Gastar tu Carga solo gasta la mitad.", 2, "old_spring", W),
            Relic("r_champion_belt", "Cinturón de Campeón", "Tu Fuerza también se suma a tus cartas de escudo y a tus curas.", 4, "champion_belt", W),
            Relic("r_blood_medals", "Medallas de Sangre", "Empiezas cada combate con 2 de Fuerza por cada Herida que haya en tu mazo.", 2, "blood_medals", W),
            Relic("r_second_hand", "Segunda Manecilla", "Cada Cita que se cumple hace un 50 % más fuertes las siguientes, hasta que acabe el combate.", 3, "second_hand", M),
            Relic("r_icicle", "Carámbano", "Cada vez que congelas a alguien, todos los enemigos reciben 10 de daño, y 10 más cada vez.", 2, "icicle", M),
            Relic("r_magic_pencil", "Lápiz Mágico", "Cada línea escrita en tu Página suma 2 al daño y a los elementos de todas las demás.", 3, "magic_pencil", M),
            Relic("r_element_wheel", "Rueda de los Elementos", "Cada reacción distinta de un mismo turno es el doble de fuerte que la anterior: ×1, ×2, ×4 y así hasta ×32.", 5, "element_wheel", M),
            Relic("r_pocket_cobra", "Cobra de Bolsillo", "El Veneno de los enemigos actúa también al empezar tu turno, sin bajar.", 3, "pocket_cobra", R),
            Relic("r_obsidian_dagger", "Daga de Obsidiana", "Tus Dagas Ocultas suman tu Fuerza, usan tu Multi y pueden ser Críticas.", 4, "obsidian_dagger", R),
            Relic("r_bill_machine", "Máquina de Billetes", "Cada copia falsa que juegas te da 5 de oro.", 3, "bill_machine", R),
            Relic("r_distant_echo", "Eco Lejano", "El daño que sobra al matar al último enemigo lo recibe el primero del siguiente combate.", 4, DistantEcho),
            Relic("r_record_book", "Libro de Récords", "Guarda el golpe más fuerte de tu partida. Tu primer Ataque de cada combate hace al menos la mitad de ese récord.", 5, RecordBook),
            Relic("r_evil_twin", "Gemelo Malvado", "Los combates normales traen un enemigo más, con menos de media vida, y dan el doble de oro y dos recompensas de cartas.", 4, EvilTwin),
        });
        public const string ExerciseBook = "exercise_book", PetBook = "pet_book", SpareHeart = "spare_heart", StoneStomach = "stone_stomach", Reliquary = "living_reliquary", DistantEcho = "distant_echo", RecordBook = "record_book", EvilTwin = "evil_twin";

        /// <summary>Legendary relics a Reliquia Prestada can be: the ones that do something in a fight that has already begun.</summary>
        public static readonly IReadOnlyList<string> Lendable = Array.AsReadOnly(new[] {
            "perpetual_wheel", "glass_heart", "mana_vial", "broken_clock", "eternal_fount", "panacea", "crucible", "solitaire_crown", "spectral_shield", "ankh", "music_box", "broken_scale", "times_sign", "cuckoo_egg",
            "titan_heart", "racing_heart", "molten_iron", "oath_dagger", "ring_of_four", "quintessence", "element_wheel", "split_dagger", "thief_king_crown" });

        private static readonly HashSet<string> CardIds = new HashSet<string>(Cards.Select(c => c.Id)), RelicIds = new HashSet<string>(Relics.Select(r => r.Id)), OwnIds = new HashSet<string>(Tokens.Concat(Grown).Select(c => c.Id));
        public static bool IsCard(string id) => id != null && CardIds.Contains(id);
        public static bool IsRelic(string id) => id != null && RelicIds.Contains(id);
        /// <summary>A card nothing offers: what the fight makes and what the deck's own cards become.</summary>
        public static bool IsToken(string id) => id != null && OwnIds.Contains(id);

        // ------------------------------------------------------------------ what the rules ask about a card
        private static readonly HashSet<string> ExhaustIds = new HashSet<string> {
            "m_al_cuadrado", "mg_sobrecarga", "m_ascension", Check, "m_dia_de_muertos", Altar, "m_reliquia_prestada", Certificate, "m_igualar" };
        /// <summary>Agotar: the card leaves the fight when played.</summary>
        public static bool Exhausts(string cardId) => cardId != null && ExhaustIds.Contains(cardId);

        /// <summary>Cards La Alquimista cannot melt with another: the ones that change or grow, the ones that ask the player to choose, the X ones and the ones a fused power would repeat every turn.</summary>
        private static readonly HashSet<string> Unfusible = new HashSet<string> {
            Doll, Pup, Wolf, Fenrir, Spark, WiseSpark, Chimera, "wr_colada_de_acero", Snowball, Domino, "m_al_cuadrado", "mg_sobrecarga", "m_ascension", Check, Victory, "m_dia_de_muertos", Altar, "m_reliquia_prestada",
            Certificate, "m_igualar", GoldInk, "m_precio_inflado", "r_plancha_de_imprenta", "r_mercado_negro", "mg_invocar_hechizo", "mg_ecuacion", "r_ruleta_del_verdugo", Devastator, MasterDagger, Mercenary };
        public static bool CanFuse(string cardId) => cardId == null || !Unfusible.Contains(cardId);

        private static readonly HashSet<CommandKind> Numbers = new HashSet<CommandKind> {
            CommandKind.Multi, CommandKind.Crescendo, CommandKind.LastAssault, CommandKind.WoundCrown, CommandKind.ManaBolt, CommandKind.Luck, CommandKind.Mercenary, CommandKind.BlackMarket, CommandKind.PocketGold,
            CommandKind.EatWell, CommandKind.Feast, CommandKind.Showcase, CommandKind.WholeArsenal };
        /// <summary>The amount of this command is the size of an effect (what triples a card's numbers changes it), not a condition, a percentage or a divisor.</summary>
        internal static bool HasNumber(CommandKind kind) => Numbers.Contains(kind);

        /// <summary>Al Cuadrado at the end of a chain of additions… : the strategies of the Vara de Zahorí.</summary>
        public static readonly IReadOnlyDictionary<string, string[]> Named = new Dictionary<string, string[]> {
            ["multi"] = new[] { "m_diapason", "a_crescendo", "m_al_cuadrado", "m_nota_sostenida", "m_todo_cuenta", "wr_palanca", "wr_ultimo_asalto", "mg_ecuacion", "mg_reaccion_en_cadena", "r_compas", "r_remate", "r_ruleta_del_verdugo", Check, "m_pira", "wr_corona_de_heridas", "mg_tres_dos_uno" },
            ["mana"] = new[] { "mg_sobrecarga", "mg_rayo_de_mana", "mg_reactor", "mg_condensar", "mg_invocar_hechizo", "e_fundir_el_escudo", "m_precio_inflado", "mg_desbordar", "mg_supernova", "mg_embalse_arcano" },
            ["crecer"] = new[] { Doll, Pup, Wolf, Fenrir, Spark, WiseSpark, "wr_herreria_ambulante", "m_ascension", Chimera, "wr_colada_de_acero", ComboContent.Egg, ComboContent.Thirsty, "mg_espiral_arcana", UniqueContent.Seed },
            ["repetidas"] = new[] { "r_dos_en_una", Domino, "r_plancha_de_imprenta", "r_lluvia_de_dagas" },
            ["falsificadora"] = new[] { "r_dos_en_una", "r_plancha_de_imprenta", Certificate },
            ["suerte"] = new[] { "r_dama_de_la_suerte", "r_tentar_a_la_suerte", "r_ruleta_del_verdugo", "r_amano", "r_todo_o_nada", "r_corte_afortunado", "r_tirar_los_dados" },
            ["azar"] = new[] { "r_ruleta_del_verdugo", "r_amano", "r_tentar_a_la_suerte" },
            ["oro"] = new[] { Check, "r_moneda_con_filo", Victory, Mercenary, "r_mercado_negro", "r_bolsillo_ajeno" },
            ["titan"] = new[] { "wr_comer_bien", "wr_aplastar", "wr_banquete", "wr_corazon_gigante", "wr_latido_del_titan" },
            ["sacrificio"] = new[] { "m_pira", "m_dia_de_muertos", "a_vitrina", Altar, "m_reliquia_prestada", "e_quemar_las_naves", "wr_colada_de_acero" },
            ["legion"] = new[] { "wr_leva_forzosa", "wr_ceremonia_de_ascenso", "wr_todos_a_una" },
            ["carga"] = new[] { "wr_resorte", "wr_rompemontanas" }, ["martirio"] = new[] { "wr_corona_de_heridas" }, ["arsenal"] = new[] { "wr_todo_el_arsenal" },
            ["relojeria"] = new[] { "mg_bucle_temporal", "mg_tres_dos_uno" }, ["invierno"] = new[] { Snowball, Glacier, "mg_cero_absoluto" }, ["grimorio"] = new[] { GoldInk }, ["deuda"] = new[] { "mg_multi_a_credito" },
            ["veneno"] = new[] { "r_coctel", "r_pulso_venenoso", "m_tabla_de_multiplicar" }, ["dagas"] = new[] { "r_daga_madre" }, ["combo"] = new[] { "r_compas", "r_remate" },
        };

        // ------------------------------------------------------------------ statuses of these rules
        public static readonly IReadOnlyDictionary<StatusKind, string> StatusNames = new Dictionary<StatusKind, string> {
            [StatusKind.Everything] = "Todo Cuenta", [StatusKind.FightLuck] = "Suerte Extra", [StatusKind.Rigged] = "Amaño", [StatusKind.Gamble] = "Todo o Nada", [StatusKind.Captains] = "Capitanes", [StatusKind.Generals] = "Generales",
            [StatusKind.Burnt] = "Brasas de la Pira", [StatusKind.RuleOfTurn] = "Regla del Turno", [StatusKind.IceStore] = "Hielo Acumulado",
        };
    }

    /// <summary>Reglas Nuevas: the rule of a turn.</summary>
    [Flags] public enum TurnRule { None = 0, Free = 1, Twice = 2, Loud = 4, BlockStrikes = 8 }
}
