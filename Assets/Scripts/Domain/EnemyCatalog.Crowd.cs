using System;
using System.Collections.Generic;
using System.Linq;

namespace LastWish.Domain
{
    /// <summary>One move of an enemy of the crowd, read from its code (Tools/SpriteEnemies/cast.py says what each word means).</summary>
    internal sealed class CrowdMove
    {
        public string Id, Name, Text; public int Attack, Hits = 1, Block, Guard, Heal, Siphon, Steal, Swallow, AllyBlock, AllyStrength, Strength, Wounds, Mold, Spores, Aim; public bool Drains, Cleans, Phase; public HordeAim Looks;
        public readonly List<(StatusKind kind, int n)> Debuffs = new List<(StatusKind, int)>(), Gains = new List<(StatusKind, int)>(), Sets = new List<(StatusKind, int)>();

        private static readonly Dictionary<string, StatusKind> Harm = new Dictionary<string, StatusKind> {
            ["weak"] = StatusKind.Weak, ["frail"] = StatusKind.Frail, ["vuln"] = StatusKind.Vulnerable, ["bleed"] = StatusKind.Bleed, ["nec"] = StatusKind.Necrosis, ["exh"] = StatusKind.Exhaustion,
            ["frost"] = StatusKind.Frostbite, ["ember"] = StatusKind.Embers, ["static"] = StatusKind.Static, ["poison"] = StatusKind.Poison };
        private static StatusKind Kind(string s) => (StatusKind)Enum.Parse(typeof(StatusKind), s);

        public CrowdMove(string id, string written)
        {
            var part = written.Split('|'); Id = id; Name = part[0]; Text = part[1];
            foreach (var word in part[2].Split(new[] { ' ' }, StringSplitOptions.RemoveEmptyEntries))
            {
                if (word.StartsWith("set:", StringComparison.Ordinal) || word.StartsWith("gain:", StringComparison.Ordinal)) { var w = word.Split(':'); (w[0] == "set" ? Sets : Gains).Add((Kind(w[1]), int.Parse(w[2]))); continue; }
                var end = word.Length; while (end > 0 && char.IsDigit(word[end - 1])) end--;
                var name = word.Substring(0, end); var n = end < word.Length ? int.Parse(word.Substring(end)) : 0;
                if (name.StartsWith("aim:", StringComparison.Ordinal)) { Looks = (HordeAim)Enum.Parse(typeof(HordeAim), name.Substring(4)); Aim = Math.Max(1, n); continue; }
                if (Harm.TryGetValue(name, out var harm)) { Debuffs.Add((harm, n)); continue; }
                switch (name)
                {
                    case "a": Attack = n; break; case "x": Hits = n; break; case "b": Block = n; break; case "g": Guard = n; break; case "str": Strength = n; break; case "heal": Heal = n; break; case "ls": Drains = true; break;
                    case "siphon": Siphon = n; break; case "steal": Steal = n; break; case "swallow": Swallow = n; break; case "clean": Cleans = true; break; case "phase": Phase = true; break;
                    case "herida": Wounds = n; break; case "moho": Mold = n; break; case "espora": Spores = n; break; case "allyb": AllyBlock = n; break; case "allystr": AllyStrength = n; break;
                    default: throw new ArgumentException("Unknown word in " + id + ": " + word);
                }
            }
        }
    }

    /// <summary>An enemy of the crowd as it was written.</summary>
    internal sealed class CrowdMember
    {
        public string Ai, Name, Identity, Title, Like, Order, Order2; public int Hp, Min, Max; public EnemyTier Tier; public StatusAmount[] Start; public CrowdMove[] Moves; public CrowdMove Final;
        public CrowdMove Phase => Moves.FirstOrDefault(m => m.Phase);
        public int Starts(StatusKind kind) { foreach (var s in Start) if (s.Kind == kind) return s.Amount.Count(1000); return 0; }
        public string Sleep => Ai + "_sleep"; public string TakeOff => Ai + "_fly";

        public CrowdMember(string[] w)
        {
            Ai = w[0]; Name = w[1]; Hp = int.Parse(w[2]); Tier = w[3] == "b" ? EnemyTier.Boss : w[3] == "e" ? EnemyTier.Elite : EnemyTier.Normal; Min = int.Parse(w[4]); Max = int.Parse(w[5]) >= 99 ? EnemyCatalog.NoLastFloor : int.Parse(w[5]);
            Identity = w[6]; Title = w[7]; Like = w[9] == "" ? null : w[9]; Order = w[10]; Order2 = w[11] == "" ? null : w[11];
            Start = w[8].Split(new[] { ' ' }, StringSplitOptions.RemoveEmptyEntries).Select(s => s.Split(':')).Select(s => new StatusAmount((StatusKind)Enum.Parse(typeof(StatusKind), s[0]), int.Parse(s[1]))).ToArray();
            if (w[12] != "") Final = new CrowdMove(Ai + "_final", w[12]);
            Moves = w.Skip(13).Select((m, i) => new CrowdMove(Ai + "_" + (char)('a' + i), m)).ToArray();
        }
    }

    /// <summary>
    /// The crowd (user, 2026-12-28: «hay que llegar yo creo que a unos 400»): so that the same enemy is hardly ever met twice in a run. They come in batches: only the ones that already have a drawing of their own. They are written in
    /// Tools/SpriteEnemies/roster.json —what they are called and do— and come here through Tools/GenerateCrowd.py (<see cref="CrowdData"/>); their moves are built in <c>EnemyPatterns.Crowd</c> and
    /// what only they do lives in <c>CombatState.Crowd</c>. They follow the rules of the horde (<see cref="IsHorde"/>).
    /// </summary>
    public static partial class EnemyCatalog
    {
        private static Dictionary<string, CrowdMember> crowd;
        private static Dictionary<string, CrowdMember> CrowdMembers { get { if (crowd != null) return crowd; var all = new Dictionary<string, CrowdMember>(StringComparer.Ordinal); foreach (var w in CrowdData.All) { var m = new CrowdMember(w); all.Add(m.Ai, m); } return crowd = all; } }
        private static IReadOnlyList<EnemyDefinition> crowdDefinitions; private static IReadOnlyList<EncounterGroup> crowdGroups; private static IReadOnlyList<BossEncounter> crowdBossEncounters; private static string[] crowdSolos, crowdElites;

        internal static CrowdMember CrowdOf(string ai) => ai != null && CrowdMembers.TryGetValue(ai, out var m) ? m : null;
        public static bool IsCrowd(string ai) => ai != null && CrowdMembers.ContainsKey(ai);
        public static IReadOnlyList<EnemyDefinition> CrowdDefinitions => crowdDefinitions ??= Array.AsReadOnly(CrowdMembers.Values.Select(m => new EnemyDefinition(m.Ai, m.Name, m.Ai, m.Hp, m.Tier == EnemyTier.Boss, m.Tier == EnemyTier.Elite) { Like = m.Like }).ToArray());
        private static string[] CrowdSolos => crowdSolos ??= CrowdMembers.Values.Where(m => m.Tier == EnemyTier.Normal).Select(m => m.Ai).ToArray();
        private static string[] CrowdElites => crowdElites ??= CrowdMembers.Values.Where(m => m.Tier == EnemyTier.Elite).Select(m => m.Ai).ToArray();
        public static IReadOnlyList<EncounterGroup> CrowdGroups => crowdGroups ??= Array.AsReadOnly(CrowdData.Groups.Select(w => new EncounterGroup {
            Key = w[0], Name = w[1], HpFactor = double.Parse(w[2], System.Globalization.CultureInfo.InvariantCulture), MinFloor = int.Parse(w[3]), MaxFloor = int.Parse(w[4]) >= 99 ? NoLastFloor : int.Parse(w[4]), Synergy = w[5], Members = w.Skip(6).ToArray() }).ToArray());
        public static IReadOnlyList<BossEncounter> CrowdBossEncounters => crowdBossEncounters ??= Array.AsReadOnly(CrowdDefinitions.Where(d => d.Boss).Select(d => new BossEncounter { Key = d.Ai, Name = d.Name, Members = L(d.Ai) }).ToArray());

        /// <summary>Statuses only they have (no collisions with cards, relics, identities, intents or the other floors).</summary>
        public static readonly IReadOnlyDictionary<StatusKind, string> CrowdStatusNames = new Dictionary<StatusKind, string> {
            [StatusKind.Quirk] = "Manía", [StatusKind.Gluttony] = "Gula", [StatusKind.Envy] = "Envidia", [StatusKind.Thick] = "Pellejo Duro", [StatusKind.Martyr] = "Mártir", [StatusKind.Slippery] = "Escurridizo",
            [StatusKind.Slumber] = "Sueño", [StatusKind.Splinters] = "Astillas", [StatusKind.Prying] = "Fisgoneo", [StatusKind.Cracked] = "Grietas",
        };

        /// <summary>What the panel says of each status an enemy of the crowd begins with ({n}: how much).</summary>
        private static readonly Dictionary<StatusKind, string> CrowdRules = new Dictionary<StatusKind, string> {
            [StatusKind.Quirk] = "Manía: si terminas tu turno con un número par de cartas jugadas (ninguna también cuenta), gana {n} de Fuerza.",
            [StatusKind.Gluttony] = "Gula: cada carta que juegues sin pagar maná lo cura {n}.", [StatusKind.Envy] = "Envidia: cada carta de 2 de maná o más que juegues le da {n} de escudo.",
            [StatusKind.Thick] = "Pellejo Duro: los golpes de {n} o menos solo le hacen 1.", [StatusKind.Martyr] = "Mártir: al morir, los que queden a su lado ganan {n} de Fuerza.",
            [StatusKind.Slippery] = "Escurridizo: el primer golpe de cada turno no le hace nada.", [StatusKind.Slumber] = "Sueño: duerme {n} turnos. Cada uno le da 1 de Fuerza. Si lo golpeas, se despierta en el acto.",
            [StatusKind.Splinters] = "Astillas: si un golpe le quita todo el escudo, te hace {n} de daño (tu escudo lo para).", [StatusKind.Prying] = "Fisgoneo: al empezar su turno gana {n} de escudo por cada carta que te hayas guardado en la mano.",
            [StatusKind.Cracked] = "Grietas: cada golpe le hace {n} más.", [StatusKind.Thorns] = "Pinchos: cada carta tuya que le haga daño te hace {n}.", [StatusKind.Shell] = "Blindaje: conserva hasta {n} de escudo de un turno a otro.",
            [StatusKind.Grudge] = "Rencor: al morir te hace {n} de daño (tu escudo lo para).", [StatusKind.Regen] = "Cicatrización: se cura {n} al terminar cada uno de sus turnos.", [StatusKind.Ritual] = "Rito: gana {n} de Fuerza al terminar cada uno de sus turnos.",
            [StatusKind.Reflect] = "Reflejo: te devuelve parte de los {n} primeros golpes grandes que reciba.", [StatusKind.Thirst] = "Ansia de Sangre: si pierdes vida, gana {n} de Fuerza.", [StatusKind.Rage] = "Cólera: cada golpe que lo hiera le da {n} de Fuerza hasta que actúe.",
            [StatusKind.Crust] = "Costra: si repites una carta en el mismo turno, gana {n} de escudo.", [StatusKind.Molten] = "Piel Ardiente: cada carta que le haga daño te deja {n} Ascuas.", [StatusKind.Wick] = "Pabilo: cada turno se quema un poco y gana {n} de Fuerza.",
            [StatusKind.Vigil] = "Vigilancia: a partir de tu {n}.ª carta de cada turno, cada una más le da 1 de Fuerza.", [StatusKind.BanAttacks] = "Veto a los Ataques: cada Ataque que juegues le da {n} de Fuerza para su próxima acción.",
            [StatusKind.BanSkills] = "Veto a las Habilidades: cada Habilidad que juegues le da {n} de Fuerza para su próxima acción.", [StatusKind.Tempered] = "Vidrio Templado: pierde como mucho el {n} % de su vida en un turno.",
            [StatusKind.Lives] = "Vidas: un solo golpe le quita como mucho 1/{n} de su vida.", [StatusKind.Sap] = "Savia: cada Habilidad que juegues lo cura {n}.", [StatusKind.Lantern] = "Linterna: si no le aciertas {n} golpes antes de que actúe, el turno siguiente tienes 1 de maná menos.",
            [StatusKind.Spite] = "Despecho: si en tu turno no lo golpeas, gana {n} de Fuerza.", [StatusKind.Scales] = "Escamas: mientras le quede alguna de las {n}, los golpes le hacen la mitad. Cada golpe rompe una.",
            [StatusKind.Flight] = "Vuelo: los golpes le hacen la mitad. Con {n} golpes cae Aturdido, y después vuelve a subir.", [StatusKind.Inertia] = "Inercia: se suma a sus golpes. Crece si te hace daño; si le paras el ataque entero, la pierde.",
            [StatusKind.Countdown] = "Cuenta Atrás: baja 1 cada vez que actúa. Si en un turno le quitas un 15 % de su vida o más, sube 1.", [StatusKind.Boil] = "Hervor: gana 1 por cada golpe que lo toque.", [StatusKind.Swarm] = "Bandada: son {n}. Cuanta menos vida le quede, menos golpes da su ataque de grupo.",
            [StatusKind.Gel] = "Gelatina: se queda la primera carta que juegues cada turno. Las recuperas al matarlo.", [StatusKind.Tax] = "Impuestos: cada carta que juegues te cuesta {n} de oro; si no te llega, lo pagas con vida. Si lo matas, lo recuperas.",
            [StatusKind.Reaping] = "Siega: si te queda un {n} % de tu vida o menos, su golpe más temido hace el triple.", [StatusKind.Hollow] = "Hambruna: al actuar se quita todos sus perjuicios y elementos, y gana {n} de Fuerza por cada uno distinto.",
            [StatusKind.Mimicry] = "Imitación: uno de sus ataques golpea una vez por cada Ataque que juegues ese turno (como mucho 6).", [StatusKind.Husk] = "Caparazón: no pierde el escudo. Si un golpe se lo quita todo, queda Aturdido.",
            [StatusKind.Shut] = "Cerrada: los golpes le hacen la mitad hasta que se abre. Abierta, le hacen el doble.", [StatusKind.Secret] = "Sorpresa: esconde lo que va a hacer hasta que le aciertas un golpe.",
            [StatusKind.Beat] = "Latido: baja 1 con cada carta que juegues. Al llegar a 0 te golpea (tu escudo lo para) y vuelve a empezar.",
        };

        private static IEnumerable<EnemyProfile> BuildCrowdProfiles()
        {
            foreach (var m in CrowdMembers.Values)
            {
                var says = m.Start.Select(s => CrowdRules[s.Kind].Replace("{n}", s.Amount.ToString())).ToList(); if (m.Like == "sota") says.Add("En Guardia: los golpes le hacen la mitad. Se pone después de cada carta de Ataque y la baja con cualquier otra.");
                if (m.Final != null) says.Add("Cuando la cuenta llega a 1: " + m.Final.Name + "."); if (m.Order == "R") says.Add("Nunca se sabe qué toca: elige al azar."); if (m.Phase != null) says.Add("Con la mitad de vida: " + m.Phase.Name + ".");
                var moves = m.Moves.Select(x => x.Id).ToList(); if (m.Final != null) moves.Add(m.Final.Id); if (m.Starts(StatusKind.Slumber) > 0) moves.Add(m.Sleep); if (m.Starts(StatusKind.Flight) > 0) moves.Add(m.TakeOff); if (m.Starts(StatusKind.Flight) + m.Starts(StatusKind.Husk) > 0) moves.Add("stunned");
                yield return new EnemyProfile { Ai = m.Ai, Tier = m.Tier, SoloPool = m.Tier == EnemyTier.Normal, HasPhase = m.Phase != null, MinFloor = m.Min, MaxFloor = m.Max, Identity = m.Identity, Title = m.Title, Mechanics = says, StartStatuses = m.Start, Moves = moves };
            }
        }

        /// <summary>How much of a status one of them has on that floor: what is block, life or damage grows like block, life and damage.</summary>
        internal static Big CrowdAmount(StatusKind kind, Big n, int floor)
        {
            switch (kind)
            {
                case StatusKind.Shell: case StatusKind.Crust: case StatusKind.Regen: case StatusKind.Gluttony: case StatusKind.Envy: case StatusKind.Prying: case StatusKind.Sap: case StatusKind.Tax: return ScaleLife(n, floor);
                case StatusKind.Thick: case StatusKind.Splinters: case StatusKind.Grudge: case StatusKind.Cracked: return Scale(n, floor);
                case StatusKind.Quirk: case StatusKind.Martyr: case StatusKind.Thorns: case StatusKind.Ritual: case StatusKind.Thirst: case StatusKind.Rage: case StatusKind.Molten: case StatusKind.Wick: case StatusKind.Spite: case StatusKind.Hollow: case StatusKind.BanAttacks: case StatusKind.BanSkills:
                case StatusKind.Inertia: return Grow(n, floor);
                default: return n;
            }
        }
    }
}
