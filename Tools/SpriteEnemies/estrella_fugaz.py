"""Estrella Fugaz: she only stops to look at the watch. Three seconds, and it is your forehead."""
import kit; CANVAS = (280, 160, 168, 138); kit.canvas(*CANVAS)
from kit import *
GOLD = ramp('4a1a34', 'a04a20', 'e08a1c', 'ffc22e', 'ffe66a', 'fffbd0'); HIDE = ramp('1c0f1e', '4c2430', '86452e', 'c07a44', 'ecb878'); TAIL = ramp('3a1050', '8a2484', 'e04a90', 'ff8c9c', 'ffd4c4'); SILK = ramp('10184a', '1e44a0', '3a7ee0', '7cc0ff', 'd4f4ff'); PALE = ramp('5a5478', 'a8a4bc', 'f4f0ea'); GLASS = ramp('083048', '1c86a0', '5ce0d8', 'eafff4'); HOT = ramp('7a2a10', 'e8801c', 'ffc83a', 'fff4b0', 'ffffff')
PALETTE = GOLD + HIDE + TAIL + SILK + PALE
#  o: the middle of her, r: how she is turned. The five points, from the middle: top (inside the helmet), fist, near boot, far boot, hand of the watch. tail: how it streams (four points, from the middle). wind: what the speed does to her face
BASE = dict(o=(-8., -47.), r=0., sq=1., top=(22., -42.), fist=(-38., 5.), b1=(9., 36.), b2=(38., 25.), hand=(36., -14.), tail=((12., 0.), (38., -4.), (52., -22.), (57., -50.)), fat=1., wave=0., eyes=.9, look=(-.8, .2), brow=.4, jaw=.35, wind=.3, scarf=0., tick=0., halo=.3, watch=1., dim=0.)
def figure(**kw):
    p = dict(BASE); p.update(kw); f = Fig(); r = p['r']; c, s = math.cos(r), math.sin(r); ox, oy = CX + p['o'][0], GROUND + p['o'][1]; sq = p['sq']
    Q = lambda q: (ox + (q[0] * c - q[1] * s) / math.sqrt(sq), min(GROUND + .5, oy + (q[0] * s + q[1] * c) * sq)) + tuple(q[2:]); P = lambda *L: [Q(q) for q in L]
    # the tail: three ribbons of light that stay behind
    A = [Q(p['tail'][0])] + [(ox + x, oy + y) for x, y in p['tail'][1:]]; fat = p['fat']; w = p['wave']
    def ribbon(off, wid, R, lo, n, cut=1., seed=0.):
        t = np.linspace(0, cut, n); C = curve(A, t); up, dn = [], []
        for k in range(n):
            a, b = C[max(0, k - 1)], C[min(n - 1, k + 1)]; d = math.hypot(*(b - a)) or 1; nx, ny = -(b[1] - a[1]) / d, (b[0] - a[0]) / d; q = k / (n - 1); o = off * (.35 + 1.1 * q) + 2.6 * q * math.sin(tau * (w - q * 1.1) + seed); g = max(.2, wid * fat * (1 - q) ** .62 * (.8 + .5 * math.sin(q * math.pi))); up.append((C[k][0] + nx * (o + g), C[k][1] + ny * (o + g))); dn.append((C[k][0] + nx * (o - g), C[k][1] + ny * (o - g)))
        f.form(up + dn[::-1], R, 5, lo, soft=False)
    if fat > .05: ribbon(-9, 6.4, TAIL, -.16, 16, .86, 1.); ribbon(9, 6.6, TAIL, -.02, 16, .80, 2.4); ribbon(0, 8.4, TAIL, .12, 18, 1., .3); ribbon(1.6, 4.2, TAIL, .34, 14, .70, .8)
    z = p['scarf']          # what flaps
    # one star, five fat points: they lean back with the speed
    T = [p['top'], p['fist'], p['b1'], p['b2'], p['hand']]; W = (2.2, 5.4, 5.4, 5., 4.4); L = []
    for k in range(5):
        a, b = T[k], T[(k + 1) % 5]; d = math.hypot(*a) or 1; u = (a[0] / d, a[1] / d); L += [(a[0] - u[1] * W[k], a[1] + u[0] * W[k]), (a[0] + u[0] * 2.6, a[1] + u[1] * 2.6), (a[0] + u[1] * W[k], a[1] - u[0] * W[k])]
        e = math.hypot(*b) or 1; m = (u[0] + b[0] / e, u[1] + b[1] / e); g = math.hypot(*m) or 1; g = -g if u[0] * b[1] - u[1] * b[0] > 0 else g; n = (19., 20., 18.5, 18., 18.)[k]; L.append((m[0] / g * n, m[1] / g * n))
    body = f.form(P(*L), GOLD, 11, .13, .10)
    for k, a in enumerate(T):                                       # the ridge of each point
        if k: f.stroke(P((a[0] * .46, a[1] * .46), (a[0] * .82, a[1] * .82)), GOLD[5], .9, body)
    for x, y, q in ((12, 9, 1.6), (6, 15, 1.1), (15, 2, 1.)): e = Q((x, y)); f.flat((np.hypot(X - e[0], Y - e[1]) < q) & body, GOLD[2])          # freckles
    def boot(t, lo):
        a = math.atan2(t[1], t[0]); K = lambda *L: P(*[(t[0] + u * math.cos(a) - v * math.sin(a), t[1] + u * math.sin(a) + v * math.cos(a)) + tuple(z) for u, v, *z in L])
        f.form(K((-9, -6.4), (-1, -6), (4, -7.4), (6, -2), (6, 7), (4, 12), (0, 12), (-1, 6.4), (-9, 6.4)), SILK, 4, lo); f.form(K((-11, -7), (-8, -7.4), (-7, 7.4), (-10.4, 7)), PALE, 2, .05); f.stroke(K((5, -6), (5.4, 4), (4, 11)), SILK[0], 1.); f.stroke(K((-3, -5), (-2.4, 4)), SILK[4], .6)
    boot(p['b2'], -.20); boot(p['b1'], -.05)
    # the hand that holds the watch
    t = p['hand']; a = math.atan2(t[1], t[0]); q = Q((t[0] + 3 * math.cos(a), t[1] + 3 * math.sin(a))); f.orb(q[0], q[1], 6., 5.4, SILK, .1)
    if p['watch'] > .1:
        v = (q[0] + 2.4, q[1] - 9.6); f.slab([(v[0] - 1.6, v[1] - 10.6), (v[0] + 1.6, v[1] - 10.6), (v[0] + 1.6, v[1] - 6), (v[0] - 1.6, v[1] - 6)], HIDE, .8); f.orb(v[0], v[1], 8., 8., HIDE, .16); f.flat(np.hypot(X - v[0], Y - v[1]) < 5.8, PALE[2]); f.flat((np.hypot(X - v[0], Y - v[1]) < 5.8) & (np.hypot(X - v[0] + 1, Y - v[1] + 1) > 5.2), PALE[1])
        for k in range(4): f.flat((np.abs(X - v[0] - 4.4 * math.cos(k * tau / 4)) < .6) & (np.abs(Y - v[1] - 4.4 * math.sin(k * tau / 4)) < .6), HIDE[1])
        k = -math.pi / 2 + tau * p['tick']; f.stroke([v, (v[0] + 4.6 * math.cos(k), v[1] + 4.6 * math.sin(k))], TAIL[1], .8); f.flat(np.hypot(X - v[0], Y - v[1]) < .9, TAIL[0])
    for k in range(3): f.stroke([(q[0] - 3.4 + k * 3, q[1] - 3.4), (q[0] - 3 + k * 3, q[1] + .6)], SILK[1], .5)
    # helmet: leather to the brow, and the point goes up inside it
    t = p['top']; u = math.hypot(*t); u = (t[0] / u, t[1] / u); n = (-u[1], u[0]); V = lambda a, b: (t[0] + u[0] * a + n[0] * b, t[1] + u[1] * a + n[1] * b)
    helm = f.form(P((-17, -8), (-15, -17), V(-25, -14), V(-14, -7.4), V(-10, 0), V(-14, 7), (22, -10), (19, 1), (13, -6), (4, -12), (-7, -13)), HIDE, 7, .08, .10)
    f.stroke(P((-12, -16), V(-22, -8), V(-13, -4)), HIDE[4], .7); f.stroke(P((8, -13), V(-24, 4), V(-13, 4)), HIDE[1], .7); f.form(P((-19, -6), (-15, -13), (-6, -15.4), (5, -13), (14, -6), (19, 2), (17, 4), (11, -3), (4, -9), (-6, -11), (-13, -8.4), (-17, -4)), PALE, 2, .05)          # wool
    f.form(P(V(-15.4, -7.6), V(-12, -7.6), V(-8.6, 0), V(-12, 7.6), V(-15.4, 7.4), V(-12.4, 0)), PALE, 2, .05)
    f.form(P((13, -4), (19, 0), (19, 9), (16, 15 + 2 * z), (12, 12), (12, 4)), HIDE, 3, .10); e = Q((15.4, 9)); f.flat(np.hypot(X - e[0], Y - e[1]) < 1.3, HOT[2])
    # the face, pushed back by the wind
    wd = p['wind']; j = p['jaw'] * 8; m = ring(P((-17, 5.4), (-9, 4.4), (-1, 5), (7 + 4 * wd, 3 - 2 * wd), (9 + 5 * wd, 6 - wd), (4 + 3 * wd, 9 + j), (-5, 11 + j * 1.15), (-14, 9 + j * .8))) & body; f.part(m, HIDE, .02)
    f.teeth(Q((-16, 5.6)), Q((7 + 3 * wd, 4.6 - wd)), 6, 4.2 + .1 * j, PALE, .98, 1.)
    if j > 1: f.teeth(Q((-13, 9.4 + j * .8)), Q((4 + 2 * wd, 8.6 + j)), 5, -3.2, PALE, .9); f.flat(m & (np.hypot((X - Q((-4, 10 + j))[0]) / 6, (Y - Q((-4, 10 + j))[1]) / (1 + j * .4)) < 1), TAIL[2])
    f.stroke(P((11 + 4 * wd, 0), (12.4 + 4 * wd, 4), (10 + 4 * wd, 9)), GOLD[1], .7); f.stroke(P((14 + 4 * wd, 2), (15 + 4 * wd, 6)), GOLD[1], .6)
    f.stroke(P((-19, -2), (-6, -3.4), (8, -2), (17, 0)), HIDE[1], 1.6)          # strap
    for x, y, w_, h_, sl in ((-13.4, -2., 6.6, 7., .55), (2.6, -2.4, 7.6, 7.4, -.42)):
        e = Q((x, y)); f.orb(e[0], e[1], w_ + 1.4, h_ + 1.2, HIDE, .26); g = np.hypot((X - e[0]) / w_, (Y - e[1]) / h_) < 1; f.ink(g, GLASS, .28 + .30 * np.clip((Y - e[1]) / h_, -1, 1), .6); o = p['eyes']
        f.flat(g & (np.hypot((X - e[0]) / (w_ - 1.4), (Y - e[1] - .4) / (h_ - 1.4)) < 1), GLASS[0])
        if o > .1: f.eye(e[0], e[1] + .6, w_ - 2., h_ - 2.2, HOT, o, sl * p['brow'] * 2, GLASS[0], look=p['look'], cut=g); k = (np.hypot(X - e[0] - p['look'][0] * 2, Y - e[1] - .8 - p['look'][1] * 2) < 1.5) & (Y - e[1] - .6 > -(h_ - 2.2) * .75 * o + sl * p['brow'] * 2 * (X - e[0])); f.flat(k & g, HIDE[0]); f.norim |= g
        f.flat((np.abs((X - e[0] + w_ * .45) + (Y - e[1] + h_ * .45)) < 1.) & (np.hypot((X - e[0]) / w_, (Y - e[1]) / h_) < .92) & (X < e[0]) & (Y < e[1]), GLASS[3])
    # the fist that goes in front
    t = p['fist']; a = math.atan2(t[1], t[0]); K = lambda *L: P(*[(t[0] - u * -math.cos(a) - v * -math.sin(a) * -1, t[1] + u * math.sin(a) + v * math.cos(a)) + tuple(z) for u, v, *z in L])
    f.form(K((-8, -5.6), (-5, -6.4), (-4, 6.4), (-8, 5.6)), PALE, 2, .0); f.form(K((-5, -6), (1, -8), (8, -6.4), (10, 0), (8, 6.4), (1, 7.6), (-5, 6)), SILK, 5, -.02)
    for v in (-3.2, .2, 3.6): f.stroke(K((3, v), (9.4, v * .9)), SILK[1], .7)
    f.stroke(K((-1, 5.4), (3, 2.6), (5, 5)), SILK[1], .7)
    h = p['halo']
    if h > 0:
        g = ((X - ox) / 36) ** 2 + ((Y - GROUND + .5) / 2.6) ** 2; f.glow(np.where((g < 1) & (CHECK | (g < .3)) & (Y < GROUND + 2), .2 + .3 * h * (1 - g), 0) * (~f.solid), HOT)
    k = p['dim']
    if k > .05:                                                    # she goes out, and what is left is a stone
        old = f.rgb.copy()
        for n, a in enumerate(GOLD): f.rgb[f.solid & (old == np.array(a, np.uint8)).all(-1)] = GOLD[max(0, n - int(k * 4 + .5))] if k < .8 else (SMOKE[0], SMOKE[0], SMOKE[1], SMOKE[2], SMOKE[3], PALE[1])[n]
    f.p = p; return f
def idle(i):
    t, b, l, l2, l3 = sway(i); tick = (i // 6) % 4; j = {0: 1., 1: .4}.get(i % 6, 0) * (i > 1); sh = .5 * (-1) ** i          # every beat the hand of the watch jumps, and she looks
    return figure(o=(-8 + .6 * l, -47 - 2.2 * b + .3 * sh), r=.03 * l2, fist=(-38 - 1.2 * l2 + .4 * sh, 5 + 1.4 * l), b1=(9 + 2.4 * l3, 36 - 1.5 * l2), b2=(38 - 2 * l3, 25 + 2.4 * l2), top=(22 + 1.6 * l3, -42 + l2), hand=(36 + .6 * j, -14 - 2 * j + l2), tail=((12, 0), (38, -4 + 2.4 * l2), (52 + l3, -22 + 3 * l3), (57 + 4 * l3, -50 + 2 * l2)), wave=2 * t, fat=1 + .1 * l3, tick=tick / 4 + .03 * j,
        look=(1.5, -.9) if i % 6 in (1, 2) and i > 5 else (-.8, .2), eyes={3: .5, 4: .1, 5: .6}.get(i, .9), wind=.3 + .25 * l3 + .1 * sh, jaw=.35 + .08 * l3 + .04 * sh, scarf=l3 * .5, halo=.3 + .1 * b)
AT = steps(BASE, None, dict(o=(-3, -49), r=.12, fist=(-33, 9), look=(1.5, -.9), hand=(35, -18), brow=.7, jaw=.2, wave=.2), dict(o=(8, -56), r=.38, fist=(-21, 14), b1=(3, 29), b2=(30, 27), hand=(35, -19), top=(24, -38), tail=((12, 0), (36, 6), (54, -4), (58, -28)), look=(-1, .4), eyes=.6, brow=1.1, jaw=.05, wind=0., wave=.45, fat=.9), dict(o=(19, -66), r=.66, sq=.95, fist=(-16, 19), b1=(-2, 26), b2=(24, 30), hand=(31, -22), top=(20, -39), tail=((12, 0), (34, 16), (54, 8), (50, -20)), eyes=1., brow=1.3, wave=.7, fat=.8, halo=.1),
    dict(o=(-36, -56), r=-.30, sq=.86, fist=(-54, 3), b1=(28, 29), b2=(48, 17), hand=(40, -9), top=(33, -36), tail=((14, 0), (46, -16), (76, -34), (104, -60)), jaw=1., wind=1.2, fat=1.5, wave=.1, scarf=1.6, halo=.8), dict(o=(-58, -38), r=-.44, sq=1.04, fist=(-39, 2), b1=(24, 32), b2=(44, 16), top=(30, -38), hand=(38, -16), tail=((12, 0), (42, -20), (70, -44), (94, -74)), jaw=.7, wind=.6, fat=1.2, wave=.4, eyes=1., halo=1.), dict(o=(-55, -40), r=-.32, sq=1., fist=(-37, 5), tail=((12, 0), (38, -20), (62, -46), (80, -74)), fat=.8, wave=.6, wind=.2, jaw=.3, halo=.5),
    dict(o=(-40, -58), r=.5, fist=(-30, 12), b1=(4, 33), b2=(34, 24), hand=(35, -18), top=(20, -41), tail=((10, 4), (26, 22), (48, 24), (66, 10)), fat=.75, wave=.8, brow=.6, scarf=-.6, halo=.2), dict(o=(-22, -55), r=.26, tail=((12, 0), (34, 10), (54, 4), (64, -18)), fat=.85, wave=.95), dict(o=(-10, -49), r=.06, fist=(-37, 6), b1=(9, 35), b2=(37, 25), top=(22, -42), tail=((12, 0), (38, -1), (54, -16), (58, -42)), jaw=.35, wind=.3, fat=1., wave=.98, brow=.4, scarf=0., eyes=.9))
def attack(i):
    f = idle(0) if i == 0 else figure(**AT[i]); fr = ~f.solid
    if i == 4: sparks(f, [(CX - 6 + 13 * k, GROUND - 60 - 8 * k + 9 * math.sin(k * 2.2), 1.2) for k in range(7)], HOT)
    if i == 5:
        f.glow(blast(CX - 104, GROUND - 26, 26, 1.05, 3) * fr, HOT); dust(f, CX - 98, GROUND - 1, 8, 24, 1., 3); sparks(f, [(CX - 104 + 32 * math.cos(k * .9 + 2.2), GROUND - 28 + 27 * math.sin(k * .9 + 2.2), 1.3) for k in range(7)], HOT)
    if i == 6: f.glow(blast(CX - 106, GROUND - 28, 26, .42, 4) * fr, HOT); dust(f, CX - 98, GROUND - 2, 8, 30, .7, 3)
    return f
STAR = dict(o=(-2., -48.), r=0., top=(1., -46.), fist=(-41., -11.), b1=(-20., 36.), b2=(25., 36.), hand=(40., -12.))
CT = steps(BASE, None, dict(hand=(32, -22), look=(1.6, -1.1), tick=.75, jaw=.15, wave=.2), dict(o=(-5, -45), r=.1, fist=(-29, 9), b1=(3, 28), b2=(25, 24), hand=(26, -17), top=(16, -37), eyes=.4, jaw=0., wind=0., fat=.7, wave=.4, tick=.95), dict(o=(-3, -42), r=.16, sq=.92, fist=(-25, 11), b1=(0, 25), b2=(21, 23), hand=(24, -15), top=(12, -34), eyes=0., fat=.45, wave=.6, tick=1.), dict(STAR, sq=1.06, eyes=1.1, brow=-.5, jaw=1., fat=.9, tail=((0, 6), (16, 26), (40, 28), (62, 14)), look=(-.3, -.2), wave=.8, halo=1.), dict(STAR, sq=1., o=(-2, -50), jaw=.8, wave=1.), dict(STAR, o=(-2, -51), r=.04, wave=1.2), dict(STAR, o=(-2, -50), r=-.04, jaw=.6, wave=1.4, halo=.7),
    dict(STAR, o=(-3, -49), jaw=.4, brow=.2, wave=1.6, halo=.5), dict(o=(-5, -48), r=.05, top=(12, -44), fist=(-40, -2), b1=(-4, 37), b2=(33, 31), hand=(38, -13), tail=((8, 2), (32, 10), (52, 0), (60, -24)), wave=1.8, eyes=.6, look=(-.8, .2)), dict(o=(-7, -47), r=.02, top=(19, -42), fist=(-38, 3), b1=(6, 36), b2=(37, 26), hand=(36, -14), tail=((12, 0), (38, -1), (53, -16), (58, -42)), eyes=.9, brow=.4, wave=1.95, halo=.3, fat=1.), None)
def cast(i):
    if i in (0, 11): return idle(0)
    f = figure(**CT[i])
    if 4 <= i <= 8:
        k = (1., .95, .8, .62, .4)[i - 4]; d = np.hypot(X - CX + 2, Y - GROUND + 50); a = np.arctan2(Y - GROUND + 50, X - CX + 2) + .10 * (i - 4); ray = np.maximum(np.abs(np.cos(a * 2.5 + .2)) ** 14, .62 * np.abs(np.cos(a * 5 + 1.2)) ** 10); R = 34 + (30 + 22 * k) * ray
        f.glow(np.where((d < R) & (Y < GROUND), np.clip(1.12 - d / R, 0, 1) * (.45 + .6 * k) + (BAYER - .5) * .1, 0) * (~f.solid), HOT); sparks(f, [(CX - 2 + (46 + 6 * (i - 4)) * math.cos(j * .79 + .3), GROUND - 50 + (42 + 5 * (i - 4)) * math.sin(j * .79 + .3), 1.2 if (i + j) % 2 else .8) for j in range(8) if math.sin(j * .79 + .3) < .75], HOT)
    return f
HT = steps(BASE, dict(o=(6, -52), r=.55, fist=(-36, -14), b1=(-4, 36), b2=(30, 34), hand=(34, -26), top=(24, -36), tail=((8, -6), (24, -26), (22, -46), (4, -56)), eyes=.15, brow=-1., jaw=1.1, wind=1., wave=.2, scarf=1.4), dict(o=(18, -55), r=.95, fist=(-34, -18), hand=(30, -30), tail=((4, -8), (10, -30), (-4, -44), (-22, -46)), wave=.4, fat=.8, jaw=1.2), dict(o=(17, -52), r=.5, fist=(-32, 0), b1=(4, 36), b2=(34, 28), hand=(35, -18), top=(22, -40), tail=((8, -4), (28, -20), (32, -40), (18, -56)), eyes=.6, jaw=.7, wave=.6, wind=.4), dict(o=(10, -50), r=.14, fist=(-35, 6), tail=((12, 0), (36, -10), (46, -30), (42, -52)), jaw=.4, brow=.9, eyes=.8, wave=.8, fat=.9), dict(o=(1, -48), r=.03, b1=(9, 36), b2=(37, 25), hand=(36, -14), top=(22, -42), brow=.8, look=(-1, .3), wave=.9, wind=.3), dict(o=(-5, -47), r=0., fist=(-37, 5), tail=BASE['tail'], brow=.5, scarf=0., fat=1.), None)
def hurt(i): return idle(0) if i == 6 else figure(**HT[i])
SIT = dict(r=0., b1=(-23., 17.), b2=(27., 17.), fist=(-33., 12.), hand=(33., 8.))
DT = steps(BASE, dict(HT[0]), dict(HT[1]), dict(o=(8, -56), r=.08, fist=(-32, 8), b1=(6, 34), b2=(28, 30), hand=(33, -20), top=(18, -42), tail=((12, 0), (32, -8), (40, -26), (34, -44)), look=(1.7, -1.2), eyes=1.1, brow=-.8, jaw=.5, tick=.75, fat=.55, wave=.5, wind=0., scarf=0.), dict(o=(6, -58), hand=(32, -21), tick=1., jaw=.9, eyes=1.2, fat=.25, wave=.7, halo=.1, dim=.1), dict(o=(6, -58), fat=0., b1=(-4, 35), b2=(24, 35), top=(6, -44), fist=(-36, -8), hand=(37, -14), look=(0, 1.9), jaw=.12, halo=0., dim=.2), dict(o=(5, -40), r=-.05, fist=(-30, -26), hand=(30, -28), b1=(-14, 30), b2=(20, 32), top=(4, -45), sq=1.12, jaw=1.2, look=(-.3, -1.2), dim=.3),
    dict(SIT, o=(4, -17), sq=.72, top=(4, -34), jaw=1., eyes=.1, dim=.35, watch=1.), dict(SIT, o=(4, -23), sq=1.02, top=(10, -41), jaw=.3, eyes=.5, look=(0, .6), brow=-.9, dim=.45), dict(SIT, o=(4, -20), sq=.96, top=(24, -32), eyes=.4, jaw=.12, dim=.6), dict(SIT, o=(4, -19), sq=.93, top=(32, -20), eyes=.25, dim=.85), dict(SIT, o=(4, -18.6), sq=.92, top=(35, -13), eyes=.1, jaw=.05, dim=1.), dict(eyes=0.), dict(top=(35.5, -12)))
def death(i):
    f = figure(**DT[min(i, len(DT) - 1)])
    if i == 6: dust(f, CX + 4, GROUND - 1, 10, 40, 1.2, 3)
    if i == 7: dust(f, CX + 4, GROUND - 2, 9, 46, .7, 3)
    if i >= 3: k = i - 3; f.smoke([(CX + (12 if i < 6 else 6) + 3.5 * math.sin(j * 1.4 + i * .8), GROUND - (62 if i < 6 else 44) - 7 * j - 2 * (i % 3), max(0, 3.6 - .45 * j - .3 * max(0, i - 11)), .95) for j in range(min(6, 1 + k))], SMOKE, seed=2)
    f.gone = {11: .10, 12: .27, 13: .47, 14: .68, 15: .90, 16: 9}.get(i, 0); return f
CLIPS = dict(idle=(idle, 24), attack=(attack, 10), cast=(cast, 12), hurt=(hurt, 7), death=(death, 17)); STRIKES = dict(attack=[5]); VOICE, LIGHT, BITS = 'fallenstar', HOT, GOLD
