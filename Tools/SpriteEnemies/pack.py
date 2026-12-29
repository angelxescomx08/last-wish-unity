"""Draws the enemies and leaves each one in <id>.sprite, a file of the user's editor (https://github.com/angelxescomx08/sprite-editor).

    python pack.py [id ...]        needs numpy and the editor's `sprite` command (PATH or SPRITE_CLI)

It overwrites the .sprite: once somebody has retouched one in the editor, do not pack it again; export.py is enough.
"""
import json, os, subprocess, sys, tempfile
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
CLI = os.environ.get('SPRITE_CLI', 'sprite'); KEYS = 'abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789'
ALL = ['candle', 'hand', 'jellyfish', 'voodoo', 'snowman', 'grimoire', 'glassgolem', 'bombard',
       'scarecrow', 'totem', 'cat', 'plaguedoctor', 'oak', 'ferryman', 'anglerfish', 'siren', 'tombturtle', 'kraken',
       'walrus', 'hourglass', 'frostowl', 'bonemammoth', 'oldwinter', 'demondie', 'djinn', 'ironcentipede', 'hellengine', 'bronzebull',
       'mannequin', 'abyssswarm', 'gelcube', 'fallenstar', 'taxdemon', 'gorgon', 'obelisk', 'reaper', 'moon', 'oldgod',
       'flytrap', 'slotmachine', 'chestcrab', 'cardjack', 'ettin', 'jackbox', 'guillotine', 'sphinx', 'heart', 'inkdouble']

ROSTER = {e['id']: e for e in json.load(open(os.path.join(HERE, 'roster.json'), encoding='utf-8'))['enemies']}       # who is still to come, with their rules; one enters the game when it has its own <id>.py and its .sprite
ALL += [n for n in ROSTER if os.path.exists(os.path.join(HERE, n + '.py'))]


def moves(e):
    """Which clip each move plays: a blow, a big blow (elites and bosses) or magic."""
    clip = lambda code, big=False: 'cast' if not any(w[0] == 'a' and w[1:].isdigit() for w in code.split()) else 'heavy' if e['size'] != 'n' and (big or int(next(w for w in code.split() if w[0] == 'a' and w[1:].isdigit())[1:]) >= 15 and ' x' not in ' ' + code) else 'attack'
    out = {f"{e['id']}_{chr(97 + j)}": clip(m.split('|')[2]) for j, m in enumerate(e['moves'])}
    if e.get('big'):                                                          # the roster says which moves the big drawing tells (else: a single blow of 15 or more)
        for q in out: out[q] = out[q] if out[q] == 'cast' else 'heavy' if q[-1] in e['big'] else 'attack'
    if e.get('final'): out[e['id'] + '_final'] = clip(e['final'].split('|')[2], True)
    if 'Slumber:' in e['start']: out[e['id'] + '_sleep'] = 'cast'
    if 'Flight:' in e['start']: out[e['id'] + '_fly'] = 'cast' if e['size'] == 'n' else 'attack'
    return out


def spec(name, m):
    """What enemies.json says of a new one: its moves, whose voice it borrows and the colours of its light and of its splinters."""
    e = ROSTER.get(name)
    if not e: return {}
    flat = lambda r: [int(v) for c in r for v in c[:3]]; d = dict(moves=moves(e), sounds=dict(attack=m.VOICE + '_attack', death=m.VOICE + '_death'), light=flat(list(m.LIGHT)[::-1][:4]), bits=flat([m.BITS[-1], m.BITS[len(m.BITS) // 2 + 1], m.BITS[len(m.BITS) // 2], m.BITS[1]]))
    if e['size'] != 'n': d['boss'] = True; d['sounds']['heavy'] = m.HEAVY_VOICE
    if e['size'] == 'e': d['elite'] = True
    return d


def run(*a, script=None):
    p = subprocess.run([CLI, *a], input=script, text=True, capture_output=True)
    if p.returncode: raise SystemExit(p.stderr + p.stdout)
    return p.stdout.strip()


def trim(name, F, m):
    """The smallest sheet that holds every frame, and where the floor is in it (enemies.json)."""
    z = np.zeros(m.CANVAS[1::-1], bool)
    for fs in F.values():
        for a, b in fs: z |= (a[..., 3] > 0) | (b[..., 3] > 0)
    ys, xs = np.where(z.any(1))[0], np.where(z.any(0))[0]; x0, x1, y0, y1 = max(0, xs[0] - 1), xs[-1] + 2, max(0, ys[0] - 1), ys[-1] + 2; x1 += (x1 - x0) % 2; y1 += (y1 - y0) % 2
    out = {}
    for c, fs in F.items():
        out[c] = []
        for a, b in fs:
            p = [np.zeros((y1 - y0, x1 - x0, 4), np.uint8) for _ in (a, b)]
            for q, g in zip(p, (a, b)): g = g[y0:y1, x0:x1]; q[:g.shape[0], :g.shape[1]] = g; q[0] = q[-1] = 0; q[:, 0] = q[:, -1] = 0
            out[c].append(tuple(p))
    path = os.path.join(HERE, 'enemies.json'); lock = os.path.join(tempfile.gettempdir(), 'last-wish-enemies.lock')          # several can be packed at the same time
    import fcntl
    with open(lock, 'w') as l:
        fcntl.flock(l, fcntl.LOCK_EX); specs = json.load(open(path, encoding='utf-8')); old = specs.get(name, {}); specs[name] = {**old, 'anchor': [int(m.CANVAS[2] - x0), int(m.CANVAS[3] - y0)], 'clips': {c: len(f) for c, f in F.items()}, 'strikes': m.STRIKES, 'moves': old.get('moves', {}), **spec(name, m)}
        open(path, 'w', encoding='utf-8', newline='\n').write('{\n' + ',\n'.join(f' {json.dumps(n)}: {json.dumps(specs[n], ensure_ascii=False)}' for n in ALL if n in specs) + '\n}\n')
    return out


def pack(name):
    import kit
    m = kit.load(name); F = m.frames() if name == 'candle' else kit.frames(m); path = os.path.join(HERE, name + '.sprite')
    if hasattr(m, 'CANVAS'): F = trim(name, F, m)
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
