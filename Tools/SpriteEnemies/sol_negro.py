"""El Sol Negro: he went out long ago. He still dresses as the king of the sky, leans on the match that did not work, and holds up a smile of brass."""
import kit; CANVAS = (360, 210, 214, 188); kit.canvas(*CANVAS)
from kit import *
COAL = ramp('07060e', '14111f', '252134', '3b3550', '5b5274', '8f86a8'); GOLD = ramp('3a1a10', '7a4416', 'c48420', 'f2c040', 'ffea98', 'fffbe2'); ROYAL = ramp('0a1030', '16245c', '27418f', '4468bc', '7c9cde'); ERMINE = ramp('3c3a5c', '7a7a9c', 'b8b8cc', 'e8e6ea', 'ffffff'); HEEL = ramp('4a0a1c', 'a01c2c', 'e8483c', 'ff9470'); PINE = ramp('3a2018', '7a4e30', 'b98a54', 'e8c48a'); SOOT = ramp('16131f', '2a2538', '423b54', '625a76')
CORONA = ramp('3a2a8c', '7a5ce0', 'b4a4ff', 'e6e4ff', 'ffffff')
PALETTE = COAL + GOLD + ROYAL + ERMINE + HEEL + PINE + SOOT
R0 = 37.
#  the metal rays that somebody nailed to his back: angle, length, wavy or not, how it has bent (one is snapped)
RAYS = ((-3.30, 19, 1, .10), (-2.86, 26, 0, 0.), (-2.42, 24, 1, 0.), (-1.98, 30, 0, .0), (-1.54, 26, 1, 0.), (-1.10, 30, 0, .02), (-.66, 24, 1, .0), (-.24, 13, 2, 0.))
#  ball: where the globe is and how it has turned; k, sq: its size, how squashed; m: the brass mask (x, y, turn); ma: elbow of the arm that holds it; c, ce: the hand on the match and its elbow; tip: where the match stands; fl, fr: the shoes; kl, kr: the knees
BASE = dict(x=0., y=0., lean=0., sq=1., ball=(2., -86., 0.), k=1., bq=1., lid=.52, brow=0., look=(-1.4, .4), jaw=0., m=(-64., -99., -.14), ma=(-46., -66.), c=(59., -58.), ce=(47., -73.), tip=(65., -1.), fl=(-28., 0., 0.), fr=(16., 0., 0.), kl=(-19., -30.), kr=(12., -28.), hem=0., t=0., cor=.85, wind=.5, heat=.3, dark=0., crack=0., smirk=0., smoke=1., grin=1., rays=1., cape=1.)


def corona(f, x, y, R, t, k, wind, heat):
    """What is left of the light: a cold fringe, tallest where the wind carries it."""
    if k <= .02: return
    d = np.hypot(X - x, Y - y); an = np.arctan2(Y - y, X - x); s = (d - R) / 26.; hot = np.zeros((H, W)); a = math.sin(tau * t), math.cos(tau * t)
    for n, amp, sh, sd in ((15, 1., .55, 2), (22, .62, -.34, 9)):
        q = (an / tau) * n + sh * s * 1.5 + .28 * np.sin(s * 5 - tau * t + an * 2); j = np.floor(q); lob = np.abs(q - j - .5) * 2; L = noise(np.cos(j * tau / n) * 2.3 + 9 + .55 * a[0], np.sin(j * tau / n) * 2.3 + 9 + .55 * a[1], sd)
        up = .55 - .45 * np.sin(j * tau / n) + wind * .55 * np.cos(j * tau / n); g = np.maximum(3., (7 + 40 * L) * amp * k * np.clip(up, .12, 1.7)); z = (d - R) / g; hot = np.maximum(hot, np.where((z > -.6) & (lob < 1.08 - z * .98), (1.08 - z * .74) * (1 - .35 * lob) * (.55 + .5 * heat), 0))
    f.glow(np.where(d > R - 5, np.maximum(hot, np.clip(1.15 - np.abs(d - R - 1) / (2.4 + 2 * k), 0, 1) * (.5 + .5 * k)), 0), CORONA)


def figure(**kw):
    p = dict(BASE); p.update(kw); f = Fig(); at = bend(p['x'], p['y'], p['lean'], p['sq'], tall=150); P = lambda *L: [at(q) for q in L]; hm, t = p['hem'], p['t']; w = lambda k, a=1.5: a * math.sin(tau * (t - k))
    bx, by, br = p['ball']; k = p['k']; sx, sy = 1 / math.sqrt(p['bq']), p['bq']; cr, sr = math.cos(br), math.sin(br); O = at((bx, by)); R = R0 * k
    def B(*L): return [(O[0] + (q[0] * cr - q[1] * sr) * k * sx, O[1] + (q[0] * sr + q[1] * cr) * k * sy) + tuple(q[2:]) for q in L]
    corona(f, *O, R, t, p['cor'], p['wind'], p['heat'])
    # --- behind him: the mantle of the king, that nobody carries any more
    if p['cape'] > 0:
        c = p['cape']; cy = min(1.15, max(.3, -by / 86.)); kx = .45 + .55 * k; E = lambda x, y: (x * kx + (x - 30) * (c - 1) + hm * max(0, (y + 80) / 80) ** 1.4 * 9, y * cy)
        out = [E(24, -104), E(40, -92), E(48, -70), E(52 + w(.1), -48), E(58 + w(.2), -28), E(70 + w(.3), -10), E(86 + w(.4, 2), -2)]; inn = [E(70, .5), E(50, .5), E(33, .5), E(28, -4), E(25, -24), E(18, -50)]
        f.form(P(*out, *inn), ROYAL, 12, -.06)
        for A, j in (((E(30, -80), E(36, -50), E(38, -24), E(46, 0)), 0), ((E(38, -80), E(44, -52), E(50, -24), E(64, -2)), 1), ((E(22, -60), E(28, -30), E(32, 0)), 0)): L = P(*A); f.stroke(L, ROYAL[j], 1.3); f.stroke([(x + 2.2, y) for x, y in L], ROYAL[3], .7)
        for j, (x, y) in enumerate(((33, -46), (45, -36), (37, -20), (56, -15))):   # little suns embroidered on it: they do shine
            q = at(E(x, y)); d = np.hypot(X - q[0], Y - q[1]); a = np.arctan2(Y - q[1], X - q[0]); f.flat((d < 1.7) | (d < 3.6) & (np.abs((a * 6 / tau) % 1 - .5) > .36), GOLD[2 + j % 2])
        bd = [at(q) for q in out[1:]] + P(E(70, .5)); f.limb(bd, (3.4, 4., 4.2, 4.4, 4.8, 4.), ERMINE, .02, lambda q, d: .10 * np.sin(q * 60), n=70); f.limb(P(E(72, -1), E(58, -2), E(44, -2.4), E(31, -2)), (4., 4.2, 4., 3.4), ERMINE, -.06, lambda q, d: .10 * np.sin(q * 50), n=60)
        for u in np.linspace(.06, .97, 9): q = curve(bd, u); f.limb([(q[0] - 1, q[1] - 2.4), (q[0] + .6, q[1] + 2)], (.6, 1.1), COAL[:4], -.2, n=8, line=ERMINE[2])
        for u in (.25, .55, .85): q = curve(P(E(72, -1), E(58, -2), E(44, -2.4), E(31, -2)), u); f.limb([(q[0], q[1] - 2), (q[0] + .3, q[1] + 1.4)], (.6, 1.1), COAL[:4], -.2, n=8, line=ERMINE[2])
    # --- the rays: sheet brass, nailed on
    if p['rays'] > 0:
        for j, (a, L, kind, be) in enumerate(RAYS):
            L = L * p['rays'] * k; r1 = R - 6; pt = lambda u, v: (lambda g, r: (O[0] + math.cos(g) * r - math.sin(g) * v, O[1] + math.sin(g) * r + math.cos(g) * v))(a + br + be * u * u, r1 + (L + 6) * u); wd = (6.4 if kind != 1 else 5.2) * k; wv = lambda u: (2.4 * math.sin(u * 7.4) * u ** .4 if kind == 1 else 0)
            if kind == 2: q = [pt(0, -wd), pt(.6, -wd * .8), pt(1., -wd * .9), pt(.8, -wd * .1), pt(1.06, wd * .3), pt(.7, wd * .75), pt(0, wd)]
            else: us = np.linspace(0, 1, 9); q = [pt(u, wv(u) - wd * (1 - u) ** .85) for u in us] + [pt(u, wv(u) + wd * (1 - u) ** .85) for u in us[::-1][1:]]
            f.part(poly(q), GOLD, .50 + .16 * math.sin(a * 1.0 + 2.4) - .10 * (a > -.9)); f.stroke([pt(u, wv(u)) for u in (.1, .3, .5, .7, .84 if kind != 2 else .7)], GOLD[1], .6); f.stroke([pt(u, wv(u) - wd * (1 - u) ** .85 * .55) for u in (.2, .4, .6, .78 if kind != 2 else .66)], GOLD[4], .5)
    # --- the legs of a dancer, white stockings and all
    def leg(hip, knee, foot, lo, sd):
        fx, fy, fr = foot; F = about((fx, fy - 3), fr); ank = F((fx + 2.2, fy - 8)); f.limb(P(hip, ((hip[0] + knee[0]) / 2, (hip[1] + knee[1]) / 2), knee, ((knee[0] * .55 + ank[0] * .45) + 1.6, knee[1] * .55 + ank[1] * .45), ank), (6., 5., 3.9, 4.5, 2.5), ERMINE, lo, lambda q, d: -.10 * (np.sin(d * 9) > .75), n=44)
        f.form(P(*[F(q) for q in ((fx - 13, fy - .4, 1), (fx - 12, fy - 3.6), (fx - 6, fy - 5), (fx - 1, fy - 10.4), (fx + 5.6, fy - 10.6), (fx + 6.6, fy - 5), (fx + 5, fy - 3), (fx - 2, fy - 1.4), (fx - 7, fy + .4))]), COAL, 3, .10 + lo); f.form(P(*[F(q) for q in ((fx + .6, fy - 3.4), (fx + 6.8, fy - 5.4), (fx + 6., fy + .4, 1), (fx + 2.4, fy + .4, 1))]), HEEL, 2, .16 + lo)
        q = at(F((fx - 3.4, fy - 8.6))); f.form([(q[0] - 4.4, q[1] + .6), (q[0] - 2, q[1] - 3.6), (q[0] + 1.4, q[1] - 2.4), (q[0] + 4, q[1] - 3.6), (q[0] + 4.4, q[1] + 1.4), (q[0], q[1] + 1.8)], HEEL, 2, .12); f.flat(np.hypot(X - q[0], Y - q[1] + .6) < 1.4, GOLD[3])
        g = P((knee[0] - 5, knee[1] + 1.4), (knee[0], knee[1] + 2.6), (knee[0] + 5, knee[1] + 1)); f.limb(g, (1.7, 1.9, 1.7), GOLD, .10 + lo, n=16); f.form(P((knee[0] - sd * 5, knee[1]), (knee[0] - sd * 11, knee[1] - 3), (knee[0] - sd * 10.6, knee[1] + 4), (knee[0] - sd * 5.6, knee[1] + 3), (knee[0] - sd * 8, knee[1] + 10), (knee[0] - sd * 3.6, knee[1] + 4)), GOLD, 2, .06 + lo)
    hipy = by + R0 * .72 * k
    leg((bx + 8 * k, hipy), p['kr'], p['fr'], -.16, -1)
    kn = p['kr']; f.form(P((bx + 1, hipy - 6), (bx + 17 * k, hipy - 8), (bx + 20 * k, hipy + 4), (kn[0] + 9, kn[1] - 7), (kn[0] + 2, kn[1] - 5), (kn[0] - 6, kn[1] - 7), (bx, hipy + 5)), ROYAL, 5, -.10)
    leg((bx - 10 * k, hipy), p['kl'], p['fl'], .06, 1)
    kn = p['kl']; f.form(P((bx - 21 * k, hipy - 7), (bx, hipy - 6), (bx + 1, hipy + 5), (kn[0] + 8, kn[1] - 6.6), (kn[0], kn[1] - 4.6), (kn[0] - 8, kn[1] - 7), (bx - 23 * k, hipy + 3)), ROYAL, 6, .08)
    for u in (-3, 1.5): f.stroke(P((bx - 10 + u * 1.8, hipy - 2), (kn[0] + u, kn[1] - 7)), ROYAL[1], .7)
    # --- an arm: one sleeve with its turned cuff, a fall of lace, a hand of coal
    def sleeve(s0, e, h, lo, sd):
        a, b, c = at(s0), at(e), at(h); u = math.atan2(c[1] - b[1], c[0] - b[0]); n = (-math.sin(u), math.cos(u)); g = lambda l, v: (c[0] + math.cos(u) * l + n[0] * v, c[1] + math.sin(u) * l + n[1] * v)
        f.limb([a, ((a[0] + b[0]) / 2 + sd * 2.4, (a[1] + b[1]) / 2 + 2.4), b, g(-10, 0)], (8.4, 8., 6.8, 6.), ROYAL, lo, lambda q, d: .11 * np.sin(q * 22 + d * 3), n=44)
        lace = [g(-5, -5.6), g(-1.6, -6.6 - w(.2, .6)), g(-.6, -3), g(1.6, -1.6), g(.4, 1), g(1.4, 3.4), g(-1.2, 7 + w(.25, .9)), g(-5, 6)]; lace = [(q[0], q[1] + 2.4 * (j in (4, 5, 6))) for j, q in enumerate(lace)]; f.form(lace, ERMINE, 3, .08 + lo); 
        f.form([g(-14, -8), g(-5.4, -7.4), g(-4.8, 7.4), g(-14, 8.6), g(-15, 0)], ROYAL, 4, .14 + lo); f.stroke([g(-6.4, -7), g(-5.8, 0), g(-6.4, 7)], GOLD[3], .8); f.stroke([g(-14, -7.6), g(-14.8, 0), g(-14, 8)], GOLD[2], .7)
        for v in (-4, 0, 4): q = g(-10, v); f.flat(np.hypot(X - q[0], Y - q[1]) < 1.3, GOLD[3])
        return g
    m = p['m']; N = about((0, 0), m[2], (m[0], m[1])); hd = N((3, 32)); sleeve((bx - 33 * k, by + 8 * k), p['ma'], hd, .10, -1)
    # --- the match he leans on: the last one of the box
    c, tp = p['c'], p['tip']; mu = math.atan2(tp[1] - c[1], tp[0] - c[0]); M = lambda l, v=0.: (c[0] + math.cos(mu) * l - math.sin(mu) * v, c[1] + math.sin(mu) * l + math.cos(mu) * v); Lm = 57.4
    def match():
        f.slab(P(M(-12, -2.3), M(Lm, -2.3), M(Lm, 2.3), M(-12, 2.3)), PINE, .62, .1); f.slab(P(M(-12, .4), M(Lm, .4), M(Lm, 2.3), M(-12, 2.3)), PINE, .36, line=PINE[1]); f.stroke(P(M(-8, -.6), M(Lm * .5, -1), M(Lm - 2, -.6)), PINE[1], .45)
        f.form(P(M(-6, -2.6), M(-16, -3), M(-20, -5), M(-27, -5.4), M(-32, -1), M(-29, 5), M(-22, 5.4), M(-16, 3.4), M(-9, 3), M(-11, 1), M(-7, .4)), COAL, 4, .10, .3, 2); q = at(M(-27, -1.5)); f.stroke(P(M(-29, -2), M(-25, 1), M(-22, -1)), COAL[5], .6)
        if p['smoke'] > 0: q = at(M(-31, 0)); f.smoke([(q[0] + 1 + 3.2 * math.sin(tau * (t + v * .16) + v) * v * .22, q[1] - 3 - 4.4 * v, (2.6 + .30 * v) * p['smoke'], .8 + .06 * v) for v in range(6)], SOOT, seed=4)
    # --- the globe: what a fire leaves
    U, V = ((X - O[0]) * cr + (Y - O[1]) * sr) / (k * sx), (-(X - O[0]) * sr + (Y - O[1]) * cr) / (k * sy); d = np.hypot(U, V); an = np.arctan2(V, U); edge = R0 * (1 + .012 * np.sin(an * 11 + 1) + .014 * np.sin(an * 19 + 4)); g = d < edge; nz = np.sqrt(np.clip(1 - (d / edge) ** 2, 0, 1)); dk = p['dark']
    v = .10 + .50 * ((X - O[0]) / R * LX + (Y - O[1]) / R * LY + nz * LZ); v += .16 * (noise(U * .13 + 5, V * .13, 41) - .5) + .10 * (noise(U * .34, V * .34, 42) - .5); c1, c2 = noise(U * .085 + 3, V * .085 + 8, 43), noise(U * .085 + 30, V * .085 + 2, 44); plate = np.abs(c1 - c2); v = np.where(plate < .030, .04, np.where((plate < .062), v + .10, v)); v = np.clip(v - .30 * dk, .01, .80); f.part(g, COAL, v, .5)
    for j, L in enumerate((((30, -22), (22, -14), (25, -4), (19, 3), (22, 12)), ((25, -4), (31, 1), (35, 0)), ((-2, -37), (2, -26), (-3, -19), (0, -15)), ((-34, 10), (-29, 14), (-28, 21), (-22, 27)), ((14, 34), (17, 26), (12, 20)), ((-31, -14), (-26, -18), (-27, -25)))):
        if j > 2 + 4 * p['crack'] + 1: continue
        tm, _, tq, _ = tube(B(*L), (.6 + p['crack'], .9 + 1.4 * p['crack'], .4), 26); f.flat(grow(tm) & g & (V > -99) & ~tm, COAL[0]); f.glow(np.where(tm & g, np.clip(.22 + p['heat'] * .5 + p['crack'] * .4 + .16 * np.sin(tq * 9 - tau * t + j), 0, 1), 0), CORONA)
    b_ = d > edge - 1.6; f.ink(g & b_ & (Y < O[1] + R * .4) & (X < O[0] + R * .2), COAL, np.full((H, W), .84 - .5 * dk), .2)
    # his face, the one under the smile: the same one, burnt
    j, br_ = p['jaw'], p['brow']; ld = p['lid']; F = lambda *L: B(*[(q[0] - 7, q[1]) + tuple(q[2:]) for q in L]); lo = -.26 * dk
    for x, y, rx, ry, h in ((-19, 9 + j, 6.4, 6.4, .06), (13, 9 + j, 8.4, 7.6, -.02)): q = F((x, y))[0]; f.orb(q[0], q[1], rx * k, ry * k, COAL, h + lo - .10, tex=.12, line=COAL[1])
    if j > .06:
        mo = f.form(F((-17, 14), (-9, 11.4 - j), (0, 12 - j), (9, 12.4), (15, 14 + j), (11, 19 + 9 * j), (0, 21 + 13 * j), (-11, 19 + 10 * j)), COAL, 3, -.4); q = F((-2, 17 + 5 * j))[0]; f.glow(np.where(mo, np.clip((1.12 - np.hypot((X - q[0]) / (17 * k), (Y - q[1]) / ((4 + 9 * j) * k))) * (.5 + .55 * j) + .1 * noise(U * .3, V * .3 - 3 * t, 5), 0, 1), 0), CORONA)
        T = COAL[:5]; f.teeth(F((-14, 13))[0], F((13, 13))[0], 7, (3 + 3.4 * j) * k, T, .42, .92, -1.4 * k); f.teeth(F((11, 18 + 9 * j))[0], F((-10, 18 + 9.6 * j))[0], 6, (2.4 + 2.8 * j) * k, T, .34, .9, -2.6 * j * k)
    else:
        s = p['smirk']; f.limb(F((-15, 18 - 2 * s), (-8, 16.6), (-2, 17.4), (6, 16.4), (13, 18.6 - 3 * s)), (1.6 * k, 2.4 * k, 1.8 * k, 2.4 * k, 1.4 * k), COAL, .10 + lo, n=26); f.limb(F((-10, 22), (-1, 23.4), (8, 21.8)), (1.2 * k, 2.6 * k, 1.2 * k), COAL, .04 + lo, n=18); f.stroke(F((-16, 20 - 2 * s), (-8, 19.4), (-1, 20.4), (7, 19.2), (14.4, 20.6 - 3 * s)), COAL[0], .9 * k)
    f.form(F((-7.4, -8), (-3.4, -9), (-1.4, 0), (1.6, 6), (-1, 9.4), (-6, 9), (-10.6, 8.4), (-11.4, 5), (-9, 0)), COAL, 4, .12 + lo, .1, 4); q = F((-7.4, 8.2))[0]; f.flat(np.hypot((X - q[0]) / 1.6, Y - q[1]) < 1 * k, COAL[0])
    for ex, rx, ry, sd in ((-15.4, 5.6, 5.6, 1), (6.6, 7., 6.2, -1)):
        q = F((ex, -3))[0]; f.orb(q[0], q[1], (rx + 2.6) * k, (ry + 2.6) * k, COAL, -.30 + lo, line=COAL[1]); pit = np.hypot((X - q[0]) / ((rx + .8) * k), (Y - q[1]) / ((ry + .6) * k)) < 1; f.flat(pit, COAL[0]); lk = p['look']; o = np.hypot(X - q[0] - lk[0] * k, Y - q[1] - lk[1] * k)
        lid = (V + 3) > ry * (.95 - 1.9 * ld) + sd * (U + 7 - ex) * (.16 + .34 * br_); f.glow(np.where(pit & lid & (np.hypot((X - q[0]) / (rx * k), (Y - q[1]) / (ry * k)) < 1), np.clip(1.06 - o * .16 / k, .30, 1.1), 0), CORONA); z = pit & lid & (o < 1.5 * k); f.light[z] = COAL[0]
        f.ink(pit & ~lid & (V + 3 > -ry - .5), COAL, .50 + lo + .04 * np.sin(U), .3)
        for h in (0, 1): f.stroke(F((ex - rx * .8, 4.4 + h * 2.6), (ex, 6 + h * 2.8), (ex + rx * .8, 4 + h * 2.6)), COAL[1 if h else 4], .6)
    f.form(F((-23, -9 - 2 * br_), (-17, -14.4), (-10, -11 + 3 * br_), (-8.6, -7 + 3 * br_), (-15, -10)), COAL, 3, .18 + lo); f.form(F((-2.4, -7 + 3 * br_), (0, -12 + 3 * br_), (9, -15.6), (17, -9 - 2 * br_), (8, -11)), COAL, 3, .14 + lo)
    # the strap that holds the rays on, with its buckle: one hole too tight
    st = [(-35.6, -10), (-24, -24), (-8, -29.4), (8, -28.6), (24, -22), (35.8, -9)]; f.limb(B(*st), (1.6 * k, 2.8 * k, 3.2 * k, 3.2 * k, 2.8 * k, 1.6 * k), PINE, -.22 - .1 * dk, n=60); f.stroke(B(*[(a, b - 1.6) for a, b in st[1:-1]]), PINE[2], .4); q = B((8, -29))[0]
    f.flat((np.maximum(np.abs(X - q[0]) / 4.8, np.abs(Y - q[1]) / 4.8) < k) & (np.maximum(np.abs(X - q[0]) / 2.7, np.abs(Y - q[1]) / 2.7) > k), GOLD[3]); f.stroke(B((4, -29), (11, -29)), GOLD[4], .6)
    for a, b in ((-20, -26), (-8, -29.6), (22, -23)): q = B((a, b))[0]; f.flat(np.hypot(X - q[0], Y - q[1]) < 1.2, GOLD[3])
    # ermine collar and jabot under the chin
    if p['cape'] > .3:
        f.limb([B((30, 14))[0], B((25, 27))[0], B((10, 36))[0], B((-8, 38))[0], B((-24, 31))[0], B((-32, 20))[0]], (3., 5.4, 6., 6., 5., 2.6), ERMINE, .05, lambda q, d: .09 * np.sin(q * 46 + d * 5), n=60)
        for a, b in ((23, 27), (13, 34), (1, 37.4), (-20, 32)): q = B((a, b))[0]; f.limb([(q[0], q[1] - 2.2), (q[0] + .4, q[1] + 2)], (.7, 1.3), COAL[:4], -.2, n=8, line=ERMINE[2])
        z = B((-10, 37))[0]; f.form([(z[0] - 5, z[1] - 2), (z[0] + 5, z[1] - 2), (z[0] + 7 + w(.2), z[1] + 8), (z[0] + 3 + w(.25), z[1] + 15), (z[0] - 2 + w(.25), z[1] + 12), (z[0] - 6 + w(.2), z[1] + 14), (z[0] - 7, z[1] + 6)], ERMINE, 4, .08)
        for u in (-3, 0, 3.4): f.stroke([(z[0] + u * .6, z[1]), (z[0] + u * 1.3 + w(.2), z[1] + 10)], ERMINE[1], .5)
        d2 = np.hypot(X - z[0], Y - z[1]); f.flat(d2 < 3.8, GOLD[1]); f.flat(d2 < 3., GOLD[3]); f.flat(np.hypot(X - z[0] + .8, Y - z[1] + .8) < 1.1, GOLD[5])
    # --- near arm, on the match
    match(); g_ = sleeve((bx + 31 * k, by + 6 * k), p['ce'], M(-3), .04, 1); q = M(-2)
    f.form(P(M(-8.6, -4.4), M(-3, -6), M(3, -5.2), M(5, -1), M(3.4, 4.6), M(-3, 5.8), M(-8.6, 4.4)), COAL, 4, .22)
    for z in range(4): f.stroke(P(M(-6.4 + z * 3, 5), M(-6. + z * 3, .4), M(-5.4 + z * 3, -3.4)), COAL[1], .6); f.stroke(P(M(-5 + z * 3, 4), M(-4.6 + z * 3, 0)), COAL[5], .4)
    # --- far arm and the smile he shows
    f.limb(P(N((0, 10)), N((2, 24)), N((3.4, 40))), (1.7, 1.7, 2.2), GOLD, .04, n=20)
    f.form(P(*[N(q) for q in ((-2.6, 27), (3, 26), (8.4, 28.4), (8.6, 35), (3.4, 38), (-2.4, 36.6))]), COAL, 3, .24)
    for z in range(4): f.stroke(P(N((-2, 28.6 + z * 2.5)), N((4, 28.2 + z * 2.5))), COAL[1], .5); f.stroke(P(N((-1.4, 29.6 + z * 2.5)), N((2.6, 29.4 + z * 2.5))), COAL[5], .4)
    q0 = at(m[:2]); mr = m[2]; pt = lambda a, r, v=0.: (q0[0] + math.cos(a + mr) * r - math.sin(a + mr) * v, q0[1] + math.sin(a + mr) * r + math.cos(a + mr) * v)
    for z in range(12):
        a = z * tau / 12; L = 10 if z % 2 else 8; wv = (lambda u: 1.6 * math.sin(u * 6.6) * u ** .5) if z % 2 else (lambda u: 0.); us = np.linspace(0, 1, 6); f.part(poly([pt(a, 14 + (L + 2) * u, wv(u) - 4.2 * (1 - u)) for u in us] + [pt(a, 14 + (L + 2) * u, wv(u) + 4.2 * (1 - u)) for u in us[::-1][1:]]), GOLD, .56 + .2 * (z % 2) - .10 * math.sin(a + .8))
    f.orb(q0[0], q0[1], 17.4, 17.4, GOLD, .10); rr = np.hypot(X - q0[0], Y - q0[1]); f.flat((np.abs(rr - 15.2) < .55), GOLD[2]); u_, v_ = (X - q0[0]) * math.cos(mr) + (Y - q0[1]) * math.sin(mr), -(X - q0[0]) * math.sin(mr) + (Y - q0[1]) * math.cos(mr); K = lambda *L: [(q0[0] + a * math.cos(mr) - b * math.sin(mr), q0[1] + a * math.sin(mr) + b * math.cos(mr)) + tuple(z) for a, b, *z in L]
    gr = p['grin']
    for e in (-7, 5): f.stroke(K((e - 3.6, -1.6), (e, -5), (e + 3.6, -1.6)), GOLD[0], .95); f.stroke(K((e - 3.6, -7.6), (e, -9.6), (e + 3.4, -8)), GOLD[1], .7); z = K((e * 1.35 - .4, 3.4))[0]; f.orb(z[0], z[1], 3., 2.4, HEEL, .30, line=GOLD[2])
    f.form(K((-2.4, -4), (.2, -4), (1.6, 3), (-1.2, 5), (-4., 3)), GOLD, 2, .24); f.form(K((-9, 6.4), (-1, 8.6), (7.4, 6), (4, 12), (-1.4, 13.6), (-6.6, 12)), HEEL, 2, -.3); f.form(K((-7.8, 7), (-1, 9), (6.4, 6.7), (4.6, 9), (-1.2, 10.8), (-6.4, 9.4)), ERMINE, 2, .2, line=HEEL[0])
    if gr < 1:                                                   # the brass has cracked
        f.stroke(K((3, -17), (1, -9), (5, -3), (2, 4), (6, 9), (4, 17)), GOLD[0], .5 + 1.1 * (1 - gr)); f.stroke(K((5, -3), (11, 0), (17, -2)), GOLD[0], .5 + .6 * (1 - gr))
    f.p = p; return f


def idle(i):
    t, b, l, l2, l3 = sway(i); fl = {12: (.6, .6), 13: (.24, .9), 14: (.12, 1.), 15: (.34, 1.), 16: (1.15, .9), 17: (1., .7)}.get(i, (.85 + .06 * l2, .52)); up = {13: .6, 14: 1., 15: 1., 16: .5}.get(i, 0.); jt = up * (.05 if i % 2 else -.05)       # the light fails for a moment: he hopes you were looking at the mask
    return figure(t=t, ball=(2 + .5 * l, -86 - 2.1 * b, .02 * l2), kl=(-19, -30 - .5 * b), kr=(12, -28 - .5 * b), m=(-64 - .8 * l2 - 3 * up, -99 - 1.3 * l2 - 3 * up, -.14 + .03 * l3 + jt), ma=(-46 - up, -66 - .8 * l), c=(59 + .4 * l2, -58), ce=(47 + .4 * l, -73 - .8 * l), hem=.35 * l3, cor=fl[0], heat=.3 + .06 * l3 - .2 * up, lid={5: .3, 6: .06, 7: .34}.get(i, fl[1]), brow=-.7 * up, look=(-1.4 + 1.4 * up, .4 - 2.4 * up), smirk=.1 * b - .6 * up)


AT = steps(BASE, None,
    dict(x=4, lean=4, ball=(3, -85, .04), m=(-40, -92, .05), ma=(-46, -62), cor=.6, wind=.2, lid=.7, brow=.4, hem=-.3, t=.08),
    dict(x=9, lean=9, sq=.98, ball=(5, -83, .10), m=(-12, -88, .10), ma=(-40, -56), cor=.35, wind=0., heat=.6, lid=1., brow=.9, jaw=.2, hem=-.7, c=(57, -58), t=.16),
    dict(x=12, lean=12, sq=.95, ball=(7, -82, .16), m=(-8, -88, .16), cor=.18, heat=1., jaw=.4, hem=-1., crack=.3, t=.24),
    dict(x=-14, lean=-10, sq=1., ball=(-8, -84, -.16), m=(-62, -58, -.9), ma=(-52, -70), cor=1.2, wind=1.4, jaw=1.1, lid=1., brow=1., look=(-2.4, .6), hem=1.1, crack=.3, c=(56, -66), ce=(46, -78), tip=(84, -14), fl=(-42, 0, 0), kl=(-33, -30), fr=(34, 0, .12), kr=(20, -27), t=.32),
    dict(x=-20, lean=-14, ball=(-11, -80, -.22), m=(-60, -46, -1.15), ma=(-54, -62), jaw=1.35, cor=1.35, wind=1.7, hem=1.4, tip=(88, -20), fl=(-46, 0, 0), kl=(-38, -28), fr=(40, 0, .16), kr=(22, -26), t=.40),
    dict(x=-19, lean=-12, ball=(-10, -81, -.18), jaw=1., cor=1., hem=1., heat=.8, t=.48),
    dict(x=-12, lean=-5, ball=(-4, -84, -.06), m=(-64, -68, -.6), jaw=.25, cor=.6, wind=.8, heat=.4, brow=.4, lid=.7, hem=.3, c=(58, -60), ce=(47, -75), tip=(72, -4), fl=(-36, 0, 0), kl=(-27, -30), fr=(28, 0, 0), kr=(17, -28), crack=.1, t=.60),
    dict(x=-6, lean=-1, ball=(1, -86, 0), m=(-66, -88, -.3), ma=(-47, -66), jaw=0., cor=.7, wind=.5, heat=.3, brow=0., lid=.55, look=(-1.4, .4), hem=-.4, c=(59, -58), ce=(47, -73), tip=(66, -1), fl=(-30, 0, 0), kl=(-21, -30), fr=(20, 0, 0), kr=(13, -28), crack=0., t=.76),
    dict(x=-2, lean=0, ball=(2, -86, 0), m=(-65, -97, -.16), hem=-.1, cor=.8, fl=(-28, 0, 0), kl=(-19, -30), fr=(16, 0, 0), kr=(12, -28), t=.9))


def mouth_of(p, up=17.):
    bx, by, br = p['ball']; at = bend(p['x'], p['y'], p['lean'], p['sq'], tall=150); return at((bx - 12 * p['k'], by + up * p['k']))


def attack(i):
    if i == 0: return idle(0)
    f = figure(**AT[i])
    if i in (4, 5, 6):                                             # he forgets the mask and lets out the cold that he has inside
        o = mouth_of(f.p, 19); L = (92, 150, 160)[i - 4]; f.glow(jet(o[0] - 3, o[1], math.pi - (.10, .20, .22)[i - 4], L, (15, 21, 19)[i - 4], i * .13, (0, 0, .34)[i - 4], (1.05, 1.15, .8)[i - 4]) * (X < o[0] - 1), CORONA)
        if i >= 5: f.glow(blast(CX - 158, GROUND - 26, (27, 32)[i - 5], (1.05, .5)[i - 5], 3 + i, .95), CORONA); dust(f, CX - 150, GROUND, 9, (22, 30)[i - 5], (1., .7)[i - 5], 3, SOOT, .3)
        sparks(f, [(CX - 70 - j * 11 - 9 * (i - 4), GROUND - 60 - 26 * math.sin(j * 2.3 + i) - (6 - j) * 2, .8 + (j % 3 == 0) * .4) for j in range(9)], CORONA)
    if i == 7: o = mouth_of(f.p, 17); f.smoke([(o[0] - 5 - 5 * j, o[1] - 2 - 3 * j, 3 + .7 * j, .9) for j in range(4)], SOOT, over=False, seed=5)
    return f


def inward(f, o, r0, r1, n, k, seed=0):
    """Everything that shines falls towards him."""
    d = np.hypot(X - o[0], Y - o[1]); q = np.arctan2(Y - o[1], X - o[0]) * n / tau + seed * .37 + (d - r0) * .012; j = np.floor(q); s = noise(j * 3.1 + seed, j * 0 + 2.5, 9); a = r0 + (r1 - r0) * s * .55; b = a + (r1 - r0) * (.22 + .3 * s); w = .05 + .10 * (d - r0) / max(1, r1 - r0)
    f.glow(np.where(~f.solid & (np.abs(q - j - .5) < w) & (d > a) & (d < b), k * (.45 + .6 * (b - d) / (b - a)), 0), CORONA)


HV = steps(BASE, None,
    dict(ball=(2, -84, 0.), cor=.45, lid=1., brow=-.5, look=(0, -2), heat=.5, m=(-60, -96, 0.), hem=-.2, t=.06),
    dict(k=.95, ball=(2, -82, .05), sq=.97, cor=.22, look=(0, 0), brow=.3, crack=.25, m=(-52, -88, .1), ma=(-44, -58), c=(56, -58), ce=(47, -70), kl=(-22, -28), hem=-.7, heat=.8, t=.12),
    dict(k=.82, ball=(2, -80, .12), sq=.95, cor=.10, crack=.5, brow=.8, jaw=.15, m=(-44, -84, .2), ma=(-37, -58), ce=(42, -68), hem=-1.2, heat=1., t=.18),
    dict(k=.68, y=9, ball=(1, -82, .22), sq=1., cor=.04, crack=.8, dark=.3, m=(-38, -86, .3), ma=(-31, -60), c=(47, -60), ce=(35, -70), tip=(62, -6), fl=(-20, 0, .7), kl=(-17, -32), fr=(10, 0, .8), kr=(12, -31), hem=-1.8, cape=.8, t=.24),
    dict(k=.56, y=22, ball=(0, -84, .4), cor=0., crack=1., dark=.65, jaw=0., m=(-47, -86, .3), ma=(-32, -62), c=(41, -64), ce=(29, -74), tip=(60, -14), fl=(-15, -2, 1.), kl=(-15, -36), fr=(6, -2, 1.1), kr=(10, -35), hem=-2.3, cape=.62, smoke=0., t=.30),
    dict(k=.50, y=33, x=6, ball=(0, -86, .55), crack=.5, dark=1., heat=.2, m=(-46, -90, .4), ma=(-31, -66), hem=-2.6, cape=.55, t=.34),
    dict(k=.84, y=26, x=-34, lean=-12, ball=(-4, -84, -.2), cor=1.05, wind=2., heat=1., crack=1., dark=.2, jaw=1., lid=1., brow=1.2, look=(-2.4, 1.6), m=(-66, -108, -.2), ma=(-46, -78), c=(50, -92), ce=(40, -92), tip=(92, -52), fl=(-24, -6, .4), kl=(-24, -36), fr=(26, -4, .9), kr=(20, -34), hem=1.8, cape=1., t=.42),
    dict(k=1.16, y=0, x=-62, lean=-8, sq=.9, bq=.94, ball=(-6, -76, -.26), cor=2., wind=.6, jaw=1.45, m=(-66, -120, -.7), ma=(-50, -92), c=(58, -88), ce=(50, -86), tip=(104, -56), fl=(-42, 0, 0), kl=(-38, -26), fr=(34, 0, 0), kr=(30, -25), hem=2.4, crack=1.2, t=.50),
    dict(k=1.12, y=2, bq=1.02, ball=(-6, -80, -.22), cor=1.7, jaw=1.2, hem=1.6, crack=1., t=.56),
    dict(k=1.08, sq=.94, ball=(-4, -82, -.16), cor=1.3, jaw=.9, hem=.7, c=(58, -78), ce=(49, -82), tip=(98, -38), m=(-68, -104, -.5), ma=(-50, -80), crack=.8, heat=.8, t=.62),
    dict(k=1.04, x=-54, y=0, sq=.97, lean=-4, bq=1., ball=(-2, -84, -.08), cor=.95, wind=.5, jaw=.45, crack=.5, hem=-.3, c=(59, -66), ce=(48, -77), tip=(84, -12), m=(-66, -96, -.3), ma=(-48, -72), brow=.5, lid=.8, heat=.6, fl=(-36, 0, 0), kl=(-29, -29), fr=(25, 0, 0), kr=(19, -27), t=.70),
    dict(k=1., x=-40, y=2, sq=1., lean=2, ball=(3, -86, .03), cor=.6, jaw=.1, crack=.25, hem=-.9, c=(59, -58), ce=(47, -73), tip=(60, -1), m=(-60, -94, -.1), ma=(-46, -66), brow=0., look=(-1.4, .4), lid=.7, fl=(-20, -4, .3), kl=(-17, -33), fr=(20, 0, 0), kr=(14, -28), t=.78, smoke=.6),
    dict(x=-22, y=0, lean=1, ball=(2, -86, .02), cor=.65, jaw=0., crack=.1, hem=-.6, fl=(-24, 0, 0), kl=(-18, -30), fr=(8, -3, .3), kr=(9, -31), tip=(66, -1), lid=.55, heat=.4, smoke=1., t=.86),
    dict(x=-8, lean=0, crack=0., hem=-.2, heat=.3, cor=.75, fl=(-32, 0, 0), kl=(-21, -30), fr=(15, 0, 0), kr=(12, -28), m=(-63, -98, -.14), t=.93),
    dict(x=-2, cor=.82, hem=0., fl=(-28, 0, 0), kl=(-19, -30), fr=(16, 0, 0), m=BASE['m'], t=.97))


def heavy(i):
    if i == 0: return idle(0)
    f = figure(**HV[i]); p = f.p; o = bend(p['x'], p['y'], p['lean'], p['sq'], tall=150)(p['ball'][:2]); d = np.hypot(X - o[0], Y - o[1])
    if 2 <= i <= 6: inward(f, o, 22 + R0 * p['k'], (96, 88, 80, 68, 50)[i - 2], (16, 20, 24, 24, 18)[i - 2], (.7, .9, 1., 1.1, .9)[i - 2], i)
    if i == 6: f.glow(np.where(np.abs(d - R0 * p['k'] - 2.4) < 1.7, 1.05, 0) * ~f.solid, CORONA)                                                         # one instant of nothing, with a thread of light round it
    if i == 7:
        a = (X - o[0]) * .74 - (Y - o[1]) * .67; b = np.abs((X - o[0]) * .67 + (Y - o[1]) * .74); f.glow(np.where(~f.solid & (a > 8) & (a < 92) & (b < 26 * (1 - a / 92) * (.6 + .7 * noise(a * .08, b * .3, 5))), 1.1 - a / 100, 0), CORONA)
    if 8 <= i <= 11:
        k = i - 8; c = (CX - 112, GROUND - 8); f.glow(blast(*c, (54, 66, 70, 60)[k], (1.25, 1., .62, .3)[k], 11 + k, .86) * ~f.solid, CORONA)
        e = np.hypot(X - c[0], (Y - c[1]) * 1.15); [f.glow(np.where((np.abs(e - rr) < 3. - .6 * k) & ~f.solid, .95 - .2 * k - .2 * q, 0), CORONA) for q, rr in enumerate(((60, 76, 89, 97)[k], 38 + 18 * k))]
        dust(f, c[0], GROUND + 1, 16, (44, 60, 70, 74)[k], (1.5, 1.4, 1., .5)[k], 5, SOOT, .28)
        sparks(f, [(c[0] + math.cos(j * 2.4) * (40 + 16 * k + 5 * (j % 4)), c[1] - abs(math.sin(j * 1.7)) * (44 + 20 * k) + 3 * k * k, 1.2 - .2 * k) for j in range(18)], CORONA)
    return f


CT = steps(BASE, None,
    dict(ball=(2, -85, .02), lid=.8, look=(-1, 1), m=(-58, -94, .05), cor=.6, brow=.3, t=.08),
    dict(y=3, ball=(2, -86, .05), lid=.4, m=(-34, -92, .2), ma=(-44, -62), cor=.35, dark=.3, heat=.15, c=(60, -62), ce=(48, -75), fl=(-26, 0, .3), t=.16),
    dict(y=8, ball=(2, -87, .03), lid=.0, m=(-12, -90, .1), ma=(-42, -58), cor=.2, dark=.7, wind=0., c=(63, -70), ce=(50, -79), tip=(78, -12), fl=(-22, 0, .7), kl=(-17, -31), fr=(14, 0, .8), kr=(12, -30), smoke=0., t=.24),
    dict(y=12, ball=(2, -88, 0.), lid=1.1, m=(-68, -118, -.5), ma=(-50, -92), cor=1.2, dark=1., heat=1., c=(70, -86), ce=(54, -88), tip=(104, -40), brow=.7, look=(-1.6, .8), hem=.5, cape=1.12, t=.32),
    dict(y=14, m=(-72, -124, -.6), ma=(-52, -96), cor=1.5, c=(72, -92), ce=(55, -92), tip=(108, -50), hem=.9, cape=1.2, t=.40), dict(y=14.6, cor=1.42, hem=.5, t=.48), dict(y=14, cor=1.5, hem=.8, t=.56),
    dict(y=11, m=(-71, -117, -.5), ma=(-51, -90), cor=1.25, dark=.85, c=(69, -84), ce=(54, -88), tip=(100, -38), hem=.2, t=.64),
    dict(y=6, m=(-68, -106, -.3), ma=(-48, -76), cor=.9, dark=.4, heat=.5, brow=.2, lid=.8, c=(63, -68), ce=(49, -78), tip=(76, -12), hem=-.6, cape=1.05, smoke=.5, t=.76),
    dict(y=1, m=(-65, -100, -.18), ma=(-46, -68), dark=.1, cor=.8, lid=.6, brow=0., look=(-1.4, .4), c=(59, -59), ce=(47, -73), tip=(66, -1), fl=(-27, 0, .1), kl=(-19, -30), fr=(16, 0, .1), kr=(12, -28), hem=-.3, cape=1., heat=.3, smoke=.9, t=.88), None)


def cast(i):
    if i in (0, 11): return idle(0)
    f = figure(**CT[i]); p = f.p; o = bend(p['x'], p['y'], p['lean'], p['sq'], tall=150)(p['ball'][:2]); d = np.hypot(X - o[0], Y - o[1])
    if 4 <= i <= 8:                                                # total: the ring, its streamers, and the diamond where the light escapes
        a = np.arctan2(Y - o[1], X - o[0]); k = (.8, 1., .92, 1., .55)[i - 4]; an = lambda n, q: noise(np.cos(a) * n + 3, np.sin(a) * n + 3 + i * .10, q); L = (12 + 56 * an(4.6, 14) ** 1.8 + 44 * an(13, 15) ** 2) * k; z = (d - 36) / L; f.glow(np.where(~f.solid & (z > 0) & (z < 1), np.clip(1 - z, 0, 1) ** 1.25 * (1.02 + .3 * an(24, 16) - .15) + (BAYER - .5) * .10, 0) * np.clip((GROUND + 1 - Y) / 14, 0, 1) * np.clip((Y - 3) / 16, 0, 1), CORONA)
        g = (o[0] - 25, o[1] - 28); u, v = np.abs(X - g[0]), np.abs(Y - g[1]); e = np.maximum(np.clip(1.15 - np.hypot(u, v) / (10 * k), 0, 1), np.maximum(np.clip(1 - u / (44 * k) - v / 2.6, 0, 1), np.clip(1 - v / (36 * k) - u / 2.6, 0, 1))); e = np.maximum(e, np.clip(1 - (u + v) / (30 * k) - np.abs(u - v) / 3, 0, 1)); f.glow(np.where(e > .10, .30 + e * .9, 0), CORONA)
        dd = ((X - CX - 8) / 62) ** 2 + ((Y - GROUND) / 3.2) ** 2; f.glow(np.where((dd < 1) & ~f.solid & CHECK, .34 * k, 0), CORONA)
    return f


HT = steps(BASE, dict(x=9, lean=9, ball=(6, -86, .24), lid=.08, brow=-1., jaw=.5, cor=.3, wind=-1.2, m=(-60, -112, .5), ma=(-44, -84), c=(60, -64), ce=(48, -78), tip=(80, -10), fl=(-26, -4, .5), kl=(-19, -34), hem=-1.2, heat=.1, grin=.6, t=.1), dict(x=16, lean=14, ball=(9, -83, .36), jaw=.7, cor=.12, m=(-58, -118, .8), c=(58, -68), tip=(86, -18), fl=(-24, -7, .7), kl=(-20, -36), hem=-1.8, grin=.4, t=.18),
    dict(x=14, lean=8, ball=(6, -84, .18), lid=.5, jaw=.3, cor=.25, wind=-.4, m=(-62, -98, .3), ma=(-46, -70), c=(59, -62), tip=(74, -5), fl=(-28, 0, 0), kl=(-21, -30), hem=-.2, grin=.5, t=.3), dict(x=9, lean=3, ball=(3, -85, .06), lid=1., look=(0, -1.6), brow=-.8, jaw=.1, cor=.4, m=(-66, -98, -.2), ma=(-47, -68), c=(59, -59), ce=(47, -73), tip=(67, -1), hem=.7, t=.45),
    dict(x=5, lean=1, ball=(2, -86, 0.), look=(-1.4, .2), brow=-.5, jaw=0., cor=.7, wind=.5, m=(-66, -103, -.05), hem=.4, grin=.8, heat=.3, t=.65), dict(x=2, lean=0, lid=.6, brow=0., cor=.8, m=(-65, -100, -.2), hem=.1, grin=1., t=.85), None)


def puff(f, k, seed=2):
    p = f.p; o = bend(p['x'], p['y'], p['lean'], p['sq'], tall=150)(p['ball'][:2]); f.smoke([(o[0] + (j - 3) * 9 + 6 * k, o[1] - 34 - (j % 3) * 6 - 14 * k, (6 + 2 * (j % 3)) * (1 - .3 * k), .9) for j in range(7)], SOOT, seed=seed)


def hurt(i):
    if i == 6: return idle(0)
    f = figure(**HT[i])
    if i < 4: puff(f, i * .55)
    return f


DT = steps(BASE, dict(HT[0]), dict(HT[1]),
    dict(x=12, lean=2, ball=(3, -87, .05), lid=1.1, brow=-1., look=(0, -1), jaw=.3, cor=.5, crack=.6, wind=.5, m=(-62, -96, .1), ma=(-46, -68), c=(59, -59), ce=(47, -74), tip=(66, -1), fl=(-28, 0, 0), kl=(-19, -30), hem=.2, grin=.5, heat=.7, t=.25),
    dict(ball=(2, -90, 0.), sq=1.02, lid=1.2, cor=1.7, crack=1.1, jaw=.6, heat=1., m=(-66, -108, -.3), ma=(-48, -78), t=.33), dict(cor=1.3, look=(-1, -2), t=.40, crack=.9),
    dict(ball=(1, -84, -.03), sq=1., cor=.5, jaw=.15, crack=.6, heat=.5, brow=-.8, lid=.8, look=(-1.4, .6), m=(-64, -92, -.1), ma=(-47, -64), kl=(-22, -28), t=.48),
    dict(ball=(-1, -74, -.06), cor=.22, jaw=0., crack=.3, heat=.25, lid=.55, smirk=.3, m=(-58, -78, .0), ma=(-44, -52), c=(58, -56), ce=(46, -62), tip=(74, -4), kl=(-29, -27), fl=(-34, 0, 0), kr=(18, -25), hem=.4, t=.56),
    dict(x=10, ball=(-1, -56, -.08), cor=.10, crack=.15, heat=.1, lid=.4, m=(-48, -64, .02), ma=(-44, -34), c=(56, -42), ce=(44, -46), tip=(100, -6), kl=(-36, -24), fl=(-46, 0, -.2), kr=(24, -20), fr=(22, 0, 0), hem=.6, smoke=0., t=.64),
    dict(ball=(0, -39, -.10), bq=.96, cor=.04, crack=.05, heat=0., lid=.26, smirk=.5, m=(-32, -48, .04), ma=(-46, -18), c=(56, -18), ce=(46, -30), tip=(112, -4), kl=(-32, -20), fl=(-52, 0, -.5), kr=(-16, -18), fr=(-34, 0, -.4), t=.72),
    dict(ball=(0, -37, -.12), bq=1., cor=0., crack=0., lid=.1, m=(-14, -42, .06), ma=(-44, -14), c=(56, -8), ce=(46, -22), tip=(113, -3), fl=(-54, 0, -.7), t=.80),
    dict(lid=0., m=(-9, -40, .10), t=.88), dict(t=.96), dict(t=1.04))


def death(i):
    f = figure(**DT[min(i, len(DT) - 1)]); p = f.p; o = bend(p['x'], p['y'], p['lean'], p['sq'], tall=150)(p['ball'][:2])
    if i < 2: puff(f, i * .55)
    if i in (3, 4): inwd = np.hypot(X - o[0], Y - o[1]); an = np.arctan2(Y - o[1], X - o[0]); f.glow(np.where(~f.solid & (np.abs((an * 13 / tau) % 1 - .5) < .16 * (1 - inwd / 100)) & (inwd < 84 + 10 * (i - 3)), (1. - .3 * (i - 3)) * (1 - inwd / 110), 0), CORONA)
    if i >= 6: q = i - 6; f.smoke([(o[0] - 24 + j * 9 + 5 * math.sin(i * .8 + j * 2), o[1] - 34 - (q % 4) * 3 - 8 * (j % 3) - 4 * min(q, 6), max(0, (6.5 + 2 * (j % 3)) * (1 - max(0, q - 5) * .16)), .9) for j in range(7)], SOOT, seed=6)          # nothing is left but the smoke, and the smile over it
    if i == 8: dust(f, o[0], GROUND + 1, 12, 46, 1.1, 3, SOOT, .22)
    if i == 9: dust(f, o[0], GROUND + 1, 12, 58, .7, 3, SOOT, .22)
    f.gone = {11: .10, 12: .27, 13: .47, 14: .68, 15: .90, 16: 9}.get(i, 0); return f


CLIPS = dict(idle=(idle, 24), attack=(attack, 10), heavy=(heavy, 16), cast=(cast, 12), hurt=(hurt, 7), death=(death, 17)); STRIKES = dict(attack=[5], heavy=[8]); VOICE, HEAVY_VOICE, LIGHT, BITS = 'fallenstar', 'fallenstar_nova', CORONA, COAL
