"""Bruja de los Juncos: she crosses the marsh on stilts so as not to get her stockings wet, with the soup hanging from her neck and a toad that suspects what is missing in it."""
import kit; CANVAS = (296, 172, 162, 152); kit.canvas(*CANVAS)
from kit import *
SKIN = ramp('24101c', '5e3230', '9a6042', 'cc945e', 'f0cc92'); PLUM = ramp('180a1c', '3e1638', '702850', 'ac4a68', 'e08a8c'); REED = ramp('181c14', '444c1e', '86882e', 'c6bc4c', 'f2ec98'); TAIL = ramp('28100e', '5c2a1a', '924e28', 'cc8a4a'); IRON = ramp('0b0a14', '20202e', '3c3e50', '686c82', 'a8aec0'); SOCK = ramp('4a3a5a', 'a89cb0', 'ece2dc'); TOAD = ramp('0e2c2c', '266858', '54a86a', 'b2e07e'); LILY = ramp('6c1e4c', 'd45488', 'ffa6c0', 'fff0f0'); BREW = ramp('4c0e50', 'a4248a', 'f458ae', 'ffb0d8', 'fff4fa'); MUD = ramp('14121c', '2c2a30', '4a463e')
PALETTE = SKIN + PLUM + REED + TAIL + IRON + SOCK + TOAD + LILY + MUD
#  f1, f2: where the near and the far stilt stand; head; pot: how the cauldron swings, tip: how it spills; m1, m2, sp: elbow, hand and spoon of the far arm; n1, n2, ba: elbow, hand of the near arm and where the broom points; wind: reeds; grow, bloom: what a sip does to them; toad: the passenger
BASE = dict(x=0., y=0., lean=0., sq=1., f1=(20., 0.), f2=(-15., 0.), head=(0., 0., 0.), pot=0., m1=(-26., -59.), m2=(-40., -60.), sp=.95, n1=(32., -60.), n2=(28., -48.), ba=-.98, wind=0., grow=0., bloom=0., jaw=.2, eyes=1., brow=0., puff=0., look=0., toad=(0., 0., 1.), snap=0., fly=None, hop=None, reeds=1, full=0., drops=(), steam=1., t=0.)
def figure(**kw):
    p = dict(BASE); p.update(kw); f = Fig(); at = bend(p['x'], p['y'] - 8, p['lean'], p['sq'], 1., 100., .06); P = lambda *L: [at(q) for q in L]; G = lambda q: (CX + q[0], min(GROUND, GROUND + q[1])); w_, t = p['wind'], p['t']
    # near broom goes in front of everything but the arm; it is made first as a function
    b0 = at(p['n2']); ca, sa = math.cos(p['ba']), math.sin(p['ba']); V = lambda *L: [(b0[0] + u * ca - v * sa, b0[1] + u * sa + v * ca) + tuple(z) for u, v, *z in L]
    def broom():
        f.limb(V((-24, .6), (-8, -.4), (12, .5), (36, 0)), (1.7, 1.9, 1.8, 2.), TAIL, .08, lambda q, d: -.16 * (np.abs(np.sin(q * 13)) < .10), n=40)
        f.form(V((30, -3), (36, -5.4), (44, -9), (54, -10.6, 1), (56, -7), (61, -7, 1), (59, -3), (64, -1, 1), (60, 2), (63, 5, 1), (56, 6), (57, 10, 1), (45, 8.6), (36, 5), (30, 3)), REED, 5, .06, .14, 3)
        for k in range(6): v = -7 + 2.9 * k; f.stroke(V((35, v * .45), (45, v * .9), (56, v * 1.12)), REED[1 if k % 2 else 4], .55)
        for u in (32, 35.6): f.stroke(V((u, -4.4), (u + .4, 4.4)), PLUM[3], .9)
    # stilts: two canes, the stockings tied to them
    for (hx0, foot, lo) in ((-5, p['f2'], -.12), (13, p['f1'], .06)):
        a, b = at((hx0, -48)), G(foot); L = lambda k, v=0.: (a[0] + (b[0] - a[0]) * k + v, a[1] + (b[1] - a[1]) * k); d = math.hypot(b[0] - a[0], b[1] - a[1]); cut = p['snap']
        m = tube([a, L(.5), b], (2.4, 2.3, 2.1), 40); g = m[0] & (np.abs(m[2] - .62) >= .10 * cut); f.part(g, REED, m[1] + lo - .22 * (np.abs(((m[2] * d / 11) % 1) - .5) > .43))
        for s_ in (-1, 0, 1): f.limb([L(.96), (b[0] + s_ * 4 - 1, b[1] - 1.2), (b[0] + s_ * 7 - 1.4, b[1] - .4)], (1.5, 1.3, .7), REED, lo, n=12)
        q0, q1 = L(-.05, -1), L(.37, -1.4); f.limb([q0, L(.20, -3 if hx0 < 0 else -2.4), q1], (5., 4.4, 3.2), SOCK, lo + .12, lambda q, d_: -.75 * (np.sin(q * 26) > 0), n=30); f.form([(q1[0] + 3.4, q1[1] - 3), (q1[0] + 4, q1[1] + 2.6), (q1[0] - 5, q1[1] + 3.4), (q1[0] - 10, q1[1] + 2), (q1[0] - 14, q1[1] - 1.6, 1), (q1[0] - 8, q1[1] - 1.6), (q1[0] - 3, q1[1] - 4.4)], PLUM, 3, lo + .10)
        for k in (.10, .30): z = L(k); f.stroke([(z[0] - 4.6, z[1] + 1), (z[0] + 3.4, z[1] - 1)], TAIL[3], .9)
    # the bundle: skirts over skirts, and a hump
    f.form(P((-14, -66), (-16, -58), (-18, -50, 1), (-11, -53), (-8, -46, 1), (-2, -51), (3, -43, 1), (9, -50), (15, -44, 1), (20, -51), (29, -47, 1), (30, -56), (30, -70), (22, -82), (9, -86), (-5, -78)), PLUM, 12, .0, .14, 2)
    for A, c in ((((-8, -70), (-10, -58), (-9, -46)), 0), (((4, -72), (3, -58), (3, -43)), 0), (((14, -74), (16, -60), (15, -44)), 0), (((23, -72), (26, -60), (27, -48)), 0)): f.stroke(P(*A), PLUM[c], 1.); f.stroke([(x + 1.7, y) for x, y in P(*A)], PLUM[3], .55)
    for x, y, r_ in ((20, -57, 4.), (-4, -56, 3.4)): q = at((x, y)); f.slab([(q[0] - r_, q[1] - r_ * .8), (q[0] + r_ * .8, q[1] - r_), (q[0] + r_, q[1] + r_ * .8), (q[0] - r_ * .8, q[1] + r_)], TAIL, .62); [f.stroke([(q[0] + u, q[1] - r_ - .8), (q[0] + u, q[1] - r_ + 1.2)], REED[4], .45) for u in (-2, 0, 2)]
    # cape of water-lily leaves over the hump
    for x, y, a, r_ in ((26, -66, .9, 11), (17, -64, 1.4, 11), (27, -76, .5, 10.5), (18, -76, 1.2, 12), (7, -68, 1.8, 10), (8, -80, 1.6, 11)): q = at((x, y)); f.form([(q[0] + math.cos(a + u) * r_ * (1 if abs(u) > .3 else .25), q[1] + math.sin(a + u) * r_ * .72 * (1 if abs(u) > .3 else .25)) + ((1,) if abs(u) < .5 else ()) for u in (0, .38, .9, 1.6, 2.4, 3.14, -2.4, -1.6, -.9, -.38)], REED, 5, -.12 + .05 * (x < 20), .1, int(x)); [f.stroke([q, (q[0] + math.cos(a + u) * r_ * .8, q[1] + math.sin(a + u) * r_ * .56)], REED[1], .45) for u in (1., 2.1, -2.1, -1.)]
    # the toad, on the hump: it did not ask to come
    o, z = at((25 + p['toad'][0], -87 + p['toad'][1])), p['toad'][2]
    def toad(f, x, y, z):
        f.form([(x - 7, y + 3), (x - 6.4, y - 1.6), (x - 2, y - 4 * z), (x + 4, y - 3 * z), (x + 8, y + 1), (x + 8, y + 4), (x, y + 4.6)], TOAD, 4, .06, .1, 3); [f.orb(x + u, y - 3.6 * z, 2.5, 2.5, TOAD, .12) for u in (-4, 1.6)]
        for u in (-4.4, 1.2): f.flat(np.hypot(X - x - u, Y - y + 3.8 * z) < 1.6, SOCK[2]); f.flat((np.abs(X - x - u + .5) < .7) & (np.abs(Y - y + 3.8 * z) < 1.1), MUD[0])
        f.stroke([(x - 6, y + 1.2), (x - 2.6, y + .4), (x + 2, y + 1.4)], TOAD[0], .7); f.form([(x + 3, y + 5), (x + 4, y + 1), (x + 8, y + .6), (x + 9.4, y + 4.6)], TOAD, 2, .1); f.stroke([(x - 5, y + 4), (x - 7, y + 4.6)], TOAD[3], .8)
    if not p['hop']: toad(f, o[0], o[1], z)
    # cauldron that hangs from her neck, and the arm that stirs it
    pv = at((-19, -61)); pa = p['pot'] + .004 * p['lean'] if not p['fly'] else p['fly'][2]; cp, sp_ = math.cos(pa), math.sin(pa); pv = pv if not p['fly'] else (CX + p['fly'][0] + .88 * (3 * cp + 20 * sp_), GROUND + p['fly'][1] + .88 * (3 * sp_ - 20 * cp)); C = lambda *L: [(pv[0] + .88 * (u * cp - v * sp_), pv[1] + .88 * (u * sp_ + v * cp)) + tuple(z) for u, v, *z in L]
    def cauldron(back):
        if back: f.stroke(C((-13, 10), (-6, 2), (8, -4)), IRON[3], .9); f.form(C((-14, 11), (-8, 8.6), (2, 8.6), (8, 11), (2, 13.6), (-8, 13.6)), IRON, 2, -.05); return
        m = f.form(C((-14, 11), (-17, 18), (-14, 27), (-6, 31.4), (2, 31), (9, 26), (11, 18), (8, 11), (-3, 14)), IRON, 8, -.07, .10, 5); f.stroke(C((-14.4, 11.4), (-9, 13.8), (-3, 14.4), (4, 13.6), (8.6, 11.4)), IRON[4], .9); f.stroke(C((-15, 14.4), (-9, 17), (-3, 17.6), (4, 16.6), (9.6, 14.4)), IRON[0], .7)
        for u in (-11, 5): f.form(C((u - 1.6, 28.4), (u - 2.4, 33.6), (u + 2, 33.6), (u + 2, 28)), IRON, 2, -.02)
        for u, v in ((-9, 21), (-3, 22.6), (4, 21)): q = C((u, v))[0]; f.flat(np.hypot(X - q[0], Y - q[1]) < 1.1, IRON[3])
        if cp < .2: return
        for u, L in ((-12, 5), (-9.6, 8.), (-2, 4)): q = C((u, 12.6 - .06 * abs(u)))[0]; n = tube([q, (q[0], q[1] + L)], (1.3, 1.6), 10)[0]; f.glow(np.where(n, .62, 0), BREW)
        n = (((X - C((-3, 11.4))[0][0]) / 8.6) ** 2 + ((Y - C((-3, 11.4))[0][1]) / 2.) ** 2 < 1); f.glow(np.where(n, .74 + .24 * np.sin(X * .9 + t * tau * 3), 0), BREW)
    def arm(a_, e_, w_1, lo):                                      # a sleeve like a bell, and a hand like a root
        a, e, w = at(a_), at(e_), at(w_1); u = math.atan2(w[1] - e[1], w[0] - e[0]); ux, uy = math.cos(u), math.sin(u); f.limb([(e[0] * .4 + w[0] * .6, e[1] * .4 + w[1] * .6), w], (2.5, 2.1), SKIN, lo, n=14)
        s_ = 1 if (e[0] - a[0]) * (w[1] - e[1]) - (e[1] - a[1]) * (w[0] - e[0]) > 0 else -1; n1 = (-(e[1] - a[1]), e[0] - a[0]); n_ = math.hypot(*n1) or 1; n1 = (n1[0] / n_, n1[1] / n_); m = (e[0] * .52 + w[0] * .48, e[1] * .52 + w[1] * .48)
        f.form([(a[0] + n1[0] * 6, a[1] + n1[1] * 6), (e[0] + n1[0] * 6.4 - ux * 1, e[1] + n1[1] * 6.4 - uy * 1), (m[0] - uy * 7.4, m[1] + ux * 7.4, 1), (m[0] + ux * 1.6, m[1] + uy * 1.6), (m[0] + uy * 7.4, m[1] - ux * 7.4, 1), (e[0] - n1[0] * 5, e[1] - n1[1] * 5), (a[0] - n1[0] * 6, a[1] - n1[1] * 6)], PLUM, 5, lo + .06, .12, 5); f.stroke([(m[0] - uy * 6 - ux * 1.6, m[1] + ux * 6 - uy * 1.6), (m[0] + uy * 6 - ux * 1.6, m[1] - ux * 6 - uy * 1.6)], PLUM[4], .7); return w, (ux, uy)
    if not p['fly']: cauldron(True)
    a = p['sp']; w = at(p['m2']); q = lambda u, v=0.: (w[0] + math.cos(a) * u - math.sin(a) * v, w[1] + math.sin(a) * u + math.cos(a) * v)
    def ladle():
        f.limb([q(-6), q(4), q(15)], (1.3, 1.4, 1.4), TAIL, .14, n=16); z = q(17.6); f.form([(z[0] - 4.6, z[1] - 1.6), (z[0] + 4.6, z[1] - 1.6), (z[0] + 3.4, z[1] + 2.4), (z[0], z[1] + 3.8), (z[0] - 3.4, z[1] + 2.4)], TAIL, 3, .10)
        if p['full']: f.glow(np.where(np.hypot((X - z[0]) / 4., (Y - z[1] + 1.6) / 1.5) < 1, .5 + .4 * p['full'], 0), BREW); [f.glow(np.where(np.hypot(X - z[0] - u, (Y - z[1] - 5 - v) / 1.4) < 1.1, .6, 0), BREW) for u, v in ((-3, 0), (2, 3))]
    if not p['full']: ladle()
    arm((-9, -70), p['m1'], p['m2'], -.08); f.orb(w[0], w[1], 2.9, 2.7, SKIN, .06); [f.stroke([q(-1.6 + 1.7 * k, -2.4), q(-1.6 + 1.7 * k, 2)], SKIN[1], .45) for k in range(3)]
    if not p['fly']: cauldron(False)
    # head: a nut with a nose, thrust forward from the hump
    o = at((-13 + p['head'][0], -79 + p['head'][1])); r = p['head'][2] + .006 * p['lean']; c, s = math.cos(r), math.sin(r); Q = lambda *L: [(o[0] + u * c - v * s, o[1] + u * s + v * c) + tuple(z) for u, v, *z in L]; j = p['jaw']; pf = p['puff']
    # reeds for hair: they grow by themselves, like the rest of the marsh
    gr = 1 + .3 * p['grow']; heads = []
    for k in range(17 if p['reeds'] else 0):
        an = -2.55 + 2.2 * k / 16 + .05 * math.sin(k * 4.1); L = (13 + 8 * abs(math.sin(k * 2.3 + .6))) * gr; b = Q((3 + 5.4 * math.cos(an), -5 + 4 * math.sin(an)))[0]; an += r; w1 = w_ * (.05 + .03 * (k % 3)); e = (b[0] + math.cos(an + w1) * L, b[1] + math.sin(an + w1) * L + 3 * abs(math.cos(an)) ** 2); m = (b[0] + math.cos(an - .06 + w1 * .3) * L * .55, b[1] + math.sin(an - .06 + w1 * .3) * L * .55)
        if k in (1, 6, 10, 14): L2 = 1.18; e = (b[0] + (e[0] - b[0]) * L2, b[1] + (e[1] - b[1]) * L2); heads.append((b, m, e, k))
        else: f.limb([b, m, e], (2.3, 1.9, .5), REED, -.10 + .14 * (k % 3), n=20)
    for b, m, e, k in heads:
        f.limb([b, m, e], (1.2, 1., .7), REED, .1, n=20); g = lambda v: (m[0] + (e[0] - m[0]) * v, m[1] + (e[1] - m[1]) * v); f.limb([g(.18), g(.5), g(.8)], (2.5, 2.9, 2.4), TAIL, .08, n=14)
        if p['bloom'] > .1: bz = p['bloom']; z = g(1.); [f.form([z, (z[0] + math.cos(-1.57 + u - .3) * 5 * bz, z[1] + math.sin(-1.57 + u - .3) * 5 * bz), (z[0] + math.cos(-1.57 + u) * 9 * bz, z[1] + math.sin(-1.57 + u) * 9 * bz, 1), (z[0] + math.cos(-1.57 + u + .3) * 5 * bz, z[1] + math.sin(-1.57 + u + .3) * 5 * bz)], LILY, 2, .1 + .1 * (u == 0)) for u in (-1.1, 1.1, -.55, .55, 0)]
    f.form(Q((-8, -8.4), (1, -13.4), (11, -10), (13, -5), (8, -6.6), (1, -9.4), (-7, -4.8)), PLUM, 3, .10); f.stroke(Q((-7, -6.8), (1, -11.4), (11, -7.6)), PLUM[4], .6)
    f.limb([at((2, -76)), Q((6, 4))[0]], (6.5, 6), SKIN, -.18, n=12)
    if j > .3: f.form(Q((-10, 7), (-14, 9 + 4 * j), (-9, 13 + 5 * j), (0, 12 + 4 * j), (6, 7)), SKIN, 3, -.02); f.flat(ring(Q((-10, 6), (-11.6, 8.6 + 3 * j), (-7, 10 + 4 * j), (0, 8.6 + 3 * j), (2, 5))), SKIN[0])
    h = f.form(Q((-10, -6), (-3, -10), (6, -9), (11, -3), (11.6 + 2 * pf, 4), (6, 9.6 + pf), (-3, 9.4), (-9, 7), (-11, 2)) if j > .3 else Q((-10, -6), (-3, -10), (6, -9), (11, -3), (11.6 + 2 * pf, 4), (6, 9.6 + pf), (-3, 11), (-10, 14), (-15, 11), (-11, 7), (-11, 2)), SKIN, 6, .06, .12, 4)
    if j <= .3: f.stroke(Q((-10.6, 6.6), (-5, 7.6), (2, 5.4)), SKIN[0], .9); f.slab(Q((-9.4, 7), (-6.8, 7.2), (-8, 3.4)), SOCK, .9); f.slab(Q((-3.4, 7.6), (-1.2, 7), (-2.6, 4)), SOCK, .8)
    else: f.teeth(Q((-9.6, 6.4))[0], Q((1, 5.6))[0], 3, 2.4, SOCK, .9, .7); f.teeth(Q((-10, 9.4 + 3.4 * j))[0], Q((-2, 10 + 3.4 * j))[0], 2, -2.6, SOCK, .85, .7)
    if pf > .3: z = Q((4.6, 4))[0]; f.flat((np.hypot((X - z[0]) / 4.4, (Y - z[1]) / 3.4) < 1) & h & (BAYER < .7), LILY[1])
    f.form(Q((7, -3), (13, -7.4), (17, -9, 1), (13.4, -1), (9, 2.6)), SKIN, 2, .06); z = Q((10.4, 2.6))[0]; f.stroke([z, (z[0] + w_ * .3, z[1] + 4)], REED[3], .8); f.orb(z[0] + w_ * .4, z[1] + 5.6, 1.7, 1.7, LILY, .1)
    # one eye that sees too much and one that has seen enough
    z = Q((2, -2.6))[0]; f.flat((np.hypot((X - z[0]) / 5.8, (Y - z[1]) / 5.2) < 1) & h, SKIN[1]); f.eye(z[0], z[1], 4.8, 4.5, BREW, p['eyes'], -.2 - .4 * p['brow'], SKIN[0], look=(-1. + p['look'], .2), cut=h, k=1.1)
    if p['eyes'] > .3: f.flat((np.abs(X - z[0] + 1. - p['look']) < 1.) & (np.abs(Y - z[1]) < 1.8), SKIN[0])
    z = Q((-7.6, -2))[0]; f.flat((np.hypot((X - z[0]) / 3.4, (Y - z[1]) / 2.6) < 1) & h, SKIN[0]); f.eye(z[0], z[1] + .3, 2.6, 2., BREW, min(1, p['eyes']) * (.6 + .3 * max(0, p['brow'])), .3, SKIN[0], cut=h)
    b = 1.8 * p['brow']; f.form(Q((-3.6, -6 + b), (2, -9.4 + b * .3), (8, -7 - b * .4), (2, -6.8 + b * .4)), REED, 1.6, .16); f.form(Q((-12, -5.4 - b * .3), (-9, -6.6 + b * .4), (-5.4, -4.8 + b), (-9, -4.8 + b * .6)), REED, 1.6, .1)
    f.form(Q((-3.4, -4.4), (-8, -4), (-15, -1), (-20, 4.6), (-20.4, 9), (-17.4, 9.4), (-13.4, 6.4), (-7, 5), (-2.6, 2.4)), SKIN, 3.4, .16, .1); z = Q((-16.4, 7))[0]; f.flat(np.hypot((X - z[0]) / 1.3, (Y - z[1]) / .8) < 1, SKIN[0]); z = Q((-12.4, .6))[0]; f.orb(z[0], z[1], 1.7, 1.6, SKIN, .1); f.stroke([(z[0], z[1] - 1), (z[0] - 1, z[1] - 3.4)], SKIN[0], .4)
    for A in (((5, 5), (7, 1.6), (6, -2)), ((-1, 3.6), (1.6, 4.4), (4, 3))): f.stroke(Q(*A), SKIN[1], .55, h)
    if p['full']: ladle(); f.orb(w[0], w[1], 2.9, 2.7, SKIN, .06)
    z = Q((1.4, -11.6))[0]; p['reeds'] and [f.form([z, (z[0] + math.cos(u + r - .34) * 5, z[1] + math.sin(u + r - .34) * 5), (z[0] + math.cos(u + r) * L, z[1] + math.sin(u + r) * L, 1), (z[0] + math.cos(u + r + .34) * 5, z[1] + math.sin(u + r + .34) * 5)], LILY, 2.4, .12 + .06 * (abs(u) < 2)) for u, L in ((.15, 7.4), (3., 7.4), (-2.6, 9), (-.55, 9), (-2., 9.6), (-1.15, 9.6), (-1.57, 8))]; p['reeds'] and f.orb(z[0], z[1] - .6, 2.1, 1.7, REED, .3)
    # near arm and the broom
    broom(); w = b0; _, u_ = arm((19, -72), p['n1'], p['n2'], .0); z, e_ = at((19, -72)), at(p['n1']); [f.stroke([(z[0] * (1 - a) + e_[0] * a - 5 + 2 * k, z[1] * (1 - a) + e_[1] * a + 2 - 2 * k), (z[0] * (1 - a) + e_[0] * a + 1, z[1] * (1 - a) + e_[1] * a + 3), (z[0] * (1 - a) + e_[0] * a + 6, z[1] * (1 - a) + e_[1] * a - 1)], PLUM[1], .7) for k, a in ((0, .45), (1, .85))]; f.orb(w[0], w[1], 3.2, 3., SKIN, .12); [f.limb(V((-3 + 2 * k, -2.8), (-2.6 + 2 * k, 0), (-3 + 2 * k, 2.6)), (1.05, 1.2, .9), SKIN, .1, n=8) for k in range(4)]
    # smell
    if p['steam'] > 0:
        z = C((-3, 10))[0]; [f.glow(tongue(z[0] + 3.6 * math.sin(k * 2.2), z[1] - 5 - 5 * ((t * 2 + k / 3) % 1), (7 + 5 * (k % 2)) * p['steam'], 1.7, 4 * math.sin(tau * (t + k * .3)), t * 2 + k / 3) * .7 * (~f.solid) * (1 - .5 * ((t * 2 + k / 3) % 1)), BREW) for k in range(3)]
    if p['fly']: cauldron(False)
    if p['hop']: toad(f, CX + p['hop'][0], GROUND + p['hop'][1], p['hop'][2])
    hot = np.zeros((H, W))
    for x, y, z in p['drops']: x, y = CX + x, min(GROUND - 1, GROUND + y); d = np.hypot(X - x, (Y - y) * (1 if y < GROUND - 1 else 2.4)); hot = np.maximum(hot, np.where(d < z, 1. - .6 * d / z, 0))
    f.glow(np.where(~f.solid, hot, 0), BREW)
    for q in (p['f1'], p['f2']):                                   # each stilt in its puddle
        z = G(q)
        if q[1] > -2: d = ((X - z[0] + .5) / 12) ** 2 + ((Y - GROUND - .4) / 1.9) ** 2; m = (d < 1) & ~f.solid; f.ink(m, MUD, .5 + .35 * np.sin(d * 9 - t * tau * 2)); f.norim |= m
    f.p = p; f.toad = toad; f.C = C; return f
def idle(i):
    t, b, l, l2, l3 = sway(i); st = tau * 2 * t                        # she stirs, twice in every breath; the stilts creak
    return figure(t=t, lean=2.6 * l, sq=1 + .010 * b, head=(-.9 * l2, .6 * l2 - .3 * b, .05 * l2), pot=.05 * l3, m1=(-26 + 1. * math.cos(st), -59 - .8 * math.sin(st)), m2=(-40 + 2.6 * math.cos(st), -60 + 1.2 * math.sin(st)), sp=.95 - .10 * math.cos(st), n1=(32, -60 - .6 * b), n2=(28 + .4 * l, -48 - .8 * l2), ba=-.98 + .04 * l3, wind=2.2 * l3, eyes={16: .5, 17: .1, 18: .6}.get(i, 1.), look=.7 * math.sin(tau * t + 1), toad=(0, .3 * b, {4: .5, 5: .5, 13: .6}.get(i, 1.)))
def spatter(t, x, y, n=7, vx=-12., seed=0): R_ = np.random.default_rng(seed + 5); return tuple((x + a * t, min(-1., y - b * t + 42 * t * t), c) for a, b, c in zip(R_.uniform(vx * 2.6, -vx * .4, n), R_.uniform(22, 58, n), R_.uniform(1.4, 3.2, n)))
AT = steps(BASE, None, dict(lean=5, f2=(-13, -5), head=(1, 1, .06), n1=(37, -64), n2=(38, -57), ba=-.8, m1=(-25, -62), m2=(-37, -66), sp=.8, pot=.1, brow=.6, wind=-2), dict(lean=11, sq=.98, f2=(-7, -12), head=(2, 1, .10), n1=(38, -74), n2=(45, -74), ba=-.5, m1=(-26, -68), m2=(-38, -76), sp=.4, pot=.22, jaw=.5, brow=.9, wind=-4, toad=(0, 0, .7)), dict(lean=17, sq=.96, f2=(-2, -17), head=(3, 2, .14), n1=(37, -82), n2=(48, -86), ba=-.3, m2=(-37, -82), sp=.1, pot=.36, jaw=.7, brow=1., eyes=1.1, wind=-6, toad=(1, 0, .5)),
    dict(x=-18, lean=-6, sq=1.05, f2=(-46, -8), f1=(10, 0), head=(-1, 0, -.04), n1=(32, -88), n2=(20, -101), ba=-2.75, m1=(-27, -66), m2=(-41, -70), sp=.6, pot=-.35, jaw=1., wind=6, toad=(2, -6, 1.2)), dict(x=-28, lean=-26, sq=.84, f2=(-56, 0), f1=(0, 0), head=(-3, 3, -.12), n1=(4, -66), n2=(-17, -56), ba=2.42, m1=(-22, -72), m2=(-33, -84), sp=.2, pot=.5, jaw=1.1, eyes=1.2, wind=8, toad=(3, -10, 1.2)), dict(sq=.86, lean=-24, n2=(-16, -57), ba=2.46, pot=-.3, jaw=.7, wind=-4, toad=(1, 0, .5)),
    dict(x=-19, lean=-10, sq=.95, f2=(-40, 0), f1=(2, -8), head=(-1, 1, 0.), n1=(24, -56), n2=(6, -48), ba=2.75, m1=(-26, -62), m2=(-38, -68), sp=.6, pot=.2, jaw=.4, brow=.4, eyes=1., wind=-3, toad=(0, 0, .9)), dict(x=-9, lean=-2, sq=.99, f2=(-26, 0), f1=(12, -4), n1=(33, -56), n2=(24, -45), ba=-1.6 + tau, m1=BASE['m1'], m2=(-39, -62), sp=.9, pot=-.12, jaw=.2, brow=.1, wind=2, toad=(0, 0, 1.)), dict(x=-2, lean=0, sq=1., f2=(-17, 0), f1=(18, 0), head=(0, 0, 0.), n1=(32, -59), n2=(27, -48), ba=-1.08 + tau, m2=BASE['m2'], sp=.95, pot=.05, brow=0., wind=.6))
def attack(i):
    if i == 0: return idle(0)
    f = figure(**{**AT[i], 't': i / 10, 'drops': spatter((i - 3) / 3, -48, -40, 8) if 4 <= i <= 7 else ()})
    if i == 4: was = f.lit.copy(); sweep(f, CX - 4, GROUND - 78, 66, 5.9, 4.0, 16, 1.); f.lit &= was | ~f.solid
    if i == 5: was = f.lit.copy(); sweep(f, CX - 38, GROUND - 58, 76, 4.5, 2.7, 17, .9); f.glow(blast(CX - 108, GROUND - 10, 16, .9, 4, .7), STEELARC); f.lit &= was | ~f.solid; dust(f, CX - 100, GROUND - 1, 9, 26, 1.2, 4)
    if i == 6: dust(f, CX - 100, GROUND - 2, 9, 34, .8, 4)
    return f
CT = steps(BASE, None, dict(lean=-2, m1=(-24, -58), m2=(-37, -56), sp=1.15, head=(-1, 2, -.08), look=-.6, brow=.2), dict(lean=0, m1=(-28, -58), m2=(-44, -56), sp=-.30, full=1., head=(-1, 1, -.04), eyes=.8), dict(lean=3, m1=(-29, -59), m2=(-43, -62), sp=-.36, full=.7, head=(1, 0, .16), eyes=.35, jaw=.7, toad=(0, 0, 1.3)), dict(lean=4, m1=(-27, -62), m2=(-43, -66), sp=.3, full=0., head=(1, 0, .06), eyes=1.25, jaw=.1, puff=1., brow=-.8, toad=(0, 0, .5), wind=-2), dict(lean=2, sq=1.03, m1=(-27, -60), m2=(-42, -64), sp=.5, head=(0, -2, .02), puff=.8, grow=.8, bloom=.6, wind=3, f2=(-15, -5), look=.6), dict(sq=1.05, grow=1.5, bloom=1., wind=-3, f2=(-15, 0), f1=(20, -5), look=-.6, jaw=.7, puff=.4, toad=(0, 0, 1.2)), dict(sq=1.03, grow=1.3, wind=3, f1=(20, 0), f2=(-15, -4), look=.6), dict(sq=1.02, grow=.9, bloom=.8, wind=-2, f2=(-15, 0), jaw=.4, puff=0., eyes=1., brow=0., look=0.), dict(sq=1., lean=1, grow=.4, bloom=.35, wind=1, m1=(-26, -59), m2=(-40, -61), sp=.85, jaw=.2, toad=(0, 0, 1.)), dict(lean=0, grow=.1, bloom=0., wind=0., head=(0, 0, 0.), m1=BASE['m1'], m2=BASE['m2'], sp=.95), None)
def cast(i):
    if i in (0, 11): return idle(0)
    f = figure(**{**CT[i], 't': i / 12})
    if 4 <= i <= 9:                                                # it goes down hot
        q = i - 4; hot = np.zeros((H, W))
        for k in range(9): u = (q / 6 + k * .29) % 1; r_ = 2.3 + 2.4 * u * (k % 3) / 2; d = np.hypot(X - CX + 26 - (k * 37 % 74) - 4 * math.sin(u * 7 + k), Y - GROUND + 62 + 62 * u); hot = np.maximum(hot, np.where((d < r_) & (d > r_ - 1.1), .8 - .4 * u, 0))
        f.glow(np.where(~f.solid, hot, 0), BREW); sparks(f, [(CX - 14 + 32 * math.cos(k * 2.4 + i), GROUND - 96 - 14 * math.sin(k * 1.9 + i), 1. + .3 * (k % 2)) for k in range(8)], BREW)
    return f
HT = steps(BASE, dict(x=4, lean=15, sq=.98, f2=(-22, -12), head=(4, -1, .24), n1=(39, -72), n2=(46, -78), ba=-.8, m1=(-24, -72), m2=(-34, -86), sp=-.6, pot=.55, jaw=1.1, eyes=1.2, brow=-1., wind=-8, toad=(4, -8, 1.3)), dict(x=7, lean=22, sq=.96, f2=(-24, -20), head=(6, 0, .34), n2=(45, -84), ba=-.95, m2=(-28, -92), sp=-1., pot=.75, jaw=1.2, wind=-10, toad=(6, -13, 1.3)), dict(x=6, lean=6, f2=(-8, 0), f1=(26, -8), head=(1, 1, .06), n1=(36, -66), n2=(42, -62), ba=-.5, m1=(-26, -66), m2=(-40, -74), sp=.2, pot=-.4, jaw=.6, eyes=1., wind=5, toad=(1, -2, 1.)), dict(x=4, lean=-7, f1=(24, 0), f2=(-11, -5), head=(-1, 1, -.06), n1=(33, -60), n2=(31, -51), ba=-.9, m1=BASE['m1'], m2=(-40, -63), sp=.8, pot=.25, jaw=.3, brow=.8, wind=4, toad=(0, 0, .5)), dict(x=2, lean=3, f2=(-14, 0), head=(0, 0, .02), n1=(32, -60), n2=(28, -49), ba=-1., m2=BASE['m2'], sp=.95, pot=-.1, jaw=.2, wind=-2, toad=(0, 0, 1.)), dict(x=0, lean=-1, f1=BASE['f1'], f2=BASE['f2'], n2=BASE['n2'], ba=-.98, pot=.04, brow=.5, wind=.6), None)
def hurt(i): return idle(0) if i == 6 else figure(**{**HT[i], 't': i / 7, 'drops': spatter(i / 3 + .1, -30, -48, 6, -8., 1) if i < 4 else ()})
DOWN = dict(x=0, y=-34, lean=0, sq=.92, f1=(47, -1), f2=(-44, -1), snap=1., steam=0.)
DT = steps(BASE, dict(HT[0]), dict(HT[1]), dict(x=5, lean=-6, f1=(25, 0), f2=(-12, 0), head=(-1, 0, -.05), n1=(38, -70), n2=(44, -78), ba=-.4, m1=(-27, -70), m2=(-39, -82), sp=-.4, pot=-.5, jaw=.8, eyes=1.25, brow=-1., wind=5, snap=.3, toad=(0, -2, 1.2)), dict(x=3, y=-7, lean=6, f1=(34, 0), f2=(-26, 0), snap=.8, n2=(46, -86), ba=-.1, m2=(-37, -90), fly=(-26, -66, -.7), wind=8, hop=(28, -98, 1.4)), dict(x=1, y=-22, lean=3, sq=.97, f1=(42, 0), f2=(-37, 0), snap=1., n1=(40, -72), n2=(48, -84), ba=.3, m2=(-34, -94), sp=-1., fly=(-32, -108, -1.9), wind=10, hop=(34, -112, 1.4), jaw=1.1, steam=0.), dict(DOWN, head=(0, 0, .04), n1=(36, -62), n2=(46, -58), ba=.6, m1=(-27, -62), m2=(-40, -62), sp=.2, fly=(-24, -112, -2.7), look=-1., eyes=1.25, jaw=.5, wind=2, hop=(38, -100, 1.3)), dict(DOWN, sq=.86, head=(0, 1, .02), n1=(35, -56), n2=(45, -46), ba=.35, m2=(-41, -52), sp=.6, fly=(-12, -42, -3.0), reeds=0, jaw=.1, eyes=0., wind=0, hop=(30, -70, 1.)), dict(DOWN, sq=.74, wind=-1, n1=(35, -52), n2=(46, -42), ba=.12, fly=(-13, -26, -3.24), hop=(10, -82, 1.3)), dict(DOWN, sq=.70, fly=(-13, -22, -3.05), n2=(46, -41), ba=.06, hop=(-13, -48, 1.2)), dict(sq=.68, fly=(-13, -20, -3.12), hop=(-13, -36, .6)), dict(hop=(-13, -36, 1.)), dict(hop=(-13, -36, 1.)))
def death(i):
    d = DT[min(i, len(DT) - 1)]; f = figure(**{**d, 't': i / 17, 'reeds': 0 if i >= 7 else 1, 'drops': spatter((i - 3) / 3, -34, -84, 9, -4., 2) if 4 <= i <= 6 else tuple((-44 + 9 * k + 3 * (k % 2), 0, 3.4 - .6 * (k % 3)) for k in range(5)) if i > 6 else ()})
    if i in (6, 7): dust(f, CX, GROUND - 1, 9, 36, 1. if i == 6 else .7, 4)
    if i == 8: dust(f, CX, GROUND - 2, 9, 42, .5, 4)
    f.gone = {11: .10, 12: .27, 13: .47, 14: .68, 15: .90, 16: 9}.get(i, 0); return f
CLIPS = dict(idle=(idle, 24), attack=(attack, 10), cast=(cast, 12), hurt=(hurt, 7), death=(death, 17)); STRIKES = dict(attack=[5]); VOICE, LIGHT, BITS = 'hag', BREW, PLUM
