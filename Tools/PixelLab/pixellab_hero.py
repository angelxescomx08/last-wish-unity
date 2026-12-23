#!/usr/bin/env python3
"""Hero sheets made with PixelLab (method: docs/pixellab-workflow.md).

Every hero has a config in Tools/PixelLab/heroes/<id>.json: the PixelLab object, the animations generated for it
(id and stored frame count), the prompts used, and which frames of which take go into each row of the game sheet.

Commands:
  place  <id> <candidate.png>      put a chosen design in the 96 px game cell (feet on row 93, feet centre on the
                                   original hero's) -> Tools/PixelLab/bases/<id>_96.png
  resize <id> <base.png> <desc>    redraw the base at the original hero's visual mass with PixelLab /v2/resize
                                   (1 generation, needs PIXELLAB_API_TOKEN) -> Tools/PixelLab/bases/<id>_96.png
  fetch  <id>                      download every animation listed in the config to Tools/PixelLab/frames/<id>/
  build  <id> [--check]            assemble and install Assets/Resources/Game/Heroes/<id>_new_{96,192,halo_96}.png and
                                   point <id>.json at them; --check only compares with the files on disk (exit 1)

Sheet rules (same for every hero): rows, frame counts and 83/84 ms timing come from the hero's original json
(Tools/PixelLab/originals/<id>.json): idle 24, attack 10, guard 9, hurt 7, cast 12, death 17. Idle frame 0 is the base
pose; attack, guard, hurt and cast end on it pixel for pixel; hurt and death open with the white hit flash all heroes
use (drawn here, PixelLab is told "no flash"); detached dark specks are removed; the halo is the blurred light of
cyan, white, warm and violet pixels; the ground contact is measured per frame like Tools/VfxLab/export_hero_art.py.
"""
import argparse
import base64
import io
import json
import math
import os
import subprocess
import sys
import urllib.error
import urllib.request

import numpy as np
from PIL import Image, ImageFilter
from scipy import ndimage

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, '..', '..'))
HEROES = os.path.join(ROOT, 'Assets', 'Resources', 'Game', 'Heroes')
CELL, GROUND = 96, 93
OUTLINE = np.array([7, 5, 12])
HALO = 0.35
ACTIONS_ENDING_ON_BASE = ('attack', 'guard', 'hurt', 'cast')


def load_config(hero):
    with open(os.path.join(HERE, 'heroes', f'{hero}.json'), encoding='utf-8') as f:
        return json.load(f)


def original_meta(hero):
    with open(os.path.join(HERE, 'originals', f'{hero}.json'), encoding='utf-8') as f:
        return json.load(f)


def rgba(path):
    return np.asarray(Image.open(path).convert('RGBA')).copy()


# ---------------------------------------------------------------- place / resize

def place_in_cell(fig, feet_x):
    """Crops a figure to its pixels and puts it in a 96 px cell with the soles on row 93 and the feet centred on feet_x."""
    a = np.asarray(fig)[..., 3] > 0
    ys, xs = np.nonzero(a)
    fig = fig.crop((xs.min(), ys.min(), xs.max() + 1, ys.max() + 1))
    a = np.asarray(fig)[..., 3] > 0
    low = a[-4:].any(axis=0).nonzero()[0]
    fx = (low.min() + low.max() + 1) / 2
    cell = Image.new('RGBA', (CELL, CELL), (0, 0, 0, 0))
    cell.alpha_composite(fig, (int(round(feet_x - fx)), GROUND + 1 - fig.height))
    return cell


def original_feet_x(hero):
    first = original_meta(hero)['ground']['frames']['idle'][0]
    return float(first[0] if isinstance(first, list) else str(first).split()[0])


def cmd_place(args):
    cell = place_in_cell(Image.open(args.candidate).convert('RGBA'), original_feet_x(args.hero))
    out = os.path.join(HERE, 'bases', f'{args.hero}_96.png')
    os.makedirs(os.path.dirname(out), exist_ok=True)
    cell.save(out)
    a = np.asarray(cell)[..., 3] > 0
    ys, xs = np.nonzero(a)
    print(f'{out}: figure {xs.max() - xs.min() + 1}x{ys.max() - ys.min() + 1}, area {int(a.sum())}')


def b64png(im):
    buf = io.BytesIO()
    im.save(buf, 'PNG')
    return base64.b64encode(buf.getvalue()).decode()


def cmd_resize(args):
    base = Image.open(args.base).convert('RGBA')
    a = np.asarray(base)[..., 3] > 0
    ys, xs = np.nonzero(a)
    crop = base.crop((xs.min(), ys.min(), xs.max() + 1, ys.max() + 1))
    orig = rgba(os.path.join(HEROES, f'{args.hero}_96.png'))[:CELL, :CELL, 3] > 0
    k = math.sqrt(orig.sum() / a.sum())
    tw, th = round(crop.width * k), round(crop.height * k)
    print(f'figure {crop.width}x{crop.height} area {int(a.sum())} -> original area {int(orig.sum())}: x{k:.3f}, {tw}x{th}')
    body = {'description': args.description, 'reference_image': {'base64': b64png(crop)},
            'reference_image_size': {'width': crop.width, 'height': crop.height},
            'target_size': {'width': tw, 'height': th}, 'view': 'side', 'no_background': True,
            'color_image': {'base64': b64png(crop)}, 'seed': args.seed}
    req = urllib.request.Request('https://api.pixellab.ai/v2/resize', data=json.dumps(body).encode(), method='POST',
                                 headers={'Authorization': 'Bearer ' + os.environ['PIXELLAB_API_TOKEN'],
                                          'Content-Type': 'application/json'})
    try:
        with urllib.request.urlopen(req, timeout=300) as r:
            res = json.load(r)
    except urllib.error.HTTPError as e:
        sys.exit(f'HTTP {e.code}: {e.read().decode()[:500]}')
    fig = Image.open(io.BytesIO(base64.b64decode(res['image']['base64']))).convert('RGBA')
    cell = place_in_cell(fig, original_feet_x(args.hero))
    out = os.path.join(HERE, 'bases', f'{args.hero}_96.png')
    os.makedirs(os.path.dirname(out), exist_ok=True)
    cell.save(out)
    print(f'{out}: area {int((np.asarray(cell)[..., 3] > 0).sum())}, usage {res.get("usage")}')


# ---------------------------------------------------------------- fetch

def frames_dir(hero, anim):
    return os.path.join(HERE, 'frames', hero, anim)


def cmd_fetch(args):
    cfg = load_config(args.hero)
    for anim, (uid, count) in cfg['animations'].items():
        d = frames_dir(args.hero, anim)
        os.makedirs(d, exist_ok=True)
        for i in range(count):
            path = os.path.join(d, f'{i:02d}.png')
            if os.path.exists(path):
                continue
            url = f'{cfg["files_url"]}/{cfg["object_id"]}/animations/{uid}/unknown/{i}.png'
            subprocess.run(['curl.exe' if os.name == 'nt' else 'curl', '-sS', '-f', '--retry', '5', '--retry-all-errors',
                            '--retry-delay', '2', '-o', path, url], check=True)
        print(anim, count)


# ---------------------------------------------------------------- build

def components(px):
    a = px[..., 3] > 0
    lab, n = ndimage.label(a, structure=np.ones((3, 3)))
    sizes = ndimage.sum(a, lab, range(1, n + 1)) if n else np.array([])
    return lab, n, sizes


def only_main(px, keep_motes=False):
    """Keeps the figure (largest 8-connected piece); keep_motes also keeps tiny bright motes (<= 3 px)."""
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
    """Removes small detached dark debris and keeps bright effects (slashes, bolts, sparks, barriers)."""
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


def flash(px, k_even, k_odd, target=(255, 255, 255)):
    """The hit flash of the hero sheets: the outline stays dark, the inside goes towards white (checker dither)."""
    out = px.copy()
    a = out[..., 3] > 0
    dark = np.abs(out[..., :3].astype(int) - OUTLINE).sum(axis=2) < 40
    yy, xx = np.mgrid[:CELL, :CELL]
    k = np.where((yy + xx) % 2 == 0, k_even, k_odd)[..., None]
    rgb = out[..., :3].astype(float)
    lit = rgb + (np.array(target, float) - rgb) * k
    m = a & ~dark
    out[m, :3] = (lit[m] + 0.5).astype(np.uint8)
    return out


def fix_pink(px, box):
    """PixMiniMax tends to tint cyan glows (blade, crystal) pink: inside box, pink goes back to cyan with the same light."""
    out = px.copy()
    rgb = px[..., :3].astype(int)
    r, g, b = rgb[..., 0], rgb[..., 1], rgb[..., 2]
    x0, y0, x1, y1 = box
    yy, xx = np.mgrid[:CELL, :CELL]
    pink = (px[..., 3] > 0) & (r > 120) & (b > 90) & (g < r - 40) & (xx >= x0) & (xx < x1) & (yy >= y0) & (yy < y1)
    hi, lo = rgb.max(axis=2), rgb.min(axis=2)
    out[pink, 0], out[pink, 1], out[pink, 2] = lo[pink], hi[pink], hi[pink]
    return out


def emissive(px):
    rgb = px[..., :3].astype(float) / 255
    r, g, b = rgb[..., 0], rgb[..., 1], rgb[..., 2]
    m = (px[..., 3] > 0) & (((b > 0.7) & (g > 0.65) & (r < g - 0.15)) | (rgb.min(axis=2) > 0.88)
                            | ((r > 0.85) & (g > 0.45) & (b < 0.5)) | ((r > 0.6) & (b > 0.8) & (g < 0.55)))
    e = np.zeros(rgb.shape)
    e[m] = rgb[m]
    return e


def blur(e):
    im = Image.fromarray((np.clip(e, 0, 1) * 255).astype(np.uint8))
    near = np.asarray(im.filter(ImageFilter.GaussianBlur(1.4)), float) / 255
    far = np.asarray(im.filter(ImageFilter.GaussianBlur(4.0)), float) / 255
    return np.clip(near * 0.9 + far * 1.1, 0, 1)


def build_rows(hero, cfg):
    sheet = cfg['sheet']

    def take(row):
        spec = sheet[row]
        return [rgba(os.path.join(frames_dir(hero, spec['from']), f'{i:02d}.png')) for i in spec['frames']]

    base = rgba(os.path.join(frames_dir(hero, sheet['idle']['from']), '00.png'))
    rows = {}
    idle = take('idle')
    box = sheet['idle'].get('fix_pink')
    rows['idle'] = [base if i == 0 else only_main(fix_pink(f, box) if box else f) for i, f in enumerate(idle)]
    for row in ('attack', 'guard', 'cast'):
        rows[row] = [drop_dark_specks(f) for f in take(row)] + [base]
    for row in ('hurt', 'death'):
        fr = take(row)
        fr[0] = flash(fr[0], 0.9, 0.75)
        fr[1] = flash(fr[1], 0.5, 0.4, (200, 205, 225))
        rows[row] = [only_main(f, keep_motes=row == 'death') for f in fr]
    rows['hurt'].append(base)
    return base, rows


def ground_of(rows, order):
    ground = {}
    for name in order:
        out = []
        for px in rows[name]:
            m = px[..., 3] > 0
            ys = np.where(m.any(axis=1))[0]
            low = min(GROUND, int(ys.max())) if ys.size else GROUND
            cols = np.where(m[max(0, low - 3):low + 1].any(axis=0))[0]
            x0, x1 = (int(cols.min()), int(cols.max()) + 1) if cols.size else (CELL // 2 - 8, CELL // 2 + 8)
            out.append([round((x0 + x1) / 2, 1), x1 - x0])
        ground[name] = out
    return {'y': GROUND + 1, 'frames': ground}


def cmd_build(args):
    hero, cfg = args.hero, load_config(args.hero)
    meta = original_meta(hero)
    order = sorted(meta['animations'], key=lambda n: meta['animations'][n]['row'])
    base, rows = build_rows(hero, cfg)
    problems = []
    for name in order:
        want = len(meta['animations'][name]['durations_ms'])
        if len(rows[name]) != want:
            problems.append(f'{name}: {len(rows[name])} frames, the original has {want}')
    if len(cfg['sheet']['cast'].get('point', [])) != 2:
        problems.append('cast: write "point": [x, y], the middle of the burst on the cast frame (96 px cell)')
    if np.where(base[..., 3] > 0)[0].max() != GROUND:
        problems.append(f'base pose: soles not on row {GROUND}')
    if problems:
        sys.exit('\n'.join(problems))

    s96 = np.zeros((len(order) * CELL, 24 * CELL, 4), np.uint8)
    light = np.zeros(s96.shape[:2] + (3,))
    for r, name in enumerate(order):
        for c, px in enumerate(rows[name]):
            s96[r * CELL:(r + 1) * CELL, c * CELL:(c + 1) * CELL] = px
            if not (name in ('hurt', 'death') and c < 2):      # the hit flash is not a light source
                light[r * CELL:(r + 1) * CELL, c * CELL:(c + 1) * CELL] = blur(emissive(px) * HALO)
    s192 = np.repeat(np.repeat(s96, 2, 0), 2, 1)
    h96 = np.concatenate([(light * 255 + 0.5).astype(np.uint8), np.full(light.shape[:2] + (1,), 255, np.uint8)], axis=2)

    px = rows['attack'][meta['events']['attack']['strike_frame']]
    ys, xs = np.where(px[..., 3] > 0)
    sel = xs >= xs.max() - 2
    meta['events']['attack']['strike_point'] = [round(float(xs[sel].mean()), 3), round(float(ys[sel].mean()), 3)]
    # the middle of the burst, read off the cast frame and written in the config: the topmost pixel can be a loose speck
    meta['events']['cast']['cast_point'] = [float(v) for v in cfg['sheet']['cast']['point']]
    new = f'{hero}_new'
    meta['sheets'] = {'192': f'Heroes/{new}_192', '96': f'Heroes/{new}_96'}
    meta['halo']['sheet'] = f'Heroes/{new}_halo_96'
    meta['ground'] = ground_of(rows, order)
    meta['generator'] = f'Tools/PixelLab/pixellab_hero.py (Tools/PixelLab/heroes/{hero}.json)'

    outputs = {f'{new}_96.png': s96, f'{new}_192.png': s192, f'{new}_halo_96.png': h96}
    meta_path = os.path.join(HEROES, f'{hero}.json')
    if args.check:
        bad = [n for n, arr in outputs.items() if not os.path.exists(os.path.join(HEROES, n))
               or not np.array_equal(rgba(os.path.join(HEROES, n)), arr)]
        with open(meta_path, encoding='utf-8') as f:
            on_disk = json.load(f)
        if on_disk != meta:
            bad.append(f'{hero}.json')
        print('differs: ' + ', '.join(bad) if bad else f'{hero}: sheets and json match the config')
        sys.exit(1 if bad else 0)
    for name, arr in outputs.items():
        Image.fromarray(arr, 'RGBA').save(os.path.join(HEROES, name), optimize=True)
    with open(meta_path, 'w', encoding='utf-8', newline='\n') as f:
        json.dump(meta, f, ensure_ascii=False, indent=2)
        f.write('\n')
    bg = np.array([38, 42, 62], float) / 255
    s = s96.astype(float) / 255
    comp = np.clip(s[..., :3] * s[..., 3:4] + bg * (1 - s[..., 3:4]) + light * meta['halo']['gain'], 0, 1)
    os.makedirs(os.path.join(HERE, 'previews'), exist_ok=True)
    Image.fromarray((comp * 255).astype(np.uint8)).save(os.path.join(HERE, 'previews', f'{hero}_sheet.png'))
    print(f'installed Heroes/{new}_* and {hero}.json; preview Tools/PixelLab/previews/{hero}_sheet.png')


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = p.add_subparsers(dest='cmd', required=True)
    a = sub.add_parser('place')
    a.add_argument('hero')
    a.add_argument('candidate')
    a.set_defaults(func=cmd_place)
    a = sub.add_parser('resize')
    a.add_argument('hero')
    a.add_argument('base')
    a.add_argument('description')
    a.add_argument('--seed', type=int, default=1)
    a.set_defaults(func=cmd_resize)
    a = sub.add_parser('fetch')
    a.add_argument('hero')
    a.set_defaults(func=cmd_fetch)
    a = sub.add_parser('build')
    a.add_argument('hero')
    a.add_argument('--check', action='store_true')
    a.set_defaults(func=cmd_build)
    args = p.parse_args()
    os.chdir(ROOT)
    args.func(args)


if __name__ == '__main__':
    main()
