"""Alabardero de Coral: he was told to stand guard and nobody told him to stop. The reef has been relieving him, bit by bit."""
import kit; CANVAS = (330, 196, 194, 172); kit.canvas(*CANVAS)
from kit import *
CORAL = ramp('2c0f2c', '7a1f44', 'c8405a', 'f47a72', 'ffb49a', 'ffe8d0'); STEEL = ramp('0c1a26', '1c3f4c', '34727a', '62a89e', 'b4dcc4'); CLOTH = ramp('241030', '55265e', '8a4488', 'c07ab0'); GILT = ramp('3a2016', '8a5a20', 'd8a03c', 'ffe08c'); WOOD = ramp('1a1018', '46302c', '785444', 'a88468'); BONE = ramp('4a4660', '8c869c', 'c4bec4', 'ece6e0', 'fffaf2'); EYE = ramp('0c4a5c', '1fa4a8', '7af0dc', 'f0fff8')
PALETTE = CORAL + STEEL + CLOTH + GILT + WOOD + BONE
#  gr: where the halberd is held, its turn (0 upright, + to the left) and how much of it is below the hand; e, h: near elbow and hand; e2: far elbow (its hand is always on the shaft); k, a: knee and foot of each leg; grow: how much coral; dead: how bleached
BASE = dict(x=0., y=0., lean=0., sq=1., head=(0., 0., 0.), eyes=.9, brow=0., jaw=0., gr=(-29., -47., .02, 47.), e=(27., -50.), h=(14., -42.), hold=0., e2=(-17., -47.), k=(14., -17.), a=(16., -4.), k2=(-7., -17.), a2=(-9., -4.), hip=(3., -36.), grow=0., open=.5, dead=0., t=0., pile=0., chips=())
def figure(**kw):
    p = dict(BASE); p.update(kw); f = Fig(); at = bend(p['x'], p['y'], p['lean'], p['sq'], tall=84); P = lambda *L: [at(q) for q in L]; gw = p['grow']
    def branch(x, y, a, L, w, n=2, sp=.55, lo=0., s=0):           # one shoot of coral: it forks, and every end is a pale bud
        L *= 1 + .20 * gw; w *= 1 + .10 * gw; b = (x + math.cos(a) * L, y + math.sin(a) * L); mid = ((x + b[0]) / 2 + math.sin(a) * L * .10 * (1 if s % 2 else -1), (y + b[1]) / 2 - math.cos(a) * L * .10 * (1 if s % 2 else -1)); f.limb([(x, y), mid, b], (w, w * .78, w * .8), CORAL, lo, n=18)
        if n: [branch(b[0], b[1], a + d, L * z, w * .76, n - 1, sp, lo, s + 1 + j) for j, (d, z) in enumerate(((-sp, .8), (sp * .9, .66)))]
        else: f.orb(b[0], b[1], w * .9, w * .85, CORAL, lo + .26)
    def polyp(x, y, s, k):
        o = p['open'] * (.6 + .4 * math.sin(tau * (p['t'] * 1. + k)));
        for j in range(5): a = math.pi + (j + .5) * math.pi / 5; f.stroke([(x, y), (x + math.cos(a) * s * (1.4 + 1.8 * o), y + math.sin(a) * s * (1.6 + 1.6 * o))], GILT[3] if j % 2 else GILT[2], .6, inside=np.ones((H, W), bool))
        f.orb(x, y, s, s * .8, CORAL, .16); f.flat(np.hypot(X - x, Y - y) < s * .45, CORAL[0])
    def leg(hip, kn, an, lo, near):
        a, b, c = at(hip), at(kn), at(an); y = min(GROUND, c[1] + 4)
        f.limb([b, ((b[0] + c[0]) / 2 + 1.4, (b[1] + c[1]) / 2), (c[0], c[1] - 1)], (5., 5.2, 3.4), BONE, lo - .18, n=20)
        f.form([(c[0] - 11, y - 1), (c[0] - 9, y - 4.6), (c[0] - 2, y - 6), (c[0] + 4, y - 5), (c[0] + 5, y - .4), (c[0] - 3, y + .4)], STEEL, 3, lo)
        # breeches: a melon of stripes tied under the knee
        m = tube([(a[0], a[1] - 1), ((a[0] + b[0]) / 2, (a[1] + b[1]) / 2 - 1), (b[0], b[1] - 3)], (9.6, 12., 6.4), 30); dx, dy = b[0] - a[0], b[1] - a[1]; n = math.hypot(dx, dy) or 1; u = ((X - a[0]) * dy - (Y - a[1]) * dx) / n / (5.6 + 6 * np.sin(np.clip(m[2], 0, 1) * math.pi) ** .7)
        f.part(m[0], CLOTH, m[1] + lo); s = m[0] & (np.sin(u * 5.6 + .5) > .15); f.ink(s, CORAL, m[1] + lo - .04); f.limb([(b[0] - 5.4, b[1] - 1.6), (b[0], b[1] - .4), (b[0] + 5.4, b[1] - 1.6)], (1.6, 1.8, 1.6), GILT, lo, n=12)
        return a, b, c, y
    leg((p['hip'][0] - 6, p['hip'][1]), p['k2'], p['a2'], -.18, False)
    # halberd: shaft, blade, hook and point, all of it reef by now
    gx, gy, ga, below = p['gr']; g = at((gx, gy)); c, s = math.cos(ga), math.sin(ga); V = lambda *L: [(g[0] + u * c + v * s, g[1] - u * s + v * c) + tuple(z) for u, v, *z in L]
    def halberd():
        n = below; f.limb(V((0, n - 1), (0, n - 34), (0, n - 70), (0, n - 88)), (1.7, 1.7, 1.7, 1.7), WOOD, .06, n=60)
        for v in (12, 30, 62): f.stroke(V((-1.6, n - v), (1.6, n - v - 3)), GILT[2], .7)
        T = n - 82
        up = -math.pi / 2 - ga; q = V((-9, T - 11))[0]; branch(q[0], q[1], up - .5, 5, 1.8, 1, .6, .0, 3); q = V((8, T - 6))[0]; branch(q[0], q[1], up + .9, 5, 1.7, 1, .6, -.1, 2)
        f.form(V((-1, T - 9), (-8, T - 11), (-15, T - 16, 1), (-20, T - 10), (-20, T - 6), (-22, T - 2), (-20.6, T + 3), (-20, T + 9, 1), (-12, T + 5), (-7, T + 2), (-1, T + 4)), CORAL, 5, .06, .5); f.stroke(V((-15, T - 14), (-18.8, T - 8), (-20.4, T - 2), (-19, T + 7)), CORAL[5], .9)
        for u, v in ((-7, -7), (-12, -5), (-6, -1), (-13, 1), (-10, -9)): q = V((u, T + v))[0]; f.flat(np.hypot(X - q[0], Y - q[1]) < 1.1, CORAL[1]); f.flat((np.abs(X - q[0] - .2) < .6) & (np.abs(Y - q[1] - 1.2) < .6), CORAL[4])
        f.form(V((1, T - 8), (7, T - 8), (13, T - 3, 1), (7, T - 1), (1, T + 2)), CORAL, 3, -.02); f.form(V((-2.4, T - 8), (-3, T - 14), (0, T - 27, 1), (3, T - 14), (2.4, T - 8)), STEEL, 3, .2); f.limb(V((-2.6, T - 8), (2.6, T - 8)), (2.2, 2.2), GILT, .1, n=8); f.limb(V((-2.4, T + 4), (2.4, T + 4)), (2., 2.), GILT, 0, n=8)
    def fist(x, y, lo, r=CORAL): f.form([(x - 4, y - 3.4), (x + 1, y - 4.4), (x + 4.4, y - 2), (x + 4, y + 3), (x, y + 4.4), (x - 4.4, y + 3)], r, 3, lo + .08); [f.stroke([(x - 4.6, y - 1.8 + 2.2 * k), (x - 1, y - 2 + 2.2 * k)], r[1], .5) for k in range(3)]
    hold = p['hold']
    if not hold: halberd()
    a = at((-7, -60)); e2 = at(p['e2'])
    f.limb([a, ((a[0] + e2[0]) / 2, (a[1] + e2[1]) / 2 - 1), e2, (g[0] + 2, g[1] + .6)], (6.4, 6, 4.8, 3.4), CLOTH, -.12, n=34); (fist(g[0], g[1], -.02) if not hold else None)
    q = leg((p['hip'][0] + 5, p['hip'][1]), p['k'], p['a'], .04, True)
    # coral that has taken one of his feet
    for x, r, lo in ((-6, 4.4, .02), (1, 5.6, .1), (8, 4.2, -.08)): f.orb(q[2][0] + x, q[3] - r * .6, r * (1 + .3 * gw), r * (1 + .4 * gw), CORAL, lo, tex=.5, seed=int(x) + 9)
    branch(q[2][0] + 8, q[3] - 5, -1.0, 6, 2., 1, .6, -.05, 3)
    # what grows out of his back
    b = at((13, -56)); branch(b[0], b[1], -.62, 12, 3.8, 2, .52, -.14, 1); b = at((14, -46)); branch(b[0], b[1], -.05, 8, 3., 1, .6, -.18, 2)
    # breastplate, swollen like a boat
    m = f.form(P((-9, -65), (-17, -57), (-20, -49), (-15, -42), (-6, -38), (8, -39), (15, -45), (16, -56), (11, -65), (2, -68)), STEEL, 11, .02, .12); f.stroke(P((-15, -62), (-19, -51), (-13, -41)), STEEL[4], .7); f.stroke(P((-13, -44), (-2, -41), (12, -43)), STEEL[1], .8); f.stroke(P((-5, -65), (-8, -53), (-5, -41)), STEEL[1], .7)
    for x, y in ((-10, -47), (4, -44), (-12, -58)): r = at((x, y)); f.flat(np.hypot(X - r[0], Y - r[1]) < 1.2, GILT[2])
    for x, y, r, lo in ((8, -47, 6, -.06), (12, -53, 5, -.1), (2, -43, 3.6, .02), (-2, -52, 2.4, .1)): r_ = at((x, y)); f.orb(r_[0], r_[1], r, r * .9, CORAL, lo, tex=.6, seed=int(x) + 5)
    f.limb(P((-14, -40), (-4, -36.6), (12, -38)), (2.6, 3., 2.6), GILT, .0, n=24)
    if hold == 2: halberd(); fist(g[0], g[1], -.02)
    # near shoulder: brain coral where the pauldron was, and the arm on his hip
    def near():
        s0, e, w = at((9, -59)), at(p['e']), at(p['h']) if not hold else V((0, 15 if hold == 1 else -13))[0]
        f.limb([s0, ((s0[0] + e[0]) / 2 + 1, (s0[1] + e[1]) / 2 - 1), e, w], (7.4, 7., 5.4, 3.6), CLOTH, .04, n=36)
        d = math.atan2(e[1] - s0[1], e[0] - s0[0]); 
        for u in (.2, .36): r = curve([s0, e, w], u); f.stroke([(r[0] - math.sin(d) * 6, r[1] + math.cos(d) * 6), (r[0] + math.sin(d) * 6, r[1] - math.cos(d) * 6)], CORAL[2], 1.1)
        f.limb([e, ((e[0] + w[0]) / 2, (e[1] + w[1]) / 2), w], (5.6, 5., 4.2), STEEL, .08, n=20); fist(w[0], w[1], -.02, STEEL)
        r = s0; z = 1 + .25 * gw; q = ball(r[0] + 1, r[1] - 1, 9.4 * z, 8.6 * z); f.part(q[0], CORAL, q[1] + .04 + .24 * np.sin(noise((X - r[0]) * .24, (Y - r[1]) * .24, 4) * 15)); branch(r[0] + 4, r[1] - 8 * z, -1.15, 6, 2.2, 1, .6, .04, 5)
        polyp(r[0] - 5, r[1] - 8 * z, 1.8, .0); polyp(r[0] + 9 * z, r[1] - 3, 1.6, .4)
    if hold == 2: near()
    # head: a face the reef has copied from memory, inside a morion
    hd = about((-3, -66), p['head'][2], p['head'][:2]); K = lambda *L: P(*[hd(q) for q in L]); j = p['jaw']
    f.form(K((-12, -67), (-14, -63), (-7, -60.6), (2, -60), (9, -63), (8, -68), (0, -70)), BONE, 3, .02)          # the ruff
    for k in range(7): r = K((-11.4 + k * 3, -62.6 + abs(k - 3) * -.4)); f.stroke([r[0], (r[0][0] + .6, r[0][1] - 3.6)], BONE[1], .6)
    h = f.form(K((-13, -79), (-15, -73), (-13, -67 + 3 * j), (-7, -64 + 3 * j), (0, -66), (4, -73), (3, -80)), CORAL, 6, .10, .35)
    if j > .15: f.flat(ring(K((-12.6, -70), (-8, -71), (-4, -69.6), (-6, -67 + 2.6 * j), (-11, -67 + 2.6 * j))), CORAL[0])
    for e, w, sl in ((-11.8, 2.3, .4), (-4.6, 3., -.4)): r = K((e, -75))[0]; f.flat((np.hypot((X - r[0]) / (w + 1.2), (Y - r[1]) / 3.5) < 1) & h, CORAL[0]); f.eye(r[0], r[1], w, 2.8, EYE, p['eyes'], sl * (1 + p['brow']), CORAL[0], look=(-.7, .2), cut=h)
    f.form(K((-11, -75), (-15.4, -73), (-18, -70.4), (-14, -69.6), (-9, -71)), CORAL, 3, .2)          # nose
    f.limb(K((-10, -69.4), (-15, -68.6), (-19, -70.8), (-21, -74)), (1.9, 1.7, 1.3, .8), CORAL, -.18, n=22); f.limb(K((-9, -69.4), (-4, -68), (0, -69), (2, -72)), (1.9, 1.7, 1.2, .7), CORAL, -.18, n=22)          # moustache
    r = K((-11, -65 + 3 * j))[0]; branch(r[0], r[1], 1.75, 4.6, 1.7, 1, .5, -.12, 1)
    # the helmet: a boat upside down with a comb
    f.form(K((-19, -81), (-14, -80), (-4, -80.6), (6, -79.6), (13, -83, 1), (9, -77), (-3, -76.4), (-13, -76.4), (-20, -79), (-24, -84, 1)), STEEL, 3, .16); f.form(K((-13, -79), (-12, -86), (-6, -91), (1, -90.4), (6, -85), (7, -79), (-3, -80)), STEEL, 6, .06, .15); f.stroke(K((-13, -79.4), (-3, -80.6), (7, -79.4)), GILT[2], .9); f.form(K((-14, -84), (-10, -92), (-3, -96), (5, -92), (8, -84), (3, -88), (-3, -90.6), (-9, -88)), STEEL, 2, .14)
    r = K((4, -87))[0]; branch(r[0], r[1], -.95 + p['head'][2], 9, 3., 2, .5, .02, 4); r = K((8, -80))[0]; branch(r[0], r[1], -.2 + p['head'][2], 6, 2.2, 1, .6, -.1, 2)
    if hold == 1: halberd(); fist(g[0], g[1], .02)
    if gw > .25:                                                   # the new layer
        for x, y, a, L, w in ((-17, -50, 3.3, 8, 2.8), (-14, -60, 3.9, 8, 2.6), (-2, -44, 2.4, 7, 2.6), (6, -30, .5, 9, 3.), (-12, -26, 2.9, 7, 2.6), (12, -22, .1, 7, 2.4), (-14, -88, 4.2, 7, 2.4)):
            q_ = at((x, y)); L *= min(1.2, gw) / 1.3; f.orb(q_[0], q_[1], 3.4 + 2.6 * gw, 3 + 2.4 * gw, CORAL, .02, tex=.6, seed=int(x)); branch(q_[0], q_[1], a, L, w * min(1, gw), 2, .55, .05, int(x) % 3)
    if hold != 2: near()
    if p['pile'] > .05:                                            # what is left of a guard: a piece of reef
        n = p['pile']
        for x, y, r_, lo in ((14, -4, 8, -.12), (-12, -4, 7, -.05), (24, -3, 6, -.1), (2, -9, 8.6, .02), (-22, -2, 5, .05), (11, -13, 6, .04), (17, -3, 5, .08), (-4, -3, 6, .1), (-14, -11, 4.6, .1)): r_ *= n; f.orb(CX + p['x'] + x, min(GROUND - r_ * .5, GROUND + y * n), r_, r_ * .8, CORAL, lo, tex=.6, seed=int(x) + 31)
        for x, y, a, L in ((20, -9, -1.0, 7), (-17, -7, -2.2, 6), (9, -17, -1.4, 6)): branch(CX + p['x'] + x, GROUND + y * n, a, L * n, 2.4 * n, 2, .55, .0, int(x) % 3)
    d = p['dead']
    if d > .02:                                                    # coral that dies goes white, from the tips down
        g_ = f.solid & (Y < GROUND - 118 + 126 * d + 5 * (noise(X * .2, Y * .1, 14) - .5)); src = f.rgb.copy()
        for k, c_ in enumerate(CORAL): f.rgb[g_ & (src == np.array(c_, np.uint8)).all(-1)] = BONE[(0, 1, 2, 3, 4, 4)[k]]
    for x, y, r_ in p['chips']: f.orb(CX + x, min(GROUND - r_ * .7, GROUND + y), r_, r_ * .85, BONE if d > .3 else CORAL, .12)
    f.p = p; return f
def idle(i):
    t, b, l, l2, l3 = sway(i); tap = {11: 1.5, 12: 3.2, 13: 3.6, 14: 0., 15: .4}.get(i, 0)          # once in every watch the butt of the halberd hits the floor
    f = figure(t=t, sq=1 + .010 * b, lean=.5 * l2, gr=(-29 + .3 * l2, -47 - tap - .3 * b, .02 + .008 * l3 - .01 * tap, 47), e=(27 + .5 * l, -50 - .6 * b), e2=(-17, -47 - tap * .6), head=(.3 * l2, .4 * l - (.8 if i == 14 else 0), .03 * l2 - (.05 if i in (17, 18, 19, 20) else 0)), eyes={5: .4, 6: .08, 7: .5, 14: 1.05}.get(i, .9), open=.5 + .5 * b)
    if i in (14, 15): dust(f, CX - 28, GROUND - 1, 5, 9, .7 if i == 14 else .4, 2)
    return f
W2 = dict(hold=2, e=(26, -70), e2=(-4, -80))
AT = steps(BASE, None, dict(lean=5, sq=.96, head=(0, 1, .06), brow=.6, gr=(-24, -52, -.10, 44), e=(26, -46), h=(4, -46), k=(17, -18), t=.05), dict(W2, x=4, lean=11, sq=.97, head=(1, 0, .1), brow=1., gr=(10, -87, -1.2, 34), k=(18, -19), a=(20, -4), k2=(-4, -19), a2=(-8, -4), jaw=.2, t=.1), dict(W2, x=8, lean=17, sq=1.03, head=(2, 0, .2), gr=(5, -91, -1.5, 32), e=(26, -78), jaw=.7, eyes=1.1, k2=(-9, -23), a2=(-16, -11), t=.15),
    dict(x=-16, lean=-9, sq=1.02, hold=1, head=(-1, 0, -.1), gr=(-30, -76, .62, 32), e=(6, -62), e2=(-22, -68), k=(14, -19), a=(22, -4), k2=(-16, -21), a2=(-22, -5), jaw=1., t=.2), dict(x=-27, lean=-26, sq=.86, head=(-1, 2, -.1), gr=(-34, -39, 1.86, 34), e=(6, -42), e2=(-20, -42), k=(12, -17), a=(28, -4), k2=(-18, -17), a2=(-24, -4), jaw=1., eyes=1.1, t=.25), dict(lean=-24, sq=.88, jaw=.5, gr=(-33, -40, 1.80, 34), t=.3),
    dict(x=-17, lean=-10, sq=.94, head=(0, 1, -.04), gr=(-32, -50, 1.05, 38), e=(12, -44), e2=(-19, -50), jaw=.1, brow=.5, k=(13, -17), a=(20, -4), k2=(-12, -17), a2=(-16, -4), t=.35), dict(x=-8, lean=-2, sq=.97, head=(0, 0, 0.), gr=(-30, -50, .42, 44), hold=0, e=(24, -47), h=(8, -44), brow=.2, k=BASE['k'], a=BASE['a'], k2=BASE['k2'], a2=BASE['a2'], t=.4), dict(x=-1, lean=.5, sq=.99, gr=(-29, -49, .06, 47), e=BASE['e'], h=BASE['h'], t=.45))
def attack(i):
    f = idle(0) if i == 0 else figure(**AT[i])
    if i == 4: [sweep(f, CX - 26, GROUND - 60 + 3 * k, 72 - 8 * k, 5.1, 3.75, 4.2, 1. - .2 * k, STEELARC) for k in range(3)]
    if i == 5: [sweep(f, CX - 44, GROUND - 48 + 3 * k, 66 - 8 * k, 4.2, 2.9, 3.6, .7, STEELARC) for k in range(2)]; f.glow(blast(CX - 121, GROUND - 7, 17, 1., 3, .8) * (~f.solid), HEXED); dust(f, CX - 114, GROUND - 1, 8, 28, 1.1, 2); [f.orb(CX - 122 + dx, GROUND - 14 - dy, z, z * .85, CORAL, .15) for dx, dy, z in ((-15, 8, 2.2), (-6, 19, 1.8), (10, 16, 2.4), (18, 6, 1.6))]
    if i == 6: f.glow(blast(CX - 121, GROUND - 7, 17, .36, 5, .8) * (~f.solid), HEXED); dust(f, CX - 114, GROUND - 2, 8, 32, .7, 2); [f.orb(CX - 122 + dx, GROUND - 14 - dy, z, z * .85, CORAL, .15) for dx, dy, z in ((-24, 2, 2.2), (-10, 13, 1.8), (16, 9, 2.4), (28, -8, 1.6))]
    return f
CT = steps(BASE, None, dict(sq=.97, head=(0, 1, .05), eyes=.5, gr=(-27, -50, .0, 48), e=(25, -46), h=(8, -46), t=.1, open=.2), dict(sq=.93, head=(1, 2, .1), eyes=.15, gr=(-24, -52, -.02, 50), e=(22, -44), h=(-4, -50), k=(16, -17), k2=(-9, -17), t=.2, grow=.15), dict(sq=.92, head=(1, 3, .12), eyes=0., grow=.35, t=.3), dict(sq=.98, head=(0, 0, -.05), eyes=.8, grow=.95, t=.4, open=1.2, brow=.5), dict(sq=1.03, head=(0, -1, -.12), eyes=1.15, grow=1.35, t=.5, jaw=.5, brow=.8, k=BASE['k'], k2=BASE['k2']), dict(sq=1.02, grow=1.25, t=.6), dict(sq=1.01, grow=1.18, t=.7, jaw=.2), dict(sq=1., grow=1.0, t=.8, jaw=0., eyes=1.), dict(grow=.55, t=.87, brow=.3, e=(24, -47), h=(6, -46), gr=(-27, -50, .0, 48), open=.8), dict(grow=.18, t=.94, brow=0., head=(0, 0, 0.), e=(26, -49), h=(12, -43), gr=(-29, -48, .02, 47), eyes=.9), None)
def cast(i):
    if i in (0, 11): return idle(0)
    f = figure(**CT[i])
    if 3 <= i <= 8:
        q = (0, 0, 0, 0, .22, .30, .26, .20, 0)[i]; e = np.hypot((X - CX + 2) / (50 + 3 * i), (Y - GROUND + 50) / (56 + 3 * i)) + .12 * (noise(X * .1, Y * .1 - i * .5, 5) - .5); f.glow(np.where(~f.solid & (Y < GROUND), np.clip(1.05 - e, 0, .5) * 2 * q, 0), EYE)
        for k in range(9): x, y = CX - 2 + 46 * math.cos(k * 2.4), GROUND - 12 - ((k * 17 + i * 11) % 86); e = np.hypot(X - x, Y - y); z = 1.6 + (k % 3) * .7; f.glow(np.where(~f.solid & (np.abs(e - z) < .55), .8, 0), EYE)          # bubbles
    return f
HT = steps(BASE, dict(x=7, lean=15, sq=.97, head=(3, -1, .28), jaw=.9, eyes=.2, brow=-1., gr=(-26, -54, -.18, 47), e=(26, -58), h=(18, -66), e2=(-14, -54), chips=((-24, -62, 2.4), (-30, -74, 1.8), (-20, -86, 2.)), open=0., t=.1), dict(x=13, lean=20, sq=.94, head=(4, 1, .4), jaw=1., gr=(-25, -56, -.28, 47), h=(20, -74), e=(32, -62), k2=(-12, -20), a2=(-18, -8), chips=((-36, -66, 2.4), (-46, -76, 1.8), (-30, -94, 2.)), t=.2), dict(x=11, lean=9, sq=.95, head=(2, 1, .14), jaw=.5, eyes=.5, gr=(-28, -51, -.08, 47), h=(20, -54), e=(30, -54), k2=(-8, -17), a2=(-11, -4), chips=((-48, -40, 2.4), (-62, -46, 1.8), (-38, -66, 2.)), t=.3), dict(x=8, lean=2, sq=.95, head=(0, 1, .0), jaw=.15, eyes=.8, brow=1., gr=(-28, -48, .04, 47), h=(15, -43), e=(27, -49), chips=((-56, -1, 2.4), (-74, -8, 1.8), (-44, -16, 2.)), t=.4, open=.1), dict(x=5, lean=1, sq=.98, brow=.8, chips=((-58, -1, 2.4), (-78, -1, 1.8), (-46, -1, 2.)), t=.5), dict(x=2, sq=.99, lean=.4, brow=.3, chips=(), gr=(-29, -47, .02, 47), head=(0, 0, 0.), jaw=0., open=.3, t=.6), None)
def hurt(i): return idle(0) if i == 6 else figure(**HT[i])
KN = dict(k=(9., -21.), a=(27., -21.), k2=(-13., -21.), a2=(4., -21.))
DT = steps(BASE, dict(HT[0]), dict(HT[1]), dict(x=9, lean=4, sq=1., head=(0, 0, -.1), jaw=.5, eyes=1.1, brow=-.6, gr=(-28, -48, .0, 47), h=(4, -52), e=(24, -46), k2=(-7, -17), a2=(-9, -4), chips=(), dead=.28, t=.3), dict(x=7, lean=-3, sq=.96, head=(-1, 2, -.16), jaw=.3, eyes=.8, dead=.5, gr=(-28, -46, .02, 47)), dict(KN, x=5, y=-14, lean=-5, sq=1., head=(-1, 2, -.2), dead=.7, eyes=.6, gr=(-28, -57, .03, 41), e2=(-18, -50), h=(-6, -50), e=(20, -44), chips=((26, -40, 2.2), (32, -58, 1.8))), dict(KN, x=4, y=-17, lean=-9, sq=.97, head=(-2, 3, -.3), jaw=.1, eyes=.4, dead=.88, gr=(-28, -62, .03, 41), chips=((32, -8, 2.2), (42, -22, 1.8), (-20, -60, 2.))), dict(KN, y=-18, lean=-13, sq=.90, head=(-3, 5, -.42), eyes=.22, dead=1.05, pile=.35, chips=((34, -1, 2.2), (46, -1, 1.8), (-28, -24, 2.))), dict(y=-20, sq=.76, lean=-13, head=(-4, 7, -.5), eyes=.1, pile=.65, gr=(-26, -70, .03, 41), chips=((34, -1, 2.2), (46, -1, 1.8), (-34, -1, 2.))), dict(y=-20, sq=.60, lean=-11, head=(-3, 8, -.55), eyes=.0, pile=.9, gr=(-24, -80, .05, 41)), dict(y=-22, sq=.50, lean=-9, pile=1.05, gr=(-22, -94, .07, 41)), dict(y=-22, sq=.47, pile=1.1, gr=(-22, -98, .08, 41)))
def death(i):
    f = figure(**DT[min(i, len(DT) - 1)])
    if i == 5: dust(f, CX + 6, GROUND - 1, 8, 30, .9, 4)
    if 7 <= i <= 9: dust(f, CX + 2, GROUND - 1, 9, 38, 1.1 - .3 * (i - 7), 4)
    f.gone = {11: .10, 12: .27, 13: .47, 14: .68, 15: .90, 16: 9}.get(i, 0); return f
CLIPS = dict(idle=(idle, 24), attack=(attack, 10), cast=(cast, 12), hurt=(hurt, 7), death=(death, 17)); STRIKES = dict(attack=[5]); VOICE, LIGHT, BITS = 'paladin', EYE, CORAL
