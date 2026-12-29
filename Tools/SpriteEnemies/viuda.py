"""Viuda de Negro: black silk, eight needles folded at her back and a glass that is never quite empty. The seven rings on her chain do not match."""
import kit; CANVAS = (330, 194, 200, 172); kit.canvas(*CANVAS)
from kit import *
SILK = ramp('04060b', '0b121b', '17242f', '2b4350', '6d979c'); CRIM = ramp('26060f', '64102a', 'ac1c3a', 'e8475a', 'ffa690'); SKIN = ramp('3e2c4c', '8c7394', 'cbb4c0', 'f0e2e0', 'ffffff'); SHELL = ramp('05050c', '0d0e1c', '1a1d33', '363d60', '8490c2', 'f6f8ff'); STEEL = ramp('2e3550', '7d8aa4', 'c8d2dc', 'ffffff'); GOLD = ramp('4a2410', 'a0621c', 'e8b03c', 'ffeaa0'); BLOOD = ramp('4c0616', 'a80f30', 'f22c4a', 'ff8c80', 'ffe8dc'); WEB = ramp('38406c', '7c86b4', 'c0cae4', 'f4f8ff', 'ffffff')
PALETTE = SILK + CRIM + SKIN + SHELL + STEEL + GOLD
#  E, V: elbow and wrist of the arm of the glass; cup: how it is tilted and how full; loose: the glass, when it is nobody's; e, w: the other arm; gut, fat: her abdomen (x, y, turn) and its size; kiss: the lips; fang: the mouth that is under them; mini: the four small eyes
#  legs: the eight needles, each one knee and point, counted from the hat outwards: four of the left, four of the right
REST = ((-20., -122., -47., -112.), (-42., -112., -64., -88.), (-50., -92., -66., -62.), (-44., -70., -53., -36.), (24., -126., 50., -118.), (46., -116., 70., -94.), (58., -96., 78., -66.), (58., -74., 72., -36.))
BASE = dict(x=0., y=0., lean=0., sq=1., wide=1., hip=0., legs=REST, head=(0., 0., 0.), hat=(0., 0., 0.), eyes=.8, kiss=0., fang=0., E=(-22., -56.), V=(-32., -66.), cup=(0., .8), cupon=1, e=(21., -61.), w=(9.5, -49.), gut=(0., 0., 0.), hem=0., rings=0., t=0., veil=0., pulse=0., fat=1., mini=1., loose=None)
def figure(**kw):
    p = dict(BASE); p.update(kw); f = Fig(); at0 = bend(p['x'], p['y'], p['lean'], p['sq'], p['wide'], 104.); hp = p['hip']; at = lambda q: at0((q[0] + hp * math.sin(math.pi * min(1, max(0, -q[1] / 78.))), q[1]) + tuple(q[2:])); P = lambda *L: [at(q) for q in L]; h_ = p['hem']; G = lambda u, v: (CX + p['x'] + u, min(GROUND + .4, GROUND + v))
    def needle(root, L, lo, sg):                                   # thick and black to the knee, then thinner and thinner until it is only steel
        a = at(root); k = G(L[0], L[1]); b = G(L[2], L[3]); d = math.hypot(k[0] - a[0], k[1] - a[1]) or 1; n = (-(k[1] - a[1]) / d, (k[0] - a[0]) / d); n = n if n[1] < 0 else (-n[0], -n[1]); m = ((a[0] + k[0]) / 2 + n[0] * 3, (a[1] + k[1]) / 2 + n[1] * 3); d2 = math.hypot(b[0] - k[0], b[1] - k[1]) or 1; u = ((b[0] - k[0]) / d2, (b[1] - k[1]) / d2); o = (-u[1], u[0]); o = o if o[0] * sg > 0 else (-o[0], -o[1]); z = ((k[0] + b[0]) / 2 + o[0] * d2 * .10, (k[1] + b[1]) / 2 + o[1] * d2 * .10)
        th = 1 + max(0, d2 - 50) / 160; f.limb([k, z, b], (2.4 * th, 1.9 * th, 1.2 * th, .6), SHELL, lo - .02, n=int(40 + d2)); c_ = curve([k, z, b], np.linspace(.46, 1, 9)); f.stroke([tuple(q) for q in c_], STEEL[2 if lo > -.1 else 1], .75, n=int(40 + d2)); q = curve([k, z, b], .42); f.flat(np.hypot(X - q[0], Y - q[1]) < 2.1, CRIM[2])
        f.limb([a, ((a[0] + m[0]) / 2, (a[1] + m[1]) / 2), m, ((k[0] + m[0]) / 2 + n[0] * .8, (k[1] + m[1]) / 2 + n[1] * .8), k], (2.6, 3.4, 3.8, 3., 2.4), SHELL, lo + .04, n=44); f.stroke([(a[0] + n[0] * 1.4, a[1] + n[1] * 1.4), (m[0] + n[0] * 1.8, m[1] + n[1] * 1.8), (k[0] + n[0] * .6, k[1] + n[1] * .6)], SHELL[4 if lo > -.1 else 3], .55); f.orb(k[0], k[1], 2.7, 2.7, CRIM, .02 + lo)
    for j in (3, 2, 1, 0): needle((-1, -72 - (3 - j) * 1.5), p['legs'][j], -.14 + .03 * (j % 2), -1)
    for j in (7, 6, 5, 4): needle((7, -72 - (7 - j) * 1.5), p['legs'][j], -.02 + .03 * (j % 2), 1)
    # what other ladies fake with a bustle
    gx, gy, gr = p['gut']; A = about((14, -50), gr, (gx, gy), p['fat']); c0 = A((30, -54)); cc = at(c0); cc = (cc[0], min(cc[1], GROUND - 15 * p['fat'])); kq = max(.85, p['sq']); K = lambda *L: [(cc[0] + A(q)[0] - c0[0], min(GROUND + .4, cc[1] + (A(q)[1] - c0[1]) * kq)) + tuple(q[2:]) for q in L]
    m = f.form(K((8, -54), (13, -64), (24, -71), (37, -72), (47, -64), (51, -54, 1), (46, -44), (34, -37), (20, -38), (10, -45)), SHELL, 15, -.05); c1 = K((30, -56))[0]
    f.stroke(K((17, -61), (24, -66.4), (33, -68)), SHELL[5], 1.4, m); f.stroke(K((14, -57), (16, -60)), SHELL[4], 1., m); f.stroke(K((22, -41), (34, -41.6), (44, -48)), SHELL[3], .8, m)
    f.flat(poly(K((24, -63), (36.4, -64.6), (30.8, -55.4), (37.4, -46.4), (25.4, -45), (29.6, -54.6))) & m, CRIM[2]); f.flat(poly(K((26.4, -61.4), (34, -62.6), (30.6, -57), (30, -56.4))) & m, CRIM[3])
    if p['pulse']: g = poly(K((24, -63), (36.4, -64.6), (30.8, -55.4), (37.4, -46.4), (25.4, -45), (29.6, -54.6))) & m; f.glow(np.where(g, (1.1 - np.hypot(X - c1[0], Y - c1[1]) / 14) * p['pulse'], 0), BLOOD)
    f.form(K((47, -58), (53, -59), (57, -54, 1), (52, -50), (47, -51)), SHELL, 2, .0)
    # the gown: tight to the knee, and from there a wave of black over a wave of red
    T = lambda *L: [at((u + h_ * max(0, 1 + v / 34.), v) + tuple(z)) for u, v, *z in L]
    f.robe(T((-13, -21), (0, -19), (14, -21)), T((-35, -2), (-24, .4), (-10, -.6), (4, .4), (18, -.6), (32, .4), (44, -1)), CRIM, 13, -.02)
    m = f.form(T((-7, -56), (8, -56), (15, -48), (18, -38), (14, -27), (15, -19), (24, -11), (39, -5, 1), (33, -5.4), (28, -8.6, 1), (21, -3.6), (15, -7.6, 1), (8, -3), (1, -7, 1), (-6, -3), (-12, -7.4, 1), (-18, -3.8), (-23, -8, 1), (-31, -4.4, 1), (-20, -13), (-14, -20), (-13, -29), (-14, -39), (-11, -49)), SILK, 10, -.10)
    for a, b, c, d in (((-6, -30), (-9, -16), (-18, -5), 0), ((2, -30), (2, -16), (-1, -5), 0), ((9, -30), (12, -16), (21, -6), 0), ((-9, -34), (-11, -20), (-24, -8), 4), ((-1, -28), (-3, -16), (-9, -5), 3), ((6, -30), (8, -16), (12, -6), 3)): f.stroke(T(a, b, c), SILK[d], .8 if d == 0 else .6, m)
    # lace on the hip: she makes it herself
    o_ = (-13, -40); R = [(-6, -56), (3, -49), (7, -38), (3, -26), (-9, -20)]; [f.stroke(T(o_, q), SILK[4], .45, m) for q in R]
    for u in (.5, .92): L = [(o_[0] + (q[0] - o_[0]) * u, o_[1] + (q[1] - o_[1]) * u) for q in R]; [f.stroke(T(a, ((a[0] + b[0]) / 2 * .9 + o_[0] * .1, (a[1] + b[1]) / 2 * .9 + o_[1] * .1), b), SILK[4], .45, m) for a, b in zip(L, L[1:])]
    # corset: red, laced, and tighter than it is wise to breathe in
    m = f.form(P((-10, -74), (-14, -67), (-11, -61), (-7, -55), (0, -52, 1), (8, -55), (11, -62), (12, -70), (9, -76), (0, -74)), CRIM, 6, .02); [f.stroke(P((a, -73), (a * .8 + .4, -63), (a * .6 + .8, -55)), CRIM[1], .55, m) for a in (-9, 4, 9)]
    for k in range(4): y = -70 + 4.2 * k; f.stroke(P((-6.4 + k * .5, y), (-1.4 + k * .3, y + 3)), SILK[0], .6); f.stroke(P((-1.4 + k * .3, y), (-6.4 + k * .5, y + 3)), SILK[0], .6)
    # the chain with the seven rings
    r_ = p['rings']; L = [(-7, -54), (-8 + r_ * .4, -45), (-1 + r_, -38), (8 + r_ * .8, -42), (11, -52)]; f.stroke(P(*L), GOLD[1], .5)
    for k in range(7): z = curve(P(*L), .10 + .8 * k / 6); z = (z[0] + r_ * .3, z[1] + 1.8); f.flat(np.abs(np.hypot(X - z[0], Y - z[1]) - 1.5) < .75, GOLD[2 + (k % 2)])
    # shoulders and neck
    f.form(P((-10, -73), (-8, -78), (-2, -80.6), (4, -80.6), (11, -77.6), (12, -72), (6, -71), (0, -73.4), (-5, -71)), SKIN, 4, .04); f.stroke(P((-6, -76), (-2, -74.6), (0, -72.6)), SKIN[1], .5)
    f.form(P((-4, -88), (4, -89), (5, -79), (-1, -77), (-4, -79)), SKIN, 3, -.10)
    # far arm: a long glove, two fingers and a glass
    def far():
        S0, E, V = (-8, -75), p['E'], p['V']; f.limb(P(S0, ((S0[0] + E[0]) / 2 - .4, (S0[1] + E[1]) / 2 + 1)), (3.4, 3.), SKIN, -.06, n=16); f.limb(P(((S0[0] * .55 + E[0] * .45), (S0[1] * .55 + E[1] * .45) + .6), E, ((E[0] + V[0]) / 2 - .6, (E[1] + V[1]) / 2 + .4), V), (3.6, 3.4, 2.9, 2.2), SILK, -.06, n=40); f.stroke(P((E[0] - 1.4, E[1] - 1), (V[0] - .8, V[1] + 1)), SILK[4], .5)
        v = at(V); glass(v, *p['cup']) if p['cupon'] else None
        for d, (q1, q2) in enumerate((((-3.4, -4), (-1, -6.6)), ((-3.8, -1.4), (.4, -3.4)), ((-3.2, 1), (1, -.4)))): f.limb([(v[0] + 1, v[1] - 1 + d), (v[0] + q1[0], v[1] + q1[1]), (v[0] + q2[0], v[1] + q2[1])], (1.7, 1.4, .8), SILK, .16, n=14, line=SILK[0])
    def glass(v, a, full):
        c, s = math.cos(a), math.sin(a); C = lambda *L: [(v[0] - 1 + u * c - w_ * s, v[1] - 3 + u * s + w_ * c) + tuple(z) for u, w_, *z in L]
        f.stroke(C((0, 5), (0, -6)), STEEL[2], .8, np.ones((H, W), bool)); f.flat(poly(C((-4, 5), (4, 5), (4, 6.4), (-4, 6.4))), STEEL[2])
        g = ring(C((-6, -19), (-6.6, -12), (-3.6, -7), (0, -5.6), (3.6, -7), (6.6, -12), (6, -19))); f.part(g, SHELL, .40 + .1 * (X < C((-2, 0))[0][0])); lv = -7 - 11 * full; wm = g & (Y > v[1] - 3 + lv) & ~(grow(~g)); f.flat(wm, BLOOD[1]); f.flat(wm & (Y < v[1] - 3 + lv + 1.6), BLOOD[2]); f.stroke(C((-6, -19), (-6.6, -12), (-3.6, -7), (0, -5.6)), STEEL[3], .5); f.stroke(C((3.6, -7), (6.6, -12), (6, -19)), STEEL[1], .5); f.stroke(C((-6, -19), (6, -19)), STEEL[2], .5); f.stroke(C((-4, -16), (-4.2, -11)), STEEL[3], .6)
    far()
    if p['loose']: glass(G(*p['loose'][:2]), *p['loose'][2:])
    # hat (its lining, first), hair, face
    o_ = at((-1 + p['head'][0], -84 + p['head'][1])); hd = about((-1, -84), p['head'][2] + .010 * p['lean'], (o_[0] + 1, o_[1] + 84), 1.16); Q = lambda *L: [hd(q) for q in L]; hb = about((0, -103), p['hat'][2], p['hat'][:2], .93); N = lambda *L: Q(*[hb(q) for q in L]); j = p['fang']
    f.form(N((-13, -106), (-12, -114), (-7, -119), (3, -121), (13, -117), (16, -108), (12, -103)), SILK, 7, -.10); f.stroke(N((-12, -108.6), (0, -111.6), (15, -108)), CRIM[2], 1.5)
    # feathers of something that also got too close
    vl = p['veil']
    for (u, v), (a, b), (c, d), lo in (((12, -112), (27, -124), (39 + 2 * vl, -114 + vl), -.04), ((13, -109), (28, -114), (37 + 2 * vl, -101 + 1.6 * vl), .06)):
        f.form(N((u, v), ((u + a) / 2 - 1, (v + b) / 2 - 4), (a, b - 2), (c, d, 1), (a - 1, b + 6), ((u + a) / 2 + 1, (v + b) / 2 + 3)), SILK, 3, lo - .06); f.stroke(N((u, v), (a, b + 1.6), (c - 1, d - 1)), SILK[4], .5)
        for k in (.4, .6, .8): z = curve([(u, v), (a, b + 1.6), (c, d)], k); f.stroke(N(tuple(z), (z[0] + 3, z[1] + 4)), SILK[0], .5)
    m = f.form(N((-36, -100), (-30, -107), (-14, -112), (4, -113), (20, -109), (31, -101), (32, -95), (22, -91), (2, -89.6), (-16, -90.6), (-31, -94)), SILK, 4, -.04)
    inn = ring(N((-32, -99.4), (-26, -104.6), (-12, -108.6), (4, -109.4), (18, -106), (27, -100), (27, -96), (19, -93.4), (2, -92), (-14, -92.8), (-28, -95.6))); c_ = N((-1, -100))[0]; an = np.arctan2((Y - c_[1]) * 2.6, X - c_[0]); f.ink(inn & m, CRIM, .30 + .13 * np.sin(an * 26) + .10 * (X < c_[0])); f.flat(grow(inn) & ~inn & m, SILK[0])
    f.form(Q((2, -103), (11, -102), (16, -95), (14, -87), (7, -84), (2, -88)), SILK, 5, .06); f.stroke(Q((5, -99), (10, -98), (12.4, -93.6)), SILK[4], .6); f.stroke(Q((5, -93), (9, -92), (10, -88)), SILK[0], .6)     # a bun wound like a cocoon
    h = f.form(Q((-10, -103), (0, -105), (7, -99), (7.4, -91), (2, -85), (-5, -81.4 + 4 * j), (-10, -83 + 3 * j), (-12.6, -89), (-13, -96)), SKIN, 6, .09)
    f.form(Q((-13.4, -98, 1), (-12, -105), (-3, -108), (6, -106), (11, -99), (9.6, -90), (6.4, -86, 1), (6.4, -94), (3, -100), (-3, -102.6), (-9, -101)), SILK, 3, .02); f.stroke(Q((-10, -103), (-3, -105.4), (4, -103.6), (8, -98)), SILK[4], .6)
    # eight eyes, and all of them have already chosen
    ey = p['eyes']
    for x, y, rx, ry, sl in ((-9.6, -92, 2.5, 2.6, .5), (-1.6, -91.6, 3.4, 2.9, -.42)):
        z = Q((x, y))[0]; f.flat((np.hypot((X - z[0]) / (rx + 1.2), (Y - z[1]) / (ry + 1.1)) < 1) & h, SKIN[1]); f.eye(z[0], z[1], rx, ry, BLOOD, ey, sl, SILK[0], look=(-.8, .3), cut=h, k=1.1); sg = 1 if x > -5 else -1; f.stroke(Q((x - rx * sg, y - .6), (x, y - ry - .2), (x + (rx + .6) * sg, y - ry * .7), (x + (rx + 3) * sg, y - ry - 1.4)), SILK[0], .75)
    for x, y in ((-10.6, -97.4), (-7, -99), (-2.6, -98.8), (1.6, -97)): z = Q((x, y))[0]; f.flat(np.hypot(X - z[0], Y - z[1]) < 1.5, SILK[0]); f.glow(np.where((np.abs(X - z[0]) < .9) & (np.abs(Y - z[1]) < .9), .62 * p['mini'], 0), BLOOD)
    if j < .1:
        k = p['kiss']; f.form(Q((-9.4 - k, -86.2 - .4 * k), (-7.6 - k, -87.2 - .5 * k), (-5 - k * .6, -86.3), (-7.2 - k, -84.8 + .6 * k)), CRIM[1:4], 1, -.05, line=SKIN[1]); f.stroke(Q((-9 - k, -86.1), (-6 - k * .6, -86.2)), CRIM[0], .35); f.stroke(Q((-7.4, -91), (-8.4, -88.8), (-6.8, -88.6)), SKIN[1], .45); f.flat(np.hypot(X - Q((-2.4, -85.6))[0][0], Y - Q((-2.4, -85.6))[0][1]) < .7, SILK[0])
    else:                                                          # the mouth she does not show at table
        f.flat(ring(Q((-11.4, -88), (-6, -89), (0, -88), (-1, -83 + 2 * j), (-5, -80.6 + 4.6 * j), (-9.6, -82 + 3.6 * j))), CRIM[0]); f.glow(np.where(ring(Q((-8.6, -85), (-4, -86), (-3, -82 + 2 * j), (-7, -81 + 3 * j))), .42, 0), BLOOD)
        for x, l in ((-9.6, 6.4), (-2.4, 7)): f.form(Q((x - 1.5, -88.4), (x + 1.5, -88.4), (x + 1, -85), (x - .4, -88 + l * (.6 + .6 * j), 1), (x - 1.4, -85)), STEEL, 2, .3)
    # choker, and the near arm on the hip
    f.stroke(P((-4, -81), (0, -79.6), (4.6, -81)), SILK[0], 1.2); z = at((-1.6, -79.4)); f.orb(z[0], z[1], 1.7, 1.9, CRIM, .2)
    S0, E, V = (9.6, -74.6), p['e'], p['w']; f.limb(P(S0, ((S0[0] + E[0]) / 2 + .6, (S0[1] + E[1]) / 2 - .6)), (4., 3.4), SKIN, .02, n=16); f.limb(P((S0[0] * .58 + E[0] * .42, S0[1] * .58 + E[1] * .42 - .4), E, ((E[0] + V[0]) / 2 + .6, (E[1] + V[1]) / 2), V), (4., 3.8, 3.2, 2.5), SILK, -.02, n=40); f.stroke(P((E[0] - 1.6, E[1] - 2.4), (E[0] - .4, E[1]), (V[0] + 1, V[1] - 1.6)), SILK[4], .55)
    L = math.hypot(V[0] - E[0], V[1] - E[1]) or 1; u = ((V[0] - E[0]) / L, (V[1] - E[1]) / L); n = (-u[1], u[0]); q = lambda a, b: (V[0] + u[0] * a + n[0] * b, V[1] + u[1] * a + n[1] * b)
    for d in (-1.8, 0, 1.8): f.limb(P(q(1, d * .6), q(4, d * 1.1), q(7.4, d * 1.9)), (1.7, 1.4, .7), SILK, .14, n=14, line=SILK[0])
    z = at(q(4.6, 0)); f.flat(np.hypot(X - z[0], Y - z[1]) < .9, GOLD[3])
    f.p = p; return f
WAVE = lambda L, t, k=1.: tuple((a + .7 * k * math.sin(tau * (t - .09 * j)), b + 1.3 * k * math.sin(tau * (t - .09 * j)), c + 1.6 * k * math.sin(tau * (t - .14 - .09 * j)), d + 2.4 * k * math.sin(tau * (t - .14 - .09 * j))) for j, (a, b, c, d) in enumerate(L))
def idle(i):
    t, b, l, l2, l3 = sway(i); s = math.sin(tau * 2 * t); sip = {12: .35, 13: .8, 14: 1., 15: 1., 16: .8, 17: .35}.get(i, 0)          # one sip per breath, and her eyes go out one after the other
    return figure(t=t, sq=1 + .010 * b, lean=.8 * l, hip=1.5 * l, legs=WAVE(REST, t), head=(-.6 * l2 - 1. * sip, .3 * l2 + .5 * sip, .03 * l2 + .05 * sip), hat=(0, 0, .015 * l3), E=(-22 + 2.6 * sip, -56 - 2.5 * sip + .4 * l), V=(-32 + .8 * l2 + 7.4 * sip, -66 - .6 * l2 - 1.4 * sip), cup=(.10 * s * (1 - sip) + .52 * sip, .8 - .10 * sip), e=(21 + .4 * l, -61 - .3 * l), gut=(.4 * l2, .6 * b, .035 * l3), fat=1 + .02 * b, hem=1.2 * l3, rings=1.4 * l3, veil=.9 * l3, eyes={5: .45, 6: .1, 7: .5}.get(i, .8), mini=0. if i in (7, 8) else 1.)
GATHER = ((-10., -126., -40., -128.), (-26., -120., -56., -108.), (-34., -104., -60., -84.), (-34., -84., -56., -60.), (22., -128., -8., -134.), (36., -124., 8., -132.), (52., -108., 34., -128.), (56., -86., 50., -114.))
HIGH = ((-6., -128., -38., -134.), (-20., -124., -54., -120.), (-26., -110., -60., -100.), (-28., -92., -58., -78.), (24., -130., -8., -139.), (38., -126., 8., -139.), (50., -114., 24., -136.), (56., -96., 42., -126.))
STAB1 = ((-34., -116., -76., -108.), (-42., -106., -84., -88.), (-44., -90., -86., -66.), (-40., -74., -78., -46.), (-14., -128., -62., -126.), (10., -130., -38., -138.), (38., -122., 10., -138.), (54., -100., 50., -128.))
STAB2 = ((-46., -98., -104., -76.), (-50., -90., -110., -56.), (-48., -76., -108., -36.), (-42., -58., -98., -16.), (-26., -114., -84., -96.), (6., -122., -40., -124.), (36., -116., 16., -136.), (52., -98., 58., -126.))
MIDR = ((-26., -118., -60., -104.), (-44., -108., -74., -80.), (-50., -90., -76., -54.), (-44., -70., -62., -32.), (10., -128., -16., -138.), (34., -122., 46., -110.), (52., -100., 70., -76.), (56., -76., 70., -42.))
AT = steps(BASE, None,
    dict(lean=3, hip=3, legs=GATHER, head=(1, 0, .05), E=(-19, -58), V=(-24, -68), cup=(.15, .8), e=(22, -60), w=(10, -48), gut=(1, -1, -.12), hem=-1.5, rings=-1.5, eyes=.9),
    dict(x=4, lean=7, sq=.98, hip=5, legs=HIGH, head=(2, 1, .08), E=(-16, -58), V=(-20, -70), cup=(.05, .8), gut=(2, -2, -.22), hem=-3, rings=-2.5, veil=1, eyes=1., pulse=.3),
    dict(x=7, lean=11, sq=.96, wide=1.02, hip=6, legs=HIGH, head=(2, 2, .10), E=(-14, -58), V=(-15, -70), cup=(-.1, .8), gut=(2, -3, -.30), hem=-4, rings=-3, veil=2, eyes=1.1, pulse=.6),
    dict(x=-12, lean=-8, sq=1.02, wide=.98, hip=-2, legs=STAB1, head=(-2, 0, -.05), kiss=1.2, E=(-18, -56), V=(-22, -65), cup=(-.3, .8), e=(24, -64), w=(24, -46), gut=(3, -1, -.05), hem=5, rings=4, veil=-3, pulse=.8),
    dict(x=-26, lean=-17, sq=.95, wide=1.02, hip=-5, legs=STAB2, head=(-4, 2, -.10), kiss=2.2, E=(-17, -53), V=(-24, -61), cup=(-.45, .7), e=(26, -67), w=(35, -58), gut=(4, 1, .12), hem=9, rings=5, veil=-3, eyes=1.1, pulse=1.),
    dict(x=-26, lean=-15, sq=.96, legs=tuple((a + 1, b + 1, c + 3, d + 2) for a, b, c, d in STAB2), kiss=1.4, cup=(-.2, .7), w=(34, -55), hem=4, rings=1, veil=0, pulse=.7),
    dict(x=-17, lean=-6, sq=.99, wide=1., hip=0, legs=MIDR, head=(-1, 1, 0.), kiss=.3, E=(-20, -55), V=(-27, -65), cup=(.2, .7), e=(23, -63), w=(18, -46), gut=(1, 0, .06), hem=-2, rings=-2, veil=1.5, eyes=.9, pulse=.3),
    dict(x=-8, lean=-1, sq=1., hip=2, legs=tuple(tuple((p_ + q_ * 2) / 3 for p_, q_ in zip(a, b)) for a, b in zip(MIDR, REST)), head=(0, 0, .03), kiss=0., E=(-22, -56), V=(-31, -66), cup=(-.12, .75), e=(21, -61), w=(11, -48), gut=(0, 0, -.04), hem=-2, rings=1, veil=-.6, pulse=0.),
    dict(x=-2, lean=0, hip=0, legs=REST, head=(0, 0, 0.), V=(-32, -66), cup=(.06, .8), w=(9.5, -49), gut=(0, 0, 0.), hem=.6, rings=-.5, veil=.2, eyes=.8))
def heart(f, x, y, r, k, t=0.):                                    # what is left on the cheek
    u, v = (X - CX - x) / r, -(Y - GROUND - y) / r + .15; g = (u * u + v * v - 1) ** 3 - u * u * v ** 3 < 0; f.glow(np.where(g, k * (1.05 - .45 * np.hypot(u + .3, v - .3)) - .5 * t * noise(X * .5, Y * .5, 4), 0), BLOOD)
def cuts(f, L, k, w=1.6):
    for a, b in L: m_, _, u, d = tube([(CX + a[0], GROUND + a[1]), (CX + (a[0] + b[0]) / 2, GROUND + (a[1] + b[1]) / 2 + 3), (CX + b[0], GROUND + b[1])], (.3, w, .3), 40); f.glow(np.where(m_, (1.05 - .5 * d) * k, 0), BLOOD)
def attack(i):
    f = idle(0) if i == 0 else figure(**{**AT[i], 't': i / 10})
    if i == 4: [f.glow(tube([(CX - 30 + 4 * k, GROUND - 124 + 14 * k), (CX - 62 + 2 * k, GROUND - 122 + 15 * k), (CX - 90, GROUND - 106 + 18 * k)], (.3, 1.6, .3), 40)[0] * (.75 - .1 * k) * (~f.solid), BLOOD) for k in range(3)]
    if i == 5: x = -141; f.glow(blast(CX + x, GROUND - 48, 25, 1.05, 3, 1.2) * (~f.solid), BLOOD); cuts(f, [((x + 24, -94), (x - 24, -66)), ((x + 20, -70), (x - 28, -42)), ((x + 20, -48), (x - 24, -20)), ((x + 26, -28), (x - 14, -2))], 1., 2.2)
    if i == 6: heart(f, -142, -54, 13, 1., .4); sparks(f, [(CX - 142 + 25 * math.cos(j * 2.1), GROUND - 46 + 32 * math.sin(j * 1.3), 1.2) for j in range(9)], BLOOD)
    if i == 7: heart(f, -142, -60, 15, .75, 1.1); sparks(f, [(CX - 142 + 28 * math.cos(j * 2.1), GROUND - 34 + 30 * math.sin(j * 1.3), .8) for j in range(6)], BLOOD)
    return f
#  the banquet: she lets the glass go, puts her eight feet on the floor for the first time tonight and lifts her skirts off it
DOWN = ((-22., -100., -40., -20.), (-40., -92., -58., -8.), (-52., -78., -72., 0.), (-42., -58., -54., -4.), (26., -104., 44., -18.), (44., -96., 60., -6.), (58., -80., 76., 0.), (48., -60., 58., -4.))
STAND = ((-18., -118., -34., 0.), (-38., -114., -52., 0.), (-56., -102., -70., 0.), (-68., -82., -86., 0.), (24., -122., 38., 0.), (44., -118., 56., 0.), (62., -106., 74., 0.), (72., -86., 90., 0.))
TOWER = ((-18., -128., -32., 0.), (-38., -126., -50., 0.), (-60., -118., -68., 0.), (-74., -98., -86., 0.), (24., -132., 40., 0.), (46., -130., 58., 0.), (66., -118., 76., 0.), (78., -98., 92., 0.))
LEAP = ((-40., -134., -82., -128.), (-54., -124., -96., -104.), (-62., -106., -98., -74.), (-60., -84., -86., -44.), (18., -130., 48., -96.), (38., -120., 66., -76.), (52., -100., 78., -50.), (52., -78., 72., -28.))
JAWS = ((-52., -122., -98., -110.), (-62., -108., -108., -84.), (-62., -88., -104., -54.), (-56., -66., -90., -30.), (-28., -132., -80., -130.), (0., -134., -56., -140.), (46., -100., 66., -40.), (54., -80., 70., -16.))
CAGE = ((-68., -100., -104., -48.), (-62., -84., -106., -28.), (-52., -66., -98., -10.), (-42., -48., -80., 0.), (-58., -112., -98., -70.), (-40., -122., -84., -92.), (42., -78., 50., 0.), (54., -62., 70., 0.))
HV = steps(BASE, None,
    dict(lean=3, hip=3, head=(-1, 0, .16), E=(-18, -59), V=(-25, -69), cup=(.9, .5), legs=GATHER, eyes=.5, hem=-1, rings=-1, gut=(0, -1, -.06)),
    dict(x=2, lean=6, sq=.97, head=(1, 0, .10), E=(-24, -66), V=(-34, -80), cup=(1.5, .1), cupon=0, loose=(-54, -88, -1.2, .05), legs=tuple(tuple((p_ + q_) / 2 for p_, q_ in zip(a, b)) for a, b in zip(GATHER, DOWN)), eyes=1., hem=-2, rings=-2, veil=1.4, pulse=.3),
    dict(x=4, y=3, lean=2, sq=.95, hip=1, head=(0, 2, .0), E=(-26, -62), V=(-38, -60), loose=(-78, -26, -3.4, .0), legs=DOWN, e=(24, -64), w=(26, -45), eyes=1., hem=2, pulse=.5, fang=.2),
    dict(x=5, y=17, lean=3, sq=1.02, hip=-1, head=(1, 0, .06), E=(-26, -66), V=(-39, -72), loose=None, legs=STAND, e=(26, -68), w=(36, -60), hem=-3, rings=3, fang=.5, gut=(0, 2, .08), pulse=.7),
    dict(x=8, y=23, lean=10, sq=1.04, hip=2, head=(2, 0, .14), E=(-25, -74), V=(-37, -90), legs=TOWER, e=(27, -78), w=(38, -93), hem=-5, rings=-3, fang=1., eyes=1.2, gut=(1, -1, -.10), veil=2, pulse=1.),
    dict(x=-24, y=26, lean=-10, sq=1.05, wide=.97, hip=-3, head=(-2, 0, -.04), E=(-30, -80), V=(-46, -88), legs=LEAP, e=(20, -84), w=(20, -100), hem=9, rings=5, fang=1.2, gut=(2, -1, .06), veil=-4),
    dict(x=-48, y=20, lean=-20, sq=1., wide=1., hip=-6, head=(-4, 2, -.12), E=(-34, -72), V=(-52, -76), legs=JAWS, e=(16, -86), w=(2, -100), hem=13, rings=6, fang=1.35, gut=(4, -2, .16), veil=-5),
    dict(x=-62, y=4, lean=-29, sq=.92, wide=1.04, hip=-8, head=(-7, 6, -.26), E=(-34, -58), V=(-52, -52), legs=CAGE, e=(18, -84), w=(8, -94), hem=8, rings=2, fang=.9, gut=(5, 1, .26), veil=-2, fat=1., eyes=1.2),
    dict(x=-62, y=3, lean=-30, sq=.90, head=(-8, 8, -.30), legs=tuple((a + 1, b + 2, c + 5, d) for a, b, c, d in CAGE), hem=2, rings=-2, fang=.5, fat=1.12, eyes=.7, veil=1),
    dict(head=(-7, 7, -.26), legs=CAGE, fat=1.25, sq=.91, hem=0, rings=0, fang=.7, eyes=.8, veil=0),
    dict(x=-40, y=12, lean=-6, sq=1., wide=1., hip=0, head=(-1, 1, .02), E=(-26, -64), V=(-38, -66), legs=STAND, e=(25, -66), w=(30, -50), hem=-6, rings=-4, fang=.3, fat=1.18, gut=(0, 2, .02), veil=3, pulse=.7, eyes=.9),
    dict(x=-15, y=0, lean=1, sq=.96, wide=1.02, hip=3, head=(0, 1, .06), E=(-23, -55), V=(-33, -65), cupon=1, cup=(-.25, 1.), legs=tuple(tuple((p_ + q_ * 2) / 3 for p_, q_ in zip(a, b)) for a, b in zip(STAND, REST)), e=(22, -60), w=(12, -47), hem=-3, rings=2, fang=0., kiss=.6, fat=1.08, gut=(0, 1, -.03), veil=1, pulse=.3, eyes=.6),
    dict(x=-4, lean=0, sq=1., wide=1., hip=1, head=(0, 0, .02), E=(-22, -56), V=(-32, -66), cup=(.12, .9), legs=REST, e=(21, -61), w=(9.5, -49), hem=1, rings=-1, kiss=0., fat=1.02, gut=(0, 0, 0.), veil=0, pulse=0., eyes=.8))
def heavy(i):
    if i == 0: return idle(0)
    f = figure(**{**HV[i], 't': i / 14})
    if i == 3: sparks(f, [(CX - 78 + 5 * j, GROUND - 3 - (j * 7) % 13, 1.3) for j in range(-3, 4)], WEB)
    if i == 8: x = -136; f.glow(blast(CX + x, GROUND - 40, 38, 1.05, 5, 1.15) * (X > 2) * (~f.solid), BLOOD); cuts(f, [((x + 34, -98), (x - 36, -58)), ((x + 32, -20), (x - 34, -66)), ((x + 18, -4), (x - 22, -34)), ((x - 6, -92), (x + 10, -4))], 1.1, 3.); dust(f, CX - 86, GROUND - 1, 9, 44, 1., 2)
    if i in (9, 10):                                               # and she drinks: what was his goes to where she keeps the others
        x, k = -140, i - 9
        for j in range(4):
            L = [(CX + x + 4 * j, GROUND - 26 - 13 * j), (CX - 112 + 6 * j, GROUND - 52 - 14 * j - 5 * k), (CX - 84, GROUND - 66 - 3 * j)]; m_, _, u, d = tube(L, (2.4, 1.8, 1.), 50); f.glow(np.where(m_ & (noise(u * 9 - (i + j) * 1.7, d, 5 + j) > .28), 1.0 - .5 * d, 0) * (~f.solid), BLOOD)
        f.glow(blast(CX + x, GROUND - 40, 17 - 7 * k, .8, 7 + i, 1.2) * (~f.solid), BLOOD); heart(f, x, -84 - 7 * k, 7 + 2 * k, .9, .5)
    if i == 12: sparks(f, [(CX - 48 + 9 * math.cos(j * 1.3), GROUND - 86 + 9 * math.sin(j * 1.3), 1.2) for j in range(6)], BLOOD)
    return f
WX, WY = -62, -62
def loom(i, r, k):                                                 # four needles go round the frame, two hold the thread that comes out of her
    a = i * 1.05; q = [(WX + r * math.cos(a + j * tau / 4), WY + r * .98 * math.sin(a + j * tau / 4)) for j in range(4)]; q.sort(key=lambda z: z[1])
    kn = ((-24., -128.), (-40., -112.), (-38., -88.), (-30., -52.)); return tuple(kn[j] + q[j] for j in range(4)) + ((8., -132., -22. + 7 * math.cos(a), -138. + 4 * math.sin(a)), (44., -120., 60. + 4 * math.sin(a), -92.), (60., -98., 76., -62.), (58., -74., 70., -34.))
CT = steps(BASE, None,
    dict(lean=2, hip=2, legs=GATHER, E=(-17, -56), V=(-19, -68), cup=(0, .8), e=(23, -64), w=(19, -78), head=(0, 0, .05), hem=-1, rings=-1),
    dict(x=5, lean=4, hip=3, legs=loom(2, 16, 0), E=(-14, -55), V=(-15, -66), e=(23, -72), w=(18, -90), head=(1, 0, .07), gut=(0, 0, -.12), pulse=.3, hem=-2),
    dict(x=9, legs=loom(3, 26, 0), lean=5, w=(24, -90), pulse=.5, eyes=.9), dict(x=12, legs=loom(4, 36, 0), w=(15, -92), rings=2, pulse=.7), dict(x=13, legs=loom(5, 42, 0), w=(25, -91), rings=-1, eyes=1., pulse=.9, hem=1), dict(x=13, legs=loom(6, 45, 0), w=(16, -93), rings=1, pulse=1.),
    dict(legs=loom(7, 45, 0), w=(23, -91), rings=-1, sq=1.01), dict(x=11, legs=loom(8, 45, 0), e=(22, -66), w=(27, -54), pulse=.8, rings=1, eyes=.7), dict(x=6, lean=2, hip=1, legs=MIDR, E=(-20, -56), V=(-27, -66), e=(21, -62), w=(12, -49), head=(0, 0, .03), gut=(0, 0, -.03), pulse=.4, hem=-1), dict(x=2, lean=0, hip=0, legs=tuple(tuple((p_ + q_ * 3) / 4 for p_, q_ in zip(a, b)) for a, b in zip(MIDR, REST)), E=(-22, -56), V=(-32, -66), w=(9.5, -49), head=(0, 0, 0.), gut=(0, 0, 0.), pulse=0., eyes=.8, hem=.6, rings=-.4), None)
def cast(i):
    if i in (0, 11): return idle(0)
    f = figure(**{**CT[i], 't': i / 12}); r = {2: 14, 3: 24, 4: 34, 5: 41, 6: 44, 7: 44, 8: 44, 9: 47}.get(i, 0); k = {2: .6, 3: .7, 4: .8, 5: .9, 6: 1., 7: 1., 8: .85, 9: .45}.get(i, 0)
    if r:                                                          # mourning, by the yard: a wheel of black silk with a bright thread
        x, y = CX + CT[min(i, 8)]['x'] + WX, GROUND + WY; d = np.hypot(X - x, Y - y); an = (np.arctan2(Y - y, X - x) + .22) / tau * 12; fr = an - np.floor(an); sag = 1 - .10 * np.sin(fr * math.pi); sp = np.minimum(fr, 1 - fr) * tau / 12 * d < .66; hot = np.where(sp & (d < r), .62, 0)
        for n in range(1, 8): q = n * 6.2; hot = np.maximum(hot, np.where((np.abs(d / sag - q) < .62) & (q < r + 2) & (d < r + 1), .66 if n % 2 else .48, 0))
        m = (d < r * sag) & (Y < GROUND - 1) & ~f.solid; f.air |= m & ((BAYER < .62) if i < 9 else CHECK); f.airrgb[m] = SILK[1]; f.glow(hot * k * (Y < GROUND - 1) * (~f.solid) + np.where((d < 5) & (hot > 0), .3, 0) * (~f.solid), WEB)
        if 5 <= i <= 8: sparks(f, [(x + r * .93 * math.cos(j * tau / 6 + i * .5), y + r * .93 * math.sin(j * tau / 6 + i * .5), 1.3) for j in range(6)], WEB)
    return f
FLAIL = ((-10., -124., -36., -140.), (-32., -118., -62., -124.), (-46., -100., -78., -92.), (-44., -76., -72., -58.), (32., -122., 58., -136.), (52., -108., 82., -110.), (60., -88., 90., -76.), (58., -68., 82., -46.))
HT = steps(BASE,
    dict(x=9, lean=15, sq=.97, hip=6, legs=FLAIL, head=(4, -1, .24), hat=(3, -6, .18), eyes=.25, mini=0., fang=.6, E=(-24, -66), V=(-34, -80), cup=(-.8, .5), e=(26, -70), w=(36, -80), gut=(2, 1, .22), hem=-6, rings=-5, veil=4),
    dict(x=15, lean=20, sq=.95, hip=8, legs=tuple((a + 3, b - 2, c + 4, d - 5) for a, b, c, d in FLAIL), head=(5, 0, .32), hat=(6, -10, .32), fang=.8, V=(-32, -86), cup=(-1.1, .3), w=(40, -88), gut=(3, 2, .3), hem=-7, rings=-6, veil=5),
    dict(x=13, lean=9, sq=.96, hip=3, legs=MIDR, head=(2, 1, .10), hat=(2, -3, .10), eyes=.6, mini=1., fang=.3, E=(-23, -60), V=(-34, -70), cup=(.4, .5), e=(24, -64), w=(26, -52), gut=(0, 0, -.06), hem=3, rings=4, veil=-1),
    dict(x=8, lean=2, sq=.98, hip=0, legs=tuple(tuple((p_ + q_) / 2 for p_, q_ in zip(a, b)) for a, b in zip(MIDR, REST)), head=(0, 1, -.02), hat=(0, 0, -.03), eyes=1., fang=0., E=(-22, -57), V=(-32, -67), cup=(-.2, .6), e=(22, -61), w=(13, -48), gut=(0, 0, .03), hem=2, rings=-2, veil=-1),
    dict(x=3, lean=0, sq=1., legs=REST, head=(0, 0, 0.), hat=(0, 0, 0.), eyes=.9, V=(-32, -66), cup=(.12, .7), e=(21, -61), w=(9.5, -49), gut=(0, 0, 0.), hem=-1, rings=1, veil=.5), None)
def hurt(i): return idle(0) if i == 6 else figure(**{**HT[min(i, 4)], 't': i / 7, **(dict(x=1, hem=.4, rings=-.4, eyes=.8, cup=(.04, .8), veil=0) if i == 5 else {})})
#  a lady faints; a spider folds up. She manages both
LIMP = ((-24., -104., -44., -70.), (-40., -88., -54., -44.), (-44., -66., -54., -22.), (-38., -46., -48., -4.), (28., -106., 52., -76.), (48., -90., 68., -48.), (58., -70., 74., -24.), (54., -48., 66., -4.))
CURL1 = ((-28., -72., -40., -34.), (-38., -58., -40., -20.), (-42., -42., -38., -8.), (-36., -28., -34., 0.), (34., -76., 48., -40.), (48., -62., 54., -24.), (56., -46., 56., -8.), (50., -30., 50., 0.))
CURL2 = ((-30., -52., -8., -46.), (-38., -42., -12., -34.), (-40., -30., -14., -22.), (-36., -18., -16., -10.), (34., -56., 18., -46.), (44., -46., 22., -34.), (50., -34., 26., -20.), (46., -20., 28., -8.))
CURL3 = ((-24., -46., 0., -36.), (-32., -38., -4., -26.), (-34., -26., -8., -16.), (-30., -14., -12., -6.), (28., -50., 10., -36.), (38., -42., 14., -26.), (44., -30., 18., -14.), (40., -16., 22., -5.))
FALL = dict(loose=(-46, -20, -2.4, .0))
DT = steps(BASE, dict(HT[0]), dict(HT[1]),
    dict(x=13, lean=7, sq=1., hip=3, legs=MIDR, head=(1, 0, .10), hat=(1, -2, .06), eyes=1.1, mini=1., fang=0., E=(-24, -62), V=(-35, -66), cupon=0, loose=(-46, -56, -.9, .4), e=(24, -68), w=(20, -84), gut=(0, 0, .02), hem=2, rings=3, veil=-1),
    dict(x=11, lean=9, sq=.99, hip=5, legs=LIMP, head=(3, 0, .22), eyes=.6, E=(-20, -56), V=(-26, -44), loose=(-50, -12, -2.2, .1), e=(24, -76), w=(9, -98), hem=0, rings=-1),
    dict(x=11, lean=13, sq=.96, hip=8, head=(4, 1, .32), hat=(0, -1, .02), eyes=.35, legs=LIMP, loose=None, E=(-18, -54), V=(-22, -40), w=(8, -99), gut=(0, 3, .10), rings=-2),
    dict(x=11, lean=10, sq=.80, wide=1.06, hip=10, head=(4, 2, .30), legs=tuple(tuple((p_ + q_) / 2 for p_, q_ in zip(a, b)) for a, b in zip(LIMP, CURL1)), eyes=.25, gut=(2, 10, .14), w=(6, -98), hem=2),
    dict(x=10, lean=4, sq=.56, wide=1.14, hip=8, head=(2, 3, .16), hat=(0, 0, .04), legs=CURL1, eyes=.2, E=(-22, -44), V=(-32, -26), gut=(4, 14, .10), e=(26, -62), w=(24, -30), hem=4, rings=0),
    dict(x=9, lean=0, sq=.34, wide=1.22, hip=4, head=(0, 6, .04), hat=(-1, 2, -.06), legs=tuple(tuple((p_ + q_) / 2 for p_, q_ in zip(a, b)) for a, b in zip(CURL1, CURL2)), eyes=.12, E=(-24, -34), V=(-36, -10), gut=(6, 8, .06), w=(30, -8), hem=6),
    dict(sq=.24, wide=1.26, head=(-1, 12, -.04), hat=(-1, 5, -.10), legs=CURL2, eyes=.05, gut=(7, 0, .04), mini=0.),
    dict(sq=.22, head=(-1, 14, -.05), hat=(-1, 7, -.11), legs=tuple(tuple((p_ + q_) / 2 for p_, q_ in zip(a, b)) for a, b in zip(CURL2, CURL3)), eyes=0.), dict(legs=CURL3), dict())
def death(i):
    f = figure(**{**DT[min(i, len(DT) - 1)], 't': i / 17})
    if i == 4: sparks(f, [(CX - 40 + 4.4 * j, GROUND - 2 - (j * 7) % 12, 1.3) for j in range(-4, 5)], WEB)
    if i in (6, 7, 8): k = i - 6; dust(f, CX + 8, GROUND - 1, 9, (32, 42, 48)[k], (.8, .8, .4)[k], 3)
    f.gone = {11: .10, 12: .27, 13: .47, 14: .68, 15: .90, 16: 9}.get(i, 0); return f
CLIPS = dict(idle=(idle, 24), attack=(attack, 10), heavy=(heavy, 14), cast=(cast, 12), hurt=(hurt, 7), death=(death, 17)); STRIKES = dict(attack=[5], heavy=[8]); VOICE, LIGHT, BITS = 'countess', BLOOD, SHELL
HEAVY_VOICE = 'weaver_feast'
