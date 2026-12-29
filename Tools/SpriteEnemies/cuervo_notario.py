"""Cuervo Notario: he writes everything down, stamps it with his beak, and charges by the word."""
import kit; CANVAS = (292, 176, 180, 152); kit.canvas(*CANVAS)
from kit import *
COAT = ramp('0c0a14', '221f2e', '3d394c', '625d74', '9893aa'); VEST = ramp('2a2a38', '5a5e6c', '9096a0', 'c2c8c8', 'eceee6'); BEAK = ramp('100e16', '2e2c34', '55545c', '8a8a8e', 'c8c6c0'); VISOR = ramp('0a2a1c', '14623c', '2aa860', '88eca0'); PAPER = ramp('5a4a44', 'b09a74', 'e6d4a4', 'fff6d8'); WAX_ = ramp('3a0a14', '92202a', 'd84a3c', 'ff9a70'); GOLD = ramp('4a2410', 'a0621c', 'e0a030', 'ffdc6a'); LEG = ramp('2a1a1c', '6a4a3c', 'a88058'); HIDE = ramp('1c0f16', '4a2422', '7e4230', 'b06c48'); SPINE = ramp('0e1430', '26346a', '4a62a0', '8aa4d0')
LAMP = ramp('0c4028', '22b060', 'a0f8a8', 'f6fff0')
PALETTE = COAT + VEST + BEAK + VISOR + PAPER + WAX_ + GOLD + LEG + HIDE + SPINE
#  o, rot: where the bird is, off his ledgers, and how he is turned; hd: head and its turn; n: near wing, m: far one (elbow, hand, where the feathers point at the hand and at the elbow, how long there and there); q: turn of the quill; sc: the deed, from the hand to the floor; f1, f2: feet
BASE = dict(o=(0., -5.), rot=0., hd=(-13., -75., .04), jaw=0., eyes=.75, brow=.4, n=((18., -35.), (-22., -34.), 2.6, 1.25, 8., 15.), m=((-20., -50.), (-29., -58.), 3.4, 2.2, 7., 11.), q=-1.42, sc=((-32., -61.), (-33., -45.), (-31., -28.), (-34., -11.), (-43., -4.)), f1=(1., -22.), f2=(12., -22.), tail=0., ruff=0., visor=(0., 0., 0.), stack=(0., 0., 0.), loose=(), stuck=None, text=0.)
def figure(**kw):
    p = dict(BASE); p.update(kw); f = Fig(); cr, sr = math.cos(p['rot']), math.sin(p['rot']); ox, oy = p['o']
    def G(q): x, y = q[0] - 8, q[1] + 46; return (CX + 8 + ox + x * cr - y * sr, min(GROUND + .4, GROUND - 46 + oy + x * sr + y * cr)) + tuple(q[2:])
    P = lambda *L: [G(q) for q in L]; C = lambda *L: [(CX + q[0], min(GROUND + .4, GROUND + q[1])) + tuple(q[2:]) for q in L]; rf = p['ruff']
    # his desk: three ledgers of other people's debts
    for k, (x0, x1, y0, y1, R) in enumerate(((-26, 34, -8, 0, HIDE), (-22, 38, -15, -8, SPINE), (-27, 32, -22, -15, WAX_))):
        d = p['stack'][k]; f.slab(C((x0 + d, y0 + 1.6), (x0 + d, y1 - 1.4), (x1 + d - 3, y1 - 1.4), (x1 + d - 3, y0 + 1.6)), PAPER, .62, .3)
        for j in range(2): f.stroke(C((x0 + d + 2, y0 + 3 + 2 * j), (x1 + d - 9, y0 + 3 + 2 * j)), PAPER[1], .45)
        f.slab(C((x0 + d - 2, y0), (x0 + d - 2, y0 + 1.8), (x1 + d, y0 + 1.8), (x1 + d, y0)), R, .74, .3); f.slab(C((x0 + d - 2, y1 - 1.6), (x0 + d - 2, y1), (x1 + d, y1), (x1 + d, y1 - 1.6)), R, .5, .3)
        f.form(C((x1 + d - 7, y0), (x1 + d + 1, y0 + .2), (x1 + d + 3, (y0 + y1) / 2), (x1 + d + 1, y1 - .2), (x1 + d - 7, y1), (x1 + d - 5, (y0 + y1) / 2)), R, 3, .1)
        for u in (-4, 0): f.stroke(C((x1 + d + u - 1, y0 + .6), (x1 + d + u, (y0 + y1) / 2), (x1 + d + u - 1, y1 - .6)), GOLD[2], .5)
    def leg(a, q, lo):
        a, b = G(a), C(q)[0]; k = ((a[0] + b[0]) / 2 + 2.4, (a[1] + b[1]) / 2); f.limb([a, k, b], (2.6, 1.5, 1.4), LEG, lo, n=24); f.form([(a[0] - 4, a[1] - 5), (a[0] + 4, a[1] - 5), (k[0] + 2.4, k[1] - 1, 1), (k[0] - .6, k[1] - 2), (k[0] - 2.6, k[1], 1)], COAT, 2, .02 + lo)
        for u, v in ((-6.4, .6), (-3, 1.4), (4.4, .6)): f.limb([b, (b[0] + u * .6, b[1] - .8), (b[0] + u, b[1] + v)], (1.4, 1.3, .6), LEG, lo + .06, n=12)
    def wing(sh, W, lo, hand=True):                               # an arm of feathers: they hang from it like the sleeve of a gown
        e, h, a0, a1, l0, l1 = W; A = [sh, ((sh[0] + e[0]) / 2 + 1, (sh[1] + e[1]) / 2 + 1), e, ((e[0] + h[0]) / 2, (e[1] + h[1]) / 2 + .8), h]
        for k in range(8, -1, -1):
            t = 1 - k / 8 * .86; b = curve(A, t); a = a0 + (a1 - a0) * k / 8; L = l0 + (l1 - l0) * min(1, k / 5) if k < 6 else l1 * (1 - .12 * (k - 5)); c, s = math.cos(a), math.sin(a); wd = 3.5 if L > 14 else 3.
            f.form(P((b[0] - s * wd - c * 3, b[1] + c * wd - s * 3), (b[0] + c * L * .6 - s * wd, b[1] + s * L * .6 + c * wd), (b[0] + c * L, b[1] + s * L, 1), (b[0] + c * L * .62 + s * wd, b[1] + s * L * .62 - c * wd), (b[0] + s * wd - c * 3, b[1] - c * wd - s * 3)), COAT, 3, lo - .04 + .05 * (k % 2)); f.stroke(P((b[0] + c * 2, b[1] + s * 2), (b[0] + c * L * .8, b[1] + s * L * .8)), COAT[3 if lo > 0 else 2], .45)
        m, t, d = f.limb(P(*A), (7.4, 6., 4.6, 3.8, 3.4), COAT, lo + .06, lambda q, d: .16 * (noise(X * .5, Y * .5, 7) - .5), n=54); w = relief(m, 6) + lo
        for k in (.30, .46, .62, .78): q0 = curve(P(*A), k); f.stroke([(q0[0] - 2.6, q0[1] - 2), (q0[0], q0[1] + 2), (q0[0] + 2.6, q0[1] - 1.4)], COAT[1], .6, m)
    # tail like the tails of a coat
    tl = p['tail']
    for k, (x, y, l) in enumerate(((24, -44, -3), (24, -40, 1), (22, -36, -2), (18, -33, -7))): z = k * 3.4; f.form(P((x - 2, y - 2), (x + 8, y - 1), (x + 21 + l, y + 13 + tl - z * .5), (x + 26 + l, y + 21 + 1.6 * tl - z * .4, 1), (x + 17 + l, y + 17 + tl - z * .3), (x, y + 6)), COAT, 3, -.08 + .05 * k); f.stroke(P((x + 4, y + 2), (x + 23 + l, y + 17 + tl - z * .4)), COAT[4 if k > 1 else 3], .5)
    leg((15, -30), p['f2'], -.08); leg((5, -29), p['f1'], .08)
    wing((-5, -60), p['m'], -.10)
    # breast and belly: the grey of a carrion crow makes a very decent waistcoat
    b = f.form(P((-6, -65), (-14, -55), (-15, -43), (-7, -32), (6, -27), (20, -29), (30, -37), (32, -50), (25, -62), (10, -68)), VEST, 14, .02, .10); w = relief(b, 14)
    for i in range(22):
        u, v = ((i * 7) % 11) / 11, ((i * 5) % 13) / 13; q = (-11 + 34 * u, -58 + 26 * v); f.stroke(P((q[0] - 1.8, q[1]), (q[0], q[1] + 1.8), (q[0] + 1.8, q[1] - .2)), VEST[1], .5, b)
    f.ink(ring(P((36, -30), (22, -28), (18, -38), (21, -50), (14, -60), (20, -72), (40, -60))) & b, COAT, w + .04)
    f.stroke(P((-3, -57), (-4, -46), (1, -32)), VEST[0], .8)
    for v in (-51, -44, -37): q = P((-5.4 + (v + 51) * .18, v))[0]; f.orb(q[0], q[1], 1.5, 1.5, GOLD, .16)
    f.stroke(P((-4, -44), (2, -38.6), (9, -40)), GOLD[3], .6); q = P((9.6, -39.4))[0]; f.orb(q[0], q[1], 2.2, 2.2, GOLD, .16)
    deed(f, p, C)
    # neck: a stole of black feathers that stand up when he is contradicted
    hx_, hy_, r = p['hd']; c, s = math.cos(r), math.sin(r); K = lambda *L: [G((hx_ + q[0] * c - q[1] * s, hy_ + q[0] * s + q[1] * c) + tuple(q[2:])) for q in L]
    f.limb([G((9, -58)), G(((9 + hx_) / 2 + 2, (-58 + hy_) / 2 - 1)), K((3, 3))[0]], (12., 10.5, 10.), COAT, -.02, n=26)
    N = [];
    for k in range(9): u = k / 8; b0 = (-14 + 32 * u, -61 + 3.4 * math.sin(math.pi * u)); N += [(b0[0] - 1.6, b0[1] + (1 - rf) * 1), (b0[0] + 1.4 * (u - .5) * (3 + 6 * rf), b0[1] + 7.4 + 4 * rf - 3 * abs(u - .5), 1)]
    f.form(P((-10, -68), *N, (21, -60), (16, -69), (2, -72)), COAT, 6, .05, .12)
    f.form(P((-14, -61), (-8, -57), (-3, -56.6), (-3, -61), (-8, -65)), VEST, 2, .26); f.form(P((-10, -57.6), (-3, -58.4), (0, -54), (-4, -50, 1), (-7, -53), (-12, -51, 1)), COAT, 2, .06)
    # head, all beak
    j = p['jaw'] * 6
    for k, (u, v) in enumerate(((11, -8), (13, -3), (12, 3))): f.form(K((u - 6, v - 3), (u + 5 + 4 * rf, v - 3 - 4 * rf, 1), (u - 1, v + 4)), COAT, 2, .02)
    f.form(K((-8, 4), (-20, 5 + j * .8), (-34, 9 + j * 1.3, 1), (-24, 9.4 + j * 1.1), (-8, 10)), BEAK, 3, -.06)
    if j > 1: f.flat(ring(K((-8, 3), (-20, 4), (-30, 6.4 + j * .7), (-18, 6 + j * .6), (-8, 7))), WAX_[0]); f.form(K((-9, 5), (-18, 4.6 + j * .4), (-24, 5.6 + j * .7), (-16, 7 + j * .5)), WAX_, 2, .1)
    h = f.form(K((12, 5), (14, -4), (9, -12), (-1, -15), (-11, -12), (-15, -5), (-14, 4), (-6, 10), (4, 11)), COAT, 9, .05, .10)
    f.form(K((-9, -8), (-17, -9.4), (-27, -7), (-36, -1), (-42, 9, 1), (-35, 6), (-24, 4.4), (-10, 5.6), (-7, 0)), BEAK, 5, .10); f.stroke(K((-10, 4), (-24, 3), (-35, 5), (-40, 8)), BEAK[0], .6); f.stroke(K((-13, -6.4), (-24, -5), (-33, 0)), BEAK[4], .6)
    f.form(K((-8, -8), (-17, -8, 1), (-13, -5), (-19, -3.4, 1), (-12, -1), (-7, 1)), COAT, 2, .12); q = K((-20.4, -3))[0]; f.flat(np.hypot((X - q[0]) / 1.6, Y - q[1]) < .9, BEAK[0])
    for u, v, w_, k in ((-11.6, -3.6, 2.7, 1), (-1.6, -2.6, 4.4, -1)):
        q, a, d = K((u, v), (u + 1, v), (u, v + 1)); dx, dy = X - q[0], Y - q[1]; up, la = dx * (d[0] - q[0]) + dy * (d[1] - q[1]), dx * (a[0] - q[0]) + dy * (a[1] - q[1])
        if k < 0: g = np.hypot(la, up) / (w_ + 1.6); f.flat(np.abs(g - .92) < .14, GOLD[2]); f.flat((np.abs(g - .92) < .14) & (up < -1) & (la < 1), GOLD[3])
        e = np.hypot(la, up) < w_; f.flat(e & h, COAT[0]); lid = up > w_ * (1 - 2 * min(1, p['eyes'])) + k * la * .30 * p['brow']
        if p['eyes'] > .06: f.glow(np.where(e & lid & h, .30 + .26 * (1 - np.hypot(la + .6, up - .6) / w_), 0), LAMP); f.flat(e & lid & h & (np.hypot(la + 1., up - .5) < (1.35 if k < 0 else 1.)), COAT[0])
        else: f.stroke(K((u - w_ * .8, v), (u, v + 1.6), (u + w_ * .8, v)), COAT[3], .7)
    f.stroke(K((3, -1), (6, 5), (4, 11), (9, 16)), GOLD[2], .5)
    vx, vy, va = p['visor']; cv, sv = math.cos(va), math.sin(va); V = lambda *L: K(*[(vx + u * cv - (v + 10) * sv, -10 + vy + u * sv + (v + 10) * cv) + tuple(z) for u, v, *z in L])       # the green shade of all who have ever done accounts
    f.limb(V((-9, -11), (2, -9.6), (13.6, -4)), (1.7, 1.6, 1.4), VISOR, -.16, n=30); f.form(V((3, -10.6), (-3, -14.4), (-13, -14.4), (-25, -10.6), (-33, -4, 1), (-24, -5.4), (-13, -7.4), (-2, -8, 1)), VISOR, 4, .10); f.stroke(V((-31, -4.8), (-23, -6.6), (-12, -8.6), (-1, -8.8)), VISOR[3], .7); f.stroke(V((-24, -9.4), (-13, -12.4), (-5, -12.6)), VISOR[3], .6); f.stroke(V((-26, -8), (-14, -10.4), (0, -10.4)), VISOR[1], .5)
    if p['stuck'] is None: quill(f, G((p['n'][1][0] - 1, p['n'][1][1] - 1)), p['q'] + p['rot'])
    wing((15, -59), p['n'], .07)
    if p['stuck'] is not None: x, y, a = p['stuck']; quill(f, C((x, y))[0], a)
    if p['text'] > 0: letters(f, p)
    for x, y, a in p['loose']:                                    # a feather is a feather, even when it falls
        x, y = CX + x, min(GROUND - 1.5, GROUND + y); c, s = math.cos(a), math.sin(a); Q = lambda *L: [(x + u * c - v * s, min(GROUND, y + u * s + v * c)) + tuple(z) for u, v, *z in L]; f.form(Q((-7, 0, 1), (-2, -2.6), (5, -2), (8, 0, 1), (4, 1.8), (-2, 2)), COAT, 2, .1); f.stroke(Q((-7, 0), (6, 0)), COAT[3], .5)
    f.p = p; return f
def quill(f, o, a):                                               # white, from a goose who signed without reading
    c, s = math.cos(a), math.sin(a); Q = lambda *L: [(o[0] + u * c - v * s, min(GROUND, o[1] + u * s + v * c)) + tuple(z) for u, v, *z in L]
    f.limb(Q((-13, 0), (-5, 0), (8, 0)), (.6, 1.1, 1.1), PAPER, .1, n=20); f.form(Q((4, 0), (8, -4.4), (18, -6), (28, -4.6), (36, -1, 1), (30, 3), (25, 3.4), (22, 5.4, 1), (18, 3.8), (10, 4)), WAX_, 3, .10); f.stroke(Q((2, 0), (18, -.8), (33, -1)), WAX_[3], .5); f.stroke(Q((12, -1), (15, -4.4)), WAX_[1], .45); f.stroke(Q((20, -1.2), (23, -4.4)), WAX_[1], .45)
def deed(f, p, C):                                                # the deed: the longer the better
    S = C(*p['sc']); n = 26; L = [curve(S, k / (n - 1)) for k in range(n)]; w = 9.5
    m = f.form([(q[0] - w, q[1] - 1.2) for q in L] + [(q[0] + w, q[1] + 1.2) for q in L[::-1]], PAPER, 4, .20, .06, soft=False) if L[-1][1] - L[0][1] > 6 else f.form([(q[0], q[1] - 2) for q in L] + [(q[0], q[1] + 2) for q in L[::-1]], PAPER, 2, .2, soft=False)
    for k in range(3, n - 4, 2): q, z = L[k], 2.4 * ((k * 5) % 3); f.stroke([(q[0] - w + 3, q[1] - .4), (q[0] + w - 3 - z, q[1] + .4)], PAPER[1], .5, m)
    e = L[-1]; f.form([(e[0] - w - 1, e[1] - 2.6), (e[0], e[1] - 3.4), (e[0] + w + 1, e[1] - 1.8), (e[0] + w + 1.6, e[1] + 1.4), (e[0], e[1] + 3), (e[0] - w - 1, e[1] + 2.2)], PAPER, 3, .12); f.stroke([(e[0] - w, e[1]), (e[0] + w, e[1] + .4)], PAPER[1], .5)
    q = curve(S, .70); f.form([(q[0] + 3, q[1]), (q[0] + 1, q[1] + 8), (q[0] + 4, q[1] + 6), (q[0] + 7, q[1] + 8.4), (q[0] + 6.4, q[1])], WAX_, 2, -.1); f.orb(q[0] + 4.6, q[1], 3.7, 3.4, WAX_, .1); f.flat(np.hypot(X - q[0] - 4.6, Y - q[1]) < 1.1, WAX_[1])
GLYPH = [('.##.', '#...', '.##.', '...#', '.##.'), ('#..#', '..#.', '.#..', '#..#', '....'), ('####', '#.#.', '###.', '..#.', '..#.'), ('.##.', '#..#', '####', '#..#', '#..#'), ('###.', '#...', '##..', '#...', '###.'), ('#..#', '##.#', '#.##', '#..#', '#..#'), ('.#..', '##..', '.#..', '.#..', '###.')]
def letters(f, p):                                                # the small print comes off the paper in lines and goes for you
    k = p['text']; hot = np.zeros((H, W)); s, l = f.solid.copy(), f.lit.copy()
    for r in range(4):
        for j in range(8):
            u = k * 1.75 - j * .115 - r * .10
            if not 0 < u < 1: continue
            x = int(CX - 52 - 74 * u); y = int(GROUND - 84 + r * 15 + 7 * math.sin(u * 5.5 + r * 1.3) - 5 * u); h = .52 if (j + r) % 3 else .36
            if j in (3, 6) and r % 2: continue
            h = h if .06 < u < .9 else .22
            for v, row in enumerate(GLYPH[(j * 3 + r * 5) % 7]):
                for q, c in enumerate(row):
                    if c == '#' and 0 <= y + v < H and 0 <= x + q < W: hot[y + v, x + q] = h
    f.glow(hot, LAMP); f.lit = np.where(s, l, f.lit)
def seal(f, x, y, R, k, a=0.):                                   # what his beak leaves: signed, stamped and yours to pay
    dx, dy = X - CX - x, Y - GROUND - y; d, an = np.hypot(dx, dy) / R, np.arctan2(dy, dx) + a; g = np.where(d < .92 + .10 * np.cos(an * 9), .24, 0); g = np.where((np.abs(d - .74) < .08), .5, g); g = np.where((d < .60) & (np.abs(np.sin(an * 2.5)) * .34 + .22 > d), .5, g); f.glow(g * k * (~f.solid), WAX_)
def idle(i):
    t, b, l, l2, l3 = sway(i); a = {13: .4, 14: .9, 15: 1., 16: 1., 17: .9, 18: .4}.get(i, 0.); w = 1 - a; z = tau * 6 * t                     # scratch, scratch, scratch; then he lifts his head, takes note of your face, and goes on
    return figure(o=(.2 * l, -5 - .7 * b), hd=(-13 + .4 * math.sin(z) * w + 1.6 * a, -75 - .5 * l2 + .5 * math.sin(z * .5) * w - 2. * a, .04 + .03 * math.sin(z * .5) * w - .02 * a), n=((18, -35 - .4 * b), (-22 + 2.2 * math.sin(z) * w + 3 * a, -34 + 1.2 * math.cos(z) * w - 2 * a), 2.6, 1.25 + .04 * l3, 8., 15. + .6 * l3), q=-1.42 + .16 * math.sin(z - .6) * w + .1 * a, m=((-20, -50), (-29 + .3 * l2, -58 - .5 * b), 3.4, 2.2, 7., 11.),
        sc=((-32 + .3 * l2, -61.5 - 1. * b), (-33 + .6 * l2, -45), (-31 + .8 * l3, -28), (-34 + .4 * l3, -11), (-43, -4)), eyes={7: .4, 8: .05, 9: .45}.get(i, .75 + .15 * a), brow=.4 + .5 * a, ruff=.10 * b + .35 * a, tail=.8 * l3 + (-3 if i in (4, 21) else 0))
FLOP = ((-28., -36.), (-35., -31.), (-32., -21.), (-35., -11.), (-43., -4.)); UPW = dict(n=((30., -60.), (42., -80.), -.9, .5, 26., 22.), m=((8., -72.), (22., -92.), -1.2, -.1, 22., 20.))
AT = steps(BASE, None, dict(o=(2, -5), hd=(-10, -78, .12), brow=.9, eyes=.85, n=((22, -42), (-10, -46), 2.2, 1.3, 10., 16.), q=-1.2, ruff=.5), dict(UPW, o=(5, -4), rot=.12, hd=(-5, -79, .26), brow=1.1, q=-.7, ruff=.9, sc=FLOP, tail=4), dict(o=(9, 0), rot=.22, hd=(0, -77, .34), jaw=.2, n=((32, -62), (47, -80), -.7, .7, 28., 24.), m=((14, -74), (32, -92), -1., .1, 24., 21.), tail=6),
    dict(o=(-26, -20), rot=-.42, hd=(-24, -72, .30), jaw=.5, eyes=1., n=((28, -68), (46, -84), -.5, .6, 30., 24.), m=((8, -76), (24, -98), -1.1, .0, 26., 22.), f1=(-2, -36), f2=(8, -35), tail=-3, ruff=.3, q=-.3), dict(o=(-46, -10), rot=-.38, hd=(-30, -64, .16), jaw=0., brow=1.3, n=((26, -70), (40, -92), -.9, .5, 30., 24.), m=((4, -76), (12, -102), -1.5, -.2, 26., 22.), f1=(-24, -28), f2=(-12, -28), tail=-6, ruff=.8), dict(o=(-44, -11), hd=(-28, -65, .10), eyes=.6, n=((28, -66), (46, -82), -.6, .6, 28., 24.), m=((6, -74), (20, -98), -1.2, .0, 25., 22.), tail=-3),
    dict(o=(-24, -22), rot=.06, hd=(-15, -76, .10), brow=.6, eyes=.75, n=((32, -48), (44, -30), 1.3, 1.4, 22., 20.), m=((-18, -48), (-32, -32), 1.9, 1.6, 20., 17.), f1=(-22, -33), f2=(-10, -31), tail=5, ruff=.2, q=.6), dict(o=(-3, -6), rot=-.04, hd=(-12, -76, .06), n=((28, -46), (24, -30), 1.7, 1.2, 14., 18.), m=((-17, -52), (-26, -46), 2.6, 1.9, 10., 14.), f1=BASE['f1'], f2=BASE['f2'], tail=0, q=-.6, sc=((-30, -47), (-34, -38), (-31, -24), (-34, -11), (-43, -4))), dict(new=1, ruff=.4, brow=.7, hd=(-12, -76, .04), n=((20, -37), (-14, -38), 2.5, 1.25, 8., 15.), q=-1.2))
def attack(i):
    f = idle(0) if i == 0 else figure(**{**AT[i], 'loose': {4: ((26, -60, .3),), 5: ((22, -44, .8), (-10, -96, -.4)), 6: ((26, -30, 1.4), (-6, -84, .2)), 7: ((22, -26, 2.), (-12, -66, .7)), 8: ((-8, -50, 1.3),)}.get(i, ())}); s, l = f.solid.copy(), f.lit.copy()
    if i == 4: [sweep(f, CX - 20, GROUND - 40, 74 - 7 * k, 5.4, 3.9, 3.2, .8, VEST[1:]) for k in range(3)]
    if i == 5: f.glow(blast(CX - 118, GROUND - 48, 22, 1., 4, 1.), HEXED)
    if i in (6, 7): seal(f, -121, -50 - 3 * (i - 6), 18 if i == 6 else 16, 1. if i == 6 else .7, .2 * i)
    f.lit = np.where(s, l, f.lit); return f
LONG = dict(sc=((-45., -92.), (-47., -68.), (-43., -42.), (-46., -17.), (-60., -4.)), m=((-22., -64.), (-40., -87.), 3.8, 2.2, 7., 14.), hd=(-4., -77., .02))
CT = steps(BASE, None, dict(hd=(-11, -78, .0), eyes=.9, brow=.7, ruff=.3, n=((19, -37), (-16, -38), 2.5, 1.25, 8., 15.), q=-1.2), dict(hd=(-8, -78, .08), m=((-22, -55), (-34, -70), 3.6, 2.2, 7., 12.), sc=((-38, -73), (-39, -52), (-36, -32), (-39, -13), (-50, -4)), jaw=.3), dict(LONG, n=((24, -44), (-2, -52), 2.3, 1.3, 9., 16.), q=-.9, jaw=.7, ruff=.6, brow=1.), dict(text=.24, jaw=.3, eyes=1.), dict(text=.46, jaw=1., hd=(-5, -78, .06), sc=((-45, -93), (-49, -68), (-42, -42), (-47, -17), (-60, -4))), dict(text=.68, jaw=.4, hd=(-4, -77, -.02), sc=((-45, -92), (-46, -68), (-45, -42), (-45, -17), (-60, -4))), dict(text=.90, jaw=1., hd=(-5, -78, .07), sc=((-45, -93), (-49, -68), (-42, -42), (-47, -17), (-60, -4))), dict(text=1.12, jaw=.3, hd=(-5, -77, .0)), dict(text=0., jaw=0., eyes=.6, hd=(-8, -77, .04), m=((-22, -55), (-34, -69), 3.6, 2.2, 7., 12.), sc=((-38, -72), (-37, -52), (-38, -32), (-38, -13), (-49, -4)), ruff=.2, brow=.6, n=((20, -38), (-12, -40), 2.5, 1.25, 8., 15.), q=-1.1), dict(new=1, hd=(-12, -76, .05), n=((18, -36), (-18, -36), 2.6, 1.25, 8., 15.), q=-1.3, brow=.6), None)
def cast(i): return idle(0) if i in (0, 11) else figure(**CT[i])
HT = steps(BASE, dict(o=(8, -7), rot=.20, hd=(-9, -78, .42), jaw=1.1, eyes=1., brow=-.9, ruff=1.2, visor=(3, -8, .35), n=((30, -52), (38, -72), -.8, .6, 20., 20.), m=((-18, -66), (-36, -80), -2.4, 2.4, 18., 14.), q=-.3, sc=((-30, -52), (-38, -40), (-30, -25), (-36, -11), (-45, -4)), stack=(0, 2, 4), f1=(4, -22), f2=(16, -23), tail=5, loose=((-26, -84, .4), (34, -92, 1.))), dict(o=(12, -9), rot=.30, hd=(-7, -79, .52), eyes=.15, visor=(6, -15, .6), n=((32, -56), (44, -76), -.7, .6, 22., 20.), m=((-16, -68), (-32, -86), -2.2, 2.6, 19., 14.), sc=((-28, -44), (-38, -35), (-30, -23), (-37, -11), (-46, -4)), stack=(0, 3, 6), loose=((-34, -92, .9), (42, -100, 1.6), (-4, -108, .2))), dict(o=(7, -5), rot=.12, hd=(-11, -77, .2), jaw=.5, eyes=.5, ruff=.9, visor=(3, -6, .3), n=((28, -46), (24, -32), 1.7, 1.2, 14., 18.), m=((-18, -56), (-30, -58), 3., 2.1, 10., 13.), stack=(0, 2, 4), loose=((-42, -76, 1.5), (46, -80, 2.4), (-8, -96, .8))), dict(o=(3, -4), rot=.03, hd=(-13, -75, .02), jaw=.1, eyes=.6, brow=1., ruff=.7, visor=(1, 0, .12), n=((21, -38), (-8, -38), 2.4, 1.3, 9., 16.), q=-1., sc=((-31, -56), (-35, -42), (-31, -27), (-35, -11), (-44, -4)), f1=BASE['f1'], f2=BASE['f2'], stack=(0, 1, 2), tail=1, loose=((-46, -50, 2.2), (44, -48, 3.), (-12, -72, 1.4))), dict(new=1, hd=(-13, -74, .04), brow=1.1, ruff=.4, visor=(0, 0, .05), loose=((-48, -22, 2.8), (46, -18, 3.4), (-60, -44, 2.))), dict(new=1, brow=.8, ruff=.2, loose=((-50, -1, 3.1), (47, -1, 3.2), (-62, -14, 2.6))), None)
def hurt(i): return idle(0) if i == 6 else figure(**HT[i])
DT = steps(BASE, dict(HT[0]), dict(HT[1]), dict(HT[2], eyes=.9), dict(new=1, hd=(-14, -72, .0), eyes=.5, brow=-.7, ruff=.1, visor=(0, 1, .1), n=((20, -38), (-14, -42), 2.5, 1.3, 9., 16.), q=-1.2), dict(o=(-1, -3), hd=(-17, -68, -.06), eyes=.4, n=((16, -32), (-26, -26), 2.7, 1.25, 8., 14.), q=-1.5), dict(o=(1, -5), rot=.10, hd=(-12, -76, .16), jaw=.3, eyes=.8, brow=-1., n=((20, -40), (-6, -50), 2.4, 1.3, 9., 16.), q=-1.1), dict(o=(5, -5), rot=.42, hd=(-9, -79, .2), jaw=.6, eyes=1., visor=(1, -3, .1), n=((28, -46), (30, -30), 1.4, 1.2, 14., 16.), stuck=(-34, -74, .2), m=((-18, -58), (-30, -66), 3.4, 2.4, 9., 12.), sc=((-31, -52), (-36, -40), (-31, -26), (-35, -11), (-44, -4)), f1=(-2, -26), f2=(9, -23), tail=3), dict(o=(2, 1), rot=1.0, hd=(4, -80, .1), eyes=.9, n=((26, -48), (32, -34), .6, .6, 15., 16.), m=((-12, -60), (-22, -68), 3.6, 2.6, 9., 12.), stuck=(-52, -52, -.6), sc=FLOP, f1=(-20, -46), f2=(-12, -42), stack=(0, 1, 3), loose=((36, -78, .5), (-6, -86, 1.4))), dict(o=(-9, 9), rot=1.50, hd=(12, -77, -.05), jaw=.7, eyes=.4, visor=(0, 1, .2), n=((23, -46), (27, -33), .1, .0, 13., 14.), m=((-6, -58), (-14, -50), 2., 1.9, 8., 10.), stuck=(-63, -14, -1.35), f1=(-34, -57), f2=(-26, -60), stack=(0, 2, 5), loose=((44, -52, 1.2), (-14, -72, 2.2), (6, -92, .3))), dict(o=(-9, 10), hd=(13, -77, -.12), jaw=.3, eyes=.15, visor=(-2, 5, -.1), stuck=(-63, -12.4, -1.25), f1=(-33, -54), f2=(-25, -58), loose=((50, -26, 2.), (-18, -58, 2.9), (10, -70, 1.))), dict(eyes=0., visor=(-3, 6, -.12), jaw=0., f1=(-33, -52), f2=(-25, -56), loose=((52, -1, 3.1), (-20, -52, 3.3), (12, -56, 1.7))))
def death(i):
    f = figure(**DT[min(i, len(DT) - 1)])
    if i == 8: dust(f, CX + 6, GROUND - 14, 9, 40, .9, 4)
    f.gone = {11: .10, 12: .27, 13: .47, 14: .68, 15: .90, 16: 9}.get(i, 0); return f
CLIPS = dict(idle=(idle, 24), attack=(attack, 10), cast=(cast, 12), hurt=(hurt, 7), death=(death, 17)); STRIKES = dict(attack=[5]); VOICE, LIGHT, BITS = 'crow', LAMP, COAT
