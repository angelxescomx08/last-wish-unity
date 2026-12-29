"""Oso Mal Despertado: five months of sleep left, and somebody has sat down to make noise. He has come out with everything he had on."""
import kit; CANVAS = (300, 176, 182, 150); kit.canvas(*CANVAS)
from kit import *
FUR = ramp('1f1018', '45261f', '714630', '9e6c44', 'c89860', 'ecc890'); BLUE = ramp('10143a', '22307a', '3a55b0', '6488d8', 'a4c0f0'); CREAM = ramp('4a3e58', '988a94', 'd2c4b4', 'f2e8d4', 'fffdf4'); RED = ramp('3c0e1c', '8c2430', 'c84c40', 'ec8a62'); GOLD = ramp('5a3012', 'b87420', 'f0b83c', 'ffec90'); PAD = ramp('3a1a26', '8a4650', 'd08480', 'f8bca8'); NOSE = ramp('0e0a14', '2c2432', '70647c'); ICE = ramp('24407a', '4c86c2', '98d0ee', 'e2f8ff'); EYE = ramp('6a1c12', 'e06a3a', 'ffd8a8', 'fffdf4')
PALETTE = FUR + BLUE + CREAM + RED + GOLD + PAD + NOSE + ICE
#  he sits. head: place and turn; lids: how open the far and the near eye are; e, h, ha: elbow, wrist and turn of the near paw, op: its claws; e2, h2, ha2: the other; pil: the pillow (place, turn), hold: 1 he hugs it; f1, f2: near and far foot (place, turn); cap: how far its tip swings; bub: the bubble of his nose; quilt: how it hangs; cover: he goes back to bed; col: the column
BASE = dict(x=0., y=0., lean=0., sq=1., wide=1., head=(-13., -68., 0.), jaw=.1, lids=(.0, .30), brow=0., e=(9., -34.), h=(-14., -31.), ha=.1, op=0., back=0, e2=(-26., -42.), h2=(-34., -36.), ha2=.5, pil=(-27., -36., -.28), f1=(-24., -12., 0.), f2=(-41., -13., .1), cap=(0., 0.), bub=.55, quilt=0., cover=0., col=0., stars=0.)
def figure(**kw):
    p = dict(BASE); p.update(kw); f = Fig(); at = bend(p['x'], p['y'], p['lean'], p['sq'], p['wide'], tall=86, dip=.06); P = lambda *L: [at(q) for q in L]; ox, oy = at((8, -30))
    nap = .20 * (noise((X - ox) * .5, (Y - oy) * .26, 4) - .5); hair = lambda q, d: nap
    def quilt(pts, R=9., lo=0.):                                   # what is left of his bed: patches of whatever there was
        m = ring(pts); v = relief(m, R) + lo; f.part(m, RED, v, line=RED[0]); u, w = (X - ox) * .97 + (Y - oy) * .26 + 200, -(X - ox) * .26 + (Y - oy) * .97 + 200; a, b = np.floor(u / 10.5).astype(int), np.floor(w / 10.5).astype(int); k = (a * 3 + b * 5 + a * b) % 5
        for i, r in enumerate((RED, GOLD, CREAM, BLUE, FUR[1:])): f.ink(m & (k == i), r, v + (.0, .0, -.12, .12, .1)[i])
        s = m & ((u % 10.5 < 1.) | (w % 10.5 < 1.)); f.rgb[s] = RED[0]; d = m & (((u % 10.5 > 1.6) & (u % 10.5 < 2.6) & (w % 3 < 1.5)) | ((w % 10.5 > 1.6) & (w % 10.5 < 2.6) & (u % 3 < 1.5))); f.rgb[d] = CREAM[3]; return m
    def star(x, y, r):
        f.flat(((np.abs(X - x) < .8) & (np.abs(Y - y) < r) | (np.abs(Y - y) < .8) & (np.abs(X - x) < r)) & f.solid, GOLD[2]); f.flat((np.abs(X - x) < .6) & (np.abs(Y - y) < .6) & f.solid, GOLD[3])
    def paw(q, a, op, lo):                                         # a shovel with five nails
        K = lambda *L: [(q[0] + u * math.cos(a) - v * math.sin(a), min(GROUND, q[1] + u * math.sin(a) + v * math.cos(a))) for u, v in L]
        for k in range(4): z = -6.4 + k * 4.1; f.limb(K((-13, z), (-17 - 2 * op, z * (1 + .12 * op)), (-19 - 5 * op, z * (1 + .16 * op) + 1.6)), (2., 1.6, .5), CREAM, .06, n=14, line=FUR[0])
        f.form(K((6, -7.4), (-3, -9.6), (-11, -9.8), (-15.6, -6), (-16, 0), (-15.4, 5.6), (-10, 9), (-2, 9), (6, 7)), FUR, 6, lo, line=FUR[0], add=nap)
        for k in range(3): z = -4.4 + k * 4.2; f.stroke(K((-15, z), (-9.6, z + .3)), FUR[0], .6)
    def arm(s0, e, h, a, op, lo):
        A = P(s0, ((s0[0] + e[0]) / 2 + (e[1] - s0[1]) * .06, (s0[1] + e[1]) / 2 - (e[0] - s0[0]) * .06), e, ((e[0] + h[0]) / 2, (e[1] + h[1]) / 2 + 1), h); f.limb(A, (9, 9.4, 9.4, 8.4, 7.4), FUR, lo, hair, n=44, line=FUR[0]); paw(A[-1], a, op, lo + .05)
        S = [curve(A, t) for t in (0, .18, .36, .50)]; f.limb(S, (11, 11, 10.8, 11.6), BLUE, lo + .03, n=34); d = math.atan2(S[3][1] - S[2][1], S[3][0] - S[2][0]); n = (-math.sin(d), math.cos(d)); z = S[3]; f.stroke([(z[0] + n[0] * 10.6 + 1.5 * math.cos(d), z[1] + n[1] * 10.6 + 1.5 * math.sin(d)), (z[0] + 5 * math.cos(d), z[1] + 5 * math.sin(d)), (z[0] - n[0] * 10.6 + 1.5 * math.cos(d), z[1] - n[1] * 10.6 + 1.5 * math.sin(d))], GOLD[2], 1.1)
        for t, o in ((.12, -4), (.30, 4), (.20, 7)): z = curve(A, t); star(z[0] + n[0] * o, z[1] + n[1] * o, 2.)
    def foot(q, bunny, lo, hip):
        x, y = at(q[:2]); y = min(y, GROUND - 11.4); c, s = math.cos(q[2]), math.sin(q[2]); K = lambda *L: [(x + u * c - v * s, min(GROUND + .3, y + u * s + v * c)) for u, v in L]
        f.limb([at(hip), ((at(hip)[0] + x) / 2, (at(hip)[1] + y) / 2 - 1), (x + 5, y + 1)], (13, 12, 9.4), FUR, lo - .03, hair, n=34, line=FUR[0])
        if bunny:                                                  # one slipper. The other one he will look for in spring
            f.form(K((3, -10), (7, -19), (11, -20), (11, -12), (7, -6)), CREAM, 3, lo - .1, line=CREAM[0]); f.form(K((-4, -9), (-4, -20), (0, -23), (3.4, -18), (3, -8)), CREAM, 3, lo, line=CREAM[0]); f.form(K((-2, -10), (-1.6, -18), (.4, -19.6), (1.4, -16), (1, -9)), PAD, 2, .1, line=PAD[2])
            f.form(K((-9, 2), (-8, -7), (0, -11), (8, -8), (11, 2), (9, 10), (0, 12), (-7, 10)), CREAM, 7, lo + .02, .16, line=CREAM[0])
            for e in (-5, 2.6): z = K((e, -2))[0]; f.flat(np.hypot(X - z[0], (Y - z[1]) / 1.5) < 1.1, NOSE[0])
            f.form(K((-3.4, 1.4), (.6, 1.4), (-1.4, 4)), PAD, 2, .2, line=PAD[1]); f.stroke(K((-1.4, 4), (-1.4, 6.4)), CREAM[1], .5); f.stroke(K((-4.6, 6), (-1.4, 7.4), (2, 6)), CREAM[1], .5)
        else:
            for k in range(5): u = -2.4 + k * .56; f.orb(*K((1 + 8.8 * math.sin(u + .68), 1 - 11 * math.cos(u + .68)))[0], 2.9, 2.9, FUR, lo + .05, line=FUR[0])
            f.form(K((-8, 4), (-8, -5), (0, -9.6), (8, -6), (10, 3), (7, 10.6), (0, 12), (-6, 10)), FUR, 6, lo + .02, line=FUR[0], add=nap); f.form(K((-4.6, 4), (-4, 0), (1, -1.6), (6, 0), (6.4, 4), (3, 7.6), (-2, 7.6)), PAD, 4, lo, line=PAD[0])
            for a, b in ((-4.4, -4.6), (.4, -6.4), (5.4, -5)): z = K((a, b))[0]; f.orb(z[0], z[1], 1.9, 1.7, PAD, lo + .02, line=PAD[0])
    # the column: he asked for one, in his way
    c = p['col']
    if c > .02:
        x0, y0 = CX + 52, GROUND; hh = 104 * c; Q = lambda *L: [(x0 + a, y0 - b) for a, b in L]
        m = f.slab(Q((-12, 0), (-10.6, hh - 8), (10.6, hh - 8), (12, 0)), ICE, .62, .75); [f.stroke(Q((a * 1.1, 2), (a, hh - 9)), ICE[0 if a > 0 else 1], .7) for a in (-6, -1, 4, 8)]; f.stroke(Q((-8, 2), (-7.4, hh - 9)), ICE[3], .7)
        f.slab(Q((-15, hh - 8), (-15, hh - 2), (15, hh - 2), (15, hh - 8)), ICE, .7, .5); f.slab(Q((-14, 0), (-14, 6), (15, 6), (15, 0)), ICE, .6, .5)
        f.form(Q((-15, hh - 3), (-13, hh + 1), (-6, hh + 5), (3, hh + 6), (12, hh + 3), (16, hh - 3), (8, hh - 1), (2, hh - 4), (-6, hh - 1), (-10, hh - 5)), CREAM, 4, .12, line=ICE[1])
        for k in range(4): f.slab(Q((-10 + 6 * k, hh - 8), (-7 + 6 * k, hh - 8), (-8.4 + 6 * k, hh - 15 - 4 * (k % 2))), ICE, .9)
        f.stroke(Q((-9, hh * .62), (-3, hh * .56), (0, hh * .60), (6, hh * .50)), ICE[0], .7)
    ql = p['quilt']; quilt(P((-6, -62), (6, -72), (24, -70), (39, -57), (47, -38), (51 + 2 * ql, -20), (60 + 5 * ql, -3), (56 + 4 * ql, .5), (42, .5), (28, .5), (16, -30)), 9, .02)
    foot(p['f2'], 0, -.16, (0, -14))
    # an egg in a nightshirt: he and the shirt stopped agreeing in November
    b_ = ring(P((-19, -2), (-24, -16), (-24, -32), (-17, -48), (-7, -60), (6, -66), (20, -61), (31, -46), (36, -27), (35, -8), (27, .5), (4, .5), (-12, .5))); v = relief(b_, 15); f.part(b_, FUR, v + nap, line=FUR[0])
    f.form(P((-14, -4), (-17, -14), (-10, -20), (3, -20), (10, -12), (7, -3), (-4, -.5)), FUR, 9, .12, cut=b_, line=FUR[2], add=nap); z = at((-7, -11)); f.flat((np.abs(X - z[0]) < 1.3) & (np.abs(Y - z[1]) < 1.3), FUR[0])
    hem = [(-29, -20), (-22, -21.5), (-14, -20), (-6, -21.6), (3, -19.4), (12, -20.6), (21, -17), (30, -16.4), (41, -13)]; s_ = poly(P((-30, -30), (-30, -72), (44, -72), (44, -14)) + P(*hem[::-1])) & b_; f.ink(s_, BLUE, v + .03 + .07 * np.sin((X - ox) * .42 + (Y - oy) * .10)); f.stroke(P(*hem), GOLD[2], 1.2, b_); f.stroke(P(*[(a, c + 1.8) for a, c in hem]), FUR[0], .6, b_)
    for x, y, r in ((-16, -30, 2), (-9, -40, 2.6), (2, -29, 2.6), (14, -26, 2), (25, -30, 2.6), (21, -44, 2), (29, -20, 2), (8, -48, 2)): z = at((x, y)); star(z[0], z[1], r)
    z = at((-3, -33)); f.flat((np.hypot(X - z[0], Y - z[1]) < 3.2) & (np.hypot(X - z[0] - 1.6, Y - z[1] + .8) > 2.6) & b_, GOLD[2])
    if p['cover'] < .4: arm((-15, -51), p['e2'], p['h2'], p['ha2'], 0, -.2)
    # pillow
    px, py, r = p['pil']; pq = at((px, py)); py_ = min(pq[1], GROUND - 9); K = lambda *L: [(pq[0] + (u * math.cos(r) - w * math.sin(r)) * 1., min(GROUND + .3, py_ + u * math.sin(r) + w * math.cos(r))) + tuple(z) for u, w, *z in L]
    pm = f.form(K((-15, -11, 1), (-6, -8.6), (0, -10), (8, -8.6), (16, -11, 1), (14, -3), (15, 4), (17, 11, 1), (8, 9), (0, 10), (-7, 9), (-16, 11, 1), (-14, 3), (-14, -4)), CREAM, 8, .04, line=CREAM[0]); f.stroke(K((-13, -9), (-7, -5)), CREAM[1], .7); f.stroke(K((13, 9), (8, 5)), CREAM[1], .7); f.stroke(K((-12, 9), (-9, 4)), CREAM[1], .6); f.stroke(K((-3, -6), (0, -2), (6, -1)), CREAM[1], .6)
    cv = p['cover']
    if cv > .05: quilt([(CX - 27, GROUND + .4), (CX - 29, GROUND - 14 * cv), (CX - 22, GROUND - 30 * cv), (CX - 6, GROUND - 43 * cv), (CX + 14, GROUND - 47 * cv), (CX + 34, GROUND - 40 * cv), (CX + 48, GROUND - 22 * cv), (CX + 60, GROUND - 5 * cv), (CX + 62, GROUND + .4)], 13, .04)
    near = lambda: arm((13, -53), p['e'], p['h'], p['ha'], p['op'], .05)
    if p['back'] and cv < .4: near()
    # head
    hx_, hy_, r = p['head']; hq = at((hx_, hy_)); c_, s_ = math.cos(r), math.sin(r); K = lambda *L: [(hq[0] + u * c_ - w * s_, hq[1] + u * s_ + w * c_) + tuple(z) for u, w, *z in L]; j = p['jaw'] * 9
    for x, y, lo in ((-17, -15, -.12),): z = K((x, y))[0]; f.orb(z[0], z[1], 6, 6, FUR, lo, line=FUR[0]); f.orb(z[0] - .5, z[1] + 1, 3.2, 3.2, PAD, -.1, line=FUR[0])
    if j > 1.4: f.form(K((-22, 6), (-22, 10 + j), (-15, 13.6 + j * 1.05), (-6, 12 + j * .8), (0, 6)), FUR, 5, -.04, line=FUR[0], add=nap); f.flat(ring(K((-20, 5), (-19.6, 9 + j * .9), (-14, 11 + j), (-7, 9 + j * .7), (-4, 5))), PAD[0]); f.form(K((-17, 9 + j * .72), (-12, 7 + j * .6), (-7, 8 + j * .5), (-9, 9.6 + j * .8), (-14, 10.4 + j * .9)), PAD, 2, .2, line=PAD[1])
    h = f.form(K((-20, 2), (-19, -8), (-13, -15), (-3, -18), (8, -16), (16, -8), (18, 2), (17, 9, 1), (13, 9), (13, 14, 1), (7, 12.6), (2, 15, 1), (-4, 12), (-12, 10), (-18, 8)), FUR, 10, .05, line=FUR[0], add=nap)
    for a, b in (((6, 4), (9, 7)), ((10, 0), (13, 3)), ((4, 8), (6, 11)), ((8, -7), (11, -5))): f.stroke(K(a, b), FUR[1], .6)
    f.form(K((-11, -3), (-6, 1), (-5, 7), (-10, 10.6), (-19, 10.6), (-25, 7), (-26, 1), (-21, -3)), FUR, 6, .24, line=FUR[1], add=nap * .7)       # muzzle
    f.form(K((-28, -2), (-26, -5), (-20.4, -5), (-18.6, -2), (-22, 1.2), (-26, 1)), NOSE, 3, .04); f.flat(ring(K((-26, -3.6), (-23, -4), (-22.6, -3), (-25.4, -2.6))), NOSE[2])
    f.stroke(K((-23, 1.4), (-22.6, 5.4)), FUR[0], .6)
    if j <= 1.4: f.stroke(K((-25, 7.4 - .6 * p['brow']), (-22.6, 5.6), (-17, 8), (-10, 6.4 + 1.6 * p['brow'])), FUR[0], .9)
    else: f.teeth(K((-22, 8))[0], K((-8, 9))[0], 5, 3., CREAM, .95)
    if j <= 1.4 and p['bub'] > .02: z = K((-12, 8)); f.form(K((-13, 7.4), (-10.6, 7.4), (-10.8, 12), (-12, 14), (-13.2, 11.6)), ICE, 1.6, .34, line=FUR[1])       # he drools
    for e, w, o, sl in ((-15, 3., p['lids'][0], .3), (-3.6, 4.4, p['lids'][1], -.25)):
        z = K((e, -5.4))[0]; lid = (np.hypot((X - z[0]) / (w + 1.4), (Y - z[1]) / 4.6) < 1) & h
        f.ink(lid, FUR, .40 + .30 * (z[1] - Y) / 5); f.stroke(K((e - w, -1.6), (e, -.2), (e + w, -1.8)), FUR[1], .6)        # bags under his eyes
        if o > .06: f.eye(z[0], z[1] + 2.2 * (1 - min(1, o)), w, 3.6, EYE, o, sl * (.4 + p['brow']), FUR[0], look=(-1., .3), cut=h); f.flat((np.hypot(X - z[0] + 1.1, Y - z[1] - 1.8 * (1 - min(1, o))) < 1.15) & h, FUR[0]); f.stroke(K((e - w - .6, -5.6 - 2.6 * o + 1.6 * (1 - o)), (e, -6.6 - 2.4 * o + 2 * (1 - o)), (e + w + .6, -5.4 - 2.4 * o + 1.8 * (1 - o))), FUR[0], .8)
        else: f.stroke(K((e - w, -4.6), (e, -2.6), (e + w, -4.6)), FUR[0], .95)
        b = 1.6 * p['brow'] * (1 if e < -9 else -1); f.stroke(K((e - w, -11.4 - .4 * o - b * .7), (e + w * .8, -11.4 - .8 * o + b * .7)), FUR[1], 1.4)
    # the cap, with its pompon
    cx, cy = p['cap']; C = K((-4, -20), (8, -25), (19 + .4 * cx, -21 + .3 * cy), (26 + cx, -8 + cy)); f.limb(C, (9, 7.6, 5.2, 2.6), BLUE, .03, lambda q, d: .06 * np.sin(q * 34), n=54)
    for t, o in ((.24, -3), (.42, 2), (.62, -1)): z = curve(C, t); star(z[0], z[1] + o, 2.)
    f.limb(K((-17, -11), (-10, -16.6), (0, -18.4), (9, -16.4), (15, -11)), (3.6, 3.9, 4., 3.9, 3.6), CREAM, .06, lambda q, d: .3 * (noise(X * .6, Y * .6, 5) - .5), n=44, line=CREAM[0])
    z = C[-1]; f.orb(z[0] + .4, z[1] + 3, 5, 5, CREAM, .08, tex=.6, seed=2, line=CREAM[0])
    z = K((11, -15))[0]; f.orb(z[0], z[1], 6.6, 6.4, FUR, .08, line=FUR[0]); f.orb(z[0] - .8, z[1] + 1, 3.6, 3.6, PAD, .06, line=FUR[0])
    if not p['back'] and cv < .4: near()
    if cv < .4: foot(p['f1'], 1, .04, (14, -13))
    b = p['bub']
    if b > .02: z = K((-27, 0))[0]; q = 1.5 + 8 * b; x, y = z[0] - q * .75, z[1] + q * .55; m = np.hypot(X - x, Y - y) < q; f.flat(m, ICE[1]); f.flat(np.hypot(X - x, Y - y) < q - 1.1, ICE[2]); f.flat(m & (np.hypot(X - x + q * .3, Y - y + q * .3) > q * .92) & (np.hypot(X - x, Y - y) < q - 1.1), ICE[1]); f.flat(np.hypot(X - x + q * .4, Y - y + q * .4) < max(.8, q * .2), ICE[3])
    f.p = p; return f
def zed(f, x, y, n, k=1.):                                        # a snore
    x, y = round(x), round(y); a, b = X - .5 - x, Y - .5 - y; f.glow(np.where((a >= 0) & (a <= n) & (b >= 0) & (b <= n) & ((b < 1) | (b > n - 1) | (np.abs(a + b - n) < .6)), .8 * k, 0), FROST)
def snore(f, x, y, t, k=1.):
    for j in range(3):
        u = (t + j / 3) % 1
        if .05 < u < .92: zed(f, CX + x - 14 * u - 3 * math.sin(tau * u), GROUND + y - 30 * u, 2 + int(3.4 * u), k * (1 if u < .7 else .55))
def idle(i):
    t = i / 24; b = -math.cos(tau * t); l, l2, l3 = (math.sin(tau * (t - k)) for k in (.1, .22, .36)); up = {15: .5, 16: 1., 17: 1., 18: 1., 19: .8, 20: .35}.get(i, 0)          # the bubble bursts, he looks for the culprit with one eye, and it can wait
    f = figure(sq=1 + .013 * b, wide=1 + .006 * b, lean=.7 * l, head=(-13 + .5 * l + .8 * up, -68 - 1.1 * b + 1.6 * l2 * (1 - up) - 1.6 * up, -.03 * l2 + .05 * up), bub=max(0, .55 + .045 * i) if i < 14 else {14: 1.2, 21: .08, 22: .25, 23: .42}.get(i, 0), lids=(0. + .25 * (i in (17, 18)), .30 + .62 * up - .24 * (1 - up) * (6 < i < 14)), brow=.9 * up, cap=(1.8 * l3, 1.4 * l2), quilt=.5 * l3,
        h=(-14 - .5 * l, -31 - .9 * b), e=(9, -34 - .6 * b), h2=(-34, -36 - .8 * b), pil=(-27, -36 - .8 * b, -.28 + .02 * l2), f1=(-24, -12, .05 * l3 - .12 * up), f2=(-41, -13, .1 + .06 * l2))
    if i == 15: z = (CX - 48, GROUND - 66); sparks(f, [(z[0] + 11 * math.cos(k), z[1] + 11 * math.sin(k), .9) for k in range(7)], FROST)
    if not up: snore(f, -20, -90, t * 1 , 1.)
    return f
AT = steps(BASE, None, dict(bub=0., lids=(.35, .9), brow=.7, lean=3, head=(-12, -70, .06), cap=(2, -2), h=(-12, -34), ha=.3), dict(lean=8, sq=.97, head=(-9, -70, .10), lids=(.8, 1.), brow=1., jaw=.45, back=1, e=(27, -57), h=(20, -78), ha=1.6, op=1., cap=(4, 4), f1=(-25, -14, .2), f2=(-42, -16, .3)), dict(lean=14, sq=1.04, head=(-7, -71, .2), jaw=1.05, lids=(1., 1.1), e=(28, -72), h=(22, -96), ha=1.85, op=1.2, cap=(7, 7), quilt=-1, f1=(-24, -18, .35), f2=(-40, -21, .45)),
    dict(x=-24, y=15, lean=-10, sq=1.05, head=(-15, -72, .02), jaw=1.15, e=(3, -78), h=(-20, -92), ha=1.0, op=1.3, cap=(10, -12), quilt=2., f1=(-26, -17, .5), f2=(-42, -20, .6), pil=(-24, -40, -.1)), dict(x=-44, y=0, lean=-22, sq=.87, wide=1.06, head=(-18, -73, -.10), jaw=.8, lids=(.9, 1.1), back=0, e=(-12, -37), h=(-46, -28), ha=-.35, op=1.4, cap=(-6, 9), quilt=2.4, f1=(-20, -13, .2), f2=(-36, -14, .3), pil=(-22, -30, .2)), dict(sq=.90, lean=-20, jaw=.35, lids=(.5, .7), brow=.5, h=(-44, -26), op=.8, cap=(2, 3), quilt=1.), dict(x=-33, y=0, lean=-12, sq=.95, wide=1.03, lids=(.1, .45), brow=.1, jaw=.15, head=(-14, -68, -.08), e=(-6, -42), h=(-32, -34), ha=-.1, op=.4, cap=(3, 0), quilt=-1), dict(x=-18, y=5, lean=-4, sq=1., wide=1., lids=(0., .3), head=(-13, -69, -.02), e=(4, -38), h=(-22, -32), ha=0., op=.1, cap=(-2, -5), pil=(-26, -35, -.1), f1=(-24, -14, .1), f2=(-41, -16, .2)), dict(new=1, x=-6, lean=-1, sq=.98, lids=(0., .2), bub=.2, cap=(-1, 2)))
def claws(f, *a):                                                 # four lines in the air, never over him
    lit, light = f.lit.copy(), f.light.copy(); sweep(f, *a); f.lit = np.where(f.solid, lit, f.lit); f.light = np.where(f.solid[..., None], light, f.light)
def attack(i):
    f = idle(0) if i == 0 else figure(**AT[i])
    if i == 4: dust(f, CX + 6, GROUND - 2, 8, 34, .9, 2, CREAM[1:]); [claws(f, CX - 30, GROUND - 62, 58 - 5 * k, 5.2, 3.6, 4, .9) for k in range(4)]
    if i == 5: [claws(f, CX - 56, GROUND - 52, 66 - 6 * k, 4.7, 2.9, 4, .9) for k in range(4)]; f.glow(blast(CX - 110, GROUND - 14, 20, 1., 3, .9) * (~f.solid), FROST); dust(f, CX - 78, GROUND - 1, 11, 46, 1.1, 3, CREAM[1:]); sparks(f, [(CX - 110 + 27 * math.cos(k * .9 + 3.4), GROUND - 16 + 22 * math.sin(k * .9 + 3.4), 1.2) for k in range(5)], FROST)
    if i == 6: dust(f, CX - 78, GROUND - 2, 9, 50, .7, 3, CREAM[1:])
    return f
BLISS = dict(lids=(0., 0.), brow=-.9, jaw=.42, bub=0.)
CT = steps(BASE, None, dict(bub=0., lids=(.2, .7), brow=.4, lean=-3, head=(-14, -68, -.10), back=1, e=(31, -50), h=(25, -66), ha=2.2, op=.6, cap=(-3, 2)), dict(lean=-5, head=(-13, -69, .12), lids=(.5, .9), brow=.6, e=(32, -58), h=(27, -74), ha=2.5, jaw=.2, col=.38, cap=(3, -3)), dict(lean=2, back=0, lids=(.4, .6), brow=-.2, e=(9, -34), h=(-14, -31), ha=.1, op=0., col=.85, jaw=.15), dict(BLISS, lean=11, sq=1.07, wide=.97, head=(-9, -70, .22), col=1., cap=(5, 5), f1=(-25, -16, .3), f2=(-42, -18, .4)), dict(sq=.92, wide=1.03, head=(-10, -68, .26), cap=(4, -8), f1=(-26, -12, .1), f2=(-43, -13, .1)), dict(sq=1.08, wide=.97, head=(-8, -70, .18), jaw=.55, cap=(6, 6), f1=(-25, -17, .35), f2=(-42, -19, .45)), dict(sq=.92, wide=1.03, head=(-10, -68, .26), cap=(4, -8), f1=(-26, -12, .1), f2=(-43, -13, .1)), dict(sq=1.05, wide=.98, head=(-9, -70, .20), jaw=.4, cap=(5, 4), f1=(-25, -15, .3), f2=(-42, -17, .3)), dict(new=1, lean=4, lids=(0., 0.), brow=-.5, jaw=.15, bub=0., col=.6, head=(-12, -68, .05)), dict(new=1, lean=1, lids=(0., .15), bub=.25, col=.18), None)
def cast(i):
    if i in (0, 11): return idle(0)
    f = figure(**CT[i])
    if i in (2, 3, 9, 10): dust(f, CX + 52, GROUND - 1, 7, 20, .9 if i < 9 else .6, 4, CREAM[1:])
    if 4 <= i <= 8:
        e = np.hypot((X - CX - 50) / 26, (Y - GROUND + 58) / 66); f.glow(np.where(~f.solid & (Y < GROUND), np.clip(1.1 - e, 0, 1) * (.42 if i % 2 else .32), 0), FROST)
        sparks(f, [(CX + 40 + (k * 11 + i * 5) % 34, GROUND - 20 - (k * 23 + i * 17) % 92, 1.2 if (k + i) % 2 else .8) for k in range(9)], FROST)
    return f
OUCH = dict(lids=(1.15, 1.2), brow=-.9, bub=0., op=1.)
HT = steps(BASE, dict(OUCH, x=8, lean=15, sq=.98, head=(-8, -71, .32), jaw=1.05, back=1, e=(29, -64), h=(33, -82), ha=2.1, e2=(-30, -52), h2=(-40, -62), ha2=1.3, pil=(-40, -62, .5), cap=(9, -22), quilt=2, f1=(-24, -22, .5), f2=(-40, -26, .6)), dict(x=14, lean=20, sq=.95, head=(-5, -71, .45), h=(38, -84), ha=2.4, pil=(-50, -72, 1.1), cap=(12, -26), f1=(-22, -26, .7), f2=(-38, -31, .8)), dict(x=12, lean=8, sq=.95, wide=1.03, head=(-11, -68, .10), jaw=.5, lids=(.8, 1.1), back=0, e=(9, -36), h=(-15, -36), ha=.3, e2=(-26, -42), h2=(-36, -40), ha2=.6, pil=(-40, -44, .5), cap=(-4, 6), quilt=-1, f1=(-24, -13, .1), f2=(-41, -14, .2)), dict(x=8, lean=2, sq=.97, wide=1., head=(-13, -68, -.05), jaw=.15, lids=(.7, 1.), brow=1., e=(9, -34), h=(-14, -34), ha=.2, op=.4, e2=(-26, -42), h2=(-34, -38), ha2=.5, pil=(-30, -38, 0.), cap=(3, -3), quilt=1), dict(new=1, x=4, lids=(.2, .6), brow=.5, bub=0., cap=(-2, 2)), dict(new=1, x=1, lids=(0., .35), bub=.2, cap=(1, 0)), None)
def hurt(i): return idle(0) if i == 6 else figure(**HT[i])
DT = steps(BASE, dict(HT[0]), dict(HT[1]), dict(HT[2], lids=(.5, .7), brow=-.4, jaw=.3), dict(new=1, x=8, lean=6, sq=1.03, head=(-10, -71, .28), jaw=.9, lids=(0., .15), brow=-.6, bub=0., back=1, e=(28, -66), h=(24, -86), ha=1.9, op=.7, cap=(5, 5)), dict(lean=9, sq=1.07, head=(-8, -72, .40), jaw=1.3, lids=(0., 0.), h=(23, -92), op=1.2, cap=(8, 8), f1=(-25, -18, .4), f2=(-42, -20, .5)), dict(new=1, x=5, lean=1, sq=.98, head=(-13, -67, 0.), lids=(0., .12), brow=-.6, jaw=.15, bub=0., cap=(-3, 3)), dict(new=1, x=2, lean=-9, sq=.86, wide=1.04, head=(-17, -66, -.16), lids=(0., 0.), brow=-.6, bub=.1, cap=(2, -2), pil=(-29, -30, -.1), h=(-16, -30)), dict(new=1, x=0, lean=-8, sq=.68, wide=1.06, head=(-26, -52, -.2), lids=(0., 0.), brow=-.7, bub=.25, cover=.62, pil=(-34, -12, 0.), cap=(4, 3), f2=(-20, -11, 0.)), dict(lean=-4, sq=.52, head=(-29, -48, -.16), cover=.88, bub=.4, cap=(6, 1)), dict(sq=.48, head=(-30, -48, -.14), cover=1., bub=.6), dict(bub=.85, cover=1.03), dict(bub=1.05, cover=1.01))
def death(i):
    f = figure(**DT[min(i, len(DT) - 1)])
    if i in (7, 8): dust(f, CX + 6, GROUND - 1, 9, 52, .7, 4, CREAM[1:])
    if i >= 8: snore(f, -34, -52, .1 + (i - 8) * .1)
    f.gone = {11: .10, 12: .27, 13: .47, 14: .68, 15: .90, 16: 9}.get(i, 0); return f
CLIPS = dict(idle=(idle, 24), attack=(attack, 10), cast=(cast, 12), hurt=(hurt, 7), death=(death, 17)); STRIKES = dict(attack=[5]); VOICE, LIGHT, BITS = 'troll', FROST, FUR
