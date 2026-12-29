"""El Guardián de la Esclusa: they built a door so good that nobody dared to give it a doorman. It took the post itself."""
import kit; CANVAS = (428, 232, 268, 206); kit.canvas(*CANVAS)
from kit import *
STONE = ramp('121a2c', '2c3c52', '546a80', '8aa2aa', 'cbdcd6'); IRON = ramp('2a0a18', '641a20', 'ac362a', 'e4653c', 'ffa878'); BRASS = ramp('3c200e', '8c5a1c', 'd8a234', 'ffe07c'); MOSS = ramp('0c2c2a', '1f6450', '52ae80', 'b0e6b0')
WATER = ramp('0a2044', '145c92', '2ca2cc', '86e2ea', 'f4fffc'); LAMP = ramp('5a2208', 'c8641a', 'ffb43c', 'ffe890', 'ffffff'); CHAIN = ramp('1a1c30', '4a526c', '8c98ae', 'e2ecee'); FISH = ramp('6a1e4a', 'e0507a', 'ffb09a')
PALETTE = STONE + IRON + BRASS + MOSS + WATER + CHAIN + FISH
#  gate: how high the sluice is (0 shut); wh: how far the two wheels have turned; e, w: elbow and wrist of the arm of the anchor (hd: turn of the fist), anc: the anchor (where it is held, its angle), held: 1 in the fist, 0 at the end of its chain
#  e2, w2: the other arm, plug: how far its finger is out; leaks: jets that find a way out (u, v, angle, length); level: water behind the porthole; fish: where the tenant is (-1 to 1); must: his moustache; guard: the forearms across the gate, like two more doors
BASE = dict(x=0., y=0., lean=0., sq=1., wide=1., head=(0., 0., 0.), cap=(0., 0., 0.), eye=.8, brow=.3, jaw=0., look=(-1.2, .3), must=0., gate=0., wh=0., e=(-66., -68.), w=(-70., -47.), hd=0., anc=(-72., -44., 0.), held=1, sag=(0., 0.), plug1=0., bars=0., ruin=0., pre=None, roll=(-30., -20., 0., 1.), e2=(66., -66.), w2=(62., -42.), plug=0., leaks=(), level=.55, fish=.2, keys=0., feet=((-36., 0.), (36., 0.)), crack=0., t=0., guard=0, glow=0., arms=1)
def chain(f, L, lo=0., s=1.):                                      # links, one flat and one on edge
    n = max(2, int(sum(math.hypot(b[0] - a[0], b[1] - a[1]) for a, b in zip(L, L[1:])) / (4.6 * s))); Q = [curve(L, k / n) for k in range(n + 1)]
    for k in range(n):
        a, b = Q[k], Q[k + 1]; m = ((a[0] + b[0]) / 2, (a[1] + b[1]) / 2); r = math.atan2(b[1] - a[1], b[0] - a[0]); mm, v, _, _ = ball(m[0], m[1], 3.7 * s, (2.5 if k % 2 else 1.2) * s, r); f.part(mm, CHAIN, v + lo)
        if k % 2: f.flat(ball(m[0], m[1], 1.7 * s, .8 * s, r)[0], CHAIN[0])
def anchor(f, h, a):                                               # what other doormen do with a stick
    c, s = math.cos(a), math.sin(a); Q = lambda *L: [(h[0] + u * c - v * s, min(GROUND + .8, h[1] + u * s + v * c)) + tuple(z) for u, v, *z in L]
    f.limb(Q((-20, 22), (-15, 34), (0, 40), (15, 34), (20, 22)), (3., 4.6, 5.8, 4.6, 3.), CHAIN, -.02, n=60); [f.form(Q((sg * 13, 26), (sg * 21, 11, 1), (sg * 28, 24), (sg * 20, 29)), CHAIN, 3, .08 - .06 * (sg > 0)) for sg in (-1, 1)]
    f.limb(Q((0, -34), (0, 0), (0, 38)), (2.9, 3.4, 4.2), CHAIN, .04, n=70); f.limb(Q((-13, -27), (0, -27), (13, -27)), (2.2, 3., 2.2), CHAIN, .10, n=30); [f.orb(*Q((sg * 14, -27))[0], 3., 3., BRASS, .06) for sg in (-1, 1)]
    q = Q((0, -39))[0]; d = np.hypot(X - q[0], Y - q[1]); f.part((d < 6) & (d > 3), CHAIN, .74 - .03 * (X - q[0] + Y - q[1])); f.ink(tube(Q((0, 30), (0, 39), (12, 34)), (3.4, 5, 3), 30)[0] & (noise(X * .4, Y * .4, 3) > .56), IRON, .5); return Q((0, -44))[0]
def visage(f, p, at):                                               # his face: carved by somebody who had met a doorman
    h0 = at((-2 + p['head'][0], -108 + p['head'][1])); hr = p['head'][2] + .008 * p['lean']; c, s = math.cos(hr), math.sin(hr); Q = lambda *L: [(h0[0] + q[0] * c - q[1] * s, min(GROUND + .8, h0[1] + q[0] * s + q[1] * c)) + tuple(q[2:]) for q in L]; j = 7 * p['jaw']; mu = p['must']; O = about((1, -18), p['cap'][2], p['cap'][:2]); C = lambda *L: Q(*[O(q) for q in L])
    # beard: what the water has been leaving there, drop by drop
    for k, (u, l, w) in enumerate(((-15, 14, 4.), (15, 13, 4.), (-9.6, 21, 4.6), (10, 20, 4.4), (-3.4, 27, 5.), (4, 24, 4.8))): q = Q((u, 10 + j))[0]; f.form([(q[0] - w, q[1] - 3), (q[0] + w, q[1] - 3), (q[0] + w * .6 + mu * .2, q[1] + l * .55), (q[0] + mu * .5, q[1] + l, 1), (q[0] - w * .7 + mu * .2, q[1] + l * .5)], MOSS if k % 3 == 2 else STONE, 3, .10 - .03 * k)
    h = f.form(Q((-20, -16), (-22, -4), (-21, 7), (-16, 13 + j), (0, 16 + j), (16, 13 + j), (21, 7), (22, -4), (20, -16), (0, -19)), STONE, 8, .06, .18, 9)
    for sd in (-1, 1): f.form(Q((sd * 20, -6), (sd * 25.4, -8), (sd * 26, 1), (sd * 21, 5)), STONE, 3, .04)
    if j > .6: m = ring(Q((-9, 7), (0, 5), (9, 7), (7, 9 + j), (0, 11 + j), (-7, 9 + j))); f.flat(m & h, STONE[0]); f.teeth(Q((-7, 6.6))[0], Q((7, 6.6))[0], 4, 2.6, WATER, .95)
    for sd, x, w in ((-1, -9.6, 5.), (1, 8.6, 5.2)):
        q = Q((x, -4.6))[0]; f.flat(((X - q[0]) / (w + 2)) ** 2 + ((Y - q[1]) / 5.6) ** 2 < 1, STONE[0])
        if p['eye'] > .1: f.eye(q[0], q[1] + .4, w, 4., LAMP, p['eye'], -sd * (.22 + .3 * p['brow']) + hr * .6, STONE[0], look=p['look']); f.flat((np.abs(X - q[0] - p['look'][0]) < .9) & (np.abs(Y - q[1] - .6 - p['look'][1]) < 1.6 * p['eye']), STONE[0])
        else: f.stroke([(q[0] - w, q[1] + 1), (q[0], q[1] + 2), (q[0] + w, q[1] + 1)], STONE[3], .8)
    b = 2.6 * p['brow']
    for sd in (-1, 1): f.form(Q((sd * 2.4, -7.4 + b), (sd * 9, -12.6 + b * .3), (sd * 19, -13.6 - b * .5), (sd * 23, -9.6 - b * .4), (sd * 17, -8.4), (sd * 9, -7.4 + b * .4), (sd * 3.4, -3.6 + b)), MOSS, 3, .14, .5, 3)
    f.form(Q((-3.4, -7), (2.4, -7), (4, 0), (7, 5), (3.6, 8), (-1, 8.6), (-6, 8), (-9, 5), (-5.4, 0)), STONE, 4, .16); f.stroke(Q((-7, 6.4), (-4.6, 5)), STONE[0], .7); f.stroke(Q((2.4, 5), (5, 6.4)), STONE[0], .7)
    # moustache: two waves that have been about to break for three hundred years
    for sd in (1, -1):
        m = f.form(Q((sd * .4, 6), (sd * 7, 5.6), (sd * 15, 8.6 - mu), (sd * 23, 7 - 3 * mu), (sd * 26.4, 1 - 5 * mu), (sd * 23, -1.6 - 5 * mu), (sd * 21.4, 1 - 4 * mu, 1), (sd * 28, -5 - 6 * mu), (sd * 32.6, 1 - 5 * mu), (sd * 29, 10 - 3 * mu), (sd * 19, 15.4 - 1.4 * mu), (sd * 8, 13.6), (sd * .4, 10.6)), STONE, 4, .22 if sd < 0 else .16, .1); f.stroke(Q((sd * 4, 9), (sd * 14, 11.6 - mu), (sd * 24, 9.6 - 3 * mu), (sd * 29, 3 - 5 * mu)), STONE[1], .6, m)
    # the cap goes with the post
    m = f.form(C((-23, -19), (-27, -29), (-20, -35), (0, -38), (21, -35), (28, -29), (24, -19), (0, -16)), IRON, 6, .04, .1); f.stroke(C((-21, -30), (0, -33), (22, -30)), IRON[1], .7, m); f.form(C((-22.4, -23), (0, -20.6), (23.4, -23), (22.6, -15.6), (0, -13), (-21.6, -15.6)), STONE, 3, -.18); f.stroke(C((-22, -22.6), (0, -20), (23, -22.6)), BRASS[2], .9); f.stroke(C((-21.6, -16.6), (0, -14), (22.6, -16.6)), BRASS[3], .8)
    f.form(C((-23, -15.6), (0, -13.6), (22.6, -15.6), (17, -10.4), (0, -8.4), (-19, -10.4)), CHAIN, 3, -.22); f.stroke(C((-17, -12), (-6, -10.4), (4, -10.4)), CHAIN[3], .7)
    q = C((0, -24.6))[0]; f.orb(q[0], q[1], 6.6, 7., BRASS, .10); d = np.hypot(X - q[0], Y - q[1] + 2); f.flat((d < 2.2), STONE[0]); f.flat((np.abs(X - q[0]) < 1.2) & (Y > q[1] - 1) & (Y < q[1] + 4), STONE[0]); f.face = h0
def bars(f, p, at):                                                 # and besides, he bolts himself
    k = p['bars']
    if k <= 0: return
    for v, d in ((-62, 0.), (-30, .25)):
        q = max(0., min(1., k * 1.25 - d)); x1 = 60 - 118 * q; L = [at(z) for z in ((62, v - 5), (62, v + 5), (x1, v + 5), (x1 - 4, v), (x1, v - 5))]
        if q <= 0: continue
        m = f.slab(L, BRASS, .62, 0, .5); f.stroke([at((62, v - 2.6)), at((x1, v - 2.6))], BRASS[3], .7, m, 90); f.stroke([at((62, v + 3.4)), at((x1, v + 3.4))], BRASS[1], .7, m, 90)
        for u in (-46, 48):
            if u > x1: a = at((u, v)); f.slab([(a[0] - 5, a[1] - 8.6), (a[0] + 5, a[1] - 8.6), (a[0] + 5, a[1] + 8.6), (a[0] - 5, a[1] + 8.6)], CHAIN, .5, .2, .4); [f.flat(np.hypot(X - a[0], Y - a[1] - z) < 1.4, CHAIN[3]) for z in (-6, 6)]
    if k > .95:
        a = at((0, -45)); d = np.hypot(X - a[0], (Y - a[1] + 9) / 1.1); f.part((d < 9) & (d > 5.4) & (Y < a[1] - 5), CHAIN, .74); f.form([(a[0] - 11, a[1] - 8), (a[0] + 11, a[1] - 8), (a[0] + 12, a[1] + 6), (a[0] + 6, a[1] + 11), (a[0] - 6, a[1] + 11), (a[0] - 12, a[1] + 6)], BRASS, 4, .10); f.flat(np.hypot(X - a[0], Y - a[1]) < 3, STONE[0]); f.flat((np.abs(X - a[0]) < 1.3) & (Y > a[1]) & (Y < a[1] + 7), STONE[0])
def puddle(f, x, w, t):
    d = ((X - CX - x) / w) ** 2 + ((Y - GROUND + 2.4) / 4.6) ** 2; m = d < 1 + .10 * np.sin(X * .3 + t); f.part(m, WATER, .46 + .16 * np.sin(X * .2 + Y * 1.1 + t), line=WATER[0]); e = m & ~np.roll(m, 1, 0); f.flat(e & (noise(X * .2, Y * 0, 3) > .35), WATER[4]); f.norim |= m
def tenant(f, x, y, r, s_=1.):                                     # the only one who has come out ahead
    c, s = math.cos(r), math.sin(r); Q = lambda *L: [(CX + x + (u * c - v * s) * s_, min(GROUND, GROUND + y + (u * s + v * c) * s_)) + tuple(z) for u, v, *z in L]; f.form(Q((-7, 0), (-3, -4), (3, -3.4), (6, -1), (11, -5, 1), (10, 0), (11, 5, 1), (6, 1.4), (3, 3.6), (-3, 3.8)), FISH, 3, .16); q = Q((-3.6, -1))[0]; f.flat(np.hypot(X - q[0], Y - q[1]) < 1.7, WATER[4]); f.flat(np.hypot(X - q[0] + .5, Y - q[1]) < .8, STONE[0])
def ruin(f, p, at, wheel, anchor, G):                              # what is left of a door when it gives up
    k = p['ruin']; H0 = 96 - 66 * k; W0 = 46 + 34 * k; rg = np.random.default_rng(4); puddle(f, -14, 60 + 60 * k, p['t'] * 9)
    if p['held'] == 0: anchor(f, G(p['anc'][0], p['anc'][1]), p['anc'][2])
    B = []
    for j in range(9):
        for n in range(-6, 7):
            u = n * 14.6 + 7 * (j % 2) + rg.uniform(-3, 3); h = H0 * (1 - min(1, abs(u) / W0) ** 1.7); a = rg.uniform(-.5, .5) * (.3 + k); z = rg.uniform(6.2, 8.8); c = rg.random()
            if 11.4 * j < h or j == 0 and abs(u) < W0: B.append((u, -5 - 10.6 * j - rg.uniform(0, 2), a, z, c, j))
    for u, v, a, z, q, j in sorted(B, key=lambda b: (b[5], -abs(b[0]))):
        if j and q < .16: continue
        cc, ss = math.cos(a), math.sin(a); f.form([(CX + p['x'] + u + (x * cc - y * ss) * z, min(GROUND + .8, GROUND + v + (x * ss + y * cc) * z)) + ((1,) if (n + int(q * 9)) % 4 else ()) for n, (x, y) in enumerate(((-1, -.72), (.9, -.8), (1, .74), (-.92, .78)))], STONE, 4, .10 - .16 * (u > 14) - .12 * (q > .7), .3, int(q * 40)); 
        if q > .80: x_, y_ = CX + p['x'] + u, GROUND + v; f.ink(f.solid & (np.hypot(X - x_, (Y - y_ + 4) * 1.5) < z * .8) & (Y < y_ + 2), MOSS, .56)
    gk = min(1., k * 1.2); a = at((0, 0))[0]; L = [(a - 74 - 16 * gk, GROUND - 1, 1), (a - 62 - 10 * gk, GROUND - 22 + 9 * gk, 1), (a - 6, GROUND - 60 + 40 * gk, 1), (a + 6, GROUND - 38 + 28 * gk, 1)]; m = f.form(L, IRON, 5, .10, .2, 2); [f.stroke([(L[0][0] * (1 - q) + L[3][0] * q, L[0][1] * (1 - q) + L[3][1] * q), (L[1][0] * (1 - q) + L[2][0] * q, L[1][1] * (1 - q) + L[2][1] * q)], IRON[3 if n % 2 else 0], .8, m) for n, q in enumerate((.3, .34, .56, .6, .82, .86))]; b_ = m & (X < L[0][0] + 13); f.flat(b_, BRASS[2]); f.flat(b_ & (((X - L[0][0]) + (Y - L[0][1])) % 10 < 5), STONE[0])
    if k < 1:
        for j in range(8): u = (j * 37) % 130 - 65; v = -40 - (j * 23) % 70 + 40 * k; f.form([(CX + u - 5, GROUND + v - 3, 1), (CX + u + 4, GROUND + v - 5, 1), (CX + u + 5, GROUND + v + 3, 1), (CX + u - 3, GROUND + v + 4, 1)], STONE if j % 3 else BRASS, 3, .04)
    q = p['roll']; wheel(q[0], q[1], 16.5, q[2], .02, q[3]); visage(f, p, at)
def figure(**kw):
    p = dict(BASE); p.update(kw); f = Fig(); at = bend(p['x'], p['y'], p['lean'], p['sq'], p['wide'], tall=105, dip=.05); P = lambda *L: [at(q) for q in L]; t = p['t']; g = p['gate']
    if p['pre']: p['pre'](f)
    MAS = lambda m, seed=0: noise(X * .3 + seed * 5, Y * .3, 8) - .5
    # --- the sluice itself; when it is up it stands behind his head like the blade of something
    def sluice(cut=None, lo=0.):
        S = lambda *L: P(*[(q[0], q[1] - g) + tuple(q[2:]) for q in L]); m = ring(S((-29, -2, 1), (-29, -76), (-22, -84), (0, -89), (22, -84), (29, -76), (29, -2, 1)))
        if cut is not None: m = m & cut
        f.part(m, IRON, relief(m, 6) * .6 + .16 + lo + .10 * MAS(m)); z = at((0, -g))[1]; v = Y - z
        for a in (-20, 0, 20): f.stroke(S((a, -86), (a, -14)), IRON[1], .7, m, 90); f.stroke(S((a + 1.4, -86), (a + 1.4, -14)), IRON[3], .5, m, 90)
        for b in (-74, -56, -36, -20):
            q = tube(S((-31, b), (0, b + .6), (31, b)), (2.7, 2.7), 60); k = q[0] & m; f.part(k, IRON, q[1] + .10 + lo)
            for a in range(-26, 28, 7): r = S((a, b))[0]; f.flat(k & (np.hypot(X - r[0], Y - r[1]) < 1.3), BRASS[2]); f.flat(k & (np.hypot(X - r[0] + .5, Y - r[1] + .5) < .7), BRASS[3])
        rust = m & (noise(X * .34, Y * .10, 6) > .66); f.ink(rust, IRON, .28 + lo)
        a, b = S((-29, -14), (29, -2)); k = m & (Y > a[1] - .5); f.part(k, BRASS, .72 + lo); f.flat(k & (((X - a[0]) + (Y - a[1])) % 12 < 6), STONE[0]); f.stroke(S((-29, -14.6), (0, -14.2), (29, -14.6)), IRON[0], .8, m); f.stroke(S((-29, -2.8), (0, -2.8), (29, -2.8)), CHAIN[2], .9, m)      # the lip that nobody should stand under
        q = S((-2, -46))[0]                                         # a porthole, for whoever is on the other side
        d = np.hypot(X - q[0], Y - q[1])
        if cut is None or cut[int(min(H - 1, max(0, q[1]))), int(q[0])]:
            w_ = (d < 14.6) & m; f.part(w_, BRASS, .62 - .022 * (X - q[0] + Y - q[1]) + lo); [f.flat(w_ & (np.hypot(X - q[0] - 12.4 * math.cos(k * tau / 8 + .2), Y - q[1] - 12.4 * math.sin(k * tau / 8 + .2)) < 1.1), BRASS[1]) for k in range(8)]
            i_ = (d < 10.4) & m; f.flat((d < 11.2) & m, BRASS[0]); f.flat(i_, WATER[0]); lv = q[1] + 10 - 20 * p['level']; wl = i_ & (Y > lv + 1.1 * np.sin(X * .6 + tau * t)); f.ink(wl, WATER, .50 - .02 * (Y - lv) + .08 * np.sin(X * .5 + Y * .4 + tau * t)); f.flat(wl & ~np.roll(wl, 1, 0), WATER[4])
            fx = p['fish'];
            if abs(fx) < 1.4 and p['level'] > .3: x, y, dr = q[0] + 10 * fx, max(lv + 5, q[1] + 2.6), 1 if math.cos(tau * t) > 0 else -1; body = (((X - x) / 4.6) ** 2 + ((Y - y) / 2.7) ** 2 < 1) | ((np.abs(X - x - 5.4 * dr) < 2.2) & (np.abs(Y - y) < .8 + 1.1 * ((X - x) * dr - 3.6))); f.ink(body & i_, FISH, .74 - .10 * (Y - y)); f.flat(i_ & (np.hypot(X - x + 2.6 * dr, Y - y + .8) < 1.2), WATER[4]); f.flat(i_ & (np.abs(X - x + 3 * dr) < .6) & (np.abs(Y - y + .8) < .6), STONE[0])
            f.flat(i_ & (np.abs((X - q[0]) + (Y - q[1]) + 8) < 1.3) & (d < 9), WATER[3]); f.port = q
        return m
    if g > 2: sluice(None, -.16)
    # --- the shoulders: a wheel on each, and between them all the masonry
    G = lambda u, v: (CX + p['x'] + u, min(GROUND + .8, GROUND + v))
    def arm(P4, lo, sd, w=(13., 13.6, 12.4, 11.4, 11.)):
        m, q, d = f.limb(P4, w, STONE, lo, lambda q, d: .16 * MAS(None, 2 + sd), n=60); n = 6
        for k in range(1, n):                                      # courses of stone, bent with the arm
            z = k / n; a, b = curve(P4, z), curve(P4, min(1, z + .02)); r = math.atan2(b[1] - a[1], b[0] - a[0]) + math.pi / 2; wd = 12.6; c, s = math.cos(r), math.sin(r); f.stroke([(a[0] - c * wd, a[1] - s * wd), (a[0] - s * 2.2, a[1] + c * 2.2), (a[0] + c * wd, a[1] + s * wd)], STONE[0], .8, m); f.stroke([(a[0] - c * wd - s * 1.4, a[1] - s * wd + c * 1.4), (a[0] - s * 3.6, a[1] + c * 3.6), (a[0] + c * wd * .4 - s * 1.4, a[1] + s * wd * .4 + c * 1.4)], STONE[4 if lo > -.05 else 3], .5, m)
            e = curve(P4, min(1, z + 1 / n)); o = (4.4 if k % 2 else -3.6); f.stroke([(a[0] + c * o, a[1] + s * o), (e[0] + c * o, e[1] + s * o)], STONE[0], .7, m)
        return m
    def fist(b, r, lo, mode=0, k=0.):                              # mode 0: closed round something that crosses it; 1: with a finger out
        c, s = math.cos(r), math.sin(r); B = lambda *L: [(b[0] + u * c - v * s, min(GROUND + .8, b[1] + u * s + v * c)) + tuple(z) for u, v, *z in L]
        f.form(B((-8, -10.6), (-2, -11.6), (0, -11), (0, 11), (-2, 11.6), (-8, 10.6)), BRASS, 4, lo + .02); [f.orb(*B((-4, v))[0], 1.6, 1.6, BRASS, .16) for v in (-6.6, 0, 6.6)]
        f.form(B((0, -9.6), (8, -11.6), (15, -10.6), (17.6, -4), (17.6, 5), (14, 11), (6, 11), (0, 9.4)), STONE, 6, lo + .06)
        if k > .05: f.limb(B((12, -5), (17 + 6 * k, -5), (18 + 12 * k, -4.4)), (4.2, 3.8, 3.2), STONE, lo + .14, n=20); f.stroke(B((16 + 5 * k, -8.4), (16 + 5 * k, -1.6)), STONE[1], .6)
        for v in (-5.4, 0, 5.4): f.stroke(B((7, v), (17, v * 1.04)), STONE[0], .8)
        f.form(B((3, -12), (10, -13.4), (14, -9), (10, -6.4), (3, -7)), STONE, 3, lo + .16)
    def wheel(u, v, r_, a, lo, sx=1.):
        q = at((u, v)); f.orb(q[0], q[1], r_ - 2, r_ - 2, STONE, lo - .24, tex=.2); d = np.hypot((X - q[0]) / sx, Y - q[1]); an = np.arctan2(Y - q[1], (X - q[0]) / sx) - a; rm = r_ + .9 * np.cos(an * 12)
        for k in range(5): b = a + k * tau / 5; f.limb([q, (q[0] + math.cos(b) * (r_ - 2) * sx, q[1] + math.sin(b) * (r_ - 2))], (2.6, 1.9), BRASS, lo + .02, n=16)
        m = (d < rm) & (d > r_ - 5); f.part(m, BRASS, .60 + lo - .020 * (X - q[0]) - .024 * (Y - q[1]) - .16 * np.abs((d - r_ + 2.4) / 2.6) ** 2 + .05); f.orb(q[0], q[1], 5., 5., BRASS, lo + .10); f.orb(q[0], q[1], 2.4, 2.4, IRON, .1); return q
    if p['ruin']: ruin(f, p, at, wheel, anchor, G); low = Y > GROUND + 1.6; f.solid &= ~low; f.lit &= ~low; f.p = p; f.at = at; return f
    # --- boots of the arch
    for sd, (fx, fy), lo in ((-1, p['feet'][0], .06), (1, p['feet'][1], -.08)):
        a = at((sd * 36, -22)); L = [(a[0] - 13, a[1]), (a[0] + 13, a[1])] + [G(fx + 17, -fy - 12), G(fx + 19, -fy) + (1,), G(fx - 21, -fy) + (1,), G(fx - 19, -fy - 10)]; m = f.form(L, STONE, 7, lo, .2, 5); f.stroke([G(fx - 18, -fy - 12), G(fx, -fy - 13), G(fx + 17, -fy - 12)], STONE[0], .8, m); [f.stroke([G(fx + u, -fy - 9), G(fx + u, -fy)], STONE[0], .8, m) for u in (-10, 1, 11)]
        f.ink(m & (noise(X * .22, Y * .3, 4) > .56), MOSS, .40 + lo)
    # --- the arch
    body = f.form(P((-45, -4, 1), (-43, -40), (-45, -70), (-47, -90), (-36, -101), (0, -105), (36, -101), (47, -90), (45, -70), (43, -40), (45, -4, 1)), STONE, 10, .02, .22, 1); hole = ring(P((-29, 1, 1), (-29, -76), (-22, -84), (0, -89), (22, -84), (29, -76), (29, 1, 1)))
    for k, v in enumerate(range(-14, -84, -11)):
        for sd in (-1, 1):
            f.stroke(P((sd * 29, v), (sd * 48, v + .5)), STONE[0], .8, body); f.stroke(P((sd * 29, v + 1.6), (sd * 48, v + 2.1)), STONE[3 if sd > 0 else 4], .5, body); u = sd * (39 if k % 2 else 34); f.stroke(P((u, v), (u, v - 11)), STONE[0], .7, body)
    for k in range(9):                                             # voussoirs
        a = math.pi * (k + .5) / 9; f.stroke(P((-28 * math.cos(a), -74 - 14 * math.sin(a)), (-42 * math.cos(a), -76 - 27 * math.sin(a))), STONE[0], .8, body)
    wl = at((0, -20))[1]; f.ink(body & (Y > wl + 9 * noise(X * .18, X * 0, 7)), MOSS, .34 + .5 * (relief(body, 10) - .45) + .16 * MAS(body)); f.ink(body & (Y < wl) & (noise(X * .16, Y * .2, 11) > .68), MOSS, .44 + .3 * MAS(body))
    # how deep it is: he keeps it by law
    m = f.slab(P((32, -74), (39.4, -74), (38.4, -24), (31.6, -24)), WATER, .92, .1); [f.stroke(P((32, v), (35.4 + 1.6 * (k % 2 == 0), v)), IRON[1], .7, m) for k, v in enumerate(range(-71, -24, 5))]
    # --- the opening, and the cistern waiting behind
    f.flat(hole, STONE[0]); f.hole = hole
    if g > 1:
        z = at((0, -78))[1]; f.ink(hole, WATER, .20 + .10 * np.sin(X * .3 + Y * .2 + tau * t * 2) + .012 * (Y - z)); [f.flat(hole & (np.hypot((X - q[0]) / 1.5, Y - q[1]) < 1.6), WATER[3]) for q in P((-12, -30), (9, -44), (-5, -58), (16, -20), (-18, -50))]
    sluice(hole, 0.); f.stroke(P((-29, 0), (-29, -76), (-22, -84), (0, -89), (22, -84), (29, -76), (29, 0)), STONE[0], .8, None, 120)
    if p['crack']:
        for L in (((-44, -86), (-38, -72), (-42, -58), (-34, -44), (-38, -30)), ((44, -92), (37, -78), (41, -64), (34, -50), (38, -34)), ((-10, -90), (-16, -98), (-8, -104)), ((30, -12), (38, -20), (34, -28))): n_ = max(2, int(len(L) * min(1, p['crack']) + .5)); f.stroke(P(*L[:n_]), STONE[0], .6 + .5 * p['crack'])
    # chains of the winch
    for sd in (-1, 1):
        a = at((sd * 18, -80 - g if g < 30 else -110)); b = at((sd * 46, -97)); chain(f, [a, ((a[0] + b[0]) / 2, (a[1] + b[1]) / 2 + 2.6 * (g < 2)), b], -.02)
        if g < 30: d = np.hypot(X - a[0], Y - a[1] - 2); f.part((d < 5) & (d > 2.4), CHAIN, .7)
    f.lit &= ~f.solid | f.lit
    # --- the arm that is free, and the keys
    def right():
        a = at((47, -92)); e, b = at(p['e2']), at(p['w2']); L = [a, ((a[0] + e[0]) / 2 + 3, (a[1] + e[1]) / 2 - 1), e, ((e[0] + b[0]) / 2 + 1, (e[1] + b[1]) / 2), b]; arm(L, -.06, 1); r = math.atan2(b[1] - L[3][1], b[0] - L[3][0])
        q = (b[0] - math.cos(r) * 4, b[1] - math.sin(r) * 4); k = p['keys']                                    # every lock in the city
        for j, (da, l) in enumerate(((-.46, 25), (.40, 24), (-.04, 31))):
            z = (q[0], q[1] + 15); A = math.pi / 2 + da + .20 * k; c, s = math.cos(A), math.sin(A); K = lambda *L: [(z[0] + u * c - v * s, min(GROUND + .8, z[1] + u * s + v * c)) for u, v in L]; d = np.hypot(X - K((3, 0))[0][0], Y - K((3, 0))[0][1]); R = (CHAIN, BRASS, BRASS)[j]; f.part((d < 4.2) & (d > 1.8), R, .62); f.limb(K((7, 0), (l, 0)), (1.5, 1.5), R, .10, n=20); f.slab(K((l - 6, 1), (l - 1, 1), (l - 1, 6), (l - 6, 5)), R, .62)
        d = np.hypot((X - q[0]) / .9, Y - q[1] - 5); f.part((d < 14.4) & (d > 11.6), BRASS, .7 - .02 * (X - q[0])); fist(b, r, -.04, 1, p['plug']); f.tip = (b[0] + math.cos(r) * (18 + 12 * p['plug']) + math.sin(r) * 4.6, b[1] + math.sin(r) * (18 + 12 * p['plug']) - math.cos(r) * 4.6); wheel(49, -95, 16.5, -p['wh'], -.08, .94)
    # --- the jets
    def spouts():
        for u, v, a, l in p['leaks']:
            q = at((u, v)); c, s = math.cos(a), math.sin(a); e = (q[0] + c * l, min(GROUND - 1, q[1] + s * l + l * l * .012)); m = (q[0] + c * l * .5, q[1] + s * l * .5); f.limb([q, m, e], (1.5, 2.2, 3.2), WATER, .24, lambda k, d: .16 * np.sin(k * 26 - tau * t * 4), n=40, line=WATER[1])
            for j in range(5): b = j * 1.9 + t * 9; f.orb(e[0] + 5 * math.cos(b) * (.5 + .12 * j), min(GROUND - 1, e[1] - 3 * abs(math.sin(b)) - j * .7), 2. - .22 * j, 1.9 - .2 * j, WATER, .3)
    def left():
        a = at((-47, -92)); e, b = at(p['e']), at(p['w']); L = [a, ((a[0] + e[0]) / 2 - 3, (a[1] + e[1]) / 2 - 1), e, ((e[0] + b[0]) / 2 - 1, (e[1] + b[1]) / 2), b]; r = math.atan2(b[1] - L[3][1], b[0] - L[3][0]) + p['hd']; hw = at((-49, -95))
        x, y, an = p['anc']; hold = at((x, y)) if p['held'] else G(x, y)
        if not p['held']: arm(L, .08, 0); tip = anchor(f, hold, an); g0 = (b[0] + math.cos(r) * 10, b[1] + math.sin(r) * 10); chain(f, [g0, ((g0[0] + tip[0]) / 2 + p['sag'][0], (g0[1] + tip[1]) / 2 + p['sag'][1]), tip], .06, 1.15); fist(b, r, .10, 1, p['plug1'])
        else: arm(L, .08, 0); tip = anchor(f, (b[0] + math.cos(r) * 10, b[1] + math.sin(r) * 10), an); fist(b, r, .10)
        if p['held']: chain(f, [tip, ((tip[0] + hw[0]) / 2 - 9, (tip[1] + hw[1]) / 2 - 9), (hw[0] - 6, hw[1] - 13)], .04)
        wheel(-49, -95, 16.5, p['wh'], .06, .94)
    if p['guard'] or p['plug'] > .05 or p['plug1'] > .05: spouts(); visage(f, p, at); right(); left(); bars(f, p, at)
    else: right(); spouts(); left(); visage(f, p, at)
    low = Y > GROUND + 1.6; f.solid &= ~low; f.lit &= ~low; f.p = p; f.at = at; return f
def idle(i):
    t, b, l, l2, l3 = sway(i); k = {7: .25, 8: .7, 9: 1., 10: 1.05, 11: 1., 12: .5}.get(i, 0.)          # a rivet gives; he looks at it, puts a finger there, and hums while it dries
    h = {10: .2, 11: .55, 12: .85, 13: 1., 14: 1., 15: 1., 16: 1., 17: 1., 18: .8, 19: .4, 20: .1}.get(i, 0.); see = {8: .5, 9: 1., 10: 1., 11: 1., 12: 1., 13: 1., 14: .6, 15: .2}.get(i, 0.); hum = {15: .4, 16: .8, 17: .3, 18: .8, 19: .4}.get(i, 0.)
    return figure(t=t, lean=1.5 * l, sq=1 + .009 * b, head=(.4 * l2 + 1.4 * see, -.5 * b + 1.2 * see, .012 * l2 + .05 * see), cap=(0, -.8 * hum, .02 * hum), eye={2: .45, 3: .05, 4: .5}.get(i, .8 + .2 * (k > .5)), brow=.3 - .9 * (.4 < k) + .5 * hum, look=(-1.2 + 2.2 * see, .3 + 1.7 * see), must=.10 * l2 + .5 * hum, wh=.05 * l2, e=(-66 - .5 * b, -68 - .4 * b), w=(-70, -47 - .3 * b), anc=(-72, -44, .008 * l),
                  e2=(66 + 6 * h, -66 + 8 * h), w2=(62 - 14 * h, -42 - 16 * h - 6 * math.sin(math.pi * h)), plug=1. * (h > .5) * h, keys=.5 * l3 - 1.2 * (0 < h < 1), leaks=((17, -53, 2.5, 34 * k),) if k else (), level=.55 + .05 * l2, fish=1.15 * math.sin(tau * t))
def geyser(f, x, h, k=1., seed=0):                                 # water with nowhere else to go
    if h < 4: return
    w = 6.6 * k; q = GROUND - h; rg = np.random.default_rng(seed); m = f.form([(CX + x - w * 1.5, GROUND + 1, 1), (CX + x - w * .8, GROUND - h * .35), (CX + x - w * .9, GROUND - h * .74), (CX + x - w * 1.7, q + 5), (CX + x - w * .7, q - 3), (CX + x + w * .3, q - 5), (CX + x + w * 1.6, q + 3), (CX + x + w * .9, GROUND - h * .72), (CX + x + w * .8, GROUND - h * .35), (CX + x + w * 1.5, GROUND + 1, 1)], WATER, 5, .10, .2, seed, add=.16 * np.sin((X - CX - x) * 1.1 + 2 * np.sin(Y * .16 + seed)))
    for j in range(7): a = rg.uniform(-1, 1); f.orb(CX + x + a * w * 1.9, q + 1 - 5 * (1 - a * a) + rg.uniform(-2, 3), 3.6 - 1.4 * abs(a), 3.2 - 1.2 * abs(a), WATER, .34)
    for j in range(8): a = rg.uniform(-1, 1); f.orb(CX + x + a * w * 3.4, q - rg.uniform(-14, 16) * k, 1.6, 1.9, WATER, .28)
def flood(f, k, t, x0=0., boot=True):                              # all of it at once
    R = 34 + 164 * k; H1 = 60 + 6 * math.sin(t * 5); A = lambda *L: [(CX + x0 + u, GROUND + min(1, v)) + tuple(z) for u, v, *z in L]; c = -R
    m = f.form(A((29, -40), (24, -62), (8, -74), (-14, -74), (-36, -68), (c * .42 - 14, -H1 + 6), (c * .66, -H1 + 16), (c * .84, -H1 + 6), (c * .97, -H1 - 6), (c - 13, -H1 + 6), (c - 20, -H1 + 24, 1), (c - 9, -H1 + 18), (c - 6, -28), (c - 18, -10), (c - 12, 1, 1), (40, 1, 1), (33, -16)), WATER, 13, -.06, .14, 2, add=.17 * np.sin((Y - GROUND) * .42 + 2.6 * np.sin((X - CX) * .035 + t * 3) + (X - CX) * .05))
    e = m & ~np.roll(m, 1, 0); f.flat(e, WATER[4]); f.flat(np.roll(e, 1, 0) & m & (noise(X * .25, Y * 0 + t, 3) > .35), WATER[4]); f.flat(np.roll(e, 2, 0) & m & (noise(X * .22, Y * 0 + t, 5) > .6), WATER[3])
    st = m & (np.abs(np.sin((Y - GROUND) * .21 + 2.6 * np.sin((X - CX) * .035 + t * 3) + (X - CX) * .025)) > .985) & (noise(X * .09 + t * 3, Y * .3, 12) > .5); f.flat(st, WATER[4]); f.norim |= m; rg = np.random.default_rng(int(t * 10))
    for j in range(16): a = rg.random(); f.orb(CX + x0 + c - 16 + 34 * a, GROUND - rg.uniform(2, H1 + 4) * (.5 + .5 * a), rg.uniform(2.4, 5.4), rg.uniform(2.2, 4.8), WATER, .34)
    for j in range(12): f.orb(CX + x0 + c - rg.uniform(4, 34), GROUND - rg.uniform(4, H1 + 26), rg.uniform(1., 2.2), rg.uniform(1., 2.4), WATER, .30)
    if boot and k > .35:
        q = (CX + x0 + c * .60, GROUND - H1 + 4 + 5 * math.sin(t * 9)); r = -.5 + .6 * math.sin(t * 7); cc, ss = math.cos(r), math.sin(r); f.form([(q[0] + (u * cc - v * ss), q[1] + (u * ss + v * cc)) + tuple(z) for u, v, *z in ((-3, -11), (5, -12), (5, -2), (6, 5, 1), (-9, 5, 1), (-11, 1), (-4, -2))], IRON, 3, .02); f.stroke([(q[0] + (u * cc - v * ss), q[1] + (u * ss + v * cc)) for u, v in ((-9.6, 3.6), (5, 3.6))], BRASS[1], .8)
        tenant(f, x0 + c * .80, -H1 - 12 - 8 * math.sin(t * 6), .5 - .9 * math.sin(t * 5), 1.05)
AT = steps(BASE, None,
    dict(lean=2, sq=.99, e=(-70, -72), w=(-78, -56), anc=(0, 0, .55), head=(1, 0, .02), brow=.8, must=.2, w2=(64, -44), keys=.6, wh=.5, t=.05),
    dict(lean=7, sq=1., e=(-72, -96), w=(-76, -120), anc=(0, 0, 2.1), head=(2, 0, .05), brow=1., eye=1., jaw=.2, keys=-.6, wh=1.4, cap=(0, 0, .03), t=.1),
    dict(lean=13, x=5, sq=.96, wide=1.02, e=(-66, -102), w=(-58, -126), anc=(0, 0, 3.75), head=(3, 1, .09), jaw=.5, must=-.3, e2=(70, -62), w2=(70, -38), keys=1., wh=2.2, look=(-1.8, .4), t=.15),
    dict(x=-8, lean=-7, sq=1.03, wide=.98, held=0, e=(-72, -98), w=(-98, -108), anc=(-166, -126, 2.2), sag=(4, 9), head=(-3, -1, -.05), jaw=1., must=.7, cap=(2, -5, .08), e2=(62, -72), w2=(68, -54), keys=-1.4, wh=4., feet=((-42, 7), (36, 0)), t=.2),
    dict(x=-16, lean=-16, sq=.93, wide=1.05, e=(-80, -76), w=(-104, -58), anc=(-162, -36, .42), sag=(0, 9), head=(-5, 2, -.10), jaw=1.2, brow=1.2, must=1., cap=(-1, 1, -.04), keys=-1.8, wh=5.4, feet=((-46, 0), (36, 0)), t=.25),
    dict(lean=-14, sq=.95, sag=(0, 12), jaw=.8, must=.4, keys=1., cap=(0, -2, .03), t=.32),
    dict(x=-9, lean=0, sq=.98, wide=1.02, e=(-72, -72), w=(-88, -64), anc=(-132, -36, -.32), sag=(0, 3), head=(0, 0, .03), jaw=.2, must=-.2, cap=(0, 0, 0.), wh=3.6, keys=.8, e2=(66, -66), w2=(63, -44), brow=.9, t=.42),
    dict(x=-3, lean=4, sq=1., wide=1., held=1, e=(-70, -76), w=(-80, -62), anc=(0, 0, .30), head=(1, 0, .03), jaw=0., must=0., wh=1.2, keys=-.4, feet=((-38, 0), (36, 0)), brow=.5, eye=.8, t=.5),
    dict(x=-1, lean=1, e=(-66, -68), w=(-71, -49), anc=(0, 0, .06), head=(0, 0, 0.), wh=.3, keys=.2, w2=(62, -42), feet=((-36, 0), (36, 0)), t=.55))
def attack(i):
    if i == 0: return idle(0)
    H_ = {5: (44, 62, 34), 6: (74, 96, 66), 7: (58, 60, 68), 8: (18, 12, 24)}.get(i, ()); f = figure(**{**AT[i], 'pre': lambda f: [geyser(f, x, h, 1.1 if i < 8 else .8, j + i) for j, (x, h) in enumerate(zip((-204, -174, -122), H_))]})
    if i == 4: sweep(f, CX - 60, GROUND - 92, 104, 5.4, 3.7, 14, .7)
    if i == 5: sweep(f, CX - 66, GROUND - 74, 116, 4.3, 2.9, 16, .8); dust(f, CX - 160, GROUND - 1, 9, 34, 1., 2)
    if i in (5, 6, 7): puddle(f, -160, (44, 58, 60)[i - 5], i)
    return f
HV = steps(BASE, None,
    dict(sq=.97, wide=1.01, brow=.9, must=.3, look=(-1.8, .2), e2=(62, -82), w2=(74, -92), keys=1., wh=.4, t=.05),
    dict(sq=.95, lean=2, e2=(72, -92), w2=(66, -120), wh=1.2, gate=7, brow=1.1, jaw=.2, keys=-1., eye=1., head=(0, 1, 0.), t=.1),
    dict(sq=.97, lean=4, w2=(74, -108), wh=2.6, gate=24, jaw=.4, must=-.2, keys=1.4, head=(1, 0, .03), t=.15),
    dict(sq=.99, lean=5, w2=(64, -122), wh=4., gate=46, jaw=.6, keys=-1.4, t=.2),
    dict(sq=1.01, lean=8, w2=(76, -106), wh=5.6, gate=80, jaw=.8, must=.2, brow=1.3, keys=1.4, crack=.2, t=.26),
    dict(sq=.96, wide=1.03, lean=12, x=5, w2=(80, -118), e2=(72, -96), wh=6.4, gate=98, jaw=.2, must=-.6, eye=1.1, head=(2, 1, .06), keys=0., t=.32),
    dict(sq=1.02, wide=1., lean=-3, x=-3, gate=104, jaw=1.2, must=.9, cap=(1, -5, .06), head=(-2, 0, -.04), e2=(66, -84), w2=(84, -92), keys=-1.6, feet=((-42, 0), (38, 0)), t=.38),
    dict(sq=.97, wide=1.02, lean=-13, x=-10, gate=104, jaw=1.4, must=1.2, cap=(3, -9, .14), head=(-4, 1, -.09), keys=-2., e=(-74, -76), w=(-82, -58), anc=(0, 0, .3), feet=((-46, 0), (38, 0)), t=.44),
    dict(lean=-11, gate=106, must=.9, cap=(3, -7, .10), t=.52), dict(lean=-5, x=-6, sq=1.01, gate=90, jaw=.8, must=.5, cap=(1, -2, .04), wh=5., w2=(78, -110), e=(-68, -70), w=(-72, -50), anc=(0, 0, .1), t=.6),
    dict(lean=0, x=-3, sq=.91, wide=1.06, gate=0, wh=-1., jaw=.1, must=1.1, cap=(0, -10, -.06), head=(0, 2, 0.), eye=.3, e2=(72, -60), w2=(72, -36), keys=-2.2, feet=((-38, 0), (37, 0)), t=.7),
    dict(sq=1.03, wide=.99, gate=5, must=-.4, cap=(0, 1, .02), head=(0, -1, 0.), eye=.7, e2=(66, -68), w2=(62, -46), keys=1., wh=-.4, x=-1, t=.78), dict(sq=.99, wide=1., gate=0, must=.3, cap=(0, 0, 0.), head=(0, 0, 0.), brow=.4, eye=.8, w2=(62, -42), wh=0., keys=-.4, x=0, feet=((-36, 0), (36, 0)), t=.86))
def heavy(i):
    if i == 0: return idle(0)
    f = figure(**{**HV[i], 'crack': 0.}); k = {7: .42, 8: 1., 9: 1.02, 10: .98}.get(i)
    if 2 <= i <= 6: j = i - 2; puddle(f, -16 - 8 * j, 34 + 12 * j, i); [f.orb(CX - 40 + (n * 31 + i * 17) % 70, GROUND - 4 - (n * 7) % (6 + 5 * j), 1.8, 2., WATER, .3) for n in range(4 + 2 * j)]
    if k: flood(f, k, i * .31, HV[i]['x']); 
    if i in (8, 9): geyser(f, -188, 84 if i == 8 else 66, 1.2, i); 
    if i == 11: puddle(f, -96, 116, i); dust(f, CX, GROUND - 1, 9, 58, 1.1, 3); tenant(f, -118, -9, .2); sparks(f, [(CX + 40 * math.cos(n * .7), GROUND - 6 - 14 * abs(math.sin(n * .7)), 1.3) for n in range(9)], LAMP)
    if i == 12: puddle(f, -96, 92, i); tenant(f, -124, -20, -.7)
    if i == 13: puddle(f, -92, 54, i); tenant(f, -112, -5, .1)
    return f
SHUT = dict(guard=1, held=0, anc=(-98, -41, 0.), sag=(-7, 16), e=(-46, -34), w=(-15, -62), e2=(46, -34), w2=(16, -62), sq=.95, wide=1.02, brow=1.1, eye=.9, head=(0, 2, 0.), look=(-1.4, .4))
CT = steps(BASE, None,
    dict(leaks=((17, -53, 2.5, 26), (-20, -30, 2.7, 22)), brow=-.8, eye=1.05, look=(1., 1.8), head=(1, 1, .05), must=.4, e2=(66, -70), w2=(66, -52), keys=.8, t=.05),
    dict(leaks=((17, -53, 2.5, 34), (-20, -30, 2.7, 34), (-6, -72, 2.3, 30)), look=(-.6, 1.9), head=(-1, 1, -.05), must=.8, w2=(70, -64), keys=-.8, wh=.4, t=.1),
    dict(lean=2, sq=1.03, brow=1., look=(-1.4, 0), head=(0, -1, 0.), jaw=.6, must=.2, leaks=((17, -53, 2.5, 38), (-20, -30, 2.7, 38), (-6, -72, 2.3, 36)), held=0, anc=(-98, -41, 0.), sag=(-4, 9), e=(-74, -66), w=(-68, -84), e2=(74, -64), w2=(68, -82), keys=1.4, wh=1., t=.16),
    dict(SHUT, sq=.90, wide=1.05, lean=0, jaw=0., must=.9, cap=(0, -5, 0.), leaks=(), bars=.35, keys=-1.6, wh=2., t=.22), dict(SHUT, bars=1., must=.2, cap=(0, 0, 0.), keys=.6, wh=2.4, t=.3), dict(sq=.96, keys=-.3, look=(-.4, .4), must=.1, t=.38), dict(sq=.95, look=(.9, .4), t=.46), dict(sq=.96, look=(-1.4, .4), must=.2, t=.54),
    dict(bars=.4, sq=.98, head=(0, 0, 0.), brow=.6, must=.4, wh=1.2, t=.62), dict(BASE, sq=1.02, lean=1, e=(-68, -70), w=(-72, -52), e2=(68, -66), w2=(63, -46), keys=1., must=.5, eye=.5, wh=.3, t=.7), None)
def cast(i):
    if i in (0, 11): return idle(0)
    f = figure(**CT[i]); k = {4: .7, 5: 1., 6: 1., 7: 1., 8: .9, 9: .4}.get(i, 0)
    if k:                                                          # not a drop: the whole cistern stands still round him
        cx, cy = CX, GROUND - 58; an = np.arctan2((Y - cy) / 1.05, X - cx); d = np.hypot(X - cx, (Y - cy) / 1.05); air = (~f.solid) & (Y < GROUND)
        for j in range(3): R0 = 92 + 9 * j + 2 * math.sin(i * 1.3 + j); f.glow(np.where((np.abs(d - R0 - 2.4 * np.sin(an * 9 + i * .9 * (-1) ** j)) < (1.15, .8, .5)[j]), k * (.95, .7, .5)[j], 0) * air, WATER)
        for j in range(12): a = j * tau / 12 + .12 * i; R0 = 101 + 4 * math.sin(j * 2.3 + i); x, y = cx + R0 * math.cos(a), cy + R0 * math.sin(a) * 1.05; f.glow(np.where(((X - x) / 2.) ** 2 + ((Y - y) / 2.6) ** 2 < 1, .95 * k, 0) * air, WATER)
        e = grow(grow(f.solid)) & ~f.solid & (Y < GROUND - 1); f.glow(np.where(e, .62 * k, 0), WATER)
    if i == 4: sparks(f, [(CX + 26 * math.cos(n * .8), GROUND - 66 + 30 * math.sin(n * .8), 1.4) for n in range(9)], LAMP)
    return f
HT = steps(BASE, dict(x=8, lean=11, sq=.98, head=(3, 0, .12), cap=(4, -8, .28), eye=.2, brow=-1., jaw=1., must=1.2, wh=-1.4, e=(-68, -78), w=(-80, -62), anc=(0, 0, .5), e2=(72, -76), w2=(84, -66), keys=-2., leaks=((17, -53, 2.4, 40), (-22, -30, 2.7, 36), (4, -72, 2.2, 34)), crack=.5, level=.8, fish=-.8, feet=((-34, 6), (38, 0)), t=.05),
    dict(x=13, lean=16, sq=.95, head=(4, 0, .18), cap=(8, -15, .55), wh=-2.6, w=(-82, -68), anc=(0, 0, .75), w2=(88, -74), keys=-2.4, leaks=((17, -53, 2.4, 46), (-22, -30, 2.7, 44), (4, -72, 2.2, 42)), crack=.7, feet=((-30, 11), (40, 0)), t=.1),
    dict(x=10, lean=7, sq=.97, head=(1, 1, .06), cap=(5, -8, .26), eye=.5, jaw=.5, must=.4, wh=-1.6, w=(-76, -56), anc=(0, 0, .3), e2=(68, -70), w2=(74, -52), keys=1.6, leaks=((17, -53, 2.4, 30), (-22, -30, 2.7, 28)), feet=((-34, 0), (38, 0)), crack=.4, t=.18),
    dict(x=6, lean=-2, sq=1., head=(-1, 0, -.03), cap=(0, 1, -.06), eye=.8, brow=1., jaw=.1, must=-.3, wh=-.6, w=(-71, -49), anc=(0, 0, .08), e2=(66, -68), w2=(64, -44), keys=-1., leaks=((17, -53, 2.4, 14),), crack=.15, level=.6, fish=0., t=.26),
    dict(x=3, lean=-2, head=(0, 0, 0.), cap=(0, 0, 0.), wh=-.2, keys=.5, leaks=(), crack=0., anc=(0, 0, 0.), t=.32), dict(x=1, lean=0, w2=(62, -42), wh=0., keys=0., brow=.5, must=0., w=(-70, -47), t=.38), None)
def hurt(i): return idle(0) if i == 6 else figure(**HT[i])
DT = steps(BASE, dict(HT[0]), dict(HT[1]),
    dict(x=6, lean=1, head=(1, 1, .05), cap=(1, -1, .06), eye=1., brow=-1., jaw=.3, must=.3, look=(.8, 1.8), leaks=((-22, -30, 2.7, 34), (4, -72, 2.2, 30)), e2=(72, -58), w2=(48, -58), plug=1., keys=1., crack=.7, wh=-1., feet=((-36, 0), (38, 0)), w=(-72, -50), anc=(0, 0, .1), t=.2),
    dict(held=0, anc=(-98, -41, -.08), sag=(-6, 12), e=(-66, -44), w=(-46, -26), plug1=1., leaks=((4, -72, 2.2, 34),), look=(-1., 1.9), head=(-1, 1, -.05), keys=-.5, crack=.85, t=.26),
    dict(leaks=((4, -72, 2.0, 40), (-12, -62, 2.6, 34), (24, -30, 2.2, 30)), look=(-1.2, .2), eye=.9, brow=-1.3, head=(0, 0, 0.), must=-.9, jaw=0., crack=1., t=.32),
    dict(sq=.96, leaks=((4, -72, 1.9, 44), (-12, -62, 2.6, 42), (24, -30, 2.2, 36), (-24, -76, 2.7, 34)), eye=.5, must=-1.2, crack=1.3, head=(0, 2, 0.), x=6, t=.38),
    dict(sq=.88, wide=1.05, lean=-3, gate=10, eye=1.1, jaw=.8, cap=(2, -6, .12), leaks=((4, -70, 2.0, 40), (-12, -62, 2.6, 40)), plug=0., plug1=0., e2=(74, -62), w2=(78, -40), e=(-74, -62), w=(-82, -44), crack=1.6, t=.44),
    dict(sq=1., wide=1., lean=0, gate=0, leaks=(), ruin=.3, anc=(-112, -26, -.9), head=(0, 34, -.06), cap=(3, -12, .22), eye=.9, jaw=.7, roll=(-44, -56, 1., 1.), x=0, t=.5), dict(ruin=.68, anc=(-122, -14, -1.25), head=(0, 62, .08), cap=(3, -18, .34), eye=.5, jaw=.3, roll=(-66, -34, 2.4, 1.), t=.56),
    dict(ruin=1., head=(0, 78, .12), cap=(1, -6, .10), eye=.35, must=-.8, jaw=0., brow=-.8, anc=(-126, -8, -1.35), roll=(-92, -17, 4., 1.), t=.62), dict(cap=(-2, 5, -.10), eye=.2, roll=(-101, -17, 4.8, .7), head=(0, 80, .12), t=.7), dict(cap=(-3, 9, -.14), eye=0., roll=(-104, -16, 5.1, .42), t=.8), dict(t=.9))
def death(i):                                                      # ten fingers, eleven leaks
    q = DT[min(i, len(DT) - 1)]; f = figure(**q)
    if i == 6: flood(f, .28, 1.2, 0, False)
    if i in (7, 8, 9): dust(f, CX, GROUND - 1, 11, 72 + 12 * (i - 7), (1.3, 1.1, .7)[i - 7], 3)
    if i == 7: geyser(f, -80, 44, 1., 3); tenant(f, -70, -72, -.9)
    if i >= 8: y, r = {8: (-48, .6), 9: (-20, 1.1), 10: (-7, .1), 11: (-22, -.6), 12: (-6, .1), 13: (-20, .5)}.get(i, (-6, .1)); tenant(f, -58 - 3 * (i - 8) if i < 14 else -76, y, r)
    f.gone = {11: .10, 12: .27, 13: .47, 14: .68, 15: .90, 16: 9}.get(i, 0); return f
CLIPS = dict(idle=(idle, 24), attack=(attack, 10), heavy=(heavy, 14), cast=(cast, 12), hurt=(hurt, 7), death=(death, 17)); STRIKES = dict(attack=[5], heavy=[8]); VOICE, LIGHT, BITS = 'sentinel', LAMP, STONE; HEAVY_VOICE = 'slagcolossus_crush'
