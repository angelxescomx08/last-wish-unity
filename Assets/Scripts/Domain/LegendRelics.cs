using System;
using System.Collections.Generic;
using System.Linq;

namespace LastWish.Domain
{
    /// <summary>The relics of <see cref="LegendContent"/>, their families and what each family turns her into.</summary>
    public static partial class LegendContent
    {
        private static readonly Dictionary<string, LegendRule[]> relicRules = new Dictionary<string, LegendRule[]>();
        /// <summary>What each relic does, when it is a line of the language (the others have a rule of their own).</summary>
        public static IReadOnlyDictionary<string, LegendRule[]> RelicRules => allRules ??= relicRules.Concat(EventContent.Rules).ToDictionary(r => r.Key, r => r.Value);
        private static IReadOnlyDictionary<string, LegendRule[]> allRules;
        private static RelicDefinition Relic(string tag, string name, int rarity, string description, string classId = N, params LegendRule[] rules)
        { if (rules.Length > 0) relicRules[tag] = rules; return new RelicDefinition("r_" + tag, name, description, rarity, tag, classId); }
        private static LegendRule On(When when, Deed deed, int amount = 1, Per per = Per.One, int step = 1, int every = 1, int most = 0, int fight = 0, If only = If.Always, int value = 0) =>
            new LegendRule(when, deed, amount, per, step, every, most, fight, only, value);

        // ------------------------------------------------------------------ the ones with a rule of their own
        public const string Top = "eternal_top", Cups = "hundred_cups", RockBottom = "rock_bottom", PerfectSight = "perfect_sight", Soy = "soy_milk", OneEye = "one_eye", Brimstone = "brimstone", Sword = "hanging_sword", DoubleVision = "double_vision",
            BoxInBox = "box_in_box", Monthly = "monthly_box", BrokenCrown = "broken_crown", StuckLever = "stuck_lever", StringCoin = "string_coin", Incinerator = "incinerator", Compost = "compost_bin", AlchemistRing = "alchemist_ring",
            Photocopier = "photocopier", EmptyShelf = "empty_shelf", GoldenTicket = "golden_ticket", TreasureMap = "treasure_map", BossHead = "boss_head", SeaCompass = "sea_compass", DevilFruit = "devil_fruit", CatCollar = "cat_collar",
            DeadCat = "nine_lives", Mantle = "holy_mantle", Wafer = "holy_wafer", SacredHeart = "sacred_heart", ForbiddenScroll = "forbidden_scroll", CopyEye = "copy_eye", BenderArm = "bender_arm", Mushroom = "magic_mushroom",
            Donut = "pink_donut", MoneyPower = "money_power", Libra = "even_scale", MoneyBack = "money_back", ResetKey = "reset_key", Certificate2 = "last_certificate", Chaos = "chaos", Lobsters = "lobsters", Couch = "orange_couch",
            RoyalEye = "royal_eye", SoulGem = "soul_gem", TimeShield = "time_shield", Net = "volley_net", CrowFeather = "crow_feather", BowlingBall = "bowling_ball", ThreeEyes = "three_eyed_fish", DoubleEdge = "double_edge", Tricorne = "general_tricorne",
            PrismWand = "forked_wand", GrowingReaction = "exponent", StarMap = "star_map", PeakedHat = "peaked_hat", Iou = "iou", SnakeOil = "snake_oil", Puppet = "puppet", DoublePocket = "double_bottom", MarketCard = "market_card", Chewing = "leftover_sandwich",
            HeavySword = "broken_greatsword", BigBelt = "giant_buckle";

        public static readonly IReadOnlyList<RelicDefinition> Relics = Array.AsReadOnly(new[] {
            // the engines: endless draw, endless turns, numbers that never go down
            Relic(Top, "Peonza Eterna", 5, "Cuando te quedas sin cartas en la mano durante tu turno, robas 1."),
            Relic(Cups, "Cafetera de Cien Tazas", 5, "Si juegas 10 cartas o más en un turno, al terminarlo juegas otro seguido. Robot."),
            Relic(RockBottom, "Tocar Fondo", 5, "En combate, tu Fuerza, tu Carga y tu Multi nunca bajan: ni al usarlos, ni al terminar el turno, ni por los enemigos."),
            Relic(PerfectSight, "Vista Perfecta", 5, "Tus Ataques que cuestan maná se lanzan dos veces."),
            Relic(Soy, "Leche de Soja", 4, "Tus Ataques reparten su daño en 5 golpes de la tercera parte cada uno."),
            Relic(OneEye, "Un Solo Ojo", 4, "Tu primer Ataque de cada turno hace el doble de daño."),
            Relic(MoneyPower, "El Dinero es Poder", 4, "Tus Ataques hacen 1 de daño más por cada 60 de oro que tengas."),
            Relic(Libra, "Balanza Equilibrada", 5, "Cada vez que ganas Fuerza ganas la misma Destreza, y al revés."),
            Relic(Lobsters, "Pareja de Langostas", 5, "Cuando juegas una carta, las que sean iguales en tu mano se juegan con ella, gratis."),
            Relic(SoulGem, "Gema del Alma", 5, "En lugar de morir, pierdes 1 de maná máximo hasta que acabe el combate y te quedas con la cuarta parte de tu vida. Con 1 de maná máximo ya no te salva."),
            Relic(RoyalEye, "Ojo del Mandato", 4, "Al empezar cada combate, el enemigo con más vida te obedece: en su primera acción golpea a los suyos, o a sí mismo si está solo."),
            Relic(TimeShield, "Escudo del Tiempo", 4, "Al empezar tu cuarto turno de cada combate, recuperas toda la vida que hayas perdido en él."),
            Relic(Net, "Red de Voleibol", 3, "Un Ataque jugado justo después de dos Habilidades seguidas se lanza una vez más."),
            Relic(Couch, "Sofá del Café", 3, "Si en un turno juegas 6 cartas distintas, +1 de maná máximo hasta que acabe el combate."),
            Relic(CrowFeather, "Pluma de Cuervo", 2, "Con 0 de maná, tus Ataques hacen 7 de daño más."),
            Relic(BowlingBall, "Bola de Boliche", 1, "Tu primer Ataque de cada combate golpea a todos los enemigos."),
            Relic(ThreeEyes, "Pez de Tres Ojos", 2, "Al empezar cada combate, los números de una carta al azar de tu mano se duplican hasta que acabe."),

            // the ones that break the run: burning, melting, pulling, relics that bring relics, tiny decks and huge ones
            Relic(Incinerator, "Incinerador", 4, "Eliminar cartas es gratis, y puedes eliminar todas las que quieras."),
            Relic(Compost, "Compostera", 4, "Cada 5 cartas que salen de tu mazo para siempre, consigues una reliquia al azar."),
            Relic(EmptyShelf, "Estante Vacío", 3, "Cada carta que sale de tu mazo para siempre te da 3 de vida máxima."),
            Relic(AlchemistRing, "Anillo de la Alquimista", 4, "La Alquimista no te cobra las fusiones."),
            Relic(Photocopier, "Fotocopiadora", 4, "Cada carta que añades a tu mazo entra dos veces."),
            Relic(StringCoin, "Moneda con Hilo", 5, "Las tiradas del gachapón ya no suben de precio: siempre cuestan lo que la primera."),
            Relic(StuckLever, "Palanca Atascada", 4, "Cada reliquia que te quedas del gachapón trae otra Común o Poco común al azar."),
            Relic(MoneyBack, "Garantía de Devolución", 2, "Si no te quedas la reliquia que sale del gachapón, te devuelven el oro."),
            Relic(Sword, "Espada Colgante", 5, "Cada reliquia que consigues trae otra al azar. Pero cada golpe que te quita vida tiene un 3 % de hacer caer la espada: te deja en 1 de vida."),
            Relic(DoubleVision, "Visión Doble", 5, "Al obtenerla, consigues una copia de 3 de tus reliquias al azar."),
            Relic(BoxInBox, "Una Caja Dentro de Otra", 4, "Al obtenerla, consigues 2 reliquias al azar."),
            Relic(Monthly, "Suscripción Mensual", 4, "Al llegar a cada piso, consigues una reliquia al azar."),
            Relic(BrokenCrown, "Corona Averiada", 5, "Cuando eliges una reliquia en un cofre o al vencer a un jefe, eliges entre 2 más."),
            Relic(ResetKey, "Tecla de Reinicio", 5, "Al obtenerla, el piso vuelve a empezar: un mapa nuevo con todas sus salas."),
            Relic(Certificate2, "Último Certificado", 5, "Al obtenerla, eliges 1 de 3 reliquias Legendarias. Pierdes 15 de vida máxima."),
            Relic(Chaos, "Caos", 4, "Te salen cartas y reliquias de todas las clases."),
            Relic(GoldenTicket, "Boleto Dorado", 5, "Las recompensas de los combates solo traen cartas Épicas y Legendarias."),
            Relic("hundred_poems", "Baraja de los Cien Poemas", 4, "Empiezas cada combate con 1 de Fuerza y 1 de Destreza por cada 10 cartas de tu mazo. Libro.", N, On(When.FightStart, Deed.Strength, 1, Per.Deck, 10), On(When.FightStart, Deed.Dexterity, 1, Per.Deck, 10)),
            Relic("overflowing_ark", "Arca Rebosante", 3, "Al empezar cada turno robas 1 carta más por cada 20 de tu mazo.", N, On(When.TurnStart, Deed.Draw, 1, Per.Deck, 20)),
            Relic("black_belt", "Cinturón Negro", 4, "Con un mazo de 8 cartas o menos, empiezas cada turno con +2 Multi y 1 de maná más.", N, On(When.TurnStart, Deed.Multi, 2, only: If.SmallDeck, value: SmallestDeck), On(When.TurnStart, Deed.Mana, 1, only: If.SmallDeck, value: SmallestDeck)),
            Relic("bonsai", "Bonsái", 3, "Con un mazo de 15 cartas o menos, ganas 1 de Fuerza al empezar cada turno.", N, On(When.TurnStart, Deed.Strength, 1, only: If.SmallDeck, value: 15)),

            // Gato
            Relic("cat_tail", "Cola del Gato", 2, "Empiezas cada combate con 2 de Destreza. Gato.", N, On(When.FightStart, Deed.Dexterity, 2)),
            Relic("cat_paw", "Pata del Gato", 3, "La primera vez en cada combate que un golpe te deja con la mitad de la vida o menos, ganas 4 de Fuerza. Gato.", N, On(When.Hurt, Deed.Strength, 4, fight: 1, only: If.LowLife)),
            Relic(CatCollar, "Collar con Cascabel", 4, "Una vez por combate, un golpe fatal te deja en 1 de vida. Gato."),
            Relic("cat_eye", "Ojo de Gato", 2, "Empiezas cada combate con 10 de Suerte y tus Ataques pueden ser Críticos. Gato.", N, On(When.FightStart, Deed.Luck, 10)),
            Relic("hairball", "Bola de Pelo", 2, "Cada enemigo que matas sube tu Daño 2 hasta que acabe el combate. Gato.", N, On(When.Kill, Deed.Power, 2)),
            Relic(DeadCat, "Gato de Nueve Vidas", 5, "Al obtenerla, tu vida máxima baja a la mitad, pero revives 9 veces con la mitad de ella. Gato."),
            Relic("smelly_song", "Canción del Gato Apestoso", 2, "Los enemigos empiezan cada combate con 2 de Débil. Gato.", N, On(When.FightStart, Deed.Weak, 2)),

            // Ángel
            Relic("halo", "Aureola", 3, "Si empiezas un turno con la vida llena, ganas 1 de Fuerza. Ángel.", N, On(When.TurnStart, Deed.Strength, 1, only: If.FullLife)),
            Relic(Mantle, "Manto Sagrado", 5, "El primer golpe que recibes cada 3 turnos no te hace nada. Ángel."),
            Relic(Wafer, "Oblea", 4, "Los golpes de los enemigos te hacen una cuarta parte menos de daño. Ángel."),
            Relic("grail", "Grial", 3, "Al empezar cada turno te curas 1 por cada 40 de vida máxima. Ángel.", N, On(When.TurnStart, Deed.Heal, 1, Per.MaxHp, 40)),
            Relic(SacredHeart, "Corazón Sagrado", 5, "Tus Ataques hacen el doble de daño. Ángel."),
            Relic("candle_wings", "Alas de Cera", 2, "Empiezas cada combate con 1 de Destreza y 8 de escudo. Ángel.", N, On(When.FightStart, Deed.Dexterity, 1), On(When.FightStart, Deed.Block, 8)),

            // Demonio
            Relic("pentagram", "Pentagrama", 2, "Empiezas cada combate con +3 de Daño. Demonio.", N, On(When.FightStart, Deed.Power, 3)),
            Relic("signed_pact", "Pacto Firmado", 4, "Al empezar cada combate pierdes 6 de vida y ganas 1 de maná máximo. Demonio.", N, On(When.FightStart, Deed.LoseHp, 6), On(When.FightStart, Deed.MaxMana, 1)),
            Relic("black_taper", "Cirio Negro", 2, "Cada Herida o carta de estado que robas te da 2 de Fuerza. Demonio.", N, On(When.Junk, Deed.Strength, 2)),
            Relic(Brimstone, "Piedra de Azufre", 5, "Tus Ataques contra un solo enemigo golpean a todos. Demonio."),
            Relic("goat_skull", "Cabeza de Cabra", 3, "Cada vez que pierdes vida en tu turno, +1 Multi. Demonio.", N, On(When.Pain, Deed.Multi, 1)),
            Relic("dark_stain", "Mancha Oscura", 3, "Al empezar cada turno pierdes 1 de vida y robas 1 carta más. Demonio.", N, On(When.TurnStart, Deed.LoseHp, 1), On(When.TurnStart, Deed.Draw, 1)),

            // Libro
            Relic("prank_manual", "Manual de Travesuras", 2, "Cada 5 cartas que juegas en un combate, 10 de daño a todos los enemigos. Libro.", N, On(When.Card, Deed.Area, 10, every: 5)),
            Relic(ForbiddenScroll, "Pergamino Prohibido", 4, "Al empezar cada combate, una copia falsa de la carta más rara de tu mano entra en ella y cuesta 0. Libro y Ninja."),
            Relic("song_book", "Cancionero", 2, "Cada 3 Habilidades que juegas en un combate, +1 Multi. Libro.", N, On(When.Skill, Deed.Multi, 1, every: 3)),

            // Ninja
            Relic("village_band", "Banda de la Aldea", 2, "Cada 4 Habilidades que juegas en un combate, 1 de Destreza. Ninja.", N, On(When.Skill, Deed.Dexterity, 1, every: 4)),
            Relic("noodle_bowl", "Tazón de Fideos", 2, "Cada 5 cartas que juegas en un combate, te curas 3. Ninja y Comilón.", N, On(When.Card, Deed.Heal, 3, every: 5)),
            Relic(CopyEye, "Ojo Copiador", 5, "La primera carta que juegas cada turno deja en tu mano una copia falsa que cuesta 0. Ninja."),
            Relic("smoke_bomb", "Bomba de Humo", 2, "Cada golpe que te quita vida te hace robar 1 carta más al empezar tu turno, hasta 2 por turno. Ninja.", N, On(When.Hurt, Deed.Draw, 1, most: 2)),
            Relic("ankle_weights", "Pesas en los Tobillos", 4, "Desde tu tercer turno de cada combate, robas 1 carta más y empiezas con +1 Multi. Ninja.", N, On(When.TurnStart, Deed.Draw, 1, only: If.FromTurn, value: 3), On(When.TurnStart, Deed.Multi, 1, only: If.FromTurn, value: 3)),

            // Robot
            Relic("nine_volts", "Pila de Nueve Voltios", 3, "Cada 2 turnos empiezas con 1 de maná más. Robot.", N, On(When.TurnStart, Deed.Mana, 1, every: 2)),
            Relic(BenderArm, "Brazo Doblador", 4, "La primera vez que ganas escudo en cada turno, ganas el doble. Robot."),
            Relic("bent_antenna", "Antena Torcida", 1, "Empiezas cada combate con +2 Multi. Robot.", N, On(When.FightStart, Deed.Multi, 2)),
            Relic("millennium_pod", "Cápsula de Mil Años", 3, "Si terminas un turno sin jugar cartas, ganas 30 de escudo y el siguiente empieza con 2 de maná más. Robot.", N, On(When.TurnEnd, Deed.Block, 30, only: If.NoCards), On(When.TurnEnd, Deed.NextMana, 2, only: If.NoCards)),
            Relic("uranium_rod", "Barra de Uranio", 4, "Al terminar cada turno, 2 de daño a todos los enemigos por cada turno que lleve el combate. Robot.", N, On(When.TurnEnd, Deed.Area, 2, Per.Turn)),

            // Pirata
            Relic("wanted_poster", "Cartel de Recompensa", 2, "Cada enemigo que matas te da 8 de oro. Pirata.", N, On(When.Kill, Deed.Gold, 8)),
            Relic("straw_hat", "Sombrero de Paja", 3, "Empiezas cada combate con 1 de Fuerza, 1 de Destreza y 10 de Suerte. Pirata.", N, On(When.FightStart, Deed.Strength, 1), On(When.FightStart, Deed.Dexterity, 1), On(When.FightStart, Deed.Luck, 10)),
            Relic(SeaCompass, "Brújula del Gran Mar", 2, "Al llegar a cada piso, ganas 60 de oro y te curas la cuarta parte de tu vida. Pirata."),
            Relic(DevilFruit, "Fruta del Mar", 4, "Al empezar cada combate, un Poder al azar de cualquier clase ya está en juego. Pierdes 10 de vida máxima. Pirata."),
            Relic(TreasureMap, "Mapa del Tesoro", 3, "Cada cofre trae además una reliquia Común o Poco común al azar. Pirata."),
            Relic("great_treasure", "El Gran Tesoro", 5, "Empiezas cada turno con +1 Multi por cada 6 reliquias que tengas. Pirata.", N, On(When.TurnStart, Deed.Multi, 1, Per.Relics, 6)),

            Relic(BossHead, "Cabeza de Jefe", 3, "Cada jefe que vences deja además una reliquia Rara o mejor al azar. Pirata."),

            // Comilón
            Relic(Donut, "Rosquilla Rosa", 1, "Al obtenerla, +12 de vida máxima; al llegar a cada piso, 4 más. Comilón."),
            Relic("plain_can", "Lata sin Marca", 2, "En tu primer turno de cada combate tienes 1 de maná y 1 de Fuerza más. Comilón.", N, On(When.FightStart, Deed.Mana, 1), On(When.FightStart, Deed.Strength, 1)),
            Relic(Mushroom, "Champiñón Mágico", 5, "+25 de vida máxima. Empiezas cada combate con 2 de Fuerza, 2 de Destreza, 10 de Suerte y +2 de Daño. Comilón.", N, On(When.FightStart, Deed.Strength, 2), On(When.FightStart, Deed.Dexterity, 2), On(When.FightStart, Deed.Luck, 10), On(When.FightStart, Deed.Power, 2)),
            Relic(Chewing, "Sándwich del Día Siguiente", 1, "Al terminar cada combate te curas el 8 % de tu vida máxima. Comilón."),
            Relic("popcorn", "Palomitas", 3, "Cada 8 cartas que juegas en un combate, ganas 1 de maná y robas 1 carta. Comilón.", N, On(When.Card, Deed.Mana, 1, every: 8), On(When.Card, Deed.Draw, 1, every: 8)),

            // the plain ones
            Relic("pocket_slingshot", "Tirachinas de Bolsillo", 1, "Al empezar cada turno, 4 de daño a un enemigo al azar.", N, On(When.TurnStart, Deed.Hit, 4)),
            Relic("blue_saxophone", "Saxofón Azul", 3, "Cada 4 cartas que juegas en un combate, +1 Multi.", N, On(When.Card, Deed.Multi, 1, every: 4)),
            Relic("pacifier", "Chupón", 1, "Si terminas un turno sin haber jugado Ataques, te curas 4.", N, On(When.TurnEnd, Deed.Heal, 4, only: If.NoAttack)),
            Relic("grief_seed", "Semilla de Pena", 3, "Cada enemigo que matas te da 1 de maná y te hace robar 1 carta.", N, On(When.Kill, Deed.Mana, 1), On(When.Kill, Deed.Draw, 1)),
            Relic("rebel_mask", "Máscara del Rebelde", 4, "Si empiezas un turno con la mitad de la vida o menos, +2 Multi.", N, On(When.TurnStart, Deed.Multi, 2, only: If.LowLife)),
            Relic("karuta_box", "Caja de Karuta", 2, "La primera carta de coste 0 que juegas cada turno te hace robar 1.", N, On(When.Free, Deed.Draw, 1, most: 1)),
            Relic("rubber_duck", "Patito de Hule", 1, "Al empezar cada combate ganas 8 de escudo y te curas 3.", N, On(When.FightStart, Deed.Block, 8), On(When.FightStart, Deed.Heal, 3)),
            Relic("tin_whistle", "Silbato de Hojalata", 1, "El primer enemigo que matas en cada combate te da 3 de Fuerza.", N, On(When.Kill, Deed.Strength, 3, fight: 1)),
            Relic("scoreboard", "Marcador", 2, "Si terminas un turno habiendo jugado 5 cartas o más, 2 de Fuerza.", N, On(When.TurnEnd, Deed.Strength, 2, only: If.Many, value: 5)),
            Relic("thick_glasses", "Gafas Gruesas", 1, "Tu primer turno de cada combate robas 1 carta más.", N, On(When.FightStart, Deed.Draw, 1)),
            Relic("golden_egg", "Huevo de Oro", 3, "Cada carta dorada que juegas te da 5 de oro y 1 de Suerte.", N, On(When.GoldenCard, Deed.Gold, 5), On(When.GoldenCard, Deed.Luck, 1)),
            Relic("steam_whistle", "Silbato de Vapor", 2, "Cada carta de 2 de maná o más que juegas te da 5 de escudo.", N, On(When.Dear, Deed.Block, 5)),
            Relic("bookworm_lamp", "Lámpara de Lectura", 2, "Cada Poder que juegas te hace robar 1 carta y te da 6 de escudo.", N, On(When.PowerCard, Deed.Draw, 1), On(When.PowerCard, Deed.Block, 6)),
            Relic("domino_line", "Fila de Fichas", 3, "Cada vez que barajas tu descarte, +1 Multi y 4 de daño a todos los enemigos.", N, On(When.Shuffle, Deed.Multi, 1), On(When.Shuffle, Deed.Area, 4)),
            Relic("ember_urn", "Brasero de Papel", 2, "Cada carta que se agota hace 9 de daño a un enemigo al azar.", N, On(When.Burn, Deed.Hit, 9)),

            // La Guerrera
            Relic("rusty_weight", "Pesa Oxidada", 1, "Cada 5 Ataques que juegas en un combate, 1 de Fuerza.", W, On(When.Attack, Deed.Strength, 1, every: 5)),
            Relic("wooden_shield", "Escudo de Madera", 1, "Al empezar cada turno ganas 3 de escudo.", W, On(When.TurnStart, Deed.Block, 3)),
            Relic("blood_drops", "Gotero de Sangre", 1, "Cada 2 veces que pierdes vida por tus cartas, te curas 3.", W, On(When.Pain, Deed.Heal, 3, every: 2)),
            Relic("recruit_boots", "Botas de Recluta", 1, "Cada enemigo que matas trae 1 Soldado, y empiezas cada combate con otro.", W, On(When.Kill, Deed.Soldiers, 1), On(When.FightStart, Deed.Soldiers, 1)),
            Relic("lead_ballast", "Lastre de Plomo", 2, "Al empezar cada turno, 5 de Carga.", W, On(When.TurnStart, Deed.Charge, 5)),
            Relic("black_whetstone", "Amoladera Negra", 2, "Cada Arma que equipas te da 3 de Fuerza.", W, On(When.Weapon, Deed.Strength, 3)),
            Relic("scab", "Costra", 2, "Cada Herida que robas te da 5 de escudo.", W, On(When.Wound, Deed.Block, 5)),
            Relic(BigBelt, "Hebilla de Gigante", 2, "+20 de vida máxima. Empiezas cada combate con 1 de escudo por cada 10 de vida máxima.", W, On(When.FightStart, Deed.Block, 1, Per.MaxHp, 10)),
            Relic("dented_horn", "Corneta Abollada", 3, "Cada 4 Habilidades que juegas en un combate, llega 1 Soldado.", W, On(When.Skill, Deed.Soldiers, 1, every: 4)),
            Relic("iron_lung", "Pulmón de Hierro", 3, "Si terminas un turno sin haber jugado Ataques, tu Carga se duplica.", W, On(When.TurnEnd, Deed.ChargeTimes, 200, only: If.NoAttack)),
            Relic("eight_keys", "Las Ocho Llaves", 4, "Cada 6 veces que pierdes vida por tus cartas en un combate, tu Fuerza se triplica. Ninja.", W, On(When.Pain, Deed.StrengthTimes, 300, every: 6)),
            Relic("anvil_heart", "Corazón de Yunque", 4, "Cada vez que ganas escudo, 1 de Fuerza por cada 12 de escudo.", W, On(When.Shield, Deed.Strength, 1, Per.Event, 12)),
            Relic("blood_pump", "Bomba de Sangre", 5, "Cada vez que pierdes vida por tus cartas, robas 1 carta.", W, On(When.Pain, Deed.Draw, 1)),
            Relic(DoubleEdge, "Espada de Dos Filos", 4, "Tu Fuerza cuenta el doble en tus golpes.", W),
            Relic(Tricorne, "Tricornio del General", 5, "Empiezas cada combate con 1 Capitán.", W),
            Relic("phalanx", "Falange", 3, "Al terminar cada turno ganas 2 de escudo por cada Soldado que tengas.", W, On(When.TurnEnd, Deed.Block, 2, Per.Soldiers)),
            Relic("titan_blood", "Sangre de Titán", 4, "Empiezas cada combate con 1 de Fuerza por cada 40 de vida máxima.", W, On(When.FightStart, Deed.Strength, 1, Per.MaxHp, 40)),
            Relic("bottomless_rage", "Ira sin Fondo", 5, "Cada Ataque que juegas hace crecer tu Fuerza un 10 % (al menos 1).", W, On(When.Attack, Deed.StrengthTimes, 110)),
            Relic("gladiator_net", "Red de Gladiador", 3, "Cada golpe que bloqueas entero te da 1 de Fuerza y 1 carta más al empezar tu turno, hasta 2 por turno.", W, On(When.Blocked, Deed.Strength, 1), On(When.Blocked, Deed.Draw, 1, most: 2)),
            Relic(HeavySword, "Mandoble Partido", 2, "Tus Ataques de 2 de maná o más hacen 8 de daño más.", W),
            Relic("victory_flag", "Bandera de la Victoria", 5, "Cada enemigo que matas duplica tu Fuerza (al menos +2).", W, On(When.Kill, Deed.StrengthTimes, 200)),
            Relic("red_scarf", "Bufanda Roja", 3, "La primera vez en cada combate que te quedas con la mitad de la vida o menos en tu turno, robas 2 cartas y ganas 1 de maná.", W, On(When.Pain, Deed.Draw, 2, fight: 1, only: If.LowLife), On(When.Pain, Deed.Mana, 1, fight: 1, only: If.LowLife)),

            // El Mago
            Relic("copper_wand", "Varita de Cobre", 1, "Al empezar cada combate, 3 de Fuego a todos los enemigos.", M, On(When.FightStart, Deed.Fire, 3)),
            Relic("apprentice_ring", "Anillo de Aprendiz", 1, "Empiezas cada combate con +2 de Daño.", M, On(When.FightStart, Deed.Power, 2)),
            Relic("wool_scarf", "Bufanda de Lana", 1, "Al empezar cada turno ganas 3 de escudo.", M, On(When.TurnStart, Deed.Block, 3)),
            Relic("dew_vial", "Frasco de Rocío", 1, "Cada 6 cartas que juegas en un combate, 1 de maná.", M, On(When.Card, Deed.Mana, 1, every: 6)),
            Relic("mirror_shard", "Esquirla de Espejo", 2, "Cada reacción que provocas te da 5 de escudo.", M, On(When.Reaction, Deed.Block, 5)),
            Relic("handless_clock", "Reloj sin Agujas", 2, "Cada Cita que se cumple hace 9 de daño a todos los enemigos.", M, On(When.Date, Deed.Area, 9)),
            Relic("snow_globe", "Bola de Nieve de Cristal", 2, "Cada vez que congelas a un enemigo, ganas 8 de escudo y 1 de maná.", M, On(When.Freeze, Deed.Block, 8), On(When.Freeze, Deed.Mana, 1)),
            Relic(PeakedHat, "Sombrero de Tres Picos", 2, "Tus cartas de 2 de maná o más hacen 6 de daño más y dan 4 de escudo más.", M),
            Relic(Iou, "Pagaré", 2, "Mientras debas maná, tus Ataques hacen 7 de daño más.", M),
            Relic("bottled_storm", "Tormenta Embotellada", 4, "Al empezar cada turno, 2 de un elemento al azar a todos los enemigos.", M, On(When.TurnStart, Deed.AnyElement, 2)),
            Relic(PrismWand, "Varita de Dos Puntas", 3, "La primera carta con elemento que juegas cada turno aplica después 2 de otro: siempre reacciona.", M),
            Relic("mana_leaf", "Hoja de Maná", 3, "Cada carta de 2 de maná o más que juegas te hace robar 1.", M, On(When.Dear, Deed.Draw, 1)),
            Relic("seer_ball", "Bola de Adivina", 3, "Cada 2 reacciones que provocas, robas 1 carta.", M, On(When.Reaction, Deed.Draw, 1, every: 2)),
            Relic("dynamo", "Dínamo", 5, "Cada reacción que provocas te da 1 de maná.", M, On(When.Reaction, Deed.Mana, 1)),
            Relic("jarred_void", "Agujero Negro en un Frasco", 4, "Cada 3 cartas que juegas en un combate, los elementos de todos los enemigos crecen la mitad.", M, On(When.Card, Deed.ElementTimes, 150, every: 3)),
            Relic("frozen_clock", "Reloj Congelado", 4, "Cada vez que congelas a un enemigo, tus Citas se acercan un turno.", M, On(When.Freeze, Deed.AdvanceDates, 1)),
            Relic("mana_tide", "Marea de Maná", 4, "Cada 2 turnos, +1 de maná máximo hasta que acabe el combate.", M, On(When.TurnStart, Deed.MaxMana, 1, every: 2)),
            Relic(GrowingReaction, "Exponente", 5, "Cada reacción que provocas hace un 25 % más fuertes las siguientes, hasta que acabe el combate.", M),
            Relic(StarMap, "Mapa Estelar", 5, "Tus Citas se cumplen también en el momento en que las pones.", M),
            Relic("ley_line", "Línea de Maná", 3, "Al terminar cada turno, 6 de daño a todos los enemigos por cada maná que te sobre.", M, On(When.TurnEnd, Deed.Area, 6, Per.Mana)),
            Relic("ink_blot", "Mancha de Tinta", 2, "Cada 4 Habilidades que juegas en un combate, robas 1 carta. Libro.", M, On(When.Skill, Deed.Draw, 1, every: 4)),
            Relic("star_wand", "Cetro de Estrella", 3, "Cada Poder que juegas te da +2 de Daño hasta que acabe el combate.", M, On(When.PowerCard, Deed.Power, 2)),

            // La Pícara
            Relic("rusty_dagger", "Daga Oxidada", 1, "Al empezar cada combate, 5 de Veneno a todos los enemigos.", R, On(When.FightStart, Deed.PoisonAll, 5)),
            Relic("lucky_button", "Botón de la Suerte", 1, "Empiezas cada combate con 8 de Suerte y 1 de Destreza.", R, On(When.FightStart, Deed.Luck, 8), On(When.FightStart, Deed.Dexterity, 1)),
            Relic("belt_pouch", "Faltriquera", 1, "Cada enemigo que matas te da 6 de oro y te cura 2.", R, On(When.Kill, Deed.Gold, 6), On(When.Kill, Deed.Heal, 2)),
            Relic("rag_shoes", "Zapatillas de Trapo", 1, "Cada carta que descartas en tu turno te da 4 de escudo.", R, On(When.Discard, Deed.Block, 4)),
            Relic("marked_pack", "Baraja Marcada", 2, "Cada 4 cartas de coste 0 que juegas, robas 1.", R, On(When.Free, Deed.Draw, 1, every: 4)),
            Relic("false_teeth", "Dientes Postizos", 2, "Cada copia falsa que juegas hace 10 de daño a un enemigo al azar.", R, On(When.Forged, Deed.Hit, 10)),
            Relic("hollow_ring", "Anillo Hueco", 2, "Cada 3 Combos que activas, 3 de Veneno a todos los enemigos.", R, On(When.Combo, Deed.PoisonAll, 3, every: 3)),
            Relic("thread_spool", "Carrete de Hilo", 2, "Cada Daga Oculta que lanzas te da 4 de escudo.", R, On(When.Dagger, Deed.Block, 4)),
            Relic(DoublePocket, "Doble Fondo", 3, "La primera carta de coste 0 que juegas cada turno se lanza una vez más.", R),
            Relic("slot_machine", "Tragaperras", 3, "Cada Crítico te da 6 de oro.", R, On(When.Crit, Deed.Gold, 6)),
            Relic("shadow_veil", "Velo de Sombra", 3, "Cada 4 Combos que activas en un combate, 1 de Fuerza y 1 de Destreza.", R, On(When.Combo, Deed.Strength, 1, every: 4), On(When.Combo, Deed.Dexterity, 1, every: 4)),
            Relic(SnakeOil, "Aceite de Serpiente", 3, "Cada vez que aplicas Veneno, aplicas 2 más.", R),
            Relic(MarketCard, "Carné del Mercado Negro", 3, "Las cartas sueltas y los sobres de la tienda cuestan la mitad.", R),
            Relic("master_pick", "Juego de Ganzúas", 4, "Cada 7 cartas que juegas en un combate, 1 de maná y robas 1 carta.", R, On(When.Card, Deed.Mana, 1, every: 7), On(When.Card, Deed.Draw, 1, every: 7)),
            Relic(Puppet, "Marioneta", 4, "Tus copias falsas se lanzan dos veces.", R),
            Relic("loaded_sleeve", "Manga Cargada", 4, "Cada carta que descartas en tu turno te hace robar otra, hasta 3 por turno.", R, On(When.Discard, Deed.Draw, 1, most: 3)),
            Relic("fastest_hand", "La Mano Más Rápida", 5, "Cada 2 cartas de coste 0 que juegas, robas 1 y ganas 3 de escudo.", R, On(When.Free, Deed.Draw, 1, every: 2), On(When.Free, Deed.Block, 3, every: 2)),
            Relic("toxic_crown", "Corona de Espinos Negros", 5, "Al empezar cada turno, el Veneno de todos los enemigos se duplica.", R, On(When.TurnStart, Deed.PoisonTimes, 200)),
            Relic("steel_rain", "Lluvia de Acero", 4, "Cada 2 Ataques que juegas, 1 Daga Oculta entra en tu pila de robo.", R, On(When.Attack, Deed.Daggers, 1, every: 2)),
            Relic("jackpot", "Premio Gordo", 5, "Cada Crítico te da +2 Multi, y tus Ataques pueden ser Críticos.", R, On(When.Crit, Deed.Multi, 2)),
            Relic("thieves_guild", "Gremio de Ladrones", 4, "Cada vez que ganas oro en combate, +1 Multi.", R, On(When.Gold, Deed.Multi, 1)),
            Relic("snowball_dice", "Dados en Cadena", 5, "Cada 7 cartas que juegas en un combate, tu Multi se duplica.", R, On(When.Card, Deed.MultiTimes, 200, every: 7)),
        });

        // ------------------------------------------------------------------ what each hero is born with
        /// <summary>The part of her life the Guerrera gets back on winning a fight (user, 2026-12-27: «debería de curarte una vez por combate un poquito para que puedas jugar ese tipo de cartas»): what one or two of her cards of blood cost.</summary>
        public const int HotBlood = 5;
        /// <summary>The gold the Pícara's relic adds to every fight won.</summary>
        public const int Pickpocket = 5;
        /// <summary>The relic each hero starts with (user, 2026-12-28: «solo deja la de la Guerrera […] como reliquia», «robar está muy fuerte […] tiene que ser algo más ligero», «dejarlas como reliquias»; of the
        /// ones offered for the Pícara he chose the gold: «me gusta más el del oro»). A hero is her cards and her numbers: this is one small thing, without draw or mana, that goes with the class and not with one of
        /// its strategies. It is seen first in the list of her relics, but nothing offers it, counts it, sells it or fuses it.</summary>
        public static readonly IReadOnlyDictionary<HeroKind, RelicDefinition> Traits = new Dictionary<HeroKind, RelicDefinition> {
            [HeroKind.Warrior] = Relic("trait_warrior", "Petaca Abollada", 1, "Al ganar un combate recuperas el " + HotBlood + " % de tu vida máxima.", W),
            [HeroKind.Mage] = Relic("trait_mage", "Rueda de Cerillas", 1, "Al empezar cada combate, 2 de un elemento al azar a todos los enemigos.", M, On(When.FightStart, Deed.AnyElement, 2)),
            [HeroKind.Rogue] = Relic("trait_rogue", "Monedero Ajeno", 1, "Ganas " + Pickpocket + " de oro más en cada combate.", R),
        };
        public static bool IsTrait(string tag) => tag != null && tag.StartsWith("trait_", StringComparison.Ordinal);

        // ------------------------------------------------------------------ families
        public static readonly IReadOnlyList<RelicFamily> Families = Array.AsReadOnly(new[] {
            new RelicFamily("cat", "Gato", "Rey de los Gatos", "Cada golpe de tus Ataques suelta una Mosca que hace la mitad de ese daño a un enemigo al azar.", "cat_tail", "cat_paw", CatCollar, "cat_eye", "hairball", DeadCat, "smelly_song", "monkey_paw", "fox_tail"),
            new RelicFamily("angel", "Ángel", "Serafín", "Tu escudo ya no se pierde al empezar tu turno.", "halo", Mantle, Wafer, "grail", SacredHeart, "candle_wings", "phoenix_feather", "votive_candle", "blood_cup"),
            new RelicFamily("demon", "Demonio", "Leviatán", "Al empezar cada turno, tu Fuerza se duplica (al menos +2).", "pentagram", "signed_pact", "black_taper", Brimstone, "goat_skull", "dark_stain", "cursed_contract", "blood_rune", "oath_dagger"),
            new RelicFamily("book", "Libro", "Ratón de Biblioteca", "Cada cuarta carta que juegas en un turno se lanza dos veces.", "prank_manual", ForbiddenScroll, "song_book", "ink_blot", "hundred_poems", "record_book", "exercise_book", "pet_book", "blank_grimoire", "tab_book"),
            new RelicFamily("ninja", "Ninja", "La Sombra", "La primera carta que juegas cada turno deja 2 copias falsas en tu mano, que cuestan 0.", "village_band", "noodle_bowl", CopyEye, "smoke_bomb", "ankle_weights", ForbiddenScroll, "eight_keys", "mist_flask", "monk_wraps"),
            new RelicFamily("robot", "Robot", "La Dobladora", "Toda la Fuerza, la Destreza y la Carga que ganas se duplican.", "nine_volts", BenderArm, "bent_antenna", "millennium_pod", "uranium_rod", Cups, "copper_coil", "arcane_battery", "bill_machine"),
            new RelicFamily("pirate", "Pirata", "Rey del Mar", "Ganas el doble de oro en los combates y cada jefe deja una reliquia más.", "wanted_poster", "straw_hat", SeaCompass, DevilFruit, TreasureMap, "great_treasure", BossHead, "torn_map", "spyglass", "anchor"),
            new RelicFamily("glutton", "Comilón", "La Gran Comilona", "Tu vida máxima sube la mitad, y tus Ataques hacen 1 de daño más por cada 20 de vida máxima.", Donut, "plain_can", Mushroom, Chewing, "popcorn", "noodle_bowl", "wild_fruit", "blood_potion", "canteen"),
        });
        private static readonly Dictionary<string, RelicFamily[]> familiesOf = Families.SelectMany(f => f.Tags.Select(t => (t, f))).GroupBy(p => p.t).ToDictionary(g => g.Key, g => g.Select(p => p.f).ToArray());
        public static IReadOnlyList<RelicFamily> FamiliesOf(string tag) => tag != null && familiesOf.TryGetValue(tag, out var f) ? f : Array.Empty<RelicFamily>();
        public static RelicFamily Family(string id) => Families.First(f => f.Id == id);
        /// <summary>How many relics of a family there are among these.</summary>
        public static int CountOf(RelicFamily family, IEnumerable<string> tags) => tags.Count(family.Tags.Contains);

        private static readonly HashSet<string> RelicIds = new HashSet<string>(Relics.Select(r => r.Id));
        private static readonly HashSet<string> tags = new HashSet<string>(Relics.Select(r => r.Tag));
        public static bool IsTag(string tag) => tag != null && tags.Contains(tag);
        public static bool IsRelic(string id) => id != null && RelicIds.Contains(id);
        /// <summary>Relics that only do something the moment she gets them: a copy of one does it again.</summary>
        public static readonly IReadOnlyCollection<string> OnPickup = new HashSet<string> { DoubleVision, BoxInBox, ResetKey, Certificate2 };
    }
}
