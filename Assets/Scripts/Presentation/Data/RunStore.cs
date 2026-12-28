using System;
using System.Collections;
using System.Collections.Generic;
using System.Reflection;
using LastWish.Domain;

namespace LastWish.Presentation
{
    /// <summary>A run that waits to be gone on with: the run itself, its name (<see cref="Id"/>: the same in every sitting), how many times she has sat down to it and the seconds played.</summary>
    public sealed class SavedRun
    {
        public RunState Run; public string Id = ""; public int Sitting = 1; public double Seconds;
        /// <summary>«La Pícara · Piso 3 de 5»</summary>
        public string Title => Run.Hero.Name + "  ·  " + (Run.Endless ? "Piso " + Run.Floor + ", modo infinito" : "Piso " + Run.Floor + " de " + RunState.LastFloor);
        /// <summary>«82/100 de vida · 540 de oro · 14 cartas»</summary>
        public string Detail => Numbers.Pair(Run.Hp, Run.MaxHp) + " de vida  ·  " + Numbers.FormatGold(Run.Gold) + " de oro  ·  " + Run.Deck.Count + (Run.Deck.Count == 1 ? " carta" : " cartas");
    }

    /// <summary>
    /// The run kept to go on another day (user, 2026-12-27: «haz eso de guardar la partida, creo que es importante»): one file beside the preferences, written by itself each time she is back on the map and thrown away when
    /// the run ends. It is the <see cref="RunSave"/> of the rules as text; a field with the value it always has is left out, so a field added later needs nothing here and older files still open.
    /// </summary>
    public static class RunStore
    {
        public const string FileName = "run.json"; private const int Format = 1;
        /// <summary>One more each time the kept run changes: the menu looks again.</summary>
        public static int Changes { get; private set; }

        public static bool Keep(IStorage storage, RunState run, string id, int sitting, double seconds)
        {
            if (storage == null || run == null || run.IsDead) return false;
            try
            {
                storage.Write(FileName, Json.Write(new Dictionary<string, object> { ["format"] = Format, ["id"] = id ?? "", ["sitting"] = sitting, ["seconds"] = Math.Round(Math.Max(0, seconds), 1), ["run"] = Fields(run.CreateSave()) }));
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
                return new SavedRun { Run = run, Id = Json.Str(data.Get("id")) ?? "", Sitting = Math.Max(1, Json.Int(data.Get("sitting"), 1)), Seconds = Math.Max(0, Json.Num(data.Get("seconds"))) };
            }
            catch (Exception) { return null; }
        }

        public static void Forget(IStorage storage) { if (storage == null) return; try { storage.Delete(FileName); } catch (Exception) { } Changes++; }

        // ------------------------------------------------------------------ the fields of a save, as text and back
        private static readonly Dictionary<Type, (FieldInfo[] fields, object plain)> Known = new Dictionary<Type, (FieldInfo[], object)>();
        private static (FieldInfo[] fields, object plain) Of(Type type)
        { if (!Known.TryGetValue(type, out var found)) Known[type] = found = (type.GetFields(BindingFlags.Public | BindingFlags.Instance), Activator.CreateInstance(type)); return found; }

        private static Dictionary<string, object> Fields(object from)
        {
            var (fields, plain) = Of(from.GetType()); var said = new Dictionary<string, object>();
            foreach (var field in fields) { var value = field.GetValue(from); if (value != null && !value.Equals(field.GetValue(plain))) said[field.Name] = Text(value); }
            return said;
        }
        private static object Text(object value)
        {
            if (value is string || value is int || value is long || value is bool) return value;
            if (value is Array list) { var all = new List<object>(list.Length); foreach (var one in list) all.Add(one == null ? null : Text(one)); return all; }
            return Fields(value);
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
