using System;
using System.Linq;

namespace LastWish.Domain
{
    /// <summary>An amount past what an <c>int</c> holds goes whole in the text beside it (<c>big…</c>), empty while it fits.</summary>
    [Serializable] public sealed class SavedCommand { public int kind, amount, times = 1; public string big; }
    [Serializable] public sealed class SavedEffect
    {
        public string damage;
        public int condition, block, draw, mana, element = -1, stacks;
        public bool allEnemies;
        public string text, bigBlock, bigMana, bigStacks;
        public SavedCommand[] commands, turnCommands;
    }
    [Serializable] public sealed class SavedCard
    {
        public string id, name, damage;
        public int cost, block, draw, mana, rarity, comboBlock, endureStrength, fireStacks;
        public string classId, theme, bigBlock, bigMana, bigComboBlock, bigEndure, bigFire;
        public bool upgraded;
        public int kind, chroma;
        public bool playOnDraw, innate;
        public SavedEffect[] effects;
        /// <summary>A fused card: its plain cards (it is rebuilt from them; chroma and innate are the fused card's own).</summary>
        public SavedCard[] parts;
        /// <summary>Fights won with a Semilla Dormida (0 in older checkpoints).</summary>
        public int growth;
    }
    /// <summary><c>group</c>: relics fused together share a number above 0.</summary>
    [Serializable] public sealed class SavedRelic { public string id; public int chroma, uses, group; public bool active = true; }
    [Serializable] public sealed class SavedChoice { public string kind; public int count; }
    [Serializable] public sealed class SavedRoom { public int row, column, kind; public string[] to; }
    /// <summary>A chapter that waits for an event room, and the event that left it open.</summary>
    [Serializable] public sealed class SavedStory { public string id, from; }
    [Serializable] public sealed class SavedEvent { public string id, room, choice, result; public int floor; }
    [Serializable] public sealed class RunSave
    {
        /// <summary>3 adds fusions (version 2 checkpoints still load).</summary>
        public int version = 3;
        /// <summary><see cref="Rebalance.Current"/> when it was saved (0 in older checkpoints): the cards whose numbers changed since then get the new ones.</summary>
        public int balance;
        public int hero, floor, gold, hp, pulls, removed;
        public long seed;
        public int bonusHp, bonusLuck, freeGachaFloor, interestEarned, lastInterest;
        /// <summary><see cref="EnemyRoster"/> of the run (0 = Original in older checkpoints).</summary>
        public int roster;
        public int cardFusionFloor, relicFusionFloor, fusionsMade;
        /// <summary>The floor whose fire she has seen and not used (0 in older checkpoints).</summary>
        public int keptCampFloor;
        /// <summary>Mapa Rasgado, Jaula Vacía (0 and null in older checkpoints).</summary>
        public int skipFloor, cageFloor;
        public string cagedAi;
        /// <summary>Cinturón de Cicatrices (0 in older checkpoints).</summary>
        public int carriedStrength;
        /// <summary>La Última Reina (0 in older checkpoints).</summary>
        public int carriedSoldiers;
        /// <summary>The same amounts with all their size (empty in older checkpoints, whose whole numbers fit above).</summary>
        /// <summary>BreakerContent (0 and empty in older checkpoints).</summary>
        public string bigStomach, bigRecord, bigEcho; public int victoriesBought, storyStrength, storyDexterity;
        /// <summary>LegendContent (0 in older checkpoints).</summary>
        public int gifts, composted, restarts;
        /// <summary>The end of the game (0 and false in older checkpoints).</summary>
        public int fightsWon, turnsPlayed; public bool won;
        /// <summary>El Brujo (0 in older checkpoints).</summary>
        public int gilded;
        public string bigGold, bigHp, bigBonusHp, bigInterest, bigLastInterest, bigStrength, bigSoldiers;
        public SavedRelic[] ownedRelics;
        public SavedChoice[] pendingChoices;
        public string currentRoom;
        public string[] visited, available;
        /// <summary>The rooms of the floor (null in older checkpoints: they are drawn again from the seed).</summary>
        public SavedRoom[] rooms;
        /// <summary>The events she has seen, what they left open and what they took from her life (null in older checkpoints).</summary>
        public string[] seenEvents, eventFlags; public SavedStory[] stories; public SavedEvent[] events; public string bigSacrifice;
        public SavedCard[] cards;
    }
    public sealed partial class RunState
    {
        /// <summary>Checkpoint taken on the map (between rooms).</summary>
        public RunSave CreateSave()
        {
            if (IsDead) throw new InvalidOperationException("A dead hero cannot be saved");
            var groups = FusionGroups();
            return new RunSave {
                balance = Rebalance.Current, hero = (int)HeroKind, seed = Seed, roster = (int)Roster, floor = Floor, gold = Gold.Count(), hp = Hp.Count(), pulls = Pulls, removed = Removed,
                bonusHp = BonusMaxHp.Count(), bonusLuck = BonusLuck, freeGachaFloor = FreeGachaFloor, interestEarned = InterestEarned.Count(), lastInterest = LastInterest.Count(),
                bigGold = Gold.Save(), bigHp = Hp.Save(), bigBonusHp = BonusMaxHp.Save(), bigInterest = InterestEarned.Save(), bigLastInterest = LastInterest.Save(),
                bigStrength = CarriedStrength.Save(), bigSoldiers = CarriedSoldiers.Save(),
                ownedRelics = ownedRelics.Select((r, i) => new SavedRelic { id = r.Definition.Id, chroma = (int)r.Chroma, uses = r.TimesTriggered, active = r.Active, group = groups[i] }).ToArray(),
                cardFusionFloor = CardFusionFloor, relicFusionFloor = RelicFusionFloor, fusionsMade = FusionsMade, keptCampFloor = KeptCampFloor,
                bigStomach = StomachBonus.Save(), bigRecord = RecordBlow.Save(), bigEcho = EchoDamage.Save(), victoriesBought = VictoriesBought, storyStrength = StoryStrength, storyDexterity = StoryDexterity, gifts = GiftCount, composted = Composted, restarts = Restarts, fightsWon = FightsWon, turnsPlayed = TurnsPlayed, won = Won, gilded = Gilded,
                skipFloor = SkipFloor, cageFloor = CageFloor, cagedAi = CagedAi, carriedStrength = CarriedStrength.Count(), carriedSoldiers = CarriedSoldiers.Count(),
                pendingChoices = choices.Select(c => new SavedChoice { kind = c.Kind, count = c.Count }).ToArray(),
                currentRoom = CurrentRoomId, visited = Map.Nodes.Where(n => n.Visited).Select(n => n.Id).ToArray(),
                available = Map.Nodes.Where(n => n.Available).Select(n => n.Id).ToArray(), rooms = Map.Save(),
                seenEvents = seenEvents.OrderBy(e => e, StringComparer.Ordinal).ToArray(), eventFlags = eventFlags.OrderBy(f => f, StringComparer.Ordinal).ToArray(), bigSacrifice = eventMaxHpPenalty.Save(),
                stories = pendingEvents.Select(e => new SavedStory { id = e, from = pendingFrom.TryGetValue(e, out var from) ? from : null }).ToArray(),
                events = eventHistory.Select(e => new SavedEvent { id = e.EventId, room = e.RoomId, floor = e.Floor, choice = e.Choice, result = e.Result }).ToArray(),
                cards = deck.Select(SaveCard).ToArray()
            };
        }
        public static SavedCard SaveCard(CardDefinition c) => c.IsFusion ? new SavedCard { id = c.Id, name = c.Name, damage = "0", rarity = c.Rarity,
            classId = c.ClassId, theme = c.Theme, kind = (int)c.Kind, chroma = (int)c.Chroma, innate = c.Innate, parts = c.Parts.Select(SaveCard).ToArray() } : new SavedCard { id = c.Id, name = c.Name, cost = c.Cost, damage = c.Damage.Value.Save(),
            block = c.Block.Count(), draw = c.Draw, mana = c.ManaGain.Count(), upgraded = c.Upgraded, rarity = c.Rarity, classId = c.ClassId, theme = c.Theme, comboBlock = c.ComboBlock.Count(), endureStrength = c.EndureStrength.Count(), fireStacks = c.FireStacks.Count(), bigBlock = Rest(c.Block), bigMana = Rest(c.ManaGain), bigComboBlock = Rest(c.ComboBlock), bigEndure = Rest(c.EndureStrength), bigFire = Rest(c.FireStacks), kind = (int)c.Kind, chroma = (int)c.Chroma, playOnDraw = c.PlayOnDraw, innate = c.Innate, growth = c.Growth,
            effects = c.Effects == null ? null : c.Effects.Select(e => new SavedEffect { condition = (int)e.Condition, damage = e.Damage.Save(), block = e.Block.Count(),
                draw = e.Draw, mana = e.Mana.Count(), element = e.Element.HasValue ? (int)e.Element.Value : -1, stacks = e.Stacks.Count(), bigBlock = Rest(e.Block), bigMana = Rest(e.Mana), bigStacks = Rest(e.Stacks), allEnemies = e.AllEnemies, text = e.Text, commands = SaveCommands(e.Commands), turnCommands = SaveCommands(e.TurnCommands) }).ToArray() };
        private static SavedCommand[] SaveCommands(System.Collections.Generic.IEnumerable<CardCommand> commands) =>
            commands.Select(c => new SavedCommand { kind = (int)c.Kind, amount = c.Amount.Count(), times = c.Times, big = Rest(c.Amount) }).ToArray();
        private static CardCommand[] LoadCommands(SavedCommand[] commands)
        {
            if (commands == null) return null;
            if (commands.Length > 64 || commands.Any(c => c == null)) throw new ArgumentException("Invalid saved commands");
            return commands.Select(c => new CardCommand((CommandKind)c.kind, Whole(c.big, c.amount), c.times)).ToArray();
        }
        public static RunState FromSave(RunSave save)
        {
            if (save == null || save.version != 2 && save.version != 3 || !Enum.IsDefined(typeof(HeroKind), save.hero) || save.seed < 0
                || save.floor < 1 || save.floor > 100000 || save.gold < 0 || save.hp < 1 || save.pulls < 0 || save.pulls > 100000
                || save.removed < 0 || save.removed > 10000 || save.cards == null || save.cards.Length < 1 || save.cards.Length > 1000000
                || save.visited == null || save.visited.Length > 200 || save.available == null || save.available.Length > 200
                || save.ownedRelics == null || save.ownedRelics.Length > 1000000 || !Enum.IsDefined(typeof(EnemyRoster), save.roster)) throw new ArgumentException("Invalid checkpoint");
            var run = new RunState((HeroKind)save.hero, save.seed, (EnemyRoster)save.roster);
            run.Floor = save.floor; run.Restarts = Math.Max(0, save.restarts); run.GiftCount = Math.Max(0, save.gifts); run.Composted = Math.Max(0, save.composted); run.FightsWon = Math.Max(0, save.fightsWon); run.TurnsPlayed = Math.Max(0, save.turnsPlayed); run.Won = save.won; run.Gilded = Math.Max(0, save.gilded); run.Map = save.rooms == null || save.rooms.Length == 0 ? run.GenerateMap() : RunMap.FromSave(run.Floor, save.rooms);
            run.deck.Clear();
            foreach (var card in save.cards) run.deck.Add(LoadCard(card, save.balance));
            if (save.bonusHp < 0 || save.bonusLuck < 0 || save.freeGachaFloor < 0 || save.interestEarned < 0 || save.lastInterest < 0) throw new ArgumentException("Invalid saved bonuses");
            run.BonusMaxHp = Saved(save.bigBonusHp, save.bonusHp); run.BonusLuck = save.bonusLuck; run.FreeGachaFloor = save.freeGachaFloor; run.InterestEarned = Saved(save.bigInterest, save.interestEarned); run.LastInterest = Saved(save.bigLastInterest, save.lastInterest);
            foreach (var relic in save.ownedRelics)
            {
                var definition = relic == null ? null : RunContent.RelicById(relic.id);
                if (definition == null || relic.uses < 0 || !Enum.IsDefined(typeof(ChromaKind), relic.chroma)) throw new ArgumentException("Unknown saved relic");
                var owned = new OwnedRelic(definition, (ChromaKind)relic.chroma); owned.Restore(relic.active, relic.uses); run.ownedRelics.Add(owned);
            }
            if (save.pendingChoices != null)
            {
                if (save.pendingChoices.Length > 1000 || save.pendingChoices.Any(c => c == null)) throw new ArgumentException("Invalid saved choices");
                foreach (var choice in save.pendingChoices) run.choices.Add(new DeckChoice(choice.kind, choice.count));
            }
            run.RestoreEvents(save);
            var hp = Saved(save.bigHp, save.hp);
            run.Hp = Num.Min(hp, run.MaxHp);   // a relic may give less life than when it was saved
            run.Gold = Saved(save.bigGold, save.gold); run.Pulls = save.pulls; run.Removed = save.removed;
            if (!string.IsNullOrEmpty(save.currentRoom) && run.Map.Find(save.currentRoom) == null) throw new ArgumentException("Unknown current room");
            run.CurrentRoomId = string.IsNullOrEmpty(save.currentRoom) ? null : save.currentRoom;
            run.RestoreFusions(save);
            run.KeptCampFloor = Math.Max(0, save.keptCampFloor); run.SkipFloor = Math.Max(0, save.skipFloor); run.CageFloor = Math.Max(0, save.cageFloor);
            run.CarriedStrength = Saved(save.bigStrength, save.carriedStrength); run.CarriedSoldiers = Saved(save.bigSoldiers, save.carriedSoldiers);
            Big Kept(string text) => Big.TryParse(text, out var value) && value > 0 ? value : 0;
            run.StomachBonus = Kept(save.bigStomach); run.RecordBlow = Kept(save.bigRecord); run.EchoDamage = Kept(save.bigEcho); run.VictoriesBought = Math.Max(0, save.victoriesBought); run.StoryStrength = Math.Max(0, save.storyStrength); run.StoryDexterity = Math.Max(0, save.storyDexterity);
            run.CagedAi = EnemyCatalog.AllDefinitions.Any(d => d.Ai == save.cagedAi) ? save.cagedAi : "";
            run.Map.Restore(save.visited, save.available);
            return run;
        }

        /// <summary>An amount of a checkpoint: its text when it is there and agrees with the whole number beside it, else that number.</summary>
        private static Big Saved(string text, int whole) => Big.TryParse(text, out var value) && value >= 0 && value.Count() == whole ? value : Math.Max(0, whole);

        /// <summary>The text of an amount that does not fit in the whole number beside it (null: it does), and the amount back.</summary>
        private static string Rest(Big amount) => amount.Count() == amount ? null : amount.Save();
        private static Big Whole(string text, int whole) => !string.IsNullOrEmpty(text) && Big.TryParse(text, out var value) ? value : whole;

        private void RestoreEvents(RunSave save)
        {
            bool Known(string id) => id != null && EventCatalog.Find(id) != null; eventMaxHpPenalty = Big.TryParse(save.bigSacrifice, out var taken) && taken > 0 ? taken : 0;
            foreach (var id in save.seenEvents ?? Array.Empty<string>()) if (Known(id)) seenEvents.Add(id);
            foreach (var flag in save.eventFlags ?? Array.Empty<string>()) if (!string.IsNullOrEmpty(flag)) eventFlags.Add(flag);
            foreach (var story in save.stories ?? Array.Empty<SavedStory>()) if (story != null && Known(story.id) && !pendingEvents.Contains(story.id)) { pendingEvents.Add(story.id); if (Known(story.from)) pendingFrom[story.id] = story.from; }
            foreach (var e in save.events ?? Array.Empty<SavedEvent>()) if (e != null) eventHistory.Add(new EventRecord(e.id ?? "", e.room ?? "", e.floor, e.choice ?? "", e.result ?? ""));
        }

        public static CardDefinition LoadCard(SavedCard card) => LoadCard(card, Rebalance.Current);
        internal static CardDefinition LoadCard(SavedCard card, int balance)
        {
            if (card?.parts != null && card.parts.Length > 0)
            {
                if (card.parts.Length < 2 || card.parts.Length > 10000 || card.parts.Any(p => p == null || p.parts != null && p.parts.Length > 0)
                    || !Enum.IsDefined(typeof(ChromaKind), card.chroma)) throw new ArgumentException("Invalid saved fusion");
                return CardFusion.FromLeaves(card.parts.Select(p => LoadCard(p, balance)), (ChromaKind)card.chroma, card.innate);
            }
            if (card == null || string.IsNullOrWhiteSpace(card.id) || card.id.Length > 128 || string.IsNullOrWhiteSpace(card.name)
                || card.name.Length > 160 || card.damage == null || card.damage.Length > 4096
                || !Big.TryParse(card.damage, out var damage) || damage < 0 || card.block < 0 || card.draw < 0
                || card.mana < 0 || card.cost < 0)
                throw new ArgumentException("Invalid saved card");
            if (!Enum.IsDefined(typeof(CardKind), card.kind) || !Enum.IsDefined(typeof(ChromaKind), card.chroma) || card.effects != null && card.effects.Length > 64) throw new ArgumentException("Invalid saved effects");
            var effects = card.effects == null || card.effects.Length == 0 ? null : card.effects.Select(e =>
            {
                if (e == null || e.damage == null || e.damage.Length > 4096 || !Big.TryParse(e.damage, out var value)
                    || e.element < -1 || e.element > 3 || !Enum.IsDefined(typeof(EffectCondition), e.condition)) throw new ArgumentException("Invalid saved effect");
                return new EffectLayer((EffectCondition)e.condition, value, Whole(e.bigBlock, e.block), e.draw, Whole(e.bigMana, e.mana), e.element < 0 ? (ElementKind?)null : (ElementKind)e.element, Whole(e.bigStacks, e.stacks), e.allEnemies, LoadCommands(e.commands), LoadCommands(e.turnCommands), e.text);
            }).ToArray();
            return Rebalance.Renew(CardUpgrades.Renew(new CardDefinition(card.id, card.name, card.cost, damage, Whole(card.bigBlock, card.block), card.draw, Whole(card.bigMana, card.mana), card.upgraded, Math.Max(1, Math.Min(5, card.rarity)), card.classId ?? "neutral", card.theme ?? "acero", Whole(card.bigComboBlock, card.comboBlock), Whole(card.bigEndure, card.endureStrength), Whole(card.bigFire, card.fireStacks), effects, (CardKind)card.kind, (ChromaKind)card.chroma, card.playOnDraw, card.innate).WithGrowth(card.growth)), balance);
        }
    }
}
