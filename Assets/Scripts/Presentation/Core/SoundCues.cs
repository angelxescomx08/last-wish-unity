using System.Collections.Generic;

namespace LastWish.Presentation
{
    /// <summary>The combat feedback sounds a scene can wait for.</summary>
    public enum CombatCue { Attack, Hit, GuardHit, GuardBreak, EnemyGuard, Death, Buff, Debuff, Reaction, Block }

    /// <summary>
    /// Sounds that wait for the frame they belong to: a blow on the attacker's strike frame, a kill on the blow that kills, a
    /// reaction on its clash. The scene's own clock drives them, so they pause with the scene and go with it. Cues due on the
    /// same frame play in the order they were added (a breaking shield before the wound).
    /// </summary>
    public sealed class SoundCues
    {
        private struct Pending { public float At; public CombatCue Cue; public int Weight; }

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

        public void Update(float dt)
        {
            if (dt > 0) clock += dt;
            for (var i = 0; i < pending.Count;)
            {
                if (pending[i].At > clock) { i++; continue; }
                var p = pending[i]; pending.RemoveAt(i);
                Play(p.Cue, p.Weight);
            }
            if (pending.Count == 0) clock = 0;   // keeps the clock small
        }

        public void Clear() { pending.Clear(); clock = 0; }

        private void Play(CombatCue cue, int weight)
        {
            switch (cue)
            {
                case CombatCue.Attack: sound.PlayAttack(weight); break;
                case CombatCue.Hit: sound.PlayHit(weight); break;
                case CombatCue.GuardHit: sound.PlayGuardHit(); break;
                case CombatCue.GuardBreak: sound.PlayGuardBreak(); break;
                case CombatCue.EnemyGuard: sound.PlayEnemyGuard(); break;
                case CombatCue.Death: sound.PlayDeath(); break;
                case CombatCue.Buff: sound.PlayBuff(); break;
                case CombatCue.Debuff: sound.PlayDebuff(); break;
                case CombatCue.Reaction: sound.PlayReaction(); break;
                case CombatCue.Block: sound.PlayBlock(); break;
            }
        }
    }
}
