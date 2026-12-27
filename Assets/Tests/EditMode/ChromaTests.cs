using System.Collections.Generic;
using System.Linq;
using LastWish.Domain;
using NUnit.Framework;
namespace LastWish.Tests
{
    public sealed class ChromaTests
    {
        [Test] public void GoldenCardRepeatsItsWholeEffectAndKeepsPrintedNumbers()
        {
            var card=new CardDefinition("a","Carta",0,5,3).WithChroma(ChromaKind.Golden);
            var state=new CombatState(HeroDefinition.OriginalFor(HeroKind.Warrior),new[]{card},42,enemyHp:1000);
            state.PlayCard(0);Assert.That(state.EnemyHp,Is.EqualTo(982));Assert.That(state.Block,Is.EqualTo(14));Assert.That(card.Damage.Value.ToString(),Is.EqualTo("5"));
        }
        [Test] public void DiamondPowerTriggersItsTurnEffectThreeTimes()
        {
            var card=new CardDefinition("p","Poder",0,0,0,effects:new[]{new EffectLayer(EffectCondition.Always,0,turnCommands:new[]{new CardCommand(CommandKind.Strength,1)})},kind:CardKind.Power).WithChroma(ChromaKind.Diamond);
            var state=new CombatState(HeroDefinition.OriginalFor(HeroKind.Warrior),new[]{card},42,enemyHp:1000,enemyDamage:0);
            state.PlayCard(0);state.EndTurn();Assert.That(state.Strength,Is.EqualTo(3));
        }
        /// <summary>A fight against three sturdy enemies with a hand of <paramref name="card"/> and mana to spare.</summary>
        private static CombatState Fight(CardDefinition card)
        {
            var enemies = Enumerable.Range(0, 3).Select(i => new EnemyState("e" + i, new EnemyDefinition("demo", "Objetivo " + i, "wraith", 1000000), 1, 1000000)).ToList();
            return new CombatState(HeroDefinition.For(HeroKind.Rogue).WithBonuses(0, 20, 900), Enumerable.Repeat(card, 10), 7, -1, enemies);
        }

        [Test] public void GoldenAndDiamondPoisonStormPoisonEveryEnemyOncePerCast()
        {
            var storm = RunContent.Cards.Single(c => c.Id == "ep_tormenta_veneno");
            foreach (var (chroma, stacks) in new[] { (ChromaKind.None, 16), (ChromaKind.Golden, 48), (ChromaKind.Diamond, 112) })
            {
                var state = Fight(storm.WithChroma(chroma));
                var result = state.Play(0, 0);
                Assert.That(result.Success, Is.True, chroma.ToString());
                Assert.That(state.Enemies.Select(e => e.Statuses[StatusKind.Poison]), Is.All.EqualTo(stacks), chroma.ToString());
                // what the golden replay shows: every cast adds its 8 and doubles what there is
                Assert.That(result.CastEnemyStatuses.Count, Is.EqualTo(result.Casts), chroma.ToString());
                for (var k = 0; k < result.Casts; k++)
                    Assert.That(result.CastEnemyStatuses[k].Select(s => s[StatusKind.Poison]), Is.All.EqualTo(16 * ((1 << k + 1) - 1)), chroma + " cast " + (k + 1));
            }
        }

        [Test] public void EachCastRecordsTheManaAndHeroStatusesItLeaves()
        {
            var mana = new CardDefinition("m", "Maná", 1, 0, 0, manaGain: 1).WithChroma(ChromaKind.Golden);
            var state = new CombatState(HeroDefinition.For(HeroKind.Rogue), Enumerable.Repeat(mana, 10), 7, enemyHp: 1000);
            typeof(CombatState).GetProperty("Mana").SetValue(state, (Big)2);
            var result = state.Play(0);
            Assert.That(result.CastMana, Is.EqualTo(new[] { 2, 3 }));
            var fury = new CardDefinition("s", "Fuerza", 0, 0, 0, effects: new[] { new EffectLayer(EffectCondition.Always, 0, commands: new[] { new CardCommand(CommandKind.Strength, 2) }) }).WithChroma(ChromaKind.Diamond);
            var strong = new CombatState(HeroDefinition.For(HeroKind.Warrior), Enumerable.Repeat(fury, 10), 7, enemyHp: 1000);
            var played = strong.Play(0);
            Assert.That(played.CastHeroStatuses.Select(s => s[StatusKind.Strength]), Is.EqualTo(new[] { 2, 4, 6 }));
        }

        /// <summary>
        /// Every card resolves its statuses and elements once per cast: summed over the enemies (random targets included) and on
        /// the hero, a golden copy gives twice and a diamond copy three times what the normal card gives, and the last cast's
        /// snapshot is the fight as it ends (the replay finishes on the real numbers). The pieces whose second cast does not add
        /// the same again, by their own rule, are listed with what each copy leaves instead.
        /// </summary>
        [Test] public void EveryGoldenOrDiamondCardAddsItsStatusesOncePerCast()
        {
            var cards = RunContent.Cards.ToList();
            foreach (var hero in new[] { HeroKind.Warrior, HeroKind.Mage, HeroKind.Rogue })
                foreach (var starter in RunContent.StarterDeck(hero)) if (cards.All(c => c.Id != starter.Id)) cards.Add(starter);
            Assert.That(cards.Count, Is.GreaterThan(150));
            var refused = new List<string>(); var seen = new HashSet<string>();
            foreach (var card in cards)
            {
                var totals = new List<long[]>();
                foreach (var chroma in new[] { ChromaKind.None, ChromaKind.Golden, ChromaKind.Diamond })
                {
                    var state = Fight(card.WithChroma(chroma));
                    var result = state.Play(0, 0);
                    if (NeedsItsMoment.Contains(card.Id)) { Assert.That(result.Success, Is.False, card.Id + " " + chroma); if (chroma == ChromaKind.None) refused.Add(card.Id); continue; }
                    Assert.That(result.Success, Is.True, card.Id + " " + chroma + ": " + result.Message);
                    var sums = new long[StatusSet.KindCount * 2];
                    for (var k = 0; k < StatusSet.KindCount; k++)
                    {
                        foreach (var e in state.Enemies) sums[k] += e.Statuses[(StatusKind)k].Count();
                        sums[StatusSet.KindCount + k] = state.HeroStatuses[(StatusKind)k].Count();
                    }
                    totals.Add(sums);
                    var last = result.CastEnemyStatuses.Count - 1;
                    Assert.That(last, Is.EqualTo(result.Casts - 1), card.Id);
                    for (var i = 0; i < state.Enemies.Count; i++)
                        for (var k = 0; k < StatusSet.KindCount; k++)
                            Assert.That(result.CastEnemyStatuses[last][i][(StatusKind)k], Is.EqualTo(state.Enemies[i].Statuses[(StatusKind)k]), card.Id + " " + chroma + " last snapshot");
                    Assert.That(result.CastMana[last], Is.EqualTo(state.Mana), card.Id + " " + chroma + " mana");
                }
                if (totals.Count == 0) continue;
                for (var k = 0; k < totals[0].Length; k++)
                {
                    var what = card.Id + " " + (k < StatusSet.KindCount ? "enemies " + (StatusKind)k : "hero " + (StatusKind)(k - StatusSet.KindCount));
                    if (OwnRule.TryGetValue((card.Id, (StatusKind)(k % StatusSet.KindCount)), out var left) && totals[0][k] + totals[1][k] + totals[2][k] > 0)
                    {
                        seen.Add(card.Id + (StatusKind)(k % StatusSet.KindCount));
                        Assert.That((totals[0][k], totals[1][k], totals[2][k]), Is.EqualTo(left), what + " (normal, dorada, diamante)");
                        continue;
                    }
                    if (card.Id == Polymorph) continue;
                    if (new[] { "m_en_un_descanso", "m_unidad_dobladora", "wr_las_ocho_puertas", "r_cultivo", "mg_potencia", "mg_mil_anos_de_siesta", "mg_ley_del_ciclo" }.Contains(card.Id)) continue;   // it empties her mana once: the second cast has nothing to keep; and what doubles doubles again
                    if (card.Id == Overflow || card.Id == Coin) { Assert.That(totals[0][k] <= totals[1][k] && totals[1][k] <= totals[2][k], Is.True, what); continue; }
                    Assert.That(totals[1][k], Is.EqualTo(2 * totals[0][k]), what + " (dorada)");
                    Assert.That(totals[2][k], Is.EqualTo(3 * totals[0][k]), what + " (diamante)");
                }
            }
            Assert.That(refused, Is.EquivalentTo(NeedsItsMoment), "every card that needs its moment still exists");
            Assert.That(seen.Count, Is.EqualTo(OwnRule.Count), "every rule of the list is still needed");
        }

        /// <summary>Cards that cannot be played from a plain hand of copies of themselves (UniqueContentTests, ComboContentTests, StrategyContentTests and BreakerContentTests play them in their moment).</summary>
        private static readonly string[] NeedsItsMoment = { UniqueContent.Trap, UniqueContent.Charm, UniqueContent.LastRound, UniqueContent.Joker,
            ComboContent.Edge, ComboContent.Cataclysm, ComboContent.LastAct, ComboContent.TenthBell, ComboContent.Egg, StrategyContent.Shatter,
            "m_cheque_en_blanco", "m_comprar_la_victoria", "m_altar_de_reliquias", "r_certificado" };

        /// <summary>What a normal, a golden and a diamond copy leave when casting again does not add the same again.</summary>
        private static readonly Dictionary<(string card, StatusKind kind), (long, long, long)> OwnRule = new Dictionary<(string, StatusKind), (long, long, long)>
        {
            // Vaivén swings: Fuego, then Agua that reacts with it and clears it, then Fuego again
            [("mg_vaiven", StatusKind.Fire)] = (1, 0, 1),
            // Contagio copies what the target already has: 8+8, then 16+(8+16), then 24+(8+16+24)
            [("r_contagio", StatusKind.Poison)] = (12, 30, 54), [("wr_ceremonia_de_ascenso", StatusKind.Soldiers)] = (2, 0, 2), [("wr_ceremonia_de_ascenso", StatusKind.Captains)] = (0, 1, 1),   // four of them are a Captain
            // Gran Conjunción makes its own two reactions once
            [("mg_gran_conjuncion", StatusKind.Conjunction)] = (2, 2, 2),
            // Golpe del Juicio doubles the Carga with its 10 on every cast
            [("wr_golpe_del_juicio", StatusKind.Charge)] = (20, 60, 140),
            // Tormenta de Veneno doubles what there is on every cast: 16, 48 and 112 on each of the three
            [("ep_tormenta_veneno", StatusKind.Poison)] = (48, 144, 336),
            // marks that are there or not: a duel, a chain of two, hidden, the truce; and the comet's countdown (two comets fall)
            [("wr_duelo_a_muerte", StatusKind.Duel)] = (1, 1, 1), [("m_orden_absoluta", StatusKind.Obeying)] = (1, 1, 1),
            [("mg_cadena_arcana", StatusKind.Linked)] = (2, 2, 2),
            [("r_hacerse_la_muerta", StatusKind.Hidden)] = (1, 1, 1),
            [("e_tregua", StatusKind.Truce)] = (1, 1, 1),
            [("mg_cometa_lejano", StatusKind.Comet)] = (2, 2, 2),
            // Aferrada and Mano Cerrada are there or not; every cast of Esperar al Alba brings the dawn a turn closer
            [("wr_aferrarse_a_la_vida", StatusKind.Clinging)] = (1, 1, 1),
            [("e_puno_cerrado", StatusKind.ClosedHand)] = (1, 1, 1),
            [("e_esperar_al_alba", StatusKind.Dawn)] = (5, 4, 3),
            // Acaparar: the reward is all hers or it is not
            [("m_acaparar", StatusKind.Hoarding)] = (1, 1, 1),
            // Romper el Límite doubles what the cast before left
            [("wr_romper_el_limite", StatusKind.Strength)] = (8, 16, 32),
            // Rosa de los Vientos: Fuego, then Agua that reacts with it, then Tierra
            [("mg_rosa_de_los_vientos", StatusKind.Fire)] = (1, 0, 0),
            [("mg_rosa_de_los_vientos", StatusKind.Earth)] = (0, 0, 1),
        };
        /// <summary>Desbordar's elements react with the ones its previous cast left, so its statuses only have to keep growing.</summary>
        private const string Overflow = "mg_desbordar";
        /// <summary>Moneda al Aire flips a coin per cast: more casts, never less Bis.</summary>
        private const string Coin = "r_moneda_al_aire";
        /// <summary>Polimorfia leaves another enemy each time, with the statuses that one starts with.</summary>
        private const string Polymorph = "mg_polimorfia";

        [Test] public void AGoldenCometFallsTwice()
        {
            var comet = RunContent.Cards.Single(c => c.Id == "mg_cometa_lejano");
            foreach (var (chroma, casts) in new[] { (ChromaKind.None, 1), (ChromaKind.Golden, 2), (ChromaKind.Diamond, 3) })
            {
                var enemy = new EnemyState("e", new EnemyDefinition("fixture", "Objetivo", "wraith", 1000), 1, 1000);
                typeof(EnemyState).GetProperty("Intent").SetValue(enemy, new EnemyIntent(IntentKind.Block, 0, 1));
                var state = new CombatState(HeroDefinition.OriginalFor(HeroKind.Mage), Enumerable.Repeat(comet.WithChroma(chroma), 10), 42, -1, new[] { enemy });
                state.Play(0, 0);
                for (var turn = 0; turn < UniqueContent.CometTurns; turn++) { Assert.That(state.Enemies[0].Hp, Is.EqualTo(1000), chroma + ": still far"); state.EndTurn(); }
                Assert.That(state.Enemies[0].Hp, Is.EqualTo(1000 - 24 * casts), chroma.ToString());
            }
        }

        [Test] public void GoldenRelicHasTwoSeparateRevivalCharges()
        {
            var relic=new OwnedRelic(RelicCatalog.All.Single(r=>r.Tag=="spectral_shield"),ChromaKind.Golden);
            var enemy=new EnemyState("e",new EnemyDefinition("fixture","Objetivo","wraith",100),1,100);
            typeof(EnemyState).GetProperty("Intent").SetValue(enemy,new EnemyIntent(IntentKind.Attack,500,2));
            var state=new CombatState(HeroDefinition.OriginalFor(HeroKind.Warrior),new[]{new CardDefinition("a","Carta",0,0,0)},42,100,new[]{enemy},relics:new[]{relic});
            state.EndTurn();Assert.That(state.Hp,Is.EqualTo(state.Hero.MaxHp/2));Assert.That(relic.TimesTriggered,Is.EqualTo(2));Assert.That(relic.Active,Is.False);
        }
    }
}
