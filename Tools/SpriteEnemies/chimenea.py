"""Chimenea sin Leña: a fireplace dying of cold, in its grandmother's quilt and somebody's socks. It has already burned the chairs."""
import kit; CANVAS = (300, 196, 182, 172); kit.canvas(*CANVAS)
from kit import *
STONE = ramp('17132a', '3c3654', '68627e', '9e98a6', 'd8d2c8'); BRICK = ramp('2c0e18', '6e2a26', 'b04e34', 'e08a58', 'ffc894'); MUST = ramp('4c2412', 'a8641c', 'e4aa34', 'ffe28a'); TEAL = ramp('0c2c36', '1e6468', '46a496', 'a4e0c0'); PLUM = ramp('30103a', '70285e', 'b0507c', 'f09cac'); WOOL = ramp('6e5a68', 'c0a898', 'f0dfc0', 'fffaec'); IRON = ramp('0c0b16', '262638', '4c4c62', '8c8ca0'); ASH = ramp('4a4450', '807884', 'b8b0b0', 'e8e0d8'); SOOT = ramp('07060e', '15101c'); DROP = ramp('3c80b0', 'a0dcf0', 'f4ffff')
PALETTE = STONE + BRICK + MUST + TEAL + PLUM + WOOL + IRON + ASH + SOOT + DROP
SMOG = ramp('2a2436', '474056', '6c647c', '9c94a6')
#  swell: how much air (or smoke) it holds in; jaw: how far the grate falls; fire: how high its one flame is; brow: -1 it is going to cry .. 1.5 it is furious; drop: what hangs from its nose; lh, el: the near hand and its elbow; sh: the turn of the shovel, load: what is on it; rh: the hand that keeps the quilt shut; q: how the quilt hangs (left, right, late); lf, rf: its socks; fall: how much of it has come down
BASE = dict(x=0., y=0., lean=0., sq=1., wide=1., swell=0., jaw=0., fire=.8, eyes=.9, brow=-.6, look=(-1.4, .3), drop=.45, lh=(-54., -27.), el=(-46., -39.), sh=-.10, load=0., rh=(17., -39.), q=0., lf=(0., 0.), rf=(0., 0.), fall=0., t=0., pot=0., puff=())
def figure(**kw):
    p = dict(BASE); p.update(kw); f = Fig(); at = bend(p['x'], p['y'], p['lean'], p['sq'], p['wide'], tall=95); sw = p['swell']; fa = p['fall']; up = .8 * max(0, p['jaw'] - 2); M = lambda q: (q[0] * (1 + .16 * sw * math.exp(-((-q[1] - 52) / 26) ** 2)), q[1] * (1 - .60 * fa * min(1, -q[1] / 40)) - up * min(1, max(0, (-q[1] - 19) / 8)) if q[1] < 0 else q[1]) + tuple(q[2:]); P = lambda *L: [at(M(q)) for q in L]; R = lambda *L: [at(q) for q in L]; fl = bend(p['x']); qa = p['q']
    x0, y0 = P((0, -40))[0]
    def patch(m, lo, seed=0):                                      # the quilt: squares of whatever there was
        v = relief(m, 9) + lo; u, w = (X - x0) * .94 + (Y - y0) * .30 + 60, (Y - y0) * .94 - (X - x0) * .30 + 90; a, b = np.floor(u / 11).astype(int), np.floor(w / 11).astype(int); k = (a * 2 + b + (a * b) % 2 + seed) % 3; e = grow(m) & ~m & f.solid; f.rgb[e] = SOOT[0]
        for j, r in enumerate((MUST, TEAL, PLUM)): f.ink(m & (k == j), r, v + .05 * np.sin(u * 1.1) * (j == 1), .5)
        du, dw = u % 11, w % 11; f.flat(m & ((du < 1) & (np.floor(w) % 4 < 2) | (dw < 1) & (np.floor(u) % 4 < 2)), WOOL[1]); f.flat(m & (k == 0) & (np.hypot(du - 5.5, dw - 5.5) < 1.2), PLUM[1]); return m
    def sock(hx_, d, lo):
        F = lambda *L: [fl((hx_ + d[0] + u, d[1] + v)) for u, v in L]; 
        m = f.form(F((6, -9), (7, -3), (5.4, .5), (-5, .6), (-11, .5), (-13.4, -3), (-10.6, -7), (-5, -8.4)), WOOL, 4, lo + .04)
        for u in (-9.4, -5., -.4): f.stroke(F((u, -8.4), (u - 1, -4), (u - .4, .4)), TEAL[2 if lo > -.1 else 1], .95, m)
        return F
    if fa > .9:                                                    # what is left: a heap, and at last it is warm under there
        for x, y, w, g in ((-41, -4, 10, .2), (-33, -9, 10, -.3), (40, -4, 11, -.1), (33, -10, 9, .4), (52, -3, 8, .1), (-52, -3, 7, 0), (14, -5, 11, .1), (-8, -4, 11, -.1)): T = about((x, y), g); f.form(R(*[T((x + u * w / 2, y + v)) for u, v in ((-1, -3.4), (1, -3.8), (1, 3.4), (-1, 3.6))]), BRICK if w < 11 else STONE, 2, .04, .2)
        T = about((3, -32), .5); f.form(R(*[T(q) for q in ((-6, -26), (-7, -43), (-10, -44), (-10, -48), (12, -48), (12, -44), (9, -43), (9, -26))]), BRICK, 5, .02, .2); q = R(T((1, -48)))[0]; f.orb(q[0], q[1], 11, 2.8, BRICK, .16, .5); f.orb(q[0], q[1], 8, 1.7, SOOT + STONE[:1], -.2, .5)
        m = patch(ring(R((-45, .4), (-42, -13), (-29, -23), (-15, -33), (2, -35), (18, -30), (31, -21), (43, -13), (48, .4), (30, -2.4), (13, .4), (-4, -5.4), (-22, .4))), .06, 1); [f.stroke(R(*L), PLUM[0], .75, m) for L in (((-14, -31), (-20, -18), (-31, -6)), ((4, -33), (3, -18), (9, -5)), ((18, -28), (26, -15), (36, -5)))]; f.limb(R((-45, 0), (-22, 0), (-4, -5.4), (13, 0), (30, -2.4), (48, 0)), (1.6, 1.7, 1.7, 1.7, 1.7, 1.6), WOOL, .02, n=60)
        for x, g in ((-50, -.25), (-37, .15)): T = about((x, 0), g); f.form([fl(T(q)) for q in ((x - 5, 0), (x - 5.6, -8), (x - 7, -14), (x - 3, -17.6), (x + 3, -16), (x + 4, -9), (x + 5, 0))], WOOL, 3, .08); [f.stroke([fl(T(q)) for q in ((x - 6, y), (x, y - .8), (x + 5, y))], TEAL[2], 1.) for y in (-4, -8.4, -12.8)]
        if p['fire'] > .05: q = R((-4, -2))[0]; f.glow((np.hypot((X - q[0]) / 9, (Y - q[1]) / 3.4) < 1) * p['fire'] * (Y > q[1] - 2.6) * f.solid, FIRE)
        a = R((58, -1))[0]; f.limb([(a[0] - 4, a[1] - 1), (a[0] + 28, a[1] - 2)], (1.6, 1.6), BRICK, .04, n=20); f.form([(a[0] - 4, a[1] - 3), (a[0] - 8, a[1] - 6), (a[0] - 17, a[1] - 5), (a[0] - 18, a[1] + 1), (a[0] - 5, a[1] + 1)], IRON, 3, .14); f.p = p; return f
    sock(27, p['rf'], -.16)
    # the pot at the top of the flue, sticking out of the quilt
    if fa < .5:
        g = p['pot']; T = about((2, -82), g); f.form(P(*[T(q) for q in ((-6.6, -78), (-7.4, -93), (-10, -94), (-10, -98.4), (13, -98.4), (13, -94), (10.4, -93), (10, -78))]), BRICK, 5, .02, .2); q = P(T((1.6, -98)))[0]; f.orb(q[0], q[1], 11.4 * p['wide'], 2.8, BRICK, .18, g); f.orb(q[0], q[1] + .2, 8.4 * p['wide'], 1.7, SOOT + STONE[:1], -.2, g); f.stroke(P(T((-7, -90.4)), T((10, -89.8))), BRICK[0], .6)
    # the quilt, behind, over its head like a shawl
    patch(ring(P((-13, -86), (2, -90 + 1.4 * sw), (17, -87), (31, -74), (41 + qa, -54), (45 + 2 * qa, -28), (51 + 3 * qa, -2), (30, -2.4), (-34, -6), (-44 - qa, -10), (-42 - .6 * qa, -34), (-38, -56), (-27, -74))), -.16)
    # the stone: a hood that narrows like a pair of shoulders, and the jambs
    body = f.form(P((-30, -5), (-32, -26), (-31, -45), (-29, -56), (-20, -72), (-11, -86), (12, -87), (21, -73), (30, -56), (32, -45), (33, -26), (31, -5)), STONE, 11, .02, .16)
    for k, (y, h) in enumerate(((-13, 31), (-21.5, 31.4), (-30, 31.6), (-38.5, 31.4))):          # its courses
        for s in (-1, 1): f.stroke(P((s * 32.4, y), (s * 21, y - .4)), STONE[1], .6, body); xx = s * (24 + 4 * (k % 2)); f.stroke(P((xx, y), (xx, y - 8)), STONE[1], .6, body)
    for x, y, w in ((-19, -60, 9), (15, -61, 10), (17, -70, 7), (-9, -78, 7), (6, -81, 8)): m = f.form(P((x - w / 2, y - 2.6), (x + w / 2, y - 3), (x + w / 2, y + 1.8), (x - w / 2, y + 2)), BRICK, 1.6, -.08) if (x, y) != (17, -70) else f.form(P((x - w / 2, y - 2.6), (x + w / 2, y - 3), (x + w / 2, y + 1.8), (x - w / 2, y + 2)), STONE, 1.6, .16)
    f.stroke(P((9, -85), (12, -76), (8.4, -71), (11, -66)), STONE[0], .7, body); f.stroke(P((-26, -52), (-22, -55), (-23, -58)), STONE[0], .6, body)
    # its mouth: the hearth, black with better years
    j = min(2., p['jaw']); arch = P((-19.6, -5), (-20.4, -24), (-17, -35), (-8, -40.4), (2, -41), (11, -39.4), (18.6, -33), (21, -23), (20.6, -5)); m0 = f.form(P((-24, -4), (-25, -26), (-20.6, -39), (-9, -45.6), (2, -46.4), (13, -44.6), (22.6, -37), (25.6, -25), (25, -4)), BRICK, 4, .04, .24)
    for a in np.linspace(.12, math.pi - .12, 9): f.stroke(P((1 + 19 * math.cos(a), -24 - 16 * math.sin(a)), (1 + 27 * math.cos(a), -24 - 24 * math.sin(a))), BRICK[0], .7, m0)
    for y in (-9, -16): [f.stroke(P((s, y), (s + (5 if s > 0 else -5), y)), BRICK[0], .7, m0) for s in (-20, 21)]
    mouth = ring(arch); f.flat(mouth, SOOT[0]); f.ink(mouth & (Y > P((0, -30))[0][1]), SOOT, .3 + .5 * (noise(X * .2, Y * .3, 4) > .55), 0)
    # one flame: what is left of a chair
    q = P((2, -9 + j))[0]; f.limb(P((-9, -8 + j), (2, -9.6 + j), (12, -12.6 + j)), (1.6, 1.8, 1.6), BRICK, -.16, n=16); f.limb(P((-3, -7 + j), (5, -13 + j)), (1.3, 1.4), BRICK, -.1, n=12)
    if p['fire'] > .06: z = p['fire']; hot = np.maximum(tongue(q[0], q[1] - 1, 16 * z, 5.4 * min(1.3, z ** .5), 2 * math.sin(tau * p['t'] * 2), p['t'] * 3), tongue(q[0] - 5, q[1], 9 * z, 3.2 * min(1.3, z ** .5), -1, p['t'] * 3 + .4)); f.glow(hot * mouth, FIRE)
    # teeth: broken bricks above, the grate below
    for x, w, h in ((-13.4, 6, 6.4), (-6, 6.6, 9), (1.6, 6.4, 5.4), (9, 6.6, 8.6), (15.6, 5, 5)): yy = -24 - 16.6 * math.sin(math.acos(max(-1, min(1, (x - 1) / 20.5)))); f.form(P((x - w / 2, yy - 1), (x + w / 2, yy - .6), (x + w / 2 - .8, yy + h - .6), (x - w / 2 + .6, yy + h)), STONE, 1.8, .26, line=SOOT[0])
    for k in range(7):
        x = -16.4 + k * 5.6; h = (13, 10.4, 12.6, 9.6, 12.4, 10, 13)[k]; f.form(P((x - 1.5, -4 + j), (x - 1.5, -5 - h + 2.6 + j), (x, -7 - h + j, 1), (x + 1.5, -5 - h + 2.6 + j), (x + 1.5, -4 + j)), IRON, 1.6, .22, line=SOOT[0])
    f.limb(P((-20, -7 + j), (21, -7 + j)), (1.5, 1.5), IRON, .16, n=20)
    # the shelf, which has a bite out of it: it was cold that night
    sh = f.form(P((-37, -50), (-36, -44.6), (-20, -43.4), (4, -43.2), (25, -44), (28, -46, 1), (31, -44.6, 1), (33, -47.6, 1), (36.6, -47, 1), (37, -51.6), (22, -50.6), (0, -50), (-20, -50.4)), STONE, 2.6, .20); f.stroke(P((-35, -46.4), (-18, -45.4), (24, -46)), STONE[1], .6, sh)
    # eyes: two holes in the plaster with an ember at the bottom of each
    b = p['brow']; o = p['eyes']
    for x, y, w, h, n in ((-10.6, -61.4, 5.2, 5.6, 1), (9.6, -61.8, 6., 6.2, -1)):
        q = P((x, y))[0]; f.flat((np.hypot((X - q[0]) / (w + 2.2), (Y - q[1] - .3) / (h + 1.8)) < 1) & body, STONE[1]); f.eye(q[0], q[1], w, h, FIRE, o, n * .45 * b, SOOT[0], look=p['look']); q2 = P((x + p['look'][0], y + p['look'][1] + .4))[0]; o > .4 and f.flat(np.hypot(X - q2[0], Y - q2[1]) < 1.5, SOOT[0])
        f.form(P((x - n * 7.6, y - 7 - n * 0 - 2.6 * b + 1.2), (x, y - 8.8), (x + n * 6.6, y - 7.4 + 3. * b), (x + n * 6.4, y - 4.4 + 3. * b), (x, y - 5.6 + .4 * b), (x - n * 7.2, y - 4 - 2.4 * b + 1.2)), BRICK, 2, .12)
    # a nose with a cold
    q = P((-2, -52.4))[0]; f.orb(q[0], q[1], 4.6, 4.2, BRICK, .14); f.flat(np.hypot(X - q[0] + 1.6, Y - q[1] + 1.6) < 1., BRICK[4]); d = p['drop']
    if d > .05: f.limb([(q[0] - .6, q[1] + 3.4), (q[0] - .8, q[1] + 4 + 4.6 * d), (q[0] - .6, q[1] + 4 + 8.4 * d)], (1.2, 1.3, 1.1 + 1.1 * d), DROP, .16, n=18); f.flat(np.hypot(X - q[0] + 1, Y - q[1] - 3 - 8 * d) < .8, DROP[2])
    sock(-24, p['lf'], .06)
    # the two sides of the quilt, held at the chest
    r = p['rh']; right = patch(ring(P((8, -88), (18, -86), (31, -75), (41 + qa, -55), (45 + 2 * qa, -28), (52 + 3 * qa, -1), (40 + 2 * qa, -1), (34 + qa, -18), (r[0] + 14, r[1] + 7), (r[0] + 1, r[1] + 5), (r[0] + 1, r[1] - 6), (26, -51), (23, -66), (15, -79))), .04, 1)
    left = patch(ring(P((-5, -88), (-15, -85), (-28, -75), (-39, -57), (-43 - .6 * qa, -34), (-46 - 1.4 * qa, -8), (-36 - qa, -7), (-32, -26), (-28, -47), (-22, -62), (-14, -76))), .06, 1)
    for L, m in ((((28, -74), (35, -56), (37 + qa, -34), (44 + 2 * qa, -6)), right), (((20, -84), (30, -62), (r[0] + 16, r[1] - 4)), right), (((r[0] + 8, r[1] + 1), (34 + qa, -32), (40 + 2 * qa, -14)), right), (((-25, -73), (-35, -54), (-38 - .6 * qa, -30), (-41 - qa, -9)), left)): f.stroke(P(*L), PLUM[0], .75, m, 60)
    f.limb(P((8, -87), (15, -79), (23, -66), (26, -51), (r[0] + 2, r[1] - 6)), (1.5, 1.7, 1.8, 1.8, 1.5), WOOL, .02, n=50); f.limb(P((r[0] + 3, r[1] + 5), (r[0] + 14, r[1] + 8), (34 + qa, -18), (40 + 2 * qa, -2)), (1.5, 1.8, 1.8, 1.6), WOOL, -.06, n=40); f.limb(P((-5, -87), (-14, -76), (-22, -62), (-28, -47), (-32, -26), (-36 - qa, -7)), (1.5, 1.7, 1.8, 1.8, 1.8, 1.6), WOOL, .06, n=60)
    for x in (-44.6 - 1.4 * qa, -41 - 1.2 * qa, -37.6 - qa, 41 + 2 * qa, 44.8 + 2.4 * qa, 48.6 + 2.7 * qa): q = P((x, -7 if x < 0 else -2))[0]; f.limb([q, (q[0] - .8, min(GROUND, q[1] + 4.6))], (1., 1.5), WOOL, .02, n=8)
    q = P(r)[0]; f.orb(q[0] + 2, q[1], 4., 3.8, IRON, .12); [f.limb([(q[0] + 2, q[1] - 2.4 + k * 2.2), (q[0] - 2.4, q[1] - 2.6 + k * 2.3), (q[0] - 3.6, q[1] - .8 + k * 2.2)], (1.3, 1.3, 1.1), IRON, .2, n=10) for k in range(3)]
    # the arm of iron, and the shovel of the ash
    h = P(p['lh'])[0]; e = P(p['el'])[0]; s0 = P((-34, -52))[0]; a = p['sh']; c, s = math.cos(a), math.sin(a); K = lambda *L: [(h[0] + u * c - v * s, min(GROUND + .6, h[1] + u * s + v * c)) + tuple(t) for u, v, *t in L]
    f.limb(K((0, -24), (0, 12)), (1.6, 1.6), BRICK, .04, n=24); f.orb(*K((0, -25))[0], 2.6, 2.6, IRON, .2); pan = f.form(K((-2.4, 10), (2.4, 10), (6.6, 13), (7.4, 24), (5.4, 26), (-5.4, 26), (-7.4, 24), (-6.6, 13)), IRON, 3, .14); f.stroke(K((-4.6, 14), (-5.4, 23)), IRON[3], .7, pan); f.stroke(K((4.6, 14), (5.4, 23)), IRON[0], .7, pan)
    if p['load'] > .05:
        z = p['load']; f.form(K((-6, 25), (-6.4, 17), (-2 - 2 * z, 14 - 2 * z), (3, 13), (6.4, 17), (6, 25)), ASH, 3, .06, .4); [f.glow((np.hypot(X - q[0], Y - q[1]) < 1.7) * .85, FIRE) for q in K((-2, 19), (3, 22), (1, 15.6))]
    f.limb([s0, e, ((e[0] + h[0]) / 2 - .6, (e[1] + h[1]) / 2), h], (3.4, 2.6, 2.1, 2.3), IRON, .08, lambda t_, d: .20 * np.sin(t_ * 44), n=50); [f.limb(K((-3.2, -2.6 + k * 2.4), (.4, -3 + k * 2.4), (3., -2 + k * 2.4)), (1.4, 1.5, 1.3), IRON, .2, n=10) for k in range(3)]
    if p['puff']: f.smoke([(CX + u, GROUND + v, z, .95) for u, v, z in p['puff']], SMOG, seed=6)
    f.p = p; return f
def rubble(f, k, L):                                               # bricks that have had enough
    for x, y, vx, vy, a, w in L:
        px, py = x + vx * k, y + vy * k + 90 * k * k; g = a + 3 * k
        if py > -3: py, g = -2.6, 0.
        T = about((px, py), g); f.form([(CX + q[0], GROUND + q[1]) for q in (T((px + u * w, py + v)) for u, v in ((-1, -2.8), (1, -3), (1, 2.8), (-1, 3)))], BRICK, 1.8, .06, .2)
def embers(f, x, y, R_, k, n=9, seed=0): sparks(f, [(CX + x + math.cos(j * 2.4 + seed) * R_ * (.45 + .55 * ((j * 7 + seed) % 5) / 4), min(GROUND - 1, GROUND + y - abs(math.sin(j * 1.7 + seed)) * R_ * .9), k * (1.15 if j % 3 else .8)) for j in range(n)])
def idle(i):
    t, b, l, l2, l3 = sway(i); z = 1 if i % 2 else -1; z = z * (1.4 if i in (17, 18, 19, 20) else .45); d = {15: .7, 16: .3, 17: .0, 18: 0., 19: .06, 20: .12, 21: .2, 22: .28, 23: .36}.get(i, min(1.05, .45 + .05 * i)); a = max(0, math.sin(tau * 4 * t)); c = max(0, -math.sin(tau * 4 * t)); u = (i % 12) / 12.
    return figure(x=z * .5, sq=1 + .012 * b + {15: .012, 16: .02, 17: -.02}.get(i, 0), lean=1.2 * l, jaw=.7 + .7 * (i % 2), fire=.75 + .22 * math.sin(tau * 3 * t) + .12 * l2, eyes={5: .5, 6: .1, 7: .5, 15: .6, 16: .3, 17: .2, 18: .7}.get(i, .92), brow=-.6 - (.3 if 14 < i < 19 else 0), look=(-1.4, .3) if not 8 <= i <= 13 else (.4, 2.), drop=d, lh=(-54 + z * .5, -27 - .6 * l2), el=(-46, -39 - .5 * l2), sh=-.10 + .02 * z, rh=(17 - .4 * l2, -39 + .5 * z), q=1.2 * l3, lf=(0, -1.8 * a), rf=(0, -1.8 * c), pot=.03 * l2, t=t,
        puff=((2 + 3 * u + 2 * math.sin(u * 5), -103 - 17 * u, .8 + 5. * math.sin(math.pi * u) ** .8), (1 + 3 * ((u + .5) % 1), -102 - 12 * ((u + .5) % 1), .6 + 3. * math.sin(math.pi * ((u + .5) % 1)))))
Z = {**idle(0).p, 'puff': ()}
AT = steps(Z, None, dict(x=0., lean=-2, sq=.97, look=(-1.6, 2.2), brow=0., lh=(-37, -27), el=(-47, -41), sh=-.95, fire=.7, jaw=5., t=.1, drop=.3), dict(x=3, lean=3, sq=.98, brow=.7, lh=(-51, -39), el=(-47, -52), sh=-.25, load=1., fire=.3, jaw=2., look=(-1.8, .4), q=-1.5, t=.2, drop=.2), dict(x=9, lean=11, sq=.95, wide=1.03, brow=1.3, lh=(-42, -72), el=(-54, -60), sh=-2.75, fire=.5, jaw=1., q=-4., lf=(-4, -5), t=.3, drop=.1), dict(x=-20, y=11, lean=-7, sq=1.05, wide=.98, lh=(-55, -73), el=(-50, -58), sh=2.35, jaw=6., eyes=1.1, fire=.9, q=5., lf=(-13, -11), rf=(8, -4), t=.4, pot=-.12, rh=(20, -43)),
    dict(x=-42, y=0, lean=-15, sq=.92, wide=1.06, lh=(-66, -27), el=(-55, -44), sh=.92, load=0., jaw=9., brow=1.6, fire=1.35, q=7., lf=(-9, 0), rf=(12, -3), t=.5, pot=.14), dict(lean=-13, sq=.94, sh=1.0, lh=(-65, -25), jaw=6., q=1., fire=1.1, rf=(9, 0), t=.6, pot=.05), dict(x=-31, y=4, lean=-4, sq=1.01, wide=1., lh=(-59, -36), el=(-50, -48), sh=.5, jaw=2., brow=.7, q=-3., fire=.9, lf=(-4, -5), rf=(3, 0), t=.7, pot=0., rh=(18, -40)), dict(x=-15, y=0, lean=2, sq=.98, lh=(-55, -30), el=(-47, -42), sh=.1, brow=0., jaw=1., eyes=.92, q=-2., lf=(0, 0), rf=(2, -4), t=.8, drop=.2), dict(x=-4, lean=1, sq=1., brow=-.4, sh=-.08, lh=(-54, -28), el=(-46, -39), q=.6, rf=(0, 0), lf=(0, -2), t=.9, drop=.35, fire=.8))
def attack(i):
    f = idle(0) if i == 0 else figure(**AT[i])
    if i == 2: embers(f, -58, -26, 12, .9, 5, 2)
    if i == 4: embers(f, -66, -96, 20, 1., 7, 1)
    if i == 5:
        f.smoke([(CX - 126 + 25 * math.cos(a) * 1.1, GROUND - 14 - 22 * max(0, math.sin(a)), 9 - 1.2 * (n % 3), .98) for n, a in enumerate(np.linspace(0, math.pi, 7))], ASH, seed=5); f.glow(blast(CX - 126, GROUND - 14, 17, 1.15, 5) * ~f.solid, FIRE); embers(f, -126, -16, 40, 1.1, 12, 3); dust(f, CX - 44, GROUND - 1, 7, 34, .8, 4)
    if i == 6: f.smoke([(CX - 128 + 33 * math.cos(a) * 1.1, GROUND - 14 - 32 * max(0, math.sin(a)), 9.4 - 1.6 * (n % 3), .95) for n, a in enumerate(np.linspace(-.1, math.pi, 8))], ASH, seed=5); f.glow(blast(CX - 126, GROUND - 14, 16, .42, 6) * ~f.solid, FIRE); embers(f, -126, -22, 46, .9, 12, 3)
    if i == 7: f.smoke([(CX - 128 + 38 * math.cos(a) * 1.1, GROUND - 18 - 40 * max(0, math.sin(a)), 6 - 1.6 * (n % 3), .9) for n, a in enumerate(np.linspace(-.1, math.pi, 8))], ASH, seed=5); embers(f, -124, -30, 46, .6, 8, 3)
    return f
CT = steps(Z, None, dict(sq=1.03, lean=2, swell=.35, jaw=3., eyes=1.05, brow=-.3, look=(-1, -1.6), drop=.2, fire=1., t=.1), dict(sq=1.05, lean=3, swell=.75, jaw=6., fire=1.4, t=.2, drop=0., q=2.), dict(sq=.99, wide=1.03, lean=1, swell=1.35, jaw=-1.5, eyes=.35, brow=.8, look=(-1, 0), fire=.5, t=.3, q=4., pot=.06, rh=(20, -42)), dict(sq=.93, wide=1.05, lean=-4, swell=.2, jaw=9., eyes=1.05, brow=1., fire=.25, t=.4, q=-3., pot=-.10), dict(sq=.97, wide=1.02, lean=-3, swell=.1, jaw=8., look=(-1.8, .4), fire=.3, t=.5, q=1.), dict(sq=.99, wide=1., lean=-1, swell=0., jaw=6., fire=.4, t=.6, q=2., pot=0.), dict(jaw=4., eyes=1., brow=.7, t=.68, q=0.), dict(jaw=3., lean=0, brow=.2, t=.76, fire=.55), dict(jaw=1.5, brow=-.2, eyes=.6, t=.84, sq=.98, fire=.65, drop=.15, rh=(17, -39)), dict(jaw=1., brow=-.5, eyes=.92, t=.92, sq=1., fire=.75, drop=.35), None)
def cast(i):
    if i in (0, 11): return idle(0)
    f = figure(**CT[i]); k = i - 4
    if i in (2, 3):
        for n in range(4): a = 2.75 + .24 * n; d = 58 - 14 * (i - 2) - 5 * (n % 2); f.glow(tube([(CX - 4 + math.cos(a) * (d + 18), GROUND - 22 - math.sin(a) * (d + 18) * .8), (CX - 4 + math.cos(a) * d, GROUND - 22 - math.sin(a) * d * .7)], (.5, 1.1), 20)[0] * .5 * ~f.solid, FIRE)
    if 0 <= k <= 6:                                                # everything it had not said in a hundred years
        z = (.9, 1.35, 1.6, 1.62, 1.4, 1.02, .55)[k]; g = (.55, .76, .88, .94, 1., 1.06, 1.12)[k]
        L = [(2 + 3 * k, -108 - 6 * k, 12), (-14 - 4 * k, -110 - 5 * k, 9), (20 + 5 * k, -108 - 4 * k, 10), (-40 * g, -98, 11), (46 * g, -92, 11.4), (-60 * g, -74, 11), (62 * g, -66, 12), (-70 * g, -44, 11.4), (68 * g, -38, 11), (-72 * g, -14, 10), (72 * g, -12, 10)]
        f.smoke([(CX + x + 2 * math.sin(k + n), GROUND + y + 2 * math.cos(k * 1.3 + n), r_ * z * (1 if n < 3 or k > 0 else .7), .92 + .1 * (n % 2)) for n, (x, y, r_) in enumerate(L)], SMOG, seed=6)
        f.smoke([(CX + x, GROUND - 4 - 2 * (n % 2), r_ * z * .72, 1.) for n, (x, r_) in enumerate(((-38 * g, 8), (-24 * g, 6), (36 * g, 7.4), (52 * g, 8.4), (-54 * g, 8.4)))], SMOG, over=True, seed=8); f.air &= Y < GROUND + 1; embers(f, 0, -60, 86 * g, .9, 10, k)
    return f
HT = steps(Z, dict(x=9, lean=13, sq=.97, jaw=9., eyes=.3, brow=-1.5, look=(1, -1), drop=0., lh=(-44, -47), el=(-50, -40), sh=.9, rh=(24, -45), q=-6., lf=(-6, -8), rf=(3, 0), pot=.24, fire=.4, t=.1), dict(x=14, lean=17, y=2, jaw=11., eyes=.2, lh=(-42, -54), sh=1.3, q=-8., lf=(-9, -12), pot=.36, fire=.25, t=.2), dict(x=13, y=0, lean=3, sq=.93, wide=1.04, jaw=2., eyes=.6, brow=-.9, look=(-1.4, 1), lh=(-54, -23), el=(-47, -36), sh=-.2, rh=(16, -36), q=5., lf=(0, 0), rf=(3, 0), pot=-.16, fire=.6, t=.35), dict(x=8, lean=-2, sq=.99, wide=1.01, jaw=3., eyes=.9, brow=.5, q=-1., pot=.06, lh=(-54, -28), sh=-.05, fire=.7, t=.5), dict(x=4, lean=1, sq=1., wide=1., jaw=1., brow=0., q=1., pot=0., rh=(17, -39), el=(-46, -39), drop=.2, t=.7), dict(x=1, lean=0, brow=-.4, q=0., drop=.38, t=.9, fire=.75, lh=(-54, -27), sh=-.10), None)
HOT = ((-20, -76, -30, -20, .2, 5), (24, -70, 26, -34, 1., 4.6), (-28, -44, -40, 0, .6, 4.4))
def hurt(i):
    if i == 6: return idle(0)
    f = figure(**HT[i]); rubble(f, .16 * i, HOT[:2]); return f
DT = steps(Z, dict(HT[0]), dict(HT[1]), dict(x=12, y=0, lean=2, sq=.98, jaw=2., eyes=1.05, brow=-1.2, look=(0, 2.4), lh=(-54, -25), el=(-47, -37), sh=-.15, rh=(16, -37), q=2., lf=(0, 0), rf=(2, 0), pot=-.08, fire=.45, t=.35, drop=.1), dict(x=10, lean=-1, jaw=4., fire=.22, t=.5, q=0., pot=0., drop=.3, lh=(-52, -24)), dict(x=11, fire=0., jaw=7., eyes=1.15, brow=-1.6, look=(-1, .6), drop=.7), dict(x=9, lean=1, jaw=2., eyes=.8, sq=.97, fall=.10, drop=1., lh=(-50, -20), el=(-45, -32), pot=.12), dict(x=10, lean=3, jaw=0., eyes=.5, sq=.96, fall=.38, wide=1.04, lh=(-52, -12), el=(-46, -24), sh=-.5, pot=.3, q=4., lf=(-6, 0), rf=(6, 0)), dict(eyes=.2, fall=.72, wide=1.08, lh=(-56, -8), el=(-48, -16), sh=-.9, q=7., lf=(-11, 0), rf=(11, 0)), dict(new=1, x=8, fall=1., fire=0., sq=1.03), dict(sq=.98, fire=.25), dict(sq=1., fire=.5), dict(fire=.62), dict(fire=.5), dict(fire=.62))
def death(i):
    f = figure(**DT[min(i, len(DT) - 1)])
    if 1 <= i <= 6: rubble(f, .16 * i, HOT[:2])
    if 5 <= i <= 7: k = i - 5; f.smoke([(CX + 10 + 3 * math.sin(j + k), GROUND - 46 - 10 * j - 5 * k, (4.4 - .7 * j) * (1 - .2 * k), 1.) for j in range(4)], ASH, over=False, seed=3); f.smoke([(CX + 14 + 2 * math.sin(j + k), GROUND - 106 - 10 * j - 6 * k, 5.4 - .8 * j, .95) for j in range(4)], ASH, seed=4)
    if 7 <= i <= 9: rubble(f, .14 * (i - 6), HOT + ((30, -40, 50, -10, .4, 4.8), (-10, -60, -60, -30, .8, 5)))
    if 8 <= i <= 10: dust(f, CX + 8, GROUND - 1, 12, 62, (1., 1.4, .8)[i - 8], 6, ASH)
    f.gone = {11: .10, 12: .27, 13: .47, 14: .68, 15: .90, 16: 9}.get(i, 0); return f
CLIPS = dict(idle=(idle, 24), attack=(attack, 10), cast=(cast, 12), hurt=(hurt, 7), death=(death, 17)); STRIKES = dict(attack=[5]); VOICE, LIGHT, BITS = 'furnace', FIRE, STONE
