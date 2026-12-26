using System.Collections.Generic;
using LastWish.Domain;

namespace LastWish.Presentation
{
    /// <summary>scenes/combat_reward_scene.py, redesigned 2026-11-08 as steps (<see cref="VictoryRewardScene"/>): the gold, then
    /// one of the offered cards (or none), then — after an elite — its relic, which you may take or leave.</summary>
    public sealed class CombatRewardScene : VictoryRewardScene
    {
        private readonly RewardStep cardStep, secondStep, relicStep;
        public RelicOffer Relic { get; }
        public CardDefinition ChosenCard { get; private set; }
        /// <summary>Every card taken: the chosen one, or the whole reward with Acaparar.</summary>
        public IReadOnlyList<CardDefinition> ChosenCards { get; private set; } = new List<CardDefinition>();
        private bool OnCards => CurrentStep != null && CurrentStep.Kind == RewardStepKind.Card;
        /// <summary>The elite's relic was taken (it is optional since 2026-11-08).</summary>
        public bool TookRelic { get; private set; }

        /// <summary>The rarity chip under each offered card (layout tests).</summary>
        public IReadOnlyList<RectF> RarityTags => OnCards ? Layout().RarityTags : (IReadOnlyList<RectF>)new List<RectF>();
        /// <summary>Where each offered card is drawn now (lifted when hovered or picked).</summary>
        public IReadOnlyList<RectF> CardRects
        {
            get
            {
                var list = new List<RectF>();
                if (OnCards) for (var i = 0; i < Layout().Cards.Count; i++) list.Add(CardRect(i));
                return list;
            }
        }
        public RectF? SkipRect => Layout().HasSecondary ? Layout().Secondary : (RectF?)null;
        public RectF PrimaryRect => Layout().Primary;

        public CombatRewardScene(GameContext game, RunState run, Big goldEarned, List<OfferedCard> cards, RelicOffer relic = null, bool elite = false, bool takesAll = false, List<OfferedCard> second = null)
            : base(game, run, elite || relic != null ? VictoryKind.Elite : VictoryKind.Combat, goldEarned, cards, relic != null ? new List<RelicOffer> { relic } : null)
        {
            Relic = relic; TakesAllCards = takesAll;
            cardStep = AddStep(RewardStepKind.Card, "Carta");
            if (second != null && second.Count > 0) { secondStep = AddStep(RewardStepKind.Card, "Otra carta"); secondStep.Offer = second; }
            if (relic != null) relicStep = AddStep(RewardStepKind.Relic, "Reliquia");
            Start();
        }

        protected override void StepFinished(RewardStep step)
        {
            if (step == cardStep || step == secondStep && step != null)
            {
                var chosen = step.State == RewardStepState.Done ? step.Card : null;
                var taken = new List<CardDefinition>(ChosenCards);
                if (chosen != null) { if (TakesAllCards) foreach (var c in cards) taken.Add(c.Card); else taken.Add(chosen); }
                ChosenCard = ChosenCard ?? chosen; ChosenCards = taken;
            }
            else if (step == relicStep) TookRelic = step.State == RewardStepState.Done && step.Relic != null;
        }
    }

    /// <summary>scenes/boss_reward_scene.py, redesigned 2026-11-08 as steps (<see cref="VictoryRewardScene"/>): the gold, the epic
    /// pack (opened by the scene manager, which calls <see cref="PackDone"/> when it closes) and one of the boss relics, or none.</summary>
    public sealed class BossRewardScene : VictoryRewardScene
    {
        private readonly RewardStep relicStep;
        public bool OpenPackRequested { get; set; }
        public RelicOffer ChosenRelic { get; private set; }
        public RectF PrimaryRect => Layout().Primary;
        public RectF? SkipRect => Layout().HasSecondary ? Layout().Secondary : (RectF?)null;

        public BossRewardScene(GameContext game, RunState run, Big goldEarned, List<RelicOffer> relics)
            : base(game, run, VictoryKind.Boss, goldEarned, null, relics)
        {
            AddStep(RewardStepKind.Pack, "Sobre épico");
            relicStep = AddStep(RewardStepKind.Relic, "Reliquia");
            Start();
        }

        protected override void RequestPack() => OpenPackRequested = true;

        /// <summary>The epic pack closed: <paramref name="kept"/> are the cards kept from it (none = skipped).</summary>
        public void PackDone(IReadOnlyList<CardDefinition> kept = null) => ReturnFromPack(kept);

        protected override void StepFinished(RewardStep step)
        {
            if (step == relicStep) ChosenRelic = step.State == RewardStepState.Done ? step.Relic : null;
        }
    }
}
