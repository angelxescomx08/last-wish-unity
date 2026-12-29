"""Titiritera: her skirt is the theatre, curtain and all, and somebody is always in. She moves the threads of a small king; nobody has asked who moves hers."""
import kit; CANVAS = (316, 176, 178, 154); kit.canvas(*CANVAS)
from kit import *
CURTAIN = ramp('260814', '5c1024', '9c1c30', 'd23a3c', 'f47a5c'); GOLD = ramp('4a2410', 'a4641c', 'e4a630', 'ffe074', 'fffbd4'); BODICE = ramp('120c1e', '2a1e3c', '4a365c', '7a5c88', 'b090b4'); SKIN = ramp('30223e', '74587a', 'b48ea0', 'e0c0bc', 'fae8d8'); HAIR = ramp('3c3a5c', '8480a4', 'c4c0d4', 'f8f4f4'); WOOD = ramp('241018', '6a3a28', 'b0703c', 'e4b070', 'ffe2ac'); ROYAL = ramp('0c1c40', '1c4c8c', '3c8cd0', '94d4f0'); STAGE = ramp('0a0614', '1c1230'); LACE = ramp('b8b0c0', 'fbf6ec'); THREAD = ramp('4c3c94', '8c78e0', 'ccc0ff', 'ffffff')
PALETTE = CURTAIN + GOLD + BODICE + SKIN + HAIR + WOOD + ROYAL + STAGE + LACE
#  c, ca: the cross in her near hand and its turn; e: that elbow; w2, e2: the other hand and elbow, sp: how far its fingers open; pup: the king (place, turn), ph1, ph2: his fists, pl: his knees, pf: his face (0 sulks, 1 roars), fist: how big his fists look
#  op: how open the curtain is; who: the eyes inside; hem: the cloth, late; strings: which threads still hold (cross, hand); hers: the threads that hold HER (0 none, 1 seen)
BASE = dict(x=0., y=0., lean=0., sq=1., wide=1., head=(0., 0., 0.), bun=0., c=(-33., -72.), ca=.06, e=(-9., -60.), w2=(-26., -86.), e2=(0., -78.), sp=.5, wr2=-2.5, pup=(-41., -20., 0.), ph1=(-9., -5.), ph2=(9., -9.), pl=(0., 0.), pf=.3, fist=1., op=.35, who=0., hem=0., strings=(1., 1.), hers=(0., 0., 0., 0.), bar=1, jaw=0., eye=.6, brow=.3, back=0, limp=0., king=1)
def figure(**kw):
    p = dict(BASE); p.update(kw); f = Fig(); at = bend(p['x'], p['y'], p['lean'], p['sq'], p['wide'], 80.); P = lambda *L: [at(q) for q in L]; hm = p['hem']; op = p['op']
    G = lambda q: (CX + p['x'] + q[0], GROUND + q[1]); thr = []
    def thread(a, b, k, sag=0.): thr.append((a, ((a[0] + b[0]) / 2 + sag * .3, (a[1] + b[1]) / 2 + sag), b, k))
    c0 = G(p['c']); cc, cs = math.cos(p['ca']), math.sin(p['ca']); K = lambda *L: [(c0[0] + u * cc - v * cs, c0[1] + u * cs + v * cc) for u, v in L]; w2 = G(p['w2'])
    def sleeve(s, e, w, lo, puff=1.):                              # long thin arms in striped stockings of sleeves, with a lace bell at the wrist
        S, E = at(s), G(e) if len(e) < 3 else at(e[:2]); d = (w[0] - E[0], w[1] - E[1]); m = math.hypot(*d) or 1; d = (d[0] / m, d[1] / m); mid_ = ((S[0] + E[0]) / 2, (S[1] + E[1]) / 2)
        f.limb([S, mid_, E, (E[0] + d[0] * m * .5, E[1] + d[1] * m * .5), (w[0] - d[0] * 3, w[1] - d[1] * 3)], (5.2, 3.6, 3.2, 2.8, 2.4), BODICE, lo + .06, lambda q, z: .30 * ((q * 11) % 1 > .62), n=60); b = lambda u, v: (w[0] - d[0] * u - d[1] * v, w[1] - d[1] * u + d[0] * v); f.form([b(8, -2.4), b(3, -4.6), b(.6, -5.4, ), b(1.6, 0), b(.6, 5.4), b(3, 4.6), b(8, 2.4)], LACE[:1] + LACE + LACE[1:], 2, lo + .02)
    def fingers(w, a, sp, lo, r=SKIN):                             # five of them, too long, each with its own bend
        out = []; c, s = math.cos(a), math.sin(a); H_ = lambda u, v: (w[0] + u * c - v * s, w[1] + u * s + v * c); f.form([H_(-3, -2.6), H_(2, -3.6), H_(5, -2.6), H_(5, 2.8), H_(1, 3.6), H_(-3, 2.4)], r, 3, lo)
        for k, L in enumerate((8.4, 11, 11.6, 10, 7)):
            g = (k - 2) * .30 * sp + (.5 if k == 4 else 0) * sp; o = H_(4 if k < 4 else 1, (k - 1.6) * 1.8); q1 = (o[0] + math.cos(a + g) * L * .55, o[1] + math.sin(a + g) * L * .55); q2 = (q1[0] + math.cos(a + g * 1.1 + .55 * (1 - sp)) * L * .5, q1[1] + math.sin(a + g * 1.1 + .55 * (1 - sp)) * L * .5); f.limb([o, q1, q2], (1.5, 1.35, .75), r, lo + .06, n=16, line=r[0]); out.append(q2)
        return out
    sleeve((7, -66), p['e2'], w2, -.10); tips = fingers(w2, p['wr2'], p['sp'], .02)
    # hair that stands behind the head: a pincushion
    o = at((3 + p['head'][0], -76 + p['head'][1])); hr = p['head'][2] + .010 * p['lean']; hd = about((3, -76), hr, (o[0] - 3, o[1] + 76)); N = lambda *L: [hd(q) for q in L]; bn = p['bun']
    for (a, b, col) in (((0, -92), (27 + bn, -101), GOLD), ((20, -88), (-2 + bn, -102), ROYAL)): f.limb(N(a, b), (1., 1.), LACE[:1] + LACE + LACE[1:], .1, n=24); q = N(b)[0]; f.orb(q[0], q[1], 2.2, 2.2, col, .16)
    f.form(N((2, -86), (4 + bn * .5, -95.6), (12 + bn, -100), (21 + bn, -97), (24 + bn * .7, -90), (20, -80), (10, -78)), HAIR, 7, .06); [f.stroke(N(*L), HAIR[1], .7) for L in (((5, -90), (12 + bn, -94), (22 + bn, -91)), ((8, -96), (14 + bn, -96), (21 + bn, -93)), ((8, -84), (15, -87), (21, -84)))]
    # skirt: a red curtain, parted; behind it, a stage with its lights on
    sk = lambda *L: [at((u + hm * max(0, 1 + v / 50) * z_, v)) + tuple(z) for u, v, z_, *z in L]
    m = f.form(sk((3, -55, 0), (-6, -47, .2), (-15, -34, .6), (-22, -16, 1), (-27, -4, 1), (-28, .5, 1, 1), (-10, 1, 1), (12, 1, 1), (38, .5, 1.3, 1), (37, -5, 1.3), (33, -18, 1), (27, -36, .6), (21, -48, .2), (17, -55, 0)), CURTAIN, 11, .03)
    bx = 5; gl, gr = -5 - 9 * op, 5 + 10 * op; st = f.form(sk((bx, -45, .2), (bx + gl * .55, -34, .6), (bx + gl, -20, .8), (bx + gl * .86, -3, 1, 1), (bx + gr * .9, -3, 1, 1), (bx + gr, -20, .8), (bx + gr * .55, -34, .6)), STAGE + STAGE[1:] * 3, 5, -.12)
    if op > .2:
        y0 = at((0, -9))[1]; f.flat(st & (Y > y0), WOOD[1]); f.flat(st & (np.abs(Y - y0) < .6), WOOD[2]); f.flat(st & (Y > y0) & (np.abs(((X - CX) / 5) % 1 - .5) < .1), WOOD[0])
        for u, v in ((bx - 4, -30), (bx + 5, -24), (bx + 1, -36), (bx - 6, -19), (bx + 8, -33)): q = at((u, v)); f.flat((np.abs(X - q[0]) + np.abs(Y - q[1]) < 1.) & st, GOLD[2])
    if p['who'] > 0:
        for u in (-3.6, 3.6): q = at((bx + u, -20)); f.glow(np.where(((X - q[0]) / 2.6) ** 2 + ((Y - q[1]) / (3 * p['who'])) ** 2 < 1, .95, 0) * st, FIRE[1:]); f.flat((np.abs(X - q[0] + .6) < .7) & (np.abs(Y - q[1]) < 1.8 * p['who']) & st, STAGE[0])
    for u0, u1, u2, k in ((-3, -14, -21, 1), (1, -8, -13, 0), (13, 21, 25, 1), (16, 27, 31, 0), (-6, -18, -24, 0), (18, 31, 35, 1)): L = sk((u0, -46, .2), (u1, -22, .8), (u2, -1, 1)); keep = m & ~st; f.stroke(L, CURTAIN[0 if k else 1], .9, keep); f.stroke([(x + 1.6, y) for x, y in L], CURTAIN[4 if k else 3], .55, keep)
    # ropes that tie the curtain back, tassels, fringe and footlights
    for sgn, u, uo in ((-1, bx + gl - .4, -20), (1, bx + gr + .4, 31)): q0, q1 = sk((u, -20, .8), (uo, -26, .8)); f.stroke([q0, ((q0[0] + q1[0]) / 2, (q0[1] + q1[1]) / 2 + 2.4), q1], GOLD[2], .95); f.orb(q0[0], q0[1], 1.9, 1.9, GOLD, .14); f.form([(q0[0] - 1.4, q0[1] + 1), (q0[0] + 1.4, q0[1] + 1), (q0[0] + 2.4 + hm * .3, q0[1] + 8), (q0[0] - 2. + hm * .3, q0[1] + 8)], GOLD, 2, .1)
    y1 = at((0, -3.6))[1]; f.flat(m & (np.abs(Y - y1) < .6), GOLD[2]); f.flat(m & (Y > y1) & (((X - CX - hm) % 3) < 1.5), GOLD[1]); f.flat(m & (Y > y1) & (((X - CX - hm) % 3) >= 1.5), GOLD[3])
    if op > .2: [f.form([(q[0] - 2.4, q[1] + 1), (q[0] - 1.8, q[1] - 2.6), (q[0] + 1.8, q[1] - 2.6), (q[0] + 2.4, q[1] + 1)], GOLD, 2, .2) for q in (at((bx + z, -3.4)) for z in np.linspace(gl * .6, gr * .6, 3))]
    # the pelmet at her hips
    VA = [(-9 + 8.6 * k, -46 + 1.2 * math.sin(k * 1.6) + abs(k - 2.2) * .5) for k in range(6)]
    f.form(P((1, -56), (-7, -50), (-12, -44)) + P(*[z for k in range(5) for z in ((VA[k][0] + .5, VA[k][1] + 5), (VA[k][0] + 4.3, VA[k][1] + 9))]) + P((VA[5][0] - 2, VA[5][1] + 5), (30, -46), (25, -51), (18, -56)), CURTAIN, 5, .12)
    for k in range(5): f.stroke(P((VA[k][0] + .4, VA[k][1] + 4), (VA[k][0] + 4.3, VA[k][1] + 7.6), (VA[k][0] + 8.4, VA[k][1] + 4)), GOLD[3], .75); f.stroke(P((VA[k][0] + 4.3, VA[k][1] + 1), (VA[k][0] + 4.3, VA[k][1] + 5)), CURTAIN[1], .5); q = at((VA[k][0] + 4.3, VA[k][1] + 10)); f.orb(q[0], q[1], 1.5, 1.7, GOLD, .14)
    f.stroke(P((-8, -49), (4, -51), (18, -51), (27, -49)), GOLD[2], .8)
    # bodice, thin as a reel of thread, and the tape measure
    f.form(P((3, -56), (1, -63), (-1, -70), (5, -74), (14, -74.6), (21, -71), (20, -63), (17, -55.6), (10, -53)), BODICE, 7, .10); f.stroke(P((3, -58), (4, -66), (5, -72)), BODICE[4], .6); [f.stroke(P((1.6 + .2 * k, -58 - 3 * k), (7, -59.4 - 3 * k)), GOLD[2], .55) for k in range(4)]
    f.form(P((-1, -73), (6, -77), (14, -77), (21, -73), (18, -70), (8, -71), (1, -69.6)), LACE[:1] + LACE + LACE[1:], 3, .0)
    L = P((3, -72), (7, -64), (6, -54), (9 + hm * .4, -44)); f.stroke(L, GOLD[3], 1.3); [f.flat((np.hypot(X - curve(L, z)[0], Y - curve(L, z)[1]) < .7), BODICE[0]) for z in np.linspace(.08, .95, 9)]
    # neck and head: a needle of a face
    f.limb([at((9, -72)), N((7, -78))[0]], (3.8, 3.4), SKIN, -.14, n=14); j = p['jaw']
    h = f.form(N((-7, -92), (2, -96), (11, -93), (14, -85), (10, -77), (4, -72.6 + 1.6 * j), (-3, -69.4 + 3 * j), (-7.6, -72 + 2.6 * j), (-7, -78), (-9, -85)), SKIN, 7, .08)
    f.form(N((-6, -90), (4, -92), (8, -84), (6, -77, 1), (11, -76), (16, -82), (15, -92), (6, -98), (-4, -96)), HAIR, 4, .10); f.stroke(N((-3, -93), (5, -94), (11, -88), (10, -80)), HAIR[1], .6)
    f.form(N((-6.6, -86), (-11, -83), (-17.4, -77), (-15.6, -75), (-10, -77.4), (-5.6, -79)), SKIN, 3, .14); f.stroke(N((-15, -75.6), (-10, -77.8), (-6, -79.6)), SKIN[1], .6); q = N((-9.4, -81))[0]; f.flat(np.hypot(X - q[0], Y - q[1]) < 1., SKIN[1])
    for (u, v), w_, sl in (((-7.6, -86.6), 2.2, .3), ((1.2, -86.2), 3.1, -.3)):
        q = N((u, v))[0]; f.flat((np.hypot((X - q[0]) / (w_ + 1), (Y - q[1]) / 3.4) < 1) & h, SKIN[0])
        if p['eye'] > .08: f.eye(q[0], q[1], w_, 2.8, THREAD, p['eye'], sl, SKIN[0], look=(-1, .7), cut=h, k=1.1)
        else: f.stroke(N((u - w_, v + .4), (u + w_, v + .4)), SKIN[2], .6)
        b = 1.4 * p['brow']; f.stroke(N((u - 3 * (1 if u < -4 else -1), v - 4.6 - b * .4), (u, v - 5.2 + b * .2), (u + 3 * (1 if u < -4 else -1), v - 3.6 + b)), HAIR[1], .9)
    q = N((1.2, -84.6))[0]; f.flat((np.abs(np.hypot((X - q[0]) / 4.4, (Y - q[1]) / 3.4) - 1) < .16) & (Y > q[1] - 1), GOLD[2])
    if j > .15: f.flat(ring(N((-6.6, -75), (-1, -75.6), (3, -76.6), (1, -72.4 + 2 * j), (-4, -72 + 3 * j))), SKIN[0]); f.teeth(N((-6, -75.2))[0], N((1, -75.8))[0], 3, 1.8, LACE[:1] + LACE + LACE[1:], .9)
    else: f.stroke(N((-7, -73.8), (-2, -74.2), (3.6, -77)), CURTAIN[1], .85)
    f.stroke(N((4, -80), (5.4, -77.6), (4.6, -75)), SKIN[1], .55); q = N((9, -77))[0]; f.stroke([q, (q[0], q[1] + 2)], GOLD[2], .6); f.form([(q[0] - 2, q[1] + 2), (q[0] + 2, q[1] + 2), (q[0] + 1.2, q[1] + 4.6), (q[0] + 2, q[1] + 7), (q[0] - 2, q[1] + 7), (q[0] - 1.2, q[1] + 4.6)], CURTAIN, 2, .2)
    # the king: all head and fists
    if p['king']:
        kx, ky = G(p['pup'][:2]); a = p['pup'][2]; kc, ks = math.cos(a), math.sin(a); Q = lambda *L: [(kx + u * kc - v * ks, min(GROUND + .6, ky + u * ks + v * kc)) + tuple(z) for u, v, *z in L]; fs = p['fist']; pf = p['pf']
        for s_, u, k in ((-1, -2.6, p['pl'][0]), (1, 2.8, p['pl'][1])): f.limb(Q((u, 7), (u - 2.4 * k - .6, 12 - abs(k)), (u - 1.4 * k, 17 - 2 * abs(k))), (2.2, 1.8, 1.6), LACE[:1] + LACE + CURTAIN[3:4], .0, lambda q_, d: -.4 * ((q_ * 5) % 1 > .5), n=20); f.form(Q((u - 1.4 * k - 4.6, 19.6 - 2 * abs(k)), (u - 1.4 * k - 3, 16.4 - 2 * abs(k)), (u - 1.4 * k + 1.8, 16 - 2 * abs(k)), (u - 1.4 * k + 2.4, 19.8 - 2 * abs(k))), WOOD, 2, -.06)
        def paw(s0, h_, lo): h2 = Q(h_)[0]; s1 = Q(s0)[0]; f.limb([s1, ((s1[0] + h2[0]) / 2 + 1, (s1[1] + h2[1]) / 2 + 2), h2], (2.4, 2., 1.7), ROYAL, lo, n=20); f.orb(h2[0], h2[1], 3.1 * fs, 2.9 * fs, WOOD, lo + .14); [f.stroke([(h2[0] - 2.4 * fs, h2[1] + (z - 1) * 1.7 * fs), (h2[0] - .4 * fs, h2[1] + (z - 1) * 1.6 * fs)], WOOD[1], .45) for z in range(3)]; return h2
        q2 = paw((3, -2), p['ph2'], -.12); f.form(Q((-4, -4), (4, -4), (6.4, 3), (7, 8.4, 1), (2, 7), (-2, 8.6), (-6.6, 8, 1), (-6, 3)), ROYAL, 4, .06); f.stroke(Q((-1, -3), (-1.4, 7)), GOLD[2], .6); f.stroke(Q((-6, 6.6), (0, 5.8), (6.4, 6.8)), GOLD[2], .6); f.form(Q((-6, -5), (0, -7), (6, -5), (4, -2), (0, -.6), (-4, -2)), LACE[:1] + LACE + LACE[1:], 2, .06)
        f.form(Q((-9, -14), (-7, -20), (0, -22), (7, -20), (9, -13), (6, -6.6), (0, -5), (-7, -6.6)), WOOD, 6, .08); f.form(Q((-9, -19), (-10, -27, 1), (-5, -23.4), (0, -29, 1), (4.6, -23.4), (10, -27, 1), (8.6, -18.6), (0, -21)), GOLD, 3, .06); [f.flat(np.hypot(X - z[0], Y - z[1]) < 1.1, CURTAIN[3]) for z in Q((-4.6, -21.4), (.6, -22.4), (5.4, -21.2))]
        for u, w_ in ((-4.6, 2.1), (2.2, 2.5)): q = Q((u, -14.6))[0]; f.flat(np.hypot((X - q[0]) / w_, (Y - q[1]) / 2.4) < 1, LACE[1]); f.flat(np.hypot(X - q[0] + .7, Y - q[1]) < 1.05, WOOD[0]); f.stroke(Q((u - 2.6, -17.6 + (1 if u > 0 else 0) * 0 + (0 if u < 0 else 1.) * 0 - (.8 if u < 0 else -.8) * -1 * pf), (u + 2.4, -17.6 + (.8 if u < 0 else -.8) * pf)), WOOD[0], .9)
        q = Q((-1.8, -11.6))[0]; f.orb(q[0], q[1], 2., 1.7, CURTAIN, .22)
        if pf > .5: f.flat(ring(Q((-6, -9.6), (3, -9.8), (3.4, -6.6), (-1.4, -5.4), (-5.6, -6.4))), WOOD[0]); f.slab(Q((-5, -9.4), (2.4, -9.6), (2.2, -8), (-4.8, -7.8)), LACE, .9)
        else: f.stroke(Q((-5, -7.4), (-1.4, -8), (2.4, -7.4)), WOOD[0], .8)
        f.form(Q((-1.6, -11), (-6, -10.4), (-9, -12.4, 1), (-7.4, -8.4), (-1.6, -9.2), (4, -8.4), (6.4, -12.4, 1), (3, -10.4)), HAIR, 2, .0)
        q1 = paw((-3.4, -2), p['ph1'], .08); s1, s2 = p['strings']
        if s1: [thread(a_, b_, .32) for a_, b_ in ((K((0, 1))[0], Q((0, -21))[0]), (K((-10, 0))[0], Q((-5, 13))[0]), (K((10, 0))[0], Q((5, 13))[0]))]
        if s2: thread(tips[1], q1, .32); thread(tips[2], q2, .32)
    # the cross, and the near arm that holds it
    if p['bar']: f.limb(K((-12, 0), (12, 0)), (1.6, 1.6), WOOD, .1, n=26); f.limb(K((-2, -6), (2, 7)), (1.5, 1.5), WOOD, .16, n=20)
    sleeve((16, -68), p['e'], (c0[0] + 3, c0[1] - 3), .10); ck_ = (c0[0] + 1, c0[1] - 2); a = 2.9; f.form([(ck_[0] + 4, ck_[1] - 3), (ck_[0], ck_[1] - 4), (ck_[0] - 4, ck_[1] - 1), (ck_[0] - 3, ck_[1] + 3), (ck_[0] + 2, ck_[1] + 4), (ck_[0] + 5, ck_[1] + 1)], SKIN, 3, .12)
    for k in range(4): o_ = (ck_[0] - 3.4 + 2.1 * k, ck_[1] - 2 + .4 * k); f.limb([o_, (o_[0] - 1.6, o_[1] + 3), (o_[0] - .4, o_[1] + 6.4 - .4 * k)], (1.35, 1.2, .8), SKIN, .14, n=14, line=SKIN[0])
    [thread((q[0] + 3, 8 + max(0, q[1] - 10) * (1 - min(1, z))), q, .56) for q, z in zip((w2, (c0[0] + 4, c0[1] - 6), N((8, -99))[0], at((18, -71))), p['hers']) if z > 0]
    hot = np.zeros((H, W))
    for a_, m_, b_, k in thr: hot = np.maximum(hot, np.where(tube([a_, m_, b_], (.52, .52), 50)[0], k, 0))
    f.glow(hot * (~f.solid) * np.clip((Y - 6) / 44, .1, 1), THREAD)
    f.p = p; f.tips = tips; f.c0 = c0; f.king = G(p['pup'][:2]); return f
def idle(i):
    t, b, l, l2, l3 = sway(i); s2, c2 = math.sin(tau * 2 * t), math.cos(tau * 2 * t) - 1; hop = abs(math.sin(tau * 2 * t))      # her hands go up and down in turn, and the king dances to them whether he wants to or not
    return figure(sq=1 + .010 * b, lean=1.2 * l, head=(-.6 * l2, .5 * l2, .04 * l2), bun=.9 * l3, c=(-33 + .8 * l, -72 - 2.4 * s2), ca=.06 + .16 * s2, e=(-9 + .4 * l, -60 - 1. * s2), w2=(-26 + .6 * l2, -86 + 2.4 * s2), e2=(0, -78 + 1.2 * s2), sp=.5 + .10 * s2, pup=(-41 + 1.4 * l, -20 - 4.4 * hop, .10 * s2), ph1=(-9, -5 - 3 * s2), ph2=(9, -9 + 3 * s2), pl=(1.1 * s2, -1.1 * s2), pf=.3,
        op=.35 + .04 * l3, who={13: .4, 14: 1., 15: 1., 16: .15, 17: 1., 18: 1., 19: .4}.get(i, 0.), hem=1.2 * l3, eye={5: .4, 6: 0., 7: .4}.get(i, .6), brow=.3 + .2 * l)
AT = steps(BASE, None,
    dict(lean=5, sq=.98, c=(-26, -80), ca=.3, e=(2, -66), w2=(-20, -94), e2=(4, -82), pup=(-35, -34, .3), ph1=(-6, 4), ph2=(8, 2), pl=(1., .4), pf=.2, hem=-1.5, bun=-1, eye=.8, brow=.7),
    dict(lean=9, sq=1.02, c=(-8, -102), ca=.5, e=(24, -88), w2=(-22, -106), e2=(-4, -88), pup=(-27, -74, .7), ph1=(-3, -9), ph2=(9, -7), pl=(1.6, 1.2), pf=.4, hem=-3, bun=-2, eye=.9, jaw=.3, head=(1, 0, .06)),
    dict(lean=13, sq=1.04, c=(4, -112), ca=.7, e=(31, -92), w2=(-14, -116), e2=(4, -92), pup=(-20, -100, 1.1), ph1=(4, -12), ph2=(12, -9), pl=(2., 1.6), pf=.8, hem=-4, bun=-3, head=(1, 0, .12), brow=1., eye=1.),
    dict(lean=-12, sq=1.02, c=(-52, -82), ca=-.5, e=(-19, -59), w2=(-42, -104), e2=(-14, -90), wr2=-2.9, pup=(-70, -66, -.75), ph1=(-17, -2), ph2=(-13, -9), pl=(-1.6, -2.2), fist=1.6, pf=1., hem=4, bun=3, jaw=.7, head=(-2, 1, -.08)),
    dict(lean=-22, sq=.95, wide=1.03, c=(-60, -59), ca=-.35, e=(-28, -52), w2=(-60, -80), e2=(-28, -72), pup=(-84, -30, -.28), ph1=(-25, 0), ph2=(-8, -8), pl=(-1.8, -.8), fist=2.2, hem=6, bun=2, jaw=.9, head=(-2, 2, -.10)),
    dict(c=(-60, -63), ca=-.1, w2=(-62, -76), pup=(-86, -27, -.12), ph1=(-9, 2), ph2=(-26, -7), pl=(-.6, -1.8), fist=2.2, hem=2, bun=-1),
    dict(lean=-6, sq=.98, wide=1., c=(-34, -84), ca=.4, e=(-6, -70), w2=(-34, -94), e2=(-8, -82), wr2=-2.5, pup=(-62, -44, .5), ph1=(-12, 6), ph2=(-10, -2), pl=(-1.6, -1.), fist=1.2, pf=.4, hem=-3, bun=-2, jaw=.3, head=(0, 1, .02)),
    dict(lean=1, c=(-31, -76), ca=.2, e=(-6, -62), w2=(-27, -88), e2=(0, -79), pup=(-46, -30, .2), ph1=(-9, 0), ph2=(8, -4), pl=(.8, -.6), fist=1., hem=1, bun=1, jaw=0., eye=.7, brow=.4), dict(lean=0, sq=1., c=(-33, -73), ca=.1, e=(-9, -60), w2=(-26, -86), pup=(-42, -20, .04), ph1=(-9, -5), ph2=(9, -8), pl=(0., 0.), hem=.4, bun=.3, pf=.3))
def attack(i):
    f = idle(0) if i == 0 else figure(**AT[i]); k = f.king
    if i == 4: sweep(f, CX - 38, GROUND - 60, 52, 5.6, 3.7, 14, .9)
    if i in (5, 6): y = GROUND - 30 if i == 5 else GROUND - 34; f.glow(blast(CX - 114, y, 13, 1., 3 + i) * (~f.solid), THREAD); sparks(f, [(CX - 114 - (12 + 5 * (j % 3)) * math.cos(j * .7 - 1.6), y + (13 + 5 * (j % 2)) * math.sin(j * .7 - 1.6), 1.2) for j in range(6)], THREAD); dust(f, CX - 88, GROUND - 1, 6, 20, .8, i)
    return f
def web(f, c, R, k, tips, seed=0):                                 # what comes out of ten fingers when nobody stops them
    hot = np.zeros((H, W)); n = 9; an = [tau * j / n + .12 * math.sin(j * 2.1 + seed) for j in range(n)]; pt = lambda a, r: (c[0] + r * .82 * math.cos(a), min(GROUND - 1, c[1] + r * math.sin(a)))
    L = [[c, pt(a, R * (1.08 + .1 * (j % 2)))] for j, a in enumerate(an)] + [[pt(a, R * z), pt((a + b_) / 2, R * z * .82), pt(b_, R * z)] for z in (.30, .58, .88) for a, b_ in zip(an, an[1:] + [an[0] + tau])] + [[t_, ((t_[0] + e_[0]) / 2, (t_[1] + e_[1]) / 2 + 3), e_] for t_, e_ in zip(tips, (pt(-.2, R), pt(-.9, R), pt(-1.4, R), pt(.35, R), pt(.9, R), pt(-.5, R)))]
    for q in L: hot = np.maximum(hot, np.where(tube(q, (.62, .62), 34)[0], k, 0))
    f.glow(hot * (~f.solid), THREAD)
IN = dict(king=0, strings=(0, 0))
CT = steps(BASE, None,
    dict(lean=2, c=(-22, -76), ca=.3, e=(2, -62), w2=(-20, -88), e2=(4, -80), pup=(-26, -24, .2), ph1=(-7, 2), ph2=(9, 0), pl=(1., -1.), op=.6, hem=-1, brow=.6),
    dict(lean=4, c=(-10, -74), e=(12, -60), w2=(-18, -86), pup=(-8, -21, .1), pl=(-1., 1.), op=.95, hem=-2, eye=.8),
    dict(IN, lean=3, c=(-20, -80), ca=1.2, e=(6, -64), w2=(-22, -92), e2=(4, -82), sp=.1, op=.55, who=1., hem=1, bun=-1, eye=.3, brow=.9),
    dict(lean=0, c=(-34, -66), ca=1.4, e=(-6, -58), w2=(-30, -100), e2=(2, -88), sp=.8, op=.5, eye=.9, brow=1., jaw=.3, bun=1),
    dict(lean=-5, sq=1.02, c=(-42, -60), ca=1.5, e=(-12, -56), w2=(-36, -106), e2=(-4, -92), sp=1.2, eye=1.1, jaw=.6, hem=2, bun=2), dict(lean=-7, c=(-44, -58), w2=(-38, -108), sp=1.3, who=.9), dict(lean=-8, c=(-45, -60), w2=(-39, -106), sp=1.1, who=.2, hem=1), dict(lean=-7, c=(-43, -66), w2=(-38, -100), sp=.9, who=1., jaw=.8),
    dict(lean=4, sq=.98, c=(-20, -78), ca=.8, e=(6, -62), w2=(-20, -90), e2=(4, -80), sp=.1, jaw=.2, eye=.7, op=.8, hem=-3, bun=-2, who=0., king=1, strings=(1, 1), pup=(0, -21, 0.), ph1=(-9, -8), ph2=(9, -8), pf=.2),
    dict(lean=1, sq=1., c=(-28, -75), ca=.3, e=(-4, -61), w2=(-24, -88), e2=(1, -79), sp=.4, jaw=0., op=.6, hem=1, bun=1, pup=(-26, -26, -.1), pl=(1., -1.), brow=.4), None)
def cast(i):
    if i in (0, 11): return idle(0)
    f = figure(**CT[i])
    if 4 <= i <= 8:
        k = {4: .45, 5: .8, 6: 1., 7: 1.04, 8: .8}[i]; cx = {4: -64, 5: -80, 6: -88, 7: -90, 8: -84}[i]; web(f, (CX + cx, GROUND - 58 + (i == 7) * 1.5), 46 * k, .62 if i in (6, 7) else .42, f.tips + [f.c0], i * .2); sparks(f, [(CX + cx + 40 * k * math.cos(j * 2.4 + i), GROUND - 58 + 44 * k * math.sin(j * 2.4 + i), 1.2) for j in range(6)], THREAD)
    return f
HT = steps(BASE,
    dict(x=6, lean=15, sq=.96, c=(-20, -86), ca=.9, e=(8, -72), w2=(-14, -102), e2=(8, -90), sp=1.2, pup=(-30, -46, .8), ph1=(-9, -12), ph2=(10, -10), pl=(2., 1.4), pf=1., hem=-5, bun=5, head=(3, -1, .24), jaw=1., eye=.15, brow=-1.),
    dict(x=11, lean=21, sq=.93, c=(-12, -90), ca=1.2, w2=(-6, -106), pup=(-22, -56, 1.3), hem=-7, bun=8, head=(4, 0, .34)),
    dict(x=10, lean=9, sq=.95, c=(-22, -78), ca=.5, e=(4, -64), w2=(-18, -92), e2=(4, -82), sp=.8, pup=(-34, -38, .4), pl=(-1., 1.), hem=3, bun=-3, head=(1, 1, .06), jaw=.4, eye=.7, brow=.8, pf=.6),
    dict(x=5, lean=0, sq=.97, c=(-30, -72), ca=-.1, e=(-6, -59), w2=(-24, -86), e2=(1, -78), sp=.6, pup=(-41, -20, -.12), ph1=(-9, 4), ph2=(9, 3), pl=(0., 0.), hem=2, bun=-1, head=(0, 1, 0.), jaw=0., brow=1.2),
    dict(x=2, lean=-1, sq=.99, c=(-32, -73), ca=.12, w2=(-25, -87), pup=(-41, -23, .05), ph1=(-9, -2), ph2=(9, -5), hem=-1, bun=1, brow=.9), dict(x=0, lean=0, sq=1., c=(-33, -72), ca=.06, e=(-9, -60), w2=(-26, -86), pup=(-41, -20, 0.), hem=0, bun=0, brow=.5, head=(0, 0, 0)), None)
def hurt(i): return idle(0) if i == 6 else figure(**HT[i])
OFF = dict(strings=(0, 0), pup=(-44, -20, 0.), ph1=(-9, 3), ph2=(9, 3), pl=(0., 0.), pf=0.)
DT = steps(BASE, dict(HT[0]), dict(HT[1]),
    dict(OFF, x=5, lean=2, sq=1., hers=(1, 1, 1, 1), c=(-28, -72), ca=.1, e=(-2, -61), w2=(-22, -90), e2=(4, -82), sp=.6, head=(2, 0, .22), jaw=.5, eye=1.1, brow=-.8, hem=1, bun=0, ph1=(-8, -14)),
    dict(hers=(.55, 1, 1, 1), w2=(-10, -44), e2=(-6, -64), wr2=1.7, sp=.1, head=(1, 0, .16), hem=0, ph1=(-6, -16)),
    dict(hers=(0, .6, 1, 1), c=(-14, -40), ca=1.3, e=(6, -50), w2=(-9, -40), head=(1, 1, .08), jaw=.7, ph1=(-7, -15)),
    dict(hers=(0, 0, .6, 1), lean=-6, sq=.96, c=(-14, -36), w2=(-12, -38), head=(-5, 9, -.55), jaw=.4, eye=.5, bun=-3, op=.2, ph1=(-9, 2)),
    dict(hers=(0, 0, 0, .6), lean=-11, sq=.74, wide=1.05, c=(-20, -20), e=(-2, -34), w2=(-18, -20), e2=(-8, -36), head=(-7, 12, -.75), eye=.2, op=.05, hem=3, pf=.3),
    dict(hers=(0, 0, 0, 0), lean=-14, sq=.50, wide=1.12, c=(-24, -6), e=(-8, -22), w2=(-20, -7), e2=(-12, -22), head=(-9, 16, -.95), eye=0., jaw=.2, op=0., hem=-2, pup=(-50, -20, 0.)),
    dict(lean=-15, sq=.36, wide=1.18, head=(-10, 20, -1.1), hem=1, c=(-27, -4), e=(-12, -14), w2=(-22, -5), e2=(-14, -14)), dict(sq=.33, head=(-10, 21, -1.15), hem=0, pup=(-51, -18, -.45), ph1=(-3, 8), ph2=(11, -2), pf=0.), dict(pup=(-51, -16.6, -.7), ph1=(-2, 9), ph2=(12, -4)),
    dict(pup=(-51, -18, -.45)), dict(pup=(-51, -20, 0.), ph1=(-9, 3), ph2=(9, 3)))
def death(i):
    f = figure(**DT[min(i, len(DT) - 1)])
    if i in (7, 8): dust(f, CX + 6, GROUND - 1, 9, 38, 1. if i == 7 else .6, 4)
    if i in (3, 4, 5, 6): q = [f.tips[1], f.c0, (CX + 6, GROUND - 96), (CX + 16, GROUND - 70)][i - 3]; sparks(f, [(q[0] + 4 + 6 * math.cos(k * 1.6), 18 + 4 * k, 1.3) for k in range(4)], THREAD)
    f.gone = {11: .10, 12: .27, 13: .47, 14: .68, 15: .90, 16: 9}.get(i, 0); return f
CLIPS = dict(idle=(idle, 24), attack=(attack, 10), cast=(cast, 12), hurt=(hurt, 7), death=(death, 17)); STRIKES = dict(attack=[5]); VOICE, LIGHT, BITS = 'hag', THREAD, CURTAIN
