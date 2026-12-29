"""Custodio de la Última Puerta: so that nobody goes through it he took it off its wall and carries it on his back. Now and then somebody knocks from the other side."""
import kit; CANVAS = (456, 230, 296, 206); kit.canvas(*CANVAS)
from kit import *
BRONZE = ramp('08101e', '112c3a', '1d5054', '387e70', '70b48e', 'cdeebc'); COPPER = ramp('2e1218', '6e3020', 'b8662e', 'eaa850', 'ffe6a0'); DOOR = ramp('1a0712', '3c0f20', '6c1e2c', '9c3a36', 'cc6a4c'); STONE = ramp('1c1a30', '3e3a58', '6a6484', '9c96ae', 'd2cede'); IRON = ramp('0b0a16', '22203a', '464460', '7e7e9c', 'c4c6da'); MOSS = ramp('1c2e1c', '3e6a2a', '7ea63a')
VOID = ramp('2a1a78', '5a48d8', '8f9cff', 'd4e6ff', 'ffffff'); EYES = ramp('6a2a08', 'e07a18', 'ffcc40', 'fffbd0')
PALETTE = BRONZE + COPPER + DOOR + STONE + IRON + MOSS
#  dr: the door: middle, turn, how much it is squeezed; df: it is in front of him; ajar: how much light gets out; knock: who is behind the bars (0 nobody, 1 both hands on them); bolts: how far the three bolts of the door have gone in
#  dabs: the door goes on its own (its place is given from the floor, not from his back); dj: how it is shaken; bars: how many of its three bolts are shut; peek: he looks through the little window
#  k: the key: where he holds it, its turn (0 upright, teeth up and to the left); slip: how far along it the hand is; kh: which fist has it (1 left, 2 right, 0 none); floor: the key on its own (x, y, turn)
#  a1: elbow, wrist, turn of the fist of the arm on the left; a2: the one on the right; g1, g2: that hand holds this place of the door instead; back: the left arm goes behind the head
BASE = dict(x=0., y=0., lean=0., sq=1., wide=1., head=(0., 0., 0.), eyes=.62, brow=.2, dr=(33., -71., -.10, 1.), dj=(0., 0., 0.), dabs=0, df=0, bars=0., ajar=.25, knock=.0, bolts=0., k=.08, slip=0., kh=1, floor=None, g1=None, g2=None,  a1=((-57., -62.), (-63., -44.), 0.), a2=((52., -58.), (48., -33.), 0.1), back=0, f1=(-15., 0.), f2=(21., 0.), web=0., peek=0.)
def figure(**kw):
    p = dict(BASE); p.update(kw); f = Fig(); at = bend(p['x'], p['y'], p['lean'], p['sq'], p['wide'], 104., .06); P = lambda *L: [at(q) for q in L]
    lines = lambda q, n, ph=0.: (q * n + ph) % 1
    def wear(m, k, lim):                                              # bronze that was gold, where it rubs; and what drips from it when it rains
        n = noise(X * .23 + k * 5, Y * .23, 40 + k); z = m & (n > lim); L_ = f.rgb.astype(int).sum(-1) / 765.; f.ink(z, COPPER, np.where(L_ > .5, .74, .46) + .3 * (n - lim) - .1, .6); f.flat(m & (noise(X * .9 + k, Y * .07, 50 + k) > .84) & ~z & (L_ > .3), BRONZE[2])
    # --- the last door, with the piece of wall that came away with it
    def door():
        dx, dy, a, sx = p['dr']; o = (CX + dx, GROUND + dy) if p['dabs'] else at((dx, dy)); o = (o[0] + p['dj'][0], o[1] + p['dj'][1]); a += p['dj'][2] + (0 if p['dabs'] else p['lean'] * .010); c, s = math.cos(a), math.sin(a); u = ((X - o[0]) * c + (Y - o[1]) * s) / sx; v = -(X - o[0]) * s + (Y - o[1]) * c; w, top, low = 40., -16., 60.
        def arch(w): r = 1.16 * w; return np.where(v < top, (np.hypot(np.abs(u) + r - w, v - top) < r), np.abs(u) < w) & (v < low)
        rag = 2.6 * noise(np.floor(v / 9.5) * 3.3 + (u > 0) * 17, v * 0 + 4, 5); edge = np.where(v < top, np.hypot(np.abs(u) + .16 * w, v - top) - 1.16 * w, np.abs(u) - w); out = (edge < rag - .4) & (v < low + 1.4 * (noise(np.floor(u / 8.), v * 0, 9) > .5)); inn = arch(w - 8.4) & (v < low - 5)
        an = np.where(v < top, np.arctan2(v - top, u) * 5.2, v / 9.5 + (u > 0) * .4); j = lines(an, 1.); st = noise(np.floor(an) * 3.1 + (u > 0) * 7, u * 0 + 2, 12)
        f.part(out, STONE, .50 + .22 * (st - .5) - .20 * (u > w - 4) + .16 * (u < -w + 2.5) * (v > top) - .14 * (edge > -1.4) + .12 * (noise(X * .4, Y * .4, 3) - .5) + .18 * ((j > .1) & (j < .24)) - .34 * (j < .09))
        ms = out & (noise(u * .16 + 3, v * .14, 14) > .60) & (v < top + 14); f.ink(ms, MOSS, .5 + .5 * (noise(u * .6, v * .6, 2) - .35), .6)
        g = grow(inn) & out & ~inn; f.flat(g, STONE[0]); f.flat(inn & (np.abs(edge + 8.4) < 1.6) & (u > 0), STONE[1])
        h = 1.4 + 3. * max(0., p['ajar'] - .3); gap = inn & (np.abs(u) < h) & (v > -24)
        pl = lines(np.abs(u), 1 / 7.2, .1); grain = noise(u * .7, v * .09 + np.floor(np.abs(u) / 7.2) * 5, 21); D = .58 + .30 * (grain - .5) - .24 * (np.abs(u) / 30) * (u > 0) + .10 * (u < 0) - .30 * (pl < .13) + .10 * ((pl > .13) & (pl < .28)) - .16 * ((v > low - 14) | (v < top - 14)); f.ink(inn, DOOR, D, .5)
        for vy in (-13., 18., 46.):                                   # straps of iron, that end in a leaf
            z = np.abs(v - vy); e = np.abs(u); m = inn & ((z < 3.) & (e > 6.4) | (np.hypot(e - 7.4, (v - vy) * .9) < 4.8)); q = grow(m) & inn & ~m; f.flat(q, DOOR[0]); f.ink(m, IRON, .62 - .16 * (v - vy) / 3 - .1 * (u > 0), .4); b = m & (np.hypot(lines(e, 1 / 7.) * 7 - 3.5, v - vy) < 1.3); f.flat(b, IRON[4])
        f.flat(inn & (np.abs(np.abs(u) - 1.6 - h) < .8) & (v > -24), DOOR[4]); f.flat(gap, DOOR[0]); f.glow(np.where(gap & (np.abs(u) < h * .72), .30 + .62 * min(1.2, p['ajar']) + .25 * noise(v * .2 + p['web'], v * 0, 4), 0), VOID)
        # the little window of those on the other side
        r = np.hypot(u / 13.5, (v + 33.) / 11.5); f.flat(inn & (r < 1.24), IRON[0]); f.ink(inn & (r < 1.18) & (r > .92), COPPER, .60 - .35 * (u / 13.5) * .6 - .25 * ((v + 33) / 11.5) * .8, .4); hole = inn & (r < .92); f.flat(hole, (14, 8, 30)); f.glow(np.where(hole, .16 + .34 * p['ajar'] + .30 * (.92 - r), 0), VOID)
        kn = p['knock']
        if kn > .1:                                                   # somebody small, with very long fingers
            g = hole & (np.hypot((u + .6) / 8.6, (v + 30. + 12 * (kn - 1)) / 9.4) < 1); f.flat(g, (14, 8, 30))
            for s_ in (-1, 1): f.glow(np.where(g & (np.hypot((u + 1.6 - 3.8 * s_) / 1.9, (v + 32.4 + 12 * (kn - 1)) / 2.3) < 1), 1., 0), VOID)
        if p['peek']:
            f.flat(hole, IRON[0])
            for s_ in (-1, 1): q = (o[0] + (4.6 * s_ - 1.4) * c * sx + 33 * s, o[1] + (4.6 * s_ - 1.4) * s - 33 * c); f.eye(q[0], q[1], 3.6, 3.6, EYES, p['eyes'], -.5 * s_ * (1 + p['brow']), IRON[0], look=(-1, .2), cut=hole)
        for x_ in (-8., 0., 8.): f.flat(hole & (np.abs(u - x_) < 1.7), IRON[0]); f.ink(hole & (np.abs(u - x_) < 1.), IRON, .80 - .2 * (u - x_), 0)
        if kn > .4:
            for x_ in (-8., 8.):
                for z in range(3): m = np.hypot((u - x_) / 3.4, (v + 27.4 - 3. * z - 8 * (1 - kn)) / 1.5) < 1; f.flat(grow(m) & inn, IRON[0]); f.ink(m, STONE, .86, 0)
        for n, vy in enumerate((-6., 14., 34.)):                      # shut, shut and shut
            q = min(1., max(0., p['bars'] - n))
            if q <= 0: continue
            e = 62 * (1 - q); m = (np.abs(v - vy) < 4.4) & (u > -31 + e) & (u < 31 + e * .4); g = grow(grow(m)) & ~m & out; f.flat(g & (np.abs(u) < 34), IRON[0]); f.ink(m, IRON, .68 - .11 * (v - vy) + .1 * (noise(X * .4, Y * .4, 7) - .5), .4); [f.ink((np.abs(u - x_) < 4) & (np.abs(v - vy) < 6.4), COPPER, .70 - .06 * (v - vy) - .05 * (u - x_), .3) for x_ in (-20, 20)]; f.ink(np.hypot(u - 6 - e * .5, v - vy + 1) < 3.6, COPPER, .76 - .05 * (v - vy) - .05 * (u - 6), .3)
    def on(q):                                                        # a place of the door, where a hand takes it
        dx, dy, a, sx = p['dr']; o = (CX + dx, GROUND + dy) if p['dabs'] else at((dx, dy)); c, z = math.cos(a), math.sin(a); return o[0] + q[0] * sx * c - q[1] * z, o[1] + q[0] * sx * z + q[1] * c
    # --- the master key: it only opens one thing, but it closes many mouths
    def key(o, a, flip=1):
        c, s = math.cos(a), math.sin(a); u = ((X - o[0]) * c + (Y - o[1]) * s) * flip; v = -(X - o[0]) * s + (Y - o[1]) * c + p['slip']; L0, L1 = -58., 46.
        sh = np.abs(u) < 2.9; shaft = sh & (v > L0 - 4) & (v < 30); rings = np.zeros((H, W), bool)
        for vy, h, w in ((-24., 2.2, 5.), (-17.6, 1.6, 4.2), (24., 2.6, 5.6), (29., 1.8, 4.4)): rings |= (np.abs(v - vy) < h) & (np.abs(u) < w)
        bit = (u < 1) & (u > -23) & (v > L0) & (v < L0 + 27); bit &= ~((u < -8) & (np.abs(v - L0 - 13.4) < 2.3)) & ~((u < -14) & (np.abs(v - L0 - 4.4) < 1.5)) & ~((u < -15) & (np.abs(v - L0 - 22.4) < 1.5)) & ~((np.abs(u + 8) < 2) & (np.abs(v - L0 - 21) < 2.2)); bit &= ~((u < -21.4) & ((v < L0 + 1.4) | (v > L0 + 25.6)))
        bow = np.zeros((H, W), bool); hol = bow.copy()
        for bx, by in ((0., 35.), (-9.4, 43.), (9.4, 43.), (0., 50.)): d = np.hypot(u - bx, v - by); bow |= d < 7.4; hol |= d < 3.5
        bow &= ~hol; tip = np.hypot(u, v - L0 + 5) < 4.2; m = shaft | rings | bit | bow | tip; V = .56 - .26 * u / 3.; V = np.where(bit & ~sh, .60 + .10 * ((v - L0) < 3) - .16 * (v > L0 + 23) + .18 * (u < -20.6) - .02 * (u + 12), V); V = np.where(bow, relief(bow, 3.4) + .06, V); V = np.where(rings, .78 - .07 * u, V); V = np.where(tip, .78 - .1 * u, V)
        f.part(m, COPPER, V + .10 * (noise(X * .35, Y * .35, 6) - .5), .5); e = bit & (u > -20) & (u < -4) & (np.abs(np.abs(v - L0 - 13.4) - 8.8) < .6); f.flat(e, COPPER[1]); f.ink(rings, IRON, .72 - .08 * u, .3); return m
    def fist(q, a, lo=0., r=1.):                                      # a gauntlet closed on something
        c, s = math.cos(a), math.sin(a); Z = lambda *L: [(q[0] + (u * c - v * s) * r, min(GROUND + .6, q[1] + (u * s + v * c) * r)) + tuple(z) for u, v, *z in L]
        f.form(Z((-9, -7), (-2, -9), (7, -8), (10, -3), (10, 4), (6, 9), (-3, 9.4), (-9, 7)), BRONZE, 5, .06 + lo, .08)
        for k in range(4): f.form(Z((-10.4, -7.4 + 4 * k), (-6, -8.4 + 4 * k), (1.6, -8 + 4 * k), (2.6, -6 + 4 * k), (1, -4.2 + 4 * k), (-7, -4.4 + 4 * k)), BRONZE, 2, .16 + lo - .03 * k); 
        for k in range(4): z = Z((3.4, -6 + 4 * k))[0]; f.flat(np.hypot(X - z[0], Y - z[1]) < 1.2, COPPER[3])
    def arm(S, E, w, lo):                                              # one mass: mail above, a great plate below
        S, E = at(S), at(E); m1 = ((S[0] + E[0]) / 2, (S[1] + E[1]) / 2); m2 = ((E[0] * .55 + w[0] * .45), (E[1] * .55 + w[1] * .45)); f.limb([S, m1, E, m2, w], (11., 10., 9.2, 11.4, 8.6), BRONZE, lo, lambda q, d: np.where(q < .46, -.16 + .30 * ((X.astype(int) + 2 * Y.astype(int)) % 4 < 2) - .1, .06 - .34 * (np.abs(q - .52) < .012) - .34 * (np.abs(q - .92) < .02) + .16 * (np.abs(q - .56) < .02)), n=60)
        k = math.atan2(w[1] - E[1], w[0] - E[0]); f.orb(E[0], E[1], 7.4, 7.4, BRONZE, .08 + lo, 0, .1); f.orb(E[0], E[1], 2.8, 2.8, COPPER, .1 + lo)
        n = (-math.sin(k), math.cos(k)); g = lambda t, z: (E[0] + (w[0] - E[0]) * t + n[0] * z, E[1] + (w[1] - E[1]) * t + n[1] * z); f.stroke([g(.94, -8), g(.98, 0), g(.94, 8)], COPPER[3], 1.1)
    def plate(S, lo, big=1., side=1):                                  # shoulders like roofs, one tile over the other
        o = at(S); a = p['lean'] * .012; c, s = math.cos(a), math.sin(a); Z = lambda *L: [(o[0] + (u * side * c - v * s) * big, o[1] + (u * side * s + v * c) * big) + tuple(z) for u, v, *z in L]
        for k in (2, 1, 0): f.form(Z((-15 - 2.4 * k, 2 + 6.4 * k), (-15.4 - 1.4 * k, -6 + 6 * k), (-7, -14 + 5 * k), (4, -16 + 5 * k), (14, -10 + 5.4 * k), (18 + 2.2 * k, 1 + 6 * k), (18.6 + 2.2 * k, 9 + 6 * k, 1), (6, 5.4 + 6.8 * k), (-6, 5.4 + 7 * k), (-16 - 2.4 * k, 9 + 6.4 * k, 1)), BRONZE, 7, lo + .04, .10) if k else wear(f.form(Z((-15, 2), (-15.4, -6), (-7, -14), (4, -16), (14, -10), (18, 1), (18.6, 9, 1), (6, 5.4), (-6, 5.4), (-16, 9, 1)), BRONZE, 7, lo + .04, .10), side + 3, .66); f.stroke(Z((-15.4 - 2.4 * k, 7.6 + 6.4 * k), (-5, 4 + 7 * k), (6, 4 + 6.8 * k), (17.6 + 2.2 * k, 7.4 + 6 * k)), COPPER[2 if lo < 0 else 3], .9)
        for u, v in ((-10, 1.6), (0, -.6), (11, 1.4)): z = Z((u, v))[0]; f.orb(z[0], z[1], 1.7, 1.7, COPPER, .2)
        return Z
    def leg(h, q, lo):
        a = at(h); x, y = CX + p['x'] + q[0], GROUND + q[1]; f.limb([a, ((a[0] + x) / 2 - 3, (a[1] + y) / 2 - 3), (x, y - 6)], (13., 12., 9.), BRONZE, lo, lambda q, d: -.36 * (np.abs(q - .50) < .03) - .3 * (np.abs(q - .80) < .02) + .14 * (np.abs(q - .57) < .03), n=36); k = ((a[0] + x) / 2 - 5, (a[1] + y) / 2 - 3); f.orb(k[0], k[1], 7., 6.6, BRONZE, lo + .1, 0, .08); f.orb(k[0] - 1, k[1], 2.2, 2.2, COPPER, .1)
        f.form([(x - 19, y + .5, 1), (x - 19.6, y - 5), (x - 13, y - 9.4), (x - 3, y - 13), (x + 8, y - 13), (x + 13, y - 6), (x + 13, y + .5, 1)], BRONZE, 6, lo + .06, .08); [f.stroke([(x - 14 + 6 * k, y - 8.4 - 1.6 * k), (x - 15.4 + 6 * k, y - .6)], BRONZE[0], .7) for k in range(3)]; f.stroke([(x - 19, y - 1.6), (x + 12, y - 1.6)], COPPER[2], .8)
    if not p['df']: door()
    if p['floor'] is not None: sl = p['slip']; p['slip'] = 0.; key((CX + p['floor'][0], GROUND + p['floor'][1]), p['floor'][2]); p['slip'] = sl
    LS, RS = (-36, -70), (33, -73); W1 = on(p['g1']) if p['g1'] else at(p['a1'][1]); W2 = on(p['g2']) if p['g2'] else at(p['a2'][1])
    if abs(p['k']) < .2 and p['kh']: p['slip'] = (W1 if p['kh'] == 1 else W2)[1] - GROUND + 44     # planted on the floor: it is the hand that goes up and down
    if p['back']: p['kh'] == 1 and key(W1, p['k']); arm(LS, p['a1'][0], W1, -.06); fist(W1, p['a1'][2])
    leg((13, -36), p['f2'], -.08); leg((-10, -36), p['f1'], .02)
    # --- skirt of plates, belt and mail
    f.form(P((-24, -42), (-27, -30), (-28, -20, 1), (-10, -16), (4, -15, 1), (20, -18), (32, -22, 1), (29, -34), (25, -43)), BRONZE, 7, -.20, .1)
    for x, w, y in ((21, 15, -17), (-18, 14, -17), (1, 19, -12)): f.form(P((x - w / 2, -44), (x - w / 2 - 2, -28), (x - w / 2 - 1, y, 1), (x, y + 3.4), (x + w / 2 + 2, y, 1), (x + w / 2 + 2, -28), (x + w / 2, -44)), BRONZE, 5, .0, .10); f.stroke(P((x - w / 2, y - 1), (x, y + 1.8), (x + w / 2 + 1, y - 1)), COPPER[3], .9); f.stroke(P((x - w / 2 - 1, -30), (x, -28), (x + w / 2 + 1, -30)), BRONZE[0], .8)
    # --- the trunk: broad as the hole he covers
    t = f.form(P((-20, -42), (-34, -54), (-41, -68), (-36, -80), (-18, -87), (10, -92), (34, -90), (43, -76), (37, -58), (25, -42), (2, -38)), BRONZE, 14, .02, .10); wear(t, 2, .72)
    f.stroke(P((-25, -47), (0, -42), (27, -47)), COPPER[2], 1.6, t); f.stroke(P((-34, -76), (-16, -83), (8, -85), (34, -79)), BRONZE[1], .9, t)
    for n, y in enumerate((-79, -70, -61)):                         # the three bolts of his chest
        b = p['bolts'] if isinstance(p['bolts'], (int, float)) else 0; f.slab(P((-14, y - 3.6), (-14, y + 3.2), (-5, y + 4.2), (-5, y - 2.8)), COPPER, .5, .1, .2); f.slab(P((15, y - 2.4), (15, y + 4.4), (25, y + 4.2), (25, y - 2.8)), COPPER, .5, .1, .2); z = 7 - 7 * min(1, max(0, b - n)); f.limb(P((-14 + z, y), (20 + z, y + .8)), (2., 2.), IRON, .16, n=20); q = P((3 + z, y + .2))[0]; f.orb(q[0], q[1] + 2.6, 2.4, 3., IRON, .24)
    f.form(P((-25, -47), (-24, -41), (0, -36.4), (26, -41), (27, -47), (0, -42)), DOOR, 2, .1); q = P((-1, -40.6))[0]; f.form([(q[0] - 6, q[1] - 5), (q[0] + 6, q[1] - 5), (q[0] + 6, q[1] + 5), (q[0] - 6, q[1] + 5)], COPPER, 3, .10); f.flat((np.hypot(X - q[0], Y - q[1] + 1) < 1.7) | (np.abs(X - q[0]) < .9) & (np.abs(Y - q[1] - 1.4) < 2), DOOR[0])
    if p['kh'] == 2: key(W2, p['k'], -1)
    arm(RS, p['a2'][0], W2, -.04); fist(W2, p['a2'][2], -.04)
    # --- the chain that ties him to it: twice round the belly, and the end of it in his fist
    if not p['df'] or p['dabs']:
        for L, N in ((((-34, -57), (-14, -50), (8, -49), (35, -56)), 17), (((-28, -51), (-10, -46.6), (10, -46), (30, -50)), 14)):
            for n in range(N): q = curve(P(*L), n / (N - 1.)); f.orb(q[0], q[1], 2.9 if n % 2 else 1.9, 1.9 if n % 2 else 2.7, IRON, .20, .1)
    plate((38, -80), -.04, .96)
    if p['back']: plate((-38, -73), .06, .92, -1)
    if not p['back']: p['kh'] == 1 and key(W1, p['k']); arm(LS, p['a1'][0], W1, .04); fist(W1, p['a1'][2], .04); plate((-38, -73), .06, .92, -1)
    # --- head: a padlock with a tenant
    hx_, hy_, r = p['head']; o = at((-22 + hx_, -78 + hy_)); hd = about((-17, -86), r + .008 * p['lean']); K = lambda *L: [(q[0] + 17 + o[0], q[1] + 86 + o[1]) + tuple(q[2:]) for q in (hd(q) for q in L)]
    f.form(K((-31, -88), (-28, -80), (-14, -77), (0, -80), (6, -89), (-10, -94)), BRONZE, 5, -.24)
    f.limb(K((-29, -104), (-30, -116), (-24, -125), (-14, -127), (-5, -123), (-1, -115), (-1, -104)), (3.7, 3.7, 3.7, 3.7, 3.7, 3.7, 3.7), IRON, .10, n=60); 
    for x in (-29, -1): f.form(K((x - 5.4, -108), (x + 5.4, -108), (x + 5.4, -103), (x - 5.4, -103)), COPPER, 2, .1)
    h = f.form(K((-36, -105), (-28, -108), (-10, -108.4), (3, -106), (6, -100), (6, -88), (1, -80), (-13, -77), (-28, -78.6), (-36, -84), (-38, -94)), BRONZE, 9, .12, .10)
    wear(h, 5, .765)
    f.stroke(K((-37, -101.6), (-18, -103.6), (5, -101.4)), COPPER[3], 1.1, h); f.stroke(K((-35.6, -83.4), (-16, -80), (3, -83.6)), COPPER[2], 1.1, h)
    vz = ring(K((-37, -100.6), (-28, -97.4), (-20.6, -95.4), (-12, -98), (0, -102), (0, -92), (-13, -89.4), (-24, -89), (-36.6, -91.4))) & h; f.flat(np.roll(vz, -2, 0) & h & ~vz, BRONZE[1]); f.flat(np.roll(vz, 1, 0) & h & ~vz, BRONZE[4]); f.flat(grow(vz) & h & ~np.roll(vz, 1, 0), BRONZE[0]); f.flat(vz, IRON[0])
    for x, sl in ((-29.8, .62), (-11.6, -.62)): q = K((x, -94.4))[0]; f.eye(q[0], q[1], 4.6, 4., EYES, p['eyes'], sl * (1 + p['brow']) + r, IRON[0], look=(-1, .2), cut=vz); f.flat((np.abs(X - q[0] + 1.) < .8) & (np.abs(Y - q[1] - .3) < 1.9) & vz & (p['eyes'] > .45), IRON[0])
    q = K((-21.4, -85.4))[0]; kh = (np.hypot(X - q[0], Y - q[1]) < 2.7) | (np.abs(X - q[0]) < 1.1 + .34 * (Y - q[1])) & (Y > q[1]) & (Y < q[1] + 5.4); f.flat(grow(kh) & h, COPPER[2]); f.flat(kh, IRON[0])
    for x, y in ((-33, -104), (1.4, -103.6), (-32, -81.6), (-1.4, -81)): q = K((x, y))[0]; f.flat(np.hypot(X - q[0], Y - q[1]) < 1.2, COPPER[4])
    f.stroke(K((-6, -90), (-4, -86), (-5, -81)), BRONZE[2], 1.1, h); f.stroke(K((2, -98), (3, -91)), BRONZE[2], 1.2, h)
    if p['df']: door(); p['g1'] and fist(W1, p['a1'][2], .04); p['g2'] and fist(W2, p['a2'][2])
    def thread(*L):                                                    # the spider has been here for less time than he has, but not much
        m = tube(L, (.5, .5), 40)[0]; f.airrgb[m & ~f.solid] = STONE[3]; f.air |= m & ~f.solid; f.flat(m & f.solid, STONE[3])
    if not p['df'] and not p['dabs']:
        A, B, C, D_ = K((-2, -121))[0], K((1, -108))[0], K((3, -107))[0], at((36, -100)); E_ = at((22, -124)); mid = lambda a, b, k: (a[0] + (b[0] - a[0]) * k, a[1] + (b[1] - a[1]) * k + 3 * k * (1 - k) * 2)
        for a, b in ((A, E_), (B, D_), (A, D_)): thread(a, mid(a, b, .5), b)
        for k in (.35, .65): thread(mid(A, E_, k), mid(A, D_, k), mid(B, D_, k))
    a = K((-15, -122.6))[0]; b = (a[0] + 3.4 * p['web'], a[1] + 9.4); thread(a, b); f.flat(np.hypot((X - b[0]) / 2.6, (Y - b[1]) / 2.2) < 1, DOOR[0]); f.flat(np.hypot(X - b[0], Y - b[1]) < .8, DOOR[4])
    for k in (-1, 1): [f.flat(tube([b, (b[0] + k * 3.6, b[1] - 2.4 + z), (b[0] + k * 4.6, b[1] + 1.4 + z)], (.5, .5), 16)[0], DOOR[0]) for z in (0, 2)]
    for x, y, r in ((44, -96.5, 3.), (49, -93, 2.2)):                # and mushrooms have come out on him
        q = at((x, y)); f.limb([q, (q[0], q[1] - 3 * r / 2.4)], (1.1, .9), STONE, .3, n=8); f.orb(q[0], q[1] - 2 * r, r * 1.5, r, DOOR, .3); f.flat(np.hypot(X - q[0] + 1, Y - q[1] + 2.3 * r) < .8, STONE[4])
    f.p = p; return f
def behind(f, draw):                                                # light at his back
    k, l, c = f.solid.copy(), f.lit.copy(), f.light.copy(); draw(); f.lit = np.where(k, l, f.lit); f.light[k] = c[k]
def idle(i):
    t, b, l, l2, l3 = sway(i); kn = {8: .5, 9: .9, 10: 1., 11: 1., 12: 1., 13: 1., 14: 1., 15: .55}.get(i, 0.); hit = {10: 1., 12: 1.}.get(i, 0); el = {13: .4, 14: 1.7, 15: 1., 16: .4}.get(i, 0.)          # knock, knock. He answers with his elbow
    return figure(sq=1 + .011 * b, lean=-.8 * l, head=(-.6 * l2 + .8 * el, .7 * l2 - .6 * hit, .02 * l2 + .03 * el - .02 * hit), dj=(.5 * l2 + 1.6 * hit + 1.4 * (i == 14), -.5 * l2 - 1.2 * hit, .008 * l2 + .02 * hit - .02 * (i == 14)), knock=kn, ajar=.25 + .07 * l2 + .5 * hit + .12 * (kn > 0), a1=((-57 - .5 * b, -62 - .7 * l), (-63, -44), 0.), a2=((52 + 5 * el, -58 - .8 * l - 5 * el), (48 + 3 * el, -33 - .6 * l - 7 * el), .1 - .3 * el), eyes={3: .4, 4: .1, 5: .4, 11: .5, 12: .3, 13: .45}.get(i, .85), brow=.2 + .5 * (kn > .8) + .3 * el, web=l3 + 1.4 * hit - 1.2 * (i == 14))
AT = steps(BASE, None, dict(x=3, lean=6, sq=.95, head=(2, 2, .05), eyes=.9, brow=.6, k=.35, a1=((-55, -66), (-58, -58), .3), a2=((54, -58), (52, -36), .1), web=-.6), dict(x=7, lean=12, sq=.93, wide=1.02, head=(3, 3, .08), k=1., slip=12., back=1, a1=((-50, -98), (-24, -112), 1.), a2=((56, -58), (58, -38), .1), brow=.9, web=-1.4, f1=(-20, 0)), dict(x=10, lean=17, sq=.90, wide=1.03, head=(3, 5, .12), k=1.5, slip=22., a1=((-42, -106), (-8, -120), 1.5), a2=((58, -60), (62, -42), .1), brow=1.2, eyes=1.05, f1=(-24, -6), web=-2.), dict(x=-14, lean=-9, sq=1.06, head=(-2, -2, -.08), k=-.5, slip=20., back=0, a1=((-66, -84), (-66, -106), -.4), a2=((46, -60), (50, -42), .3), f1=(-34, -9), f2=(28, 0), dj=(4, 3, .08), web=2.2, eyes=1.1),
    dict(x=-32, lean=-23, sq=.87, wide=1.03, head=(-3, 4, -.10), k=-1.92, slip=24., a1=((-66, -62), (-78, -40), -1.9), a2=((40, -64), (56, -50), .4), f1=(-34, 0), f2=(42, 0), dj=(-3, -2, -.06), web=1.4, brow=1.4), dict(x=-31, lean=-21, sq=.86, k=-1.98, head=(-3, 5, -.08), dj=(-1, 0, -.02), web=-1.), dict(x=-20, lean=-10, sq=.94, wide=1., head=(-1, 3, -.03), k=-1.2, slip=14., a1=((-62, -60), (-74, -46), -.9), a2=((48, -60), (52, -40), .2), f1=(-28, 0), f2=(32, 0), dj=(1, 0, .01), brow=.8, eyes=.95, web=-.6), dict(x=-9, lean=-3, sq=.98, head=(0, 1, 0), k=-.3, slip=5., a1=((-58, -62), (-66, -47), -.2), a2=BASE['a2'], f1=(-20, -4), f2=(26, 0), dj=(0, 0, 0), brow=.5, web=.4), dict(x=-2, lean=0, sq=.99, head=(0, 0, 0), k=.02, slip=0., a1=BASE['a1'], f1=(-15, 0), f2=(21, 0), brow=.3, eyes=.85, web=0.))
def attack(i):
    f = idle(0) if i == 0 else figure(**AT[i])
    if i == 4: behind(f, lambda: [sweep(f, CX - 28, GROUND - 74, 104 - 9 * k, 6.0, 4.0 + .1 * k, 13., .95 - .2 * k, STEELARC) for k in range(3)])
    if i == 5: behind(f, lambda: [f.glow(blast(CX - 166, GROUND - 14, 42, 1.2, 4, .85), EYES), sweep(f, CX - 70, GROUND - 70, 112, 4.2, 2.75, 16., .9, STEELARC)]); dust(f, CX - 160, GROUND - 1, 9, 34, 1.1, 2); sparks(f, [(CX - 164 + 50 * math.cos(a), GROUND - 10 - 44 * abs(math.sin(a * 1.7)), 1.4) for a in range(11)], EYES)
    if i == 6: behind(f, lambda: f.glow(blast(CX - 168, GROUND - 14, 24, .45, 6, .8), EYES)); dust(f, CX - 162, GROUND - 2, 9, 44, .9, 2)
    if i == 7: dust(f, CX - 164, GROUND - 3, 7, 50, .5, 2)
    return f
GIVE = dict(x=2, lean=3, sq=.96, head=(1, 2, .04), k=.55, a1=((-52, -58), (-24, -44), .2), a2=((50, -52), (16, -40), .4), brow=.5, web=-.4)          # the key goes from one fist to the other
CT = steps(BASE, None, dict(GIVE), dict(x=3, lean=6, sq=.92, kh=2, k=.04, back=1, a1=((-40, -104), (-4, -116), 1.), g1=(-34., -22.), a2=((60, -60), (69, -45), 0.), head=(3, 3, .06), web=-1.), dict(x=4, lean=3, sq=.93, dabs=1, dr=(-2., -96., .06, 1.), df=1, back=0, g1=(-38., 20.), a1=((-60, -76), (0, 0), 0.), eyes=1., ajar=.5, web=1.), dict(x=6, lean=0, sq=.84, wide=1.03, dr=(-26., -60., 0., 1.), g1=(-41., 6.), a1=((-62, -64), (0, 0), 0.), a2=((60, -64), (69, -52), 0.), peek=1, eyes=1.1, brow=.9, ajar=.2, f1=(-22, 0), f2=(27, 0)),
    dict(bars=1., dj=(-1., 0., 0.)), dict(bars=2., dj=(1., 0., 0.)), dict(bars=3., dj=(-1., 0., 0.), sq=.82), dict(dj=(0., 0., 0.), eyes=.9), dict(bars=0., x=5, sq=.94, lean=4, peek=0, dr=(-4., -92., .08, 1.), g1=(-38., 20.), a1=((-60, -78), (0, 0), 0.), ajar=.4, f1=(-18, 0), f2=(23, 0), brow=.5), dict(GIVE, dabs=0, df=0, dr=BASE['dr'], g1=None, kh=2, back=0, ajar=.3, k=.4, f1=(-15, 0), f2=(21, 0), eyes=.85), None)
def ward(f, k, n):                                                   # nobody comes in, nobody goes out: the shape of the door, bigger and bigger
    def go():
        u, v = X - CX + 26, Y - GROUND + 76
        for j in range(3):
            w = 50 + 13 * j + 5 * k; d = np.where(v < 0, np.hypot(np.abs(u) + .16 * w, v) - 1.16 * w, np.abs(u) - w); f.glow(np.where((np.abs(d) < 2.4 - .6 * j) & (Y < GROUND), (.95 - .24 * j) * min(1, k) * (.7 + .4 * noise(np.arctan2(v, u) * 4 + n, v * .05, 5)), 0), VOID)
    behind(f, go)
def cast(i):
    if i in (0, 11): return idle(0)
    f = figure(**CT[i])
    if i == 4: dust(f, CX - 26, GROUND - 1, 10, 52, 1., 3)
    if i in (4, 5, 6, 7, 8): ward(f, (.45, .8, 1.1, 1.4, .7)[i - 4], i)
    if i in (5, 6, 7): y = GROUND - 66 + 20 * (i - 5); sparks(f, [(CX - 26 + s_ * (38 + 5 * a), y + 7 * math.sin(a * 2.3 + i), 1.4) for a in range(4) for s_ in (-1, 1)], VOID)
    return f
BT = steps(BASE, None, dict(GIVE), dict(x=5, lean=9, sq=.90, wide=1.02, kh=2, k=-.02, back=1, a1=((-40, -106), (0, 0), 1.), g1=(-34., -22.), a2=((60, -60), (69, -44), 0.), head=(3, 4, .08), brow=.9, web=-1.4), dict(x=7, lean=5, sq=.86, wide=1.04, dabs=1, dr=(26., -98., .16, 1.), g1=(-37., 26.), a1=((-46, -100), (0, 0), .9), ajar=.45, head=(2, 5, .04), web=1.), dict(x=6, lean=3, sq=.88, dr=(18., -124., .30, 1.), g1=(-33., 46.), a1=((-46, -104), (0, 0), .8), ajar=.6, eyes=1.05, brow=1.2, dj=(1., 0., .02)), dict(x=9, lean=11, sq=.87, dr=(38., -124., .66, 1.), g1=(-26., 54.), a1=((-40, -112), (0, 0), 1.2), ajar=.8, head=(3, 5, .10), dj=(0., 0., 0.), f1=(-20, 0)), dict(x=13, lean=19, sq=.86, wide=1.05, dr=(56., -116., 1.0, 1.), g1=(-22., 54.), a1=((-36, -114), (0, 0), 1.5), ajar=1.1, head=(3, 6, .14), eyes=1.15, brow=1.5, f1=(-27, -10), web=-2.),
    dict(x=-18, lean=-12, sq=1.05, wide=1., back=0, dr=(-80., -124., -.62, .92), g1=(18., 56.), a1=((-64, -90), (0, 0), -.5), a2=((44, -62), (62, -50), 0.), k=.5, slip=10., head=(-2, -2, -.10), f1=(-42, -10), f2=(26, 0), web=2.4), dict(x=-46, lean=-25, sq=.83, wide=1.05, dr=(-150., -20., -1.55, .48), g1=(4., 56.), a1=((-68, -54), (0, 0), -1.6), a2=((44, -66), (66, -56), .2), k=.9, slip=16., head=(-3, 5, -.12), f1=(-40, 0), f2=(46, 0), ajar=1.2, web=1.6), dict(dr=(-149., -27., -1.49, .56), dj=(0., -2., .02), head=(-3, 3, -.10), web=-1.), dict(dr=(-150., -20., -1.55, .48), dj=(0., 0., 0.), ajar=.8, head=(-3, 5, -.1), eyes=1., brow=1., web=0.),
    dict(x=-20, lean=-4, sq=.92, wide=1.02, back=1, dr=(-22., -116., -.34, 1.), g1=(-26., 52.), a1=((-52, -98), (0, 0), .2), a2=((58, -62), (69, -46), 0.), k=.1, slip=2., f1=(-28, -5), f2=(34, 0), ajar=.5, head=(0, 2, 0.), web=-1.), dict(x=-8, lean=6, sq=.94, wide=1., dabs=0, dr=(33., -71., -.10, 1.), dj=(2., 3., .04), g1=(-34., -22.), a1=((-40, -104), (0, 0), 1.), a2=((58, -60), (69, -45), 0.), k=.02, f1=(-20, 0), f2=(25, 0), ajar=.35, brow=.6, web=1.), dict(GIVE, x=-1, kh=1, back=0, g1=None, dj=(0., 0., 0.), f1=(-15, 0), f2=(21, 0), slip=0., eyes=.85, ajar=.28))
def heavy(i):
    f = idle(0) if i == 0 else figure(**BT[i])
    if i == 5: sparks(f, [(CX + 38 + 78 * math.cos(a * 1.3), GROUND - 124 + 60 * math.sin(a * 2.1), 1.) for a in range(6)], VOID)
    if i == 6: sparks(f, [(CX + 50 + 88 * math.cos(a * 1.3 + 1), GROUND - 112 + 66 * math.sin(a * 2.1 + 1), 1.4) for a in range(8)], VOID); dust(f, CX + 20, GROUND - 1, 6, 34, .7, 5)
    if i == 7: behind(f, lambda: [sweep(f, CX - 16, GROUND - 72, 126 - 13 * k, 6.1, 4.2 + .1 * k, 22., 1. - .2 * k, VOID) for k in range(3)])
    if i == 8:
        def light():
            f.glow(blast(CX - 150, GROUND - 12, 96, 1.25, 5, .66), VOID); an, r = np.arctan2(GROUND + 14 - Y, X - CX + 150), np.hypot(X - CX + 150, Y - GROUND - 14); k = (an * 13 / math.pi + .35) % 1; L_ = 118 + 34 * noise(np.floor(an * 13 / math.pi + .35) * 2.7, X * 0, 3)
            f.glow(np.where((np.abs(k - .5) < .30 * (1 - r / L_)) & (r > 40) & (r < L_) & (an > .3) & (an < 2.85), 1.1 - .8 * r / L_, 0), VOID)
        behind(f, light); dust(f, CX - 150, GROUND - 1, 14, 92, 1.3, 3); sparks(f, [(CX - 150 + 104 * math.cos(a), GROUND - 12 - 96 * abs(math.sin(a * 1.7)), 1.4) for a in range(16)], VOID)
    if i == 9: behind(f, lambda: f.glow(blast(CX - 150, GROUND - 16, 78, .52, 8, .6), VOID)); dust(f, CX - 150, GROUND - 2, 14, 98, 1.1, 3)
    if i == 10: dust(f, CX - 150, GROUND - 3, 12, 100, .8, 3)
    if i == 11: dust(f, CX - 150, GROUND - 4, 9, 102, .4, 3)
    return f
HT = steps(BASE, dict(x=9, lean=13, sq=.97, head=(5, -3, .24), eyes=.25, brow=-1., dj=(5., -2., .06), a1=((-58, -70), (-68, -58), .5), k=.42, a2=((54, -64), (62, -50), -.3), ajar=.9, web=-2.6, f1=(-14, -5)), dict(x=14, lean=18, sq=.94, head=(6, 0, .32), dj=(7., 0., .10), a1=((-58, -74), (-70, -66), .7), k=.6, a2=((56, -68), (66, -58), -.5), web=-3., f1=(-16, -8)), dict(x=13, lean=10, sq=.94, head=(4, 2, .16), eyes=.5, dj=(3., 1., .03), a1=((-57, -66), (-66, -54), .3), k=.3, a2=BASE['a2'], ajar=.6, knock=.7, web=2., f1=(-15, 0)), dict(x=9, lean=4, sq=.96, head=(2, 2, .04), eyes=.7, brow=.6, dj=(0., 1., 0.), knock=1., ajar=.4, k=.12, a1=((-57, -62), (-64, -47), 0.), web=1.2), dict(x=5, lean=1, sq=.98, head=(1, 1, 0.), brow=.8, eyes=.85, dj=(0., 0., 0.), knock=.6, ajar=.3, k=.05, web=-.8), None)
def hurt(i): return idle(0) if i == 6 else figure(**HT[i])
DT = steps(BASE, dict(HT[0]), dict(HT[1]), dict(x=11, lean=10, sq=.95, head=(3, 1, .16), eyes=.6, brow=-1., dj=(2., 0., .02), kh=0, floor=(-68., -46., .1), a1=((-58, -64), (-58, -50), .3), a2=((54, -60), (54, -40), 0.), ajar=.6, knock=1., web=2., f1=(-15, 0)), dict(x=8, lean=2, sq=.88, head=(1, 4, .02), eyes=.45, floor=(-78., -44., -.55), a1=((-54, -58), (-50, -40), .4), dj=(0., 0., 0.), web=-1.), dict(x=5, lean=-6, sq=.74, wide=1.05, head=(-1, 7, -.10), eyes=.55, floor=(-104., -32., -1.2), dabs=1, dr=(38., -61., -.06, 1.), a1=((-54, -52), (-52, -30), .2), a2=((50, -52), (46, -26), 0.), f1=(-19, 0), f2=(25, 0)), dict(sq=.68, lean=-8, head=(-2, 8, -.14), floor=(-122., -21., -1.56), dr=(37., -61., 0., 1.), eyes=.9, brow=-1., ajar=.9), dict(dr=(30., -62., -.18, 1.), sq=.66, head=(1, 6, .08), eyes=1.1, ajar=1.1),
    dict(x=0, dr=(2., -64., -.62, .95), df=1, sq=.60, lean=-10, wide=1.1, head=(-3, 9, -.1), ajar=.8), dict(x=-12, dr=(-14., -42., -1.12, .78), sq=.46, wide=1.18, head=(-22, 14, -.3), eyes=1.1, a1=((-62, -40), (-76, -22), -.4)), dict(x=-20, dr=(-18., -21., -1.55, .48), sq=.32, wide=1.22, lean=-8, head=(-41, 13, -.42), eyes=.5, a1=((-70, -30), (-96, -14), -1.4), ajar=.7, knock=0.), dict(dr=(-18., -19., -1.56, .42), eyes=.3, ajar=.4, knock=.5), dict(eyes=.12, knock=1.), dict(eyes=.0))
def death(i):
    f = figure(**DT[min(i, len(DT) - 1)])
    if i == 5: dust(f, CX - 122, GROUND - 1, 6, 40, .6, 4)
    if i in (9, 10, 11): dust(f, CX - 18, GROUND - 1, 13, 74 + 8 * (i - 9), (1.2, .9, .5)[i - 9], 6)
    f.gone = {11: .10, 12: .27, 13: .47, 14: .68, 15: .90, 16: 9}.get(i, 0); return f
CLIPS = dict(idle=(idle, 24), attack=(attack, 10), heavy=(heavy, 14), cast=(cast, 12), hurt=(hurt, 7), death=(death, 17)); STRIKES = dict(attack=[5], heavy=[8]); VOICE, HEAVY_VOICE, LIGHT, BITS = 'sentinel', 'colossus_hammer', VOID, BRONZE
