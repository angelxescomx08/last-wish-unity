"""Lo que Vive en el Pozo: people have been throwing it money for four hundred years. It has kept every coin, and it has a list of wishes of its own."""
import kit; CANVAS = (470, 244, 288, 218); kit.canvas(*CANVAS)
from kit import *
SKIN = ramp('2c1638', '704478', 'b67eaa', 'ecb8c6', 'ffece4'); GILL = ramp('40082c', '981e4c', 'e84c5c', 'ff9c80'); COIN = ramp('4a2410', 'ac6a1a', 'f4bc38', 'fff2a4'); ROCK = ramp('121c1c', '2c4034', '587048', '94a266', 'd6d698')
TILE = ramp('130c2e', '2c2260', '4e4498', '8a80d0'); WOOD = ramp('1c0e1a', '4a2a2c', '86523c', 'c08a58'); IVY = ramp('0e2e2a', '1e7048', '5cc060', 'c0f088'); WISH = ramp('6a3a08', 'd08a1c', 'ffd24c', 'fff4b0', 'ffffff')
PALETTE = SKIN + GILL + COIN + ROCK + TILE + WOOD + IVY
#  a, b: the two of them: where the neck bends, where the head is, its turn, and how open the mouth is. a is the big one, with the roof of the well for a hat; b has taken a coin out of its eye and thinks it over
#  arms: elbow, wrist, what the hand does (0 grips, 1 open, 2 pinches a coin, 3 flat on the ground, 4 a fist), and its turn. In this order: the coin's, left of the rim, front of the rim, right of the rim, the one that has already got out, the one of the hat
ARMS = ((-60, -24, -80, -40, 2, 3.75), (-36, -58, -28, -44, 0, 1.75), (6, -58, 9, -36, 0, 1.5), (68, -64, 51, -42, 0, 1.4), (92, -62, 86, -9, 3, 1.4), (66, -84, 43, -108, 1, 4.0))
BASE = dict(a=(45., -62., 10., -92., 0., .0), b=(-15., -74., -48., -57., 0., .15), arms=ARMS, roof=(0., 0., 0.), bucket=0., gill=0., gb=0., flip=(1., 1.), coin=None, held=1, eyeb=0, wx=0., wr=0., hs=1., glow=0., front=0, only=6, sway=0., t=0., look=0, crack=0., tail=1., well=1, under=0, sinka=0., sinkb=0.)
ROOTS = ((-12, -46), (-20, -46), (6, -44), (34, -46), (42, -46), (36, -46))
WX = 12
def disc(f, x, y, r, sx=1., rot=0., lo=0., lit=0.):                # a coin, that turns on itself
    sx = max(.16, abs(sx)); m, v, _, _ = ball(x, y, r * sx, r, rot); f.part(m, COIN, .66 + lo - .030 * (X - x + Y - y)); d = np.hypot((X - x) / sx, Y - y)
    if sx > .4: f.flat(m & (np.abs(d - r * .74) < .55), COIN[1]); f.flat(m & (np.abs(X - x) < .7 * sx + .2) & (np.abs(Y - y) < r * .42), COIN[1]); f.flat(m & (np.abs(X - x + r * .4 * sx) < .8) & (np.abs(Y - y + r * .45) < .8), COIN[3])
    if lit > 0: f.glow(np.where(m, lit * (1.1 - .07 * d), 0), WISH)
def olm(f, o, r, jaw, sc, who, p):                                 # the head of something that has never seen the sun, nor missed it
    c, s = math.cos(r), math.sin(r); Q = lambda *L: [(o[0] + (u * c - v * s) * sc, min(GROUND + .8, o[1] + (u * s + v * c) * sc)) + tuple(z) for u, v, *z in L]; g = p['gill'] + .3 * who; j = 11 * jaw; t = p['t']
    def frond(b, a, L, lo):                                        # gills: three feathers on each side
        a = a + r + .10 * g; q = Q(b)[0]; m_ = (q[0] + math.cos(a) * L * .55 * sc, q[1] + math.sin(a) * L * .55 * sc); e = (q[0] + math.cos(a + .28 * g + .15) * L * sc, q[1] + math.sin(a + .28 * g + .15) * L * sc); P_ = [q, m_, e]
        for k in range(1, 9):
            z = curve(P_, k / 8.6); w = (4.4 + 4.2 * math.sin(math.pi * k / 9)) * sc
            for sd in (-1, 1): f.limb([tuple(z), (z[0] + math.cos(a + sd * .95) * w, z[1] + math.sin(a + sd * .95) * w)], (1.25, .8), GILL, lo + .10 * (k % 2), n=7, line=GILL[0])
        f.limb(P_, (3. * sc, 2.4 * sc, 1.2), GILL, lo + .22, n=24)
    for b, a, L, lo in (((15, -8), -.85, 24, -.18), ((18, -1), -.18, 26, -.08), ((16, 7), .45, 22, -.02)): frond(b, a, L, lo)
    for b, a, L, lo in (((-10, -11), -2.0, 17, -.16), ((0, -13), -1.45, 17, -.10)): frond(b, a, L, lo)
    h = f.form(Q((-25, 3), (-23, -6), (-13, -13), (2, -16), (15, -12), (21, -3), (20, 7), (10, 14 + j * .5), (-5, 16 + j), (-18, 12 + j)), SKIN, 9 * sc, .06, .06, who + 1)
    for u, v, z in ((8, -11, 1.5), (13, -7, 1.1), (3, -13, 1.1), (16, 1, 1.3), (12, 9, 1.), (-17, -7, 1.), (17, -3, .8)): q = Q((u, v))[0]; f.flat(h & (np.hypot(X - q[0], Y - q[1]) < z), SKIN[2])
    # a smile from one side to the other
    M = Q((-23.4, 1 + (1.5 if who else -2)), (-14, 5), (-3, 6.4), (8, 4.6), (16.6, -1 + (3 if who else -1)), (14.6, 5 + j * .5), (7, 9 + j), (-4, 11 + j * 1.1), (-15, 9.4 + j), (-22, 5 + j * .5)); m = ring(M) & f.solid; f.flat(m, GILL[0])
    if jaw > .25: q = Q((-6, 9.6 + j))[0]; f.ink(m & (((X - q[0]) / (11 * sc)) ** 2 + ((Y - q[1]) / ((2 + j * .5) * sc)) ** 2 < 1), GILL, .62 - .03 * (X - q[0]))
    n = 11
    for k in range(n):                                             # small teeth, and many
        u = -21.4 + 36 * (k + .5) / n; y0 = 6.2 - .0125 * (u + 3) ** 2 + (.0 if who else -.4); a_ = Q((u - 1.5, y0 - 1.2), (u + 1.5, y0 - 1.2), (u, y0 + 2.6 + .5 * (k % 2))); f.ink(poly([q[:2] for q in a_]) & m, SKIN, np.full((H, W), .95), 0)
        if k % 2 == 0: u += 1.6; y1 = 9.6 + j * 1.02 - .012 * (u + 4) ** 2; a_ = Q((u - 1.4, y1 + 1.4), (u + 1.4, y1 + 1.4), (u, y1 - 2.4)); f.ink(poly([q[:2] for q in a_]) & m, SKIN, np.full((H, W), .80), 0)
    f.stroke(Q((17, 0 if who else -3), (19, -2 if who else -5)), SKIN[1], .7, h); [f.flat(h & (np.hypot(X - q[0], Y - q[1]) < .9), SKIN[0]) for q in Q((-20.6, -2.6), (-15.6, -2.2))]
    # eyes: somebody's wishes
    for n_, (u, v, r_) in enumerate(((-12.4, -7.6, 4.7), (4.6, -7.8, 5.4))):
        q = Q((u, v))[0]; f.flat(np.hypot(X - q[0], Y - q[1]) < (r_ + 1.5) * sc, SKIN[1]); f.flat(np.hypot(X - q[0], Y - q[1]) < (r_ + .3) * sc, SKIN[0])
        if who and n_ == 1 and not p['eyeb']: f.glow(np.where(np.hypot(X - q[0] + .6, Y - q[1] - .4) < 1.8, .75, 0), WISH)             # it has put this one to a better use
        else: disc(f, q[0], q[1], r_ * sc, p['flip'][who], 0., .10, .9 * min(1, p['glow'] * 1.2) if p['glow'] > .45 else 0)
        if who == 0: f.stroke([(q[0] - 5.6 * sc, q[1] - 3.6 * sc), (q[0], q[1] - 6.6 * sc), (q[0] + 5.4 * sc, q[1] - 4.4 * sc)], SKIN[4], .8, h)
        else: f.stroke([(q[0] - 5 * sc, q[1] - (4 + 1.4 * (1 - n_)) * sc), (q[0] + 5 * sc, q[1] - (6 - 2.4 * (1 - n_)) * sc)], SKIN[0], .8, h)
    return Q
def hand(f, b, a, mode, lo, p, coin=None, hs=1.):
    c, s = math.cos(a) * hs, math.sin(a) * hs; B = lambda *L: [(b[0] + u * c - v * s, min(GROUND + .6, b[1] + u * s + v * c)) + tuple(z) for u, v, *z in L]
    def finger(L, w=2.1, k=0):
        L = B(*L); f.limb(L, (w * hs, w * .86 * hs, w * .7 * hs), SKIN, lo + .10 - .04 * k, n=16); f.orb(L[-1][0], L[-1][1], w * 1.02 * hs, w * 1.02 * hs, GILL, lo + .10)
    if mode == 0:                                                  # over the edge
        f.form(B((-3, -5), (4, -6.6), (8, -3), (8, 3), (4, 6.6), (-3, 5)), SKIN, 4, lo + .06); [finger(((5, v), (12, v * 1.5), (17.4, v * 1.7)), 2.3, k) for k, v in enumerate((-4.6, 0, 4.6))]
    elif mode == 1:
        f.form(B((-3, -4.6), (5, -6.4), (9, 0), (5, 6.4), (-3, 4.6)), SKIN, 4, lo + .06); [finger(((5, v * .8), (13, v * 1.6), (21 - abs(v) * .5, v * 2.6)), 2.2, k) for k, v in enumerate((-4.6, 0, 4.6))]; finger(((0, 4), (3, 10), (8, 13)), 2.)
    elif mode == 2:
        f.form(B((-3, -4.8), (5, -6), (8, 0), (5, 6), (-3, 4.8)), SKIN, 4, lo + .06); finger(((3, 5), (5, 10), (1, 12)), 1.9, 2); finger(((5, 3), (10, 7), (8, 10.6)), 1.9, 1)
        q = B((18, 0))[0]
        if coin: disc(f, q[0], q[1], 6.2, coin[0], 0, .06, coin[1])
        finger(((5, -4), (12, -7), (17, -4.6)), 2.2); finger(((4, 1.6), (10, 4.4), (14.6, 3)), 2.2); f.pinch = q
    elif mode == 3:
        f.form(B((-3, -5), (5, -6.6), (9, -2), (9, 4), (4, 6.6), (-3, 5)), SKIN, 4, lo + .06); [finger(L, 2.4, k) for k, L in enumerate((((6, 4), (9, 13), (8, 20)), ((8, 0), (10, -9), (8, -17)), ((8, 3), (11, 5), (9, 8))))]
    else:
        f.form(B((-3, -5.6), (5, -7), (11, -4), (11.6, 3), (7, 7), (-3, 5.6)), SKIN, 5, lo + .06); [f.stroke(B((5, v), (11, v)), SKIN[1], .7) for v in (-2.4, 1.4)]; [f.orb(*B((11, v))[0], 1.9, 1.9, GILL, lo + .1) for v in (-4, 0, 4)]
def figure(**kw):
    p = dict(BASE); p.update(kw); f = Fig(); t = p['t']; G = lambda u, v: (CX + u, min(GROUND + .8, GROUND + v)); f.pinch = None
    wr, wx = p['wr'], p['wx']; cw, sw = math.cos(wr), math.sin(wr); E = lambda u, v: (CX + WX + wx + u * cw - v * sw, min(GROUND + .8, GROUND + u * sw + v * cw))          # the well, that rocks when they fight in it
    LIP = -44; ar = np.linspace(0, math.pi, 15); el = lambda rx, ry, y0, lower: [E(rx * math.cos(a if lower else -a), y0 + ry * math.sin(a if lower else -a)) for a in ar]
    if p['glow'] > 0:                                              # what a wish looks like from outside
        z = E(0, LIP); h = np.clip((z[1] - Y) / 140, 0, 1); u = (X - z[0]) / (34 + .42 * np.maximum(0, z[1] - Y)); hot = np.zeros((H, W))
        for k in range(6): c = -.86 + .345 * k + .05 * math.sin(tau * (t * 2 + k * .3)); w = .085 + .035 * ((k * 2) % 3); hot = np.maximum(hot, np.where(np.abs(u - c) < w, p['glow'] * (.80 - .50 * h) * (1 - .5 * np.abs(u - c) / w), 0))
        f.glow(np.where((Y < z[1]) & (hot > .24) & (1.25 - 1.15 * h - .1 * k > BAYER), hot, 0), WISH)
    if p['well']:
        m = poly(el(46, 12, LIP - 3, True) + el(46, 12, LIP - 3, False)[::-1]); f.part(m, ROCK, .44 - .010 * (X - CX - WX) - .02 * (Y - GROUND - LIP)); m = poly(el(37, 8, LIP - 2, True) + el(37, 8, LIP - 2, False)[::-1]); f.flat(m, ROCK[0]); f.flat(m & (Y < E(0, LIP - 6)[1]), TILE[0]); f.mouth = m
        for k in range(1, 8): a = -math.pi * k / 8; f.stroke([E(37 * math.cos(a), LIP - 2 + 8 * math.sin(a)), E(47 * math.cos(a), LIP - 3 + 12 * math.sin(a))], ROCK[0], .7)
        if p['glow'] > .1: f.glow(np.where(m, p['glow'] * (1. - .5 * ((X - CX - WX) / 37) ** 2), 0), WISH)
    def arm(k, lo):
        if k >= p['only']: return
        ex, ey, wx_, wy, mode, an = p['arms'][k]
        if mode < 0: return
        hs = p['hs'] if k == 0 else 1.; r0 = ROOTS[k]; r = G(r0[0] + wx, r0[1]); e, b = G(ex, ey), G(wx_, wy); L = [r, ((r[0] + e[0]) / 2 + (e[1] - r[1]) * .10, (r[1] + e[1]) / 2 - (e[0] - r[0]) * .10), e, ((e[0] + b[0]) / 2 - (b[1] - e[1]) * .07, (e[1] + b[1]) / 2 + (b[0] - e[0]) * .07), b]; f.limb(L, (6.2, 4.6, 5.4, 3.9, 3.2), SKIN, lo, lambda q, d: .10 * (np.abs(q - .5) < .05) - .10 * ((np.sin(q * 60) > .8) & (d < .8)), n=60); hand(f, b, an, mode, lo, p, (p.get('spin', 1.), .9 if p['glow'] > .45 else 0) if mode == 2 and p['held'] else None, hs)
    def neck(base, q, w, lo, seed):
        P_ = [G(base[0] + wx, base[1]), G((base[0] * .55 + q[0] * .45) + (q[1] - base[1]) * -.05 + wx, base[1] * .5 + q[1] * .5), G(q[0], q[1]), G(q[0] * .42 + q[2] * .58, min(q[1], q[3]) * .72 + max(q[1], q[3]) * .28 - 3), G(q[2] + 7, q[3] + 2)]
        m, z, d = f.limb(P_, w, SKIN, lo, lambda z, d: -.13 * (np.sin(z * 40 + d * 1.6) > .86) * (d > .25) - .05, n=80); return m
    # --- those of the back
    arm(5, -.16); arm(4, -.08); arm(3, -.04)
    if p['under']: arm(2, -.02); arm(1, .02); arm(0, .06)
    if p['sinka'] < 1:
        a = p['a']; neck((26, -40), a, (15.5, 14, 12.6, 11.5, 10.5), -.03, 1); Qa = olm(f, G(a[2], a[3]), a[4], a[5], 1.16, 0, p)
        # the roof of the well, that no longer fits anywhere else
        rx, ry, rr = p['roof']; o = Qa((2 + rx, -11 + ry))[0]; ra = a[4] + rr + .05
        roof(f, o, ra, p)
    else: roof(f, G(*p['roof'][:2]), p['roof'][2], p)
    # --- and the little one
    B_ = p['b']
    def little(): neck((-2, -40), B_, (13, 12, 11, 10.4, 9.6), .02, 2); olm(f, G(B_[2], B_[3]), B_[4], B_[5], 1., 1, p)
    if p['sinkb'] < 1 and not p['front']: little()
    # --- the well
    if p['well']: wall(f, p, E, el, LIP)
    if p['sinkb'] < 1 and p['front']: little()
    if not p['under']: arm(2, .02); arm(1, .04); arm(0, .08)
    if p['coin']: x, y, sx = p['coin']; q = G(x, y); disc(f, q[0], q[1], 6.2, sx, 0, .06, .9 if p['glow'] > .45 else 0)
    low = Y > GROUND + 1.6; f.solid &= ~low; f.lit &= ~low; f.p = p; return f
def roof(f, o, r, p):
    c, s = math.cos(r), math.sin(r); R = lambda *L: [(o[0] + u * c - v * s, min(GROUND + .8, o[1] + u * s + v * c)) + tuple(z) for u, v, *z in L]
    for u, l in ((-25, 13), (27, 17)): L = R((u - 2.4, -8), (u + 2.4, -8), (u + 2, l - 3), (u + .4, l, 1), (u - .6, l - 4), (u - 2, l - 1, 1)); m = f.form(L, WOOD, 2, -.06, .3); f.stroke(R((u, -6), (u, l - 6)), WOOD[0], .5, m)          # what is left of the posts
    # the windlass still has its rope, and its bucket
    q = R((34, -7))[0]; bk = p['bucket']; e = (q[0] + 26 * math.sin(bk), min(GROUND - 14, q[1] + 30 * math.cos(bk))); f.limb([q, ((q[0] + e[0]) / 2 - 2 * bk, (q[1] + e[1]) / 2 + 1), e], (1., 1.), COIN, -.2, n=30); K = lambda *L: [(e[0] + u * math.cos(-bk * .8) - v * math.sin(-bk * .8), min(GROUND + .8, e[1] + u * math.sin(-bk * .8) + v * math.cos(-bk * .8))) + tuple(z) for u, v, *z in L]
    f.stroke(K((-7, 7), (-4, 1), (0, -1), (4, 1), (7, 7)), TILE[3], .8, np.ones((H, W), bool)); m = f.form(K((-8.4, 6, 1), (8.4, 6, 1), (6.6, 20, 1), (-6.6, 20, 1)), WOOD, 4, .06, .1); [f.stroke(K((u, 6), (u * .8, 20)), WOOD[0], .6, m) for u in (-3.4, 1, 5)]; [f.stroke(K((-9 + d * .06, 6 + d), (9 - d * .06, 6 + d)), TILE[3 if d < 5 else 2], 1.1, m) for d in (3, 11)]; f.form(K((-8.6, 6), (0, 4), (8.6, 6), (0, 8)), WOOD, 1, -.3)
    f.limb(R((-30, -7), (0, -7), (36, -8)), (2.2, 2.4, 2.2), WOOD, .04, n=40); f.limb(R((36, -8), (41, -8), (41, -14), (46, -14)), (1.4, 1.4, 1.4, 1.6), TILE, .24, n=24)
    f.form(R((-20, -33, 1), (-37, -5, 1), (-31, -5, 1), (-16, -28, 1)), WOOD, 2, .10); P_ = [(-19, -33, 1), (21, -35, 1), (37, -7, 1), (30, -4.6), (24, -7), (17, -4.4), (10, -7), (3, -4), (-4, -7), (-11, -4), (-18, -6.6), (-25, -4), (-33, -5, 1)]; m = f.form(R(*P_), TILE, 7, .06, .16, 3)
    for k in range(1, 4):                                          # tiles
        z = k / 4.; v = -33 + 28 * z; w0, w1 = -19 - 14 * z, 21 + 16 * z; n = 6 + k; L = []
        for j in range(n + 1): u = w0 + (w1 - w0) * j / n; L += [(u, v - 1.4), (u + (w1 - w0) / n * .5, v + 1.6)] if j < n else [(u, v - 1.4)]
        f.stroke(R(*L), TILE[0], .75, m, 150); [f.stroke(R((w0 + (w1 - w0) * (j + .0) / n, v - 1), (w0 * .9 + (w1 - w0) * .92 * j / n, v - 7.4)), TILE[1], .6, m) for j in range(1, n)]
    for u, v in ((-6, -26), (13, -15), (-20, -11)): q = R((u, v))[0]; f.ink(m & (np.hypot((X - q[0]) / 1.5, Y - q[1]) < 2.8), TILE, .92, .2)
    hl = ring(R((9, -26, 1), (17, -27), (19, -20, 1), (12, -18))) & m; f.flat(hl, TILE[0]); f.stroke(R((9, -22), (19, -23)), WOOD[2], .8, hl); f.limb(R((-22, -34), (0, -35.4), (24, -36)), (2.2, 2.2, 2.2), TILE, .22, n=40); f.ink(m & (noise(X * .2, Y * .2, 6) > .75), IVY, .38 + .4 * (noise(X * .5, Y * .5, 3) - .5), .2)
    q = R((1, -36))[0]; f.stroke([q, (q[0] + 4 * s, q[1] - 4.6 * c)], COIN[1], 1., np.ones((H, W), bool)); z = (q[0] + 7 * s, q[1] - 6.6 * c); f.form([(z[0] - 5, z[1] + 1), (z[0], z[1] - 4), (z[0] + 4, z[1] - 1), (z[0] + 8, z[1] - 4, 1), (z[0] + 8, z[1] + 3, 1), (z[0] + 4, z[1] + 1.4), (z[0], z[1] + 3)], COIN, 2, .12)          # its weathercock is a fish
def wall(f, p, E, el, LIP):
    L = [E(-43, LIP + 2)] + el(43, 11, LIP + 2, True)[::-1] + [E(43, LIP + 2), E(41, -8)] + el(41, 8, -8, True) + [E(-41, -8)]; m = poly(L); f.part(m, ROCK, .50 + .16 * (noise(X * .3, Y * .3, 8) - .5) + .30 * np.sqrt(np.clip(1 - ((X - CX - WX - p['wx'] + 12) / 48) ** 2, 0, 1)) - .30 - .005 * (X - CX - WX) - .002 * (Y - GROUND))
    row = lambda u, k: LIP + 13 + 11 * k + (10.6 - .5 * k) * (math.sqrt(max(0, 1 - (u / 43) ** 2)) - 1)
    rg = np.random.default_rng(7)
    for k in range(5):                                             # courses of stones, each one a little different
        us = [43 * math.sin(a) for a in np.linspace(-1.5, 1.5, 9) + (.19 if k % 2 else 0)]
        if k < 4: f.stroke([E(u, row(u, k)) for u in np.linspace(-43, 43, 15)], ROCK[0], .85, m, 130); f.stroke([E(u, row(u, k) + 1.7) for u in np.linspace(-41, 30, 13)], ROCK[3], .5, m, 130)
        for u in us:
            if abs(u) < 42: f.stroke([E(u, row(u, k - 1)), E(u * .99, row(u, k))], ROCK[0], .75, m)
            if rg.random() < .34 and abs(u) < 34: q = E(u + 5, row(u, k) - 5); f.ink(m & (np.hypot((X - q[0]) / 1.5, Y - q[1]) < 4) & (noise(X * .5, Y * .5, k) > .4), ROCK, .30)
    f.ink(m & (Y > E(0, -16)[1] + 14 * noise(X * .14, X * 0, 3)), IVY, .30 + .3 * noise(X * .3, Y * .3, 5) - .002 * (X - CX))
    # the rim
    r_ = poly(el(47, 12, LIP - 3, True)[::-1] + el(47, 12, LIP + 6, True)); inn = poly(el(37, 8, LIP - 2, True) + el(37, 8, LIP - 2, False)[::-1]); r_ &= ~inn; f.part(r_, ROCK, .74 - .006 * (X - CX - WX) - .05 * (Y - np.array(E(0, LIP + 8)[1])) * .5 + .14 * (noise(X * .3, Y * .3, 9) - .5))
    q = [E(47 * math.cos(a), LIP - 1.4 + 11 * math.sin(a)) for a in ar_()]; f.stroke(q, ROCK[4], .7, r_, 120); [f.stroke([E(39 * math.cos(a), LIP - 2 + 9 * math.sin(a)), E(47 * math.cos(a), LIP - 2 + 12 * math.sin(a)), E(47 * math.cos(a), LIP + 8 + 12 * math.sin(a))], ROCK[0], .8, r_) for a in (.35, .82, 1.3, 1.8, 2.3, 2.8)]
    if p['crack']:
        for C in (((-18, -34), (-12, -24), (-20, -14), (-14, -2)), ((22, -32), (15, -22), (24, -12), (18, -3))): f.stroke([E(*z) for z in C], ROCK[0], .7 + p['crack'], m)
    # the notice, for those who cannot read: one coin
    a, b, c, d = E(-3, -28), E(21, -29), E(22, -11), E(-2, -10); f.slab([a, b, c, d], WOOD, .66, .2, .3); z = E(9.4, -19.4); [f.flat(np.hypot(X - q[0], Y - q[1]) < 1., COIN[3]) for q in (E(0, -26), E(18, -27), E(19, -13), E(1, -12))]; disc(f, z[0] - 3.4, z[1], 4.8, 1.); f.stroke([(z[0] + 4, z[1] - 4), (z[0] + 4, z[1] + 3)], WOOD[0], .9); f.stroke([(z[0] + 1.6, z[1] + 1), (z[0] + 4, z[1] + 4), (z[0] + 6.4, z[1] + 1)], WOOD[0], .9)
    # ivy, and what the last ones left
    V = [E(44, -40), E(38, -30), E(42, -18), E(35, -6)]; f.limb(V, (1.2, 1.1, .8), IVY, -.1, n=30)
    for k in range(8): z = curve(V, k / 7.5); a = (-1) ** k * 1.1 - .4; f.form([(z[0], z[1]), (z[0] + 3 * math.cos(a + .6), z[1] + 3 * math.sin(a + .6)), (z[0] + 6.4 * math.cos(a), z[1] + 6.4 * math.sin(a), 1), (z[0] + 3 * math.cos(a - .6), z[1] + 3 * math.sin(a - .6))], IVY, 2, .12)
    for x, y, sx in ((-52, -2, 1.7), (-44, -3, 1.6), (-48, -5.4, 1.7), (-60, -1.6, 1.6), (56, -1.8, 1.6), (62, -2.4, 1.7), (-36, -1.4, 1.6)): q = (CX + WX + x, GROUND + y); m, v, _, _ = ball(q[0], q[1], 5.4, 2.3); f.part(m, COIN, .74 - .04 * (X - q[0])); f.flat(m & (np.hypot((X - q[0]) / 2.4, Y - q[1]) < 1), COIN[1])
def ar_(): return np.linspace(.05, math.pi - .05, 15)
def pose(**q):                                                     # which arms do something else
    return tuple(q.get('h%d' % k, a) for k, a in enumerate(ARMS))
NO = (0, 0, 0, 0, -1, 0)
def idle(i):
    t, b, l, l2, l3 = sway(i); air = {7: .30, 8: .62, 9: .86, 10: 1., 11: .98, 12: .80, 13: .50, 14: .16}.get(i, 0.); dip = {5: 2., 6: 4., 7: -4., 8: -5., 9: -3., 13: 0., 14: 1., 15: 5., 16: 2.}.get(i, 0.); see = {6: .2, 7: .5, 8: .8, 9: 1., 10: 1., 11: 1., 12: .8, 13: .5, 14: .3}.get(i, 0.)
    wink = lambda k: {k: .55, k + 1: .12, k + 2: -.6, k + 3: -1., k + 4: -.5, k + 5: .15, k + 6: .7}.get(i, 1.); h = lambda k, dx=0., dy=0., ex=0., ey=0.: (ARMS[k][0] + ex, ARMS[k][1] + ey, ARMS[k][2] + dx, ARMS[k][3] + dy) + ARMS[k][4:]
    return figure(t=t, a=(45 + 1.2 * l, -62 - .8 * b, 10 + 1.8 * l2, -92 - 1.6 * b - .6 * l, .045 * l2 - .03 * see, .06 * max(0, l3)), b=(-15 + .8 * l, -74 - 1.2 * b, -48 + 1.4 * l3, -57 - 1.4 * l2 - 2 * see, .04 * l3 + .16 * see, .15 + .22 * see), arms=(h(0, .6 * l2, dip - .8 * l2, 0, dip * .5), h(1, 0, 0, -1.2 * l, -1. * l), h(2, 0, 0, .8 * l2, -1.4 * l2), h(3, 0, 0, 1.2 * l, -1.2 * l), h(4, 0, 0, 1.4 * b, -1.6 * b), h(5, 1.8 * l2, -1.6 * b, 1.2 * l, -b)),
                  roof=(0, -.5 * max(0, l), .012 * l3), bucket=.16 * l3, gill=1. * l2, gb=0., held=0 if 7 <= i <= 14 else 1, coin=(-95 + 3 * see, -46 - 50 * math.sin(math.pi / 2 * air), math.cos(i * 2.1)) if air else None, flip=(wink(17), wink(1)))
def slaps(f, L, k, seed=0):
    for j, (x, y, r_) in enumerate(L):
        cx, cy = CX + x, GROUND + y; f.glow(blast(cx, cy, r_, 1.05 * k, seed + j) * (~f.solid), WISH); an = np.arctan2(Y - cy, X - cx); d = np.hypot(X - cx, Y - cy); f.glow(np.where((np.abs((an / tau * 8 + j * .37) % 1 - .5) < .20 * (1 - (d / r_ - .9) / .9)) & (d > r_ * .9) & (d < r_ * 1.75), (1. - .5 * (d / r_ - .9)) * k, 0) * (~f.solid), WISH)
def change(f, L):                                                  # small change, in the air
    for x, y, sx in L: disc(f, CX + x, min(GROUND - 3, GROUND + y), 4.4, sx)
AT = steps(BASE, None,
    dict(under=1, a=(48, -62, 20, -92, .08, .1), b=(-6, -76, -34, -64, .12, .1), arms=pose(h0=(-56, -50, -66, -72, 4, 4.3), h1=(-34, -76, -40, -100, 4, 4.5), h5=(72, -92, 62, -122, 4, 4.4)), gill=-1.4, bucket=-.3, wr=.01, t=.05),
    dict(under=1, a=(54, -62, 32, -90, .16, .25), b=(4, -78, -22, -70, .22, .25), arms=pose(h0=(-60, -62, -76, -92, 1, 4.1), h1=(-42, -86, -56, -120, 1, 4.3), h2=(-12, -96, -26, -134, 1, 4.5), h3=(80, -88, 88, -124, 1, 5.0), h5=(66, -108, 62, -146, 1, 4.8)), gill=-2.6, bucket=-.6, wr=.025, held=0, t=.1),
    dict(a=(57, -61, 38, -87, .20, .5), b=(8, -77, -17, -69, .26, .5), arms=pose(h0=(-56, -66, -66, -98, 1, 4.3), h1=(-36, -90, -44, -126, 1, 4.5), h2=(-8, -98, -16, -138, 1, 4.7), h3=(84, -88, 98, -122, 1, 5.2), h5=(70, -108, 72, -146, 1, 5.0)), gill=-3, bucket=-.75, wr=.035, flip=(.5, .5), t=.15),
    dict(a=(20, -78, -20, -94, -.10, .8), b=(-34, -80, -74, -66, -.06, .8), arms=pose(h0=(-86, -82, -130, -104, 1, 3.5), h1=(-74, -62, -124, -72, 1, 3.2), h2=(-50, -56, -116, -42, 1, 3.0), h3=(-20, -122, -96, -140, 1, 3.4), h5=(-30, -100, -112, -122, 1, 3.4)), gill=2.4, bucket=.9, wr=-.03, flip=(1., 1.), roof=(5, -5, .14), t=.2),
    dict(a=(8, -78, -36, -86, -.16, 1.), b=(-42, -76, -86, -58, -.10, 1.), arms=pose(h0=(-96, -80, -154, -86, 1, 3.1), h1=(-84, -56, -164, -56, 1, 3.05), h2=(-64, -36, -152, -24, 1, 2.9), h3=(-40, -120, -140, -120, 1, 3.0), h5=(-24, -132, -112, -148, 1, 3.1)), gill=3.4, bucket=1.2, wr=-.05, roof=(3, -2, .08), t=.25),
    dict(a=(10, -78, -32, -89, -.12, .8), b=(-40, -78, -82, -60, -.05, .7), arms=pose(h0=(-92, -90, -140, -114, 1, 3.4), h1=(-86, -48, -158, -34, 1, 2.9), h2=(-66, -52, -160, -70, 1, 3.2), h3=(-44, -112, -150, -98, 1, 2.9), h5=(-30, -136, -124, -134, 1, 3.0)), gill=2., bucket=.6, roof=(1, 0, .02), t=.32),
    dict(a=(28, -72, -8, -92, -.02, .4), b=(-28, -78, -64, -62, .02, .4), arms=pose(h0=(-72, -58, -106, -72, 1, 3.4), h1=(-58, -58, -84, -40, 1, 2.8), h2=(-24, -62, -46, -36, 1, 2.4), h3=(56, -96, 44, -126, 1, 4.2), h5=(58, -100, 24, -132, 1, 3.8)), gill=-1., bucket=-.4, wr=-.01, roof=(0, 0, 0.), t=.4),
    dict(under=0, a=(40, -65, 5, -93, .02, .1), b=(-18, -75, -52, -59, .03, .2), arms=pose(h0=(-62, -30, -84, -46, 2, 3.7), h1=(-40, -62, -34, -48, 0, 1.9), h2=(4, -64, 8, -42, 0, 1.6), h3=(70, -72, 56, -50, 0, 1.5), h5=(66, -90, 42, -114, 1, 4.0)), held=1, gill=-1., bucket=.3, wr=.01, t=.48),
    dict(a=(45, -62, 9, -92, .01, 0.), b=(-15, -74, -48, -57, 0., .15), arms=ARMS, gill=.4, bucket=-.1, wr=0., t=.55))
def attack(i):
    if i == 0: return idle(0)
    f = figure(**AT[i])
    if i == 4: [sweep(f, CX - 40, GROUND - 70, r_, 4.7, 3.5, 7, .6, WISH) for r_ in (110, 94)]
    if i == 5: slaps(f, ((-184, -88, 12), (-192, -56, 13), (-180, -20, 12), (-168, -124, 11), (-140, -154, 10)), 1., 3); change(f, ((-120, -140, 1.), (-176, -104, .5), (-128, -8, .9)))
    if i == 6: slaps(f, ((-168, -122, 11), (-186, -30, 13), (-190, -74, 12), (-176, -98, 10)), .9, 8); change(f, ((-132, -152, .5), (-196, -112, 1.), (-142, -14, .6), (-108, -46, .9)))
    if i == 7: change(f, ((-140, -128, .9), (-204, -70, .5), (-150, -4, 1.6), (-112, -22, .8)))
    if i == 8: change(f, ((-146, -58, .4), (-206, -4, 1.6), (-152, -3, 1.6)))
    return f
DEEP = dict(sinka=1., sinkb=1., roof=(12, -59, 0.), arms=(NO,) * 6, bucket=.1, held=0)
HV = steps(BASE, None,
    dict(a=(46, -60, 14, -82, -.12, 0.), b=(-13, -74, -40, -62, .2, 0.), arms=pose(h5=(60, -72, 36, -92, 1, 4.0), h4=(84, -66, 72, -30, 1, 1.9)), gill=-.6, bucket=.3, t=.05),
    dict(a=(38, -50, 16, -62, .0, 0.), b=(-2, -60, -18, -54, .1, 0.), arms=pose(h0=(-46, -58, -30, -50, 0, 1.9), h4=(72, -64, 60, -44, 0, 1.4), h5=NO), held=0, gill=-3., bucket=-.4, flip=(.8, .8), t=.1),
    dict(a=(30, -44, 14, -47, 0., 0.), b=(4, -44, -8, -42, 0., 0.), arms=pose(h0=(-40, -52, -28, -46, 0, 1.9), h2=NO, h4=NO, h5=NO, h3=(62, -52, 52, -44, 0, 1.4)), roof=(1, -6, 0.), gill=-4., bucket=.5, sinkb=1., t=.14),
    dict(DEEP, bucket=-.25, glow=.30, wr=.012, t=.2), dict(DEEP, bucket=.35, glow=.62, wr=-.03, roof=(12, -62, -.05), crack=.3, t=.26),
    dict(under=1, a=(30, -84, 16, -122, .06, .9), b=(-10, -92, -30, -92, .10, .9), sinka=0., sinkb=0., arms=pose(h0=(-52, -76, -66, -112, 1, 4.3), h1=(-40, -60, -34, -48, 0, 1.9), h2=(0, -64, 6, -42, 0, 1.6), h3=(72, -86, 84, -122, 1, 5.0), h5=(66, -112, 64, -150, 1, 4.7)), roof=(-2, -20, -.16), glow=1., gill=-3., bucket=-1., wr=.02, held=0, crack=0., t=.32),
    dict(a=(34, -98, 8, -134, .10, 1.), b=(-22, -108, -52, -100, .06, 1.), arms=pose(h0=(-46, -112, -28, -164, 1, 4.8), h1=(-44, -62, -34, -48, 0, 1.9), h2=(0, -66, 6, -42, 0, 1.6), h3=(76, -92, 96, -126, 1, 5.2), h5=(66, -124, 72, -164, 1, 4.8)), roof=(0, -8, -.04), glow=.8, gill=-1.4, bucket=.4, hs=1.25, flip=(1., 1.), t=.38),
    dict(a=(12, -112, -50, -120, -.20, 1.1), b=(-42, -98, -82, -78, -.12, 1.), arms=pose(h0=(-92, -138, -150, -122, 1, 2.9), h1=(-46, -62, -34, -48, 0, 1.9), h3=(62, -76, 53, -46, 0, 1.4), h5=(26, -132, 4, -156, 1, 4.0)), roof=(5, -7, .16), glow=.4, gill=3., bucket=1.1, hs=1.45, wr=-.05, t=.44),
    dict(a=(-10, -104, -84, -84, -.26, 1.25), b=(-44, -84, -76, -40, -.12, 1.1), arms=pose(h0=(-116, -112, -178, -48, 1, 2.45), h1=(-48, -60, -34, -48, 0, 1.9), h3=(58, -74, 52, -46, 0, 1.4), h5=(6, -128, -34, -136, 1, 3.5)), roof=(3, -2, .06), glow=0., gill=4., bucket=1.5, hs=1.7, wr=-.075, t=.5),
    dict(a=(-10, -103, -82, -82, -.22, 1.), arms=pose(h0=(-114, -104, -180, -44, 4, 2.4), h1=(-48, -60, -34, -48, 0, 1.9), h3=(58, -74, 52, -46, 0, 1.4), h5=(4, -126, -36, -128, 1, 3.4)), gill=1.6, bucket=.5, roof=(1, 0, .0), t=.56),
    dict(a=(6, -96, -58, -88, -.12, .5), b=(-38, -84, -72, -48, -.04, .5), arms=pose(h0=(-104, -78, -154, -44, 4, 2.8), h1=(-44, -62, -32, -48, 0, 1.9), h5=(30, -112, -6, -130, 1, 3.7)), gill=-1.4, bucket=-.7, hs=1.45, wr=-.03, t=.64),
    dict(a=(32, -76, -14, -94, .02, .3), b=(-24, -80, -58, -56, .04, .3), arms=pose(h0=(-76, -42, -114, -50, 4, 3.1), h5=(56, -96, 26, -116, 1, 3.9)), gill=-1.8, bucket=-.4, hs=1.2, wr=.01, t=.72),
    dict(under=0, a=(42, -65, 4, -93, .04, .1), b=(-17, -75, -50, -58, .04, .2), arms=pose(h0=(-64, -28, -88, -44, 2, 3.6)), held=1, gill=-.6, bucket=.3, hs=1., wr=0., t=.8), dict(a=(45, -62, 9, -92, .01, 0.), b=(-15, -74, -48, -57, 0., .15), arms=ARMS, bucket=-.1, gill=.4, t=.86))
def heavy(i):
    if i == 0: return idle(0)
    q = HV[i]; f = figure(**q)
    if i in (4, 5): z = {4: 1., 5: 1.5}[i]; [f.glow(np.where(np.hypot(X - CX - x, (Y - GROUND + 50)) < 2.2 * z, 1., 0), WISH) for x in (-6, 4, 20, 30)]
    if i == 5: dust(f, CX + 12, GROUND - 1, 7, 50, .6, 3)
    if i == 6: change(f, ((-70, -140, .5), (64, -170, 1.), (92, -96, .6), (-40, -168, .9), (-92, -62, 1.))); dust(f, CX + 12, GROUND - 1, 8, 58, .9, 4)
    if i == 7: change(f, ((-96, -120, 1.), (98, -148, .5), (112, -70, .8), (-110, -36, .5)))
    if i == 8: sweep(f, CX - 70, GROUND - 60, 128, 4.9, 3.4, 17, .8, WISH)
    if i == 9: slaps(f, ((-204, -26, 26),), 1.1, 4); slaps(f, ((-168, -10, 13), (-226, -58, 12)), .9, 6); dust(f, CX - 178, GROUND - 1, 11, 52, 1.2, 5); change(f, ((-150, -100, .6), (-214, -92, 1.), (-232, -30, .5)))
    if i == 10: slaps(f, ((-212, -22, 17),), .6, 9); dust(f, CX - 178, GROUND - 2, 10, 60, .8, 6); change(f, ((-146, -122, 1.), (-226, -66, .5), (-240, -6, 1.6)))
    if i == 11: dust(f, CX - 180, GROUND - 3, 8, 64, .4, 7); change(f, ((-142, -60, .5), (-230, -4, 1.6)))
    return f
PRAY = pose(h0=(-76, -18, -66, -33, 4, 5.4), h1=(-46, -22, -50, -32, 4, 4.2))
CT = steps(BASE, None,
    dict(b=(-14, -75, -47, -60, .1, .1), arms=pose(h0=(-62, -20, -84, -30, 2, 3.4)), a=(45, -62, 8, -91, -.05, 0.), gill=.6, t=.05),
    dict(b=(-14, -76, -44, -64, .3, .4), arms=pose(h0=(-66, -52, -80, -78, 1, 4.3)), a=(46, -63, 14, -94, .10, .2), held=0, gill=-1., bucket=.2, t=.1),
    dict(b=(-10, -77, -38, -66, .42, .5), arms=pose(h0=(-64, -46, -78, -66, 1, 4.1)), a=(48, -64, 20, -93, .06, .3), gill=-.6, t=.16),
    dict(b=(-12, -75, -44, -58, .05, .0), arms=PRAY, a=(46, -61, 14, -88, -.10, .1), glow=.5, gill=.6, bucket=-.2, flip=(.5, .5), t=.22),
    dict(b=(-16, -88, -46, -74, -.04, .7), arms=pose(h0=(-66, -66, -84, -100, 1, 4.3), h1=(-44, -62, -32, -48, 0, 1.8), h3=(76, -84, 90, -118, 1, 5.1), h5=(68, -102, 60, -136, 1, 4.7)), a=(44, -74, 12, -110, .03, .8), roof=(0, -6, -.05), glow=1., gill=-2.6, flip=(1., 1.), bucket=.4, wr=.012, t=.3),
    dict(b=(-16, -90, -46, -76, .02, .9), a=(44, -76, 11, -112, -.03, 1.), roof=(0, -9, .04), bucket=-.4, wr=-.012, gill=-3.2, t=.38), dict(b=(-16, -89, -46, -75, -.04, .7), a=(44, -75, 12, -111, .03, .8), roof=(0, -7, -.04), bucket=.4, wr=.012, gill=-2.6, t=.46), dict(b=(-16, -87, -46, -73, .02, .9), a=(44, -73, 11, -109, -.02, 1.), roof=(0, -5, .03), bucket=-.4, wr=-.01, gill=-2.2, t=.54),
    dict(b=(-15, -80, -47, -65, .12, .3), a=(45, -67, 10, -100, .02, .3), arms=pose(h0=(-64, -34, -82, -52, 1, 4.0), h5=(67, -92, 48, -120, 1, 4.2)), roof=(0, 0, 0.), glow=.5, bucket=.2, wr=0., gill=1., t=.62),
    dict(b=(-15, -75, -48, -58, .02, .2), a=(45, -63, 10, -93, .01, .05), arms=pose(h0=(-61, -25, -81, -42, 2, 3.7)), held=1, glow=.15, bucket=-.1, gill=.6, t=.7), None)
def cast(i):
    if i in (0, 11): return idle(0)
    fly = {2: (-70, -122, 1.), 3: (-14, -148, .5)}.get(i); f = figure(**{**CT[i], 'coin': fly}); k = {4: .55, 5: 1., 6: 1., 7: 1., 8: .9, 9: .4}.get(i, 0)
    if k:                                                          # it comes back from the bottom, and again, and again
        z = (CX + WX, GROUND - 56); air = (~f.solid) & (Y < GROUND - 1)
        for j in range(4):
            q = ((i - 4) * .30 + j * .25) % 1; r_ = 40 + 92 * q; d = np.hypot((X - z[0]) / 1.12, Y - z[1]) + 1.6 * np.sin(np.arctan2(Y - z[1], X - z[0]) * 10 + j * 2); f.glow(np.where(np.abs(d - r_) < 1.3 - .7 * q, k * (1.02 - .6 * q), 0) * air, WISH)
        rg = np.random.default_rng(3)
        for j in range(16): x, sp, y = rg.uniform(-52, 60), rg.uniform(.10, .22), rg.random(); q = (y + sp * i) % 1; f.glow(np.where((np.abs(X - CX - WX - x * (.6 + .7 * q)) + np.abs(Y - GROUND + 52 + 124 * q) < 2.6 - 1.4 * q), k * (1. - .5 * q), 0) * air, WISH)
    if i == 9: change(f, ((-96, -72, 1.),))
    return f
HT = steps(BASE, dict(under=1, a=(56, -62, 34, -88, .34, .9), b=(-2, -80, -22, -76, .40, 1.), arms=pose(h0=(-46, -66, -58, -98, 1, 4.4), h2=(-6, -72, -14, -100, 1, 4.5), h3=(80, -76, 92, -106, 1, 5.0), h5=(82, -100, 90, -134, 1, 4.9)), roof=(3, -15, .30), bucket=-1.1, gill=-3.4, held=0, coin=(-84, -74, .6), flip=(.4, .4), wr=.05, t=.05),
    dict(a=(62, -60, 46, -82, .50, 1.1), b=(6, -82, -12, -80, .55, 1.2), arms=pose(h0=(-42, -70, -48, -104, 1, 4.6), h2=(-2, -76, -4, -108, 1, 4.8), h3=(86, -74, 104, -100, 1, 5.2), h5=(90, -94, 106, -124, 1, 5.1)), roof=(5, -26, .55), bucket=-1.5, gill=-4.4, coin=(-104, -92, 1.), flip=(.15, .15), wr=.08, t=.1),
    dict(a=(54, -62, 28, -89, .22, .5), b=(-6, -78, -32, -70, .22, .5), arms=pose(h0=(-52, -52, -66, -78, 1, 4.2), h3=(76, -76, 80, -104, 1, 4.9), h5=(76, -92, 66, -122, 1, 4.5)), roof=(2, -11, .18), bucket=.7, gill=1., coin=(-112, -80, .4), flip=(.6, .6), wr=.03, t=.18),
    dict(under=0, a=(46, -63, 10, -93, -.04, .2), b=(-15, -76, -50, -60, -.04, .2), arms=pose(h0=(-66, -30, -92, -44, 1, 3.4), h5=(66, -86, 40, -106, 1, 3.9)), roof=(0, 2, -.05), bucket=.6, gill=2., coin=(-111, -58, 1.), flip=(1., 1.), wr=-.01, t=.26),
    dict(a=(44, -62, 8, -92, -.02, .05), b=(-16, -74, -50, -57, -.02, .15), arms=pose(h0=(-62, -23, -83, -37, 2, 3.6)), roof=(0, 0, 0.), held=1, coin=None, bucket=-.3, gill=1., wr=0., t=.34), dict(a=(45, -62, 10, -92, .01, 0.), b=(-15, -74, -48, -57, .01, .15), arms=ARMS, bucket=.1, gill=.3, t=.4), None)
def hurt(i): return idle(0) if i == 6 else figure(**HT[i])
DT = steps(BASE, dict(HT[0]), dict(HT[1]),
    dict(under=0, a=(48, -62, 18, -90, .10, .5), b=(-10, -78, -40, -66, .12, .6), arms=pose(h0=(-54, -40, -70, -62, 1, 3.9), h5=(70, -90, 52, -116, 1, 4.3)), roof=(1, -6, .08), bucket=.6, gill=-1., held=0, coin=(-92, -108, .5), flip=(.6, .6), wr=-.02, t=.18),
    dict(a=(42, -58, 14, -76, -.14, .7), b=(-6, -70, -34, -60, .2, .8), arms=pose(h0=(-68, -34, -40, -50, 0, 1.5), h4=(78, -66, 60, -44, 0, 1.4), h5=(64, -88, 62, -122, 1, 4.8)), roof=(1, -10, .06), coin=(-74, -104, 1.), flip=(1., 1.), gill=-3., wr=.03, bucket=-.6, t=.26),        # something pulls from below
    dict(a=(36, -50, 14, -61, .10, .9), b=(-2, -58, -22, -53, -.1, .9), arms=pose(h0=(-56, -68, -36, -50, 0, 1.9), h2=(4, -66, 9, -40, 0, 1.5), h4=(80, -72, 60, -46, 0, 1.4), h5=(60, -90, 78, -118, 1, 5.1)), roof=(0, -17, -.06), coin=(-54, -86, .5), wr=-.03, bucket=.7, gill=-4., t=.34),
    dict(a=(30, -44, 14, -50, 0., .3), b=(2, -46, -10, -44, 0., .3), sinkb=1., arms=pose(h0=(-52, -70, -34, -48, 0, 1.9), h2=(2, -70, 9, -40, 0, 1.5), h4=(74, -76, 58, -46, 0, 1.4), h5=NO), roof=(0, -30, .08), coin=(-38, -62, 1.), flip=(.5, .5), wr=.02, t=.42),
    dict(sinka=1., roof=(16, -92, .16), arms=pose(h0=(-46, -62, -32, -46, 0, 1.8), h1=NO, h2=(4, -60, 9, -38, 0, 1.5), h4=NO, h5=NO), bucket=.9, coin=(-31, -50, .4), wr=0., t=.5),
    dict(roof=(17, -62, .13), arms=pose(h0=NO, h1=NO, h2=(6, -54, 9, -37, 0, 1.5), h3=NO, h4=NO, h5=NO), bucket=-.7, coin=(-30, -49, .5), wr=-.02, t=.58), dict(roof=(12, -57, -.05), arms=(NO,) * 6, bucket=.5, coin=(-26, -52, 1.), wr=0., t=.66),
    dict(roof=(12, -59, .02), arms=pose(h0=NO, h1=(-20, -74, -26, -58, 2, 1.7), h2=NO, h3=NO, h4=NO, h5=NO), bucket=-.3, held=1, coin=None, t=.74), dict(roof=(12, -59, 0.), arms=(NO,) * 6, bucket=.15, t=.82), dict(bucket=-.08, t=.9), dict(bucket=.0, t=1.))
def death(i):                                                      # there was something bigger further down. It does not forget the coin
    f = figure(**DT[min(i, len(DT) - 1)])
    if i in (7, 8): dust(f, CX + 12, GROUND - 1, 8, 56, .9 - .3 * (i - 7), 3)
    f.gone = {11: .10, 12: .27, 13: .47, 14: .68, 15: .90, 16: 9}.get(i, 0); return f
CLIPS = dict(idle=(idle, 24), attack=(attack, 10), heavy=(heavy, 14), cast=(cast, 12), hurt=(hurt, 7), death=(death, 17)); STRIKES = dict(attack=[5], heavy=[9]); VOICE, LIGHT, BITS = 'hydra', WISH, SKIN; HEAVY_VOICE = 'weaver_feast'
