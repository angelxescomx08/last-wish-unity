"""Draws the enemies and leaves each one in <id>.sprite, a file of the user's editor (https://github.com/angelxescomx08/sprite-editor).

    python pack.py [id ...]        needs numpy and the editor's `sprite` command (PATH or SPRITE_CLI)

It overwrites the .sprite: once somebody has retouched one in the editor, do not pack it again; export.py is enough.
"""
import importlib, os, subprocess, sys
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
CLI = os.environ.get('SPRITE_CLI', 'sprite'); KEYS = 'abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789'
ALL = ['candle', 'hand', 'jellyfish', 'voodoo', 'snowman', 'grimoire', 'glassgolem', 'bombard']


def run(*a, script=None):
    p = subprocess.run([CLI, *a], input=script, text=True, capture_output=True)
    if p.returncode: raise SystemExit(p.stderr + p.stdout)
    return p.stdout.strip()


def pack(name):
    m = importlib.import_module(name); F = m.frames() if hasattr(m, 'frames') and name == 'candle' else __import__('kit').frames(m); path = os.path.join(HERE, name + '.sprite')
    row = [f for clip in F.values() for f in clip]; h, w = row[0][0].shape[:2]
    cols = sorted({tuple(int(v) for v in c) for a, b in row for g in (a, b) for c in np.unique(g[g[..., 3] > 0][:, :3], axis=0)}, key=lambda c: (sum(c), c)); key = {c: KEYS[i] for i, c in enumerate(cols)}
    if os.path.exists(path): os.remove(path)
    run('new', path, f'{w}x{h}'); run('do', path, '-m', 'paleta y cuadros', script='\n'.join([f'color {key[c]} #%02x%02x%02x' % c for c in cols] + ['layer name 1 figura', 'layer add luz', f'frame add {len(row) - 1}', 'at *', 'ms 83']) + '\n')
    k = 0
    for clip, fs in F.items():
        L = []
        for a, b in fs:
            k += 1
            for layer, g in (('figura', a), ('luz', b)):
                z = g[..., 3] > 0
                if not z.any(): continue
                ys, xs = np.where(z); x0, x1 = xs.min(), xs.max() + 1; L += [f'at {k} {layer}', f'grid {x0},{ys.min()}'] + [''.join(key[tuple(int(v) for v in g[y, x, :3])] if z[y, x] else '~' for x in range(x0, x1)) for y in range(ys.min(), ys.max() + 1)] + ['end']
        run('do', path, '-m', clip, script='\n'.join(L) + '\n')
    print(name, f'{w}x{h}', k, 'cuadros', len(cols), 'colores', {c: len(f) for c, f in F.items()})


if __name__ == '__main__':
    for n in sys.argv[1:] or ALL: pack(n)
