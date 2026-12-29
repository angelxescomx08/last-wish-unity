"""Sombra de Otro: a window with nobody behind it, somebody's breath on the glass, and in the breath, drawn with a finger, a face. The arms are his. Whose, is the question."""
import kit; CANVAS = (328, 172, 200, 150); kit.canvas(*CANVAS)
from kit import *
PAINT = ramp('18242a', '3c5450', '6c8c7c', 'a6bfa2', 'dfe8cc'); BARE = ramp('2a1a18', '5e4230', '92704c'); FOG = ramp('34506a', '6a94a0', 'a4cac4', 'd6ece0', 'fbfff4'); SHADE = ramp('110b1e', '261a3a', '44305c', '6a4c82', '9a78ac'); NIGHT = ramp('0a0a1c', '14163a', '22285c'); LACE = ramp('402c3c', '7c5866', 'b88c8c', 'e6c8b8'); CLAY = ramp('3a141a', '7c3426', 'b85c36', 'e09058'); LEAF = ramp('1e2418', '4a5428', '7e843c'); PETAL = ramp('6a1028', 'c02c44')
EYES = ramp('6a3010', 'e08a28', 'ffd878', 'fffbe0'); BREATH = ramp('1c5a6a', '4ab0a8', 'b0f0d8', 'ffffff')
PALETTE = PAINT + BARE + FOG + SHADE + NIGHT + LACE + CLAY + LEAF + PETAL
#  c, r: middle of the window and its turn; e1, h1: elbow and wrist of the arm in front (on the paper), g1: where its fingers point, s1: how big the hand is; e2, h2, g2, s2: the other; aw: how thick the arms are (they are only shadow)
#  fog: how far his breath reaches; sil: how near he is to the glass, sx: where; eyes, look, brow; mouth: (how it curves, how open, zigzag); run: how far the drops have run; night: 0..1; crack: 0..3; glass: 0 there is none; veil: how the curtain flies
BASE = dict(c=(3., -52.), r=0., e1=(-38., -71.), h1=(-39., -9.), g1=2.0, s1=1., e2=(41., -67.), h2=(44., -9.), g2=1.1, s2=1., aw=1., fog=1.06, sil=1., sx=0., eyes=.9, look=(-.7, 0.), brow=0., mouth=(.6, 0., 0.), run=(.3, .7), night=0., crack=0., glass=1., veil=.15, pot=None, shards=(), tap=0., front=1)
def figure(**kw):
    p = dict(BASE); p.update(kw); f = Fig(); cx, cy = CX + p['c'][0], GROUND + p['c'][1]; co, si = math.cos(p['r']), math.sin(p['r'])
    at = lambda q: (cx + q[0] * co - q[1] * si, min(GROUND + .5, cy + q[0] * si + q[1] * co)) + tuple(q[2:]); P = lambda *L: [at(q) for q in L]; F = lambda q: (CX + q[0], min(GROUND + .5, GROUND + q[1]))
    U, V = (X - cx) * co + (Y - cy) * si, -(X - cx) * si + (Y - cy) * co; vl = p['veil']
    # the curtain, that has gone out by the side where the wind goes
    m = f.form(P((14, -33), (25, -34), (31 + 3 * vl, -20), (33 + 8 * vl, -2 - 3 * vl), (39 + 13 * vl, 16 - 9 * vl), (43 + 17 * vl, 30 - 14 * vl, 1), (38 + 14 * vl, 28 - 11 * vl), (35.6 + 13 * vl, 35 - 12 * vl, 1), (31.6 + 11 * vl, 30 - 9 * vl), (28.6 + 9 * vl, 37 - 9 * vl, 1), (24 + 8 * vl, 30 - 7 * vl), (18, 32)), LACE, 6, .02)
    for a in (0, 5): f.stroke(P((22 + a, -31), (26 + a * .8 + 5 * vl, -8), (28 + a * 1.4 + 11 * vl, 22 - 8 * vl)), LACE[1], .7)
    ln = ((U * 1. + V * .5) % 5 < 1.1) & ((V - U * .4) % 6 < 1.1); f.rgb[m & ln & f.solid] = LACE[3]
    # frame, with the paint coming off it
    def wood(pts, v, gx=.1, gy=.1): m = f.slab(P(*pts), PAINT, v, gx, gy); z = m & (noise(U * .24 + 9, V * .16, 4) > .77); f.rgb[z] = BARE[1]; f.rgb[z & np.roll(~z, 1, 0) & m] = BARE[0]; return m
    f.slab(P((-19, 38), (-13, 38), (-14, 43), (-17, 43)), PAINT, .3); f.slab(P((13, 38), (19, 38), (17, 43), (14, 43)), PAINT, .24)
    wood([(-23, -36), (23, -36), (23, 35), (-23, 35)], .62, .24, .1)
    f.form(P((-28, -35, 1), (-26, -39), (-13, -41), (-8, -46), (0, -48.6), (8, -46), (13, -41), (26, -39), (28, -35, 1)), PAINT, 5, .10); f.stroke(P((-24, -38), (-12, -39.6), (-6, -43.6), (0, -45.4), (6, -43.6), (12, -39.6), (24, -38)), PAINT[1], .6)
    q = P((0, -40.4))[0]; f.orb(q[0], q[1], 3.2, 2.8, PAINT, .2); [f.stroke([q, (q[0] + 3 * math.cos(a), q[1] + 2.8 * math.sin(a))], PAINT[1], .4) for a in (-2.4, -1.57, -.7)]
    # what there is in the four panes
    def inside(u0, v0, u1, v1): return (U > u0) & (U < u1) & (V > v0) & (V < v1)
    panes = inside(-19, -32, -1.6, -1.6) | inside(1.6, -32, 19, -1.6) | inside(-19, 1.6, -1.6, 31) | inside(1.6, 1.6, 19, 31); panes &= f.solid
    if p['glass']:
        nt = p['night']; k = np.clip(np.floor((.66 - .012 * V + .10 * noise(U * .1, V * .1, 3)) * 3 + (BAYER - .5) * .8), 0, 2).astype(int); f.rgb[panes] = np.array(NIGHT, np.uint8)[k[panes]]; f.lit &= ~panes
        d = np.hypot(U / 21., (V + 4) / 36.) + .34 * (noise(U * .17 + 5, V * .17, 12) - .5) + .10 * (noise(U * .6, V * .6, 13) - .5); fog = panes & (d < p['fog']); s = p['sil']; W_ = U - p['sx']; Z = (V + 14 * s) / s
        sh = (np.hypot(W_ / (12.6 * s), Z / 12.4) < 1) | ((np.abs(W_) < 17.6 * s) & (np.abs(Z + 9.6 - .010 * (W_ / s) ** 2) < 1.7)) | ((np.abs(W_ + .6) < 9.4 * s) & (Z > -24) & (Z < -8)) | (np.hypot(W_ / (6 * s), (Z - 13) / 8) < 1) | (np.hypot(W_ / (18.4 * s), (Z - 37) / 22) < 1)
        v = np.clip(.98 - .50 * (d / max(.2, p['fog'])) ** 2 + .10 * (noise(U * .3, V * .12, 6) - .5) - .16 * nt, 0, .99); f.rgb[fog] = np.array(FOG, np.uint8)[np.clip(np.floor(v * 5 + (BAYER - .5) * .9), 0, 4).astype(int)[fog]]
        g = sh & panes & (fog if nt < .5 else panes); v2 = .56 - .010 * (V + 14) + .14 * (noise(U * .2, V * .2, 7) - .5) - .16 * ((Z > -9) & (Z < -6)); f.rgb[g] = np.array(SHADE, np.uint8)[np.clip(np.floor(v2 * 5 + (BAYER - .5) * .4), 1, 3).astype(int)[g]]; rim = g & ~(np.roll(sh, 1, 1) & np.roll(sh, 1, 0)); f.rgb[rim] = SHADE[4]
        if nt > .1:                                                # night comes in from the corners, with its moon
            n_ = panes & (np.hypot(U / 24., (V + 14) / 38.) > 1.25 - 1.1 * nt + .2 * (noise(U * .2, V * .2, 15) - .5)) & ~(sh & (V < 0)); f.rgb[n_] = np.array(NIGHT, np.uint8)[k[n_]]
            for a, b, z in ((-15, -26, 1), (-11, 8, 0), (13, 22, 1), (15, -8, 0), (-14, 25, 0), (7, 9, 0), (-6, 18, 1)):
                x, y = P((a, b))[0]; f.glow(np.where(n_ & (np.abs(X - .5 - round(x)) + np.abs(Y - .5 - round(y)) < (1.4 if z else .6)), .5 + .45 * nt - .3 * (np.hypot(X - .5 - round(x), Y - .5 - round(y)) > .5), 0), BREATH)
            f.glow(np.where(n_ & (np.hypot(U - 12.5, V + 24) < 5) & (np.hypot(U - 15, V + 25.6) > 4.2), .9, 0), BREATH)
        wipe = lambda m, c=NIGHT[0]: f.flat(m & panes, c)
        # the face: a finger did it, and it has started to run
        ey, (lx, ly), b = p['eyes'], p['look'], p['brow']
        for n, e in enumerate((-7.2, 7.)):
            q = np.hypot((U - e) / 4.8, (V + 15.4) / (4.7 * max(.16, min(1.15, ey)))); wipe((q < 1) & (V + 15.4 > -5.2 + (-1 if n else 1) * b * .8 * (U - e) - 1 * b * 1. if b else True)); L = 5 + 17 * p['run'][n]; dx = e + (-2.4 if n else 2); wipe((np.abs(U - dx - .5 * np.sin(V * .5 + n)) < .62) & (V > -12) & (V < -11 + L)); wipe(np.hypot(U - dx - .5 * math.sin((-11 + L) * .5 + n), V + 11 - L) < 1.25)
            if ey > .3: z = q + np.hypot(U - e - lx * 1.8, V + 15.4 - ly * 1.6) * 0; f.glow(np.where(panes & (q < .92), np.clip(1.15 - np.hypot(U - e - lx * 1.8, V + 15.4 - ly * 1.6) / 2.9, 0, 1), 0), EYES); f.flat(panes & (np.hypot(U - e - lx * 2.2, V + 15.4 - ly * 2) < .9), NIGHT[0])
            if b: x0 = -1 if n else 1; f.stroke(P((e - 6, -22 - x0 * b * 1.6), (e, -22.4), (e + 6, -22 + x0 * b * 1.6)), NIGHT[0], .9, panes)
        mc, mo, mz = p['mouth']; my = lambda u: -5.4 + mc * (1.4 - 4.4 * (u / 11.) ** 2)
        if mo > .05: wipe(np.hypot(U / (6.5 + 3 * mo), (V + 5.4 - 1.2 * mo) / (1.2 + 4.6 * mo)) < 1)
        else: f.stroke(P(*[(u, my(u) + (1.6 if (j % 2) else -1.6) * mz) for j, u in enumerate((-11, -7.6, -4, 0, 4, 7.6, 11))]), NIGHT[0], 1., panes, n=70)
        for a, b_ in (((-17, -20), (-12, -29)), ((4, -22), (9.6, -31)), ((-17, 14), (-9, 3)), ((5, 24), (15, 8))): f.rgb[tube(P(a, b_), (.55, .55), 20)[0] & panes & (NIGHT[0][0] != f.rgb[..., 0]) & CHECK] = FOG[4]
        if p['crack'] > 0:
            for n, L in enumerate((((-19, -9), (-13, -12), (-9, -7), (-2, -10)), ((-13, -12), (-15, -22), (-10, -32)), ((19, 8), (12, 12), (9, 20), (3, 22)), ((12, 12), (7, 6), (2, 7)), ((19, -26), (11, -22), (2, -27)), ((11, -22), (8, -10), (10, -2)), ((-19, 20), (-10, 16), (-8, 31)), ((-10, 16), (-12, 6), (-2, 3)))):
                if n < p['crack'] * 2.7: f.stroke(P(*L), FOG[4], .5, panes); f.stroke([(x + .9, y + .9) for x, y in P(*L)], NIGHT[0], .4, panes)
    else: f.solid &= ~panes; f.lit &= ~panes
    for q0, q1, col in (((-19, -32), (-19, -1.6), 0), ((1.6, -32), (1.6, -1.6), 0), ((-19, 1.6), (-19, 31), 0), ((1.6, 1.6), (1.6, 31), 0), ((-19, -32), (-1.6, -32), 0), ((1.6, -32), (19, -32), 0), ((-19, 1.6), (-1.6, 1.6), 0), ((1.6, 1.6), (19, 1.6), 0), ((-19, -1), (19, -1), 4), ((-1, -31), (-1, 30), 4), ((-19, 31.6), (19, 31.6), 4)): f.stroke(P(q0, q1), PAINT[col], .55)
    if p['crack'] or not p['glass']: 
        for L in (((-19, -32), (-13, -32), (-19, -24)), ((19, 31), (11, 31), (19, 21)), ((1.6, -1.6), (7, -1.6), (1.6, -8)), ((-1.6, 1.6), (-1.6, 9), (-7, 1.6))) if not p['glass'] else (): f.slab(P(*L), FOG, .7)
    q = P((0, 0))[0]; f.orb(q[0], q[1], 1.7, 1.7, BARE, .4)
    wood([(-28, 33), (28, 33), (28, 39), (-28, 39)], .74, .2, .3); f.stroke(P((-27, 34), (27, 34)), PAINT[4], .5)
    # a geranium that nobody has watered
    def pot(x, y, a):
        A = lambda *L: [(CX + x + u * math.cos(a) - v * math.sin(a), min(GROUND + .5, GROUND + y + u * math.sin(a) + v * math.cos(a))) for u, v in L]
        for L in (((0, -7), (-1, -12), (-5, -15)), ((0, -7), (2, -13), (1, -18)), ((1, -7), (5, -11), (9, -10))): f.stroke(A(*L), LEAF[1], .8, np.ones((H, W), bool))
        for u, v, z in ((-5.6, -14, 2.2), (1.6, -13, 2.), (8.6, -8.4, 2.4), (-2.6, -9.6, 2.)): q = A((u, v))[0]; f.orb(q[0], q[1], z, z * .8, LEAF, .1)
        q = A((1, -19))[0]; f.orb(q[0], q[1], 2.6, 2.2, PETAL + PETAL[1:], .1); f.slab(A((-4.6, -7.6), (5, -7.6), (4.2, .4), (-3.6, .4)), CLAY, .6, .4); f.slab(A((-5.6, -8), (6, -8), (5.6, -5), (-5.2, -5)), CLAY, .78, .4)
    if p['pot'] is None: q = at((19, 33)); pot(q[0] - CX, q[1] - GROUND, p['r'])
    elif len(p['pot']) == 3: pot(*p['pot'])
    # the arms: they come out of the glass without breaking it, and they are as long as the hour wants
    def arm(root, e, h, g, z, lo, side):
        aw = p['aw']
        if aw < .06: return
        a = P(root)[0]; E, B = F(e), F(h); q = np.hypot(U - root[0], (V - root[1]) * .8); 
        if p['glass']: r_ = panes & (np.abs(q - 7.) < .55); f.rgb[r_] = FOG[2]; r_ = panes & (q < 6.4); f.rgb[r_] = SHADE[1]
        m1 = ((a[0] * .45 + E[0] * .55) + side * 3, (a[1] * .55 + E[1] * .45) + 5); m2 = (E[0] * .52 + B[0] * .48 + side * 2.4, E[1] * .52 + B[1] * .48)
        def hand():
            L = lambda *M: [(B[0] + (u * math.cos(g) - v * math.sin(g)) * z, min(GROUND + .5, B[1] + (u * math.sin(g) + v * math.cos(g)) * z)) for u, v in M]
            for k in range(4): v = -4.4 + 2.9 * k; ln_ = (13, 16, 15.4, 12)[k]; tp = p['tap'] * max(0, math.sin(p['tap'] * 3 + k)); f.limb(L((3.4, v * .7), (ln_ * .55, v * 1.35 - side * tp * 3), (ln_, v * 1.7 + (1.4 if k > 1 else -.6))), (1.9 * z * aw, 1.7 * z * aw, .8), SHADE, lo + .10 + .02 * k, n=22, line=SHADE[0])
            f.limb(L((1, 3.4 * side), (5, 8 * side), (9, 10 * side)), (2 * z * aw, 1.7 * z * aw, .8), SHADE, lo, n=16, line=SHADE[0]); f.form(L((-2.6, -3), (3, -5), (6, -3), (6, 3), (3, 5), (-2.6, 3)), SHADE, 3, lo + .12)
        m = f.limb([a, m1, E, m2, B], (2.4 * aw, 3.6 * aw, 5. * aw, 4.4 * aw, 3. * aw, 4. * aw, 4.8 * aw, 4. * aw, 2.6 * aw), SHADE, lo - .13, lambda t_, d_: .12 * (noise(t_ * 26, d_ * 3, 9) - .5), n=70)[0]
        f.stroke([(a[0] * .5 + m1[0] * .5, a[1] * .5 + m1[1] * .5 - 1), (m1[0] - 1, m1[1] - 1.6), (E[0] - 1, E[1] - 1)], SHADE[3], .5); f.stroke([(E[0] - side * 2, E[1] + 2), (E[0] + side * .6, E[1] + 1.4), (E[0] + side * 2, E[1] + 3)], SHADE[0], .7); f.stroke([(E[0] + side * .6, E[1] + 4), (m2[0] + side, m2[1])], SHADE[0], .5)
        t_ = math.atan2(B[1] - m2[1], B[0] - m2[0]); hand(); c_ = (m2[0] * .22 + B[0] * .78, m2[1] * .22 + B[1] * .78); L = lambda *M: [(c_[0] + (u * math.cos(t_) - v * math.sin(t_)) * aw, min(GROUND + .5, c_[1] + (u * math.sin(t_) + v * math.cos(t_)) * aw)) + tuple(z_) for u, v, *z_ in M]          # the cuff of the coat he had on
        f.form(L((-8, -3.6), (-2, -4.6), (3.4, -6.4, 1), (4.4, -2.4), (3, 0), (4.4, 2.6), (3.4, 6.4, 1), (-2, 4.6), (-8, 3.6)), SHADE, 4, lo - .06); f.stroke(L((1, -5), (1.6, 0), (1, 5)), SHADE[4], .45)
    arm((10, 15), p['e2'], p['h2'], p['g2'], p['s2'], -.08, 1); arm((-10, 15), p['e1'], p['h1'], p['g1'], p['s1'], .02, -1)
    if p['night'] > .3:                                             # and the dark gets out of the panes and goes up the wood
        k = p['night']; z = f.solid & ~panes & ~f.lit & (noise(U * .13 + 3, V * .13, 25) < k * .98 - .28) & (np.abs(U) < 30) & (np.abs(V) < 50); lum = f.rgb.sum(-1) / 765.; f.rgb[z] = np.array(SHADE, np.uint8)[np.clip(np.floor(lum * 3.6 + (BAYER - .5) * .6), 0, 3).astype(int)[z]]
    for x, y, z, a in p['shards']: L = [(CX + x + z * math.cos(a + t_) * s_, min(GROUND + .5, GROUND + y + z * math.sin(a + t_) * s_)) for t_, s_ in ((0, 1.5), (2.2, 1.), (3.9, .8))]; f.slab(L, FOG, .72 if (x + z) % 2 < 1 else .5)
    f.panes = panes; f.p = p; return f
def idle(i):
    t, b, l, l2, l3 = sway(i); d = (i % 24) / 24.; smile = max(0., math.sin(tau * (t - .55))) ** 1.5              # he breathes, and with every breath there is a little more of him
    return figure(c=(3 + .9 * l2, -52 - 1.3 * b), r=.016 * l3, e1=(-38 - .6 * l2, -71 - 1.8 * b), h1=(-39, -9), e2=(41 + .8 * l2, -67 - 1.8 * b), h2=(44, -9), g1=2 + .04 * l2, g2=1.1 - .04 * l2, fog=1.06 + .17 * l, sil=.97 + .05 * l, sx=1.2 * l3, eyes={7: .45, 8: .05, 9: .5}.get(i, .9), look=(-.7 + .5 * smile, .25 * l3), mouth=(.6 + 1.0 * smile, 0., 0.), run=(.15 + .85 * d, (.55 + .9 * d) % 1.), veil=.15 + .12 * l3, tap=1.2 * smile)
def ST(*L): return steps(dict(BASE, fog=1.06, sil=.97, run=(.15, .55), look=(-.7, 0.)), *L)
AT = ST(None, dict(c=(7, -51), r=.04, e1=(-32, -76), h1=(-36, -20), g1=1.9, fog=1.15, brow=.6, eyes=.75, mouth=(-.4, 0, 0), veil=.0), dict(c=(13, -49), r=.10, e1=(-27, -86), h1=(-34, -50), g1=1.7, s1=1.1, e2=(47, -60), fog=1.3, brow=1.2, eyes=.6, mouth=(-.9, 0, .3), sil=1.03, veil=-.2, run=(.3, .7)), dict(c=(18, -47), r=.17, e1=(-24, -92), h1=(-17, -119), g1=-1.9, s1=1.25, e2=(51, -54), h2=(47, -9), brow=1.7, eyes=.55, fog=1.4, sil=1.06, mouth=(-.6, 0, 1.), veil=-.35),
    dict(c=(3, -54), r=-.10, e1=(-44, -98), h1=(-92, -84), g1=2.75, s1=1.55, e2=(42, -62), eyes=1.1, mouth=(.4, .55, 0), veil=.7, sil=1.1), dict(c=(-10, -50), r=-.21, e1=(-54, -74), h1=(-117, -9), g1=2.95, s1=1.9, e2=(34, -56), h2=(46, -8), eyes=1.15, mouth=(.6, 1., 0), veil=1.1, sil=1.12, brow=1.5), dict(c=(-9, -50), r=-.18, e1=(-55, -66), h1=(-117, -7), g1=3.05, s1=1.8, mouth=(.6, .5, 0), veil=.8), dict(c=(-3, -51), r=-.08, e1=(-46, -70), h1=(-82, -9), g1=2.6, s1=1.35, e2=(38, -62), h2=(44, -9), brow=.6, eyes=.95, mouth=(1.3, 0, 0), fog=1.2, veil=.1, sil=1.02),
    dict(c=(1, -52), r=-.02, e1=(-40, -71), h1=(-54, -12), g1=2.3, s1=1.1, e2=(41, -66), brow=.2, mouth=(1., 0, 0), veil=.0, fog=1.1), dict(c=(3, -52), r=.01, e1=(-38, -71), h1=(-41, -9), g1=2.05, s1=1., e2=(41, -67), brow=0., eyes=.9, mouth=(.7, 0, 0), veil=.12))
def attack(i):
    f = idle(0) if i == 0 else figure(**AT[i])
    air = lambda: ~grow(f.solid)
    if i == 4: sweep(f, CX - 46, GROUND - 50, 84, 5.2, 3.6, 13, .85, SHADOWS); 
    if i == 5:
        f.glow(blast(CX - 134, GROUND - 8, 24, .95, 4, .6) * air() * (Y < GROUND), BREATH); dust(f, CX - 130, GROUND - 1, 8, 26, 1., 3)
        for n in range(3): f.glow(np.where((np.abs(np.hypot((X - CX + 128) / (30 + 9 * n), (Y - GROUND + 2) / (7 + 3 * n)) - 1) < .045) & (Y < GROUND + 2), .8 - .2 * n, 0) * air(), BREATH)
    if i == 6: dust(f, CX - 130, GROUND - 3, 8, 32, .8, 3); f.glow(np.where((np.abs(np.hypot((X - CX + 126) / 46, (Y - GROUND + 2) / 13) - 1) < .04) & (Y < GROUND + 1), .45, 0) * air(), BREATH)
    return f
SHADOWS = ramp('261a3a', '44305c', '6a4c82', '9a78ac', 'd8b8dc')
HUG = dict(c=(3., -44.), e1=(-39., -46.), h1=(-9., -23.), g1=.25, e2=(42., -48.), h2=(16., -27.), g2=2.9, mouth=(-.3, 0., 0.))
CT = ST(None, dict(c=(3, -53), e1=(-40, -68), h1=(-41, -16), e2=(43, -65), h2=(46, -16), eyes=.7, fog=1.2, mouth=(0, 0, 0), night=.0), dict(c=(3, -50), e1=(-43, -58), h1=(-39, -30), g1=1.2, e2=(46, -58), h2=(44, -31), g2=1.9, night=.25, brow=.5, eyes=.6), dict(HUG, c=(3, -44), e1=(-42, -50), h1=(-24, -27), g1=.6, e2=(45, -52), h2=(30, -30), g2=2.5, night=.5, brow=.9, eyes=.5, veil=0), dict(HUG, night=.8, brow=1., eyes=.6), dict(night=1., eyes=.95, brow=.4, c=(3, -44.6)), dict(eyes=1., look=(0, 0), c=(3, -45), mouth=(1.2, 0, 0), brow=0), dict(c=(3, -44.6), look=(.6, 0)), dict(night=.9, look=(-.7, 0), eyes=.9, c=(3, -44)),
    dict(c=(3, -49), e1=(-43, -56), h1=(-32, -30), g1=.9, e2=(46, -56), h2=(38, -31), g2=2.2, night=.5, veil=.3, mouth=(.8, 0, 0)), dict(c=(3, -52.6), e1=(-39, -69), h1=(-40, -13), g1=1.9, e2=(42, -66), h2=(45, -13), g2=1.2, night=.12, veil=.2, mouth=(.7, 0, 0)), None)
def cast(i):
    if i in (0, 11): return idle(0)
    f = figure(**CT[i])
    if 4 <= i <= 8:                                                # a night of his own, with its halo, comes down behind him
        far = ~grow(grow(f.solid)) & (Y < GROUND - 1); x, y = CX + 3, GROUND - 46; k = (.6, .9, 1., .9, .55)[i - 4]; z = (.4, .8, 1., 1.05, 1.1)[i - 4]; m = (np.hypot(X - x, Y - y) < 63) & (np.hypot(X - x - 13 * z, Y - y + 3 * z) > 61); f.glow(np.where(m, np.where(np.hypot(X - x, Y - y) > 61, .5, .36 - .16 * (noise(X * .17, Y * .17, 8) > .60)) * k, 0) * far, BREATH)
        for n in range(10):
            a = -math.pi * (n + .3) / 13; q = 49 + 9 * ((n * 5) % 3) / 2; sx, sy = round(x + q * 1.1 * math.cos(a)), round(y + 6 + q * math.sin(a)); w = 2 if (n + i) % 3 == 0 else 1; f.glow(np.where((np.abs(X - .5 - sx) + np.abs(Y - .5 - sy) < w + .3) & ((np.abs(X - .5 - sx) < .5) | (np.abs(Y - .5 - sy) < .5)), (.95 - .25 * (np.abs(X - .5 - sx) + np.abs(Y - .5 - sy) > .5)) * k, 0) * far, BREATH)
    return f
HT = ST(dict(c=(11, -56), r=.20, e1=(-30, -84), h1=(-42, -50), g1=2.8, s1=1.1, e2=(52, -66), h2=(54, -9), eyes=.18, brow=-1.4, mouth=(-.6, .5, 0), crack=1.4, fog=.8, veil=-.4, run=(.5, .8), shards=((-26, -66, 2.4, .4), (-32, -50, 1.8, 1.8))), dict(c=(18, -58), r=.30, e1=(-24, -90), h1=(-44, -66), g1=3.1, e2=(58, -64), h2=(58, -9), eyes=.12, mouth=(-.9, .7, 0), crack=2., veil=-.6, fog=.7, shards=((-36, -72, 2.4, 1.4), (-46, -46, 1.8, 2.8))), dict(c=(15, -51), r=.12, e1=(-30, -76), h1=(-37, -22), g1=2.1, s1=1., e2=(52, -62), h2=(52, -9), eyes=.5, brow=-.8, mouth=(-.8, 0, .6), crack=1.6, veil=.5, fog=.85, shards=((-44, -40, 2.4, 2.4), (-56, -18, 1.8, 3.8))),
    dict(c=(9, -50), r=-.04, e1=(-36, -70), h1=(-39, -9), g1=2., e2=(46, -64), h2=(47, -9), brow=1.2, eyes=.7, mouth=(-.7, 0, .3), crack=1., veil=.4, fog=.95, shards=((-49, -2, 2.4, 3.), (-60, -1, 1.8, 4.2))), dict(c=(5, -51.6), r=.01, e1=(-38, -71), brow=.6, crack=.4, mouth=(-.2, 0, 0), veil=.1, fog=1., e2=(42, -67), h2=(44, -9), shards=()), dict(c=(3, -52), r=0, brow=.1, crack=0, eyes=.85, mouth=(.4, 0, 0)), None)
def hurt(i): return idle(0) if i == 6 else figure(**HT[i])
SH_ = ((-14, 0), (-6, 1), (6, 2), (14, 3), (-10, 4), (9, 5), (0, 6), (17, 7))
DT = ST(dict(HT[0]), dict(HT[1]), dict(c=(10, -53), r=.05, e1=(-34, -74), h1=(-39, -9), g1=2., s1=1., e2=(48, -66), h2=(50, -9), eyes=1.15, brow=-1.4, mouth=(-.8, .35, 0), crack=2.2, fog=.85, veil=.3, look=(0, 0), shards=()), dict(aw=.78, sil=.86, fog=.72, eyes=1., mouth=(-1., .15, 0), run=(.6, .9), c=(8, -51), r=-.03), dict(aw=.55, sil=.68, fog=.56, eyes=.75, mouth=(-1., 0, 0), run=(.8, 1.), e1=(-33, -66), e2=(46, -60), c=(7, -48)), dict(aw=.32, sil=.50, fog=.42, eyes=.5, c=(6, -45), r=.03, e1=(-32, -58), h1=(-36, -7), e2=(44, -54), h2=(46, -7), run=(.9, 1.05), brow=0), dict(aw=0, sil=.32, fog=.26, eyes=.28, mouth=(-.6, 0, 0), c=(5, -41), r=-.05, veil=.6),
    dict(sil=.001, fog=.10, eyes=0., run=(1.1, 1.2), crack=3., c=(4, -39), r=.04, veil=.4, pot=(26, -14, .5)), dict(glass=0, c=(4, -39), r=-.02, veil=.2, pot=(36, -2, 1.5)), dict(r=.05, c=(5, -39), veil=.05, pot=(38, -4, 1.62)), dict(r=.03, veil=.0), dict(), dict())
def death(i):                                                      # he goes away from the glass, and there is not even breath left; what falls is only a window
    f = figure(**DT[min(i, len(DT) - 1)])
    if i >= 8:
        for n, (u, j) in enumerate(SH_): k = min(1, (i - 7) * .42); x, y = CX + 4 + u * (1 + .7 * k) - 6 * k, GROUND - (62 - 7 * j) * (1 - k * k) - 1; z = 3.2 - .16 * n; a = n * 1.3 + i * .8 * (k < 1); f.slab([(x + z * math.cos(a + t_) * s_, min(GROUND + .5, y + z * (.45 if k >= 1 else 1) * math.sin(a + t_) * s_)) for t_, s_ in ((0, 1.5), (2.2, 1.), (3.9, .9))], FOG, (.5, .7, .9)[n % 3])
    if i in (6, 7): dust(f, CX - 26, GROUND - 1, 4, 10, .7 - .2 * (i - 6), 3); dust(f, CX + 34, GROUND - 1, 4, 10, .7 - .2 * (i - 6), 5)
    if 4 <= i <= 7: k = i - 4; f.smoke([(CX - 6 + 7 * math.sin(n * 2.3 + i), GROUND - 74 - 7 * n - 6 * k, max(0, 5.4 - .6 * n - .7 * k), 1.) for n in range(4)], [FOG[0], FOG[1], FOG[2], FOG[3]], over=False, seed=5)          # the last breath
    f.gone = {11: .10, 12: .27, 13: .47, 14: .68, 15: .90, 16: 9}.get(i, 0); return f
CLIPS = dict(idle=(idle, 24), attack=(attack, 10), cast=(cast, 12), hurt=(hurt, 7), death=(death, 17)); STRIKES = dict(attack=[5]); VOICE, LIGHT, BITS = 'shade', BREATH, FOG
