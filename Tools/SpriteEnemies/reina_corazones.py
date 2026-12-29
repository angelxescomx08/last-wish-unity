"""Reina de Naipes: like every figure in the deck she has another one of herself below, upside down, holding her up. They do not speak."""
import kit; CANVAS = (264, 172, 160, 150); kit.canvas(*CANVAS)
from kit import *
CARD = ramp('3a2c44', '84748c', 'c0b0ac', 'e8dcc8', 'fffaea'); RED = ramp('2c0818', '6a1030', 'aa1c3c', 'de3c4c', 'ff8474'); BLACK = ramp('0a0a18', '1c1e38', '34385c', '565e8a', '8890b4'); SKIN = ramp('4a2c40', '9c6c78', 'dca898', 'f8d8c0', 'fff4e4'); GOLD = ramp('4a2410', 'a0621c', 'e0a030', 'ffdc6a', 'fffbd0'); STEEL = ramp('1c2034', '4c5672', '8c9ab0', 'd0dce4', 'ffffff'); EYES = ramp('6a1020', 'd8302c', 'ff9a50', 'fff4c8'); LEAF = ramp('8a1638', 'e8405c', 'ff94a0', 'ffe4dc')
PALETTE = CARD + RED + BLACK + SKIN + GOLD + STEEL
#  the waist is the middle of the drawing: everything is measured from it, up is negative, and the lower one is the same turned half a circle
#  rot: how the whole card is turned; a, b: the red one and the black one: head (x, y, turn), near elbow and hand, far elbow and hand, fan (how open), eyes, brow, jaw; cut: how open the scissors are; aim: where they point (0 up, -1.57 left)
RQ = dict(head=(-2., -29., -.04), e1=(-21., -6.), h1=(-32., -18.), e2=(19., -8.), h2=(14., 1.), fan=1., eyes=.62, brow=.3, jaw=0.)
BQ = dict(head=(-1., -27., .06), e1=(-22., -26.), h1=(-24., -48.), e2=(22., -26.), h2=(25., -48.), fan=.92, eyes=.5, brow=.7, jaw=0.)
BASE = dict(x=0., y=0., rot=0., lean=0., sq=1., a=RQ, b=BQ, cut=.25, aim=-.35, cards=(), guard=(), sc=1., oa=(0., 0., 0.), ob=(0., 0., 0.), band=1., fly=None, body=1.)
def pip(f, x, y, s, a, suit, c, cut=None):                          # a heart or a spade, turned a, about s across
    co, si = math.cos(a), math.sin(a); u, v = ((X - x) * co + (Y - y) * si) / s, (-(X - x) * si + (Y - y) * co) / s
    if suit: v = -v
    m = (np.hypot(np.abs(u) - .26, v + .16) < .30) | ((np.abs(u) < .56 - .95 * (v + .08)) & (v > -.12) & (v < .52))
    if suit: m |= (np.abs(u) < .12 + .2 * np.clip(-v, 0, 1)) & (v < .1) & (v > -.58)
    f.flat(m & (f.solid if cut is None else cut), c)
def figure(**kw):
    p = dict(BASE); p.update(kw); f = Fig(); c, s = math.cos(p['rot']), math.sin(p['rot']); wy = -50 * p['sq'] - p['y']
    def at(q):                                                      # from the waist to the paper: bends with the height, turns whole
        x, y = q[0] + p['lean'] * (min(0, q[1]) / 50) ** 2, q[1] * p['sq']; return (CX + p['x'] + x * c - y * s, min(GROUND + .5, GROUND + wy + x * s + y * c)) + tuple(q[2:])
    ix, iy = X - CX - p['x'], Y - GROUND - wy; U0, V0 = ix * c + iy * s, (-ix * s + iy * c) / p['sq']
    def half(z, q, suit):                                           # z: 1 the one above, -1 the one below
        off = p['ob'] if suit else p['oa']; ow = about((0, 0), off[2], off[:2]); P = lambda *L: [at(ow((z * k[0], z * k[1]) + tuple(k[2:]))) for k in L]; an = p['rot'] + off[2] + (0 if z > 0 else math.pi); U, V = z * U0, z * V0; COL = BLACK if suit else RED; dk = 0 if z * c > 0 or abs(c) < .3 else -.04
        lattice = np.where((np.abs((U + V) % 5 - 2.5) < .55) | (np.abs((U - V) % 5 - 2.5) < .55), .17, 0)
        hx_, hy_, hr = q['head']; hd = about((0, 0), hr, (hx_, hy_)); K = lambda *L: P(*[hd(k) for k in L])
        def fan():                                                  # her ruff: a whole hand of cards, open
            for k in (-3, 3, -2, 2, -1, 1, 0):
                g = k * .39 * q['fan'] + hr * .4; d, e = (math.sin(g), -math.cos(g)), (math.cos(g), math.sin(g)); R = 38 - .7 * k * k; o = (hx_ * .5 + 2, -17); w = 6.1; r = lambda u, v: (o[0] + d[0] * u + e[0] * v, o[1] + d[1] * u + e[1] * v)
                m = f.slab(P(r(6, -w * .5), r(R - 1.6, -w), r(R, -w + 1.6), r(R, w - 1.6), r(R - 1.6, w), r(6, w * .5)), CARD, .90 - .05 * abs(k) + dk); c0 = P(o)[0]; far = np.hypot(X - c0[0], Y - c0[1]); f.ink(m & (far < R - 12), CARD, .52 + dk)
                x, y = P(r(R - 7.4, 0))[0]; pip(f, x, y, 7.6, an + g, suit, COL[2]); f.stroke(P(r(R - 1.7, -w + 2), r(R - 1.7, w - 2)), COL[3], .4)
        def arm(sh, e, h, lo, near, fist):
            m, t_, d_ = f.limb(P(sh, ((sh[0] + e[0]) / 2 + (1.5 if near else 1), (sh[1] + e[1]) / 2 - 1.5), e, h), (5.6, 6., 4.8, 3.), COL, lo + dk, lambda t_, d_: np.where((t_ * 7.4) % 1 < .22, -.22, .10 * ((t_ * 7.4) % 1)), n=44)
            for k in (.135, .27, .405, .54, .675, .81): r = m & (np.abs(t_ - k) < .014); f.flat(r & (d_ < .9), CARD[3])           # the edge of every card of the sleeve
            a = math.atan2(h[1] - e[1], h[0] - e[0]); g = about((0, 0), a, h); G = lambda *L: P(*[g(k) for k in L])
            f.slab(G((-4.6, -4.8), (-.4, -4.2), (-.4, 4.2), (-4.6, 4.8)), CARD, .84 + lo, .1)
            if fist: f.form(G((-.6, -2.8), (3, -3.4), (6.4, -2), (6.6, 1.8), (3, 3.2), (-.6, 2.8)), SKIN, 3, .12 + lo); [f.stroke(G((3. + k * 1.2, -1.8 + k * 1.7), (6.2, -1.4 + k * 1.5)), SKIN[1], .45) for k in range(3)]
            else:                                                   # a flat hand that carries weight, or lies on a hip
                f.form(G((-.6, -2.4), (2.4, -2.8), (4, -1), (4, 1.6), (2.2, 2.6), (-.6, 2.4)), SKIN, 3, .08 + lo); [f.limb(G((2.6, -1.8 + k * 1.3), (4.6, -4.4 + k * 2.6), (5., -6.4 + k * 4.1)), (1.2, 1.05, .8), SKIN, .1 + lo, n=12, line=SKIN[1]) for k in range(4)]
        def torso():
            b = f.form(P((-6.6, 1), (-6.2, -5), (-11, -14), (-11, -19), (-4, -22), (5, -22), (12, -19), (12, -13), (6.8, -5), (6.8, 1)), COL, 7, .03 + dk, add=lattice)
            for g in (-1, 1): f.slab(P((g * 1.2, -4), (g * 10, -18.6), (g * 5.4, -22), (g * .2, -12)), CARD, .84 - .12 * (g > 0) + dk, .1); x, y = P((g * 5.6, -16.4))[0]; pip(f, x, y, 4.8, an + g * .5, suit, COL[2])
            f.slab(P((-1.6, -11), (0, -13.6), (1.8, -11), (1.6, 0), (-1.6, 0)), GOLD, .55); [f.flat(np.hypot(X - P((.1, y))[0][0], Y - P((.1, y))[0][1]) < .8, GOLD[4]) for y in (-9.4, -6.4, -3.4)]
        def head():
            j = q['jaw']; H1, H2 = (BLACK, .10) if suit else (GOLD, -.10)
            f.limb(P((.6, -19), (hx_ * .5 + .6, (hy_ - 14) / 2 - 4), hd((.8, 6))), (3.2, 2.8, 3.2), SKIN, -.1 + dk, n=14)
            f.form(K((-5, -9), (4, -11), (10, -6), (11, 1), (13, 6), (10, 10.6), (6, 9), (6, 4), (3, 0)), H1, 4, H2 - .04 + dk)
            h = f.form(K((-8, -6), (-3, -10), (4, -9), (7.4, -3), (7, 3), (3.4, 8 + j), (-2, 11.4 + 2 * j), (-6, 8.4 + 1.6 * j), (-8.6, 2)), SKIN, 6, .12 + dk)
            f.form(K((-8, -7), (-10.4, -2), (-11.6, 4), (-14, 6.6), (-12, 10.4), (-8.4, 9.4), (-8.2, 5.6), (-8.8, .6), (-5.4, -5.6), (2, -7.4), (6, -4), (8, -6), (4, -11), (-3, -12)), H1, 3, H2 + .06 + dk)
            for x, y in ((-11.4, 7.8), (9.4, 7.4)): u = K((x, y))[0]; f.flat(np.hypot(X - u[0], Y - u[1]) < 1.1, H1[1])            # the two curls of the pack of cards
            f.stroke(K((-7.6, -7.6), (-2, -9.8), (3.6, -8.8)), H1[4], .6)
            for e, w in ((-4.6, 2.4), (2., 2.8)):
                u = K((e, -.8))[0]; f.eye(u[0], u[1], w, 2.2, EYES, q['eyes'] + .1, 0, SKIN[0], look=(-.8 * z * c, 0), cut=h, k=1.1); f.flat((np.abs(X - u[0] + .8 * z * c) < .8) & (np.abs(Y - u[1]) < 2.1 * q['eyes']) & h, SKIN[0])
                f.stroke(K((e - w + .5, -2.6 - .4 * (e > 0)), (e, -3.3 + .8 * (1 - q['eyes'])), (e + w - .3, -2.5 - .5 * (e > 0))), SKIN[0], .55)
                g = q['brow'] * (1 if e < 0 else -1); f.stroke(K((e - w, -5.4 - g), (e, -6.2), (e + w, -5.2 + g)), H1[1], .6)
            f.stroke(K((-2.4, -.4), (-3.6, 3), (-2, 3.6)), SKIN[1], .6)
            if j > .1: f.flat(ring(K((-4.6, 5.6), (-1.6, 5.), (1.2, 5.6), (.6, 7 + 2.4 * j), (-1.8, 8 + 2.8 * j), (-4, 7 + 2.2 * j))) & h, RED[0]); f.stroke(K((-4, 5.6), (-1.6, 5), (.8, 5.6)), RED[3], .6)
            else: x, y = K((-1.8, 6.6))[0]; pip(f, x, y, 4.6, an + hr, 0, RED[2]); f.stroke(K((-3.8, 6.2), (-1.8, 6.6), (.4, 6.2)), RED[0], .4)
            x, y = K((4.4, 4))[0]; pip(f, x, y, 3., an + hr, suit, COL[1])
            f.form(K((-9, -9), (-10.6, -15.6, 1), (-5.6, -12, 1), (-3.4, -17.8, 1), (.4, -12.4, 1), (4.6, -17.2, 1), (6., -11.2, 1), (11., -13.4, 1), (8.4, -6.6), (0, -9.6)), GOLD, 3, .06 + dk); f.stroke(K((-8.6, -9.6), (0, -11), (8, -8)), GOLD[1], .6)
            for x, y in ((-10.6, -16), (-3.4, -18.2), (4.6, -17.6), (11, -13.8)): u = K((x, y))[0]; f.orb(u[0], u[1], 1.6, 1.6, CARD, .3, line=GOLD[0])
            x, y = K((0, -12))[0]; pip(f, x, y, 3.6, an + hr, suit, COL[2])
        return fan, arm, torso, head
    def loose(x, y, a, kind, flat=1.):                              # a card on its own: kind 0 heart, 1 spade, 2 and 3 their backs; flat: 1 facing us, near 0 lying down
        c1, s1 = math.cos(a), math.sin(a); o = (CX + x, min(GROUND - 1, GROUND + y)); L = lambda *M: [(o[0] + u * c1 - v * s1, min(GROUND + .6, o[1] + (u * s1 + v * c1) * flat)) for u, v in M]; COL = BLACK if kind % 2 else RED
        m = f.slab(L((-5, -6.6), (-3.8, -7.8), (3.8, -7.8), (5, -6.6), (5, 6.6), (3.8, 7.8), (-3.8, 7.8), (-5, 6.6)), CARD, .86, .12)
        if kind > 1: q = poly(L((-3.4, -6.2), (3.4, -6.2), (3.4, 6.2), (-3.4, 6.2))) & m; f.flat(q, COL[2]); f.flat(q & ((X.astype(int) + Y.astype(int)) % 3 == 0), COL[4])
        elif flat > .55: pip(f, o[0], o[1], 6.6, a, kind, COL[2], m)
        else: f.flat((np.abs(X - o[0]) < 2.2) & (np.abs(Y - o[1]) < 1.1) & m, COL[2])
    def two(x, up, k):                                              # the Guard: they are all twos
        if up <= .02: return
        o = (CX + x, GROUND + 25 * (1 - up)); L = lambda *M: [(o[0] + u, o[1] + v) for u, v in M]; COL = BLACK if k % 2 else RED; b = f.solid.copy()
        for g in (-3, 3): f.limb(L((g, -5), (g - .4, -1.4)), (1.3, 1.5), COL, -.1, n=8); f.slab(L((g - 3.4, -2), (g + 1.4, -2), (g + 1.4, .5), (g - 3.4, .5)), GOLD, .6)
        m = f.slab(L((-7.4, -24.4), (-6, -26), (6, -26), (7.4, -24.4), (7.4, -5), (6, -4), (-6, -4), (-7.4, -5)), CARD, .84, .16, .1); f.stroke(L((-5.6, -24), (-5.6, -6)), COL[3], .35); f.stroke(L((5.4, -24), (5.4, -6)), COL[3], .35)
        pip(f, o[0], o[1] - 21, 6.4, 0, k % 2, COL[2], m); pip(f, o[0], o[1] - 8.6, 6., math.pi, k % 2, COL[2], m)
        for g in (-2.6, 1.8): f.slab(L((g - 1.7, -16.4), (g + 1.7, -16.4 + (.8 if g < 0 else 0)), (g + 1.5, -13.4), (g - 1.5, -13.4)), COL, .05); u = L((g - .4, -14.8))[0]; f.glow(np.where(np.hypot(X - u[0], Y - u[1]) < 1.1, .8, 0), EYES)
        low = Y > GROUND + .6; f.solid &= ~(low & ~b); f.lit &= ~low
    if p['body']:
        fa, aa, ta, ha = half(1, p['a'], 0); fb, ab, tb, hb = half(-1, p['b'], 1); A, B = p['a'], p['b']; oa = about((0, 0), p['oa'][2], p['oa'][:2])
        fb(); fa(); ab((9, -17), B['e2'], B['h2'], -.10, 0, 0); aa((9, -17), A['e2'], A['h2'], -.10, 0, 0); tb(); ta()
        if p['band']: f.slab([at(q) for q in ((-7.6, -3), (7.8, -3), (7.8, 3), (-7.6, 3))], GOLD, .60, .3, 0); f.stroke([at((-7.4, 0)), at((7.6, 0))], GOLD[1], .5); f.slab([at(q) for q in ((-3, -4), (3.2, -4), (3.2, 4), (-3, 4))], CARD, .86); x, y = at((0, 0))[:2]; pip(f, x, y, 5.6, p['rot'], 0, RED[3])
        hb(); ab((-9, -17), B['e1'], B['h1'], .02, 1, 0)
    def scissors(o, g, S0):                                         # a tailor's, the biggest: they are for whatever comes
        w = p['cut'] * .55; S = lambda k, *L: [S0(about(o, g + k * w)((o[0] + k * u, o[1] + v))) for u, v in L]
        for k in (1, -1): L = S(k, (3.2, 9.4)); x, y = L[0][:2]; d = np.hypot(X - x, Y - y); f.part((d < 4.6) & (d > 2.4), GOLD, np.clip(.62 - .05 * (X - x) - .06 * (Y - y), 0, 1))
        for k in (-1, 1): f.slab(S(k, (-1.8, -5), (2.6, 5.4), (4.2, 4.4), (1.8, -6)), GOLD, .5); f.slab(S(k, (-2.2, -4), (2.4, -5), (3., -13), (.2, -33), (-1.2, -20)), STEEL, .74 if k > 0 else .56, .25); f.stroke(S(k, (2., -7), (2.4, -13), (.4, -30)), STEEL[4 if k > 0 else 3], .5)
        u = S(1, (0, -6))[0]; f.orb(u[0], u[1], 1.7, 1.7, GOLD, .2)
    if p['body']:
        ha()
        if p['sc']: scissors(A['h1'], p['aim'], lambda q: at(oa(q)))
        aa((-9.6, -14), A['e1'], A['h1'], .06, 1, 1)
    for q in p['cards']: loose(*q)
    if p['fly']: scissors(p['fly'][:2], p['fly'][2], lambda q: (CX + q[0], min(GROUND + .5, GROUND + q[1])))
    for k, (x, u) in enumerate(p['guard']): two(x, u, k)
    f.p = p; f.at = at; return f
def A_(**k): return {**RQ, **k}
def B_(**k): return {**BQ, **k}
def idle(i):
    t, b, l, l2, l3 = sway(i); snip = {7: .7, 8: 1., 9: .1, 10: .8, 11: 0., 12: .15}.get(i, .25 + .06 * l2); st = i in (9, 10, 11)       # she tries them on the air, and the one below hears it
    return figure(sq=1 + .012 * b, lean=.8 * l2, cut=snip, aim=-.35 + .06 * l3 - (.12 if st else 0), a=A_(head=(-2 - .5 * l2, -29 - .5 * b, -.04 - .04 * l2 + (.05 if st else 0)), e1=(-21 + .5 * l2, -6 + .7 * l), h1=(-32 - .6 * l2, -18 + 1.2 * l2 - (1. if st else 0)), e2=(19 + .7 * l2, -8 + .5 * l), fan=1 + .05 * l3, eyes={16: .3, 17: .02, 18: .35}.get(i, .62)),
        b=B_(head=(-1 + .6 * l2, -27 + .6 * l, .06 + .05 * l2), fan=.92 + .05 * l2, eyes={9: 1., 10: 1.1, 11: 1.1, 12: .9, 13: .7, 19: .3, 20: .02, 21: .3}.get(i, .5), brow=-.4 if 9 <= i <= 12 else .7))
AT = steps(BASE, None, dict(x=3, rot=.12, sq=.96, lean=3, cut=.5, aim=-.1, a=A_(head=(0, -28, .08), e1=(-20, -12), h1=(-25, -28), e2=(18, -10), h2=(18, 0), fan=.92, eyes=.5, brow=.7), b=B_(eyes=.7)),
    dict(x=8, rot=.26, sq=.90, lean=6, cut=1., aim=.25, a=A_(head=(2, -27, .14), e1=(-17, -21), h1=(-12, -38), e2=(19, -14), h2=(27, -10), fan=.8, eyes=.5, brow=1.), b=B_(eyes=.9, e1=(-23, -24), e2=(21, -24), brow=1.)),
    dict(x=13, rot=.40, sq=.82, lean=9, cut=1.5, aim=.7, a=A_(head=(3, -26, .2), e1=(-10, -28), h1=(2, -44), e2=(20, -17), h2=(31, -20), fan=.7, eyes=.45, brow=1.2), b=B_(eyes=1.1, e1=(-25, -22), e2=(20, -22), brow=1.2)),
    dict(x=-14, y=6, rot=-.62, sq=1.04, lean=-3, cut=1.7, aim=-.5, a=A_(head=(-3, -31, -.05), e1=(-23, -17), h1=(-32, -34), e2=(18, -12), h2=(28, -4), fan=1.05, eyes=.9, brow=1.2, jaw=.9), b=B_(head=(1, -28, .1), e1=(-20, -30), h1=(-22, -52), e2=(17, -30), h2=(20, -52), eyes=1.1), cards=((2, -112, .5, 2), (24, -96, -.6, 0))),
    dict(x=-40, y=-6, rot=-1.22, sq=1.05, lean=-4, cut=0., aim=-.28, a=A_(head=(-3, -31, .16), e1=(-13, -29), h1=(-17, -46), e2=(17, -20), h2=(26, -30), fan=1.12, eyes=1., brow=1.3, jaw=1.2), b=B_(head=(2, -28, .3), e1=(-17, -30), h1=(-13, -52), e2=(20, -28), h2=(31, -46), eyes=1.1, fan=1.05, brow=-.6), cards=((-108, -76, .9, 1), (-90, -94, -.5, 0), (-124, -62, 1.8, 2), (-62, -106, .3, 3))),
    dict(x=-39, y=-7, rot=-1.16, cut=.08, aim=-.3, a=A_(head=(-3, -30, .2), e1=(-14, -28), h1=(-18, -44), e2=(18, -18), h2=(28, -24), fan=1.0, eyes=.9, brow=1.2, jaw=.5), b=B_(head=(1, -28, .15), e1=(-19, -30), h1=(-18, -51), e2=(20, -28), h2=(29, -47), eyes=.9), cards=((-122, -54, 1.6, 1, .8), (-104, -66, .1, 0, .7), (-134, -16, 2.4, 2, .8), (-66, -84, 1., 3, .6))),
    dict(x=-26, y=2, rot=-.66, sq=.98, lean=-1, cut=.3, aim=-.5, a=A_(head=(-2, -29, .06), e1=(-20, -14), h1=(-28, -28), e2=(18, -10), h2=(20, -2), fan=.9, eyes=.7, brow=.7), b=B_(e1=(-21, -28), h1=(-23, -50), e2=(20, -28), h2=(24, -50), eyes=.7), cards=((-128, -12, 1.4, 1, .5), (-108, -30, -.4, 0, .5), (-136, -1, 2.4, 2, .3), (-72, -48, 1.7, 3, .7))),
    dict(x=-11, y=1, rot=-.22, sq=.96, lean=0, cut=.3, aim=-.4, a=A_(head=(-2, -28, -.02), e1=(-20, -8), h1=(-31, -20), fan=.95, eyes=.6), b=B_(eyes=.6), cards=((-129, -1, 1.4, 1, .3), (-109, -1, -.4, 0, .3), (-136, -1, 2.4, 2, .3), (-75, -14, 2., 3, .5))),
    dict(x=-3, y=0, rot=.03, sq=.985, cut=.25, aim=-.33, a=A_(e1=(-21, -6), h1=(-32, -17), fan=1.03), b=B_(), cards=()))
def attack(i):
    f = idle(0) if i == 0 else figure(**AT[i])
    if i == 4: sweep(f, CX - 26, GROUND - 48, 84, 5.5, 4.05, 14, .9); sweep(f, CX - 26, GROUND - 48, 66, 5.4, 4.2, 5, .7, LEAF)
    if i == 5: f.glow(blast(CX - 127, GROUND - 37, 17, .95, 5) * (~f.solid), STEELARC); sweep(f, CX - 44, GROUND - 44, 88, 4.5, 3.4, 9, .6, LEAF)
    if i == 6: f.glow(blast(CX - 127, GROUND - 37, 18, .36, 8) * (~f.solid), STEELARC)
    return f
SPIN = dict(e1=(-20., -24.), h1=(-27., -42.), e2=(20., -24.), h2=(27., -42.)); REST = dict(e1=(-22., -26.), h1=(-24., -48.), e2=(22., -26.), h2=(25., -48.)); CALL = dict(head=(-2., -29., -.05), e1=(-20., -18.), h1=(-30., -31.), e2=(20., -12.), h2=(27., -26.), eyes=.9, brow=.6, fan=1.)
G = lambda *u: tuple((x, k) for x, k in zip((-77, -59, -41, -23), u))
CT = steps(BASE, None, dict(sq=.92, lean=3, cut=.0, rot=.14, a=A_(head=(0, -27, .1), e1=(-20, -14), h1=(-24, -30), fan=.85, eyes=.4), b=B_(eyes=.8, e1=(-24, -24), e2=(23, -24))), dict(sq=1., y=1, lean=0, rot=-1.05, aim=-1.3, a=A_(**SPIN, fan=.8, eyes=.9), b=B_(**SPIN, fan=.8, eyes=.9)), dict(y=1, rot=-2.2, a=A_(**SPIN, fan=.7, eyes=.8, jaw=.4), b=B_(**SPIN, fan=.9, eyes=1.)),
    dict(y=-3, sq=.93, rot=-math.pi, aim=-1.5, a=A_(**REST, head=(-1, -27, .08), fan=.85, eyes=.7, brow=1.), b={**BQ, **CALL}, guard=G(.45, .2, .05, 0)), dict(y=0, sq=1.01, b={**BQ, **CALL, 'h1': (-31, -35), 'fan': 1.08, 'jaw': .9}, guard=G(1.1, .85, .5, .2)), dict(sq=1., b={**BQ, **CALL, 'jaw': .5}, guard=G(1., 1.1, 1., .7)), dict(b={**BQ, **CALL, 'fan': 1.05}, guard=G(1., 1., 1.08, 1.1)), dict(sq=.99, b={**BQ, **CALL, 'h1': (-29, -27), 'eyes': .6}, guard=G(1., 1., 1., 1.)),
    dict(y=1, sq=1., rot=-4.2, aim=-1.3, a=A_(**SPIN, fan=.8, eyes=.8), b=B_(**SPIN, fan=.8, eyes=.6), guard=G(.6, .8, .9, 1.)), dict(y=1, rot=-5.6, a=A_(**SPIN, fan=.9, eyes=.7), b=B_(**SPIN, fan=.9), aim=-.8, guard=G(.1, .25, .4, .55)), None)
def cast(i):
    if i in (0, 11): return idle(0)
    f = figure(**CT[i])
    if 4 <= i <= 8:
        for k in range(8): x, y = round(CX - 84 + k * 9.5) + .5, round(GROUND - 34 - ((k * 23 + (i - 4) * 9) % 44)) + .5; u, v = (X - x) / 7., (Y - y) / 7.; pip_ = (np.hypot(np.abs(u) - .26, v + .16) < .30) | ((np.abs(u) < .56 - .95 * (v + .08)) & (v > -.12) & (v < .52)); f.glow(np.where(pip_ & ~grow(grow(f.solid)), .85 - .012 * ((k * 23 + (i - 4) * 9) % 44), 0), LEAF)
    return f
HT = steps(BASE, dict(x=8, y=2, rot=.34, lean=4, cut=1.3, aim=-.9, a=A_(head=(2, -29, .3), e1=(-20, -17), h1=(-31, -28), e2=(20, -16), h2=(29, -26), fan=.7, eyes=.15, brow=-1., jaw=1.2), b=B_(eyes=1.1, brow=-1., jaw=.8, e1=(-22, -28), e2=(23, -26)), cards=((-26, -92, .4, 0), (26, -112, -.7, 2))), dict(x=14, y=4, rot=.58, cut=1.6, aim=-1.2, a=A_(head=(4, -29, .42), e1=(-19, -20), h1=(-28, -36), e2=(19, -20), h2=(26, -34), fan=.6, eyes=.08, brow=-1.2, jaw=1.4), b=B_(eyes=1.2, brow=-1.2, jaw=1., e1=(-21, -30), h1=(-24, -50), e2=(24, -24), h2=(32, -40)), cards=((-40, -84, 1., 0), (40, -110, -1.4, 2), (-28, -106, .2, 1))),
    dict(x=13, y=1, rot=.30, sq=.96, lean=2, cut=.8, aim=-.8, a=A_(head=(1, -28, .2), e1=(-21, -14), h1=(-32, -22), fan=.8, eyes=.5, jaw=.4, brow=-.4), b=B_(eyes=.9, jaw=.3), cards=((-48, -52, 1.8, 0, .7), (44, -70, -2.2, 2, .7), (-40, -76, .8, 1, .8))), dict(x=9, y=0, rot=-.08, sq=.95, lean=-1, cut=.2, aim=-.4, a=A_(head=(-1, -28, -.05), e1=(-21, -8), h1=(-32, -17), fan=.9, eyes=.8, brow=1.2), b=B_(eyes=.8, brow=1.2), cards=((-51, -14, 2.2, 0, .5), (48, -26, -2.7, 2, .5), (-41, -34, 1.6, 1, .6))),
    dict(x=5, rot=.02, sq=.98, lean=0, cards=((-52, -1, 2.3, 0, .3), (49, -1, -2.8, 2, .3), (-42, -1, 1.7, 1, .3)), a=A_(fan=1.05, eyes=.7, brow=1.)), dict(x=2, rot=0., sq=1., cut=.25, aim=-.35, a=A_(fan=1.02), b=B_(), cards=()), None)
def hurt(i): return idle(0) if i == 6 else figure(**HT[i])
LOOK = dict(eyes=1.2, brow=-1.2, jaw=.7)
DT = steps(BASE, dict(HT[0]), dict(HT[1]), dict(x=9, y=0, rot=.10, sq=.97, lean=2, cards=(), sc=0, fly=(-8, -106, .5), cut=.6, a=A_(head=(1, -28, .12), e1=(-20, -18), h1=(-25, -33), e2=(19, -16), h2=(26, -29), fan=.9, **LOOK), b=B_(eyes=.9)), dict(rot=0., sq=.98, fly=(9, -108, math.pi - .1), cut=1.4, a=A_(head=(0, -28, .2), e1=(-21, -17), h1=(-30, -30), e2=(20, -16), h2=(28, -28), fan=.95, **LOOK), b=B_(head=(2, -27, .2), **LOOK)),
    dict(fly=(9, -76, math.pi), cut=.05, band=0, oa=(-1, -4, -.05), ob=(1, 2, 0.), a=A_(head=(-2, -29, .05), e1=(-23, -16), h1=(-34, -26), e2=(22, -14), h2=(32, -24), fan=1.1, eyes=1.2, brow=-1.2, jaw=1.4), b=B_(eyes=1.2, brow=-1., jaw=1.)))
HEAP = [(-34, 0, .2, 1), (-22, 0, 1.4, 2), (-10, 0, .5, 0), (3, 0, 1.2, 3), (16, 0, .1, 2), (29, 0, 1.7, 1), (41, 0, .6, 0), (-27, -3, .9, 0), (-14, -3.4, .1, 3), (0, -4, 1.6, 1), (13, -3.6, .7, 0), (26, -3, .3, 2), (36, -2.6, 1.2, 3), (-18, -6.6, 1.2, 1), (-5, -7.6, .4, 2), (8, -7.6, 1., 1), (20, -6.6, .2, 0), (-8, -10.6, 1.5, 0), (4, -11.4, .3, 3), (13, -10.4, 1.1, 1), (1, -14.4, .8, 2)]
AIR = [(-28, -98), (-14, -104), (0, -108), (14, -104), (28, -98), (-22, -84), (22, -84), (-6, -88), (8, -86), (-26, -66), (-8, -70), (8, -68), (28, -66), (0, -54), (-10, -40), (10, -38), (-26, -28), (26, -28), (-12, -16), (14, -16), (0, -24)]
def crown(f, x, y, a):
    c, s = math.cos(a), math.sin(a); L = lambda *M: [(CX + x + u * c - v * s, min(GROUND + .5, GROUND + y + u * s + v * c)) + tuple(z) for u, v, *z in M]
    f.form(L((-9, 1), (-10.6, -7, 1), (-5, -3, 1), (-3, -9, 1), (.4, -3.4, 1), (4.6, -8.6, 1), (6, -2.6, 1), (11, -5, 1), (8.4, 1.6), (0, 2)), GOLD, 3, .06)
    for u, v in ((-10.6, -7.4), (-3, -9.4), (4.6, -9), (11, -5.4)): q = L((u, v))[0]; f.orb(q[0], q[1], 1.6, 1.6, CARD, .3, line=GOLD[0])
def death(i):
    if i <= 4: f = figure(**DT[i])
    elif i == 5: f = figure(**{**DT[4], 'oa': (-15, 4, -.62), 'ob': (13, 1, -.42), 'fly': (6, -44, math.pi - .5), 'cards': ((0, -62, .4, 0), (-6, -40, 1.1, 1), (10, -76, 1.9, 2)), 'a': A_(head=(-1, -29, .3), e1=(-22, -18), h1=(-27, -34), e2=(20, -20), h2=(26, -36), fan=.8, eyes=1.2, brow=-1.2, jaw=1.4), 'b': B_(head=(1, -28, .2), e1=(-20, -29), h1=(-25, -49), e2=(23, -26), h2=(33, -42), eyes=1.2, brow=-1.2, jaw=1.2)})
    else:                                                          # nothing but a pack after all
        k = (.12, .45, .78, .95, 1.)[min(i - 6, 4)]; k *= k if k < .9 else 1; cs = []
        for n, ((x1, y1, a1, q), (x0, y0)) in enumerate(zip(HEAP, AIR)):
            u = min(1, k * (1.15 + .05 * (n % 4))); z = u * u; cs.append((9 + x0 * 1.1 * (1 - u) + x1 * u + 6 * math.sin(n * 2.1) * math.sin(u * math.pi), y0 * (1 - z) + (y1 - 1) * z, a1 + (1 - u) * (2.4 if n % 2 else -2.) + n, q, 1 - .66 * z))
        f = figure(body=0, cards=cs, sc=0, cut=.3, fly=(44, -26 - 40 * (1 - k), 2.2 + 1.5 * (1 - k)) if k < .9 else (52, -3, 1.62))
        crown(f, -6 - 24 * k, -74 + 71 * k * k, -.3 - 2.9 * k * (k < .9) + (.12 if k >= .9 else 0)); crown(f, 24 + 6 * k, -66 + 48 * k * k + (4 if k >= .9 else 0), .5 * (1 - k) + .16)
    f.gone = {11: .10, 12: .27, 13: .47, 14: .68, 15: .90, 16: 9}.get(i, 0); return f
CLIPS = dict(idle=(idle, 24), attack=(attack, 10), cast=(cast, 12), hurt=(hurt, 7), death=(death, 17)); STRIKES = dict(attack=[5]); VOICE, LIGHT, BITS = 'mirrorqueen', LEAF, RED
