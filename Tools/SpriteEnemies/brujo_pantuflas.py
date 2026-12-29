"""Brujo en Pantuflas: asleep on his feet, hanging from his own staff as from the strap of a bus. The slippers keep watch."""
import kit; CANVAS = (312, 164, 184, 142); kit.canvas(*CANVAS)
from kit import *
GOWN = ramp('23284a', '5a6a9c', '9cb4d6', 'd4e4f0', 'fbfdf8'); STRIPE = ramp('16183a', '2c3c7c', '4a68b4', '7c9cd8'); SKIN = ramp('381c2a', '8c4a48', 'cc8468', 'f0b48c', 'ffdcb8'); BEARD = ramp('3a3258', '7a6e9c', 'b8aecc', 'e6deec', 'ffffff'); FLUFF = ramp('4a1236', 'a43468', 'e86c94', 'ffb0bc', 'ffe6e2'); WOOD = ramp('1a0f1c', '43282c', '7a4a34', 'b07a4a'); TEDDY = ramp('2c1614', '6a3a20', 'a8683a', 'd89c5c'); HEX = ramp('3a1468', '8c38d0', 'dc78ff', 'ffd8ff', 'ffffff')
PALETTE = GOWN + STRIPE + SKIN + BEARD + FLUFF + WOOD + TEDDY
#  sp: shoulders, hips and the middle of the hem; hd: head and its turn (minus: the chin falls); e1, gr: elbow of the arm that hangs from the staff, and how high it holds it; e2, h2: the other, with the bear; st, sa: foot of the staff and how it leans; cap: the bend and the tip of the nightcap; f1, f2: slippers and how much they gape; wake: 0 asleep, 1 with his eyes like plates; bub: the bubble at his nose; gem: the light of the staff
BASE = dict(sp=((8., -61.), (15., -38.), (6., -13.5)), hd=(-8., -69., -.24), e1=(-14., -72.), gr=80., e2=(23., -42.), h2=(27., -25.), st=(-38., 0.), sa=.06, cap=((8., -91.), (25., -84.), (32., -62.)), f1=(-8., 0., 0.), f2=(14., 0., 0.), wake=0., jaw=.25, brow=0., bub=.6, gem=.15, beard=0., t=0., back=1, bear=.1, ears=0., slip=1.)
def figure(**kw):
    p = dict(BASE); p.update(kw); f = Fig(); G = lambda q: (CX + q[0], min(GROUND + .4, GROUND + q[1])) + tuple(q[2:]); t = p['t']; w = lambda k, a=1.2: a * math.sin(tau * (t + k)); S = [G(q) for q in p['sp']]; anywhere = np.ones((H, W), bool)
    def off(k, z):                                                # a point of his front (z < 0) or of his back (z > 0), along the nightgown
        a, b = curve(S, max(0, k - .05)), curve(S, min(1, k + .05)); d = math.hypot(b[0] - a[0], b[1] - a[1]) or 1; n = ((b[1] - a[1]) / d, -(b[0] - a[0]) / d); q = curve(S, k); return (q[0] + n[0] * z, min(GROUND + .4, q[1] + n[1] * z))
    def striped(m, r, on):                                        # the same light, in two colours of cloth
        f.ink(m & on, STRIPE, relief(m, r) + .02)
    # staff: a root with a stone it grew around
    x0, y0 = G(p['st']); a = p['sa']; F = lambda k, z=0.: (x0 + math.sin(a) * k + math.cos(a) * z, y0 - math.cos(a) * k + math.sin(a) * z)
    grip = (F(p['gr'])[0] - CX, F(p['gr'])[1] - GROUND)
    def staff():
        f.limb([F(0), F(22, 1.6), F(46, -1.2), F(70, 1.2), F(88, -.6)], (1.8, 2.3, 2.4, 2.6, 3.), WOOD, .04, lambda q, d: .16 * np.sin(q * 60), n=70); f.limb([F(86, -1), F(91, -7), F(98, -8), F(102.6, -3)], (2.6, 2.3, 1.9, .9), WOOD, .06, n=30); f.limb([F(86, 1), F(91, 7), F(98, 8), F(102, 5)], (2.6, 2.2, 1.7, .9), WOOD, -.08, n=30)
        q = F(96, 0); g = p['gem']; f.form([(q[0], q[1] - 6), (q[0] + 4.4, q[1] - 1), (q[0], q[1] + 5.4), (q[0] - 4.4, q[1] - 1)], STRIPE, 3, .15, soft=False); f.glow(np.clip(1.15 * g + .5 - (np.abs(X - q[0] + .6) / 4.2 + np.abs(Y - q[1]) / 5.4) * .9, 0, 1) * (np.abs(X - q[0]) / 4.2 + np.abs(Y - q[1]) / 5.4 < .86), HEX); f.stroke([F(60, -2.4), F(61, 2.4)], WOOD[0], .5); f.stroke([F(40, -2.2), F(41.4, 2.2)], WOOD[0], .5)
    def slipper(q, lo, k):                                        # a rabbit, or something that ate one
        x, y = CX + q[0], GROUND + q[1]; o = q[2]; er = p['ears']; w_ = w(k, .5); f.form([(x + 3, y - 9), (x + 6 + 3 * er, y - 15 + 5 * er), (x + 10 + 5 * er, y - 19 + 8 * er), (x + 12 + 4 * er + w_, y - 16 + 7 * er), (x + 9, y - 8)], FLUFF, 2, lo - .06); f.form([(x + 10, y - 7), (x + 11, y + .4), (x - 2, y + .5), (x - 10, y + .4), (x - 13.8, y - 3.4), (x - 12, y - 9.4 - 2 * o), (x - 5, y - 12 - 2 * o), (x + 4, y - 10)], FLUFF, 5, lo + .04, .14, seed=int(k * 10)); f.form([(x - 2, y - 9), (x - 1 + 4 * er, y - 15 + 5 * er), (x + 2 + 6 * er + w_, y - 20 + 8 * er), (x + 5 + 5 * er + w_, y - 17 + 7 * er), (x + 3, y - 9)], FLUFF, 2, lo + .06)
        for d in (-9.8, -4.4):
            z = p['slip']; u, v = X - x - d, Y - y + 7.4 + 1.6 * o; f.flat(np.hypot(u, v) < 2.7, FLUFF[0]) if z > .15 else f.stroke([(x + d - 2, y - 7.6 - 1.6 * o), (x + d, y - 6.6 - 1.6 * o), (x + d + 2, y - 7.6 - 1.6 * o)], FLUFF[0], .6)
            if z > .15: f.glow(np.where(np.hypot(u + .4, v / z) < 1.7, .72, 0), HEX)
        f.stroke([(x - 12.6, y - 3.4 - .4 * o), (x - 8, y - 2.8 - .8 * o), (x - 2, y - 3.6)], FLUFF[0], .6 + .5 * o)
        for d in (-9.6, -6.6): f.slab([(x + d - .9, y - 3. - o * .8), (x + d + 1.1, y - 3. - o * .8), (x + d + .1, y + .1)], BEARD, .9, line=FLUFF[0])
    def leg(k, q, lo): a_, b_ = off(.93, k), G((q[0] + 3.4, q[1] - 9)); f.limb([a_, ((a_[0] + b_[0]) / 2 + 1, (a_[1] + b_[1]) / 2), b_], (3., 2.2, 2.), SKIN, lo, n=16)
    def arm(s0, E, Hh, lo, grip):                                 # wide sleeve that slides down a thin wrist
        a_, e, h = s0, G(E), G(Hh); L = math.hypot(h[0] - e[0], h[1] - e[1]) or 1; u = ((h[0] - e[0]) / L, (h[1] - e[1]) / L); f.limb([e, ((e[0] + h[0]) / 2, (e[1] + h[1]) / 2 + .6), h], (2.8, 2.3, 2.1), SKIN, lo + .02, n=20); L2 = math.hypot(e[0] - a_[0], e[1] - a_[1]) or 1; v = ((e[0] - a_[0]) / L2, (e[1] - a_[1]) / L2); n = (-v[1], v[0]); n = n if n[1] > 0 or (n[1] == 0 and n[0] > 0) else (-n[0], -n[1]); g = (e[0] + u[0] * L * .28, e[1] + u[1] * L * .28); dr = 5.5 + 4 * abs(u[0])
        m = f.form([(a_[0] - n[0] * 4.6 - v[0] * 2, a_[1] - n[1] * 4.6 - v[1] * 2), (e[0] - n[0] * 4, e[1] - n[1] * 4), (g[0] - n[0] * 3.6, g[1] - n[1] * 3.6), (g[0] + 1.6, g[1] + dr) + (1,), (e[0] + n[0] * 5 + 1, e[1] + n[1] * 5 + 1.6), (a_[0] + n[0] * 6, a_[1] + n[1] * 6)], GOWN, 5, lo + .04); k = (X - a_[0]) * v[0] + (Y - a_[1]) * v[1]; striped(m, 5, (np.abs((k + 2) % 7 - 3.5) < 1.5)); f.stroke([(g[0] - n[0] * 3.2, g[1] - n[1] * 3.2), (g[0] + 1.2, g[1] + dr - .6)], GOWN[4], .6)
        x, y = h
        if grip: q = math.atan2(*F(1)[::-1]) * 0 + a; c, s = math.cos(q), math.sin(q); f.form([(x + d * c - z * s, y + d * s + z * c) for d, z in ((-4.4, -4), (4, -4.6), (4.6, 4), (-4, 4.6))], SKIN, 3, lo + .1); [f.stroke([(x - 4.2 * c - z * s, y - 4.2 * s + z * c), (x + 1.4 * c - z * s, y + 1.4 * s + z * c)], SKIN[1], .5) for z in (-2, .3, 2.6)]
        else: f.orb(x, y, 3.6, 3.3, SKIN, lo + .08); f.stroke([(x - 2, y + .6), (x + 2, y + 1.4)], SKIN[1], .5)
    def bear():                                                   # it is called Belcebú and it is held by one paw
        h = G(p['h2']); r = p['bear']; c, s = math.cos(r), math.sin(r); B = lambda x, y: (h[0] + x * c - y * s, min(GROUND - .6, h[1] + x * s + y * c)); 
        for x, y in ((-3.4, 18), (4, 18.4)): q = B(x, y); f.orb(q[0], q[1], 2.7, 2.9, TEDDY, -.06)
        f.limb([B(0, 1), B(1.6, 5), B(2, 8)], (2., 2., 2.4), TEDDY, .0, n=14); q = B(6, 12); f.orb(q[0], q[1], 2.4, 2.4, TEDDY, -.08); q = B(.4, 12.6); f.orb(q[0], q[1], 5., 5.4, TEDDY, .02); q = B(.4, 13.6); f.orb(q[0], q[1], 3., 3., TEDDY, .22, line=TEDDY[1])
        z = B(-5, 7.4); 
        for x, y in ((-9, 4), (-3.4, 2.8)): q = B(x, y); f.orb(q[0], q[1], 2.1, 2.1, TEDDY, .0)
        f.orb(z[0], z[1], 5., 4.5, TEDDY, .06); q = B(-7, 8.8); f.orb(q[0], q[1], 2.2, 1.7, TEDDY, .3, line=TEDDY[1]); q = B(-7.4, 8); f.flat(np.hypot(X - q[0], Y - q[1]) < .8, TEDDY[0])
        q = B(-7.6, 6); f.flat(np.hypot(X - q[0], Y - q[1]) < .9, TEDDY[0]); q = B(-3.6, 6); f.stroke([(q[0] - 1.1, q[1] - 1.1), (q[0] + 1.1, q[1] + 1.1)], TEDDY[0], .5); f.stroke([(q[0] + 1.1, q[1] - 1.1), (q[0] - 1.1, q[1] + 1.1)], TEDDY[0], .5)
    if p['back']: staff(); arm(off(.04, -2), p['e1'], grip, -.10, True)
    leg(5, p['f2'], -.14); slipper(p['f2'], -.12, .3); leg(-6, p['f1'], .0)
    # nightgown: one long sack of stripes
    m = f.form([off(0, -2), off(.06, -7.6), off(.34, -8.6), off(.62, -10), off(.86, -14), off(1., -17) + (1,), off(1.02, -9), off(.99, 0), off(1.03, 9), off(1., 18) + (1,), off(.84, 14.6), off(.60, 11), off(.34, 10), off(.08, 8.6), off(-.02, 3)], GOWN, 9, .05)
    on = np.zeros((H, W), bool)
    for z in (-.78, -.36, .06, .48, .86): on |= tube([off(k, z * wd) for k, wd in ((0, 6.4), (.2, 8), (.45, 9.4), (.7, 11.6), (.88, 15), (1.04, 17.4))], (1., 1.2, 1.3, 1.6, 1.9), 40)[0]
    striped(m, 9, on)
    for a_, b_, c_ in ((-3, -5, -8), (3.6, 5, 5)): f.stroke([off(.45, a_), off(.7, b_), off(1., c_)], GOWN[1], .8)
    f.stroke([off(1.0, z) for z in (-16, -8, 0, 8, 17)], GOWN[1], .6); q = off(.70, 3); f.slab([(q[0] - 4, q[1] - 4), (q[0] + 4, q[1] - 3.4), (q[0] + 3.6, q[1] + 4), (q[0] - 4.2, q[1] + 3.4)], FLUFF, .55, .1, line=FLUFF[1])       # somebody mended it
    slipper(p['f1'], .04, .0)
    if not p['back']: staff(); arm(off(.04, -2), p['e1'], grip, .02, True)
    bear(); arm(off(.10, 3), p['e2'], p['h2'], .05, False)
    # head
    hx_, hy_, r = p['hd']; hx_, hy_ = CX + hx_, min(GROUND - 9, GROUND + hy_); c, s = math.cos(r), math.sin(r); K = lambda *L: [(hx_ + 1.12 * (q[0] * c - q[1] * s), min(GROUND + .3, hy_ + 1.12 * (q[0] * s + q[1] * c))) + tuple(q[2:]) for q in L]; j = p['jaw'] * 8; wk = p['wake']; C = [G(q) for q in p['cap']]
    f.limb([off(.02, 1), K((4, 6))[0]], (4.4, 4.), SKIN, -.18, n=10); f.form(K((8, -3), (11, -1), (13, 5), (9 + p['beard'] * 3, 12), (4, 9)), BEARD, 3, -.06)
    h = f.form(K((-9.4, -5), (-5, -10), (4, -10.6), (10, -5), (10.4, 3), (6, 8), (-1, 9.4), (-8, 7), (-10.4, 1)), SKIN, 7, .06); f.form(K((6.4, -2), (10, -4), (11.6, -.6), (9.4, 3), (6.8, 2.4)), SKIN, 2, .06); f.stroke(K((8, -1.6), (9.8, -.8), (8.4, 1.4)), SKIN[1], .55)
    ch = K((-4, 8 + j))[0]; bd = p['beard']; ln = 25; T = lambda x, y: (ch[0] + x + bd * y * .5 + w(.1 + y * .008, y * .04), min(GROUND + .2, ch[1] + y))
    f.form([K((8, 2))[0], K((9, 8 + j * .4))[0], T(9, 9), T(7, 18), T(4, ln - 2), T(-1 - 3 * bd, ln + 4) + (1,), T(-1, ln - 4), T(-5, 15), T(-6, 6), K((-9.4, 6 + j * .8))[0], K((-6, 5 + j * .7))[0], K((-1, 5.4 + j * .75))[0], K((4, 3))[0]], BEARD, 6, .04)
    for x, x1, k in ((-2.4, -2, 1), (1.6, 1.4, 1), (5, 3.4, 2)): f.stroke([T(x, 2), T(x1 + 1, 11), T(x1 - 1, 20)], BEARD[k], .7)
    if j > 1.6: f.flat(ring(K((-8, 5), (-3, 3.4), (3, 4), (3.4, 6 + j * .6), (-1, 7 + j * .95), (-6.6, 6.4 + j * .8))), SKIN[0]); q = K((-2, 6 + j * .72))[0]; f.orb(q[0], q[1], 3.2, 1.2 + j * .12, FLUFF, .0, line=SKIN[0]); q = K((-3.4, 4.6))[0]; f.slab([(q[0] - 1.2, q[1] - .4), (q[0] + 1.4, q[1] - .4), (q[0] + 1.2, q[1] + 2.4), (q[0] - 1, q[1] + 2.4)], BEARD, .9, line=SKIN[0])
    f.form(K((-9.4, 2.4), (-13, 6), (-12, 9 + j * .3), (-7, 6.6), (-2, 5.4), (3.6, 7), (7, 9 + j * .2), (6.6, 4.6), (1.6, 1.6)), BEARD, 3, .1)
    f.form(K((-6.6, -3), (-11.6, -1), (-17, 3), (-17.4, 6), (-13.4, 6.6), (-8, 4.6), (-4.4, 2.6)), SKIN, 3, .12); q = K((-15.6, 4.4))[0]; f.flat((np.hypot((X - q[0]) / 2.4, (Y - q[1]) / 1.9) < 1) & CHECK & f.solid, FLUFF[1])
    for e, wd in ((-7.6, 2.4), (1.6, 3.)):
        q = K((e, -2.4))[0]; f.flat((np.hypot((X - q[0]) / (wd + 1), (Y - q[1] - .8) / 3.4) < 1) & h, SKIN[1])
        if wk > .1: f.flat((np.hypot((X - q[0]) / (wd + .7), (Y - q[1]) / 3.5) < 1) & h, SKIN[0]); f.eye(q[0], q[1], wd, 2.9, HEX, wk, (.5 if e < 0 else -.45) * p['brow'], SKIN[0], look=(-1, .3), cut=h); f.flat((np.abs(X - q[0] + 1) < .7) & (np.abs(Y - q[1] - .3) < .9) & h, SKIN[0]) if wk > .5 else None
        else: f.stroke(K((e - wd, -2.4), (e, -.8), (e + wd, -2.4)), SKIN[0], .8); f.stroke(K((e - wd * .6, 1.4), (e + wd * .7, 1.2)), SKIN[1], .5)
        b = p['brow'] * (1 if e < 0 else -1); f.form(K((e - wd - 1.4, -5.6 - 1.4 * b - 2 * wk), (e, -7.6 - 2 * wk), (e + wd + 1.4, -5.6 + 1.4 * b - 2 * wk), (e + wd, -4 + 1.4 * b - 2 * wk), (e, -5 - 2 * wk), (e - wd, -4 - 1.4 * b - 2 * wk)), BEARD, 2, .1)
    # nightcap
    k0 = K((2, -13))[0]; m, q_, d_ = f.limb([k0, C[0], C[1], C[2]], (8.8, 7.2, 4.4, 1.6), GOWN, .04, n=60); striped(m, 6, (q_ * 8.4 % 1) < .42); f.form(K((-10.4, -8.6), (-9.4, -13), (0, -15.4), (10, -13), (12.6, -7), (10.6, -4), (6.4, -8), (0, -10), (-6, -9)), GOWN, 3, .10)
    for x in (-7, -3, 1, 5, 9): f.stroke(K((x, -14.6 + abs(x) * .16), (x + .4, -9.6 + abs(x) * .16)), GOWN[1], .5)
    f.orb(C[2][0], C[2][1] + 2, 4.8, 4.6, FLUFF, .06, tex=.3, seed=4)
    if p['bub'] > .06: z = 1.4 + 5.2 * p['bub']; q = K((-16.6, 7))[0]; x, y = q[0] - z * .5, min(GROUND - z, q[1] + z * .7); m = np.hypot(X - x, Y - y) < z; f.part(m, GOWN, .34 + .5 * (np.hypot(X - x, Y - y) / z) ** 3, line=STRIPE[1]); f.flat((np.hypot(X - x + z * .4, Y - y + z * .4) < max(.8, z * .24)), GOWN[4])
    f.p = p; f.F = F; return f
def zed(f, x, y, k, h=1.):                                         # what a sleeping man says
    x, y = round(x), round(y); u, v = X - .5 - x, Y - .5 - y; m = (np.abs(u) <= k) & ((np.abs(v - k) < .5) | (np.abs(v + k) < .5) | ((np.abs(u + v) < .6) & (np.abs(v) <= k))); f.glow(np.where(m, h, 0) * (~f.solid), HEX)
def bolts(f, a, b, k, seed):                                       # bad temper, straight from the pillow
    for n in range(3): f.glow(bolt(a, (b[0] + 4 * n, b[1] + (n - 1) * 9), seed * 7 + n, 7. - n, (2.1, 1.2, 1.)[n] * k, 2) * (1 if n == 0 else .8), HEX)
def idle(i):
    t, b, l, l2, l3 = sway(i); puff = .5 + .5 * math.sin(tau * (t - .02)); jerk = {17: 1., 18: .6, 19: .25}.get(i, 0.)          # his knees give way in his sleep, and the staff holds
    f = figure(t=t, sp=((8 + 1.2 * l + jerk, -61 - 1. * b + 3 * jerk), (15 + 1.8 * l + 2 * jerk, -38 - .5 * b + 3 * jerk), (6 + .8 * l2, -13.5 + 1.4 * jerk)), hd=(-8 + 1. * l2, -69 - .8 * b + 1. * l2 + 3 * jerk, -.24 - .07 * l2 - .10 * jerk), e1=(-14 + .6 * l, -72 - .6 * b + 2 * jerk), sa=.06 + .008 * l, e2=(23 + 1.6 * l2, -42 - .6 * b + 2 * jerk), h2=(27 + 2.6 * l3, -25 - .5 * b + 2 * jerk), bear=.1 + .14 * l3, cap=((8 + 1. * l, -91 - .8 * b + 2 * jerk), (25 + 1.6 * l2, -84 - .8 * l2 + 2 * jerk), (32 + 3.4 * l3, -62 - 1.2 * l3 + 3 * jerk)), bub=.12 + .8 * puff if not jerk else .1, jaw=.12 + .34 * (1 - puff), beard=.03 * l3, slip={9: .4, 10: .0, 11: .5}.get(i, 1.), ears=.25 * jerk + (.12 if i in (13, 14) else 0), gem=.12 + .10 * puff)
    for n in range(2):
        q = (t + n * .5) % 1; x = CX - 24 - 12 * q + 3 * math.sin(q * 6 + n); y = GROUND - 74 - 34 * q
        if .16 < q < .94: zed(f, x, y, 1 if q < .4 else 2, .95 - .55 * q)
    return f
AWAKE = dict(wake=1.1, bub=0., brow=1.2, slip=1.)
AT = steps(BASE, None, dict(bub=0., wake=.35, brow=.4, hd=(-7, -71, -.12), sp=((8, -63), (14, -39), (6, -13.5)), jaw=.1, gem=.4, ears=.2, t=.05), dict(AWAKE, sp=((6, -70), (10, -46), (6, -20)), hd=(-7, -81, .10), jaw=.5, f1=(-9, -5, .6), f2=(14, -5, .6), st=(-33, -7), sa=.10, gr=74, e1=(-14, -76), e2=(24, -56), h2=(34, -42), bear=-.7, cap=((3, -109), (15, -118), (28, -121)), gem=.8, ears=-.2, beard=-.05, t=.1), dict(sp=((16, -58), (16, -36), (8, -12)), hd=(6, -71, .16), jaw=.3, f1=(-7, 0, .2), f2=(15, 0, .2), st=(-29, -18), sa=.17, gr=62, e1=(-10, -66), e2=(34, -46), h2=(44, -34), bear=-.5, cap=((20, -95), (34, -98), (48, -90)), gem=1.2, brow=1.6, beard=.1, t=.15),
    dict(sp=((-6, -60), (6, -38), (8, -13)), hd=(-21, -72, -.06), jaw=1., st=(8, -36), sa=-.86, gr=48, e1=(-20, -60), e2=(14, -58), h2=(28, -66), bear=-2., cap=((0, -88), (18, -94), (36, -98)), f1=(-22, 0, .8), f2=(16, -1, .5), gem=1.5, ears=.6, beard=.35, t=.2), dict(sp=((-14, -55), (3, -36), (10, -12.6)), hd=(-31, -65, -.02), jaw=1.35, st=(0, -36), sa=-1.30, gr=52, e1=(-30, -51), e2=(8, -58), h2=(24, -70), bear=-2.4, cap=((-8, -80), (12, -88), (34, -90)), f1=(-28, 0, 1.2), f2=(19, 0, .4), gem=1.8, ears=1., beard=.5, wake=1.2, t=.25), dict(sp=((-12, -56), (3, -37), (10, -13)), hd=(-29, -66, 0.), jaw=.9, sa=-1.22, h2=(22, -64), bear=-1.6, cap=((-7, -82), (12, -86), (32, -80)), gem=1.2, ears=.5, beard=.2, t=.3),
    dict(sp=((0, -59), (9, -38), (8, -13.4)), hd=(-15, -70, -.04), jaw=.2, wake=.8, st=(-18, -14), sa=-.50, gr=60, e1=(-18, -62), e2=(18, -46), h2=(26, -34), bear=.4, cap=((2, -90), (20, -90), (32, -74)), f1=(-16, 0, .3), f2=(16, 0, .1), gem=.6, ears=.1, beard=-.1, brow=.9, t=.35), dict(sp=((5, -60), (13, -38), (7, -13.5)), hd=(-10, -69, -.12), wake=.35, brow=.5, st=(-34, 0), sa=-.06, gr=78, e1=(-15, -70), e2=(22, -42), h2=(28, -27), bear=-.1, cap=((6, -90), (24, -86), (33, -65)), f1=(-10, 0, 0), f2=(14, 0, 0), jaw=.1, gem=.3, ears=0., beard=0., t=.4), dict(sp=((7.4, -60.6), (14.6, -37.8), (6, -13.5)), hd=(-8, -68.6, -.22), wake=0., brow=0., st=(-38, 0), sa=.05, gr=80, e1=(-14, -72), e2=(23, -42), h2=(27, -25), bear=.12, cap=BASE['cap'], f1=BASE['f1'], bub=.35, gem=.15, t=.45))
def attack(i):
    f = idle(0) if i == 0 else figure(**AT[i]); g = f.F(96, 0)
    if i in (2, 3): sparks(f, [(g[0] + (13 - 2 * i) * math.cos(j * 1.05 + i), g[1] + (13 - 2 * i) * math.sin(j * 1.05 + i), 1.2 if j % 2 else .8) for j in range(6)], HEX)
    if i == 4: bolts(f, g, (g[0] - 30, g[1] + 14), .9, 3); f.glow(blast(g[0], g[1], 11, .9, 2), HEX)
    if i == 5: b = (CX - 146, GROUND - 32); bolts(f, g, b, 1.25, 5); f.glow(blast(b[0], b[1], 19, 1.05, 3), HEX); f.glow(blast(g[0], g[1], 9, .9, 4), HEX)
    if i == 6: b = (CX - 146, GROUND - 32); bolts(f, g, b, .6, 9); f.glow(blast(b[0], b[1], 18, .42, 6), HEX)
    return f
CT = steps(BASE, None, dict(bub=.05, hd=(-7, -70, -.16), jaw=.3, sp=((9, -62), (15, -39), (6, -13.5)), t=.06), dict(bub=0., hd=(-3, -73, .10), jaw=.6, sp=((10, -65), (15, -40), (6, -14)), e2=(29, -50), h2=(37, -37), bear=-.4, cap=((14, -94), (32, -88), (42, -70)), brow=-.8, ears=.2, t=.12), dict(hd=(3, -74, .34), jaw=1.1, sp=((13, -65), (16, -40), (7, -14)), e1=(-10, -72), e2=(35, -62), h2=(44, -58), bear=-.8, cap=((24, -92), (40, -84), (48, -64)), brow=-1.4, gem=.5, f2=(15, 0, .3), t=.18), dict(hd=(-1, -73, .16), jaw=1.8, sp=((11, -64), (15, -40), (7, -14)), e2=(35, -68), h2=(46, -76), bear=-2.4, f1=(-8, 0, .9), f2=(15, 0, .9), ears=.5, gem=.9, t=.24), dict(hd=(-4, -72, .06), jaw=2.1, e2=(34, -69), h2=(44, -80), t=.3), dict(hd=(-5, -72, .02), jaw=2.2, h2=(45, -79), t=.36), dict(hd=(-4, -72, .05), jaw=2., t=.42), dict(hd=(-4, -72, 0.), jaw=1.3, e2=(33, -60), h2=(42, -62), bear=-1.4, f1=(-8, 0, .3), f2=(14, 0, .3), ears=.2, gem=.5, t=.48),
    dict(hd=(-6, -70, -.12), jaw=.5, brow=-.4, sp=((9, -62), (15, -39), (6, -13.5)), e1=(-14, -72), e2=(28, -47), h2=(34, -31), bear=-.2, cap=((12, -92), (30, -86), (38, -66)), f1=BASE['f1'], f2=BASE['f2'], ears=0., t=.54), dict(hd=(-8, -69, -.24), jaw=.2, brow=0., bub=.3, sp=BASE['sp'], e2=(24, -42), h2=(28, -26), bear=.2, cap=((9, -91), (26, -84), (34, -63)), gem=.2, t=.6), None)
def cast(i):
    if i in (0, 11): return idle(0)
    f = figure(**CT[i])
    if 4 <= i <= 8:                                                # it travels, and it is catching
        x, y = CX - 14, GROUND - 60; d, an = np.hypot(X - x, (Y - y) * 1.15), np.arctan2(Y - y, x - X)
        for n in range(4):
            q = ((i - 4) * .22 + n / 4.) % 1; R = 14 + 78 * q; f.glow(np.where((np.abs(d - R) < 2.2 - 1.2 * q) & (np.abs(an) < .62 - .12 * q) & (((X + Y).astype(int) % 2 == 0) | (np.abs(d - R) < 1.2 - .6 * q)), .95 - .6 * q, 0) * (~f.solid), HEX)
        for n in range(3): q = ((i - 4) * .22 + n / 3. + .1) % 1; zed(f, x - 24 - 66 * q, y - 10 - 9 * math.sin(q * 7 + n * 2) - 6 * n, 2 if q < .6 else 3, .98 - .4 * q)
    return f
HT = steps(BASE, dict(AWAKE, brow=-1.2, wake=1.2, sp=((16, -62), (17, -38), (7, -13)), hd=(6, -73, .38), jaw=1.2, st=(-34, -4), sa=.16, gr=74, e1=(-8, -70), e2=(34, -56), h2=(46, -52), bear=-1.2, cap=((18, -102), (30, -114), (46, -116)), f1=(-12, -4, .8), f2=(16, 0, .5), ears=1., beard=.3, gem=.9, t=.05), dict(sp=((22, -60), (20, -37), (8, -13)), hd=(13, -71, .55), jaw=1.5, st=(-30, -7), sa=.24, e1=(-3, -68), e2=(41, -54), h2=(54, -56), bear=-1.6, cap=((26, -100), (42, -110), (60, -106)), f1=(-9, -8, 1.), beard=.5, t=.1), dict(sp=((16, -61), (18, -38), (8, -13.4)), hd=(3, -71, .10), jaw=.6, st=(-35, 0), sa=.14, gr=78, e1=(-9, -71), e2=(33, -46), h2=(43, -34), bear=-.6, cap=((18, -95), (36, -94), (50, -78)), f1=(-6, 0, .2), f2=(16, 0, .2), ears=.3, brow=.6, beard=-.1, gem=.5, t=.15), dict(sp=((11, -61), (16, -38), (7, -13.5)), hd=(-4, -70, -.06), wake=.8, brow=1.2, jaw=.1, st=(-37, 0), sa=.09, gr=80, e1=(-12, -72), e2=(27, -43), h2=(33, -27), bear=-.1, cap=((12, -92), (30, -87), (40, -66)), f1=(-8, 0, 0), f2=(14, 0, 0), ears=0., beard=0., gem=.3, t=.2), dict(sp=((9, -61), (15, -38), (6, -13.5)), hd=(-7, -69, -.16), wake=.4, brow=.6, e2=(24, -42), h2=(29, -25), cap=((9, -91), (27, -85), (35, -63)), t=.25), dict(hd=(-8, -69, -.23), wake=0., brow=.1, sp=BASE['sp'], sa=.06, st=BASE['st'], e1=BASE['e1'], h2=BASE['h2'], bear=.1, cap=BASE['cap'], bub=.3, gem=.15, jaw=.2, t=.3), None)
def hurt(i): return idle(0) if i == 6 else figure(**HT[i])
DT = steps(BASE, dict(HT[0]), dict(HT[1]), dict(HT[2], wake=1.2, brow=-1., jaw=.4, cap=((16, -96), (32, -98), (46, -86)), t=.15), dict(hd=(1, -73, .22), jaw=1.7, wake=0., brow=-1.2, e2=(33, -62), h2=(42, -68), bear=-2., sp=((13, -63), (16, -39), (7, -13.5)), f1=BASE['f1'], f2=BASE['f2'], cap=((20, -92), (38, -84), (46, -64)), ears=.3, gem=.4, t=.2), dict(hd=(-5, -66, -.14), jaw=.3, brow=0., sp=((10, -58), (17, -35), (8, -12)), e1=(-12, -68), gr=74, e2=(27, -40), h2=(32, -26), bear=0., cap=((11, -88), (28, -81), (36, -59)), slip=.6, gem=.2, t=.25), dict(hd=(-8, -52, -.26), sp=((8, -44), (20, -26), (14, -9)), e1=(-15, -54), gr=58, sa=.14, st=(-38, 0), e2=(25, -28), h2=(28, -17), bear=.9, f1=(-6, 0, 0), f2=(24, 0, 0), cap=((8, -73), (25, -66), (34, -45)), slip=.4, t=.3), dict(hd=(-15, -36, -.30), sp=((2, -29), (19, -17), (24, -8)), e1=(-16, -36), gr=42, sa=.44, st=(-42, 0), e2=(10, -20), h2=(0, -11), bear=1.3, f1=(14, 0, 0), f2=(33, 0, 0), cap=((2, -53), (18, -46), (27, -25)), ears=.6, slip=.2, gem=.1, t=.35), dict(hd=(-25, -17, -.10), sp=((-8, -14), (11, -11), (30, -8.6)), e1=(-16, -18), gr=36, sa=1.28, st=(-52, -5), e2=(2, -12), h2=(-10, -9), bear=1.5, f1=(38, 0, 0), f2=(49, 0, 0), cap=((-10, -31), (6, -26), (17, -9)), ears=.9, slip=0., gem=0., jaw=.15, bub=.2, t=.4), dict(hd=(-26, -15, -.04), sp=((-9, -11), (11, -10), (30, -8)), sa=1.50, st=(-54, -3), bub=.6, cap=((-11, -29), (6, -23), (17, -6)), t=.45), dict(bub=.9, t=.5), dict(bub=.3, t=.55), dict(bub=0., t=.6))
def death(i):
    f = figure(**DT[min(i, len(DT) - 1)])
    if i == 7: dust(f, CX + 8, GROUND - 1, 9, 44, .8, 3)
    if i >= 8:
        for n in range(3): q = (i - 8) * .13 + n * .28; zed(f, CX - 34 - 5 * math.sin(q * 6), GROUND - 34 - 46 * q, 1 + min(2, int(q * 3)), max(.2, 1 - .75 * q)) if q < 1.05 and i < 15 else None
    f.gone = {11: .10, 12: .27, 13: .47, 14: .68, 15: .90, 16: 9}.get(i, 0); return f
CLIPS = dict(idle=(idle, 24), attack=(attack, 10), cast=(cast, 12), hurt=(hurt, 7), death=(death, 17)); STRIKES = dict(attack=[5]); VOICE, LIGHT, BITS = 'hag', HEX, GOWN
