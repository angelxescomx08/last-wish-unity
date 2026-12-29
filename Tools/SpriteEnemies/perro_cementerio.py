"""Perro del Cementerio: skin, bone and bad conscience. The bone is not his, and he growls precisely because of that."""
import kit; CANVAS = (280, 160, 170, 136); kit.canvas(*CANVAS)
from kit import *
COAT = ramp('1e141c', '4e3a3c', '8c6e58', 'c6a478', 'eed8a8'); PATCH = ramp('1c1016', '40252a', '70423a', 'a0664c'); BONE = ramp('4a4450', '948c88', 'd4ccb4', 'fbf6e2'); GUM = ramp('3a0c1e', '8c2c40', 'd8686c'); RED = ramp('3a0c18', '8a1f2c', 'd04438', 'f49060'); IRON = ramp('14141f', '3c4152', '7a8294', 'c4ccd0'); NOSE = ramp('0c0a12', '2a2430', '6c6474')
GHOST = ramp('1e3c62', '3f86b4', '8ad8e4', 'f2ffff'); EARTH = ramp('1a1218', '3c2a2e', '64463c', '906a4c')
PALETTE = COAT + PATCH + BONE + GUM + RED + IRON + NOSE + EARTH
#  sp: the spine, from the neck to the rump; hd: middle of the head and its turn; e, p: elbow and paw (near, far); n, c, q: knee, hock and paw behind; tail; ear: where the tips of the ears swing; bone: middle and turn
BASE = dict(sp=((-19., -31.), (-7., -29.), (7., -36.), (19., -46.), (29., -50.)), hd=(-33., -34., .06), jaw=.12, snarl=1., eyes=.75, brow=.6, e1=(1., -7.), p1=(-33., -2.), e2=(7., -8.), p2=(-24., -2.), n1=(19., -24.), c1=(36., -17.), q1=(27., 0.), n2=(28., -26.), c2=(45., -18.), q2=(38., 0.),
            tail=((34., -54.), (42., -62.), (42., -75.), (50., -84.)), ear=(0., 0.), bone=(-41., -6., -.06), chain=0., clods=())
def figure(**kw):
    p = dict(BASE); p.update(kw); f = Fig(); G = lambda q: (CX + q[0], min(GROUND + .4, GROUND + q[1])) + tuple(q[2:]); L_ = lambda *L: [G(q) for q in L]; grain = lambda q, d: .14 * (noise(X * .4, Y * .4, 9) - .5)
    def bone(bx, by, r):                                           # somebody's thigh
        c, s = math.cos(r), math.sin(r); Q = lambda *L: [(CX + bx + u * c - v * s, min(GROUND - 1, GROUND + by + u * s + v * c)) for u, v in L]
        f.limb(Q((-14, 0), (0, .8), (14, 0)), (3., 2.3, 3.), BONE, .06, n=30)
        for u, v in ((-17, -2.6), (-16.4, 2.6), (17, -2.6), (16.4, 2.6)): z = Q((u, v))[0]; f.orb(z[0], z[1], 3.6, 3.3, BONE, .06)
        f.limb(Q((-15, 0), (15, 0)), (2.4, 2.4), BONE, .06, n=20, line=BONE[2]); f.stroke(Q((-6, .6), (-1, 1.6), (2, .4)), BONE[1], .5)
    def hind(hip, n, c, q, lo):                                   # a leg that is all sinew: thigh, a long shank and the hock behind
        h, n, c, q = G(hip), G(n), G(c), G(q)
        f.limb([c, ((c[0] + q[0]) / 2 + .6, (c[1] + q[1]) / 2), (q[0] + 2, q[1] - 3)], (2.7, 2.2, 2.4), COAT, lo, n=24); f.form([(q[0] - 7, q[1] - .4), (q[0] - 5, q[1] - 4), (q[0] + 1, q[1] - 5.4), (q[0] + 4.4, q[1] - 2), (q[0] + 3, q[1])], COAT, 3, lo + .05)
        for k in range(2): f.stroke([(q[0] - 4 + k * 3, q[1] - 2.6), (q[0] - 4.4 + k * 3, q[1] - .6)], COAT[0], .5)
        f.limb([(h[0] - 1, h[1] + 3), ((h[0] + n[0]) / 2 - 1.6, (h[1] + n[1]) / 2 + 1), n, ((n[0] + c[0]) / 2, (n[1] + c[1]) / 2 + .5), c], (8.4, 6.8, 4.4, 3., 2.5), COAT, lo + .02, grain, n=54)
        f.stroke([(n[0] + 3, n[1] - 1), ((n[0] + c[0]) / 2 + 1, (n[1] + c[1]) / 2 - 1), (c[0] - 1, c[1] - 1)], COAT[1], .6)
    def fore(a, e, q, lo):
        a, e, q = G(a), G(e), G(q); f.limb([a, ((a[0] + e[0]) / 2 + 1, (a[1] + e[1]) / 2), e, ((e[0] + q[0]) / 2, (e[1] + q[1]) / 2 - .6), (q[0] + 3, q[1] - 1.4)], (8.4, 5.6, 3.6, 2.7, 2.9), COAT, lo, grain, n=50)
        f.form([(q[0] - 6, q[1] + .6), (q[0] - 6, q[1] - 3), (q[0] - 1, q[1] - 5), (q[0] + 4.4, q[1] - 3.6), (q[0] + 4, q[1] + .8)], COAT, 3, lo + .08)
        for k in range(3): f.slab([(q[0] - 6.4 + k * 2.8, q[1] - 1.4), (q[0] - 4.6 + k * 2.8, q[1] - 1.4), (q[0] - 6.8 + k * 2.8, q[1] + 1.8)], IRON, .8)
    sp = p['sp']; S = L_(*sp); hip = sp[-1]
    hind((hip[0] + 5, hip[1] + 1), p['n2'], p['c2'], p['q2'], -.2); fore((sp[1][0] + 7, sp[1][1] + 6), p['e2'], p['p2'], -.2)
    f.limb(L_(*p['tail']), (3.4, 2.4, 1.9, 1.), COAT, -.02, n=50); z, z2 = curve(L_(*p['tail']), .60), curve(L_(*p['tail']), .74); f.limb([z, z2], (3., 2.9), BONE, .02, n=10); f.stroke([(z[0] - 2, z[1] - 1), (z2[0] + 2, z2[1] + 1)], BONE[1], .5)
    # one hide from the neck to the rump: deep keel, no belly at all
    n = 14; T = np.linspace(0, 1, n); C = [curve(S, t) for t in T]; U = np.interp(T, (0, .25, .5, .75, 1), (8, 10, 8, 7.4, 7.4)); D = np.interp(T, (0, .25, .42, .62, .78, 1), (9, 18, 17, 9, 6.5, 9)); N = []
    for i, t in enumerate(T): a, b = curve(S, max(0, t - .05)), curve(S, min(1, t + .05)); m = math.hypot(b[0] - a[0], b[1] - a[1]) or 1; N.append((-(b[1] - a[1]) / m, (b[0] - a[0]) / m))
    e = S[-1]; hide = f.form([(x, min(GROUND, y)) for x, y in [(C[i][0] - N[i][0] * U[i], C[i][1] - N[i][1] * U[i]) for i in range(n)] + [(e[0] + 7, e[1] - 2), (e[0] + 6.6, e[1] + 6)] + [(C[i][0] + N[i][0] * D[i], C[i][1] + N[i][1] * D[i]) for i in range(n - 1, -1, -1)]], COAT, 12, .03, .14)
    at = lambda t, v: (lambda c, a, b: (c[0] - (b[1] - a[1]) / (math.hypot(*(b - a)) or 1) * v, c[1] + (b[0] - a[0]) / (math.hypot(*(b - a)) or 1) * v))(curve(S, t), curve(S, max(0, t - .05)), curve(S, min(1, t + .05)))
    q = [at(t, v) for t, v in ((.44, -9.6), (.56, -10), (.7, -10), (.84, -10.4), (.90, -4), (.78, 1), (.64, -1), (.54, 0), (.45, -3))]; m = ring(q) & hide; w = relief(hide, 12) - .02; f.ink(m, PATCH, w)
    for k in range(6):                                            # you can count his ribs, and he knows
        t = .24 + .064 * k; r = [at(t + .03, -5), at(t + .045, 2), at(t + .03, 8 - .3 * k), at(t - .005, 13.4 - 1.1 * k)]; f.stroke(r, COAT[1], .9, hide); f.stroke([(x - 1.5, y - .3) for x, y in r], COAT[4], .55, hide)
    for k in range(9): z = at(.2 + .088 * k, -8.3 - (1.1 if k in (0, 1) else 0)); f.orb(z[0], z[1], 2., 1.7, PATCH if 3 <= k <= 6 else COAT, .16)
    hind(hip, p['n1'], p['c1'], p['q1'], .05); z = G((hip[0] - 1.6, hip[1] - 4)); f.orb(z[0], z[1], 3.4, 2.6, COAT, .2, .5, line=COAT[2])
    if p['bone']: bone(*p['bone'])
    fore((sp[1][0] - 1, sp[1][1] + 6), p['e1'], p['p1'], .08)
    # head
    hx_, hy_, r = p['hd']; hx_, hy_ = CX + hx_, GROUND + hy_; c, s = math.cos(r), math.sin(r); K = lambda *L: [(hx_ + q[0] * c - q[1] * s, hy_ + q[0] * s + q[1] * c) + tuple(q[2:]) for q in L]; j = p['jaw'] * 8; ex, ey = p['ear']; sn = p['snarl']
    nk = [S[0], ((S[0][0] + hx_) / 2 + 3, (S[0][1] + hy_) / 2 - .5), (hx_ + 6, hy_ + 2)]; f.limb(nk, (9.4, 8., 8.4), COAT, -.02, grain, n=24)
    f.form(K((0, -12), (7, -17), (13 + ex * .5, -13 + ey * .5), (17 + ex, -4 + ey, 1), (11 + ex * .5, -6 + ey * .4), (4, -8)), PATCH, 3, -.10)
    # collar with studs, and what is left of the chain
    a, b = curve(nk, .12), curve(nk, .34); d = math.atan2(b[1] - a[1], b[0] - a[0]); o = ((a[0] + b[0]) / 2, (a[1] + b[1]) / 2); u = (-math.sin(d), math.cos(d)); A = [(o[0] + u[0] * v + math.cos(d) * .9 * (1 - (v / 10) ** 2) * -2, o[1] + u[1] * v + math.sin(d) * 2 * (1 - (v / 10) ** 2) * -.9) for v in (-10.4, 0, 10.4)]; f.limb(A, (2.7, 2.9, 2.7), RED, .04, n=30)
    for t in (.12, .38, .64, .9): z = curve(A, t); f.slab([(z[0] - 2, z[1] + .6), (z[0] + 2, z[1] + 1.), (z[0] - 1.6 + (t - .5) * 3, z[1] - 4.6)], IRON, .85)
    z = curve(A, .04) if A[0][1] > A[2][1] else curve(A, .96); y = z[1]
    for k in range(3): x = z[0] + p['chain'] * (k + 1) * 1.6; y += 3.6; f.flat((np.abs(np.hypot((X - x) / (1. if k % 2 else 1.7), (Y - y) / 2.3) - 1) < .42), IRON[3 if k < 1 else 2])
    # lower jaw, tongue, then skull and muzzle in one stroke
    f.form(K((-2, 5), (-10, 7 + .7 * j), (-19, 7.4 + 1.25 * j), (-23, 7.8 + 1.5 * j), (-22, 11 + 1.5 * j), (-13, 12.4 + 1.1 * j), (-3, 12 + .5 * j), (5, 7)), COAT, 4, -.06, .1)
    if j > 1: f.flat(ring(K((-22, 4), (-21.6, 8 + 1.35 * j), (-12, 9 + .95 * j), (-2, 8 + .4 * j), (-1, 3))), GUM[0]); f.form(K((-4, 8 + .3 * j), (-12, 6.4 + .8 * j), (-19, 6 + 1.1 * j), (-17, 9 + 1.2 * j), (-8, 10 + .8 * j)), GUM, 2, .12)
    f.teeth(K((-21.6, 9 + 1.4 * j))[0], K((-8, 9.8 + .8 * j))[0], 5, -3.4 - .12 * j, BONE, .95)
    h = f.form(K((13, 2), (12, -8), (5, -14), (-4, -14), (-10, -10), (-19, -8.6), (-27, -7), (-30, -3), (-29, 2 - sn), (-22, 5 - 1.6 * sn), (-13, 5 - 1. * sn), (-7, 9.6), (-2, 12), (4, 9), (10, 8)), COAT, 8, .07, .14)
    f.ink(ring(K((-3, -14), (5, -14), (11, -8), (11, 0), (3, 1), (-4, -3), (-5, -9))) & h, PATCH, relief(h, 8) + .06); f.teeth(K((-27, 1.4 - sn))[0], K((-9, 5.4 - sn))[0], 6, 3.2 + .8 * sn, BONE, .98)
    f.stroke(K((-28, 1.6 - sn), (-21, 4.6 - 1.6 * sn), (-13, 4.8 - sn), (-7, 9)), GUM[1], .8)
    for k in range(3): f.stroke(K((-22 + k * 3.6, -7.4 + k * .4), (-21 + k * 3.4, -4.6), (-22.4 + k * 3.4, -2 - .5 * sn)), COAT[1], .55)       # the wrinkles of the snarl
    f.form(K((-26, -8.6), (-31, -8), (-33, -4.6), (-30.4, -2), (-26.6, -4)), NOSE, 2, .04); f.flat(ring(K((-31, -7), (-29, -7.4), (-28.6, -6.4), (-30.6, -6))), NOSE[2])
    for x, w, sl in ((-11.4, 2.9, .5), (-1.4, 3.7, -.45)):
        z = K((x, -4.4))[0]; f.flat((np.hypot((X - z[0]) / (w + 1.1), (Y - z[1]) / 3.7) < 1) & h, COAT[0]); f.eye(z[0], z[1], w, 3., GHOST, p['eyes'], sl * (1 + .5 * p['brow']) + r * .8, COAT[0], look=(-.8, .4), cut=h)
        if p['eyes'] > .3: f.flat((np.abs(X - z[0] + 1.1) < .7) & (np.abs(Y - z[1] - .2) < 1.1) & h, COAT[0])
        k = 1 if x < -5 else -1; b = 1.4 * p['brow']; f.form(K((x - 4.4 * k, -9.4), (x + 1 * k, -8.6 + b * .5), (x + 4.6 * k, -5.8 + b), (x + 3 * k, -5 + b), (x - 1 * k, -6.8 + b * .4), (x - 4.6 * k, -7)), COAT if k > 0 else PATCH, 2, .16)
        f.stroke(K((x - 2.6, .2), (x, 1.4), (x + 2.8, .2)), COAT[1], .6)
    # near ear, long, with a bite out of it
    f.form(K((3, -13), (10, -14), (15 + ex * .4, -7 + ey * .4), (18 + ex * .8, 3 + ey * .8), (17 + ex, 12 + ey), (13 + ex, 14 + ey), (12.4 + ex * .9, 9 + ey * .9, 1), (9 + ex, 11 + ey), (8 + ex * .7, 3 + ey * .7), (6, -5)), PATCH, 4, .08, .1); f.stroke(K((8, -11), (12 + ex * .5, -2 + ey * .5), (13 + ex * .8, 7 + ey * .8)), PATCH[1], .7)
    for x, y, r in p['clods']: f.orb(CX + x, min(GROUND - r * .7, GROUND + y), r, r * .85, EARTH, .14)
    f.p = p; return f
def idle(i):
    t, b, l, l2, l3 = sway(i); g = max(0., math.sin(tau * 2 * (t - .54))) if .54 < t < 1 else 0.; w = math.sin(tau * 4 * t) * (.3 < t < .55)       # he growls lower over the bone, and the tail gives him away
    return figure(sp=((-19 - .3 * l, -31 - .5 * b + g), (-7, -29 - .9 * b + .6 * g), (7, -36 - 1.2 * b), (19, -46 - .8 * l), (29, -50 - .8 * l)), hd=(-33 - .6 * l2 - 1.2 * g, -34 - .8 * l2 + 2.6 * g, .06 + .02 * l2 - .05 * g), jaw=.12 + .16 * g, snarl=1 + .5 * g, brow=.6 + .5 * g, ear=(1.4 * l3 + g, -.8 * l3 - g), chain=.5 * l3,
        tail=((34, -54 - .8 * l), (42 + .8 * l2, -62 - .5 * l), (42 + 1.8 * l3 + 3 * w, -75), (50 + 3 * l3 + 6 * w, -84 - 1.4 * l2 + abs(w))), eyes={5: .45, 6: .08, 7: .5}.get(i, .75 + .1 * g))
AT = steps(BASE, None, dict(sp=((-13, -35), (-1, -34), (11, -38), (21, -43), (29, -45)), hd=(-26, -41, .02), brow=.9, e1=(4, -14), p1=(-28, -2), e2=(11, -14), p2=(-19, -2), n1=(18, -20), c1=(38, -14), n2=(27, -22), c2=(46, -15), tail=((34, -46), (45, -48), (55, -42), (63, -46)), ear=(1, -1)), dict(sp=((-5, -39), (6, -36), (16, -34), (25, -32), (32, -32)), hd=(-17, -47, -.06), jaw=.35, snarl=1.4, brow=1.1, e1=(5, -18), p1=(-17, -1), e2=(14, -18), p2=(-8, -1), n1=(18, -16), c1=(43, -10), n2=(27, -18), c2=(51, -11), tail=((37, -30), (48, -24), (59, -22), (66, -30)), ear=(-1, 2)), dict(sp=((0, -36), (10, -31), (20, -28), (29, -27), (36, -29)), hd=(-12, -43, -.14), jaw=.7, eyes=.9, e1=(8, -16), p1=(-14, -1), e2=(16, -16), p2=(-5, -1), n1=(20, -14), c1=(47, -9), q1=(31, 0), n2=(29, -16), c2=(54, -10), q2=(42, 0), tail=((41, -27), (52, -18), (63, -16), (71, -24)), ear=(-2, 3)),
    dict(sp=((-52, -58), (-39, -57), (-24, -56), (-9, -52), (2, -47)), hd=(-67, -60, -.12), jaw=1.35, snarl=1.6, eyes=1., e1=(-54, -40), p1=(-76, -34), e2=(-44, -42), p2=(-62, -30), n1=(8, -32), c1=(27, -29), q1=(37, -19), n2=(14, -36), c2=(34, -35), q2=(46, -28), tail=((7, -51), (19, -57), (31, -54), (43, -60)), ear=(10, -16), chain=2.6), dict(sp=((-64, -46), (-51, -45), (-36, -48), (-21, -49), (-10, -46)), hd=(-80, -42, .14), jaw=.3, snarl=1.8, brow=1.3, e1=(-58, -22), p1=(-72, -1), e2=(-48, -23), p2=(-58, -1), n1=(-6, -28), c1=(12, -25), q1=(17, -12), n2=(1, -31), c2=(20, -30), q2=(28, -20), tail=((-5, -50), (6, -60), (18, -62), (29, -70)), ear=(3, -12), chain=-2.), dict(sp=((-62, -43), (-49, -43), (-35, -47), (-21, -48), (-10, -46)), hd=(-78, -45, .5), eyes=.6, n1=(-10, -22), c1=(8, -16), q1=(0, 0), n2=(0, -24), c2=(18, -17), q2=(12, 0), tail=((-5, -50), (4, -62), (4, -74), (14, -82)), ear=(-6, -8), chain=2.4),
    dict(sp=((-60, -44), (-47, -44), (-33, -47), (-20, -48), (-9, -46)), hd=(-75, -44, -.28), jaw=.4, tail=((-4, -50), (8, -58), (10, -70), (22, -74)), ear=(10, -6), chain=-2.4), dict(sp=((-34, -45), (-21, -45), (-7, -48), (6, -50), (16, -49)), hd=(-49, -48, -.05), jaw=.2, snarl=1.1, brow=.8, e1=(-20, -24), p1=(-34, -10), e2=(-10, -25), p2=(-22, -14), n1=(8, -25), c1=(26, -17), q1=(18, 0), n2=(18, -27), c2=(36, -18), q2=(29, 0), tail=((21, -53), (31, -58), (36, -68), (46, -72)), ear=(-4, 1), chain=1.), dict(sp=((-20, -36), (-8, -34), (6, -40), (18, -47), (28, -50)), hd=(-34, -40, .02), eyes=.75, snarl=1., brow=.6, e1=(0, -13), p1=(-33, -2), e2=(7, -14), p2=(-24, -2), **{k: BASE[k] for k in ('n1', 'c1', 'q1', 'n2', 'c2', 'q2')}, tail=((33, -54), (42, -60), (45, -72), (55, -77)), ear=(-1, 1), chain=-.5))
def attack(i):
    f = idle(0) if i == 0 else figure(**AT[i])
    if i == 4: dust(f, CX + 30, GROUND - 1, 7, 16, .9, 3, EARTH[1:])
    if i == 5: f.glow(blast(CX - 109, GROUND - 38, 16, 1., 5, .9) * (~f.solid), HEXED); dust(f, CX - 66, GROUND - 1, 6, 16, .7, 2, EARTH[1:])
    if i in (4, 5): s, l = f.solid.copy(), f.lit.copy(); [sweep(f, CX - 62, GROUND - 40 + 6 * k, 44 - 2 * k, 5.2 if i == 4 else 4.6, 3.7 if i == 4 else 2.9, 3.2, .8, BONE) for k in (-1, 1)]; f.lit = np.where(s, l, f.lit)
    return f
SIT = dict(sp=((-13., -55.), (-7., -45.), (3., -33.), (14., -22.), (22., -15.)), e1=(-7., -25.), p1=(-14., -1.), e2=(1., -25.), p2=(-5., -1.), n1=(2., -21.), c1=(30., -7.), q1=(9., 0.), n2=(9., -23.), c2=(36., -8.), q2=(18., 0.), tail=((29., -12.), (40., -5.), (52., -4.), (60., -10.)))
CT = steps(BASE, None, dict(hd=(-32, -42, .10), jaw=0., snarl=.2, brow=-.4, eyes=.95, sp=((-18, -35), (-6, -33), (7, -39), (19, -46), (29, -49)), e1=(1, -12), ear=(1, -4)), dict(sp=((-16, -46), (-6, -41), (6, -40), (18, -38), (27, -35)), hd=(-28, -56, .3), e1=(-4, -20), p1=(-24, -1), e2=(4, -20), p2=(-15, -1), n1=(13, -22), c1=(35, -12), q1=(20, 0), n2=(21, -24), c2=(42, -13), q2=(30, 0), tail=((33, -36), (44, -32), (54, -24), (63, -24)), ear=(0, 0)), dict(SIT, hd=(-21, -69, .75), jaw=.3, snarl=0., eyes=.4, ear=(2, 3)),
    dict(SIT, hd=(-20, -72, 1.0), jaw=.8, eyes=.12, brow=-.8, ear=(3, 4), chain=.6), dict(sp=((-13, -57), (-7, -47), (3, -34), (14, -22), (22, -15)), hd=(-20, -75, 1.12), jaw=1., ear=(4, 5), tail=((29, -12), (40, -6), (52, -6), (61, -14))), dict(hd=(-20, -75, 1.08), jaw=1.05, chain=-.6), dict(hd=(-20, -74, 1.12), jaw=.95, chain=.6, tail=((29, -12), (40, -5), (52, -4), (60, -10))), dict(hd=(-21, -72, .95), jaw=.7), dict(sp=((-15, -50), (-6, -43), (5, -38), (17, -34), (25, -30)), hd=(-27, -61, .3), jaw=.15, eyes=.8, brow=.5, snarl=.8, e1=(-4, -20), p1=(-24, -1), e2=(4, -20), p2=(-15, -1), n1=(12, -22), c1=(34, -11), q1=(18, 0), n2=(20, -24), c2=(41, -12), q2=(28, 0), tail=((31, -30), (42, -26), (52, -20), (61, -24)), ear=(-1, -2)), dict(new=1, sp=((-18, -35), (-6, -33), (7, -39), (19, -46), (29, -49)), hd=(-32, -40, .0), snarl=1.4, brow=1., eyes=.95, e1=(1, -12), tail=((34, -53), (43, -60), (45, -72), (54, -78)), ear=(-1, 1)), None)
def cast(i):
    if i in (0, 11): return idle(0)
    f = figure(**CT[i])
    if 4 <= i <= 8:                                                # the howl goes up in rings and what sleeps below answers
        d = np.hypot(X - CX + 34, Y - GROUND + 100); an = np.arctan2(Y - GROUND + 100, X - CX + 34); g = np.abs(((an + 2.2 + math.pi) % tau) - math.pi) < .95; k = i - 4; hot = np.zeros((H, W))
        for r in range(k * 7 - 1, 1, -8): hot = np.maximum(hot, np.where(g & (np.abs(d - 5 - r) < 1.3 - .012 * r), .46 - .006 * r, 0))
        for n, (x, h) in enumerate(((-58, 34), (-34, 24), (34, 26), (56, 38), (-74, 18), (72, 20))): hot = np.maximum(hot, tongue(CX + x, GROUND - 2 - 3 * k - 2 * ((k + n) % 2), h * min(1, .45 + .28 * k) * (1 if i < 8 else .6), 5.4, 5 * math.sin(k * 1.3 + n), k * .23 + n * .3) * (.50 if i < 8 else .38))
        f.glow(hot * (~f.solid), GHOST)
    return f
HT = steps(BASE, dict(sp=((-9, -38), (3, -38), (16, -42), (27, -45), (36, -45)), hd=(-19, -47, .55), jaw=.9, snarl=0., eyes=.15, brow=-1.2, e1=(-4, -18), p1=(-26, -14), e2=(8, -16), p2=(-12, -1), n1=(24, -22), c1=(44, -15), q1=(34, 0), n2=(33, -24), c2=(52, -16), q2=(45, 0), tail=((41, -46), (50, -38), (48, -26), (40, -20)), ear=(-4, -10), chain=-2.5, clods=((-50, -14, 1.8),)), dict(sp=((-4, -40), (8, -39), (20, -41), (31, -42), (40, -41)), hd=(-12, -51, .75), jaw=1.05, p1=(-22, -22), e1=(0, -20), ear=(-8, -12), chain=-3, tail=((45, -41), (53, -32), (48, -21), (38, -18)), clods=((-58, -22, 1.8),)), dict(sp=((-9, -36), (3, -34), (16, -38), (27, -42), (36, -43)), hd=(-22, -42, .3), jaw=.5, eyes=.35, e1=(4, -13), p1=(-26, -2), ear=(2, -4), chain=1, clods=((-66, -8, 1.8),)), dict(sp=((-15, -31), (-3, -30), (11, -36), (23, -44), (33, -47)), hd=(-28, -34, .1), jaw=.1, snarl=.6, eyes=.5, brow=-.3, e1=(3, -8), p1=(-32, -2), n1=(21, -23), c1=(39, -16), q1=(30, 0), n2=(30, -25), c2=(48, -17), q2=(41, 0), tail=((38, -50), (48, -52), (54, -46), (60, -50)), ear=(2, 1), chain=.5, clods=()), dict(sp=((-18, -30), (-6, -28), (8, -35), (20, -45), (30, -49)), hd=(-32, -32, .04), snarl=1.3, brow=.9, eyes=.7, p1=BASE['p1'], e1=BASE['e1'], n1=BASE['n1'], c1=BASE['c1'], q1=BASE['q1'], n2=BASE['n2'], c2=BASE['c2'], q2=BASE['q2'], p2=BASE['p2'], e2=BASE['e2'], tail=((35, -53), (44, -59), (48, -69), (58, -74)), ear=(0, 1)), dict(new=1, snarl=1.2, brow=.8, hd=(-33, -33, .05)), None)
def hurt(i): return idle(0) if i == 6 else figure(**HT[i])
DT = steps(BASE, dict(HT[0]), dict(HT[1]), dict(HT[2], hd=(-20, -48, .4), jaw=.7, eyes=.9, tail=((41, -42), (51, -36), (54, -26), (62, -22))), dict(sp=((-14, -34), (-2, -33), (11, -37), (23, -40), (32, -40)), hd=(-28, -40, .1), jaw=.3, snarl=0., eyes=.8, brow=-1., e1=(3, -12), p1=(-27, -2), n1=(20, -20), c1=(39, -13), q1=(28, 0), n2=(29, -21), c2=(47, -14), q2=(40, 0), tail=((37, -40), (47, -38), (55, -30), (64, -28)), ear=(0, 0), chain=0., clods=()), dict(sp=((-17, -27), (-5, -26), (9, -31), (21, -34), (31, -33)), hd=(-32, -32, .06), jaw=.1, eyes=.6, e1=(2, -7), p1=(-33, -2), e2=(8, -8), p2=(-22, -2), n1=(15, -17), c1=(38, -9), q1=(23, 0), n2=(23, -18), c2=(46, -10), q2=(34, 0), tail=((36, -31), (47, -26), (57, -16), (66, -12))), dict(sp=((-18, -21), (-6, -20), (9, -24), (21, -25), (31, -23)), hd=(-34, -25, .04), eyes=.45, n1=(8, -14), c1=(35, -6), q1=(16, 0), n2=(16, -15), c2=(42, -7), q2=(26, 0), tail=((37, -20), (48, -14), (58, -6), (68, -4)), ear=(1, 1)), dict(sp=((-19, -17), (-7, -16), (9, -18), (21, -18), (31, -16)), hd=(-36, -21, .02), eyes=.3, ear=(3, -2), n1=(4, -10), c1=(32, -5), q1=(12, 0), n2=(12, -11), c2=(40, -6), q2=(24, 0), tail=((37, -13), (48, -8), (58, -3), (69, -3))), dict(sp=((-19, -15), (-7, -14.5), (9, -16), (21, -16), (31, -14)), hd=(-37, -19, .0), eyes=.15, ear=(4, -4), tail=((37, -11), (47, -9), (56, -12), (64, -20))), dict(eyes=.05, tail=((37, -11), (48, -6), (58, -3), (69, -2))), dict(tail=((37, -11), (47, -8), (56, -9), (65, -14)), eyes=0.), dict(tail=((37, -11), (48, -6), (58, -3), (69, -2))))
def death(i):
    f = figure(**DT[min(i, len(DT) - 1)])
    if i in (5, 6): dust(f, CX + 4, GROUND - 1, 9, 38, .8 if i == 5 else .5, 4, EARTH[1:])
    f.gone = {11: .10, 12: .27, 13: .47, 14: .68, 15: .90, 16: 9}.get(i, 0); return f
CLIPS = dict(idle=(idle, 24), attack=(attack, 10), cast=(cast, 12), hurt=(hurt, 7), death=(death, 17)); STRIKES = dict(attack=[5]); VOICE, LIGHT, BITS = 'emberhound', GHOST, BONE
