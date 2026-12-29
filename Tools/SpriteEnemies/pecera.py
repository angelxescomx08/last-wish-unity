"""Pez en Traje: thirty years in the company and still nobody has asked him about the bowl. The gloves are so that the suit does not leak."""
import kit; CANVAS = (328, 164, 196, 142); kit.canvas(*CANVAS)
from kit import *
SUIT = ramp('12111c', '29283a', '46465e', '6c6e88', '9c9fb6'); WATER = ramp('0a2c48', '10587c', '1c8cac', '4cc4cc', 'a6f0e2'); GLASS = ramp('1a2440', '34486c', '7ea4bc', 'e4fbf6'); KOI = ramp('7c6a86', 'c4b4c0', 'f2e6de', 'fffdf6'); SPOT = ramp('7a1424', 'd43424', 'ff7a3c'); RUBBER = ramp('6a3c10', 'c4861c', 'f6c832', 'fff29a'); HIDE = ramp('24101a', '552a24', '8a4c2c', 'c07c40', 'e8b070'); INKY = ramp('0c0a16', '2c2440'); LINEN = ramp('8c88a4', 'd4d0dc', 'faf6f0'); WEED = ramp('1a5a40', '46a04c')
FRESH = ramp('1464a0', '2cb4e0', '8cf0f4', 'e4fffa', 'ffffff')
PALETTE = SUIT + WATER + GLASS + KOI + SPOT + RUBBER + HIDE + INKY + LINEN + WEED
#  x, y, lean, sq: the suit; bowl: how much it moves and tips on the collar; lv: how full (1 to the neck), tide: how much the water leans; fish: where he swims from the middle of the bowl, his turn, his tail; near, far: elbow and glove; case: turn of the briefcase (None: it is on the floor at `down`); can: turn of the fish food (None: put away); f1, f2: the boots, and how high; crack: how broken
BASE = dict(x=0., y=0., lean=0., sq=1., wide=1., bowl=(0., 0., 0.), lv=.88, tide=0., fish=(1., 1.4, 0.), tail=0., gill=0., lid=.34, brow=.4, look=(-.8, .3), lip=0., flat=0., near=((20., -37.), (18., -27.)), far=((-22., -36.), (-27., -47.)), case=0., down=None, can=0., flakes=(), f1=(8., 0., 0.), f2=(-8., 0., 0.), tie=0., crack=0., drops=(), bub=0., head=1, puddle=0., over=0, out=None, heap=0, shards=(), big=1., pour=None, cloud=0., rain=0.)
def figure(**kw):
    p = dict(BASE); p.update(kw); f = Fig(); at = bend(p['x'], p['y'], p['lean'], p['sq'], p['wide'], 90); P = lambda *L: [at(q) for q in L]
    if p['puddle']: q = p['puddle']; g = ((X - CX - p['x'] - 2) / (46 * q)) ** 2 + ((Y - GROUND - .4) / (3.2 * min(1, q * 1.4))) ** 2 < 1; f.ink(g & (Y < GROUND + 1), WATER, .62 + .3 * noise(X * .2, Y * .9, 4) - .2, .6)
    def glove(q, a, lo, fist=True):
        x, y = q; c, s = math.cos(a), math.sin(a); K = lambda *L: [(x + u * c - v * s, min(GROUND + .6, y + u * s + v * c)) + tuple(z) for u, v, *z in L]
        f.form(K((-3, -3.6), (2, -4.4), (6.4, -3.6), (7.4, 0), (6, 3.6), (1.4, 4.2), (-3, 3.4)), RUBBER, 3, .10 + lo, line=RUBBER[0])
        for v in (-2, 0, 2): f.stroke(K((3, v), (7, v * .9)), RUBBER[0], .5)
        f.form(K((0, -4), (3.4, -7.4), (5.6, -6), (3.4, -2.6)), RUBBER, 2, .18 + lo, line=RUBBER[0]); f.form(K((-6, -4.4), (-2.6, -4.6), (-2.6, 4.6), (-6, 4.4)), RUBBER, 2, .24 + lo, line=RUBBER[0])
    def sleeve(L, sh, lo):
        a, e, w = P(sh)[0], *P(*L); r = math.atan2(w[1] - e[1], w[0] - e[0]); n = (math.cos(r), math.sin(r)); w1 = (w[0] - n[0] * 5, w[1] - n[1] * 5); q = lambda u, v, k: (u[0] + (v[0] - u[0]) * k, u[1] + (v[1] - u[1]) * k)
        f.limb([w1, (w1[0] - n[0] * 2, w1[1] - n[1] * 2)], (4.6, 4.6), LINEN, .1 + lo, n=8)
        W5 = [a, q(a, e, .5), e, q(e, w1, .5), q(e, w1, .86)]; m = f.limb(W5, (6.4, 6., 5.6, 5.2, 5.6), SUIT, lo, n=44)[0]; f.stroke([(z[0] + 1.6, z[1] - 1) for z in W5[:4]], SUIT[4 if lo > -.05 else 3], .45, m); f.stroke([q(a, e, .8), (e[0] + n[0] * 1.4, e[1] + n[1] * 1.4 + 1)], SUIT[0], .6, m); return r
    def leg(ft, x0, lo):
        fx, fy, fa = ft; h = P((x0, -25))[0]; k = P(((x0 + fx) / 2 - 1.5 + fy * .16, -14 + fy * .7))[0]; b = (CX + p['x'] + fx, GROUND + min(0, fy)); m = f.limb([h, k, (b[0], b[1] - 7)], (8.4, 7., 6.6), SUIT, lo, n=30)[0]; f.stroke([(h[0] - 1, h[1]), (k[0] - 1.4, k[1]), (b[0] - 1, b[1] - 7)], SUIT[0], .5, m); f.stroke([(h[0] + 3, h[1]), (k[0] + 2.6, k[1]), (b[0] + 2.8, b[1] - 7)], SUIT[4 if lo > -.05 else 3], .45, m)
        A = about((0, 0), fa, b); K = lambda *L: [(z[0], min(GROUND + .6, z[1])) + tuple(z[2:]) for z in (A(q) for q in L)]
        f.form(K((-5.4, -9.4), (5.6, -9.4), (5.8, -3), (5.4, 0, 1), (-11, 0, 1), (-12, -3), (-9, -5.6), (-5.6, -6)), RUBBER, 4, .06 + lo, line=INKY[0]); f.stroke(K((-11.4, -1), (5.4, -1)), RUBBER[1], .7); f.stroke(K((-8.6, -4.4), (-5.4, -4.8)), RUBBER[3], .5); f.stroke(K((-5.4, -8), (5.6, -8)), RUBBER[1], .5)
    def briefcase(q, a):
        c, s = math.cos(a), math.sin(a); K = lambda *L: [(q[0] + u * c - v * s, min(GROUND + .6, q[1] + u * s + v * c)) + tuple(z) for u, v, *z in L]
        f.limb(K((-5, 5), (-4.6, 0), (4.6, 0), (5, 5)), (1.4, 1.5, 1.5, 1.4), HIDE, -.1, n=26); f.form(K((-13, 5.4, 1), (13, 5.4, 1), (14.4, 20.4, 1), (-14.4, 20.4, 1)), HIDE, 4, .10, .16); f.stroke(K((-13.4, 10.6), (13.4, 10.6)), HIDE[0], .7); f.stroke(K((-12.4, 6.6), (12.4, 6.6)), HIDE[4], .5)
        for u in (-8, 8): f.form(K((u - 2, 9.4), (u + 2, 9.4), (u + 2, 13.4), (u - 2, 13.4)), RUBBER, 2, .1, line=HIDE[0])
        for u in (-1, 1): f.form(K((u * 14, 20.2, 1), (u * 9.4, 20.2, 1), (u * 13.8, 15.4, 1)), RUBBER, 2, .06, line=HIDE[0])
        f.stroke(K((-5, 16.4), (5.4, 16.4)), HIDE[4], .5); [f.stroke(K((u, 14.4), (u + .4, 18.4)), HIDE[4], .45) for u in (-2, .6, 3)]; f.stroke(K((5.4, 14.6), (5.4, 18.2)), HIDE[4], .6)            # the seal of the firm: a clean fishbone
    if p['down']: briefcase((CX + p['down'][0], GROUND + p['down'][1]), p['down'][2])
    if not p['heap']:
        leg(p['f2'], -6, -.16); leg(p['f1'], 6, .0)
        # far arm, and the pot of flakes he has instead of coffee
        r = sleeve(p['far'], (-12, -43), -.14); g = P(p['far'][1])[0]
        if p['can'] is not None:
            a = p['can']; c, s = math.cos(a), math.sin(a); K = lambda *L: [(g[0] - 2 + u * c - (v - 5) * s, g[1] + u * s + (v - 5) * c) + tuple(z) for u, v, *z in L]; f.form(K((-4.4, -8, 1), (4.4, -8, 1), (4.4, 5, 1), (-4.4, 5, 1)), SPOT, 3, .12); f.form(K((-4.8, -10, 1), (4.8, -10, 1), (4.8, -7.4, 1), (-4.8, -7.4, 1)), LINEN, 1.4, .1, line=INKY[0]); f.form(K((-3, -3.4), (0, -4.8), (3, -2), (0, .6), (-3, -.4)), KOI, 2, .3, line=SPOT[0])
        glove(g, r, -.06)
        # jacket: one piece, buttoned over nobody knows what
        m = f.form(P((-15, -45), (-8, -50), (8, -50), (15, -45), (16, -34), (17, -24), (19, -16), (6, -15), (-1, -17), (-8, -15), (-18, -16), (-16, -26), (-15.4, -35)), SUIT, 9, .02, .05)
        for x in (-13, -9.4, 6, 10, 14): f.stroke(P((x * .92, -46), (x, -32), (x * 1.12, -17)), SUIT[3 if x < 8 else 2], .45, m)
        f.flat(ring(P((-9, -50, 1), (4, -50, 1), (-3, -30, 1))) & m, LINEN[2]); f.flat(ring(P((-1, -50, 1), (4, -50, 1), (-3, -30, 1))) & m, LINEN[1]); t = p['tie']
        f.form(P((-4.4, -47), (-.8, -47), (-.4 + t * .4, -38), (-2.4 + t, -29.6, 1), (-5.6 + t * .4, -37)), SPOT, 2, .14, line=INKY[0]); f.form(P((-4.8, -50), (0, -50), (-1, -46), (-4, -46)), SPOT, 2, .24, line=INKY[0]); [f.stroke(P((-5 + t * .4, y), (-.6 + t * .4, y - 2)), RUBBER[2], .5) for y in (-41, -36.6)]
        f.form(P((-9, -50.4), (-14, -46), (-12, -38), (-3, -29, 1), (-8, -40)), SUIT, 3, .16); f.form(P((4, -50.4), (11, -46), (8, -38), (-3, -29, 1), (3, -40)), SUIT, 3, .10); f.stroke(P((-3, -29), (-2, -17)), SUIT[0], .8)
        for y in (-26.6, -21.6): q = P((1.4, y))[0]; f.orb(q[0], q[1], 1.3, 1.3, RUBBER, .1)
        f.stroke(P((5.6, -34), (12, -35)), SUIT[0], .8); f.form(P((6, -34.6), (7, -38.6, 1), (9, -36), (11, -39, 1), (11.6, -35.4)), LINEN, 2, .2, line=SUIT[0]); f.stroke(P((6, -23.6), (14.6, -23)), SUIT[0], .8)
    near = lambda: (briefcase(P(p['near'][1])[0], p['case']) if p['case'] is not None else None, glove(P(p['near'][1])[0], sleeve(p['near'], (13, -43), .06), .06))
    if not p['over'] and not p['heap']: near()
    if p['head']:
        # collar and bowl
        o = P((-2, -70))[0]; bx, by, br = p['bowl']; r0 = p['lean'] / 90 * 1.3 + br; c, s = math.cos(r0), math.sin(r0); n0 = P((-2, -50))[0]; o = (n0[0] + bx + 21.5 * s, n0[1] + by - 21.5 * c); K = lambda *L: [(o[0] + u * c - v * s, o[1] + u * s + v * c) + tuple(z) for u, v, *z in L]; U, V = (X - o[0]) * c + (Y - o[1]) * s, -(X - o[0]) * s + (Y - o[1]) * c
        f.form(K((-13, -20.4), (-24, -9), (-25, 4), (-18, 17), (-9, 22.4), (9, 22.4), (18, 17), (25, 4), (24, -9), (13, -20.4)), GLASS, 5, -.10); inn = ring(K((-11.6, -21), (-22.4, -8), (-23.2, 4), (-16.6, 16), (-8, 20.8), (8, 20.8), (16.6, 16), (23.2, 4), (22.4, -8), (11.6, -21)))
        f.ink(inn, GLASS, .16 + .20 * (V < -14) - .006 * U, .5); lv, td = p['lv'], p['tide']; top = o[1] + 21 - 41 * lv; wet = inn & (Y > top + td * (X - o[0]) / 22 + .9 * math.sin(tau * p['bub']) * np.sin(X * .32 + tau * p['bub']))
        d = np.hypot(U / 23.4, V / 22); f.ink(wet, WATER, .74 - .012 * (Y - top) - .20 * np.clip(d - .55, 0, 1) * 2 + .16 * (noise(X * .16 + 3 * math.sin(tau * p['bub']), Y * .24, 6) - .5) - .05 * (U > 8), .6); f.flat(wet & ~np.roll(wet, 1, 0) & inn, WATER[4])
        bed = inn & (V > 15 + 1.4 * np.sin(U * .5)); f.ink(bed, HIDE, .46 + .5 * noise(X * .9, Y * .9, 3), .3)
        for x, h in ((13, 17), (16, 12), (10, 9)):
            if lv > .3: f.limb([K((x, 16))[0], K((x + 2 * math.sin(tau * p['bub'] + x), 16 - h * .5))[0], K((x + 3 * math.sin(tau * p['bub'] + x + 1), 16 - h))[0]], (1.7, 1.6, .5), WEED, .34, n=20, line=WATER[1])
        for k in range(4): u = (p['bub'] + k * .27) % 1; q = (o[0] - 15 + 3.4 * k + 1.6 * math.sin(u * 9 + k), o[1] + 13 - 30 * u * lv); g = np.hypot(X - q[0], Y - q[1]) < 1.1 + .5 * (k % 2); f.flat(g & wet, WATER[4])
        if p['out'] is None: koi(f, p, (o[0] + p['fish'][0], o[1] + p['fish'][1]), p['fish'][2], inn)
        # what the glass gives back
        f.stroke(K((-19.6, -7), (-20.4, 1), (-18.6, 7)), GLASS[3], 1.2, inn); f.stroke(K((-17, -11.6), (-13.4, -15.6)), GLASS[3], 1., inn); f.stroke(K((19.6, 6), (15.6, 13)), GLASS[2], .8, inn); f.stroke(K((-14.4, -7), (-15, -2)), GLASS[2], .6, inn)
        f.limb(K((-12.6, -21), (0, -19.4), (12.6, -21)), (1.7, 1.7, 1.7), GLASS, .34, n=30); f.stroke(K((-9, -20.6), (-2, -19.8)), GLASS[3], .5)
        if p['crack']:
            for j, L in enumerate((((-6, -4), (-2, 2), (-7, 6), (-3, 12)), ((-2, 2), (6, 0), (9, -7), (15, -9)), ((-6, -4), (-13, -7), (-15, -13)), ((6, 0), (10, 6), (17, 7)), ((-7, 6), (-14, 9), (-17, 7)))[:int(p['crack'])]): f.stroke(K(*L), GLASS[3], .7, n=60); f.stroke([(a + 1, b + 1) for a, b in K(*L)], GLASS[0], .5, n=60)
    if not p['heap']:
        f.form(P((-13, -48), (-11, -52.6), (-3, -49.6), (-4, -46.6), (-8, -45.6)), LINEN, 2, .22, line=INKY[0]); f.form(P((9, -48.4), (8, -52.6), (-1, -49.6), (-1, -46.6), (4, -45.6)), LINEN, 2, .12, line=INKY[0])
    if p['over'] and not p['heap']: near()
    if p['pour']: L = [(CX + a, GROUND + b) for a, b in p['pour']]; f.limb(L, (4.4, 3.6, 4., 6.6), WATER, .24, lambda q, d: .2 * np.sin(q * 22 - 40 * p['bub']), n=50)
    if p['heap']:                                                 # nobody was holding the suit up
        h = p['heap']; G = lambda *L: [(CX + p['x'] + a, min(GROUND + .6, GROUND + b * h)) + tuple(z) for a, b, *z in L]
        f.form(G((-22, 0), (-18, -8), (-8, -15), (4, -19), (15, -16), (27, -8), (34, 0)), SUIT, 7, .0, .1); f.form(G((-16, -1), (-22, -9), (-14, -14), (0, -10), (12, -5), (6, 0)), SUIT, 5, .10); f.form(G((14, -2), (12, -10), (22, -13), (34, -7), (42, -1), (30, 1)), SUIT, 4, .02)
        for L in (((-14, -12), (-4, -9), (6, -4)), ((0, -17), (8, -12), (12, -5)), ((20, -11), (26, -6), (36, -3))): f.stroke(G(*L), SUIT[0], .8); f.stroke([(a + 1.4, b - 1.2) for a, b in G(*L)], SUIT[4], .45)
        f.form(G((-9, -14), (-1, -20), (6, -20), (3, -14), (-3, -12)), LINEN, 2, .2, line=INKY[0]); f.form(G((-1, -14), (3, -14), (1, -6), (-6, -1, 1), (-5, -6)), SPOT, 2, .2, line=INKY[0]); glove(G((44, -3))[0], .2, .05); glove(G((-23, -3))[0], 2.8, .05)
        for x, r in ((25, 0.), (4, -1.45)): A = about((0, 0), r, (CX + p['x'] + x, GROUND - (0 if r == 0 else 6))); f.form([(z[0], min(GROUND + .6, z[1])) + tuple(z[2:]) for z in (A(q) for q in ((-5.4, -12), (5.6, -12), (5.8, -3), (5.4, 0, 1), (-11, 0, 1), (-12, -3), (-9, -5.6), (-5.6, -6)))], RUBBER, 4, .04, line=INKY[0])
    for a, b, r, z in p['shards']: c, s = math.cos(r), math.sin(r); f.form([(CX + a + (u * c - v * s) * z, min(GROUND + .6, GROUND + b + (u * s + v * c) * z), 1) for u, v in ((-1.2, -.7), (.9, -1.1), (1.3, .5), (-.2, 1.1))], GLASS, 2, .44)
    if p['out']: koi(f, p, (CX + p['out'][0], GROUND + p['out'][1]), p['out'][2], np.ones((H, W), bool))
    for a, b in p['flakes']: f.flat((np.abs(X - .5 - round(CX + a)) < .9) & (np.abs(Y - .5 - round(GROUND + b)) < .6), RUBBER[2] if int(a) % 2 else SPOT[2])
    for a, b, z in p['drops']: f.form([(CX + a - z * .8, GROUND + b + z * .4), (CX + a, GROUND + b - z * 1.5), (CX + a + z * .8, GROUND + b + z * .4), (CX + a, GROUND + b + z)] if b < -2 else [(CX + a - z * 1.6, GROUND + b + .5), (CX + a, GROUND + b - z * .5), (CX + a + z * 1.6, GROUND + b + .5)], WATER, 1.6, .4)
    f.p = p; return f
def koi(f, p, o, r, cut):                                         # head of department: moustache, jowls and three hairs combed across
    c, s = math.cos(r), math.sin(r); fl = p['flat']; w = p['tail']; z_ = 1.18 * p['big']; K = lambda *L: [(o[0] + (u * (1 - .28 * fl) - 3 * fl) * z_ * c - v * z_ * (1 + .2 * fl) * s, o[1] + (u * (1 - .28 * fl) - 3 * fl) * z_ * s + v * z_ * (1 + .2 * fl) * c) + tuple(q) for u, v, *q in L]; part = lambda L, R_, R, lo, line=None: f.form(K(*L), R_, R, lo, cut=cut, line=line)
    part(((8, -2), (12, -6 + 2 * w), (17, -10 + 4 * w, 1), (14.6, -1 + 4 * w), (18, 7 + 4 * w, 1), (12, 5 + 3 * w), (8, 3)), SPOT, 3, .12); f.stroke(K((10, 0), (15.6, -6 + 4 * w)), SPOT[0], .5, cut); f.stroke(K((10, 1), (15.6, 4 + 4 * w)), SPOT[0], .5, cut)
    part(((-1, -7), (4, -12.6 + w), (10, -10 + w, 1), (9, -4)), SPOT, 2, .02); part(((2, 5), (5, 10.6 - w), (9, 9.6 - w), (7, 4)), KOI, 2, -.08)
    q = K((-10.6, -4.6))[0]; g = np.hypot(X - q[0], Y - q[1]) < 3.6; f.part(g & cut, KOI, .95, .1, line=INKY[0]); f.flat((np.hypot(X - q[0] + 1.2, Y - q[1] + .4) < 1.3) & cut, INKY[0])
    m = part(((-13, 1), (-10.6, -4.6), (-4, -8.4), (4, -7.6), (10, -3), (11.6, 0), (9, 3.4), (2, 7.8), (-6, 9), (-12, 6.6)), KOI, 7, .18, INKY[0])
    for L in (((-6, -9.4), (6, -10), (8, -4), (3, -1.4), (-1, -5)), ((4, 2), (10, 0), (13, 2), (6, 7))): z = ring(K(*L)) & m; f.ink(z, SPOT, .66 - .03 * (Y - o[1]), .5)
    f.stroke(K((3, -3), (5 + p['gill'], 1), (2.6, 5.4)), KOI[0], .7, m); part(((2.6, 2), (7, 4 + 2 * w), (9, 9 + 3 * w, 1), (4, 8 + w)), KOI, 2, .10, KOI[0])
    # lips, and the moustache that grows with the rank
    j = p['lip']
    if j > .3: q = K((-12, 4))[0]; f.flat((np.hypot((X - q[0]) / 3.6, (Y - q[1]) / (1.4 + 2.6 * j)) < 1) & cut, INKY[0])
    part(((-9, 3.6 + .6 * j), (-13.4, 3.8 + 1.2 * j), (-14.4, 5.6 + 1.6 * j), (-12, 7.4 + 1.6 * j), (-8, 6.6 + 1.2 * j)), SPOT, 2, .06, INKY[0])
    part(((-14.4, 2.2 - j), (-10, .2 - j), (-6, 1.6 - .6 * j), (-3.2, 5.4), (-1.6, 10.6 + 1.4 * w, 1), (-6, 7.6 + .6 * w), (-9.4, 4 - .4 * j)), INKY, 2, .1, INKY[0]); f.stroke(K((-9, 1.4 - .8 * j), (-5.6, 3.4), (-3.4, 7)), INKY[1], .5, cut)
    part(((-10, 1 - j), (-13, -1 - 1.4 * j), (-16.4, .4 - 1.4 * j), (-16, 2.8 - j), (-11.6, 3.4 - .8 * j)), SPOT, 2, .30, INKY[0])
    # the eye that has seen every quarterly report
    q = K((-3, -2.4))[0]; R_ = 5.3; g = np.hypot(X - q[0], Y - q[1]) < R_; f.part(g & cut, KOI, .97, .1, line=INKY[0]); f.flat(g & cut & (np.hypot(X - q[0] - 1.6 * p['look'][0], Y - q[1] - 1.6 * p['look'][1]) < 1.9), INKY[0]); e = p['lid'] * 2.1 * R_ - 1.05 * R_; ld = g & cut & (Y - q[1] < e - .3 * p['brow'] * (X - q[0])); f.flat(ld, SPOT[2]); f.flat(ld & ~np.roll(ld, -1, 0) & g, INKY[0]); f.stroke(K((-6, 3), (-2, 4), (1.6, 2)), KOI[0], .7, m)
    for k in range(3): f.stroke(K((6 - k, -8 - .2 * k), (0, -11.6 + 1.1 * k + .4 * w), (-8.6, -8.6 + 1.1 * k + .6 * w)), INKY[0], .42, cut)
BONES = ('#..#.#.#...##.', '##..#.#.#.####', '.############.#', '##..#.#.#.####', '#..#.#.#...##.')
HOT = ramp('6a1020', 'c02a24', 'ff6a34', 'ffd8a0', 'ffffff')
def stamp(f, x, y, k):                                            # approved
    u, v = np.floor((CX + x - X) / 1.5).astype(int) + 7, np.floor((Y - GROUND - y) / 1.8).astype(int) + 2; T = np.zeros((H, W)); g = (u >= 0) & (u < 15) & (v >= 0) & (v < 5); A = np.array([[q == '#' for q in r.ljust(15, '.')] for r in BONES]) * 1.; T[g] = A[v[g], u[g]]; d = np.hypot((X - CX - x) / 1.12, Y - GROUND - y); f.glow(np.maximum(T * .72, np.where((np.abs(d - 14) < 1.2) | (np.abs(d - 17) < .8), .5, 0)) * k, HOT)
def idle(i):                                                      # he reads the date on the tin, very close, and does not like it
    t, b, l, l2, l3 = sway(i); m = {8: .3, 9: .7, 10: 1., 11: 1., 12: 1., 13: 1., 14: 1., 15: .8, 16: .45, 17: .15}.get(i, 0); w = math.sin(tau * t * 3); mx = lambda u, v: tuple(x + (z - x) * m for x, z in zip(u, v))
    return figure(sq=1 + .010 * b, lean=.8 * l, bowl=(0, -.4 * b, .012 * l2 - .03 * m), tide=1.2 * l3, bub=t, fish=(1 + 1.2 * l2 - 4.6 * m, 1.4 + 1. * b - .4 * m, .05 * l2 - .05 * m), tail=.7 * w, gill=.7 * max(0, w), lip={11: .3, 12: 0, 13: .5, 14: .3}.get(i, 0), big=1 + .10 * m, lid={3: .8, 4: 1., 5: .7}.get(i, .34 - .34 * m + (.3 if i in (15, 16) else 0)), look=(-.8 - .5 * m, .3 + .4 * m), brow=.4 + .5 * m, near=((20, -37 - .3 * b), (18 + .4 * l2, -27 - .5 * b)), case=.05 * l3, far=(mx((-22, -36 - .3 * b), (-25, -42)), mx((-27, -47 - .5 * b), (-31, -58))), can=.04 * l2 + .16 * m, tie=.8 * l3)
AT = steps(BASE, None, dict(lean=6, near=((25, -39), (31, -30)), case=-.6, far=((-22, -38), (-31, -46)), fish=(4, 1, -.06), tide=-3, brow=.9, lid=.3, tail=.5, bub=.1, tie=-1), dict(lean=11, sq=.97, near=((28, -45), (40, -41)), case=-1.5, far=((-24, -42), (-35, -47)), f2=(-11, -2, .1), fish=(5, 0, -.12), tide=-5, brow=1.1, bub=.2, tie=-2), dict(lean=16, sq=.94, near=((29, -54), (39, -64)), case=-2.5, far=((-25, -44), (-37, -48)), f2=(-14, -7, .25), fish=(6, -1, -.18), tide=-7, look=(-1.2, .2), lip=.4, bub=.3),
    dict(x=-28, lean=-7, sq=1.05, near=((17, -68), (3, -84)), case=2.8, far=((-24, -40), (-34, -32)), f1=(20, -3, -.35), f2=(-16, -3, .2), fish=(0, -2, .1), tide=3, lip=.9, lid=.05, bub=.4, tie=3, drops=((22, -96, 1.8), (30, -86, 1.4))), dict(x=-46, lean=-23, sq=.93, over=1, near=((-6, -36), (-32, -43)), case=1.45, far=((-18, -34), (-13, -24)), f1=(30, -2, -.4), f2=(-20, 0, 0.), fish=(-5, 1, .12), flat=1., tide=10, lip=1., lid=0., look=(-.4, 0), bub=.5, tie=-4, drops=((-92, -92, 2.4), (-82, -106, 1.8), (-104, -80, 1.8), (-72, -98, 1.6), (-98, -104, 1.3))),
    dict(x=-45, lean=-20, sq=.95, near=((-5, -36), (-31, -41)), case=1.3, fish=(-4, 2, .05), flat=.6, tide=5, lip=.4, lid=.2, bub=.6, tie=-2, drops=((-112, -70, 2.4), (-94, -86, 1.8), (-122, -50, 1.8), (-76, -80, 1.6), (-116, -90, 1.3))), dict(x=-27, lean=-7, sq=1., near=((14, -32), (2, -26)), case=.8, far=((-21, -36), (-26, -40)), f1=(16, 0, 0.), f2=(-13, -3, .1), fish=(3, 2, -.05), flat=0., tide=-5, lip=0., lid=.4, brow=.6, bub=.7, tie=2, drops=((-120, -30, 2.4), (-98, -40, 1.8), (-128, -10, 1.8))), dict(x=-9, lean=2, near=((21, -36), (16, -26)), case=-.35, over=0, far=((-22, -36), (-27, -45)), f1=(11, -2, 0.), f2=(-9, 0, 0.), fish=(-1, 1.6, .03), tide=3, bub=.84, tie=-1, drops=((-118, -1, 2.4), (-99, -1, 1.8))), dict(x=-1, lean=.6, near=((20, -37), (18, -27)), case=.12, far=BASE['far'], f1=BASE['f1'], f2=BASE['f2'], fish=(1.4, 1.4, 0.), tide=-1.4, brow=.5, lid=.34, bub=.94, tie=.4, drops=()))
def attack(i):
    if i == 0: return idle(0)
    f = figure(**AT[i])
    if i == 4: sweep(f, CX - 14, GROUND - 56, 62, 5.7, 3.9, 8, .8)
    if i == 5: f.glow(blast(CX - 118, GROUND - 44, 26, 1., 4) * (~f.solid), FRESH); dust(f, CX - 70, GROUND - 1, 5, 18, .8, 2)
    if i in (6, 7): stamp(f, -118, -46, 1. if i == 6 else .6)
    return f
UPH = dict(near=((25, -50), (21, -64)), far=((-26, -46), (-26, -62)), can=None, case=None, down=(30, -21.4, 0.), over=1)
CT = steps(BASE, None, dict(lean=5, sq=.95, near=((25, -34), (28, -23)), case=0., far=((-23, -36), (-27, -44)), fish=(3, 1, 0.), look=(1.2, .8), tide=-2, bub=.1), dict(UPH, lean=0., sq=1., fish=(1, 0, 0.), look=(-.2, 1.2), brow=-.3, lid=.1, tide=2, lip=.4, bub=.2), dict(lean=-15, bowl=(-3, 1, -.80), lv=.60, tide=0, fish=(6, 6, -.3), lid=0., look=(-.8, .4), brow=-.8, lip=.9, near=((14, -60), (0, -74)), far=((-30, -40), (-36, -52)), pour=((-46, -72), (-60, -68), (-68, -36), (-70, -1)), drops=((-58, -10, 2.), (-82, -14, 1.8), (-78, -28, 1.4)), puddle=.0, bub=.3), dict(lean=-18, bowl=(-3, 1, -1.10), lv=.34, fish=(4, 9, -.5), pour=((-53, -60), (-65, -57), (-70, -30), (-71, -1)), drops=((-56, -6, 2.), (-86, -10, 1.8), (-80, -22, 1.4), (-90, -1, 2.4), (-52, -1, 2.)), bub=.4),
    dict(lean=2, bowl=(0, 0, .05), lv=.03, tide=0, fish=(-1, 9, .34), lip=.6, brow=-.4, lid=.45, look=(0, -1.4), near=((25, -50), (21, -64)), far=((-26, -46), (-26, -62)), pour=None, drops=((-70, -1, 3.4), (-88, -1, 2.2), (-54, -1, 2.), (-24, -92, 1.4)), cloud=.7, bub=.5), dict(lean=0, bowl=(0, 0, 0.), lv=.34, fish=(0, 6, .12), lip=.8, lid=.05, look=(-.2, -1.4), cloud=1., rain=1., drops=((-70, -1, 3.), (-88, -1, 2.)), bub=.6), dict(lv=.66, fish=(0, 3, -.10), lip=.4, tide=2, bub=.7, drops=()), dict(lv=.93, fish=(-1, 0, -.12), lip=0., lid=.1, look=(-.8, -.6), brow=-.2, tide=-2.4, cloud=.8, rain=.7, bub=.8), dict(lv=.97, fish=(1, 1, .05), lid=.2, look=(-.8, .3), brow=.1, tide=2.4, cloud=.35, rain=0., near=((23, -40), (26, -44)), far=((-24, -40), (-27, -52)), drops=((-22, -96, 1.8), (18, -98, 1.6), (24, -88, 1.4)), bub=.88), dict(lv=.90, tide=-1.2, near=((23, -36), (24, -26)), far=((-22, -36), (-27, -46)), can=0., case=0., down=None, over=0, cloud=0., lean=2, drops=(), bub=.95), None)
def cast(i):
    if i in (0, 11): return idle(0)
    f = figure(**CT[i]); k, r = CT[i]['cloud'], CT[i]['rain']
    if r > 0:
        hot = np.zeros((H, W)); top = GROUND - 91 + 21 - 41 * CT[i]['lv'] + 20
        for j in range(7): x = CX - 13 + 3.7 * j; y0 = GROUND - 112 + ((j * 11 + i * 9) % 13); hot = np.maximum(hot, np.where((np.abs(X - x) < .9) & (((Y - y0) % 13) < 7) & (Y > GROUND - 114) & (Y < top), .85 * r, 0))
        f.glow(hot, FRESH); d = np.hypot(X - CX + 1, Y - GROUND + 71); f.glow(np.where((np.abs(d - 30 - 3 * (i % 2)) < 1.2) & (np.sin(np.arctan2(Y - GROUND + 71, X - CX) * 8 + i) > .1), .6 * r, 0) * (~f.solid), FRESH)
    if k: f.smoke([(CX - 1 + x * k, GROUND - 119 + y, z * k, .95) for x, y, z in ((-17, 3, 6), (-8, -2, 8), (3, -4, 9), (12, 0, 7.6), (19, 4, 5), (0, 4, 8))], SUIT[1:], seed=3)
    return f
HT = steps(BASE, dict(x=11, y=2, lean=15, bowl=(2, 0, .16), fish=(-5, 0, .2), flat=1., tide=8, lid=0., look=(-.4, 0), brow=-.8, lip=1., near=((27, -46), (37, -54)), case=-2., far=((-27, -46), (-38, -54)), can=-.7, f1=(2, -8, .4), f2=(-4, 0, 0.), drops=((-22, -98, 2.2), (-32, -86, 1.8), (-12, -108, 1.6)), tie=-5, bub=.1), dict(x=20, y=4, lean=22, bowl=(3, -1, .24), near=((30, -50), (42, -62)), case=-2.6, far=((-26, -52), (-38, -64)), can=-1.2, f1=(0, -13, .5), f2=(-2, -4, .2), drops=((-34, -92, 2.2), (-46, -72, 1.8), (-22, -110, 1.6)), tie=-6, bub=.2), dict(x=14, y=0, lean=-8, bowl=(-1, 0, -.10), fish=(5, 2, -.2), flat=0., tide=-7, lid=.5, look=(0, 1), lip=.4, near=((25, -38), (28, -28)), case=.6, far=((-22, -38), (-33, -42)), can=.3, f1=(9, 0, 0.), f2=(-11, 0, 0.), drops=((-44, -50, 2.2), (-56, -24, 1.8), (-30, -72, 1.6)), tie=4, bub=.35), dict(x=8, lean=5, bowl=(0, 0, .04), fish=(-1, 1, .06), tide=4, lid=.45, look=(-1, .2), brow=1.1, lip=0., near=((21, -37), (20, -27)), case=-.3, far=((-22, -36), (-28, -46)), can=0., drops=((-52, -1, 2.4), (-62, -1, 1.8), (-34, -20, 1.6)), tie=-2, bub=.55), dict(x=3, lean=-2, bowl=(0, 0, 0.), fish=(2, 1.6, -.02), tide=-2.4, case=.15, drops=((-52, -1, 1.8), (-36, -1, 1.6)), tie=1, f1=(8, -2, 0.), bub=.75), dict(x=.6, lean=.4, fish=(1, 1.4, 0.), tide=1, case=0., near=BASE['near'], far=BASE['far'], brow=.7, lid=.4, look=BASE['look'], f1=BASE['f1'], f2=BASE['f2'], drops=(), tie=0., bub=.9), None)
def hurt(i): return idle(0) if i == 6 else figure(**HT[i])
DT = steps(BASE, dict(HT[0]), dict(HT[1], crack=1), dict(HT[2], crack=2, fish=(4, 1, 0.), look=(-1, 0), lid=.1, drops=((-34, -60, 2.), (-30, -30, 1.6))), dict(x=11, lean=1, crack=3, bowl=(0, 0, 0.), tide=2, fish=(2, 2, 0.), look=(-1.2, .2), lid=0., brow=-.7, lip=.5, near=((23, -40), (26, -46)), case=None, down=(40, -21.4, 0.), far=((-23, -44), (-19, -58)), can=None, drops=((-28, -66, 2.), (-36, -52, 1.8), (-40, -34, 1.6), (-34, -1, 2.4), (32, -60, 1.8)), tie=0., bub=.5), dict(crack=5, lv=.74, fish=(1, 3, .05), lid=0., lip=1., look=(0, -.4), near=((26, -50), (24, -62)), over=1, drops=((-30, -72, 2.2), (-40, -58, 2.), (-46, -38, 1.8), (-44, -12, 1.8), (36, -68, 2.), (42, -50, 1.8), (46, -24, 1.6), (-36, -1, 3.)), bub=.6),
    dict(head=0, out=(-2, -88, -.5), sq=.97, lip=1., near=((27, -50), (33, -64)), far=((-26, -50), (-32, -64)), down=(42, -21.4, 0.), shards=((-30, -84, .4, 4.6), (-20, -104, 1.6, 4.), (20, -102, 2.4, 4.6), (32, -78, .9, 4.), (-36, -62, 2., 3.6), (38, -58, 3., 3.6), (2, -112, .2, 3.4)), drops=((-18, -78, 3.4), (12, -80, 3.6), (-10, -62, 3.2), (18, -64, 3.), (-28, -70, 2.6), (30, -90, 2.4), (-6, -106, 2.4), (-44, -80, 2.), (46, -76, 2.)), puddle=.3), dict(out=(-16, -92, -1.3), sq=.9, lean=5, near=((24, -36), (27, -24)), far=((-20, -36), (-23, -24)), shards=((-42, -54, 1.2, 4.6), (-32, -70, 2.4, 4.), (30, -68, 3.2, 4.6), (42, -44, 1.7, 4.), (-46, -22, 2.8, 3.6), (48, -18, 3.8, 3.6)), drops=((-22, -40, 3.), (14, -44, 3.2), (-34, -24, 2.8), (28, -30, 2.8), (-4, -20, 3.), (50, -34, 2.)), puddle=.65),
    dict(out=(-32, -60, -2.4), sq=.60, wide=1.12, lean=8, y=0, near=((22, -28), (32, -14)), far=((-20, -30), (-28, -14)), over=0, shards=((-50, -14, 2., 4.6), (-40, -24, 3.2, 4.), (40, -22, 4., 4.6), (50, -8, 2.4, 4.), (-52, -2, 3.1, 3.6), (56, -2, 0., 3.6)), drops=((-40, -8, 2.6), (30, -10, 2.4)), puddle=.9), dict(heap=1.15, out=(-46, -13, -3.0), shards=((-60, -2, 0., 4.6), (-26, -2, 3.2, 3.6), (52, -2, 0., 4.6), (64, -2, .3, 3.6)), down=(54, -21.4, .06), drops=((-64, -14, 2.4), (-30, -18, 2.2), (-54, -26, 1.8)), puddle=1.1, lid=.1), dict(heap=.92, out=(-49, -24, -2.2), drops=((-66, -10, 2.), (-36, -8, 1.8)), tail=1., down=(54, -21.4, 0.), puddle=1.2, lip=.6), dict(heap=.96, out=(-52, -9, .10), drops=((-70, -4, 2.), (-34, -4, 1.8)), tail=-1., lid=.4, lip=.9, puddle=1.25, brow=.2, look=(-.4, 0)), dict(tail=.6, lip=.2, lid=.5, drops=()), dict(tail=-.6, lip=.8, lid=.6), dict(tail=.2, lip=.1, lid=.8), dict(lid=1., lip=0.))
def death(i):
    f = figure(**DT[min(i, len(DT) - 1)])
    if i == 5: f.glow(blast(CX + 8, GROUND - 74, 34, .8, 5) * (~f.solid), FRESH)
    f.gone = {11: .10, 12: .27, 13: .47, 14: .68, 15: .90, 16: 9}.get(i, 0); return f
CLIPS = dict(idle=(idle, 24), attack=(attack, 10), cast=(cast, 12), hurt=(hurt, 7), death=(death, 17)); STRIKES = dict(attack=[5]); VOICE, LIGHT, BITS = 'ooze', FRESH, WATER
