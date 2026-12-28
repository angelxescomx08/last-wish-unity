using System;
using System.Linq;
using System.Collections.Generic;
namespace LastWish.Domain
{
    public sealed partial class CombatState
    {
        private CardDefinition resolvingCard;
        private uint resolvingMask;
        private int attacksPlayed, skillsPlayed, combosPlayed, spoilsPlayed, voidsTurn, voidsCombat, enduresCombat;
        private Big storedMana, turnAttackBonus, bonusAttack, stairCost = -1;
        private int stairLength, clockUses, daggersDrawn;
        private bool attackPlayedCombat, skillPlayedCombat, furyAttackDone, stairDone, manaVialUsed, healDrawUsed;
        private bool ringUsed, mistUsed, firstHitTaken, reshuffled, lensUsed, hpLossDrawUsed, lastBreathUsed, hitLastEnemyTurn;
        private bool luckyCoinUsed;
        private int debuffsIgnored;
        /// <summary>Maestra de Dagas: every Daga Oculta leaves the next ones sharper.</summary>
        private Big daggerEdge;
        private EnemyState lastRandomTarget;
        private int elementMask;
        private HashSet<EnemyState> markedSeen = new HashSet<EnemyState>();
        private HashSet<EnemyState> checkedDeaths = new HashSet<EnemyState>();
        private static bool HasKeyword(CardDefinition card, EffectCondition condition) =>
            card.Effects != null && card.Effects.Any(e => e.Condition == condition)
            || condition == EffectCondition.Combo && card.ComboBlock > 0
            || condition == EffectCondition.Endure && card.EndureStrength > 0;
        private bool KeywordResolved(EffectCondition condition) => resolvingCard != null && HasKeyword(resolvingCard, condition) && (resolvingMask & 1u << (int)condition) != 0;
        private Big MainRelicDamage(int target)
        {
            Big bonus = turnAttackBonus + RelicPower("fire_orb", 4) + bonusAttack;
            var card = resolvingCard;
            if (card == null) return Saturate(bonus);
            bonus += StrategyDamage(card, target);
            if (card.IsAttack)
            {
                bonus += CharmDamage();   // Talismán Cosido in the hand
                if (!attackPlayedCombat) bonus += RelicPower("whetstone", 22);
                if (Turn == 3) bonus += RelicPower("war_horn", 10);
                if (Turn % 2 == 0) bonus += RelicPower("pendulum", 4);
                if (Hp * 2 < Hero.MaxHp) bonus += RelicPower("berserker_helm", 10);
                bonus += Block * RelicPower("molten_iron");
                if (KeywordResolved(EffectCondition.Fury) && !furyAttackDone) bonus += RelicPower("notched_axe", 24);
            }
            if (target >= 0 && enemies[target].Block > 0) bonus += RelicPower("breach_spear", 6);
            if (card.Upgraded) bonus += RelicPower("touchstone", 9);
            if (KeywordResolved(EffectCondition.Combo))
            { bonus += RelicPower("duelist_scarf", 4); if (combosPlayed >= 2) bonus += RelicPower("harlequin_mask", 12); }
            return Saturate(bonus);
        }
        private Big MainRelicBlock()
        {
            Big bonus = 0;
            if (Turn == 1) bonus += RelicPower("oil_lamp", 7);
            if (Turn % 2 == 1) bonus += RelicPower("pendulum", 4);
            bonus += Num.Max(0, Hero.MaxHp - Hp) / 10 * RelicPower("dented_plate");
            bonus += Strength * RelicPower("champion_belt");
            if (resolvingCard != null)
            {
                if (HasKeyword(resolvingCard, EffectCondition.Endure)) bonus += RelicPower("wristguard", 9);
                if (resolvingCard.Upgraded) bonus += RelicPower("touchstone", 9);
                if (KeywordResolved(EffectCondition.Combo)) bonus += RelicPower("duelist_scarf", 4);
                bonus += LegendBlock(resolvingCard);
            }
            return Saturate(bonus);
        }
        private void CombatStartRelics()
        {
            StartRelicEffects();
            var innate=draw.Where(c=>c.Innate).ToArray();draw.RemoveAll(c=>c.Innate);draw.AddRange(innate);
        }
        /// <summary>What the relics do when the fight begins (the Caja de Música does it again on turn 3).</summary>
        private void StartRelicEffects()
        {
            StartingRelics();
            var alive = enemies.Where(e => e.Alive).ToArray();
            if (alive.Length > 0)
            {
                alive.OrderByDescending(e=>e.Hp).First().Statuses.Add(StatusKind.Weak, RelicPower("votive_candle", 3));
                foreach (var enemy in alive) enemy.Statuses.Add(StatusKind.Vulnerable, RelicPower("shackle", 3));
                var normals=alive.Where(e=>!e.Definition.Boss&&!e.Definition.Elite).ToArray();
                if (HasRelic("frost_amulet")) foreach (var normal in normals) Freeze(normal,1);
                if (HasRelic("willow_wand")) foreach (var wet in alive) ApplyElement(enemies.IndexOf(wet),ElementKind.Water,RelicPower("willow_wand",3));
                alive.OrderBy(e=>e.Hp).First().Statuses.Add(StatusKind.Marked,RelicPower("folding_knife",9));
            }
            HealHero(Hero.MaxHp * RelicPower("phoenix_feather") / 4);
            HealHero(RelicPower("antidote",4));
            if (Hp >= Hero.MaxHp && HasRelic("blood_skin")) { Hp -= Num.Min(5,Hp-1); GainStrength(RelicPower("blood_skin",4)); }
            var curse=RelicPower("cursed_contract");
            if (curse > 0) { manaMaximum=Saturate(manaMaximum+2*curse); Mana=ManaMaximum; SpawnStatusCards(new StatusCardSpawn("status_herida",curse,"draw")); }
            HideDaggers(RelicPower("dagger_pouch",4));
            HideDaggers(RelicPower("juggler_sheath",4)); StartRelicsBreaker(); crucibleCharges=Few((long)crucibleCharges+RelicPower("crucible"));
        }
        /// <summary>What a Daga Oculta does.</summary>
        public const int DaggerDamage = 9;
        public const string DaggerId = "t_daga_oculta";
        private void DaggerHit()
        {
            var alive=enemies.Where(e=>e.Alive).ToArray();
            if(alive.Length>0)
            {
                if (ThrowMaster()) { daggersDrawn++; HideDaggers(daggersOnDraw); return; }   // Daga Madre
                var enemy=alive[random.Next(alive.Length)];
                Big damage=DaggerDamage+RelicPower("sharp_sheath",5)+(daggersDrawn==0?RelicPower("pocket_sharpener",12):0);
                damage+=enemy.Statuses[StatusKind.Poison]*RelicPower("fox_tail")+daggerEdge;daggerEdge+=daggersOnDraw+sharperDaggers;
                if (HasRelic("obsidian_dagger")) damage = Multiplied(damage + Strength, ObsidianForce());   // Daga de Obsidiana
                if (mothers > 0) { daggersKept++; daggerSum += damage; }
                Throw(enemy,damage,DaggerId);
                var twins=RelicPower("twin_daggers");var others=enemies.Where(e=>e.Alive&&e!=enemy).ToArray();
                if(twins>0&&others.Length>0)Throw(others[random.Next(others.Length)],damage*twins,DaggerId,true);
            }
            daggersDrawn++;HideDaggers(daggersOnDraw);Wake(When.Dagger);
        }
        private void OpeningHandRelics()
        {
            for (var k=0;k<RelicPower("d20",3);k++)
            { var options=Enumerable.Range(0,hand.Count).Where(i=>hand[i].Chroma==ChromaKind.None&&!hand[i].Id.StartsWith("status_")).ToArray();if(options.Length>0) { var index=options[random.Next(options.Length)];hand[index]=hand[index].WithChroma(ChromaKind.Golden); } }
            LocketDaggers();
            var marble=RelicPower("marble_bag"); if (marble > 0 && DiscardRandom()!=null) { AddBlock(8*marble);DrawCards(marble); }
        }
        /// <summary>Medallón Singular: a Daga Oculta to throw by hand, every turn.</summary>
        private void LocketDaggers()
        { if(singularDeck) for(var i=0;i<RelicPower("singular_locket")&&hand.Count<10;i++) hand.Add(new CardDefinition("t_daga_oculta","Daga Oculta",0,0,0,kind:CardKind.Attack)); }
        private void EndTurnRelics()
        {
            if (hand.Count == 0) AddBlock(RelicPower("spider_thread",24));
            if (cardsPlayed >= 3) AddBlock(RelicPower("sandbag",5));
            if (cardsPlayed == 2) AddBlock(RelicPower("chess_piece",12));
            if (attacksPlayed > 0 && attacksPlayed == skillsPlayed) AddBlock(RelicPower("balance_bracelet",14));
            AddBlock(Mana*RelicPower("empty_bowl",6));
            if (Mana > 0 && HasRelic("arcane_battery")) storedMana=Saturate(Mana+RelicPower("arcane_battery"));
            if (HpLostThisTurn > 0) HealHero(RelicPower("field_bandage",3));
            if (Block == 0) AddBlock(RelicPower("ragged_cape",7));
            if (Block > 0 && HasRelic("legion_banner"))
            {
                Big incoming=0; foreach(var enemy in enemies) if(enemy.Alive && enemy.Intent.Kind==IntentKind.Attack) incoming+=enemy.HitDamage(HeroStatuses)*Num.Max(1,enemy.Intent.Hits);
                if (Block >= incoming) GainStrength(RelicPower("legion_banner",3));
            }
            EndTurnSynergyRelics();
        }
        private void ResetRelicTurn()
        {
            attacksPlayed=skillsPlayed=combosPlayed=spoilsPlayed=voidsTurn=stairLength=elementMask=0; turnAttackBonus=0;
            stairCost=-1; furyAttackDone=stairDone=manaVialUsed=healDrawUsed=ringUsed=mistUsed=hpLossDrawUsed=luckyCoinUsed=crownUsed=reshuffled=lensUsed=lastBreathUsed=false; clockUses=keysUsed=phoenixUsed=dollsUsed=inksPlayed=0;tabUsed=false;
            lastRandomTarget=null;
        }
        private int StartTurnRelics()
        {
            Mana=Saturate(Mana+storedMana); storedMana=0;
            if (Turn <= ComboContent.SandTurns) GainManaOver(RelicPower("counted_sand"));
            if (Block == 0) turnAttackBonus=RelicPower("brazier",5);
            for (var i=0;i<RelicPower("racing_heart");i++) GainStrength(Num.Max(1,Strength/2));   // Corazón Desbocado: it beats faster every turn
            HealHero(RelicPower("titan_heart",3));
            return (Turn % 3 == 0 ? RelicPower("hourglass",2) : 0) + RelicPower("upside_candle");
        }
        private bool ClearMarked(EnemyState enemy)
        {
            if (enemy.Statuses[StatusKind.Marked] <= 0) { markedSeen.Remove(enemy); return false; }
            return !HasRelic("black_silk");   // Hilo de Seda Negra: the mark stays for the whole fight
        }
        private Big ElementBonus(CardDefinition card, ElementKind element)
        {
            var tag=element==ElementKind.Fire?"tinder":element==ElementKind.Water?"seashell":element==ElementKind.Earth?"pumice":"griffin_feather";
            elementMask |= 1 << (int)element;
            return RelicPower(tag,2)+(card.Cost==0?RelicPower("pointy_hat",2):0);
        }
        private void AfterPlayRelics(int target, Big cost)
        {
            var card=resolvingCard;
            var combo=KeywordResolved(EffectCondition.Combo); var spoil=KeywordResolved(EffectCondition.Spoil);
            var fury=KeywordResolved(EffectCondition.Fury);var endure=KeywordResolved(EffectCondition.Endure);var empty=KeywordResolved(EffectCondition.Void);
            if (combo) { AddBlock(RelicPower("evasion_brooch",4)); HitRandom(RelicPower("throwing_knife",8),"throwing_knife"); }
            if (spoil) { AddBlock(RelicPower("rag_sack",5)); if (spoilsPlayed==0) DrawCards(RelicPower("grappling_hook")); }
            if (card.IsAttack && attacksPlayed==0) HealHero(RelicPower("iron_fang",2));
            if (fury) GainStrength(RelicPower("torn_banner"));
            CheckRelicDeaths(); SpreadPoison();
            if (card.IsAttack) { attackPlayedCombat=true; if(fury) furyAttackDone=true; }
            if (card.Kind==CardKind.Skill) { skillPlayedCombat=true; skillsPlayed++; }
            if (combo) { if(combosPlayed==0) PoisonEnemy(enemies[target],RelicPower("poisoned_scarf",3)); combosPlayed++; }
            if (endure && ++enduresCombat%2==0) GainStrength(RelicPower("war_drum",2));
            if (empty)
            {
                if(voidsTurn==0) AddBlock(RelicPower("water_clock",9)); voidsTurn++;voidsCombat++;
                if(voidsCombat%2==0) pendingDraws+=RelicPower("blank_grimoire");
                if(card.Cost>=2) GainMana(RelicPower("lesser_fount"));
            }
            if (spoil && !mistUsed && HasRelic("mist_flask"))
            { mistUsed=true;foreach(var enemy in enemies) if(enemy.Alive) enemy.Statuses.Add(StatusKind.Weak,RelicPower("mist_flask")); }
            stairLength=stairLength>0 && cost==stairCost+1?stairLength+1:1;stairCost=cost;
            if(stairLength>=3&&!stairDone&&HasRelic("stairway")) { stairDone=true;var n=RelicPower("stairway",5);bonusAttack=Saturate(bonusAttack+n);bonusDexterity=Saturate(bonusDexterity+n); }
            var played=cardsPlayed+1;
            if(played>=3&&Mana==0&&!manaVialUsed&&HasRelic("mana_vial")) { manaVialUsed=true;GainMana(RelicPower("mana_vial",2)); }
            if(played%4==0&&HasRelic("stolen_watch")) nextDiscount=99;
            if(!ringUsed&&HasRelic("ring_of_four")&&Bits(elementMask)>=3) { ringUsed=true;manaMaximum=Saturate(manaMaximum+RelicPower("ring_of_four"));pendingDraws+=RelicPower("ring_of_four",2); }
            var draws=pendingDraws;pendingDraws=0;DrawCards(draws);
            if(card.IsAttack) attacksPlayed++;if(spoil)spoilsPlayed++;
        }
        /// <param name="later">The enemies' turn: the mana a death pays waits for hers.</param>
        private void CheckRelicDeaths(bool later = false)
        {
            foreach(var enemy in enemies) if(!enemy.Alive&&checkedDeaths.Add(enemy))
            { lastFallen=enemy;RaiseFallen(enemy);Wake(When.Kill,default,enemy);HealHero(RelicPower("dandelion",5));GainStrength(RelicPower("fang_necklace",3));if(enemy.Statuses[StatusKind.Poison]>0&&HasRelic("thief_king_crown")) { var loot=RelicPower("thief_king_crown",2);if(later)storedMana=Saturate(storedMana+loot);else GainManaOver(loot);pendingDraws=Few(pendingDraws+loot); } }
        }
        private void PoisonEnemy(EnemyState enemy, Big amount)
        { amount=Everything(amount);if(amount>0)amount+=RelicPower(LegendContent.SnakeOil,2);if(enemy==null||!enemy.Alive||amount<=0)return; if(enemy.Statuses[StatusKind.Marked]>0)amount=Saturate(amount*(1+RelicPower("scorpion_venom",2)));enemy.Statuses.Add(StatusKind.Poison,amount); }
        private void SpreadPoison()
        {
            var multiplier=RelicPower("viper_fang");if(multiplier<=0)return;
            foreach(var enemy in enemies) if(!enemy.Alive&&enemy.Statuses[StatusKind.Poison]>0)
            { var stacks=enemy.Statuses[StatusKind.Poison];enemy.Statuses.Remove(StatusKind.Poison);foreach(var other in enemies)if(other.Alive)other.Statuses.Add(StatusKind.Poison,Saturate(stacks*multiplier)); }
        }
        private void AfterCompletedPlay()
        {
            CheckRelicDeaths();SettlePickpocket();
            if(clockUses<RelicPower("broken_clock")&&Mana==0&&hand.Count>0) { clockUses++;RefillMana(); }
        }
        private Big RelicIncomingDamage(Big damage, EnemyState attacker)
        {
            if (damage>0)
            {
                if(!firstHitTaken) { firstHitTaken=true;damage=Num.Max(0,damage-RelicPower("white_flag",12)); }
                if(Turn==1&&HasRelic("capuche")) damage/=2;
            }
            attacker.Damage(RelicPower("thorn_crown",7));return LegendIncoming(damage);
        }
        private int OnReshuffle()
        { Wake(When.Shuffle); AddBlock(RelicPower("tidy_pile",12));var wheel=RelicPower("perpetual_wheel",2);GainManaOver(RelicPower("perpetual_wheel"));if(reshuffled)return wheel;reshuffled=true;return Few((long)wheel+RelicPower("magic_deck",2)); }
    }
}
