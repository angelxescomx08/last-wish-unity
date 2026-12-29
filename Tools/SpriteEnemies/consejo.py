"""El Consejo de Abajo: three devils, one table and one opinion. The eldest has been asleep since the first session, with his paddle up: it has never made any difference."""
import kit; CANVAS = (464, 226, 276, 200); kit.canvas(*CANVAS)
from kit import *
RED = ramp('2c0716', '6a1022', 'ac2430', 'e04a3c', 'fb9066'); SUIT = ramp('090b1a', '161c3a', '29345e', '465a90', '7f94c4'); GOLD = ramp('38190f', '7e4a17', 'c48b29', 'efc850', 'fff2ac'); LILAC = ramp('28143e', '593a7e', '9268b6', 'c8a0de', 'f2dcfa'); WOOD = ramp('1b0810', '40151d', '712c28', 'a44f38', 'd68c5a'); FELT = ramp('06211f', '0c4337', '16704e', '3aa568', '94dc92')
PAPER = ramp('665870', 'aa9ca0', 'e2d6c2', 'fffaec'); HORN = ramp('1a1626', '4b4456', '8a8290', 'd2cac4'); YES = ramp('0d3c1e', '1f9038', '66dc50', 'c8ff80', 'fbffe6'); EYES = ramp('70260a', 'e67e1a', 'ffd444', 'fffad0'); FUME = ramp('4a4468', '7a749a', 'aeaac6', 'dcdae8')
PALETTE = RED + SUIT + GOLD + LILAC + WOOD + FELT + PAPER + HORN
#  the whole council: x, y (they can get up, table and all). T: the table on its own: across, up, how it is tilted. split: it gives way in the middle. mask: how much of a light the carved face has; slot: its mouth
#  each member: P the president, G the eldest, L the lady: across, up, lean. PH, GH, LH: how the head moves and turns; PJ.. jaws, PE.. eyes, PB brow, look: where the three look
#  PA: elbow, wrist and turn of the gavel (0 upright); PV: elbow and wrist of his other arm, and turn of a paddle in it if he votes; GA, LA: elbow, wrist, turn of their paddles; LC: elbow, wrist and turn of the cigarette holder; GB: the eldest's other hand
BASE = dict(x=0., y=0., T=(0., 0., 0.), split=0., mask=.0, slot=.3, P=(0., 0., 0.), G=(0., 0., 0.), L=(0., 0., 0.), PH=(0., 0., 0.), GH=(0., 0., 0.), LH=(0., 0., 0.), PJ=.12, GJ=0., LJ=0., PE=.8, GE=0., LE=.5, PB=0., look=(-1.2, .4),
            PA=((-39., -64.), (-16., -63.), -1.5), PV=((52., -66.), (35., -60.), None), GA=((-85., -62.), (-90., -76.), -.16), GB=(-47., -57.), LA=((92., -64.), (93., -80.), .20), LC=((50., -64.), (45., -83.), .45), yes=.35, cups=(1, 1, 1), sip=(None, None, None), steam=1., snore=0., puff=0., chairs=((0., 0.), (0., 0.), (0., 0.)), legs=(), fly=(), tie=0., duck=0)


def figure(**kw):
    p = dict(BASE); p.update(kw); f = Fig(); gx, gy = p['x'], p['y']; F = lambda x, y: (CX + x, min(GROUND + .5, GROUND + y))
    who = lambda o: bend(gx + o[0], gy + o[1] - 7, o[2], 1., 1., tall=100., dip=.06); tx, ty, tr = p['T']; tc, ts = math.cos(tr), math.sin(tr)
    def t_(q):
        x, y = q[0], q[1] * .86 + p['split'] * 30 * max(0, 1 - abs(q[0]) / 86) * (max(0, -q[1]) / 60) ** .7; x -= math.copysign(p['split'] * 7 * min(1, abs(q[0]) / 60), q[0]) * (-y / 60); return (CX + gx + tx + x * tc - y * ts, min(GROUND + .5, GROUND - gy - ty - abs(ts) * 86 + x * ts + y * tc)) + tuple(q[2:])
    T = lambda *L: [t_(q) for q in L]; dot = lambda q, r, c: f.flat(np.hypot(X - q[0], Y - q[1]) < r, c)
    def local(o, a, k=1.): c, s = math.cos(a) * k, math.sin(a) * k; return lambda *L: [(o[0] + u * c - v * s, min(GROUND + .6, o[1] + u * s + v * c)) + tuple(z) for u, v, *z in L]

    # ---- what they hold
    def paddle(w, a):                                                  # there is only one side to it
        Z = local(w, a); f.limb(Z((0, 6), (0, -14)), (1.5, 1.5), WOOD, .16, n=16); q = Z((0, -22))[0]; f.orb(q[0], q[1], 11.4, 11.4, FELT, .02); m = f.orb(q[0], q[1], 9.2, 9.2, PAPER, .22)[0]; f.stroke(Z((-5, -22.4), (-1.6, -18.2), (5.4, -27)), FELT[1], 2.1, m, 30)
        if p['yes'] > .05: k = tube(Z((-5, -22.4), (-1.6, -18.2), (5.4, -27)), (1.7, 1.7), 30)[0] & m; f.glow(np.where(k, .34 + .2 * p['yes'], 0), YES); d = np.hypot(X - q[0], Y - q[1]); f.glow(np.where((d < 11.6) & (d > 9.6), (p['yes'] - .75) * 3.2, 0), YES) if p['yes'] > .8 else None
    def gavel(w, a):
        Z = local(w, a, .92); f.limb(Z((0, 12), (.5, 0), (0, -16)), (2.4, 1.9, 1.8), WOOD, .18, n=26); f.form(Z((-15, -30, 1), (-17, -23), (-15, -15, 1), (0, -14.4), (15, -15, 1), (17, -23), (15, -30, 1), (0, -30.6)), WOOD, 8, .20, .06)
        for u in (-9.6, 9.6): f.limb(Z((u, -30.4), (u + (1 if u > 0 else -1), -23), (u, -14.8)), (1.8, 1.8, 1.8), GOLD, .16, n=20)
        f.stroke(Z((-4, -28), (0, -28.4), (5, -28)), WOOD[4], .7); f.orb(*Z((0, 13))[0], 2.6, 2.6, GOLD, .1)
    def bangle(w, a): Z = local(w, a); [f.limb(Z((u, -3.4), (u + .5, 0), (u, 3.4)), (1.1, 1.2, 1.1), GOLD, .12, n=10) for u in (-3.4, -.6)]
    def cup(o, a=0., k=1.):
        Z = local(o, a, k); h = Z((7, -5))[0]; d = np.hypot(X - h[0], Y - h[1]); f.part((d < 3.9 * k) & (d > 2. * k), PAPER, .62); f.form(Z((-5.6, -10, 1), (-5, -2), (-3, 0, 1), (3.4, 0, 1), (5.4, -2), (6, -10, 1)), PAPER, 4, .10); q = Z((0, -10))[0]; f.part((((X - q[0]) / 5.6 / k) ** 2 + ((Y - q[1]) / 1.9) ** 2 < 1), WOOD, .12); f.stroke(Z((-4.6, -5.6), (0, -4.8), (5, -5.6)), RED[2], .8)
    def curl(x, y, k, s):                                              # coffee, or tobacco: neither is good for you
        if k > .03: f.smoke([(x + 2.4 * math.sin(j * 1.1 + s * tau) * (.4 + j * .2), y - j * 4. * k, (1.2 + j * .34) * min(1.2, k + .2), 1.1) for j in range(6)], FUME, seed=3)

    # ---- three chairs, each as high as its own opinion of itself
    for (cx, w, h, lo), (dx, dy) in zip(((-50, 16, 98, -.14), (72, 15, 116, -.14), (6, 27, 128, -.10)), p['chairs']):
        C = lambda *L: [(CX + cx + u * math.cos(dy) - v * math.sin(dy) + dx, min(GROUND + .6, GROUND + v * math.cos(dy) + u * math.sin(dy))) + tuple(z) for u, v, *z in L]
        if abs(gx) > 7 or gy > 3 or p['split'] > .2: [f.limb(C((u, -28), (u * 1.08, 0)), (2.6, 2.), WOOD, lo - .06, n=16) for u in (-w + 2, w - 2)]; f.form(C((-w - 2, -26, 1), (-w - 2, -33), (w + 2, -33), (w + 2, -26, 1)), FELT, 3, lo)
        f.form(C((-w, -30, 1), (-w - 1, -h + 14), (-w * .6, -h + 3), (0, -h - 5), (w * .6, -h + 3), (w + 1, -h + 14), (w, -30, 1)), WOOD, 5, lo + .06); m = f.form(C((-w + 5, -34, 1), (-w + 5, -h + 17), (-w * .5, -h + 9), (0, -h + 3), (w * .5, -h + 9), (w - 5, -h + 17), (w - 5, -34, 1)), FELT, 8, lo - .02)
        for j in range(3):
            for k in range(2 + j % 2): q = C(((k - (.5 if j % 2 == 0 else 1)) * w * .62, -h + 20 + j * 11))[0]; f.flat((np.hypot(X - q[0], Y - q[1]) < 1.2) & m, FELT[0]); f.flat((np.hypot(X - q[0] + .5, Y - q[1] + .6) < .7) & m, GOLD[2])
        for u, v, k in ((-w, -h + 13, 1.), (w, -h + 13, 1.), (0, -h - 6, 1.35)):  # its three little flames of brass
            q = C((u, v))[0]; f.orb(q[0], q[1], 3.2 * k, 2.8 * k, GOLD, lo + .06); f.form([(q[0] - 3 * k, q[1] - 2 * k), (q[0] - 1.6 * k, q[1] - 6 * k), (q[0] + 1.4 * k, q[1] - 11 * k, 1), (q[0] + 2.2 * k, q[1] - 6 * k), (q[0] + 3 * k, q[1] - 2 * k)], GOLD, 2, lo + .10)

    # ---- their legs, that nobody was ever meant to see
    if p['legs']:
        for n, (hx0, a, b) in enumerate(((-56, *p['legs'][0]), (6, *p['legs'][1]), (70, *p['legs'][2]))):
            at = who(p['GPL'[n]]); top = at((hx0, -44))
            for (u, v), sd in ((b, 1), (a, -1)):
                w = (5, 11, 4)[n]; h0 = (top[0] + sd * w, top[1] + 2); e = F(gx + hx0 + u, -v)
                kn = ((h0[0] + e[0]) / 2 - 4, (h0[1] + e[1]) / 2 - 2); r = (GOLD, RED, LILAC)[n]; lo = -.1 if sd > 0 else .06
                f.limb([h0, kn, (e[0], e[1] - 5)], ((4.6, 3.4, 2.4), (9.6, 7.4, 4.4), (4.4, 3.2, 2.2))[n], r, lo, n=26)
                if n == 1: f.limb([h0, ((h0[0] + kn[0]) / 2, (h0[1] + kn[1]) / 2)], (12.4, 11.4), PAPER, lo + .06, n=12); [f.flat(np.hypot(X - h0[0] - c, Y - h0[1] - d) < 1.7, RED[3]) for c, d in ((-6, 2), (2, 6), (6, -1), (-2, -4), (-7, 9), (7, 11))]     # hearts, more or less
                if n == 2: f.form([(e[0] - 8, e[1]), (e[0] - 7, e[1] - 3), (e[0] - 1, e[1] - 7), (e[0] + 3.4, e[1] - 7), (e[0] + 4, e[1], 1), (e[0] + 2.4, e[1], 1), (e[0] + 1.6, e[1] - 3), (e[0] - 2, e[1])], RED, 2, .1)
                else: s = (.8, 1.35)[n]; f.form([(e[0] - 7 * s, e[1], 1), (e[0] - 4.4 * s, e[1] - 6 * s), (e[0] + 3 * s, e[1] - 6.6 * s), (e[0] + 5 * s, e[1], 1)], SUIT, 3, .06); f.stroke([(e[0] - 2.4 * s, e[1]), (e[0] - 1.4 * s, e[1] - 4 * s)], SUIT[0], .7)
        at = who(p['P']); f.form([at(q) for q in ((-22, -50), (-22, -38), (6, -32), (34, -38), (34, -50))], PAPER, 8, .04); at = who(p['G']); f.form([at(q) for q in ((-74, -52), (-75, -36, 1), (-56, -32), (-38, -36, 1), (-39, -52))], FELT, 6, -.05); at = who(p['L']); f.form([at(q) for q in ((56, -52), (57, -36), (58, -28, 1), (70, -31), (83, -27, 1), (82, -38), (84, -52))], RED, 6, -.05)

    # ---- the president
    at = who(p['P']); P = lambda *L: [at(q) for q in L]; hd = about((0, -92), p['PH'][2], p['PH'][:2]); Q = lambda *L: P(*[hd(q) for q in L]); j = p['PJ'] * 9
    def sleeve(s0, e, w, r, wd, lo, cuff=PAPER):
        f.limb([s0, ((s0[0] + e[0]) / 2 + (e[1] - s0[1]) * .08, (s0[1] + e[1]) / 2 - abs(e[0] - s0[0]) * .06), e, ((e[0] + w[0]) / 2, (e[1] + w[1]) / 2 + .6), w], wd, r, lo, lambda q, d: .10 * np.sin(q * 34 + d * 3) * (np.abs(q - .5) < .22), n=46); a = math.atan2(w[1] - e[1], w[0] - e[0]); Z = local(w, a); k = wd[-1]; f.limb(Z((1, -k * .8), (1.6, 0), (1, k * .8)), (2.4, 2.6, 2.4), cuff, lo + .1, n=14); return a
    def fist(w, a, r, k, lo, n=3):
        Z = local(w, a, k); f.form(Z((1, -4.6), (6, -6.2), (11.4, -4), (12, 1.6), (9, 5.4), (2, 4.8)), r, 4, lo + .10); [f.stroke(Z((7.4 - abs(v) * .2, v), (12, v * 1.05)), r[1], .6) for v in np.linspace(-2.6, 3., n)]; f.limb(Z((3, 4), (7, 4.4), (9.4, 1.6)), (2.1, 1.9, 1.5), r, lo + .16, n=12)
    m = f.form(P((-32, -48), (-37, -66), (-34, -80), (-22, -89), (-6, -93), (14, -93), (32, -88), (44, -78), (48, -64), (44, -48), (6, -44)), SUIT, 15, -.10)
    for x0, x1 in ((-30, -31), (-24, -24), (24, 27), (31, 35), (38, 42)): f.stroke(P((x0 * .86 + 1, -90), (x0, -74), (x1, -46)), SUIT[3], .5, m)
    s = f.form(P((-13, -92), (8, -93), (4, -70), (-1, -54), (-9, -70)), PAPER, 6, .02); f.form(P((-13, -94), (-3, -90), (-10, -82), (-16, -87)), PAPER, 2, .12); f.form(P((9, -95), (-1, -90), (5, -82), (12, -87)), PAPER, 2, .04)
    tt = p['tie']; f.form(P((-4.6, -89), (1.4, -89), (.6, -84), (4.6 + tt, -66), (-.6 + tt * 1.4, -58), (-6 + tt, -66), (-3, -84)), GOLD, 3, .02); [f.stroke(P((-6 + tt * .6, y), (4.6 + tt * .6, y - 5)), GOLD[1], .8) for y in (-64, -71, -78)]
    f.form(P((-15, -90), (-22, -86), (-26, -76), (-20, -72), (-22, -69), (-3, -50), (-2, -56), (-10, -72)), SUIT, 4, .06); f.form(P((11, -91), (20, -87), (25, -76), (19, -72), (21, -69), (1, -50), (2, -57), (8, -72)), SUIT, 4, .0)
    f.form(P((26, -73, 1), (29, -79), (32, -74), (35, -80), (38, -73, 1)), RED, 2, .1); q = P((-20, -79))[0]; f.orb(q[0], q[1], 2.4, 2.4, GOLD, .14); dot(q, 1.1, RED[2])
    def first():
        at = who(p['P']); e, w, a = p['PA']; s1, a1, b1 = at((-28, -80)), at(e), at(w); ang = sleeve(s1, a1, b1, SUIT, (10.6, 9.6, 8.4, 7.6, 6.4), -.08); gavel(local(b1, ang)((7.6, 0))[0], a); fist(b1, ang, RED, 1.05, .02)
    hi = p['PA'][1][1] < -84
    if hi: first()
    # horns first, then the ear, the great jaw and the little eyes
    for H_, lo in (([(11, -119), (24, -121), (37, -128), (41, -140), (35, -152)], -.10), ([(-10, -119), (-23, -121), (-35, -128), (-38, -140), (-31, -152)], .06)): f.limb(Q(*H_), (6.6, 6.4, 5., 3.2, .7), HORN, lo, lambda q, d: -.16 * (np.sin(q * 52) > .72), n=56); q = curve(Q(*H_), (.10, .28)); f.limb([tuple(q[0]), tuple(q[1])], (7.4, 7.), GOLD, lo + .06, n=12)
    f.form(Q((15, -112), (22, -117), (33, -118, 1), (27, -109), (17, -104)), RED, 3, -.10); f.form(Q((18, -111), (23, -114), (29, -115.4, 1), (24, -109)), RED, 2, -.34); q = Q((24, -108.6))[0]; f.orb(q[0], q[1] + 2, 2., 2.4, GOLD, .1)
    f.form(Q((-17, -110), (-24, -115), (-31, -114, 1), (-26, -107), (-18, -104)), RED, 3, .02)
    if j > 1.4: f.flat(ring(Q((-22, -97), (4, -97), (10, -92 + j * .5), (0, -88 + j), (-14, -87 + j), (-23, -90 + j))), RED[0]); f.form(Q((-15, -88 + j), (-8, -91 + j * .8), (0, -89 + j)), LILAC, 2, .1)
    jw = f.form(Q((-23, -96 + j * .3), (-25, -90 + j), (-20, -84 + j), (-8, -81 + j), (6, -82 + j), (17, -88 + j * .7), (21, -98), (14, -98), (6, -93 + j), (-8, -90.6 + j), (-19, -92 + j)), RED, 6, .04, .06)
    h = f.form(Q((-15, -118), (-9, -124), (2, -126), (13, -123), (19, -114), (21, -102), (16, -95), (4, -93.6), (-8, -93), (-20, -94.6), (-22, -100), (-18, -107)), RED, 11, .05, .06)
    if j > 1.4: f.teeth(Q((-19, -95))[0], Q((4, -94.4))[0], 6, 3.4, PAPER, .85)
    else: f.stroke(Q((-22, -94.6), (-8, -91.6), (6, -93.6), (15, -98)), RED[0], 1.1)
    for x, y, l, b in ((-19.6, -91 + j, 9, -1.4), (3.4, -91.4 + j, 10, 1.2)): f.form(Q((x - 2.4, y + 1), (x + b - .6, y - l, 1), (x + 2.4, y + .6)), PAPER, 2, .14)
    f.form(Q((-23, -102), (-19, -108), (-12, -110), (-5, -106.6), (-3, -100.4), (-9, -97), (-18, -96.4)), RED, 5, .20); [f.flat(ring(Q((x - 2, -100), (x, -102.6), (x + 2.2, -100.6), (x, -99))), RED[0]) for x in (-17.6, -8.4)]; f.stroke(Q((-20, -106.4), (-14, -108.4)), RED[4], .8)
    f.stroke(Q((-2, -96), (1, -99.6), (0, -104)), RED[1], .7); f.stroke(Q((9, -97), (13, -102), (13, -107)), RED[1], .8)
    b = p['PB'] * 2.4; lk = p['look']
    for ex, w, sl in ((-15.4, 3.5, .42), (.6, 4.7, -.42)): q = Q((ex, -111.6))[0]; f.flat((np.hypot((X - q[0]) / (w + 1.6), (Y - q[1]) / 5.) < 1) & h, RED[1]); f.eye(q[0], q[1], w, 4., EYES, p['PE'], sl * (1 + .4 * p['PB']), RED[0], look=lk, cut=h); f.flat((np.abs(X - q[0] - lk[0]) < 1.1) & (np.abs(Y - q[1] - lk[1] - .4) < 1.4) & (p['PE'] > .35), RED[0])
    f.form(Q((-21, -115.4), (-14, -114 + b * .5), (-7.4, -112 + b), (-2, -114 + b), (8, -118), (11, -115.4 - b * .4), (3, -119.4), (-6, -117.6 + b * .6), (-15, -119)), SUIT, 3, -.02)
    f.form(Q((-9, -122), (-3, -128), (6, -130), (14, -126), (18, -117), (17, -108), (14, -113), (9, -120), (0, -122.6)), SUIT, 5, .0); [f.stroke(Q((a, -122.4), (a + 5, -127 + k), (a + 11, -122 + 2 * k)), SUIT[3 + (k == 1)], .5) for k, a in enumerate((-5, 0, 5))]
    # his other arm, and what he does with it
    e2, w2, v2 = p['PV']; s2, a2, b2 = at((38, -78)), at(e2), at(w2); 
    def second():
        ang = sleeve(s2, a2, b2, SUIT, (10.6, 9.6, 8.4, 7.6, 6.4), -.17)
        if v2 is not None: paddle(local(b2, ang)((8, 0))[0], v2)
        fist(b2, ang, RED, 1.05, -.05)
        if p['sip'][1] is not None: cup(local(b2, ang)((13, 4))[0], p['sip'][1], 1.15)
    lift2 = w2[1] < -74
    if lift2: second()

    # ---- the lady: she came for the coffee
    at = who(p['L']); P = lambda *L: [at(q) for q in L]; hd = about((66, -88), p['LH'][2], p['LH'][:2]); Q = lambda *L: P(*[hd(q) for q in L]); lj = p['LJ'] * 6
    f.form(P((56, -46), (55, -60), (57, -70), (66, -76), (77, -72), (83, -62), (84, -46)), RED, 8, .0); [f.stroke(P((a, -70), (a - 1, -58), (a - 2, -46)), RED[c], .8) for a, c in ((63, 1), (70, 1), (77, 1), (66, 4))]
    q0, q1 = hd((64, -94)), (68, -73); f.limb(P(q1, ((q0[0] + q1[0]) / 2 + 2, (q0[1] + q1[1]) / 2), q0), (5.6, 4., 4.2), LILAC, -.08, n=24)
    for k in range(6): q = P((61.6 + k * 2.6, -76.4 + .5 * abs(k - 2.5) ** 1.5 * -.6 + 2))[0]; f.orb(q[0], q[1], 1.6, 1.6, PAPER, .2)
    fur = lambda q, d: .34 * (noise(X * .42, Y * .42, 5) - .5)
    # hair like a cathedral, and two horns that hold it up
    f.limb(Q((62, -118), (54, -128), (52, -138), (57, -147)), (3.8, 3.2, 2.2, .6), GOLD, .02, lambda q, d: -.18 * (np.sin(q * 44) > .6), n=36); f.form(Q((58, -108), (56, -118), (60, -128), (59, -137), (68, -143), (79, -139), (84, -128), (82, -114), (78, -102), (72, -96), (68, -104)), WOOD, 9, .04)
    for a in (((60, -121), (69, -126), (82, -121)), ((60, -130), (70, -135), (82, -130)), ((61, -113), (70, -117), (81, -112))): f.stroke(Q(*a), WOOD[0], 1.); f.stroke(Q(*[(x, y - 1.8) for x, y in a]), WOOD[4], .6)
    f.limb(Q((74, -119), (76, -131), (84, -140), (82, -150)), (4., 3.4, 2.4, .6), GOLD, .06, lambda q, d: -.18 * (np.sin(q * 44) > .6), n=36)
    if lj > .8: f.form(Q((54, -93), (55, -88 + lj), (61, -86 + lj), (69, -92)), LILAC, 3, -.1)
    h = f.form(Q((55, -113), (63, -115), (72, -111), (75, -103), (72, -95), (64, -89 + lj * .3), (57, -87.6 + lj * .4), (53, -91), (53, -96), (50, -99), (45, -101), (47, -104), (52, -107)), LILAC, 7, .08)
    if lj > .8: f.flat(ring(Q((51.6, -94), (57, -96), (62, -94.6), (59, -90 + lj * .8), (54, -90 + lj * .8))), RED[0])
    f.form(Q((50.6, -94.6), (54, -96.6), (58, -95.6), (62, -95), (57, -92.6 + lj * .2), (53, -92.4)), RED, 2, .22); f.stroke(Q((51.4, -94.4), (57, -94.4)), RED[0], .5); q = Q((66.6, -97))[0]; f.flat(np.hypot(X - q[0], Y - q[1]) < .8, LILAC[0])
    f.stroke(Q((50, -99.4), (52.4, -98.6)), LILAC[1], .7); q = Q((73, -98))[0]; f.orb(q[0], q[1] - 3, 2.4, 3.6, LILAC, .02); f.form([(q[0] - 2, q[1] + 2), (q[0] + 2, q[1] + 2), (q[0] + 2.8 + .8 * p['L'][2] * .1, q[1] + 9), (q[0], q[1] + 11, 1), (q[0] - 2.8, q[1] + 9)], GOLD, 2, .12)
    for ex, w, sd in ((53.6, 3., -1), (63.4, 4.4, 1)):
        q = Q((ex, -105))[0]; z = f.form(Q((ex - w - 1.6, -105.6), (ex - w * .5, -108.6), (ex + w * .6, -109.2), (ex + w + 3.4 * (sd > 0) + 1, -111.6 if sd > 0 else -108, 1), (ex + w + 1, -103.4), (ex, -100.6), (ex - w * .8, -102)), RED, 2, .14); f.flat(np.hypot((X - q[0]) / w, (Y - q[1]) / 3.) < 1, LILAC[0])
        f.eye(q[0], q[1], w, 2.9, EYES, p['LE'], -.12, LILAC[0], look=lk); f.flat((np.abs(X - q[0] - lk[0] * .8) < .9) & (np.abs(Y - q[1] - .4) < 1.2) & (p['LE'] > .3), LILAC[0])
        if p['LE'] < .8: f.flat((np.hypot((X - q[0]) / w, (Y - q[1]) / 3.) < 1) & (Y < q[1] - 2.6 + 4.4 * (.8 - p['LE'])), LILAC[2])
    f.limb(P((55, -63), (62, -71), (72, -73), (84, -66), (88, -55)), (6., 6.4, 6., 6.4, 6.4), PAPER, .04, fur, n=44)
    la, lw, lv = p['LA']; s1, a1, b1 = at((82, -66)), at(la), at(lw); f.limb([s1, a1, b1], (4.4, 3.6, 2.8), LILAC, -.02, n=30); ang = math.atan2(b1[1] - a1[1], b1[0] - a1[0]); Z = local(b1, ang, .74)
    if lv is not None: paddle(Z((6, 0))[0], lv)
    bangle(b1, ang); fist(b1, ang, LILAC, .74, .06, 2)
    if p['sip'][2] is not None: cup(Z((11, 3))[0], p['sip'][2], .9)

    # ---- the eldest: present, which is all that is asked of him
    at = who(p['G']); P = lambda *L: [at(q) for q in L]; hd = about((-52, -76), p['GH'][2], p['GH'][:2]); Q = lambda *L: P(*[hd(q) for q in L]); gj = p['GJ'] * 7
    f.form(P((-74, -46), (-76, -58), (-70, -68), (-58, -73), (-46, -71), (-36, -62), (-35, -46)), FELT, 9, .04); [f.stroke(P(a, b_, c), FELT[0], .9) for a, b_, c in (((-66, -66), (-68, -56), (-69, -47)), ((-44, -68), (-41, -58), (-41, -47)))]; f.stroke(P((-57, -70), (-58, -46)), GOLD[2], 1.2)
    ga, gw, gv = p['GA']; s1, a1, b1 = at((-69, -63)), at(ga), at(gw); ang = math.atan2(b1[1] - a1[1], b1[0] - a1[0]); Z = local(b1, ang, .74)
    if gv is not None: paddle(Z((6, 0))[0], gv)
    f.form([(s1[0] + 3, s1[1] - 5), ((s1[0] + a1[0]) / 2, (s1[1] + a1[1]) / 2 - 5), (a1[0] - 3, a1[1] - 1), (b1[0] - 4.4, b1[1] + 2), (b1[0] + 4.4, b1[1] + 2), (a1[0] + 6, a1[1] + 7), (s1[0] + 4, s1[1] + 7)], FELT, 5, .10); f.limb([(b1[0] - 4, b1[1] + 2), (b1[0] + 4, b1[1] + 2.4)], (1.7, 1.7), GOLD, .1, n=10); fist(b1, ang, GOLD, .74, .06, 2)
    for k in range(7): u = -70 + k * 4.6; q = P((u, -69 - 3.6 * math.sin(math.pi * k / 6)))[0]; f.form([(q[0] - 3.4, q[1] - 4), (q[0] + 3.4, q[1] - 4), (q[0] + 2.8, q[1] + 3.4), (q[0], q[1] + 5), (q[0] - 2.8, q[1] + 3.4)], PAPER, 3, .02 + .10 * (k % 2))
    f.limb(Q((-46, -94), (-41, -104), (-31, -106), (-25, -99), (-29, -92)), (4.4, 4.6, 3.8, 2.8, .8), HORN, -.12, lambda q, d: -.2 * (np.sin(q * 60) > .4), n=46)
    f.form(Q((-44, -88), (-36, -92), (-25, -88), (-22, -82, 1), (-32, -81), (-43, -82)), GOLD, 3, -.06); f.form(Q((-40, -87), (-34, -89), (-26, -85.4), (-33, -83.6)), RED, 2, .1)
    if gj > .6: f.form(Q((-72, -76), (-73, -70 + gj), (-65, -68 + gj), (-52, -74), (-54, -80)), GOLD, 4, -.10); f.flat(ring(Q((-71, -76), (-70, -71 + gj * .8), (-62, -71 + gj * .7), (-55, -77))), RED[0])
    h = f.form(Q((-60, -92), (-52, -97), (-43, -94), (-39, -85), (-43, -77), (-54, -73.4), (-66, -71.4), (-75, -72), (-78, -76), (-75, -81), (-67, -84)), GOLD, 8, .06, .05); f.stroke(Q((-76, -74.6), (-68, -74.8), (-60, -76.4)), GOLD[0], .8); q = Q((-76, -78.6))[0]; f.orb(q[0], q[1], 2.7, 2., WOOD, .02)
    for a in (((-47, -77), (-45, -81), (-46, -85)), ((-64, -82), (-61, -79))): f.stroke(Q(*a), GOLD[1], .7)
    f.limb(Q((-52, -95), (-50, -106), (-40, -112), (-29, -108), (-28, -98), (-34, -94)), (4.8, 5.2, 4.6, 3.8, 2.6, .8), HORN, .10, lambda q, d: -.22 * (np.sin(q * 72) > .4), n=60)
    f.form(Q((-60, -92), (-58, -98), (-50, -101), (-43, -97), (-41, -90), (-46, -93), (-53, -95)), PAPER, 4, .06, .1)
    for ex, w, sd in ((-66, 3.2, -1), (-56.4, 4., 1)):
        q = Q((ex, -84.6 - sd * .6))[0]
        if p['GE'] > .1: f.eye(q[0], q[1], w, 3.4, EYES, p['GE'], 0, GOLD[0], look=lk); f.flat((np.abs(X - q[0] - lk[0]) < 1.6) & (np.abs(Y - q[1]) < .8), GOLD[0])
        else: f.stroke([(q[0] - w * .8, q[1] - .6), (q[0], q[1] + 1.4), (q[0] + w * .8, q[1] - .6)], GOLD[0], .8)
        d = np.hypot(X - q[0], Y - q[1]); f.flat((np.abs(d - w - 1.4) < .7), PAPER[3]); f.stroke(Q((ex - w - .6, -90.6 - 3 * (p['GE'] > .8)), (ex, -92.4 - 3 * (p['GE'] > .8)), (ex + w + .6, -91.4 - 3 * (p['GE'] > .8))), PAPER[2], 1.1)
    if p['snore'] > .1: q = Q((-78, -78))[0]; k = p['snore'] * 6.4; d = np.hypot(X - q[0] + k * .8, Y - q[1] - k * .3); m = d < k; f.part(m & (d > k - 1.3), PAPER, .8); f.flat(m & (d <= k - 1.3), SUIT[3]); f.flat(np.hypot(X - q[0] + k * 1.1, Y - q[1]) < k * .24, PAPER[3])

    # ---- the table: it has the deciding vote
    f.slab(T((-84, -62), (0, -63), (84, -62), (97, -51), (0, -49), (-97, -51)), FELT, .50, 0., -.24); f.stroke(T((-90, -54), (0, -52.4), (90, -54)), FELT[3], .6)
    for u in (-88, 88): f.form(T((u - 10, .5, 1), (u - 9, -5), (u - 5, -9), (u + 6, -9), (u + 9, -4), (u + 9, .5, 1)), GOLD, 4, .02); [f.stroke(T((u + v, .4), (u + v - .6, -4)), GOLD[0], .7) for v in (-5, -.6, 4)]
    bd = f.form(T((-90, -48, 1), (0, -46, 1), (90, -48, 1), (87, -34), (88, -14), (93, -5, 1), (0, -3.6, 1), (-93, -5, 1), (-88, -14), (-87, -34)), WOOD, 6, .02, .05, add=.05 * np.sin(Y * .9 + 3 * noise(X * .05, Y * .2, 9)))
    f.limb(T((-91, -7.4), (0, -6), (91, -7.4)), (3., 3., 3.), WOOD, .12, n=60); f.stroke(T((-91, -10.6), (0, -9.2), (91, -10.6)), GOLD[2], .7, n=70)
    for sd in (-1, 1):                                                   # side panels: pitchforks and thorns, by a carver who was not paid
        m = f.form(T((sd * 33, -12, 1), (sd * 33, -32), (sd * 40, -38), (sd * 57, -40), (sd * 74, -38), (sd * 82, -32), (sd * 82, -12, 1)), WOOD, 3, -.28); O = lambda *L: T(*[(sd * 57 + u, v) for u, v in L])
        f.limb(O((0, -13), (0, -36)), (1.5, 1.2), GOLD, .04, n=18); f.limb(O((-7, -36), (-6.4, -28), (0, -25.6), (6.4, -28), (7, -36)), (.9, 1.3, 1.6, 1.3, .9), GOLD, .04, n=30)
        for g in (-1, 1): f.limb(O((g * 3, -14), (g * 13, -15), (g * 19, -23), (g * 14, -30), (g * 10, -25)), (1.9, 2., 1.8, 1.4, .8), WOOD, .22, n=34)
    # its carved face: the ballots go in at the mouth
    m = f.form(T((-27, -30), (-22, -40), (0, -44), (22, -40), (27, -30), (25, -17), (14, -9), (0, -7), (-14, -9), (-25, -17)), WOOD, 9, .13, .05); mk = p['mask']; sl = p['slot']
    for g in (-1, 1):
        f.form(T((g * 24, -36), (g * 30, -40), (g * 33, -34), (g * 28, -30)), WOOD, 2, .1); q = T((g * 11.4, -29))[0]; f.flat(np.hypot((X - q[0]) / 7, (Y - q[1]) / 4.6) < 1, WOOD[0])
        if mk > .03: f.eye(q[0], q[1], 6., 4.2, YES, min(1, .4 + mk), g * -.34, WOOD[0], look=(-1, 0), k=mk)
        else: f.orb(q[0], q[1] + .4, 4.4, 2.8, WOOD, .06); f.stroke([(q[0] - 4, q[1] + .8), (q[0] + 4, q[1] + .8)], WOOD[0], .5)
        f.form(T((g * 3, -32), (g * 11, -36.6), (g * 21, -36), (g * 23, -32), (g * 12, -33), (g * 4, -28.6)), WOOD, 3, .26); f.limb(T((g * 1, -19.6), (g * 9, -21), (g * 17, -19), (g * 21, -24), (g * 17, -27)), (2.4, 2.8, 2.2, 1.6, .8), GOLD, .08, n=32)
    f.form(T((-3, -33), (3, -33), (5.4, -23), (0, -20), (-5.4, -23)), WOOD, 3, .28); f.flat(ring(T((-13, -17.4), (0, -16.6), (13, -17.4), (10, -13.6 + sl * 4), (0, -12.4 + sl * 5), (-10, -13.6 + sl * 4))), WOOD[0])
    if mk > .03: f.glow(np.where(ring(T((-12, -17), (0, -16.2), (12, -17), (9, -14 + sl * 4), (0, -13 + sl * 5), (-9, -14 + sl * 4))), mk * .8 * (.6 + .5 * noise(X * .3, Y * .3, 5)), 0), YES)
    f.slab(T((-6, -16.4), (2, -16.2), (4, -8.6), (-5, -8)), PAPER, .8, .1); f.stroke(T((-3.4, -11.8), (-1.6, -10), (1.6, -13.6)), FELT[2], .7)
    # the edge, the cloth that hangs from it and its fringe
    f.limb(T((-97, -50), (0, -48), (97, -50)), (3.4, 3.4, 3.4), WOOD, .20, n=70); f.stroke(T((-97, -51.6), (0, -49.6), (97, -51.6)), WOOD[4], .7, n=80)
    for k in range(9):
        u = -84 + k * 21; w = 10.6; y = -48 + 2 * (1 - abs(u) / 97)
        if abs(u) > 90: continue
        f.form(T((u - w, y - 1, 1), (u + w, y - 1, 1), (u + w * .74, y + 5), (u, y + 8), (u - w * .74, y + 5)), FELT, 4, .04); f.limb(T((u - w + 1, y + 2), (u - w * .5, y + 7), (u, y + 8.4), (u + w * .5, y + 7), (u + w - 1, y + 2)), (.9, 1., 1., 1., .9), GOLD, .10, n=26)
    if p['split'] > .1: L = T((3, -62), (-4, -52), (5, -44), (-5, -33), (4, -24), (-4, -14), (1, -4)); z, _, q, _ = tube(L, (1 + 3.4 * p['split'], 1 + 2 * p['split'], .8), 60); f.flat(z & f.solid, WOOD[0]); f.glow(np.where(z, .5 * p['split'] * (.6 + .6 * noise(X * .3, Y * .3, 4)), 0), YES)

    # ---- what is on it
    def sheet(u, v, a, n=2): [f.slab([(q[0], q[1] - 1.4 * k) for q in T(*[(u + c * math.cos(a) + k * .6, v + c * math.sin(a) * .3 + d) for c, d in ((-8, 1.6), (6, 2.4), (9, -1.6), (-5, -2.2))])], PAPER, .62 + .16 * k) for k in range(n)]
    sheet(-22, -55, .3, 3); sheet(56, -55, -.4, 2); f.stroke(T((-26, -59), (-19, -58.6)), PAPER[0], .5)
    for on, (u, v), s in zip(p['cups'], ((-34, -53), (13, -52.4), (74, -53)), (0, .4, .7)):
        if on: q = T((u, v))[0]; cup(q, tr, (1., 1.2, .9)[(0, 1, 2)[int(s * 2.9)]]); curl(q[0], q[1] - 15, .8 * p['steam'], p['puff'] + s)
    # beard of the eldest, over the edge of the table and into the minutes
    def beard():
        at = who(p['G']); Q = lambda *L: [at(q) for q in L]; g0, g1, g2 = (about((-52, -76), p['GH'][2], p['GH'][:2])(q) for q in ((-74, -72 + gj), (-60, -73 + gj), (-66, -66 + gj))); b0 = t_((-70, -50)); f.form([at(g0), at(g1), (at(g1)[0] + 1, (at(g1)[1] + b0[1]) / 2 + 2), (b0[0] + 7, b0[1] - 1), (b0[0] + 3, b0[1] + 10), (b0[0] - 1 + p['tie'], b0[1] + 18, 1), (b0[0] - 4, b0[1] + 6), (at(g0)[0], (at(g0)[1] + b0[1]) / 2)], PAPER, 5, .05, .06)
        for u in (-3, 1.4, 5): f.stroke([(at(g2)[0] + u, at(g2)[1] - 2), (b0[0] + u * .7, b0[1] - 2), (b0[0] - .6 + u * .3, b0[1] + 11)], PAPER[1], .6)
        gb = at(p['GB']); fist((gb[0] + 7, gb[1]), math.pi - .1, GOLD, .74, .0, 2) if p['sip'][0] is None else (f.form([(gb[0] + 5, gb[1] - 8), (gb[0] + 14, gb[1] - 6), (gb[0] + 20, gb[1] + 6), (gb[0] + 10, gb[1] + 7)], FELT, 4, .1), fist((gb[0] + 10, gb[1] - 3), math.pi + .1, GOLD, .74, .1, 2), cup((gb[0] - 1, gb[1] + 1), p['sip'][0], .9))
    if not p['duck']: beard()
    if not lift2: second()
    # the lady's other arm, and her long cigarette
    at = who(p['L']); c1, c2, ca = p['LC']; s1, a1, b1 = at((60, -68)), at(c1), at(c2); f.limb([s1, a1, b1], (4., 3.6, 2.8), LILAC, .06, n=30); ang = math.atan2(b1[1] - a1[1], b1[0] - a1[0]); Z = local(b1, ang, .74); q = Z((8, 0))[0]
    if ca is not None: K = local(q, ca); f.limb(K((6, 3), (-18, -7)), (1.1, .9), SUIT, .0, n=26); f.limb(K((-18, -7), (-23, -9.2)), (1.3, 1.3), PAPER, .2, n=8); z = K((-24.4, -9.8))[0]; f.glow(np.clip(1.2 - np.hypot(X - z[0], Y - z[1]) / 2., 0, 1), EYES); curl(z[0], z[1] - 5, .9, p['puff'])
    bangle(b1, ang); fist(b1, ang, LILAC, .74, .10, 2)
    if not hi: first()
    for x, y, a in p['fly']: Z = local(F(x, y), a); f.slab(Z((-5, -6), (5, -6.6), (5.4, 6), (-4.6, 6.6)), PAPER, .78, .2); f.stroke(Z((-2.4, 0), (-.6, 2.4), (2.8, -2.8)), FELT[2], .8)
    f.p = p; return f


def idle(i):
    t, b, l, l2, l3 = sway(i); tap = {8: .5, 9: 1., 10: .55, 11: 0., 12: .45, 13: .8, 14: .4}.get(i, 0.); sn = .5 - .5 * math.cos(tau * t); gl = max(0, math.sin(tau * (t - .55)))          # he asks for order; nobody was speaking
    return figure(P=(0., .7 * b, -.4 * l), PH=(-.4 * l2, .5 * l, .014 * l2), PA=((-39. - .4 * tap, -64. - 2.4 * tap), (-16. + .6 * tap, -63. - 7 * tap), -1.5 + .22 * tap), PV=((52., -66. - .5 * b), (35., -60.), None), PE={17: .4, 18: .08, 19: .45}.get(i, .8), PJ=.12 + .05 * max(0, l), PB=.3 * tap,
                  G=(0., .5 * l, 0.), GH=(-.6 * sn, 2.4 * sn, -.03 * sn), GA=((-85. - .3 * l, -62. + .4 * l), (-90. - .7 * l2, -76. + 1.2 * l2), -.16 - .07 * l3), snore=.25 + .8 * sn, L=(0., .5 * l2, .5 * l2), LH=(.4 * l3, .4 * l2, .02 * l3 - .03 * gl), LA=((92. + .3 * l2, -64.), (93. + .8 * l2, -80. - .6 * l), .20 + .07 * l2), LC=((50., -64.), (45. - 2 * gl, -83. - 1.6 * gl), .45 + .22 * gl), LE=.5, tie=.6 * l3, steam=.85 + .2 * l, puff=t, mask={20: .25, 21: .5, 22: .25}.get(i, 0.))
UPV = dict(GA=((-86., -72.), (-91., -92.), -.10), LA=((93., -72.), (95., -94.), .12), yes=1.)
AT = steps(BASE, None, dict(PA=((-46., -76.), (-42., -92.), -.35), PH=(2, 1, .06), PJ=.3, PB=.6, look=(-1.4, .6), GE=.35, GH=(0, 1, 0.), snore=0.), dict(UPV, x=5, y=2, T=(0, 0, .03), P=(4, 1, 5.), PA=((-46., -96.), (-38., -116.), .15), PH=(2, 0, .12), PJ=.6, PB=1., PE=1., GE=.8, GH=(1, -2, .08), LE=.8, L=(2, 0, 2.), G=(2, 0, 2.), mask=.4), dict(x=11, y=7, T=(0, 0, .07), P=(6, 3, 9.), PA=((-40., -104.), (-22., -124.), .75), PH=(3, 0, .20), PJ=.8, GH=(2, -3, .14), LH=(2, -1, .10), L=(3, 0, 5.), G=(3, 0, 5.), GA=((-85., -76.), (-88., -98.), .12), LA=((94., -76.), (99., -98.), .36), mask=.7, slot=.8, tie=2.),
    dict(x=-10, y=15, T=(0, 0, -.02), P=(-15, 4, -14.), PA=((-62., -102.), (-78., -108.), -1.05), PH=(-4, 1, -.16), PJ=1., PE=1.1, GH=(0, 8, .0), GE=1., GJ=.6, LH=(-3, 0, -.10), LJ=.5, L=(-4, 0, -8.), G=(-6, -9, -2.), GA=((-84., -58.), (-95., -70.), -.6), LA=((92., -72.), (90., -94.), -.20), mask=1., slot=1., tie=-4., cups=(0, 1, 1), steam=.3), dict(x=-26, y=0, T=(0, 0, -.045), P=(-29, 2, -22.), PA=((-66., -74.), (-92., -44.), -1.95), PH=(-4, 4, -.20), GH=(12, 13, .16), GE=1.2, GJ=1., duck=1, G=(6, -13, 4.), GA=((-80., -46.), (-94., -56.), -1.), L=(-6, -3, -12.), LH=(-4, 2, -.14), LJ=1., LA=((86., -62.), (86., -84.), -.46), steam=0.),
    dict(x=-25, P=(-28, 1, -21.), PA=((-66., -72.), (-92., -41.), -1.95), PJ=.7, mask=.8), dict(x=-17, y=3, T=(0, 0, 0.), P=(-10, 0, -8.), PA=((-58., -74.), (-66., -60.), -1.5), PH=(-2, 2, -.10), PJ=.5, GH=(4, 4, .06), GJ=.3, duck=0, G=(-5, -6, 0.), GA=((-84., -58.), (-92., -72.), -.4), L=(-3, 0, -5.), LH=(-2, 1, -.06), LJ=0., LA=((90., -64.), (91., -82.), 0.), mask=.4, slot=.5, yes=.7, tie=2., steam=.4), dict(x=-8, y=2, P=(-6, 0, -4.), PA=((-46., -70.), (-36., -66.), -1.4), PH=(0, 1, -.03), PJ=.3, PB=.4, PE=.8, GE=.6, GH=(1, 2, 0.), G=(0, 0, 0.), GA=BASE['GA'], L=(-1, 0, -1.), LH=(0, 0, 0.), LE=.6, LA=BASE['LA'], mask=.1, slot=.3, yes=.5, tie=-1.), dict(x=-2, y=0, P=(-1, 0, 0.), PA=((-40., -65.), (-20., -67.), -1.35), PH=(0, 0, 0.), PJ=.15, PB=.1, GE=.2, GH=(0, 1, 0.), LE=.5, mask=0., cups=(1, 1, 1), tie=0., yes=.35), None)
def attack(i):
    if i in (0, 9): return idle(0)
    f = figure(**{**AT[i], 'puff': i / 9})
    if i == 4: sweep(f, CX - 38, GROUND - 74, 82, 5.0, 3.0, 20, 1., YES)
    if i == 5: sweep(f, CX - 46, GROUND - 66, 92, 3.75, 2.6, 15, .7, YES); f.glow(blast(CX - 146, GROUND - 12, 25, 1.1, 3, .8), YES)
    if i in (5, 6, 7): dust(f, CX - 144, GROUND, 9, (14, 22, 27)[i - 5], (1.1, .9, .5)[i - 5], 3, FUME)
    if i in (5, 6): [dust(f, CX + u, GROUND, 4, 12, (1., .6)[i - 5], 2 + u, FUME, .4) for u in (-20, 66)]
    return f
HOME = ((0., 0.), (0., 0.), (0., 0.))
AYE = dict(UPV, PV=((50., -86.), (44., -104.), .10), yes=1.)
RUN = lambda k: (((-8 - 5 * k, 0), (8 + 4 * k, 6 * k)), ((-12 - 8 * k, 4 * k), (14 + 8 * k, 0)), ((-6 - 6 * k, 0), (8 + 5 * k, 5 * k)))
FLY = (((-14, 9), (12, 16)), ((-20, 10), (20, 18)), ((-12, 14), (16, 8)))
HV = steps(BASE, None, dict(PH=(3, 0, .10), look=(2., .2), PB=.6, GE=.4, snore=0., LH=(-1, 0, -.05), LE=.8, PA=((-40., -65.), (-17., -66.), -1.4)), dict(AYE, look=(-1.4, .5), PH=(0, -1, .02), PJ=.4, PB=1., PE=1., GE=.9, GH=(1, -4, .10), LE=.9, LH=(0, -2, .03), mask=.5, slot=.6, P=(0, 2, 0.), L=(0, 3, 0.), G=(0, 3, 0.)), dict(PV=((52., -90.), (47., -110.), .06), GA=((-86., -75.), (-90., -97.), -.02), LA=((93., -76.), (95., -100.), .04), PJ=.9, GJ=.7, LJ=.8, GH=(1, -6, .16), LH=(1, -3, .08), PH=(1, -3, .06), P=(0, 4, 0.), L=(0, 5, 0.), G=(0, 5, 0.), mask=1., slot=1.),
    dict(PV=((52., -64.), (44., -56.), None), GA=((-84., -58.), (-86., -56.), None), LA=((92., -60.), (90., -58.), None), PJ=.2, GJ=0., LJ=0., PB=1.4, P=(2, -8, 2.), L=(2, -8, 2.), G=(2, -8, 2.), PH=(0, 5, .06), GH=(0, 3, 0.), LH=(0, 4, 0.), yes=.8, mask=.9, x=4, steam=.4), dict(x=9, y=17, T=(0, 2, .06), P=(2, 0, 4.), G=(2, 0, 4.), L=(2, 0, 4.), PH=(1, 0, .08), PJ=.7, GJ=.4, LJ=.4, legs=RUN(.3), slot=.7, tie=1., cups=(1, 0, 1)), dict(x=20, y=20, T=(0, 3, .10), P=(6, -1, 8.), G=(-2, -4, 6.), L=(4, -2, 8.), PH=(2, 1, .14), GH=(2, 1, .10), LH=(2, 1, .10), legs=RUN(1.), tie=-2., steam=0.), dict(x=-8, y=42, T=(-2, 4, .10), P=(0, 2, -4.), G=(-14, -2, -6.), L=(-6, 2, -8.), PH=(-2, -2, -.06), PJ=1., GJ=1., LJ=1., GE=1.2, LE=1., PE=1.1, GH=(0, -3, .02), LH=(-1, -2, -.04), legs=FLY, slot=1., mask=1.2, tie=5., cups=(0, 0, 0)), dict(x=-50, y=40, T=(-3, 3, -.09), P=(0, 2, -10.), G=(-14, 0, -8.), L=(-6, 3, -15.), PH=(-3, 0, -.14), GH=(-1, -2, -.06), LH=(-2, -1, -.12), legs=(((-10, 14), (18, 22)), ((-14, 14), (30, 24)), ((-6, 16), (24, 26)))),
    dict(x=-78, y=0, T=(0, 0, -.03), P=(0, -9, -8.), G=(-14, -13, -8.), L=(-7, -9, -13.), PH=(-3, 6, -.10), GH=(1, 5, .04), LH=(-2, 5, -.08), PB=1.6, legs=(), mask=1.2, tie=-3., fly=((-150, -70, .4), (-118, -112, 1.2), (-52, -140, 2.2), (4, -128, .3), (-172, -44, 2.6))), dict(x=-78, P=(0, -7, -7.), PJ=.8, mask=1., T=(0, 0, 0.), fly=((-160, -52, .8), (-126, -94, 1.8), (-50, -124, 2.7), (12, -112, .9), (-184, -18, 3.))), dict(x=-70, P=(0, -2, -3.), G=(-7, -5, -3.), L=(-3, -2, -5.), PJ=.4, GJ=.3, LJ=.1, PH=(0, 2, -.04), GH=(0, 3, 0.), LH=(0, 1, 0.), mask=.6, slot=.5, PB=.8, GE=.8, LE=.7, fly=((-168, -26, 1.3), (-130, -60, 2.4), (-46, -96, 3.1), (18, -80, 1.6), (-186, -2, 3.1)), tie=0.), dict(x=-46, y=14, T=(0, 2, .05), P=(2, 0, 3.), G=(1, 0, 2.), L=(1, 0, 3.), PH=(0, 0, .02), legs=RUN(.8), GE=.6, PJ=.2, GJ=0., LJ=0., fly=((-168, -2, 0.), (-134, -26, 3.), (-42, -60, 3.6), (22, -40, 2.4))), dict(x=-20, y=10, T=(0, 1, .02), P=(1, 0, 1.), G=(0, 0, 1.), L=(0, 0, 1.), legs=RUN(-.3), GE=.4, LE=.5, PB=.3, mask=.2, slot=.3, fly=((-136, -2, 0.), (-38, -22, 4.), (24, -4, 3.))), None)
def heavy(i):                                                   # carried unanimously: so is the table
    if i in (0, 14): return idle(0)
    f = figure(**{**HV[i], 'puff': i / 9}); a = (CX - 150, GROUND)
    if i == 8: f.glow(np.where(~f.solid, .75 * np.clip(1 - np.abs(Y - (GROUND - 66 + .55 * (X - CX + 60))) / 34, 0, 1) * (X > CX - 30) * (X < CX + 120) * (noise(X * .05 + Y * .02, Y * .30 - X * .15, 4) > .58) * (1 - np.clip((X - CX) / 120, 0, 1)), 0), YES)
    if 9 <= i <= 12: k = i - 9; f.glow(np.where(f.solid, 0, np.maximum(blast(a[0] - 40, a[1] - 14, (44, 46, 36, 20)[k], (1.2, .9, .6, .4)[k], 5 + k, .95), blast(a[0] + 60, a[1], (96, 108, 90, 40)[k], (.7, .5, .3, .1)[k], 9, .16))), YES); [dust(f, CX + u, GROUND, 5, (15, 20, 23, 25)[k], (1.3, 1.15, .7, .3)[k], 3 + n, FUME, .6) for n, u in enumerate((-176, -130, -30, 20))]
    return f
SIP = dict(cups=(0, 0, 0), snore=0.)
CT = steps(BASE, None, dict(PA=((-39., -64.), (-15., -64.), -1.45), GE=.3, snore=0., GH=(1, 2, .04), PH=(1, 2, -.04), look=(1., 1.4), PV=((50., -66.), (24., -62.), None), LA=((92., -62.), (84., -62.), None), LE=.7, LH=(1, 1, .05)), dict(SIP, sip=(0., 0., 0.), GB=(-62., -66.), PV=((50., -70.), (26., -76.), None), LA=((93., -64.), (88., -80.), None), look=(0., .8), GE=.6, LE=.8, PB=-.3), dict(sip=(-.05, -.08, -.05), GB=(-76., -84.), PV=((54., -78.), (46., -94.), None), LA=((94., -72.), (98., -92.), None), GH=(2, -1, .10), PH=(1, -1, .05), LH=(1, -1, .05), look=(-.4, -.6), PJ=.4, P=(0, 2, 0.), G=(0, 3, 0.), L=(0, 3, 0.), GE=.9, mask=.4), dict(sip=(-.15, -.3, -.2), GB=(-80., -80.), PV=((48., -72.), (22., -74.), None), LA=((94., -70.), (88., -82.), None), mask=.8, slot=.7, look=(-1., .2)),
    dict(sip=(.75, .95, .8), GB=(-87., -76.), PV=((40., -74.), (-5., -84.), None), LA=((90., -68.), (62., -87.), None), PH=(2, -1, .20), GH=(2, -2, .26), LH=(2, -1, .22), PE=.04, GE=.0, LE=.3, PJ=.5, GJ=.5, LJ=.5, mask=1., slot=1.), dict(sip=(.95, 1.15, 1.), PH=(3, -2, .28), GH=(3, -3, .34), LH=(3, -2, .30), P=(0, 3, 2.), G=(0, 4, 2.), L=(0, 4, 2.)), dict(sip=(1.05, 1.25, 1.1), PH=(3, -2, .30), mask=1.1), dict(sip=(.1, .0, .1), GB=(-76., -76.), PV=((50., -74.), (22., -80.), None), LA=((93., -66.), (86., -82.), None), PH=(0, 0, 0.), GH=(0, 0, .02), LH=(0, 0, 0.), PE=.3, GE=.3, LE=.35, PJ=.9, GJ=.7, LJ=.7, P=(0, 0, 0.), G=(0, 0, 0.), L=(0, 0, 0.), mask=.7, slot=.8), dict(sip=(0., 0., 0.), GB=(-60., -64.), PV=((50., -68.), (24., -68.), None), LA=((93., -62.), (87., -70.), None), PJ=.3, GJ=.2, LJ=.1, PE=.6, GE=.2, LE=.4, mask=.3, slot=.5), dict(BASE, PV=((51., -66.), (30., -60.), None), LA=((92., -63.), (92., -72.), None), GE=0., GH=(0, 1, 0.)), None)
def cast(i):                                                    # adjourned: coffee is the only thing they have ever approved in a hurry
    if i in (0, 11): return idle(0)
    f = figure(**{**CT[i], 'puff': i / 9, 'steam': 1.}); k = {3: .4, 4: .8, 5: 1., 6: 1.1, 7: 1., 8: .7, 9: .35}.get(i, 0)
    if k:
        z = np.zeros((H, W))
        for n in range(5): x = CX - 74 + n * 38; w = 11 + 3 * (n % 2); h = (GROUND - 40 - Y) / (62 + 62 * k); d = np.abs(X - x - 7 * np.sin(Y * .055 + n * 1.7 + i * .7)) / w; z = np.maximum(z, np.where((h > 0) & (h < 1), np.clip(1 - d, 0, 1) * (1 - h) * k * (.62 + .5 * noise(X * .16, Y * .10 + i * .8, n)), 0))
        f.glow(np.where(f.solid | f.air, 0, z * 1.15), YES)
        for n in range(7): u = (n * .37 + i * .13) % 1; x, y = CX - 92 + n * 31 + 4 * math.sin(i + n), GROUND - 66 - 96 * u; q = (1.15 - .5 * u) * min(1, k + .1); f.glow(np.where(tube([(x - 4.4 * q, y), (x - 1.4 * q, y + 3.6 * q), (x + 5 * q, y - 4.6 * q)], (1.3 * q, 1.3 * q), 20)[0] & ~f.solid, .42 + .22 * min(1, k), 0), YES)
    return f
HT = steps(BASE, dict(x=8, y=3, T=(0, 0, .07), P=(5, 2, 9.), PH=(4, -2, .22), PJ=1., PE=.2, PB=-1., PA=((-46., -80.), (-36., -96.), .5), PV=((58., -80.), (66., -92.), None), G=(4, 3, 8.), GH=(4, -4, .30), GE=1.2, GJ=1., GA=((-84., -72.), (-84., -92.), .5), GB=(-40., -70.), L=(5, 3, 8.), LH=(4, -2, .22), LE=1.2, LJ=1., LA=((96., -72.), (103., -90.), .7), LC=((52., -70.), (44., -92.), 1.), snore=0., steam=0., mask=.6, slot=1., tie=4., cups=(0, 1, 0), fly=((-58, -106, .6), (30, -146, 1.4))), dict(x=15, y=1, T=(0, 0, .10), P=(7, 0, 14.), PH=(6, 0, .32), PJ=1.2, PE=.1, G=(6, 1, 12.), GH=(6, -5, .42), L=(7, 1, 12.), LH=(6, -1, .32), LJ=1.2, PA=((-40., -88.), (-24., -108.), .9), tie=6., fly=((-74, -120, 1.2), (34, -158, 2.2), (90, -130, .5))), dict(x=13, y=0, T=(0, 0, .04), P=(4, -2, 7.), PH=(3, 2, .16), PJ=.7, PE=.5, G=(3, -2, 5.), GH=(3, 0, .20), GJ=.6, L=(4, -2, 5.), LH=(3, 1, .14), LJ=.6, PA=((-44., -78.), (-36., -84.), .1), PV=((56., -70.), (50., -66.), None), GA=((-85., -66.), (-88., -84.), .1), LA=((93., -66.), (97., -84.), .4), LC=BASE['LC'], tie=-3., mask=.3, fly=((-86, -90, 2.), (40, -128, 3.), (96, -100, 1.2))), dict(x=8, T=(0, 0, 0.), P=(0, -1, 0.), PH=(0, 2, .02), PJ=.4, PE=.9, PB=1.2, G=(0, 0, 0.), GH=(1, 2, .05), GJ=.2, GE=.8, L=(0, 0, 0.), LH=(0, 1, 0.), LJ=.2, LE=.9, PA=((-40., -68.), (-22., -72.), -1.1), PV=BASE['PV'], GA=BASE['GA'], GB=BASE['GB'], LA=BASE['LA'], tie=-1., slot=.5, mask=0., cups=(1, 1, 1), fly=((-92, -40, 2.7), (42, -80, 3.6), (98, -56, 2.))), dict(x=4, PJ=.2, PB=.8, PE=.8, GE=.4, GH=(0, 2, 0.), LE=.6, LJ=0., PA=BASE['PA'], tie=0., slot=.3, steam=.4, fly=((-94, -3, 3.1), (100, -14, 3.))), dict(x=1, PB=.3, GE=.12, GH=(0, 1, 0.), LE=.5, LH=(0, 0, 0.), GJ=0., steam=.8, fly=()), None)
def hurt(i): return idle(0) if i == 6 else figure(**{**HT[i], 'puff': i / 9})
#  the motion to dissolve: carried, like all the others
LAST = dict(PV=((50., -86.), (45., -104.), .06), GA=((-86., -74.), (-90., -94.), -.05), LA=((93., -74.), (95., -96.), .08), yes=1.)
DT = steps(BASE, dict(HT[0]), dict(HT[1]), dict(new=1, x=6, PH=(3, 0, .12), look=(2., .6), PB=-1.2, PE=1., PJ=.3, GE=.8, GH=(2, -2, .10), GJ=.3, snore=0., LE=1., LH=(-1, 0, -.06), mask=.5, slot=.6, steam=.4, cups=(1, 1, 0), PA=((-40., -66.), (-18., -68.), -1.3)), dict(LAST, x=5, look=(-1., -.8), PH=(1, 1, .03), PB=-1.4, GH=(1, -1, .06), LH=(0, 0, 0.), LE=.8, mask=.8, slot=1., split=.04), dict(LAST, PA=((-44., -76.), (-28., -82.), -.9), PH=(1, 2, 0.), split=.10, mask=1.), dict(PA=((-39., -58.), (-16., -54.), -1.6), split=.34, P=(0, -9, 0.), G=(2, -5, 5.), L=(-2, -5, -5.), PJ=.8, GJ=.7, LJ=.8, PE=1.1, GE=1.1, LE=1.1, chairs=((-3., -.04), (3., .04), (0., 0.)), cups=(1, 0, 0), mask=1.2), dict(split=.66, P=(0, -22, -2.), G=(5, -13, 14.), L=(-5, -13, -14.), PH=(0, 3, -.08), GH=(2, 2, .14), LH=(-2, 2, -.14), chairs=((-7., -.12), (7., .12), (0., .02)), PA=((-39., -56.), (-18., -44.), -1.8), PV=((48., -82.), (43., -100.), -.02), cups=(0, 0, 0)), dict(split=.92, P=(-1, -36, -4.), G=(9, -20, 22.), L=(-9, -20, -22.), PH=(-1, 6, -.20), GH=(3, 6, .26), LH=(-3, 5, -.24), PE=.5, GE=.5, LE=.5, chairs=((-12., -.24), (12., .24), (0., .05)), PV=((46., -78.), (42., -96.), .10), GA=((-84., -72.), (-86., -92.), -.35), LA=((92., -72.), (91., -94.), .35), mask=.7, yes=.9), dict(split=1., P=(-1, -44, -5.), G=(11, -24, 26.), L=(-11, -24, -26.), PH=(-1, 8, -.26), PE=.15, GE=0., LE=.12, PJ=.4, GJ=.2, LJ=.2, chairs=((-14., -.30), (14., .30), (0., .06)), mask=.35, yes=.8), dict(split=1.04, P=(-1, -46, -5.), PE=.05, LE=.05, PJ=.25, GJ=.1, LJ=.1, mask=.12, slot=.6, yes=.7), dict(mask=0., yes=.5, slot=.5))
def death(i):
    f = figure(**{**DT[min(i, 10)], 'puff': i / 9, 'yes': DT[min(i, 10)]['yes'] * (1 if i < 11 else .6)}); f.gone = {11: .10, 12: .27, 13: .47, 14: .68, 15: .90, 16: 9}.get(i, 0)
    if i in (5, 6, 7, 8, 9): [dust(f, CX + u, GROUND, 5, (10, 15, 18, 20, 21)[i - 5], (.7, 1.1, 1.1, .7, .3)[i - 5], 4 + n, FUME, .5) for n, u in enumerate((-96, -64, -20, 20, 64, 96))]
    return f
CLIPS = dict(idle=(idle, 24), attack=(attack, 10), heavy=(heavy, 15), cast=(cast, 12), hurt=(hurt, 7), death=(death, 17)); STRIKES = dict(attack=[5], heavy=[9])
VOICE, LIGHT, BITS, HEAVY_VOICE = 'commander', YES, RED, 'taxdemon_heavy'
