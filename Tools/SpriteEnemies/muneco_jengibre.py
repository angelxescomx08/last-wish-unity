"""Muñeco de Jengibre: somebody took one bite, did not like him, and put him back on the plate. He has not forgotten."""
import kit; CANVAS = (264, 160, 158, 138); kit.canvas(*CANVAS)
from kit import *
COOKIE = ramp('2b1118', '5e2b1e', '95511f', 'c17a32', 'e4a552', 'f8d08c'); CRUMB = ramp('6e3a1c', 'b0702e', 'e2ae66', 'fbe2a8'); ICING = ramp('6c5f86', 'b3aac8', 'e9e4ee', 'ffffff'); CANDY = ramp('4c0a20', 'a21a32', 'e43a46', 'ff8d84'); GUM = ramp('0d3a30', '1d7f4a', '58cc66', 'c6ff9e'); EYE = ramp('7a1608', 'e04a18', 'ffb648', 'fff6cc'); BLACK = ramp('0d060d', '26101a'); SMOKY = ramp('4a3a44', '75606a', 'a8949a', 'd8c8c4')
PALETTE = COOKIE + CRUMB + ICING + CANDY + GUM + BLACK + SMOKY
#  head: where it goes and its turn; h, e: hand and elbow of the arm that holds the cane; h2, e2: the bitten arm; f1, f2: his feet; cane: where it points (0 left, pi/2 down); side: to which side the hook opens; grip: how far along he holds it; knot: how the napkin flies; bake: how toasted he is; licked: the drool on the point
BASE = dict(x=0., y=0., lean=0., sq=1., wide=1., head=(0., 0., -.10), e=(-24., -46.), h=(-31., -37.), e2=(17., -50.), h2=(24., -50.), f1=(-11., -8.), f2=(12., -8.), cane=1.50, side=1, grip=0., jaw=0., eyes=.8, brow=.5, knot=0., bake=0., over=0, crumbs=(), split=0., broken=0., drop=None, nap=(0., 0.))
def shatter(f, k):                                                 # he snaps like what he is: each piece turns as it falls and shows its crumb
    s, rgb = f.solid.copy(), f.rgb.copy(); f.solid[:] = False; f.lit[:] = False; ys, xs = np.where(s)
    if not len(ys): return
    x0, x1, y0, y1 = xs.min(), xs.max(), ys.min(), ys.max(); S = [(x0 + (x1 - x0) * a, y0 + (y1 - y0) * b, q) for a, b, q in ((.10, .30, 1.), (.32, .08, -1.), (.60, .10, .6), (.90, .14, -.8), (.36, .36, .5), (.62, .40, -.6), (.42, .62, .9), (.70, .66, -.9), (.30, .90, .4), (.50, .84, -.3), (.78, .92, .5))]
    D = np.stack([np.hypot(X - a, Y - b) + 5 * noise(X * .3 + n, Y * .3, 4) for n, (a, b, _) in enumerate(S)]); N = np.argmin(D, 0)
    for n in sorted(range(len(S)), key=lambda n: -S[n][1]):
        m = s & (N == n)
        if m.sum() < 4: continue
        a, b, q = S[n]; low = np.where(m.any(1))[0][-1]; t = max(0., k - .22 * (1 - (b - y0) / max(1, y1 - y0)) - .05 * (n % 3)); fall = min(150 * t * t, max(0, GROUND - low - (n * 5 % 4) * 1.6)); r = q * min(1.1, t * 1.7); ox = a + (a - (x0 + x1) / 2) * min(1.1, t * 1.3) * .55 + q * 4 * min(1, t); oy = b + fall
        c, z = math.cos(r), math.sin(r); u, v = X - ox, Y - oy; sx, sy = np.round(a + u * c + v * z - .5).astype(int), np.round(b - u * z + v * c - .5).astype(int); g = (sx >= 0) & (sx < W) & (sy >= 0) & (sy < H); g &= m[np.clip(sy, 0, H - 1), np.clip(sx, 0, W - 1)] & (Y < GROUND + .4)
        e = grow(g) & ~g & f.solid; f.rgb[e] = COOKIE[0]; f.rgb[g] = rgb[sy[g], sx[g]]; f.solid |= g
        if k > .04: o = g & grow(~g); f.rgb[o & (X + Y > ox + oy)] = CRUMB[1]; f.rgb[o & (X + Y <= ox + oy)] = CRUMB[2]
def figure(**kw):
    p = dict(BASE); p.update(kw); f = Fig(); at = bend(p['x'], p['y'], p['lean'], p['sq'], p['wide'], tall=80, dip=.03); P = lambda *L: [at(q) for q in L]; bk = p['bake']
    hd = about((-1, -68), p['head'][2], p['head'][:2]); K = lambda *L: P(*[hd((-1 + q[0], -68 + q[1]) + tuple(q[2:])) for q in L]); j = p['jaw'] * 6; grain = .30 * (noise(X * .5 - p['x'] * .5, Y * .5, 8) - .5)
    def dough(m, lo=0., thick=4, R=5., B=None):                            # one slab, cut with a mould: its thickness is seen on the side it does not show
        e = m.copy()
        for k in range(1, thick + 1): e |= np.roll(m, k, 1) | np.roll(np.roll(m, k, 1), 1, 0)
        e &= Y < GROUND + .4; f.part(e & ~m, COOKIE, .20 + grain * .5 + lo); f.ink(e & ~m & (B < .5), CRUMB, .28 + grain) if B is not None else None; f.part(m, COOKIE, relief(m, R) + grain + lo + .02 - .05 * bk - .10 * np.clip((X - at((0, -40))[0]) / 30, -1, 1)); s = (noise(X * .9 - p['x'] * .9, Y * .9, 5) > .84) & m; f.flat(s & ~grow(~m), COOKIE[2])
    def bites(L):                                                  # the marks of the teeth: d < 0 is what is missing, a little more is the crumb
        d = np.full((H, W), 9e9)
        for x, y, r in L: d = np.minimum(d, np.hypot(X - x, Y - y) - r)
        return d
    def stub(m, d): b = m & (d < 4.2); f.ink(b, CRUMB, .70 + .8 * (noise(X * .8, Y * .8, 3) - .5) + .14 * (d < 1.4)); f.flat(b & (noise(X * 1.1, Y * 1.1, 13) > .80), CRUMB[0]); f.flat(m & (d >= 4.2) & (d < 5.), COOKIE[1])
    def ice(L, w=1.1, n=40, r=ICING):                              # piped icing: a cord with its own shadow
        L = P(*L) if isinstance(L, tuple) else L; f.stroke([(x + .5, y + 1.1) for x, y in L], COOKIE[1], w); f.stroke(L, r[2], w, n=n); f.stroke([(x - .3, y - .5) for x, y in L], r[3], w * .45, n=n)
    def cane():
        a = p['cane']; o = at(p['h']) if p['drop'] is None else (CX + p['drop'][0], GROUND + p['drop'][1]); c, s = math.cos(a), math.sin(a); g = p['grip']; S = p['side']; Q = lambda u, v: (o[0] - c * (u + g) - s * v * S, o[1] + s * (u + g) - c * v * S)
        L = [Q(u, v) for u, v in ((36, 0), (22, 0), (8, 0), (-8, 0), (-22, 0), (-30, 1), (-35, 5.4), (-35.6, 11), (-31, 15.6), (-25, 16))]; m, v, q, d = tube(L, (.5, 2., 3.2, 3.6, 3.7, 3.7, 3.7, 3.7, 3.6, 3.2), 90); m &= Y < GROUND + .4
        f.part(m, ICING, v + .12); z = ((q * 17 + d * .0 + ((X - o[0]) * s + (Y - o[1]) * c) * .09) % 1 < .5) & (q > .10); f.ink(m & z, CANDY, v + .05); t = m & (q <= .13); f.ink(t, CANDY, v + .42); w = Q(33, 0)
    # the body: torso, legs and arms are one piece of dough
    def arm(e, h, sh, w): return tube([at(sh), at(e), at(h)], w, 30)[0]
    legs = tube([at((-7, -26)), at(((p['f1'][0] - 7) / 2 - 1, -17)), at(p['f1'])], (10, 9, 9), 24)[0] | tube([at((7, -26)), at(((p['f2'][0] + 7) / 2 + 1, -17)), at(p['f2'])], (10, 9, 9), 24)[0]; tr = ring(P((-13, -52), (-16, -38), (-16, -24), (0, -17), (16, -24), (16, -38), (13, -52), (0, -57)))
    a2 = arm(p['e2'], p['h2'], (9, -46), (9, 8.6, 9)); h2 = at(p['h2']); e2 = at(p['e2']); u = math.atan2(h2[1] - e2[1], h2[0] - e2[0]); B2 = bites([(h2[0] + math.cos(u + z) * r, h2[1] + math.sin(u + z) * r, q) for z, r, q in ((-.75, 9.5, 4.6), (0., 8.6, 4.4), (.8, 9.8, 4.8))])
    m = (legs | tr | a2) & (B2 > 0); a1 = arm(p['e'], p['h'], (-10, -46), (9, 8, 8))
    if p['over'] == 1: dough(m, B=B2)
    elif p['over'] == 2: m |= a1; dough(m, B=B2)
    else: cane(); m |= a1; dough(m, B=B2)
    stub(m, B2)
    # icing at the ankles and down the sides, gumdrops for buttons (one of them went with the bite)
    for q, s in ((p['f1'], -1), (p['f2'], 1)): o = (q[0], q[1] - 5.6); ice(tuple((o[0] - 7.5 + k * 2.5, o[1] + (1.5 if k % 2 else -1.1)) for k in range(7)), 1., 50)
    if p['over'] != 1: a, b = p['e'], p['h']; u = math.atan2(b[1] - a[1], b[0] - a[0]); o = (b[0] - math.cos(u) * 5, b[1] - math.sin(u) * 5); ice(tuple((o[0] - math.sin(u) * z + math.cos(u) * (1.2 if k % 2 else -1.2), o[1] + math.cos(u) * z + math.sin(u) * (1.2 if k % 2 else -1.2)) for k, z in enumerate((-6.4, -3.8, -1.2, 1.4, 4., 6.4))), .95, 44)
    for (x, y), r in (((-3, -44), CANDY), ((-3.6, -34.6), GUM)): q = at((x, y)); f.orb(q[0], q[1], 3.7, 3.3, r, .10, line=COOKIE[0]); f.flat((np.abs(X - q[0] + 1.2) < .9) & (np.abs(Y - q[1] + 1.4) < .6), r[3])
    q = at((-4, -26)); f.flat(np.abs(np.hypot(X - q[0], (Y - q[1]) * 1.1) - 2.6) < .75, ICING[1]); f.flat(np.hypot(X - q[0], Y - q[1]) < 1.9, COOKIE[1])
    if p['split'] > 0:
        for L in (((-15, -40), (-7, -37.6), (-1, -41), (6, -36), (15, -39)), ((-1, -41), (1, -48), (-3, -54)), ((6, -36), (5, -28), (9, -20)))[:1 + int(p['split'] * 2)]: f.stroke(P(*L), COOKIE[0], .5 + .6 * p['split'])
    if p['broken'] > 0: shatter(f, p['broken'])
    # the napkin they served him on, round his neck: its two ends arrive late
    kn = p['knot']; na = p['nap']; w1 = lambda *L: [(x + na[0], min(GROUND, y + na[1])) + tuple(z) for x, y, *z in P(*[(q[0] + kn * max(0, q[0] - 12) * .16, q[1] - abs(kn) * max(0, q[0] - 12) * .30) + tuple(q[2:]) for q in L])]
    def cloth(L, lo, k=0.):
        m = f.form(w1(*L), CANDY, 3, lo); o = at((10, -54)); u, v = X - o[0], Y - o[1]; f.ink(m & (((u + v * .3 + 72) % 8 < 4) ^ ((v - u * .3 + 72 + k) % 8 < 4)) & ~grow(~m), ICING, relief(m, 3) + lo + .05)
    cloth(((13, -53), (19, -52), (24, -42), (23, -28, 1), (18, -33), (13, -28, 1), (12, -42)), -.10, 2); cloth(((12, -55), (20, -57), (30, -51), (38, -40, 1), (30, -41), (28, -33, 1), (19, -44)), .08)
    cloth(((-15, -53), (-12, -58), (0, -56), (14, -58), (17, -53), (8, -47), (-3, -43.6), (-11, -47)), .02, 1); q = w1((14.6, -53.4))[0]; f.orb(q[0], q[1], 3.4, 3., CANDY, .16)
    if p['over'] == 1: cane()                                      # when he thrusts, the hook goes behind his head
    # head: a biscuit with a bite in it
    B = bites([K((x, y))[0] + (r,) for x, y, r in ((5.4, -21.4, 6.2), (13.4, -15.6, 7.), (20.4, -7.2, 6.4))]); h0 = ring(K((-19, 1), (-17, -9), (-9, -16.4), (1, -18), (11, -16), (18, -8), (19, 2), (15, 11), (6, 16), (-6, 16), (-15, 11))) & (B > 0); e = grow(h0) & f.solid & ~h0; dough(h0, .03, 4, 6., B); stub(h0, B)
    f.stroke(K((-13, 13), (-4, 17.4), (8, 16.6), (15, 11)), COOKIE[1], .8, inside=h0)
    L = K((-15.6, -7), (-14, -10.4), (-10.6, -10), (-9.8, -13.6), (-5.6, -12.6), (-4, -15.6), (0, -13.8), (2, -14.6)); ice(L, 1.2, 60)
    if j > .7: f.flat(ring(K((-13, 8.6 - j * .2), (-6, 6.4 - j * .3), (2, 7), (6, 9.6), (3, 10 + j * .9), (-5, 10.6 + j), (-11, 10 + j * .6))) & h0, BLACK[0]); f.teeth(K((-12, 8.2 - j * .25))[0], K((4.6, 8 - j * .1))[0], 5, 3., ICING, .95, bend=-1.4); f.teeth(K((-9, 10 + j * .8))[0], K((2, 9.6 + j * .85))[0], 3, -2.4, ICING, .75)
    else: ice(K((-13, 9.6), (-10.6, 7.4), (-8, 9.6), (-5.2, 7.2), (-2.4, 9.8), (.6, 7.8), (3.6, 10.6), (7, 9.4)), 1.05, 60)
    for x, w, s in ((-10.6, 3.6, .55), (3., 4.2, -.42)):
        q = K((x, -.6))[0]
        if p['eyes'] <= .1: f.stroke([(q[0] - w, q[1] + .4), (q[0], q[1] + 2.2), (q[0] + w, q[1])], BLACK[0], 1.); continue
        f.flat((np.hypot((X - q[0]) / (w + 1.2), (Y - q[1]) / (2.2 + 2.1 * min(1, p['eyes'] * 1.4))) < 1) & h0, BLACK[0])
        f.eye(q[0], q[1], w, 3.5, EYE, p['eyes'], s * (.4 + p['brow']), BLACK[0], look=(-1., .4), cut=h0); f.flat((np.abs(X - q[0] + 1.2) < .9) & (np.abs(Y - q[1] - .6) < 1.5 * min(1, p['eyes'])) & h0, BLACK[0])
    b = 2.6 * p['brow']; ice(K((-16.6, -4.6 - b * .5), (-12, -5.2 + b * .1), (-7.4, -4.6 + b * .7)), 1.35); ice(K((-1.6, -5 + b * .7), (3.4, -6.4 + b * .1), (8.6, -6 - b * .5)), 1.35)
    if p['over'] == 1:                                             # the arm that thrusts passes in front of everything but the face
        dough(a1, .04, 3); a, b = p['e'], p['h']; u = math.atan2(b[1] - a[1], b[0] - a[0]); o = (b[0] - math.cos(u) * 5, b[1] - math.sin(u) * 5); ice(tuple((o[0] - math.sin(u) * z + math.cos(u) * (1.2 if k % 2 else -1.2), o[1] + math.cos(u) * z + math.sin(u) * (1.2 if k % 2 else -1.2)) for k, z in enumerate((-6.4, -3.8, -1.2, 1.4, 4., 6.4))), .95, 44)
    if p['over'] == 2: cane()
    for x, y, z in p['crumbs']: f.orb(CX + x, min(GROUND - z * .7, GROUND + y), z, z * .85, CRUMB if z < 1.8 else COOKIE, .1)
    f.p = p; return f
def idle(i):                                                       # he rocks on his two feet, stiff as a tray; now and then a crumb falls from the bite and he hears it
    t, b, l, l2, l3 = sway(i); sad = {13: .3, 14: .8, 15: 1., 16: 1., 17: .9, 18: .5, 19: .2}.get(i, 0); cr = {14: (15, -76), 15: (18, -66), 16: (20, -40), 17: (21, -8), 18: (22, -1), 19: (22, -1)}.get(i)
    return figure(lean=1.5 * l, sq=1 + .010 * b, wide=1 - .006 * b, head=(.5 * l2 + .8 * sad, -.5 * b + .3 * sad, -.10 + .035 * l2 + .16 * sad), e=(-24 - .5 * l2, -46 - .5 * b), h2=(24 + .4 * l2, -50 - 1.4 * l2), e2=(17, -50 - .6 * l2), f1=(-11, -8 - .9 * max(0, l)), f2=(12, -8 - .9 * max(0, -l)), cane=1.50 + .02 * l2, knot=.20 * l3, eyes={6: .35, 7: .08, 8: .5}.get(i, .8), brow=.5 - .9 * sad, crumbs=((cr + (1.5,)),) if cr else ())
AT = steps(BASE, None, dict(lean=5, sq=.96, wide=1.02, head=(1, 1, .02), e=(-23, -45), h=(-26, -42), cane=1.25, brow=.8, h2=(24, -46), e2=(18, -48), knot=-.3), dict(over=1, lean=10, sq=.93, wide=1.03, head=(2, 2, .10), e=(-15, -36), h=(-8, -38), grip=2, cane=.42, brow=1., eyes=.9, h2=(23, -41), e2=(18, -46), knot=-.6, f1=(-14, -10)), dict(lean=16, sq=.95, head=(2, 1, .16), e=(-4, -36), h=(7, -40), grip=0, cane=.10, jaw=.5, eyes=1., h2=(27, -56), e2=(19, -50), f1=(-17, -17), knot=-.8),
    dict(x=-20, y=9, lean=-12, sq=1.03, wide=.99, head=(-2, 0, -.14), e=(-24, -45), h=(-32, -46), grip=9, cane=.02, jaw=1., f1=(-23, -15), f2=(19, -12), h2=(24, -58), e2=(18, -52), knot=1.6), dict(x=-32, y=0, lean=-20, sq=.93, wide=1.03, head=(-3, 2, -.20), e=(-26, -46), h=(-38, -45), cane=-.04, jaw=1.15, brow=1.2, eyes=1.1, f1=(-24, -8), f2=(24, -8), h2=(26, -52), knot=2.2, crumbs=((26, -50, 1.8), (33, -41, 1.4), (18, -84, 1.5))), dict(x=-31, lean=-18, h=(-37, -44), jaw=.8, knot=1.1, crumbs=((31, -24, 1.8), (40, -12, 1.4), (27, -60, 1.5))),
    dict(x=-20, lean=-5, sq=.97, wide=1.01, head=(-1, 1, -.10), e=(-21, -43), h=(-24, -44), grip=4, cane=.40, jaw=.2, brow=.8, eyes=.85, f1=(-15, -13), f2=(16, -8), h2=(24, -47), knot=-.3, crumbs=((35, -1, 1.8), (45, -1, 1.4))), dict(x=-8, over=0, lean=3, sq=1., wide=1., head=(0, 0, -.04), e=(-24, -45), h=(-29, -41), grip=1, cane=1.15, jaw=0., f1=(-11, -8), f2=(12, -12), h2=(24, -51), knot=-.5, crumbs=()), dict(x=-1, lean=-1, head=(0, 0, -.12), e=BASE['e'], h=(-31, -38), grip=0, cane=1.44, f2=BASE['f2'], brow=.6, eyes=.8, knot=.2))
def attack(i):
    f = idle(0) if i == 0 else figure(**AT[i])
    if i in (4, 5):
        for k in range(4): y = GROUND - 62 + 10 * k + (3 if k > 1 else 0); f.glow(np.where((np.abs(Y - y) < .9) & (X > CX - 78 + 9 * (k % 2) - (24 if i == 5 else 0)) & (X < CX - 34 + 7 * (k % 3)) & (noise(X * .22, Y, k) > .28), .7, 0) * (~f.solid), STEELARC)
    if i == 5: x, y = CX - 112, GROUND - 47; f.glow(blast(x, y, 15, 1., 5), EYE); sparks(f, [(x - 14 * math.cos(k * .9 - 1.4), y + 15 * math.sin(k * .9 - 1.4), 1.1) for k in range(5)], EYE); dust(f, CX - 26, GROUND - 1, 7, 26, .8, 2)
    if i == 6: sparks(f, [(CX - 112 - 20 * math.cos(k * .8 - 1.3), GROUND - 45 + 22 * math.sin(k * .8 - 1.3), .9) for k in range(6)], EYE); dust(f, CX - 24, GROUND - 2, 6, 30, .5, 2)
    return f
CT = steps(BASE, None, dict(sq=.95, wide=1.03, head=(1, 2, .06), brow=.2, eyes=.5, h=(-29, -36), cane=1.35, h2=(23, -46)), dict(over=2, sq=.88, wide=1.06, head=(1, 5, .14), e=(-19, -44), h=(-15, -34), drop=(-36, -36), cane=1.5, e2=(18, -44), h2=(19, -37), eyes=.2, brow=-.4, bake=.2), dict(sq=.82, wide=1.10, head=(1, 7, .16), h=(-11, -32), eyes=0., bake=.5), dict(sq=.80, bake=.8), dict(sq=.83, wide=1.12, head=(0, 5, .10), bake=1., eyes=.5, brow=.6), dict(sq=.86, wide=1.14, head=(0, 4, .06), eyes=1.), dict(sq=.90, wide=1.14, head=(0, 2, 0.), eyes=1.15, brow=1.), dict(y=5, sq=1.05, wide=1.08, head=(0, -2, -.10), e=(-24, -52), h=(-31, -58), e2=(18, -54), h2=(25, -60), jaw=1., f1=(-14, -10), f2=(15, -10), bake=.8, knot=-1.2), dict(y=0, sq=.95, wide=1.06, head=(0, 1, -.08), e=(-24, -46), h=(-32, -42), h2=(25, -50), jaw=.3, bake=.45, f1=BASE['f1'], f2=BASE['f2'], knot=.5, eyes=.9), dict(over=0, drop=None, sq=.985, wide=1.02, head=(0, 0, -.10), h=(-31, -37), h2=BASE['h2'], e2=BASE['e2'], bake=.15, jaw=0., brow=.6, knot=.1), None)
def cast(i):
    if i in (0, 11): return idle(0)
    f = figure(**CT[i]); b = CT[i]['bake']
    if b > .05:                                                    # he comes out darker, and the heat still runs along his edges
        for a, c in zip(COOKIE[2:], COOKIE[1:]): f.rgb[f.solid & (f.rgb == np.array(a, np.uint8)).all(-1) & (BAYER < b * .8)] = c
    if 3 <= i <= 8:                                                # the mouth of the oven, behind him
        k = {3: .55, 4: .85, 5: 1., 6: 1., 7: .9, 8: .5}[i]; x0, wd, top = CX + 1, 45, 62 * k; q = np.abs(X - x0) / wd; hgt = top + 30 * np.sqrt(np.clip(1 - q * q, 0, 1)) * k; g = (q < 1) & (Y > GROUND - hgt) & (Y < GROUND - 1); hot = np.zeros((H, W))
        for n in range(8): hot = np.maximum(hot, tongue(x0 - 38 + n * 11, GROUND - 3, (34 + 13 * ((n * 5 + i) % 4)) * k, 9., 2 * math.sin(i + n), i * .23 + n * .37) * .9)
        edge = g & ~((np.abs(X - x0) / (wd - 2.4) < 1) & (Y > GROUND - hgt + 2.4)); f.glow((np.maximum(np.where(g, .15 + .16 * ((Y - GROUND + hgt) / np.maximum(hgt, 1)), 0), hot * g) + .75 * edge) * (~f.solid), FIRE)
        s = f.solid & grow(~f.solid) & (BAYER < .75) & (Y < GROUND - 2); f.flat(s, EYE[2 if b > .7 else 1])
    if i in (8, 9, 10): f.smoke([(CX + x + 2 * math.sin(i + x), GROUND - 78 - 9 * (i - 8) - h, r * (1.1 - .3 * (i - 8)), .95) for x, h, r in ((-14, 14, 5), (-4, 22, 6), (9, 16, 5.4), (18, 24, 4.4))], SMOKY, seed=5)
    return f
HT = steps(BASE, dict(x=6, lean=13, sq=.98, head=(3, -2, .30), jaw=1., eyes=.2, brow=-.9, e=(-22, -54), h=(-31, -59), cane=1.0, e2=(18, -54), h2=(25, -60), f1=(-14, -15), knot=-1., crumbs=((-14, -88, 2.2), (-22, -76, 1.5), (4, -92, 1.6))), dict(x=13, y=4, lean=19, head=(4, -1, .42), h=(-30, -66), e=(-21, -58), cane=.75, h2=(25, -66), f1=(-16, -21), f2=(10, -10), knot=-1.8, crumbs=((-24, -90, 2.2), (-36, -70, 1.5), (0, -104, 1.6))), dict(x=14, y=0, lean=8, sq=.95, wide=1.03, head=(1, 1, .14), jaw=.5, eyes=.5, e=(-22, -50), h=(-29, -48), cane=1.3, h2=(25, -54), e2=(18, -52), f1=(-13, -8), f2=(13, -8), knot=1.2, crumbs=((-32, -58, 2.2), (-46, -38, 1.5), (-3, -86, 1.6))), dict(x=9, lean=-2, sq=.98, wide=1.01, head=(0, 1, -.08), jaw=.2, eyes=.8, brow=.8, h=(-30, -41), cane=1.42, h2=(24, -49), knot=.7, f1=(-12, -11), crumbs=((-38, -14, 2.2), (-52, -4, 1.5), (-5, -40, 1.6))), dict(x=4, lean=2, sq=1., wide=1., head=(0, 0, -.05), jaw=0., f1=BASE['f1'], f2=(12, -10), knot=-.3, h=(-31, -38), e=BASE['e'], e2=BASE['e2'], h2=BASE['h2'], crumbs=((-41, -1, 2.2), (-57, -1, 1.5), (-6, -1, 1.6))), dict(x=1, lean=-.5, brow=.6, f2=BASE['f2'], knot=.1, head=BASE['head'], cane=1.5, crumbs=()), None)
def hurt(i): return idle(0) if i == 6 else figure(**HT[i])
DT = steps(BASE, dict(HT[0]), dict(HT[1]), dict(HT[2], x=11, eyes=.9, brow=-.6, split=.4), dict(over=2, x=9, lean=2, sq=1., wide=1., head=(0, 0, .04), jaw=.3, h=(-24, -40), e=(-22, -46), drop=(-29, -40), cane=1.35, split=1., crumbs=((-14, -20, 1.6), (18, -14, 1.5))), dict(lean=-3, head=(-1, 2, -.12), drop=(-36, -30), cane=1.0, broken=.08, jaw=.5, eyes=1., brow=-1., crumbs=((-20, -2, 1.6), (24, -2, 1.5))), dict(head=(-2, 8, -.24), drop=(-46, -20), cane=.55, broken=.30, nap=(1., 4.)), dict(head=(-6, 26, -.42), drop=(-57, -9), cane=.15, broken=.55, jaw=.8, knot=1.5, nap=(3., 14.)), dict(head=(-10, 46, -.50), drop=(-66, -4.2), cane=.0, side=1, broken=.85, knot=1.8, jaw=.4, nap=(8., 26.)), dict(head=(-12, 43, -.36), broken=1.05, knot=.6, nap=(12., 38.), jaw=0., brow=.4, eyes=.8), dict(head=(-13, 48, -.30), broken=1.2, brow=1., knot=0., nap=(13., 41.)), dict(eyes=.5), dict(eyes=.3), dict(eyes=.12))
def death(i):
    f = figure(**DT[min(i, len(DT) - 1)])
    if i in (7, 8, 9): dust(f, CX + 6, GROUND - 1, 9, 36, 1.1 - .3 * (i - 7), 3)
    f.gone = {11: .10, 12: .27, 13: .47, 14: .68, 15: .90, 16: 9}.get(i, 0); return f
CLIPS = dict(idle=(idle, 24), attack=(attack, 10), cast=(cast, 12), hurt=(hurt, 7), death=(death, 17)); STRIKES = dict(attack=[5]); VOICE, LIGHT, BITS = 'mannequin', EYE, COOKIE
