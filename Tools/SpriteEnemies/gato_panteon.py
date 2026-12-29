"""Gato Panteonero: nine lives and he has spent all of them on the same cushion."""
import kit; CANVAS = (284, 178, 176, 158); kit.canvas(*CANVAS)
from kit import *
WHITE = ramp('2c2438', '6e6480', 'aca4b2', 'dfd8d2', 'fcf6ea'); GINGER = ramp('4a1c14', '9a4a1c', 'dc8430', 'f8b860'); SOOT = ramp('0e0c16', '26232f', '444050', '6e6a7c'); PINK = ramp('5a2038', 'b05468', 'ee949a', 'ffd0c4'); VELVET = ramp('1e0814', '4c1028', '86203c', 'bc3c50', 'e87c78'); GOLD = ramp('4a2410', 'a0621c', 'e0a030', 'ffdc6a'); CLAW = ramp('8a8078', 'e4dcc4', 'fffef0')
AMBER = ramp('5a2a08', 'c8761a', 'ffc840', 'fff8c8'); AQUA = ramp('0c3a4a', '1e8a98', '5ce0d4', 'e6fff4'); SOUL = ramp('2c3c74', '5e8cc8', 'a8dcf0', 'f4ffff')
PALETTE = WHITE + GINGER + SOOT + PINK + VELVET + GOLD + CLAW
#  lean, sq, wide: he has no bones: he pours to one side, spreads, swells; hd: where the head rests and its turn; e, w: elbow and wrist (near, far) with the turn of the paw; claw: how far they are out; f1, f2: the soles of his feet; yawn; lick: tongue; tail; dent: how much the cushion gives way
BASE = dict(x=0., lean=0., sq=1., wide=1., hd=(-7., -65., 0.), e1=(16., -33.), w1=(-5., -31., 2.9), e2=(-30., -36.), w2=(-29., -25., 1.9), claw=0., f1=(-15., -13., -.25), f2=(-36., -15., -.5), yawn=0., lick=0., eyes=.42, brow=0., ears=0., tail=((28., -22.), (44., -20.), (52., -28.), (46., -40.), (53., -50.)), dent=1., puff=0., over=0, soul=None)
def figure(**kw):
    p = dict(BASE); p.update(kw); f = Fig(); pf = p['puff']
    def at(q): h = max(0., (-10 - q[1]) / 60); s = p['lean'] * h ** 1.25; return (CX + p['x'] + q[0] * p['wide'] + s, min(GROUND + .4, GROUND - 15 + (q[1] + 10) * p['sq'] + abs(p['lean']) * .36 * h * h)) + tuple(q[2:])
    P = lambda *L: [at(q) for q in L]; C = lambda *L: [(CX + q[0], GROUND + q[1]) + tuple(q[2:]) for q in L]; dn = p['dent']
    grain = lambda q, d: .12 * (noise(X * .4, Y * .4, 9) - .5)
    # the cushion of a pew nobody has dared to ask him back for
    f.form(C((-46, -12), (-44, -20), (-26, -19 + dn), (0, -17 + 2 * dn), (24, -19 + dn), (43, -21), (46, -12), (43, -1.6), (24, .2), (0, .4), (-26, .2), (-43, -1.6)), VELVET, 9, .10, .16)
    f.stroke(C((-45.6, -10), (-24, -7), (0, -6.4), (24, -7), (45.6, -10)), GOLD[2], .9); f.stroke(C((-45.6, -9), (-24, -6), (0, -5.4), (24, -6), (45.6, -9)), VELVET[0], .6)
    for u, v in ((-31, -13), (-10, -11.6), (12, -11.6), (32, -13)): f.stroke(C((u - 4, v - 1.4), (u, v), (u + 4, v - 1.8)), VELVET[1], .8); q = C((u, v))[0]; f.orb(q[0], q[1], 1.3, 1.2, GOLD, .1)
    for u in (-45, 45): k = 1 if u > 0 else -1; f.orb(CX + u, GROUND - 13, 2.8, 2.8, GOLD, .1); f.form(C((u - 1.8, -11.4), (u + 1.8, -11.4), (u + 3.6 * k + 2.4, -.8, 1), (u + 1.6 * k, -2), (u + 3 * k - 2.8, -.4, 1)), GOLD, 2, .04); f.stroke(C((u, -11), (u + 2.2 * k, -2.4)), GOLD[1], .5)
    def tail():
        T = C(*p['tail']); m, t, d = f.limb(T, (6.4 + pf * 2, 5.6 + pf * 3, 5.2 + pf * 3, 4.8 + pf * 2, 3.4 + pf), WHITE, -.02, grain, n=70); w = relief(m, 6); b = np.floor(t * 9 + .5 * noise(X * .3, Y * .3, 4)); f.ink(m & (b % 3 == 1), GINGER, w); f.ink(m & ((b % 3 == 2) & (t > .3) | (t > .88)), SOOT, w + .04)
    tail()
    def arm(sh, e, w, wd, lo, patch=None):
        A = P(sh, ((sh[0] * .45 + e[0] * .55), (sh[1] * .45 + e[1] * .55)), e, ((e[0] + w[0]) / 2, (e[1] + w[1]) / 2 + .6), w[:2]); m, t, d = f.limb(A, wd, WHITE, lo, grain, n=60)
        if patch: f.ink(m & (t < .50 + .16 * (noise(X * .22, Y * .22, 5) - .5)), patch, relief(m, 8) + lo)
        a = w[2]; c, s = math.cos(a), math.sin(a); o = A[-1]; K = lambda *L: [(o[0] + u * c - v * s, o[1] + u * s + v * c) + tuple(z) for u, v, *z in L]; cl = p['claw'] if lo > 0 else 0
        for k in range(4 if cl > .05 else 0): v = -4.6 + 3.1 * k; f.form(K((7, v - 1.5), (7 + 5 * cl, v * 1.2 - 1.2), (8 + 9 * cl, v * 1.3 + 2.4 * cl, 1), (7 + 3.4 * cl, v * 1.2 + 1.4), (7, v + 1.5)), CLAW, 2, .2, line=WHITE[0])
        f.form(K((-4, -5.4), (3, -6.6), (9, -5.8), (11, -2), (11, 2.4), (8.6, 6), (2, 6.4), (-4, 5)), WHITE, 5, lo + .08)
        for v in (-2.8, .2, 3.): f.stroke(K((6.4, v), (10.6, v * 1.05)), WHITE[1], .6)
    def sole(q, lo):                                              # toe beans, for whoever wants to see them
        x, y, r = q; c, s = math.cos(r), math.sin(r); o = at((x, y)); K = lambda u, v: (o[0] + u * c - v * s, o[1] + u * s + v * c)
        a = K(0, 0); f.orb(a[0], a[1], 9.4, 10, WHITE, lo + .04, r)
        for k, (u, v) in enumerate(((-7, -6.6), (-2.6, -9.6), (2.8, -9.4), (7, -6))): b = K(u, v); f.orb(b[0], b[1], 3.5, 3.7, WHITE, lo + .10, line=WHITE[1])
        for u, v in ((-6.4, -6.4), (-2.4, -9), (2.6, -8.8), (6.4, -5.6)): b = K(u, v); f.flat(np.hypot(X - b[0], Y - b[1]) < 1.6, PINK[2])
        f.form([K(-4.6, 3), K(-3.4, -2), K(0, -3.8), K(3.6, -2), K(4.8, 3), K(1.6, 4.4), K(-1.4, 4.4)], PINK, 3, .1, line=WHITE[1])
    # far arm and far leg, then one great pear of cat
    arm((-20, -50), p['e2'], p['w2'], (7.4, 6.6, 5.8, 5.2, 5.4), -.12)
    f.form(P((-18, -30), (-32, -27), (p['f2'][0] - 3, p['f2'][1] - 7), (p['f2'][0] + 1, p['f2'][1] + 7), (-20, -7)), WHITE, 8, -.12); sole(p['f2'], -.10)
    b = f.form(P((-13, -56), (-23, -46), (-31 - 2 * pf, -32), (-32 - 2 * pf, -18), (-24, -9), (-8, -7), (12, -7), (28, -8.6), (38, -16), (40 + 2 * pf, -30), (35 + 2 * pf, -44), (24, -55), (8, -60)), WHITE, 22, .04, .06); w = relief(b, 22) + .04
    f.ink(ring(P((44, -46), (30, -50), (18, -44), (20, -32), (14, -22), (24, -14), (46, -16))) & b, GINGER, w); f.ink(ring(P((20, -66), (4, -64), (-2, -54), (8, -46), (20, -45), (28, -52), (34, -58))) & b, SOOT, w + .06); f.ink(ring(P((-36, -34), (-24, -38), (-20, -28), (-27, -20), (-38, -20))) & b, GINGER, w)
    for u, v in ((26, -40), (31, -30), (27, -22)): f.stroke(P((u + 9, v - 3), (u + 3, v), (u - 1, v + 4)), GINGER[1], 1.)
    f.stroke(P((-29, -21), (-16, -16.4), (0, -17), (12, -21)), WHITE[1], .8); f.stroke(P((-28, -35), (-14, -30.6), (2, -31.6)), WHITE[2], .8); q = P((-13, -23))[0]; f.flat(np.hypot((X - q[0]) / 1.8, Y - q[1]) < .9, WHITE[1])
    for u, v in ((-20, -26), (-8, -38), (2, -25), (-24, -14), (4, -13)): f.stroke(P((u, v), (u + 1.4, v + 3)), WHITE[2], .5)
    # near thigh: a ham
    f1 = p['f1']; h = f.form(P((10, -27), (24, -28), (33, -20), (32, -9), (20, -5.6), (f1[0] + 8, f1[1] + 8), (f1[0] + 3, f1[1] - 8), (0, -22)), WHITE, 11, .07, .06); f.ink(ring(P((14, -30), (38, -30), (38, -4), (22, -4), (17, -14), (11, -20))) & h, GINGER, relief(h, 11) + .07); f.stroke(P((22, -26), (20, -19)), GINGER[1], .9); f.stroke(P((28, -24), (25, -16)), GINGER[1], .9); sole(f1, .04)
    near = lambda: arm((19, -48), p['e1'], p['w1'], (9.4, 8.2, 6.8, 5.8, 5.8), .08, SOOT)
    if not p['over']: near()
    # head: wide as a plate, sunk in its own chins
    hx_, hy_, r = p['hd']; c, s = math.cos(r), math.sin(r); o = at((hx_, hy_)); K = lambda *L: [(o[0] + q[0] * c - q[1] * s, o[1] + q[0] * s + q[1] * c) + tuple(q[2:]) for q in L]; er = p['ears']; y_ = p['yawn']
    f.form(K((-17, 6), (-19, 13), (-8, 18.6), (8, 17.4), (19, 11), (18, 4)), WHITE, 6, -.12)
    f.form(K((-17, -10), (-21 - 5 * er, -20 + 6 * er), (-20 - 8 * er, -28 + 13 * er, 1), (-11 - 3 * er, -22 + 6 * er), (-5, -15)), GINGER, 3, .0); f.form(K((-16, -12), (-19 - 5 * er, -19 + 6 * er), (-18.6 - 7 * er, -24 + 11 * er), (-12 - 2 * er, -19 + 5 * er), (-9, -14)), PINK, 2, -.12)
    h = f.form(K((22 + pf, 3), (23, -5), (16, -14), (4, -17.6), (-10, -16.4), (-20, -9), (-24, 0), (-27 - pf, 4, 1), (-22, 6), (-24 - pf, 10, 1), (-17, 11.4), (-7, 15), (5, 14.6), (15, 11), (24 + pf, 11, 1), (20.6, 6.4), (27 + pf, 4, 1)), WHITE, 11, .06, .06); w = relief(h, 11) + .06
    f.ink(ring(K((-28, 2), (-24, -14), (-10, -20), (-6, -14), (-8, -4), (-14, 1), (-20, 3))) & h, GINGER, w); f.ink(ring(K((-2, -20), (2, -10), (3, 0), (10, 5), (20, 4), (28, 0), (20, -18), (6, -21))) & h, SOOT, w + .08)
    for a, d_ in (((-16, -14), (-14, -9)), ((-11, -16), (-10.4, -11))): f.stroke(K(a, d_), GINGER[1], 1.)
    # near ear, that has been in a fight and did not get up either
    f.form(K((6, -15), (10 + 2 * er, -23 + 6 * er), (16 + 8 * er, -30 + 13 * er, 1), (19 + 6 * er, -25 + 10 * er), (17 + 5 * er, -22 + 8 * er, 1), (21 + 6 * er, -19 + 8 * er), (22, -8)), SOOT, 3, .1); f.form(K((10, -15), (12.4 + 2 * er, -21 + 6 * er), (15 + 7 * er, -25 + 11 * er), (16.4 + 4 * er, -19 + 6 * er), (18, -11)), PINK, 2, .0)
    # face
    if y_ > .1:
        m = ring(K((-14, 4), (-15, 9 + 6 * y_), (-7, 13 + 9 * y_), (2, 9 + 6 * y_), (1, 4))); f.form(K((-17, 5), (-17.6, 11 + 7 * y_), (-7, 16.4 + 10 * y_), (4.6, 11 + 7 * y_), (4, 5)), WHITE, 5, .0); f.flat(m, PINK[0]); g = ring(K((-11.6, 9 + 5 * y_), (-7, 6 + 4 * y_), (-2, 9 + 5 * y_), (-3, 12 + 7.6 * y_), (-7, 13.4 + 8.4 * y_), (-11, 12 + 7.6 * y_))); f.ink(g & m, PINK, np.full((H, W), .66), 0)
        for u, k in ((-12, 1), (-1.6, 1)): f.slab(K((u - 1.3, 5), (u + 1.3, 5), (u, 10.4)), CLAW, .9)
    for u, v, a in ((-12.4, 5.2 - y_, 6.4), (-2.4, 5.4 - y_, 6.9)): q = K((u, v))[0]; f.orb(q[0], q[1], a, 4.6, WHITE, .14, r, line=WHITE[2])
    f.form(K((-10.6, .4 - y_), (-4.6, .4 - y_), (-7.2, 4 - y_)), PINK, 2, .16)
    if y_ <= .1: f.stroke(K((-13.4, 9), (-10, 9.8), (-7.4, 7), (-7.2, 4)), WHITE[0], .7); f.stroke(K((-7.4, 7), (-3.4, 10), (1.6, 8.4)), WHITE[0], .7)
    if p['lick'] > .05: k = p['lick']; f.form(K((-9.6, 8), (-5, 8), (-4.4, 11 + 5 * k), (-7.6, 13.4 + 6 * k), (-10.6, 11 + 5 * k)), PINK, 2, .16); f.stroke(K((-7.3, 9), (-7.6, 11 + 5 * k)), PINK[1], .5)
    air = np.ones((H, W), bool)
    for v0, v1, k in ((3.4, .4, 1), (5.6, 5.4, 1), (7.4, 10, 1), (3.6, .6, -1), (5.8, 5.6, -1), (7.6, 10.4, -1)):
        a, z = ((-16.6, v0 - y_), (-33, v1 - 2 * y_ + 1.4 * k)) if k > 0 else ((3, v0 - y_), (21, v1 - 2 * y_)); f.stroke(K(a, ((a[0] + z[0]) / 2, (a[1] + z[1]) / 2 - 1.2), z), CLAW[1] if k > 0 else WHITE[2], .5, air, 60)
    ey = p['eyes']
    for u, v, w_, k, R in ((-15.4, -3.4, 4., 1, AMBER), (2.4, -3.2, 5., -1, AQUA)):
        q = K((u, v))[0]; e = np.hypot((X - q[0]) / w_, (Y - q[1]) / 4.2) < 1; f.flat((np.hypot((X - q[0]) / (w_ + 1.2), (Y - q[1]) / 5.1) < 1) & h, SOOT[0] if ey > .2 else GINGER[1] if k > 0 else SOOT[1])
        up = -(X - q[0]) * s + (Y - q[1]) * c; la = (X - q[0]) * c + (Y - q[1]) * s; lid = up > 4.2 * (1 - 2 * min(1, ey)) + k * la * .30 * p['brow']; g = e & lid & h
        if ey > .08: f.glow(np.where(g, .36 + .22 * (1 - np.hypot(X - q[0] + 1, Y - q[1] - 2) / 5), 0), R); f.flat(g & (np.abs(X - q[0] + 1.) < (.8 if ey < .8 else 1.3)) & (up < 3.6), SOOT[0])
        sk = GINGER if k > 0 else SOOT
        if ey < .95: m = e & ~lid & h; f.ink(m, sk, np.full((H, W), .62 if k > 0 else .62 if ey > .2 else .84) + .05 * np.sin(up * 2), .3); edge = m & np.roll(~m, -1, 0) & (ey > .08); f.flat(edge, SOOT[0])
        if ey <= .08: f.stroke(K((u - w_, v + .6), (u, v + 2.4), (u + w_, v + .6)), SOOT[0], .9)
    if p['over']: near()
    if p['soul']: soul(f, *p['soul'])
    f.p = p; return f
def soul(f, x, y, k, t):                                          # number nine: it is just as fat
    x, y = CX + x, GROUND + y; a = lambda u, v, *z: (x + u + 2.6 * math.sin(tau * (t + v * .016)), y + v) + z; n = np.ones((H, W), bool)
    m = ring([a(-9, -8), a(-11, -20, 1), a(-4, -14), a(4, -14), a(11, -20, 1), a(9.6, -7), a(9, -1), a(15, 7), a(16, 16), a(10, 24), a(14, 32), a(9, 41, 1), a(5, 33), a(-3, 27), a(-13, 22), a(-15, 12), a(-9, -1)])
    e = m & ~(np.roll(m, 1, 0) & np.roll(m, -1, 0) & np.roll(m, 1, 1) & np.roll(m, -1, 1)); g = np.where(m, (.15 + .16 * np.clip(1 - (Y - y + 12) / 50, 0, 1)) * k + .06 * (noise(X * .2, Y * .2 + t * 20, 5) - .5), 0); g = np.where(e, .46 * k, g); c = a(0, -26)
    d = np.hypot((X - c[0]) / 10, (Y - c[1]) / 2.8); g = np.maximum(g, np.where(np.abs(d - 1) < .22, .5 * k, 0)); f.glow(g, SOUL)
    for u in (-4, 4): f.flat(tube([a(u - 2.4, -6), a(u, -4.6), a(u + 2.4, -6)], (.8, .8), 12)[0] & m, SOOT[0])
    f.flat(np.hypot(X - a(0, -2)[0], Y - y + 2) < 1.1, SOUL[1]); f.glow(np.where(tube([a(-9, 9), a(-3, 13), a(1, 11)], (.8, .8), 16)[0] & m, .46 * k, 0), SOUL)
def idle(i):
    t, b, l, l2, l3 = sway(i); y = {9: .12, 10: .4, 11: .75, 12: 1., 13: 1.05, 14: 1., 15: .7, 16: .3}.get(i, 0.); fl = {2: 3, 3: 6, 4: 2, 19: 4, 20: 7, 21: 3}.get(i, 0)      # he breathes, he yawns, and that was his exercise for today
    return figure(sq=1 + .018 * b, puff=.30 * b, hd=(-7 + .3 * l + 1.5 * y, -65 - .4 * b - 2 * y, .02 * l2 + .20 * y), e1=(16, -33 - .5 * b), w1=(-5 - .4 * b, -31 - 1.2 * b, 2.9 + .04 * l2), w2=(-29 - .5 * b, -25 - .5 * l, 1.9), yawn=y, ears=.45 * y, eyes=0. if y > .25 else .3 if y else {17: .12, 18: .3}.get(i, .42), f1=(-15, -13, -.25 + .05 * l3 - .16 * y), f2=(-36, -15, -.5 - .04 * l3 + .14 * y),
        tail=((28, -22), (44, -20 - .4 * b), (52 + .6 * l2, -28), (46 + 1.6 * l3 + .5 * fl, -40 - .6 * l2), (53 + 2.6 * l3 + fl, -50 + .5 * fl)))
AT = steps(BASE, None, dict(lean=3, hd=(-7, -65, .05), eyes=.55, e1=(23, -38), w1=(2, -46, 3.7), tail=((28, -22), (44, -20), (54, -26), (50, -38), (60, -46))), dict(lean=7, sq=1.02, hd=(-7, -65, .08), eyes=.42, yawn=.2, e1=(33, -48), w1=(27, -70, -1.9), claw=.2, f1=(-15, -13, -.1), tail=((28, -22), (45, -20), (56, -24), (55, -36), (65, -42))), dict(lean=12, sq=1.04, hd=(-8, -65, .1), eyes=.5, brow=.5, yawn=0., e1=(38, -56), w1=(38, -84, -1.7), claw=.6, puff=.2, tail=((28, -22), (45, -20), (58, -22), (60, -33), (71, -37))),
    dict(lean=-24, sq=.96, wide=1.02, hd=(-10, -64, -.04), e1=(-16, -40), w1=(-62, -56, -2.9), claw=1.1, eyes=.5, brow=.7, puff=0., f1=(-17, -14, -.4), tail=((28, -22), (43, -24), (52, -34), (62, -36), (72, -44))), dict(lean=-50, sq=.86, wide=1.05, hd=(-13, -58, -.22), e1=(-30, -25), w1=(-88, -26, 2.9), claw=1.3, eyes=.45, ears=.4, e2=(-34, -30), w2=(-42, -18, 2.4), tail=((28, -22), (41, -28), (47, -42), (56, -52), (66, -54))), dict(lean=-49, sq=.84, w1=(-86, -17, 2.7), e1=(-30, -21), eyes=.3, claw=1., hd=(-13, -58, -.26), tail=((28, -22), (41, -27), (49, -38), (47, -52), (56, -60))),
    dict(lean=-31, sq=.91, wide=1.03, hd=(-10, -61, -.14), e1=(-12, -24), w1=(-58, -13, 2.9), claw=.5, eyes=.2, ears=.1, e2=(-31, -34), w2=(-33, -22, 2.), brow=0., tail=((28, -22), (43, -23), (52, -32), (48, -45), (56, -54))), dict(lean=-13, sq=.97, wide=1.01, hd=(-8, -64, -.06), e1=(6, -30), w1=(-28, -22, 2.9), claw=.1, eyes=.35, tail=((28, -22), (44, -21), (52, -29), (45, -41), (51, -51))), dict(lean=-4, sq=.99, wide=1., hd=(-7, -65, -.02), e1=(13, -32), w1=(-12, -29, 2.9), claw=0., eyes=.42, f1=BASE['f1'], e2=BASE['e2'], w2=BASE['w2'], tail=BASE['tail']))
def attack(i):
    f = idle(0) if i == 0 else figure(**AT[i]); s, l = f.solid.copy(), f.lit.copy()
    if i == 4: [sweep(f, CX - 12, GROUND - 52, 74 - 6 * k, 5.6, 3.7, 3.4, .8, CLAW) for k in range(4)]
    if i == 5: [sweep(f, CX - 44, GROUND - 56, 74 - 6 * k, 4.0, 2.55, 3.6, .9, CLAW) for k in range(4)]; f.glow(blast(CX - 112, GROUND - 30, 15, 1., 3, 1.1), HEXED)
    if i == 6: dust(f, CX - 104, GROUND - 1, 6, 14, .7, 2)
    f.lit = np.where(s, l, f.lit); return f
CT = steps(BASE, None, dict(hd=(-7, -65, .04), e1=(17, -37), w1=(-7, -42, 3.6), eyes=.3, over=1), dict(hd=(-8, -64, .10), e1=(15, -39), w1=(-9, -46, -2.6), lick=.6, eyes=.2), dict(hd=(-8, -65, .14), w1=(-8, -48, -2.5), lick=1., eyes=.1), dict(hd=(-7, -65, -.06), e1=(26, -50), w1=(9, -70, -2.5), lick=0., eyes=0., ears=.15), dict(hd=(-9, -64, -.12), e1=(24, -47), w1=(2, -61, -2.7), ears=.3), dict(hd=(-6, -65, -.02), e1=(27, -52), w1=(13, -74, -2.3), ears=.5), dict(hd=(-9, -64, -.12), e1=(24, -47), w1=(3, -60, -2.7), ears=.25), dict(hd=(-8, -65, .12), e1=(15, -39), w1=(-9, -47, -2.6), lick=.9, eyes=.08, ears=0.), dict(hd=(-7, -66, .04), e1=(17, -36), w1=(-6, -40, 3.4), lick=0., eyes=0., puff=.3), dict(over=0, w1=(-5, -33, 3.), e1=(16, -33), puff=.1, eyes=.25), None)
def cast(i):
    if i in (0, 11): return idle(0)
    f = figure(**{**CT[i], 'tail': tuple((x + (3 * math.sin(i * 1.1) if k > 2 else 0), y) for k, (x, y) in enumerate(BASE['tail']))})
    if 4 <= i <= 9:                                                # clean, brushed and better
        s, l = f.solid.copy(), f.lit.copy(); hot = np.zeros((H, W)); k = i - 4
        for j in range(9):
            x, y = CX + (-54, 38, -38, 50, -46, 30, -58, 58, -28)[j], GROUND - 34 - 7 * ((j * 4) % 9) - 7 * k; a = (1 if (k + j) % 5 < 4 else .5) * (1 if i < 9 else .6); z = 3 + (j % 2); hot = np.maximum(hot, np.where((np.abs(X - x) < .9) & (np.abs(Y - y) < z) | (np.abs(Y - y) < .9) & (np.abs(X - x) < z), .42 * a, 0)); hot = np.maximum(hot, np.where((np.abs(X - x) < 1.1) & (np.abs(Y - y) < 1.1), .6 * a, 0))
        f.glow(hot, AQUA); f.lit = np.where(s, l, f.lit)
    return f
HT = steps(BASE, dict(lean=13, sq=.90, wide=1.08, puff=1.3, hd=(-3, -66, .30), eyes=1.1, brow=-.6, ears=1., e1=(22, -42), w1=(-6, -58, -2.3), claw=.8, e2=(-34, -44), w2=(-46, -54, -2.6), f1=(-20, -20, -.5), f2=(-42, -24, -.8), tail=((28, -22), (46, -24), (58, -34), (62, -48), (74, -58))), dict(lean=20, sq=1.08, wide=.95, puff=1.6, hd=(-1, -68, .40), w1=(-4, -64, -2.1), w2=(-48, -60, -2.4), tail=((28, -22), (47, -26), (57, -40), (62, -56), (70, -68))), dict(lean=7, sq=.92, wide=1.07, puff=.8, hd=(-5, -64, .10), eyes=.8, ears=.7, brow=.4, e1=(18, -36), w1=(-6, -42, 3.6), claw=0., e2=(-32, -38), w2=(-36, -36, 2.4), f1=(-17, -14, -.3), f2=(-38, -16, -.5), tail=((28, -22), (45, -21), (55, -29), (52, -42), (62, -50))), dict(lean=-4, sq=1.05, wide=.97, puff=.4, hd=(-7, -66, -.05), eyes=.55, brow=.9, ears=.4, w1=(-5, -34, 3.1), e1=(16, -34), w2=(-30, -27, 2.)), dict(lean=1, sq=.97, wide=1.02, puff=.2, eyes=.4, ears=.2, brow=.8, hd=(-7, -65, .02)), dict(new=1, brow=.4, eyes=.36, sq=1.01), None)
def hurt(i): return idle(0) if i == 6 else figure(**HT[i])
DT = steps(BASE, dict(HT[0]), dict(HT[1]), dict(HT[2], eyes=1., brow=-.5), dict(new=1, hd=(-7, -65, .10), yawn=.6, eyes=.25, ears=.3, w1=(-5, -34, 3.1)), dict(hd=(-6, -66, .20), yawn=1.1, eyes=0., ears=.5), dict(lean=-5, sq=.92, wide=1.03, hd=(-8, -65, .06), yawn=.4, ears=.2, w1=(-7, -30, 2.8)), dict(lean=-9, sq=.78, wide=1.09, hd=(-9, -65, -.06), yawn=0., ears=.3, e1=(19, -30), w1=(-6, -24, 2.7), e2=(-33, -34), w2=(-38, -20, 2.3), dent=1.6, tail=((28, -22), (44, -20), (54, -24), (56, -34), (66, -38))), dict(lean=-11, sq=.63, wide=1.15, hd=(-11, -65, -.12), e1=(22, -28), w1=(-4, -18, 2.6), dent=2., tail=((28, -20), (45, -18), (56, -14), (64, -10), (73, -14))), dict(sq=.53, wide=1.20, hd=(-12, -65, -.14), tail=((28, -20), (45, -17), (55, -9), (62, -3), (72, -3))), dict(sq=.49, wide=1.22, hd=(-12, -66, -.15)), dict(sq=.48))
def death(i):
    k = i - 7; f = figure(**{**DT[min(i, len(DT) - 1)], 'soul': (16 + 3 * math.sin(i * .9), -62 - 7.4 * min(k, 7), min(1., .6 + .2 * k), i * .11) if k >= 0 else None})
    f.gone = {11: .10, 12: .27, 13: .47, 14: .68, 15: .90, 16: 9}.get(i, 0); return f
CLIPS = dict(idle=(idle, 24), attack=(attack, 10), cast=(cast, 12), hurt=(hurt, 7), death=(death, 17)); STRIKES = dict(attack=[5]); VOICE, LIGHT, BITS = 'cat', AQUA, WHITE
