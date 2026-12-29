"""Oveja Número Mil: nine hundred and ninety-nine went before her, over the same fence, for the same insomniac. She leans on it now, and waits for him."""
import kit; CANVAS = (300, 172, 178, 150); kit.canvas(*CANVAS)
from kit import *
WOOL = ramp('4a4370', '7d78a6', 'b3b0cc', 'dcd8e0', 'f7f0e4', 'fffdf4'); FACE = ramp('0d0a18', '1f1a30', '383150', '5a5074', '857a9c'); WOOD = ramp('24141c', '513029', '8a5636', 'bf8648', 'e6bb74'); SATIN = ramp('0d2f3e', '14697a', '22a8a4', '7fe6cc')
RED = ramp('6a1428', 'c92c3c', 'ff7468'); GRASS = ramp('24481e', '5f9a30', 'b4d850'); BONE = ramp('7a6470', 'd4c4b0', 'fffaea'); DREAM = ramp('2c2468', '5650c0', '8f9cf4', 'd0e2ff', 'ffffff')
PALETTE = WOOL + FACE + WOOD + SATIN + RED + GRASS + BONE
DIGIT = {'1': ('.#.', '##.', '.#.', '.#.', '.#.', '.#.', '###'), '0': ('.##.', '#..#', '#..#', '#..#', '#..#', '#..#', '.##.')}
#  x, y, rot: where she is and how much she turns about her belly; near, far: elbow and hoof of each arm; l1, l2: near and far leg, knee and hoof; head: moved and turned; lid: how much of the eye it eats; jaw; mask: 0 on her forehead, 1 over her eyes; fence: where it stands and how it leans; puff: how much the wool swells; fluff: tufts in the air
BASE = dict(x=0., y=0., rot=0., sq=1., wide=1., near=((-28., -36.5), (-23., -52.)), far=((26., -51.), (22., -35.)), l1=((-2., -10.), (-6., 0.)), l2=((14., -13.), (2., -3.)), head=(0., 0., 0.), lid=.52, jaw=0., brow=0., look=0., ears=0., mask=0., fence=(-38., 0., 0.), puff=0., bib=0., straw=0., fluff=(), front=1, curl=0.)
CURLS = [(math.cos(k * tau / 13 + .3) * 20.5, math.sin(k * tau / 13 + .3) * 19.5, 7.6 + 1.3 * ((k * 5) % 3 - 1), k) for k in range(13)] + [(11, -12, 8, 11), (-3, -13, 8, 12), (13, 1, 8.4, 13), (3, -3, 8, 14), (-10, 4, 9, 15), (10, 12, 8, 16), (-2, 9, 8, 17)]
def decal(f, art, o, c, s, on, col):                              # letters and other small things, stuck to a face that turns
    u, v = (X - o[0]) * c + (Y - o[1]) * s, -(X - o[0]) * s + (Y - o[1]) * c; h, w = len(art), len(art[0]); i, j = np.floor(v).astype(int), np.floor(u).astype(int); g = (i >= 0) & (i < h) & (j >= 0) & (j < w); m = np.zeros((H, W), bool); A = np.array([[q == '#' for q in r] for r in art]); m[g] = A[i[g], j[g]]; f.flat(m & on, col)
NUMBER = ['.'.join(z) for z in zip(*(DIGIT[q] for q in '1000'))]
def figure(**kw):
    p = dict(BASE); p.update(kw); f = Fig(); cr, sr = math.cos(p['rot']), math.sin(p['rot'])
    def at(q):
        a, b = q[0] * p['wide'] - 4, q[1] * p['sq'] + 42; return (CX + p['x'] + 4 + a * cr - b * sr, min(GROUND + .6, GROUND + p['y'] - 42 + a * sr + b * cr)) + tuple(q[2:])
    P = lambda *L: [at(q) for q in L]
    def hoof(a, b, lo):                                           # two toes, at the end of whatever comes from a to b
        r = math.atan2(b[1] - a[1], b[0] - a[0]); c, s = math.cos(r), math.sin(r); K = lambda *L: [(b[0] + u * c - v * s, min(GROUND + .6, b[1] + u * s + v * c)) + tuple(z) for u, v, *z in L]
        f.form(K((-4, -2.6), (-1, -3.4), (3.4, -2.8, 1), (3.4, 2.8, 1), (-1, 3.4), (-4, 2.6)), FACE, 3, .10 + lo, line=FACE[0]); f.stroke(K((0, 0), (3.6, 0)), FACE[0], .6); f.stroke(K((-1.6, -2.2), (1.8, -2)), FACE[4], .5)
    def leg(L, hip, lo):
        k, e = at(L[0]), at(L[1]); h = at(hip); f.limb([h, ((h[0] + k[0]) / 2 + 1, (h[1] + k[1]) / 2), k, (e[0] + (k[0] - e[0]) * .3, e[1] + (k[1] - e[1]) * .3)], (5.4, 4.2, 2.9, 2.2), FACE, lo, n=30); hoof(k, e, lo)
    def arm(L, sh, lo):
        k, e = at(L[0]), at(L[1]); h = at(sh); f.limb([h, ((h[0] + k[0]) / 2, (h[1] + k[1]) / 2 + 1), k, (k[0] + (e[0] - k[0]) * .7, k[1] + (e[1] - k[1]) * .7)], (5.2, 4.2, 3.2, 2.2), FACE, lo, lambda q, d: .10 * (q > .62), n=30); hoof(k, e, lo + .08)
    def curls(L, o, k, lo=0.):
        for x, y, r, j in L:
            q = at((o[0] + x * k, o[1] + y * k)); m, v, nx, ny = ball(q[0], q[1], r, r); f.part(m, WOOL, .84 * v + .20 - .006 * (q[0] - at(o)[0]) - .009 * (q[1] - at(o)[1]) + lo, .6, line=WOOL[1])
            a = j * 1.9 + p['curl']; f.stroke([(q[0] + math.cos(a + u) * r * w, q[1] + math.sin(a + u) * r * w) for u, w in ((0, .66), (1.4, .60), (2.8, .46), (4.2, .24))], WOOL[2], .55, m)
    def fence():
        fx, fy, fr = p['fence']; F = about((0, 0), fr, (fx, fy)); Q = lambda *L: [(CX + a, min(GROUND + .6, GROUND + b)) + tuple(z) for a, b, *z in (F(q) for q in L)]
        for y in (-29, -16):
            m = f.form(Q((-17, y - 2.6, 1), (-6, y - 3.2), (6, y - 2.4), (17, y - 3, 1), (16.4, y + 2.6, 1), (5, y + 3), (-6, y + 2.4), (-17.6, y + 3, 1)), WOOD, 3, .06, .12); f.stroke(Q((-14, y - .4), (-4, y + .6), (6, y - .2), (14, y + .6)), WOOD[1], .5); f.stroke(Q((-15, y - 1.8), (-5, y - 2.2), (4, y - 1.6)), WOOD[4], .5)
        for x, h in ((-10, 37), (10, 35)):
            f.form(Q((x - 3.6, 0, 1), (x - 3.4, -h + 5), (x, -h, 1), (x + 3.4, -h + 5), (x + 3.6, 0, 1)), WOOD, 4, .10, .14); f.stroke(Q((x + .8, -h + 7), (x + 1.2, -20), (x + .4, -4)), WOOD[1], .5)
            for y in (-29, -16): q = Q((x - .6, y))[0]; f.flat(np.hypot(X - q[0], Y - q[1]) < 1.1, FACE[0]); f.flat(np.hypot(X - q[0] + .5, Y - q[1] + .6) < .6, FACE[4])
        for k in range(5): q = Q((-13 + 6.4 * k, 0))[0]; f.form([(q[0] - 1.6, q[1] + .4), (q[0] - 2 + k % 3, q[1] - 5 - k % 2, 1), (q[0] + 1.6, q[1] + .4)], GRASS, 2, .2)
        f.form(Q((-12, -14.6), (-7, -16.4), (-7.4, -12), (-10, -7), (-12, -9)), WOOL, 3, .1)                # what the other nine hundred left on it
    if p['fence'] and p['front'] == 0: fence()
    arm(p['far'], (20, -58), -.10); leg(p['l2'], (12, -22), -.12)
    g = 1 + .16 * p['puff']; curls([(0, 0, 7.4, 3), (5, 4, 5.6, 5)], (31 * g, -41), 1); leg(p['l1'], (0, -20), .04)
    curls(CURLS, (4, -43), g)
    # the number they gave her, with its pins
    b = p['bib']; B = about((-2, -48), b); Q = P(*[B(q) for q in ((-15, -48), (11, -48), (11, -32), (-15, -32))]); m = f.slab(Q, BONE, .86, .1, .12, line=WOOL[0]); a = math.atan2(Q[1][1] - Q[0][1], Q[1][0] - Q[0][0]); c, s = math.cos(a), math.sin(a); k = lambda u, v: (Q[0][0] + u * c - v * s, Q[0][1] + u * s + v * c)
    f.flat(m & ((-(X - Q[0][0]) * s + (Y - Q[0][1]) * c) < 2.4), RED[1]); decal(f, NUMBER, k(4, 5), c, s, m, RED[1])
    for u, v in ((1, 1), (24, 1), (1, 14.4), (24, 14.4)): q = k(u, v); f.stroke([(q[0] - 1.6, q[1] - 1), (q[0] + 1.4, q[1] + .8)], FACE[4], .5)
    # head: long, black, and up since who knows when
    o, d = (-15, -68), p['head']; T = about(o, d[2], d[:2]); K = lambda *L: P(*[T((o[0] + q[0], o[1] + q[1]) + tuple(q[2:])) for q in L]); j, er = p['jaw'], p['ears']
    if p.get('back'): arm(p['near'], (-8, -56), .06)
    f.form(K((-6, -5), (-12, -8 - er), (-20, -6 + er * 3), (-24, 0 + er * 7, 1), (-17, 1 + er * 4), (-9, 0)), FACE, 3, -.02)
    f.limb(P((2, -56), (-3, -61)) + K((1, 1)), (8, 7, 7), FACE, -.1, n=16); curls([(-13, 4, 6, 1), (9, -2, 7.4, 4), (-5, 5, 6.6, 6), (4, 6, 7, 2)], (0, -61), 1)
    if j > .05: f.form(K((-15, 9), (-16, 13 + 7 * j), (-10, 16 + 9 * j), (-2, 13 + 6 * j), (3, 6)), FACE, 3, -.02); f.flat(ring(K((-15, 8), (-14.4, 12 + 6 * j), (-9.6, 14 + 7.4 * j), (-3.6, 11 + 5 * j), (-1, 6))), RED[0]); f.form(K((-12, 13 + 5 * j), (-8.6, 9.6 + 4 * j), (-4, 10.6 + 4 * j), (-6, 13.4 + 6 * j)), RED, 2, .2)
    h = f.form(K((-9, -10), (0, -14), (8, -11), (11, -3), (8, 5), (1, 9), (-5, 13), (-13, 14.6), (-18, 11), (-17.6, 5), (-14, -2)), FACE, 8, .06, .08)
    f.form(K((-18.4, 6), (-15.6, 3.4), (-11, 5), (-10.6, 10), (-14, 14), (-18, 11.4)), FACE, 3, .16, line=FACE[2]); q = K((-15.6, 7.4))[0]; f.flat((np.abs(X - q[0]) < .8) & (np.abs(Y - q[1]) < 1.2), FACE[0]); f.stroke(K((-17, 10.4), (-14, 11.6), (-9, 10.6 - 1.4 * p['brow']), (-3, 7.4)), FACE[0], .7)
    if j > .05: f.teeth(K((-13.6, 11.4))[0], K((-7, 10.4))[0], 3, 3, BONE, .95)
    f.form(K((-9, -10), (-6, -17), (1, -19), (8, -16), (11, -9), (6, -8), (0, -9.4), (-5, -8.4)), WOOL, 5, .10, line=FACE[0])
    for u, v, r in ((-5, -12.6, 4.6), (7, -11.6, 4.8), (1, -15.4, 5.4)): q = K((u, v))[0]; mm, vv, _, _ = ball(q[0], q[1], r, r); f.part(mm, WOOL, .66 * vv + .36, .5, line=WOOL[1])
    # eyes: two eggs, two bags, and lids that weigh a pound each
    for u, v, w in ((-9.4, -2.4, 3.9), (.6, -3, 4.6)):
        q = K((u, v))[0]; f.stroke(K((u - w, v + 3.4), (u - .4, v + 6.8), (u + w * .9, v + 3.8)), FACE[4], .7); f.stroke(K((u - w + 1.6, v + 5.6), (u, v + 8), (u + w * .7, v + 5.8)), FACE[3], .5)
        e = np.hypot((X - q[0]) / w, (Y - q[1]) / (w * 1.02)) < 1; f.part(e, BONE, .92 - .02 * (Y - q[1]), .3, line=FACE[0]); g = np.hypot(X - q[0] + 1.4 - p['look'] * 2, Y - q[1] - 1.2) < 1.35; f.flat(g & e, FACE[0])
        lt = p['lid'] * 2 * w - w; sl = (.20 if u > -5 else -.20) * (1 - 2.4 * p['brow']); L = e & (Y - q[1] < lt + sl * (X - q[0])); f.flat(L, FACE[3]); f.flat(L & ~np.roll(L, -1, 0) & e, FACE[1])
    # satin mask, with better eyes than hers
    z = p['mask']; M = K((-13 - 2 * (1 - z) + 2 * z, -9.6 + 6.6 * z), (-7, -13 + 6.4 * z), (-3.4, -11.4 + 6.4 * z), (1, -13.4 + 6.4 * z), (8, -11.6 + 6.8 * z), (8.6, -6.4 + 7 * z), (3, -3.4 + 5.4 * z), (-3, -6.4 + 7 * z), (-8, -3.8 + 6 * z), (-13, -5.4 + 6.4 * z)) if z > .05 else K((-12.4, -13), (-9, -17.4), (-1.4, -17), (6, -18.6), (12, -15), (12, -10), (6, -8), (-.6, -11), (-5.6, -8), (-11, -8.8))
    f.form(M, SATIN, 4, .10); v0 = -13.4 if z <= .05 else -8 + 6.6 * z; f.stroke(K((-12, -13), (-9, -17), (-1.4, -16.6), (6, -18), (11.4, -14.8)), SATIN[3], .5) if z <= .05 else None
    for u in (-5.4, 5): f.stroke(K((u - 2.6, v0 - .6), (u, v0 + 1.4), (u + 2.6, v0 - .6)), SATIN[0], .6); [f.stroke(K((u + a, v0 + 1 - abs(a) * .3), (u + a * 1.5, v0 + 2.8 - abs(a) * .3)), SATIN[0], .45) for a in (-1.8, 0, 1.8)]
    f.form(K((6, -7), (13, -11 - 2 * er), (21, -8 + er * 2), (27, -1 + er * 8, 1), (19, 1 + er * 5), (9, -1)), FACE, 3, .10); f.form(K((10, -6), (15, -7.6 - er), (21, -4 + 3 * er), (17, -2 + 3.4 * er)), RED, 2, -.02, line=FACE[1])
    t = p['straw']
    if t is not None: f.limb(K((-11, 11.4), (-19, 12.6 + t), (-26, 10 + 2.4 * t), (-30, 6 + 4 * t)), (.8, .8, .7, .7), GRASS, .3, n=40); q = K((-30, 6 + 4 * t))[0]; f.form([(q[0] + 1, q[1] + 2), (q[0] - 2.4, q[1] + .4), (q[0] - 3.4, q[1] - 4.6, 1), (q[0] + 1, q[1] - 2)], GRASS, 2, .3)
    if p['fence'] and p['front'] == 1: fence()
    if not p.get('back'): arm(p['near'], (-8, -56), .06)
    if p['fence'] and p['front'] == 2: fence()
    for x, y, r in p['fluff']: f.orb(CX + x, min(GROUND - r * .7, GROUND + y), r, r * .85, WOOL, .3, line=WOOL[1])
    f.p = p; return f
    # what she dreams of: the other ones
SHEEP = ('....###.###....', '...#########...', 'oo.##########..', 'ooo.##########.', 'ooo.##########.', '.o..#########..', '.....#######...', '....o.o..o.o...', '...o..o...o..o.')
def dreamt(f, x, y, k):
    x, y = CX + x, GROUND + y; i, j = np.floor(Y - y).astype(int) + 4, np.floor(X - x).astype(int) + 7; g = (i >= 0) & (i < 9) & (j >= 0) & (j < 15); hot = np.zeros((H, W)); A = np.array([[{'.': 0, '#': .92, 'o': .5}[q] for q in r] for r in SHEEP]); hot[g] = A[i[g], j[g]]; f.glow(hot * k * (~f.solid), DREAM)
def snore(f, x, y, z):                                            # a Z, of the size it is
    x, y = CX + x, GROUND + y; g = (np.abs(X - x) < z) & (np.abs(Y - y) < z) & ((np.abs(np.abs(Y - y) - z + .8) < .8) | (np.abs((X - x) + (Y - y)) < 1.1)); f.glow(np.where(g, .8, 0) * (~f.solid), DREAM)
def idle(i):                                                      # she nods off, and wakes with a start: nobody has given her permission
    t, b, l, l2, l3 = sway(i); nod = {7: .1, 8: .25, 9: .45, 10: .65, 11: .8, 12: .9, 13: 1., 14: 1., 15: 1.05, 16: 1.}.get(i, 0); up = {17: 1., 18: .7, 19: .35, 20: .12}.get(i, 0)
    f = figure(sq=1 + .012 * b, wide=1 - .008 * b, head=(-1.2 * nod + .8 * up, .3 - .6 * b + 3.2 * nod - 3. * up, -.13 * nod + .10 * up + .015 * l), lid=min(1., .52 + .5 * nod) * (1 - .8 * up) if i not in (2, 3) else (.95, .8)[i - 2], near=((-28, -36.5), (-23 - .6 * nod, -52 + 2.8 * nod - 1.6 * up)), far=((26 + .4 * l, -51 - .5 * b), (22, -35)), l2=((14, -13), (2, -3 - {21: 2.4, 22: 0, 23: 2.4}.get(i, 0) * .8)), ears=.10 * l2 + .5 * nod - .9 * up, straw=1.6 * l3 + 1.8 * nod - 2 * up, puff=.12 * b, curl=.12 * l, brow=.5 * up, bib=.02 * l2)
    if 11 <= i <= 16: k = i - 11; snore(f, -40 - 1.6 * k, -70 - 4 * k, 2 + .34 * k)
    return f
AT = steps(BASE, None, dict(x=7, sq=.95, near=((-26, -44), (-34, -32)), far=((24, -46), (16, -34)), l1=((-6, -10), (-12, 0)), l2=((14, -12), (10, 0)), head=(2, 1, .06), lid=.36, brow=.4, straw=-1), dict(x=20, sq=.88, rot=.16, near=((-22, -48), (-22, -32)), far=((22, -44), (10, -32)), l1=((-10, -12), (-13, -3)), l2=((16, -12), (17, -2)), head=(3, 3, -.02), lid=.25, brow=1., ears=.4, straw=2), dict(x=31, sq=.82, rot=-.20, near=((-18, -34), (-26, -20)), far=((14, -30), (4, -22)), l1=((-8, -16), (0, -3)), l2=((18, -16), (20, -3)), head=(0, 8, .14), lid=.18, ears=.9, bib=-.12, puff=-.2, straw=3),
    dict(x=-34, y=-46, sq=1.10, wide=.94, rot=-1.16, near=((-23, -68), (-26, -85)), far=((4, -74), (6, -90)), l1=((-2, -4), (4, 12)), l2=((14, -6), (22, 8)), head=(13, -4, 1.04), jaw=.5, lid=.12, ears=-.9, bib=.22, puff=.1, straw=None, front=0, fluff=((14, -58, 2.2), (4, -44, 1.8))), dict(x=-79, y=-3, sq=.94, wide=1.04, rot=-1.62, near=((-16, -68), (-27, -78)), far=((8, -72), (6, -88)), l1=((-4, -2), (-6, 14)), l2=((14, -4), (20, 12)), head=(14, 4, 1.36), jaw=.2, lid=.7, bib=-.1, ears=-1., straw=None, fluff=((-96, -66, 2.6), (-76, -76, 2.), (-112, -56, 1.8), (-46, -52, 2.))),
    dict(x=-76, y=13, sq=.92, wide=1.08, rot=-1.50, head=(13, 0, 1.30), jaw=0., lid=.30, l1=((-14, -14), (-22, -2)), l2=((10, -4), (4, 10)), near=((-22, -62), (-29, -72)), far=((8, -70), (-18, -84)), ears=.6, fluff=((-104, -76, 2.6), (-74, -88, 2.), (-120, -48, 1.8), (-40, -40, 2.))), dict(x=-32, y=-40, sq=1.06, wide=.96, rot=-.52, head=(6, 0, .44), near=((-24, -48), (-34, -40)), far=((24, -50), (32, -42)), l1=((-10, -12), (-14, -2)), l2=((12, -10), (14, 2)), lid=.4, brow=.4, ears=-.8, bib=.14, fluff=((-108, -44, 2.6), (-72, -56, 2.), (-122, -16, 1.8))),
    dict(x=4, y=0, sq=.88, wide=1.06, rot=.05, head=(1, 6, .02), near=((-28, -42), (-38, -36)), far=((25, -46), (17, -34)), l1=((-7, -10), (-9, 0)), l2=((15, -12), (12, 0)), lid=.6, brow=.2, ears=.9, bib=0., straw=None, fluff=((-110, -6, 2.6), (-70, -12, 2.)), front=1), dict(x=0, sq=.97, rot=0., wide=1., head=(0, 1.4, 0.), near=((-28, -36.5), (-23, -51)), far=BASE['far'], l1=BASE['l1'], l2=((14, -13), (3, -2)), ears=.2, brow=0., straw=2., fluff=()))
def attack(i):
    if i == 0: return idle(0)
    f = figure(**AT[i])
    if i == 3: dust(f, CX + 56, GROUND - 1, 5, 11, .7, 2)
    if i == 4: sweep(f, CX + 4, GROUND - 34, 72, 5.9, 4.4, 5, .8)
    if i == 5: f.glow(blast(CX - 112, GROUND - 38, 25, 1., 3) * (~f.solid), STEELARC); dust(f, CX - 96, GROUND - 1, 7, 26, 1., 4)
    if i == 6: dust(f, CX - 92, GROUND - 2, 9, 38, .8, 4)
    if i == 8: dust(f, CX + 4, GROUND - 1, 5, 20, .6, 1)
    return f
CT = steps(BASE, None, dict(near=((-26, -42), (-21, -58)), head=(1, -2, .06), lid=.75, puff=.2, straw=1), dict(near=((-24, -48), (-20, -70)), head=(1, -2, .08), lid=.9, mask=.4, puff=.45), dict(near=((-25, -46), (-24, -64)), head=(3, -4, .22), mask=1., puff=.8, ears=-.5, sq=1.03, straw=None), dict(near=((-26, -43), (-37, -39)), head=(-4, -1, -.04), jaw=1., puff=1., ears=.7, sq=1., bib=.05), dict(head=(-5, 1, -.10), jaw=1.15, bib=-.04), dict(head=(-4, 0, -.04), jaw=1., bib=.04), dict(head=(-5, 1, -.10), jaw=1.15, bib=-.03), dict(head=(-3, 0, 0.), jaw=.6, puff=.7, bib=0.), dict(head=(0, -1, .04), near=((-25, -46), (-22, -68)), mask=.5, jaw=.1, puff=.4, lid=.8, ears=.2), dict(near=((-27, -40), (-23, -56)), mask=0., head=(0, -.6, .02), jaw=0., puff=.1, lid=.6, ears=0., straw=0.), None)
def cast(i):
    if i in (0, 11): return idle(0)
    f = figure(**CT[i]); q = i - 4
    if -1 <= q <= 5:                                              # nine hundred and ninety-seven, ninety-eight, ninety-nine…
        for k in range(4):
            u = (q * .20 + k * .27 + .10); z = max(0, min(1, (u % 1.08) / 1.0)); a = min(1, z * 5, (1 - z) * 5); hop = abs(math.sin(math.pi * (z * 1.0)))
            if a > .25: dreamt(f, 56 - 126 * z, -62 - 46 * hop, a)
    if 0 <= q <= 4:
        m = K_mouth(f)
        for k in range(3): r = 9 + 7 * k + 2.5 * (q % 2); d, an = np.hypot(X - m[0], Y - m[1]), np.arctan2(Y - m[1], X - m[0]); f.glow(np.where((np.abs(d - r) < 1.1) & (np.abs((an - 2.9 + math.pi) % tau - math.pi) < .55), .85 - .2 * k, 0) * (~f.solid), DREAM)
    return f
def K_mouth(f): d = f.p['head']; return CX - 27 + d[0], GROUND - 53 + d[1]
HT = steps(BASE, dict(x=13, y=-3, rot=.34, head=(4, -3, .34), jaw=.8, lid=0., look=.6, brow=-.4, ears=-1.2, near=((-26, -56), (-40, -62)), far=((26, -58), (36, -66)), l1=((-8, -12), (-18, -4)), l2=((10, -10), (0, -2)), bib=.3, straw=None, fluff=((-26, -58, 2.6), (-20, -72, 2.), (-34, -44, 1.8))), dict(x=21, y=-6, rot=.52, head=(6, -4, .44), jaw=1., near=((-24, -60), (-36, -72)), far=((26, -60), (37, -70)), l1=((-10, -13), (-22, -6)), bib=.4, fluff=((-36, -64, 2.6), (-28, -84, 2.), (-46, -46, 1.8))), dict(x=14, y=0, rot=.14, head=(2, 0, .10), jaw=.4, lid=.25, near=((-28, -50), (-40, -46)), far=((27, -52), (34, -44)), l1=((-4, -10), (-12, 0)), l2=((14, -12), (10, 0)), ears=.4, bib=-.2, fluff=((-44, -56, 2.6), (-34, -74, 2.), (-56, -36, 1.8))), dict(x=8, rot=-.06, head=(0, 2, -.05), jaw=0., lid=.35, look=0., brow=.9, near=((-28, -46), (-38, -36)), ears=.7, bib=.1, fluff=((-50, -36, 2.6), (-40, -54, 2.), (-62, -16, 1.8))), dict(x=3, rot=0., head=(0, 1, 0.), lid=.4, near=((-28, -40), (-26, -50)), far=BASE['far'], l1=BASE['l1'], l2=((14, -13), (4, -2)), ears=.2, bib=0., straw=3., fluff=((-54, -10, 2.6), (-44, -26, 2.))), dict(x=0, near=BASE['near'], head=(0, .4, 0.), l2=BASE['l2'], brow=.4, straw=1., ears=0., lid=.48, fluff=((-56, -1, 2.6), (-46, -4, 2.))), None)
def hurt(i): return idle(0) if i == 6 else figure(**HT[i])
DT = steps(BASE, dict(HT[0]), dict(HT[1]), dict(x=12, rot=.10, head=(1, -1, .12), jaw=.2, lid=.15, near=((-28, -50), (-36, -40)), far=((26, -50), (24, -36)), l1=((-4, -10), (-10, 4)), l2=((14, -12), (12, 0)), ears=.2, bib=-.1, fluff=((-44, -40, 2.6), (-34, -56, 2.), (-58, -20, 1.8))), dict(x=10, rot=.14, head=(3, -4, .34), jaw=1.25, lid=.9, near=((-28, -52), (-30, -68)), ears=-.7, bib=.05, fluff=((-48, -12, 2.6), (-38, -30, 2.))), dict(x=9, rot=.04, head=(0, 1, .04), jaw=.3, lid=.8, near=((-26, -46), (-24, -34)), ears=.5, fluff=((-50, -1, 2.6), (-40, -6, 2.))), dict(x=6, rot=-.12, head=(-2, 5, -.10), jaw=0., lid=.96, mask=.4, near=((-22, -42), (-26, -29)), far=((22, -44), (18, -30)), l1=((-10, -9), (-6, 0)), ears=.9, fluff=()),
    dict(x=6, y=8, rot=-.40, head=(4, 4, .20), mask=1., near=((-26, -44), (-30, -34)), far=((22, -44), (18, -32)), l1=((-14, -14), (-4, -6)), l2=((8, -10), (18, -6))), dict(x=11, y=15, rot=-1.0, head=(11, 2, .84), near=((-25, -48), (-28, -56)), far=((14, -60), (4, -72)), l1=((-16, -26), (-20, -14)), l2=((0, -14), (-8, -4)), ears=.1, wide=1.04, sq=.96, fluff=((-34, -30, 2.2), (42, -52, 2.))), dict(x=15, y=18, rot=-1.42, head=(11, 0, 1.36), near=((-26, -46), (-27, -58)), l1=((-20, -34), (-22, -24)), l2=((-14, -20), (-20, -10)), ears=.3, fluff=((-40, -12, 2.2), (50, -40, 2.))), dict(head=(9, .6, 1.42), puff=.2, fluff=((-44, -1, 2.2), (54, -20, 2.))), dict(puff=.32, fluff=((-44, -1, 2.2), (56, -2, 2.))), dict(puff=.26), dict(puff=.15), dict(puff=.1))
def death(i):
    f = figure(**DT[min(i, len(DT) - 1)])
    if i == 8: dust(f, CX + 14, GROUND - 1, 7, 34, .7, 3)
    if 9 <= i <= 15: [snore(f, -24 - 3 * (i - 9) + 9 * j, -40 - 5 * (i - 9) - 9 * j * 0 + 14 * j, 2.4 + .35 * (i - 9) - 1.2 * j) for j in range(2) if i - 9 - 2 * j >= 0]
    f.gone = {11: .10, 12: .27, 13: .47, 14: .68, 15: .90, 16: 9}.get(i, 0); return f
CLIPS = dict(idle=(idle, 24), attack=(attack, 10), cast=(cast, 12), hurt=(hurt, 7), death=(death, 17)); STRIKES = dict(attack=[5]); VOICE, LIGHT, BITS = 'walrus', DREAM, WOOL
