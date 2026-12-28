using System;
using System.Collections.Generic;
using System.Collections.ObjectModel;
using System.Linq;

namespace LastWish.Domain
{
    public sealed partial class RunState
    {
        /// <summary>How often each rarity of event comes: apart from cards and relics, which are rarer (<see cref="BaseRarityWeight"/>).</summary>
        private static readonly double[] EventRarityWeight = { 50.0, 28.0, 14.0, 6.0, 2.0 };
        private Big eventMaxHpPenalty;
        private readonly Dictionary<string, EventSession> eventSessions = new Dictionary<string, EventSession>();
        private readonly HashSet<string> seenEvents = new HashSet<string>();
        private readonly HashSet<string> eventFlags = new HashSet<string>();
        private readonly List<string> pendingEvents = new List<string>();
        /// <summary>The event whose choice left each pending chapter open.</summary>
        private readonly Dictionary<string, string> pendingFrom = new Dictionary<string, string>();
        private readonly List<EventRecord> eventHistory = new List<EventRecord>();
        /// <summary>What some events leave in her for good: Strength and Dexterity at the start of every fight.</summary>
        public int StoryStrength { get; private set; }
        public int StoryDexterity { get; private set; }
        /// <summary>From the fifth floor on, this many of ten event rooms look first among the events of the endless floors.</summary>
        private const int DeepEvents = 6;
        public IReadOnlyCollection<string> EventFlags => Array.AsReadOnly(eventFlags.OrderBy(f => f, StringComparer.Ordinal).ToArray());
        public ReadOnlyCollection<EventRecord> EventHistory => eventHistory.AsReadOnly();
        public Big PermanentMaxHpAdjustment => BonusMaxHp - eventMaxHpPenalty;

        /// <summary>
        /// Stories the hero left open, in the order their chapters come: each next chapter waits for an event room (the first
        /// one that is <see cref="PendingStory.Ready"/> opens in the next event room the hero enters).
        /// </summary>
        public IReadOnlyList<PendingStory> PendingStories
        {
            get
            {
                var stories = new List<PendingStory>();
                foreach (var id in pendingEvents)
                {
                    var next = EventCatalog.Find(id);
                    if (next == null || seenEvents.Contains(id) || Floor > next.MaxFloor) continue;
                    var first = EventCatalog.Find(EventStories.FirstChapter(id));
                    var from = pendingFrom.TryGetValue(id, out var f) ? EventCatalog.Find(f) : null;
                    stories.Add(new PendingStory(id, first?.Name ?? next.Name, from?.Name ?? "", EventStories.Chapter(id), EventStories.Chapters(id),
                        next.MinFloor, EventEligible(next)));
                }
                return stories.AsReadOnly();
            }
        }

        /// <summary>The story the next event room continues on this floor, or null.</summary>
        public PendingStory NextStory => PendingStories.FirstOrDefault(s => s.Ready);

        private bool EventEligible(EventDefinition definition) => Floor >= definition.MinFloor && Floor <= definition.MaxFloor
            && (definition.RequiredFlag.Length == 0 || eventFlags.Contains(definition.RequiredFlag)) && !seenEvents.Contains(definition.Id);

        /// <summary>Stable room selection; optional id is a developer preview and still checks floor and prerequisites.</summary>
        public EventSession OpenEvent(string roomId, string eventId = null)
        {
            if (string.IsNullOrWhiteSpace(roomId)) throw new ArgumentException(nameof(roomId));
            var key = Floor + ":" + roomId;
            if (eventSessions.TryGetValue(key, out var existing)) return existing;
            if (IsDead) throw new InvalidOperationException("La partida ha terminado.");
            EventDefinition definition;
            if (eventId != null)
            {
                definition = EventCatalog.Find(eventId);
                if (definition == null || !EventEligible(definition)) throw new InvalidOperationException("Suceso no disponible.");
            }
            else
            {
                definition = pendingEvents.Select(EventCatalog.Find).FirstOrDefault(e => EventEligible(e));
                if (definition == null)
                {
                    var pool = EventCatalog.All.Where(e => e.RequiredFlag.Length == 0 && EventEligible(e)).ToList();
                    if (pool.Count == 0) definition = EventCatalog.Find("scattered_coins");
                    else
                    {
                        var rng = new PyRandom(EnemySeed(roomId) ^ 0xE7E17);
                        if (Floor >= EnemyCatalog.DeepFloor && rng.Random() * 10 < DeepEvents) { var deep = pool.Where(e => e.Deep).ToList(); if (deep.Count > 0) pool = deep; }
                        var tiers = pool.Select(e => e.Rarity).Distinct().OrderBy(r => r).ToList();
                        var tier = rng.WeightedChoice(tiers, tiers.Select(r => EventRarityWeight[r - 1]).ToList());
                        definition = rng.Choice(pool.Where(e => e.Rarity == tier).ToList());
                    }
                }
            }
            seenEvents.Add(definition.Id); pendingEvents.Remove(definition.Id); pendingFrom.Remove(definition.Id);
            var session = new EventSession(this, roomId, EventWords.For(definition, HeroKind)); eventSessions.Add(key, session);
            return session;
        }

        internal string EventBlockReason(EventChoice choice)
        {
            if (IsDead) return "La partida ha terminado.";
            if (Gold < choice.GoldCost) return "No tienes suficiente oro.";
            if (Hp <= choice.HpCost) return "Necesitas conservar al menos 1 de vida.";
            if (MaxHp <= choice.MaxHpCost) return "Necesitas conservar al menos 1 de vida máxima.";
            foreach (var effect in new[] { choice.Success, choice.Failure }.Where(e => e != null))
            {
                if (effect.Remove && deck.Count <= MinDeck) return "No puedes perder tu última carta.";
                if (effect.Upgrade && !deck.Any(CanUpgrade)) return "Todas tus cartas están mejoradas.";
                if (effect.UpgradeAll && !deck.Any(CanUpgrade)) return "Todas tus cartas están mejoradas.";
                if (effect.Gild && !deck.Any(c => CanChoose("gild", c))) return "Todas tus cartas son ya especiales.";
                if (effect.Relic.Length > 0 && HasRelic(effect.Relic)) return "Ya tienes esta reliquia.";
            }
            return "";
        }

        internal string ApplyEventChoice(EventSession session, EventChoice choice, EventEffect effect, bool success)
        {
            // Validation in EventSession precedes every mutation, including random consumption.
            Gold -= choice.GoldCost; Hp -= choice.HpCost;
            eventMaxHpPenalty += choice.MaxHpCost;
            Hp = Num.Min(Hp, MaxHp);
            if (effect.MaxHp > 0) { BonusMaxHp += effect.MaxHp; }
            Hp = Num.Max(1, Hp - Num.Min(Hp - 1, effect.Damage));
            Heal(effect.Heal);
            BonusLuck = Clamp((long)BonusLuck + effect.Luck);
            GainGold(effect.Gold);
            var details = new List<string> { effect.Text };
            StoryStrength = Clamp((long)StoryStrength + effect.Strength); StoryDexterity = Clamp((long)StoryDexterity + effect.Dexterity);
            if (effect.UpgradeAll) for (var i = 0; i < deck.Count; i++) if (CanUpgrade(deck[i])) deck[i] = deck[i].Upgrade();
            if (effect.Upgrade) choices.Add(new DeckChoice("upgrade", 1));
            if (effect.Remove) choices.Add(new DeckChoice("burn", 1));
            if (effect.Copy) choices.Add(new DeckChoice("copy", 1));
            if (effect.Gild) choices.Add(new DeckChoice("gild", 1));
            if (effect.Card > 0) choices.Add(new DeckChoice("offer", effect.Card));
            for (var i = 0; i < effect.Wounds; i++) deck.Add(CombatState.StatusCard(StrategyContent.Wound));
            if (effect.Relic.Length > 0)
            { var relic = AcquireRelic(effect.Relic); session.Given = relic.Definition; details.Add("Recibiste: " + relic.Definition.Name + "."); }
            if (effect.Gift > 0) { session.Given = Gift(session.Definition.Name, effect.Gift)?.Definition; if (session.Given != null) details.Add("Recibiste: " + session.Given.Name + "."); }
            if (success && choice.SetFlag.Length > 0) eventFlags.Add(choice.SetFlag);
            if (success && choice.NextEventId.Length > 0 && !pendingEvents.Contains(choice.NextEventId) && !seenEvents.Contains(choice.NextEventId))
            { pendingEvents.Add(choice.NextEventId); pendingFrom[choice.NextEventId] = session.Definition.Id; }
            var message = string.Join(" ", details);
            eventHistory.Add(new EventRecord(session.Definition.Id, session.RoomId, Floor, choice.Label, message));
            return message;
        }

        public const int EventCards = 3;
        /// <summary>The cards an event offers (a <see cref="DeckChoice"/> of kind "offer"): she keeps one.</summary>
        public List<OfferedCard> PickEventCards(DeckChoice choice) => PickRewardCards("event_" + CurrentRoomId + "_" + eventHistory.Count, EventCards, least: Math.Max(1, choice.Count));
    }
}
