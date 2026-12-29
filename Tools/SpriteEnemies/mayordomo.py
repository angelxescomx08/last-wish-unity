"""Mayordomo de la Cripta: three centuries at the same table. He carries the soup of the day, which looks at you from under its lid, and he has seen what you did with the fish fork."""
import kit; CANVAS = (308, 196, 186, 176); kit.canvas(*CANVAS)
from kit import *
COAT = ramp('080915', '14172e', '20274a', '35426f', '6076ac'); VEST = ramp('3a1c10', '8a5816', 'd09a26', 'f4d45e', 'fff6b8'); LINEN = ramp('3c3a5c', '7c7e9c', 'b8bccc', 'e4e6ea', 'ffffff'); SKIN = ramp('24242e', '4c564e', '7e8c72', 'b0ba90', 'dfe2b8'); SILVER = ramp('1c2236', '46546e', '8496ac', 'c0ced8', 'f2fafc', 'ffffff'); TROU = ramp('12121e', '2a2c3c', '4a4e60', '767c8c'); BONE = ramp('3c2430', '8a6a58', 'd4b88c', 'faecc4'); HERB = ramp('16301c', '3c7a30', '8cc448'); SOUP = ramp('6a1a08', 'cc4a14', 'ff8e24', 'ffd45e', 'fffbd8'); LENS = ramp('274a6a', '6cb0d0', 'c8f2ff', 'ffffff', 'ffffff')
PALETTE = COAT + VEST + LINEN + SKIN + SILVER + TROU + BONE + HERB
#  hold: the lid hangs from his near hand, turned so much; air: bowl and lid are up in the air (x, y, turn, gap); hx: where along the tray his fingers are
#  f1, f2: far and near foot (x, lift, how the toe points); k1, k2: their knees. E, V: elbow and wrist of the arm of the tray; e, w: those of the arm of the napkin; tray: centre, turn, how much of its face is seen; lid: the cover, away from its place (x, y, turn); nap: the napkin, how it hangs; fist: 0 the hand hangs, 1 it closes, 2 it holds the knob of the lid
BASE = dict(x=0., y=0., lean=0., sq=1., wide=1., f1=(-11., 0., 0.), f2=(6., 0., 0.), k1=(-10., -27.), k2=(6., -27.), head=(0., 0., .10), eyes=.55, brow=0., jaw=0., E=(-29., -66.), V=(-41., -79.), tray=(-44., -84., 0., 3.), lid=(0., 0., 0.), e=(18., -63.), w=(-2., -56.), nap=(0., 0.), napon=1, fist=1, hold=0, air=None, hx=0., tail=0., queue=0., t=0., soup=1.)
def figure(**kw):
    p = dict(BASE); p.update(kw); f = Fig(); at = bend(p['x'], p['y'], p['lean'], p['sq'] * .945, p['wide'], 118.); P = lambda *L: [at(q) for q in L]; tl = p['tail']; G = lambda u, v: (CX + p['x'] + u, min(GROUND + .5, GROUND - p['y'] + v)); shift = lambda o, *L: [(o[0] + q[0], o[1] + q[1]) + tuple(q[2:]) for q in L]
    # the two tails of the coat, that end like a swallow's
    f.form(P((-2, -60), (12, -60), (15, -44), (17 + tl * .5, -28), (19 + tl, -8, 1), (12 + tl * .8, -13), (8 + tl * .4, -20), (3, -36)), COAT, 6, -.16)
    f.form(P((4, -60), (14, -62), (22, -46), (29 + tl * .6, -29), (37 + tl * 1.3, -10, 1), (27 + tl, -15), (20 + tl * .5, -21), (10, -38)), COAT, 6, .02); f.stroke(P((15, -56), (21, -42), (26.6 + tl * .6, -27), (33 + tl * 1.2, -13)), COAT[4], .6); f.stroke(P((9, -46), (17, -31), (24 + tl * .7, -18)), COAT[0], .7)
    # legs as long as a heron's, with a stripe, spats and shoes one can see one's face in
    def leg(hip, k, ft, lo):
        h = at(hip); kn = G(*k); a = G(ft[0], -6 - ft[1]); c, s = math.cos(ft[2]), math.sin(ft[2]); S = lambda *L: [(a[0] + u * c - (v + 0) * s, min(GROUND + .5, a[1] + 6 + u * s + (v) * c)) + tuple(z) for u, v, *z in L]
        f.limb([h, ((h[0] + kn[0]) / 2 - .6, (h[1] + kn[1]) / 2), kn, ((a[0] + kn[0]) / 2 + 1.2, (a[1] + kn[1]) / 2), a], (7., 6., 4.8, 4.6, 4.2), TROU, lo, n=44)
        for d in (-1.6, 1.4): f.stroke([(h[0] + d, h[1] + 4), (kn[0] + d, kn[1]), (a[0] + d + .4, a[1] - 1)], TROU[3] if d < 0 else TROU[0], .5)
        f.form(S((-5, -8), (4.4, -8), (5, -3), (4.6, .4, 1), (-6, .4, 1), (-13, .4, 1), (-13.4, -2.4), (-8, -4.6)), COAT, 3, .04 + lo); f.form(S((-4.6, -9), (4.4, -9), (4.8, -3.4), (-1, -2.6), (-7, -4)), LINEN, 3, -.04 + lo); f.stroke(S((-11.6, -2.6), (-8.6, -3.8)), COAT[4], .6)
        for v in (-7.4, -5.2): q = S((-2.4, v))[0]; f.flat(np.hypot(X - q[0], Y - q[1]) < .7, COAT[1])
    leg((-4, -52), p['k1'], p['f1'], -.12); leg((6, -52), p['k2'], p['f2'], .06)
    # what he serves: tray, bowl (once somebody's head), soup and lid
    tx, ty, tr, face = p['tray']; o = at((tx, ty)); c, s = math.cos(tr), math.sin(tr); N = lambda *L: [(o[0] + u * c - v * s, o[1] + u * s + v * c) + tuple(z) for u, v, *z in L]; lx, ly, lr = p['lid']
    def dish():
        def plate(k, r, v): d = X - o[0], Y - o[1]; return ((d[0] * c + d[1] * s) / (25 * k)) ** 2 + ((-d[0] * s + d[1] * c - v) / max(1., (r * k))) ** 2 < 1
        q = N((-25, 0), (25, 0)); [f.limb([N((sg * 21, 0))[0], N((sg * 27, -3.4))[0], N((sg * 31, 0))[0], N((sg * 27, 3))[0], N((sg * 21, .6))[0]], (1.3, 1.5, 1.5, 1.3), SILVER, -.06, n=30) for sg in (-1, 1)]
        m = plate(1., face + 1.2, 1.4); f.part(m, SILVER, np.full((H, W), .22)); m2 = plate(1., face, 0); g = ((X - o[0]) * c + (Y - o[1]) * s) / 25; f.part(m2, SILVER, .62 - .22 * g + .30 * (np.abs(g + .35 - .02 * (Y - o[1])) < .10) + .16 * (np.abs(g - .30) < .05)); inn = plate(.80, face * .74, 0) & (face > 5); f.ink(inn, SILVER, .46 - .2 * g + .26 * (np.abs(g + .30 + .02 * (Y - o[1])) < .12)); e = grow(inn) & ~inn & m2 & (face > 5); f.flat(e, SILVER[1])
        if face > 5: [f.stroke(N((25 * .9 * math.cos(a), face * .88 * math.sin(a)), (25 * .82 * math.cos(a), face * .78 * math.sin(a))), SILVER[2], .6) for a in np.arange(16) * tau / 16]
    def bowl():
        K = N
        if not p['air']: f.form(K((-16, -1), (-13, -6), (-7, -3.6), (0, -6.6), (8, -3.4), (14, -6), (16, -1), (0, 1)), HERB, 3, .04)
        f.form(K((-13, -16), (-12.4, -9), (-9.6, -5), (-7.6, -1, 1), (5.4, -1, 1), (8, -5), (11, -9), (12, -16), (0, -14)), BONE, 7, .06); q = K((-.5, -16))[0]
        for u in (-6.4, 2.8): z = K((u, -8.6))[0]; f.flat(np.hypot(X - z[0], Y - z[1]) < 3.9, BONE[0]); f.eye(z[0], z[1], 3.3, 3.1, SOUP, p['soup'], .35 * (1 if u < 0 else -1), BONE[0], look=(-1, 0))
        z = K((-1.8, -5.4))[0]; f.flat((np.abs(X - z[0]) < 1.) & (np.abs(Y - z[1]) < 1.1), BONE[0]); f.teeth(K((-6.6, -3.4))[0], K((4.4, -3.4))[0], 5, 2.6, BONE, .95, .8)
        e = ((X - q[0]) * c + (Y - q[1]) * s) / 12.6, (-(X - q[0]) * s + (Y - q[1]) * c) / 3.2; r = e[0] ** 2 + e[1] ** 2; f.flat(r < 1, BONE[3]); f.flat(r < .72, BONE[0]); f.glow(np.where(r < .72, (.55 + .5 * noise(X * .4 + p['t'] * 9, Y * .6, 4)) * p['soup'], 0), SOUP)
    def cover(z=None, a=0.):
        z, a = (N((lx, ly))[0], tr + lr) if z is None else (z, a); ca, sa = math.cos(a), math.sin(a); C = lambda *L: [(z[0] + u * ca - v * sa, z[1] + u * sa + v * ca) + tuple(w_) for u, v, *w_ in L]
        m = f.form(C((-18, -2), (-17.4, -10), (-13, -17), (-6, -21), (0, -22), (6, -21), (13, -17), (17.4, -10), (18, -2), (0, 0)), SILVER, 12, .02); f.stroke(C((-14, -5), (-12.4, -11), (-8, -16.4)), SILVER[5], 1.3, m); f.stroke(C((-9.6, -5), (-8.6, -10)), SILVER[4], .8, m); f.stroke(C((13.6, -4), (13, -10), (9.4, -15.6)), SILVER[1], 1., m); f.stroke(C((8, -5), (7.6, -11), (4.6, -17)), SILVER[1], .7, m)
        q = C((1, -10.6))[0]; f.flat((np.hypot((X - q[0]) / 3.4, (Y - q[1]) / 2.9) < 1) | ((np.abs(X - q[0]) < 1.8) & (Y > q[1]) & (Y < q[1] + 4.4)), SILVER[2]); f.flat((np.abs(np.abs(X - q[0]) - 1.4) < .75) & (np.abs(Y - q[1]) < .9), SILVER[0])
        f.form(C((-20, -3), (0, -4.4), (20, -3), (20.4, .4), (0, 1.4), (-20.4, .4)), SILVER, 2, .08); f.limb(C((0, -21), (0, -24)), (1.6, 1.4), SILVER, .0, n=8); q = C((0, -25.4))[0]; f.orb(q[0], q[1], 3., 2.6, SILVER, .10); return C
    # the arm of the tray: a narrow sleeve, a cuff and five white fingers spread under the silver
    def server():
        S0, E, V = (-9, -88), p['E'], p['V']; m1 = ((S0[0] + E[0]) / 2 + 1, (S0[1] + E[1]) / 2 + 1.6); m2 = ((E[0] + V[0]) / 2 - .4, (E[1] + V[1]) / 2 + .8)
        f.limb(P(S0, m1, E, m2, V), (6.6, 6., 5.4, 4.8, 4.2), COAT, .0, n=52); f.stroke(P((S0[0] - 3, S0[1] + 4), (m1[0] - 2.4, m1[1] + 1), (E[0] - 2, E[1] - 1)), COAT[3], .6)
        L = math.hypot(V[0] - E[0], V[1] - E[1]) or 1; u = ((V[0] - E[0]) / L, (V[1] - E[1]) / L); n = (-u[1], u[0]); q = lambda a, b: (V[0] + u[0] * a + n[0] * b, V[1] + u[1] * a + n[1] * b)
        f.form(P(q(-3, -4.6), q(1, -4.8), q(1, 4.8), q(-3, 4.6)), LINEN, 2, .04); z = at(q(-1, 0)); f.flat(np.hypot(X - z[0], Y - z[1]) < 1., VEST[3])
        f.form(P(q(1, -3.4), q(5, -4.6), q(7.4, -1), q(6, 3.4), q(1, 3.4)), LINEN, 3, .12); g = at(q(4.4, 0))
        for k in range(4): d = -7.4 + k * 4.8; e_ = N((d * .9 + p['hx'], face + 2.2))[0]; f.limb([(g[0] + d * .26, g[1]), ((g[0] + e_[0]) / 2 + d * .22, (g[1] + e_[1]) / 2 + 1.2), e_], (1.9, 1.7, 1.1), LINEN, .08, n=16, line=LINEN[1])
    server()
    dish()
    if p['air']:
        ax, ay, ar, gap = p['air']; on = (o, c, s); o = (CX + ax, GROUND + ay); c, s = math.cos(ar), math.sin(ar); bowl(); [f.form([(o[0] + u, o[1] + v), (o[0] + u + 3, o[1] + v - 3), (o[0] + u + 5, o[1] + v + 1)], HERB, 2, .1) for u, v in ((-24 - 2 * gap * .3, 6), (17 + gap * .4, 11), (-9, 16 + gap * .3))]; lx, ly, tr, lr = -.2 * gap, -gap, ar, .05 * gap; cover(); o, c, s = on
    else:
        bowl()
        if not p['hold']: cover()
    # body: he puffs out the chest; coat, waistcoat like a wasp, shirt front
    f.form(P((-3, -98), (-12, -94), (-18.6, -86), (-20, -76), (-16.4, -65), (-12, -56), (-11.6, -48), (0, -46), (11, -48), (13.6, -57), (15.6, -69), (17, -82), (14, -92), (6, -98)), COAT, 10, .0)
    v = f.form(P((-13, -91), (-19, -84), (-20.4, -75), (-17, -64), (-13, -56), (-13.6, -48.4, 1), (-8, -52), (-3, -48, 1), (0, -58), (0, -70), (0, -82), (-1, -92)), VEST, 6, .02); u = (X - at((-9, -70))[0]) - .22 * (Y - at((-9, -70))[1]); f.ink(v & (np.floor((Y - at((0, -50))[1] + .012 * u * u + 300) / 3.6) % 2 == 0), COAT, relief(v, 6) * .9 - .12)
    for q in ((-10.8, -73.4), (-9.6, -66.4), (-8.4, -59.4)): z = at(q); f.orb(z[0], z[1], 1.4, 1.4, VEST, .25)
    f.stroke(P((-8, -66), (-4, -61), (0, -62)), VEST[3], .6)
    f.form(P((-12.6, -94), (-17, -87), (-15, -81), (-10.4, -77, 1), (-5, -83), (-1, -92), (-4, -96)), LINEN, 4, .10); [f.stroke(P((a, -91), (a * .6 - 5., -80)), LINEN[1], .5) for a in (-11, -5.4)]
    f.form(P((-2, -96), (2, -92), (1.4, -83), (0, -73), (1.4, -61), (-.6, -52), (2, -48), (9, -58), (8, -76), (8, -92)), COAT, 5, .08); f.form(P((-3, -96), (1.6, -88), (-1.4, -73, 1), (1.6, -78), (5.6, -80, 1), (4.4, -84), (8, -88), (4, -96)), COAT, 3, .22)
    f.form(P((-13, -94), (-19.6, -87), (-19, -79, 1), (-15.4, -86)), COAT, 2, .16)
    # a decoration for not having asked in three hundred years
    z = at((7, -76)); f.slab([(z[0] - 1.6, z[1] - 4), (z[0] + 1.6, z[1] - 4), (z[0] + 1.6, z[1]), (z[0] - 1.6, z[1])], SOUP, .3); f.orb(z[0], z[1] + 1.6, 2., 2., VEST, .2)
    # head: chin up; he looks at the world along his nose
    o_ = at((0 + p['head'][0], -97 + p['head'][1])); hd = about((0, -97), p['head'][2] + .009 * p['lean'], (o_[0], o_[1] + 97), 1.08); Q = lambda *L: [hd(q) for q in L]; j = p['jaw']
    f.form(P((-5, -98), (-9, -92), (4, -92), (5, -100)), SKIN, 4, -.18)
    f.form(Q((-10, -101), (-11, -94), (-3, -92.4), (7, -94), (8, -101), (0, -97)), LINEN, 3, .06)
    qx = p['queue']; f.limb(Q((8, -107), (14, -105), (17 + qx, -98), (17 + 2 * qx, -89), (21 + 3 * qx, -83)), (3., 2.6, 2.8, 2.6, .6), SILVER, -.10, lambda q, d: .2 * (np.sin(q * 26) > .2) - .1, n=40); f.form(Q((13, -106), (9, -112, 1), (15, -110), (21, -113, 1), (18, -106), (21 + qx, -99, 1), (14, -103)), VEST, 2, -.05)     # his queue, with its bow: it was the fashion the last time he looked
    if j > .15: f.form(Q((-15, -101), (-16 + j, -96 + 3 * j), (-10, -92.6 + 4.6 * j), (-3, -94 + 3 * j), (1, -102)), SKIN, 4, -.05); f.flat(ring(Q((-14.6, -101.6), (-14, -97 + 3 * j), (-9, -96 + 4 * j), (-4, -100), (-9, -103))), SKIN[0])
    h = f.form(Q((-4, -129), (4, -128), (10, -121), (10, -111), (6, -103), (0, -97.6), (-8, -94.4), (-14, -95), (-16, -99), (-13.8, -105), (-15, -112), (-14.6, -120), (-11, -126)) if j <= .15 else Q((-4, -129), (4, -128), (10, -121), (10, -111), (6, -103), (0, -99.6), (-8, -100.6), (-15, -101), (-15, -106), (-15, -112), (-14.6, -120), (-11, -126)), SKIN, 9, .06, .10, 3)
    f.flat(ring(Q((-5.4, -107), (-1, -108.6), (2, -104.6), (-2, -101.6), (-5, -103))) & h & (BAYER < .75), SKIN[1])                         # the hollow of the cheek
    # ear like a bat's, whiskers, hair glued down with embalming oil
    f.form(Q((-1, -112), (3, -110), (4, -103), (0, -97), (-5, -95.4), (-3, -100.6), (-1, -105)), SILVER, 3, .04); f.form(Q((1, -114), (5, -120), (13, -125.6, 1), (11, -116), (7, -109.4), (2.4, -109)), SKIN, 3, .04); f.stroke(Q((4, -113), (7, -117.6), (10.6, -121.6)), SKIN[1], .8)
    f.form(Q((-11.4, -125), (-8, -130.6), (0, -132.6), (8, -130), (12.6, -122), (9, -120), (4.4, -123.6), (-2, -124.6), (-7, -122.6)), SILVER, 4, -.12); [f.stroke(Q((-7 + k * 4, -124.4 - .2 * k), (-3 + k * 4, -129.6 + k), (4 + k * 3, -130 + k * 2.6)), SILVER[0 if k % 2 else 3], .55) for k in range(4)]
    # brow, one eye asleep of boredom, the other behind the monocle
    b = 2. * p['brow']; z = Q((-14, -113.4))[0]; f.eye(z[0], z[1], 2.6, 2.8, SOUP, p['eyes'], .3 + .3 * p['brow'], SKIN[0], cut=h); m = Q((-4.6, -112.4))[0]; q = np.hypot(X - m[0], Y - m[1]); f.mon = m
    f.flat(q < 7.2, SKIN[0]); f.flat(q < 6.4, VEST[2]); f.flat((q < 6.4) & (X - m[0] + Y - m[1] < -2), VEST[4]); f.flat(q < 5.1, SKIN[0]); f.eye(m[0], m[1], 4.9, 4.9, SOUP, 1., 0, SKIN[0], look=(-1.4, 1.2), k=1.15); f.flat(np.hypot((X - m[0] + 1.8) / 1.1, (Y - m[1] - 1.4) / 1.6) < 1, SKIN[0]); lid = (q < 5.1) & (Y < m[1] - 5.1 + 10.2 * (1 - min(1, p['eyes']))); f.flat(lid, SKIN[2]); f.flat(lid & ~np.roll(lid, -1, 0), SKIN[1])
    f.stroke([(m[0] + 5, m[1] + 2.4), (m[0] + 8, m[1] + 12), at((3, -86)), at((1, -78))], VEST[3], .5)
    f.form(Q((-11, -119.4 + b), (-7, -123.4), (0, -123.8 - .5 * b), (6, -120 - b, 1), (0, -121), (-6, -120 + .4 * b)), SILVER, 2, .14); f.form(Q((-17, -120 - b * .5, 1), (-14, -121.4 + .3 * b), (-11.6, -118.6 + b), (-14, -118.8 + .6 * b)), SILVER, 2, .1)
    f.form(Q((-12.6, -117), (-17.4, -114), (-23, -108.6), (-27, -103.6), (-25.6, -100.8), (-21.6, -102.4), (-17, -103.8), (-11.6, -104.6), (-10, -109)), SKIN, 4, .14); f.stroke(Q((-13.4, -115), (-19, -110.4), (-24.6, -104.6)), SKIN[4], .7); z = Q((-20.4, -103.6))[0]; f.flat(np.hypot((X - z[0]) / 1.5, Y - z[1]) < .9, SKIN[0]); f.stroke(Q((-10.4, -107), (-9, -103), (-11, -100.6)), SKIN[1], .6)
    if j <= .15: f.stroke(Q((-15.8, -98.6), (-12, -100.6), (-6.4, -98.4)), SKIN[0], .8); f.stroke(Q((-14, -96.6), (-10, -97)), SKIN[1], .5)
    else: f.teeth(Q((-14, -101.6))[0], Q((-5, -101))[0], 5, 1.8, BONE, .9)
    # black bow tie
    f.form(Q((-9, -95), (-16, -98.4, 1), (-15.6, -90, 1), (-9, -93), (-1, -89.6, 1), (-1, -97, 1)), COAT, 2, .06); z = Q((-8.6, -94))[0]; f.orb(z[0], z[1], 2., 2., COAT, .14)
    # the near arm: across the waist, with a napkin that was white
    S0, E, V = (11, -87), p['e'], p['w']; m1 = ((S0[0] + E[0]) / 2 + 2, (S0[1] + E[1]) / 2 + .6); m2 = ((E[0] + V[0]) / 2, (E[1] + V[1]) / 2 + 1.); f.limb(P(S0, m1, E, m2, V), (7.4, 6.8, 6.2, 5.2, 4.4), COAT, .07, n=56); f.stroke(P((S0[0] - 4, S0[1] + 1), (m1[0] - 3, m1[1]), (E[0] - 3.4, E[1] - 3)), COAT[4], .7); f.stroke(P((E[0] - 2, E[1] + 1), (E[0] - 5, E[1] - 3)), COAT[0], .7)
    f.form(P((2, -95), (9, -96.6), (16, -91), (17, -85), (10, -88), (4, -90)), LINEN, 3, -.34, .5, 4)                                    # dust of centuries on the shoulder
    L = math.hypot(V[0] - E[0], V[1] - E[1]) or 1; u = ((V[0] - E[0]) / L, (V[1] - E[1]) / L); n = (-u[1], u[0]); n = n if n[1] < 0 else (-n[0], -n[1]); q = lambda a, b: (V[0] + u[0] * a - n[0] * b, V[1] + u[1] * a - n[1] * b)
    if p['napon']:
        s1, s2 = p['nap']; a, b_, c_, d = q(-L * .72, -5.4), q(-3, -5), q(-4.6, 19 + s2), q(-L * .66, 17 + s2); f.form(P(a, q(-L * .4, -6.4), b_, (q(-3, 8)[0] + s1 * .4, q(-3, 8)[1]), (c_[0] + s1, c_[1], 1), (q(-L * .35, 21.4 + s2)[0] + s1, q(-L * .35, 21.4 + s2)[1], 1), (d[0] + s1, d[1] - 1, 1), (q(-L * .7, 6)[0] + s1 * .4, q(-L * .7, 6)[1])), LINEN, 4, .10)
        for k in (.3, .52): z = q(-L * k, -3); f.stroke(P(z, (z[0] + s1 * .4 + .6, z[1] + 9), (z[0] + s1, z[1] + 18 + s2)), LINEN[1], .6)
        z = at((q(-L * .3, 13)[0] + s1 * .7, q(-L * .3, 13)[1])); f.flat((np.hypot((X - z[0]) / 2.6, Y - z[1]) < 1) & (BAYER < .8), SOUP[1])
    f.form(P(q(-3.4, -4.8), q(.6, -5), q(.6, 5), q(-3.4, 4.8)), LINEN, 2, .06); z = at(q(-1.4, 2)); f.flat(np.hypot(X - z[0], Y - z[1]) < .9, VEST[3])
    fs = p['fist']
    if p['hold']: a = p['lid'][2]; k = at(q(4.6, 0)); cover((k[0] - 25 * math.sin(a), k[1] + 25 * math.cos(a)), a)
    if fs == 0:
        for A in (((4, -2.6), (8.6, -5), (12.4, -4.6)), ((5, -.6), (10, -1.6), (14, -.4)), ((4.6, 1.6), (9.4, 2.), (12.8, 3.8)), ((2.4, -3), (4, -7), (7, -8.6))): f.limb(P(*[q(*z) for z in A]), (1.9, 1.7, 1.), LINEN, .1, n=18, line=LINEN[1])
        f.form(P(q(.4, -3.6), q(4, -4.4), q(6.6, -2), q(6.4, 2.4), q(3, 4), q(.4, 3.4)), LINEN, 3, .12)
    else: f.form(P(q(.6, -4), q(5, -5), q(8.6, -2.6), q(8.8, 2.4), q(5, 4.6), q(.6, 4)), LINEN, 3, .12); [f.stroke(P(q(5 + .4 * (k % 2), -3 + 2.3 * k), q(8.6, -2.6 + 2.2 * k)), LINEN[1], .5) for k in range(1, 3)]
    f.p = p; return f
def steam(f, i, k, x=-44, y=-98, seed=0): f.smoke([(CX + x + 4 * math.sin(j * 1.7 + i * .9), GROUND + y - 7 * j - (i * 2.3) % 7, max(0, (3.4 - .45 * j) * k), .95) for j in range(4)], LINEN[1:4], seed=seed + 3)
def idle(i):
    t, b, l, l2, l3 = sway(i); k = {13: .5, 14: 1., 15: 1.1, 16: 1.05, 17: 1.1, 18: .9, 19: .3}.get(i, 0)          # once in every breath the dish of the day lifts its lid to see who has come, and he pretends that it does not
    f = figure(t=t, sq=1 + .009 * b, lean=.9 * l, head=(.5 * l2, -.4 * b, .10 + .02 * l2 + .05 * k), tray=(-44 - .4 * l, -84 - .8 * l2, .012 * l3, 3.), lid=(.6 * k, -8.4 * k, .10 * k + (.05 if i in (15, 17) else 0)), E=(-29 + .4 * l, -66 - .5 * l2), V=(-41 - .4 * l, -79 - .8 * l2), e=(18 + .4 * l, -63 - .4 * l), w=(-2, -56 - .5 * l), nap=(1.2 * l3, 0), tail=1.6 * l3, queue=.9 * l3, eyes={7: .3, 8: .06, 9: .35}.get(i, .55 - .15 * min(1, k)))
    if k > .8: steam(f, i, .55 * k, y=-104, x=-48)
    return f
AT = steps(BASE, None,
    dict(lean=2, sq=.99, head=(0, 1, .06), tray=(-43, -70, .02, 4.), E=(-28, -56), V=(-39, -65), e=(8, -70), w=(-31, -88), fist=1, hold=0, napon=0, eyes=.8, brow=.5, tail=-1),
    dict(x=3, lean=6, sq=.97, head=(1, 1, .08), tray=(-34, -68, .10, 5.), E=(-24, -54), V=(-32, -62), e=(23, -78), w=(20, -99), hold=1, lid=(0, 0, .55), k1=(-10, -27), k2=(8, -27), eyes=1., brow=1., tail=-2.4, queue=-1),
    dict(x=6, lean=11, sq=.92, wide=1.03, head=(1, 2, .12), tray=(-24, -70, .22, 6.), E=(-22, -54), V=(-25, -64), e=(28, -80), w=(33, -97), lid=(0, 0, 1.0), k1=(-15, -27), k2=(4, -27), f1=(-9, 0, 0), f2=(12, 0, 0), jaw=.3, tail=-3, queue=-2),
    dict(x=-14, lean=-12, sq=.97, head=(-2, 1, -.05), tray=(-60, -76, -.34, 6.), E=(-31, -76), V=(-50, -73), e=(26, -84), w=(37, -80), lid=(0, 0, 1.7), k1=(-26, -34), k2=(12, -26), f1=(-33, 7, -.25), f2=(20, 0, 0), jaw=.6, brow=1.3, eyes=1., tail=5, queue=3),
    dict(x=-24, lean=-21, sq=.88, wide=1.03, head=(-3, 3, -.12), tray=(-66, -72, -.72, 7.), E=(-35, -74), V=(-54, -72), e=(24, -86), w=(39, -92), lid=(0, 0, 1.3), k1=(-41, -30), k2=(12, -22), f1=(-40, 0, 0), f2=(30, 0, .1), jaw=.9, tail=3, queue=4),
    dict(x=-24, lean=-19, sq=.90, tray=(-65, -73, -.62, 6.), w=(38, -88), lid=(0, 0, 1.45), jaw=.6, tail=-1, queue=-1),
    dict(x=-16, lean=-9, sq=.95, wide=1.01, head=(-1, 1, 0.), tray=(-52, -76, -.18, 4.5), E=(-31, -66), V=(-45, -72), e=(20, -80), w=(16, -96), lid=(0, 0, .5), k1=(-28, -29), k2=(6, -26), f1=(-27, 0, 0), f2=(19, 0, 0), jaw=0., brow=.6, eyes=.8, tail=-2, queue=-2),
    dict(x=-7, lean=-2, sq=.98, head=(0, 0, .06), tray=(-46, -78, -.03, 3.4), E=(-30, -62), V=(-42, -73), e=(8, -74), w=(-29, -93), hold=0, lid=(0, -3, .08), k1=(-17, -28), k2=(6, -27), f1=(-18, 0, 0), f2=(11, 0, 0), brow=.2, eyes=.6, tail=1, queue=1),
    dict(x=-2, lean=0, sq=1., head=(0, 0, .10), tray=(-44, -82, 0, 3.), E=(-29, -65), V=(-41, -77), e=(17, -65), w=(-8, -62), lid=(0, 0, 0.), napon=1, k1=(-12, -27), k2=(6, -27), f1=(-13, 0, 0), f2=(7, 0, 0), brow=0., eyes=.55, tail=.6, queue=.3))
def soup(f, a, mid, b, w, k, t, seed=0):                            # a sheet of boiling broth that flies
    m, _, u, d = tube([a, mid, b], w, 60); n = noise(u * 17 - t * 5, d * 2.4 + seed, 9); f.glow(np.where(m & (d < .62 + .5 * n), (1.02 - .55 * d) * (.62 + .5 * n) * k, 0), SOUP)
    for j in range(7): q = .35 + .1 * j; z = curve([a, mid, b], min(1, q)); r = 1.2 + (j * 5 + seed) % 3 * .6; sd = -1 if j % 2 else 1; f.glow(np.clip(1.2 - np.hypot(X - z[0] - 5 * math.sin(j * 2 + t), Y - z[1] - sd * (w[-1] + 3 + (j * 3) % 5)) / r, 0, 1) * k, SOUP)
def attack(i):
    f = idle(0) if i == 0 else figure(**{**AT[i], 't': i / 10})
    if i in (2, 3): steam(f, i, .8, -42 + 6 * (i - 2), -92)
    if i == 4: soup(f, (CX - 84, GROUND - 76), (CX - 102, GROUND - 84), (CX - 116, GROUND - 74), (3, 6, 4), 1., .4)
    if i == 5: soup(f, (CX - 98, GROUND - 60), (CX - 124, GROUND - 66), (CX - 138, GROUND - 34), (4, 9, 10), 1., .9, 2); f.glow(blast(CX - 140, GROUND - 30, 25, 1.05, 4), SOUP); f.glow(blast(CX - 132, GROUND - 4, 24, .9, 7, .4) * (Y < GROUND + 1), SOUP)
    if i == 6: f.glow(blast(CX - 138, GROUND - 8, 24, .7, 9, .5) * (Y < GROUND + 1), SOUP); steam(f, i, 1.5, -136, -22); steam(f, i, 1.1, -122, -12, 4); sparks(f, [(CX - 120 - 6 * j + (j * 13) % 17, GROUND - 14 - (j * 19) % 46, 1.2) for j in range(8)], SOUP)
    if i == 7: steam(f, i, .8, -134, -16)
    return f
RISE = dict(napon=1, fist=1)
HV = steps(BASE, None,
    dict(lean=-2, sq=.98, head=(-2, 2, -.02), eyes=.95, brow=1., lid=(1, -2, .06), e=(18, -62), w=(-1, -53), tail=-.6),
    dict(x=2, lean=3, sq=.88, wide=1.04, head=(-1, 2, .04), tray=(-42, -66, .03, 4.), E=(-29, -52), V=(-40, -61), k1=(-17, -26), k2=(-1, -26), lid=(0, 0, 0.), e=(20, -60), w=(4, -48), nap=(-1, 0), tail=2, queue=1),
    dict(x=2, lean=1, sq=1.05, wide=.98, head=(1, -1, .20), tray=(-42, -99, .02, 4.), E=(-29, -80), V=(-40, -94), air=(-41, -118, .10, 11.), k1=(-10, -28), k2=(6, -28), e=(22, -68), w=(12, -52), nap=(2, 1), tail=-3, queue=-2, eyes=1.),
    dict(x=8, lean=8, sq=.97, head=(2, 1, .16), tray=(6, -118, -.55, 13.), hx=-15, E=(-18, -104), V=(-10, -114), air=(-46, -127, .5, 17.), k1=(-16, -30), k2=(5, -27), f1=(-12, 4, -.1), f2=(10, 0, 0), e=(20, -66), w=(28, -48), fist=0, napon=0, brow=1.3, jaw=.2, tail=-4, queue=-2),
    dict(x=12, lean=15, sq=.92, wide=1.03, head=(2, 2, .12), tray=(24, -112, -.9, 15.), hx=-18, E=(-10, -108), V=(8, -112), air=(-54, -131, 1.0, 19.), k1=(-26, -40), k2=(2, -26), f1=(-22, 17, -.2), f2=(11, 0, 0), e=(23, -70), w=(37, -58), jaw=.5, tail=-6, queue=-3),
    dict(x=-6, lean=-2, sq=1.02, head=(-1, 0, .02), tray=(-25, -137, 1.25, 7.), hx=17, E=(-21, -102), V=(-17, -117), air=(-82, -137, 1.7, 17.), k1=(-34, -38), k2=(6, -26), f1=(-38, 12, -.35), f2=(17, 0, .1), e=(27, -78), w=(41, -76), jaw=.8, brow=1.5, tail=5, queue=3),
    dict(x=-30, lean=-14, sq=.97, head=(-3, 2, -.10), tray=(-67, -104, .90, 3.4), hx=18, E=(-32, -86), V=(-52, -84), air=(-58, -146, 3.4, 16.), k1=(-43, -34), k2=(10, -26), f1=(-52, 4, -.2), f2=(28, 0, .2), e=(25, -86), w=(39, -96), jaw=1., tail=8, queue=5),
    dict(x=-46, lean=-26, sq=.84, wide=1.05, head=(-3, 4, -.18), tray=(-74, -52, -.10, 3.), hx=20, E=(-36, -70), V=(-56, -53), air=(-58, -138, 4.8, 14.), k1=(-44, -30), k2=(12, -20), f1=(-46, 0, 0), f2=(36, 0, .25), e=(22, -90), w=(35, -106), jaw=1., tail=4, queue=5),
    dict(x=-47, lean=-24, sq=.86, tray=(-75, -50, .02, 3.), V=(-57, -52), air=(-64, -124, 5.8, 13.), w=(36, -101), jaw=.7, tail=-2, queue=-1),
    dict(x=-37, lean=-12, sq=.93, wide=1.02, head=(-1, 1, .02), tray=(-54, -72, .04, 3.6), hx=6, E=(-34, -62), V=(-49, -68), air=(-68, -106, 6.28, 11.), k1=(-36, -30), k2=(8, -25), f1=(-34, 0, 0), f2=(24, 0, 0), e=(23, -72), w=(26, -52), jaw=0., brow=1., eyes=.9, tail=-3, queue=-2),
    dict(x=-22, lean=2, sq=.90, wide=1.03, head=(0, 2, .08), tray=(-46, -70, 0, 3.4), hx=0, E=(-31, -56), V=(-43, -65), air=None, lid=(0, -4, .08), k1=(-24, -27), k2=(4, -26), f1=(-22, 0, 0), f2=(13, 0, 0), e=(21, -62), w=(8, -48), fist=1, napon=1, nap=(-1, 1), eyes=.7, brow=.4, tail=2, queue=1.4),
    dict(x=-9, lean=1, sq=1.01, head=(0, -1, .16), tray=(-44, -86, 0, 3.), E=(-29, -67), V=(-41, -81), lid=(0, 0, 0.), k1=(-14, -27), k2=(6, -27), f1=(-15, 3, 0), f2=(8, 0, 0), e=(18, -64), w=(-1, -57), nap=(1.4, 0), eyes=.35, brow=0., tail=-1, queue=-.6),
    dict(x=-2, lean=0, sq=1., head=(0, 0, .11), tray=(-44, -84, 0, 3.), E=(-29, -66), V=(-41, -79), k1=(-11, -27), f1=(-12, 0, 0), f2=(6, 0, 0), nap=(.4, 0), eyes=.5, tail=.6, queue=.3))
def glint(f, x, y, r, k=1.): x, y = CX + x, GROUND + y; dx, dy = np.abs(X - x), np.abs(Y - y); f.glow(np.maximum(np.clip(1.1 - (dx + dy * 5) / r, 0, 1), np.clip(1.1 - (dy + dx * 5) / r, 0, 1)) * k, STEELARC)
def heavy(i):
    if i == 0: return idle(0)
    f = figure(**{**HV[i], 't': i / 14})
    if i == 5: glint(f, 28, -122, 15)
    if i == 6: sweep(f, CX - 4, GROUND - 80, 62, 5.4, 4.3, 12, .8)
    if i == 7: sweep(f, CX - 26, GROUND - 66, 82, 5.4, 3.5, 24, 1.)
    if i == 8:
        sweep(f, CX - 36, GROUND - 54, 100, 4.6, 2.75, 30, 1.); x = CX - 146; f.glow(blast(x, GROUND - 46, 21, 1.1, 5, 1.2), STEELARC); f.glow(tube([(x + 8, GROUND - 96), (x - 22, GROUND - 46), (x + 6, GROUND - 4)], (.4, 4.4, .4), 50)[0] * 1. * (X > 2), STEELARC); dust(f, CX - 96, GROUND - 1, 8, 28, 1.1, 2)
    if i == 9: sweep(f, CX - 36, GROUND - 54, 104, 3.6, 2.6, 14, .6); x = CX - 150; f.glow(tube([(x + 6, GROUND - 100), (x - 20, GROUND - 48), (x + 4, GROUND - 2)], (.3, 1.8, .3), 50)[0] * .7 * (X > 2), STEELARC); dust(f, CX - 98, GROUND - 2, 8, 36, .8, 2)
    if i == 11: sparks(f, [(CX - 66 + 14 * math.cos(j) * (1 + j % 2), GROUND - 84 - 12 * abs(math.sin(j * 1.7)), 1.3) for j in range(8)], SOUP); steam(f, i, .8, -66, -96)
    return f
CT = steps(BASE, None,
    dict(lean=2, sq=.99, head=(1, 1, .16), eyes=.3, e=(17, -68), w=(-6, -76), nap=(1, 0), brow=.3),
    dict(lean=4, sq=.98, head=(1, 2, .14), eyes=.12, e=(12, -72), w=(-12, -92), nap=(2, 1), tail=-1),
    dict(x=-2, lean=-4, sq=.95, wide=1.02, head=(-3, 5, -.10), eyes=.05, e=(10, -72), w=(-15, -89), tray=(-46, -80, -.03, 3.), E=(-30, -62), V=(-43, -75), nap=(-2, 1), brow=1., tail=2, queue=2, lid=(0, -2, .05)),
    dict(x=0, lean=2, sq=1., wide=1., head=(-1, 1, .10), eyes=.3, w=(-13, -92), tray=(-44, -84, 0., 3.), E=(-29, -66), V=(-41, -79), nap=(2, 0), brow=.6, tail=-2, queue=-2, lid=(0, 0, 0.)),
    dict(x=-3, lean=-5, sq=.95, head=(-4, 6, -.14), eyes=.7, w=(-16, -88), nap=(-2, 1), brow=1.2, tail=3, queue=2, lid=(1, -3, .06)),
    dict(x=2, lean=3, sq=1.07, wide=1.02, head=(1, -2, .06), eyes=1., brow=1.6, e=(22, -72), w=(2, -57), nap=(3, 1), tail=-4, queue=-3, tray=(-44, -87, 0., 3.), E=(-30, -68), V=(-41, -82), lid=(0, 0, 0.)),
    dict(sq=1.08, lean=2, head=(0, -2, .02), tail=2, queue=1.6, nap=(-1, 0)),
    dict(sq=1.075, head=(-1, -2, .0), tail=3, queue=2, nap=(1.4, 0), lid=(0, -2, .05)),
    dict(x=1, sq=1.04, lean=1, head=(0, -1, .05), eyes=.85, brow=.9, e=(19, -66), w=(-1, -57), tail=-1, nap=(-1, 0), lid=(0, 0, 0.)),
    dict(x=0, sq=1.01, lean=0, wide=1., head=(0, 0, .09), eyes=.65, brow=.3, tray=(-44, -85, 0., 3.), E=(-29, -66), V=(-41, -80), e=(18, -63), w=(-2, -56), tail=.8, queue=0, nap=(.4, 0)), None)
def cast(i):
    if i in (0, 11): return idle(0)
    f = figure(**{**CT[i], 't': i / 12})
    if i in (3, 5): x, y = CX - 24, GROUND - 90; f.smoke([(x - 6 - 7 * j, y + 2 * math.sin(j * 2), 3.6 - .5 * j, .9) for j in range(4)], LINEN[1:4], seed=i)
    if i >= 6 and i < 10:                                           # his shadow stands up straight behind him: it is the reproach of eleven generations of butlers
        k = (.8, 1., .9, .5)[i - 6]; g = f.solid.copy(); hot = np.zeros((H, W)); R = int(17 * k) + 3
        for d in range(R):
            n = grow(g); n[:-1] |= g[1:]; e = n & ~g; g = n; hot[e] = 1.05 - d / R
        u = noise(X * .24, Y * .10 + i * 2.3, 6); f.glow(np.where((hot > 0) & (Y < GROUND - 3), np.clip(hot * 1.5 * np.clip((GROUND + 4 - Y) / 18, 0, 1) + (u - .62) * 1.9, 0, .74) * (.55 + .45 * k), 0) * (~f.solid), SOUP)
        glint(f, f.mon[0] - CX - 3, f.mon[1] - GROUND - 3, 9 * k + 3)
    return f
HT = steps(BASE,
    dict(x=8, lean=14, sq=.96, head=(3, -1, .36), eyes=1., jaw=1., brow=-1.4, tray=(-40, -88, .24, 6.), E=(-28, -76), V=(-37, -86), lid=(4, -13, .5), k1=(-15, -30), k2=(8, -27), f1=(-17, 8, -.4), f2=(8, 0, 0), e=(22, -78), w=(33, -92), fist=0, napon=0, tail=-6, queue=5),
    dict(x=14, lean=20, sq=.93, head=(5, 0, .48), tray=(-36, -92, .34, 7.), E=(-26, -84), V=(-33, -93), lid=(8, -22, .9), k1=(-14, -32), f1=(-14, 13, -.5), e=(23, -84), w=(37, -101), tail=-7, queue=7),
    dict(x=12, lean=9, sq=.95, head=(2, 2, .20), jaw=.5, brow=-.6, tray=(-42, -80, -.10, 4.), E=(-30, -64), V=(-40, -75), lid=(3, -10, .3), k1=(-14, -27), f1=(-12, 0, 0), e=(21, -72), w=(31, -72), tail=3, queue=-2),
    dict(x=8, lean=2, sq=.97, head=(0, 2, .06), jaw=.2, brow=1., tray=(-44, -80, .05, 3.4), E=(-29, -63), V=(-41, -75), lid=(0, -1, -.05), k1=(-12, -27), k2=(8, -27), f1=(-13, 0, 0), e=(20, -66), w=(18, -52), tail=2, queue=-2),
    dict(x=4, lean=0, sq=.99, head=(0, 1, .08), jaw=0., brow=.8, eyes=.8, tray=(-44, -83, -.02, 3.), E=(-29, -65), V=(-41, -78), lid=(0, 0, 0.), k1=(-11, -27), k2=(6, -27), f1=(-12, 0, 0), f2=(7, 0, 0), e=(18, -64), w=(2, -56), fist=1, napon=1, nap=(-1, 0), tail=-1, queue=.6), None)
def hurt(i): return idle(0) if i == 6 else figure(**{**HT[i if i < 5 else 4], 't': i / 7, **(dict(x=1.5, sq=1., head=(0, 0, .10), brow=.3, eyes=.6, w=(-1, -56), nap=(.4, 0), tail=.4, queue=0) if i == 5 else {})})
#  he comes apart with his chin up, and does not spill one drop
DT = steps(BASE, dict(HT[0]), dict(HT[1]),
    dict(x=9, lean=4, sq=1., head=(1, 0, .22), jaw=.3, eyes=.7, brow=-.8, tray=(-43, -84, .06, 3.4), E=(-29, -66), V=(-41, -79), lid=(1, -3, .06), k1=(-12, -27), k2=(8, -27), f1=(-13, 0, 0), f2=(7, 0, 0), e=(20, -70), w=(22, -52), fist=0, napon=0, tail=2, queue=-3),
    dict(x=6, lean=-3, sq=.98, head=(-1, 1, .06), jaw=0., eyes=.6, brow=-1., tray=(-44, -84, 0., 3.), lid=(0, 0, 0.), e=(17, -65), w=(-3, -60), fist=1, tail=1, queue=1),
    dict(x=5, lean=-10, sq=.94, head=(-3, 4, -.16), eyes=.3, tray=(-47, -80, 0., 3.), E=(-33, -60), V=(-45, -74), e=(14, -66), w=(-9, -66), tail=3, queue=3),
    dict(x=4, lean=-15, sq=.86, head=(-4, 8, -.30), eyes=.15, tray=(-48, -78, 0., 3.), E=(-36, -56), V=(-46, -71), k1=(-15, -26), k2=(3, -26), tail=4, queue=4),
    dict(x=4, lean=-13, sq=.72, wide=1.06, head=(-3, 9, -.22), k1=(-21, -20), k2=(-6, -21), f1=(-12, 0, 0), f2=(9, 0, 0), tray=(-47, -76, 0., 3.), E=(-35, -54), V=(-45, -69), e=(16, -58), w=(-6, -52), tail=1, queue=2),
    dict(x=4, lean=-9, sq=.52, wide=1.14, head=(-1, 8, -.08), k1=(-25, -12), k2=(-13, -14), f1=(-9, 0, .2), f2=(14, 0, .2), tray=(-45, -78, 0., 3.), E=(-34, -56), V=(-44, -70), e=(19, -50), w=(2, -38), eyes=.4, tail=3, queue=-1),
    dict(sq=.34, wide=1.22, lean=-5, head=(1, 6, .06), k1=(-26, -6), k2=(-15, -8), f1=(-3, 0, .5), f2=(20, 0, .5), tray=(-43, -70, 0., 3.), E=(-34, -46), V=(-42, -58), e=(22, -40), w=(7, -22), eyes=.5, tail=5, lid=(1, -8, .10)),
    dict(sq=.22, wide=1.28, lean=-3, head=(2, 8, .14), k1=(-26, -4), k2=(-15, -5), tray=(-42, -50, 0., 3.), E=(-34, -36), V=(-41, -34), w=(8, -10), eyes=.3, lid=(1, -9, .12)),
    dict(sq=.19, head=(2, 12, .16), eyes=.08, tray=(-42, -38, 0., 3.), V=(-41, -24), E=(-34, -30), lid=(1, -7, .08), soup=.8), dict(lid=(0, -3, .04), soup=.5, eyes=0.), dict(lid=(0, 0, 0.), soup=.2))
def death(i):
    f = figure(**{**DT[min(i, len(DT) - 1)], 't': i / 17})
    if i in (7, 8, 9): k = i - 7; dust(f, CX + 4, GROUND - 1, 10, (26, 34, 40)[k], (.9, .8, .45)[k], 3)
    f.gone = {11: .10, 12: .27, 13: .47, 14: .68, 15: .90, 16: 9}.get(i, 0); return f
CLIPS = dict(idle=(idle, 24), attack=(attack, 10), heavy=(heavy, 14), cast=(cast, 12), hurt=(hurt, 7), death=(death, 17)); STRIKES = dict(attack=[5], heavy=[8]); VOICE, LIGHT, BITS = 'taxdemon', SOUP, SILVER
HEAVY_VOICE = 'anvil_clang'
