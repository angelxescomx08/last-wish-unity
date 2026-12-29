"""Monstruo del Armario: he was the right size once, like everybody. Now half of him sleeps outside, and the braces do not let him sleep either."""
import kit; CANVAS = (324, 160, 196, 140); kit.canvas(*CANVAS)
from kit import *
SHAG = ramp('2c1420', '64321e', 'a5662a', 'dca038', 'f8d668', 'fff4ae'); BLUE = ramp('1a2444', '3a5684', '6c96bc', 'a8d0de', 'e8f8f4'); DARK = ramp('0a0818', '1c1636', '342a58', '574884'); MAUVE = ramp('3c1c4c', '7c3c84', 'c06cae', 'f4b0d4'); TEETH = ramp('8a7478', 'e0d2b8', 'fffbe8'); STEEL = ramp('3a4664', '8ea8c4', 'e8f8ff'); TONG = ramp('123a5c', '2274a4', '5cc0d8'); TED = ramp('4a1e1e', '98482c', 'd8844c', 'f8c890')
GLIM = ramp('0c4a4c', '1ea48c', '7cf0b4', 'e4ffd8', 'ffffff')
WIDE, TALL = .95, .91                                             # the wardrobe of a room with a low ceiling
PALETTE = SHAG + BLUE + DARK + MAUVE + TEETH + STEEL + TONG + TED
#  ward: how the wardrobe is moved and tips; door: how open, in turns of the hinge (0 shut, 1 flat against the side); sh: his shoulders, where he comes out, and how thick; head: middle, turn; near, far: elbow, hand and turn of the hand; jaw; eyes; look; k: his size; inn: 1 he is inside; tail; foot: toes that move; ted: the bear on top; hook: the hanger that got stuck on him
BASE = dict(ward=(0., 0., 0.), door=.70, sh=(8., -45., 21.), head=(-21., -47., 0.), near=((-3., -17.), (-28., -4.), 0.), far=((-11., -83.), (3., -92.), 0.), jaw=.12, eyes=1., lid=.22, look=(-1.4, .4), brow=0., k=1., inn=0., tail=0., foot=0., ted=(0., 0., 0.), hook=0., fluff=(), hide=0, glow=0., many=0.)
def figure(**kw):
    p = dict(BASE); p.update(kw); f = Fig(); wx, wy, wr = p['ward']; Wa = about((24, 0), wr, (wx, wy)); Q = lambda *L: [(CX + WIDE * x, min(GROUND + .6, GROUND + TALL * y)) + tuple(z) for x, y, *z in (Wa(q) for q in L)]; G = lambda *L: [(CX + WIDE * q[0], min(GROUND + .6, GROUND + TALL * q[1])) + tuple(q[2:]) for q in L]; k = p['k']
    def shag(pts, R, lo, n=34, L=4., cut=None, seed=0, down=.6):  # a mass with its hair standing out all round
        P = []; m0 = len(pts); cl = [curve(list(pts) + [pts[0]], j / n) for j in range(n)]; cx, cy = sum(q[0] for q in pts) / m0, sum(q[1] for q in pts) / m0
        for j, q in enumerate(cl):
            a, b = cl[j - 1], cl[(j + 1) % n]; d = math.hypot(b[0] - a[0], b[1] - a[1]) or 1; nx, ny = (b[1] - a[1]) / d, -(b[0] - a[0]) / d; s = 1 if nx * (q[0] - cx) + ny * (q[1] - cy) > 0 else -1; h = L * (.7 + .5 * ((j * 7 + seed) % 5) / 4) * (1 if j % 2 else -.05)
            P.append((q[0] + s * nx * h + (.5 * h if j % 2 else 0), q[1] + s * ny * h + (down * h if j % 2 else 0)))
        m = poly(P)
        if cut is not None: m &= cut
        f.part(m, SHAG, relief(m, R) + lo + .16 * (noise(X * .16 + seed, Y * .34, 8) - .5)); return m
    def lock(x, y, a, L, c, m): f.stroke([(x, y), (x + math.cos(a) * L * .5 + 1, y + math.sin(a) * L * .5), (x + math.cos(a) * L, y + math.sin(a) * L)], c, .55, m)
    def paw(q, r, lo, hold=False):                                # four fat fingers, a nail in each one
        x, y = q; c, s = math.cos(r), math.sin(r); K = lambda *L: [(x + (u * c - v * s) * k, min(GROUND + .6, y + (u * s + v * c) * k)) + tuple(z) for u, v, *z in L]
        for j in range(4):
            v = -6.4 + 4.3 * j; e = 12.6 - abs(j - 1.4) * 1.5; f.limb(K((-2, v * .8), (e * .55, v - (1.6 if hold else 1)), (e, v + (2.6 if hold else .6))), (3.6 * k, 3.3 * k, 2.5 * k), SHAG, .10 + lo - .03 * j, n=18); f.form(K((e - .6, v - 1.6 + (2.4 if hold else 0)), (e + 4.6, v + .8 + (4.6 if hold else .6), 1), (e - .8, v + 2 + (2.4 if hold else 0))), MAUVE, 1.6, .24, line=SHAG[0])
        f.form(K((-8, -6), (0, -8), (5, -6), (6, 1), (5, 7), (-2, 8.6), (-8, 6)), SHAG, 5, .06 + lo)
        for v in (-4, 0, 4): f.stroke(K((-5, v), (-.6, v + 1.6)), SHAG[1], .5)
    def arm(L, a, lo, hold):
        a = G(a)[0]; e, w = G(*L[:2]); mid = ((a[0] + e[0]) / 2, (a[1] + e[1]) / 2); wd = (10 * k, 9 * k, 7.4 * k, 6.4 * k); C = [curve([a, mid, e, w], t) for t in np.linspace(0, 1, 11)]; side = [[], []]
        for j, q in enumerate(C):
            b0, b1 = C[max(0, j - 1)], C[min(10, j + 1)]; d = math.hypot(b1[0] - b0[0], b1[1] - b0[1]) or 1; nx, ny = -(b1[1] - b0[1]) / d, (b1[0] - b0[0]) / d; u = np.interp(j / 10, (0, .33, .66, 1), wd)
            for i, sg in ((0, 1), (1, -1)): side[i].append((q[0] + nx * u * sg, q[1] + ny * u * sg))
        m = shag(side[0] + side[1][::-1], 7, lo, 40, 3.2 * k, seed=3)
        for j in (2, 4, 6, 8): q = C[j]; lock(q[0] - 3, q[1] - 2, 1.2, 5, SHAG[1], m); lock(q[0] + 2, q[1] + 1, 1.3, 4, SHAG[4], m)
        paw(w, L[2] + math.atan2(w[1] - e[1], w[0] - e[0]), lo + .04, hold)
    # wardrobe, for somebody of six
    for x in (7, 36, 47): q = Q((x, -2.6))[0]; f.orb(q[0], q[1], 3.4, 3., BLUE, -.2)
    f.slab(Q((41, -92), (51, -88.6), (51, -6), (41, -4)), BLUE, .30, 0, .12)
    for a, b in (((45, -88), (45, -8)), ((48, -88), (48, -8))): f.stroke(Q(a, b), BLUE[0], .5)
    f.flat(ring(Q((43, -33), (46, -41), (50, -36), (51, -27), (48, -20), (44, -23))) & f.solid, DARK[0]); t = p['tail']
    if k > .5: f.limb(Q((45, -30), (54, -27)) + G((63 + wx + t, -19), (68 + wx + 3 * t, -28 - 2 * t), (62 + wx + 4 * t, -34 - 3 * t)), (4.6, 5, 4.2, 3.6, 2.), SHAG, -.04, lambda q, d: -.4 * (np.sin(q * 26) > .55), n=60)
    fr = f.slab(Q((2, -92), (41, -92), (41, -4), (2, -4)), BLUE, .70, .10, .14); f.stroke(Q((3.4, -90), (3.4, -6)), BLUE[4], .5)
    op = f.slab(Q((6, -88), (38, -88), (38, -19), (6, -19)), DARK, .16, 0, .1); f.stroke(Q((6, -83.6), (38, -83.6)), STEEL[1], .8)
    for x, c, w in ((31, MAUVE, 7), (24, TONG, 6)): f.form(Q((x - 2, -82), (x + 2, -82), (x + w, -76), (x + w * .8, -54), (x - w * .8, -54), (x - w, -76)), c, 3, -.22, cut=op)
    if p['glow']: z = Q((22, -54))[0]; f.glow(np.where(op & ~grow(~op), p['glow'] * np.clip(.02 + .62 * (np.hypot((X - z[0]) / 17, (Y - z[1]) / 36) - .62) + .10 * noise(X * .3, Y * .14, 4), 0, .44), 0), GLIM)
    f.slab(Q((6, -16.6), (38, -16.6), (38, -6.4), (6, -6.4)), BLUE, .56, .1, .2, line=BLUE[0]); q = Q((33, -11.6))[0]; f.orb(q[0], q[1], 1.8, 1.8, MAUVE, .2)
    f.form(Q((-1.6, -97), (12, -98), (30, -97.4), (44, -98), (55, -93.6), (55, -89.6), (44, -91.6), (30, -91), (12, -91.6), (-1.6, -91)), BLUE, 3, .10); f.stroke(Q((-1, -95.6), (20, -96), (43, -96)), BLUE[4], .5)
    # the bear on top, that knows everything
    tx, ty, tr = p['ted']; T = about((31, -97), tr, (tx, ty)); B = lambda *L: Q(*[T(q) for q in L])
    for x, y, r, lo in ((27.4, -98.6, 2.6, 0), (35.4, -98.6, 2.6, -.1), (31.4, -101.4, 4.4, 0), (27, -112, 2.2, .1), (34.8, -112.2, 2.2, 0), (31, -108.6, 4.7, .08)): q = B((x, y))[0]; f.orb(q[0], q[1], r, r * .96, TED, lo)
    q = B((28.8, -107.2))[0]; f.orb(q[0], q[1], 2., 1.6, TED, .4, line=TED[1]); f.flat(np.hypot(X - q[0] + .8, Y - q[1] + .5) < .8, DARK[0]); [f.flat(np.hypot(X - z[0], Y - z[1]) < .85, DARK[0]) for z in B((28.4, -110), (32.4, -110))]
    # the foot that went through the drawer
    if k > .5:
        z = p['foot']; q = Q((15, -5))[0]; f.form([(q[0] - 8, q[1] - 6.6), (q[0], q[1] - 9), (q[0] + 9, q[1] - 7), (q[0] + 10, q[1] + 3), (q[0], q[1] + 5), (q[0] - 10, q[1] + 4)], SHAG, 5, .02, .2)
        for j in range(4): u = q[0] - 9.4 + 5 * j; f.orb(u, min(GROUND - 2.4, q[1] + 1.6 - z * (j % 2)), 3.3, 3.1, SHAG, .10); f.form([(u - 1.7, q[1] + 1 - z * (j % 2)), (u + 1.7, q[1] + 1 - z * (j % 2)), (u + .6, min(GROUND + .5, q[1] + 5 - z * (j % 2)))], MAUVE, 1.4, .2, line=SHAG[0])
    side = op | (X < Q((6, -50))[0][0] + (Y - GROUND + 50) * 0)
    if not p['hide']:
        cut = side if k > .5 else op
        if p['inn']: cut = op
        sx, sy, sr = p['sh']; S = G((sx, sy))[0]; h0 = G(p['head'][:2])[0]; r = p['head'][2]
        if k > .5 and p['far'] and not p['inn']: arm(p['far'], (sx - 4, sy - 8), -.10, True)
        xr = S[0] + 25 * k if k < .5 or p['inn'] else max(S[0] + 25 * k, CX + wx + 30); m = shag([(xr, S[1] - sr * .9), (S[0] + 6, S[1] - sr), (S[0] - 12 * k, S[1] - sr * .8), (S[0] - sr, S[1]), (S[0] - 13 * k, S[1] + sr * .9), (S[0] + 4, S[1] + sr * 1.1), (xr + 2, S[1] + sr)], 11, .0, 38, 4.4 * k, cut, 1)
        for x, y in ((-10, -12), (-2, -15), (6, -10), (-6, 2), (3, 6), (12, -2), (-12, 9), (8, 14), (16, 8)): lock(S[0] + x * k, S[1] + y * k, 1.3, 6 * k, SHAG[4 if y < -5 else 1], m)
        if xr > S[0] + 30: [lock(S[0] + 24 + 8.5 * j, S[1] - 11 + (j * 13) % 25, 1.3, 6, SHAG[4 if j % 2 else 1], m) for j in range(int((xr - S[0] - 24) / 8.5) + 1)]
        # the head: as wide as the door, all grin
        c, s = math.cos(r), math.sin(r); K = lambda *L: [(h0[0] + (u * c - v * s) * k, min(GROUND + .6, h0[1] + (u * s + v * c) * k)) + tuple(z) for u, v, *z in L]; j = p['jaw']; hc = cut if p['inn'] or k < .5 else None
        for x, lo in ((-15, -.1), (17, 0)): f.form(K((x - 3.6, -10), (x - 5 + (4 if x > 0 else -2), -18), (x + (9 if x > 0 else -7), -21 - p['brow'], 1), (x + 5, -13), (x + 4, -8)), SHAG, 3, lo, .2, cut=hc); f.form(K((x - 1, -12), (x + (5 if x > 0 else -4), -18, 1), (x + 3, -11)), MAUVE, 2, .0, cut=hc, line=SHAG[1])
        if j > .02: f.form(K((-19, 8), (-20, 13 + 9 * j), (-10, 18 + 14 * j), (5, 18 + 14 * j), (17, 13 + 9 * j), (19, 6)), SHAG, 6, -.04, .2, cut=hc); mm = ring(K((-17.6, 5), (-17, 11 + 9 * j), (-8, 14 + 13 * j), (5, 14 + 13 * j), (14.6, 10.6 + 9 * j), (16.6, 4))) & (f.solid if hc is None else hc); f.flat(mm, DARK[0])
        else: mm = None
        if j > .25: f.form(K((-9, 13 + 11 * j), (-10, 9 + 8 * j), (-2, 7 + 7 * j), (7, 9 + 8 * j), (6, 14 + 11 * j)), TONG, 4, .12, cut=mm, line=DARK[0]); f.stroke(K((-1.6, 9 + 7 * j), (-1.6, 13 + 10 * j)), TONG[0], .6, mm)
        hm = shag(K((-21, 4), (-23, -4), (-17, -13), (-6, -17), (7, -17), (18, -12), (23, -3), (21, 6), (11, 8.6), (-1, 9), (-13, 8.6)), 10, .07, 40, 3.6 * k, hc, 2)
        for x, y in ((-10, -12), (-1, -14), (8, -12), (15, -6), (-17, -5), (18, 1)): q = K((x, y))[0]; lock(q[0], q[1], 1.4, 5 * k, SHAG[5 if y < -10 else 1], hm)
        for x, y, w in ((12, -9, 3), (17, -2, 2), (7, -13.4, 1.8)): q = K((x, y))[0]; z = (np.hypot((X - q[0]) / 1.2, Y - q[1]) < w * k) & hm; f.ink(z, MAUVE, .42 - .03 * (Y - q[1]), .5)
        # teeth, and the bill of the dentist
        TT = ((-15.6, 5.6, 3.8), (-11, 7.4, 4.6), (-6.2, 8, 3.8), (-1.4, 7.6, 5.), (3.6, 7.4, 4.), (8.4, 6.8, 4.8), (12.8, 5.2, 3.6))
        f.stroke(K((-19, 3.6), (-12, 6.6), (-2, 7.4), (8, 6.4), (18, 2.6)), SHAG[0], 1.1 * k)
        for x, y, h in TT: f.form(K((x - 2.2, y - 1.6), (x + 2.2, y - 1.6), (x + 1.9, y + h * .8), (x, y + h), (x - 1.9, y + h * .8)), TEETH, 1.4, .36, cut=hc, line=SHAG[0])
        f.stroke(K(*[(x, y + 1.9) for x, y, _ in TT]), STEEL[0], .55); [f.flat((np.abs(X - q[0]) < 1.1 * k) & (np.abs(Y - q[1]) < 1. * k) & hm | (np.abs(X - q[0]) < 1.1 * k) & (np.abs(Y - q[1]) < 1. * k) & f.solid & (hc if hc is not None else f.solid), STEEL[1]) for q in K(*[(x, y + 1.9) for x, y, _ in TT])]
        if j > .1:
            for x, h in ((-12, 5), (-4, 6.4), (5, 5), (11, 4)): y = 12.6 + 11.6 * j - abs(x + 1) * .22; f.form(K((x - 2, y + 1), (x + 2, y + 1), (x + 1.6, y - h * .8), (x, y - h), (x - 1.6, y - h * .8)), TEETH, 1.4, .2, cut=mm, line=DARK[0])
        # nose and eyes: the eyes are what one remembers
        f.form(K((-7, -2), (-4.6, -5), (0, -5.4), (2.6, -2.4), (.6, 1), (-4.6, 1.4)), MAUVE, 3, .10, cut=hc); q = K((-3.6, -3.4))[0]; f.stroke([(q[0] - .8, q[1]), (q[0] + 1, q[1] - .3)], MAUVE[3], .5)
        for x, w, sg in ((-12.6, 5., 1), (6.4, 6.4, -1)): eyeball(f, p, K((x, -6.4))[0], w * k, sg, hc)
        # the hanger: it has been there since the winter he stretched
        h_ = p['hook']; a = K((-3, -17))[0]; H_ = about((0, 0), .10 + h_, a); L = [H_(q) for q in ((-13 * k, 1.6 * k), (0, -5 * k), (13 * k, 2.4 * k), (0, 2. * k), (-13 * k, 1.6 * k))]
        if k > .5 and not p['inn']: f.limb(L[:3], (1.3, 1.6, 1.3), TED, .14, n=40); f.limb([L[0], L[2]], (1., 1.), TED, -.04, n=30); f.limb([H_(q) for q in ((0, -5), (.4, -10), (-3.6, -12), (-4.4, -16), (-.4, -18.4), (3, -16))], (.9,) * 6, STEEL, .2, n=50)
        if p['near'] and not p['inn'] and k > .5: arm(p['near'], (sx - 2, sy + 8), .06, False)
    if p['many']:                                                 # nobody knows how many of them there are when the light is out
        for x, y, w in ((12, -78, 2.4), (27, -80, 1.8), (33, -70, 2.2), (18, -68, 3.), (11, -57, 1.8), (28, -58, 2.6), (20, -48, 2.2), (34, -46, 1.6), (12, -40, 2.6), (27, -37, 2.), (18, -29, 1.8), (32, -27, 2.4)):
            for d in (-1, 1): q = Q((x + d * w * 1.25, y))[0]; e = (np.hypot(X - q[0], (Y - q[1]) / max(.2, p['many'])) < w * 1.2) & op; f.glow(np.where(e, .95, 0), GLIM); f.flat(e & (np.hypot(X - q[0] - w * .3 * p['look'][0], Y - q[1] - w * .2 * p['look'][1]) < w * .45), DARK[0])
    door(f, p, Q)
    for x, y, z in p['fluff']: f.form([(CX + x - z, GROUND + y), (CX + x, GROUND + y - z), (CX + x + z * 1.3, GROUND + y - z * .4, 1), (CX + x + z * .3, GROUND + y + z * .8)] if y < -2 else [(CX + x - z, GROUND + .4), (CX + x, GROUND - z), (CX + x + z * 1.3, GROUND + .4)], SHAG, 1.6, .2)
    f.p = p; return f
def eyeball(f, p, q, w, sg, cut):
    e = np.hypot((X - q[0]) / w, (Y - q[1]) / (w * 1.04)); z = e < 1.16
    if cut is not None: z &= cut
    f.flat(z, SHAG[0]); g = (e < 1) & (z | (cut is None)); y0 = -w + 2 * w * p['lid']; op = g & (Y - q[1] > y0 + sg * (.18 + .5 * p['brow']) * (X - q[0])); f.flat(g & ~op, SHAG[2]); f.flat(g & ~op & ~np.roll(~op & g, -1, 0), SHAG[1]); L = p['look']; d = np.hypot(X - q[0] - L[0] * w / 5, Y - q[1] - L[1] * w / 5) / w
    if p['eyes'] > .05: f.glow(np.where(op, (1.02 - .42 * d) * p['eyes'], 0), GLIM); f.flat(op & (d < .34), DARK[0])
def door(f, p, Q):                                                # hung on the right: from shut to flat against the side
    th = p['door'] * math.pi; c, s = math.cos(th), math.sin(th); x1 = 40 - 35 * c; o = 5.6 * s; a, b, d, e = (40, -89.6), (x1, -89.6 - o), (x1, -17 + o * .9), (40, -17); out = c > 0; q = Q(a, b, d, e); m = f.slab(q, BLUE, (.80 if out else .50) - .22 * s * (1 if out else -.4), .06, .10); U = lambda *L: Q(*[(40 + (x1 - 40) * u, -89.6 + 72.6 * v + (-o + (1.9 * o) * v) * u) for u, v in L])
    if abs(c) < .16: return
    f.stroke(U((.10, .05), (.90, .05), (.90, .95), (.10, .95), (.10, .05)), BLUE[2 if out else 1], .6, m, ) if 0 else [f.stroke(U(u, v), BLUE[2 if out else 1], .6, m) for u, v in (((.12, .06), (.88, .06)), ((.88, .06), (.88, .94)), ((.88, .94), (.12, .94)), ((.12, .94), (.12, .06)))]
    if out:
        def star(u, v, r, R): q = U((u, v))[0]; f.form([(q[0] + math.cos(j * tau / 10 - 1.57) * (r if j % 2 == 0 else r * .45) * max(.4, abs(c)), q[1] + math.sin(j * tau / 10 - 1.57) * (r if j % 2 == 0 else r * .45), 1) for j in range(10)], R, 2, .3, line=BLUE[1], cut=m)
        z = U((.45, .24))[0]; g = (np.hypot((X - z[0]) / max(.4, abs(c)), Y - z[1]) < 7) & m; f.ink(g & ~(np.hypot((X - z[0]) / max(.4, abs(c)) - 3.4, Y - z[1] + 2) < 6), SHAG, .72, .4); star(.72, .13, 4, MAUVE); star(.26, .50, 5, SHAG); star(.66, .66, 3.6, TONG); star(.3, .82, 3, MAUVE); z = U((.90, .56))[0]; f.orb(z[0], z[1], 2., 2.2, MAUVE, .2)
    else:                                                         # how much he has grown, year by year, and then no more door
        for j, v in enumerate((.80, .70, .58, .44, .26, .08)): f.stroke(U((.30, v), (.62 + .1 * (j % 2), v)), MAUVE[1], .6, m); f.stroke(U((.72, v - .012), (.80, v - .012)), DARK[1], .5, m)
        f.stroke(U((.30, .84), (.30, .06)), MAUVE[1], .5, m)
def idle(i):                                                      # he keeps the door from closing, and the bear from talking
    t, b, l, l2, l3 = sway(i); g = {9: .3, 10: .7, 11: 1., 12: 1., 13: 1., 14: 1., 15: .7, 16: .3}.get(i, 0); tap = {18: 1., 19: 0., 20: 1., 21: 0.}.get(i, 0)
    return figure(sh=(8 - .3 * b, -45 - .5 * b, 21 + .7 * b), head=(-21 + .7 * l2 - 1.4 * g, -47 - 1.3 * b - 1.5 * g, .025 * l + .10 * g), jaw=.12 + .05 * b + .40 * g, near=((-3, -17 - .4 * b), (-28, -4), -.10 * tap), far=((-11 + .4 * l, -83 - .5 * b), (3, -92), .06 * l2), door=.70 + .015 * l3 + .02 * g, eyes=1., lid={4: .8, 5: 1., 6: .6}.get(i, .22 - .12 * g), look=(1.6, -1.7) if g > .5 else (-1.4, .4), tail=1.4 * l3, foot=2.4 * tap, ted=(0, 0, .05 * g * math.sin(i * 2.2)), hook=.10 * l3 + .06 * g)
IN = dict(inn=1, near=None, far=None, hook=0.)
AT = steps(BASE, None, dict(sh=(13, -45, 21), head=(-11, -50, .08), near=((3, -20), (-18, -4), .1), far=((-6, -80), (4, -91), 0.), door=.64, lid=.30, brow=.3, jaw=.05, tail=2, hook=-.2), dict(IN, sh=(24, -44, 22), head=(19, -54, .10), door=.32, ward=(1, 0, .02), lid=.24, look=(-1.8, .2), tail=-2, foot=1.), dict(sh=(27, -44, 22), head=(22.5, -55, .12), door=.215, ward=(4, 0, .10), lid=.05, brow=.6, eyes=1.1, ted=(1, 0, .12), foot=3., tail=-4),
    dict(BASE, sh=(-16, -52, 20), head=(-54, -57, -.10), jaw=1., near=((-42, -24), (-74, -32), -.2), far=((-34, -80), (-66, -86), .3), door=.93, ward=(-5, -3, -.10), lid=0., brow=.8, look=(-1.8, .4), tail=5, foot=4, ted=(3, -8, .5), hook=.18, fluff=((-20, -84, 2.), (4, -70, 1.6))), dict(sh=(-34, -46, 20), head=(-74, -46, .10), jaw=.10, near=((-60, -16), (-90, -25), -.4), far=((-62, -84), (-93, -66), .7), door=.98, ward=(-10, 0, -.16), lid=.35, tail=6, ted=(2, -13, 1.1), hook=-.24, fluff=((-50, -92, 2.), (-14, -80, 1.6), (-100, -78, 1.8), (-108, -18, 1.8))),
    dict(sh=(-33, -44, 21), head=(-72, -44, .04), jaw=.38, near=((-58, -15), (-88, -20), -.2), far=((-60, -82), (-91, -60), .8), ward=(-9, 0, -.13), door=.94, lid=.10, look=(-1., 1.), ted=(1, -7, 1.9), hook=.14, fluff=((-54, -80, 2.), (-20, -60, 1.6), (-108, -60, 1.8), (-116, -4, 1.8))), dict(sh=(-2, -46, 21), head=(-38, -50, -.06), jaw=.16, near=((-22, -14), (-52, -4), 0.), far=((-20, -84), (-30, -92), .1), door=.80, ward=(-2, 0, .03), lid=.3, look=(-1.4, .4), brow=.3, tail=0, ted=(0, -1, .2), hook=.4, fluff=((-58, -40, 2.), (-110, -20, 1.8))), dict(IN, sh=(26, -44, 22), head=(20, -52, 0.), door=0., ward=(2, 0, .06), tail=-6, ted=(1, -3, -.2), foot=0., fluff=((-62, -2, 2.), (-112, -1, 1.8), (-2, -60, 1.6), (0, -30, 1.8))), dict(BASE, sh=(12, -45, 21), head=(-14, -48, .05), near=((0, -18), (-21, -4), .06), far=((-7, -81), (4, -91), 0.), door=.60, ward=(0, 0, -.01), lid=.3, tail=-1, hook=-.15, fluff=()))
def attack(i):
    if i == 0: return idle(0)
    f = figure(**AT[i])
    if i == 5: f.glow(blast(CX - 114, GROUND - 46, 26, 1., 4) * (~f.solid), GLIM); dust(f, CX - 76, GROUND - 1, 6, 28, .9, 3)
    if i == 6: f.glow(blast(CX - 114, GROUND - 46, 22, .42, 5) * (~f.solid), GLIM)
    if i == 8: clack(f, 2, -54, 1.)
    return f
def clack(f, x, y, k):                                            # the noise a door makes when it is right
    hot = np.zeros((H, W))
    for a in (2.45, 2.8, 3.14, 3.48, 3.83): c, s = math.cos(a), math.sin(a); u, v = (X - CX - x) * c + (Y - GROUND - y) * s, -(X - CX - x) * s + (Y - GROUND - y) * c; hot = np.maximum(hot, np.where((u > 7) & (u < 20 + 3 * math.cos(a * 9)) & (np.abs(v) < 1.7 - .06 * (u - 7)), k, 0))
    f.glow(hot * (~f.solid), GLIM)
CT = steps(BASE, None, dict(sh=(14, -45, 21), head=(-8, -51, .06), near=((4, -20), (-15, -4), .1), far=((-5, -80), (4, -91), 0.), door=.55, lid=.4, look=(-1.4, -.2), hook=-.2, tail=1), dict(IN, sh=(28, -44, 22), head=(24, -55, .06), door=.20, lid=.3, tail=-1), dict(door=0., ward=(0, 0, .02), hide=1, tail=-2, foot=2), dict(door=.26, glow=.6, ward=(0, 0, -.02), many=.3, look=(-1, 0), foot=0, ted=(0, -1, .08)), dict(door=.60, glow=.9, many=1., ward=(0, -1, 0.), ted=(1, -4, .3)), dict(door=.82, glow=1., many=1.1, look=(-1.2, .6), ted=(3, -2, .55)), dict(door=.84, many=.15, glow=.9), dict(BASE, sh=(2, -48, 21), head=(-30, -56, -.08), jaw=.95, near=((-12, -18), (-44, -10), -.2), far=((-22, -86), (-34, -100), .2), door=.90, ward=(-2, 0, -.05), lid=0., look=(-1.4, .4), brow=.4, glow=.5, ted=(3, -5, .7), hook=.3, tail=4, foot=3), dict(sh=(6, -46, 21), head=(-24, -50, 0.), jaw=.45, near=((-5, -17), (-32, -4), 0.), far=((-13, -84), (0, -93), 0.), ward=(0, 0, .02), door=.76, glow=0., lid=.12, ted=(1, 0, .2), hook=-.2, foot=0), dict(BASE, head=(-21.5, -47.6, .01), jaw=.2, door=.71, tail=1, hook=.06, lid=.35), None)
def cast(i):
    if i in (0, 11): return idle(0)
    f = figure(**CT[i])
    if 4 <= i <= 8:                                               # what comes out of there is not exactly light
        k = (.35, .8, 1., .8, .45)[i - 4]; u, v = X - CX - 16, Y - GROUND + 54; d, a = np.hypot(u, v), np.arctan2(v, -u); f.glow(np.where((u < 0) & (d < 34 + 26 * k) & (np.abs(a) < .95) & (np.sin(a * 13 + i * .8) > .25), .62 * k * (1.1 - d / (36 + 28 * k)), 0) * (~f.solid), GLIM)
    return f
HT = steps(BASE, dict(sh=(13, -47, 21), head=(-7, -61, .34), jaw=.8, near=((-14, -36), (-32, -52), -.3), far=((-2, -88), (6, -100), .3), door=.86, ward=(5, -1, .09), lid=0., look=(1.6, -1.2), brow=-.5, ted=(2, -12, .7), hook=-.3, tail=5, foot=4, fluff=((-42, -66, 2.), (-36, -84, 1.7), (-46, -40, 1.7))), dict(sh=(17, -48, 21), head=(1, -64, .46), near=((-12, -42), (-26, -62), -.4), far=((4, -92), (12, -108), .4), ward=(9, -1, .15), door=.93, ted=(1, -21, 1.7), tail=7, foot=5, fluff=((-54, -68, 2.), (-46, -92, 1.7), (-60, -34, 1.7))), dict(IN, sh=(26, -44, 22), head=(20, -53, .1), jaw=.2, door=.36, ward=(5, 0, .03), lid=.2, look=(-1.8, 0), brow=-.3, ted=(-2, -18, 3.2), tail=-3, foot=0, fluff=((-60, -44, 2.), (-54, -66, 1.7), (-66, -12, 1.7))), dict(door=0., hide=1, ward=(1, 0, -.05), ted=(-2, -6, 5.2), tail=-5, fluff=((-62, -18, 2.), (-58, -36, 1.7), (-68, -1, 1.7))),
    dict(hide=0, sh=(27, -44, 22), head=(22, -55, .08), door=.21, ward=(0, 0, .02), lid=.1, ted=(0, 0, 6.3), tail=0, fluff=((-63, -1, 2.), (-60, -10, 1.7))), dict(BASE, sh=(13, -45, 21), head=(-12, -49, .05), near=((2, -18), (-19, -4), .06), far=((-6, -81), (4, -91), 0.), door=.56, lid=.3, brow=.2, hook=-.1), None)
def hurt(i): return idle(0) if i == 6 else figure(**HT[i])
DT = steps(BASE, dict(HT[0]), dict(HT[1]), dict(sh=(12, -46, 21), head=(-12, -55, .10), jaw=.5, near=((-4, -20), (-26, -8), 0.), far=((-8, -84), (4, -94), .1), ward=(3, 0, -.03), door=.78, lid=0., look=(0, 1.6), brow=-.9, ted=(0, -6, 2.6), hook=.3, tail=2, foot=0, fluff=((-60, -30, 2.), (-52, -50, 1.7), (-64, -4, 1.7))), dict(sh=(12, -44, 18), k=.86, head=(-8, -49, -.06), near=((-1, -19), (-20, -6), .1), far=((-5, -78), (5, -88), 0.), ward=(1, 0, .02), jaw=.2, ted=(0, 0, 6.3), look=(-1, 1.6), fluff=((-30, -2, 2.), (-44, -12, 1.7), (-62, -1, 1.7))), dict(sh=(14, -42, 15), k=.70, head=(-2, -46, .04), near=((4, -22), (-10, -12), .1), far=((-1, -68), (6, -78), 0.), ward=(0, 0, 0.), look=(.4, 1.8), door=.76, fluff=((-30, -1, 2.), (-14, -6, 1.7))), dict(sh=(18, -37, 12), k=.55, head=(8, -43, 0.), near=((10, -25), (2, -19), .4), far=((6, -55), (8, -64), 0.), look=(-1.6, .6), hook=0., fluff=((-24, -1, 1.7),)),
    dict(IN, inn=0, k=.44, sh=(22, -28, 9.5), head=(20, -39, 0.), look=(1, -1.6), lid=.0, jaw=.1, fluff=()), dict(k=.36, sh=(22, -26, 7.6), head=(20.6, -35, -.06), look=(-1.4, .2), lid=.12), dict(head=(20.6, -34.6, .10), look=(-1.4, .6), lid=.45, door=.42), dict(door=.24, lid=.6, head=(15, -34, .06), sh=(17, -26, 7.6)), dict(door=0., hide=1, ted=(-1, 0, 6.18)))
def death(i):
    f = figure(**DT[min(i, len(DT) - 1)])
    if i in (4, 5, 6): sparks(f, [(CX + 4 + 24 * math.cos(j * 1.9 + i), GROUND - 44 + 26 * math.sin(j * 2.7 + i), 1.2) for j in range(7)], GLIM)
    if i == 10: clack(f, 2, -54, .5)
    f.gone = {11: .10, 12: .27, 13: .47, 14: .68, 15: .90, 16: 9}.get(i, 0); return f
CLIPS = dict(idle=(idle, 24), attack=(attack, 10), cast=(cast, 12), hurt=(hurt, 7), death=(death, 17)); STRIKES = dict(attack=[5]); VOICE, LIGHT, BITS = 'troll', GLIM, SHAG
