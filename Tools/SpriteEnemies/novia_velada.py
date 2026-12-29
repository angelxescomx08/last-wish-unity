"""Novia Velada: left at the altar a hundred years ago. She still has the bouquet, the train, the tin cans and the last word."""
import kit; CANVAS = (300, 166, 164, 146); kit.canvas(*CANVAS)
from kit import *
LACE = ramp('24182a', '5c4256', '9c8088', 'd2b8ae', 'f0dfcc', 'fffaf0'); VEIL = ramp('35304f', '665f88', 'a29ec0', 'dcdaec'); SKIN = ramp('272136', '56536c', '8f9490', 'c4ccb4', 'e9f0d6'); HAIR = ramp('1a0916', '46102a', '862232', 'c04a34', 'ea8a4e'); ROSE = ramp('30081c', '7c1230', 'c82c44', 'ff7a74'); LEAF = ramp('1a2018', '45542a', '8a8c3e'); TIN = ramp('1c1f2c', '535a6e', '9ca6b2', 'e6eeee'); WRATH = ramp('5c0a20', 'd02038', 'ff6a5a', 'ffe0c8')
PALETTE = LACE + VEIL + SKIN + HAIR + ROSE + LEAF + TIN
#  hd: head (offset, turn); e, h, ba: elbow and fist of the arm of the flowers, and where the flowers point; e2, h2: the other arm, fist on the hip; hem, tr: how the front of the skirt and the train trail; vl: how the veil flies; foot: the toe that taps; cov: how much the veil covers; cans: how high the cans jump; pet: petals in the air
BASE = dict(x=0., y=0., lean=0., sq=1., wide=1., hd=(0., 0., 0.), e=(-23., -58.), h=(-30., -52.), ba=-1.95, e2=(13., -57.), h2=(1., -49.), hem=0., tr=0., vl=0., foot=0., cov=0., cans=0., pet=(), eyes=.85, brow=.6, jaw=.0, t=0., back=0, loss=0., arms=1)
def figure(**kw):
    p = dict(BASE); p.update(kw); f = Fig(); at = bend(p['x'], p['y'], p['lean'], p['sq'], p['wide'], tall=84.); P = lambda *L: [at(q) for q in L]; t = p['t']; w = lambda k, a=1.5: a * math.sin(tau * (t + k)); hm, tr, vl = p['hem'], p['tr'], p['vl']
    S = lambda x, y: (x + (hm * max(0, (y + 50) / 50) ** 1.4 if x < 12 else hm * .3 + tr * max(0, (x - 12) / 40)), y - (abs(tr) * .10 * max(0, (x - 20) / 30) if x > 20 else 0)); D = lambda *L: [at(S(*q[:2]) + tuple(q[2:])) for q in L]
    # what somebody tied to her train, for a laugh, a century ago
    a = D((40, -3))[0]
    for k, (dx, r_) in enumerate(((10.5, .18), (22, 1.3))):
        up = p['cans'] * (6 + 5 * ((k * 2 + 1) % 3)) * abs(math.sin(t * 9 + k)); x, y = a[0] + dx + .2 * tr, GROUND - 4.8 - up; r = r_ + p['cans'] * (k + 1) * .6; c, s = math.cos(r), math.sin(r); C = lambda *L: [(x + u * c - v * s, min(GROUND + .4, y + u * s + v * c)) for u, v in L]
        f.stroke([a, ((a[0] + x) / 2, min(GROUND - .5, (a[1] + y) / 2 + 2)), (x, y)], LACE[2], .5, inside=np.ones((H, W), bool)); f.form(C((-4.2, -4.6), (4.2, -4.6), (4.2, 4.8), (-4.2, 4.8)), TIN, 4, .12, soft=False); f.form(C((-4.2, -5.2), (0, -6.4), (4.2, -5.2), (4, -3.8), (0, -3), (-4, -3.8)), TIN, 2, .22); f.form(C((-4.4, -1), (4.4, -1), (4.4, 2.8), (-4.4, 2.8)), (ROSE, LEAF)[k], 3, .05, soft=False)
    # veil, thrown back: from the comb to the floor
    hx_, hy_, hr = -8 + p['hd'][0], -80 + p['hd'][1], p['hd'][2]; hd = about((hx_, hy_), hr); K = lambda *L: P(*[hd((hx_ + q[0], hy_ + q[1]) + tuple(q[2:])) for q in L])
    if p['cov'] < .98:
        top = K((2, -12), (9, -9), (11, 0)); f.form([top[0], *P((18 + 5 * vl, -84 + 4 * vl), (27 + 12 * vl + w(.1), -64 - 4 * vl), (32 + 18 * vl + w(.2, 2), -42 - 9 * vl), (37 + 22 * vl + w(.3, 2.4), -22 - 13 * vl), (43 + 22 * vl + w(.4, 2.6), -8 - 14 * vl, 1), (36 + 18 * vl + w(.45, 2.4), -10 - 10 * vl), (30 + 14 * vl + w(.5, 2), -3 - 10 * vl, 1), (24 + 8 * vl, -14 - 4 * vl), (16 + 2 * vl, -30), (9, -56)), top[2]], VEIL, 8, -.08, .1)
        for x0, x1, x2, c in ((12, 22, 30, 1), (15, 27, 38, 3), (18, 30, 44, 1)): f.stroke(P((x0, -72), (x1 + 8 * vl, -46 - 3 * vl), (x2 + 18 * vl + w(.35, 2), -14 - 11 * vl)), VEIL[c], .7)
        for k in range(7): q = curve(P((21 + 6 * vl, -80 + 3 * vl), (30 + 16 * vl + w(.2, 2), -46 - 7 * vl), (41 + 22 * vl + w(.4, 2.4), -12 - 13 * vl)), k / 6.); f.flat((np.abs(X - q[0] + 2.4) < 1.1) & (np.abs(Y - q[1]) < 1.1), VEIL[3])
    def bouquet(h, u):                                            # dead roses, live thorns
        n = (-u[1], u[0]); F = lambda k, z=0.: (h[0] + u[0] * k + n[0] * z, min(GROUND - .6, h[1] + u[1] * k + n[1] * z)); g = 1 - .5 * p['loss']
        for z in (-2.4, 0, 2.4): f.limb([F(-11 - abs(z), z * 1.9), F(-1, z * .6), F(8, z * 1.6)], (1., 1.2, 1.), LEAF, .05, n=16)
        for k, z in ((-7, 4.4), (-5, -4.2), (-9, -1.6)): q = F(k, z * .7); f.stroke([q, F(k + 1.4, z * 1.5)], LEAF[2], .5, inside=np.ones((H, W), bool))
        f.form([F(2, -2), F(5, -9), F(9, -12.6), F(10.6, -8), F(12, -4), F(12, 4), F(10.6, 8), F(9, 12.6), F(5, 9), F(2, 2)], LACE, 3, .0); [f.stroke([F(3, z * .3), F(10, z)], LACE[1], .5) for z in (-7, -2.4, 2.4, 7)]
        for z in (-1, 1): f.form([F(9, 7 * z), F(12, 13.4 * z), F(18, 15 * z, ) + (1,), F(17, 9 * z), F(13, 5 * z)], LEAF, 2, .04)
        for k, (a_, b_, r) in enumerate(((13.4, 6.6, 4.6), (13.4, -6.4, 4.6), (18.5, .4, 4.8), (10, .2, 5.), (8, 8.4, 3.4), (8.4, -8.2, 3.2))):
            if k >= 6 - 3 * p['loss']: continue
            q = F(a_, b_); f.orb(q[0], q[1], r * g, r * g, ROSE if k not in (1, 4) else HAIR, .02 if k not in (1, 4) else -.12); f.stroke([(q[0] - r * .5, q[1] - r * .1), (q[0], q[1] - r * .5), (q[0] + r * .45, q[1] + r * .05), (q[0], q[1] + r * .4)], ROSE[0], .55); f.flat((np.abs(X - q[0] + r * .35) < .7) & (np.abs(Y - q[1] + r * .55) < .7), ROSE[3])
        f.limb([F(-3, -2.6), F(-2.6, 2.6)], (1.6, 1.6), ROSE, .0, n=8)
    def glove(E, H, sh, lo, puff=True):                           # leg-of-mutton sleeve, and a long glove
        s0, e, h = at(sh), at(E), at(H); L = math.hypot(h[0] - e[0], h[1] - e[1]) or 1; u = ((h[0] - e[0]) / L, (h[1] - e[1]) / L); f.limb([((s0[0] + e[0]) / 2, (s0[1] + e[1]) / 2), e, (h[0] - u[0] * 2, h[1] - u[1] * 2)], (3.8, 3.4, 2.4), LACE, lo + .12, n=26)
        q = (e[0] * .8 + s0[0] * .2, e[1] * .8 + s0[1] * .2); f.stroke([(q[0] - 3, q[1] - 2), (q[0] + 2, q[1] + 3)], LACE[1], .7)
        if puff: f.orb((s0[0] * .62 + e[0] * .38), (s0[1] * .62 + e[1] * .38), 8.6, 7.6, LACE, lo + .04, math.atan2(e[1] - s0[1], e[0] - s0[0])); m = (s0[0] * .62 + e[0] * .38, s0[1] * .62 + e[1] * .38); a_ = math.atan2(e[1] - s0[1], e[0] - s0[0]); [f.stroke([(m[0] + math.cos(a_) * 6 - math.sin(a_) * z * .5, m[1] + math.sin(a_) * 6 + math.cos(a_) * z * .5), (m[0] - math.sin(a_) * z, m[1] + math.cos(a_) * z), (m[0] - math.cos(a_) * 5 - math.sin(a_) * z * .7, m[1] - math.sin(a_) * 5 + math.cos(a_) * z * .7)], LACE[1], .6) for z in (-3.4, 1.4)]
        f.orb(h[0], h[1], 3.8, 3.4, LACE, lo + .16); [f.stroke([(h[0] - 3 + k * 2, h[1] - .5), (h[0] - 2.4 + k * 2, h[1] + 2.6)], LACE[1], .45) for k in range(3)]; return h
    def flowers(): h = at(p['h']); bouquet(h, (math.cos(p['ba']), math.sin(p['ba']))); glove(p['e'], p['h'], (-11, -66), -.02)
    if p['arms']: flowers()
    # the boot that taps
    q = D((-22, 0))[0]; z = p['foot']; f.form([(q[0] + 6, GROUND - 6), (q[0] + 8, GROUND + .4), (q[0] - 1, GROUND + .4), (q[0] - 8, GROUND - .4 - 4 * z), (q[0] - 8.4, GROUND - 2.4 - 4.6 * z), (q[0] - 2, GROUND - 5 - 2 * z)], HAIR, 2, -.05)
    # skirt: tight in front, all of it thrown back into the train
    m = f.form(D((-9, -52), (-14, -40), (-19, -24), (-24, -8), (-26, -1, 1), (-10, .4), (8, .4), (26, .4), (40, .6), (47, -1.4, 1), (37, -6), (30, -15), (25, -28), (22, -42), (14, -50), (4, -53)), LACE, 12, -.05, .05)
    for a, b, c, d, k in (((-5, -48), (-10, -28), (-14, -12), (-17, -1), 1), ((0, -46), (-2, -28), (-4, -12), (-5, 0), 1), ((5, -44), (8, -26), (10, -10), (12, 0), 2), ((10, -40), (16, -22), (21, -8), (26, -.5), 1), ((14, -38), (21, -22), (29, -8), (39, -1), 1)): f.stroke(D(a, b, c, d), LACE[k], 1.); f.stroke([(x + 1.6, y + .4) for x, y in D(a, b, c, d)], LACE[4], .55)
    hem = [(-25, -3), (-21, -6), (-16, -3), (-11, -6), (-6, -3), (-1, -6), (4, -3), (9, -6), (14, -3), (20, -6), (26, -3), (32, -5), (38, -2.4), (45, -1.6)]; f.stroke(D(*hem), LACE[1], .7); f.stroke([(x, y + 1.6) for x, y in D(*hem)], LACE[5], .6)
    # overskirt, gathered in swags towards the bow of the bustle
    f.form(D((-10, -52), (-16, -40), (-19, -30), (-14, -25.6), (-10, -29), (-5, -23.6), (0, -28), (6, -23), (11, -28), (18, -25), (23, -31), (23, -42), (15, -51), (4, -53)), LACE, 6, .10, .05)
    for a, b, c in (((12, -47), (-2, -38), (-16, -33)), ((14, -45), (4, -33), (-8, -28)), ((15, -44), (12, -34), (4, -26)), ((17, -44), (19, -36), (16, -28))): f.stroke(D(a, b, c), LACE[2], .8); f.stroke([(x + .4, y + 1.6) for x, y in D(a, b, c)], LACE[5], .5)
    for q in D((-14, -26.4), (-5, -24.6), (6, -24), (18, -26)): f.orb(q[0], q[1], 1.9, 1.8, ROSE, .1)
    for q, r in ((D((-9, -13))[0], 1.3), (D((21, -13))[0], 1.6), (D((23, -10))[0], .8)): f.flat(np.hypot((X - q[0]) / 1.2, Y - q[1]) < r, LACE[0])            # moths have been faithful to her
    # bow of the bustle
    f.form(D((13, -49), (20, -58), (28, -56), (25, -48), (17, -46)), ROSE, 3, .0); f.form(D((13, -48), (22, -44), (29, -36), (24, -34), (17, -41)), ROSE, 3, -.10); f.orb(*D((15, -48))[0], 3., 2.8, ROSE, .08); f.stroke(D((17, -50), (22, -53)), ROSE[0], .6)
    # bodice
    f.form(P((-9, -71), (-16, -65), (-17.6, -58.6), (-12, -53), (-10, -49.4), (-1, -47.6), (6, -50.4), (7, -57), (6, -66), (0, -72)), LACE, 7, .06); f.form(P((-10, -50), (-2, -48), (6, -51), (6, -53.6), (-2, -50.8), (-10.4, -53)), ROSE, 2, .05)
    f.stroke(P((-10, -70), (-9.6, -60), (-6, -50)), LACE[1], .7); f.stroke(P((-1, -70), (1, -60), (0, -50)), LACE[2], .7)
    for k in range(4): q = P((-10.4 + k * .9, -66 + k * 4))[0]; f.flat((np.abs(X - q[0]) < .8) & (np.abs(Y - q[1]) < .8), LACE[5]); f.flat((np.abs(X - q[0]) < .8) & (np.abs(Y - q[1] - 1.4) < .5), LACE[1])
    # neck, face and hair
    f.limb([at((-4, -69)), K((1, 6))[0]], (3.8, 3.6), SKIN, -.16, n=12); f.form(P((-9, -73), (-3, -75), (3, -72.6), (3, -69), (-4, -68), (-9.4, -69.6)), LACE, 2, .10)
    f.form(K((-2, -9), (8, -12), (14, -5), (13, 5), (8, 11), (3, 8), (2, -2)), HAIR, 5, -.06)
    j = p['jaw']; h = f.form(K((-9.6, -4), (-7, -9.6), (1, -11), (6.6, -5), (6, 2), (3, 7.6), (-3, 11 + 3 * j), (-7, 9 + 3 * j), (-9.4, 3)), SKIN, 6, .08)
    for e, wd, sl in ((-6.6, 2.2, .5), (.6, 2.9, -.45)):
        q = K((e, -1.4))[0]; f.flat((np.hypot((X - q[0]) / (wd + 1.2), (Y - q[1]) / 3.6) < 1) & h, SKIN[0]); f.stroke([(q[0] - .3, q[1] + 2), (q[0] - .6, q[1] + 6.4)], SKIN[0], .55, inside=h); f.stroke([(q[0] + 1.4, q[1] + 2), (q[0] + 1.6, q[1] + 4.6)], SKIN[1], .5, inside=h)
        f.eye(q[0], q[1], wd, 2.6, WRATH, p['eyes'], sl * (1 + p['brow']) + hr * .6, SKIN[0], look=(-.8, .3), cut=h)
    f.stroke(K((-9.4, -6.6), (-5, -4.4 + 1.2 * p['brow'])), HAIR[1], .8); f.stroke(K((-2.4, -4.4 + 1.2 * p['brow']), (4.6, -7.4)), HAIR[1], .9)
    f.stroke(K((-4.6, 1), (-6.4, 3.4), (-4.4, 4)), SKIN[1], .6)
    if j > .15: f.flat(ring(K((-7.6, 6), (-4, 5), (0, 5.6), (0, 7.4 + 2.4 * j), (-4, 8.6 + 3.2 * j), (-7, 7.6 + 2.6 * j))) & h, ROSE[0]); f.teeth(K((-7, 6.2))[0], K((-.4, 5.8))[0], 4, 1.8, SKIN, .95)
    else: f.flat(ring(K((-7.2, 6.4), (-4.4, 5.6), (-.6, 6.6), (-4, 8.4))) & h, ROSE[1])
    f.form(K((-9.6, -4), (-11, -10), (-6, -15.4), (2, -17), (10, -13.4), (13, -6), (8.6, -3.4), (7.4, 2.6), (5.6, -2), (3, -7), (-3, -9.6), (-7.4, -8.6)), HAIR, 5, .06)
    f.form(K((0, -14), (1, -21), (7, -24), (13, -20), (13, -13), (7, -10.6)), HAIR, 4, .04)
    for L in (((-8, -9), (-4, -13), (3, -14)), ((9, -5), (7, -10), (2, -12.6)), ((3, -15), (7, -20.4), (11, -16))): f.stroke(K(*L), HAIR[1], .7)
    f.stroke(K((-6, -13), (0, -15.4), (5, -14.6)), HAIR[4], .7); f.form(K((6, -4), (7.6, 2), (6 + 3 * vl, 10), (8.6 + 5 * vl + w(.2, .8), 17 - 3 * vl, 1), (10 + 2 * vl, 8), (10, -1)), HAIR, 2, .06)
    for a_, b_, r in ((-5, -14.6, 2.4), (0, -17.4, 2.8), (6, -17, 2.4)): q = K((a_, b_))[0]; f.orb(q[0], q[1], r, r, ROSE, .08); f.flat((np.abs(X - q[0]) < .6) & (np.abs(Y - q[1]) < .6), ROSE[0])
    if p['arms']: glove(p['e2'], p['h2'], (3, -66), .05)
    f.p = p
    for x, y, k in p['pet']: x, y = CX + x, min(GROUND - 1, GROUND + y); f.form([(x - 2.4, y), (x, y - 1.3 - .5 * (k % 2)), (x + 2.4, y - .2), (x, y + 1.4)], ROSE, 2, .1 + .1 * (k % 3))
    return f
def lowered(f, k):                                                 # the veil comes down over all of her: what is under it can still be made out
    p = f.p; at = bend(p['x'], p['y'], p['lean'], p['sq'], p['wide'], tall=84.); w = lambda q, a=1.5: a * math.sin(tau * (p['t'] + q)); x0, y0 = -8 + p['hd'][0], -80 + p['hd'][1]; lo = y0 + 2 + (92 + y0 + 80 - 2) * min(1., k); z = min(1., k)
    m = ring([at(q) for q in ((x0 + 6, y0 - 26), (x0 - 6, y0 - 19), (x0 - 14, y0 - 6), (x0 - 15 - 4 * z, y0 + (lo - y0) * .35), (x0 - 17 - 9 * z + w(.1), y0 + (lo - y0) * .72), (x0 - 19 - 10 * z + w(.2), min(-.2, lo + 1), 1), (x0 - 8, min(.3, lo + 3)), (x0 + 10, min(.3, lo + 4)), (x0 + 24 + 9 * z, min(.3, lo + 1), 1), (x0 + 21 + 8 * z, y0 + (lo - y0) * .7), (x0 + 19 + 3 * z, y0 + (lo - y0) * .3), (x0 + 16, y0 - 15))]); s0 = f.solid.copy(); lum = f.rgb.sum(-1) / 765.; e = grow(m) & ~m & f.solid
    li = np.where(s0, .20 + .62 * lum, .30) + .34 * (relief(m, 9) - .5); f.ink(m, VEIL, li, .7); f.rgb[e] = VEIL[0]
    u = X - CX; f.flat(m & (((u + Y).astype(int) % 8 == 0) & ((u - Y).astype(int) % 8 == 0)), VEIL[3])
    for a in (-.6, -.15, .35, .75): f.stroke([at((x0 + 2 + a * 6, y0 - 18)), at((x0 + 2 + a * 18, y0 + (lo - y0) * .4)), at((x0 + 2 + a * (22 + 12 * z) + w(a), lo))], VEIL[1 if a in (-.15, .75) else 3], .7, inside=m)
    b = m & ~np.roll(m, -3, 0); f.flat(b & (Y < GROUND + .6) & ((X.astype(int) % 4) < 2), VEIL[3]); hd = about((x0, y0), p['hd'][2])
    for e_, wd in ((-6.6, 2.4), (.6, 3.)): q = at(hd((x0 + e_, y0 - 1.4))); f.glow(np.where(m, np.clip(1.1 - np.hypot((X - q[0]) / wd, (Y - q[1]) / 1.9), 0, 1) * p['eyes'], 0), WRATH)
def whirl(i, k, n=9, R=34, y=-46):                                 # her petals, that never quite reach the floor
    return tuple((-2 + (R + 5 * math.sin(a * 2.1)) * math.cos(i * .62 + a * tau / n) * k, y - 30 * math.cos(a * 1.7 + 1) + 7 * math.sin(i * .62 + a * tau / n), a) for a in range(n))
def idle(i):
    t, b, l, l2, l3 = sway(i); tap = max(0., math.sin(tau * 4 * t)) * (5 < i < 18); d = (i + 3) % 24                  # she has been tapping that foot since the organ stopped
    return figure(t=t, sq=1 + .010 * b, lean=.9 * l, hd=(-.6 * l2, .5 * l2 + .3 * tap, .02 * l3 - .03 * tap), e=(-23 - .5 * l, -58 - .6 * l2), h=(-30 - .5 * l2, -52 - 1. * l2), ba=-1.95 + .05 * l3, e2=(13 + .5 * l3, -57 - .4 * l), h2=(1, -49 - .3 * b), foot=tap, hem=.5 * l3, tr=.8 * l3, vl=.06 * l3, cans=.10 * tap, brow=.6 + .4 * tap, eyes={1: .4, 2: .08, 3: .5}.get(i, .85 + .1 * tap), pet=((-41 + 5 * math.sin(d * .7) - d * .2, -56 + d * 4., i),) if d <= 14 else ())
AT = steps(BASE, None, dict(lean=4, sq=.97, hd=(1, 1, .06), e=(-24, -60), h=(-22, -70), ba=-1.5, e2=(15, -58), h2=(4, -48), hem=-2, tr=-2, foot=1., t=.08), dict(lean=8, sq=.96, hd=(1, 1, -.06), e=(-19, -80), h=(-7, -94), ba=-1.05, e2=(12, -56), h2=(-4, -44), hem=-4, tr=-3, brow=1., eyes=1., vl=-.05, foot=0., t=.16), dict(lean=12, sq=.98, hd=(2, 0, -.16), e=(-15, -84), h=(4, -97), ba=-.35, jaw=.5, brow=1.3, hem=-6, tr=-4, t=.24),
    dict(x=-22, y=4, lean=-12, sq=1.04, hd=(-2, 0, -.04), e=(-28, -78), h=(-41, -90), ba=-2.5, e2=(14, -62), h2=(20, -48), jaw=1., eyes=1.1, hem=10, tr=16, vl=.8, cans=.8, t=.32), dict(x=-36, y=0, lean=-19, sq=.95, wide=1.02, hd=(-3, 2, -.08), e=(-34, -58), h=(-50, -47), ba=2.85, e2=(18, -62), h2=(27, -52), jaw=1.2, hem=13, tr=14, vl=1.05, loss=.5, cans=1., foot=1., t=.42, pet=((-62, -48, 1), (-70, -64, 2), (-52, -70, 3), (-82, -34, 4), (-46, -30, 5), (-92, -56, 6))), dict(x=-35, lean=-16, sq=.94, hd=(-3, 3, -.06), e=(-34, -54), h=(-47, -39), ba=2.5, jaw=.7, hem=5, tr=4, vl=.6, cans=.6, foot=0., t=.5, pet=((-66, -30, 1), (-80, -48, 2), (-56, -52, 3), (-92, -18, 4), (-48, -12, 5), (-104, -40, 6))),
    dict(x=-24, lean=-5, sq=.98, wide=1., hd=(-1, 1, 0.), e=(-29, -56), h=(-38, -45), ba=-2.6, e2=(15, -58), h2=(8, -49), jaw=.1, eyes=.9, brow=.8, hem=-3, tr=-3, vl=.1, loss=.32, cans=.2, t=.6, pet=((-68, -8, 1), (-88, -26, 2), (-60, -28, 3), (-94, -1, 4), (-108, -18, 6))), dict(x=-11, lean=2, sq=.99, hd=(0, 0, .03), e=(-26, -58), h=(-34, -50), ba=-2.1, e2=BASE['e2'], h2=BASE['h2'], jaw=0., hem=-2, tr=-2, vl=-.04, loss=.15, cans=.1, t=.72, pet=((-92, -4, 2), (-64, -6, 3), (-110, -1, 6))), dict(x=-3, lean=1, sq=1., hem=0, tr=0, e=BASE['e'], h=BASE['h'], ba=-1.97, loss=0., vl=0., cans=0., brow=.6, eyes=.85, t=.86, pet=()))
def attack(i):
    f = idle(0) if i == 0 else figure(**AT[i])
    if i == 4: sweep(f, CX - 32, GROUND - 74, 58, 5.7, 3.7, 15, .95)
    if i == 5: sweep(f, CX - 48, GROUND - 60, 56, 4.4, 3., 10, .55); f.glow(blast(CX - 122, GROUND - 38, 17, 1.05, 6), WRATH)
    if i == 6: f.glow(blast(CX - 122, GROUND - 38, 16, .42, 8), WRATH)
    return f
HUG = dict(e=(-21, -57), h=(-15, -53), ba=-1.7, e2=(9, -56), h2=(-8, -52))
CT = steps(BASE, None, dict(hd=(-1, 1, -.06), e=(-23, -57), h=(-25, -53), ba=-1.8, e2=(15, -64), h2=(9, -72), t=.08), dict(HUG, hd=(-2, 3, -.16), e2=(16, -76), h2=(4, -91), eyes=.6, cov=.05, t=.16), dict(cov=.28, e2=(9, -72), h2=(-10, -78), sq=.98, t=.24, brow=.2), dict(HUG, cov=.66, sq=.97, t=.33, pet=whirl(4, .8)), dict(cov=1., eyes=1., brow=.6, hd=(-1, 2, -.08), sq=.99, t=.42, pet=whirl(5, 1.)), dict(cov=1., t=.50, pet=whirl(6, 1.05)), dict(cov=1., t=.58, pet=whirl(7, 1.1)), dict(cov=1., t=.67, eyes=1.15, pet=whirl(8, 1.2)), dict(cov=.5, t=.76, hd=(-1, 1, -.04), e2=(12, -70), h2=(-6, -80), pet=whirl(9, 1.4, y=-34)), dict(cov=0., sq=1., hd=(0, 0, .04), e=(-24, -58), h=(-30, -52), ba=-1.9, e2=(16, -64), h2=(12, -74), t=.88, vl=.1, pet=()), None)
def cast(i):
    if i in (0, 11): return idle(0)
    f = figure(**CT[i]); k = CT[i]['cov']
    if k > .06: lowered(f, k)
    if 4 <= i <= 8: sparks(f, [(CX - 2 + 42 * math.cos(j * 1.3 + i * .5), GROUND - 48 - 44 * math.sin(j * 1.9 + i * .3), 1.2 if j % 3 == 0 else .8) for j in range(12)], WRATH)
    return f
HT = steps(BASE, dict(x=6, lean=13, sq=.98, hd=(3, -1, .34), jaw=1.2, eyes=.15, brow=-1., e=(-26, -68), h=(-38, -78), ba=-2.4, e2=(17, -66), h2=(26, -76), hem=-5, tr=-6, vl=.5, cans=.7, loss=.2, t=.12, pet=((-52, -88, 1), (-60, -70, 2), (-44, -98, 3))), dict(x=13, lean=18, sq=.96, hd=(5, 0, .48), jaw=1.3, eyes=.1, h=(-33, -86), ba=-2.1, h2=(31, -80), hem=-8, tr=-9, vl=.75, cans=1., loss=.35, t=.22, pet=((-56, -76, 1), (-68, -54, 2), (-48, -92, 3), (-38, -66, 4))), dict(x=12, lean=7, sq=.96, hd=(1, 1, .12), jaw=.5, eyes=.5, e=(-25, -60), h=(-34, -60), ba=-2.2, e2=(16, -60), h2=(12, -50), hem=2, tr=2, vl=.35, cans=.5, t=.36, pet=((-58, -48, 1), (-74, -28, 2), (-52, -62, 3), (-40, -36, 4))), dict(x=8, lean=1, sq=.98, hd=(0, 1, -.04), jaw=0., eyes=1., brow=1., e=(-25, -58), h=(-33, -52), ba=-2., e2=BASE['e2'], h2=BASE['h2'], hem=2, tr=2, vl=.1, cans=.2, loss=.2, t=.5, pet=((-60, -16, 1), (-78, -4, 2), (-56, -30, 3), (-44, -8, 4))), dict(x=4, lean=0, sq=1., hd=(0, 0, 0), hem=1, tr=1, vl=.04, cans=.05, loss=.08, t=.66, pet=((-62, -1, 1), (-58, -6, 3))), dict(x=1, hem=0, tr=0, brow=.8, eyes=.9, vl=0., cans=0., loss=0., t=.84, pet=()), None)
def hurt(i): return idle(0) if i == 6 else figure(**HT[i])
def shed(k): return tuple((-34 - 13 * math.sin(a * 2.4 + k) - 3 * a * k, min(-1., -66 - 6 * (a % 3) + 62 * k ** 1.5 - 8 * k * (a % 4)), a) for a in range(8))
DT = steps(BASE, dict(HT[0]), dict(HT[1]), dict(x=10, lean=4, sq=.99, hd=(-1, 1, -.10), jaw=.6, eyes=1., brow=-1.2, e=(-24, -60), h=(-31, -58), ba=-1.8, e2=(12, -60), h2=(-6, -62), hem=0, tr=0, vl=.2, cans=.4, loss=.4, t=.34, pet=shed(.2)), dict(x=9, lean=0, sq=.98, hd=(-3, 2, -.26), jaw=.3, eyes=.9, h=(-30, -56), ba=-1.95, loss=.75, cans=0., vl=.06, t=.44, pet=shed(.5)), dict(lean=-2, sq=.95, hd=(-4, 3, -.34), eyes=.7, loss=1., jaw=0., t=.53, pet=shed(.8)), dict(sq=.84, wide=1.05, hd=(-4, 4, -.4), eyes=.5, e=(-22, -52), h=(-29, -46), ba=-2.2, h2=(-9, -56), cov=.2, t=.62, pet=shed(1.05)), dict(sq=.70, wide=1.10, hd=(-5, 5, -.46), eyes=.35, e=(-22, -46), h=(-31, -36), ba=-2.6, cov=.5, t=.70, pet=shed(1.3)), dict(sq=.55, wide=1.16, hd=(-5, 7, -.5), eyes=.25, h=(-33, -26), ba=-2.9, cov=.85, t=.78, pet=shed(1.6)), dict(sq=.42, wide=1.21, hd=(-5, 9, -.5), eyes=.16, h=(-35, -18), ba=-3.05, cov=1., t=.86, pet=shed(1.9)), dict(sq=.34, wide=1.25, eyes=.1, t=.94, pet=shed(2.)), dict(sq=.30, wide=1.27, eyes=0., t=1.))
def death(i):
    p = DT[min(i, len(DT) - 1)]; f = figure(**p)
    if p['cov'] > .06: lowered(f, p['cov'])
    if i in (7, 8): dust(f, CX + 6, GROUND - 1, 8, 34, .8 if i == 7 else .5, 4)
    f.gone = {11: .10, 12: .27, 13: .47, 14: .68, 15: .90, 16: 9}.get(i, 0); return f
CLIPS = dict(idle=(idle, 24), attack=(attack, 10), cast=(cast, 12), hurt=(hurt, 7), death=(death, 17)); STRIKES = dict(attack=[5]); VOICE, LIGHT, BITS = 'mourner', WRATH, LACE
