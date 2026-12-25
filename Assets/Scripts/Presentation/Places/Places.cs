using System;
using System.Collections.Generic;
using System.Threading.Tasks;
using LastWish.Domain;

namespace LastWish.Presentation
{
    /// <summary>The places a floor can be. Each one is painted by its own part of <see cref="PlacePainter"/>, with its own architecture.</summary>
    public enum Place { Crypt, Cistern, Citadel, Forge, Library, Crystal, Garden, Ramparts, Sunken, Clockwork, Astral, Volcano, Desert, Cathedral, Theatre, Swamp, Laboratory, Prison, Airship, Hive, Boneyard, Street, Throne, Mirrors, Mine, Fungal, Entrails, Harbor }

    /// <summary>What has happened to a place when an endless run comes back to it.</summary>
    public enum Twist { None, Flooded, Overgrown, Frozen, Haunted, Crystal, Burning, Webbed, Gilded, Shattered, Enchanted, Toxic, Buried }
    /// <summary>What falls, blows or floats in a room on top of the air of its place.</summary>
    public enum Weather { Still, Rain, Storm, Snow, Embers, Petals, Spores, Sand, Souls, Stars, Motes, Bats, Butterflies, Mist }
    /// <summary>The great thing that stands in a room, whatever its place is.</summary>
    public enum Landmark { None, Fountain, Skull, Meteor, Obelisk, Cage, Swords, Orb, Thorns, Tentacles, Head, Treasure, Cauldron, Camp, Totem, Portal, Bell, Guardian, Telescope, Coffin, Geode, Blossom, Altar, Well, Cannon }
    /// <summary>The light of a floor: how strong its colours are and what they are bathed in. It is drawn apart from the hue.</summary>
    public enum Hour { Natural, Vivid, Faded, Dusk, Moonlit, Blood, Golden, Jade, Violet, Ashen }

    /// <summary>One room of one floor: what it takes to paint it again, always the same.</summary>
    public sealed class PlacePlan
    {
        public const int Forms = 4;
        public Place Place { get; }
        /// <summary>What everything in the room is drawn from.</summary>
        public ulong Seed { get; }
        public int Floor { get; }
        /// <summary>How many times the endless floors have gone through every place before this one.</summary>
        public int Lap { get; }
        /// <summary>What has happened to the place, and what else on the deep floors.</summary>
        public Twist Twist { get; } public Twist Second { get; }
        public Weather Weather { get; } public Landmark Landmark { get; } public Hour Hour { get; }
        /// <summary>The architecture of the room inside its place (0 to <see cref="Forms"/> - 1).</summary>
        public int Form { get; }
        public bool Boss { get; }
        /// <summary>The first fight of its floor.</summary>
        public bool First { get; internal set; }
        /// <summary>How the colours of the place are turned: hue in degrees, saturation, value.</summary>
        public (float hue, float saturation, float value) Mood { get; }
        public PlacePlan(Place place, ulong seed, int floor = 1, int lap = 0, int form = 0, bool boss = false, (float, float, float)? mood = null, Twist twist = Twist.None, Twist second = Twist.None, Weather weather = Weather.Still, Landmark landmark = Landmark.None, Hour hour = Hour.Natural)
        { Twist = twist; Second = second; Weather = weather; Landmark = landmark; Hour = hour; Place = place; Seed = seed; Floor = floor; Lap = lap; Form = ((form % Forms) + Forms) % Forms; Boss = boss; Mood = mood ?? (0, 1, 1); }
        public override string ToString() => Place + " " + Form + (Boss ? " boss" : "") + " floor " + Floor + " lap " + Lap + " " + Twist + "+" + Second + " " + Weather + " " + Landmark + " " + Hour + " " + (int)Mood.hue + " " + Seed.ToString("x");
    }

    /// <summary>
    /// Which place each floor is (user, 2026-12-25: «quiero que armes los fondos de los diferentes pisos […] que en los pisos infinitos vaya cambiando […] que no se repitan»).
    /// The first four floors are where their enemies live: crypt, cistern, citadel, forge. From the fifth on, the floors of the citadel's enemies go through the cold places and those of the
    /// forge's through the hot ones, in an order of each run, and no place comes back until all of its kind have been seen; when it does, its colours, its light, its
    /// architecture and what has happened to it have changed. Every room of a floor is another room of its place: no two fights of a run are fought in the same one.
    /// </summary>
    public static class Places
    {
        private static readonly Place[] Cold = { Place.Library, Place.Crystal, Place.Garden, Place.Ramparts, Place.Sunken, Place.Clockwork, Place.Astral, Place.Swamp, Place.Laboratory, Place.Airship, Place.Street, Place.Mirrors, Place.Fungal, Place.Harbor, Place.Citadel, Place.Cistern };
        private static readonly Place[] Hot = { Place.Volcano, Place.Desert, Place.Cathedral, Place.Theatre, Place.Prison, Place.Hive, Place.Boneyard, Place.Throne, Place.Mine, Place.Entrails, Place.Forge, Place.Crypt };
        /// <summary>How many places each floor chooses from: a new one is always seen before an old one returns.</summary>
        public static int Kinds => Cold.Length + Hot.Length;

        internal static ulong Mix(ulong a, ulong b) { unchecked { var h = a ^ (b + 0x9E3779B97F4A7C15UL + (a << 6) + (a >> 2)); h = (h ^ h >> 30) * 0xBF58476D1CE4E5B9UL; h = (h ^ h >> 27) * 0x94D049BB133111EBUL; return h ^ h >> 31; } }

        /// <summary>The place of a floor in a run, and how many times its kind has been round.</summary>
        public static (Place place, int lap) Of(long runSeed, int floor)
        {
            if (floor <= 1) return (Place.Crypt, 0); if (floor <= 4) return (floor == 2 ? Place.Cistern : floor == 3 ? Place.Citadel : Place.Forge, 0);
            var kind = floor % 2 == 1 ? Cold : Hot; var step = (floor - 5) / 2; var lap = step / kind.Length; return (Round(kind, runSeed, lap)[step % kind.Length], lap);
        }
        /// <summary>One round through every place of a kind. Citadel, cistern, forge and crypt have just been seen when the endless floors start: they close the first round. No round starts where the last one ended.</summary>
        private static Place[] Round(Place[] kind, long runSeed, int lap)
        {
            var order = (Place[])kind.Clone(); var h = Mix((ulong)runSeed, (ulong)(lap * 977 + kind.Length)); for (var i = order.Length - 1; i > 0; i--) { h = Mix(h, (ulong)i); var j = (int)(h % (ulong)(i + 1)); (order[i], order[j]) = (order[j], order[i]); }
            if (lap == 0) { var late = new List<Place>(); var rest = new List<Place>(); foreach (var p in order) (p == Place.Citadel || p == Place.Cistern || p == Place.Forge || p == Place.Crypt ? late : rest).Add(p); rest.AddRange(late); return rest.ToArray(); }
            var before = Round(kind, runSeed, lap - 1); if (order[0].Equals(before[before.Length - 1])) (order[0], order[1]) = (order[1], order[0]); return order;
        }

        /// <summary>
        /// A room of a floor. <paramref name="step"/> is how many fights of the floor were entered before it: two in a row share neither their architecture, nor their weather, nor what stands in them.
        /// The place, what has happened to it and its colours are of the floor; everything else is of the room.
        /// </summary>
        /// <param name="scene">A fight has room for something great in the middle; the shop, the events and the rest have their own things there.</param>
        public static PlacePlan Room(long runSeed, int floor, string roomId, int step, bool boss = false, bool scene = false)
        {
            var (place, lap) = Of(runSeed, floor); var ground = Mix((ulong)runSeed, (ulong)floor); var seed = Mix(ground, PyRandom.Crc32(roomId ?? "room") * 31UL + (boss ? 7UL : 0)); var own = new Dice(Mix(seed, 0xA17UL)); var (first, second) = TwistOf(runSeed, floor, place, lap);
            var weather = own.Chance(0.26f) ? Weather.Still : Turn(WeathersOf(place), ground ^ 0x3EA7UL, step); var mark = scene || own.Chance(0.2f) ? Landmark.None : Turn(Landmarks, ground ^ 0x57A4DUL, step);
            return new PlacePlan(place, seed, floor, lap, (int)(ground % PlacePlan.Forms) + step, boss, MoodOf(runSeed, floor, lap, place), first, second, weather, mark, HourOf(runSeed, floor, lap)) { First = step == 0 && !boss };
        }
        /// <summary>The step-th of a list in an order of its own: none comes back until all have been.</summary>
        private static T Turn<T>(IReadOnlyList<T> of, ulong seed, int step)
        {
            var order = new int[of.Count]; for (var i = 0; i < order.Length; i++) order[i] = i; var h = seed; for (var i = order.Length - 1; i > 0; i--) { h = Mix(h, (ulong)i); var j = (int)(h % (ulong)(i + 1)); (order[i], order[j]) = (order[j], order[i]); } return of[order[step % order.Length]];
        }

        /// <summary>Places under the ground or under the sea: no sky, so nothing that falls from one.</summary>
        private static bool Deep(Place p) => p == Place.Crypt || p == Place.Cistern || p == Place.Forge || p == Place.Crystal || p == Place.Clockwork || p == Place.Mine || p == Place.Hive || p == Place.Entrails || p == Place.Laboratory || p == Place.Prison || p == Place.Sunken || p == Place.Theatre || p == Place.Mirrors;
        /// <summary>What can fall or float in a place: every one but the ones that make no sense there.</summary>
        public static IReadOnlyList<Weather> WeathersOf(Place place)
        {
            var o = new List<Weather>(); for (var w = Weather.Rain; w <= Weather.Mist; w++) if (!((w == Weather.Rain || w == Weather.Storm || w == Weather.Snow || w == Weather.Sand) && (Deep(place) || place == Place.Astral) || (w == Weather.Rain || w == Weather.Storm || w == Weather.Snow) && (place == Place.Volcano || place == Place.Desert)
                || (w == Weather.Embers || w == Weather.Petals || w == Weather.Bats || w == Weather.Butterflies) && place == Place.Sunken || w == Weather.Snow && place == Place.Citadel || w == Weather.Spores && place == Place.Fungal || w == Weather.Embers && place == Place.Forge)) o.Add(w); return o;
        }
        private static readonly Landmark[] Landmarks = AllLandmarks(); private static Landmark[] AllLandmarks() { var o = new List<Landmark>(); foreach (Landmark l in Enum.GetValues(typeof(Landmark))) if (l != Landmark.None) o.Add(l); return o.ToArray(); }

        /// <summary>What can happen to a place: never what it already is.</summary>
        public static IReadOnlyList<Twist> TwistsOf(Place place)
        {
            var o = new List<Twist>(); for (var t = Twist.Flooded; t <= Twist.Buried; t++) if (!(t == Twist.Flooded && (place == Place.Cistern || place == Place.Sunken || place == Place.Astral || place == Place.Swamp) || t == Twist.Frozen && (place == Place.Citadel || place == Place.Volcano || place == Place.Sunken)
                || t == Twist.Overgrown && (place == Place.Garden || place == Place.Volcano || place == Place.Swamp) || t == Twist.Crystal && place == Place.Crystal || t == Twist.Burning && (place == Place.Volcano || place == Place.Forge || place == Place.Sunken || place == Place.Harbor || place == Place.Swamp)
                || t == Twist.Toxic && place == Place.Entrails || t == Twist.Buried && (place == Place.Desert || place == Place.Sunken || place == Place.Astral) || t == Twist.Gilded && place == Place.Hive)) o.Add(t); return o;
        }
        /// <summary>Two things that can have happened to the same place: not fire and ice, nor two that are drawn on the same floor.</summary>
        public static bool Together(Twist a, Twist b)
        {
            if (a == b) return false; if (a > b) (a, b) = (b, a); return !(a == Twist.Flooded && (b == Twist.Burning || b == Twist.Buried || b == Twist.Toxic || b == Twist.Shattered || b == Twist.Frozen) || a == Twist.Frozen && (b == Twist.Burning || b == Twist.Buried || b == Twist.Toxic) || a == Twist.Burning && (b == Twist.Buried || b == Twist.Toxic || b == Twist.Shattered) || a == Twist.Toxic && b == Twist.Buried);
        }
        /// <summary>The deeper, the more has happened: one of each three of the first four floors, most of the endless ones, and from the second round on all of them; two things at once more and more often. A place never comes back as it was the last time.</summary>
        private static (Twist, Twist) TwistOf(long runSeed, int floor, Place place, int lap)
        {
            var d = new Dice(Mix((ulong)runSeed ^ 0xD1CEUL, (ulong)floor)); if (lap == 0 && !d.Chance(floor <= 4 ? 0.34f : Math.Min(0.9f, 0.5f + (floor - 5) * 0.03f))) return (Twist.None, Twist.None); var of = TwistsOf(place); var first = of[(int)((Mix((ulong)runSeed ^ 0x7157UL, (ulong)place) + (ulong)lap) % (ulong)of.Count)];
            if (floor < 5 || !d.Chance(Math.Min(0.7f, 0.1f + (floor - 5) * 0.03f))) return (first, Twist.None); var with = new List<Twist>(); foreach (var t in of) if (Together(first, t)) with.Add(t); return (first, with[d.I(0, with.Count - 1)]);
        }

        /// <summary>A room of the map of a run. The form follows the fights of the floor, so that each one is fought in another architecture than the last.</summary>
        public static PlacePlan For(RunState run, MapRoom room)
        {
            var step = 0; foreach (var n in run.Map.Nodes) if (n.Visited && n.Id != room.Id && IsFight(n.Kind)) step++; return Room(run.Seed, run.Floor, room.Id, IsFight(room.Kind) ? step : step + 2, room.Kind == RoomKind.Boss, !IsFight(room.Kind));
        }
        public static bool IsFight(RoomKind kind) => kind == RoomKind.Combat || kind == RoomKind.Elite || kind == RoomKind.Boss;
        /// <summary>One run of each four starts in the crypt that was drawn by hand (Dungeon/Floor1).</summary>
        public static bool IsFirstCrypt(PlacePlan plan) => plan.Floor == 1 && plan.First && plan.Seed % 4 == 0;

        /// <summary>Each floor has its own shade; a third of them, and all from the second round on, another colour altogether: one of twelve round the wheel, five steps away from the last floor's.</summary>
        private static (float, float, float) MoodOf(long runSeed, int floor, int lap, Place place)
        {
            var d = new Dice(Mix((ulong)runSeed ^ 0x5EEDUL, (ulong)floor)); var plain = lap == 0 && !d.Chance(floor <= 4 ? 0.3f : 0.6f); var water = place == Place.Cistern || place == Place.Sunken; if (plain) return (water ? d.F(-38, 52) : d.F(-14, 14), d.F(0.85f, 1.15f), 1f);   // water has the colour of its depth
            var turn = (int)((Mix((ulong)runSeed, 0xC0105UL) + (ulong)(floor * 5)) % Hues); return (Around(turn + 1) + d.F(-7, 7), d.F(0.75f, 1.2f), d.F(0.95f, 1.06f));
        }
        /// <summary>The colours a place can turn to, besides its own.</summary>
        public const int Hues = 12; private static float Around(int turn) { var h = turn * 360f / (Hues + 1); return h > 180 ? h - 360 : h; }
        /// <summary>The light of a floor. Two floors in a row never have the same one, unless it is the natural one.</summary>
        private static Hour HourOf(long runSeed, int floor, int lap)
        {
            var d = new Dice(Mix((ulong)runSeed ^ 0x70FEUL, (ulong)floor)); if (d.Chance(floor <= 4 ? 0.45f : lap == 0 ? 0.25f : 0.1f)) return Hour.Natural; return (Hour)(1 + (int)((Mix((ulong)runSeed, 0x11FEUL) + (ulong)(floor * 4)) % (ulong)Hour.Ashen));
        }
        /// <summary>
        /// The rooms anyone would call different: places × architectures (with the hall of the boss) × what has happened to them (nothing, one thing or two) × weathers × what stands in them × colours × lights.
        /// The windows, the sky, the floor, the fires and the small things of each one come from the seed on top of that, and are not counted.
        /// </summary>
        public static long Combinations
        {
            get
            {
                long n = 0; foreach (Place p in Enum.GetValues(typeof(Place))) { var of = TwistsOf(p); long happened = 1 + of.Count; for (var i = 0; i < of.Count; i++) for (var j = i + 1; j < of.Count; j++) if (Together(of[i], of[j])) happened++; n += (PlacePlan.Forms + 1) * happened * (1 + WeathersOf(p).Count); }
                return n * (1 + Landmarks.Length) * (1 + Hues) * (1 + (int)Hour.Ashen);
            }
        }

        // ------------------------------------------------------------------ painting ahead of time

        private static readonly Dictionary<ulong, Task<PlaceImage>> ready = new Dictionary<ulong, Task<PlaceImage>>(); private static readonly List<ulong> order = new List<ulong>(); private const int Kept = 8;
        /// <summary>Starts painting a room outside the main thread: the map asks for the ones she can enter, so the fight opens with it done.</summary>
        internal static Task<PlaceImage> Prepare(PlacePlan plan, bool tall = false)
        {
            lock (ready)
            {
                var key = Mix(Mix(plan.Seed, (ulong)(plan.Form + (int)plan.Place * 8 + (tall ? 1000 : 0) + (plan.Boss ? 500 : 0))), (ulong)((int)plan.Twist + (int)plan.Second * 16 + (int)plan.Weather * 256 + (int)plan.Landmark * 4096 + (int)plan.Hour * 131072)); if (ready.TryGetValue(key, out var t)) return t; t = Task.Run(() => PlacePainter.Paint(plan, tall ? 360 : 240)); ready[key] = t; order.Add(key);
                while (order.Count > Kept) { ready.Remove(order[0]); order.RemoveAt(0); } return t;
            }
        }
        /// <param name="tall">The whole screen, for the rooms that are not a fight (a fight hides everything under the hand).</param>
        public static void Ahead(PlacePlan plan, bool tall = false) { if (tall || !IsFirstCrypt(plan)) Prepare(plan, tall); }
    }
}
