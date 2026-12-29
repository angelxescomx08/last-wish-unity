"""Estalactita Impaciente: she has been about to fall for four hundred years. She counts it down on her fingers, over the bucket they put there for the drip."""
import kit; CANVAS = (272, 160, 174, 138); kit.canvas(*CANVAS)
from kit import *
ICE = ramp('150f3a', '332a86', '5a55cc', '8c93f2', 'c4d2fe', 'fafcff'); STONE = ramp('1d1420', '45303a', '775750', 'a98570', 'd8b896'); PAINT = ramp('0e1838', '1e3a72', '3560a4'); GILT = ramp('6a3c10', 'd09428', 'ffe080'); PAIL = ramp('23141a', '553228', '8a5834', 'c08a4c'); HOOP = ramp('20222e', '565c70', 'a4acb8'); EYE = ramp('0a5244', '22c08a', '98ffd0', 'f2fff6'); PIT = ramp('0b0824', '1c1450')
PALETTE = ICE + STONE + PAINT + GILT + PAIL + HOOP + PIT
#  arch: what is left of the vault, from the floor to where it broke; root: where she hangs from; r: how she swings (tip to the left if > 0); k: how much she stretches; h1, e1: the hand that counts; n: fingers up; h2, e2: the hand that holds on to the pillar; crack: how far she has come loose; fall: how much of the arch has come down; split: how far apart her pieces are
BASE = dict(arch=((33., 0.), (34., -46.), (25., -80.), (0., -97.), (-33., -92.)), root=(-12., -90.), r=0., k=1., wd=1., arms=1, e1=(-36., -52.), h1=(-39., -66.), n=3., e2=(12., -58.), h2=(27., -61.), eyes=.85, brow=.6, look=(-1., .3), jaw=0., crack=.35, drop=-1., pail=(0., 0.), swing=0., fall=0., split=0., bits=(), glow=0.)
def figure(**kw):
    p = dict(BASE); p.update(kw); f = Fig(); G = lambda q: (CX + q[0], GROUND + q[1] * .95) + tuple(q[2:]); A = [G(q) for q in p['arch']]; grit = .34 * (noise(X * .42, Y * .42, 8) - .5) + .12 * (noise(X * .13, Y * .13, 6) - .5)
    # the pillar and the rib, stone by stone
    n = 13; fl = p['fall']; T = [k / n for k in range(n + 1)]; C = [curve(A, t) for t in T]; V = []
    for k in range(n + 1): a, b = C[max(0, k - 1)], C[min(n, k + 1)]; u = math.atan2(b[1] - a[1], b[0] - a[0]); V.append((math.sin(u), -math.cos(u)))
    wd = lambda k: 9.6 - .22 * k
    def block(q, k, lo):
        mx, my = sum(z[0] for z in q) / len(q), sum(z[1] for z in q) / len(q)
        if fl > 0:
            t = max(0., fl - .055 * (n - k)); w = ((k * 7) % 5 - 2) / 2; low = max(z[1] for z in q); d = min(150 * t * t, max(0, GROUND - low - 3.4 * ((k * 3) % 4) * (k < 10))); u = w * min(1.3, t * 2); c, s = math.cos(u), math.sin(u); dx = w * 13 * min(1, t * 1.6) - (8 if k > 8 else 0) * min(1, t); q = [(mx + dx + (a - mx) * c - (b - my) * s, my + d + (a - mx) * s + (b - my) * c) for a, b in q]
        m = poly(q) & (Y < GROUND + .4); f.part(m, STONE, relief(m, 4) + grit + lo, line=STONE[0])
    def stones(ks):
      for k in ks:
        w0, w1 = wd(k), wd(k + 1); j = .9 if k % 2 else 0; a, b, u, v = C[k], C[k + 1], V[k], V[k + 1]
        block([(a[0] + u[0] * (w0 + j), a[1] + u[1] * (w0 + j)), (b[0] + v[0] * (w1 + j), b[1] + v[1] * (w1 + j)), (b[0] - v[0] * w1, b[1] - v[1] * w1), (a[0] - u[0] * w0, a[1] - u[1] * w0)], k, .02 - .10 * (k % 2) - .06 * (k < 3))
    stones(range(n) if fl <= 0 else range(7))
    if fl <= 0:
        m = np.zeros((H, W), bool)                                  # a rag of the painted sky that was on the vault
        q = [(C[k][0] - V[k][0] * 6, C[k][1] - V[k][1] * 6) for k in (5, 6, 7, 8, 9, 10, 11)]; t = [(C[k][0] - V[k][0] * z, C[k][1] - V[k][1] * z) for k, z in ((11, 10.6), (10, 11), (9, 14), (8, 11), (7, 15), (6, 12), (5, 11))]; m = poly(q + t[::-1][::-1]); f.part(m, PAINT, relief(m, 3) * .9 + grit * .8, line=STONE[0]); f.stroke([(C[k][0] + V[k][0] * 10.2, C[k][1] + V[k][1] * 10.2) for k in (6, 7, 8, 9)], GILT[1], .6, inside=m)
        for k, z in ((6.2, 11.4), (7.4, 12.6), (9, 11.6)): c = curve(A, k / n); v = V[int(k + .5)]; x, y = c[0] - v[0] * z, c[1] - v[1] * z; f.flat((np.abs(X - x) + np.abs(Y - y) < 1.9) & m, GILT[1]); f.flat((np.abs(X - x) < .6) & (np.abs(Y - y) < .6) & m, GILT[2])
        stones(range(4, 12))
    x, y = A[0]; f.form([(x - 14, y, 1), (x - 13, y - 5), (x - 10.6, y - 9), (x + 10.6, y - 9), (x + 13, y - 5), (x + 14, y, 1)], STONE, 4, .06, .3, seed=3); f.stroke([(x - 12, y - 5), (x + 12, y - 5)], STONE[1], .8)
    # she
    rx, ry = G(p['root']); r, kk, ww = p['r'], p['k'] * .955, p['wd']; c, s = math.cos(r), math.sin(r); K = lambda *L: [(rx + q[0] * ww * c - q[1] * kk * s, min(GROUND + .4, ry + q[0] * ww * s + q[1] * kk * c)) + tuple(q[2:]) for q in L]
    lx, ly = ((X - rx) * c + (Y - ry) * s) / ww, (-(X - rx) * s + (Y - ry) * c) / kk; rings = .13 * np.sin(ly * .92 + .035 * lx * lx * .5 + 1.4 * np.sin(lx * .3)) + .16 * (noise(lx * .5, ly * .07, 7) - .5) + p['glow'] * .22 - .10 - .012 * lx - .10 * np.clip(ly / 77, 0, 1)
    def frost(q, lo, R): m = ring(K(*q)) & (Y < GROUND + .4); f.part(m, ICE, relief(m, R) + rings + lo, line=ICE[0]); return m
    def arm(sh, e, h, lo, fingers, up):
        a, b, d = K(sh)[0], G(e), G(h); f.limb([a, ((a[0] + b[0]) / 2, (a[1] + b[1]) / 2 + 1), b, ((b[0] + d[0]) / 2, (b[1] + d[1]) / 2), d], (4., 3.2, 2.9, 2.4, 2.6), ICE, lo, n=40); f.form([(b[0] - 2.6, b[1] - 1), (b[0] + (3 if up else 0), b[1] + 7, 1), (b[0] + 2.8, b[1] - 1)], ICE, 2, lo + .1)
        u = math.atan2(d[1] - b[1], d[0] - b[0])
        for z, l, o in fingers: g = u + z; t = (d[0] + math.cos(g) * l, d[1] + math.sin(g) * l); m = poly([(d[0] - math.sin(g) * 1.9, d[1] + math.cos(g) * 1.9), t, (d[0] + math.sin(g) * 1.9, d[1] - math.cos(g) * 1.9)]); f.part(m, ICE, .70 + lo + .02 * (d[1] - Y), line=ICE[0])
        f.orb(d[0], d[1], 3.5, 3.4, ICE, lo + .06)
    for q, lo in ((((8, -3), (22, -2), (21, 9), (17.4, 30, 1), (12, 12)), -.14), (((-22, -2), (-8, -3), (-12, 14), (-17, 37, 1), (-22, 12)), -.06)) if p['split'] <= 0 else (): frost(q, lo, 4)
    back = r < -.3 and p['arms']; hold = lambda: arm((13, 10), p['e2'], p['h2'], -.04, ((-1.1, 6, 0), (-.5, 7, 0), (.1, 7, 0)), False)
    if back: hold()
    body = frost(((-19, -4), (0, -7), (18, -4), (18, 8), (14.6, 24), (11.6, 40), (6.4, 58), (.8, 77, 1), (-5.4, 59), (-11, 42), (-15.4, 25), (-19.6, 9)), .03, 9)
    for q in (((-9, 48), (-4, 60), (-.6, 71)), ((5, 47), (3, 58), (.8, 68))): f.stroke(K(*q), ICE[4], .6, inside=body)
    f.stroke(K((-14, 8), (-13, 20), (-10.5, 33)), ICE[5], .9, inside=body); f.stroke(K((13.6, 12), (11.6, 28), (8.6, 42)), ICE[1], .9, inside=body)
    # face: she has run out of patience
    j = p['jaw'] * 6
    if j > .7:
        f.flat(ring(K((-9, 40), (-1.6, 38.4), (6, 40), (4.4, 42 + j), (-1.4, 44 + j), (-7.4, 42 + j))) & body, PIT[0]); f.teeth(K((-7.6, 39.6))[0], K((5, 39.6))[0], 4, 3., ICE, .95); f.teeth(K((-6, 42 + j))[0], K((3.4, 42 + j))[0], 3, -2.2, ICE, .8)
    else: f.stroke(K((-8.4, 43.6), (-5, 41), (-1.4, 42), (2, 40.6), (5.4, 43)), PIT[0], .9); f.stroke(K((-7, 45.4), (-2, 44), (3, 45)), ICE[4], .5)
    for x, w, z in ((-8.4, 4., 1), (4.4, 4.8, -1)):
        q = K((x, 27))[0]; f.flat((np.hypot((X - q[0]) / (w + 1.3), (Y - q[1]) / (1.6 + 3.8 * min(1.1, p['eyes']))) < 1), PIT[0])
        if p['eyes'] > .1: f.eye(q[0], q[1], w, 4.3, EYE, p['eyes'], .22 * z * p['brow'] + r * .4, PIT[0], look=p['look']); f.flat((np.abs(X - q[0] - p['look'][0] * 1.5) < 1.1) & (np.abs(Y - q[1] - p['look'][1] * 2.2) < 1.8 * min(1, p['eyes'])), PIT[0])
        b = 3.2 * p['brow']; L = K((x - z * (w + 2.4), 20.4 - b * .5), (x, 20.4 + b * .15), (x + z * (w + 1.6), 21 + b)); f.limb(L, (1.2, 2.1, 1.7), ICE, .30, n=24)
    f.form(K((-4.6, 30), (-1.4, 31), (-2, 37), (-5, 39.4, 1), (-6.2, 35)), ICE, 2, .2)
    # where it is giving way
    ck = p['crack']
    for q in (((-19, 2), (-12, 5), (-8, 2), (-2, 7), (4, 3), (10, 7), (18, 3)), ((-8, 2), (-10, 10), (-6, 15)), ((10, 7), (8, 13), (11, 18), (8, 22)), ((-2, 7), (0, 13), (-1, 18)), ((-6, 15), (-13, 22), (-12, 31), (-15, 36)), ((8, 22), (12, 32), (7, 40), (9, 48)), ((-1, 47), (2, 54), (-1, 62)))[:1 + int(ck * 6.01)]:
        L = K(*q); [f.stroke([a, b], PIT[1], .55 + .5 * ck, inside=body, n=12) for a, b in zip(L, L[1:])]
        if p['glow'] > .1: h = np.zeros((H, W)); [np.maximum(h, tube([a, b], (.7, .7), 12)[0] * (.35 + .6 * p['glow']), out=h) for a, b in zip(L, L[1:])]; f.glow(h * body, EYE)
    if p['split'] > 0: slices(f, body, lx, ly, p['split'])
    if fl > 0: stones(range(7, n))
    if p['arms'] and not back: hold()
    N = p['n']
    if p['arms']: arm((-16, 11), p['e1'], p['h1'], .08, [(z, 3 + 8.6 * min(1, max(0, N - k)), 0) for k, z in enumerate((-.62, .0, .62))], True)
    # the pail
    x, y = CX - 12 + p['pail'][0], GROUND; u = p['pail'][1]; c2, s2 = math.cos(u), math.sin(u); Q = lambda *L: [(x + a * c2 - b * s2 + 7 * s2, min(y + .4, y + a * s2 + b * c2 - 7 * abs(s2))) for a, b in L]
    ps = p['swing']; f.stroke(Q((-9.6, -12), (-6 + ps, -4 - 1.5 * abs(ps)), (3 + ps, -3), (9.6, -12)), HOOP[2], .6, inside=np.ones((H, W), bool)) if False else None
    m = poly(Q((-10, -13), (10, -13), (7.6, 0), (-7.6, 0))); f.part(m, PAIL, .62 - .028 * (X - x) + .10 * np.sin((X - x) * 1.35) + grit * .5); e = Q((0, -13))[0]; eu, ev = (X - e[0]) * c2 + (Y - e[1]) * s2, -(X - e[0]) * s2 + (Y - e[1]) * c2; f.part(np.hypot(eu / 10.4, ev / 2.7) < 1, PAIL, .85); f.flat(np.hypot(eu / 8.6, ev / 1.7) < 1, PAIL[0])
    if abs(u) < .2: f.ink(np.hypot(eu / 7.6, (ev - .4) / 1.1) < 1, ICE, .72 + .05 * eu)
    for z in (-9.4, -3.4): f.stroke(Q((-9.4 + (z + 9.4) * .2, z), (0, z + .8), (9.4 - (z + 9.4) * .2, z)), HOOP[1], 1.); f.stroke(Q((-8 + (z + 9.4) * .2, z - .2), (-3, z + .4)), HOOP[2], .6)
    if p['drop'] >= 0:
        d = p['drop']; t = K((.8, 77))[0]; yy = t[1] + 1.6 + max(0, d - .4) * 14
        if d < .4: f.glow((np.hypot((X - t[0]) / (.6 + 2.4 * d), (Y - t[1] - 1) / (.8 + 4 * d)) < 1) * .8, DRIP)
        elif d < 1: f.glow((np.hypot((X - t[0]) / 1.3, (Y - yy) / 1.9) < 1) * .8, DRIP)
        else: sparks(f, [(t[0] - 4 * (d - .6), GROUND - 15 - 7 * (d - 1) * 2.4, .9), (t[0] + 5 * (d - .6), GROUND - 15 - 5 * (d - 1) * 2.4, .9)], DRIP)
    for x, y, z, w in p['bits']: f.orb(CX + x, min(GROUND - z * .7, GROUND + y), z, z * .86, STONE if w else ICE, .08)
    f.p = p; return f
DRIP = ramp('4a46c0', '8c93f2', 'cfe0ff', 'ffffff')
def slices(f, m, lx, ly, k):                                       # ice breaks across: the point stays nailed to the floor and the rest slides off it
    rgb = f.rgb.copy(); f.solid &= ~m; f.lit &= ~m; q = ly + .35 * lx + 2.5 * np.sin(lx * .6)
    for a, b, d, w in ((-20, 13, -30, -.9), (13, 31, 24, .8), (31, 50, -15, -.6), (50, 99, 2, .10)):
        g = m & (q >= a) & (q < b); ys, xs = np.where(g)
        if not len(ys): continue
        cx, cy = xs.mean(), ys.mean(); t = min(1.25, k * (1.2 if d < 0 else 1.)); u = w * min(1, t); c, s = math.cos(u), math.sin(u); low = max((xs - cx) * s + (ys - cy) * c) + cy; x, y = cx + d * min(1, t), cy + min(150 * max(0, t - .15) ** 2, max(0, GROUND - low - .4)); i, j = np.round(cx + (X - x) * c + (Y - y) * s).astype(int), np.round(cy - (X - x) * s + (Y - y) * c).astype(int); i, j = np.clip(i, 0, W - 1), np.clip(j, 0, H - 1); e = g[j, i] & (Y < GROUND + .4)
        f.rgb[grow(e) & ~e & f.solid] = ICE[0]; f.rgb[e] = rgb[j, i][e]; f.solid |= e; f.lit &= ~e
        if k > .05: o = e & ~np.roll(e, 1, 0); f.rgb[o] = ICE[5]; f.rgb[e & ~np.roll(e, -1, 0)] = ICE[1]
def idle(i):                                                       # three, two, one... and she looks up, and there she still is, and begins again
    t, b, l, l2, l3 = sway(i); n = 3 - ease((i - 4) / 2) - ease((i - 9) / 2) - ease((i - 14) / 2) + 3 * ease((i - 20) / 2.5); tap = .06 * math.sin(tau * 4 * t) * (i < 15); up = {16: .5, 17: 1., 18: 1., 19: 1., 20: .5}.get(i, 0)
    return figure(root=(-12 + .3 * l, -90 - .5 * b), r=.035 * l2, k=1 + .012 * b, arch=((33, 0), (34, -46), (25, -80 - .3 * b), (0 + .4 * l, -97 - .5 * b), (-33 + .6 * l, -92 - .7 * b)), n=n, e1=(-36 - .4 * l2, -52 + .5 * l3), h1=(-39 + .5 * l3, -66 + .6 * l2 + 1.2 * math.sin(tau * 2 * t)), h2=(27, -61 + 8 * tap), eyes={7: .4, 8: .08, 12: .5}.get(i, .85 + .2 * up), brow=.6 - .8 * up, look=(-1 + 1.2 * up, .3 - 1.1 * up), crack=.35 + .3 * up, drop={2: .1, 3: .2, 4: .3, 5: .39, 6: .8, 7: 1.2}.get(i, -1.))
AT = steps(BASE, None, dict(arch=((33, 0), (35, -46), (28, -80), (4, -98), (-28, -96)), root=(-7, -93), r=-.13, n=2, brow=1., e1=(-32, -56), h1=(-33, -71), crack=.5), dict(arch=((33, 0), (36, -46), (31, -81), (9, -99), (-22, -101)), root=(-1, -98), r=-.34, n=1, e1=(-24, -66), h1=(-29, -81), e2=(20, -64), h2=(31, -72), crack=.65, eyes=1., look=(-1.2, .2)), dict(arch=((33, 0), (38, -46), (36, -82), (17, -102), (-12, -108)), root=(8, -104), r=-.56, k=.97, n=0, e1=(-17, -84), h1=(-24, -99), e2=(30, -70), h2=(36, -82), jaw=.5, crack=.8, pail=(0, .10)),
    dict(arch=((33, 0), (31, -46), (13, -80), (-16, -94), (-48, -88)), root=(-28, -92), r=.40, k=1.05, n=3, e1=(-58, -84), h1=(-66, -98), e2=(2, -70), h2=(24, -64), jaw=1., eyes=1.1, pail=(2, -.30), bits=((-6, -96, 2., 1), (14, -84, 1.6, 1))), dict(arch=((33, 0), (24, -42), (0, -68), (-30, -76), (-59, -63)), root=(-41, -66), r=.80, k=1.10, wd=1.04, e1=(-72, -76), h1=(-86, -84), e2=(-4, -46), h2=(14, -54), jaw=1.15, brow=1.2, pail=(5, .35), bits=((-20, -82, 2.4, 1), (4, -64, 1.8, 1), (-52, -70, 1.6, 1))), dict(k=1.08, jaw=.7, h1=(-84, -80), pail=(3, -.12), bits=((-24, -40, 2.4, 1), (8, -30, 1.8, 1), (-58, -44, 1.6, 1)), brow=1.),
    dict(arch=((33, 0), (30, -45), (13, -77), (-14, -92), (-44, -85)), root=(-24, -86), r=.32, k=1., wd=1., e1=(-50, -58), h1=(-58, -70), n=2, e2=(4, -56), h2=(25, -60), jaw=.2, eyes=.85, crack=.6, pail=(1, .05), bits=((-26, -1, 2.4, 1), (10, -1, 1.8, 1))), dict(arch=((33, 0), (35, -46), (27, -80), (3, -97), (-29, -94)), root=(-8, -91), r=-.12, e1=(-33, -53), h1=(-35, -67), e2=(15, -58), h2=(27, -61), jaw=0., crack=.45, pail=(0, 0), n=3, bits=()), dict(arch=BASE['arch'], root=(-12.6, -90), r=.05, e1=BASE['e1'], h1=(-39, -65), e2=BASE['e2'], crack=.35, brow=.7))
def attack(i):
    f = idle(0) if i == 0 else figure(**AT[i])
    if i in (4, 5):
        for k in range(3): sweep(f, CX - 16, GROUND - 92, 88 + 5 * k, *((1.35, 2.05) if i == 4 else (1.6, 2.28)), 3., (.8, .6)[i - 4], DRIP)
    if i in (5, 6):
        x = CX - 101
        for a, h, w in ((-.95, 22, 3.6), (-.5, 31, 4.2), (.12, 26, 3.8), (.62, 20, 3.4)) if i == 5 else ((-1.0, 19, 3.4), (-.55, 25, 4.), (.62, 17, 3.2)): f.part(poly([(x + 14 * a - w, GROUND + .4), (x + 14 * a + w, GROUND + .4), (x + 14 * a + h * math.sin(a), GROUND - h * math.cos(a))]) & ~f.solid, ICE, .62 + .3 * (X < x + 14 * a + (GROUND - Y) * math.tan(a)), line=ICE[0])
        if i == 5: f.glow(blast(x, GROUND - 6, 17, 1., 3, .8) * (~f.solid), DRIP)
        dust(f, x, GROUND - 1, 8, 20 + 6 * (i - 5), 1.1 - .4 * (i - 5), 2)
    return f
CT = steps(BASE, None, dict(root=(-12, -91), n=1.5, look=(0., -.8), brow=0., crack=.5, h1=(-38, -72), e1=(-38, -56)), dict(e1=(-42, -72), h1=(-34, -90), n=1, e2=(14, -66), h2=(24, -74), look=(.2, -.9), eyes=1., crack=.6), dict(root=(-12, -88), k=.95, h1=(-33, -93), eyes=.08, brow=1., n=.4, crack=.7, glow=.3), dict(root=(-10, -91), r=-.07, k=1.03, jaw=1., eyes=1.15, look=(-1, .2), brow=1.2, crack=1., glow=1., bits=((-26, -76, 1.8, 1), (8, -72, 1.5, 1))), dict(root=(-14, -90), r=.08, k=1., bits=((-28, -54, 1.8, 1), (9, -50, 1.5, 1), (-4, -84, 2., 1))), dict(root=(-10, -91), r=-.07, k=1.02, bits=((-29, -26, 1.8, 1), (10, -22, 1.5, 1), (-46, -80, 1.7, 1))), dict(root=(-14, -90), r=.06, k=1., glow=.8, bits=((-30, -1, 1.8, 1), (11, -1, 1.5, 1), (-47, -44, 1.7, 1))), dict(root=(-11, -90), r=-.03, jaw=.6, glow=.5, crack=.85, bits=((-48, -8, 1.7, 1), (12, -1, 1.5, 1))), dict(root=(-12, -90), r=.02, jaw=.1, glow=.1, crack=.6, eyes=.6, brow=.3, e1=(-39, -58), h1=(-38, -74), n=1.5, e2=BASE['e2'], h2=BASE['h2'], bits=()), dict(r=0., jaw=0., glow=0., crack=.42, eyes=.8, brow=.5, e1=(-36, -53), h1=(-39, -67), n=2.6), None)
def cast(i):
    if i in (0, 11): return idle(0)
    f = figure(**CT[i])
    if 4 <= i <= 8:                                                # the whole ceiling hears it
        for n in range(3): d = 30 + 15 * n + 5 * (i - 4); e = np.hypot(X - CX + 12, (Y - GROUND + 84) * 1.05); an = np.arctan2(Y - GROUND + 84, X - CX + 12); f.glow(np.where((np.abs(e - d + 2.4 * np.abs(((an * 6) % 2) - 1)) < 1.1) & (np.cos(an) < .25) & (np.sin(an) > -.55), (.8 - .2 * n) * (1 - .12 * (i - 4)), 0) * (~f.solid), EYE)
    return f
HT = steps(BASE, dict(arch=((33, 0), (36, -46), (30, -81), (7, -98), (-25, -98)), root=(-4, -94), r=-.36, eyes=.1, brow=-.8, jaw=1., e1=(-28, -84), h1=(-40, -96), n=3, e2=(24, -76), h2=(35, -88), crack=.7, pail=(0, .12), bits=((-30, -56, 2.2, 0), (-38, -66, 1.6, 0), (-22, -98, 1.8, 1))), dict(arch=((33, 0), (38, -46), (35, -82), (14, -101), (-17, -105)), root=(5, -100), r=-.58, h1=(-34, -106), e1=(-20, -92), h2=(46, -96), e2=(34, -86), pail=(0, .2), bits=((-42, -52, 2.2, 0), (-54, -62, 1.6, 0), (-30, -84, 1.8, 1))), dict(arch=((33, 0), (34, -46), (25, -80), (0, -96), (-33, -91)), root=(-13, -90), r=-.10, eyes=.5, jaw=.4, e1=(-36, -62), h1=(-44, -74), e2=(14, -62), h2=(26, -66), pail=(0, -.1), bits=((-52, -26, 2.2, 0), (-66, -32, 1.6, 0), (-34, -40, 1.8, 1))), dict(arch=((33, 0), (33, -46), (22, -79), (-4, -95), (-37, -89)), root=(-16, -88), r=.16, eyes=.8, brow=1., jaw=.1, h1=(-46, -66), e1=(-42, -52), e2=BASE['e2'], h2=BASE['h2'], n=2, crack=.55, pail=(0, 0), bits=((-56, -1, 2.2, 0), (-72, -1, 1.6, 0), (-36, -1, 1.8, 1))), dict(arch=BASE['arch'], root=(-11, -90), r=-.06, h1=(-38, -66), e1=(-35, -52), n=2.6, crack=.45, bits=((-57, -1, 2., 0), (-73, -1, 1.4, 0))), dict(root=(-12, -90), r=.02, brow=.7, n=3, crack=.35, bits=()), None)
def hurt(i): return idle(0) if i == 6 else figure(**HT[i])
DT = steps(BASE, dict(HT[0]), dict(HT[1]), dict(HT[2], crack=1., eyes=1.1, brow=-.8, look=(0, -.9)), dict(root=(-12, -87), r=0., crack=1., glow=.6, eyes=1.2, jaw=.6, e1=(-40, -80), h1=(-48, -96), e2=(12, -80), h2=(20, -96), n=3, bits=((-34, -80, 2., 1), (10, -84, 1.6, 1))), dict(root=(-12, -74.6), k=.97, wd=1.05, arch=((33, 0), (35, -47), (27, -83), (3, -101), (-30, -99)), look=(-.6, .6), jaw=1., glow=0., pail=(-26, -1.35), h1=(-46, -88), h2=(20, -90), bits=((-38, -14, 2., 1), (22, -10, 1.6, 1), (-2, -10, 1.8, 0))), dict(root=(-12, -76), k=.99, wd=1., arch=BASE['arch'], jaw=0., eyes=.45, brow=-1., look=(-.8, .2), e1=(-34, -46), h1=(-24, -38), n=.6, e2=(12, -48), h2=(3, -38), pail=(-32, -1.5), bits=()),
    dict(eyes=1.1, brow=-.6, look=(.4, -1.), fall=.13, e1=(-38, -66), h1=(-44, -82), n=3, e2=(16, -62), h2=(22, -78), bits=((-20, -98, 1.8, 1), (8, -80, 2., 1))), dict(fall=.45, eyes=.1, jaw=.8, r=.04, bits=((-30, -40, 1.8, 1), (18, -30, 2., 1))), dict(fall=.85, split=.45, arms=0, bits=((-44, -20, 2.2, 0), (24, -26, 2., 0), (-26, -48, 1.8, 0))), dict(fall=1.2, split=.85, bits=((-56, -1, 2.2, 0), (32, -1, 2., 0), (-34, -1, 1.8, 0))), dict(fall=1.5, split=1.2))
def death(i):
    f = figure(**DT[min(i, len(DT) - 1)])
    if i == 4: f.glow(blast(CX - 12, GROUND - 4, 15, .9, 3, .6) * (~f.solid), DRIP); dust(f, CX - 10, GROUND - 1, 8, 26, 1., 2)
    if i in (7, 8, 9): dust(f, CX + 2, GROUND - 1, 11, 38 + 4 * (i - 7), 1.4 - .3 * (i - 7), 3)
    f.gone = {11: .10, 12: .27, 13: .47, 14: .68, 15: .90, 16: 9}.get(i, 0); return f
CLIPS = dict(idle=(idle, 24), attack=(attack, 10), cast=(cast, 12), hurt=(hurt, 7), death=(death, 17)); STRIKES = dict(attack=[5]); VOICE, LIGHT, BITS = 'shard', EYE, ICE
