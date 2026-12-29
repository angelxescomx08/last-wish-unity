"""Mano del Abismo: only a hand. Very well dressed. What it is attached to has never been seen, and has very good manners."""
import kit; CANVAS = (330, 196, 206, 174); kit.canvas(*CANVAS)
from kit import *
SKIN = ramp('0b0e2a', '1c2660', '3a4ea4', '6684d2', 'a2bef0', 'e6f2ff'); VELVET = ramp('22071c', '541033', '922246', 'cc4a5c', 'f49488'); GOLD = ramp('3a1c18', '94601e', 'e0a83a', 'ffe68c', 'fffce0'); LACE = ramp('5c5a82', 'a4a2c2', 'dcdae8', 'ffffff'); NAIL = ramp('6a5a6e', 'c8b4a8', 'f6e8d0', 'ffffff'); TILE = ramp('16202c', '34465a', '5c7688', '92acb2', 'cadad2'); DEEP = ramp('030309', '08071a', '120e30', '1e1850')
ABYSS = ramp('1c1266', '5636cc', 'a070ff', 'e2bcff', 'ffffff')
PALETTE = SKIN + VELVET + GOLD + LACE + NAIL + TILE + DEEP
#  a finger is four points measured from the wrist, with the hand upright: knuckle, two joints and tip. i m r p u: index, middle, ring, little finger and thumb
READY = dict(i=((-9., -31.), (-14., -45.), (-19., -57.), (-28., -64.)), m=((-2., -33.), (-3., -48.), (-14., -53.), (-20., -42.)), r=((5., -32.), (10., -47.), (9., -60.), (2., -68.)), p=((11., -28.), (19., -40.), (25., -51.), (27., -62.)), u=((-8., -9.), (-19., -17.), (-24., -29.), (-21., -40.)))
SNAP = dict(i=((-9., -31.), (-18., -43.), (-29., -50.), (-41., -52.)), m=((-2., -33.), (-3., -45.), (-10., -38.), (-7., -22.)), r=((5., -32.), (8., -46.), (2., -51.), (-3., -41.)), p=((11., -28.), (19., -40.), (22., -52.), (19., -63.)), u=((-8., -9.), (-20., -15.), (-31., -21.), (-41., -28.)))
OPEN = dict(i=((-9., -31.), (-17., -46.), (-24., -58.), (-32., -67.)), m=((-2., -33.), (-4., -51.), (-6., -65.), (-10., -76.)), r=((5., -32.), (10., -49.), (13., -62.), (14., -73.)), p=((11., -28.), (21., -40.), (29., -49.), (37., -55.)), u=((-8., -9.), (-20., -13.), (-31., -19.), (-41., -25.)))
FIST = dict(i=((-9., -31.), (-11., -42.), (-17., -38.), (-13., -26.)), m=((-2., -33.), (-3., -45.), (-9., -41.), (-6., -27.)), r=((5., -32.), (5., -43.), (0., -40.), (2., -27.)), p=((11., -28.), (12., -38.), (7., -36.), (8., -25.)), u=((-8., -9.), (-18., -17.), (-15., -26.), (-3., -26.)))
BASE = dict(w=(2., -37.), ht=.0, bow=(6., -17.), hole=(1., 1.), t=0., over=False, frill=0., tiles=(0., 0., 0.), hand=1., **READY)
def figure(**kw):
    p = dict(BASE); p.update(kw); f = Fig(); G = lambda x, y: (CX + x, min(GROUND + .5, GROUND + y)); t = p['t']; hw, hl = p['hole']; ex, ey_, rx, ry = CX + 3, GROUND - 7, 45 * hw, 6.6 * max(.05, hw); e = np.hypot((X - ex) / max(.5, rx), (Y - ey_) / max(.3, ry))
    def tile(x, y, w, h, lo, r=0., fl=0.):                         # a broken flagstone, tipped by what pushed from below
        c, s = math.cos(r), math.sin(r); K = lambda *L: [(CX + x + a * c - b * s, min(GROUND + .5, GROUND + y - fl + a * s + b * c)) for a, b in L]; f.slab(K((-w, 0), (-w * .8, h), (w * .9, h), (w, 0)), TILE, .22 + lo, .2); m = f.slab(K((-w, 0), (-w * .62, -h * .95), (w * .7, -h * 1.05), (w, 0)), TILE, .66 + lo, .3, .1); f.stroke(K((-w * .3, -h * .8), (-w * .1, -h * .3), (w * .2, -h * .2)), TILE[1], .5, m); f.stroke(K((-w * .9, 0), (w * .9, 0)), TILE[4], .45, m)
    # the hole: behind it the floor, inside it the night
    if hw > .06:
        b1, b2, b3 = p['tiles']
        for x, y, w, h, lo, r, z in ((-39, -9, 9, 4, -.1, -.22, b1), (-21, -13, 10, 3.6, -.16, -.06, 0), (3, -14, 11, 3.4, -.2, .03, 0), (26, -13, 10, 3.6, -.18, .10, b2), (44, -9, 8, 4, -.14, .24, b3)): tile(3 + (x - 3) * (.35 + .65 * hw), y * (.4 + .6 * hw), w * (.5 + .5 * hw), h, lo, r, z)
        f.part(e < 1, DEEP, .1 + .7 * np.clip(e, 0, 1) ** 3 + .3 * (noise(X * .1 + t * 2, Y * .3, 4) - .5), .7)
        f.glow(np.where((e < 1) & (e > .80) & (Y < ey_ + 2), hl * (.45 + .35 * noise(X * .16 - t * 4, Y * .2, 5)), 0), ABYSS)
        for k in range(9): a = k * 2.399; q = .25 + .6 * ((k * 37 % 11) / 11); x, y = ex + rx * q * math.cos(a), ey_ + ry * q * math.sin(a); f.flat((np.abs(X - x) < .6) & (np.abs(Y - y) < .6), LACE[1 + (k + int(t * 12)) % 3])
    pre = f.rgb.copy(), f.solid.copy(), f.light.copy(), f.lit.copy()
    def cut():                                                     # what is under the near edge of the hole is not seen
        front = ey_ + ry * np.sqrt(np.clip(1 - ((X - ex) / max(.5, rx)) ** 2, 0, 1)); g = (Y > front - 1) | (np.abs(X - ex) > rx) & (Y > ey_ - 1) if hw > .06 else Y > -1e9; f.rgb[g], f.solid[g], f.light[g], f.lit[g] = pre[0][g], pre[1][g], pre[2][g], pre[3][g]
    def lip():
        if hw <= .06: return
        for x, y, w, h, lo, r in ((-32, -2.4, 11, 3, .12, .10), (-9, -.8, 13, 3, .08, .0), (17, -.8, 13, 3, .02, -.02), (39, -2.6, 10, 3, -.04, -.12)): tile(3 + (x - 3) * (.35 + .65 * hw), y, w * (.45 + .55 * hw), h * .8, lo, r)
    if p['hand'] < .5: lip(); f.wrist = None; f.p = p; return f
    # the arm: velvet, and a cuff with its buttons
    wx, wy = p['w']; W0 = (CX + wx, GROUND + wy); A = [(CX + 4, GROUND + max(14, wy + 34)), (CX + p['bow'][0], GROUND + p['bow'][1]), W0]; g = math.atan2(W0[1] - A[1][1], W0[0] - A[1][0]) + math.pi / 2; c, s = math.cos(g), math.sin(g); C = lambda *L: [(W0[0] + a * c - b * s, W0[1] + a * s + b * c) + tuple(z) for a, b, *z in L]
    ln = math.dist(A[0], A[1]) + math.dist(A[1], A[2]); f.limb(A, (17., 14.4, 12.), VELVET, -.05, lambda q, d: .20 * np.sin(q * ln * .42 + 1.6 * np.sin(d * 2.4) + 1), n=60)
    f.form(C((-15, 7), (-18, 21), (-9, 24.4), (3, 25), (13, 23.6), (19, 20), (15.4, 6), (0, 10)), VELVET, 8, .07, .1); f.stroke(C((-17.6, 20.4), (-9, 23.4), (3, 24), (13, 22.6), (18.4, 19.4)), GOLD[2], 1.2); f.stroke(C((-17.4, 19.6), (-9, 22.6), (3, 23.2)), GOLD[3], .5); f.stroke(C((-15, 8.4), (0, 11.4), (15, 7.6)), GOLD[2], 1.)
    for k in range(3): q = C((10.6 + k * .5, 11.4 + 3.6 * k))[0]; f.orb(q[0], q[1], 1.7, 1.7, GOLD, .2)
    q = C((-5, 16))[0]; f.stroke([(q[0] - 5, q[1] - 2), (q[0] - 1, q[1] + 2), (q[0] + 3, q[1] - 1), (q[0] + 7, q[1] + 2)], GOLD[2], .5)
    fr = p['frill']
    for row, (y0, y1, lo) in enumerate(((3, 12.5, -.02), (-1, 7.4, .22))):                    # lace, two rows
        N = 9; pts = [(-10.4, y0 - 2), (0, y0 - 3), (10.4, y0 - 2)]; hem = []
        for k in range(N): u = k / (N - 1) * 2 - 1; hem += [(u * (15.6 + 1.5 * row) + fr * 1.2, y1 - 3 * abs(u) + (1.6 if k % 2 else -1.4) + fr * u * 1.4)]
        m = f.form(C(*(pts + hem[::-1])), LACE, 4, lo)
        for k in range(N): u = k / (N - 1) * 2 - 1; f.stroke(C((u * 9, y0), hem[k]), LACE[1 if k % 2 else 0], .5, m); q = C((hem[k][0] * .93, hem[k][1] - 2.2))[0]; k % 2 and f.flat((np.abs(X - q[0]) < .8) & (np.abs(Y - q[1]) < .8) & m, LACE[0])
    if p['over']: cut(); lip()
    # the hand
    r = p['ht'] + g * .35; c2, s2 = math.cos(r), math.sin(r); fl = GROUND - .4 if p['over'] else 9e3; K = lambda *L: [(W0[0] + (a * c2 - b * s2) * .94, min(fl, W0[1] + (a * s2 + b * c2) * .94)) + tuple(z) for a, b, *z in L]
    def finger(L, wd, lo, ring_=None, nail=6.4):
        P = K(*L); (x0, y0), (x1, y1) = P[2], P[3]; a = math.atan2(y1 - y0, x1 - x0); c3, s3 = math.cos(a), math.sin(a); n = lambda *Q: [(x1 + u * c3 - v * s3, min(fl + .8, y1 + u * s3 + v * c3)) + tuple(z) for u, v, *z in Q]; f.form(n((-1, -2.4), (3, -2.1), (nail, .2, 1), (3, 2.1), (-1, 2.4)), NAIL, 2, .12 + lo)
        m, q, d = f.limb(P, wd, SKIN, lo, lambda q, d: .12 * np.clip(q, 0, 1) + .12 * (noise(X * .4, Y * .4, 6) - .5), n=44)
        for u in (.34, .67):
            b = curve(P, u); b0 = curve(P, u - .03); z = math.atan2(b[1] - b0[1], b[0] - b0[0]) + math.pi / 2; w = np.interp(u, np.linspace(0, 1, len(wd)), wd) * .72
            for k in (0, 1.7): f.stroke([(b[0] - math.cos(z) * w + k * math.sin(z), b[1] - math.sin(z) * w - k * math.cos(z)), (b[0] + math.cos(z) * w * .5 + k * math.sin(z), b[1] + math.sin(z) * w * .5 - k * math.cos(z))], SKIN[1 if k else 0], .5, m)
        if ring_ is not None:
            b = curve(P, .25); b0 = curve(P, .20); z = math.atan2(b[1] - b0[1], b[0] - b0[0]); u, v = (X - b[0]) * math.cos(z) + (Y - b[1]) * math.sin(z), -(X - b[0]) * math.sin(z) + (Y - b[1]) * math.cos(z); k = (np.abs(u) < 2.1) & (np.abs(v) < wd[0] + .6); f.part(k, GOLD, .62 - .09 * v * (1 if math.cos(z) > 0 else 1), .3); f.orb(b[0], b[1], 2.8, 2.6, ring_, .15)
        return m
    curl = lambda L: L[3][1] > -40 and L[3][1] > L[1][1] + 3       # its tip comes back over the palm
    W4 = dict(i=(5.2, 4.7, 4.3, 3.5, 2.6), m=(5.4, 4.9, 4.4, 3.6, 2.7), r=(5.2, 4.6, 4.2, 3.4, 2.5), p=(4.6, 4., 3.6, 2.9, 2.2), u=(6.8, 5.8, 4.9, 4.2, 2.9)); O = (('p', -.16, None), ('r', -.09, VELVET), ('i', .0, None), ('m', .04, None))
    for k, lo, rg in O:
        if not curl(p[k]): finger(p[k], W4[k], lo, rg)
    m = f.form(K((-7, 3), (-9.4, -5), (-13.4, -14), (-14, -26), (-10, -34), (-2, -36.6), (6, -35.6), (13.6, -31), (15, -21), (12, -9), (8, 3), (0, 5)), SKIN, 10, -.06, .12)
    q = K((-7, -13))[0]; e2 = np.hypot((X - q[0]) / 7.6, (Y - q[1]) / 9.4); f.ink(m & (e2 < 1), SKIN, .62 - .28 * e2 + .25 * ((X - q[0]) * LX + (Y - q[1]) * LY) / 9, .4)
    for L in (((-13, -24), (-6, -25.4), (2, -23), (5, -17)), ((-12, -27.6), (-4, -29.6), (6, -29), (13, -25)), ((-2, -23), (0, -14), (-2, -5))): f.stroke(K(*L), SKIN[0], .6, m)
    f.stroke(K((8, -8), (10.6, -16), (10, -23)), SKIN[3], .6, m); f.stroke(K((-5, 1), (0, 2.4), (6, .6)), SKIN[0], .6, m)
    for k in range(7): x, y = K(((k * 29 % 17) - 7, -4 - (k * 23 % 22)))[0]; f.flat(m & (np.abs(X - x) < .6) & (np.abs(Y - y) < .6), LACE[3] if (k + int(t * 10)) % 3 else SKIN[4])       # there are stars under its skin
    for k, lo, rg in O:
        if curl(p[k]): finger(p[k], W4[k], lo + .04, rg, 3.6)
    finger(p['u'], W4['u'], .06)
    if not p['over']: cut(); lip()
    f.wrist = K; f.p = p; return f
PRESS = dict(READY, i=((-9., -31.), (-15., -44.), (-23., -54.), (-33., -58.)), m=((-2., -33.), (-2., -47.), (-12., -51.), (-17., -40.)), r=((5., -32.), (11., -45.), (13., -57.), (8., -66.)), p=((11., -28.), (20., -38.), (28., -47.), (32., -57.)), u=((-8., -9.), (-18., -18.), (-21., -29.), (-17., -39.)))
BECK = dict(READY, i=((-9., -31.), (-17., -44.), (-28., -49.), (-36., -43.)))
POINT = dict(FIST, i=((-9., -31.), (-12., -47.), (-13., -61.), (-14., -73.)))
LIMP = dict(i=((-9., -31.), (-17., -42.), (-25., -44.), (-30., -38.)), m=((-2., -33.), (-6., -48.), (-15., -53.), (-22., -48.)), r=((5., -32.), (6., -48.), (-1., -56.), (-9., -55.)), p=((11., -28.), (17., -41.), (15., -51.), (8., -56.)), u=((-8., -9.), (-18., -14.), (-25., -21.), (-29., -29.)))
HOOK = dict(i=((-7., -31.), (0., -46.), (-3., -59.), (-9., -67.)), m=((-1., -33.), (7., -46.), (2., -56.), (-8., -61.)), r=((5., -32.), (13., -43.), (8., -51.), (-7., -55.)), p=((11., -28.), (17., -37.), (12., -45.), (-6., -48.)), u=((-6., -9.), (-9., -17.), (-8., -25.), (-7., -32.)))
def g_(a, b, k): return {q: mix(a[q], b[q], k) for q in 'imrpu'}
def idle(i):
    t, b, l, l2, l3 = sway(i); bk = {6: .4, 7: .9, 8: 1., 9: .35, 10: .8, 11: 1., 12: .5, 13: .15}.get(i, 0); P = {q: [list(z) for z in v] for q, v in g_(READY, BECK, bk).items()}          # come here, it says. It has been saying so for centuries
    for q, k, w in (('p', .0, 2.6), ('r', .10, 2.4), ('i', .22, 1.6 * (1 - bk))):
        for n in (2, 3): P[q][n][0] += w * (n - 1) * .7 * math.sin(tau * (t - k)); P[q][n][1] += w * (n - 1) * .35 * math.cos(tau * (t - k)) - w * (n - 1) * .35 * math.cos(tau * k)
    for q in 'mu': P[q][3][0] += .8 * math.sin(tau * 3 * t); P[q][2][0] += .5 * math.sin(tau * 3 * t)                                      # finger against thumb: it cannot wait
    return figure(w=(2 + 1.2 * l, -37 - 1. * b), ht=.03 * l2 - .10 * bk, bow=(6 + .5 * l, -17), hole=(1, .8 + .3 * l), t=t, frill=.8 * l3, tiles=(1.6 + 1.6 * b, 1.4 + 1.4 * l2, 2 + 2 * l3), **P)
RT = dict(tiles=(2, 2, 2))
AT = steps(BASE, None, dict(PRESS, w=(7, -32), ht=.12, bow=(8, -14), frill=-.6, t=.1), dict(PRESS, w=(13, -28), ht=.32, bow=(12, -11), frill=-1.2, hole=(1., 1.2), tiles=(3, 2, 4), t=.2), dict(PRESS, w=(18, -30), ht=.50, bow=(14, -12), frill=-1.8, hole=(1., 1.4), tiles=(5, 4, 6), t=.3), dict(PRESS, w=(-26, -52), ht=-.42, bow=(2, -30), frill=2.6, hole=(1., 1.5), tiles=(8, 6, 8), t=.4), dict(SNAP, w=(-41, -49), ht=-.34, bow=(-6, -31), frill=-2.4, hole=(1., 1.8), tiles=(11, 9, 11), t=.5), dict(g_(SNAP, FIST, .12), w=(-38, -47), ht=-.28, bow=(-5, -30), frill=1.2, hole=(1., 1.3), tiles=(9, 7, 9), t=.6),
    dict(OPEN, w=(-19, -43), ht=-.12, bow=(1, -24), frill=.8, hole=(1., 1.), tiles=(5, 4, 5), t=.7), dict(g_(OPEN, READY, .6), w=(-5, -38), ht=.06, bow=(5, -18), frill=-.8, tiles=(3, 2, 3), t=.8), dict(g_(OPEN, READY, .9), w=(1, -36), ht=.02, bow=(6, -17), frill=.3, tiles=(1.6, 1.4, 2), t=.92))
def attack(i):
    f = idle(0) if i == 0 else figure(**AT[i])
    if i in (2, 3, 4): x, y = f.wrist((-17, -41))[0]; z = (0, 0, 4.4, 7.4, 6.)[i]; f.glow(np.where(np.abs(X - x) * np.abs(Y - y) < z * .5, 1.15 - np.hypot(X - x, Y - y) / z, 0), ABYSS)
    if i in (5, 6):                                                # clac: the sound is what hits
        x, y = f.wrist((-20, -36))[0]; k = i - 5; an = np.arctan2(Y - y, X - x)
        if k == 0: f.glow(blast(x - 24, y, 30, 1.1, 6) * (~f.solid), ABYSS)
        for n in range(4): d = 30 + 15 * n + 14 * k; q = np.hypot(X - x, (Y - y) * 1.08); w = 2.6 - .3 * n - .8 * k; f.glow(np.where(~f.solid & (np.abs(q - d) < w) & (np.abs((an % tau) - math.pi) < .82 - .07 * n) & (Y < GROUND), (1.05 - .18 * n) * (1 - .45 * k), 0), ABYSS)
        sparks(f, [(x + (40 + 22 * k + 9 * (n % 3)) * math.cos(2.2 + n * .24), y + (40 + 22 * k + 9 * (n % 3)) * math.sin(2.2 + n * .24), 1.3 - .4 * k) for n in range(9)], ABYSS)
    return f
SINK = lambda x, y: dict(w=(x, y), bow=(4, y + 20))
CT = steps(BASE, None, dict(OPEN, w=(3, -38), ht=.24, frill=-.6, t=.1), dict(OPEN, w=(1, -33), ht=-.26, bow=(5, -13), frill=1., hole=(1, 1.2), t=.2), dict(g_(OPEN, LIMP, .35), **SINK(4, -14), ht=.16, frill=-1., hole=(1.04, 1.5), t=.3), dict(g_(OPEN, LIMP, .2), **SINK(4, 16), ht=-.12, hole=(1.06, 1.8), tiles=(6, 5, 7), t=.4), dict(POINT, **SINK(4, 64), hole=(1.04, 2.), tiles=(9, 8, 10), t=.5), dict(POINT, **SINK(5, 32), ht=.10, tiles=(8, 7, 9), t=.6), dict(BECK, i=((-9., -31.), (-12., -47.), (-16., -59.), (-25., -64.)), m=FIST['m'], r=FIST['r'], p=FIST['p'], u=FIST['u'], **SINK(4, 27), ht=-.10, t=.68), dict(POINT, **SINK(4, 30), ht=.18, hole=(1.03, 1.7), t=.76), dict(LIMP, **SINK(4, -4), ht=-.10, hole=(1.02, 1.5), tiles=(5, 4, 5), t=.84), dict(g_(OPEN, READY, .7), w=(3, -33), bow=(6, -15), ht=.08, frill=.8, hole=(1, 1.1), tiles=(3, 2, 3), t=.93), None)
def cast(i):
    if i in (0, 11): return idle(0)
    f = figure(**CT[i])
    if 4 <= i <= 9:                                                # rings on a water that is not water
        k = i - 4
        for n in range(2): d = .50 + .26 * ((k * .5 + n) % 2); e = np.hypot((X - CX - 3) / 46, (Y - GROUND + 7) / 6.8); f.glow(np.where((np.abs(e - d) < .07) & ~f.solid | (np.abs(e - d) < .06) & (f.rgb == np.array(DEEP, np.uint8)[:, None, None]).all(-1).any(0), .7, 0), ABYSS)
        for n in range(8): x = CX - 38 + 11.6 * n; y = GROUND - 12 - ((n * 31 + k * 17) % 60); f.glow(np.where(~f.solid & (np.abs(X - x - 2 * math.sin(n + k)) < .7) & (np.abs(Y - y) < 2.4 + n % 3), .72 - .5 * ((n * 31 + k * 17) % 60) / 60, 0), ABYSS)
    return f
OUCH = dict(i=((-9., -31.), (-19., -43.), (-24., -56.), (-22., -67.)), m=((-2., -33.), (-6., -50.), (-4., -64.), (3., -74.)), r=((5., -32.), (12., -47.), (19., -58.), (28., -65.)), p=((11., -28.), (23., -36.), (34., -41.), (44., -41.)), u=((-8., -9.), (-21., -10.), (-33., -13.), (-43., -10.)))
HT = steps(BASE, dict(OUCH, w=(12, -39), ht=.34, bow=(10, -17), frill=-2.2, hole=(1., 1.4), tiles=(7, 6, 8), t=.1), dict(OUCH, w=(18, -40), ht=.56, bow=(13, -17), frill=-3., tiles=(9, 8, 10), t=.2), dict(LIMP, w=(8, -36), ht=-.34, bow=(9, -16), frill=2.2, tiles=(6, 4, 6), hole=(1., 1.), t=.35), dict(g_(LIMP, OPEN, .5), w=(9, -37), ht=.30, bow=(9, -17), frill=-1.8, tiles=(4, 3, 5), t=.5), dict(FIST, w=(4, -36), ht=-.06, bow=(7, -17), frill=.8, tiles=(3, 2, 3), t=.7), dict(g_(FIST, READY, .7), w=(2, -36), ht=.02, bow=(6, -17), frill=0., tiles=(1.6, 1.4, 2), t=.9), None)
def hurt(i): return idle(0) if i == 6 else figure(**HT[i])
GRIP = dict(HOOK, w=(-17, -11), bow=(-2, 2), ht=-1.18, over=True, frill=.4)
def slip(**kw): return dict(HOOK, **kw)
UPF = dict(p=((11., -28.), (22., -35.), (31., -38.), (39., -36.)), r=((5., -32.), (17., -42.), (27., -48.), (36., -49.)), m=((-1., -33.), (11., -46.), (21., -54.), (31., -58.)))
DT = steps(BASE, dict(HT[0]), dict(HT[1]), dict(OPEN, w=(8, -40), ht=.10, bow=(8, -18), frill=1., hole=(1., 1.2), tiles=(5, 4, 5), t=.3), dict(g_(OPEN, OUCH, .5), **SINK(4, -14), ht=-.10, frill=-1., hole=(1., 1.6), tiles=(4, 3, 4), t=.4), dict(OPEN, **SINK(4, 22), ht=.14, hole=(1., 2.), tiles=(6, 5, 7), t=.5), dict(GRIP, t=.6, hole=(1., 1.8)), dict(GRIP, w=(-15, -9), ht=-1.12, frill=-.6, p=UPF['p'], t=.66), dict(w=(-13, -8), ht=-1.08, r=UPF['r'], frill=.6, t=.72, tiles=(4, 3, 4)), dict(w=(-10, -7), ht=-1.02, m=UPF['m'], frill=-.4, t=.8), dict(POINT, **SINK(2, 30), ht=-.16, over=False, hole=(.86, 1.8), t=.86, tiles=(2, 2, 2)), dict(hand=0., hole=(.56, 2.), tiles=(1, 1, 1), t=.9), dict(hole=(.28, 2.), tiles=(0, 0, 0)), dict(hole=(.12, 2.)), dict(hole=(0., 0.)))
def death(i):
    f = figure(**DT[min(i, len(DT) - 1)]); x, y = CX + 3, GROUND - 7
    if i in (6, 7, 8): dust(f, CX - 62, GROUND - 1, 4, 14, .6, i, TILE[:4])
    if 10 <= i <= 14: z = (9, 15, 20, 12, 6)[i - 10]; f.glow(np.where(np.abs(X - x) * np.abs((Y - y) * 1.6) < z * .5, 1.2 - np.hypot(X - x, (Y - y) * 1.3) / z, 0), ABYSS)
    if 9 <= i <= 13: sparks(f, [(x + (n - 4) * 8 * (1 - .18 * (i - 9)), y - 8 - ((n * 23 + i * 11) % 34), 1.1) for n in range(9)], ABYSS)
    if i < 13: f.gone = {11: .06, 12: .20}.get(i, 0)
    else: f.gone = {13: .47, 14: .68, 15: .90, 16: 9}[i]
    return f
CLIPS = dict(idle=(idle, 24), attack=(attack, 10), cast=(cast, 12), hurt=(hurt, 7), death=(death, 17)); STRIKES = dict(attack=[5]); VOICE, LIGHT, BITS = 'hand', ABYSS, SKIN
