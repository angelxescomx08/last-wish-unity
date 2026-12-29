"""Bufón Real: he stands on his hands, juggles with his feet and laughs alone. The knives are real; the joke is not good."""
import kit; CANVAS = (300, 194, 176, 170); kit.canvas(*CANVAS)
from kit import *
LIME = ramp('16240e', '45641a', '8cae28', 'd0e046', 'f8ffb4'); VIO = ramp('180a30', '3c1d70', '6c3cb2', 'a474e4', 'd8b8ff'); FACE = ramp('33203c', '7e6484', 'c6b0c0', 'ecdfdc', 'fffcf4'); RED = ramp('46081e', 'ac1a38', 'f04c4a', 'ffa48c'); GOLD = ramp('4a2410', 'a0621c', 'e0a030', 'ffdc6a', 'fffbd0'); STEEL = ramp('141828', '46526c', '93a4b6', 'dee8ec', 'ffffff'); HIDE = ramp('1c0c14', '5a2a24', '9a5636'); LAUGH = ramp('4a1048', 'b0287c', 'ff5a9c', 'ffc2d6', 'ffffff')
PALETTE = LIME + VIO + FACE + RED + GOLD + STEEL + HIDE + SMOKE
#  everything from the point between his hands: sh: shoulders; bl: belly; hp: hips; k1, a1, t1: near knee, ankle and where the shoe points; k2, a2, t2: the far leg; e1, h1, e2, h2: elbows and palms; head (x, y, turn); jaw; horn: how the horns of the cap lag (x, y); kn: knives in the air (x, y, turn); stuck: knives in the floor (x, turn); skirt: where the points of his tunic fall; bells: loose ones
BASE = dict(sh=(13., -34.), bl=(32., -52.), hp=(22., -76.), k1=(-4., -90.), a1=(-26., -80.), t1=2.75, k2=(0., -97.), a2=(-21., -101.), t2=3.05, e1=(24., -18.), h1=(17., 0.), e2=(4., -20.), h2=(-5., 0.), head=(-13., -40., 0.), jaw=.35, eyes=.9, brow=0., look=(-1., 0.), horn=(0., 0.), kn=(), stuck=(), order=0, bells=(), skirt=(-1., 15.))
def figure(**kw):
    p = dict(BASE); p.update(kw); f = Fig(); G = lambda q: (CX + q[0], min(GROUND + .4, GROUND + q[1])) + tuple(q[2:]); mid = lambda a, b, k=.5: (a[0] + (b[0] - a[0]) * k, a[1] + (b[1] - a[1]) * k); hx_, hy_ = p['horn']
    def cloth(pts, wid, a, b, lo=0., kind='half', n=60, step=9.):  # one tube of motley: two colours, side by side or in lozenges
        pts = [G(q) for q in pts]; m, v, q, d = tube(pts, wid, n); f.part(m, a, v + lo); c = curve(pts, np.linspace(0, 1, n)); I = np.clip(np.round(q * (n - 1)).astype(int), 0, n - 1); T = np.gradient(c, axis=0); L = np.concatenate([[0], np.cumsum(np.hypot(*np.diff(c, axis=0).T))]); w = np.interp(np.linspace(0, 1, n), np.linspace(0, 1, len(wid)), wid)
        s = ((X - c[I, 0]) * T[I, 1] - (Y - c[I, 1]) * T[I, 0]) / (np.hypot(T[I, 0], T[I, 1]) + 1e-6) / w[I]; u = L[I] / step
        g = m & (s > 0) if kind == 'half' else m & ((np.floor(u + s * .8) + np.floor(u - s * .8)) % 2 == 0) if kind == 'loz' else m & False; f.ink(g, b, v + lo); return m
    def bell(x, y, r=2.4): f.orb(x, y, r, r, GOLD, .14); f.flat((np.abs(X - x) < r * .7) & (np.abs(Y - y - r * .35) < .55), GOLD[0])
    def shoe(a, t, r, lo):                                        # a slipper that ends in a curl and a bell
        x, y = G(a); c, s = math.cos(t), math.sin(t); Q = lambda *L: [(x + u * c - v * s, min(GROUND + .4, y + u * s + v * c)) + tuple(z) for u, v, *z in L]; k = 1 if c < 0 else -1
        f.form(Q((-4, -3.6 * k), (3, -4 * k), (9, -2.6 * k), (14, 1.6 * k), (17, 6.4 * k), (15.4, 10 * k), (13.4, 7 * k), (9.6, 4 * k), (3, 4.4 * k), (-3.6, 4 * k), (-6, 0)), r, 3, lo); q = Q((15.6, 11 * k))[0]; bell(*q, 2.1)
        f.form(Q((-6, -5), (-2.4, -5.6), (-1, 0), (-2.4, 5.6), (-6, 5)), GOLD, 2, .05 + lo)
    def leg(k, a, t, r, r2, lo):
        h = p['hp']; cloth([h, mid(h, k, .55), k, mid(k, a, .45), a], (8.6, 7.4, 5.8, 5., 3.2), r, r2, lo, 'loz' if r is LIME else 'none', 70); shoe(a, t, r2, lo)
    def arm(e, h, r, lo):                                         # an arm that carries the whole man; the glove spread on the floor
        s = (p['sh'][0], p['sh'][1]); cloth([s, mid(s, e, .5), e, mid(e, h, .5), (h[0], h[1] - 4)], (6.4, 5.8, 5., 4.4, 3.2), r, r, lo, 'none', 40); x, y = G(h)
        f.form([(x - 5, y - 8), (x + 5, y - 8), (x + 5.6, y - 4.6), (x - 5.6, y - 4.6)], GOLD, 2, .05 + lo); f.form([(x - 4.4, y - 5.4), (x + 4.4, y - 5.4), (x + 5.4, y - 2), (x + 3, y), (x - 4, y), (x - 5.4, y - 2)], FACE, 2, .06 + lo)
        for u, v in ((6.6, .1), (-10.6, -.9), (-7.4, .2), (-2.4, .4), (2.4, .4)): f.limb([(x + u * .3, y - 3), (x + u * .8, y - 1.8 + v * .5), (x + u, y - .8 + v)], (1.7, 1.5, 1.2), FACE, .12 + lo, n=14, line=FACE[0])
    def knife(x, y, r, lo=0.):
        c, s = math.cos(r), math.sin(r); Q = lambda *L: [(CX + x + u * c - v * s, GROUND + y + u * s + v * c) + tuple(z) for u, v, *z in L]; f.slab(Q((-2, -2.2), (8, -2.4), (14, 0), (8, 1.8), (-2, 1.8)), STEEL, .78, .2, .3); f.stroke(Q((-1, -1.4), (8, -1.6)), STEEL[4], .5); f.limb(Q((-9, 0), (-3, 0)), (1.9, 1.7), RED, .1, n=16); f.stroke(Q((-2.6, -3.4), (-2.6, 3.2)), GOLD[3], .9); q = Q((-9.6, 0))[0]; f.orb(q[0], q[1], 1.5, 1.5, GOLD, .1)
    for x, a in p['stuck']: knife(x, -11, math.pi / 2 + a)
    back = [q for k, q in enumerate(p['kn']) if k % 2]; front = [q for k, q in enumerate(p['kn']) if not k % 2]
    for q in back: knife(*q)
    leg(p['k2'], p['a2'], p['t2'], VIO, LIME, -.12); arm(p['e2'], p['h2'], VIO, -.12)
    # the back, bent the wrong way
    cloth([p['sh'], mid(p['sh'], p['bl'], .55), p['bl'], mid(p['bl'], p['hp'], .55), p['hp']], (8.4, 8.8, 8.6, 9., 9.4), LIME, VIO, .02, 'half', 80)
    c = [G(q) for q in (p['sh'], p['bl'], p['hp'])]
    for u in (.24, .42, .60): q, z = curve(c, u), curve(c, u + .03); a = math.atan2(z[1] - q[1], z[0] - q[0]); f.orb(q[0], q[1], 1.6, 1.6, GOLD, .14)
    q, z = curve(c, .80), curve(c, .84); a = math.atan2(z[1] - q[1], z[0] - q[0]); n = (-math.sin(a), math.cos(a)); pass
    B0, B1 = (q[0] - n[0] * 9, q[1] - n[1] * 9), (q[0] + n[0] * 9, q[1] + n[1] * 9); fx, fy = p['skirt']                     # the points of his tunic do what tunics do upside down
    for k in (0, 2, 1):
        u, v = k / 3., (k + 1) / 3.; a, b = (B0[0] + (B1[0] - B0[0]) * u, B0[1] + (B1[1] - B0[1]) * u), (B0[0] + (B1[0] - B0[0]) * v, B0[1] + (B1[1] - B0[1]) * v); e = ((a[0] + b[0]) / 2 + fx + (k - 1) * 3, min(GROUND - 2, (a[1] + b[1]) / 2 + fy)); f.form([a, b, ((b[0] + e[0]) / 2 + 2, (b[1] + e[1]) / 2 + 1), e + (1,), ((a[0] + e[0]) / 2 - 2, (a[1] + e[1]) / 2 + 1)], LIME if k == 1 else VIO, 3, .04); bell(*e, 1.8)
    f.limb([B0, q, B1], (1.8, 1.8, 1.8), HIDE, .2, n=20)
    leg(p['k1'], p['a1'], p['t1'], LIME, VIO, .05)
    if not p['order']: arm(p['e1'], p['h1'], LIME, .04)
    # collar: petals of two colours, a bell at each end
    s0, h0, r0 = G(p['sh']), G(p['head'][:2]), p['head'][2]; m = (h0[0] + (s0[0] - h0[0]) * .55, h0[1] + (s0[1] - h0[1]) * .55 + 3); f.limb([s0, m, (h0[0] + 4, h0[1] + 4)], (7, 5.4, 5.4), FACE, -.2, n=16)
    a0 = math.atan2(s0[1] - h0[1], s0[0] - h0[0])
    for k, a in ((0, -1.9), (4, 1.9), (1, -1.1), (3, 1.1), (2, -.3), (5, .5)): b = a0 + a; x, y = math.cos(b), math.sin(b); e = (m[0] + x * 15 + hx_ * .4, m[1] + y * 14 + 1.5); f.form([(m[0] - y * 5, m[1] + x * 5), (m[0] + x * 9 - y * 4.6, m[1] + y * 8 + x * 4.6), e + (1,), (m[0] + x * 9 + y * 4.6, m[1] + y * 8 - x * 4.6), (m[0] + y * 5, m[1] - x * 5)], VIO if k % 2 else LIME, 3, .06); bell(*e, 1.7)
    head(f, p, bell)
    if p['order']: arm(p['e1'], p['h1'], LIME, .04)
    for q in front: knife(*q)
    for x, y in p['bells']: bell(CX + x, min(GROUND - 2, GROUND + y), 2.4)
    f.p = p; return f
def head(f, p, bell):                                             # half moon: the nose looks for the chin and the chin for the nose
    x0, y0, r = p['head']; z = 1.22; c, s = math.cos(r) * z, math.sin(r) * z; K = lambda *L: [(CX + x0 + u * c - v * s, min(GROUND + .4, GROUND + y0 + u * s + v * c)) + tuple(w) for u, v, *w in L]; j = p['jaw']; hx_, hy_ = p['horn']
    def horn(L, r_, lo):
        n = len(L) - 1; Q = K(*[(q[0] + hx_ * (k / n) ** 1.4, q[1] + hy_ * (k / n) ** 1.4) for k, q in enumerate(L)]); f.limb(Q, (6.8, 5.8, 4., 1.6), r_, lo, n=44); f.stroke([(q[0] - 1, q[1] - 1.6) for q in Q[1:]], r_[4], .5); bell(Q[-1][0], Q[-1][1] + 1.6, 2.8)
    horn(((1, -11), (4, -20), (11, -26), (19, -23)), LIME, -.08); horn(((-5, -10), (-12, -18), (-21, -18), (-25, -10)), VIO, .02)
    # chin first, then the face, then the nose over the laugh
    f.form(K((4, 6 + 2 * j), (-4, 11 + 5 * j), (-12, 12 + 6 * j), (-18, 9 + 5 * j), (-21.6, 2 + 5 * j, 1), (-16, 5.6 + 4 * j), (-11, 5 + 3 * j), (0, 2)), FACE, 4, -.04)
    h = f.form(K((-9, -7), (-10, 0), (-8, 5), (-1, 8), (6, 7), (10, 0), (8, -8), (0, -11)), FACE, 9, .05)
    m = ring(K((-11.6, 3.4), (-6, 4.8), (1, 3.6), (7, -.6), (5.4, 4 + 3 * j), (0, 8 + 5 * j), (-7, 9.4 + 6 * j), (-12.4, 7 + 5 * j))) & f.solid; f.flat(m, RED[0]); f.flat(grow(m) & ~m & f.solid, RED[2])
    if j > .7: q = K((-4, 7.6 + 4 * j))[0]; f.flat((np.hypot((X - q[0]) / 4.6, (Y - q[1]) / 2.2) < 1) & m, RED[2])
    if j > .15: f.teeth(K((-11.4, 4))[0], K((5, 2))[0], 6, 3 + 1.4 * j, FACE, .98, .94, 1.8); f.teeth(K((-10.6, 7 + 4.9 * j))[0], K((2.6, 5.4 + 3.6 * j))[0], 5, -(1.6 + 1.4 * j), FACE, .9, .94, 1.)
    q = K((7, 2.4))[0]; f.flat((np.hypot((X - q[0]) / 2.2, (Y - q[1]) / 1.8) < 1) & h & ~grow(m), RED[3])
    o = p['eyes']
    for e, w, t in ((-6.2, 3.1, -3.6), (2.2, 4.1, -4.2)):
        d = poly(K((e, t - 7.6), (e + w * 1.1, t), (e, t + 6.6), (e - w * 1.1, t))) & h & ~grow(m); f.flat(d, VIO[2]); f.flat(d & (X < K((e, 0))[0][0]), VIO[1]); q = K((e, t))[0]; g = np.hypot((X - q[0]) / w, (Y - q[1]) / 3.9) < 1           # a lozenge painted over each eye
        if o > .15: f.flat(g & h, FACE[0]); y = q[1] + 3.2 - 6.4 * min(1., o); g = (np.hypot((X - q[0]) / (w - .7), (Y - q[1]) / 3.2) < 1) & h; f.glow(np.where(g & (Y > y), .99, 0), LAUGH); f.flat(g & (np.hypot(X - q[0] - p['look'][0], Y - q[1] - p['look'][1]) < 1.5), LAUGH[1])
        else: g = tube(K((e - w * .8, t + 1.8), (e - w * .4, t - 1.2), (e + w * .4, t - 1.2), (e + w * .8, t + 1.8)), (.85, .95, .85), 30)[0] & h; f.flat(grow(g) & h, VIO[0]); f.glow(np.where(g, .95, 0), LAUGH)                                                                                       # laughing eyes: two little arches
    b = 2 * p['brow']; f.stroke(K((-9.4, -7.6 - b * .5), (-6.4, -9.4 - b), (-3.6, -8 + b * .4)), FACE[0], .7); f.stroke(K((-1., -8.4 + b * .4), (2.4, -10 - b), (6.4, -8 - b * .5)), FACE[0], .7)
    f.form(K((-7, -2.4), (-12, -3.6), (-17.6, -.6), (-19.4, 4.8, 1), (-15.4, 3.2), (-11, 3), (-7, 2.6)), FACE, 3, .10); q = K((-17.4, 1.4))[0]; f.orb(q[0], q[1], 2.9, 2.7, RED, .16)
    # the hood, half of each colour
    f.form(K((-11, -5.4), (-9.4, -11), (-1, -14), (2.6, -13.6), (1, -9.6), (-5, -9)), VIO, 4, .06); f.form(K((.6, -14), (8, -12.6), (13, -6), (13.6, 3), (10, 9), (5.6, 10.4), (9, 4.6), (9.6, -3), (6.4, -8.6), (0, -10)), LIME, 4, .0); f.stroke(K((-10.4, -6.2), (-4, -9.2), (1, -9.8), (6.4, -8), (9.4, -2.6), (8.8, 4.6)), GOLD[2], .8)
    horn(((8, -10.6), (17, -15), (24, -9), (25, 1)), VIO, .04)
def orbit(t, n=3, c=(-42., -99.), R=(15., 13.)): return tuple((c[0] + R[0] * math.cos(tau * (t + k / n)), c[1] + R[1] * math.sin(tau * (t + k / n)) - 3 * max(0, -math.sin(tau * (t + k / n))), -tau * (1.5 * t + k / n) + .4) for k in range(n))
def idle(i):
    t, b, l, l2, l3 = sway(i); g = ease((i - 9) / 2.) * (1 - ease((i - 18) / 2.)); ha = g * (1 if i % 2 else -1); c = math.sin(tau * 2 * t * 3)               # two rounds of knives in every breath, and he finds it so funny that he shakes
    return figure(sh=(13 + .3 * l, -34 - .7 * b), bl=(32 + .8 * l2, -52 - .8 * b), hp=(22 + 1.2 * l2, -76 - .9 * b), k1=(-4 + l2, -90 - b - 1.1 * c), a1=(-26 + l2, -80 - 2.6 * c), t1=2.75 + .10 * c, k2=(l2, -97 - b + 1.1 * c), a2=(-21 + l2, -101 + 2.6 * c), t2=3.05 - .10 * c, e1=(24 + .4 * b, -18), e2=(4 - .3 * b, -20), head=(-13 - .3 * l2, -40 - .6 * b + .8 * ha, .03 * l2 + .10 * g + .03 * ha), jaw=.35 + .55 * g + .12 * ha, eyes=0. if g > .5 else {5: .3, 6: .3}.get(i, .9), look=(-1. + .8 * math.sin(tau * 2 * t), -.5), horn=(1.6 * l3 - .8 * ha, 1.2 * l2 + 1.4 * ha), skirt=(-1 + 1.4 * l3, 15), kn=orbit(2 * t))
AT = steps(BASE, None, dict(sh=(16, -31), bl=(36, -48), hp=(29, -72), k1=(5, -90), a1=(-16, -93), t1=3.4, k2=(10, -95), a2=(-6, -108), t2=3.7, e1=(27, -16), e2=(6, -17), head=(-10, -38, .06), jaw=.2, look=(-1, .4), horn=(1, 1), kn=((-28, -112, 3.4), (-36, -104, 3.4), (-30, -96, 3.4))), dict(sh=(17, -34), bl=(30, -55), hp=(31, -80), k1=(26, -101), a1=(38, -115), t1=-.9, k2=(16, -101), a2=(18, -122), t2=-1.8, e1=(28, -17), e2=(8, -18), head=(-8, -40, .16), jaw=.5, brow=-.6, horn=(3, 2), skirt=(-4, 14), kn=((44, -132, -1.2), (28, -140, -1.6), (12, -138, -2.))), dict(sh=(18, -32), bl=(28, -53), hp=(36, -76), k1=(50, -92), a1=(68, -100), t1=.2, k2=(32, -100), a2=(44, -118), t2=-.4, head=(-8, -36, .22), jaw=.7, brow=-1., horn=(4, 3), skirt=(-6, 13), kn=((84, -112, .2), (74, -128, -.2), (60, -134, -.6))),
    dict(sh=(2, -38), bl=(16, -60), hp=(0, -80), k1=(-24, -92), a1=(-48, -88), t1=2.9, k2=(-22, -78), a2=(-46, -72), t2=2.7, e1=(14, -20), h1=(12, -2), e2=(-8, -20), h2=(-12, -1), head=(-26, -46, -.10), jaw=1., eyes=1., horn=(12, -6), skirt=(12, 8), kn=((-72, -104, 2.8), (-80, -88, 2.8), (-66, -118, 2.8))), dict(sh=(-10, -38), bl=(-2, -60), hp=(-28, -68), k1=(-58, -58), a1=(-86, -44), t1=2.7, k2=(-54, -72), a2=(-80, -70), t2=2.9, e1=(4, -20), h1=(6, 0), e2=(-18, -20), h2=(-18, 0), head=(-40, -30, -.16), jaw=1.15, brow=1., horn=(14, -7), skirt=(14, 6), kn=((-122, -40, 2.9), (-116, -70, 2.9), (-134, -56, 3.), (-126, -22, 2.8))), dict(k1=(-57, -55), a1=(-84, -39), a2=(-79, -63), k2=(-54, -68), hp=(-28, -65), head=(-40, -29, -.10), jaw=.9, horn=(4, 3), skirt=(2, 12), kn=((-141, -30, 2.4), (-134, -62, 2.5), (-146, -46, 2.7), (-138, -14, 2.2))),
    dict(sh=(0, -34), bl=(16, -54), hp=(0, -74), k1=(-24, -82), a1=(-44, -68), t1=2.5, k2=(-22, -90), a2=(-44, -86), t2=2.8, e1=(12, -18), h1=(8, 0), e2=(-8, -20), h2=(-14, 0), head=(-26, -38, .05), jaw=.5, brow=0., eyes=.9, horn=(-4, 3), skirt=(-3, 15), kn=()), dict(sh=(9, -33), bl=(28, -51), hp=(16, -76), k1=(-10, -88), a1=(-31, -76), t1=2.6, k2=(-6, -96), a2=(-28, -98), t2=3., e1=(20, -17), h1=(14, 0), e2=(0, -19), h2=(-8, 0), head=(-17, -39, .02), jaw=.3, horn=(-2, 1), skirt=(-1, 15), kn=((-42, -84, -.4), (-46, -96, 1.6), (-30, -106, 3.6))), dict(sh=(12, -34), bl=(31, -52), hp=(20, -76), k1=(-5, -90), a1=(-27, -80), k2=(-1, -97), a2=(-22, -101), t1=2.7, h1=(17, 0), e1=(24, -18), e2=(4, -20), h2=(-5, 0), head=(-14, -40, 0.), horn=(0, 0), kn=orbit(-.06)))
def behind(f, draw):
    lit, light = f.lit.copy(), f.light.copy(); draw(); f.lit[f.solid] = lit[f.solid]; f.light[f.solid] = light[f.solid]
def attack(i):
    f = idle(0) if i == 0 else figure(**AT[i])
    if i == 4: behind(f, lambda: [sweep(f, CX + 4, GROUND - 48, 88 - 9 * k, 5.9, 3.7, 4., 1.) for k in range(3)])
    if i == 5: f.glow(blast(CX - 108, GROUND - 38, 17, 1.05, 5) * (~f.solid), LAUGH); behind(f, lambda: [sweep(f, CX - 26, GROUND - 40, 86 - 9 * k, 4.5, 3.1, 3.4, .8) for k in range(3)]); dust(f, CX - 6, GROUND - 1, 5, 16, .7, 2)
    if i == 6: f.glow(blast(CX - 110, GROUND - 38, 17, .4, 7) * (~f.solid), LAUGH)
    return f
A_ = ((0, 1, 0), (1, 0, 1), (1, 1, 1), (1, 0, 1), (1, 0, 1))
def ja(f, x, y, z, k):                                             # what he hears when he laughs
    x, y = round(x), round(y); m = np.zeros((H, W), bool)
    for g, o in ((((0, 0, 1), (0, 0, 1), (0, 0, 1), (1, 0, 1), (0, 1, 0)), 0), (A_, 4)):
        for v, row in enumerate(g):
            for u, on in enumerate(row):
                if on: m |= (X > x + (u + o) * z) & (X < x + (u + o + 1) * z) & (Y > y + v * z) & (Y < y + (v + 1) * z)
    e = grow(m) & ~m; f.lit &= ~e; f.flat(e & f.solid, VIO[0]); f.glow(np.where(m, k, 0), LAUGH)
LOW = dict(sh=(15, -25), bl=(35, -39), hp=(29, -63), k1=(4, -80), a1=(-19, -76), t1=2.5, k2=(8, -84), a2=(-12, -90), t2=2.8, e1=(29, -13), h1=(19, 0), e2=(1, -14), h2=(-8, 0))
CT = steps(BASE, None, dict(kn=((-44, -108, 1.6), (-56, -100, 1.6), (-34, -98, 1.6)), look=(-1, .6), jaw=.15, head=(-14, -41, -.04)), dict(LOW, sh=(14, -30), hp=(26, -70), k1=(0, -86), a1=(-23, -80), kn=((-46, -52, 1.57), (-60, -40, 1.57), (-74, -64, 1.57)), head=(-12, -36, .0), jaw=.1, eyes=.6, brow=-.5, look=(-1.4, .4)), dict(LOW, kn=(), stuck=((-46, .06), (-60, -.08), (-74, .1)), head=(-10, -31, .06), jaw=.05, brow=1., eyes=1., look=(-1.6, 0)), dict(head=(-9, -33, .24), jaw=1., eyes=0., brow=1., horn=(5, 4)), dict(head=(-9, -30, .16), jaw=.6, horn=(3, 7), sh=(15, -24), hp=(29, -61), a1=(-18, -72)), dict(head=(-8, -34, .28), jaw=1.05, horn=(6, 2), sh=(15, -26), hp=(29, -64), a1=(-19, -78)), dict(head=(-9, -30, .16), jaw=.6, horn=(3, 7), sh=(15, -24), hp=(29, -61), a1=(-18, -72)), dict(head=(-9, -33, .22), jaw=.95, horn=(4, 2), sh=(15, -26), hp=(29, -64), a1=(-19, -77)), dict(LOW, head=(-10, -33, .06), jaw=.5, eyes=.8, brow=.2, horn=(0, 0), stuck=((-46, .2), (-60, -.3), (-74, .3))), dict(BASE, stuck=(), sh=(13, -32), hp=(24, -73), k1=(-2, -88), a1=(-24, -78), kn=((-40, -64, 0.), (-54, -86, 2.), (-38, -106, 4.)), jaw=.4), None)
def cast(i):
    if i in (0, 11): return idle(0)
    f = figure(**CT[i])
    if i == 3: dust(f, CX - 60, GROUND - 1, 6, 20, .6, 3)
    if 4 <= i <= 8:
        k = {4: .7, 5: .9, 6: 1., 7: .85, 8: .55}[i]; d = np.zeros((H, W), bool)
        for x in (-46, -60, -74): d |= (np.abs(X - CX - x) < 5.5) & (Y > GROUND - 25) & (Y < GROUND)
        e = grow(grow(f.solid & (X < CX - 34))) & ~grow(f.solid) & d; f.glow(np.where(e, k, 0), LAUGH)          # nobody crosses a line of knives to hear the end
        for n, (x, y, z) in enumerate(((-52, -58, 2), (-80, -82, 3), (-48, -104, 2))):
            u = i - 4 - n
            if 0 <= u <= 3: ja(f, CX + x - 2 * u, GROUND + y - 5 * u + 2 * (i % 2), z, (1., .8, .55, .3)[u])
    return f
HT = steps(BASE, dict(sh=(20, -34), bl=(38, -52), hp=(42, -74), k1=(48, -96), a1=(58, -112), t1=-.8, k2=(58, -90), a2=(76, -98), t2=.1, e1=(32, -20), h1=(22, 0), e2=(6, -20), h2=(-2, -7), head=(-4, -44, .42), jaw=.9, eyes=.2, brow=1.2, horn=(7, -5), skirt=(8, 10), kn=((-46, -108, .4), (-62, -84, 1.8), (-30, -122, 3.)), look=(0, 0)), dict(sh=(26, -32), bl=(44, -48), hp=(52, -70), k1=(64, -88), a1=(78, -98), t1=-.2, k2=(72, -78), a2=(90, -78), t2=.5, e1=(38, -18), h1=(27, 0), e2=(10, -22), h2=(0, -14), head=(2, -43, .58), jaw=1.1, horn=(9, -7), kn=((-56, -100, 1.4), (-74, -64, 2.8), (-34, -128, 4.))), dict(sh=(22, -31), bl=(40, -49), hp=(38, -73), k1=(28, -95), a1=(16, -108), t1=-2.4, k2=(36, -96), a2=(34, -116), t2=-1.7, e1=(33, -17), h1=(24, 0), e2=(8, -18), h2=(0, 0), head=(-4, -38, .2), jaw=.5, eyes=.9, horn=(-4, 3), skirt=(-3, 14), kn=((-62, -72, 2.6), (-78, -30, 3.6), (-38, -108, 5.)), look=(-1, -.6)), dict(sh=(17, -32), bl=(36, -50), hp=(29, -74), k1=(4, -92), a1=(-16, -86), t1=2.9, k2=(8, -97), a2=(-12, -106), t2=3.3, e1=(28, -17), h1=(20, 0), e2=(6, -19), h2=(-2, 0), head=(-10, -38, .06), jaw=.3, brow=0., horn=(-2, 1), kn=((-60, -34, 3.8), (-40, -72, 6.))), dict(sh=(15, -33), bl=(33, -51), hp=(24, -75), k1=(-2, -90), a1=(-24, -78), t1=2.7, k2=(2, -97), a2=(-19, -102), t2=3.1, h1=(18, 0), e1=(25, -18), e2=(5, -20), h2=(-4, 0), head=(-12, -39, .02), jaw=.35, horn=(1, 1), kn=((-38, -60, 7.2), (-50, -88, 1.4))), dict(BASE, kn=((-32, -88, 0.), (-52, -106, 2.2), (-54, -92, 4.4))), None)
def hurt(i): return idle(0) if i == 6 else figure(**HT[i])
# the last trick: he falls, and the knives come down one by one around him, without touching him. That is the funniest of all
DT = steps(BASE, dict(HT[0]), dict(HT[1]), dict(sh=(22, -30), bl=(36, -48), hp=(28, -72), k1=(8, -92), a1=(-6, -110), t1=-2.4, k2=(38, -94), a2=(52, -106), t2=-.4, e1=(34, -18), h1=(26, 0), e2=(6, -24), h2=(-14, -18), head=(-6, -38, .1), jaw=.2, eyes=1.05, brow=-1., look=(0, -1.4), horn=(0, 2), skirt=(-2, 14), kn=((-52, -132, 1.2), (2, -138, 2.2), (-30, -142, 3.2))), dict(sh=(14, -22), bl=(32, -34), hp=(34, -56), k1=(28, -80), a1=(12, -96), t1=-2.3, k2=(46, -78), a2=(58, -94), t2=-.7, e1=(28, -10), h1=(34, 0), e2=(-6, -14), h2=(-24, -6), head=(-12, -28, .0), jaw=.6, horn=(2, -6), skirt=(-2, 8), kn=((-56, -124, 1.4), (6, -134, 1.8), (-28, -138, 1.6))), dict(sh=(6, -10), bl=(24, -13), hp=(42, -14), k1=(48, -40), a1=(34, -58), t1=-2.4, k2=(60, -36), a2=(70, -56), t2=-.9, e1=(4, -5), h1=(20, 0), e2=(-20, -10), h2=(-32, 0), head=(-16, -18, -.12), jaw=.9, eyes=.3, horn=(5, -9), skirt=(6, 6), kn=((-56, -86, 1.57), (4, -104, 1.57), (-29, -120, 1.57))), dict(bl=(24, -10), hp=(42, -11), k1=(50, -36), a1=(38, -52), horn=(2, 3), head=(-16, -15, -.10), jaw=.4, eyes=1.05, brow=1., look=(-1.4, 0), stuck=((-54, .05),), kn=((4, -56, 1.57), (-28, -78, 1.57))), dict(stuck=((-54, -.08), (64, .08)), kn=((-30, -52, 1.57),), look=(1.4, 0), k1=(52, -34), a1=(44, -52), t1=-2., k2=(64, -30), a2=(80, -42), t2=-.4), dict(stuck=((-54, .05), (64, -.05), (22, .04)), kn=(), look=(0, 0), jaw=.2, head=(-16, -14, 0.)), dict(head=(-15, -17, .12), jaw=1.1, eyes=0., brow=1., horn=(2, 4), k1=(54, -28), a1=(56, -46), t1=-1.6), dict(head=(-16, -14, .0), jaw=.6, horn=(1, 5), k1=(58, -18), a1=(74, -18), t1=-.2, k2=(66, -14), a2=(84, -10), t2=.0), dict(head=(-17, -13, -.08), jaw=.25, k1=(60, -10), a1=(78, -6), t1=-.5, k2=(64, -8), a2=(84, -4), t2=-.6, bells=((-46, -2),)), dict(bells=((-52, -2),)), dict(bells=((-57, -2),)))
def death(i):
    f = figure(**DT[min(i, len(DT) - 1)])
    if i in (5, 6): dust(f, CX + 14, GROUND - 1, 8, 38, .9 if i == 5 else .5, 4)
    if i in (9, 10): ja(f, CX - 44 - 4 * (i - 9), GROUND - 48 - 6 * (i - 9), 2, 1. if i == 9 else .55)
    f.gone = {11: .10, 12: .27, 13: .47, 14: .68, 15: .90, 16: 9}.get(i, 0); return f
CLIPS = dict(idle=(idle, 24), attack=(attack, 10), cast=(cast, 12), hurt=(hurt, 7), death=(death, 17)); STRIKES = dict(attack=[5]); VOICE, LIGHT, BITS = 'jackbox', LAUGH, LIME
