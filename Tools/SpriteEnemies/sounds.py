"""The voices of the enemies of this folder, mixed from the sounds the game already has (no new recordings, no PixelLab).

    python sounds.py        needs numpy

Each blow layers two or three clips of other enemies at another pitch, with its own envelope and brightness, so none sounds like
the one it came from. Two takes of every blow and one death, like the rest: mono, 16 bits, 44.1 kHz, silent at both ends.
"""
import hashlib, os, wave
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); AUDIO = os.path.join(HERE, '..', '..', 'Assets', 'Resources', 'Game', 'Audio'); RATE = 44100
#  name: [(clip, pitch, gain, start in seconds, brightness 0 dull .. 1 as it is)], length, peak
VOICES = {
    'candle_attack': ([('Enemies/salamander_spit', .82, 1., 0, .8), ('Enemies/wraith_attack', 1.25, .5, .02, .5), ('Enemies/cinderling_attack', .9, .6, .06, 1.)], .9, .34),
    'candle_death': ([('Enemies/cinderling_death', .7, 1., 0, .9), ('Enemies/bellows_death', 1.5, .6, .1, .7), ('Enemies/slime_death', .8, .4, .25, .4)], 1.4, .32),
    'hand_attack': ([('Enemies/skeleton_attack', 1.2, .7, 0, .8), ('Enemies/leech_attack', 1.1, .8, .02, .6), ('gacha_coin_toss', 1.1, .8, .10, 1.)], .8, .34),
    'hand_flee': ([('Enemies/illusion_death', .8, .8, 0, .7), ('Enemies/bellows_blast', 1.3, .7, .02, .5), ('gacha_coin_toss', 1.3, .7, .15, 1.)], 1.2, .32),
    'hand_death': ([('Enemies/skeleton_death', 1.1, .8, 0, .8), ('Enemies/leech_death', 1.2, .8, .05, .6), ('gacha_coin_toss', .9, .7, .28, 1.)], 1.4, .32),
    'jellyfish_attack': ([('Enemies/tinkerer_spark', .9, 1., 0, 1.), ('Enemies/mirrorqueen_ray', 1.3, .5, .02, .9), ('Enemies/ooze_attack', 1.2, .5, .0, .6)], .8, .34),
    'jellyfish_death': ([('Enemies/tinkerer_spark', .6, .8, 0, .9), ('Enemies/ooze_death', 1.1, .9, .08, .7), ('Enemies/slime_death', 1.2, .5, .3, .7)], 1.5, .32),
    'voodoo_attack': ([('Enemies/scorpion_sting', 1.3, .8, 0, 1.), ('Enemies/duelist_fleche', 1.2, .7, .0, .8), ('Enemies/hag_voodoo', 1.1, .5, .04, .7)], .7, .34),
    'voodoo_cast': ([('Enemies/hag_voodoo', .8, 1., 0, .8), ('Enemies/scorpion_sting', .9, .6, .0, .8), ('Enemies/shade_rend', 1.2, .5, .06, .6)], 1.0, .34),
    'voodoo_death': ([('Enemies/zealot_death', 1.5, .6, 0, .6), ('Enemies/broodmother_death', 1.3, .7, .05, .4), ('Enemies/hag_death', 1.4, .5, .1, .7)], 1.4, .30),
    'snowman_attack': ([('Enemies/golem_attack', 1.15, .9, 0, .5), ('Enemies/frostwisp_icicles', .9, .5, .05, .9), ('Enemies/ooze_small_attack', .8, .6, .02, .5)], .9, .36),
    'snowman_death': ([('Enemies/golem_death', 1.2, .8, 0, .45), ('Enemies/frostwisp_death', .8, .6, .1, .9), ('Enemies/ooze_small_death', .7, .5, .3, .5)], 1.6, .32),
    'grimoire_attack': ([('Enemies/mimic_attack', 1.15, 1., 0, .8), ('Enemies/voidmage_attack', 1.2, .5, .02, .8), ('card_draw', .8, .7, .06, 1.)], .9, .34),
    'grimoire_death': ([('Enemies/mimic_death', 1.1, .8, 0, .7), ('Enemies/voidmage_death', .9, .6, .05, .8), ('card_draw', .7, .7, .2, 1.), ('card_draw', .9, .6, .45, 1.)], 1.6, .32),
    'glassgolem_attack': ([('Enemies/shard_attack', .7, .9, 0, 1.), ('Enemies/anvil_attack', 1.2, .7, .0, .7), ('Enemies/furnace_attack', 1.2, .5, .02, .6)], .9, .36),
    'glassgolem_death': ([('Enemies/mirrorqueen_shatter', .8, 1., .30, 1.), ('Enemies/shard_death', .7, .8, .34, 1.), ('Enemies/furnace_death', 1.3, .5, .0, .6)], 1.8, .34),
    'bombard_attack': ([('Enemies/bomb_explode', 1.05, 1., 0, .9), ('Enemies/colossus_hammer', .8, .7, .0, .6), ('Enemies/bellows_blast', .8, .5, .05, .6)], 1.2, .40),
    'bombard_death': ([('Enemies/bomb_explode', .75, 1., .30, .9), ('Enemies/anvil_death', .9, .7, .34, .8), ('Enemies/pyromancer_meteor', .9, .5, .0, .7)], 2.0, .38),
}


def load(name, take):
    for t in (take, 0):
        p = os.path.join(AUDIO, *name.split('/')) + f'_{t}.wav'
        if os.path.exists(p):
            with wave.open(p) as w:
                assert (w.getnchannels(), w.getsampwidth(), w.getframerate()) == (1, 2, RATE), p; return np.frombuffer(w.readframes(w.getnframes()), '<i2').astype(np.float64) / 32768
    raise SystemExit('missing ' + name)


def pitched(x, k): n = int(len(x) / k); return np.interp(np.arange(n) * k, np.arange(len(x)), x)
def dull(x, b):                                                 # one pole low pass; b 1 leaves it as it is
    if b >= 1: return x
    a = .08 + .72 * b; y = np.empty_like(x); s = 0.
    for i, v in enumerate(x): s += a * (v - s); y[i] = s
    return y


def mix(layers, seconds, peak, take):
    out = np.zeros(int(RATE * seconds))
    for i, (clip, pitch, gain, start, bright) in enumerate(layers):
        x = load(clip, (take + i) % 2); x = dull(pitched(x, pitch * (1 + .05 * take * (-1) ** i)), bright); m = np.abs(x).max() or 1; at = int(start * RATE); x = x[:max(0, len(out) - at)]; out[at:at + len(x)] += x / m * gain
    n = len(out); out[:64] *= np.linspace(0, 1, 64); tail = int(.18 * RATE); out[-tail:] *= np.linspace(1, 0, tail) ** 1.5; out *= peak / (np.abs(out).max() or 1); out[0] = out[-1] = 0; return out


def main():
    like = open(os.path.join(AUDIO, 'Enemies', 'salamander_spit_0.wav.meta'), encoding='utf-8').read().split('\n')
    for name, (layers, seconds, peak) in VOICES.items():
        for take in range(1 if name.endswith('_death') else 2):
            path = os.path.join(AUDIO, 'Enemies', f'{name}_{take}.wav')
            with wave.open(path, 'wb') as w: w.setnchannels(1); w.setsampwidth(2); w.setframerate(RATE); w.writeframes((mix(layers, seconds, peak, take) * 32767).round().astype('<i2').tobytes())
            if not os.path.exists(path + '.meta'): like[1] = 'guid: ' + hashlib.md5(('sprite-enemies/' + os.path.basename(path)).encode()).hexdigest(); open(path + '.meta', 'w', encoding='utf-8', newline='\n').write('\n'.join(like))
    print(len(VOICES), 'voices')


if __name__ == '__main__': main()
