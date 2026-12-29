"""El Abuelo de la Montaña: he sat down to rest and the mountain grew on him. There is a hut on his back, a flag on the summit, and somebody hanging from a rope who has just noticed that the rock is warm."""
import kit; CANVAS = (412, 236, 236, 212); kit.canvas(*CANVAS)
from kit import *
FUR = ramp('2c2030', '65535c', 'a3907f', 'd6c4a0', 'f8efd4'); ROCK = ramp('14121e', '322f42', '59566e', '8a889e', 'c0bfca'); SNOW = ramp('54709e', 'a2c2de', 'e0f0fa', 'ffffff'); RED = ramp('30081a', '6e1a26', 'ae3a34', 'dc6c4e', 'ffb48a'); PINE = ramp('08201e', '144438', '2c7048', '6cac5c'); PLANK = ramp('28120f', '68331d', 'a86a38', 'e0b070'); COAL = ramp('08060e', '1c1624')
PALETTE = FUR + ROCK + SNOW + RED + PINE + PLANK + COAL
#  rear: how far he has got up on his hind legs (the whole of him, mountain and all, turning on his hips); head: moved and turned; A, B: far and near arm: elbow, wrist and turn of the fist, on the floor's own measure; fa, fb: far and near foot
#  eyes, brow, jaw; gaze; wind: where the hair is thrown; flare: how much it stands on end; guy: the one on the rope (his swing, how high he is), None: gone; lamp: the hut; flag: the wind in it; snow: how much is left on him; smk: the chimney; bank: the drift in front of him; rocks, bits: what falls and what flies
BASE = dict(x=0., y=0., lean=0., sq=1., rear=0., head=(0., 0., 0.), A=((-80., -46.), (-83., -13.), 0.), B=((-4., -44.), (-22., -12.), 0.), sa=(-38., -84.), sb=(-4., -84.), fa=(26., 0.), fb=(56., 0.), eyes=.42, brow=0., jaw=0., gaze=(-1., .3), wind=0., flare=0., guy=(0., 0.), lamp=.9, flag=0., snow=1., smk=0., bank=0., rocks=(), bits=(), t=0., puffs=(), flakes=(), warm=0.)
def figure(**kw):
    p = dict(BASE); p.update(kw); f = Fig(); r = p['rear']; cr, sr = math.cos(r), math.sin(r); HX, HY = 46., -30.; wd, fl = p['wind'], p['flare']; allp = np.ones((H, W), bool)
    def at(q):
        x, y = q[0] - HX, q[1] - HY; x, y = HX + x * cr - y * sr, HY + x * sr + y * cr; h = max(0., -y / 110.); return (CX + p['x'] + x * (1 + (1 - p['sq']) * .45) + p['lean'] * h ** 1.4, min(GROUND + .5, GROUND - p['y'] + y * p['sq'])) + tuple(q[2:])
    P = lambda *L: [at(q) for q in L]; G = lambda q: (CX + p['x'] + q[0], min(GROUND + .5, GROUND + q[1])) + tuple(q[2:]); gust = lambda k: wd + 1.2 * math.sin(tau * p['t'] + k * .8)
    o0 = at((30, -60)); XX, YY = X - o0[0], Y - o0[1]; hair = noise(XX * .62 + 60 + YY * .06, YY * .10 + 30, 14) - .5; tufts = noise(XX * .34 + 90, YY * .03 + 9, 15)
    def lock(a, L, w, lo=0., side=0., k=0, line=FUR[1]):            # one loose tuft: it hangs, it lags, and it ends in a point
        dx = gust(k) * L * .055 + side * L * (.16 + .8 * fl); dy = L * (1 - .45 * fl); f.limb([a, (a[0] + dx * .30, min(GROUND + .5, a[1] + dy * .5)), (a[0] + dx, min(GROUND + .5, a[1] + dy))], (w * .7, w * .92, .4), FUR, lo, lambda q, d: .24 * hair - .22 * q + .12 * (1 - q) * (d < .4), n=22, line=line)
    def pelt(roots, L, n, lo, seed=0, side=0., line=FUR[0], dark=.26): # a whole row of them: one skirt of hair with its points, over the row below
        t_ = np.linspace(0, 1, 2 * n + 1); C = curve([at(q) for q in roots], t_); top = [(q[0], q[1] - (5 if seed == 5 else 17)) for q in C]; low = []; gx = []
        for j in range(2 * n, -1, -1):
            x, y = C[j]; e = side * (t_[j] - .42) * L * (.5 + 1.6 * fl) + gust(j * .5 + seed) * L * .06; h_ = L * (1 - .4 * fl) * ((.90 + .30 * ((j * 5 + seed * 3) % 7) / 6) if j % 2 else .52); low.append((x + e * (1. if j % 2 else .5), min(GROUND + .5, y + h_)) + ((1,) if j % 2 else ()))
        m = ring([tuple(q) + (1,) for q in top] + low, 5); order = np.argsort(C[:, 0]); y0 = np.interp(X[0], C[order, 0], C[order, 1])[None, :]; v = np.clip((Y - y0) / L, -.2, 1.2); fr = np.interp(X - gust(seed) * v * L * .05, C[::2, 0] if C[0, 0] < C[-1, 0] else C[::-2, 0], np.arange(n + 1)) % 1
        u = np.clip((X - C[:, 0].min()) / max(8, np.ptp(C[:, 0])), 0, 1); f.part(m, FUR, .72 + lo - .40 * np.clip(v, 0, 1) + .15 * np.cos(tau * (fr - .32)) * (.35 + .65 * np.clip(v, 0, 1)) + .34 * hair - dark * u ** 2, .45, line=line); return m
    def fist(w, a, lo):                                             # leather, knuckles, and four nails that he has never cut
        c, s = math.cos(a), math.sin(a); Z = lambda *L: [(w[0] + u * c - v * s, min(GROUND + .8, w[1] + u * s + v * c)) + tuple(z) for u, v, *z in L]
        f.form(Z((9, -4), (15, -1), (17, 5), (12, 9), (7, 6)), RED, 4, lo - .10); m = f.form(Z((-15, -8), (-4, -12), (9, -10), (14, -2), (12, 8), (5, 12.6), (-9, 12.6), (-17, 8), (-18.6, 0)), RED, 8, lo, .14, 3)
        for j in range(4): z = Z((-14 + 6.6 * j, 6.4 + .5 * (j % 2)))[0]; f.orb(z[0], z[1], 4.5, 5.2, RED, lo + .06 - .03 * j); q = Z((-14.6 + 6.6 * j, 10.2))[0]; f.orb(q[0], min(GROUND - 1, q[1]), 2.1, 1.8, COAL + FUR[1:3], .30, line=RED[0])
        f.stroke(Z((-13, -3), (-2, -5.4), (9, -3)), RED[1], .8, m)
    def arm(S, E, W, a, lo, n):
        s, e, w0 = at(S), G(E), G(W); d0 = math.hypot(w0[0] - e[0], w0[1] - e[1]) or 1; w = (w0[0] - (w0[0] - e[0]) / d0 * 8, w0[1] - (w0[1] - e[1]) / d0 * 8); pts = [s, ((s[0] + e[0]) / 2 - .06 * (e[1] - s[1]), (s[1] + e[1]) / 2 + .02 * (e[0] - s[0])), e, ((e[0] + w[0]) / 2, (e[1] + w[1]) / 2), w]
        f.limb(pts, (17., 16., 14.6, 14.4, 11.6), FUR, lo + .06, lambda q, d: .10 - .36 * ((q * 3.6 + 1.1 * tufts) % 1) ** 1.6 + .34 * hair, n=54); fist(w0, a, lo - .02)
        for k in range(n):
            q = .24 + .68 * k / (n - 1); z = curve(pts, q); z2 = curve(pts, min(1, q + .04)); d = (z2[0] - z[0], z2[1] - z[1]); L = math.hypot(*d) or 1; nx, ny = -d[1] / L, d[0] / L; o = (11, -11, 2)[k % 3]; g = 13 + 3 * ((k * 5) % 3); up = d[1] < -.3 * L
            lock((z[0] + nx * o, min(GROUND - 6, z[1] + ny * o - (0 if up else 5))), g if not up else g * .8, 4.6, lo + .02 - .05 * (k % 2), (1 if nx * o > 0 else -1) * .5, k)
    def foot(q, lo):
        x, y = G(q)[:2]; f.form([(x - 20, y + .5, 1), (x - 21, y - 5), (x - 14, y - 10), (x + 2, y - 14), (x + 10, y - 10), (x + 14, y - 4), (x + 11, y + .5)], RED, 6, lo, .12, 5)
        for j in range(4): f.orb(x - 18.4 + 5.6 * j, y - 3.4 - .4 * j, 3.7, 3.9, RED, lo + .08); f.orb(x - 19.6 + 5.6 * j, y - 2, 1.7, 1.6, COAL + FUR[1:3], .30, line=RED[0])
    def tree(q, h, lo=0., lean=0.):
        z = at(q); w = h * .34; b = lean + gust(q[0] * .1) * .16; f.limb([(z[0], z[1] + 2), (z[0], z[1] - 3)], (1.2, 1.2), PLANK, -.1, n=8)
        for j in range(3): k = 1 - .27 * j; y0 = z[1] - 1.5 - h * .26 * j; o = b * j * .8; f.form([(z[0] - w * k + o, y0, 1), (z[0] + o + b, y0 - h * .46 * (1 - .1 * j), 1), (z[0] + w * k + o, y0, 1), (z[0] + o, y0 + 1.4)], PINE, 3, .06 + lo + .04 * j); f.stroke([(z[0] - w * k * .75 + o, y0 - 1.6), (z[0] + o + b * .7 - .4, y0 - h * .36)], SNOW[2 if lo > -.05 else 1], .75) if p['snow'] > .4 else None
    def facet(L, v, k=0): m = f.slab(P(*L), ROCK, v, .16, .12); f.ink(m, ROCK, np.where(m, v + .30 * (noise(X * .16 + k, Y * .16, 12) - .5) + .10 * (np.sin((X * .5 + Y * .9) * .55 + k) > .72), 0), .4); return m
    # ---- what is behind: far arm, far foot
    def leg(h, q, lo): a, b = at(h), G((q[0] - 2, q[1] - 7)); f.limb([a, ((a[0] + b[0]) / 2 - 3, (a[1] + b[1]) / 2), b], (17, 15, 11), FUR, lo, lambda q, d: .06 - .30 * ((q * 2.4 + 1.1 * tufts) % 1) ** 1.6 + .34 * hair, n=30)
    leg((30, -34), p['fa'], -.24); foot(p['fa'], -.22); arm(p['sa'], *p['A'], -.12, 8)
    # ---- the back of him, and the mountain that has settled on it
    f.form(P((-34, -88), (-20, -102), (10, -108), (44, -100), (68, -82), (80, -52), (79, -24), (70, -8), (40, -8), (8, -14), (-16, -24), (-32, -48)), FUR, 16, -.08, .1)
    tree((-27, -100), 15, -.1); tree((61, -88), 14, -.1); tree((72, -72), 11, -.12)
    facet(((24, -90), (34, -108), (40, -112), (50, -121), (52, -104), (48, -88)), .60, 3); facet(((50, -121), (60, -108), (66, -94), (76, -74), (48, -84), (52, -104)), .26, 7)
    facet(((-34, -90), (-26, -104), (-17, -113), (-12, -102), (-8, -88)), .66, 1); facet(((-17, -113), (-8, -106), (6, -92), (-8, -88), (-12, -102)), .34, 5)
    facet(((-22, -92), (-10, -112), (-4, -117), (6, -133), (13, -139), (13, -122), (8, -108), (16, -88)), .74, 2); facet(((13, -139), (22, -128), (27, -114), (35, -106), (46, -88), (16, -88), (8, -108), (13, -122)), .32, 9)
    for L in (((13, -139), (13, -122), (8, -108), (16, -90)), ((50, -121), (52, -104), (48, -88)), ((-17, -113), (-12, -102), (-8, -90))): f.stroke(P(*L), ROCK[4], .6)
    for L in (((-6, -108), (0, -102), (-2, -94)), ((22, -112), (28, -104), (26, -96)), ((56, -102), (60, -94))): f.stroke(P(*L), ROCK[0], .7)
    sn = p['snow']                                                  # the everlasting snows, or that is what the maps say
    if sn > .05:
        k = sn; cap = lambda L, v: f.form(P(*[(q[0], q[1]) + tuple(q[2:]) for q in L]), SNOW, 4, v, .1, line=ROCK[1])
        cap(((13, -140.6, 1), (5, -133), (-3, -120 + 4 * (1 - k)), (-7, -111 - 8 * (1 - k), 1), (0, -114 - 6 * (1 - k), 1), (3, -107 - 10 * (1 - k), 1), (8, -115 - 5 * (1 - k), 1), (12, -109 - 10 * (1 - k), 1), (16, -117, 1), (21, -112 - 8 * (1 - k), 1), (24, -119, 1), (29, -112 - 6 * (1 - k), 1), (23, -127)), .20)
        cap(((50, -122.4, 1), (42, -113), (37, -106 - 5 * (1 - k), 1), (43, -107 - 4 * (1 - k), 1), (47, -101 - 8 * (1 - k), 1), (52, -108 - 3 * (1 - k), 1), (57, -101 - 6 * (1 - k), 1), (63, -101 - 4 * (1 - k), 1), (59, -111)), .10); cap(((-17, -114.4, 1), (-24, -107), (-28, -98 - 5 * (1 - k), 1), (-21, -102, 1), (-17, -96 - 7 * (1 - k), 1), (-12, -103, 1), (-7, -103)), .20)
    z = at((13, -139)); w_ = p['flag']; f.stroke([(z[0], z[1] + 2), (z[0] + sr * 10, z[1] - 11)], PLANK[2], .8, allp); f.form([(z[0] + sr * 10, z[1] - 11, 1), (z[0] + 7 + sr * 8, z[1] - 10.6 + w_), (z[0] + 14 + sr * 8, z[1] - 8 - w_, 1), (z[0] + 7 + sr * 8, z[1] - 4.6 + w_), (z[0] + sr * 5, z[1] - 4, 1)], RED, 2, .30)                                              # somebody got there first
    # the hut: it lets rooms
    HUT = lambda *L: P(*[(40 + 1.15 * u, -91 + 1.15 * v) + tuple(z) for u, v, *z in L]); f.slab(HUT((-8, 0), (-8, -9), (8, -9), (8, 0)), PLANK, .62, .3); [f.stroke(HUT((-8, v), (8, v)), PLANK[0], .4) for v in (-3, -6)]; f.slab(HUT((4.4, -13), (4.4, -20), (7.4, -20), (7.4, -12)), ROCK, .5); f.form(HUT((-11, -7.6, 1), (0, -17.4, 1), (11, -7.6, 1), (0, -13.4)), PLANK, 2, -.1); f.form(HUT((-11.4, -8.6), (0, -19, 1), (11.4, -8.6), (0, -15.4)), SNOW, 2, .16) if sn > .2 else None
    z = HUT((-3.4, -4.4))[0]; m = (np.abs(X - z[0]) < 2.6) & (np.abs(Y - z[1]) < 2.4); f.flat(m, COAL[0]); f.glow(np.where(m & ~((np.abs(X - z[0]) < .5)), p['lamp'], 0), FIRE); f.slab(HUT((1.6, 0), (1.6, -6.4), (5.4, -6.4), (5.4, 0)), PLANK, .2)
    for q, h, lo in (((-13, -92), 15, .06), ((-3, -90), 11, .04), ((22, -90), 12, .0), ((54, -84), 15, -.02), ((64, -76), 12, -.04)): tree(q, h, lo)
    # ---- the hair: three rows of it, each over the one below
    leg((56, -34), p['fb'], -.12)
    pelt(((-16, -28), (14, -27), (48, -28), (79, -30)), 26, 11, -.14, 1, 1.); foot(p['fb'], .02); [lock(at((x, -21)), 13, 5, -.02 - .05 * k, .2, k) for k, x in enumerate((44, 52, 60, 68))]; pelt(((-20, -48), (14, -52), (50, -52), (81, -46)), 27, 12, -.04, 3, 1.); pelt(((-26, -74), (0, -80), (34, -78), (60, -72), (79, -60)), 27, 12, .06, 5, 1.)
    if sn > .1: f.form(P((14, -93), (24, -92), (36, -91), (50, -87), (62, -80), (73, -69, 1), (68, -65 - 3 * sn), (64, -70), (58, -68 - 4 * (1 - sn), 1), (52, -77), (45, -74 - 5 * (1 - sn), 1), (39, -82), (32, -78 - 5 * (1 - sn), 1), (26, -85), (18, -81 - 5 * (1 - sn), 1)), SNOW, 5, .10, .1, 4, line=FUR[1])
    # ---- the visitor
    if p['guy']:
        s, h = p['guy']; a = at((27, -96)); L = 38 - h; b = (a[0] + math.sin(s) * L, min(GROUND - 9, a[1] + math.cos(s) * L)); f.stroke([a, ((a[0] + b[0]) / 2 - math.sin(s) * 2, (a[1] + b[1]) / 2 + 1), b], PLANK[1], .7, allp); c, q = math.cos(s), -math.sin(s); D = lambda *M: [(b[0] + 1.2 * (u * c - v * q), b[1] + 1.2 * (u * q + v * c)) + tuple(z) for u, v, *z in M]; kick = 1.6 * math.sin(tau * p['t'] * 3 + s * 6)
        f.limb(D((-.6, 6), (-2.4, 9), (-2 - kick, 12.4)), (1.5, 1.3, 1.2), COAL + ROCK[2:4], .1, n=12); f.limb(D((1, 6), (2.6, 9), (1.6 + kick, 12.4)), (1.5, 1.3, 1.2), COAL + ROCK[2:4], .1, n=12); f.form(D((-2.8, .6), (2.8, .6), (3.2, 6.6), (0, 7.8), (-3.2, 6.6)), RED, 2, .26); f.form(D((2, 1), (5, 1.4), (5.4, 6), (2.6, 6.4)), PINE, 2, .2); f.limb(D((-2, 1.6), (-3.4, -1.4), (-.4, -4.4)), (1.2, 1.1, 1.), RED, .3, n=12); z = D((-.4, -1.6))[0]; f.orb(z[0], z[1], 2.6, 2.6, RED[2:] + [FUR[4]], .2); f.form(D((-3, -2.4), (-2, -5), (1.6, -5), (2.4, -2.2)), PINE, 2, .2); f.flat(np.hypot(X - D((-.4, -5.6))[0][0], Y - D((-.4, -5.6))[0][1]) < 1.2, SNOW[3]); z = D((-1.4, -1.4))[0]; f.flat((np.abs(X - z[0]) < .6) & (np.abs(Y - z[1]) < .7), COAL[0])
    # ---- near arm
    arm(p['sb'], *p['B'], .04, 10)
    if sn > .1: z = at(p['sb']); f.form([(z[0] - 15, z[1] - 7, 1), (z[0] - 8, z[1] - 16), (z[0] + 3, z[1] - 18.6), (z[0] + 13, z[1] - 13), (z[0] + 17, z[1] - 3, 1), (z[0] + 11, z[1] - 7), (z[0] + 7, z[1] - 1 - 5 * (1 - sn), 1), (z[0] + 2, z[1] - 9), (z[0] - 4, z[1] - 3 - 5 * (1 - sn), 1), (z[0] - 9, z[1] - 9)], SNOW, 5, .14, .1, 6, line=FUR[1])
    # ---- the head: older than the pass
    hx, hy, hr = p['head']; o = at((-46, -70)); o = (o[0] + hx, min(GROUND - 23, o[1] + hy)); ca, sa_ = math.cos(hr), math.sin(hr); K = lambda *L: [(o[0] + u * ca - v * sa_, min(GROUND + .5, o[1] + u * sa_ + v * ca)) + tuple(z) for u, v, *z in L]; j = p['jaw'] * 13; b = p['brow']; ey = p['eyes']
    for k, (u, v, L, sd) in enumerate(((22, -10, 24, .9), (25, -2, 25, .8), (24, 6, 24, .5), (17, 12, 24, .3), (9, 15 + j * .5, 20, .1), (-16, 12 + j * .4, 19, -.3), (-9, 15 + j * .7, 21, -.2), (0, 16 + j * .8, 22, 0.), (-23, -6, 20, -.9), (-24, 2, 19, -.7))): z = K((u, v))[0]; lock(z, L * .82, 5.4, -.02 - .05 * (k % 2), sd, k + 3)
    f.form(K((-23, -6), (-20, -18), (-8, -26), (7, -26), (20, -19), (25, -6), (23, 8), (12, 16), (-10, 17), (-22, 8)), FUR, 12, .02, add=.34 * hair)
    for s, u in ((1, 25),): f.form(K((u - 5, -9), (u + 2, -14), (u + 7, -8), (u + 4, 1), (u - 3, 2)), RED, 3, .02); f.form(K((u - 2, -8), (u + 2, -10), (u + 3.6, -6), (u + 1, -1)), RED, 2, -.22)
    if j > .8:
        f.form(K((-20, 6), (-21, 12 + j * .9), (-13, 21 + j), (0, 23.4 + j), (12, 19.6 + j), (17, 9 + j * .5), (13, 4)), RED, 6, -.02, .1); f.flat(ring(K((-17.4, 5), (-17, 11 + j * .8), (-10, 17 + j * .9), (0, 18.6 + j * .9), (9, 15.6 + j * .9), (13, 7 + j * .4), (10, 3))), COAL[0])
        if j > 5: f.form(K((-9, 15 + j * .75), (-4, 9 + j * .55), (4, 9.4 + j * .55), (8, 14.6 + j * .75), (0, 17.6 + j * .85)), RED, 3, .22)
        for u, h, w in ((-13.6, 8.4, 2.7), (8.4, 7., 2.7)): f.form(K((u - w, 13.4 + j * .85, 1), (u - w * .8, 13 + j * .85 - h * .7), (u, 13 + j * .85 - h), (u + w * .9, 13 + j * .85 - h * .6), (u + w, 13.6 + j * .85, 1)), FUR, 2, .22, line=COAL[0])
    m = f.form(K((-20, -5), (-14, -14), (-3, -12, 1), (8, -14.6), (16, -7), (17, 3), (13, 9), (2, 11 + min(2, j * .2)), (-12, 10.6 + min(2, j * .2)), (-21, 6)), RED, 9, .06, .10, 7)
    f.form(K((-19, 4), (-10, .4), (2, .4), (11, 3.4), (14, 9.4), (6, 12.4 + (5.6 if j <= .8 else 0)), (-10, 12.6 + (5.8 if j <= .8 else 0)), (-20, 10)), RED, 6, .13, .08, 2)
    if j <= .8:                                                     # shut, he has the lower jaw of a drawbridge
        f.stroke(K((-20, 9), (-12, 11.8), (-3, 12.4), (7, 11.6), (14.4, 8)), COAL[0], 1.1); f.stroke(K((-16, 15.6), (-4, 17), (7, 15.4)), RED[1], .7)
        for u, h, w in ((-14.6, 7.6, 2.7), (8.6, 6.2, 2.7)): f.form(K((u - w, 12.8, 1), (u - w * .8, 12 - h * .6), (u, 12 - h), (u + w * .9, 12 - h * .5), (u + w, 12.6, 1)), FUR, 2, .22, line=RED[0])
    else: f.teeth(K((-15, 9.6))[0], K((9, 9.6))[0], 6, 3.6, FUR, .84); f.stroke(K((-17, 9), (-4, 10.8), (11, 8.6)), RED[0], .7)
    f.form(K((-11.4, 1), (-9, -5), (-4.4, -7), (0, -5), (2.4, 1), (-1, 4), (-4.6, 2.8), (-8.4, 4)), RED, 3, .20); [f.flat(np.hypot((X - q[0]) / 1.7, (Y - q[1]) / 1.4) < 1, COAL[0]) for q in K((-7.6, 1.4), (-1.6, 1.4))]
    for s in (-1, 1): f.stroke(K((-4.6 + s * 6, -3.6), (-4.6 + s * 8.6, 2), (-4.6 + s * 12, 5.4)), RED[1], .7)
    for ex, w, sl in ((-12.2, 3.7, .30), (4., 4.3, -.30)):
        z = K((ex, -6.4))[0]; f.flat((np.hypot((X - z[0]) / (w + 1.6), (Y - z[1] - .4) / 4.6) < 1) & m, RED[1]); f.flat((np.hypot((X - z[0]) / (w + .5), (Y - z[1]) / 3.5) < 1) & m, COAL[0]); f.eye(z[0], z[1] + .5, w, 3.2, FIRE, ey, sl * (.3 + b) + hr * .6, COAL[0], look=p['gaze'], cut=m); f.flat((np.abs(X - z[0] - p['gaze'][0]) < .9) & (np.abs(Y - z[1] - .5 - p['gaze'][1]) < 2.4 * min(1, ey)) & m, COAL[0]) if ey > .16 else None
        if ey < .75: f.form(K((ex - w - 1, -8), (ex, -11.4), (ex + w + 1, -8), (ex + w, -6.4 - 2.4 * ey), (ex, -4.4 - 4.6 * ey), (ex - w, -6.4 - 2.4 * ey)), RED, 3, .16)                                 # lids like blankets
        for d in (0, 2.4): f.stroke(K((ex - w, -2.2 + d), (ex, -.6 + d), (ex + w, -2.4 + d)), RED[0 if d == 0 else 1], .55, m)
    for s, u in ((-1, -8.6), (1, 0.)):                              # eyebrows that have seen glaciers come and go
        for k in range(3): z = K((u + s * k * 3.4, -11.6 - .6 * k + 2 * b * (1 - k * .6)))[0]; e = (z[0] + s * (9 + 3 * k) + gust(k) * .9 + s * 5 * fl, z[1] - 1.6 + k * 1.6 - 4 * fl); g = (z[0] + s * (13 + 4.4 * k) + gust(k + 1) * 1.8, z[1] + 9 + 4 * k - 12 * fl); f.limb([z, (z[0] + s * 5, z[1] - 3.4 - .4 * b), e, g], (2.4, 3.6, 2.9, .5), FUR, .20 - .05 * k, lambda q, d: .30 * hair - .12 * q, n=28, line=FUR[0])
    for k, (u, v, L) in enumerate(((-13, -23, 12), (-5, -27, 13), (4, -27, 14), (12, -23, 13))): z = K((u, v + 2))[0]; e = K((u + (2 + k) + gust(k) * .8, v - 5 - 4 * fl))[0]; g = K((u + 6 + 3 * k + gust(k) * 1.6, v + 1 - 9 * fl))[0]; f.limb([z, e, g], (4.6, 3.8, .5), FUR, .10, lambda q, d: .30 * hair - .14 * q, n=20, line=FUR[1])
    if sn > .3: q = K((1, -28))[0]; f.form(K((-11, -24.6), (-6, -29 - 2 * sn), (2, -31 - 2 * sn), (10, -28.6 - sn), (15, -23), (9, -24.4), (5, -21.6), (0, -24), (-5, -22)), SNOW, 4, .18)
    # ---- the drift, and what comes down
    whole = f.solid.copy()
    if p['bank'] > .03: k = p['bank']; f.form([(CX + p['x'] * .4 + a, GROUND + 1 - (h * k if h else 0)) for a, h in ((-122, 0), (-112, 14), (-92, 34), (-70, 27), (-48, 38), (-22, 25), (6, 32), (34, 22), (62, 30), (84, 14), (92, 0))], SNOW, 12, .12, .12, 8, line=SNOW[0])
    for x, y, z, a in p['rocks']:
        c, s = math.cos(a), math.sin(a); o2 = (CX + x, min(GROUND - z * .72, GROUND + y));
        if o2[1] - z * 1.2 < 3 or z < 1: continue
        Z = lambda *L: [(o2[0] + (u * c - v * s) * z, min(GROUND + .5, o2[1] + (u * s + v * c) * z)) for u, v in L]; f.slab(Z((-.9, -.2), (-.4, -.9), (.5, -.8), (.95, -.1), (.6, .7), (-.3, .85), (-.95, .4)), ROCK, .62, .5, .4); f.slab(Z((-.4, -.9), (.5, -.8), (.2, -.2), (-.5, -.1)), ROCK, .9); f.stroke(Z((.2, -.2), (.3, .7)), ROCK[0], .6); f.form(Z((-.5, -.85), (0, -1.08), (.6, -.8), (.1, -.62)), SNOW, 2, .2) if z > 6 else None
    for x, y, z in p['bits']: f.orb(CX + x, min(GROUND - z * .7, GROUND + y), z, z * .9, SNOW, .16)
    if p['smk'] is not None:
        z = HUT((6, -22))[0]; q = p['smk'] % 1; f.smoke([(z[0] + 1.5 * (k + q) + .5 * (k + q) ** 1.7, z[1] - 5.4 * (k + q), (1.5 + .95 * (k + q)) * (1 if k < 4 else 1 - q), .95) for k in range(5)], SMOKE, False, 3)
    if p['puffs']: q = K((-20, 3))[0]; f.smoke([(q[0] + x, q[1] + y, r_, .95) for x, y, r_ in p['puffs']], SNOW, True, 5)
    if p['warm'] > .03:                                             # what he keeps under all that hair
        g = whole; q = [g]; air = ~grow(f.solid) & (Y < GROUND)
        for _ in range(5): q.append(grow(q[-1]))
        f.glow(np.where(q[2] & air, .62 * p['warm'], np.where(q[5] & air, .30 * p['warm'], 0)), FIRE); sparks(f, [(CX - 84 + 13 * k, GROUND - 20 - ((k * 37 + p['t'] * 170) % 120), 1.3 if k % 3 == 0 else .8) for k in range(13)], FIRE)
    for x, y, k in p['flakes']: sparks(f, [(CX + x, GROUND + min(-1, y), k)], FROST)
    f.p = p; f.K = K; f.at = at; f.out = ~grow(f.solid); return f
def go(q, **k): return figure(**{**q, **k})
def breath(k): return () if not 0 <= k <= 6 else tuple((-3 - 3.4 * k - 4.4 * j, 2.4 + .5 * k - 1.2 * j, max(0, (1.3 + .55 * k - .5 * j) * (1 if k < 5 else .7))) for j in range(3))
def idle(i):                                                       # asleep, or nearly: something is climbing him, and it will be dealt with when it gets there
    t, b, l, l2, l3 = sway(i); doze = {5: .2, 6: .5, 7: .8, 8: 1., 9: 1., 10: 1., 11: .7}.get(i, 0.); slip = {10: .5, 11: 1., 12: .7, 13: .3}.get(i, 0.)
    return figure(t=t, sq=1 + .013 * b, lean=.7 * l2, head=(-.4 * l2, 1.3 * b + 4.4 * doze, .02 * l2 - .05 * doze), eyes={3: .3, 4: .26, 5: .2, 6: .14, 7: .06, 8: 0., 9: 0., 10: 0., 11: .3, 12: .95, 13: 1.05, 14: 1.05, 15: 1., 16: .95, 17: .7, 18: .55, 19: .3, 20: .06, 21: .4}.get(i, .42), brow=.8 if 12 <= i <= 17 else 0., gaze=(1.9, .8) if 12 <= i <= 16 else (-1., .3), wind=1.8 * l3, flag=1.5 * l3,
                  guy=(.13 * l2 + .10 * slip, 2.4 * math.sin(tau * t) - 7 * slip), smk=2 * t, lamp=.88 + .08 * math.sin(tau * t * 3), puffs=breath(i - 1) or breath(i - 14), A=((-80 - .4 * b, -46 - .6 * b), (-83, -13), 0.), B=((-4 + .4 * b, -44 - .6 * b), (-22, -12), 0.))
AT = steps(BASE, None, dict(x=3, rear=.05, head=(1, 0, .04), eyes=.8, brow=.5, A=((-82, -58), (-80, -34), .2), wind=-2), dict(x=8, rear=.15, head=(3, -1, .10), eyes=1.1, brow=1., jaw=.15, A=((-80, -98), (-82, -128), 2.5), wind=-4, guy=(-.3, 0), sq=.99), dict(x=13, rear=.25, head=(5, -2, .16), jaw=.6, A=((-62, -124), (-50, -158), 3.0), wind=-7, guy=(-.6, 0), flag=-2, sq=1.02),
    dict(x=-8, rear=.05, lean=-7, head=(-3, 0, -.02), jaw=.95, eyes=1.25, A=((-84, -112), (-116, -104), 1.3), wind=9, guy=(.7, 0), flag=3), dict(x=-22, rear=-.05, lean=-9, sq=.95, head=(-7, 5, -.12), jaw=1.05, brow=1.3, A=((-90, -58), (-115, -13), 0.), wind=-8, guy=(1.2, 4), flag=-3, bits=((-150, -22, 5), (-160, -44, 3.6), (-138, -52, 4), (-124, -66, 3), (-168, -14, 3), (-102, -48, 2.6)), snow=.8),
    dict(sq=.96, jaw=.8, wind=-3, guy=(.4, 0), flag=1, bits=((-158, -8, 5.6), (-170, -26, 4), (-146, -30, 4.4), (-130, -40, 3), (-172, -4, 3.4), (-104, -20, 2.6)), snow=.7), dict(x=-14, rear=.02, lean=-3, sq=.98, head=(-3, 2, -.05), jaw=.2, eyes=.9, brow=.7, A=((-86, -58), (-98, -22), .1), wind=4, guy=(-.4, 0), flag=0, bits=((-160, -3, 4.4), (-174, -3, 3), (-147, -3, 3.4), (-131, -2, 2))),
    dict(x=-6, rear=.03, lean=0, sq=1., head=(0, 0, 0), jaw=0., eyes=.6, brow=.2, A=((-82, -52), (-86, -19), 0.), wind=-2, guy=(.2, 0), bits=(), snow=.85), dict(x=-2, rear=0., eyes=.45, brow=0., A=((-80, -46), (-83, -13), 0.), wind=1, guy=(-.1, 0), snow=1.))
def attack(i):
    if i == 0: return idle(0)
    f = go(AT[i], t=i / 10, smk=i / 10)
    if i == 4: sweep(f, CX - 48, GROUND - 78, 84, 5.0, 3.35, 17, .9, FROST)
    if i in (5, 6): k = i - 5; f.glow(blast(CX - 140, GROUND - 16, (30, 38)[k], (1., .5)[k], 4 + i, .8) * f.out, FROST); dust(f, CX - 138, GROUND + 1, 15, (30, 40)[k], (1.5, 1.1)[k], 3, SNOW, (.9, .75)[k])
    return f
#  the only time anybody has seen how tall he is
def rubble(k, *L): return tuple((x, -205 + y0 + (205 - y0) * min(1, max(0., k * v)) ** 2, z * (1 if k < 1.6 else max(0, 2.6 - k)), a + 2.4 * min(1, k * v)) for x, y0, z, a, v in L)
ROCKS = ((-112, 0, 11, 0., 1.05), (-140, -14, 15, 1., 1.), (-164, 4, 9, 2., 1.1), (-92, -30, 8, .5, .95), (-126, -46, 8, 2.6, .86), (-152, -60, 10, 1.7, .82))
HV = steps(BASE, None, dict(sq=.97, head=(0, 4, -.04), eyes=.1, puffs=breath(3)), dict(sq=.94, head=(0, 7, -.06), eyes=0., puffs=breath(5), wind=1), dict(sq=1.01, head=(1, 0, .03), eyes=1.3, brow=.4, puffs=(), flare=.25, wind=-1, guy=(.2, 4)), dict(x=6, rear=.32, head=(2, -2, .06), eyes=1.2, brow=1., jaw=.3, flare=.15, A=((-62, -78), (-78, -50), .4), B=((-2, -72), (-26, -52), .4), guy=(-.6, 4), flag=2),
    dict(x=14, rear=.58, sq=1.02, head=(2, -5, .10), jaw=.9, A=((-30, -142), (-54, -160), 2.4), B=((26, -138), (4, -160), 2.5), flare=.2, wind=-5, guy=(-.9, 0), flag=3), dict(x=17, rear=.68, sq=1.04, head=(3, -6, .16), jaw=1.35, brow=1.4, eyes=1.35, A=((-14, -164), (-28, -190), 2.9), B=((42, -148), (30, -182), 3.0), flare=.45, wind=-3, guy=(-.7, 0), flag=1),
    dict(x=-4, y=5, rear=.28, lean=-5, sq=1.03, head=(-4, 0, .0), jaw=1.2, A=((-76, -124), (-112, -112), 1.4), B=((-30, -112), (-66, -106), 1.4), flare=.35, wind=10, guy=(.9, 0), flag=-3), dict(x=-22, y=0, rear=-.05, lean=-8, sq=.88, head=(-8, 6, -.10), jaw=1.3, A=((-92, -52), (-118, -13), 0.), B=((-44, -46), (-74, -12), 0.), flare=.6, wind=-10, guy=(1.5, 8), flag=4, snow=.7, lamp=.3, bits=((-140, -40, 4), (-104, -58, 3.4), (-60, -34, 3.4), (-160, -20, 4.4), (-30, -28, 3)), rocks=rubble(.35, *ROCKS)),
    dict(sq=.93, jaw=1., flare=.3, wind=-3, guy=(.8, 2), flag=-2, snow=.5, lamp=1., bits=((-150, -14, 4.6), (-104, -26, 4), (-56, -10, 3.4), (-172, -8, 4), (-26, -6, 3)), rocks=rubble(.72, *ROCKS)), dict(sq=.92, jaw=.7, flare=.2, wind=2, guy=(-.5, 0), lamp=.5, snow=.5, bits=(), rocks=rubble(1.1, *ROCKS)), dict(sq=.95, jaw=.3, flare=.1, eyes=1., brow=.8, guy=(.4, 0), lamp=.9, rocks=rubble(1.4, *ROCKS)),
    dict(x=-14, rear=.02, lean=-3, sq=.98, head=(-3, 3, -.03), jaw=0., eyes=.8, brow=.5, A=((-86, -52), (-96, -18), 0.), B=((-14, -48), (-40, -16), 0.), flare=0., wind=3, guy=(-.3, 0), snow=.65, flag=1, rocks=rubble(1.8, *ROCKS)), dict(x=-6, rear=0., lean=0, sq=1., head=(0, 2, 0), eyes=.5, brow=.1, A=((-81, -46), (-85, -13), 0.), B=((-5, -46), (-26, -14), 0.), wind=-1, guy=(.2, 0), snow=.85, rocks=rubble(2.25, *ROCKS)), dict(x=-1, head=(0, 1, 0), eyes=.35, A=((-80, -46), (-83, -13), 0.), B=((-4, -44), (-22, -12), 0.), wind=1, guy=(-.1, 0), snow=1., flag=0, rocks=()))
def heavy(i):
    if i == 0: return idle(0)
    f = go(HV[i], t=i / 14, smk=i / 7)
    if i in (8, 9, 10, 11): k = i - 8; dust(f, CX - 112, GROUND + 1, 16, (52, 62, 60, 62)[k], (1.2, .9, 1.25, .8)[k], 3 + 2 * (k > 1), SNOW, (.32, .36, .5, .5)[k])
    if i in (8, 9): f.glow(blast(CX - 118, GROUND - 14, (54, 64)[i - 8], (1., .45)[i - 8], 5 + i, .6) * f.out, FROST)
    if i == 10: f.glow(blast(CX - 136, GROUND - 20, 40, .8, 3, .9) * f.out, FROST)
    return f
def shed(k, n=16): return tuple((-92 + 11.6 * j + (j - 7.5) * 7 * k * (.7 + .5 * ((j * 3) % 4) / 3), min(-2, -70 - 34 * math.sin(j * .42) - 60 * k * (.5 + .5 * ((j * 5) % 3) / 2) + 88 * k * k), 3.8 - 1.2 * k + (j % 3) * .6) for j in range(n))
CT = steps(BASE, None, dict(sq=.96, head=(0, 5, -.04), eyes=.15, wind=1), dict(sq=.92, lean=3, head=(1, 8, .0), eyes=0., wind=2), dict(sq=1., lean=12, head=(6, -1, .20), wind=11, flare=.35, snow=.8, bits=shed(.15), bank=.15, guy=(-.9, 4), flag=-4, puffs=()), dict(lean=-11, head=(-7, -1, -.20), wind=-12, flare=.5, snow=.5, bits=shed(.5), bank=.45, guy=(1.1, 4), flag=4), dict(lean=10, head=(6, -2, .18), wind=11, flare=.55, snow=.25, bits=shed(.85), bank=.75, guy=(-1., 2), flag=-4, warm=.5),
    dict(lean=-7, sq=1.02, head=(-4, -2, -.12), wind=-9, flare=.5, snow=.1, bits=shed(1.15), bank=1., guy=(.8, 0), flag=3, warm=.8, eyes=.5), dict(lean=0, sq=1.05, head=(0, -4, .06), wind=0, flare=.55, snow=.05, bits=(), bank=1.08, eyes=1.35, brow=1.1, jaw=.9, guy=(-.3, 0), flag=0, warm=1.), dict(sq=1.04, flare=.4, jaw=.5, bank=1., warm=.8, guy=(.2, 0)), dict(sq=1.02, flare=.15, jaw=.1, eyes=1., brow=.5, head=(0, -1, .02), bank=.8, warm=.35, snow=.35), dict(sq=1.01, flare=0., jaw=0., eyes=.6, brow=.1, head=(0, 0, 0), bank=.35, warm=0., snow=.75), None)
def cast(i): return idle(0) if i in (0, 11) else go(CT[i], t=i / 12, smk=i / 6)
HT = steps(BASE, dict(x=8, rear=.10, lean=7, head=(6, -3, .22), eyes=.05, brow=-.8, jaw=.9, flare=.25, wind=-9, A=((-78, -58), (-80, -32), .3), guy=(-1.1, 3), flag=4, snow=.85, bits=((-58, -112, 3.6), (-36, -128, 3), (22, -146, 3.4), (60, -128, 3))), dict(x=15, rear=.16, lean=11, head=(9, -4, .30), jaw=1.1, eyes=0., A=((-74, -64), (-72, -42), .5), wind=-12, guy=(-1.5, 3), snow=.7, bits=((-72, -100, 3.6), (-44, -140, 3), (34, -160, 3.4), (80, -126, 3))),
    dict(x=13, rear=.05, lean=3, sq=.97, head=(3, 1, .10), jaw=.4, eyes=.5, brow=.6, flare=.05, wind=5, A=((-82, -50), (-84, -18), .1), guy=(.9, 0), flag=-2, bits=((-84, -50, 3.2), (-52, -96, 3), (48, -120, 3), (94, -76, 2.6))), dict(x=9, rear=0., lean=-3, sq=.96, head=(-2, 3, -.05), jaw=0., eyes=1.15, brow=1.3, wind=6, A=((-80, -45), (-84, -13), 0.), guy=(.5, 0), flag=1, bits=()), dict(x=5, lean=0, sq=.99, head=(0, 1, 0), eyes=1., brow=.9, wind=-3, guy=(-.4, 0), flag=0, snow=.85), dict(x=2, sq=1., head=(0, 0, 0), eyes=.6, brow=.3, wind=1, guy=(.2, 0), snow=.95), None)
def hurt(i): return idle(0) if i == 6 else go(HT[i], t=i / 12, smk=i / 6)
#  he is not dead: he has gone back to being a mountain
def flurry(k, n): return tuple((-118 + (j * 47 + 9 * math.sin(k * .8 + j)) % 226, -178 + (j * 61 + k * 23) % 176, 1.2 if j % 3 == 0 else .8) for j in range(n))
FOLD = dict(A=((-92, -26), (-74, -11), .1), B=((-8, -30), (-34, -11), .1))
DT = steps(BASE, dict(HT[0]), dict(HT[1]), dict(x=13, rear=.20, lean=4, head=(4, -1, .10), eyes=.9, brow=-.6, jaw=.25, flare=0., wind=4, A=((-70, -72), (-80, -46), .4), guy=(.8, 0), flag=2, bits=()), dict(x=12, rear=.08, lean=-2, head=(1, 0, .06), eyes=.3, brow=-.4, jaw=.6, A=((-82, -50), (-86, -16), 0.), wind=-3, guy=(-.5, 0), snow=.75, flag=0, flakes=flurry(0, 5)),
    dict(rear=.04, lean=0, head=(1, -3, .16), eyes=0., brow=-.9, jaw=1.5, A=((-80, -45), (-83, -13), 0.), guy=(.3, -8), sq=1.01, flakes=flurry(1, 8)), dict(rear=0., head=(0, 6, .04), jaw=.7, eyes=.1, sq=.95, y=-3, guy=(-.2, -16), flakes=flurry(2, 11), snow=.85, A=((-86, -38), (-80, -11), 0.), B=((-6, -38), (-28, -11), 0.)), dict(head=(-1, 14, -.02), jaw=0., eyes=.32, brow=0., sq=.88, y=-8, guy=(.1, -26), flakes=flurry(3, 14), snow=.95, lamp=.8, **FOLD),
    dict(head=(-2, 24, -.05), eyes=.18, sq=.82, y=-13, guy=(0., -36), flakes=flurry(4, 16), snow=1., bank=.12, lamp=.6, puffs=breath(2)), dict(head=(-2, 31, -.07), eyes=.06, sq=.79, y=-16, guy=(0., -44), flakes=flurry(5, 18), bank=.26, puffs=breath(4)), dict(eyes=0., sq=.785, flakes=flurry(6, 18), bank=.42, lamp=.4, puffs=breath(6)), dict(sq=.79, flakes=flurry(7, 18), bank=.56, lamp=.25, puffs=()),
    dict(sq=.78, flakes=flurry(8, 16), bank=.66, lamp=0.), dict(flakes=flurry(9, 14), bank=.72), dict(flakes=flurry(10, 12), bank=.76), dict(flakes=flurry(11, 10)), dict(flakes=flurry(12, 6)), dict(flakes=()))
def death(i):
    f = go(DT[i], t=i / 12, smk=i / 6 if i < 11 else None); 
    if i in (6, 7): dust(f, CX - 6, GROUND + 1, 14, (78, 92)[i - 6], (.8, .5)[i - 6], 3, SNOW, .14)
    f.gone = {11: .10, 12: .27, 13: .47, 14: .68, 15: .90, 16: 9}.get(i, 0); return f
CLIPS = dict(idle=(idle, 24), attack=(attack, 10), heavy=(heavy, 15), cast=(cast, 12), hurt=(hurt, 7), death=(death, 17)); STRIKES = dict(attack=[5], heavy=[8, 10]); VOICE, LIGHT, BITS = 'bonemammoth', FIRE, FUR; HEAVY_VOICE = 'slagcolossus_stomp'
