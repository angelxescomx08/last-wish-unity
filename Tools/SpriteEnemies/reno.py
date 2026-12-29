"""Reno sin Trineo: he took the last bend a little fast. The sleigh stayed in the bend, the harness did not, and he is still late."""
import kit; CANVAS = (330, 184, 200, 156); kit.canvas(*CANVAS)
from kit import *
COAT = ramp('20121f', '47293a', '76484e', 'a4705e', 'cc9c7a', 'eccca2'); WOOL = ramp('564660', '9c8a92', 'd6c8ba', 'f6eedc', 'ffffff'); HORN = ramp('3a2028', '7c4c3c', 'b98458', 'e6be88', 'fbe8bc'); RED = ramp('420a1c', '921c30', 'd63c3c', 'f98264'); GOLD = ramp('5a2c12', 'b86e1c', 'f4b83a', 'ffee9c', 'fffdea'); BLUE = ramp('12305e', '2c72b0', '6cc0e4', 'dcf8ff'); HOOF = ramp('100c18', '2e2836', '5c5468', '948c9c'); WOOD = ramp('2a141a', '643426', 'a4643a', 'd89c5e')
PALETTE = COAT + WOOL + HORN + RED + GOLD + BLUE + HOOF + WOOD
#  b: the barrel (chest, middle, rump); fat: how much air he has inside; hd: head place and turn; f1, f2: knee and hoof of the fore legs (near, far); h1, h2: stifle, hock and hoof behind; sw: how the bells and what hangs swing; ear: 1 up; tie: how tight the rein goes round his feet; sled: the piece of runner that he drags
BASE = dict(b=((-10., -45.), (5., -43.), (20., -46.)), fat=0., hd=(-27., -66., 0.), jaw=.30, eyes=1., look=(-.5, 0.), brow=.4, tongue_=.5, ear=.3, f1=((-15., -22.), (-6., 0.)), f2=((-12., -22.), (-25., 0.)), h1=((17., -31.), (29., -20.), (24., 0.)), h2=((27., -33.), (39., -24.), (36., -7.)), sw=0., tie=1., sled=(45., 0., 0.), bulbs=0, dark=0, watch=0., drop=0., lost=())
def figure(**kw):
    p = dict(BASE); p.update(kw); f = Fig(); G = lambda q: (CX + q[0], min(GROUND + .4, GROUND + q[1])) + tuple(q[2:]); L_ = lambda *L: [G(q) for q in L]; sw = p['sw']
    b0, b1, b2 = p['b']; short = .16 * (noise(X * .55, Y * .8, 4) - .5); hair = lambda q, d: short
    def bell(x, y, r=2.6): f.orb(x, y, r, r, GOLD, .10, line=GOLD[0]); f.flat((np.abs(X - x) < r * .7) & (np.abs(Y - y - r * .35) < .55), GOLD[0])
    def strap(pts, w=1.5, lo=0.): f.limb(pts, (w, w), RED, .12 + lo, n=44, line=RED[0])
    def hoof(q, lo, a=0.):                                         # two toes that open like a snowshoe
        x, y = q; c, s = math.cos(a), math.sin(a); K = lambda *L: [(x + u * c - v * s, min(GROUND + .4, y + u * s + v * c)) + tuple(z) for u, v, *z in L]
        f.form(K((1, -6), (4, -5), (6.6, .4, 1), (0, .4)), HOOF, 2, lo); f.form(K((-3, -6.4), (2, -6), (2, .4, 1), (-7.4, .4, 1), (-6, -3)), HOOF, 2.4, lo + .16); f.form(K((-3.6, -5), (-3.4, -9), (3.6, -9), (4.4, -5), (0, -6.4)), WOOL, 2, lo - .06, line=COAT[1])
    def knee(z, r, lo): f.orb(z[0], z[1], r, r * 1.06, COAT, lo + .06, line=COAT[1])
    def fore(top, J, lo):
        a, k, q = G(top), G(J[0]), G(J[1]); an = math.atan2(q[1] - k[1], q[0] - k[0]) - math.pi / 2; e = (q[0] - 7 * math.cos(an + math.pi / 2), q[1] - 7 * math.sin(an + math.pi / 2)); f.limb([k, ((k[0] + e[0]) / 2, (k[1] + e[1]) / 2), e], (2.9, 2.3, 2.7), COAT, lo - .10, hair, n=24, line=COAT[0]); f.limb([a, ((a[0] + k[0]) / 2 + 1, (a[1] + k[1]) / 2), k], (8, 5, 3.2), COAT, lo, hair, n=30, line=COAT[0]); knee(k, 3.9, lo); hoof(q, lo, an * .8)
        return k, e
    def hind(top, J, lo):
        a, n, c, q = G(top), G(J[0]), G(J[1]), G(J[2]); an = math.atan2(q[1] - c[1], q[0] - c[0]) - math.pi / 2; e = (q[0] - 7 * math.cos(an + math.pi / 2), q[1] - 7 * math.sin(an + math.pi / 2)); f.limb([c, ((c[0] + e[0]) / 2 + .6, (c[1] + e[1]) / 2), e], (3.1, 2.4, 2.8), COAT, lo - .10, hair, n=24, line=COAT[0])
        f.form([(a[0] - 11, a[1] - 5), (a[0] - 2, a[1] - 12), (a[0] + 8, a[1] - 8), (a[0] + 9, a[1] + 1), ((n[0] + c[0]) / 2 + 3, (n[1] + c[1]) / 2 - 2), (c[0] + 3, c[1] - 1), (c[0] - 1, c[1] + 3), ((n[0] + c[0]) / 2 - 2, (n[1] + c[1]) / 2 + 4), (n[0] - 5, n[1] + 2)], COAT, 7, lo, line=COAT[0], add=short); knee(c, 3.6, lo); hoof(q, lo, an * .8); return c, e
    # what is left of the sleigh
    if p['sled'] is not None:
        x, y, r = p['sled']; o = (CX + x, GROUND + y); c, s = math.cos(r), math.sin(r); K = lambda *L: [(o[0] + u * c - v * s, min(GROUND, o[1] + u * s + v * c)) for u, v in L]
        z = G((b2[0] + 4, b2[1] + 6)); f.limb([z, ((z[0] + o[0]) / 2 + 3, max(z[1], o[1]) - 6 - 8 * p['tie']), K((-7, -5))[0]], (1.1, 1.1, 1.1), RED, -.05, n=40, line=RED[0])
        f.limb(K((10, -1.6), (-2, -1.6), (-11, -3), (-14, -10), (-9, -14), (-5, -10)), (2., 2.2, 2.2, 2.1, 1.8, 1.4), GOLD, -.02, n=54); f.slab(K((1, -3), (2, -13), (5.4, -14), (5, -3)), WOOD, .5, .3); f.slab(K((-6, -12), (13, -16.6), (16, -13), (11, -13.2), (12.6, -10), (-6, -8)), WOOD, .66, .2, .2); f.stroke(K((-4, -10.4), (10, -13.8)), WOOD[1], .5)
    kh, eh = hind((b2[0] + 5, b2[1] + 3), p['h2'], -.20); k2, e2 = fore((b0[0] - 3, b0[1] + 7), p['f2'], -.20)
    # tail, barrel
    z = G((b2[0] + 12, b2[1] - 6)); f.form([(z[0] - 4, z[1] - 2), (z[0] + 2, z[1] - 6), (z[0] + 7, z[1] - 4 - sw), (z[0] + 9, z[1] + 3 - sw, 1), (z[0] + 4, z[1] + 5), (z[0] - 2, z[1] + 5)], WOOL, 3, .0, line=COAT[0])
    ft = p['fat']; bm, _, _ = f.limb(L_(b0, b1, b2), (13.4 + 2 * ft, 12.4 + 6 * ft, 12.6 + 3 * ft), COAT, .02, hair, n=50, line=COAT[0]); u, d = (b2[0] - b0[0]), (b2[1] - b0[1]); Ln = math.hypot(u, d) or 1; u, d = u / Ln, d / Ln; at = lambda t, v: G((b0[0] + (b2[0] - b0[0]) * t - d * v, b0[1] + (b2[1] - b0[1]) * t + u * v + (b1[1] - (b0[1] + b2[1]) / 2) * 4 * t * (1 - t)))
    f.ink(ring([at(-.2, 6), at(.2, 6 + 2 * ft), at(.6, 5 + 3 * ft), at(.95, 7), at(1, 16), at(.5, 20 + 6 * ft), at(-.2, 17)]) & bm, WOOL, relief(bm, 9) - .16 + short)          # pale belly
    for k in range(7): z = at(-.02 + .15 * k, 11.6 + 6 * ft * math.sin(math.pi * min(1, .1 + .15 * k))); f.slab([(z[0] - 3, z[1] - 1), (z[0] + 3, z[1] - 1), (z[0] + 1.4, z[1] + 4.4 + (k % 2))], WOOL, .42 - .05 * (k % 2), line=COAT[1])
    c1, e1 = hind((b2[0] - 1, b2[1] + 4), p['h1'], .05); k1, e_1 = fore((b0[0] + 1, b0[1] + 8), p['f1'], .06)
    # girth, trace and the pole, or half of it
    g = [at(.46, -12.8 - 5 * ft), at(.52, -4), at(.52, 5), at(.46, 12.4 + 6 * ft)]; strap(g, 2.4); f.limb([at(.02, 3), at(.5, 2 + 2 * ft), at(1.25, 1)], (1.9, 1.9, 1.7), WOOD, .04, n=36, line=WOOD[0]); z = at(1.25, 1); f.slab([(z[0] - 1, z[1] - 2), (z[0] + 7, z[1] - 4), (z[0] + 3, z[1] - .6), (z[0] + 6, z[1] + 2), (z[0] - 1, z[1] + 2)], WOOD, .9)
    z = g[1]; f.orb(z[0], z[1] + 4, 3.2, 3.2, GOLD, .1, line=RED[0]); f.flat(np.hypot(X - z[0], Y - z[1] - 4) < 1.3, RED[1])
    for v in (-9.4, 9.6): z = at(.5, v + 4 * ft * (1 if v > 0 else -1)); bell(z[0] + sw * .5, z[1], 2.3)
    # the rein: once round, twice round, and nobody is getting out of there
    t = p['tie']
    if t > .05:
        for (a, b, lo) in ((e2, e_1, -.05), (k2, k1, .08)):
            m = ((a[0] + b[0]) / 2, (a[1] + b[1]) / 2); strap([(a[0] - 3.4, a[1] + 1), (m[0], m[1] + 5 * t), (b[0] + 3.4, b[1] - 1)], 1.2, lo)
        for q, o in ((k1, 4), (k1, 7), (e_1, -4), (eh, -3), (eh, -6)): strap([(q[0] - 3, q[1] + o + .8), (q[0] + 3.2, q[1] + o - .8)], 1.1)
        q = at(.05, 10); strap([q, ((q[0] + k1[0]) / 2 + 7 + sw, (q[1] + k1[1]) / 2 + 3), (k1[0] + 3, k1[1] + 4)], 1.2); strap([(e_1[0] + 3, e_1[1] - 4), ((e_1[0] + eh[0]) / 2, min(GROUND - 1.4, max(e_1[1], eh[1]) + 6 * t)), (eh[0] - 3, eh[1] - 3)], 1.2, -.06)
    # neck and its scarf of wool
    hx_, hy_, r = p['hd']; H0 = G((hx_, hy_)); c_, s_ = math.cos(r), math.sin(r); K = lambda *L: [(H0[0] + u * c_ - v * s_, min(GROUND + .4, H0[1] + u * s_ + v * c_)) + tuple(z) for u, v, *z in L]; j = p['jaw']; n0, n2 = at(-.02, -4), K((5, 2))[0]; n1 = ((n0[0] + n2[0]) / 2 + 1.5, (n0[1] + n2[1]) / 2 + 3)
    f.limb([n0, n1, n2], (11.5, 8.6, 7.6), COAT, -.02, hair, n=36, line=COAT[0])
    A, B_ = K((-11, 8))[0], K((8, 5))[0]; w0, w1 = at(-.70, 1), at(-.02, 13); nw = lambda k: (.5 - .5 * math.cos(math.pi * k)); hem = []
    for k in range(9): q = k / 8; x = w0[0] * (1 - q) + w1[0] * q; y = w0[1] * (1 - q) + w1[1] * q + 5 * math.sin(math.pi * q); hem.append((x + (sw * .6 if k % 2 else 0), y + (6 if k % 2 else 0), 1))
    f.form([A, ((A[0] + w0[0]) / 2 - 4, (A[1] + w0[1]) / 2 - 1)] + hem + [((B_[0] + w1[0]) / 2 + 1, (B_[1] + w1[1]) / 2), B_], WOOL, 7, .04, line=COAT[1], add=.26 * (noise(X * .5, Y * .2, 9) - .5))
    q0, q1 = at(-.40, -7), at(.16, -9); m = at(-.14, 7); strap([(q0[0] - 1, q0[1] + 1), (m[0] - 3, m[1]), (q1[0], q1[1])], 2.8)
    for v in (.12, .34, .56, .78): z = curve([(q0[0] - 1, q0[1] + 1), (m[0] - 3, m[1]), q1], v); bell(z[0] + sw * .4, z[1] + 3, 2.6)
    # antlers: far one, head, near one; and everything that has got caught in them
    def horn(M, tines, lo):
        for t_, w in tines: f.limb(K(*t_), (w, w * .8, .7), HORN, lo - .02, n=20, line=HORN[0])
        f.limb(K(*M), (3.3, 2.9, 2.5, 1.9, .8), HORN, lo + .03, lambda q, d: .10 * np.sin(q * 40), n=50, line=HORN[0])
    horn(((-4, -10), (-12, -17), (-17, -26), (-15, -35), (-8, -40)), ((((-7, -13), (-15, -13), (-20, -17)), 1.9), (((-14, -21), (-22, -23), (-26, -29)), 1.9), (((-17, -30), (-23, -34), (-24, -40)), 1.7)), -.12)
    ea = p['ear']; f.form(K((-6, -8), (-10, -13 - 3 * ea), (-18, -14 - 4 * ea, 1), (-15, -9 - 2 * ea), (-8, -5)), COAT, 2, -.1, line=COAT[0])
    J = about((1, 4), -j * .55); M = lambda *L: K(*[J(q) for q in L]); f.form(M((4, 5), (0, 11), (-10, 12.6), (-20, 12.4), (-24, 9), (-20, 6), (-8, 5)), COAT, 4, -.05, line=COAT[0], add=short)
    if j > .12:
        f.flat(ring(K((-23, 6), (-8, 6), (0, 6)) + M((-4, 9), (-20, 9))), RED[0]); f.teeth(M((-22, 8.6))[0], M((-14, 9.6))[0], 3, -2.6, WOOL, .9, 1.); g = p['tongue_']
        if g > .05: f.form(M((-6, 8), (-14, 7), (-21, 9), (-24 - 2 * g, 13 + 4 * g), (-22 - 1 * g, 17 + 8 * g), (-18.6, 15 + 6 * g), (-17, 11), (-9, 11)), RED, 2.4, .22, line=RED[1])
    h = f.form(K((10, 0), (8, -8), (1, -12), (-6, -11), (-11, -7), (-18, -5), (-26, -4), (-31, 0), (-31, 6), (-25, 9.6), (-15, 8), (-6, 9), (3, 9)), COAT, 8, .08, line=COAT[0], add=short)
    f.form(K((-20, -5), (-27, -5), (-32, -1), (-32, 6), (-26, 9.6), (-19, 7.4), (-17, 1)), WOOL, 5, -.02, line=COAT[2]); f.form(K((-26, -5.4), (-32.6, -2.6), (-33.4, 2), (-29, 4), (-24.6, .6)), BLUE, 3, .02, line=COAT[0]); f.flat(ring(K((-31, -2), (-28.6, -3.2), (-28, -2), (-30.6, -.8))), BLUE[3]); f.form(K((-31, 2.6), (-28.4, 3.2), (-29.6, 9.4 + 1.6 * math.cos(r), 1)), BLUE, 1.4, .34)          # frozen, with its icicle
    if j <= .12: f.stroke(K((-29, 7.4), (-20, 7.6), (-12, 6)), COAT[0], .8)
    for e, y, w in ((-12, -8.4, 4.4), (-2.4, -5.4, 5.6)):          # two eyes that have not been in agreement since the bend
        z = K((e, y))[0]; o = p['eyes']
        if o > .12: m = np.hypot(X - z[0], (Y - z[1]) / min(1.1, .3 + .75 * o)) < w; f.part(m, WOOL, .98 - .30 * np.hypot(X - z[0] + 1, Y - z[1] + 1) / w * (Y > z[1] - w * .1), line=COAT[0]); lx, ly = p['look']; q = (z[0] + lx * w * .55, z[1] + ly * w * .55); pr = 1.5 if w > 5 else 1.9; f.flat(m & (np.hypot(X - q[0], Y - q[1]) < pr), COAT[0]); m2 = m & ~(np.hypot(X - z[0], (Y - z[1]) / min(1.1, .3 + .75 * o)) < w - 1) & (Y > z[1]); f.flat(m2, RED[3])
        else: f.stroke(K((e - w * .8, y - 1), (e, y + 1.4), (e + w * .8, y - 1)), COAT[0], 1.)
        b = p['brow'] * 2; k = -1 if e < -6 else 1; f.stroke(K((e - w, y - w * .9 - 1.4 + b * k * .8), (e + w * .9, y - w * .9 - 1.4 - b * k * .8)), COAT[0], 1.5)
    f.form(K((5, -7), (12, -13 - 4 * ea), (22, -13 - 6 * ea, 1), (19, -6 - 3 * ea), (9, -1)), COAT, 3, .08, line=COAT[0], add=short); f.form(K((9, -7), (13, -11 - 3 * ea), (19, -11.6 - 5 * ea), (16, -6.6 - 2 * ea)), WOOL, 2, -.1, line=COAT[1])
    horn(((1, -10), (8, -17), (12, -26), (10, -35), (2, -41)), ((((3, -13), (-3, -17), (-9, -17)), 2.), (((10, -22), (18, -25), (23, -32)), 2.1), (((12, -30), (17, -36), (17, -42)), 1.8)), .06)
    if not p['drop']:
        cd = [(-14, -28), (-9, -22 + sw * .3), (0, -20), (7, -23), (11, -29), (4, -30 + sw * .3), (-3, -35), (-12, -37)]; C = K(*cd); f.limb(C, (.75, .75), HOOF, .5, n=70, line=HOOF[0])
        for k in range(8): z = curve(C, .03 + k * .134); on = (k + p['bulbs']) % 3 != 0 and k * 5 % 8 >= p['dark']; rr = (RED, GOLD, BLUE)[k % 3]; f.orb(z[0], z[1] + 1.6, 1.8, 2., rr, .30 if on else -.2, line=HOOF[0]); [f.glow(np.where(np.hypot(X - z[0], Y - z[1] - 1.6) < 1.3, .8, 0), GOLD) if on and k % 3 == 1 else None]
        z = K((22, -30))[0]; q = (z[0] + 1.4 * sw, z[1] + 9); f.stroke([z, q], HOOF[2], .5, None); f.flat(tube([z, q], (.6, .6), 12)[0], HOOF[2]); f.orb(q[0], q[1] + 2, 4.2, 4.2, RED, .1, line=RED[0]); f.flat(np.hypot(X - q[0] + 1.4, Y - q[1] - .6) < 1, RED[3])
        z = K((-25, -28))[0]; q = (z[0] + 1.8 * sw, z[1] + 9)
    else: z = None
    if z is not None or p['watch']:                                # it was given to him so that he would arrive on time
        if z is None: q = (CX + p['drop'], GROUND - 6.6)
        else: f.flat(tube([z, q], (.6, .6), 12)[0], GOLD[2])
        f.orb(q[0], q[1] + 3, 5.8, 5.8, GOLD, .04, line=GOLD[0]); f.flat(np.hypot(X - q[0], Y - q[1] - 3) < 4.1, WOOL[3]); a = p['watch'] * tau; f.stroke([(q[0], q[1] + 3), (q[0] + 3.4 * math.sin(a), q[1] + 3 - 3.4 * math.cos(a))], RED[2], .55); f.stroke([(q[0], q[1] + 3), (q[0] + 2.2, q[1] + 3)], HOOF[0], .55)
    for x, y, rr in p['lost']: (bell(CX + x, min(GROUND - 2.4, GROUND + y)) if rr == 0 else f.orb(CX + x, min(GROUND - 4, GROUND + y), 4., 4., (0, RED, BLUE)[rr], .1))
    f.p = p; f.nose = K((-33, 1))[0]; return f
VAPOR = ramp('56698c', '93aac6', 'cfdfec', 'ffffff')
def go(dx, dy=0., **kw):                                           # a written pose, carried somewhere else in one piece
    p = {**{k: BASE[k] for k in ('b', 'hd', 'f1', 'f2', 'h1', 'h2', 'sled')}, **kw}
    for k in ('b', 'f1', 'f2', 'h1', 'h2'): p[k] = tuple((x + dx, y + dy) for x, y in p[k])
    p['hd'] = (p['hd'][0] + dx, p['hd'][1] + dy, p['hd'][2]); p['sled'] = (p['sled'][0] + dx, p['sled'][1], p['sled'][2]); return p
def snort(f, k, u, seed=2): x, y = f.nose; f.smoke([(x - 4 - (7 + 5 * j) * u, y + 3 + (j - 1) * 2.4 - 7 * u * u * (j % 2), (1.4 + 3.2 * u) * k * (1 - .16 * j), 1.1) for j in range(3)], VAPOR, seed=seed)
def idle(i):
    t, b, l, l2, l3 = sway(i); pant = math.sin(tau * 3 * t); tap = {5: .5, 6: 1., 7: .2, 8: .6, 9: 1., 10: .2}.get(i, 0.); wat = {15: .5, 16: 1., 17: 1., 18: 1., 19: 1., 20: .5}.get(i, 0.)          # he looks at the time, and it is still late
    f = figure(b=((-10 - .4 * l, -45 - .9 * pant), (5, -43 - .7 * pant), (20 + .3 * l, -46 + .5 * l)), fat=.05 + .05 * pant, hd=(-27 - 1. * l + 1.2 * wat, -66 - 1. * pant + .8 * l2 - 1.4 * wat, .03 * l2 - .03 * pant + .06 * wat), jaw=.30 + .06 * pant + .12 * wat, tongue_=.5 + .22 * math.sin(tau * 3 * t - 1.), ear=.3 + .15 * l2 + .5 * wat, eyes={12: .5, 13: .05, 14: .6}.get(i, 1. + .08 * wat), look=(-.5 + .2 * wat, -.8 * wat), brow=.4 - .9 * wat,
        f1=((-15 - 3 * tap, -22 - 5 * tap), (-6 - 1.5 * tap, -9 * tap)), h2=((27, -33 + .4 * l), (39, -24 + .8 * l2), (36 + .5 * l3, -7 + 1.6 * l2)), sw=1.1 * l3 + .9 * tap, bulbs=i // 8, watch=(i // 2) / 12, sled=(45, 0, 0))
    for s in (1, 9, 17):
        if 0 <= i - s < 5: snort(f, (.7, 1., .95, .75, .45)[i - s], .25 + .2 * (i - s), 2 + s)
    return f
AT = steps(BASE, None, dict(b=((-6, -43), (8, -43), (22, -43)), hd=(-21, -65, .10), jaw=.1, tongue_=0., ear=-.6, brow=1., eyes=.9, look=(-.6, .2), f1=((-14, -23), (-8, -4)), sw=-1.), dict(b=((-1, -48), (11, -44), (23, -39)), hd=(-13, -71, .02), ear=-1., brow=1.3, jaw=.1, f1=((-16, -36), (-9, -23)), f2=((-10, -33), (-21, -21)), h1=((17, -26), (31, -18), (24, 0)), h2=((26, -28), (41, -20), (36, 0)), sw=-2.), dict(b=((4, -56), (14, -47), (23, -37)), hd=(-6, -84, .12), jaw=.75, tongue_=.4, f1=((-13, -52), (-20, -38)), f2=((-6, -46), (-3, -31)), h1=((16, -24), (32, -17), (24, 0)), h2=((26, -26), (42, -19), (36, 0)), sw=-3., look=(-.7, .5)),
    dict(b=((-40, -45), (-26, -46), (-12, -50)), hd=(-57, -47, -.92), jaw=.15, tongue_=0., eyes=1.1, look=(-.7, -.3), f1=((-54, -34), (-66, -24)), f2=((-48, -28), (-60, -12)), h1=((-13, -34), (4, -30), (13, -18)), h2=((-4, -38), (12, -38), (24, -29)), sled=(34, -13, -.35), sw=4., tie=.4), dict(b=((-66, -33), (-54, -42), (-42, -55)), hd=(-83, -36, -1.04), jaw=.22, tongue_=0., f1=((-72, -15), (-60, 0)), f2=((-66, -14), (-50, -3)), h1=((-45, -46), (-31, -54), (-26, -70)), h2=((-36, -50), (-20, -56), (-9, -66)), sled=(4, -34, -1.0), sw=-4., eyes=1.15, tie=.2), dict(b=((-64, -36), (-51, -41), (-38, -46)), hd=(-78, -42, -.66), jaw=.35, tongue_=.1, h1=((-41, -32), (-28, -27), (-30, -13)), h2=((-32, -34), (-18, -30), (-16, -17)), sled=(-1, -9, -.3), sw=2.5, look=(.4, .4), brow=-.4, tie=.7),
    dict(go(-36, -5, f1=((-17, -27), (-10, -9)), f2=((-14, -26), (-27, -7)), h1=((17, -32), (30, -22), (26, -4)), h2=((28, -33), (41, -24), (39, -9))), jaw=.25, look=(-.5, 0.), brow=.8, ear=.2, sw=-2., tie=1., hd=(-62, -72, .08)), dict(go(-14, 2, b=((-11, -41), (4, -41), (20, -45)), hd=(-30, -58, -.14), f1=((-21, -20), (-12, -2)), f2=((-15, -19), (-32, -2))), jaw=.5, tongue_=.6, eyes=1.1, sw=2., brow=-.2), dict(new=1, b=((-12, -44), (3, -42), (18, -46)), hd=(-29, -65, -.03), sw=-1., tongue_=.35))
def attack(i):
    f = idle(0) if i == 0 else figure(**AT[i])
    if i in (1, 2): snort(f, 1.1, .5 + .3 * i, 4)
    if i == 2: dust(f, CX + 30, GROUND - 1, 5, 16, .7, 3, VAPOR)
    if i == 4: dust(f, CX + 10, GROUND - 2, 9, 30, 1., 2, VAPOR)
    if i in (4, 5):
        x0 = CX - (64 if i == 4 else 100)
        for k in range(4): m = tube([(x0 + 52 + 10 * k, GROUND - 66 + 15 * k), (x0 + 84 + 8 * k, GROUND - 67 + 15 * k), (x0 + 124 - 6 * k, GROUND - 60 + 13 * k)], (.3, 1.3, .3))[0]; f.glow(np.where(m & ~f.solid, .7, 0), FROST)
    if i == 5: f.glow(blast(CX - 122, GROUND - 42, 23, 1., 3, 1.1) * (~f.solid), FROST); dust(f, CX - 78, GROUND - 1, 11, 44, 1.1, 3, VAPOR); sparks(f, [(CX - 122 + 31 * math.cos(k * .9 + 1.6), GROUND - 44 + 27 * math.sin(k * .9 + 1.6), 1.2) for k in range(7)], FROST)
    if i == 6: f.glow(blast(CX - 124, GROUND - 40, 20, .34, 5) * (~f.solid), FROST); dust(f, CX - 76, GROUND - 2, 9, 48, .7, 3, VAPOR)
    if i == 8: dust(f, CX - 40, GROUND - 1, 5, 18, .6, 4, VAPOR)
    return f
CT = steps(BASE, None, dict(fat=.35, hd=(-25, -67, .12), jaw=.05, tongue_=0., eyes=.7, brow=.7, ear=-.2, sw=-.6), dict(fat=.75, b=((-9, -47), (6, -46), (21, -47)), hd=(-22, -70, .24), eyes=.5, brow=1.), dict(fat=1.15, b=((-7, -49), (7, -48), (22, -48)), hd=(-19, -73, .34), eyes=.9, brow=1.4, ear=-1., look=(-.6, .3), sw=-1.4), dict(fat=.45, b=((-13, -44), (3, -43), (19, -47)), hd=(-32, -60, -.18), jaw=.55, tongue_=.2, eyes=1.1, sw=2.2, f1=((-18, -22), (-9, 0)), f2=((-15, -21), (-29, 0))), dict(fat=.25, hd=(-33, -59, -.22), jaw=.65, sw=1.2), dict(fat=.12, hd=(-33, -58, -.20), jaw=.6, sw=-1.), dict(fat=.0, hd=(-32, -59, -.16), jaw=.45, sw=.8), dict(fat=-.05, hd=(-30, -61, -.10), jaw=.3, tongue_=.4, eyes=.8, brow=1., sw=-.6), dict(new=1, fat=.1, hd=(-28, -64, -.04), brow=1.1, eyes=.8, sw=.5), dict(new=1, hd=(-27, -65, 0.), brow=.8, ear=.2), None)
def cast(i):
    if i in (0, 11): return idle(0)
    f = figure(**CT[i])
    if 4 <= i <= 9:                                                # a bank of fog with him inside, and the temper lit
        k = (.55, .9, 1., .95, .75, .4)[i - 4]; u = i - 4; x, y = f.nose; o = ~f.solid
        W_ = [(CX - 4 + (50 + 5 * u + 5 * (j % 2)) * math.cos(math.pi + math.pi * j / 10), GROUND - 8 - (20 + 17 * min(u, 3)) * math.sin(math.pi * j / 10) ** .8 + 2.4 * math.sin(i * 1.3 + j * 2) - (u == 5) * 5 * (j % 3), (10 + 4 * (j * 3 % 4) / 3 + 1.2 * u) * k * min(1, .62 + .2 * u) * (1 if 0 < u < 5 else .35 + .85 * ((j * 5) % 3) / 2), .80 + .25 * (j % 3) / 2) for j in range(11)]; f.smoke(W_, VAPOR, seed=6)
        f.glow(np.where(o & ~f.air & (np.min([np.hypot(X - a, Y - b) / (q + 4.5) for a, b, q, _ in W_], 0) < 1) & (Y < GROUND), .34 * k, 0), FROST)
        f.smoke([(x - 5 - 6 * j * min(1, .5 + .2 * u), y + 6 + 5.4 * j * min(1, .4 + .3 * u), (4.5 + 2. * j) * k, 1.15) for j in range(5)], VAPOR, seed=3)
        if u in (0, 1, 2): f.glow(jet(x - 1, y + 3, 2.45, 38, 9, i * .13, .05, .9) * o, FROST)
        sparks(f, [(CX - 4 + (52 + 8 * (j % 3)) * math.cos(j * .8 + 3.0), GROUND - 28 - 4 * u - 44 * abs(math.sin(j * .8 + 3.0)), 1.2 if (i + j) % 2 else .8) for j in range(9)], FROST)
    return f
HT = steps(BASE, dict(b=((0, -51), (13, -46), (26, -43)), hd=(-11, -76, .42), jaw=.9, tongue_=.8, eyes=1.15, look=(-.2, -.6), brow=-1., ear=1., f1=((-14, -40), (-24, -29)), f2=((-8, -36), (-14, -20)), h1=((22, -29), (36, -20), (31, 0)), h2=((32, -31), (46, -22), (44, 0)), sw=-4., sled=(56, 0, .1), bulbs=1, dark=8, lost=((-30, -64, 0),)), dict(b=((7, -53), (19, -46), (31, -42)), hd=(-3, -80, .62), f1=((-6, -46), (-18, -40)), f2=((0, -40), (-9, -27)), sw=-6., h1=((27, -28), (41, -20), (36, 0)), h2=((36, -30), (51, -22), (49, 0)), sled=(60, 0, .15), lost=((-44, -70, 0),)), dict(b=((3, -44), (17, -43), (31, -45)), hd=(-14, -63, .08), jaw=.5, tongue_=.6, eyes=1.1, look=(.6, 0.), ear=0., f1=((-6, -22), (8, 0)), f2=((2, -21), (-12, 0)), h1=((28, -31), (40, -20), (36, 0)), h2=((38, -33), (50, -24), (48, -5)), sw=3., bulbs=2, dark=4, sled=(58, 0, 0.), lost=((-54, -38, 0),)), dict(b=((-2, -42), (12, -42), (27, -46)), hd=(-20, -58, -.12), jaw=.25, tongue_=.3, look=(-.5, .2), brow=.8, f1=((-12, -21), (1, 0)), f2=((-4, -20), (-19, 0)), h1=((24, -31), (36, -20), (31, 0)), h2=((34, -33), (46, -24), (43, -6)), sw=-2., dark=0, bulbs=0, sled=(55, 0, 0.), lost=((-64, -2, 0),)), dict(new=1, b=((-7, -44), (8, -42), (23, -46)), hd=(-24, -64, -.05), brow=1.1, f1=((-14, -22), (-4, 0)), f2=((-9, -22), (-23, 0)), h1=((20, -31), (32, -20), (27, 0)), sw=1.2, bulbs=1, sled=(51, 0, 0.), lost=((-74, -2, 0),)), dict(new=1, b=((-9, -45), (6, -43), (21, -46)), hd=(-26, -65, -.02), brow=.8, sw=-.5, sled=(46, 0, 0.)), None)
def hurt(i): return idle(0) if i == 6 else figure(**HT[i])
FLAT = dict(b=((-8., -15.), (8., -15.), (24., -14.)), f1=((-22., -7.), (-38., 0.)), f2=((-18., -9.), (-33., -4.)), h1=((26., -10.), (40., -6.), (50., 0.)), h2=((32., -14.), (46., -10.), (57., -3.)), tie=.25)
DT = steps(BASE, dict(HT[0]), dict(HT[1]), dict(HT[2], dark=2), dict(new=1, b=((-6, -46), (9, -44), (24, -47)), hd=(-24, -70, .14), jaw=.4, tongue_=.5, look=(-.3, -.8), brow=-.9, ear=.8, f1=((-18, -28), (-14, -9)), f2=((-10, -26), (-28, -5)), h1=((22, -30), (35, -23), (34, -6)), dark=2, watch=.92, sw=2.), dict(b=((-14, -36), (2, -39), (18, -45)), hd=(-32, -52, -.30), jaw=.7, look=(-.6, .4), eyes=1.1, f1=((-24, -15), (-10, 0)), f2=((-20, -14), (-32, 0)), h1=((17, -33), (31, -26), (33, -10)), h2=((26, -36), (40, -30), (46, -16)), sw=-3., dark=3), dict(FLAT, b=((-16, -18), (0, -24), (16, -33)), hd=(-38, -27, -.42), h1=((18, -22), (33, -17), (41, -4)), h2=((26, -28), (41, -26), (52, -16)), dark=4, sled=(58, 0, .1), sw=3.), dict(FLAT, hd=(-34, -28, .10), jaw=.35, tongue_=.6, eyes=.8, look=(-.2, -.8), dark=4, sw=-2., sled=(62, 0, 0.)), dict(hd=(-34, -26, .04), eyes=.45, dark=5, sw=1.2, watch=.95, brow=-1.), dict(hd=(-34, -19, -.06), eyes=.2, jaw=.2, tongue_=.4, dark=6, sw=-.8, ear=-.4, watch=.97), dict(hd=(-34, -17, -.06), eyes=.05, dark=7, sw=.4, watch=1., fat=-.1, lost=((-58, -3, 0),)), dict(dark=8, sw=0., lost=((-66, -3, 0),)), dict(lost=((-71, -3, 0),)))
def death(i):
    f = figure(**DT[min(i, len(DT) - 1)])
    if i in (5, 6): dust(f, CX - (30 if i == 5 else 0), GROUND - 1, 9, 30 if i == 5 else 48, .9, 4, VAPOR)
    if i in (8, 9, 10): snort(f, (.8, .6, .4)[i - 8], .4 + .25 * (i - 8), 5)
    f.gone = {11: .10, 12: .27, 13: .47, 14: .68, 15: .90, 16: 9}.get(i, 0); return f
CLIPS = dict(idle=(idle, 24), attack=(attack, 10), cast=(cast, 12), hurt=(hurt, 7), death=(death, 17)); STRIKES = dict(attack=[5]); VOICE, LIGHT, BITS = 'minotaur', FROST, COAT
