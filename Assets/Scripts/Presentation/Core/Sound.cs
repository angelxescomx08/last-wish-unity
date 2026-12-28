using System;
using LastWish.Domain;
using System.Collections.Generic;

namespace LastWish.Presentation
{
    /// <summary>What the presentation needs from an audio backend.</summary>
    public interface IAudioBackend
    {
        /// <summary>Number of loaded variants of an effect (0 when missing).</summary>
        int Variants(string name);
        /// <summary>Voices currently playing effects.</summary>
        int BusyVoices { get; }
        bool Play(string name, int variant, float volume);
        /// <summary>Fade out (a few ms, no click) every voice playing this effect.</summary>
        void Stop(string name);
        /// <summary>Play music track <paramref name="track"/> (<see cref="MusicTracks"/>), crossfading from the one playing;
        /// <paramref name="resume"/> picks it up where it was left.</summary>
        void PlayMusic(string track, float volume, bool resume);
        void StopMusic();
        void SetMusicVolume(float volume);
        /// <summary>Milliseconds since start (pygame.time.get_ticks).</summary>
        long Ticks { get; }
    }

    /// <summary>infrastructure/audio.SoundPlayer: one shared instance; voice limit, repeat gaps, important cues wait.
    /// Effects with ordered variants (a rising crank, one stinger per rarity) are picked by step instead of round-robin.</summary>
    public sealed class SoundPlayer
    {
        /// <summary>Every effect the backend loads: Game/Audio/&lt;name&gt;_0.wav, _1… up to the first missing variant.
        /// Per-enemy sounds (Enemies/&lt;sheet&gt;_&lt;animation&gt;, Enemies/&lt;sheet&gt;_death) are not listed: the backend loads
        /// them the first time they are asked for (<see cref="Preload"/>).</summary>
        public static readonly string[] Effects = {
            "card", "attack", "block", "death", "end_turn", "hit", "win", "nav", "confirm", "cancel", "purchase", "open_pack", "reward", "error", "travel",
            "card_lift", "card_play", "card_draw", "card_burn", "card_ash", "attack_warrior", "attack_rogue", "attack_mage", "poison", "self_wound",
            "guard_hit", "guard_break", "enemy_guard", "buff", "debuff", "reaction", "upgrade_cast", "upgrade", "fusion_swirl", "fusion",
            "gacha_coin_toss", "gacha_coin_slot", "gacha_churn", "gacha_crank", "gacha_zap", "gacha_tease", "gacha_thunk", "gacha_pop",
            "gacha_bounce", "gacha_hop", "gacha_wobble", "gacha_open", "gacha_tier", "gacha_golden", "gacha_keep", "gacha_stash", "gacha_dust", "camp_fire", "camp_rest" };
        private const int MaxVoices = 3, RepeatGap = 80;
        /// <summary>The gachapón show layers a churn, ratchet ticks and stingers, so its cues may use more voices.</summary>
        public const int GachaVoices = 6;
        /// <summary>Combat feedback lands on the strike frames (several blows, a shield and a kill can overlap), so it may use
        /// more voices than the menus.</summary>
        public const int CombatVoices = 5;
        private static readonly HashSet<string> Combat = new HashSet<string> {
            "attack", "hit", "block", "death", "guard_hit", "guard_break", "enemy_guard", "buff", "debuff", "reaction",
            "attack_warrior", "attack_rogue", "attack_mage", "card_lift", "card_play", "card_draw", "card_burn", "card_ash", "poison", "self_wound" };
        /// <summary>Folder of the per-enemy sounds (combat voices too).</summary>
        public const string EnemyPrefix = "Enemies/";
        /// <summary>Gain of the small electric arcs (the big Épica+ arcs play at full gain).</summary>
        public const float SmallZapGain = .55f;
        private static readonly Dictionary<string, int> Gaps = new Dictionary<string, int> {
            { "nav", 120 }, { "error", 300 }, { "gacha_crank", 30 }, { "gacha_zap", 110 }, { "gacha_bounce", 60 }, { "card_draw", 60 }, { "card_lift", 60 } };
        private static readonly HashSet<string> Important = new HashSet<string> { "win", "purchase", "open_pack", "reward", "travel", "gacha_tier", "gacha_stash" };
        /// <summary>Garnish keeps the usual voice limit, so it never crowds out the main cues.</summary>
        private static readonly HashSet<string> Garnish = new HashSet<string> { "gacha_zap" };
        private readonly IAudioBackend backend;
        private readonly Dictionary<string, int> nextVariant = new Dictionary<string, int>(), nextTake = new Dictionary<string, int>();
        private readonly Dictionary<string, long> lastPlayed = new Dictionary<string, long>();
        private (string name, int variant, float gain, long at)? pending;
        private bool musicStarted;
        public float SfxVolume { get; private set; }
        public float MusicVolume { get; private set; }

        public SoundPlayer(IAudioBackend backend, float sfxVolume = .7f, float musicVolume = .35f)
        { this.backend = backend; SfxVolume = Volume(sfxVolume); MusicVolume = Volume(musicVolume); }

        private static float Volume(float v) => float.IsNaN(v) || float.IsInfinity(v) ? 0f : Math.Max(0f, Math.Min(1f, v));

        public void SetVolumes(float sfx, float music)
        {
            SfxVolume = Volume(sfx); MusicVolume = Volume(music);
            if (SfxVolume == 0) pending = null;
            backend?.SetMusicVolume(MusicVolume);
        }

        /// <summary>The music track that should be playing (set every frame by the scene manager, <see cref="MusicTracks.For"/>).</summary>
        public string MusicTrack { get; private set; } = MusicTracks.Menu;

        public void StartMusic()
        {
            if (musicStarted || backend == null) return;
            backend.PlayMusic(MusicTrack, MusicVolume, MusicTracks.Resumes(MusicTrack)); musicStarted = true;
        }
        public void StopMusic() { if (musicStarted) backend?.StopMusic(); musicStarted = false; pending = null; }

        /// <summary>Switch to <paramref name="track"/> (a crossfade); nothing happens while it is already the one playing.</summary>
        public void SetMusic(string track)
        {
            if (string.IsNullOrEmpty(track) || track == MusicTrack) return;
            MusicTrack = track;
            if (musicStarted) backend?.PlayMusic(track, MusicVolume, MusicTracks.Resumes(track));
        }

        public void Update()
        {
            if (pending == null || backend == null) return;
            var now = backend.Ticks;
            var (name, variant, gain, at) = pending.Value;
            if (now - at > 1000 || TryPlay(name, variant, gain, now)) pending = null;
        }

        public void PlayCard() => Play("card");
        /// <summary>A card is picked up from the hand to drag it or aim with it.</summary>
        public void PlayCardLift() => Play(Has("card_lift") ? "card_lift" : "confirm");
        /// <summary>A card is played from the hand (thrown onto the field).</summary>
        public void PlayCardPlay() => Play(Has("card_play") ? "card_play" : "card");
        /// <summary>Card <paramref name="step"/> (0, 1, 2…) of one draw reaches the hand; the pitch climbs with the step.</summary>
        public void PlayCardDraw(int step) => PlayStep("card_draw", step, 5);
        /// <summary>The purge: the card burns to ash (lasts the burn); in a fight, the Fuego of an enemy burns it.</summary>
        /// <summary>A card goes up in flames: a short breath of fire (the Fuego of an enemy keeps <see cref="PlayCardBurn"/>).</summary>
        public void PlayCardAsh() => Play(Has("card_ash") ? "card_ash" : Has("card_burn") ? "card_burn" : "death");
        public void PlayCardBurn() => Play(Has("card_burn") ? "card_burn" : "death");
        /// <summary>Skipping the burn cuts its sound with a short fade.</summary>
        public void StopCardBurn() => Stop("card_burn");

        /// <summary>The hero's own blows (attack_warrior, attack_rogue, attack_mage; set by the combat scene), the generic
        /// attack when that set has no clips.</summary>
        public string HeroAttack { get; set; }
        /// <summary>A blow of one of the hero's cards landing; same weights as <see cref="PlayAttack(int)"/>.</summary>
        public void PlayHeroAttack(int weight) => PlayWeighted(Has(HeroAttack) ? HeroAttack : "attack", weight);
        /// <summary>A named sound (a per-enemy one), or <paramref name="fallback"/> when it has no clips.</summary>
        public void PlayNamed(string name, string fallback = null)
        {
            if (Has(name)) Play(name);
            else if (fallback != null) Play(fallback);
        }
        /// <summary>Whether <paramref name="name"/> has clips (asking loads them).</summary>
        public bool Has(string name) => backend != null && !string.IsNullOrEmpty(name) && backend.Variants(name) > 0;
        /// <summary>Load these sounds now (an enemy's sounds when its fight starts), so the first blow does not wait for the disk.</summary>
        public void Preload(IEnumerable<string> names) { if (backend != null) foreach (var n in names) backend.Variants(n); }
        public void PlayAttack() => PlayAttack(0);
        public void PlayBlock() => Play("block");
        public void PlayDeath() => Play("death");
        public void PlayEndTurn() => Play("end_turn");
        public void PlayHit() => PlayHit(0);

        // Combat feedback (Tools/PixelLab/pixellab_sfx.py builds every clip). The combat screen plays them on the frame the
        // blow lands (SoundCues).
        /// <summary>The hero's blow landing on an enemy; <paramref name="weight"/> 0 light, 1 medium, 2 heavy (<see cref="BlowWeight"/>).</summary>
        public void PlayAttack(int weight) => PlayWeighted("attack", weight);
        /// <summary>The hero losing HP to a blow; same weights.</summary>
        public void PlayHit(int weight) => PlayWeighted("hit", weight);
        /// <summary>The hero loses HP to poison (a sizzle, not a blow); the light wound when it has no clips.</summary>
        public void PlayPoison() { if (Has("poison")) Play("poison"); else PlayHit(0); }
        /// <summary>The hero loses HP to one of her own cards (a blood cut); the light wound when it has no clips.</summary>
        public void PlaySelfWound() { if (Has("self_wound")) Play("self_wound"); else PlayHit(0); }
        /// <summary>An enemy blow the hero's shield stops completely.</summary>
        public void PlayGuardHit() => Play("guard_hit");
        /// <summary>A blow that breaks the hero's shield (the wound plays with it).</summary>
        public void PlayGuardBreak() => Play("guard_break");
        /// <summary>The hero's blow lands on the enemy's block and takes no HP.</summary>
        public void PlayEnemyGuard() => Play("enemy_guard");
        public void PlayBuff() => Play("buff");
        public void PlayDebuff() => Play("debuff");
        /// <summary>Two elements clash on an enemy (El Mago's reactions).</summary>
        public void PlayReaction() => Play("reaction");
        /// <summary>El Brujo's bolt leaves the flame (the clip lasts the flight, <see cref="WarlockScene.BoltT"/>).</summary>
        public void PlayUpgradeCast() => Play("upgrade_cast");
        /// <summary>The bolt lands and the card is upgraded.</summary>
        public void PlayUpgrade() => Play("upgrade");
        /// <summary>La Alquimista's two things fly together (the clip lasts the flight, <see cref="FusionScene.FlyT"/>).</summary>
        public void PlayFusionSwirl() => Play("fusion_swirl");
        /// <summary>They meet and become one.</summary>
        public void PlayFusion() => Play("fusion");

        /// <summary>How heavy a blow sounds: 0 light, 1 medium (12+ or a fifth of the target's max HP), 2 heavy (30+ or 40 %).</summary>
        public static int BlowWeight(Big amount, Big maxHp)
        {
            if (amount <= 0) return 0;
            var max = Num.Max(1, maxHp);
            if (amount >= 30 || amount * 10 >= max * 4) return 2;
            return amount >= 12 || amount * 5 >= max ? 1 : 0;
        }
        public void PlayWin() => Play("win");
        public void PlayNav() => Play("nav");
        public void PlayConfirm() => Play("confirm");
        public void PlayCancel() => Play("cancel");
        public void PlayPurchase() => Play("purchase");
        public void PlayOpenPack() => Play("open_pack");
        public void PlayReward() => Play("reward");
        public void PlayError() => Play("error");
        public void PlayTravel() => Play("travel");
        /// <summary>The fire where she rests (Tools/GenerateCampAudio.py): it crackles while she looks at it, and what is heard when she sleeps.</summary>
        public void PlayCampFire() => Play("camp_fire");
        public void PlayCampRest() => Play(Has("camp_rest") ? "camp_rest" : "reward");

        // Gachapón, in the order of the show (Tools/PixelLab/pixellab_sfx.py builds every clip).
        /// <summary>The coin leaves the purse spinning (paying for a pull).</summary>
        public void PlayGachaCoinToss() => Play("gacha_coin_toss");
        /// <summary>Clink into the slot, rattle down inside, the bulbs light up.</summary>
        public void PlayGachaCoinSlot() => Play("gacha_coin_slot");
        /// <summary>Capsules tumbling in the vortex with a riser that ends on the KA-CHUNK.</summary>
        public void PlayGachaChurn() => Play("gacha_churn");
        /// <summary>Skipping the show cuts the churn with a short fade.</summary>
        public void StopGachaChurn() => Stop("gacha_churn");
        /// <summary>One ratchet tooth; the pitch climbs with the crank.</summary>
        public void PlayGachaCrank(int tick, int ticks) => PlayStep("gacha_crank", tick, ticks);
        public void PlayGachaZap(bool big) => Play("gacha_zap", -1, big ? 1f : SmallZapGain);
        /// <summary>Épica and better: light is sucked into the glass.</summary>
        public void PlayGachaTease() => Play("gacha_tease");
        public void PlayGachaThunk() => Play("gacha_thunk");
        /// <summary>The capsule pushes the chute flap and plops out.</summary>
        public void PlayGachaPop() => Play("gacha_pop");
        /// <summary>First (0) and second (1) bounce on the floor.</summary>
        public void PlayGachaBounce(int bounce) => PlayStep("gacha_bounce", bounce, 2);
        /// <summary>The hop onto the stage; Poco común and better leave a trail of sparkles.</summary>
        public void PlayGachaHop(bool sparkle) => PlayStep("gacha_hop", sparkle ? 1 : 0, 2);
        /// <summary>Rock k of the capsule on the stage (one per tier step), each a note higher.</summary>
        public void PlayGachaWobble(int rock) => PlayStep("gacha_wobble", rock, 5);
        public void PlayGachaOpen() => Play("gacha_open");
        /// <summary>The reveal stinger of a rarity (1 Común … 5 Legendaria).</summary>
        public void PlayGachaTier(int rarity) => PlayStep("gacha_tier", rarity - 1, 5);
        public void PlayGachaGolden() => Play("gacha_golden");
        /// <summary>Quedármela: the relic flies to the relic counter.</summary>
        public void PlayGachaKeep() => Play("gacha_keep");
        /// <summary>The relic lands in the relic counter.</summary>
        public void PlayGachaStash() => Play("gacha_stash");
        /// <summary>Rechazar: the relic crumbles into dust.</summary>
        public void PlayGachaDust() => Play("gacha_dust");

        /// <summary>Variant for step <paramref name="step"/> of <paramref name="steps"/> when <paramref name="variants"/> clips exist (proportional, clamped).</summary>
        public static int StepVariant(int step, int steps, int variants)
        {
            if (variants <= 1 || steps <= 1) return 0;
            var s = Math.Max(0, Math.Min(steps - 1, step));
            return Math.Min(variants - 1, (int)((long)s * variants / steps));
        }

        /// <summary>Voices that may already be busy for this effect to start.</summary>
        public static int VoiceLimit(string name) =>
            name.StartsWith("gacha_", StringComparison.Ordinal) && !Garnish.Contains(name) ? GachaVoices
            : Combat.Contains(name) || name.StartsWith(EnemyPrefix, StringComparison.Ordinal) ? CombatVoices : MaxVoices;

        /// <summary>Variant of take <paramref name="take"/> at <paramref name="weight"/> (0–2) when <paramref name="variants"/> clips
        /// hold the weights in order, the same number of takes each (6 clips: 2 takes per weight). Fewer than 3 clips: round-robin.</summary>
        public static int WeightVariant(int weight, int take, int variants)
        {
            if (variants < 3) return -1;
            var takes = variants / 3;
            return Math.Max(0, Math.Min(2, weight)) * takes + (int)((uint)take % (uint)takes);
        }

        private void PlayStep(string name, int step, int steps)
        {
            if (backend == null) return;
            Play(name, StepVariant(step, steps, backend.Variants(name)));
        }

        /// <summary>A cue whose clips are ordered by weight; repeated blows of one weight alternate their takes.</summary>
        private void PlayWeighted(string name, int weight)
        {
            if (backend == null) return;
            var take = nextTake.TryGetValue(name, out var t) ? t : 0;
            var variant = WeightVariant(weight, take, backend.Variants(name));
            Play(name, variant);
            if (variant >= 0) nextTake[name] = (take + 1) & 1023;
        }

        private void Play(string name, int variant = -1, float gain = 1f)
        {
            if (backend == null) return;
            var now = backend.Ticks;
            if (!TryPlay(name, variant, gain, now) && Important.Contains(name))
                if (pending == null || name == "win") pending = (name, variant, gain, now);
        }

        private void Stop(string name)
        {
            if (backend == null) return;
            backend.Stop(name);
            if (pending?.name == name) pending = null;
        }

        /// <summary>True means handled (including mute/cooldown); false means the mixer is busy.</summary>
        private bool TryPlay(string name, int variant, float gain, long now)
        {
            var variants = backend.Variants(name);
            if (variants == 0 || SfxVolume == 0 || !(gain > 0)) return true;
            var gap = Gaps.TryGetValue(name, out var g) ? g : RepeatGap;
            if (now - (lastPlayed.TryGetValue(name, out var last) ? last : -gap) < gap) return true;
            if (backend.BusyVoices >= VoiceLimit(name)) return false;
            var index = variant >= 0 ? Math.Min(variant, variants - 1) : (nextVariant.TryGetValue(name, out var i) ? i : 0) % variants;
            if (!backend.Play(name, index, Volume(SfxVolume * gain))) return false;
            lastPlayed[name] = now;
            if (variant < 0) nextVariant[name] = (index + 1) % variants;
            return true;
        }
    }
}
