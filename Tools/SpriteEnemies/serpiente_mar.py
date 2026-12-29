"""Serpiente de Aljibe: she has been hugging the same column for two hundred years. The column has not been able to say no."""
import kit; CANVAS = (356, 224, 212, 200); kit.canvas(*CANVAS)
from kit import *
SEA = ramp('070918', '101a44', '1c3080', '3054b8', '5c8ae4', 'b8d8ff'); BAND = ramp('3c3048', '86685c', 'cda878', 'f2e0a8', 'fffce0'); FRILL = ramp('3c0822', '8c1634', 'd63c36', 'ff8444', 'ffd078'); STONE = ramp('1e1a2a', '484252', '7a7078', 'aca094', 'dcd2b8'); WATER = ramp('0a1c34', '134460', '27828e', '84dcc8'); MOSS = ramp('12302a', '2c6638', '6ca03c'); EYE = ramp('5c2400', 'e07c10', 'ffd438', 'fffcd8'); MAW = ramp('22061a', '6a1430', 'b83a4c')
PALETTE = SEA + BAND + FRILL + STONE + WATER + MOSS + MAW
CO, AR = 14., 22.                                                  # where the column stands, and how far from its middle her body turns
#  turns: how many times she goes round it; pitch: from one turn to the next; tight: how hard she squeezes; slide: how far her metres have run; neck: from the last turn to the nape; head: turn of the head; frill: how open; sink: how much of her is under the water; tail, tw: the end of her, out of the water, and how it lies; crack: how the column takes it; cap: where the top of the column is
NECK = ((-11., -101.), (-23., -116.), (-42., -115.), (-50., -97.))
TAIL = ((38., 4.), (46., -20.), (60., -25.), (70., -8.), (78., 6.)); TIP = ((86., 5.), (89., -11.), (99., -20.), (95., -34.))
BASE = dict(turns=3., pitch=26., tight=0., slide=0., neck=NECK, head=-.22, jaw=.18, eyes=.8, brow=.6, frill=.70, sink=0., hump=TAIL, tip=TIP, crack=.3, cap=(0., 0., 0.), whip=None, loose=False, tongue_=0., flick=0., limp=0., wet=0., colx=0., bits=())
def figure(**kw):
    p = dict(BASE); p.update(kw); f = Fig(); O = lambda q: (CX + q[0], GROUND + q[1]) + tuple(q[2:]); wl = GROUND - 3.; dry = Y < wl + 2.2 * np.sqrt(np.clip(1 - ((X - CX - 14) / 96) ** 2, 0, 1)); cs, ti = CO + p['colx'], p['tight']
    # the cistern: a sheet of black water with its shine
    m, v, _, _ = ball(CX + 14, GROUND - 1.6, 100, 7.4); m &= Y < GROUND + 3.4; f.ink(m, WATER, .34 - .05 * (Y - GROUND) + .20 * (noise(X * .07, Y * .7, 4) - .5), .5)
    def ripple(x, w, k=1., c=3): e = np.abs(np.hypot((X - CX - x) / w, (Y - GROUND + 1.4) / (w * .15 + 1)) - 1); f.flat(m_w & (e < .07 + .5 / w) & (noise(X * .16 + x, Y * .5, 6) > .40 - .1 * k), WATER[c])
    m_w = m.copy(); seen = np.full((H, W), -999.)
    def flesh(pts, wid, s0, lo=0., cut=None, k=.40, own=0., end=False):               # a stretch of her: the bands follow the metres, not the picture
        pts = [O(q) for q in pts]; n = max(14, int(sum(math.hypot(b[0] - a[0], b[1] - a[1]) for a, b in zip(pts, pts[1:])) / 1.5)); m, v, q, d = tube(pts, wid, n); C = curve(pts, np.linspace(0, 1, n)); S = np.concatenate([[0], np.cumsum(np.hypot(*np.diff(C, axis=0).T))]); s = np.interp(q, np.linspace(0, 1, n), S) + s0
        m &= (dry if cut is None else cut) 
        if not end: m &= (q > 0) & (q < 1)
        w = (s + p['slide']) / 21. + .05 * d; b = (w % 1); lit = v + lo - .10 * p['limp']; e = grow(m) & ~m & f.solid & (np.abs(seen - s - own) > 16); f.rgb[e] = SEA[0]; f.lit &= ~e; seen[m] = s[m] + own; f.ink(m, SEA, lit * .88 + .12 * ((np.floor(X + .6 * Y) + np.floor(Y * 1. - .6 * X)) % 5 == 0) * (d < .8) - .05); g = m & (b < k); f.ink(g, BAND, lit * .98 + .06, .5); o = m & ~g; f.flat(g & (np.roll(o, 1, 1) | np.roll(o, -1, 1) | np.roll(o, 1, 0) | np.roll(o, -1, 0)), SEA[0]); return S[-1], m
    # the path: up from the water, round and round, and out over the left side
    A = AR - 2.2 * ti; n = 26 * p['turns']; hx3 = []
    for i in range(int(n) + 1):
        th = i / 26. * tau; y = -9 - p['pitch'] * th / tau + 6.4 * math.sin(th) + p['sink'] + 1.2 * ti * math.cos(th); hx3.append((cs - A * math.cos(th), y, math.sin(th)))
    runs = []; s = 0.; R = lambda i: 8.8 + 1.7 * math.sin(math.pi * min(1, i / max(1, n))) + .7 * ti
    Sx = [0.]
    for q, u in zip(hx3, hx3[1:]): Sx.append(Sx[-1] + math.hypot(u[0] - q[0], u[1] - q[1]))
    for a in range(0, int(n), 13):
        i0, i1 = max(0, a - 2), min(int(n), a + 15)
        if i1 - i0 > 2: runs.append((a % 26 >= 13, [q[:2] for q in hx3[i0:i1 + 1]], (R(i0), R((i0 + i1) / 2), R(i1)), Sx[i0]))
    # the hump of metres that did not fit, and the tip of the tail
    hs = 40
    if p['hump']: _, m = flesh([(x, y + p['sink'] * .9) for x, y in p['hump']], (6.6, 7.6, 7.8, 7., 6.4), hs, -.06, own=1000)
    if p['tip']:
        T = [(x, y + p['sink'] * .9) for x, y in p['tip']]; e, e0 = O(T[-1]), O(tuple(curve(T, .8))); a = math.atan2(e[1] - e0[1], e[0] - e0[0]); fan(f, e, a, 11, dry); flesh(T, (5.6, 4.8, 3.6, 2.2), hs + 70, -.02, own=2000)
    for back, P, w, s0 in runs:
        if back: flesh(P, w, s0, -.13, end=s0 == runs[-1][3])
    neck_s = Sx[-1]; last = hx3[int(n)][:2]
    # the column that she holds
    if p['colx'] > -900: column(f, O, cs, p, hx3, A, dry)
    for back, P, w, s0 in runs:
        if not back: flesh(P, w, s0, .03)
    for x, w in ((cs, 26), (p['hump'][2][0] if p['hump'] else 60, 25)): ripple(x, w)
    ripple(CO, 44, .4, 2); ripple(-46, 20, .3, 2); ripple(82, 14, .3, 2)
    # neck, frill and head
    N = [last] + [(x, y + p['sink']) for x, y in p['neck']]; h = O(N[-1]); face = p['head']
    c, s_ = math.cos(face), math.sin(face); K = lambda *L: [(h[0] + (q[0] * c - q[1] * s_) * 1.3, h[1] + (q[0] * s_ + q[1] * c) * 1.3) + tuple(q[2:]) for q in L]
    flesh(N, (R(n), 9., 9.6, 9.6, 9.4), neck_s, .03, end=True)
    ruff(f, K, p, dry); skull(f, K, p, dry, face)
    if p['loose']: capital(f, O, cs, p, dry | (Y < GROUND + 1))
    if p['whip']: W_ = p['whip']; e, e0 = O(W_[-1]), O(tuple(curve(W_, .93))); fan(f, e, math.atan2(e[1] - e0[1], e[0] - e0[0]), 15, dry); flesh(W_, (8., 8.6, 8.4, 7.2, 5.8, 3.8), 30, .06, own=3000)
    for x, y, z in p['bits']: f.orb(CX + x, min(GROUND - z * .6, GROUND + y), z, z * .8, STONE, .08, tex=.3, seed=int(x))
    f.mouth = K((-18, 6))[0]; f.p = p; return f
def fan(f, e, a, r, dry):                                          # the oar at the end of the tail
    q = lambda u, v: (e[0] + r * (u * math.cos(a) - v * math.sin(a)), e[1] + r * (u * math.sin(a) + v * math.cos(a))); m = f.form([q(-.5, 0), q(-.1, -.55), q(.7, -.85) + (1,), q(.75, -.3), q(1.25, -.05) + (1,), q(.75, .3), q(.7, .8) + (1,), q(-.1, .5)], FRILL, 3, .04, cut=dry)
    for v in (-.6, 0, .6): f.stroke([q(-.2, v * .3), q(.8 + .2 * (v == 0), v)], FRILL[0], .5, m)
def column(f, O, cs, p, hx3, A, dry):
    ti, cr = p['tight'], p['crack']; pinch = lambda y: 1.2 + 2.4 * ti if any(abs(y - q[1] + p['sink']) < 5 and abs(q[2]) > .97 for q in hx3) else 0
    ys = [2, -8, -20, -32, -44, -56, -68, -80, -88]; W_ = lambda y: 13.4 - .018 * -y - pinch(y); m = f.form([O((cs - W_(y), y)) for y in ys] + [O((cs + W_(y), y)) for y in ys[::-1]], STONE, 6, -.02, cut=dry)
    u = (X - CX - cs) / 13.4; f.ink(m, STONE, .56 - .36 * u + .12 * np.cos(u * 15) + .20 * (noise(X * .22, Y * .22, 12) - .5) + .10 * (noise(X * .5, Y * .5, 3) - .5), .5)
    f.flat(m & (np.abs(((Y - GROUND + 200.) % 29.) - 14) < .55), STONE[0])                                      # its drums
    g = m & (Y > GROUND - 11 - 3 * noise(X * .3, X * 0, 8)); f.ink(g, MOSS, .30 + .5 * noise(X * .5, Y * .5, 9) - .2 * u, .4)          # what the water left on it
    if cr > .05:
        for x0, y0, L in ((-4, -88, ((2, 9), (-3, 17), (3, 27), (0, 36))), (7, -62, ((-3, 8), (2, 15), (-4, 25))), (-6, -44, ((4, 8), (0, 16), (6, 25)))): f.stroke([O((cs + x0, y0))] + [O((cs + x0 + a, y0 + b * min(1, .4 + cr))) for a, b in L], STONE[0], .5 + .75 * cr, m)
    if not p['loose']: capital(f, O, cs, p, dry)
def capital(f, O, cs, p, dry):
    x, y, r = p['cap']; T = about((cs, -90), r, (x, y)); Q = lambda *L: [O(T((cs + q[0], q[1])) + tuple(q[2:])) for q in L]
    n = f.form(Q((-12, -84), (-13, -90), (-19, -96), (-22, -101), (22, -101), (19, -96), (13, -90), (12, -84)), STONE, 5, .02, .2, cut=dry)     # its top: two scrolls and a slab with a bite out of it
    for k in (-1, 1): q = Q((17 * k, -95))[0]; f.orb(q[0], q[1], 5.6, 5.4, STONE, .06); f.stroke([(q[0] + 3 * math.cos(g), q[1] + 3 * math.sin(g)) for g in np.linspace(.4, 5.6, 9)], STONE[0], .55); f.flat(np.hypot(X - q[0], Y - q[1]) < 1, STONE[0])
    f.form(Q((-24, -100, 1), (-24, -107, 1), (-6, -107.6), (0, -104.6), (5, -106), (9, -107, 1), (24, -107, 1), (24, -100, 1)), STONE, 3, .10, .25, cut=dry); f.stroke(Q((-23, -100.4), (23, -100.4)), STONE[0], .7); f.stroke(Q((-9, -88), (9, -88)), STONE[1], .7)
    for x, z in ((14, 3.), (19, 2.4), (9.6, 2.)): q = Q((x, -107.4))[0]; f.orb(q[0], q[1], z, z * .7, MOSS, .1)
def ruff(f, K, p, dry):                                            # her frill: a wheel of spines with skin between them, that opens behind the head
    o = p['frill']; n = 9; bx, by = 9., -1.; an = [(-1.95 + 3.75 * k / (n - 1)) * (.42 + .58 * o) + .10 for k in range(n)]; L = [(21, 27, 31, 32, 31, 28, 25, 21, 16)[k] * (.62 + .38 * o) for k in range(n)]; P = []
    for k in range(n):
        P.append((bx + math.cos(an[k]) * L[k], by + math.sin(an[k]) * L[k], 1))
        if k < n - 1: a = (an[k] + an[k + 1]) / 2; q = (L[k] + L[k + 1]) / 2 * .80; P.append((bx + math.cos(a) * q, by + math.sin(a) * q))
    m = f.form(K(*P, (2, 8), (-2, -4)), FRILL, 4, -.04, .10, cut=dry); z = K((bx, by))[0]; q = np.hypot(X - z[0], Y - z[1]) / 1.3; f.ink(m, FRILL, .30 + .019 * q + .16 * (relief(m, 4) - .5) + .10 * (noise(X * .3, Y * .3, 5) - .5), .5)
    f.flat(m & (np.abs(q - 20 * (.62 + .38 * o)) < .8) & (noise(X * .3, Y * .3, 7) > .3), FRILL[1])
    for a, r in zip(an, L): f.stroke(K((bx, by), (bx + math.cos(a) * r, by + math.sin(a) * r)), FRILL[0], .85, m); f.stroke([(x - .8, y - .8) for x, y in K((bx, by), (bx + math.cos(a) * r * .96, by + math.sin(a) * r * .96))], FRILL[4], .45, m)
def skull(f, K, p, dry, r):
    j = p['jaw']; J = about((8, 5), -.60 * j); KJ = lambda *L: K(*[J(q) for q in L]); k = -.10 * p['limp']
    if j > .1: f.form(K((9, 2), (-20, 2.5)) + KJ((-21, 5), (-6, 9), (9, 8)), MAW, 4, .02, cut=dry)
    tg = p['tongue_']
    if tg > .05: a = KJ((-10, 5))[0]; b = KJ((-20 - 9 * tg, 6 + 2 * p['flick']))[0]; m_ = K((-16 - 6 * tg, 5 + 3 * p['flick']))[0]; f.stroke([a, m_, b], MAW[2], 1.1, dry); [f.stroke([b, (b[0] + u[0], b[1] + u[1])], MAW[2], .75, dry) for u in ((-6, -4 - 2 * p['flick']), (-6.4, 3 - 2 * p['flick']))]
    f.form(KJ((11, 1), (11, 8), (4, 12.4), (-8, 12), (-18, 9.6), (-24, 6.4), (-23, 4), (-10, 6), (2, 5)), BAND, 5, .0 + k, cut=dry); f.stroke(KJ((-19, 8.4), (-8, 10), (4, 9.6)), BAND[1], .6, dry & f.solid)
    if j > .1: f.teeth(KJ((-2, 6))[0], KJ((-22, 4.6))[0], 6, 3.4 * (1 if True else 0), BAND, .95, .6)
    h = f.form(K((13, -3), (9, -10.6), (0, -13.6), (-8, -12), (-15, -8), (-24, -6.6), (-28.6, -3), (-28, 1.6), (-22, 3.6), (-12, 3), (-2, 5.4), (7, 7.6), (13, 4)), SEA, 8, .10 + k, .10, cut=dry)
    q = ring(K((-29, 0), (-22, .2), (-11, -.4), (-2, 1), (8, 2.4), (14, 1), (12, 9), (-2, 6.4), (-12, 4), (-22, 5), (-30, 4))) & h; f.ink(q, BAND, .62 + k + .2 * relief(h, 6), .5); f.stroke(K((-28.4, .4), (-21, .2), (-11, -.4), (-2, 1), (8, 2.4), (13, 1.4)), SEA[0], .55, h)        # her pale lip
    f.stroke(K((6, -11), (1, -7), (3, -2)), BAND[2], 1.6, h); f.stroke(K((-18, -7), (-15, -4), (-16, -1)), BAND[2], 1.2, h)          # the last of her bands
    if j > .1:
        for x, l in ((-24.5, 8.6), (-19, 4), (-13, 3.4), (-7, 6.4), (-1.6, 3)): f.form(K((x - 1.7, 3.4), (x + 2, 3.6), (x + 1.2, 3.4 + l * .6), (x + .2 - .8, 3.6 + l, 1)), BAND, 2, .25, cut=dry)
    else: f.stroke(K((-27, 3.4), (-20, 4.4), (-11, 4), (-1, 6.6), (6, 8)), SEA[0], .8, dry & f.solid); [f.slab(K((x - 1.3, 3.4), (x + 1.4, 3.6), (x - .2, 7.6)), BAND, .9) if dry.any() else None for x in (-22, -9)]
    q = K((-25.4, -3.4))[0]; f.flat((np.hypot(X - q[0], Y - q[1]) < 1.) & h, SEA[0])
    # an eye that is not in a hurry
    q = K((-6.4, -5.6))[0]; f.flat((np.hypot((X - q[0]) / 6., (Y - q[1]) / 4.8) < 1) & h, SEA[0]); o = p['eyes']
    if o > .05: f.eye(q[0], q[1], 4.6, 3.7, EYE, o, -.22 + r * .6, SEA[0], look=(-.8, .4), cut=h); f.flat((np.abs(X - q[0] + .8) < .75) & (np.abs(Y - q[1]) < 2.7 * min(1, o)) & h, SEA[0])
    else: f.stroke(K((-11, -5), (-7, -3.6), (-2, -5.4)), BAND[2], .8, h)
    b = 2.4 * p['brow']; f.form(K((3, -12.6), (12, -15.4, 1), (6, -9 + b * .1), (-3, -9.2 + b * .3), (-13.6, -5.6 + b), (-15, -7.4 + b * .7), (-7, -12)), SEA, 3, .26 + k, cut=dry)
def splash(f, x, k, n=7, r=None):                                  # drops, and the ring they leave
    for j in range(n): a = math.pi * (j + .5) / n; d = (10 + 5 * (j % 3)) * (.6 + k); q = (CX + x + math.cos(a) * d * 1.5, GROUND - 4 - math.sin(a) * d * (1.5 - .5 * k) - 4 * (j % 2)); f.glow(np.clip(1.2 - np.hypot(X - q[0], (Y - q[1]) * .8) / (2.4 - .8 * k), 0, 1) * (~f.solid), r or SPRAY)
SPRAY = ramp('1c5a72', '3aa8a8', '9cf0dc', 'f4fffa')
def idle(i):
    t, b, l, l2, l3 = sway(i); sq = .5 + .5 * math.sin(tau * (t - .10)); fl = {17: (.5, 0), 18: (1., 1.), 19: (1., -1.), 20: (1., 1.), 21: (.4, 0)}.get(i, (0., 0.)); k = (i - 7) / 6 if 7 <= i <= 12 else -1          # every time she squeezes, the column loses another crumb
    N = [(x + a * l2 + c * l3, y - 1.4 * b * e + g * l3) for (x, y), a, c, e, g in zip(NECK, (.2, 1., 1.4, 1.), (0, .4, 1.2, 2.6), (1, 1.2, 1., .6), (0, .2, 1., 1.6))]
    return figure(neck=N, tight=.9 * sq, slide=3.5 * l, head=-.22 + .06 * l3, frill=.70 + .14 * l2, jaw=.18 + .06 * b, eyes={4: .45, 5: .08, 6: .5}.get(i, .8), crack=.3 + .5 * sq, tongue_=fl[0], flick=fl[1],
        hump=tuple((x + .8 * l2 * j, y - 1.8 * l * (j == 2) - 1. * l * (j in (1, 3))) for j, (x, y) in enumerate(TAIL)), tip=tuple((x + 1.2 * l3 * j, y + .5 * l2 * j) for j, (x, y) in enumerate(TIP)), bits=((38 + 3 * k, -88 + 92 * k * k, 1.9), (-1 - 2 * k, -84 + 90 * k * k * 1.05, 1.4)) if k >= 0 else ())
AT = steps(BASE, None, dict(neck=((-10, -103), (-17, -124), (-32, -128), (-40, -113)), head=-.15, frill=.45, jaw=.12, tight=.6, brow=.9, slide=-3), dict(neck=((-9, -104), (-7, -127), (-19, -137), (-30, -125)), head=-.10, frill=.2, jaw=.1, tight=1., brow=1.1, slide=-7, tip=((86, 5), (90, -14), (102, -24), (103, -38))), dict(neck=((-8, -104), (3, -126), (-3, -142), (-18, -134)), head=-.28, frill=.9, jaw=.55, tight=1.3, brow=1.2, eyes=1., slide=-9),
    dict(neck=((-18, -106), (-40, -112), (-64, -102), (-84, -82)), head=-.52, frill=1.15, jaw=1.15, tight=.6, slide=6, tip=((86, 5), (87, -8), (92, -20), (86, -31))), dict(neck=((-16, -98), (-42, -94), (-72, -74), (-96, -46)), head=-.42, frill=1., jaw=.55, tight=.2, slide=16, eyes=1.1, crack=.7), dict(neck=((-16, -97), (-42, -92), (-70, -72), (-92, -44)), jaw=.08, frill=.8, eyes=.7, slide=15), dict(neck=((-14, -101), (-34, -108), (-58, -98), (-74, -76)), head=-.34, jaw=.1, frill=.6, slide=9, brow=.8), dict(neck=((-12, -102), (-27, -117), (-48, -114), (-59, -95)), head=-.24, slide=4, tight=.2, tip=TIP), dict(neck=((-11, -101), (-24, -117), (-43, -116), (-52, -98)), slide=1, brow=.6, eyes=.8, jaw=.16, crack=.4))
def attack(i):
    f = idle(0) if i == 0 else figure(**AT[i])
    if i == 4: [f.glow(tube([(CX - 26 - 6 * k, GROUND - 128 + 9 * k), (CX - 56 - 6 * k, GROUND - 124 + 9 * k), (CX - 84 - 6 * k, GROUND - 106 + 9 * k)], (.3, 1.5, .4), 30)[0] * .7 * (~f.solid), STEELARC) for k in range(3)]
    if i == 5: x, y = f.mouth; f.glow(blast(x - 12, y - 1, 17, 1.05, 3) * (~f.solid), EYE); sparks(f, [(x - 12 + math.cos(k * .9) * (20 + 6 * (k % 3)), y + math.sin(k * .9) * (17 + 4 * (k % 2)), 1.2) for k in range(8)], EYE)
    if i == 6: x, y = f.mouth; sparks(f, [(x - 12 + math.cos(k * .9) * (28 + 7 * (k % 3)), y + 4 + math.sin(k * .9) * 24, .8) for k in range(8)], EYE)
    return f
LOW = ((-13., -94.), (-31., -101.), (-49., -90.), (-54., -70.)); NO = dict(hump=None, tip=None)
HV = steps(BASE, None, dict(neck=((-11, -101), (-22, -116), (-40, -114), (-47, -96)), tight=1.2, crack=.8, brow=.9, head=-.16, frill=.45, slide=4, tip=((86, 5), (88, -6), (93, -12), (92, -20))), dict(neck=((-12, -98), (-26, -109), (-45, -102), (-51, -82)), tight=1.8, crack=1.4, frill=.3, head=-.06, brow=1.1, slide=9, tip=None, hump=((38, 4), (45, -12), (58, -16), (69, -4), (76, 6)), bits=((36, -70, 2.), (-3, -60, 1.6))), dict(NO, neck=LOW, tight=2.3, crack=2., cap=(1, -4, .08), head=.02, eyes=1., slide=12, bits=((42, -40, 2.4), (-8, -34, 2.), (36, -96, 1.6))),
    dict(tight=1.4, crack=1.6, whip=((58, 6), (74, -36), (74, -82), (48, -106), (12, -98), (-6, -92)), loose=True, cap=(2, -7, -.06), frill=.6, bits=((46, -10, 2.4), (-12, -8, 2.), (38, -66, 1.6))), dict(tight=.6, whip=((58, 6), (82, -36), (92, -84), (74, -122), (38, -130), (14, -124)), cap=(18, -38, .14), brow=1.2, bits=((44, -40, 1.8),)), dict(whip=((58, 6), (90, -26), (116, -66), (112, -112), (84, -128), (58, -122)), cap=(64, -36, .5), head=-.04, frill=.9, jaw=.5, neck=((-13, -93), (-32, -98), (-50, -85), (-54, -65)), bits=()),
    dict(whip=((58, 6), (90, -46), (78, -118), (26, -156), (-28, -154), (-52, -140)), cap=(-68, -52, -.7), jaw=.8, neck=((-13, -90), (-31, -92), (-47, -78), (-50, -58)), tight=.3), dict(whip=((58, 6), (84, -52), (52, -128), (-22, -148), (-88, -110), (-120, -48)), cap=(-140, 66, -1.5), jaw=1.1, frill=1.1, neck=((-14, -88), (-31, -88), (-46, -73), (-48, -54)), head=.05, bits=((-150, -44, 2.6), (-104, -56, 2.2), (-164, -22, 2.), (-90, -30, 1.8))), dict(cap=(-139, 68, -1.6), whip=((58, 6), (84, -50), (54, -124), (-20, -144), (-86, -108), (-119, -46)), jaw=.7, bits=((-162, -50, 2.4), (-94, -66, 2.2), (-178, -10, 2.), (-78, -14, 1.8))),
    dict(whip=((58, 6), (88, -44), (76, -114), (24, -148), (-26, -146), (-50, -130)), cap=(-66, -42, -.5), jaw=.15, frill=.7, eyes=.8, neck=LOW, head=0., bits=()), dict(whip=((58, 6), (80, -36), (84, -84), (62, -116), (30, -116), (6, -106)), cap=(6, -18, .10), brow=.8, crack=1.), dict(whip=((58, 6), (76, -28), (80, -64), (70, -90), (52, -98), (38, -96)), loose=False, cap=(1, -2, .05), neck=((-12, -99), (-26, -113), (-44, -109), (-51, -90)), head=-.12, crack=.7), dict(whip=None, cap=(0, 0, .02), neck=((-11, -101), (-24, -116), (-42, -114), (-50, -96)), head=-.2, frill=.68, tight=.3, crack=.5, slide=2, brow=.6, hump=((38, 5), (46, -14), (60, -18), (70, -5), (78, 7)), tip=((86, 6), (88, -5), (94, -12), (92, -22))))
def heavy(i):
    f = idle(0) if i == 0 else figure(**HV[i])
    if i == 3: dust(f, CX + CO, GROUND - 84, 7, 22, .9, 3, STONE[1:])
    if i == 4: splash(f, 58, .3)
    if i == 7: sweep(f, CX - 4, GROUND - 74, 104, 5.6, 4.0, 22, .9)
    if i == 8: sweep(f, CX - 10, GROUND - 66, 124, 4.5, 3.25, 16, .8); f.glow(blast(CX - 128, GROUND - 16, 30, 1.1, 5, .8) * (~f.solid), EYE); dust(f, CX - 126, GROUND - 1, 12, 46, 1.4, 5, STONE[1:]); splash(f, -70, .8, 9)
    if i == 9: dust(f, CX - 126, GROUND - 2, 12, 56, 1.1, 5, STONE[1:]); splash(f, -70, 1.3, 9)
    if i == 10: dust(f, CX - 126, GROUND - 2, 8, 60, .6, 5, STONE[1:])
    if i == 12: dust(f, CX + CO, GROUND - 94, 6, 24, .7, 4, STONE[1:])
    return f
CT = steps(BASE, None, dict(sink=8, tight=-.2, head=-.12, frill=.5, neck=((-11, -102), (-22, -119), (-39, -119), (-49, -102))), dict(sink=34, tight=-.4, frill=.25, slide=6, eyes=.6), dict(sink=70, slide=12, frill=.1, head=-.05), dict(sink=100, slide=16, eyes=1.1, frill=.55, head=.02, crack=.9), dict(sink=101.5, eyes=.9, brow=.9), dict(sink=100.5, eyes=1.1), dict(sink=101.5, eyes=.35), dict(sink=100, eyes=1.1), dict(sink=62, slide=8, frill=.3, eyes=.8, head=-.12, tight=.2), dict(sink=16, slide=2, frill=.55, tight=.4, head=-.2, brow=.6), None)
def cast(i):
    if i in (0, 11): return idle(0)
    f = figure(**CT[i])
    if i in (2, 3, 9): splash(f, CO, .4 + .3 * (i == 3), 9); splash(f, 60, .5, 5)
    if i == 4: splash(f, -52, .7, 7)
    if 4 <= i <= 8:                                                # what is left of her: two small suns on the water
        for n in range(3): d = (22 + 15 * n + 6 * ((i - 4) % 3)); e = np.hypot((X - CX + 60) / d, (Y - GROUND + 2) / (d * .16)); f.glow(np.where((np.abs(e - 1) < .09) & (Y > GROUND - 8) & (~f.solid | (Y > GROUND - 3)) & (np.abs(X - CX - 14) < 98 - 10 * n), .9 - .22 * n, 0), EYE)
        for k in range(4): y = ((i - 4) * 5 + k * 9) % 26; f.glow(np.where(np.abs(np.hypot(X - CX + 78 - 9 * k, Y - GROUND + 6 + y) - 2. - .5 * (k % 2)) < .72, .75, 0) + np.where(np.hypot(X - CX + 79 - 9 * k, Y - GROUND + 7 + y) < .8, .95, 0), SPRAY)
        g = (.0, .0, .0, .0, .34, .46, .52, .2, .46)[i]; e = np.hypot((X - CX + 62) / 50, (Y - GROUND + 8) / 30) + .14 * (noise(X * .12, Y * .12 + i, 5) - .5); f.glow(np.where(~f.solid & (Y < GROUND - 1), np.clip(1.05 - e, 0, 1) * g * (1 + .5 * np.cos(np.arctan2(Y - GROUND + 6, X - CX + 62) * 16 + i)), 0), EYE)
    return f
HT = steps(BASE, dict(neck=((-9, -103), (-9, -123), (-22, -132), (-32, -119)), head=.35, jaw=1.1, eyes=.15, brow=-.8, frill=.15, tight=-1., slide=-5, tip=((86, 5), (92, -12), (106, -16), (112, -28)), bits=((-60, -120, 1.8), (-52, -132, 1.5))), dict(neck=((-7, -103), (1, -123), (-10, -136), (-22, -126)), head=.55, jaw=1.2, slide=-9, bits=((-74, -112, 1.8), (-60, -138, 1.5))), dict(neck=((-9, -102), (-14, -122), (-31, -126), (-40, -111)), head=.10, jaw=.5, eyes=.5, frill=.5, tight=-.2, slide=-3, tip=TIP, bits=((-84, -70, 1.8),)), dict(neck=((-11, -101), (-24, -116), (-43, -113), (-51, -95)), head=-.28, jaw=.25, eyes=.9, brow=1., frill=1., tight=.8, slide=2, bits=()), dict(neck=((-11, -102), (-24, -118), (-43, -117), (-51, -99)), head=-.25, frill=.85, tight=.4, slide=1), dict(neck=NECK, head=-.22, frill=.68, brow=.7, tight=.2, slide=0, jaw=.18, eyes=.8), None)
def hurt(i): return idle(0) if i == 6 else figure(**HT[i])
DT = steps(BASE, dict(HT[0]), dict(HT[1]), dict(neck=((-9, -103), (-12, -126), (-30, -132), (-42, -118)), head=-.05, jaw=1.2, eyes=1.1, brow=-1., frill=1.15, tight=1.6, crack=1., slide=0, tip=((86, 5), (90, -16), (100, -30), (97, -46)), bits=()), dict(neck=((-10, -102), (-22, -121), (-42, -121), (-52, -104)), head=-.2, jaw=.8, frill=.7, tight=-.6, eyes=.7, tip=TIP), dict(neck=((-13, -97), (-33, -106), (-54, -92), (-64, -68)), head=-.62, jaw=.5, frill=.25, eyes=.4, tight=-1.4, limp=.4, pitch=23, slide=8), dict(neck=((-16, -80), (-42, -82), (-66, -58), (-78, -30)), head=-.66, jaw=.4, frill=.05, eyes=.2, tight=-2.2, pitch=18.5, limp=.8, slide=18, hump=((38, 5), (46, -12), (60, -14), (70, -4), (78, 7)), tip=((86, 5), (90, -6), (99, -9), (106, -4))),
    dict(neck=((-18, -61), (-46, -58), (-74, -32), (-92, -12)), head=-.04, jaw=.65, tongue_=.7, eyes=0., tight=-2.8, pitch=13.5, limp=1., slide=26, hump=((38, 6), (46, -6), (60, -7), (70, 0), (78, 8)), tip=((86, 5), (91, -3), (100, -4), (108, 0))), dict(pitch=11.5, neck=((-18, -50), (-46, -44), (-74, -20), (-94, -11)), jaw=.3, tongue_=1., tight=-3., slide=30, cap=(-2, 0, -.10), head=.02), dict(loose=True, cap=(-20, 2, -.55), pitch=11, neck=((-18, -48), (-46, -40), (-74, -18), (-94, -11))), dict(cap=(-76, 24, -2.0)), dict(cap=(-109, 60, -3.0), jaw=.05, head=.04, pitch=11, bits=((-140, -26, 2.), (-78, -34, 1.7))), dict(cap=(-109, 60.5, -3.05), bits=((-150, -1, 2.), (-70, -8, 1.7))))
def death(i):
    f = figure(**DT[min(i, len(DT) - 1)])
    if i == 6: splash(f, -96, .8, 9)
    if i in (10, 11): dust(f, CX - 100, GROUND - 2, 8, 36, 1. if i == 10 else .6, 4, STONE[1:])
    f.gone = {11: .10, 12: .27, 13: .47, 14: .68, 15: .90, 16: 9}.get(i, 0); return f
CLIPS = dict(idle=(idle, 24), attack=(attack, 10), heavy=(heavy, 14), cast=(cast, 12), hurt=(hurt, 7), death=(death, 17)); STRIKES = dict(attack=[5], heavy=[8]); VOICE, LIGHT, BITS = 'serpent', EYE, SEA; HEAVY_VOICE = 'serpent_tail'
