"""Buzo de Bronce: the suit goes on going down by itself. Whoever was inside ran out of air; the helmet has not been told."""
import kit; CANVAS = (264, 140, 152, 122); kit.canvas(*CANVAS)
from kit import *
BRONZE = ramp('2a0f1a', '6c2c1e', 'ac5c28', 'dc9640', 'ffd078', 'fff4cc'); GREEN = ramp('10302e', '23665a', '4aa68c', 'a4e2be'); CANVAS_ = ramp('2a2032', '66544e', 'a0896a', 'd0ba8c', 'f2e4ba'); LEAD = ramp('12141e', '30384a', '586478', '8c9ab0', 'ccd6e0'); HOSE = ramp('2a0c1c', '6e1e2e', 'b4443c', 'ec8a60'); DEEP = ramp('070a18', '0d1c32', '15405a', '2a7486'); LAMP = ramp('1e4426', '5c9c34', 'b8ec5c', 'f0ffb4', 'ffffff')
PALETTE = BRONZE + GREEN + CANVAS_ + LEAD + HOSE + DEEP
#  helm: where the helmet goes and its turn; hatch: 0 open, 1 shut; air: how full the suit is; n1, n2: elbow and fist of the near arm, m1, m2: of the far one; f1, f2: near and far boot; hose: how its loop drags; slosh: the water inside
BASE = dict(x=0., y=0., lean=0., sq=1., wide=1., helm=(0., 0., 0.), hatch=0., wheel=0., air=1., n1=(27., -27.), n2=(26., -13.), fist=1., m1=(-26., -27.), m2=(-35., -20.), f1=(11., 0.), f2=(-11., 0.), hose=(0., 0.), slosh=0., level=.35, eyes=1., look=0., frown=0., crack=0., hang=0., tw=0., spill=0., dome=0., bub=(), t=0.)
def figure(**kw):
    p = dict(BASE); p.update(kw); f = Fig(); at = bend(p['x'], p['y'] + 7, p['lean'], p['sq'], p['wide'], 60.); P = lambda *L: [at(q) for q in L]; G = lambda x, y: (CX + x, min(GROUND + .5, GROUND + y)); a_ = p['air']
    # the helmet's own frame: it is one hard thing, it never bends
    o = at((-3 + p['helm'][0], -57 + p['helm'][1])); r = p['helm'][2] + .012 * p['lean']; c, s = math.cos(r), math.sin(r); o = (o[0], min(o[1], GROUND - 24.6)); H_ = lambda *L: [(o[0] + q[0] * c - q[1] * s, o[1] + q[0] * s + q[1] * c) + tuple(q[2:]) for q in L]
    # hose: out of the nape, a great loop, and the cut end that still breathes
    hx1, hy1 = p['hose']; q0 = H_((20, -10))[0]; hs = [q0, (q0[0] + 14 + hx1 * .4, q0[1] - 5), (q0[0] + 24 + hx1, q0[1] + 13 + hy1 * .4), (max(q0[0] + 20, CX + 42 + hx1), GROUND - 17 + hy1), G(43 + hx1 * .6, -4.5), G(53 + hx1 * .8, -5 + hy1 * .6), G(59 + hx1, -10 + hy1)]
    f.limb(hs, (3.7, 3.7, 3.7, 3.7, 3.7, 3.7, 3.7), HOSE, .02, lambda q, d: .20 * (np.sin(q * 150) > .1) - .10, n=110); e, e0 = hs[-1], curve(hs, .97); a = math.atan2(e[1] - e0[1], e[0] - e0[0]); f.form([(e[0] + math.cos(a + u) * v, e[1] + math.sin(a + u) * v) for u, v in ((-1.4, 5), (-.5, 5.6), (.5, 5.6), (1.4, 5), (2.4, 5), (-2.4, 5))], BRONZE, 2, .1); q = (e[0] + math.cos(a) * 3.4, e[1] + math.sin(a) * 3.4); f.flat(np.hypot((X - q[0]) / 2., (Y - q[1]) / 2.8) < 1, HOSE[0])
    def boot(q, lo):                                              # twenty kilos each
        x, y = G(*q); f.form([(x - 7, y - 11), (x + 8, y - 11), (x + 9.4, y - 5), (x + 9.4, y, 1), (x - 14, y, 1), (x - 15.4, y - 4.6), (x - 11, y - 8.6)], LEAD, 5, lo); f.form([(x - 9, y - 9.4), (x - 14.6, y - 6.4), (x - 15.4, y - 2.6), (x - 9, y - 2.6)], BRONZE, 3, lo + .08); f.slab([(x - 16, y - 2.6), (x + 10, y - 2.6), (x + 10, y + .5), (x - 16, y + .5)], LEAD, .22 + lo); f.slab([(x - 6.6, y - 9), (x + 8, y - 9), (x + 8.4, y - 6.4), (x - 7, y - 6.4)], HOSE, .5 + lo); f.slab([(x - 1, y - 9.4), (x + 2.4, y - 9.4), (x + 2.4, y - 6), (x - 1, y - 6)], BRONZE, .8 + lo)
    def leg(u, q, lo):
        h, k = at((u, -20)), G(*q); w = 7.4 + 2.2 * a_; f.form([(h[0] - w, h[1] - 6), (h[0] + w, h[1] - 6), (max(h[0], k[0]) * .5 + h[0] * .5 + w + 1.4, (h[1] + k[1]) / 2 - 4), (k[0] + 8, k[1] - 10), (k[0] - 7.4, k[1] - 10), (min(h[0], k[0]) * .5 + h[0] * .5 - w - 1, (h[1] + k[1]) / 2 - 4)], CANVAS_, 7, lo, .1); y = min(h[1] + 6, k[1] - 13)
        f.stroke([(h[0] - w + 2, y), (h[0] - 1, y + 2.4), (h[0] + w - 1, y + .6)], CANVAS_[1], .8); boot(q, lo)
    def arm(A, B, sh, lo, size):                                 # canvas full of water, that ends in a fist of lead
        a, e, w = at(sh), at(A), at(B); u = math.atan2(w[1] - e[1], w[0] - e[0]); ux, uy = math.cos(u), math.sin(u); k = .78 + .22 * a_
        f.limb([a, ((a[0] + e[0]) / 2 + (e[1] - a[1]) * .08, (a[1] + e[1]) / 2 - (e[0] - a[0]) * .08), e, (w[0] - ux * 7 * size, w[1] - uy * 7 * size)], (8.6 * k, 8.8 * k, 8.2 * k, 6.6), CANVAS_, lo, lambda q, d: .10 * np.sin(q * 34 + d * 1.2) * (d < .9), n=44)
        v = lambda *L: [(w[0] + (i * ux - j * uy) * size, w[1] + (i * uy + j * ux) * size) + tuple(z) for i, j, *z in L]
        f.form(v((-11, -7), (-5, -7.6), (-5, 7.6), (-11, 7)), BRONZE, 4, lo + .06); q = p['fist']; f.form(v((-6, -7), (0, -9.4), (7 + q, -9), (10.4 + q, -5), (11 + q, 1), (10 + q, 6.4), (5, 9), (-2, 8.4), (-6, 7)), LEAD, 7, lo + .08)
        for j in (-4.4, -.2, 4): f.stroke(v((4, j), (11 + q, j + .4)), LEAD[0], .7)
        f.form(v((-4, -4), (2, -8.8), (7, -7.6), (6, -3.6), (1, -1)), LEAD, 3, lo + .16); f.stroke(v((-3, 5), (1, 6)), LEAD[1], .7)
        for j in (-5, 0, 5): z = v((-8, j))[0]; f.flat(np.hypot(X - z[0], Y - z[1]) < .9, BRONZE[5 if lo > 0 else 3])
    arm(p['m1'], p['m2'], (-15, -36), -.14, .92); leg(-8, p['f2'], -.12); leg(9, p['f1'], .04)
    # suit: a sack with folds, short, that swells and sinks
    k = 16 + 5 * a_; f.form(P((-14, -42), (-k - 2, -32), (-k - 1, -20), (-14, -13), (0, -11.4), (15, -12.6), (k + 1, -19), (k + 2, -32), (15, -42)), CANVAS_, 11, .03, .12, 4)
    for L in (((-15, -33), (-10, -30), (-12, -26)), ((14, -34), (9, -31), (12, -26)), ((-3, -31), (0, -28), (-2, -25)), ((-13, -16), (-5, -14.6), (3, -16)), ((17, -28), (19, -24), (17, -20))): f.stroke(P(*L), CANVAS_[1], .8)
    f.form(P((-21, -24), (-10, -20.4), (2, -19.4), (14, -20.6), (22, -24.4), (22, -20), (14, -15.6), (2, -14.4), (-10, -15.4), (-21, -19.4)), HOSE, 3, .0)
    for x, y in ((-16, -20.4), (-7.4, -17.6), (13, -17.8), (19.6, -20)): f.slab(P((x - 3, y - 4), (x + 3, y - 3.6), (x + 3, y + 5), (x - 3, y + 4.6)), LEAD, .62, .3, .2); q = at((x, y - 1.6)); f.flat(np.hypot(X - q[0], Y - q[1]) < .9, LEAD[4])
    f.slab(P((-1, -22), (6.6, -22), (6.6, -13), (-1, -13)), BRONZE, .72, .3, .3); f.flat(poly(P((1.2, -19.6), (4.4, -19.6), (4.4, -15.6), (1.2, -15.6))), HOSE[0])
    # breastplate
    f.form(P((-19, -41), (-24, -35), (-22, -29.6), (-12, -27), (1, -26), (13, -27), (22, -30), (24, -36), (18, -42)), BRONZE, 6, -.02, .14, 6); f.stroke(P((-21, -32.6), (-11, -30), (1, -29.2), (13, -30.2), (21, -33)), BRONZE[1], .7)
    for x, y in ((-19, -34.6), (-11, -32.4), (-2, -31.6), (8, -32), (17, -34)): q = at((x, y)); f.orb(q[0], q[1], 1.6, 1.6, BRONZE, .2)
    for x, y, w in ((-15, -29.4, 5), (15, -30, 4)): q = at((x, y)); f.flat((np.hypot((X - q[0]) / w, (Y - q[1]) / 1.8) < 1) & (noise(X * .5, Y * .5, 3) > .42) & f.solid, GREEN[2])
    # helmet: collar, sphere, rivets, rust that is green
    f.form(H_((-19, 14), (-20, 20), (-9, 24.4), (6, 24), (18, 19), (18, 13), (4, 18)), BRONZE, 4, -.10)
    for u in (-14, -5, 5, 13): q = H_((u, 20.6 - .012 * u * u))[0]; f.orb(q[0], q[1], 1.5, 1.4, BRONZE, .16)
    R = 23.5; m, v, nx, ny = ball(o[0], o[1], R, R * .97, r); U = (X - o[0]) * c + (Y - o[1]) * s; V = -(X - o[0]) * s + (Y - o[1]) * c; g = noise(U * .16 + 25, V * .16 + 10, 12); f.part(m, BRONZE, v * 1.02 - .04 + .14 * (noise(U * .34 + 20, V * .34 + 20, 9) - .5))
    pa = m & (g + .010 * (V + .5 * U) > .70); f.ink(pa, GREEN, v * .95 - .02)
    f.flat(m & (np.abs(np.hypot(U * 1.55 - 6, V) - 21.5) < .7) & (U > 4), BRONZE[1])
    for a in np.linspace(-1.25, 1.25, 8): q = H_((3.9 + 13.9 * math.cos(a) + 1.8, 21.5 * math.sin(a)))[0]; f.flat((np.hypot(X - q[0], Y - q[1]) < 1.1) & m, BRONZE[4]); f.flat((np.hypot(X - q[0] - .6, Y - q[1] - .8) < .7) & m, BRONZE[0])
    # valve on top, small window on the side
    f.form(H_((-3, -21), (-4, -26), (4.4, -26), (4, -21)), BRONZE, 3, -.04); f.form(H_((-8, -28), (-7, -31), (7, -31), (8.4, -28), (7, -25.6), (-7, -25.6)), HOSE, 2, .1); q = H_((0, -28.2))[0]; f.orb(q[0], q[1], 2., 1.8, BRONZE, .2)
    q = H_((12.6, -5))[0]; f.orb(q[0], q[1], 6.6, 8.2, BRONZE, .08, r); f.orb(q[0] - .4, q[1], 4.2, 5.6, DEEP, -.05, r); f.stroke(H_((9.8, -5), (15.6, -5)), BRONZE[3], .8); f.stroke(H_((12.4, -10), (12.4, 0)), BRONZE[3], .8)
    # the big window: water to the middle, and two lamps that nobody lit
    q = H_((-8, 0))[0]; rx, ry = 14.2, 15.4; f.orb(q[0], q[1], rx, ry, BRONZE, .10, r); e2 = ((U + 8) / (rx - 3.6)) ** 2 + (V / (ry - 3.6)) ** 2; glass = e2 < 1; f.flat(((U + 8) / (rx - 2.4)) ** 2 + (V / (ry - 2.4)) ** 2 < 1, BRONZE[0]); lv = p['level'] * 11 + p['slosh'] * (X - q[0]) * .10 + .8 * np.sin(X * .7 + p['t'] * tau * 2)
    f.ink(glass, DEEP, .10 + .25 * (e2 < .5)); w = glass & (Y - q[1] > lv); f.ink(w, DEEP, .62 + .2 * noise(X * .3, Y * .3 + p['t'] * 4, 6)); f.flat(glass & (np.abs(Y - q[1] - lv) < .7), DEEP[3])
    if p['hatch'] < .9:
        for j, (u, w_, sl) in enumerate(((-12.8 + p['look'], 3.4, .5), (-4 + p['look'], 3.8, -.5))): z = H_((u, -1.6))[0]; f.eye(z[0], z[1], w_, 3.7, LAMP, p['eyes'], sl * (.2 + p['frown']) + r * .6, DEEP[0], look=(-.8, .2), cut=glass, k=1.05)
        f.flat(glass & (np.abs(U + 8 + V * .6 - 9.2) < .9) & (V < 2) & (V > -8), DEEP[3]); f.flat(glass & (np.abs(U + 8 + V * .6 + 4.6) < .55) & (V < -4.6), BRONZE[5])
        if p['crack'] > 0:
            for L in (((-3, -8), (-7, -2), (-14, 1)), ((-7, -2), (-6, 5), (-9, 9)), ((-7, -2), (-1, 1), (1, 4))): f.stroke(H_(*L), LAMP[4] if p['crack'] < 1 else BRONZE[5], .6, glass)
    for a in np.arange(8) * tau / 8 + .3: z = H_((-8 + (rx - 1.8) * math.cos(a), (ry - 1.8) * math.sin(a)))[0]; f.flat(np.hypot(X - z[0], Y - z[1]) < 1.05, BRONZE[5]); f.flat(np.hypot(X - z[0] - .8, Y - z[1] - .8) < .6, BRONZE[1])
    # the hatch, on its hinge
    h = p['hatch']; hw = 2.6 + 11.2 * h; hu = -22.6 - 6.4 * math.sin(h * math.pi / 2 + .25) * (1 - h) - 0 + 14.6 * h; q = H_((hu, .4 + p['hang'] * 5))[0]; f.slab(H_((-24, -3), (-20, -3), (-20, 3), (-24, 3)), BRONZE, .3); f.orb(q[0], q[1], hw, 14., BRONZE, .04, r + p['hang'] * .5, .18, 5)
    if h < .5: f.flat((((X - q[0] - 1) * c + (Y - q[1]) * s) / (hw * .5)) ** 2 + ((Y - q[1]) / 11.) ** 2 < 1, BRONZE[1])
    else:
        z = np.hypot((X - q[0]) / hw * 14, Y - q[1]); f.flat(np.abs(z - 10.8) < .6, BRONZE[1]); wa = p['wheel']; f.flat((np.abs(z - 6.4) < 1.3), LEAD[3]); f.flat((np.abs(z - 7.6) < .5), LEAD[0])
        for a in (wa, wa + tau / 3, wa + 2 * tau / 3): f.stroke([q, (q[0] + 6.4 * math.cos(a) * hw / 14, q[1] + 6.4 * math.sin(a))], LEAD[3], 1.)
        f.orb(q[0], q[1], 2.2, 2.2, LEAD, .3)
        for a in np.arange(6) * tau / 6: f.flat(np.hypot((X - q[0]) * 14 / hw - 12.2 * math.cos(a), Y - q[1] - 12.2 * math.sin(a)) < 1.1, BRONZE[5])
    arm(p['n1'], p['n2'], (17 - p['tw'], -36), .08, 1.06)
    if h > .6: z = H_((12.6, -5))[0]; f.eye(z[0] - .4, z[1], 3., 3.6, LAMP, p['eyes'], 0, DEEP[0], look=(-.6, 0), k=1.05)
    if p['spill'] > 0:                                             # the sea that was inside, all at once
        z = H_((-10, 3))[0]; n = p['spill']; L = [z, (z[0] - 13 * n, z[1] - 2 * n), (z[0] - 24 * n, z[1] + (GROUND - z[1]) * .45), (z[0] - 30 * n, GROUND - 1)]; f.limb(L, (4.4 * n, 4.8 * n, 4. * n, 5.4 * n), DEEP, .34, lambda q, d: .34 * (noise(q * 22 - p['t'] * 30, d * 4, 7) - .4), n=50); [f.stroke([(x + k * n, y + abs(k) * .4) for x, y in L], GREEN[3], .6) for k in (-2.4, 1)]; d = ((X - L[3][0]) / (24 * n)) ** 2 + ((Y - GROUND + .5) / 3.) ** 2; m = (d < 1) & ~f.solid; f.ink(m, DEEP, .45 + .5 * noise(X * .2, Y, 3))
    hot = np.zeros((H, W))
    for x, y, z in p['bub']: d = np.hypot(X - CX - x, Y - GROUND - y); hot = np.maximum(hot, np.where(d < z, np.where(d > z - 1.1, .5, 0) + .9 * (np.hypot(X - CX - x + z * .4, Y - GROUND - y + z * .4) < .8), 0))
    f.glow(hot, LAMP)
    if p['dome'] > 0:                                              # a bubble of nothing: it closes over him from the floor up
        z = at((3, -30)); q = p['dome']; r_ = 46 + 8 * q; d = np.hypot((X - z[0]) / 1.04, Y - z[1]); an = np.arctan2(Y - z[1], X - z[0]); lit = .5 + .5 * np.cos(an + 2.3); g = np.where(np.abs(d - r_) < 1.1, .30 + .60 * lit, 0); g = np.maximum(g, np.where((np.abs(d - r_ + 5.) < 1.3) & (np.abs(an + 2.25) < .42), 1., 0)); g = np.maximum(g, np.where((np.abs(d - r_ + 5.) < 1.) & (np.abs(an + 1.62) < .08), .9, 0)); g = np.maximum(g, np.where((np.abs(d - r_ + 4.6) < .8) & (np.abs(an - .5) < .4), .5, 0)); g = np.maximum(g, np.where((d < r_) & (d > r_ - 4) & CHECK, .24 * (lit > .45), 0)); f.glow(np.where((~f.solid) & (Y < GROUND), g * min(1, .35 + q), 0), LAMP)
    f.p = p; return f
def rise(t, x0, y0, n=4, h=70, w=4, k0=0.):                          # what is left of his air
    return tuple((x0 + w * math.sin(((t + j / n) % 1) * 9 + j * 2), y0 - h * ((t + j / n) % 1), (1.5 + 2.1 * ((t + j / n) % 1)) * (1 if (t + j / n) % 1 < .86 else 0) + k0) for j in range(n))
def idle(i):
    t, b, l, l2, l3 = sway(i); knock = {9: .5, 10: 1., 11: .6, 12: 1., 13: .5}.get(i, 0)
    return figure(t=t, sq=1 + .014 * b, wide=1 + .012 * b, air=1 + .22 * b, lean=-1.6 * l, helm=(-.6 * l2, .5 * l2 - .6 * b, .035 * l3), n1=(27 + .6 * l, -27 - .8 * b), n2=(26 - 1.2 * l2, -13 - 1.4 * l2), m1=(-26 - .6 * l, -27 - .7 * b - 1.6 * knock), m2=(-35 - .8 * l2 + 1.6 * knock, -20 - 1.2 * l2 - 5 * knock), hose=(1.8 * l3, 1.6 * l3), slosh=1.8 * l2, look=1.4 * math.sin(tau * t + .6), eyes={17: .5, 18: .12, 19: .6}.get(i, 1.), bub=rise(t, 61, -16, w=3))
AT = steps(BASE, None, dict(x=2, lean=4, sq=.96, n1=(31, -31), n2=(38, -21), m1=(-27, -33), m2=(-37, -36), helm=(1, 1, .04), slosh=-2, frown=.4), dict(x=5, y=-1, lean=8, sq=.93, wide=1.03, n1=(34, -36), n2=(49, -33), m1=(-28, -38), m2=(-41, -42), helm=(1, 1, .08), slosh=-3, frown=.7, hose=(5, 2)), dict(x=8, y=-3, lean=12, sq=.90, wide=1.05, n1=(35, -41), n2=(51, -46), m2=(-42, -46), helm=(2, 2, .12), slosh=-4, frown=1., eyes=1.15, hose=(8, 4), fist=0.),
    dict(x=-12, y=2, lean=-8, sq=1.02, wide=.98, tw=7, n1=(24, -24), n2=(-3, -26), m1=(-25, -36), m2=(-30, -46), f2=(-34, -9), f1=(6, 0), helm=(-1, -1, -.04), slosh=4, hose=(-3, 0)), dict(x=-30, y=-3, lean=-20, sq=.92, wide=1.05, tw=15, n1=(-12, -34), n2=(-43, -36), fist=2., m1=(-14, -44), m2=(-20, -52), f2=(-49, 0), f1=(-13, 0), helm=(-2, 2, -.10), slosh=6, hose=(-12, -6), eyes=1.2), dict(x=-31, lean=-21, n2=(-44, -34), slosh=-3, helm=(-2, 3, -.06), hose=(-14, -4)),
    dict(x=-22, y=-1, lean=-10, sq=.96, wide=1.01, tw=9, n1=(4, -27), n2=(-22, -24), fist=1., m1=(-22, -36), m2=(-31, -34), f2=(-38, 0), f1=(-8, 0), helm=(0, 1, 0.), slosh=-2, frown=.5, eyes=1., hose=(-9, 0)), dict(x=-11, y=0, lean=-3, sq=.98, wide=1., tw=3, n1=(21, -25), n2=(6, -13), m1=(-26, -31), m2=(-35, -26), f2=(-24, -4), f1=(2, 0), slosh=1.4, frown=.2, hose=(-4, 0)), dict(x=-3, lean=0, sq=1., tw=0, n1=(26, -26), n2=(20, -12), m1=BASE['m1'], m2=(-36, -21), f2=(-13, 0), f1=(9, 0), slosh=.6, frown=0., helm=(0, 0, 0.), hose=(-1, 0)))
def attack(i):
    if i == 0: return idle(0)
    f = figure(**{**AT[i], 't': i / 10, 'bub': rise(i / 10, 61 + AT[i]['hose'][0], -16, w=3)})
    if i == 4: [f.glow(np.where((np.abs(Y - GROUND + 34 - 7 * k) < .9) & (X > CX + 22 + 5 * abs(k)) & (X < CX + 56 - 7 * abs(k)) & (~f.solid), .30 + .5 * np.clip((CX + 56 - X) / 34, 0, 1), 0), STEELARC) for k in (-1, 0, 1)]
    if i == 5: f.glow(blast(CX - 96, GROUND - 42, 21, 1., 5, .9) * (~f.solid), LAMP); [f.glow(np.where((np.abs(Y - GROUND + 42 - 6 * k) < 1.) & (X > CX - 56 + 6 * abs(k)) & (X < CX - 10) & (~f.solid), .6, 0), STEELARC) for k in (-2, 2)]; dust(f, CX - 46, GROUND - 1, 8, 24, 1.1, 3)
    if i == 6: f.glow(blast(CX - 98, GROUND - 42, 25, .34, 6, .9) * (~f.solid), LAMP); dust(f, CX - 46, GROUND - 2, 8, 30, .7, 3)
    return f
SHUT = dict(hatch=1., m1=(-26, -30), m2=(-16, -22), n1=(27, -30), n2=(12, -20))
CT = steps(BASE, None, dict(lean=2, sq=.98, m1=(-32, -37), m2=(-38, -48), look=-2, helm=(1, 0, .04), slosh=-1), dict(lean=5, sq=.97, m1=(-34, -41), m2=(-41, -57), helm=(2, 0, .08), hatch=.1, look=-3, frown=.3, slosh=-2), dict(lean=-3, sq=.95, m1=(-30, -40), m2=(-30, -54), hatch=1., wheel=.2, helm=(-2, 1, -.08), slosh=3), dict(SHUT, y=-6, lean=0, sq=.90, wide=1.07, helm=(0, 6, 0.), wheel=.9, f1=(16, 0), f2=(-16, 0), air=1.7, dome=.5), dict(wheel=1.7, helm=(0, 7, .02), dome=1., eyes=1.2, sq=.89), dict(wheel=2.4, helm=(0, 6, -.02), dome=.9, air=1.9), dict(wheel=2.9, helm=(0, 7, .02), dome=1.), dict(wheel=2.2, helm=(0, 6, 0.), dome=.6, air=1.5), dict(y=-2, sq=.96, wide=1.02, helm=(0, 1, .05), hatch=.4, wheel=1.2, dome=0., m1=(-30, -36), m2=(-36, -46), n1=(27, -28), n2=(22, -14), f1=(13, 0), f2=(-13, 0), air=1.2, eyes=1.1, slosh=2), dict(y=0, sq=1., wide=1., helm=(0, 0, .02), hatch=0., m1=(-27, -29), m2=(-36, -26), n1=BASE['n1'], n2=BASE['n2'], f1=BASE['f1'], f2=BASE['f2'], air=1., slosh=1), None)
def cast(i): return idle(0) if i in (0, 11) else figure(**{**CT[i], 't': i / 12, 'bub': rise(i / 12, 61, -16, w=3)})
def burst(t, n=9): return tuple((-6 - (14 + 7 * (j % 4)) * t + 10 * math.sin(j * 2.3), -72 - (10 + 6 * (j % 3)) * t + 14 * math.cos(j * 1.7), 1.6 + .5 * (j % 4)) for j in range(n))
HT = steps(BASE, dict(x=6, lean=10, sq=.96, helm=(4, -2, .30), slosh=7, eyes=.25, frown=-1., n1=(32, -36), n2=(43, -44), m1=(-24, -44), m2=(-37, -52), f2=(-8, -6), hose=(8, 5), hatch=.25), dict(x=10, lean=14, sq=.93, helm=(6, 0, .42), slosh=5, n2=(47, -52), m2=(-34, -60), f2=(-3, -9), f1=(15, 0), hose=(12, 8), hatch=.38), dict(x=9, lean=6, sq=.95, helm=(2, 1, .10), slosh=-6, eyes=.7, n1=(31, -31), n2=(38, -26), m1=(-26, -35), m2=(-37, -38), f2=(-2, 0), hose=(6, 0), hatch=.12), dict(x=5, lean=1, sq=.97, helm=(-1, 1, -.05), slosh=4, eyes=.9, frown=.6, n1=(28, -27), n2=(29, -14), m1=(-27, -29), m2=(-36, -25), f2=(-6, 0), f1=(14, 0), hose=(2, -3), hatch=0.), dict(x=2, lean=-1, sq=.99, helm=(0, 0, .02), slosh=-2, eyes=1., n1=BASE['n1'], n2=BASE['n2'], m1=BASE['m1'], m2=BASE['m2'], f2=(-9, 0), f1=(12, 0), hose=(-1, 0)), dict(x=0, slosh=1, frown=.2, f2=BASE['f2'], f1=BASE['f1'], hose=(0, 0)), None)
def hurt(i): return idle(0) if i == 6 else figure(**{**HT[i], 't': i / 7, 'bub': burst(i / 4) if i < 4 else rise(i / 7, 61, -16, w=3)})
DT = steps(BASE, dict(HT[0]), dict(HT[1]), dict(x=9, lean=4, sq=1., helm=(1, -1, .06), crack=1., slosh=-3, eyes=1.25, frown=-.8, hatch=0., n1=(31, -30), n2=(38, -22), m1=(-29, -34), m2=(-41, -34), f1=(18, 0), f2=(-2, 0), hose=(6, 0)), dict(x=8, lean=1, crack=1., helm=(0, 1, -.05), spill=.55, level=.55, air=.7, eyes=1., slosh=2, n2=(35, -15), m2=(-38, -22)), dict(x=6, y=-2, lean=-3, sq=.90, helm=(-1, 3, -.10), spill=1., level=.8, air=.2, eyes=.8, n1=(28, -24), n2=(30, -10), m1=(-27, -25), m2=(-33, -12), f1=(20, 0), f2=(-6, 0)), dict(x=4, y=-4, lean=-5, sq=.72, wide=1.06, helm=(-2, 8, -.18), spill=1.05, level=1.0, air=-.3, eyes=.55, n1=(29, -20), n2=(35, -7), m1=(-28, -20), m2=(-38, -7), f1=(24, 0), f2=(-14, 0), hang=.3), dict(x=2, y=-6, lean=-6, sq=.52, wide=1.12, helm=(-4, 16, -.28), spill=.8, level=1.2, air=-.7, eyes=.35, n1=(31, -14), n2=(40, -1), m1=(-30, -14), m2=(-42, 0), f1=(28, 0), f2=(-19, 0), hang=.6, crack=2.),
    dict(y=-7, sq=.36, wide=1.18, helm=(-6, 30, -.42), spill=.4, eyes=.2, n1=(33, -9), n2=(43, 0), m1=(-32, -10), m2=(-44, 0), f1=(31, 0), f2=(-22, 0), hang=1., slosh=0), dict(sq=.30, helm=(-7, 34, -.36), spill=0., eyes=.1, level=2.), dict(helm=(-7, 34, -.40), eyes=.05), dict(eyes=0.))
def death(i):
    f = figure(**{**DT[min(i, len(DT) - 1)], 't': i / 17, 'bub': burst(i / 4) if i < 3 else ((-26 + 3 * math.sin(i), -34 - 6 * (i - 9), 3.2 - .2 * (i - 9)),) if 9 <= i <= 13 else ()})
    if i == 8: dust(f, CX - 8, GROUND - 1, 9, 34, 1.1, 4)
    if i == 9: dust(f, CX - 8, GROUND - 2, 9, 40, .6, 4)
    f.gone = {11: .10, 12: .27, 13: .47, 14: .68, 15: .90, 16: 9}.get(i, 0); return f
CLIPS = dict(idle=(idle, 24), attack=(attack, 10), cast=(cast, 12), hurt=(hurt, 7), death=(death, 17)); STRIKES = dict(attack=[5]); VOICE, LIGHT, BITS = 'automaton', LAMP, BRONZE
