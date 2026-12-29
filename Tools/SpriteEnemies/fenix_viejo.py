"""Fénix Cansado: reborn so many times that he no longer bothers to get out of the egg. The hat is what was left of the last one."""
import kit; CANVAS = (344, 194, 206, 172); kit.canvas(*CANVAS)
from kit import *
PLUM = ramp('260a20', '5a1a34', '983248', 'cc6460', 'eaa48a', 'f9dcc0'); GOLD = ramp('4a2014', '9a5a20', 'd89c3c', 'f6d878', 'fff8cc'); GREY = ramp('343044', '686278', 'a49cac', 'dcd4d8'); TEAL = ramp('0c2a44', '1c6484', '48b0b8', 'baf0d8'); SHELL = ramp('3c3e5a', '7e84a0', 'bcc0c8', 'e8e6da', 'fffdf2'); HORN = ramp('38180e', '84481c', 'c88836', 'efc46a', 'fff0b8'); ASH = ramp('211e2e', '3e3a50', '66627a', '9490a4'); FLAME = ramp('5a1030', 'c8303c', 'ff7e36', 'ffcc58', 'fff8d4'); FUME = ramp('3a3050', '5c5078', '8a7ea4', 'bcb2cc')
PALETTE = PLUM + GOLD + GREY + TEAL + SHELL + HORN + ASH + FUME
#  x, y, er: where the egg is and its turn. sit: how much of him has sunk in it; lean: of the body; head: place and turn; jaw; lid: eyelid (0 shut); w1: near wing (wrist, first and last tip of its long feathers); w2: far wing (elbow, wrist, tips); legs: how much they kick; tail: how the long feathers lag; cap: the shell he wears (how far from his head, turn); pilot: the flame on it
BASE = dict(x=0., y=0., er=0., sit=0., lean=0., sq=1., head=(-9., -69., -.05), jaw=.08, lid=.42, w1=((30., -46.), (24., -9.), (39., -13.)), w2=((-15., -37.), (-13., -55.), (-5., -63.), (0., -50.)), legs=0., tail=(0., 0., 0.), cap=(0., 0., 0.), pilot=1., t=0., grey=0., drop=None, heap=1., body=1.)
def figure(**kw):
    p = dict(BASE); p.update(kw); f = Fig(); er = about((6, -18), p['er']); E1 = lambda q: (CX + p['x'] + q[0], min(GROUND + .5, GROUND - p['y'] + q[1])) + tuple(q[2:]); E = lambda *L: [E1(er(q)) for q in L]; t = p['t']
    def b1(q): h = max(0, -q[1] - 30) / 45; return er((q[0] + p['lean'] * h ** 1.4, -30 + (q[1] + 30) * p['sq'] + p['sit']) + tuple(q[2:]))
    B = lambda *L: [E1(b1(q)) for q in L]
    def quill(pts, wid, r, lo, tip=None):                          # one long feather: vane, shaft and its split edge
        m, u, d = f.limb(pts, wid, r, lo, lambda q, d: .16 * (np.floor(q * 15) % 2) - .08, n=30); f.stroke(pts, r[min(4, len(r) - 1)], .45, m)
        if tip: k = m & (u > .80); f.rgb[k & (u < .9)] = tip[1]; f.rgb[k & (u >= .9)] = tip[2]
        return m
    def wing(s0, el, wr, t1, t2, lo):                              # s0 shoulder, el elbow, wr wrist; t1, t2: the first and the last of the long feathers
        if el: arm = [s0, ((s0[0] + el[0]) / 2, (s0[1] + el[1]) / 2 + 3), el, ((wr[0] + el[0]) / 2 - 1, (wr[1] + el[1]) / 2), wr]
        else: arm = [s0, ((s0[0] + wr[0]) / 2 + (wr[1] - s0[1]) * .06, (s0[1] + wr[1]) / 2 - 2), wr]
        c = ((wr[0] + s0[0]) / 2, (wr[1] + s0[1]) / 2); a1, a2 = math.atan2(t1[1] - c[1], t1[0] - c[0]), math.atan2(t2[1] - c[1], t2[0] - c[0]); a2 = a1 + (a2 - a1 + math.pi) % tau - math.pi; r1, r2 = math.dist(t1, c), math.dist(t2, c); far = abs(a1 - (math.atan2(s0[1] - c[1], s0[0] - c[0]))) % tau
        n = 7; T = [(c[0] + (r1 + (r2 - r1) * u) * (1 + .10 * math.sin(math.pi * u)) * math.cos(a1 + (a2 - a1) * u), c[1] + (r1 + (r2 - r1) * u) * (1 + .10 * math.sin(math.pi * u)) * math.sin(a1 + (a2 - a1) * u)) for u in (k / (n - 1) for k in range(n))]
        near1 = math.dist(t1, wr) < math.dist(t2, wr); O = [curve(arm, 1 - .72 * (k if near1 else n - 1 - k) / (n - 1)) for k in range(n)]; w = max(2.7, min(5.2, abs(a2 - a1) * (r1 + r2) / 2 / n * .72)); order = range(n - 1, -1, -1) if near1 else range(n)
        f.form([tuple(O[0])] + [(o[0] + (e[0] - o[0]) * .8, o[1] + (e[1] - o[1]) * .8) for o, e in zip(O, T)] + [tuple(O[-1])], PLUM, 4, lo - .30)
        for k in order: o, e = O[k], T[k]; quill([o, ((o[0] + e[0]) / 2, (o[1] + e[1]) / 2), e], (w * .8, w, w * .45), PLUM, lo + .02 * (k % 2), GREY)
        for k in order: o, e = O[k], T[k]; f.limb([o, (o[0] + (e[0] - o[0]) * .26, o[1] + (e[1] - o[1]) * .26), (o[0] + (e[0] - o[0]) * .46, o[1] + (e[1] - o[1]) * .46)], (w * .9, w, w * .5), GOLD, lo - .04 + .05 * (k % 2), n=16)
        f.limb(arm, (5, 5, 4.6, 3.8, 3.4) if el else (6.2, 5.6, 4.2), PLUM, lo + .06, lambda q, d: .2 * (np.floor(q * 7 + d * 1.5) % 2) - .1, n=32)
    # ash of all the other times
    if p['heap'] > .1:
        s = p['heap']; f.form([(CX - 37, GROUND + .5), (CX - 34, GROUND - 3 * s), (CX - 28, GROUND - 5.4 * s), (CX - 20, GROUND - 9 * s), (CX + 4, GROUND - 9 * s), (CX + 30, GROUND - 7 * s), (CX + 46, GROUND - 3 * s), (CX + 54, GROUND + .5)], ASH, 5, .02, .5)
        for a, b in ((-30, -2), (-24, -5), (40, -3), (-34, -1), (47, -1)): f.glow(np.where(np.hypot((X - CX - a) / 1.7, Y - GROUND - b) < 1, .45 + .3 * math.sin(tau * (t + a * .13)), 0), FLAME)
    # inside of the shell, and the tail that pours out behind
    f.form(E((-25, -34), (-22, -44, 1), (-15, -40), (-9, -47, 1), (-1, -42), (8, -49, 1), (15, -42), (24, -46, 1), (31, -39), (38, -42, 1), (38, -30), (6, -22)), SHELL, 4, -.42)
    a, b, c = p['tail']
    for (x1, y1), (x2, y2), (x3, y3), w, lo in (((39, -62), (53, -47), (62, -17), 3.2, -.16), ((37, -57), (47, -38), (53, -9), 3.4, -.06), ((35, -52), (43, -32), (44, -3), 3.6, .03)):
        L = B((22, -46), (x1 - 8 + a * .3, y1 + 2)) + E((x1 + 4 + a, y1 + 8 + .5 * a), (x2 + b, y2 + b * .5), (x3 + c, y3 + .4 * abs(c))); mt = f.limb(L, (3., 3.8, 3.4, 2.6, 2.), PLUM, lo - .04, lambda q, d: .14 * (np.floor(q * 15 + d * .8) % 2) - .07, n=44)[0]; f.stroke(L, GOLD[2], .5, mt)
        (x, y), (x0, y0) = L[-1], curve(L, .9); g = math.atan2(y - y0, x - x0); cs, sn = math.cos(g), math.sin(g); D = lambda *Q: [(x + u * cs - v * sn, min(GROUND + .5, y + u * sn + v * cs)) + z for u, v, z in Q]
        f.form(D((-13, 0, ()), (-9, -5, ()), (-4, -4, (1,)), (-2, -7.6, ()), (3, -5.6, (1,)), (6, -5, ()), (11, 0, (1,)), (6, 5, ()), (3, 5.6, (1,)), (-2, 7.6, ()), (-4, 4, (1,)), (-9, 5, ())), PLUM, 4, .10 + lo); q = D((0, 0, ()))[0]; f.orb(q[0], q[1], 4.4, 3.6, GOLD, lo + .05, rot=g); f.orb(q[0], q[1], 2.6, 2.1, TEAL, lo + .1, rot=g)
    if p['body'] > .05:
        # far wing: the elbow on the edge and the cheek on the hand
        s2 = B((-2, -52))[0]; el, wr, t1, t2 = p['w2']; el, wr, t1, t2 = B(el, wr, t1, t2)
        wing(s2, el, wr, t1, t2, -.16)
        # the body: a hen's more than an eagle's, sunk in the shell
        m = f.form(B((-13, -28), (-15, -42), (-10, -53), (2, -60), (16, -60), (27, -52), (31, -40), (28, -26), (8, -18)), PLUM, 12, .02)
        for r_ in range(5):                                        # rows of loose feathers
            for k in range(7): q = B((-13 + k * 6.4 + 3.2 * (r_ % 2), -53 + r_ * 6))[0]; e = np.hypot((X - q[0]) / 4.2, (Y - q[1]) / 4.4); f.flat(m & (np.abs(e - 1) < .16) & (Y > q[1] + .8), PLUM[1]); f.flat(m & (np.abs(e - .66) < .12) & (Y > q[1] + 1) & (X < q[0] + .5), PLUM[4])
        for x, y in ((14, -40), (-4, -36)):                        # where he is going bald
            q = B((x, y))[0]; e = np.hypot((X - q[0]) / 4.4, (Y - q[1]) / 3) < 1; f.flat(m & e, PLUM[4]); f.flat(m & e & CHECK & (Y > q[1]), PLUM[3])
        hx_, hy_, hr = p['head']; hq = b1((hx_, hy_)); H0 = E1(hq); r = hr + p['er']; c, s = math.cos(r) * 1.18, math.sin(r) * 1.18; K = lambda *L: [(H0[0] + q[0] * c - q[1] * s, H0[1] + q[0] * s + q[1] * c) + tuple(q[2:]) for q in L]
        # neck, with its ruff of old gold
        n0, n1 = B((8, -54))[0], B((12, -66))[0]; f.limb([n0, ((n0[0] + n1[0]) / 2 + 2, (n0[1] + n1[1]) / 2), ((n1[0] + H0[0]) / 2 + 3, min(n1[1], H0[1]) + 3), K((4, 3))[0]], (10, 8, 7, 7.4), PLUM, -.02, lambda q, d: .16 * (np.floor(q * 9 + 2 * d) % 2) - .08, n=34)
        for k, (x, y, z) in enumerate(((-9, -52, 7), (-3, -53, 9), (4, -54, 10), (11, -55, 9.6), (18, -55, 8), (24, -52, 6.4))): f.form(B((x - 4, y - 3), (x + 4, y - 4), (x + 3.6, y + z * .5), (x - .4, y + z, 1), (x - 4, y + z * .5)), GOLD, 3, .10 - .06 * k)
        # crest: three long hairs with a drop at the end
        for (u, v), (u1, v1), (u2, v2), z in (((9, -9), (20, -15), (27, -6), 2.4), ((10, -6), (19, -8), (23, 3), 2.2), ((9, -3), (16, -1), (18, 9), 2.)): q = K((u, v), (u1 + a * .4, v1), (u2 + b * .7, v2 + abs(b) * .3)); f.limb(q, (1.5, 2., 2.8, .6), PLUM, .08, n=26); f.stroke(q, GOLD[3], .45); f.orb(q[2][0] - .4, q[2][1] - 1.6, z * .7, z * .8, GOLD, .1)
        # beard
        j = p['jaw']
        for u, v, z, w in ((-3, 8, 14, .5), (-7, 8 + 5 * j, 17, 0.), (-11, 7 + 8 * j, 12, -.4)): q = K((u, v), (u - 1.6 + a * .15, v + z * .5), (u + 1 + b * .5 + w, v + z)); f.limb(q, (2.4, 2., .6), GREY, .12, n=18)
        # head
        if j > .12: f.flat(ring(K((-5, 1), (-14, 2), (-17, 6 + 8 * j), (-9, 9 + 10 * j), (-2, 6))), PLUM[0]); f.form(K((-6, 5 + 6 * j), (-10, 4 + 9 * j), (-14, 6 + 10 * j), (-10, 8.4 + 10 * j)), PLUM, 2, .3)
        f.form(K((-3, 3), (-8, 5 + 7 * j), (-15.4, 5.6 + 12 * j, 1), (-12, 9 + 11.6 * j), (-5, 9.4 + 7 * j), (1, 7)), HORN, 3, -.12)
        h = f.form(K((-7, -3), (-5, -9), (2, -12), (9, -8), (11, 0), (8, 8), (1, 10), (-6, 6)), PLUM, 7, .10)
        f.form(K((-5, -6), (-11, -6.6), (-17.6, -2.6), (-20.6, 4), (-19.4, 10, 1), (-16.6, 5.4), (-10, 3.6), (-4.6, 4)), HORN, 4, .08); f.stroke(K((-17, 4.6), (-10, 2.8), (-4.6, 3.4)), HORN[1], .5); q = K((-10.6, -2.6))[0]; f.flat((np.abs(X - q[0]) < 1.6) & (np.abs(Y - q[1]) < .7), HORN[0]); f.stroke(K((-8, -5.4), (-13.6, -4.4), (-17, -.6)), HORN[4], .55)
        q = K((-.4, -2))[0]; o = p['lid']; f.flat((np.hypot((X - q[0]) / 5.6, (Y - q[1]) / 5.4) < 1) & h, PLUM[1]); e = (np.hypot((X - q[0]) / 4.6, (Y - q[1] - .3) / 4.4) < 1) & h; f.flat(e, SHELL[4])
        f.flat(e & (np.hypot(X - q[0] + 1.3, (Y - q[1] - 1)) < 2.4), TEAL[1]); f.flat(e & (np.hypot(X - q[0] + 1.6, Y - q[1] - 1) < 1.25), PLUM[0])
        lid = e & (Y - q[1] < 5.2 - 9.4 * o); f.flat(lid, PLUM[3]); f.flat(e & (np.abs(Y - q[1] - 5.2 + 9.4 * o) < .8), PLUM[0]); f.flat(lid & (np.abs(Y - q[1] + .6) < .5) & (o < .5), PLUM[2])
        for d in (0, 2.2): f.stroke(K((-5.6, 3 + d), (-1, 5 + d), (4, 3.2 + d)), PLUM[1 if d == 0 else 2], .6)
        f.limb(K((-6.6, -7), (-1, -9.6 + 2.4 * (1 - o)), (6, -7 + 1.4 * (1 - o)), (11 + a * .1, -1), (12.4 + a * .3, 5)), (1.2, 2.3, 2.3, 1.7, .7), GREY, .16, n=24)
        # the hat
        cx_, cy_, cr = p['cap']; cz = about((3, -11), cr, (cx_, cy_)); hat(f, K(*[cz(q) for q in ((-9.4, -8), (-6, -11.4, 1), (-3, -7.4, 1), (1, -11, 1), (4.6, -6.6, 1), (8, -9.6, 1), (13, -5, 1), (14.4, -13), (10, -21), (3, -24.6), (-4.6, -21.6), (-9.4, -15))])); q = K(cz((3.4, -23.4)))[0]
        if p['pilot'] > .05: g = p['pilot']; f.glow(tongue(q[0], q[1] + 1, 11 * g, 3.1 * min(1.2, .4 + .6 * g), 1.6 * math.sin(tau * t * 2) + b * .4, t * 3), FLAME)
    # his feet, over the edge: he is not using them
    if p['body'] > .05:
        for x, y, k, lo in ((-17, -37, 1.4, -.14), (-10, -36, 0., .04)):
            g = p['legs'] * 9 * (1 if k else -.7); L = E((x + 4, y + 2), (x - 6, y - 3.4 - .4 * g), (x - 14 - .4 * g, y + 5 - g), (x - 17 - .5 * g, y + 12 - 1.5 * g)); f.limb(L, (3.4, 2.5, 1.9, 1.8), HORN, lo, lambda q, d: .2 * (np.floor(q * 12) % 2) - .1, n=26); (u, v) = L[-1]
            for d, z in ((-1.1, 8), (-.35, 9), (.5, 7.4)): d = d + 1.9 + .5 * p['legs']; T = [(u, v), (u + math.cos(d) * z * .55, v + math.sin(d) * z * .55 - 1), (u + math.cos(d) * z, v + math.sin(d) * z)]; f.limb(T, (1.9, 1.6, 1.3), HORN, lo + .05, n=12); f.slab([(T[2][0] - 1.1, T[2][1] - .6), (T[2][0] + 1.1, T[2][1] - .6), (T[2][0] + math.cos(d) * 3.2, T[2][1] + math.sin(d) * 3.2 + .6)], GREY, .3)
    # the shell: a tub with a bitten edge
    m = f.form(E((-27, -34, 1), (-22, -30, 1), (-17, -36.6, 1), (-10, -30.6, 1), (-3, -36, 1), (4, -29.6, 1), (11, -35.4, 1), (18, -30, 1), (25, -37, 1), (31, -31, 1), (39, -37.4, 1), (39.6, -24), (34, -9), (21, -.6), (6, .6), (-9, -.6), (-22, -9), (-27.6, -24)), SHELL, 13, .05)
    for x, y, w in ((-18, -20, 2.4), (-9, -10, 1.7), (3, -21, 2.), (12, -8, 2.6), (27, -14, 2.), (31, -25, 1.6), (-3, -4.4, 1.5), (18, -20, 1.4), (-22, -27, 1.2)): q = E((x, y))[0]; f.flat(m & (np.hypot((X - q[0]) / w, (Y - q[1]) / (w * .8)) < 1), TEAL[2]); f.flat(m & (np.hypot((X - q[0] - .6) / w, (Y - q[1] - .5) / (w * .8)) < .7), TEAL[1])
    for L in (((-10, -30.6), (-7, -25), (-10, -20), (-6, -15)), ((18, -30), (15, -26), (19, -22)), ((31, -31), (29, -24.6), (33, -20), (30.4, -14.6))): f.stroke(E(*L), SHELL[0], .7); f.stroke([(x - 1.1, y) for x, y in E(*L)], SHELL[4], .4)
    if p['body'] > .05:
        # near wing, hanging out of the tub like a wet towel
        s1 = B((19, -54))[0]; wr, t1, t2 = B(*p['w1'])
        wing(s1, None, wr, t1, t2, .04)
    if p['drop']: x, y, r, k = p['drop']; x, y = CX + x, min(GROUND - 1, GROUND + y); L = [(x - 6 * math.cos(r), y - 6 * math.sin(r)), (x, y + 1.4), (x + 6 * math.cos(r), y + 6 * math.sin(r))]; k < 1 and quill(L, (.8, 2.4, 1.), PLUM if k < .5 else GREY, .1); k > .3 and f.glow(tongue(x, y, 7 * math.sin(math.pi * min(1, k)) + 2, 2.4, 1, t * 4), FLAME)
    f.p = p; return f
def hat(f, L):
    m = f.form(L, SHELL, 7, .08); x, y = np.mean([q[0] for q in L]), np.mean([q[1] for q in L])
    for a, b, w in ((-4, -2, 1.7), (5, -4, 1.4), (1, -8, 1.2)): f.flat(m & (np.hypot(X - x - a, Y - y - b) < w), TEAL[2])
def idle(i):
    t, b, l, l2, l3 = sway(i); n = {9: .15, 10: .35, 11: .6, 12: .85, 13: 1., 14: 1.05, 15: 1.05, 16: -.45, 17: -.25, 18: -.08}.get(i, 0)      # his head falls, and he picks it up: he was not asleep
    d = None if i < 3 or i > 19 else (58 - 1.4 * (i - 3) + 7 * math.sin((i - 3) * .9), -50 + 3.1 * (i - 3), .5 * math.cos((i - 3) * .9), (i - 3) / 15.5)                                                      # another feather
    return figure(sq=1 + .022 * b, lean=.8 * l, head=(-9 - 2.6 * n + .5 * l2, -69 + 6 * n - 1.2 * b, -.05 - .34 * n), lid=max(0, .42 - .42 * n) if n >= 0 else .42 - .9 * n, jaw=.08 + .10 * max(0, n), w1=((30, -46 - .8 * b), (24 + l2, -9 - .5 * b), (39 + 1.2 * l2, -13 - .5 * b)), tail=(1.4 * l, 1.8 * l2, 2.2 * l3), legs=.10 * l2 + (.35 if i in (16, 17) else 0), pilot=1 + .15 * l3 - .35 * max(0, n), cap=(0, -2.4 if i == 16 else 0, .10 * n if n > 0 else 0), t=t, drop=d)
OPENW = dict(w1=((42., -76.), (58., -98.), (72., -56.)), w2=((-26., -68.), (-36., -84.), (-60., -96.), (-62., -62.)))
AT = steps(BASE, None, dict(head=(-6, -66, .05), lid=.2, jaw=.3, lean=2, sq=.95, t=.1, w1=((36, -48), (44, -18), (54, -30)), tail=(2, 3, 4)), dict(OPENW, y=9, x=3, er=.05, head=(-8, -74, .06), lid=.4, sq=1.05, lean=4, jaw=.1, tail=(-3, -7, -10), legs=.4, t=.2), dict(y=30, x=9, er=.13, w1=((40, -46), (46, -14), (62, -22)), w2=((-18, -44), (-30, -38), (-52, -16), (-34, -16)), head=(-9, -72, .02), lid=.22, sq=1.02, lean=2, tail=(-6, -12, -16), legs=.9, t=.3, pilot=1.2),
    dict(OPENW, x=-22, y=30, er=-.34, w1=((34, -84), (40, -112), (62, -78)), w2=((-14, -80), (-22, -92), (-30, -118), (-44, -92)), head=(-12, -66, -.12), lid=.08, jaw=.2, sq=.97, lean=-6, tail=(6, 12, 18), legs=-.6, t=.4, pilot=.7), dict(x=-50, y=0, er=-.20, w1=((34, -70), (52, -92), (64, -58)), w2=((-26, -58), (-36, -70), (-60, -78), (-58, -46)), head=(-14, -63, -.16), lid=0., jaw=.6, sq=.84, lean=-10, sit=0, tail=(8, 14, 12), legs=-.9, t=.5, cap=(2, -9, -.25), pilot=1.4), dict(x=-50, er=-.08, w1=((36, -52), (50, -30), (60, -40)), w2=((-22, -44), (-32, -48), (-52, -38), (-40, -28)), head=(-14, -61, -.2), jaw=.15, sq=.9, tail=(3, 5, 4), legs=-.4, cap=(0, -2, -.1), pilot=1., t=.6),
    dict(x=-34, y=9, er=.10, w1=((40, -74), (56, -88), (70, -52)), w2=((-26, -66), (-36, -78), (-58, -82), (-56, -52)), head=(-10, -70, .02), lid=.3, jaw=.05, sq=1.02, lean=3, tail=(-5, -9, -10), legs=.6, cap=(0, 0, 0), t=.7), dict(x=-13, y=5, er=.05, w1=((38, -48), (44, -16), (58, -24)), w2=((-18, -42), (-26, -40), (-44, -22), (-30, -20)), head=(-9, -71, .0), lid=.4, sq=1.0, lean=2, tail=(-3, -5, -7), legs=.3, t=.82), dict(x=-1, y=0, er=0., w1=((31, -46), (27, -9), (42, -13)), w2=BASE['w2'], head=(-10, -66, -.12), lid=.3, sq=.96, lean=0, tail=(2, 3, 3), legs=.1, t=.93))
def attack(i):
    f = idle(0) if i == 0 else figure(**{**AT[i], 'heap': 1 if i in (1, 9) else {2: .8, 8: .8}.get(i, .6)})
    if i in (2, 7): dust(f, CX + (0 if i == 2 else -34), GROUND - 1, 8, 34, .9, 3, FUME)
    if i == 4: f.glow(sum(tube([(CX - 6 + 12 * k, GROUND - 78 + 6 * k), (CX - 1 + 12 * k, GROUND - 92 + 6 * k), (CX + 6 + 12 * k, GROUND - 106 + 6 * k)], (1., .3), 18)[0] * .55 for k in range(-1, 3)) * (~f.solid), FLAME)
    if i == 5: f.glow(blast(CX - 80, GROUND - 16, 50, 1.05, 4, .7) * (~f.solid), FLAME); dust(f, CX - 48, GROUND - 1, 11, 54, 1.2, 4, FUME); [f.form([(CX - 48 + a, GROUND + b), (CX - 44 + a, GROUND + b - 4, 1), (CX - 40 + a, GROUND + b + 1), (CX - 44 + a, GROUND + b + 3)], SHELL, 2, .1) for a, b in ((-46, -34), (-34, -54), (44, -30), (-52, -12))]; sparks(f, [(CX - 50 + 52 * math.cos(k * .7), GROUND - 14 - 44 * abs(math.sin(k * .7)), 1.3) for k in range(9)], FLAME)
    if i == 6: f.glow(blast(CX - 86, GROUND - 18, 50, .40, 6, .7) * (~f.solid), FLAME); dust(f, CX - 48, GROUND - 2, 10, 60, .8, 4, FUME); [f.form([(CX - 48 + a, GROUND - 3), (CX - 44 + a, GROUND - 7, 1), (CX - 40 + a, GROUND - 2), (CX - 44 + a, GROUND)], SHELL, 2, .1) for a in (-52, 44)]
    return f
YAWN = dict(head=(-6., -76., .42), jaw=1.35, lid=0., sq=1.10, lean=3., legs=1.1)
CT = steps(BASE, None, dict(head=(-8, -72, .08), jaw=.3, lid=.25, sq=1.02, legs=.2, t=.1), dict(OPENW, w1=((44, -66), (62, -70), (66, -36)), w2=((-22, -56), (-34, -64), (-58, -66), (-52, -40)), head=(-6, -76, .24), jaw=.75, lid=.08, sq=1.07, lean=4, legs=.6, tail=(-2, -4, -5), t=.2), dict(OPENW, **YAWN, t=.3), dict(jaw=1.5, head=(-5, -78, .5), sq=1.12, pilot=.5, t=.38), dict(head=(-14, -70, .02), jaw=1.3, lean=-4, sq=1.04, w1=((44, -62), (64, -56), (62, -26)), w2=((-20, -50), (-32, -52), (-54, -44), (-42, -28)), legs=.6, pilot=.3, t=.46, cap=(1, -2, -.08)), dict(head=(-16, -66, -.08), jaw=1.05, lean=-7, sq=1., t=.54, pilot=.5), dict(head=(-16, -65, -.1), jaw=.8, w1=((36, -50), (46, -20), (56, -28)), w2=BASE['w2'], legs=.3, pilot=.7, lid=.1, t=.62), dict(head=(-14, -66, -.08), jaw=.45, lean=-4, sq=.98, t=.7, cap=(0, 0, 0)), dict(head=(-11, -66, -.10), jaw=.2, lid=.2, lean=-2, sq=.96, w1=((31, -46), (27, -9), (42, -13)), legs=.1, tail=(1, 2, 2), pilot=.9, t=.8), dict(head=(-9.6, -68, -.08), jaw=.1, lid=.34, lean=0, sq=.985, w1=BASE['w1'], legs=0, tail=(0, 0, 0), pilot=1., t=.92), None)
def cast(i):
    if i in (0, 11): return idle(0)
    f = figure(**CT[i])
    if i in (3, 4): q = (CX - 9, GROUND - 92 - 2 * i); [f.glow(tube([(q[0] - 26 - 5 * k + 5 * i, q[1] - 7 + 9 * k), (q[0] - 20 - 5 * k + 5 * i, q[1] - 5 + 8 * k), (q[0] - 14 - 5 * k + 5 * i, q[1] - 1 + 6 * k)], (.5, 1.), 14)[0] * .55, FUME[1:] + FUME[-1:]) for k in range(3)]
    k = i - 5
    if 0 <= k <= 5:                                                # the yawn: it leaves slowly and it is contagious
        n = 5 + min(3, k); S = [(CX - 38 - (9 + 2.6 * k) * a - 4 * k, GROUND - 74 + 3.6 * a + 6 * math.sin(a * 1.1 + k * .7) + 1.6 * k, (4.5 + 1.9 * a + 1.2 * k) * (1 if k < 3 else 1.1 - .28 * (k - 2)), .95) for a in range(1 if k > 2 else 0, n)]; f.smoke(S, FUME, seed=3)
        if k < 4: sparks(f, [(S[a][0] + 3 * math.sin(a * 5 + i), S[a][1] - S[a][2] - 3 - 2 * (a % 2), 1.1) for a in range(1, len(S), 2)], FLAME)
    return f
HT = steps(BASE, dict(x=7, er=.18, head=(1, -76, .42), jaw=1.1, lid=1.05, lean=8, sq=1.04, w1=((46, -62), (64, -66), (68, -34)), w2=((-18, -58), (-28, -68), (-50, -76), (-48, -48)), tail=(6, 10, 14), legs=1.4, cap=(2, -9, .3), pilot=.5, t=.1), dict(x=13, y=3, er=.28, head=(4, -74, .55), jaw=1.2, lid=0., lean=11, w1=((48, -70), (66, -84), (74, -46)), tail=(9, 15, 20), legs=1.7, cap=(4, -16, .55), pilot=.3, t=.2), dict(x=12, y=0, er=.12, head=(-4, -66, .08), jaw=.4, lid=.8, lean=3, sq=.92, w1=((36, -50), (44, -20), (54, -30)), w2=((-16, -44), (-24, -46), (-42, -34), (-32, -24)), tail=(-2, -4, -4), legs=.7, cap=(2, -8, .3), pilot=.7, t=.36), dict(x=8, er=-.06, head=(-10, -66, -.14), jaw=.1, lid=.62, lean=-2, sq=.95, w1=((31, -46), (26, -10), (42, -15)), w2=BASE['w2'], tail=(-3, -4, -3), legs=.2, cap=(0, 0, .12), pilot=.9, t=.5), dict(x=4, er=.02, head=(-9, -68, -.06), lid=.5, lean=0, sq=.98, tail=(1, 1, 0), legs=.05, cap=(0, 0, 0), t=.7), dict(x=1, er=0., sq=.99, lid=.45, tail=(0, 0, 0), w1=BASE['w1'], legs=0, pilot=1., t=.9), None)
def hurt(i): return idle(0) if i == 6 else figure(**{**HT[i], 'drop': None if i > 4 else (-14 - 7 * i, -92 + 17 * i, .6 - .3 * i, .1 + .1 * i)})
DT = steps(BASE, dict(HT[0]), dict(HT[1]), dict(x=11, y=0, er=.06, head=(-2, -76, .3), jaw=.3, lid=.6, lean=4, sq=1.04, w1=((40, -58), (56, -46), (62, -26)), w2=((-18, -48), (-28, -52), (-48, -44), (-38, -30)), tail=(3, 4, 5), legs=.6, cap=(1, -3, .1), pilot=.8, t=.3), dict(x=10, er=0., head=(-10, -68, .0), jaw=.6, lid=.3, lean=-1, sq=.98, w1=((31, -46), (26, -9), (42, -13)), w2=BASE['w2'], legs=.1, cap=(0, 0, 0), pilot=.55, t=.4, tail=(1, 2, 3)), dict(head=(-14, -60, -.3), jaw=.15, lid=.1, sq=.90, lean=-4, pilot=.3, t=.5, sit=2, grey=.3), dict(head=(-15, -54, -.42), jaw=.05, lid=0., sq=.80, sit=6, pilot=.12, t=.6, grey=.6, legs=-.3, w1=((32, -42), (28, -5), (42, -8))), dict(head=(-14, -49, -.46), sit=12, pilot=0., grey=.85, sq=.72, legs=-.6, w1=((33, -38), (30, -2), (42, -4)), cap=(0, -3, 0)), dict(sit=19, head=(-12, -45, -.4), grey=1., sq=.62, cap=(1, -10, .1), w1=((33, -30), (32, -1), (42, -2)), w2=((-15, -32), (-12, -40), (-4, -44), (0, -36))), dict(body=0., grey=1.), dict(body=0.))
def death(i):
    p = DT[min(i, len(DT) - 1)]; f = figure(**p); g = p.get('grey', 0)
    if g > .2:                                                     # the colour goes out of him, from the tips to the heart
        d = np.hypot(X - CX - 12, (Y - GROUND + 40) * 1.1) + 9 * noise(X * .2, Y * .2, 4); far = f.solid & (d > 78 * (1 - g) + 4)
        for a, c in list(zip(PLUM, [ASH[0], ASH[1], ASH[2], ASH[3], GREY[2], GREY[3]])) + list(zip(GOLD, [ASH[0], ASH[1], ASH[2], GREY[2], GREY[3]])) + list(zip(TEAL, ASH)): f.rgb[far & ((X > CX + 52) | (c != a) & (a not in TEAL)) & (f.rgb == np.array(a, np.uint8)).all(-1)] = c
    ox, oy = CX + 10, GROUND
    if i >= 8:                                                     # what is left: a heap in the tub, and the hat, which falls on it
        k = i - 8; z = min(1, .55 + .25 * k); m = f.form([(ox - 22, oy - 32), (ox - 14, oy - 32 - 8 * z), (ox - 2, oy - 34 - 13 * z), (ox + 10, oy - 34 - 14 * z), (ox + 24, oy - 32 - 7 * z), (ox + 33, oy - 32), (ox + 6, oy - 24)], ASH, 6, .06, .5)
        e = [(-27, -34, 1), (-22, -30, 1), (-17, -36.6, 1), (-10, -30.6, 1), (-3, -36, 1), (4, -29.6, 1), (11, -35.4, 1), (18, -30, 1), (25, -37, 1), (31, -31, 1), (39, -37.4, 1), (39.6, -24), (34, -9), (21, -.6), (6, .6), (-9, -.6), (-22, -9), (-27.6, -24)]; m = f.form([(ox + q[0], oy + q[1]) + tuple(q[2:]) for q in e], SHELL, 13, .05)
        for x, y, w in ((-18, -20, 2.4), (-9, -10, 1.7), (3, -21, 2.), (12, -8, 2.6), (27, -14, 2.), (31, -25, 1.6)): f.flat(m & (np.hypot((X - ox - x) / w, (Y - oy - y) / (w * .8)) < 1), TEAL[2])
        y = (-66, -56, -46.6)[min(2, k)]; r = (.35, .16, .06)[min(2, k)]; z = about((6, y), r); hat(f, [(ox + z(q)[0], oy + z(q)[1]) + tuple(q[2:]) for q in ((-6, y + 7), (-2, y + 3, 1), (2, y + 8, 1), (6, y + 3.4, 1), (10, y + 8, 1), (14, y + 4, 1), (19, y + 8, 1), (20, y - 1), (15, y - 9), (7, y - 12), (-2, y - 9), (-7, y - 1))])
        h = (0, 0, .5, .8, 1., 1., .8, .5, .3)[min(8, k)]
        if h: f.glow(np.where(np.hypot((X - ox + 10) / 3.6, (Y - oy + 38.6) / 2.4) < 1, h * (1.05 - .7 * np.hypot((X - ox + 10) / 3.6, (Y - oy + 38.6) / 2.4)), 0), FLAME)
    if 6 <= i <= 9: f.smoke([(ox - 4 + 11 * math.sin(a * 2.1 + i), GROUND - 50 - 8 * a - 3 * (i - 6), (7 - .8 * a) * (1.15 - .2 * (i - 6)), .9) for a in range(5)], ASH, seed=2)
    f.gone = {11: .10, 12: .27, 13: .47, 14: .68, 15: .90, 16: 9}.get(i, 0); return f
CLIPS = dict(idle=(idle, 24), attack=(attack, 10), cast=(cast, 12), hurt=(hurt, 7), death=(death, 17)); STRIKES = dict(attack=[5]); VOICE, LIGHT, BITS = 'frostowl', FLAME, PLUM
