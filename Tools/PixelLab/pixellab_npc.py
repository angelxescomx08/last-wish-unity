#!/usr/bin/env python3
"""Room NPC sheets made with PixelLab: El Mercader (shop), La Alquimista (fusions) and El Brujo (upgrades).
Method: docs/pixellab-workflow.md, section 6. Helpers (API, cleanup, halo) come from pixellab_enemy.py.

Every NPC has a config in Tools/PixelLab/npcs/<id>.json: the game json it replaces ("meta", e.g. "Shop/merchant"), the
redrawn base pose, the PixelLab object, the takes with their exact prompts and which take goes into each row.

Commands (one or more ids, or "all"):
  design  <ids>          redraw idle frame 0 of the original sheet (POST /v2/edit-images-v2, same pose, size and colours,
                         10 generations) -> Tools/PixelLab/npc_bases/<id>.png in the original 96 px cell
  animate <ids>          import the base as an object (free, once), queue every take without an id, wait and fetch
  fetch   <ids>          download the takes to Tools/PixelLab/npc_frames/<id>/<take>/NN.png
  review  <ids>          contact sheet -> Tools/PixelLab/review/npc_<id>.png (not committed) and warnings
  build   <ids> [--check]  install <folder>/<id>_new_96.png and <id>_new_halo_96.png and point <id>.json at them

Sheet rules: rows, frame counts and 83/84 ms timing come from the original json (copied once to
Tools/PixelLab/npc_originals/<id>.json, never edited). Every clip starts on the base pose (idle frame 0) and the actions end
on it pixel for pixel; the talk loop's last frame leads back into it. The anchors the rooms use (mouth, lantern, flask,
staff, hand) and the ground line are the original ones (the redraw keeps the figure in place); "top" is re-measured over
every frame so the speech bubble never hides a raised staff or flask; the cast event keeps its frame (the take is
re-timed so its highest pose lands there) and its point moves to the glow nearest the original point in that frame.
"""
import argparse
import json
import os
import subprocess
import sys
import time

import numpy as np
from PIL import Image
from scipy import ndimage

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import pixellab_enemy as pe  # noqa: E402

HERE = pe.HERE
ROOT = pe.ROOT
GAME = os.path.join(ROOT, 'Assets', 'Resources', 'Game')
CONFIGS = os.path.join(HERE, 'npcs')
BASES = os.path.join(HERE, 'npc_bases')
DESIGNS = os.path.join(HERE, 'npc_designs')
FRAMES = os.path.join(HERE, 'npc_frames')
ORIGINALS = os.path.join(HERE, 'npc_originals')
PREVIEWS = os.path.join(HERE, 'previews', 'npcs')
REVIEW = os.path.join(HERE, 'review')
CELL = 96

DESIGN_PROMPT = ("Redraw this exact same character as polished high quality pixel art for a dark fantasy RPG, in the "
                 "style of the game's heroes: keep the same pose, silhouette, proportions, size, clothes, colors and "
                 "facing (right), and keep the face visible in the same place. Crisp single dark outline, medium shading "
                 "with soft highlights, more detail in the face, the hands and the materials. Remove the thin cyan rim "
                 "light along the right edge: the outline is dark everywhere. No background, nothing added around it.")


def ids_of(args_ids):
    if args_ids == ['all']:
        return sorted(f[:-5] for f in os.listdir(CONFIGS) if f.endswith('.json'))
    return args_ids


def load_config(nid):
    with open(os.path.join(CONFIGS, f'{nid}.json'), encoding='utf-8') as f:
        return json.load(f)


def save_config(nid, cfg):
    with open(os.path.join(CONFIGS, f'{nid}.json'), 'w', encoding='utf-8', newline='\n') as f:
        json.dump(cfg, f, ensure_ascii=False, indent=2)
        f.write('\n')


def original_meta(nid, cfg=None):
    path = os.path.join(ORIGINALS, f'{nid}.json')
    if not os.path.exists(path):
        cfg = cfg or load_config(nid)
        with open(os.path.join(GAME, cfg['meta'] + '.json'), encoding='utf-8') as f:
            meta = json.load(f)
        if meta['sheet'].endswith('_new_96'):
            sys.exit(f'{nid}: the game json already points at a PixelLab sheet and there is no copy of the original')
        os.makedirs(ORIGINALS, exist_ok=True)
        with open(path, 'w', encoding='utf-8', newline='\n') as f:
            json.dump(meta, f, ensure_ascii=False, indent=2)
            f.write('\n')
    with open(path, encoding='utf-8') as f:
        return json.load(f)


def original_base(nid):
    meta = original_meta(nid)
    sheet = pe.rgba(os.path.join(GAME, meta['sheet'] + '.png'))
    r = meta['animations']['idle']['row']
    return sheet[r * CELL:(r + 1) * CELL, :CELL].copy()


def base_path(nid):
    return os.path.join(BASES, f'{nid}.png')


def frames_dir(nid, take):
    return os.path.join(FRAMES, nid, take)


# ---------------------------------------------------------------- design

def design_canvas(nid):
    base = original_base(nid)
    ys, xs = np.nonzero(base[..., 3] > 0)
    x0, y0, x1, y1 = xs.min(), ys.min(), xs.max() + 1, ys.max() + 1
    s = max(32, (max(x1 - x0, y1 - y0) + 8 + 3) // 4 * 4)
    canvas = np.zeros((s, s, 4), np.uint8)
    ox, oy = (s - (x1 - x0)) // 2, s - 4 - (y1 - y0)
    canvas[oy:oy + y1 - y0, ox:ox + x1 - x0] = base[y0:y1, x0:x1]
    return canvas, (int(x0 - ox), int(y0 - oy))


def place_design(nid, design, offset):
    cell = np.zeros((CELL, CELL, 4), np.uint8)
    dx, dy = offset
    h, w = design.shape[:2]
    sx0, sy0, tx0, ty0 = max(0, -dx), max(0, -dy), max(0, dx), max(0, dy)
    tw, th = min(w - sx0, CELL - tx0), min(h - sy0, CELL - ty0)
    cell[ty0:ty0 + th, tx0:tx0 + tw] = design[sy0:sy0 + th, sx0:sx0 + tw]
    cell[cell[..., 3] < 128] = 0
    cell[cell[..., 3] > 0, 3] = 255
    zone = ndimage.binary_dilation(original_base(nid)[..., 3] > 0, iterations=4)
    lab, n, _ = pe.components(cell)
    for k in range(1, n + 1):
        if not ((lab == k) & zone).any():
            cell[lab == k] = 0
    return cell


def cmd_design(args):
    os.makedirs(DESIGNS, exist_ok=True)
    os.makedirs(BASES, exist_ok=True)
    jobs = []
    for nid in ids_of(args.ids):
        original_meta(nid)
        canvas, off = design_canvas(nid)
        s = canvas.shape[0]
        r = pe.api('POST', '/edit-images-v2', {'method': 'edit_with_text', 'image_size': {'width': s, 'height': s},
                                               'description': args.prompt, 'no_background': True, 'seed': args.seed,
                                               'edit_images': [{'image': pe.img_field(canvas), 'width': s, 'height': s}]})
        print('design', nid, s, r['background_job_id'], flush=True)
        jobs.append((nid, s, off, r['background_job_id']))
    while jobs:
        time.sleep(8)
        for item in list(jobs):
            nid, s, off, job = item
            st, r = pe.job_status(job)
            if st not in ('completed', 'failed'):
                continue
            jobs.remove(item)
            if st == 'failed':
                print('FAILED', nid, json.dumps(r)[:500], flush=True)
                continue
            im = np.asarray(pe.decode_image((r.get('last_response') or {}).get('images')[0]))
            Image.fromarray(im, 'RGBA').save(os.path.join(DESIGNS, f'{nid}.png'))
            cell = place_design(nid, im, off)
            Image.fromarray(cell, 'RGBA').save(base_path(nid))
            cfg = load_config(nid)
            cfg['design'] = {'endpoint': 'POST /v2/edit-images-v2 (edit_with_text)', 'seed': args.seed, 'canvas': s,
                             'offset': list(off), 'job': job, 'prompt': args.prompt,
                             'source': 'idle frame 0 of the original sheet'}
            save_config(nid, cfg)
            print('placed', nid, 'area', int((cell[..., 3] > 0).sum()), 'original',
                  int((original_base(nid)[..., 3] > 0).sum()), 'usage', r.get('usage'), flush=True)


# ---------------------------------------------------------------- animate / fetch

def import_object(nid, cfg):
    if cfg.get('object_id'):
        return cfg['object_id']
    r = pe.api('POST', '/objects/import', {'image': pe.img_field(Image.open(base_path(nid)).convert('RGBA')),
                                           'name': f'Last Wish - {cfg.get("name", nid)} (NPC)'})
    cfg['object_id'] = r['object_id']
    save_config(nid, cfg)
    return r['object_id']


def fetch(nid, takes=None):
    cfg = load_config(nid)
    if not cfg.get('object_id'):
        return
    obj = pe.api('GET', f'/objects/{cfg["object_id"]}')
    groups = {a['animation_group_id']: a for a in obj.get('animations', [])}
    by_name = {a.get('display_name'): a['animation_group_id'] for a in obj.get('animations', [])}
    changed = False
    for take, spec in cfg['takes'].items():
        if not spec.get('id') and by_name.get(take):
            spec['id'], changed = by_name[take], True
        if (takes and take not in takes) or not spec.get('id'):
            continue
        g = groups.get(spec['id'])
        urls = (g['directions'][0]['storage_urls'] or {}).get('frames') if g and g.get('directions') else None
        if not urls:
            continue
        d = frames_dir(nid, take)
        os.makedirs(d, exist_ok=True)
        for i, url in enumerate(urls):
            path = os.path.join(d, f'{i:02d}.png')
            if not os.path.exists(path):
                pe.download(url, path)
        if spec.get('stored') != len(urls):
            spec['stored'], changed = len(urls), True
            spec.pop('jobs', None)
        print(nid, take, len(urls), 'frames', flush=True)
    if changed:
        save_config(nid, cfg)


def cmd_fetch(args):
    for nid in ids_of(args.ids):
        fetch(nid)


def cmd_animate(args):
    queue, running = [], {}
    for nid in ids_of(args.ids):
        cfg = load_config(nid)
        for take, spec in cfg['takes'].items():
            if not spec.get('id'):
                queue.append((nid, take))
            elif not spec.get('stored'):
                for j in spec.get('jobs', []):
                    running[j] = (nid, take)
    print(f'{len(queue)} takes to queue, {len(running)} running', flush=True)
    while queue or running:
        while queue and len(running) < args.max_jobs:
            nid, take = queue.pop(0)
            cfg = load_config(nid)
            oid = import_object(nid, cfg)
            spec = cfg['takes'][take]
            body = {'mode': spec.get('mode', 'v3'), 'animation_description': spec['description'],
                    'frame_count': spec['frame_count'], 'keep_first_frame': True, 'display_name': take}
            if spec.get('end_frame') == 'base':
                body['end_frame'] = pe.img_field(Image.open(base_path(nid)).convert('RGBA'))
            r = pe.api('POST', f'/objects/{oid}/animations', body)
            spec['id'] = r['animation_group_id']
            spec['jobs'] = [s.get('background_job_id') or s.get('job_id') for s in r.get('submissions', [])]
            save_config(nid, cfg)
            for j in spec['jobs']:
                running[j] = (nid, take)
            print(nid, take, 'queued', flush=True)
        time.sleep(10)
        for j, (nid, take) in list(running.items()):
            st, r = pe.job_status(j)
            if st in ('completed', 'failed'):
                running.pop(j)
                print(nid, take, st, r.get('usage'), flush=True)
                if st == 'completed':
                    try:
                        fetch(nid, [take])
                    except (subprocess.CalledProcessError, RuntimeError) as e:
                        print(nid, take, 'fetch error (run fetch again)', e, flush=True)
                else:
                    cfg = load_config(nid)
                    cfg['takes'][take].pop('id', None)
                    save_config(nid, cfg)
    print('animate done', flush=True)


# ---------------------------------------------------------------- build

def top_of(px):
    ys = np.where((pe.only_main(px)[..., 3] > 0).any(axis=1))[0]
    return int(ys.min()) if ys.size else CELL


def fix_blue(px, base, box):
    """Inside box [x0, y0, x1, y1]: pixels PixelLab tinted pale blue (a light it invented, e.g. round the Mercader's
    lantern) go back to the base pose's pixel there, or to empty where the base has none."""
    out = px.copy()
    rgb = px[..., :3].astype(int)
    x0, y0, x1, y1 = box
    yy, xx = np.mgrid[:CELL, :CELL]
    box = (xx >= x0) & (xx < x1) & (yy >= y0) & (yy < y1)
    m = (px[..., 3] > 0) & (rgb[..., 2] > rgb[..., 0] + 30) & (rgb[..., 2] > 110) & box
    if m.sum() > 30:
        # a lit frame: the whole box comes back from the base (the shape's grey edge and the whitened glass do not pass
        # the blue test); keep the box on parts that do not move in that row
        out[box] = base[box]
    out[m] = base[m]
    return out


def build_rows(nid, cfg, meta):
    dx, dy = cfg.get('shift', [0, 0])          # whole-pixel move of the base and every frame (a redraw that sits higher)

    def read(path):
        return pe.shifted(pe.rgba(path), dx, dy)

    base = read(base_path(nid))
    zone = ndimage.binary_dilation(base[..., 3] > 0, iterations=6)
    rows = {}
    for name, a in meta['animations'].items():
        n = len(a['durations_ms'])
        spec = cfg['sheet'][name]
        take = cfg['takes'][spec['from']]
        frames = [read(os.path.join(frames_dir(nid, spec['from']), f'{i:02d}.png')) for i in range(take['stored'])]
        if spec.get('frames') is not None:
            idx = list(spec['frames'])
        elif name == 'idle' or a['loop']:
            idx = list(range(n))
        else:
            last = len(frames) - 1 if take.get('end_frame') == 'base' else len(frames)
            avail = list(range(last))
            ev = (meta.get('events') or {}).get(name)
            need = n - 1
            if ev and 0 < ev['frame'] < need - 1:
                # the highest pose of the take (raised staff or flask) lands on the event's frame
                s = ev['frame']
                r = min(range(1, len(avail)), key=lambda k: (top_of(frames[avail[k]]), k))
                left = [avail[round(i * r / s)] for i in range(s + 1)]
                rn = need - s
                right = [avail[round(r + i * (len(avail) - 1 - r) / max(1, rn - 1))] for i in range(rn)][1:] if rn > 1 else []
                idx = left + right
            else:
                idx = pe.spread(avail, need)
        if name != 'idle':
            ok = [i for i in range(len(frames)) if not pe.lit_up(frames[i], base)]
            if ok:
                idx = [i if i in ok else min(ok, key=lambda j: (abs(j - i), -j)) for i in idx]
        fr = [frames[i] for i in idx]
        if spec.get('fix_blue'):
            fr = [fix_blue(f, base, spec['fix_blue']) for f in fr]
        if name == 'idle':
            out = [base] + [pe.only_main(f, keep_motes=True) for f in fr[1:]]
        else:
            out = [f if spec.get('keep_effects') else pe.near_base(f, zone) for f in fr]
            out[0] = base
            if not a['loop']:
                out.append(base)
        if len(out) != n:
            sys.exit(f'{nid} {name}: {len(out)} frames, the original has {n}')
        rows[name] = out
    return base, rows


def glow_point(px, near):
    """Centroid of the glow (bright saturated pixels) nearest to the original point, or None."""
    e = pe.emissive(px).max(axis=2) > 0
    lab, n = ndimage.label(e, structure=np.ones((3, 3)))
    best = None
    for k in range(1, n + 1):
        ys, xs = np.nonzero(lab == k)
        if ys.size < 3:
            continue
        c = (float(xs.mean()) + 0.5, float(ys.mean()) + 0.5)
        d = (c[0] - near[0]) ** 2 + (c[1] - near[1]) ** 2
        if best is None or d < best[0]:
            best = (d, c)
    return (round(best[1][0], 2), round(best[1][1], 2)) if best and best[0] < 24 ** 2 else None


def assemble(nid, cfg):
    meta = original_meta(nid)
    base, rows = build_rows(nid, cfg, meta)
    order = sorted(meta['animations'], key=lambda k: meta['animations'][k]['row'])
    nrows = max(meta['animations'][k]['row'] for k in order) + 1
    sheet = np.zeros((nrows * CELL, meta['columns'] * CELL, 4), np.uint8)
    light = np.zeros(sheet.shape[:2] + (3,))
    for name in order:
        r = meta['animations'][name]['row']
        for c, px in enumerate(rows[name]):
            sheet[r * CELL:(r + 1) * CELL, c * CELL:(c + 1) * CELL] = px
            light[r * CELL:(r + 1) * CELL, c * CELL:(c + 1) * CELL] = pe.blur(pe.emissive(px) * pe.HALO)
    halo = np.concatenate([(light * 255 + 0.5).astype(np.uint8), np.full(light.shape[:2] + (1,), 255, np.uint8)], axis=2)
    folder, stem = meta['sheet'].rsplit('/', 1)
    stem = stem[:-3] if stem.endswith('_96') else stem
    new = json.loads(json.dumps(meta))
    new['sheet'] = f'{folder}/{stem}_new_96'
    new['halo']['sheet'] = f'{folder}/{stem}_new_halo_96'
    new['anchors']['top'] = min(top_of(px) for fr in rows.values() for px in fr)
    for name, ev in (new.get('events') or {}).items():
        p = glow_point(rows[name][ev['frame']], ev['point'])
        if p:
            ev['point'] = list(p)
    new['generator'] = f'Tools/PixelLab/pixellab_npc.py (Tools/PixelLab/npcs/{nid}.json)'
    new['original'] = {'sheet': meta['sheet'], 'halo': meta['halo']['sheet'], 'generator': meta.get('generator')}
    return new, sheet, halo, light, rows, folder, stem


def cmd_build(args):
    bad_any = False
    for nid in ids_of(args.ids):
        cfg = load_config(nid)
        meta, sheet, halo, light, _, folder, stem = assemble(nid, cfg)
        outputs = {os.path.join(GAME, meta['sheet'] + '.png'): sheet, os.path.join(GAME, meta['halo']['sheet'] + '.png'): halo}
        meta_path = os.path.join(GAME, cfg['meta'] + '.json')
        if args.check:
            bad = [os.path.basename(p) for p, arr in outputs.items() if not os.path.exists(p) or not np.array_equal(pe.rgba(p), arr)]
            with open(meta_path, encoding='utf-8') as f:
                if json.load(f) != meta:
                    bad.append(os.path.basename(meta_path))
            print(f'{nid}: differs: ' + ', '.join(bad) if bad else f'{nid}: sheets and json match the config')
            bad_any |= bool(bad)
            continue
        for p, arr in outputs.items():
            Image.fromarray(arr, 'RGBA').save(p, optimize=True)
        with open(meta_path, 'w', encoding='utf-8', newline='\n') as f:
            json.dump(meta, f, ensure_ascii=False, indent=2)
            f.write('\n')
        s = sheet.astype(float) / 255
        comp = np.clip(s[..., :3] * s[..., 3:4] + pe.BG * (1 - s[..., 3:4]) + light * meta['halo']['gain'], 0, 1)
        os.makedirs(PREVIEWS, exist_ok=True)
        Image.fromarray((comp * 255).astype(np.uint8)).save(os.path.join(PREVIEWS, f'{nid}_sheet.png'))
        print(f'installed {meta["sheet"]}, {meta["halo"]["sheet"]} and {cfg["meta"]}.json (top {meta["anchors"]["top"]}, '
              f'events {json.dumps(meta.get("events"))})')
    if bad_any:
        sys.exit(1)


def cmd_review(args):
    os.makedirs(REVIEW, exist_ok=True)
    for nid in ids_of(args.ids):
        cfg = load_config(nid)
        meta, sheet, halo, light, rows, _, _ = assemble(nid, cfg)
        order = sorted(rows, key=lambda k: meta['animations'][k]['row'])
        lines = []
        for name in order:
            for i in range(0, len(rows[name]), 12):
                lines.append(rows[name][i:i + 12])
        out = np.zeros((len(lines) * CELL, 12 * CELL, 3)) + pe.BG
        for li, line in enumerate(lines):
            for c, px in enumerate(line):
                p = px.astype(float) / 255
                out[li * CELL:(li + 1) * CELL, c * CELL:(c + 1) * CELL] = p[..., :3] * p[..., 3:4] + pe.BG * (1 - p[..., 3:4])
                out[li * CELL:(li + 1) * CELL, (c + 1) * CELL - 1] = 0.25
            out[(li + 1) * CELL - 1] = 0.25
        im = Image.fromarray((out * 255).astype(np.uint8))
        im = im.resize((im.width * args.scale, im.height * args.scale), Image.NEAREST)
        im.save(os.path.join(REVIEW, f'npc_{nid}.png'))
        print(os.path.join(REVIEW, f'npc_{nid}.png'), ' '.join(f'{n}:{len(rows[n])}' for n in order),
              'top', meta['anchors']['top'], 'events', json.dumps(meta.get('events')))
        for name, warn in pe.frame_warnings(rows, meta).items():
            if name != 'death':
                print(f'  {name}: {warn}')


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = p.add_subparsers(dest='cmd', required=True)
    a = sub.add_parser('design')
    a.add_argument('ids', nargs='+')
    a.add_argument('--seed', type=int, default=7)
    a.add_argument('--prompt', default=DESIGN_PROMPT)
    a.set_defaults(func=cmd_design)
    a = sub.add_parser('animate')
    a.add_argument('ids', nargs='+')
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
    a.add_argument('--scale', type=int, default=1)
    a.set_defaults(func=cmd_review)
    args = p.parse_args()
    os.chdir(ROOT)
    args.func(args)


if __name__ == '__main__':
    main()
