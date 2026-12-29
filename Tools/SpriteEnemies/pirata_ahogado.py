"""Pirata Ahogado: he went down with the loot, drank half the sea on the way and has let go of neither."""
import kit; CANVAS = (264, 156, 152, 134); kit.canvas(*CANVAS)
from kit import *
FLESH = ramp('1c2436', '3f5563', '6f8f8a', 'a3bfa4', 'd6e2c0', 'f6f6dc'); COAT = ramp('1e0a18', '4c1224', '8c1f2c', 'c43c34', 'ee7a50'); SHIRT = ramp('2c2c48', '6c7090', 'b4b8c0', 'ece6d4'); WEED = ramp('0e2420', '20503a', '4a8a44', '9cc452'); WOOD = ramp('1c0f16', '4a2a20', '80502c', 'b8803e'); GOLD = ramp('4a2410', 'a0621c', 'e0a030', 'ffdc6a', 'fffbd0'); RUST = ramp('2a1c24', '5c4a4c', '98867c', 'd4cab4'); SEA = ramp('123a5c', '1f78a0', '4cc4d0', 'b4f4ec', 'ffffff'); LIP = ramp('3a1a3c', '7c4668', 'b06c80', 'dca0a0')
PALETTE = FLESH + COAT + SHIRT + WEED + WOOD + GOLD + RUST + LIP + SEA
#  gut: how full of sea he is; e, w, bl: elbow and wrist of the sabre and where its blade points; ch: the chest and its turn; pin: where the hook holds it; f1, f2: the peg and the boot; drink: the sea going up to his mouth; leak: the sea coming out
BASE = dict(x=0., y=0., lean=0., sq=1., wide=1., gut=1., head=(0., 0., 0.), hat=(0., 0., 0.), e=(-32., -46.), w=(-41., -57.), bl=-1.95, ch=(0., 0., 0.), f1=(-13., 0.), f2=(12., 0.), jaw=.25, eye=1., brow=0., weed=0., tail=0., sink=0., drink=0., leak=0., coins=(), t=0.)
def figure(**kw):
    p = dict(BASE); p.update(kw); f = Fig(); at = bend(p['x'], p['y'], p['lean'], p['sq'], p['wide'], 84.); P = lambda *L: [at(q) for q in L]; g = p['gut']; tl = p['tail']; G = lambda x, y: (CX + x, min(GROUND + .5, GROUND + y))
    # tails of the coat, behind everything
    f.form(P((8, -62), (24, -56), (33, -40), (36 + tl * .6, -24), (41 + tl * 1.6, -9), (35 + tl * 1.4, -12, 1), (32 + tl * 1.2, -5), (26 + tl, -10, 1), (20 + tl * .8, -4), (12, -10), (2, -30)), COAT, 9, -.12); f.stroke(P((26, -44), (29 + tl * .5, -26), (31 + tl, -10)), COAT[0], 1.)
    # sabre and the arm that carries it: far from us, always behind the belly and the head
    s0, e, w = (-15., -60.), p['e'], p['w']; W_ = at(w); a = p['bl']; c, s = math.cos(a), math.sin(a); B = lambda *L: [(W_[0] + u * c - v * s, W_[1] + u * s + v * c) + tuple(z) for u, v, *z in L]
    f.form(B((3, -2), (14, -3.4), (26, -2.2), (36, 2.6), (42, 8.6, 1), (33, 7), (22, 3.6), (12, 2.4), (3, 2.2)), RUST, 3, .06, .5, 3); f.stroke(B((5, -1.6), (15, -2.6), (26, -1.4), (36, 3.4)), RUST[3], .55)
    for u, v in ((11, 1.6), (20, 2.4), (29, 4.8)): q = B((u, v))[0]; f.flat(np.hypot(X - q[0], Y - q[1]) < 1.2, WOOD[2])
    f.limb(P(s0, e, (w[0] + (e[0] - w[0]) * .16, w[1] + (e[1] - w[1]) * .16)), (7.4, 6.6, 6.2), COAT, -.06, n=34); q = (e[0] * .3 + w[0] * .7, e[1] * .3 + w[1] * .7); f.limb(P((q[0] * .8 + e[0] * .2, q[1] * .8 + e[1] * .2), q), (7., 7.4), COAT, .10, n=14); f.limb(P(q, w), (4.4, 4.2), SHIRT, .04, n=12)
    f.orb(W_[0], W_[1], 5., 4.6, FLESH, .04)
    f.form(B((4, -5.4), (6.4, -4), (6.6, 4), (4, 7), (-5, 7.4), (-7, 4), (-4, 4.6), (2.4, 4.4), (3, 0)), GOLD, 2, .04)
    for k in range(3): f.stroke(B((-2.6 + 2.4 * k, -4), (-3.4 + 2.4 * k, 1.8)), FLESH[1], .5)
    # a leg that is wood and a leg that is boot
    (ax, ay), (bx, by) = p['f1'], p['f2']; h1, h2 = at((-12, -20)), at((11, -20))
    f.form([(h2[0] - 8, h2[1] - 2), (h2[0] + 9, h2[1] - 2), (G(bx + 8, by - 9)), (G(bx - 6, by - 9))], COAT, 5, -.16); b = lambda *L: [G(bx + u, by + v) + tuple(z) for u, v, *z in L]; f.form(b((-7, -14), (7.4, -14), (6.4, -7), (8, -3), (8, .5, 1), (-12, .5, 1), (-13, -3), (-7, -6)), WOOD, 5, -.12); f.form(b((-8, -14.6), (8.6, -14.6), (8, -10.6), (-7.6, -10.4)), WOOD, 2, .10); f.stroke(b((-12, -.8), (7, -.8)), WOOD[0], .6); f.slab(b((-7.4, -7), (-3.4, -7.4), (-3.4, -4), (-7.6, -3.6)), GOLD, .62)
    f.form([(h1[0] - 7, h1[1] - 3), (h1[0] + 8, h1[1] - 2), (h1[0] + 5.6, h1[1] + 6), (h1[0] - 5.6, h1[1] + 6)], SHIRT, 4, -.12); f.slab([(h1[0] - 4, h1[1] + 5), (h1[0] + 4, h1[1] + 5), G(ax + 2.4, ay + .4), G(ax - 2.4, ay + .4)], WOOD, .66, .4); f.slab([(h1[0] - 4.8, h1[1] + 4), (h1[0] + 4.8, h1[1] + 4), (h1[0] + 4.4, h1[1] + 7), (h1[0] - 4.4, h1[1] + 7)], GOLD, .5, .4)
    # the trunk is one great belly, swollen by the sea: shirt above, skin where the shirt gave up
    k = .82 + .18 * g; bx0, by0 = -5., -36.; Z = lambda *L: P(*[(bx0 + (u - bx0) * k, by0 + (v - by0) * (k * .5 + .5)) + tuple(z) for u, v, *z in L])
    m = f.form(Z((-9, -67), (-21, -61), (-29, -50), (-33, -37), (-30, -24), (-20, -15), (-4, -12), (13, -14), (23, -24), (25, -40), (20, -56), (9, -66)), FLESH, 17, .02, .16)
    edge = Z((-31, -41), (-26, -37.4), (-20, -40), (-13, -35.6), (-6, -39), (2, -34.6), (10, -38), (18, -34), (27, -38)); up = poly([(q[0], q[1]) for q in edge] + [at((40, -90)), at((-50, -90))]) & m
    v = relief(m, 17); cx, cy = at((-5, -39)); y_ = (Y - cy + ((X - cx) / 9.) ** 2 * .9); f.part(up, SHIRT, v + .10); st = up & (np.floor((y_ + 200) / 3.4) % 2 == 0); f.ink(st, COAT, v * .9 - .02); f.stroke(edge, SHIRT[0], .8, m)
    for q, h in ((edge[3], 4), (edge[5], 5), (edge[1], 3)): f.stroke([q, (q[0] + 1, q[1] - h)], SHIRT[0], .8)
    n = at((-15 * k - 3, -25)); f.flat(np.hypot((X - n[0]) / 1.5, (Y - n[1]) / 2.1) < 1, FLESH[0]); f.stroke([(n[0] - 3, n[1] + 2.4), (n[0], n[1] + 3.4), (n[0] + 3, n[1] + 2.4)], FLESH[1], .6)
    for L in (((-27, -31), (-24, -27), (-25, -23)), ((-2, -31), (1, -26), (-1, -21)), ((-24, -27), (-21, -25))): f.stroke(Z(*L), FLESH[2], .6)
    for u, v_, r_ in ((4, -27, 2.4), (-9, -19, 1.8), (13, -30, 1.6)): q = Z((u, v_))[0]; f.flat((np.hypot((X - q[0]) / r_ / 1.3, (Y - q[1]) / r_) < 1) & (BAYER < .6), FLESH[2])
    # belt under it, and the near flap of the coat
    f.form(P((-26, -20), (-14, -14.6), (2, -13), (16, -14.6), (24, -20), (25, -16), (16, -9.6), (2, -8), (-14, -9.4), (-26, -16)), WOOD, 3, -.06); q = at((-9, -12)); f.slab([(q[0] - 5, q[1] - 4.4), (q[0] + 5, q[1] - 3.6), (q[0] + 5, q[1] + 4.4), (q[0] - 5, q[1] + 3.6)], GOLD, .74, .4); f.flat((np.abs(X - q[0]) < 2.4) & (np.abs(Y - q[1]) < 1.6), WOOD[0])
    f.form(P((4, -68), (15, -65), (25, -56), (31, -42), (31, -26), (34 + tl * .4, -8), (26 + tl * .4, -11, 1), (22 + tl * .3, -6), (17, -10), (19, -26), (18, -42), (12, -56), (5, -62)), COAT, 7, .05); f.stroke(P((5, -62), (12, -55.6), (18, -42), (19, -26), (17.4, -11)), GOLD[2], .8)
    for u, v_ in ((14.6, -49), (19.4, -37), (20.4, -25)): q = at((u + 3, v_)); f.orb(q[0], q[1], 1.6, 1.6, GOLD, .16)
    f.form(P((-14, -65), (-20, -61), (-27, -52), (-30, -42), (-26.5, -44), (-20, -56), (-12, -61)), COAT, 3, .10)
    # the chest he sank with, and the hook that keeps it
    o_ = at((30 + p['ch'][0], -34 + p['ch'][1])); o_ = (o_[0], min(o_[1], GROUND - 12.4 - 5 * abs(math.sin(p['ch'][2])))); C = about((30, -34), p['ch'][2], (o_[0] - 30, o_[1] + 34)); Q = lambda *L: [C(q) for q in L]; f.slab(Q((18, -38), (18, -23), (38, -21), (38, -36)), WOOD, .56, .1, .3); f.slab(Q((38, -36), (38, -21), (45, -25), (45, -39)), WOOD, .26); f.form(Q((17, -38), (18, -45), (23, -48), (43, -47), (46, -44), (46, -39), (38, -36)), WOOD, 5, .10); f.stroke(Q((18, -31), (38, -29)), WOOD[0], .5); f.stroke(Q((17.6, -37.6), (38, -35.6), (45.4, -39)), WOOD[0], .9)
    for u in (21, 34): f.slab(Q((u, -46.6), (u + 2.6, -46.8), (u + 2.6, -22), (u, -22.4)), GOLD, .56, 0, .3)
    q = Q((28.6, -35.4))[0]; f.slab([(q[0] - 2.6, q[1] - 2.4), (q[0] + 2.6, q[1] - 2), (q[0] + 2.4, q[1] + 3.4), (q[0] - 2.4, q[1] + 3)], GOLD, .8, .4); f.flat((np.abs(X - q[0]) < .9) & (np.abs(Y - q[1] - .6) < 1.3), WOOD[0])
    sh = lambda *L: [((1 - z) * at((u, v))[0] + z * (o_[0] + u - 30), (1 - z) * at((u, v))[1] + z * (o_[1] + v + 34)) for u, v, z in L]; hq = C((26, -41)); hk = lambda *L: [(hq[0] + u, hq[1] + v) for u, v in L]
    f.form(sh((13, -64, 0), (23, -60, 0), (33, -54, .4), (37, -47, .7)) + hk((9, -5), (3.4, -4), (4, 3.4), (10, 4)) + sh((28, -39, .6), (20, -45, 0), (13, -52, 0)), COAT, 6, .10); f.stroke(sh((20, -53, 0), (27, -48, .4), (31, -44, .7)), COAT[1], .9); f.stroke(sh((17, -62, 0), (26, -57, .2), (33, -51, .5)), COAT[4], .6)
    f.form(hk((10, -5.4), (3, -5), (3.4, 4.4), (9.4, 5)), COAT, 3, .24); f.slab(hk((3.6, -3), (-.6, -2.4), (-.4, 2.4), (3.8, 3)), GOLD, .6, .2); f.limb(hk((-.4, 0), (-5, -1.4), (-9, 1.4), (-8.4, 6), (-4.6, 7)), (1.7, 1.6, 1.5, 1.3, .5), RUST, .22, n=40)
    for u, v_, r_ in ((21, -58, 2.6), (25.4, -56, 2.), (18, -55.6, 1.8)): q = at((u, v_)); f.form([(q[0] - r_, q[1] + r_ * .8), (q[0] - r_ * .5, q[1] - r_), (q[0] + r_ * .5, q[1] - r_), (q[0] + r_, q[1] + r_ * .8)], RUST, 2, .1); f.flat((np.abs(X - q[0]) < r_ * .36) & (np.abs(Y - q[1] + r_ * .7) < .6), RUST[0])
    # head: no neck, all jowl
    o_ = at((-7 + p['head'][0], -64 + p['head'][1])); hd = about((-7, -64), p['head'][2] + .010 * p['lean'], (o_[0] + 7, o_[1] + 64 + p['sink'])); K = lambda *L: [hd(q) for q in L]; j = p['jaw']; wd = p['weed']
    for k_, (u, L) in enumerate(((-19, 9), (-15, 15), (-10, 19), (-4, 17), (1, 12))): q = K((u, -63 + 2.6 * j))[0]; f.limb([q, (q[0] - .6 + wd * .5, q[1] + L * .5), (q[0] + (1.6 if k_ % 2 else -1.6) + wd * 1.4, q[1] + L)], (3.2, 2.6, .8), WEED, -.04 + .06 * (k_ % 2), n=24)
    h = f.form(K((-15, -84), (-5, -86), (4, -82), (8, -72), (6, -62), (-2, -57.4 + 2 * j), (-11, -56 + 3 * j), (-20, -58 + 2.6 * j), (-25, -65), (-23, -76)), FLESH, 9, .08, .14, 2)
    f.form(K((4, -75), (9, -77), (11, -72), (7, -67), (3.4, -69)), FLESH, 2, .04); q = K((8.4, -66))[0]; f.flat(np.abs(np.hypot(X - q[0], Y - q[1]) - 1.9) < .7, GOLD[3])
    # moustache of weed, mouth, one gold tooth
    f.flat(ring(K((-22, -64), (-14, -65), (-5, -63.6), (-7, -61 + 4 * j), (-14, -60.4 + 5.6 * j), (-20, -61.4 + 3.4 * j))), LIP[0]); f.stroke(K((-20.6, -60.4 + 3.6 * j), (-14, -59.4 + 5.6 * j), (-6.4, -60.4 + 4 * j)), LIP[1], .8)
    f.teeth(K((-20, -63.6))[0], K((-8, -63.4))[0], 4, 2.2 + j, SHIRT, .9, .7); q = K((-16.8, -62.4))[0]; f.flat((np.abs(X - q[0]) < 1.2) & (np.abs(Y - q[1]) < 1.5), GOLD[3])
    f.form(K((-14, -68), (-20, -67.4), (-26, -63.6), (-28 + wd * .5, -58, 1), (-22, -61), (-14, -64), (-6, -61.6), (0 + wd * .5, -57, 1), (-1, -63.6), (-7, -67.4)), WEED, 3, .10)
    # one eye that swelled, and a patch
    q = K((-7.4, -73))[0]; f.flat((np.hypot((X - q[0]) / 5.2, (Y - q[1]) / 5) < 1) & h, FLESH[1]); f.eye(q[0], q[1], 4.2, 4., SEA, p['eye'], -.2 - .3 * p['brow'], FLESH[0], look=(-1.4, .2), cut=h)
    if p['eye'] > .3: f.flat((np.abs(X - q[0] + 1.6) < 1.) & (np.abs(Y - q[1]) < 1.4), FLESH[0])
    f.form(K((-3, -66.6), (-7.6, -65.6), (-12, -67), (-7.6, -67.8)), FLESH, 1, -.2); f.flat(ring(K((-24.8, -78), (-15.4, -78.4), (-14.8, -74), (-19, -70.4), (-24.6, -71.6))) & h, COAT[0]); f.stroke(K((-22.6, -76), (-18, -76.4)), COAT[2], .6); f.stroke(K((-17, -77), (-8, -80.6), (5, -80)), COAT[0], .8, h)
    b = 1.6 * p['brow']; f.stroke(K((-13, -77.6 + b), (-7, -79.6), (-1, -77 - b)), WEED[1], 1.3)
    f.form(K((-14, -73), (-18.6, -71.6), (-23, -68.6), (-22, -64.8), (-17.4, -63.6), (-13, -65.6), (-12.4, -69.6)), LIP, 4, .16); q = K((-19, -65))[0]; f.flat((np.abs(X - q[0]) < 1.2) & (np.abs(Y - q[1]) < .7), LIP[0]); f.stroke(K((-19.6, -69.8), (-17.6, -70.6)), LIP[3], .7)
    # three-cornered hat, with the sea still in it
    T = about((-8, -82), p['hat'][2], p['hat'][:2]); N = lambda *L: K(*[T(q) for q in L])
    f.form(N((-20, -82), (-18, -93), (-9, -99), (2, -97), (9, -90), (10, -81), (-4, -78)), COAT, 6, -.14)
    f.form(N((-37, -86, 1), (-30, -82), (-20, -77.4), (-8, -76.4), (6, -78), (17, -84), (22, -92, 1), (13, -93), (4, -90.6), (-4, -92), (-12, -96, 1), (-17, -90.4), (-26, -87)), COAT, 5, -.02); f.stroke(N((-36, -86), (-26, -86.4), (-17, -90), (-12, -95)), GOLD[2], .8); f.stroke(N((-12, -95), (-4, -91.4), (5, -90), (13, -92.2), (21, -91.6)), GOLD[2], .8)
    q = N((-8.6, -84))[0]; f.stroke([(q[0] - 5, q[1] + .6), (q[0] + 5.4, q[1])], SHIRT[3], .7); [f.stroke([(q[0] + u, q[1] - 2.6 + .3 * abs(u)), (q[0] + u + .8, q[1] + 2.8 - .3 * abs(u))], SHIRT[3], .55) for u in (-2, .6, 3)]; f.flat(np.hypot((X - q[0] + 5.4) / 2.6, (Y - q[1] - .5) / 2.) < 1, SHIRT[3]); f.flat(np.hypot(X - q[0] + 6, Y - q[1] - .2) < .8, COAT[0])
    for u, v_, L in ((14, -88, 13), (18, -90, 9)): q = N((u, v_))[0]; f.limb([q, (q[0] + 2 + wd * .6, q[1] + L * .5), (q[0] + .6 + wd * 1.6, q[1] + L)], (1.8, 1.7, .6), WEED, .08, n=20)
    if p['drink'] > 0:                                             # the sea climbs to his mouth by itself
        q = K((-15, -62))[0]; L = [G(-66, -1), G(-62, -40), G(-46, -84), (q[0] - 8, q[1] - 13), q]; m_, v2, u2, d2 = tube(L, (7, 4.6, 3.6, 3., 2.2), 70); f.glow(np.where(m_ & (u2 < p['drink']), (.98 - .55 * d2) * (.72 + .4 * noise(u2 * 40 - p['t'] * 30, d2 * 3, 5)), 0), SEA)
    if p['leak'] > 0:                                              # and leaves him by the holes
        for o, vx, L in ((n, -26, 1.), (Z((-24, -34))[0], -22, .8), (Z((2, -24))[0], -8, .7)): z = [(o[0] + vx * p['leak'] * k_ / 7 * L, o[1] - 5 * k_ / 7 * 2 + (GROUND - o[1] + 10) * (k_ / 7) ** 2) for k_ in range(8)]; m_, _, u2, d2 = tube(z, (1.3, 1.8, 2.4), 40); f.glow(np.where(m_ & (Y < GROUND), .95 - .5 * d2 - .3 * u2, 0), SEA)
    for x, y, r_ in p['coins']: f.orb(CX + x, min(GROUND - 1.4, GROUND + y), .8 + 1.8 * abs(math.cos(r_)), 2.2 if y < -1.5 else 1.3, GOLD, .2)
    f.p = p; return f
def idle(i):
    t, b, l, l2, l3 = sway(i)
    return figure(t=t, sq=1 + .012 * b, lean=-1. * l, gut=1 + .10 * b, head=(-.8 * l2, .4 * l2, .03 * l2), hat=(0, 0, .03 * l3), e=(-32 - .4 * l, -46 - .6 * l), w=(-41 - .8 * l2, -57 - 1.4 * l2), bl=-1.95 + .07 * l3, ch=(.3 * l2, .5 * l2, .02 * l3), weed=1.1 * l3, tail=1.4 * l3, eye={14: .5, 15: .12, 16: .6}.get(i, 1.))
AT = steps(BASE, None, dict(x=3, lean=5, sq=.96, gut=.9, head=(1, 1, .06), hat=(0, 0, .05), e=(-31, -56), w=(-31, -76), bl=-1.5, ch=(1, 1, .04), brow=.5, jaw=.1, weed=-1, tail=-1), dict(x=6, lean=10, sq=.91, wide=1.04, gut=1.1, head=(2, 1, .10), hat=(1, 0, .08), e=(-25, -76), w=(-6, -102), bl=-.75, ch=(2, 1, .08), brow=.8, jaw=.4, weed=-2, tail=-2), dict(x=8, lean=14, sq=.87, wide=1.07, gut=1.25, head=(2, 2, .14), e=(-22, -80), w=(4, -106), bl=-.25, f1=(-10, -5), ch=(3, 2, .10), brow=1., eye=1.1, jaw=.6, weed=-2.6, tail=-3),
    dict(x=-14, lean=-14, sq=1.04, wide=.97, gut=.8, head=(-1, 0, -.02), hat=(1, -4, -.10), e=(-34, -74), w=(-49, -88), bl=-2.3, f1=(-40, -8), f2=(6, -6), ch=(0, -5, -.10), jaw=1., eye=1.15, weed=4, tail=5), dict(x=-26, lean=-20, sq=.84, wide=1.08, gut=1.5, head=(-1, 3, -.06), hat=(-1, 0, -.12), e=(-38, -48), w=(-52, -33), bl=-3.55, f1=(-46, 0), f2=(-6, 0), ch=(2, 5, .10), jaw=.9, weed=1, tail=2, coins=((12, -44, .4), (22, -36, 1.4))), dict(x=-26, lean=-18, sq=.88, wide=1.05, gut=.9, hat=(0, 0, -.06), w=(-50, -30), bl=-3.62, ch=(1, 2, .04), jaw=.6, weed=-2, tail=-2, coins=((16, -24, 1.4), (30, -14, 2.4))),
    dict(x=-18, lean=-8, sq=.95, wide=1.01, gut=1.1, head=(0, 1, 0.), hat=(0, 0, 0.), e=(-36, -46), w=(-50, -42), bl=-3.0, f1=(-34, -4), f2=(-3, 0), ch=(0, 0, 0.), jaw=.3, brow=.5, eye=1., weed=1.6, tail=1, coins=((20, -1, 0), (38, -1, 1.2))), dict(x=-8, lean=-2, sq=.98, gut=.95, e=(-33, -46), w=(-44, -52), bl=-2.35, f1=(-22, 0), f2=(4, -3), brow=.2, weed=.6, tail=-.6, coins=()), dict(x=-2, lean=0, sq=1., gut=1., w=(-42, -56), bl=-2.05, f1=(-15, 0), f2=(10, 0), brow=0., weed=.2, tail=0.))
def attack(i):
    f = idle(0) if i == 0 else figure(**{**AT[i], 't': i / 10})
    if i == 4: sweep(f, CX - 22, GROUND - 62, 62, 5.3, 3.5, 18, 1.)
    if i == 5: sweep(f, CX - 30, GROUND - 54, 64, 4.3, 2.7, 17, .8); f.glow(blast(CX - 96, GROUND - 14, 13, 1., 3, .8) * (~f.solid), SEA); dust(f, CX - 60, GROUND - 1, 8, 26, 1., 2)
    if i == 6: dust(f, CX - 60, GROUND - 2, 8, 32, .7, 2)
    return f
LOW = dict(e=(-33, -42), w=(-37, -26), bl=2.35)
CT = steps(BASE, None, dict(lean=2, head=(0, 1, .06), hat=(0, 0, .04), e=(-33, -42), w=(-41, -44), bl=-2.6, eye=.6, brow=.3, gut=.7), dict(LOW, lean=4, sq=.97, head=(1, 0, .24), hat=(1, 0, .10), jaw=.7, eye=.7, gut=.5, bl=-3.6, weed=-1), dict(lean=5, sq=.99, head=(3, -1, .46), hat=(3, 0, .22), jaw=1.3, eye=1., gut=.8, bl=-3.75, drink=.62, weed=-1.6), dict(lean=5, sq=1.01, head=(4, -2, .52), jaw=1.4, gut=1.3, drink=1.), dict(gut=1.9, sq=1.02, eye=1.2, tail=2), dict(gut=2.5, sq=1.03, ch=(5, 1, .06), eye=1.25, tail=3), dict(gut=3.5, ch=(7, 1, .08), head=(4, -3, .50), wide=1.02), dict(gut=3.6, lean=2, sq=.98, head=(1, 0, .16), hat=(1, -3, .06), jaw=1.2, eye=.4, drink=0., leak=.5, weed=2, bl=-3.6), dict(gut=2.2, lean=0, head=(0, 0, .03), hat=(0, 0, 0.), jaw=.5, eye=.9, leak=.9, ch=(3, 0, .02), w=(-42, -38), bl=-2.9, tail=0), dict(gut=1.4, sq=.99, jaw=.3, leak=0., ch=(1, 0, 0.), e=(-32, -45), w=(-42, -52), bl=-2.2, weed=.4, eye=1.), None)
def cast(i):
    if i in (0, 11): return idle(0)
    f = figure(**{**CT[i], 't': i / 12})
    if 3 <= i <= 7: sparks(f, [(CX - 66 + 10 * math.sin(j * 2.1 + i), GROUND - 3 - (j * 5 + i * 7) % 26, .9 + .3 * (j % 2)) for j in range(6)], SEA)
    return f
HT = steps(BASE, dict(x=6, lean=12, sq=.96, gut=1.7, head=(3, -1, .22), hat=(2, -7, .24), e=(-30, -58), w=(-42, -72), bl=-1.2, jaw=1.2, eye=.25, brow=-1., ch=(4, -3, .14), leak=.35, weed=-4, tail=-4, f1=(-12, -5)), dict(x=10, lean=16, sq=.93, gut=1.2, head=(5, 0, .30), hat=(4, -12, .42), w=(-36, -80), bl=-.8, ch=(5, -4, .20), leak=.8, jaw=1.3, f1=(-8, -9), f2=(16, 0)), dict(x=9, lean=8, sq=.95, gut=.6, head=(2, 1, .10), hat=(1, -4, .16), e=(-31, -52), w=(-40, -66), bl=-1.5, ch=(2, 1, .05), leak=1., jaw=.7, eye=.6, weed=2, tail=3, f1=(-5, 0)), dict(x=5, lean=2, sq=.97, gut=.8, head=(0, 1, 0.), hat=(0, 0, -.04), e=(-32, -47), w=(-41, -56), bl=-1.8, ch=(0, 0, 0.), leak=0., jaw=.3, eye=.8, brow=.8, weed=2, tail=1, f1=(-9, 0), f2=(15, 0)), dict(x=2, lean=0, sq=.99, gut=1.1, hat=(0, 0, 0.), eye=1., brow=.7, weed=-.6, tail=-.6, f1=(-12, 0), f2=(13, 0)), dict(x=0, sq=1., gut=1., brow=.3, weed=0., tail=0., f1=(-13, 0), f2=(12, 0)), None)
def hurt(i): return idle(0) if i == 6 else figure(**{**HT[i], 't': i / 7})
DT = steps(BASE, dict(HT[0]), dict(HT[1]), dict(x=8, lean=6, sq=1., gut=2.2, head=(1, -1, .10), hat=(1, -5, .10), e=(-31, -54), w=(-41, -68), bl=-1.6, ch=(2, 0, .05), jaw=1., eye=1.25, leak=.5, weed=1, tail=0, f1=(-6, 0), f2=(17, 0)), dict(x=7, lean=0, sq=.92, gut=.9, head=(0, 2, -.04), hat=(0, 0, 0.), e=(-32, -46), w=(-42, -52), bl=-1.9, jaw=.8, eye=1., leak=1.1), dict(x=5, lean=-5, sq=.78, gut=-.1, wide=1.05, head=(-1, 3, -.14), e=(-32, -42), w=(-44, -38), bl=-2.6, ch=(3, 4, .02), eye=.8, leak=1.2, jaw=.6), dict(x=4, lean=-8, sq=.60, gut=-.7, wide=1.12, head=(-2, 6, -.24), hat=(0, 2, -.05), e=(-31, -34), w=(-46, -24), bl=-3.0, ch=(4, 6, -.02), eye=.6, leak=1., jaw=.4, weed=1.4), dict(x=3, lean=-9, sq=.42, gut=-1., wide=1.2, head=(-2, 10, -.26), hat=(-1, 1, -.04), sink=6, e=(-30, -28), w=(-46, -12), bl=-3.14, ch=(5, 8, 0.), eye=.4, leak=.7, jaw=.3),
    dict(x=2, lean=-8, sq=.30, gut=-1.2, wide=1.26, head=(-2, 20, -.22), hat=(-1, 0, .02), sink=15, w=(-45, -8), leak=.4, eye=.2), dict(sq=.24, wide=1.28, head=(-2, 26, -.12), hat=(-1, 0, .10), sink=20, w=(-45, -7), leak=0., eye=.1), dict(sink=22, head=(-2, 27, -.06), hat=(-1, 0, .02)))
def death(i):
    k = max(0., (i - 4) / 5); f = figure(**{**DT[min(i, len(DT) - 1)], 't': i / 17, 'coins': tuple((30 + (6 + 5 * a) * k ** .8, min(-1., -34 - (18 + 6 * (a % 3)) * k * (2. - k * 1.6) + 18 * k * k), k * (5 + a) if k < 1.3 else 0) for a in range(5)) if i > 4 else ()})
    if i > 4: q = min(1, (i - 4) / 6); d = ((X - CX + 4) / (58 * q)) ** 2 + ((Y - GROUND + .6) / 2.4) ** 2; m = (d < 1) & ~f.solid & (Y < GROUND + 1.4); f.ink(m, SEA[:3], .2 + .5 * noise(X * .16, Y * .9, 4)); f.norim |= m
    f.gone = {11: .10, 12: .27, 13: .47, 14: .68, 15: .90, 16: 9}.get(i, 0); return f
CLIPS = dict(idle=(idle, 24), attack=(attack, 10), cast=(cast, 12), hurt=(hurt, 7), death=(death, 17)); STRIKES = dict(attack=[5]); VOICE, LIGHT, BITS = 'walrus', SEA, COAT
