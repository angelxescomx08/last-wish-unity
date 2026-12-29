"""Jinete sin Cabeza: he has carried a pumpkin with his hat on for two hundred years, in case somebody recognises it. It is the horse who does the looking."""
import kit; CANVAS = (392, 232, 236, 206); kit.canvas(*CANVAS)
from kit import *
HORSE = ramp('171c30', '46536c', '8092a2', 'b6c6c2', 'e4efe0', 'ffffff'); MANE = ramp('07060e', '1a182c', '35335a', '605e92'); COAT = ramp('110816', '2f1540', '562a6e', '8850a0', 'c792d4'); LINING = ramp('32100c', '7a2a12', 'c85a18', 'f59a34', 'ffd884'); PUMP = ramp('5c1a0c', 'b4440e', 'ee7e1a', 'ffb444', 'ffe6a0'); BREECH = ramp('3c3448', '8a7c84', 'd0c0ac', 'f6ecd4'); BOOT = ramp('0c0a12', '26202c', '4a3f4c', '8a7a80'); GOLD = ramp('4a2410', 'a0621c', 'e8b03c', 'fff0a8'); STEEL = ramp('26304a', '6c7c98', 'b4c4d2', 'f0f8fa', 'ffffff'); STEM = ramp('16301c', '3a6a2c', '7eac40'); GHOST = ramp('0f3a1c', '1f8a34', '6ade3e', 'ccff80', 'faffe4')
PALETTE = HORSE + MANE + COAT + LINING + PUMP + BREECH + BOOT + GOLD + STEEL + STEM
#  legs: near fore, far fore, near hind, far hind: where the knee (or hock) is, where the fetlock is and how the hoof is turned. r: how far the horse goes up on its hind legs; neck, head: the two turns of its neck; ra: how the rider sits; E, W, bl: elbow, hand and point of the sabre; pk: the pumpkin (x, y, turn), e, w: the arm that holds it
LEGS = ((-19., -25., -20., -7., 0.), (-29., -25., -30., -7., 0.), (44., -23., 40., -7., 0.), (33., -22., 28., -7., 0.))
BASE = dict(x=0., y=0., r=0., bob=0., legs=LEGS, neck=0., head=0., jaw=.32, eye=1., look=(-1.2, .3), ear=0., mane=0., tail=(0., 0.), ra=0., rx=0., ry=0., E=(-19., -100.), W=(-28., -113.), bl=-2.86, pk=(-16., -82., -.06), pkon=1, burn=.9, e=(12., -77.), w=(-6., -70.), hand=0, cape=(0., 0.), wisp=1., t=0., rib=1., empty=0., heap=None, free=None)
def figure(**kw):
    p = dict(BASE); p.update(kw); f = Fig(); ox, oy = CX + p['x'], GROUND - p['y'] + p['bob']; c, s = math.cos(p['r']), math.sin(p['r']); R = lambda q: (ox + 36 + (q[0] - 36) * c - (q[1] + 48) * s, oy - 48 + (q[0] - 36) * s + (q[1] + 48) * c) + tuple(q[2:]); B = lambda *L: [R(q) for q in L]; G = lambda u, v: (CX + p['x'] + u, min(GROUND + .5, GROUND + v)); sd = about((4, -64), p['ra'], (p['rx'], p['ry'])); S = lambda *L: [R(sd(q)) for q in L]; lerp = lambda a, b, k: (a[0] + (b[0] - a[0]) * k, a[1] + (b[1] - a[1]) * k)
    # tail: a long black rag of smoke
    ta, tb = p['tail']; T = [R((43, -61)), (R((43, -61))[0] + 11 + ta * .3, R((43, -61))[1] - 2 - tb), (R((43, -61))[0] + 18 + ta, R((43, -61))[1] + 16 - tb * 1.6), (R((43, -61))[0] + 15 + ta * 2, min(GROUND - 4, R((43, -61))[1] + 38 - tb * 2.6)), (R((43, -61))[0] + 21 + ta * 3, min(GROUND - 1, R((43, -61))[1] + 53 - tb * 3.4))]
    f.limb(T, (3.4, 5.6, 6.8, 5.4, .8), MANE, .02, lambda q, d: .16 * np.sin(q * 9 + (X + Y * .3) * 1.1), n=60)
    for k, L in ((.55, 14), (.78, 11)): q = curve(T, k); f.form([(q[0] - 4, q[1] - 5), (q[0] + 4, q[1] - 5), (q[0] + 7 + ta * .8, q[1] + L - tb, 1)], MANE, 3, .02)
    # cape: black outside, the colour of the pumpkin inside
    ca, cb = p['cape']
    if not p['empty']:
        sh = S((5, -101))[0]; C = lambda u, v, k=1.: (sh[0] + u + ca * k * (u + 6) / 30, sh[1] + v - cb * k * (u + 6) / 30)
        f.form([S((-3, -101))[0], S((9, -102))[0], C(20, 8), C(32, 14), C(46, 26, 1.1), C(58, 32, 1.2) + (1,), C(50, 37, 1.1), C(52, 48, 1.2) + (1,), C(42, 45), C(39, 57, 1.1) + (1,), C(31, 49), C(24, 56) + (1,), C(18, 44), C(8, 34)], LINING, 8, -.10, .1); [f.stroke([C(8 + a, 12 + a * .2), C(20 + a, 26 + a * .2), C(a * 1.1 + 28, 40)], LINING[0], .8) for a in (0, 9)]
        f.form([S((-4, -102))[0], S((8, -103))[0], C(18, 4), C(31, 9), C(46, 22, 1.1), C(59, 30, 1.2) + (1,), C(45, 28, 1.1), C(33, 19), C(20, 15), C(8, 14)], COAT, 5, .02); f.stroke([C(9, 6), C(22, 9), C(35, 15), C(48, 24, 1.1)], COAT[3], .6)
    def leg(root, L, lo, hind):
        kx, ky, fx, fy, ha = L; a = R(root); k = G(kx, ky); e = G(fx, fy); co, si = math.cos(ha), math.sin(ha); Z = lambda *Q: [(e[0] + u * co - v * si, min(GROUND + .5, e[1] + u * si + v * co)) + tuple(z) for u, v, *z in Q]
        dark = lambda q, d: -.34 * np.clip((q - .42) / .5, 0, 1) + .10 * (noise(X * .24, Y * .24, 5) - .5)
        if hind: m1 = (a[0] * .55 + k[0] * .45 - 6, a[1] * .55 + k[1] * .45 + 1); f.limb([a, m1, k, (lerp(k, e, .5)[0] + .6, lerp(k, e, .5)[1]), e], (12.5, 8.6, 4.6, 3.1, 3.5), HORSE, lo, dark, n=60)
        else: m1 = (lerp(a, k, .5)[0] - 1, lerp(a, k, .5)[1]); f.limb([a, m1, k, lerp(k, e, .5), e], (9., 6.8, 4.5, 3., 3.4), HORSE, lo, dark, n=60)
        f.form(Z((-3.6, -5), (3.6, -5.4), (6.6, 1.4), (8.6, 5, 1), (3.4, 3), (-1, 4.8, 1), (-4.4, 2.4), (-6.4, 3.6, 1), (-4.4, -1)), MANE, 3, .02 + lo * .5); f.form(Z((-4, 2), (3, 2), (4.6, 7.2, 1), (-7, 7.2, 1), (-6, 4)), BOOT, 2, .06 + lo * .5)
        if e[1] < GROUND - 10: q = Z((-1, 8.4))[0]; f.glow(np.clip(1.1 - np.hypot((X - q[0]) / 6, (Y - q[1]) / 2.2), 0, 1) * .7 * (~f.solid), GHOST)
    leg((-14, -46), p['legs'][1], -.24, False); leg((30, -48), p['legs'][3], -.24, True)
    # the horse: pale, dappled, older than its bones
    dap = .20 * (noise(X * .34 - p['x'] * .34, Y * .34, 15) > .60) * 1.
    m = f.form(B((-14, -66), (-2, -62), (14, -62), (28, -67), (41, -63), (48, -52), (45, -40), (32, -35), (14, -31), (-6, -31), (-20, -34), (-30, -42), (-32, -53), (-24, -63)), HORSE, 15, -.02, .12, 2, add=dap - .04)
    if p['rib']:                                                   # what the two centuries have left open
        h = ring(B((13, -49), (19, -53), (27, -52), (30, -44), (26, -37), (18, -34.6), (12, -40))) & m; f.flat(grow(h) & m, HORSE[1]); f.flat(h, MANE[0]); f.glow(np.where(h, .34 + .3 * noise(X * .3, Y * .3 - p['t'] * 6, 4) - .2, 0) * p['burn'], GHOST)
        for u in (15.6, 20.6, 25.6): f.limb(B((u + 1, -53), (u - 1.4, -45), (u + 1.6, -36.6)), (1.5, 1.6, 1.), BREECH, .06, n=20)
    f.stroke(B((-20, -58), (-26, -49), (-21, -39)), HORSE[1], .7, m); f.stroke(B((38, -60), (41, -52), (38, -44)), HORSE[4], .7, m); f.stroke(B((-12, -33), (2, -33.4), (14, -33)), HORSE[1], .6, m)
    leg((-20, -47), p['legs'][0], .0, False); leg((37, -50), p['legs'][2], -.02, True)
    # the cloth of the regiment, and the saddle
    f.form(B((-8, -65), (4, -63.4), (16, -64), (19, -60), (16, -46, 1), (10, -48.6), (4, -43, 1), (-4, -47), (-10, -43, 1), (-11, -56)), COAT, 5, .04); f.stroke(B((-9.4, -47), (-3, -49.6), (4, -46), (10, -51), (15.6, -48.6)), GOLD[2], .7); f.form(B((-8, -68, 1), (-2, -65.4), (10, -65), (18, -69, 1), (20, -62), (12, -59), (-6, -60)), BOOT, 3, .08); f.stroke(B((3, -44), (3, -32)), BOOT[1], 1.2)
    # the arm of the sabre, on the far side
    if not p['empty']:
        S0, E, W_ = (-6, -97), p['E'], p['W']; h_ = S(W_)[0]; a = p['bl'] + p['ra'] + p['r']; co, si = math.cos(a), math.sin(a); K = lambda *L: [(h_[0] + u * co - v * si, h_[1] + u * si + v * co) + tuple(z) for u, v, *z in L]
        f.form(K((4, -1.8), (16, -3), (28, -2.6), (37, .4), (45, 6.6, 1), (35, 4.6), (26, 2), (15, 1.4), (4, 1.8)), STEEL, 2, -.10); f.stroke(K((6, -.8), (17, -1.8), (28, -1.4), (38, 2.4)), STEEL[4], .5); f.stroke(K((6, 1.2), (16, .6), (26, 1.2)), STEEL[1], .45)
        f.limb(S(S0, lerp(S0, E, .5), E, lerp(E, W_, .55), lerp(E, W_, .84)), (6.8, 6., 5.4, 5.4, 6.), COAT, -.06, n=50); f.limb(S(lerp(E, W_, .74), lerp(E, W_, .92)), (6.4, 6.8), GOLD, -.06, n=12)
        f.orb(h_[0], h_[1], 3.6, 3.4, BREECH, .02); f.form(K((3, -5), (5.4, -4), (5.6, 4), (3, 6), (-4, 6.4), (-5.6, 3.6), (-2.6, 3.8), (2, 3.6)), GOLD, 2, .06); [f.stroke(K((-1.8 + 2 * k, -2.8), (-2.4 + 2 * k, 1.4)), BREECH[1], .45) for k in range(3)]
    # neck and head of the only one who sees where they are going
    nk = about((-16, -58), p['neck']); N = lambda *L: [R(nk(q)) for q in L]; hq = about((-35, -95), p['head']); Q = lambda *L: N(*[hq(q) for q in L]); j = p['jaw']; mn = p['mane']
    f.form(Q((-31, -98), (-33, -108.6 - p['ear'], 1), (-37.6, -101)), HORSE, 2, -.2)
    f.form(B((-10, -64)) + N((-13, -76), (-20, -90), (-29, -100), (-38, -100), (-42, -92), (-36, -84), (-32, -74)) + B((-32, -57), (-27, -48), (-16, -52)), HORSE, 11, -.02, .1, 6, add=dap * .7); f.stroke(N((-36, -84), (-29, -74)) + B((-26, -60)), HORSE[1], .8)
    if j > .15:
        f.form(Q((-39, -80), (-46, -73 + 3 * j), (-54, -65.6 + 5 * j), (-57, -65 + 6 * j), (-56, -62 + 7 * j), (-50, -61 + 7 * j), (-40, -69 + 4 * j), (-33, -79)), HORSE, 4, -.16); f.flat(ring(Q((-41, -79), (-57, -69.6), (-56.6, -65 + 5 * j), (-50, -66 + 5 * j), (-41, -73 + 2 * j))), LINING[0]); f.teeth(Q((-55.8, -64.6 + 5.4 * j))[0], Q((-47.6, -67.4 + 4.4 * j))[0], 5, -2.6, BREECH, .85, 1.1)
    h = f.form(Q((-31, -98), (-38, -101), (-44, -97), (-50, -87), (-56, -79), (-61.6, -73.6), (-61, -68), (-56, -66.4), (-50, -70), (-43, -74), (-35, -78), (-30, -86)), HORSE, 7, .06, .08, 9)
    f.form(Q((-56.4, -79), (-61.8, -74), (-61.2, -68), (-56, -66), (-51, -69.6), (-52, -75)), MANE, 4, .16); z = Q((-59, -73))[0]; f.flat(np.hypot((X - z[0]) / 1.3, (Y - z[1]) / 1.7) < 1, MANE[0])
    if j <= .15: f.stroke(Q((-60, -68.6), (-54, -70), (-48.6, -73)), MANE[0], .8)
    else: f.teeth(Q((-59, -68.4))[0], Q((-49, -71.6))[0], 6, 2.8, BREECH, .95, 1.1)
    f.stroke(Q((-46, -78), (-40, -78), (-34, -82)), HORSE[1], .7, h); f.stroke(Q((-43, -96), (-49, -87), (-55, -79.6)), HORSE[5], .8, h)
    for k, (u, L, d) in enumerate(((-33, 15, -1), (-24, 20, 0), (-19, 23, 0), (-14, 22, 1), (-11, 17, 1))):                        # its mane, torn like an old flag
        v = (-100, -95, -87, -78, -69)[k]; q = N((u, v))[0]; q2 = N((u + 5, v + 9))[0]; f.form([(q[0] - 3, q[1] - 3), (q[0] + 4, q[1] - 4), (q[0] + 9 + mn * .7, q[1] + L * .3 - mn * .2), (q[0] + 10 + mn * 1.6 + d, q[1] + L * (1 - .10 * abs(mn) ** .8), 1), (q[0] + 4 + mn * .5, q[1] + L * .62), (q2[0] - 7, q2[1] + 1)], MANE, 4, .03 * (k % 2), .1, k)
    f.form(Q((-30, -101), (-38, -106), (-46, -101 + mn * .2), (-50, -92 + mn * .3, 1), (-43, -96), (-41, -89, 1), (-37, -96)), MANE, 3, .05)
    f.form(Q((-29.6, -97), (-28.6, -110 - p['ear'], 1), (-34.6, -102.6), (-34.6, -98)), HORSE, 2, .1); f.stroke(Q((-30.4, -99), (-29.6, -106 - p['ear'] * .7)), HORSE[1], .6)
    # bridle, and the eye
    f.stroke(Q((-52, -84), (-47, -77), (-44, -74)), BOOT[1], 1.2, h | grow(h)); f.stroke(Q((-39, -99), (-37, -88), (-44.4, -76)), BOOT[1], 1.1, h); z = Q((-49, -72.6))[0]; f.orb(z[0], z[1], 2.1, 2.1, GOLD, .16)
    if not p['empty']: r0, r1 = Q((-49, -72))[0], S((-7, -68))[0]; f.stroke([r0, ((r0[0] + r1[0]) / 2 - 4, (r0[1] + r1[1]) / 2 + 11), r1], BOOT[2], .8, np.ones((H, W), bool))
    z = Q((-42.4, -89.6))[0]; ey = p['eye']; f.flat(np.hypot((X - z[0]) / 6., (Y - z[1]) / 5.7) < 1, HORSE[0]); f.flat(np.hypot((X - z[0]) / 4.9, (Y - z[1]) / (4.7 * max(.1, min(1.06, ey)))) < 1, HORSE[5])
    if ey > .3: f.eye(z[0] + p['look'][0], z[1] + p['look'][1], 2.5, 2.6, GHOST, 1., 0, MANE[0], k=1.05); f.flat(np.hypot(X - z[0] - p['look'][0], Y - z[1] - p['look'][1]) < .9, MANE[0])
    if ey < .95: ld = (np.hypot((X - z[0]) / 6., (Y - z[1]) / 5.7) < 1) & (Y < z[1] - 5.2 + 10.4 * (1 - ey)); f.flat(ld, HORSE[3]); f.flat(ld & ~np.roll(ld, -1, 0), HORSE[0])
    f.form(Q((-50, -91, 1), (-44, -97), (-36, -98), (-36, -95), (-42, -93.6)), HORSE, 2, .06)
    # the rider, as far as he goes
    if not p['empty']:
        f.form(S((-6, -72), (8, -73), (16, -67), (22, -60), (30, -54, 1), (20, -54), (15, -47, 1), (7, -50), (0, -58), (-7, -62)), COAT, 6, -.02); f.stroke(S((8, -66), (14, -60), (21, -56)), COAT[1], .8)
        k1, k2 = S((-12, -52))[0], S((-6, -35))[0]; f.form(S((-4, -66), (6, -66), (9, -60), (0, -53), (-8, -47), (-15, -49), (-16, -55), (-11, -61)), BREECH, 5, .02); f.stroke(S((3, -62), (-6, -57), (-13, -52.6)), BREECH[1], .6)
        f.form(S((-16.4, -54), (-7, -52), (-5.6, -46), (-4, -38), (-2, -33.6), (-3, -30.6, 1), (-9, -30.6), (-17, -30, 1), (-17.4, -33), (-11, -36.4), (-13.4, -44)), BOOT, 4, .08); f.stroke(S((-14, -51), (-11.6, -44), (-9, -37)), BOOT[3], .7); f.form(S((-17.4, -55.6), (-6.4, -53), (-7, -49.6), (-16.4, -51.6)), BOOT, 2, .16); f.stroke(S((-12, -29.6), (-5, -29.6)), GOLD[2], .8); f.stroke(S((-3, -34), (1, -33)), GOLD[2], .7)
        m = f.form(S((-5, -103), (-11, -98), (-14, -89), (-12, -79), (-8, -70), (-7, -64), (4, -62), (12, -65), (13, -74), (16, -85), (17, -95), (11, -102)), COAT, 9, .0)
        for v in (-94, -88.6, -83.2, -77.8, -72.4): f.stroke(S((-12.6 + (v + 94) * .10, v + 1), (-5, v + 2), (1.6, v)), GOLD[2], .6, m); z = S((-5, v + 1.8))[0]; f.orb(z[0], z[1], 1.3, 1.3, GOLD, .24)
        f.stroke(S((3.4, -98), (4.4, -84), (2, -67)), COAT[1], .7, m); f.form(S((-9, -71), (3, -69), (12, -71.4), (12, -67.4), (3, -65), (-8, -67)), BOOT, 2, .06); z = S((-3, -68))[0]; f.slab([(z[0] - 2.4, z[1] - 2.4), (z[0] + 2.4, z[1] - 2), (z[0] + 2.4, z[1] + 2.4), (z[0] - 2.4, z[1] + 2)], GOLD, .8)
        # epaulette, collar and, over the collar, two hundred years of bad temper
        f.form(S((-10, -99), (-11, -106, 1), (-3, -103.6), (6, -104), (11, -107.6, 1), (11, -99), (0, -96)), COAT, 3, .10); f.stroke(S((-10.6, -105), (-3, -102.8), (6, -103), (10.6, -106.6)), GOLD[2], .7); z = S((0, -103.6))[0]; q = p['r'] + p['ra']; u = (X - z[0]) * math.cos(q) + (Y - z[1]) * math.sin(q), -(X - z[0]) * math.sin(q) + (Y - z[1]) * math.cos(q); f.flat((u[0] / 6.4) ** 2 + (u[1] / 2.6) ** 2 < 1, LINING[0]); f.flat((u[0] / 5.4) ** 2 + (u[1] / 1.8) ** 2 < 1, LINING[1]); f.flat((u[0] / 1.9) ** 2 + (u[1] / 1.1) ** 2 < 1, BREECH[3])
        f.form(S((-8, -101), (-1, -99), (-2, -92), (-6, -88, 1), (-7.4, -94), (-11, -91, 1), (-10, -97)), BREECH, 3, .10); f.form(S((8, -102), (15, -102), (20, -97), (19, -92), (12, -93), (7, -96)), GOLD, 3, .02); [f.stroke(S((11 + 2.6 * k, -93), (11.6 + 3 * k, -88.6)), GOLD[2 + k % 2], .8, np.ones((H, W), bool)) for k in range(4)]
        w_ = p['wisp']
        if w_ > 0: hot = np.zeros((H, W)); [np.maximum(hot, tongue(z[0] + dx, z[1] + 1, hh * w_, wd, 5 + ca * .4 + 3 * math.sin(tau * (p['t'] * 2 + k * .3)), p['t'] * 2 + k * .33), out=hot) for k, (dx, hh, wd) in enumerate(((-.6, 21, 5.6), (-4.4, 13, 2.6), (4.4, 15, 3.)))]; f.glow(hot * (~f.solid) + hot * f.solid * (Y < z[1] + 1) * .9, GHOST)
    # the pumpkin with his hat on, and the arm that has got used to it
    def pumpkin(o, a, z_=1.16):
        co, si = math.cos(a), math.sin(a); K = lambda *L: [(o[0] + (u * co - v * si) * z_, o[1] + (u * si + v * co) * z_) + tuple(z) for u, v, *z in L]
        for u, rx, lo in ((-7, 5.4, -.02), (7, 5.4, -.14), (-3.4, 6., .04), (3.8, 6., -.05), (0, 5.6, .06)): q = K((u, .4))[0]; f.orb(q[0], q[1], rx * z_, (9.6 - abs(u) * .22) * z_, PUMP, lo - .04, a, line=PUMP[1])
        b = min(1, p['burn']); e1 = K((-8.6, -2.6), (-4.6, -4.8), (-3.4, .4)); e2 = K((.6, -4.8), (5.6, -2.8), (1.4, .4)); mo = K((-9.4, 2), (-6.6, 3.6), (-5, 2.4), (-2.6, 4.2), (-.6, 2.6), (2, 4), (4, 2.2), (6.6, 2), (3.6, 6), (-1.6, 7.4), (-6.6, 6)); g = poly(e1) | poly(e2) | poly(mo); f.flat(grow(g), PUMP[0]); f.glow(np.where(g, (.42 + .42 * b) * (.86 + .2 * noise(X * .5, Y * .5 - p['t'] * 7, 3)) if b > .05 else 0, 0), GHOST)
        f.form(K((-6, -9), (-6, -14.6), (0, -17), (6.4, -15), (7, -9), (0, -7.4)), BOOT, 3, .06); f.form(K((-16, -11.6, 1), (-9, -8), (0, -6.6), (9, -8.6), (15, -14.6, 1), (8, -12), (3, -11), (-1, -12.6, 1), (-5, -10.8), (-10, -12)), BOOT, 3, .10); f.stroke(K((-15, -11.2), (-9, -9), (0, -7.6), (9, -9.6), (14, -13.6)), GOLD[2], .6); q = K((-6, -11))[0]; f.orb(q[0], q[1], 1.6, 1.6, LINING, .2)
    if p['pkon']: pumpkin(S(p['pk'][:2])[0], p['pk'][2] + p['ra'] + p['r'])
    if not p['empty']:
        S0, E, W_ = (12, -95), p['e'], p['w']; f.limb(S(S0, (lerp(S0, E, .5)[0] + 1.4, lerp(S0, E, .5)[1]), E, lerp(E, W_, .5), lerp(E, W_, .8)), (7., 6.4, 5.8, 5.6, 6.), COAT, .08, n=54); f.stroke(S((S0[0] - 3, S0[1] + 4), (E[0] - 3, E[1] - 1)), COAT[4], .6); f.limb(S(lerp(E, W_, .72), lerp(E, W_, .9)), (6.2, 6.8), GOLD, .02, n=12)
        L = math.hypot(W_[0] - E[0], W_[1] - E[1]) or 1; u = ((W_[0] - E[0]) / L, (W_[1] - E[1]) / L); n = (-u[1], u[0]); q = lambda a, b: (W_[0] + u[0] * a + n[0] * b, W_[1] + u[1] * a + n[1] * b)
        for d in (-3., -.9, 1.2, 3.2): f.limb(S(q(1.4, d * .8), q(5.4, d * 1.2), q(8.6, d * (1.2 if not p['hand'] else 1.9))), (2., 1.8, 1.2), BREECH, .06, n=18, line=BREECH[1])
        f.form(S(q(-1.4, -4), q(2.6, -4.4), q(4, 0), q(2.6, 4.4), q(-1.4, 4)), BREECH, 3, .08)
    if p['heap']:                                                  # what is left of a cavalry officer
        hx_, hk = p['heap']; Z = lambda *L: [(CX + p['x'] + hx_ + u, GROUND + v * hk) + tuple(z) for u, v, *z in L]
        f.form(Z((-30, 0), (-26, -8), (-12, -13), (6, -17), (24, -12), (38, -6), (46, -.4, 1), (20, .5), (-10, .5)), LINING, 6, -.08); f.form(Z((-22, 0), (-20, -10), (-8, -19), (6, -22), (18, -15), (28, -9), (36, -8, 1), (30, -2), (12, .5)), COAT, 7, .02); f.stroke(Z((-14, -11), (0, -16), (14, -12)), COAT[0], .8); f.stroke(Z((-8, -4), (6, -9), (22, -6)), COAT[0], .8); f.form(Z((-12, -17), (-10, -24, 1), (0, -21), (9, -24.6, 1), (10, -16), (0, -14)), COAT, 3, .12); f.stroke(Z((-10, -23), (0, -20.4), (8.6, -23.6)), GOLD[2], .7)
        f.form(Z((22, -7), (34, -10), (42, -12), (47, -7), (42, -4), (34, -3), (22, 0)), BOOT, 3, .1); f.form(Z((-36, -2), (-33, -8), (-24, -8), (-20, -2)), BREECH, 2, .0); f.slab(Z((-66, -3), (-62, -1.4), (-36, -.6), (-36, -3.4)), STEEL, .7, .3)
    if p['free']: pumpkin((CX + p['free'][0], min(GROUND - 10.4, GROUND + p['free'][1])), p['free'][2])
    f.p = p; f.S = S; f.R = R; f.pumpkin = pumpkin; return f
def breath(f, x, y, k, i, seed=0): f.smoke([(x - 5 * j - 2, y + 1.5 * j - (i % 3), (3.4 - .5 * j) * k, .9) for j in range(4)], HORSE[2:5], seed=seed)
def idle(i):
    t, b, l, l2, l3 = sway(i); w = {11: .3, 12: .8, 13: 1., 14: .6, 15: .1, 16: .7, 17: 1., 18: .5}.get(i, 0); g = {11: (.6, 0.), 12: (1.7, -.4), 13: (1.8, -.8), 14: (1.8, -.8), 15: (1.4, -.4), 16: (0., 0.)}.get(i, (-1.2, .3 + .5 * l2))          # the rider points at nothing; the horse looks at him, scratches the floor and sighs
    L = (LEGS[0], (-29 - 5 * w, -25 - 7 * w, -30 + 5 * w - (4 if i in (14, 15) else 0), -7 - 9 * w, -.7 * w), LEGS[2], LEGS[3])
    f = figure(t=t, bob=.6 * b, legs=L, neck=.025 * l - .02 * w, head=.05 * l2 + .05 * w, ear=1.6 * (i in (3, 4, 13)), eye={6: .5, 7: .08, 8: .5}.get(i, 1.), look=g, jaw=.32 + .10 * l3, mane=1.2 * l3, tail=(1.8 * l3, .8 * l2), ra=.02 * l, ry=.5 * b, E=(-19 + .4 * l, -100 - .5 * l2), W=(-28 + 1.2 * l2, -113 - 1.2 * l2), bl=-2.86 + .16 * l3, pk=(-16, -82 + .3 * l2, -.06 + .04 * l2), burn=.85 + .15 * math.sin(tau * 3 * t), cape=(1.6 * l3, 1.6 * l2), wisp=1. + .12 * math.sin(tau * 2 * t), e=(12 + .3 * l, -77), w=(-6, -70 + .3 * l2))
    if i in (17, 18, 19): q = f.R((-66, -70)); breath(f, q[0], q[1], (.7, 1., .7)[i - 17], i, 3)
    return f
EXT = ((-44., -36., -62., -26., .9), (-40., -30., -57., -15., .7), (58., -27., 73., -17., -1.), (52., -20., 67., -9., -.8))
GATH = ((-27., -32., -13., -22., -1.), (-22., -26., -6., -16., -1.), (30., -21., 14., -11., .5), (22., -20., 6., -7., .3))
TROT = ((-31., -33., -22., -19., -.7), (-22., -24., -14., -7., -.1), (36., -22., 27., -7., .1), (46., -23., 53., -13., -.7))
AT = steps(BASE, None,
    dict(x=4, bob=1.5, neck=.08, head=.12, ear=-3, jaw=.4, ra=.07, E=(-15, -103), W=(-13, -120), bl=-2.2, pk=(-14, -81, .04), cape=(-2, 0), mane=-1.5, tail=(-2, 0), legs=((-18, -25, -21, -7, 0), (-31, -30, -27, -14, -.5), (45, -22, 40, -7, 0), (34, -21, 28, -7, 0))),
    dict(x=10, bob=2, r=.10, neck=.14, head=.22, ra=.12, E=(-8, -110), W=(3, -125), bl=-1.0, cape=(-4, -2), legs=((-26, -33, -21, -17, -.5), (-36, -39, -36, -23, .1), (46, -20, 40, -7, 0), (35, -19, 28, -7, 0)), wisp=1.2, burn=1.1, mane=-2, tail=(-4, 1)),
    dict(x=14, bob=1, r=.22, neck=.10, head=.28, eye=1.06, jaw=.7, ra=.10, E=(-6, -111), W=(8, -124), bl=-.55, legs=((-33, -47, -27, -32, -.4), (-40, -54, -46, -40, .5), (48, -19, 40, -7, 0), (37, -18, 28, -7, 0)), cape=(-6, -3), mane=-3, tail=(-5, 2)),
    dict(x=-12, bob=-3, r=.02, neck=-.12, head=.02, ra=-.18, E=(-23, -106), W=(-30, -124), bl=-2.1, legs=EXT, cape=(8, 6), mane=5, tail=(9, 8), jaw=.8, wisp=1.4),
    dict(x=-32, bob=2, r=-.05, neck=-.24, head=-.02, ra=-.42, rx=-3, E=(-31, -87), W=(-46, -78), bl=2.86, pk=(-14, -80, .1), legs=((-37, -24, -45, -7, .2), (-30, -26, -36, -9, .1), (52, -22, 56, -7, -.3), (42, -21, 45, -7, -.3)), cape=(12, 9), mane=6, tail=(10, 9), jaw=.9, wisp=1.5),
    dict(x=-33, r=-.05, W=(-44, -72), bl=2.70, cape=(5, 3), mane=0, tail=(3, 2), jaw=.7, bob=3), 
    dict(x=-23, bob=0, r=0., neck=-.08, head=.02, ra=-.15, rx=0, E=(-25, -92), W=(-37, -94), bl=-2.95, pk=(-16, -82, 0.), legs=TROT, cape=(-3, -1), mane=-2, tail=(-3, 0), jaw=.4, wisp=1.1, burn=.9),
    dict(x=-11, neck=0., head=.02, ra=-.04, E=(-21, -98), W=(-32, -107), bl=-2.95, legs=((-22, -24, -18, -7, 0), (-34, -32, -29, -18, -.5), (47, -24, 47, -9, -.4), (32, -21, 24, -7, .1)), cape=(-2, 0), mane=-1, tail=(-2, 0), bob=.5),
    dict(x=-3, ra=0., E=(-19, -100), W=(-28, -112), bl=-2.9, head=0., neck=0., legs=((-19, -25, -20, -7, 0), (-30, -27, -30, -10, -.2), LEGS[2], LEGS[3]), cape=(.6, 0), mane=.4, tail=(.6, 0), jaw=.32, ear=0, eye=1., wisp=1., bob=0))
def sparkle(f, x, y, n, R, k, seed=0, r=None): sparks(f, [(CX + x + R * math.cos(j * 2.4 + seed) * (.4 + .15 * (j % 5)), GROUND + y + R * .8 * math.sin(j * 1.9 + seed) * (.4 + .15 * (j % 4)), k) for j in range(n)], r or GHOST)
def attack(i):
    f = idle(0) if i == 0 else figure(**{**AT[i], 't': i / 10})
    if i == 4: sweep(f, CX - 24, GROUND - 84, 72, 5.6, 4.0, 18, 1., GHOST)
    if i == 5: sweep(f, CX - 42, GROUND - 74, 84, 4.5, 2.7, 30, 1., GHOST); f.glow(blast(CX - 142, GROUND - 48, 23, 1.05, 3, 1.1) * (~f.solid), GHOST); sparkle(f, -142, -46, 9, 34, 1.3); dust(f, CX - 82, GROUND - 1, 7, 20, .9, 2, HORSE[1:4])
    if i == 6: sweep(f, CX - 42, GROUND - 74, 86, 3.4, 2.5, 14, .6, GHOST); sparkle(f, -142, -34, 10, 40, 1.1, 1); dust(f, CX - 82, GROUND - 2, 7, 26, .6, 2, HORSE[1:4])
    return f
REAR = ((-29., -92., -35., -74., .3), (-27., -103., -45., -96., 1.1), (47., -20., 38., -7., 0.), (35., -20., 25., -7., 0.))
PLANT = ((-41., -25., -54., -7., .25), (-35., -25., -47., -7., .25), (40., -20., 27., -7., .2), (28., -20., 15., -7., .2))
HV = steps(BASE, None,
    dict(x=8, bob=1, neck=.06, head=.10, ear=-4, jaw=.5, look=(-1.4, .6), ra=.03, W=(-24, -115), bl=-2.6, legs=((-17, -25, -19, -7, 0), (-26, -31, -20, -18, -.7), (46, -23, 43, -7, 0), (36, -23, 34, -8, 0)), cape=(-2, 0), tail=(-2, 1), wisp=1.1),
    dict(x=19, bob=5, r=-.03, neck=.10, head=.30, jaw=.3, ra=-.05, W=(-30, -108), bl=-3.0, legs=((-24, -23, -30, -7, .1), (-31, -23, -38, -7, .2), (47, -20, 44, -7, 0), (36, -20, 32, -7, 0)), cape=(-3, -1), mane=-2, tail=(-4, 2), wisp=1.3, burn=1.),
    dict(x=26, bob=2, r=.36, neck=-.02, head=.10, jaw=.9, eye=1.06, ra=-.18, E=(-15, -106), W=(-14, -124), bl=-1.7, legs=((-29, -66, -23, -50, -.4), (-32, -76, -40, -62, .4), (49, -19, 40, -7, 0), (37, -18, 28, -7, 0)), cape=(2, 4), mane=2, tail=(3, 6), wisp=1.6),
    dict(x=31, bob=0, r=.60, neck=-.08, head=-.10, jaw=1.15, ra=-.34, E=(-13, -107), W=(-13, -125), bl=-1.5, legs=REAR, cape=(5, 6), mane=4, tail=(7, 8), wisp=2., burn=1.2),
    dict(x=30, r=.63, neck=-.14, head=-.16, W=(-9, -125), bl=-1.25, legs=((-31, -96, -47, -90, 1.2), (-29, -100, -34, -83, .3), (47, -20, 38, -7, 0), (35, -20, 25, -7, 0)), cape=(3, 3), mane=2),
    dict(x=0, y=6, bob=0, r=.02, neck=-.16, head=.04, jaw=.9, ra=-.26, E=(-28, -94), W=(-46, -98), bl=3.05, legs=EXT, cape=(13, 12), mane=8, tail=(14, 14), wisp=1.8),
    dict(x=-36, y=3, r=-.06, neck=-.26, head=.0, ra=-.36, E=(-30, -90), W=(-48, -88), bl=3.0, legs=GATH, cape=(15, 10), mane=9, tail=(16, 12), jaw=1.),
    dict(x=-72, y=4, r=-.02, neck=-.32, head=-.04, ra=-.46, rx=-3, E=(-32, -88), W=(-50, -82), bl=3.0, legs=EXT, cape=(18, 15), mane=10, tail=(17, 15), jaw=1.2, wisp=2.),
    dict(x=-80, y=0, bob=2, r=-.17, neck=-.10, head=.30, eye=1.06, look=(.2, .2), ra=-.72, rx=-10, ry=-5, E=(-28, -90), W=(-46, -96), bl=2.8, pk=(-16, -80, -.2), legs=PLANT, cape=(6, 34), mane=-7, tail=(8, 11), jaw=.9, wisp=1.2),
    dict(x=-78, bob=3, r=-.12, neck=.06, head=.24, look=(1.8, -.8), ra=-.82, rx=-8, ry=-2, W=(-44, -88), bl=2.5, cape=(-6, 12), mane=-2, tail=(-4, 4), jaw=.3, wisp=.8),
    dict(x=-58, bob=0, r=0., neck=.04, head=.08, look=(1.7, -.6), ra=-.30, rx=-3, ry=0, E=(-22, -94), W=(-34, -98), bl=2.95, pk=(-16, -81, 0.), legs=TROT, cape=(-5, 0), mane=1, tail=(-3, 0), jaw=.3, eye=.7, wisp=.9),
    dict(x=-31, neck=.02, head=.02, look=(-1., .3), ra=-.08, rx=0, E=(-20, -99), W=(-30, -108), bl=-2.98, legs=((-22, -24, -18, -7, 0), (-34, -32, -29, -18, -.5), (47, -24, 47, -9, -.4), (32, -21, 24, -7, .1)), cape=(-3, 1), mane=-1.5, tail=(-2, 1), eye=1., bob=.5, wisp=1.),
    dict(x=-10, neck=0., head=0., look=(-1.2, .3), ra=0., E=(-19, -100), W=(-28, -112), bl=-2.84, legs=((-28, -30, -22, -17, -.5), (-27, -24, -25, -7, 0), (42, -22, 36, -7, 0), (38, -23, 37, -9, -.2)), cape=(-1, 0), mane=.8, tail=(1, 0), jaw=.32, ear=0))
def hoofires(f, L, i):                                             # where it has stepped, it burns
    hot = np.zeros((H, W)); [np.maximum(hot, tongue(CX + x, GROUND + 1, h, 3.4 + h * .12, 5, (i * .31 + x * .13) % 1), out=hot) for x, h in L]; f.glow(hot * (~f.solid) * (Y < GROUND + 1), GHOST)
def heavy(i):
    if i == 0: return idle(0)
    f = figure(**{**HV[i], 't': i / 14})
    if i in (1, 2): q = f.R((-68, -66)); breath(f, q[0], q[1], (.8, 1.3)[i - 1], i, i)
    if i in (3, 4, 5): hoofires(f, [(56, 7), (68, 10), (80, 6)][:i - 2], i)
    if i == 6: dust(f, CX + 66, GROUND - 1, 9, 26, 1.2, 2, HORSE[1:4]); hoofires(f, [(70, 14), (84, 18), (100, 10)], i)
    if i == 7: hoofires(f, [(10, 14), (26, 20), (44, 15), (62, 18), (82, 12), (102, 7)], i); dust(f, CX + 14, GROUND - 1, 7, 22, .9, 4, HORSE[1:4])
    if i == 8:
        x = -164; f.glow(blast(CX + x, GROUND - 54, 40, 1.1, 5, 1.25) * (X > 2) * (~f.solid), GHOST); m = tube([(CX + x + 16, GROUND - 126), (CX + x - 24, GROUND - 60), (CX + x + 14, GROUND - 2)], (.5, 4., .5), 60)[0]; f.glow(m * 1. * (X > 2), STEELARC); sparkle(f, x, -56, 14, 60, 1.4, 2, LINING); hoofires(f, [(-20, 12), (-2, 18), (18, 14), (40, 16), (64, 10), (86, 6)], i); dust(f, CX - 122, GROUND - 1, 9, 40, 1.2, 3, HORSE[1:4])
    if i == 9: sparkle(f, -166, -44, 14, 66, 1.3, 3, LINING); f.glow(blast(CX - 172, GROUND - 60, 26, .6, 8, 1.3) * (X > 2) * (~f.solid), GHOST); dust(f, CX - 128, GROUND - 1, 11, 46, 1.4, 5, HORSE[1:4]); hoofires(f, [(-24, 9), (0, 12), (30, 9), (60, 5)], i)
    if i == 10: dust(f, CX - 132, GROUND - 3, 10, 54, .9, 5, HORSE[1:4]); hoofires(f, [(-10, 5), (24, 5)], i)
    return f
CT = steps(BASE, None,
    dict(x=2, bob=1, neck=.06, head=.14, ear=2, look=(-1.8, 0.), jaw=.4, ra=.02, cape=(-1, 0), W=(-26, -112), bl=-2.7),
    dict(x=5, bob=4, neck=.12, head=.24, ra=-.04, legs=((-21, -23, -26, -7, .1), (-28, -23, -34, -7, .1), (46, -21, 41, -7, 0), (35, -20, 29, -7, 0)), eye=1.06, cape=(-2, -2), mane=-2, tail=(-3, 0), W=(-24, -110), bl=-2.5),
    dict(x=9, bob=1, r=.34, neck=.0, head=.12, jaw=.8, ra=-.16, E=(-17, -105), W=(-18, -123), bl=-1.9, legs=((-31, -62, -24, -47, -.4), (-33, -72, -39, -57, .4), (49, -19, 40, -7, 0), (37, -18, 28, -7, 0)), cape=(3, 5), mane=3, tail=(4, 6), wisp=1.4),
    dict(x=12, bob=0, r=.62, neck=-.10, head=-.08, jaw=1.1, ra=-.34, E=(-13, -107), W=(-13, -125), bl=-1.6, legs=REAR, cape=(6, 7), mane=5, tail=(8, 9), wisp=2., burn=1.2),
    dict(r=.70, neck=-.16, head=-.16, W=(-11, -125), bl=-1.45, legs=((-24, -104, -40, -100, 1.2), (-22, -110, -27, -93, .3), (47, -20, 38, -7, 0), (35, -20, 25, -7, 0)), cape=(3, 2), mane=2, tail=(4, 5), ra=-.40),
    dict(r=.68, neck=-.10, head=-.06, legs=((-23, -101, -29, -84, .3), (-20, -110, -38, -106, 1.2), (47, -20, 38, -7, 0), (35, -20, 25, -7, 0)), bl=-1.62, cape=(5, 5), mane=4, jaw=.9),
    dict(r=.70, neck=-.16, head=-.16, legs=((-24, -104, -40, -100, 1.2), (-22, -110, -27, -93, .3), (47, -20, 38, -7, 0), (35, -20, 25, -7, 0)), bl=-1.48, cape=(3, 3), mane=2, jaw=1.15),
    dict(r=.50, neck=-.06, head=.02, ra=-.28, legs=((-29, -81, -30, -64, .1), (-30, -89, -42, -78, .8), (48, -20, 39, -7, 0), (36, -19, 27, -7, 0)), cape=(4, 9), mane=5, tail=(5, 10), wisp=1.5, bl=-1.8, jaw=.7),
    dict(x=5, bob=4, r=-.02, neck=-.02, head=.12, ra=-.08, E=(-19, -100), W=(-27, -112), bl=-2.7, legs=((-24, -23, -30, -7, .1), (-31, -23, -38, -7, .1), (46, -21, 41, -7, 0), (35, -20, 29, -7, 0)), cape=(-3, 8), mane=-3, tail=(-3, 5), jaw=.3, wisp=1.1, burn=1.),
    dict(x=1, bob=1, r=0., neck=.02, head=.04, ra=0., W=(-28, -113), bl=-2.84, legs=LEGS, cape=(-1, 1), mane=-1, tail=(-1, 0), jaw=.32, eye=1., wisp=1., burn=.9, ear=0), None)
def cast(i):
    if i in (0, 11): return idle(0)
    f = figure(**{**CT[i], 't': i / 12}); k = {4: .7, 5: 1., 6: .95, 7: 1., 8: .6}.get(i, 0)
    if k:                                                          # a horseshoe of green fire stands up behind them
        x, y = CX + 22, GROUND - 66; dx, dy = (X - x) / 1.04, Y - y; d = np.hypot(dx, dy); an = np.arctan2(dy, dx); R_ = 66 + 4 * k; n = noise(np.cos(an) * 5 + 9, np.sin(an) * 5 + i * 1.3, 8); wv = np.abs(d - R_ - 7 * (n - .5)); gap = (np.abs(an - math.pi / 2) > .62); wv = wv * (.55 + .7 * noise(X * .2, Y * .2 + i * 1.7, 9)); f.glow(np.where((wv < 10 * k) & gap, (1.08 - wv / 10.5) * (.62 + .45 * n) * k, 0) * (~f.solid) * (Y < GROUND - 1), GHOST)
        for j in range(7): a = math.pi / 2 + .95 + j * (tau - 1.9) / 6; q = np.hypot(dx - R_ * math.cos(a), dy - R_ * math.sin(a)); f.glow(np.where(q < 2.6, 1., 0) * (~f.solid) * k, GHOST)
        hoofires(f, [(36, 8), (52, 11), (66, 8), (20, 7)], i)
    if i == 9: dust(f, CX - 26, GROUND - 1, 9, 30, 1., 3, HORSE[1:4]); hoofires(f, [(-46, 10), (-14, 8)], i)
    return f
HT = steps(BASE,
    dict(x=9, bob=-1, r=.18, neck=.14, head=-.30, ear=-5, jaw=1.2, eye=1.06, look=(-2., -1.), ra=.20, rx=2, E=(-14, -108), W=(-18, -126), bl=-1.6, pk=(-19, -88, -.4), legs=((-32, -42, -34, -26, .2), (-38, -46, -48, -34, .8), (48, -20, 42, -7, 0), (37, -20, 30, -7, 0)), cape=(-8, -4), mane=-6, tail=(-7, 4), wisp=.4, burn=.5),
    dict(x=16, r=.26, neck=.20, head=-.42, jaw=1.3, ra=.32, rx=4, W=(-10, -126), bl=-1.1, pk=(-22, -92, -.6), legs=((-34, -50, -38, -34, .3), (-40, -55, -52, -44, .9), (50, -20, 44, -7, 0), (39, -20, 32, -7, 0)), cape=(-9, -5), mane=-7, tail=(-8, 6), wisp=.3),
    dict(x=15, bob=3, r=.02, neck=.10, head=.10, jaw=.6, look=(1.4, -.6), ra=.14, rx=1, E=(-18, -101), W=(-24, -115), bl=-2.2, pk=(-17, -82, -.1), legs=((-22, -23, -28, -7, .1), (-31, -24, -38, -8, .1), (46, -21, 40, -7, 0), (35, -21, 28, -7, 0)), cape=(4, 2), mane=4, tail=(3, 0), wisp=.9, burn=.7),
    dict(x=10, bob=1, r=0., neck=.03, head=.06, jaw=.4, look=(1., -.4), ra=.03, rx=0, W=(-27, -112), bl=-2.6, legs=((-19, -25, -20, -7, 0), (-32, -31, -28, -16, -.5), (45, -22, 40, -7, 0), (34, -22, 28, -7, 0)), cape=(2, 1), mane=2, tail=(3, 1), wisp=1.1, burn=.9),
    dict(x=5, bob=0, neck=0., head=.02, look=(-1.2, .3), ra=0., W=(-28, -113), bl=-2.95, pk=(-16, -82, -.06), legs=((-22, -29, -20, -14, -.3), LEGS[1], (46, -23, 44, -8, -.1), LEGS[3]), cape=(-1.6, 0), mane=-1, tail=(-1, 0), jaw=.32, wisp=1., ear=0), None)
def hurt(i): return idle(0) if i == 6 else figure(**{**HT[min(i, 4)], 't': i / 7, **(dict(x=1.5, legs=LEGS, bl=-2.8, cape=(.6, 0), mane=.4, tail=(.6, 0)) if i == 5 else {})})
#  he falls off, as his card promised; the pumpkin rolls away, and the horse, which had been wanting to for two centuries, lies down
DOWN1 = ((-34., -14., -22., -6., -1.1), (-28., -20., -36., -7., .1), (48., -16., 40., -6., 0.), (36., -17., 30., -7., 0.))
DOWN2 = ((-38., -5., -22., -5., -1.4), (-46., -6., -30., -5., -1.4), (47., -9., 32., -5., .1), (36., -9., 20., -5., .1))
DT = steps(BASE, dict(HT[0]), dict(HT[1]),
    dict(x=14, bob=0, r=.16, neck=.10, head=.04, jaw=.7, look=(1.8, -.6), ra=.55, rx=9, ry=-2, E=(-14, -108), W=(-20, -124), bl=-1.3, pkon=0, free=(-34, -88, -.9), legs=((-26, -38, -26, -22, -.2), (-34, -42, -42, -29, .6), (47, -21, 41, -7, 0), (36, -21, 29, -7, 0)), cape=(-4, 6), mane=2, tail=(2, 4), wisp=.8, burn=.8),
    dict(x=11, r=.04, neck=.06, head=.04, jaw=.4, look=(2., 0.), ra=1.10, rx=31, ry=6, W=(-14, -126), bl=-.9, free=(-52, -54, -2.4), legs=((-19, -25, -21, -7, 0), (-29, -25, -31, -7, 0), (45, -22, 40, -7, 0), (34, -22, 28, -7, 0)), cape=(-4, 26), mane=-1, wisp=.6, tail=(6, 2)),
    dict(x=9, r=0., neck=.04, head=.0, look=(2., .8), ra=1.52, rx=52, ry=39, W=(-16, -118), bl=-.6, free=(-66, -11, -4.), cape=(-6, 20), wisp=.4, tail=(9, 6)),
    dict(x=8, bob=1, empty=1, heap=(78, 1.1), look=(2., 1.), free=(-79, -17, -5.4), neck=.02, head=.02, jaw=.2, tail=(4, 3), mane=0),
    dict(x=8, bob=4, r=-.02, heap=(78, .85), look=(-1.6, .4), free=(-90, -11, -6.8), neck=-.06, head=.02, jaw=.5, eye=.8, legs=((-22, -23, -28, -7, .1), (-29, -23, -36, -7, .1), (46, -20, 41, -7, 0), (35, -20, 29, -7, 0)), tail=(1, 0), burn=.6),
    dict(x=7, bob=14, r=-.10, heap=(78, .8), free=(-98, -10, -7.9), neck=-.12, head=.04, jaw=.3, eye=.6, legs=DOWN1, tail=(1, -4), burn=.45, mane=1),
    dict(x=6, bob=24, r=-.05, free=(-102, -10, -8.5), neck=-.26, head=-.04, jaw=.35, eye=.45, legs=DOWN2, tail=(3, -8), burn=.3, mane=3),
    dict(x=6, bob=26.5, r=0., free=(-103, -10, -8.6), neck=-.50, head=-.10, jaw=.2, eye=.3, tail=(4, -10), burn=.2, mane=2),
    dict(bob=27, neck=-.68, head=-.14, jaw=.1, eye=.14, burn=.12, mane=1), dict(neck=-.74, head=-.16, eye=.06, burn=.04), dict(burn=0.))
def death(i):
    f = figure(**{**DT[min(i, len(DT) - 1)], 't': i / 17})
    if i in (5, 6, 7): k = i - 5; dust(f, CX + 88, GROUND - 1, 8, (22, 30, 36)[k], (1.1, .8, .4)[k], 3, HORSE[1:4])
    if i in (8, 9, 10): k = i - 8; dust(f, CX + 4, GROUND - 1, 10, (40, 50, 56)[k], (.9, .7, .3)[k], 5, HORSE[1:4])
    if i == 10: breath(f, *f.p.get('nose', (CX - 92, GROUND - 12)), .8, i, 3)
    f.gone = {11: .10, 12: .27, 13: .47, 14: .68, 15: .90, 16: 9}.get(i, 0); return f
CLIPS = dict(idle=(idle, 24), attack=(attack, 10), heavy=(heavy, 14), cast=(cast, 12), hurt=(hurt, 7), death=(death, 17)); STRIKES = dict(attack=[5], heavy=[8]); VOICE, LIGHT, BITS = 'commander', GHOST, HORSE
HEAVY_VOICE = 'minotaur_charge'
