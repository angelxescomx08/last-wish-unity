"""Usurero de Azufre: brimstone that learned to lend. He burns with a small blue flame, which is how he saves on candles."""
import kit; CANVAS = (280, 172, 166, 152); kit.canvas(*CANVAS)
from kit import *
ROCK = ramp('2c2412', '6e5a16', 'b89a1c', 'ecd63a', 'fcf58c', 'fffee0'); ROBE = ramp('160a22', '3a1648', '6a2a72', 'a04a98', 'd68cc0'); FUR = ramp('3c3650', '8a86a0', 'd0ccd4', 'faf6f0'); GOLD = ramp('50260c', 'b06a18', 'eeb034', 'ffe684'); IRON = ramp('12141e', '363c50', '6e7890', 'b8c2d0'); MELT = ramp('2a0810', '7a1a14', 'c2401c', 'f08838'); BLUE = ramp('16206a', '2a5ce0', '5aa8ff', 'b8e4ff', 'ffffff')
PALETTE = ROCK + ROBE + FUR + GOLD + IRON + MELT
#  hand: where he holds the scales from (their ring); bm: how the beam tilts; sw: how the pans swing; pan: (left, right) a pan pulled somewhere else, or None; e: elbow of that arm; e2, w2: elbow and wrist of the other one; heap: his money; stacks: how high the counted columns are; melt: how far he has melted; fl: his flames; fez: where it lies once there is no head under it; limbs: he still has hands
BASE = dict(x=0., y=0., lean=0., sq=1., wide=1., head=(0., 0., 0.), jaw=0., eyes=.9, brow=0., hand=(-38.5, -83.), e=(-26., -44.), bm=0., sw=0., pan=(None, None), e2=(27., -36.), w2=(9., -32.), open=0., back=0, tass=0., fl=1., t=0., stacks=0., melt=0., coins=(), wt=1., scale=1, fez=None, limbs=1)
def figure(**kw):
    p = dict(BASE); p.update(kw); f = Fig(); ml = p['melt']; at = bend(p['x'], p['y'], p['lean'], p['sq'], p['wide'], tall=78.); P = lambda *L: [at(q) for q in L]; F = lambda x, y: (CX + x, min(GROUND + .5, GROUND + y)); t = p['t']
    def shard(b, h, w, a, lo=0., r=ROCK, sh=.5):                     # one crystal: a lit face, a dark one, and the edge between them
        c, s = math.cos(a), math.sin(a); Z = lambda u, v: at((b[0] + u * c + v * s, b[1] + u * s - v * c)); k = 1 - .75 * ml
        L = [Z(-w, -2), Z(-w * .92, h * .62 * k), Z(-w * .1, h * k), Z(w * sh, h * .7 * k), Z(w, -2)]; m = f.slab(L, r, .74 + lo, .1, .25); e = [Z(-w * .1, h * k), Z(w * .22, h * .52 * k), Z(w * .1, -2)]; g = m & poly([e[0], e[1], e[2], Z(w, -2), Z(w * sh, h * .7 * k)]); f.ink(g, r, np.full((kit.H, kit.W), .42 + lo) - .12 * np.clip((Y - e[0][1]) / 30, 0, 1), .5); f.stroke(e[:2], r[-1], .5, m, 14); return m
    def coin(x, y, k=1., a=.35): f.orb(x, y, 2.9 * k, 2.9 * k * max(.42, abs(math.cos(a))), GOLD, .16)
    # his money, which he sits on so that it does not get cold
    f.form([F(x + p['x'] * .2, y) for x, y in ((-47, .5), (-40, -6), (-27, -12), (-8, -16), (10, -16), (28, -12), (40, -6), (47, .5))], GOLD, 7, -.12)
    for n in range(60):
        u = (n * .618) % 1; v = ((n * 7) % 8) / 7.; x = -44 + 89 * u; top = 15 * math.sin(math.pi * min(1, max(0, u))) ** .7; y = -1.4 - top * v
        coin(CX + x + p['x'] * .2, GROUND + y, 1., .4 + .6 * math.sin(n * 2.)) if n % 9 != 4 else f.form([F(x - 2.6, y), F(x, y - 2.8), F(x + 2.6, y), F(x, y + 2.6)], MELT if n % 2 else ROBE, 2, .2)
    # behind: the crystals that grow out of his back, some big and some still coming up
    BACK = (((25, -30), 14, 4.4, 1.12, -.22), ((26, -40), 27, 6.6, .70, -.14), ((3, -58), 27, 5., .06, -.24), ((19, -50), 26, 5., .60, -.22), ((11, -54), 41, 7.4, .30, -.10))
    for b, h, w, a, lo in BACK: shard(b, h, w, a, lo)
    def flames():
        for n, (k, h, w) in enumerate(((4, 17, 4.4), (1, 14, 3.9), (0, 9, 2.8))):
            b, l, _, a, _ = BACK[k]; l *= 1 - .75 * ml; q = at((b[0] + (l - 1) * math.sin(a), b[1] - (l - 1) * math.cos(a))); k = p['fl'] * (.86 + .14 * math.sin(tau * 3 * t + n)); f.glow(tongue(q[0], q[1] + 2, h * k, w * min(1, k + .2), 2.4 * math.sin(tau * 2 * t + n * 1.7) - p['lean'] * .2, t * 3 + n * .3) * (~f.solid), BLUE)
    if p['fl'] > .05: flames()
    def limb_of(s0, e, w, lo, there=None):                               # sleeve that opens, and out of it a forearm of rock
        a, b, c = at(s0), at(e), there or at(w); an = math.atan2(c[1] - b[1], c[0] - b[0]); n = (-math.sin(an), math.cos(an)); n = n if n[1] > 0 else (-n[0], -n[1]); g = (b[0] + (c[0] - b[0]) * .45, b[1] + (c[1] - b[1]) * .45)
        f.limb([b, ((b[0] + c[0]) / 2 + n[0], (b[1] + c[1]) / 2 + n[1]), c], (4.4, 4.2, 3.), ROCK, lo + .02, lambda q, d: .3 * (noise(X * .3, Y * .3, 5) - .5), n=24)
        f.form([(a[0] - 5, a[1] - 4), ((a[0] + b[0]) / 2 - 5, (a[1] + b[1]) / 2 - 4.4), (b[0] - n[0] * 6 - 1, b[1] - n[1] * 6), (g[0] - n[0] * 5.6, g[1] - n[1] * 5.6), (g[0] + n[0] * 9, g[1] + n[1] * 9), (b[0] + n[0] * 8.6 + 1, b[1] + n[1] * 8.6), (a[0] + 6, a[1] + 8), (a[0] + 5, a[1] - 3)], ROBE, 6, lo + .10)
        f.stroke([(a[0], a[1] + 2), (b[0], b[1] + 1), ((b[0] + g[0]) / 2, (b[1] + g[1]) / 2 + 3)], ROBE[1], .8); L = [(g[0] - n[0] * 5.8, g[1] - n[1] * 5.8), g, (g[0] + n[0] * 9, g[1] + n[1] * 9)]; f.limb(L, (2.6, 2.8, 2.6), FUR, lo + .06, lambda q, d: .5 * (noise(X * .5, Y * .5, 6) - .5), n=20)
    def claw(q, a, lo, grip=0.):                                     # four fingers of brimstone, each one a splinter
        for k in range(4): u = a - .66 + .44 * k; l = 8.6 - 1.4 * abs(k - 1.4); m = (q[0] + l * .55 * math.cos(u), q[1] + l * .55 * math.sin(u)); f.limb([q, m, (m[0] + l * .55 * math.cos(u + grip), m[1] + l * .55 * math.sin(u + grip))], (2.1, 1.8, .6), ROCK, lo + .10, n=14, line=ROCK[0])
        f.orb(q[0], q[1], 3.6, 3.3, ROCK, lo + .06)
    hx_, hy_ = F(*p['hand'])
    def scales():
        b = p['bm']; c, s = math.cos(b), math.sin(b); L = 15.5; f.limb([(hx_, hy_ - 1), (hx_, hy_ + 7)], (1.4, 1.4), GOLD, .1, n=10); o = (hx_, hy_ + 8)
        for k, i in ((1, 1), (-1, 0)):
            a = (o[0] + k * L * c, o[1] + k * L * s); q = p['pan'][i]; w = F(*q) if q else (a[0] + p['sw'] * 9 * (1 + .2 * k), a[1] + 22 - abs(p['sw']) * 2); an = math.atan2(w[0] - a[0], w[1] - a[1]) if not q else 0
            for d in (-8.4, 8.4, 0): f.stroke([a, ((a[0] + w[0]) / 2 + d * .4, (a[1] + w[1]) / 2 + (3 if q else 0)), (w[0] + d, w[1] + (0 if d else 1))], GOLD[1], .55, np.ones((kit.H, kit.W), bool), 60)
            def on():
                if k < 0:                                           # on his side of it, a weight with a ring; on yours, whatever you had
                    z = p['wt']; f.form([(w[0] - 5.4 * z, w[1] + 1), (w[0] - 6.6 * z, w[1] - 3), (w[0] - 4.4 * z, w[1] - 10 * z), (w[0] + 4.4 * z, w[1] - 10 * z), (w[0] + 6.6 * z, w[1] - 3), (w[0] + 5.4 * z, w[1] + 1)], IRON, 4 * z, .08, .14); r = np.hypot(X - w[0], Y - w[1] + 12 * z); f.flat((r < 3.2 * z) & (r > 1.6 * z) & (Y < w[1] - 9.4 * z), IRON[2]); f.stroke([(w[0] - 3.6 * z, w[1] - 7 * z), (w[0] - 4.6 * z, w[1] - 3)], IRON[3], .6)
                    if z > 1.3:                                     # how much per month
                        u = z * .9; f.stroke([(w[0] + 2.6 * u, w[1] - 8 * u), (w[0] - 2.6 * u, w[1] - 2 * u)], IRON[0], .5 * u); [f.flat(np.hypot(X - w[0] - k_ * 2.4 * u, Y - w[1] + (5 + k_ * -2.) * u) < 1.15 * u, IRON[0]) for k_ in (-1, 1)]; f.stroke([(w[0] - 5.4 * z, w[1] - 1.6), (w[0] + 5.4 * z, w[1] - 1.6)], IRON[1], .6)
                else:
                    for u, v in ((-3.6, -1), (3, -1), (0, -3.4), (-1, -5.4)): coin(w[0] + u, w[1] + v, .9, 1.1)
            on(); f.form([(w[0] - 9.6, w[1] - .6), (w[0] - 6, w[1] + 3.6), (w[0], w[1] + 5), (w[0] + 6, w[1] + 3.6), (w[0] + 9.6, w[1] - .6), (w[0], w[1] + .6)], GOLD, 3, .10); f.stroke([(w[0] - 8, w[1] + .6), (w[0], w[1] + 1.6), (w[0] + 8, w[1] + .6)], GOLD[3], .5)
        f.limb([(o[0] - L * c, o[1] - L * s), (o[0] - L * .5 * c, o[1] - L * .5 * s - 1.6), o, (o[0] + L * .5 * c, o[1] + L * .5 * s - 1.6), (o[0] + L * c, o[1] + L * s)], (1.2, 1.7, 2.1, 1.7, 1.2), GOLD, .16, n=50); f.orb(o[0], o[1], 3., 3., GOLD, .2); f.stroke([o, (o[0] + 5 * s, o[1] + 6 * c)], MELT[2], .7)
    def scale_arm(): scales() if p['scale'] else None; p['limbs'] and claw(F(p['hand'][0] + 1, p['hand'][1] - 1), 2.9, .08, 1.7)
    if p['limbs']: limb_of((-6, -50), p['e'], None, .0, F(p['hand'][0] + 3, p['hand'][1] + 2))
    # the robe: a cone of old velvet, spread over the money
    f.form(P((-10, -58), (-18, -44), (-22, -30), (-28, -18), (-34, -8, 1), (-22, -9), (-9, -11.6), (4, -9), (17, -11.6), (29, -8), (38, -7, 1), (32, -22), (27, -38), (20, -53), (6, -62)), ROBE, 13, .04, .06)
    for a, b, c, d in (((-14, -32), (-19, -20), (-23, -10), 1), ((0, -30), (-2, -18), (-6, -12), 0), ((12, -32), (15, -20), (16, -12), 1), ((20, -36), (26, -20), (31, -9), 0)): f.stroke(P(a, b, c), ROBE[d], 1.1); f.stroke([(x + 1.6, y) for x, y in P(a, b, c)], ROBE[3], .6)
    # the breast is bare rock between two bands of fur
    f.form(P((-12, -56), (-16, -40), (-13, -26), (-4, -18), (4, -28), (6, -44), (2, -58)), ROCK, 7, -.02, .3)
    for a, b, c in (((-10, -48), (-5, -42), (-9, -34)), ((-5, -42), (1, -39), (0, -30)), ((-9, -34), (-4, -29), (-5, -22))): f.stroke(P(a, b, c), ROCK[1], .7)
    fz = lambda q, d: .55 * (noise(X * .5, Y * .5, 6) - .5)
    f.limb(P((3, -60), (9, -46), (6, -30), (-3, -18), (-8, -12)), (6, 5., 4.2, 3.6, 3.), FUR, .04, fz, n=60); f.limb(P((-10, -59), (-18, -46), (-17, -32), (-13, -22), (-10, -13)), (4.6, 4.2, 3.6, 3., 2.6), FUR, .0, fz, n=60)
    if p['back']: scale_arm()
    if p['limbs']: limb_of((14, -50), p['e2'], p['w2'], -.02)
    for b, h, w, a, lo in (((12, -50), 15, 4.2, .22, .06), ((18, -49), 11, 3.6, .72, -.02), ((6, -52), 9, 3.2, -.14, .02)): shard(b, h, w, a, lo)      # and through the cloth of his shoulder
    w = P(p['w2'])[0]; p['limbs'] and claw(w, 2.7 + .5 * p['open'], .04, .5 * (1 - p['open']))
    if p['open'] < .5 and p['limbs']: coin(w[0] - 8, w[1] + 3, 1., .2)
    # head: a boulder with a nose, a beard of needles, and the fez of his profession
    hd = about((-3, -62), p['head'][2], p['head'][:2]); K = lambda *L: P(*[hd(q) for q in L]); j = p['jaw']
    def cut(L, v, lo=0.): m = poly(K(*L)) & f.solid; f.ink(m, ROCK, np.full((kit.H, kit.W), v) + .10 * (noise(X * .4, Y * .4, 4) - .5), .5); return m
    if j > .8: f.flat(ring(K((-17, -65), (-16, -60 + j), (-7, -57 + j), (3, -61 + j * .8), (4, -66))), MELT[0])
    for x, l, w, a in ((4, 13, 2.8, -.30), (-16, 12, 2.6, .20), (.6, 19, 3., -.12), (-12.6, 20, 3., .10), (-3.6, 25, 3.2, -.04), (-8.4, 28, 3.4, .03)):       # the beard: needles
        y = -62 + j; l *= 1 - .45 * ml; T_ = (x - l * a, y + l); m = f.slab(K((x - w, y - 1), (x + w, y - 1), (x + w * .7, y + l * .6), T_, (x - w * .8, y + l * .55)), ROCK, .72 + .1 * (x < -7), .1, .25); f.ink(m & poly(K((x + w * .1, y - 1), (x + w, y - 1), (x + w * .7, y + l * .6), T_)), ROCK, np.full((kit.H, kit.W), .40), .4)
    if j > .8: f.teeth(K((-15, -62 + j))[0], K((1, -62 + j))[0], 5, -2.4, GOLD, .7)
    h = f.form(K((-18, -65), (-20.6, -72), (-16.6, -80), (-8, -85), (4, -84.6), (11.6, -78), (10.6, -68), (4, -61.6), (-8, -60.6)), ROCK, 5, .08, .12, soft=False)
    cut(((3, -86), (13, -78), (11.4, -67), (4, -61), (2, -70)), .36); cut(((-19, -66), (-8, -60), (4, -61), (2, -70), (-6, -67)), .56); cut(((-17, -80), (-8, -86), (3, -86), (2, -77.6), (-13, -77)), .84); f.stroke(K((3, -85), (2, -77), (2, -70), (4, -62)), ROCK[4], .5); f.stroke(K((2, -70), (11, -73)), ROCK[1], .5)
    f.form(K((-21, -77.4 + p['brow']), (-13, -76.4 + 1.6 * p['brow']), (-7, -75.6 + 1.8 * p['brow']), (-2, -77.4 + p['brow']), (7, -79.6 - p['brow']), (7.6, -83), (-3, -80.6), (-8, -79.6), (-14, -81)), ROCK, 3, .14, soft=False)
    for e, r_, s in ((-14.8, 2.9, 1), (-1.6, 3.9, -1)):
        q = K((e, -72.6))[0]; f.flat((np.hypot(X - q[0], Y - q[1]) < r_ + .9) & h, MELT[0]); f.eye(q[0], q[1], r_, r_, BLUE, p['eyes'], (.3 + .3 * p['brow']) * s, MELT[0], cut=h)
        f.flat((np.abs(X - q[0] + .8) < .8) & (np.abs(Y - q[1]) < 1.4 * p['eyes']) & h, MELT[0])
    q = K((-1.6, -72.6))[0]; d = np.hypot(X - q[0], Y - q[1]); f.flat((np.abs(d - 5.4) < .75), GOLD[2]); f.stroke([(q[0] + 5, q[1] + 2), (q[0] + 9, q[1] + 8), (q[0] + 7, q[1] + 16)], GOLD[2], .5)
    m = f.form(K((-9.6, -76), (-14.4, -71), (-20.6, -65.4), (-19, -61.6), (-12, -61.4), (-6.6, -64.6), (-6.6, -71)), ROCK, 3, .16, soft=False); f.ink(m & poly(K((-9, -72), (-13, -65), (-20, -63), (-19, -61), (-11, -60), (-6, -64), (-6, -72))), ROCK, np.full((kit.H, kit.W), .48), .5); f.stroke(K((-10.4, -74.6), (-14.6, -70.4), (-19.6, -65.6)), ROCK[5], .6)
    if j <= .8: f.stroke(K((-15, -60.8), (-7, -61.4), (0, -63.4), (5, -67)), MELT[0], .9); q = K((-4, -62))[0]; f.flat((np.abs(X - q[0]) < 1) & (np.abs(Y - q[1]) < 1), GOLD[3])
    def fez():
        nonlocal K
        if p['fez']: fq = about((-2, -84), p['fez'][2]); K = lambda *L: [F(p['fez'][0] + u + 2, p['fez'][1] + v + 84) for u, v in (fq(q)[:2] for q in L)]
        fz_ = p['tass']; f.form(K((-11, -84), (-8.6, -97), (3, -99), (7, -84), (-2, -82)), ROBE, 5, .14); f.form(K((-8.6, -97), (-3, -98.6), (3, -99), (-2, -96.4)), ROBE, 2, .3, line=ROBE[1]); f.stroke(K((-11, -85.6), (-2, -84), (7, -86)), GOLD[2], .9); L = K((-3, -97.6), (4 + fz_, -99), (9 + 2 * fz_, -94), (10 + 4 * fz_, -87)); f.limb(L, (.8, .8, .9, 1.), GOLD, .1, n=30); q = L[-1]; f.form([(q[0] - 1.6, q[1] - 1), (q[0] + 1.6, q[1] - 1), (q[0] + 2.6 + fz_, q[1] + 5), (q[0] - 1.6 + fz_, q[1] + 5)], GOLD, 2, .2)
    if not p['fez']: fez()
    if not p['back']: scale_arm()
    if p['stacks'] > .02:                                           # counted, and in columns, so that nobody gets through
        for n, (x, l) in enumerate(((-47, 22), (-36, 36), (40, 40), (-24, 27), (29, 26), (17, 17), (-11, 16), (3, 11))):
            top = l * min(1.12, p['stacks'] * (1.25 - .06 * n))
            if top < 3: continue
            for k in range(int(top / 2.9)): u, y = CX + x + 1.1 * math.sin(k * 2.7 + n), GROUND - 1 - 2.9 * k; f.slab([(u - 5.6, y - 2.9), (u + 5.6, y - 2.9), (u + 5.6, y), (u - 5.6, y)], GOLD, .74, .75, .1); f.stroke([(u - 4, y - 1.4), (u - 1, y - 1.4)], GOLD[3], .5, None, 8)
            f.orb(u, y - 3.2, 5.4, 2.1, GOLD, .24); f.flat(np.hypot((X - u) / 3, (Y - y + 3.2) / 1) < 1, GOLD[2])
    if ml > .02:                                                    # brimstone melts the colour of blood
        q = (noise(X * .13, Y * .10, 14) * .5 + .5 * np.clip((GROUND - Y) / 90, 0, 1)) < ml * 1.05
        for a, b in zip(ROCK, (MELT[0], MELT[1], MELT[2], MELT[2], MELT[3], MELT[3])): f.rgb[q & f.solid & (f.rgb == np.array(a, np.uint8)).all(-1)] = b
        z = ml; m = f.form([F(x * z + p['x'], y) for x, y in ((-58, .5), (-44, -3.6), (-24, -6 - 3 * z), (0, -7 - 5 * z), (24, -6 - 2 * z), (44, -3.4), (56, .5))], MELT, 8, .02, .25); f.stroke([F((-40 + p['x']) * z, -3.4), F((-22 + p['x']) * z, -7), F((-6 + p['x']) * z, -8.6)], MELT[3], .9, m)
        for x in (-30, -14, 9, 27): f.orb(CX + x * z + p['x'], GROUND - 4 - 2 * math.sin(x), 2.4, 1.6, MELT, .3)
        if p['fl'] > .05:
            for n, (x, h) in enumerate(((-40, 13), (-27, 20), (-15, 15), (12, 17), (25, 22), (38, 12))): q = F(x * z + p['x'], -3 - 3 * z); f.glow(tongue(q[0], q[1], h * p['fl'] * z * (.8 + .3 * math.sin(n * 2 + t * 31)), 4.2, 2 * math.sin(t * 25 + n), t * 4 + n * .3) * (~f.solid | (Y > GROUND - 14)), BLUE)
    for q in p['coins']: x, y, a = q; coin(CX + x, min(GROUND - 1.4, GROUND + y), 1.1, a)
    if p['fez']: fez()
    f.p = p; return f
def idle(i):
    t, b, l, l2, l3 = sway(i); k = (i - 9) / 6.; toss = 0 < k < 1; cheat = {17: .4, 18: .8, 19: 1., 20: 1., 21: .7, 22: .3}.get(i, 0.)          # he tosses the coin and catches it; then he helps the scales a little
    return figure(t=t, sq=1 + .013 * b, lean=-.8 * l, head=(-.6 * l2 - 1.2 * cheat, .5 * l2 - (2 if toss else 0) * math.sin(math.pi * min(1, max(0, k))), .03 * l2 - .04 * cheat), hand=(-38.5 - .5 * l, -83 - 1. * b), bm=.10 * l2 - .22 * cheat, sw=.35 * l3, w2=(9, -32 + (.0 if not toss else 1.5) - (2.4 if i == 9 else 0)), open=1. if toss else 0., coins=((-1, -30 - 58 * k * (1 - k), k * 11),) if toss else (), tass=.7 * l3, eyes={3: .4, 4: .06, 5: .5}.get(i, .9), brow=-.5 * toss + .5 * cheat)
def behind(f, draw):                                                # light that passes at his back
    k, l, c = f.solid.copy(), f.lit.copy(), f.light.copy(); draw(); f.lit = np.where(k, l, f.lit); f.light[k] = c[k]
def spray(k, x, y, n=11, s=0): return tuple((x + (13 + 9 * (a % 4)) * k ** .8 * math.cos(a * 2.1 + s) * 1.2, min(-1.4, y - (30 + 9 * (a % 3)) * k * (2. - k) * abs(math.sin(a * 1.3 + s + .4)) + 14 * k * k * k), k * 5 + a) for a in range(n))
AT = steps(BASE, None, dict(lean=5, sq=.96, head=(2, 1, .06), hand=(-33, -88), e=(-26, -52), bm=.25, sw=-.7, brow=.7, tass=-.8, t=.1), dict(back=1, x=3, lean=10, sq=.94, wide=1.02, head=(2, 2, .12), hand=(7, -112), e=(-10, -84), bm=-.3, sw=-1., wt=1.15, brow=1., tass=1., fl=1.2, w2=(4, -38), t=.2), dict(x=6, lean=16, sq=.92, wide=1.03, head=(3, 3, .20), hand=(34, -104), e=(14, -86), bm=.35, pan=((50, -78), (72, -98)), wt=1.35, brow=1.2, tass=2., fl=1.4, t=.3),
    dict(x=-12, lean=-9, sq=1.05, wide=.98, head=(-2, -1, -.14), jaw=5., hand=(-32, -114), e=(-24, -88), bm=.15, pan=((-68, -121), (4, -126)), wt=1.8, eyes=1.1, tass=-3., fl=1.6, w2=(12, -44), e2=(29, -46), t=.4), dict(back=0, x=-22, lean=-21, sq=.90, wide=1.05, head=(-3, 4, -.26), jaw=6., hand=(-79, -60), e=(-46, -46), bm=-.25, pan=((-106, -4), (-76, -94)), wt=2.7, eyes=1.2, tass=-4., fl=1.2, e2=(26, -46), w2=(18, -54), open=1., t=.5, coins=spray(.55, -104, -18)), dict(x=-22, lean=-19, sq=.89, head=(-3, 5, -.20), jaw=3., hand=(-77, -55), e=(-45, -40), bm=-.15, pan=((-106, -4), (-63, -26)), tass=1., fl=1., w2=(14, -46), t=.6, coins=spray(1.1, -104, -18)),
    dict(x=-13, lean=-7, sq=.95, wide=1.02, head=(-1, 1, -.05), jaw=0., hand=(-54, -76), e=(-37, -50), bm=-.3, pan=((-78, -30), (-46, -46)), wt=1.7, eyes=.9, brow=.6, tass=2., w2=(10, -36), e2=(27, -38), open=0., t=.7, coins=spray(1.6, -104, -18)), dict(x=-4, lean=3, sq=.97, wide=1., head=(1, 1, .04), hand=(-42, -86), e=(-28, -47), bm=.25, pan=(None, None), sw=.9, wt=1.25, brow=.3, tass=-1., t=.85, coins=spray(1.9, -104, -18)), dict(x=-1, lean=1, sq=.99, head=(0, 0, .01), hand=(-41, -83), e=(-27, -44), bm=-.10, sw=-.4, wt=1.05, brow=0., tass=.5, coins=(), e2=(27, -36), w2=(9, -32), t=.95))
def attack(i):
    f = idle(0) if i == 0 else figure(**AT[i])
    if i == 4: behind(f, lambda: sweep(f, CX - 14, GROUND - 58, 88, 5.7, 4.0, 17, .95, BLUE))
    if i == 5: behind(f, lambda: (sweep(f, CX - 26, GROUND - 46, 92, 4.6, 3.2, 13, .6, BLUE), f.glow(blast(CX - 106, GROUND - 14, 33, 1.1, 5, .85), BLUE))); dust(f, CX - 104, GROUND - 1, 8, 32, 1.1, 3); sparks(f, [(CX - 104 + 36 * math.cos(a), GROUND - 14 - 30 * abs(math.sin(a * 1.7)), 1.3) for a in range(9)], BLUE)
    if i == 6: behind(f, lambda: f.glow(blast(CX - 108, GROUND - 28, 24, .36, 7), BLUE)); dust(f, CX - 104, GROUND - 2, 8, 38, .75, 3)
    return f
def lent(i, k): return tuple((-40 + 80 * ((a * .618 + i * .13) % 1), -30 - 50 * ((a * .37 + i * .21) % 1) * k, i * 1.4 + a) for a in range(6)) if 3 <= i <= 6 else ()
CT = steps(BASE, None, dict(lean=2, head=(-1, 3, -.10), hand=(-38, -72), e=(-27, -40), bm=0., sw=.5, eyes=.6, tass=.5, t=.08), dict(scale=0, lean=0, sq=.95, wide=1.02, head=(-2, 5, -.18), hand=(-34, -40), e=(-30, -34), w2=(22, -36), e2=(33, -38), open=1., eyes=.7, stacks=.22, fl=1.1, t=.17), dict(sq=.98, head=(-2, 3, -.14), hand=(-38, -52), e=(-31, -38), stacks=.5, jaw=1.5, eyes=.9, fl=1.4, t=.25), dict(sq=1.03, wide=1., head=(1, -2, .06), hand=(-34, -63), e=(-30, -46), w2=(34, -62), e2=(33, -46), stacks=.85, jaw=4., eyes=1.15, brow=-.7, fl=1.8, tass=-1.5, t=.33), dict(sq=1.02, hand=(-37, -56), w2=(37, -56), stacks=1., head=(-2, 0, -.12), jaw=1., t=.42, tass=1.), dict(head=(2, 0, .12), hand=(-35, -60), w2=(35, -52), jaw=2.4, t=.5, tass=-1.), dict(head=(-2, 0, -.12), hand=(-37, -55), w2=(37, -58), jaw=1., t=.58, tass=1.), dict(head=(1, -1, .04), hand=(-35, -60), w2=(35, -60), jaw=3.6, fl=1.6, t=.67, tass=0.), dict(sq=.97, head=(0, 2, -.06), hand=(-36, -48), e=(-30, -38), w2=(24, -40), stacks=.45, jaw=0., eyes=.9, brow=0., fl=1.2, t=.75), dict(scale=1, sq=.99, head=(0, 1, -.02), hand=(-40, -78), e=(-27, -42), w2=(10, -33), e2=(27, -36), open=0., stacks=0., bm=.2, sw=-.6, fl=1., t=.88), None)
def cast(i):
    if i in (0, 11): return idle(0)
    f = figure(**{**CT[i], 'coins': lent(i, 1.)}); k = {4: .8, 5: 1., 6: 1., 7: 1., 8: .7}.get(i, 0)
    if k:                                                           # the fire he saves on, all at once
        def halo():
            for n in range(11): a = math.pi * (.04 + .092 * n); x, y = CX + 2 - 60 * math.cos(a), GROUND - 26 - 66 * math.sin(a); f.glow(tongue(x, y + 6, (17 + 5 * math.sin(n * 2.3 + i * 2)) * k, 4.4, 2 * math.sin(i * 2.1 + n), i * .23 + n * .3), BLUE)
        behind(f, halo)
    return f
HT = steps(BASE, dict(x=7, lean=14, sq=.97, head=(4, -2, .30), jaw=6., eyes=1.1, brow=-1., hand=(-34, -96), e=(-24, -66), bm=.5, sw=-1.3, tass=-4., fl=.4, e2=(32, -52), w2=(24, -66), open=1., coins=spray(.5, 0, -30), t=.1), dict(x=12, lean=19, sq=.94, head=(6, 0, .42), hand=(-27, -102), e=(-18, -74), bm=.7, sw=-2., tass=-5., fl=.25, w2=(26, -72), coins=spray(.95, 0, -30), t=.2), dict(x=9, lean=9, sq=.95, head=(3, 1, .18), jaw=2.5, eyes=.6, hand=(-34, -88), e=(-23, -56), bm=.1, sw=1., tass=2., fl=.7, e2=(29, -42), w2=(18, -50), coins=spray(1.4, 0, -30), t=.35), dict(x=5, lean=2, sq=.97, head=(0, 2, -.04), jaw=0., eyes=.8, brow=1., hand=(-39, -82), e=(-26, -46), bm=-.25, sw=-.6, tass=1., fl=1.2, e2=(27, -37), w2=(10, -34), open=0., coins=spray(1.8, 0, -30), t=.5), dict(x=2, lean=0, sq=.99, head=(0, 1, 0.), brow=.7, hand=(-41, -83), bm=.12, sw=.4, tass=-.4, fl=1.1, coins=spray(2., 0, -30), t=.7), dict(x=0, sq=1., head=(0, 0, 0), brow=.3, bm=0., sw=0., tass=0., fl=1., e=(-27, -44), e2=(27, -36), w2=(9, -32), coins=(), t=.9), None)
def hurt(i): return idle(0) if i == 6 else figure(**HT[i])
DT = steps(BASE, dict(HT[0]), dict(HT[1]), dict(x=8, lean=5, sq=1.02, head=(1, -2, .04), jaw=3., eyes=1.2, brow=-1., hand=(-32, -86), e=(-23, -54), bm=-.2, sw=.8, tass=1.5, fl=1.9, e2=(30, -46), w2=(20, -58), melt=.10, coins=(), t=.3), dict(x=6, lean=1, sq=1.0, head=(0, 0, -.10), jaw=5., hand=(-35, -80), bm=.4, sw=-.6, tass=-1., fl=2.6, melt=.22, t=.4), dict(x=4, lean=-4, sq=.90, wide=1.04, head=(-1, 3, -.18), jaw=6., hand=(-38, -66), e=(-27, -44), bm=-.4, w2=(18, -44), fl=2.4, melt=.38, t=.5), dict(x=3, lean=-6, sq=.72, wide=1.10, head=(-2, 5, -.22), jaw=5., eyes=1., hand=(-42, -46), e=(-30, -32), bm=-.2, pan=((-62, -14), (-28, -18)), w2=(16, -36), fl=1.9, melt=.58, t=.6), dict(limbs=0, x=2, sq=.48, wide=1.18, head=(-2, 6, -.2), jaw=3., eyes=.8, hand=(-46, -22), pan=((-66, -3), (-32, -4)), bm=.08, fez=(-1, -46, -.12), fl=1.5, melt=.80, t=.7), dict(sq=.26, wide=1.26, jaw=1., eyes=.4, hand=(-47, -12), fez=(0, -25, .10), fl=1.2, melt=1., t=.8), dict(sq=.12, wide=1.3, jaw=0., eyes=0., fez=(1, -13, -.14), fl=.95, t=.9), dict(sq=.08, fez=(2, -10, .16), fl=.6, t=1.), dict(fez=(3, -10, .10), fl=.3, t=1.1))
def death(i):
    f = figure(**DT[min(i, len(DT) - 1)])
    if 5 <= i <= 10: f.smoke([(CX + 14 * math.sin(a * 2.3), GROUND - (28 if i < 8 else 14) - 11 * a - 4 * (i - 5), (7 - .9 * a) * (1 - .12 * (i - 5)), 1.) for a in range(6)], SMOKE, seed=i)
    f.gone = {11: .10, 12: .27, 13: .47, 14: .68, 15: .90, 16: 9}.get(i, 0); return f
CLIPS = dict(idle=(idle, 24), attack=(attack, 10), cast=(cast, 12), hurt=(hurt, 7), death=(death, 17)); STRIKES = dict(attack=[5]); VOICE, LIGHT, BITS = 'slotmachine', BLUE, ROCK
