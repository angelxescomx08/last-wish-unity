#!/usr/bin/env python3
"""The sounds of the fire where she rests (CampScene), synthesised: camp_fire_0.wav (it crackles while she decides) and camp_rest_0.wav
(she falls asleep: it flares and a low, warm chord in E, the key of the music, opens and goes).

Usage: python Tools/GenerateCampAudio.py [--check]
"""
import os
import sys
import wave

import numpy as np

RATE = 44100
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'Assets', 'Resources', 'Game', 'Audio')


def low(x, cut):
    f = np.fft.rfft(x); q = np.fft.rfftfreq(len(x), 1 / RATE)
    return np.fft.irfft(f / (1 + (q / cut) ** 4), len(x))


def crackle(rng, seconds, many, gain):
    """Wood in the fire: short clicks of noise with a bright start, a few of them loud, over a breath of low noise."""
    n = int(RATE * seconds); out = np.zeros(n + RATE)
    for _ in range(many):
        at = int(rng.uniform(0, n - 3000)); m = int(rng.uniform(120, 1400)); loud = rng.uniform(.08, .35) if rng.random() < .86 else rng.uniform(.5, 1.)
        click = rng.normal(0, 1, m) * np.exp(-np.arange(m) / (m * .16)); f = rng.uniform(1400, 5200)
        out[at:at + m] += loud * (click * .55 + np.sin(2 * np.pi * f * np.arange(m) / RATE) * np.exp(-np.arange(m) / (m * .09)) * .5)
    out = out[:n]; breath = low(rng.normal(0, 1, n), 320); slow = low(rng.normal(0, 1, n), 2.2)
    breath = breath / np.abs(breath).max() * (.6 + .4 * slow / np.abs(slow).max())
    return (low(out, 6500) + breath * .3) * gain


def ends(x, fade_in, fade_out):
    a, b = int(RATE * fade_in), int(RATE * fade_out); x = x.copy()
    x[:a] *= np.linspace(0, 1, a) ** 2; x[-b:] *= np.linspace(1, 0, b) ** 1.6
    return x


def fire():
    return ends(crackle(np.random.default_rng(7), 5.2, 95, 1.), .5, 1.6), .20


def rest():
    rng = np.random.default_rng(11); n = int(RATE * 3.6); t = np.arange(n) / RATE; out = np.zeros(n)
    for k, (f, at, g) in enumerate(((164.81, 0, .9), (207.65, .16, .7), (246.94, .32, .7), (329.63, .52, .6), (415.30, .80, .38), (493.88, 1.10, .28))):
        u = np.clip(t - at, 0, None); env = (1 - np.exp(-u / .09)) * np.exp(-u / 1.15) * (t >= at)
        out += g * env * (np.sin(2 * np.pi * f * u) + .32 * np.sin(4 * np.pi * f * u) * np.exp(-u / .5) + .12 * np.sin(2 * np.pi * f * 1.004 * u + k))
    whoosh = low(rng.normal(0, 1, n), 900); whoosh = whoosh / np.abs(whoosh).max() * np.clip(t / .18, 0, 1) * np.exp(-np.clip(t - .18, 0, None) / .32)
    return ends(out / np.abs(out).max() + whoosh * .5 + crackle(rng, 3.6, 40, .28), .004, 1.2), .34


def data(make):
    x, peak = make(); return (np.clip(x / np.abs(x).max() * peak, -1, 1) * 32767).astype('<i2').tobytes()


def main():
    bad = []
    for name, make in (('camp_fire_0', fire), ('camp_rest_0', rest)):
        path = os.path.join(OUT, name + '.wav'); new = data(make)
        if '--check' in sys.argv:
            if not os.path.exists(path) or wave.open(path).readframes(10 ** 9) != new: bad.append(name)
            continue
        with wave.open(path, 'wb') as w: w.setnchannels(1); w.setsampwidth(2); w.setframerate(RATE); w.writeframes(new)
    print('differ: ' + ', '.join(bad) if bad else 'ok'); sys.exit(1 if bad else 0)


if __name__ == '__main__':
    main()
