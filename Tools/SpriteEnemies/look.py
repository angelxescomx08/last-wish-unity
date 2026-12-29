"""To look at an enemy while it is being drawn (nothing here reaches the game).

    python look.py sheet <id> [clip ...] [-z 2]      every frame, one row or more per clip        -> /tmp/look/<id>.png
    python look.py zoom <z> <id>[:clip:frame] ...    a few frames, big, side by side (old ones too: cat, walrus…) -> /tmp/look/zoom[-name].png  (-o name)
    python look.py check <id> ...                    what an enemy has to fulfil before it is packed
    python look.py card <id> ...                     what the roster says of it
"""
import json, os, sys, time
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE); OUT = '/tmp/look'; os.makedirs(OUT, exist_ok=True)
import numpy as np
import kit
from PIL import Image
BACK = (38, 34, 58, 255)


def frame(n, c, i): m = kit.load(n); kit.canvas(*m.CANVAS); return kit.rendered(m, c, i)


def one(a): return kit.lay(*frame(*a))


def sheet(n, clips, z):
    m = kit.load(n); J = [(n, c, i) for c in clips or m.CLIPS for i in (range(0, m.CLIPS[c][1], 4) if c == 'idle' and not clips else range(m.CLIPS[c][1]))]; F = [one(j) for j in J]
    al = np.any([f[..., 3] > 0 for f in F], 0); ys, xs = np.where(al.any(1))[0], np.where(al.any(0))[0]; x0, x1, y0, y1 = xs[0], xs[-1] + 1, ys[0], ys[-1] + 1; w, h = x1 - x0 + 6, y1 - y0 + 6; per = max(3, min(9, 1560 // (w * z))); rows = []
    for c in dict.fromkeys(j[1] for j in J): r = [F[k] for k, j in enumerate(J) if j[1] == c]; rows += [r[k:k + per] for k in range(0, len(r), per)]
    S = Image.new('RGBA', (max(map(len, rows)) * w, len(rows) * h), BACK)
    for r, row in enumerate(rows):
        for c, f in enumerate(row): S.alpha_composite(Image.fromarray(f[y0:y1, x0:x1]), (c * w + 3, r * h + 3))
    S = S.resize((S.width * z, S.height * z), 0).convert('RGB'); S.save(f'{OUT}/{n}.png'); print(f'{OUT}/{n}.png', S.size)


def zoom(z, names, out):
    L = []
    for a in names:
        n, c, i = (a.split(':') + ['idle', '0'])[:3] if ':' in a else (a, 'idle', '0'); im = Image.fromarray(one((n, c, int(i)))); im = im.crop(im.getbbox()); L.append(im.resize((im.width * z, im.height * z), 0))
    W = max(1500, max(i.width for i in L) + 20); rows, x = [[]], 10
    for i in L:
        if x + i.width + 20 > W and rows[-1]: rows.append([]); x = 10
        rows[-1].append((x, i)); x += i.width + 24
    S = Image.new('RGBA', (W, sum(max(i.height for _, i in r) + 20 for r in rows)), BACK); y = 0
    for r in rows:
        h = max(i.height for _, i in r)
        for x, i in r: S.alpha_composite(i, (x, y + 10 + h - i.height))
        y += h + 20
    S.convert('RGB').save(f'{OUT}/{out}.png'); print(f'{OUT}/{out}.png', S.size)


def check(n):
    bad = []; m = kit.load(n); e = next(x for x in json.load(open(os.path.join(HERE, 'roster.json'), encoding='utf-8'))['enemies'] if x['id'] == n); big = e['size'] != 'n'; want = dict(idle=24, cast=12, hurt=7, death=17)
    if set(m.CLIPS) != {'idle', 'attack', 'cast', 'hurt', 'death'} | ({'heavy'} if big else set()): bad.append(f'clips {list(m.CLIPS)}')
    bad += [f'{c} has {m.CLIPS[c][1]} frames, not {k}' for c, k in want.items() if c in m.CLIPS and m.CLIPS[c][1] != k]
    for c in ('attack',) + (('heavy',) if big else ()):
        if c in m.CLIPS and not (10 <= m.CLIPS[c][1] <= 16 and m.STRIKES.get(c) and max(m.STRIKES[c]) < m.CLIPS[c][1]): bad.append(f'{c}: 10 to 16 frames and its strikes')
    if len(m.LIGHT) < 4 or len(m.BITS) < 4: bad.append('LIGHT and BITS need four colours')
    V = os.path.join(HERE, '..', '..', 'Assets', 'Resources', 'Game', 'Audio', 'Enemies')
    for v in (m.VOICE + '_attack_0', m.VOICE + '_attack_1', m.VOICE + '_death_0') + ((m.HEAVY_VOICE + '_0', m.HEAVY_VOICE + '_1') if big else ()):      # what strikes has two takes
        if not os.path.exists(os.path.join(V, v + '.wav')): bad.append('no such voice ' + v)
    F = {c: [frame(n, c, i) for i in range(k)] for c, (_, k) in m.CLIPS.items()}; z = np.zeros(m.CANVAS[1::-1], bool); col = set(); same = lambda p, q: all(np.array_equal(x, y) for x, y in zip(p, q))
    for fs in F.values():
        for g in (g for p in fs for g in p): z |= g[..., 3] > 0; col |= {tuple(c) for c in np.unique(g[g[..., 3] > 0][:, :3], axis=0)}
    for side, k in (('left', z[:, 1].sum()), ('right', z[:, -2].sum()), ('top', z[1].sum())):
        if k: bad.append(f'cut by the paper on the {side}: a bigger CANVAS')
    if len(col) > 61: bad.append(f'{len(col)} colours, at most 61')
    for c in ('attack', 'cast') + (('heavy',) if big else ()):
        if c in F and not same(F[c][0], F['idle'][0]): bad.append(f'{c} does not begin in idle 0')
    if not same(F['hurt'][-1], F['idle'][0]): bad.append('hurt does not end in idle 0')
    if (F['death'][-1][0][..., 3] > 0).any(): bad.append('death does not end empty')
    if same(F['idle'][0], F['idle'][6]): bad.append('idle does not move')
    ys, xs = np.where((F['idle'][0][0][..., 3] > 0) | (F['idle'][0][1][..., 3] > 0)); print('OK ' if not bad else 'BAD', n, f'{xs.max() - xs.min() + 1}x{m.CANVAS[3] - ys.min()} px standing, {len(col)} colours', *bad, sep=' | ')
    return not bad


if __name__ == '__main__':
    a = sys.argv[1:]; z = 1; out = 'zoom'
    if '-z' in a: j = a.index('-z'); z = int(a[j + 1]); del a[j:j + 2]
    if '-o' in a: j = a.index('-o'); out = a[j + 1]; del a[j:j + 2]
    if a[0] == 'sheet': sheet(a[1], a[2:], z)
    elif a[0] == 'zoom': zoom(int(a[1]), a[2:], out)
    elif a[0] == 'check': sys.exit(not all([check(n) for n in a[1:]]))
    elif a[0] == 'card':
        for x in json.load(open(os.path.join(HERE, 'roster.json'), encoding='utf-8'))['enemies']:
            if x['id'] in a[1:]: print(json.dumps(x, ensure_ascii=False, indent=1))
