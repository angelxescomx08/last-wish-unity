"""Mejillón Gigante: shut, he does not exist. Open, he is all grudge, beard and one very good pearl."""
import kit; CANVAS = (272, 164, 164, 142); kit.canvas(*CANVAS)
from kit import *
SHELL = ramp('0b0a1e', '1b2150', '2b3f7c', '3d6aa0', '6cacc0', 'c0ecd8'); LIP = ramp('3a2410', '86581e', 'c8943c', 'f0d488'); NACRE = ramp('3a3260', '6e66a0', 'a8a0cc', 'dcd8ee', 'fffafa'); MEAT = ramp('3c0e1a', '8e2c1e', 'd8602a', 'f49a48', 'ffd48a'); DARK = ramp('07060f', '140f22', '241a36'); BEARD = ramp('1a120e', '3e2c1a', '6e5226', 'a4863c'); ROCK = ramp('14131f', '2c2c3c', '4c4e5c', '7a7e84'); CRUST = ramp('5c5464', 'a8a0a0', 'ece4d4'); PEARL = ramp('8a68a0', 'd4b4d0', 'f8e8ee', 'ffffff'); GAZE = ramp('4a3008', 'c08a18', 'ffe050', 'fffbd0'); SHINE = ramp('3a4a90', '6a9ad8', 'a8e8f0', 'f0fffa', 'ffffff')
PALETTE = SHELL + LIP + NACRE + MEAT + DARK + BEARD + ROCK + CRUST + PEARL
UP = ((-4., 0.), (-7., 7.), (0., 15.), (14., 22.), (34., 29.), (54., 30.), (71., 25.), (82., 13.), (85., 4.), (79., 1.), (56., 3.), (30., 2.), (8., 0.)); LO = ((-4., 0.), (-6., -7.), (4., -13.), (20., -18.), (40., -21.), (58., -19.5), (71., -14.), (79., -6.), (80., -2.), (74., 0.), (54., -2.), (30., -1.6), (8., 0.))
#  h: the hinge; a: how high he points; gu, gl: how much each shell is open; eyes, look; rise: how far his eyes and his meat come out of the dark; pearl: how far out along the mouth; foot: his only foot, as a tongue; hair: the tips of the beard; sheen: a light that runs over the shell
BASE = dict(h=(29., -19.), a=.64, gu=.12, gl=.10, eyes=.85, brow=.3, look=(-1.2, 0.), rise=0., pearl=None, foot=None, hair=((-27., -11.), (-22., -5.), (-14., 0.), (-7., -3.), (0., 0.), (7., -2.)), sheen=-1., bub=(), loose=None, shine=0.)
def figure(**kw):
    p = dict(BASE); p.update(kw); f = Fig(); G = lambda x, y: (CX + x, min(GROUND + .6, GROUND + y)); hx_, hy_ = p['h']
    def side(g):                                                  # the drawing of one shell: u goes from the hinge to the lips, w away from the crack
        a = p['a'] + g; c, s = math.cos(a), math.sin(a); return lambda *L: [G(hx_ - q[0] * c + q[1] * s, hy_ - q[0] * s - q[1] * c) + tuple(q[2:]) for q in L]
    A, B, M = side(p['gu']), side(-p['gl']), side((p['gu'] - p['gl']) / 2); wide = p['gu'] + p['gl']
    # the rock he has chosen
    f.form([(CX - 4, GROUND + .5), (CX - 1, GROUND - 6), (CX + 10, GROUND - 11), (CX + 24, GROUND - 15), (CX + 40, GROUND - 13), (CX + 50, GROUND - 7), (CX + 54, GROUND + .5)], ROCK, 7, 0., .35); f.stroke([(CX + 14, GROUND - 10), (CX + 19, GROUND - 6), (CX + 17, GROUND - 1)], ROCK[0], .8); f.stroke([(CX + 38, GROUND - 11), (CX + 36, GROUND - 5)], ROCK[1], .8)
    for x, y in ((8, -9), (46, -8), (44, -10.6), (4, -6)): f.orb(CX + x, GROUND + y, 2.4, 1.7, BEARD, .15)
    # inside: the dark, the mother-of-pearl and the meat
    f.flat(ring([*A((0, 0), (30, 3), (56, 4), (80, 3)), *M((78 - 72 * min(1, wide * .62), 0)), *B((74, -1), (54, -3), (30, -3), (2, -2))]), DARK[1])
    if wide > .34: f.form(B((6, -1), (30, -3), (54, -3), (73, -2), (60, 6), (40, 8), (18, 5)), NACRE, 5, -.06)
    r = p['rise']; f.form([*B((8, 0), (30, -4), (52, -4), (70, -2)), *(M((62, -3), (52, 1), (38, 2), (22, 2)) if r < .16 else B((74, 3 + 5 * r), (67, 6 + 13 * r), (54, 7 + 18 * r), (40, 6 + 17 * r), (25, 5 + 13 * r), (13, 3 + 6 * r)))], MEAT, 9 if r > .16 else 7, -.10 + .08 * (r > .16), .16)
    if r > .3:                                                     # what lives in there: a sour lump with a fringe and a mouth
        for k in range(8): q = B((70 - k * 6.6, 5 + 17.6 * r * math.sin(.55 + k * .30) + .8 * (k % 2)))[0]; f.orb(q[0], q[1], 3., 2.4, MEAT, .22 - .1 * (k % 2), line=MEAT[1])
        f.limb(B((70, 5 * r), (62, 8 * r), (53, 7.4 * r), (45, 4 * r)), (.6, 1.3, 1.3, .6), DARK, -.2, n=30, line=MEAT[0]); f.stroke(B((69, 2.4 * r), (60, 4.6 * r), (50, 3.6 * r)), MEAT[4], .7)
        for u, w in ((34, 9), (28, 14), (22, 8), (38, 15)): q = B((u, w * r))[0]; f.orb(q[0], q[1], 1.7, 1.3, MEAT, -.2, line=MEAT[1])
    for S, w, n in ((B, 1., 9), (A, -1., 9)):                      # frills of the mantle at both edges
        if S is A and wide < .3: continue
        for k in range(n): q = S((26 + k * 5.6, w * (1.2 + .9 * (k % 2))))[0]; f.orb(q[0], q[1], 2.9, 2.2 + .5 * (k % 2), MEAT, .12 - .1 * (k % 2), line=MEAT[1])
    if p['foot']: L = [G(*q) for q in p['foot']]; f.limb(L, (6., 6.4, 6., 4.6, 1.6), MEAT, .06, lambda q, d: -.12 * (np.abs(((q * 7) % 1) - .5) > .4), n=60); f.stroke(L[1:], MEAT[4], .6)
    if p['pearl'] is not None:
        q = B(p['pearl'])[0]
        f.orb(q[0], q[1], 5.6, 5.6, PEARL, .12); f.flat(np.hypot(X - q[0] + 1.8, Y - q[1] + 2) < 1.4, PEARL[3])
        if p['shine']: z = 5 + 8 * p['shine']; dx, dy = np.abs(X - q[0] + 2), np.abs(Y - q[1] + 2.4); f.glow(np.where((dx * dy < 1.6) & (dx + dy < z), 1.05 - .6 * (dx + dy) / z, 0), SHINE)
    if p['eyes'] > .02 or r > .18:
        for u, w, z, s in ((60., 0., 4.6, .5), (45., .6, 5., -.45)):
            k = 1 if wide > .9 else min(1, r * 1.6); q0, q1 = M((u, w))[0], B((u + 1 - 5 * (u < 50), 8 + 17 * r))[0]; q = (q0[0] + (q1[0] - q0[0]) * k, q0[1] + (q1[1] - q0[1]) * k)
            if r > .18: f.orb(q[0], q[1], z + 2.2, z + 2., MEAT, .1)
            f.eye(q[0], q[1], z, z * .92, GAZE, p['eyes'], s * (1 + p['brow']) - (p['a'] - .64) * .4, DARK[0], look=p['look']); f.flat((np.abs(X - q[0] - p['look'][0] * 1.1) < .9) & (np.abs(Y - q[1] - p['look'][1]) < 2.5 * p['eyes']), DARK[0])
    def valve(P, S, sg, lo):
        K = lambda k: S(*[(-2 + (u + 2) * k, 3 * sg + (w - 3 * sg) * k) for u, w in P[1:9]]); rid = np.zeros((H, W))
        for k, c in ((.30, .10), (.42, .12), (.53, .17), (.63, .12), (.72, .20), (.80, .12), (.88, .20), (.95, .10)): rid -= c * 1.5 * tube(K(k), (.9, .8, .6), 60)[0]; rid += c * .9 * tube(K(k + .03), (.6, .6, .5), 60)[0]      # a ridge for every year he has said no
        m = f.form(S(*P), SHELL, 15, lo, .05, add=rid)
        w0 = S((-4, 0), (-7 if sg > 0 else -6, 7 * sg), (1, 13.6 * sg), (9, 15 * sg), (12, 9 * sg), (6, 1 * sg)); e = ring(w0) & m; f.ink(e, CRUST, relief(m, 14) + .1)           # worn to the white where it is oldest
        L = S(*[(u, w) for u, w in P[7:12]]); f.limb(L, (.8, 1.9, 1.9, 1.7, 1.3), LIP, .08 if sg > 0 else -.08, n=60); return m
    lower = valve(LO, B, -1, -.06)
    # the beard: what a mussel holds on with, and what he strokes when he thinks
    n = 13
    for k in [*range(0, n, 2), *range(1, n, 2)]:
        z = k / (n - 1) * (len(p['hair']) - 1); i = min(int(z), len(p['hair']) - 2); e = z - i; x, y = (p['hair'][i][j] * (1 - e) + p['hair'][i + 1][j] * e for j in (0, 1)); y -= 3.4 * ((k * 5) % 4) / 3 if k % 2 else 0
        b = B((49 - k * 2.7, -18.6 - .7 * math.sin(k)))[0]; t = G(x, y); m = ((b[0] + t[0]) / 2 + 2.2 * math.sin(k * 2.2), (b[1] + t[1]) / 2 + 1); f.limb([(b[0], b[1] - 3), m, t], (2.5, 1.8, .55), BEARD, .22 * (k % 2) - .06, n=34, line=BEARD[0])
    upper = valve(UP, A, 1, .05); k = min(1, max(0, (wide - .42) / .8))
    if k: f.form(A((8, 1), (30, 3 + 13 * k), (54, 4 + 16 * k), (74, 3 + 9 * k), (80, 2), (56, .4), (30, .4)), NACRE, 6, .06, .1); f.stroke(A((24, 2 + 7 * k), (46, 3 + 10 * k), (66, 3 + 6 * k)), NACRE[4], .8); f.limb(A((82, 9), (84.4, 4), (78, .8), (56, 2), (30, 1.6)), (.8, 1.6, 1.7, 1.5, 1.2), LIP, .1, n=60)
    for u, w, z in ((38, 27.6, 3.4), (30, 25.4, 2.6), (45, 29.6, 2.4)): q, q1 = A((u, w), (u, w + z * 1.5)); d = A((u - z * 1.3, w - 1), (u + z * 1.3, w - .4)); f.form([d[0], (q1[0] - .9, q1[1]), (q1[0] + .9, q1[1] + .4), d[1]], CRUST, 2, .1, soft=False); f.flat(np.hypot(X - q1[0], Y - q1[1] - .4) < 1., DARK[1])
    if p['sheen'] >= 0: v = (X - CX) * .8 + (Y - GROUND) * .6; g = -88 + 106 * p['sheen']; f.flat((upper | lower) & f.solid & (np.abs(v - g) < 2.1) & (BAYER < .9), SHELL[5]); f.flat((upper | lower) & (np.abs(v - g - 5) < .8), SHELL[4])
    if p['loose']: x, y = p['loose']; q = (CX + x, min(GROUND - 5, GROUND + y)); f.orb(q[0], q[1], 5.6, 5.6, PEARL, .12); f.flat(np.hypot(X - q[0] + 1.8, Y - q[1] + 2) < 1.4, PEARL[3])
    for x, y, z in p['bub']: d = np.hypot(X - CX - x, Y - GROUND - y); f.glow(np.where(np.abs(d - z) < .7, .6, 0) * (~f.solid), SHINE); f.glow((np.hypot(X - CX - x + z * .4, Y - GROUND - y + z * .4) < .8) * .9 * (~f.solid), SHINE)
    f.p = p; return f
def idle(i):
    t, b, l, l2, l3 = sway(i); pk = max(0, math.sin(tau * (t - .55))) ** 1.5                          # halfway through he opens a little more, to see if you have gone
    return figure(a=.64 + .018 * b + .03 * pk, gu=.12 + .02 * l + .10 * pk, gl=.10 + .015 * l + .05 * pk, eyes={9: .4, 10: .1, 11: .5}.get(i, .85), look=(-1.2 + (1.6 * math.sin(tau * 2 * (t - .55)) if .55 < t < 1 else 0), 0.), hair=tuple((x + (1.2 + .3 * k) * math.sin(tau * (t - .1 * k)), y) for k, (x, y) in enumerate(BASE['hair'])), bub=((-52 + 2 * l2, -62 - 34 * ((t * 1.5) % 1), 1.6), (-46 - 2 * l, -66 - 30 * ((t * 1.5 + .5) % 1), 1.1)))
AT = steps(BASE, None, dict(h=(31, -18), a=.60, gu=.03, gl=.02, eyes=.3, brow=1., look=(-1.2, 0)), dict(h=(35, -19), a=.84, gu=.18, gl=.08, eyes=1., rise=.2, hair=((-22, -14), (-18, -8), (-10, -2), (-4, -4), (3, 0), (10, -3))), dict(h=(39, -20), a=1.02, gu=.55, gl=.26, rise=.8, eyes=1.1, pearl=(71, 10), shine=.6, hair=((-14, -20), (-12, -12), (-6, -5), (0, -5), (7, 0), (14, -3))),
    dict(h=(6, -36), a=.26, gu=.72, gl=.36, rise=1., eyes=1.2, look=(-1.6, .6), pearl=(75, 11), hair=((-12, -14), (-6, -8), (4, -3), (12, -6), (20, -8), (28, -14)), bub=((22, -30, 2.4), (34, -44, 1.6), (12, -12, 2.), (44, -26, 1.2))), dict(h=(-8, -25), a=.0, gu=0., gl=0., rise=0., eyes=0., pearl=None, shine=0., foot=None, hair=((-46, -1), (-36, 0), (-24, 0), (-8, -1), (8, -8), (20, -14)), bub=((18, -44, 2.4), (30, -56, 1.6), (4, -56, 2.), (-104, -50, 2.2), (-114, -36, 1.6))),
    dict(h=(-6, -25), a=.04, gu=.05, gl=.03, eyes=.3, look=(-1.2, 0), bub=((16, -58, 2.4), (32, -70, 1.6), (2, -70, 2.), (-102, -64, 2.2), (-116, -48, 1.6), (-92, -74, 1.4))), dict(h=(8, -26), a=.30, gu=.10, gl=.06, eyes=.7, brow=.6, hair=((-40, -8), (-32, -3), (-22, 0), (-10, -4), (2, -6), (12, -10)), bub=((-100, -84, 1.4),)), dict(h=(22, -21), a=.54, gu=.14, gl=.10, hair=((-32, -9), (-26, -4), (-17, 0), (-9, -3), (-1, -1), (7, -4)), eyes=.85, bub=()), dict(h=(28, -19), a=.67, gu=.12, gl=.10, brow=.3, hair=BASE['hair']))
def attack(i):
    if i == 0: return idle(0)
    f = figure(**AT[i])
    if i == 4: dust(f, CX + 36, GROUND - 12, 6, 14, .8, 3); sweep(f, CX - 20, GROUND - 30, 74, 4.35, 3.6, 7, .7)
    if i == 5: f.glow(blast(CX - 95, GROUND - 28, 24, 1., 4) * (~f.solid), SHINE); dust(f, CX - 48, GROUND - 1, 8, 34, .9, 2)
    if i == 6: f.glow(blast(CX - 97, GROUND - 28, 25, .42, 7) * (~f.solid), SHINE); dust(f, CX - 48, GROUND - 2, 8, 40, .6, 2)
    return f
CT = steps(BASE, None, dict(a=.68, gu=.22, gl=.14, eyes=1., brow=0., rise=.1, look=(-.6, -.6)), dict(h=(30, -20), a=.74, gu=.46, gl=.24, rise=.5, pearl=(72, 8), shine=.5, eyes=.9), dict(a=.78, gu=.60, gl=.30, rise=.7, pearl=(74, 11), shine=1.2, eyes=1.), dict(h=(29, -15), a=.50, gu=0., gl=0., rise=0., eyes=0., pearl=None, shine=0., hair=((-30, -4), (-24, 0), (-15, 0), (-7, -1), (1, 0), (8, -1))), dict(h=(29, -17), a=.55, sheen=.05), dict(h=(29, -16.4), a=.53, sheen=.38), dict(h=(29, -17), a=.54, sheen=.70), dict(sheen=1.), dict(sheen=-1., a=.58, gu=.05, gl=.03, eyes=.5, look=(1, 0), brow=.6), dict(h=(29, -19), a=.63, gu=.13, gl=.09, look=(-1.2, 0), eyes=.8, brow=.3, hair=BASE['hair']), None)
def cast(i):
    if i in (0, 11): return idle(0)
    q = i - 4; bub = tuple((-8 + (54 + 5 * q + 6 * (k % 2)) * math.cos(3.5 + k * .37), -36 + (50 + 5 * q + 5 * (k % 3)) * math.sin(3.5 + k * .37), 1.4 + 1.3 * ((k * 5) % 4) / 3) for k in range(9)) if 0 <= q <= 4 else ()
    f = figure(**{**CT[i], 'bub': bub})
    if q in (0, 1):                                                 # clack: air that runs away from the crack
        d = np.hypot(X - CX + 6, (Y - GROUND + 38) * 1.05); an = np.arctan2(Y - GROUND + 38, X - CX + 6); f.glow(np.where((np.abs(d - 54 - 10 * q) < 2.2 - 1.1 * q) & (np.sin(an * 7) > -.3), .95 - .3 * q, 0) * (~f.solid) * (Y < GROUND - 2), SHINE)
    return f
HT = steps(BASE, dict(h=(37, -23), a=.98, gu=.34, gl=.22, eyes=.2, brow=-.8, rise=.3, hair=((-24, -30), (-22, -20), (-14, -10), (-6, -6), (2, -2), (9, -6)), bub=((-40, -60, 2.), (-52, -48, 1.4))), dict(h=(44, -25), a=1.14, gu=.46, gl=.26, eyes=.15, rise=.5, hair=((-22, -44), (-22, -32), (-14, -18), (-4, -10), (6, -4), (14, -8)), bub=((-46, -70, 2.), (-60, -56, 1.4), (-34, -84, 1.6))), dict(h=(40, -21), a=.86, gu=.03, gl=0., rise=0., eyes=0., hair=((-14, -14), (-12, -7), (-6, 0), (0, -3), (6, 0), (12, -2)), bub=((-48, -86, 2.), (-62, -72, 1.4))), dict(h=(34, -18), a=.58, gu=0., gl=0., hair=((-26, -8), (-21, -3), (-12, 0), (-5, -2), (2, 0), (9, -1)), bub=()), dict(h=(31, -19), a=.61, gu=.05, gl=.04, eyes=.6, brow=1., look=(-1.2, 0), hair=BASE['hair']), dict(h=(29, -19), a=.65, gu=.13, gl=.10, eyes=.8, brow=.5), None)
def hurt(i): return idle(0) if i == 6 else figure(**HT[i])
SAG = ((-18., -8.), (-14., -2.), (-8., 0.), (-2., -1.), (4., 0.), (10., -1.))
DT = steps(BASE, dict(HT[0]), dict(HT[1]), dict(h=(38, -21), a=.88, gu=.52, gl=.24, eyes=1.2, brow=-.8, rise=.7, look=(0, -.6), pearl=(72, 10), bub=(), hair=((-20, -16), (-16, -8), (-8, 0), (-2, -3), (4, 0), (11, -2))), dict(h=(36, -20), a=.72, gu=.66, gl=.36, eyes=1., rise=.8, look=(0, .6)), dict(h=(35, -20), a=.52, gu=.96, gl=.40, eyes=.8, rise=.62, foot=((-12, -30), (-22, -35), (-34, -33), (-46, -24), (-52, -14)), pearl=(82, 4), hair=SAG), dict(h=(34, -20), a=.42, gu=1.24, gl=.40, eyes=.55, rise=.5, pearl=None, loose=(-53, -20), foot=((-14, -27), (-26, -30), (-42, -22), (-52, -10), (-58, -2))), dict(a=.40, gu=1.48, gl=.40, eyes=.35, rise=.35, loose=(-62, -10), foot=((-14, -25), (-26, -27), (-43, -20), (-53, -8), (-62, -1))), dict(gu=1.40, rise=.27, eyes=.22, loose=(-72, -5)), dict(gu=1.54, rise=.22, eyes=.14, loose=(-80, -7)), dict(gu=1.50, eyes=.08, rise=.19, loose=(-86, -5)), dict(gu=1.52, loose=(-89, -5)))
def death(i):
    f = figure(**DT[min(i, len(DT) - 1)])
    if i in (9, 10): x, y = CX - 88, GROUND - 7; f.glow(np.where(((np.abs(X - x) < .8) & (np.abs(Y - y) < 7 - 3 * (i - 9))) | ((np.abs(Y - y) < .8) & (np.abs(X - x) < 7 - 3 * (i - 9))), .9, 0), SHINE)          # the only thing he leaves
    f.gone = {11: .10, 12: .27, 13: .47, 14: .68, 15: .90, 16: 9}.get(i, 0); return f
CLIPS = dict(idle=(idle, 24), attack=(attack, 10), cast=(cast, 12), hurt=(hurt, 7), death=(death, 17)); STRIKES = dict(attack=[5]); VOICE, LIGHT, BITS = 'mimic', SHINE, SHELL
