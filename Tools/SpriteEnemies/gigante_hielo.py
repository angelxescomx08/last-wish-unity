"""Gigante de Granizo: a hailstorm that learnt to walk. It is not winter all the year, not even here: that is why he brings the parasol."""
import kit; CANVAS = (452, 240, 298, 212); kit.canvas(*CANVAS)
from kit import *
HAIL = ramp('171c44', '345188', '5a8cb8', '92c4da', 'cdeef0', 'ffffff'); STORM = ramp('100c26', '2a2050', '4a3a80', '7460b4'); SNOW = ramp('6478a0', 'a4b8d4', 'dce8f4', 'ffffff'); WOOD = ramp('1e1014', '4e2c22', '8c5630', 'c88c4a', 'ecc684'); IRON = ramp('16182a', '444a66', '8a92aa')
CLOTH = ramp('5a0c28', 'b82c40', 'f0604c', 'ffa67c'); LINEN = ramp('7c6070', 'd0b4a4', 'f8ead0', 'fffef4'); POOL = ramp('1c4468', '3c7c9c', '7cbcc8', 'c4ece4', 'ffffff'); VOLTS = ramp('3c1a80', '8c4cf0', 'd8a8ff', 'fff6ff'); WET = ramp('3c7c9c', '8cd4e0', 'dcfaf6', 'ffffff')
PALETTE = HAIL + STORM + SNOW + WOOD + IRON + CLOTH + LINEN + POOL
#  head; el, fist: elbow and middle of the great fist (the far one), fa: how it is turned; front: it passes before him; link: the storm that holds the stones of that arm together, when they come apart
#  e, w: elbow and wrist of the small arm; par: where the parasol points, how open, 1 the right way up and -1 turned inside out; f1, f2: near and far foot; big: how much hail there is of him; fresh: new snow; melt: 0 to 1; gap: the stone that is missing; t: his own clock, he drips
BASE = dict(x=0., y=0., lean=0., sq=1., wide=1., head=(0., 0., 0.), jaw=.15, eyes=.85, brow=.5, el=(-55., -68.), fist=(-60., -25.), fa=0., front=False, link=0., e=(49., -99.), w=(14., -106.), par=(-1.80, 1., 1.), f1=(17., 0.), f2=(-13., 0.), big=1., fresh=0., melt=0., gap=(), t=0., pool=1., spark=0., drop=None, body=True, wheel=None)
def stone(f, x, y, rx, ry, seed=0, lo=0., rot=0., snow=0.):        # layer upon layer, like an onion: that is how hail is made
    n = 9; c, s = math.cos(rot), math.sin(rot); P = []
    for k in range(n): g = k * tau / n + .3 * math.sin(seed * 1.7 + k * 2.1); q = .94 + .10 * math.sin(seed * 2.3 + k * 2.9); u, v = rx * q * math.cos(g), ry * q * math.sin(g); P.append((x + u * c - v * s, min(GROUND + .6, y + u * s + v * c)))
    ox, oy = x + rx * .16, y + ry * .22; d = np.hypot((X - ox) / rx, (Y - oy) / ry); w = .9 / min(rx, ry); ring_ = (np.abs(d - .40) < w) | (np.abs(d - .70) < w * 1.1) & (noise(X * .16 + seed, Y * .16, 5) > .42) if min(rx, ry) > 6.5 else np.zeros((H, W), bool)
    m = f.form(P, HAIL, max(3, min(rx, ry) * .8), -.05 + lo, .12, seed, add=-.19 * ring_)
    if min(rx, ry) > 5: f.flat((np.hypot((X - x + rx * .42) / (rx * .20), (Y - y + ry * .50) / (ry * .13)) < 1) & m, HAIL[5 if lo > -.08 else 4])
    if snow > .05: e = m & (Y < y - ry * (.62 - .5 * snow) + 2.6 * np.sin(X * .55 + seed)); f.ink(e, SNOW, .50 + .55 * relief(m, 5) + lo, .5)
    return m
def wheel(f, c, r, a, sq=1.):
    q = lambda d, g: (c[0] + d * math.cos(g), min(GROUND + .4, c[1] + d * math.sin(g) * sq))
    for k in range(6): g = a + k * tau / 6; f.limb([q(1, g), q(r - 1, g)], (1.7, 1.5), WOOD, .06, n=12)
    f.limb([q(r, a + k * tau / 20) for k in range(21)], (2.7, 2.7), WOOD, .04, lambda u, d: .12 * np.sin(u * 60), n=70); f.limb([q(r + 2.2, a + k * tau / 20) for k in range(21)], (.9, .9), IRON, .2, n=70, line=IRON[0]); f.orb(c[0], c[1], 3.6, 3.6 * max(.5, sq), WOOD, .14); f.orb(c[0], c[1], 1.5, 1.5 * max(.6, sq), IRON, .2)
def parasol(f, h, a, k, up=1., L=27.):                             # a lady dropped it in the stampede
    c, s = math.cos(a), math.sin(a); Q = lambda *R_: [(h[0] + u * c - v * s, min(GROUND + .4, h[1] + u * s + v * c)) + tuple(z) for u, v, *z in R_]
    f.limb(Q((-9, 0), (L, 0)), (1.2, 1.2), WOOD, .12, n=26); f.limb(Q((-8, 0), (-12, .4), (-13, 3), (-10.6, 4.6)), (1.4, 1.4), WOOD, .2, n=14); w = 4.5 + 20 * k; d = (22 - 4 * k) if k > .5 else 25
    if up < 0: d = -11
    V = [-1, -.62, -.2, .22, .64, 1]; tip = (L, 0); rim = lambda v: (L - d * (.62 + .38 * abs(v) ** 1.6), v * w)
    for i in (range(5) if up > 0 else (0, 4, 1, 3, 2)):
        p0, p1 = rim(V[i]), rim(V[i + 1]); mid = ((p0[0] + p1[0]) / 2 + (2.4 if up > 0 else -2.) * (.4 + .6 * k), (p0[1] + p1[1]) / 2); b0, b1 = ((tip[0] * .5 + p0[0] * .5 + 4.6 * k * up, p0[1] * .66), (tip[0] * .5 + p1[0] * .5 + 4.6 * k * up, p1[1] * .66))
        f.form(Q(tip + (1,), b0, p0 + (1,), mid, p1 + (1,), b1), CLOTH if i % 2 == 0 else LINEN, 4, .14 - .05 * i if s < 0 else .05)
    f.stroke(Q((L, 0), (L + 5, 0)), WOOD[3], 1., np.ones((H, W), bool)); z = Q((L + 5, 0))[0]; f.orb(z[0], z[1], 1.7, 1.7, CLOTH, .2)
#  the stones of the trunk, from the back to the front: x, y, half width, half height, tone, snow
TRUNK = ((14, -100, 21, 15, -.05, .8), (37, -88, 13, 12, -.10, .5), (-27, -66, 11, 11, -.10, 0), (31, -66, 13, 13, -.08, 0), (24, -44, 12, 10, -.10, 0), (-18, -47, 12, 10, -.08, 0), (-13, -76, 21, 17, .03, 0), (17, -76, 21, 17, .0, 0), (4, -38, 14, 10, -.06, 0), (-10, -55, 13, 11, .02, 0), (11, -56, 14, 12, .0, 0), (1, -65, 6, 5.4, .08, 0), (24, -58, 6, 5.6, .06, 0), (-3, -45, 6, 5, .08, 0), (18, -44, 6, 5, .06, 0), (-25, -56, 5.4, 5, .08, 0))
def figure(**kw):
    p = dict(BASE); p.update(kw); f = Fig(); at = bend(p['x'], p['y'], p['lean'], p['sq'] * .90, p['wide'], tall=100, dip=.05); P = lambda *L: [at(q) for q in L]; t = p['t']; mt = p['melt']; bg = p['big'] * (1 - .42 * mt); fl = 1 - .35 * mt
    # what he has already lost today
    k = p['pool']; pl = ball(CX + p['x'] * .5 + 2, GROUND + 1., 58 * k, 5.2 + 1.2 * (k - 1))[0] | ball(CX - 52 * k, GROUND + 1.6, 30 * k, 3.6)[0] | ball(CX + 50 * k, GROUND + 1.4, 24 * k, 3.4)[0]; pl &= Y < GROUND + 3.4
    f.ink(pl, POOL, .40 - .05 * (Y - GROUND) + .28 * (noise(X * .07, Y * .7, 4) - .5), .5)
    for j, x in enumerate((-30, 6, 44)): u = (t * 2 + j / 3) % 1; e = np.abs(np.hypot((X - CX - x * k) / (4 + 16 * u), (Y - GROUND - .6) / (1 + 2.8 * u)) - 1); f.flat(pl & (e < .16) & (u < .9), POOL[3])
    foot = lambda q: (CX + p['x'] + q[0], min(GROUND, GROUND - q[1]))
    F_ = at(p['fist']); E_ = at(p['el']); S_ = at((-31, -86))
    def great():                                                   # the arm that settles arguments
        n = 6 if not p['link'] else 8; L = [curve([S_, E_, F_], q) for q in np.linspace(0, 1, n + 1)][:-1]; wd = np.interp(np.linspace(0, 1, n), (0, .3, .6, 1), (17, 13, 12.4, 14)) * bg * (1 - .34 * p['link'])
        if p['link'] > .05:
            hot = np.zeros((H, W)); Z = [tuple(q) for q in L] + [F_]
            for j, (a, b) in enumerate(zip(Z, Z[1:])): hot = np.maximum(hot, bolt(a, b, int(t * 40) + j, 4., 1.8, 1))
            f.glow(hot * p['link'] * (~f.solid), VOLTS)
        else: f.limb([S_, E_, F_], (12 * bg, 9 * bg, 11 * bg), STORM, .0, n=40)
        for j in range(n - 1, -1, -1) if not p['front'] else range(n): q = L[j]; stone(f, q[0], q[1], wd[j], wd[j] * .92 * fl, 20 + j, -.10 + (.10 if p['front'] else .02 * j), snow=(.7 if j == 0 else 0) + p['fresh'] * .4)
        c, s = math.cos(p['fa']), math.sin(p['fa']); B = lambda u, v: (F_[0] + (u * c - v * s) * bg, F_[1] + (u * s + v * c) * bg * fl); r = 25 * bg
        if mt < .8: wheel(f, B(-10, -20), 16., p['fa'] + .3); a, b = B(6, -16), B(17, -36); f.limb([a, b], (3., 2.6), WOOD, .04, n=14)                    # the cart was in the way
        stone(f, F_[0], min(F_[1], GROUND - 2), r, r * .94 * fl, 3, .02 + (.05 if p['front'] else 0), p['fa'], snow=p['fresh'] * .6)
        for u, v, z, sd in ((-20, 13, 9, 11), (-24, 0, 9.6, 12), (-22, -13, 8.6, 13), (-12, 19, 7.4, 14), (4, 20, 7, 15)): q = B(u, v); stone(f, q[0], min(q[1], GROUND - 1), z * bg, z * .92 * bg * fl, sd, .06)
        if p['spark'] > .05: f.glow(bolt(B(-14, -10), B(12, 14), int(t * 30) + 3, 6., 1., 3) * p['spark'] * f.solid * (np.hypot(X - F_[0], Y - F_[1]) < r), VOLTS)
        f.fist = F_
    if p['body'] and not p['front']: great()
    if p['body']:
        # legs, that were longer in January
        for (fx, fy), hx_, lo in ((p['f2'], -12, -.12), (p['f1'], 16, .0)):
            a, b = at((hx_, -34)), foot((fx, fy)); f.limb([a, ((a[0] + b[0]) / 2, (a[1] + b[1]) / 2), (b[0], b[1] - 6)], (12, 10, 11), STORM, 0., n=20); stone(f, (a[0] + b[0]) / 2 + 1, (a[1] + b[1]) / 2 - 2, 12.4 * bg, 12 * bg * fl, int(hx_) % 7, lo); stone(f, b[0] - 2, b[1] - 7.4 * fl, 16 * bg, 9.4 * fl, int(hx_) % 5 + 3, lo + .02); [stone(f, b[0] - 12 + 8 * j, b[1] - 3, 5, 4 * fl, j + 30, lo + .06) for j in range(3)]
            for j in range(3): q = (b[0] - 10 + 11 * j, b[1] - 1); f.orb(q[0], q[1], 6, 2.6, POOL, .2, line=POOL[1])     # his feet do not know where they end
        # the storm inside, and the hail it holds
        f.form(P((-32, -88), (-36, -66), (-29, -44), (-14, -30), (10, -28), (30, -36), (42, -60), (45, -88), (30, -108), (8, -112), (-14, -104)), STORM, 12, .06, .3)
        if p['spark'] > .05: f.glow(np.maximum(bolt(at((-26, -84)), at((20, -40)), int(t * 24) + 1, 8., 1.5, 5), bolt(at((34, -90)), at((-10, -44)), int(t * 24) + 9, 8., 1.3, 4)) * p['spark'] * f.solid, VOLTS)
        for j, (u, v, rx, ry, lo, sn) in enumerate(TRUNK):
            if j in p['gap']: continue
            q = at((u, v)); w = .7 * math.sin(tau * t * 2 + j * 1.9); stone(f, q[0] + .3 * w, q[1] + .5 * w, rx * .94 * bg, ry * .90 * bg * fl, j, lo, snow=max(sn, p['fresh'] * (.9 if v < -70 else .5)))
        if p['spark'] > .35: f.glow(bolt(at((-24, -66)), at((26, -62)), int(t * 24) + 5, 7., .8, 4) * p['spark'] * f.solid * .9, VOLTS)
        for j, (u, v, l) in enumerate(((-30, -56, 7), (31, -52, 9), (39, -78, 8), (12, -30, 6), (-14, -36, 7))): q = at((u, v)); f.form([(q[0] - 2.4, q[1] - 1), (q[0] + 2.4, q[1] - 1), (q[0] + .3, q[1] + l + 4, 1)], HAIL, 2, .18)
    if p['wheel']: x, y, a, sq = p['wheel']; wheel(f, (CX + x, GROUND + y), 15., a, sq)
    # small arm: the elegant one
    b, a = at(p['w']), at(p['e']); s0 = at((35, -83))
    if not p['drop']: parasol(f, (b[0], b[1]), p['par'][0] + .010 * p['lean'], p['par'][1], p['par'][2])
    if p['body'] and p['front']: great()
    if p['body']: face(f, p, at, bg, fl)
    if p['body']:
        for j, (q, r) in enumerate(((((s0[0] + a[0]) / 2, (s0[1] + a[1]) / 2), 11.6), (a, 10.6), (((a[0] + b[0]) / 2, (a[1] + b[1]) / 2), 8.6), (b, 7.6))): stone(f, q[0], q[1], r * bg, r * .95 * bg * fl, 40 + j, .02)
        stone(f, s0[0], s0[1], 18 * bg, 16.5 * bg * fl, 44, .05, snow=max(.75, p['fresh'])); [stone(f, b[0] - 6 + 1.2 * j, b[1] - 4.4 + 4.2 * j, 3.8, 3.2, 50 + j, .10) for j in range(3)]
    if p['drop']: x, y, g, k, u = p['drop']; parasol(f, (CX + x, GROUND + y), g, k, u)
    # it runs down him, whatever he says
    if p['body']:
        for j, (u, v) in enumerate(((-38, -58), (-6, -34), (33, -46), (44, -52), (20, -30))): q = at((u, v)); z = (t * 3 + j * .37) % 1; f.glow(np.clip(1.2 - np.hypot(X - q[0], (Y - q[1] - (GROUND - q[1]) * z * z) * .6) / 1.8, 0, 1), WET)
    f.p = p; return f
def face(f, p, at, bg, fl):
    z0 = at((-15 + p['head'][0], -94 + p['head'][1])); r = p['head'][2] + .009 * p['lean']; c, s = math.cos(r), math.sin(r); Q = lambda *L: [(z0[0] + (u * c - v * s) * bg, min(GROUND + .6, z0[1] + (u * s + v * c) * bg * fl)) + tuple(z) for u, v, *z in L]; j = 9 * p['jaw']; b = 2.4 * p['brow']
    # jaw first: a stone drawer full of icicles
    f.form(Q((-19, 2), (-24, 9 + j), (-21, 17 + j), (-8, 20 + j), (8, 18 + j * .8), (17, 10 + j * .4), (15, 0)), HAIL, 7, -.08, .12); f.flat(ring(Q((-19, 3), (-20.6, 8 + j), (-8, 10.6 + j), (8, 8.6 + j * .8), (12, 2))), STORM[0])
    if p['spark'] > .3 and j > 3: q = Q((-6, 6 + j * .5))[0]; f.glow(np.clip(1 - np.hypot((X - q[0]) / 11, (Y - q[1]) / (2 + j * .5)), 0, 1) * p['spark'] * f.solid, VOLTS)
    for u, h in ((-18, 8), (-11.6, 5), (-5, 6), (2, 5), (8.6, 8)): q = Q((u - 2.8, 10 + j * .95), (u - 1, 9 + j * .95 - h * .6), (u, 9.4 + j * .95 - h, 1), (u + 1.6, 9 + j * .95 - h * .5), (u + 2.8, 10 + j * .9)); f.form(q, SNOW, 2, .16)
    f.stroke(Q((-20, 13 + j), (-8, 15 + j), (6, 13.4 + j)), HAIL[1], .7)
    h = f.form(Q((-19, 2), (-19.6, -8), (-14, -17), (0, -20), (13, -15), (18, -4), (16, 5), (4, 6), (-8, 7), (-16, 6)), HAIL, 8, -.0, .12); [f.stroke(Q(*w), HAIL[2], .7, h) for w in (((4, -17), (10, -9), (9, -1)), ((8, -16), (14, -8), (13, 1)))]
    e = p['eyes']; g = ring(Q((-18, -7), (-10, -8), (-4, -5), (4, -8), (11, -7), (10, 0), (2, 1.4), (-4, -1), (-10, 1), (-17, 0))); f.flat(g & h, STORM[0])
    for x, w, sl in ((-11.6, 3.4, .45), (3.2, 4.4, -.42)):
        q = Q((x, -3.4))[0]
        if e > .08: f.eye(q[0], q[1], w, 3.6, VOLTS, e, sl * (.4 + p['brow']) + r * .7, STORM[0], look=(-.7, .2), cut=g & h, k=.92); f.flat((np.abs(X - q[0] + 1) < .8) & (np.abs(Y - q[1]) < 1.3 * e) & g, STORM[0])
        else: f.stroke([(q[0] - w, q[1] + .5), (q[0] + w, q[1] + .5)], VOLTS[1], .7, g)
    f.form(Q((-23, -9 - b * .3), (-17, -14), (-10, -11 + b * .5), (-4, -8 + b), (4, -12 + b * .5), (13, -15 - b * .2), (18, -9 - b * .4), (10, -7.4 - b * .2), (2, -6 + b * .6), (-4, -2.6 + b * .8), (-11, -5.6 + b * .5), (-19, -5 - b * .2)), SNOW, 3, .10, .1)                     # eyebrows: two drifts
    q = Q((-6.4, 2.4))[0]; stone(f, q[0] - 1, q[1], 5., 4.2, 61, .10, r); z = (p['t'] * 2) % 1; f.glow(np.clip(1.25 - np.hypot(X - q[0] + 2, (Y - q[1] - 4 - 3 * z) * .7) / (1.2 + z), 0, 1), WET)
    for u, v, k in ((14, -12, 0), (-17, -13, .5)): z = (p['t'] * 2 + k) % 1; q = Q((u + (5 if u > 0 else -5) * z, v - 6 * z * (1.3 - z) * 2 + 8 * z * z))[0]; f.glow(np.clip(1.3 - np.hypot(X - q[0], (Y - q[1]) * .8) / 1.7, 0, 1) * (z < .8), WET)
def idle(i):
    t, b, l, l2, l3 = sway(i); look = {9: .4, 10: .8, 11: 1., 12: 1., 13: .7, 14: .3}.get(i, 0); tap = {17: 1., 18: 0, 19: 1., 20: 0}.get(i, 0)          # he looks up: is it still there? It is. Good
    f = figure(t=t, sq=1 + .013 * b, wide=1 - .004 * b, lean=.8 * l, head=(-.5 * l2 + .8 * look, .5 * l2 - 1.2 * look, .02 * l2 + .10 * look), eyes={4: .4, 5: .05, 6: .5}.get(i, .85 + .15 * look), brow=.5 - .9 * look, jaw=.15 + .06 * b, el=(-55 - .4 * b, -68 - .7 * b), fist=(-60, -25 - 2.6 * tap), fa=.03 * l2 - .04 * tap, w=(14 + .8 * l3, -106 - .7 * b), par=(-1.80 + .07 * l3 - .10 * look, 1. - .06 * abs(l3), 1.), spark={0: 0., 15: .7, 16: .5, 21: .6}.get(i, 0.))
    if i in (18, 20): dust(f, CX - 62, GROUND - 1, 4, 18, .4, 2, SNOW)
    return f
def trail(f, *a):                                                  # the air behind the fist, never over it
    lit = f.lit.copy(); sweep(f, *a); f.lit &= lit | ~grow(f.solid)
def hailstones(f, L):                                              # x, y, how big
    for k, (x, y, z) in enumerate(L):
        if z > 1: stone(f, CX + x, min(GROUND - z * .7, GROUND + y), z, z * .92, 70 + k, .08)
ASIDE = dict(e=(52, -70), w=(47, -92), par=(-1.15, 1., 1.))
AT = steps(BASE, None, dict(lean=5, sq=.95, head=(1, 2, .04), brow=1., jaw=.0, el=(-50, -62), fist=(-52, -27), fa=.15, par=(-1.6, .95, 1.)), dict(ASIDE, lean=9, sq=.98, head=(1, 1, .06), jaw=.4, brow=1.2, el=(-52, -108), fist=(-42, -142), fa=1.2, spark=.4), dict(ASIDE, lean=15, x=5, sq=1.03, head=(2, -1, .10), jaw=.9, el=(-30, -128), fist=(8, -156), fa=2., f2=(-20, 6), par=(-.95, 1., 1.), spark=.6),
    dict(ASIDE, x=-18, y=2, lean=-10, sq=1.04, wide=.98, head=(-1, 0, -.04), jaw=1.2, eyes=1., front=True, el=(-64, -122), fist=(-96, -120), fa=.3, f1=(16, 0), f2=(-26, 7), par=(-1.5, .8, 1.), spark=.8), dict(ASIDE, x=-32, y=0, lean=-23, sq=.90, wide=1.05, head=(-2, 4, -.10), jaw=1.1, eyes=1.1, front=True, el=(-62, -76), fist=(-104, -27), fa=-.5, f1=(22, 0), f2=(-24, 0), e=(50, -96), w=(38, -112), par=(-1.9, .9, 1.), spark=1.), dict(lean=-21, sq=.93, jaw=.7, eyes=.9, spark=.3, par=(-1.6, 1., 1.)),
    dict(x=-20, lean=-11, sq=.97, wide=1.02, head=(-1, 1, -.04), jaw=.2, front=False, el=(-64, -70), fist=(-86, -26), fa=-.3, f1=(20, 3), f2=(-20, 0), e=(50, -98), w=(24, -108), par=(-1.7, 1., 1.), spark=0.), dict(x=-9, lean=-4, sq=.98, wide=1., head=(0, 1, 0), jaw=.15, brow=.8, el=(-59, -68), fist=(-72, -26), fa=-.15, f1=(18, 0), f2=(-15, 3), e=(49, -99), w=(16, -106), par=(-1.9, 1., 1.)), dict(BASE, x=-1, fist=(-63, -25), fa=-.05, brow=.6, par=(-1.74, 1., 1.)))
def attack(i):
    f = idle(0) if i == 0 else figure(**{**AT[i], 't': i / 10})
    if i == 4: trail(f, CX - 36, GROUND - 72, 106, 5.3, 3.75, 24, .9, WET)
    if i == 5: x = CX - 150; trail(f, CX - 48, GROUND - 58, 106, 4.4, 3.2, 16, .7, WET); f.glow(blast(x, GROUND - 8, 34, 1.1, 3, .62) * (~grow(f.solid)), POOL); dust(f, x + 6, GROUND - 1, 10, 48, 1.2, 3, SNOW); hailstones(f, ((-190, -30, 6), (-176, -56, 5), (-128, -64, 5), (-104, -40, 6), (-204, -10, 4)))
    if i == 6: dust(f, CX - 146, GROUND - 2, 10, 56, .8, 3, SNOW); hailstones(f, ((-206, -14, 6), (-188, -40, 5), (-116, -44, 5), (-92, -12, 6), (-222, -2, 4)))
    if i in (7, 8): hailstones(f, ((-212, -2, 5.4), (-196, -2, 4.4), (-120, -2, 4.4)) if i == 7 else ((-212, -1, 3.6), (-196, -1, 2.8))); dust(f, CX - 98 + 14 * (i - 7), GROUND - 1, 4, 20, .5, 3, SNOW)
    return f
SHUT = dict(e=(54, -66), w=(46, -50), par=(-.60, .0, 1.))
HV = steps(BASE, None, dict(lean=4, sq=.93, wide=1.03, head=(0, 3, .02), brow=1.1, jaw=0., par=(-1.7, .45, 1.), w=(24, -100), el=(-50, -60), fist=(-50, -26), fa=.2), dict(SHUT, lean=8, sq=.97, wide=1., head=(1, 1, .06), jaw=.3, front=True, link=.5, el=(-14, -44), fist=(38, -30), fa=-.9, spark=.5), dict(SHUT, lean=6, sq=1.02, front=False, link=.7, el=(38, -110), fist=(84, -108), fa=-2.2, jaw=.6, spark=.7), dict(SHUT, lean=8, sq=1.03, link=.8, el=(6, -134), fist=(18, -172), fa=-3.4, jaw=.8, spark=.8),
    dict(SHUT, lean=0, link=.8, el=(-52, -122), fist=(-88, -146), fa=-4.8, head=(-1, 0, 0.)), dict(SHUT, x=4, lean=15, sq=1.0, link=.9, el=(36, -126), fist=(82, -134), fa=-8., head=(3, -1, .12), jaw=1., eyes=1., f2=(-20, 7), spark=1.), dict(SHUT, x=-14, lean=-13, sq=1.02, link=1., front=True, el=(-78, -124), fist=(-138, -122), fa=-10.4, head=(-1, 0, -.06), jaw=1.3, eyes=1.1, f1=(18, 0), f2=(-26, 4)),
    dict(SHUT, x=-24, lean=-26, sq=.90, wide=1.05, link=1., front=True, el=(-92, -70), fist=(-160, -27), fa=-12., head=(-2, 4, -.12), jaw=1.3, f1=(22, 0), f2=(-24, 0)), dict(sq=.92, lean=-25, jaw=1.1, fist=(-160, -25)), dict(lean=-18, sq=.95, x=-22, jaw=.6, link=.9, spark=.5, el=(-88, -48), fist=(-150, -26), fa=-11.8), dict(x=-15, lean=-3, sq=.97, wide=1.01, front=False, link=.7, el=(-72, -60), fist=(-118, -26), fa=-12.2, head=(0, 0, 0), jaw=.3, f1=(19, 0), f2=(-17, 0), spark=.3), dict(x=-7, lean=2, sq=.98, link=.35, el=(-60, -66), fist=(-86, -26), fa=-12.4, jaw=.1, e=(50, -90), w=(30, -96), par=(-1.5, .5, 1.), spark=0.), dict(BASE, x=-2, fist=(-65, -26), par=(-1.95, .92, 1.), brow=.6))
def heavy(i):
    f = idle(0) if i == 0 else figure(**{**HV[i], 't': i / 14})
    if i in (3, 4, 5, 6): trail(f, CX - 2, GROUND - 78, 112, *((1.2, .1), (.0, -1.1), (-.9, -2.0), (-2.3, -5.7))[i - 3], 22, .8, WET)
    if i == 7: [f.glow(np.where((np.abs(Y - GROUND + v) < .9) & (X > CX - 120 + o) & (X < CX - 40 + o) & (noise(X * .2, Y, 3) > .3), .6, 0) * (~grow(f.solid)), WET) for v, o in ((130, 0), (118, 14), (96, 6), (84, 24))]
    if i == 8:
        x = CX - 206; f.glow(blast(x + 6, GROUND - 12, 58, 1.15, 5, .85) * (~grow(f.solid)), VOLTS); dust(f, x + 20, GROUND - 1, 13, 62, 1.4, 4, SNOW); f.glow(bolt((x - 8, GROUND - 60), (x - 30, GROUND - 4), 4, 6., 1.6, 3) * (~grow(f.solid)), VOLTS); f.glow(bolt((x + 30, GROUND - 62), (x + 64, GROUND - 6), 8, 6., 1.6, 3) * (~grow(f.solid)), VOLTS)
        hailstones(f, ((-252, -44, 6), (-236, -76, 7), (-196, -92, 6), (-160, -78, 7), (-140, -44, 5)))
    if i == 9: dust(f, CX - 188, GROUND - 1, 13, 74, 1.1, 5, SNOW); hailstones(f, ((-262, -18, 6), (-248, -60, 7), (-200, -84, 6), (-146, -62, 7), (-122, -20, 5))); f.glow(bolt((CX - 226, GROUND - 40), (CX - 250, GROUND - 2), 6, 5., 1.3, 2) * (~grow(f.solid)) * .9, VOLTS)
    if i == 10: dust(f, CX - 184, GROUND - 1, 11, 80, .7, 6, SNOW); hailstones(f, ((-264, -2, 6), (-250, -14, 7), (-206, -30, 6), (-138, -20, 7), (-112, -2, 5)))
    if i in (11, 12): hailstones(f, tuple((x, -2, z * (1 if i == 11 else .7)) for x, z in ((-264, 5), (-248, 6), (-206, 5), (-150, 5))))
    return f
def heap(f, h, a, k):                                              # what falls into a parasol held the wrong way up
    c, s = math.cos(a), math.sin(a); Q = lambda *L: [(h[0] + u * c - v * s, h[1] + u * s + v * c) for u, v in L]
    if k > .05: f.form(Q((29, -18 * k), (32 + 5 * k, -13 * k), (34 + 12 * k, -5), (34 + 13 * k, 4), (32 + 6 * k, 13 * k), (29, 18 * k)), SNOW, 6, .08, .14)
BOWL = dict(e=(48, -104), w=(18, -110), par=(-1.62, 1., -1.))
FULL = dict(big=1.10, sq=1.06, wide=1.03, fresh=1., eyes=1.05, brow=1.1, jaw=.35, el=(-60, -86), fist=(-66, -44), fa=.4, spark=.55, head=(-1, -1, 0.), pool=1.08)
CT = steps(BASE, None, dict(lean=3, sq=.99, head=(2, -1, .14), brow=-.5, eyes=1., par=(-1.7, .9, 1.)), dict(BOWL, lean=4, sq=.98, head=(2, 0, .18), brow=-.3, jaw=.4), dict(BOWL, lean=3, sq=.96, head=(2, 1, .20), eyes=1.1, jaw=.6, w=(16, -108)), dict(BOWL, lean=0, sq=.93, wide=1.03, head=(0, 3, .02), eyes=.1, brow=.4, jaw=0., par=(-2.75, 1., -1.), w=(20, -116), fresh=.55), dict(FULL, sq=1.0, eyes=.05, e=(49, -99), w=(20, -108), par=(-2.3, .9, -1.), spark=.2, big=1.05, fist=(-60, -27), el=(-56, -72)), dict(FULL), dict(FULL, sq=1.07, fist=(-66, -48), par=(-1.72, 1., 1.)), dict(FULL, sq=1.055, jaw=.8, spark=.8), dict(BASE, big=1.05, sq=1.01, fresh=.7, brow=.7, fist=(-60, -26)), dict(BASE, big=1.02, fresh=.3, brow=.5, par=(-1.9, 1., 1.)), None)
def cast(i):
    if i in (0, 11): return idle(0)
    f = figure(**{**CT[i], 't': i / 12})
    if i in (2, 3): h = bend(CT[i]['x'], 0, CT[i]['lean'], CT[i]['sq'] * .9, 1, tall=100, dip=.05)(CT[i]['w']); heap(f, h, CT[i]['par'][0] + .01 * CT[i]['lean'], (.45, 1.)[i - 2])
    if 1 <= i <= 5: [f.flat((np.hypot(X - CX - 4 - 5.2 * (j % 9 - 4) - 2 * math.sin(j + i), Y - 8 - ((j * 23 + i * 21) % 74)) < 1.1 + .5 * (j % 2)) & ~f.solid, SNOW[3 if j % 2 else 2]) for j in range(5 + 5 * i)]
    if i == 4: f.form([(CX - 36, GROUND - 98), (CX - 30, GROUND - 112), (CX - 16, GROUND - 122), (CX + 4, GROUND - 120), (CX + 14, GROUND - 106), (CX + 8, GROUND - 96), (CX - 2, GROUND - 101), (CX - 14, GROUND - 95), (CX - 26, GROUND - 100)], SNOW, 6, .1, .14); dust(f, CX - 12, GROUND - 98, 9, 40, 1., 4, SNOW)
    if i == 5: dust(f, CX, GROUND - 60, 9, 66, 1., 5, SNOW, .9); dust(f, CX, GROUND - 1, 9, 70, .8, 5, SNOW)
    if 5 <= i <= 8:                                                # the storm goes round him again, as when he was young
        hot = np.zeros((H, W)); g = lambda q, z=1.: (CX - 4 + 84 * z * math.cos(q), GROUND - 54 + 62 * z * math.sin(q))
        for k in range(4): q = 1.35 * i + k * tau / 4; L = [g(q + .24 * n, 1 + .05 * (n % 2)) for n in range(4)]; hot = np.maximum(hot, np.maximum.reduce([bolt(u, v, i * 7 + k * 5 + n, 3., 1.5 - .3 * n, 1) * (1 - .14 * n) for n, (u, v) in enumerate(zip(L, L[1:]))]))
        f.glow(hot * (~grow(f.solid)) * (Y < GROUND - 2), VOLTS); sparks(f, [(CX - 4 + (80 + 5 * (k % 3)) * math.cos(k * .55 + i * .4), GROUND - 54 + 62 * math.sin(k * .55 + i * .4), 1.4) for k in range(12)], WET)
    return f
def debris(k): return tuple((-30 - u * k * 1.6, min(-3, -v - (46 + 20 * (j % 2)) * k * (1.5 - k) + 74 * k * k), z) for j, (u, v, z) in enumerate(((22, 84, 8), (62, 66, 5), (40, 104, 6), (84, 92, 4), (54, 50, 3.6))))
HT = steps(BASE, dict(x=8, lean=12, sq=.98, head=(4, -1, .20), jaw=1.1, eyes=.2, brow=-.8, el=(-52, -80), fist=(-58, -46), fa=.5, par=(-1.2, .9, 1.), w=(20, -106), gap=(6, 11), f2=(-15, 5), spark=.6), dict(x=13, lean=17, sq=.95, head=(6, 0, .30), jaw=1.2, eyes=.1, el=(-50, -86), fist=(-54, -56), fa=.8, par=(-.95, 1., 1.), spark=1.), dict(x=11, lean=8, sq=.96, head=(3, 1, .10), jaw=.5, eyes=.6, brow=.3, el=(-54, -70), fist=(-60, -30), fa=.2, par=(-2.1, .95, 1.), f2=(-13, 0), spark=.4), dict(x=7, lean=2, sq=.96, head=(0, 2, .0), jaw=.15, eyes=.9, brow=1.1, el=(-55, -67), fist=(-60, -25), fa=0., par=(-1.95, 1., 1.), gap=(11,), spark=0.), dict(x=4, lean=0, sq=.98, brow=1., par=(-1.7, 1., 1.), gap=()), dict(x=1, sq=1., brow=.7, w=(14, -106), head=(0, 0, 0)), None)
def hurt(i):
    f = idle(0) if i == 6 else figure(**{**HT[i], 't': i / 7})
    if i < 5: hailstones(f, debris(.12 + .24 * i))
    return f
NONE = dict(body=False, melt=1., pool=1.42, wheel=(-50, -3, .5, .20))
DT = steps(BASE, dict(HT[0]), dict(HT[1]), dict(x=10, lean=6, sq=.99, head=(3, 0, .20), jaw=.6, eyes=1.1, brow=-1., el=(-54, -68), fist=(-60, -25), fa=0., gap=(6, 11), w=(12, -114), e=(46, -104), drop=(18, -132, -1.5, 1., 1.), melt=.08, spark=0., pool=1.05), dict(x=9, lean=2, sq=.95, head=(3, 1, .24), melt=.22, drop=(34, -146, -1.3, 1., 1.), w=(16, -116), jaw=.8, pool=1.12), dict(x=8, lean=-2, sq=.84, wide=1.03, head=(2, 3, .18), melt=.40, drop=(42, -140, -1.7, 1., 1.), w=(22, -118), eyes=1., pool=1.2), dict(x=7, lean=-4, sq=.68, wide=1.07, head=(1, 5, .08), melt=.58, drop=(30, -124, -2., 1., 1.), w=(28, -112), el=(-52, -56), fist=(-58, -20), jaw=.5, eyes=.8, pool=1.28), dict(x=6, lean=-6, sq=.48, wide=1.12, head=(-1, 6, .0), melt=.76, drop=(12, -104, -1.5, 1., 1.), w=(36, -96), e=(50, -84), jaw=.3, eyes=.5, pool=1.35),
    dict(x=5, lean=-6, sq=.28, wide=1.16, head=(-1, 5, -.04), melt=.92, drop=(2, -80, -1.8, 1., 1.), w=(42, -60), jaw=.05, eyes=.3, pool=1.4, wheel=(-54, -9, .4, .62)), dict(NONE, drop=(6, -54, -1.4, 1., 1.)), dict(NONE, drop=(2, -31, 1.9, 1., 1.)), dict(NONE, drop=(2, -31, 1.36, 1., 1.), pool=1.45), dict(NONE, drop=(1, -31, 1.62, 1., 1.), pool=1.45))
def death(i):                                                      # it had to happen. The parasol did all it could
    f = figure(**{**DT[min(i, len(DT) - 1)], 't': min(i, 11) / 8})
    if i < 5: hailstones(f, debris(.12 + .24 * i))
    if i in (6, 7, 8): q = (1., .7, .5)[i - 6]; [f.orb(CX - 40 + 12 * j, GROUND - 1.4, 7 * q + 1.5 * (j % 2), 3.4 * q, POOL, .22, line=POOL[1]) for j in range(8)]
    if i == 9: sparks(f, [(CX + 2 + (24 + 3 * (k % 3)) * math.cos(3.3 + k * .36), GROUND - 4 - 14 * abs(math.sin(k * .36)), 1.4) for k in range(9)], WET)
    f.gone = {11: .10, 12: .27, 13: .47, 14: .68, 15: .90, 16: 9}.get(i, 0); return f
CLIPS = dict(idle=(idle, 24), attack=(attack, 10), heavy=(heavy, 14), cast=(cast, 12), hurt=(hurt, 7), death=(death, 17)); STRIKES = dict(attack=[5], heavy=[8]); VOICE, LIGHT, BITS = 'golem', VOLTS, HAIL; HEAVY_VOICE = 'colossus_hammer'
