"""El Jardín Prohibido: a gate, a path, two flowers that look at you. Nobody waters it, and nobody who came in to see it has come out. It walks at night, on its roots."""
import kit; CANVAS = (412, 236, 260, 212); kit.canvas(*CANVAS)
from kit import *
HEDGE = ramp('0a1d22', '114038', '1d6b44', '469a46', '92ca4e', 'def08a'); STONE = ramp('2b2742', '5c5b7a', '9699aa', 'd3d5ce', 'fdfaec'); IRON = ramp('0c0b16', '282a40', '565c78', 'a6acbe'); ROSE = ramp('3c0a2c', '8f1449', 'de306c', 'ff8096', 'ffd6cc'); GOLD = ramp('4c2610', 'aa661c', 'f2ae32', 'ffe884'); EARTH = ramp('160c12', '3a241f', '6b4731', 'a07650'); BRICK = ramp('4a1822', '92393a', 'd06a50', 'f4ae82'); WATER = ramp('1c4884', '3e8fd2', '9cdef6', 'f6ffff'); LILAC = ramp('2e1a66', '6140b2', 'a582ea', 'e4d4ff')
POLLEN = ramp('4a2608', 'b2711a', 'f6c43c', 'fff29a', 'ffffff')
PALETTE = HEDGE + STONE + IRON + ROSE + GOLD + EARTH + BRICK + WATER + LILAC
#  gate: how far its two leaves are open; jaw: how much the arch lifts; path: the points of the tongue of bricks; eye1, eye2: where each flower looks from (its middle), o1, o2: how open; vine: the thorny stem, from the lawn to the rose; bud: how open the rose is
#  tilt: the front of the garden off the ground; tree: how the cypresses sway; flowers: how much is in bloom; thorns: how long; wither: how much of it is dead; water: the fountain; walk: the step of the roots
BASE = dict(x=0., y=0., lean=0., sq=1., wide=1., tilt=0., gate=.22, jaw=.2, path=((-26., -21.), (-30., -13.), (-46., -7.), (-62., -5.), (-72., -9.)), eye1=(-54., -124., 0.), eye2=(-10., -128., 0.), o1=1., o2=1., brow=.2, look=(-1.6, .6), vine=((-72., -20.), (-84., -42.), (-76., -66.), (-88., -88.)), bud=.25, vback=0, tree=0., flowers=.45, thorns=0., wither=0., water=1., walk=0., glow=.55, leaves=1., fly=None, petals=(), motes=(), drop=0., t=0.)
def figure(**kw):
    p = dict(BASE); p.update(kw); f = Fig(); t = p['t']; ct, st = math.cos(p['tilt']), math.sin(p['tilt']); tr = p['tree']; j = p['jaw'] * 15
    def at(q):
        h = max(0., -q[1] / 130); u, v = q[0] * p['wide'] + p['lean'] * h ** 1.4, -p['y'] + q[1] * p['sq']; u, v = 60 + (u - 60) * ct - (v + 6) * st, -6 + (u - 60) * st + (v + 6) * ct; return (CX + p['x'] + u, min(GROUND + .6, GROUND + v)) + tuple(q[2:])
    P = lambda *L: [at(q) for q in L]; o = at((0, -40)); ax, ay = int(round(o[0])), int(round(o[1])); gx, gy = (X - ax).astype(int) + 600, (Y - ay).astype(int) + 600; r3 = gy // 3; cx_, cy_ = (gx + 2 * (r3 % 2)) % 4, gy % 3; big = noise((X - ax) * .13 + 40, (Y - ay) * .13 + 40, 5) - .5
    rnd = ((((gx + 2 * (r3 % 2)) // 4) * 7919 + r3 * 104729) * 31 % 97) / 97.                     # no two leaves catch the same light
    LEAF = .24 * ((cx_ < 2) & (cy_ == 0) & (rnd > .42)) - .22 * ((cx_ >= 2) & (cy_ == 2) & (rnd < .62)) + .10 * (rnd - .5) + .34 * big - .05                    # little clipped leaves
    def hedge(L, R=8., lo=0., soft=True, cut=None): return f.form(P(*L), HEDGE, R, lo, add=LEAF, cut=cut)
    def flower(x, y, r, tone, n=5, a=0., lo=0.):                   # a small one
        d, an = np.hypot(X - x, Y - y), np.arctan2(Y - y, X - x); m = d < r * (.78 + .26 * np.cos(n * an + a)); f.part(m, tone, .62 + lo - .028 * ((X - x) + (Y - y)) * 6 / r, .3, line=HEDGE[0]); f.flat(d < max(.75, r * .26), GOLD[3] if tone is not GOLD else BRICK[1])
    def leaf(a, b, w, lo=0.):
        L = math.hypot(b[0] - a[0], b[1] - a[1]) or 1; n = (-(b[1] - a[1]) / L * w, (b[0] - a[0]) / L * w); m = ((a[0] + b[0]) / 2, (a[1] + b[1]) / 2); f.form([a + (1,), (m[0] + n[0], m[1] + n[1]), b + (1,), (m[0] - n[0], m[1] - n[1])], HEDGE, 2, .12 + lo); f.stroke([a, b], HEDGE[1], .5)
    def stem(L, w, lo, th=0., n=50):                               # a briar with its thorns
        L = P(*L); 
        for k in range(1, 9):
            c, c2 = curve(L, k / 9), curve(L, k / 9 + .02); a = math.atan2(c2[1] - c[1], c2[0] - c[0]) + (1.571 if k % 2 else -1.571); q = 4.2 + th; W_ = np.interp(k / 9, (0, 1), (w[0], w[-1])); f.form([(c[0] + math.cos(a + 1.571) * 2.2, c[1] + math.sin(a + 1.571) * 2.2, 1), (c[0] + math.cos(a) * (W_ + q) - math.cos(a - 1.571 * (1 if k % 2 else -1)) * 2.4, c[1] + math.sin(a) * (W_ + q) - math.sin(a - 1.571 * (1 if k % 2 else -1)) * 2.4, 1), (c[0] - math.cos(a + 1.571) * 2.2, c[1] - math.sin(a + 1.571) * 2.2, 1)], ROSE, 1.5, .10)
        f.limb(L, w, HEDGE, lo, lambda q, d: .13 * np.sin(q * 44 + d * 4), n=n); return L
    def briar():
        L = stem(p['vine'], (5.6, 5.2, 4.6, 4.), .06, 2.4 * p['thorns']); c, c2 = L[-1], curve(L, .93); a = math.atan2(c[1] - c2[1], c[0] - c2[0]); q = curve(L, .42); leaf((q[0], q[1]), (q[0] + 13, q[1] - 7), 3.4); q = curve(L, .7); leaf((q[0], q[1]), (q[0] - 12, q[1] - 5), 3.2, .05); rose(c, a, p['bud'])
    def rose(c, a, o_):                                            # the mace: a rose as big as a head
        co, s = math.cos(a), math.sin(a); K = lambda *L: [(c[0] + u * co - v * s, c[1] + u * s + v * co) + tuple(z) for u, v, *z in L]; e = 5 * o_
        for sd in (-1, 1): f.form(K((-3, sd * 3), (4, sd * (11 + e)), (-3 - e, sd * (17 + e), 1), (-6, sd * 8)), HEDGE, 2, .10)
        z = K((13 - e * .6, 0))[0]
        if o_ > .45:                                               # open: five big petals behind, turned to us
            an, d = np.arctan2(Y - z[1], X - z[0]), np.hypot(X - z[0], Y - z[1])
            for R, w, lo in ((16 + 6 * o_, .3, -.10), (13.5 + 4 * o_, .95, .02)): c5 = np.abs(np.cos(2.5 * (an - a) + w)); f.part(d < R * (.70 + .30 * c5 ** .6), ROSE, np.clip(.34 + lo + .30 * d / R + .16 * c5 - .012 * ((X - z[0]) + (Y - z[1])), 0, 1), .4)
        else: f.form(K((-4, 0), (0, -11 - e), (12, -14 - e * 1.4), (22, -9 - e), (25 - e, 0), (22, 9 + e), (12, 14 + e * 1.4), (0, 11 + e)), ROSE, 9, -.02)
        for r, w, lo in ((1.02, .5, .06), (.72, 2.1, .12), (.42, 3.7, .20)): R = 12.5 * r; m = np.hypot(X - z[0], Y - z[1]) < R * (.90 + .13 * np.cos(3 * np.arctan2(Y - z[1], X - z[0]) + w + a)); f.part(m & f.solid, ROSE, .30 + .62 * (((X - z[0]) * LX + (Y - z[1]) * LY) / R * .5 + .55) + lo - .1, .4)
        m = np.hypot(X - z[0], Y - z[1]) < 2.6 + 3.4 * o_; f.flat(m, ROSE[0])
        if o_ > .5: f.glow(np.where(m, np.clip(1.1 - np.hypot(X - z[0], Y - z[1]) / (2.6 + 3.4 * o_), 0, 1), 0), POLLEN)
        f.form(K((-7, -4.6), (-1, -7), (1, 0), (-1, 7), (-7, 4.6)), HEDGE, 3, .06)
    # ---- roots: it stands on them, a whole row
    dn = p['drop']
    for k in range(9):
        x0 = -72 + 18.4 * k; ph = tau * (p['walk'] + k * .31); up = max(0, math.sin(ph)) * 5 * (p['walk'] != 0); sx = 3.6 * math.cos(ph) * (p['walk'] != 0); sd = -1 if k < 4 else 1; a = at((x0, -14)); ft = at((x0 + sd * 7 + sx, 0)) if st > .06 else (CX + p['x'] + x0 + sd * 7 + sx, GROUND - up); kn = ((a[0] + ft[0]) / 2 + sd * 5, min(a[1], ft[1]) + (abs(ft[1] - a[1])) * .30 - up)
        f.limb([a, kn, (ft[0] - sd * 1, ft[1] - 1.6), (ft[0] + sd * 5, min(GROUND + .4, ft[1] + .4))], (5., 3.8, 2.6, .8), EARTH, .10 - .05 * (k % 2), lambda q, d: .12 * np.sin(q * 30), n=26)
    # ---- the back of the garden: cypress, orange tree, topiary, and the tall hedge
    s = tr; hedge(((28, -56), (27, -82), (31 + s, -112), (38 + 2 * s, -138), (42 + 3 * s, -147, 1), (46 + 2 * s, -136), (53 + s, -112), (57, -82), (56, -56)), 11, -.14)
    for a, b in (((34, -66), (38 + 1.6 * s, -128)), ((44, -62), (43 + 2 * s, -136)), ((51, -68), (47 + 1.6 * s, -122))): f.stroke(P(a, ((a[0] + b[0]) / 2 - 1.6, (a[1] + b[1]) / 2), b), HEDGE[1], .8)
    f.limb(P((74, -56), (75 + .6 * s, -84), (76 + 1.6 * s, -112)), (2.6, 2.4, 1.6), EARTH, 0, n=20)
    for v, r, q in ((-68, 14.5, .4), (-83, 12, .8), (-96, 9.4, 1.2), (-107, 6.6, 1.6), (-116, 3.8, 2.)): z = at((74 + q * s, v)); f.orb(z[0], z[1], r, r * .56, HEDGE, .0); m = f.solid & (((X - z[0]) / r) ** 2 + ((Y - z[1]) / (r * .56)) ** 2 < 1); f.ink(m, HEDGE, np.clip(.38 + LEAF - .030 * (X - z[0]) - .06 * (Y - z[1]), 0, 1))
    f.limb(P((22, -56), (21, -78), (22 + s, -90)), (3., 2.6, 2.4), EARTH, .06, n=20); z = at((21 + 1.4 * s, -100)); m, _, _ = f.orb(z[0], z[1], 14.5, 13.5, HEDGE, 0); f.ink(m, HEDGE, np.clip(ball(z[0], z[1], 14.5, 13.5)[1] + LEAF - .08, 0, 1))
    for u, v in ((-7, -5), (3, -8), (7, 1), (-2, 3), (-8, 6), (4, 8)): f.orb(z[0] + u, z[1] + v + dn * 60 * (v > 0), 2.6, 2.6, GOLD, .14)
    TH = (18, 34, 50, 66, 82)
    hedge(((12, -20, 1), (12, -58, 1), (14, -62, 1), (24, -62, 1), (24, -56, 1), (32, -56, 1), (32, -62, 1), (42, -62, 1), (42, -56, 1), (50, -56, 1), (50, -62, 1), (60, -62, 1), (60, -56, 1), (68, -56, 1), (68, -62, 1), (78, -62, 1), (80, -56, 1), (86, -56, 1), (88, -20, 1)), 5, -.16)
    if p['thorns'] > .1:                                           # everything it has, it sharpens
        for u, v, a in ((86, -40, .2), (80, -60, -.6), (55, -62, -1.4), (37, -62, -1.6), (19, -62, -1.8), (87, -28, .3)): q0 = at((u, v)); L = 13 * p['thorns']; f.form([(q0[0] - math.sin(a) * 3, q0[1] + math.cos(a) * 3, 1), (q0[0] + math.cos(a) * L, q0[1] + math.sin(a) * L, 1), (q0[0] + math.sin(a) * 3, q0[1] - math.cos(a) * 3, 1)], ROSE, 2, .12)
    # ---- the piece of ground it took with it, and what it is manured with
    f.form(P((-80, -20), (-78, -12), (-60, -8), (-44, -11), (-22, -7), (0, -10), (24, -7), (46, -11), (70, -8), (88, -11), (92, -20), (40, -24), (-40, -24)), EARTH, 6, .06, .5, 5)
    for u, v in ((-52, -13), (34, -13)): z = at((u, v)); f.orb(z[0], z[1], 4.4, 4., STONE, .02); f.flat((np.hypot(np.abs(X - z[0] + .4) - 1.7, Y - z[1] - .4) < 1.15), EARTH[0]); f.slab([(z[0] - 2, z[1] + 3), (z[0] + 2, z[1] + 3), (z[0] + 1.6, z[1] + 5.4), (z[0] - 1.6, z[1] + 5.4)], STONE, .5)
    for a, b in (((8, -15), (19, -12)), ((58, -14), (68, -16)), ((-34, -12), (-26, -15))): q0, q1 = at(a), at(b); f.limb([q0, q1], (1.4, 1.4), STONE, .0, n=12); [f.orb(z[0], z[1] + d, 1.7, 1.5, STONE, .05) for z in (q0, q1) for d in (-1, 1)]
    f.limb(P((74, -13), (78, -10), (83, -13), (87, -10 + .8 * math.sin(tau * t))), (1.7, 1.9, 1.8, 1.2), ROSE, .22, lambda q, d: .16 * (np.sin(q * 30) > 0), n=24)
    hedge(((-82, -19), (-80, -24), (-60, -26), (0, -25), (60, -26), (90, -24), (94, -19), (84, -17), (60, -18), (30, -16.4), (0, -18), (-30, -16.4), (-60, -18)), 3, .20)
    for k in range(24): q = at((-79 + 7.4 * k, -17.4 + (k % 3))); f.stroke([(q[0], q[1] - 1), (q[0] - 1 + (k % 3), q[1] + 2.4)], HEDGE[3 + k % 2], .6)
    # ---- the flower beds and the low hedge
    fl = p['flowers']; F_ = min(1.4, fl + .35)
    for k in range(10):
        u = 18 + 7.4 * k; v = -40 - 4 * (k % 2) - 5 * max(0, fl - .5); q0, q1 = at((u, -26)), at((u + .4 * s, v)); f.stroke([q0, q1], HEDGE[3], .8, np.ones((H, W), bool)); tone = (LILAC, ROSE, GOLD)[k % 3]; r = (3.1 + .5 * (k % 2)) * F_ * (1 - dn)
        if r > .8: flower(q1[0], q1[1], r + .6, tone, 5 if k % 3 else 4, k)
    hedge(((13, -18, 1), (13, -31, 1), (89, -31, 1), (91, -18, 1)), 3.4, .02)
    # ---- the fountain, and the lady who once was shown round
    w = p['water']; B = lambda *L: P(*[(53 + u, -20 + v) + tuple(z) for u, v, *z in L])
    f.form(B((-5, 1, 1), (-6, -3), (-3, -5), (-3, -9), (3, -9), (3, -5), (6, -3), (5, 1, 1)), STONE, 3, -.02)
    f.form(B((-19, -15, 1), (-16, -9), (-7, -6), (7, -6), (16, -9), (19, -15, 1)), STONE, 4, .02); f.form(B((-19, -15), (-10, -17.6), (0, -18.2), (10, -17.6), (19, -15), (10, -13), (0, -12.4), (-10, -13)), STONE, 2, .14); f.form(B((-16, -15.2), (0, -17), (16, -15.2), (0, -13.4)), WATER, 1.6, .06 if w > .1 else -.3)
    q = at((53, -35)); f.form(B((-3.6, -15), (-3, -20), (3, -20), (3.6, -15)), STONE, 2, .0)
    f.form(B((-6, -19), (-5, -29), (-3.6, -35), (-4.6, -41), (0, -43), (4.6, -41), (4, -35), (5.6, -29), (7, -19), (0, -18)), STONE, 5, .08); [f.stroke(B((u, -33), (u * 1.5, -20)), STONE[1], .6) for u in (-2.4, .4, 3)]; f.stroke(B((-3.4, -35), (0, -34), (3.8, -35.4)), STONE[1], .7)
    f.limb(B((-3.6, -40), (-10, -41.6), (-17, -40)), (2.2, 1.7, 1.2), STONE, .10, n=16); f.limb(B((-17, -40), (-21, -40.4)), (.9, .7), STONE, .14, n=8); f.limb(B((4, -40), (8.4, -34), (5.6, -29)), (2.1, 1.7, 1.4), STONE, -.06, n=16)
    z = at((53 + .6 * s, -67)); f.stroke([at((53, -62)), z], HEDGE[3], 1.1, np.ones((H, W), bool)); leaf(at((53, -63)), (z[0] + 6, z[1] + 1), 1.8); flower(z[0], z[1] - 1, 5.6 * min(1.25, F_ + .15) * (1 - dn * .7), LILAC, 6, t * 0)
    if w > .1:
        for sd in (-1, 1):
            L = B((sd * 9, -15), (sd * 11, -30 * w), (sd * 15.4, -26 * w), (sd * 17, -15)); f.stroke(L, WATER[2], .9, np.ones((H, W), bool))
            for k in range(3): q = curve(L, (t * 3 + k / 3) % 1); f.flat((np.abs(X - q[0]) < .9) & (np.abs(Y - q[1]) < 1.1), WATER[3])
    # ---- the gate: this is the mouth
    e1, e2 = p['eye1'], p['eye2']; stem(((-40, -84 - j), (-50, -100 - j * .6), (e1[0] + 5, e1[1] + 16), (e1[0], e1[1] + 4)), (4.4, 3.6, 3., 2.8), .0); stem(((-12, -84 - j), (-3, -100 - j * .6), (e2[0] + 7, e2[1] + 16), (e2[0], e2[1] + 4)), (4.4, 3.6, 3., 2.8), -.06)
    if p['vback']: briar()
    IN = ring(P((-50, -20, 1), (-50, -66), (-46, -78 - j), (-26, -88 - j), (-6, -78 - j), (-2, -66), (-2, -20, 1))); f.part(IN, HEDGE, .0 + .12 * noise((X - ax) * .2, (Y - ay) * .12, 6)); z = at((-26, -24)); g = p['glow']; f.glow(np.where(IN, np.clip(min(g * 1.25, 1.12) - np.hypot((X - z[0]) / 21, (Y - z[1]) / (28 + 18 * g)) * .62 + .16 * (noise(X * .16, Y * .16 + t * 8, 9) - .5), 0, 1), 0), POLLEN)
    # the path, that is its tongue
    T = [at(q) if k < 2 else (CX + p['x'] + q[0], min(GROUND - 2.4, GROUND + q[1])) if st < .06 else at(q) for k, q in enumerate(p['path'])]; TW = (12.5, 10.5, 8., 6.6, 4.2); m, q, d = f.limb([(x, y) for x, y in T], TW, BRICK, .10, n=90); L_ = sum(math.hypot(b[0] - a[0], b[1] - a[1]) for a, b in zip(T, T[1:])); row = np.floor(q * L_ / 4.6); f.flat(m & ((q * L_ / 4.6) % 1 < .20), BRICK[0]); c0, c1 = curve(T, np.clip(q, 0, 1).ravel()[:1])[0], None
    cc = curve(T, np.linspace(0, 1, 90)); idx = np.clip((q * 89).astype(int), 0, 89); nx = np.gradient(cc[:, 1]), -np.gradient(cc[:, 0]); nl = np.hypot(*nx) + 1e-6; off = (X - cc[idx, 0]) * (nx[0] / nl)[idx] + (Y - cc[idx, 1]) * (nx[1] / nl)[idx]; f.flat(m & (np.abs((off + 3.4 * (row % 2)) % 6.8) < .9) & (d < .92), BRICK[0]); f.ink(m & (noise(row * 3.1, np.floor((off + 3.4 * (row % 2)) / 6.8) * 2.7, 4) > .66) & ((q * L_ / 4.6) % 1 >= .20) & (np.abs((off + 3.4 * (row % 2)) % 6.8) >= .9), BRICK, .92, .3)
    def pillar(u, lo):
        f.slab(P((u - 7, -20), (u - 6.4, -64), (u + 6.4, -64), (u + 7, -20)), STONE, .62 + lo, .34, .1); m = poly(P((u - 7, -20), (u - 6.4, -64), (u + 6.4, -64), (u + 7, -20))); f.ink(m & (noise((X - ax) * .22, (Y - ay) * .22, 7) > .66), STONE, .42 + lo)
        for k, v in enumerate((-29, -38, -47, -56)): f.stroke(P((u - 6.6, v), (u + 6.6, v)), STONE[1], .6, m); f.stroke(P((u + (2 if k % 2 else -2), v), (u + (2 if k % 2 else -2), v - 9)), STONE[1], .6, m)
        f.form(P((u - 9, -20, 1), (u - 9, -25, 1), (u + 9, -25, 1), (u + 9, -20, 1)), STONE, 2, .04 + lo); f.form(P((u - 9.4, -62, 1), (u - 9.4, -67, 1), (u + 9.4, -67, 1), (u + 9.4, -62, 1)), STONE, 2, .10 + lo)
        for k in range(5): q = at((u - 6 + 9 * ((k * .618) % 1) + 2, -27 - 7 * k)); leaf(q, (q[0] - 5 + 9 * (k % 2), q[1] - 4), 2.2, lo)          # ivy
    pillar(-55, .0); pillar(3, -.10)
    # the two leaves of the gate, with their spears: teeth below
    ga = p['gate'] * 1.36; dy = p['drop']
    for hx_, sd in ((-48, 1), (-4, -1)):
        wl = 22 * math.cos(ga); fw = 13 * math.sin(ga); fall = dy * (1 if sd > 0 else .3); G_ = lambda u, v: at((hx_ + sd * wl * u + fall * 10 * (-v / 40), -21 + v * (1 - fall * .55) + fw * u * (.35 if v > -10 else .16)))
        f.stroke([G_(0, -5), G_(1, -5)], IRON[1], 1.5, np.ones((H, W), bool)); f.stroke([G_(0, -22), G_(.5, -25), G_(1, -27)], IRON[1], 1.5, np.ones((H, W), bool)); f.stroke([G_(0, -22.6), G_(.5, -25.6), G_(1, -27.6)], IRON[3], .5)
        for k in range(4):
            u = (k + .45) / 4; top = -29 - 5 * math.sin(u * 1.5); a, b = G_(u, 0), G_(u, top); any_ = np.ones((H, W), bool); f.stroke([(a[0] + .5, a[1]), (b[0] + .5, b[1])], IRON[0], 1.5, any_); f.stroke([a, b], IRON[2], .8, any_); f.stroke([(a[0] - .5, a[1]), (b[0] - .5, b[1])], IRON[3], .45, any_)
            f.form([(b[0] - 2.7, b[1] + .6), (b[0], b[1] - 9, 1), (b[0] + 2.7, b[1] + .6), (b[0], b[1] + 2.6)], GOLD, 1.6, .16)
        q = G_(.62, -14); f.stroke([(q[0] + 4 * math.cos(z_), q[1] + 4.6 * math.sin(z_)) for z_ in np.linspace(0, 6.3, 12)], IRON[2], .7)
    # ---- the arch: clipped yew, that lifts like an upper lip, with spikes: teeth above
    A = lambda *L: P(*[(u, v - j) + tuple(z) for u, v, *z in L])
    for k in range(6): u = -43.6 + 7.1 * k; v = -81 + abs(k - 2.5) ** 1.7 * 2.1; a = A((u, v)); f.form([(a[0][0] - 2.9, a[0][1] - 3), (a[0][0] + 2.9, a[0][1] - 3), (a[0][0] + .2, a[0][1] + 10 + 2 * (k % 2) + 3 * p['jaw'], 1)], GOLD, 1.6, .10); f.limb([a[0], (a[0][0], a[0][1] - 5)], (1.2, 1.2), IRON, .1, n=8)
    ar = f.form(A((-67, -64), (-70, -78), (-62, -94), (-46, -104), (-26, -107), (-6, -104), (10, -94), (18, -78), (15, -64), (4, -64), (-3, -70), (-10, -80), (-26, -86), (-42, -80), (-49, -70), (-56, -64)), HEDGE, 9, .04, add=LEAF)
    if p['thorns'] > .1:
        for u, v, a in ((-69, -76, 3.3), (-62, -94, 3.9), (-40, -106, 4.4), (-24, -108, 4.75), (0, -103, 5.2), (13, -90, 5.7)): q0 = A((u, v))[0]; L = 14 * p['thorns']; f.form([(q0[0] - math.sin(a) * 3.2, q0[1] + math.cos(a) * 3.2, 1), (q0[0] + math.cos(a) * L, q0[1] + math.sin(a) * L, 1), (q0[0] + math.sin(a) * 3.2, q0[1] - math.cos(a) * 3.2, 1)], ROSE, 2, .12)
    for k, (u, v, r) in enumerate(((-62, -74, 4.2), (-57, -88, 5.), (-46, -98, 4.4), (-33, -94, 3.6), (-24, -101, 5.), (-12, -94, 4.), (-2, -98, 4.8), (9, -86, 4.6), (12, -73, 4.), (-52, -79, 3.4), (0, -85, 3.6), (-38, -103, 3.4), (-14, -103, 3.4))):   # climbing roses
        z = A((u, v))[0]; r = r * (min(1.5, .62 + .8 * fl) if k < 9 else max(0, 1.6 * (fl - .5))) * (1 - dn)
        if r > .9: flower(z[0], z[1], r, ROSE, 5, k * 1.3)
    # ---- the sign nobody read
    q0, q1 = at((22, -17)), at((23, -34)); f.limb([q0, q1], (1.5, 1.5), EARTH, .2, n=10); z = at((23, -39)); f.orb(z[0], z[1], 7.4, 7.2, ROSE, .02); f.flat(np.hypot(X - z[0], Y - z[1]) < 5.2, STONE[4]); f.form([(z[0] - 1.6, z[1] - 4), (z[0] + 1, z[1] - 4), (z[0] + 1, z[1]), (z[0] - 1.6, z[1] + 3), (z[0] - 4.4, z[1] + 2.6), (z[0] - 4, z[1] + .6), (z[0] - 1.8, z[1])], IRON, 1, -.1, line=IRON[0]); f.stroke([(z[0] - 4, z[1] - 4), (z[0] + 4, z[1] + 4)], ROSE[2], 1.1)
    if not p['vback']: briar()
    # ---- the two flowers that look
    for n, (e, op) in enumerate(((e2, p['o2']), (e1, p['o1']))):
        c = at(e[:2]); a = e[2]; an, d = np.arctan2(Y - c[1], X - c[0]), np.hypot(X - c[0], Y - c[1]); hang = p['wither'] > .6; q = max(0., min(1.15, op)); lo = -.04 if n == 0 else .02; R1, R2 = 15.4 * (.62 + .38 * q), 12.4 * (.66 + .34 * q); lit = lambda R: .30 + .55 * ((-(X - c[0]) * .5 - (Y - c[1]) * .7) / R * .6 + .5)
        m1 = d < R1 * (.80 + .22 * np.abs(np.cos(4.5 * (an - a)))); f.part(m1, ROSE, np.clip(lit(R1) - .10 + lo + .10 * np.abs(np.cos(4.5 * (an - a))), 0, 1), .4); m2 = d < R2 * (.78 + .24 * np.abs(np.sin(4.5 * (an - a)))); f.part(m2, ROSE, np.clip(lit(R2) + .12 + lo + .12 * np.abs(np.sin(4.5 * (an - a))), 0, 1), .4)
        if q > .22:
            f.part(d < 8., GOLD, np.clip(.52 + .1 * np.sin(an * 14) - .03 * (Y - c[1]), 0, 1), .3); ry = 6.4 * min(1, q * 1.1); m = ((X - c[0]) / 6.6) ** 2 + ((Y - c[1]) / ry) ** 2 < 1; f.part(m, STONE, np.clip(.86 - .05 * (Y - c[1]) - .03 * (X - c[0]), 0, 1), .2, line=ROSE[0]); lx, ly = p['look']; i = (c[0] + lx, c[1] + ly); di = np.hypot(X - i[0], Y - i[1]); f.flat(m & (di < 4.4), HEDGE[0]); f.glow(np.where(m & (di < 3.9), 1.12 - di / 5.2, 0), POLLEN); f.flat(m & (((X - i[0]) / 1.2) ** 2 + ((Y - i[1]) / 3.) ** 2 < 1), HEDGE[0])
        else: f.stroke([(c[0] - 7, c[1] + 1), (c[0], c[1] + 3), (c[0] + 7, c[1] + 1)], ROSE[0], 1.1); f.stroke([(c[0] - 6, c[1] - 5), (c[0], c[1] - 3), (c[0] + 6, c[1] - 5)], ROSE[1], .7)
        if q > .22: b = p['brow']; sd = 1 if n else -1; leaf((c[0] - sd * 9, c[1] - 6.4 - 3.4 * b), (c[0] + sd * 8, c[1] - 6.4 + 3.6 * b), 2.7, .06)
    # ---- what is in the air
    if p['fly'] is not None:                                       # it came to see the flowers
        x, y, w_ = p['fly']; q = at((x, y)); f.form([(q[0] - .5, q[1] - 1, 1), (q[0] - 7 * w_ - 2, q[1] - 7, 1), (q[0] - 6 * w_ - 2, q[1] - 1), (q[0] - .5, q[1] + 1, 1)], LILAC, 1, .40); f.form([(q[0] + .5, q[1] - 1, 1), (q[0] + 7 * w_ + 2, q[1] - 7, 1), (q[0] + 6 * w_ + 2, q[1] - 1), (q[0] + .5, q[1] + 1, 1)], LILAC, 1, .30)
        for sd in (-1, 1): f.form([(q[0] + sd * .5, q[1], 1), (q[0] + sd * (5 * w_ + 1.6), q[1] + 1), (q[0] + sd * (3.4 * w_ + 1.6), q[1] + 6), (q[0] + sd * .5, q[1] + 3, 1)], LILAC, 1, .14)
        f.limb([(q[0], q[1] - 3), (q[0], q[1] + 4)], (.9, .8), HEDGE, -.2, n=8)
    wt = p['wither']
    if wt > 0:                                                      # autumn comes for it in one breath, from the far end to the mouth
        z = (noise((X - ax) * .1, (Y - ay) * .1, 11) - .5) * .5 + (CX + p['x'] + 95 - X) / 200 + (BAYER - .5) * .12 < wt * 1.7 - .35; c = f.rgb.copy()
        for a, b in ((HEDGE, (EARTH[0], EARTH[1], EARTH[2], GOLD[1], EARTH[3], GOLD[1])), (ROSE, (EARTH[0], EARTH[1], EARTH[2], EARTH[3], BRICK[3])), (LILAC, (EARTH[0], EARTH[1], EARTH[2], EARTH[3])), (WATER, (STONE[0], STONE[1], STONE[1], STONE[2]))):
            for u, v in zip(a, b): f.rgb[z & f.solid & (c == np.array(u, np.uint8)).all(-1)] = v
    for x, y, a, k in p['petals']: u, v = CX + x, min(GROUND - 1, GROUND + y); tone = (ROSE, ROSE, LILAC, GOLD)[k % 4] if wt < .5 else (EARTH, BRICK)[k % 2]; f.part(poly([(u - math.cos(a) * 3.2, v - math.sin(a) * 3.2), (u - math.sin(a) * 1.8, v + math.cos(a) * 1.8), (u + math.cos(a) * 3.2, v + math.sin(a) * 3.2), (u + math.sin(a) * 1.8, v - math.cos(a) * 1.8)]), tone, np.full((H, W), .62), 0)
    if p['motes']: sparks(f, [(CX + x, GROUND + y, k) for x, y, k in p['motes']], POLLEN)
    f.p = p; return f
def fig(d, **kw): return figure(**{**d, **kw})
def idle(i):
    t, b, l, l2, l3 = sway(i); bite = {9: .3, 10: .7, 11: 1., 12: 1., 13: .4, 14: -.1}.get(i, .2 + .07 * b); fly = (30 - 56 * (i / 12) ** 1.1, -112 + 50 * (i / 12) ** 1.6 + 5 * math.sin(i * 1.7), abs(math.sin(i * 1.4))) if 0 < i < 13 else None
    return figure(t=t, sq=1 + .010 * b, lean=1. * l, tree=1.6 * l3, eye1=(-54 + 1.4 * l2, -124 - 1.6 * l, .06 * l2), eye2=(-10 - 1.4 * l, -128 - 1.6 * l3, .06 * l), o1={17: .5, 18: 0., 19: .6}.get(i, 1.), o2={18: .5, 19: 0., 20: .6}.get(i, 1.), look=(-1.6 + (2.2 if i < 8 else 0) * (1 if 2 < i else 0), .6 + (1.6 if 8 <= i < 14 else 0)), vine=((-72, -20), (-84 - .6 * l, -42), (-76 + 1. * l2, -66 - .5 * l), (-88 + 2.4 * l3, -88 - 1.6 * l2)), bud=.25 + .05 * l2, jaw=bite, gate=.22 + (.25 * bite if i in (10, 11, 12) else 0) - (.2 if i == 14 else 0), path=((-26, -21), (-30, -13), (-46, -7), (-62, -5 - .6 * l2), (-72 - .6 * l2, -9 - 1.8 * l3)), glow=.55 + .10 * b, walk=0., fly=fly)
REST = ((-26., -21.), (-30., -13.), (-46., -7.), (-62., -5.), (-72., -9.))
AT = steps(BASE, None, dict(lean=4, sq=.98, jaw=.05, gate=.05, brow=.6, vine=((-72, -20), (-80, -46), (-74, -78), (-82, -108)), bud=.1, eye1=(-58, -121, -.1), eye2=(-14, -125, -.1), look=(-2.2, .4), tree=2.), dict(lean=10, sq=.97, wide=1.01, brow=.9, vback=1, vine=((-72, -20), (-80, -56), (-70, -96), (-50, -136)), bud=0., eye1=(-50, -112, .1), eye2=(-2, -118, .1), look=(-1.4, -1.2), tree=5.), dict(x=3, lean=15, sq=.95, wide=1.02, jaw=.4, brow=1.1, vine=((-72, -20), (-84, -66), (-66, -116), (-26, -152)), eye1=(-50, -110, .16), eye2=(0, -115, .16), tree=8., path=((-26, -21), (-28, -13), (-38, -7), (-50, -5), (-60, -14))),
    dict(x=-12, lean=-9, sq=1.03, wide=.98, jaw=.9, gate=.7, brow=1.2, vback=0, vine=((-72, -20), (-92, -76), (-122, -108), (-156, -98)), bud=.7, eye1=(-64, -124, -.2), eye2=(-20, -129, -.2), look=(-2.6, 1.4), tree=-6., path=((-26, -21), (-34, -12), (-54, -8), (-74, -10), (-88, -18)), petals=((-120, -140, .4, 0), (-90, -132, 1.4, 1))), dict(x=-20, lean=-18, sq=.95, wide=1.03, jaw=1., gate=.8, vine=((-72, -20), (-98, -66), (-134, -64), (-156, -26)), bud=.9, eye1=(-68, -114, -.3), eye2=(-25, -120, -.3), look=(-2.6, 2.2), tree=-10., petals=((-190, -54, .4, 0), (-172, -78, 1.4, 1), (-146, -70, 2.2, 0), (-204, -30, .9, 1), (-128, -50, 2.8, 0))), dict(x=-19, lean=-15, sq=.97, jaw=.7, vine=((-72, -20), (-98, -60), (-134, -58), (-157, -22)), bud=.5, tree=-4., petals=((-198, -30, 1., 0), (-180, -52, 2., 1), (-150, -42, 2.8, 0), (-208, -8, 1.5, 1), (-126, -20, 3.3, 0))),
    dict(x=-13, lean=-7, sq=.99, wide=1., jaw=.4, gate=.4, brow=.7, vine=((-72, -20), (-92, -58), (-108, -78), (-128, -64)), bud=.3, eye1=(-60, -121, -.1), eye2=(-16, -126, -.1), look=(-2, 1.), tree=3., path=REST, petals=((-202, -6, 1.6, 0), (-186, -20, 2.6, 1), (-154, -10, 3.4, 0))), dict(x=-6, lean=-2, jaw=.25, gate=.3, vine=((-72, -20), (-86, -48), (-86, -78), (-104, -86)), bud=.25, eye1=(-56, -123, 0), eye2=(-12, -127, 0), tree=2., petals=((-190, -1, 2.8, 1),)), dict(x=-1, lean=.5, jaw=.2, gate=.22, brow=.3, vine=((-72, -20), (-84, -43), (-78, -68), (-91, -88)), eye1=BASE['eye1'], eye2=BASE['eye2'], look=BASE['look'], tree=-1., petals=()))
def attack(i):                                                      # the finest rose of the house, on the end of a whip
    f = idle(0) if i == 0 else fig(AT[i], t=i / 10, walk=i * .13)
    if i == 4: sweep(f, CX - 60, GROUND - 74, 104, 5.4, 3.35, 18, 1., ROSE)
    if i == 5: sweep(f, CX - 60, GROUND - 74, 104, 4.2, 2.8, 12, .6, ROSE); f.glow(blast(CX - 178, GROUND - 14, 32, 1., 3, .8) * (~f.solid), POLLEN); dust(f, CX - 176, GROUND - 1, 9, 26, 1.2, 2)
    if i == 6: dust(f, CX - 176, GROUND - 2, 9, 32, .8, 2)
    return f
CLOSED = dict(gate=0., jaw=-.1)
HV = steps(BASE, None, dict(CLOSED, sq=.95, wide=1.02, brow=.8, look=(-2.2, 1.), eye1=(-54, -114, 0.), eye2=(-10, -118, 0.), glow=.3, tree=1.), dict(sq=.98, lean=4, tilt=.10, brow=1., jaw=.3, gate=.4, glow=.6, vine=((-72, -20), (-90, -46), (-88, -76), (-104, -96)), eye1=(-52, -120, .1), eye2=(-6, -124, .1), tree=4.), dict(lean=6, tilt=.24, jaw=.9, gate=.9, glow=.9, bud=.6, vine=((-72, -20), (-94, -50), (-96, -84), (-118, -100)), eye1=(-54, -124, .2), eye2=(-6, -128, .2), look=(-2.4, 2.), path=((-26, -21), (-34, -12), (-46, -2), (-54, 12), (-50, 24)), tree=7.), dict(tilt=.30, jaw=1.2, gate=1., glow=1.1, brow=1.3, bud=.9, tree=8., path=((-26, -21), (-36, -12), (-50, -2), (-58, 14), (-66, 26))), dict(tilt=.29, jaw=1.3, tree=7.), dict(x=-12, tilt=.22, jaw=1.4, path=((-26, -21), (-44, -14), (-80, -8), (-120, 0), (-150, -2)), tree=2.), dict(x=-44, y=6, tilt=.16, lean=-4, sq=1.03, path=((-26, -21), (-42, -12), (-70, -4), (-104, 0), (-128, -4)), tree=-6.),
    dict(x=-78, y=10, tilt=.04, lean=-12, sq=1.06, wide=.97, jaw=1.5, gate=1.1, eye1=(-60, -126, -.2), eye2=(-14, -130, -.2), path=((-26, -21), (-34, -10), (-50, -2), (-70, 6), (-86, 2)), tree=-12.), dict(CLOSED, x=-114, y=0, tilt=-.05, lean=-20, sq=.93, wide=1.05, jaw=-.2, brow=1.4, bud=0., glow=.2, eye1=(-64, -112, -.3), eye2=(-20, -117, -.3), look=(-2.4, 2.6), vine=((-72, -20), (-82, -40), (-68, -66), (-84, -80)), path=REST, tree=-14., petals=((-182, -70, .4, 0), (-160, -104, 1.4, 1), (-128, -124, 2.2, 0), (-196, -34, .9, 1), (-92, -130, 2.8, 0), (-60, -112, 1.2, 3), (-176, -120, 2., 2))), dict(x=-112, tilt=0., sq=.96, lean=-14, tree=6., petals=((-194, -50, 1., 0), (-172, -86, 2., 1), (-132, -106, 2.8, 0), (-206, -14, 1.5, 1), (-86, -112, 3.3, 0), (-50, -90, 1.8, 3), (-186, -96, 2.6, 2))), dict(x=-108, jaw=.25, gate=.05, sq=1., lean=-9, glow=.7, tree=-4., petals=((-200, -22, 1.6, 0), (-180, -60, 2.6, 1), (-136, -80, 3.4, 0), (-210, -1, 2., 1), (-82, -86, 3.9, 0), (-44, -60, 2.4, 3), (-192, -66, 3.2, 2))),
    dict(x=-78, jaw=-.1, gate=0., lean=-3, sq=.98, wide=1.01, glow=.5, brow=.8, eye1=(-56, -121, 0), eye2=(-12, -125, 0), look=(-2, 1.), tree=3., petals=((-204, -2, 2.2, 0), (-184, -30, 3.2, 1), (-140, -44, 4., 0), (-78, -50, 4.5, 0))), dict(x=-46, jaw=.1, gate=.1, lean=4, sq=1., wide=1., tree=4., bud=.2, petals=((-186, -2, 3.8, 1), (-144, -8, 4.6, 0))), dict(x=-15, jaw=.2, gate=.2, lean=2, brow=.4, eye1=BASE['eye1'], eye2=BASE['eye2'], look=BASE['look'], vine=((-72, -20), (-84, -42), (-77, -66), (-90, -88)), tree=1., glow=.55, petals=()))
def heavy(i):                                                       # visiting hours: it rears, it rolls out the path, and the gate shuts behind you
    if i == 0: return idle(0)
    f = fig(HV[i], t=i / 15, walk=(i * .21 if i >= 6 and i not in (9, 10, 11) else 0))
    if 6 <= i <= 8: x = CX + HV[i]['x']; dust(f, x + 64, GROUND, 8, 26, .9, i); dust(f, x + 10, GROUND, 5, 18, .8, i + 2)
    if i == 9: f.glow(blast(CX - 164, GROUND - 44, 80, 1., 5, .85) * (~f.solid) * (Y < GROUND), POLLEN); dust(f, CX - 130, GROUND, 14, 66, 1.3, 3)
    if i == 10: dust(f, CX - 130, GROUND, 14, 76, 1., 3)
    if 12 <= i <= 14: dust(f, CX + HV[i]['x'] - 80, GROUND, 5, 18, .7, i)
    return f
CT = steps(BASE, None, dict(o1=.4, o2=.4, sq=.97, jaw=.05, gate=.1, bud=.1, flowers=.3, tree=1.), dict(o1=0., o2=0., sq=.93, wide=1.02, jaw=-.1, gate=0., bud=0., flowers=.15, glow=.5, eye1=(-52, -114, .1), eye2=(-10, -118, -.1), vine=((-72, -20), (-82, -38), (-72, -58), (-82, -76)), tree=-1.), dict(sq=.91, wide=1.03, glow=.9, flowers=.2, o1=.1, o2=.1), dict(sq=1.02, wide=1., o1=.8, o2=.8, brow=.6, bud=.7, flowers=.8, jaw=.5, gate=.5, glow=1.1, thorns=.4, eye1=(-56, -126, 0), eye2=(-10, -130, 0), vine=((-72, -20), (-86, -44), (-78, -72), (-90, -98)), tree=3.), dict(sq=1.06, o1=1.15, o2=1.15, bud=1.3, flowers=1.3, jaw=.9, gate=.8, glow=1.3, thorns=1., brow=.9, eye1=(-60, -130, 0), eye2=(-6, -134, 0), vine=((-72, -20), (-88, -46), (-82, -76), (-94, -104)), tree=-4.), dict(sq=1.07, thorns=1.15, flowers=1.45, bud=1.4, tree=3.), dict(thorns=1.05, tree=-2.), dict(sq=1.05, glow=1.1, jaw=.7, thorns=1., tree=2.), dict(sq=1.02, flowers=1., bud=.9, jaw=.4, gate=.4, glow=.8, thorns=.6, o1=1., o2=1., brow=.5, eye1=(-56, -126, 0), eye2=(-9, -130, 0), vine=((-72, -20), (-85, -43), (-77, -68), (-90, -92)), tree=-1.), dict(sq=1., flowers=.6, bud=.4, jaw=.2, gate=.22, glow=.6, thorns=.2, brow=.3, eye1=BASE['eye1'], eye2=BASE['eye2'], vine=BASE['vine'], tree=.4), None)
def cast(i):                                                        # everything opens at once
    if i in (0, 11): return idle(0)
    M = tuple((-96 + (k * 47 + 13) % 192 + 5 * math.sin(i + k), -24 - ((i - 3) * 15 + k * 29) % 150, 1.4 if k % 3 == 0 else .9) for k in range(26)) if 4 <= i <= 9 else (); K = tuple((-80 + (k * 53) % 170 + 4 * math.sin(i * .9 + k), -140 + ((i - 5) * 17 + k * 23) % 120, i * .7 + k, k) for k in range(7)) if 5 <= i <= 10 else ()
    return fig(CT[i], t=i / 12, motes=M, petals=K)
HT = steps(BASE, dict(x=6, lean=11, sq=.98, jaw=.8, gate=.6, brow=-.6, o1=.3, o2=.3, bud=.6, eye1=(-46, -120, .3), eye2=(0, -122, .3), vine=((-72, -20), (-78, -44), (-62, -68), (-66, -92)), tree=7., petals=((-60, -110, .4, 0), (-40, -130, 1.4, 1), (-76, -84, 2.2, 0))), dict(x=12, lean=20, tilt=.05, jaw=1.1, gate=.9, o1=0., o2=0., eye1=(-40, -114, .5), eye2=(8, -117, .5), vine=((-72, -20), (-76, -46), (-56, -70), (-54, -96)), tree=12., petals=((-76, -124, 1., 0), (-46, -148, 2., 1), (-96, -92, 2.8, 0), (-20, -150, 1., 3))), dict(x=9, lean=9, tilt=.02, jaw=.5, gate=.5, o1=.5, o2=.4, eye1=(-48, -120, .2), eye2=(-2, -124, .2), vine=((-72, -20), (-82, -44), (-70, -68), (-76, -92)), tree=0., petals=((-88, -100, 1.8, 0), (-54, -124, 2.8, 1), (-108, -62, 3.4, 0), (-16, -124, 1.8, 3))), dict(x=5, lean=-5, tilt=0., jaw=0., gate=.1, brow=1., o1=1., o2=.8, eye1=(-58, -122, -.1), eye2=(-14, -127, -.1), vine=((-72, -20), (-86, -42), (-80, -66), (-96, -86)), bud=.2, tree=-6., petals=((-96, -62, 2.6, 0), (-60, -86, 3.6, 1), (-114, -28, 4., 0), (-12, -84, 2.6, 3))), dict(x=2, lean=3, jaw=.2, gate=.2, o2=1., eye1=(-53, -124, 0), eye2=(-9, -128, 0), vine=BASE['vine'], tree=3., petals=((-100, -22, 3.4, 0), (-64, -44, 4.4, 1), (-118, -1, 4.8, 0), (-8, -40, 3.4, 3))), dict(x=1, lean=-1, brow=.5, tree=-1., eye1=BASE['eye1'], eye2=BASE['eye2'], petals=((-104, -1, 4., 0), (-66, -6, 5.2, 1), (-6, -4, 4.2, 3))), None)
def hurt(i): return idle(0) if i == 6 else fig(HT[i], t=i / 12)
DT = steps(BASE, dict(HT[0]), dict(HT[1]), dict(HT[2], wither=.12, brow=-.8), dict(x=6, lean=-3, tilt=0., jaw=.3, gate=.4, o1=.9, o2=.9, brow=-1., wither=.34, water=.6, eye1=(-54, -122, -.1), eye2=(-10, -126, .1), look=(1.6, .4), vine=((-72, -20), (-84, -42), (-78, -64), (-92, -78)), flowers=.4, glow=.5, tree=-3.), dict(lean=-1, sq=.98, wither=.54, water=.2, o1=.6, o2=.7, look=(.4, 1.6), eye1=(-60, -114, -.3), eye2=(-4, -120, .3), vine=((-72, -20), (-86, -40), (-90, -56), (-104, -54)), flowers=.35, tree=-1., glow=.4), dict(sq=.95, wither=.74, water=0., drop=.15, o1=.35, o2=.45, eye1=(-70, -98, -.7), eye2=(8, -106, .7), vine=((-72, -20), (-88, -36), (-100, -40), (-112, -28)), jaw=.1, glow=.3), dict(sq=.92, wither=.92, drop=.4, o1=.2, o2=.3, eye1=(-78, -82, -1.1), eye2=(18, -88, 1.1), vine=((-72, -20), (-88, -30), (-102, -24), (-116, -14)), glow=.2, tree=3.), dict(sq=.89, wither=1.05, drop=.75, o1=0., o2=.2, eye1=(-82, -72, -1.4), eye2=(23, -78, 1.4), vine=((-72, -20), (-88, -26), (-104, -14), (-118, -12)), jaw=0., glow=.1, bud=0.), dict(sq=.86, drop=.95, o2=0., eye1=(-83, -68, -1.5), eye2=(24, -74, 1.5), glow=0., jaw=-.1), dict(sq=.85, drop=1.), dict(sq=.85))
def death(i):                                                       # it was only that nobody watered it
    K = tuple((-88 + (k * 53) % 182 + 5 * math.sin(i * .8 + k), min(-1, -150 + (i - 3) * 21 + (k * 37) % 70), i * .6 + k, k) for k in range(13)) if i >= 3 else DT[i]['petals']
    f = fig(DT[min(i, len(DT) - 1)], t=i / 12, petals=K); f.gone = {11: .10, 12: .27, 13: .47, 14: .68, 15: .90, 16: 9}.get(i, 0); return f
CLIPS = dict(idle=(idle, 24), attack=(attack, 10), heavy=(heavy, 15), cast=(cast, 12), hurt=(hurt, 7), death=(death, 17)); STRIKES = dict(attack=[5], heavy=[9]); VOICE, HEAVY_VOICE, LIGHT, BITS = 'oak', 'oak_heavy', POLLEN, HEDGE
