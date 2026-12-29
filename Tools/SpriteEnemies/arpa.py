"""Arpa Encantada: somebody carved a swan to hold the strings. The swan learned the song, and that a string pulled hard enough is a whip."""
import kit; CANVAS = (288, 170, 176, 146); kit.canvas(*CANVAS)
from kit import *
LAPIS = ramp('0e1038', '20307c', '3a5cba', '6e9ce6', 'b8dcfa'); IVORY = ramp('4c3a5a', '9c8494', 'd6c4b4', 'f6ead2', 'fffdf2'); GILT = ramp('3c1a10', '8c5018', 'd49428', 'f8d060', 'fff6bc'); SPRUCE = ramp('5e3420', 'b0703c', 'e8b874', 'fae0a8'); GUT = ramp('6a5a78', 'd8ccb4', 'fffbe4', 'ffffff'); RED = ramp('5c0c24', 'c42c3c', 'ff7c68'); VOID = ramp('07060f', '18122c'); SONG = ramp('123a6c', '2a86c4', '72dcec', 'e8ffff')
PALETTE = LAPIS + IVORY + GILT + SPRUCE + GUT + RED + VOID
NS = 9                                                              # its strings
#  nk: its neck, from the breast to the nape, written point by point; hr: the turn of the head; bk: how open the bill; lid 0..1; wa: how the wing swings on its root, wc: how much it curls; vib: how the strings tremble (one number each); cut: which strings have gone; ft: near foot, far foot; hit: the string that sounds; tail: how it fans
BASE = dict(x=0., y=0., lean=0., sq=1., wide=1., nk=((-18., -28.), (-30., -38.), (-29., -53.), (-21., -66.), (-22., -80.), (-32., -86.)), hr=0., bk=.08, lid=.28, brow=.4, look=0., wa=0., wc=0., vib=(0.,) * NS, lit=(0.,) * NS, cut=(), ft=((0., 0.), (0., 0.)), tail=0., crown=0.)
def figure(**kw):
    p = dict(BASE); p.update(kw); f = Fig(); at = bend(p['x'], p['y'], p['lean'], p['sq'], p['wide'], tall=84); P = lambda *L: [at(q) for q in L]; fl = bend(p['x']); ROOT = (30, -31)
    # webbed feet of bronze, the pedals of the thing
    def foot(hx_, d, lo):
        a = P((hx_, -14))[0]; b = fl((hx_ - 1 + d[0], -3.4 + d[1])); f.limb([a, ((a[0] + b[0]) / 2 + 2, (a[1] + b[1]) / 2), b], (2.8, 2., 2.2), GILT, lo, n=16); F = lambda *L: [fl((hx_ + d[0] + u, d[1] + v)) for u, v in L]
        m = f.form(F((3, -3.4), (4.6, .4), (-3, .6), (-7, -.4), (-11, .6), (-13.6, -.6), (-9, -3.4), (-2, -5)), GILT, 3, lo + .04); [f.stroke(F((0, -3.6), (u, 0)), GILT[0], .5, m) for u in (-4.6, -9)]
    foot(14, p['ft'][1], -.26)
    # the wing: it is what stretches the strings
    W0 = [(30, -31), (37, -45), (36, -60), (25, -72), (8, -76.4), (-9, -72)]; wc = p['wc']; W1 = []
    for k, q in enumerate(W0): W1.append(about(ROOT, p['wa'] + wc * k / 5.)(q))
    wing = lambda t: tuple(curve(W1, t)); n_ = lambda t: (lambda a, b: ((b[1] - a[1]) * -1 / max(.1, math.dist(a, b)), (b[0] - a[0]) / max(.1, math.dist(a, b))))(wing(max(0, t - .03)), wing(min(1, t + .03)))
    for row, (N_, L0, lo) in enumerate(((9, 25, -.12), (8, 15.5, .08))):
        for k in range(N_):
            t = .02 + (k + .3 * row) * .94 / N_; o = wing(t); n = n_(t); g = (wing(min(1, t + .04))[0] - wing(max(0, t - .04))[0], wing(min(1, t + .04))[1] - wing(max(0, t - .04))[1]); z = math.hypot(*g) or 1; g = (g[0] / z, g[1] / z); h = L0 * (1.12 - .62 * t); d = (n[0] * .60 - g[0] * .80, n[1] * .60 - g[1] * .80); c = (-d[1], d[0]); q = lambda u, v: (o[0] + d[0] * u + c[0] * v, o[1] + d[1] * u + c[1] * v)
            f.form(P(q(-2, -3.6), q(h * .5, -4.8), q(h * .84, -3.6), q(h, -.4) + (1,), q(h * .74, 3.6), q(-2, 3.8)), LAPIS, 3.4, lo - .03 * (k % 2)); f.stroke(P(q(0, 0), q(h * .8, .2)), GILT[2] if row else LAPIS[1], .5)
    # the body: a soundbox with the shape of what it would rather be
    for k, (a, L) in enumerate(((-.62, 22), (-.30, 23), (.02, 19))): a -= p['tail'] * (1.4 - k) * .5; o = (30, -26); d = (math.cos(a), math.sin(a)); c = (-d[1], d[0]); f.form(P(*[(o[0] + d[0] * u + c[0] * v, o[1] + d[1] * u + c[1] * v) for u, v in ((0, -5), (L * .6, -5), (L, -1), (L * .7, 4), (0, 5))]), LAPIS, 4, -.10 + .05 * k)
    # the strings
    for k in range(NS):
        t = .30 + .70 * k / (NS - 1); a = wing(t); n = n_(t); a = (a[0] - n[0] * 3.4, a[1] - n[1] * 3.4); u = 25 - k * 4.7; b = (u, -30.4 + .9 * math.sin((u + 14) / 40 * math.pi)); A, B = P(a, b)
        if k in p['cut']:                                          # one that has gone: it curls at both ends
            f.limb([A, (A[0] + 1.6, A[1] + 6), (A[0] + 5, A[1] + 9), (A[0] + 6.4, A[1] + 5)], (.7, .7, .6, .5), GUT, .1, n=20); f.limb([B, (B[0] - 1.4, B[1] - 6), (B[0] - 5, B[1] - 8), (B[0] - 5, B[1] - 4)], (.7, .7, .6, .5), GUT, .1, n=20); continue
        v = p['vib'][k]; q = [(A[0] + (B[0] - A[0]) * j / 6 + v * math.sin(math.pi * j / 3 * (1 if abs(v) < 2.4 else .5)), A[1] + (B[1] - A[1]) * j / 6) for j in range(7)]; m = f.limb(q, (.62, .62), RED if k in (2, 6) else GUT, .3, n=60)[0]; f.norim |= m | np.roll(m, -1, 1)
        if p['lit'][k] > .05: f.glow(tube(q, (.75, .75), 60)[0] * p['lit'][k], SONG)
    # the bone of the wing, gilded, with a pin for each string
    m = f.limb(P(*W1), (5.4, 5.6, 5.4, 5., 4.4, 3.2), LAPIS, .06, n=70)[0]; f.stroke(P(*[(wing(t)[0] - n_(t)[0] * 3.4, wing(t)[1] - n_(t)[1] * 3.4) for t in np.linspace(.05, 1, 12)]), GILT[2], 1.1, m, 80); f.stroke(P(*[(wing(t)[0] + n_(t)[0] * 2.6, wing(t)[1] + n_(t)[1] * 2.6) for t in np.linspace(.05, .96, 12)]), LAPIS[4], .5, m, 80)
    for k in range(NS): t = .30 + .70 * k / (NS - 1); q = P((wing(t)[0] - n_(t)[0] * .8, wing(t)[1] - n_(t)[1] * .8))[0]; f.flat(np.hypot(X - q[0], Y - q[1]) < 1.15, GILT[3]); f.flat((np.abs(X - q[0] - .8) < .6) & (np.abs(Y - q[1] - .9) < .6), GILT[0])
    q = P(W1[-1])[0]; f.orb(q[0], q[1], 4.6, 4.4, GILT, .06); f.stroke([(q[0] + 2.4 * math.cos(a) * (1 - a / 9), q[1] + 2.4 * math.sin(a) * (1 - a / 9)) for a in np.linspace(0, 7, 14)], GILT[0], .55)
    B_ = [(-20, -37), (-27, -31), (-27, -22), (-18, -14), (-2, -10.6), (16, -12), (30, -20), (37, -31), (31, -33.6), (18, -30.6), (0, -29.4), (-12, -31)]; body = f.form(P(*B_), LAPIS, 10, .04, .10)
    top = f.form(P((-17, -33.4), (0, -31.8), (18, -32.8), (32, -35.4), (33, -31.6), (18, -28.6), (0, -27.4), (-17, -29)), SPRUCE, 2.4, .14); f.stroke(P((-15, -30.4), (0, -29), (18, -30.2), (31, -32.6)), SPRUCE[0], .5, top)
    f.stroke(P((-25, -24), (-17, -16.4), (-2, -13), (15, -14.4), (28, -21.6), (34, -29)), GILT[2], .8, body); f.stroke(P((-24, -25), (-17, -18), (-2, -14.6)), GILT[4], .4, body)
    for x, y, r in ((-8, -21.6, 3.6), (4.6, -20.6, 4.4), (17.4, -22.4, 3.6)): q = P((x, y))[0]; f.orb(q[0], q[1], r + 1.3, r + 1.1, GILT, .04); f.flat(np.hypot((X - q[0]) / r, (Y - q[1]) / (r * .9)) < 1, VOID[0]); [f.stroke([(q[0] - r * math.cos(a), q[1] - r * .9 * math.sin(a)), (q[0] + r * math.cos(a), q[1] + r * .9 * math.sin(a))], GILT[2], .45) for a in (0, tau / 6, tau / 3)]
    for x, y in ((-17, -25), (11.4, -16.4), (-2, -25.6), (25, -26.6)): q = P((x, y))[0]; f.flat(((np.abs(X - q[0]) < .6) & (np.abs(Y - q[1]) < 1.6)) | ((np.abs(Y - q[1]) < .6) & (np.abs(X - q[0]) < 1.6)), GILT[4])
    foot(-3, p['ft'][0], .04)
    # the neck is the pillar: ivory, with its rings of gold
    K = list(p['nk']); f.limb(P(*K), (8.4, 7., 5.6, 4.8, 4.6, 4.6), IVORY, .04, lambda t, d: .07 * np.sin(t * 60), n=90)
    for t in (.22, .86): a, b = curve(K, t), curve(K, t + .02); g = math.atan2(b[1] - a[1], b[0] - a[0]); w = np.interp(t, [0, .2, .4, .6, 1], [8.4, 7., 5.6, 4.8, 4.6]) + .5; f.limb(P((a[0] - w * math.sin(g), a[1] + w * math.cos(g)), (a[0] + w * math.sin(g), a[1] - w * math.cos(g))), (1.4, 1.5, 1.4), GILT, .06, n=14)
    for q, g in (((-31, -34), -2.25), ((-14, -34), -.95), ((-24, -34), -1.72)):          # a collar of gilded leaves where the neck grows from the box
        c, z = math.cos(g), math.sin(g); f.form(P(*[(q[0] + 5 - 10 * (g > -1.8) * 0 + u * c - v * z, q[1] + 6 + u * z + v * c) + tuple(e) for u, v, *e in ((-3, -3.6), (4, -4.4), (9.6, -2), (13, .6, 1), (9, 2.6), (3, 4), (-3, 3.4))]), GILT, 3, .06); f.stroke(P((q[0] + 5, q[1] + 6), (q[0] + 5 + 9 * c, q[1] + 6 + 9 * z)), GILT[0], .5)
    for j in range(5): t = .34 + j * .10; a = curve(K, t); f.stroke(P((a[0] + 1.6, a[1] - 1), (a[0] + 3.4, a[1] + 1.6)), IVORY[1], .5)
    # the head
    h = K[-1]; T = about(h, p['hr']); E = lambda *L: P(*[T((h[0] + x, h[1] + y)) for x, y in L]); bk = p['bk']; G = about((h[0] - 5, h[1] + 3), -.62 * bk); G2 = about((h[0] - 5, h[1] + 3), .30 * bk); LO = lambda *L: P(*[T(G((h[0] + x, h[1] + y))) for x, y in L]); UP = lambda *L: P(*[T(G2((h[0] + x, h[1] + y))) for x, y in L])
    if bk > .16: f.flat(poly(E((-3, 1)) + UP((-20, 4.6)) + LO((-18, 6), (-3, 7))), VOID[0]); f.form(LO((-5, 5), (-11, 3.4), (-16, 3.6), (-13, 6), (-5, 7)), RED, 2, .2)
    f.form(LO((-2, 3.4), (-10, 4.6), (-18, 5), (-19, 6.4), (-12, 8.2), (-3, 8)), GILT, 2.4, -.12); bk > .3 and [f.slab(LO((x - 1, 4.9), (x, 2.4), (x + 1, 4.9)), IVORY, .95) for x in (-15.6, -13, -10.4, -7.8)]
    f.form(E((-7, -2.4), (-5, -6.6), (1, -8.4), (7, -5.6), (8.6, 0), (6.4, 5.6), (0, 8), (-5, 6.4)), IVORY, 6, .08)
    f.form(UP((-4, -3), (-9, -1.4), (-15, 1.6), (-21.6, 3.2), (-23, 5.6), (-20, 5.8), (-12, 5), (-4, 4.8)), GILT, 3, .12); f.orb(*UP((-6.4, -3))[0][:2], 2.8, 2.5, VOID + [LAPIS[1], LAPIS[2]], .06); f.stroke(UP((-14.6, 2.4), (-12.6, 1.8)), VOID[0], .6); bk > .3 and [f.slab(UP((x - 1, 4.6), (x, 7.2), (x + 1, 4.6)), IVORY, .95) for x in (-17.6, -15, -12.4, -9.8, -7.2)]
    m = f.form(E((-5, -4.6), (1.6, -5.4), (5, -2.4), (2.4, 2), (-3.6, 2.4)), VOID + [LAPIS[0], LAPIS[1]], 3, -.2); q = E((-.4, -1.4))[0]; o = 1 - p['lid']
    f.eye(q[0], q[1], 3.7, 3.4, SONG, max(.05, o), -(.15 + .5 * p['brow']) + p['hr'], VOID[0], look=(-1 + p['look'], .4)); f.stroke(E((-4.4, -4.4 + 1.6 * p['brow']), (0, -5.2 + .4 * p['brow']), (4.6, -4.8 - .8 * p['brow'])), GILT[3], .8); f.form(E((-6, -4.6 + 2.2 * p['brow']), (-1, -6 + 1.4 * p['brow']), (6.6, -6.4 - .6 * p['brow']), (5.6, -4 - .4 * p['brow']), (-1, -3.6 + 1.2 * p['brow']), (-5.6, -2.8 + 2.2 * p['brow'])), GILT, 1.6, .16); f.stroke(E((3, -.6), (6, -2)), VOID[0], .6); f.stroke(E((2.6, .8), (6, .8)), VOID[0], .6)
    for x, y, a in ((-3.4, -7.6, 4), (1, -8.4, 6), (5.4, -7, 4)): z = p['crown']; f.slab(E((x - 2.6, y + 1.6), (x - .4 + z, y - a), (x + 2.6, y + 1.8)), GILT, .82); q = E((x - .4 + z, y - a))[0]; f.orb(q[0], q[1], 1.3, 1.3, RED, .3)
    f.stroke(E((-6, -6), (0, -8), (7, -5.4)), GILT[3], 1.1)
    f.gap = (P((-20, -50))[0][0], P((40, -50))[0][0]); f.top = P((wing(1.)[0] - n_(1.)[0] * 3.4, wing(1.)[1] - n_(1.)[1] * 3.4))[0]; f.p = p; return f
def ring_out(i, first, gap=2., amp=2.2, tau_=2.6, order=None):     # which strings sound at this moment, one after the other
    v, g = [], []
    for k in range(NS):
        d = i - first - gap * (order or list(range(NS - 1, -1, -1)))[k]; e = math.exp(-d / tau_) if d >= 0 else 0.; e = e if e > .06 else 0.; v.append(amp * e * (1 if int(d) % 2 == 0 else -1)); g.append(min(1., e * 1.1))
    return tuple(v), tuple(g)
def lash(f, L, k=1.):                                              # the string that let go, and the light it cuts the air with
    f.glow(tube(L, (.5, 1.6, 2.4, 3.2), 70)[0] * .42 * k * ~f.solid, SONG); m = f.limb(L, (.7, .8, .8, .7), GUT, .3, n=90)[0]; f.norim |= m | np.roll(m, -1, 1)
def lull(f, k, a=1.):                                              # the lullaby: five lines of wind, and what is written on them
    for n in range(4):
        y = -34 - 11 * n; q = [(CX - 118 + 14 * j, GROUND + y + (3.4 + n * .5) * math.sin(j * .62 - k * 1.1 + n * .5)) for j in range(16)]; e = tube(q, (.9, 1.1, 1.2, 1.1, .9), 110)[0]; f.glow(np.where(e & ~f.solid & ((X < f.gap[0]) | (X > f.gap[1])), a * (.78 - .10 * n) * (.45 + .55 * np.clip((X - CX + 120 - 6 * n) / 60, 0, 1)), 0), SONG)
    for n, (x, y) in enumerate(((-78, -50), (-104, -72), (-62, -92), (56, -88))):
        x, y = CX + x - 3 * k, GROUND + y - 2.4 * k + 2 * math.sin(k + n)
        if n % 2: f.glow(np.where(((np.abs(X - x) < .7) & (np.abs(Y - y) < 3.4)) | ((np.abs(Y - y) < .7) & (np.abs(X - x) < 3.4)) | (np.abs(X - x) + np.abs(Y - y) < 1.8), a * .95, 0) * ~f.solid, SONG)
        else: f.glow(np.where((np.hypot(X - x, Y - y) < 6) & (np.hypot(X - x - 2.8, Y - y + 1.4) > 5), a * .95, 0) * ~f.solid, SONG)
def down(f, k, L=((16, -84, .5), (30, -70, 2.), (-4, -88, 1.2))):   # a feather that has come unstuck
    for x, y, a in L: c = (CX + x + 9 * k + 5 * math.sin(k * 3 + a), min(GROUND - 2, GROUND + y + 26 * k)); a = a + 1.4 * math.sin(k * 3 + a); d = (math.cos(a), math.sin(a)); f.form([(c[0] + d[0] * u - d[1] * v, c[1] + d[1] * u + d[0] * v) for u, v in ((-6, 0), (-1, -2.6), (5, -1.6), (7, 0), (3, 2.4), (-2, 2))], LAPIS, 2, .12)
def idle(i):
    t, b, l, l2, l3 = sway(i); v, g = ring_out(i, 3, 1.4); tp = {5: 1., 6: 2.6, 7: 1.4, 11: 1., 12: 2.6, 13: 1.4, 17: 1., 18: 2.6, 19: 1.4}.get(i, 0.)
    return figure(sq=1 + .012 * b, lean=1.2 * l, nk=((-18, -28), (-30 - .4 * l, -38), (-29 - 1. * l2, -53 - .3 * b), (-21 - 1.2 * l2, -66 - .5 * b), (-22 - .2 * l3, -80 - .7 * b), (-32 + 1.8 * l3, -86 - .8 * b + .6 * l3)), hr=.07 * l3, bk=.08 + .10 * max(0, l2), wa=.022 * l2, wc=.03 * l3, vib=v, lit=g, tail=.14 * l3, ft=((0, -tp), (0, 0)), lid={20: .6, 21: 1., 22: .6}.get(i, .28), look=1.6 if 9 < i < 16 else 0.)
Z = idle(0).p; O = (0.,) * NS
JAR = (1.6, -2., 2.2, -1.6, 2.4, -2.2, 1.8, -2.4, 2.)
AT = steps(Z, None, dict(sq=.97, wide=1.02, lean=4, nk=((-18, -28), (-29, -39), (-25, -53), (-15, -63), (-15, -76), (-25, -82)), hr=-.08, wa=.06, wc=.05, brow=.7, lit=(0, 0, 0, 0, 0, 0, 0, .3, .5)), dict(sq=.92, wide=1.05, lean=8, nk=((-18, -28), (-28, -40), (-21, -52), (-9, -59), (-8, -71), (-18, -78)), hr=-.16, wa=.13, wc=.10, brow=1., bk=.0, lit=(0, 0, 0, 0, .2, .3, .4, .6, .8), tail=-.3), dict(sq=.96, wide=1.02, lean=12, x=5, nk=((-18, -28), (-27, -41), (-18, -52), (-4, -57), (1, -68), (-8, -76)), hr=-.26, wa=.20, wc=.14, brow=1.3, bk=.2, vib=(0, 0, 0, .8, -.8, 1., -1., 1.2, 0), lit=(0, 0, .2, .3, .5, .6, .7, .8, 1.), ft=((-5, -5), (0, 0)), lid=.15),
    dict(sq=1.04, wide=.99, lean=-6, x=-16, y=9, nk=((-19, -28), (-34, -37), (-40, -50), (-39, -63), (-46, -72), (-58, -73)), hr=.02, wa=-.06, wc=-.06, bk=.7, cut=(8,), vib=JAR, lit=(.3,) * NS, ft=((-10, -14), (6, -6)), tail=.5, lid=.05), dict(sq=.94, wide=1.05, lean=-9, x=-27, y=0, nk=((-20, -27), (-36, -31), (-50, -38), (-60, -46), (-71, -49), (-82, -45)), hr=-.12, wa=-.16, wc=-.10, bk=1., brow=1.5, lid=.0, vib=tuple(-1.2 * v for v in JAR), lit=(.5,) * NS, ft=((-9, 0), (8, -3)), tail=.8), dict(sq=.95, wide=1.04, lean=-8, nk=((-20, -27), (-35, -31), (-49, -36), (-60, -41), (-71, -42), (-81, -36)), hr=-.04, bk=.7, wa=-.11, wc=-.05, vib=tuple(.7 * v for v in JAR), lit=(.3,) * NS, ft=((-8, 0), (6, 0)), tail=.2),
    dict(sq=1.01, wide=1., lean=-2, x=-20, y=3, nk=((-19, -28), (-33, -36), (-38, -48), (-35, -61), (-39, -72), (-50, -75)), hr=0., bk=.35, wa=.0, wc=.02, brow=.9, lid=.2, vib=tuple(-.4 * v for v in JAR), lit=O, ft=((-3, -5), (2, 0)), tail=-.3), dict(sq=.98, x=-10, y=0, lean=2, nk=((-18, -28), (-31, -38), (-30, -53), (-22, -65), (-23, -78), (-33, -84)), bk=.15, wa=.04, cut=(), vib=O[:8] + (1.4,), lit=O[:8] + (.9,), brow=.6, ft=((0, 0), (0, -4)), tail=-.1), dict(sq=1., x=-3, lean=1, bk=.08, wa=.01, vib=O[:8] + (-.8,), lit=O[:8] + (.4,), brow=.4, lid=.28, ft=((0, -2), (0, 0)), tail=0.))
def attack(i):
    f = idle(0) if i == 0 else figure(**AT[i])
    if i == 4: a = f.top; lash(f, [a, (a[0] - 6, a[1] - 20), (a[0] + 14, a[1] - 38), (a[0] + 46, a[1] - 34), (a[0] + 62, a[1] - 18), (a[0] + 54, a[1] - 10)])
    if i == 5:
        a = f.top; lash(f, [a, (a[0] - 14, a[1] - 26), (a[0] - 48, a[1] - 30), (a[0] - 82, a[1] - 4), (CX - 138, GROUND - 44)]); f.glow(blast(CX - 137, GROUND - 43, 14, 1.1, 5) * ~f.solid, SONG); sparks(f, [(CX - 136 + math.cos(j * .85 + .4) * (18 + 6 * (j % 3)), GROUND - 43 + math.sin(j * .85 + .4) * (17 + 5 * (j % 2)), 1.1) for j in range(8)], SONG); dust(f, CX - 22, GROUND - 1, 7, 26, .8, 4)
    if i == 6: a = f.top; lash(f, [a, (a[0] - 26, a[1] - 26), (a[0] - 66, a[1] - 24), (CX - 138, GROUND - 48), (CX - 148, GROUND - 16), (CX - 140, GROUND - 5)], .7); sparks(f, [(CX - 136 + math.cos(j * .85 + .4) * (26 + 6 * (j % 3)), GROUND - 41 + math.sin(j * .85 + .4) * 24, .8) for j in range(8)], SONG)
    if i == 7: a = f.top; lash(f, [a, (a[0] - 8, a[1] + 14), (a[0] - 4, a[1] + 34), (a[0] - 14, a[1] + 46)], .6)
    return f
def play(i, a): v, g = ring_out(i, 2, .55, 2.4, 2.2); return dict(vib=v, lit=tuple(min(1., x * a) for x in g))
CT = steps(Z, None, dict(sq=.99, lid=.55, brow=0., nk=((-18, -28), (-31, -38), (-32, -52), (-26, -65), (-28, -77), (-38, -80)), hr=-.12, wc=-.05), dict(sq=.97, wide=1.02, lid=.85, nk=((-18, -28), (-32, -37), (-36, -50), (-32, -62), (-34, -72), (-44, -73)), hr=-.26, wc=-.12, tail=.2), dict(sq=1., wide=1., lean=-1, lid=1., brow=-.4, bk=.22, nk=((-18, -28), (-33, -37), (-39, -50), (-36, -62), (-38, -73), (-48, -73)), hr=-.22, wc=-.18, tail=.4), dict(sq=1.03, lean=-2, bk=.38, nk=((-18, -28), (-33, -38), (-38, -52), (-33, -65), (-34, -77), (-44, -80)), hr=-.05, wc=-.24, tail=.7), dict(sq=1.02, bk=.42, nk=((-18, -28), (-32, -38), (-36, -53), (-30, -66), (-30, -79), (-40, -84)), hr=.08, wa=-.02), dict(sq=1.01, bk=.34, nk=((-18, -28), (-32, -38), (-37, -52), (-31, -66), (-32, -78), (-42, -82)), hr=.0, tail=.5), dict(sq=1., bk=.42, nk=((-18, -28), (-33, -37), (-39, -51), (-34, -64), (-36, -75), (-46, -77)), hr=-.12, tail=.7), dict(sq=1.01, lean=-1, bk=.3, nk=((-18, -28), (-32, -38), (-36, -52), (-30, -65), (-31, -78), (-41, -82)), hr=-.03, wc=-.16, tail=.3), dict(sq=1., bk=.15, lid=.7, nk=((-18, -28), (-31, -38), (-32, -53), (-25, -66), (-26, -79), (-36, -84)), hr=0., wc=-.08, wa=0., tail=.1, lean=0), dict(lid=.4, brow=.2, bk=.08, nk=((-18, -28), (-30, -38), (-30, -53), (-22, -66), (-23, -80), (-33, -86)), wc=-.02, tail=0.), None)
def cast(i):
    if i in (0, 11): return idle(0)
    f = figure(**{**CT[i], **play(i, 1. if i < 9 else .6)})
    if 4 <= i <= 9: lull(f, i - 4, (.6, .95, 1., .85, .6, .35)[i - 4])
    return f
HT = steps(Z, dict(x=8, lean=11, sq=.97, nk=((-17, -28), (-24, -42), (-10, -52), (5, -58), (8, -70), (2, -80)), hr=.5, bk=.8, lid=.7, brow=-.8, wa=.16, wc=.10, vib=JAR, lit=(.5,) * NS, ft=((-6, -7), (3, 0)), tail=-.6, crown=1.6), dict(x=13, lean=15, nk=((-17, -28), (-22, -43), (-6, -51), (11, -56), (15, -68), (10, -79)), hr=.66, bk=1., lid=.9, wa=.24, wc=.14, vib=tuple(-1.4 * v for v in JAR), ft=((-9, -11), (5, 0)), tail=-.9, crown=2.4), dict(x=12, lean=4, sq=.94, wide=1.03, nk=((-18, -28), (-33, -36), (-38, -48), (-33, -60), (-34, -70), (-43, -71)), hr=-.24, bk=.4, lid=.5, wa=-.05, wc=-.04, vib=tuple(.9 * v for v in JAR), lit=(.3,) * NS, ft=((0, 0), (3, 0)), tail=.5, crown=-1.4), dict(x=8, lean=-1, sq=.99, wide=1., nk=((-18, -28), (-29, -38), (-26, -53), (-17, -65), (-18, -79), (-28, -85)), hr=.06, bk=.2, lid=.2, brow=1., wa=.05, wc=.03, vib=tuple(-.6 * v for v in JAR), lit=O, tail=-.2, crown=.6), dict(x=3, lean=1, sq=1., nk=((-18, -28), (-31, -38), (-30, -53), (-22, -66), (-23, -80), (-33, -86)), hr=-.03, brow=.8, bk=.1, wa=-.02, wc=0., vib=tuple(.3 * v for v in JAR), tail=.1, crown=0., ft=((0, 0), (0, -2))), dict(x=1, lean=0, hr=0., brow=.5, lid=.28, wa=0., vib=O, tail=0., ft=((0, 0), (0, 0)), nk=Z['nk']), None)
def hurt(i):
    if i == 6: return idle(0)
    f = figure(**HT[i]); 1 <= i <= 5 and down(f, .35 * i, ((16, -84, .5), (34, -66, 2.))); return f
DT = steps(Z, dict(HT[0]), dict(HT[1]), dict(x=12, lean=3, sq=.99, nk=((-18, -28), (-29, -39), (-27, -55), (-22, -70), (-23, -85), (-31, -93)), hr=.30, bk=.6, lid=.45, brow=-1., wa=.03, wc=-.02, crown=0., vib=tuple(.7 * v for v in JAR), lit=(.7,) * NS, ft=((0, 0), (3, 0)), tail=.2), dict(x=11, lean=0, sq=1.03, nk=((-18, -28), (-29, -40), (-27, -57), (-23, -73), (-23, -89), (-29, -98)), hr=.52, bk=.9, lid=.7, vib=tuple(-.7 * v for v in JAR), lit=(1.,) * NS, wa=-.03, tail=.6), dict(lid=.9, hr=.58, bk=1., cut=(8, 5), wa=.05, wc=.03, vib=tuple(.8 * v for v in JAR)), dict(sq=1., lean=2, cut=(8, 5, 3, 6), wa=.24, wc=.12, nk=((-18, -28), (-30, -39), (-29, -55), (-24, -70), (-26, -84), (-35, -91)), hr=.25, bk=.6, lit=(.6,) * NS, vib=tuple(-.5 * v for v in JAR), tail=0.), dict(sq=.92, wide=1.03, lean=2, cut=(8, 5, 3, 6, 1, 7, 2), wa=.68, wc=.26, nk=((-18, -28), (-33, -36), (-41, -48), (-41, -61), (-46, -70), (-56, -70)), hr=-.18, bk=.35, lid=1., lit=(.3,) * NS, ft=((-6, 0), (8, 0)), tail=-.6),
    dict(sq=.78, wide=1.05, cut=tuple(range(NS)), wa=1.35, wc=.42, nk=((-19, -27), (-36, -31), (-49, -38), (-59, -40), (-68, -32), (-75, -22)), hr=-.55, bk=.2, ft=((-11, 0), (13, 0)), tail=-1.1), dict(sq=.64, wide=1.08, wa=1.92, wc=.55, nk=((-20, -26), (-37, -27), (-50, -30), (-61, -27), (-70, -17), (-79, -11)), hr=-.10, bk=.05, ft=((-14, 0), (16, 0)), tail=-1.4), dict(sq=.62, wa=2.02, wc=.62, nk=((-20, -26), (-37, -25), (-50, -26), (-61, -23), (-71, -15), (-80, -10)), hr=.0, bk=.0), dict(hr=.03))
def death(i):
    f = figure(**DT[min(i, len(DT) - 1)])
    if 1 <= i <= 5: down(f, .35 * i, ((16, -84, .5), (34, -66, 2.)))
    if i in (3, 4, 5): lull(f, i - 3, (.6, 1., .6)[i - 3])           # what they say of swans is true
    if 7 <= i <= 12: down(f, .5 * (i - 7), ((30, -74, .4), (52, -58, 1.8), (44, -88, 3.)))
    if i in (9, 10): dust(f, CX + 30, GROUND - 1, 9, 52, 1. if i == 9 else .6, 6)
    f.gone = {11: .10, 12: .27, 13: .47, 14: .68, 15: .90, 16: 9}.get(i, 0); return f
CLIPS = dict(idle=(idle, 24), attack=(attack, 10), cast=(cast, 12), hurt=(hurt, 7), death=(death, 17)); STRIKES = dict(attack=[5]); VOICE, LIGHT, BITS = 'siren', SONG, LAPIS
