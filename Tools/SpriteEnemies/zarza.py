"""Zarza Rencorosa: a knot of thorns that remembers every single person who has stepped on it."""
import kit; CANVAS = (288, 166, 170, 146); kit.canvas(*CANVAS)
from kit import *
CANE = ramp('0b171c', '1b3a2e', '376038', '6c9440', 'b0cc62', 'f0f4b0'); OLD = ramp('150f1a', '33222c', '5a3c3c', '86604c'); LEAF = ramp('0a1a26', '10403e', '1c6a52', '3f9c66', '84d28c', 'd4f6c4'); AUT = ramp('2c0a1c', '6a1430', 'ac2a3c', 'e2584a', 'ffa478'); THORN = ramp('5a1430', 'd4485a', 'ffd8b8'); BERRY = ramp('0e0820', '2c1450', '5a2a88', '9a5cc8', 'e4b4f4'); UNRIPE = ramp('4a0c20', 'a02038', 'e85a54', 'ffb8a0'); PETAL = ramp('7a5a78', 'd0a8bc', 'fae0e4', 'ffffff'); HOLE = ramp('05040a', '120a16', '241420'); RAGE = ramp('5a0c1a', 'd02a24', 'ff8a2c', 'ffe67a', 'ffffff'); DRY = ramp('17120f', '3a2c24', '66503c', '94785a', 'c4aa82'); SAP = ramp('1a4a1a', '4c9a2c', 'a8e44a', 'f0ffa8', 'ffffff')
PALETTE = CANE + OLD + LEAF + AUT + THORN + BERRY + UNRIPE + PETAL + HOLE + DRY
#  b: move of the knot and its turn; sq: how squeezed it is; w1, w2: the two whips, five points each from the root; legs: where the canes that hold it touch the floor; jaw; eyes; brow; look; buds: leaves and flowers that open; dry: how withered it is
BASE = dict(b=(0., 0., 0.), sq=1., w1=((-14., -44.), (-24., -66.), (-38., -77.), (-49., -68.), (-46., -56.)), w2=((14., -50.), (20., -74.), (32., -88.), (46., -83.), (46., -70.)), legs=(-41., -26., 27., 42.), shoots=0., arch=(0., 0.), jaw=.4, eyes=.85, brow=.6, look=0., buds=.35, dry=0., t=0., fall=(), leafs=0.)
def figure(**kw):
    p = dict(BASE); p.update(kw); f = Fig(); bx, by, br = p['b']; sq = p['sq']; B0 = about((0, -24), br, (bx, by)); B = lambda q: B0((q[0] / max(.6, sq) ** .4, q[1] * sq) + tuple(q[2:])); S = lambda *L: [(CX + q[0], min(GROUND + .3, GROUND + q[1])) + tuple(q[2:]) for q in L]; Q = lambda *L: S(*[B(q) for q in L]); w = lambda k, a=1.: a * math.sin(tau * (p['t'] + k)); bd = p['buds']
    def cane(L, wd, r=CANE, lo=0., every=8., n=60, big=1., side=0):       # a bramble cane: ridges, a lit edge, and thorns that hook back towards the root
        ln = sum(math.hypot(b[0] - a[0], b[1] - a[1]) for a, b in zip(L, L[1:])); k = max(2, int(ln / every))
        for i in range(k):
            u = (i + .6) / k; q, z = curve(L, u), curve(L, min(1, u + .03)); d = math.atan2(z[1] - q[1], z[0] - q[0]); sd = 1 if (i + side) % 2 else -1; v = np.interp(u, np.linspace(0, 1, len(wd)), wd); l = (2.6 + v * .9) * big; nx, ny = -math.sin(d) * sd, math.cos(d) * sd; c, s = math.cos(d), math.sin(d)
            f.slab([(q[0] + c * 1.8 + nx * v * .6, q[1] + s * 1.8 + ny * v * .6), (q[0] - c * 1.8 + nx * v * .6, q[1] - s * 1.8 + ny * v * .6), (q[0] - c * 2.2 + nx * (v + l), q[1] - s * 2.2 + ny * (v + l))], THORN, .72 + lo)
        m, t_, d_ = f.limb(L, wd, r, lo, lambda u, d: .10 * np.sin(u * ln * .9), n=n); return m
    def leaf(x, y, a, k, r=LEAF, lo=0.):                           # a bramble leaf: toothed, with its rib
        c, s = math.cos(a), math.sin(a); V = lambda *L: [(x + (u * c - v * s) * k, min(GROUND + .3, y + (u * s + v * c) * k)) + tuple(g) for u, v, *g in L]
        m = f.form(V((0, 0), (2, -2.4), (3.4, -2.6, 1), (4.4, -4, ), (6.4, -3.6, 1), (8, -3.2), (9.4, -1.6, 1), (12.4, 0, 1), (9.4, 1.6, 1), (8, 3.2), (6.4, 3.6, 1), (4.4, 4), (3.4, 2.6, 1), (2, 2.4)), r, 2.4, lo + .04); f.stroke(V((1, 0), (6, 0), (11, 0)), r[1], .5, m); f.stroke(V((4, 0), (6, -2)), r[1], .4, m); f.stroke(V((6, 0), (8, 2)), r[1], .4, m)
    def berry(x, y, k, r=BERRY):
        for u, v in ((-1.6, -1.6), (1.6, -1.6), (0, -.2), (-2.4, .6), (2.4, .6), (-1.2, 2), (1.2, 2), (0, 3.6)): f.orb(x + u * k, y + v * k, 1.6 * k, 1.5 * k, r, .06, line=r[0])
        f.slab([(x - 2.6 * k, y - 3 * k), (x + 2.6 * k, y - 3 * k), (x, y - 1.4 * k)], LEAF, .7)
    def flower(x, y, k):
        for i in range(5): a = tau * i / 5 - 1.4; f.orb(x + math.cos(a) * 2.3 * k, y + math.sin(a) * 2.1 * k, 1.8 * k, 1.7 * k, PETAL, .16, line=PETAL[0])
        f.orb(x, y, 1.3 * k, 1.3 * k, THORN, .1)
    # the canes that prop it up: each goes up, bends and takes root where it touches
    sh_ = p['shoots']
    if sh_ > .05:                                                  # the new ones, that come up where nobody asked
        for x, h_, sd in ((-58, 26, -1), (-35, 17, 1), (37, 19, -1), (57, 30, 1)):
            h_ *= sh_; L = S((x, 1), (x + 2 * sd, -h_ * .5), (x - 1 * sd, -h_ * .85), (x + 5 * sd, -h_), (x + 6 * sd, -h_ * .8)); cane(L, (1.9, 1.7, 1.2, .7), CANE, .10, 7, 40, .8)
            for u, a_ in ((.35, -.5), (.6, 3.6), (.95, -.9)): q = curve(L, u); leaf(q[0], q[1], a_, .55 * min(1.2, sh_ * 1.2), AUT if u == .6 else LEAF, .14)
    l0, l1, l2, l3 = p['legs']; a0, a1 = p['arch']; at = lambda q: B(q); T = lambda x: x + bx * .0
    cane(S(at((10, -34)), at((26, -50)), ((l3 + bx) * .5 + 24, -34 - a1), (l3 + 2, -14), (l3, 0)), (3.2, 3., 2.4, 1.9, 1.2), OLD, .10, 9, big=.9)
    cane(S(at((-10, -34)), at((-27, -46)), ((l0 + bx) * .5 - 25, -30 - a0), (l0 - 2, -12), (l0, 0)), (3.2, 3., 2.4, 1.9, 1.2), OLD, .16, 9, big=.9, side=1)
    wh = lambda W_, lo, sd: cane(S(*[(q[0] + bx, q[1] + by) if k else B(q) for k, q in enumerate(W_)]), (3.4, 2.9, 2.4, 1.8, .7), CANE, lo, 7.6, 80, 1.3, sd)
    wh(p['w2'], -.10, 0); W2 = S(*[(q[0] + bx, q[1] + by) for q in p['w2']])
    for u, a, k in ((.34, -.5, .72), (.60, -1.9, .66), (.78, .6, .6)): q = curve(W2, u); leaf(q[0], q[1], a + w(u, .12), k * (1 + .25 * bd), AUT if u == .60 else LEAF, -.04)
    # the hollow in the middle: where it keeps the grudge
    f.form(Q((-25, -30), (-22, -44), (-10, -53), (6, -54), (20, -46), (26, -32), (23, -14), (12, -4), (-8, -4), (-21, -14)), HOLE, 8, .10)
    # leaves behind the knot
    for x, y, a, k in ((-22, -44, -2.5, 1.), (-9, -53, -1.9, 1.05), (7, -55, -1.2, 1.1), (21, -47, -.5, 1.1), (27, -32, .1, 1.), (-27, -28, 2.9, .95), (24, -14, .5, .9)): q = Q((x, y))[0]; leaf(q[0], q[1], a + br + w(x * .03, .07), k * (.96 + .18 * bd), LEAF, -.10)
    # eyes: two coals in the dark
    j, e, bw, lk = p['jaw'], p['eyes'], p['brow'], p['look']
    for x, wd, sg in ((-12.6, 5.4, 1), (5., 6.2, -1)): q = Q((x + lk, -34.6))[0]; f.eye(q[0], q[1], wd, 5., RAGE, e, .42 * sg * bw + br * .6, HOLE[0], look=(-1.3 + lk * .3, .6)); (e > .3) and f.flat((np.abs(X - q[0] + 1.6 - lk * .4) < .8) & (np.abs(Y - q[1] - .7) < 2.1 * min(1, e)), HOLE[0])
    # the mouth: two canes that close with their thorns inwards
    y1 = -22 - 1.5 * j; y2 = -15 + 8 * j; L1 = Q((-26, -25), (-16, y1 + 1), (-4, y1 + 2), (9, y1), (22, -26)); L2 = Q((-25, -21), (-16, y2), (-4, y2 + 3), (9, y2), (22, -21)); f.flat(ring(L1 + L2[::-1]) & f.solid, HOLE[0])
    if j > .4: f.glow(np.where(ring(L1 + L2[::-1]), np.clip(.95 - np.hypot((X - Q((-3, -14))[0][0]) / 17, (Y - Q((-3, -16 + 4 * j))[0][1]) / (6 * j + 3)), 0, 1) * .55 * j, 0), RAGE)
    cane(L1, (2.2, 2.4, 2.2, 2.4, 2.2), CANE, -.02, 60, 60, .7); cane(L2, (2.2, 2.6, 2.8, 2.6, 2.2), CANE, .06, 60, 60, .7)
    for L, sd, n in ((L1, 1, 8), (L2, -1, 7)):
        for i in range(n): u = (i + .7) / (n + .4); q = curve(L, u); h_ = 5. + 2. * j + 1.6 * ((i * 5 + (sd < 0)) % 3 == 1); f.slab([(q[0] - 1.7, q[1] + sd * 1), (q[0] + 1.7, q[1] + sd * 1), (q[0] - .5, q[1] + sd * (1 + h_))], THORN, .93, line=HOLE[0])
    # the knot: canes that go round and round, over and under
    cane(Q((-26, -17), (-30, -31), (-25, -46), (-10, -54), (8, -53.6), (23, -45), (29, -30), (25, -14)), (2.8, 3.2, 3.2, 2.8), CANE, -.02, 9, 90, side=1)
    cane(Q((-24, -44), (-14, -47.6), (2, -50), (16, -48), (28, -38), (30, -22)), (1.8, 2.4, 2.4, 1.8), OLD, .16, 10, 80); cane(Q((-29, -35), (-22, -49), (-8, -49), (6, -56), (20, -51)), (1.6, 2.2, 2.2, 1.6), CANE, .12, 9, 70)
    cane(Q((-27, -14), (-15, -6), (2, -3.4), (17, -6), (28, -16)), (2.2, 2.8, 3., 2.2), OLD, .14, 9, 60); cane(Q((-24, -8), (-10, -9), (2, -3), (14, -3), (26, -9)), (1.8, 2.4, 2.4, 1.8), CANE, .02, 10, 60, side=1)
    b1 = 3. * bw; cane(Q((-28, -41 - b1 * .6), (-20, -44 - b1 * .2), (-11, -41.4 + b1), (-3.6, -36.6 + b1), (3, -41.4 + b1), (13, -45 - b1 * .2), (26, -41 - b1 * .7)), (2.2, 2.7, 2.6, 2.2, 2.6, 2.7, 2.2), CANE, .10, 9, 90)          # one single cane for a frown
    cane(Q((23, -50), (15, -44), (19, -31), (27, -23), (20, -7)), (1.8, 2.4, 2.4, 1.9), CANE, .06, 8, 60); cane(Q((-20, -51), (-26, -41), (-21.6, -29), (-27, -19), (-18, -6)), (1.8, 2.3, 2.3, 1.8), OLD, .18, 8, 60, side=1); cane(Q((29, -40), (22, -36), (24, -24), (30, -18), (24, -8)), (1.6, 2., 2., 1.5), OLD, .10, 8, 50)
    # what grows on it
    for x, y, a, k in ((14, -51, -.7, .9), (-17, -50, -2.2, .85), (27, -24, .3, .85), (-28, -22, 2.8, .8), (13, -5, .4, .8), (-13, -5, 2.6, .8)): q = Q((x, y))[0]; leaf(q[0], q[1], a + br + w(x * .04 + .3, .08), k * (.92 + .24 * bd), AUT if int(x) % 2 else LEAF, .10)
    dr = p['leafs']
    for x, y, k, r in ((21, -40, 1., BERRY), (26.6, -35, .86, UNRIPE), (18.4, -33.6, .8, BERRY), (-23, -13, .84, BERRY), (-3, -54, .92, UNRIPE)):
        q = Q((x, y))[0]; q = (q[0] + w(x * .05, .5), q[1] + dr)
        if dr < 30: berry(q[0], min(GROUND - 3, q[1]), k, r)
    if bd > .1:
        for x, y, k in ((4, -55, 1.), (-24, -40, .8), (29, -17, .8)): q = Q((x, y))[0]; flower(q[0], q[1], k * min(1.25, .5 + bd))
    wh(p['w1'], .02, 1); W1 = S(*[(q[0] + bx, q[1] + by) for q in p['w1']])
    for u, a, k in ((.30, -2.6, .74), (.52, -.9, .7), (.74, -2.2, .6)): q = curve(W1, u); leaf(q[0], q[1], a + w(u, .12), k * (1 + .25 * bd), AUT if u == .52 else LEAF, .08)
    for x, y, a, k in p['fall']: leaf(CX + x, min(GROUND - 1, GROUND + y), a, k, LEAF, 0)
    d = p['dry']
    if d > 0:                                                      # it dries out from the tips to the heart
        q = np.hypot((X - CX - bx) / 60., (Y - GROUND + 26) / 70.) + .25 * (noise(X * .12, Y * .12, 5) - .5); g = f.solid & (q > 1.15 - 1.3 * d) & ~f.lit; lum = (f.rgb[..., 0] * .35 + f.rgb[..., 1] * .5 + f.rgb[..., 2] * .15) / 255.; k = np.clip(np.floor(lum * 6.2 + (BAYER - .5) * .4), 0, 4).astype(int); f.rgb[g] = np.array(DRY, np.uint8)[k[g]]
    f.p = p; f.tips = (W1[-1], W2[-1]); return f
def mv(W_, *d): return tuple((q[0] + e[0], q[1] + e[1]) for q, e in zip(W_, d))
def idle(i):
    t, b, l, l2, l3 = sway(i); c = math.cos(tau * (t - .3)); gr = max(0, math.sin(tau * 3 * t)); lk = 1.6 * math.sin(tau * t) * (abs(math.sin(tau * t)) > .5)          # it breathes, grinds its thorns and looks from side to side for whoever it was
    return figure(b=(.5 * l, 0, .012 * l2), sq=1 + .02 * b, w1=mv(BASE['w1'], (0, 0), (1.2 * l, 0), (2.4 * l2, 1.2 * l), (3.4 * l3, 2.4 * l2), (4.4 * c, 1.8 * l3)), w2=mv(BASE['w2'], (0, 0), (-1. * l2, 0), (-2 * l3, 1. * l2), (-3.2 * c, 2 * l3), (-4.4 * math.cos(tau * (t - .45)), 2 * c)), jaw=.4 + .18 * gr, look=lk, eyes={13: .4, 14: .08, 15: .5}.get(i, .85), brow=.6 + .3 * gr, buds=.35 + .06 * b, arch=(.6 * b, .6 * l), t=t)
AT = steps(BASE, None,
    dict(b=(3, 1, .05), sq=.97, w1=((-14, -44), (-19, -68), (-28, -86), (-42, -86), (-46, -74)), w2=((14, -50), (24, -72), (39, -84), (54, -76), (55, -62)), jaw=.25, brow=.9, t=.1),
    dict(b=(7, 2, .10), sq=.93, w1=((-12, -46), (-8, -73), (6, -90), (22, -93), (30, -82)), w2=((14, -50), (31, -66), (50, -70), (64, -57), (62, -43)), jaw=.1, brow=1.2, eyes=.7, arch=(3, -2), t=.2),
    dict(b=(11, 4, .17), sq=.88, w1=((-9, -46), (6, -70), (26, -81), (46, -76), (56, -62)), w2=((15, -46), (36, -57), (57, -53), (70, -37), (64, -25)), jaw=.5, brow=1.5, eyes=1., arch=(6, -5), t=.3),
    dict(b=(-9, -2, -.11), sq=1.05, w1=((-15, -42), (-27, -63), (-52, -72), (-78, -63), (-92, -43)), w2=((12, -52), (15, -80), (-2, -99), (-28, -104), (-50, -97)), jaw=1.1, eyes=1.15, brow=1.2, arch=(-4, 5), t=.4),
    dict(b=(-17, 1, -.18), sq=.98, w1=((-16, -38), (-37, -47), (-61, -37), (-83, -18), (-100, -6)), w2=((10, -52), (-4, -77), (-34, -85), (-68, -74), (-96, -49)), jaw=1.35, eyes=1.2, arch=(4, 8), t=.5, fall=((-64, -66, .6, .7), (-30, -98, 2., .7))),
    dict(b=(-16, 1, -.14), sq=.97, w1=((-16, -38), (-37, -43), (-60, -26), (-80, -9), (-95, -17)), w2=((10, -52), (-2, -75), (-31, -78), (-62, -61), (-84, -33)), jaw=.9, arch=(3, 6), t=.6, fall=((-70, -46, 1.6, .7), (-36, -80, 3., .7))),
    dict(b=(-10, 0, -.06), sq=1.02, w1=((-14, -42), (-30, -57), (-51, -50), (-66, -32), (-59, -21)), w2=((12, -52), (9, -78), (-11, -90), (-34, -82), (-46, -66)), jaw=.4, eyes=.9, brow=.9, arch=(0, 2), t=.7, fall=((-76, -20, 2.6, .7), (-46, -52, 4., .7))),
    dict(b=(-4, 0, .02), sq=1., w1=((-14, -44), (-25, -65), (-43, -71), (-57, -57), (-50, -44)), w2=((14, -50), (17, -77), (20, -93), (34, -96), (43, -86)), jaw=.55, brow=.7, arch=(0, 0), t=.8, fall=((-78, -1, 3.1, .7), (-52, -22, 5., .7))),
    dict(b=(-1, 0, .01), w1=((-14, -44), (-24, -66), (-39, -76), (-51, -65), (-47, -53)), w2=((14, -50), (21, -74), (34, -87), (49, -80), (48, -67)), jaw=.4, brow=.6, eyes=.85, t=.9, fall=((-54, -1, 6.2, .7),)))
def attack(i):
    f = idle(0) if i == 0 else figure(**AT[i])
    if i == 4: sweep(f, CX - 26, GROUND - 40, 74, 5.3, 3.5, 7, .8, SAP); sweep(f, CX - 20, GROUND - 52, 62, 5.6, 4.1, 5, .7, SAP)
    if i == 5:
        a, b = f.tips; sweep(f, CX - 40, GROUND - 40, 78, 4.4, 2.8, 6, .8, SAP); f.glow(blast(a[0] - 3, GROUND - 9, 14, 1., 3, .9), RAGE); f.glow(blast(b[0] - 4, b[1] + 3, 13, 1., 5), RAGE); dust(f, a[0] + 8, GROUND - 1, 7, 17, 1., 2)
    if i == 6: a, b = f.tips; dust(f, a[0] + 2, GROUND - 2, 7, 21, .75, 2); sparks(f, [(a[0] - 8 + 17 * math.cos(n * 1.4), GROUND - 14 - 14 * abs(math.sin(n * 1.4)), 1.1 if n % 2 else .7) for n in range(6)] + [(b[0] - 6 + 15 * math.cos(n * 1.1), b[1] - 4 + 14 * math.sin(n * 1.1), 1.1 if n % 2 else .7) for n in range(6)], RAGE)
    return f
CT = steps(BASE, None,
    dict(b=(0, 1, 0), sq=.95, w1=mv(BASE['w1'], (0, 0), (2, 4), (5, 8), (8, 9), (8, 8)), w2=mv(BASE['w2'], (0, 0), (-1, 4), (-3, 8), (-5, 9), (-6, 8)), eyes=.6, jaw=.2, buds=.2, brow=.4, t=.1),
    dict(b=(0, 2, 0), sq=.87, w1=((-14, -44), (-27, -56), (-37, -56), (-40, -44), (-33, -37)), w2=((14, -50), (26, -65), (37, -66), (42, -54), (36, -46)), eyes=.2, jaw=0., buds=.05, brow=.1, arch=(4, 4), t=.2),
    dict(b=(0, 2, 0), sq=.84, w1=((-14, -44), (-28, -52), (-37, -48), (-37, -36), (-30, -33)), w2=((14, -50), (27, -60), (38, -58), (41, -46), (34, -41)), eyes=.08, arch=(6, 6), t=.3),
    dict(b=(0, -4, 0), sq=1.12, w1=((-14, -44), (-22, -74), (-36, -93), (-52, -96), (-60, -86)), w2=((14, -50), (19, -80), (32, -101), (49, -106), (58, -96)), eyes=1.2, jaw=1., buds=.9, brow=.9, arch=(-4, -4), shoots=.55, t=.4),
    dict(sq=1.10, b=(0, -3, .02), w1=((-14, -44), (-24, -74), (-40, -90), (-57, -88), (-60, -75)), w2=((14, -50), (21, -80), (37, -99), (55, -98), (59, -85)), buds=1.2, shoots=.9, t=.5),
    dict(sq=1.11, b=(0, -3, -.02), w1=((-14, -44), (-22, -75), (-37, -92), (-54, -92), (-59, -80)), w2=((14, -50), (19, -81), (33, -101), (51, -102), (57, -90)), buds=1.3, shoots=1.05, jaw=.8, t=.6),
    dict(sq=1.09, b=(0, -2, .015), w1=((-14, -44), (-24, -73), (-39, -88), (-55, -86), (-58, -73)), w2=((14, -50), (21, -79), (36, -97), (53, -96), (57, -83)), buds=1.2, shoots=1., jaw=.6, eyes=1.05, t=.7),
    dict(sq=1.06, b=(0, -1, 0), w1=((-14, -44), (-24, -71), (-38, -84), (-52, -80), (-53, -67)), w2=((14, -50), (20, -77), (34, -94), (50, -91), (53, -78)), buds=.95, shoots=.9, eyes=.95, jaw=.5, brow=.7, arch=(-2, -2), t=.8),
    dict(sq=1.03, b=(0, 0, 0), w1=mv(BASE['w1'], (0, 0), (0, -2), (0, -4), (-1, -6), (-3, -6)), w2=mv(BASE['w2'], (0, 0), (0, -2), (0, -4), (2, -4), (3, -4)), buds=.7, shoots=.6, arch=(0, 0), t=.9),
    dict(sq=1.01, w1=BASE['w1'], w2=BASE['w2'], buds=.5, shoots=.25, eyes=.85, jaw=.4, brow=.6, t=0.), None)
def cast(i):
    if i in (0, 11): return idle(0)
    f = figure(**CT[i])
    if 3 <= i <= 9:                                                # the sap comes up out of the ground, behind it
        k = (.5, 1., .95, .85, .7, .5, .3)[i - 3]; hot = np.zeros((H, W))
        for n in range(9): x = CX - 60 + 15 * n + 3 * math.sin(n * 2.3 + i); h_ = (26 + 17 * ((n * 5 + i) % 4)) * k; y0 = GROUND - ((i * 9 + n * 13) % 30) * (i > 3); hot = np.maximum(hot, np.where((np.abs(X - x - 1.6 * np.sin(Y * .16 + n)) < .7) & (Y < y0) & (Y > y0 - h_), .75 * (1 - (y0 - Y) / h_ * .7) * k, 0))
        f.glow(hot * (~f.solid) * (Y < GROUND), SAP); sparks(f, [(CX - 62 + (n * 29 % 126), GROUND - 12 - ((n * 41 + i * 11) % 92), 1.3 if (n + i) % 3 == 0 else .8) for n in range(int(16 * k) + 2)], SAP)
    if i == 4: dust(f, CX, GROUND - 1, 9, 58, .8, 3)
    return f
HT = steps(BASE,
    dict(b=(8, -3, .20), sq=.94, w1=((-14, -44), (-36, -58), (-50, -76), (-42, -92), (-30, -92)), w2=((14, -50), (34, -60), (40, -80), (28, -96), (14, -94)), jaw=1.3, eyes=.2, brow=-.6, arch=(-4, 6), t=.15, fall=((-34, -58, .5, .8), (-24, -76, 2., .8), (8, -86, 3.4, .8))),
    dict(b=(14, -4, .28), sq=.91, w1=((-14, -44), (-40, -54), (-56, -70), (-54, -88), (-42, -94)), w2=((14, -50), (37, -55), (47, -73), (40, -92), (26, -98)), jaw=1.45, eyes=.12, arch=(-7, 9), t=.3, fall=((-46, -64, 1.4, .8), (-34, -92, 3., .8), (12, -104, 4.4, .8))),
    dict(b=(12, 1, .06), sq=.95, w1=((-14, -44), (-32, -62), (-52, -66), (-64, -54), (-58, -42)), w2=((14, -50), (30, -70), (48, -78), (60, -66), (56, -53)), jaw=.7, eyes=.6, brow=.4, arch=(2, 2), t=.45, fall=((-54, -44, 2.4, .8), (-44, -76, 4., .8), (18, -92, 5.4, .8))),
    dict(b=(8, 1, -.04), sq=1.02, w1=((-14, -44), (-24, -68), (-40, -80), (-54, -72), (-52, -59)), w2=((14, -50), (21, -76), (34, -90), (49, -85), (49, -72)), jaw=.3, eyes=1., brow=1.4, arch=(0, 0), t=.6, fall=((-58, -18, 3.2, .8), (-52, -48, 5., .8), (24, -62, 6.2, .8))),
    dict(b=(4, 0, .02), sq=1., w1=mv(BASE['w1'], (0, 0), (1, 1), (2, 2), (4, 3), (5, 3)), w2=mv(BASE['w2'], (0, 0), (-1, 0), (-2, 1), (-3, 2), (-4, 2)), jaw=.5, eyes=.95, brow=1.2, t=.75, fall=((-59, -1, 3.2, .8), (-56, -18, 5.8, .8), (27, -28, 7., .8))),
    dict(b=(1, 0, 0.), w1=BASE['w1'], w2=BASE['w2'], jaw=.4, eyes=.9, brow=.8, t=.9, fall=((-56, -1, 6.2, .8), (28, -1, 6.3, .8))), None)
def hurt(i): return idle(0) if i == 6 else figure(**HT[i])
DT = steps(BASE, dict(HT[0]), dict(HT[1]),
    dict(b=(12, 0, .08), sq=1.02, w1=((-14, -44), (-26, -72), (-42, -90), (-58, -88), (-62, -76)), w2=((14, -50), (24, -78), (40, -96), (56, -92), (60, -78)), jaw=1.2, eyes=1.2, brow=1.4, arch=(0, 0), t=.45, dry=.15, buds=.3, fall=((-54, -46, 2.4, .8), (-44, -76, 4., .8))),
    dict(b=(11, 1, -.03), sq=.95, w1=((-14, -44), (-29, -64), (-47, -72), (-60, -60), (-60, -45)), w2=((14, -50), (28, -72), (46, -80), (60, -69), (61, -54)), jaw=.7, eyes=1., brow=.4, t=.55, dry=.35, buds=.2, leafs=0., fall=((-58, -22, 3.2, .8), (-50, -50, 5., .8), (40, -70, 1., .8))),
    dict(b=(10, 3, .02), sq=.84, w1=((-14, -40), (-34, -52), (-51, -48), (-61, -31), (-60, -16)), w2=((14, -44), (34, -58), (53, -55), (64, -38), (64, -22)), jaw=.5, eyes=.8, brow=0., arch=(-6, -6), t=.62, dry=.55, buds=.1, leafs=8., fall=((-59, -1, 3.2, .8), (-54, -20, 6., .8), (46, -44, 2., .8), (-16, -64, 1., .8))),
    dict(b=(9, 4, -.02), sq=.70, w1=((-14, -34), (-36, -36), (-51, -26), (-60, -10), (-64, -2)), w2=((14, -38), (36, -42), (54, -32), (65, -14), (70, -4)), jaw=.35, eyes=.65, brow=-.3, arch=(-14, -14), t=.7, dry=.72, buds=0., leafs=24., fall=((-59, -1, 3.2, .8), (-56, -1, 6.2, .8), (50, -16, 3., .8), (-20, -40, 2., .8))),
    dict(b=(9, 5, .01), sq=.58, w1=((-14, -28), (-34, -24), (-49, -12), (-60, -4), (-72, -3)), w2=((14, -31), (35, -29), (53, -16), (66, -5), (78, -3)), jaw=.2, eyes=.5, arch=(-21, -21), t=.76, dry=.86, leafs=40., fall=((-59, -1, 3.2, .8), (-56, -1, 6.2, .8), (52, -1, 3.1, .8), (-26, -16, 3., .8))),
    dict(sq=.52, eyes=1.15, jaw=.75, brow=1.5, dry=.95, t=.8, fall=((-59, -1, 3.2, .8), (-56, -1, 6.2, .8), (52, -1, 3.1, .8), (-28, -2, 3.3, .8))),          # it will not forget your face either
    dict(sq=.48, eyes=.5, jaw=.3, brow=.6, dry=1.05), dict(sq=.46, eyes=.15, jaw=.1, brow=0., dry=1.15), dict(eyes=0., dry=1.3))
def death(i):
    f = figure(**DT[min(i, len(DT) - 1)])
    if i in (5, 6, 7): dust(f, CX + 9, GROUND - 1, 9, 44 + 6 * (i - 5), 1. - .25 * (i - 5), 3)
    f.gone = {11: .10, 12: .27, 13: .47, 14: .68, 15: .90, 16: 9}.get(i, 0); return f
CLIPS = dict(idle=(idle, 24), attack=(attack, 10), cast=(cast, 12), hurt=(hurt, 7), death=(death, 17)); STRIKES = dict(attack=[5]); VOICE, LIGHT, BITS = 'oak', RAGE, CANE
