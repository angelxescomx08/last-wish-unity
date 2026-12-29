"""Sirena Jubilada: forty years sinking ships, and now her rock, her comb and her mirror. She does not get up, not even to hit you: the rock comes too."""
import kit; CANVAS = (268, 172, 158, 150); kit.canvas(*CANVAS)
from kit import *
SKIN = ramp('3a1830', '7e404a', 'bc7466', 'e4a886', 'fad6b0'); KELP = ramp('161c14', '35441e', '62742a', '9ca63e', 'd8d474'); KOI = ramp('2a2444', '746a8c', 'bcb0ba', 'ece0d4', 'ffffff'); RED = ramp('5a1622', 'ac3c1e', 'ec7c2e', 'ffbc5c'); WOOL = ramp('1e1234', '40286a', '6e4c9c', 'a684cc', 'd8c2ee'); ROCK = ramp('12131e', '2a2f40', '485264', '707e8e', 'a2b0b6'); CORAL = ramp('4c0e2c', 'b02c4c', 'f86e70', 'ffc4ac'); PEARL = ramp('3c3a78', '7a70c8', 'b8a8f4', 'e8dcff', 'ffffff')
PALETTE = SKIN + KELP + KOI + RED + WOOL + ROCK + CORAL + PEARL
#  tilt: how the rock leans, x, y where it is; lean, sq: she on it; head; n1, n2, ca: elbow and wrist of the arm of the comb and where the comb points; m1, m2, ma: the arm of the mirror; tl: her tail from the knees to the fan, fan: turn and opening; hair: how the great bun grows; crab: the tenant
BASE = dict(x=0., y=0., tilt=0., lean=0., sq=1., head=(0., 0., 0.), n1=(36., -61.), n2=(28., -81.), ca=-2.5, m1=(-19., -44.), m2=(-35., -56.), ma=0., tl=((-21., -40.), (-35., -26.), (-36., -12.)), fan=(2.95, 1.), hair=0., wind=0., lids=.7, mouth=0., brow=0., crab=0., shine=0., foam=0., sink=0., rider=0., t=0.)
def tenant(f, x, y, k):                                            # a crab, that pays no rent
    z = 6 * k; [f.limb([(x + u, y - z + 3), (x + u * 1.2, y - z - 2.4)], (.9, .9), CORAL, .1, n=8) for u in (-2, 2)]; f.form([(x - 5.4, y + 1), (x - 5, y - z + 3), (x, y - z + 1), (x + 5, y - z + 3), (x + 5.4, y + 1)], CORAL, 3, .04); [f.orb(x + u * 1.2, y - z - 2.6, 1.5, 1.5, KOI, .3) for u in (-2, 2)]; [f.flat(np.hypot(X - x - u * 1.2 + .5, Y - y + z + 2.6) < .7, ROCK[0]) for u in (-2, 2)]
def note(f, x, y, k, two=False):                                   # hers is an old song: it still goes out in quavers
    x, y = round(x) + .5, round(y) + .5; m = np.hypot((X - x) / 2.3, (Y - y) / 1.7) < 1; m |= (np.abs(X - x - 1.6) < .6) & (Y < y) & (Y > y - 8)
    if two: m |= (np.hypot((X - x - 7) / 2.3, (Y - y + 1) / 1.7) < 1) | (np.abs(X - x - 8.6) < .6) & (Y < y - 1) & (Y > y - 9) | (np.abs(Y - y + 8 + (X - x - 1.6) / 7) < 1.1) & (X > x + 1) & (X < x + 9.2)
    else: m |= (np.abs(Y - y + 7 - (X - x - 1.6) * .8) < .9) & (X > x + 1.4) & (X < x + 4.6)
    f.glow(np.where(m & ~f.solid, k, 0), PEARL)
def figure(**kw):
    p = dict(BASE); p.update(kw); f = Fig(); c, s = math.cos(p['tilt']), math.sin(p['tilt']); T = lambda q: (CX + p['x'] + q[0] * c - q[1] * s, GROUND - p['y'] + q[0] * s + q[1] * c - abs(s) * (30 if s < 0 else 46)) + tuple(q[2:]); Rk = lambda *L: [T(q) for q in L]
    def at(q): h = max(0., -30 - q[1]) / 40; return T((q[0] + p['lean'] * h ** 1.4, -30 + (q[1] + 30) * p['sq'] + abs(p['lean']) * .06 * h * h) + tuple(q[2:]))
    P = lambda *L: [at(q) for q in L]; w_ = p['wind']
    # the rock, that with the years took the shape of an armchair
    m = f.form(Rk((-33, .5, 1), (-37, -7), (-31, -16), (-27, -25), (-12, -28), (8, -28), (21, -31), (25, -46), (27, -61), (36, -68), (46, -62), (50, -45), (49, -28), (53.4, -13), (52.6, .5, 1)), ROCK, 9, .0, .30, 3)
    for L, k in ((((-27, -24), (-19, -16), (-22, -6), (-17, 0)), 0), (((2, -27), (6, -16), (0, -7), (4, 0)), 0), (((25, -44), (33, -38), (31, -26), (38, -16), (36, 0)), 0), (((40, -64), (38, -52), (44, -42)), 1), (((-18, -16), (-6, -13), (4, -16)), 1), (((38, -17), (46, -20), (52, -14)), 1)): f.stroke(Rk(*L), ROCK[k], .9); f.stroke([(x + 1.5, y + .6) for x, y in Rk(*L)], ROCK[3 + (k > 0) * 0], .55)
    for x, y, r_ in ((44, -50, 2.4), (47.4, -44, 2.), (43, -43.6, 1.7), (12, -9, 2.2), (17, -7, 1.8)): q = T((x, y)); f.form([(q[0] - r_, q[1] + r_ * .8), (q[0] - r_ * .5, q[1] - r_), (q[0] + r_ * .5, q[1] - r_), (q[0] + r_, q[1] + r_ * .8)], KOI, 2, -.06); f.flat((np.abs(X - q[0]) < r_ * .36) & (np.abs(Y - q[1] + r_ * .7) < .6), KOI[0])
    for x, y, a in ((24, -7, .5), (29, -5, -.2), (27, -11, .2)): b = about((x, y), a); f.form(Rk(*[b(q) for q in ((x - 2, y + 4), (x - 2.6, y - 1), (x, y - 5), (x + 2.6, y - 1), (x + 2, y + 4))]), WOOL, 2, -.02); f.stroke(Rk(b((x - .8, y + 3)), b((x - .6, y - 3))), WOOL[4], .5)
    q = T((45, -24)); f.form([(q[0] + math.cos(a * tau / 10 - 1.2) * (6.6 if a % 2 == 0 else 2.8), q[1] + math.sin(a * tau / 10 - 1.2) * (6.6 if a % 2 == 0 else 2.8)) for a in range(10)], RED, 3, .06); [f.flat(np.hypot(X - q[0] - math.cos(a * tau / 5 - 1.2) * 3, Y - q[1] - math.sin(a * tau / 5 - 1.2) * 3) < .7, RED[3]) for a in range(5)]
    for x, h, k in ((-31, 8, 0), (-26, 11, 1), (-8, 7, 0), (-4, 10, 1), (48, 9, 0), (53, 7, 1)): q = T((x, 0)); f.limb([q, (q[0] - 1.4 + w_ * .3, q[1] - h * .5), (q[0] + 1 + w_ * .8, q[1] - h)], (1.9, 1.7, .5), KELP, .02 + .1 * k, n=16)
    # far arm, with the mirror
    def hold(a_, e_, w, lo): a_, e, w = at(a_), at(e_), at(w); f.limb([a_, ((a_[0] + e[0]) / 2 + 1, (a_[1] + e[1]) / 2 + 2), e, ((e[0] + w[0]) / 2, (e[1] + w[1]) / 2), w], (6., 6.4, 4.8, 4.2, 3.2), SKIN, lo, n=40); return e, w
    e, w = hold((-8, -57), p['m1'], p['m2'], -.10); a = p['ma'] - .2 + p['tilt']; q = (w[0] + math.sin(a) * 18, w[1] - math.cos(a) * 18); f.limb([(w[0] - math.sin(a) * 5, w[1] + math.cos(a) * 5), (w[0] + math.sin(a) * 9, w[1] - math.cos(a) * 9)], (1.7, 1.9), RED, .1, n=12)
    f.form([(q[0] + math.cos(k * tau / 14) * (9.6 + .9 * (k % 2)) * .86, q[1] + math.sin(k * tau / 14) * (10.6 + .9 * (k % 2))) for k in range(14)], RED, 3, .10); g = ((X - q[0]) / 6.2) ** 2 + ((Y - q[1]) / 8.) ** 2 < 1; f.ink(g, PEARL, .34 + .12 * np.sin((X - q[0]) * .6 + (Y - q[1]) * .5)); f.flat(g & (np.abs(X - q[0] + Y - q[1] + 2.4) < 1.3), PEARL[3]); f.flat(g & (np.abs(X - q[0] + Y - q[1] - 2.4) < .6), PEARL[3])
    if p['shine'] > 0: f.glow(np.where(g, p['shine'] * (1.15 - np.hypot((X - q[0]) / 7, (Y - q[1]) / 9)), 0), PEARL)
    f.orb(w[0], w[1], 4., 3.8, SKIN, -.02); [f.stroke([(w[0] - 3.4, w[1] - 1.8 + 1.9 * k), (w[0] + .6, w[1] - 2 + 1.9 * k)], SKIN[1], .5) for k in range(3)]
    # her tail over the edge, like two old legs: white with the years, and the orange that is left
    K = [at((7, -37)), at((-8, -42))] + [T(z) for z in p['tl']]; e = K[-1]; a, o = p['fan']; a += p['tilt']; yb = GROUND + .6
    f.form([(e[0] + math.cos(a + u * o) * r_, min(yb, e[1] + math.sin(a + u * o) * r_)) + z for u, r_, z in ((2.2, 4, ()), (1.2, 11, ()), (.80, 24, (1,)), (.42, 20, ()), (.0, 15, ()), (-.42, 21, ()), (-.80, 26, (1,)), (-1.2, 12, ()), (-2.2, 4, ()))], RED, 4, .02, add=.24 * np.sin(np.arctan2(Y - e[1], X - e[0]) * 26))
    sc = lambda q, d: .30 * (np.sin(q * 66 + np.cos(d * 3.1) * 2.2) > .1) - .19; wd = (15., 13.6, 11.4, 7.6, 4.4); m, q, d = f.limb(K, wd, KOI, -.04, sc, n=80); g = m & (noise(q * 10 + 3, d * 1.5 + 6, 5) > .47); f.ink(g, RED, tube(K, wd, 60)[1] + .10 + sc(q, d))
    z = curve(K, .30); f.form([(z[0] - 7, z[1] - 9), (z[0] - 3, z[1] - 18, 1), (z[0] + 2, z[1] - 13), (z[0] + 6, z[1] - 17, 1), (z[0] + 8, z[1] - 9)], RED, 3, .06)
    # she: stout, wrapped in wool
    f.form(P((-11, -61), (-17, -50), (-18, -38), (-12, -30), (6, -27), (22, -29), (27, -40), (24, -54), (16, -63), (2, -65)), WOOL, 11, .0, .12, 2)
    for L in (((-13, -56), (-6, -44), (-9, -32)), ((-4, -56), (3, -42), (1, -29)), ((8, -54), (14, -42), (13, -29)), ((-16, -46), (-4, -40), (10, -42), (24, -48)), ((-16, -38), (-4, -33), (10, -34), (25, -40))): f.stroke(P(*L), WOOL[1], .7); f.stroke([(x + 1.4, y + .4) for x, y in P(*L)], WOOL[3], .45)
    for k in range(9): q = at((-15 + k * 4.6, -31 + 2.4 * math.sin(k / 8 * math.pi))); f.limb([q, (q[0] - .4 + w_ * .3, q[1] + 3), (q[0] + .3 + w_ * .8, q[1] + 6)], (1.3, 1.2, .8), WOOL, .06 + .12 * (k % 2), n=10)
    # head
    o_ = at((0 + p['head'][0], -64 + p['head'][1])); hd = about((0, -64), p['head'][2] + p['tilt'] + .008 * p['lean'], (o_[0], o_[1] + 64 + p['sink'])); Q = lambda *L: [hd(q) for q in L]; h_ = p['hair']; j = p['mouth']
    if p['sink'] < 20:
        # the bun: kelp, metres of it, held with pearls
        g = 1 + .5 * h_; U = lambda *L: Q(*[(3 + (q[0] - 3) * (1 + .34 * h_) + w_ * max(0, -80 - q[1]) * .05, -80 + (q[1] + 80) * g) + tuple(q[2:]) for q in L])
        for k, (x, L) in enumerate(((17, 15), (13, 20), (20, 11))): q = U((x, -78))[0]; f.limb([q, (q[0] + 3 + w_, q[1] + L * .5), (q[0] + 1 + w_ * 1.8, q[1] + L * (1 + h_ * .8))], (3.4, 3., .8), KELP, -.08 + .06 * k, lambda q, d: .12 * np.sin(d * 6 + q * 6), n=24)
        f.form(U((-14, -84), (-15, -92), (-9, -99), (2, -103), (14, -101), (22, -94), (23, -84), (18, -74), (8, -74), (-4, -80)), KELP, 9, .0, .1, 7); z0 = U((5, -92))[0]; zx, zy = (X - z0[0]) / (17 * (1 + .34 * h_)), (Y - z0[1]) / (12 * g); zr, za = np.hypot(zx, zy), np.arctan2(zy, zx); hm = (f.rgb[..., None, :] == np.array(KELP, np.uint8)).all(-1).any(-1) & (Y < z0[1] + 13 * g) & (zr < 1.12); wv = np.sin(zr * 13 + za * 2 + .5); f.flat(hm & (wv > .86), KELP[0]); f.flat(hm & (wv < -.90) & (zy < .35), KELP[4])
        for x, y in ((-7, -94.6), (15, -96), (5, -91.6)): q = U((x, y))[0]; f.orb(q[0], q[1], 2.1, 2.1, PEARL, .26, line=KELP[0])
        if p['crab'] > .05:                                            # somebody lives up there
            q = U((9, -100))[0]; tenant(f, q[0], q[1], p['crab'])
            f.form(U((-1, -98), (4, -101.4), (10, -101), (17, -99), (15, -95), (6, -96)), KELP, 3, .06)
        f.form(Q((-13, -61), (-9, -55), (0, -52.6), (9, -55), (12, -62), (2, -66)), SKIN, 4, -.08); f.stroke(Q((-10, -58.4), (-1, -55.6), (8, -58)), SKIN[1], .6)
        h = f.form(Q((-13, -84), (-4, -88), (7, -85), (13, -77), (14, -67), (9, -60.6), (1, -57.6 + j), (-8, -57.4 + 2.4 * j), (-16, -60.6 + j), (-19, -68), (-16.4, -76)), SKIN, 8, .08, .06)
        f.flat((np.hypot((X - Q((5, -66))[0][0]) / 4.6, (Y - Q((5, -66))[0][1]) / 3.6) < 1) & h & (BAYER < .75), CORAL[2])
        for L in (((-8, -84), (-1, -85), (6, -82)), ((-9, -82), (-1, -82.6), (5, -80)), ((0, -60.4), (6, -61.6), (9.6, -66)), ((10, -76), (12, -72), (11, -68))): f.stroke(Q(*L), SKIN[2], .55, h)
        # mouth: lipstick from another century
        q = Q((-10.4, -62.6 + j * 1.2))[0]
        if j < .25: f.form(Q((-17, -63), (-13.4, -65.2), (-11, -64.2), (-8.4, -65.2), (-4, -63), (-7, -60.6), (-11, -59.8), (-15, -60.8)), CORAL, 2, .04); f.stroke(Q((-16.4, -62.8), (-11, -62.4), (-4.6, -62.8)), CORAL[0], .7)
        else: f.form(Q((-15.6, -63), (-12.6, -66), (-7.6, -66), (-4.6, -63), (-5.4, -58 + 4 * j), (-10, -56.4 + 5 * j), (-14.6, -58 + 4 * j)), CORAL, 2, .04); f.flat(ring(Q((-13.4, -62.6), (-10.4, -64), (-7, -62.6), (-7.4, -59 + 3.6 * j), (-10, -58.4 + 4 * j), (-12.8, -59 + 3.6 * j))), CORAL[0]); f.slab(Q((-9.4, -64), (-7, -63.4), (-7.2, -60.6), (-9.4, -60.8)), KOI, .95)
        # eyes, with their paint, behind the glasses
        for u, r_, k in ((-14.6, 4.2, -1), (-3.6, 5.3, 1)):
            q = Q((u, -74.4))[0]; e = ((X - q[0]) / r_) ** 2 + ((Y - q[1]) / (r_ * .96 + .3)) ** 2; f.flat((e < 1) & (h | (u < -10)), SKIN[1]); f.eye(q[0], q[1] + .8, r_ * .86, r_ * .78, PEARL, p['lids'], -.12 * k + p['brow'] * .3 * -k, SKIN[0], look=(-1.2, .4)); f.flat((e < 1) & (Y < q[1] + .2 - r_ * .75 * p['lids']), WOOL[2])
            if p['lids'] > .3: f.flat((np.abs(X - q[0] + 1.) < .9) & (np.abs(Y - q[1] - 1) < 1.3 * min(1, p['lids'] + .2)), SKIN[0])
            f.flat((np.abs(np.sqrt(e) * r_ - r_ - .5) < .75), RED[2]); f.flat((np.abs(np.sqrt(e) * r_ - r_ - .5) < .75) & (Y > q[1] + 1) & (X > q[0]), RED[1])
        f.stroke(Q((-10.6, -75), (-8.6, -75)), RED[2], .8); f.form(Q((-1, -79.4), (3, -80.6), (7.4, -83.4, 1), (4, -76.6)), RED, 2, .2); f.form(Q((-16, -79), (-18, -79.6), (-21, -82.4, 1), (-19.4, -76.6)), RED, 2, .1); f.stroke(Q((2.4, -75), (10, -73)), RED[1], .7)
        b = p['brow'] * 1.6; f.stroke(Q((-18, -81.4 - b * .4), (-15, -83 + b), (-11.6, -81 + b)), KELP[1], .8); f.stroke(Q((-7.6, -81.6 + b), (-3, -84), (2.6, -83 - b * .4)), KELP[1], .8)
        f.form(Q((-11.4, -75), (-15, -72.4), (-18.8, -68.6), (-16.4, -65.6), (-12, -65.8), (-8.4, -68.4), (-8.8, -72.4)), SKIN, 4, .14); f.flat(np.hypot(X - Q((-14.4, -66.4))[0][0], Y - Q((-14.4, -66.4))[0][1]) < .8, SKIN[0]); q = Q((-1.6, -65))[0]; f.flat(np.hypot(X - q[0], Y - q[1]) < 1.1, SKIN[0])
        f.form(Q((10, -77), (15, -79), (16, -73), (12, -69)), SKIN, 2, .04); q = Q((13.4, -68))[0]; f.stroke([q, (q[0], q[1] + 4), (q[0] - 1.6 + w_ * .4, q[1] + 6), (q[0] - 2.6 + w_ * .4, q[1] + 4)], PEARL[3], .6)
        # rollers: three little shells across the brow
        for x, y, a in ((-13, -86, -.5), (-3.6, -89.6, -.1), (6, -88, .3)): b = about((x, y), a); f.form(Q(*[b(q) for q in ((x - 4.8, y - 2.8), (x + 4.4, y - 3.2), (x + 5, y + 2.8), (x - 4.4, y + 3.2))]), PEARL, 3, .02); [f.stroke(Q(b((x + u, y - 2.8)), b((x + u + .8, y + 2.8))), PEARL[0], .5) for u in (-2.4, .4, 3)]
    # shawl over the shoulders, and the brooch
    f.form(P((-14, -58), (-20, -50), (-15, -46), (-3, -49), (10, -47), (24, -48), (28, -55), (19, -63), (9, -59), (-3, -54.6)), WOOL, 5, .12, .1, 3); f.stroke(P((-17, -48.6), (-3, -51.4), (10, -49.4), (25, -50.6)), WOOL[1], .7); [f.stroke(P((x, -56 - y), (x - .6, -50.6)), WOOL[2], .5) for x, y in ((-10, 0), (-3, -2), (4, 0), (11, 2), (18, 4))]
    q = at((-4, -51)); f.orb(q[0], q[1], 3.2, 3., RED, .12); f.orb(q[0] - .3, q[1] - .3, 1.5, 1.5, PEARL, .3)
    # near arm: a long life in that arm. And the comb
    e, w = hold((16, -55), p['n1'], p['n2'], .10); f.form(P((9, -62), (18, -63), (26, -57), (24, -50), (15, -47), (8, -52)), WOOL, 4, .14, .1, 5); f.stroke(P((25, -52), (17, -48.6), (10, -51)), WOOL[1], .6)
    for k in range(3): z = (w[0] * .86 + e[0] * .14 + (k - 1) * 2.4 * (w[1] - e[1]) / 26, w[1] * .86 + e[1] * .14 - (k - 1) * 2.4 * (w[0] - e[0]) / 26); f.orb(z[0], z[1], 1.6, 1.6, PEARL, .24)
    a = p['ca'] + p['tilt']; c2, s2 = math.cos(a), math.sin(a); V = lambda *L: [(w[0] + u * c2 - v * s2, w[1] + u * s2 + v * c2) + tuple(z) for u, v, *z in L]; f.limb(V((-6, 0), (3, 0), (8, .6)), (1.8, 2., 2.4), CORAL, .04, n=16); f.form(V((6, -1), (10, -4.6), (17, -5.4), (24, -4), (28, -1, 1), (24, 1), (16, .6), (9, 1.6)), CORAL, 3, .10); sg = 1
    for k in range(6): u = 9.6 + k * 3.; f.form(V((u - 1.2, 0), (u - .6, (5.6 + 1.6 * math.sin(k * .7)) * sg, 1), (u + 1.3, 0)), CORAL, 1.6, .26, line=CORAL[0])
    f.orb(w[0], w[1], 4.4, 4.1, SKIN, .10); [f.stroke(V((-2.4 + 2.3 * k, -3), (-2.8 + 2.3 * k, 2.4)), SKIN[1], .5) for k in range(3)]
    if p['foam'] > 0:                                              # mermaids do not die: they go back to being foam
        k = p['foam']; B = [T((-24 + 11 * a + 5 * (r_ % 2), -31 - 9 * r_)) + (max(0, min(1, k * 1.5 - .16 * r_ - .05 * ((a * 3 + r_) % 4))) * (9.4 - .9 * r_), .92 + .1 * ((a + r_) % 2)) for r_ in range(5) for a in range(5 - r_ // 2) if (r_ < 3 or 0 < a < 4)] + [tuple(curve(K, .35 + .13 * a)) + (max(0, min(1, k * 1.5 - .1 * a)) * (11 - a), .95) for a in range(6)]
        f.smoke(B, PEARL[1:], over=True, seed=3); n = int(8 * min(1, k)); hot = np.zeros((H, W))
        for a in range(n): x, y = T((-34 + (a * 29) % 62, -40 - ((a * 17 + p['t'] * 90) % 52))); r_ = 1.4 + (a % 3) * .8; d = np.hypot(X - x, Y - y); hot = np.maximum(hot, np.where((d < r_) & (d > r_ - 1.1), .55, 0))
        f.glow(hot, PEARL)
    if p['rider'] > 0:                                             # the tenant is the last to leave
        g = Fig(); x, y = T((4 + 3 * math.sin(p['t'] * 40), -67)); tenant(g, x, y, p['rider']); m = grow(g.solid); f.rgb[m] = ROCK[0]; f.rgb[g.solid] = g.rgb[g.solid]; f.solid |= m; f.over &= ~m; f.air &= ~m; f.lit &= ~m
    f.p = p; f.mouth = Q((-14, -62))[0]; return f
def behind(f, fn):                                                 # what a blow leaves in the air passes behind her
    was = f.lit.copy(); fn(); f.lit &= was | ~f.solid
def idle(i):
    t, b, l, l2, l3 = sway(i); k = math.sin(tau * 2 * t); hum = {14: .3, 15: .4, 16: .45, 17: .35}.get(i, 0)
    f = figure(t=t, sq=1 + .014 * b, lean=-.8 * l, head=(-.5 * l2, .3 * l2 - .3 * b, .035 * l2), n1=(36 + .6 * k, -61 - 1.4 * k), n2=(28 - .4 * k, -81 - 3.4 * k), ca=-2.5 - .10 * k, m1=(-19, -44 - .5 * l), m2=(-35 - .5 * l2, -56 - 1. * l2), ma=.06 * l3, tl=((-21, -40 - .4 * b), (-35 + .6 * l2, -26), (-36 + 1.4 * l3, -12)), fan=(2.95 + .12 * l3, 1. + .12 * l2), wind=.8 * l3, lids={19: .3, 20: .1, 21: .35}.get(i, .7), mouth=hum, crab={5: .3, 6: .8, 7: 1., 8: 1., 9: 1., 10: 1., 11: .7, 12: .2}.get(i, 0))
    if 14 <= i <= 21: note(f, CX - 22 - 1.6 * (i - 14) + 2 * math.sin(i), GROUND - 88 - 2.2 * (i - 14), .95 if i < 20 else .4)
    return f
AT = steps(BASE, None, dict(sq=.96, lean=3, head=(1, 1, .05), n1=(39, -66), n2=(42, -86), ca=-1.7, tl=((-22, -43), (-39, -37), (-49, -26)), fan=(3.1, .8), wind=-1, brow=.5, m2=(-33, -52)), dict(tilt=.09, sq=.93, lean=7, head=(2, 2, .10), n1=(41, -68), n2=(52, -84), ca=-1., tl=((-23, -47), (-42, -50), (-56, -45)), fan=(3.3, .9), wind=-2, brow=.8, mouth=.3, crab=.6), dict(tilt=.15, sq=.90, lean=11, head=(3, 3, .14), n2=(55, -80), ca=-.6, tl=((-22, -51), (-38, -62), (-52, -66)), fan=(3.7, 1.1), wind=-3, brow=1., mouth=.5, lids=.9, crab=1., m1=(-20, -48), m2=(-32, -60)),
    dict(x=-22, y=24, tilt=-.14, sq=1.04, lean=-5, head=(-1, -1, -.06), n1=(33, -78), n2=(18, -103), ca=-2.7, tl=((-20, -36), (-31, -21), (-31, -5)), fan=(1.8, .7), wind=4, mouth=1., m1=(-21, -50), m2=(-36, -62), ma=-.3, crab=1.), dict(x=-40, y=0, tilt=-.05, sq=.88, lean=-17, head=(-2, 4, -.10), n1=(-4, -51), n2=(-29, -44), ca=2.72, tl=((-20, -38), (-37, -30), (-45, -14)), fan=(3.2, 1.2), wind=3, mouth=.8, crab=0., m1=(-18, -54), m2=(-25, -72), ma=-.5), dict(tilt=0., sq=.92, lean=-15, n2=(-28, -42), ca=2.6, wind=-2, mouth=.5, fan=(3., 1.), head=(-2, 3, -.06)),
    dict(x=-29, y=7, tilt=.06, sq=.98, lean=-4, head=(0, 1, 0.), n1=(20, -40), n2=(-2, -46), ca=3.4, tl=((-21, -40), (-34, -25), (-35, -9)), fan=(2.6, .8), wind=-1, mouth=.2, brow=.5, m1=(-20, -48), m2=(-33, -61), ma=-.1), dict(x=-13, y=5, tilt=-.03, sq=.98, lean=1, n1=(37, -50), n2=(37, -70), ca=-2., tl=BASE['tl'], fan=(2.8, .9), mouth=0., brow=.2, lids=.7, wind=1, m1=BASE['m1'], m2=BASE['m2'], ma=0.), dict(x=-3, y=0, tilt=0., sq=.98, lean=0, head=(0, 0, 0.), n1=(36, -59), n2=(28, -78), ca=-2.55, fan=(2.95, 1.05), wind=.4, brow=0.))
def attack(i):
    if i == 0: return idle(0)
    f = figure(**{**AT[i], 't': i / 10})
    if i == 4: behind(f, lambda: [sweep(f, CX + 2, GROUND - 88, 52 - 5 * k, 6.1, 4.4, 2.8, 1., CORAL) for k in range(4)])
    if i == 5: behind(f, lambda: [sweep(f, CX - 44, GROUND - 62, 66 - 6 * k, 4.6, 2.75, 3., 1., CORAL) for k in range(4)]); dust(f, CX - 44, GROUND - 1, 10, 50, 1.2, 3)
    if i == 6: dust(f, CX - 44, GROUND - 2, 10, 58, .8, 3)
    if i == 8: dust(f, CX - 12, GROUND - 1, 5, 44, .5, 5)
    return f
CT = steps(BASE, None, dict(lean=1, head=(0, 1, .06), n1=(37, -60), n2=(31, -76), lids=.4, m2=(-34, -60), ma=.1), dict(lean=2, sq=1.01, head=(0, 0, .12), n1=(38, -62), n2=(33, -84), ca=-2.2, lids=.15, mouth=.3, hair=.2, shine=.5, wind=-1, m2=(-35, -64)), dict(lean=2, sq=1.02, head=(0, -1, .14), n1=(39, -64), n2=(38, -90), ca=-2., lids=.1, mouth=.8, hair=.7, shine=.8, wind=-3, tl=((-22, -43), (-39, -34), (-46, -22)), fan=(3.1, 1.1)), dict(n2=(37, -78), ca=-2.6, hair=1.1, shine=1., wind=2, mouth=1., head=(0, -1, .08)), dict(n2=(39, -92), ca=-2., hair=1.4, wind=4, mouth=.7, head=(0, -1, .13), tl=((-22, -44), (-40, -38), (-50, -27)), fan=(3.2, 1.2)), dict(n2=(37, -78), ca=-2.6, hair=1.5, wind=1, mouth=1.05, head=(0, -1, .07)), dict(n2=(39, -90), hair=1.45, wind=-2, mouth=.8, head=(0, -1, .12), tl=((-22, -43), (-38, -33), (-44, -21)), fan=(3.1, 1.)), dict(n2=(36, -80), ca=-2.5, hair=.9, wind=2, mouth=.4, shine=.7, lids=.4, head=(0, 0, .05)), dict(lean=0, sq=.98, hair=.3, wind=-1, mouth=0., shine=.3, lids=.8, n1=(37, -61), n2=(30, -80), tl=BASE['tl'], fan=BASE['fan'], m2=(-35, -58), head=(0, 1, -.02)), dict(sq=1., hair=0., shine=0., wind=.6, n1=BASE['n1'], n2=(28, -80), head=(0, 0, 0.), m2=BASE['m2'], ma=0.), None)
def cast(i):
    if i in (0, 11): return idle(0)
    f = figure(**{**CT[i], 't': i / 12})
    if 3 <= i <= 8:
        for k in range(4): u = ((i - 3) / 6 + k / 4) % 1; note(f, CX - 26 - 34 * u + 5 * math.sin(u * 9 + k), GROUND - 90 - 24 * u - 5 * (k % 2), 1. if u < .75 else .4, k % 2 == 0)
        sparks(f, [(CX + 6 + 30 * math.cos(k * 2.4 + i * .5), GROUND - 100 - 16 * math.sin(k * 1.7 + i), .9 + .4 * (k % 2)) for k in range(7)], PEARL)
    return f
HT = steps(BASE, dict(x=6, tilt=.12, lean=8, sq=.97, head=(3, -1, .24), n1=(41, -60), n2=(50, -76), ca=-1., m1=(-17, -50), m2=(-28, -68), ma=.5, tl=((-22, -45), (-40, -46), (-54, -44)), fan=(3.4, 1.3), wind=-4, mouth=1.1, lids=.2, brow=-1., crab=1.), dict(x=11, tilt=.17, lean=11, sq=.95, head=(5, 0, .34), n2=(54, -70), m2=(-24, -72), tl=((-21, -48), (-38, -54), (-52, -56)), wind=-5, mouth=1.2, lids=.1), dict(x=9, tilt=.05, lean=4, sq=.96, head=(1, 1, .10), n1=(39, -58), n2=(40, -78), ca=-1.8, m1=(-19, -46), m2=(-32, -59), ma=.1, tl=((-21, -41), (-36, -31), (-41, -17)), fan=(3., 1.), wind=3, mouth=.5, lids=.6, crab=.6), dict(x=5, tilt=-.02, lean=-2, sq=.98, head=(-1, 1, -.04), n1=(37, -60), n2=(31, -80), ca=-2.4, m1=BASE['m1'], m2=(-36, -55), ma=-.1, tl=BASE['tl'], fan=(2.8, 1.), wind=2, mouth=.2, lids=.8, brow=1., crab=.2), dict(x=2, tilt=0., lean=0, sq=1., head=(0, 0, 0.), n2=(29, -81), ma=0., m2=BASE['m2'], wind=-.8, mouth=0., brow=.8, crab=0.), dict(x=0, wind=0., brow=.4, n1=BASE['n1'], n2=BASE['n2'], ca=-2.5, fan=BASE['fan'], lids=.7), None)
def hurt(i): return idle(0) if i == 6 else figure(**{**HT[i], 't': i / 7})
DT = steps(BASE, dict(HT[0]), dict(HT[1]), dict(x=8, tilt=.03, lean=4, sq=1.01, head=(0, -1, .10), n1=(40, -58), n2=(44, -74), ca=-1.4, m1=(-20, -48), m2=(-36, -62), ma=-.1, tl=((-21, -41), (-36, -29), (-40, -15)), fan=(3., 1.1), wind=1, mouth=.7, lids=1., brow=-.8, crab=1.), dict(x=7, tilt=0., lean=1, sq=.96, head=(0, 1, .04), n1=(38, -50), n2=(41, -60), ca=-.6, m2=(-36, -52), ma=-.4, mouth=.5, lids=.6, foam=.25, wind=0), dict(lean=-1, sq=.88, head=(-1, 2, .10), n1=(36, -44), n2=(42, -44), ca=.3, m1=(-20, -40), m2=(-36, -40), ma=-.9, mouth=.3, lids=.35, foam=.5), dict(sq=.76, lean=0, sink=3, head=(0, 2, .16), n1=(34, -39), n2=(42, -34), ca=.7, m2=(-34, -33), ma=-1.3, mouth=.15, lids=.15, foam=.75, crab=.7), dict(sq=.62, sink=6, head=(1, 2, .20), foam=.95, lids=.05, mouth=0., crab=.8), dict(sq=.5, sink=30, foam=1.05, crab=0., rider=.6), dict(sq=.36, foam=1.1, rider=1.), dict(foam=1.05), dict(foam=1.))
def death(i):
    f = figure(**{**DT[min(i, len(DT) - 1)], 't': i / 17})
    if i in (3, 4, 5): note(f, CX - 26 - 4 * (i - 3), GROUND - 84 - 5 * (i - 3), 1. if i < 5 else .5)
    f.gone = {11: .10, 12: .27, 13: .47, 14: .68, 15: .90, 16: 9}.get(i, 0); return f
CLIPS = dict(idle=(idle, 24), attack=(attack, 10), cast=(cast, 12), hurt=(hurt, 7), death=(death, 17)); STRIKES = dict(attack=[5]); VOICE, LIGHT, BITS = 'siren', PEARL, KOI
