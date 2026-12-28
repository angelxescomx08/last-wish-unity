using System.Collections.Generic;
using System.Linq;
using LastWish.Domain;
using NUnit.Framework;
namespace LastWish.Tests
{
    /// <summary>The Unity cards and relics of SynergyContent: what each piece does alone and the combos they open.</summary>
    public sealed class SynergyComboTests
    {
        private static OwnedRelic Owned(string tag) => new OwnedRelic(RunContent.Relics.Single(r => r.Tag == tag));
        private static CardDefinition Card(string id) => RunContent.Cards.Single(c => c.Id == id);
        private static CardDefinition Filler(string id = "filler", int cost = 0, int damage = 0, int draw = 0) => new CardDefinition(id, "Carta", cost, damage, 0, draw);
        private static EnemyState Dummy(string id = "e", int hp = 10000)
        {
            var enemy = new EnemyState(id, new EnemyDefinition("fixture", "Objetivo", "wraith", hp), 1, hp);
            typeof(EnemyState).GetProperty("Intent").SetValue(enemy, new EnemyIntent(IntentKind.Attack, 0));
            return enemy;
        }
        private static CombatState Fight(HeroKind hero, IEnumerable<CardDefinition> deck, OwnedRelic[] relics, int hp = -1, params EnemyState[] enemies) =>
            new CombatState(HeroDefinition.OriginalFor(hero), deck, 42, hp, enemies.Length > 0 ? enemies : new[] { Dummy() }, relics: relics);
        private static int IndexOf(CombatState state, string id) => state.Hand.ToList().FindIndex(c => c.Id == id);
        private static IEnumerable<CardDefinition> Fillers(int n) => Enumerable.Range(0, n).Select(i => Filler());

        private sealed class Purse : IGoldPurse
        {
            public Big Gold { get; set; }
            public Big GainGold(Big amount) { Gold += amount; return 0; }
            public bool Spend(Big amount) { if (amount > Gold) return false; Gold -= amount; return true; }
        }

        // ------------------------------------------------------------ Sangría infinita
        [Test] public void HeridaQueNoCierraComesBackOnceFuryIsActive()
        {
            var herida = Card("wr_herida_que_no_cierra");
            var state = Fight(HeroKind.Warrior, new[] { herida.WithInnate(), herida.WithInnate() }.Concat(Fillers(8)), new OwnedRelic[0]);
            var hand = state.Hand.Count;
            Assert.That(state.PlayCard(IndexOf(state, herida.Id)), Is.True);
            Assert.That(state.Hp, Is.EqualTo(98)); Assert.That(state.Hand.Count, Is.EqualTo(hand), "played one, drew one");
            Assert.That(state.Hand.Count(c => c.Id == herida.Id), Is.EqualTo(1), "without Furia it goes to the discard");
            Assert.That(state.PlayCard(IndexOf(state, herida.Id)), Is.True);
            Assert.That(state.Hp, Is.EqualTo(96));
            Assert.That(state.Hand.Count(c => c.Id == herida.Id), Is.EqualTo(1), "with Furia it comes back to the hand");
        }
        [Test] public void LeechAndIronWillMakeHeridaAFreeLoopThatFeedsTheGauntlet()
        {
            var herida = Card("wr_herida_que_no_cierra");
            var deck = new[] { Card("wr_voluntad_hierro").WithInnate(), herida.WithInnate(), herida.WithInnate() }.Concat(Fillers(7));
            var state = Fight(HeroKind.Warrior, deck, new[] { Owned("leech"), Owned("spiked_gauntlet") }, 90);
            Assert.That(state.PlayCard(IndexOf(state, "wr_voluntad_hierro")), Is.True);
            Assert.That(state.PlayCard(IndexOf(state, herida.Id)), Is.True, "the first one only turns Furia on");
            var hp = state.Hp; var enemyHp = state.EnemyHp;
            for (var i = 0; i < 40; i++) Assert.That(state.PlayCard(IndexOf(state, herida.Id)), Is.True, "loop " + i);
            Assert.That(hp, Is.LessThan(state.Hero.MaxHp)); Assert.That(state.Hp, Is.EqualTo(state.Hero.MaxHp), "Voluntad de Hierro: lose 1; Sanguijuela: heal 3");
            Assert.That(enemyHp - state.EnemyHp, Is.EqualTo(320), "Guantelete de Púas: 8 per loop");
            Assert.That(state.Strength, Is.EqualTo(2 * 41), "and the Voluntad makes her stronger every time");
        }

        // ------------------------------------------------------------ Desbordamiento
        [Test] public void IronFountHealsAQuarterOfTheBlockAndTitanTurnsTheOverflowIntoBlock()
        {
            var guard = new CardDefinition("guard", "Muro", 0, 0, 20);
            var alone = Fight(HeroKind.Warrior, new[] { guard.WithInnate() }.Concat(Fillers(9)), new[] { Owned("iron_fount") }, 60);
            alone.PlayCard(IndexOf(alone, "guard")); alone.EndTurn();
            Assert.That(alone.Hp, Is.EqualTo(66), "20 + 4 Destreza of block heal 6");
            var combo = Fight(HeroKind.Warrior, new[] { guard.WithInnate() }.Concat(Fillers(9)),
                new[] { Owned("iron_fount"), Owned("titan_heart"), Owned("worn_roundel"), Owned("crimson_chalice") });
            var enemyHp = combo.EnemyHp;
            combo.PlayCard(IndexOf(combo, "guard")); combo.EndTurn();
            Assert.That(combo.Block, Is.EqualTo(18 + 8), "24 block + 12 from the overflow, half kept by the Rodela, and the 4 the Titán heals when the turn starts");
            Assert.That(enemyHp - combo.EnemyHp, Is.EqualTo(6 + 4), "Cáliz Carmesí: the overflow also hits");
        }

        // ------------------------------------------------------------ Eco elemental
        [Test] public void VaivenReactsWithWhatTheTargetHolds()
        {
            var vaiven = Card("mg_vaiven");
            var state = Fight(HeroKind.Mage, new[] { vaiven.WithInnate(), vaiven.WithInnate() }.Concat(Fillers(8)), new OwnedRelic[0]);
            var enemy = state.Enemies[0];
            Assert.That(state.PlayCard(IndexOf(state, vaiven.Id)), Is.True);
            Assert.That(enemy.Statuses[StatusKind.Fire], Is.EqualTo(1), "no element: Fuego");
            Assert.That(state.ReadyMask(vaiven) & 1u << (int)EffectCondition.Reaction, Is.Not.Zero, "it will react now");
            var hand = state.Hand.Count;
            Assert.That(state.PlayCard(IndexOf(state, vaiven.Id)), Is.True);
            Assert.That(state.Reactions.Single().Kind, Is.EqualTo(ReactionKind.Steam), "Agua on Fuego");
            Assert.That(state.Hand.Count, Is.EqualTo(hand), "Reacción: draws 1");
            Assert.That(enemy.Statuses[StatusKind.Water] + enemy.Statuses[StatusKind.Fire], Is.Zero, "without the stone nothing is left");
        }
        [Test] public void EchoStoneKeepsEveryVaivenReacting()
        {
            var vaiven = Card("mg_vaiven");
            var state = Fight(HeroKind.Mage, Enumerable.Repeat(vaiven, 4).Select(c => c.WithInnate()).Concat(Fillers(6)), new[] { Owned("echo_stone") });
            var enemy = state.Enemies[0];
            state.PlayCard(IndexOf(state, vaiven.Id));
            for (var i = 0; i < 3; i++)
            {
                Assert.That(state.PlayCard(IndexOf(state, vaiven.Id)), Is.True);
                Assert.That(state.Reactions.Count, Is.EqualTo(1), "play " + i + " reacts");
            }
            Assert.That(enemy.Statuses[StatusKind.Fire] + enemy.Statuses[StatusKind.Water], Is.EqualTo(3), "3 of the last element stay");
        }

        // ------------------------------------------------------------ Plaga
        [Test] public void ToxinaMaduraDoublesAndGoesFurtherOnAMarkedTargetWithScorpionVenom()
        {
            var toxina = Card("r_toxina_madura");
            var plain = Fight(HeroKind.Rogue, new[] { toxina.WithInnate() }.Concat(Fillers(9)), new OwnedRelic[0]);
            plain.Enemies[0].Statuses.Add(StatusKind.Poison, 4); plain.PlayCard(IndexOf(plain, toxina.Id));
            Assert.That(plain.Enemies[0].Statuses[StatusKind.Poison], Is.EqualTo(8));
            var marked = Fight(HeroKind.Rogue, new[] { toxina.WithInnate() }.Concat(Fillers(9)), new[] { Owned("scorpion_venom") });
            marked.Enemies[0].Statuses.Add(StatusKind.Poison, 4); marked.Enemies[0].Statuses.Add(StatusKind.Marked, 3);
            marked.PlayCard(IndexOf(marked, toxina.Id));
            Assert.That(marked.Enemies[0].Statuses[StatusKind.Poison], Is.EqualTo(4 + 3 * 4));
        }
        [Test] public void ContagioCopiesTheTargetsPoisonToAnotherEnemy()
        {
            var contagio = Card("r_contagio");
            var state = Fight(HeroKind.Rogue, new[] { contagio.WithInnate() }.Concat(Fillers(9)), new OwnedRelic[0], -1, Dummy("a"), Dummy("b"));
            state.Enemies[0].Statuses.Add(StatusKind.Poison, 5);
            state.PlayCard(IndexOf(state, contagio.Id));
            Assert.That(state.Enemies[0].Statuses[StatusKind.Poison], Is.EqualTo(5 + 9));
            Assert.That(state.Enemies[1].Statuses[StatusKind.Poison], Is.EqualTo(5 + 9));
        }

        // ------------------------------------------------------------ Tormenta de dagas
        [Test] public void JugglerSheathDaggersCountAsCardsPlayed()
        {
            var state = Fight(HeroKind.Rogue, Fillers(3), new[] { Owned("juggler_sheath") });
            Assert.That(state.Hand.Count, Is.EqualTo(3));
            Assert.That(state.CardsPlayedThisTurn, Is.EqualTo(4), "the four daggers it hid were drawn and played");
            Assert.That(state.ReadyMask(state.Hand[0]) & 1u << (int)EffectCondition.Combo, Is.Not.Zero);
        }
        [Test] public void DesenvainarThrowsItsDaggersAndMaestraDeDagasMultipliesThem()
        {
            var deck = new[] { Card("r_maestra_de_dagas"), Card("r_lanzar_la_daga"), Card("r_desenvainar") }.Select(c => c.WithInnate());
            var state = Fight(HeroKind.Rogue, deck, new OwnedRelic[0]);
            var hp = state.EnemyHp;
            state.PlayCard(IndexOf(state, "r_maestra_de_dagas"));
            state.PlayCard(IndexOf(state, "r_lanzar_la_daga"));
            Assert.That(hp - state.EnemyHp, Is.EqualTo(9));
            state.PlayCard(IndexOf(state, "r_desenvainar"));
            Assert.That(hp - state.EnemyHp, Is.EqualTo(9 + 11 * CombatState.DaggerDamage + 10 * 11 / 2), "1 draw + 10 more, every one a dagger sharper than the one before");
            var alone = Fight(HeroKind.Rogue, new[] { Card("r_desenvainar").WithInnate() }.Concat(Fillers(9)), new OwnedRelic[0]); var hand = alone.Hand.Count; hp = alone.EnemyHp; alone.PlayCard(IndexOf(alone, "r_desenvainar"));
            Assert.That(hp - alone.EnemyHp, Is.EqualTo(3 * CombatState.DaggerDamage)); Assert.That(alone.Hand.Count, Is.EqualTo(hand), "one played, one drawn");
        }

        // ------------------------------------------------------------ El Usurero
        [Test] public void SobornoHitsHarderWithGoldAndGains()
        {
            var soborno = Card("a_soborno");
            var state = Fight(HeroKind.Warrior, new[] { soborno.WithInnate() }.Concat(Fillers(9)), new OwnedRelic[0]);
            var purse = new Purse { Gold = 1000 }; state.UsePurse(purse);
            Assert.That(state.PreviewDamage(soborno), Is.EqualTo((System.Numerics.BigInteger)(9 + 4 + 10)));
            state.PlayCard(IndexOf(state, soborno.Id));
            Assert.That(10000 - state.EnemyHp, Is.EqualTo(23));
            Assert.That(purse.Gold, Is.EqualTo(1002));
        }
        [Test] public void EveryGoldGainOfTheFightPaysCompoundInterestAtOnce()
        {
            Tuning.Reset();
            var run = new RunState(HeroKind.Warrior, 5, EnemyRoster.Expanded);
            run.AcquireRelic("compound_interest"); run.AcquireRelic("leather_purse");
            run.AddCard(Card("a_soborno").WithInnate());
            var gold = run.Gold;
            var state = run.CreateCombat(new[] { Dummy() });
            var preview = state.Clone(); preview.PlayCard(IndexOf(preview, "a_soborno"));
            Assert.That(run.Gold, Is.EqualTo(gold), "a preview never pays the run");
            state.PlayCard(IndexOf(state, "a_soborno"));
            var afterBribe = gold + 2; afterBribe += afterBribe / 10;
            Assert.That(run.Gold, Is.EqualTo(afterBribe));
            state.EndTurn();
            var afterTurn = afterBribe + 8; afterTurn += afterTurn / 10;
            Assert.That(run.Gold, Is.EqualTo(afterTurn), "Monedero de Cuero at the end of the turn");
            Assert.That(state.GoldPaid, Is.EqualTo(afterTurn - gold));
        }

        // ------------------------------------------------------------ Toque de Midas
        [Test] public void BanoDeOroGildsThePriciestCardAndExhausts()
        {
            var state = Fight(HeroKind.Warrior, new[] { Card("m_bano_de_oro").WithInnate(), Filler("cheap", 1).WithInnate(), Filler("big", 2).WithInnate() }.Concat(Fillers(7)), new OwnedRelic[0]);
            var big = state.Hand.Single(c => c.Id == "big");
            state.PlayCard(IndexOf(state, "m_bano_de_oro"));
            Assert.That(state.Hand.Single(c => c.Id == "big").Chroma, Is.EqualTo(ChromaKind.Golden));
            Assert.That(state.Hand.Single(c => c.Id == "cheap").Chroma, Is.EqualTo(ChromaKind.None));
            Assert.That(state.CardsGilded.Single().from, Is.SameAs(big));
            Assert.That(state.ExhaustPile.Single().Id, Is.EqualTo("m_bano_de_oro"), "Agotar");
            var diamond = Fight(HeroKind.Warrior, new[] { Card("m_bano_de_oro").WithInnate(), Filler("big", 2).WithInnate() }.Concat(Fillers(8)), new[] { Owned("diamond_cards") });
            diamond.PlayCard(IndexOf(diamond, "m_bano_de_oro"));
            Assert.That(diamond.Hand.Single(c => c.Id == "big").Chroma, Is.EqualTo(ChromaKind.Diamond));
        }
        [Test] public void CrucibleGildsTheFirstDrawAndTheDrawAfterEachGoldenPlay()
        {
            var state = Fight(HeroKind.Warrior, Enumerable.Range(0, 12).Select(i => Filler("drawer", 0, 0, 1)), new[] { Owned("crucible") });
            Assert.That(state.Hand.Select(c => c.Chroma), Is.EqualTo(new[] { ChromaKind.Golden, ChromaKind.None, ChromaKind.None, ChromaKind.None, ChromaKind.None }));
            state.PlayCard(0);   // golden: cast twice, the first card it draws turns golden
            var hand = state.Hand.ToList();
            Assert.That(hand.Count, Is.EqualTo(6));
            Assert.That(hand[4].Chroma, Is.EqualTo(ChromaKind.Golden)); Assert.That(hand[5].Chroma, Is.EqualTo(ChromaKind.None));
        }

        // ------------------------------------------------------------ El Solitario
        [Test] public void SolitaireCrownRecastsTheFirstCardOrEveryCardOfASmallDeck()
        {
            var hit = Filler("hit", 0, 5);
            var big = Fight(HeroKind.Warrior, Enumerable.Repeat(hit, 10), new[] { Owned("solitaire_crown") });
            big.PlayCard(0); Assert.That(10000 - big.EnemyHp, Is.EqualTo(18), "first card: twice (5 + 4 Ataque each)");
            big.PlayCard(0); Assert.That(10000 - big.EnemyHp, Is.EqualTo(27), "second card: once");
            var small = Fight(HeroKind.Warrior, Enumerable.Repeat(hit, SynergyContent.SolitaireDeck), new[] { Owned("solitaire_crown") });
            small.PlayCard(0); small.PlayCard(0); Assert.That(10000 - small.EnemyHp, Is.EqualTo(36), "8 cards: every card twice");
        }

        // ------------------------------------------------------------ pools
        [Test] public void OnlyTheExpandedRosterOffersTheUnityCardsAndRelics()
        {
            Tuning.Reset();
            var seenCards = new HashSet<string>(); var seenRelics = new HashSet<string>();
            foreach (HeroKind hero in System.Enum.GetValues(typeof(HeroKind)))
                for (var seed = 1; seed <= 40; seed++)
                {
                    var original = new RunState(hero, seed);
                    Assert.That(original.PickRewardCards("r" + seed, 30).All(o => !SynergyContent.IsCard(o.Card.Id)), Is.True);
                    Assert.That(original.RelicPool().All(r => !SynergyContent.IsRelic(r.Id)), Is.True);
                    var expanded = new RunState(hero, seed, EnemyRoster.Expanded);
                    foreach (var o in expanded.PickRewardCards("r" + seed, 30)) seenCards.Add(o.Card.Id);
                    foreach (var r in expanded.RelicPool()) { seenRelics.Add(r.Id); Assert.That(r.ClassId == "neutral" || r.ClassId == RunContent.ClassOf(hero), Is.True); }
                }
            Assert.That(SynergyContent.Cards.Select(c => c.Id), Is.SubsetOf(seenCards));
            Assert.That(SynergyContent.Relics.Select(r => r.Id), Is.SubsetOf(seenRelics));
        }
    }
}
