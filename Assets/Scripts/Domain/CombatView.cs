using System;
using System.Collections.Generic;
using System.Linq;

namespace LastWish.Domain
{
    /// <summary>What a play did, cast by cast (play_card.PlayResult): the screen replays golden casts from it.</summary>
    public sealed class PlayResult
    {
        public bool Success; public string Message = "";
        public bool Combo, Singular, Void, Spoil, Reaction, Fury, Endure;
        public int Casts = 1;
        /// <summary>The casts of one play that are kept apart to be shown one by one; the last of them takes with it whatever the others past it did.</summary>
        public const int MostShown = 24;
        /// <summary>How many casts there are to show (<see cref="Casts"/> says how many there were).</summary>
        public int Shown => CastHits.Count > 0 ? CastHits.Count : Math.Min(Casts, MostShown);
        /// <summary>Times the Combo layer resolved on each cast (Sombra Gemela: 2, 4, 8…).</summary>
        public Big ComboTimes = 1;
        /// <summary>Cards each cast put in the hand.</summary>
        public readonly List<int> CastDrawn = new List<int>();
        /// <summary>HP each enemy lost during each cast.</summary>
        public readonly List<Big[]> CastHits = new List<Big[]>();
        /// <summary>Damage the weak points of each enemy (Vulnerable, Marcado, Tierra…) added during each cast.</summary>
        public readonly List<Big[]> CastOpened = new List<Big[]>();
        public readonly List<Big[]> CastEnemyHp = new List<Big[]>();
        public readonly List<Big[]> CastEnemyBlock = new List<Big[]>();
        public readonly List<Big> CastPlayerBlock = new List<Big>();
        /// <summary>Each enemy's statuses after each cast (Veneno, Marcado, elements…), so a golden replay shows every cast
        /// adding its stacks instead of the final value at once.</summary>
        public readonly List<StatusSet[]> CastEnemyStatuses = new List<StatusSet[]>();
        /// <summary>The hero's statuses (Fuerza…) and mana after each cast.</summary>
        public readonly List<StatusSet> CastHeroStatuses = new List<StatusSet>();
        public readonly List<Big> CastMana = new List<Big>();
        /// <summary>How many of <see cref="CombatState.Reactions"/> had happened when each cast ended.</summary>
        public readonly List<int> CastReactions = new List<int>();
        /// <summary>The Multi after each cast (hundredths).</summary>
        public readonly List<Big> CastMulti = new List<Big>();
        /// <summary>Hits the hero took after the card, HP lost each: Pinchos ("thorns"), Réplica ("riposte"), Reflejo ("reflect")
        /// and Sangrado ("bleed", no enemy id).</summary>
        public readonly List<(string enemyId, Big amount, string kind)> HeroHits = new List<(string, Big, string)>();
        /// <summary>Hits each enemy parried during the card (Desvío).</summary>
        public readonly Dictionary<string, int> Parried = new Dictionary<string, int>();
        /// <summary>Enemies that gained 1 Strength from Vigilancia with this card.</summary>
        public readonly List<string> VigilGains = new List<string>();
        /// <summary>Heads each enemy lost to big hits during the card (La Hidra).</summary>
        public readonly Dictionary<string, int> HeadsCut = new Dictionary<string, int>();
        /// <summary>Strength each enemy gained from Cólera during the card.</summary>
        public readonly Dictionary<string, Big> RageGains = new Dictionary<string, Big>();
        /// <summary>Floor 4: Arma each enemy lost during the card, block each one gained from Costra (a repeated card), the enemies whose
        /// Presión dropped, those that rose with Rescoldo and the Ascuas the hero got from Piel Ardiente.</summary>
        public readonly Dictionary<string, Big> WeaponWorn = new Dictionary<string, Big>();
        public readonly Dictionary<string, Big> CrustGains = new Dictionary<string, Big>();
        public readonly List<string> PressureLost = new List<string>();
        public readonly List<string> Reborn = new List<string>();
        public Big EmbersGained;
        /// <summary>Variety enemies: block each doll copied (Vudú), Strength each book took from a card it had forbidden (Veto) and the snowballs that came apart.</summary>
        public readonly Dictionary<string, Big> VoodooGains = new Dictionary<string, Big>();
        public readonly Dictionary<string, Big> BanGains = new Dictionary<string, Big>();
        public readonly List<string> BallsBroken = new List<string>();
        /// <summary>The horde: each status that changed with the card, life the sap gave back, the hourglasses that turned over, cards let go or kept, and gold taken.</summary>
        public readonly List<(string enemyId, StatusKind kind, Big change)> Ticks = new List<(string, StatusKind, Big)>();
        public readonly Dictionary<string, Big> SapHeals = new Dictionary<string, Big>(), Fed = new Dictionary<string, Big>(), Envied = new Dictionary<string, Big>(), Taxed = new Dictionary<string, Big>();
        /// <summary>Gold each Tragaperras has paid for three cards of a kind in a row.</summary>
        public readonly Dictionary<string, Big> Prizes = new Dictionary<string, Big>();
        public readonly List<string> Turned = new List<string>(), Underground = new List<string>();
        public readonly Dictionary<string, int> Released = new Dictionary<string, int>();
        public readonly Dictionary<string, string> Gulped = new Dictionary<string, string>();
        /// <summary>What an enemy did in the middle of the play (Verdugo Impaciente: it acts at once if it survives).</summary>
        public readonly List<EnemyAction> Instant = new List<EnemyAction>();
    }

    /// <summary>One enemy's action in the last enemy turn (combat.EnemyAction).</summary>
    public sealed class EnemyAction
    {
        public int Index; public string MoveId = "";
        /// <summary>HP the hero lost on each hit (0 when the block took it).</summary>
        public readonly List<Big> Hits = new List<Big>();
        public readonly List<StatusAmount> Debuffs = new List<StatusAmount>();
        public readonly List<StatusCardSpawn> Cards = new List<StatusCardSpawn>();
        public Big Healed; public bool Exploded;
        /// <summary>Ids of the minions or fragments it added (they arrive at the end of the enemy turn).</summary>
        public readonly List<string> Summoned = new List<string>();
        public bool SummonBlocked, Split, Stunned;
        public Big StrengthStolen, StrengthGained, BlockStolen, Cleansed;
        public readonly List<string> Swallowed = new List<string>();
        /// <summary>Id of the partner it brought back.</summary>
        public string Revived;
        /// <summary>Floor 2: Strength from its Rito, HP from Cicatrización, debuffs it sent back to the hero (Espejo Maldito).</summary>
        public Big RitualStrength, Regenerated, DebuffsReturned;
        /// <summary>Floor 2: the minion it sacrificed (Ofrenda Oscura) and the Strength it took.</summary>
        public string Devoured; public Big DevouredStrength;
        /// <summary>Floor 3: damage its Perforante hits put through the hero's block, HP it took back (Rebobinar), the Cólera
        /// Strength it spent in this action and the Relojero it wound up (Cuerda).</summary>
        public Big Pierced, Rewound, RageSpent; public string WoundUp;
        /// <summary>Floor 4: the Herrero whose weapon this Aprendiz strengthened.</summary>
        public string Armed;
        /// <summary>Variety enemies: gold it took, life its wick burned and the Strength it got for it, life it spent on hurting the hero, and
        /// whether it left the fight.</summary>
        public Big GoldStolen, WickBurned, WickStrength, SelfHarm; public bool Fled;
        /// <summary>What El Grimorio has just forbidden.</summary>
        public StatusKind? Forbidden;
        /// <summary>The horde: Strength out of spite or out of the statuses it ate (how many), the toll it took, what it gave the hero, the light
        /// that dazzled her and the run it gathered or lost.</summary>
        public Big SpiteStrength, QuirkStrength, PryBlock, RiddleStrength, EatenStrength, TollPaid, GiftStrength, GiftGold, GiftHeal, InertiaGained; public int Eaten, Spat; public bool Dazzled, InertiaLost;
    }

    /// <summary>Read-only values the combat screen and the hero sheet show, plus previews (no rules here).</summary>
    public sealed partial class CombatState
    {
        public const int HandMaxSize = 10;
        private int drawnToHand;
        private PlayResult lastPlay;
        private List<EnemyAction> enemyLog = new List<EnemyAction>();
        public PlayResult LastPlay => lastPlay;
        /// <summary>Every enemy that acted in the last enemy turn, in order.</summary>
        public IReadOnlyList<EnemyAction> EnemyLog => enemyLog;

        /// <summary>The hero's Ataque now: character + Pruebas + what cards and relics added this combat.</summary>
        public Big AttackBonusNow => Saturate(Hero.AttackBonus + bonusAttack);
        /// <summary>The hero's Destreza now (cards such as Reflejos raise it for the combat).</summary>
        public Big DexterityNow => Saturate(Hero.Dexterity + bonusDexterity);
        public int CardsPlayedThisTurn => cardsPlayed;
        /// <summary>Copies of Sombra Gemela in play (a golden one counts twice); each doubles the Combo again.</summary>
        public int ComboDoublings => doubleCombo;
        /// <summary>How many times the first Combo card of a turn resolves its Combo: 2^copies (1 without Sombra Gemela).</summary>
        public Big ComboMultiplier => Big.PowerOfTwo(doubleCombo);
        /// <summary>Sombra Gemela already doubled a Combo this turn.</summary>
        public bool ComboDoublingUsed => doubleComboUsed;
        /// <summary>The fight started with no repeated cards (Singular; Tormenta de Acero hits harder).</summary>
        public bool SingularDeck => singularDeck;
        public int CardsPerTurn => handSize;
        public IReadOnlyList<CardDefinition> DrawPile => draw.AsReadOnly();
        public IReadOnlyList<CardDefinition> DiscardPile => discard.AsReadOnly();
        public IReadOnlyList<CardDefinition> ExhaustPile => exhausted.AsReadOnly();
        /// <summary>Catalejo: the next cards of the draw pile, first one first.</summary>
        public List<string> SpyglassCards()
        {
            var n = RelicPower("spyglass", 3); var list = new List<string>();
            for (var i = draw.Count - 1; i >= 0 && list.Count < n; i--) list.Add(draw[i].Name);
            return list;
        }

        /// <summary>Keyword layers that would resolve if <paramref name="card"/> were played now (at <paramref name="target"/>).</summary>
        public uint ReadyMask(CardDefinition card, int? target = null) => ActiveConditions(card, target);

        /// <summary>The bonus damage / block a card in hand shows (hero stats, Fuerza, Afilar, relics that do not depend on the target).</summary>
        public (Big damage, Big block) CardBonuses(CardDefinition card)
        {
            var savedCard = resolvingCard; var savedMask = resolvingMask;
            resolvingCard = card; resolvingMask = ActiveConditions(card);
            try
            {
                Big damage = Hero.AttackBonus + Strength + nextDamage + MainRelicDamage(-1) + GoldDamage(card) + PositionDamage(card, hand.IndexOf(card));
                damage = PainfulBonus(card, damage);
                Big block = Hero.Dexterity + bonusDexterity + MainRelicBlock();
                // the Multi goes last: the number on the card is the one that lands
                var (printed, shield) = Printed(card, resolvingMask); Big force = ForceOf(card), wall = BlockForceOf(card);
                if (printed > 0 && force != BreakerContent.One) damage = Num.Max(Multiplied(printed + damage, force), RecordFloor) - printed; else if (printed > 0 && card.IsAttack && printed + damage < RecordFloor) damage = RecordFloor - printed;
                if (shield > 0 && wall != BreakerContent.One) block = Multiplied(shield + block, wall) - shield;
                return (damage, block);
            }
            finally { resolvingCard = savedCard; resolvingMask = savedMask; }
        }

        /// <summary>The damage and the block written on a card, with the conditions that are met.</summary>
        private (Big damage, Big block) Printed(CardDefinition card, uint mask)
        {
            if (card.Effects == null) return (card.Damage.Value, card.Block + (cardsPlayed > 0 ? card.ComboBlock : 0));
            Big damage = 0, block = 0; foreach (var effect in card.Effects) if (Active(effect, mask)) { damage += effect.Damage; block += effect.Block; }
            return (damage, block);
        }

        /// <summary>Play <paramref name="index"/> at <paramref name="target"/> and say what happened.</summary>
        public PlayResult Play(int index, int? target = null)
        {
            if (target.HasValue && target.Value >= 0 && target.Value < enemies.Count && enemies[target.Value].Alive) SelectedEnemy = target.Value;
            if (index < 0 || index >= hand.Count) return new PlayResult { Message = "Carta no válida" };
            if (!CanPlay(index))
                return new PlayResult { Message = Finished ? "El combate terminó" : PlayBlock(hand[index]) is var why && why != "" ? why : "Maná insuficiente" };
            if (TargetRefuses(hand[index]) is var refused && refused != "") return new PlayResult { Message = refused };
            PlayCard(index);
            return lastPlay;
        }

        private void RecordCast(PlayResult result, Big[] hpBefore, int drawnBefore, Big[] openedBefore = null)
        {
            var hp = enemies.Select(e => e.Hp).ToArray();
            var hits = new Big[hp.Length];
            for (var i = 0; i < hp.Length; i++) hits[i] = enemies[i].Fresh ? 0 : Num.Max(0, (i < hpBefore.Length ? hpBefore[i] : hp[i]) - hp[i]);
            var opened = new Big[hp.Length]; for (var i = 0; i < hp.Length; i++) opened[i] = openedBefore == null ? 0 : Big.Positive(enemies[i].OpenedInAll - (i < openedBefore.Length ? openedBefore[i] : 0));
            if (result.CastHits.Count >= PlayResult.MostShown)
            {
                Fold(result.CastHits, hits); Fold(result.CastOpened, opened); var at = result.CastHits.Count - 1; result.CastEnemyHp[at] = hp; result.CastEnemyBlock[at] = enemies.Select(e => e.Block).ToArray();
                result.CastPlayerBlock[at] = Block; result.CastDrawn[at] += drawnToHand - drawnBefore; result.CastEnemyStatuses[at] = enemies.Select(e => CopyOf(e.Statuses)).ToArray();
                result.CastHeroStatuses[at] = CopyOf(HeroStatuses); result.CastMana[at] = Mana; result.CastReactions[at] = reactions.Count; result.CastMulti[at] = multi; return;
            }
            result.CastOpened.Add(opened); result.CastHits.Add(hits); result.CastEnemyHp.Add(hp); result.CastEnemyBlock.Add(enemies.Select(e => e.Block).ToArray());
            result.CastPlayerBlock.Add(Block); result.CastDrawn.Add(drawnToHand - drawnBefore);
            result.CastEnemyStatuses.Add(enemies.Select(e => CopyOf(e.Statuses)).ToArray());
            result.CastHeroStatuses.Add(CopyOf(HeroStatuses)); result.CastMana.Add(Mana); result.CastReactions.Add(reactions.Count); result.CastMulti.Add(multi);
        }

        /// <summary>Adds what one more cast did to the last one that is shown.</summary>
        private static void Fold(List<Big[]> casts, Big[] more)
        {
            var last = casts[casts.Count - 1]; if (last.Length < more.Length) { Array.Resize(ref last, more.Length); casts[casts.Count - 1] = last; }
            for (var i = 0; i < more.Length; i++) last[i] += more[i];
        }

        private static StatusSet CopyOf(StatusSet set) { var copy = new StatusSet(); copy.CopyFrom(set); return copy; }

        /// <summary>Relics that trigger after the play (Combo relics, Garfio…) belong to the last cast.</summary>
        private void MergeTail(PlayResult result, Big[] hpBefore, int drawnBefore)
        {
            var last = result.CastHits.Count - 1; if (last < 0) return;
            var hp = enemies.Select(e => e.Hp).ToArray();
            for (var i = 0; i < hp.Length && i < result.CastHits[last].Length; i++) result.CastHits[last][i] += Num.Max(0, hpBefore[i] - hp[i]);
            result.CastEnemyHp[last] = hp; result.CastEnemyBlock[last] = enemies.Select(e => e.Block).ToArray();
            result.CastPlayerBlock[last] = Block; result.CastDrawn[last] += drawnToHand - drawnBefore;
            result.CastEnemyStatuses[last] = enemies.Select(e => CopyOf(e.Statuses)).ToArray();
            result.CastHeroStatuses[last] = CopyOf(HeroStatuses); result.CastMana[last] = Mana; result.CastReactions[last] = reactions.Count; result.CastMulti[last] = multi;
        }

        /// <summary>An independent copy for previews: playing a card on it never touches this combat (same random stream, copied).</summary>
        public CombatState Clone()
        {
            var copy = (CombatState)MemberwiseClone();
            var map = new Dictionary<EnemyState, EnemyState>();
            copy.enemies = enemies.Select(e => map[e] = e.Clone()).ToList();
            copy.draw = new List<CardDefinition>(draw); copy.discard = new List<CardDefinition>(discard);
            copy.hand = new List<CardDefinition>(hand); copy.exhausted = new List<CardDefinition>(exhausted);
            copy.powers = new List<CardDefinition>(powers); copy.reactions = new List<ReactionEvent>(reactions);
            copy.enemyLog = new List<EnemyAction>(enemyLog); copy.fading = new HashSet<CardDefinition>(fading);
            copy.HeroStatuses = new StatusSet(); copy.HeroStatuses.CopyFrom(HeroStatuses);
            copy.relicsByTag = relicsByTag.ToDictionary(p => p.Key, p => p.Value.Select(r => r.Clone()).ToList());
            copy.markedSeen = new HashSet<EnemyState>(markedSeen.Where(map.ContainsKey).Select(e => map[e]));
            copy.checkedDeaths = new HashSet<EnemyState>(checkedDeaths.Where(map.ContainsKey).Select(e => map[e]));
            copy.lastRandomTarget = lastRandomTarget != null && map.TryGetValue(lastRandomTarget, out var t) ? t : null;
            copy.random = random.Clone();
            copy.Hand = copy.hand.AsReadOnly(); copy.Enemies = copy.enemies.AsReadOnly(); copy.Reactions = copy.reactions.AsReadOnly();
            copy.lastPlay = null; copy.sureCrits = true; copy.Filming = false; copy.film = new List<TurnFrame>(); copy.sideBlows = new List<SideBlow>(); copy.powerActs = new List<PowerAct>(); copy.madeCards = new List<MadeCard>();
            copy.deathsHandled = new HashSet<string>(deathsHandled); copy.arrivals = new List<QueuedArrival>();
            copy.deathEvents = new List<EnemyDeathEvent>(deathEvents);
            copy.thirstFeeds = new List<(string, Big)>(thirstFeeds); copy.dispelled = new HashSet<string>(dispelled);
            copy.gilded = new List<(CardDefinition, CardDefinition)>(gilded);
            copy.strikes = new List<FusionStrike>(strikes);
            copy.playedIds = new HashSet<string>(playedIds);
            CloneUnique(copy, map);
            copy.purse = DetachedPurse();   // a preview's gold never reaches the run
            return copy;
        }
    }
}
