"""Diablillo de Oficina: nobody has seen his desk since the Flood. His only horn is where he spikes the receipts."""
import kit; CANVAS = (264, 160, 160, 140); kit.canvas(*CANVAS)
from kit import *
PAPER = ramp('3b3148', '7c6d80', 'b8a99e', 'e6dabf', 'fff8e2'); SKIN = ramp('0b2430', '16505a', '278a83', '55bf9c', 'aeeabf'); INKR = ramp('3c0a1c', '8e1a2e', 'd63a3a', 'ff8a68'); VEST = ramp('150d1c', '33203a', '58365a', '86587c'); SHIRT = ramp('3c3a62', '7a7ca8', 'b4bcd6', 'e6ecf4'); KRAFT = ramp('3a1e1c', '80502e', 'bd8440', 'e8bc6c'); HORN = ramp('4a3040', '9a7a6a', 'dcc8a0', 'fff4d4'); EYE = ramp('5c3a10', 'd89a28', 'ffe27a', 'fffbe0'); INKG = ramp('54081e', 'c0202e', 'ff5a3c', 'ffb080', 'fff0d8'); STEAM = ramp('4a4460', '7c7694', 'b4b0c6')
PALETTE = PAPER + SKIN + INKR + VEST + SHIRT + KRAFT + HORN + STEAM
#  st: foot of the stamp and its turn; ea: elbow of the arm that stamps; eb, wb: elbow and wrist of the other one; hold: that hand too is on the stamp; tw: how the tower behind him leans; up: how much the front piles have grown (left, middle, right); out: he is in front of his paper; heap: how much of the pile has come down on him
BASE = dict(x=0., y=0., lean=0., sq=1., wide=1., head=(0., 0., .10), jaw=0., eyes=.5, brow=0., st=(-31., -33., 0.), ea=(-20., -36.), eb=(22., -45.), wb=(13., -52.), hold=0, tw=0., up=(0., 0., 0.), out=0, l1=(-6., 0.), l2=(7., 0.), tail=0., slips=0., fly=(), mug=0., heap=0., sign=0., t=0., towers=1., flag=None, back=0, arms=1, steam=1.)
def figure(**kw):
    p = dict(BASE); p.update(kw); f = Fig(); at = bend(p['x'], p['y'], p['lean'], p['sq'], p['wide'], tall=70.); P = lambda *L: [at(q) for q in L]; tw = p['tw']; T = lambda x, y, k=1.: (CX + x + tw * k * (max(0, -y) / 80) ** 1.7, min(GROUND + .5, GROUND + y))
    def page(x, y, a, w=11., h=14., curl=2., lo=0., mark=0):          # a loose sheet, a little curled, with its lines of small print
        c, s = math.cos(a), math.sin(a); Z = lambda u, v: (CX + x + u * w * c - (v * h + curl * math.sin(u * 3 + 1.2)) * s, min(GROUND + .5, GROUND + y + u * w * s + (v * h + curl * math.sin(u * 3 + 1.2)) * c)); L = [Z(-.5, -.5), Z(0, -.5), Z(.5, -.5), Z(.5, .5), Z(0, .5), Z(-.5, .5)]; m = f.slab(L, PAPER, .84 + lo, .12, .12)
        for k in range(3): f.stroke([Z(-.34, -.26 + k * .24), Z(.02, -.26 + k * .24), Z(.34 - .22 * (k == 2), -.26 + k * .24)], PAPER[2], .45, m, 12)
        if mark: q = Z(.18, .26); f.flat(m & (np.hypot(X - q[0], Y - q[1]) < 2.3), INKR[2])
    def pile(x0, x1, top, seed, k=1., lo=0., base=0., lean=1.):       # a pile: bundles of sheets, each one put down crooked over the last, and now and then a folder
        y, n = base, 0; w = x1 - x0
        while y > top + 1.2:
            h = min(3.2 + 2.6 * ((n * 7 + seed * 3) % 5) / 4, y - top); o = 1.7 * math.sin(n * 2.3 + seed) ; o2 = 1.3 * math.sin(n * 3.7 + seed * 2); fold = (n * 5 + seed) % 7 == 3; r = KRAFT if fold else PAPER
            L = [T(x0 + o, y, k), T(x1 + o + o2, y, k), T(x1 + o + o2, y - h, k), T(x0 + o, y - h, k)]; m = f.slab(L, r, .60 + lo, .34, .0)
            if not fold: f.rgb[m & ((np.floor(Y) + n) % 2 < 1) & (noise(X * .16 + seed * 5, np.floor(Y) * 3.1, 5) > .34)] = PAPER[2 if lo > -.1 else 1]
            else: q = T(x0 + o + w * .3, y - h * .5, k); f.flat(m & (np.abs(X - q[0]) < 2.6) & (np.abs(Y - q[1]) < 1.1), PAPER[3])
            y -= h; n += 1
        a, b = T(x0 + .6, top, k), T(x1 + .4, top, k); d = 3.4; m = f.slab([a, b, (b[0] - 2.4, b[1] - d), (a[0] + 3.4, a[1] - d)], PAPER, .93 + lo, .1)
        f.stroke([(a[0] + 6, a[1] - 2.4), ((a[0] + b[0]) / 2, a[1] - 2.2), (b[0] - 6, b[1] - 2.2)], PAPER[2], .45, m, 14); return (a[0] + b[0]) / 2, a[1] - d
    U = p['up']; low = 1 - p['towers']
    # behind him: the tower with yesterday's coffee on top, and the pile for next century
    pile(-15, 8, -47 + 34 * low, 2, .5, -.16)
    if p['towers'] > .3:
        mx, my = pile(20, 41, -80 * p['towers'], 5, 1.5, -.05); mg = p['mug']; Q = lambda *L: [(mx + u * math.cos(mg) - v * math.sin(mg), my + u * math.sin(mg) + v * math.cos(mg)) for u, v in L]
        f.limb(Q((4, -7), (8.4, -6), (7.6, -2.4), (4, -1.6)), (1.1, 1.2, 1.1), INKR, .0, n=18); f.form(Q((-5, -9.4), (-4.8, -1), (-3, .6), (3.4, .6), (5, -1), (5, -9.4)), INKR, 5, .10); f.flat(ring(Q((-4.4, -9.6), (0, -10.8), (4.4, -9.6), (0, -8.4))), VEST[0])
        if p['steam'] > .1 and abs(mg) < .3: f.smoke([(mx + 2.4 * math.sin(tau * (p['t'] - n * .16)), my - 13 - 4.2 * n, 2. + .35 * n, 1.) for n in range(3)], STEAM, seed=2)
    def front():
        pile(12, 37, -39 * p['towers'] - 4 * low - U[2], 9, .35, -.02); pile(-14, 14, -20 - U[1], 4, .1, -.06); pile(-42, -16, -29 + 14 * low - U[0], 7, .2, .06)
        for x, y, w, s in ((-44, 0, 17, 1), (6, 0, 19, -1), (32, 0, 18, 1)): m = f.slab([(CX + x - w / 2 - 2 * s, GROUND + .5), (CX + x + w / 2 - 2 * s, GROUND + .5), (CX + x + w / 2 + 2.4 * s, GROUND - 4.4), (CX + x - w / 2 + 2.4 * s, GROUND - 5)], PAPER, .86, .12); [f.stroke([(CX + x - w * .3, GROUND - 3.4 + 1.8 * k), (CX + x + w * .28, GROUND - 3.2 + 1.8 * k)], PAPER[2], .4, m, 12) for k in range(2)]
    if p['out']: front()
    # the clerk: tail, short legs, waistcoat
    tl = p['tail']; q = P((8, -18), (22, -9), (38, -12 - tl), (46 + tl, -22 - 2 * tl), (43 + 3 * tl, -33 - 2 * tl)); f.limb(q, (2.8, 2.4, 2., 1.6, 1.2), SKIN, -.02, n=44); e = q[-1]; f.form([(e[0] - 4.6, e[1] + 1, 1), (e[0], e[1] - 1), (e[0] + 4.6, e[1] + 2, 1), (e[0] + 1 + 2 * tl, e[1] - 8, 1)], SKIN, 2, .12)
    for (lx, ly), sx, lo in ((p['l2'], 5, -.14), (p['l1'], -4, .04)):
        a, b = at((sx, -23)), (at((lx, 0))[0], GROUND - p['y'] - ly); f.form([(a[0] - 5.4, a[1] - 2), (a[0] + 5.6, a[1] - 2), (b[0] + 4, b[1] - 8), (b[0] + 4.4, b[1] - 3), (b[0] - 3.6, b[1] - 3), (b[0] - 4, b[1] - 9)], VEST, 5, lo + .06); f.form([(b[0] - 3.4, b[1] - 5), (b[0] + 3.6, b[1] - 5), (b[0] + 4.6, b[1] + .5), (b[0] - 6.6, b[1] + .5), (b[0] - 6, b[1] - 2)], HORN, 2, lo - .1); f.stroke([(b[0] - 2, b[1] - 3), (b[0] - 2.4, b[1] + .4)], HORN[0], .5)
    f.form(P((-11, -47), (-15, -36), (-14, -24), (-6, -19), (6, -19), (14, -24), (14, -37), (10, -47), (0, -50)), VEST, 8, .08); f.form(P((-10, -47), (-7, -38), (-4, -31), (0, -38), (4, -47), (-3, -50)), SHIRT, 3, .05); f.form(P((-5.4, -44), (-1.8, -44.6), (-1.6, -40), (.2, -32), (-3, -29), (-6, -33), (-4, -40)), INKR, 2, .16)
    for y in (-28, -24): q = P((-4, y))[0]; f.flat(np.hypot(X - q[0], Y - q[1]) < 1.1, KRAFT[3])
    f.stroke(P((8, -45), (10, -36), (9, -24)), VEST[0], .8)
    # the stamp and the arms
    sx, sy, sa = p['st']; B = about((0, 0), sa, (sx, sy)); G = lambda *L: [(CX + b[0], min(GROUND + .5, GROUND + b[1])) for b in (B(q) for q in L)]
    def stamp():
        f.slab(G((-9.6, -2.6), (-9.6, .4), (9.6, .4), (9.6, -2.6)), INKR, .62, .2); f.form(G((-9.6, -2.6, 1), (-9.6, -8), (-6, -9.6), (6, -9.6), (9.6, -8), (9.6, -2.6, 1)), KRAFT, 4, .10); f.stroke(G((-8, -4.6), (8, -4.6)), KRAFT[1], .6)
        f.form(G((-3.4, -9), (-2.4, -14), (-3, -19), (3, -19), (2.4, -14), (3.4, -9)), KRAFT, 3, -.02); f.orb(*G((0, -22.4))[0], 5., 4.4, KRAFT, .12); f.stroke(G((-2, -24.6), (0, -25.4)), KRAFT[3], .7)
    def arm(s0, e, w, lo, n):                                        # shirt to the elbow and a clerk's black cuff from there on, in one stroke
        L = [at(s0), ((at(s0)[0] + e[0]) / 2, (at(s0)[1] + e[1]) / 2 + 1), e, w]; m, q, d = f.limb(L, (4.8, 5., 4.2, 2.9), SHIRT, lo, n=44); g = m & (q > .56); f.ink(g, VEST, relief(m, 4) - .02 + lo, .4); k = m & (np.abs(q - .56) < .035); f.flat(k, INKR[2]); return L
    E = lambda q: (CX + q[0], GROUND + q[1]); hA = G((0, -14.6))[0]; hB = G((.4, -19))[0]
    def fist(q, lo, side):                                         # three claws round the handle
        f.orb(q[0] + side, q[1], 3.6, 3.8, SKIN, lo + .04)
        for k in range(3): f.limb([(q[0] + 2.6 * side, q[1] - 2.6 + 2.5 * k), (q[0] - 2.4 * side, q[1] - 2.8 + 2.5 * k)], (1.5, 1.2), SKIN, lo + .12, n=10, line=SKIN[0])
    def busy():
        if not p['arms']: return stamp()
        if not p['hold']: stamp(); arm((-9, -44), E(p['ea']), (hA[0] + 4, hA[1] + 1), .06, 0); fist(hA, .04, 1)
        else: arm((8, -44), E(p['eb']), (hB[0] + 4, hB[1] + 1), -.08, 1); stamp(); arm((-9, -44), E(p['ea']), (hA[0] + 4, hA[1] + 1), .06, 0); p['back'] and stamp(); fist(hB, 0, 1); fist(hA, .06, 1)
        if not p['hold']:
            q = P(p['wb'])[0]; arm((9, -45), P(p['eb'])[0], (q[0], q[1] + 2), .05, 1); f.form([(q[0] - 4.4, q[1] - 3.6), (q[0] - 4, q[1] + 1.6), (q[0], q[1] + 3.4), (q[0] + 4, q[1] + 1), (q[0] + 3.4, q[1] - 4), (q[0] - .6, q[1] - 5.6)], SKIN, 3, .08)
            for k in range(3): f.stroke([(q[0] - 2.4 + 2.2 * k, q[1] - 4.4 + .3 * k), (q[0] - 2.8 + 2.2 * k, q[1] - .4)], SKIN[1], .5)
    if p['back']: busy()
    # the head
    hd = about((-3, -56), p['head'][2], p['head'][:2]); K = lambda *L: P(*[hd((q[0] * 1.16 - 3, q[1] * 1.14 - 60) + tuple(q[2:])) for q in L]); j = p['jaw']; sl = p['slips']
    def horn():
        A = [(4, -10), (7, -19), (6, -27), (10, -36)]; f.limb(K(*A), (3.2, 2.4, 1.7, .5), HORN, .02, n=34)
        for k, (v, w, a) in enumerate(((.36, 7.5, .16), (.52, 6.6, -.22), (.67, 5.8, .10))):    # what is still pending
            c = curve(A, v); a += sl * .2 * (1 if k % 2 else -1); Z = lambda u, z: (c[0] + u * w, c[1] + u * w * math.sin(a) + z - 1.4 * abs(u) * (1 + sl * (.6 + .3 * k))); m = f.slab(K(Z(-1.1, -1), Z(0, -2), Z(1, -1), Z(1.05, 2.2), Z(0, 1.2), Z(-1, 2.2)), PAPER, .92 - .05 * k, .2); q = K(Z(.5, .4))[0]; f.flat(m & (np.hypot(X - q[0], Y - q[1]) < 1.3), INKR[2])
        c = curve(A, .22); q = K((c[0] - 2.6, c[1]), (c[0] + 2.8, c[1] + .5)); f.stroke(q, HORN[1], .6)
    horn()
    if j > .8: f.form(K((-13, 5), (-14, 9 + j), (-7, 12 + j), (3, 11.4 + j), (9, 5)), SKIN, 4, -.05); f.flat(ring(K((-12, 4), (-12, 8 + j * .8), (-6, 9.6 + j), (2, 9 + j * .8), (5, 4))), INKR[0]); f.form(K((-8, 9.4 + j), (-4, 7 + j * .7), (1, 8.6 + j * .8), (-3, 10 + j)), INKR, 2, .1, line=INKR[1])
    h = f.form(K((-14, 1), (-13.6, -7), (-7, -11.6), (4, -12), (12, -8), (14.4, 0), (12, 8), (4, 11.6), (-6, 11.4), (-13, 7.6)), SKIN, 9, .06, .08)
    f.form(K((9, -3), (17, -11), (27, -14, 1), (25, -4), (17, 4), (11, 4)), SKIN, 3, .06); f.form(K((13.6, -2), (18, -7.4), (23.6, -10), (22, -4), (17, 1)), INKR, 2, -.02, line=SKIN[1])
    for e, w, s in ((-8.4, 3.7, 1), (3., 4.7, -1)):
        q = K((e, -.2))[0]; o = p['eyes']; b_ = p['brow'] * s; f.flat((np.hypot((X - q[0]) / (w + 1.4), (Y - q[1] - 2.) / 5.2) < 1) & h, SKIN[1]); m = (np.hypot((X - q[0]) / w, (Y - q[1]) / 4.3) < 1) & h; f.flat((np.hypot((X - q[0]) / (w + .9), (Y - q[1]) / 5.) < 1) & h, SKIN[0])
        lid = Y > q[1] - 4.3 + 8. * (1 - min(1.1, o)) + b_ * .5 * (X - q[0]); f.glow(np.where(m & lid, .98 - .22 * np.hypot(X - q[0] + 1.2, Y - q[1]) / 3, 0), EYE); f.flat(m & lid & (np.abs(X - q[0] + 1.3) < 1.) & (np.abs(Y - q[1] - 1.2) < 2.), SKIN[0]); f.flat(m & ~lid, SKIN[2]); f.stroke(K((e - w * .8, 5.4), (e + .6, 6.2), (e + w, 4.8)), SKIN[0], .5)
    if j <= .8: f.stroke(K((-13, 9.8), (-6, 8.2), (2, 8.8), (8, 6.4)), SKIN[0], .9); f.slab(K((-9.4, 9), (-6.8, 8.6), (-8.4, 5.2)), HORN, .9); f.slab(K((.2, 8.6), (2.8, 8.6), (1.8, 5.)), HORN, .8)
    else: f.teeth(K((-12, 7))[0], K((4, 8))[0], 5, 2.6, HORN, .92)
    f.form(K((-12.4, .4), (-17, 2.4), (-22.4, 6.4), (-21, 9.6), (-15.6, 9), (-10, 6.4)), SKIN, 3, .20, line=SKIN[0]); q = K((-18.6, 8.4))[0]; f.flat(np.hypot(X - q[0], Y - q[1]) < .8, SKIN[0])
    for u, v in ((8, 3), (10.6, 1.4), (9, 6)): q = K((u, v))[0]; f.flat((np.abs(X - q[0]) < .6) & (np.abs(Y - q[1]) < .6), SKIN[1])
    f.form(K((-14, -8), (-9, -13), (3, -14.4), (12, -10.4), (14.8, -5), (13.4, -2.6), (9, -7.4), (0, -9.4), (-9, -7.4)), VEST, 2, .05); m = f.form(K((-12, -10), (-21, -8), (-27, -3.6), (-22, -3.6), (-10, -5.4), (2, -5.8), (9.6, -6), (8.6, -9.4), (0, -11.4)), INKR, 4, .12, line=INKR[0]); f.stroke(K((-23, -5.6), (-12, -8.6), (-2, -9.6), (6, -9)), INKR[3], .6, m); f.stroke(K((-25, -4), (-11, -6), (2, -6.4), (9, -6.6)), INKR[1], .5, m)
    if not p['out']: front()
    if not p['back'] and p['flag'] is None: busy()
    if p['heap'] > .02:                                             # it all comes down
        z = p['heap']; f.form([(CX + x, min(GROUND + .5, GROUND + y)) for x, y in ((-48 - 4 * z, .5), (-36, -12 * z), (-22, -25 * z), (-4, -37 * z), (12, -36 * z), (27, -23 * z), (40, -11 * z), (52 + 4 * z, .5))], PAPER, 14, -.10, .1)
        for n in range(44): u = (n * .618) % 1; v = 1 - n / 43.; page(-43 + 90 * u, -(3.4 + 32 * z * math.sin(math.pi * u) ** .9 * (v * (.7 + .3 * math.sin(n * 1.9)))), .9 * math.sin(n * 2.1), 12.5, 8.4, 1.2, -.12 * (n % 3 == 0) - .10 * (n % 4 == 1), n % 6 == 2)
    if p['flag'] is not None:                                                           # a hand comes out of the heap, still asking for a stamp
        x, y, a = p['flag']; b = (CX + x, GROUND + y); tip = (b[0] + 15 * math.sin(a), b[1] - 15 * math.cos(a)); m, q, d = f.limb([b, ((b[0] + tip[0]) / 2 - 1.6, (b[1] + tip[1]) / 2), tip], (4., 3.6, 2.8), VEST, .1, n=24)
        for k in range(4): u = a - .75 + .5 * k; f.limb([tip, (tip[0] + 4 * math.sin(u), tip[1] - 4 * math.cos(u)), (tip[0] + (7.6 - (k == 0) * 1.6) * math.sin(u * .9), tip[1] - (7.6 - (k == 0) * 1.6) * math.cos(u * .9))], (1.8, 1.4, .8), SKIN, .1, n=14, line=SKIN[0])
        f.orb(tip[0], tip[1], 3.2, 3., SKIN, .08, line=SKIN[0])
    if p['sign'] > .05:                                             # come back tomorrow
        z = p['sign']; x, y = CX - 13, GROUND - 40 + 6 * (1 - z); f.stroke([(x - 7, y - 4), (x, y - 13 * z), (x + 7, y - 4)], KRAFT[1], .7); f.form([(x - 12, y - 5), (x + 12, y - 5), (x + 12.6, y + 11), (x - 12.6, y + 11)], KRAFT, 3, .06); f.flat(ring([(x - 10, y - 3), (x + 10, y - 3), (x + 10.4, y + 9), (x - 10.4, y + 9)]), VEST[0]); d = np.hypot(X - x, Y - y - 3); f.glow(np.where((d < 5.2) & (np.hypot(X - x - 2.8, Y - y - 1.8) > 4.4), .95, 0), EYE)
        for u, v in ((5.6, 0), (7, 5.6), (-7.6, -1)): f.glow((np.abs(X - x - u) + np.abs(Y - y - v) < 1.1) * .8, EYE)
    for q in p['fly']: page(*q)
    f.p = p; return f
def idle(i):
    t, b, l, l2, l3 = sway(i); tap = {8: .5, 9: 1., 10: 0., 11: .7, 12: 1., 13: 0., 14: 0.}.get(i, 0.); hit = i in (10, 13)      # one, two: rejected, rejected
    return figure(t=t, sq=1 + .014 * b - .02 * hit, lean=-.7 * l, head=(.3 * l2, .5 * l2 + 1.2 * hit, .10 + .03 * l2), st=(-29, -33 - 7 * tap, -.10 * tap), ea=(-20 - tap, -36 - 5 * tap - .4 * l), eb=(22, -45 - .6 * b), wb=(13 + .2 * l2, -52), tw=1.8 * l3 + (1. if hit else 0), slips=.5 * l3 + (1.2 if i in (10, 11, 13, 14) else 0), tail=.6 * l3, eyes={17: .3, 18: .05, 19: .3}.get(i, .5), mug=.03 * l3)
F1 = ((-30, -70, .3, 12, 8, 2.4, 0, 0), (2, -98, -.5, 11, 8, 2.6, 0, 1), (34, -96, .9, 11, 8, 2., 0, 0)); F2 = ((-44, -92, .9, 12, 8, 2.6, 0, 0), (-14, -112, -.9, 11, 8, 2.6, 0, 1), (22, -108, .4, 11, 8, 2.4, 0, 0), (10, -66, -.3, 11, 8, 2., 0, 0)); F3 = ((-52, -74, .3, 12, 8, 2.6, 0, 0), (-20, -98, -.3, 11, 8, 2.8, 0, 1), (30, -92, .9, 11, 8, 2.4, 0, 0), (12, -58, .6, 11, 8, 2., 0, 0)); F4 = ((-50, -40, -.4, 12, 8, 2.6, 0, 0), (-16, -66, .5, 11, 8, 2.8, 0, 1), (34, -62, .2, 11, 8, 2.4, 0, 0))
AT = steps(BASE, None, dict(hold=1, lean=4, sq=.96, head=(1, 1, .02), eyes=.8, brow=.5, st=(-22, -47, -.2), ea=(-21, -39), eb=(4, -40), tw=-1.5, slips=-.6, t=.1), dict(back=1, lean=9, sq=.88, wide=1.04, head=(2, 2, .12), eyes=.95, brow=1., st=(10, -110, 3.4), ea=(-14, -68), eb=(23, -70), tw=2, slips=1., tail=.8, t=.2), dict(lean=13, sq=.80, wide=1.07, head=(3, 3, .18), st=(33, -97, 3.95), ea=(-8, -65), eb=(30, -60), brow=1.3, tw=4, slips=1.6, tail=1.2, t=.3),
    dict(out=1, x=-34, y=30, lean=-13, sq=1.06, head=(-2, -1, -.16), jaw=4., eyes=1.1, st=(-72, -118, 2.45), ea=(-58, -84), eb=(-32, -92), l1=(-2, 3), l2=(15, 9), tail=-1.4, tw=-4, slips=-2., fly=F1, steam=0, mug=-.12, t=.4), dict(back=0, x=-40, y=5, lean=-22, sq=.94, wide=1.03, head=(-6, -5, -.24), jaw=5., eyes=1.1, st=(-84, 0, 0.), ea=(-73, -30), eb=(-56, -27), l1=(6, 4), l2=(22, 9), tail=-2., tw=3, slips=2.6, fly=F2, t=.5), dict(x=-42, y=0, lean=-17, sq=.90, wide=1.05, head=(-4, 0, -.20), jaw=1.6, eyes=.8, ea=(-74, -26), eb=(-57, -22), l1=(2, 0), l2=(17, 0), tail=-.6, tw=1, slips=.4, fly=F3, mug=.06, t=.6),
    dict(x=-26, y=13, lean=-4, sq=1.02, wide=1., head=(-1, 1, -.05), jaw=0., eyes=.6, brow=.4, st=(-55, -40, -.2), ea=(-46, -42), eb=(-30, -44), l1=(-3, 2), l2=(11, 5), tail=.6, tw=-1.5, slips=-1.4, fly=F4, t=.7), dict(out=0, x=-7, y=4, lean=3, sq=.94, wide=1.02, head=(0, 2, .06), brow=.1, st=(-32, -46, -.15), ea=(-23, -40), eb=(2, -42), tail=1., tw=1., slips=1.2, fly=((-52, -12, .1, 12, 8, 2.4, 0, 0), (36, -30, -.3, 11, 8, 2., 0, 0)), steam=1., mug=0., t=.85), dict(hold=0, x=-1, y=0, lean=0, sq=.98, wide=1., head=(0, 1, .10), eyes=.45, brow=0., st=(-31, -35, 0.), ea=(-20, -37), eb=(22, -44), wb=(13, -51), tail=.3, tw=.4, slips=.4, l1=(-6, 0), l2=(7, 0), fly=(), t=.95))
def seal(f, x, y, k, r=1.):                                          # what the stamp leaves: a ring, a cross and no appeal
    d = np.hypot((X - CX - x) / (25 * r), (Y - GROUND - y) / (8.4 * r)); f.glow(np.where((np.abs(d - .86) < .13) | (np.abs(d - .56) < .06), k, 0) * (~f.solid), INKG)
def behind(f, draw):                                                # light that passes at the back of him: it never covers what is solid
    k, l, c = f.solid.copy(), f.lit.copy(), f.light.copy(); draw(); f.lit = np.where(k, l, f.lit); f.light[k] = c[k]
def attack(i):
    f = idle(0) if i == 0 else figure(**AT[i])
    if i == 4: behind(f, lambda: sweep(f, CX - 26, GROUND - 60, 74, 5.5, 3.95, 17, .95, INKG))
    if i == 5: behind(f, lambda: sweep(f, CX - 34, GROUND - 48, 72, 4.4, 2.9, 13, .6, INKG)); f.glow(blast(CX - 86, GROUND - 5, 27, 1.1, 5, .62) * (~f.solid), INKG); seal(f, -84, 0, .8, 1.35); dust(f, CX - 84, GROUND - 1, 8, 32, 1., 3); sparks(f, [(CX - 84 + 34 * math.cos(a), GROUND - 6 - 22 * abs(math.sin(a * 1.7)), 1.3) for a in range(9)], INKG)
    if i == 6: seal(f, -84, 0, .68, 1.25); dust(f, CX - 84, GROUND - 2, 8, 38, .7, 3)
    if i in (7, 8): seal(f, -84, 0, .62 if i == 7 else .34, 1.2)
    return f
def eddy(i, k, n=7): return tuple((-2 + (44 + 6 * (a % 2)) * math.cos(tau * (a / n) + i * .45), -44 - 8 * (a % 3) + 15 * math.sin(tau * (a / n) + i * .45) - 14 * k, .5 * math.sin(a * 2 + i), 11, 8, 2.4, 0, a % 3 == 0) for a in range(n) if not (abs(-2 + (44 + 6 * (a % 2)) * math.cos(tau * (a / n) + i * .45) + 13) < 24 and -44 - 8 * (a % 3) + 15 * math.sin(tau * (a / n) + i * .45) - 14 * k > -60)) if k > .1 else ()
CT = steps(BASE, None, dict(head=(1, -2, .0), eyes=.9, brow=-.4, wb=(16, -55), eb=(24, -47), st=(-31, -34, 0), slips=-.6, t=.08), dict(lean=2, sq=.94, head=(1, 2, .1), eyes=.6, arms=0, st=(-31, -33, 0), up=(3, 6, 2), jaw=1.6, brow=.3, slips=.8, tw=1., t=.17), dict(sq=.80, wide=1.04, head=(1, 4, .06), up=(16, 22, 10), st=(-31, -49, .06), eyes=.8, jaw=0., slips=1.6, tw=-1.5, t=.25), dict(sq=.75, wide=1.06, head=(1, 6, .02), up=(38, 45, 25), st=(-31, -71, -.04), sign=.6, slips=-1., tw=-3, tail=1., t=.33), dict(up=(35, 42, 23), st=(-31, -68, 0), sign=1., tw=1.5, slips=.4, tail=0., t=.42), dict(tw=0, slips=-.3, tail=.8, t=.5), dict(tw=1, slips=.3, tail=-.4, t=.58), dict(up=(34, 40, 22), st=(-31, -67, 0), tail=.5, t=.67), dict(sq=.80, wide=1.03, head=(1, 4, .04), up=(18, 20, 11), st=(-31, -51, 0), sign=0., eyes=.7, slips=1., t=.75), dict(sq=.95, wide=1., head=(0, 1, .08), up=(3, 3, 2), st=(-31, -36, 0), arms=1, ea=(-20, -37), eb=(22, -45), wb=(13, -52), eyes=.35, slips=.6, tail=.2, t=.88), None)
def cast(i):
    if i in (0, 11): return idle(0)
    k = {3: .3, 4: .8, 5: 1., 6: 1., 7: 1., 8: .8, 9: .35}.get(i, 0); f = figure(**{**CT[i], 'fly': eddy(i, k)})
    if 4 <= i <= 8:                                                # the hours go by outside
        for a in range(12): an = tau * a / 12 + .1; x, y = CX - 2 + 66 * math.cos(an), GROUND - 48 + 50 * math.sin(an); on = (a - i) % 12 in (0, 1, 2); f.glow(np.where(np.hypot(X - x, Y - y) < (3.2 if on else 1.8), .95 if on else .45, 0) * (~f.solid) * (Y < GROUND - 1), EYE)
    return f
HT = steps(BASE, dict(x=7, lean=12, sq=.97, head=(4, -2, .34), jaw=5., eyes=1.1, brow=-1., st=(-32, -60, .5), ea=(-23, -52), eb=(27, -58), wb=(27, -73), tw=5, mug=.3, slips=-2.4, tail=-1.4, steam=0, fly=((-46, -60, .4, 12, 8, 2.4, 0, 0), (-34, -86, -.6, 11, 8, 2.4, 0, 1)), t=.1), dict(x=12, lean=17, sq=.94, head=(6, 0, .46), jaw=6., st=(-31, -70, .9), ea=(-19, -57), wb=(30, -72), tw=9, mug=.55, slips=-3., tail=-2., fly=((-56, -68, .9, 12, 8, 2.4, 0, 0), (-30, -104, .3, 11, 8, 2.4, 0, 1), (14, -112, -.5, 11, 8, 2.4, 0, 0)), t=.2), dict(x=9, lean=8, sq=.95, head=(3, 1, .22), jaw=2.6, eyes=.9, st=(-31, -52, .4), ea=(-20, -46), eb=(26, -50), wb=(22, -60), tw=2, mug=.2, slips=1.6, tail=.8, fly=((-60, -48, .3, 12, 8, 2.4, 0, 0), (-32, -88, -.4, 11, 8, 2.4, 0, 1), (22, -96, .4, 11, 8, 2.4, 0, 0)), t=.35), dict(x=5, lean=2, sq=.97, head=(1, 1, .12), jaw=0., eyes=.7, brow=1., st=(-31, -38, .1), ea=(-20, -39), eb=(23, -46), wb=(15, -53), tw=-3, mug=-.12, slips=1., tail=.4, fly=((-58, -22, -.2, 12, 8, 2.4, 0, 0), (-34, -60, .4, 11, 8, 2.4, 0, 1)), t=.5), dict(x=2, lean=0, sq=.99, head=(0, 0, .1), eyes=.6, brow=.8, st=(-31, -33, 0), tw=1.4, mug=.05, slips=-.5, tail=0., fly=((-56, -2, .1, 12, 7, 1., 0, 0),), t=.7), dict(x=0, sq=1., brow=.4, eyes=.5, tw=.2, mug=0., slips=.1, steam=1., fly=(), ea=(-20, -36), eb=(22, -45), wb=(13, -52), t=.9), None)
def hurt(i): return idle(0) if i == 6 else figure(**HT[i])
DT = steps(BASE, dict(HT[0]), dict(HT[1]), dict(x=8, lean=4, sq=1., head=(2, -1, .05), jaw=1.4, eyes=1.15, brow=-1., st=(-31, -33, 0), arms=1, ea=(-20, -38), eb=(26, -50), wb=(22, -62), tw=-7, mug=-.16, slips=0., tail=-1., fly=(), steam=0), dict(x=7, lean=8, sq=.95, head=(4, 0, .30), jaw=4., eyes=1.2, tw=-17, mug=-.5, wb=(20, -72), eb=(28, -58), tail=-1.6, fly=((-10, -110, .6, 12, 8, 2.4, 0, 0), (-28, -94, -.4, 11, 8, 2.4, 0, 1))), dict(x=6, lean=4, sq=.80, wide=1.05, head=(3, 5, .2), jaw=5., tw=-34, mug=-1.4, heap=.12, fly=((-46, -84, .6, 12, 8, 2.4, 0, 0), (-30, -58, -.4, 11, 8, 2.4, 0, 1), (4, -96, .9, 11, 8, 2.4, 0, 0), (-58, -52, .2, 11, 8, 2.4, 0, 0))), dict(arms=0, x=4, sq=.52, wide=1.1, head=(0, 12, .1), towers=.25, tw=0, heap=.72, slips=2., st=(-56, -34, -1.1), fly=((-60, -50, .2, 12, 8, 2.4, 0, 0), (-24, -72, -.6, 11, 8, 2.4, 0, 1), (18, -70, .4, 11, 8, 2.4, 0, 0), (48, -46, -.3, 11, 8, 2.4, 0, 0), (-4, -92, .1, 11, 8, 2.4, 0, 0))), dict(back=1, st=(-61, -9.4, -1.55), sq=.38, head=(0, 14, 0), towers=0., heap=1., fly=((-56, -26, -.3, 12, 8, 2.4, 0, 0), (-28, -50, .4, 11, 8, 2.4, 0, 1), (26, -52, -.4, 11, 8, 2.4, 0, 0), (2, -74, -.2, 11, 8, 2.4, 0, 0))), dict(flag=(-4, -34, -.1), fly=((-34, -36, -.2, 11, 8, 2.4, 0, 1), (30, -34, .3, 11, 8, 2.4, 0, 0), (8, -58, .3, 11, 8, 2.4, 0, 0))), dict(flag=(-4, -35, .35), fly=((14, -46, -.2, 11, 8, 2.4, 0, 0),)), dict(flag=(-4, -34, -.5), fly=()), dict(flag=(-4, -30, -1.3)))
def death(i):
    f = figure(**DT[min(i, len(DT) - 1)])
    if 6 <= i <= 8: dust(f, CX, GROUND - 1, 11, 52, 1.2 - .3 * (i - 6), 4)
    f.gone = {11: .10, 12: .27, 13: .47, 14: .68, 15: .90, 16: 9}.get(i, 0); return f
CLIPS = dict(idle=(idle, 24), attack=(attack, 10), cast=(cast, 12), hurt=(hurt, 7), death=(death, 17)); STRIKES = dict(attack=[5]); VOICE, LIGHT, BITS = 'taxdemon', INKG, PAPER
