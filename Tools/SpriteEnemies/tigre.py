"""Dientes de Sable: half of him came out of the ice and the other half is taking its time. The ham has been in there with him since the beginning, just out of reach."""
import kit; CANVAS = (440, 240, 270, 212); kit.canvas(*CANVAS)
from kit import *
FUR = ramp('2a0c14', '6e2416', 'bc5820', 'ea9238', 'ffc96a', 'fff0b8'); CREAM = ramp('402c3c', '86685c', 'c8a47c', 'eed4a2', 'fff2cc'); MARK = ramp('10060e', '2c101a', '4c1c1e'); TOOTH = ramp('54506a', 'a8a4b4', 'e6e4e0', 'ffffff'); ICE = ramp('143a74', '2f82bc', '66c2e2', 'b2eefa', 'ffffff'); DEEP = ramp('101c4a', '2a3f78', '51699a', '94908e', 'd4ac74')
MEAT = ramp('3c0a1c', '8c2030', 'd2504a', 'f49a80'); GUM = ramp('2a0414', '7c1430', 'd8425a', 'ff9aa0'); EYE = ramp('5c3000', 'd08410', 'ffe03c', 'fffcd0'); WET = ramp('2f82bc', '7ed6ee', 'd8f8ff', 'ffffff'); SNOW = ramp('6c7ca4', 'aebcd8', 'e4eef8', 'ffffff')
PALETTE = FUR + CREAM + MARK + TOOTH + ICE + DEEP + MEAT + GUM + SNOW
#  sh: his withers; head: the middle of the skull and its turn; p1, e1, w1: near paw, elbow and wrist; p2, e2, w2: the far ones; blk: the middle of the block and its turn; ice: 1 whole, 0 there is no block (hip, knee, hock, foot: where his hind part is then); tail: what sticks out of the ice (from the block)
#  tongue: 0 inside, 1 it hangs, 2 it goes round his nose; tum: his belly complains; ears; crust: the frost that covers him when he lies in wait; ham: free, its place and turn; drool
BASE = dict(sh=(-10., -86.), head=(-45., -65., 0.), jaw=.55, eyes=.9, brow=1., pup=1., p1=(-20., 0.), w1=(-15., -13.), e1=(-3., -38.), p2=(-42., 0.), w2=(-37., -14.), e2=(-24., -36.), blk=(50., -37., .02), ice=1., crack=0., tail=((14., -40.), (18., -56.), (28., -62.), (36., -54.), (45., -58.)), tongue=.7, tum=0., ears=0., crust=0., ham=None, drool=.5, hind=None, arch=0., claws=0.)
def ham(f, c, r, k=1.):
    C, S = math.cos(r), math.sin(r); Q = lambda *L: [(c[0] + (u * C - v * S) * k, c[1] + (u * S + v * C) * k) for u, v in L]
    f.limb(Q((6, 0), (15, 0)), (2.1, 1.7), TOOTH, .1, n=12); [f.orb(z[0], z[1], 2.4, 2.4, TOOTH, .12) for z in Q((16, -2), (16.4, 1.8))]; m = f.form(Q((-13, -2), (-9, -8), (0, -8.6), (7, -3.4), (8, 2), (1, 7.6), (-9, 7)), MEAT, 5, .12, .1); f.stroke(Q((-8, -5), (-2, -6), (3, -3.6)), MEAT[3], .9, m); z = Q((-9, 1))[0]; f.orb(z[0], z[1], 3.6 * k, 4.6 * k, MEAT, .22, r); f.orb(z[0], z[1], 1.6, 2., TOOTH, .1, r)
def figure(**kw):
    p = dict(BASE); p.update(kw); f = Fig(); G = lambda q: (CX + q[0], min(GROUND + .5, GROUND + q[1])) + tuple(q[2:]); P = lambda *L: [G(q) for q in L]
    bx, by, r = p['blk']; bc, bs = math.cos(r), math.sin(r); K = lambda *L: [(CX + bx + u * bc - v * bs, min(GROUND + .6, GROUND + by + u * bs + v * bc)) + tuple(z) for u, v, *z in L]; sx, sy = p['sh']; free = p['hind']
    fur = lambda q, d: .16 * (noise(X * .34, Y * .20, 9) - .5)
    def paw(q, a, lo, k=1.):                                       # as wide as a frying pan
        x, y = G(q); c, s = math.cos(a), math.sin(a); B = lambda *L: [(x + (u * c - v * s) * k, min(GROUND + .6, y + (u * s + v * c) * k)) + tuple(z) for u, v, *z in L]
        if p['claws'] > .05: [f.form(B((-11 + 3.6 * j, -4 + .8 * j), (-8.4 + 3.6 * j, -3 + .8 * j), (-13 + 3.4 * j - 3 * p['claws'], 3 + 4 * p['claws'], 1)), TOOTH, 2, .16 + lo) for j in range(4)]
        f.form(B((8, -8), (9, -1.4), (4, .4), (-8, .4), (-13, -1.4), (-13.4, -6), (-8, -9.6), (0, -11)), FUR, 5, lo + .06); f.form(B((-3, .4), (-13, .2), (-14.4, -3), (-12, -6), (-5, -5)), CREAM, 3, lo + .10); [f.stroke(B((-10. + 4 * j, -5.4), (-9.6 + 4 * j, -.6)), CREAM[0], .6) for j in range(3)]
        if p['claws'] <= .05: [f.flat(poly(B((-13.4 + 4 * j, -2.4), (-11.2 + 4 * j, -2.4), (-13. + 4 * j, .6))), TOOTH[2 if lo < 0 else 3]) for j in range(4)]
    def leg(s0, e, w, pw, lo, wd):
        m, q, d = f.limb([G(s0), G(((s0[0] + e[0]) / 2 + 1, (s0[1] + e[1]) / 2)), G(e), G(((e[0] + w[0]) / 2 + 1.4, (e[1] + w[1]) / 2)), G(w), G((pw[0] - 1, pw[1] - 5))], wd, FUR, lo, fur, n=54); f.flat(m & (np.abs(((q * 9) % 1) - .5) < .13) & (q > .30) & (q < .92) & (d > .2 + .5 * noise(X * .3, Y * .3, 3)), MARK[1])
        a = math.atan2(pw[1] - w[1], pw[0] - w[0]) - 1.95; paw(pw, 0. if pw[1] > -3 else max(-1.2, min(1.4, a)), lo)
    leg((sx - 10, sy + 24), p['e2'], p['w2'], p['p2'], -.17, (11, 10, 8, 6.6, 6., 6.4))
    # what is still inside
    hip, kn, hk, ft = (K((8, -12)), K((-3, 8)), K((20, 16)), K((9, 33))) if not free else (P(q) for q in free); hip, kn, hk, ft = hip[0], kn[0], hk[0], ft[0]
    u = K((26, 0))[0]; v = K((0, 0))[0]; dx, dy = ((u[0] - v[0]) / 26, (u[1] - v[1]) / 26) if not free else (1., 0.)
    was = f.solid.copy(); f.limb([(hip[0] + 6 * dx, hip[1] + 6 * dy), (kn[0] + 9 * dx, kn[1] + 9 * dy), (hk[0] + 8 * dx, hk[1] + 8 * dy), (ft[0] + 10 * dx, ft[1] + 10 * dy)], (11, 8, 4.6, 4.4), FUR, -.2, n=30);
    if not free: f.solid &= was | poly(K(*SHELL))
    # the trunk: shoulders for a mammoth, belly for a sparrow
    en, eb, d1, d2 = (K((-21, -31)), K((-24, 6)), K((2, -29)), K((4, 4))) if not free else ([(hip[0] - 14, hip[1] - 13)], [(hip[0] - 12, hip[1] + 11)], [(hip[0] + 4, hip[1] - 15)], [(hip[0] + 6, hip[1] + 10)]); en, eb, d1, d2 = en[0], eb[0], d1[0], d2[0]; W_, tm = G((sx, sy)), p['tum']; mx = lambda a, b, k: (a[0] + (b[0] - a[0]) * k, a[1] + (b[1] - a[1]) * k); bk = mx(W_, en, .55); cb = G((sx - 2, sy + 47)); bl = mx(cb, eb, .55)
    T = [G((sx - 22, sy + 34)), G((sx - 19, sy + 9)), G((sx - 9, sy - 1)), (W_[0] + 2, W_[1]), (bk[0], bk[1] + 3 - p['arch']), en, d1, d2, eb, (bl[0], bl[1] - 5 + 3 * tm), cb, G((sx - 15, sy + 47))]
    m = f.form(T, FUR, 13, .03, .16); under = ring([G((sx - 26, sy + 36)), G((sx - 15, sy + 42)), (cb[0], cb[1] - 8), (bl[0], bl[1] - 11), (eb[0], eb[1] - 4), (eb[0] + 6, eb[1] + 12), (bl[0], bl[1] + 14), (cb[0], cb[1] + 14), G((sx - 24, sy + 56))]) & m; f.ink(under, CREAM, relief(m, 11) - .06 + .2 * (noise(X * .4, Y * .3, 8) - .5), .6)
    for j in range(5):                                             # you could play a tune on them
        a = mx(cb, eb, .10 + .17 * j); b = mx(W_, en, .16 + .17 * j); c = mx(a, b, .66); a = mx(a, b, .14); h = ((a[0] + c[0]) / 2 + 3.4, (a[1] + c[1]) / 2 + 1); f.stroke([c, h, a], FUR[1], 1.1, m); f.stroke([(c[0] - 1.8, c[1]), (h[0] - 1.8, h[1]), (a[0] - 1.8, a[1])], FUR[4], .8, m)
    for j in range(6): a = mx(W_, en, -.06 + .20 * j); a = (a[0], a[1] - 5 - p['arch'] * (j in (2, 3))); l = 17 - 2.6 * abs(j - 1.6); f.limb([a, (a[0] + 3.4, a[1] + l * .55), (a[0] + 1.4, a[1] + l)], (2.6, 2., .5), MARK, .2, n=16) if False else f.flat(tube([a, (a[0] + 3.4, a[1] + l * .55 + 2), (a[0] + 1., a[1] + l + 4)], (2.8, 2., .5), 18)[0] & m, MARK[1])
    for j in range(17):                                            # the hair of his back, frozen on end
        a = mx(G((sx - 20, sy + 8)), W_, j / 5.) if j < 5 else mx(W_, en, (j - 5) / 12.); h = 2.6 + 1.8 * ((j * 7) % 3) + 4 * p['ears']; a = (a[0], a[1] + 1.4 - p['arch'] * (.8 if 8 < j < 14 else .4 if 5 < j < 16 else 0)); f.ink(poly([(a[0] - 2.4, a[1] + 3), (a[0] + 3.4 + h * .5, a[1] - h), (a[0] + 2.6, a[1] + 3)]), (FUR, MARK)[j % 3 == 1], .52 - .012 * j, 0)
    f.ink(m & (Y < W_[1] + 15) & (noise(X * .26, Y * .26, 12) > .54 + .02 * (Y - W_[1])), SNOW, .72 - .012 * (X - W_[0]), .6)          # snow of another winter
    was = f.solid.copy(); f.limb([hip, ((hip[0] + kn[0]) / 2, (hip[1] + kn[1]) / 2), kn, hk, ft], (17, 14, 9.6, 5.4, 5.), FUR, .02, lambda q, d: fur(q, d) - .75 * (np.abs(((q * 7.5 + .3) % 1) - .5) < .17) * (d > .1 + .4 * noise(X * .3, Y * .3, 3)) * (q < .9), n=50); f.limb([ft, (ft[0] - 6 * dx, ft[1] - 6 * dy)], (5, 4.4), CREAM, .0, n=10)
    if not free: f.solid &= was | poly(K(*SHELL))
    # the block, with everything it kept
    if p['ice'] > .02:
        block(f, K, p, r)
        if p['ham'] is None: z = K((-15, 21))[0]; ham(f, z, r - .45, .92)
    if p['ice'] > .02 or free:
        L = K(*p['tail']) if not free else P(*p['tail']); n = len(L); t, q, d = f.limb(L, (5, 5., 4.6, 4.6, 5.2, 4.), FUR, .0, n=60); f.flat(t & (np.abs(((q * 5.5) % 1) - .5) < .16), MARK[1]); f.flat(t & (q > .86), MARK[1]); f.flat(t & (q > .86) & (d < .5) & (BAYER < .4), MARK[2])
    # near foreleg, with the blade of the shoulder standing out
    leg((sx + 1, sy + 21), p['e1'], p['w1'], p['p1'], .05, (15, 13, 9.4, 7.4, 6.6, 7.)); q = G((sx - 2, sy + 12)); f.stroke([(q[0] + 11, q[1] - 6), (q[0] + 14, q[1] + 6), (q[0] + 8, q[1] + 18)], FUR[1], 1.); f.stroke([(q[0] - 7, q[1] - 5), (q[0] + 1, q[1] - 9), (q[0] + 8, q[1] - 7)], FUR[4], .8)
    if p['crust'] > .02: q = G((sx - 4, sy - 2)); c = p['crust']; a = f.solid & (Y < q[1] + 26 * c + 9 * noise(X * .2, X * 0, 4)) & (np.abs(X - q[0]) < 40); f.ink(a, SNOW, -.02 + .75 * relief(a, 9) + .40 * noise(X * .16, Y * .22, 7), .6)
    skull(f, p, G)
    if p['ham'] is not None: x, y, a = p['ham']; ham(f, (CX + x, min(GROUND - 7, GROUND + y)), a)
    f.p = p; return f
SHELL = ((-27, -30), (-22, -39), (-6, -44), (14, -41), (27, -33), (31, -8), (29, 22), (31, 37), (-10, 37.6), (-29, 37), (-31, 14), (-28, -8))
def block(f, K, p, r):
    k = p['ice']; Q = lambda *L: K(*[(u * (.55 + .45 * k), 37 + (v - 37) * k) for u, v in L]); m = poly(Q(*SHELL)); kept = f.solid & m; lum = f.rgb[kept].astype(float) @ np.array([.36, .50, .14]) / 255
    c = K((0, 0))[0]; bc, bs = math.cos(r), math.sin(r); u = (X - c[0]) * bc + (Y - c[1]) * bs; v = -(X - c[0]) * bs + (Y - c[1]) * bc; up = bs * u + bc * v                     # up: how low a point is, whichever way it has fallen
    e = grow(m) & ~m & f.solid; f.rgb[e] = ICE[0]; shade = .60 - .0050 * up + .16 * (noise(u * .10 + 3, v * .05, 5) - .5); f.ink(m & ~kept, ICE, np.where(u > 17 + .1 * v, shade - .20, shade - .04), .5); v2 = np.zeros((H, W)); v2[kept] = .04 + 1.02 * lum; f.ink(kept, DEEP, v2 * .92 - .10 * (u > 17 + .1 * v), .6)
    top = poly(Q((-27, -30), (-22, -39), (-6, -44), (14, -41), (27, -33), (15, -31), (-10, -34))); f.ink(top & m & ~kept, ICE, .84, .4); f.ink(top & kept, DEEP, v2 + .22, .4)
    for a, w, col in ((((-27, -30), (-10, -34), (15, -31), (27, -33)), 1., 4), (((15, -31), (19, -4), (16, 20), (20, 37)), 1., 3), (((-23, -24), (-25, -4), (-22, 10)), 1.1, 4), (((-19, -24), (-20.6, -12)), .8, 4), (((-26, 22), (-12, 28), (-8, 37)), .6, 3), (((24, -20), (25, 4)), .6, 3), (((-2, 12), (6, 20), (2, 30)), .6, 3)): f.stroke(Q(*a), ICE[col], w, m)
    for u0, v0 in ((-14, 24), (8, 2), (-4, -22), (23, 14), (10, 28), (-17, 2)): z = Q((u0, v0))[0]; f.flat((np.abs(np.hypot(X - z[0], Y - z[1]) - 1.6) < .6) & m, ICE[3])                      # air of another age
    if p['crack'] > .05:
        for a in (((-28, -14), (-14, -8), (-8, 6), (4, 10)), ((-14, -8), (-6, -20), (-8, -34)), ((4, 10), (12, 24), (8, 37)), ((4, 10), (18, 2), (30, 6)))[:int(1 + 4 * p['crack'])]: q = Q(*a); [f.flat(tube([g, h], (.8, .8), 14)[0] & m, ICE[0]) for g, h in zip(q, q[1:])]
    if abs(math.sin(r)) < .3:
        for u0, l in ((-25, 6), (-14, 4), (22, 7), (29, 4)): z = Q((u0, -31 if u0 < 0 else -30))[0]; f.form([(z[0] - 2, z[1] - 1), (z[0] + 2, z[1] - 1), (z[0], z[1] + l + 2, 1)], ICE, 2, .2)
def skull(f, p, G):
    hx_, hy_, r = p['head']; c, s = math.cos(r), math.sin(r); o = G((hx_, hy_)); Q = lambda *L: [(o[0] + u * c - v * s, min(GROUND + .6, o[1] + u * s + v * c)) + tuple(z) for u, v, *z in L]; j = 13 * p['jaw']; sx, sy = p['sh']; er = p['ears'] * 6; tg = p['tongue']
    # neck, with the ruff on end
    a = G((sx - 7, sy + 17)); b = Q((9, 3))[0]; n, q, d = f.limb([a, ((a[0] + b[0]) / 2 + 2, (a[1] + b[1]) / 2 - 3), b], (18, 17, 14), FUR, .03, lambda q, d: .2 * (noise(X * .34, Y * .22, 9) - .5), n=34); f.flat(n & (np.abs(((q * 4 + .1) % 1) - .5) < .12) & (d > .25), MARK[1])
    f.form(Q((-1, 10), (6, 18), (9, 27, 1), (13, 19), (19, 25, 1), (20, 15), (28, 18, 1), (25, 7), (31, 5, 1), (24, -4), (18, -10), (6, -8)), CREAM, 5, -.04, .3); [f.stroke(Q(*w), CREAM[1], .7) for w in (((8, 12), (10, 20)), ((14, 10), (18, 19)), ((18, 4), (25, 10)))]
    # far ear, far sabre
    f.form(Q((-6, -12), (-8, -21 + er), (-2, -24 + er), (4, -20 + er), (3, -12)), FUR, 3, -.12); f.form(Q((-25, 6), (-27.4, 16), (-26, 30), (-20.6, 41, 1), (-20.4, 26), (-19, 8)), TOOTH, 3, -.10)
    # lower jaw
    if j > 2:
        f.form(Q((-15, 6), (-19, 11 + j), (-15, 16 + j), (-5, 17 + j * .9), (6, 11 + j * .5), (10, 2)), CREAM, 5, -.04, .1); f.flat(ring(Q((-15, 5), (-16.6, 11 + j * .9), (-10, 13 + j * .9), (0, 11 + j * .6), (6, 3))), GUM[0]); f.teeth(Q((-16.4, 12 + j * .92))[0], Q((-3, 13 + j * .7))[0], 4, -4., TOOTH, .85)
        if tg > .05: k = min(1., tg); f.form(Q((1, 5 + j * .3), (-6, 7 + j * .6), (-13, 8 + j * .75), (-20 - 2 * k, 12 + j + 5 * k), (-20 - k, 17 + j + 9 * k), (-15, 16 + j + 8 * k), (-10, 13 + j * .8), (0, 11 + j * .5)), GUM, 3, .24); f.stroke(Q((-4, 9 + j * .5), (-12, 10 + j * .8), (-17.4, 15 + j + 5 * k)), GUM[1], .7)
    else: f.form(Q((-19, 9), (-17, 15), (-9, 18), (2, 15), (9, 6)), CREAM, 4, -.10, .1); f.stroke(Q((-17, 12), (-8, 13.6), (2, 11)), GUM[0], .9)
    # skull
    h = f.form(Q((-17, -5), (-15.4, -14), (-3, -18.4), (8, -15), (16, -8), (18, 3), (12, 12), (2, 13), (-10, 9)), FUR, 9, .05, .14)
    for w in (((-1, -17), (-1, -11), (-3, -7)), ((4, -16.4), (4.4, -12), (3, -8)), ((-6, -15.4), (-6, -11)), ((17, -3), (12, -2), (8, 1)), ((17, 4), (12, 4), (9, 6))): f.flat(tube(Q(*w), (1.5, 1.2, .5), 14)[0] & h, MARK[1])
    e = p['eyes']; b_ = p['brow']; f.form(Q((-7, -7), (-13, -7), (-22, -6), (-24, -3), (-14, -3.4), (-6, -3)), FUR, 3, .14)
    for x, y, w, sl in ((-12.6, -9., 3.4, .5), (1.6, -3.2, 4.6, -.44)):
        q = Q((x, y))[0]; f.flat((np.hypot((X - q[0]) / (w + 2.2), (Y - q[1]) / 4.9) < 1) & h, MARK[0])
        if e > .1: f.eye(q[0], q[1], w, 4.1, EYE, e, sl * (.5 + b_) + r * .7, MARK[0], look=(-.8, .3), cut=h); f.flat((np.abs(X - q[0] + 1.) < .55 + .6 * p['pup']) & (np.abs(Y - q[1]) < 2.5 * e) & h, MARK[0])
        else: f.stroke([(q[0] - w, q[1]), (q[0], q[1] + 1.4), (q[0] + w, q[1])], FUR[4], .8, h)
        k = 1 if x < -5 else -1; bb = 1.6 * b_; f.form(Q((x - 5.6 * k, -8.4 - bb * .3), (x + 1 * k, -9.6 + bb * .4), (x + 5.8 * k, -4.8 + bb), (x + 4.4 * k, -3.4 + bb), (x, -6.6 + bb * .4), (x - 5 * k, -6)), FUR, 2, .22)
    f.stroke(Q((-4, 0), (-3, 5), (-5, 9)), MARK[1], .9)
    # muzzle and the reason for his name
    f.form(Q((-6, -5), (-14, -7), (-23, -5.4), (-28, 0), (-28, 7), (-22, 11.4), (-14, 11.6), (-6, 12), (-1, 7), (-2, 0)), CREAM, 6, .06, .08)
    f.form(Q((-23, -6), (-28.6, -5.6), (-29.6, -2.6), (-26.4, 0), (-22.6, -2.4)), GUM, 2, -.16); q = Q((-28.6, -3))[0]; f.flat(np.hypot(X - q[0], Y - q[1]) < .9, GUM[0]); f.stroke(Q((-26.6, 1), (-27, 5)), CREAM[0], .7); f.stroke(Q((-19, -5), (-15, -2.4), (-9, -2.6)), CREAM[1], .8); f.stroke(Q((-21, -3.4), (-16, .2), (-9, .4)), CREAM[1], .8)     # it wrinkles when he is hungry: always
    for u, v in ((-21, 3.4), (-14, 4), (-17, 6)): q = Q((u, v))[0]; f.flat((np.abs(X - q[0]) < .6) & (np.abs(Y - q[1]) < .6), MARK[1])
    m = f.form(Q((-17.4, 7), (-19, 18), (-16.6, 33), (-8.6, 48, 1), (-9.4, 32), (-9, 18), (-8, 8)), TOOTH, 4, .10); f.stroke(Q((-15.4, 12), (-15.4, 22), (-13, 32)), TOOTH[3], .9, m); f.stroke(Q((-10.6, 14), (-11.2, 26), (-10.4, 36)), TOOTH[1], .7, m); f.stroke(Q((-18, 12), (-13, 14), (-9, 12.4)), TOOTH[1], .7, m); f.form(Q((-28, 5.4), (-20, 8), (-13, 7), (-6, 8), (-1, 6), (-3, 10.6), (-9, 12), (-14, 11), (-19.4, 12), (-26, 11)), GUM, 2, .04); [f.ink(poly(Q((u, 9.6), (u + 2.6, 9.8), (u + 1, 14.4))), TOOTH, np.full((H, W), .9), 0) for u in (-27, -23.6, -7, -4)]; f.form(Q((-29, 3), (-24, 5.6), (-18.6, 4.4), (-13, 5), (-7, 5.8), (0, 3), (-1, 7), (-7, 9), (-13, 8), (-19, 8.4), (-26, 8.4)), CREAM, 2, .10, line=CREAM[0])
    if tg > 1.2: k = tg - 1; f.form(Q((-24, 9), (-29, 8), (-33.6, 2), (-33, -6 * k), (-29.4, -8 * k), (-28.6, -2), (-26, 4), (-20, 6)), GUM, 3, .22)
    for w in (((-24, 7), (-30, 12), (-36, 12)), ((-23, 8), (-29, 17), (-35, 20))): q = Q(*w); f.stroke(q, CREAM[4], .5, np.ones((H, W), bool)); f.orb(q[2][0], q[2][1], 1.5, 1.7, ICE, .2)
    if p['drool'] > .05: q = Q((-7, 14))[0]; L = 12 * p['drool']; f.glow(np.where((np.abs(X - q[0]) < .8) & (Y > q[1]) & (Y < q[1] + L), .6, 0) + np.clip(1.3 - np.hypot(X - q[0], (Y - q[1] - L) * .8) / 1.9, 0, 1), WET)
    f.form(Q((8, -11), (8, -21 + er), (15, -25 + er), (20, -19 + er), (16, -9)), FUR, 3, .08); f.form(Q((10.6, -12), (11, -19 + er), (15, -21.6 + er), (17, -17 + er), (14.6, -11)), GUM, 2, -.06)
    if p['crust'] > .02: k = p['crust']; q = Q((4, -14))[0]; f.form([(q[0] - 17, q[1] + 5), (q[0] - 13, q[1] - 2 * k), (q[0] - 3, q[1] - 7 * k), (q[0] + 10, q[1] - 6 * k), (q[0] + 17, q[1] + 3), (q[0] + 12, q[1] + 3.6), (q[0] + 7, q[1] + 2), (q[0] + 1, q[1] + 4), (q[0] - 5, q[1] + 1.6), (q[0] - 11, q[1] + 5)], SNOW, 4, .14)
def snow(f, k):                                                    # nobody here. Only a drift, and two lamps
    if k > .05: f.form([(CX - 84, GROUND + .5, 1), (CX - 70, GROUND - 9 * k), (CX - 50, GROUND - 13 * k), (CX - 34, GROUND - 10 * k), (CX - 14, GROUND - 17 * k), (CX + 8, GROUND - 13 * k), (CX + 26, GROUND - 7 * k), (CX + 40, GROUND + .5, 1)], SNOW, 7, .06, .16)
def idle(i):
    t, b, l, l2, l3 = sway(i); g = {7: .5, 8: 1., 9: .2, 10: 1., 11: .4}.get(i, 0); lick = {14: 1.35, 15: 1.8, 16: 2., 17: 1.6, 18: 1.25}.get(i, .7 + .2 * l2)          # his belly speaks, and he answers it
    return figure(sh=(-10 + .5 * l, -86 - 1.2 * b), head=(-45 - .6 * l2, -65 - .8 * l2 - (1.4 if lick > 1.2 else 0), .02 * l2 - (.06 if lick > 1.2 else 0)), tum=.5 * b + g, jaw=.55 if lick < 1.2 else .30, tongue=lick, eyes={3: .4, 4: .05, 5: .5, 15: .6, 16: .5, 17: .6}.get(i, .9), ears=.7 if i in (8, 10, 21) else 0., drool=.5 + .5 * ((t * 1.5) % 1), e1=(-3 + .3 * b, -38 - .5 * b), e2=(-24 + .3 * b, -36 - .5 * b),
                  tail=((14, -40), (18 + l2, -56), (28 + 2.4 * l2, -62 - .8 * l2), (36 + 3.4 * l3, -54 - 2 * l3), (45 + 4 * l3, -58 - 5 * l3)))
WHIP, STIFF, DROP = ((14, -40), (22, -55), (36, -58), (48, -52), (59, -44)), ((14, -40), (15, -56), (14, -70), (16, -82), (22, -90)), ((14, -40), (10, -56), (-2, -66), (-14, -64), (-24, -70))
AT = steps(BASE, None, dict(sh=(-5, -79), head=(-39, -58, .06), brow=1.2, jaw=.3, ears=.6, arch=3, e1=(3, -34), e2=(-20, -32), tail=STIFF, drool=.2), dict(sh=(3, -74), head=(-31, -54, .12), arch=5, ears=1., e1=(18, -46), w1=(2, -48), p1=(-10, -46), claws=.6, blk=(51, -37, .04)), dict(sh=(8, -84), head=(-26, -70, -.10), jaw=.8, ears=1., arch=2, e1=(27, -80), w1=(18, -103), p1=(8, -114), claws=1., p2=(-36, 0), w2=(-31, -14), e2=(-14, -40), blk=(52, -37, .07), tail=DROP),
    dict(sh=(-30, -94), head=(-65, -84, -.12), jaw=1.2, eyes=1.1, e1=(-44, -92), w1=(-72, -104), p1=(-84, -108), p2=(-60, -26), w2=(-52, -36), e2=(-38, -48), blk=(43, -40, .12), arch=-3, tail=WHIP), dict(sh=(-48, -76), head=(-84, -60, .10), jaw=1.15, e1=(-66, -54), w1=(-98, -28), p1=(-110, -14), p2=(-72, 0), w2=(-68, -14), e2=(-56, -36), blk=(33, -37, .0), arch=-4, tail=WHIP), dict(sh=(-47, -73), head=(-82, -56, .12), jaw=.9, w1=(-94, -20), p1=(-102, -4), blk=(22, -37, -.03), ears=.4, tail=DROP),
    dict(sh=(-33, -81), head=(-67, -63, .02), jaw=.5, claws=0., e1=(-28, -40), w1=(-48, -18), p1=(-56, -7), p2=(-68, 0), w2=(-61, -14), e2=(-46, -36), blk=(27, -37, .03), arch=0, tail=BASE['tail'], eyes=.9), dict(sh=(-20, -85), head=(-54, -65, 0), e1=(-13, -38), w1=(-26, -13), p1=(-31, 0), p2=(-53, -5), w2=(-46, -18), e2=(-32, -38), blk=(40, -37, -.02), tail=STIFF, ears=0), dict(BASE, sh=(-12, -85), head=(-47, -64, .01), blk=(48, -37, .03), tail=((14, -40), (19, -56), (30, -61), (39, -52), (48, -54))))
def attack(i):
    f = idle(0) if i == 0 else figure(**AT[i])
    if i in (4, 5): [sweep(f, CX - 46 - 4 * k, GROUND - 62 + 6 * k, 74 - 5 * k, 4.9 if i == 4 else 4.0, 3.6 if i == 4 else 2.55, 5.5, 1. if i == 4 else .9, EYE) for k in range(3)]
    if i == 5: x = CX - 142; f.glow((~f.solid) * np.maximum.reduce([np.clip(1.25 - np.abs((X - x - 11 * k) + (Y - GROUND + 40) * .42) / (2.2 + 2.2 * np.clip(1 - np.abs(Y - GROUND + 40) / 38, 0, 1)), 0, 1) * (np.abs(Y - GROUND + 40) < 38) for k in (-1, 0, 1)]), EYE); dust(f, CX - 108, GROUND - 1, 7, 26, .9, 3, SNOW)
    if i == 6: dust(f, CX - 6, GROUND - 1, 6, 22, .9, 5, SNOW); sparks(f, [(CX - 4 + 9 * k, GROUND - 2 - 3 * (k % 2), 1.3) for k in range(6)], WET)
    if i in (7, 8): dust(f, CX + 58, GROUND - 1, 5, 18, .6, 5, SNOW)
    return f
LEAP = dict(claws=1., jaw=1.2, eyes=1.1, ears=.8, brow=1.2, drool=0.)
HV = steps(BASE, None, dict(sh=(-3, -70), head=(-38, -48, .10), arch=5, ears=.8, pup=1.6, jaw=.2, e1=(8, -30), e2=(-16, -28), tail=STIFF), dict(sh=(4, -60), head=(-32, -45, .16), arch=8, ears=1., pup=2., jaw=.05, tongue=0., e1=(16, -26), e2=(-8, -26), blk=(51, -37, .06), tail=DROP, drool=0.), dict(blk=(49, -37, -.06), sh=(5, -59), tail=WHIP), dict(LEAP, sh=(-24, -118), head=(-56, -124, .22), pup=.8, tongue=.7, arch=-3, e1=(-38, -116), w1=(-62, -128), p1=(-74, -134), e2=(-44, -104), w2=(-70, -112), p2=(-82, -116), blk=(20, -62, .62), tail=((14, -40), (26, -52), (40, -52), (52, -44), (62, -36))),
    dict(sh=(-58, -152), head=(-92, -146, .06), e1=(-70, -140), w1=(-100, -128), p1=(-112, -122), e2=(-78, -128), w2=(-106, -110), p2=(-117, -102), blk=(-18, -108, .92), tail=((14, -40), (28, -50), (44, -48), (56, -38), (64, -28))), dict(sh=(-80, -160), head=(-114, -146, -.06), e1=(-90, -140), w1=(-116, -118), p1=(-126, -108), e2=(-98, -128), w2=(-126, -104), p2=(-138, -96), blk=(-56, -112, 1.25)), dict(sh=(-88, -136), head=(-121, -118, -.10), jaw=1.3, e1=(-94, -108), w1=(-117, -96), p1=(-126, -88), e2=(-104, -100), w2=(-132, -86), p2=(-142, -78), blk=(-88, -70, 1.48), tail=((14, -40), (24, -54), (24, -70), (18, -84), (26, -92))),
    dict(sh=(-84, -102), head=(-119, -100, .10), jaw=1.35, eyes=1.2, e1=(-82, -72), w1=(-106, -70), p1=(-113, -58), e2=(-102, -72), w2=(-128, -70), p2=(-134, -58), blk=(-96, -31, 1.571), crack=.4, arch=4, tail=((14, -40), (26, -46), (38, -40), (46, -28), (56, -24))), dict(sh=(-84, -100), head=(-119, -96, .04), jaw=1.2, ears=.5), dict(sh=(-83, -106), head=(-116, -104, .30), jaw=1.35, ears=.2, e1=(-82, -68), tail=((14, -40), (24, -54), (38, -58), (50, -50), (60, -52))),
    dict(LEAP, sh=(-62, -112), head=(-96, -98, .04), jaw=.7, claws=0., crack=0., e1=(-62, -80), w1=(-80, -62), p1=(-86, -50), e2=(-76, -78), w2=(-100, -64), p2=(-108, -54), blk=(-20, -66, .55), arch=0, tail=DROP), dict(BASE, sh=(-26, -76), head=(-62, -58, .10), jaw=.4, e1=(-16, -32), w1=(-32, -12), p1=(-38, 0), e2=(-38, -30), w2=(-56, -13), p2=(-62, 0), blk=(33, -37, -.05), arch=3, ears=.6, tail=STIFF), dict(BASE, sh=(-13, -85), head=(-48, -64, .02), p1=(-23, 0), blk=(47, -37, .03), tail=((14, -40), (19, -56), (30, -61), (39, -52), (48, -54))))
def heavy(i):
    f = idle(0) if i == 0 else figure(**HV[i])
    if i == 4: dust(f, CX + 24, GROUND - 1, 9, 40, 1.1, 3, SNOW); sparks(f, [(CX + 10 + 8 * k, GROUND - 8 - 6 * (k % 3), 1.3) for k in range(7)], WET)
    if i in (6, 7): x0, y0 = ((-46, -176), (-80, -172))[i - 6]; u, v = X - CX - x0, Y - GROUND - y0; f.glow(np.where((np.abs(u) < 44) & (np.abs(u % 14 - 7) < .8) & (np.abs(v) < 26) & (noise(X * .4, Y * .08 + i, 5) > .42), .5, 0) * (~grow(f.solid)), WET)
    if i == 8:
        x = CX - 98; f.glow(blast(x, GROUND - 5, 74, 1.1, 4, .36) * (~grow(f.solid)), ICE); dust(f, x, GROUND - 1, 15, 84, 1.4, 3, SNOW); sparks(f, [(x + (62 + 9 * (k % 3)) * math.cos(3.3 + k * .24), GROUND - 4 + (56 + 12 * (k % 4)) * math.sin(3.3 + k * .24), 1.5) for k in range(13)], WET)
        for k, (u, h, z) in enumerate(((-66, 34, 7), (-52, 58, 5), (-76, 14, 6), (62, 30, 7), (54, 54, 5), (72, 10, 5))): f.form([(x + u - z, GROUND - h + 2), (x + u - z * .3, GROUND - h - z), (x + u + z, GROUND - h - z * .4), (x + u + z * .6, GROUND - h + z * .8)], ICE, 3, .12)
    if i == 9: dust(f, CX - 98, GROUND - 1, 15, 96, 1.1, 4, SNOW); [f.form([(CX - 98 + u - z, GROUND - h + 2), (CX - 98 + u - z * .3, GROUND - h - z), (CX - 98 + u + z, GROUND - h - z * .4), (CX - 98 + u + z * .6, GROUND - h + z * .8)], ICE, 3, .12) for u, h, z in ((-78, 22, 6), (-62, 48, 5), (70, 20, 6), (64, 44, 5))]
    if i == 10: dust(f, CX - 98, GROUND - 1, 11, 104, .6, 5, SNOW); f.glow(np.where((np.abs(np.hypot(X - CX + 146, Y - GROUND + 88) - 15) < .9) | (np.abs(np.hypot(X - CX + 146, Y - GROUND + 88) - 24) < .8), .6, 0) * (np.abs(np.arctan2(Y - GROUND + 88, X - CX + 146)) > 2.2), EYE)
    if i == 12: dust(f, CX + 34, GROUND - 1, 9, 44, 1., 3, SNOW)
    return f
FLAT = dict(sh=(0, -52), head=(-40, -36, .20), p1=(-24, 0), w1=(-14, -8), e1=(12, -20), p2=(-52, 0), w2=(-42, -8), e2=(-16, -18), arch=6, ears=1., jaw=.0, tongue=0., drool=0., pup=2., brow=1.2, tail=((14, -40), (22, -48), (34, -48), (44, -45), (54, -46)))
CT = steps(BASE, None, dict(sh=(-5, -74), head=(-40, -54, .08), ears=.5, jaw=.15, tongue=.1, arch=3, e1=(4, -32), e2=(-18, -30), drool=0.), dict(sh=(0, -60), head=(-39, -44, .16), ears=1., pup=1.6, jaw=0., tongue=0., arch=5, e1=(12, -24), e2=(-12, -22), tail=DROP, brow=1.2), dict(FLAT, sh=(1, -54), crust=.25), dict(FLAT, crust=.6, eyes=.8), dict(FLAT, crust=.9, eyes=.7), dict(FLAT, crust=1., eyes=.05), dict(FLAT, crust=1., eyes=.8), dict(FLAT, crust=1.05, eyes=1.1, pup=.4), dict(BASE, sh=(-8, -82), head=(-42, -66, -.10), jaw=.9, ears=.9, crust=.35, tail=STIFF, tongue=.3), dict(BASE, sh=(-10, -85), head=(-46, -64, .04), ears=.4, jaw=.5, tail=((14, -40), (19, -56), (30, -61), (39, -52), (48, -54))), None)
def cast(i):
    if i in (0, 11): return idle(0)
    f = figure(**CT[i]); k = {3: .35, 4: .7, 5: .95, 6: 1.05, 7: 1.05, 8: 1.05, 9: .45, 10: .15}.get(i, 0); snow(f, k)
    if 3 <= i <= 8: [f.flat((np.abs(X - CX - 50 + 11.3 * j - 3 * math.sin(j + i)) < .9) & (np.abs(Y - GROUND + 122 - ((j * 37 + i * 15) % 118)) < .9) & ~f.solid, SNOW[3 if j % 2 else 2]) for j in range(14)]
    if 4 <= i <= 8: u = np.hypot((X - CX - 6) / 92, (Y - GROUND) / (92 - 3 * abs(i - 6))); f.glow(np.where((np.abs(u - 1) < .028) & (Y < GROUND) & (noise(X * .14, Y * .14 + i, 4) > .30), .42, 0) * (~grow(f.solid)), WET)
    if i == 9: sparks(f, [(CX - 20 + 60 * math.cos(k * .8), GROUND - 62 + 44 * math.sin(k * .8), 1.4) for k in range(10)], WET); dust(f, CX - 26, GROUND - 1, 9, 52, .8, 4, SNOW)
    return f
def chips(f, k, n=5):
    for j in range(n):
        x, y, z = CX + 30 + 9 * j + (j - 1.2) * 16 * k, GROUND - 74 - 34 * k * (1.2 - k) * (1 + .3 * (j % 2)) + 92 * k * k, 3 + (j * 2) % 3; y = min(GROUND - z * .5, y); f.form([(x - z, y + z * .5), (x - z * .4, y - z), (x + z, y - z * .5), (x + z * .7, y + z * .7)], ICE, 2, .14)
HT = steps(BASE, dict(sh=(2, -91), head=(-28, -80, .30), jaw=1.1, eyes=.2, brow=-.4, ears=1., p1=(-26, -14), w1=(-16, -24), e1=(4, -44), p2=(-46, -8), w2=(-38, -20), e2=(-16, -42), blk=(55, -39, .10), crack=.4, tail=WHIP, arch=4, drool=0.), dict(sh=(8, -92), head=(-19, -86, .44), jaw=1.2, eyes=.1, p1=(-24, -26), w1=(-10, -34), p2=(-44, -20), w2=(-32, -30), blk=(58, -40, .16), arch=8), dict(sh=(1, -86), head=(-32, -68, .10), jaw=.7, eyes=.7, brow=.8, p1=(-18, 0), w1=(-12, -13), e1=(4, -38), p2=(-40, 0), w2=(-34, -14), e2=(-18, -36), blk=(56, -37, .02), arch=3, tail=STIFF, ears=.7), dict(sh=(-5, -83), head=(-39, -61, .04), jaw=.6, brow=1.2, eyes=1., crack=.2, blk=(54, -37, -.03), arch=1, ears=.4), dict(sh=(-8, -85), head=(-43, -64, .02), blk=(52, -37, .03), crack=0., arch=0, ears=0, tail=BASE['tail'], drool=.4), dict(BASE, sh=(-9, -86), blk=(51, -37, .02)), None)
def hurt(i):
    f = idle(0) if i == 6 else figure(**HT[i])
    if i < 5: chips(f, .12 + .24 * i)
    return f
LIE = dict(ice=0., crack=0., drool=0., arch=0., claws=0., ears=.6)
DT = steps(BASE, dict(HT[0]), dict(HT[1]), dict(HT[2], jaw=.5, brow=0., crack=.6), dict(HT[3], crack=1., brow=-.5, eyes=1.1, head=(-38, -66, .1), blk=(53, -37, .03), jaw=.3), dict(LIE, sh=(-8, -84), head=(-40, -66, .06), brow=-.8, eyes=1.1, pup=.5, jaw=.3, p1=(-18, 0), w1=(-13, -13), e1=(-1, -38), p2=(-40, 0), w2=(-35, -14), e2=(-22, -36), hind=((56, -50), (46, -30), (68, -20), (58, 0)), tail=((66, -58), (74, -70), (86, -72), (92, -62), (102, -60)), ham=(24, -26, .4)),
    dict(LIE, sh=(-10, -76), head=(-44, -58, .0), brow=-1., eyes=1.25, pup=2., jaw=.7, tongue=1., p1=(-26, 0), w1=(-20, -12), e1=(-2, -32), p2=(-46, 0), w2=(-40, -13), e2=(-24, -32), hind=((52, -44), (42, -26), (64, -16), (54, 0)), tail=((62, -52), (70, -66), (68, -80), (78, -86), (88, -80)), ham=(-60, -22, 2.4)), dict(LIE, sh=(-14, -58), head=(-52, -47, .06), eyes=.9, pup=2., jaw=.8, tongue=1., p1=(-44, 0), w1=(-32, -9), e1=(-6, -22), p2=(-62, 0), w2=(-52, -10), e2=(-30, -22), hind=((44, -32), (32, -18), (54, -10), (42, 0)), tail=((54, -38), (66, -44), (78, -40), (86, -32), (96, -32)), ham=(-106, -8, 3.4)),
    dict(LIE, sh=(-16, -40), head=(-56, -37, .10), eyes=.6, brow=-.8, jaw=.7, tongue=1., p1=(-70, 0), w1=(-52, -7), e1=(-22, -13), p2=(-82, 0), w2=(-66, -7), e2=(-38, -12), hind=((36, -22), (20, -12), (44, -7), (26, 0)), tail=((48, -24), (62, -22), (76, -12), (88, -8), (100, -6)), ham=(-116, -8, 3.2), ears=.3), dict(eyes=.35, p2=(-86, 0), sh=(-16, -37), head=(-57, -36, .11)), dict(eyes=.05, p2=(-84, 0), sh=(-16, -35), head=(-57, -35, .12), ears=0.))
def death(i):                                                      # the ice lets go at last. It is a pity about the last inch
    f = figure(**DT[min(i, len(DT) - 1)])
    if i in (4, 5, 6, 7):
        k = (.18, .5, .85, 1.1)[i - 4]
        for j in range(11): a = -2.9 + .27 * j; d = 26 + 46 * k * (1 + .3 * (j % 3)); x = CX + 50 + d * math.cos(a) * 1.1; y = GROUND - 34 + d * math.sin(a) * .8 + 74 * k * k; z = 8 - (j * 3) % 5; y = min(GROUND - z * .4, y); f.form([(x - z, y + z * .6), (x - z * .5, y - z * .8), (x + z * .7, y - z), (x + z, y + z * .4)], ICE, 3, .12)
        dust(f, CX + 50, GROUND - 1, 11, 56, (1.3, 1., .6, .4)[i - 4], 4, SNOW)
    if i >= 6: q = min(1., .4 + .15 * (i - 6)); m = ball(CX + 52, GROUND + .8, 60 * q, 4.4)[0] & (Y < GROUND + 3) & ~f.solid; f.ink(m, ICE, .55 + .3 * (noise(X * .09, Y * .8, 4) - .5), .5)
    f.gone = {11: .10, 12: .27, 13: .47, 14: .68, 15: .90, 16: 9}.get(i, 0); return f
CLIPS = dict(idle=(idle, 24), attack=(attack, 10), heavy=(heavy, 14), cast=(cast, 12), hurt=(hurt, 7), death=(death, 17)); STRIKES = dict(attack=[5], heavy=[8]); VOICE, LIGHT, BITS = 'emberhound', EYE, FUR; HEAVY_VOICE = 'emberhound_pounce'
