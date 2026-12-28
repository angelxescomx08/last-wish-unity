using System;
using System.Collections.Generic;
using System.Linq;

namespace LastWish.Domain
{
    /// <summary>A relic that came by itself, for the screen to show: which one and what brought it.</summary>
    public readonly struct RelicGift
    {
        public readonly OwnedRelic Relic; public readonly string From;
        public RelicGift(OwnedRelic relic, string from) { Relic = relic; From = from; }
    }

    /// <summary>What the relics of <see cref="LegendContent"/> do outside a fight: relics that bring relics, burning, melting and pulling without end, the families and what each hero is born with.</summary>
    public sealed partial class RunState
    {
        private readonly List<RelicGift> gifts = new List<RelicGift>();
        /// <summary>Relics that came by themselves and nobody has shown yet, in order.</summary>
        public IReadOnlyList<RelicGift> Gifts => gifts;
        /// <summary>The next one to show, that stops waiting (null: none).</summary>
        public RelicGift? NextGift() { if (gifts.Count == 0) return null; var first = gifts[0]; gifts.RemoveAt(0); return first; }
        /// <summary>The family that has just made her something else (null: none); the screen asks once.</summary>
        public RelicFamily NewForm { get; private set; }
        public RelicFamily TakeNewForm() { var form = NewForm; NewForm = null; return form; }
        /// <summary>Relics that have come by themselves in the run: each one draws its own lot.</summary>
        public int GiftCount { get; private set; }
        /// <summary>Cards that have left the deck for good since the Compostera last paid.</summary>
        public int Composted { get; private set; }
        /// <summary>Times the Tecla de Reinicio has begun a floor again.</summary>
        public int Restarts { get; private set; }

        // ------------------------------------------------------------------ families
        public IEnumerable<string> RelicTags => ownedRelics.Select(r => r.Definition.Tag);
        public int PiecesOf(RelicFamily family) { var n = 0; foreach (var r in ownedRelics) if (family.Tags.Contains(r.Definition.Tag)) n++; return n; }
        public bool HasForm(string id) => Roster == EnemyRoster.Expanded && PiecesOf(LegendContent.Family(id)) >= RelicFamily.Needs;
        public IEnumerable<RelicFamily> Forms => Roster != EnemyRoster.Expanded ? Enumerable.Empty<RelicFamily>() : LegendContent.Families.Where(f => PiecesOf(f) >= RelicFamily.Needs);

        /// <summary>A family she has begun and not finished calls for the rest: one relic of every four she is offered comes from it.</summary>
        private const double Calling = 0.25;
        private List<RelicDefinition> Called(List<RelicDefinition> chosen, List<RelicDefinition> pool, PyRandom rng)
        {
            if (Roster != EnemyRoster.Expanded || ownedRelics.Count == 0) return chosen;
            var begun = LegendContent.Families.Where(f => { var n = PiecesOf(f); return n > 0 && n < RelicFamily.Needs; }).ToList(); if (begun.Count == 0) return chosen;
            for (var i = 0; i < chosen.Count; i++)
            {
                if (rng.Random() >= Calling) continue;
                var others = pool.Where(r => !chosen.Contains(r) && begun.Any(f => f.Tags.Contains(r.Tag))).ToList(); if (others.Count > 0) chosen[i] = rng.Choice(others);
            }
            return chosen;
        }

        // ------------------------------------------------------------------ relics that bring relics
        /// <summary>A relic of the pool at random, that comes by itself.</summary>
        private OwnedRelic Gift(string from, int least = 1, int most = 5)
        {
            var rng = new PyRandom("gift:" + Seed + ":" + ++GiftCount); var pool = RelicPool().Where(r => r.Tag != LegendContent.ResetKey && r.Tag != UniqueContent.MonkeyPaw && r.Tag != UniqueContent.SplitMask && r.Tag != LegendContent.Certificate2 && r.Tag != "voucher").ToList();
            var fit = pool.Where(r => r.Rarity >= least && r.Rarity <= most).ToList(); if (fit.Count > 0) pool = fit; if (pool.Count == 0) return null;
            return Give(new RelicOffer(PickRelics(pool, 1, rng, Luck)[0], RollChroma(rng, "relic", Luck)), from);
        }
        private OwnedRelic Give(RelicOffer offer, string from)
        {
            var relic = new OwnedRelic(offer.Definition, offer.Chroma); var forms = Forms.ToList();
            ownedRelics.Add(relic); fusionVersion++; ApplyPickup(relic); gifts.Add(new RelicGift(relic, from)); NoteForms(forms); return relic;
        }
        private void NoteForms(List<RelicFamily> before) { var now = Forms.FirstOrDefault(f => !before.Contains(f)); if (now == null) return; NewForm = now; if (now.Id == "glutton") Hp = Num.Min(MaxHp, Hp * 3 / 2); }

        /// <summary>After any relic that was not a gift: the Espada Colgante brings another one.</summary>
        private void AfterAcquire(OwnedRelic relic)
        {
            var swords = RelicEffect(LegendContent.Sword) - (relic.Definition.Tag == LegendContent.Sword ? relic.Multiplier : 0);
            for (var k = 0; k < Math.Min(3, swords); k++) Gift("Espada Colgante");
        }

        /// <summary>What a relic of the lot does the moment she gets it.</summary>
        private void PickupLegend(OwnedRelic relic)
        {
            var times = relic.Multiplier;
            switch (relic.Definition.Tag)
            {
                case LegendContent.DoubleVision:
                {
                    var models = ownedRelics.Where(r => r != relic && !LegendContent.OnPickup.Contains(r.Definition.Tag) && r.Definition.Tag != UniqueContent.MonkeyPaw).ToList(); var rng = new PyRandom("double:" + Seed + ":" + ++GiftCount);
                    foreach (var model in rng.Sample(models, Math.Min(3 * times, models.Count))) Give(new RelicOffer(model.Definition, model.Chroma), "Visión Doble"); break;
                }
                case LegendContent.BoxInBox: for (var k = 0; k < 2 * times; k++) Gift("Una Caja Dentro de Otra"); break;
                case LegendContent.Certificate2: BonusMaxHp = Big.Positive(BonusMaxHp - 15); Hp = Num.Min(Hp, MaxHp); choices.Add(new DeckChoice("certificate", 1)); break;
                case LegendContent.ResetKey: BeginFloorAgain(); break;
                case LegendContent.DeadCat: Hp = Num.Min(Hp, MaxHp); break;
                case LegendContent.Mushroom: Hp = Num.Min(MaxHp, Hp + 25 * times); break;
                case LegendContent.Donut: Hp = Num.Min(MaxHp, Hp + 12 * times); break;
                case LegendContent.BigBelt: Hp = Num.Min(MaxHp, Hp + 20 * times); break;
            }
        }
        private int LegendMaxHp => Clamp((long)RelicEffect(LegendContent.Mushroom, 25) + RelicEffect(LegendContent.Donut, 12) + RelicEffect(LegendContent.BigBelt, 20));
        /// <summary>What the relics make of the whole of her life: a bigger one with the Gran Comilona, half of it with the cat of the nine lives.</summary>
        private Big Shaped(Big life)
        {
            if (Roster != EnemyRoster.Expanded) return life; life -= RelicEffect(LegendContent.DevilFruit, 10);
            if (HasForm("glutton")) life += life * LegendContent.FormMaxHp / 100;
            return ownedRelics.Any(r => r.Definition.Tag == LegendContent.DeadCat) ? life / 2 : life;
        }

        /// <summary>Tecla de Reinicio: the floor begins again, with another map and other rooms.</summary>
        private void BeginFloorAgain() { Restarts++; Map = GenerateMap(); CurrentRoomId = null; FreeGachaFloor = 0; CardFusionFloor = RelicFusionFloor = KeptCampFloor = 0; }
        /// <summary>What tells the lots of a floor that begins again from the ones it had.</summary>
        private System.Numerics.BigInteger RestartSalt => Restarts == 0 ? 0 : (System.Numerics.BigInteger)Restarts * 6700417;

        // ------------------------------------------------------------------ hooks
        /// <summary>A new floor: what comes by itself.</summary>
        private void NewFloorLegend()
        {
            for (var k = 0; k < Math.Min(9, RelicEffect(LegendContent.Monthly)); k++) Gift("Suscripción Mensual");
            var compass = RelicEffect(LegendContent.SeaCompass); if (compass > 0) { GainGold(60 * compass); Heal(MaxHp * compass / 4); }
            var donut = RelicEffect(LegendContent.Donut, 4); if (donut > 0) { BonusMaxHp += donut; Heal(donut); }
        }
        /// <summary>A card has left the deck for good.</summary>
        private void GoneLegend(int cards)
        {
            if (cards <= 0) return; var shelf = RelicEffect(LegendContent.EmptyShelf, 3); if (shelf > 0) { BonusMaxHp += (Big)shelf * cards; Heal((Big)shelf * cards); }
            var compost = RelicEffect(LegendContent.Compost); if (compost <= 0) { Composted = 0; return; }
            for (Composted += cards; Composted >= LegendContent.CompostCards; Composted -= LegendContent.CompostCards) for (var k = 0; k < Math.Min(3, compost); k++) Gift("Compostera");
        }
        private void AfterVictoryLegend(bool boss)
        {
            var bite = RelicEffect(LegendContent.Chewing, 8); if (bite > 0) Heal(MaxHp * bite / 100);
            if (!boss) return;
            for (var k = 0; k < Math.Min(3, RelicEffect(LegendContent.BossHead)); k++) Gift("Cabeza de Jefe", 3);
            if (HasForm("pirate")) Gift(LegendContent.Family("pirate").Form);
        }
        private void AfterCombatLegend(CombatState state)
        {
            foreach (var bounty in state.Bounties) if (bounty.Key < deck.Count && deck[bounty.Key].Id == LegendContent.Bounty) deck[bounty.Key] = deck[bounty.Key].WithExtraDamage(LegendContent.BountyDamage * bounty.Value);
            for (var k = 0; k < Math.Min(5, state.StolenRelics); k++) Gift("Robo del Siglo");
        }
        /// <summary>Garantía de Devolución: a relic of the machine she does not keep gives its price back.</summary>
        public Big Refuse(PullResult result) { if (!DeclinePull(result) || !HasRelic(LegendContent.MoneyBack)) return 0; Gold += result.Price; return result.Price; }
        /// <summary>She can throw away as many cards as she likes in the altar.</summary>
        public bool EndlessPurge => HasRelic(LegendContent.Incinerator);

        /// <summary>The relic each hero starts with, bound to the fight with the others.</summary>
        private IEnumerable<OwnedRelic> FightRelics() => Roster != EnemyRoster.Expanded ? ownedRelics : ownedRelics.Concat(new[] { new OwnedRelic(LegendContent.Traits[HeroKind]) });
        /// <summary>What it gives on winning a fight: life to the Guerrera, whose cards ask for blood, and gold to the Pícara.</summary>
        private Big VictoryRest => Roster == EnemyRoster.Expanded && HeroKind == HeroKind.Warrior ? Num.Max(1, MaxHp * LegendContent.HotBlood / 100) : 0;
        private int VictoryPick => Roster == EnemyRoster.Expanded && HeroKind == HeroKind.Rogue ? LegendContent.Pickpocket : 0;
        public RelicDefinition Trait => Roster == EnemyRoster.Expanded ? LegendContent.Traits[HeroKind] : null;
        private RelicSlot born;
        /// <summary>The relics as a list shows them: the one she started with and then <see cref="RelicSlots"/>, which are the ones that can be fused, sold or counted.</summary>
        public IReadOnlyList<RelicSlot> ShownRelics => Trait == null ? RelicSlots : new[] { born ??= new RelicSlot(new[] { new OwnedRelic(Trait) }) }.Concat(RelicSlots).ToArray();
    }
}
