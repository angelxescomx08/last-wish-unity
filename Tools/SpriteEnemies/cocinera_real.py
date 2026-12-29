"""Cocinera Real: when she comes into the kitchen, the kitchen has to go out. She is smiling at you as one smiles at a joint of beef."""
import kit; CANVAS = (330, 184, 194, 160); kit.canvas(*CANVAS)
from kit import *
GOWN = ramp('26081a', '64122c', 'a82234', 'd84a3c', 'f58a5c'); CREAM = ramp('4a3a5a', '9a88a0', 'd2c4c6', 'f6eada', 'fffdf4'); SKIN = ramp('3a1628', '8c4448', 'd0846c', 'f2b892', 'ffe2c2'); BLUSH = ramp('a83a4a', 'e06a64', 'f79c84'); COPPER = ramp('30121a', '7a3422', 'c0622c', 'f0a052', 'ffe0a0'); HAM = ramp('2a0c12', '6a2420', 'a84c2a', 'd4843e', 'f0c07a'); STEEL = ramp('1a1e30', '56637c', 'a2b2c0', 'e6eeec', 'ffffff'); HAIR = ramp('3a1420', '8e3a22', 'd4702c', 'f8b45c')
WARM = ramp('7a1a3c', 'e04a6a', 'ff9a86', 'ffe2b8', 'ffffff'); JELLY = ramp('6a1244', 'c42a68', 'f2648c', 'ffb0bc')
PALETTE = GOWN + CREAM + SKIN + BLUSH + COPPER + HAM + STEEL + HAIR + JELLY + SMOKE
#  rot: all of her, about the middle of her belly; fat: how blown up she is; jig: how the belly lags (x, y); head (dx, dy, turn); e, h, ka: elbow and fist of the knife, and where the blade points; e2, h2: the other arm; ham: (x, y, turn) or None; pan: how the saucepan on her hip swings; jaw; cheeks: how full; tongue; f1, f2: clogs; jelly: (x, y, wobble, how much is left); cap: how the cap lags
BASE = dict(x=0., y=0., lean=0., sq=1., wide=1., rot=0., fat=1., jig=(0., 0.), head=(0., 0., 0.), e=(-50., -47.), h=(-49., -65.), ka=-1.85, e2=(45., -39.), h2=(17., -30.), ham=(13., -42., .16), pan=0., jaw=.0, cheeks=0., tongue=0., eyes=.95, brow=0., look=(-.8, .3), f1=(-15., 0.), f2=(15., 0.), jelly=None, cap=0., back=0, knife=1, slices=(), loose=None, steam=0.)
def figure(**kw):
    p = dict(BASE); p.update(kw); f = Fig(); jx, jy = p['jig']; ft = p['fat']; cr, sr = math.cos(p['rot']), math.sin(p['rot'])
    def at(q):                                                    # she leans from the clogs, wobbles most at the belly, and turns whole about its middle when she comes down
        x, y = q[0] * p['wide'] * .975, q[1] * p['sq'] * .96; b = max(0., 1 - ((q[1] + 34) / 34.) ** 2); u = max(0., -q[1] / 90.); x = x * (1 + (ft - 1) * (.35 + .65 * b)) + jx * b + p['lean'] * u ** 1.5; y = y + jy * b - (ft - 1) * 22 * u
        x, y = x * cr - (y + 36) * sr, x * sr + (y + 36) * cr - 36; return (CX + p['x'] + x, min(GROUND + .6, GROUND - p['y'] + y)) + tuple(q[2:])
    P = lambda *L: [at(q) for q in L]; F = lambda x, y: (CX + x, min(GROUND + .6, GROUND + y))
    # clogs, as small as she could find
    def clog(q, lo):
        x, y = q; f.limb(P((x + 1, y - 13), (x + 1, y - 5)), (6, 4.6), CREAM, lo, n=14); f.stroke(P((x - 3.4, y - 9), (x + 5, y - 8.4)), GOWN[2], 1.); f.form(P((x + 7, y - 6.4), (x + 7.6, y), (x + 3, y), (x + 1.6, y - 1.6), (x - 3, y - 1.4), (x - 5, y), (x - 11, y), (x - 13.6, y - 3.6), (x - 9, y - 6), (x - 3, y - 7.4)), HAM, 4, .06 + lo); f.stroke(P((x - 9, y - 4.4), (x - 4, y - 5.6)), HAM[4], .5)
    clog(p['f2'], -.14)
    def arm(sh, e, h, lo):                                        # as thick as your waist: a rolled sleeve, a forearm that has kneaded for forty years, a dimple at the elbow
        a, b, c = P(sh, e, h); m1, m2 = ((a[0] + b[0]) / 2, (a[1] + b[1]) / 2), ((b[0] * .55 + c[0] * .45), (b[1] * .55 + c[1] * .45)); f.limb([a, m1, b, m2, c], (9.4, 9., 9.2, 8.2, 4.8), SKIN, lo, n=50); u = math.atan2(c[1] - b[1], c[0] - b[0]); n = (-math.sin(u), math.cos(u)); s = 1 if (a[0] - b[0]) * n[0] + (a[1] - b[1]) * n[1] > 0 else -1
        f.stroke([(b[0] + n[0] * s * 7.6, b[1] + n[1] * s * 7.6), (b[0] + n[0] * s * 3, b[1] + n[1] * s * 3)], SKIN[1], .7); f.stroke([(c[0] - math.cos(u) * 4 + n[0] * 4, c[1] - math.sin(u) * 4 + n[1] * 4), (c[0] - math.cos(u) * 4.6 - n[0] * 4, c[1] - math.sin(u) * 4.6 - n[1] * 4)], SKIN[1], .6)
        k = lambda t, v: (a[0] + (b[0] - a[0]) * t - (b[1] - a[1]) / L * v, a[1] + (b[1] - a[1]) * t + (b[0] - a[0]) / L * v); L = math.hypot(b[0] - a[0], b[1] - a[1]) or 1; f.form([k(-.45, -6), k(-.2, -12), k(.2, -14.4), k(.56, -12), k(.72, -7), k(.74, 0), k(.72, 7), k(.56, 12), k(.2, 14.4), k(-.2, 12), k(-.45, 6)], GOWN, 10, .05 + lo); f.form([k(.56, -10.6), k(.80, -10), k(.84, 0), k(.80, 10), k(.56, 10.6), k(.60, 0)], CREAM, 2, .06 + lo); [(f.stroke([k(.64, v), k(.36, v * 1.15), k(.10, v * .8)], GOWN[1], .8), f.stroke([k(.62, v + 1.8), k(.36, v * 1.15 + 1.8)], GOWN[4], .5)) for v in (-6.4, -.4, 5.6)]; return c
    def blade():
        c = P(p['h'])[0]; a = p['ka'] + p['rot']; x, y = math.cos(a), math.sin(a); K = lambda *L: [(c[0] + x * u - y * v, c[1] + y * u + x * v) + tuple(z) for u, v, *z in L]
        f.limb(K((-7, 0), (6, 0)), (2.4, 2.4), HAM, -.04, n=20); f.slab(K((7, -2.2), (34, -2.4), (42, -1), (44.5, 1.6), (40, 2.2), (7, 2.4)), STEEL, .74, .1, .1); f.stroke(K((8, 1.6), (40, 1.4)), STEEL[4], .5); f.stroke(K((8, -1.6), (36, -1.8)), STEEL[1], .45); f.slab(K((6, -3.4), (8, -3.4), (8, 3.4), (6, 3.4)), COPPER, .7); return c
    def knife_arm():
        c = arm((-27, -61), p['e'], p['h'], -.06)
        if p['knife'] == 1: blade()
        f.form([(c[0] - 5.4, c[1] - 2), (c[0] - 2, c[1] - 5.4), (c[0] + 4, c[1] - 4.6), (c[0] + 5.6, c[1]), (c[0] + 3, c[1] + 4.6), (c[0] - 3.4, c[1] + 4.6)], SKIN, 3, .08); a = p['ka'] + p['rot']; x, y = math.cos(a), math.sin(a); [f.stroke([(c[0] + x * v - y * -4.4, c[1] + y * v + x * -4.4), (c[0] + x * v - y * .6, c[1] + y * v + x * .6)], SKIN[1], .55) for v in (-2.4, 0, 2.4)]
    if p['back']: knife_arm()
    # all of her
    g = f.form(P((-19, -71), (-33, -62), (-42, -44), (-44, -26), (-37, -11), (-20, -5), (0, -3.6), (21, -5), (38, -11), (46, -26), (45, -44), (36, -62), (20, -72), (0, -75)), GOWN, 18, .02)
    for a, b, c, k in (((31, -56), (39, -36), (36, -12), 1), ((22, -46), (27, -28), (24, -7), 1), ((38, -48), (43, -32), (42, -18), 0)): f.stroke(P(a, b, c), GOWN[k], 1.); f.stroke(P((a[0] + 2, a[1]), (b[0] + 2, b[1]), (c[0] + 2, c[1])), GOWN[4], .5)
    clog(p['f1'], .04)
    # the apron: a sail, with today's menu on it
    ap = f.form(P((-30, -50), (-41, -36), (-42.6, -22), (-34, -9.6), (-18, -4.6), (-2, -4), (12, -6), (19, -16), (20, -32), (15, -50), (-8, -54)), CREAM, 15, .02); f.stroke(P((-40, -21), (-32, -11.6), (-17, -6.8), (-2, -6.2), (11, -8), (17, -17)), GOWN[3], .8)
    for a, b, c in (((-24, -48), (-30, -34), (-29, -14)), ((-8, -50), (-10, -32), (-10, -10)), ((6, -48), (9, -32), (8, -12))): f.stroke(P(a, b, c), CREAM[2], .9)
    for x, y, r, col in ((-27, -20, 3.4, GOWN[3]), (-31, -24, 1.4, GOWN[3]), (-20, -30, 2.2, HAM[3]), (2, -12, 2.6, HAM[3]), (-14, -13, 1.3, GOWN[3]), (6, -16, 1.2, HAM[3])): q = P((x, y))[0]; f.flat((np.hypot(X - q[0], (Y - q[1]) * 1.2) < r * (.8 + .5 * noise(X * .7, Y * .7, 4))) & ap, col)
    q = P((3, -25))[0]; m = np.hypot(X - q[0], (Y - q[1]) * 1.1) < 6.4 * (.62 + .8 * noise(np.arctan2(Y - q[1], X - q[0]) * 2.1 + 9, X * 0, 3)); m |= (np.abs(X - q[0] - 2.4) < 1.1) & (Y > q[1]) & (Y < q[1] + 11) | (np.abs(X - q[0] + 2.6) < .9) & (Y > q[1]) & (Y < q[1] + 8); f.flat(m & ap, GOWN[3]); f.flat(m & ap & (np.hypot(X - q[0] + 1.6, Y - q[1] + 1.8) < 1.6), GOWN[4])                       # jam. It is jam
    f.form(P((-26, -31), (-12, -29), (-12, -19), (-19, -16.6), (-26.6, -20)), CREAM, 3, .06); f.stroke(P((-26, -29), (-12.4, -27)), GOWN[3], .7); q = P((-18, -30), (-14, -41)); f.limb(q, (1.4, 1.2), HAM, .1, n=12); f.orb(q[1][0], q[1][1], 2.4, 3.2, HAM, .14)
    # the string that says where her waist would be, and the saucepan hanging from it
    f.stroke(P((-41, -39), (-22, -43.6), (0, -44.6), (20, -43), (43, -38)), CREAM[1], 1.8); f.stroke(P((-41, -40), (-22, -44.6), (0, -45.6), (20, -44), (43, -39)), CREAM[4], .8)
    a = P((41, -38))[0]; w = p['pan']; b = (a[0] + 3 + 5 * w, min(GROUND - 6, a[1] + 12)); f.limb([a, b], (1.3, 1.5), COPPER, .1, n=16); v = b[1] + 8; f.orb(b[0], v, 9.4, 9.4, COPPER, .02, line=COPPER[0]); f.flat(np.abs(np.hypot(X - b[0], Y - v) - 7.2) < .7, COPPER[1]); f.orb(b[0], v, 6., 6., COPPER, .10, line=COPPER[1]); f.flat((np.abs(np.hypot(X - b[0], Y - v) - 4.) < .6) & (X < b[0]) & (Y < v), COPPER[4]); f.orb(a[0] + .6, a[1], 1.6, 1.6, STEEL, .1)          # a copper pan, that knocks on her hip
    # her bosom, where the crumbs of three reigns lie, under a neckerchief
    f.form(P((-32, -61), (-35, -54), (-28, -47), (-15, -46), (-5, -48.6), (6, -46), (20, -48), (27, -55), (24, -65), (0, -70), (-22, -69)), GOWN, 9, .10); f.stroke(P((-5, -56), (-4.6, -49)), GOWN[1], .8)
    f.form(P((-27, -66), (-24, -58), (-13, -53), (-5, -50.6, 1), (5, -53), (19, -58), (23, -66), (0, -70)), CREAM, 5, .06); [f.stroke(P((x, -65), (x * .5 - 3, -54)), CREAM[1], .7) for x in (-20, -11, 6, 16)]; q = P((-5, -52.4))[0]; f.orb(q[0], q[1], 2.4, 2.4, COPPER, .16)
    for x, y in ((-20, -58), (12, -56), (-14, -56.4)): q = P((x, y))[0]; f.flat((np.abs(X - q[0]) < .8) & (np.abs(Y - q[1]) < .7), HAM[3])
    if not p['back'] and p['e'][0] < -58: knife_arm()
    face(f, p, P)
    if not p['back'] and p['e'][0] >= -58: knife_arm()
    # the ham, in the crook of the other arm like a child
    def ham(Q):
        f.limb(Q((3, -21), (4.4, -30), (4, -37)), (4., 3.2, 2.8), HAM, .06, n=24); f.form(Q((.6, -36), (7.6, -36), (8.4, -43), (4.6, -40.6), (1, -43.6)), STEEL, 2, -.3); f.form(Q((-2, -22), (-11, -12), (-14, 2), (-10, 13), (0, 16), (9, 12), (12, 0), (10, -13), (7, -22)), HAM, 9, .0, .12)
        f.form(Q((-7, -12), (-12, 0), (-9, 10.6), (-2, 12), (2, 4), (1, -7)), GOWN, 4, .14); f.stroke(Q((-7, -12), (-12, 0), (-9, 10.6), (-2, 12), (2, 4), (1, -7), (-7, -12)), CREAM[4], .9); [f.stroke(Q((-8.6, y), (-1.4, y + 1)), GOWN[4], .5) for y in (-5, 1, 6)]; f.orb(*Q((-3.4, 3))[0], 1.8, 1.6, CREAM, .1); q = Q((4.4, -31))[0]; f.stroke([(q[0] - 3.4, q[1]), (q[0] + 3.4, q[1] + .6)], CREAM[3], .8)
    if p['ham']: hx_, hy_, hr = p['ham']; T = about((0, 0), hr); ham(lambda *L: P(*[(hx_ + T(q)[0], hy_ + T(q)[1]) + tuple(q[2:]) for q in L]))
    if p['loose']: lx, ly, lr = p['loose']; T2 = about((0, 0), lr); ham(lambda *L: [F(lx + T2(q)[0], ly + T2(q)[1]) + tuple(q[2:]) for q in L])
    c = arm((25, -61), p['e2'], p['h2'], .06); u = math.atan2(c[1] - P(p['e2'])[0][1], c[0] - P(p['e2'])[0][0]); x, y = math.cos(u), math.sin(u); K = lambda *L: [(c[0] + x * u_ - y * v, c[1] + y * u_ + x * v) for u_, v in L]; f.form(K((-4, -4.6), (3, -5.4), (7, -3), (7, 3), (2, 5), (-4, 4.6)), SKIN, 3, .12); [f.limb(K((4, v), (9.4, v * 1.1)), (1.9, 1.5), SKIN, .14, n=12, line=SKIN[1]) for v in (-3.2, 0, 3.2)]
    if p['jelly']: jellies(f, p, P)
    for x, y, r in p['slices']: q = F(x, y); c, s = math.cos(r), math.sin(r); f.form([(q[0] + u * c - v * s, min(GROUND + .5, q[1] + u * s + v * c)) for u, v in ((-6, -1), (-2, -2.4), (4, -1.4), (7, .6), (3, 1.8), (-3, 1.2))], GOWN, 2, .24); f.stroke([(q[0] - 5 * c, q[1] - 5 * s - .6), (q[0] + 6 * c, q[1] + 6 * s)], CREAM[4], .7)
    if p['knife'] == 2: q = F(-70, 0); f.limb([(q[0] + 6, q[1] - 2), (q[0] - 7, q[1] - 2)], (2.2, 2.2), HAM, .1, n=16); f.slab([(q[0] - 8, q[1] - 4), (q[0] - 44, q[1] - 3.6), (q[0] - 50, q[1] - 1), (q[0] - 8, q[1])], STEEL, .8, .2)
    if p['rot']: low = Y > GROUND + .9; f.solid &= ~low; f.lit &= ~low
    f.p = p; return f
def jellies(f, p, P):                                             # a pudding with its cherry, on a silver plate; it is afraid
    x, y, w, k = p['jelly']; q = P((x, y))[0]; f.form([(q[0] - 14, q[1]), (q[0] + 14, q[1]), (q[0] + 9, q[1] + 3), (q[0] - 9, q[1] + 3)], STEEL, 2, .1)
    if k < .1: return
    J = lambda *L: [(q[0] + u * (.6 + .4 * k) + w * (-v / 14.) ** 1.4, q[1] + v * k) for u, v in L]; f.form(J((-10, 0), (-10.6, -4), (-8, -7), (-8.4, -10), (-6, -14), (0, -16), (6, -14), (8.4, -10), (8, -7), (10.6, -4), (10, 0)), JELLY, 5, .10); f.stroke(J((-7, -4), (-5.4, -11)), JELLY[3], .8); f.form(J((-6.4, -13), (-3, -10.4), (0, -12.4), (3, -10), (6.4, -13), (0, -17)), CREAM, 2, .14); e = J((0, -18))[0]; f.orb(e[0], e[1], 2.4, 2.4, GOWN, .2)
    for u in (-3.4, 3.4): e = J((u, -7))[0]; f.flat((np.abs(X - e[0]) < .7) & (np.abs(Y - e[1]) < 1.1), JELLY[0])
    e = J((0, -4.4))[0]; f.stroke([(e[0] - 1.4, e[1] + .4), (e[0], e[1] - .4), (e[0] + 1.4, e[1] + .4)], JELLY[0], .4)
def face(f, p, P):
    d = p['head']; H_ = about((-4, -68), d[2], (d[0], d[1])); K = lambda *L: P(*[H_(q) for q in L]); j, ch, cp = p['jaw'], p['cheeks'], p['cap']
    # hair in a bun and what she keeps in it
    f.limb(K((10, -88), (23, -103)), (1.5, 1.5), HAM, .14, n=20); f.orb(*K((25, -105.4))[0], 3.4, 4.4, HAM, .16, rot=.7); f.limb(K((13, -84), (28, -92)), (1.4, 1.4), STEEL, .0, n=20); [f.limb(K((28, -92), (33, -92.4 + v), (36, -95 + v)), (1., .8, .7), STEEL, .1, n=10) for v in (-2.4, .6, 3.4)]
    f.form(K((8, -90), (17, -89), (20, -81), (16, -73), (9, -73), (5, -80)), HAIR, 4, .04); f.stroke(K((9, -86), (15, -84), (16, -78)), HAIR[0], .6); f.stroke(K((10, -88), (16.4, -86.4), (18.4, -80)), HAIR[3], .5)
    # chins: three
    f.form(K((-22, -72), (-21, -64), (-12, -60.4), (0, -60.4), (10, -64), (13, -72)), SKIN, 5, .06); f.form(K((-20.6, -74), (-19.6, -67 + 2 * j), (-11, -63.6 + 3 * j), (0, -64 + 3 * j), (9, -68 + j), (12, -76)), SKIN, 5, .08, line=SKIN[1])
    h = f.form(K((-20, -84), (-18, -92), (-7, -96), (6, -94), (12.6, -85), (13.4, -75), (7, -68 + 3 * j), (-4, -65 + 5 * j), (-15, -67.6 + 4 * j), (-21.6 - 2 * ch, -75)), SKIN, 10, .08, line=SKIN[1])
    # the smile, from cheek to cheek, and more teeth in it than the recipe asks for
    if ch < .3:
        m = ring(K((-18.6, -77.4), (-13, -75), (-6, -74.2), (1, -75.4), (6, -79), (4.6, -73), (-1, -68.4 + 5.6 * j), (-8, -67 + 7 * j), (-15.4, -70.6 + 4 * j))) & h; f.flat(grow(m) & h, SKIN[1]); f.flat(m, SKIN[0]); q = K((-7, -68.6 + 6 * j))[0]; f.flat((np.hypot((X - q[0]) / 5, (Y - q[1]) / (1.8 + 1.4 * j)) < 1) & m, BLUSH[1])
        t = tube(K((-18, -76.4), (-12, -73.8), (-6, -73), (1, -74.2), (5.6, -77.6)), (1.4, 2.1, 2.1, 2.1, 1.), 40); f.flat(t[0] & m, CREAM[4]); f.flat(t[0] & m & (np.abs((t[2] * 8) % 1 - .5) > .42), CREAM[1])
        if p['tongue'] > .1: z = p['tongue']; u = -14 + 15 * z; f.form(K((u - 3, -70), (u - 3.4, -74), (u, -76.6), (u + 3.4, -75), (u + 3, -71), (u, -69)), BLUSH, 2, .24, line=SKIN[0]); f.stroke(K((u, -70.6), (u + .4, -74)), BLUSH[0], .5)
    else: f.stroke(K((-11, -72), (-8, -73.4), (-5, -72)), SKIN[0], 1.)
    for x, y, r in ((-18.4 - 2 * ch, -78.4, 4.2 + 1.8 * ch), (6.4 + 2 * ch, -78, 5.6 + 2 * ch)): q = K((x, y))[0]; f.orb(q[0], q[1], r, r * .86, SKIN, .14, line=SKIN[1] if ch > .3 else SKIN[2]); m = np.hypot((X - q[0]) / r, (Y - q[1] - .6) / (r * .8)); f.flat(m < .86, BLUSH[2]); f.flat(m < .56, BLUSH[1]); f.flat((np.abs(X - q[0] + r * .4) < 1.1) & (np.abs(Y - q[1] + r * .42) < .6), SKIN[4])
    o = p['eyes']
    for e, w in ((-14.8, 3.2), (-2.4, 4.2)):
        q = K((e, -84.6))[0]; g = np.hypot((X - q[0]) / w, (Y - q[1]) / 4.2) < 1
        if o > .12:
            f.flat((np.hypot((X - q[0]) / (w + .8), (Y - q[1]) / 5.) < 1) & h, SKIN[0]); y = q[1] + 4.2 - 8.4 * min(1, o); f.glow(np.where(g & h & (Y > y), .95, 0), WARM); u = (q[0] + p['look'][0] * (.4 if e < -5 else 1), q[1] + p['look'][1]); f.flat(g & h & (Y > y) & (np.hypot((X - u[0]) / (1.5 if e < -5 else 1.9), (Y - u[1]) / 2.4) < 1), SKIN[0]); f.glow(np.where(g & (Y > y) & (np.abs(X - u[0] + .8) < .7) & (np.abs(Y - u[1] + 1.) < .7), .98, 0), WARM); f.flat(g & h & (Y < y), SKIN[2]); f.flat((np.abs(X - q[0]) < w) & (np.abs(Y - y) < .55) & h, SKIN[0])
            for v in (-1, 0, 1): f.stroke([(q[0] + v * w * .8, q[1] - 4.4 + abs(v)), (q[0] + v * (w + 1.4), q[1] - 6.8 + 1.4 * abs(v))], SKIN[0], .5)                                  # lashes
        else: f.stroke(K((e - w, -83), (e, -87), (e + w, -83)), SKIN[0], 1.)
    b = 1.8 * p['brow']; f.stroke(K((-19, -90.4 + b * .5), (-15.6, -92.4 - b * .4), (-12.4, -90.8 + b)), HAIR[1], .9); f.stroke(K((-7, -91 + b), (-2, -93.4 - b * .4), (3.6, -91.2 + b * .4)), HAIR[1], .9)
    f.orb(*K((-11, -79.6))[0], 3.8, 3.2, SKIN, .16, line=SKIN[1]); q = K((-11.6, -80.4))[0]; f.flat(np.hypot((X - q[0]) / 2.2, (Y - q[1]) / 1.6) < 1, BLUSH[2]); f.flat((np.abs(X - q[0] + .8) < .8) & (np.abs(Y - q[1] + .6) < .6), SKIN[4])
    # the cap: a pillow with a frill
    f.form(K((-20, -90), (-25 + cp, -99), (-20 + 2 * cp, -109), (-5 + 3 * cp, -114), (11 + 3 * cp, -111), (19 + 2 * cp, -101), (15 + cp, -91), (-2, -95)), CREAM, 9, .04)
    for a, b, c in (((-15, -93), (-18 + 1.5 * cp, -101), (-12 + 2.4 * cp, -108)), ((-5, -95), (-6 + 1.5 * cp, -103), (-3 + 3 * cp, -111)), ((6, -94), (9 + 1.5 * cp, -102), (7 + 3 * cp, -109))): f.stroke(K(a, b, c), CREAM[1], .8); f.stroke(K((a[0] + 1.8, a[1]), (b[0] + 1.8, b[1]), (c[0] + 1.6, c[1])), CREAM[4], .6)
    B = [(-24, -86), (-22.4, -91.6), (-17, -95), (-10, -97), (-2, -97.6), (6, -96.4), (12.6, -93), (16.4, -87.6), (17, -81)]; f.limb(K(*B), (3.4,) * 9, CREAM, .02, n=80); f.stroke(K(*[(x, y - 2.4) for x, y in B[1:-1]]), GOWN[2], 1.1)
    for x, y in B: q = K((x, y + 1.4))[0]; f.orb(q[0], q[1], 3.4, 2.9, CREAM, .12, line=CREAM[1])
def idle(i):
    t, b, l, l2, l3 = sway(i); lick = (i - 9) / 7. if 9 <= i <= 16 else 0.; wag = max(0, math.sin(tau * (i - 9) / 4.)) if 9 <= i <= 17 else 0            # she looks you up and down, licks her lips and lifts her eyebrows twice
    return figure(sq=1 + .008 * b, fat=1 + .012 * l, jig=(.8 * l2, .7 * l2), head=(-.6 * l2 - .8 * (lick > 0), .6 * l, .02 * l2 - .03 * (lick > 0)), e=(-50 - .5 * l, -47 - .6 * l), h=(-49 - .5 * l2, -65 - 1.1 * l - 1.2 * wag), ka=-1.85 + .03 * l2 + .10 * wag, e2=(45 + .4 * l, -39 - .3 * l), h2=(17, -30 - .5 * l), ham=(13, -42 - .5 * l, .16 + .01 * l2), pan=.45 * l3, cap=.7 * l3, tongue=.12 + .88 * lick if lick else 0., brow=1.1 * wag, eyes={3: .4, 4: 0., 5: .5}.get(i, .95), look=(-.8, .3 + (.9 if 9 <= i <= 12 else -.4 if 13 <= i <= 16 else 0)))
AT = steps(BASE, None, dict(x=1, lean=4, sq=.97, wide=1.01, head=(0, 1, .04), e=(-49, -51), h=(-45, -71), ka=-1.45, brow=-.5, jig=(2, 1), pan=-.6, cap=-1), dict(back=1, x=4, lean=9, sq=.95, head=(0, 1, .08), e=(-45, -71), h=(-31, -90), ka=-.95, f1=(-17, -4), jig=(4, 0), pan=-1., cap=-2, brow=-1., jaw=.2, look=(-1.2, .2)), dict(x=7, lean=14, sq=.91, wide=1.03, head=(-1, 2, .10), e=(-42, -79), h=(-24, -99), ka=-.45, f1=(-20, -9), jig=(6, 1), pan=-1.4, cap=-2.6, jaw=.4),
    dict(back=0, x=-20, y=9, lean=-9, sq=1.03, wide=.98, head=(-3, 0, -.06), e=(-56, -74), h=(-75, -86), ka=-2.5, f1=(-27, -2), f2=(19, -6), jig=(6, -4), pan=1.6, cap=3, jaw=.8, e2=(47, -44), h2=(19, -35), ham=(15, -47, .24)), dict(x=-32, y=0, lean=-19, sq=.86, wide=1.08, head=(-4, 3, -.12), e=(-61, -52), h=(-79, -36), ka=3.02, f1=(-22, 0), f2=(21, 0), jig=(-8, 5), pan=2.2, cap=4, jaw=1., brow=-1.2), dict(lean=-17, sq=.89, wide=1.06, h=(-78, -33), ka=2.92, jig=(6, -3), pan=.2, cap=1, jaw=.6),
    dict(x=-20, lean=-6, sq=.97, wide=1.02, head=(-2, 1, -.04), e=(-55, -48), h=(-64, -58), ka=-2.35, jig=(-4, 2), pan=-1.2, cap=-1.4, jaw=.1, brow=.3, f1=(-18, -3), f2=(15, 0), e2=(46, -40), h2=(18, -31), ham=(14, -43, .18)), dict(x=-8, lean=1, sq=.99, wide=1.0, head=(0, 0, .02), e=(-51, -47), h=(-52, -64), ka=-1.95, f1=(-15, 0), f2=(14, -3), jig=(3, -1), pan=.7, cap=.8, jaw=0., brow=0., tongue=.5), dict(x=-2, lean=0, sq=1., head=(0, 0, 0), h=(-49, -65), e=(-50, -47), ka=-1.87, f2=(15, 0), jig=(-1, 0), pan=-.3, cap=0, tongue=0.))
def behind(f, draw):
    lit, light = f.lit.copy(), f.light.copy(); draw(); f.lit[f.solid] = lit[f.solid]; f.light[f.solid] = light[f.solid]
def rashers(i): return tuple((-134 - (3 + 4 * k) * i + 11 * k, min(-1, -46 - 11 * k - (9 - 2 * k) * i + 4.4 * i * i), .4 + i * (.9 - .5 * k)) for k in range(3))
def attack(i):
    f = idle(0) if i == 0 else figure(**{**AT[i], 'slices': rashers(i - 5) if 5 <= i <= 8 else ()})
    if i == 4: behind(f, lambda: sweep(f, CX - 36, GROUND - 60, 84, 5.6, 3.75, 13, 1.))
    if i == 5:
        behind(f, lambda: [sweep(f, CX - 46, GROUND - 56, 104 - 6 * k, 4.4, 2.75, 3.4 - .6 * k, 1.) for k in range(2)]); u = ((X - CX + 142) * .9 + (Y - GROUND + 36) * -.44) / 40; v = (X - CX + 142) * .44 + (Y - GROUND + 36) * .9; f.glow(np.where((np.abs(u) < 1) & (np.abs(v - 3 * u * u) < 4.2 * np.clip(1 - u * u, 0, 1) ** .8), 1.12 - .5 * np.abs(u), 0) * (~f.solid), STEELARC); dust(f, CX - 34, GROUND - 1, 9, 56, 1., 2)                         # one cut, as thin as she says
    if i == 6: dust(f, CX - 34, GROUND - 2, 9, 62, .7, 2)
    return f
CT = steps(BASE, None, dict(back=1, e=(-44, -50), h=(-34, -42), ka=-2.6, head=(0, 1, .02), brow=.6, look=(-1.4, 1.)), dict(back=0, knife=0, e=(-51, -46), h=(-54, -60), ka=-1.6, jelly=(-54, -66, 3., 1.), head=(-1, 1, -.05), brow=1., look=(-1.9, .6), jig=(1, 1)), dict(h=(-53, -63), jelly=(-53, -69, -3.4, 1.), tongue=.45, head=(-2, 1, -.08), look=(-1.9, .2)), dict(e=(-50, -52), h=(-42, -76), ka=-1.2, jelly=(-41, -81, 2., 1.), tongue=0., jaw=1., head=(-1, 1, .02), eyes=1.05, look=(-1.8, .6)), dict(e=(-46, -56), h=(-39, -65), jelly=(-36, -71, 7., .55), jaw=1.25, head=(-3, 1, -.10), eyes=.9), dict(e=(-51, -48), h=(-52, -62), jelly=(-52, -68, 0., 0.), jaw=0., cheeks=1., eyes=0., brow=1.2, head=(0, 0, .06), fat=1.02, jig=(0, 2)), dict(cheeks=.8, head=(1, -1, -.04), fat=1.04, jig=(0, -2), h=(-52, -60), jelly=(-52, -66, 0., 0.)), dict(cheeks=0., y=3, fat=1.12, sq=1.03, eyes=1.1, brow=1.4, jaw=.3, head=(0, -3, .0), jig=(0, -4), look=(-.8, -.8), cap=2, pan=1.), dict(y=0, fat=1.06, sq=.98, jaw=0., tongue=.8, eyes=0., head=(0, 1, .05), jig=(0, 4), cap=-1, pan=-.8, jelly=(-52, -65, 0., 0.)), dict(jelly=None, back=1, e=(-44, -50), h=(-36, -44), ka=-2.6, knife=1, fat=1.02, sq=1., eyes=.8, tongue=.95, jig=(0, -1), brow=.3, head=(0, 0, .02), cap=0, pan=.3), None)
LOVE = ('0110110', '1111111', '1111111', '0111110', '0011100', '0001000')
def heart(f, x, y, z, k):
    m = np.zeros((H, W), bool); x, y = round(x), round(y)
    for v, row in enumerate(LOVE):
        for u, on in enumerate(row):
            if on == '1': m[y + v * z:y + (v + 1) * z, x + u * z:x + (u + 1) * z] = True
    f.glow(np.where(m & ~grow(f.solid), k * (1.1 - .35 * ((Y - y) / (6 * z))), 0), WARM)
def cast(i):
    if i in (0, 11): return idle(0)
    f = figure(**CT[i])
    if i in (3, 4):                                                # what it smells of
        for n in range(2): m = tube([(CX - 58 + 7 * n, GROUND - 90 + (i - 3) * 6), (CX - 54 + 7 * n, GROUND - 98), (CX - 60 + 7 * n, GROUND - 106), (CX - 54 + 7 * n, GROUND - 114 - 4 * n)], (.6, 1.1, .5), 30)[0]; f.glow(np.where(m & ~f.solid, .7, 0), WARM)
    if 5 <= i <= 9:
        k = {5: .55, 6: .8, 7: .95, 8: 1., 9: .6}[i]               # it was only short of sugar: hearts, and a pinch of it over everything
        for n, (x, z, o) in enumerate(((-66, 1, .1), (-44, 2, .55), (26, 1, .35), (44, 2, .0), (66, 1, .7), (-82, 1, .85))): u = ((i - 5) * .17 + o) % 1.; heart(f, CX + x + 3 * math.sin(n * 2 + i), GROUND - 48 - 64 * u, z, k * (1. - .55 * u))
        sparks(f, [(CX - 78 + (n * 37) % 160, GROUND - 124 + ((n * 23) + (i - 5) * 13) % 96, 1.15 if (n + i) % 3 == 0 else .85) for n in range(20) if not f.solid[int(GROUND - 124 + ((n * 23) + (i - 5) * 13) % 96), int(CX - 78 + (n * 37) % 160)]], WARM)
    return f
HT = steps(BASE, dict(x=6, lean=11, sq=.98, head=(4, -2, .20), jaw=.9, eyes=.35, brow=1.4, jig=(10, -3), e=(-50, -57), h=(-60, -74), ka=-2.3, cap=4, pan=-2., f1=(-18, -6), ham=(14, -44, .3)), dict(x=12, lean=16, sq=.95, wide=1.03, head=(6, -1, .30), jaw=1.1, jig=(14, 4), h=(-60, -78), ka=-2.5, cap=5, pan=-2.6, f1=(-21, -11)), dict(x=11, lean=4, sq=.95, wide=1.03, head=(0, 1, .02), jaw=.4, eyes=.9, brow=1., jig=(-10, 2), e=(-51, -49), h=(-54, -65), ka=-1.9, cap=-4, pan=2., f1=(-15, 0), ham=(13, -42, .1)), dict(x=7, lean=-1, sq=.99, wide=1., head=(-1, 0, -.04), jaw=0., eyes=.7, brow=-1.2, jig=(7, -2), cap=2, pan=-1.2, h=(-50, -64), ka=-1.8, look=(-1.4, .2)), dict(x=4, lean=0, sq=1., jig=(-4, 1), eyes=.7, brow=-1.3, cap=-1, pan=.8, head=(0, 0, 0), e=(-50, -47), h=(-49, -65)), dict(x=1, jig=(2, 0), brow=-.4, eyes=.9, cap=.5, pan=-.3, ham=BASE['ham'], ka=-1.85, look=(-.8, .3)), None)
def hurt(i): return idle(0) if i == 6 else figure(**HT[i])
# she goes over like a tower, on her belly, and her belly does not agree
DT = steps(BASE, dict(HT[0]), dict(HT[1]), dict(x=11, lean=7, sq=.97, head=(3, 0, .16), eyes=1.1, look=(1.2, -1.2), brow=1.4, jaw=.5, jig=(-9, 2), e=(-51, -50), h=(-56, -64), ka=-2.6, cap=-3, pan=1.6, f1=(-15, 0)), dict(x=9, lean=-3, ham=None, loose=(50, -32, .9), knife=0, e=(-47, -62), h=(-50, -84), e2=(47, -62), h2=(44, -86), look=(-1.4, -.8), jig=(7, -1), cap=3, pan=-1.4, head=(0, 0, .02)), dict(x=5, rot=-.24, knife=2, loose=(56, -12, 1.5), lean=-5, jaw=.8, jig=(-5, 0), f2=(16, -5), pan=1.), dict(x=-4, y=5, rot=-.80, loose=(58, -11, 1.7), jaw=1.1, e=(-40, -74), h=(-44, -98), f1=(-14, -4), f2=(16, -9), jig=(-2, 3), cap=2, pan=2.), dict(x=-14, y=4, rot=-1.50, wide=.94, jig=(10, 0), e=(-30, -82), h=(-33, -104), e2=(42, -72), h2=(46, -94), f1=(-17, 8), f2=(17, 6), eyes=0., jaw=.7, cap=-3, pan=-2.4), dict(x=-15, y=17, rot=-1.62, wide=1.03, jig=(-9, 0), jaw=.9, eyes=1., look=(0, 0), f1=(-20, 9), f2=(20, 4), cap=4, pan=2.), dict(x=-16, y=7, rot=-1.40, wide=.98, jig=(6, 0), jaw=.4, eyes=.4, f1=(-14, 8), f2=(17, 6), cap=-2, pan=-1.), dict(x=-15, y=9, rot=-1.60, wide=1., jig=(-3, 0), jaw=.2, eyes=.2, f1=(-16, 8), f2=(16, 9), cap=1, pan=.6), dict(x=-15, y=8, rot=-1.50, jig=(1, 0), eyes=0., jaw=0., brow=.4, cap=0, pan=0., tongue=.5), dict(rot=-1.53, tongue=.45), dict(rot=-1.51, tongue=.4))
def death(i):
    f = figure(**DT[min(i, len(DT) - 1)])
    if i in (6, 7, 8): dust(f, CX - 18, GROUND - 1, 13, 74, (1.6, 1.2, .7)[i - 6], 4)
    f.gone = {11: .10, 12: .27, 13: .47, 14: .68, 15: .90, 16: 9}.get(i, 0); return f
CLIPS = dict(idle=(idle, 24), attack=(attack, 10), cast=(cast, 12), hurt=(hurt, 7), death=(death, 17)); STRIKES = dict(attack=[5]); VOICE, LIGHT, BITS = 'hag', WARM, CREAM
