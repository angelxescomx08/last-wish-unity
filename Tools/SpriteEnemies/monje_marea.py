"""Monje de la Marea: he has not moved in years. It is the water that goes up, goes down and, now and then, hits people."""
import kit; CANVAS = (292, 156, 168, 138); kit.canvas(*CANVAS)
from kit import *
SKIN = ramp('1a163c', '3e3a7a', '6a70b6', '9fadde', 'd8e0f8'); ROBE = ramp('32101e', '7e2c1a', 'cc621a', 'f2a02c', 'ffdc74'); WATER = ramp('0b1836', '143f6c', '1f7c9e', '4dbcc6', 'a6eee2', 'f4fffa'); BEAD = ramp('240c1c', '6a1c34', 'b83e4a', 'f08c78'); GOLD = ramp('6a3a14', 'd89a30', 'ffe28a'); BROW = ramp('5c5a86', 'b4b4d2', 'f0f0fa', 'ffffff'); MOON = ramp('2c3484', '6482dc', 'aac8ff', 'e8f4ff', 'ffffff')
PALETTE = SKIN + ROBE + WATER + BEAD + GOLD + BROW
#  h: how high the tide holds him; sx: where it carries him; r: how he tilts; lean, sq; head; m1, m2, ma: elbow, hand of the arm of the palm and its turn; n2: the hand in his lap; pearl: over that hand; shut: 0 the lotus of water is open, 1 closed over him; petals: how tall; palm: the great hand of water (x, y, size, turn); one: which eye opens
BASE = dict(sx=0., h=19., r=0., lean=0., sq=1., head=(0., 0., 0.), m1=(-24., -26.), m2=(-31., -41.), ma=0., n1=(22., -23.), n2=(5., -18.), pearl=(2., -26., 1.), shut=0., petals=1., sway=0., breath=0., one=0., lids=0., mouth=0., palm=None, whisk=0., col=1., rim_=1., beads=(), t=0., foam=1.)
def bighand(f, x, y, z, a, t, k=1.):                                # soft as a wall
    c, s = math.cos(a), math.sin(a); V = lambda *L: [(x + (u * c - v * s) * z, y + (u * s + v * c) * z) + tuple(w) for u, v, *w in L]; fl = lambda q, d: .16 * np.sin(q * 11 - t * 14 + d * 2) + .05
    f.limb(V((14, 26), (9, 14), (4, 4)), (8 * z, 11 * z, 13 * z), WATER, -.06, fl, n=30)
    for (bu, bv), (mu, mv), (tu, tv), w in (((9, -10), (13, -22), (14, -33), 4.2), ((2, -13), (3, -28), (3, -41), 4.7), ((-6, -12), (-8, -27), (-10, -39), 4.6), ((-13, -7), (-18, -19), (-22, -29), 4.2)): f.limb(V((bu, bv), (mu, mv), (tu, tv)), (w * z * 1.1, w * z * 1.08, w * z * .8), WATER, .04, fl, n=30); q = V((tu - 1, tv + 1))[0]; f.orb(q[0], q[1], 2.1 * z, 2. * z, WATER, .5, line=WATER[4])
    f.limb(V((10, 6), (18, -1), (23, -11)), (5.6 * z, 5. * z, 3.4 * z), WATER, -.04, fl, n=24)
    f.form(V((-16, -9), (-9, -14), (2, -16), (12, -12), (15, 0), (12, 13), (2, 18), (-9, 14), (-16, 4)), WATER, 11 * z, .06, .10, 4)
    r_ = np.hypot((X - V((-2, 1))[0][0]) / (9 * z), (Y - V((-2, 1))[0][1]) / (10 * z)); th = np.arctan2(Y - V((-2, 1))[0][1], X - V((-2, 1))[0][0]); g = (r_ < 1) & (np.sin(r_ * 9 - th * 2 - t * 9) > .62); f.flat(g, WATER[5]); g = (r_ < 1) & (np.sin(r_ * 9 - th * 2 - t * 9) < -.8); f.flat(g, WATER[1])
def figure(**kw):
    p = dict(BASE); p.update(kw); f = Fig(); t, h, k = p['t'], p['h'], p['shut']; X0 = CX + p['sx']; W_ = lambda *L: [(X0 + q[0], min(GROUND + .6, GROUND + q[1])) + tuple(q[2:]) for q in L]; ht = h / 19.; pe = p['petals']
    c, s = math.cos(p['r']), math.sin(p['r'])
    def at(q): v = q[1] * p['sq']; u = q[0] + p['lean'] * (max(0, -v) / 60) ** 1.4; return (X0 + u * c - v * s, GROUND - h + u * s + v * c) + tuple(q[2:])
    P = lambda *L: [at(q) for q in L]
    def petal(b, tip, shut_, w, lo, seed):                        # a wave that opens like a leaf, with its crest of foam
        tx, ty = tip[0] + (shut_[0] - tip[0]) * k, (tip[1] * (.45 + .55 * ht) * pe) + (shut_[1] - tip[1] * (.45 + .55 * ht) * pe) * k; sg = 1 if tip[0] > b else -1; cu = sg * (1 - 1.4 * k); ty += 1.6 * math.sin(tau * t + seed); w = w * (1 + .5 * k); mx, my = b + (tx - b) * .62 + cu, ty * .5; tx += p['sway'] * abs(ty) / 30
        m = f.form(W_((b - sg * w, .5, 1), (mx - sg * w * .92, my + 2), (tx - sg * w * .42 - cu * 2, ty * .92 - 1), (tx + cu * 4.6, ty - 1.4), (tx + cu * 7, ty + 3.4, 1), (tx + sg * w * .3, ty * .86 + 3), (mx + sg * w * .92, my + 3), (b + sg * w, .5, 1)), WATER, 8, lo, .08, seed); sg = cu
        if k > .3: [f.stroke(W_((b + sg_ * w * .3 * jj, -2), (mx + w * .28 * jj, my), (tx + w * .1 * jj, ty * .8)), WATER[3 if jj > 0 else 5], .55, m) for jj, sg_ in ((-1, 1), (1, 1))]
        for j in (-.5, .05, .55): f.stroke(W_((b + w * j, -1), (mx + w * j * .9, my + 1), (tx + w * j * .3, ty * .84)), WATER[4 if j < .3 else 1], .6, m)
        if p['foam'] > .3: [f.orb(X0 + tx + sg * u, GROUND + ty + v, r_, r_ * .9, WATER, .42, line=WATER[3]) for u, v, r_ in ((-3.4, .4, 1.9), (0, -1.6, 2.4), (3.6, -.6, 2.), (6.6, 2.6, 1.5))]
    if pe > .05: petal(-22, (-44, -27), (-20, -76), 13, -.12, 1); petal(26, (46, -28), (24, -78), 13, -.16, 2); petal(-9, (-24, -35), (-6, -88), 12, -.18, 3); petal(12, (26, -37), (14, -88), 12, -.20, 4)
    # the column that carries him
    if h > 3 and p['col'] > 0:
        m = f.form(W_((-34, .5, 1), (-24, -h * .3), (-22, -h - 1), (0, -h - 3), (23, -h - 1), (25, -h * .3), (36, .5, 1)), WATER, 9, -.08); fl = np.sin((X - X0) * .52 + np.sin((Y + t * 40) * .16) * 1.2); f.flat(m & (fl > .93), WATER[4]); f.flat(m & (fl < -.95), WATER[0])
    # him: what does not move
    f.form(P((8, -45), (15, -40), (17, -28), (14, -12), (-2, -10), (-12, -14), (-15, -28), (-13, -40), (-4, -46)), SKIN, 8, .0, .06); f.stroke(P((1, -35), (7, -33), (13, -35)), SKIN[1], .7); f.stroke(P((9, -26), (12, -24)), SKIN[1], .6)
    def palmarm(front):
        a, e, w = (-11, -40), p['m1'], p['m2']; f.limb(P(((e[0] + w[0]) / 2, (e[1] + w[1]) / 2), w), (3., 2.5), SKIN, -.02, n=14); d = math.atan2(w[1] - e[1], w[0] - e[0]); nx, ny = -math.sin(d), math.cos(d); nx, ny = (nx, ny) if ny > 0 or abs(ny) < .3 and nx > 0 else (-nx, -ny); m = (e[0] * .45 + w[0] * .55, e[1] * .45 + w[1] * .55)
        f.form(P((a[0] + 2, a[1] - 5), ((a[0] + e[0]) / 2 - nx * 5, (a[1] + e[1]) / 2 - ny * 5), (e[0] - nx * 5, e[1] - ny * 5), (m[0] - nx * 4.4, m[1] - ny * 4.4), (m[0] + nx * 3, m[1] + ny * 4), (m[0] + nx * 5 + p['whisk'], m[1] + 14), (e[0] + nx * 4 + p['whisk'] * .6, e[1] + 13), (a[0] + 1, a[1] + 14)), ROBE, 5, -.03, .08, 4); f.stroke(P((a[0], a[1] + 4), (e[0] + 1, e[1] + 3), (m[0] + nx * 2, m[1] + 8)), ROBE[1], .8); f.stroke(P((m[0] - nx * 4, m[1] - ny * 4), (m[0] + nx * 3, m[1] + ny * 4), (m[0] + nx * 5 + p['whisk'], m[1] + 14)), ROBE[4], .7)
        o = at(w); a_ = p['ma'] + p['r']; c2, s2 = math.cos(a_), math.sin(a_); H_ = lambda *L: [(o[0] + u * c2 - v * s2, o[1] + u * s2 + v * c2) + tuple(z) for u, v, *z in L]
        for u, v in ((3.4, -10.6), (.8, -13), (-2.2, -12.4), (-5, -9.6)): f.limb(H_((u * .7, -3), (u * .95, v * .6), (u * 1.1, v)), (1.7, 1.6, 1.1), SKIN, .10, n=14)
        f.limb(H_((2.6, -1), (6, -3), (7.4, -6.4)), (1.8, 1.6, 1.), SKIN, .08, n=12); f.form(H_((-3.8, -5), (0, -6.4), (3.4, -5), (3.6, 0), (1.6, 3), (-2, 3), (-4, 0)), SKIN, 3, .10); f.stroke(H_((-2.4, -2), (0, -.6), (2, -2.6)), SKIN[1], .5)
    palmarm(False)
    # the robe, over one shoulder, and the knees
    f.form(P((-14, -10), (-17, -28), (-15, -41), (-7, -47), (0, -44), (6, -34), (13, -22), (17, -8), (2, -6)), ROBE, 8, .04, .10, 2)
    for L, q in ((((-6, -45), (-1, -32), (8, -18)), 1), (((-10, -43), (-8, -28), (-2, -14)), 1), (((-13, -38), (-13, -26), (-10, -12)), 1), (((-1, -43), (5, -33), (13, -21)), 4)): f.stroke(P(*L), ROBE[q], .75)
    f.form(P((-31, -5), (-28, -11.4), (-15, -14.6), (3, -13), (8, -4), (-4, 2), (-22, 2)), ROBE, 6, -.03, .10, 3); [f.stroke(P(*L), ROBE[1], .8) for L in (((2, -11), (-12, -10), (-26, -6)), ((-2, -7), (-12, -6), (-22, -1)))]; f.stroke(P((-6, -12.6), (-17, -12), (-27, -9)), ROBE[4], .7)
    f.form(P((-6, -7), (-12, -7.6), (-19, -6.6), (-23, -3.6), (-21, -.6), (-14, .4), (-5, 1)), SKIN, 2.6, .08); [f.orb(*at((-22.4 + .7 * j, -5.4 + 1.7 * j)), 1.6, 1.25, SKIN, .14, line=SKIN[1]) for j in range(4)]; f.stroke(P((-17, -4), (-12, -2.6), (-8, -3)), SKIN[1], .5)
    f.form(P((33, -5), (30, -12), (18, -16), (4, -14.4), (-5, -9), (-9, -2.6), (-4, 2), (10, 3), (27, 2)), ROBE, 7, .08, .10, 3); [f.stroke(P(*L), ROBE[1], .8) for L in (((4, -12), (17, -11), (29, -7)), ((0, -8.4), (13, -6.4), (25, -1)), ((-4, -4), (6, -2.4), (14, 1)))]; [f.stroke(P(*L), ROBE[4], .6) for L in (((7, -13.4), (18, -13), (28, -9.6)), ((-3, -6), (6, -5), (14, -3)))]
    f.form(P((-8, -13), (2, -12.4), (4, -5), (1, 2.4, 1), (-3, 6.4 + .4 * p['whisk'], 1), (-6, 2, 1), (-9, -4)), ROBE, 3, .10, .06, 6); f.stroke(P((-3, -11), (-3, -4), (-3, 3)), ROBE[1], .7)
    # beads: a hundred and eight; we stopped counting
    if not p['beads']:
        for j in range(13): q = curve(P((-9, -42), (-9, -28), (-1, -21), (8, -28), (9, -43)), j / 12); f.orb(q[0] + .5 * math.sin(tau * t + j), q[1], 2.2 if j != 6 else 2.9, 2.1 if j != 6 else 2.8, BEAD if j != 6 else GOLD, .10)
        q = at((-1, -17.4)); f.limb([q, (q[0] + p['whisk'] * .3, q[1] + 4), (q[0] + p['whisk'] * .6, q[1] + 7)], (1.2, 1.7, 1.2), BEAD, .1, n=12)
    # near arm: bare, long, and the hand under the pearl
    a, e, w = (13, -39), p['n1'], p['n2']; f.limb(P(a, (a[0] * .4 + e[0] * .6 + 1.4, a[1] * .4 + e[1] * .6), e, ((e[0] + w[0]) / 2 + 1, (e[1] + w[1]) / 2 + 1.6), w), (5., 4.4, 4., 3.4, 2.4), SKIN, .06, n=50); [f.orb(*at((e[0] * .62 + w[0] * .38 + u * .4, e[1] * .62 + w[1] * .38 + u)), 1.5, 1.5, GOLD, .1) for u in (-2.6, 0, 2.6)]
    f.form(P((w[0] + 4, w[1] - 2.4), (w[0] - 2, w[1] - 1.2), (w[0] - 7, w[1] - 3.4), (w[0] - 9, w[1] - 2), (w[0] - 5, w[1] + 2), (w[0] + 2, w[1] + 2.8)), SKIN, 2.4, .12); f.stroke(P((w[0] - 7, w[1] - .6), (w[0] - 1, w[1] + 1)), SKIN[1], .5)
    # head: all that thinking has to fit somewhere
    o = at((-3 + p['head'][0], -53 + p['head'][1])); r = p['head'][2] + p['r'] + .010 * p['lean']; cr, sr = math.cos(r), math.sin(r); Q = lambda *L: [(o[0] + u * cr - v * sr, o[1] + u * sr + v * cr) + tuple(z) for u, v, *z in L]; br, wk = p['breath'], p['whisk']
    f.limb([at((1, -42)), Q((2, 6))[0]], (4.6, 4.4), SKIN, -.12, n=10)
    f.form(Q((11, -5), (16, -8), (18, -2), (16.6, 6), (15, 11), (12.4, 10), (12, 2)), SKIN, 2, .02); q = Q((14.6, 10.6))[0]; f.flat(np.abs(np.hypot(X - q[0], Y - q[1] - 1) - 2.1) < .75, GOLD[1]); f.stroke(Q((13.4, -4), (15.4, -5), (15, 2)), SKIN[1], .5)
    hd = f.form(Q((-13 - br, 1.6), (-13, -7), (-10.4, -16), (-3.4, -23), (5, -26), (12.4, -24), (16, -17), (15, -7), (13 + br, 2), (7, 9 + br * .4), (-2, 11 + br * .3), (-10 - br, 8)), SKIN, 9, .08, .05)
    for L in (((-6, -13.4), (1, -15), (8, -13.4)), ((-4, -16.8), (3, -18.4), (9, -16.6)), ((-1, -20), (4, -21.2), (9, -19.6))): f.stroke(Q(*L), SKIN[2], .6, hd)
    f.stroke(Q((-1, -23.4), (5, -24.8), (10, -22.8)), SKIN[4], .8, hd)
    # the moon on his brow says when
    q = Q((-3.4, -9.6))[0]; mn = (np.hypot(X - q[0], Y - q[1]) < 3.2) & (np.hypot(X - q[0] - 1.7, Y - q[1] + .8) > 2.5) & hd; f.flat(grow(mn) & hd, SKIN[1]); f.glow(np.where(mn, .5 + .5 * p['rim_'], 0), MOON)
    # eyes: two lines at peace, or one that checks
    for j, (u, w1) in enumerate(((-8.4, 3.4), (3.2, 4.6))):
        q = Q((u, -1.4))[0]; op = p['one'] if j == 1 else p['lids']
        if op > .45: f.flat((np.hypot((X - q[0]) / (w1 + 1), (Y - q[1]) / 3.6) < 1) & hd, SKIN[1]); f.eye(q[0], q[1], w1, 3.2, MOON, op, 0, SKIN[0], look=(-.8, 0), cut=hd, k=1.1); f.flat((np.hypot(X - q[0] + 1, Y - q[1]) < 1.15) & hd, SKIN[0])
        else: f.form(Q((u - w1, -1.6), (u - w1 * .5, -4), (u + w1 * .5, -4), (u + w1, -1.6), (u + w1 * .5, .8), (u - w1 * .5, .8)), SKIN, 1.8, .20, line=SKIN[1]); f.stroke(Q((u - w1, -1), (u - w1 * .4, 1.2), (u + w1 * .4, 1.2), (u + w1, -1)), SKIN[0], .95); f.stroke(Q((u - w1 * .6, 3), (u + w1 * .6, 3)), SKIN[2], .5)
    f.form(Q((-3.6, -1.6), (-6.8, 1.6), (-8.8, 4), (-6.6, 5.6), (-3.4, 5), (-1.6, 2.4)), SKIN, 2, .18); q = Q((-6.4, 4.8))[0]; f.flat(np.hypot(X - q[0], Y - q[1]) < .7, SKIN[0])
    if p['mouth'] > .2: q = Q((-3.4, 8))[0]; f.flat(np.hypot((X - q[0]) / (1.8 + p['mouth']), (Y - q[1]) / (.8 + 1.6 * p['mouth'])) < 1, SKIN[0])
    else: f.stroke(Q((-7.6, 7.2), (-3.4, 8.6), (2.4, 6.6)), SKIN[0], .9)
    if br > 1: q = Q((8, 5))[0]; f.stroke([(q[0] - 1, q[1] - 2), (q[0] + 1.4, q[1]), (q[0], q[1] + 2.4)], SKIN[1], .6, hd)
    # eyebrows and whiskers like those of an old carp: they follow the water, never him
    for A, w1 in ((((-7, -5.6), (-13, -8), (-18.6 - wk * .4, -1), (-18 - wk, 13)), 1.5), (((0, -5.8), (9, -9), (19 + wk * .2, -3), (20 + wk * .8, 11), (17 + wk * 1.3, 21)), 1.8)): f.limb(Q(*A), (w1, w1 + .3, w1, .5), BROW, .14, n=40)
    for A in (((-8, 6.4), (-13.4, 8.4), (-15.4 - wk * .5, 17), (-13 - wk, 27)), ((3, 6.8), (8.4, 9.4), (10 + wk * .4, 19), (7 + wk * 1.1, 31))): f.limb(Q(*A), (.9, 1.3, 1.1, .4), BROW, .2, n=40)
    x, y, z = p['pearl']                                           # the pearl that pulls the sea
    if z > .05: q = at((x, y)); f.orb(q[0], q[1], 4.2 * z, 4.2 * z, BROW, .1); d = np.hypot(X - q[0], Y - q[1]); f.glow(np.where(d < 3.4 * z, 1.05 - .16 * d, 0) + np.where((d > 5.6 * z) & (d < 7 * z) & CHECK & ~f.solid, .3 * p['rim_'], 0), MOON)
    # leaves in front
    if pe > .05: petal(-26, (-37, -13), (-16, -66), 11, .02, 5); petal(29, (39, -14), (19, -68), 11, -.02, 6); petal(-9, (-13, -10), (-6, -73), 12, .06, 7); petal(11, (15, -10.6), (10, -76), 12, .03, 8)
    for j, (x, y) in enumerate(p['beads']): f.orb(CX + x, min(GROUND - 2, GROUND + y), 2.2, 2.1, BEAD if j else GOLD, .12)
    # the sea he sits on
    R = 50 + 5 * math.sin(tau * t) if pe > .05 else 40; d = np.hypot((X - X0) / R, (Y - GROUND - .2) / 3.2); m = (d < 1) & ~f.solid; f.ink(m, WATER, .30 + .24 * np.sin(d * 13 - t * tau * 2)); f.norim |= m
    if p['palm']: x, y, z, a = p['palm']; d = np.hypot((X - CX - x - 22 * z) / 34, (Y - GROUND - .2) / 3.); m = (d < 1) & ~f.solid; f.ink(m, WATER, .34 + .24 * np.sin(d * 13 - t * tau * 2)); f.norim |= m; bighand(f, CX + x, GROUND + y, z, a, t)
    f.p = p; return f
def spray(f, x, y, k, n=9, R=26, seed=0, up=1.):                    # what jumps when water hits
    f.smoke([(x + R * k * math.cos(j * 2.4 + seed) * (.5 + .5 * ((j * 7) % 5) / 4), y - R * k * up * abs(math.sin(j * 1.7 + seed)) * (.6 + .5 * ((j * 3) % 4) / 3), (4.8 - 3. * k) * (.7 + .6 * ((j * 5) % 4) / 3), 1.1) for j in range(n)], WATER[2:], seed=seed + 3)
def idle(i):
    t, b, l, l2, l3 = sway(i)                                     # the tide goes up and down; he does not notice
    return figure(t=t, h=19 + 5 * b, sq=1 + .012 * l, head=(0, -.6 * l2, .02 * l2), m1=(-24, -26 - .8 * l2), m2=(-31, -41 - 1.4 * l2), ma=.05 * l3, n2=(5, -18 - .4 * l2), pearl=(2, -26 - 1.6 * l3, 1.), whisk=-2.4 * l2, sway=1.6 * l, rim_=.7 + .3 * b, one={12: .5, 13: .8, 14: 1., 15: 1., 16: .9, 17: .6}.get(i, 0))
AT = steps(BASE, None, dict(h=14, petals=.95, sq=.99, m1=(-23, -24), m2=(-26, -39), whisk=2, rim_=.8), dict(h=8, petals=.8, sq=.97, r=.03, m1=(-21, -23), m2=(-19, -36), ma=.1, whisk=4, rim_=1., pearl=(2, -28, 1.)), dict(h=4, petals=.55, sq=.95, r=.06, lean=3, m1=(-20, -24), m2=(-15, -35), ma=.14, whisk=6, head=(1, 1, .04)),
    dict(sx=-12, h=32, petals=1.35, sq=1.02, r=-.05, lean=-3, m1=(-26, -31), m2=(-37, -42), ma=-.1, whisk=-7, sway=8, head=(0, 0, -.03), pearl=(2, -31, 1.1), palm=(-58, -42, 1., .22)), dict(sx=-22, h=27, petals=1.2, r=-.08, lean=-6, m1=(-29, -35), m2=(-43, -41), ma=-.35, whisk=5, sway=-4, one=.7, palm=(-94, -41, 1.38, -.16)), dict(h=23, petals=1., r=-.06, m2=(-42, -39), ma=-.4, whisk=2, one=1., palm=(-98, -33, 1.36, -.42)),
    dict(sx=-15, h=15, petals=.85, r=-.02, lean=-2, m1=(-26, -29), m2=(-36, -40), ma=-.15, whisk=-3, sway=3, one=.9, palm=None, pearl=(2, -28, 1.)), dict(sx=-7, h=22, petals=1.05, r=.02, lean=0, m1=(-24, -27), m2=(-32, -41), ma=0., whisk=2, sway=-2, one=.4, rim_=.8), dict(sx=-1, h=18, petals=1., r=0., m2=(-31, -41), whisk=-1, sway=1, one=0.))
def attack(i):
    if i == 0: return idle(0)
    f = figure(**{**AT[i], 't': i / 10})
    if i in (2, 3): spray(f, CX, GROUND - 2, .7 if i == 2 else 1., 8, 46, 2, .25)
    if i == 4: spray(f, CX - 40, GROUND - 3, .5, 9, 30, 3)
    if i == 5: f.glow(blast(CX - 122, GROUND - 48, 20, 1., 4, 1.3) * (~f.solid), MOON); spray(f, CX - 96, GROUND - 3, .55, 11, 40, 4)
    if i == 6: spray(f, CX - 112, GROUND - 14, .8, 12, 34, 4, 1.2)
    if i == 7: spray(f, CX - 98, GROUND - 1, .9, 15, 38, 5, .9)
    if i == 8: spray(f, CX - 98, GROUND - 1, 1.25, 10, 40, 5, .35)
    return f
def bubbles(f, t, k=1.):
    hot = np.zeros((H, W))
    for j in range(9): u = (t * 1.6 + j * .29) % 1; r_ = 2.2 + 2.6 * u * (.4 + .3 * (j % 3)); d = np.hypot(X - CX - 26 * math.sin(j * 2.4) - 3 * math.sin(u * 8 + j), Y - GROUND + 74 + 52 * u); hot = np.maximum(hot, np.where((d < r_) & (d > r_ - 1.1), (.95 - .5 * u) * k, 0)); hot = np.maximum(hot, np.where(np.hypot(X - CX - 26 * math.sin(j * 2.4) - 3 * math.sin(u * 8 + j) + r_ * .4, Y - GROUND + 74 + 52 * u + r_ * .4) < .7, .9 * k, 0))
    f.glow(np.where(~f.solid, hot, 0), MOON)
CT = steps(BASE, None, dict(h=22, sq=1.02, breath=.8, mouth=.5, head=(0, -1, .04), whisk=-4, m2=(-29, -38)), dict(h=25, sq=1.05, breath=2., mouth=.9, head=(1, -2, .08), whisk=-6, m1=(-22, -25), m2=(-24, -35), ma=.2, petals=1.1, rim_=1.2), dict(h=20, breath=3.2, mouth=0., sq=1.03, shut=.35, m1=(-20, -22), m2=(-18, -30), head=(0, 0, 0.), whisk=2), dict(h=12, shut=.8, sq=1., whisk=5, petals=1.05), dict(h=9, shut=1., whisk=3), dict(h=10, shut=1.02, whisk=-3, breath=3.4), dict(h=9, shut=1., whisk=3), dict(h=14, shut=.72, breath=2.6, whisk=-2, one=.6), dict(h=25, shut=.12, petals=1.15, breath=0., mouth=.8, sq=.99, whisk=-5, m1=(-23, -25), m2=(-28, -38), ma=0., one=0.), dict(h=22, shut=0., petals=1., mouth=0., whisk=2, sq=1., m1=BASE['m1'], m2=BASE['m2'], rim_=.9), None)
def cast(i):
    if i in (0, 11): return idle(0)
    f = figure(**{**CT[i], 't': i / 12})
    if 4 <= i <= 8: bubbles(f, i / 12)
    if i == 9: spray(f, CX, GROUND - 40, .8, 14, 50, 6, .8)
    return f
HT = steps(BASE, dict(sx=5, h=22, r=.20, lean=6, sq=.98, head=(3, -1, .18), m1=(-20, -36), m2=(-28, -52), ma=.3, one=1.15, lids=1.1, mouth=1., whisk=-9, sway=9, petals=1.15, pearl=(-4, -38, 1.)), dict(sx=9, h=20, r=.30, lean=9, head=(5, 0, .26), m1=(-18, -40), m2=(-24, -57), pearl=(-10, -46, 1.), petals=1.25, whisk=-11, sway=12), dict(sx=7, h=13, r=.08, lean=3, head=(1, 1, .04), m1=(-22, -30), m2=(-31, -43), ma=.1, one=1., lids=.6, mouth=.5, whisk=6, sway=-6, petals=.8, pearl=(-2, -34, 1.)), dict(sx=4, h=23, r=-.06, lean=-2, head=(-1, 1, -.03), m1=(-24, -26), m2=(-32, -41), ma=-.05, lids=0., one=1., mouth=0., whisk=-4, sway=4, petals=1.1, pearl=(2, -26, 1.)), dict(sx=2, h=17, r=.02, lean=0, sq=1., head=(0, 0, 0.), one=.8, whisk=2, sway=-2, petals=1.), dict(sx=0, h=20, r=0., one=.3, whisk=-1, sway=1, ma=0., m2=BASE['m2']), None)
def hurt(i):
    if i == 6: return idle(0)
    f = figure(**{**HT[i], 't': i / 7})
    if i < 3: spray(f, CX - 40, GROUND - 20, .4 + .3 * i, 9, 28, 2)
    return f
def roll(k): return tuple((8 + (a - 5) * 9 * min(1.2, k) + 5 * math.sin(a * 2.1), min(-2., -30 - (18 + 8 * (a % 3)) * k + 46 * k * k)) for a in range(11))
DT = steps(BASE, dict(HT[0]), dict(HT[1]), dict(sx=6, h=24, r=.04, lean=1, sq=1., head=(0, 0, 0.), m1=(-24, -27), m2=(-31, -42), one=.9, lids=.7, mouth=.3, whisk=3, sway=0., petals=.7, pearl=(2, -26, 1.)), dict(sx=4, h=22, r=0., petals=.3, foam=0., lids=1., one=1.1, whisk=0), dict(h=21, petals=0., col=0., lids=1.2, one=1.25, mouth=.6, head=(-1, 1, -.08), m2=(-32, -36), ma=-.5), dict(h=9, whisk=-12, sq=1.04, mouth=1., m1=(-24, -36), m2=(-29, -51), ma=.1, head=(0, -1, 0.), pearl=(2, -36, 1.)), dict(h=0, whisk=5, sq=.84, mouth=.4, lids=.3, one=.3, m1=(-25, -21), m2=(-33, -34), ma=-.2, head=(0, 2, .03), pearl=(2, -26, .8)), dict(sx=0, h=8, r=.26, sq=1., lids=0., one=0., mouth=0., whisk=0, head=(0, 0, .04), rim_=.4, pearl=(2, -24, 0.)), dict(sx=-16, h=26.5, r=.92, whisk=-8, rim_=.1), dict(sx=-30, h=33, r=1.82, whisk=-3, rim_=-.4, m1=(-25, -28), m2=(-36, -39), ma=.1), dict(sx=-30, h=33.4, r=1.74, whisk=1), dict(h=33, r=1.8, whisk=0), dict(h=33, r=1.8))
def death(i):
    f = figure(**{**DT[min(i, len(DT) - 1)], 't': i / 17, 'beads': roll((i - 6) / 3) if i >= 7 else ()})
    if i in (3, 4): spray(f, CX, GROUND - 2, .7 + .5 * (i - 3), 14, 46, 2, .3)
    if i in (7,): spray(f, CX, GROUND - 1, .6, 12, 44, 5, .5)
    if i in (10, 11): dust(f, CX + 34, GROUND - 1, 8, 26, .9 if i == 10 else .5, 4)
    f.gone = {11: .10, 12: .27, 13: .47, 14: .68, 15: .90, 16: 9}.get(i, 0); return f
CLIPS = dict(idle=(idle, 24), attack=(attack, 10), cast=(cast, 12), hurt=(hurt, 7), death=(death, 17)); STRIKES = dict(attack=[5]); VOICE, LIGHT, BITS = 'acolyte', MOON, WATER
