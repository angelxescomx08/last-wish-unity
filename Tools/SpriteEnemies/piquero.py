"""Piquero de Escarcha: they told him not to move and he has not. The gust that caught his cape has not either. The robin has only come for the view."""
import kit; CANVAS = (334, 164, 204, 146); kit.canvas(*CANVAS)
from kit import *
COAT = ramp('10203a', '1f4a66', '3d7f94', '78b8b8', 'c4ecdc'); CAPE = ramp('150f38', '2a2470', '4646ae', '7c86e0', 'c4d4fc'); STEEL = ramp('171c30', '3a4460', '6c7c96', 'aabccc', 'f0f8fa'); SKIN = ramp('1e2250', '45589a', '6f8ecb', 'a4c2e6', 'dcecfa'); ICE = ramp('1e4a86', '3c8ac4', '7cc8ea', 'c0f0fa', 'ffffff'); ASH = ramp('24182a', '6a4c48', 'ac8a66', 'e2c898'); ROBIN = ramp('2a1a22', '6a4432', 'a8764a', 'd8a878'); BREAST = ramp('7a2014', 'dc4a20', 'ff8a3c', 'ffcf8a'); NOSE = ramp('4a2a5c', 'a05080', 'e88a9c', 'ffd0cc'); COLD = ramp('1c4a86', '3a92cc', '7cd8f4', 'd4fbff', 'ffffff'); EYES = ramp('5a3208', 'd08a20', 'ffd45a', 'fffbe0'); AIR = ramp('5c6a94', '94a8c8', 'd0e2ee', 'ffffff')
PALETTE = COAT + CAPE + STEEL + SKIN + ICE + ASH + ROBIN + BREAST + NOSE + AIR
LONG = 98.
#  arch: he bends like a reed (his middle goes back, + to the right); tilt: the whole of him, ice and all, tips over like a plank; pike: the leading hand, its angle (0 upright, 1.57 levelled at her) and how much of it there is behind that hand; h2: where along it the other hand holds
#  bird: (x, y) from his crest when it sits; fly: None or the wing beat 0..1; peck: it bows; look_: where his eyes go
BASE = dict(x=0., y=0., lean=0., arch=0., sq=1., tilt=0., head=(0., 0., 0.), pike=(-24., -50., .0, 44.), h2=-20., el=(11., -47.), eyes=.8, look_=0., brow=0., jaw=0., bird=(0., 0.), fly=None, peck=0., turn=1, breath=None, cracks=0., ice=1., bits=(), perch=None, e2=(-3., -34.))
def figure(**kw):
    p = dict(BASE); p.update(kw); f = Fig(); T = p['tilt']; pv = (15., 0.) if T > 0 else (-15., 0.); ct, st = math.cos(T), math.sin(T)
    def at(q):
        h = max(0, -q[1]) / 92.; x = q[0] + p['lean'] * h ** 1.4 + p['arch'] * math.sin(math.pi * min(1, h)) + p['x']; y = (q[1] + 6 * min(1, max(0, (-q[1] - 12) / 12))) * p['sq'] - p['y'] + .12 * abs(p['lean']) * h * h
        x, y = pv[0] + p['x'] + (x - pv[0] - p['x']) * ct - (y - pv[1]) * st, pv[1] + (x - pv[0] - p['x']) * st + (y - pv[1]) * ct; return (CX + x, min(GROUND + .6, GROUND + y)) + tuple(q[2:])
    P = lambda *L: [at(q) for q in L]
    def frost(m, k, s=0): z = m & np.roll(~f.solid, 1, 0)
    # the cape, blown out by a wind that stopped years ago
    f.form(P((3, -68), (14, -70), (25, -66), (34, -67), (45, -72, 1), (43, -63), (48, -55, 1), (39, -54), (38, -46), (42, -37, 1), (31, -40), (24, -36), (22, -28, 1), (15, -37), (7, -44)), CAPE, 7, .02, .08)
    for L in (((9, -64), (22, -61), (34, -63), (42, -68)), ((10, -57), (22, -53), (34, -54), (44, -55)), ((9, -50), (20, -46), (30, -45), (38, -40)), ((8, -45), (15, -41), (20, -34))): f.stroke(P(*L), CAPE[1], .9); f.stroke([(x + .4, y - 1.6) for x, y in P(*L)], CAPE[4], .5)
    for u, v, L in ((46.6, -55, 7), (41, -38, 8), (36.6, -46, 5), (29, -39, 6), (22, -29, 6), (44, -64, 4)): f.form(P((u - 1.7, v - 1), (u + 1.6, v - 1), (u + .3, v + L, 1)), ICE, 1, .16)
    # the pike: longer than your arm, and longer than his
    hx1, hy1, a, back = p['pike']; o = at((hx1, hy1)); a -= T; c, s = math.cos(a), math.sin(a); K = lambda u, v=0.: (o[0] - u * s + v * c, o[1] - u * c - v * s); k1 = back
    if K(-k1)[1] > GROUND: k1 = min(k1, max(4, (GROUND - o[1]) / max(.05, c)))
    def pike():
        f.limb([K(-k1), K((LONG - back - k1) / 2), K(LONG - back - 8)], (2., 2.1, 1.8), ASH, .08, lambda q, d: .06 * np.sin(q * 50), n=90); q = K(-k1 + 1.6); f.orb(q[0], q[1], 2.2, 2.2, STEEL, .05)
        t = LONG - back; f.form([K(t - 15, -2.4), K(t - 15, 2.4), K(t - 10, 6.) + (1,), K(t - 6, 3.), K(t + 3) + (1,), K(t - 6, -3.), K(t - 10, -6.) + (1,)], STEEL, 2, .10); f.stroke([K(t - 12), K(t)], STEEL[4], .5)
        for u, L in ((t - 23, 6), (t - 41, 5)): q = K(u); f.form([(q[0] - 1.8, q[1]), (q[0] + 1.8, q[1]), (q[0] + .2, q[1] + L, 1)], ICE, 1, .2)
        q = K(t - 15); f.form([K(t - 20, -2.6), K(t - 20, 2.6), K(t - 15.4, 3.2), K(t - 15.4, -3.2)], CAPE, 2, .1)
    # legs like two broom handles, in striped hose
    for u, lo in ((5, -.16), (-5, .04)):
        m, v = tube(P((u * .9, -10), (u * .95, -22), (u * .8, -38)), (2.9, 2.5, 3.9), 40)[:2]; f.part(m, SKIN, v + lo + .06); q = at((u, -22)); b = m & (np.floor(((Y - q[1]) * ct + (X - q[0]) * -st + 60) / 3.) % 2 == 0); f.ink(b, CAPE, v * .9 + lo); f.form(P((u - 4.4, -34), (u + 4.4, -34), (u + 3.6, -29.6), (u - 3.6, -29.6)), COAT, 2, lo)
    # far arm, down along the shaft
    q2 = K(p['h2']); f.limb([at((-6, -62)), at((p['e2'][0] - 6, p['e2'][1] - 14)), q2], (3.6, 3., 2.4), COAT, -.16, n=30)
    # the coat: a long sleeve of frozen cloth with a man inside
    m = f.form(P((-7, -67), (-8, -58), (-6.6, -50), (-9, -40), (-12, -31, 1), (-6, -33), (0, -30.4), (6, -33), (12.4, -31, 1), (10, -42), (7.6, -51), (9.4, -60), (8.6, -67), (1, -70)), COAT, 7, .04, .10)
    for L, w in (((-3, -50), (-5.4, -40), (-6.6, -33)), 1.), (((2.4, -50), (3, -40), (3, -32)), 1.), (((6, -50), (8, -40), (9.4, -33)), .8): f.stroke(P(*L), COAT[1], w, m); f.stroke([(x - 1.5, y) for x, y in P(*L)], COAT[4], .5, m)
    f.stroke(P((-1.6, -66), (-2.6, -57), (-1.6, -51)), COAT[0], .7); [f.flat(np.hypot(X - z[0], Y - z[1]) < 1.1, STEEL[4]) for z in P((-4, -64), (-4.8, -59.6), (-4.4, -55.2))]
    f.form(P((-8, -52.6), (0, -51), (8.6, -52.6), (8.4, -48.8), (0, -47), (-7.6, -48.8)), ASH, 2, -.12); z = at((-3, -49.6)); f.slab([(z[0] - 2.2, z[1] - 2.4), (z[0] + 2.2, z[1] - 2.4), (z[0] + 2.2, z[1] + 2.4), (z[0] - 2.2, z[1] + 2.4)], STEEL, .8, .4)
    for u, v, L in ((-11, -32, 5), (-6, -33, 3), (0, -31, 6), (6, -33, 3), (11.4, -32, 6)): f.form(P((u - 1.7, v - .6), (u + 1.7, v - .6), (u + .1, v + L, 1)), ICE, 1, .16)
    f.form(P((-10, -64), (-8, -70), (0, -71.6), (9, -70), (11.6, -64), (6, -65.4), (3, -62.4), (-2, -65), (-6, -62)), ICE, 2, .24)
    pike()
    q = q2; f.orb(q[0], q[1], 2.9, 3., SKIN, -.04)
    # the ice he has been standing in
    if p['ice'] > .02:
        g = p['ice']; m = f.form(P((-15, .5), (-17.6, -7), (-15, -13), (-9, -15.6), (-2, -14), (6, -16.4), (13, -13), (17, -8), (15.6, .5)), ICE, 7, .0, .10, 4)
        for u in (-9, 4): b = ring(P((u - 5.4, -1.6), (u - 5, -5), (u + .6, -6.4), (u + .8, -12), (u + 5.4, -12), (u + 5.4, -1.6))) & m; f.ink(b, ICE, .16 + .10 * (Y < GROUND - 8)); e = b & ~np.roll(b, 1, 1); f.flat(e, ICE[2])
        for L in (((-13, -10), (-14, -5), (-12, -2)), ((9, -14), (11, -9), (13.4, -7)), ((-2, -12), (-1, -8), (-3, -3))): f.stroke(P(*L), ICE[4], .55, m)
        f.form(P((-20, .5), (-17, -3), (-11, -2), (-4, -3), (4, -1.6), (12, -3.4), (18, -2.6), (21, .5)), AIR, 2, .1)
    # head, chin up: that is how they taught him
    n0 = at((0, -69)); hd = about((0, -69), p['head'][2] + T + .012 * p['lean'], (n0[0] - CX + p['head'][0], n0[1] - GROUND + 69 + p['head'][1])); N = lambda *L: [(CX + z[0], GROUND + z[1]) + tuple(z[2:]) for z in (hd(q) for q in L)]; j = p['jaw']
    f.limb([at((1, -66)), N((1, -72))[0]], (3., 2.8), SKIN, -.18, n=12)
    if j > .1: f.form(N((-8, -72), (-9 + .6 * j, -68 + 3.4 * j), (-4, -66.6 + 3.8 * j), (2, -69 + 2 * j), (3, -73)), SKIN, 3, -.06); f.flat(ring(N((-8, -72.6), (-7.6, -70 + 2.4 * j), (-3, -69 + 2.8 * j), (0, -72.4))), SKIN[0])
    h = f.form(N((-10, -88), (-11.6, -79), (-10.6, -72), (-7, -67.6 if j <= .1 else -70.6), (0, -68 if j <= .1 else -71), (6, -72), (9, -80), (8, -89)), SKIN, 6, .06, .06)
    f.form(N((6.4, -82), (10.6, -84), (11.4, -78), (7, -75)), SKIN, 2, .0); f.stroke(N((8.4, -81.6), (9.4, -80)), SKIN[1], .5); f.stroke(N((-3, -75), (2, -74), (5, -76)), SKIN[1], .6)
    for u, w, z in ((-8.4, 2.7, .3), (.2, 3.7, -.3)): q = N((u, -83.2))[0]; f.flat((np.hypot((X - q[0]) / (w + 1.), (Y - q[1]) / 4.) < 1) & h, SKIN[0]); f.eye(q[0], q[1], w, 3.4, EYES, p['eyes'], z * (.3 + p['brow']), SKIN[0], look=(-.6, 0), cut=h, k=1.2); (p['eyes'] > .3) and f.flat((np.abs(X - q[0] + 1.2 - 2.2 * p['look_']) < .9) & (np.abs(Y - q[1] - .2) < 1.4), SKIN[0])
    b = p['brow']; f.stroke(N((-11.6, -87.6 - b * .4), (-7, -87.2 + b)), ICE[4], 1.); f.stroke(N((-3.4, -87 + b), (1, -88.4), (5, -87.8 - b * .4)), ICE[4], 1.2)
    f.form(N((-1, -76), (-8, -73.6), (-14, -73.6), (-21, -76.4, 1), (-17, -71), (-9, -69.6), (-3, -71), (4, -70), (13, -73.4, 1), (7, -75.4)), ICE, 2, .16); f.stroke(N((-4, -75.4), (-4.4, -71)), ICE[1], .7); [f.form(N((u - 1.3, -71), (u + 1.3, -71), (u, -71 + L, 1)), ICE, 1, .16) for u, L in ((-14, 5), (-8, 8), (1, 5))]
    f.form(N((-6, -80.4), (-12, -80.6), (-19, -77.6), (-20, -74.4), (-15, -73), (-7, -73.6)), NOSE, 3, .08); q = N((-17, -77))[0]; f.flat(np.hypot(X - q[0], Y - q[1]) < .9, NOSE[3]); f.form(N((-19.8, -74.4), (-17, -73.6), (-18.8, -67, 1)), ICE, 1, .24)
    # morion: a boat of steel with a comb, and snow to the brim
    M = lambda *L: N(*[(q[0], q[1] - 2.6) + tuple(q[2:]) for q in L])
    f.form(M((-10, -87), (-9, -93), (-4, -97), (2, -98), (8, -95), (10.6, -87)), STEEL, 5, .0); f.form(M((-5, -96), (-1, -100), (4, -100.4), (8.6, -96), (9.6, -90), (5, -94.6), (0, -95.6)), STEEL, 2, .06); f.stroke(M((-6, -94), (-5.4, -89)), STEEL[4], .7)
    f.form(M((-19, -94, 1), (-13, -89.6), (-2, -88), (8, -88.4), (19, -93.4, 1), (13, -86), (2, -84.4), (-9, -85), (-16, -88.4)), STEEL, 2, .06); [f.flat(np.hypot(X - z[0], Y - z[1]) < .8, STEEL[4]) for z in M((-8, -88.6), (-1, -88), (6, -88.4))]
    f.form(M((-7, -98), (-3, -101.4), (3, -102), (8, -99), (10.4, -93.6), (6, -96), (2, -96.6), (-2, -98.4)), AIR, 2, .06)
    # near arm: across the chest to the pike, and there it stayed
    e, w = at(p['el']), o; q = at((6, -64)); m2 = f.limb([q, (q[0] * .45 + e[0] * .55 + 2.4 * ct, q[1] * .45 + e[1] * .55), e, (e[0] * .5 + w[0] * .5, e[1] * .5 + w[1] * .5 + 1), (w[0] + (e[0] - w[0]) * .14, w[1] + (e[1] - w[1]) * .14)], (4.6, 4.3, 3.8, 3.4, 2.8), COAT, .10, lambda k, d: -.16 * np.exp(-((k - .5) / .05) ** 2) - .10 * np.exp(-((k - .42) / .03) ** 2), n=50)[0]
    z = (w[0] + (e[0] - w[0]) * .2, w[1] + (e[1] - w[1]) * .2); f.orb(z[0], z[1], 3.4, 3.8, AIR, .06); f.orb(w[0], w[1], 3.4, 3.6, SKIN, .08); [f.stroke([(w[0] - 2.8, w[1] - 1.6 + 1.7 * k), (w[0] + 1.4, w[1] - 1.8 + 1.7 * k)], SKIN[1], .4) for k in range(3)]
    for k_ in (-.16, .02, .2): u = (e[0] + (w[0] - e[0]) * abs(k_) + (q[0] - e[0]) * max(0, -k_), e[1] + (w[1] - e[1]) * abs(k_) + (q[1] - e[1]) * max(0, -k_)); f.stroke([(u[0] - 2.6, u[1] - 1.4), (u[0], u[1] + .6), (u[0] + 1.4, u[1] + 2.8)], COAT[1], .55, m2)
    for k, L in ((.55, 5), (.8, 4)): z = (e[0] + (w[0] - e[0]) * k, e[1] + (w[1] - e[1]) * k + 2.6); f.form([(z[0] - 1.6, z[1]), (z[0] + 1.6, z[1]), (z[0], z[1] + L, 1)], ICE, 1, .2)
    f.form([(q[0] - 5, q[1] + 1), (q[0] - 4, q[1] - 5), (q[0] + 2, q[1] - 6.4), (q[0] + 6, q[1] - 2), (q[0] + 5, q[1] + 2), (q[0] + 1, q[1] - .4)], AIR, 2, .10)
    # the robin
    if p['bird'] is not None:
        air = p['fly'] is not None; z = (CX, GROUND) if air or p['perch'] else N((2, -104))[0]; o = p['perch'] or p['bird']; x, y = z[0] + o[0], z[1] + o[1]; k = p['peck']; g = 1.22; ck, sk = math.cos(k), math.sin(k); R = lambda *L: [(x + g * p['turn'] * (u * ck + v * sk), y + g * (-u * sk + v * ck)) + tuple(w_) for u, v, *w_ in L]; W_ = 9 * math.cos(tau * (p['fly'] or 0))
        if air: f.form(R((1, -5), (4, -6 - W_), (8, -5 - 1.2 * W_, 1), (6, -3)), ROBIN, 2, -.1)
        else: [f.stroke([(x + u, y + 1), (x + u, y - 3)], ROBIN[0], .5) for u in (-1, 1.6)]
        f.form(R((4, -5), (12, -4.4, 1), (11.4, -2, 1), (4, -1.6)), ROBIN, 2, -.1); f.form(R((-5, -7), (-2, -10.4), (2, -9), (5, -5), (4, -1.4), (0, 0), (-4, -2)), ROBIN, 4, .04); f.form(R((-5.6, -7.4), (-3.4, -7.6), (-.8, -4.6), (-1, -.4), (-3.8, -1.4), (-5.8, -4.4)), BREAST, 2, .16)
        z = R((-2.6, -8))[0]; f.flat(np.hypot(X - z[0], Y - z[1]) < .95, ROBIN[0]); f.slab(R((-4.4, -9), (-8.4, -7.4), (-4.8, -6.8)), ASH, .9)
        if air: f.form(R((-1, -6), (2, -7 - W_), (6, -7 - 1.4 * W_, 1), (6, -3.6), (3, -3)), ROBIN, 2, .1)
        else: f.stroke(R((1, -5.4), (4, -3.6), (6.4, -3)), ROBIN[0], .7)
    if p['breath'] is not None: k = p['breath']; q = N((-11, -72))[0]; f.smoke([(q[0] - 3 - 13 * k - 3 * m_, q[1] - 1 - 5 * k + 2 * (m_ % 2), (1.6 + 2.2 * math.sin(math.pi * min(1, k * 1.1))) * (1 - .18 * m_), 1.) for m_ in range(3)], AIR, seed=3)
    for x, y, r_ in p['bits']: f.form([(CX + x - r_, GROUND + min(-.4, y)), (CX + x, GROUND + min(-.4, y) - r_ * 1.2), (CX + x + r_, GROUND + min(-.4, y) - .2), (CX + x + .3 * r_, min(GROUND + .5, GROUND + y + r_))], ICE, 1, .2, soft=False)
    f.at = at; f.p = p; return f
def idle(i):
    t, b, l, l2, l3 = sway(i); hop = {6: -4., 7: -2., 13: -4., 14: -1.}.get(i, 0.)                   # only the bird has not been told
    return figure(arch=.7 * l, head=(-.3 * l, -.3 * b, .012 * l), bird=(1.5 * (7 <= i < 14), hop - .4 * max(0, b)), turn=-1 if 7 <= i < 14 else 1, peck={16: .5, 17: .75, 18: .2, 19: .75, 20: .4}.get(i, .06 * l2), eyes={17: .4, 18: .1, 19: .1, 20: .45}.get(i, .8 + .06 * b), look_=.6 if 8 <= i < 13 else 0., brow=.9 if 16 < i < 21 else .15, breath=(i - 1) / 9 if 1 <= i <= 9 else None)
AT = steps(BASE, None, dict(lean=3, arch=3, pike=(-20, -52, .30, 44), el=(12, -48), eyes=.6, brow=.8, bird=(6, -112), fly=.4), dict(lean=8, arch=9, sq=.98, pike=(-10, -52, .85, 54), h2=10, el=(19, -51), head=(0, 0, .04), brow=1.2, eyes=.55, bird=(14, -118), fly=.05), dict(lean=16, arch=13, sq=.97, tilt=.10, pike=(1, -50, 1.44, 64), h2=22, e2=(-8, -38), el=(24, -53), head=(1, 0, .06), jaw=.2, bird=(24, -122), fly=.5),
    dict(x=-10, y=2, lean=-18, arch=-7, sq=1.02, tilt=-.16, pike=(-20, -54, 1.40, 44), h2=26, el=(-1, -47), head=(-2, 0, -.02), jaw=.8, eyes=1., bird=(34, -114), fly=.1), dict(x=-22, y=0, lean=-33, arch=-12, tilt=-.38, pike=(-34, -53, 1.18, 28), h2=22, el=(-15, -52), head=(-3, 0, .06), jaw=1.1, eyes=1.05, bird=(40, -100), fly=.55, bits=((-10, -4, 2.4), (6, -9, 2.), (18, -5, 1.6))), dict(lean=-31, arch=-9, tilt=-.34, pike=(-32, -52, 1.22, 31), jaw=.9, bird=(38, -92), fly=0., bits=((-4, -10, 2.4), (14, -14, 2.), (28, -8, 1.6))),
    dict(x=-14, lean=-8, arch=8, tilt=-.06, sq=1., pike=(-23, -51, .72, 42), h2=-8, el=(6, -48), head=(0, 0, 0.), jaw=.2, eyes=.8, bird=(26, -108), fly=.5, bits=((2, -1, 2.), (22, -1, 1.6))), dict(x=-6, lean=6, arch=-4, tilt=.05, pike=(-23, -51, .18, 44), h2=-18, e2=(-3, -34), el=(12, -47), jaw=0., brow=.5, bird=(12, -114), fly=.1, bits=()), dict(x=-1, lean=-2, arch=1.6, tilt=0., pike=(-24, -50, .03, 44), h2=-20, el=(11, -47), brow=.2, bird=(2, -110), fly=.5))
def attack(i):
    if i == 0: return idle(0)
    f = figure(**AT[i]); p = f.p
    if i in (4, 5, 6):
        o = f.at(p['pike'][:2]); a = p['pike'][2] - p['tilt']; t = LONG - p['pike'][3]; e = (o[0] - t * math.sin(a), o[1] - t * math.cos(a))
        if i < 6:
            for d, k, L in ((-7, .6, 60), (0, .95, 88), (7, .5, 48)): f.glow(np.where(tube([(e[0] + 6, e[1] + d * .5), (e[0] + L * .5, e[1] + d), (e[0] + L, e[1] + d - 3)], (1.5, 1.1, .3), 50)[0] & ~f.solid, k, 0), COLD)
        if i > 4: f.glow(blast(e[0] - 4, e[1], 17 if i == 5 else 11, 1.05 if i == 5 else .5, 3), COLD); sparks(f, [(e[0] - 4 + (12 + (i - 5) * 9 + 4 * (j % 3)) * math.cos(j * 1.05), e[1] + (12 + (i - 5) * 9 + 4 * (j % 3)) * math.sin(j * 1.05), 1.2) for j in range(8)], COLD)
    if i in (7, 8): dust(f, CX + p['x'], GROUND - 1, 7, 26, .9 if i == 7 else .6, 2, AIR)
    return f
CT = steps(BASE, None, dict(sq=.98, head=(0, 1, .05), eyes=.5, brow=.6, bird=(0, 0), peck=.1), dict(sq=1.02, lean=-1, head=(0, -1, -.03), pike=(-24, -59, 0., 44), el=(12, -52), eyes=.9), dict(sq=1.05, lean=-2, head=(0, -2, -.05), pike=(-24, -64, 0., 44), el=(12, -56), brow=1., bird=(0, -3)), dict(sq=.97, lean=0, head=(0, 1, .03), pike=(-24, -50, 0., 44), el=(11, -47), eyes=1., jaw=.5, bird=(0, -6)), dict(sq=1.03, head=(0, -1, -.04), jaw=.9, eyes=1.1, bird=(1, 0), turn=-1), dict(sq=1.04, jaw=.9, turn=-1), dict(sq=1.04, jaw=.5, turn=1), dict(sq=1.03, jaw=.2, eyes=.95), dict(sq=1.01, jaw=0., brow=.5, eyes=.85), dict(sq=1., head=(0, 0, 0.), brow=.2, eyes=.8), None)
def cast(i):                                                        # shoulder to shoulder, though he is alone: the ones who froze before him stand up again
    if i in (0, 11): return idle(0)
    f = figure(**CT[i])
    if i == 4: dust(f, CX - 24, GROUND - 1, 6, 16, .8, 2, AIR)
    if i >= 4 and i <= 9:
        k, on = {4: (.55, .7), 5: (.9, 1.), 6: (1., 1.), 7: (1., .9), 8: (1., .65), 9: (1., .3)}[i]; m = figure(**{**CT[i], 'bird': None, 'breath': None}).solid; free = ~grow(grow(f.solid)); done = np.zeros_like(m)
        for d in (-1, 1, -2, 2):
            z = np.roll(m, int(d * 34 * k), 1) & (Y < GROUND + .5); e = z & ~(np.roll(z, 1, 0) & np.roll(z, -1, 0) & np.roll(z, 1, 1) & np.roll(z, -1, 1)); g = free & ~done; q = on * (1 if abs(d) == 1 else .62); s_ = (Y + X * .5 + i * 5) % 17 < 3
            f.glow(np.where(z & g, np.where(e, .92, np.where(s_, .55, .30 + .16 * (BAYER > .5))) * q, 0), COLD); done |= grow(z)
    return f
HT = steps(BASE, dict(lean=26, arch=12, sq=.98, tilt=.16, head=(2, -1, .16), eyes=.15, brow=-1., jaw=1., bird=(22, -118), fly=.3, bits=((-24, -40, 2.6), (-30, -62, 2.), (-26, -20, 2.))), dict(lean=36, arch=8, tilt=.26, x=5, head=(3, 0, .22), bird=(32, -124), fly=.7, bits=((-34, -44, 2.6), (-44, -66, 2.), (-36, -14, 2.))), dict(lean=-12, arch=-12, tilt=-.07, x=4, head=(-1, 0, -.05), eyes=.6, jaw=.5, bird=(34, -112), fly=.1, bits=((-42, -24, 2.6), (-56, -50, 2.), (-42, -1, 2.))), dict(lean=11, arch=8, tilt=.05, x=3, head=(0, 0, .03), eyes=.75, jaw=.2, brow=.4, bird=(24, -106), fly=.5, bits=((-46, -1, 2.6), (-64, -16, 2.))), dict(lean=-5, arch=-5, tilt=0., x=1, brow=1., jaw=0., bird=(12, -114), fly=.05, bits=((-46, -1, 2.4), (-66, -1, 2.))), dict(lean=2, arch=2, x=0, brow=.7, eyes=.8, bird=(4, -109), fly=.5, bits=()), None)
def hurt(i): return idle(0) if i == 6 else figure(**HT[i])
UP = dict(lean=0, arch=0, x=4, head=(0, 0, 0.), jaw=0., bits=())
DT = steps(BASE, dict(HT[0]), dict(HT[1]), dict(UP, lean=-7, arch=-7, tilt=-.05, eyes=1.1, brow=-.6, bird=(34, -112), fly=.1, bits=((-42, -24, 2.6), (-56, -50, 2.))), dict(UP, lean=3, arch=2, tilt=.03, eyes=1.1, bird=(18, -114), fly=.6), dict(UP, tilt=0., eyes=1.1, brow=0., bird=(0, 0), fly=None), dict(UP, tilt=.09, eyes=1.1, bird=(0, 0), look_=.7), dict(UP, tilt=.34, brow=-1., jaw=.2, eyes=1.15, bird=(22, -118), fly=.2), dict(UP, tilt=.86, jaw=.4, bird=(24, -112), fly=.6), dict(UP, tilt=1.55, sq=.99, eyes=.3, jaw=.3, bird=(30, -96), fly=.1, bits=((60, -34, 2.6), (30, -44, 2.), (96, -40, 2.), (6, -20, 2.))), dict(UP, tilt=1.47, eyes=.6, jaw=.1, bird=(31, -72), fly=.55, bits=((66, -46, 2.6), (24, -52, 2.), (108, -44, 2.), (-4, -14, 2.))), dict(UP, tilt=1.555, eyes=.1, bird=(0, 0), fly=None, perch=(31, -40), peck=0., bits=((70, -1, 2.), (12, -1, 2.), (110, -1, 2.))), dict(eyes=.1, peck=.6), dict(peck=0.))
def death(i):
    f = figure(**DT[min(i, len(DT) - 1)])
    if i in (8, 9): dust(f, CX + 64, GROUND - 1, 12, 54, 1.2 if i == 8 else .8, 3, AIR)
    f.gone = {11: .10, 12: .27, 13: .47, 14: .68, 15: .90, 16: 9}.get(i, 0); return f
CLIPS = dict(idle=(idle, 24), attack=(attack, 10), cast=(cast, 12), hurt=(hurt, 7), death=(death, 17)); STRIKES = dict(attack=[5]); VOICE, LIGHT, BITS = 'sentinel', COLD, ICE
