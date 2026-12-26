"""Tótem de Tres Caras: one laughs, one bites, one mourns. Knock one off and there is one less to hurt you."""
import kit; CANVAS = kit.SMALL; kit.canvas(*CANVAS)
from kit import *
WOOD = ramp('24141a', '4a2a28', '7d4a34', 'b17645', 'dba766'); RED = ramp('3f0d1e', '86202d', 'cc443b', 'f28a5c'); TEAL = ramp('0d2b36', '1b5a60', '39978c', '8fd9b4'); OCHRE = ramp('5a2f14', 'a6641f', 'e6a634', 'ffe07a'); BONE = ramp('6b5660', 'b7a48c', 'efe2bd', 'fffdf0'); MOSS = ramp('142a1c', '2b5430', '5b8b3c', 'a3c65a')
PALETTE = WOOD + RED + TEAL + OCHRE + BONE + MOSS
#  each head: x, y (its middle), turn, how open its mouth, its eyes
BASE = dict(x=0, a=(0, -13, 0., .25, 1.), b=(0, -38, 0., .4, 1.), c=(0, -63, 0., .3, 1.), wing=.0, feather=0., dirt=(), glow=1., gonec=(), rings=0.)
def head(f, x, y, r, mo, ey, kind, glow, wing=0., fe=0.):
    c, s = math.cos(r), math.sin(r); R = lambda a, b: (x + a * c - b * s, y + a * s + b * c); U = (X - x) * c + (Y - y) * s; V = -(X - x) * s + (Y - y) * c; w = (16.5, 15.5, 14)[kind]; pal = (TEAL, RED, OCHRE)[kind]; grain = .10 * (np.sin(U * 1.5 + 2 * np.sin(V * .22 + kind)) > .55)
    if kind == 2:                                              # the top one still has its wings
        for sd in (1, -1):
            for k in range(4): a = -.25 - .30 * k - wing * .5; L = 21 - k * 3; q = R(sd * 11, 1 - k * 2.4); e = (math.cos(a) * sd, math.sin(a)); d = (e[0] * c - e[1] * s, e[0] * s + e[1] * c); n = (-d[1] * 2.6, d[0] * 2.6); f.slab([(q[0] + n[0], q[1] + n[1]), (q[0] + d[0] * L * .8 + n[0], q[1] + d[1] * L * .8 + n[1]), (q[0] + d[0] * L, q[1] + d[1] * L), (q[0] + d[0] * L * .8 - n[0], q[1] + d[1] * L * .8 - n[1]), (q[0] - n[0], q[1] - n[1])], (RED, OCHRE, TEAL, RED)[k], .62 - (.24 if sd > 0 else 0), .2)
        for k, (a, L) in enumerate(((-2.1, 15), (-1.75, 19), (-1.35, 20), (-.95, 15))): a += fe * .12 + r; q = R(-5 + k * 3.6, -10); e = (q[0] + math.cos(a) * L, q[1] + math.sin(a) * L); f.form([(q[0] - 1, q[1]), ((q[0] * .5 + e[0] * .5) - 2.6, q[1] * .5 + e[1] * .5), (e[0], e[1], 1), (q[0] * .5 + e[0] * .5 + 2.6, q[1] * .5 + e[1] * .5), (q[0] + 1, q[1])], (TEAL, OCHRE, RED, TEAL)[k], 2, .16)
    h = 12.6; b = f.form([R(-w, -h, ) + (1,), R(-w * .4, -h - 1.2), R(w * .5, -h - 1), R(w, -h) + (1,), R(w + 1, 0), R(w - .5, h) + (1,), R(0, h + .8), R(-w + .5, h) + (1,), R(-w - 1, 0)], WOOD, 6, .02, .12, kind, add=-grain)
    band = b & (V < -h + 5) & (V > -h + 1); f.ink(band, pal, .60 - U * .012 - .16 * ((U // 3.2) % 2 == 0))
    # brow, eyes, nose, mouth
    f.form([R(-w + 1, -4.6), R(-6, -8.4 + (2 if kind == 2 else 0)), R(-1, -4 + (2.5 if kind == 1 else 0)), R(5, -8.4 + (2 if kind == 2 else 0)), R(w - 2, -5.4), R(5, -4.4), R(-1, -1), R(-7, -4)], pal, 2, .14, cut=b)
    for ex, rr in ((-7.4, 4.3), (5.6, 4.7)):
        q = R(ex, -.8); f.orb(q[0], q[1], rr, rr * .92, BONE, .02); f.eye(q[0] - .6, q[1] + .2, 2.7, 2.5, FIRE, ey, (0., .4 * (1 if ex > 0 else -1) * -1, .5 * (1 if ex > 0 else -1))[kind] * (-1 if kind == 1 else 1), WOOD[0], k=glow)
    if kind != 2: f.form([R(-3.6, -1.5), R(-1.4, -2.5), R(1.6, 2.4), R(.6, 4.6), R(-4.6, 4.4), R(-5.4, 2.6)], pal, 2, .12)
    else: f.form([R(-3, -2.4), R(2, -2), R(2.4, 3), R(-6, 6), R(-15.5 - mo * 3, 7.5 + mo * 1.5) + (1,), R(-9, 1)], OCHRE, 3, .1); f.form([R(-2, 4.6), R(2, 4.4), R(1, 7.4 + mo * 2), R(-9 - mo, 9 + mo * 3) + (1,)], OCHRE, 2, -.1); return
    g = mo; cu = 2.4 if kind == 0 else -.6; M = [R(-w * .72, 6.6 + (cu if kind == 0 else 0)), R(-w * .3, 5.6 - g * 1.4 - (1.2 if kind == 0 else 0)), R(w * .3, 5.6 - g * 1.4 - (1.2 if kind == 0 else 0)), R(w * .70, 6.6 + (cu if kind == 0 else 0)), R(w * .34, 8.6 + g * 3.4), R(-w * .34, 8.8 + g * 3.4)]; m = ring(M) & b; f.flat(m, (22, 8, 16)); f.glow(np.where(m & (V > 6.5), g * .5 * (glow - .4), 0))
    if kind == 1: f.teeth(R(-w * .62, 5.6 - g), R(w * .6, 5.4 - g), 6, 3.4 + g * 1.6, BONE); f.teeth(R(w * .5, 9.4 + g * 3), R(-w * .5, 9.6 + g * 3), 5, 3. + g, BONE)
    else:
        for ex in (-9.6, 7.8): q0, q1 = R(ex, 3), R(ex - .4, 9.5); f.stroke([q0, q1], TEAL[3], .8, b, 10)
def figure(**kw):
    p = dict(BASE); p.update(kw); f = Fig(); ox = CX + p['x']
    for k, n in enumerate('abc'):
        if n in p['gonec']: continue
        x, y, r, mo, ey = p[n]; head(f, ox + x, GROUND + min(y, -9), r, mo, ey, k, p['glow'], p['wing'], p['feather'])
        if k == 0:
            for q, z in ((-14, 5), (-9, 9), (13, 8)): f.orb(ox + x + q, min(GROUND, GROUND + y + z + 3), 3.2, 2.2, MOSS, .05)
    for x, y, r in p['dirt']: f.orb(ox + x, min(GROUND, GROUND + y), r, r * .8, WOOD, .1)
    f.p = p; return f
def idle(i):
    t, b, l, l2, l3 = sway(i)
    return figure(a=(0, -13, .012 * b, .2 + .1 * max(0, b), 1. if i not in (3, 4) else .2), b=(.8 * l, -38 - .3 * b, .03 * l, .35 + .15 * max(0, l2), 1. if i not in (11, 12) else .2), c=(1.4 * l2, -63 - .7 * b, -.05 * l2, .25 + .2 * max(0, l3), 1. if i not in (18, 19) else .2), wing=.25 * l3, feather=l3)
AT = steps(BASE, None, dict(x=2, a=(0, -12, .0, .1, .8), b=(2, -36, .05, .2, .9), c=(4, -60, .10, .2, .9), wing=-.5), dict(x=5, a=(1, -11.6, .02, 0., .6), b=(5, -35, .13, .1, .8), c=(11, -58, .22, .1, .8), wing=-.9, feather=1), dict(x=2, a=(1, -26, .10, .5, 1.2), b=(1, -52, .02, .8, 1.2), c=(-2, -78, -.08, .8, 1.2), wing=1.3, feather=-1.2, dirt=((-10, -2, 2), (12, -3, 2.4), (2, 0, 2))),
    dict(x=-16, a=(-2, -14, -.12, .8, 1.3), b=(-13, -36, -.38, 1.4, 1.3), c=(-29, -51, -.72, 1.2, 1.3), wing=1., feather=2., dirt=()), dict(x=-17, a=(-2, -13, -.10, .7, 1.2), b=(-14, -34, -.46, 1., 1.2), c=(-32, -46, -.88, .9, 1.2), feather=1., wing=.4), dict(x=-13, a=(-1, -13, -.04, .5, 1.1), b=(-7, -37, -.22, .8, 1.1), c=(-17, -58, -.42, .6, 1.1), feather=-.6, wing=.6), dict(x=-7, a=(0, -13, .02, .3, 1.), b=(-1, -38, .02, .5, 1.), c=(-3, -63, .0, .4, 1.), feather=-1.2, wing=.2), dict(x=-3, a=(0, -13, 0, .2, 1.), b=(2, -38, .06, .4, 1.), c=(4, -63, .10, .3, 1.), feather=.6, wing=0.), None)
def attack(i):
    if i in (0, 9): return idle(0)
    f = figure(**AT[i])
    if i in (4, 5, 6): dust(f, CX - 40, GROUND + 1, 7, (9, 14, 18)[i - 4], (1., .9, .5)[i - 4], 3)
    if i == 4: sweep(f, CX - 6, GROUND - 6, 62, 4.6, 3.2, 10, .8)
    return f
CT = steps(BASE, None, dict(a=(0, -12.4, 0, .1, .3), b=(0, -36.6, 0, .1, .3), c=(0, -60.5, 0, .1, .3), wing=-.6), dict(a=(0, -13, .0, .9, 1.4), glow=1.3), dict(a=(2, -13.6, .06, 1.1, 1.4), b=(-2, -38.6, -.05, .4, .6)), dict(b=(-2, -39.4, -.09, 1.3, 1.5), c=(1, -64, .04, .2, .5), wing=0.), dict(b=(-1, -40, -.06, 1.5, 1.5), c=(2, -66, .09, 1.2, 1.5), wing=1.1, feather=1.5), dict(a=(0, -14, -.03, 1.3, 1.5), b=(1, -40.4, .05, 1.5, 1.5), c=(0, -67, -.04, 1.4, 1.6), wing=1.5, feather=-1., glow=1.5), dict(a=(0, -14, .03, 1.3, 1.5), b=(-1, -40.4, -.05, 1.5, 1.5), c=(1, -67, .05, 1.4, 1.6), wing=1.2, feather=1.), dict(a=(0, -13.6, .0, .9, 1.3), b=(0, -39.4, .02, 1., 1.3), c=(0, -65, -.03, .9, 1.3), wing=.8, feather=-.8, glow=1.25), dict(a=(0, -13, 0, .5, 1.1), b=(0, -38, .0, .6, 1.1), c=(0, -63, .02, .5, 1.1), wing=.3, feather=.6, glow=1.1), dict(b=(0, -37.6, 0, .4, 1.), c=(0, -62.4, 0, .3, 1.), wing=.05, glow=1.), None)
def cast(i):
    if i in (0, 11): return idle(0)
    f = figure(**CT[i])
    if 2 <= i <= 9:
        for k, y in enumerate((-13, -38, -63)):
            q = i - 2 - k * 1.4
            if 0 < q < 5: r = 12 + q * 7; d = np.hypot(X - CX, (Y - GROUND - y) * 2.6); f.glow(np.where((np.abs(d - r) < 1.7) & ~f.solid, (.95 - q * .16) * (.7 + .4 * CHECK), 0), (ARCANE, HEXED, FIRE)[k])
    return f
HT = steps(BASE, dict(x=3, a=(1, -13, .04, .6, .3), b=(4, -38, .14, .9, .3), c=(9, -62, .30, .9, .3), wing=.9, feather=-1.6, dirt=((-16, -44, 1.8), (-18, -30, 1.4))), dict(x=6, a=(1, -13, .07, .8, .2), b=(7, -37, .22, 1.2, .2), c=(17, -59, .48, 1.2, .2), wing=1.2, feather=-2., dirt=((-24, -52, 1.8), (-26, -24, 1.6), (-20, -8, 1.4))), dict(x=5, a=(0, -13, .03, .5, .5), b=(3, -38, .10, .8, .5), c=(8, -62, .22, .8, .5), feather=1., dirt=((-28, -44, 1.6), (-30, -8, 1.6), (-23, 0, 1.4))), dict(x=3, a=(0, -13, .0, .3, .8), b=(-1, -38, -.05, .5, .8), c=(-4, -63, -.12, .4, .8), wing=.4, feather=1.6, dirt=((-31, -18, 1.4), (-32, 0, 1.6))), dict(x=1, b=(-1, -38, -.03, .4, 1.), c=(-3, -63, -.06, .3, 1.), wing=.1, feather=.6, dirt=((-32, 0, 1.4),)), dict(x=0, b=(0, -38, .01, .35, 1.), c=(1, -63, .02, .3, 1.), feather=-.3, dirt=()), None)
def hurt(i): return idle(0) if i == 6 else figure(**HT[i])
DT = steps(BASE, dict(HT[0]), dict(HT[1]), dict(x=5, a=(0, -13, .02, .9, 1.4), b=(4, -38, .10, 1.4, 1.4), c=(15, -64, .7, 1.4, 1.5), wing=1.6, feather=-2, dirt=((-22, -60, 1.8), (-20, -12, 1.8))), dict(b=(2, -38, .04, 1.2, 1.2), c=(28, -52, 1.3, 1.2, .9), wing=.9, dirt=((-28, -40, 1.8), (-24, 0, 1.8))), dict(b=(-3, -38, -.12, 1., 1.1), c=(35, -26, 2.1, .9, .5), wing=.3, dirt=()), dict(b=(-13, -36, -.5, 1.3, 1.2), c=(34, -13, 2.8, .5, .3), wing=.1), dict(a=(1, -13, .05, .6, .9), b=(-29, -26, -1.1, 1.1, .7), c=(33, -13, 3.05, .4, .2)), dict(a=(1, -13, .03, .5, .7), b=(-37, -13, -1.62, .7, .4), c=(33, -12, 3.14, .3, .12), dirt=((-50, -3, 2), (-22, -4, 2))), dict(a=(0, -13, -.02, .3, .45), b=(-37, -13, -1.57, .4, .2), c=(33, -12, 3.14, .2, .1), dirt=((-51, 0, 1.8), (-20, 0, 1.8))), dict(a=(0, -12.6, 0, .15, .15), b=(-37, -13, -1.57, .3, .1), glow=.7))
def death(i):
    f = figure(**DT[min(i, 9)]); f.gone = {11: .10, 12: .27, 13: .47, 14: .68, 15: .90, 16: 9}.get(i, 0)
    if i in (4, 5): dust(f, CX + 38, GROUND + 1, 5, 8 + i, .8, 2)
    if i in (7, 8): dust(f, CX - 33, GROUND + 1, 6, 2 + i, .8, 5)
    return f
CLIPS = dict(idle=(idle, 24), attack=(attack, 10), cast=(cast, 12), hurt=(hurt, 7), death=(death, 17)); STRIKES = dict(attack=[4])
