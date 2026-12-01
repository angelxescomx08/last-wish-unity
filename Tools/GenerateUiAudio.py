"""Synthesize the interface and card sounds of Last Wish in the style of the gachapón (stdlib only, deterministic).

Run from the project root:
    python Tools/GenerateUiAudio.py                  # write Assets/Resources/Game/Audio/<cue>_<n>.wav
    python Tools/GenerateUiAudio.py --check          # verify the files on disk match the recipes
    python Tools/GenerateUiAudio.py --preview DIR    # also mix a few interactions to listen to

Direction (user, 2026-11-30): after two rounds of PixelLab sounds for these cues the user said none of them pleased and
that the gachapón made by code (Tools/GenerateGachaAudio.py) "sonaba bonito, esa clase de sonido era la que quería". So
every cue here is built from that same kit and palette: glockenspiel bars, celesta, FM bells and tiny glass pings on the
"open" notes of D major (D E G A B, no third, so they sit over both music tracks), soft paper swishes, a little hall, and
nothing noisy or harsh. Frequent sounds (hover, a card moving, drawing) stay tiny; choosing a card and opening a pack are
small celebrations, like the gachapón's.

Cues: nav (hover; each variant another open note, so moving over options plays a little pentatonic line), confirm (two
notes up a fourth), cancel (the same two notes down, rounder), error (two soft low knocks), card (a card moving), card_lift
(picking a card up), card_play (playing it: whoosh, soft landing, a bell dyad), card_draw (each card dealt into the hand,
five steps climbing D E G A B), reward (choosing a card: swish into a warm bell chord), open_pack (foil tear and a rising
run of bells), card_burn (the purge: ignition, crackles for the 1.6 s burn, falling embers).
Levels: the loudest 50 ms, as the gachapón (Tools/GenerateGachaAudio.py master()).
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
import GenerateGachaAudio as kit  # noqa: E402  (the gachapón's synth kit and mastering)
from GenerateGachaAudio import (RATE, AUDIO, note, frames, Track, noise, lowpass, highpass, bandpass, shape,  # noqa: E402
                                decay_env, bell_env, reverb, fm_bell, glock, celesta, ping, click, wood, thump, choir,
                                shower, sparkle_run, PENTA_HIGH, loudness, master, pcm, write_wav, read_wav)
from GenerateFeedbackAudio import swish  # noqa: E402  (a sweeping band of noise: air moved fast)


# ---------------------------------------------------------------- interface

def nav(rng, pitch, variant):
    """Hovering over an option or a card: a tiny glass ping on an open note (D6, E6, A6 by variant) over a soft tick."""
    n = (note('D6'), note('E6'), note('A6'))[variant]
    track = Track(0.12)
    track.mix(0.0, click(rng, 3800, 2.0, 0.004, 1400), 0.18)
    track.mix(0.0, ping(n, 0.1), 0.7)
    track.mix(0.0, wood(n / 4, 0.05, 70), 0.18)
    return reverb(track.x, 0.4, 0.55, 0.08, 0.03)


def confirm(rng, pitch, variant):
    """Accepting: a soft click and two glockenspiel notes rising a fourth (A5 to D6), short-long: a small yes."""
    track = Track(0.42)
    track.mix(0.0, click(rng, 3000 * pitch, 1.4, 0.006, 1000), 0.25)
    track.mix(0.0, wood(note('A4') * pitch, 0.06, 50), 0.2)
    track.mix(0.004, glock(note('A5') * pitch, 0.25, 12), 0.55)
    track.mix(0.075, glock(note('D6') * pitch, 0.34, 9), 0.8)
    track.mix(0.078, ping(note('A6') * pitch, 0.15), 0.1)
    return reverb(track.x, 0.55, 0.45, 0.16, 0.12)


def cancel(rng, pitch, variant):
    """Going back: the same two notes the other way (D6 to A5) on a rounder celesta, softer: undo, never a failure."""
    track = Track(0.4)
    track.mix(0.0, click(rng, 2400 * pitch, 1.4, 0.006, 1000), 0.18)
    track.mix(0.0, celesta(note('D6') * pitch, 0.25, 10), 0.6)
    track.mix(0.07, celesta(note('A5') * pitch, 0.3, 9), 0.75)
    return reverb(track.x, 0.5, 0.5, 0.14, 0.1)


def error(rng, pitch, variant):
    """Not allowed: two soft, low wooden knocks on the same note (A3), muted and short: a gentle no, never a buzz."""
    track = Track(0.35)
    for at, gain in ((0.0, 0.9), (0.09, 0.72)):
        track.mix(at, wood(note('A3') * pitch, 0.14, 26), gain)
        track.mix(at, thump(0.08, 190 * pitch, 125 * pitch, 40), 0.3 * gain)
        track.mix(at, click(rng, 1400 * pitch, 1.2, 0.006, 800), 0.12 * gain)
    return reverb(track.x, 0.4, 0.6, 0.08, 0.05)


# ---------------------------------------------------------------- cards

def card(rng, pitch, variant):
    """A card moving (a pile opened, a card landing in the deck, a card dealt from a pack): a soft paper swish and a faint
    glass tick on an open note. Small: it is frequent."""
    n = (note('A6'), note('D7'), note('E7'))[variant]
    track = Track(0.25)
    track.mix(0.0, swish(rng, 0.1, 1800, 4800, 1.4, 0.035), 0.75)
    track.mix(0.035, ping(n, 0.12), 0.22)
    return reverb(track.x, 0.45, 0.5, 0.1, 0.1)


def card_lift(rng, pitch, variant):
    """Picking a card up to drag it or aim: a short upward paper swish and a faint glass tick (E6): it is in your hand."""
    track = Track(0.25)
    track.mix(0.0, swish(rng, 0.11, 1300 * pitch, 4000 * pitch, 1.6, 0.06), 0.6)
    track.mix(0.03, ping(note('E6') * pitch, 0.12), 0.3)
    return reverb(track.x, 0.45, 0.5, 0.1, 0.1)


def card_play(rng, pitch, variant):
    """Playing a card: a quick whoosh as it leaves the hand, a soft round landing and a bell dyad (D6 + A6) blooming:
    the card took effect."""
    track = Track(0.65)
    track.mix(0.0, swish(rng, 0.16, 900 * pitch, 3600 * pitch, 1.3, 0.11), 0.7)
    land = 0.11
    track.mix(land, thump(0.14, 210 * pitch, 95 * pitch, 26), 0.4)
    track.mix(land, glock(note('D6') * pitch, 0.4, 9), 0.42)
    track.mix(land + 0.012, glock(note('A6') * pitch, 0.32, 11), 0.26)
    track.mix(land, shape(highpass(noise(rng, 0.2), 5000), decay_env(0.002, 22)), 0.04)
    return reverb(track.x, 0.6, 0.4, 0.18, 0.25)


DRAW_NOTES = ('D6', 'E6', 'G6', 'A6', 'B6')


def card_draw(rng, pitch, step):
    """A card reaching the hand: a soft swish and a little glockenspiel note; a hand of five climbs D E G A B."""
    track = Track(0.28)
    track.mix(0.0, swish(rng, 0.09, 1700, 4400, 1.5, 0.03), 0.5)
    track.mix(0.02, glock(note(DRAW_NOTES[step]), 0.22, 14), 0.38)
    return reverb(track.x, 0.5, 0.45, 0.12, 0.12)


def reward(rng, pitch, variant):
    """Choosing a card: it swishes into your deck and a warm bell chord blooms (D6, E6, A6 over a celesta D5) with a little
    sparkle on top: the 'item get' of the cards."""
    track = Track(1.0)
    track.mix(0.0, swish(rng, 0.16, 1200 * pitch, 4200 * pitch, 1.4, 0.08), 0.45)
    at = 0.06
    for f, level in ((note('D6'), 1.0), (note('E6'), 0.45), (note('A6'), 0.7)):
        track.mix(at, fm_bell(f * pitch, 0.8, 2.0, 3.5, 3.8), level * 0.5)
    track.mix(at, celesta(note('D5') * pitch, 0.7, 4.0), 0.4)
    track.mix(at + 0.08, sparkle_run([note('A6') * pitch, note('D7') * pitch, note('E7') * pitch], 0.045, 0.18), 0.22)
    return reverb(track.x, 0.8, 0.3, 0.26, 0.7)


def open_pack(rng, pitch, variant):
    """Opening a pack: a quick crisp tear of foil paper, then a run of bells rising D A D' E' A' and a short shower of
    sparkles: something is inside."""
    track = Track(1.0)
    t = 0.0
    for k in range(7):   # the tear: grains of bright paper noise speeding up
        grain = shape(bandpass(noise(rng, 0.03), rng.uniform(2400, 4000) * pitch, 1.2), decay_env(0.002, 120))
        track.mix(t, grain, 0.42 + 0.05 * k)
        t += 0.022 - 0.0015 * k
    track.mix(0.0, swish(rng, 0.2, 1500 * pitch, 4800 * pitch, 1.2, 0.12), 0.3)
    run = [note(n) * pitch for n in ('D5', 'A5', 'D6', 'E6', 'A6')]
    track.mix(0.12, sparkle_run(run, 0.05, 0.3, lambda f: glock(f, 0.3, 9)), 0.55)
    track.mix(0.12 + 0.05 * 4, fm_bell(note('D6') * pitch, 0.6, 1.6, 2.0, 4.0), 0.18)
    track.mix(0.22, shower(rng, 0.45, 40, PENTA_HIGH, 0.28, 0.15), 1.0)
    return reverb(track.x, 0.8, 0.3, 0.26, 0.6)


BURN_T = 1.6   # CardBurn.BurnSeconds: the flames on screen


def card_burn(rng, pitch, variant):
    """The purge: a soft whoosh as the card catches fire, warm crackles while it burns (1.6 s, like the flames on screen) and
    embers falling as a gentle descending sparkle with a soft sigh: a farewell, never a failure."""
    track = Track(2.4)
    track.mix(0.0, shape(lowpass(bandpass(noise(rng, 0.5), 500 * pitch, 0.9, 1800 * pitch, 0.8), 3000), bell_env(0.5, 0.12)), 0.6)
    track.mix(0.0, thump(0.22, 140 * pitch, 70 * pitch, 14), 0.25)
    body = shape(lowpass(noise(rng, BURN_T + 0.1), 800), lambda tt: min(1.0, tt / 0.15) * max(0.0, 1 - tt / (BURN_T + 0.1)) ** 0.8)
    track.mix(0.05, body, 0.3)
    t = 0.05
    while t < BURN_T:   # the crackles thin out as the card is eaten
        t += rng.expovariate(26 * (1 - 0.5 * t / BURN_T))
        if t >= BURN_T:
            break
        grain = shape(bandpass(noise(rng, 0.008), rng.uniform(1500, 4200), 2.0), decay_env(0.0003, rng.uniform(500, 1100)))
        track.mix(t, grain, rng.uniform(0.2, 0.7) * (1 - 0.4 * t / BURN_T))
    embers = [note(n) * pitch for n in ('A6', 'E6', 'D6', 'A5', 'E5')]
    track.mix(0.9, sparkle_run(embers, 0.11, 0.28), 0.22)
    track.mix(1.2, choir([note('D4') * pitch, note('A4') * pitch], 0.9, 0.3), 0.05)
    return reverb(track.x, 0.75, 0.4, 0.22, 0.6)


# name: (generator, variants, loudness dB of the loudest 50 ms, per-variant offset dB (ordered cues), tonal variants a hair apart)
CUES = {
    'nav': (nav, 3, -34.0, 0.0, False),
    'confirm': (confirm, 3, -26.7, 0.0, True),
    'cancel': (cancel, 3, -32.7, 0.0, True),
    'error': (error, 3, -30.0, 0.0, True),
    'card': (card, 3, -30.5, 0.0, False),
    'card_lift': (card_lift, 3, -31.0, 0.0, True),
    'card_play': (card_play, 3, -27.5, 0.0, True),
    'card_draw': (card_draw, 5, -33.0, 0.4, False),
    'reward': (reward, 3, -22.0, 0.0, True),
    'open_pack': (open_pack, 3, -27.0, 0.0, True),
    'card_burn': (card_burn, 2, -24.0, 0.0, True),
}


def synthesize(name: str, variant: int) -> list[float]:
    generator, variants, target, step_db, detuned = CUES[name]
    rng = random.Random(f'last-wish:ui:v1:{name}:{variant}')
    pitch = (1.0, 0.994, 1.006)[variant % 3] if detuned else 1.0   # ~10 cents: alive, still in tune with the music
    raw = generator(rng, pitch, variant)
    if name in FREQUENT:   # their tails end 54 dB down, so quick hovering or a fast hand never fills the voices
        raw = kit.trim_tail(raw, 2e-3)
    return master(raw, target + step_db * variant)


# Heard many times a minute: short tails (the menus have three voices).
FREQUENT = {'nav', 'confirm', 'cancel', 'error', 'card', 'card_lift', 'card_draw'}


# ---------------------------------------------------------------- files

def write_meta(path: Path) -> None:
    """The clips replace earlier ones of the same name, whose .meta (and GUID) stay; a missing one gets a stable GUID."""
    meta = path.with_name(path.name + '.meta')
    if meta.exists():
        return
    guid = hashlib.md5(f'last-wish/ui-audio/{path.name}'.encode()).hexdigest()
    meta.write_text(kit.META.format(guid=guid), encoding='utf-8', newline='\n')


def files():
    for name, (_, variants, *_rest) in CUES.items():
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
    for name, (_, variants, *_rest) in CUES.items():
        if (AUDIO / f'{name}_{variants}.wav').exists():
            print(f'stale: {name}_{variants}.wav')
            problems += 1
    print('ok' if problems == 0 else f'{problems} problem(s)')
    return 1 if problems else 0


def preview(directory: Path) -> None:
    """Hovering over a menu, accepting, going back, an error; drawing a hand, lifting and playing cards; a pack opened and a
    card chosen; a purge."""
    directory.mkdir(parents=True, exist_ok=True)
    cache: dict[tuple[str, int], list[float]] = {}

    def cue(name, variant=0):
        if (name, variant) not in cache:
            cache[(name, variant)] = synthesize(name, variant)
        return cache[(name, variant)]

    track = Track(16.0)
    t = 0.3
    for k in range(6):
        track.mix(t, cue('nav', k % 3)); t += 0.2
    track.mix(t, cue('confirm', 0)); t += 0.6
    track.mix(t, cue('cancel', 1)); t += 0.6
    track.mix(t, cue('error', 0)); t += 0.8
    for k in range(5):
        track.mix(t + 0.12 * k, cue('card_draw', k))
    t += 1.1
    for k in range(3):
        track.mix(t, cue('card_lift', k)); track.mix(t + 0.45, cue('card_play', k)); t += 1.1
    track.mix(t, cue('open_pack', 0)); t += 0.55
    for k in range(3):
        track.mix(t + 0.09 * k, cue('card', k))
    t += 0.9
    track.mix(t, cue('reward', 0)); t += 0.9
    track.mix(t, cue('card', 1)); t += 0.8
    track.mix(t, cue('card_burn', 0)); t += 2.4
    x = track.x[:frames(t)]
    loud = max(abs(s) for s in x) or 1.0
    write_wav(directory / 'ui-preview.wav', [s * min(1.6, 0.9 / loud) for s in x])
    print(f'preview: {t:.1f}s')


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument('--check', action='store_true', help='verify the files instead of writing them')
    parser.add_argument('--preview', type=Path, help='also write a mix of interactions into this folder')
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
