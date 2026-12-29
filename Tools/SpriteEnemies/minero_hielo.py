"""Minero de Cristal: he went down with an empty cart, before there was a castle, and has not wanted to get out of it since. Crystals have grown on whatever he left still."""
import kit; CANVAS = (304, 164, 170, 144); kit.canvas(*CANVAS)
from kit import *
ICE = ramp('0c2444', '1a5c84', '34a8bc', '86e6dc', 'effff8'); COAT = ramp('240f1c', '5a2624', '964428', 'c8743a', 'eeb070'); FLEECE = ramp('3c3a56', '8c8a9e', 'd4cec8', 'fbf4e2'); SKIN = ramp('2c2038', '64506a', '9c8290', 'd0b4ac', 'f2dcc8'); OAK = ramp('150f18', '34262c', '5a4238', '86684c'); IRON = ramp('10131e', '2c3446', '56647a', '94a4b0', 'd8e4e4'); NOSE = ramp('a83a34', 'ee7a5a'); HOT = ramp('5a1410', 'c83a18', 'ff8c28', 'ffd468', 'fffbe0'); PAINT = ramp('d8c078')
PALETTE = ICE + COAT + FLEECE + SKIN + OAK + IRON + NOSE + PAINT
#  x, y, tip: where the cart is and how much it tips (over which wheel: piv); wr: how far the wheels have turned; lean, sq: him, from the rim up; g, a: the hand of the pick and where the pick points; e: that elbow; e2, h2: the other arm; lamp: swing of the lantern; heat: what he has taken in; loose: crystals thrown about
BASE = dict(x=0., y=0., tip=0., piv=0., wr=0., lean=0., sq=1., rise=0., head=(0., 0., 0.), hat=(0., 0., 0.), g=(-30., -58.), a=-1.86, e=(-26., -46.), e2=(23., -46.), h2=(9., -37.), lamp=0., fire=.55, heat=.12, jaw=.1, eye=.9, brow=.4, beard=0., bounce=0., loose=(), wheel=None, back=0, steam=0., t=0., slump=0.)
def figure(**kw):
    p = dict(BASE); p.update(kw); f = Fig(); ca, sa = math.cos(p['tip']), math.sin(p['tip']); pv = (p['piv'], -8.)
    def C(q): u, v = q[0] - pv[0], q[1] - pv[1]; return (CX + p['x'] + pv[0] + u * ca - v * sa, min(GROUND + .6, GROUND - p['y'] + pv[1] + u * sa + v * ca)) + tuple(q[2:])
    def man(q):
        h = (-34 - q[1]) / 48.; c = p['lean'] * math.copysign(abs(h) ** 1.35, h) if h > 0 else 0; return C((q[0] + c, -34 - p['rise'] + (q[1] + 34) * p['sq'] + p['slump'] * max(0, h) ** 1.5) + tuple(q[2:]))
    K = lambda *L: [C(q) for q in L]; P = lambda *L: [man(q) for q in L]; ht = p['heat']; bo = p['bounce']
    def crystal(o, a, L, w, lo=0., ice=ICE):                       # a prism: a bright face, a dark one, an edge between them
        c, s = math.cos(a), math.sin(a); Q = lambda u, v: (o[0] + u * c - v * s, min(GROUND + .6, o[1] + u * s + v * c)); up = 1 if c * LY - s * LX > 0 else -1; w = w * up
        f.slab([Q(-3, -w), Q(L * .74, -w * .86), Q(L, 0), Q(L * .78, w * .84), Q(-3, w)], ice, .46 + lo); f.slab([Q(-2, w * .9), Q(L * .76, w * .74), Q(L * .97, 0), Q(L * .66, -w * .1), Q(-2, -w * .1)], ice, .74 + lo, line=ice[3])
        f.stroke([Q(0, -w * .14), Q(L * .64, -w * .14), Q(L * .94, -w * .02)], ice[4], .5); f.stroke([Q(L * .2, w * .5), Q(L * .56, w * .44)], ice[4], .55)
        if ht > .3: m = poly([Q(-3, -w), Q(L * .74, -w * .86), Q(L, 0), Q(L * .78, w * .84), Q(-3, w)]); d = np.hypot(X - o[0], Y - o[1]); f.glow(np.where(m & (np.abs((X - o[0]) * -s + (Y - o[1]) * c) < abs(w) * .5), (1.15 - d / (L * 1.02)) * (ht - .3) * 1.35, 0), HOT)
    # wheels of the far side, and the crook that holds the lantern
    def wheel(o, r, lo, turn):
        f.orb(o[0], o[1], r, r, IRON, lo); d = np.hypot(X - o[0], Y - o[1]); f.ink(d < r - 2.2, OAK, np.full((H, W), .12), 0)
        for k in range(5): z = turn + k * tau / 5; f.stroke([o, (o[0] + (r - 1.6) * math.cos(z), o[1] + (r - 1.6) * math.sin(z))], IRON[3 if lo > -.1 else 1], .8, d < r - 1)
        f.orb(o[0], o[1], 2.3, 2.3, IRON, lo + .2)
    for u in (-9, 20): wheel(C((u, -9)), 7.4, -.24, p['wr'] + 1)
    L0 = K((25, -30), (28, -54), (30, -76), (38, -84), (45, -78), (45, -73)); f.limb(L0, (2., 1.8, 1.7, 1.6, 1.4, 1.2), IRON, .04, n=60)
    # what the cart carries behind him
    J = lambda q, k: C((q[0], q[1] - bo * (1 + .5 * (k % 3))))
    for k, (q, a, L, w, lo) in enumerate((((25, -33), -.80, 24, 5., -.16), ((14, -34), -1.62, 30, 5.4, -.18), ((20, -34), -1.18, 33, 6.2, -.02), ((29, -34), -.42, 15, 4.2, .0), ((-22, -33), -2.25, 15, 4., -.10))): crystal(J(q, k), a + p['tip'], L, w, lo)
    # the lantern itself hangs straight down, whatever the cart does
    q = L0[-1]; z = p['lamp']; c, s = math.cos(z), math.sin(z); G = lambda *L: [(q[0] + u * c - v * s, min(GROUND + .6, q[1] + u * s + v * c)) for u, v in L]
    f.stroke(G((0, 0), (-2.6, 3), (0, 5)), IRON[3], .6, np.ones((H, W), bool)); f.stroke(G((0, 0), (2.6, 3), (0, 5)), IRON[3], .6, np.ones((H, W), bool)); f.form(G((-5, 9), (-2, 4), (2, 4), (5, 9)), IRON, 3, .06); m = f.form(G((-4.6, 9), (4.6, 9), (5.4, 15), (4.2, 21), (-4.2, 21), (-5.4, 15)), IRON, 2, -.2); f.form(G((-5.6, 20), (5.6, 20), (5, 24), (-5, 24)), IRON, 2, .06)
    lp = G((0, 15.6))[0]; fl = p['fire']
    if fl > .02: f.glow(np.where(ring(G((-3.6, 9.6), (3.6, 9.6), (4.2, 15), (3.2, 20), (-3.2, 20), (-4.2, 15))), .20 + .5 * fl, 0), HOT); bq = G((0, 20))[0]; f.glow(np.where(m, tongue(bq[0], bq[1], 7 + 4 * fl, 2.2 + 1.2 * fl, -2 * z, p['t'] * 3), 0), HOT)
    f.stroke(G((-1.6, 9), (-1.9, 15), (-1.6, 20)), IRON[1], .5); f.stroke(G((1.9, 9), (2.2, 15), (1.9, 20)), IRON[1], .5)
    # the pick and the arm that brandishes it: behind his head
    gp = man(p['g']); pa = p['a'] + p['tip']; c1, s1 = math.cos(pa), math.sin(pa); A = lambda *L: [(gp[0] + u * c1 - v * s1, min(GROUND + .8, gp[1] + u * s1 + v * c1)) + tuple(z_) for u, v, *z_ in L]
    def pick():
        f.limb(A((-13, .6), (0, 0), (16, -.4), (35, 0)), (2.1, 2., 1.9, 2.2), COAT, .16, lambda u, d: .14 * np.sin(u * 50), n=50)
        f.form(A((30, -4), (27, -12), (20, -20), (11, -25.6, 1), (23, -23), (33, -14), (37.4, -4), (37.4, 4), (33, 13), (24, 21), (15, 25, 1), (21, 19), (27, 11), (30, 4)), IRON, 3, .12); f.stroke(A((14, -25), (25, -21.4), (34, -11), (36, -3)), IRON[4], .6); f.form(A((28, -3.6), (39, -3.6), (39, 3.6), (28, 3.6)), IRON, 2, .0); q_ = A((33.4, 0))[0]; f.flat(np.hypot(X - q_[0], Y - q_[1]) < 1.1, IRON[4])
        if ht > .3:                                               # the point that bites has gone red
            m_ = ring(A((27, -12), (20, -20), (11, -25.6, 1), (23, -23), (33, -14))); q_ = A((11, -25.6))[0]; f.glow(np.where(m_, (1.25 - np.hypot(X - q_[0], Y - q_[1]) / 20) * (ht - .1) * 1.1, 0), HOT)
    def mitt(q, lo, thumb):
        x, y = q; f.form([(x - 5, y - 1), (x - 3.4, y - 4.6), (x + 2, y - 5), (x + 5, y - 2), (x + 4.6, y + 3), (x, y + 4.6), (x - 4.4, y + 3)], COAT, 3, lo); f.stroke([(x + thumb, y - 4), (x + thumb * .4, y - .6), (x + thumb * 1.2, y + 2)], COAT[0], .6)
    def sleeve(s0, e, h, lo):
        S, E = man(s0), man(e); m0 = ((S[0] + E[0]) / 2, (S[1] + E[1]) / 2); d = (h[0] - E[0], h[1] - E[1]); n = math.hypot(*d) or 1; d = (d[0] / n, d[1] / n); f.limb([S, m0, E, (E[0] + d[0] * n * .5, E[1] + d[1] * n * .5), (h[0] - d[0] * 4, h[1] - d[1] * 4)], (8., 7.4, 7., 5.8, 5.2), COAT, lo, lambda u, q_: .14 * (noise(u * 22, q_ * 3, 5) - .5), n=44)
        f.stroke([(E[0] - d[1] * 4 - d[0], E[1] + d[0] * 4 - d[1]), (E[0] + d[0] * 1.6, E[1] + d[1] * 1.6)], COAT[1], .8); F = lambda u, v: (h[0] - d[0] * u - d[1] * v, h[1] - d[1] * u + d[0] * v); f.form([F(3, -5.6), F(3, 5.6), F(8, 5.2), F(8, -5.2)], FLEECE, 3, lo + .06, .4, 3)
    pick(); sleeve((-9, -57), p['e'], gp, -.10); mitt(gp, -.02, 1.)
    # coat: a bear of a man from the waist up, with the fleece turned out
    b0 = f.form(P((-14, -32), (-19, -42), (-18, -54), (-10, -63), (2, -66), (15, -63), (22, -53), (23, -42), (19, -32)), COAT, 12, .06, .18, 3); f.stroke(P((15, -61), (18, -50), (17, -36)), COAT[1], .8); f.stroke(P((3, -50), (5, -42), (4, -34)), COAT[1], .8)
    for u, v in ((12, -52), (13, -44)): f.slab(P((u - 3, v), (u + 3, v - .6), (u + 3, v + 2), (u - 3, v + 2.4)), OAK, .6)
    f.form(P((-15, -61), (-4, -66), (10, -67), (19, -61), (17, -55), (6, -54), (-6, -53), (-16, -55)), FLEECE, 5, .02, .5, 6)
    q = man((19, -58)); crystal((q[0], q[1]), -.95 + p['tip'], 13, 3.4, .02); crystal((q[0] - 4, q[1] - 2), -1.5 + p['tip'], 9, 2.8, .06)
    # cart: oak planks, iron bands, one wheel that squeaks
    f.slab(K((-30, -36), (33, -36), (24, -11), (-21, -11)), OAK, .60, .22, .22)
    for v in (-29, -22, -16): k = (v + 36) / 25; f.stroke(K((-30 + 9 * k, v), (33 - 9 * k, v)), OAK[0], .7); f.stroke(K((-29 + 9 * k, v + 1.4), (32 - 9 * k, v + 1.4)), OAK[3], .45)
    for u, v, L in ((-20, -26, 6), (-3, -19, 7), (12, -26, 8), (-10, -32.6, 6), (18, -18.6, 5)): f.stroke(K((u, v), (u + L, v + .4)), OAK[1], .5)
    for u0, u1 in ((-24, -16.4), (-2, 1), (27, 19.4)): f.slab(K((u0 - 2, -36), (u0 + 2.4, -36), (u1 + 2.2, -11), (u1 - 1.8, -11)), IRON, .46, .2, .1); [f.flat(np.hypot(X - r_[0], Y - r_[1]) < 1., IRON[4]) for r_ in K((u0 + .2 + (u1 - u0) * .12, -31.5), (u0 + (u1 - u0) * .85, -14))]
    f.slab(K((-23, -13), (26, -13), (25, -8), (-22, -8)), IRON, .40, .1, .3); f.stroke(K((-22, -12), (25, -12)), IRON[3], .5); f.form(K((-23, -13), (-29, -13), (-32, -10), (-29, -8), (-27, -10), (-23, -9)), IRON, 2, .1)
    q = C((10, -24)); f.stroke([(q[0] - 3, q[1] - 4), (q[0] + 3, q[1] - 4), (q[0] - .4, q[1] + 4)], PAINT[0], .8)
    for k, u in enumerate((-14, 17)):
        if p['wheel'] is not None and k == 0: w_ = p['wheel']; wheel((CX + w_[0], GROUND + w_[1]), 8.4, .04, w_[2]); continue
        wheel(C((u, -8)), 8.4, .04, p['wr'])
    f.form(K((-33, -39), (35, -39), (36, -35.6), (34, -33), (-32, -33), (-34, -35.6)), IRON, 3, .14); [f.flat(np.hypot(X - r_[0], Y - r_[1]) < .9, IRON[1]) for r_ in K(*[(u, -35.6) for u in range(-28, 34, 8)])]
    for u, a, L, w in ((-19, -2.0, 9, 3), (-13, -1.4, 7, 2.6), (29, -1.1, 9, 3.)): q = C((u, -37)); crystal((q[0], q[1] - bo * .6), a + p['tip'], L, w, .05)
    # icicles along the rim
    for u, L in ((-29, 6), (-25, 10), (-21, 5), (16, 5), (21, 9), (25, 6), (30, 8)): r_ = C((u, -33)); f.slab([(r_[0] - 1.5, r_[1]), (r_[0] + 1.5, r_[1]), (r_[0] + .1, r_[1] + L)], ICE, .85, .5)
    # head: hat grown over with ice, a nose like a coal, a beard that goes down to the cart
    o = man((-6 + p['head'][0], -64 + p['head'][1])); hr = p['head'][2] + p['tip'] + .012 * p['lean']; hd = about((-6, -64), hr, (o[0] + 6, o[1] + 64)); N = lambda *L: [hd(q) for q in L]; j = p['jaw']; bd = p['beard']
    h = f.form(N((-18, -78), (-6, -82), (6, -79), (9, -70), (6, -61), (-5, -56), (-17, -59), (-20, -68)), SKIN, 8, .08); f.form(N((4, -73), (9, -75), (12, -70), (8, -65), (4, -67)), SKIN, 2, .06); f.stroke(N((7, -72), (9, -70.6), (7.4, -68)), SKIN[1], .6)
    B = [(-20, -64), (-23, -56), (-24 + bd * .3, -46), (-23 + bd * .6, -36), (-20 + bd, -26, 1), (-17 + bd * .8, -33), (-13 + bd * 1., -21, 1), (-9.6 + bd * .8, -31), (-5 + bd, -24, 1), (-3 + bd * .7, -34), (1 + bd * .8, -31, 1), (3 + bd * .3, -44), (7, -55), (8, -66), (3, -62), (-4, -60 + 2 * j), (-13, -60 + 2 * j)]
    f.form(N(*B), FLEECE, 7, .04, .12, 8)
    for L in (((-18, -58), (-20, -46), (-19.6 + bd * .7, -32)), ((-12, -56), (-13, -42), (-13 + bd * .8, -27)), ((-5, -57), (-6, -44), (-5.6 + bd * .7, -31)), ((2, -58), (0, -46), (-.4 + bd * .5, -37))): f.stroke(N(*L), FLEECE[1], .8); f.stroke([(x + 1.5, y) for x, y in N(*L)], FLEECE[3], .5)
    for (u, v), L in (((-20 + bd, -27), 7), ((-13 + bd, -23), 9), ((-5 + bd, -26), 6), ((1 + bd * .8, -32.6), 5)): r_ = N((u, v))[0]; f.slab([(r_[0] - 2.2, r_[1] - 3), (r_[0] + 2.2, r_[1] - 3), (r_[0] + .2, min(GROUND, r_[1] + L))], ICE, .9, .5)
    if j > .2: f.flat(ring(N((-18, -60), (-12, -61), (-7, -59), (-8, -56 + 4 * j), (-13, -55 + 5 * j), (-17, -56.6 + 3 * j))), SKIN[0]); f.slab(N((-15.4, -60), (-12, -60.4), (-12, -57.6), (-15, -57.4)), FLEECE, .8)
    f.form(N((-13, -66), (-19, -66), (-26, -61), (-27, -55, 1), (-20, -58), (-13, -60.6), (-5, -58), (3, -54, 1), (2, -61), (-5, -66)), FLEECE, 4, .12, .1, 9); f.stroke(N((-22, -60.6), (-13, -63), (-3, -60)), FLEECE[1], .5)
    for (u, v), w_, s_ in (((-17.6, -71.6), 2.7, 1), ((-6.6, -71.6), 3.6, -1)):
        q = N((u, v))[0]; f.flat((np.hypot((X - q[0]) / (w_ + 1.4), (Y - q[1]) / 3.8) < 1) & h, SKIN[0])
        if p['eye'] > .05: f.eye(q[0], q[1], w_, 2.9, HOT, p['eye'], .3 * s_ * (1 + p['brow']), SKIN[0], look=(-.8, .3), cut=h, k=.9 + .4 * ht)
        else: f.stroke([(q[0] - w_, q[1]), (q[0] + w_, q[1] + .4)], SKIN[2], .6)
        b = 1.8 * p['brow']; f.form(N((u - 4.4 * s_, v - 5 - b * .3), (u, v - 5.6 + b * .3), (u + 4.6 * s_, v - 3.4 + b), (u + 3 * s_, v - 1.4 + b), (u - 1 * s_, v - 3.2 + b * .3), (u - 4.8 * s_, v - 2.6)), FLEECE, 2, .16)
    f.form(N((-12, -73), (-16, -71), (-20.6, -67.6), (-19.6, -63.4), (-14, -62.6), (-9.6, -65)), SKIN, 4, .10); q = N((-17.6, -66))[0]; f.flat((np.hypot((X - q[0]) / 3.6, (Y - q[1]) / 3) < 1), NOSE[0]); f.flat(np.hypot(X - q[0] + .8, Y - q[1] + .8) < 1.5, NOSE[1])
    T = about((-4, -78), p['hat'][2], p['hat'][:2]); M = lambda *L: N(*[T(q) for q in L])
    f.form(M((-16, -78), (-16, -88), (-9, -93), (2, -93), (9, -88), (10, -77)), OAK, 6, .22, .14, 4); f.form(M((-26, -77), (-20, -80.4), (-6, -80), (8, -80), (19, -77), (18, -73.4), (6, -75), (-8, -74.6), (-24, -73.6)), OAK, 3, .28); f.form(M((-16.6, -83), (-4, -81.6), (10, -83), (10.4, -79.4), (-4, -78), (-17, -79.6)), COAT, 2, .10)
    for (u, v), a, L, w in (((8, -86), -.8, 11, 3.4), ((2, -90), -1.35, 9, 3.8), ((-6, -91), -2.0, 7.4, 3.)): q = M((u, v))[0]; crystal(q, a + hr + p['hat'][2], L, w, .05)
    for u, L in ((-22, 5), (-17, 3.4), (14, 6)): r_ = M((u, -74.4))[0]; f.slab([(r_[0] - 1.2, r_[1]), (r_[0] + 1.2, r_[1]), (r_[0], r_[1] + L)], ICE, .9, .4)
    # near arm: a mitten on the rim, or wherever it is needed
    hh = man(p['h2']); sleeve((14, -55), p['e2'], hh, .10); mitt(hh, .16, -1.6)
    for k, (u, v, a, L) in enumerate(p['loose']): crystal((CX + u, min(GROUND - 3, GROUND + v)), a, L, L * .3, .04)
    if p['steam']:
        q = N((11, -74))[0]; f.smoke([(q[0] + 5 + 15 * z_, q[1] - 2 - 9 * z_ + 2 * math.sin(9 * z_ + p['t'] * 20), (2. + 4 * z_) * p['steam'], 1.2) for z_ in (.05, .3, .6, .95)], FLEECE)
    f.p = p; f.lamp = lp; f.tipp = A((11, -25.6))[0]; f.mouth = N((-20, -58))[0]; return f
def idle(i):
    t, b, l, l2, l3 = sway(i); roll = 2.4 * l                    # the cart is never quite still: it rolls a hand's breadth and comes back, and the lantern swings after it
    return figure(t=t, x=roll, wr=roll / 8.4, sq=1 + .014 * b, lean=-2.2 * l2, head=(-.4 * l2, .5 * l2, .03 * l3), hat=(0, 0, .02 * l3), lamp=.22 * l2 + .10 * l3, g=(-30 - .8 * l2, -58 - 1.2 * b), a=-1.86 + .06 * l3, e=(-26 - .4 * l2, -46 - .5 * b), beard=1.6 * l3, heat=.12 + .10 * max(0, b), eye={15: .5, 16: 0., 17: .5}.get(i, .9), fire=.55 + .12 * math.sin(tau * 3 * t), brow=.4 + .3 * max(0, l), jaw=.1 + .5 * (i in (20, 21, 22)), steam=.0)
AT = steps(BASE, None,
    dict(x=5, wr=.6, tip=.02, lean=3, g=(-29, -64), a=-1.6, e=(-28, -50), e2=(23, -45), lamp=-.4, beard=-2, brow=.8, heat=.4, head=(0, 1, .02)),
    dict(x=11, wr=1.3, tip=.05, piv=17, lean=9, sq=1.03, g=(-16, -92), a=-1.0, e=(-27, -72), lamp=-.7, beard=-4, brow=1., heat=.7, head=(1, 0, .06), jaw=.4, fire=.8),
    dict(x=15, wr=1.8, tip=.13, piv=17, lean=13, sq=1.05, g=(-5, -100), a=-.45, e=(-22, -80), h2=(8, -37), lamp=-.5, beard=-5, heat=.95, jaw=.8, head=(1, 0, .10), bounce=1.5),
    dict(x=-18, wr=-2., y=3, tip=-.08, piv=-14, lean=-13, sq=1.04, g=(-26, -88), a=-2.2, e=(-30, -70), lamp=.9, beard=6, heat=1., jaw=1., head=(-1, 1, -.04), bounce=5, hat=(1, -2, .08)),
    dict(x=-34, wr=-3.8, y=0, tip=-.30, piv=-14, lean=-24, sq=.92, g=(-33, -47), a=-3.42, e=(-30, -58), e2=(20, -48), lamp=1.0, beard=3, heat=1.1, jaw=1., head=(-1, 3, -.02), bounce=8, hat=(0, -4, .14), brow=1.2, fire=1.),
    dict(x=-35, wr=-3.9, tip=-.26, lean=-22, sq=.90, lamp=.2, beard=-2, heat=.8, bounce=4, hat=(0, -1, .05), jaw=.6),
    dict(x=-26, wr=-2.8, tip=.04, piv=17, lean=-6, sq=.97, g=(-30, -50), a=-2.8, e=(-27, -46), e2=(23, -45), lamp=-.7, beard=-3, heat=.5, bounce=3, head=(0, 2, .03), hat=(0, 0, 0), jaw=.3, brow=.6, fire=.6),
    dict(x=-14, wr=-1.5, tip=0., lean=2, sq=1., g=(-30, -56), a=-2.2, lamp=.5, beard=2, heat=.3, bounce=0, head=(0, 0, 0), jaw=.1), dict(x=-4, wr=-.4, lean=0, g=(-30, -58), a=-1.92, lamp=-.25, beard=-1, heat=.15, brow=.4, fire=.55))
def attack(i):
    f = idle(0) if i == 0 else figure(**{**AT[i], 't': i / 10})
    if i in (2, 3): q = f.tipp; sparks(f, [(q[0] + 5 * math.cos(k * 2.2 + i), q[1] + 5 * math.sin(k * 2.2 + i), 1.2) for k in range(3)], HOT)
    if i == 4: sweep(f, CX - 38, GROUND - 78, 56, 6.0, 4.4, 15, 1., HOT); dust(f, CX + 14, GROUND - 1, 7, 24, .8, 3)
    if i == 5: q = f.tipp; sweep(f, CX - 56, GROUND - 52, 56, 4.8, 3.3, 13, .85, HOT); f.glow(blast(q[0], GROUND - 6, 20, 1., 3, .8) * (~f.solid), HOT); sparks(f, [(q[0] + (10 + 5 * (k % 3)) * math.cos(-.3 - k * .42), GROUND - 4 + (14 + 6 * (k % 3)) * math.sin(-.3 - k * .42), 1.3) for k in range(7)], HOT); dust(f, q[0], GROUND - 1, 7, 26, 1., 2)
    if i == 6: q = f.tipp; f.glow(blast(q[0], GROUND - 3, 11, .8, 5, .7) * (~f.solid), HOT); dust(f, q[0], GROUND - 2, 7, 32, .7, 2)
    return f
CT = steps(BASE, None,
    dict(lean=5, h2=(16, -50), e2=(25, -44), head=(2, 1, .08), lamp=.1, eye=.7, brow=0.),
    dict(lean=9, h2=(33, -62), e2=(28, -52), head=(3, 0, .16), lamp=-.12, fire=.25, eye=.8, jaw=.2, beard=2),
    dict(lean=10, h2=(34, -61), fire=.05, lamp=.10, heat=.05, jaw=.5, brow=-.4),
    dict(lean=9, h2=(33, -63), fire=1., lamp=-.15, heat=.45, jaw=.7, eye=1.1, brow=-.6, beard=1),
    dict(lean=2, h2=(28, -56), e2=(27, -45), fire=1.4, lamp=.3, heat=.75, head=(1, -1, .06), jaw=.4, brow=.2, steam=.5),
    dict(lean=-3, sq=1.04, h2=(9, -38), e2=(23, -47), g=(-31, -64), a=-1.7, e=(-28, -50), fire=1.6, heat=1., head=(0, -2, -.02), jaw=1., brow=1., steam=1., bounce=1, lamp=-.3, hat=(0, -4, .06)),
    dict(sq=1.05, heat=1.12, bounce=2, fire=1.6, lamp=.25, hat=(0, -6, -.05), g=(-31, -66)), dict(sq=1.03, heat=1., bounce=1, hat=(0, -3, .05), lamp=-.2, fire=1.4),
    dict(sq=1., heat=.7, bounce=0, hat=(0, 0, 0), jaw=.4, g=(-30, -60), a=-1.8, lamp=.2, fire=1.1, steam=.8, head=(0, 0, 0)), dict(heat=.35, lean=0, jaw=.1, brow=.5, g=(-30, -58), a=-1.86, e=(-26, -46), fire=.8, lamp=-.1, steam=.4), None)
def cast(i):
    if i in (0, 11): return idle(0)
    f = figure(**{**CT[i], 't': i / 12}); q = f.lamp; k = {4: .55, 5: .75, 6: 1., 7: 1., 8: .85, 9: .5}.get(i, 0)
    if i == 3: sparks(f, [(q[0] - 6 + 4 * math.cos(k_ * 1.4), q[1] + 5 * math.sin(k_ * 1.4), 1.4) for k_ in range(5)], HOT)
    if k:                                                          # rays, not a ring: the light comes out between the bars
        an = np.arctan2(Y - q[1], X - q[0]); d = np.hypot(X - q[0], Y - q[1]); r0 = 14 + 3 * (i % 2); f.glow((np.abs(((an * 9 / tau + .5 * (i % 2)) % 1) - .5) * d * tau / 9 < 1.1) * (d > r0) * (d < r0 + 4 + 7 * k * (.6 + .4 * (np.floor(an * 9 / tau + .5 * (i % 2)) % 2))) * (.95 - .03 * (d - r0)) * (~f.solid), HOT)
        sparks(f, [(q[0] - 60 + 74 * ((j * .37 + i * .05) % 1), GROUND - 50 - 60 * ((j * .29 + i * .11) % 1), .8 + .5 * (j % 2)) for j in range(9)], HOT)
    return f
HT = steps(BASE,
    dict(x=10, wr=1.2, tip=.16, piv=17, lean=13, sq=.97, g=(-28, -72), a=-1.3, e=(-28, -58), e2=(24, -48), h2=(11, -38), lamp=-1., beard=-6, head=(2, 0, .16), hat=(2, -6, .18), jaw=1.1, eye=.2, brow=-1., bounce=6, heat=.9, fire=.9),
    dict(x=19, wr=2.2, tip=.24, lean=18, sq=.94, g=(-26, -78), a=-1.05, lamp=-1.25, beard=-8, head=(3, 1, .22), hat=(3, -10, .30), bounce=9, heat=1.1),
    dict(x=19, wr=2.2, tip=.06, lean=6, sq=.95, g=(-29, -62), a=-1.6, e=(-27, -49), lamp=.5, beard=3, head=(1, 1, .06), hat=(1, -3, .08), bounce=3, heat=1., jaw=.6, eye=.9, brow=.6, steam=.8),
    dict(x=12, wr=1.4, tip=-.03, piv=-14, lean=-3, sq=.97, g=(-30, -57), a=-1.95, e=(-26, -46), lamp=.7, beard=3, head=(0, 1, -.02), hat=(0, 0, 0), bounce=0, heat=.8, jaw=.3, brow=1.2, steam=1.),
    dict(x=5, wr=.6, tip=0., lean=-1, lamp=-.3, beard=-2, heat=.5, jaw=.1, steam=.7), dict(x=1, wr=.1, lean=0, lamp=.15, beard=1, heat=.25, brow=.7, sq=.99, a=-1.88, head=(0, 0, 0), steam=.3), None)
def hurt(i): return idle(0) if i == 6 else figure(**{**HT[i], 't': i / 7})
def pour(k, n=6):                                                  # what he kept for so long goes over the edge
    out = []
    for a in range(n): z = max(0., k * 1.25 - .07 * a); w = min(1., z / 1.1); out.append((-36 - (3 + 8.5 * a) * z ** .7, min(-3.4, -46 - 34 * z + 66 * z * z), (-1.6 - .4 * a) * (1 - w) + (-3.0 + .9 * (a % 3) + (.5 if a % 2 else 0)) * w, 10 + 3 * ((a * 5) % 4)))
    return tuple(out) if k > 0 else ()
DT = steps(BASE, dict(HT[0]), dict(HT[1]),
    dict(x=16, wr=1.8, tip=.02, lean=3, sq=1., g=(-30, -60), a=-1.75, e=(-27, -48), lamp=.4, beard=2, head=(0, 0, .02), hat=(0, -1, 0), bounce=2, heat=.7, jaw=.5, eye=1.1, brow=-.8, steam=1.),
    dict(x=12, wheel=(-8, -8.6, 1.4), tip=-.07, piv=17, lean=-3, a=-2.1, g=(-31, -56), e=(-27, -46), lamp=.5, jaw=.8, steam=.5, heat=.5),
    dict(x=10, wheel=(-26, -8.6, -.6), tip=-.24, y=0, lean=-7, a=-2.6, g=(-33, -50), lamp=.9, bounce=7, eye=1.2, jaw=1., heat=.35, beard=4, steam=0., hat=(-1, -5, -.08)),
    dict(x=8, wheel=(-46, -8.6, -3.), tip=-.30, lean=-16, sq=.93, a=-3.0, g=(-33, -44), e=(-30, -48), bounce=5, slump=6, eye=.8, lamp=.2, heat=.2, hat=(-6, -8, -.4), fire=.4),
    dict(x=8, wheel=(-62, -8.6, -4.8), tip=-.28, lean=-26, sq=.80, a=-3.25, g=(-32, -36), e=(-30, -44), bounce=0, slump=14, eye=.5, jaw=.5, head=(-1, 3, -.12), hat=(-16, -2, -1.1), lamp=-.2, heat=.1, fire=.25, beard=2),
    dict(wheel=(-72, -7., -5.6), tip=-.30, lean=-30, sq=.70, a=-3.05, g=(-32, -30), e=(-31, -42), h2=(-6, -40), slump=20, eye=.25, jaw=.3, head=(-1, 5, -.18), hat=(-26, 21, -2.), lamp=.1, fire=.12, heat=0.),
    dict(slump=22, eye=0., hat=(-27, 23, -2.1), fire=.03, lamp=0., wheel=(-76, -4., -6.)), dict(slump=22.6, wheel=(-77, -3., -6.1), hat=(-27, 23.6, -2.1), fire=0.), dict())
def death(i):
    k = min(1.25, max(0., (i - 3) / 4.)); f = figure(**{**DT[min(i, len(DT) - 1)], 't': i / 17, 'loose': pour(k)})
    if i in (4, 5): dust(f, CX - 6, GROUND - 1, 7, 26, .9, 3)
    if i in (8, 9, 10): q = f.lamp; f.smoke([(q[0] + 2 * math.sin(z + i), q[1] - 6 - 7 * z, 2.6 + .5 * z, 1.) for z in range(i - 6)], FLEECE)
    f.gone = {11: .10, 12: .27, 13: .47, 14: .68, 15: .90, 16: 9}.get(i, 0); return f
CLIPS = dict(idle=(idle, 24), attack=(attack, 10), cast=(cast, 12), hurt=(hurt, 7), death=(death, 17)); STRIKES = dict(attack=[5]); VOICE, LIGHT, BITS = 'tinkerer', HOT, ICE
