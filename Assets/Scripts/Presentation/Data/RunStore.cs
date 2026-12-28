using System;
using System.Collections.Concurrent;
using System.Globalization;
using System.Reflection;
using System.Text;
using LastWish.Domain;

namespace LastWish.Presentation
{
    /// <summary>A run that waits to be gone on with: the run itself, its name (<see cref="Id"/>: the same in every sitting), how many times she has sat down to it and the seconds played.</summary>
    public sealed class SavedRun
    {
        public RunState Run; public Spoils Spoils; public string Id = ""; public int Sitting = 1; public double Seconds;
        /// <summary>«La Pícara · Piso 3 de 5»</summary>
        public string Title => Run.Hero.Name + "  ·  " + (Run.Endless ? "Piso " + Run.Floor + ", modo infinito" : "Piso " + Run.Floor + " de " + RunState.LastFloor);
        /// <summary>«82/100 de vida · 540 de oro · 14 cartas»</summary>
        public string Detail => Numbers.Pair(Run.Hp, Run.MaxHp) + " de vida  ·  " + Numbers.FormatGold(Run.Gold) + " de oro  ·  " + Run.Deck.Count + (Run.Deck.Count == 1 ? " carta" : " cartas");
    }

    /// <summary>A fight that has been won and whose reward has not been taken yet: with it and the run, the same reward opens again.</summary>
    public sealed class Spoils { public RoomKind Kind; public Big Gold; public int Loot; public bool Hoards; }

    /// <summary>
    /// The run kept to go on another day (user, 2026-12-27: «haz eso de guardar la partida, creo que es importante»): one file beside the preferences, written by itself each time she is back on the map and each time she wins a fight,
    /// and thrown away when the run ends. On the loop that draws only the <see cref="RunSave"/> is made; its text and the file, in the background (<see cref="ILaterStorage"/>). It is the <see cref="RunSave"/> of the rules as text; a field with the value it always has is left out, so a field added later needs nothing here and older files still open.
    /// </summary>
    public static class RunStore
    {
        public const string FileName = "run.json"; private const int Format = 1;
        /// <summary>One more each time the kept run changes: the menu looks again.</summary>
        public static int Changes { get; private set; }

        public static bool Keep(IStorage storage, RunState run, string id, int sitting, double seconds, Spoils spoils = null)
        {
            if (storage == null || run == null || run.IsDead) return false;
            try
            {
                var save = run.CreateSave();
                string Text()
                {
                    var sb = new StringBuilder(8192); sb.Append("{\"format\": ").Append(Format).Append(", \"id\": "); Json.Quote(sb, id ?? ""); sb.Append(", \"sitting\": ").Append(sitting.ToString(CultureInfo.InvariantCulture));
                    sb.Append(", \"seconds\": ").Append(Math.Max(0, seconds).ToString("0.0", CultureInfo.InvariantCulture));
                    if (spoils != null) { sb.Append(", \"spoils\": {\"kind\": ").Append((int)spoils.Kind).Append(", \"gold\": "); Json.Quote(sb, spoils.Gold.Save()); sb.Append(", \"loot\": ").Append(spoils.Loot.ToString(CultureInfo.InvariantCulture)).Append(", \"hoards\": ").Append(spoils.Hoards ? "true}" : "false}"); }
                    sb.Append(", \"run\": "); Put(sb, save); return sb.Append('}').ToString();
                }
                if (storage is ILaterStorage later) later.WriteLater(FileName, Text); else storage.Write(FileName, Text());
                Changes++; return true;
            }
            catch (Exception) { return false; }
        }

        /// <summary>The run that waits, or null: there is none, or this version of the game cannot open it.</summary>
        public static SavedRun Find(IStorage storage)
        {
            try
            {
                var text = storage?.Read(FileName); if (string.IsNullOrEmpty(text)) return null;
                var data = Json.Obj(Json.Parse(text)); if (data == null || Json.Int(data.Get("format")) != Format) return null;
                var run = RunState.FromSave((RunSave)Made(typeof(RunSave), data.Get("run")));
                Spoils spoils = null; var won = Json.Obj(data.Get("spoils")); var kind = (RoomKind)Json.Int(won.Get("kind"));
                if (won != null && (kind == RoomKind.Combat || kind == RoomKind.Elite || kind == RoomKind.Boss)) spoils = new Spoils { Kind = kind, Gold = Big.TryParse(Json.Str(won.Get("gold")), out var gold) ? gold : 0, Loot = Json.Int(won.Get("loot")), Hoards = won.Get("hoards") is true };
                return new SavedRun { Run = run, Spoils = spoils, Id = Json.Str(data.Get("id")) ?? "", Sitting = Math.Max(1, Json.Int(data.Get("sitting"), 1)), Seconds = Math.Max(0, Json.Num(data.Get("seconds"))) };
            }
            catch (Exception) { return null; }
        }

        public static void Forget(IStorage storage) { if (storage == null) return; try { storage.Delete(FileName); } catch (Exception) { } Changes++; }

        // ------------------------------------------------------------------ the fields of a save, as text and back
        private static readonly ConcurrentDictionary<Type, (FieldInfo[] fields, object[] usual)> Known = new ConcurrentDictionary<Type, (FieldInfo[], object[])>();
        private static (FieldInfo[] fields, object[] usual) Of(Type type) => Known.GetOrAdd(type, t => { var fields = t.GetFields(BindingFlags.Public | BindingFlags.Instance); var plain = Activator.CreateInstance(t); return (fields, Array.ConvertAll(fields, f => f.GetValue(plain))); });

        private static void Put(StringBuilder sb, object value)
        {
            switch (value)
            {
                case null: sb.Append("null"); return;
                case string s: Json.Quote(sb, s); return;
                case bool b: sb.Append(b ? "true" : "false"); return;
                case int n: sb.Append(n.ToString(CultureInfo.InvariantCulture)); return;
                case long n: sb.Append(n.ToString(CultureInfo.InvariantCulture)); return;
                case Array list: sb.Append('['); for (var i = 0; i < list.Length; i++) { if (i > 0) sb.Append(", "); Put(sb, list.GetValue(i)); } sb.Append(']'); return;
            }
            var (fields, usual) = Of(value.GetType()); var first = true; sb.Append('{');
            for (var i = 0; i < fields.Length; i++)
            {
                var one = fields[i].GetValue(value); if (one == null || one.Equals(usual[i])) continue;
                if (!first) sb.Append(", "); first = false; sb.Append('"').Append(fields[i].Name).Append("\": "); Put(sb, one);
            }
            sb.Append('}');
        }
        private static object Made(Type type, object said)
        {
            if (said == null) return null;
            if (type == typeof(string)) return (string)said;
            if (type == typeof(bool)) return (bool)said;
            if (type == typeof(int)) return checked((int)(long)said);
            if (type == typeof(long)) return (long)said;
            if (type.IsArray)
            {
                var list = Json.Arr(said) ?? throw new FormatException(); var one = type.GetElementType(); var made = Array.CreateInstance(one, list.Count);
                for (var i = 0; i < list.Count; i++) made.SetValue(Made(one, list[i]), i); return made;
            }
            var data = Json.Obj(said) ?? throw new FormatException(); var (fields, _) = Of(type); var result = Activator.CreateInstance(type);
            foreach (var field in fields) if (data.TryGetValue(field.Name, out var value) && value != null) field.SetValue(result, Made(field.FieldType, value));
            return result;
        }
    }
}
