"""La Madre de los Cuervos: a widow of every one of her sons. She wears round her neck the stones they threw at her, and she knows who threw each."""
import kit; CANVAS = (424, 280, 244, 254); kit.canvas(*CANVAS)
from kit import *
PLUME = ramp('070b16', '10203a', '1b3f58', '2f6c7c', '62a6a2', 'b2e2cc'); VEIL = ramp('1a0c1e', '3c1a3a', '6a3058', 'a05a80', 'd8a0b4'); HORN = ramp('17131f', '393348', '6c6478', 'aaa2a8', 'ebe4dc'); TWIG = ramp('1a1016', '3c2622', '664234', '987050', 'cda878')
GAPE = ramp('4c0a1c', 'b01c34', 'f05a50', 'ffb08a'); AMBER = ramp('4a1e0c', 'a4561a', 'eba238', 'ffe28a'); ROCK = ramp('2e2c3a', '67646e', 'a5a09c', 'dcd6c6'); LIGHT_ = ramp('6a1408', 'e0601a', 'ffc040', 'fff6c8')
PALETTE = PLUME + VEIL + HORN + TWIG + GAPE + AMBER + ROCK
#  x, y, r: where she is and how she leans (r < 0: over you). head: from her neck, and its turn. wF, wN: the wing round the nest and the wing over it: elbow, wrist (from its shoulder), the angle of
#  the first quill, of the last one, and of the feathers of the arm, and how long. lF, lN: knee, foot (from the nest) and how open the claws are
BASE = dict(x=0., y=0., r=0., head=(-15., -113., 0.), jaw=.12, eye=1., brow=0., puff=0., wF=((-22., 6.), (-44., 16.), 2.75, 1.75, 1.45, .74), wN=((24., -14.), (40., -44.), .42, 1.25, 1.62, 1.), lF=((-14., -46.), (-19., -35.), 0.), lN=((18., -46.), (15., -34.), 0.),
            veil=0., tail=0., chicks=(.7, .3, .9, .5), bob=(0., 0., 0., 0.), duck=0., flock=(), loose=(), nest=0., sit=1, hug=0, inside=())
def blade(f, x, y, a, L, w, r, v, hook=0.):                          # one feather: root, where it points, how long, how wide
    c, s = math.cos(a), math.sin(a); T = (0, .18, .5, .8, .94, 1.); Q = (.45, .9, 1., .82, .5, .08); P = []
    for sd in (1, -1): P += [(x + c * L * t - s * (w * q * sd + hook * t * t), y + s * L * t + c * (w * q * sd + hook * t * t)) for t, q in (zip(T, Q) if sd > 0 else zip(T[::-1], Q[::-1]))]
    q = box(min(z[0] for z in P) - 2, min(z[1] for z in P) - 2, max(z[0] for z in P) + 2, max(z[1] for z in P) + 2); m = poly(P)[q]
    if not m.any(): return
    dx, dy = X[q] - x, Y[q] - y; t = (dx * c + dy * s) / L; b = -dx * s + dy * c - hook * t * t; k = 1 if s * LX - c * LY < 0 else -1; so, rgb, li = f.solid[q], f.rgb[q], f.lit[q]; n = len(r)
    e = grow(m) & ~m & so; rgb[e] = r[0]; z = np.clip(np.floor(np.clip(v - .10 * k * b / w - .10 * t, 0, .999) * n + (BAYER[q] - .5) * .5), 0, n - 1).astype(int); rgb[m] = np.array(r, np.uint8)[z[m]]; so |= m; li &= ~(m | e)
    rgb[m & (np.abs(b) < .55) & (t < .86)] = r[min(n - 1, int(max(0, min(.99, v + .16)) * n))]
def scales(u, v, a, b):                                              # rows of small rounded feathers, as light to add
    r = np.floor(v / b); q = (u / a + .5 * (r % 2)) % 1 - .5; z = v / b - r - (1 - 1.9 * q * q); return np.where(np.abs(z + .02) < .15, -.24, np.where((z < -.15) & (z > -.55), .09, 0.)) * 1.
def chick(f, x, y, g, k):                                            # a ball of fluff, one eye and a throat that never shuts, always up towards her
    sd = 1 if k < 2 else -1; t = (-.98, -1.16, -1.22, -.96)[k % 4]; d = lambda a, L: (x + sd * math.cos(a) * L, y + math.sin(a) * L); g = max(.1, g)
    f.limb([(x - sd, y + 14), (x - sd, y + 7), (x, y)], (6.6, 5.6, 6.), PLUME, .10, n=14)
    for a in range(9): b = -4.5 + a * .47; blade(f, x + sd * math.cos(b) * 5.4, y + math.sin(b) * 5.4, b if sd > 0 else math.pi - b, 6 + 2.4 * (a % 2), 1.8, PLUME, .54 + .08 * (a % 2))
    f.orb(x, y, 8.4, 7.8, PLUME, .20, tex=.25, seed=k); o = .16 + .72 * g; r0 = d(t, 3.4); up, lo = (r0[0] + sd * math.cos(t - o) * 13, r0[1] + math.sin(t - o) * 13), (r0[0] + sd * math.cos(t + o) * 12, r0[1] + math.sin(t + o) * 12); mid = d(t, 9.5)
    if g > .2: f.form([d(t, 1), up, mid, lo], GAPE, 5, .10, line=GAPE[0]); f.limb([d(t, 3), d(t + .1, 7), d(t + .1, 11)], (1.7, 1.6, .7), GAPE, .4, n=10)
    for e, q in ((up, t - o), (lo, t + o)): n = (math.sin(q) * sd, -math.cos(q)); f.form([(r0[0] + n[0] * 2.1, r0[1] + n[1] * 2.1), ((r0[0] + e[0]) / 2 + n[0] * 1.2, (r0[1] + e[1]) / 2 + n[1] * 1.2), e + (1,), ((r0[0] + e[0]) / 2 - n[0] * 1., (r0[1] + e[1]) / 2 - n[1] * 1.), (r0[0] - n[0] * 1.8, r0[1] - n[1] * 1.8)], AMBER, 2, .26)
    z = (x + sd * .6, y + .8); f.flat(np.hypot(X - z[0], Y - z[1]) < 2.7, PLUME[0]); f.flat(np.hypot(X - z[0], Y - z[1]) < 1.9, ROCK[3]); f.flat(np.hypot(X - z[0] - sd * .5, Y - z[1] + .5) < 1., HORN[0])
_NEST = {}
def nest(front, sink=0.):                                            # sticks, bones, and all that shone in the graveyard. Drawn once, laid many times
    key = (front, round(sink, 2))
    if key in _NEST: return _NEST[key]
    f = Fig(); R = lambda x, y: (CX + x, min(GROUND + .8, GROUND + y * .86 * (1 - .35 * sink))); rng = np.random.default_rng(5)
    if not front:
        f.form([R(-60, -30), R(-44, -46), R(-10, -50), R(26, -49), R(52, -44), R(64, -30), R(30, -22), R(-30, -22)], TWIG, 6, -.24)
        for k in range(20): a = -58 + k * 6.4; h = -34 - 14 * math.sin(math.pi * (k + .5) / 20); f.limb([R(a - 8, h + rng.uniform(1, 7)), R(a, h + rng.uniform(-2, 2)), R(a + rng.uniform(6, 13), h - rng.uniform(2, 9))], (1.6, 1.4, .6), TWIG, -.12 + .1 * (k % 3), n=14)
    else:
        m = f.form([R(-66, -34), R(-40, -28), R(0, -25), R(40, -28), R(66, -34), R(62, -16), R(48, -2), R(20, 1), R(-20, 1), R(-48, -2), R(-62, -16)], TWIG, 9, -.22)
        for k in range(96):                                          # woven: every row the other way
            q = k % 5; x = -60 + rng.uniform(0, 120); y = (-4, -9, -14, -19, -23)[q] - 7 * (x / 62) ** 2; e = rng.uniform(9, 17); d = rng.uniform(2, 6) * (1 if q % 2 else -1); w = 1 - .055 * (4 - q) * abs(x / 62); f.limb([R((x - e) * w, y + d), R(x * w, y - 1.4), R((x + e) * w, y - d)], (1.1, 1.8, .9), TWIG, -.10 + .11 * (k % 4) + .03 * q, n=16)
        for x, y, a, L in ((-62, -30, 3.5, 13), (-60, -20, 2.9, 11), (-50, -7, 2.7, 10), (62, -32, -.5, 14), (61, -20, .1, 12), (52, -8, .3, 11), (-34, -30, -2.2, 11), (38, -30, -.9, 12), (56, -34, -1.2, 10)): z = R(x, y); f.limb([z, (z[0] + math.cos(a) * L * .6, z[1] + math.sin(a) * L * .6 - 1), (z[0] + math.cos(a) * L, z[1] + math.sin(a) * L)], (1.9, 1.4, .5), TWIG, .08, n=14); f.limb([(z[0] + math.cos(a) * L * .5, z[1] + math.sin(a) * L * .5), (z[0] + math.cos(a + .8) * L * .8, z[1] + math.sin(a + .8) * L * .8)], (1.1, .4), TWIG, .1, n=8)
        def bone(a, b): f.limb([a, ((a[0] + b[0]) / 2, (a[1] + b[1]) / 2 - .6), b], (1.9, 1.5, 1.9), HORN, .38, n=18); [f.orb(p[0] + u, p[1] + v, 1.9, 1.8, HORN, .36) for p in (a, b) for u, v in ((-1, -1.3), (1, 1.3))]
        bone(R(-14, -4), R(9, -10)); bone(R(62, -6), R(40, -2))
        x, y = R(54, -16); f.form([(x - 9, y - 2), (x - 6, y - 9), (x + 1, y - 11), (x + 8, y - 8), (x + 9, y - 1), (x + 5, y + 3), (x + 4, y + 7), (x - 4, y + 7), (x - 5, y + 3)], HORN, 6, .26, .1); [f.flat(np.hypot((X - x - e) / 2.7, (Y - y + 1) / 3) < 1, HORN[0]) for e in (-4, 3.6)]; f.flat(poly([(x - 1.4, y + 4), (x + 1.2, y + 4), (x - .1, y + 1.6)]), HORN[0]); [f.stroke([(x + e, y + 5), (x + e, y + 7.4)], HORN[1], .45) for e in (-2, 0, 2)]
        x, y = R(-52, -15); f.limb([(x, y + 13), (x, y + 3), (x - .6, y - 1)], (1.9, 1.8, 1.8), TWIG, .42, n=14); [f.limb([(x, y + 1), (x + e * 5, y - 4), (x + e * 6.4, y - 11)], (1.8, 1.7, 1.5), TWIG, .42, n=16) for e in (-1, 1)]; f.stroke([(x - 6.4, y - 9), (x - 4, y + 3), (x + 1, y + 7), (x + 4.6, y + 2), (x + 6.4, y - 9)], GAPE[2], .8); f.slab([(x - 1.6, y + 5), (x + 3.4, y + 5), (x + 2.6, y + 8.4), (x - 1, y + 8.4)], GAPE, .4)   # the sling of the last boy
        x, y = R(26, -6); [f.flat((np.abs(np.hypot(X - x + e, Y - y) - 2.5) < .8), AMBER[2]) for e in (0,)]; f.flat(np.hypot(X - x, Y - y + 3.4) < 1.3, LIGHT_[3])
    _NEST[key] = f; return f
def put(f, g):
    m = g.solid; e = grow(m) & ~m & f.solid; f.rgb[e] = TWIG[0]; f.rgb[m] = g.rgb[m]; f.solid |= m; f.lit &= ~m & ~e
def crow(f, x, y, a, b, k=1.):                                       # one of the sons: where he flies (a) and how his wings go (b)
    m = math.cos(a) < 0; c, s = math.cos(a), math.sin(a); Q = lambda u, w: (x + (u * c - w * (-s if m else s)) * k, y + (u * s + w * (abs(c) * .6 + .4)) * k)
    def w(o, g, lo):                                                 # a wing: arm, and four fingers at the end
        u, v = math.cos(g), -math.sin(g); P = lambda d, e: Q(o + u * d - v * e * .9, -1 + v * d + u * e * .9); f.form([P(0, -3.4), P(9, -4.4), P(17, -3.4), P(23, -2.6) + (1,), P(17.4, -.8) + (1,), P(21, 1.6) + (1,), P(14.6, 2.4) + (1,), P(16, 5.4) + (1,), P(9, 5), P(0, 4.4)], PLUME, 3, lo)
    up = 1.571 - .5 * b if b > 0 else -1.571 - .5 * b; w(4, up - .42, -.40); f.form([Q(10, -3), Q(4, -4), Q(-5, -2.4), Q(-15, -3.6) + (1,), Q(-16, .4) + (1,), Q(-13, 2.4) + (1,), Q(-3, 3.4), Q(6, 2.4)], PLUME, 4, -.18); f.slab([Q(9, -2.8), Q(17, .4), Q(9, 1.4)], HORN, .7); w(-1, up + .46, -.16); z = Q(8, -1); f.flat(np.hypot(X - z[0], Y - z[1]) < 1.2, LIGHT_[2])
def figure(q=None, **kw):
    p = {**BASE, **(q or {}), **kw}; f = Fig(); r = p['r']; c, s = math.cos(r), math.sin(r); px, py = 3., -40.
    B = lambda *q: (CX + px + p['x'] + (q[0] - px) * c - (q[1] - py) * s, GROUND + py + p['y'] + (q[0] - px) * s + (q[1] - py) * c) + tuple(q[2:]); U, V = (X - CX - px - p['x']) * c + (Y - GROUND - py - p['y']) * s + px, -(X - CX - px - p['x']) * s + (Y - GROUND - py - p['y']) * c + py; pf = 1 + .06 * p['puff']
    def wing(root, w, lo, sd):
        S, E, R = B(*root), B(root[0] + w[0][0], root[1] + w[0][1]), B(root[0] + w[1][0], root[1] + w[1][1]); a0, a1, a2, k = w[2] + r, w[3] + r, w[4] + r, w[5]
        L = (56, 68, 74, 72, 66, 59, 53, 48)
        for i in range(8): u = i / 7; a = a0 + (a1 - a0) * u ** .9; blade(f, R[0] + (E[0] - R[0]) * .12 * u, R[1] + (E[1] - R[1]) * .12 * u, a, L[i] * k, 4.6, PLUME, .30 + lo + .05 * (i % 2), -5 * sd)
        for i in range(7): u = i / 6; o = (R[0] + (E[0] - R[0]) * (.12 + .88 * u), R[1] + (E[1] - R[1]) * (.12 + .88 * u)); blade(f, o[0], o[1], a1 + (a2 - a1) * u, (47 - 5 * u) * k, 4.8, PLUME, .33 + lo + .05 * (i % 2), -2 * sd)
        for i in range(4): u = (i + .5) / 4; blade(f, E[0] + (S[0] - E[0]) * u, E[1] + (S[1] - E[1]) * u, a2, (40 - 8 * u) * k, 5., PLUME, .32 + lo + .05 * (i % 2))
        for row, (ln, wd, v, n) in enumerate(((27, 4.4, .47, 11), (15, 3.6, .60, 13))):          # the two rows that cover the quills
            for i in range(n):
                u = i / (n - 1); o = (R[0] + (E[0] - R[0]) * u * 1.6, R[1] + (E[1] - R[1]) * u * 1.6) if u < .625 else (E[0] + (S[0] - E[0]) * (u - .625) / .375, E[1] + (S[1] - E[1]) * (u - .625) / .375); a = a0 + (a1 - a0) * min(1, u * 3.2) if u < .31 else a1 + (a2 - a1) * min(1, (u - .31) / .4); blade(f, o[0], o[1], a, ln * k * (1 - .15 * u), wd, PLUME, v + lo + .05 * (i % 2))
        f.limb([S, E, R, (R[0] + math.cos(a0) * 9, R[1] + math.sin(a0) * 9)], (8.6, 6., 4.8, 1.6), PLUME, -.04 + lo, n=44)
        for i in range(17):                                          # small feathers on the arm itself: it is no pipe
            u = i / 16; o = (S[0] + (E[0] - S[0]) * u * 2, S[1] + (E[1] - S[1]) * u * 2) if u < .5 else (E[0] + (R[0] - E[0]) * (u - .5) * 2, E[1] + (R[1] - E[1]) * (u - .5) * 2); wd = 7 - 3.2 * u; b = (E[0] - S[0], E[1] - S[1]) if u < .5 else (R[0] - E[0], R[1] - E[1]); q = math.hypot(*b) or 1; n = (-b[1] / q * (1 if b[0] * sd < 0 else -1), b[0] / q * (1 if b[0] * sd < 0 else -1)); n = n if n[1] < 0 else (-n[0], -n[1])
            blade(f, o[0] + n[0] * wd * .7, o[1] + n[1] * wd * .7, a2 + (a1 - a2) * u + .5 * sd, 9.5 - 2 * u, 3., PLUME, .66 + lo + .06 * (i % 2) - .1 * u); f.limb([(R[0], R[1] - 1), (R[0] + (R[0] - E[0]) * .10, R[1] - 7), (R[0] - sd * 1, R[1] - 11)], (2.4, 1.7, .5), HORN, .2, n=12)
    def leg(L, lo, sd):
        K, F_ = (CX + p['x'] + L[0][0], GROUND + p['y'] + L[0][1]), (CX + p['x'] + L[1][0], GROUND + p['y'] + L[1][1]); o = L[2]; H_ = B(10 * sd + 2, -44); a = math.atan2(F_[1] - K[1], F_[0] - K[0])
        f.form([(H_[0] - 11, H_[1] - 3), (H_[0] + 9, H_[1] - 4), (K[0] + 6.4, K[1] - 1), (K[0] + 3, K[1] + 5) + (1,), (K[0], K[1] + 2), (K[0] - 3, K[1] + 5) + (1,), (K[0] - 6.4, K[1] - 1)], PLUME, 6, -.10 + lo, add=scales(X * 1. - K[0], Y * 1. - K[1], 6.6, 6.)); f.limb([K, ((K[0] + F_[0]) / 2, (K[1] + F_[1]) / 2), F_], (3.4, 3., 3.6), HORN, .04 + lo, lambda q, d: .14 * (np.sin(q * 40) > 0), n=22)
        for k, (b, l) in enumerate(((2.5, 9), (.6, 9), (1.95, 11), (1.2, 11))):       # shut it holds the rim; open it is four hooks
            b1 = b if o <= 0 else a + (k - 1.5) * .52 * (.6 + o * .7) * (1 if k else 1.2); n = (F_[0] + math.cos(b1) * l * (.7 + .5 * o), F_[1] + math.sin(b1) * l * (.55 + .65 * o)); b2 = 1.571 if o <= 0 else b1 + .9 * (1 if math.sin(b1 - a) < 0 else -1) * (1 if k != 9 else -1); t = (n[0] + math.cos(b2) * (7 + 3 * o), n[1] + math.sin(b2) * (7 + 3 * o)); f.limb([F_, ((F_[0] + n[0]) / 2, (F_[1] + n[1]) / 2 - 2 * (1 - o)), n], (3., 2.7, 2.4), HORN, .10 + lo, n=14); f.limb([n, ((n[0] + t[0]) / 2 + math.cos(b1) * 1.4, (n[1] + t[1]) / 2 + math.sin(b1) * 1.4), t], (2.3, 1.6, .4), HORN, .42 + lo, n=12)
    for q_ in p['flock']:
        crow(f, CX + q_[0], GROUND + q_[1], *q_[2:5])
    nst, sit, hug = p['nest'], p['sit'], p['hug']
    def wings(): wing((-17, -84), p['wF'], -.06, 1); wing((21, -90), p['wN'], -.02, -1)
    def tail():
        for k in range(5): a = .75 + .17 * k + .3 * p['tail'] + r; o = B(20, -46); blade(f, o[0], o[1], a, 42 - 3 * abs(k - 2), 5., PLUME, .26 + .05 * (k % 2))
    def body():
        # the body: a hen the size of a hearse
        bd = [B(-28 * pf, -82), B(-17, -97), B(6, -101), B(27 * pf, -92), B(38 * pf, -72), B(39 * pf, -50), B(28 * pf, -30), B(6, -22), B(-18, -24), B(-34 * pf, -40), B(-36 * pf, -62)]; bm = f.form(bd, PLUME, 15, .02, add=scales(U + .10 * (V + 70) * (U > 0), V + .012 * U * U, 9.6, 8.))
        for k in range(9): u = k / 8; o = B(-24 + 50 * u, -30 - 5 * math.sin(math.pi * u)); blade(f, o[0], o[1], 1.571 + r + .5 * (.5 - u), 12 + 3 * (k % 2), 3.8, PLUME, .36)
    def head():
        # neck, beard of feathers, and the stones
        hx_, hy_ = B(*p['head'][:2]); hr = p['head'][2] + r; hc, hs = math.cos(hr), math.sin(hr); K = lambda *q: (hx_ + q[0] * hc - q[1] * hs, hy_ + q[0] * hs + q[1] * hc) + tuple(q[2:]); n0, n1 = B(-3, -84), K(7, 6)
        f.limb([n0, ((n0[0] + n1[0]) / 2 + 3 * hc, (n0[1] + n1[1]) / 2), n1], (22, 17, 14), PLUME, -.04, lambda q, d: scales(U, V, 8.6, 7.), n=30)
        for row, (n, ln, y0, wd, v) in enumerate(((9, 21, .34, 24, .34), (8, 18, .56, 20, .46), (6, 14, .80, 14, .56))):
            o = (n0[0] + (n1[0] - n0[0]) * y0, n0[1] + (n1[1] - n0[1]) * y0)
            for k in range(n): u = k / (n - 1) - .5; blade(f, o[0] + u * wd * 1.45 * c + (0 if u < 0 else 0), o[1] + u * wd * 1.45 * s + abs(u) * -5, 1.571 + r - u * 1.1 + .06 * math.sin(k * 2.3), ln * (1.1 - .5 * abs(u)) * (1 + .12 * p['puff']), 2.9, PLUME, v + .06 * (k % 2))
        N = [B(-28, -85), B(-25, -70), B(-9, -60), B(9, -64), B(21, -80)]; f.stroke(N, TWIG[4], .7, n=60)
        for k, (z, w, h) in enumerate(((.08, 3.6, 3.2), (.25, 5., 4.4), (.46, 6.8, 6.), (.66, 5.2, 4.6), (.84, 4., 3.6))): o = curve(N, z); g = k * 1.7; f.form([(o[0] + math.cos(g + j * tau / 6) * w * (1 + .16 * ((j * 5 + k) % 3 - 1)), o[1] + 2 + math.sin(g + j * tau / 6) * h * (1 + .16 * ((j * 3 + k) % 3 - 1))) for j in range(6)], ROCK, 4, .16 - .05 * (k % 2), .25, k); f.stroke([(o[0] - 1.4, o[1] + .6), (o[0] + .8, o[1] + 3.4)], ROCK[0], .4)
        # comb and veil behind the head
        vl = p['veil']; lace = np.where(((X + Y).astype(int) % 7 < 1) | ((X - Y).astype(int) % 7 < 1), .13, 0.)
        f.form([K(-4, -36), K(8, -38.6), K(19, -32), K(27 + 2 * vl, -14), K(35 + 6 * vl, 8 - 2 * vl), K(44 + 12 * vl, 27 - 5 * vl), K(47 + 16 * vl, 42 - 9 * vl) + (1,), K(40 + 13 * vl, 38 - 7 * vl), K(37 + 12 * vl, 47 - 7 * vl) + (1,), K(31 + 9 * vl, 40 - 5 * vl), K(27 + 8 * vl, 48 - 5 * vl) + (1,), K(22 + 6 * vl, 38 - 3 * vl), K(17 + 4 * vl, 42 - 2 * vl) + (1,), K(13, 28), K(12, 6), K(4, -14)], VEIL, 7, -.10, add=.20 * np.sin((X - hx_) * .30 - (Y - hy_) * .17) + lace)
        cm = f.form([K(-6, -10), K(-12, -21), K(-14, -27), K(-10, -29), K(-9, -34), K(-4, -33.6), K(-1, -38), K(4, -35.6), K(9, -37.6), K(11.6, -32.6), K(17, -32), K(16.6, -27), K(20, -23), K(14, -10)], AMBER, 3, .0, add=.34 * (noise(X * .2 + 9, Y * .2, 3) - .55)); q0 = K(3, -8); f.stroke([K(-11, -23), K(-6, -29.4), K(4, -32), K(12, -28.6), K(17, -21.6)], AMBER[0], .7); f.stroke([K(-10, -20), K(-5, -26), K(4, -28.4), K(11, -25.4), K(15.4, -19)], AMBER[3], .5)
        for k in range(6): z = K(-9.6 + 4.9 * k, -26.4 - 5.2 * math.sin(math.pi * (k + .5) / 6)); f.flat(np.hypot(X - z[0], Y - z[1]) < 1.5, VEIL[0])
        for k in range(5): z = K(-6.4 + 4.8 * k, -17.6 - 4.6 * math.sin(math.pi * (k + .5) / 5)); f.form([(z[0] + (z[0] - q0[0]) * .26, z[1] + (z[1] - q0[1]) * .26), (z[0] + 1.9, z[1]), (z[0], z[1] + 2.4), (z[0] - 1.9, z[1])], VEIL, 2, -.5)
        # the head: she looks at you as at the one who broke the window
        j = p['jaw']; J = lambda *q: K(*about((-6, 4), -.62 * j)(q))
        for k in range(4): blade(f, *K(10 + k, -8 + 5 * k), hr - .35 + .3 * k, 13 - k, 3., PLUME, .42)
        if j > .05: f.form([K(-10, 0), K(-30, 1), J(-30, 5), J(-10, 9), K(-2, 5)], GAPE, 9, -.42); f.limb([J(-7, 5), J(-18, 2.4 - 2 * j), J(-28, 2.6 - 1 * j)], (3., 2.7, .7), GAPE, .22, n=14)
        f.form([J(-6, 3), J(-22, 4.6), J(-36, 5.4) + (1,), J(-31, 9.6), J(-18, 12.4), J(-5, 11)], HORN, 4, -.04)
        sk = f.form([K(-12, -9), K(-5, -15.6), K(5, -16.6), K(14, -11), K(17, 0), K(12, 10), K(2, 14), K(-8, 12), K(-13, 4)], PLUME, 9, .10, add=.7 * scales((X - hx_) * hc + (Y - hy_) * hs, -(X - hx_) * hs + (Y - hy_) * hc, 6, 5))
        f.form([K(-8, -11), K(-20, -12.4), K(-33, -8), K(-42, .6), K(-44.6, 9) + (1,), K(-38.6, 4.6), K(-28, 2.6), K(-9, 5)], HORN, 5, .12); f.stroke([K(-10, -5.6), K(-24, -7.4), K(-35, -3)], HORN[4], .55); f.stroke([K(-19, -3.4), K(-15, -4)], HORN[0], 1.); f.stroke([K(-31, -9), K(-29.4, -5), K(-31.4, -2)], HORN[0], .5)
        for k in range(3): blade(f, *K(-6, -8 + 3.4 * k), hr + 3.14 - .1 + .12 * k, 11 - 2 * k, 1.7, PLUME, .5)
        ex, ey = K(-2.4, -3.6); f.flat((np.hypot((X - ex) / 7., (Y - ey) / 6.6) < 1) & sk, GAPE[1]); f.flat((np.hypot((X - ex) / 5.8, (Y - ey) / 5.6) < 1) & sk, PLUME[0]); f.eye(ex, ey, 5., 5., LIGHT_, p['eye'], .1 + hr * .7, PLUME[0], (-1., .2), sk, 1.1)
        if p['eye'] < .2: f.form([K(-7.4, -3), K(-3, -8), K(3, -3.4), K(-2, 1.6)], PLUME, 4, .02, cut=sk); f.stroke([K(-7, -2.6), K(-2.6, .6), K(2.6, -2.8)], PLUME[0], .7)
        if p['eye'] > .3: f.flat(np.hypot(X - ex + 1.4, Y - ey - .2) < 1.6, PLUME[0])
        bw = p['brow'] * 2.6; f.form([K(-12, -5 + bw * .8), K(-7, -9.4 + bw * .5), K(2, -10.6 - bw * .3), K(11, -11 - bw * .6) + (1,), K(7, -7.6 - bw * .2), K(-2, -6.6 + bw * .3), K(-9, -3.4 + bw)], PLUME, 2, .34)
        for a, b in (((.4, -16.4), (12.4, -9.)), ((9.6, -18), (3.2, -7.4))): f.slab([K(a[0] - (b[1] - a[1]) * .17, a[1] + (b[0] - a[0]) * .17), K(b[0] - (b[1] - a[1]) * .17, b[1] + (b[0] - a[0]) * .17), K(b[0] + (b[1] - a[1]) * .17, b[1] - (b[0] - a[0]) * .17), K(a[0] + (b[1] - a[1]) * .17, a[1] - (b[0] - a[0]) * .17)], GAPE, .99, line=GAPE[1])
        f.flat(np.hypot(X - K(6.4, -12.8)[0], Y - K(6.4, -12.8)[1]) < 1.7, ROCK[3])
    def sons():
        for k, (x, y) in enumerate(((-58, -31), (-40, -38), (47, -39), (63, -31))):
            y += p['bob'][k] + 14 * p['duck'] + 8 * nst
            if p['duck'] < 1.3: chick(f, CX + x, GROUND + y, p['chicks'][k], k)
        put(f, nest(1, nst))
    def belly():                                                     # her feathers over the rim, and her toes hooked on it
        for row, (n, y0, v) in enumerate(((8, -26, .36), (7, -32, .46))):
            for k in range(n): u = k / (n - 1) - .5; blade(f, CX + p['x'] + 3 + u * 44, GROUND + y0 - 3 * math.cos(u * 3) + p['y'] * .4, 1.571 - u * .5, 11 - 4 * abs(u), 3.8, PLUME, v + .06 * (k % 2))
        for x in (-30, 34):
            for k in range(3): o = (CX + x + (k - 1) * 5.6, GROUND - 25 - 1.2 * abs(k - 1)); f.limb([(o[0] * .5 + (CX + x) * .5, o[1] - 3), (o[0], o[1] - .5), (o[0] + (k - 1) * .8, o[1] + 4)], (2.9, 2.8, 2.3), HORN, .02, lambda q, d: .12 * (np.sin(q * 26) > 0), n=14); f.limb([(o[0] + (k - 1) * .8, o[1] + 4), (o[0] + (k - 1) * 1.4 - .6, o[1] + 7.6), (o[0] + (k - 1) * .8 + .6, o[1] + 11)], (2.1, 1.6, .4), HORN, .42, n=12)
    put(f, nest(0, nst))
    if hug: tail(); body(); sons(); belly(); wings(); head()
    elif sit: wings(); tail(); body(); head(); sons(); belly()
    else: sons(); wings(); tail(); leg(p['lF'], -.12, -1); body(); leg(p['lN'], 0., 1); head()
    for x, y, z, o in p['inside']: f.flat(np.hypot((X - CX - x) / (z * 1.5), (Y - GROUND - y) / z) < 1, PLUME[0]) if o > .1 else None; f.eye(CX + x, GROUND + y, z * 1.5, z * 1.05, LIGHT_, o, .16 * (1 if x < 0 else -1), PLUME[0], k=.92) if o > .1 else None; f.flat((np.abs(X - CX - x + .6) < .8) & (np.abs(Y - GROUND - y) < z * .8 * o), PLUME[0]) if o > .3 else None
    for x, y, a, l in p['loose']: blade(f, CX + x, min(GROUND - 1, GROUND + y), a, l, 2.6, PLUME, .5, 2)
    f.p = p; return f
PECK = {7: (-1.5, .5, -.05), 8: (-3, 1.5, -.16), 9: (-3, 1.5, -.18), 10: (-3, 1.4, -.18), 11: (-3, 1.4, -.17), 12: (-1, .6, -.04), 17: (.6, -1, .10), 18: (1, -2, .20), 19: (1, -2, .20), 20: (.6, -1, .10)}   # a bird does not turn: it is already looking
def idle(i):
    t, b, l, l2, l3 = sway(i); h = PECK.get(i, (0, 0, 0)); c = lambda k: .5 + .5 * math.sin(tau * (2 * t + k * .27))
    return figure(y=-1.3 * b, puff=.9 * b, head=(-15 + h[0], -113 - .5 * l + h[1], h[2] + .02 * l), jaw={17: .4, 18: .9, 19: 1., 20: .5}.get(i, .12 + .05 * l2), eye={13: .5, 14: .08, 15: .6}.get(i, 1.), brow=.5 if 8 <= i <= 11 else 0, veil=.35 * l3, tail=.12 * l2, wF=((-22, 6 - 1.2 * l), (-44 - 1.2 * l2, 16 - 3 * l2), 2.75 + .10 * l3, 1.75 + .04 * l3, 1.45, .74), wN=((24, -14 - 1.6 * l), (40 + 1.6 * l2, -44 - 3.6 * l), .42 - .13 * l3, 1.25 - .06 * l3, 1.62, 1.),
        chicks=tuple(.25 + .75 * c(k) for k in range(4)), bob=tuple(-2.4 * c(k + .4) for k in range(4)))
UP = dict(wF=((-24., -16.), (-34., -50.), 3.9, 2.9, 2.3, .95), wN=((26., -18.), (40., -52.), -.72, .3, .9, 1.)); WIDE = dict(wF=((-30., -12.), (-58., -22.), 3.25, 2.1, 1.7, 1.), wN=((32., -12.), (60., -22.), -.1, 1.04, 1.44, 1.05)); DOWN = dict(wF=((-24., 10.), (-44., 34.), 2.5, 1.9, 1.7, .95), wN=((26., 8.), (48., 30.), .66, 1.24, 1.44, 1.)); SWEPT = dict(wF=((-16., -2.), (-34., -14.), 1.9, 1.7, 1.55, 1.15), wN=((22., -4.), (46., -20.), .86, 1.24, 1.46, 1.28))
SHUT, CRY = dict(chicks=(.1, .1, .1, .1)), dict(chicks=(1., 1., 1., 1.))
AT = steps(BASE, None, dict(y=3, r=.05, head=(-10, -108, .08), wF=((-24, -4), (-42, -20), 3.2, 2.1, 1.7, .8), wN=((26, -16), (42, -48), .1, 1., 1.4, 1.), brow=.6, tail=-.4), dict(UP, y=6, r=.12, head=(-6, -102, .14), brow=1., jaw=.05, veil=.4, puff=-.6, tail=-.8, duck=.35, **SHUT), dict(DOWN, x=2, y=-34, r=.10, sit=0, head=(-14, -114, -.1), jaw=.6, lF=((-16, -20), (-22, -6), 0), lN=((14, -20), (10, -5), 0), veil=-.6, tail=.8, duck=.5),
    dict(UP, x=-52, y=-38, r=.52, head=(-20, -110, -.44), jaw=1., eye=1.15, lF=((-34, -32), (-56, -24), .8), lN=((-20, -22), (-44, -8), .9), veil=1.6, tail=.4, duck=.3, loose=((20, -90, .6, 9), (44, -62, 2.2, 8))), dict(UP, x=-92, y=-20, r=.40, head=(-22, -106, -.50), jaw=1.2, eye=1.25, lF=((-34, -22), (-56, 8), .55), lN=((-18, -14), (-42, 14), .6), veil=2., tail=.7, loose=((-30, -84, .6, 9), (0, -52, 2.2, 8), (-150, -58, 1., 8), (-120, -90, 2.8, 9)), **CRY), dict(WIDE, x=-90, y=-16, r=.16, head=(-28, -102, -.66), jaw=.5, lF=((-32, -20), (-52, 8), .4), lN=((-14, -12), (-38, 12), .45), veil=1., loose=((-24, -66, 1.2, 9), (4, -34, 2.8, 8), (-158, -36, 1.6, 8), (-128, -70, 2.2, 9))),
    dict(DOWN, x=-56, y=-46, r=.06, head=(-16, -112, -.12), jaw=.2, brow=.4, eye=1., lF=((-18, -20), (-26, -6), .1), lN=((12, -20), (4, -5), .1), veil=-.6, tail=.2, duck=.2, loose=((-20, -42, 1.8, 9), (6, -14, 3.1, 8), (-162, -14, 2.2, 8))), dict(WIDE, x=-12, y=-26, r=-.02, head=(-15, -113, 0), lF=((-14, -20), (-20, -5), 0), lN=((16, -20), (12, -4), 0), veil=.8, duck=0., loose=((-18, -14, 2.6, 9), (-164, -2, 3., 8))), dict(BASE, y=3, wF=((-24, 0), (-46, 2), 3., 1.95, 1.6, .8), wN=((26, -12), (44, -38), .3, 1.1, 1.5, 1.), veil=.4, puff=.8))
def attack(i):
    if i == 0: return idle(0)
    f = figure(AT[i])
    if i == 3: dust(f, CX, GROUND - 6, 9, 60, .7, 3)
    if i in (5, 6): dust(f, CX - 142, GROUND + 1, 10, (18, 26)[i - 5], (1.2, .7)[i - 5], 2)
    li, lt = f.lit & f.solid, f.light.copy()
    if i in (4, 5): [sweep(f, CX - 92 + 12 * k, GROUND - 78 + 6 * k, 74 - 5 * k, 5.6 if i == 4 else 3.9, 3.5 if i == 4 else 2.4, 4., 1. if i == 4 else .75) for k in range(3)]
    q = f.solid; f.lit[q] = li[q]; f.light[q] = lt[q]                # the claws' marks go behind her
    return f
CLOAK = dict(hug=1, wF=((-28., -2.), (-30., 8.), 1.95, .98, .84, .92), wN=((26., -2.), (26., 10.), 1.2, 2.16, 2.3, .92)); HUGE = dict(wF=((-34., -14.), (-66., -30.), 3.45, 2.06, 1.66, 1.1), wN=((36., -14.), (70., -30.), -.30, 1.06, 1.46, 1.12))
CT = steps(BASE, None, dict(DOWN, y=2, head=(-13, -109, .06), jaw=0., eye=.8, puff=-.4, tail=-.3), dict(CLOAK, y=5, head=(-8, -100, .10), eye=.5, veil=-.4, duck=.3, **SHUT), dict(y=6, head=(-7, -97, .14), eye=.35, duck=.6), dict(HUGE, hug=0, y=-6, head=(-16, -118, .22), jaw=.9, eye=1.2, veil=1.3, puff=1.6, duck=0., tail=.4, chicks=(1., .9, 1., .9)), dict(y=-8, head=(-16, -120, .30), jaw=1.2, eye=1.3, veil=1.7), dict(y=-8, veil=1.5), dict(y=-7, jaw=1.1, veil=1.7), dict(y=-6, jaw=.8, veil=1.4, head=(-16, -118, .2)), dict(WIDE, y=-3, jaw=.4, eye=1., veil=.9, puff=.8, head=(-15, -115, .08)), dict(BASE, y=2, veil=.4, wF=((-23, 2), (-45, 8), 2.95, 1.9, 1.55, .78), wN=((25, -13), (42, -42), .36, 1.18, 1.56, 1.)), None)
WATCH = ((-104, -122, 3.2), (-82, -112, 4.), (-118, -100, 2.6), (-96, -92, 3.), (-62, -98, 3.4), (-74, -80, 2.4), (102, -128, 3.4), (80, -116, 4.), (122, -106, 2.8), (98, -98, 3.2), (62, -102, 3.4), (76, -84, 2.4))
def cast(i):                                                       # she opens her wings and there is no more day. What looks out of them is all hers
    if i in (0, 11): return idle(0)
    e = {4: .0, 5: .35, 6: .8, 7: 1.05, 8: .75}.get(i, 0); y = CT[i]['y'] + 6
    f = figure(CT[i], inside=tuple((x, yy + y, z, min(1.1, max(0, e * 1.5 - .07 * k))) for k, (x, yy, z) in enumerate(WATCH)) if e else ())
    if 4 <= i <= 9:                                                # the black sun behind her
        k = (.55, .85, 1., 1.04, .9, .5)[i - 4]; cx, cy = CX - 2, GROUND - 124; an = np.arctan2(Y - cy, X - cx); d = np.hypot(X - cx, Y - cy); R0 = 50 * k; fl = noise(np.cos(an) * 5 + 9, np.sin(an) * 5 + i * .7, 5); ray = 7 + 17 * fl * k; hot = np.where(d > R0, np.clip(1.1 - (d - R0) / ray, 0, 1), 0) * (.42 + .42 * k); g = ~f.solid
        f.glow(np.where(g & (Y < GROUND - 30), hot, 0), LIGHT_); dk = g & (d <= R0); f.airrgb[dk] = PLUME[0]; f.air |= dk
    return f
ROAD = [(104, -34), (92, -104), (36, -160), (-50, -140), (-124, -50), (-172, -66), (-168, -128), (-110, -172), (-40, -176)]
def flight(i, n=9):                                                # the sons, all at once and by the same road
    out = []
    for j in range(n):
        t = (i - 2.2) / 11 - .042 * j + .02 * (j % 3)
        if not 0 < t < 1: continue
        a, b = curve(ROAD, t), curve(ROAD, min(1, t + .02)); g = math.atan2(b[1] - a[1], b[0] - a[0]); k = 1.25 * min(1, t * 7, (1 - t) * 4); q = (a[0] + 15 * math.sin(j * 2.4), a[1] + 13 * math.cos(j * 1.9), g, math.sin(i * 2.3 + j * 1.7), k)
        if k > .3: out.append(q)
    return tuple(out)
HV = steps(BASE, None, dict(y=3, r=.06, head=(-10, -108, .16), brow=.7, jaw=0., wF=((-24, -4), (-42, -20), 3.2, 2.1, 1.7, .8), wN=((26, -16), (42, -48), .1, 1., 1.4, 1.)), dict(UP, y=8, r=.10, head=(-5, -99, .22), brow=1., puff=-.9, veil=.5, tail=-.8, duck=.5, **SHUT), dict(DOWN, x=4, y=-30, r=.08, sit=0, head=(-14, -116, .1), jaw=.8, lF=((-16, -20), (-20, -5), 0), lN=((14, -20), (12, -4), 0), veil=-.7, tail=.9, duck=.5), dict(UP, x=6, y=-36, r=.05, veil=.3, tail=.2, jaw=.4), dict(WIDE, x=2, y=-46, r=-.10, head=(-20, -112, -.30), jaw=.2, brow=1., veil=1.2, lF=((-12, -24), (-10, -12), 0), lN=((14, -24), (16, -12), 0)),
    dict(WIDE, x=-14, y=-46, r=-.62, head=(-22, -114, .10), veil=1.5, tail=.4, lF=((2, -26), (12, -18), 0), lN=((22, -28), (32, -20), 0)), dict(SWEPT, x=-34, y=-46, r=-1.12, head=(-18, -120, .36), jaw=.5, eye=1.2, veil=1.8, lF=((16, -30), (28, -28), 0), lN=((26, -34), (38, -32), 0)), dict(x=-52, y=-28, r=-1.42, head=(-16, -124, .46), jaw=.9, lF=((22, -34), (36, -34), 0), lN=((28, -40), (42, -42), 0)), dict(WIDE, x=-66, y=-14, r=-1.50, head=(-14, -118, .22), jaw=.6, eye=1.3, veil=2., wF=((-20, 0), (-44, 8), 2.6, 1.9, 1.6, .95), wN=((26, -2), (52, 2), .3, 1.1, 1.4, 1.1), **CRY), dict(x=-65, y=-16, r=-1.44, head=(-14, -115, .14), jaw=.3, wF=((-22, -8), (-48, -8), 3., 2.1, 1.7, .95), wN=((28, -8), (56, -8), .1, 1., 1.4, 1.1), veil=1.2), dict(x=-62, y=-22, r=-1.2, head=(-14, -112, .1), jaw=.7, veil=.6),
    dict(DOWN, x=-44, y=-44, r=-.40, head=(-16, -113, 0.), jaw=.3, veil=-.8, lF=((-14, -20), (-16, -6), 0), lN=((12, -20), (10, -5), 0), eye=1., duck=.3), dict(WIDE, x=-10, y=-26, r=-.04, head=(-15, -113, 0.), veil=.8, brow=.3, duck=0., lF=((-14, -20), (-20, -5), 0), lN=((16, -20), (12, -4), 0)), dict(BASE, y=3, wF=((-24, 0), (-46, 2), 3., 1.95, 1.6, .8), wN=((26, -12), (44, -38), .3, 1.1, 1.5, 1.), veil=.4, puff=.8))
def heavy(i):                                                      # the whole family
    if i == 0: return idle(0)
    L = tuple((-150 + 20 * k - 7 * (i - 9) * (1 if k < 4 else -1.2), -34 - 17 * ((k * 5) % 7) * .8 + (i - 9) * 9, k * 1.3 + i * .5, 9 - (k % 3)) for k in range(8)) if 9 <= i <= 13 else ()
    f = figure(HV[i], flock=flight(i), loose=L)
    if i == 3: dust(f, CX, GROUND - 6, 9, 60, .8, 3)
    if i in (7, 8): 
        for k in range(5): a, b = (CX + (96, 74)[i - 7] - 15 * k, GROUND - (176, 142)[i - 7] - 7 * (k % 3)), (CX + (-6, -34)[i - 7] - 13 * k, GROUND - (112, 88)[i - 7] + 15 * k); t_, _, u, _ = tube([a, ((a[0] + b[0]) / 2 - 4, (a[1] + b[1]) / 2 - 5), b], (.4, 1.1, 1.5), 60); f.glow(np.where(t_ & ~f.solid, .2 + .7 * u, 0), STEELARC)
    if i == 9: 
        cx, cy = CX - 164, GROUND - 6; hot = np.zeros((H, W))
        for k in range(11): a = -3.05 + k * .29; L = (62, 34, 48, 28)[k % 4]; hot = np.maximum(hot, np.where(poly([(cx - math.sin(a) * 6, cy + math.cos(a) * 6), (cx + math.cos(a) * L, cy + math.sin(a) * L), (cx + math.sin(a) * 6, cy - math.cos(a) * 6)]), 1.15 - np.hypot(X - cx, Y - cy) / (L * 1.25), 0))
        f.glow(np.where(f.solid, 0, hot), LIGHT_)
    if 9 <= i <= 12: dust(f, CX - 158, GROUND + 1, 13, (24, 36, 42, 46)[i - 9], (1.5, 1.2, .8, .4)[i - 9], 2)
    return f
HT = steps(BASE, dict(x=7, r=.26, y=-2, head=(-6, -108, .42), jaw=1.2, eye=.25, brow=-.6, veil=-1., puff=1.5, duck=.7, tail=.6, wF=((-26, -14), (-46, -34), 3.5, 2.5, 2., .85), wN=((26, -8), (50, -20), .1, .9, 1.3, 1.), loose=((-40, -110, .6, 9), (-54, -84, 2.4, 8), (30, -120, 1.4, 9)), **SHUT), dict(x=12, r=.36, head=(0, -106, .54), eye=.12, veil=-1.4, duck=1., loose=((-54, -118, 1.1, 9), (-70, -80, 2.8, 8), (44, -132, 2., 9))), dict(x=7, r=.16, y=2, head=(-10, -108, .1), jaw=.5, eye=.7, brow=.3, veil=.2, duck=.8, wF=((-24, 2), (-44, 4), 3., 2., 1.6, .8), wN=((26, -8), (46, -28), .3, 1.1, 1.5, 1.), loose=((-62, -92, 1.7, 9), (-78, -56, 3.1, 8), (52, -104, 2.6, 9))), dict(x=3, r=.04, y=4, head=(-15, -106, -.1), brow=1., jaw=.2, eye=1., veil=.8, duck=.4, loose=((-66, -58, 2.2, 9), (-82, -26, 2.6, 8), (56, -70, 3., 9))), dict(x=0, r=0, y=2, head=(-17, -110, -.12), jaw=.5, eye=1.1, wF=BASE['wF'], wN=BASE['wN'], veil=.6, duck=.1, loose=((-68, -24, 2.6, 9), (-84, -3, 3.1, 8), (58, -34, 2.6, 9))), dict(y=0, head=(-16, -112, -.05), brow=.5, jaw=.2, veil=.2, duck=0, chicks=(.4, .4, .4, .4), loose=((-70, -3, 3., 9), (58, -8, 2.9, 9))), None)
def hurt(i): return idle(0) if i == 6 else figure(HT[i])
EMBRACE = dict(hug=1, wF=((-26., 16.), (-44., 44.), 2.2, 1.5, 1.3, .62), wN=((26., 14.), (46., 46.), .94, 1.64, 1.84, .62))
DT = steps(BASE, dict(HT[0]), dict(HT[1]), dict(UP, x=6, y=-4, r=.14, head=(-10, -116, .5), jaw=1.3, eye=1.2, brow=-1., veil=.8, duck=.6, puff=1., loose=((-46, -120, .8, 9), (40, -130, 2.2, 9))), dict(WIDE, x=2, y=0, r=.02, head=(-14, -112, .2), jaw=.8, eye=.8, veil=1.2, loose=((-58, -100, 1.3, 9), (54, -110, 2.7, 9))), dict(x=-2, y=4, r=-.06, head=(-18, -104, -.1), jaw=.4, eye=.6, wF=((-26, 6), (-50, 12), 2.8, 1.9, 1.6, .85), wN=((28, 4), (52, 6), .4, 1.2, 1.5, .9), veil=.5, loose=((-64, -72, 1.8, 9), (62, -80, 3., 9)), chicks=(.3, .1, .2, .1), duck=.3), dict(EMBRACE, x=0, y=6, r=-.04, head=(-20, -96, -.22), jaw=.1, eye=.5, veil=.1, puff=0., loose=((-70, -40, 2.4, 9), (66, -48, 2.7, 9))), dict(y=9, head=(-24, -86, -.42), eye=.36, loose=((-74, -10, 2.8, 9), (70, -18, 3.1, 9))), dict(y=12, head=(-27, -76, -.56), eye=.22, puff=.4, brow=-.4, loose=((-74, -2, 3., 9), (70, -2, 3., 9))), dict(y=14, head=(-28, -70, -.62), eye=.1, puff=-.2), dict(y=15, head=(-28, -68, -.64), eye=0.), dict(y=15.5, puff=-.5), dict(y=16))
def death(i):                                                      # the last thing she does is what she always did
    k = i - 8; F_ = tuple((x + dx * k * k * .5, y - 13 * k - k * k, a, math.sin(i * 2.2 + j * 2), min(1.3, .7 + .2 * k)) for j, (x, y, a, dx) in enumerate(((-34, -60, -2.2, -2.2), (40, -60, -.9, 2.4), (-6, -84, -1.9, -.8), (22, -74, -1.2, 1.2)))) if k >= 0 else ()
    f = figure(DT[min(i, len(DT) - 1)], flock=tuple(q for q in F_ if q[1] > -196 and abs(q[0]) < 150))
    f.gone = {11: .10, 12: .27, 13: .47, 14: .68, 15: .90, 16: 9}.get(i, 0); return f
CLIPS = dict(idle=(idle, 24), attack=(attack, 10), cast=(cast, 12), heavy=(heavy, 15), hurt=(hurt, 7), death=(death, 17)); STRIKES = dict(attack=[5], heavy=[9]); VOICE, HEAVY_VOICE, LIGHT, BITS = 'crow', 'crow_gouge', LIGHT_, PLUME
