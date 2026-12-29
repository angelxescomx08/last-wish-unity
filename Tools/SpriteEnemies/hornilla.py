"""Mago de los Fogones: he only ever learned one spell. He cooks it fresh every time, on the stove that carries him about."""
import kit; CANVAS = (300, 172, 184, 150); kit.canvas(*CANVAS)
from kit import *
MINT = ramp('0f2a30', '2c625e', '5ea692', 'a4dcc0', 'eafbe8'); ROBE = ramp('260822', '64133f', 'ac2a62', 'e85c82', 'ffb0b2'); SKIN = ramp('3c1c2c', '8c4c4c', 'd48c6c', 'f6c09a', 'ffe8d0'); IRON = ramp('0b0b16', '242636', '4a4e64', '8a90a4', 'd2d6dc'); BRASS = ramp('40200e', '96601c', 'dca238', 'ffe48c'); HAIR = ramp('120c14', '33262c', '665058'); PAGE = ramp('6a5a5e', 'c0ae94', 'f0e4c4', 'fffcee'); WOOD = ramp('2a1418', '7a4624', 'c4823e', 'f0bc78'); GAS = ramp('1c2468', '2c64d8', '48b8f8', 'b8f4ff', 'ffffff')
PALETTE = MINT + ROBE + SKIN + IRON + BRASS + HAIR + PAGE + WOOD
#  st: the stove (dx, dy, turn); l: how far each paw is from its place (near fore, near hind, far fore, far hind) as (dx, dy); door: how open the oven is; gas: the burners; oven: the fire inside
#  w: the wizard on his cushion (dx, dy, turn), ws: squeezed; head; hat: (dx, dy, turn), tip: how its point sways; pan: (x, y, turn) of its middle; ball: (how big, how high over the pan, dx); near hand on the pan (1) or on (nx, ny); fe, fw: far elbow, wrist; sp: where the spoon points, None without it
#  book: None, or (x, y, turn, how open)
BASE = dict(x=0., y=0., lean=0., sq=.96, wide=1., st=(0., 0., 0.), l=((0., 0.), (0., 0.), (0., 0.), (0., 0.)), door=0., gas=1., oven=.8, w=(0., 0., 0.), ws=1., head=(0., 0., 0.), hat=(0., 0., 0.), tip=0., pan=(-19., -50., 0.), ball=(1., 0., 0.), hold=1, nh=(8., -52.), ne=(17., -49.), fe=(-6., -60.), fw=(-9., -68.), sp=-2.5, eyes=1., look=(-1., .4), jaw=.3, legs=(0., 0.), book=None, t=0., soot=0., pages=())
def figure(**kw):
    p = dict(BASE); p.update(kw); f = Fig(); at = bend(p['x'], p['y'], p['lean'], p['sq'], p['wide'], 96.); t = p['t']; sx, sy, sr = p['st']; so = about((0, -14), sr, (sx, sy)); S = lambda *L: [at(so(q)) for q in L]; F = lambda x, y: (CX + p['x'] + x, min(GROUND + .5, GROUND - p['y'] + y))
    # four lion's paws of cast iron
    def paw(hx_, k, lo, side):
        h = S((hx_, -13))[0]; dx, dy = p['l'][k]; x, y = F(hx_ + side * 3.4 + dx, -dy); f.form([(h[0] - 6, h[1] - 4), (h[0] + 6, h[1] - 4), (h[0] + 5 + side * 3, (h[1] * .6 + y * .4)), (x + 3.4, y - 5), (x + 4, y + .5, 1), (x - 6.4, y + .5, 1), (x - 7, y - 2.6), (x - 3, y - 4.6), (h[0] - 4 + side * 3.6, (h[1] * .6 + y * .4) + 1)], IRON, 3, lo); [f.stroke([(x - 5 + 2.6 * j, y - 2.2), (x - 5.2 + 2.6 * j, y)], IRON[0], .5) for j in range(3)]; f.stroke([(h[0] - 3 + side * 2, h[1] + 1), (h[0] - 1 + side * 3.4, h[1] * .5 + y * .5)], IRON[4], .5)
    paw(-13, 2, -.20, -1); paw(27, 3, -.20, 1)
    # the stove: enamel, brass, and years of spills
    f.slab(S((-27, -40), (-20, -47), (33, -47), (27, -40)), IRON, .52, .2, -.2)
    f.form(S((27, -41), (33, -47), (33, -20), (30, -13), (26, -12)), MINT, 3, -.30)
    paw(-21, 0, .06, -1); paw(21, 1, .06, 1)
    b = f.form(S((-29, -41, 1), (28, -41, 1), (28, -16), (25, -11.6), (-26, -11.6), (-29, -16)), MINT, 6, .10, .05); f.slab(S((-30, -42), (29, -42), (29, -39), (-30, -39)), BRASS, .74, 0, .5); f.form(S((-28, -15), (28, -15), (26, -10.6), (-26, -10.6)), IRON, 2, .06)
    f.stroke(S((-28, -34.4), (27.6, -34.4)), MINT[1], .7, b); f.stroke(S((-27, -33), (27.6, -33)), MINT[4], .5, b)
    for i, u in enumerate((-24, -17.4, -10.8)): q = S((u, -37.2))[0]; f.orb(q[0], q[1], 2.3, 2.1, BRASS, .12); a = -1.2 + i * .9 + p['gas']; f.stroke([(q[0] - math.cos(a) * 1.4, q[1] - math.sin(a) * 1.4), (q[0] + math.cos(a) * 1.4, q[1] + math.sin(a) * 1.4)], BRASS[0], .5)
    o = p['door']; W_ = S((-18, -31, 1), (8, -31, 1), (8, -17, 1), (-18, -17, 1)); f.form(W_, MINT, 2, .22) if o < .1 else f.flat(ring(W_), IRON[0]); g = poly(S((-14, -28), (4, -28), (4, -20.4), (-14, -20.4))) if o < .1 else poly(S((-17, -30), (7, -30), (7, -18), (-17, -18))); f.flat(g, IRON[0])
    if p['oven'] > .05: c = S((-5, -19))[0]; f.glow(np.where(g, np.maximum.reduce([tongue(c[0] + u, c[1] + 2, h * p['oven'], 4.6, 2, u * .1 + t * 2) for u, h in ((-8, 9), (-3, 13), (3, 10), (8, 11))]) * 1.05 + .16 * p['oven'], 0), FIRE)
    if o < .1: [f.stroke(S((u, -28), (u, -20.4)), IRON[1], .5) for u in (-9.4, -4.8, -.2)]; f.stroke(S((-15, -32.4), (5, -32.4)), BRASS[0], 1.5); f.stroke(S((-15, -32.8), (5, -32.8)), BRASS[3], .7)
    else: f.form(S((-19, -18, 1), (9, -18, 1), (6, -18 + 14 * o, 1), (-22, -18 + 14 * o, 1)), MINT, 2, .16); f.stroke(S((-18, -18 + 11 * o), (3, -18 + 11 * o)), BRASS[3], 1.1)
    for u, v, r in ((22, -19, 2.2), (-25, -20, 1.6), (13, -14.6, 1.3)): q = S((u, v))[0]; m = (np.hypot((X - q[0]) / 1.3, Y - q[1]) < r) & b; f.flat(m, IRON[1]); f.flat(m & (Y > q[1] + r * .3), WOOD[1])          # chips in the enamel
    q = S((18, -26))[0]; f.orb(q[0], q[1], 5., 5., BRASS, -.02); f.flat(np.hypot(X - q[0], Y - q[1]) < 3.7, PAGE[2]); a = -.6 - 1.8 * p['ball'][0] * .5 + .2 * math.sin(tau * 3 * t); f.stroke([q, (q[0] + 3.2 * math.cos(a), q[1] + 3.2 * math.sin(a))], ROBE[1], .55); f.flat((np.abs(X - q[0]) < .8) & (np.abs(Y - q[1]) < .8), IRON[0])
    # burners: one for the pan, one for him
    gz = p['gas']; pn = p['pan']
    def ring_(u, w, h, n):
        c = S((u, -44))[0]; f.form([(c[0] + w * math.cos(z), c[1] + 2.4 * math.sin(z)) for z in np.arange(0, tau, .6)], IRON, 2, -.05)
        if gz > .05: f.glow(np.maximum.reduce([tongue(c[0] - w + 2 * w * j / (n - 1), c[1] + 1, h * gz * (.8 + .2 * math.sin(j * 2.1 + tau * 3 * t)), 2.4, .8, j * .23 + t * 3) for j in range(n)]) * 1.2, GAS)
    ring_(-17, 11, 7, 8); ring_(12, 13, 7.5, 9)
    # the wizard
    wx, wy, wr = p['w']; ws = p['ws']; wo = about((12, -46), wr, (wx, wy)); Wz = lambda q: so(wo((q[0], -46 + (q[1] + 46) * ws) + tuple(q[2:]))); M = lambda *L: [at(Wz(q)) for q in L]
    f.form(M((0, -46), (2, -50), (12, -51), (23, -50), (26, -46), (22, -43.4), (12, -42.8), (3, -43.4)), BRASS, 3, .0); f.stroke(M((3, -46), (12, -45), (23, -46)), BRASS[1], .6)       # his cushion, a little burnt
    hd = about((10, -65), p['head'][2], p['head'][:2]); K = lambda *L: M(*[hd(q) for q in L])
    # hair that every explosion has combed the same way
    for A, w_ in ((((14, -76), (25, -80), (34, -78)), 3.4), (((15, -73), (27, -74), (37, -70)), 3.4), (((14, -69), (24, -68), (33, -62)), 3.), (((13, -78), (22, -85), (29, -86)), 2.8)): f.limb(K(*A), (w_, w_ * .75, .5), HAIR, .06, n=26)
    def spoon():
        fe, fw = M(p['fe'])[0], M(p['fw'])[0]
        if p['sp'] is not None:
            a = p['sp'] + sr + wr; c, s = math.cos(a), math.sin(a); V = lambda *L: [(fw[0] + u * c - v * s, fw[1] + u * s + v * c) for u, v in L]; f.limb(V((-5, 0), (13, 0)), (1.3, 1.2), WOOD, .16, n=20); f.form(V((12, -1.4), (15, -3.2), (19, -3), (21, 0), (19, 3), (15, 3.2), (12, 1.4)), WOOD, 2, .16); f.stroke(V((15, .8), (18.6, .8)), WOOD[1], .6)
        s2 = M((3, -61))[0]; f.limb([s2, ((s2[0] + fe[0]) / 2, (s2[1] + fe[1]) / 2 + .6), fe, ((fe[0] + fw[0]) / 2, (fe[1] + fw[1]) / 2), (fe[0] * .2 + fw[0] * .8, fe[1] * .2 + fw[1] * .8)], (4.4, 4.4, 4.6, 5.2, 5.8), ROBE, -.08, n=30); f.orb(fw[0], fw[1], 3.1, 2.9, SKIN, .06)
    if p['book'] is None: spoon()
    r_ = f.form(M((3, -65), (-1, -57), (-4, -49), (-6, -45), (4, -43), (14, -42.4), (24, -44), (27, -48), (23, -57), (18, -65), (10, -67)), ROBE, 8, .04, .08)
    for L in (((6, -58), (3, -50), (3, -44)), ((13, -60), (13, -51), (15, -43.6)), ((19, -58), (21, -51), (23, -45))): f.stroke(M(*L), ROBE[1], .8, r_); f.stroke([(x + 1.4, y) for x, y in M(*L)], ROBE[4], .45, r_)
    for u, v in ((8, -53), (17, -56), (18, -48)): q = M((u, v))[0]; d = np.abs(X - q[0]) + np.abs(Y - q[1]); f.flat((d < 1.7) & r_, BRASS[2])
    # his feet do not reach the floor, nor anything else
    for (u, a) in ((-1, p['legs'][1]), (10, p['legs'][0])):
        z = about((u, -45), a); f.form(S(*[z(q) for q in ((u - 3, -46), (u + 4, -46), (u + 4, -38), (u - 2, -38))]), ROBE, 2, .10 if u > 0 else -.1); f.form(S(*[z(q) for q in ((u + 4.4, -40), (u + 4.4, -34.6), (u - 3, -34), (u - 8, -35.6), (u - 11, -40, 1), (u - 7, -38.4), (u - 2, -39.6))]), PAGE, 2, .02 if u > 0 else -.16); q = S(z((u - 9.4, -39)))[0]; f.orb(q[0], q[1], 1.9, 1.9, ROBE, .2)
    # the pan and what is in it
    px, py, pr = pn; pp = about((0, 0), pr, (px, py)); N = lambda *L: S(*[pp(q) for q in L]); bs, bh, bx = p['ball']
    if p['hold']: f.limb(N((12, -.6), (20, -3), (30, -5)), (1.6, 1.5, 1.9), IRON, .1, n=26); nh = N((25, -4))[0]
    else: f.limb(N((12, -.6), (20, -3), (30, -5)), (1.6, 1.5, 1.9), IRON, .1, n=26); nh = M(p['nh'])[0]
    f.form(N((-13, -2.6), (13, -2.6), (11, 1.4), (8, 3), (-8, 3), (-11, 1.4)), IRON, 3, .02); f.form(N(*[(13.4 * math.cos(z), -2.8 + 2.7 * math.sin(z)) for z in np.arange(0, tau, .5)]), IRON, 1, .16); f.flat(ring(N(*[(11 * math.cos(z), -2.8 + 1.7 * math.sin(z)) for z in np.arange(0, tau, .5)])), IRON[0]); f.stroke(N((-10, 0), (-6, 1.6), (2, 2)), IRON[3], .6)
    if bs > .05:                                                   # la única que sabe
        c = N((bx, -3 - 7.4 * bs - bh))[0]; r = 7.6 * bs; p['fire'] = c; d = np.hypot(X - c[0], Y - c[1]); fire_ball(f, c[0], c[1], r, t)
    # face
    j = p['jaw']; f.form(K((-1, -67), (4, -60), (12, -59), (19, -63), (19, -69)), ROBE, 3, .16); h = f.form(K((-6, -76), (0, -84), (10, -86), (18, -80), (20, -71), (15, -64), (7, -61 + j), (-1, -63 + j), (-6, -69)), SKIN, 8, .08)
    f.form(K((16, -76), (21, -79), (24, -75), (22, -70), (17, -70)), SKIN, 2, .04); f.stroke(K((18.6, -76), (21.6, -75), (19.6, -72)), SKIN[1], .6)
    q = K((11, -68))[0]; f.flat((np.hypot((X - q[0]) / 3.4, (Y - q[1]) / 2) < 1) & h & CHECK, ROBE[3])
    f.flat(ring(K((-4.4, -68.6), (2, -68), (9, -70), (7, -66 + 3 * j), (2, -64.4 + 4 * j), (-2.6, -65.4 + 3 * j))) & h, ROBE[0]); f.flat(poly(K((-3, -68.2), (.4, -68), (.4, -65.4), (-2.6, -65.8))) & h, PAGE[3]); f.flat(poly(K((2, -68), (5, -68.4), (4.8, -65.8), (2, -65.4))) & h, PAGE[3])
    for e, w_, s in ((-2.6, 3., 1), (6.6, 3.8, -1)):
        q = K((e, -75))[0]; o_ = p['eyes']; f.flat((np.hypot((X - q[0]) / (w_ + .8), (Y - q[1]) / 4.4) < 1) & h, SKIN[1]); m = (np.hypot((X - q[0]) / w_, (Y - q[1]) / (3.8 * max(.12, min(1.1, o_)))) < 1) & h; f.flat(m, PAGE[3] if o_ > .2 else SKIN[0]); lx, ly = p['look']
        if o_ > .3: f.flat(m & (np.hypot(X - q[0] - lx * 1.2, Y - q[1] - ly) < 1.35), HAIR[0])
        f.stroke(K((e - w_, -81.4 + .4 * s), (e, -82.4), (e + w_, -81.6 - .4 * s)), SKIN[2], 1.); [f.stroke(K((e + k, -82), (e + k + .8, -83.4)), HAIR[1], .45) for k in (-2, .4, 2.4)]                      # where the eyebrows were
    q = K((-5, -70.6))[0]; f.orb(q[0], q[1], 4.2, 3.6, ROBE, .34, line=SKIN[0]); f.flat((np.abs(X - q[0] + 1.6) < .8) & (np.abs(Y - q[1] + 1.4) < .7), PAGE[3])
    if p['soot'] > 0: q = K((3, -72))[0]; m = h & (noise(X * .25, Y * .25, 7) < p['soot']); f.flat(m & (f.rgb == np.array(SKIN[3], np.uint8)).all(-1), HAIR[2]); f.flat(m & (f.rgb == np.array(SKIN[2], np.uint8)).all(-1), HAIR[1]); f.flat(m & (f.rgb == np.array(SKIN[4], np.uint8)).all(-1), HAIR[2])
    # the hat: its point has been on fire more than once
    T = about((7, -82), p['hat'][2], p['hat'][:2]); tp = p['tip']; J = lambda *L: K(*[T((q[0] + tp * max(0, -q[1] - 88) / 10.,) + tuple(q[1:])) for q in L])
    c_ = f.form(J((-5, -84), (-2, -92), (4, -101), (11, -107), (21, -108), (28, -103), (31, -96, 1), (25, -99), (20, -99), (19, -92), (20, -84), (8, -81)), ROBE, 6, .06, .06); f.stroke(J((3, -98), (9, -96), (13, -99)), ROBE[1], .8, c_); f.stroke(J((8, -104), (14, -101.6), (19, -103)), ROBE[1], .8, c_)
    q = J((29, -98))[0]; m = c_ & (np.hypot(X - q[0], Y - q[1]) < 5.4 + 1.6 * noise(X * .6, Y * .6, 3)); f.flat(m, HAIR[0]); f.glow(np.where(m & (np.hypot(X - q[0], Y - q[1]) > 4.4), .5 + .25 * math.sin(tau * 2 * t), 0), FIRE)
    for u, v, k in ((3, -90, 1), (13, -94, 1), (11, -87.6, 0), (16, -103, 0)): q = J((u, v))[0]; d = np.abs(X - q[0]) + np.abs(Y - q[1]); f.flat((d < (2.6 if k else 1.4)) & c_, BRASS[3])
    f.form(J((-18, -80.4), (-10, -85), (4, -88), (18, -87), (28, -82.6), (24, -79.6), (12, -81.4), (0, -81), (-10, -78.4)), ROBE, 3, .14); f.stroke(J((-14, -81), (0, -84.4), (14, -84.6), (25, -82)), BRASS[2], .8)
    # near arm
    def near():
        s1, e1 = M((17, -62))[0], M(p['ne'])[0]; f.limb([s1, ((s1[0] + e1[0]) / 2 + 1, (s1[1] + e1[1]) / 2), e1, ((e1[0] + nh[0]) / 2, (e1[1] + nh[1]) / 2 + .6), (e1[0] * .25 + nh[0] * .75, e1[1] * .25 + nh[1] * .75)], (5., 5., 5., 5.6, 6.4), ROBE, .10, n=36); f.stroke([(s1[0] + 2, s1[1] + 2), (e1[0] + 1, e1[1] - 1)], ROBE[1], .7); f.orb(nh[0], nh[1], 3.6, 3.3, SKIN, .10); [f.stroke([(nh[0] - 2.8, nh[1] + v), (nh[0] - .2, nh[1] + v - .3)], SKIN[1], .45) for v in (-1, .8)]
    if p['book']:
        spoon(); ux, uy, ur, op = p['book']; bk = about((0, 0), ur, (ux, uy)); U = lambda *L: M(*[bk(q) for q in L]); w_ = 4 + 15 * op; f.form(U((-w_ - 1, -13, 1), (0, -15), (w_ + 1, -13, 1), (w_ + 1, 11, 1), (0, 13), (-w_ - 1, 11, 1)), WOOD, 3, -.10)
        if op > .3:
            for s, v in ((-1, .82), (1, .66)): f.slab(U((0, -12.4), (s * w_, -11.6), (s * w_, 9), (0, 10.6)), PAGE, v, .1)
            for s in (-1, 1): c = U((s * w_ * .52, -4.6))[0]; q = math.hypot(1, 0); m = np.maximum(np.clip(1.3 - np.hypot((X - c[0]) / (4.4 * op), (Y - c[1]) / 4.2), 0, 1), tongue(c[0], c[1] + 2, 10, 4 * op, 1, .2)); f.glow(np.where(m > .16, m * .95, 0), FIRE); [f.stroke(U((s * w_ * .2, v), (s * w_ * .84, v)), PAGE[0], .5) for v in (3, 5.4, 7.6)]                     # every page is the same page
            f.stroke(U((0, -12.4), (0, 10.6)), PAGE[0], .8)
        q = M(p['fw'])[0]; f.orb(q[0] + 1, q[1], 3.3, 3., SKIN, .06); [f.stroke([(q[0] + .6, q[1] + v), (q[0] + 3.4, q[1] + v)], SKIN[1], .45) for v in (-1, .8)]
    near()
    for x_, y_, a in p['pages']:
        c, s_ = math.cos(a), math.sin(a); G = lambda *L: [(CX + x_ + u * c - v * s_, GROUND + y_ + u * s_ + v * c) for u, v in L]; f.slab(G((-4.6, -5.6), (4.6, -5.6), (4.6, 5.6), (-4.6, 5.6)), PAGE, .84, .2); q = G((0, -1))[0]; f.glow(np.maximum(np.clip(1.1 - np.hypot(X - q[0], Y - q[1]) / 2.6, 0, 1), tongue(q[0], q[1] + 1, 5, 2)), FIRE)
    if p['soot'] >= 0 and p['tip'] > -9: q = J((30, -99))[0]; f.smoke([(q[0] + 1.6 * math.sin(k * 6 + tau * t) + 2 * k, q[1] - 4 - 10 * k, 2.6 - 1.7 * k, 1.1) for k in ((j / 3 + t * 2) % 1 for j in range(3))], IRON[1:], seed=2)
    f.p = p; return f
def fire_ball(f, x, y, r, t, k=1., tail=0.):                        # round as an egg and never still
    an = np.arctan2(Y - y, X - x); d = np.hypot(X - x, Y - y) / r; w = 1 + .16 * np.sin(an * 5 + tau * 2 * t) + .10 * np.sin(an * 3 - tau * 3 * t); hot = np.clip(1.32 - d / w, 0, 1) ** .8; tg = np.maximum.reduce([tongue(x + u * r, y + .2 * r, h * r, .52 * r, u * 3, t * 2 + u) for u, h in ((-.62, 1.5), (-.1, 2.15), (.5, 1.75))]); sp_ = .16 * np.sin(an * 2 + d * 6 - tau * 2 * t)
    g = np.maximum(hot + np.where(d < 1, sp_, 0), tg * .95) * k
    if tail > 0: g = np.maximum(g, jet(x, y, -.12, r * (2 + 3 * tail), r * .95, t, heat=.95, root=.95) * k)
    f.flat(np.hypot(X - x, Y - y) < r * .9, FIRE[1]); f.glow(g, FIRE)
def idle(i):
    t, b, l, l2, l3 = sway(i); h = {5: -.6, 6: 3., 7: 7.5, 8: 9.5, 9: 8., 10: 3.5, 11: 0.}.get(i, 0.); up = {4: 1.4, 5: 1.6, 6: -3.2, 7: -2.6, 8: -1.2, 9: 0., 10: 1.2, 11: 1.6, 12: .7}.get(i, 0.); st = {15: 3., 16: 5., 17: 5., 18: 2.}.get(i, 0.)       # he tosses it; the stove, bored, paws at the floor
    return figure(t=t, sq=.96 + .008 * b, st=(0., .5 * l, .012 * l2), l=((-1.6 * (st > 0), st), (0, 0), (0, 0), (0, 0)), w=(0., -.5 * l2 + (1. if i in (19, 20) else 0), .02 * l2), ws=1 + .02 * b, head=(-.4 * l2, .3 * l2 - .08 * h, .02 * l2 + .012 * h), hat=(0., -.10 * h, .02 * l3), tip=.9 * l3, pan=(-19, -50 + up, .03 * l2 + .03 * up), ball=(1. + .06 * math.sin(tau * 2 * t), h, 0.), ne=(17, -49 + .4 * up), fe=(-6, -60 - .4 * l), fw=(-9 - .6 * l2, -68 - 1.2 * l2 - .3 * h), sp=-2.5 + .12 * l3, eyes={13: .5, 14: .1, 15: .6}.get(i, 1.), look=(-1.2, .5 - .17 * h), jaw=.3 + .05 * h, legs=(.14 * l2, -.14 * l3), gas=1 + .1 * math.sin(tau * 2 * t), oven=.8 + .1 * math.sin(tau * 3 * t))
AT = steps(BASE, None, dict(x=2, st=(1, 1, .02), pan=(-17, -47, .06), ball=(1.15, 0., 0.), w=(1, 1, .04), ws=.95, head=(0, 1, -.04), look=(-1.2, 1.), fw=(-8, -70), sp=-2.1, tip=-.8, gas=1.3), dict(x=5, st=(3, 0, .08), l=((-1, 5), (0, 0), (-1, 3), (0, 0)), pan=(-14, -47, .16), ball=(1.45, 0., 0.), w=(2, 0, .08), ws=.92, head=(1, 1, -.02), jaw=.5, fw=(-6, -76), sp=-1.7, tip=-1.8, hat=(0, 0, .06), gas=1.6, oven=1.1), dict(x=9, st=(5, -2, .19), l=((-3, 13), (0, 0), (-4, 9), (0, 0)), pan=(-12, -48, .26), ball=(1.85, 1., 0.), w=(3, 1, .10), ws=.88, head=(1, 1, .02), jaw=.8, fe=(-5, -64), fw=(-2, -80), sp=-1.2, tip=-2.6, hat=(0, 0, .10), gas=1.9, oven=1.3, look=(-1.2, 0), legs=(-.2, -.3)),
    dict(x=-8, y=7, st=(0, 0, .03), l=((-6, 2), (5, -1), (-8, 4), (6, 0)), pan=(-34, -66, .28), ball=(0., 0., 0.), w=(-3, -3, -.12), ws=1.12, head=(-2, 0, .04), jaw=1.1, ne=(9, -58), fe=(-1, -62), fw=(3, -77), sp=-.6, tip=5, hat=(1, -3, .08), gas=.7, look=(-1.3, -.8), legs=(.4, .5)), dict(x=-20, y=0, st=(0, 1, -.13), l=((-3, 0), (6, 10), (-2, 0), (7, 13)), pan=(-34, -55, -.12), w=(-4, 1, -.10), ws=.94, head=(-2, 1, -.02), jaw=1.2, ne=(6, -52), fw=(4, -72), sp=-.2, tip=3, hat=(1, -5, .16), gas=.5, look=(-1.3, 0), legs=(.6, .7)), dict(st=(0, 1, -.08), l=((-3, 0), (6, 4), (-2, 0), (7, 6)), pan=(-32, -51, -.05), jaw=.9, tip=-2, hat=(1, -3, .10), legs=(.3, .3)),
    dict(x=-13, st=(0, 1, 0.), l=((-2, 0), (3, 0), (-2, 5), (3, 0)), pan=(-24, -49, .03), ball=(.30, 0., 0.), w=(-1, 0, 0.), ws=.97, head=(0, 1, -.02), jaw=.3, ne=(14, -50), fe=(-6, -60), fw=(-8, -69), sp=-2.3, tip=-1, hat=(0, 0, 0.), gas=.9, oven=.8, look=(-1.2, .8), legs=(-.1, 0)), dict(x=-6, st=(0, 0, .02), l=((0, 5), (0, 0), (0, 0), (0, 5)), pan=(-20, -50, 0.), ball=(.65, 1.5, 0.), w=(0, 0, 0.), ws=1.01, ne=(17, -49), tip=1), dict(x=-1, st=(0, 0, 0.), l=((0, 0), (0, 3), (0, 3), (0, 0)), ball=(.88, .5, 0.), tip=.3, sp=-2.5, gas=1., legs=(0, 0)))
def attack(i):
    if i == 0: return idle(0)
    f = figure(**{**AT[i], 't': i / 10}); out = ~f.solid
    if i == 3: sparks(f, [(f.p['fire'][0] + 21 * math.cos(j * 1.05), f.p['fire'][1] - 5 + 21 * math.sin(j * 1.05), 1.3) for j in range(6)])
    if i == 4: x, y = CX - 74, GROUND - 78; f.glow(jet(x, y, .10, 40, 15, .4, heat=.95, root=.9) * out, FIRE); fire_ball(f, x, y, 15, .3)
    if i == 5: x, y = CX - 112, GROUND - 42; f.glow(blast(x, y, 41, 1.15, 5) * (~f.solid) * (Y < GROUND), FIRE); sparks(f, [(x + (44 + 5 * (j % 3)) * math.cos(j * .57), min(GROUND - 1, y + (42 + 6 * (j % 3)) * math.sin(j * .57)), 1.6 if j % 2 else 1.) for j in range(11)]); dust(f, x, GROUND - 1, 8, 34, 1., 3)
    if i == 6: x, y = CX - 112, GROUND - 46; g = blast(x, y, 45, .95, 11); f.glow(np.where(blast(x + 3, y + 4, 29, 1., 4) > .3, 0, g) * (~f.solid) * (Y < GROUND), FIRE); f.smoke([(x + 22 * math.cos(j * 1.3), y - 10 + 18 * math.sin(j * 1.3), 9 - (j % 3) * 1.6, 1.) for j in range(8)], IRON[1:], seed=3)
    if i == 7: f.smoke([(CX - 112 + 24 * math.cos(j * 1.1), GROUND - 66 + 16 * math.sin(j * 1.7), 6.4 - (j % 3) * 1.6, .95) for j in range(8)], IRON[1:4], seed=5); sparks(f, [(CX - 112 + 34 * math.cos(j * 1.9), GROUND - 4 - (j * 7) % 20, .9) for j in range(6)])
    return f
CT = steps(BASE, None, dict(hold=0, nh=(20, -52), ne=(24, -56), head=(1, 0, .02), look=(1.2, .6), jaw=.1, sp=-2.2, tip=.6), dict(nh=(27, -50), ne=(27, -58), w=(2, 1, .08), head=(2, 1, .06), look=(1.6, .8), jaw=.4, tip=1.4, hat=(0, 0, .06)), dict(sp=None, book=(5, -50, .10, .35), nh=(13, -48), ne=(23, -52), fe=(-7, -55), fw=(-3, -48), w=(0, 0, 0.), head=(0, -1, -.02), look=(-.6, 1.6), jaw=.2, tip=-1, hat=(0, 0, 0.)), dict(book=(3, -50, .02, 1.), nh=(21, -47), ne=(25, -53), fe=(-15, -54), fw=(-17, -47), look=(-1.2, 1.8), eyes=1.1, tip=.4, ball=(1.1, 0., 0.)), dict(look=(1., 1.8), book=(3, -51, -.03, 1.), head=(0, -1, .03), jaw=.6, ball=(1.25, 0., 0.), tip=1), dict(look=(-1.2, 1.8), book=(3, -50, .03, 1.), head=(0, 0, -.03), jaw=.9, ball=(1.4, 1., 0.), tip=-.6), dict(look=(.8, 1.8), book=(3, -51, -.02, 1.), head=(0, -1, .02), jaw=.3, ball=(1.5, 2., 0.), tip=.8),
    dict(look=(-1.4, -.4), eyes=.72, jaw=.05, book=(3, -49, 0., .9), head=(-1, 1, -.06), ball=(1.45, 1., 0.), tip=0), dict(book=(8, -49, .16, .25), fe=(-7, -56), fw=(1, -47), nh=(16, -46), ne=(23, -51), eyes=1., look=(-1.2, .4), jaw=.6, ball=(1.25, 0., 0.)), dict(book=None, sp=-2.3, fe=(-6, -60), fw=(-9, -67), nh=(12, -53), ne=(19, -50), jaw=.4, ball=(1.1, 0., 0.), head=(0, 0, 0.)), None)
def cast(i):
    if i in (0, 11): return idle(0)
    k = {4: .45, 5: .8, 6: 1., 7: 1., 8: .7, 9: .3}.get(i, 0.)
    f = figure(**{**CT[i], 't': i / 12, 'pages': tuple((8 + (36 + 6 * (j % 2)) * math.cos(j * 1.05 + i * .42) * (.55 + .45 * k), -74 - 24 * k - 20 * math.sin(j * 1.05 + i * .42), .5 * math.sin(j * 2.3 + i)) for j in range(6) if math.sin(j * 1.05 + i * .42) > -.72) if 5 <= i <= 8 else ()}); out = ~f.solid
    if k:
        f.glow(np.maximum.reduce([tongue(CX + u, GROUND + .5, h * k, 10, 5 * math.sin(j * 2 + i), (i * .19 + j * .3) % 1, 1.5) for j, (u, h) in enumerate(((-36, 40), (-26, 74), (-12, 104), (6, 120), (22, 112), (35, 86), (44, 46)))]) * (.42 + .28 * k) * out * (Y < GROUND), ARCANE); sparks(f, [(CX + 4 + (40 + 7 * (j % 3)) * math.cos(j * 1.9 + i * .5), GROUND - 14 - (j * 29 + i * 8) % 100, 1.5 if j % 2 else 1.) for j in range(12)], ARCANE)
    return f
HT = steps(BASE, dict(x=7, st=(2, -3, .14), l=((-4, 10), (0, 0), (-5, 7), (0, 0)), w=(6, -8, .22), ws=1.10, head=(2, -1, .14), hat=(4, -9, .28), tip=5, pan=(-16, -56, .22), ball=(.6, 9., -6.), ne=(19, -56), fe=(-8, -66), fw=(-15, -76), sp=-2.9, eyes=1.15, look=(.8, -.8), jaw=1., legs=(.7, .9), door=.4, gas=.6), dict(x=12, st=(3, -4, .18), l=((-5, 13), (1, 0), (-6, 10), (1, 0)), w=(9, -12, .32), hat=(6, -14, .42), tip=7, ball=(.5, 14., -9.), fw=(-16, -79), legs=(.9, 1.1), door=.6), dict(x=10, st=(1, 1, .02), l=((-2, 0), (0, 0), (-3, 3), (0, 0)), w=(3, 2, .10), ws=.86, head=(1, 1, .04), hat=(1, -3, .10), tip=-4, pan=(-18, -48, .05), ball=(.55, 3., -3.), jaw=.6, look=(-.6, 0), legs=(-.2, -.1), door=.15, fw=(-10, -66), sp=-2.4, soot=.3), dict(x=6, st=(0, 0, 0.), l=((0, 0), (0, 0), (0, 0), (0, 0)), w=(1, 0, .03), ws=1.03, head=(0, 0, 0.), hat=(0, 0, 0.), tip=2, pan=(-19, -50, 0.), ball=(.7, 0., 0.), jaw=.1, door=0., gas=.9, look=(-1.2, 0), ne=(17, -49), fe=(-6, -60), fw=(-9, -68), sp=-2.5, legs=(.1, 0), soot=.2), dict(x=3, w=(0, 0, 0.), ws=1., tip=-1, ball=(.85, 0., 0.), gas=1., soot=.1, legs=(0, 0)), dict(x=1, tip=0, ball=(.95, 0., 0.), soot=0., jaw=.25), None)
def hurt(i): return idle(0) if i == 6 else figure(**{**HT[i], 't': i / 7})
DT = steps(BASE, dict(HT[0]), dict(HT[1]), dict(x=10, st=(1, 1, .02), l=((-2, 0), (0, 0), (-3, 3), (0, 0)), w=(3, 2, .10), ws=.86, head=(1, 1, .04), hat=(1, -3, .10), tip=-4, pan=(-18, -48, .05), ball=(.75, 2., 0.), jaw=.5, look=(-1., .6), legs=(-.2, -.1), door=.1, fe=(-6, -60), fw=(-10, -66), sp=-2.4, soot=.3, gas=.8, oven=.5), dict(x=9, st=(0, 0, 0.), l=((0, 0), (0, 0), (0, 0), (0, 0)), w=(1, 0, 0.), ws=1.02, head=(0, 0, -.04), hat=(0, 0, 0.), tip=1, pan=(-19, -50, 0.), ball=(.62, 0., 0.), gas=.55, oven=.3, jaw=.1, look=(-1.2, 1.2), door=0., legs=(0, 0)), dict(x=9, gas=.85, ball=(.42, 0., 0.), oven=.15, eyes=1.15, head=(-2, 1, -.10), fw=(-14, -61), fe=(-6, -56), sp=-3.0, tip=0), dict(gas=.25, ball=(.2, 0., 0.), oven=0., head=(-3, 2, -.14), jaw=.4), dict(gas=0., ball=(0., 0., 0.), head=(-1, 0, .02), eyes=1.2, look=(-1.4, 1.4), jaw=.6, fw=(-9, -66), sp=-2.2),
    dict(x=9, st=(0, 7, .05), l=((-7, 0), (6, 0), (-6, 0), (8, 0)), w=(0, -5, -.05), ws=1.08, hat=(0, -7, .06), tip=-5, door=.7, eyes=1.1, look=(-1, 0), jaw=.9, legs=(.5, .7), pan=(-20, -53, -.10)), dict(x=9, st=(0, 12.4, 0.), l=((-12, 0), (10, 0), (-9, 0), (12, 0)), w=(0, 2, 0.), ws=.80, head=(-1, 3, -.08), hat=(-3, 7, -.12), tip=4, door=1., jaw=.3, eyes=.5, legs=(-.3, -.2), pan=(-21, -49, -.03), fe=(-5, -56), fw=(-11, -52), sp=2.7, soot=.35), dict(w=(-1, 2, -.04), ws=.76, head=(-2, 4, -.14), hat=(-5, 11, -.16), tip=-1, jaw=0., eyes=.1), dict(ws=.72, head=(-2, 5, -.18), hat=(-6, 13, -.20), tip=0), dict(ws=.71))
def death(i):
    f = figure(**{**DT[min(i, len(DT) - 1)], 't': i / 17})
    if i in (6, 7): q = (CX - 11, GROUND - 54); f.smoke([(q[0] + 2.4 * math.sin(j * 1.4), q[1] - 5 - 6 * j - 7 * (i - 6), 5 - .7 * j, 1.1) for j in range(5)], IRON[1:], seed=i)
    if i in (8, 9): dust(f, CX + 10, GROUND - 1, 10, 46, .95 if i == 8 else .6, 3)
    f.gone = {11: .10, 12: .27, 13: .47, 14: .68, 15: .90, 16: 9}.get(i, 0); return f
CLIPS = dict(idle=(idle, 24), attack=(attack, 10), cast=(cast, 12), hurt=(hurt, 7), death=(death, 17)); STRIKES = dict(attack=[5]); VOICE, LIGHT, BITS = 'candle', FIRE, IRON
