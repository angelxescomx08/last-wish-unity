using System;
using LastWish.Domain;
using System.Collections.Generic;
using System.Linq;

namespace LastWish.Presentation
{
    /// <summary>What the shopkeeper reacts to.</summary>
    public enum MerchantCue { Enter, Idle, HoverCard, HoverPack, HoverGolden, HoverPoor, BuyCard, BuyPack, BuyGolden, Poor, Sold, SoldOut, Reroll }

    /// <summary>The shopkeeper's lines (on screen, so in Spanish). <c>{item}</c> is the offer's name, <c>{short}</c> the gold
    /// that is missing. Lines never refer to the item with a gendered word, so any card or pack name fits.</summary>
    public static class MerchantLines
    {
        public static readonly IReadOnlyDictionary<MerchantCue, string[]> All = new Dictionary<MerchantCue, string[]>
        {
            [MerchantCue.Enter] = new[]
            {
                "¡Bienvenido, viajero! Todo lo que ves está a la venta.", "Ah, un cliente. Las criptas son malas para el negocio.",
                "Pasa, pasa. Mis precios son casi honrados.", "Mira sin miedo: mirar todavía es gratis.",
                "¿Sigues vivo? Entonces puedes comprar algo.",
            },
            [MerchantCue.Idle] = new[]
            {
                "Este farol no se apaga ni con la lluvia de la cripta.", "Llevo tres pisos cargando esta mochila. Compra algo y aligérame.",
                "Los muertos no compran nada. Tú sí, ¿verdad?", "Una vez le vendí una espada a un esqueleto. Bueno... se la llevó.",
                "No regateo. Bueno, casi nunca.", "¿Te decides o le pongo precio a tu indecisión?",
            },
            [MerchantCue.HoverCard] = new[]
            {
                "¿{item}? Tienes buen ojo.", "Esa carta la gané jugando. Hice trampa, claro.", "Con esa ya sabes lo que te llevas. Con los sobres, no.",
                "Con eso las criptas te temerán un poco más.",
            },
            [MerchantCue.HoverPack] = new[] { "Cinco cartas y una sorpresa.", "Los sobres nunca mienten. Casi nunca.", "¿{item}? Ábrelo y elige con calma." },
            [MerchantCue.HoverGolden] = new[] { "¡Esa brilla! Efecto doble, placer doble.", "Oro de verdad. Lo mordí para comprobarlo." },
            [MerchantCue.HoverPoor] = new[] { "Te faltan {short} monedas. Puedo esperar.", "Mirar es gratis. Comprar ya es otra historia." },
            [MerchantCue.BuyCard] = new[]
            {
                "¡Trato hecho! Barájala bien.", "¡{item}! No acepto devoluciones.", "Excelente elección. Mi bolsa te lo agradece.",
                "Que te salga en la primera mano.",
            },
            [MerchantCue.BuyPack] = new[] { "¡Ábrelo! A ver qué te toca.", "Que salga algo bueno...", "Cinco cartas, un destino." },
            [MerchantCue.BuyGolden] = new[] { "¡La dorada! Esa la voy a extrañar.", "Brilla más en tus manos que en las mías." },
            [MerchantCue.Poor] = new[]
            {
                "Sin oro no hay trato, amigo.", "Te faltan {short} de oro. Vuelve con la bolsa llena.", "Mi generosidad tiene un límite: el precio.",
            },
            [MerchantCue.Sold] = new[] { "Ya lo vendí. Ni yo tengo dos.", "Agotado. Haber madrugado." },
            [MerchantCue.SoldOut] = new[] { "¡Me dejaste sin nada! Hasta la próxima, viajero.", "Ni una carta me queda. Renueva y saco más." },
            [MerchantCue.Reroll] = new[] { "¿Nada te convence? A ver qué más llevo.", "Vaciar la mochila cuesta. Cada vez un poco más.", "Todo nuevo. Bueno, nuevo para ti." },
        };

        public static string Fill(string line, string item, Big shortBy) =>
            line.Replace("{item}", item ?? "Eso").Replace("{short}", Numbers.FormatGold(shortBy));
    }

    /// <summary>
    /// What the shopkeeper says and when (<see cref="NpcSpeech{TCue}"/>): purchases, refusals and greetings always speak;
    /// hovering an offer only sometimes; after a quiet spell he chats.
    /// </summary>
    public sealed class MerchantSpeech : NpcSpeech<MerchantCue>
    {
        public MerchantSpeech(int seed, IReadOnlyDictionary<MerchantCue, string[]> lines = null) : base(seed, lines ?? MerchantLines.All, MerchantCue.Idle, MerchantLines.Fill) { }

        /// <summary>The animation a line starts with: he tips his hat when you walk in, bows after a sale (and when you empty
        /// the shop), shakes his head at a refusal; other lines have none (he just talks).</summary>
        public static string ReactionOf(MerchantCue cue)
        {
            switch (cue)
            {
                case MerchantCue.Enter: return "greet";
                case MerchantCue.BuyCard: case MerchantCue.BuyPack: case MerchantCue.BuyGolden: case MerchantCue.SoldOut: return "thanks";
                case MerchantCue.Reroll: return "greet";
                case MerchantCue.Poor: case MerchantCue.Sold: return "no";
                default: return null;
            }
        }
    }

    /// <summary>
    /// Which animation of El Mercader plays (<see cref="NpcPose"/>): greet, thanks and no follow his lines, he talks while a
    /// line is typed and flips a coin when the shop has been quiet a while.
    /// </summary>
    public sealed class MerchantPose : NpcPose
    {
        public MerchantPose(int seed) : base(seed, "coins") { }
        public void Update(float dt, MerchantSpeech speech, NpcSheet sheet) => Update(dt, speech.Lines, MerchantSpeech.ReactionOf(speech.Cue), speech.Talking, sheet);
    }

    /// <summary>El Mercader's sheet: Tools/VfxLab/merchant.html → export_merchant_art.py → Resources/Game/Shop.</summary>
    public static class MerchantSheet
    {
        public static NpcSheet Load(Art art) => NpcSheet.Load(art, "Shop/merchant");
    }

    /// <summary>What Don Sobre says: the packs of his house, a strategy at a time. Same rules as <see cref="MerchantLines"/>.</summary>
    public static class PackSellerLines
    {
        public static readonly IReadOnlyDictionary<MerchantCue, string[]> All = new Dictionary<MerchantCue, string[]>
        {
            [MerchantCue.Enter] = new[] { "¡Hola, hola! Aquí todos venimos cerrados.", "Pasa. Arriba, por estrategia. Abajo, los de siempre.", "¿Buscas algo en concreto? Tengo un sobre para eso.", "¡Qué gusto! Abre lo que quieras, menos a mí." },
            [MerchantCue.Idle] = new[] { "Yo también traigo cinco cartas dentro. No están en venta.", "Elige un camino y sigue abriendo de lo mismo. Así salen los combos.", "Cuando me río se me despega la solapa.", "Un mazo que hace de todo no hace nada.", "El Mercader vende cartas sueltas. Qué falta de misterio." },
            [MerchantCue.HoverCard] = new[] { "¿{item}? Buena mano." },
            [MerchantCue.HoverPack] = new[] { "¿{item}? Cinco cartas y eliges.", "Ese lo cerré yo mismo.", "Si ya llevas dos así, no lo pienses." },
            [MerchantCue.HoverGolden] = new[] { "¡Primo mío! De los dorados te quedas más.", "Ese brilla hasta con la luz apagada." },
            [MerchantCue.HoverPoor] = new[] { "Te faltan {short} monedas. Yo no me muevo.", "Mirar no despega la solapa." },
            [MerchantCue.BuyCard] = new[] { "¡Para ti!" },
            [MerchantCue.BuyPack] = new[] { "¡Rómpelo sin miedo!", "Con cuidado, que tiene familia.", "Que salga justo la que te falta." },
            [MerchantCue.BuyGolden] = new[] { "¡Se va el dorado! Snif.", "Ábrelo con las dos manos." },
            [MerchantCue.Poor] = new[] { "Sin oro no hay solapa que se abra.", "Te faltan {short} de oro. Te lo guardo.", "Fiado no. Ya me pasó con un esqueleto." },
            [MerchantCue.Sold] = new[] { "Ese ya se fue de casa.", "Solo había uno así." },
            [MerchantCue.SoldOut] = new[] { "¡Me dejaste la casa vacía! Renueva y traigo más." },
            [MerchantCue.Reroll] = new[] { "¡Barajo la estantería! Otra vez, un poco más caro.", "A ver si ahora sale tu estrategia.", "Fuera estos, vengan otros." },
        };
    }

    /// <summary>Don Sobre, the living pack that keeps the house of packs: Tools/VfxLab/pack_seller.py → Resources/Game/Shop.</summary>
    public static class PackSellerSheet
    {
        public static NpcSheet Load(Art art) => NpcSheet.Load(art, "Shop/pack_seller");
    }
}
