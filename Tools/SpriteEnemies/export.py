"""Builds the game sheets of the enemies drawn in the user's sprite editor, from their .sprite files.

    python export.py [id ...] [--check]        needs numpy and Pillow

<id>.sprite (layer 1 the figure, layer 2 "luz": what shines) + enemies.json (clips in order, strikes, moves, anchor)
   -> Assets/Resources/Game/Enemies/<id>_sheet.png, <id>_halo.png, <id>_sheet.json (and their .meta the first time)
"""
import base64, hashlib, io, json, os, sys, zlib
import numpy as np
from PIL import Image, ImageFilter
HERE = os.path.dirname(os.path.abspath(__file__)); OUT = os.path.join(HERE, '..', '..', 'Assets', 'Resources', 'Game', 'Enemies'); COLUMNS, SCALE, HALO_GAIN = 24, 2, .55


def read(path):
    """[(figure, light)] as RGBA arrays, one per frame."""
    p = json.load(open(path, encoding='utf-8')); w, h = p['width'], p['height']; pal = np.array([[0, 0, 0, 0]] + [c['rgba'] for c in p['palette']], np.uint8)
    names = [l['name'] for l in p['layers']]; light = [i for i, n in enumerate(names) if n.lower().startswith('luz')]; out = []
    for f in p['frames']:
        lay = [np.zeros((h, w, 4), np.uint8), np.zeros((h, w, 4), np.uint8)]
        for i, cel in enumerate(f['cels']):
            if not p['layers'][i]['visible']: continue
            px = pal[np.frombuffer(zlib.decompress(base64.b64decode(cel)), np.uint8).reshape(h, w)]; m = px[..., 3] > 0; lay[1 if i in light else 0][m] = px[m]
        out.append(tuple(lay))
    return out


def halo(light):
    """The bright colours of the light layer, blurred near and far (added over the sprite, the game has no bloom)."""
    c = light[..., :3].astype(np.float32) / 255; top = c.max(-1, keepdims=True); e = c * np.clip((top - .2) / .65, 0, 1) * (light[..., 3:] > 0) * .6
    im = Image.fromarray((e * 255).astype(np.uint8)); near = np.asarray(im.filter(ImageFilter.GaussianBlur(1.4)), np.float32); far = np.asarray(im.filter(ImageFilter.GaussianBlur(4.)), np.float32)
    v = np.clip(near * .8 + far * .9, 0, 255); return np.concatenate([(v + .5).astype(np.uint8), np.full(v.shape[:2] + (1,), 255, np.uint8)], 2)


def build(name, spec):
    F = read(os.path.join(HERE, name + '.sprite')); h, w = F[0][0].shape[:2]; clips = spec['clips']
    if sum(clips.values()) != len(F): raise SystemExit(f'{name}: {len(F)} frames, the clips add up to {sum(clips.values())}')
    sheet = np.zeros((h * len(clips), w * COLUMNS, 4), np.uint8); light = np.zeros_like(sheet); k = 0; anim = {}
    for row, (clip, n) in enumerate(clips.items()):
        ms = [round((i + 1) * 1000 / 12) - round(i * 1000 / 12) for i in range(n)]; anim[clip] = dict(row=row, frames=n, durations_ms=ms, loop=clip in ('idle', 'under'))
        for i in range(n):
            a, b = F[k]; k += 1; cell = a.copy(); m = b[..., 3] > 0; cell[m] = b[m]; sheet[row * h:(row + 1) * h, i * w:(i + 1) * w] = cell; light[row * h:(row + 1) * h, i * w:(i + 1) * w] = halo(b)
    solid = lambda rows: np.where(rows >= 5)[0]                                             # a snowflake, a spark or the thread of a puppet is not its head
    idle = sheet[:h, :w, 3] > 0; ys, xs = solid(idle.sum(1)), solid(idle.sum(0)); box = [int(xs.min()), int(ys.min()), int(xs.max()) + 1, int(ys.max()) + 1]
    tops = [solid((sheet[:h, i * w:(i + 1) * w, 3] > 0).sum(1)).min() for i in range(clips['idle'])]
    d = dict(cell_w=w, cell_h=h, columns=COLUMNS, anchor=spec['anchor'], scale=SCALE, sheet=f'{name}_sheet.png', halo=dict(sheet=f'{name}_halo.png', gain=HALO_GAIN), animations=anim,
             events={c: dict(strikes=s) for c, s in spec['strikes'].items()}, moves=spec['moves'])
    d.update({k: spec[k] for k in ('terminal', 'boss', 'elite') if k in spec})
    d.update(top_native=int(min(tops)), idle_bbox_native=box, style='docs/art-style.md', generator=f'Tools/SpriteEnemies/export.py ({name}.sprite)')
    def png(a): o = io.BytesIO(); Image.fromarray(a).save(o, 'PNG'); return o.getvalue()
    return {f'{name}_sheet.png': png(sheet), f'{name}_halo.png': png(light), f'{name}_sheet.json': (json.dumps(d, indent=1, ensure_ascii=False) + '\n').encode('utf-8')}


def meta(path, like):
    """A .meta like the one of an older enemy, with a guid of its own."""
    if os.path.exists(path + '.meta'): return
    guid = hashlib.md5(('sprite-enemies/' + os.path.basename(path)).encode()).hexdigest(); L = open(like + '.meta', encoding='utf-8').read().split('\n'); L[1] = 'guid: ' + guid; open(path + '.meta', 'w', encoding='utf-8', newline='\n').write('\n'.join(L))


def main():
    args = [a for a in sys.argv[1:] if not a.startswith('--')]; specs = json.load(open(os.path.join(HERE, 'enemies.json'), encoding='utf-8')); bad = 0
    for name in args or specs:
        for file, data in build(name, specs[name]).items():
            path = os.path.join(OUT, file)
            if '--check' in sys.argv:
                same = os.path.exists(path) and (np.array_equal(np.asarray(Image.open(path)), np.asarray(Image.open(io.BytesIO(data)))) if file.endswith('png') else open(path, 'rb').read() == data); bad += not same; print('ok ' if same else 'DIFFERENT ', file); continue
            open(path, 'wb').write(data); meta(path, os.path.join(OUT, 'salamander_sheet.' + file.rsplit('.', 1)[1]))
        print(name)
    sys.exit(1 if bad else 0)


if __name__ == '__main__': main()
