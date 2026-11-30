#!/usr/bin/env python3
"""The game's music made with PixelLab: one looping track per stage (menu, each floor's map and fights, elite, boss,
shop, El Brujo, La Alquimista, gachapón, events, game over). Method: docs/pixellab-workflow.md, section 7.

Config: Tools/PixelLab/music/tracks.json (the style of every track, the PixelLab song ids, which take was looped and which
loop take is installed). The raw takes are not committed (Tools/PixelLab/music/takes/, re-downloaded by `fetch`).

Commands (one or more track ids, or "all"):
  compose <ids>             POST /v2/music for each track without takes (10 generations, two takes) and download them
  loop    <ids> [--take N]  make take N (default: the config's "loop_of", else 1) a seamless loop (POST /v2/music/{id}/loop,
                            4 generations, two loop takes) and download them
  fetch   <ids>             download every take and loop take listed in the config that is missing on disk
  build   <ids> [--check]   cut the chosen loop take ("use": 1 or 2) from loop_start to loop_end, blend the seam, match the
                            loudness of the original theme and write Assets/Resources/Game/Audio/Music/<id>.ogg
  preview                   Tools/PixelLab/music/preview.html: every stage with its takes, its loop takes and the installed
                            loop, to listen in a browser (playing the installed loop shows how the seam sounds)

Needs ffmpeg/ffprobe on PATH and PIXELLAB_API_TOKEN.
"""
import argparse
import hashlib
import json
import os
import subprocess
import sys
import tempfile
import time
import wave

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import pixellab_enemy as pe  # noqa: E402

HERE = pe.HERE
ROOT = pe.ROOT
DIR = os.path.join(HERE, 'music')
CONFIG = os.path.join(DIR, 'tracks.json')
TAKES = os.path.join(DIR, 'takes')
OUT = os.path.join(ROOT, 'Assets', 'Resources', 'Game', 'Audio', 'Music')
RATE = 48000
SEAM = 0.06          # seconds blended at the loop point
PEAK = 10 ** (-1.0 / 20)


def load():
    with open(CONFIG, encoding='utf-8') as f:
        return json.load(f)


def save(cfg):
    with open(CONFIG, 'w', encoding='utf-8', newline='\n') as f:
        json.dump(cfg, f, ensure_ascii=False, indent=2)
        f.write('\n')


def ids_of(cfg, ids, active_only=False):
    """"all" = every track (compose, loop, fetch) or, for build, only the ones the game plays (cfg["active"])."""
    if ids != ['all']:
        return ids
    return list(cfg.get('active') or cfg['tracks']) if active_only else list(cfg['tracks'])


def take_path(tid, kind, n):
    return os.path.join(TAKES, f'{tid}_{kind}{n}.mp3')


def song(song_id):
    return pe.api('GET', f'/music/{song_id}')


def wait_songs(ids, every=10, limit=900):
    """Polls songs until all are completed or failed; returns {id: song}."""
    done, t0 = {}, time.time()
    while len(done) < len(ids) and time.time() - t0 < limit:
        for sid in ids:
            if sid in done:
                continue
            s = song(sid)
            if s.get('status') in ('completed', 'failed'):
                done[sid] = s
                print('  song', sid, s.get('status'), s.get('duration_ms'), s.get('loop_start_s'), s.get('loop_end_s'), flush=True)
        if len(done) < len(ids):
            time.sleep(every)
    return done


def song_ids(resp):
    return [s.get('id') or s.get('song_id') for s in resp.get('songs', [])]


def record(entry, s):
    return {'id': s['id'], 'take': s.get('take'), 'url': s.get('audio_url'), 'duration_ms': s.get('duration_ms'),
            'loop_start_s': s.get('loop_start_s'), 'loop_end_s': s.get('loop_end_s'), 'status': s.get('status')}


def cmd_compose(args):
    cfg = load()
    base = cfg['style_base']
    pending = {}
    for tid in ids_of(cfg, args.ids):
        t = cfg['tracks'][tid]
        if t.get('takes') and not args.again:
            continue
        body = {'style': f'{base} {t["style"]}', 'instrumental': True, 'exclude': t.get('exclude', cfg['exclude']),
                'name': f'Last Wish - {tid}'}
        for k in ('bpm', 'length_s', 'style_weight'):
            if t.get(k) is not None:
                body[k] = t[k]
        if len(body['style']) > 1000:
            sys.exit(f'{tid}: style too long ({len(body["style"])})')
        r = pe.api('POST', '/music', body)
        pending[tid] = song_ids(r)
        print(tid, 'queued', pending[tid], r.get('usage') or r.get('quoted_generations'), flush=True)
    finished = wait_songs([s for v in pending.values() for s in v])
    os.makedirs(TAKES, exist_ok=True)
    for tid, sids in pending.items():
        cfg = load()
        t = cfg['tracks'][tid]
        t['takes'] = [record(t, finished[s]) for s in sids if s in finished]
        save(cfg)
        fetch(tid)


def cmd_loop(args):
    cfg = load()
    pending = {}
    for tid in ids_of(cfg, args.ids):
        t = cfg['tracks'][tid]
        n = args.take or t.get('loop_of') or 1
        src = t['takes'][n - 1]
        r = pe.api('POST', f'/music/{src["id"]}/loop', {})
        pending[tid] = (n, song_ids(r))
        print(tid, 'loop of take', n, 'queued', pending[tid][1], flush=True)
    finished = wait_songs([s for _, v in pending.values() for s in v], every=15, limit=1200)
    for tid, (n, sids) in pending.items():
        cfg = load()
        t = cfg['tracks'][tid]
        new = [{**record(t, finished[s]), 'of_take': n} for s in sids if s in finished]
        t['loops'] = (t.get('loops') or []) + new if args.add else new
        t['loop_of'] = n
        t.setdefault('use', 1)
        save(cfg)
        fetch(tid)


def fetch(tid):
    t = load()['tracks'][tid]
    os.makedirs(TAKES, exist_ok=True)
    for kind in ('take', 'loop'):
        for i, s in enumerate(t.get(kind + 's') or []):
            path = take_path(tid, kind, i + 1)
            if s.get('url') and not os.path.exists(path):
                pe.download(s['url'], path)
    print(tid, 'takes', len(t.get('takes') or []), 'loops', len(t.get('loops') or []), flush=True)


def cmd_fetch(args):
    cfg = load()
    for tid in ids_of(cfg, args.ids):
        fetch(tid)


# ---------------------------------------------------------------- build

def decode(path):
    raw = subprocess.run(['ffmpeg', '-v', 'error', '-i', path, '-f', 'f32le', '-ac', '2', '-ar', str(RATE), '-'],
                         check=True, capture_output=True).stdout
    return np.frombuffer(raw, np.float32).reshape(-1, 2).astype(np.float64)


def loudness(x):
    """Integrated loudness (LUFS) of a stereo signal, measured by ffmpeg's ebur128."""
    with tempfile.TemporaryDirectory() as d:
        p = os.path.join(d, 'm.wav')
        write_wav(p, x)
        err = subprocess.run(['ffmpeg', '-hide_banner', '-nostats', '-i', p, '-af', 'ebur128', '-f', 'null', '-'],
                             capture_output=True, text=True).stderr
    vals = [float(l.split('I:')[1].split('LUFS')[0]) for l in err.splitlines() if l.strip().startswith('I:')]
    return vals[-1]


def write_wav(path, x):
    pcm = (np.clip(x, -1, 1) * 32767).round().astype('<i2')
    with wave.open(path, 'wb') as w:
        w.setnchannels(2)
        w.setsampwidth(2)
        w.setframerate(RATE)
        w.writeframes(pcm.tobytes())


def cut_loop(x, start_s, end_s):
    """The body between the loop points; the last SEAM seconds are blended with the audio just before loop_start, so the
    end flows into the start whatever small offset the MP3 decoding adds."""
    a, b, n = int(round(start_s * RATE)), int(round(end_s * RATE)), int(SEAM * RATE)
    b = min(b, len(x))
    body = x[a:b].copy()
    if a >= n:
        k = np.linspace(0, 1, n)[:, None]
        body[-n:] = body[-n:] * (1 - k) + x[a - n:a] * k
    return body


def seam_jump(body):
    """How much the signal jumps when the loop wraps (0 = smooth), relative to the typical step between samples."""
    step = np.abs(np.diff(body[:RATE], axis=0)).mean() + 1e-9
    return float(np.abs(body[0] - body[-1]).mean() / step)


def build_track(tid, t, target):
    use = t.get('use', 1)
    lp = t['loops'][use - 1]
    x = decode(take_path(tid, 'loop', use))
    body = cut_loop(x, lp['loop_start_s'], lp['loop_end_s'])
    gain = 10 ** ((target - loudness(body)) / 20)
    body *= gain
    peak = np.abs(body).max()
    if peak > PEAK:
        body *= PEAK / peak
    os.makedirs(OUT, exist_ok=True)
    out = os.path.join(OUT, f'{tid}.ogg')
    with tempfile.TemporaryDirectory() as d:
        wav = os.path.join(d, 'loop.wav')
        write_wav(wav, body)
        tmp = os.path.join(d, 'loop.ogg')
        subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', wav, '-c:a', 'libvorbis', '-q:a', '5',
                        '-map_metadata', '-1', '-fflags', '+bitexact', '-flags:a', '+bitexact', tmp], check=True)
        data = open(tmp, 'rb').read()
    info = {'seconds': round(len(body) / RATE, 2), 'gain_db': round(20 * np.log10(gain), 1), 'seam': round(seam_jump(body), 2),
            'peak_db': round(20 * np.log10(np.abs(body).max() + 1e-9), 1)}
    return out, data, info


def cmd_build(args):
    cfg = load()
    target = cfg['target_lufs']
    bad = []
    for tid in ids_of(cfg, args.ids, active_only=True):
        t = cfg['tracks'][tid]
        if not t.get('loops'):
            print(tid, 'has no loop yet')
            continue
        out, data, info = build_track(tid, t, target)
        digest = hashlib.sha1(data).hexdigest()[:12]
        if args.check:
            same = os.path.exists(out) and hashlib.sha1(open(out, 'rb').read()).hexdigest()[:12] == digest
            print(f'{tid}: {"matches" if same else "differs"}')
            if not same:
                bad.append(tid)
            continue
        open(out, 'wb').write(data)
        cfg['tracks'][tid]['installed'] = {**info, 'sha1': digest}
        save(cfg)
        print(f'{tid}: {info["seconds"]} s, gain {info["gain_db"]} dB, peak {info["peak_db"]} dB, seam {info["seam"]} -> {out}')
    if bad:
        sys.exit(1)


def cmd_preview(args):
    cfg = load()
    rel = lambda p: os.path.relpath(p, DIR).replace('\\', '/')
    rows = []
    active = cfg.get('active') or list(cfg['tracks'])
    order = [k for k in active if k in cfg['tracks']] + [k for k in cfg['tracks'] if k not in active]
    for tid in order:
        t = cfg['tracks'][tid]
        cells = []
        for kind, label in (('take', 'Toma'), ('loop', 'Bucle')):
            for i, s in enumerate(t.get(kind + 's') or []):
                p = take_path(tid, kind, i + 1)
                mark = ''
                if kind == 'loop' and s.get('of_take'):
                    mark = f' de la toma {s["of_take"]}'
                if kind == 'loop' and t.get('use') == i + 1 and tid in active:
                    mark += ' (en el juego)'
                cells.append(f'<div><b>{label} {i + 1}{mark}</b> {round((s.get("duration_ms") or 0) / 1000)} s'
                             f'<br><audio controls preload="none" src="{rel(p)}"></audio></div>')
        game = os.path.join(OUT, f'{tid}.ogg')
        if tid in active and os.path.exists(game):
            cells.append(f'<div><b>En el juego (bucle continuo)</b> {t.get("installed", {}).get("seconds", "")} s'
                         f'<br><audio controls loop preload="none" src="{rel(game)}"></audio></div>')
        if tid not in active and order.index(tid) == len([k for k in order if k in active]):
            rows.append('<h1>Alternativas (no suenan en el juego)</h1><p>Pistas por etapa de la primera prueba. Cualquiera '
                        'puede pasar a ser la general: dímelo o pon su id en <code>"active"</code>.</p>')
        rows.append(f'<section><h2>{tid} · {t["stage"]}</h2><p class="style">{t["style"]}</p><div class="row">{"".join(cells)}</div></section>')
    html = ('<!DOCTYPE html><html lang="es"><meta charset="utf-8"><title>Música de Last Wish</title><style>'
            'body{background:#262a3e;color:#e8e4d8;font:15px system-ui;margin:24px}h1{font-size:22px}'
            'section{margin:0 0 22px;padding:12px 16px;background:#1d2031;border-radius:8px}h2{font-size:17px;margin:0 0 4px}'
            '.style{color:#a9a4c0;font-size:13px;margin:0 0 8px}.row{display:flex;gap:18px;flex-wrap:wrap}audio{width:260px}'
            '</style><h1>Música de Last Wish (PixelLab)</h1><p>Lo que suena en el juego: una pista para el menú principal y '
            'otra para toda la partida. De cada una: sus tomas, los bucles hechos de ellas y lo que suena en el juego, en '
            'bucle continuo. Para cambiar: <code>"use"</code> (qué bucle) en <code>Tools/PixelLab/music/tracks.json</code> y '
            '<code>pixellab_music.py build</code>.</p>' + ''.join(rows) + '</html>')
    path = os.path.join(DIR, 'preview.html')
    with open(path, 'w', encoding='utf-8', newline='\n') as f:
        f.write(html)
    print(path)


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = p.add_subparsers(dest='cmd', required=True)
    a = sub.add_parser('compose')
    a.add_argument('ids', nargs='+')
    a.add_argument('--again', action='store_true', help='compose again even if the track has takes')
    a.set_defaults(func=cmd_compose)
    a = sub.add_parser('loop')
    a.add_argument('ids', nargs='+')
    a.add_argument('--take', type=int)
    a.add_argument('--add', action='store_true', help='keep the loops already made and add the new ones after them')
    a.set_defaults(func=cmd_loop)
    a = sub.add_parser('fetch')
    a.add_argument('ids', nargs='+')
    a.set_defaults(func=cmd_fetch)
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
