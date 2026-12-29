"""Tamborilero Congelado: a drum with a boy behind it. The army left; nobody told the drum."""
import kit; CANVAS = (300, 184, 186, 164); kit.canvas(*CANVAS)
from kit import *
SHELL = ramp('1c0c34', '43207a', '7638b4', 'ac6ee0', 'dcb4f8'); GOLD = ramp('4a2410', 'a0621c', 'e0a030', 'ffdc6a', 'fffbd0'); HIDE = ramp('5a4a5c', 'a08e90', 'd8c8b4', 'f6ecd4', 'fffcf0'); LINEN = ramp('34305c', '7476a4', 'b0b8d6', 'e2eaf4', 'ffffff'); FACE = ramp('26285a', '5468a8', '84a8d8', 'b8dcf0', 'eafaff'); PINK = ramp('803468', 'd8689a', 'ffacc0'); ICE = ramp('1e4a86', '3c8ac4', '7cc8ea', 'c0f0fa', 'ffffff'); WOOD = ramp('3a1c1c', '84502c', 'cc9048', 'f4d090'); BOOT = ramp('120e1e', '2c2640', '544a6c', '9084a8'); EYES = ramp('5a2a08', 'd07a18', 'ffc83c', 'fff8cc')
PALETTE = SHELL + GOLD + HIDE + LINEN + FACE + PINK + ICE + WOOD + BOOT
#  drum: slide, lift and tilt of the drum; hit: how deep its skin sinks, wave: the ring that runs over it; a1, a2: elbow, wrist and stick angle of the far and near arm (0 the stick points left, + it rises); up1, up2: that arm goes behind the head; f1, f2: feet; hat: slide, lift and tilt of the shako; pom: how late its ball is; hole: the skin gives way and he goes in
BASE = dict(x=0., y=0., lean=0., sq=1., wide=1., drum=(0., 0., 0.), hit=0., wave=0., head=(0., 0., 0.), hat=(0., 0., 0.), pom=(0., 0.), a1=((-35., -62.), (-27., -51.), 3.36), a2=((39., -62.), (31., -51.), -.24), up1=0, up2=0, f1=(-13., 0.), f2=(11., 0.), eyes=1., brow=0., jaw=.25, hole=0., roll=0., look_=0., bits=())
def figure(**kw):
    p = dict(BASE); p.update(kw); f = Fig(); at = bend(p['x'], p['y'], p['lean'], p['sq'], p['wide'], 80.); P = lambda *L: [at(q) for q in L]; dr = about((0, -31), p['drum'][2], p['drum'][:2]); ro = p['roll']
    def D(*L): return [at(dr(q)) for q in L]
    F = lambda *L: [(CX + q[0], min(GROUND + .5, GROUND + q[1])) + tuple(q[2:]) for q in L]
    rim = lambda r, y, k, a: (r * math.sin(a), y + k * math.cos(a))                    # a point on a hoop: a 0 in front, + to the right
    # two small boots: all that shows of him below
    for (x, up), hx, lo in () if p['hole'] > .5 else ((p['f2'], 10, -.12), (p['f1'], -11, .06)):
        a = at((hx, -12)); f.limb([a, F((x + 1, -7 - up))[0]], (5., 4.4), LINEN, lo - .06, n=16); f.form(F((x - 5, -9 - up), (x + 6, -9 - up), (x + 6.4, -4 - up), (x + 6, .5 - up, 1), (x - 11, .5 - up, 1), (x - 12, -3.4 - up), (x - 6, -5.4 - up)), BOOT, 4, lo + .08); f.stroke(F((x - 11, -.8 - up), (x + 5.6, -.8 - up)), BOOT[0], .6); f.stroke(F((x - 4.6, -8.4 - up), (x + 5.4, -8.4 - up)), GOLD[2], .8)
    sink = 26 * p['hole'] - 3; B = lambda *L: P(*[(q[0], q[1] + sink) + tuple(q[2:]) for q in L])
    def arm(s, A, lo):
        e, w, a = A; s0, e_, w_ = B(s)[0], B(e)[0], B(w)[0]; n = (w_[0] - e_[0], w_[1] - e_[1]); L = math.hypot(*n) or 1; n = (n[0] / L, n[1] / L); t = (-n[1], n[0]); sg = 1 if s[0] > 0 else -1
        c, s_ = -math.cos(a), -math.sin(a); st = lambda u, v=0: (w_[0] + u * c - v * s_, w_[1] + u * s_ + v * c)
        ue = (e_[0] - s0[0], e_[1] - s0[1]); m = f.limb([s0, (s0[0] + ue[0] * .55, s0[1] + ue[1] * .55 + 1.6), e_, (e_[0] + (w_[0] - e_[0]) * .5 + sg * 1., (e_[1] + w_[1]) / 2 + .6), (w_[0] - n[0] * 3, w_[1] - n[1] * 3)], (5.6, 5., 5.2, 4.6, 3.8), LINEN, lo + .04, lambda q, d: -.20 * np.exp(-((q - .47) / .035) ** 2) - .12 * np.exp(-((q - .56) / .03) ** 2), n=50)[0]; f.stroke([(s0[0] + ue[0] * .3, s0[1] + ue[1] * .3 + 4), (s0[0] + ue[0] * .55, s0[1] + ue[1] * .55 + 3.4), (e_[0] - sg * 2, e_[1] + 2.6)], LINEN[1], .6, m); g = (w_[0] - n[0] * 4.4, w_[1] - n[1] * 4.4); f.form([(g[0] + t[0] * 4.8 - n[0] * 2.4, g[1] + t[1] * 4.8 - n[1] * 2.4), (g[0] + t[0] * 4.6 + n[0] * 2, g[1] + t[1] * 4.6 + n[1] * 2), (g[0] - t[0] * 4.6 + n[0] * 2, g[1] - t[1] * 4.6 + n[1] * 2), (g[0] - t[0] * 4.8 - n[0] * 2.4, g[1] - t[1] * 4.8 - n[1] * 2.4)], SHELL, 2, lo + .14)
        f.limb([st(-7), st(24)], (1.6, 1.3), WOOD, .08, n=40); q = st(26.4); f.form([st(23, -1.6), st(26, -3.1), st(29.6, 0), st(26, 3.1), st(23, 1.6)], WOOD, 3, .22)
        f.orb(w_[0], w_[1], 4.1, 3.9, FACE, .06 + lo); [f.stroke([(w_[0] + c * 2.4 * 0 - 2.6 + 1.9 * k, w_[1] - 2.6), (w_[0] - 2.6 + 1.9 * k, w_[1] + 1.8)], FACE[1], .45) for k in range(3)]
        f.orb(s0[0] + sg, s0[1] - 3.4, 6.4, 3.2, GOLD, .02, .2 * sg); [f.stroke([(s0[0] + sg + u, s0[1] - 2), (s0[0] + sg + u * 1.2, s0[1] + 3.4)], GOLD[3 if k % 2 else 1], .8) for k, u in enumerate((-5, -2.6, 0, 2.6, 5))]
    s1, s2 = (-13., -54.), (17., -54.); RX, RY, T_, B_ = 34., 8.6, -48., -17.; E = [(RX * math.cos(a), T_ + RY * math.sin(a)) for a in np.linspace(0, tau, 40)[:-1]]; ho = p['hole']
    if ho > .05: f.form(D(*E), GOLD, 2, -.1, soft=False); f.flat(poly(D(*[(q[0] * .92, T_ + (q[1] - T_) * .8 + .6) for q in E])), SHELL[0]); [f.form(D((x - 5, T_ - 6), (x + 5, T_ - 6.6), (x + g, T_ - 6 - L, 1)), HIDE, 2, -.06) for x, g, L in ((-20, -4, 8), (-8, 3, 11), (6, -3, 9), (20, 4, 10))]
    f.form(B((-14, -57), (-20, -48), (-20, -30), (22, -30), (22, -48), (17, -57), (2, -61)), LINEN, 8, -.04); f.stroke(B((-10, -57), (4, -40)), SHELL[2], 1.7); f.stroke(B((14, -57), (0, -40)), SHELL[2], 1.7)
    if p['up1']: arm(s1, p['a1'], -.08)
    if p['up2']: arm(s2, p['a2'], -.02)
    # his head: blue with cold, and awake since the retreat
    o = B((1 + p['head'][0], -57 + p['head'][1]))[0]; hd = about((1, -57), p['head'][2] + .010 * p['lean'], (o[0] - CX - 1, o[1] - GROUND + 57)); K = lambda *L: [(CX + z[0], GROUND + z[1]) + tuple(z[2:]) for z in (hd(q) for q in L)]; j = p['jaw']
    f.form(B((-11, -60), (-6, -55), (2, -54), (12, -57), (14, -62), (2, -62)), SHELL, 3, .06)
    f.form(K((13, -76), (18, -72), (19, -66), (16, -62), (12, -66)), FACE, 3, -.12); f.form(K((10, -80), (17, -76), (20, -69, 1), (15, -70), (16, -63, 1), (10, -68)), ICE, 3, -.04)
    h = f.form(K((-13, -80), (-16, -72), (-15, -64), (-9, -57 + 1.6 * j), (0, -55.4 + 2 * j), (9, -58 + j), (14, -65), (14, -78), (2, -84)), FACE, 9, .06)
    for u, w in ((-12, 2.6), (8.4, 3.6)): q = K((u, -65))[0]; f.flat((np.hypot((X - q[0]) / w, (Y - q[1]) / 2.5) < 1) & h & (BAYER < .8), PINK[1]); f.flat((np.hypot((X - q[0] + .8) / w, (Y - q[1] + .8) / 2.4) < .45) & h, PINK[2])
    for u, w, z in ((-9.6, 4.3, .25), (3., 5.3, -.25)):
        q = K((u, -71.6))[0]; f.flat((np.hypot((X - q[0]) / (w + 1.2), (Y - q[1]) / (w + .9)) < 1) & h, FACE[1]); f.flat((np.hypot((X - q[0]) / (w + .3), (Y - q[1]) / (w + .1)) < 1) & h, FACE[0]); f.eye(q[0], q[1], w, w * .96, LINEN, p['eyes'], z * p['brow'], FACE[0], look=(0, 0), cut=h, k=1.6)
        if p['eyes'] > .35: f.flat((np.hypot(X - q[0] + 1.3 - 2 * p['look_'], Y - q[1] - .3) < 1.25), FACE[0])
        b = 1.5 * p['brow'] * (1 if u < 0 else -1); f.stroke(K((u - w, -77.6 - b * .5), (u + w * .8, -77.6 + b * .5)), ICE[4], 1.1)
    m = f.flat(ring(K((-10, -62.4), (-3, -62.8), (5, -62), (3, -59 + 4 * j), (-3, -58 + 5 * j), (-8, -59.4 + 4 * j))) & (grow(h)), SHELL[0]); f.teeth(K((-8.6, -62.6))[0], K((3.4, -62.4))[0], 5, 1.4 + 1.6 * j, HIDE, .95, .86)
    if j > .6: q = K((-3, -58.6 + 4 * j))[0]; f.flat((np.hypot((X - q[0]) / 3.6, (Y - q[1]) / 1.7) < 1), PINK[1])
    f.form(K((-6.6, -69), (-9.6, -67), (-9.4, -64.4), (-5.4, -64), (-3.2, -66)), PINK, 2, .1); f.form(K((-9, -64.6), (-6.2, -64.2), (-7.6, -59.4, 1)), ICE, 1, .24)
    # a shako made for a bigger boy
    t = about((0, -79), p['hat'][2], p['hat'][:2]); N = lambda *L: K(*[t(q) for q in L]); q = N((7, -95.4))[0]; pm = (q[0] + 3 + p['pom'][0], q[1] - 4 + p['pom'][1])
    m = f.form(N((-15, -80), (-18, -92.8), (-15, -96), (2, -97.6), (18, -95.2), (20, -91.2), (15, -79), (0, -76)), SHELL, 8, .0); f.form(N((-18.6, -92), (-18.4, -96), (-8, -98.4), (8, -98.4), (19.6, -95.68), (20.4, -91.68), (8, -94.4), (-8, -94.4)), GOLD, 2, .02); f.form(N((-16, -82.4), (-6, -80.32), (8, -80.32), (16, -82.4), (15, -78), (4, -75.4), (-8, -75.6), (-16, -78.6)), GOLD, 2, -.04)
    f.form(N((-19, -76.6), (-12, -80), (2, -80.32), (2, -77.6), (-9, -76), (-18, -73.6)), BOOT, 2, .12); z = N((-6, -88))[0]
    f.form([(z[0] + (6.4 if k % 2 == 0 else 2.9) * math.sin(k * math.pi / 6 + p['hat'][2]), z[1] - (6.4 if k % 2 == 0 else 2.9) * math.cos(k * math.pi / 6 + p['hat'][2]), 1) for k in range(12)], GOLD, 2, .22); f.orb(z[0], z[1], 1.9, 1.9, ICE, .2)
    f.stroke(N((4, -93.6), (9, -86.4), (15, -83.2)), LINEN[3], 1.1); f.stroke([N((8, -95.2))[0], pm], WOOD[1], 1.1); f.orb(pm[0], pm[1], 6., 5.8, LINEN, .02, 0, .3, 3)
    f.form(N((8, -99.2), (13, -98.08), (20, -96.8), (22, -92.8), (18, -92), (16, -94.4), (12, -92.8), (8, -96)), LINEN, 2, .14)
    # the drum
    up_, dn = [rim(RX, T_, RY, a) for a in np.linspace(-math.pi / 2, math.pi / 2, 13)], [rim(RX - 2.4, B_, RY, a) for a in np.linspace(math.pi / 2, -math.pi / 2, 13)]
    m = poly(D(*up_, *dn)); c0, c1 = D((0, T_), (0, B_)); ax = (c1[0] - c0[0], c1[1] - c0[1]); L = math.hypot(*ax) or 1; ax = (ax[0] / L, ax[1] / L); u = ((X - c0[0]) * ax[1] - (Y - c0[1]) * ax[0]) / (RX * p['wide'])
    f.part(m, SHELL, .50 - .30 * u + .30 * np.exp(-((u + .45) / .20) ** 2) - .22 * np.clip(np.abs(u) - .72, 0, 1) / .28 + .06 * (noise(X * .3, Y * .3, 5) - .5))
    for k in range(-3, 4):                                               # flames of gold, up and down, that go round it
        a0, a1 = (k - .5) * .50 + ro % .5, (k + .5) * .50 + ro % .5
        if max(abs(a0), abs(a1)) > 1.62: continue
        a0, a1 = max(-1.55, a0), min(1.55, a1); am = (a0 + a1) / 2; lo = -.06 - .22 * math.sin(am); f.form(D(rim(RX, T_ + 5, RY, a0) + (1,), rim(RX - .4, T_ + 14, RY, am) + (1,), rim(RX, T_ + 5, RY, a1) + (1,)), GOLD, 2, lo, line=SHELL[0]); f.form(D(rim(RX - 2, B_ - 4, RY, a0) + (1,), rim(RX - 1.6, B_ - 12, RY, am) + (1,), rim(RX - 2, B_ - 4, RY, a1) + (1,)), GOLD, 2, lo - .06, line=SHELL[0])
    for k in range(-3, 4):
        a = k * .50 + .25 + ro % .5
        for d in (-.25, .25):
            if abs(a) < 1.45 and abs(a + d) < 1.5: f.stroke(D(rim(RX + .6, T_ + 4, RY, a), rim(RX - 1, B_ - 3, RY, a + d)), HIDE[3 if a < .6 else 2], .8, m)
    q = D(rim(RX, -32.6, RY, -.16))[0]; f.orb(q[0], q[1], 8.4 * p['wide'], 8.4, GOLD, .02); f.orb(q[0], q[1], 6.4 * p['wide'], 6.4, ICE, -.14)
    for k in range(3): a = k * math.pi / 3 + .26 + ro; f.stroke([(q[0] - 5 * math.cos(a), q[1] - 5 * math.sin(a)), (q[0] + 5 * math.cos(a), q[1] + 5 * math.sin(a))], ICE[4], .8)
    def hoop(y, r, lo, w=4.4): A = np.linspace(-math.pi / 2, math.pi / 2, 15); f.form(D(*[rim(r, y - w / 2, RY, a) for a in A], *[rim(r, y + w / 2, RY, a) for a in A[::-1]]), GOLD, 2, lo, soft=False)
    hoop(B_ + .6, RX - 1.4, -.10)
    for a, L in ((-1.3, 5), (-.86, 8), (-.45, 4), (.1, 6), (.6, 9), (1.05, 5), (1.36, 7)): q = D(rim(RX - 1, B_ + 2, RY, a))[0]; q = (q[0], min(q[1], GROUND - 3)); L = min(L, GROUND - q[1]); f.form([(q[0] - 1.9, q[1] - 1), (q[0] + 1.9, q[1] - 1), (q[0] + .2, q[1] + L, 1)], ICE, 1, .16)
    if ho <= .05:
        z = f.form(D(*E), HIDE, 4, .10, .05, soft=False); s0 = D((0, T_))[0]; dx, dy = (X - s0[0]) / RX / p['wide'], (Y - s0[1]) / RY; r2 = np.hypot(dx, dy); f.ink(z & (r2 < .92), HIDE, .74 - .22 * dx - .16 * dy - .42 * p['hit'] * np.exp(-(r2 / .42) ** 2) + .05 * (noise(X * .4, Y * .9, 6) - .5))
        for k in (.32, .68): f.stroke(D(*[(RX * k * math.cos(a), T_ + RY * k * math.sin(a)) for a in np.linspace(0, tau, 20)]), HIDE[2], .45, z) if p['wave'] > 0 else None
        if p['wave'] > 0: w_ = z & (np.abs(r2 - .16 - .8 * p['wave']) < .09); f.flat(w_, HIDE[1])
        f.stroke(D((8, T_ - 5), (15, T_ - 1), (12, T_ + 3), (19, T_ + 6)), HIDE[1], .5, z); f.stroke(D((15, T_ - 1), (22, T_ - 2)), HIDE[1], .45, z); f.form(D((24, T_ - 6), (33, T_ - 1), (31, T_ + 3), (25, T_ + 2), (20, T_ - 3)), LINEN, 2, .14, cut=z)
    hoop(T_ + 1.6, RX + 1, .06, 5.)
    for a, L in ((-1.1, 6), (-.62, 4), (.36, 5), (.84, 7), (1.3, 5)): q = D(rim(RX + 1, T_ + 3.4, RY, a))[0]; f.form([(q[0] - 1.8, q[1] - 1), (q[0] + 1.8, q[1] - 1), (q[0], q[1] + L, 1)], ICE, 1, .16)
    if ho > .05: [f.form(D((x - 5, T_ + y), (x + 5, T_ + y), (x + g, T_ + y - L, 1)), HIDE, 2, .1) for x, y, g, L in ((-22, 6, -5, 7), (-9, 8, 2, 9), (5, 8, -3, 8), (18, 7, 4, 10), (28, 5, 7, 6))]
    if not p['up2']: arm(s2, p['a2'], .02)
    if not p['up1']: arm(s1, p['a1'], .02)
    for x, y, r_ in p['bits']: f.form([(CX + x - r_, GROUND + min(-.6, y)), (CX + x, GROUND + min(-.6, y) - r_), (CX + x + r_, GROUND + min(-.6, y) - .3), (CX + x + .3 * r_, min(GROUND + .5, GROUND + y + r_))], HIDE, 1, .2, soft=False)
    f.at = at; f.D = D; f.p = p; return f
def boom(f, x, y, k, a0=math.pi, wide=1., n=3, r=GOLD):               # what a blow on the skin leaves in the air: broken rings that open
    d = np.hypot(X - x, (Y - y) * 1.1); an = np.abs((np.arctan2(Y - y, X - x) - a0 + math.pi) % tau - math.pi); hot = np.zeros((H, W))
    for j in range(n): e = 12 + 13 * j + 22 * k; hot = np.maximum(hot, np.clip(1 - np.abs(d - e - 1.6 * np.sin(an * 9 + j)) / (3.2 - .5 * j), 0, 1) ** .6 * np.clip((wide - .1 * j - an) * 3, 0, 1) * (1.1 - .2 * j) * (1 - .35 * k))
    f.glow(np.where(f.solid, 0, hot), r)
def tap(h): return max(0., math.sin(math.pi * h))
def lift(k): return (0., .28, .8, 1., 1.05, 1.05, 1.02, 1., .96, .9, .8, .42)[k % 12]
def far(h): return ((-35 - 1 * h, -62 - 5 * h), (-27 - 4 * h, -51 - 10 * h), 3.36 - 1.75 * h)
def near(h): return ((39 + 1 * h, -62 - 5 * h), (31 + 4 * h, -51 - 10 * h), -.24 + 1.75 * h)
def idle(i):
    t, b, l, l2, l3 = sway(i); h1, h2 = lift(i), lift(i + 6); q = i % 6; beat = {0: 1., 1: .6, 2: .2}.get(q, 0.)     # one, two; one, two: his feet have never stopped
    return figure(a1=far(h1), a2=near(h2), hit=beat, wave=(q + 1) / 5 if q < 4 else 0., sq=1 - .022 * beat + .012 * (q == 4), wide=1 + .010 * beat, lean=1.3 * math.sin(tau * t), drum=(0, .6 * beat, .022 * math.sin(tau * t)), head=(.6 * l2, 1. * beat - .5, .05 * math.sin(tau * (t - .06))), hat=(0, -.8 * (q in (1, 2)), .03 * l3), pom=(-1.6 * l2, 1.4 * math.sin(tau * 4 * (t - .06))),
        f1=(-13, 3.2 * tap(((i + 4) % 12 - 5) / 6)), f2=(11, 3.2 * tap(((i + 10) % 12 - 5) / 6)), eyes={9: .4, 10: .08, 11: .5}.get(i, 1.), jaw=.25 + .2 * beat, look_=.5 if 14 < i < 20 else 0.)
AT = steps(BASE, None, dict(lean=4, sq=.95, wide=1.02, a1=((-37, -68), (-32, -76), 2.3), a2=((39, -68), (36, -76), .9), drum=(1, 0, .05), head=(1, 1, .05), jaw=.1, brow=.7, hit=0., wave=0., f1=(-13, 0), f2=(11, 0), pom=(2, 1)), dict(lean=9, sq=.90, wide=1.05, up1=1, up2=1, a1=((-31, -76), (-24, -94), 2.0), a2=((39, -74), (35, -92), 1.9), drum=(3, 0, .12), head=(1, 2, .08), hat=(0, 1, 0), brow=1.1, jaw=0., pom=(4, 2)), dict(x=5, lean=16, sq=.87, wide=1.07, a1=((-27, -80), (-13, -100), 2.3), a2=((39, -76), (40, -96), 2.4), drum=(4, 1, .20), head=(2, 2, .14), brow=1.3, eyes=1.05, f1=(-12, 4), pom=(5, 3)),
    dict(x=-24, y=11, lean=-9, sq=1.06, wide=.97, a1=((-32, -82), (-36, -101), 1.25), a2=((22, -86), (13, -106), 1.35), drum=(-3, -2, -.20), head=(-1, -1, -.04), hat=(1, -5, .08), jaw=1.1, brow=1., eyes=1.1, f1=(-32, 9), f2=(-10, 14), pom=(5, 4)), dict(x=-46, y=0, lean=-20, sq=.86, wide=1.08, up1=0, up2=0, a1=((-36, -52), (-49, -44), -.62), a2=((24, -50), (4, -41), -.30), drum=(-5, 4, -.30), head=(-2, -5, -.06), hat=(-1, 0, -.05), jaw=1.3, eyes=1.1, hit=1., wave=.2, f1=(-56, 0), f2=(-26, 2), pom=(-5, -2), bits=((-30, -56, 2.), (14, -62, 1.8))), dict(lean=-18, sq=.90, wide=1.06, a1=((-36, -54), (-48, -47), -.50), a2=((25, -52), (5, -43), -.10), head=(-2, -4, -.03), drum=(-4, 3, -.26), jaw=.9, hit=.5, wave=.7, pom=(-3, 2), bits=((-38, -40, 2.), (26, -44, 1.8))),
    dict(x=-32, y=5, lean=-6, sq=1.02, wide=1., a1=((-37, -64), (-34, -62), 2.9), a2=((34, -66), (22, -64), .1), drum=(-1, 0, -.10), head=(-1, 0, 0.), hat=(0, -2, .04), jaw=.4, eyes=1., brow=.5, hit=0., wave=0., f1=(-44, 5), f2=(-20, 6), pom=(2, 3), bits=()), dict(x=-13, y=2, lean=2, sq=.97, wide=1.02, a1=((-35, -62), (-28, -55), 3.2), a2=((37, -63), (28, -57), -.1), drum=(0, 1, .03), head=(0, 1, .03), hat=(0, 0, 0.), f1=(-25, 0), f2=(-1, 4), brow=.2, pom=(1, -1), jaw=.3), dict(x=-3, y=0, lean=0, sq=1., wide=1., a1=((-35, -62), (-27, -52), 3.3), a2=((39, -65), (32, -60), .25), drum=(0, 0, 0.), f1=(-15, 2), f2=(9, 0), brow=0., head=(0, 0, 0.), pom=(0, 0)))
def attack(i):
    if i == 0: return idle(0)
    f = figure(**AT[i])
    if i == 4: keep = f.lit.copy(); sweep(f, CX - 22, GROUND - 84, 60, 5.3, 3.3, 20, .95, GOLD); f.lit &= keep | ~f.solid
    if i == 5: f.glow(blast(CX - 108, GROUND - 28, 19, 1.05, 4) * (~f.solid), GOLD); boom(f, CX - 82, GROUND - 32, .1, wide=1.05); dust(f, CX - 52, GROUND - 1, 9, 34, 1.1, 2)
    if i == 6: f.glow(blast(CX - 110, GROUND - 28, 12, .5, 6) * (~f.solid), GOLD); boom(f, CX - 82, GROUND - 32, .9, wide=.95); dust(f, CX - 52, GROUND - 2, 9, 40, .7, 2)
    return f
UPF, UPN = ((-36, -68), (-37, -78), 1.75), ((40, -68), (42, -78), 1.4)
CT = steps(BASE, None, dict(sq=1.03, a1=((-37, -68), (-34, -74), 2.4), a2=((40, -68), (37, -74), .7), head=(0, -2, -.03), eyes=1.1, jaw=.1, brow=.4), dict(sq=.94, wide=1.03, a1=UPF, a2=UPN, head=(0, 1, .02), brow=1., pom=(0, 3)), dict(sq=1.02, wide=.99, a1=far(0), a2=UPN, hit=1., wave=.25, jaw=.7, eyes=1.15, head=(-1, -1, -.05), drum=(0, 1, -.04), pom=(-3, -4), f1=(-13, 3)), dict(sq=.97, wide=1.02, a1=UPF, a2=near(0), wave=.5, head=(1, 0, .05), drum=(0, 1, .04), pom=(3, 4), f1=(-13, 0), f2=(11, 4), hat=(0, -3, .03)), dict(sq=1.04, wide=.98, a1=far(0), a2=UPN, wave=.25, jaw=1.1, head=(-1, -2, -.07), drum=(0, 1, -.05), pom=(-4, -5), f1=(-13, 5), f2=(11, 0), hat=(0, -5, -.04)),
    dict(sq=.97, wide=1.02, a1=UPF, a2=near(0), wave=.5, jaw=1.3, head=(1, 0, .07), drum=(0, 1, .05), pom=(4, 5), f1=(-13, 0), f2=(11, 5), hat=(0, -2, .05)), dict(sq=1.04, wide=.98, a1=far(0), a2=UPN, wave=.25, head=(-1, -2, -.06), drum=(0, 1, -.05), pom=(-4, -5), f1=(-13, 5), f2=(11, 0), hat=(0, -5, -.03)), dict(sq=.98, wide=1.01, a1=UPF, a2=near(0), wave=.5, jaw=.8, head=(1, 0, .04), drum=(0, 1, .03), pom=(3, 3), f1=(-13, 0), f2=(11, 3), hat=(0, -1, .02)), dict(sq=1., wide=1., a1=far(.1), a2=near(.6), wave=.8, hit=.4, jaw=.5, head=(0, 0, -.02), drum=(0, 0, 0.), pom=(-1, -2), f2=(11, 0), hat=(0, 0, 0.), brow=.5), dict(a1=far(.5), a2=near(.7), hit=0., wave=0., jaw=.3, head=(0, 0, 0.), pom=(0, 1), brow=.2, eyes=1.), None)
def cast(i):
    if i in (0, 11): return idle(0)
    f = figure(**CT[i])
    if 3 <= i <= 9: k = ((i - 3) % 3) / 3; o = {3: .7, 4: .9, 8: .8, 9: .5}.get(i, 1.); d = np.hypot((X - CX) * .86, Y - GROUND + 50); an = np.arctan2(Y - GROUND + 50, (X - CX) * .86); f.glow(np.where(~grow(f.solid) & (Y < GROUND - 8), sum(np.clip(1 - np.abs(d - e - 1.8 * np.sin(an * 14 + i * 2)) / 2.6, 0, 1) ** .6 * np.clip(np.sin(an * 5 + j) + .7, 0, 1) * (1.15 - .28 * j) * o for j, e in enumerate((44 + 17 * k, 61 + 17 * k))), 0), GOLD)
    return f
HT = steps(BASE, dict(x=5, lean=13, sq=.97, a1=((-37, -72), (-43, -86), .9), a2=((41, -72), (46, -86), 2.2), drum=(3, 0, .16), head=(3, -1, .22), hat=(3, -9, .28), pom=(-6, -3), eyes=.15, brow=-1.2, jaw=1.1, hit=.9, wave=.3, f1=(-14, 7), f2=(10, 0), bits=((-40, -58, 2.2), (-48, -44, 1.8))), dict(x=10, lean=19, sq=.94, a1=((-35, -78), (-39, -95), 1.3), a2=((40, -78), (47, -94), 1.9), drum=(5, 0, .24), head=(4, 0, .32), hat=(6, -15, .5), pom=(-8, 2), hit=.4, wave=.7, f1=(-12, 13), f2=(13, 2), bits=((-52, -62, 2.2), (-64, -38, 1.8))), dict(x=9, lean=6, sq=.95, wide=1.03, a1=((-37, -68), (-38, -76), 1.9), a2=((41, -68), (44, -74), 1.2), drum=(2, 0, .04), head=(1, 1, .10), hat=(2, -5, .16), pom=(2, 5), eyes=.6, jaw=.7, hit=0., wave=0., f1=(-8, 2), f2=(18, 0), bits=((-60, -40, 2.2), (-76, -12, 1.8))),
    dict(x=6, lean=-3, sq=.97, wide=1.02, a1=((-36, -65), (-30, -62), 2.9), a2=((39, -65), (34, -62), .1), drum=(0, 1, -.05), head=(0, 1, -.03), hat=(0, 1, -.05), pom=(3, -2), eyes=.85, brow=.9, jaw=.2, f1=(-9, 0), f2=(16, 0), bits=((-66, -1, 2.), (-84, -1, 1.6))), dict(x=3, lean=1, sq=1.01, wide=1., a1=far(.3), a2=near(.5), drum=(0, 0, .02), head=(0, 0, 0.), hat=(0, 0, 0.), pom=(-1, 1), brow=1.1, eyes=.95, f1=(-11, 3), f2=(13, 0), bits=()), dict(x=1, lean=0, sq=1., a1=far(.1), a2=near(.9), drum=(0, 0, 0.), brow=.5, eyes=1., pom=(0, 0), f1=(-13, 0), f2=(11, 1)), None)
def hurt(i): return idle(0) if i == 6 else figure(**HT[i])
IN = dict(x=6, lean=0, up1=1, up2=1, f1=(-8, 0), f2=(16, 0), brow=-1., hit=0., wave=0.)
DT = steps(BASE, dict(HT[0]), dict(HT[1]), dict(x=9, lean=5, sq=.96, a1=((-36, -66), (-32, -70), 2.7), a2=((40, -66), (37, -70), .5), drum=(1, 0, .04), head=(1, 1, .08), hat=(2, -4, .14), pom=(2, 4), eyes=.7, brow=-.8, jaw=.4, f1=(-8, 0), f2=(18, 0), hit=0., wave=0., bits=((-60, -20, 2.2), (-76, -1, 1.8))), dict(IN, sq=1.04, a1=((-31, -78), (-24, -97), 1.9), a2=((38, -78), (33, -97), 1.3), drum=(0, 0, 0.), head=(0, -2, 0.), hat=(0, -2, 0.), brow=1.3, eyes=1.1, jaw=1.1, pom=(0, -3), bits=()), dict(IN, sq=.88, wide=1.07, up1=0, up2=0, a1=far(-.1), a2=near(-.1), hit=1., wave=.3, head=(0, 2, 0.), hat=(0, -7, 0.), brow=1., eyes=1.2, jaw=1.3, pom=(0, -7), bits=((-14, -62, 2.4), (18, -66, 2.2), (-30, -70, 1.8), (34, -60, 1.8))),
    dict(IN, sq=1., wide=1., hole=.35, a1=((-34, -76), (-40, -94), 1.1), a2=((41, -76), (46, -94), 2.), head=(0, 0, 0.), hat=(0, -10, .05), brow=-1.4, eyes=1.25, jaw=1.3, pom=(0, -9), bits=((-26, -84, 2.4), (30, -92, 2.2), (-50, -78, 1.8), (56, -72, 1.8))), dict(IN, y=-4, hole=.8, drum=(0, 5, .03), a1=((-26, -78), (-27, -97), 1.4), a2=((30, -78), (31, -97), 1.7), hat=(0, -8, .08), eyes=1.25, jaw=1.3, pom=(0, -8), bits=((-40, -62, 2.4), (44, -66, 2.2), (-68, -40, 1.8), (70, -36, 1.8))), dict(IN, y=0, sq=.96, hole=1.3, drum=(0, 14, -.05), a1=((-20, -76), (-22, -92), 1.2), a2=((22, -70), (24, -84), 2.1), hat=(0, 3, -.04), eyes=.9, jaw=.6, pom=(0, 5), bits=((-52, -24, 2.4), (58, -20, 2.2), (-76, -1, 1.8), (80, -1, 1.8))),
    dict(IN, sq=1., hole=1.45, drum=(0, 14, .05), a1=((-16, -66), (-18, -74), 1.), a2=((16, -50), (16, -56), 2.), hat=(0, 6, .05), eyes=.1, jaw=.2, pom=(1, -2), bits=((-56, -1, 2.2), (62, -1, 2.), (-76, -1, 1.8), (80, -1, 1.8))), dict(IN, hole=1.6, drum=(0, 14, -.02), a1=((-14, -48), (-14, -54), 1.), a2=((16, -46), (16, -50), 2.), hat=(0, 8, .12), eyes=.1, jaw=0., pom=(2, 3)), dict(IN, hole=1.65, drum=(0, 14, 0.), a1=((-14, -44), (-14, -46), .8), a2=((16, -44), (16, -46), 2.), hat=(0, 8, .14), eyes=.1, jaw=0., pom=(3, 5)))
def death(i):
    f = figure(**DT[min(i, len(DT) - 1)])
    if i == 4: boom(f, CX + 6, GROUND - 50, .2, -math.pi / 2, 2.4)
    if i == 5: boom(f, CX + 6, GROUND - 50, 1., -math.pi / 2, 2.2)
    if i in (7, 8): dust(f, CX + 6, GROUND - 1, 9, 38, 1. if i == 7 else .6, 3)
    f.gone = {11: .10, 12: .27, 13: .47, 14: .68, 15: .90, 16: 9}.get(i, 0); return f
CLIPS = dict(idle=(idle, 24), attack=(attack, 10), cast=(cast, 12), hurt=(hurt, 7), death=(death, 17)); STRIKES = dict(attack=[5]); VOICE, LIGHT, BITS = 'jackbox', GOLD, SHELL
