"""Reloj de Cuco: a chalet that got down from the wall by its own chains and walks on its pine cones. The face is on the dial: two keyholes and a moustache that tells the time. What lives upstairs is not quite a cuckoo."""
import kit; CANVAS = (308, 178, 196, 154); kit.canvas(*CANVAS)
from kit import *
WOOD = ramp('1b0c14', '43221f', '733f27', 'a66a38', 'd9a25e'); LEAF = ramp('10261f', '2a5232', '58893a', 'a8c85c'); BONE = ramp('6c4c4a', 'c6a582', 'f2deb2', 'fffce8'); TILE = ramp('3a0a1a', '8a2228', 'cc4a36', 'f58d64'); SNOW = ramp('5c78ac', 'a2c2e2', 'dcedf8', 'ffffff'); BRASS = ramp('3a200e', '94631c', 'dda83a', 'ffefa0'); CONE = ramp('20141c', '4e3230', '87604a', 'c49a70'); SKIN = ramp('47152e', '9a3e54', 'da7c78', 'f9bca2', 'ffeada'); BILL = ramp('5a2208', 'c8691a', 'ffb63e', 'fff0a8'); FEAT = ramp('161a40', '37438a', '7084cc', 'bccdf4'); VOID = ramp('08050c', '22101c'); GLIM = ramp('3a5a08', '98c41c', 'e6f65a', 'fcffd4')
PALETTE = WOOD + LEAF + BONE + TILE + SNOW + BRASS + CONE + SKIN + BILL + FEAT + VOID
#  c: where the house goes and how it tilts (x, y, turn), always hanging from its two legs; lf, rf: the pine cones; hs: the two halves of the moustache (the turn of each); roof: how far it is pulled down over the eyes; door 0..1; nk: the neck of what lives upstairs, from its door, or None; hr, bl: its head and its bill; pe: the pendulum
BASE = dict(x=0., c=(0., 0., 0.), lf=(-13., 0.), rf=(14., 0.), hs=(.02, .08), eyes=.95, brow=.4, look=(-.9, .3), roof=0., door=.22, nk=None, hr=0., bl=.3, be=1., pe=.0, sq=1., peek=0., pend=1.)
def figure(**kw):
    p = dict(BASE); p.update(kw); f = Fig(); ox = CX + p['x']; cx_, cy_, cr = p['c']; tn = about((0, -41), cr, (cx_, cy_)); sq = p['sq']; T = lambda q: (lambda z: (ox + z[0], min(GROUND + .8, GROUND + z[1])) + tuple(q[2:]))(tn((q[0], -41 + (q[1] + 41) * sq))); P = lambda *L: [T(q) for q in L]
    gr = lambda k=.2: k * (noise((X - ox) * .8, (Y - GROUND) * .12, 5) - .5)
    # a chain is a leg as long as it is tight; when it is not, it sags
    def leg(hx_, d, s, lo):
        a = P((hx_, -40))[0]; b = (ox + d[0], GROUND + d[1] - 18); L = math.dist(a, b); sl = math.sqrt(max(0, 24.4 ** 2 - L * L)) * .46 if L < 24.4 else 0; m = ((a[0] + b[0]) / 2 + s * sl, (a[1] + b[1]) / 2 + sl * .25); q = [a, m, b]; n = max(5, int(max(L, 25) / 3.1))
        for k in range(n):
            u, v = curve(q, k / n), curve(q, (k + 1) / n); g = math.atan2(v[1] - u[1], v[0] - u[0]); mm = ((u[0] + v[0]) / 2, (u[1] + v[1]) / 2); f.orb(mm[0], mm[1], 2.5, 1.9 if k % 2 else 1.1, BRASS, lo + .10 * (k % 2), g); k % 2 and f.flat(np.hypot(X - mm[0], Y - mm[1]) < .7, BRASS[0])
        # the cone: scale over scale, and it ends in the floor
        f.orb(b[0], b[1] + 1, 2.4, 2.2, BRASS, lo + .1); C = lambda *K: [(b[0] + u, b[1] + v) + tuple(z) for u, v, *z in K]
        m = f.form(C((-2.6, 0), (-5, 2.4), (-6.6, 4.6, 1), (-5.8, 6), (-7.6, 8.6, 1), (-6.2, 10), (-6.6, 12.4, 1), (-4.6, 13.2), (-4, 15.8, 1), (-1.4, 17.9), (1.4, 17.9), (4, 15.8, 1), (4.6, 13.2), (6.6, 12.4, 1), (6.2, 10), (7.6, 8.6, 1), (5.8, 6), (6.6, 4.6, 1), (5, 2.4), (2.6, 0)), CONE, 5, lo)
        u, v = X - b[0], Y - b[1]; w = np.maximum(1.5, 7.4 * np.sqrt(np.clip(1 - ((v - 8.4) / 10.4) ** 2, .02, 1))); x_ = np.arcsin(np.clip(u / w, -1, 1)) * 2.55; rw = np.floor((v + np.abs(((x_ + 40) % 2) - 1) * 1.7) / 3.5); x_ = x_ + rw % 2; e = np.abs(((x_ + 40) % 2) - 1); z = ((v + e * 1.7) / 3.5) % 1; f.ink(m, CONE, .60 + lo - .055 * u + .42 * (z - .55) - .75 * (z > .80) - .28 * (e > .86), .35)
    leg(12, p['rf'], 1, -.10)
    if p['pend'] > .05:                                            # its pendulum: a leaf of brass
        a = P((1, -40))[0]; g = p['pe'] + cr * .3; c, s = math.sin(g), math.cos(g); L = 17 * p['pend']; b = (a[0] + c * L, min(GROUND - 3, a[1] + s * L)); f.limb([a, b], (.9, .9), BRASS, -.05, n=14); K = lambda *Q: [(b[0] + u * s + v * c, b[1] - u * c + v * s) for u, v in Q]; m = f.form(K((0, -3), (-4.6, -.6), (-5, 3.4), (0, 8.4), (5, 3.4), (4.6, -.6)), BRASS, 3, .04); f.stroke(K((0, -2), (0, 7)), BRASS[0], .55, m); [f.stroke(K((0, y), (z * 3.4, y - 1.4)), BRASS[0], .5, m) for y in (1.6, 4.4) for z in (-1, 1)]
    # the house: its flank, its front, and the timber between
    f.slab(P((20, -41), (29, -44.6), (29, -76), (20, -72)), WOOD, .22, .1, .1); [f.stroke(P((20, y), (29, y - 3.6)), WOOD[0], .6) for y in (-49, -57, -65)]
    front = f.slab(P((-21, -41), (-21, -72), (0, -93), (21, -72), (21, -41)), WOOD, .5); f.ink(front, WOOD, .52 + gr(.3) - .004 * (X - ox), .5); [f.stroke(P((x, -41), (x, -90)), WOOD[1], .6, front) for x in (-14, -7, 7, 14)]
    # carved leaves at the corners, under the sill, everywhere: there was a lot of winter to fill
    def oak(x, y, a, z, lo): c, s = math.cos(a), math.sin(a); K = lambda *Q: P(*[(x + u * z * c - v * z * s, y + u * z * s + v * z * c) + tuple(e) for u, v, *e in Q]); m = f.form(K((0, -.10), (.22, -.36), (.36, -.20), (.56, -.42), (.72, -.20), (.92, -.24), (1.06, 0), (.92, .24), (.72, .20), (.56, .42), (.36, .20), (.22, .36), (0, .10)), LEAF, 2.4, lo); f.stroke(K((.04, 0), (.94, 0)), LEAF[0], .5, m); return m
    for x, y, a, z, lo in ((24, -48, .15, 14, -.22), (23, -60, -.35, 13, -.24)): oak(x, y, a, z, lo)
    for x, y, a, z, lo in ((-19, -50, 2.75, 17, .02), (-19, -61, 3.5, 15, .08), (-10, -42, 2.0, 13, -.04), (11, -42, 1.1, 13, -.10), (-3, -41, 1.9, 11, .04), (4, -41, 1.3, 11, -.04)): oak(x, y, a, z, lo)
    f.form(P((-24, -44.6), (24, -44.6), (25, -41), (22, -38.6), (-22, -38.6), (-25, -41)), WOOD, 2.4, .12)
    for x in (-15, 0, 15): q = P((x, -39))[0]; f.orb(q[0], q[1], 2.7, 2.5, TILE, .1); f.flat(np.hypot(X - q[0] + .8, Y - q[1] + .8) < .7, TILE[3])
    leg(-11, p['lf'], -1, .06)
    # the dial, which is its face
    o = P((0, -57.4))[0]; f.orb(o[0], o[1], 17., 16.6, WOOD, .06, cr); f.orb(o[0], o[1], 15., 14.7, BRASS, .12, cr); d = ball(o[0], o[1], 13.4, 13.2, cr)[0]; f.ink(d, BONE, .66 - .012 * (X - o[0]) - .012 * (Y - o[1]) + .16 * (noise(X * .3, Y * .3, 3) - .5), .5)
    for k in range(12): a = k * tau / 12 + cr; q = (o[0] + 11.4 * math.cos(a), o[1] + 11.2 * math.sin(a)); f.stroke([q, (q[0] - 1.9 * math.cos(a), q[1] - 1.9 * math.sin(a))], WOOD[1], .8 if k % 3 == 0 else .5, d, 8)
    f.stroke(P((8, -67), (5.4, -63.6), (7.4, -61.4), (6, -58)), BONE[0], .5, d)
    e = p['eyes']; D = lambda *Q: P(*[(u, -57.4 + v) for u, v in Q])
    for x, w, n in ((-5.2, 3.3, 1), (4.8, 3.7, -1)):               # two holes for the key, and somebody looking out of them
        q = D((x, -3))[0]; h = max(.16, min(1.15, e)); hole = (np.hypot((X - q[0]) / w, (Y - q[1]) / (w * 1.1 * h)) < 1) | poly(D((x - 1.1, -2), (x + 1.1, -2), (x + 2.1, -2 + 5.6 * h), (x - 2.1, -2 + 5.6 * h))); f.flat(grow(hole) & d, BRASS[1]); f.flat(hole, VOID[0])
        if e > .3: g = np.hypot(X - q[0] - p['look'][0], Y - q[1] - p['look'][1]); f.glow(np.where(hole & (g < 2.3), .5, 0), GLIM); f.flat(hole & (g < .95), VOID[0])
    m1, m2 = p['hs']
    for a, z, n in ((math.pi + m1, 12.2, 1), (-m2, 10.4, -1)):         # the moustache: quarter past nine, and a quarter to three
        c, s = math.cos(a + cr), math.sin(a + cr); u0 = D((0, 3.8))[0]; vs = n * (1 - .42 * abs(math.sin(a))); K = lambda *Q: [(u0[0] + u * z * c + v * vs * s, u0[1] + u * z * s - v * vs * c) for u, v in Q]
        f.form(K((0, -2.2), (.22, -3.8), (.5, -3.4), (.78, -.6), (.96, -1.2), (1.14, -3.8), (1.2, -1), (1.06, 2.2), (.86, 3.2), (.6, 2.2), (.36, 2.), (.12, 2.6)), WOOD, 2, -.26, line=WOOD[0]); f.stroke(K((.14, -1.4), (.46, -1.6), (.8, .8), (1.04, .4)), WOOD[3], .5)
    q = D((0, 2.4))[0]; f.orb(q[0], q[1], 2.7, 2.7, BRASS, .2)
    b = p['brow']
    for x, n in ((-5.4, 1), (5.2, -1)): f.form(D((x - n * 6.4, -7.4 - 2.2 * b), (x - n * 2, -11.4 - .6 * b), (x + n * 3.4, -9.4 + 1.6 * b), (x + n * 5.4, -6 + 2.4 * b), (x + n * 1.4, -7 + 1. * b), (x - n * 3, -7.6 - 1. * b)), LEAF, 2, .16, line=LEAF[0])
    # upstairs: its door, and who opens it
    dr = p['door']; hole = poly(P((-6.6, -73.6), (-6.6, -82), (0, -88.6), (6.6, -82), (6.6, -73.6))); f.flat(grow(grow(hole)) & front, WOOD[0]); f.flat(hole, VOID[0])
    if p['nk'] is None and dr > .1:
        for x, r_ in ((-2.2, 1.5), (2.2, 1.9)): q = P((x * min(1, .5 + dr) + p['peek'], -80.4))[0]; f.glow(np.where((np.hypot(X - q[0], Y - q[1]) < r_) & hole, .5, 0), GLIM); f.flat((np.hypot(X - q[0] + .2, Y - q[1]) < .7) & hole, VOID[0])
        if dr > .5: f.form(P((-1.8 + p['peek'], -79), (-5 - 5 * dr + p['peek'], -76.6), (-1.6 + p['peek'], -75.4), (1.6 + p['peek'], -77)), BILL, 2, .1)
    for s in (-1, 1): w = 6.8 * (1 - .84 * min(1, dr)); w = max(1.3, w); z = 2.6 * min(1, dr); m = f.form(P((s * 6.8, -73.2), (s * 6.8, -82.2), (s * (6.8 - w), -82.4 - (6.4 * w / 6.8) + z * .4), (s * (6.8 - w), -73 + z)), TILE, 1.6, .04 - .1 * (s > 0)); dr < .5 and f.stroke(P((s * (6.8 - w * .5), -75), (s * (6.8 - w * .5), -82)), TILE[1], .5, m)
    # the roof, tiled in red, with the snow of the last hundred years
    ro = p['roof']
    R = lambda *L: P(*[(x, y + ro) + tuple(z) for x, y, *z in L])
    if ro > 1: gone = poly(R((-70, -34), (-32, -68), (0, -98), (10, -102), (41, -74), (80, -40), (80, -260), (-70, -260))); f.solid &= ~gone; f.lit &= ~gone          # it is pulled down like a hat
    m = f.form(R((0, -97), (9, -101), (40, -73), (31, -68.6)), TILE, 3, -.18, soft=False); [f.stroke(R((31 - 31 * t, -68.6 - 28.4 * t), (40 - 31 * t, -73 - 28 * t)), TILE[0], .6, m) for t in (.2, .4, .6, .8)]
    for s in (-1, 1): m = f.form(R((s * 32, -67), (s * 29.6, -63.6), (s * 24, -67.4), (0, -89.4), (0, -97.6), (s * 14, -85.6)), WOOD, 2.6, .12 - .10 * (s > 0), .1); f.stroke(R((s * 29.4, -65.6), (s * 1.4, -91.4)), WOOD[1], .6, m)
    f.form(R((-34, -66), (-33, -71), (-23, -81), (-10, -92.6), (1, -101.4), (10, -103.6), (22, -94), (34, -82), (42, -74.4), (40.6, -70.6), (34, -75.4), (27, -78), (20, -87), (12, -91), (5, -96), (-1, -94), (-8, -87.6), (-13, -84.6), (-18, -77.6), (-24, -74.4), (-29, -67.6)), SNOW, 4, .10, .10)
    for x, y, h in ((-31, -67.6, 8), (-25.4, -72.6, 5), (36.6, -73.4, 8)): f.form(R((x - 1.8, y), (x - .2, y + h, 1), (x + 1.8, y)), SNOW, 2, .1)
    # what comes out
    if p['nk'] is not None:
        a = P((0, -79))[0]; L = [a] + [(ox + u, GROUND + v) for u, v in p['nk']]; h = L[-1]; f.limb(L, (4.6, 4.2, 3.6, 3.6, 4.4), SKIN, .02, lambda t_, d_: .16 * np.sin(t_ * 70), n=110)
        for k in range(5): t_ = .12 + k * .17; q = curve(L, t_); f.stroke([(q[0], q[1] - 3.4), (q[0] + 2.4, q[1] - 6 + (k % 2))], FEAT[2], .6, np.ones((H, W), bool), 8)
        hr = p['hr']; c, s = math.cos(hr), math.sin(hr); E = lambda *Q: [(h[0] + u * c - v * s, min(GROUND + .6, h[1] + u * s + v * c)) + tuple(e_) for u, v, *e_ in Q]; bl = p['bl']; J = lambda g, Q: E(*[about((-4, 2), g)(q) for q in Q])
        for g, z in ((-.5, 11), (0., 14), (.5, 11), (1., 9)): f.form(E((3 + 1.5 * math.cos(g - 1.2), -4), (5 + z * math.cos(g - 1.) * .6, -6 + z * math.sin(g - 1.) * .7), (6 + z * math.cos(g - 1.), -5 + z * math.sin(g - 1.), 1), (6 + z * math.cos(g - .7) * .55, -4 + z * math.sin(g - .7) * .5)), FEAT, 2, .06)
        for k in range(6): g = -1.3 + k * .52; f.form(E((6 + 3 * math.cos(g), 1 + 4 * math.sin(g) - 1.6), (12 + 2 * math.cos(g), 1 + 9.6 * math.sin(g), 1), (6 + 3 * math.cos(g + .4), 1 + 4 * math.sin(g + .4) + 1.6)), FEAT, 2, .02 + .04 * (k % 2))
        bl > .1 and f.flat(poly(J(.34 * bl, ((-3, 0), (-20, -1))) + J(-.62 * bl, ((-17, 5), (-3, 7)))), VOID[1]); bl > .3 and f.form(J(-.40 * bl, ((-4, 4), (-10, 1.4), (-16, 2.4), (-13, 5), (-5, 6.6))), TILE, 2, .2)
        f.form(J(-.62 * bl, ((-2, 2.4), (-10, 3.4), (-19, 3.2), (-20.6, 4.6), (-13, 7.4), (-3, 8.4))), BILL, 2.6, -.10); bl > .24 and [f.slab(J(-.62 * bl, ((x - 1.3, 3.8), (x, .4), (x + 1.3, 3.8))), BONE, .95) for x in (-16.6, -13.2, -9.8, -6.4)]
        f.form(E((-6, -4), (-3, -8), (3, -8.6), (8, -5), (8.6, 1), (5, 6.4), (-1, 7.6), (-6, 4)), SKIN, 5, .08, .16)
        f.form(J(.34 * bl, ((-3, -4.4), (-10, -4.6), (-18, -2.4), (-25, 1.8), (-25.4, 5.4, 1), (-21, 3.4), (-12, 3), (-3, 3.6))), BILL, 3, .10); f.stroke(J(.34 * bl, ((-13, -1.8), (-10.6, -2.4))), BILL[0], .7); bl > .24 and [f.slab(J(.34 * bl, ((x - 1.3, 2.8), (x, 6.2), (x + 1.3, 2.8))), BONE, .95) for x in (-19, -15.6, -12.2, -8.8, -5.4)]
        for x, y, r_, k in ((-3.6, -6.6, 3.6, 1), (3.2, -4.4, 5., -1)):    # it does not look at the same place with both
            q = E((x, y))[0]; f.orb(q[0], q[1], r_ + 1, r_ + 1, SKIN, -.02); z = ball(q[0], q[1], r_, r_)[0]; o_ = p['be']; f.flat(z, BONE[3]); f.glow(np.where(z & (np.hypot(X - q[0] + 1.1, Y - q[1] - .7 * k) < r_ * .56), .38, 0), GLIM); f.flat(z & (np.hypot(X - q[0] + 1.3, Y - q[1] - .8 * k) < r_ * .28), VOID[0]); o_ < .9 and f.ink(z & (Y < q[1] - r_ + 2 * r_ * (1 - o_)), SKIN, .5 - .03 * (X - q[0]), .3)
    f.p = p; return f
def feathers(f, k, L):                                             # few and badly stuck on
    for x, y, a in L: c = (CX + x + 12 * k * math.cos(a), min(GROUND - 2, GROUND + y - 14 * k + 34 * k * k)); g = a + 2.6 * k; d = (math.cos(g), math.sin(g)); f.form([(c[0] + d[0] * u - d[1] * v, c[1] + d[1] * u + d[0] * v) for u, v in ((-5, 0), (-1, -2), (4.4, -1), (5.4, 0), (3, 1.8), (-1.6, 1.8))], FEAT, 2, .14)
def ticks(f, x, y, R_, n, k, turn=0., big=3):                      # the twelve strokes, in the air
    for j in range(n): a = j * tau / 12 - tau / 4 + turn; L = 8 if j % big == 0 else 4.6; f.glow(tube([(CX + x + R_ * math.cos(a), GROUND + y + R_ * math.sin(a)), (CX + x + (R_ + L) * math.cos(a), GROUND + y + (R_ + L) * math.sin(a))], (1.5, 1.1) if j % big == 0 else (.8, .7), 14)[0] * k * ~f.solid * (Y < GROUND - 2), GLIM)
def idle(i):
    t, b, l, l2, l3 = sway(i); w = math.sin(tau * 2 * t); g = math.sin(tau * (2 * t - .12)); tk = .10 * math.exp(-(i % 6) / 1.3) * (1 if (i // 6) % 2 else -1); up1, up2 = max(0, math.sin(tau * 2 * t)), max(0, -math.sin(tau * 2 * t)); dr = {13: .45, 14: .8, 15: 1., 16: 1., 17: 1., 18: 1., 19: .7, 20: .3, 21: .1}.get(i, .22)
    return figure(c=(1.6 * w, -.9 * abs(w) + .5 * b, .035 * g), lf=(-13 - .6 * w, -4.4 * up1), rf=(14 - .6 * w, -4.4 * up2), hs=(.02 + tk + .04 * l2, .08 - tk + .04 * l2), eyes={7: .5, 8: .1, 9: .55}.get(i, .95), brow=.4 + .1 * l2 + (.5 if 13 < i < 20 else 0), look=(-.9, .3 if not 13 < i < 20 else -1.2), door=dr, peek={16: -1., 17: -1.4, 18: -.6}.get(i, 0.), pe=.42 * math.sin(tau * (2 * t - .22)))
Z = idle(0).p
AT = steps(Z, None, dict(c=(2, 4, .05), lf=(-15, 0), rf=(15, 0), hs=(.9, .5), door=.05, brow=.8, pe=.3), dict(c=(6, 9, .13), lf=(-14, 0), rf=(17, 0), hs=(1.35, 1.1), door=.0, brow=1.1, eyes=1.1, pe=-.3), dict(c=(10, 7, .22), lf=(-12, -5), rf=(18, 0), hs=(1.62, 1.62), door=.32, brow=1.4, eyes=1.2, pe=-.7, look=(-.9, -.8)), dict(x=-14, c=(-3, -9, -.12), lf=(-27, -12), rf=(12, -5), hs=(1.62, 1.62), door=1., nk=((-12, -100), (-24, -112), (-42, -112), (-55, -99)), hr=-.35, bl=.5, eyes=1.1, pe=.9),
    dict(x=-26, c=(-9, 2, -.20), lf=(-27, 0), rf=(10, 0), door=1., nk=((-30, -88), (-56, -86), (-80, -72), (-98, -52)), hr=-.22, bl=1.25, pe=1.1, brow=1.5), dict(c=(-8, 3, -.17), nk=((-28, -86), (-52, -80), (-74, -64), (-92, -42)), hr=-.40, bl=.0, be=.7, pe=.5, hs=(1.4, 1.4)), dict(x=-20, c=(-1, 1, -.03), lf=(-19, -3), rf=(12, 0), nk=((-16, -102), (-34, -108), (-46, -94), (-36, -84)), hr=.25, bl=.35, be=1., hs=(1., .8), pe=-.4, brow=.9), dict(x=-10, c=(1, -1, .05), lf=(-13, 0), rf=(14, -4), nk=((-6, -86), (-13, -87), (-15, -83)), hr=.05, bl=.10, be=.55, hs=(.5, .2), pe=-.5, eyes=.95), dict(x=-3, c=(1, 1, .02), lf=(-13, -2), rf=(14, 0), nk=None, door=.6, hs=(.2, .1), pe=.1, brow=.5, look=(-.9, .3)))
def attack(i):
    f = idle(0) if i == 0 else figure(**AT[i])
    if i == 3: ticks(f, 10, -51, 41, 12, .8)                       # twelve
    if i == 4: feathers(f, .15, ((-20, -96, 2.4), (-8, -104, .8)))
    if i == 5:
        f.glow(blast(CX - 154, GROUND - 46, 17, 1.1, 5) * ~f.solid, FIRE); sparks(f, [(CX - 152 + math.cos(j * .85 + .4) * (22 + 6 * (j % 3)), GROUND - 46 + math.sin(j * .85 + .4) * (20 + 5 * (j % 2)), 1.1) for j in range(8)], GLIM); feathers(f, .4, ((-26, -96, 2.4), (-14, -104, .8), (-96, -72, 4.2))); dust(f, CX - 32, GROUND - 1, 7, 28, .8, 4)
        for u, y0, y1 in ((-52, -104, -100), (-46, -66, -58)): f.glow(tube([(CX + u, GROUND + y0), (CX + u - 28, GROUND + y0 + 5), (CX + u - 54, GROUND + y1 + 18)], (.3, 1.3, .8), 30)[0] * .6 * ~f.solid, GLIM)
    if i == 6: sparks(f, [(CX - 152 + math.cos(j * .85 + .4) * (30 + 6 * (j % 3)), GROUND - 42 + math.sin(j * .85 + .4) * 26, .8) for j in range(8)], GLIM); feathers(f, .7, ((-26, -96, 2.4), (-14, -104, .8), (-96, -72, 4.2)))
    if i == 7: feathers(f, 1.05, ((-26, -96, 2.4), (-14, -104, .8), (-96, -72, 4.2)))
    return f
CT = steps(Z, None, dict(c=(0, -3, 0.), lf=(-13, 0), rf=(14, 0), hs=(.6, .3), door=.0, brow=.2, look=(-.4, -1.2), pe=.2), dict(c=(0, 6, .03), hs=(.9, .6), brow=.7, lf=(-17, 0), rf=(18, 0), look=(-.9, .3), roof=0., pe=-.3), dict(c=(0, 15, -.03), lf=(-23, 0), rf=(24, 0), hs=(1.2, .9), roof=3., pend=.6, pe=.3), dict(c=(0, 25, 0.), lf=(-31, 0), rf=(33, 0), hs=(1.4, 1.2), roof=15., eyes=.8, brow=1.3, pend=0., sq=.95), dict(roof=20., sq=.97, c=(0, 26, 0.), lf=(-32, 0), rf=(34, 0)), dict(sq=1., roof=19.), dict(sq=.985, roof=19.5), dict(sq=1., roof=19.), dict(c=(0, 20, .02), roof=9., sq=1.02, lf=(-26, 0), rf=(28, 0), hs=(.8, .5), pend=.4, eyes=1., brow=.8), dict(c=(0, 5, -.02), roof=-3., sq=1.02, lf=(-15, 0), rf=(16, 0), hs=(.35, .3), pend=1., pe=.3, brow=.5, eyes=.95, door=.15), None)
def cast(i):
    if i in (0, 11): return idle(0)
    f = figure(**CT[i]); k = i - 4
    if i == 4: dust(f, CX + 2, GROUND - 1, 9, 46, 1., 5)
    if 0 <= k <= 5: ticks(f, 2, -34, 47 + 2 * (k == 0), 12, (.7, 1., .8, 1., .7, .4)[k], 0., 3)          # tac
    if 1 <= k <= 4:                                                # one hand goes round, all the way to two
        a = -tau / 4 + (.0, .35, .7, 1.05)[k - 1]; f.glow(tube([(CX + 2 + 40 * math.cos(a), GROUND - 34 + 40 * math.sin(a)), (CX + 2 + 62 * math.cos(a), GROUND - 34 + 62 * math.sin(a))], (2.2, .8), 20)[0] * .9 * ~f.solid, GLIM)
    return f
HT = steps(Z, dict(x=9, c=(6, -4, .26), lf=(-16, -9), rf=(16, 0), hs=(-.8, 1.1), eyes=1.15, brow=-.8, look=(.6, -.6), door=1., nk=((1, -96), (6, -106), (2, -113)), hr=.35, bl=.9, pe=-1.1, roof=-3.), dict(x=14, c=(8, -5, .36), lf=(-18, -14), rf=(17, 0), hs=(-1.4, 2.), nk=((3, -99), (12, -112), (9, -122)), hr=.55, bl=1.1, pe=-1.5, roof=-5.), dict(x=13, c=(0, 5, -.06), lf=(-13, 0), rf=(16, 0), hs=(-.7, -.8), eyes=.6, brow=.3, look=(-.9, .3), nk=((-7, -86), (-14, -86), (-15, -81)), hr=-.1, bl=.2, be=.4, pe=1., roof=1.), dict(x=8, c=(1, -1, .05), lf=(-13, -3), rf=(14, 0), hs=(.4, .5), eyes=.9, brow=1.1, nk=None, door=.9, pe=-.5, roof=0.), dict(x=3, c=(0, 1, -.02), lf=(-13, 0), rf=(14, -2), hs=(0., .1), door=.35, brow=.8, pe=.3), dict(x=1, c=(0, 0, 0.), rf=(14, 0), hs=(.1, .2), door=.22, brow=.5, eyes=.95, pe=.0), None)
def hurt(i):
    if i == 6: return idle(0)
    f = figure(**HT[i]); 1 <= i <= 4 and feathers(f, .28 * i, ((8, -108, 3.4), (18, -100, .4))); return f
DT = steps(Z, dict(HT[0]), dict(HT[1]), dict(x=12, c=(2, 1, .08), lf=(-14, 0), rf=(15, 0), hs=(2.6, -2.6), eyes=1.15, brow=-1., look=(0, -1), nk=None, door=.6, pe=.9, roof=0.), dict(c=(-2, 2, -.09), hs=(5.2, -5.2), door=.9, pe=-1., roof=-2.), dict(c=(1, 0, .06), hs=(8., -8.), eyes=1., door=1., nk=((-6, -92), (-14, -98), (-20, -94)), hr=-.1, bl=.7, be=.8, pe=.8, roof=-6.), dict(c=(0, 6, -.05), hs=(5.6, 5.5), eyes=.7, nk=((-9, -86), (-22, -82), (-29, -66), (-28, -52)), hr=-.55, bl=.45, be=.45, pe=-.4, roof=-1., lf=(-17, 0), rf=(18, 0)), dict(c=(0, 18, .07), hs=(5.5, 5.3), eyes=.45, nk=((-10, -64), (-25, -60), (-33, -42), (-33, -26)), hr=-.75, bl=.3, be=.25, roof=4., lf=(-27, 0), rf=(29, 0), pend=.6, brow=-1.2), dict(c=(0, 36, -.12), sq=.94, hs=(5.2, 5.1), eyes=.2, nk=((-12, -46), (-28, -44), (-40, -26), (-48, -10)), hr=-.35, bl=.15, be=.05, roof=8., lf=(-36, 0), rf=(38, 0), pend=0.), dict(c=(0, 35, -.08), sq=1., eyes=.05, nk=((-12, -46), (-28, -43), (-42, -24), (-54, -7.4)), hr=-.05, bl=.05, roof=6.), dict(sq=.98, roof=7.))
def death(i):
    f = figure(**DT[min(i, len(DT) - 1)])
    if 1 <= i <= 4: feathers(f, .28 * i, ((8, -108, 3.4), (18, -100, .4)))
    if 8 <= i <= 9: dust(f, CX + 14, GROUND - 1, 10, 50, 1.2 if i == 8 else .7, 6)
    if 5 <= i <= 12: feathers(f, .22 * (i - 5), ((-14, -100, 2.2), (4, -108, .6), (-2, -96, 5.)))
    f.gone = {11: .10, 12: .27, 13: .47, 14: .68, 15: .90, 16: 9}.get(i, 0); return f
CLIPS = dict(idle=(idle, 24), attack=(attack, 10), cast=(cast, 12), hurt=(hurt, 7), death=(death, 17)); STRIKES = dict(attack=[5]); VOICE, LIGHT, BITS = 'hourglass', GLIM, WOOD
