#!/usr/bin/env python3
"""Enemy sheets made with PixelLab (method: docs/pixellab-workflow.md, section 5).

Every enemy has a config in Tools/PixelLab/enemies/<id>.json: the redrawn base pose, the PixelLab object, the takes
(animations) generated for it with their exact prompts, and which frames of which take go into each row of the sheet.

Commands (all take one or more enemy ids, or "all"):
  design  <ids> [--group N]  redraw idle frame 0 of the original sheet with PixelLab (POST /v2/edit-images-v2, same pose,
                             size and colours; 10 generations per call, up to N images of the same canvas per call)
                             -> Tools/PixelLab/enemy_bases/<id>.png in the original cell
  animate <ids> [--takes a,b] [--max-jobs 10]
                             import the base as a PixelLab object (free, once) and queue every take of the config that
                             has no id yet, keeping at most --max-jobs jobs running; waits and then fetches
  fetch   <ids>              download every take to Tools/PixelLab/enemy_frames/<id>/<take>/NN.png
  build   <ids> [--check]    assemble and install Assets/Resources/Game/Enemies/<id>_new_sheet.png and <id>_new_halo.png
                             and point <id>_sheet.json at them; --check only compares with the files on disk (exit 1)
  review  <ids>              contact sheet of the assembled rows -> Tools/PixelLab/review/<id>.png (not committed)

Sheet rules: rows, frame counts, timing, events and moves come from the original json, copied once to
Tools/PixelLab/enemy_originals/<id>_sheet.json (never edited). Idle frame 0 is the base pose; actions end on it pixel for
pixel; hurt and death open with the white hit flash; death and terminal rows (bomb explode, ooze split) dissolve with an
ordered dither and end on an empty frame like the originals; spawn rows are a "sinks / dissolves away" take played
backwards, fading in. A single-strike action is re-timed so the frame with the longest reach towards the hero (left)
lands on the strike index. Detached dark specks are removed; the halo is the blurred light of bright saturated and
white pixels.

Enemies born in PixelLab ("new": true in the config, floor 4 on): there is no older sheet, so enemy_originals/<id>_sheet.json
is written by hand and the build installs <id>_sheet.png and <id>_halo.png. Their rows keep the fire and light PixelLab
draws ("keep_effects"); what reaches the left edge of the cell is dithered away ("fade_edge").
"""
import argparse
import base64
import io
import json
import os
import subprocess
import sys
import time
import urllib.error
import urllib.request

import numpy as np
from PIL import Image, ImageFilter
from scipy import ndimage

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, '..', '..'))
ENEMIES = os.path.join(ROOT, 'Assets', 'Resources', 'Game', 'Enemies')
CONFIGS = os.path.join(HERE, 'enemies')
BASES = os.path.join(HERE, 'enemy_bases')
DESIGNS = os.path.join(HERE, 'enemy_designs')
FRAMES = os.path.join(HERE, 'enemy_frames')
ORIGINALS = os.path.join(HERE, 'enemy_originals')
PREVIEWS = os.path.join(HERE, 'previews', 'enemies')
REVIEW = os.path.join(HERE, 'review')
API = 'https://api.pixellab.ai/v2'
OUTLINE = np.array([7, 5, 12])
HALO = 0.35
BG = np.array([38, 42, 62], float) / 255
DEATH_FADE = [0.15, 0.3, 0.45, 0.62, 0.8]
TERMINAL_FADE = [0.3, 0.55, 0.8]
SPAWN_FADE = [0.8, 0.55, 0.3]
BAYER = np.array([[0, 8, 2, 10], [12, 4, 14, 6], [3, 11, 1, 9], [15, 7, 13, 5]], float) / 16 + 1 / 32


# ---------------------------------------------------------------- files

def enemy_ids(args_ids):
    if args_ids == ['all']:
        return sorted(f[:-5] for f in os.listdir(CONFIGS) if f.endswith('.json'))
    return args_ids


def config_path(eid):
    return os.path.join(CONFIGS, f'{eid}.json')


def load_config(eid):
    with open(config_path(eid), encoding='utf-8') as f:
        return json.load(f)


def save_config(eid, cfg):
    with open(config_path(eid), 'w', encoding='utf-8', newline='\n') as f:
        json.dump(cfg, f, ensure_ascii=False, indent=2)
        f.write('\n')


def original_meta(eid):
    """The original sheet json, copied once from the game folder before the first install."""
    path = os.path.join(ORIGINALS, f'{eid}_sheet.json')
    if not os.path.exists(path):
        with open(os.path.join(ENEMIES, f'{eid}_sheet.json'), encoding='utf-8') as f:
            meta = json.load(f)
        if meta['sheet'].endswith('_new_sheet.png'):
            sys.exit(f'{eid}: the game json already points at a PixelLab sheet and there is no copy of the original')
        os.makedirs(ORIGINALS, exist_ok=True)
        with open(path, 'w', encoding='utf-8', newline='\n') as f:
            json.dump(meta, f, ensure_ascii=False, indent=1)
            f.write('\n')
    with open(path, encoding='utf-8') as f:
        return json.load(f)


def rgba(path):
    return np.asarray(Image.open(path).convert('RGBA')).copy()


def b64png(im):
    if isinstance(im, np.ndarray):
        im = Image.fromarray(im, 'RGBA')
    buf = io.BytesIO()
    im.save(buf, 'PNG')
    return base64.b64encode(buf.getvalue()).decode()


def img_field(im):
    return {'type': 'base64', 'base64': b64png(im), 'format': 'png'}


def decode_image(data):
    if isinstance(data, dict):
        data = data.get('base64') or data.get('image') or ''
    if ',' in data[:64]:
        data = data.split(',', 1)[1]
    return Image.open(io.BytesIO(base64.b64decode(data))).convert('RGBA')


def original_base(eid):
    meta = original_meta(eid)
    sheet = rgba(os.path.join(ENEMIES, meta['sheet']))
    row = meta['animations']['idle']['row']
    return sheet[row * meta['cell_h']:(row + 1) * meta['cell_h'], :meta['cell_w']].copy()


def base_path(eid):
    return os.path.join(BASES, f'{eid}.png')


def frames_dir(eid, take):
    return os.path.join(FRAMES, eid, take)


# ---------------------------------------------------------------- api

def api(method, route, body=None, tries=8):
    data = json.dumps(body).encode() if body is not None else None
    for attempt in range(tries):
        req = urllib.request.Request(API + route, data=data, method=method,
                                     headers={'Authorization': 'Bearer ' + os.environ['PIXELLAB_API_TOKEN'],
                                              'Content-Type': 'application/json'})
        try:
            with urllib.request.urlopen(req, timeout=300) as r:
                return json.load(r)
        except urllib.error.HTTPError as e:
            text = e.read().decode(errors='replace')[:800]
            if e.code in (429, 500, 502, 503, 504) and attempt < tries - 1:
                time.sleep(min(60, 10 * (attempt + 1)))
                continue
            raise RuntimeError(f'{method} {route}: HTTP {e.code}: {text}')
        except (urllib.error.URLError, TimeoutError, ConnectionError) as e:
            if attempt < tries - 1:
                time.sleep(10)
                continue
            raise RuntimeError(f'{method} {route}: {e}')


def job_status(job_id):
    r = api('GET', f'/background-jobs/{job_id}')
    return r.get('status'), r


def download(url, path):
    subprocess.run(['curl.exe' if os.name == 'nt' else 'curl', '-sS', '-f', '--retry', '5', '--retry-all-errors',
                    '--retry-delay', '2', '-o', path, url], check=True)


# ---------------------------------------------------------------- design

DESIGN_PROMPT = ("Redraw this exact same creature as polished high quality pixel art for a dark fantasy RPG, in the "
                 "style of the game's heroes: keep the same pose, silhouette, proportions, size, colors and facing "
                 "(left), and keep its glowing parts glowing. Crisp single dark outline, medium shading with soft "
                 "highlights, more detail in the face and the materials, clean readable shapes. No rim light, no "
                 "background, nothing added around it.")


def design_canvas(eid, size=None):
    """The figure of the original base on a square canvas (4 px margin, feet near the bottom) and its cell offset."""
    base = original_base(eid)
    ys, xs = np.nonzero(base[..., 3] > 0)
    x0, y0, x1, y1 = xs.min(), ys.min(), xs.max() + 1, ys.max() + 1
    need = max(x1 - x0, y1 - y0) + 8
    s = size or max(32, (need + 3) // 4 * 4)
    canvas = np.zeros((s, s, 4), np.uint8)
    ox, oy = (s - (x1 - x0)) // 2, s - 4 - (y1 - y0)
    canvas[oy:oy + y1 - y0, ox:ox + x1 - x0] = base[y0:y1, x0:x1]
    return canvas, (int(x0 - ox), int(y0 - oy))


def place_design(eid, design, offset):
    """Puts the redrawn canvas back where the original figure was (the edit keeps the bounding box)."""
    meta = original_meta(eid)
    cell = np.zeros((meta['cell_h'], meta['cell_w'], 4), np.uint8)
    dx, dy = offset
    h, w = design.shape[:2]
    sx0, sy0 = max(0, -dx), max(0, -dy)
    tx0, ty0 = max(0, dx), max(0, dy)
    tw, th = min(w - sx0, meta['cell_w'] - tx0), min(h - sy0, meta['cell_h'] - ty0)
    cell[ty0:ty0 + th, tx0:tx0 + tw] = design[sy0:sy0 + th, sx0:sx0 + tw]
    cell[cell[..., 3] < 128] = 0
    cell[cell[..., 3] > 0, 3] = 255
    # the edit sometimes fills the empty half of a square canvas with a second copy: keep only what overlaps the original
    zone = ndimage.binary_dilation(original_base(eid)[..., 3] > 0, iterations=4)
    lab, n, _ = components(cell)
    for k in range(1, n + 1):
        m = lab == k
        if not (m & zone).any():
            cell[m] = 0
    return cell


def cmd_design(args):
    ids = enemy_ids(args.ids)
    sizes = {eid: design_canvas(eid)[0].shape[0] for eid in ids}
    order = sorted(ids, key=lambda e: sizes[e])
    groups, cur = [], []
    for eid in order:
        limit = 1 if sizes[eid] > 128 else args.group
        if cur and (len(cur) >= limit or sizes[eid] > 128):
            groups.append(cur)
            cur = []
        cur.append(eid)
    if cur:
        groups.append(cur)
    os.makedirs(DESIGNS, exist_ok=True)
    os.makedirs(BASES, exist_ok=True)
    pending = []
    while groups or pending:
        while groups and len(pending) < args.max_jobs:
            g = groups.pop(0)
            s = max(sizes[e] for e in g)
            canv = {e: design_canvas(e, s) for e in g}
            body = {'method': 'edit_with_text', 'image_size': {'width': s, 'height': s}, 'description': args.prompt,
                    'no_background': True, 'seed': args.seed,
                    'edit_images': [{'image': img_field(canv[e][0]), 'width': s, 'height': s} for e in g]}
            try:
                r = api('POST', '/edit-images-v2', body)
            except RuntimeError as e:
                print('design', g, 'ERROR', e, flush=True)
                if 'HTTP 429' in str(e):
                    groups.insert(0, g)
                    break
                continue
            print('design', g, s, r.get('background_job_id'), flush=True)
            pending.append((g, s, canv, r['background_job_id']))
        time.sleep(8)
        for item in list(pending):
            g, s, canv, job = item
            st, r = job_status(job)
            if st not in ('completed', 'failed'):
                continue
            pending.remove(item)
            if st == 'failed':
                print('FAILED', g, json.dumps(r)[:600], flush=True)
                continue
            imgs = (r.get('last_response') or {}).get('images') or []
            for e, data in zip(g, imgs):
                im = np.asarray(decode_image(data))
                Image.fromarray(im, 'RGBA').save(os.path.join(DESIGNS, f'{e}.png'))
                cell = place_design(e, im, canv[e][1])
                Image.fromarray(cell, 'RGBA').save(base_path(e))
                cfg = load_config(e)
                cfg['design'] = {'endpoint': 'POST /v2/edit-images-v2 (edit_with_text)', 'seed': args.seed, 'canvas': s,
                                 'offset': list(canv[e][1]), 'batch': g, 'job': job, 'prompt': args.prompt,
                                 'source': 'idle frame 0 of the original sheet'}
                save_config(e, cfg)
                print('placed', e, 'area', int((cell[..., 3] > 0).sum()), 'usage', r.get('usage'), flush=True)


# ---------------------------------------------------------------- animate / fetch

def import_object(eid, cfg):
    if cfg.get('object_id'):
        return cfg['object_id']
    r = api('POST', '/objects/import', {'image': img_field(Image.open(base_path(eid)).convert('RGBA')),
                                        'name': f'Last Wish - {cfg.get("name", eid)} (enemigo)'})
    cfg['object_id'] = r['object_id']
    save_config(eid, cfg)
    print(eid, 'object', r['object_id'], flush=True)
    return r['object_id']


def take_body(eid, take, spec):
    body = {'mode': spec.get('mode', 'v3'), 'animation_description': spec['description'],
            'frame_count': spec['frame_count'], 'keep_first_frame': True, 'display_name': take}
    if spec.get('end_frame') == 'base':
        body['end_frame'] = img_field(Image.open(base_path(eid)).convert('RGBA'))
    return body


def cmd_animate(args):
    ids = enemy_ids(args.ids)
    only = set(args.takes.split(',')) if args.takes else None
    queue = []
    for eid in ids:
        cfg = load_config(eid)
        if not os.path.exists(base_path(eid)):
            print(eid, 'has no base yet (run design)', flush=True)
            continue
        for take, spec in cfg['takes'].items():
            if spec.get('id') or (only and take not in only):
                continue
            queue.append((eid, take))
    running = {}   # job id -> (eid, take)
    for eid in ids:
        cfg = load_config(eid)
        for take, spec in cfg['takes'].items():
            for j in spec.get('jobs', []) if spec.get('id') and not spec.get('stored') else []:
                running[j] = (eid, take)
    print(f'{len(queue)} takes to queue, {len(running)} already running', flush=True)
    while queue or running:
        while queue and len(running) < args.max_jobs:
            eid, take = queue.pop(0)
            cfg = load_config(eid)
            oid = import_object(eid, cfg)
            spec = cfg['takes'][take]
            try:
                r = api('POST', f'/objects/{oid}/animations', take_body(eid, take, spec))
            except RuntimeError as e:
                if 'HTTP 429' in str(e) or 'concurrent' in str(e).lower():
                    queue.insert(0, (eid, take))
                    break
                print(eid, take, 'ERROR', e, flush=True)
                continue
            jobs = [s.get('background_job_id') or s.get('job_id') or s.get('id') for s in r.get('submissions', [])]
            spec['id'], spec['jobs'] = r['animation_group_id'], [j for j in jobs if j]
            save_config(eid, cfg)
            for j in spec['jobs']:
                running[j] = (eid, take)
            print(eid, take, 'queued', r['animation_group_id'], 'usage', r.get('usage'), flush=True)
        time.sleep(10)
        for j, (eid, take) in list(running.items()):
            try:
                st, r = job_status(j)
            except RuntimeError as e:
                print(eid, take, 'poll error', e, flush=True)
                continue
            if st in ('completed', 'failed'):
                running.pop(j)
                print(eid, take, st, 'usage', r.get('usage'), flush=True)
                if st == 'failed':
                    cfg = load_config(eid)
                    cfg['takes'][take]['failed'] = json.dumps(r.get('last_response'))[:300]
                    cfg['takes'][take].pop('id', None)
                    save_config(eid, cfg)
                else:
                    try:
                        fetch(eid, [take])
                    except (subprocess.CalledProcessError, RuntimeError) as e:
                        print(eid, take, 'fetch error (run fetch again)', e, flush=True)
    print('animate done', flush=True)


def fetch(eid, takes=None):
    cfg = load_config(eid)
    if not cfg.get('object_id'):
        return
    obj = api('GET', f'/objects/{cfg["object_id"]}')
    groups = {a['animation_group_id']: a for a in obj.get('animations', [])}
    changed = False
    by_name = {a.get('display_name'): a['animation_group_id'] for a in obj.get('animations', [])}
    for take, spec in cfg['takes'].items():   # a take queued but whose id was not saved: adopt it by its name
        if not spec.get('id') and by_name.get(take):
            spec['id'] = by_name[take]
            changed = True
    for take, spec in cfg['takes'].items():
        if takes and take not in takes or not spec.get('id'):
            continue
        g = groups.get(spec['id'])
        urls = (g['directions'][0]['storage_urls'] or {}).get('frames') if g and g.get('directions') else None
        if not urls:
            print(eid, take, 'not ready', flush=True)
            continue
        d = frames_dir(eid, take)
        os.makedirs(d, exist_ok=True)
        for i, url in enumerate(urls):
            path = os.path.join(d, f'{i:02d}.png')
            if not os.path.exists(path):
                download(url, path)
        if spec.get('stored') != len(urls):
            spec['stored'] = len(urls)
            spec.pop('jobs', None)
            spec.pop('failed', None)
            changed = True
        print(eid, take, len(urls), 'frames', flush=True)
    if changed:
        save_config(eid, cfg)


def cmd_fetch(args):
    for eid in enemy_ids(args.ids):
        fetch(eid)


# ---------------------------------------------------------------- build

def components(px):
    a = px[..., 3] > 0
    lab, n = ndimage.label(a, structure=np.ones((3, 3)))
    sizes = ndimage.sum(a, lab, range(1, n + 1)) if n else np.array([])
    return lab, n, sizes


def only_main(px, keep_motes=False):
    lab, n, sizes = components(px)
    if n <= 1:
        return px
    main = int(np.argmax(sizes)) + 1
    out = px.copy()
    for k in range(1, n + 1):
        m = lab == k
        if k == main or (keep_motes and sizes[k - 1] <= 3 and px[m][:, :3].max(axis=1).mean() > 170):
            continue
        out[m] = 0
    return out


def drop_dark_specks(px, limit=40):
    lab, n, sizes = components(px)
    if n <= 1:
        return px
    main = int(np.argmax(sizes)) + 1
    out = px.copy()
    for k in range(1, n + 1):
        m = lab == k
        if k != main and sizes[k - 1] <= limit and px[m][:, :3].max(axis=1).mean() < 90:
            out[m] = 0
    return out


def near_base(px, zone):
    """Keeps the figure and the pieces touching the creature's own area (zone: the base pose, dilated); detached effects
    PixelLab draws in the empty air (orbs, crescents, blobs) are removed, the game draws its own particles."""
    lab, n, sizes = components(px)
    if n <= 1:
        return px
    main = int(np.argmax(sizes)) + 1
    out = px.copy()
    for k in range(1, n + 1):
        m = lab == k
        if k != main and not (m & zone).any():
            out[m] = 0
    return drop_dark_specks(out)


def strip_white(px, zone):
    """Hurt and death: PixelLab likes to draw a white impact star or slash; the near-white pixels outside the creature's
    own area go (the game draws the hit sparks), then the pieces left floating."""
    out = px.copy()
    rgb = out[..., :3].astype(int)
    out[(out[..., 3] > 0) & (rgb.min(axis=2) > 185) & ~zone] = 0
    return only_main(out, keep_motes=True)


def flash(px, k_even, k_odd, target=(255, 255, 255)):
    out = px.copy()
    h, w = px.shape[:2]
    a = out[..., 3] > 0
    dark = np.abs(out[..., :3].astype(int) - OUTLINE).sum(axis=2) < 40
    yy, xx = np.mgrid[:h, :w]
    k = np.where((yy + xx) % 2 == 0, k_even, k_odd)[..., None]
    rgb = out[..., :3].astype(float)
    lit = rgb + (np.array(target, float) - rgb) * k
    m = a & ~dark
    out[m, :3] = (lit[m] + 0.5).astype(np.uint8)
    return out


def dissolve(px, k):
    """Ordered-dither dissolve: removes the share k of the pixels, from the bottom up a little first."""
    out = px.copy()
    h, w = px.shape[:2]
    a = out[..., 3] > 0
    ys = np.where(a.any(axis=1))[0]
    if not ys.size:
        return out
    yy, xx = np.mgrid[:h, :w]
    span = max(1, ys.max() - ys.min())
    low = np.clip((yy - ys.min()) / span, 0, 1)        # 0 at the top, 1 at the soles
    thr = BAYER[yy % 4, xx % 4] * 0.8 + (1 - low) * 0.2
    out[a & (thr < k)] = 0
    return out


def fade_edge(px, width):
    """Dithers away the leftmost columns, so an effect that leaves the cell does not end in a straight cut."""
    out = px.copy()
    h = px.shape[0]
    yy, xx = np.mgrid[:h, :width]
    gone = BAYER[yy % 4, xx % 4] > (xx + 0.5) / width
    out[:, :width][gone] = 0
    return out


def emissive(px):
    rgb = px[..., :3].astype(float) / 255
    mx, mn = rgb.max(axis=2), rgb.min(axis=2)
    sat = np.where(mx > 0, (mx - mn) / np.maximum(mx, 1e-6), 0)
    m = (px[..., 3] > 0) & (((mx > 0.82) & (sat > 0.45)) | (mn > 0.9))
    e = np.zeros(rgb.shape)
    e[m] = rgb[m]
    return e


def blur(e):
    im = Image.fromarray((np.clip(e, 0, 1) * 255).astype(np.uint8))
    near = np.asarray(im.filter(ImageFilter.GaussianBlur(1.4)), float) / 255
    far = np.asarray(im.filter(ImageFilter.GaussianBlur(4.0)), float) / 255
    return np.clip(near * 0.9 + far * 1.1, 0, 1)


def row_kind(name, meta):
    if name in ('idle', 'hurt', 'death', 'spawn'):
        return name
    return 'terminal' if name in meta.get('terminal', []) else 'action'


def spread(avail, need):
    if need <= 0:
        return []
    if need == 1:
        return [avail[-1]]
    return [avail[round(i * (len(avail) - 1) / (need - 1))] for i in range(need)]


def reach(px):
    xs = np.where((px[..., 3] > 0).any(axis=0))[0]
    return xs.min() if xs.size else 10 ** 6


def lit_up(px, base):
    """True when PixelLab lit the whole body up (white or glowing frame): mean brightness far from the base's."""
    a, a0 = px[..., 3] > 0, base[..., 3] > 0
    if a.sum() < 0.3 * a0.sum():
        return False
    k = px[..., :3][a].astype(float).mean() / max(1.0, base[..., :3][a0].astype(float).mean())
    return k > 1.3 or k < 0.72


def pick_frames(kind, spec, take, frames, n, strikes):
    """Indices of the take's frames that make the row (before the base / empty frame appended by the build)."""
    stored = len(frames)
    if spec.get('frames') is not None:
        return list(spec['frames'])
    if kind == 'idle':
        return list(range(min(stored, n)))
    if kind == 'action':
        last = stored - 1 if take.get('end_frame') == 'base' else stored
        avail = list(range(0, last))
        good = [i for i in avail if i == 0 or not lit_up(frames[i], frames[0])]
        if len(good) >= max(3, len(avail) * 2 // 3):
            avail = good
        need = n - 1
        if strikes and len(strikes) == 1 and spec.get('align', True) and 0 < strikes[0] < need - 1:
            s = strikes[0]
            r = min(range(1, len(avail)), key=lambda k: (reach(frames[avail[k]]), k))
            left = [avail[round(i * r / s)] for i in range(s + 1)]
            right_n = need - s
            right = [avail[round(r + i * (len(avail) - 1 - r) / max(1, right_n - 1))] for i in range(right_n)][1:] \
                if right_n > 1 else []
            return left + right
        return spread(avail, need)
    if kind in ('hurt', 'death'):
        return spread(list(range(1, stored)), n - 1)
    if kind == 'terminal':
        return spread(list(range(0, stored)), n - 1)
    if kind == 'spawn':
        return spread(list(range(stored - 1, 0, -1)), n - 1)
    raise ValueError(kind)


def shifted(px, dx, dy):
    """Moves a frame by whole pixels (empty fill): for a base the redraw put higher or lower than the original."""
    if not dx and not dy:
        return px
    out = np.zeros_like(px)
    h, w = px.shape[:2]
    out[max(0, dy):h + min(0, dy), max(0, dx):w + min(0, dx)] = px[max(0, -dy):h - max(0, dy), max(0, -dx):w - max(0, dx)]
    return out


def build_rows(eid, cfg, meta):
    dx, dy = cfg.get('shift', [0, 0])
    read = globals()['rgba']

    def rgba(path):        # every frame and the base, moved by the config's shift
        return shifted(read(path), dx, dy)

    base = rgba(base_path(eid))
    zone = ndimage.binary_dilation(base[..., 3] > 0, iterations=6)
    zone3 = ndimage.binary_dilation(base[..., 3] > 0, iterations=3)
    rows = {}
    for name, a in meta['animations'].items():
        kind = row_kind(name, meta)
        n = a['frames']
        spec = cfg['sheet'][name]
        take = cfg['takes'][spec['from']]
        d = frames_dir(eid, spec['from'])
        count = take.get('stored') or len([f for f in os.listdir(d) if f.endswith('.png')])
        frames = [rgba(os.path.join(d, f'{i:02d}.png')) for i in range(count)]
        strikes = meta.get('events', {}).get(name, {}).get('strikes')
        idx = pick_frames(kind, spec, take, frames, n, strikes)
        if kind != 'idle' and not spec.get('keep_lit'):
            # PixelLab sometimes lights the whole body up for a frame: use the nearest frame of the take that is not lit
            ok = [i for i in range(len(frames)) if not lit_up(frames[i], base)]
            first = 2 if kind in ('hurt', 'death') else 0
            if ok:
                idx = idx[:first] + [i if i in ok else min(ok, key=lambda j: (abs(j - i), -j)) for i in idx[first:]]
        fr = [frames[i] for i in idx]
        if kind == 'idle':
            out = [base] + [only_main(f) for f in fr[1:]]
        elif kind == 'action':
            out = [f if spec.get('keep_effects') else near_base(f, zone) for f in fr] + [base]
            out[0] = base if idx[0] == 0 else out[0]
        elif kind == 'hurt':
            out = [only_main(strip_white(f, zone3)) for f in fr]
            out[0] = flash(out[0], 0.9, 0.75)
            out[1] = flash(out[1], 0.5, 0.4, (200, 205, 225))
            out.append(base)
        elif kind == 'death':
            out = [strip_white(f, zone3) if j < 6 else only_main(f, keep_motes=True) for j, f in enumerate(fr)]
            out[0] = flash(out[0], 0.9, 0.75)
            out[1] = flash(out[1], 0.5, 0.4, (200, 205, 225))
            fade = spec.get('fade', DEATH_FADE)
            for k, f in enumerate(fade):
                j = len(out) - len(fade) + k
                out[j] = dissolve(out[j], f)
            out.append(np.zeros_like(base))
        elif kind == 'terminal':
            out = [drop_dark_specks(f) for f in fr]
            out[0] = base if idx[0] == 0 else out[0]
            fade = spec.get('fade', TERMINAL_FADE)
            for k, f in enumerate(fade):
                j = len(out) - len(fade) + k
                out[j] = dissolve(out[j], f)
            out.append(np.zeros_like(base))
        else:   # spawn
            out = [only_main(f) for f in fr]
            for k, f in enumerate(spec.get('fade', SPAWN_FADE)):
                out[k] = dissolve(out[k], f)
            out.append(base)
        if spec.get('fade_edge') and len(out) > 1:
            out = out[:1] + [fade_edge(f, spec['fade_edge']) for f in out[1:-1]] + out[-1:]
        if len(out) != n:
            sys.exit(f'{eid} {name}: {len(out)} frames, the original has {n}')
        rows[name] = out
    return base, rows


def assemble(eid, cfg):
    meta = original_meta(eid)
    base, rows = build_rows(eid, cfg, meta)
    cw, ch = meta['cell_w'], meta['cell_h']
    order = sorted(meta['animations'], key=lambda k: meta['animations'][k]['row'])
    nrows = max(meta['animations'][k]['row'] for k in order) + 1
    sheet = np.zeros((nrows * ch, meta['columns'] * cw, 4), np.uint8)
    light = np.zeros(sheet.shape[:2] + (3,))
    for name in order:
        r = meta['animations'][name]['row']
        for c, px in enumerate(rows[name]):
            sheet[r * ch:(r + 1) * ch, c * cw:(c + 1) * cw] = px
            if not (name in ('hurt', 'death') and c < 2):
                light[r * ch:(r + 1) * ch, c * cw:(c + 1) * cw] = blur(emissive(px) * HALO)
    halo = np.concatenate([(light * 255 + 0.5).astype(np.uint8), np.full(light.shape[:2] + (1,), 255, np.uint8)], axis=2)
    ys, xs = np.nonzero(base[..., 3] > 0)      # base already carries the config's shift
    new = dict(meta)
    names = '' if cfg.get('new') else '_new'
    new['sheet'] = f'{eid}{names}_sheet.png'
    new['halo'] = dict(meta.get('halo') or {'gain': 0.55})
    new['halo']['sheet'] = f'{eid}{names}_halo.png'
    new['top_native'] = int(ys.min())
    new['idle_bbox_native'] = [int(xs.min()), int(ys.min()), int(xs.max()) + 1, int(ys.max()) + 1]
    new['generator'] = f'Tools/PixelLab/pixellab_enemy.py (Tools/PixelLab/enemies/{eid}.json)'
    if not cfg.get('new'):
        new['original'] = {'sheet': meta['sheet'], 'halo': (meta.get('halo') or {}).get('sheet'), 'generator': meta.get('generator')}
    return new, sheet, halo, light, rows


def cmd_build(args):
    bad_any = False
    for eid in enemy_ids(args.ids):
        cfg = load_config(eid)
        meta, sheet, halo, light, _ = assemble(eid, cfg)
        outputs = {meta['sheet']: sheet, meta['halo']['sheet']: halo}
        meta_path = os.path.join(ENEMIES, f'{eid}_sheet.json')
        if args.check:
            bad = [n for n, arr in outputs.items() if not os.path.exists(os.path.join(ENEMIES, n))
                   or not np.array_equal(rgba(os.path.join(ENEMIES, n)), arr)]
            with open(meta_path, encoding='utf-8') as f:
                if json.load(f) != meta:
                    bad.append(f'{eid}_sheet.json')
            print(f'{eid}: differs: ' + ', '.join(bad) if bad else f'{eid}: sheets and json match the config')
            bad_any |= bool(bad)
            continue
        for name, arr in outputs.items():
            Image.fromarray(arr, 'RGBA').save(os.path.join(ENEMIES, name), optimize=True)
        with open(meta_path, 'w', encoding='utf-8', newline='\n') as f:
            json.dump(meta, f, ensure_ascii=False, indent=1)
            f.write('\n')
        s = sheet.astype(float) / 255
        comp = np.clip(s[..., :3] * s[..., 3:4] + BG * (1 - s[..., 3:4]) + light * meta['halo']['gain'], 0, 1)
        os.makedirs(PREVIEWS, exist_ok=True)
        Image.fromarray((comp * 255).astype(np.uint8)).save(os.path.join(PREVIEWS, f'{eid}_sheet.png'))
        print(f'installed Enemies/{meta["sheet"]}, {meta["halo"]["sheet"]} and {eid}_sheet.json')
    if bad_any:
        sys.exit(1)


def cmd_review(args):
    os.makedirs(REVIEW, exist_ok=True)
    for eid in enemy_ids(args.ids):
        cfg = load_config(eid)
        meta, sheet, halo, light, rows = assemble(eid, cfg)
        cw, ch = meta['cell_w'], meta['cell_h']
        order = sorted(rows, key=lambda k: meta['animations'][k]['row'])
        per = args.columns
        lines = []
        for name in order:
            fr = rows[name]
            for i in range(0, len(fr), per):
                lines.append(fr[i:i + per])
        out = np.zeros((len(lines) * ch, per * cw, 3))
        out[:] = BG
        for li, line in enumerate(lines):
            for c, px in enumerate(line):
                p = px.astype(float) / 255
                y, x = li * ch, c * cw
                out[y:y + ch, x:x + cw] = p[..., :3] * p[..., 3:4] + BG * (1 - p[..., 3:4])
                out[y:y + ch, x + cw - 1] = 0.25
            out[li * ch + ch - 1, :] = 0.25
        Image.fromarray((out * 255).astype(np.uint8)).save(os.path.join(REVIEW, f'{eid}.png'))
        print(os.path.join(REVIEW, f'{eid}.png'), ' '.join(f'{n}:{len(rows[n])}' for n in order))
        for name, warn in frame_warnings(rows, meta).items():
            print(f'  {name}: {warn}')


def white_px(px):
    rgb = px[..., :3].astype(int)
    return int(((px[..., 3] > 0) & (rgb.min(axis=2) > 200)).sum())


def frame_warnings(rows, meta):
    """What to look at before accepting a sheet: frames whose body is much brighter or darker than the base (PixelLab
    lighting the figure up), big white effects (slashes, impact stars) and deaths that never fall."""
    base = rows['idle'][0]
    a0 = base[..., 3] > 0
    lum0 = base[..., :3][a0].astype(float).mean()
    w0, area0 = white_px(base), int(a0.sum())
    ys0 = np.where(a0.any(axis=1))[0]
    out = {}
    for name, fr in rows.items():
        bad, fx = [], []
        for i, px in enumerate(fr):
            a = px[..., 3] > 0
            if a.sum() < 0.3 * area0 or (name in ('hurt', 'death') and i < 2):
                continue
            k = px[..., :3][a].astype(float).mean() / lum0
            if k > 1.35 or k < 0.7:
                bad.append(f'{i}:{k:.2f}')
            extra = white_px(px) - w0
            if extra > max(40, 0.04 * area0):
                fx.append(f'{i}:{extra}')
        msg = []
        if bad:
            msg.append('brightness ' + ' '.join(bad))
        if fx:
            msg.append('white fx ' + ' '.join(fx))
        if name == 'death':
            body = [px for px in fr if (px[..., 3] > 0).sum() > 0.3 * area0]
            last = body[-1] if body else None
            if last is not None:
                ys = np.where((last[..., 3] > 0).any(axis=1))[0]
                if ys.min() - ys0.min() < 0.12 * (ys0.max() - ys0.min()) and ys.max() >= ys0.max() - 2:
                    msg.append('does not fall (last body frame as tall as the base)')
        if msg:
            out[name] = '; '.join(msg)
    return out


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = p.add_subparsers(dest='cmd', required=True)
    a = sub.add_parser('design')
    a.add_argument('ids', nargs='+')
    a.add_argument('--group', type=int, default=1)
    a.add_argument('--seed', type=int, default=7)
    a.add_argument('--prompt', default=DESIGN_PROMPT)
    a.add_argument('--max-jobs', type=int, default=4)
    a.set_defaults(func=cmd_design)
    a = sub.add_parser('animate')
    a.add_argument('ids', nargs='+')
    a.add_argument('--takes')
    a.add_argument('--max-jobs', type=int, default=10)
    a.set_defaults(func=cmd_animate)
    a = sub.add_parser('fetch')
    a.add_argument('ids', nargs='+')
    a.set_defaults(func=cmd_fetch)
    a = sub.add_parser('build')
    a.add_argument('ids', nargs='+')
    a.add_argument('--check', action='store_true')
    a.set_defaults(func=cmd_build)
    a = sub.add_parser('review')
    a.add_argument('ids', nargs='+')
    a.add_argument('--columns', type=int, default=12)
    a.set_defaults(func=cmd_review)
    args = p.parse_args()
    os.chdir(ROOT)
    args.func(args)


if __name__ == '__main__':
    main()
