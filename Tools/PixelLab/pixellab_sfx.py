#!/usr/bin/env python3
"""The game's sound effects made with PixelLab (POST /v2/sound-effects): every cue of SoundPlayer.Effects, written as
Assets/Resources/Game/Audio/<name>_<n>.wav with the names and number of variants the game loads (mono, 16-bit, 44.1 kHz,
PCM). Method and design rules: docs/pixellab-workflow.md, section 8.

Config: Tools/PixelLab/sfx/effects.json (the cues of SoundPlayer.Effects) and Tools/PixelLab/sfx/enemies.json (the
per-enemy sounds, Enemies/<sheet>_<animation> and Enemies/<sheet>_death, written to Game/Audio/Enemies/). Per effect: what
it is for, its prompts, the PixelLab takes made from them, which take (or which mix of takes) is each variant, its level
and its length rules. The raw takes are not committed (Tools/PixelLab/sfx/takes/, re-downloaded by `fetch`).

Round 4 (2026-12-12): every cue is PixelLab (none is made by code). kit_* entries (variants 0, never installed) hold
instrument notes and hits (glockenspiel, marimba, harp, bell, choir, brass, boom, shimmer); a derive layer takes one with
"source", is moved to an exact note of the game's key with "note" (measured fundamental), and may set take_rank, only,
lp/hp, reverse, kind, max_s and its own decay. Rewards, ladders and stingers are built that way.

Commands (effect names, "all", "game", "enemies" or a prefix ending in * such as Enemies/bat_*):
  make    <ids> [--takes N] [--prompt K] [--add] [--budget S]  generate the missing takes of every prompt (N each; --add:
                             N more; --budget: stop queueing after S seconds, for shells that end the run)
  recover --since ISO        add takes of this round that PixelLab made but a stopped run never saved
  fetch   <ids>              download every take listed in the config that is missing on disk
  pick    <ids> [--force]    choose each variant's takes from the measures (keeps the picks already made unless --force)
  review  <ids>              one contact sheet per effect (spectrogram, envelope and measures of every take):
                             Tools/PixelLab/review/sfx/<id>.png
  levels  <ids>              level_k = the K-weighted level of the clips being replaced (copied once to sfx/old/)
  build   <ids> [--check]    cut, tune, level and write the clips (--check: compare with the files on disk)
  preview                    Tools/PixelLab/sfx/preview.html: every effect with its clips, the previous clips and the
                             takes, plus whole scenes mixed at the game's timing (Tools/PixelLab/sfx/mixes/)

Processing of a take (build): mono mix (the louder channel when the two cancel), optional pitch shift (Rubber Band, the
length is kept), start on the first onset or, for impacts, on the main transient (the scene plays the cue on the frame
of contact), tail cut where it falls 54 dB under its peak, capped at max_s with a fade, optional time fit (risers that
must last an animation), high-pass at 28 Hz, the K-weighted level of its loudest 50 ms set to the level of the clip it
replaces (level_k + trim_db) with peaks held under 0.42 by a look-ahead limiter, silent first and last samples.

Needs ffmpeg (with rubberband) on PATH, numpy, scipy, Pillow and PIXELLAB_API_TOKEN.
"""
import argparse
import hashlib
import html
import json
import os
import shutil
import subprocess
import sys
import time
import wave

import numpy as np
from scipy import signal
from scipy.ndimage import minimum_filter1d

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import pixellab_enemy as pe  # noqa: E402

HERE = pe.HERE
ROOT = pe.ROOT
DIR = os.path.join(HERE, 'sfx')
CONFIG = os.path.join(DIR, 'effects.json')
ENEMY_CONFIG = os.path.join(DIR, 'enemies.json')
TAKES = os.path.join(DIR, 'takes')
OLD = os.path.join(DIR, 'old')          # the clips before PixelLab (rounds 1-3 measured their levels on them)
BEFORE = os.path.join(DIR, 'round3', 'clips')   # what played before round 4 (preview: «Antes»)
MIXES = os.path.join(DIR, 'mixes')
REVIEW = os.path.join(HERE, 'review', 'sfx')
AUDIO = os.path.join(ROOT, 'Assets', 'Resources', 'Game', 'Audio')
MUSIC = os.path.join(AUDIO, 'Music', 'game.ogg')
RATE = 44100
PEAK_CAP = 0.42          # GachaSoundTests: every clip peaks under 0.43
TAIL_FLOOR = 2e-3        # -54 dB: inaudible under the music, and a clip that ends frees its voice
MAX_LIMIT_DB = 6.0       # the limiter may take this much off the peaks; beyond it the clip plays quieter
IN_FLIGHT = 10         # PixelLab tier 2 runs 10 jobs at a time
FRAME = 0.0025           # envelope hop (s)
DEFAULT_TAKES = 4
META = """fileFormatVersion: 2
guid: {guid}
AudioImporter:
  externalObjects: {{}}
  serializedVersion: 8
  defaultSettings:
    serializedVersion: 2
    loadType: 0
    sampleRateSetting: 0
    sampleRateOverride: 44100
    compressionFormat: 0
    quality: 0.7
    conversionMode: 0
    preloadAudioData: 1
  platformSettingOverrides: {{}}
  forceToMono: 1
  normalize: 1
  loadInBackground: 1
  ambisonic: 0
  3D: 1
  userData: 
  assetBundleName: 
  assetBundleVariant: 
"""


# ---------------------------------------------------------------- config

ENEMY_PREFIX = 'Enemies/'


def load():
    """effects.json (the cues of SoundPlayer.Effects) plus enemies.json (Enemies/<sheet>_<animation|death>, played by the
    combat scene for that enemy), as one dict of effects."""
    with open(CONFIG, encoding='utf-8') as f:
        cfg = json.load(f)
    if os.path.exists(ENEMY_CONFIG):
        with open(ENEMY_CONFIG, encoding='utf-8') as f:
            extra = json.load(f)
        cfg['enemy_note'] = extra.get('note', '')
        cfg['effects'].update(extra['effects'])
    return cfg


def write_json(path, data):
    with open(path, 'w', encoding='utf-8', newline='\n') as f:
        json.dump(data, f, ensure_ascii=False, indent=2)
        f.write('\n')


def save(cfg):
    main = {k: v for k, v in cfg.items() if k not in ('effects', 'enemy_note')}
    main['effects'] = {k: v for k, v in cfg['effects'].items() if not k.startswith(ENEMY_PREFIX)}
    write_json(CONFIG, main)
    enemies = {k: v for k, v in cfg['effects'].items() if k.startswith(ENEMY_PREFIX)}
    if enemies:
        write_json(ENEMY_CONFIG, {'note': cfg.get('enemy_note', ''), 'effects': enemies})


def flat(eid):
    """File-name form of an effect name (Enemies/x -> Enemies__x)."""
    return eid.replace('/', '__')


def clip_path(eid, v):
    return os.path.join(AUDIO, *eid.split('/')[:-1], f'{eid.split("/")[-1]}_{v}.wav')


def ids_of(cfg, ids):
    """'all', 'game' (the cues of SoundPlayer.Effects), 'enemies', a prefix ending in '*' (Enemies/bat_*), or names."""
    out = []
    for i in ids:
        if i == 'all':
            out += list(cfg['effects'])
        elif i == 'game':
            out += [k for k in cfg['effects'] if not k.startswith(ENEMY_PREFIX)]
        elif i == 'enemies':
            out += [k for k in cfg['effects'] if k.startswith(ENEMY_PREFIX)]
        elif i.endswith('*'):
            out += [k for k in cfg['effects'] if k.startswith(i[:-1])]
        elif i in cfg['effects']:
            out.append(i)
        else:
            sys.exit('unknown effect: ' + i)
    return list(dict.fromkeys(out))


def take_path(eid, n):
    return os.path.join(TAKES, f'{flat(eid)}_{n}.wav')


def candidate(e, take):
    """Takes of prompts marked 'old' (an earlier round the user turned down) are kept on disk but never picked."""
    return not e['prompts'][take['prompt']].get('old')


def prompt_text(cfg, p):
    return p['text'] + ('' if p.get('plain') else ' ' + cfg['style'])


def slot_of(e, k):
    """The variant group (or derive layer) prompt k makes takes for: its 'slot', else its index (a rewritten prompt keeps
    the slot of the one it replaces, and the old one is marked 'retired')."""
    return e['prompts'][k].get('slot', k)


def cost(seconds):
    return max(1, int(np.ceil(0.614 * seconds - 1e-9)))


def levels(e):
    """Target level (dB, loudest 50 ms) of every variant: a number, or a list, or level + step per group."""
    n = e['variants']
    lv = e['level']
    if isinstance(lv, list):
        return lv
    step = e.get('step_db', 0.0)
    groups = e.get('groups') or [0] * n
    if e.get('derive'):
        return [lv + step * v for v in range(n)]
    return [lv + step * g for g in groups]


# ---------------------------------------------------------------- make / fetch

def cmd_make(args):
    cfg = load()
    jobs = []
    for eid in ids_of(cfg, args.ids):
        e = cfg['effects'][eid]
        for k, p in enumerate(e['prompts']):
            if args.prompt is not None and k != args.prompt or args.prompt is None and p.get('retired'):
                continue
            have = sum(1 for t in e.get('takes', []) if t['prompt'] == k)
            n = args.takes or p.get('takes') or DEFAULT_TAKES
            jobs += [(eid, k)] * (n if args.add else max(0, n - have))
    gens = sum(cost(cfg['effects'][eid]['prompts'][k]['seconds']) for eid, k in jobs)
    print(f'{len(jobs)} takes to make, {gens} generations', flush=True)
    if args.dry:
        return
    os.makedirs(TAKES, exist_ok=True)
    pending, t0 = {}, time.time()
    while jobs or pending:
        if args.budget and time.time() - t0 > args.budget and jobs:
            print(f'  budget reached: {len(jobs)} takes left for the next run', flush=True)
            jobs = []          # stop queueing; the takes in flight still finish and are saved
        while jobs and len(pending) < IN_FLIGHT:
            eid, k = jobs.pop(0)
            p = cfg['effects'][eid]['prompts'][k]
            try:
                r = pe.api('POST', '/sound-effects', {'prompt': prompt_text(cfg, p), 'seconds': p['seconds'],
                                                      'name': f'Last Wish {eid} p{k}'})
            except RuntimeError as err:
                if 'HTTP 429' in str(err) or 'concurrent' in str(err).lower():
                    jobs.insert(0, (eid, k))
                    break
                raise
            sid = (r.get('sound_effect') or {}).get('id') or r.get('id')
            pending[sid] = (eid, k)
        time.sleep(3)
        for sid in list(pending):
            s = pe.api('GET', f'/sound-effects/{sid}')
            if s.get('status') not in ('completed', 'failed'):
                continue
            eid, k = pending.pop(sid)
            if s.get('status') != 'completed' or not s.get('audio_url'):
                print(f'  {eid} p{k}: {s.get("status")} {s.get("error")}', flush=True)
                continue
            cfg = load()
            takes = cfg['effects'][eid].setdefault('takes', [])
            takes.append({'prompt': k, 'id': sid, 'url': s['audio_url'], 'duration_ms': s.get('duration_ms')})
            save(cfg)
            pe.download(s['audio_url'], take_path(eid, len(takes)))
            print(f'  {eid} take {len(takes)} (p{k}) {s.get("duration_ms")} ms  [{time.time() - t0:.0f} s, {len(jobs)} queued]', flush=True)


def cmd_recover(args):
    """Takes PixelLab made for this config but a run never saved (the run was stopped while they were in flight): found
    in the library by their name ('Last Wish <effect> p<k>') and added like a normal take."""
    cfg = load()
    known = {t.get('id') for e in cfg['effects'].values() for t in e.get('takes', [])}
    found = []
    for offset in range(0, args.scan, 100):
        r = pe.api('GET', f'/sound-effects?limit=100&offset={offset}')
        items = r.get('sound_effects') or r.get('items') or r.get('data') or []
        if not items:
            break
        found += items
    for it in found:
        name, sid = it.get('name') or '', it.get('id')
        if (not name.startswith('Last Wish ') or sid in known or it.get('status') not in (None, 'completed')
                or (it.get('created_at') or '') < args.since):
            continue
        eid, _, k = name[len('Last Wish '):].rpartition(' p')
        if eid not in cfg['effects'] or not k.isdigit():
            continue
        s = pe.api('GET', f'/sound-effects/{sid}')
        if s.get('status') != 'completed' or not s.get('audio_url'):
            continue
        takes = cfg['effects'][eid].setdefault('takes', [])
        takes.append({'prompt': int(k), 'id': sid, 'url': s['audio_url'], 'duration_ms': s.get('duration_ms')})
        pe.download(s['audio_url'], take_path(eid, len(takes)))
        known.add(sid)
        print('recovered', eid, 'take', len(takes), flush=True)
    save(cfg)


def cmd_fetch(args):
    cfg = load()
    os.makedirs(TAKES, exist_ok=True)
    for eid in ids_of(cfg, args.ids):
        for n, t in enumerate(cfg['effects'][eid].get('takes', []), 1):
            if t.get('url') and not os.path.exists(take_path(eid, n)):
                pe.download(t['url'], take_path(eid, n))
        print(eid, len(cfg['effects'][eid].get('takes', [])), 'takes', flush=True)


# ---------------------------------------------------------------- signal helpers

def read_take(eid, n):
    """The take as mono float: the mean of both channels, or the louder one when they cancel (phase)."""
    with wave.open(take_path(eid, n)) as w:
        ch, width, rate = w.getnchannels(), w.getsampwidth(), w.getframerate()
        raw = w.readframes(w.getnframes())
    if width != 2:
        sys.exit(f'{eid} take {n}: {width * 8}-bit WAV')
    x = np.frombuffer(raw, '<i2').astype(np.float64).reshape(-1, ch) / 32768.0
    if rate != RATE:
        x = signal.resample_poly(x, RATE, rate, axis=0)
    if ch == 1:
        return x[:, 0]
    mid = x.mean(axis=1)
    e_ch = (x ** 2).sum(axis=0)
    if (mid ** 2).sum() < 0.5 * e_ch.mean():
        return x[:, int(np.argmax(e_ch))]
    return mid


def ffmpeg_af(x, af):
    p = subprocess.run(['ffmpeg', '-v', 'error', '-f', 'f32le', '-ar', str(RATE), '-ac', '1', '-i', '-', '-af', af,
                        '-f', 'f32le', '-ar', str(RATE), '-ac', '1', '-'],
                       input=x.astype('<f4').tobytes(), capture_output=True, check=True)
    return np.frombuffer(p.stdout, '<f4').astype(np.float64)


def pitch(x, semitones):
    """Pitch shift keeping the length (Rubber Band, crisp transients)."""
    if abs(semitones) < 1e-6:
        return x
    # silence around it: the onset is not smeared and Rubber Band's held-back tail comes out (the start is found again
    # by the trimming that follows)
    y = ffmpeg_af(np.concatenate([np.zeros(int(0.05 * RATE)), x, np.zeros(int(0.3 * RATE))]),
                  f'rubberband=pitch={2 ** (semitones / 12):.6f}:transients=crisp:pitchq=quality')
    return y


def tempo(x, ratio):
    """Time stretch keeping the pitch (ratio > 1 plays faster)."""
    if abs(ratio - 1) < 1e-4:
        return x
    # Rubber Band holds back its last ~50 ms: stretch with silence after it, then keep the stretched length
    y = ffmpeg_af(np.concatenate([x, np.zeros(int(0.3 * RATE))]), f'rubberband=tempo={ratio:.6f}:transients=crisp')
    return y[:int(round(len(x) / ratio))]


def envelope(x):
    """RMS in 5 ms windows every 2.5 ms (dB re full scale)."""
    hop, win = int(FRAME * RATE), int(2 * FRAME * RATE)
    if len(x) < win:
        x = np.pad(x, (0, win - len(x)))
    c = np.concatenate([[0.0], np.cumsum(x * x)])
    starts = np.arange(0, len(x) - win + 1, hop)
    rms = np.sqrt(np.maximum((c[starts + win] - c[starts]) / win, 0))
    return 20 * np.log10(rms + 1e-9)


def loudness(x):
    """RMS of the loudest 50 ms (stepping 220 samples), exactly like GachaSoundTests' Wav.Loudness."""
    window = RATE // 20
    if len(x) <= window:
        return float(np.sqrt((x * x).mean()))
    c = np.concatenate([[0.0], np.cumsum(x * x)])
    starts = np.arange(0, max(1, len(x) - window), 220)
    ends = np.minimum(len(x), starts + window)
    return float(np.sqrt(((c[ends] - c[starts]) / (ends - starts)).max()))


def db(v):
    return 20 * np.log10(max(v, 1e-12))


def k_filter():
    """ITU-R BS.1770 K-weighting (head shelf +4 dB above ~1.7 kHz, RLB high-pass at 38 Hz) designed for 44.1 kHz."""
    f0, gain, q = 1681.974450955533, 3.999843853973347, 0.7071752369554196
    a = 10 ** (gain / 40)
    w0 = 2 * np.pi * f0 / RATE
    alpha = np.sin(w0) / (2 * q)
    cw, sa = np.cos(w0), 2 * np.sqrt(a) * alpha
    shelf_b = [a * ((a + 1) + (a - 1) * cw + sa), -2 * a * ((a - 1) + (a + 1) * cw), a * ((a + 1) + (a - 1) * cw - sa)]
    shelf_a = [(a + 1) - (a - 1) * cw + sa, 2 * ((a - 1) - (a + 1) * cw), (a + 1) - (a - 1) * cw - sa]
    f0, q = 38.13547087602444, 0.5003270373238773
    w0 = 2 * np.pi * f0 / RATE
    alpha, cw = np.sin(w0) / (2 * q), np.cos(w0)
    hp_b = [(1 + cw) / 2, -(1 + cw), (1 + cw) / 2]
    hp_a = [1 + alpha, -2 * cw, 1 - alpha]
    return np.array([np.array(shelf_b + shelf_a) / shelf_a[0], np.array(hp_b + hp_a) / hp_a[0]])


KW = k_filter()


def k_loudness(x):
    """The loudest 50 ms after K-weighting: the level a listener hears, so a bright coin shimmer is not set as loud as a
    dull thud of the same RMS. New clips are matched to the clip they replace with it (level_k)."""
    return loudness(signal.sosfilt(KW, x))


def fade(n, rising=True):
    k = np.sin(0.5 * np.pi * np.arange(n) / max(1, n)) ** 2
    return k if rising else k[::-1]


def limit(x, ceiling):
    """Look-ahead peak limiter: the gain never lets |x| pass the ceiling (min filter over ±4 ms, then a window of the
    same width, so the smoothed gain at every sample stays under the one that sample needs)."""
    a = np.abs(x)
    need = np.minimum(1.0, ceiling / np.maximum(a, 1e-12))
    half = int(0.004 * RATE)
    g = minimum_filter1d(need, size=2 * half + 1, mode='nearest')
    w = np.hanning(2 * half + 3)[1:-1]
    g = np.convolve(g, w / w.sum(), mode='same')
    return x * np.minimum(g, 1.0)


HP = signal.butter(2, 28, 'highpass', fs=RATE, output='sos')


# ---------------------------------------------------------------- measures

def measure(x):
    """What the picks and the review look at."""
    env = envelope(x)
    top = env.max()
    peak_f = int(np.argmax(env))
    above = np.nonzero(env >= top - 35)[0]
    onset_f = int(above[0]) if len(above) else 0
    # main transient: the first arrival within 6 dB of the peak, walked back to the foot of its attack (a quiet
    # pre-whoosh before it is skipped; a loud sustained body does not move it)
    rise = np.diff(env, prepend=env[0])
    loud = np.nonzero(env[onset_f:] >= top - 6)[0]
    hit_f = onset_f + int(loud[0]) if len(loud) else onset_f
    while hit_f > onset_f and rise[hit_f] > 1.0:
        hit_f -= 1
    tail = np.nonzero(env >= top + db(TAIL_FLOOR))[0]
    end_f = int(tail[-1]) if len(tail) else len(env) - 1
    # separate events: envelope peaks 10 dB over the dip before them, 60 ms apart
    sm = np.convolve(env, np.ones(5) / 5, mode='same')
    peaks, _ = signal.find_peaks(sm, prominence=10, distance=int(0.06 / FRAME), height=top - 25)
    seg = x[int(onset_f * FRAME * RATE):int((end_f + 1) * FRAME * RATE) + 1]
    if len(seg) < 1024:
        seg = np.pad(seg, (0, 1024 - len(seg)))
    f, _, Z = signal.stft(seg, RATE, nperseg=1024, noverlap=768)
    P = np.abs(Z) ** 2
    spec = P.sum(axis=1) + 1e-18
    centroid = float((f * spec).sum() / spec.sum())
    harsh = float(spec[(f >= 2000) & (f <= 5000)].sum() / spec[f >= 60].sum())
    band = P[(f >= 100) & (f <= 12000)] + 1e-18
    flat_frames = np.exp(np.log(band).mean(axis=0)) / band.mean(axis=0)
    wts = band.sum(axis=0)
    flatness = float((flat_frames * wts).sum() / wts.sum())
    # tonality: share of each frame's energy in its 8 strongest bins (bells and chimes high, hiss and rumble low)
    top8 = np.sort(band, axis=0)[-8:].sum(axis=0) / band.sum(axis=0)
    tonality = float((top8 * wts).sum() / wts.sum())
    total = spec[f > 40].sum()
    bands = [float(spec[(f > a) & (f <= b)].sum() / total) for a, b in ((40, 250), (250, 2000), (2000, 5000), (5000, 22050))]
    # dominant pitch drift (semitones, first third to last third of the active part)
    act = slice(int(onset_f * FRAME * RATE), int((end_f + 1) * FRAME * RATE))
    drift = pitch_drift(x[act])
    active = env[onset_f:end_f + 1]
    third = max(1, len(active) // 3)
    climax = np.convolve(env, np.ones(20) / 20, mode='same')
    return {
        'raw_s': len(x) / RATE,
        'lead_ms': onset_f * FRAME * 1000,
        'hit_ms': hit_f * FRAME * 1000,
        'attack_ms': (peak_f - hit_f) * FRAME * 1000,
        'len_s': (end_f - onset_f + 1) * FRAME,
        'end_s': (end_f + 1) * FRAME,
        'events': int(len(peaks)),
        'centroid': centroid,
        'harsh': harsh,
        'flatness': flatness,
        'tonality': tonality,
        'lo': bands[0], 'mid': bands[1], 'hi': bands[2], 'air': bands[3],
        'dense': float((env[onset_f:end_f + 1] > top - 10).mean()),
        'rise_db': float(active[-third:].mean() - active[:third].mean()),
        'climax_rel': float((np.argmax(climax[onset_f:end_f + 1])) / max(1, end_f - onset_f)),
        'drift': drift,
        'clipped': float((np.abs(x) > 0.985).mean()),
        'peak': float(np.abs(x).max()),
    }


def pitch_drift(x):
    if len(x) < 4096:
        return 0.0
    third = len(x) // 3

    def dominant(part):
        f, P = signal.welch(part, RATE, nperseg=min(4096, len(part)))
        keep = (f > 150) & (f < 6000)
        return f[keep][np.argmax(P[keep])]
    a, b = dominant(x[:third]), dominant(x[-third:])
    return float(12 * np.log2(b / a))


# ---------------------------------------------------------------- tuning to the music

NAMES = ['C', 'C#', 'D', 'D#', 'E', 'F', 'F#', 'G', 'G#', 'A', 'A#', 'B']


def chroma(x, n=8192, hop=2048):
    if len(x) < n:
        x = np.pad(x, (0, n - len(x)))
    freqs = np.fft.rfftfreq(n, 1 / RATE)
    keep = (freqs > 80) & (freqs < 5000)
    pc = ((np.round(12 * np.log2(freqs[keep] / 440.0)) + 9) % 12).astype(int)
    win = np.hanning(n)
    c = np.zeros(12)
    for s in range(0, len(x) - n + 1, hop):
        mag = np.abs(np.fft.rfft(x[s:s + n] * win))[keep]
        np.add.at(c, pc, mag)
    return c / (c.sum() + 1e-12)


def music_chroma(cfg):
    if not cfg.get('key_chroma'):
        raw = subprocess.run(['ffmpeg', '-v', 'error', '-i', MUSIC, '-f', 'f32le', '-ac', '1', '-ar', str(RATE), '-'],
                             check=True, capture_output=True).stdout
        x = np.frombuffer(raw, np.float32).astype(np.float64)
        cfg['key_chroma'] = [round(float(v), 4) for v in chroma(x, hop=16384)]
        save(cfg)
    return np.array(cfg['key_chroma'])


def best_shift(x, key):
    """Semitones (-2..2) that make a tonal clip agree best with the chroma of the game's music; 0 when it is not tonal
    enough or the gain is small."""
    c = chroma(x)
    if c.max() < 2.0 / 12:
        return 0
    base = np.corrcoef(c, key)[0, 1]
    best = max(range(-2, 3), key=lambda s: np.corrcoef(np.roll(c, s), key)[0, 1])
    return best if np.corrcoef(np.roll(c, best), key)[0, 1] - base >= 0.08 else 0


NOTE_INDEX = {n: i for i, n in enumerate(NAMES)}


def note_midi(note):
    """'E5' -> 76; a bare pitch class ('E') -> its index (0-11)."""
    name = note.rstrip('-0123456789')
    pc = NOTE_INDEX[name]
    return pc if name == note else pc + 12 * (int(note[len(name):]) + 1)


def note_shift(midi, note):
    """Semitones from a measured pitch to a note: the nearest octave of a pitch class, or that exact note."""
    target = note_midi(note)
    if target < 12 and not any(c.isdigit() for c in note):
        d = (target - midi) % 12
        return d - 12 if d > 6 else d
    return target - midi


def fundamental(x, win=0.25):
    """Fundamental (Hz, MIDI, confidence) of a tonal one-shot: harmonic sum of candidates from 70 Hz to 2 kHz in the
    quarter second after its attack, refined to the strongest bin near the winner."""
    m = measure(x)
    s = int((m['hit_ms'] / 1000 + 0.015) * RATE)
    seg = x[s:s + int(win * RATE)]
    if len(seg) < 2048:
        seg = np.pad(seg, (0, 2048 - len(seg)))
    n = 1 << 17
    sp = np.abs(np.fft.rfft(seg * np.hanning(len(seg)), n))
    fr = np.fft.rfftfreq(n, 1 / RATE)
    smax = np.maximum.reduce([np.roll(sp, k) for k in range(-3, 4)])
    cands = np.exp(np.linspace(np.log(70), np.log(2000), 1400))
    score = np.zeros(len(cands))
    for h in range(1, 7):
        f = cands * h
        ok = f < 9000
        score[ok] += smax[np.searchsorted(fr, f[ok])] / h ** 0.5
    best = cands[int(np.argmax(score))]
    i = int(np.searchsorted(fr, best))
    j = i - 40 + int(np.argmax(sp[i - 40:i + 40]))
    hz = float(fr[j])
    return hz, float(69 + 12 * np.log2(hz / 440.0)), float(score.max() / (np.median(score) + 1e-12))


# ---------------------------------------------------------------- build

def trimmed(x, e, spec):
    """Start, tail and length rules of one take (before levelling)."""
    m = measure(x)
    kind = e.get('kind', 'onset')
    start = spec.get('start')
    if start is None:
        start = m['hit_ms' if kind == 'impact' else 'lead_ms'] / 1000 - 0.003
        if kind == 'keep':
            start = 0.0
    start = max(0.0, start)
    end = spec.get('end') or (m['end_s'] + 0.02)
    y = x[int(start * RATE):int(end * RATE)].copy()
    if spec.get('decay'):
        # the takes come out dense and sustained; an impact needs a fast fall: full level for `hold`, then -20 dB
        # every `t20` seconds (the generated tail keeps its timbre, it just dies sooner)
        hold, t20 = spec['decay']
        t = np.arange(len(y)) / RATE - hold - 0.003
        y *= np.where(t > 0, 10 ** (-np.maximum(t, 0) / t20), 1.0)
        tail = np.nonzero(envelope(y) >= envelope(y).max() + db(TAIL_FLOOR))[0]
        if len(tail):
            y = y[:min(len(y), int((tail[-1] + 1) * FRAME * RATE) + int(0.02 * RATE))]
    cut_by_window = m['end_s'] >= m['raw_s'] - 0.03      # still sounding when the generated clip ends
    if e.get('fit'):
        to, after = e['fit']['to'], e['fit']['after']
        sm = np.convolve(envelope(y), np.ones(20) / 20, mode='same')
        climax = spec.get('climax') or max(0.05, np.argmax(sm) * FRAME)
        ratio = climax / to
        y = tempo(y, ratio)
        k = min(len(y), int(0.03 * RATE))
        y[-k:] *= fade(k, rising=False)                  # the content may end before the fade below
        n = int(round((to + after) * RATE))
        y = np.pad(y, (0, max(0, n - len(y))))[:n]
        k = int(after * RATE)
        y[-k:] *= fade(k, rising=False)
        return y
    max_s = spec.get('max_s') or per_variant(e['max_s'], 0)
    if len(y) > max_s * RATE or cut_by_window:
        y = y[:int(max_s * RATE)]
        k = int(min(0.35 * len(y) / RATE, 0.3) * RATE)
        y[-k:] *= fade(k, rising=False)
    return y


def per_variant(value, v):
    return value[v] if isinstance(value, list) else value


def max_for_prompt(e, k):
    """The length cap of the variants made from prompt k (max_s may be one value per variant)."""
    if not isinstance(e['max_s'], list):
        return e['max_s']
    groups = e.get('groups') or [0] * e['variants']
    return e['max_s'][groups.index(k)] if k in groups else max(e['max_s'])


def variant_spec(e, v):
    """The pick of variant v as a list of layers {take, semitones, gain_db, at, tune, max_s, decay, ...}."""
    layers = variant_layers(e, v)
    dec = e.get('decay')
    if dec and (dec[0] is None or isinstance(dec[0], list)):
        dec = dec[v]
    if dec:
        for layer in layers:
            layer.setdefault('decay', dec)
    return layers


def variant_layers(e, v):
    max_s = per_variant(e['max_s'], v)
    if e.get('derive'):
        out = []
        for li, layer in enumerate(e['derive']['layers']):
            if layer.get('from', 0) > v or ('only' in layer and v not in layer['only']):
                continue
            out.append({'take': e['pick_layers'][li], 'semitones': per_variant(layer.get('semitones', 0), v),
                        'gain_db': per_variant(layer.get('gain_db', 0.0), v), 'at': per_variant(layer.get('at', 0.0), v),
                        'tune': layer.get('tune', False), 'max_s': per_variant(layer.get('max_s', max_s), v),
                        **{k: per_variant(layer[k], v) for k in ('start', 'end', 'note', 'lp', 'hp', 'reverse', 'kind',
                                                                 'stretch', 'source')
                           if k in layer},
                        # decay is [hold, s per -20 dB], or one such pair per variant
                        **({'decay': layer['decay'][v] if isinstance(layer['decay'][0], list) else layer['decay']}
                           if layer.get('decay') else {})})
        return out
    p = e['pick'][v]
    if isinstance(p, int):
        p = {'take': p}
    return [{'semitones': 0, 'gain_db': 0.0, 'at': 0.0, 'tune': e.get('tune', False), 'max_s': max_s, **p}]


def render_variant(eid, e, v, key, cache, shifts):
    layers = []
    for spec in variant_spec(e, v):
        # a layer may come from a kit (kit_celesta, kit_boom...): instrument notes and hits shared by many cues, so the
        # whole game speaks with one palette
        src = spec.get('source') or eid
        n = spec['take'] if src == eid else (src, spec['take'])
        if n not in cache:
            cache[n] = read_take(src, spec['take'])
        x = cache[n]
        st = spec['semitones']
        le = {**e, 'kind': spec['kind']} if spec.get('kind') else e
        if spec.get('note'):
            # an exact note of the game's key: the take's own fundamental is measured and moved there (a pitch class
            # such as 'E' goes to the nearest E; 'E5' to that octave), then the variant's interval is added
            if ('f0', n) not in shifts:
                shifts[('f0', n)] = fundamental(trimmed(x, le, {**spec, 'decay': None}))[1]
            st += note_shift(shifts[('f0', n)], spec['note'])
        elif spec['tune']:
            if n not in shifts:
                shifts[n] = best_shift(trimmed(x, le, spec), key)
            st += shifts[n]
        if spec.get('stretch'):
            x = tempo(x, 1 / spec['stretch'])
        if st:
            x = pitch(x, st)
        y = trimmed(x, le, spec)
        if spec.get('hp'):
            y = signal.sosfilt(signal.butter(2, spec['hp'], 'highpass', fs=RATE, output='sos'), y)
        if spec.get('lp'):
            y = signal.sosfilt(signal.butter(2, spec['lp'], 'lowpass', fs=RATE, output='sos'), y)
        if spec.get('reverse'):
            # a swell that sucks in towards the moment it ends on (the tail of a chime played backwards)
            y = y[::-1].copy()
            k = min(len(y), int(0.006 * RATE))
            y[-k:] *= fade(k, rising=False)
        layers.append((y, spec['gain_db'], spec['at'], st))
    end = max(int(round(at * RATE)) + len(y) for y, _, at, _ in layers)
    mix = np.zeros(end)
    for y, g, at, _ in layers:
        s = int(round(at * RATE))
        mix[s:s + len(y)] += y * 10 ** (g / 20)
    return mix, [st for *_, st in layers]


def master(x, target_db, e, meter=loudness):
    x = signal.sosfilt(HP, x)
    if e.get('delay_s'):
        x = np.concatenate([np.zeros(int(e['delay_s'] * RATE)), x])
    rise, fall = int(0.0012 * RATE), int(0.015 * RATE)
    if not e.get('delay_s'):
        x[:rise] *= fade(rise)
    x[-fall:] *= fade(fall, rising=False)
    if e.get('hush'):
        x = np.concatenate([x, np.zeros(int(round(e['hush'] * RATE)))])
    target = 10 ** (target_db / 20)
    gain = target / max(1e-9, meter(x))
    ceiling = PEAK_CAP * 0.985
    for _ in range(5):
        y = x * gain
        over = np.abs(y).max() / ceiling
        if over > 10 ** (MAX_LIMIT_DB / 20):
            gain *= 10 ** (MAX_LIMIT_DB / 20) / over
            y = x * gain
        if np.abs(y).max() > ceiling:
            y = limit(y, ceiling)
        got = meter(y)
        if abs(db(got) - target_db) < 0.05:
            break
        if np.abs(x * gain).max() / ceiling >= 10 ** (MAX_LIMIT_DB / 20) * 0.999 and got < target:
            break
        gain *= target / max(got, 1e-9)
    y[0] = y[-1] = 0.0
    reduction = max(0.0, db(np.abs(x * gain).max() / ceiling))
    return y, reduction


def pcm16(x):
    return (np.clip(x, -1, 1) * 32767).round().astype('<i2')


def wav_bytes(x):
    import io
    buf = io.BytesIO()
    with wave.open(buf, 'wb') as w:
        w.setnchannels(1)
        w.setsampwidth(2)
        w.setframerate(RATE)
        w.writeframes(pcm16(x).tobytes())
    return buf.getvalue()


def build_effect(eid, e, key):
    cache, shifts, out = {}, {}, []
    perceptual = bool(e.get('level_k'))
    targets = [k + per_variant(e.get('trim_db', 0.0), v) for v, k in enumerate(e['level_k'])] if perceptual else levels(e)
    for v, target in enumerate(targets):
        mix, sts = render_variant(eid, e, v, key, cache, shifts)
        y, red = master(mix, target, e, k_loudness if perceptual else loudness)
        data = wav_bytes(y)
        q = pcm16(y).astype(np.float64) / 32768
        out.append((v, data, {'seconds': round(len(y) / RATE, 3), 'level_db': round(db(loudness(q)), 2),
                              'level_k': round(db(k_loudness(q)), 2), 'target_db': round(target, 2),
                              'got_db': round(db((k_loudness if perceptual else loudness)(q)), 2), 'peak': round(float(np.abs(q).max()), 3),
                              'limited_db': round(red, 1), 'semitones': [round(s, 2) for s in sts]}))
    return out


def check_rules(eid, e, infos):
    bad = []
    for v, info in enumerate(infos):
        if info['got_db'] < info['target_db'] - 1.0:
            bad.append(f'{eid}_{v}: {info["got_db"]} dB, {info["target_db"]} wanted (peaks too high)')
        if e.get('exact_s') and abs(info['seconds'] - e['exact_s']) > 0.005:
            bad.append(f'{eid}_{v}: {info["seconds"]} s, {e["exact_s"]} s wanted')
    if e.get('ordered') == 'longer_louder':
        for v in range(1, len(infos)):
            if not (infos[v]['seconds'] > infos[v - 1]['seconds'] and infos[v]['level_db'] > infos[v - 1]['level_db']):
                bad.append(f'{eid}_{v}: not longer and louder than {eid}_{v - 1}')
    return bad


FOLDER_META = """fileFormatVersion: 2
guid: {guid}
folderAsset: yes
DefaultImporter:
  externalObjects: {{}}
  userData: 
  assetBundleName: 
  assetBundleVariant: 
"""


def write_meta(path):
    folder = os.path.dirname(path)
    if os.path.normpath(folder) != os.path.normpath(AUDIO) and not os.path.exists(folder + '.meta'):
        guid = hashlib.md5(f'last-wish/pixellab-sfx/folder/{os.path.basename(folder)}'.encode()).hexdigest()
        with open(folder + '.meta', 'w', encoding='utf-8', newline='\n') as f:
            f.write(FOLDER_META.format(guid=guid))
    meta = path + '.meta'
    if os.path.exists(meta):
        return
    guid = hashlib.md5(f'last-wish/pixellab-sfx/{os.path.basename(path)}'.encode()).hexdigest()
    with open(meta, 'w', encoding='utf-8', newline='\n') as f:
        f.write(META.format(guid=guid))


def keep_old():
    """The clips before PixelLab, once, for the before/after page (not committed)."""
    if os.path.isdir(OLD):
        return
    os.makedirs(OLD)
    for f in os.listdir(AUDIO):
        if f.endswith('.wav') and f != 'last_wish_theme.wav':
            shutil.copy2(os.path.join(AUDIO, f), os.path.join(OLD, f))


def cmd_levels(args):
    """level_k of every variant = the K-weighted loudest 50 ms of the clip it replaces (Tools/PixelLab/sfx/old/), so the
    mix the earlier clips were balanced to (against each other and the music) stays the same to the ear."""
    keep_old()
    cfg = load()
    for eid in ids_of(cfg, args.ids):
        e = cfg['effects'][eid]
        vals = []
        for v in range(e['variants']):
            path = os.path.join(OLD, f'{eid}_{v}.wav')
            if not os.path.exists(path):
                sys.exit(f'{path} missing')
            vals.append(round(db(k_loudness(read_clip(path))), 2))
        e['level_k'] = vals
        print(eid, vals)
    save(cfg)


def cmd_build(args):
    cfg = load()
    key = music_chroma(cfg)
    problems = []
    if not args.check:
        keep_old()
    for eid in ids_of(cfg, args.ids):
        e = cfg['effects'][eid]
        if e.get('made_by') or e.get('variants', 1) == 0:
            continue   # synthesized by code (its own --check), or a kit of notes other cues are built from
        if not (e.get('pick') or e.get('pick_layers')):
            print(eid, 'has no picks yet')
            continue
        results = build_effect(eid, e, key)
        problems += check_rules(eid, e, [i for *_, i in results])
        stale = clip_path(eid, e['variants'])
        if os.path.exists(stale):
            problems.append(f'stale: {os.path.basename(stale)} (the game would load it)')
        for v, data, info in results:
            path = clip_path(eid, v)
            os.makedirs(os.path.dirname(path), exist_ok=True)
            digest = hashlib.sha1(data).hexdigest()[:12]
            if args.check:
                same = os.path.exists(path) and hashlib.sha1(open(path, 'rb').read()).hexdigest()[:12] == digest
                if not same:
                    problems.append(f'differs: {eid}_{v}.wav')
                continue
            with open(path, 'wb') as f:
                f.write(data)
            write_meta(path)
            info['sha1'] = digest
        if not args.check:
            cfg = load()
            cfg['effects'][eid]['installed'] = [i for *_, i in results]
            save(cfg)
        print(eid + ': ' + '  '.join(f'{i["seconds"]:.2f}s {i["level_db"]:.1f}dB pk{i["peak"]:.2f}'
                                     + (f' lim{i["limited_db"]}' if i['limited_db'] else '')
                                     + (f' st{i["semitones"]}' if any(i['semitones']) else '') for *_, i in results), flush=True)
    for p in problems:
        print('PROBLEM', p)
    if args.check:
        print('ok' if not problems else f'{len(problems)} problem(s)')
    if problems:
        sys.exit(1)


# ---------------------------------------------------------------- pick

def score(m, e, k=0):
    s = 0.0
    kind = e.get('kind', 'onset')
    lo, hi = per_variant(e.get('min_s', 0.0), k), e.get('exact_s') or max_for_prompt(e, k)
    if m['len_s'] < lo:
        s -= 4 * (lo - m['len_s']) / max(lo, 0.05)
    if m['len_s'] > 1.5 * hi and not e.get('fit'):
        s -= min(2.0, m['len_s'] / hi - 1.5)
    if kind == 'impact':
        s -= max(0.0, m['attack_ms'] - 12) / 25
        s -= 0.6 * max(0, m['events'] - 1)
    if kind in ('onset', 'keep') and e.get('single'):
        s -= 0.6 * max(0, m['events'] - 1)
    if e.get('fit') or kind == 'riser':
        s += 2 * m['climax_rel'] + max(-1.0, min(1.5, m['rise_db'] / 10))
    if e.get('tonal'):
        s -= 3 * m['flatness']
    if e.get('soft'):
        s -= 5 * max(0.0, m['harsh'] - 0.25)
    if e.get('clean'):
        # the cues the user liked are clear and musical: reward tonal peaks, punish noise and flat walls of sound
        s += 2.5 * m['tonality'] - 2.0 * m['flatness'] - 2.0 * max(0.0, m['dense'] - 0.5)
        # ...and warm: the liked ones sit in the middle (250 Hz-2 kHz); takes that are only shimmer above 5 kHz sound thin and shrill
        s += 1.5 * m['mid'] - 1.5 * max(0.0, m['air'] - 0.6)
    # every cue (round 4): not harsh (2-5 kHz), not only shimmer, not a wall of sound, few separate events, some body
    s -= 3.0 * max(0.0, m['harsh'] - 0.3) + 2.0 * max(0.0, m['air'] - 0.5) + 2.0 * max(0.0, m['dense'] - 0.65)
    s -= 0.4 * max(0, m['events'] - 2) - 0.8 * m['mid']
    s -= 20 * m['clipped']
    return s


_MEASURES = {}


def measure_cached(eid, n):
    if (eid, n) not in _MEASURES:
        _MEASURES[(eid, n)] = measure(read_take(eid, n))
    return _MEASURES[(eid, n)]


def note_clarity(eid, n):
    """Bonus for a take that is one clear note (a ladder built from it must sound in tune)."""
    conf = fundamental(read_take(eid, n))[2]
    return min(3.0, np.log10(max(conf, 1.0)))


def note_fit(eid, n, layer):
    """Clear single note, and close to where the layer needs it: Rubber Band keeps a mallet note natural for a few
    semitones; beyond that it turns glassy or dull, so far shifts lose points."""
    hz, midi, conf = fundamental(read_take(eid, n))
    st = layer.get('semitones', 0)
    mean = float(np.mean(st)) if isinstance(st, list) else st
    shift = abs(note_shift(midi, layer['note']) + mean)
    return min(3.0, np.log10(max(conf, 1.0))) - 0.35 * max(0.0, shift - 3.0)


def cmd_pick(args):
    cfg = load()
    for eid in ids_of(cfg, args.ids):
        e = cfg['effects'][eid]
        takes = e.get('takes', [])
        if e.get('made_by') or e.get('variants', 1) == 0 or not takes and not e.get('derive'):
            continue
        if (e.get('pick') or e.get('pick_layers')) and not args.force:
            continue
        ms = {n: measure_cached(eid, n) for n in range(1, len(takes) + 1) if candidate(e, takes[n - 1]) and os.path.exists(take_path(eid, n))}
        ranked = {}
        for k in sorted({slot_of(e, i) for i in range(len(e['prompts']))}):
            ns = [n for n in ms if slot_of(e, takes[n - 1]['prompt']) == k and candidate(e, takes[n - 1])]
            ranked[k] = sorted(ns, key=lambda n: -score(ms[n], e, k))
        if e.get('derive'):
            if e.get('pick_layers') and not args.force:
                continue
            picks, used = [], {}
            for layer in e['derive']['layers']:
                k = layer['prompt']
                src = layer.get('source') or eid
                le = {**(cfg['effects'][src] if src != eid else e), **layer.get('score', {})}
                if layer.get('kind'):
                    le['kind'] = layer['kind']
                if src == eid:
                    pool, mm = ranked[k], ms
                else:
                    st = cfg['effects'][src]['takes']
                    pool = [n for n in range(1, len(st) + 1) if slot_of(cfg['effects'][src], st[n - 1]['prompt']) == k
                            and candidate(cfg['effects'][src], st[n - 1]) and os.path.exists(take_path(src, n))]
                    mm = {n: measure_cached(src, n) for n in pool}
                order = sorted(pool, key=lambda n: -(score(mm[n], le, k) + (note_fit(src, n, layer) if layer.get('note') else 0)))
                if not order:
                    sys.exit(f'{eid}: no takes for layer {layer}')
                nth = layer['take_rank'] if 'take_rank' in layer else used.get((src, k), 0) if layer.get('own_take') else 0
                picks.append(order[min(nth, len(order) - 1)])
                used[(src, k)] = used.get((src, k), 0) + 1
            e['pick_layers'] = picks
        else:
            if e.get('pick') and not args.force:
                continue
            groups = e.get('groups') or [0] * e['variants']
            used = {k: 0 for k in ranked}
            pick = []
            for g in groups:
                r = ranked[g]
                pick.append(r[used[g] % len(r)])
                used[g] += 1
            e['pick'] = pick
        cfg['effects'][eid] = e
        save(cfg)
        print(eid, e.get('pick') or e.get('pick_layers'))


# ---------------------------------------------------------------- review sheets

def spectro_image(x, width_px, height=96):
    from PIL import Image
    n, hop = 1024, max(64, int(len(x) / max(1, width_px)))
    if len(x) < n:
        x = np.pad(x, (0, n - len(x)))
    frames = range(0, len(x) - n + 1, hop)
    win = np.hanning(n)
    S = np.array([np.abs(np.fft.rfft(x[s:s + n] * win)) for s in frames]).T
    freqs = np.fft.rfftfreq(n, 1 / RATE)
    rows = np.geomspace(40, 18000, height)
    idx = np.clip(np.searchsorted(freqs, rows), 1, len(freqs) - 1)
    Sl = 20 * np.log10(S[idx] + 1e-9)
    Sl = np.clip((Sl - (Sl.max() - 80)) / 80, 0, 1)[::-1]
    r = (255 * np.clip(1.6 * Sl - 0.2, 0, 1)).astype(np.uint8)
    g = (255 * np.clip(1.8 * Sl - 0.7, 0, 1)).astype(np.uint8)
    b = (255 * np.clip(Sl * 1.2, 0, 1) * (1 - 0.6 * Sl)).astype(np.uint8)
    return Image.fromarray(np.stack([r, g, b], axis=-1)).resize((len(frames), height))


def cmd_review(args):
    from PIL import Image, ImageDraw, ImageFont
    cfg = load()
    os.makedirs(REVIEW, exist_ok=True)
    try:
        font = ImageFont.truetype('consola.ttf', 13)
    except OSError:
        font = ImageFont.load_default()
    px_s = 320
    for eid in ids_of(cfg, args.ids):
        e = cfg['effects'][eid]
        takes = e.get('takes', [])
        if not takes:
            continue
        picked = set()
        if e.get('pick'):
            picked |= {p if isinstance(p, int) else p['take'] for p in e['pick']}
        if e.get('pick_layers'):
            picked |= set(e['pick_layers'])
        rows = []
        for n, t in enumerate(takes, 1):
            if not candidate(e, t) or not os.path.exists(take_path(eid, n)):
                continue
            x = read_take(eid, n)
            m = measure(x)
            w = max(60, int(len(x) / RATE * px_s))
            im = spectro_image(x, w)
            d = ImageDraw.Draw(im)
            for at, colour in ((m['lead_ms'] / 1000, (60, 255, 90)), (m['hit_ms'] / 1000, (255, 60, 60)),
                               (m['end_s'], (255, 230, 60)), (m['lead_ms'] / 1000 + (e.get('exact_s') or max_for_prompt(e, slot_of(e, t['prompt']))), (255, 60, 255))):
                xx = int(at * px_s)
                d.line([(xx, 0), (xx, im.height)], fill=colour, width=1)
            env = envelope(x)
            pts = [(int(i * FRAME * px_s), int(im.height - 2 - max(0, (v + 70) / 70) * (im.height - 4))) for i, v in enumerate(env)]
            d.line(pts, fill=(255, 255, 255), width=1)
            label = (f'{"*" if n in picked else " "}#{n} p{t["prompt"]} raw {m["raw_s"]:.2f}s len {m["len_s"]:.2f}s lead {m["lead_ms"]:.0f}ms '
                     f'hit {m["hit_ms"]:.0f}ms att {m["attack_ms"]:.0f}ms ev {m["events"]} cen {m["centroid"] / 1000:.1f}k '
                     f'harsh {m["harsh"]:.2f} flat {m["flatness"]:.2f} ton {m["tonality"]:.2f} dense {m["dense"]:.2f} rise {m["rise_db"]:+.0f}dB clim {m["climax_rel"]:.2f} '
                     f'drift {m["drift"]:+.1f}st pk {m["peak"]:.2f} sc {score(m, e, slot_of(e, t["prompt"])):+.2f}')
            rows.append((label, im))
        W = max(900, max(im.width for _, im in rows) + 10)
        H = sum(im.height + 22 for _, im in rows) + 40
        sheet = Image.new('RGB', (W, H), (24, 26, 38))
        d = ImageDraw.Draw(sheet)
        d.text((6, 6), f'{eid}: {e["use"]}  (max {e["max_s"]}s, {e["variants"]} variants, kind {e.get("kind", "onset")})', fill=(255, 255, 255), font=font)
        y = 30
        for label, im in rows:
            d.text((6, y), label, fill=(230, 220, 160) if label.startswith('*') else (200, 200, 210), font=font)
            sheet.paste(im, (6, y + 18))
            y += im.height + 22
        path = os.path.join(REVIEW, f'{flat(eid)}.png')
        sheet.save(path)
        print(path)


# ---------------------------------------------------------------- preview

SECTIONS = [('Cartas', ['card_lift', 'card_play', 'card_draw', 'card', 'reward', 'open_pack', 'card_burn']),
            ('Combate', ['attack_warrior', 'attack_rogue', 'attack_mage', 'attack', 'hit', 'poison', 'self_wound', 'block', 'guard_hit', 'guard_break',
                         'enemy_guard', 'buff', 'debuff', 'reaction', 'death', 'end_turn', 'win']),
            ('Menús y mapa', ['nav', 'confirm', 'cancel', 'error', 'travel', 'purchase']),
            ('El Brujo y La Alquimista', ['upgrade_cast', 'upgrade', 'fusion_swirl', 'fusion']),
            ('Gachapón', ['gacha_coin_toss', 'gacha_coin_slot', 'gacha_churn', 'gacha_crank', 'gacha_zap', 'gacha_tease', 'gacha_thunk',
                          'gacha_pop', 'gacha_bounce', 'gacha_hop', 'gacha_wobble', 'gacha_open', 'gacha_tier', 'gacha_golden',
                          'gacha_keep', 'gacha_stash', 'gacha_dust']),
            ('Kit (notas y golpes que usan los demás; no se instalan)', ['kit_celesta', 'kit_marimba', 'kit_harp', 'kit_bell', 'kit_choir',
                                                                         'kit_brass', 'kit_boom', 'kit_shimmer'])]


def read_clip(path):
    with wave.open(path) as w:
        return np.frombuffer(w.readframes(w.getnframes()), '<i2').astype(np.float64) / 32768.0


def t_round(t):
    """A take index that changes from one card to the next (round-robin like SoundPlayer)."""
    return int(round(t * 10)) % 3


class Mix:
    def __init__(self, seconds):
        self.x = np.zeros(int(seconds * RATE) + RATE * 5)
        self.end = 0

    def add(self, at, clip, gain=1.0):
        s = int(round(at * RATE))
        self.x[s:s + len(clip)] += clip * gain
        self.end = max(self.end, s + len(clip))

    def write(self, path, until=None):
        y = self.x[:int(until * RATE) if until else self.end]
        with open(path, 'wb') as f:
            f.write(wav_bytes(y))


def scene_mixes(folder):
    """Whole scenes at the game's timing from the clips in `folder`: fights (one per hero, with enemies' own sounds), the
    two room shows, a purge, the five pulls of the gachapón and a reward screen. A cue missing in `folder` (the clips before
    the new cues existed) plays what played then, or nothing."""
    clips = {}
    then = {'card_lift': 'confirm', 'card_play': 'card', 'card_burn': 'death', 'attack_warrior': 'attack', 'attack_rogue': 'attack',
            'attack_mage': 'attack', 'poison': 'hit', 'self_wound': 'hit'}

    def c(name, v=0):
        if (name, v) not in clips:
            path = os.path.join(folder, *name.split('/')[:-1], f'{name.split("/")[-1]}_{v}.wav')
            if not os.path.exists(path) and name in then:
                return c(then[name], v)
            if not os.path.exists(path) and name.endswith('_death'):
                return c('death', 0)
            clips[(name, v)] = read_clip(path) if os.path.exists(path) else np.zeros(1)
        return clips[(name, v)]

    out = {}
    strike = 4 / 12

    def draw(m, t, n):
        for k in range(n):
            m.add(t + 0.12 * k, c('card_draw', min(k, 4)))

    def play(m, t, blow=None, weight=0, hero='warrior'):
        m.add(t, c('card_lift', t_round(t)))
        t += 0.4
        m.add(t, c('card_play', t_round(t)))
        if blow == 'attack':
            m.add(t + strike, c('attack_' + hero, 2 * weight + t_round(t) % 2))
        return t

    for hero, foes in (('warrior', ('skeleton', 'bat')), ('rogue', ('slime', 'crow')), ('mage', ('wraith', 'golem'))):
        m = Mix(16)
        t = 0.3
        draw(m, t, 5); t += 1.0
        for w in range(3):
            play(m, t, 'attack', w, hero); t += 1.1
        t0 = play(m, t); m.add(t0 + 0.02, c('block', 0)); t += 0.9
        t0 = play(m, t); m.add(t0 + strike, c('enemy_guard', 0)); t += 1.0
        t0 = play(m, t, 'attack', 2, hero); m.add(t0 + strike + 0.04, c(f'Enemies/{foes[0]}_death', 0)); t += 1.6
        m.add(t, c('end_turn', 0)); t += 0.6
        for k, (name, v) in enumerate((('guard_hit', 0), ('hit', 0), ('hit', 3))):
            m.add(t, c(f'Enemies/{foes[1]}_attack', k % 2)); m.add(t, c(name, v)); t += 0.45
        t += 0.4
        m.add(t, c('poison', 0)); t += 0.5          # her poison ticks at the start of her turn
        draw(m, t, 5); t += 1.0
        if hero == 'warrior':                       # a Furia card: she pays HP
            t0 = play(m, t); m.add(t0 + 0.1, c('self_wound', 0)); t += 0.9
        t0 = play(m, t, 'attack', 1, hero); m.add(t0 + strike + 0.04, c(f'Enemies/{foes[1]}_death', 0)); t += 1.5
        m.add(t, c('win', 0)); t += 1.6
        out['combate-' + {'warrior': 'guerrera', 'rogue': 'picara', 'mage': 'mago'}[hero]] = (m, t)
    m = Mix(3.5)
    m.add(0.2, c('purchase', 0)); m.add(0.2, c('card_burn', 0))
    out['purga'] = (m, 3.0)
    m = Mix(3)
    m.add(0.2, c('confirm', 0)); m.add(8 / 12 + 0.2, c('upgrade_cast', 0)); m.add(8 / 12 + 0.2 + 0.30, c('upgrade', 0))
    out['brujo-mejora'] = (m, 3.0)
    m = Mix(3.4)
    m.add(0.1, c('purchase', 0)); m.add(9 / 12 + 0.2, c('fusion_swirl', 0)); m.add(9 / 12 + 0.2 + 0.5, c('fusion', 0))
    out['alquimista-fusion'] = (m, 3.4)
    m = Mix(9)
    t = 0.2
    for k in range(4):
        m.add(t, c('nav', k % 3)); t += 0.22
    m.add(t, c('confirm', 0)); t += 0.6
    m.add(t, c('open_pack', 0)); t += 0.5
    for k in range(3):
        m.add(t + 0.09 * k, c('card', k))
    t += 1.0
    m.add(t, c('reward', 0)); t += 0.9
    m.add(t, c('card', 1)); t += 0.6
    m.add(t, c('purchase', 1)); t += 0.6
    m.add(t, c('error', 0)); t += 0.5
    m.add(t, c('cancel', 0)); t += 0.5
    m.add(t, c('travel', 0)); t += 0.8
    out['menus-y-recompensas'] = (m, t)
    g, chute_y, floor_y = 2600.0, 132 + 171 * 2, 548
    t1 = np.sqrt(2 * (floor_y - chute_y) / g)
    bounces = (t1, t1 + 2 * (g * t1 * 0.42) / g)
    crank_t, thunk_at = 1.9, 0.86
    for label, rarity, golden, decline in (('comun', 1, False, False), ('poco-comun', 2, False, False), ('rara', 3, False, False),
                                           ('epica-rechazada', 4, False, True), ('legendaria-dorada', 5, True, False)):
        m = Mix(16)
        rng = np.random.default_rng(rarity)
        rr = {}

        def play(at, name, v=None, gain=1.0):
            if v is None:   # round-robin like SoundPlayer
                files = sum(1 for f in os.listdir(folder) if f.startswith(name + '_') and f[len(name) + 1:-4].isdigit())
                v = rr.get(name, 0)
                rr[name] = (v + 1) % max(1, files)
            m.add(at, c(name, v), gain)

        play(0.0, 'gacha_coin_toss')
        play(0.75 * 0.72, 'gacha_coin_slot')
        crank_at = 0.75
        play(crank_at, 'gacha_churn')
        for k in range(12):
            play(crank_at + crank_t * thunk_at * (1 - (1 - k / 12) ** 1.35), 'gacha_crank', k * 6 // 12)
        last = -1.0
        for frame in range(int(crank_t * 60)):
            tt = frame / 60
            u = tt / crank_t
            big = rarity >= 4
            if 0.15 < u < thunk_at and rng.random() < (0.25 + 0.6 * u) * (1.0 if big else 0.45) and tt - last > 0.11:
                play(crank_at + tt, 'gacha_zap', gain=1.0 if big else 0.55)
                last = tt
        if rarity >= 4:
            play(crank_at + crank_t * 0.55, 'gacha_tease')
        play(crank_at + crank_t * thunk_at, 'gacha_thunk')
        drop = crank_at + crank_t
        play(drop, 'gacha_pop')
        for k, at in enumerate(bounces):
            play(drop + at, 'gacha_bounce', k)
        play(drop + 0.78, 'gacha_hop', 1 if rarity >= 2 else 0)
        present = drop + 0.78 + 0.55
        for k in range(rarity):
            play(present + 0.35 + k * 0.46, 'gacha_wobble', k)
        opened = present + 0.35 + rarity * 0.46 + 0.5
        play(opened, 'gacha_open')
        play(opened, 'gacha_tier', rarity - 1)
        if golden:
            play(opened, 'gacha_golden')
        decide = opened + 2.6 + (1.5 if rarity == 5 else 0)
        if decline:
            play(decide, 'gacha_dust')
            end = decide + 1.4
        else:
            play(decide, 'gacha_keep')
            play(decide + 0.55, 'gacha_stash')
            end = decide + 2.0
        out['gachapon-' + label] = (m, end)
    return out


def cmd_preview(args):
    cfg = load()
    os.makedirs(MIXES, exist_ok=True)
    rel = lambda p: os.path.relpath(p, DIR).replace('\\', '/')
    mixes_now = scene_mixes(AUDIO)
    names_now = []
    for label, (m, end) in mixes_now.items():
        p = os.path.join(MIXES, f'{label}.wav')
        m.write(p, end)
        names_now.append((label, p))
    old_mixes = {}
    if os.path.isdir(BEFORE):
        for label, (m, end) in scene_mixes(BEFORE).items():
            p = os.path.join(MIXES, f'{label}-antes.wav')
            m.write(p, end)
            old_mixes[label] = p
    audio = lambda p, extra='': f'<audio controls preload="none" src="{rel(p)}"{extra}></audio>'
    parts = ['<h1>Efectos de sonido de Last Wish (PixelLab)</h1>',
             '<p>Primero las escenas completas, mezcladas con los tiempos del juego: <b>Ahora</b> con los efectos nuevos y '
             '<b>Antes</b> con los que había. Debajo, cada efecto: sus variantes en el juego, las de antes y todas las tomas '
             'que se generaron (★ = la que se usa). Para cambiar una variante: su número de toma en <code>"pick"</code> de '
             '<code>Tools/PixelLab/sfx/effects.json</code> y <code>pixellab_sfx.py build &lt;efecto&gt;</code>.</p>',
             '<h2>Escenas</h2><div class="grid">']
    for label, p in names_now:
        old = old_mixes.get(label)
        parts.append(f'<div class="card"><b>{label}</b><br>Ahora {audio(p)}' + (f'<br>Antes {audio(old)}' if old else '') + '</div>')
    parts.append('</div>')
    sheets = sorted((f[:-5] for f in os.listdir(os.path.join(HERE, 'enemies')) if f.endswith('.json')), key=len, reverse=True)
    by_enemy = {}
    for k in cfg['effects']:
        if k.startswith(ENEMY_PREFIX):
            name = k[len(ENEMY_PREFIX):]
            by_enemy.setdefault(next((s for s in sheets if name.startswith(s + '_')), name), []).append(k)
    for title, names in SECTIONS + [(f'Enemigo: {n}', ks) for n, ks in sorted(by_enemy.items())]:
        parts.append(f'<h2>{title}</h2>')
        for eid in names:
            e = cfg['effects'].get(eid)
            if not e:
                continue
            used = set()
            for p in e.get('pick') or []:
                used.add(p if isinstance(p, int) else p['take'])
            used |= set(e.get('pick_layers') or [])
            now = ' '.join(f'<span>{v}{audio(clip_path(eid, v))}</span>' for v in range(e['variants']) if os.path.exists(clip_path(eid, v)))
            old_clip = lambda v: os.path.join(BEFORE, *eid.split('/')[:-1], f'{eid.split("/")[-1]}_{v}.wav')
            before = ' '.join(f'<span>{v}{audio(old_clip(v))}</span>' for v in range(8) if os.path.exists(old_clip(v)))
            prompts = ''.join(f'<li>p{k} ({p["seconds"]} s): {html.escape(p["text"])}</li>' for k, p in enumerate(e['prompts']) if not p.get('old'))
            takes = ' '.join(f'<span>{"★" if n in used else ""}#{n} p{t["prompt"]}{audio(take_path(eid, n))}</span>'
                             for n, t in enumerate(e.get('takes', []), 1) if candidate(e, t) and os.path.exists(take_path(eid, n)))
            if e.get('made_by'):
                takes, prompts = '', f'<li>Hecho por código: <code>{e["made_by"]}</code> (con el estilo del gachapón).</li>'
            parts.append(f'<section><h3>{eid}</h3><p class="use">{html.escape(e["use"])}</p>'
                         f'<div class="row"><b>En el juego</b> {now}</div>'
                         + (f'<div class="row old"><b>Antes</b> {before}</div>' if before else '')
                         + f'<details><summary>Prompts y tomas</summary><ul>{prompts}</ul><div class="row">{takes}</div></details></section>')
    page = ('<!DOCTYPE html><html lang="es"><meta charset="utf-8"><title>Efectos de sonido de Last Wish</title><style>'
            'body{background:#262a3e;color:#e8e4d8;font:15px system-ui;margin:24px}h1{font-size:22px}h2{margin-top:28px}'
            'section{margin:0 0 14px;padding:10px 14px;background:#1d2031;border-radius:8px}h3{margin:0 0 2px;font-size:16px}'
            '.use{color:#a9a4c0;font-size:13px;margin:0 0 6px}.row{display:flex;gap:10px;flex-wrap:wrap;align-items:center;margin:4px 0}'
            '.row span{display:flex;align-items:center;gap:4px;font-size:12px}.old{opacity:.75}audio{width:190px;height:30px}'
            '.grid{display:flex;flex-wrap:wrap;gap:12px}.card{background:#1d2031;padding:10px 12px;border-radius:8px}'
            '.card audio{width:250px}details{font-size:13px;color:#c8c4d8}</style>' + ''.join(parts) + '</html>')
    path = os.path.join(DIR, 'preview.html')
    with open(path, 'w', encoding='utf-8', newline='\n') as f:
        f.write(page)
    print(path)


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = p.add_subparsers(dest='cmd', required=True)
    a = sub.add_parser('make')
    a.add_argument('ids', nargs='+')
    a.add_argument('--takes', type=int)
    a.add_argument('--prompt', type=int)
    a.add_argument('--add', action='store_true', help='make N more takes even if the prompt has some')
    a.add_argument('--dry', action='store_true', help='only count the takes and generations')
    a.add_argument('--budget', type=float, help='stop queueing new takes after this many seconds (shells that end a run)')
    a.set_defaults(func=cmd_make)
    a = sub.add_parser('recover')
    a.add_argument('--scan', type=int, default=200, help='how many of the newest library clips to look through')
    a.add_argument('--since', required=True, help='only clips made at or after this ISO time (the start of the round)')
    a.set_defaults(func=cmd_recover)
    a = sub.add_parser('fetch')
    a.add_argument('ids', nargs='+')
    a.set_defaults(func=cmd_fetch)
    a = sub.add_parser('pick')
    a.add_argument('ids', nargs='+')
    a.add_argument('--force', action='store_true')
    a.set_defaults(func=cmd_pick)
    a = sub.add_parser('review')
    a.add_argument('ids', nargs='+')
    a.set_defaults(func=cmd_review)
    a = sub.add_parser('levels')
    a.add_argument('ids', nargs='+')
    a.set_defaults(func=cmd_levels)
    a = sub.add_parser('build')
    a.add_argument('ids', nargs='+')
    a.add_argument('--check', action='store_true')
    a.set_defaults(func=cmd_build)
    a = sub.add_parser('preview')
    a.set_defaults(func=cmd_preview)
    args = p.parse_args()
    os.chdir(ROOT)
    args.func(args)


if __name__ == '__main__':
    main()
