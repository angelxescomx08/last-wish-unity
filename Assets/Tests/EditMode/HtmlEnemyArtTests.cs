using System.Collections.Generic;
using System.IO;
using System.Linq;
using LastWish.Presentation;
using NUnit.Framework;
namespace LastWish.Tests
{
    /// <summary>The enemies' sheets: designed one by one in Tools/VfxLab/enemies/&lt;id&gt;.html and redrawn frame by frame with
    /// PixelLab (docs/pixellab-workflow.md section 5, Tools/PixelLab/pixellab_enemy.py), which keeps the cells, the clips, the
    /// timing and the events of the page. For each one: the sheet the game picks, its cells and anchor, every clip the game
    /// expects with its timing, the strike events, the move map, every frame and halo cell inside its sheet, the additive halo,
    /// and that every action plays and the death finishes, headless. The Espectro has its own WraithArtTests.</summary>
    public sealed class HtmlEnemyArtTests
    {
        public sealed class Spec
        {
            public string Name, Id;
            public int CellW, CellH, AnchorX, AnchorY;
            public (string name, int frames, bool loop)[] Clips;
            public Dictionary<string, int[]> Strikes;
            public Dictionary<string, string> Moves;
            public string[] Terminal = new string[0];
            public bool Boss, Elite, Blades;
            public override string ToString() => Id;
        }

        public static IEnumerable<Spec> Specs()
        {
            yield return new Spec
            {
                Name = "Babosa Ácida", Id = "slime", CellW = 128, CellH = 96, AnchorX = 78, AnchorY = 93,
                Clips = new[] { ("idle", 24, true), ("attack", 11, false), ("spit", 10, false), ("cast", 12, false), ("hurt", 7, false), ("death", 17, false) },
                Strikes = new Dictionary<string, int[]> { ["attack"] = new[] { 5 }, ["spit"] = new[] { 5 } },
                Moves = new Dictionary<string, string> { ["slam"] = "attack", ["spit"] = "spit", ["corrode"] = "cast", ["vengeance"] = "cast" },
            };
            yield return new Spec
            {
                Name = "Gusano de Tumba", Id = "worm", CellW = 128, CellH = 96, AnchorX = 80, AnchorY = 93,
                Clips = new[] { ("idle", 24, true), ("attack", 10, false), ("burrow", 12, false), ("cast", 12, false), ("hurt", 7, false), ("death", 17, false) },
                Strikes = new Dictionary<string, int[]> { ["attack"] = new[] { 4 } },
                Moves = new Dictionary<string, string> { ["bite"] = "attack", ["burrow"] = "burrow", ["bile"] = "cast", ["vengeance"] = "cast" },
            };
            yield return new Spec
            {
                Name = "Ojo Vigilante", Id = "eye", CellW = 144, CellH = 96, AnchorX = 102, AnchorY = 93,
                Clips = new[] { ("idle", 24, true), ("attack", 10, false), ("cast", 12, false), ("hurt", 7, false), ("death", 17, false) },
                Strikes = new Dictionary<string, int[]> { ["attack"] = new[] { 4 } },
                Moves = new Dictionary<string, string> { ["beam"] = "attack", ["stare"] = "cast", ["dread"] = "cast", ["vengeance"] = "cast" },
            };
            yield return new Spec
            {
                Name = "Cráneo Ígneo", Id = "skull", CellW = 128, CellH = 96, AnchorX = 86, AnchorY = 93,
                Clips = new[] { ("idle", 24, true), ("attack", 10, false), ("cast", 12, false), ("hurt", 7, false), ("death", 17, false) },
                Strikes = new Dictionary<string, int[]> { ["attack"] = new[] { 3 } },
                Moves = new Dictionary<string, string> { ["flame"] = "attack", ["stoke"] = "cast", ["vengeance"] = "cast" },
            };
            // drawn on the shared Tools/VfxLab/enemies/kit.js
            yield return new Spec
            {
                Name = "Murciélago Vampiro", Id = "bat", CellW = 152, CellH = 104, AnchorX = 94, AnchorY = 100,
                Clips = new[] { ("idle", 24, true), ("attack", 11, false), ("hurt", 7, false), ("cast", 10, false), ("death", 17, false) },
                Strikes = new Dictionary<string, int[]> { ["attack"] = new[] { 4, 6 } },
                Moves = new Dictionary<string, string> { ["bite"] = "attack", ["dive"] = "attack", ["screech"] = "cast", ["vengeance"] = "cast" },
            };
            yield return new Spec
            {
                Name = "Seta Explosiva", Id = "bomb", CellW = 144, CellH = 100, AnchorX = 84, AnchorY = 96,
                Clips = new[] { ("idle", 24, true), ("attack", 10, false), ("cast", 10, false), ("explode", 14, false), ("hurt", 7, false), ("death", 17, false) },
                Strikes = new Dictionary<string, int[]> { ["attack"] = new[] { 3 }, ["explode"] = new[] { 5 } },
                Moves = new Dictionary<string, string> { ["puff"] = "cast", ["swell"] = "cast", ["explode"] = "explode", ["vengeance"] = "cast" },
                Terminal = new[] { "explode" },
            };
            yield return new Spec
            {
                Name = "Gólem de Musgo", Id = "golem", CellW = 144, CellH = 104, AnchorX = 86, AnchorY = 100,
                Clips = new[] { ("idle", 24, true), ("attack", 10, false), ("cast", 12, false), ("hurt", 7, false), ("death", 17, false) },
                Strikes = new Dictionary<string, int[]> { ["attack"] = new[] { 4 } },
                Moves = new Dictionary<string, string> { ["punch"] = "attack", ["wall"] = "cast", ["harden"] = "cast", ["vengeance"] = "cast" },
            };
            yield return new Spec
            {
                Name = "Acólito de Ceniza", Id = "acolyte", CellW = 144, CellH = 104, AnchorX = 90, AnchorY = 100,
                Clips = new[] { ("idle", 24, true), ("attack", 10, false), ("cast", 12, false), ("hurt", 7, false), ("death", 17, false) },
                Strikes = new Dictionary<string, int[]> { ["attack"] = new[] { 4 } },
                Moves = new Dictionary<string, string> { ["censer"] = "attack", ["ember"] = "attack", ["bless"] = "cast", ["mend"] = "cast", ["penance"] = "cast", ["vengeance"] = "cast" },
            };
            yield return new Spec
            {
                Name = "Diablillo", Id = "imp", CellW = 144, CellH = 100, AnchorX = 90, AnchorY = 96,
                Clips = new[] { ("idle", 24, true), ("attack", 12, false), ("fireball", 12, false), ("cast", 12, false), ("hurt", 7, false), ("death", 17, false) },
                Strikes = new Dictionary<string, int[]> { ["attack"] = new[] { 3, 5, 7 }, ["fireball"] = new[] { 7 } },
                Moves = new Dictionary<string, string> { ["claws"] = "attack", ["fireball"] = "fireball", ["taunt"] = "cast", ["vengeance"] = "cast" },
            };
            yield return new Spec
            {
                Name = "Mímico", Id = "mimic", CellW = 144, CellH = 100, AnchorX = 84, AnchorY = 96,
                Clips = new[] { ("idle", 24, true), ("attack", 10, false), ("lick", 12, false), ("cast", 12, false), ("hurt", 7, false), ("death", 17, false) },
                Strikes = new Dictionary<string, int[]> { ["attack"] = new[] { 4 }, ["lick"] = new[] { 3, 5, 7 } },
                Moves = new Dictionary<string, string> { ["chomp"] = "attack", ["lick"] = "lick", ["feign"] = "cast", ["vengeance"] = "cast" },
            };
            // the original elites and bosses
            yield return new Spec
            {
                Name = "El Verdugo", Id = "executioner", CellW = 184, CellH = 124, AnchorX = 112, AnchorY = 120, Boss = true, Elite = true,
                Clips = new[] { ("idle", 24, true), ("attack", 10, false), ("behead", 12, false), ("sharpen", 12, false), ("cast", 12, false), ("hurt", 7, false), ("death", 17, false) },
                Strikes = new Dictionary<string, int[]> { ["attack"] = new[] { 4 }, ["behead"] = new[] { 5 } },
                Moves = new Dictionary<string, string> { ["chop"] = "attack", ["behead"] = "behead", ["sharpen"] = "sharpen", ["sentence"] = "cast", ["bloodlust"] = "cast", ["vengeance"] = "cast" },
            };
            yield return new Spec
            {
                Name = "Bruja del Pantano", Id = "hag", CellW = 184, CellH = 124, AnchorX = 118, AnchorY = 120, Boss = true, Elite = true,
                Clips = new[] { ("idle", 24, true), ("attack", 10, false), ("voodoo", 12, false), ("brew", 12, false), ("cast", 12, false), ("hurt", 7, false), ("death", 17, false) },
                Strikes = new Dictionary<string, int[]> { ["attack"] = new[] { 4 }, ["voodoo"] = new[] { 2, 4, 6 } },
                Moves = new Dictionary<string, string> { ["bolt"] = "attack", ["voodoo"] = "voodoo", ["cauldron"] = "brew", ["potion"] = "brew", ["hex"] = "cast", ["vengeance"] = "cast" },
            };
            yield return new Spec
            {
                Name = "Gárgola", Id = "gargoyle", CellW = 192, CellH = 124, AnchorX = 120, AnchorY = 120, Boss = true, Elite = true,
                Clips = new[] { ("idle", 24, true), ("attack", 10, false), ("dive", 20, false), ("petrify", 13, false), ("cast", 12, false), ("hurt", 7, false), ("death", 17, false) },
                Strikes = new Dictionary<string, int[]> { ["attack"] = new[] { 3 }, ["dive"] = new[] { 6, 9, 12 } },
                Moves = new Dictionary<string, string> { ["rend"] = "attack", ["dive"] = "dive", ["petrify"] = "petrify", ["awaken"] = "cast", ["vengeance"] = "cast" },
            };
            yield return new Spec
            {
                Name = "Minotauro", Id = "minotaur", CellW = 192, CellH = 124, AnchorX = 120, AnchorY = 120, Boss = true, Elite = true,
                Clips = new[] { ("idle", 24, true), ("attack", 10, false), ("charge", 14, false), ("paw", 10, false), ("cast", 12, false), ("hurt", 7, false), ("death", 17, false) },
                Strikes = new Dictionary<string, int[]> { ["attack"] = new[] { 5 }, ["charge"] = new[] { 6 } },
                Moves = new Dictionary<string, string> { ["stomp"] = "attack", ["charge"] = "charge", ["paw"] = "paw", ["rage"] = "cast", ["vengeance"] = "cast" },
            };
            yield return new Spec
            {
                Name = "Escorpión Rey", Id = "scorpion", CellW = 208, CellH = 124, AnchorX = 126, AnchorY = 120, Boss = true, Elite = true,
                Clips = new[] { ("idle", 24, true), ("attack", 10, false), ("sting", 10, false), ("spray", 10, false), ("cast", 12, false), ("hurt", 7, false), ("death", 17, false) },
                Strikes = new Dictionary<string, int[]> { ["attack"] = new[] { 3, 5 }, ["sting"] = new[] { 4 }, ["spray"] = new[] { 5 } },
                Moves = new Dictionary<string, string> { ["pinch"] = "attack", ["sting"] = "sting", ["toxin"] = "spray", ["shell"] = "cast", ["frenzy"] = "cast", ["vengeance"] = "cast" },
            };
            yield return new Spec
            {
                Name = "Reina Micélida", Id = "mycelid", CellW = 208, CellH = 124, AnchorX = 128, AnchorY = 120, Boss = true,
                Clips = new[] { ("idle", 24, true), ("attack", 10, false), ("spores", 12, false), ("cast", 12, false), ("hurt", 7, false), ("death", 17, false) },
                Strikes = new Dictionary<string, int[]> { ["attack"] = new[] { 3 }, ["spores"] = new[] { 6 } },
                Moves = new Dictionary<string, string> { ["roots"] = "attack", ["spores"] = "spores", ["bloom"] = "spores", ["mold"] = "cast" },
            };
            yield return new Spec
            {
                Name = "La Tejedora", Id = "weaver", CellW = 224, CellH = 124, AnchorX = 138, AnchorY = 120, Boss = true,
                Clips = new[] { ("idle", 24, true), ("attack", 10, false), ("feast", 12, false), ("web", 12, false), ("cast", 12, false), ("hurt", 7, false), ("death", 17, false) },
                Strikes = new Dictionary<string, int[]> { ["attack"] = new[] { 3 }, ["feast"] = new[] { 3, 5, 7 }, ["web"] = new[] { 5 } },
                Moves = new Dictionary<string, string> { ["fang"] = "attack", ["feast"] = "feast", ["web"] = "web", ["brood"] = "web", ["cocoon"] = "cast" },
            };
            yield return new Spec
            {
                Name = "Caballero Hueco", Id = "knight", CellW = 208, CellH = 124, AnchorX = 126, AnchorY = 120, Boss = true, Blades = true,
                Clips = new[] { ("idle", 24, true), ("attack", 10, false), ("double", 10, false), ("command", 12, false), ("cast", 12, false), ("hurt", 7, false), ("death", 17, false) },
                Strikes = new Dictionary<string, int[]> { ["attack"] = new[] { 4 }, ["double"] = new[] { 3, 6 }, ["command"] = new[] { 4 } },
                Moves = new Dictionary<string, string> { ["execute"] = "attack", ["double"] = "double", ["blade_dance"] = "command", ["summon"] = "cast", ["fury"] = "cast" },
            };
            // the floor-1 expansion, redrawn on the kit (their spawn, split and boss/elite keys kept)
            yield return new Spec
            {
                Name = "Madre Larva", Id = "broodmother", CellW = 160, CellH = 108, AnchorX = 96, AnchorY = 104,
                Clips = new[] { ("idle", 24, true), ("attack", 10, false), ("lay", 12, false), ("cast", 12, false), ("hurt", 7, false), ("death", 17, false) },
                Strikes = new Dictionary<string, int[]> { ["attack"] = new[] { 4 }, ["lay"] = new[] { 6 } },
                Moves = new Dictionary<string, string> { ["spit"] = "attack", ["lay"] = "lay", ["feed"] = "cast", ["vengeance"] = "cast" },
            };
            yield return new Spec
            {
                Name = "Erizo de Hueso", Id = "bonehog", CellW = 144, CellH = 108, AnchorX = 86, AnchorY = 104,
                Clips = new[] { ("idle", 24, true), ("attack", 10, false), ("quills", 10, false), ("cast", 12, false), ("hurt", 7, false), ("death", 17, false) },
                Strikes = new Dictionary<string, int[]> { ["attack"] = new[] { 4 }, ["quills"] = new[] { 3, 5, 7 } },
                Moves = new Dictionary<string, string> { ["roll"] = "attack", ["quills"] = "quills", ["bristle"] = "cast", ["vengeance"] = "cast" },
            };
            yield return new Spec
            {
                Name = "Sapo Glotón", Id = "toad", CellW = 160, CellH = 108, AnchorX = 98, AnchorY = 104,
                Clips = new[] { ("idle", 24, true), ("attack", 10, false), ("tongue", 10, false), ("swallow", 12, false), ("cast", 12, false), ("hurt", 7, false), ("death", 17, false) },
                Strikes = new Dictionary<string, int[]> { ["attack"] = new[] { 4 }, ["tongue"] = new[] { 4 } },
                Moves = new Dictionary<string, string> { ["belly"] = "attack", ["tongue"] = "tongue", ["swallow"] = "swallow", ["vengeance"] = "cast" },
            };
            yield return new Spec
            {
                Name = "Cuervo Carroñero", Id = "crow", CellW = 144, CellH = 108, AnchorX = 84, AnchorY = 104,
                Clips = new[] { ("idle", 24, true), ("attack", 11, false), ("gouge", 10, false), ("cast", 12, false), ("hurt", 7, false), ("death", 17, false) },
                Strikes = new Dictionary<string, int[]> { ["attack"] = new[] { 4, 6 }, ["gouge"] = new[] { 5 } },
                Moves = new Dictionary<string, string> { ["peck"] = "attack", ["gouge"] = "gouge", ["caw"] = "cast", ["vengeance"] = "cast" },
            };
            yield return new Spec
            {
                Name = "Rata de Cripta", Id = "rat", CellW = 128, CellH = 100, AnchorX = 72, AnchorY = 96,
                Clips = new[] { ("idle", 24, true), ("attack", 10, false), ("cast", 12, false), ("hurt", 7, false), ("death", 17, false), ("spawn", 10, false) },
                Strikes = new Dictionary<string, int[]> { ["attack"] = new[] { 4 } },
                Moves = new Dictionary<string, string> { ["pack_bite"] = "attack", ["squeak"] = "cast", ["vengeance"] = "cast" },
            };
            yield return new Spec
            {
                Name = "Escarabajo Acorazado", Id = "beetle", CellW = 144, CellH = 108, AnchorX = 84, AnchorY = 104,
                Clips = new[] { ("idle", 24, true), ("attack", 10, false), ("ram", 12, false), ("cast", 12, false), ("hurt", 7, false), ("death", 17, false) },
                Strikes = new Dictionary<string, int[]> { ["attack"] = new[] { 4 }, ["ram"] = new[] { 6 } },
                Moves = new Dictionary<string, string> { ["horn"] = "attack", ["ram"] = "ram", ["curl"] = "cast", ["vengeance"] = "cast" },
            };
            yield return new Spec
            {
                Name = "Cieno Mayor", Id = "ooze", CellW = 160, CellH = 108, AnchorX = 98, AnchorY = 104,
                Clips = new[] { ("idle", 24, true), ("attack", 10, false), ("cast", 12, false), ("split", 14, false), ("hurt", 7, false), ("death", 17, false) },
                Strikes = new Dictionary<string, int[]> { ["attack"] = new[] { 4 }, ["split"] = new[] { 7 } },
                Moves = new Dictionary<string, string> { ["engulf"] = "attack", ["sticky"] = "attack", ["gel"] = "cast", ["split"] = "split", ["vengeance"] = "cast" },
                Terminal = new[] { "split" },
            };
            yield return new Spec
            {
                Name = "Larva", Id = "larva", CellW = 128, CellH = 100, AnchorX = 74, AnchorY = 96,
                Clips = new[] { ("idle", 24, true), ("attack", 10, false), ("cast", 12, false), ("hurt", 7, false), ("death", 17, false), ("spawn", 10, false) },
                Strikes = new Dictionary<string, int[]> { ["attack"] = new[] { 4 } },
                Moves = new Dictionary<string, string> { ["gnaw"] = "attack", ["harden"] = "cast", ["molt"] = "cast", ["vengeance"] = "cast" },
            };
            yield return new Spec
            {
                Name = "Cieno Menor", Id = "ooze_small", CellW = 128, CellH = 100, AnchorX = 76, AnchorY = 96,
                Clips = new[] { ("idle", 24, true), ("attack", 10, false), ("cast", 12, false), ("hurt", 7, false), ("death", 17, false), ("spawn", 10, false) },
                Strikes = new Dictionary<string, int[]> { ["attack"] = new[] { 4 } },
                Moves = new Dictionary<string, string> { ["nibble"] = "attack", ["glob"] = "attack", ["vengeance"] = "cast" },
            };
            yield return new Spec
            {
                Name = "Víbora", Id = "viper", CellW = 128, CellH = 100, AnchorX = 76, AnchorY = 96,
                Clips = new[] { ("idle", 24, true), ("attack", 10, false), ("cast", 12, false), ("hurt", 7, false), ("death", 17, false), ("spawn", 10, false) },
                Strikes = new Dictionary<string, int[]> { ["attack"] = new[] { 4 } },
                Moves = new Dictionary<string, string> { ["venom_fang"] = "attack", ["lurk"] = "cast", ["vengeance"] = "cast" },
            };
            yield return new Spec
            {
                Name = "Rey Rata", Id = "ratking", CellW = 208, CellH = 120, AnchorX = 124, AnchorY = 116, Boss = true, Elite = true,
                Clips = new[] { ("idle", 24, true), ("attack", 10, false), ("tail", 12, false), ("call", 12, false), ("cast", 12, false), ("hurt", 7, false), ("death", 17, false) },
                Strikes = new Dictionary<string, int[]> { ["attack"] = new[] { 4 }, ["tail"] = new[] { 4, 6, 8 }, ["call"] = new[] { 6 } },
                Moves = new Dictionary<string, string> { ["royal_bite"] = "attack", ["tail_whip"] = "tail", ["call_swarm"] = "call", ["plague_fury"] = "call", ["court_feast"] = "cast", ["rally"] = "cast", ["vengeance"] = "cast" },
            };
            yield return new Spec
            {
                Name = "Coloso de la Forja", Id = "colossus", CellW = 208, CellH = 120, AnchorX = 120, AnchorY = 116, Boss = true, Elite = true,
                Clips = new[] { ("idle", 24, true), ("attack", 10, false), ("hammer", 14, false), ("stoke", 12, false), ("stun", 12, false), ("cast", 12, false), ("hurt", 7, false), ("death", 17, false) },
                Strikes = new Dictionary<string, int[]> { ["attack"] = new[] { 4 }, ["hammer"] = new[] { 8 } },
                Moves = new Dictionary<string, string> { ["iron_step"] = "attack", ["pile_driver"] = "hammer", ["stoke"] = "stoke", ["overheat"] = "stoke", ["stunned"] = "stun", ["vengeance"] = "cast" },
            };
            yield return new Spec
            {
                Name = "Duelista Espectral", Id = "duelist", CellW = 208, CellH = 120, AnchorX = 128, AnchorY = 116, Boss = true, Elite = true,
                Clips = new[] { ("idle", 24, true), ("attack", 10, false), ("flurry", 10, false), ("fleche", 12, false), ("cast", 12, false), ("hurt", 7, false), ("death", 17, false) },
                Strikes = new Dictionary<string, int[]> { ["attack"] = new[] { 4 }, ["flurry"] = new[] { 3, 6 }, ["fleche"] = new[] { 6 } },
                Moves = new Dictionary<string, string> { ["lunge"] = "attack", ["feint"] = "flurry", ["fleche"] = "fleche", ["en_garde"] = "cast", ["second_wind"] = "cast", ["vengeance"] = "cast" },
            };
            yield return new Spec
            {
                Name = "El Gran Inquisidor", Id = "inquisitor", CellW = 224, CellH = 124, AnchorX = 132, AnchorY = 120, Boss = true,
                Clips = new[] { ("idle", 24, true), ("attack", 12, false), ("judgment", 12, false), ("pyre", 14, false), ("confiscate", 12, false), ("cast", 12, false), ("hurt", 7, false), ("death", 17, false) },
                Strikes = new Dictionary<string, int[]> { ["attack"] = new[] { 3, 5, 7 }, ["judgment"] = new[] { 7 }, ["pyre"] = new[] { 8 } },
                Moves = new Dictionary<string, string> { ["sentence"] = "attack", ["verdict"] = "attack", ["judgment"] = "judgment", ["pyre"] = "pyre", ["confiscate"] = "confiscate", ["edict"] = "cast", ["penance"] = "cast", ["expiation"] = "cast", ["auto_de_fe"] = "cast", ["vengeance"] = "cast" },
            };
            yield return new Spec
            {
                Name = "La Sierpe Mudapiel", Id = "serpent", CellW = 224, CellH = 124, AnchorX = 132, AnchorY = 120, Boss = true,
                Clips = new[] { ("idle", 24, true), ("attack", 10, false), ("tail", 12, false), ("constrict", 12, false), ("molt", 14, false), ("cast", 12, false), ("hurt", 7, false), ("death", 17, false) },
                Strikes = new Dictionary<string, int[]> { ["attack"] = new[] { 4 }, ["tail"] = new[] { 4, 6, 8 }, ["constrict"] = new[] { 6 } },
                Moves = new Dictionary<string, string> { ["fangs"] = "attack", ["death_bite"] = "attack", ["tail"] = "tail", ["constrict"] = "constrict", ["molt"] = "molt", ["new_skin"] = "molt", ["brood"] = "cast", ["brood_frenzy"] = "cast", ["hiss"] = "cast", ["vengeance"] = "cast" },
            };
            yield return new Spec
            {
                Name = "El Sepulturero", Id = "gravedigger", CellW = 192, CellH = 124, AnchorX = 116, AnchorY = 120, Boss = true,
                Clips = new[] { ("idle", 24, true), ("attack", 10, false), ("requiem", 10, false), ("dig", 12, false), ("cast", 12, false), ("stun", 12, false), ("hurt", 7, false), ("death", 17, false) },
                Strikes = new Dictionary<string, int[]> { ["attack"] = new[] { 4 }, ["requiem"] = new[] { 3, 6 } },
                Moves = new Dictionary<string, string> { ["shovel"] = "attack", ["shovel_heavy"] = "attack", ["slab"] = "attack", ["requiem"] = "requiem", ["dig_in"] = "dig", ["dig_grave"] = "dig", ["exhume"] = "dig", ["grief"] = "cast", ["stunned"] = "stun", ["vengeance"] = "cast" },
            };
            yield return new Spec
            {
                Name = "La Plañidera", Id = "mourner", CellW = 192, CellH = 124, AnchorX = 116, AnchorY = 120, Boss = true,
                Clips = new[] { ("idle", 24, true), ("attack", 10, false), ("wail", 12, false), ("last", 13, false), ("cast", 12, false), ("hurt", 7, false), ("death", 17, false), ("spawn", 12, false) },
                Strikes = new Dictionary<string, int[]> { ["attack"] = new[] { 3, 6 }, ["wail"] = new[] { 4, 7 }, ["last"] = new[] { 7 } },
                Moves = new Dictionary<string, string> { ["requiem"] = "attack", ["banshee"] = "attack", ["wail"] = "wail", ["last_wail"] = "last", ["lament"] = "cast", ["curse"] = "cast", ["soul_drain"] = "cast", ["vengeance"] = "cast" },
            };
            // the floor-2 enemies, redrawn on the kit (their spawn and boss/elite keys kept)
            yield return new Spec
            {
                Name = "Esquirla de Espejo", Id = "shard", CellW = 128, CellH = 100, AnchorX = 84, AnchorY = 96,
                Clips = new[] { ("idle", 24, true), ("attack", 10, false), ("cast", 12, false), ("hurt", 7, false), ("death", 17, false), ("spawn", 10, false) },
                Strikes = new Dictionary<string, int[]> { ["attack"] = new[] { 4 } },
                Moves = new Dictionary<string, string> { ["cutting_glint"] = "attack", ["refract"] = "cast", ["vengeance"] = "cast" },
            };
            yield return new Spec
            {
                Name = "Ilusión", Id = "illusion", CellW = 128, CellH = 100, AnchorX = 84, AnchorY = 96,
                Clips = new[] { ("idle", 24, true), ("attack", 10, false), ("cast", 12, false), ("hurt", 7, false), ("death", 17, false), ("spawn", 10, false) },
                Strikes = new Dictionary<string, int[]> { ["attack"] = new[] { 4 } },
                Moves = new Dictionary<string, string> { ["phantom_strike"] = "attack", ["blink"] = "cast", ["vengeance"] = "cast" },
            };
            yield return new Spec
            {
                Name = "Esqueleto Alzado", Id = "skeleton", CellW = 128, CellH = 100, AnchorX = 84, AnchorY = 96,
                Clips = new[] { ("idle", 24, true), ("attack", 10, false), ("bash", 10, false), ("cast", 12, false), ("hurt", 7, false), ("death", 17, false), ("spawn", 10, false) },
                Strikes = new Dictionary<string, int[]> { ["attack"] = new[] { 4 }, ["bash"] = new[] { 4 } },
                Moves = new Dictionary<string, string> { ["rusty_slash"] = "attack", ["shield_bash"] = "bash", ["vengeance"] = "cast" },
            };
            yield return new Spec
            {
                Name = "Fanático del Abismo", Id = "zealot", CellW = 144, CellH = 108, AnchorX = 92, AnchorY = 104,
                Clips = new[] { ("idle", 24, true), ("attack", 10, false), ("slash", 11, false), ("cast", 12, false), ("hurt", 7, false), ("death", 17, false), ("spawn", 10, false) },
                Strikes = new Dictionary<string, int[]> { ["attack"] = new[] { 4 }, ["slash"] = new[] { 3, 6 } },
                Moves = new Dictionary<string, string> { ["ritual_dagger"] = "attack", ["blood_slash"] = "slash", ["dark_rite"] = "cast", ["vengeance"] = "cast" },
            };
            yield return new Spec
            {
                Name = "Sanguijuela Gigante", Id = "leech", CellW = 160, CellH = 108, AnchorX = 112, AnchorY = 104,
                Clips = new[] { ("idle", 24, true), ("attack", 10, false), ("drain", 12, false), ("cast", 12, false), ("hurt", 7, false), ("death", 17, false) },
                Strikes = new Dictionary<string, int[]> { ["attack"] = new[] { 4 }, ["drain"] = new[] { 5 } },
                Moves = new Dictionary<string, string> { ["suction_cup"] = "attack", ["drain"] = "drain", ["clot"] = "cast", ["vengeance"] = "cast" },
            };
            yield return new Spec
            {
                Name = "Sombra Rencorosa", Id = "shade", CellW = 144, CellH = 108, AnchorX = 96, AnchorY = 104,
                Clips = new[] { ("idle", 24, true), ("attack", 10, false), ("rend", 11, false), ("cast", 12, false), ("hurt", 7, false), ("death", 17, false) },
                Strikes = new Dictionary<string, int[]> { ["attack"] = new[] { 4 }, ["rend"] = new[] { 3, 6 } },
                Moves = new Dictionary<string, string> { ["shadow_claw"] = "attack", ["rend"] = "rend", ["grudge_grow"] = "cast", ["vengeance"] = "cast" },
            };
            yield return new Spec
            {
                Name = "Centinela Rúnico", Id = "sentinel", CellW = 160, CellH = 116, AnchorX = 104, AnchorY = 112,
                Clips = new[] { ("idle", 24, true), ("attack", 10, false), ("burst", 11, false), ("cast", 12, false), ("hurt", 7, false), ("death", 17, false) },
                Strikes = new Dictionary<string, int[]> { ["attack"] = new[] { 4 }, ["burst"] = new[] { 4, 7 } },
                Moves = new Dictionary<string, string> { ["rune_maul"] = "attack", ["rune_burst"] = "burst", ["ward_rune"] = "cast", ["vengeance"] = "cast" },
            };
            yield return new Spec
            {
                Name = "Trol de Cloaca", Id = "troll", CellW = 160, CellH = 116, AnchorX = 104, AnchorY = 112,
                Clips = new[] { ("idle", 24, true), ("attack", 11, false), ("claws", 11, false), ("cast", 12, false), ("hurt", 7, false), ("death", 17, false) },
                Strikes = new Dictionary<string, int[]> { ["attack"] = new[] { 5 }, ["claws"] = new[] { 3, 6 } },
                Moves = new Dictionary<string, string> { ["club"] = "attack", ["double_claw"] = "claws", ["lick_wounds"] = "cast", ["vengeance"] = "cast" },
            };
            yield return new Spec
            {
                Name = "Ilusionista", Id = "illusionist", CellW = 144, CellH = 108, AnchorX = 94, AnchorY = 104,
                Clips = new[] { ("idle", 24, true), ("attack", 10, false), ("flash", 10, false), ("split", 11, false), ("cast", 12, false), ("hurt", 7, false), ("death", 17, false) },
                Strikes = new Dictionary<string, int[]> { ["attack"] = new[] { 4 }, ["flash"] = new[] { 4 }, ["split"] = new[] { 6 } },
                Moves = new Dictionary<string, string> { ["prism_ray"] = "attack", ["blinding_flash"] = "flash", ["mirror_split"] = "split", ["hypnotic_glow"] = "cast", ["vengeance"] = "cast" },
            };
            yield return new Spec
            {
                Name = "Paladín Caído", Id = "paladin", CellW = 208, CellH = 120, AnchorX = 142, AnchorY = 116, Boss = true, Elite = true,
                Clips = new[] { ("idle", 24, true), ("attack", 11, false), ("condemn", 11, false), ("fury", 12, false), ("oath", 12, false), ("cast", 12, false), ("hurt", 7, false), ("death", 17, false) },
                Strikes = new Dictionary<string, int[]> { ["attack"] = new[] { 5 }, ["condemn"] = new[] { 3, 6 }, ["fury"] = new[] { 3, 6, 9 } },
                Moves = new Dictionary<string, string> { ["judgment_hammer"] = "attack", ["condemn"] = "condemn", ["unholy_fury"] = "fury", ["oath_broken"] = "oath", ["shield_of_faith"] = "cast", ["profane_roar"] = "cast", ["vengeance"] = "cast" },
            };
            yield return new Spec
            {
                Name = "Condesa Carmesí", Id = "countess", CellW = 208, CellH = 120, AnchorX = 142, AnchorY = 116, Boss = true, Elite = true,
                Clips = new[] { ("idle", 24, true), ("attack", 10, false), ("cuts", 11, false), ("bite", 11, false), ("hunger", 12, false), ("cast", 12, false), ("hurt", 7, false), ("death", 17, false) },
                Strikes = new Dictionary<string, int[]> { ["attack"] = new[] { 4 }, ["cuts"] = new[] { 3, 6 }, ["bite"] = new[] { 5 } },
                Moves = new Dictionary<string, string> { ["crimson_kiss"] = "attack", ["bleeding_cut"] = "cuts", ["crimson_bite"] = "bite", ["eternal_hunger"] = "hunger", ["call_colony"] = "hunger", ["mist_veil"] = "cast", ["vengeance"] = "cast" },
            };
            yield return new Spec
            {
                Name = "Sumo Sacerdote del Abismo", Id = "highpriest", CellW = 208, CellH = 120, AnchorX = 142, AnchorY = 116, Boss = true, Elite = true,
                Clips = new[] { ("idle", 24, true), ("attack", 10, false), ("flames", 11, false), ("call", 11, false), ("offering", 12, false), ("cast", 12, false), ("hurt", 7, false), ("death", 17, false) },
                Strikes = new Dictionary<string, int[]> { ["attack"] = new[] { 4 }, ["flames"] = new[] { 4, 7 }, ["call"] = new[] { 6 }, ["offering"] = new[] { 7 } },
                Moves = new Dictionary<string, string> { ["ceremonial_dagger"] = "attack", ["abyss_punish"] = "attack", ["abyss_flames"] = "flames", ["abyss_call"] = "call", ["dark_offering"] = "offering", ["abyss_blessing"] = "cast", ["ascension"] = "cast", ["vengeance"] = "cast" },
            };
            yield return new Spec
            {
                Name = "El Nigromante", Id = "necromancer", CellW = 224, CellH = 124, AnchorX = 150, AnchorY = 120, Boss = true,
                Clips = new[] { ("idle", 24, true), ("attack", 10, false), ("harvest", 12, false), ("raise", 12, false), ("dance", 12, false), ("cast", 12, false), ("hurt", 7, false), ("death", 17, false) },
                Strikes = new Dictionary<string, int[]> { ["attack"] = new[] { 4 }, ["harvest"] = new[] { 7 }, ["raise"] = new[] { 6 } },
                Moves = new Dictionary<string, string> { ["necrotic_touch"] = "attack", ["soul_harvest"] = "harvest", ["raise_bones"] = "raise", ["danse_macabre"] = "dance", ["bone_wall"] = "cast", ["bone_order"] = "cast", ["vengeance"] = "cast" },
            };
            yield return new Spec
            {
                Name = "La Hidra de la Cisterna", Id = "hydra", CellW = 240, CellH = 124, AnchorX = 160, AnchorY = 120, Boss = true,
                Clips = new[] { ("idle", 24, true), ("attack", 12, false), ("breath", 12, false), ("submerge", 12, false), ("grow", 12, false), ("cast", 12, false), ("hurt", 7, false), ("death", 17, false) },
                Strikes = new Dictionary<string, int[]> { ["attack"] = new[] { 3, 5, 7 }, ["breath"] = new[] { 6 } },
                Moves = new Dictionary<string, string> { ["many_bites"] = "attack", ["acid_breath"] = "breath", ["submerge"] = "submerge", ["new_heads"] = "grow", ["hydra_fury"] = "grow", ["vengeance"] = "cast" },
            };
            yield return new Spec
            {
                Name = "La Reina de los Espejos", Id = "mirrorqueen", CellW = 224, CellH = 124, AnchorX = 150, AnchorY = 120, Boss = true,
                Clips = new[] { ("idle", 24, true), ("attack", 10, false), ("ray", 12, false), ("shatter", 12, false), ("mirror", 12, false), ("cast", 12, false), ("hurt", 7, false), ("death", 17, false) },
                Strikes = new Dictionary<string, int[]> { ["attack"] = new[] { 3, 6 }, ["ray"] = new[] { 7 }, ["shatter"] = new[] { 6 } },
                Moves = new Dictionary<string, string> { ["prism_cut"] = "attack", ["mirror_ray"] = "ray", ["shatter"] = "shatter", ["cursed_mirror"] = "mirror", ["prism_glow"] = "cast", ["thousand_reflections"] = "cast", ["vengeance"] = "cast" },
            };
            // the floor-3 enemies, redrawn on the kit (their spawn and boss/elite keys kept)
            yield return new Spec
            {
                Name = "Abanderado Helado", Id = "bannerman", CellW = 144, CellH = 112, AnchorX = 96, AnchorY = 108,
                Clips = new[] { ("idle", 24, true), ("attack", 10, false), ("charge", 11, false), ("cast", 12, false), ("hurt", 7, false), ("death", 17, false) },
                Strikes = new Dictionary<string, int[]> { ["attack"] = new[] { 4 }, ["charge"] = new[] { 3, 6 } },
                Moves = new Dictionary<string, string> { ["pole_strike"] = "attack", ["banner_charge"] = "charge", ["raise_banner"] = "cast", ["vengeance"] = "cast" },
            };
            yield return new Spec
            {
                Name = "Bárbaro de la Ventisca", Id = "barbarian", CellW = 160, CellH = 116, AnchorX = 102, AnchorY = 112,
                Clips = new[] { ("idle", 24, true), ("attack", 10, false), ("whirl", 12, false), ("cast", 12, false), ("hurt", 7, false), ("death", 17, false) },
                Strikes = new Dictionary<string, int[]> { ["attack"] = new[] { 5 }, ["whirl"] = new[] { 3, 6, 9 } },
                Moves = new Dictionary<string, string> { ["axe_chop"] = "attack", ["whirlwind"] = "whirl", ["war_cry"] = "cast", ["vengeance"] = "cast" },
            };
            yield return new Spec
            {
                Name = "Arcanista del Vacío", Id = "voidmage", CellW = 144, CellH = 108, AnchorX = 94, AnchorY = 104,
                Clips = new[] { ("idle", 24, true), ("attack", 10, false), ("drain", 11, false), ("cast", 12, false), ("hurt", 7, false), ("death", 17, false) },
                Strikes = new Dictionary<string, int[]> { ["attack"] = new[] { 5 }, ["drain"] = new[] { 5 } },
                Moves = new Dictionary<string, string> { ["void_orb"] = "attack", ["mana_drain"] = "drain", ["arcane_barrier"] = "cast", ["vengeance"] = "cast" },
            };
            yield return new Spec
            {
                Name = "Cazador Glacial", Id = "frosthunter", CellW = 144, CellH = 108, AnchorX = 98, AnchorY = 104,
                Clips = new[] { ("idle", 24, true), ("attack", 11, false), ("volley", 12, false), ("cast", 12, false), ("hurt", 7, false), ("death", 17, false) },
                Strikes = new Dictionary<string, int[]> { ["attack"] = new[] { 5 }, ["volley"] = new[] { 3, 6, 9 } },
                Moves = new Dictionary<string, string> { ["ice_javelin"] = "attack", ["bolt_volley"] = "volley", ["snow_stalk"] = "cast", ["vengeance"] = "cast" },
            };
            yield return new Spec
            {
                Name = "Ánima Helada", Id = "frostwisp", CellW = 128, CellH = 100, AnchorX = 82, AnchorY = 96,
                Clips = new[] { ("idle", 24, true), ("attack", 10, false), ("icicles", 11, false), ("cast", 12, false), ("hurt", 7, false), ("death", 17, false) },
                Strikes = new Dictionary<string, int[]> { ["attack"] = new[] { 4 }, ["icicles"] = new[] { 3, 6 } },
                Moves = new Dictionary<string, string> { ["chill_touch"] = "attack", ["icicles"] = "icicles", ["frost_veil"] = "cast", ["vengeance"] = "cast" },
            };
            yield return new Spec
            {
                Name = "Ensamblador", Id = "tinkerer", CellW = 144, CellH = 104, AnchorX = 92, AnchorY = 100,
                Clips = new[] { ("idle", 24, true), ("attack", 10, false), ("spark", 10, false), ("build", 12, false), ("cast", 12, false), ("hurt", 7, false), ("death", 17, false) },
                Strikes = new Dictionary<string, int[]> { ["attack"] = new[] { 4 }, ["spark"] = new[] { 5 }, ["build"] = new[] { 7 } },
                Moves = new Dictionary<string, string> { ["wrench"] = "attack", ["spark"] = "spark", ["assemble"] = "build", ["tune_up"] = "cast", ["vengeance"] = "cast" },
            };
            yield return new Spec
            {
                Name = "Autómata de Cuerda", Id = "automaton", CellW = 128, CellH = 100, AnchorX = 80, AnchorY = 96,
                Clips = new[] { ("idle", 24, true), ("attack", 10, false), ("cast", 12, false), ("hurt", 7, false), ("death", 17, false), ("spawn", 10, false) },
                Strikes = new Dictionary<string, int[]> { ["attack"] = new[] { 4 } },
                Moves = new Dictionary<string, string> { ["bolt_shot"] = "attack", ["wind_up"] = "cast", ["vengeance"] = "cast" },
            };
            yield return new Spec
            {
                Name = "Escudero", Id = "squire", CellW = 128, CellH = 100, AnchorX = 84, AnchorY = 96,
                Clips = new[] { ("idle", 24, true), ("attack", 10, false), ("cast", 12, false), ("hurt", 7, false), ("death", 17, false), ("spawn", 10, false) },
                Strikes = new Dictionary<string, int[]> { ["attack"] = new[] { 4 } },
                Moves = new Dictionary<string, string> { ["spear_thrust"] = "attack", ["shield_up"] = "cast", ["vengeance"] = "cast" },
            };
            yield return new Spec
            {
                Name = "Filacteria", Id = "phylactery", CellW = 128, CellH = 100, AnchorX = 80, AnchorY = 96,
                Clips = new[] { ("idle", 24, true), ("attack", 10, false), ("beat", 11, false), ("cast", 12, false), ("hurt", 7, false), ("death", 17, false), ("spawn", 10, false) },
                Strikes = new Dictionary<string, int[]> { ["attack"] = new[] { 5 } },
                Moves = new Dictionary<string, string> { ["cold_pulse"] = "cast", ["life_beat"] = "beat", ["vengeance"] = "attack" },
            };
            yield return new Spec
            {
                Name = "Comandante de la Ciudadela", Id = "commander", CellW = 208, CellH = 120, AnchorX = 132, AnchorY = 116, Boss = true, Elite = true,
                Clips = new[] { ("idle", 24, true), ("attack", 11, false), ("lance", 12, false), ("call", 12, false), ("bugle", 12, false), ("cast", 12, false), ("hurt", 7, false), ("death", 17, false) },
                Strikes = new Dictionary<string, int[]> { ["attack"] = new[] { 5 }, ["lance"] = new[] { 6 } },
                Moves = new Dictionary<string, string> { ["command_thrust"] = "attack", ["piercing_lance"] = "lance", ["call_guard"] = "call", ["last_charge"] = "call", ["bugle_call"] = "bugle", ["close_ranks"] = "cast", ["vengeance"] = "cast" },
            };
            yield return new Spec
            {
                Name = "Wendigo", Id = "wendigo", CellW = 208, CellH = 124, AnchorX = 126, AnchorY = 120, Boss = true, Elite = true,
                Clips = new[] { ("idle", 24, true), ("attack", 11, false), ("claws", 12, false), ("howl", 12, false), ("hunger", 12, false), ("cast", 12, false), ("hurt", 7, false), ("death", 17, false) },
                Strikes = new Dictionary<string, int[]> { ["attack"] = new[] { 5 }, ["claws"] = new[] { 3, 6 } },
                Moves = new Dictionary<string, string> { ["devour_flesh"] = "attack", ["twin_claws"] = "claws", ["frozen_howl"] = "howl", ["endless_hunger"] = "hunger", ["vengeance"] = "cast" },
            };
            yield return new Spec
            {
                Name = "Cronomante", Id = "chronomancer", CellW = 208, CellH = 120, AnchorX = 142, AnchorY = 116, Boss = true, Elite = true,
                Clips = new[] { ("idle", 24, true), ("attack", 11, false), ("paradox", 12, false), ("future", 12, false), ("rewind", 12, false), ("cast", 12, false), ("hurt", 7, false), ("death", 17, false) },
                Strikes = new Dictionary<string, int[]> { ["attack"] = new[] { 5 }, ["paradox"] = new[] { 3, 6, 9 }, ["future"] = new[] { 7 } },
                Moves = new Dictionary<string, string> { ["slow_time"] = "attack", ["paradox"] = "paradox", ["future_strike"] = "future", ["rewind"] = "rewind", ["time_loop"] = "rewind", ["vengeance"] = "cast" },
            };
            yield return new Spec
            {
                Name = "El Rey Liche", Id = "lichking", CellW = 224, CellH = 128, AnchorX = 150, AnchorY = 124, Boss = true,
                Clips = new[] { ("idle", 24, true), ("attack", 11, false), ("blizzard", 12, false), ("touch", 11, false), ("rite", 12, false), ("cast", 12, false), ("hurt", 7, false), ("death", 17, false) },
                Strikes = new Dictionary<string, int[]> { ["attack"] = new[] { 6 }, ["blizzard"] = new[] { 4, 6, 8 }, ["touch"] = new[] { 5 } },
                Moves = new Dictionary<string, string> { ["frost_lance"] = "attack", ["blizzard"] = "blizzard", ["void_touch"] = "touch", ["phylactery_rite"] = "rite", ["lich_fury"] = "rite", ["ice_shroud"] = "cast", ["vengeance"] = "cast" },
            };
            yield return new Spec
            {
                Name = "El Relojero", Id = "clockmaker", CellW = 224, CellH = 128, AnchorX = 146, AnchorY = 124, Boss = true,
                Clips = new[] { ("idle", 24, true), ("attack", 12, false), ("chime", 14, false), ("stop", 12, false), ("build", 12, false), ("cast", 12, false), ("hurt", 7, false), ("death", 17, false) },
                Strikes = new Dictionary<string, int[]> { ["attack"] = new[] { 4, 7 }, ["chime"] = new[] { 3, 5, 7, 9, 11 }, ["build"] = new[] { 7 } },
                Moves = new Dictionary<string, string> { ["clock_hands"] = "attack", ["chime"] = "chime", ["stop_time"] = "stop", ["build_automata"] = "build", ["zero_hour"] = "build", ["oil_gears"] = "cast", ["vengeance"] = "cast" },
            };
            yield return new Spec
            {
                Name = "La Dragona de Escarcha", Id = "frostdragon", CellW = 240, CellH = 128, AnchorX = 146, AnchorY = 124, Boss = true,
                Clips = new[] { ("idle", 24, true), ("attack", 11, false), ("breath", 13, false), ("tail", 12, false), ("fury", 12, false), ("cast", 12, false), ("hurt", 7, false), ("death", 17, false) },
                Strikes = new Dictionary<string, int[]> { ["attack"] = new[] { 5 }, ["breath"] = new[] { 4, 6, 8 }, ["tail"] = new[] { 6 } },
                Moves = new Dictionary<string, string> { ["piercing_claw"] = "attack", ["frost_breath"] = "breath", ["glacier_tail"] = "tail", ["glacial_fury"] = "fury", ["fold_wings"] = "cast", ["vengeance"] = "cast" },
            };
        }

        private sealed class Recorder : IRenderBackend
        {
            public readonly List<(string tex, Blend blend, Rgba color)> Quads = new List<(string, Blend, Rgba)>();
            private int next = 1;
            public Tex WhiteTexture { get; } = new Tex(0, "white", 1, 1);
            public Tex LoadTexture(string key) { var (w, h) = Clips.PngSize(key); return new Tex(next++, key, w, h); }
            public Tex CreateTexture(string key, int width, int height, Rgba[] pixels, bool smooth = false) => new Tex(next++, key, width, height, smooth);
            public void BeginFrame() { }
            public void Quad(Tex tex, float u0, float v0, float u1, float v1, float x0, float y0, float x1, float y1, float x2, float y2, float x3, float y3, Rgba color, Blend blend)
                => Quads.Add((tex?.Key, blend, color));
            public void Triangle(float x0, float y0, float x1, float y1, float x2, float y2, Rgba color, Blend blend) { }
            public void TexTriangle(Tex tex, float x0, float y0, float u0, float v0, float x1, float y1, float u1, float v1, float x2, float y2, float u2, float v2, Rgba color, Blend blend) { }
            public Tex CreateTarget(string key, int width, int height) => new Tex(next++, key, width, height, false, true);
            public void ReleaseTarget(Tex target) { }
            public void BeginTarget(Tex target) { }
            public void EndTarget() { }
            public void SetClip(RectF? clip) { }
            public void EndFrame() { }
        }
        private static (Art art, Recorder render) Load()
        {
            var render = new Recorder(); var art = new Art(render, new FileAssets()); art.LoadCore();
            return (art, render);
        }

        [TestCaseSource(nameof(Specs))]
        public void TheEnemyUsesItsPixelLabSheet(Spec e)
        {
            var sheet = Load().art.SheetForEnemy(e.Name);
            Assert.That(sheet.Id, Is.EqualTo(e.Id));
            Assert.That(sheet.Meta["generator"] as string, Is.EqualTo($"Tools/PixelLab/pixellab_enemy.py (Tools/PixelLab/enemies/{e.Id}.json)"));
            Assert.That(Json.Str(Json.Obj(sheet.Meta["original"])["generator"]), Is.EqualTo($"Tools/VfxLab/enemies/{e.Id}.html"), "and remembers the page it was redrawn from");
            Assert.That((sheet.Texture.Key, sheet.HaloTexture?.Key), Is.EqualTo(($"Enemies/{e.Id}_new_sheet", $"Enemies/{e.Id}_new_halo")), "the redrawn sheet, not the original");
            Assert.That((sheet.CellW, sheet.CellH, sheet.Scale), Is.EqualTo((e.CellW, e.CellH, 2)), "native cells, drawn x2");
            Assert.That(sheet.Anchor, Is.EqualTo((e.AnchorX * 2, e.AnchorY * 2)), "the anchor is the shadow line under the figure");
            Assert.That(sheet.Top, Is.InRange(2, e.CellH * 2 - 40), "name and intent go above the figure");
            Assert.That(sheet.IdleBox.w > 20 && sheet.IdleBox.h >= 16, Is.True, "the portrait holds the whole figure (the Larva and the Cieno Menor are 20 px tall)");
            Assert.That(sheet.HasHalo, Is.True, "it has its halo");
            Assert.That((sheet.IsBoss, sheet.IsElite), Is.EqualTo((e.Boss, e.Elite)), "boss and elite keys kept from the old sheet");
            Assert.That(sheet.BladeTexture != null && sheet.BladeSize == 52 && sheet.BladeRotations == 16, Is.EqualTo(e.Blades), "its floating swords");
            if (e.Blades) Assert.That(EnemyAnimator.StyleFor(e.Id).Blades, Is.True, "the game flies the swords of its command");
        }

        [TestCaseSource(nameof(Specs))]
        public void EveryClipTheGameExpectsHasItsFramesTimingAndLoop(Spec e)
        {
            var sheet = Load().art.EnemySheetById(e.Id);
            Assert.That(sheet.Animations.Keys, Is.EquivalentTo(e.Clips.Select(c => c.name)));
            foreach (var (name, frames, loop) in e.Clips)
            {
                var a = sheet.Animations[name];
                Assert.That((a.Durations.Length, a.Loop), Is.EqualTo((frames, loop)), name);
                Assert.That(a.Durations.All(d => System.Math.Abs(d - 1f / 12f) < 0.001f), Is.True, name + ": 12 fps frames (83/84 ms)");
            }
            Assert.That(sheet.Seconds("idle"), Is.EqualTo(2f).Within(1e-4f), "the idle loop lasts 2 s, like the heroes");
            var death = e.Clips.Single(c => c.name == "death").frames;
            Assert.That(sheet.Animations["death"].FrameAt(1e9f), Is.EqualTo(death - 1), "death is held on its last (empty) frame");
            Assert.That(sheet.Terminal, Is.EquivalentTo(e.Terminal));
        }

        [TestCaseSource(nameof(Specs))]
        public void TheStrikesAndTheMovesAreTheOnesTheGameExpects(Spec e)
        {
            var sheet = Load().art.EnemySheetById(e.Id);
            foreach (var pair in e.Strikes)
            {
                var seconds = sheet.StrikeSeconds(pair.Key);
                Assert.That(seconds.Length, Is.EqualTo(pair.Value.Length), pair.Key + ": one event per hit");
                for (var i = 0; i < seconds.Length; i++)
                    Assert.That(seconds[i], Is.EqualTo(sheet.Animations[pair.Key].SecondsUntil(pair.Value[i])).Within(1e-4f), $"{pair.Key} hit {i}");
                Assert.That(seconds.All(s => s < sheet.Seconds(pair.Key)), Is.True, pair.Key + ": the hit lands before the clip ends");
            }
            foreach (var pair in e.Moves)
                Assert.That(sheet.AnimationForMove(pair.Key, "none"), Is.EqualTo(pair.Value), "move " + pair.Key);
            Assert.That(EnemyAnimator.StyleFor(e.Id).Claw.x, Is.LessThan(-40), "the strike sparks burst in front, towards the hero");
        }

        [TestCaseSource(nameof(Specs))]
        public void EveryFrameAndHaloCellIsInsideItsSheet(Spec e)
        {
            var sheet = Load().art.EnemySheetById(e.Id);
            foreach (var key in new[] { $"Enemies/{e.Id}_new_sheet", $"Enemies/{e.Id}_new_halo" })
                Assert.That(File.Exists(Path.Combine(Clips.Root, key + ".png")), Is.True, key);
            Assert.That(sheet.HaloGain, Is.InRange(0.1f, 1f));
            foreach (var (name, frames, _) in e.Clips)
                for (var i = 0; i < frames; i++)
                {
                    var t = sheet.Animations[name].SecondsUntil(i) + 0.01f;
                    var s = sheet.Frame(name, t);
                    var h = sheet.Halo(name, t);
                    Assert.That(s.X + s.W <= s.Texture.Width && s.Y + s.H <= s.Texture.Height, Is.True, $"{name} {i}");
                    Assert.That(h.X + h.W <= h.Texture.Width && h.Y + h.H <= h.Texture.Height, Is.True, $"halo {name} {i}");
                    Assert.That((h.X, h.Y, h.W, h.H), Is.EqualTo((s.X, s.Y, s.W, s.H)), "the halo cell matches the sprite cell");
                }
        }

        [TestCaseSource(nameof(Specs))]
        public void TheAnimatorAddsTheHaloOverTheSprite(Spec e)
        {
            var (art, render) = Load();
            var canvas = new Canvas(render);
            var anim = new EnemyAnimator(art.EnemySheetById(e.Id), 5);
            anim.Draw(canvas, art, (400f, 300f));
            var halo = render.Quads.Where(q => q.tex == $"Enemies/{e.Id}_new_halo").ToList();
            Assert.That(halo.Count, Is.EqualTo(1));
            Assert.That(halo[0].blend, Is.EqualTo(Blend.Add));
            var sprite = render.Quads.FindIndex(q => q.tex == $"Enemies/{e.Id}_new_sheet");
            Assert.That(sprite, Is.GreaterThanOrEqualTo(0).And.LessThan(render.Quads.FindIndex(q => q.tex == $"Enemies/{e.Id}_new_halo")), "light goes over the sprite");
        }

        [TestCaseSource(nameof(Specs))]
        public void EveryActionPlaysAndTheDeathFinishes(Spec e)
        {
            var anim = new EnemyAnimator(Load().art.EnemySheetById(e.Id), 9);
            foreach (var (name, _, loop) in e.Clips)
            {
                if (loop || name == "death" || e.Terminal.Contains(name)) continue;
                anim.Play(name);
                Assert.That(anim.Action, Is.EqualTo(name));
                for (var k = 0; k < 60; k++) anim.Update(0.05f);
                Assert.That((anim.Action, anim.Busy), Is.EqualTo(((string)null, false)), name + " returns to the idle");
            }
            anim.Play("death");
            for (var k = 0; k < 60; k++) anim.Update(0.05f);
            Assert.That((anim.Dead, anim.DeathDone), Is.EqualTo((true, true)));
        }
    }
}
