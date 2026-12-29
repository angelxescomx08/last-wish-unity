"""Chambelán de Hielo: one line of ice from his heels to his nose, served on a ruff. You are not in the diary."""
import kit; CANVAS = (296, 172, 172, 150); kit.canvas(*CANVAS)
from kit import *
COAT = ramp('070917', '131a3c', '223066', '3b5292', '7590cc'); RUFF = ramp('2b3560', '64769f', 'a9bcd4', 'e0ecf3', 'ffffff'); ICE = ramp('0f3354', '24709c', '54b2d2', 'a4e6ee', 'f0ffff'); GOLD = ramp('4a2410', 'a0621c', 'e0a030', 'ffdc6a', 'fffbd0')
PAPER = ramp('5a4450', 'a88a74', 'e0c898', 'fbeec6'); SASH = ramp('340a1e', '861a34', 'd23c48', 'f88a72'); SHOE = ramp('0a0812', '241d34', '4e4562'); EYES = ramp('1c3a6e', '2f77b8', '58b9e6', 'aeeaff', 'ffffff')
PALETTE = COAT + RUFF + ICE + GOLD + PAPER + SASH + SHOE + SMOKE
#  rot: the whole man, stiff, about his heels; hip: he folds at the waist, like a ruler; sq: how tall he is left; head: moved and turned; ruf: ruff (dx, dy, turn, how flat 1..); h, sa, g: hand of the staff, how the staff leans, how far up it he holds; e: elbow; h2, e2: the other hand; roll: how the diary hangs (swing, length); keys; door: how far out of the floor, how many locks are shut; crack; pud: puddle
BASE = dict(x=0., y=0., rot=0., hip=0., sq=1., wide=1., head=(0., 0., 0.), ruf=(0., 0., .06, 1.), wave=0., h=(-29., -52.), sa=.02, g=53., e=(-17., -47.), h2=(21., -50.), e2=(17., -44.), roll=(0., 1.), keys=0., eyes=.5, brow=0., jaw=0., look=0., s1=(-6., 0.), s2=(6., 0.), door=0., locks=0, stuck=None, pud=0., drip=0., tail=0., sheets=(), back=0)
def figure(**kw):
    p = dict(BASE); p.update(kw); f = Fig()
    def at(q):                                                    # he does not bend: he folds at the hips and turns on his heels, all in one piece
        x, y = q[0] * p['wide'], q[1] * p['sq']; k = ease((-y - 24) / 26.) * p['hip']; c, s = math.cos(k), math.sin(k); x, y = x * c - (y + 34) * s, x * s + (y + 34) * c - 34; c, s = math.cos(p['rot']), math.sin(p['rot'])
        return (CX + p['x'] + x * c - y * s, min(GROUND + .6, GROUND - p['y'] + x * s + y * c)) + tuple(q[2:])
    n0, ca, sa = at((0, -69)), math.cos(p['rot'] + p['hip']), math.sin(p['rot'] + p['hip'])
    top = lambda q: (n0[0] + q[0] * ca - (q[1] + 69) * sa, n0[1] + q[0] * sa + (q[1] + 69) * ca) + tuple(q[2:])       # ruff and head keep their size, however little of him is left
    P = lambda *L: [at(q) for q in L]; F = lambda x, y: (CX + x, min(GROUND + .6, GROUND + y))
    if p['pud'] > .02: z = p['pud']; f.form([F(p['x'] + x * z, y) for x, y in ((-34, .6), (-30, -2), (-16, -3.4), (2, -3), (18, -3.8), (32, -2), (37, .6))], ICE, 2, .12)
    def staff(b, a, lo=0.):                                       # b: its foot; a: how it leans
        dx, dy = math.sin(a), -math.cos(a); Q = lambda *L: [(b[0] + dx * u - dy * v, b[1] + dy * u + dx * v) + tuple(w) for u, v, *w in L]; f.limb(Q((0, 0), (50, 0), (98, 0)), (1.6, 1.6, 1.7), SHOE, .30 + lo, n=90); f.stroke(Q((2, -.6), (96, -.6)), COAT[4], .45)
        for u in (3, 34, 72, 92): q = Q((u, 0))[0]; f.orb(q[0], q[1], 2.5, 1.8, GOLD, .12, rot=a)
        q = Q((102, 0))[0]
        for k in range(6): n = a + k * math.pi / 3; m = (q[0] + math.sin(n) * 8, q[1] - math.cos(n) * 8); f.limb([q, m], (1.5, 1.), GOLD, .2, n=14, line=GOLD[0])                     # a snowflake, in gold
        for k in range(6): n = a + k * math.pi / 3; m = (q[0] + math.sin(n) * 5.6, q[1] - math.cos(n) * 5.6); f.stroke([(m[0] + math.cos(n) * 2.6 + math.sin(n) * 1.6, m[1] + math.sin(n) * 2.6 - math.cos(n) * 1.6), m, (m[0] - math.cos(n) * 2.6 + math.sin(n) * 1.6, m[1] - math.sin(n) * 2.6 - math.cos(n) * 1.6)], GOLD[3], .6)
        f.orb(q[0], q[1], 2.6, 2.6, ICE, .24, line=GOLD[0])
    # his legs: two canes in white stockings
    def leg(s, lo):
        hx_ = 3.4 if s[0] < 0 else 4.4; a = P((math.copysign(hx_, s[0]), -30))[0]; k = P((s[0] * .8, -17))[0]; b = P((s[0], s[1] - 4.6))[0]; f.limb([a, ((a[0] + k[0]) / 2, (a[1] + k[1]) / 2), k, ((k[0] * .6 + b[0] * .4) + 1.1, (k[1] * .6 + b[1] * .4)), b], (3.4, 3., 2.5, 3., 1.7), RUFF, lo, n=34)
        q = P((s[0] * .82, -19))[0]; f.form([(q[0] - 3.4, q[1] - 1.6), (q[0] + 3.4, q[1] - 1.6), (q[0] + 3.4, q[1] + 1.2), (q[0] - 3.4, q[1] + 1.2)], SASH, 2, .1); f.slab([(q[0] - 3, q[1] + 1), (q[0] - 1.4, q[1] + 1), (q[0] - 3.4, q[1] + 6)], SASH, .7)
        x, y = b[0], b[1] + 4.6; f.form([(x + 2.6, y - 6), (x + 3.4, y + .5), (x + 1, y + .5), (x - .6, y - 2), (x - 4, y + .5), (x - 11, y + .5), (x - 10.4, y - 2.4), (x - 5, y - 4), (x - 2, y - 6)], SHOE, 3, .12 + lo); f.orb(x - 3.4, y - 4.4, 1.9, 1.7, GOLD, .2)
    leg(p['s2'], -.2); leg(p['s1'], .02)
    # the coat: a tube, buttoned to the last button
    tl = p['tail']; f.form(P((6, -36), (13, -32), (17 + 5 * tl, -20 - 4 * tl), (18 + 9 * tl, -11 - 7 * tl, 1), (11 + 6 * tl, -13 - 4 * tl), (7, -22)), COAT, 4, -.2)
    c = f.form(P((-9, -68), (-10.6, -58), (-9.4, -46), (-8.6, -38), (-11, -28), (-13.4, -20.6, 1), (-4, -18.6), (4, -19), (12.6, -21.6, 1), (11, -30), (9.4, -38), (10.4, -48), (11.4, -58), (10, -68)), COAT, 8, .02)
    f.stroke(P((-3.6, -66), (-3.8, -44), (-5, -19)), COAT[0], .9); f.stroke(P((-2.4, -66), (-2.6, -44), (-3.8, -19)), COAT[4], .5); f.stroke(P((6, -40), (7, -30), (8, -21)), COAT[1], .8); f.stroke(P((-8.6, -36), (-9.4, -28), (-10.4, -21)), COAT[1], .7)
    for y in (-62, -56.4, -50.8, -45.2, -39.6, -31, -25.4):
        for x in (-6.6, -.4): q = P((x, y))[0]; f.orb(q[0], q[1], 1.2, 1.2, GOLD, .16, line=COAT[0])
    f.form(P((9.6, -62), (10.6, -57), (-2, -46), (-9, -41), (-9.6, -45.4), (-1, -52)), SASH, 2, .08); f.stroke(P((9, -60), (-1, -49.6), (-8.6, -44)), SASH[3], .5)
    f.form(P((-9.2, -39.6), (0, -37.6), (9.8, -39.4), (9.8, -35.8), (0, -34), (-9.2, -36)), SHOE, 2, .2); q = P((-3, -36.8))[0]; f.orb(q[0], q[1], 2.3, 2.1, GOLD, .16)
    # three keys on his belt, for three locks
    if p['locks'] < 3:
        a = P((7.6, -36))[0]; kx, ky = a[0] + 3 * p['keys'], a[1] + 6; f.stroke([a, (kx, ky)], GOLD[1], .6); f.flat(np.abs(np.hypot(X - kx, Y - ky) - 2.2) < .65, GOLD[2])
        for n in range(3 - p['locks']): u = kx - 3 + 3 * n; z = 1.4 * p['keys'] + (n - 1) * .8; f.stroke([(u * .5 + kx * .5, ky + 2), (u + z, ky + 8.6)], GOLD[3 - n % 2], .7); f.flat((np.abs(X - u - z - 1.2) < 1.1) & (np.abs(Y - ky - 8) < 1.1), GOLD[2])
    def arm(sh, e, h, lo):                                        # a thin sleeve and a fall of lace; the hand is ice, and long
        a, b, c = P(sh, e, h); f.limb([a, ((a[0] + b[0]) / 2, (a[1] + b[1]) / 2 + .8), b, ((b[0] + c[0]) / 2, (b[1] + c[1]) / 2), c], (4.4, 4., 3.8, 3.2, 2.8), COAT, lo, n=34); u = math.atan2(c[1] - b[1], c[0] - b[0]); x, y = math.cos(u), math.sin(u); n = (-y, x) if x > 0 else (y, -x)
        f.form([(c[0] - x * 4 - n[0] * 3.6, c[1] - y * 4 - n[1] * 3.6), (c[0] + x * 1.4 - n[0] * 3, c[1] + y * 1.4 - n[1] * 3), (c[0] + x * 1.6 + n[0] * 3, c[1] + y * 1.6 + n[1] * 3), (c[0] + x * 1 + n[0] * 8, c[1] + y * 1 + n[1] * 8), (c[0] - x * 2 + n[0] * 6, c[1] - y * 2 + n[1] * 6), (c[0] - x * 4.6 + n[0] * 8, c[1] - y * 4.6 + n[1] * 8), (c[0] - x * 5 + n[0] * 3, c[1] - y * 5 + n[1] * 3)], RUFF, 2, .1 + lo); f.stroke([(c[0] - x * 4.4 - n[0] * 3, c[1] - y * 4.4 - n[1] * 3), (c[0] - x * 4.6 + n[0] * 3, c[1] - y * 4.6 + n[1] * 3)], GOLD[2], .8); return (c[0] + x * 4, c[1] + y * 4)
    # the diary: it goes down to the floor and on
    if p['roll']:
        c = arm((9, -62), p['e2'], p['h2'], -.14); sw, ln = p['roll']; x0, y0 = c[0] + 1, c[1]; yb = min(GROUND - 2.6, y0 + 46 * ln); L = [(x0, y0 - 4), (x0 + sw * 2, y0 + (yb - y0) * .33), (x0 + sw * 5 - 1, y0 + (yb - y0) * .7), (x0 + sw * 7 + 1, yb)]; w = 6.4; k = [curve(L, t / 12) for t in range(13)]
        f.form([(q[0] - w, q[1]) for q in k] + [(q[0] + w, q[1]) for q in k[::-1]], PAPER, 4, .14)
        for n in range(1, 12):
            q = k[n]; u = (3.6, 2.2, 4.4, 1.4, 3.)[n % 5]; f.stroke([(q[0] - 3, q[1]), (q[0] - 3 + 1.8 * u, q[1])], PAPER[1], .45); f.flat((np.abs(X - q[0] + 5) < .6) & (np.abs(Y - q[1]) < .6), SASH[2])
        e = k[-1]; f.orb(e[0], e[1], w + 1, 2.4, PAPER, .16); f.orb(e[0] + w + .4, e[1], 1.7, 2.2, PAPER, -.1); f.stroke([(e[0] - w + 1, e[1] + .6), (e[0] + w - 2, e[1] + .6)], PAPER[1], .5); q = k[8]; f.orb(q[0] + 3, q[1] + 2, 2.5, 2.4, SASH, .14)
        f.form([(c[0] - 4, c[1] - 2.6), (c[0] + 3, c[1] - 3.6), (c[0] + 4.4, c[1] - .6), (c[0] + 1, c[1] + 1.8), (c[0] - 4, c[1] + 1.6)], ICE, 2, 0.)
        for n in range(3): f.stroke([(c[0] - 2 + n * 2.2, c[1] - 2), (c[0] - 1.4 + n * 2.2, c[1] + 2.6)], ICE[1], .5)
    def near():
        b = p['h'] if p['stuck'] is None else None
        if b: q = at(b); a = p['sa']; foot = (q[0] - math.sin(a) * p['g'], q[1] + math.cos(a) * p['g']); staff(foot, a)
        c = arm((-8, -62), p['e'], p['h'], .06); f.form([(c[0] - 3.4, c[1] - 3.4), (c[0] + 1.6, c[1] - 4), (c[0] + 3.4, c[1] - 1), (c[0] + 2.4, c[1] + 3.6), (c[0] - 2.6, c[1] + 3.6), (c[0] - 4.4, c[1])], ICE, 3, .1)
        for n in range(3): f.stroke([(c[0] - 3.6, c[1] - 2 + 2.2 * n), (c[0] + 1.6, c[1] - 2.2 + 2.2 * n)], ICE[1], .5)
    if p['back']: near()
    # --- the ruff, that is a plate, and the head served on it
    rx, ry, rr, fl = p['ruf']; R_ = about((0, -69), rr, (rx, ry)); M = lambda q: top(R_((q[0], q[1] - 69))); RX, RY = 28.5, 9. * fl; HD = about((0, -72), p['head'][2], p['head'][:2]); K = lambda *L: [top(R_(HD(q))) for q in L]
    def pleats(ks, lo):
        for k in ks: n = tau * k / 26; q = M((math.cos(n) * RX * .93, math.sin(n) * RY + .9 * math.sin(n * 3 + p['wave'] * tau))); f.orb(q[0], q[1], 3.4, 2.9 + 1.1 * abs(math.sin(n)), RUFF, lo + .06 * math.cos(n + 2.4), line=RUFF[0]); f.flat(np.hypot((X - q[0]) / 1.1, (Y - q[1]) / 1.) < 1, RUFF[1])
    def plate():
        pleats(range(13, 26), -.06); f.form([M((math.cos(tau * k / 16) * RX * .92, math.sin(tau * k / 16) * RY * .9 - 1)) for k in range(16)], RUFF, 6, .02)
        for k in range(26): n = tau * k / 26; f.stroke([M((math.cos(n) * 9, math.sin(n) * RY * .3 - 1)), M((math.cos(n) * RX * .86, math.sin(n) * RY * .84 - .6))], RUFF[1 if k % 2 else 3], .5)
    plate(); face(f, p, K); pleats(range(0, 14), .08); beard(f, p, K)
    if p['stuck']: staff(F(p['stuck'][0], p['stuck'][2]), p['stuck'][1])
    if p['sq'] > .45 and not p['back']: near()
    if p['door'] > .02: doors(f, p, F)
    for x, y, r in p['sheets']: x, y = CX + x, min(GROUND - 1, GROUND + y); f.slab([(x - 3 * math.cos(r), y - 3 * math.sin(r)), (x + 3 * math.cos(r) , y + 3 * math.sin(r)), (x + 3 * math.cos(r) + 2, y + 3 * math.sin(r) + 3), (x - 3 * math.cos(r) + 2, y - 3 * math.sin(r) + 3)], ICE, .85, .2)
    f.p = p; return f
def face(f, p, K):
    j, o = p['jaw'], min(1.1, p['eyes'])
    for a, b, c in (((3, -94), (12, -103), (7, -90)), ((5, -90), (17, -96), (8, -86)), ((6, -86), (17, -87.6), (8, -81))): f.slab(K((a[0], a[1]), b, c), ICE, .72, .4, line=ICE[0])                         # hair, combed back and left there
    h = f.form(K((-8.4, -84), (-8.6, -92), (-5, -99), (2, -101), (8, -97), (9.4, -89), (8, -80), (4, -73), (-2, -70.6), (-7, -74)), ICE, 7, .04); f.form(K((5.6, -88), (9.6, -89), (10, -84), (6.6, -82)), ICE, 2, 0.); f.stroke(K((7, -86.4), (8.4, -85)), ICE[1], .6)
    f.stroke(K((-2, -99), (2, -96), (1, -93.4)), ICE[4], .6); f.stroke(K((5, -97), (6.4, -93)), ICE[4], .5)
    f.form(K((-5.6, -88), (-10, -84.4), (-17, -80.6), (-17.6, -78.4), (-14, -77.6), (-7, -78.8), (-4, -81)), ICE, 3, .14); f.stroke(K((-14, -78), (-7.6, -79.4)), ICE[1], .7); f.slab(K((-17.4, -79), (-15.4, -78.4), (-16.8, -71.6 - 2 * p['drip'])), ICE, .9)               # and an icicle at the end of the nose
    for e, w in ((-6.4, 2.3), (1.8, 3.2)):
        q = K((e, -87.4))[0]; g = np.hypot((X - q[0]) / w, (Y - q[1]) / 2.9) < 1; f.flat((np.hypot((X - q[0]) / (w + .9), (Y - q[1]) / 3.6) < 1) & h, ICE[0]); y = q[1] + 2.9 - 5.8 * o; f.glow(np.where(g & h & (Y > y), .92, 0), EYES); f.flat(g & h & (Y > y) & (np.abs(X - q[0] - p['look'] + .8) < 1.) & (np.abs(Y - q[1] - .8) < 1.7), ICE[0]); f.flat((np.hypot((X - q[0]) / (w + .4), (Y - q[1] + .6) / 3.4) < 1) & h & (Y < y - .4), ICE[2]); f.flat((np.abs(X - q[0]) < w + .2) & (np.abs(Y - y) < .55) & h, ICE[0])
    b = 2 * p['brow']; f.form(K((-11, -93 - b), (-7, -93.6 - b), (-3.4, -91 - b * .5), (-3.6, -89.8 - b * .5), (-7, -91.6 - b)), RUFF, 2, .2, line=ICE[0]); f.form(K((-1.8, -91 - b * .7), (3, -94.2 - b * 1.2), (9, -93.4 - b), (12, -96 - b, 1), (8, -91.6 - b), (3, -92 - b * 1.2), (-1.4, -89.6 - b * .7)), RUFF, 2, .2, line=ICE[0])
    if j > .2: f.flat(ring(K((-6.6, -76.6), (-3, -77.4), (1, -76.6), (1.4, -74 + j * 2), (-3, -72.6 + j * 2.4), (-6.4, -74 + j * 2))), COAT[0])
    else: f.stroke(K((-6.4, -75.4), (-2.6, -76.2), (1.4, -74.8)), ICE[0], .8)
def beard(f, p, K):                                               # moustache and goatee: icicles, waxed
    j = p['jaw']; f.form(K((-4, -78), (-9, -77), (-14.6, -73.4, 1), (-9, -74.8), (-4, -76)), RUFF, 2, .12, line=ICE[0]); f.form(K((-3.4, -78), (2, -77), (8, -72.6, 1), (2, -74.6), (-3, -76)), RUFF, 2, .1, line=ICE[0])
    d = 2.6 * j if j > .2 else 0
    for a, b, l in ((1.4, 4.4, 5), (-6.6, -4, 6), (-1.4, 2, 10), (-4.4, -1, 14)): f.slab(K((a, -73 + d), (b, -73 + d), ((a + b) / 2 - .8, -72 + l + d)), RUFF, .8, .35, line=ICE[0])
def doors(f, p, F):                                               # two leaves of ice with three locks. He stays inside
    z = p['door']; y0 = 100 * (1 - z); Q = lambda *L: [(CX - 44 + q[0], GROUND + q[1] + y0) + tuple(q[2:]) for q in L]; cut = Y < GROUND + .8
    f.form(Q((-25, 2), (-25, -58), (-22, -76), (-13, -90), (0, -100, 1), (13, -90), (22, -76), (25, -58), (25, 2)), COAT, 3, .1, cut=cut)
    for s in (-1, 1):
        m = f.form(Q((s * 1, 2), (s * 1, -93), (s * 10, -86), (s * 18, -74), (s * 21, -58), (s * 21, 2)), ICE, 6, .04 if s < 0 else -.08, cut=cut)
        for y in (-70, -44, -18): f.form([q for q in Q((s * 21, y - 2.4), (s * 8, y - 2), (s * 4, y - 5, 1), (s * 6, y), (s * 4, y + 5, 1), (s * 8, y + 2), (s * 21, y + 2.4))], GOLD, 2, .02 if s < 0 else -.1, cut=cut)
        for y0_, y1 in ((-64, -51), (-38, -25), (-12, 0)): L = Q((s * 6, y0_), (s * 17, y0_), (s * 17, y1), (s * 6, y1)); f.stroke(L[:2] + [L[2]], ICE[4], .5, m); f.stroke([L[0], L[3], L[2]], ICE[1], .6, m); f.stroke([L[0], ((L[0][0] + L[2][0]) / 2 + 2, (L[0][1] + L[2][1]) / 2), L[2]], ICE[3], .45, m)
    f.stroke(Q((0, 0), (0, -94)), COAT[0], .8, cut & f.solid)
    for n, y in enumerate((-60, -40, -20)):
        a, b = Q((0, y))[0]
        if b > GROUND - 4: continue
        f.form([(a - 4.6, b - 5), (a + 4.6, b - 5), (a + 4.6, b + 2), (a, b + 6), (a - 4.6, b + 2)], GOLD, 3, .16); f.flat(np.hypot(X - a, Y - b + 1.4) < 1.6, COAT[0]); f.flat((np.abs(X - a) < .8) & (np.abs(Y - b - 1.6) < 2.2), COAT[0])
        if n < p['locks']: f.limb([(a, b - .6), (a, b + 7.6)], (1.1, 1.1), GOLD, .2, n=12); f.flat(np.abs(np.hypot(X - a, Y - b - 9.6) - 2.2) < .8, GOLD[3])
    for x, l in ((-20, 9), (-12, 6), (9, 8), (17, 11)): q = Q((x - 1.6, -96 + abs(x) * 1.1), (x + 1.6, -96 + abs(x) * 1.1)); f.slab(q + [((q[0][0] + q[1][0]) / 2, q[0][1] + l)], RUFF, .85, .3, line=ICE[0])
def idle(i):
    t, b, l, l2, l3 = sway(i); g = ease((i - 10) / 2.) * (1 - ease((i - 17) / 3.)); tap = {12: 2., 13: 5., 14: 6., 15: 0.}.get(i, 0.); jolt = {15: 1.6, 16: -.8, 17: .4}.get(i, 0.)          # he never moves; at most he knocks once on the floor, for silence
    return figure(sq=1 + .008 * b, head=(-.3 * g, -.5 * b - .5 * g, .015 * l2 + .13 * g), ruf=(.2 * l, -.4 * b + jolt, .06 + .014 * l2, 1 + .05 * l), wave=t * 2, h=(-29, -52 - .5 * b - tap), e=(-17 - .1 * tap, -47 - .5 * tap), sa=.02 + .006 * tap, h2=(21, -50 - .7 * l), roll=(.45 * l3 + .3 * jolt, 1.), keys=.5 * l3 + jolt, eyes={5: .2, 6: 0., 7: .25}.get(i, .5 + .06 * g), look=-.3 * g, brow=.7 * g, tail=.12 + .12 * l3, drip=(i % 24) / 24. if i else 0.)
AT = steps(BASE, None, dict(rot=.03, h=(-29, -62), e=(-19, -52), head=(0, -1, .16), brow=.7, eyes=.45, tail=0.), dict(back=1, rot=.10, hip=.08, h=(-24, -80), e=(-22, -64), sa=.55, g=56, head=(0, -1, .10), brow=-.4, eyes=.8, roll=(-.6, .95), keys=-1, tail=-.2, ruf=(0, 0, .02, 1.)), dict(rot=.15, hip=.16, h=(-12, -92), e=(-22, -76), sa=1.15, g=50, head=(-1, 0, 0.), brow=-1., eyes=.95, roll=(-1.2, .9), keys=-1.5, ruf=(0, 1, -.04, 1.05)),
    dict(back=0, x=-20, y=5, rot=-.20, hip=-.14, h=(-31, -82), e=(-25, -68), sa=-.55, g=40, head=(-1, 0, -.05), jaw=1., eyes=1.05, roll=(2.4, .8), h2=(24, -58), e2=(20, -50), keys=2, tail=.8, ruf=(1, -2, .16, 1.1), s2=(12, -5)), dict(x=-30, y=0, rot=-.17, hip=-1.02, h=(-33, -66), e=(-22, -58), sa=-1.98, g=38, head=(-1, 0, .30), jaw=.9, roll=(3.4, .5), h2=(20, -66), e2=(20, -54), keys=1.2, tail=1.4, ruf=(1, 0, .10, 1.25), s1=(-9, 0), s2=(13, 0), sheets=((-112, -14, .4), (-126, -22, 1.2), (-98, -26, 2.), (-134, -8, 2.6))), dict(x=-30, hip=-.94, sa=-1.90, ruf=(-1, 0, -.02, 1.), tail=.9, jaw=.4, keys=-.6, roll=(1.4, .6), sheets=((-116, -20, .9), (-136, -26, 1.8), (-94, -34, 2.5), (-146, -6, 3.))),
    dict(x=-22, rot=-.08, hip=-.42, h=(-33, -62), e=(-20, -54), sa=-1.0, g=44, head=(0, 0, .18), jaw=0., eyes=.7, brow=0., tail=.3, keys=-1, roll=(-.6, .9), h2=(21, -54), ruf=(0, 0, .04, 1.), s2=(9, 0), sheets=((-118, -1, 0.), (-142, -1, .4), (-92, -8, 3.))), dict(x=-11, rot=-.02, hip=-.08, h=(-31, -60), e=(-18, -51), sa=-.30, g=50, head=(0, -1, .20), eyes=.4, brow=.7, tail=0., keys=.6, roll=(.8, 1.), h2=(21, -50), e2=(17, -44), s1=(-7, 0), s2=(7, 0), sheets=()), dict(x=-3, rot=0., hip=0., h=(-29, -55), e=(-17, -48), sa=-.04, g=53, head=(0, -1, .14), brow=.6, eyes=.45, s1=(-6, 0), s2=(6, 0), ruf=(0, 0, .06, 1.), keys=0., roll=(.3, 1.)))
def behind(f, draw):
    lit, light = f.lit.copy(), f.light.copy(); draw(); f.lit[f.solid] = lit[f.solid]; f.light[f.solid] = light[f.solid]
def attack(i):
    f = idle(0) if i == 0 else figure(**AT[i])
    if i == 4: behind(f, lambda: sweep(f, CX - 34, GROUND - 72, 66, 5.7, 3.9, 15, 1.))
    if i == 5: behind(f, lambda: [sweep(f, CX - 52, GROUND - 58, 76 - 6 * k, 4.6, 2.75, 3.6, 1.) for k in range(3)]); f.glow(blast(CX - 122, GROUND - 8, 17, 1.05, 3, .9) * (~f.solid), EYES); dust(f, CX - 118, GROUND - 1, 6, 16, .8, 2, RUFF)
    if i == 6: f.glow(blast(CX - 124, GROUND - 10, 17, .4, 5, .9) * (~f.solid), EYES); dust(f, CX - 118, GROUND - 2, 6, 20, .6, 2, RUFF)
    return f
CT = steps(BASE, None, dict(head=(0, -1, .16), brow=.9, eyes=.35, h=(-28, -60), e=(-18, -50), look=-.4), dict(h=(-26, -68), e=(-19, -55), sa=.08, head=(0, -2, .20), ruf=(0, -1, .06, 1.), x=2), dict(x=6, h=(-24, -52), e=(-15, -46), sa=.02, head=(0, 1, -.04), eyes=.7, brow=-.6, ruf=(0, 2, .08, .9), jaw=.8, door=.26, locks=0), dict(x=10, door=.80, jaw=.4, head=(0, 0, .05), h=(-22, -53)), dict(x=12, door=1., locks=1, jaw=0., brow=.2, eyes=.55, head=(0, -1, .12), ruf=(0, 0, .06, 1.), keys=1.), dict(locks=2, keys=-1., head=(0, -1, .15), brow=.6), dict(locks=3, eyes=.12, brow=1., head=(0, -2, .22)), dict(eyes=.12, head=(0, -2, .24)), dict(door=.55, locks=3, eyes=.5, x=9, head=(0, -1, .16)), dict(door=.14, x=4, locks=0, h=(-26, -52), e=(-16, -46), brow=.5, head=(0, -1, .10), keys=.6), None)
def cast(i):
    if i in (0, 11): return idle(0)
    f = figure(**CT[i])
    if 3 <= i <= 9:
        if i in (3, 4, 9): dust(f, CX - 44, GROUND - 1, 8, 30, .9 if i < 5 else .6, 2, RUFF)
        f.air &= Y < GROUND + 1
        g = {4: .5, 5: .7, 6: .85, 7: 1., 8: .7}.get(i, 0); an = np.arctan2(Y - GROUND + 46, X - CX + 44); d = np.hypot((X - CX + 44) * 1.5, Y - GROUND + 46)
        if g: f.glow(np.where((d > 58) & (d < 58 + 15 * g) & (np.abs(np.sin(an * 9)) * d < 5.5 - (d - 58) * .25) & (Y < GROUND - 4), g * (1.1 - (d - 58) / 30), 0) * (~f.solid), EYES)
        for n in range(3):                                         # each lock shines when it shuts
            k = {5 + n: 1., 6 + n: .55}.get(i, 0) if i < 9 else 0
            if k: x, y = CX - 44, GROUND - 60 + 20 * n; q = np.hypot(X - x, Y - y); f.glow(np.where((q > 7) & (q < 7 + 4 * k) & (np.abs(np.sin(np.arctan2(Y - y, X - x) * 4)) > .8), k, 0), EYES); f.glow(np.where(np.hypot(X - x, Y - y + 1.4) < 1.8 * k, .95, 0), EYES)
    return f
HT = steps(BASE, dict(x=5, rot=.13, hip=.10, head=(4, -3, .34), ruf=(1, -5, .42, 1.2), wave=.2, jaw=1.1, eyes=1.1, brow=1.4, h=(-35, -62), e=(-22, -56), sa=-.22, g=56, h2=(24, -62), e2=(19, -52), roll=(-2.6, .8), keys=-2, tail=-.5, s1=(-9, -4), sheets=((-22, -88, .5), (-32, -72, 1.4), (-26, -56, 2.3))), dict(x=11, rot=.22, hip=.12, head=(6, -4, .48), ruf=(2, -7, .58, 1.3), sa=-.32, h=(-36, -66), jaw=1.2, roll=(-3.4, .7), h2=(26, -68), s1=(-12, -9), sheets=((-32, -92, .9), (-46, -70, 1.9), (-38, -44, 2.8))), dict(x=10, rot=.05, hip=-.10, head=(1, 0, .10), ruf=(0, 1, .0, .9), jaw=.5, eyes=.95, brow=.8, h=(-32, -56), e=(-19, -49), sa=-.10, g=54, h2=(22, -52), e2=(17, -45), roll=(2.4, .95), keys=1.6, tail=.8, s1=(-6, 0), sheets=((-40, -48, 2.), (-56, -30, .4), (-44, -10, 1.))), dict(x=6, rot=-.02, hip=-.04, head=(0, 1, -.04), ruf=(0, 0, .12, 1.), jaw=0., eyes=.35, brow=-1., h=(-30, -53), sa=0., g=53, roll=(-1.2, 1.), keys=-.8, tail=0., sheets=((-46, -1, 0.), (-62, -1, 0.))), dict(x=3, rot=0., hip=0., head=(0, 0, .06), ruf=(0, 0, .05, 1.), eyes=.4, brow=-.6, h=(-29, -52), e=(-17, -47), sa=.02, h2=(21, -50), e2=(17, -44), roll=(.6, 1.), keys=.4, sheets=()), dict(x=1, head=(0, -1, .10), brow=.3, eyes=.45, roll=(.2, 1.), keys=0.), None)
def hurt(i): return idle(0) if i == 6 else figure(**HT[i])
# he loses his composure, and with it everything else: he melts inside the clothes until there is only a head served on its plate
DT = steps(BASE, dict(HT[0]), dict(HT[1]), dict(x=9, rot=0., hip=0., head=(0, 0, .02), ruf=(0, 0, .06, 1.), eyes=1.1, brow=1.4, jaw=.3, h=(-31, -53), e=(-18, -48), sa=.02, g=53, h2=(21, -50), e2=(17, -44), roll=(.8, 1.), keys=.6, tail=0., s1=(-6, 0), pud=.3, drip=1., wave=.3, sheets=()), dict(sq=.94, stuck=(-22., .02, 0.), h=(-31, -52), head=(0, 0, -.06), look=-.6, eyes=1., pud=.5, jaw=0., wave=.4), dict(sq=.80, wide=1.04, h=(-31, -50), head=(0, 0, .0), look=.4, eyes=.95, pud=.7, roll=(1.2, 1.), wave=.5), dict(sq=.62, wide=1.10, h=(-30, -46), head=(0, 0, .06), brow=.6, eyes=.8, look=0., pud=.85, wave=.6), dict(sq=.44, wide=1.18, head=(0, 0, .10), brow=.2, eyes=.7, pud=1., ruf=(0, 0, .03, 1.), wave=.7), dict(sq=.28, wide=1.26, ruf=(0, 0, .10, 1.05), eyes=.55, stuck=(-22., -.10, 0.), pud=1.1, wave=.8), dict(sq=.17, wide=1.34, ruf=(0, 2, -.05, .9), eyes=.5, stuck=(-22., -.42, 0.), pud=1.16, wave=.9), dict(sq=.12, wide=1.36, ruf=(0, 0, .02, 1.), eyes=.35, stuck=(-24., -1.05, 0.), pud=1.2, wave=1.), dict(eyes=.15, stuck=(-26., -1.52, -3.), wave=1.02), dict(eyes=0., stuck=(-26., -1.55, -2.), head=(0, 0, .04)))
def death(i):
    f = figure(**DT[min(i, len(DT) - 1)])
    if i in (10, 11): dust(f, CX - 90, GROUND - 1, 6, 34, .8 if i == 10 else .5, 3, RUFF)
    f.gone = {11: .10, 12: .27, 13: .47, 14: .68, 15: .90, 16: 9}.get(i, 0); return f
CLIPS = dict(idle=(idle, 24), attack=(attack, 10), cast=(cast, 12), hurt=(hurt, 7), death=(death, 17)); STRIKES = dict(attack=[5]); VOICE, LIGHT, BITS = 'frosthunter', EYES, ICE
