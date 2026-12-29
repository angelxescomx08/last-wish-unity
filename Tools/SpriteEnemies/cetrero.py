"""Cetrera de la Torre: she has not got off that merlon in years. What for, if the falcon goes and the falcon comes back."""
import kit; CANVAS = (330, 200, 190, 176); kit.canvas(*CANVAS)
from kit import *
CLOAK = ramp('2a0e18', '6c2620', 'b44e20', 'e8872c', 'ffc766'); PLUME = ramp('27304a', '5e6f8e', 'a3b4c6', 'dde8ec', 'ffffff'); SLATE = ramp('10142a', '2a3654', '4d6080', '8197ae', 'b9cad4'); HIDE = ramp('170c14', '3c2220', '6e4028', 'a86c38', 'd8a25a'); TUNIC = ramp('0a1f28', '15434a', '26706c', '4fa28c')
SKIN = ramp('2c1420', '743c34', 'b8744c', 'e4a86c', 'f8d49c'); STONE = ramp('14142a', '34385a', '5a6284', '8b96ae', 'bccad6'); HAIR = ramp('120a16', '2e1a28', '5a3040', '8e5458'); HORN = ramp('5a3010', 'c8861c', 'ffcf48', 'fff2b0'); MEAT = ramp('4a0c1c', 'a82436', 'ec6a5a'); EYES = ramp('6a2a08', 'd8761a', 'ffbe3a', 'fff2b8')
PALETTE = CLOAK + PLUME + SLATE + HIDE + TUNIC + SKIN + STONE + HAIR + HORN + MEAT
SEAT = -32.
#  lean: she, from the seat up; bob; head (dx, dy, turn); e, h: elbow and glove of the falcon's arm; e2, h2: her other arm; swing: the leg that hangs; braid; hem: the cloak; slump: she slides down the stone
#  b: middle of the falcon and its turn; wn, wf: wrist and tip of its near and far wing from the middle of the bird, or None when folded; flip -1: it looks the other way; front 1: it passes in front of her, 2: only its near wing does; tr: where the feathers near the body point; bh: its head (dx, dy, turn); beak; claw: legs (dx, dy) and how open; tail; prey: what it brings back
BASE = dict(lean=0., bob=0., head=(0., 0., 0.), e=(-17., -53.), h=(-36., -60.), e2=(12., -47.), h2=(-6., -42.), swing=0., braid=0., hem=0., eyes=.75, brow=0., jaw=0., whistle=0., meat=1., k2=0., slump=0.,
            b=(-37., -78., .04), wn=None, wf=None, tr=1.45, bh=(0., 0., 0.), beak=0., claw=(0., 0., 0.), tail=0., beye=1., prey=0., front=0, nobird=0, flip=1, plumes=(), stretch=1.)
def figure(**kw):
    p = dict(BASE); p.update(kw); f = Fig(); F = lambda *L: [(CX + q[0], min(GROUND + .6, GROUND + q[1])) + tuple(q[2:]) for q in L]; sl = p['slump']
    def at(q):
        u = max(0., (SEAT - q[1]) / 52.); return (CX + q[0] + p['lean'] * u ** 1.3 + 6 * sl, GROUND + q[1] - p['bob'] * u + 17 * sl * min(1, u * 3)) + tuple(q[2:])
    P = lambda *L: [at(q) for q in L]; hm = p['hem']
    # the merlon: her seat, her table and her bed
    f.slab(F((-23, -31), (-23, 0), (33, 0), (33, -31)), STONE, .50, .30, .1)
    for y, xs in ((-22, (-10, 8, 26)), (-12, (-17, 1, 19)), (-2, ())): f.stroke(F((-23, y), (33, y)), STONE[0], .8, None, 120); f.stroke(F((-23, y + 1.2), (33, y + 1.2)), STONE[3], .55, None, 120); [f.stroke(F((x, y), (x, y - 9)), STONE[0], .7) for x in xs]
    for x, y, r in ((-14, -17, 2.4), (12, -7, 2.), (24, -17, 2.2), (-6, -6, 1.6)): q = F((x, y))[0]; f.flat(np.hypot((X - q[0]) / r, (Y - q[1]) / 1.2) < 1, STONE[1])
    for a in ((24, -30, 22, -17), (29, -30, 28.4, -23), (-19, -30, -19.6, -20)): f.limb(F(a[:2], a[2:]), (1.3, 1.), PLUME, .3, n=16, line=STONE[2])       # the falcon's opinion of the architecture
    f.form(F((-26, -31), (-25, -35), (-12, -37), (6, -36), (24, -37), (35, -35), (37, -30.6), (31, -28), (26, -30), (18, -28.6), (8, -30), (-4, -28.4), (-14, -30), (-22, -28)), PLUME, 3, .16)            # snow
    if p['nobird'] == 0 and p['front'] != 1: falcon(f, p)
    # the cloak behind her, down the back of the stone
    f.form([at((-6, -64)), at((8, -66)), at((18, -60)), at((24, -46))] + F((29 + hm * .3, -34), (36 + hm * .6, -20), (42 + hm, -6, 1), (36 + hm, -9), (33 + hm, -2, 1), (28 + hm * .8, -10), (24 + hm * .8, -4, 1), (18 + hm * .4, -14), (14, -30)) + [at((4, -40))], CLOAK, 9, -.06)
    for L in (((14, -60), (20, -44), (27 + hm * .5, -24), (32 + hm, -8)), ((9, -58), (14, -42), (20 + hm * .4, -26), (24 + hm * .8, -9))): Q = [at(q) if q[1] < -36 else F(q)[0] for q in L]; f.stroke(Q, CLOAK[0], 1.); f.stroke([(x + 1.8, y) for x, y in Q], CLOAK[4], .55)
    # her braid
    br = p['braid']; L = P((8, -76), (17, -72), (22 + br, -60), (24 + 2.4 * br, -47), (25 + 4 * br, -36)); f.limb(L, (4.2, 4.2, 3.8, 3.2, 1.8), HAIR, .1, n=50)
    for v in (.3, .44, .58, .72, .85): q, z = curve(L, v), curve(L, v + .05); a = math.atan2(z[1] - q[1], z[0] - q[0]); f.stroke([(q[0] - math.sin(a) * 3.4 - 1.4 * math.cos(a), q[1] + math.cos(a) * 3.4 - 1.4 * math.sin(a)), (q[0], q[1]), (q[0] + math.sin(a) * 3.4 - 1.4 * math.cos(a), q[1] - math.cos(a) * 3.4 - 1.4 * math.sin(a))], HAIR[0], .6)
    q = curve(L, .93); f.orb(q[0], q[1], 2., 1.8, HORN, .1)
    # far leg, folded up: the elbow that carries the bird rests on its knee
    k2 = p['k2']; f.limb([at((3, -37)), at((-7, -46 + k2)), at((-15, -52 + 2 * k2))], (6.4, 5.8, 4.6), HIDE, -.10, n=26); f.limb([at((-15, -52 + 2 * k2)), F((-15.6, -43))[0], F((-14.6, -35))[0]], (4.6, 4., 3.4), HIDE, -.16, n=24); f.form(F((-10.6, -40), (-10, -33.6), (-16, -33), (-25, -33), (-24.6, -36), (-18.6, -38.6), (-17.6, -41)), HIDE, 3, .02)
    # body: tunic and a belt with everything one needs for not getting down
    f.form([at((-7, -62)), at((-9.4, -52)), at((-9, -42)), at((-6, -35)), at((3, -33)), at((12, -35)), at((14, -46)), at((12, -56)), at((7, -64))], TUNIC, 8, .06); f.stroke(P((-3, -60), (-4, -50), (-3, -42)), TUNIC[0], .7); f.stroke(P((5, -56), (6, -48), (4, -42)), TUNIC[1], .8)
    for y in (-56, -52, -48): f.stroke(P((-5.4, y), (-1.6, y - 1)), HIDE[4], .6)
    f.form(P((-9.4, -43), (1, -40.4), (13.6, -42.4), (13.4, -38.6), (1, -36.6), (-8.8, -39.4)), HIDE, 2, .14); q = P((-3, -40))[0]; f.orb(q[0], q[1], 2., 1.8, HORN, .1); f.form(P((5, -40), (11, -40.6), (12, -34.6), (8, -33), (4.6, -34.6)), HIDE, 2, .2)
    # near leg, that hangs and swings
    s = p['swing']; kx, ky = at((-14, -37)); ax, ay = kx - 1 + 8 * s, ky + 19 - 2 * abs(s); f.limb([at((6, -36)), at((-4, -39)), (kx, ky), ((kx + ax) / 2 - .4, (ky + ay) / 2), (ax, ay)], (6.8, 6.8, 5.6, 4.6, 3.6), HIDE, .08, n=50); f.stroke([at((3, -39)), at((-6, -41)), (kx - 1, ky - 3)], HIDE[4], .5)
    f.form([(ax - 5, ay - 9), (ax + 4.6, ay - 9), (ax + 4, ay), (ax + 4.4, ay + 5), (ax - 1, ay + 5.4), (ax - 9, ay + 5.6), (ax - 13, ay + 3), (ax - 9, ay + .4), (ax - 4, ay - 1.6)], HIDE, 4, -.06); f.form([(ax - 5.6, ay - 10), (ax + 5.2, ay - 10), (ax + 5, ay - 6.4), (ax - 5.4, ay - 6.4)], CLOAK, 2, .06); f.stroke([(ax - 12, ay + 5), (ax + 4, ay + 5)], HIDE[0], .6)
    # the arm of the falcon: a sleeve, and a glove made for somebody bigger
    def glove():
        a, b, c = at((-5, -60)), at(p['e']), at(p['h']); f.limb([a, ((a[0] + b[0]) / 2, (a[1] + b[1]) / 2 + 1), b], (5., 5., 4.6), TUNIC, .02, n=24); u = math.atan2(c[1] - b[1], c[0] - b[0]); x, y = math.cos(u), math.sin(u); n = (y, -x); n = n if n[1] < 0 else (-n[0], -n[1]); L = math.hypot(c[0] - b[0], c[1] - b[1]); G = lambda *W: [(b[0] + x * k * L + n[0] * v, b[1] + y * k * L + n[1] * v) + tuple(z) for k, v, *z in W]
        f.form(G((-.08, 7.4), (.2, 6), (.55, 4.4), (.86, 5), (1.12, 4.4), (1.30, 1), (1.24, -3), (1., -5.4), (.6, -5), (.24, -6.6), (-.02, -9.4, 1), (-.16, -2)), HIDE, 5, .10); f.stroke(G((.04, 6), (.0, 0), (.10, -7)), HIDE[4], .7); f.stroke(G((.24, -4), (.6, -2.6), (.96, -2.8)), HIDE[1], .6)
        for k in (.3, .42, .54, .66): q = G((k, -1.4))[0]; f.flat((np.abs(X - q[0]) < .6) & (np.abs(Y - q[1]) < 1.1), HIDE[4])
        f.stroke(G((1.02, -2), (1.24, -1.4)), HIDE[0], .5); f.stroke(G((1.0, .6), (1.27, .6)), HIDE[0], .5); q = G((.0, -8.6))[0]; f.stroke([q, (q[0] + 1 + hm * .2, q[1] + 6)], CLOAK[3], .7); f.stroke([(q[0] + 1.6 + hm * .2, q[1] + 5), (q[0] + 1 + hm * .3, q[1] + 9.4)], CLOAK[2], 1.2)
    glove()
    if p['nobird'] == 0 and p['front'] != 1: talons(f, p, True)
    # shoulders: the front of the cloak, and a collar of what the falcon drops
    f.form(P((-9, -58), (-8, -64), (0, -67), (10, -66), (17, -58), (17, -48), (12, -45), (6, -49), (2, -57), (-4, -56.6)), CLOAK, 6, .08); f.stroke(P((8, -62), (12, -55), (12, -48)), CLOAK[1], .8)
    for k in range(9): a = math.pi * (.94 - .108 * k); q = P((1 + 11 * math.cos(a), -62.6 + 4.6 * math.sin(a)))[0]; x, y = math.cos(a) * 1.4, 1.; f.form([(q[0] - 2.4, q[1] - 2), (q[0] + 2.4, q[1] - 2), (q[0] + x + 2, q[1] + 3), (q[0] + x * 2, q[1] + 6.4, 1), (q[0] + x - 2, q[1] + 3)], PLUME, 2, .1 - .03 * k + .08 * (k % 2)); f.flat((np.abs(X - q[0] - x * 1.6) < .7) & (np.abs(Y - q[1] - 4) < 1.1), SLATE[1])
    head(f, p, P)
    # her other hand: on the knee with the reward, or at her mouth to whistle
    a, b, c = P((10, -60), p['e2'], p['h2']); f.limb([a, ((a[0] + b[0]) / 2 + .6, (a[1] + b[1]) / 2), b, ((b[0] + c[0]) / 2, (b[1] + c[1]) / 2 + .8), c], (5.6, 5.2, 4.6, 3.6, 2.8), TUNIC, .12, n=40); u = math.atan2(c[1] - b[1], c[0] - b[0]); x, y = math.cos(u), math.sin(u)
    f.form(P((6, -66), (12, -65.6), (17.6, -58), (17, -50), (12, -48), (6.6, -52), (4.6, -59)), CLOAK, 5, .10); f.stroke(P((9, -63), (12.4, -57), (12, -50)), CLOAK[1], .7); f.stroke(P((6.4, -52), (11.6, -48.6), (16.4, -50.4)), CLOAK[4], .6)
    f.form([(c[0] - x * 5 - y * 3.8, c[1] - y * 5 + x * 3.8), (c[0] + x * 1 - y * 3.4, c[1] + y * 1 + x * 3.4), (c[0] + x * 1 + y * 3.4, c[1] + y * 1 - x * 3.4), (c[0] - x * 5 + y * 3.8, c[1] - y * 5 - x * 3.8)], HIDE, 2, .14); q = (c[0] + x * 4.6, c[1] + y * 4.6)
    if p['meat']: mw = p['braid']; f.form([(q[0] - 3, q[1] - .4), (q[0] + 1, q[1] - .4), (q[0] + 2 - mw * .4, q[1] + 7), (q[0] - 1 - mw, q[1] + 12.4), (q[0] - 4 - mw, q[1] + 11), (q[0] - 4, q[1] + 5)], MEAT, 2, .1); f.stroke([(q[0] - 1, q[1] + 2), (q[0] - 1.6 - mw * .5, q[1] + 9)], PLUME[3], .6)
    f.form([(q[0] - 3.4, q[1] - 2.4), (q[0] + 1, q[1] - 3.2), (q[0] + 3.4, q[1] - .4), (q[0] + 1, q[1] + 2.8), (q[0] - 3.6, q[1] + 2.2)], SKIN, 2, .1); f.stroke([(q[0] - 3, q[1] - .4), (q[0] - .4, q[1] - .4)], SKIN[1], .5)
    if p['whistle']: f.limb([(q[0] - 1, q[1] - 1), (q[0] - 5 * x - 3, q[1] - 4)], (1.6, 1.3), SKIN, .1, n=10, line=SKIN[0])
    if p['nobird'] == 0 and p['front'] == 1: falcon(f, p); talons(f, p, False)
    if p['nobird'] == 0 and p['front'] == 2: wing(f, p, p['wn'], .04, -1)
    for x, y, r in p['plumes']: feather(f, CX + x, min(GROUND - 1, GROUND + y), r)
    f.p = p; return f
def feather(f, x, y, r):
    c, s = math.cos(r), math.sin(r); Q = lambda *L: [(x + a * c - b * s, y + a * s + b * c) + tuple(z) for a, b, *z in L]; f.form(Q((-6, 0, 1), (-2, -2), (3, -1.8), (6, 0, 1), (3, 1.6), (-2, 1.8)), PLUME, 2, .16); f.stroke(Q((-5, 0), (5, 0)), SLATE[3], .4); f.flat(np.hypot(X - Q((-3, 0))[0][0], Y - Q((-3, 0))[0][1]) < 1.2, SLATE[1])
def head(f, p, P):
    d = p['head']; H_ = about((1, -64), d[2], (d[0], d[1])); K = lambda *L: P(*[H_(q) for q in L]); j, o = p['jaw'], p['eyes']
    f.limb(K((3, -62), (1, -68)), (4.4, 4.4), SKIN, -.22, n=12)
    if j > .2: f.form(K((-9, -68), (-8.4, -62 + 2 * j), (-4, -60 + 3 * j), (2, -62 + 2 * j), (4, -68)), SKIN, 3, .0)
    h = f.form(K((-10, -72), (-10.4, -78), (-7, -84), (3, -86), (10, -80), (10, -72), (5, -66), (-2, -62.8), (-7.4, -64.4)), SKIN, 7, .08); f.form(K((-9, -75), (-13.6, -72), (-13.4, -69.4), (-9.6, -69), (-7, -70.6)), SKIN, 2, .16); f.stroke(K((-9.4, -69.2), (-12.6, -69.4)), SKIN[1], .5); f.stroke(K((-11.4, -73.4), (-9.6, -71.6)), SKIN[1], .5)
    for e, w in ((-6.8, 2.7), (1.8, 3.6)):
        q = K((e, -75))[0]; g = np.hypot((X - q[0]) / w, (Y - q[1]) / 3.2) < 1; oo = min(1.1, o * (.62 if e < 0 else 1.05)); y = q[1] + 3.2 - 6.4 * oo; f.flat((np.hypot((X - q[0]) / (w + .4), (Y - q[1] + .6) / 3.6) < 1) & h, SKIN[1]); f.flat(g & h, SKIN[0]); f.glow(np.where(g & h & (Y > y), .95, 0), EYES); f.flat(g & h & (Y > y) & (np.abs(X - q[0] + 1.) < 1.05) & (np.abs(Y - q[1] - .4) < 2.1), SKIN[0]); f.flat((np.abs(X - q[0]) < w) & (np.abs(Y - y) < .6) & h, SKIN[0]); f.flat(g & h & (Y < y - .6), SKIN[2])                     # one eye always half shut, for the wind
    b = 1.8 * p['brow']; f.stroke(K((-10.2, -79.4 + b * .2), (-7, -80.4 - b * .4), (-4.4, -79 + b)), HAIR[1], .9); f.stroke(K((-1.8, -79.4 + b), (2.4, -81 - b * .4), (6.4, -79.6 + b * .1)), HAIR[1], .9)
    f.stroke(K((3.4, -70.4), (5.6, -66.6)), SKIN[4], .6); f.stroke(K((4.6, -70.8), (6.8, -67)), SKIN[1], .5)                                                    # what taught her to wear a glove
    if p['whistle']: q = K((-7, -66.6))[0]; f.flat(np.hypot((X - q[0]) / 1.8, (Y - q[1]) / 1.6) < 1, SKIN[0])
    elif j > .2: f.flat(ring(K((-8.4, -67.4), (-4, -68), (1, -67.2), (.4, -63.6 + 2.4 * j), (-3.6, -62.6 + 3 * j), (-7.4, -64 + 2.4 * j))), SKIN[0]); f.stroke(K((-7.4, -66.8), (-1, -67)), PLUME[4], .5)
    else: f.stroke(K((-8, -66.4), (-4, -66.8), (0, -68)), SKIN[0], .7)
    # a cap cut like the hood of a falcon, plume and all
    f.form(K((2, -91), (3, -97), (8, -101), (14, -100, 1), (10, -97.4), (15.6, -95, 1), (8, -93), (13, -90.4, 1), (5, -89)), PLUME, 2, .12); f.form(K((-11.4, -80), (-10, -87), (-4, -92), (4, -92), (11.4, -87), (13.6, -77), (12.4, -69), (9, -66), (8, -72), (7.4, -79), (1, -83.4), (-6, -82.8)), HIDE, 6, .12)
    f.stroke(K((1, -90.4), (-1.6, -86), (-2, -81.6)), HIDE[0], .6); f.stroke(K((3, -90), (8, -84), (9, -74)), HIDE[4], .5); f.stroke(K((-10.8, -80.6), (-5, -83), (1.4, -83.6), (7.4, -79.4)), HORN[1], .8)
    for x, y in ((-7, -84), (3, -85), (10, -78)): q = K((x, y))[0]; f.orb(q[0], q[1], 1.1, 1.1, HORN, .2)
    f.orb(*K((2, -91.6))[0], 2.2, 1.6, HORN, .1)
def frame_of(p): bx, by, r = p['b']; c, s, k = math.cos(r), math.sin(r), p['flip']; return lambda q: (CX + bx + q[0] * k * c - q[1] * s, min(GROUND + .6, GROUND + by + q[0] * k * s + q[1] * c)) + tuple(q[2:])
def wing(f, p, W, lo, side):
    B = frame_of(p); S = B((side * 2 + 1, -8)); w, t = ((CX + p['b'][0] + q[0], GROUND + p['b'][1] + q[1]) for q in W); a0 = math.atan2(t[1] - w[1], t[0] - w[0]); a1 = p['tr'] + .1 * side; L = [S, ((S[0] + w[0]) / 2 + .1 * (w[1] - S[1]), (S[1] + w[1]) / 2 - .1 * (w[0] - S[0])), w, t]; n = 13; da = (a1 - a0 + math.pi) % tau - math.pi
    for k in range(n):                                        # quills: long at the tip, short by the body, every one barred
        u = k / (n - 1); z = curve(L, 1 - .92 * u); a = a0 + da * min(1, u * 1.15); ln = (28 - 13 * u ** .8) * p['stretch']; x, y = math.cos(a), math.sin(a); wd = 4.4 - 1.2 * (k == 0); Q = [(z[0] + x * q * ln - y * v * wd, z[1] + y * q * ln + x * v * wd) for q, v in ((-.1, -1), (.7, -1), (.94, -.5), (1, .1), (.9, .8), (.7, 1), (-.1, 1))]
        v = (X - z[0]) * x + (Y - z[1]) * y; f.part(poly(Q), SLATE if k < 3 else PLUME, (.62 if k < 3 else .74) + lo - .15 * ((v * .2 + .3 * k) % 1 > .62) - .08 * u - .25 * (v > ln * .9), .25)
    def scales(rn, r1, off, u0, u1, up):
        for k in range(rn): z = curve(L, u0 + (u1 - u0) * k / (rn - 1)); a = a0 + da * (.95 - .6 * k / (rn - 1)); x, y = z[0] + math.cos(a) * off, z[1] + math.sin(a) * off; f.orb(x, y, r1, r1 * .95, PLUME, lo + up, line=SLATE[2]); f.flat((np.abs(X - x - math.cos(a) * 1.6) < .7) & (np.abs(Y - y - math.sin(a) * 1.6) < 1.1), SLATE[2])
    scales(9, 4.8, 6.4, .08, .92, 0.); f.limb(L, (4., 3.6, 3., 1.2), PLUME, lo + .10, n=40); scales(9, 3.2, 2.6, .05, .86, .08)
def falcon(f, p):
    B = frame_of(p); V = lambda *L: [B(q) for q in L]
    if p['wf']: wing(f, p, p['wf'], -.16, 1)
    # tail
    tl = p['tail']; T = lambda *L: V(*[(q[0] + tl * max(0, (q[1] - 8) / 22) ** 1.2,) + tuple(q[1:]) for q in L])
    for k in (2, 1, 0, -1): f.form(T((2 + k, 8), (5 + k, 8), (9 + 2.4 * k, 30), (7 + 2.6 * k, 34, 1), (4 + 2.2 * k, 30)), PLUME, 2, -.06 - .05 * k, line=SLATE[1])
    for y in (16, 21.4, 27): f.stroke(T((2 + y * .06, y), (7 + y * .2, y - .6)), SLATE[2], .9)
    # breast, all chevrons
    m = f.form(V((-7, -12), (-10.4, -2), (-9.6, 8), (-4, 15.4), (3, 15), (9, 7), (10, -4), (7, -13), (0, -16)), PLUME, 9, .06)
    for j in range(4):
        for k in range(3): q = B((-7.4 + k * 4.4 + (j % 2) * 2, -5 + j * 4.6)); f.flat(m & ((np.abs(X - q[0]) < 1.3) & (np.abs(Y - q[1]) < .6) | (np.abs(X - q[0]) < .6) & (np.abs(Y - q[1] - .8) < .8)), SLATE[2])
    if not p['wn']:
        w = f.form(V((0, -11), (6, -13), (11.4, -6), (13, 6), (12.4, 17), (9, 29, 1), (6.4, 19), (1.6, 9), (-1.6, 0)), PLUME, 5, -.12)
        for a, b, d in (((2, -5), (6, -2), (11, -4)), ((1.6, 1), (6.4, 4), (12, 2)), ((3.4, 7.4), (7.4, 10), (12.4, 8.6)), ((6, 14), (9, 16), (12, 14.6))): f.stroke(V(a, b, d), SLATE[1], .8, w); f.stroke(V((a[0], a[1] + 1.6), (b[0], b[1] + 1.6), (d[0], d[1] + 1.6)), PLUME[4], .5, w)
        f.stroke(V((6.4, 13), (8.4, 21), (9, 28)), SLATE[0], .7, w)
    if p['wn'] and p['front'] != 2: wing(f, p, p['wn'], .04, -1)
    # head: flat, broad, with the black tear of the falcons
    hx_, hy_, hr = p['bh']; H_ = about((0, -14), hr, (hx_, hy_)); K = lambda *L: V(*[H_(q) for q in L]); g = p['beak']
    if g > .1: f.form(K((-9, -17.6), (-12.6 + g, -14.4 + 3 * g), (-8, -13 + 2 * g), (-5, -16)), SLATE, 2, .0); f.flat(ring(K((-9, -18), (-11.6 + g, -15.4 + 2 * g), (-6, -15.6 + g))), MEAT[1])
    h = f.form(K((-8, -13.6), (-9.8, -19), (-7.4, -25.4), (-1, -27.6), (6, -24.6), (9, -17), (7.4, -10.4), (0, -9)), PLUME, 7, .08)
    f.form(K((-6.4, -26), (-1, -28.4), (6, -25.6), (9.4, -17), (8, -10), (5, -15), (2.6, -21), (-3, -23.4)), SLATE, 3, .16); f.stroke(K((-5.4, -19.6), (-4.8, -15), (-5.4, -11.8)), SLATE[1], 1.5, f.solid)
    f.form(K((-8.4, -22), (-12, -21.4), (-15, -18), (-14.4, -13.4, 1), (-12, -16.2), (-8.6, -16.6)), SLATE, 2, .1); f.stroke(K((-8.6, -21.6), (-11.4, -21), (-9, -18.4)), HORN[2], .9)
    q = K((-4.8, -20.4))[0]; o = p['beye']; f.orb(q[0], q[1], 3.3, 3.2, HORN, .1, line=SLATE[0]); e = np.hypot(X - q[0], Y - q[1]) < 2.4; f.flat(e, SLATE[0])
    if o > .1: f.glow(np.where(e & (np.abs(Y - q[1]) < 2.4 * o), .62, 0), EYES); f.flat(np.hypot(X - q[0] + .4, Y - q[1]) < 1.25, SLATE[0]); f.glow(np.where((np.abs(X - q[0] + 1) < .6) & (np.abs(Y - q[1] + 1.) < .6), 1, 0), EYES)
    f.stroke(K((-8.4, -23.4), (-5, -23.6), (-1.6, -21.4)), SLATE[0], .9)
def talons(f, p, perched):
    B = frame_of(p); dx, dy, op = p['claw']
    for x0, lo in ((3., -.14), (-3.6, .06)):
        a = B((x0, 10)); b = B((x0 + dx * .6, 13.4 + dy * .6)); e = B((x0 + dx, 16.6 + dy)); f.limb([a, b], (4.4, 2.8), PLUME, lo, n=14); f.limb([b, e], (1.7, 1.5), HORN, lo + .1, n=12); u = math.atan2(e[1] - b[1], e[0] - b[0])
        for k in (-1, 0, 1): v = u + k * (.75 + .3 * op); t1 = (e[0] + math.cos(v) * 3.4, e[1] + math.sin(v) * 3.4); w = v + (.5 if k < 1 else -.5) * (1 - op); t2 = (t1[0] + math.cos(w) * 2.6, t1[1] + math.sin(w) * 2.6); f.limb([e, t1], (1.5, 1.2), HORN, lo + .1, n=10); f.stroke([t1, t2], SLATE[0], .75)
    if perched: q = B((-1, 17)); f.stroke([q, (q[0] + 2 - p['tail'] * .3, q[1] + 7), (q[0] + 1 - p['tail'], q[1] + 13)], HIDE[3], .6); f.stroke([(q[0] + 2, q[1]), (q[0] + 5 - p['tail'] * .3, q[1] + 6), (q[0] + 5 - p['tail'], q[1] + 11)], HIDE[2], .6)
    if p['prey']: q = B((-1 + dx, 24 + dy)); k = p['prey']; f.form([(q[0] - 6 * k, q[1] - 4), (q[0] + 5 * k, q[1] - 5), (q[0] + 6 * k, q[1] + 2), (q[0] + 1, q[1] + 8 * k, 1), (q[0] - 5 * k, q[1] + 3)], STONE, 3, .2); f.stroke([(q[0], q[1] - 3), (q[0], q[1] + 4)], HORN[2], .9); f.stroke([(q[0] - 4 * k, q[1] - 1), (q[0] + 4 * k, q[1] - 1.4)], HORN[2], .9)
def idle(i):
    t, b, l, l2, l3 = sway(i); tilt = (0, .26) if 9 <= i <= 12 else (.6, -.24) if 13 <= i <= 16 else (0, 0)                      # birds do not move their heads: they change them
    return figure(bob=.9 * b, lean=.5 * l, head=(-.3 * l, .1 * l2, .02 * l2 + (.03 if 9 <= i <= 16 else 0)), e=(-17, -53 - .3 * l), h=(-36, -60 - 1. * l), b=(-37 + .2 * l2, -78 - 1. * l - .3 * b, .04 + .015 * l2), bh=(tilt[0], 0, tilt[1]), tail=.8 * l3, swing=.42 * l2, braid=.9 * l3, hem=1.6 * l3, h2=(-6, -42 - .4 * l), eyes={5: .35, 6: .05, 7: .4}.get(i, .75), beye=0. if i in (14, 20) else 1., brow=.15 * b)
UPW = dict(wn=((15., -27.), (32., -48.)), wf=((-10., -30.), (-12., -54.)), tr=.9)
AT = steps(BASE, None, dict(lean=4, head=(0, 1, .06), brow=.6, h=(-34, -55), e=(-16, -51), b=(-34, -73, .12), bh=(-1, 1, -.16), swing=-.4, hem=-1, braid=-.6), dict(UPW, lean=9, bob=-2, head=(-1, 1, .0), eyes=.95, brow=1., h=(-31, -47), e=(-14, -48), b=(-32, -65, .18), wn=((16, -18), (34, -30)), wf=((-12, -22), (-24, -38)), tr=1.2, bh=(-2, 2, -.25), swing=-.8, hem=-2, meat=0, h2=(0, -46), e2=(15, -46)), dict(UPW, lean=13, bob=-4, h=(-28, -42), e=(-12, -45), b=(-30, -59, .22), swing=-1., beak=.5, claw=(0, -1, .1), braid=-1.4),
    dict(lean=-9, bob=1, head=(-2, 0, -.06), jaw=.9, brow=1., e=(-24, -61), h=(-47, -72), b=(-80, -86, -1.0), bh=(0, 0, .85), wn=((9, 6), (24, 26)), wf=((-6, 4), (4, 28)), tr=.5, claw=(0, -4, 0.), beak=.7, tail=0., swing=.9, hem=5, braid=2, h2=(10, -52), e2=(20, -52), front=1), dict(UPW, lean=-14, bob=-1, head=(-3, 1, -.1), jaw=1., e=(-26, -58), h=(-50, -62), b=(-101, -42, .42), bh=(-1, 1, -.35), wn=((17, -29), (38, -50)), wf=((-9, -35), (-6, -64)), claw=(-10, -1, 1.), beak=1., tail=-3, swing=1.1, hem=7, braid=2.6), dict(lean=-13, b=(-94, -50, .20), wn=((23, -20), (47, -24)), wf=((-20, -24), (-44, -30)), tr=1.45, claw=(-3, 2, .2), prey=1., bh=(0, 1, -.3), beak=.4, jaw=.5, swing=.6, hem=3, braid=.6),
    dict(lean=-7, head=(-1, 0, 0.), jaw=0., brow=.2, e=(-21, -57), h=(-42, -62), flip=-1, b=(-72, -84, .8), bh=(0, 0, .6), wn=((-8, -24), (-26, -43)), wf=((8, -26), (7, -46)), tr=2.3, claw=(0, -1, 0.), beak=0., swing=-.3, hem=-2, braid=-1.2, h2=(2, -46), e2=(15, -48)), dict(lean=-2, e=(-18, -54), h=(-37, -58), b=(-42, -80, -.12), wn=((-17, -25), (-36, -42)), wf=((13, -28), (20, -52)), tr=1.9, claw=(1, 0, .5), bh=(0, 0, .1), prey=0., swing=.3, hem=-1, braid=-.4), dict(front=0, flip=1, lean=1, e=(-17, -52), h=(-36, -58), b=(-37, -76, .06), wn=((13, -12), (24, 10)), wf=((-12, -14), (-20, 6)), tr=1.6, claw=(0, 0, 0.), bh=(0, 0, 0.), h2=(-5, -42), e2=(12, -47), meat=1., swing=0., hem=0., braid=.3, tail=0))
def behind(f, draw):
    lit, light = f.lit.copy(), f.light.copy(); draw(); f.lit[f.solid] = lit[f.solid]; f.light[f.solid] = light[f.solid]
def loose(i, n=5, o=(-96, -60)): return tuple((o[0] + (k - 2) * 9 + 5 * math.sin(i * 1.1 + k), o[1] - 6 * (k % 3) + (7 + 2 * (k % 2)) * i, .5 * math.sin(i + k * 1.7)) for k in range(n))
def attack(i):
    f = idle(0) if i == 0 else figure(**{**AT[i], 'plumes': loose(i - 5) if 5 <= i <= 8 else ()})
    if i == 4: behind(f, lambda: [sweep(f, CX - 48, GROUND - 40, 58 - 6 * k, 5.3, 4.1, 3., .9) for k in range(3)])
    if i == 5: f.glow(blast(CX - 118, GROUND - 27, 16, 1., 4, .9) * (~f.solid), EYES); behind(f, lambda: [sweep(f, CX - 88, GROUND - 52, 48 - 7 * k, 5., 3.2, 3., .95) for k in range(3)])
    if i == 6: f.glow(blast(CX - 118, GROUND - 28, 15, .4, 6, .9) * (~f.solid), EYES)
    return f
ROOF = dict(front=2, meat=0, whistle=0, b=(19., -78., .0), wn=((-25., -30.), (-56., -26.)), wf=((14., -20.), (30., 4.)), tr=1.62, claw=(0., 0., 0.))
CT = steps(BASE, None, dict(meat=0, e2=(9, -49), h2=(-3, -57), head=(1, -1, .10), brow=-.4, bh=(0, 0, -.2)), dict(e2=(6, -53), h2=(-2, -62), whistle=1, head=(1, -2, .14), brow=-.8, eyes=1., bh=(1, -1, .3), hem=1), dict(b=(-35, -84, .1), wn=((15, -26), (30, -48)), wf=((-10, -28), (-16, -54)), tr=1., claw=(0, 0, .3), beak=.5, swing=.4), dict(front=2, whistle=0, b=(-2, -112, .1), wn=((-18, -10), (-38, 8)), wf=((18, -8), (38, 10)), tr=1.6, claw=(4, 3, .8), beak=.4, bob=-4, e2=(9, -48), h2=(-6, -45), h=(-32, -54), e=(-16, -52), head=(0, 2, -.02), hem=-2), dict(ROOF, bob=-7, eyes=.6, brow=.4, beak=0., head=(0, 1, 0.), h=(-26, -44), e=(-15, -48), h2=(-10, -45), e2=(9, -46), bh=(0, 0, .1), swing=.2, hem=0), dict(eyes=.4, wn=((-25, -31), (-56, -29)), bh=(0, 0, .16), swing=-.2), dict(wn=((-25, -30), (-56, -26)), eyes=.45, bh=(0, 0, -.2), swing=.2), dict(wn=((-25, -32), (-55, -34)), eyes=.7, swing=0.), dict(front=0, b=(-14, -108, -.05), wn=((-16, -20), (-34, -34)), wf=((18, -18), (38, -30)), tr=1.4, claw=(-3, 2, .6), bob=-3, h=(-34, -56), e=(-16, -52), h2=(-6, -43), head=(0, 0, .05), hem=2), dict(BASE, b=(-37, -76, .08), wn=((13, -12), (24, 10)), wf=((-12, -14), (-20, 6)), tr=1.6, h=(-36, -58), hem=1), None)
def cast(i):
    if i in (0, 11): return idle(0)
    f = figure(**{**CT[i], 'plumes': loose(i - 4, 4, (0, -100)) if 4 <= i <= 8 else ()})
    if i in (2, 3):
        d, a = np.hypot(X - CX + 14, Y - GROUND + 68), np.arctan2(Y - GROUND + 68, X - CX + 14)
        for n in range(3): z = 42 + 9 * n + 5 * (i - 2); f.glow(np.where((np.abs(d - z) < 1.1) & (np.abs(a + 1.75) < .55), 1. - .22 * n, 0) * (~f.solid), EYES)
    if 5 <= i <= 8:                                                # what rains on the wing stays on the wing
        L = [(19, -86), (4, -112), (-6, -109), (-37, -105)]; k = {5: 1., 6: .9, 7: .7, 8: .4}[i]; m = tube([(CX + x, GROUND + y - 9) for x, y in ((24, -104), (4, -110), (-14, -110), (-46, -102))], (.8, 1.3, 1.3, .7), 50)[0]; f.glow(np.where(m & ~f.solid & (np.sin(X * .7 + i) > -.5), .85 * k, 0), EYES)
        for n in range(4): x, y = CX + 14 - 17 * n, GROUND - 122 - 3 * math.sin(n * 2 + i) + (4 if n in (0, 3) else 0); q = ((i + n) % 3) * 3; sparks(f, [(x - q, y - q, 1.2 * k), (x + q * .8, y - q * 1.2, .9 * k)], EYES)
    return f
HT = steps(BASE, dict(lean=13, bob=2, head=(3, -1, .26), jaw=1., eyes=.2, brow=-1., e=(-13, -58), h=(-26, -70), b=(-30, -90, .30), wn=((18, -22), (38, -40)), wf=((-15, -25), (-34, -42)), tr=1.2, beak=1., bh=(0, 0, .3), claw=(0, 0, .6), swing=1.2, braid=-3, hem=-6, meat=0, h2=(4, -54), e2=(18, -52), plumes=((-52, -84, .5), (-58, -66, -.6), (-14, -112, .2))), dict(lean=18, bob=1, head=(5, 0, .36), h=(-20, -76), e=(-10, -61), b=(-25, -98, .40), wn=((20, -16), (43, -26)), wf=((-18, -20), (-40, -28)), swing=1.6, braid=-4, hem=-8, plumes=((-60, -80, .9), (-68, -56, -.2), (-12, -118, .7))), dict(lean=8, bob=0, head=(1, 1, .10), jaw=.4, eyes=.6, e=(-15, -55), h=(-31, -64), b=(-34, -83, .16), wn=((16, -4), (30, 16)), wf=((-15, -8), (-28, 12)), tr=1.6, beak=.4, bh=(0, 0, 0.), swing=.2, braid=2, hem=3, h2=(0, -48), e2=(14, -48), plumes=((-64, -62, 1.3), (-74, -36, .3), (-20, -104, 1.))), dict(lean=3, head=(0, 1, .02), jaw=0., eyes=.9, brow=.9, e=(-17, -53), h=(-35, -59), b=(-36, -77, .06), wn=((13, -10), (24, 12)), wf=((-12, -12), (-20, 8)), claw=(0, 0, 0.), beak=0., swing=-.5, braid=1, hem=2, plumes=((-68, -34, 1.7), (-78, -12, .8), (-30, -78, 1.4))), dict(BASE, lean=1, brow=.7, bh=(0, 0, .22), swing=-.2, hem=-1, plumes=((-70, -8, 2.), (-80, -1, 0.), (-40, -46, 1.8))), dict(brow=.3, swing=0., hem=0, bh=(0, 0, 0.), plumes=((-72, -1, 0.), (-48, -16, 2.2))), None)
def hurt(i): return idle(0) if i == 6 else figure(**HT[i])
DT = steps(BASE, dict(HT[0]), dict(HT[1]), dict(lean=6, bob=0, head=(1, 0, .10), jaw=.4, eyes=1., brow=-1., e=(-18, -58), h=(-38, -70), b=(-44, -96, .1), wn=((15, -25), (30, -43)), wf=((-12, -27), (-22, -46)), tr=1.1, claw=(0, 1, .2), beak=.6, bh=(0, 0, .3), swing=.2, braid=1, hem=2, meat=0, h2=(0, -46), e2=(14, -47), plumes=()), dict(front=1, lean=2, head=(-1, 0, .14), jaw=.1, e=(-20, -59), h=(-42, -70), b=(-74, -110, -.9), bh=(0, 0, .8), wn=((10, 5), (24, 24)), wf=((-6, 3), (2, 26)), tr=.5, claw=(0, -4, 0.), beak=.3, brow=-.6, eyes=.9, hem=1), dict(lean=0, slump=.12, head=(-1, 1, .10), e=(-20, -56), h=(-40, -64), b=(-116, -114, -1.1), wn=((9, -17), (27, -22)), wf=((-7, -18), (0, -29)), tr=.3, jaw=0., eyes=.7), dict(nobird=1, slump=.35, lean=-2, head=(-2, 2, .0), e=(-19, -52), h=(-38, -54), eyes=.45, brow=-.3, h2=(-4, -42), e2=(13, -46)), dict(slump=.65, lean=-5, head=(-4, 4, -.16), e=(-19, -50), h=(-36, -46), eyes=.2, swing=-.3, braid=0, hem=0), dict(nobird=0, slump=.9, lean=-8, head=(-6, 5, -.30), h=(-34, -42), eyes=.05, swing=0., flip=-1, b=(-58, -86, .7), bh=(0, 0, .5), wn=((-8, -24), (-26, -43)), wf=((8, -26), (7, -46)), tr=2.3, claw=(0, -1, .2)),
    dict(slump=1., head=(-7, 5, -.34), eyes=0., flip=1, front=0, b=(16, -66, .0), wn=((-20, -24), (-44, -32)), wf=((18, -18), (38, -20)), tr=1.5, claw=(0, 0, .3), bh=(0, 0, 0.), beak=0., h=(-34, -40)), dict(front=2, b=(18, -62, -.04), wn=((-26, -8), (-54, 14)), wf=None, tr=1.62, bh=(-2, 2, -.30), stretch=1.15), dict(bh=(-3, 3, -.42), wn=((-27, -6), (-54, 18)), beye=.5), dict(beye=0., bh=(-3, 4, -.46)))
def death(i):
    f = figure(**{**DT[min(i, len(DT) - 1)], 'plumes': loose(i - 3, 3, (-60, -96)) if 3 <= i <= 9 else DT[i]['plumes'] if i < 2 else ()})
    f.gone = {11: .10, 12: .27, 13: .47, 14: .68, 15: .90, 16: 9}.get(i, 0); return f
CLIPS = dict(idle=(idle, 24), attack=(attack, 10), cast=(cast, 12), hurt=(hurt, 7), death=(death, 17)); STRIKES = dict(attack=[5]); VOICE, LIGHT, BITS = 'frostowl', EYES, PLUME
