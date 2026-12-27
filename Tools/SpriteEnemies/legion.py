"""La Legión: the little soldiers of La Guerrera, that run out and strike for her (Fx/Legion.cs plays them).

    python legion.py pack              draws soldier.sprite and captain.sprite (needs numpy and the editor's `sprite`, see pack.py)
    python legion.py export [--check]  both .sprite -> Assets/Resources/Game/Heroes/legion_sheet.png and .json (needs numpy and Pillow)
    python legion.py preview FILE      every frame on one picture

One figure per frame, whole, with its own written pose, as every other one of this folder. They look to the right, like her. Both go on ONE small
sheet: a phone draws the whole crowd in one go. pack overwrites the .sprite: once somebody has retouched it in the editor, only export.
"""
import json, os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import kit; CANVAS = (92, 68, 40, 60); kit.canvas(*CANVAS)
from kit import *
STEEL = ramp('161428', '3a4060', '6c7898', 'a8b8cc', 'eef4f8'); CRIM = ramp('2c0a1a', '74142a', 'c02a32', 'f06448'); NAVY = ramp('0f1026', '222a52', '3c5088', '6c8cc0')
GOLD = ramp('3a2014', '8a5a28', 'd89c3a', 'fbdc78'); BOOT = ramp('150f1e', '3c2832', '6e4a3a', 'a07450'); MAIL = ramp('12122a', '2a3050', '4c5678', '7c8aa8'); BRASS = ramp('2c1626', '7a4a2a', 'c88a38', 'f2c45c', 'fff2c0'); AMBER = ramp('8a5a28', 'f0a83c', 'ffd870', 'fff0b0', 'fff8dc'); EYES = ramp('1c5a7a', '3cb8e0', '8ff1ff', 'e6feff', 'ffffff')
PALETTE = STEEL + BRASS + CRIM + NAVY + GOLD + BOOT + MAIL
#  feet, hips, chest, head; sword: hand and angle of the blade (0 right, up is negative); shield: middle and how much of its face is seen; plume: where its tip goes
BASE = dict(x=0, y=0, hip=(0, -9), ch=(.5, -15.5), head=(1.5, -24.), tilt=0., lF=[(2, -8), (3.6, -4.5), (3, -1)], lB=[(-2, -8), (-3, -4.5), (-3.6, -1)], hand=(7.5, -13), blade=-1.05, sh=(-3.5, -13.5), face=1., plume=(-9, -27), arc=None, puff=None, cape=(-5, 3), gone=None)


def figure(q=None, cap=False, **kw):
    p = {**BASE, **(q or {}), **kw}; f = Fig(); k = 1.24 if cap else 1.; ox, oy = CX + p['x'], GROUND - p['y']; at = lambda q: (ox + q[0] * k, min(GROUND - .5, oy + q[1] * k)); r = p['tilt']
    ch, hp, hd = at(p['ch']), at(p['hip']), at(p['head']); PLATE, EYE = (BRASS, EYES) if cap else (STEEL, AMBER)
    if p['puff']: x, n, R, z, s = p['puff']; dust(f, ox + x, GROUND - 1, n, R, z, s, up=.35)
    if cap:                                                    # a captain wears a cape
        v = p['cape']; q = [at((p['ch'][0] + a, p['ch'][1] + b)) for a, b in ((-1.5, -4.6), (2, -4.4), (-1, 3), (-3 + v[0] * .5, 6 + v[1] * .5), (v[0] + 1.6, v[1] + 8.6), (v[0] - 1.6, v[1] + 5.6), (v[0] * .55 - 4, v[1] * .5 - .5))]
        f.form([q[0], q[1], q[2], q[3], q[4] + (1,), q[5] + (1,), q[6]], CRIM, 4, -.12)
    # the far arm carries the shield when it is behind; the legs, far then near
    def leg(P, lo): A, B, C = [at(q) for q in P]; f.limb([A, B, C], (2.5 * k, 2.1 * k, 1.8 * k), MAIL, lo, n=16); f.limb([(C[0] - 1.2, C[1] - .4), (C[0] + 2.6 * k, C[1] - .1)], (1.9 * k, 1.5 * k), BOOT, lo + .1, n=10)
    leg(p['lB'], -.16); leg(p['lF'], .02)
    # tabard and breastplate
    f.form([(hp[0] - 4.6 * k, hp[1] - 1), (hp[0] + 4.4 * k, hp[1] - 1), (hp[0] + 5. * k, hp[1] + 4.4 * k) + (1,), (hp[0] + .4, hp[1] + 3.4 * k), (hp[0] - 5. * k, hp[1] + 4.2 * k) + (1,)], CRIM, 4, .02)
    f.form([(ch[0] - 5. * k, ch[1] - 2.6 * k), (ch[0], ch[1] - 4.6 * k), (ch[0] + 5. * k, ch[1] - 2.4 * k), (ch[0] + 4.6 * k, ch[1] + 3. * k), (hp[0] + 3.6 * k, hp[1]), (hp[0] - 3.8 * k, hp[1]), (ch[0] - 4.8 * k, ch[1] + 3. * k)], PLATE, 5, .0)
    f.stroke([(hp[0] - 4 * k, hp[1] - .4), (hp[0], hp[1] + .3), (hp[0] + 4 * k, hp[1] - .4)], GOLD[2], .7)
    # plume, behind the helmet: a crest that falls back
    c, s = math.cos(r), math.sin(r); Q = lambda a, b: (hd[0] + (a * c - b * s) * k, hd[1] + (a * s + b * c) * k); tip = at(p['plume'])
    f.limb([Q(3.6, -6.4), Q(-.6, -8.6), ((Q(-5, -6)[0] + tip[0]) / 2, (Q(-5, -7.5)[1] + tip[1]) / 2), tip], (1.3 * k, 2.2 * k, 2. * k, .9), CRIM, .06, n=26)
    # helmet: one dome, a band, and a dark slit where two eyes shine
    m = f.form([Q(-5.6, 1), Q(-5.4, -3.4), Q(-1.4, -6.6), Q(3, -6), Q(5.8, -2.6), Q(6, 1.6), Q(5, 4.8), Q(0, 5.6), Q(-4.6, 4.6)], PLATE, 6, .04)
    slit = poly([Q(.6, -1.7), Q(6.8, -1.7), Q(6.8, .9), Q(4.4, .9), Q(4.4, 5.2), Q(2.9, 5.2), Q(2.9, .9), Q(.6, .9)]) & m; f.flat(slit, INK); f.stroke([Q(-5.4, -2.7), Q(0, -3.1), Q(6, -2.7)], PLATE[1], .5, m)
    for e in (2., 5.1): x, y = Q(e, -.4); f.glow(np.where((np.abs(X - .5 - math.floor(x)) < .6) & (np.abs(Y - .5 - math.floor(y)) < .6), .62, 0), EYE)
    # near arm, sword and shield
    h = at(p['hand']); a = p['blade']; u = (math.cos(a), math.sin(a)); L = 13.5 * k
    def sword():
        B = (h[0] + u[0] * 1.5, h[1] + u[1] * 1.5); i, j = (X - B[0]) * u[0] + (Y - B[1]) * u[1], -(X - B[0]) * u[1] + (Y - B[1]) * u[0]; w = np.where(i < L - 2.6, 1.35 * k, 1.35 * k * np.clip((L - i) / 2.6, 0, 1)); b = (i > 0) & (i < L) & (np.abs(j) < w)
        f.part(b, STEEL, np.where(j * (1 if u[0] >= 0 else -1) < 0, .95, .62), 0); g = (np.abs(i - .4) < .9) & (np.abs(j) < 3. * k); f.part(g, GOLD, .7, 0)
    sword(); sx = ch[0] + 3.4 * k; f.limb([(sx, ch[1] - 2 * k), ((sx + h[0]) / 2 + .4, (ch[1] + h[1]) / 2 + .8), h], (2.1 * k, 1.8 * k, 1.7 * k), PLATE, -.02, n=16)
    z = at(p['sh']); w = max(.32, p['face'])
    m = f.form([(z[0] - 4.6 * k * w, z[1] - 4.8 * k) + (1,), (z[0], z[1] - 5.6 * k), (z[0] + 4.6 * k * w, z[1] - 4.8 * k) + (1,), (z[0] + 4.2 * k * w, z[1] + 1.6 * k), (z[0], z[1] + 6.4 * k) + (1,), (z[0] - 4.2 * k * w, z[1] + 1.6 * k)], GOLD, 2, .1); inn = m.copy(); inn[1:] &= m[:-1]; inn[:-1] &= m[1:]; inn[:, 1:] &= m[:, :-1]; inn[:, :-1] &= m[:, 1:]
    f.ink(inn, CRIM if cap else NAVY, relief(inn, 4) + .06, .3); f.flat(inn & ((np.abs(X - z[0]) < .6) & (np.abs(Y - z[1] + .4) < 3.6 * k) | (np.abs(Y - z[1] + 1.6 * k) < .6) & (np.abs(X - z[0]) < 2.4 * k * w)), GOLD[3])
    if p['gone']:                                              # he goes in a puff, as he came
        g, gx, gy = p['gone']; cx, cy = ox + gx * k, oy - gy * k; f.smoke([(cx + math.cos(j * 2.4) * (4 + 9 * g) * k, cy - 2 * g + math.sin(j * 2.4) * (6 + 5 * g) * k * (1 if j % 2 else .7), (7.6 - 5.6 * g) * k, 1.05) for j in range(8)], SMOKE, over=True, seed=3)
    if p['arc']: ax, ay, R, a0, a1, wd, kk = p['arc']; sweep(f, ox + ax * k, oy + ay * k, R * k, a0, a1, wd * k, kk, STEELARC)
    f.p = p; return f


# six passing frames of a run: the weight falls, passes and flies; the sword trails and the plume lags half a step behind
RUN = [dict(cape=(-11, -1), y=0, hip=(0, -8.4), ch=(2.4, -14.6), head=(4.6, -22.6), tilt=.12, lF=[(1.6, -8), (6.6, -6.4), (8.4, -1.6)], lB=[(-1.4, -8), (-5, -5), (-9.4, -5.4)], hand=(-6.4, -12.4), blade=2.75, sh=(7.4, -14), face=.72, plume=(-7.6, -26.6), puff=(-8, 3, 5, .55, 1)),
       dict(cape=(-11.5, -3), y=0, hip=(0, -7.6), ch=(2.6, -13.6), head=(4.9, -21.6), tilt=.15, lF=[(1.6, -7), (5, -4), (3.4, -1)], lB=[(-1.4, -7), (-4.6, -5.6), (-8, -7.6)], hand=(-7, -11), blade=2.86, sh=(7.6, -12.8), face=.7, plume=(-7.4, -23.6), puff=(-10, 3, 6, .4, 2)),
       dict(cape=(-12, -4), y=1.6, hip=(0, -9), ch=(2.5, -15), head=(4.7, -23.2), tilt=.1, lF=[(1.4, -8.6), (.4, -4.4), (-4, -1.4)], lB=[(-1.2, -8.6), (3.4, -7.6), (4.6, -4)], hand=(-6.6, -12.8), blade=2.68, sh=(7.5, -14.6), face=.72, plume=(-8.6, -22.8)),
       dict(cape=(-11, -1), y=0, hip=(0, -8.4), ch=(2.4, -14.6), head=(4.6, -22.6), tilt=.12, lB=[(-1.2, -8), (4.8, -6.8), (7.6, -1.6)], lF=[(1.4, -8), (-2.6, -4.8), (-7.6, -4.8)], hand=(-5.6, -13), blade=2.6, sh=(7.2, -13.8), face=.76, plume=(-7.8, -26.4), puff=(-8, 3, 5, .55, 3)),
       dict(cape=(-11.5, -3), y=0, hip=(0, -7.6), ch=(2.6, -13.6), head=(4.9, -21.6), tilt=.15, lB=[(-1.2, -7), (3.4, -4), (2, -1)], lF=[(1.4, -7), (-1.8, -5.2), (-6.4, -7)], hand=(-6.2, -11.6), blade=2.74, sh=(7.5, -12.8), face=.72, plume=(-7.4, -23.4), puff=(-10, 3, 6, .4, 4)),
       dict(cape=(-12, -4), y=1.6, hip=(0, -9), ch=(2.5, -15), head=(4.7, -23.2), tilt=.1, lB=[(-1.2, -8.6), (-1.4, -4.4), (-5.4, -1.6)], lF=[(1.4, -8.6), (5.6, -7.6), (6.4, -3.8)], hand=(-6.2, -13), blade=2.6, sh=(7.4, -14.6), face=.74, plume=(-8.6, -22.8))]
# he crouches, leaps with the sword behind his head and comes down with it; then he is gone as he came
HIT = [dict(cape=(-9, 1), y=0, hip=(-1, -6), ch=(1.4, -11.4), head=(4., -19), tilt=.2, lF=[(1, -5.6), (5.4, -4.4), (3.4, -1)], lB=[(-2.4, -5.6), (-5.6, -4), (-6.4, -1)], hand=(-7.4, -9), blade=2.9, sh=(7.4, -11), face=.8, plume=(-6, -25.6), puff=(-6, 4, 7, .8, 5)),
       dict(cape=(-9, 3), y=3, hip=(-1.4, -9.4), ch=(2., -15.8), head=(5.2, -23.8), tilt=.1, lF=[(0, -8.6), (-1.4, -4), (-5, -.4)], lB=[(-2.6, -8.6), (-6, -5), (-10.4, -2.4)], hand=(-5.6, -17.6), blade=-2.86, sh=(8, -17), face=.8, plume=(-7.6, -20.4), puff=(-9, 5, 9, .9, 6)),
       dict(cape=(-8, 4), y=5, hip=(-.6, -9), ch=(.8, -15.6), head=(2.8, -24.2), tilt=-.08, lF=[(1, -8.4), (5.8, -7.4), (4.6, -3)], lB=[(-2, -8.4), (-1, -4.6), (-5.6, -3)], hand=(-4.8, -23.4), blade=-2.44, sh=(7.8, -16.4), face=.86, plume=(-9.6, -22)),
       dict(cape=(-9, 2), y=6, hip=(0, -9.2), ch=(-.6, -16), head=(.4, -24.8), tilt=-.24, lF=[(1.6, -8.6), (6.6, -8), (6.4, -3.4)], lB=[(-1.4, -8.6), (.6, -4.8), (-3.8, -2.8)], hand=(-3.8, -29), blade=-2.2, sh=(7, -17.4), face=.92, plume=(-10.6, -23)),
       dict(cape=(-12, -7), y=4, hip=(-1.8, -8.6), ch=(2.4, -13.8), head=(7.2, -20.4), tilt=.5, lF=[(0, -7.8), (4, -5.6), (1.4, -2.2)], lB=[(-3, -8), (-7, -7.4), (-10, -10)], hand=(9.8, -11), blade=.5, sh=(-1.6, -12.6), face=.7, plume=(-4.4, -28.6), arc=(1, -15, 24, -2.5, .62, 9, 1.05)),
       dict(cape=(-11, -6), y=0, hip=(-1.6, -6.4), ch=(2.6, -11), head=(7.4, -17.4), tilt=.55, lF=[(0, -6), (5.6, -5), (6, -1)], lB=[(-3, -6), (-7, -3.6), (-9.4, -1)], hand=(9.4, -7), blade=.8, sh=(-1.8, -10.4), face=.7, plume=(-3.4, -24.6), arc=(1, -13, 24, -1.2, .95, 6, .6), puff=(3, 6, 11, .9, 7)),
       dict(cape=(-10, -1), y=0, hip=(-1.4, -6.8), ch=(1.8, -12), head=(5.8, -19), tilt=.34, lF=[(.4, -6.4), (5.2, -4.8), (5, -1)], lB=[(-2.8, -6.4), (-5.6, -3.8), (-7.2, -1)], hand=(9, -8.4), blade=.45, sh=(-2.4, -11.4), face=.8, plume=(-6, -21.4), puff=(3, 6, 14, .6, 8)),
       dict(cape=(-7, 2), hip=(-.6, -8.4), ch=(.8, -14.8), head=(2.6, -23), tilt=.08, lF=[(1.6, -7.6), (4, -4.4), (4, -1)], lB=[(-2.4, -7.6), (-4, -4.4), (-5, -1)], hand=(8.4, -12), blade=-.5, sh=(-3.2, -13), face=.95, plume=(-8.6, -23.6)),
       dict(hand=(6.4, -15.6), blade=-1.5, plume=(-9.4, -25.4), gone=(.25, 0, 12)),
       dict(gone=(.7, 0, 14))]
# a blow was for her: he steps in with the shield up, takes it, flies back and falls
FALL = [dict(hip=(0, -8), ch=(2, -14), head=(3.4, -22), tilt=.1, lF=[(2, -7.4), (5.4, -4.6), (5.4, -1)], lB=[(-2, -7.4), (-4.4, -4.2), (-6.4, -1)], hand=(-6, -11), blade=2.5, sh=(8.6, -16), face=1., plume=(-8, -24)),
        dict(hip=(-1, -6.6), ch=(0, -12), head=(.6, -19.6), tilt=.0, lF=[(1, -6), (5.6, -4.6), (5, -1)], lB=[(-3, -6), (-6.4, -3.6), (-8.6, -1)], hand=(-7.4, -9), blade=2.7, sh=(7.4, -15.6), face=1., plume=(-9, -27), arc=(14, -15, 9, -2.2, 2.2, 5, .9)),
        dict(x=-5, y=3, hip=(-1, -8), ch=(-4, -13), head=(-8, -19), tilt=-.55, lF=[(1, -7.6), (6, -8.6), (9.6, -5.6)], lB=[(-1, -7), (3.4, -4), (7.4, -1.8)], hand=(-11, -9), blade=2.2, sh=(5.4, -19.6), face=.8, plume=(-5, -30)),
        dict(x=-10, y=4, hip=(0, -5), ch=(-5, -8), head=(-12, -11.6), tilt=-1.05, lF=[(1, -5), (6.6, -7.6), (10.6, -9.4)], lB=[(1, -4), (6, -3.6), (10.6, -4.6)], hand=(-10, -3), blade=2.6, sh=(3, -15), face=.7, plume=(-15, -23)),
        dict(x=-13, hip=(0, -3), ch=(-6.4, -4.4), head=(-14.4, -5.6), tilt=-1.45, lF=[(1, -3.4), (5.6, -6), (9.4, -2)], lB=[(1, -2.6), (6, -2.2), (11, -1.4)], hand=(-8.4, -1.4), blade=3.0, sh=(1, -7.4), face=.9, plume=(-21, -10.4), puff=(-6, 7, 14, .95, 3)),
        dict(x=-13, hip=(0, -2.6), ch=(-6.4, -3.6), head=(-14.6, -4.8), tilt=-1.52, lF=[(1, -3), (5.6, -4.8), (9.6, -1.4)], lB=[(1, -2.4), (6, -2), (11, -1.2)], hand=(-8.4, -1.4), blade=3.1, sh=(.6, -5.8), face=1., plume=(-21, -5), puff=(-6, 7, 17, .6, 4)),
        dict(), dict(), dict()]
for i, g in ((6, .0), (7, .3), (8, .75)): FALL[i] = {**{k: v for k, v in FALL[5].items() if k != 'puff'}, **(dict(gone=(g, -2, 5)) if g else {})}


def clip(poses, cap=False): return (lambda i: figure(poses[i], cap)), len(poses)


CAST = dict(soldier=dict(run=clip(RUN), attack=clip(HIT), fall=clip(FALL)), captain=dict(run=clip(RUN, True), attack=clip(HIT, True)))
STRIKE = 4                                                     # the frame of `attack` whose blow lands


def drawn():
    out = {}
    for who, clips in CAST.items():
        out[who] = {}
        for name, (fn, n) in clips.items():
            row = []
            for i in range(n):
                f = fn(i); fig, light = finish(f, palette=PALETTE); g = (f.p['gone'] or (0,))[0]
                if g > .5: fig[~f.over] = 0; light[:] = 0     # only the puff is left
                row.append((fig, light))
            out[who][name] = row
    return out


def pack():
    """Leaves each one in his .sprite, both on paper of the same size."""
    import pack as P
    D = drawn(); z = np.zeros((H, W), bool)
    for clips in D.values():
        for row in clips.values():
            for a, b in row: z |= (a[..., 3] > 0) | (b[..., 3] > 0)
    ys, xs = np.where(z.any(1))[0], np.where(z.any(0))[0]; x0, x1, y0, y1 = xs[0] - 1, xs[-1] + 2, ys[0] - 1, ys[-1] + 2; x1 += (x1 - x0) % 2; y1 += (y1 - y0) % 2
    spec = dict(anchor=[int(CX - x0), int(GROUND - y0)], strike=STRIKE, clips={w: {c: len(r) for c, r in clips.items()} for w, clips in D.items()})
    json.dump(spec, open(os.path.join(HERE, 'legion.json'), 'w', encoding='utf-8', newline='\n'), indent=1)
    for who, clips in D.items():
        row = [(a[y0:y1, x0:x1], b[y0:y1, x0:x1]) for r in clips.values() for a, b in r]; path = os.path.join(HERE, who + '.sprite')
        cols = sorted({tuple(int(v) for v in c) for f in row for g in f for c in np.unique(g[g[..., 3] > 0][:, :3], axis=0)}, key=lambda c: (sum(c), c)); key = {c: P.KEYS[i] for i, c in enumerate(cols)}
        if os.path.exists(path): os.remove(path)
        P.run('new', path, f'{x1 - x0}x{y1 - y0}'); L = [f'color {key[c]} #%02x%02x%02x' % c for c in cols] + ['layer name 1 figura', 'layer add luz', f'frame add {len(row) - 1}', 'at *', 'ms 83']
        for k, f in enumerate(row, 1):
            for layer, g in zip(('figura', 'luz'), f):
                m = g[..., 3] > 0
                if not m.any(): continue
                ys, xs = np.where(m); L += [f'at {k} {layer}', f'grid {xs.min()},{ys.min()}'] + [''.join(key[tuple(int(v) for v in g[y, x, :3])] if m[y, x] else '~' for x in range(xs.min(), xs.max() + 1)) for y in range(ys.min(), ys.max() + 1)] + ['end']
        P.run('do', path, '-m', who, script='\n'.join(L) + '\n'); print(who, f'{x1 - x0}x{y1 - y0}', len(row), 'cuadros', len(cols), 'colores')


def export(check=False):
    """One sheet for both: a row per clip."""
    import io, export as E
    from PIL import Image
    spec = json.load(open(os.path.join(HERE, 'legion.json'), encoding='utf-8')); rows = []; anim = {}
    for who, clips in spec['clips'].items():
        F = E.read(os.path.join(HERE, who + '.sprite')); k = 0
        if sum(clips.values()) != len(F): raise SystemExit(f'{who}: {len(F)} frames, the clips add up to {sum(clips.values())}')
        for name, n in clips.items(): anim[f'{who}_{name}'] = dict(row=len(rows), frames=n, durations_ms=[round((i + 1) * 1000 / 12) - round(i * 1000 / 12) for i in range(n)], loop=name == 'run'); rows.append([lay(*f) for f in F[k:k + n]]); k += n
    h, w = rows[0][0].shape[:2]; sheet = np.zeros((h * len(rows), w * max(map(len, rows)), 4), np.uint8)
    for r, row in enumerate(rows):
        for i, cell in enumerate(row): sheet[r * h:(r + 1) * h, i * w:(i + 1) * w] = cell
    meta = dict(cell_w=w, cell_h=h, anchor=spec['anchor'], scale=2, sheet='legion_sheet.png', strike=spec['strike'], animations=anim, style='docs/art-style.md', generator='Tools/SpriteEnemies/legion.py (soldier.sprite, captain.sprite)')
    o = io.BytesIO(); Image.fromarray(sheet).save(o, 'PNG'); out = os.path.join(HERE, '..', '..', 'Assets', 'Resources', 'Game', 'Heroes'); bad = 0
    for file, data, like in (('legion_sheet.png', o.getvalue(), 'warrior_new_96.png'), ('legion_sheet.json', (json.dumps(meta, indent=1) + '\n').encode(), 'warrior.json')):
        path = os.path.join(out, file)
        if check: same = os.path.exists(path) and (np.array_equal(np.asarray(Image.open(path)), sheet) if file.endswith('png') else open(path, 'rb').read() == data); bad += not same; print('ok ' if same else 'DIFFERENT ', file); continue
        open(path, 'wb').write(data); E.meta(path, os.path.join(out, like)); print(file, sheet.shape[1::-1] if file.endswith('png') else '')
    raise SystemExit(1 if bad else 0)


if __name__ == '__main__':
    what = sys.argv[1] if len(sys.argv) > 1 else ''
    if what == 'preview': preview([f for who in drawn().values() for row in who.values() for f in row + [(np.zeros((H, W, 4), np.uint8),) * 2] * (-len(row) % 10)], sys.argv[2], 4, 10)
    elif what == 'pack': pack()
    elif what == 'export': export('--check' in sys.argv)
    else: raise SystemExit(__doc__)
