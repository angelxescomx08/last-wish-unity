"""Órgano Desafinado: a pipe organ nobody has tuned in a century. Its keys are its teeth."""
import kit; CANVAS = (240, 178, 136, 160); kit.canvas(*CANVAS)
from kit import *
WOOD = ramp('170c14', '3a1f1e', '68391f', '9c6430', 'cf9648'); TIN = ramp('1c1a2a', '484a62', '868aa0', 'c4c8d0', 'fbfbf4'); BRASS = ramp('2c180e', '744418', 'b87e28', 'ecc054', 'fff0a4'); KEY = ramp('5a4a50', 'a8968c', 'e6dabc', 'fffbee'); DARK = ramp('08060f', '160f1e', '2a1c30'); RED = ramp('340a1a', '7a1c2a', 'bc3a34', 'ea7450'); LIT = ramp('2a1050', '7a30c0', 'c880ff', 'f8e8ff'); WAX = ramp('6f465e', 'c99a74', 'f0d8a8', 'fff6dc'); AIR = ramp('3a2a5a', '5d4a86', '8a74b4', 'c4b0e0')
PALETTE = WOOD + TIN + BRASS + KEY + DARK + RED + WAX + AIR
#  open: how far the case parts between its two rows of teeth; pipes: how high each of the six jumps; lf, rf: its two feet; fl: the lean of its candle flames; keys: which key is pressed
BASE = dict(x=0., y=0., lean=0., sq=1., wide=1., open=0., pipes=(0., 0., 0., 0., 0., 0.), lf=(0., 0.), rf=(0., 0.), fl=0., t=0., eyes=.92, brow=0., out=1., puff=(), keys=-9., arms=0.)
def figure(**kw):
    p = dict(BASE); p.update(kw); f = Fig(); at = bend(p['x'], p['y'], p['lean'], p['sq'], p['wide'], tall=100); o = p['open']; M = lambda q: (q[0], q[1] - o * min(1, max(0, (-q[1] - 13) / 14))) + tuple(q[2:]); P = lambda *L: [at(M(q)) for q in L]; R = lambda *L: [at(q) for q in L]
    def orb(q, rx, ry, r, lo=0.): a = P(q)[0]; f.orb(a[0], a[1], rx, ry, r, lo)
    fl = bend(p['x'])
    for x, lo, d in ((24, -.14, p['rf']), (-24, .04, p['lf'])):                                 # clawed feet: short legs that stretch from the case to the floor
        a = R((x, -9))[0]; g = [fl((x + d[0] + u, min(.6, v) - d[1])) for u, v in ((-10, -4), (-13, .5), (8, .5), (8, -5))]; f.form([(a[0] - 5, a[1] + 1), *g, (a[0] + 5, a[1] + 1)], WOOD, 5, lo)
        for k in range(4): f.form([fl((x + d[0] + u + k * 5, v - d[1])) for u, v in ((-13, .6), (-13.6, -3), (-10, -3.6), (-9, .6))], BRASS, 2, .1 + lo)
    # the carved back that holds the pipes, with its two horns of wood
    f.form(P((-33, -44), (-36, -62), (-34, -74), (-39, -83), (-35, -92, 1), (-29, -83), (-22, -82), (-14, -94), (0, -104), (14, -94), (22, -82), (29, -83), (36, -92, 1), (39, -83), (34, -74), (36, -62), (33, -44)), WOOD, 7, -.04, .12)
    for (x, top, w), up in zip(((-25, -74, 4.2), (25, -74, 4.2), (-16.4, -86, 4.4), (16.4, -86, 4.4), (-6.4, -97, 4.9), (6.4, -97, 4.9)), p['pipes']):
        metal = TIN if abs(x) > 10 else BRASS; top -= up; L = P((x - w, -46), (x - w, top), (x + w, top), (x + w, -46)); m = f.slab(L, metal, .5); c0, c1 = P((x, -46))[0], P((x, top))[0]; q = (Y - c0[1]) / min(-1, c1[1] - c0[1]); u = (X - c0[0] - (c1[0] - c0[0]) * q) / w; f.ink(m, metal, .44 - .34 * u + .3 * np.exp(-((u + .35) / .22) ** 2), .35)
        f.stroke(P((x - w, top + .8), (x + w, top + .8)), metal[4], .9); y = -59 - up * .4; f.form(P((x - w + .6, y + 5), (x - w * .5, y - 1), (x, y - 3.6), (x + w * .5, y - 1), (x + w - .6, y + 5)), DARK, 2, -.1, line=metal[1]); f.stroke(P((x - w + .4, y + 5.4), (x + w - .4, y + 5.4)), metal[4], .6)
    f.form(P((-34, -56), (-20, -52.4), (0, -51), (20, -52.4), (34, -56), (34, -61), (20, -57), (0, -55.6), (-20, -57), (-34, -61)), WOOD, 3, .14)
    for x in (-27, -13.4, 0, 13.4, 27): orb((x, -57.4 + 3 * (1 - (x / 30) ** 2)), 1.5, 1.5, BRASS, .2)
    # the case: one block with its shoulders
    f.form(P((-35, -46), (-37, -26), (-34, -8), (-18, -5), (18, -5), (34, -8), (37, -26), (35, -46), (18, -50), (-18, -50)), WOOD, 9, .05, .12)
    for s in (-1, 1): f.stroke(P((s * 31, -42), (s * 32.6, -26), (s * 30.6, -11)), WOOD[1], 1.); f.stroke(P((s * 31 - 1.6, -42), (s * 32.6 - 1.6, -26), (s * 30.6 - 1.6, -11)), WOOD[4], .55)
    # stops that look like two eyes, each with its brass ring
    for x, s in ((-14, 1), (13, -1)):
        orb((x, -39), 7.4, 7.2, BRASS, .05); orb((x, -39), 5.6, 5.4, DARK, -.1); q = P((x - .6, -38.6))[0]; f.eye(q[0], q[1], 5., 4.6, LIT, p['eyes'], (.5 + .4 * p['brow']) * s, DARK[0], look=(-1.2, .4)); b = -3 * max(0, .92 - p['eyes']) + 1.2 * p['brow']; f.form(P((x - 8.4, -43 - 3 * s + b * s), (x - 2, -48 - 1.6 * s), (x + 7.6, -46.6 + 2.4 * s), (x + 8, -43.4 + 3.2 * s - b * s), (x, -43.6 + .6 * s)), WOOD, 3, .16)
    for x in (-25, 23.6):
        for y in (-42, -36.6, -31.2): orb((x, y), 1.7, 1.7, KEY, .12)
    # the mouth: the keyboard above, the pedals below, and a tongue of red felt
    f.flat(ring(P((-27, -29), (-29, -20), (-22, -10), (0, -7.6), (22, -10), (29, -20), (27, -29), (0, -27))), DARK[0]); tg = o * .55; f.form(P((-15, -9.6), (-12 - tg * .3, -15), (-2 - tg, -17.4), (12, -15), (16, -9.6), (0, -7.8)), RED, 5, .05); f.stroke(P((0, -16), (0, -9.4)), RED[0], .7)
    for k in range(11):
        x = -26.6 + k * 4.85; b = -28.8 + 1.3 * (1 - (x / 28) ** 2); long = 7.6 + (1.6 if k in (2, 7) else 0) - (3.6 if k == 5 else 0) + 3.2 * math.exp(-((k - p['keys']) / 1.1) ** 2) + o * .12; A = P((x, b), (x + 4.2, b + .1)); f.slab([A[0], (A[0][0], A[0][1] + long), (A[1][0], A[1][1] + long - .2), A[1]], KEY, .9 - .018 * k, .25)
    for k in (0, 1, 3, 4, 5, 7, 8): x = -23.6 + k * 4.85; b = -29 + 1.3 * (1 - (x / 28) ** 2); A = P((x, b), (x + 2.6, b)); f.slab([A[0], (A[0][0], A[0][1] + 4.4), (A[1][0], A[1][1] + 4.4), A[1]], DARK, .7)
    f.form(P((-30, -30.4), (0, -29), (30, -30.4), (30, -33.4), (0, -32), (-30, -33.4)), WOOD, 2, .2)
    for k in range(7): x = -19 + k * 5.6; b = -10.2 + 2.2 * (1 - (x / 24) ** 2); f.slab(R((x, b), (x + 1.4, b - 4.6 - o * .1), (x + 3.4, b - 4.6 - o * .1), (x + 4.4, b + .2)), KEY, .66 - .02 * k)
    # a candle on each side, in its bracket: it lags behind the body
    for x, s in ((-41, -1), (41, 1)):
        a = p['arms'] * 4; f.limb(P((s * 35, -40), (s * 39, -37 - a * .5), (x, -42 - a)), (1.7, 1.6, 1.4), BRASS, .1, n=24); orb((x, -43 - a), 3.6, 1.5, BRASS, .15); f.slab(P((x - 1.8, -44 - a), (x - 1.6, -53 - a), (x + 1.8, -52 - a), (x + 1.8, -44 - a)), WAX, .7, .3); f.stroke(P((x - 1.4, -52 - a), (x - 1.8, -47.4 - a)), WAX[3], .7); q = P((x, -52 - a))[0]
        if p['out'] > .1: f.glow(tongue(q[0], q[1], 11 * p['out'], 3.2 * min(1, p['out']), 1.2 * math.sin(tau * p['t'] * 2 + s) + p['fl'], p['t'] * 3 + s * .2), FIRE)
    if p['puff']: f.smoke([(CX + a, GROUND + b, r, .95) for a, b, r in p['puff']], AIR, seed=4)
    f.p = p; return f
def waves(f, k, x=-46, y=-24, r=LIT):                              # what is heard: arcs that open towards her
    for n in range(3): d = 16 + 17 * n + 16 * k; e = np.hypot(X - CX - x, (Y - GROUND - y) * 1.15); a = np.abs((np.arctan2(Y - GROUND - y, X - CX - x) % tau) - math.pi); f.glow(np.where((np.abs(e - d) < 1.5) & (a < .95 - .1 * n), (.95 - .25 * n) * (1 - .4 * k), 0), r)
def idle(i):
    t, b, l, l2, l3 = sway(i); T = lambda k: 1.6 * max(0, math.sin(tau * (t * 2 + k)))
    return figure(sq=1 + .014 * b, wide=1 - .008 * b, lean=1.2 * l, pipes=tuple(T(k * .17) for k in range(6)), t=t, open=.7 + .6 * l, keys=(t * 22) % 22 if t < .5 else -9, eyes={14: .5, 15: .12, 16: .6}.get(i, .92), fl=.8 * l2, arms=.18 * l3)
AT = steps(BASE, None, dict(sq=.94, wide=1.04, lean=5, open=1, pipes=(2, 2, 3, 3, 4, 4), brow=.5, fl=1, t=.1, arms=-.4), dict(sq=.88, wide=1.08, lean=12, open=5, pipes=(-4,) * 6, brow=1., fl=2.5, t=.2, arms=-.7, rf=(1, 0)), dict(sq=1.03, wide=.98, lean=17, open=14, x=3, y=2, pipes=(0, 0, 2, 2, 4, 4), brow=1., eyes=1.1, t=.3, lf=(-2, 5)), dict(sq=1.05, wide=1., lean=-15, open=20, x=-20, y=9, pipes=(4, 4, 7, 7, 10, 10), fl=-3.5, eyes=1.2, lf=(-7, 3), rf=(6, 6), arms=.9, t=.4), dict(sq=.88, wide=1.09, lean=-19, open=0, x=-27, y=0, pipes=(9, 9, 13, 13, 17, 17), fl=-2., lf=(-3, 0), rf=(3, 0), arms=-1., t=.5), dict(sq=.94, wide=1.05, lean=-14, open=6, x=-26, pipes=(3, 3, 5, 5, 7, 7), arms=.3, fl=0., t=.6), dict(sq=1.01, wide=1., lean=-6, open=3, x=-19, pipes=(0,) * 6, brow=.5, rf=(-2, 2), lf=(0, 0), arms=.2, fl=1.2, t=.7), dict(sq=1.02, lean=2, open=1.5, x=-8, y=1, rf=(0, 0), lf=(3, 3), brow=.2, eyes=.92, t=.8, fl=1.), dict(sq=.99, lean=1, open=1, x=-1, y=0, lf=(0, 0), brow=0., arms=0., t=.92, fl=0.))
def attack(i):
    f = idle(0) if i == 0 else figure(**AT[i])
    if i == 5: f.glow(blast(CX - 64, GROUND - 20, 14, 1., 4), LIT); waves(f, .0, -58); dust(f, CX - 30, GROUND - 1, 9, 36, 1.1, 3)
    if i == 6: waves(f, .7, -58); dust(f, CX - 30, GROUND - 2, 9, 42, .7, 3)
    return f
CT = steps(BASE, None, dict(sq=.95, wide=1.03, open=2, pipes=(-2,) * 6, eyes=.6, t=.1), dict(sq=.92, wide=1.05, lean=-3, open=8, pipes=(-6, -6, -8, -8, -10, -10), eyes=.4, fl=-3, t=.2, arms=-.3), dict(sq=.98, wide=1.08, lean=-2, open=11, fl=-4.5, t=.3), dict(sq=1.05, wide=1.10, lean=2, open=7, pipes=(-8, -8, -10, -10, -12, -12), eyes=.7, fl=-2, t=.4, arms=.5), dict(sq=1.09, wide=1.02, lean=3, open=0, pipes=(8, 9, 13, 12, 17, 19), eyes=1.2, brow=.6, fl=0., t=.5, arms=1.1), dict(sq=1.07, pipes=(12, 5, 8, 15, 20, 12), t=.58, arms=.9), dict(sq=1.06, pipes=(5, 12, 15, 7, 11, 19), t=.66), dict(sq=1.03, wide=1.01, lean=1, pipes=(8, 4, 5, 9, 12, 7), eyes=1., t=.75, arms=.6), dict(sq=1., wide=1., pipes=(3, 4, 5, 3, 5, 6), eyes=.92, brow=.2, t=.84, arms=.3), dict(sq=.99, lean=0, pipes=(1,) * 6, brow=0., t=.92, arms=.1, open=.7), None)
def cast(i):
    if i in (0, 11): return idle(0)
    pf = (); k = i - 5
    if 0 <= k < 5: pf = tuple((x + 3 * math.sin(k + x) + 4 * k * (1 if x > 0 else -1) * .5, h - 12 - 7 * k, (5.5 + 1.2 * k) * (1 if k < 3 else .8 - .25 * (k - 3))) for x, h in ((-25, -80), (-16, -94), (-6, -108), (6, -109), (16, -95), (25, -81)))
    f = figure(**{**CT[i], 'puff': pf})
    if 2 <= i <= 4:                                                # the air of the whole crypt, going in
        for n in range(4): a = 2.7 + .27 * n; d = 62 - 13 * (i - 2) - 5 * (n % 2); f.glow(tube([(CX - 24 + math.cos(a) * (d + 16), GROUND - 22 - math.sin(a) * (d + 16) * .8 + 4), (CX - 24 + math.cos(a) * (d + 6), GROUND - 22 - math.sin(a) * (d + 6) * .8), (CX - 24 + math.cos(a) * d, GROUND - 22 - math.sin(a) * d * .7)], (.5, 1.1), 20)[0] * .62, LIT)
    if 5 <= i <= 8:
        for n, (x, y) in enumerate(((-34, -96), (32, -104), (-12, -122), (18, -126))): x, y = CX + x * (1 + .06 * k), GROUND + y - 3 * k * .8 + 2 * math.sin(k + n); f.glow((np.hypot((X - x) / 2.4, (Y - y) / 1.7) < 1) * .8, LIT); f.glow((np.abs(X - x - 1.8) < .6) * (Y < y) * (Y > y - 7) * .8, LIT); f.glow((np.abs(X - x - 3) < 1.5) * (np.abs(Y - y + 6.4) < .8) * .6, LIT)
    return f
HT = steps(BASE, dict(x=5, lean=13, sq=.97, open=8, pipes=(5, -3, 7, -4, -2, 9), eyes=.25, brow=-.6, fl=-4, t=.1, lf=(-1, 4), arms=.8), dict(x=9, lean=18, sq=.96, open=10, pipes=(8, -5, 11, -6, -3, 14), eyes=.18, fl=-5, t=.2, lf=(-2, 7), arms=1.), dict(x=9, lean=8, sq=.94, wide=1.03, open=4, pipes=(3, -2, 4, -3, -1, 6), eyes=.5, fl=2, t=.35, lf=(0, 0), arms=-.6), dict(x=6, lean=-3, sq=.97, wide=1.01, open=2, pipes=(1, 0, 1, 0, 0, 2), eyes=.8, brow=.5, fl=1, t=.5, arms=.2), dict(x=3, lean=1, sq=1., wide=1., open=1, pipes=(0,) * 6, eyes=.92, brow=.3, fl=0., t=.7, arms=0.), dict(x=1, lean=0, open=.8, brow=.1, t=.9), None)
def hurt(i): return idle(0) if i == 6 else figure(**HT[i])
DT = steps(BASE, dict(HT[0]), dict(HT[1]), dict(x=8, lean=8, sq=1., open=12, pipes=(10, 3, 6, 14, 18, 9), eyes=1.15, brow=-.5, fl=1, t=.3, lf=(0, 0), arms=.5), dict(x=7, lean=-4, sq=.98, open=14, pipes=(2, 12, 15, 4, 8, 20), eyes=1.1, t=.4), dict(x=6, lean=3, sq=.96, open=9, pipes=(-3, 2, -4, 5, 10, -5), eyes=.9, out=.7, t=.5, arms=0.), dict(x=5, lean=6, sq=.90, wide=1.03, open=6, pipes=(-9, -4, -12, -3, 2, -14), eyes=.7, out=.45, t=.6, arms=-.6), dict(x=4, lean=9, sq=.82, wide=1.07, open=4, pipes=(-15, -13, -20, -14, -12, -26), eyes=.5, out=.2, t=.7, arms=-1.4, lf=(-5, 0), rf=(5, 0)), dict(sq=.72, wide=1.11, lean=11, open=2, pipes=(-20, -20, -28, -26, -28, -36), eyes=.32, out=0., arms=-2., lf=(-8, 0), rf=(8, 0)), dict(sq=.66, wide=1.14, lean=12, open=0, pipes=(-22, -22, -32, -31, -38, -42), eyes=.18), dict(sq=.64, eyes=.05))
def death(i):
    f = figure(**DT[min(i, len(DT) - 1)])
    if i in (3, 4): waves(f, .3 * (i - 3), -46)
    if 6 <= i <= 9: dust(f, CX + 4, GROUND - 1, 10, 34 + 4 * (i - 6), 1.2 - .25 * (i - 6), 6)
    f.gone = {11: .10, 12: .27, 13: .47, 14: .68, 15: .90, 16: 9}.get(i, 0); return f
CLIPS = dict(idle=(idle, 24), attack=(attack, 10), cast=(cast, 12), hurt=(hurt, 7), death=(death, 17)); STRIKES = dict(attack=[5]); VOICE, LIGHT, BITS = 'bellows', LIT, WOOD
