using System;
using System.Collections.Generic;
using System.Linq;
namespace LastWish.Domain
{
    public enum ChromaKind { None, Golden, Diamond }
    public sealed class OwnedRelic
    {
        public RelicDefinition Definition { get; }
        public ChromaKind Chroma { get; private set; }
        public int Multiplier => (int)Chroma + 1;
        /// <summary>A relic fusion raises its chroma (never lowers it). A spent Ankh or Escudo Espectral gets back the uses the new
        /// chroma adds; a spent Vale de Descuento stays spent.</summary>
        internal void Promote(ChromaKind chroma)
        {
            if ((int)chroma <= (int)Chroma) return;
            Chroma = chroma;
            if (!Active && TimesTriggered < Multiplier && (Definition.Tag == "ankh" || Definition.Tag == "spectral_shield")) Active = true;
        }
        public bool Active { get; private set; } = true;
        public int TimesTriggered { get; private set; }
        public OwnedRelic(RelicDefinition definition, ChromaKind chroma = ChromaKind.None)
        { Definition = definition ?? throw new ArgumentNullException(nameof(definition)); if (!Enum.IsDefined(typeof(ChromaKind), chroma)) throw new ArgumentOutOfRangeException(); Chroma = chroma; }
        public void Restore(bool active, int uses)
        { if (uses < 0) throw new ArgumentOutOfRangeException(); Active = active; TimesTriggered = uses; }
        internal void SpendCharge() { TimesTriggered++; if (TimesTriggered >= Multiplier) Active = false; }
        /// <summary>One of the lives of the Gato de Nueve Vidas is spent: they are for the whole run.</summary>
        internal void SpendLife(int lives) { TimesTriggered++; if (TimesTriggered >= lives * Multiplier) Active = false; }
        internal OwnedRelic Clone() { var copy = new OwnedRelic(Definition, Chroma); copy.Restore(Active, TimesTriggered); return copy; }
    }
    public sealed partial class CombatState
    {
        private Dictionary<string, List<OwnedRelic>> relicsByTag = new Dictionary<string, List<OwnedRelic>>();
        private Big manaMaximum;
        public Big ManaMaximum => manaMaximum;
        public Big HpLostCombat { get; private set; }
        private int RelicPower(string tag, int amount = 1)
        {
            if (!relicsByTag.TryGetValue(tag, out var items)) return 0;
            long total = 0; foreach (var relic in items) if (relic.Active) total += (long)amount * relic.Multiplier;
            return Few(total);
        }
        private bool HasRelic(string tag) => RelicPower(tag) > 0;
        private void BindRelics(IEnumerable<OwnedRelic> relics)
        {
            if (relics == null) return;
            foreach (var relic in relics)
            {
                if (relic == null) throw new ArgumentException("Null relic");
                var tag = relic.Definition.Tag;
                if (!relicsByTag.TryGetValue(tag, out var group)) relicsByTag[tag] = group = new List<OwnedRelic>();
                group.Add(relic);
            }
            LearnRules();
        }
        private bool Revive()
        {
            if (Hp > 0) return false;
            if (CheatDeath()) return true;
            foreach (var tag in new[] { "spectral_shield", "ankh" })
                if (relicsByTag.TryGetValue(tag, out var relics))
                    foreach (var relic in relics) if (relic.Active)
                    { relic.SpendCharge(); Hp = tag == "ankh" ? Hero.MaxHp : Num.Max(1, Hero.MaxHp / 2); return true; }
            return false;
        }
        private void StartingRelics()
        {
            GainStrength(RelicPower("scar", 2)); AddBlock(RelicPower("war_bracer", 20)); AddBlock(RelicPower("anchor", 10));
        }
        private bool BlocksDebuff(StatusKind kind, Big amount, EnemyState from) => DollTakes(from, new StatusAmount(kind, amount)) || BlocksDebuff(kind);
        private bool BlocksDebuff(StatusKind status)
        {
            if (HasRelic("panacea")) { GainStrength(RelicPower("panacea", 2)); return true; }
            if (status == StatusKind.Poison && HasRelic("antidote")) return true;
            if (debuffsIgnored < RelicPower("monk_wraps", 2)) { debuffsIgnored++;return true; }
            return false;
        }
    }
}
