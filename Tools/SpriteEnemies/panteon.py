"""Panteón Andante: three generations under one roof, and none of them has paid the rent. It got up one night to look for a better view."""
import kit; CANVAS = (376, 210, 234, 184); kit.canvas(*CANVAS)
from kit import *
STONE = ramp('241624', '573a44', '94685a', 'cb9c74', 'efd0a0', 'fff3d6'); ROOF = ramp('08201f', '17494a', '338075', '76bd9f', 'cdeed0'); MARBLE = ramp('30304a', '6c7088', 'a9aebc', 'dfe2e0', 'ffffff'); DARK = ramp('0b0716', '1c1230', '33214e', '50387a'); EARTH = ramp('160c14', '3a2222', '66402c', '986848'); BONE = ramp('3a2c40', '8c7a74', 'cdbd9c', 'f4ecd0'); GHOUL = ramp('262a3e', '536682', '86a0ae', 'bdd4cc', 'eaf6e6'); DRESS = ramp('2c0a2c', '7a1e50', 'c84470', 'ff96a0'); GOLD = ramp('4a2410', 'a0621c', 'e8b03c', 'fff0a8'); HAIR = ramp('444058', '8c88a0', 'c8c6d0', 'f6f4f0'); RINSE = ramp('2e2048', '5e4684', '9678b8', 'cdb4e2'); LAMP = ramp('26104e', '5c2cb0', 'a464f4', 'deb0ff', 'fff6ff')
PALETTE = STONE + ROOF + MARBLE + DARK + EARTH + BONE + GHOUL + DRESS + GOLD + HAIR + RINSE
#  feet: the four paws, near left, near right, far left, far right (x, lift). sit: it lowers itself to the ground. door: how far it is open (0 shut, 3.14 against the wall), how much it grows towards us. out: how far each of the three leans out; look: where they look; arms: one per head (elbow, hand, turn), or nothing
FEET = ((-36., 0.), (11., 0.), (-13., 3.), (42., 3.))
BASE = dict(x=0., y=0., lean=0., sq=1., wide=1., sit=0., feet=FEET, door=(2.35, 1.), out=(0., 0., 0.), bob=(0., 0., 0.), eyes=(1., 1., 1.), yell=(.1, .1, .1), arms=(None, None, None), dome=(0., 0., 0.), roof=0., lamp=1., key=0., wall=0., crack=0., rub=0., sink=0., t=0., bits=(), folk=1)
def figure(**kw):
    p = dict(BASE); p.update(kw); f = Fig(); at0 = bend(p['x'], p['y'] - 27 * p['sit'] - p['sink'], p['lean'], p['sq'] * .912, p["wide"], 118.); at = lambda q: at0(q); P = lambda *L: [at(q) for q in L]; G = lambda u, v: (CX + p['x'] + u, min(GROUND + .5, GROUND + v)); lp = p['lamp']; fl = lambda k: .5 + .5 * math.sin(tau * (p['t'] * 3 + k))
    # the legs of a bath tub, but of a bath tub that eats
    def paw(hip, ft, lo, sg):
        h = at(hip); e = G(ft[0], -7 - ft[1]); k = ((h[0] + e[0]) / 2 + sg * (3.4 + 7 * p['sit']), (h[1] + e[1]) / 2 - 1); f.limb([(h[0], h[1] - 5), h, k, e], (10., 10.4, 7.6, 6.2), STONE, lo, lambda q, d: .10 * (noise(X * .3, Y * .3, 3) - .5) - .10 * (np.abs(q - .52) < .03), n=44)
        f.stroke([(h[0] - 5, h[1] + 3), (k[0] - 3.6, k[1]), (e[0] - 3, e[1] - 3)], STONE[1], .6); Z = lambda *L: [(e[0] + u, min(GROUND + .5, e[1] + 7 + v)) + tuple(z) for u, v, *z in L]
        f.form(Z((-9, .5), (-10, -5), (-5, -10), (4, -10), (8.6, -5), (8, .5)), STONE, 5, lo + .04)
        for u in (-8, -2.8, 2.6): f.orb(e[0] + u, e[1] + 3.8 , 3.2, 3.4, STONE, lo + .06); f.form(Z((u - 2.2, -2.4), (u + 1, -2.6), (u - 1.6, .6, 1), (u - 3.4, .4)), MARBLE, 1, lo)
    paw((-14, -34), p['feet'][2], -.30, -1); paw((41, -35), p['feet'][3], -.24, 1)
    # what it pulled up when it got up: earth and roots
    f.form(P((-46, -35), (-20, -33), (16, -31), (32, -33), (47, -37), (44, -29), (36, -30), (30, -24), (22, -27), (13, -20), (4, -25), (-4, -19), (-13, -25), (-24, -21), (-32, -27), (-42, -26)), EARTH, 6, -.06, .4, 4)
    for u, v, a, b in ((-26, -24, -29, -14), (-3, -22, 1, -11), (24, -26, 27, -15), (35, -30, 37, -20)): f.limb(P((u, v), ((u + a) / 2 + 2, (v + b) / 2), (a, b)), (1.5, 1.1, .5), EARTH, .08, n=20)
    for a, b in ((-38, -29), (-15, -27), (9, -25), (31, -28)): q = at((a, b)); f.flat(np.hypot(X - q[0], Y - q[1]) < 1.3, BONE[2])
    paw((-34, -33), p['feet'][0], .02, -1); paw((9, -31), p['feet'][1], .02, 1)
    # the side: a wall of drawers with somebody in each
    m = f.slab(P((15, -30), (45, -35), (44, -80), (15, -85)), STONE, .40, .24, .06); f.ink(m & (noise(X * .22, Y * .22, 6) > .62), STONE, .20)
    for i in range(2):
        for j in range(3):
            u0, v0 = 18.6 + 13 * i, -78 + 14.6 * j + .4 * i; k = -1.4 * i * (1 if j < 1 else .3); L = P((u0, v0 + k), (u0 + 10.4, v0 + 1.2 - .8 * j + k), (u0 + 10.4, v0 + 11.4 - 1.4 * j + k), (u0, v0 + 11.6 + k - .2 * j)); f.slab(L, MARBLE, .50 - .12 * i, .2, .2, line=STONE[0]); c = ((L[0][0] + L[1][0]) / 2, (L[0][1] + L[3][1]) / 2 + .4)
            if (i, j) == (1, 1): f.flat(poly([(L[0][0] + 1, L[0][1] + 1), (L[1][0] - 1, L[1][1] + 1), (L[2][0] - 1, L[2][1] - 1), (L[3][0] + 1, L[3][1] - 1)]), DARK[0]); f.eye(c[0], c[1], 3., 1.7, LAMP, p['eyes'][2] * .9, .2, DARK[0])     # one drawer is not quite closed
            else: f.flat((np.abs(X - c[0]) < .8) & (np.abs(Y - c[1] + 1.4) < 2.6), MARBLE[0]); f.flat((np.abs(X - c[0]) < 2) & (np.abs(Y - c[1] + 2) < .7), MARBLE[0]); f.stroke([(c[0] - 2.6, c[1] + 3), (c[0] + 2.6, c[1] + 2.8)], MARBLE[0], .4)
    # the front
    m = f.slab(P((-45, -34), (15, -30), (15, -85), (-43, -80)), STONE, .66, .12, .12); f.ink(m & (noise(X * .16, Y * .2, 5) > .60), STONE, .54); f.ink(m & (noise(X * .3, Y * .3, 12) > .74), STONE, .42)
    for v in (-44, -54, -64, -74): f.stroke(P((-44, v - 1), (14, v + 1.4 * (v + 57) / 27)), STONE[2], .5, m)
    for u, v in ((-40, -49), (-37, -59), (-40, -69), (9, -49), (5, -59), (9, -69), (6, -78)): f.stroke(P((u, v - 4.4), (u, v + 4.4)), STONE[2], .5, m)
    # the hole where they live
    op = ring(P((-31, -34, 1), (-31.4, -66), (-27, -75), (-16, -80), (-5, -76), (0, -67), (0, -32, 1))); f.form(P((-35, -34, 1), (-35.4, -66), (-30, -78), (-16, -84), (-1.6, -79.6), (4, -68), (4, -31.6, 1)), MARBLE, 3, .02); f.part(op, DARK, .1 + .3 * noise(X * .2, Y * .1, 4)); z = at((-14, -50)); f.glow(np.where(op, (.52 - np.hypot((X - z[0]) / 30, (Y - z[1]) / 42) * .44 + .12 * fl(0)) * lp * (1 - p['wall']), 0), LAMP)
    for k in range(7): a = math.pi * (k + .5) / 7; q0, q1 = at((-15.6 - 15.6 * math.cos(a), -66 - 13 * math.sin(a))), at((-15.6 - 19.4 * math.cos(a), -66 - 17.4 * math.sin(a))); f.stroke([q0, q1], MARBLE[1], .5)
    shut = p['door'][0] < .25
    def folk():
        if True:
            o1, o2, o3 = p['out']; b1, b2, b3 = p['bob']; e1, e2, e3 = p['eyes']; y1, y2, y3 = p['yell']
            # great-grandfather: he has been dead the longest and it shows. Beard, night cap
            o = at((-17.6 - o1, -70 + b1)); K = lambda *L: [(o[0] + u, o[1] + v) + tuple(z) for u, v, *z in L]
            f.form(K((1, -10), (8, -9), (13, -2), (16, 5), (12, 6), (8, 1)), DRESS, 3, .0); f.orb(o[0] + 14.4, o[1] + 7, 2.2, 2.2, HAIR, .1)
            h = f.form(K((-6, -7), (0, -9), (6, -7), (8, -1), (6, 4), (1, 7), (-6, 7), (-8, 2), (-8.4, -3)), BONE, 5, .06); f.form(K((-9, -5.6), (-3, -10.4), (4, -11), (9.4, -6), (8.6, -3.6), (2, -7), (-4, -6.6), (-9, -3)), HAIR, 2, .06)
            for u, r_ in ((-5.2, 2.2), (1.4, 2.6)): f.flat(np.hypot(X - o[0] - u, (Y - o[1] - .4) / 1.05) < r_ + .8, BONE[0]); f.eye(o[0] + u, o[1] + .4, r_, r_, LAMP, e1, .5 if u < 0 else -.4, BONE[0], look=(-.7, .2))
            f.flat((np.abs(X - o[0] + 2.4) < .8) & (np.abs(Y - o[1] - 3.6) < .9), BONE[0]); f.form(K((-8, 5), (-3, 4.4), (4, 5), (7, 3), (6, 10 + 2 * y1), (1, 17 + 3 * y1, 1), (-4, 12 + 2 * y1), (-8, 11 + 2 * y1, 1)), HAIR, 3, .08); f.flat(((X - o[0] + 2.2) / 3.) ** 2 + ((Y - o[1] - 6.4 - y1) / (.7 + 2.2 * y1)) ** 2 < 1, BONE[0])
            # grandmother: bun, glasses, lipstick and no patience
            o = at((-8 - o2, -53 + b2)); K = lambda *L: [(o[0] + u, o[1] + v) + tuple(z) for u, v, *z in L]
            f.form(K((-6, 5), (4, 4), (11, 8), (13, 18), (-7, 18)), DRESS, 4, .04); f.orb(o[0] + 5, o[1] - 10.4, 5., 4.6, RINSE, .04)
            h = f.form(K((-7, -6), (0, -9), (7, -6), (9, 0), (6, 6), (0, 9 + y2), (-6, 8 + 1.4 * y2), (-8.6, 3), (-9, -2)), GHOUL, 5, .06); f.form(K((-9, -3, 1), (-7, -9), (0, -11), (7, -8.6), (10, -2), (8, 3, 1), (6, -3), (0, -6.4), (-5, -5.4)), RINSE, 3, .06); f.form(K((-7, -1), (-12.4, 2.6), (-11.6, 5), (-6, 4)), GHOUL, 2, .14)
            f.flat(((X - o[0] + 4.4) / 3.2) ** 2 + ((Y - o[1] - 6.4 - y2 * .8) / (.9 + 2.4 * y2)) ** 2 < 1, DRESS[1]); f.flat(((X - o[0] + 4.4) / 2.2) ** 2 + ((Y - o[1] - 6.4 - y2 * .8) / (.3 + 1.7 * y2)) ** 2 < 1, DARK[0])
            for u, r_ in ((-6., 2.3), (1.8, 2.8)): d = np.hypot(X - o[0] - u, Y - o[1] - .2); f.flat(d < r_ + 1.3, GOLD[2]); f.flat(d < r_ + .4, DARK[0]); f.eye(o[0] + u, o[1] + .2, r_, r_, LAMP, e2, .6 if u < 0 else -.5, DARK[0], look=(-.7, .4))
            # and the little one, who is ninety and has not grown
            o = at((-18.6 - o3, -39.4 + b3)); K = lambda *L: [(o[0] + u, o[1] + v) + tuple(z) for u, v, *z in L]
            h = f.form(K((-6, -5), (0, -7), (6, -5), (8, 0), (5, 5), (-1, 6.4), (-6, 5), (-8, 0)), GHOUL, 4, .10); f.limb(K((1, -6), (2, -10), (-1, -11)), (1.3, 1., .5), HAIR, -.1, n=14); f.form(K((0, -8), (-5, -11, 1), (-4.6, -5.6, 1), (0, -7), (5, -5, 1), (5.4, -11, 1)), DRESS, 1, .14)
            for u, r_ in ((-3.8, 2.5), (2.6, 2.6)): f.flat(np.hypot(X - o[0] - u, Y - o[1] + .4) < r_ + .7, GHOUL[0]); f.eye(o[0] + u, o[1] - .4, r_, r_, LAMP, e3, 0, GHOUL[0], look=(-.7, .4))
            f.flat(((X - o[0] + 1.2) / 2.6) ** 2 + ((Y - o[1] - 3.6) / (.8 + 1.8 * y3)) ** 2 < 1, DARK[0]); f.slab(K((-2.4, 2.6), (-.4, 2.6), (-.4, 4.4), (-2.4, 4.4)), BONE, .9, line=DARK[0])
                # the hands that hold the door frame
            for v, r_ in ((-62, BONE), (-46, GHOUL)):
                for d in range(3): f.limb(P((3.6, v + 2.6 * d), (-.4, v + 2.4 * d - .3), (-2.4, v + 2.6 * d + .5)), (1.6, 1.5, 1.), r_, .08, n=14)
    late = p['door'][0] > 1.6                                      # with the door out of the way they lean out over it; if not, they are behind it
    if p['folk'] and not shut and not late: folk()
    # columns with their capitals
    def column(u, v0, v1, w, lo):
        f.form(P((u - w, v0, 1), (u - w + .8, v1 + 5, 1), (u + w - .8, v1 + 5, 1), (u + w, v0, 1)), MARBLE, 5, lo); [f.stroke(P((u + d, v0 - 1), (u + d * .84, v1 + 6)), MARBLE[1 if d > -1 else 2], .5) for d in (-1.9, .6, 2.8)]
        f.slab(P((u - w - 1.6, v0 + 1), (u - w - 1.6, v0 - 3), (u + w + 1.6, v0 - 3), (u + w + 1.6, v0 + 1)), MARBLE, .72, .2); f.form(P((u - w - 2.6, v1 + 1), (u - w - 2, v1 + 4.6), (u, v1 + 6.4), (u + w + 2, v1 + 4.6), (u + w + 2.6, v1 + 1), (u, v1)), MARBLE, 3, .08); [f.flat(np.hypot(X - at((u + d, v1 + 3.4))[0], Y - at((u + d, v1 + 3.4))[1]) < 1.1, MARBLE[0]) for d in (-w - .4, w + .4)]
    CO = (-40.4, -35, -78, 4.6, .06), (9.6, -31, -82, 5.2, .02); column(*CO[0]); column(*CO[1])
    # plinth
    def plinth():
        f.slab(P((-49, -36.4), (16, -32), (16, -26.6), (-49, -31.4)), STONE, .80, .1, .3); f.slab(P((16, -32), (48, -37), (48, -32), (16, -26.6)), STONE, .40, .2)
    plinth()
    # the lamps at the sides of the door: violet, like everything that burns inside
    def light(u, v): q = at((u, v)); f.slab([(q[0] - 2.6, q[1] - 1), (q[0] + 2.6, q[1] - 1), (q[0] + 1.6, q[1] + 3.4), (q[0] - 1.6, q[1] + 3.4)], GOLD, .5, .3); f.glow(tongue(q[0], q[1] - 1, (8 + 2 * fl(u * .1)) * max(.05, lp), 2.8, -p['lean'] * .2, p['t'] * 2 + u) * min(1, lp * 1.4), LAMP)
    light(-40.6, -58); light(9.4, -57)
    # roof: pediment with the arms of the family, and old copper
    ry = p['roof']; Rf = lambda *L: P(*[(q[0] + ry * .4, q[1] - abs(ry)) + tuple(q[2:]) for q in L])
    f.slab(Rf((-15, -108), (22, -101), (52, -80), (19, -86)), ROOF, .60, .34, .0); m = poly(Rf((-15, -108), (22, -101), (52, -80), (19, -86)))
    for k in range(1, 7): f.stroke(Rf((-15 + 6 * k, -108 + 1.2 * k), (19 + 5.4 * k, -86 + 1.0 * k)), ROOF[1], .55, m)
    for k in (.36, .7): f.stroke(Rf((-15 + 34 * k, -108 + 22 * k), (22 + 30 * k, -101 + 21 * k)), ROOF[1], .5, m)
    for u, v in ((2, -99), (28, -90), (14, -93)): q = Rf((u, v))[0]; f.flat((np.hypot((X - q[0]) / 3, (Y - q[1]) / 1.8) < 1) & m & (BAYER < .7), ROOF[4])
    m = f.slab(Rf((-46, -83), (17, -88), (-15, -106)), STONE, .52, .1, -.1); f.form(Rf((-51, -80.6, 1), (-15.4, -105, 1), (20, -86, 1), (20, -90, 1), (-15.4, -110.4, 1), (-51, -84.6, 1)), MARBLE, 2, .06)
    f.slab(Rf((-50, -80), (20, -85), (20, -90), (-50, -84.4)), MARBLE, .70, .1, .3); f.slab(Rf((20, -85), (52, -79.4), (52, -83.6), (20, -90)), MARBLE, .36, .2); [f.stroke(Rf((u, -81.6 - (u + 50) * .071), (u + 2.4, -81.8 - (u + 50) * .071)), MARBLE[1], .5) for u in range(-46, 18, 6)]
    q = Rf((-15.4, -93.4))[0]; f.form([(q[0] - 3, q[1] - 1), (q[0] - 9, q[1] - 5, 1), (q[0] - 17, q[1] + 3, 1), (q[0] - 9, q[1] + 3.4), (q[0], q[1] + 4), (q[0] + 9, q[1] + 2.4), (q[0] + 17, q[1] + 1, 1), (q[0] + 9, q[1] - 6, 1), (q[0] + 3, q[1] - 1)], MARBLE, 2, .0); f.form([(q[0] - 4.4, q[1] - 5), (q[0], q[1] - 7), (q[0] + 4.4, q[1] - 5), (q[0] + 4.6, q[1]), (q[0] + 2.4, q[1] + 3), (q[0] + 2, q[1] + 5.4), (q[0] - 2, q[1] + 5.6), (q[0] - 2.4, q[1] + 3), (q[0] - 4.6, q[1])], MARBLE, 3, .12)
    for u in (-1.9, 1.9): f.flat(np.hypot(X - q[0] - u, Y - q[1] + 1) < 1.4, DARK[0]); f.glow(np.where(np.hypot(X - q[0] - u, Y - q[1] + 1) < 1., .5 * lp, 0), LAMP)
    # chimney: at home they keep the stove on
    q = Rf((34, -92))[0]; f.slab([(q[0] - 3, q[1] - 13), (q[0] + 3, q[1] - 13), (q[0] + 3, q[1] + 3), (q[0] - 3, q[1] - .6)], STONE, .5, .4); f.slab([(q[0] - 4.4, q[1] - 16), (q[0] + 4.4, q[1] - 16), (q[0] + 4.4, q[1] - 12.6), (q[0] - 4.4, q[1] - 12.6)], STONE, .66, .4); f.chim = (q[0], q[1] - 17)
    # the little tower, its dome and a cross that has seen better days
    def tower():
        dx, dy, dr = p['dome']; dy -= 9 * p['rub']; D_ = about((3, -100), dr, (dx + ry * .4, dy - abs(ry))); tq = D_((3, -98)); tc = at(tq); kq = max(.92, p['sq']); tl = p['lean'] * .011; co, si = math.cos(tl), math.sin(tl); D = lambda *L: [(tc[0] + (D_(q)[0] - tq[0]) * co - (D_(q)[1] - tq[1]) * kq * si, tc[1] + (D_(q)[0] - tq[0]) * si + (D_(q)[1] - tq[1]) * kq * co) + tuple(q[2:]) for q in L]
        f.form(D((-9, -98), (-9, -112, 1), (15, -113, 1), (15, -95, 1), (3, -99)), MARBLE, 6, -.02); g = ring(D((-1.4, -101.4, 1), (-1.6, -107), (2, -110.4), (5.6, -107.2), (5.6, -100.6, 1))); f.flat(grow(g), MARBLE[0]); f.glow(np.where(g, (.60 + .2 * fl(.4)) * lp, 0), LAMP); f.stroke(D((2, -110), (2, -101)), DARK[0], .5, np.ones((H, W), bool)); f.stroke(D((-1, -105.6), (5.4, -105.8)), DARK[0], .5, np.ones((H, W), bool)); [f.stroke(D((u, -111), (u, -99)), MARBLE[1], .6) for u in (-5.4, 9.4)]
        f.form(D((-13, -111, 1), (-11.4, -118), (-6, -124), (3, -127), (12, -124.4), (17.4, -118.4), (19, -112, 1), (3, -109.6)), ROOF, 9, .06, .16, 7); [f.stroke(D((3 + u * 1.5, -110.4), (3 + u * 1.25, -118.6), (3 + u * .2, -126)), ROOF[1], .6) for u in (-7, 0, 7)]; f.stroke(D((-9, -115), (-6, -120), (-1, -124)), ROOF[4], .9)
        f.orb(*D((3, -127.6))[0], 2.2, 2., GOLD, .1); c0 = D_((3, -129)); f.stroke(D((3, -128), (4, -136)), GOLD[2], 1.05, np.ones((H, W), bool)); f.stroke(D((.6, -132.8), (7, -133.6)), GOLD[2], 1.05, np.ones((H, W), bool))
    if not p['rub']: tower()
    # the door: one slab of marble with hinges
    a, k = p['door']; ca, sa = math.cos(a), math.sin(a); W_ = 30.4 * k
    def dpt(u, v):                                                 # u 0 hinge .. 1 free edge, v the height
        s_ = 1 + .20 * sa * u * k; return at((-31 + W_ * u * ca, -55 + (v + 55) * s_ + 3.4 * sa * u * k))
    top = lambda u: -66 - 13 * math.sin(math.pi * min(1, max(0, u))) ** .8; L = [dpt(0, -34 + .4)] + [dpt(u, top(u)) for u in np.linspace(0, 1, 9)] + [dpt(1, -32.6)]; d = f.part; m = poly(L); e = max(1.4, 3.4 * abs(sa)); sh = [(q[0] + (e if ca < 0 else -e) * (1 if abs(ca) > .05 else 0), q[1]) for q in L]
    f.part(poly(sh), MARBLE, np.full((H, W), .16)); f.part(m, MARBLE, (.74 if ca >= 0 else .50) + .10 * (noise(X * .12 + Y * .1, Y * .2, 8) - .5) - .10 * (Y - L[0][1] + 40) / 40)
    for v0, v1 in ((-64, -52), (-48, -37)): f.stroke([dpt(.16, v0), dpt(.84, v0), dpt(.84, v1), dpt(.16, v1), dpt(.16, v0)], MARBLE[1], .55, m)
    f.stroke([dpt(.3, -70), dpt(.42, -58), dpt(.34, -50), dpt(.5, -40)], MARBLE[1], .5, m)
    if abs(ca) > .2:
        q = dpt(.80, -51); f.orb(q[0], q[1], 1.9, 2.1, GOLD, .1)
        if ca > 0: q = dpt(.5, -58); f.flat(np.hypot((X - q[0]) / max(.4, abs(ca)), Y - q[1]) < 3.6, GOLD[1]); f.flat(np.abs(np.hypot((X - q[0]) / max(.4, abs(ca)), Y - q[1] - 3) - 3) < .8, GOLD[3])
        else: q = dpt(.5, -66); f.form([(q[0] - 5, q[1] + 1), (q[0] - 2.6, q[1] - 5), (q[0] + 2.6, q[1] - 5), (q[0] + 5, q[1] + 1), (q[0], q[1] + 2)], EARTH, 2, .1); f.stroke([(q[0] - 6.4, q[1] + 1), (q[0] + 6.4, q[1] + 1)], EARTH[3], .8)       # behind the door, grandfather's hat
    if .01 < p['door'][0] < .5 or p['lamp'] > 1.3:                 # the light that comes out round the edges of a shut door
        g = grow(grow(m)) & ~m; f.glow(np.where(g, .55 + .35 * fl(.7), 0), LAMP)
    # locked: a key as big as a grandchild, and planks
    if p['key']:
        q = dpt(.74, -50); a = p['key'] * math.pi; ck, sk = math.cos(a), math.sin(a); K = lambda *L: [(q[0] + u * ck - v * sk, q[1] + u * sk + v * ck) + tuple(z) for u, v, *z in L]; c1 = K((0, -7))[0]; f.stroke(K((0, 5), (0, -4)), GOLD[2], 1.5, np.ones((H, W), bool)); f.slab(K((0, 1), (4.6, 1), (4.6, 5), (0, 5)), GOLD, .6); r_ = np.hypot(X - c1[0], Y - c1[1]); f.flat((r_ < 5) & (r_ > 2), GOLD[2]); f.flat((r_ < 5) & (r_ > 3.4) & (X - c1[0] + Y - c1[1] < 0), GOLD[3])
    for n_, (v0, v1) in enumerate(((-42, -47), (-61, -55), (-72, -73))):
        if p['wall'] > n_ / 3.:
            L = P((-37, v0 - 3), (5, v1 - 3.4), (5.6, v1 + 3), (-36.4, v0 + 3.4)); f.slab(L, EARTH, .74, .16, .3); f.stroke(P((-34, v0 - .6), (-16, (v0 + v1) / 2 - .8), (3, v1 - .4)), EARTH[1], .5)
            for u in (-33.6, 2): q = at((u, v0 + (v1 - v0) * (u + 37) / 42)); f.flat(np.hypot(X - q[0], Y - q[1]) < 1.3, GOLD[3])
    # cracks
    if p['crack']:
        for L in (((-41, -76), (-38, -66), (-42, -55), (-37, -44), (-40, -34)), ((14, -84), (8, -74), (12, -62), (6, -50), (11, -38)), ((44, -79), (34, -70), (38, -58), (28, -46), (33, -36)), ((-30, -88), (-22, -92), (-14, -86), (-4, -92))): n_ = max(2, int(len(L) * min(1, p['crack']) + .5)); f.stroke(P(*L[:n_]), DARK[0], .55 + .4 * p['crack'])
    # what they reach for you with
    fr = lambda S0, a, b: (P(S0, ((S0[0] + a[0]) / 2, (S0[1] + a[1]) / 2 + 1.4), a, ((a[0] + b[0]) / 2, (a[1] + b[1]) / 2 - .6), b))
    A1, A2, A3 = p['arms']
    if A3:
        ex, ey, wx, wy, ha = A3; L = fr((-20 - p['out'][2], -32), (ex, ey), (wx, wy)); f.limb(L, (3.2, 3., 2.7, 2.3, 2.1), GHOUL, .04, n=50); h_ = L[-1]; f.limb([h_, (h_[0] + 9 * math.cos(ha), h_[1] + 9 * math.sin(ha))], (.9, .9), GOLD, .1, n=14); z = (h_[0] + 12 * math.cos(ha), h_[1] + 12 * math.sin(ha)); f.orb(z[0], z[1], 4.6, 4.6, DRESS, .08); f.flat(np.abs((X - z[0]) * math.cos(ha) + (Y - z[1]) * math.sin(ha)) + 9 * (np.hypot(X - z[0], Y - z[1]) > 4.4) < .9, GOLD[3]); f.orb(h_[0], h_[1], 3., 2.8, GHOUL, .14)
    if A1:
        ex, ey, wx, wy, ha = A1; L = fr((-19 - p['out'][0], -58), (ex, ey), (wx, wy)); f.limb(L[2:], (2.2, 1.6, 2.), BONE, .08, n=40); f.form([(L[0][0], L[0][1] - 4), (L[1][0], L[1][1] - 5), (L[2][0] + 1, L[2][1] - 5.4), ((L[2][0] * .45 + L[3][0] * .55), (L[2][1] * .45 + L[3][1] * .55) - 5.6), ((L[2][0] * .5 + L[3][0] * .5) - 1, (L[2][1] * .5 + L[3][1] * .5) + 6.4, 1), (L[2][0], L[2][1] + 4.4), (L[1][0], L[1][1] + 5), (L[0][0], L[0][1] + 5)], HAIR, 5, .06)
        for u in (.2, .45, .7): q = curve(L[:3] + [L[3]], u * .8); f.stroke([(q[0] - 1, q[1] - 4.6), (q[0] + 1, q[1] + 4.6)], RINSE[1], .8)
        h_ = L[-1]; ca_, sa_ = math.cos(ha), math.sin(ha); Z = lambda *Q: [(h_[0] + u * ca_ - v * sa_, h_[1] + u * sa_ + v * ca_) for u, v in Q]
        for v, l in ((-4.2, 10), (-1.6, 12.6), (1.2, 12), (3.8, 9.6)): f.limb(Z((3, v * .7), (l * .6 + 3, v * 1.3), (l + 3.4, v * 1.5 + 1.4)), (1.6, 1.3, .9), BONE, .12, n=22, line=BONE[0])
        f.limb(Z((1, 3), (3, 7.4), (7, 9.4)), (1.5, 1.3, .8), BONE, .1, n=18, line=BONE[0]); f.form(Z((-2, -3), (3, -4.4), (6, -2), (6, 3), (2, 4.4), (-2, 3)), BONE, 2, .1)
    if A2:
        ex, ey, wx, wy, ha = A2; L = fr((-12 - p['out'][1], -46), (ex, ey), (wx, wy)); f.limb(L, (5.8, 5., 4.4, 4., 4.6), DRESS, .02, lambda q, d: .13 * np.sin(q * 34 + d), n=60); [f.flat(np.hypot(X - q_[0] - (1.6 if j % 2 else -1.4), Y - q_[1] - (1.4 if j % 2 else -1.6)) < 1.05, HAIR[3 if j % 3 else 2]) for j in range(6) for q_ in [curve(L, .1 + .15 * j)]]; h_ = L[-1]; ca_, sa_ = math.cos(ha), math.sin(ha); Z = lambda *Q: [(h_[0] + u * ca_ - v * sa_, h_[1] + u * sa_ + v * ca_) + tuple(z) for u, v, *z in Q]; f.orb(h_[0], h_[1], 5.4, 5.2, HAIR, .1)
        f.form(Z((2, -3.4), (10, -5), (19, -5.6), (25, -3.6), (26, 0), (24, 3.4), (17, 3.4), (9, 2.4), (2, 3)), RINSE, 3, .10); f.stroke(Z((3, 2), (10, 1.4), (18, 2.2), (24, 1.8)), RINSE[0], .7); f.form(Z((13, -6), (17, -10.4), (22, -8.6), (24, -4), (18, -2.6), (13, -3)), DRESS, 3, .12); q = Z((18.6, -10.6))[0]; f.orb(q[0], q[1], 2.6, 2.6, HAIR, .14)          # grandmother's slipper: known and feared
        f.limb(Z((-2, 0), (4, -1.4), (7, 1)), (3.2, 3.2, 2.4), GHOUL, .12, n=20)
        for u in (4, 6.4, 8.6): f.stroke(Z((u, -4), (u + .4, 1)), GHOUL[1], .45)
    if p['folk'] and late: folk(); column(*CO[1]); light(9.4, -57)
    if p['rub']:                                                   # blocks, tiles and a doormat
        for j in range(17):
            u = -58 + 7.4 * j + 3 * math.sin(j * 2.2); hh = (6 + 22 * math.exp(-((u + 2) / 34) ** 2) + 3 * math.sin(j * 1.9)) * p['rub']; s_ = 5.6 + 2.2 * math.sin(j * 1.3); a = .5 * math.sin(j * 3.1); x, y = CX + p['x'] + u, GROUND - max(0, hh - 3); ck, sk = math.cos(a), math.sin(a); r_ = (STONE, MARBLE, STONE, ROOF)[j % 4]
            if p['rub'] > .15 + .02 * j: f.form([(x + c1 * ck - c2 * sk, min(GROUND + .5, y + c1 * sk + c2 * ck), 1) for c1, c2 in ((-s_, -s_ * .8), (s_ * .8, -s_ * .9), (s_, s_ * .7), (-s_ * .9, s_ * .8))], r_, 3, -.02, .2, j)
        tower()
    for x, y, z, k in p['bits']: a = x * .7 + y * .3; ck, sk = math.cos(a), math.sin(a); f.form([(CX + x + c1 * ck - c2 * sk, min(GROUND + .5, GROUND + y + c1 * sk + c2 * ck), 1) for c1, c2 in ((-z, -z * .6), (z, -z * .7), (z * .9, z * .6), (-z * .8, z * .7))], ROOF if k else STONE, 2, .05)
    f.p = p; f.at = at; f.door = m; f.free = dpt(1, -55); return f
def chimney(f, t, k=1.):                                           # somebody is always cooking something
    f.smoke([(f.chim[0] + 1.5 * math.sin(tau * (t + j * .3)) + 13 * q ** 1.4, f.chim[1] - 2 - 30 * q, k * (2.2 + 5.4 * q) * min(1, 3.2 * (1 - q)), .95) for j in range(5) for q in [(t + j / 5) % 1]], seed=3)
def idle(i):
    t, b, l, l2, l3 = sway(i); up = lambda a: max(0., math.sin(tau * 2 * (t - a))) if a <= t < a + .5 else 0.          # it shifts its weight from one foot to another, like somebody who has been queueing for a century
    f = figure(t=t, lean=2.2 * l, sq=1 + .010 * b, feet=((-36., 3.4 * up(.5)), (11., 3.4 * up(0.)), (-13., 3. + 2 * up(0.)), (42., 3. + 2 * up(.5))), door=(2.35 + .10 * l3, 1.), out=(1.2 * l2, .6 * l3, 1. * b), bob=(.7 * l3, .6 * l, 1. * l2), eyes=({4: .4, 5: .08, 6: .5}.get(i, 1.), {13: .4, 14: .08, 15: .5}.get(i, 1.), {20: .4, 21: .08, 22: .5}.get(i, 1.)), yell=(.1, {8: .5, 9: .9, 10: .7, 11: .9, 12: .4}.get(i, .1), {16: .6, 17: 1., 18: .8, 19: .5}.get(i, .1)), dome=(.2 * l2, -.5 * b, .018 * l3), lamp=1. + .10 * math.sin(tau * 3 * t))
    chimney(f, t); return f
def slap(f, x, y, r, seed, k=1., rr=None): f.glow(blast(CX + x, GROUND + y, r, 1.05 * k, seed) * (~f.solid), rr or LAMP); hot = np.zeros((H, W)); an = np.arctan2(Y - GROUND - y, X - CX - x); d = np.hypot(X - CX - x, Y - GROUND - y); f.glow(np.where((np.abs((an / tau * 9 + seed * .37) % 1 - .5) < .20 * (1 - (d / r - .85) / .95)) & (d > r * .85) & (d < r * 1.8), (1.1 - .5 * (d / r - .85)) * k, 0) * (~f.solid), rr or LAMP)
AT = steps(BASE, None,
    dict(x=2, lean=5, sq=.98, door=(1.9, 1.), out=(-1, -1, -1), yell=(.3, .4, .2), dome=(1, 0, .05), feet=((-36, 0), (12, 0), (-13, 3), (43, 3))),
    dict(x=6, lean=9, sq=.95, sit=.10, door=(1.5, 1.), out=(-3, -3, -3), bob=(1, 1, 1), eyes=(1.1, 1.1, 1.1), yell=(.1, .1, .1), dome=(2, 0, .09), lamp=1.2),
    dict(x=9, lean=13, sq=.92, wide=1.03, sit=.22, door=(1.2, 1.), out=(-4, -4, -4), dome=(3, 0, .12), lamp=1.25, feet=((-33, 7), (13, 0), (-12, 3), (44, 3))),
    dict(x=-12, lean=-8, sq=1.03, wide=.98, sit=0., door=(2.85, 1.), out=(7, 5, 7), bob=(-1, 0, 1), yell=(.8, .9, 1.), arms=((-44, -84, -68, -101, 3.6), (-42, -63, -57, -86, 4.3), (-40, -38, -58, -46, 3.8)), dome=(-2, -5, -.08), feet=((-48, 12), (6, 0), (-18, 5), (40, 3)), lamp=1.1),
    dict(x=-27, lean=-17, sq=.93, wide=1.03, sit=.05, door=(3.0, 1.), out=(10, 7, 10), bob=(-1, 0, 2), yell=(1., 1., 1.), arms=((-54, -78, -86, -72, 2.75), (-45, -67, -74, -46, 2.7), (-42, -34, -66, -26, 2.9)), dome=(-3, 1, -.12), roof=0., feet=((-52, 0), (4, 0), (-24, 3), (38, 3))),
    dict(x=-27, lean=-15, sq=.94, arms=((-50, -84, -72, -96, 3.5), (-45, -68, -76, -44, 2.65), (-42, -38, -64, -40, 3.4)), dome=(-3, -2, -.06), out=(9, 8, 9)),
    dict(x=-18, lean=-6, sq=.98, wide=1., door=(2.7, 1.), out=(5, 4, 5), yell=(.5, .6, .4), arms=((-36, -74, -54, -82, 3.4), (-34, -60, -50, -66, 3.7), (-28, -40, -40, -44, 3.5)), dome=(0, 0, .03), feet=((-44, 0), (6, 5), (-20, 3), (39, 4))),
    dict(x=-9, lean=0, sq=1., door=(2.45, 1.), out=(2, 1, 2), yell=(.2, .3, .1), arms=(None, None, None), eyes=(1., 1., 1.), dome=(0, 0, .02), feet=((-39, 4), (10, 0), (-15, 3), (42, 3)), lamp=1.),
    dict(x=-2, lean=1, door=(2.35, 1.), out=(0, 0, 0), bob=(0, 0, 0), yell=(.1, .1, .1), dome=(0, 0, 0.), feet=((-36, 0), (11, 2), (-13, 3), (42, 3))))
def attack(i):
    f = idle(0) if i == 0 else figure(**{**AT[i], 't': i / 10})
    if i == 0: return f
    if i == 5: slap(f, -132, -72, 15, 3); slap(f, -124, -38, 16, 5, 1., DRESS + HAIR[3:]); slap(f, -112, -12, 10, 7, .9); dust(f, CX - 72, GROUND - 1, 7, 24, 1., 2)
    if i == 6: slap(f, -132, -72, 13, 4, .55); slap(f, -126, -38, 14, 6, .8, DRESS + HAIR[3:]); sparks(f, [(CX - 128 + 28 * math.cos(j * 2.3), GROUND - 44 + 40 * math.sin(j * 1.7), 1.2) for j in range(10)], LAMP); dust(f, CX - 72, GROUND - 2, 7, 30, .6, 2)
    chimney(f, i / 10 + .02); return f
HV = steps(BASE, None,
    dict(x=2, lean=2, door=(1.7, 1.), out=(-2, -2, -3), bob=(0, 1, 2), yell=(.6, .8, .1), eyes=(1.1, 1.1, 1.1)),
    dict(x=5, lean=3, sq=.95, sit=.15, door=(.55, 1.), out=(-5, -5, -5), yell=(.1, .1, .1), dome=(0, 1, .03), lamp=1.1),
    dict(x=8, lean=5, sq=.90, wide=1.05, sit=.42, door=(0., 1.), dome=(1, 2, .05), lamp=1.4, folk=0, feet=((-38, 0), (13, 0), (-13, 3), (45, 3))),
    dict(x=10, lean=7, sq=.88, wide=1.06, sit=.5, dome=(-1, 1, -.06), lamp=1.7),
    dict(x=16, y=5, lean=20, sq=1.05, wide=.97, sit=-.12, dome=(4, -5, .14), lamp=1.8, feet=((-30, 24), (18, 20), (-6, 3), (40, 3))),
    dict(x=-8, y=20, lean=6, sq=1.07, wide=.96, sit=-.1, dome=(4, -9, .10), roof=-2., lamp=1.9, feet=((-46, 30), (4, 24), (-10, 17), (46, 13))),
    dict(x=-46, y=18, lean=-15, sq=1.02, wide=.98, sit=0., door=(.9, 1.1), dome=(5, -9, .02), roof=-4., lamp=1.9, feet=((-54, 22), (-4, 18), (-18, 17), (48, 20))),
    dict(x=-62, y=0, lean=-24, sq=.84, wide=1.07, sit=.18, door=(2.72, 1.22), out=(-3, -3, -3), folk=1, eyes=(1.2, 1.2, 1.2), yell=(1., 1., 1.), dome=(-6, 3, -.20), roof=0., lamp=1.2, feet=((-56, 0), (4, 0), (-24, 3), (44, 3))),
    dict(x=-63, lean=-21, sq=.88, door=(2.95, 1.2), out=(8, 6, 8), dome=(-3, -7, -.05), roof=-3., lamp=1.),
    dict(x=-62, lean=-17, sq=.93, wide=1.03, sit=.08, door=(2.75, 1.15), out=(9, 7, 9), bob=(-1, 1, -1), yell=(.8, .7, 1.), dome=(-1, 1, .05), roof=0.),
    dict(x=-46, lean=-5, sq=1., wide=1., sit=0., door=(2.55, 1.08), out=(5, 3, 5), bob=(0, 0, 0), yell=(.4, .5, .5), eyes=(1., 1., 1.), dome=(0, -1, .04), feet=((-46, 7), (10, 0), (-20, 3), (42, 6))),
    dict(x=-27, lean=3, door=(2.45, 1.03), out=(2, 1, 2), yell=(.2, .2, .2), dome=(0, 0, -.02), feet=((-34, 0), (6, 7), (-10, 5), (42, 3))),
    dict(x=-9, lean=-2, door=(2.38, 1.), out=(0, 0, 0), yell=(.1, .1, .1), dome=(0, 0, 0.), feet=((-41, 6), (12, 0), (-14, 3), (41, 5))))
def heavy(i):
    if i == 0: return idle(0)
    f = figure(**{**HV[i], 't': i / 14})
    if i == 3: dust(f, CX + 6, GROUND - 1, 8, 46, .7, 3)
    if i == 6: dust(f, CX + 16, GROUND - 1, 9, 40, 1.1, 5)
    if i == 8:
        x = -146; f.glow(blast(CX + x, GROUND - 56, 38, 1.1, 5, 1.4) * (X > 2) * (~f.solid), LAMP); g = tube([(CX + x + 20, GROUND - 126), (CX + x - 18, GROUND - 58), (CX + x + 16, GROUND - 1)], (.5, 3.6, .5), 60)[0]; f.glow(g * 1. * (X > 2) * (~f.solid), LAMP); an = np.arctan2(Y - GROUND + 56, X - CX - x); d = np.hypot(X - CX - x, Y - GROUND + 56); f.glow(np.where((np.abs((an / tau * 14) % 1 - .5) < .24 * (1 - (d - 34) / (30 + 10 * np.sin(an * 7)))) & (d > 34), .95 - (d - 34) / 80, 0) * (~f.solid) * (Y < GROUND), LAMP); dust(f, CX - 84, GROUND - 1, 13, 74, 1.5, 3)
    if i in (8, 9, 10): f2 = i - 7; bits = [(-128 + (j * 13) % 40 - 6 * f2 * (1 if j % 2 else -1), min(-2, -70 - (j * 17) % 46 - 12 * f2 + 9 * f2 * f2), 3.2 - .3 * (j % 3), j % 2) for j in range(8)]; [f.form([(CX + a + c1, GROUND + b + c2, 1) for c1, c2 in ((-z, -z * .5), (z * .8, -z * .8), (z, z * .5), (-z * .6, z * .8))], ROOF if k else STONE, 2, .05) for a, b, z, k in bits]
    if i == 9: f.glow(blast(CX - 148, GROUND - 60, 27, .6, 8, 1.5) * (X > 2) * (~f.solid), LAMP); dust(f, CX - 86, GROUND - 2, 13, 86, 1.1, 3)
    if i == 10: dust(f, CX - 88, GROUND - 3, 11, 92, .6, 3)
    chimney(f, i / 14, 1.3 if 4 <= i <= 8 else 1.); return f
CT = steps(BASE, None,
    dict(lean=1, out=(1, 3, 2), yell=(.2, 1., .1), bob=(0, -1, 0), door=(2.1, 1.)),
    dict(lean=2, sq=.98, door=(1.35, 1.), out=(-2, -1, -3), yell=(.1, .6, .1), sit=.1),
    dict(lean=1, sq=.97, door=(.6, 1.), out=(-4, -4, -4), sit=.32, dome=(0, 1, .02)),
    dict(lean=0, sq=.95, wide=1.02, door=(0., 1.), sit=.7, folk=0, dome=(0, 2, -.03), lamp=1.2),
    dict(sq=.93, wide=1.04, sit=1., dome=(0, 2, .03), key=.02, lamp=1.2),
    dict(sq=.96, wide=1.02, dome=(0, 0, 0.), key=.5, wall=.3, lamp=1.35), dict(key=1., wall=.6, sq=.97), dict(wall=1., sq=.96, lamp=1.5),
    dict(key=0., wall=.3, sit=.8, sq=.97, lamp=1.2, door=(.45, 1.), folk=1, out=(-5, -5, -5)), dict(wall=0., sit=.3, sq=1.01, wide=1., door=(1.6, 1.), out=(-1, -1, -1), lamp=1., dome=(0, -1, 0.)), None)
def cast(i):
    if i in (0, 11): return idle(0)
    f = figure(**{**CT[i], 't': i / 12})
    if i == 5: dust(f, CX + 2, GROUND - 1, 11, 62, 1., 3)
    k = {5: .5, 6: .8, 7: 1., 8: 1., 9: .5}.get(i, 0)
    if k:                                                          # its own outline, again and again, like the walls of a bigger house
        g = f.solid.copy(); hot = np.zeros((H, W)); ph = (i * 2) % 6
        for d in range(int(22 * k)):
            n = grow(g); n = n if d % 3 else grow(n); e = n & ~g; g = n
            if (d + 6 - ph) % 6 in (0, 1): hot[e] = .92 - .030 * d
        f.glow(np.where(Y < GROUND + 1, hot * (.7 + .3 * k), 0) * (~f.solid), LAMP)
    chimney(f, i / 12, .4 if 5 <= i <= 8 else 1.); return f
def tiles(k, n=9): return tuple((-34 + 11 * j + (j - 4) * 5 * k, min(-2., -96 - (j * 11) % 17 - 34 * k + 34 * k * k), 3.4 - .4 * (j % 3), j % 3 > 0) for j in range(n))
HT = steps(BASE,
    dict(x=8, lean=16, sq=.97, door=(1.3, 1.), out=(3, 3, 3), yell=(1., 1., 1.), eyes=(1.2, .3, 1.2), dome=(3, -11, .28), roof=-3., feet=((-30, 10), (14, 5), (-10, 3), (45, 3)), lamp=.5, bits=tiles(.3, 7)),
    dict(x=14, lean=22, sq=.95, door=(1.0, 1.), dome=(6, -17, .46), roof=-4., feet=((-26, 15), (17, 9), (-8, 4), (48, 3)), lamp=.35, bits=tiles(.7, 7)),
    dict(x=12, lean=8, sq=.94, sit=.12, door=(2.2, 1.), out=(1, 1, 1), yell=(.5, .6, .8), eyes=(.8, .8, .8), dome=(2, -4, .10), roof=0., feet=((-31, 0), (14, 0), (-10, 3), (45, 3)), lamp=.8, bits=tiles(1.2, 7)),
    dict(x=8, lean=-3, sq=.98, sit=0., door=(2.6, 1.), out=(0, 0, 0), yell=(.2, .8, .3), eyes=(1., 1., 1.), dome=(0, 1, -.07), lamp=1., bits=()),
    dict(x=4, lean=2, sq=1., door=(2.25, 1.), yell=(.1, .3, .1), dome=(0, 0, .03), feet=((-34, 3), (12, 0), (-12, 3), (43, 3))), None)
def hurt(i):
    if i == 6: return idle(0)
    f = figure(**{**HT[min(i, 4)], 't': i / 7, **(dict(x=1.5, lean=0, door=(2.33, 1.), dome=(0, 0, 0.), yell=(.1, .1, .1), feet=FEET) if i == 5 else {})}); chimney(f, i / 7, .8); return f
#  the lease is up: knees, walls and roof give way in that order, and the family moves out by the chimney
DT = steps(BASE, dict(HT[0]), dict(HT[1]),
    dict(x=12, lean=6, sq=1., door=(2., 1.), out=(2, 2, 2), yell=(.4, .5, .3), eyes=(1.2, 1.2, 1.2), dome=(1, -3, .08), roof=0., crack=.3, feet=((-34, 0), (15, 0), (-10, 3), (46, 3)), lamp=.8, bits=tiles(1.25, 7)),
    dict(x=10, lean=-5, sq=.98, door=(2.5, 1.), out=(3, 2, 3), bob=(1, 0, -1), yell=(.2, .2, .9), dome=(0, 0, -.06), crack=.6, bits=()),
    dict(x=9, lean=4, sq=.94, wide=1.03, sit=.45, crack=.8, dome=(1, 0, .07), feet=((-42, 0), (17, 0), (-16, 3), (52, 3)), yell=(1., 1., 1.), out=(1, 1, 1)),
    dict(x=8, lean=-3, sq=.87, wide=1.06, sit=1., crack=1., dome=(-1, -4, -.10), feet=((-48, 0), (20, 0), (-20, 2), (57, 2)), rub=.25, lamp=.7, door=(2.7, 1.)),
    dict(x=8, lean=3, sq=.66, wide=1.10, folk=0, dome=(1, -2, .12), rub=.5, lamp=.5, bits=tiles(.5, 8)),
    dict(lean=-2, sq=.42, wide=1.16, dome=(-1, 0, -.12), rub=.75, lamp=.3, bits=tiles(1., 8)),
    dict(lean=1, sq=.25, wide=1.2, dome=(0, 1, -.22), rub=1., lamp=.15, bits=()), dict(sq=.20, dome=(-1, 2, -.26), lamp=.05), dict(lamp=0.))
def ghosts(f, k, i):                                               # three little lights with a suitcase each
    for j, (x, y0, r) in enumerate(((-18, -34, 6.6), (4, -44, 7.4), (26, -30, 5.2))):
        q = k - .13 * j
        if q <= 0: continue
        x_ = CX + 8 + x + 5 * math.sin(i * .9 + j * 2); y = GROUND + y0 - 74 * q; a = min(1., 3 * q) * min(1., max(0, 3.4 * (1.35 - q))); d = np.hypot((X - x_) / r, (Y - y) / (r * 1.05)); w = np.clip((Y - y) / (r * 3.4), 0, 1); b = (Y > y) & (w < 1) & (np.abs(X - x_ - 3 * w * math.sin(i * 1.1 + j) - 2 * np.sin(w * 5 + i)) < r * (1 - w) ** .7); hot = np.where(d < 1, 1.0 - .55 * d, 0); hot = np.maximum(hot, np.where(b, .62 * (1 - w), 0)); e = (np.hypot(X - x_ + r * .42, Y - y + .5) < r * .24) | (np.hypot(X - x_ - r * .26, Y - y + .5) < r * .24) | (np.hypot((X - x_ + r * .05) / 1.3, Y - y - r * .45) < r * .17); hot = np.where(e, 0, hot); f.glow(hot * a * (~f.solid), LAMP)
def death(i):
    f = figure(**{**DT[min(i, len(DT) - 1)], 't': i / 17})
    if i in (5, 6, 7, 8, 9): k = i - 5; dust(f, CX + 8, GROUND - 1, 14, (56, 66, 72, 78, 82)[k], (1., 1.4, 1.5, 1.1, .5)[k], 5)
    if i < 6: chimney(f, i / 17, .8)
    if i >= 7: ghosts(f, (i - 6) / 7., i)
    f.gone = {11: .10, 12: .27, 13: .47, 14: .68, 15: .90, 16: 9}.get(i, 0); return f
CLIPS = dict(idle=(idle, 24), attack=(attack, 10), heavy=(heavy, 14), cast=(cast, 12), hurt=(hurt, 7), death=(death, 17)); STRIKES = dict(attack=[5], heavy=[8]); VOICE, LIGHT, BITS = 'golem', LAMP, STONE
HEAVY_VOICE = 'slagcolossus_stomp'
