using System.Linq;
using LastWish.Domain;
using NUnit.Framework;

namespace LastWish.Tests
{
    /// <summary>The general balance of 2026-12-26 (docs/port-status.md): a game saved before it goes on with the numbers its cards have now.</summary>
    public sealed class RebalanceTests
    {
        private static CardDefinition C(string id) => RunContent.CardById(id);
        private static CardDefinition Old(string id, int cost, int damage, int block, bool plus = false) =>
            new CardDefinition(id, C(id).Name + (plus ? "+" : ""), cost, damage, block, 0, 0, plus, C(id).Rarity, C(id).ClassId, C(id).Theme, effects: new[] { new EffectLayer(EffectCondition.Always, damage, block, text: "como era") }, kind: C(id).Kind);

        [Test] public void AnOlderCheckpointTakesTheNewNumbers()
        {
            var run = new RunState(HeroKind.Warrior, 5, EnemyRoster.Expanded);
            foreach (var card in new[] { Old("wr_ultimo_asalto", 2, 20, 0), Old("e_torre", 2, 0, 21).WithChroma(ChromaKind.Golden), Old("wr_embate_firme", 2, 16, 0, true), Old("a_golpe_ferreo", 1, 7, 0), Old("wr_hoja_sedienta", 1, 9, 0).WithGrowth(2) }) run.AddCard(card);
            var save = run.CreateSave(); Assert.That(save.balance, Is.GreaterThan(0)); CardDefinition Of(RunState r, string id) => r.Deck.Single(c => c.Id == id);
            var same = RunState.FromSave(save); Assert.That(Of(same, "wr_ultimo_asalto").Damage.Value, Is.EqualTo((Big)20), "saved under this balance: it is as it was");
            save.balance = 0; var old = RunState.FromSave(save);
            Assert.That(Of(old, "wr_ultimo_asalto").Damage.Value, Is.EqualTo(C("wr_ultimo_asalto").Damage.Value)); Assert.That(Of(old, "wr_ultimo_asalto").Effects[0].Text, Is.Not.EqualTo("como era"));
            Assert.That((Of(old, "e_torre").Block, Of(old, "e_torre").Chroma), Is.EqualTo((C("e_torre").Block, ChromaKind.Golden)));
            Assert.That((Of(old, "wr_embate_firme").Upgraded, Of(old, "wr_embate_firme").Damage.Value), Is.EqualTo((true, C("wr_embate_firme").Upgrade().Damage.Value)));
            Assert.That(Of(old, "a_golpe_ferreo").Damage.Value, Is.EqualTo((Big)7), "this one did not change"); Assert.That((Of(old, "wr_hoja_sedienta").Growth, Of(old, "wr_hoja_sedienta").Damage.Value), Is.EqualTo((2, C("wr_hoja_sedienta").Damage.Value + 8)), "what it killed stays in it");
            Assert.That(old.Deck.Count, Is.EqualTo(run.Deck.Count));
        }

        [Test] public void AGameSavedWithMoreLifeThanTheCorazonDePiedraGivesNowStillLoads()
        {
            var run = new RunState(HeroKind.Warrior, 5, EnemyRoster.Expanded); run.AcquireRelic("stone_heart"); var save = run.CreateSave(); save.hp = 220; save.bigHp = ((Big)220).Save();
            var back = RunState.FromSave(save); Assert.That(back.Hp, Is.EqualTo(back.MaxHp)); Assert.That(back.MaxHp, Is.EqualTo(run.MaxHp));
        }
    }
}
