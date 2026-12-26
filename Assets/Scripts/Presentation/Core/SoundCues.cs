using System.Collections.Generic;
namespace LastWish.Presentation
{
    /// <summary>The combat feedback sounds a scene can wait for. <see cref="HeroAttack"/> is a blow of one of the hero's cards
    /// (her own weapon or spell); <see cref="Draw"/> is a card reaching the hand (its weight is its step in the draw);
    /// <see cref="Poison"/> and <see cref="SelfWound"/> are HP she loses to poison and to her own cards (not blows).</summary>
    public enum CombatCue { Attack, Hit, GuardHit, GuardBreak, EnemyGuard, Death, Buff, Debuff, Reaction, Block, HeroAttack, Draw, Poison, SelfWound, Burn }
    /// <summary>
    /// Sounds that wait for the frame they belong to: a blow on the attacker's strike frame, a kill on the blow that kills, a
    /// reaction on its clash. The scene's own clock drives them, so they pause with the scene and go with it. Cues due on the
    /// same frame play in the order they were added (a breaking shield before the wound). Named cues are per-enemy sounds
    /// (an enemy's strike, its death) with a cue to fall back on when they have no clips.
    /// </summary>
    public sealed class SoundCues
    {
        private struct Pending { public float At; public CombatCue Cue; public int Weight; public string Name; public string Fallback; }
        private readonly SoundPlayer sound;
        private readonly List<Pending> pending = new List<Pending>(32);
        private float clock;
        public SoundCues(SoundPlayer sound) { this.sound = sound; }
        public int Count => pending.Count;
        /// <summary>Play <paramref name="cue"/> in <paramref name="delay"/> seconds (now when it is 0 or less).</summary>
        public void Add(CombatCue cue, float delay, int weight = 0)
        {
            if (sound == null) return;
            if (!(delay > 0)) { Play(cue, weight); return; }
            pending.Add(new Pending { At = clock + delay, Cue = cue, Weight = weight });
        }
        /// <summary>Play the sound <paramref name="name"/> in <paramref name="delay"/> seconds; <paramref name="fallback"/> (a
        /// sound name, may be null) when it has no clips.</summary>
        public void AddNamed(string name, float delay, string fallback = null)
        {
            if (sound == null) return;
            if (!(delay > 0)) { sound.PlayNamed(name, fallback); return; }
            pending.Add(new Pending { At = clock + delay, Name = name, Fallback = fallback });
        }
        public void Update(float dt)
        {
            if (dt > 0) clock += dt;
            for (var i = 0; i < pending.Count;)
            {
                if (pending[i].At > clock) { i++; continue; }
                var p = pending[i]; pending.RemoveAt(i);
                if (p.Name != null) sound.PlayNamed(p.Name, p.Fallback);
                else Play(p.Cue, p.Weight);
            }
            if (pending.Count == 0) clock = 0;   // keeps the clock small
        }
        public void Clear() { pending.Clear(); clock = 0; }
        private void Play(CombatCue cue, int weight)
        {
            switch (cue)
            {
                case CombatCue.Attack: sound.PlayAttack(weight); break;
                case CombatCue.HeroAttack: sound.PlayHeroAttack(weight); break;
                case CombatCue.Hit: sound.PlayHit(weight); break;
                case CombatCue.GuardHit: sound.PlayGuardHit(); break;
                case CombatCue.GuardBreak: sound.PlayGuardBreak(); break;
                case CombatCue.EnemyGuard: sound.PlayEnemyGuard(); break;
                case CombatCue.Death: sound.PlayDeath(); break;
                case CombatCue.Buff: sound.PlayBuff(); break;
                case CombatCue.Debuff: sound.PlayDebuff(); break;
                case CombatCue.Reaction: sound.PlayReaction(); break;
                case CombatCue.Block: sound.PlayBlock(); break;
                case CombatCue.Draw: sound.PlayCardDraw(weight); break;
                case CombatCue.Poison: sound.PlayPoison(); break;
                case CombatCue.SelfWound: sound.PlaySelfWound(); break;
                case CombatCue.Burn: sound.PlayCardBurn(); break;   // the Fuego an enemy carries flares up
            }
        }
    }
}
