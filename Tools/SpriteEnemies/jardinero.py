"""Jardinero Podado: a hedge somebody cut in the shape of a gardener. He took the shears, and now he does the cutting."""
import kit; CANVAS = (292, 160, 172, 138); kit.canvas(*CANVAS)
from kit import *
GREEN = ramp('0c1a1e', '1b3a2c', '2f6234', '55903a', '8fbc48', 'd2e47a'); STRAW = ramp('3a2114', '855224', 'c89038', 'eec868', 'fff0b4'); DENIM = ramp('121a34', '283c68', '4c6a9c', '88a6c8'); RUST = ramp('2a0e16', '6c2220', 'b2442a', 'e67c3c', 'ffbe70'); STEEL = ramp('1a1c2a', '4a5266', '8a94a6', 'ccd6dc', 'ffffff'); BARK = ramp('1e1218', '4c3026', '7e5636', 'b08650'); PETAL = ramp('8c3a78', 'e688b4', 'ffe4ec'); SUN = ramp('6a3208', 'd88a18', 'ffe04c', 'fffcd4'); WATER = ramp('12486a', '2a94c4', '74e0f4', 'ecffff')
PALETTE = GREEN + STRAW + DENIM + RUST + STEEL + BARK + PETAL
LEAVES = [(((i * 37) % 43) - 21, -15 - ((i * 23) % 39), i % 3) for i in range(46)]; TOP = [(((i * 29) % 27) - 14, -56 - ((i * 17) % 19), i % 3) for i in range(15)]
BUDS = ((-15, -47, 3.4), (2, -53, 3.), (15, -44, 3.6), (19, -26, 3.), (-19, -30, 2.8), (9, -18, 2.6), (9, -73, 3.), (10, -62, 3.))
#  hd: head (offset, turn); pv, a, o: pivot of the shears, where they point (3.14 is the heroine) and how open they are; e1, e2: far and near elbow; can: the watering can in his hand (place, tilt) or None, on his back; bloom: how much he has flowered; dry: how much of him is autumn; f1, f2: boots; hat: how it jumps
BASE = dict(x=0., y=0., lean=0., sq=1., wide=1., hd=(0., 0., 0.), pv=(-33., -36.), a=3.62, o=.30, e1=(-24., -40.), e2=(13., -22.), can=None, bloom=0., dry=0., f1=(-11., 0.), f2=(14., 0.), hat=(0., 0., 0.), eyes=.9, brow=.3, t=0., bits=(), limbs=1, shears=1)
def figure(**kw):
    p = dict(BASE); p.update(kw); f = Fig(); at = bend(p['x'], p['y'], p['lean'], p['sq'], p['wide'], tall=62.); P = lambda *L: [at(q) for q in L]; t = p['t']; w = lambda k, a=1.: a * math.sin(tau * (t + k)); G = lambda q: (CX + q[0], min(GROUND + .4, GROUND + q[1]))
    def hedge(pts, n, R, lo, seeds, sd, soft=False):              # clipped foliage: straight where the shears passed, and leaves all the same
        base = ring(pts, 5) if soft else poly(pts); m = base.copy(); k = len(pts); L = [math.hypot(pts[(i + 1) % k][0] - pts[i][0], pts[(i + 1) % k][1] - pts[i][1]) for i in range(k)]; T = sum(L)
        for j in range(n):
            d = T * j / n; i = 0
            while d > L[i] and i < k - 1: d -= L[i]; i += 1
            q = d / max(.1, L[i]); a, b = pts[i], pts[(i + 1) % k]; x, y = a[0] + (b[0] - a[0]) * q, a[1] + (b[1] - a[1]) * q; r = 2. + 1.5 * ((j * 7 + sd) % 5) / 4.; m |= (X - x) ** 2 + (Y - min(y, GROUND - 1)) ** 2 < r * r
        ox, oy = at((0, -30)); f.part(m, GREEN, relief(m, R) + lo + .42 * (noise((X - ox) * .40 + 50 + sd * 9, (Y - oy) * .48 + 50, 9) - .5))
        for u, v, z in seeds:
            x, y = at((u, v)); x, y = int(round(x + w(v * .02, .5))), int(round(y))
            for dx, dy, c in (((0, 0, 4), (1, 0, 4), (1, -1, 5), (0, 1, 1), (1, 1, 1), (2, 0, 1)), ((0, 0, 4), (-1, 0, 4), (-1, -1, 5), (0, 1, 1), (-1, 1, 1)), ((0, 0, 3), (0, -1, 4), (1, 1, 1), (0, 1, 0)))[z]:
                X_, Y_ = x + dx, y + dy
                if 0 <= X_ < W and 0 <= Y_ < H and m[Y_, X_]: f.rgb[Y_, X_] = GREEN[max(0, min(5, c - (1 if lo < -.08 or u > 12 else 0)))]
        return m
    def boot(q, lo):
        x, y = G(q); f.form([(x - 5, y - 16), (x + 5.4, y - 16), (x + 5.6, y - 6), (x + 6.4, y + .4, 1), (x - 11, y + .4, 1), (x - 12.4, y - 3), (x - 9, y - 6.4), (x - 4.6, y - 8)], RUST, 5, lo); f.form([(x - 6, y - 17.6), (x + 6.4, y - 17.6), (x + 6.4, y - 13.6), (x - 6, y - 13.6)], RUST, 2, lo + .14); f.stroke([(x - 11.6, y - 1.4), (x + 6, y - 1.4)], RUST[0], .6); f.stroke([(x - 2.4, y - 12), (x - 2.6, y - 7), (x - 6, y - 5)], RUST[4], .55)
    def branch(S, E, Hh, lo):                                     # arm: a branch that has been obeying orders
        a, e, h = S, G(E), Hh; f.limb([a, ((a[0] + e[0]) / 2, (a[1] + e[1]) / 2 - .6), e, ((e[0] + h[0]) / 2 + .6, (e[1] + h[1]) / 2 + .6), h], (4.2, 3.2, 3.8, 2.8, 2.6), BARK, lo, lambda q, d: .16 * np.sin(q * 34 + d * 3), n=40); q = curve([a, e, h], .62); f.limb([tuple(q), (q[0] + 2, q[1] - 4), (q[0] + 5, q[1] - 5.4)], (1.4, 1., .7), BARK, lo, n=10); f.form([(q[0] + 4, q[1] - 5), (q[0] + 6, q[1] - 9), (q[0] + 10, q[1] - 8), (q[0] + 8, q[1] - 5)], GREEN, 1.6, lo + .22)
    def glove(h, d, lo):
        c, s = math.cos(d), math.sin(d); q = lambda k, z: (h[0] + c * k - s * z, min(GROUND + .3, h[1] + s * k + c * z)); f.form([q(-4.4, -3.6), q(-4, 4), q(0, 4.8), q(4.6, 3.8), q(4.8, -3.4), q(0, -4.4)], STRAW, 3, lo); [f.stroke([q(z, -4), q(z, 1)], STRAW[1], .5) for z in (-2, .4, 2.8)]
    pv = G(p['pv']); a, o = p['a'], p['o']; D = lambda ang, k, z=0.: (pv[0] + math.cos(ang) * k - math.sin(ang) * z, min(GROUND + .4, pv[1] + math.sin(ang) * k + math.cos(ang) * z)); up, dn = a + o, a - o                                     # up: the blade that comes from above
    H1, H2 = D(dn + math.pi, 25), D(up + math.pi, 25)             # each hand goes on the other blade's handle
    if math.cos(a) < 0 and H1[1] > H2[1]: H1, H2 = H2, H1
    def blade(ang, sg, lo):
        f.form([D(ang, -3, -2.6), D(ang, -3, 2.6), D(ang, 6, 4.6 if sg > 0 else 3.4), D(ang, 22, 3.4 if sg > 0 else 2.6), D(ang, 38, 0) + (1,), D(ang, 22, -2.6 if sg > 0 else -3.4), D(ang, 6, -3.4 if sg > 0 else -4.6)], STEEL, 3, lo); f.stroke([D(ang, 3, -2.4 * sg), D(ang, 20, -1.8 * sg), D(ang, 35, 0)], STEEL[4], .6); f.stroke([D(ang, 4, 2 * sg), D(ang, 18, 1.4 * sg)], STEEL[1], .5)
        f.limb([D(ang + math.pi, 2), D(ang + math.pi, 12, .8 * sg), D(ang + math.pi, 28, 0)], (2., 2.1, 2.7), BARK, lo + .1, n=24)
    def tool(): blade(dn, -1, -.12); blade(up, 1, .10); f.orb(pv[0], pv[1], 3., 3., STEEL, .16); f.flat(np.hypot(X - pv[0], Y - pv[1]) < .9, STEEL[0])
    def can(q, r, lo=0.):                                         # the watering can, older than the cemetery
        x, y = q; c, s = math.cos(r), math.sin(r); B = lambda *L: [(x + u * c - v * s, min(GROUND + .3, y + u * s + v * c)) + tuple(z) for u, v, *z in L]
        f.limb(B((7, -5), (14, -7), (14, 4), (8, 5)), (1.5, 1.4, 1.5), STEEL, lo - .1, n=20); f.limb(B((-6, 4), (-13, -1), (-19, -8)), (2.5, 1.9, 1.6), STEEL, lo, n=20); f.form(B((-17, -11, 1), (-22.6, -5, 1), (-20.6, -4), (-16, -9)), STEEL, 2, lo + .12); f.form(B((-7.4, -7, 1), (7.4, -7, 1), (8.4, 7.4, 1), (0, 8.4), (-8.4, 7.4, 1)), STEEL, 5, lo); f.form(B((-7.6, -7), (0, -9.4), (7.6, -7), (0, -5)), STEEL, 1, -.4); f.stroke(B((-7.8, 2), (0, 3), (7.8, 2)), STEEL[1], .55); q = B((2, -1))[0]; f.flat((np.hypot((X - q[0]) / 1.4, Y - q[1]) < 1.6) & (noise(X * .9, Y * .9, 3) > .4), RUST[2]); return B((-20.6, -8))[0], B((12, -1))[0]
    if not p['can'] and p['limbs']: z = at((25, -28)); can((z[0] + w(.2, .6), z[1] + w(.3, .4)), .34 + w(.25, .05), -.12)
    if p['limbs']: boot(p['f2'], -.16)
    boot(p['f1'], .02); boot(p['f2'], -.16) if not p['limbs'] else None
    g = p['bloom']
    # body: a cube of box tree, with the corners still sharp
    hedge(P((-21, -51), (-8, -54), (8, -54), (22, -51), (24, -36), (23, -15), (10, -12), (-8, -12), (-21, -15), (-22, -34)), 40, 9, .0, LEAVES, 1)
    f.stroke(P((22, -46), (18, -44), (17, -30), (19, -18)), GREEN[0], .7)
    # apron and what he keeps in it
    f.stroke(P((-13, -45), (-9, -51), (-6, -54)), DENIM[2], 1.7); f.stroke(P((6, -45), (8, -50), (6, -54)), DENIM[1], 1.7)
    m = f.form(P((-14, -45, 1), (7, -45.6, 1), (8, -33), (13, -26), (13, -13), (4, -9), (-8, -9), (-18, -12), (-19, -26), (-14.6, -33)), DENIM, 7, .06, .08); f.stroke(P((-13, -43), (6, -43.6)), DENIM[3], .5); f.stroke(P((-15, -31), (-4, -29.6), (9, -31)), DENIM[0], .8)
    f.limb(P((-1, -27), (0, -33), (1, -37.4)), (1.4, 1.4, 1.6), BARK, .1, n=12); f.form(P((-9, -25), (-11.4, -33), (-8.4, -38, 1), (-5.4, -33), (-6, -25)), STEEL, 2, .04); f.form(P((-14, -28, 1), (6, -28.4, 1), (5, -17), (-4, -15.4), (-13.4, -17)), DENIM, 4, .16); f.stroke(P((-13, -26.4), (5, -26.6)), DENIM[0], .5); f.stroke(P((-4, -27), (-4.2, -17)), DENIM[1], .6); q = P((9, -17))[0]; f.slab([(q[0] - 3, q[1] - 3), (q[0] + 3, q[1] - 3.4), (q[0] + 3, q[1] + 2.6), (q[0] - 2.6, q[1] + 3)], RUST, .5, line=RUST[0])
    # head: a ball, a hollow with eyes in it, a radish and a moustache of ivy
    hx_, hy_ = -5 + p['hd'][0], -63 + p['hd'][1]; hd = about((hx_, hy_), p['hd'][2]); K = lambda *L: P(*[hd((hx_ + q[0], hy_ + q[1]) + tuple(q[2:])) for q in L])
    h = hedge(K((-13, -2), (-10, -9), (0, -12), (10, -9), (14, 0), (11, 8), (2, 11), (-9, 9)), 24, 7, .06, TOP, 3, True)
    for e, wd, sl in ((-7.6, 3., .45), (1.8, 3.6, -.4)):
        q = K((e, -2))[0]; f.flat((np.hypot((X - q[0]) / (wd + 1.7), (Y - q[1]) / 4.4) < 1) & h, GREEN[0]); f.eye(q[0], q[1], wd, 3., SUN, p['eyes'], sl * p['brow'], GREEN[0], look=(-.9, .3), cut=h); f.flat((np.abs(X - q[0] + 1) < .8) & (np.abs(Y - q[1] - .2) < 1.3) & h, GREEN[0]) if p['eyes'] > .4 else None
    for sg, L in ((-1, ((-4, 3), (-9, 2.6), (-15, 5), (-19, 10.6, 1), (-13, 9.4), (-8, 8.6), (-4, 6.6))), (1, ((-3, 3), (3, 2.4), (9, 5), (13, 11, 1), (7, 9.6), (1, 8.6), (-3, 6.6)))): f.form(K(*L), GREEN, 2.4, .26); f.stroke(K(L[0], L[2], L[3][:2]), GREEN[2], .5)
    q = K((-5.4, 1.8))[0]; f.orb(q[0], q[1], 3.8, 3.5, RUST, .12); f.stroke([(q[0] - 3, q[1] + 1), (q[0] - 5.6, q[1] + 2.4)], RUST[2], .55, inside=np.ones((H, W), bool))
    # straw hat, bitten by a goat
    j = p['hat']; z = K((1, -8))[0]; hr = p['hd'][2] + j[2] + p['lean'] * .012; hc, hs = math.cos(hr), math.sin(hr); J = lambda *L: [(z[0] + j[0] + (q[0] - 1) * hc - (q[1] + 8) * hs, min(GROUND + .3, z[1] + j[1] + (q[0] - 1) * hs + (q[1] + 8) * hc)) + tuple(q[2:]) for q in L]          # straw does not bend with him
    f.form(J((-23, -6), (-15, -10), (0, -11.6), (15, -10.6), (26, -5.4), (21, -4), (17, -5.4, 1), (12, -3.4), (0, -5.6), (-12, -4.4), (-19, -3.4)), STRAW, 3, .06); f.form(J((-10, -9.6), (-9, -18), (-3, -22), (5, -21.6), (11, -17), (12, -9), (1, -7.6)), STRAW, 6, .08); f.form(J((-10.4, -9.6), (-10, -13), (1, -11.4), (12, -13), (12.4, -9), (1, -7.4)), RUST, 2, .04)
    for x0, x1 in ((-17, -13), (-6, -5), (8, 9), (18, 14)): f.stroke(J((x0, -5.6), (x1, -9.4)), STRAW[1], .5)
    for x in (-5, 0, 5): f.stroke(J((x, -20), (x * 1.3, -14)), STRAW[2], .5)
    for x, y, x1, y1 in ((-22, -5, -26, -3), (25, -5, 29, -6), (23, -4.4, 27, -1.6)): f.stroke(J((x, y), (x1, y1)), STRAW[2], .5, inside=np.ones((H, W), bool))
    for k, (x, y, r) in enumerate(BUDS):                           # what a little water does
        r *= min(1., max(0., g * 1.5 - .06 * k)); q = at((x, y))
        if r > .8: [f.orb(q[0] + math.cos(z * tau / 5 + k) * r * .8, q[1] + math.sin(z * tau / 5 + k) * r * .8, r * .62, r * .62, PETAL, .22, line=PETAL[0]) for z in range(5)]; f.flat(np.hypot(X - q[0], Y - q[1]) < max(.8, r * .38), STRAW[3])
    # arms and shears
    if p['limbs']:
        s1, s2 = at((-17, -44)), at((15, -44))
        if p['shears']: tool()
        branch(s1, p['e1'], H1, -.06); glove(H1, a, .02); q = at((-18, -45)); hedge([(q[0] + u, q[1] + v) for u, v in ((-6, -3), (0, -6), (6, -2), (4, 4), (-3, 5))], 9, 4, .02, (), 2, True)
        if p['can']: spout, hh = can(G(p['can'][:2]), p['can'][2]); f.spout = spout
        else: hh = H2
        branch(s2, p['e2'], hh, .04); glove(hh, a if not p['can'] else 1.4, .10); hedge([(s2[0] + u, s2[1] + v) for u, v in ((-7, -2), (-3, -7), (4, -7), (8, -1), (5, 5), (-3, 6))], 11, 5, .08, (), 4, True)
    elif p['shears']: tool()
    if p['dry'] > 0:                                               # autumn, that comes from outside in
        old = np.array(GREEN, np.uint8); ox, oy = at((0, -30)); n = noise((X - ox) * .24 + 30, (Y - oy) * .24 + 30, 5) * .8 + .2 * BAYER < p['dry'] * 1.1
        for c, z in zip(GREEN, (0, 1, 1, 2, 3, 4)): f.rgb[f.solid & n & (f.rgb == np.array(c, np.uint8)).all(-1)] = RUST[z]
    for x, y, k in p['bits']: x, y = CX + x, min(GROUND - 1, GROUND + y); r = k * 1.3; f.form([(x - 2.8 * math.cos(r), y - 2.8 * math.sin(r) * .7), (x + 1.4 * math.sin(r), y - 1.5), (x + 2.8 * math.cos(r), y + 2.8 * math.sin(r) * .7), (x - 1.4 * math.sin(r), y + 1.5)], GREEN if p['dry'] < .3 else RUST, 1.6, .22)
    f.p = p; f.D = D; return f
def pour(f, i, k=1.):                                               # out of the rose, onto the hat, and down the brim
    x0, y0 = f.spout; hot = np.zeros((H, W)); top = GROUND - 80
    for n in range(9):
        q = (n * .37 + i * .29) % 1; x, y = x0 - 4 + (n % 5) * 1.7 - 2.4 * q, y0 + 2 + (top - y0 - 2) * q; hot = np.maximum(hot, np.where((np.abs(X - x) < .7) & (np.abs(Y - y) < 2.6), .9 * k, 0))
    for n in range(14):
        sd = -1 if n % 2 else 1; q = (n * .23 + i * .21) % 1; x = CX - 4 + sd * (22 + 5 * q + n % 3) + f.p['x']; y = GROUND - 66 + 62 * q * q + 4 * q; hot = np.maximum(hot, np.where((np.abs(X - x) < .7) & (np.abs(Y - y) < 1.2 + 2 * q), (.88 - .25 * q) * k, 0))
    for n in range(7): a = -.35 - n * .42; hot = np.maximum(hot, np.where(np.hypot(X - CX + 4 - (13 + 3 * (i + n) % 5) * math.cos(a), Y - top - 1 - (5 + (i * 3 + n * 2) % 6) * math.sin(a)) < .9, .9 * k, 0))
    f.glow(hot, WATER)
def idle(i):
    t, b, l, l2, l3 = sway(i); snip = {5: .22, 6: .04, 7: .20, 8: .34, 9: .16, 10: .04, 11: .22}.get(i, .30 + .03 * l2); d = (i - 10) % 24
    return figure(t=t, sq=1 + .016 * b, wide=1 - .010 * b, lean=.9 * l, hd=(.6 * l2 - (1 if 5 <= i <= 11 else 0), .4 * l3, .03 * l2 + (.05 if 5 <= i <= 11 else 0)), pv=(-33 - .5 * l2, -36 - .8 * l2), a=3.62 + .03 * l3, o=snip, e1=(-24 + .3 * l, -40 - .5 * l2), e2=(13 + .4 * l, -22 - .5 * l), hat=(.4 * l3, -.3 * l2, .02 * l3), eyes={15: .5, 16: .08, 17: .6}.get(i, .9), brow=.3 + (.5 if 5 <= i <= 11 else 0), bits=((-58 + 3 * math.sin(d * .8), -50 + 3.6 * d, d * .5),) if 0 <= d <= 13 else ())
AT = steps(BASE, None, dict(x=3, lean=4, sq=.97, hd=(0, 1, .05), pv=(-29, -37), a=3.55, o=.46, e1=(-19, -36), e2=(17, -20), brow=.8, hat=(0, 0, .04), t=.1), dict(x=6, lean=8, sq=.94, wide=1.03, hd=(0, 1, .10), pv=(-24, -40), a=3.46, o=.66, e1=(-11, -34), e2=(25, -22), brow=1.1, hat=(0, 1, .06), t=.2), dict(x=9, lean=12, sq=.90, wide=1.05, hd=(-1, 2, .14), pv=(-28, -34), a=3.36, o=.86, e1=(-14, -32), e2=(33, -24), brow=1.4, eyes=1.05, hat=(0, 1, .08), t=.3),
    dict(x=-22, y=6, lean=-10, sq=1.04, wide=.98, hd=(-1, 0, -.08), pv=(-73, -46), a=3.22, o=.80, e1=(-56, -52), e2=(-18, -38), f1=(-40, -5), f2=(4, -2), hat=(5, -4, .16), t=.4, bits=((4, -30, 1.), (16, -44, 2.))), dict(x=-32, y=0, lean=-18, sq=.94, wide=1.04, hd=(-2, 1, -.10), pv=(-90, -43), a=3.14, o=.03, e1=(-74, -48), e2=(-36, -34), f1=(-54, 0), f2=(2, -3), hat=(7, -8, .24), t=.5, bits=((-8, -20, 1.4), (10, -40, 2.6), (-18, -62, 3.4), (22, -14, .6))), dict(x=-31, lean=-15, pv=(-88, -41), a=3.12, o=.05, e1=(-73, -45), hat=(3, -2, .08), f2=(2, 0), t=.6, bits=((-4, -8, 2.), (16, -22, 3.2), (-24, -44, 4.), (28, -2, 1.))),
    dict(x=-21, lean=-5, sq=.96, wide=1.02, hd=(-1, 1, 0.), pv=(-63, -37), a=3.36, o=.24, e1=(-51, -42), e2=(-14, -26), f1=(-36, 0), f2=(4, 0), hat=(1, 1, 0.), brow=.8, eyes=.9, t=.7, bits=((22, -8, 4.), (-30, -20, 5.))), dict(x=-10, lean=1, sq=.98, wide=1., hd=(0, 1, .03), pv=(-45, -36), a=3.54, o=.40, e1=(-35, -40), e2=(3, -23), f1=(-22, 0), f2=(9, 0), hat=(0, 0, .02), brow=.5, t=.8, bits=((-34, -3, 6.),)), dict(x=-2, lean=.5, sq=1., hd=(0, 0, 0), pv=(-35, -36), a=3.60, o=.26, e1=(-26, -40), e2=(11, -22), f1=BASE['f1'], f2=BASE['f2'], hat=(0, 0, 0), brow=.3, t=.9, bits=()))
def attack(i):
    f = idle(0) if i == 0 else figure(**AT[i])
    if i == 5:                                                     # a clean cut: two arcs that meet
        eyes_ = f.lit.copy()
        for sg in (-1, 1): sweep(f, CX - 98, GROUND - 43 - sg * 26, 30, math.pi / 2 * sg + sg * (-1.3), math.pi / 2 * sg + sg * 1.25, 8, 1.)
        f.lit = f.lit & ~f.solid | eyes_
        f.glow(np.clip(1.25 - np.abs(Y - GROUND + 43) / (2.6 * np.clip(1 - np.abs(X - CX + 122) / 34, .01, 1)), 0, 1) * (np.abs(X - CX + 122) < 34), STEELARC); f.glow(blast(CX - 126, GROUND - 43, 11, .95, 4), STEELARC)
    if i == 6: f.glow(np.clip(1.1 - np.abs(Y - GROUND + 42) / (1.3 * np.clip(1 - np.abs(X - CX + 124) / 30, .01, 1)), 0, .7) * (np.abs(X - CX + 124) < 30), STEELARC); dust(f, CX - 100, GROUND - 1, 5, 14, .7, 2)
    return f
CT = steps(BASE, None, dict(pv=(-35, -30), a=2.5, o=.10, e1=(-30, -46), e2=(22, -26), hd=(1, 1, .06), brow=0., t=.08), dict(pv=(-39, -35), a=1.88, o=.0, e1=(-34, -44), can=(33, -34, .12), e2=(28, -34), hd=(1, 1, .10), sq=.97, t=.16), dict(can=(35, -70, -.05), e2=(36, -52), hd=(1, 1, .02), sq=.95, wide=1.03, eyes=.7, t=.25), dict(can=(20, -99, -.62), e2=(38, -70), sq=.95, hd=(0, 1, -.04), eyes=.12, brow=-.6, bloom=.1, t=.33), dict(can=(19, -101, -.74), sq=1., wide=1.03, bloom=.38, t=.42), dict(can=(20, -103, -.70), sq=1.06, bloom=.66, t=.5), dict(can=(19, -105, -.76), sq=1.10, wide=1.05, bloom=.9, eyes=.3, t=.58), dict(can=(22, -103, -.60), sq=1.12, wide=1.06, bloom=1., eyes=1., brow=0., t=.67), dict(can=(34, -66, 0.), e2=(36, -50), sq=1.07, wide=1.03, hd=(0, 0, .04), t=.75), dict(can=None, pv=(-34, -33), a=3.0, o=.12, e1=(-26, -42), e2=(16, -24), sq=1.02, wide=1.01, bloom=.45, eyes=.9, brow=.2, t=.86), None)
def cast(i):
    if i in (0, 11): return idle(0)
    f = figure(**CT[i])
    if 4 <= i <= 8:
        pour(f, i, 1. if i < 8 else .75); f.glow(np.where((np.hypot((X - CX + 2) / (30 + 4 * (i % 2)), (Y - GROUND + 1.) / 3.2) < 1) & (noise(X * .4, Y * .9 + i, 3) > .42), .62, 0) * (~f.solid), WATER)
        sparks(f, [(CX - 2 + 40 * math.cos(j * 1.7 + i * .2), GROUND - 34 - 36 * math.sin(j * 2.3 + i * .3), 1.2 if (i + j) % 3 == 0 else .7) for j in range(9)], WATER)
    return f
HT = steps(BASE, dict(x=7, lean=13, sq=.97, hd=(2, -1, .26), eyes=.15, brow=-1., pv=(-28, -52), a=3.95, o=.75, e1=(-14, -52), e2=(24, -34), hat=(5, -9, .30), f1=(-10, -3), t=.1, bits=((-34, -58, 1.), (-26, -72, 2.), (-40, -34, 3.), (30, -66, 4.), (-14, -84, 5.))), dict(x=14, lean=18, sq=.94, hd=(4, 0, .40), pv=(-20, -58), a=4.15, o=.95, e1=(-7, -54), e2=(31, -38), hat=(8, -15, .5), f1=(-7, -6), f2=(18, 0), t=.2, bits=((-48, -52, 1.6), (-36, -80, 2.6), (-54, -24, 3.6), (44, -58, 4.6), (-18, -96, 5.6))), dict(x=12, lean=7, sq=.96, hd=(1, 1, .10), eyes=.6, pv=(-21, -40), a=3.75, o=.5, e1=(-12, -42), e2=(26, -26), hat=(2, -6, .12), f1=(-3, 0), t=.35, bits=((-56, -30, 2.2), (-44, -58, 3.2), (-62, -8, 4.2), (50, -34, 5.2), (-24, -70, 6.2))), dict(x=8, lean=1, sq=.97, hd=(0, 1, -.03), eyes=1., brow=1., pv=(-25, -36), a=3.62, o=.14, e1=(-16, -40), e2=(21, -22), hat=(0, 1, -.02), t=.5, bits=((-60, -8, 3.), (-50, -30, 4.), (-64, -1, 5.), (52, -10, 6.), (-30, -40, 7.))), dict(x=4, lean=0, sq=1., hd=(0, 0, 0), pv=(-29, -36), o=.34, e1=(-20, -40), e2=(17, -22), f1=(-8, 0), f2=(16, 0), hat=(0, 0, 0), brow=.8, t=.68, bits=((-54, -6, 4.8), (-34, -14, 7.8))), dict(x=1, pv=(-32, -36), e1=(-23, -40), e2=(14, -22), f1=BASE['f1'], f2=BASE['f2'], brow=.4, eyes=.9, t=.85, bits=()), None)
def hurt(i): return idle(0) if i == 6 else figure(**HT[i])
def fall(k, n=11): return tuple((-28 + a * 6.2 + 7 * math.sin(k * 2.4 + a * 1.9), min(-1., -70 + (a * 17) % 34 + 58 * max(0., k - .09 * (a % 5))), a + k * 5) for a in range(n))
DT = steps(BASE, dict(HT[0]), dict(HT[1]), dict(x=11, lean=5, sq=.98, hd=(0, 0, .04), eyes=1.1, brow=-1., pv=(-23, -36), a=3.4, o=.3, e1=(-13, -40), e2=(24, -24), hat=(1, -3, .06), f1=(-1, 0), f2=(22, 0), dry=.22, t=.3, bits=fall(.1)), dict(x=9, lean=1, hd=(0, 1, -.04), eyes=.9, pv=(-26, -28), a=2.9, o=.1, dry=.42, hat=(0, 0, 0), e1=(-17, -36), e2=(21, -20), t=.4, bits=fall(.3)), dict(x=8, lean=-2, sq=.96, hd=(-1, 2, -.10), eyes=.7, pv=(-29, -21), a=2.55, o=.04, dry=.64, e1=(-20, -31), e2=(16, -16), t=.5, bits=fall(.5)), dict(x=7, sq=.88, lean=-3, hd=(-2, 3, -.14), eyes=.45, pv=(-31, -15), a=2.6, dry=.84, e1=(-22, -25), e2=(12, -13), t=.6, bits=fall(.7)), dict(x=6, sq=.72, wide=1.08, hd=(-2, 5, -.18), eyes=.25, limbs=0, pv=(-44, -5), a=3.14, o=0., dry=1., f1=(-8, 0), f2=(33, 0), hat=(0, -6, -.06), t=.7, bits=fall(.9)), dict(sq=.50, wide=1.18, eyes=.1, hat=(-1, -10, .10), f2=(38, 0), t=.8, bits=fall(1.05)), dict(sq=.33, wide=1.28, eyes=0., hat=(-2, -6, -.10), t=.9, bits=fall(1.2)), dict(sq=.26, wide=1.33, hat=(-2, 2, -.16), t=1., bits=fall(1.4)), dict(sq=.25, hat=(-2, 2, -.14), t=1.1, bits=fall(1.6)))
def death(i):
    f = figure(**DT[min(i, len(DT) - 1)])
    if i in (7, 8): dust(f, CX + 6, GROUND - 1, 9, 36, .9 if i == 7 else .6, 4)
    f.gone = {11: .10, 12: .27, 13: .47, 14: .68, 15: .90, 16: 9}.get(i, 0); return f
CLIPS = dict(idle=(idle, 24), attack=(attack, 10), cast=(cast, 12), hurt=(hurt, 7), death=(death, 17)); STRIKES = dict(attack=[5]); VOICE, LIGHT, BITS = 'mycelid', WATER, GREEN
