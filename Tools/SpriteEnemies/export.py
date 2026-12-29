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



def indexed(sheet):
    """The sheet in a palette of its own: the same picture, a third lighter."""
    flat = sheet.reshape(-1, 4); solid = flat[:, 3] > 0; col, inv = np.unique(flat[solid][:, :3], axis=0, return_inverse=True); o = io.BytesIO(); ix = np.zeros(len(flat), np.uint8); ix[solid] = inv.reshape(-1) + 1
    im = Image.fromarray(ix.reshape(sheet.shape[:2]), 'P'); im.putpalette([0, 0, 0] + col.reshape(-1).tolist()); im.save(o, 'PNG', transparency=0, compress_level=9); return o.getvalue()


def compact(name, spec):
    """The ones of roster.json, hundreds of them: every clip one after the other, ten cells to a row (fewer if the sheet would pass the 4096 px a phone can hold) and none empty; the halo at half the size (it is a blur); and where their light comes from, measured on the drawing."""
    F = read(os.path.join(HERE, name + '.sprite')); h, w = F[0][0].shape[:2]; clips = spec['clips']; ten = min(10, 4096 // w); rows = -(-len(F) // ten); anchor = spec['anchor']
    if sum(clips.values()) != len(F): raise SystemExit(f'{name}: {len(F)} frames, the clips add up to {sum(clips.values())}')
    sheet = np.zeros((h * rows, w * ten, 4), np.uint8); light = np.zeros((h // 2 * rows, w // 2 * ten, 3), np.uint8); k = 0; anim = {}
    for clip, n in clips.items():
        anim[clip] = dict(first=k, frames=n, durations_ms=[round((i + 1) * 1000 / 12) - round(i * 1000 / 12) for i in range(n)], loop=clip in ('idle', 'under'))
        for i in range(n):
            a, b = F[k]; y, x = divmod(k, ten); k += 1; cell = a.copy(); on = b[..., 3] > 0; cell[on] = b[on]; sheet[y * h:(y + 1) * h, x * w:(x + 1) * w] = cell
            g = halo(b)[..., :3].astype(np.uint16); light[y * h // 2:(y + 1) * h // 2, x * w // 2:(x + 1) * w // 2] = ((g[::2, ::2] + g[1::2, ::2] + g[::2, 1::2] + g[1::2, 1::2] + 2) // 4).astype(np.uint8)
    on = [(a[..., 3] > 0) | (b[..., 3] > 0) for a, b in F]; solid = lambda r: np.where(r >= 5)[0]; ys, xs = solid(on[0].sum(1)), solid(on[0].sum(0)); fy, fx = np.where(on[0]); top = int(ys.min()); tall = anchor[1] - top; P = lambda x, y: [int(round((x - anchor[0]) * SCALE)), int(round((y - anchor[1]) * SCALE))]
    e = F[0][1][..., 3] > 0; e[int(top + tall * .62):] = False; ey, ex = np.where(e); eyes = P(ex.mean(), ey.mean()) if len(ex) > 3 else P(fx[fy < top + tall * .3].mean(), top + tall * .2); g = next(z for z in (F[anim['attack']['first'] + k][0][..., 3] > 0 for k in (4, 5, 6, 3, 0)) if z.any()); gy, gx = np.where(g); claw = P(gx.min() + 4, gy[gx < gx.min() + 8].mean()); low = fx[fy > fy.max() - tall * .18]
    d = dict(cell_w=w, cell_h=h, columns=ten, anchor=anchor, scale=SCALE, sheet=f'{name}_sheet.png', halo=dict(sheet=f'{name}_halo.png', gain=HALO_GAIN, shrink=2), animations=anim, events={c: dict(strikes=s) for c, s in spec['strikes'].items()}, moves=spec['moves'], sounds=spec['sounds'])
    d.update({q: spec[q] for q in ('terminal', 'boss', 'elite') if q in spec})
    d.update(top_native=max(0, min(int(np.where(m.sum(1) >= 5)[0].min()) for m in on[:clips['idle']])), idle_bbox_native=[int(xs.min()), top, int(xs.max()) + 1, int(ys.max()) + 1],
             fx=dict(light=spec['light'], bits=spec['bits'], chest=P(fx.mean() - (fx.max() - fx.min()) * .05, top + tall * .48), eyes=eyes, body=P(fx.mean(), top + tall * .55), claw=claw, shadow=int(max(54, min(220, (low.max() - low.min()) * SCALE * 1.05))), heavy=int('boss' in spec)), generator=f'Tools/SpriteEnemies/export.py ({name}.sprite)')
    o = io.BytesIO(); Image.fromarray(light).save(o, 'PNG', compress_level=9)
    return {f'{name}_sheet.png': indexed(sheet), f'{name}_halo.png': o.getvalue(), f'{name}_sheet.json': (json.dumps(d, ensure_ascii=False, separators=(',', ':')) + '\n').encode()}


def meta(path, like):
    """A .meta like the one of an older enemy, with a guid of its own."""
    if os.path.exists(path + '.meta'): return
    guid = hashlib.md5(('sprite-enemies/' + os.path.basename(path)).encode()).hexdigest(); L = open(like + '.meta', encoding='utf-8').read().split('\n'); L[1] = 'guid: ' + guid; open(path + '.meta', 'w', encoding='utf-8', newline='\n').write('\n'.join(L))


def main():
    args = [a for a in sys.argv[1:] if not a.startswith('--')]; specs = json.load(open(os.path.join(HERE, 'enemies.json'), encoding='utf-8')); bad = 0
    for name in args or specs:
        for file, data in (compact if 'light' in specs[name] else build)(name, specs[name]).items():
            path = os.path.join(OUT, file)
            if '--check' in sys.argv:
                same = os.path.exists(path) and (np.array_equal(np.asarray(Image.open(path).convert('RGBA')), np.asarray(Image.open(io.BytesIO(data)).convert('RGBA'))) if file.endswith('png') else open(path, 'rb').read() == data); bad += not same; print('ok ' if same else 'DIFFERENT ', file); continue
            open(path, 'wb').write(data); meta(path, os.path.join(OUT, 'salamander_sheet.' + file.rsplit('.', 1)[1]))
        print(name)
    sys.exit(1 if bad else 0)


if __name__ == '__main__': main()
