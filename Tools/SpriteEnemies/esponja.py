"""Esponja Rencorosa: a clump of old sea chimneys that forgets nothing. Everything you ever threw at her is still in there."""
import kit; CANVAS = (288, 172, 172, 150); kit.canvas(*CANVAS)
from kit import *
MOSS = ramp('0e1a1c', '1f3a30', '3a6040', '648c50', '9ab874', 'd2e4b0'); WET = ramp('0a1830', '123c56', '1c6a76', '3a9c92', '74ccb4', 'c4f4e0'); DRY = ramp('1c1820', '463e46', '746868', 'a09490', 'c8beb4', 'eae4da'); INNER = ramp('1a0812', '4a1420', '8c2e2a', 'd0603e', 'f4a070'); SPIC = ramp('7a7488', 'd4dcdc', 'ffffff'); LICHEN = ramp('3c1a44', '7a3a78', 'c472a8'); ROCK = ramp('16141f', '34303e', '5a5460'); BRINE = ramp('143a6a', '2a78b4', '5cc0e0', 'c8f4fc'); WATER = ramp('163c7a', '2a7cc4', '58c4ec', 'b0f0ff', 'ffffff')
PALETTE = MOSS + WET + DRY + INNER + SPIC + LICHEN + ROCK + BRINE
#  body: the thick chimney where the face is; tubes: the other ones, from their root to their mouth (tall, back, low, brow); near, far: the two she uses as arms; fat: how much water she holds; wet, dry: how far up the water is, how far down the drought has come; twist: how she wrings herself
BASE = dict(x=0., y=0., lean=0., sq=1., wide=1., fat=1., body=((10., -3.), (6., -22.), (-5., -44.), (-11., -62.)), tall=((6., -44.), (13., -72.), (9., -99.)), back=((14., -34.), (27., -58.), (30., -80.)), low=((16., -16.), (33., -26.), (41., -42.)), brow_=((-9., -66.), (-17., -78.), (-16., -89.)),
            near=((-5., -17.), (-20., -9.), (-37., -13.), (-49., -30.)), far=((8., -30.), (24., -22.), (32., -10.), (42., -13.)), face=(-12., -51., -.10), eyes=.9, brow=.5, jaw=.0, wet=0., dry=0., twist=0., drops=(), pool=0., t=0.)
def figure(**kw):
    p = dict(BASE); p.update(kw); f = Fig(); at = bend(p['x'], p['y'], p['lean'], p['sq'], p['wide'], tall=80); P = lambda *L: [at(q) for q in L]; fat = p['fat']; tw = p['twist']
    def chimney(L, w, lo=0., seed=0, mouth=True, look=.42):        # a tube of living crust: ragged edge, pores, and a hole at the end you can see into
        L = P(*L); w = [z * fat for z in w]; n = 56; t = np.linspace(0, 1, n); c = curve(L, t); W_ = np.interp(t, np.linspace(0, 1, len(w)), w); d = np.gradient(c, axis=0); d /= np.hypot(d[:, 0], d[:, 1])[:, None] + 1e-9; far = np.cumsum(np.r_[0, np.hypot(*np.diff(c, axis=0).T)])
        r = W_.max() * 1.25; Q = box(c[:, 0].min() - r, c[:, 1].min() - r, c[:, 0].max() + r, c[:, 1].max() + r); x, y = X[Q], Y[Q]; e = (x[..., None] - c[:, 0]) ** 2 + (y[..., None] - c[:, 1]) ** 2; e /= W_ ** 2; I = e.argmin(-1); B = np.sqrt(e.min(-1))
        dx, dy = (x - c[I, 0]) / W_[I], (y - c[I, 1]) / W_[I]; u = dy * d[I, 0] - dx * d[I, 1]; v = far[I]; v2 = v + tw * u * 14
        edge = 1 + .30 * (noise(v * .30 + seed * 9, np.sign(u) * 7 + seed, 3) - .55); m = np.zeros((H, W), bool); m[Q] = (B < edge) & (y < GROUND + .6); l = .30 + .62 * (dx * LX + dy * LY + np.sqrt(np.clip(1 - B ** 2, 0, 1)) * LZ) + lo
        pore = noise(v2 * .42 + seed * 5, u * W_[I] * .42 + 20, 6); l += -.30 * (pore > .72) + .15 * (pore < .26) + .09 * np.sin(u * 7 + tw * v * .5 + seed) - .10 * (np.abs(((v2 * .085 + seed * .3) % 1) - .5) > .44); Z = np.zeros((H, W)); Z[Q] = l; f.part(m, MOSS, Z, .7)
        if mouth:
            q = c[-1]; a = math.atan2(d[-1, 1], d[-1, 0]); r = W_[-1]; z = (q[0] + d[-1, 0] * 1.4, q[1] + d[-1, 1] * 1.4); o = ball(z[0], z[1], r * look + 1.6, r * 1.12, a); f.part(o[0], MOSS, o[1] + .22 + .2 * (noise(X * .6, Y * .6, 4) - .5)); o = ball(z[0] + d[-1, 0] * .5, z[1] + d[-1, 1] * .5, r * look, r * .80, a); f.part(o[0], INNER, .52 - .62 * o[1] + .18 * (o[3] > .3), line=INNER[0])
        return lambda k: curve(L, k)
    if p['pool']: g = p['pool']; f.form([(CX + 4 - 58 * g, GROUND + .4), (CX - 44 * g, GROUND - 3.6), (CX + 10, GROUND - 4.4), (CX + 48 * g, GROUND - 3.6), (CX + 4 + 58 * g, GROUND + .4)], BRINE, 3, .1)
    chimney(p['far'], (8., 6.4, 6., 7.), -.16, 4); chimney(p['back'], (9.5, 7.4, 8.6), -.12, 2); chimney(p['tall'], (10., 7.6, 9.4), -.05, 1); chimney(p['low'], (9., 7., 8.), -.06, 3)
    # what holds her to the floor: roots of crust with a stone caught in them
    for x0, x1, h, lo in ((20, 38, 9, -.08), (-6, -31, 9, .04), (10, 24, 7, .0), (2, -14, 8, .06)): f.form(P((x0 * .5, -15), (x0 * .5 + (x1 - x0) * .55, -h), (x1, -3), (x1 + (1.5 if x1 > 0 else -1.5), .5), (x0 * .5, .6), (x0 * .1, -8)), MOSS, 5, lo, .5, seed=x1)
    chimney(p['near'], (9.4, 6.8, 6.4, 7.8), .08, 6); q = P((17, -3))[0]; f.orb(q[0], q[1], 6, 4, ROCK, .1, tex=.3)
    chimney(p['body'], (23., 19., 20.5, 17.), .02, 7, mouth=False)
    # moss and lichen, on the damp side
    for x, y, r in ((17, -30, 3.4), (13, -25, 2.4), (20, -23, 2.), (-3, -14, 2.6), (3, -11, 2.)): z = P((x * fat, y))[0]; f.orb(z[0], z[1], r * 1.2, r, LICHEN, .06, tex=.5, line=MOSS[1])
    chimney(p['brow_'], (7.4, 5.6, 6.6), .06, 5)
    # the face: two pits and a crack full of needles
    fx, fy, r = p['face']; c, s = math.cos(r), math.sin(r); F = lambda *L: P(*[((fx + (a * c - b * s)) * 1., fy + a * s + b * c) for a, b in L]); j = p['jaw']; b = p['brow']
    f.flat(ring(F((-13, 11), (-9, 6.6), (-1, 5), (7, 7), (12, 12.4), (7, 12.6 + 9 * j), (-1, 11.6 + 13 * j), (-9, 13 + 9 * j))), INNER[0])
    if j > .35: f.form(F((-7, 13 + 8 * j), (-1, 8 + 8 * j), (6, 12 + 7 * j), (0, 11 + 12 * j)), INNER, 4, .05)
    up, dn = F((-11.6, 10), (-6, 6.8), (0, 6), (6, 7.6), (11, 11.4)), F((-10, 12.6 + 8 * j), (-4, 11.8 + 11 * j), (2, 11.8 + 11 * j), (8, 12.6 + 8 * j))
    for k in range(9): z = curve(up, (k + .5) / 9); f.slab([(z[0] - 1.1, z[1] - .6), (z[0] + 1.1, z[1] - .6), (z[0] + .2, z[1] + (4.4 if k % 2 else 2.8) + 2 * j)], SPIC, .95 - .2 * (k % 3 == 0), line=INNER[0])
    for k in range(7): z = curve(dn, (k + .5) / 7); f.slab([(z[0] - 1.1, z[1] + .6), (z[0] + 1.1, z[1] + .6), (z[0] - .2, z[1] - (2.6 if k % 2 else 4) - 1.4 * j)], SPIC, .8, line=INNER[0])
    for x, z, sl in ((-8., 4.6, .5), (5., 5.4, -.45)):
        q = F((x, -3))[0]; o = ball(q[0], q[1], z + 1.9, z + 1.5); f.part(o[0], INNER, .5 - .5 * o[1], line=MOSS[0]); f.eye(q[0], q[1], z, z * .9, WATER, p['eyes'], sl * (1 + .5 * b) + r * .8, INNER[0], look=(-1.2, .3)); f.flat((np.hypot(X - q[0] + 1.4, Y - q[1] - .4) < 1.3) & (np.abs(Y - q[1]) < 3 * p['eyes']), INNER[0])
    f.form(F((-17, -8 - b), (-11, -11.4), (-4, -7.6 + 1.4 * b), (0, -5 + 1.6 * b), (4, -8.4 + 1.2 * b), (11, -12.4), (15, -8 - 1.6 * b), (9, -7.4 - .6 * b), (2, -2.6 + 1.6 * b), (-3, -2.4 + 1.6 * b), (-10, -6.6)), MOSS, 3, .20, .5)
    # it reaches here: soaked from below, or dry from above
    top = GROUND - 100
    for k, Z in ((p['wet'], WET), (p['dry'], DRY)):
        if k:
            yy = GROUND + 2 - 104 * k * p['sq'] if Z is WET else top + 104 * k; e = 3 * np.sin(X * .28 + 5 * p['t']) + 4 * (noise(X * .2, X * 0, 2) - .5); z = (Y > yy + e) if Z is WET else (Y < yy + e)
            for a, b_ in zip(MOSS, Z): f.rgb[f.solid & z & (f.rgb == np.array(a, np.uint8)).all(-1)] = b_
            if Z is DRY and k > .5:
                for a, b_ in zip(LICHEN, DRY[1:4]): f.rgb[f.solid & z & (f.rgb == np.array(a, np.uint8)).all(-1)] = b_
    for x, y, z in p['drops']: f.orb(CX + x, min(GROUND - z * .5, GROUND + y), z, z * (1.25 if y < -2 else .5), BRINE, .28)
    f.p = p; return f
def idle(i):
    t, b, l, l2, l3 = sway(i); M = lambda L, *d: tuple((q[0] + e[0], q[1] + e[1]) for q, e in zip(L, d)); B = BASE; g = lambda k: ((t * 2 + k) % 1)
    return figure(t=t, fat=1 + .035 * b, sq=1 + .008 * b, body=M(B['body'], (0, 0), (0, 0), (-.5 * l, 0), (-.8 * l, -.8 * b)), tall=M(B['tall'], (0, 0), (.8 * l2, 0), (2.6 * l3, -.8 * b)), back=M(B['back'], (0, 0), (.8 * l3, 0), (2.4 * l3, 1.2 * l2)), low=M(B['low'], (0, 0), (0, .6 * l2), (1.2 * l2, 1.6 * l3)), brow_=M(B['brow_'], (-.6 * l, 0), (-.4 * l2, 0), (1.8 * l3, -.6 * b)), near=M(B['near'], (0, 0), (0, .8 * l), (-.6 * l2, 1.4 * l2), (1.2 * l3, 2.2 * l3)), far=M(B['far'], (0, 0), (0, .6 * l2), (.6 * l3, .8 * l3), (.6 * l3, -1.4 * l2)),
        face=(-12 - .6 * l, -51 - .5 * b, -.10 + .02 * l2), eyes={15: .5, 16: .1, 17: .55}.get(i, .9), jaw=.14 * max(0, l2), drops=((-52, -26 + 33 * g(0) ** 2, 1.5), (44, -34 + 34 * g(.45) ** 2, 1.4)))
def mouths(f, names):                                              # where each chimney ends and which way it looks: the water comes out of there
    p = f.p; at = bend(p['x'], p['y'], p['lean'], p['sq'], p['wide'], tall=80); return [(*at(p[n][-1])[:2], math.atan2(at(p[n][-1])[1] - at(p[n][-2])[1], at(p[n][-1])[0] - at(p[n][-2])[0])) for n in names]
AT = steps(BASE, None, dict(lean=4, sq=.98, fat=1.08, wet=.3, t=.1, near=((-5, -17), (-21, -11), (-37, -18), (-44, -35)), tall=((6, -44), (16, -71), (16, -98)), back=((14, -34), (30, -56), (37, -77)), brow_=((-9, -66), (-14, -79), (-9, -89)), brow=.8), dict(x=3, lean=9, sq=.95, fat=1.18, wet=.65, t=.2, near=((-5, -17), (-20, -15), (-35, -24), (-38, -42)), far=((8, -30), (26, -26), (38, -18), (50, -24)), tall=((6, -44), (19, -69), (24, -94)), back=((14, -34), (33, -53), (45, -71)), brow_=((-9, -66), (-10, -79), (-1, -87)), brow=1.1, eyes=.7), dict(x=5, lean=14, sq=.91, wide=1.04, fat=1.28, wet=1.05, t=.3, near=((-5, -17), (-19, -18), (-32, -30), (-31, -48)), tall=((6, -44), (22, -67), (31, -89)), back=((14, -34), (36, -50), (52, -64)), brow_=((-9, -66), (-7, -79), (5, -85)), eyes=.55, brow=1.4),
    dict(x=-13, y=7, lean=-13, sq=1.05, wide=.96, fat=.98, wet=.85, twist=.8, t=.4, near=((-5, -17), (-24, -18), (-42, -28), (-60, -34)), far=((8, -30), (23, -34), (36, -42), (46, -54)), tall=((6, -44), (4, -74), (-18, -94)), back=((14, -34), (22, -60), (6, -80)), brow_=((-9, -66), (-23, -78), (-40, -78)), low=((16, -16), (31, -30), (30, -46)), jaw=.6, eyes=1., brow=.8, face=(-14, -51, -.16)), dict(x=-26, y=0, lean=-20, sq=.93, wide=1., fat=.88, wet=.55, twist=1.5, t=.5, near=((-5, -17), (-25, -13), (-44, -16), (-61, -15)), tall=((6, -44), (-4, -73), (-34, -80)), back=((14, -34), (14, -61), (-12, -73)), brow_=((-9, -66), (-26, -75), (-44, -68)), far=((8, -30), (26, -34), (43, -36), (57, -44)), low=((16, -16), (32, -26), (45, -36)), jaw=1.2, eyes=1.1),
    dict(x=-26, lean=-18, sq=.95, wet=.22, twist=.9, t=.6, fat=.84, near=((-5, -17), (-25, -14), (-43, -19), (-59, -20)), jaw=.9), dict(x=-18, lean=-8, sq=.96, wet=0., twist=.3, t=.7, fat=.82, near=((-5, -17), (-21, -8), (-37, -6), (-48, -12)), tall=((6, -44), (8, -71), (-12, -88)), back=((14, -34), (24, -58), (19, -79)), brow_=((-9, -66), (-20, -77), (-31, -72)), far=((8, -30), (25, -24), (37, -16), (48, -20)), low=((16, -16), (33, -25), (43, -39)), jaw=.3, eyes=.7, brow=.4, face=(-12, -51, -.12)), dict(x=-8, lean=1, sq=.99, twist=0., t=.8, fat=.92, near=((-5, -17), (-20, -8), (-37, -10), (-49, -24)), tall=((6, -44), (15, -71), (14, -98)), back=((14, -34), (29, -57), (35, -79)), brow_=((-9, -66), (-16, -79), (-13, -90)), far=((8, -30), (24, -21), (33, -9), (43, -12)), jaw=.1, eyes=.85), dict(x=-1, lean=0, sq=1., fat=.98, t=.92, near=BASE['near'], tall=BASE['tall'], back=BASE['back'], brow_=BASE['brow_'], far=BASE['far'], low=BASE['low'], face=BASE['face'], jaw=0., eyes=.9, brow=.5))
def splash(f, x, w): f.form([(CX + x - w, GROUND + .4), (CX + x - w * .6, GROUND - 2.6), (CX + x - w * .1, GROUND - 1.8), (CX + x + w * .4, GROUND - 3), (CX + x + w, GROUND + .4)], BRINE, 3, .12)
def attack(i):
    if i == 0: return idle(0)
    f = figure(**AT[i]); air = lambda h: h * (~f.solid)
    if i == 4: dust(f, CX + 14, GROUND - 1, 6, 18, .8, 3); [f.glow(air(jet(x, y, a, 22, 7, .4)), WATER) for x, y, a in mouths(f, ('near', 'tall', 'brow_', 'back'))]
    if i in (5, 6):
        k = i - 5
        for n, (x, y, a) in enumerate(mouths(f, ('tall', 'back', 'brow_', 'near'))): f.glow(air(jet(x, y, a + .10 * n * (1 - k) - .22 * k + (.16 if n < 2 else 0), (62, 50, 52, 44)[n] * (1 - .22 * k), 12, .5 + .1 * k + n * .3, .34 * k, 1. - .15 * k)), WATER)
        x, y = bend(AT[5]['x'], 0, AT[5]['lean'], AT[5]['sq'], tall=80)((-18, -42)); k or f.glow(air(jet(x, y, 2.86, 50, 13, .5)), WATER)
        f.glow(air(blast(CX - 112, GROUND - 30, 22 - 2 * k, 1. - .5 * k, 5 + k)), WATER); splash(f, -104, 34 + 6 * k)
        for x, y, z in ((-134, -52, 2.2), (-126, -70, 1.7), (-108, -62, 1.6), (-140, -30, 1.8), (-92, -10, 1.6)): f.orb(CX + x + 4 * k, min(GROUND - 1, GROUND + y + 17 * k), z, z * 1.2, BRINE, .3)
    if i == 7: splash(f, -106, 34)
    return f
CT = steps(BASE, None, dict(sq=.95, fat=1., pool=.5, t=.1, near=((-5, -17), (-21, -8), (-37, -6), (-46, -2)), tall=((6, -44), (15, -70), (8, -94)), eyes=.6, brow=.2, drops=()), dict(sq=.90, wide=1.05, fat=1.05, wet=.22, pool=1., t=.2, near=((-5, -17), (-22, -8), (-38, -4), (-46, 1)), far=((8, -30), (25, -21), (36, -8), (44, 0)), tall=((6, -44), (18, -66), (12, -88)), back=((14, -34), (31, -52), (39, -70)), eyes=.25, jaw=.3), dict(sq=.97, wide=1.05, fat=1.14, wet=.48, pool=.8, t=.3, eyes=.1, jaw=.2), dict(sq=1.03, wide=1.08, fat=1.24, wet=.75, pool=.5, t=.4, near=((-5, -17), (-24, -10), (-40, -12), (-50, -27)), far=((8, -30), (26, -26), (37, -20), (47, -28)), tall=((6, -44), (13, -73), (9, -100)), back=((14, -34), (28, -59), (32, -82)), eyes=.5, jaw=0., brow=.6), dict(sq=1.08, wide=1.12, fat=1.36, wet=1.12, pool=.2, t=.5, near=((-5, -17), (-25, -14), (-41, -22), (-48, -40)), eyes=1.1, brow=.9),
    dict(sq=1.09, wide=1.13, fat=1.42, pool=0., t=.58, jaw=.4), dict(sq=1.07, fat=1.36, t=.66), dict(sq=1.05, wide=1.1, fat=1.28, wet=.86, t=.74, jaw=.2), dict(sq=1.03, wide=1.05, fat=1.16, wet=.5, t=.84, near=((-5, -17), (-22, -11), (-38, -16), (-48, -33)), jaw=0., eyes=.9), dict(sq=1.01, wide=1.01, fat=1.05, wet=.2, t=.93, near=BASE['near'], far=BASE['far'], tall=BASE['tall'], back=BASE['back'], brow=.5), None)
def cast(i):
    if i in (0, 11): return idle(0)
    f = figure(**CT[i]); q = i - 2
    if 0 <= q <= 6:                                                # every drop of the place comes to her
        for n in range(16):
            a = n * 2.39 + .5 * q; d = 34 + ((n * 23 - 15 * q) % 56); x, y = CX + 4 + d * 1.12 * math.cos(a), GROUND - 52 + d * .9 * math.sin(a); L = [(x, y), (x + 5 * math.cos(a + .4), y + 5 * math.sin(a + .4)), (x + 10 * math.cos(a + .6), y + 9 * math.sin(a + .6))]
            f.glow(tube(L, (1.9, 1.1, .4), 16)[0] * (.7 if n % 3 else .48) * (~f.solid) * (Y < GROUND - 2), WATER)
    return f
HT = steps(BASE, dict(x=6, lean=13, sq=.96, fat=.94, eyes=.2, brow=-.6, jaw=.9, t=.1, near=((-5, -17), (-22, -18), (-40, -28), (-58, -28)), tall=((6, -44), (10, -72), (-8, -94)), back=((14, -34), (24, -60), (18, -82)), brow_=((-9, -66), (-20, -76), (-32, -82)), far=((8, -30), (22, -34), (33, -40), (38, -52)), drops=((-44, -66, 2.4), (-56, -50, 2.), (-24, -98, 2.2), (-10, -112, 1.6), (-66, -34, 1.8))), dict(x=12, lean=20, sq=.92, wide=1.03, fat=.90, eyes=.15, jaw=1., t=.2, near=((-5, -17), (-22, -22), (-40, -36), (-56, -44)), tall=((6, -44), (6, -72), (-16, -90)), drops=((-58, -70, 2.4), (-72, -44, 2.), (-38, -110, 2.2), (-22, -122, 1.6), (-80, -20, 1.8))), dict(x=10, lean=8, sq=.95, wide=1., fat=.92, eyes=.55, brow=.2, jaw=.4, t=.35, near=((-5, -17), (-20, -10), (-34, -20), (-40, -38)), tall=((6, -44), (19, -70), (24, -95)), back=((14, -34), (32, -54), (44, -72)), brow_=((-9, -66), (-12, -79), (-4, -88)), far=((8, -30), (25, -20), (34, -6), (45, -4)), drops=((-68, -46, 2.4), (-84, -14, 2.), (-50, -92, 2.2), (-34, -90, 1.6), (-88, -1, 1.8))),
    dict(x=6, lean=-2, sq=.98, fat=.95, eyes=.8, brow=1.2, jaw=.1, t=.5, near=((-5, -17), (-20, -8), (-37, -10), (-51, -25)), tall=((6, -44), (11, -72), (4, -98)), back=((14, -34), (26, -58), (26, -81)), drops=((-76, -1, 2.4), (-88, -1, 2.), (-58, -40, 2.2), (-42, -36, 1.6))), dict(x=3, lean=0, sq=1., fat=.97, near=BASE['near'], tall=BASE['tall'], back=BASE['back'], brow_=BASE['brow_'], far=BASE['far'], t=.7, jaw=0., drops=((-60, -1, 2.2), (-44, -1, 1.6))), dict(x=1, fat=.99, eyes=.9, brow=.9, t=.9, drops=()), None)
def hurt(i): return idle(0) if i == 6 else figure(**HT[i])
DT = steps(BASE, dict(HT[0]), dict(HT[1]), dict(x=8, lean=6, sq=1., fat=1., eyes=1.15, brow=-.8, jaw=1.2, t=.3, near=((-5, -17), (-23, -12), (-40, -20), (-50, -36)), tall=((6, -44), (17, -71), (18, -98)), back=((14, -34), (30, -56), (38, -76)), brow_=((-9, -66), (-14, -79), (-9, -89)), far=((8, -30), (25, -22), (36, -14), (48, -18)), pool=.3, dry=.08, drops=((-40, -60, 2.2), (-54, -30, 2.4), (44, -50, 2.), (30, -84, 1.8))), dict(lean=-3, fat=.96, dry=.26, pool=.6, eyes=1., jaw=.9, drops=((-48, -20, 2.2), (-62, -4, 2.4), (50, -22, 2.), (38, -44, 1.8)), t=.4), dict(lean=2, fat=.90, sq=.96, dry=.45, pool=.85, eyes=.8, jaw=.7, near=((-5, -17), (-21, -8), (-35, -5), (-45, -10)), tall=((6, -44), (19, -68), (27, -88)), back=((14, -34), (32, -50), (45, -60)), drops=((-52, -1, 2.2), (54, -1, 2.)), t=.5),
    dict(lean=-4, fat=.82, sq=.89, dry=.66, pool=1.05, eyes=.6, jaw=.55, near=((-5, -17), (-20, -6), (-33, -1), (-43, 0)), tall=((6, -44), (22, -62), (38, -68)), back=((14, -34), (33, -42), (48, -38)), brow_=((-9, -66), (-19, -75), (-30, -70)), far=((8, -30), (24, -18), (34, -4), (45, -1)), low=((16, -16), (31, -20), (44, -22)), drops=(), t=.6), dict(lean=-9, fat=.74, sq=.78, dry=.85, pool=1.1, eyes=.4, jaw=.4, tall=((6, -44), (24, -55), (41, -48)), back=((14, -34), (33, -36), (47, -22)), brow_=((-9, -66), (-23, -71), (-33, -60)), low=((16, -16), (31, -15), (44, -11)), t=.7), dict(lean=-14, fat=.67, sq=.66, wide=1.05, dry=1.1, pool=1., eyes=.25, tall=((6, -44), (25, -49), (42, -34)), t=.8), dict(lean=-17, fat=.62, sq=.57, wide=1.08, pool=.85, eyes=.12, jaw=.3, back=((14, -34), (32, -33), (47, -14))), dict(sq=.53, fat=.60, pool=.7, eyes=.05, lean=-18), dict(sq=.52, pool=.5, eyes=0.))
def death(i):
    f = figure(**DT[min(i, len(DT) - 1)])
    if i in (8, 9): dust(f, CX + 6, GROUND, 11, 46, .55 - .2 * (i - 8), 5, DRY[1:5], .2)
    f.gone = {11: .10, 12: .27, 13: .47, 14: .68, 15: .90, 16: 9}.get(i, 0); return f
CLIPS = dict(idle=(idle, 24), attack=(attack, 10), cast=(cast, 12), hurt=(hurt, 7), death=(death, 17)); STRIKES = dict(attack=[5]); VOICE, LIGHT, BITS = 'slime', WATER, MOSS
