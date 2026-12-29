"""Rey de los Cuervos: he was put on a post to frighten them. He sat down on it, they brought him a crown, and nobody has eaten in peace since. Except them."""
import kit; CANVAS = (412, 226, 238, 204); kit.canvas(*CANVAS)
from kit import *
PLUME = ramp('070916', '131b38', '22335f', '3a5790', '7199c6', 'bfe0ee'); RAVEN = ramp('05060f', '10152a', '1e2947', '3b4d78', '86a3c6'); ROYAL = ramp('2a0716', '64122a', 'aa2835', 'e25a40', 'ffa468'); SACK = ramp('2c1a1c', '664636', 'a2784c', 'd2aa70', 'f4dea6'); WHEAT = ramp('46260f', '90601c', 'd29c30', 'f6d364', 'fffabf'); HUSK = ramp('10241e', '2b4e30', '5f843a', 'aec258'); SHEAR = ramp('181c2a', '475468', '8c9bac', 'd6e0e2', 'ffffff'); POST = ramp('1a1118', '42302e', '735745', 'a68a6a'); EYES = ramp('5c0d12', 'dc3a1c', 'ff9e3c', 'fff4b4')
PALETTE = PLUME + RAVEN + ROYAL + SACK + WHEAT + HUSK + SHEAR + POST
#  the mantle: its outline from the near shoulder, round behind him, to the far one (it is made of crows, so it takes any shape): folded, open like wings and up, open and down, shut in front
FOLD = ((12., -98.), (32., -91.), (47., -70.), (56., -44.), (59., -20.), (47., -10.), (28., -9.), (8., -10.), (-10., -12.), (-21., -27.), (-22., -52.), (-17., -78.), (-8., -96.))
UP = ((10., -98.), (34., -120.), (64., -142.), (82., -134.), (76., -106.), (58., -84.), (34., -62.), (6., -50.), (-22., -60.), (-46., -80.), (-66., -110.), (-52., -122.), (-16., -108.))
LOW = ((12., -98.), (38., -104.), (66., -92.), (80., -66.), (66., -52.), (46., -46.), (26., -40.), (4., -38.), (-16., -44.), (-36., -50.), (-56., -62.), (-44., -86.), (-14., -100.))
#  k: where he is, away from his perch, and his turn; head; beak: how open the shears are; legs: knee and foot, near and far; e, h, e2, h2: elbow and hand, near (the one that holds the sceptre) and far; cl: the mantle, on: whether he is wearing it; crown: how far it has jumped
#  c1, c2, c3: the crow on the bar, the one that eats the sceptre, the one that nests in the crown (what each is doing); flock: the ones in the air
BASE = dict(k=(0., 12., 0.), sq=1., head=(0., 0., 0.), beak=.12, eyes=.9, brow=0., n1=(-20., -68.), t1=(-32., -47.), n2=(-13., -62.), t2=(-12., -31.), e=(29., -80.), h=(37., -86.), grip=1., e2=(-22., -84.), h2=(-26., -75.), drum=0., cl=FOLD, on=1., ruff=0., crown=(0., 0., 0.), c1=(0., 0., 0.), c2=0., c3=0., post=0., cob=0., hang=1., flock=(), plumes=(), behind=0, shut=0., show=1, heap=0., fall=None, stars=0., t=0.)
def crow(f, x, y, s=1., look=-1, peck=0., wing=None, lo=0., r=0., eye=True):
    """One of his: sitting (peck: how low the head) or in the air (wing: from -1, down, to 1, up)."""
    c, z = math.cos(r), math.sin(r); q = lambda *L: [(x + s * -look * (u * c + v * z), y + s * (v * c - u * z)) + tuple(w) for u, v, *w in L]
    if wing is None:
        for u in (-1.5, 1.5): f.stroke(q((u, -4), (u - .6, 0)), POST[2], .5)
        f.form(q((4, -8), (12, -4.4), (15, -1, 1), (8, -2.6), (3, -4)), RAVEN, 2, lo - .12)
        f.form(q((-6, -9), (-2, -12.4), (4, -10.6), (8, -6), (5, -3), (-1, -2.6), (-6, -5)), RAVEN, 4, lo + .06); f.stroke(q((-1, -9), (4, -6.4), (8, -5)), RAVEN[3], .6); a, b = -6 - 2.6 * peck, -13 + 9 * peck
        f.orb(*q((a, b))[0], 3.7 * s, 3.4 * s, RAVEN, lo + .08); w = .9 * peck; f.form(q((a - 2.6, b - 1.6 + w), (a - 8.4, b + .6 + 4 * w), (a - 2.4, b + 1.6 + w)), WHEAT, 2, -.2)
    else:
        f.form(q((-1, -2), (6, -11 * wing - 4), (12, -17 * wing - 1, 1), (12, -11 * wing + 1), (15, -9 * wing + 2, 1), (12, -5 * wing + 2), (6, 1)), RAVEN, 3, lo - .12)
        f.form(q((5, -2), (14, -1.6), (17, 1.4, 1), (12, 1.8), (5, 2)), RAVEN, 2, lo - .1); f.form(q((-8, -1), (-3, -4), (4, -3), (8, 0), (3, 3), (-4, 3)), RAVEN, 4, lo + .06)
        a, b = -9, -1.6; f.orb(*q((a, b))[0], 3.5 * s, 3.2 * s, RAVEN, lo + .08); f.form(q((a - 2.4, b - 1.6), (a - 8.6, b + 1), (a - 2.4, b + 1.8)), WHEAT, 2, -.2)
        f.form(q((-4, -2), (-2, -13 * wing - 3), (3, -20 * wing - 2, 1), (5, -14 * wing), (9, -16 * wing + 1, 1), (9, -9 * wing + 1), (12, -9 * wing + 3, 1), (6, 1)), RAVEN, 3, lo + .08); f.stroke(q((-2, -2), (0, -11 * wing - 2), (3, -18 * wing - 2)), RAVEN[3], .6)
    if eye: e = q((a - .8, b - .6))[0]; f.glow(((np.abs(X - e[0]) < .8) & (np.abs(Y - e[1]) < .8)) * .8, EYES)
def figure(**kw):
    p = dict(BASE); p.update(kw); f = Fig(); G = lambda *L: [(CX + q[0], min(GROUND + .5, GROUND + q[1])) + tuple(q[2:]) for q in L]; kx, ky, kr = p['k']; sq = p['sq']; T0 = about((8, -64), kr); foot = -52.
    A = lambda *L: G(*[(lambda z: (z[0] + kx, foot + (z[1] - foot) * sq + ky) + tuple(z[2:]))(T0(q)) for q in L]); po = p['post']; B_ = about((4, 0), po); W_ = lambda *L: G(*[B_(q) for q in L])
    def feather(q, a, n, w, lo): c, s = math.cos(a), math.sin(a); z = lambda u, v: (q[0] + u * c - v * s, min(GROUND + .4, q[1] + u * s + v * c)); f.form([z(-3, -w), z(n * .6, -w), z(n, 0) + (1,), z(n * .6, w), z(-3, w)], PLUME, 3, lo); f.stroke([z(0, 0), z(n - 2, 0)], PLUME[0] if lo < 0 else PLUME[4], .5)
    if p['behind']: [crow(f, CX + x, GROUND + y, s, l, 0, w, .06, r) for x, y, s, l, w, r in p['flock']]
    # --- the mantle, that hangs behind the post
    on = p['on']; cl = p['cl']; C0 = (3., -76.)
    if on > .05 and p['show']:
        L = A(*cl); c0 = A(C0)[0]; g = p['hang']
        m = ring(L); f.part(m, PLUME, relief(m, 12) - .30)
        for z, n, lo in ((1., 32, -.30), (.84, 26, -.21), (.68, 20, -.13)):
            for k in [*range(1, n, 2), *range(2, n, 2)]:
                q = curve(L, k / n); a = math.atan2(q[1] - c0[1], q[0] - c0[0]); q = (c0[0] + (q[0] - c0[0]) * z, c0[1] + (q[1] - c0[1]) * z); ux, uy = math.cos(a) * (1 - .62 * g), math.sin(a) * (1 - .5 * g) + .75 * g; a = math.atan2(uy, ux) + .13 * math.sin(k * 2.3 + p['ruff']); feather((q[0] - 8 * math.cos(a), q[1] - 8 * math.sin(a)), a, 17 + 2.4 * (k % 3), 4., lo + .10 * (k % 2) + .12 * (math.cos(a) < 0))
        I = [((q[0] - c0[0]) * .62 + c0[0] - 6 * g, (q[1] - c0[1]) * (.62 + .26 * g) + c0[1]) for q in L]; n = f.form(I, ROYAL, 9, -.32, cut=m)
        for k in (2, 4, 6, 8, 10): q = I[k]; f.stroke([c0, ((q[0] + c0[0]) / 2 + 2, (q[1] + c0[1]) / 2 + 2), q], ROYAL[0], 1.2, n); f.stroke([(c0[0] + 3, c0[1]), ((q[0] + c0[0]) / 2 + 5, (q[1] + c0[1]) / 2 + 2), (q[0] + 2, q[1])], ROYAL[2], .7, n)
    # --- the post he was nailed to, and its bar: his throne
    f.form(G((-22, .5), (-14, -3), (-2, -6), (10, -6), (24, -3), (34, .5)), POST, 4, -.16, .3)
    for x, h, b in ((-17, 9, -2), (-12, 13, 1), (17, 12, 2), (22, 8, -1), (28, 6, 2)): f.limb(G((x, 0), (x + b * .4, -h * .6), (x + b, -h)), (.9, .8, .5), WHEAT, -.1, n=16)
    m = f.form(W_((-1, -1), (0, -30), (-.6, -52), (8.6, -52), (8, -30), (9.6, -1)), POST, 5, .05, .2)
    for a, b in (((2, -4), (3, -34)), ((6, -10), (5.4, -40)), ((2.6, -34), (3, -48))): f.stroke(W_(a, ((a[0] + b[0]) / 2 + .8, (a[1] + b[1]) / 2), b), POST[0], .6, m)
    b = f.form(W_((-53, -48.4), (-52, -42.4), (0, -39), (38, -36), (40, -41.6), (0, -45.4)), POST, 4, .12, .2); f.stroke(W_((-50, -45), (-10, -42.6), (30, -39)), POST[0], .6, b); f.orb(*W_((-26, -43.8))[0], 1.3, 1.2, POST, -.3); f.stroke(W_((32, -40.6), (39, -39)), POST[0], .7, b)
    for k in range(3): f.stroke(W_((-2 + k * 3, -47), (4 + k * 3, -37)), WHEAT[3 - k % 2], .9); f.stroke(W_((9 - k * 3, -47), (2 - k * 3, -37)), WHEAT[1], .8)
    # --- the sceptre stands on its own: a stake with the best corncob of the harvest
    c = p['cob']; S_ = about((42, 0), .03 + c); Z = lambda *L: G(*[S_(q) for q in L]); f.form(Z((40.4, 0), (40.6, -50), (40, -98), (43.6, -98), (43.6, -50), (44, 0)), POST, 2, .2); f.stroke(Z((41.4, -4), (41.4, -94)), POST[3], .5)
    f.form(Z((35.6, -96), (34.6, -107), (37, -118), (42, -124), (47, -118), (49.4, -107), (48, -96)), WHEAT, 5, .10); m = ring(Z((35.6, -96), (34.6, -107), (37, -118), (42, -124), (47, -118), (49.4, -107), (48, -96))); q = Z((42, -98))[0]; u, v = X - q[0], Y - q[1]; f.flat(m & ((v % 3.4 < .8) | ((u + (np.floor(v / 3.4) % 2) * 1.6) % 3.2 < .7)), WHEAT[1])
    for L in (((40, -92), (33, -98), (29, -107), (26, -112, 1), (27, -102), (33, -93)), ((43, -92), (50, -97), (54, -104), (59, -106, 1), (56, -97), (49, -91)), ((38, -91), (39, -100), (41, -106, 1), (45, -99), (46, -91), (42, -88))): f.form(Z(*L), HUSK, 3, .10); f.stroke(Z(L[0], ((L[0][0] + L[3 if len(L[3]) > 2 else 2][0]) / 2, (L[0][1] + L[3 if len(L[3]) > 2 else 2][1]) / 2 - 1), L[3 if len(L[3]) > 2 else 2][:2]), HUSK[1], .5)
    f.stroke(Z((38.6, -90), (45.6, -90)), ROYAL[3], 1.3)
    if p['c2'] > -5: q = Z((57, -99))[0]; crow(f, q[0], q[1], 1., -1, p['c2'], None, .05)
    if p['heap'] > .05:                                            # what he was: a sack, a waistcoat and an armful of straw
        z = p['heap']; f.form(G((-34 * z, .5), (-27 * z, -7 * z), (-12, -14 * z), (4, -16 * z), (18, -11 * z), (31 * z, -4 * z), (36 * z, .5)), WHEAT, 6, -.12, .3)
        for k in range(17): x = (-30 + k * 3.8) * z; b = 5 * math.sin(k * 2.7); h = (15 - .012 * (x / z) ** 2) * z; f.stroke(G((x, -h * .2), (x + b * .5, -h * .75), (x + b, -h - 3 * (k % 3))), WHEAT[(1, 3, 2, 4)[k % 4]], .6)
        f.form(G((-6, -3 * z), (-2, -17 * z), (12, -15 * z), (22, -9 * z), (20, -2), (6, -1)), HUSK, 4, 0.); f.form(G((-27, -2), (-28, -11 * z), (-19, -16 * z), (-9, -13 * z), (-7, -4), (-15, -1)), SACK, 4, 0., .2); q = G((-19, -9 * z))[0]; f.flat(np.hypot((X - q[0]) / 4.4, (Y - q[1]) / 2.6) < 1, SACK[0]); q = G((-11.6, -9 * z))[0]; f.orb(q[0], q[1], 2.4, 2.4, WHEAT, .1)
        f.form(G((-33, -5), (-40, -12 * z), (-52, -11 * z), (-60, -1, 1), (-50, -7 * z), (-40, -6)), SHEAR, 3, .05)
    # --- the king. Far limbs first
    def leg(n, t, lo):
        hp = (9, -66); a, k_, o = A(hp)[0], A(n)[0], A(t)[0]; d1 = math.atan2(k_[1] - a[1], k_[0] - a[0]); d2 = math.atan2(o[1] - k_[1], o[0] - k_[0]); v = lambda q, d, z, u=0.: (q[0] - math.sin(d) * z + math.cos(d) * u, q[1] + math.cos(d) * z + math.sin(d) * u)
        for j in (-1, 0, 1): f.limb([v(o, d2, j * 1.6, -5), v(o, d2, j * 2., 0), v(o, d2, j * 3.4, 3.6)], (1.1, 1., .6), WHEAT, lo, n=14)
        for j, z in ((-.9, 6.6), (-.2, 7.4), (.55, 6.4), (2.6, 4.6)): f.limb([o, (o[0] - z * .6 * math.cos(j), o[1] + 1 - 1.4 * abs(math.cos(j))), (o[0] - z * math.cos(j), min(GROUND, o[1] + 2.8 + z * .16 * math.sin(j)))], (1.7, 1.5, .7), POST, lo + .12, n=16)
        f.form([v(a, d1, -6.6), v(k_, d1, -5, -5), v(k_, (d1 + d2) / 2, -5, 1.4), v(k_, d2, 3.4 if math.sin(d2 - d1) < 0 else -3.4, 6), v(o, d2, 3.2 if math.sin(d2 - d1) < 0 else -3.2, -4), v(o, d2, -3.2 if math.sin(d2 - d1) < 0 else 3.2, -4), v(k_, d2, -4.4 if math.sin(d2 - d1) < 0 else 4.4, 6), v(a, d1, 6.4)], SACK, 6, lo, .22, 3); f.stroke([v(a, d1, -3, 8), v(k_, d1, -2, -6)], SACK[4] if lo > 0 else SACK[1], .6)
        q = v(k_, d1, 0, -1); f.slab([v(q, d1, -3.4, -3.4), v(q, d1, -3.6, 3.4), v(q, d1, 3.4, 3.2), v(q, d1, 3.2, -3.6)], ROYAL if lo > 0 else HUSK, .56 + lo); [f.stroke([v(q, d1, -4.2, u), v(q, d1, -2.6, u + .3)], SACK[4], .45) for u in (-2.4, 0, 2.4)]
    def arm(s0, e, h, lo, grip):
        a, b_, w = A(s0)[0], A(e)[0], A(h)[0]
        if grip: w = Z((41.6 + h[0] - 37, h[1] + 2))[0]
        d1 = math.atan2(b_[1] - a[1], b_[0] - a[0]); d2 = math.atan2(w[1] - b_[1], w[0] - b_[0]); v = lambda q, d, z, u=0.: (q[0] - math.sin(d) * z + math.cos(d) * u, q[1] + math.cos(d) * z + math.sin(d) * u); f.limb([b_, ((b_[0] + w[0]) / 2, (b_[1] + w[1]) / 2 + .6), w], (2.6, 2.2, 1.6), WHEAT, lo, n=24)
        for j in (-.5, -.15, .2, .55): f.stroke([v(b_, d2, j * 5, 1), v(w, d2, j * 3, -3)], WHEAT[1 if j > 0 else 4], .5)
        if grip:
            for j in range(4): f.limb([(w[0] + 2.4, w[1] - 4 + j * 2.6), (w[0] - .6, w[1] - 4.6 + j * 2.6), (w[0] - 3.4, w[1] - 3.4 + j * 2.6)], (1.1, 1.2, .8), POST, .2 + lo, n=14)
        else:
            for j, z in ((-.75, 9), (-.28, 12), (.14, 12.6), (.55, 11), (1.5, 6)): u = p['drum'] * math.sin(j * 5 + p['t'] * tau * 6) * .3; f.limb([w, (w[0] + z * .55 * math.cos(d2 + j * 1.2), w[1] + z * .55 * math.sin(d2 + j * 1.2)), (w[0] + z * math.cos(d2 + j * .6 + u + .2), w[1] + z * math.sin(d2 + j * .6 + u + .2))], (1.5, 1.2, .6), POST, .16 + lo, n=18)
        f.form([v(a, d1, -5.6, -3), v(a, d1, -7, 4), v(b_, d1, -5.6, -3), v(b_, d2, -6, 5) + (1,), v(b_, d2, -1, 3.6), v(b_, d2, 1, 7) + (1,), v(b_, d2, 4, 3), v(b_, d2, 7, 4) + (1,), v(b_, d1, 6, -4), v(a, d1, 6.4, 3)], ROYAL, 5, lo + .02); f.stroke([v(a, d1, 1, 2), v(b_, d1, .6, -1)], ROYAL[1], .9); f.stroke([v(a, d1, -3.4, 2), v(b_, d1, -3, -2)], ROYAL[3], .7)
    if p['show']:
        leg(p['n2'], p['t2'], -.18)
        # trunk: a waistcoat of corn husks over the straw
        f.form(A((17, -62), (21, -76), (18, -90), (8, -99), (-4, -98), (-11, -89), (-9, -76), (-3, -64), (7, -59)), HUSK, 9, .02, .1)
        for L in (((13, -96), (14, -80), (11, -62)), ((4, -98), (4, -80), (4, -62)), ((-5, -95), (-4, -80), (0, -65))): f.stroke(A(*L), HUSK[0], .9); f.stroke(A(*[(x + 1.6, y) for x, y in L]), HUSK[3], .5)
        for y in (-90, -82, -74): q = A((-7.6 + (y + 90) * .16, y))[0]; f.orb(q[0], q[1], 1.7, 1.7, WHEAT, .2)
        arm((-6, -92), p['e2'], p['h2'], -.06, False)
        leg(p['n1'], p['t1'], .06)
        arm((14, -93), p['e'], p['h'], .04, p['grip'] > .5)
    if on > .05 and p['show']:                                                   # the shoulders of the mantle: three rows of small feathers
        m = f.form(A((-15, -88), (-14, -97), (-2, -103), (12, -102), (24, -94), (28, -82), (22, -80), (16, -86), (6, -88), (-4, -84), (-10, -80)), PLUME, 7, .04); q = A((2, -112))[0]; d = np.hypot(X - q[0], Y - q[1]); an = np.arctan2(Y - q[1], X - q[0]); row = d / 6.2; sc = np.abs(((an * 5 + (np.floor(row) % 2) * .5) % 1) - .5) * 2; u = (row + .5 * sc ** 2) % 1; f.ink(m, PLUME, relief(m, 7) + .02 + .34 * (u - .5) - .16 * (sc > .84))
    if p['shut'] > .05 and p['show']:                              # he closes the mantle in front of him, and there is no king: there are crows
        z = p['shut']; L = A((-17, -97), (4, -101), (24, -94), (34, -74), (36, -52), (26, -36), (8, -29), (-10, -31), (-24 - 6 * z, -42), (-30 - 5 * z, -62), (-27 - 3 * z, -82)); c0 = A((2, -92))[0]; m = ring(L); lim = X > c0[0] + 34 - 78 * z; m &= lim; f.part(m, PLUME, relief(m, 12) - .2)
        for y, n, lo in ((1., 20, -.24), (.74, 16, -.17), (.48, 12, -.10)):
            for k in [*range(1, n, 2), *range(2, n, 2)]:
                q = curve(L[2:] , k / n); a = math.atan2(q[1] - c0[1], q[0] - c0[0]); q = (c0[0] + (q[0] - c0[0]) * y, c0[1] + (q[1] - c0[1]) * y); a = math.atan2(math.sin(a) * .5 + .75, math.cos(a) * .45)
                if q[0] > c0[0] + 34 - 78 * z: feather((q[0] - 8 * math.cos(a), q[1] - 8 * math.sin(a)), a, 16 + 2 * (k % 3), 4., lo + .10 * (k % 2) + .12 * (math.cos(a) < 0))
        for k, (x, y) in enumerate(((-18, -70), (-2, -58), (14, -66), (-12, -46), (20, -48), (2, -76))):
            if p['stars'] > .1: q = A((x, y))[0]; [f.glow(((np.abs(X - q[0] - u) < 1.1) & (np.abs(Y - q[1]) < .9)) * .9 * p['stars'], EYES) for u in (-2.4, 2.4)]
    if not p['show']: return props(f, p, crow, G, W_, None, feather)
    # ruff: ears of wheat instead of lace
    hx_, hy_, hr = p['head']; N = (-9 + hx_ * .4, -95 + hy_ * .4); rf = p['ruff']
    for k, (a, z) in enumerate(((-.62, 15), (3.5, 12), (-.22, 18), (3.05, 14), (.16, 19), (2.7, 15), (.55, 18), (2.3, 16), (.98, 17), (1.9, 16), (1.44, 17))):
        a += .05 * math.sin(rf + k * 1.7); c, s = math.cos(a), math.sin(a); L = A((N[0] + 4 * c, N[1] + 3 * s), (N[0] + z * .55 * c, N[1] + z * .52 * s), (N[0] + z * c, N[1] + z * .9 * s + 1)); m, q, d = f.limb(L, (1.4, 3., 1.), WHEAT, .08 - .02 * (k % 3), n=24); f.flat(m & ((q * 5.4 + np.abs(d) * .5) % 1 < .22), WHEAT[1]); e = L[2]; o = L[1]; f.stroke([e, (e[0] + (e[0] - o[0]) * .45, e[1] + (e[1] - o[1]) * .45)], WHEAT[3], .45)
    # --- head: a flour sack with a pair of shears through it
    T1 = about((-10, -97), hr, (hx_, hy_)); K = lambda *L: A(*[T1(q) for q in L]); j = p['beak']; hd = K((-16, -107))[0]
    for s, r in ((1, .30 * j + .10), (-1, -.30 * j - .14)):          # the handles come out of the nape
        R_ = about((-18, -101), -r); f.limb(K(*[R_(q) for q in ((-14, -101), (-2, -101.4 - .6 * s), (4, -102 - 2 * s))]), (1.4, 1.3, 1.3), SHEAR, -.1, n=16); q = K(R_((8, -102 - 3.4 * s)))[0]; d = np.hypot((X - q[0]) / 5., (Y - q[1]) / 3.6); f.part((d < 1), ROYAL, .56 - .3 * (Y - q[1]) / 5); f.flat((d < .48), PLUME[0])
    if True:
        h = f.form(K((-3, -100), (-3, -112), (-9, -121), (-19, -122), (-28, -120), (-31, -110), (-29, -98), (-20, -93), (-10, -92)), SACK, 9, .06, .22, 5)
        for L in (((-6, -98), (-8, -106), (-5, -113)), ((-10, -94), (-13, -98), (-19, -97)), ((-20, -119), (-18, -114), (-20, -111))): f.stroke(K(*L), SACK[1], .7, h)
        for k in range(4): q = K((-4.6 - .5 * k, -99 - k * 3.6))[0]; f.stroke([(q[0] - 2, q[1] - .6), (q[0] + 1.6, q[1] + .6)], SACK[0], .5, h)
        f.stroke(K((-13, -92.6), (-7, -93.4), (-1, -97)), ROYAL[2], 1.4)                      # the ribbon that closes it
        # one eye is a button; the other is worse
        q = K((-26.4, -113))[0]; f.orb(q[0], q[1], 3., 3.4, WHEAT, -.02); f.stroke([(q[0] - 1.4, q[1] - 1.6), (q[0] + 1.2, q[1] + 1.6)], WHEAT[0], .5); f.stroke([(q[0] + 1.2, q[1] - 1.6), (q[0] - 1.4, q[1] + 1.6)], WHEAT[0], .5)
        q = K((-13.6, -111))[0]; f.flat((np.hypot((X - q[0]) / 6, (Y - q[1]) / 5.4) < 1) & h, SACK[1]); f.flat((np.hypot((X - q[0]) / 5, (Y - q[1]) / 4.6) < 1) & h, SACK[0])
        if p['eyes'] > .08: f.eye(q[0], q[1] + .6, 3.7, 3.4, EYES, p['eyes'], -.5 - .3 * p['brow'] + hr + kr, SACK[0], look=(-1.4, .4), cut=h)
        br = 1.6 * p['brow']; f.stroke(K((-20.6, -112.6 + br), (-14, -117), (-7, -116.4 - br * .4)), SACK[0], 1.1, h); f.stroke(K((-30.6, -117.6), (-23, -115.4 + br * .6)), SACK[0], 1., h)
    # the beak: two blades and a bolt
    for s, pts in ((-1, ((-19, -97), (-30, -95), (-41, -90), (-50, -81, 1), (-47, -91), (-38, -98.6), (-25, -101.6))), (1, ((-19, -102), (-31, -102.6), (-42, -96.4), (-53, -83.6, 1), (-52, -95), (-44, -104), (-33, -108), (-21, -106)))):
        R_ = about((-23, -101), .52 * j * s); m = f.form(K(*[R_(q) for q in pts]), SHEAR, 3, .10 if s > 0 else -.14); f.stroke(K(*[R_(q) for q in (((-31, -101.8), (-41, -97), (-51, -86)) if s > 0 else ((-30, -99.6), (-39, -96), (-47, -87)))]), SHEAR[4] if s > 0 else SHEAR[1], .6, m)
    q = K((-23.4, -101.4))[0]; f.orb(q[0], q[1], 2.1, 2.1, SHEAR, -.24); f.flat((np.abs(X - q[0]) < .7) & (np.abs(Y - q[1]) < .7), SHEAR[4])
    return props(f, p, crow, G, W_, K, feather)
def props(f, p, crow, G, W_, K, feather):
    """The crown, that is somebody's nest, and everything that flies or waits."""
    if p['c1'][2] > -5: q = W_((-45 + p['c1'][0], -47.8))[0]; crow(f, q[0], q[1] - p['c1'][1], 1.05, -1 if p['c1'][2] < 1.5 else 1, p['c1'][2] % 1.5, None, .08)
    cx_, cy_, cr = p['crown']; T3 = about((-16, -119), *((p['fall'][2], (p['fall'][0] + 16, p['fall'][1] + 119)) if p['fall'] else ())); T2 = about((-16, -119), cr - .10, (cx_ + .5, cy_ - 5)); V = lambda *L: K(*[T2(q) for q in L]) if p['fall'] is None else G(*[T3(q) for q in L])
    f.form(V((-28, -118), (-27, -127), (-5, -127), (-4, -118)), WHEAT, 3, -.3); [f.stroke(V((x, -124), (x + b_ * .5, -128), (x + b_, -131 - (k % 2) * 1.4)), WHEAT[1 + k % 3], .6) for k, (x, b_) in enumerate(((-24, -3), (-21, -1), (-10, 2), (-7, 3), (-18, 2)))]
    if p['c3'] > -5: q = V((-15, -122.6 - 4 * p['c3']))[0]; f.orb(q[0], q[1], 4.6, 5., RAVEN, .08); f.form([(q[0] - 3.4, q[1] - 2.4), (q[0] - 10, q[1] - .4), (q[0] - 3.2, q[1] + 1)], WHEAT, 2, -.2); f.glow(((np.abs(X - q[0] + 1.6) < .9) & (np.abs(Y - q[1] + 1.4) < .9)) * .8, EYES)
    f.form(V((-30, -114.6), (-31, -120), (-33, -130, 1), (-26.6, -122.4), (-24, -127), (-21.6, -122), (-16, -132, 1), (-11.4, -122), (-8.6, -127), (-6, -122.4), (.6, -130, 1), (-1, -120), (-2, -114.6), (-16, -111.6)), WHEAT, 4, .08); f.stroke(V((-30, -117.4), (-16, -114.6), (-2, -117.4)), WHEAT[1], .8); f.stroke(V((-29, -119.4), (-16, -117), (-3, -119.4)), WHEAT[4], .5)
    for x, y, r_ in ((-24, -117.6, ROYAL), (-16, -116.6, HUSK), (-8, -117.6, ROYAL)): q = V((x, y))[0]; f.orb(q[0], q[1], 1.6, 1.7, r_, .22)
    if not p['behind']: [crow(f, CX + x, GROUND + y, s, l, 0, w, .06, r) for x, y, s, l, w, r in p['flock']]
    for x, y, a in p['plumes']: q = (CX + x, min(GROUND - 1, GROUND + y)); feather(q, a if y < -2 else 0., 9, 2.2, .1)
    f.p = p; return f
def ruffle(cl, a, b=0.): return tuple((x + a * math.sin(n * .9) + (x - 3) * b, y + .7 * a * math.cos(n * 1.3) + b * 20 * (n % 2)) for n, (x, y) in enumerate(cl))
def idle(i):
    t, b, l, l2, l3 = sway(i); tilt = {8: .5, 9: 1., 10: 1., 11: 1., 12: 1., 13: 1., 14: .4, 17: -.4, 18: -.6, 19: -.6, 20: -.3}.get(i, 0.); pk = {3: .6, 4: 1., 5: .5, 6: 1., 7: .4, 16: .7, 17: 1., 18: .4}.get(i, 0.); hop = {12: 2., 13: 5., 14: 3.}.get(i, 0.)          # he moves his head as they do: all at once
    return figure(t=t, k=(.5 * l, 12 - .5 * b, .012 * l), sq=1 + .010 * b, head=(-1.4 * abs(tilt), .8 * abs(tilt) - .4 * b, .20 * tilt), beak={10: .7, 11: .1, 12: .75, 13: .2}.get(i, .12 + .04 * b), eyes={21: .35, 22: .08, 23: .45}.get(i, .9), n1=(-20 + .3 * l, -68 - .5 * l), t1=(-32 - 2.6 * l2, -47 - 1.2 * l2), t2=(-12 + .8 * l3, -31), e2=(-22, -84 - .5 * b), h2=(-26, -75 - .4 * b), drum=1. if 1 < i < 9 else .25, cl=ruffle(FOLD, 1.2 * l2, .012 * l3), ruff=tau * t, crown=(0, 0, .02 * l2), c1=(-1.5 * hop / 5, hop, 0. if i < 15 or i > 19 else 1.5), c2=pk, c3={2: .35, 3: .7, 4: .7, 5: .4, 18: .5, 19: .9, 20: .8, 21: .3}.get(i, 0.), cob=.012 * (pk > .8) - .004 * l)
ON = dict(n1=(-16., -82.), t1=(-9., -61.), n2=(-2., -80.), t2=(9., -61.))          # squatting on the bar, as they do
AT = steps(BASE, None, dict(k=(3, 13, .10), sq=.96, head=(1, 1, .10), beak=.35, brow=.6, e2=(-20, -88), h2=(-29, -84), t1=(-28, -47), cl=ruffle(mix(FOLD, UP, .14), 2), hang=.85, c2=1.), dict(ON, k=(7, 13, .18), sq=.92, head=(3, 2, .12), beak=.6, brow=1., grip=0., e=(30, -90), h=(43, -104), e2=(-20, -96), h2=(-33, -106), cl=mix(FOLD, UP, .5), hang=.45, ruff=1., crown=(0, -1, .06), c2=.2, post=.008), dict(k=(11, 14, .27), sq=.86, head=(5, 3, .16), beak=.95, eyes=1.05, brow=1.2, cl=mix(FOLD, UP, .86), hang=.12, h=(46, -112), h2=(-36, -112), ruff=2., c2=1., post=.02, c1=(0, 0, 1.5)),
    dict(k=(-42, -14, -.55), sq=1.06, head=(-4, 0, .22), beak=1.15, eyes=1.1, n1=(8, -46), t1=(20, -30), n2=(17, -50), t2=(32, -38), e=(30, -102), h=(44, -112), e2=(-18, -100), h2=(-32, -110), cl=UP, hang=0., ruff=3., crown=(2, -3, .16), c1=(2, 6, 0), c2=.1, post=.035, cob=.02, c3=.5), dict(k=(-66, 12, -.92), sq=1., head=(-3, 1, .50), beak=0., n1=(10, -50), t1=(27, -42), n2=(18, -55), t2=(36, -52), e=(30, -96), h=(42, -86), e2=(-18, -102), h2=(-34, -98), cl=mix(UP, LOW, .55), ruff=4.2, crown=(-1, 0, -.10), c1=(-1, 0, 1.5), c2=1., post=-.02, cob=-.01, c3=-10, plumes=((-70, -88, 1.), (-24, -96, 2.2), (-104, -72, .3))), dict(k=(-64, 14, -.88), beak=.06, cl=LOW, ruff=5., c2=0., post=.01, cob=0., crown=(0, 0, 0), plumes=((-76, -66, 1.4), (-18, -76, 2.6), (-112, -50, .8))),
    dict(k=(-38, -6, -.34), sq=1.02, head=(-1, 0, .16), beak=.4, brow=.6, eyes=.9, n1=(-6, -54), t1=(-2, -34), n2=(8, -52), t2=(14, -34), cl=ruffle(UP, 2), ruff=6., c1=(0, 0, 1.5), c2=1., post=0., c3=.2, plumes=((-80, -38, 1.9), (-12, -52, 3.), (-118, -26, 1.2))), dict(ON, k=(-5, 11, .04), sq=.92, head=(0, 2, .02), beak=.2, brow=.2, e=(28, -86), h=(42, -92), e2=(-20, -90), h2=(-32, -92), cl=mix(FOLD, UP, .5), hang=.5, ruff=7., c2=.2, post=-.012, c3=0., c1=(0, 0, 0), plumes=((-84, -12, 2.4), (-8, -26, 3.4))), dict(k=(0, 12.6, .02), sq=.97, head=(0, 1, 0), beak=.12, brow=0., n1=BASE['n1'], t1=(-33, -46), n2=BASE['n2'], t2=BASE['t2'], grip=1., e=BASE['e'], h=BASE['h'], e2=(-22, -85), h2=(-27, -78), cl=ruffle(mix(FOLD, UP, .1), 2), hang=.9, post=0., c2=.8, plumes=((-86, -1, 2.4), (-6, -5, 3.4))))
def caw(f, x, y, k, n=3):                                           # not a wave: a saw
    for j in range(n):
        an = np.arctan2(Y - y, X - x); d = np.hypot(X - x, Y - y); R = 15 + 15 * j + 15 * k; saw = np.abs(((an * 22 / tau + j * .5) % 1) - .5) * 9; f.glow(np.where((np.abs(d - R - saw) < 1.6) & (np.cos(an - 2.95) > .58 + .05 * j), (1. - .24 * j) * (1 - .35 * k), 0) * (~f.solid), EYES)
def behind(f, *a, **k):                                             # the trail of a blow, never over whoever gives it
    l, m = f.light.copy(), f.lit.copy(); sweep(f, *a, **k); s = f.solid; f.light[s] = l[s]; f.lit[s] = m[s]
def attack(i):
    f = idle(0) if i == 0 else figure(**{**AT[i], 't': i / 10})
    if i == 4: [behind(f, CX - 20, GROUND - 30, 104 - 9 * k, 5.6, 4.2, 4, .8) for k in range(2)]
    if i == 5: f.glow(blast(CX - 146, GROUND - 34, 17, 1.05, 3, .8) * (~f.solid), EYES); [f.glow(tube([(CX - 92 + 9 * k, GROUND - 100 + 5 * k), (CX - 112 + 7 * k, GROUND - 78 + 4 * k), (CX - 128 + 6 * k, GROUND - 52 + 3 * k)], (.3, 1.2, 1.6), 24)[0] * (.9 - .2 * k) * (~f.solid), STEELARC) for k in range(3)]; sparks(f, [(CX - 146 + 25 * math.cos(k * .9), GROUND - 34 + 21 * math.sin(k * .9), 1.2) for k in range(7)], EYES)
    if i == 6: sparks(f, [(CX - 146 + 35 * math.cos(k * .9 + .3), GROUND - 32 + 27 * math.sin(k * .9 + .3), .8) for k in range(7)], EYES)
    return f
def court(i, n=5): return tuple((4 + 74 * math.cos(tau * j / n + i * .55), -130 + 22 * math.sin(tau * j / n + i * .55), .9, -1 if math.sin(tau * j / n + i * .55) > 0 else 1, math.sin(i * 2.6 + j * 2), 0.) for j in range(n))
CT = steps(BASE, None, dict(k=(1, 13, .04), sq=.97, head=(1, 1, .10), beak=.05, eyes=.5, cl=ruffle(mix(FOLD, UP, .12), 2), hang=.9, shut=.3), dict(sq=.94, head=(2, 3, .06), eyes=.45, shut=.75, cl=FOLD, hang=1., crown=(0, 1, 0), c3=.3), dict(sq=.91, k=(1, 13, 0), head=(1, 6, -.10), eyes=.35, shut=1., stars=.5, ruff=1., c1=(0, 0, 1.5)), dict(sq=.89, head=(1, 8, -.14), stars=1.1, eyes=.7, ruff=2.),
    dict(ON, k=(3, 5, .06), sq=1.08, head=(1, -3, .30), beak=1.3, eyes=1.15, brow=-.4, shut=0., stars=0., cl=UP, hang=0., grip=0., e=(30, -98), h=(44, -110), e2=(-20, -99), h2=(-36, -110), crown=(1, -6, .14), c3=1., c1=(0, 7, 0), ruff=3.), dict(head=(1, -3, .26), beak=1.1, cl=ruffle(UP, 3), crown=(0, -2, .06), ruff=4., c1=(0, 0, 0)), dict(head=(1, -3, .32), beak=1.35, cl=ruffle(UP, -3), c1=(0, 5, 0), ruff=5.), dict(sq=1.04, head=(1, -1, .2), beak=.7, cl=mix(UP, FOLD, .2), hang=.2, c1=(0, 0, 0), ruff=6.), dict(k=(2, 9, .04), sq=1., head=(0, 0, .08), beak=.3, brow=0., cl=mix(UP, FOLD, .6), hang=.6, c3=.5, eyes=1., crown=(0, 0, 0), h=(42, -98), h2=(-32, -96)), dict(k=(0, 12.6, .02), sq=.98, head=(0, 1, .02), beak=.14, n1=BASE['n1'], t1=(-30, -46), n2=BASE['n2'], t2=BASE['t2'], grip=1., e=BASE['e'], h=BASE['h'], e2=(-22, -85), h2=(-27, -78), cl=ruffle(mix(FOLD, UP, .1), 2), hang=.95, c3=.2, eyes=.9), None)
def cast(i):
    if i in (0, 11): return idle(0)
    f = figure(**{**CT[i], 't': i / 12, 'c2': i % 2 * .9, 'behind': 1, 'flock': court(i - 5) if 5 <= i <= 8 else ()})
    if 5 <= i <= 8: caw(f, CX - 48, GROUND - 100, (i - 5) * .33)
    return f
BARE = dict(on=0., e=(22., -78.), h=(-2., -78.), e2=(-19., -80.), h2=(4., -84.))
HV = steps(BASE, None, dict(ON, k=(3, 13, .08), sq=.95, head=(1, 2, .04), beak=.2, brow=.8, grip=0., e=(28, -84), h=(38, -94), e2=(-21, -90), h2=(-31, -92), cl=mix(FOLD, UP, .25), hang=.7), dict(k=(4, 14, .10), sq=.86, head=(1, 4, -.06), beak=.1, eyes=.5, brow=1.1, cl=mix(FOLD, UP, .1), hang=.9, stars=.6, c1=(0, 0, 1.5)), dict(k=(2, -5, .04), sq=1.06, n1=(-10, -62), t1=(-6, -44), n2=(12, -62), t2=(14, -44), head=(1, -2, .24), beak=1.2, eyes=1.1, brow=.6, cl=UP, hang=0., e=(31, -102), h=(43, -118), e2=(-21, -102), h2=(-35, -118), crown=(0, -5, .10), c3=.9, ruff=1.), dict(sq=1.09, head=(1, -3, .30), beak=1.4, cl=ruffle(UP, 4, .06), crown=(0, -1, .05), ruff=2., c1=(0, 0, 0)),
    dict(k=(12, -2, .30), sq=1., head=(4, 0, .10), beak=.6, brow=1.2, cl=tuple((x + 16, y + 6) for x, y in ruffle(UP, -3)), e=(33, -96), h=(48, -100), e2=(-14, -106), h2=(-20, -122), ruff=3., crown=(0, 0, 0)), dict(k=(-12, 1, -.34), sq=1.02, head=(-3, 0, .12), beak=1.2, cl=tuple((x - 10 - .25 * max(0, x), y + 8) for x, y in LOW), e=(14, -78), h=(-10, -88), e2=(-26, -94), h2=(-46, -92), t1=(-2, -46), t2=(18, -44), ruff=4., c3=-10, crown=(-2, 0, -.08)), dict(on=0., k=(-13, 3, -.36), e=(8, -80), h=(-20, -86), e2=(-26, -92), h2=(-46, -88), beak=1.3, ruff=5.), dict(k=(-11, 4, -.30), beak=1.1, eyes=1.1, ruff=5.6),
    dict(ON, k=(-3, 10, -.06), sq=.95, head=(0, 2, -.30), beak=.3, brow=-.8, eyes=1.15, e=(24, -84), h=(24, -70), e2=(-22, -88), h2=(-30, -76), crown=(0, 0, 0), ruff=6., c1=(0, 0, 1.5)), dict(BARE, k=(1, 12, .06), sq=.90, head=(3, 3, .16), beak=.1, eyes=1.2, brow=-1.), dict(BARE, k=(1, 11, .03), sq=.93, head=(1, 2, .30), beak=.2, on=1., cl=mix(UP, FOLD, .35), hang=.35, c3=.5), dict(k=(0, 12, 0), sq=.97, head=(0, 1, .10), beak=.15, eyes=.8, brow=0., cl=mix(UP, FOLD, .75), hang=.75, e=(27, -80), h=(32, -78), e2=(-22, -86), h2=(-28, -80), c1=(0, 0, 0)), dict(k=(0, 12.4, 0), sq=.99, head=(0, 0, .02), n1=BASE['n1'], t1=(-31, -47), n2=BASE['n2'], t2=BASE['t2'], grip=1., e=BASE['e'], h=BASE['h'], e2=BASE['e2'], h2=(-26, -76), cl=ruffle(mix(UP, FOLD, .93), 2), hang=.95, c3=0., eyes=.9))
def flight(i, n=10):                                              # the mantle goes, bites and comes home
    out = []
    for j in range(n):
        d = .055 * j; q = (i - 5.4) / 5.6 - d * .5; y0 = -70 - 8 * (j % 5) + 5 * (j % 3)
        if not 0 < q < 1: continue
        if q < .42: u = q / .42; x, y, l, r = -16 - 142 * u ** .9, y0 + (22 + 3 * (j % 4)) * u - 18 * math.sin(math.pi * u), -1, .1 - .35 * u
        else: u = (q - .42) / .58; x, y, l, r = -158 + 178 * u + 10 * math.sin(math.pi * u), y0 + 24 - 88 * math.sin(math.pi * min(1, u * .92)) , 1, .4 * (u < .5)
        out.append((x, y, .95 + .1 * (j % 3), l, math.sin(i * 2.3 + j * 1.9), r))
    return tuple(out)
def heavy(i):
    f = idle(0) if i == 0 else figure(**{**HV[i], 't': i / 14, 'c2': i % 2 * .9, 'flock': flight(i), 'plumes': tuple((-160 + (k * 37) % 61 + (3 - k) * (i - 8), min(-1, -46 - (k * 23) % 34 + (i - 8) * (8 + (k * 5) % 9)), k + .5 * i) for k in range(6)) if 8 <= i <= 12 else ()})
    if i in (3, 4): caw(f, CX - 46, GROUND - 124, .5 * (i - 3))
    if i in (2, 3, 4, 5): L = [(x * .84 + .5, y * .84 - 12.) for x, y in HV[i]['cl']]; [sparks(f, [(CX + HV[i]['k'][0] + x - 2, GROUND + y + HV[i]['k'][1], 1.2), (CX + HV[i]['k'][0] + x + 2, GROUND + y + HV[i]['k'][1], 1.2)], EYES) for x, y in L[1:12]]          # it was never a mantle
    if i == 6: behind(f, CX - 10, GROUND - 66, 92, 5.0, 3.0, 15, .9)
    if i in (7, 8, 9, 10):
        for k, (x, y, r) in enumerate(((-140, -62, 15), (-158, -40, 19), (-134, -30, 15), (-150, -54, 13))):
            if k == i - 7: f.glow(blast(CX + x, GROUND + y, r * 1.25, 1.1, 3 + k, .85) * (~f.solid), EYES)
            if k == i - 8: f.glow(blast(CX + x, GROUND + y, r * 1.1, .42, 6 + k, .85) * (~f.solid), EYES)
    return f
HT = steps(BASE, dict(k=(9, 11, .32), sq=.97, head=(4, -1, .34), beak=.9, eyes=.2, brow=-1., n1=(-22, -78), t1=(-38, -70), n2=(-14, -68), t2=(-26, -44), e2=(-22, -98), h2=(-36, -106), cl=mix(FOLD, UP, .3), hang=.7, crown=(3, -8, .34), c3=1., c1=(-2, 6, 0), cob=.05, post=.02, plumes=((-30, -112, 1.), (-44, -84, 2.)), ruff=1.), dict(k=(14, 11, .44), head=(6, -1, .44), t1=(-40, -80), h2=(-34, -114), cl=mix(FOLD, UP, .42), hang=.55, crown=(6, -13, .55), c1=(-5, 11, 0), cob=.08, post=.03, plumes=((-38, -120, 1.6), (-54, -82, 2.6), (30, -120, .5)), ruff=2.), dict(k=(9, 12, .20), sq=.95, head=(2, 2, .10), beak=.5, eyes=.5, n1=(-21, -72), t1=(-35, -56), t2=(-16, -34), h2=(-33, -94), cl=mix(FOLD, UP, .2), hang=.8, crown=(2, -3, .22), c1=(-4, 3, 0), cob=.02, post=0., plumes=((-44, -94, 2.2), (-60, -56, 3.), (36, -100, 1.)), c3=.6, ruff=3.), dict(k=(4, 12.5, .06), sq=.97, head=(0, 1, .02), beak=.15, eyes=.8, brow=.8, n1=BASE['n1'], t1=(-30, -46), t2=BASE['t2'], e2=(-22, -86), h2=(-28, -80), cl=ruffle(mix(FOLD, UP, .08), 2), hang=.9, crown=(0, 0, .16), c1=(-2, 0, 0), cob=0., plumes=((-48, -60, 2.8), (-64, -26, 3.4), (40, -70, 1.5)), c3=.3, ruff=4.), dict(k=(2, 12, .02), sq=.99, brow=1., crown=(0, 0, .10), t1=(-34, -47), plumes=((-50, -26, 3.2), (-66, -1, 3.4), (42, -36, 2.)), c1=(0, 0, 0), cl=FOLD, hang=1., c3=0.), dict(k=(1, 12, 0), sq=1., brow=.4, crown=(0, 0, .04), t1=BASE['t1'], h2=BASE['h2'], plumes=((-52, -1, 3.2), (-66, -1, 3.4), (44, -3, 2.5)), ruff=5.), None)
def hurt(i): return idle(0) if i == 6 else figure(**{**HT[i], 't': i / 7})
DT = steps(BASE, dict(HT[0]), dict(HT[1]), dict(k=(8, 11, .18), sq=1., head=(2, 0, .16), beak=1.2, eyes=1.15, brow=-1., cl=mix(FOLD, UP, .5), hang=.4, crown=(1, -2, .20), n1=(-21, -70), t1=(-35, -54), c1=(0, 0, 1.5), cob=.02, post=0., e2=(-22, -94), h2=(-36, -102), c3=.8, stars=1., ruff=3.), dict(k=(5, 11, .06), cl=UP, hang=0., head=(0, -1, .06), beak=.9, crown=(0, 0, .1), cob=0., ruff=4.), dict(on=0., k=(4, 11, .02), sq=.97, head=(0, 1, -.16), beak=.5, grip=0., e=(26, -84), h=(38, -78), e2=(-22, -86), h2=(-34, -80), c3=-10, crown=(-1, 0, -.12), t1=(-32, -48), ruff=5.), dict(sq=.84, k=(2, 12, -.10), head=(-2, 5, -.42), beak=.3, eyes=.7, crown=(-4, -3, -.42), e=(24, -74), h=(28, -60), e2=(-22, -78), h2=(-28, -64), heap=.25, t1=(-28, -45)), dict(sq=.66, k=(0, 14, -.22), head=(-4, 10, -.75), eyes=.4, beak=.2, fall=(-34, -92, -.9), heap=.5, h=(24, -52), h2=(-27, -56)), dict(sq=.44, k=(-3, 22, -.34), head=(-6, 14, -1.), eyes=.12, fall=(-44, -80, -1.6), heap=.78, c1=(0, 0, 0), n1=(-18, -62), t1=(-22, -46)), dict(show=0, heap=1.08, fall=(-46, -62, -.5), c1=(0, -2, 0)), dict(heap=1., fall=(-49, -62, .02), c1=(0, 0, 0)), dict(fall=(-49, -61.4, -.06)))
def leave(i, n=9): return tuple((3 + (18 + 13 * (j % 4)) * (i - 4) * (1 if j % 2 else -1) * .52, -84 - (9 + 3 * (j % 3)) * (i - 4) - 6 * (j % 5), 1. - .09 * (i - 4), 1 if j % 2 else -1, math.sin(i * 2.4 + j * 2), .5 if j % 2 == 0 else -.5) for j in range(n)) if 5 <= i <= 9 else ()
def death(i):
    f = figure(**{**DT[min(i, len(DT) - 1)], 't': i / 17, 'c2': (i % 2) * .9 if i > 1 else 0., 'flock': leave(i), **({'plumes': tuple((-52 + (k * 53) % 107 + 3 * math.sin(i + k), min(-1, -104 - (k * 31) % 26 + (i - 4) * (12 + (k * 7) % 11)), k + .4 * i) for k in range(7))} if i > 4 else {})})
    if i in (3, 4): L = [(x * .84 + .5, y * .84 - 12.) for x, y in DT[i]['cl']]; [sparks(f, [(CX + DT[i]['k'][0] + x - 2, GROUND + y + 11, 1.2), (CX + DT[i]['k'][0] + x + 2, GROUND + y + 11, 1.2)], EYES) for x, y in L[1:12]]
    if i in (8, 9, 10): dust(f, CX, GROUND - 1, 8, 32, 1. - .3 * (i - 8), 4)
    f.gone = {11: .10, 12: .27, 13: .47, 14: .68, 15: .90, 16: 9}.get(i, 0); return f
CLIPS = dict(idle=(idle, 24), attack=(attack, 10), cast=(cast, 12), heavy=(heavy, 14), hurt=(hurt, 7), death=(death, 17)); STRIKES = dict(attack=[5], heavy=[8]); VOICE, HEAVY_VOICE, LIGHT, BITS = 'crow', 'crow_gouge', EYES, PLUME
