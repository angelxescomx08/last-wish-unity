"""El Dragón del Tesoro: old, fat and rich. He has not flown in three hundred years, because the gold would stay alone. He counts it by ear: that is what those ears are for."""
import kit; CANVAS = (444, 216, 270, 196); kit.canvas(*CANVAS)
from kit import *
HIDE = ramp('150a24', '301448', '54266a', '82408c', 'b66ca6', 'eeb6bc'); BELLY = ramp('3c2440', '7a5060', 'b88c74', 'e4c494', 'fff0c4'); GOLD = ramp('3a1a10', '7e4614', 'c48420', 'f2bc38', 'ffe67c', 'fffbd8'); HORN = ramp('2a2230', '645664', 'a89a90', 'e2d8c0', 'fffaea'); WEB = ramp('200c2c', '4a1c4c', '7c3462', 'ae5e78'); GEMS = ramp('0e4a48', '1ea07e', '8cf0b0'); RUBY = ramp('5a0c2c', 'c82448', 'ff9a9a'); WOOD = ramp('24121a', '54302a', '8c5638', 'c48a58')
MOLTEN = ramp('5c2c08', 'b46c12', 'f0b024', 'ffe25a', 'fff7b4', 'ffffff'); EYE = ramp('0c3a2c', '149058', '64ec7c', 'd8ffb0', 'ffffff'); PALETTE = HIDE + BELLY + GOLD + HORN + WEB + GEMS + RUBY + WOOD
MOUND = [(-106, .5, 1), (-100, -8), (-84, -15), (-64, -25), (-40, -31), (-10, -36), (30, -39), (66, -36), (90, -24), (104, -10), (110, .5, 1)]
_COINS = {}
def coins(seed=0, dy=0.):
    """The hoard as a texture: every pixel knows which coin it belongs to. Worked out once."""
    key = (seed, round(dy), X.shape)
    if key in _COINS: return _COINS[key]
    cw, ch = 6., 3.7; x, y = X - CX + 400, Y - GROUND + 400 - dy; gx, gy = np.floor(x / cw), np.floor(y / ch); top = np.full(X.shape, -1.); val = np.zeros(X.shape); gem = np.zeros(X.shape, int); h = lambda a, b, s: ((np.sin(a * 127.1 + b * 311.7 + s * 74.7 + seed) * 43758.5453) % 1)
    for j in (-1, 0, 1):
        for i in (-1, 0, 1):
            a, b = gx + i, gy + j; r = h(a, b, 1); px, py = (a + .5 + .7 * (h(a, b, 2) - .5) + .5 * (b % 2)) * cw, (b + .5 + .6 * (h(a, b, 3) - .5)) * ch; tl = (h(a, b, 4) - .5) * .9; dx, dy_ = x - px, y - py; u, v = dx * np.cos(tl) + dy_ * np.sin(tl), -dx * np.sin(tl) + dy_ * np.cos(tl); d = np.hypot(u / 4.1, v / (1.5 + 1.2 * h(a, b, 5))); m = (d < 1) & (r > top)
            top[m] = r[m]; k = np.where(d > .74, .34, .60 + .26 * r - .10 * (u + v) / 4) + np.where((d < .42) & (d > .2), -.10, 0); val[m] = k[m]; gem[m] = (h(a, b, 6)[m] > .965) * 1 + (h(a, b, 6)[m] < .03) * 2
    val[top < 0] = .10; _COINS[key] = (val, gem); return val, gem
def scales(ox, oy, s=6.5, k=1.):
    """Overlapping scales, that move with what they cover."""
    u, v = (X - ox) / s, (Y - oy) / (s * .66); row = np.floor(v); u = u + .5 * (row % 2); a, b = u - np.floor(u) - .5, v - row; e = b - (.02 + .90 * np.sqrt(np.clip(1 - 4.1 * a * a, 0, 1))); return k * np.where(np.abs(e) < .16, -.15, np.where(e < 0, .06 - .10 * b, -.05)) - .035
#  b: how far the body has gone; puff: the breath he is holding. neck: from the shoulders to the nape. head: the middle of the skull and its turn. mono: 1 on the eye, 0 hanging from its chain. wing: 0 folded .. 1 open. e1, h1: near elbow and hand; e2, h2: the far ones. coin: turn of the coin he is looking at (None: he does not have it). heat: the gold that rises through the throat. tail: its points
BASE = dict(b=(0., 0.), puff=0., neck=((10., -78.), (0., -106.), (-18., -119.), (-36., -108.)), head=(-47., -96., 0.), jaw=.0, eye=.5, eye2=.42, brow=0., ear=0., mono=1., wing=0., flap=0., e1=(-16., -45.), h1=(-52., -33.), claw=.2, e2=(-54., -44.), h2=(-82., -53.), coin=0., heat=0., tail=((82., -44.), (108., -34.), (114., -14.), (88., -5.), (56., -7.), (26., -12.), (10., -20.)), low=0., gold=0., t=0., fly=(), glint=(), smoke_=0., whisk=0.)
def coin(f, x, y, a, r=4.6, lo=.2):
    w = max(.22, abs(math.cos(a))); f.orb(x, y, r * w, r, GOLD, lo + .12 * math.sin(a), line=GOLD[0])
    if w > .5: f.flat((np.hypot((X - x) / w, Y - y) < r * .62) & (np.hypot((X - x) / w, Y - y) > r * .36), GOLD[2])
def figure(**kw):
    p = dict(BASE); p.update(kw); f = Fig(); bx, by = p['b']; t = p['t']; lw = p['low']; G = lambda *L: [(CX + q[0], min(GROUND + .5, GROUND + q[1])) + tuple(q[2:]) for q in L]; B = lambda *L: G(*[(q[0] + bx, q[1] * (1 - .18 * lw) + by) + tuple(q[2:]) for q in L]); pf = p['puff']; SC = scales(CX + bx, GROUND + by, 8.6); S5 = scales(CX + round(p['head'][0]), GROUND + round(p['head'][1]), 6.4, .75)
    # a wing: too small for him now, and moth-eaten
    def wing(ox, oy, lo, far=0):
        w, fl = p['wing'], p['flap']; a = lambda x0, y0, x1, y1: (ox + x0 + (x1 - x0) * w, oy + y0 + (y1 - y0) * w + fl * 6)
        r, s, w1 = (ox, oy), a(2, -20, 12, -26), a(12, -40, 24, -52); T = [a(44, -30, 86, -56), a(48, -14, 92, -28), a(40, 2, 78, -2), a(24, 10, 46, 8)]; mid = lambda u, v, k: ((u[0] + v[0]) / 2 + (w1[0] - (u[0] + v[0]) / 2) * k, (u[1] + v[1]) / 2 + (w1[1] - (u[1] + v[1]) / 2) * k)
        m = f.form(B(r, s, w1 + (1,), T[0] + (1,), mid(T[0], T[1], .24), T[1] + (1,), mid(T[1], T[2], .22), T[2] + (1,), mid(T[2], T[3], .2), T[3] + (1,)), WEB, 6, lo + .06, .16, 2 + far)
        for q in T: f.limb(B(w1, ((w1[0] + q[0]) / 2 + 2, (w1[1] + q[1]) / 2 - 2), q), (2.2, 1.7, .7), HIDE, lo + .1, n=34)
        if not far:                                                # a patch, sewn on
            q = B(((w1[0] + T[1][0] + T[2][0]) / 3, (w1[1] + T[1][1] + T[2][1]) / 3 + 1))[0]; f.slab([(q[0] - 5, q[1] - 4), (q[0] + 4, q[1] - 5), (q[0] + 5, q[1] + 4), (q[0] - 4, q[1] + 5)], BELLY, .42); [f.stroke([(q[0] + u * 5.5, q[1] + v * 5.5), (q[0] + u * 3.6, q[1] + v * 3.6)], HORN[3], .5) for u, v in ((-1, -.4), (-1, .5), (1, -.5), (1, .4), (-.3, -1), (.5, -1), (-.3, 1), (.4, 1))]
        f.limb(B(r, s, w1), (6, 4.4, 3.4), HIDE, lo + .08, lambda q, d: SC * .6, n=34); q = B(w1)[0]; f.form([(q[0] - 3, q[1] + 1), (q[0] - 5, q[1] - 9, 1), (q[0] + 3, q[1] - 1)], HORN, 2, .1)
    wing(6, -98, -.16, 1)
    # the tail comes round the hoard and shuts it; its root is behind the body
    TW = (15, 12, 9, 7, 5, 3.4, 1.8); T = G(*p['tail'])
    def tail(front):
        m, v, q_, d = tube(T, TW, 90)
        if front: m = m & (q_ > .17)
        e = grow(m) & ~m & f.solid & ~(tm if front else m); f.rgb[e] = HIDE[0]; f.lit &= ~e; f.ink(m, HIDE, v + .04 + SC * .8)
        for u in (.03, .12, .22, .32, .42, .52, .62, .72, .82):
            if front and u < .2: continue
            q, q2 = curve(T, u), curve(T, u + .02); a = math.atan2(q2[1] - q[1], q2[0] - q[0]); w = np.interp(u, np.linspace(0, 1, 7), TW) - 1.; nx, ny = math.sin(a), -math.cos(a); k = .7 + .5 * (1 - u); f.form([(q[0] + nx * w - math.cos(a) * 2.8 * k, q[1] + ny * w - math.sin(a) * 2.8 * k, 1), (q[0] + nx * (w + 6 * k) + math.cos(a) * 2, q[1] + ny * (w + 6 * k) + math.sin(a) * 2, 1), (q[0] + nx * w + math.cos(a) * 2.8 * k, q[1] + ny * w + math.sin(a) * 2.8 * k, 1)], HORN, 2, -.02)
        if front: e, e0 = T[-1], curve(T, .95); a = math.atan2(e[1] - e0[1], e[0] - e0[0]); f.form([(e[0] + math.cos(a + u) * v, e[1] + math.sin(a + u) * v) + z for u, v, z in ((0, 13, (1,)), (1.4, 7.4, (1,)), (3.14, 1, ()), (-1.4, 7.4, (1,)))], HIDE, 3, .14); q = curve(T, .86), curve(T, .90); f.limb([q[0], q[1]], (4.4, 4.2), GOLD, .1, n=6)
        return m
    tm = tail(False)
    # the hill of a body
    m = f.form(B((-30, -40), (-32 - 6 * pf, -62), (-22 - 7 * pf, -86 - 3 * pf), (0, -104 - 5 * pf), (24, -113 - 6 * pf), (52, -108 - 5 * pf), (76 + 2 * pf, -88 - 3 * pf), (88 + 3 * pf, -60), (86, -30), (30, -22), (-20, -26)), HIDE, 24, .05, add=SC)
    for k in range(8):                                             # the crest of the back
        u = k / 7; q = curve(B((-2, -104 - 5 * pf), (24, -113 - 6 * pf), (52, -108 - 5 * pf), (76 + 2 * pf, -88 - 3 * pf), (88 + 3 * pf, -60)), u); a = -1.9 + 2. * u; s = 6 + 3 * math.sin(math.pi * u); f.form([(q[0] - math.sin(-a) * 4.6 * 0 + math.cos(a + 1.57) * 4.6, q[1] + math.sin(a + 1.57) * 4.6, 1), (q[0] + math.cos(a + .35) * s * 1.35, q[1] + math.sin(a + .35) * s * 1.35, 1), (q[0] + math.cos(a - 1.57) * 4.6, q[1] + math.sin(a - 1.57) * 4.6, 1)], HORN, 3, -.04)
    wing(34, -100, .02)
    # chest and belly: plates, with the coins of three centuries stuck between them
    bl = f.form(B((-30, -40), (-33 - 8 * pf, -62), (-22 - 9 * pf, -86 - 3 * pf), (-6, -96), (4, -80), (8, -58), (4, -30), (-18, -24)), BELLY, 9, .0)
    for k in range(7): y = -90 + k * 9.6; f.stroke(B((-34 - 8 * pf, y + 5), (-14, y + 8), (8, y - 2)), BELLY[0], .9, bl); f.stroke(B((-34 - 8 * pf, y + 6.6), (-14, y + 9.6), (8, y - .4)), BELLY[4], .5, bl)
    # hind leg, folded like a hen's
    th = f.form(B((30, -26), (28, -50), (42, -68), (62, -68), (78, -54), (80, -32), (62, -22)), HIDE, 13, .08, add=scales(CX + bx + 3, GROUND + by, 7.5)); f.stroke(B((29, -40), (32, -56), (44, -66), (58, -67)), HIDE[0], .8, th)
    # the hoard comes up to his elbows
    val, gem = coins(); m = ring(G(*MOUND)); edge = relief(m, 12); e = grow(m) & ~m & f.solid; f.rgb[e] = GOLD[0]; f.ink(m, GOLD, np.clip(val * (.66 + .5 * edge), 0, .99), .25); f.flat(m & (gem == 1) & (val > .4), GEMS[1]); f.flat(m & (gem == 1) & (val > .76), GEMS[2]); f.flat(m & (gem == 2) & (val > .4), RUBY[1]); f.flat(m & (gem == 2) & (val > .76), RUBY[2]); f.lit &= ~m
    def loot():
        # a chest, a cup, a crown that nobody came back for, and somebody who did come
        f.slab(G((62, -26), (64, -8), (88, -5), (90, -22)), WOOD, .55, .2, .1); f.form(G((60, -26), (61, -34), (74, -38), (89, -34), (91, -22)), WOOD, 5, .10); f.stroke(G((61, -26), (90, -21.6)), GOLD[3], 1.2)
        for x in (67, 82): f.stroke(G((x, -35.6 + (x - 67) * .1), (x + .6, -7)), GOLD[2], 1.2)
        q = G((75, -22))[0]; f.orb(q[0], q[1], 3, 3.2, GOLD, .1); f.flat((np.abs(X - q[0]) < .8) & (np.abs(Y - q[1]) < 1.6), GOLD[0])
        f.form(G((-92, -31, 1), (-91, -22), (-86, -18), (-81, -22), (-79, -31, 1)), GOLD, 3, .02); f.limb(G((-85.6, -19), (-85, -12)), (1.4, 1.8), GOLD, .05, n=8); f.stroke(G((-92, -30.4), (-79, -30.4)), GOLD[5], .7); q = G((-86, -25))[0]; f.flat(np.hypot(X - q[0], Y - q[1]) < 1.8, RUBY[1]); f.flat(np.hypot(X - q[0] + .6, Y - q[1] + .6) < .8, RUBY[2])
        x, y = G((-34, -13))[0]; f.form([(x - 7, y - 2), (x - 6, y - 8), (x, y - 10.4), (x + 6, y - 8), (x + 7, y - 1), (x + 4, y + 2), (x + 3.4, y + 6), (x - 4, y + 6), (x - 4.6, y + 2)], HORN, 4, .08); [f.flat(np.hypot(X - x - u, Y - y + 1.6) < 1.9, HORN[0]) for u in (-3.4, 2.4)]; [f.stroke([(x - 2.6 + u * 2.2, y + 3), (x - 2.6 + u * 2.2, y + 6)], HORN[0], .5) for u in range(3)]; f.form([(x - 9, y - 5), (x - 7, y - 12), (x, y - 15), (x + 7, y - 12), (x + 9, y - 5), (x, y - 7.6)], GEMS and HORN, 3, -.24); f.stroke([(x - 8, y - 5.6), (x, y - 8), (x + 8, y - 5.6)], HORN[1], .8)
    loot()
    tail(True)
    def arm(s0, e, h, lo, near):
        s0, e, h = B(s0)[0], G(e)[0], G(h)[0]; a = math.atan2(h[1] - e[1], h[0] - e[0]); f.limb([s0, e, h], ((13.5, 10, 6.4) if near else (11, 8, 5.4)), HIDE, lo, lambda q, d: SC * .6, n=44); c, s = math.cos(a), math.sin(a); K = lambda *L: [(h[0] + u * c - v * s, h[1] + u * s + v * c) + tuple(z) for u, v, *z in L]; q0, q1 = curve([s0, e, h], .80), curve([s0, e, h], .90)
        f.limb([q0, q1], (8.2, 7.6) if near else (6.6, 6.2), GOLD, .06, lambda q, d: .14 * (np.abs(q - .5) < .2), n=8)
        return h, K
    def claws(h, K, lo, op, n=4, z=1.):
        f.form(K((-4, -7 * z), (6, -7.4 * z), (12, -4 * z), (12, 5 * z), (5, 8 * z), (-4, 6 * z)), HIDE, 4, lo + .06)
        for k in range(n):
            v = (-6 + k * 12 / (n - 1)) * z; sp = v * (.25 + .5 * op); q = K((8, v * .9), (15 * z + 2 * op, v + sp * .7 - 2), (20 * z + 3 * op, v + sp + 2.4 * (1 - op))); f.limb(q, (3.6 * z, 3.2 * z, 2.6 * z), HIDE, lo + .12, n=16)
            r = K((19 * z + 3 * op, v + sp + 2. * (1 - op)), (25 * z + 4 * op, v + sp * 1.2 + 3 - 2 * op), (29 * z + 4 * op, v + sp * 1.2 + 9 - 6 * op)); f.limb(r, (2.7 * z, 2. * z, .6), HORN, .10, n=18)
            if k in (1, 2) and n == 4: q = K((13.4 * z + 2 * op, v + sp * .6 - 1.6))[0]; f.orb(q[0], q[1], 2.2, 3.6 * z, GOLD, .14)
    # the far arm lifts a coin up to the light
    h, K = arm((-14, -74), p['e2'], p['h2'], -.16, False)
    if p['coin'] is not None: q = K((25, -1))[0]; coin(f, q[0], q[1], p['coin'], 7.4)
    claws(h, K, -.12, .15 if p['coin'] is not None else .8, 3, .8)
    # neck
    N = B(*p['neck'][:2]) + G(*p['neck'][2:]); f.limb(N, (22, 17, 14.5, 13), HIDE, .05, lambda q, d: SC, n=70)
    cn = lambda u, o: (lambda q, q2: (lambda a, w: (q[0] - math.sin(a) * w * o, q[1] + math.cos(a) * w * o))(math.atan2(q2[1] - q[1], q2[0] - q[0]), np.interp(u, (0, .33, .66, 1), (22, 17, 14.5, 13))))(curve(N, u), curve(N, min(1, u + .02)) if u < .98 else curve(N, 1.) + (curve(N, 1.) - curve(N, .98)))
    F_ = [cn(u, -.62) for u in (.0, .2, .4, .6, .8, .96)]; F2 = [cn(u, -1.04) for u in (.96, .8, .6, .4, .2, .0)]; fr = f.form(F_ + F2, BELLY, 5, .0, soft=True)
    for u in np.linspace(.04, .94, 9): f.stroke([cn(u, -1.05), cn(u, -.6)], BELLY[0], .9, fr)
    if p['heat'] > .05: g = np.where(fr | bl & ~f.lit & (f.rgb == np.array(BELLY[4], np.uint8)).all(-1) & False, min(1., p['heat']) * (.22 + .62 * noise(X * .22, Y * .22 + t * 9, 6)), 0); f.glow(np.where(g > .2, g, 0), MOLTEN)
    for u in (.10, .24, .38, .52, .66, .80, .93): q, q1 = cn(u, .94), cn(u, 1.5); d = curve(N, min(1, u + .03)) - curve(N, max(0, u - .03)); l = math.hypot(*d) or 1; f.form([(q[0] - d[0] / l * 4, q[1] - d[1] / l * 4, 1), (q1[0] - d[0] / l * 3, q1[1] - d[1] / l * 3, 1), (q[0] + d[0] / l * 4, q[1] + d[1] / l * 4, 1)], HORN, 3, -.02)
    # head
    hd = about((0, 0), p['head'][2], p['head'][:2], 1.12); Q = lambda *L: G(*[hd(q) for q in L]); j = p['jaw'] * 13; ea = p['ear']
    def horn(ox, oy, lo): P_ = Q((ox + 8, oy - 13), (ox + 20, oy - 25), (ox + 36, oy - 31), (ox + 50, oy - 25), (ox + 55, oy - 13)); f.limb(P_, (6.4, 5.8, 4.6, 3.2, .8), HORN, lo, lambda q, d: .16 * (np.sin(q * 62) > .45) - .06, n=60); [f.limb([curve(P_, u), curve(P_, u + .05)], (w, w), GOLD, .06, n=5) for u, w in ((.22, 6.9), (.52, 5.4))]
    def ear(ox, oy, lo, up): r = about((ox, oy), -.75 * up - .1); f.form(Q(*[r(q) for q in ((ox - 4, oy - 5), (ox + 10, oy - 13), (ox + 28, oy - 13), (ox + 42, oy - 3, 1), (ox + 28, oy + 5), (ox + 10, oy + 8), (ox - 3, oy + 5))]), HIDE, 5, lo); f.form(Q(*[r(q) for q in ((ox + 3, oy - 3), (ox + 14, oy - 8), (ox + 27, oy - 8), (ox + 36, oy - 3, 1), (ox + 25, oy + 1.6), (ox + 11, oy + 3))]), WEB, 4, .16); return Q(r((ox + 24, oy + 4)))[0]
    horn(-6, 3, -.2); ear(8, -10, -.2, ea * .8 + .25)
    f.form(Q((-6, 8), (4, 24), (16, 20), (20, 2), (8, -8)), HIDE, 7, -.1)
    if j > 1.2: f.flat(ring(Q((8, 4), (-16, 7), (-40, 6), (-37, 13 + j), (-16, 15 + j), (6, 13 + j * .4))), HIDE[0]); f.glow(np.where(ring(Q((2, 6), (-16, 8), (-37, 8), (-34, 12 + j), (-15, 13 + j), (3, 11 + j * .4))), (.10 + min(.8, p['heat']) * 1.) * (.5 + .7 * noise(X * .2, Y * .2 - t * 9, 5)), 0), MOLTEN); f.form(Q((0, 11 + j * .4), (-14, 12 + j * .8), (-28, 9 + j * .8), (-33, 12 + j * .8), (-20, 17 + j * .9), (-2, 16 + j * .5)), RUBY, 3, -.1)
    ju = lambda x, y: (x, y + j * min(1.1, max(0, (14 - x) / 44)))
    lj = f.form(Q(*[ju(*q[:2]) for q in ((14, 5), (-8, 10), (-26, 9), (-42, 7), (-46, 12), (-42, 19), (-24, 23), (-4, 24), (12, 20), (20, 10))]), HIDE, 7, .04, add=S5); f.stroke(Q(*[ju(*q) for q in ((-40, 19), (-22, 21), (-2, 21), (12, 17))]), BELLY[3], 1.4, lj)
    for x, h_, w, g in ((-39, -10, 2.6, 0), (-28, -7.4, 2.1, 0), (-17, -8, 2.1, 1), (-6, -6, 1.8, 0)): q = Q(ju(x - w, 10), ju(x + w, 10), ju(x + .8, 10 + h_)); f.form([q[0] + (1,), (q[2][0], q[2][1], 1), q[1] + (1,)], GOLD if g else HORN, 2, .14)
    hh = f.form(Q((22, 4), (20, -11), (9, -19), (-5, -17), (-15, -9), (-27, -8.6), (-38, -11), (-46, -5), (-47, 4), (-40, 8.6), (-20, 7.4), (-2, 9), (12, 12)), HIDE, 11, .08, add=S5)
    f.stroke(Q((-45, 5.4), (-32, 5), (-18, 4.4), (-3, 6.4), (9, 4)), HIDE[0], .9, hh)
    for x, h_ in ((-43, 6), (-33, 7), (-23, 5.4), (-12, 5.4)): q = Q((x - 2, 6), (x + 2, 6), (x, 6 + h_)); f.form([q[0] + (1,), q[2] + (1,), q[1] + (1,)], HORN, 2, .18)
    f.form(Q((-47, -5), (-45, -10), (-40, -12.6), (-34, -10.6), (-32, -6), (-37, -3), (-43, -2)), HIDE, 5, .12, line=HIDE[2]); q = Q((-42, -6.6))[0]; f.flat(np.hypot((X - q[0]) / 2.4, (Y - q[1]) / 1.6) < 1, HIDE[0]); f.flat(np.hypot((X - Q((-35, -10.4))[0][0]) / 1.4, Y - Q((-35, -10.4))[0][1]) < 1, HIDE[0])
    for x, y in ((-29, -8), (-22, -8.4)): q = Q((x, y))[0]; f.orb(q[0], q[1], 2.6, 2., HIDE, .2)
    f.stroke(Q((8, 0), (12, 5), (8, 9)), HIDE[1], .8, hh); f.stroke(Q((-27, -3), (-22, -1), (-15, -2)), HIDE[1], .7, hh)
    # eyes: the far one over the bridge, the near one behind its glass
    q = Q((-15.6, -9.4))[0]; f.form(Q((-21, -10), (-18, -15), (-12, -15.6), (-9, -10), (-14, -6.6)), HIDE, 3, .1); f.flat(np.hypot((X - q[0]) / 4.6, (Y - q[1]) / 3.6) < 1, HIDE[0]); f.eye(q[0] - .4, q[1], 4., 3.2, EYE, p['eye2'], .3 + p['head'][2] * .8, HIDE[0], look=(-.8, .3)); f.flat((np.abs(X - q[0] + 1) < .7) & (np.abs(Y - q[1]) < 2.4 * p['eye2']), HIDE[0])
    q = Q((-1.6, -7))[0]; f.flat(np.hypot((X - q[0]) / 6.6, (Y - q[1]) / 5.6) < 1, HIDE[0]); f.eye(q[0], q[1], 5.8, 5., EYE, p['eye'], -.22 + p['head'][2] * .8, HIDE[0], look=(-1., .4)); f.flat((np.abs(X - q[0] + 1.2) < .9) & (np.abs(Y - q[1] - .4) < 4. * p['eye']), HIDE[0])
    b = p['brow'] * 2.4
    if p['mono'] > .5: dd = np.hypot(X - q[0], Y - q[1]); f.flat((dd < 9) & (dd > 7), GOLD[3]); f.flat((dd < 9) & (dd > 7) & (X + Y > q[0] + q[1] + 5), GOLD[1]); f.flat((dd < 9) & (dd > 7) & (X + Y < q[0] + q[1] - 7), GOLD[5]); g = (np.abs((X - q[0]) + (Y - q[1]) + 6) < .8) & (dd < 6.6); f.flat(g & ~f.lit, HIDE[4])
    for L, w in ((((-10, -14 + b), (-3, -17 + b * .4), (6, -17), (13, -20 - b * .5)), (2.2, 3., 2.6, .8)), (((-22, -15 + b * .2), (-17, -17), (-11, -16 + b)), (1., 2.2, 1.8))): f.limb(Q(*L), w, HORN, .16, n=24)
    E1 = ear(14, -5, .08, ea); f.stroke([E1, (E1[0] + .4, E1[1] + 3)], GOLD[2], .7); f.flat((np.abs(np.hypot(X - E1[0], Y - E1[1] - 6.4) - 3) < .9), GOLD[3]); horn(3, 0, .04)
    # the chain of the glass, and the glass when it falls
    q0 = (q[0] + 7, q[1] + 5)
    if p['mono'] > .5: C_ = [q0, (q0[0] + 5, q0[1] + 13 + p['whisk']), (E1[0] - 3, E1[1] + 9)]
    else: z = (q[0] + 8 + 4 * p['whisk'], q[1] + 30); C_ = [(E1[0], E1[1] + 8), ((E1[0] + z[0]) / 2, (E1[1] + z[1]) / 2 + 6), z]; dd = np.hypot((X - z[0]) / .8, Y - z[1] - 7); f.flat(dd < 7.4, HIDE[1]); f.flat((dd < 8) & (dd > 6), GOLD[3])
    for u in np.linspace(0, 1, 13): z = curve(C_, u); f.flat((np.abs(X - z[0]) < .8) & (np.abs(Y - z[1]) < .8), GOLD[3 + (int(u * 12) % 2)])
    # moustache of an old gentleman
    z = p['whisk']; f.limb(Q((-42, 1), (-52, 4), (-57, 13 + z), (-54, 24 + 2 * z), (-59 + 2 * z, 32 + 2 * z)), (2.6, 2.4, 1.9, 1.4, .5), HORN, .16, n=44); f.limb(Q((-37, 2), (-31, 7), (-32, 17 + z), (-25 + z, 27 + 2 * z), (-14 + 2 * z, 30 + 2 * z), (-8 + 3 * z, 25 + z)), (2.6, 2.5, 2.1, 1.7, 1.2, .5), HORN, .16, n=50)
    if p['smoke_'] > 0: q = Q((-47, -8))[0]; f.smoke([(q[0] - 3 - k * 5 * p['smoke_'], q[1] - 2 - k * 5 * p['smoke_'], (1.8 + k * 1.1) * (1.25 - .6 * p['smoke_']), 1.1) for k in range(4)], seed=3)
    # the near arm lies across the heap: his
    h, K = arm((4, -72), p['e1'], p['h1'], .10, True); claws(h, K, .10, p['claw'])
    for x, y, r in p['glint']: q = G((x, y))[0]; dx, dy = np.abs(X - .5 - round(q[0])), np.abs(Y - .5 - round(q[1])); f.glow(np.where((dx + dy * 6 < r) | (dy + dx * 6 < r), 1., 0), MOLTEN)
    for x, y, a in p['fly']: coin(f, CX + x, min(GROUND - 2, GROUND + y), a, 3.4)
    if p['gold'] > 0:                                              # what he always wanted
        top = GROUND + 6 - p['gold'] * 168 + 9 * (noise(X * .1, Y * .1, 5) - .5); m = f.solid & (Y > top)
        for r, o in ((HIDE, 0), (BELLY, 1), (HORN, 1), (WEB, 0)):
            for k, c in reversed(list(enumerate(r))): f.rgb[m & (f.rgb == np.array(c, np.uint8)).all(-1)] = GOLD[min(5, k + o)]
        z = m & f.lit; f.lit &= ~m; f.rgb[z] = GOLD[4]; f.glow(np.where(f.solid & (np.abs(Y - top) < 2.4), 1. - .16 * np.abs(Y - top), 0) * (p['gold'] < 1), MOLTEN)
    f.p = p; f.Q, f.G = Q, G; return f
def twinkle(i, n=6): return tuple((x, y, (0, 2.4, 4.6, 2.4)[(i + k * 5) % 24 // 2 % 4] if (i + k * 5) % 24 < 8 else 0) for k, (x, y) in enumerate(((-72, -18), (4, -30), (46, -36), (-20, -8), (98, -10), (-50, -10))[:n]))
def idle(i):
    t, b, l, l2, l3 = sway(i); u = (i - 6) / 8; roll = ((-44 - 42 * u, -34 + 22 * u ** 1.5 - 5 * abs(math.sin(u * 9)), i * 1.1),) if 0 <= u <= 1 else ()       # a coin slides down the heap, and he has heard it
    up = {6: .3, 7: .8, 8: 1., 9: 1., 10: .85, 11: 1., 12: 1., 13: .8, 14: .5, 15: .2}.get(i, 0.); wide = {8: .4, 9: .8, 10: 1., 11: 1., 12: 1., 13: .8, 14: .4}.get(i, 0.)
    return figure(t=t, puff=.10 + .16 * b, neck=((10, -78), (0 - .4 * b, -106 - 1.4 * b), (-18 - .4 * l, -119 - 1.8 * l), (-36, -108 - 1.4 * l)), head=(-47 - .4 * l2, -96 - 1.5 * l - 1.5 * wide, .022 * l2 + .05 * wide), ear=.10 * l3 + .75 * up, eye={19: .3, 20: .06, 21: .3}.get(i, .5 + .45 * wide), eye2={19: .3, 20: .06, 21: .3}.get(i, .42 + .35 * wide), brow=-.7 * wide, coin=math.pi * 2 * t, h2=(-82, -53 - 1.2 * l2), e2=(-54, -44 - .5 * l), claw=.2 + .12 * max(0, l3), h1=(-52, -33 - .4 * b), whisk=1.1 * l3, wing=.04 + .05 * l2, flap=.25 * l3, fly=roll, glint=twinkle(i),
        tail=((82, -44), (108, -34), (114, -14), (88, -5), (56, -7), (26, -12 - .5 * l2), (10, -20 - 2.2 * l3)))
BACK = dict(e2=(-40., -44.), h2=(-68., -46.))
AT = steps(BASE, None, dict(b=(3, 0), puff=.4, neck=((12, -80), (6, -112), (-10, -127), (-28, -117)), head=(-41, -104, .06), eye=.85, eye2=.75, ear=.6, brow=.5, e1=(-6, -52), h1=(-40, -46), claw=.6, whisk=1), dict(BACK, b=(6, 1), puff=.6, neck=((14, -78), (13, -112), (1, -130), (-18, -122)), head=(-31, -110, .14), ear=.2, brow=1., e1=(24, -66), h1=(-6, -72), claw=.9, wing=.3, whisk=2), dict(b=(8, 1), puff=.7, head=(-25, -111, .20), jaw=.35, e1=(48, -84), h1=(30, -110), claw=1.2, wing=.5, flap=-1, ear=-.2),
    dict(b=(-7, 2), puff=.3, neck=((10, -78), (-4, -110), (-26, -124), (-46, -115)), head=(-58, -106, -.02), jaw=.9, eye=1., e1=(-26, -70), h1=(-76, -58), claw=1.2, wing=.8, flap=1, whisk=-3), dict(b=(-15, 3), puff=0., neck=((6, -76), (-14, -105), (-38, -118), (-58, -110)), head=(-70, -101, -.08), jaw=1.1, e1=(-58, -50), h1=(-114, -36), claw=1.3, wing=.9, flap=.4, whisk=-4, h2=(-74, -40)), dict(h1=(-118, -31), e1=(-60, -46), jaw=.9, wing=.6, whisk=-1), dict(b=(-9, 1), neck=((8, -77), (-8, -106), (-28, -119), (-46, -109)), head=(-57, -98, 0), jaw=.3, e1=(-36, -45), h1=(-84, -33), claw=.7, wing=.3, eye=.8, brow=.5, whisk=2), dict(b=(-3, 0), neck=((10, -78), (-2, -106), (-20, -119), (-38, -108)), head=(-49, -96, .02), jaw=0., e1=(-20, -45), h1=(-60, -32), claw=.4, wing=.1, ear=.3, e2=BASE['e2'], h2=BASE['h2']), dict(b=(0, 0), eye=.6, eye2=.5, brow=.2, ear=.1, claw=.25, h1=(-53, -33), e1=(-16, -45), whisk=.6))
def spill(k, x0, y0, vx, vy, n, g=7.): return tuple((x0 - (q * 7) % 26 + (vx + (q * 5) % 9 * .9 * (-1 if vx < 0 else 1)) * k, y0 - (q * 11) % 18 + (vy - (q * 3) % 7 * 1.6) * k + g * .5 * k * k, q * 1.3 + k * 1.1) for q in range(n))
def attack(i):
    if i == 0: return idle(0)
    f = figure(**{**AT[i], 't': i / 10, 'coin': i * .5, 'glint': twinkle(i), 'fly': spill(i - 4.4, -118, -30, -9, -15, 16) if 5 <= i <= 8 else ()})
    if i in (4, 5): [sweep(f, CX - 56 - 10 * (i - 4), GROUND - 78 + 3 * k, 92 - 6 * k, (4.9, 3.9)[i - 4], (3.1, 2.45)[i - 4], 4.4, (1., .8)[i - 4], MOLTEN) for k in range(4)]
    if i == 5: f.glow(blast(CX - 158, GROUND - 26, 27, 1.05, 3) * (~f.solid), MOLTEN)
    if i in (5, 6): dust(f, CX - 148, GROUND, 7, (24, 34)[i - 5], (1., .7)[i - 5], 3)
    return f
SUCK = lambda i: tuple((x + (hx - x) * u - 16 * math.sin(math.pi * u) * (k % 3 - 1), y + (hy - y) * u ** 1.6, k + i) for k in range(12) for u in (((i * .31 + k * .37) % 1),) for x, y, hx, hy in ((-104 + (k * 23) % 90, -22 - (k * 7) % 9, -66, -106),))
HV = steps(BASE, None, dict(b=(1, 0), puff=.4, neck=((11, -79), (4, -109), (-13, -124), (-32, -113)), head=(-44, -101, .03), eye=1., eye2=.8, ear=.7, brow=-.8, coin=None, whisk=1), dict(BACK, b=(4, 0), puff=.7, neck=((13, -80), (10, -112), (-3, -130), (-22, -123)), head=(-35, -111, .10), mono=0., eye=1.15, eye2=1., ear=.2, brow=.3, wing=.4, flap=-.5, whisk=2, h1=(-46, -36), claw=.7), dict(b=(6, 0), puff=1., neck=((14, -80), (15, -112), (4, -132), (-14, -127)), head=(-28, -115, .20), jaw=.75, heat=.35, wing=.75, brow=1., ear=-.3, whisk=-3, claw=1.), dict(b=(7, -1), puff=1.25, head=(-25, -117, .24), jaw=.9, heat=.55, wing=.95, flap=.4), dict(puff=1.5, head=(-23, -118, .26), jaw=.95, heat=.8, wing=1., flap=-.4), dict(b=(8, 0), puff=1.7, head=(-20, -114, .10), jaw=0., heat=1., eye=.25, eye2=.2, wing=1., flap=1, whisk=1),
    dict(b=(-3, 1), puff=1.1, neck=((10, -78), (0, -110), (-20, -126), (-40, -119)), head=(-52, -112, -.04), jaw=.6, heat=1.2, eye=1., eye2=.9, wing=.9, whisk=-2), dict(b=(-10, 3), puff=.6, neck=((8, -76), (-10, -104), (-32, -118), (-51, -110)), head=(-63, -103, -.10), jaw=1.25, heat=1.4, eye=1.1, wing=.8, flap=-.6, whisk=5, h1=(-58, -34), claw=1.1), dict(b=(-9, 3), puff=.4, head=(-62, -102, -.12), jaw=1.3, flap=.4, whisk=6), dict(b=(-8, 2), puff=.2, head=(-61, -102, -.10), jaw=1.2, heat=1.1, flap=-.4, whisk=5), dict(b=(-6, 1), puff=.05, head=(-59, -100, -.06), jaw=.9, heat=.7, wing=.6, whisk=3), dict(b=(-3, 0), neck=((10, -78), (-1, -106), (-19, -119), (-37, -108)), head=(-49, -96, .02), jaw=.25, heat=.3, eye=.5, eye2=.4, wing=.3, brow=0., ear=0., whisk=-1, smoke_=.4), dict(b=(-1, 0), head=(-47, -95, .02), jaw=0., heat=0., wing=.1, smoke_=.9, mono=1., coin=0., claw=.3, h1=(-52, -33), whisk=0., e2=BASE['e2'], h2=BASE['h2']))
def heavy(i):
    if i == 0: return idle(0)
    f = figure(**{**HV[i], 't': i / 14, 'glint': twinkle(i), 'fly': SUCK(i) if 3 <= i <= 5 else ()})
    if 7 <= i <= 12:
        z = f.Q((-38, 14))[0]
        if i == 7: f.glow(blast(z[0] - 4, z[1], 13, 1., 2), MOLTEN)
        if 8 <= i <= 11:
            k = i - 8; a = math.pi - .58; L = (112, 124, 120, 98)[k]; f.glow(jet(z[0], z[1], a, L, (30, 37, 33, 20)[k], i / 12, (0, 0, .05, .42)[k], (1.2, 1.2, 1.12, .8)[k], .30), MOLTEN)
            ex, ey = z[0] + math.cos(a) * (L - 14), z[1] + math.sin(a) * (L - 14); f.glow(np.maximum(blast(ex, GROUND - 16, (28, 38, 40, 30)[k], (1.1, 1.05, .9, .55)[k], i, .9), sum(tongue(ex - 30 + q * 15, GROUND + .5, (20, 30, 28, 15)[k] * (.6 + .4 * math.sin(q * 2 + i) ** 2), 6.5, -5, i * .27 + q * .3) for q in range(5))) * (~f.solid), MOLTEN)
            for q in range(13): u = (q * .23 + i * .29) % 1; o = ((q * 7) % 11 / 5 - 1) * (4 + 20 * u); coin(f, z[0] + math.cos(a) * L * u * .96 - math.sin(a) * o, min(GROUND - 3, z[1] + math.sin(a) * L * u * .96 + math.cos(a) * o), q + i, 3.6)
            dust(f, ex, GROUND, 8, (26, 34, 40, 42)[k], (.6, .9, .9, .7)[k], 5)
    return f
HUG = dict(low=1., b=(-6., 2.), neck=((4., -74.), (-10., -92.), (-28., -94.), (-44., -80.)), head=(-56., -67., -.02), e1=(-50., -36.), h1=(-92., -20.), e2=(-78., -44.), h2=(-104., -26.), claw=.7, ear=-.5)
CT = steps(BASE, None, dict(head=(-46, -101, .06), neck=((10, -78), (1, -108), (-16, -123), (-34, -112)), eye=1.1, eye2=.95, brow=-1., ear=1., claw=.5, whisk=1), dict(b=(1, 0), head=(-44, -103, -.02), eye=.9, brow=.8, ear=.5, wing=.5, flap=-1, coin=None, h1=(-60, -44), e1=(-20, -56), h2=(-84, -62), claw=1., puff=.6), dict(HUG, low=.6, b=(-4, 1), head=(-54, -84, -.06), neck=((8, -76), (-6, -100), (-24, -109), (-42, -97)), wing=.9, flap=.6, h1=(-84, -32), e1=(-38, -46), ear=0., jaw=.3, puff=.2, whisk=-3), dict(HUG, jaw=0., wing=.7, flap=1.6, eye=.8, eye2=.7, brow=1., whisk=1, puff=.3), dict(head=(-57, -66, -.03), flap=1.8, whisk=0.), dict(head=(-57, -65, -.03), eye=.7), dict(head=(-57, -66, -.03), eye=.8), dict(head=(-56, -67, -.02), flap=1.6),
    dict(low=.5, b=(-2, 1), head=(-52, -82, 0), neck=((8, -76), (-5, -100), (-23, -108), (-40, -95)), e1=(-34, -42), h1=(-72, -30), e2=(-62, -46), h2=(-92, -44), wing=.4, flap=.4, ear=-.1, brow=.4, puff=.1), dict(low=.1, b=(0, 0), head=(-48, -94, .01), neck=BASE['neck'], e1=(-18, -45), h1=(-56, -33), e2=BASE['e2'], h2=BASE['h2'], coin=0., wing=.1, flap=0., brow=0., ear=.1, claw=.3, eye=.55, eye2=.45), None)
def cast(i):
    if i in (0, 11): return idle(0)
    f = figure(**{**CT[i], 't': i / 12, 'glint': twinkle(i * 2)})
    if 4 <= i <= 8:                                                # the gold answers him
        k = (.6, .9, 1., .8, .45)[i - 4]; a = np.arctan2(Y - GROUND - 14, X - CX); d = np.hypot(X - CX, Y - GROUND - 14); r = np.cos(a * 22 + i * .9) + .5 * np.cos(a * 9 - i * .6); q = 1.3 * k * np.clip((160 - d) / 80, 0, 1) + .2 * (r - 1.1); f.glow(np.where((r > .95) & (d < 162) & (Y < GROUND - 8) & (q > BAYER), np.clip(.34 + .42 * q, .3, .86), 0) * (~grow(f.solid)), MOLTEN)
        m = ring(f.G(*MOUND)); w = (X - CX) * .8 + (Y - GROUND) * .6; g = np.abs((w + 150 - i * 34) % 90 - 12) < 7; z = m & g & np.any([(f.rgb == np.array(c, np.uint8)).all(-1) for c in GOLD[2:]], 0); f.glow(np.where(z, .55 + .4 * coins()[0], 0) * k, MOLTEN)
    return f
HT = steps(BASE, dict(b=(7, -1), neck=((16, -80), (14, -112), (4, -130), (-12, -124)), head=(-25, -112, .34), jaw=1., eye=.10, eye2=.10, mono=0., ear=-.5, brow=-.6, coin=None, wing=.7, flap=-1, claw=1., e1=(-10, -56), h1=(-46, -54), e2=(-44, -62), h2=(-76, -82), whisk=-4, puff=.3), dict(b=(11, -2), neck=((18, -80), (22, -112), (16, -132), (2, -130)), head=(-11, -119, .50), h1=(-40, -62), whisk=-6, wing=.9, flap=.5), dict(b=(6, 0), neck=((13, -79), (8, -111), (-6, -127), (-24, -118)), head=(-37, -106, .14), jaw=.5, eye=.5, eye2=.4, e1=(-14, -48), h1=(-52, -40), claw=.6, e2=(-50, -48), h2=(-80, -60), wing=.4, whisk=1, ear=.2), dict(b=(3, 0), neck=BASE['neck'], head=(-46, -97, -.03), jaw=.2, eye=1., eye2=.9, brow=1., h1=(-54, -33), e1=(-16, -45), wing=.2, whisk=2, flap=0.), dict(b=(1, 0), head=(-47, -95, 0), jaw=0., eye=.9, eye2=.8, brow=.9, claw=.3, wing=.1, whisk=1, mono=1., coin=0., e2=BASE['e2'], h2=BASE['h2']), dict(b=(0, 0), head=(-47, -96, 0), eye=.65, eye2=.55, brow=.4, wing=.05, whisk=.3, puff=.1), None)
def hurt(i): return idle(0) if i == 6 else figure(**{**HT[i], 't': i / 12, 'fly': spill(i + .4, -30, -40, -6, -17, 7) + spill(i + .4, 20, -42, 6, -15, 5) if i < 4 else ()})
DT = steps(BASE, dict(HT[0]), dict(HT[1]), dict(b=(4, 0), neck=((13, -80), (8, -112), (-6, -129), (-24, -120)), head=(-37, -108, .06), jaw=.9, eye=1.15, eye2=1., brow=-1., whisk=2, wing=.5, flap=.3, claw=1.2, e1=(-18, -50), h1=(-58, -46), e2=(-60, -60), h2=(-96, -72)), dict(b=(1, 0), head=(-46, -98, -.10), neck=BASE['neck'], jaw=.4, gold=.16, h1=(-60, -36), e1=(-18, -45), wing=.3, whisk=1), dict(HUG, low=.4, b=(-2, 1), head=(-52, -90, -.12), neck=((8, -76), (-3, -102), (-21, -112), (-39, -101)), jaw=.1, gold=.32, eye=1.1, wing=.2, brow=-.6, whisk=0., mono=0.), dict(HUG, gold=.44, eye=.8, eye2=.7, brow=-.4, jaw=0., wing=.1, flap=.6, ear=-.2), dict(head=(-57, -65, -.03), gold=.62, eye=.45, eye2=.4, brow=0.), dict(gold=.84, eye=.2, eye2=.2), dict(gold=1.05, eye=0., eye2=0.))
def heap(k, i):                                                    # and in the end he is what he slept on
    f = Fig(); h = 1 + 1.35 * (1 - k); pts = [(CX + x * (1 + .06 * k), GROUND + (y * h if len(q) == 0 else y)) + tuple(q) for x, y, *q in MOUND]; m = ring(pts)
    def bit(P_, w, lo): f.limb([(CX + x, GROUND + y * (1 if k == 1 else 1.7)) for x, y in P_], w, GOLD, lo, lambda q, d: .16 * (np.sin(q * 62) > .45) - .06, n=50)
    bit(((-50, -26), (-44, -48), (-28, -60), (-12, -56), (-5, -45)), (6.4, 5.8, 4.6, 3.2, .8), .05); bit(((-30, -26), (-22, -44), (-8, -54), (8, -50), (14, -40)), (6, 5.4, 4.4, 3., .8), -.10); bit(((46, -30), (50, -52), (56, -68)), (5, 4, 2.6), .02); q = (CX + 56, GROUND - 68 * (1 if k == 1 else 1.7)); f.form([(q[0] - 3, q[1] + 1), (q[0] - 4, q[1] - 10, 1), (q[0] + 3, q[1] - 1)], GOLD, 2, .1)
    val, gem = coins(); edge = relief(m, 14); f.rgb[grow(m) & ~m & f.solid] = GOLD[0]; f.ink(m, GOLD, np.clip(val * (.66 + .5 * edge), 0, .99), .25); f.flat(m & (gem == 1) & (val > .4), GEMS[1]); f.flat(m & (gem == 2) & (val > .4), RUBY[1])
    x, y = CX - 70, GROUND - 30 * (1 if k == 1 else 1.5); dd = np.hypot(X - x, (Y - y)); f.flat(dd < 7, HORN[4]); f.flat((dd < 6) & (X + Y > x + y), HORN[3]); f.flat((dd < 8.4) & (dd > 6.2), GOLD[3]); f.flat((dd < 9.4) & (dd >= 8.4), GOLD[0])
    return f
def death(i):
    if i <= 8:
        f = figure(**{**DT[i], 't': i / 12, 'glint': twinkle(i), 'fly': spill(i + .4, -30, -40, -6, -17, 7) + spill(i + .4, 20, -42, 6, -15, 5) if i < 4 else ()})
        if i == 8:                                                 # for a moment he is the finest statue in the world
            w = (X - CX) * .7 + (Y - GROUND) * .7; f.glow(np.where(f.solid & (np.abs(w + 52) < 5), .95, np.where(f.solid & (np.abs(w + 38) < 2), .7, 0)), MOLTEN)
    else:
        k = 0. if i == 9 else 1.; f = heap(k, i)
        for x, y, a in (spill(i - 8.2, -70, -80, -9, -9, 9) + spill(i - 8.2, 40, -96, 9, -8, 9)) if i < 11 else (): coin(f, CX + x, min(GROUND - 3, GROUND + y), a, 3.4)
        if i < 11: dust(f, CX, GROUND, 12, (112, 124)[i - 9], (1.2, .8)[i - 9], 4, None, .22)
        coin(f, CX - 112 - 7 * min(3, i - 9), GROUND - 5.4, (i - 9) * 1.2, 5.4)
        for x, y, r in twinkle(i * 3): dx, dy = np.abs(X - .5 - CX - x), np.abs(Y - .5 - round(GROUND + y)); f.glow(np.where((dx + dy * 6 < r) | (dy + dx * 6 < r), 1., 0), MOLTEN)
    f.gone = {11: .10, 12: .27, 13: .47, 14: .68, 15: .90, 16: 9}.get(i, 0); return f
CLIPS = dict(idle=(idle, 24), attack=(attack, 10), heavy=(heavy, 14), cast=(cast, 12), hurt=(hurt, 7), death=(death, 17)); STRIKES = dict(attack=[5], heavy=[8]); VOICE, HEAVY_VOICE, LIGHT, BITS = 'frostdragon', 'hydra_breath', MOLTEN, GOLD
