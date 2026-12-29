"""Dama de la Corte: her skirt goes through doors sideways and she carries a frigate on her wig. The fan has steel ribs."""
import kit; CANVAS = (300, 176, 176, 152); kit.canvas(*CANVAS)
from kit import *
ROSE = ramp('260d2a', '641f50', 'aa3a72', 'e27396', 'ffb3ba', 'ffe4dc'); TURQ = ramp('0d2c3e', '1c6474', '3fa6a8', '98e2d2', 'eefff2'); WIG = ramp('3e3a60', '8480a8', 'c0bed6', 'ebeaf4', 'ffffff'); SKIN = ramp('48283f', 'a26c7a', 'e2b2aa', 'fadfd2', 'fff6ee')
GOLD = ramp('4a2410', 'a0621c', 'e0a030', 'ffdc6a', 'fffbd0'); STEEL = ramp('171b2c', '49566e', '92a4b4', 'dfeaec', 'ffffff'); WOOD = ramp('24121e', '6a3830', 'a8683c', 'dea664'); LINEN = ramp('54497a', 'a79cc0', 'ddd6e6', 'fffaf6'); EYES = ramp('0e4a5c', '26a4b4', '8af0e4', 'f4fff4')
PALETTE = ROSE + TURQ + WIG + SKIN + GOLD + STEEL + WOOD + LINEN + SMOKE
#  bell: the skirt swings from the waist like a bell; sk, sw: how tall and how wide it stands (its hoops hold it up); hem: it drags; tor: bodice (dx, dy, turn); head; wig, ship: how far they have slipped; e, h: elbow and hand of the fan; fa, fs: where the fan points and how open it is; e2, h2: the other arm; legs: near and far shoe, seen when the skirt swings
BASE = dict(x=0., y=0., lean=0., sq=1., wide=1., bell=0., sk=1., sw=1., hem=0., tor=(0., 0., 0.), head=(0., 0., 0.), wig=(0., 0., 0.), ship=(0., 0., 0.), e=(-17., -43.), h=(-28., -46.), fa=-2.3, fs=1., e2=(17., -44.), h2=(27., -38.), eyes=.5, brow=0., jaw=0., look=0., s1=(-7., 0.), s2=(9., 0.), hanky=0., over=0, inside=0, petals=())
def figure(**kw):
    p = dict(BASE); p.update(kw); f = Fig(); at = bend(p['x'], p['y'], p['lean'], p['sq'] * .94, p['wide'] * .97, tall=92., dip=.06); P = lambda *L: [at(q) for q in L]; sk, sw, hm = p['sk'], p['sw'], p['hem']
    B = about((0, -36), p['bell']); S = lambda *L: [at(B((q[0] * sw + hm * max(0, 1 + q[1] / 38) ** 1.3, q[1] * sk) + tuple(q[2:]))) for q in L]
    tx, ty, tr = p['tor']; W = about((0, -36), tr, (tx, ty + 36 * (1 - sk))); T = lambda *L: P(*[W(q) for q in L]); up = 36 * (1 - sk)
    # what nobody should see: two thin legs with striped stockings
    if abs(p['bell']) > .12 or p['y'] > 3:
        for (x, y), lo in ((p['s2'], -.18), (p['s1'], 0.)):
            a = at((x * .4, -34)); b = (CX + p['x'] + x, GROUND + y); k = ((a[0] + b[0]) / 2 - 2, (a[1] + b[1]) / 2 - 1); L = [a, k, (b[0], b[1] - 5)]; f.limb(L, (6, 3.6, 2.2), LINEN, lo, n=30)
            for z in (.55, .68, .81): q = curve(L, z); f.stroke([(q[0] - 3, q[1]), (q[0] + 3, q[1] + .6)], TURQ[2], .9)
            f.form([(b[0] + 3, b[1] - 6), (b[0] + 3.6, b[1] + .5), (b[0] + 1.6, b[1] + .5), (b[0], b[1] - 2.4), (b[0] - 4, b[1] + .5), (b[0] - 9, b[1] + .5), (b[0] - 7, b[1] - 3), (b[0] - 2, b[1] - 6)], ROSE, 2, .1 + lo); f.orb(b[0] - 3.6, b[1] - 4, 1.4, 1.2, GOLD, .2)
        f.form(S((-34, -8), (-36, -2), (-20, 0), (0, 1), (20, 0), (36, -2), (34, -8), (0, -12)), ROSE, 4, -.4)
    def bow(q, k, lo=0.): x, y = q; f.form([(x, y), (x - 4 * k, y - 2.6 * k), (x - 4.6 * k, y + 2 * k), (x, y + .4), (x + 4.6 * k, y + 2 * k), (x + 4 * k, y - 2.6 * k)], TURQ, 2, .12 + lo); f.orb(x, y, 1.4 * k, 1.4 * k, TURQ, .3)
    # --- the other arm, that rests on the shelf of the skirt with a handkerchief
    def arm(sh, e, h, lo):                                         # puffed sleeve, a fall of lace at the elbow, and a thin powdered arm
        a = T(sh)[0]; b, c = P((e[0] + tx, e[1] + ty + up), (h[0] + tx, h[1] + ty + up)); f.limb([a, ((a[0] + b[0]) / 2, (a[1] + b[1]) / 2 + .6), b, ((b[0] + c[0]) / 2, (b[1] + c[1]) / 2 - .5), c], (3.6, 3.2, 2.8, 2.3, 1.7), SKIN, lo, n=34)
        u = math.atan2(b[1] - a[1], b[0] - a[0]); n = (-math.sin(u), math.cos(u)); n = n if n[1] > 0 else (-n[0], -n[1])
        f.form([(b[0] - 3, b[1] - 3), (b[0] + 3, b[1] - 3.4), (b[0] + 5, b[1] + 3), (b[0] + 4 + n[0] * 3, b[1] + 8), (b[0] + 1, b[1] + 6.4), (b[0] - 2, b[1] + 9), (b[0] - 4.4, b[1] + 5)], LINEN, 2, .08 + lo); f.stroke([(b[0] + .6, b[1] - 1), (b[0] + .8, b[1] + 5)], LINEN[1], .6)
        f.form([(a[0] - 4.4, a[1] - 1), (a[0] - 1, a[1] - 4.8), (a[0] + 4, a[1] - 2.6), (b[0] + 4, b[1] - 1.6), (b[0] + 1, b[1] + 2), (b[0] - 3.6, b[1] + .4), ((a[0] + b[0]) / 2 - 3.6, (a[1] + b[1]) / 2 + 3)], ROSE, 4, .1 + lo); f.stroke([(a[0], a[1] - 1), ((a[0] + b[0]) / 2 + 1, (a[1] + b[1]) / 2)], ROSE[4], .6); return c
    def skirt():
        # --- the skirt: a shelf at the hips, and from there straight down
        hem = [(-50, -2), (-45, .5), (-39, -1.6), (-33, .6), (-27, -1.4), (-21, .8), (-15, -1.2), (-9, .8), (-3, -1.2), (3, .8), (9, -1.2), (15, .8), (21, -1.2), (27, .8), (33, -1.4), (39, .6), (45, -1.6), (50, -2)]
        f.form(S((-51, -3), (-50, -8), (50, -8), (51, -3), *hem[::-1]), LINEN, 3, .1)
        m = f.form(S((-6, -38), (-20, -40), (-34, -38.6), (-42, -35), (-45, -26), (-47, -14), (-49, -5), (-36, -3.4), (-20, -2.6), (0, -2.2), (20, -2.6), (36, -3.4), (49, -5), (47, -14), (45, -26), (42, -35), (34, -38.6), (20, -40), (6, -38)), ROSE, 15, -.09)
        for x0, x1, x2, c in ((-36, -39, -41, 1), (-29, -30.5, -32, 2), (24, 26, 28, 2), (31, 33.5, 35.5, 1), (38, 41, 43, 1)): f.stroke(S((x0, -36), (x1, -20), (x2, -4)), ROSE[c], 1.); f.stroke(S((x0 + 2, -36), (x1 + 2, -20), (x2 + 2, -5)), ROSE[4], .55)
        for x, y in ((-35, -27), (-40, -13), (-27, -12), (21, -13), (30, -25), (37, -10), (30, -11), (39, -23)):                  # brocade: little sprigs of silver
            q = S((x, y))[0]; f.flat((np.abs(X - q[0]) + np.abs(Y - q[1]) < 1.7) & m, ROSE[4]); f.flat((np.abs(X - q[0]) < .6) & (np.abs(Y - q[1]) < .6) & m, GOLD[3])
        # the petticoat, where the overskirt opens: three tiers of frill
        c = f.form(S((-9, -37), (-14, -26), (-19, -14), (-23, -2.6), (-8, -1.6), (8, -1.8), (17, -2.6), (13, -14), (9, -26), (4, -37)), TURQ, 7, -.02)
        for y, a, b in ((-25, -13.6, 9.4), (-15, -18, 13), (-5.4, -21.6, 16)):
            n = 7 if y < -20 else 9 if y < -10 else 11; L = [(a + (b - a) * k / (n - 1), y + (2.6 if k % 2 else 0) + 1.4 * math.sin(math.pi * k / (n - 1))) for k in range(n)]; f.form(S((a, y - 3.6), ((a + b) / 2, y - 2.6), (b, y - 3.6), *L[::-1]), LINEN, 2, .12); f.stroke(S((a, y - 3), ((a + b) / 2, y - 2), (b, y - 3)), TURQ[1], .6)
            for k in range(1, n, 2): f.stroke(S((L[k][0], y - 1.6), (L[k][0], y + 1)), LINEN[1], .5)
        for s, L in ((-1, ((-9, -37), (-14, -26), (-19, -14), (-23.4, -3))), (1, ((4, -37), (9, -26), (13, -14), (17.4, -3)))):       # gold edges
            f.stroke(S(*L), GOLD[1], 1.5); f.stroke(S(*L), GOLD[3], .7)
        # garlands from the hips, a bow where each one is caught
        for a, b, d in ((-41, -15.6, 9), (11, 41, 9)):
            G = [((a + (b - a) * k / 8), (-32 if a < 0 else -26) + (6 if a < 0 else -6) * k / 8 + d * math.sin(math.pi * k / 8)) for k in range(9)]; f.stroke(S(*G), TURQ[1], 1.7); f.stroke(S(*G), TURQ[2], .9)
            for k in (1, 3, 4, 5, 7): q = S(G[k])[0]; f.orb(q[0], q[1], 2.3, 2., LINEN if k % 2 else ROSE, .18, line=TURQ[0]); f.flat((np.abs(X - q[0]) < .6) & (np.abs(Y - q[1]) < .6), GOLD[2])
        # icicles: the hall is cold and she never sits down
        for x, l in ((-41, 6), (-37.4, 9), (-33.6, 5), (33, 6), (37, 10), (41, 5)): q = S((x - 1.4, -35.6), (x + 1.4, -35.6), (x + .2, -35.6 + l)); f.slab(q, TURQ, .86, .3, line=ROSE[1])
    def body():
        c = arm((6, -50), p['e2'], p['h2'], -.12); hk = p['hanky']; f.form([(c[0] + 1, c[1] - 1), (c[0] + 5, c[1] - 2 - 5 * hk), (c[0] + 9, c[1] + 2 - 9 * hk), (c[0] + 6, c[1] + 5 - 6 * hk), (c[0] + 7, c[1] + 10 - 12 * hk), (c[0] + 2, c[1] + 7 - 4 * hk), (c[0] - 1, c[1] + 9 - 3 * hk), (c[0] - 1, c[1] + 2)], LINEN, 2, .1); f.orb(c[0], c[1], 2.4, 2., SKIN, -.04)
        # --- the bodice: a thimble
        f.form(T((-5, -51), (-5.6, -58), (2, -58), (4, -51)), SKIN, 3, -.06)
        f.form(T((-6, -35), (-7.6, -42), (-10.6, -49), (-8, -53), (0, -52), (7, -53), (9, -48), (6.4, -41), (5, -35), (-1, -33.6)), ROSE, 6, .08); f.form(T((-8.6, -50), (-7, -54), (0, -55.6), (6.4, -54), (7, -50), (0, -47.6)), SKIN, 4, .1); f.stroke(T((-1.6, -52), (-1.4, -49.4)), SKIN[2], .7); f.stroke(T((-9.6, -49.6), (-4, -48), (0, -47.4), (4, -48), (8, -49.4)), LINEN[3], 1.1)
        f.form(T((-6.6, -46.6), (2, -46.6), (.4, -38), (-2.2, -34), (-4.6, -38)), TURQ, 3, .06)
        for y, k in ((-45, .9), (-40.6, .72)): bow(T((-2.4, y))[0], k)
        f.stroke(T((-4.4, -56.4), (-1, -55), (3, -56.4)), TURQ[2], 1.2); q = T((-2, -54))[0]; f.orb(q[0], q[1], 1.3, 1.5, GOLD, .2)
    if p['inside']: body(); skirt()
    else: skirt(); body()
    near = lambda: hand(f, p, arm)
    if p['over'] < 0: near()
    # --- head, wig and what the wig carries
    d = p['head']; o = (-2, -58); H_ = about(o, d[2], (d[0], d[1] - 1.5), 1.2); K = lambda *L: T(*[H_(q) for q in L]); g = p['wig']; G_ = about((-1, -68), g[2], (g[0], g[1]), .93); V = lambda *L: K(*[G_(q) for q in L]); z = p['ship']; Z_ = about((0, -91), z[2], (z[0], z[1]), .94); Q = lambda *L: V(*[Z_(q) for q in L])
    if p['inside']: frigate(f, Q)                                  # it goes down with all hands
    wig_back(f, V); face(f, p, K); wig_front(f, V, bow)
    if not p['inside']: frigate(f, Q)
    if p['over'] >= 0: near()
    for x, y, k in p['petals']: x, y = CX + x, min(GROUND - .8, GROUND + y); f.form([(x - 2 * k, y), (x, y - 1.6 * k), (x + 2 * k, y - .4), (x, y + 1.2 * k)], LINEN if k < 1 else TURQ, 2, .3)
    if p['inside']: low = Y > GROUND + .9; f.solid &= ~low; f.lit &= ~low
    f.p = p; return f
def face(f, p, K):
    j, o = p['jaw'], min(1.1, p['eyes']); h = f.form(K((-9, -72), (-9.6, -66), (-9, -60), (-6, -55.4 - .2 * j), (-1, -54.2), (4, -57.6), (6, -64), (5.4, -72), (-2, -76)), SKIN, 7, .15)
    if j > .3: f.form(K((-8.6, -59), (-8, -54 + j * 2), (-4.6, -51.6 + j * 2.2), (0, -54 + j), (1, -59)), SKIN, 3, .08)
    f.form(K((-7.4, -66), (-11, -64), (-13.6, -64.4), (-12.8, -61.6), (-9.4, -60.8), (-6.6, -62)), SKIN, 2, .22); f.stroke(K((-8.6, -60.4), (-12, -61)), SKIN[1], .6)                 # a nose that has smelled something
    q = K((1.4, -60.4))[0]; f.flat((np.hypot((X - q[0]) / 3., (Y - q[1]) / 2.2) < 1) & h, ROSE[4]); f.flat((np.hypot((X - q[0]) / 1.7, (Y - q[1]) / 1.1) < 1) & h, ROSE[3])
    for e, w in ((-7.3, 2.3), (.9, 3.3)):
        q = K((e, -65.4))[0]; g = np.hypot((X - q[0]) / w, (Y - q[1]) / 3.4) < 1; y = q[1] + 3.4 - 6.8 * o; f.flat((np.hypot((X - q[0]) / (w + .5), (Y - q[1] + 1.6) / 3.8) < 1) & (Y < y + .5) & h, TURQ[2]); f.flat(g & h, SKIN[0]); f.glow(np.where(g & h & (Y > y), .95 - .25 * np.clip((Y - q[1]) / 3, 0, 1), 0), EYES)
        f.flat((np.abs(X - q[0] - p['look'] + .9) < 1.05) & (np.abs(Y - q[1] - .6) < 2.1) & g & h & (Y > y), SKIN[0]); f.flat(g & (Y < y - .4) & h, TURQ[2]); f.flat(g & (Y < y - 2.6) & h, TURQ[3]); f.flat((np.abs(X - q[0]) < w + .3) & (np.abs(Y - y) < .55) & h, SKIN[0]); f.stroke([(q[0] + w, y), (q[0] + w + 1.6, y - 1.2)], SKIN[0], .5)
    b = 1.6 * p['brow']; f.stroke(K((-9.4, -69 - b * .4), (-7.6, -70.2 - b), (-5.4, -69.2 - b * .7)), WOOD[1], .55); f.stroke(K((-1.8, -69.6 - b * .6), (1, -71 - b), (4, -69.4 - b * .3)), WOOD[1], .55)
    if j > .3: f.flat(ring(K((-8, -58.4), (-5, -58.8), (-2, -57.8), (-3, -55.4 + j * 2), (-5.4, -54.4 + j * 2.2), (-7.4, -55.8 + j * 1.6))), ROSE[0]); f.stroke(K((-8, -58.6), (-5, -59), (-2, -57.8)), ROSE[2], .7)
    else: q = K((-5.6, -57.6))[0]; f.flat((np.abs(X - q[0]) < 1.6) & (np.abs(Y - q[1]) < .6) | (np.abs(X - q[0]) < .6) & (np.abs(Y - q[1]) < 1.2), ROSE[2])
    q = K((3.4, -57.8))[0]; f.flat((np.abs(X - q[0]) < .6) & (np.abs(Y - q[1]) < .6) & h, SKIN[0])                                                                                   # the beauty spot
def wig_back(f, V):
    f.form(V((-8, -73), (-13, -78), (-13.6, -85), (-9, -91), (0, -93), (9, -91), (14, -85), (13.6, -77), (12, -69), (9, -62), (4, -62), (2, -72)), WIG, 9, .04)
def wig_front(f, V, bow):
    for a, b, c in (((-10, -76), (-9, -84), (-4, -91)), ((-5, -75), (-4, -83), (0, -92)), ((1, -74), (3, -83), (4, -91.6)), ((7, -74), (9.6, -82), (8, -90))): f.stroke(V(a, b, c), WIG[1], .8); f.stroke(V((a[0] + 1.8, a[1]), (b[0] + 1.8, b[1]), (c[0] + 1.6, c[1])), WIG[4], .6)
    f.form(V((-10.6, -73), (-8, -77.4), (0, -78), (7, -75.4), (6, -71.6), (1, -73.4), (-5, -73.4), (-9.6, -70.6)), WIG, 3, .10)
    for x, y, r in ((9, -72, 4.), (10.4, -65.4, 3.6), (9.6, -59.4, 3.1), (9, -54.4, 2.5)):                                                # rolls pinned over the ear, and the last ringlet
        q = V((x, y))[0]; f.orb(q[0], q[1], r + 1.4, r, WIG, .06, rot=-.2, line=WIG[0]); f.flat(np.hypot((X - q[0]) / (r * .55), (Y - q[1]) / (r * .5)) < 1, WIG[1]); f.flat(np.hypot((X - q[0] - .4) / (r * .28), (Y - q[1]) / (r * .22)) < 1, WIG[0])
    f.stroke(V((-13, -80), (-7, -82.6), (0, -83.4), (7, -82), (13.6, -78)), ROSE[2], 1.6); f.stroke(V((-12.6, -80.6), (-7, -83.2), (0, -84), (7, -82.6)), ROSE[4], .5)
    bow(V((8.4, -81.6))[0], 1.05); f.form(V((9, -83), (12, -91), (18, -96), (22, -94), (19, -88), (12, -82)), TURQ, 3, .12); f.stroke(V((10, -83), (15, -90), (20, -94)), TURQ[4], .6)      # a feather
def frigate(f, Q):
    f.stroke(Q((-3, -92), (-3, -108)), WOOD[1], .9); f.stroke(Q((4, -92), (4, -105)), WOOD[1], .9)
    f.form(Q((-3.6, -106), (-9, -102), (-9.4, -97), (-3.6, -96)), LINEN, 2, .16); f.form(Q((3.4, -103.6), (-1.8, -101), (-2, -96.6), (3.4, -96)), LINEN, 2, .1); f.slab(Q((-3, -109), (2.4, -107.6), (-3, -106)), ROSE, .6)
    f.form(Q((-11, -95, 1), (-7, -94), (4, -94), (9, -97, 1), (8, -91.4), (4, -88.6), (-5, -88.6), (-8.6, -91)), WOOD, 3, .14); f.stroke(Q((-8.6, -92.4), (0, -91.6), (7.6, -93)), GOLD[2], .6)
    for x in (-4, 0, 4): q = Q((x, -90.4))[0]; f.flat((np.abs(X - q[0]) < .6) & (np.abs(Y - q[1]) < .6), WOOD[0])
    f.form(Q((-10.4, -88), (-6, -90), (-3, -88.4), (0, -90), (3, -88.4), (7, -90), (10.4, -87.6), (6, -86), (-6, -86)), WIG, 2, .2)               # the sea, which is also hair
def hand(f, p, arm):
    c = arm((-8.6, -49.6), p['e'], p['h'], .06); a, s = p['fa'], p['fs']; R = 23.; hx_, hy_ = c[0] + math.cos(a) * 2, c[1] + math.sin(a) * 2; dx, dy = X - hx_, Y - hy_; d = np.hypot(dx, dy); u = (np.arctan2(dy, dx) - a + math.pi) % tau - math.pi; sp = .10 + 1.02 * s; n = 9
    if s > .12:
        q = (u + sp) / (2 * sp) * (n - 1); near_ = np.abs(q - np.round(q)); tip = R - 1.6 - 3.4 * near_ ; m = (np.abs(u) < sp) & (d < tip) & (d > 9.4); tri = 1 - 2 * np.abs((q % 1) - .5)
        f.part((np.abs(u) < sp) & (d <= 10.4) & (d > 1.5), TURQ, .16, 0); f.part(m, TURQ, np.where(q % 1 < .5, .70, .46) - .16 * (q / n) - .1 * (d < 13.4), 0)
        f.flat(m & (np.abs(d - R + 7.) < 1.1), ROSE[3]); f.flat(m & (np.abs(d - R + 7.) < 1.1) & (q % 1 > .5), ROSE[2])
        for k in range(n):
            w = a - sp + 2 * sp * k / (n - 1); x, y = math.cos(w), math.sin(w); f.slab([(hx_ + x * (R - 4) - y * 1.3, hy_ + y * (R - 4) + x * 1.3), (hx_ + x * (R - 4) + y * 1.3, hy_ + y * (R - 4) - x * 1.3), (hx_ + x * (R + 3), hy_ + y * (R + 3))], STEEL, .82, .3); f.stroke([(hx_ + x * 2, hy_ + y * 2), (hx_ + x * 9.6, hy_ + y * 9.6)], STEEL[3 if k % 2 else 2], .45)
    else:
        x, y = math.cos(a), math.sin(a); f.limb([(hx_, hy_), (hx_ + x * R * .6, hy_ + y * R * .6), (hx_ + x * (R + 3), hy_ + y * (R + 3))], (1.8, 2.6, .8), TURQ, .1, n=30); f.stroke([(hx_ + x * 3, hy_ + y * 3), (hx_ + x * (R + 3), hy_ + y * (R + 3))], STEEL[3], .7)
    f.orb(c[0], c[1], 2.7, 2.3, SKIN, .1); f.stroke([(c[0] - 1.6, c[1] - .6), (c[0] + .8, c[1] - .2)], SKIN[1], .5); q = (c[0] - math.cos(a) * 2.4, c[1] - math.sin(a) * 2.4); f.stroke([q, (q[0] + 1, q[1] + 4), (q[0] - .4, q[1] + 8)], GOLD[2], .7); f.orb(q[0] - .4, q[1] + 8.6, 1.2, 1.6, ROSE, .2)
def idle(i):
    t, b, l, l2, l3 = sway(i); fl = math.sin(tau * 3 * t); g = ease((i - 11) / 3.) * (1 - ease((i - 18) / 3.))                      # she fans herself three times a breath, and once she looks at what you are wearing
    return figure(bell=.022 * l2, sw=1 + .006 * b, tor=(.4 * l, -.7 * b, .012 * l), head=(-.5 * l2 + .6 * g, -.3 * l2 - .6 * g, .02 * l2 + .10 * g), wig=(.4 * l2, 0, .02 * l3), ship=(1.1 * l3, .5 * abs(l3), .09 * l3), e=(-17 - .4 * l, -43 - .5 * fl), h=(-28 + .5 * fl, -46 - .7 * fl), fa=-2.3 + .17 * fl, fs=.96 + .06 * math.sin(tau * 3 * t - .9), e2=(17 + .3 * l, -44), h2=(27, -38 - .4 * b), hanky=.08 + .08 * l3, eyes={5: .25, 6: 0., 7: .3}.get(i, .5 + .34 * g), brow=.9 * g, look=-.4 * g)
SHUT = dict(fs=0.)
AT = steps(BASE, None, dict(SHUT, x=2, lean=5, bell=.06, tor=(1, 1, .04), head=(1, 1, .06), e=(-15, -41), h=(-21, -51), fa=-1.5, eyes=.6, brow=-.4, h2=(28, -40), wig=(-.6, 0, -.04), ship=(-1, 0, -.12)), dict(SHUT, x=6, lean=10, sq=.97, bell=.13, tor=(2, 1, .10), head=(1, 1, .02), e=(-21, -51), h=(-27, -66), fa=-1.35, eyes=.8, brow=-.8, e2=(18, -47), h2=(31, -46), wig=(-1, 0, -.08), ship=(-2, 0, -.2), hanky=.3), dict(SHUT, x=9, lean=14, sq=.95, bell=.17, tor=(3, 1, .15), head=(1, 0, -.04), e=(-20, -56), h=(-25, -74), fa=-1.12, eyes=1., brow=-1., e2=(20, -46), h2=(35, -44), ship=(-2.4, 0, -.24)),
    dict(x=-22, y=11, lean=-14, sq=1.02, bell=-.20, tor=(-3, 1, -.12), head=(-2, 1, -.08), e=(-24, -58), h=(-41, -68), fa=-2.2, fs=.55, jaw=.8, eyes=1.05, brow=-1., e2=(16, -52), h2=(26, -62), wig=(3, 0, .16), ship=(4, -2, .34), hanky=1., s1=(0, -3), s2=(17, -8)), dict(x=-34, y=0, lean=-20, sq=.95, bell=.30, tor=(-5, 3, -.24), head=(-3, 2, -.02), e=(-27, -45), h=(-45, -38), fa=2.95, fs=1.08, jaw=1., eyes=1.05, e2=(18, -52), h2=(30, -60), wig=(-3, 1, -.20), ship=(-5, 0, -.44), hanky=.8, s1=(-16, 0), s2=(16, 0)), dict(x=-34, lean=-18, bell=.24, tor=(-5, 3, -.22), h=(-44, -36), fa=2.85, fs=1., jaw=.6, wig=(-1.6, 1, -.12), ship=(-3, 0, -.22), h2=(30, -54), hanky=.2),
    dict(x=-24, lean=-8, sq=.98, bell=-.08, tor=(-2, 1, -.08), head=(-1, 1, 0), e=(-21, -45), h=(-34, -45), fa=-2.8, fs=.7, jaw=0., eyes=.8, brow=0., e2=(17, -46), h2=(28, -44), wig=(1, 0, .06), ship=(1, 0, .16), hanky=.3), dict(x=-12, lean=-1, sq=1., bell=-.10, tor=(0, 0, 0), head=(0, 0, .06), e=(-18, -44), h=(-29, -48), fa=-2.4, fs=.9, eyes=.5, brow=.6, ship=(1.6, 0, .14), h2=(27, -39)), dict(x=-3, lean=1, bell=-.03, head=(0, 0, .03), h=(-28, -46), fa=-2.3, fs=1., brow=.3, wig=(0, 0, 0), ship=(.6, 0, .05), hanky=0.))
def behind(f, draw):                                                # what a blow leaves in the air passes behind her, never over her face
    lit, light = f.lit.copy(), f.light.copy(); draw(); f.lit[f.solid] = lit[f.solid]; f.light[f.solid] = light[f.solid]
def bits(i, n=9): return tuple((-86 - (6 + 5 * (k % 4)) * i + 10 * (k % 3), -40 - 9 * (k % 5) + (5 + k % 3) * i * i, .7 + .5 * (k % 2)) for k in range(n))
def attack(i):
    f = idle(0) if i == 0 else figure(**{**AT[i], 'petals': bits(i - 5) if 5 <= i <= 8 else ()})
    if i == 4: behind(f, lambda: sweep(f, CX - 32, GROUND - 48, 58, 5.2, 3.6, 15, 1.))
    if i == 5: behind(f, lambda: [sweep(f, CX - 40, GROUND - 46, 68 - 5 * k, 4.5, 2.6, 3.2, 1.) for k in range(4)]); f.glow(blast(CX - 104, GROUND - 34, 13, 1., 3) * (~f.solid), EYES)
    if i == 6: behind(f, lambda: [sweep(f, CX - 40, GROUND - 46, 70 - 5 * k, 3.6, 2.3, 2.2, .5) for k in range(4)])
    return f
LOW = dict(e=(-19, -42), h=(-37, -40), e2=(17, -43), h2=(34, -38))
CT = steps(BASE, None, dict(SHUT, fa=-2.6, e=(-17, -43), h=(-27, -42), head=(0, -1, .10), brow=.6, eyes=.4), dict(LOW, sk=.92, sw=1.04, fa=3.0, head=(0, 0, .04), tor=(0, 0, -.04), eyes=.3, brow=.3), dict(sk=.72, sw=1.10, tor=(-1, 2, -.16), head=(-2, 2, -.14), eyes=.1, wig=(0, 0, -.05), ship=(-1, 0, -.1)), dict(sk=.46, sw=1.19, tor=(-3, 7, -.42), head=(-4, 5, -.30), eyes=0., h=(-40, -44), h2=(36, -42), wig=(-1, 0, -.08), ship=(-3, 0, -.24)), dict(sk=.40, sw=1.22, tor=(-4, 9, -.50), head=(-5, 6, -.34), ship=(-4, 0, -.34)), dict(sk=.40, ship=(-1, -1, .16), wig=(0, 0, .02)), dict(sk=.42, sw=1.21, ship=(2, 0, .22), wig=(0, 0, .05), eyes=0.), dict(sk=.50, sw=1.17, tor=(-3, 6, -.36), head=(-3, 4, -.12), eyes=.9, look=.4, brow=.8, ship=(0, 0, -.1)), dict(sk=.74, sw=1.09, tor=(-1, 2, -.14), head=(-1, 1, 0.), eyes=.7, h=(-38, -42), ship=(1, 0, .12), wig=(0, 0, 0.)), dict(sk=.95, sw=1.02, tor=(0, 0, 0.), head=(0, -1, .08), e=(-17, -43), h=(-28, -45), fa=-2.4, fs=.6, eyes=.5, look=0, brow=.6, e2=BASE['e2'], h2=BASE['h2'], ship=(.4, 0, .05)), None)
def cast(i):
    if i in (0, 11): return idle(0)
    f = figure(**{**CT[i], 'petals': ((-10 - 14 * (i - 5), -108 + 9 * (i - 5) ** 2, 1.2),) if 5 <= i <= 8 else ()})
    if 4 <= i <= 6: k = i - 4; q = (X - CX + 84 - 34 * k) / 96; y = GROUND - 78 - 17 * np.sin(np.clip(q, 0, 1) * math.pi); w = 3.6 * np.sin(np.clip(q, 0, 1) * math.pi) ** .6; f.glow(np.where((q > 0) & (q < 1) & (np.abs(Y - y) < w), (1.05 - .25 * k) * (1 - .5 * np.abs(Y - y) / np.maximum(w, .1)) * (.35 + .65 * (q if k < 2 else .8)), 0) * (~f.solid), EYES)      # what was meant for her neck goes by
    if 4 <= i <= 8: sparks(f, [(CX + 62 * math.cos(math.pi * (n + .5) / 11), GROUND - 14 - (30 + 5 * (i - 4)) * math.sin(math.pi * (n + .5) / 11), 1.1 if (n + i) % 3 == 0 else .8) for n in range(11)], EYES)
    return f
HT = steps(BASE, dict(x=7, lean=13, sq=.98, bell=.17, tor=(2, -1, .12), head=(2, -1, .22), wig=(4, -3, .30), ship=(5, -7, .5), e=(-20, -56), h=(-34, -64), fa=-2.7, fs=.8, e2=(18, -54), h2=(30, -62), hanky=1., eyes=1.1, brow=1.2, jaw=1., s1=(-14, 0)), dict(x=12, lean=17, sq=.96, bell=.24, tor=(3, 0, .16), head=(3, 0, .32), wig=(6, -3, .42), ship=(8, -11, .9), h=(-32, -70), fa=-2.2, fs=.6, h2=(32, -66), jaw=1.1), dict(x=10, lean=8, bell=-.10, tor=(1, 0, .05), head=(1, 1, .12), wig=(3, 0, .24), ship=(3, -4, .4), e=(-19, -48), h=(-29, -54), fa=-2., fs=.3, e2=(18, -47), h2=(29, -46), eyes=.9, jaw=.5, hanky=.4), dict(x=6, lean=2, sq=.99, bell=-.08, tor=(0, 0, 0.), head=(0, 1, .02), wig=(1.4, 0, .12), ship=(1, 0, -.2), e=(-17, -44), h=(-25, -48), fa=-1.9, fs=.2, eyes=.35, brow=-1., jaw=0., hanky=.1), dict(x=3, lean=0, sq=1., bell=.05, head=(0, 0, -.02), wig=(.4, 0, .05), ship=(0, 0, .12), h=(-27, -47), fa=-2.2, fs=.6, eyes=.4, brow=-.8), dict(x=1, bell=.02, wig=(0, 0, 0.), ship=(0, 0, 0.), h=(-28, -46), fa=-2.3, fs=.95, brow=-.3, head=(0, 0, 0.), e2=BASE['e2'], h2=BASE['h2'], hanky=0.), None)
def hurt(i): return idle(0) if i == 6 else figure(**HT[i])
DT = steps(BASE, dict(HT[0]), dict(HT[1]), dict(x=11, lean=9, bell=-.08, tor=(1, 0, .10), head=(1, 0, .34), wig=(2, 0, .10), ship=(2, 0, .2), e=(-18, -46), h=(-28, -50), fa=-2.1, fs=.9, e2=(19, -58), h2=(12, -75), hanky=.2, eyes=.1, brow=1.3, jaw=.5, s1=BASE['s1']), dict(x=9, lean=4, head=(0, 0, .16), tor=(0, 0, .02), eyes=.95, fa=-1.9, fs=.5, ship=(0, 1, -.2), jaw=.2), dict(inside=1, x=8, lean=0, sk=.90, sw=1.03, tor=(0, 4, -.05), head=(0, 0, -.08), eyes=.4, ship=(0, 5, -.35), wig=(0, 0, .04), h=(-29, -46), fs=.3), dict(sk=.74, sw=1.07, tor=(-1, 8, -.10), head=(-1, 1, -.20), eyes=.2, ship=(1, 9, -.5), e2=(20, -52), h2=(24, -62), jaw=0., hem=2), dict(sk=.56, sw=1.11, tor=(-1, 11, -.16), head=(-2, 2, -.32), eyes=0., ship=(1, 14, -.6), h=(-32, -44), fa=-2.4, fs=.15, e2=(20, -46), h2=(31, -44), wig=(-1, 0, 0.)), dict(sk=.40, sw=1.15, tor=(-2, 14, -.22), head=(-2, 4, -.44), ship=(1, 19, -.6), h=(-34, -41), fs=.9, fa=-2.0, wig=(-3, 1, -.12)), dict(sk=.30, sw=1.17, tor=(-2, 16, -.24), head=(-2, 5, -.5), ship=(1, 24, -.6), fa=-2.3, fs=1.), dict(sk=.25, sw=1.18, tor=(-2, 17, -.24), head=(-2, 5, -.52), fa=-1.9, fs=.7, h=(-35, -38)), dict(sk=.23, fs=.1, fa=-2.6, h=(-36, -35)), dict(sk=.22, fs=0., fa=3.0, h=(-37, -33)))
def death(i):
    f = figure(**DT[min(i, len(DT) - 1)])
    if 5 <= i <= 8: q = (i - 5) * 3.; f.smoke([(CX + 8 + s * (44 + 3 * k + q), GROUND - 3 - 4 * (k % 2), (4 + k % 2) * (1 - .18 * (i - 5)), 1.) for k in range(3) for s in (-1, 1)], SMOKE, seed=4)
    if 6 <= i <= 9: sparks(f, [(CX + 6 + 4 * math.sin(n * 2.2 + i), GROUND - 78 + 6 * (i - 6) - 5 * n - 2 * (i - 6), 1.1 if n % 2 else .8) for n in range(4)], EYES)          # bubbles
    f.gone = {11: .10, 12: .27, 13: .47, 14: .68, 15: .90, 16: 9}.get(i, 0); return f
CLIPS = dict(idle=(idle, 24), attack=(attack, 10), cast=(cast, 12), hurt=(hurt, 7), death=(death, 17)); STRIKES = dict(attack=[5]); VOICE, LIGHT, BITS = 'countess', EYES, ROSE
