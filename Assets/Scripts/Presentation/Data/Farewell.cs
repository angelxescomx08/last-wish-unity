using System;
using LastWish.Domain;

namespace LastWish.Presentation
{
    /// <summary>Carta de Despedida: the card a dead hero leaves for the next run, one file beside the preferences. It waits there
    /// until a run starts and is spent then (a damaged file is just forgotten).</summary>
    public static class Farewell
    {
        public const string FileName = "farewell.json";

        public static void Leave(IStorage storage, CardDefinition card)
        {
            if (storage == null || card == null) return;
            try { storage.Write(FileName, Write(card)); } catch (Exception) { }
        }

        /// <summary>The card left by the last hero, or null. Taking it spends it.</summary>
        public static CardDefinition Take(IStorage storage)
        {
            if (storage == null) return null;
            try
            {
                var text = storage.Read(FileName);
                if (string.IsNullOrEmpty(text)) return null;
                storage.Delete(FileName);
                return Read(text);
            }
            catch (Exception) { return null; }
        }

        /// <summary>Only what names the card (its id, upgrade and chroma, or its parts): the card itself is made again from the
        /// game's content, so an edited file cannot invent one.</summary>
        public static string Write(CardDefinition card)
        {
            var ids = new System.Collections.Generic.List<string>();
            foreach (var part in CardFusion.Leaves(card)) ids.Add("\"" + part.Id + (part.Upgraded ? "+" : "") + "\"");
            return "{\"cards\": [" + string.Join(", ", ids) + "], \"chroma\": " + (int)card.Chroma + "}";
        }

        public static CardDefinition Read(string text)
        {
            var data = Json.Obj(Json.Parse(text)); var list = new System.Collections.Generic.List<CardDefinition>();
            foreach (var item in Json.Arr(data.Get("cards")))
            {
                var id = Json.Str(item); var plus = id.EndsWith("+", StringComparison.Ordinal);
                var card = Find(plus ? id.Substring(0, id.Length - 1) : id);
                if (card == null) return null;
                list.Add(plus ? card.Upgrade() : card);
            }
            if (list.Count == 0 || list.Count > 100) return null;
            var chroma = (ChromaKind)Math.Max(0, Math.Min((int)ChromaKind.Diamond, Json.Int(data.Get("chroma"))));
            if (list.Count > 1) return CardFusion.FromLeaves(list, chroma, false);
            return chroma == ChromaKind.None ? list[0].Copy() : list[0].WithChroma(chroma);
        }

        private static CardDefinition Find(string id)
        {
            foreach (var card in RunContent.Cards) if (card.Id == id) return card;
            foreach (HeroKind hero in Enum.GetValues(typeof(HeroKind)))
                foreach (var card in RunContent.StarterDeck(hero)) if (card.Id == id) return card;
            return null;
        }
    }
}
