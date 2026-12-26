using System;
using System.Collections.Generic;
using System.Linq;

namespace LastWish.Domain
{
    /// <summary>A card asked the player to choose one of these cards; nothing else can be done until <see cref="CombatState.Choose"/>.</summary>
    public sealed class CardPick
    {
        /// <summary>The command that asks (Obra Maestra, Nudo en el Pañuelo, Brújula Vieja, Revolver la Ceniza, Cambiar de Arma).</summary>
        public CommandKind Kind { get; }
        public Big Amount { get; }
        public IReadOnlyList<CardDefinition> Options { get; }
        internal CardPick(CommandKind kind, Big amount, IReadOnlyList<CardDefinition> options) { Kind = kind; Amount = amount; Options = options; }
    }

    /// <summary>The cards of <see cref="StrategyContent"/> that ask the player to choose, and La Pícara's false copies. A card that resolves
    /// by itself (Déjà Vu, Huella Fantasma, the Reloj de Cuco) never asks: it takes the best option.</summary>
    public sealed partial class CombatState
    {
        private Queue<(CommandKind kind, Big amount)> asked = new Queue<(CommandKind, Big)>();
        private CardDefinition lastForgeable;
        private int signatures, autoPicks;

        /// <summary>The choice that waits (null: none).</summary>
        public CardPick Pick { get; private set; }
        /// <summary>A false copy: it leaves the fight when played.</summary>
        public bool IsForged(CardDefinition card) => card != null && fleeting.Contains(card);
        /// <summary>The card a Copia Barata would copy now (null: nothing played yet).</summary>
        public CardDefinition LastForgeable => lastForgeable;

        private bool ExecutePicks(CardCommand command, EnemyState enemy)
        {
            switch (command.Kind)
            {
                case CommandKind.CheapCopy: if (lastForgeable != null) ForgeCopy(lastForgeable, "forge_copy"); return true;
                case CommandKind.FalseSignature:
                    signatures++;
                    var models = hand.Where(Changeable).ToArray(); if (models.Length > 0) ForgeCopy(models[random.Next(models.Length)], "forge_copy"); return true;
                case CommandKind.Masterpiece: case CommandKind.Knot: case CommandKind.Compass: case CommandKind.StirAshes: case CommandKind.SwapWeapon: Ask(command.Kind, command.Amount); return true;
                default: return false;
            }
        }

        // ------------------------------------------------------------------ false copies
        private void ForgeCopy(CardDefinition of, string told, bool free = false)
        {
            if (hand.Count >= HandMaxSize) return;
            var copy = Hatched((free ? of.WithCost(0) : of).Copy()); copy.Origin = -1; fleeting.Add(copy); hand.Add(copy); drawnToHand++;
            Tell(told, null, 0, copy.Name); EffectVersion++;
        }

        /// <summary>Cards of the hand that repeat another one (each copy after the first), the one being shown or played aside.</summary>
        private int Twins(CardDefinition self) { var others = hand.Where(c => !ReferenceEquals(c, self)).Select(c => c.Id).ToArray(); return others.Length - others.Distinct().Count(); }

        /// <summary>Imprenta de Bolsillo: false copies go to the discard like any other card.</summary>
        private bool Reprinted()
        {
            if (!HasRelic("pocket_press")) return false;
            Tell("reprint"); return true;
        }

        // ------------------------------------------------------------------ choices
        private void Ask(CommandKind kind, Big amount)
        {
            if (autoPicks <= 0) { asked.Enqueue((kind, amount)); return; }
            var options = OptionsFor(kind, amount);
            if (options.Count > 0) Resolve(new CardPick(kind, amount, options), options.OrderByDescending(c => c.Rarity).ThenByDescending(c => c.Cost).First());
        }

        private List<CardDefinition> OptionsFor(CommandKind kind, Big amount)
        {
            switch (kind)
            {
                case CommandKind.Masterpiece: return hand.Where(Changeable).ToList();
                case CommandKind.Knot: return hand.Where(c => !borrowed.Contains(c)).ToList();
                case CommandKind.StirAshes: return hand.Count >= HandMaxSize ? new List<CardDefinition>() : exhausted.Where(c => Changeable(c) && c.Id != "m_revolver_la_ceniza").ToList();
                case CommandKind.SwapWeapon: return draw.Concat(discard).Where(c => StrategyContent.IsWeapon(c.Id)).ToList();
                case CommandKind.InflatePrice: case CommandKind.Devour: case CommandKind.PrintingPlate: case CommandKind.BlankCheck: case CommandKind.BlackMarket: case CommandKind.AltarGive: case CommandKind.AltarRaise: case CommandKind.Certify:
                    return BreakerOptions(kind, amount);
                default:
                    if (hand.Count >= HandMaxSize) return new List<CardDefinition>();
                    if (draw.Count == 0 && discard.Count > 0) { draw.AddRange(discard); discard.Clear(); Shuffle(); pendingDraws += OnReshuffle(); }
                    var pool = draw.Where(c => !c.PlayOnDraw).ToList(); var list = new List<CardDefinition>();
                    while (pool.Count > 0 && list.Count < amount) { var at = random.Next(pool.Count); list.Add(pool[at]); pool.RemoveAt(at); }
                    return list;
            }
        }

        /// <summary>The next choice that has something to choose from (a single option chooses itself).</summary>
        private void OpenPick()
        {
            foreach (var enemy in enemies) enemy.Fresh = false;
            while (Pick == null && asked.Count > 0)
            {
                if (Finished) { asked.Clear(); return; }
                var (kind, amount) = asked.Dequeue(); var options = OptionsFor(kind, amount);
                if (options.Count == 0) { Tell("no_options"); continue; }
                var pick = new CardPick(kind, amount, options);
                if (options.Count > 1) { Pick = pick; return; }
                Resolve(pick, options[0]); AfterChoice();
            }
        }

        /// <summary>The player chose <paramref name="option"/> of <see cref="Pick"/>.</summary>
        public bool Choose(int option)
        {
            if (Pick == null || option < 0 || option >= Pick.Options.Count) return false;
            uniqueEvents.Clear(); handChanges.Clear(); gilded.Clear(); freePlays = 0; ClearBlows(BlowPhase.Play);
            var pick = Pick; Pick = null;
            Resolve(pick, pick.Options[option]); AfterChoice(); OpenPick();
            return true;
        }

        private void Resolve(CardPick pick, CardDefinition card)
        {
            if (ResolveBreaker(pick, card)) { EffectVersion++; return; }
            switch (pick.Kind)
            {
                case CommandKind.Masterpiece:
                    for (var i = 0; i < hand.Count; i++)
                    {
                        if (ReferenceEquals(hand[i], card)) continue;
                        var copy = Hatched(card.Copy()); copy.Origin = -1; borrowed.Remove(hand[i]); jokers.Remove(hand[i]); fleeting.Add(copy); freeTurn.Add(copy); Transformed(copy); ReplaceInHand(i, copy);
                    }
                    Tell("masterpiece", null, hand.Count - 1, card.Name); break;
                case CommandKind.Knot:
                    var at = hand.IndexOf(card); if (at < 0) return;
                    hand.RemoveAt(at); var tied = Behind(card).WithCost(Behind(card).Cost - pick.Amount.Count(100)); jokers.Remove(card); if (fleeting.Contains(card)) fleeting.Add(tied);
                    knotted.Add(tied); Tell("knot", null, pick.Amount, card.Name); break;
                case CommandKind.Compass:
                    if (!draw.Remove(card)) return;
                    hand.Add(card); drawnToHand++; OnDraw(card); NotePileEmpty(); Tell("compass", null, 0, card.Name); break;
                case CommandKind.StirAshes:
                    if (!exhausted.Remove(card)) return;
                    hand.Add(card); drawnToHand++; NoteReturned(); Tell("stir_ashes", null, 0, card.Name); break;
                case CommandKind.SwapWeapon:
                    TakeFromPiles(card);
                    for (var thrown = Equip(card); thrown > 0; thrown--) { Tell("throw_weapon", null, pick.Amount); HitRandom(pick.Amount, "throw_weapon"); } break;
            }
            EffectVersion++;
        }

        /// <summary>What a card play leaves for the end, after a choice.</summary>
        private void AfterChoice()
        {
            var draws = pendingDraws; pendingDraws = 0; DrawCards(draws);
            SettleBreaker(); CheckRelicDeaths(); SpreadPoison(); NoteExhausts(); CheckWins();
            EnemyPatterns.ReactToDeaths(enemies); HandleEnemyDeaths(); EnsureTarget(); RefreshJokers(); EffectVersion++;
        }
    }
}
