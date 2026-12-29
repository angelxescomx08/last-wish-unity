"""Herrera de Medianoche: she would not leave the anvil at home, so she carries it like a tray and goes on working."""
import kit; CANVAS = (300, 164, 172, 144); kit.canvas(*CANVAS)
from kit import *
NIGHT = ramp('0b0a22', '1b1a4a', '32347e', '545eb4', '8fa0e4'); SKIN = ramp('260d1c', '5a2628', '96502f', 'cc8048', 'f2b878'); SILVER = ramp('24264a', '5e6490', 'a0aac8', 'dce4ee', 'ffffff'); HIDE = ramp('150a1e', '2e1734', '55284c', '84455e', 'b87c78'); IRON = ramp('0a0c18', '20263a', '434e66', '7a889e', 'c2ced6'); GOLD = ramp('4a2410', 'a8661c', 'e8ac34', 'ffe88a'); WOOD = ramp('2a141a', '6a3c22', 'ae7434')
PALETTE = NIGHT + SKIN + SILVER + HIDE + IRON + GOLD + WOOD
#  an: foot of the anvil and its turn (once it is loose, straight on the paper); fw: far wrist when it is loose; cool: the blade once it is quenched; fe: far elbow; hold: her palm is under it; hot: the iron on it, 0 cold; ne, nw: near elbow and wrist; ha: where the hammer points; tool: hammer in the hand, 0 it hangs from the belt, 2 the oil can; back: the arm behind the head
#  braid: how late it comes, how far it swings; roll: she falls like a tree; f1, f2: near and far boot
BASE = dict(x=0., y=0., lean=0., sq=1., wide=1., an=(-36., -37., 0.), fe=(-25., -37.), fw=(-22., -34.), hold=1, cool=0., hot=.8, ne=(30., -68.), nw=(27., -84.), ha=-2.2, tool=1, back=0, head=(0., 0., 0.), eyes=1., brow=.2, jaw=0., braid=(0., 0.), hem=0., f1=(15., 0.), f2=(-12., 0.), roll=0., oil=0.)
def figure(**kw):
    p = dict(BASE); p.update(kw); f = Fig(); B = bend(p['x'], p['y'], p['lean'], p['sq'], p['wide'], 88.); ro = p['roll']; rc, rs = math.cos(ro), math.sin(ro); ox = CX + p['x'] + 16
    def at(q): x, y, *z = B(q); return (ox + (x - ox) * rc - (y - GROUND) * rs, min(GROUND + .8, GROUND + (x - ox) * rs + (y - GROUND) * rc)) + tuple(z)
    P = lambda *L: [at(q) for q in L]; hm = p['hem']; D = lambda *L: [at((q[0] + hm * max(0, 1 + q[1] / 42),) + tuple(q[1:])) for q in L]
    # the braid: thick as a rope, it always arrives after she does
    b1, b2 = p['braid']; hx_, hy_ = p['head'][0], p['head'][1]; S = P((9 + hx_, -92 + hy_), (21 + hx_ * .6 + b1 * .4, -88 + hy_), (28 + b1, -72 + b2 * .3), (25 + b1 * 1.5, -54 + b2 * .6), (30 + b1 * 2., -37 + b2))
    for k in range(12): u = k / 11; c, c2 = curve(S, u), curve(S, min(1, u + .06)); an_ = math.atan2(c2[1] - c[1], c2[0] - c[0]) if k < 11 else an_; r = 7.4 - 2.8 * u; f.form([(c[0] + math.cos(an_ + g) * r * z, c[1] + math.sin(an_ + g) * r * z) for g, z in ((.0, 1.05), (.9, .95), (1.75, 1.05), (3.1, .7), (-1.75, 1.05), (-.9, .95))], SILVER, 4, -.02 - .10 * (k % 2)); f.stroke([(c[0] - math.sin(an_) * r * .5 * (1 if k % 2 else -1), c[1] + math.cos(an_) * r * .5 * (1 if k % 2 else -1)), (c[0] + math.cos(an_) * r * .6, c[1] + math.sin(an_) * r * .6)], SILVER[1], .6)
    q = S[-1]; e = curve(S, .93); an_ = math.atan2(q[1] - e[1], q[0] - e[0]); T_ = lambda *L: [(q[0] + u * math.cos(an_) - v * math.sin(an_), q[1] + u * math.sin(an_) + v * math.cos(an_)) + tuple(z) for u, v, *z in L]; f.form(T_((4, -3), (9, -4), (15, -1, 1), (12, 1), (14, 4, 1), (8, 4), (4, 3)), SILVER, 2, -.02); f.form(T_((1.6, -3.4), (5, -3.4), (5, 3.4), (1.6, 3.4)), GOLD, 2, .04)
    def boot(q_, hip, lo):
        g = lambda *L: [at((q_[0] + u, q_[1] + v) + tuple(z)) for u, v, *z in L]; f.form([at((hip[0] - 7, hip[1])), at((hip[0] + 8, hip[1])), at(((hip[0] + q_[0]) / 2 + 8, (hip[1] + q_[1] - 12) / 2)), *g((6.6, -13), (-5.6, -13)), at(((hip[0] + q_[0]) / 2 - 7, (hip[1] + q_[1] - 14) / 2))], SKIN, 5, lo - .12)
        f.form(g((-7.6, -18), (0, -16.4), (8, -18), (7.6, -9), (9, -3), (9, .5, 1), (-14, .5, 1), (-16, -3.6), (-13, -7.6), (-7, -9)), HIDE, 5, lo); f.form(g((-9, -8.2), (-13.4, -7.6), (-16.4, -3.4), (-15, .5, 1), (-8.6, .5, 1), (-7.6, -4)), IRON, 3, lo + .12); f.stroke(g((-14, -.4), (8.6, -.4)), HIDE[0], .8); f.form(g((-8.6, -18.6), (0, -17.2), (8.8, -18.6), (8.8, -14.6), (0, -13.4), (-8.4, -14.6)), HIDE, 2, lo + .16)
        f.stroke(g((-6, -10.6), (7, -10.6)), HIDE[0], .6); m = g((1, -10.6))[0]; f.flat((np.abs(X - m[0]) < 1.4) & (np.abs(Y - m[1]) < 1.4), GOLD[2])
    boot(p['f2'], (-6, -30), -.14)
    # the anvil on the palm of the far hand
    A0, ar = (at(p['an'][:2]), p['an'][2] + ro) if p['hold'] else ((CX + p['an'][0], GROUND + p['an'][1]), p['an'][2]); ac, as_ = math.cos(ar), math.sin(ar); A = lambda *L: [(A0[0] + u * ac - v * as_, min(GROUND + .5, A0[1] + u * as_ + v * ac)) + tuple(z) for u, v, *z in L]
    fs, fe = at((-13, -64)), at(p['fe']); fh = A((1, 1.6))[0] if p['hold'] else at(p['fw'])
    f.limb([fs, ((fs[0] + fe[0]) / 2 - 1, (fs[1] + fe[1]) / 2), fe, (fe[0] * .5 + fh[0] * .5, fe[1] * .5 + fh[1] * .5 + 1.4), fh], (8., 6.8, 5.4, 5.8, 3.6), SKIN, -.06, n=44); w1, w2 = (fe[0] * .34 + fh[0] * .66, fe[1] * .34 + fh[1] * .66 + 1), (fe[0] * .1 + fh[0] * .9, fe[1] * .1 + fh[1] * .9 + .4); f.limb([w1, w2], (5.4, 4.8), NIGHT, .02, n=14)
    if not p['hold']:                                              # the hand that has let go, wide open
        g0 = math.atan2(fh[1] - fe[1], fh[0] - fe[0]); hd_ = (fh[0] + 3 * math.cos(g0), fh[1] + 3 * math.sin(g0)); [f.limb([hd_, (hd_[0] + 5.4 * math.cos(g0 + g), hd_[1] + 5.4 * math.sin(g0 + g)), (hd_[0] + L * math.cos(g0 + g * .8), hd_[1] + L * math.sin(g0 + g * .8))], (2., 1.7, 1.), SKIN, .04, n=16, line=SKIN[0]) for g, L in ((-1.1, 7), (-.45, 9.4), (0, 10), (.45, 9))]; f.orb(hd_[0], hd_[1], 4.2, 3.8, SKIN, .02)
    def anvil():
        f.form(A((-10, 0, 1), (10, 0, 1), (9, -3.4), (5, -5.4), (4.6, -9), (9, -11), (15, -11.6, 1), (15, -18, 1), (-12, -18, 1), (-19, -17.4), (-26, -14.6, 1), (-18, -12), (-9, -11), (-5, -8.6), (-5, -5.4), (-9, -3.4)), IRON, 5, .04, .08); f.stroke(A((-19, -17), (-12, -17.2), (14.6, -17.2)), IRON[4], .8); f.stroke(A((-12, -17), (-12, -12)), IRON[0], .6); f.stroke(A((-9, -1), (9, -1)), IRON[3], .5)
        for u, v in ((10, -14.6), (-1, -14)): c = A((u, v))[0]; f.flat((np.abs(X - c[0]) < 1.) & (np.abs(Y - c[1]) < 1.), IRON[0])
        c = A((3, -7.4))[0]; f.flat((np.hypot(X - c[0], Y - c[1]) < 2.4) & (np.hypot(X - c[0] - 1.2, Y - c[1] + .4) > 1.8), SILVER[2])
        f.slab(A((9, -19.4), (17, -19.4), (17, -21.4), (9, -21.8)), IRON, .3); bl = ((-33, -20.6, 1), (-24, -18.2), (-8, -17.8), (10, -18.2, 1), (10, -23.4, 1), (-8, -23.6), (-24, -23)); m = f.form(A(*bl), IRON, 2, .22); f.stroke(A((-27, -20.6), (8, -20.6)), IRON[1], .5)           # what she is working on: the blade of a sword
        h = p['hot']
        c = A((-10, -20.6))[0]
        if p['cool'] > .04: f.glow(np.where(m, p['cool'] * (1.05 - .012 * np.hypot(X - c[0], Y - c[1]) - .25 * (Y > c[1] + .6)), 0), FROST)
        if h > .04: c, n_ = A((-10, -20.6))[0], A((-10, -21.6))[0]; q = np.abs((X - c[0]) * (n_[0] - c[0]) + (Y - c[1]) * (n_[1] - c[1])); f.glow(np.where(m, h * (1.12 - .22 * q - .018 * np.hypot(X - c[0], Y - c[1])), 0), FIRE); f.glow(np.where(grow(grow(grow(m))) & ~f.solid & CHECK, .3 * h, 0), FIRE)
    if not p['hold'] and not p['roll']: anvil()
    boot(p['f1'], (9, -30), .02)
    # tunic the colour of the hour she works at, with its stars
    b = f.form(D((-5, -71), (-16, -68), (-20, -59), (-16, -48), (-13, -41), (-18, -29), (-21, -18.5), (-10, -16), (4, -17.6), (14, -15.4), (24, -18), (21, -29), (16, -41), (19, -53), (21, -63), (12, -71)), NIGHT, 11, .02)
    for L in (((10, -38), (13, -27), (13, -17)), ((17, -36), (20, -27), (20, -18)), ((17, -58), (14, -50), (14, -43))): f.stroke(D(*L), NIGHT[1], .9, b); f.stroke([(x + 1.6, y) for x, y in D(*L)], NIGHT[4], .5, b)
    for u, v, k in ((15, -31, 1), (10, -24, 0), (18, -23, 0), (16, -47, 0), (12, -55, 1), (17, -60, 0)): c = D((u, v))[0]; dx, dy = np.abs(X - c[0]), np.abs(Y - c[1]); f.flat(((dx + dy < 1.7) if k else (dx < .6) & (dy < .6)) & b, SILVER[3])
    f.stroke(D((-20, -20.4), (-8, -18.2), (4, -19.6), (14, -17.6), (23.4, -20)), SILVER[1], .7, b)
    # apron: scorched hide
    a_ = f.form(D((-15, -62), (-7, -60.6), (2, -62), (4, -50), (5, -41), (10, -29), (11, -13), (0, -10.6), (-12, -12), (-21, -14), (-19, -28), (-14, -41), (-17, -52)), HIDE, 7, .06, .10, 2); f.stroke(D((-13.6, -60.4), (-7, -59), (.6, -60.4)), HIDE[4], .6, a_)
    for L in (((-10, -36), (-13, -25), (-14, -14)), ((0, -36), (2, -25), (2, -13))): f.stroke(D(*L), HIDE[1], .9, a_); f.stroke([(x + 1.5, y) for x, y in D(*L)], HIDE[4], .5, a_)
    for u, v, r in ((-6, -21, 1.7), (6, -17, 1.4), (-9, -50, 1.3)): c = D((u, v))[0]; f.flat((np.hypot(X - c[0], Y - c[1]) < r) & a_, HIDE[0]); f.flat((np.abs(np.hypot(X - c[0], Y - c[1]) - r - .5) < .45) & a_ & (Y < c[1]), WOOD[1])
    f.stroke(D((-13, -61), (-9, -69)), HIDE[2], 1.7); f.stroke(D((1, -61), (7, -70)), HIDE[2], 1.7)
    f.form(D((-15, -43.6), (-4, -41), (8, -41), (17, -43.6), (17.4, -38.6), (8, -36), (-4, -36), (-15.6, -38.6)), HIDE, 2, -.14); c = D((-5, -38.8))[0]; m = (np.hypot(X - c[0], Y - c[1]) < 4.4) & (np.hypot(X - c[0] - 2.4, Y - c[1] + 1.2) > 3.2); f.part(m, GOLD, .74, line=HIDE[0])
    def hammer(o, a, k=1.):                                        # u: from the hand to the head
        c_, s_ = math.cos(a), math.sin(a); V = lambda *L: [(o[0] + u * c_ - v * s_, min(GROUND + .8, o[1] + u * s_ + v * c_)) + tuple(z) for u, v, *z in L]
        f.slab(V((-8, -1.7), (22, -1.5), (22, 1.5), (-8, 1.7)), WOOD, .8, 0, .2); f.stroke(V((-7, -.6), (20, -.6)), GOLD[1], .5); f.form(V((16, -9, 1), (27, -9, 1), (28, -5), (27, 5.6), (24.6, 10, 1), (18.6, 10, 1), (16, 5), (15, -5)), IRON, 4, .10, .06); f.stroke(V((16, -4.4), (27.4, -4.4)), IRON[0], .7); f.stroke(V((16.6, 5), (26.4, 5)), IRON[0], .7); c = V((21.6, .4))[0]; f.flat((np.hypot(X - c[0], Y - c[1]) < 2.7) & (np.hypot(X - c[0] - 1.5, Y - c[1] + .8) > 1.9), SILVER[3]); return V
    if p['tool'] != 1: hammer(D((16, -38))[0], 1.45 + ro + .04 * hm)
    if p['hold']: anvil(); c = A((1, 0))[0]; f.form(A((-6, -1), (-1, 3.6), (6, 3.4), (9, -.4), (8, -3.4), (5, -1.2), (-2, -1), (-5.4, -3.4)), SKIN, 2, .02); [f.stroke(A((u, -1), (u + .4, 2.6)), SKIN[1], .5) for u in (0, 3.4)]
    if p['oil'] > 0:                                               # the oil on the hot iron
        c = A((-3, -22))[0]; k = p['oil']; f.glow(np.maximum.reduce([tongue(c[0] + u, c[1] + 3, h * k, 5.4, 3, u * .13 + k, 2) for u, h in ((-13, 17), (-5, 29), (3, 24), (10, 15))]) * 1.12, FIRE)
    def near():
        s0, e, w = at((12, -65)), at(p['ne']), at(p['nw']); M = [s0, ((s0[0] + e[0]) / 2 + (e[1] - s0[1]) * .07, (s0[1] + e[1]) / 2 - (e[0] - s0[0]) * .07), e, (e[0] * .56 + w[0] * .44, e[1] * .56 + w[1] * .44), w]; a = p['ha'] + ro
        if p['tool'] == 1: hammer(w, a)
        if p['tool'] == 2:
            V = lambda *L: [(w[0] + u * math.cos(a) + v * math.sin(a), w[1] + u * math.sin(a) - v * math.cos(a)) + tuple(z) for u, v, *z in L]; f.limb(V((12, 6), (20, 1), (27, -5)), (2.2, 1.5, 1.), GOLD, .12, n=30); f.form(V((-1, 9, 1), (0, 1), (4, -5), (7, -9), (10, -5), (14, 1), (15, 9, 1)), GOLD, 5, .04); f.stroke(V((0, 5), (14.6, 5)), GOLD[0], .7); f.stroke(V((3, -3), (11, -3)), GOLD[0], .6); f.stroke(V((-1, 6), (-4, 2), (2, -4)), GOLD[1], 1.)
        f.limb(M, (8.8, 7.8, 5.4, 6.4, 3.8), SKIN, .08, lambda q, d: .06 * (noise(X * .3, Y * .3, 4) - .5), n=48); f.limb([(e[0] * .42 + w[0] * .58, e[1] * .42 + w[1] * .58), (e[0] * .1 + w[0] * .9, e[1] * .1 + w[1] * .9)], (6., 4.8), NIGHT, .08, n=16); c = (e[0] * .25 + w[0] * .75, e[1] * .25 + w[1] * .75); f.flat(np.hypot(X - c[0], Y - c[1]) < 1.3, GOLD[2])
        c = ((s0[0] + e[0]) / 2, (s0[1] + e[1]) / 2); f.flat((np.hypot(X - c[0], Y - c[1]) < 3.2) & (np.hypot(X - c[0] - 1.8, Y - c[1] + .8) > 2.4), NIGHT[1])
        f.form([(w[0] + 5. * math.cos(g), w[1] + 4.6 * math.sin(g)) for g in np.arange(0, tau, .8)], SKIN, 3, .12); c_, s_ = math.cos(a), math.sin(a); [f.stroke([(w[0] + u * c_ + 3.4 * s_, w[1] + u * s_ - 3.4 * c_), (w[0] + u * c_ - 2.6 * s_, w[1] + u * s_ + 2.6 * c_)], SKIN[1], .5) for u in (-1.8, .4, 2.4)]
        f.stroke(P((4, -70), (12, -72.6), (19, -68)), NIGHT[3], 1.8); f.stroke(P((4, -68.6), (12, -70.8), (18.6, -66.4)), NIGHT[1], .6)
    if p['back']: near()
    # head
    hd = about((-3, -69), p['head'][2], p['head'][:2]); K = lambda *L: P(*[hd(q) for q in L]); j = p['jaw']
    f.form(P((-8, -66), (-9, -73), (4, -76), (8, -68), (2, -63)), SKIN, 4, -.14)
    f.form(K((-4, -98), (8, -98), (14, -90), (13, -79), (7, -73), (2, -80)), SILVER, 5, -.10)
    h = f.form(K((-14, -92), (-3, -96), (6, -90), (8, -80), (4, -71.6), (-4, -67 + 2 * j), (-12, -67 + 3 * j), (-17, -73 + j), (-18, -83)), SKIN, 8, .08)
    f.form(K((5, -82), (10, -84), (11, -79), (8, -75), (4, -77)), SKIN, 2, .04); c = K((8.4, -72.6))[0]; f.flat(np.abs(np.hypot(X - c[0], Y - c[1]) - 2.3) < .7, GOLD[3])
    # mouth: half a smile while the iron is hot
    if j > .25: f.flat(ring(K((-16, -74.4), (-9, -75), (-2, -75.4), (-4, -71 + 2.4 * j), (-9, -69.6 + 3 * j), (-14, -71 + 2.4 * j))) & h, HIDE[0]); f.teeth(K((-15, -74.2))[0], K((-3, -74.8))[0], 6, 2., SILVER, .9, 1.); f.stroke(K((-12, -69.8 + 2.4 * j), (-7, -70 + 2.4 * j)), HIDE[3], .7, h)
    else: f.stroke(K((-15.6, -73.4), (-9, -72.6), (-3.4, -75.6)), SKIN[0], 1., h); f.stroke(K((-12.6, -71), (-8, -70.8)), HIDE[3], .7, h); f.flat(poly(K((-13, -73.4), (-6, -74), (-7, -72.4), (-12, -72.2))) & h, SILVER[3])
    for (ex, ey), w, s in ((K((-13.6, -81.6))[0], 2.9, 1), (K((-4, -81.8))[0], 3.8, -1)):
        o = p['eyes']; c = np.hypot((X - ex) / (w + .7), (Y - ey) / 3.6) < 1; f.flat(c & h, SKIN[1]); m = (np.hypot((X - ex) / w, (Y - ey) / 2.9) < 1) & h & (Y > ey - 2.8 + 3.6 * (1 - min(1.1, o)) + .28 * s * p['brow'] * (X - ex)) & (o > .12); f.flat(m, SILVER[4]); f.flat(m & (np.abs(X - ex + 1.1) < 1.3), GOLD[2]); f.flat(m & (np.abs(X - ex + 1.1) < .6) & (np.abs(Y - ey) < 1.7), SKIN[0]); f.stroke([(ex - w - .3, ey - .6 + s * p['brow'] * -.6 + 2.8 * (1 - min(1., o))), (ex, ey - 3 + 4.4 * (1 - min(1.1, o))), (ex + w + .3, ey - .6 + s * p['brow'] * .6 + 2.8 * (1 - min(1., o)))], SKIN[0], .8)
        b = p['brow']; f.stroke([(ex - w - .6, ey - 5.4 - s * b * 1.6), (ex + .4, ey - 6.6), (ex + w + .6, ey - 5.4 + s * b * 1.6)], SILVER[3], 1.1)
    f.form(K((-10, -84), (-13.6, -78), (-14, -75.6), (-9, -75.4), (-7.4, -78)), SKIN, 2, .24, line=SKIN[2]); f.stroke(K((-13.6, -75.6), (-9.4, -75.4)), SKIN[1], .6); f.stroke(K((-1, -77.6), (1.4, -74.4)), SKIN[4], .8, h)       # nose, and an old burn on the cheek
    # hair drawn back, and the kerchief that keeps it out of the fire
    f.form(K((-19, -86), (-18, -95), (-10, -102), (2, -103), (12, -97), (15, -87), (10, -84), (6, -90), (-2, -94.6), (-10, -92)), SILVER, 5, .02)
    for L in (((-14, -93), (-9, -99), (0, -101)), ((-6, -94), (0, -98), (8, -97)), ((3, -92), (9, -94), (13, -90))): f.stroke(K(*L), SILVER[1], .7)
    f.form(K((-18.6, -89), (-10, -94.4), (-2, -97), (6, -93), (12, -85.4), (9, -82.6), (4, -89), (-2, -92.4), (-10, -90), (-17.6, -85.4)), NIGHT, 2, .14); [f.flat((np.abs(X - K(q_)[0][0]) < .6) & (np.abs(Y - K(q_)[0][1]) < .6), SILVER[3]) for q_ in ((-12, -90.6), (-4, -94), (4, -91.6), (9, -86.6))]; f.form(K((10, -86), (17, -90, 1), (15.6, -85), (18, -80, 1), (11, -82)), NIGHT, 2, .10)
    f.limb(K((-14, -90), (-19.6, -86), (-19, -79), (-21, -75)), (2., 1.9, 1.4, .5), SILVER, .10, n=26)
    if not p['back']: near()
    if p['roll'] and not p['hold']: anvil()
    f.p = p; return f
TAP = {4: dict(ne=(31, -70), nw=(26, -89), ha=-1.75), 5: dict(ne=(31, -72), nw=(27, -92), ha=-1.35), 6: dict(ne=(6, -49), nw=(-10, -59), ha=3.42), 7: dict(ne=(8, -50), nw=(-6, -62), ha=3.75), 8: dict(ne=(24, -53), nw=(21, -63), ha=-1.45), 9: dict(ne=(28, -62), nw=(24, -79), ha=-1.75)}
TAP.update({k + 8: v for k, v in TAP.items()})                    # clinc… clinc: twice in every breath
def idle(i):
    t, b, l, l2, l3 = sway(i); hit = i in (6, 14); up = i in (4, 5, 12, 13); T = {'ne': (30 + .4 * l, -68 - .8 * b), 'nw': (27 + .6 * l2, -84 - 1.2 * b), 'ha': -2.2 + .06 * l2, **TAP.get(i, {})}
    f = figure(sq=1 + .010 * b - (.012 if hit else 0), lean=.7 * up - .8 * hit, an=(-36, -37 + .7 * l + (1.6 if hit else 0) - .8 * up, .015 * l2 + (.03 if hit else 0)), fe=(-25, -37 + .6 * l + hit), head=(-.4 * l2 - hit, .4 * l2 + .8 * hit - .5 * up, .025 * l2 - .04 * hit), braid=(1.6 * l3 - 1.6 * hit, 1.2 * l2 + (1.6 if i in (7, 15) else 0)), hem=.7 * l3, hot=(1.15 if hit else 1. if i in (7, 15) else .84 + .05 * l), eyes={6: .5, 14: .5, 19: .4, 20: .08, 21: .5}.get(i, 1.), **T)
    k = {6: 1., 7: 2., 8: 3., 14: 1., 15: 2., 16: 3.}.get(i, 0)
    if k: sparks(f, [(CX - 34 + (5 + 5.2 * k) * math.cos(j * 1.13 + 3.3 + i) * (1 + .3 * (j % 3)), GROUND - 62 - (4 + 4.4 * k) * abs(math.sin(j * 1.13 + 3.3 + i)) * (1 + .3 * (j % 2)) + .9 * k * k, 1.5 if k < 2 else 1. if k < 3 else .7) for j in range(9)])
    return f
AT = steps(BASE, None, dict(x=2, lean=3, sq=.96, an=(-34, -37, .04), ne=(33, -66), nw=(33, -80), ha=-1.4, brow=.7, braid=(2, 1)), dict(x=6, lean=8, sq=.91, an=(-31, -39, .10), fe=(-22, -36), ne=(36, -63), nw=(43, -71), ha=-.55, brow=1., jaw=.2, head=(1, 1, -.05), braid=(-2, 2), hem=-1, f2=(-14, 0)), dict(x=9, lean=13, sq=.86, an=(-30, -41, .18), fe=(-21, -36), ne=(37, -60), nw=(47, -60), ha=.25, jaw=.4, eyes=1.1, head=(2, 1, -.08), braid=(-3, 4), hem=-2, f2=(-18, -2)),
    dict(x=-18, y=11, lean=-10, sq=1.05, wide=.97, an=(-79, -44, -.28), hold=0, fe=(-28, -56), fw=(-38, -52), back=1, ne=(26, -84), nw=(17, -100), ha=-.62, jaw=.9, eyes=1.15, head=(-1, 0, .04), braid=(6, -14), hem=5, f1=(22, -6), f2=(-20, 3), hot=1.), dict(x=-32, y=0, lean=-22, sq=.85, wide=1.05, an=(-86, .4, 0), back=0, fe=(-22, -46), fw=(-20, -30), ne=(-1, -54), nw=(-24, -39), ha=3.02, jaw=1., brow=1.2, head=(-1, 3, -.10), braid=(3, -20), hem=3, f1=(27, 0), f2=(-22, 0), hot=1.2), dict(x=-31, lean=-19, sq=.89, nw=(-21, -52), ne=(1, -56), ha=3.45, jaw=.7, head=(-1, 2, -.06), braid=(5, 4), hem=-1),
    dict(x=-22, lean=-13, sq=.92, wide=1.02, hold=1, an=(-48, -8, -.16), fe=(-27, -30), ne=(25, -54), nw=(23, -64), ha=-1.4, jaw=.2, brow=.7, eyes=1., head=(0, 1, 0.), braid=(1, 3), hem=-2, f1=(23, 0), f2=(-20, 0), hot=1.), dict(x=-10, lean=-3, sq=.97, wide=1., an=(-39, -31, .08), fe=(-25, -34), ne=(28, -60), nw=(24, -76), ha=-1.9, jaw=0., brow=.4, braid=(-2, 1), hem=.6, f1=(18, 0), f2=(-15, -2), hot=.9), dict(x=-2, lean=0, sq=1.01, an=(-36, -38, 0.), fe=(-25, -37), ne=(30, -68), nw=(27, -85), ha=-2.15, brow=.2, braid=(.6, 0), hem=.2, f1=(15, 0), f2=(-12, 0), hot=.84))
def attack(i):
    f = idle(0) if i == 0 else figure(**AT[i])
    was, had = f.lit.copy(), f.light.copy()
    if i == 4: sweep(f, CX - 4, GROUND - 78, 62, 6.5, 4.9, 15, .9)
    if i == 5: sweep(f, CX - 38, GROUND - 58, 60, 5.3, 3.35, 22, 1.)
    b = f.solid; f.lit[b] = was[b]; f.light[b] = had[b]
    if i == 5: f.glow(blast(CX - 92, GROUND - 26, 30, 1.1, 5, .8) * (~f.solid), FIRE); sparks(f, [(CX - 90 + (24 + 7 * (j % 4)) * math.cos(j * .47 + 3.0), GROUND - 28 + (20 + 6 * (j % 3)) * math.sin(j * .47 + 3.0), 1.5 if j % 2 else 1.) for j in range(8)]); dust(f, CX - 88, GROUND - 1, 9, 30, 1.1, 2)
    if i == 6: f.glow(blast(CX - 90, GROUND - 24, 17, .6, 9, .7) * (~f.solid), FIRE); sparks(f, [(CX - 90 + (36 + 6 * (j % 4)) * math.cos(j * .47 + 3.0), GROUND - 26 + (30 + 5 * (j % 3)) * math.sin(j * .47 + 3.0), .9) for j in range(8)]); dust(f, CX - 88, GROUND - 2, 9, 37, .8, 2)
    if i == 7: dust(f, CX - 90, GROUND - 4, 7, 40, .45, 2)
    return f
CT = steps(BASE, None, dict(lean=1, ne=(33, -60), nw=(33, -64), ha=-1.0, brow=.5, an=(-36, -34, 0.)), dict(lean=2, sq=.98, tool=0, ne=(33, -54), nw=(22, -38), ha=1., an=(-36, -31, 0.), fe=(-25, -33), braid=(1, 0)), dict(lean=1, sq=1., tool=2, ne=(15, -51), nw=(0, -62), ha=2.75, an=(-37, -29, 0.), fe=(-25, -31), head=(1, -1, .05), jaw=.3, oil=.25, hot=1.), dict(lean=4, sq=1.02, nw=(2, -64), ha=2.6, head=(3, -2, .12), jaw=.8, eyes=1.1, oil=1.25, hot=1.2, braid=(-2, 2)), dict(oil=.85, hot=.9, cool=0., braid=(3, 0)), dict(lean=3, oil=.3, hot=0., cool=.7, nw=(2, -62), ha=3.0, head=(2, -1, .08), jaw=.4, braid=(1, 2)), dict(oil=0., cool=1.1, sq=1.03, an=(-37, -36, -.05), fe=(-25, -37), ne=(17, -51), nw=(3, -58), ha=3.25, head=(1, -1, .04), jaw=.6), dict(cool=1., an=(-37, -38, -.05)),
    dict(lean=1, sq=1., cool=.6, an=(-36, -37, 0.), tool=0, ne=(32, -54), nw=(22, -38), head=(0, 0, 0.), jaw=.1, braid=(-1, 0)), dict(lean=0, tool=1, cool=0., hot=.45, ne=(32, -62), nw=(31, -70), ha=-1.4, jaw=0.), None)
def cast(i):
    if i in (0, 11): return idle(0)
    f = figure(**CT[i]); k = {4: .5, 5: .85, 6: 1., 7: .95, 8: .7, 9: .35}.get(i, 0)
    if k: f.smoke([(CX - 36 - 1.7 * j + (4 + 1.3 * j) * math.sin(j * .9 + i * .8), GROUND - 60 - 5.4 * j * (.4 + .6 * k) - 2.4 * (i - 4), (9.4 - .5 * j) * (.45 + .6 * k), 1.1) for j in range(9)], SILVER[:4], seed=i)
    if i in (6, 7, 8, 9):                                         # the cold of the oil climbs her too, from the floor
        q = {6: .7, 7: 1., 8: .9, 9: .45}[i]; f.glow(np.maximum.reduce([tongue(CX + u, GROUND + .5, h * q, 8.4, 4 * math.sin(j + i), (i * .17 + j * .31) % 1, 2) for j, (u, h) in enumerate(((-31, 34), (-22, 58), (-12, 96), (2, 118), (17, 112), (28, 84), (37, 46)))]) * (.55 + .3 * q) * (~f.solid) * (Y < GROUND), FROST); sparks(f, [(CX - 38 + 26 * math.cos(j * 2.1 + i), GROUND - 60 + 15 * math.sin(j * 2.7 + i), 1.4 if j % 2 else .9) for j in range(6)], FROST)
    return f
HT = steps(BASE, dict(x=7, lean=13, sq=.96, an=(-33, -44, .22), fe=(-26, -46), ne=(35, -72), nw=(42, -88), ha=-1., jaw=1., eyes=.12, brow=-1., head=(4, -1, .24), braid=(9, -12), hem=-4, f2=(-17, -5)), dict(x=11, lean=17, sq=.93, an=(-31, -48, .34), nw=(45, -84), ha=-.7, head=(5, 0, .32), braid=(12, -8), f2=(-15, -8), f1=(18, 0)), dict(x=9, lean=8, sq=.95, an=(-35, -40, -.12), fe=(-26, -40), ne=(34, -68), nw=(38, -80), ha=-1.3, jaw=.6, eyes=.6, head=(2, 1, .10), braid=(-3, 4), hem=2, f2=(-12, 0)), dict(x=6, lean=2, sq=.95, an=(-36, -34, .06), fe=(-25, -34), ne=(31, -64), nw=(31, -79), ha=-1.8, jaw=.2, eyes=.9, brow=1., head=(0, 1, 0.), braid=(-2, 0), hem=1, f1=(16, 0)), dict(x=3, lean=1, sq=.99, an=(-36, -37, 0.), fe=(-25, -37), ne=(30, -67), nw=(28, -83), ha=-2.1, jaw=0., brow=.8, eyes=1., braid=(1, 1), hem=0.), dict(x=1, lean=0, sq=1., brow=.4, braid=(0, 0)), None)
def hurt(i): return idle(0) if i == 6 else figure(**HT[i])
DT = steps(BASE, dict(HT[0]), dict(HT[1]), dict(x=9, lean=7, sq=.96, an=(-34, -44, -.10), fe=(-26, -44), ne=(33, -60), nw=(38, -66), ha=-.6, jaw=.6, eyes=.5, brow=-1., head=(2, 1, .10), braid=(-2, 3), hem=1, f2=(-12, 0), hot=.7), dict(x=8, lean=2, sq=.95, an=(-33, -50, .10), fe=(-26, -52), ne=(31, -54), nw=(34, -50), ha=.6, eyes=1.2, jaw=.4, head=(0, 1, .10), braid=(1, 1), hot=.6), dict(x=5, lean=5, sq=1.02, roll=.20, hold=0, tool=0, an=(-34, -66, .10), fe=(-28, -66), fw=(-33, -76), ne=(26, -74), nw=(30, -88), ha=-1., head=(1, -2, .16), jaw=.8, braid=(2, -6), hot=.5), dict(x=-2, lean=0, roll=.62, an=(-24, -88, .25), fe=(-30, -68), fw=(-40, -80), ne=(22, -82), nw=(20, -98), braid=(-4, -12), hot=.4), dict(x=-14, roll=1.16, an=(-4, -100, .40), fe=(-31, -66), fw=(-42, -76), braid=(-9, -10), jaw=1.), dict(x=-22, roll=1.55, an=(18, -84, .24), fe=(-27, -60), fw=(-37, -68), ne=(20, -76), nw=(17, -94), braid=(-10, 0), head=(0, 1, .02), eyes=.4, jaw=.7, hot=.3),
    dict(an=(42, -31, .0), wide=.86, sq=1.03, fe=(-34, -62), fw=(-50, -70), eyes=1.25, jaw=1.1, f1=(8, -2), f2=(-22, 4), head=(-5, 1, .10), hot=.25), dict(an=(42, -34, -.03), wide=.94, sq=1., fe=(-24, -52), fw=(-26, -40), eyes=.3, jaw=.6, f1=(13, 0), f2=(-13, 0), head=(-1, 1, .02), hot=.15), dict(an=(42, -32, 0.), wide=.90, fe=(-22, -50), fw=(-22, -38), eyes=0., jaw=.3, head=(0, 1, 0.), hot=.08), dict(wide=.92, hot=0.))
def death(i):
    f = figure(**DT[min(i, len(DT) - 1)])
    if i == 7: dust(f, CX + 40, GROUND - 1, 10, 48, 1., 2)
    if i == 8: dust(f, CX + 40, GROUND - 2, 10, 56, .8, 2); sparks(f, [(CX + 42 + 26 * math.cos(j * .7 + 3.1), GROUND - 52 + 20 * math.sin(j * .7 + 3.1), 1.3) for j in range(6)])
    f.gone = {11: .10, 12: .27, 13: .47, 14: .68, 15: .90, 16: 9}.get(i, 0); return f
CLIPS = dict(idle=(idle, 24), attack=(attack, 10), cast=(cast, 12), hurt=(hurt, 7), death=(death, 17)); STRIKES = dict(attack=[5]); VOICE, LIGHT, BITS = 'anvil', FIRE, IRON
