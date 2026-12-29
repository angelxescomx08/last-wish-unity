"""Trío de Diablos: soprano, tenor and bass, in the only robe the parish would lend them. Their horns are tuning forks, and not one agrees with the others."""
import kit; CANVAS = (300, 170, 184, 150); kit.canvas(*CANVAS)
from kit import *
SOOT = ramp('0e0a1c', '282148', '41386c', '665b9c', 'a49cd2'); ROBE = ramp('220616', '560e34', '98204e', 'd4486c', 'ff929c'); WHITE = ramp('4a4668', '9490b0', 'd4d0dc', 'fdfaf4'); GOLD = ramp('4e260e', 'ac6a1c', 'eab43c', 'ffeeA0'); STEEL = ramp('1e2636', '56687e', 'a0b2bc', 'eef6f4'); GULLET = ramp('38061c', '8a1a3c', 'e4506c', 'ffa49c'); BOOK = ramp('06201c', '12463a', '23785a', '56b080'); TOOTH = ramp('8a7c74', 'f8f0d4'); EYE = ramp('5a3a08', 'd8a020', 'fff080', 'fffff0'); SONG = ramp('5a1450', 'c8307c', 'ff7a8c', 'ffd088', 'fffbe0')
PALETTE = SOOT + ROBE + WHITE + GOLD + STEEL + GULLET + BOOK + TOOTH
#  a, b, c: soprano, tenor, bass: where the head is from its place, how it is turned, how open the mouth is, how open the eyes; book: its place and turn; e, w, ba: the tenor's arm, and which way his baton points; feet: how high each of the six is; puff: how much air there is under the robe
BASE = dict(x=0., y=0., lean=0., sq=1., wide=1., a=(0., 0., 0., .75, .1), b=(0., 0., 0., .5, .9), c=(0., 0., 0., .6, .8), brow=0., book=(-3., -29., 0.), e=(-15., -66.), w=(-23., -77.), ba=-.7, feet=(0.,) * 6, puff=0., hem=0., t=0., loose=(), arms=1, notes=())
NECK = dict(a=(-25., -42.), b=(1., -54.), c=(24., -44.)); HEAD = dict(a=(-28., -59.), b=(-1., -77.), c=(25., -62.))
def note(f, x, y, k=.9, flat=0, z=1.):                              # what comes out of them; flat: the one that is not
    x, y = CX + x, GROUND + y; h = np.hypot((X - x) / (2.7 * z), (Y - y) / (2. * z)) < 1; t = (np.abs(X - x - 2 * z) < .7) & (Y < y) & (Y > y - 8 * z)
    if flat: t = tube([(x + 2, y), (x + 4, y + 3), (x, y + 5), (x + 3, y + 9)], (.8, .8), 24)[0]; g = tube([(x + 3, y + 9), (x - 1, y + 8), (x - 3, y + 10)], (.8, .8), 14)[0]
    else: g = tube([(x + 2 * z, y - 8 * z), (x + 5 * z, y - 5.6 * z), (x + 4.6 * z, y - 3 * z)], (.8, .7), 14)[0]
    f.glow(np.where(h | t | g, k if not flat else .62 * k, 0) * (~f.solid | h), SONG if not flat else ARCANE)
def figure(**kw):
    p = dict(BASE); p.update(kw); f = Fig(); at = bend(p['x'], p['y'], p['lean'], p['sq'], p['wide'], tall=62.); hm, pf = p['hem'], p['puff']; P = lambda *L: [at((q[0] * (1 + .10 * pf * max(0, min(1, -q[1] / 30))) + hm * max(0, 1 + q[1] / 40),) + tuple(q[1:])) for q in L]; ANY = np.ones((kit.H, kit.W), bool); grain = lambda q, d: .22 * (noise(X * .45, Y * .45, 9) - .5)
    def fork(o, r, l, w, lean=0.):                                   # a horn that gives an A
        c, s = math.cos(r), math.sin(r); Z = lambda *L: [(o[0] + u * c - v * s, o[1] + u * s + v * c) for u, v in L]; f.limb(Z((0, 2), (lean * .4, -l * .34)), (1.7, 1.5), STEEL, .05, n=10); f.limb(Z((-w + lean, -l), (-w + lean * .7, -l * .62), (-w * .5 + lean * .4, -l * .38), (lean * .4, -l * .32), (w * .5 + lean * .4, -l * .38), (w + lean * .7, -l * .62), (w + lean, -l)), (1.5,) * 7, STEEL, .08, n=60)
    def eyes(K, h, L, o, r=GOLD):
        for e, y, w, s in L:
            q = K((e, y))[0]; f.flat((np.hypot(X - q[0], Y - q[1]) < w + .9) & h, SOOT[0])
            if o < .2: f.stroke(K((e - w, y + 1), (e, y - 1.4), (e + w, y + 1)), SOOT[4], .7); continue
            m = (np.hypot(X - q[0], Y - q[1]) < w) & h; lid = Y > q[1] - w + 2 * w * (1 - min(1., o)) + p['brow'] * s * .4 * (X - q[0]); f.glow(np.where(m & lid, 1. - .16 * np.hypot(X - q[0] + .8, Y - q[1]), 0), EYE); f.flat(m & lid & (np.hypot(X - q[0] + .9, Y - q[1] - .2) < 1.1), SOOT[0]); f.flat(m & ~lid, SOOT[2])
    def mouth(K, x, y, w, l, o, slant=0., teeth=3):                   # everything they have learnt goes out through here
        k = max(.12, o); L = K((x - w, y), (x - w * .5, y - l * .34 * k), (x + w * .5, y - l * .34 * k + slant), (x + w, y + slant), (x + w * .8, y + l * k * .7), (x, y + l * k), (x - w * .8, y + l * k * .7)); m = ring(L); e = grow(m) & ~m & f.solid; f.rgb[e] = SOOT[0]; f.flat(m, GULLET[0])
        if o > .25: q, z = K((x + w * .1, y + l * k * .74), (x, y + l * k * .12)); f.ink(m & (np.hypot((X - q[0]) / (w * .66), (Y - q[1]) / max(1., l * k * .36)) < 1), GULLET, .74 - .04 * (Y - q[1]), .3); f.flat(m & (np.hypot(X - z[0], (Y - z[1]) / 1.4) < 1.1), GULLET[2])
        if teeth and o > .25: f.teeth(K((x - w * .74, y - l * .22 * k))[0], K((x + w * .74, y - l * .22 * k + slant))[0], teeth, 2.4, [TOOTH[1], TOOTH[1]], .8)
    def singer(n):
        dx, dy, r, o, ey = p[n]; nx, ny = NECK[n]; hx_, hy_ = HEAD[n]; N = P((nx, ny))[0]; H = P((hx_, hy_))[0]; H = (H[0] + dx, min(GROUND - 4, H[1] + dy)); c, s = math.cos(r), math.sin(r); K = lambda *L: [(H[0] + q[0] * c - q[1] * s, H[1] + q[0] * s + q[1] * c) + tuple(q[2:]) for q in L]; j = 1. + .5 * o
        if n == 'a':                                                # soprano: a ball with a mouth
            f.limb([N, ((N[0] + H[0]) / 2 + 1, (N[1] + H[1]) / 2), K((2, 6))[0]], (4.4, 4., 4.6), SOOT, -.10, n=20); fork(K((3, -10))[0], r + .16, 12, 3.2, 1.)
            f.form(K((8, -3), (15, -8), (17, -2), (13, 4), (8, 4)), SOOT, 2, -.02); f.form(K((11, -3), (14.6, -5.6), (14.6, -1), (11.6, 2)), GULLET, 2, -.1, line=SOOT[1])
            h = f.form(K((-12, 1), (-11, -7), (-3, -11.4), (7, -9.6), (12, -2), (10.6, 5 * j), (3, 10 * j), (-6, 10 * j), (-11.4, 6.6 * j)), SOOT, 8, .10, .2); mouth(K, -3.4, 2.2, 6.6, 9.4, o); eyes(K, h, ((-7.4, -4.6, 2.5, 1), (2., -4.8, 3., -1)), ey)
            f.stroke(K((-10.4, -9.4 - 1.4 * o), (-7, -10.6 - 1.4 * o)), SOOT[4], .8); f.stroke(K((-1, -10.4 - 1.4 * o), (3.6, -9.6 - 1.4 * o)), SOOT[4], .8)
            for u, v in ((8, 3), (5.6, 5.4)): q = K((u, v))[0]; f.flat(np.hypot(X - q[0], Y - q[1]) < 1.2, GULLET[2]) if 0 else None
        elif n == 'b':                                              # tenor: a neck, and on it a gherkin
            L = [N, ((N[0] * .6 + H[0] * .4) + 2.4, N[1] * .6 + H[1] * .4), ((N[0] * .3 + H[0] * .7) - .6, N[1] * .3 + H[1] * .7), K((1, 9))[0]]; m, q, d = f.limb(L, (4., 3.4, 3.3, 4.4), SOOT, -.04, n=44); g = K((-1.6, 14))[0]; f.orb(g[0], g[1], 2.2, 2., SOOT, .14, line=SOOT[1]); fork(K((2, -13))[0], r, 11.5, 3., .4)
            f.form(K((6, 0), (15, -2), (21, 3, 1), (13, 5), (6, 5)), SOOT, 2, -.04)
            h = f.form(K((-7.4, 3), (-7, -7), (-3, -14), (4, -14), (8.4, -7), (8.4, 4), (6, 11 * j), (0, 13 * j), (-5.6, 10 * j)), SOOT, 6, .10, .2); mouth(K, -1.6, 6.4, 3.8, 8., o, teeth=2); f.form(K((-4, -3), (-9, 0), (-14.6, 1.8), (-12.6, 4), (-7, 4), (-2.4, 2.6)), SOOT, 2, .20); eyes(K, h, ((-4.6, -6.4, 2.3, 1), (3.2, -6.6, 2.8, -1)), ey)
            f.stroke(K((-7.6, -11 + p['brow']), (-3.4, -10.6 + 1.6 * p['brow'])), SOOT[4], .8); f.stroke(K((.8, -10.8 + 1.6 * p['brow']), (5.6, -11.4 + p['brow'])), SOOT[4], .8)
        else:                                                       # bass: all jaw, and a beard to put things in
            f.limb([N, ((N[0] + H[0]) / 2, (N[1] + H[1]) / 2), K((0, 5))[0]], (8., 7.6, 8.), SOOT, -.12, n=20); fork(K((5, -9))[0], r + .30, 14, 5.4, 1.4)
            f.form(K((13, -3), (19, -9), (23, -8, 1), (21, 0), (15, 5)), SOOT, 2, -.02)
            h = f.form(K((-15.6, 2), (-14, -6), (-6, -10), (6, -10.4), (14, -6.6), (17, 1), (15.4, 8 * j), (7, 12.6 * j), (-7, 12.6 * j), (-14.6, 8 * j)), SOOT, 9, .10, .2); mouth(K, -3.6, 3.4, 9.6, 9., o, teeth=4); eyes(K, h, ((-9.4, -3.4, 2.4, 1), (2., -3.6, 3., -1)), ey)
            f.form(K((-13.6, -7.4 + p['brow']), (-6, -6 + 1.4 * p['brow']), (-3, -5.6 + 1.4 * p['brow']), (2, -6.8 + 1.4 * p['brow']), (8, -9 - p['brow']), (2, -10.6), (-6, -9), (-13, -10)), SOOT, 2, .30, line=SOOT[0]); f.form(K((-6, .6), (-10, 2), (-9, 4.4), (-4, 4.2), (-.6, 2.4)), SOOT, 2, .26)
            q = 13 * j; f.form(K((-9, q - 3), (-3.6, q - 1.6), (2, q - 3), (0, q + 4), (-5, q + 9, 1), (-8, q + 3)), WHITE, 3, -.06)
    def ruff(n, k=1.):                                               # starch, by the metre
        x, y = NECK[n]; w = {'a': 14.4, 'b': 12.6, 'c': 19.}[n] * k; q = P((x, y))[0]; h = 5.6; m = np.hypot((X - q[0]) / (w + .9 * np.cos((X - q[0]) * 1.6)), (Y - q[1]) / (h + .8 * np.sin((X - q[0]) * 1.5))) < 1; f.part(m, WHITE, .78 - .02 * (X - q[0]) + .24 * np.sin((X - q[0]) * 1.5 + np.where(Y > q[1], 0, math.pi)) - .06 * (Y - q[1])); f.stroke([(q[0] - w * .74, q[1] - 1), (q[0], q[1] + .6), (q[0] + w * .74, q[1] - 1)], WHITE[1], .5, m, 30)
    sunk = [n for n in 'bca' if p[n] and p[n][1] > 10]; up = [n for n in 'bca' if p[n] and p[n][1] <= 10]; none = [n for n in 'bca' if not p[n]]
    for n in sunk: singer(n)
    for k, x in enumerate((-31, -20, -5, 6, 20, 32)):                 # six feet, each on its own beat
        q = (CX + p['x'] + x * p['wide'], GROUND - p['y'] - 3.4 * p['feet'][k]); f.form([(q[0] - 2.4, q[1] - 8), (q[0] + 3, q[1] - 8), (q[0] + 3.4, q[1] - 2), (q[0] + 3.4, q[1] + .5), (q[0] - 5.6, q[1] + .5), (q[0] - 6, q[1] - 2), (q[0] - 2.6, q[1] - 3.6)], SOOT, 3, .10 - .12 * (k % 2)); f.stroke([(q[0] - 4, q[1] - 1.6), (q[0] - 3.8, q[1] + .5)], SOOT[0], .5)
    # one robe for three
    f.form(P((-33, -42), (-37, -30), (-40, -16), (-43, -5, 1), (-30, -4), (-16, -6), (-2, -4), (13, -6), (28, -4), (45, -5, 1), (41, -18), (39, -32), (37, -44), (29, -50), (13, -52), (2, -60), (-6, -55), (-14, -47), (-24, -46)), ROBE, 13, .04, .08)
    for a, b, c, d in (((-30, -34), (-33, -20), (-35, -6), 1), ((-15, -40), (-18, -22), (-19, -6), 0), ((11, -44), (12, -24), (10, -6), 0), ((25, -38), (28, -20), (28, -6), 1), ((34, -36), (37, -20), (39, -7), 0)): f.stroke(P(a, b, c), ROBE[d], 1.1); f.stroke([(x + 1.6, y) for x, y in P(a, b, c)], ROBE[4], .6)
    L = P((-42, -8.4), (-28, -7.4), (-14, -9.2), (0, -7.4), (14, -9.2), (28, -7.4), (43.4, -8.4)); f.stroke(L, GOLD[2], 1.2, None, 90); f.stroke([(x, y + 1.4) for x, y in L], GOLD[1], .6, None, 90)
    if pf > .3: f.stroke(P((-26, -30), (-10, -24), (8, -27), (24, -23)), ROBE[4], .7)
    if p['arms']:                                                   # his arm comes out from under the ruff, with the baton: a trident for olives
        s, e, w = P((-4, -53))[0], P(p['e'])[0], P(p['w'])[0]; a = p['ba']; T = lambda u, v: (w[0] + math.sin(a) * u + math.cos(a) * v, w[1] - math.cos(a) * u + math.sin(a) * v); f.stroke([T(-5, 0), T(15, 0)], GOLD[2], .8, ANY, 24)
        f.stroke([T(20, -3), T(16, -2.8), T(14.6, 0), T(16, 2.8), T(20, 3)], GOLD[2], .7, ANY, 40); f.stroke([T(14, 0), T(21, 0)], GOLD[3], .7, ANY, 12)
        m, q, d = f.limb([s, e, w], (5., 5.2, 2.8), ROBE, .08, n=34); g = m & (q > .72); f.ink(g, SOOT, relief(m, 3) + .1, .4); f.flat(m & (np.abs(q - .71) < .05), WHITE[3]); f.orb(w[0], w[1], 3.2, 3., SOOT, .16); [f.stroke([(w[0] - 2.4, w[1] - 1 + 1.6 * k), (w[0] + .6, w[1] - 1.2 + 1.6 * k)], SOOT[1], .45) for k in range(2)]
    for n in none: q = P(NECK[n])[0]; fork((q[0], q[1] - 2), {'a': -.5, 'b': .1, 'c': .45}[n], {'a': 12, 'b': 12, 'c': 14}[n], {'a': 3.2, 'b': 3., 'c': 5.}[n], .6)
    for n in none + up: ruff(n)
    for n in up: singer(n)
    for n in sunk: ruff(n, 1.05)
    # the score, between the soprano and the bass
    bx, by, br = p['book']; q = P((bx, by))[0]; c0, s0 = math.cos(br), math.sin(br); B = lambda *L: [(q[0] + u * c0 - v * s0, min(GROUND + .5, q[1] + u * s0 + v * c0)) for u, v in L]
    f.slab(B((-19, -13), (0, -9.6), (0, -13), (-17, -16)), WHITE, .9, .2); f.slab(B((0, -9.6), (19, -13), (17, -16), (0, -13)), WHITE, .7, .2); f.slab(B((-20, -13), (0, -9.6), (0, 12), (-20, 8.6)), BOOK, .62, -.2, .3); f.slab(B((0, -9.6), (20, -13), (20, 8.6), (0, 12)), BOOK, .44, .2, .3); f.limb(B((0, -9), (0, 11.4)), (1.6, 1.6), BOOK, .14, n=16)
    for u, k in ((-18, 1), (18, -1)):
        for v in (-10.4, 6.2): f.slab(B((u - 1.6, v - k * .3 - 1.8), (u + 3.4 * k, v + .6 - 1.8), (u + 3.4 * k, v + .6 + 1.8), (u - 1.6, v - k * .3 + 1.8)), GOLD, .6)
    for u, g in ((-10, .8), (10, .8)): n0 = B((u - 1.6, 3))[0]; f.flat(np.hypot((X - n0[0]) / 2.4, (Y - n0[1]) / 1.8) < 1, GOLD[2]); f.stroke(B((u + .4, 2.6), (u + .4, -5)), GOLD[2], .6); f.stroke(B((u + .4, -5), (u + 3.4, -3), (u + 2.6, -.6)), GOLD[2], .6)          # a crotchet with a tail that ends in a point
    if p['arms']:
        for s, e, h, k in ((P((-31, -37))[0], P((-37, -24))[0], B((-19, -1))[0], 1), (P((36, -39))[0], P((41, -23))[0], B((19, -1))[0], -1)):
            m, q_, d = f.limb([s, e, ((e[0] + h[0]) / 2, (e[1] + h[1]) / 2 + 2), h], (5.6, 6., 5., 3.), ROBE, .10 if k > 0 else -.02, n=40); f.flat(m & (np.abs(q_ - .86) < .045), WHITE[3]); f.ink(m & (q_ > .9), SOOT, relief(m, 3) + .1, .4); f.form([(h[0] - 1.6 * k, h[1] - 4), (h[0] + 4.4 * k, h[1] - 3.4), (h[0] + 5 * k, h[1] + 2.6), (h[0] - 1.6 * k, h[1] + 3.6)], SOOT, 3, .16); [f.stroke([(h[0] + .6 * k, h[1] - 2 + 2 * z), (h[0] + 4.6 * k, h[1] - 1.8 + 2 * z)], SOOT[1], .45) for z in range(3)]
    for q in p['notes']: note(f, *q)
    for x, y, a, z in p['loose']: x, y = CX + x, min(GROUND - 1, GROUND + y); f.slab([(x + z * math.cos(a + u) * v, min(GROUND + .5, y + z * math.sin(a + u) * v)) for u, v in ((0, 1.5), (2.2, 1.), (4.1, .8))], STEEL, .5 + .4 * math.sin(a * 3))
    f.p = p; return f
def idle(i):
    t, b, l, l2, l3 = sway(i); S = lambda k: .5 + .5 * math.sin(tau * (2 * t + k)); bad = {14: .5, 15: 1., 16: 1., 17: 1., 18: .6}.get(i, 0.); n1, n2 = (i / 24. * 2) % 1, (i / 24. * 2 + .5) % 1          # they come in one after another; the tenor goes flat, and both of them have heard it
    return figure(t=t, sq=1 + .012 * b, lean=-1.2 * l, a=(-1.2 * l2 + 1.4 * bad, .6 * l2 - 1.6 * S(0), .05 * l2 + .10 * bad, .35 + .6 * S(0) - .5 * bad, .1 if not bad else 1.), b=(1.4 * l3, -2.6 * S(.33) + 1.5 * bad, .07 * l3 - .10 * bad, .2 + .6 * S(.33) + .5 * bad, .9 - .8 * bad), c=(-.8 * l2 - 1. * bad, .8 * l3 - 1. * S(.66), .04 * l3 - .06 * bad, .25 + .55 * S(.66) - .5 * bad, .8 if i not in (4, 5) else .1), brow=.5 * bad,
        book=(-3, -29 - .8 * l2, .02 * l3), w=(-23 - 2 * math.sin(tau * 2 * t), -77 - 3 * S(.2)), ba=-.7 + .34 * math.sin(tau * 2 * t + 1), feet=tuple(max(0, math.sin(tau * (2 * t - k / 6.))) for k in range(6)), hem=.6 * l3, notes=((-50 - 10 * n1 + 2 * math.sin(n1 * 9), -60 - 24 * n1, .95 - .6 * n1), (-46 - 14 * n2, -86 - 14 * n2, .9 - .6 * n2, 1 if 14 <= i <= 23 else 0)))
def behind(f, draw):                                                # light that passes at their backs
    k, l, c = f.solid.copy(), f.lit.copy(), f.light.copy(); draw(); f.lit = np.where(k, l, f.lit); f.light[k] = c[k]
def shout(f, x, y, r0, k, n=4, wide=.75, a0=math.pi):               # what three throats leave in the air
    e = np.hypot(X - CX - x, Y - GROUND - y); a = np.abs(((np.arctan2(Y - GROUND - y, X - CX - x) - a0 + math.pi) % tau) - math.pi)
    for j in range(n): f.glow(np.where((np.abs(e - r0 - 10 * j) < 2.2 - .3 * j) & (a < wide - .06 * j), (1.02 - .2 * j) * k, 0) * (Y < GROUND), SONG)
def glass(k, n=13): return tuple((-98 + (16 + 7 * (a % 4)) * k ** .8 * math.cos(a * 2.1) * 1.25, min(-1.6, -44 - (16 + 7 * (a % 3)) * k * math.sin(a * 1.7 + .6) * (1.6 - .5 * k) + 13 * k * k), a * 1.9 + k * 3, 3.4 - .4 * (a % 4)) for a in range(n))
AT = steps(BASE, None, dict(lean=3, sq=1.01, puff=.4, a=(3, -1, .10, .2, .9), b=(4, -3, .10, .15, 1.), c=(3, -1, .08, .2, .9), w=(-20, -84), ba=-.2, feet=(0,) * 6, hem=-.5, t=.1), dict(lean=7, sq=1.03, puff=1., a=(5, -3, .20, .12, 1.), b=(9, -7, .22, .1, 1.1), c=(5, -3, .16, .12, 1.), w=(-13, -90), ba=.3, book=(-1, -26, .06), brow=-.6, hem=-1.5, t=.2), dict(lean=11, sq=1.05, puff=1.7, wide=1.02, a=(7, -4, .28, .1, 1.1), b=(14, -10, .32, .1, 1.15), c=(7, -4, .24, .1, 1.1), w=(-7, -92), ba=.7, feet=(.6, 0, .6, 0, .6, 0), hem=-2., t=.3),
    dict(x=-9, lean=-8, sq=1., wide=1., puff=.6, a=(-18, 7, -.18, 1.2, .1), b=(-24, -6, -.26, 1.3, .1), c=(-18, -3, -.18, 1.2, .1), w=(-26, -72), ba=-1.1, book=(-6, -27, -.10), brow=0., feet=(0, .5, 0, .5, 1, 1.4), hem=3., t=.4), dict(x=-17, lean=-15, sq=.95, wide=1.03, puff=.1, a=(-29, 9.6, -.24, 1.6, 0.), b=(-38, -10, -.36, 1.75, 0.), c=(-33, -8, -.22, 1.6, 0.), w=(-22, -46), ba=-2.2, e=(-14, -50), book=(-9, -24, -.2), feet=(0, 0, .4, .8, 1.4, 2.), hem=5., loose=glass(.5), t=.5), dict(x=-17, lean=-13, a=(-26, 9.6, -.2, 1.45, 0.), b=(-35, -8, -.33, 1.55, 0.), c=(-29, -6, -.2, 1.45, 0.), feet=(0,) * 6, hem=2., loose=glass(1.1), t=.6),
    dict(x=-10, lean=-3, sq=.95, wide=1.01, puff=0., a=(-6, 3, .05, .5, .5), b=(-10, 5, .10, .6, .4), c=(-6, 3, .05, .5, .5), w=(-22, -62), ba=-1.3, book=(-4, -26, -.05), hem=-2., loose=glass(1.8), t=.7), dict(x=-4, lean=2, sq=.98, a=(1, 1, .06, .3, .7), b=(2, 1, .08, .35, .7), c=(1, 1, .05, .3, .7), e=(-15, -66), w=(-22, -72), ba=-.9, feet=(1, 0, 1, 0, 1, 0), hem=.8, loose=glass(2.1), t=.85), dict(x=-1, lean=0, sq=.99, a=(0, 0, .02, .6, .2), b=(0, 0, .02, .4, .8), c=(0, 0, .02, .5, .8), w=(-23, -76), ba=-.75, book=(-3, -29, 0.), feet=(0,) * 6, hem=0., loose=(), t=.95))
def attack(i):
    f = idle(0) if i == 0 else figure(**AT[i])
    if i == 4: behind(f, lambda: shout(f, -62, -60, 14, .8, 3, .6))
    if i == 5: behind(f, lambda: (shout(f, -56, -56, 18, 1., 6, .8), f.glow(blast(CX - 100, GROUND - 46, 30, 1.1, 5, 1.), SONG))); sparks(f, [(CX - 100 + 38 * math.cos(a), GROUND - 46 - 36 * math.sin(a * 1.7), 1.3) for a in range(10)], SONG)
    if i == 6: behind(f, lambda: (shout(f, -56, -56, 34, .62, 5, .85), f.glow(blast(CX - 102, GROUND - 46, 24, .34, 7), SONG)))
    return f
def swing(s, up, o, bad=0): return dict(lean=5. * s, sq=1.01 + .015 * up, a=(4 * s, -3 * up, .18 * s, o, .1 if not bad else 1.), b=(6 * s, -5 * up, .2 * s, 1.1 if bad else o * .8, .1), c=(4 * s, -2 * up, .14 * s, o * .9 if not bad else .1, .1 if not bad else 1.), brow=.9 * bad, w=(-23 - 7 * s, -80 - 3 * up), ba=-.7 + .7 * s, book=(-3 + 2 * s, -29 - 2 * up, .10 * s), feet=(0, 0, 0, 1.6, 1.6, 1.6) if s < 0 else (1.6, 1.6, 1.6, 0, 0, 0), hem=-2. * s)
CT = steps(BASE, None, dict(sq=.98, a=(0, 2, 0, .1, .9), b=(0, 2, 0, .1, .9), c=(0, 2, 0, .1, .9), w=(-20, -70), ba=-.3, t=.08), dict(sq=1.02, puff=.8, a=(1, -2, .06, .1, 1.), b=(1, -5, .06, .1, 1.), c=(1, -2, .05, .1, 1.), w=(-22, -86), ba=-.1, t=.17), dict(swing(-1, 1, .9), puff=.2, t=.25), dict(swing(1, 1, 1.), t=.33), dict(swing(-1, 1, 1.1), t=.42), dict(swing(1, 1, 1.1), t=.5), dict(swing(-.2, 0, .3, 1), t=.58), dict(swing(.2, 0, .3, 1), t=.67), dict(swing(-.6, .6, .8), brow=0., t=.75), dict(new=1, sq=.99, a=(0, .5, 0, .6, .1), b=(0, 0, 0, .4, .5), c=(0, .5, 0, .5, .6), w=(-23, -75), ba=-.6, t=.88), None)
def cast(i):
    if i in (0, 11): return idle(0)
    k = {3: .5, 4: .85, 5: 1., 6: 1., 7: 1., 8: .8, 9: .4}.get(i, 0); wv = lambda x: 9 * np.sin(x * .045 + i * .75) + 5 * np.sin(x * .09 - i * .5); f = figure(**CT[i])
    if k:                                                           # the stave they are holding on to, and the note that is not in it
        def stave():
            g = np.zeros((kit.H, kit.W)); w = wv(X - CX)
            for n in range(5): g = np.maximum(g, np.where((np.abs(Y - (GROUND - 82 + 12 * n * (.55 + .45 * k) + w)) < 1.) & (np.abs(X - CX) < 82 * k), (.62 - .3 * (np.abs(X - CX) / 82) ** 2) * k, 0))
            f.glow(g, SONG)
            for n in range(6): x = ((n * 29 + i * 11) % 160) - 80; abs(x) < 82 * k and note(f, x, -76 + 12 * ((n * 2) % 5) * (.55 + .45 * k) + float(wv(x)), 1. * k, i in (7, 8) and n % 2, 1.25)
        behind(f, stave)
    return f
HT = steps(BASE, dict(x=7, lean=12, sq=.97, a=(17, -3, .62, .7, 1.1), b=(17, 5, .70, .9, 1.1), c=(-5, -4, -.30, .7, 1.1), book=(-14, -47, .5), e=(-13, -64), w=(-18, -88), ba=.6, brow=-.8, feet=(1.6, 1.2, .8, .4, 0, 0), hem=-3., puff=.3, t=.1), dict(x=11, lean=17, sq=.94, a=(23, -4, .8, .9, 0.), b=(24, 9.6, .95, 1.1, 0.), c=(-9, -6, -.42, .9, 0.), book=(-17, -52, .8), w=(-14, -92), ba=1.1, feet=(2.4, 1.8, 1.2, .6, 0, 0), hem=-5., t=.2), dict(x=9, lean=8, sq=.95, a=(8, 0, .28, .4, .3), b=(10, 4, .34, .5, .3), c=(3, 0, .10, .4, .3), book=(-6, -36, .24), w=(-19, -76), ba=.2, feet=(0,) * 6, hem=1., puff=0., t=.35), dict(x=5, lean=2, sq=.97, a=(2, 2, .04, .1, .8), b=(-2, 3, -.10, .2, .9), c=(2, 1, .02, .1, .8), brow=.8, book=(-3, -29, .05), e=(-15, -66), w=(-23, -72), ba=-.5, hem=.6, t=.5), dict(x=2, lean=0, sq=.99, a=(0, 1, 0, .1, .9), b=(0, 1, 0, .1, .8), c=(0, 1, 0, .1, .9), brow=.8, book=(-3, -29, 0.), w=(-23, -75), hem=0., ba=-.7, t=.7), dict(x=0, sq=1., a=(0, 0, 0, .4, .5), b=(0, 0, 0, .3, .9), c=(0, 0, 0, .3, .8), brow=.4, w=(-23, -77), t=.9), None)
def hurt(i):
    if i == 6: return idle(0)
    f = figure(**HT[i])
    if i in (1, 2, 3): sparks(f, [(CX + 10 + 30 * math.cos(tau * a / 6 + i * .8), GROUND - 98 + 6 * math.sin(tau * a / 6 + i * .8), 1.4) for a in range(6)], EYE)
    return f
DT = steps(BASE, dict(HT[0]), dict(HT[1]), dict(HT[2], x=8, lean=4, a=(3, 1, .12, .5, .6), b=(3, 1, .1, .6, .6), c=(5, 3, .3, .8, .15), t=.3), dict(x=7, lean=2, sq=.97, a=(0, 0, 0, .6, .1), b=(0, -3, 0, .9, .1), c=(4, 18, .35, .3, 0.), book=(-3, -28, .14), w=(-23, -78), ba=-.7, hem=0., t=.4, notes=((-46, -70, .9), (-24, -98, .8, 1))), dict(x=6, lean=-1, sq=.93, a=(2, 2, .15, .3, 1.1), b=(-1, -7, -.04, 1.2, 0.), c=None, book=(-3, -26, .26), ba=-.3, t=.5, notes=((-26, -100, .9, 1),)), dict(x=5, sq=.87, a=(-2, 18, -.3, .8, 0.), b=(-1, -10, .04, 1.4, 0.), book=(-4, -23, .1), ba=-.9, w=(-24, -84), t=.6, notes=((-30, -106, .9, 1), (-44, -84, .6, 1))), dict(sq=.82, a=None, b=(0, -8, .0, .25, 1.), brow=-1., book=(-4, -21, 0.), ba=-.5, w=(-20, -74), t=.65, notes=()), dict(sq=.74, wide=1.03, b=(4, -4, .16, .1, 1.2), w=(-17, -66), ba=0., t=.7), dict(sq=.52, wide=1.09, b=(0, 16, .3, .7, 0.), w=(-14, -78), ba=.5, book=(-4, -16, -.1), t=.75), dict(sq=.30, wide=1.16, b=None, arms=0, book=(-6, -22, -.16), t=.8), dict(sq=.24, wide=1.19, book=(-6, -26, -.12), t=.85))
def death(i):
    f = figure(**DT[min(i, len(DT) - 1)])
    if i in (8, 9): dust(f, CX, GROUND - 1, 9, 50, 1. if i == 9 else .6, 4)
    if i in (9, 10): sparks(f, [(CX + 28 + x, GROUND - 28 + y, 1.4) for x, y in ((0, 0), (-28, -4), (-56, 2))][:3 if i == 9 else 1], STEELARC)
    f.gone = {11: .10, 12: .27, 13: .47, 14: .68, 15: .90, 16: 9}.get(i, 0); return f
CLIPS = dict(idle=(idle, 24), attack=(attack, 10), cast=(cast, 12), hurt=(hurt, 7), death=(death, 17)); STRIKES = dict(attack=[5]); VOICE, LIGHT, BITS = 'imp', SONG, ROBE
