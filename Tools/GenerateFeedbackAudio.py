"""Synthesize the combat feedback, upgrade and fusion sounds of Last Wish (stdlib only, deterministic).

Since 2026-11-30 most of these cues are PixelLab clips (Tools/PixelLab/pixellab_sfx.py). This script writes and checks
only ACTIVE (El Brujo's upgrade_cast and upgrade, and card_ash, a card that burns): the user turned down two rounds of PixelLab upgrade sounds and asked for
the kind of sound of the gachapón made by code, which these recipes share. Card sounds: Tools/GenerateUiAudio.py.

Run from the project root:
    python Tools/GenerateFeedbackAudio.py                  # write Assets/Resources/Game/Audio/<cue>_<n>.wav (+ .meta)
    python Tools/GenerateFeedbackAudio.py --check          # verify the files on disk match the recipes
    python Tools/GenerateFeedbackAudio.py --preview DIR    # also mix a short fight and both shows to listen to

It replaces the original's soft "felt and wood" combat taps (scripts/generate_audio.py in the Python game), which
read as the same muffled knock for a blow, a wound and a shield, and adds the cues the combat screen had none for.
Direction (user, 2026-11-28: the combat feedback "no es del todo bueno"), following how action games build hit
feedback: a sharp transient on the exact frame of contact, a body whose weight grows with the blow, a different
colour for what you deal (bright crack, blade edge) and what you take (dark, meaty smack with a sour sting), metal
for shields (a clang when the shield holds, a shatter when it breaks), and short magical stingers in the game's key
(D, open fifths) for buffs, reactions, upgrades and fusions. Every cue starts on its impact: the scene schedules it
for the frame where the blow lands on screen.

Ordered variants: attack and hit have three weights (light, medium, heavy) with two takes each, so variant
2 * weight + take; SoundPlayer.PlayWeighted picks them. The rest are round-robin takes a few cents apart.
Synth kit and mastering: Tools/GenerateGachaAudio.py (same loudness measure, peak cap and file format).
"""
from __future__ import annotations

import argparse
import array
import hashlib
import math
from pathlib import Path
import random
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent))
import GenerateGachaAudio as kit  # noqa: E402  (the shared synth kit)
from GenerateGachaAudio import (RATE, TAU, AUDIO, note, frames, Track, noise, lowpass, bandpass, shape,  # noqa: E402
                                decay_env, bell_env, reverb, glide, fm_bell, glock, ping, click, metal, wood, thump,
                                timpani, sparkle_run, loudness, master, pcm, write_wav, read_wav)


# ---------------------------------------------------------------- extra pieces

def saturate(x, drive: float) -> list[float]:
    """Soft clip (tanh) with the level kept: the punch of a hit without harsh digital edges."""
    norm = math.tanh(drive)
    return [math.tanh(s * drive) / norm for s in x]


def mix(*layers) -> list[float]:
    """Sum (samples, gain, start) layers into one buffer."""
    end = max(round(at * RATE) + len(x) for x, _, at in layers)
    out = [0.0] * end
    for x, gain, at in layers:
        start = round(at * RATE)
        for i, s in enumerate(x):
            out[start + i] += s * gain
    return out


def burst(rng: random.Random, seconds: float, freq: float, q: float, decay: float, freq_to: float | None = None) -> list[float]:
    """Band-passed noise that starts at full level and dies fast: crunch, smack, crack."""
    return shape(bandpass(noise(rng, seconds), freq, q, freq_to), decay_env(0.0006, decay))


def swish(rng: random.Random, seconds: float, f0: float, f1: float, q: float, peak_at: float, power: float = 2.0) -> list[float]:
    """Air moved fast: a sweeping band of noise that swells and fades."""
    return shape(bandpass(noise(rng, seconds), f0, q, f1), bell_env(seconds, peak_at, power))


def tremolo(x, rate0: float, rate1: float, depth: float) -> list[float]:
    """Amplitude wobble whose speed changes over the sound (the swirl of the fusion)."""
    out, phase, count = [], 0.0, len(x)
    for i, s in enumerate(x):
        rate = rate0 + (rate1 - rate0) * i / max(1, count - 1)
        phase += TAU * rate / RATE
        out.append(s * (1 - depth * (0.5 + 0.5 * math.sin(phase))))
    return out


# ---------------------------------------------------------------- combat

def attack(rng, pitch, variant):
    """The hero's blow landing: a bright crack, a blade edge, a body thump and a crunch; heavier blows go lower and
    longer and get a sub boom and a little room."""
    w = variant // 2
    body = thump(0.2 + 0.08 * w, (175 - 22 * w) * pitch, (52 - 5 * w) * pitch, 17 - 3.5 * w)
    layers = [
        (click(rng, 3300 * pitch, 0.9, 0.007, 850), 0.55, 0.0),
        (metal(rng, (2050 - 180 * w) * pitch, 0.1 + 0.05 * w, 2.3 - 0.4 * w), 0.16 + 0.03 * w, 0.0),
        (body, 0.95, 0.0),
        (burst(rng, 0.12 + 0.05 * w, (1250 - 150 * w) * pitch, 1.1, 40 - 7 * w), 0.6 + 0.14 * w, 0.002),
        (shape(lowpass(noise(rng, 0.2 + 0.08 * w), 900), decay_env(0.004, 18 - 3 * w)), 0.18, 0.004),
    ]
    if w >= 1:
        layers.append((burst(rng, 0.05, 2400 * pitch, 2.0, 90), 0.3 * w, 0.012))     # something gives
    if w == 2:
        layers.append((thump(0.5, 78 * pitch, 36 * pitch, 7.5), 0.75, 0.0))
    x = saturate(mix(*layers), 1.5 + 0.35 * w)
    return reverb(x, 0.45, 0.5, 0.06 + 0.05 * w, 0.25) if w else x


def hit(rng, pitch, variant):
    """The hero taking a blow: darker and meatier than her own, a wet smack, a bone crack on the bigger ones and a
    short sour sting (two close tones beating) so it never reads as a hit you dealt."""
    w = variant // 2
    sting_env = decay_env(0.004, 11 - 2 * w)
    layers = [
        (thump(0.24 + 0.08 * w, (132 - 16 * w) * pitch, 40 * pitch, 13.5 - 2 * w), 1.0, 0.0),
        (burst(rng, 0.11 + 0.03 * w, 540 * pitch, 0.9, 44 - 8 * w), 0.85, 0.0),
        (click(rng, 1500 * pitch, 0.8, 0.008, 600), 0.4, 0.0),
        (shape(lowpass(noise(rng, 0.22 + 0.06 * w), 520), decay_env(0.003, 16 - 2 * w)), 0.3, 0.003),
        (glide(0.2 + 0.05 * w, 330 * pitch, 262 * pitch, sting_env, harmonics=((1, 1.0), (2, 0.25))), 0.075 + 0.02 * w, 0.01),
        (glide(0.2 + 0.05 * w, 349 * pitch, 277 * pitch, sting_env, harmonics=((1, 1.0), (2, 0.25))), 0.06 + 0.02 * w, 0.01),
    ]
    if w >= 1:
        layers.append((burst(rng, 0.045, 1900 * pitch, 2.2, 95), 0.28 * w, 0.006))
    if w == 2:
        layers.append((thump(0.55, 66 * pitch, 30 * pitch, 6.5), 0.8, 0.0))
    x = saturate(mix(*layers), 1.9 + 0.3 * w)
    return reverb(x, 0.4, 0.6, 0.05 + 0.05 * w, 0.25) if w else x


def block(rng, pitch, variant):
    """Raising the shield: a solid knock, an armour rasp and a small cyan 'ting' of magic."""
    knock = kit.modes(0.26, 262 * pitch, ((1.0, 1.0, 22.0), (1.52, 0.5, 30.0), (2.43, 0.28, 42.0), (3.71, 0.12, 58.0)))
    return reverb(mix(
        (knock, 0.9, 0.0),
        (thump(0.12, 150 * pitch, 92 * pitch, 30), 0.45, 0.0),
        (metal(rng, 930 * pitch, 0.22, 1.8), 0.16, 0.0),
        (click(rng, 2600 * pitch, 1.2, 0.006, 900), 0.25, 0.0),
        (swish(rng, 0.17, 1800 * pitch, 5200 * pitch, 2.0, 0.045), 0.2, 0.0),
        (glock(note('E6') * pitch, 0.4, 9.0), 0.1, 0.02),
        (ping(note('B6') * pitch, 0.22), 0.05, 0.05),
    ), 0.5, 0.4, 0.1, 0.25)


def guard_hit(rng, pitch, variant):
    """An enemy blow your shield stops: a plate clang with a dull thud behind it."""
    return reverb(saturate(mix(
        (click(rng, 2900 * pitch, 1.0, 0.006, 900), 0.5, 0.0),
        (metal(rng, 640 * pitch, 0.5, 0.8), 0.75, 0.0),
        (metal(rng, 1420 * pitch, 0.32, 1.25), 0.3, 0.0),
        (thump(0.16, 160 * pitch, 72 * pitch, 24), 0.65, 0.0),
        (burst(rng, 0.06, 1800 * pitch, 1.4, 70), 0.3, 0.0),
    ), 1.4), 0.5, 0.45, 0.12, 0.3)


def guard_break(rng, pitch, variant):
    """The shield breaks: a crack, a spray of metal shards, a thud and the last bits falling."""
    track = Track(0.6)
    track.mix(0.0, click(rng, 2400 * pitch, 0.7, 0.01, 500), 0.8)
    track.mix(0.0, burst(rng, 0.16, 2300 * pitch, 0.8, 30, 900 * pitch), 0.8)
    track.mix(0.0, thump(0.22, 125 * pitch, 50 * pitch, 13), 0.75)
    track.mix(0.0, metal(rng, 760 * pitch, 0.3, 1.3), 0.45)
    t = 0.004
    for k in range(16):
        t += rng.expovariate(70)
        if t > 0.3:
            break
        track.mix(t, metal(rng, rng.uniform(2200, 5200) * pitch, 0.11, 3.4), 0.28 * (1 - t / 0.34) * rng.uniform(0.5, 1.0))
    falling = [f * pitch for f in (note('E7'), note('B6'), note('A6'), note('E6'))]
    track.mix(0.09, sparkle_run(falling, 0.05, 0.16), 0.09)
    return reverb(saturate(track.x, 1.3), 0.55, 0.45, 0.14, 0.35)


def enemy_guard(rng, pitch, variant):
    """Your blow lands on the enemy's block: a dull tonk with little body (nothing got through)."""
    return saturate(mix(
        (click(rng, 2200 * pitch, 1.0, 0.006, 900), 0.35, 0.0),
        (wood(228 * pitch, 0.2, 24.0), 0.85, 0.0),
        (metal(rng, 470 * pitch, 0.2, 1.9), 0.32, 0.0),
        (thump(0.1, 165 * pitch, 105 * pitch, 32), 0.45, 0.0),
    ), 1.2)


def death(rng, pitch, variant):
    """An enemy falls: a last thump, the breath leaving it, a ghostly tone sinking and the motes it dissolves into."""
    env = bell_env(0.75, 0.05, 1.6)
    track = Track(1.0)
    track.mix(0.0, thump(0.38, 118 * pitch, 40 * pitch, 8.5), 0.85)
    track.mix(0.0, burst(rng, 0.1, 900 * pitch, 1.0, 36), 0.45)
    track.mix(0.02, swish(rng, 0.8, 1500 * pitch, 260 * pitch, 1.6, 0.12, 1.6), 0.6)
    track.mix(0.04, glide(0.75, note('A4') * pitch, note('D4') * pitch, env, (6.0, 0.012), ((1, 1.0), (2, 0.3), (3, 0.12))), 0.12)
    motes = [f * pitch for f in (note('D6'), note('A5'), note('F5'), note('D5'))]
    track.mix(0.16, sparkle_run(motes, 0.09, 0.24), 0.1)
    return reverb(track.x, 0.75, 0.35, 0.24, 0.5)


def card(rng, pitch, variant):
    """A card leaving the hand: a paper flick and a soft snap (it is the most frequent sound, so it stays small)."""
    return mix(
        (swish(rng, 0.12, 1800 * pitch, 4800 * pitch, 1.4, 0.035), 0.85, 0.0),
        (click(rng, 3600 * pitch, 1.2, 0.006, 1000), 0.22, 0.032),
        (wood(300 * pitch, 0.08, 46.0), 0.2, 0.034),
    )


def card_ash(rng, pitch, variant):
    """A card goes up in flames, half a second: it catches (a breath in), the fire rushes through it and crackles, and the ash lifts."""
    track = Track(0.75)
    track.mix(0.0, swish(rng, 0.16, 700 * pitch, 3200 * pitch, 1.1, 0.06, 1.6), 0.55)
    track.mix(0.02, thump(0.16, 150 * pitch, 70 * pitch, 18), 0.4)
    track.mix(0.05, tremolo(swish(rng, 0.5, 420 * pitch, 1500 * pitch, 0.7, 0.24, 1.5), 19, 34, 0.45), 0.9)
    track.mix(0.1, swish(rng, 0.46, 2600 * pitch, 5200 * pitch, 1.2, 0.27, 2.2), 0.22)
    at = 0.05
    while at < 0.52:
        track.mix(at, click(rng, rng.uniform(1700, 4200) * pitch, 1.6, 0.004, 1300), rng.uniform(0.12, 0.42))
        at += rng.uniform(0.012, 0.05)
    track.mix(0.42, swish(rng, 0.24, 3000 * pitch, 900 * pitch, 1.3, 0.05, 1.4), 0.2)
    return track.x


def end_turn(rng, pitch, variant):
    """Your turn ends: a low drum under two soft knocks and a breath of air (the enemies are about to move)."""
    return reverb(mix(
        (timpani(rng, note('D2') * pitch, 0.5, 7.5), 0.5, 0.0),
        (wood(note('A3') * pitch, 0.14, 26.0), 0.42, 0.0),
        (wood(note('D3') * pitch, 0.16, 24.0), 0.38, 0.1),
        (swish(rng, 0.28, 700 * pitch, 280 * pitch, 1.2, 0.08), 0.28, 0.0),
    ), 0.55, 0.45, 0.1, 0.3)


def buff(rng, pitch, variant):
    """The hero grows stronger: open fifths climbing on glockenspiel over a breath of light."""
    up = [f * pitch for f in (note('D5'), note('A5'), note('D6'), note('A6'))]
    return reverb(mix(
        (sparkle_run(up, 0.045, 0.3, lambda f: glock(f, 0.3, 8.0)), 0.5, 0.0),
        (swish(rng, 0.3, 1200 * pitch, 5200 * pitch, 1.6, 0.18), 0.12, 0.0),
        (fm_bell(note('D6') * pitch, 0.5, 1.4, 2.0, 5.0), 0.14, 0.13),
    ), 0.6, 0.35, 0.18, 0.35)


def debuff(rng, pitch, variant):
    """A curse lands on the hero: two tones a tritone apart sinking and wavering, over a low gust."""
    env = bell_env(0.42, 0.04, 1.4)
    harm = ((1, 1.0), (2, 0.35), (3, 0.18))
    return reverb(mix(
        (glide(0.42, note('F4') * pitch, note('C#4') * pitch, env, (7.5, 0.02), harm), 0.32, 0.0),
        (glide(0.42, note('B3') * pitch, note('G3') * pitch, env, (6.0, 0.02), harm), 0.22, 0.0),
        (swish(rng, 0.38, 520 * pitch, 180 * pitch, 1.1, 0.06), 0.35, 0.0),
        (click(rng, 1200 * pitch, 1.0, 0.006, 700), 0.15, 0.0),
    ), 0.6, 0.45, 0.16, 0.3)


def reaction(rng, pitch, variant):
    """Two elements clash (El Mago's reactions): a magical crack, a burst of noise and bright bells in a fifth."""
    return reverb(saturate(mix(
        (click(rng, 3400 * pitch, 0.8, 0.008, 700), 0.6, 0.0),
        (burst(rng, 0.35, 3200 * pitch, 0.7, 14, 1100 * pitch), 0.55, 0.0),
        (thump(0.34, 150 * pitch, 48 * pitch, 9.5), 0.75, 0.0),
        (fm_bell(note('A5') * pitch, 0.7, 4.0, 2.76, 5.0), 0.26, 0.0),
        (fm_bell(note('E6') * pitch, 0.6, 3.0, 2.76, 6.0), 0.16, 0.012),
    ), 1.4), 0.7, 0.35, 0.22, 0.45)


# ---------------------------------------------------------------- El Brujo and La Alquimista

UPGRADE_BOLT_T = 0.30   # WarlockScene.BoltT: the bolt's flight, release → impact
FUSION_FLY_T = 0.50     # FusionScene.FlyT: the two things flying together


def upgrade_cast(rng, pitch, variant):
    """The green bolt leaves the flame and flies to the card: a rising zap that ends on the impact."""
    seconds = UPGRADE_BOLT_T + 0.04
    rise = lambda t: min(1.0, t / 0.03) * (0.45 + 0.55 * min(1.0, t / UPGRADE_BOLT_T) ** 1.5) * (1.0 if t < UPGRADE_BOLT_T else max(0.0, 1 - (t - UPGRADE_BOLT_T) / 0.04))
    zap = shape(bandpass(noise(rng, seconds), 900, 2.0, 5200, 0.8), rise)
    tone = glide(seconds, note('A4') * pitch, note('A5') * pitch, rise, (21.0, 0.02), ((1, 1.0), (2, 0.4), (3, 0.2)))
    return mix((zap, 0.7, 0.0), (tone, 0.13, 0.0), (click(rng, 2800, 1.2, 0.006, 900), 0.2, 0.0))


def upgrade(rng, pitch, variant):
    """The spell lands and the card gets better: an anvil strike, a fifth-and-octave run up and a shower of sparks."""
    track = Track(1.3)
    track.mix(0.0, click(rng, 3100, 1.0, 0.008, 800), 0.5)
    track.mix(0.0, metal(rng, 880, 0.7, 0.65), 0.55)
    track.mix(0.0, metal(rng, 1975, 0.45, 1.0), 0.22)
    track.mix(0.0, thump(0.32, 140, 52, 10), 0.6)
    run = [note(n) for n in ('D6', 'A6', 'D7', 'E7')]
    track.mix(0.05, sparkle_run(run, 0.065, 0.45, lambda f: glock(f, 0.45, 6.0)), 0.38)
    track.mix(0.08, fm_bell(note('D5'), 1.0, 1.6, 2.0, 3.2), 0.16)
    track.mix(0.12, kit.shower(rng, 0.6, 26, kit.PENTA_HIGH, 0.5, 0.2), 0.16)
    return reverb(saturate(track.x, 1.15), 0.82, 0.3, 0.28, 0.8)


def fusion_swirl(rng, pitch, variant):
    """The two things are pulled together: two tones sliding into unison while the air spins faster."""
    seconds = FUSION_FLY_T + 0.05
    grow = lambda t: min(1.0, t / 0.05) * (0.35 + 0.65 * min(1.0, t / FUSION_FLY_T) ** 1.6) * (1.0 if t < FUSION_FLY_T else max(0.0, 1 - (t - FUSION_FLY_T) / 0.05))
    harm = ((1, 1.0), (2, 0.35), (3, 0.15))
    low = glide(seconds, note('D4') * pitch, note('A4') * pitch, grow, (0.0, 0.0), harm)
    high = glide(seconds, note('D6') * pitch, note('A5') * pitch, grow, (0.0, 0.0), harm)
    air = tremolo(shape(bandpass(noise(rng, seconds), 700, 1.4, 3600, 1.2), grow), 5.0, 19.0, 0.7)
    return mix((air, 0.75, 0.0), (low, 0.14, 0.0), (high, 0.1, 0.0))


def fusion(rng, pitch, variant):
    """They become one: an implosion thump, a bloom of bells on D and A and a bright climb over a soft pad."""
    track = Track(1.6)
    track.mix(0.0, click(rng, 3000, 0.9, 0.008, 700), 0.45)
    track.mix(0.0, thump(0.5, 96, 34, 6.0), 0.9)
    track.mix(0.0, burst(rng, 0.3, 2400, 0.8, 16, 700), 0.4)
    for k, (n, gain) in enumerate((('D5', 0.26), ('A5', 0.2), ('D6', 0.16), ('E6', 0.08))):
        track.mix(0.01 * k, fm_bell(note(n), 1.2, 2.2, 3.5, 2.8), gain)
    track.mix(0.02, kit.choir([note('D4'), note('A4')], 0.9, 0.06), 0.1)
    run = [note(n) for n in ('A6', 'D7', 'E7', 'A7')]
    track.mix(0.14, sparkle_run(run, 0.06, 0.35), 0.2)
    return reverb(saturate(track.x, 1.15), 0.84, 0.3, 0.3, 0.9)


# name: (generator, variants, loudness dB of the loudest 50 ms, per-weight offset dB (ordered cues), pitched takes)
CUES = {
    'card': (card, 3, -30.5, 0.0, True),
    'attack': (attack, 6, -22.0, 1.6, True),
    'hit': (hit, 6, -21.5, 1.6, True),
    'block': (block, 3, -24.0, 0.0, True),
    'guard_hit': (guard_hit, 3, -22.0, 0.0, True),
    'guard_break': (guard_break, 2, -20.5, 0.0, True),
    'enemy_guard': (enemy_guard, 3, -24.5, 0.0, True),
    'death': (death, 3, -22.0, 0.0, True),
    'card_ash': (card_ash, 3, -25.0, 0.0, True),
    'end_turn': (end_turn, 3, -28.0, 0.0, True),
    'buff': (buff, 3, -26.5, 0.0, True),
    'debuff': (debuff, 3, -26.0, 0.0, True),
    'reaction': (reaction, 3, -21.5, 0.0, True),
    'upgrade_cast': (upgrade_cast, 1, -26.0, 0.0, False),
    'upgrade': (upgrade, 1, -21.0, 0.0, False),
    'fusion_swirl': (fusion_swirl, 1, -26.0, 0.0, False),
    'fusion': (fusion, 1, -20.5, 0.0, False),
}
WEIGHTED = {'attack', 'hit'}
# Tails end ~54 dB under the peak: inaudible under the music, and a clip that ends frees its voice for the next blow.
TAIL_FLOOR = 2e-3


def synthesize(name: str, variant: int) -> list[float]:
    generator, variants, target, step_db, pitched = CUES[name]
    rng = random.Random(f'last-wish:feedback:v1:{name}:{variant}')
    take = variant % 2 if name in WEIGHTED else variant
    pitch = ((0.975, 1.025)[take] if name in WEIGHTED else (0.97, 1.0, 1.03)[take % 3]) if pitched and variants > 1 else 1.0
    level = target + (step_db * (variant // 2) if name in WEIGHTED else 0.0)
    keep = name in ('upgrade_cast', 'fusion_swirl')     # their length is the flight time
    raw = generator(rng, pitch, variant)
    if not keep:
        raw = kit.trim_tail(raw, TAIL_FLOOR)
    return master(raw, level, keep_length=keep)


# ---------------------------------------------------------------- files

def write_meta(path: Path) -> None:
    """New clips get a .meta with a stable GUID; the original clips keep theirs (and their GUIDs)."""
    meta = path.with_name(path.name + '.meta')
    if meta.exists():
        return
    guid = hashlib.md5(f'last-wish/feedback-audio/{path.name}'.encode()).hexdigest()
    meta.write_text(kit.META.format(guid=guid), encoding='utf-8', newline='\n')


# The cues this script still makes; the others are PixelLab clips now.
ACTIVE = {'upgrade_cast', 'upgrade', 'card_ash'}


def files():
    for name, (_, variants, *_rest) in CUES.items():
        if name not in ACTIVE:
            continue
        for variant in range(variants):
            yield name, variant, AUDIO / f'{name}_{variant}.wav'


def check() -> int:
    problems = 0
    for name, variant, path in files():
        if not path.exists() or not path.with_name(path.name + '.meta').exists():
            print(f'missing: {path.name} (or its .meta)')
            problems += 1
            continue
        expected = array.array('h')
        expected.frombytes(pcm(synthesize(name, variant)))
        actual = read_wav(path)
        if len(actual) != len(expected) or max(abs(a - b) for a, b in zip(actual, expected)) > 2:
            print(f'differs: {path.name}')
            problems += 1
    for name, (_, variants, *_rest) in CUES.items():   # the backend loads every variant up to the first gap
        if name not in ACTIVE:
            continue
        stale = AUDIO / f'{name}_{variants}.wav'
        if stale.exists():
            print(f'stale: {stale.name}')
            problems += 1
    print('ok' if problems == 0 else f'{problems} problem(s)')
    return 1 if problems else 0


def preview(directory: Path) -> None:
    """A short fight (card, blows of each weight, a held and a broken shield, a reaction, a kill, the enemy turn) and
    both shows at their scene timing, to listen without the editor."""
    cache: dict[tuple[str, int], list[float]] = {}

    def cue(name: str, variant: int = 0) -> list[float]:
        if (name, variant) not in cache:
            cache[(name, variant)] = synthesize(name, variant)
        return cache[(name, variant)]

    directory.mkdir(parents=True, exist_ok=True)
    strike = 4 / 12   # the hero's strike frame
    fight = Track(13.0)
    t = 0.3
    for weight in range(3):
        fight.mix(t, cue('card', weight % 3))
        fight.mix(t + strike, cue('attack', 2 * weight))
        t += 0.9
    fight.mix(t, cue('card', 1)); fight.mix(t + 0.02, cue('block', 0)); t += 0.7
    fight.mix(t, cue('card', 2)); fight.mix(t + 0.1, cue('buff', 0)); t += 0.8
    fight.mix(t, cue('card', 0)); fight.mix(t + strike, cue('enemy_guard', 0)); t += 0.8
    fight.mix(t, cue('card', 1)); fight.mix(t + strike, cue('attack', 1)); fight.mix(t + strike + 0.38, cue('reaction', 0)); t += 1.3
    fight.mix(t, cue('card', 2)); fight.mix(t + strike, cue('attack', 5)); fight.mix(t + strike, cue('death', 0)); t += 1.4
    fight.mix(t, cue('end_turn', 0)); t += 0.6
    for k, (name, variant) in enumerate((('guard_hit', 0), ('guard_hit', 1), ('guard_break', 0), ('hit', 0), ('hit', 3), ('debuff', 0))):
        fight.mix(t, cue(name, variant))
        if name == 'guard_break':
            fight.mix(t, cue('hit', 2))
        t += 0.32 if k < 4 else 0.6
    mixes = {'combat-preview': fight.x[:frames(t + 0.6)]}
    warlock = Track(2.4)
    release = 8 / 12
    warlock.mix(release, cue('upgrade_cast'))
    warlock.mix(release + UPGRADE_BOLT_T, cue('upgrade'))
    mixes['upgrade-preview'] = warlock.x
    alchemist = Track(2.8)
    release = 9 / 12
    alchemist.mix(release, cue('fusion_swirl'))
    alchemist.mix(release + FUSION_FLY_T, cue('fusion'))
    mixes['fusion-preview'] = alchemist.x
    for label, x in mixes.items():
        loud = max(abs(s) for s in x) or 1.0
        gain = min(1.6, 0.9 / loud)
        write_wav(directory / f'{label}.wav', [s * gain for s in x])
        print(f'preview {label}: {len(x) / RATE:.1f}s')


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument('--check', action='store_true', help='verify the files instead of writing them')
    parser.add_argument('--preview', type=Path, help='also write a fight and both shows into this folder')
    args = parser.parse_args()
    if args.check:
        return check()
    AUDIO.mkdir(parents=True, exist_ok=True)
    for name, variant, path in files():
        samples = synthesize(name, variant)
        write_wav(path, samples)
        write_meta(path)
        if variant == CUES[name][1] - 1:
            print(f'{name}: {CUES[name][1]} variant(s), {len(samples) / RATE:.2f}s, '
                  f'loudness {20 * math.log10(loudness(samples)):.1f} dB, peak {max(abs(s) for s in samples):.3f}', flush=True)
    if args.preview:
        preview(args.preview)
    return 0


if __name__ == '__main__':
    sys.exit(main())
