"""Alquimista de Alquitrán: what he does not throw at people he puts in his hair."""
import kit; CANVAS = (296, 188, 170, 166); kit.canvas(*CANVAS)
from kit import *
COAT = ramp('1a2214', '465a18', '8a9c1e', 'c6d034', 'f0f08c'); TAR = ramp('06040d', '130d25', '231942', '3d2f74', '7466c0'); WET = hx('e0dcff'); SKIN = ramp('2c1c3e', '66507e', 'a68cae', 'd8c4d2', 'f8ecec'); PANTS = ramp('1a0c2c', '3c1f58', '69408a', '9a70b6'); SOLE = ramp('3c3448', '9a8c8c', 'e4d8c0', 'fffaea'); GLASS = ramp('2c3e58', '6c96ac', 'b4dce0', 'f4ffff'); CANE = ramp('2a1420', '6e3424', 'b86a34', 'e8ac64'); POP = ramp('3a1060', 'a42a9c', 'f25cae', 'ffb4cc', 'fff4f4')
PALETTE = COAT + TAR + SKIN + PANTS + SOLE + GLASS + CANE + [WET]
#  cane: the hand on it, where the lump of tar points, how far from the foot of the cane the hand is; lump: how big it is; ne: near elbow; back: that arm behind the head; fe, fw: far elbow and wrist; fr: how the flask is turned; full: what is left in it; flask: 0 empty hand
#  head; q: the quiff (how far it falls forward, how high it stands, how it sways); lid; jaw; sniff: the nose; pool: the tar on the floor; gl: his glasses (x, y, turn); hem: the coat; strings: what will not let go of his shoes
BASE = dict(x=0., y=0., lean=4., sq=1., wide=1., cane=(33., -37., -1.40, 34.), lump=1., ne=(24., -50.), back=0, fe=(-17., -45.), fw=(-28., -43.), fr=.10, full=.72, flask=1, head=(-3., 0., 0.), q=(0., 0., 0.), lid=.5, jaw=0., brow=0., sniff=0., pool=1., gl=(0., 0., 0.), hem=0., f1=(9., 0.), f2=(-8., 0.), strings=0., splat=(), vapour=0., t=0., melt=0.)
def figure(**kw):
    p = dict(BASE); p.update(kw); f = Fig(); at = bend(p['x'], p['y'], p['lean'], p['sq'], p['wide'], 96.); P = lambda *L: [at(q) for q in L]; hm, t = p['hem'], p['t']; D = lambda *L: [at((q[0] + hm * max(0, 1 + q[1] / 44),) + tuple(q[1:])) for q in L]; fl = lambda x, y: (CX + x, min(GROUND + .6, GROUND + y))
    for x_, w_, h_ in p['splat']: f.form([fl(x_ + w_ * u, -h_ * v) for u, v in ((-1.1, -.2), (-1.2, .2), (-.8, .5), (-.9, 1.1), (-.55, .6), (-.3, 1.5), (-.1, .7), (.3, 1.7), (.4, .7), (.8, 1.1), (.8, .4), (1.2, .2), (1.1, -.2))], TAR, 3, -.12); f.stroke([fl(x_ - w_ * .7, -h_ * .4), fl(x_ - w_ * .2, -h_ * .55)], WET, .6)
    # the back of the coat, that has a life of its own
    f.form(D((10, -66), (20, -54), (20, -40), (27, -24), (35, -9, 1), (24, -13), (17, -6, 1), (8, -13), (-2, -7, 1), (-8, -15), (-9, -38), (-7, -56)), COAT, 8, -.22); [f.stroke(D(*L), COAT[0], .8) for L in (((16, -40), (21, -26), (24, -14)), ((8, -38), (9, -26), (8, -14)))]
    def leg(hip, kn, ft, lo):
        a, b, c = at(hip), at(kn), at((ft[0] + 1, ft[1] - 8)); f.limb([a, ((a[0] + b[0]) / 2, (a[1] + b[1]) / 2), b, ((b[0] + c[0]) / 2 + .6, (b[1] + c[1]) / 2), c], (6.4, 5.8, 4.4, 4.6, 3.8), PANTS, lo, n=40); f.stroke([(b[0] - 3.4, b[1] - 1), (b[0] + 1, b[1] + .6)], PANTS[0], .7); f.stroke([(b[0] - 3, b[1] + 2.4), (b[0] + 2, b[1] + 2.8)], PANTS[0], .6)
        g = lambda *L: [at((ft[0] + u, ft[1] + v) + tuple(z)) for u, v, *z in L]; f.form(g((-4, -9), (4.6, -9.4), (6.6, -5), (6.8, -2.6), (-12, -2.6), (-12.4, -5), (-8, -7)), TAR, 3, lo - .06); f.stroke(g((-10, -5.4), (-5, -7)), WET, .6); f.slab(g((-12.6, -3.6), (7.2, -3.6), (7.2, .4), (-12.6, .4)), SOLE, .74 + lo, .2); f.stroke(g((-12, -1.6), (7, -1.6)), SOLE[1], .5); f.form(g((-4.6, -10.6), (4.8, -11), (4.6, -8.4), (-4.4, -8)), SOLE, 1, lo + .1)      # white socks
    leg((-3, -40), (-8 + p['f2'][0] * .2, -23), p['f2'], -.16)
    # far arm with the flask
    fe, fw = p['fe'], p['fw']; s2, e2, w2 = at((-5, -64)), at(fe), at(fw); f.limb([s2, ((s2[0] + e2[0]) / 2 - 1.4, (s2[1] + e2[1]) / 2 + .6), e2, (e2[0] * .5 + w2[0] * .5, e2[1] * .5 + w2[1] * .5 + .6), (e2[0] * .24 + w2[0] * .76, e2[1] * .24 + w2[1] * .76)], (6., 5.2, 4.6, 4.8, 5.4), COAT, -.10, n=40); f.limb([(e2[0] * .24 + w2[0] * .76, e2[1] * .24 + w2[1] * .76), w2], (3., 2.8), SKIN, -.06, n=12)
    def bottle():
        r = p['fr']; c, s = math.cos(r), math.sin(r); V = lambda *L: [(w2[0] - 1 + u * c - v * s, w2[1] - 2 + u * s + v * c) + tuple(z) for u, v, *z in L]
        f.form(V((-3, -14), (-3, -21), (-4.4, -22.6), (4.4, -22.6), (3, -21), (3, -14), (8, -9), (9, -4), (6, 1.4), (0, 3.2), (-6, 1.4), (-9, -4), (-8, -9)), GLASS, 3, .06); C = V((0, -5))[0]; m = np.hypot((X - C[0]) / 7.2, (Y - C[1]) / 6.8) < 1; top = C[1] + 6 - 11.4 * p['full'] + .9 * np.sin((X - C[0]) * .7 + tau * 2 * t); g = m & (Y > top)
        if p['full'] > .05: f.flat(g, TAR[1]); f.glow(np.where(g, .86 - .085 * (Y - top) + .3 * (noise(X * .5, Y * .5 - t * 12, 6) - .5), 0), POP); [f.flat(np.hypot(X - C[0] - 3.6 * math.sin(j * 2.3 + 1), Y - C[1] - 4 + ((t * 2 + j * .31) % 1) * 8 * p['full']) < 1., POP[4]) for j in range(4)]
        f.stroke(V((-5.6, -7.6), (-6.4, -4), (-4.6, -.6)), GLASS[3], .7); f.stroke(V((-1.4, -20), (-1.4, -14.6)), GLASS[3], .6); f.form(V((-4.6, -22), (4.6, -22), (4.4, -24.6), (-4.4, -24.6)), GLASS, 1, .1)
    def grip():
        r = p['fr']; c, s = math.cos(r), math.sin(r); V = lambda *L: [(w2[0] - 1 + u * c - v * s, w2[1] - 2 + u * s + v * c) + tuple(z) for u, v, *z in L]
        if p['flask']: bottle(); f.form(V((7, 5), (9, 0), (7, -1.6), (3, 2), (-3, 2.4), (-7.6, -.6), (-9.4, .8), (-6, 5), (0, 7)), SKIN, 2, .02); [f.stroke(V((u, 2.4), (u + .3, 5.4)), SKIN[1], .5) for u in (-4, -.6, 2.8)]
        else: [f.limb([w2, (w2[0] + 5 * math.cos(g), w2[1] + 5 * math.sin(g)), (w2[0] + 9 * math.cos(g + .2), w2[1] + 9 * math.sin(g + .2))], (2., 1.5, .7), SKIN, .04, n=16, line=SKIN[0]) for g in (-2.6, -2., -1.4, -.7)]; f.orb(w2[0], w2[1], 3.8, 3.6, SKIN, .02)
    leg((5, -40), (10 + p['f1'][0] * .1, -22), p['f1'], .04)
    # shirt the colour of his trade, and the coat open over it
    b = f.form(P((-7, -68), (-11, -56), (-9, -42), (-4, -36), (8, -36), (10, -50), (8, -68)), TAR, 8, .10); f.stroke(P((-6, -62), (-8, -52), (-6, -42)), TAR[4], .7, b); f.form(P((-3.6, -66), (-6.6, -56), (-5, -45, 1), (-1.6, -54), (-1, -66)), PANTS, 2, .24); q = at((-3.8, -58)); f.flat(np.hypot(X - q[0], Y - q[1]) < 1.5, COAT[3])
    f.form(P((-11, -41), (0, -38.6), (12, -41), (12, -36), (0, -34), (-11, -36.6)), CANE, 2, .02); q = at((-4, -37.4)); f.slab([(q[0] - 3, q[1] - 2.4), (q[0] + 3, q[1] - 2.4), (q[0] + 3, q[1] + 2.4), (q[0] - 3, q[1] + 2.4)], GLASS, .8, .3)
    f.form(D((-5, -69), (-10, -60), (-12, -46), (-12, -34), (-17, -20), (-22, -9, 1), (-13, -13), (-8, -11, 1), (-7, -28), (-6.4, -46), (-3.4, -62)), COAT, 4, -.02)
    c_ = f.form(D((4, -71), (13, -68), (18, -57), (17, -44), (22, -28), (27, -11, 1), (18, -14.6), (11, -9, 1), (5, -14), (3.6, -30), (3, -46), (1, -60)), COAT, 7, .07, .08)
    for L in (((9, -42), (12, -28), (14, -16)), ((15, -46), (19, -30), (21, -17)), ((14, -58), (10, -51), (12, -46))): f.stroke(D(*L), COAT[1], .8, c_); f.stroke([(x + 1.4, y) for x, y in D(*L)], COAT[4], .5, c_)
    f.stroke(D((1.8, -60), (3.8, -46), (4.4, -30), (5.8, -15)), COAT[4], .7, c_); f.form(D((6, -36), (14, -36.6), (15.4, -28), (7.4, -27.4)), COAT, 2, .14)
    for u in (8.4, 11.6): q = D((u, -37))[0]; f.form([(q[0] - 1.3, q[1] + 1), (q[0] - 1.3, q[1] - 5), (q[0] + 1.3, q[1] - 5), (q[0] + 1.3, q[1] + 1)], GLASS, 1, .1); f.flat((np.abs(X - q[0]) < .9) & (np.abs(Y - q[1] + 1.4) < 1.6), POP[2 if u < 10 else 3])
    for u, v, r in ((19, -23, 2.8), (17, -41, 1.7), (12, -62, 1.7)): q = D((u, v))[0]; m = (np.hypot(X - q[0], (Y - q[1]) / 1.2) < r) & c_; f.flat(m, TAR[1]); f.flat(m & (np.hypot(X - q[0] + .8, Y - q[1] + 1) < .8), TAR[4]); f.stroke([q, (q[0] + .3, q[1] + r * 2.4)], TAR[1], .7, c_)
    # the cane and the lump of tar on its end
    hx_, hy_, a, cg = p['cane']; H_ = at((hx_, hy_)); c, s = math.cos(a), math.sin(a); V = lambda *L: [(H_[0] + u * c - v * s, min(GROUND + .6, H_[1] + u * s + v * c)) + tuple(z) for u, v, *z in L]; top_ = V((56 - cg, 0))[0]; p['knob'] = top_
    def cane():
        m, _, u, d = tube(V((-cg, 0), (26 - cg, .6), (56 - cg, 0)), (1.6, 1.9, 2.), 50); f.part(m, CANE, .74 - .34 * d); [f.flat(m & (np.abs(u - k) < .014), CANE[0]) for k in (.2, .45, .7)]
        k = p['lump']; f.form([(top_[0] + (7.6 + 1.2 * math.sin(j * 2.3 + 2 * tau * t)) * k * math.cos(j * tau / 9), top_[1] + (7. + 1. * math.cos(j * 1.9 + tau * t)) * k * math.sin(j * tau / 9)) for j in range(9)], TAR, 6 * k, -.12)
        for dx, L in ((-3.4, 9 + 2.6 * math.sin(tau * t)), (1.4, 14 + 3 * math.sin(tau * t + 2)), (4.4, 6)): f.limb([(top_[0] + dx * k, top_[1] + 3 * k), (top_[0] + dx * k, top_[1] + 3 * k + L * .6), (top_[0] + dx * k + .3, top_[1] + 3 * k + L)], (1.9 * k, 1., 1.5), TAR, -.1, n=18, line=TAR[0])
        f.stroke([(top_[0] - 3.6 * k, top_[1] - 1.4 * k), (top_[0] - 1 * k, top_[1] - 3.8 * k)], WET, .8); f.flat(np.hypot(X - top_[0] - 2 * k, Y - top_[1] + 3 * k) < .8, TAR[4])
    def near():
        s1, e1 = at((9, -64)), at(p['ne']); cane(); w = H_; g = math.atan2(w[1] - e1[1], w[0] - e1[0]); G_ = (e1[0] * .30 + w[0] * .70, e1[1] * .30 + w[1] * .70); f.limb([G_, w], (3.2, 3.), SKIN, .06, n=12)
        f.limb([s1, ((s1[0] + e1[0]) / 2 + 1.4, (s1[1] + e1[1]) / 2 - 1.6), e1, ((e1[0] + G_[0]) / 2, (e1[1] + G_[1]) / 2 + .4), G_], (7., 6., 5., 5.2, 6.), COAT, .08, n=44); n_ = (-math.sin(g), math.cos(g)); f.stroke([(G_[0] + n_[0] * 5.4, G_[1] + n_[1] * 5.4), (G_[0] - n_[0] * 5.4, G_[1] - n_[1] * 5.4)], COAT[4], 1.); f.stroke([(e1[0] - 3, e1[1] + 2), (e1[0] + 2, e1[1] - 2)], COAT[1], .8); f.stroke([(s1[0] + 5, s1[1] + 4), ((s1[0] + e1[0]) / 2 + 3, (s1[1] + e1[1]) / 2 + 3)], COAT[1], .7)
        f.form([(w[0] + 4.4 * math.cos(z), w[1] + 4.2 * math.sin(z)) for z in np.arange(0, tau, .8)], SKIN, 3, .10); [f.stroke([(w[0] + u * c + 3.2 * s, w[1] + u * s - 3.2 * c), (w[0] + u * c - 2.4 * s, w[1] + u * s + 2.4 * c)], SKIN[1], .5) for u in (-1.7, .4, 2.3)]
    if p['back']: near()
    # collar up, long neck, long face
    hd = about((2, -72), p['head'][2], p['head'][:2]); K = lambda *L: P(*[hd(q) for q in L]); j = p['jaw']
    f.form(P((8, -66), (14, -78, 1), (17, -70), (15, -62)), COAT, 3, -.14); f.form([*P((-4, -64)), *K((-6, -74), (6, -76)), *P((9, -64), (2, -60))], SKIN, 4, -.12)
    f.form(P((-5, -65), (-9, -76, 1), (-1, -69), (3, -64), (0, -59)), COAT, 2, .06); f.form(P((3, -64), (7, -70), (14, -76, 1), (16, -66), (11, -60), (4, -58)), COAT, 3, .16)
    if j > .15: f.form(K((-11, -73), (-12, -68 + 5 * j), (-7, -64 + 6.4 * j), (0, -66 + 4.6 * j), (4, -74)), SKIN, 4, -.02); f.flat(ring(K((-10.6, -73.4), (-10, -69.6 + 4.6 * j), (-6, -67 + 5 * j), (-1, -69 + 3 * j), (0, -74.6))), PANTS[0]); f.stroke(K((-8, -68 + 4.6 * j), (-3.6, -68.4 + 4 * j)), POP[1], .8)
    h = f.form(K((-11, -95), (0, -97), (7, -92), (8.4, -82), (5, -74), (-2, -68.6), (-9, -67.6), (-13, -72), (-12.4, -80), (-13.6, -88)), SKIN, 8, .08)
    f.form(K((4, -86), (9, -89), (11.4, -85), (9, -79), (4.6, -79.6)), SKIN, 2, .06); f.stroke(K((6.6, -86), (9, -85.4), (7.4, -82)), SKIN[1], .6); f.stroke(K((-4, -76), (-2, -73.4), (-3.6, -71)), SKIN[1], .6, h)
    sn = p['sniff']; f.form(K((-9, -87.6), (-15, -85.6), (-23, -83 - sn), (-27.6, -80 - 2 * sn), (-27, -76.6 - 2 * sn), (-22, -75.4 - sn), (-15, -76.4), (-9, -78)), SKIN, 4, .14); q = K((-23.6, -77.2 - 1.6 * sn))[0]; f.flat(np.hypot((X - q[0]) / (1.6 + .9 * sn), (Y - q[1]) / (1. + .8 * sn)) < 1, SKIN[0]); f.stroke(K((-16, -77.4), (-13.4, -80), (-14, -82.6)), SKIN[1], .6)
    if j <= .15: f.stroke(K((-13, -71.4), (-8, -70.8), (-2, -73.4), (0, -76)), SKIN[0], .9, h); f.flat(poly(K((-10.4, -71.4), (-4, -72.4), (-5, -70.6), (-9, -70))) & h, SOLE[3]); q = K((-7.6, -70.8))[0]; f.flat((np.abs(X - q[0]) < 1.) & (np.abs(Y - q[1]) < .9), CANE[3])
    f.stroke(K((-14, -74.6), (-9, -75), (-4, -76.6)), TAR[1], .9, h)                      # a moustache drawn with one finger
    # round glasses, and what looks over them
    gx, gy, gr = p['gl']; g_ = about((-8, -86), gr, (gx, gy)); N = lambda *L: K(*[g_(q) for q in L]); o = p['lid']
    for e, r, z in ((-14.6, 3.9, 1), (-4., 5., -1)):
        if abs(gx) + abs(gy) > 2: q = K((e, -86.4))[0]; f.stroke([(q[0] - r + 1, q[1] - 1), (q[0], q[1] + .6), (q[0] + r - 1, q[1] - 1)], SKIN[0], .9, h)
        q = N((e, -86.4))[0]; d = np.hypot(X - q[0], Y - q[1]); f.flat(d < r + .7, CANE[1]); f.flat((np.abs(d - r) < .8) & (X + Y < q[0] + q[1] + 1), CANE[3]); m = d < r - .5; f.flat(m, TAR[0]); lid = Y > q[1] - r + 2 * r * (1 - min(1.1, o)) + .35 * z * p['brow'] * (X - q[0])
        if o > .06: f.glow(np.where(m & lid, 1.12 - np.hypot(X - q[0] + .8, Y - q[1] - .6) / (r * 1.15), 0), POP); f.flat(m & (np.hypot(X - q[0] + 1., Y - q[1] - .8) < 1.05), TAR[0])
        f.stroke([(q[0] - r * .55, q[1] - r * .1), (q[0] - r * .1, q[1] - r * .55)], GLASS[3], .5, m)
        b_ = p['brow']; f.stroke(K((e - r - .4, -92.6 + z * b_ * -1.4), (e, -93.8), (e + r + .6, -92.6 + z * b_ * 1.4)), TAR[1], 1.2)
    f.stroke(N((-10.4, -87), (-9.4, -87.4)), CANE[3], .8); f.stroke(N((1.4, -86.6), (6.4, -87)), CANE[2], .8)
    # the quiff
    fq, up, sw = p['q']; me = p['melt']; Q = lambda *L: K(*[(q[0] - fq * max(0, 2 - q[0]) / 30 + sw * max(0, -q[1] - 92) / 16, q[1] - up * max(0, -q[1] - 90) / 18 + fq * max(0, -q[0] - 8) / 20 + me * max(0, -q[1] - 90) * .5) + tuple(q[2:]) for q in L])
    f.form(K((1.6, -93), (7, -92), (7.4, -84), (4, -75.6), (.6, -76.4), (2.4, -84)), TAR, 2, -.10); f.form(Q((8, -78), (13, -74, 1), (15, -84), (13.4, -96), (6, -104), (-6, -108), (-19, -109.6), (-31, -106), (-36, -98), (-33, -91.6), (-26, -89.8), (-19, -92.6), (-12, -92.4), (-3, -95.4), (4, -93), (6, -86)), TAR, 8, -.17)
    for L, k, w in ((((-32, -99), (-26, -105), (-14, -106), (-3, -102.6), (6, -97.6)), 4, .9), (((-29, -95), (-20, -99.6), (-9, -99.4), (2, -96.4), (8, -90)), 3, .7), (((-25, -92.4), (-17, -95.6), (-6, -97)), 3, .6), (((10.6, -94), (12, -86), (11.4, -79)), 3, .7)): f.stroke(Q(*L), WET if k == 4 else TAR[4], w)
    q = Q((-32, -92))[0]; L = 5 + 3 * math.sin(tau * t) + 16 * me; f.limb([q, (q[0] + .2, q[1] + L * .5), (q[0], q[1] + L)], (2.2, 1., 1.6), TAR, .10, n=18, line=TAR[0])
    if me > .1:
        for u, L in ((-13, 14), (-6, 20), (1, 12), (8, 22)): q = Q((u, -94))[0]; f.limb([q, (q[0], q[1] + L * me * .6), (q[0] + .4, q[1] + L * me)], (2.6, 1.8, 2.), TAR, .08, n=20, line=TAR[0])
    grip()
    if not p['back']: near()
    # and the floor, that is his too
    if p['y'] < 0: low = Y > GROUND - .6; f.solid &= ~low; f.lit &= ~low
    k = p['pool']; w = 33 * k; cx = 4 + p['x'] * .5; hgt = 3.2 + 1.2 * k
    f.form([fl(cx + w * u, v) for u, v in ((-1.05, .4), (-.98, -1), (-.8, -hgt * .5), (-.55, -hgt * .62), (-.3, -hgt * .4), (-.05, -hgt * .55), (.25, -hgt * .42), (.5, -hgt * .7), (.78, -hgt * .46), (.97, -1), (1.05, .5))], TAR, 3, -.16); f.stroke([fl(cx - w * .8, -.9), fl(cx - w * .5, -1.6), fl(cx - w * .24, -1.)], WET, .55); f.stroke([fl(cx + w * .34, -1.2), fl(cx + w * .62, -1.9)], TAR[3], .6)
    for u, ph in ((-.62, .0), (.18, .4), (.74, .7)):
        z = (t + ph) % 1; r = 2.6 * math.sin(min(1, z / .8) * math.pi / 2) if z < .8 else 0
        if r > .7: q = fl(cx + w * u, -hgt * .5); f.orb(q[0], q[1], r, r, TAR, .16); f.flat((np.abs(X - q[0] + r * .4) < .6) & (np.abs(Y - q[1] + r * .4) < .6), TAR[4])
    if p['strings'] > .05:
        for ft in (p['f1'], p['f2']):
            for u in (-9, -2, 5): q = at((ft[0] + u, ft[1])); f.limb([(q[0], q[1] - 1), ((q[0] + CX + cx + u) / 2 - 1, (q[1] + GROUND) / 2), fl(q[0] - CX + u * .3, -1)], (1.7, .9, 2.2), TAR, .10, n=16, line=TAR[0])
    v_ = p['vapour']
    if v_ > .05:                                                   # what comes out of the flask looks for his nose by itself
        o, n_ = (w2[0] - 1 + 24 * math.sin(p['fr']), w2[1] - 27), K((-26, -78))[0]; f.smoke([(o[0] + (n_[0] - o[0]) * k_ + 5 * math.sin(k_ * 7 - tau * 2 * t) * (1 - k_), o[1] - 9 * math.sin(k_ * math.pi) * v_ + (n_[1] - o[1]) * k_, (3.4 - 2 * k_) * min(1, .4 + v_), 1.25) for k_ in ((j / 7 + t * 3) % 1 for j in range(7))], POP[1:], over=False, seed=3)
    f.p = p; return f
def idle(i):
    t, b, l, l2, l3 = sway(i); g = {7: .2, 8: .55, 9: .9, 10: 1., 11: 1., 12: 1., 13: .85, 14: .5, 15: .2}.get(i, 0.)      # once in every breath he cannot help it and has a sniff
    return figure(t=t, sq=1 + .010 * b + .008 * g, lean=4 + .9 * l + 1.2 * g, head=(-3 - .5 * l2, .3 * l2 - .6 * g, .02 * l2 - .03 * g), q=(.8 * l3, 1.2 * l2 + 2 * g, 1.2 * l3), fe=(-17 - 1.5 * g, -45 - .5 * l - 4 * g), fw=(-28 + .5 * g, -43 - .7 * l - 6 * g), fr=.10 + .14 * math.sin(tau * 2 * t) * (1 - g) + .06 * g, sniff=g * (.7 + .3 * math.sin(i * 2.4)), lid={10: .3, 11: .12, 12: .2, 13: .45}.get(i, .62 + .05 * b), vapour=.35 + .75 * g, cane=(33 + .3 * l, -37 - .4 * l, -1.40 + .03 * l2, 34.), ne=(24 + .3 * l, -50 - .5 * b), hem=.9 * l3)
AT = steps(BASE, None, dict(x=3, lean=8, sq=.96, cane=(33, -46, -1.15, 28.), ne=(27, -53), lump=1.05, lid=.9, brow=.7, fe=(-18, -46), fw=(-28, -46), q=(-1, 0, -2), hem=-1), dict(x=7, lean=13, sq=.92, back=1, cane=(27, -86, -.62, 14.), ne=(28, -68), lump=1.2, brow=1., head=(-3, 1, -.06), q=(-2, 0, -4), hem=-2, fr=.2), dict(x=11, lean=18, sq=.87, cane=(35, -80, .12, 9.), ne=(33, -66), lump=1.45, jaw=.4, lid=1.1, head=(-3, 1, -.12), q=(-3, 2, -5), hem=-3, fe=(-18, -50), fw=(-27, -52), fr=.3),
    dict(x=-15, y=8, lean=-9, sq=1.04, wide=.97, cane=(9, -104, -2.85, 8.), ne=(23, -86), lump=1.55, jaw=.9, head=(-1, 0, .06), q=(4, 8, 8), hem=6, strings=1., fe=(-10, -50), fw=(-16, -40), fr=.5, f1=(20, -4), f2=(-18, 3)), dict(x=-28, y=0, lean=-23, sq=.85, wide=1.04, back=0, cane=(-24, -47, 2.56, 8.), ne=(-1, -60), lump=1.3, jaw=1., head=(-1, 3, -.10), q=(-9, -2, 6), hem=4, strings=0., fe=(0, -42), fw=(-2, -30), fr=.2, f1=(26, 0), f2=(-20, 0), splat=((-92, 24, 6),)), dict(x=-26, lean=-15, sq=.90, cane=(-22, -45, 2.60, 8.), jaw=.4, lid=.8, q=(-4, -4, -3), hem=-2, splat=((-92, 28, 5),)),
    dict(x=-19, lean=6, sq=.93, wide=1., cane=(-20, -44, 2.72, 8.), ne=(-1, -50), jaw=.6, brow=1.2, lid=1.1, head=(-3, 1, .06), q=(2, 0, 5), hem=2, fe=(0, -44), fw=(3, -27), f1=(18, 0), f2=(-22, 0), splat=((-92, 27, 4),)), dict(x=-2, lean=17, sq=.98, cane=(24, -58, -.85, 24.), ne=(27, -47), lump=.8, jaw=.9, brow=-1., head=(-2, 0, .20), q=(8, 2, 9), hem=-4, fe=(-17, -52), fw=(-29, -50), fr=-.2, f1=(10, 0), f2=(-14, -7), splat=((-92, 25, 3),)), dict(x=1, lean=6, sq=.99, cane=(32, -38, -1.5, 34.), ne=(24, -50), lump=.95, jaw=0., brow=.2, lid=.7, head=(-3, 0, 0.), q=(-2, -1, -2), hem=1, fe=(-17, -45), fw=(-28, -44), fr=.1, f1=(9, 0), f2=(-8, 0), splat=()))
def attack(i):
    if i == 0: return idle(0)
    f = figure(**{**AT[i], 't': i / 10, 'vapour': 0.}); x, y = f.p['knob']; was, had = f.lit.copy(), f.light.copy(); out = ~f.solid
    if i == 4: sweep(f, CX - 6, GROUND - 82, 62, 6.4, 3.7, 17, .8, POP)
    if i == 5: sweep(f, CX - 34, GROUND - 62, 72, 5.0, 2.75, 24, .95, POP)
    b = f.solid; f.lit[b] = was[b]; f.light[b] = had[b]
    if i == 5: f.glow(blast(CX - 92, GROUND - 14, 25, 1.05, 4, .8) * out * (Y < GROUND), POP)
    if i in (5, 6, 7): k = {5: 1., 6: .9, 7: .55}[i]; f.glow(np.maximum.reduce([tongue(CX - 92 + u, GROUND - 2, h * k, 5.6, 3 * math.sin(i + u), (i * .21 + u * .07) % 1) for u, h in ((-22, 20), (-12, 30), (-2, 24), (9, 34), (19, 18))]) * 1.15 * out, FIRE)
    if i in (5, 6):
        for j in range(9): a = 3.35 + j * .35; q = (24 if i == 5 else 37) + 6 * (j % 3); px, py = CX - 92 + q * math.cos(a), min(GROUND - 2, GROUND - 8 + q * math.sin(a) + (0 if i == 5 else 12)); f.orb(px, py, 2.6 - .5 * (j % 3), 2.4 - .5 * (j % 3), TAR, -.02)
    if i in (6, 7):                                                # it will not let go
        for u, w in ((-7, 2.6), (0, 3.4), (7, 2.4)): f.limb([(x + u * .7, y + 3), ((x + CX - 92 + u) / 2 + 2, (y + GROUND) / 2 + 3), (CX - 92 + u * 1.6, GROUND - 1.5)], (w, w * (.8 if i == 6 else .4), w * 1.2), TAR, -.04, n=24, line=TAR[0])
    if i == 8:
        for j in range(5): f.orb(CX - 78 + 14 * j, GROUND - 26 - 17 * math.sin(.5 + j * .62), 2.2 - .2 * j, 1.8, TAR, 0.)
    return f
CT = steps(BASE, None, dict(lean=5, fe=(-20, -47), fw=(-28, -48), fr=.12, sniff=.5, lid=.4, vapour=.8, head=(-3, 0, -.04)), dict(lean=7, sq=1.02, fe=(-21, -49), fw=(-28, -50), sniff=1., lid=.2, vapour=1.3, full=.6, q=(0, 3, 0)), dict(lean=11, sq=1.05, sniff=1.3, lid=.05, vapour=1.5, full=.48, head=(-2, -1, .08), q=(-2, 7, 2), brow=-.6), dict(lean=12, y=3, sq=1.04, strings=1., sniff=.6, lid=1.15, brow=-1.2, full=.40, vapour=.4, jaw=.5, head=(-1, -1, .14), q=(-4, 16, 0), fe=(-19, -52), fw=(-30, -56), fr=-.2, gl=(0, -2, .1), hem=2, f1=(9, 0), f2=(-8, 0)), dict(y=9, lean=9, q=(-5, 24, -3), jaw=1., lid=1.2, fe=(-22, -56), fw=(-34, -64), fr=-.35, cane=(35, -46, -1.1, 34.), ne=(26, -54), hem=4, vapour=.2, f1=(11, 1), f2=(-10, -3), gl=(0, -4, .15)), dict(y=12, lean=6, q=(-4, 26, 3), lid=.3, jaw=.7, hem=5, f1=(12, -2), f2=(-11, 1)), dict(y=11, lean=8, q=(-5, 23, -2), hem=3.4, lid=.15, jaw=.8, f1=(11, 1), f2=(-10, -2)),
    dict(y=6, lean=7, q=(-2, 14, 4), jaw=.4, lid=.3, hem=4, fe=(-19, -50), fw=(-31, -54), fr=-.1, cane=(34, -42, -1.25, 34.), gl=(0, -2, .05), f1=(9, 0), f2=(-8, 0)), dict(y=0, lean=3, sq=.94, wide=1.03, strings=0., q=(3, -5, -2), jaw=0., lid=.45, hem=-2, head=(-3, 2, -.06), fe=(-17, -44), fw=(-28, -42), fr=.2, full=.5, cane=(33, -36, -1.45, 34.), ne=(24, -49), brow=0., gl=(0, 1, 0.), sniff=0., vapour=.3), dict(lean=4, sq=.99, wide=1., q=(-1, 2, 1), full=.64, head=(-3, 0, 0.), hem=.6, lid=.55, gl=(0, 0, 0.), fr=.1, fw=(-28, -43), fe=(-17, -45)), None)
def cast(i):
    if i in (0, 11): return idle(0)
    f = figure(**{**CT[i], 't': i / 12}); k = {4: .55, 5: .9, 6: 1., 7: .9, 8: .5}.get(i, 0); out = ~f.solid
    if k:
        for s_ in (0, 1):                                          # the vapours go round him twice and in at the feet
            z = [(CX + 4 + (31 + 5 * math.sin(v * 5)) * math.cos(v * 2 * tau + s_ * math.pi + i * .7), GROUND - 4 - 104 * k * v) for v in np.linspace(0, 1, 22)]; m, _, u, d = tube(z, (5.5, 5., 3.4, 1.), 90); f.glow(np.where(m & (np.sin(u * 2 * tau * 2 + s_ * math.pi + i * .7) > -.55), (1.05 - .7 * d) * (.5 + .5 * k) * (.7 + .5 * noise(u * 22 - i, d * 2, 5)), 0) * out, POP)
        sparks(f, [(CX + 4 + (30 + 9 * (j % 3)) * math.cos(j * 1.7 + i * .6), GROUND - 12 - (j * 23 + i * 9) % 104, 1.5 if j % 2 else 1.) for j in range(12)], POP)
    return f
HT = steps(BASE, dict(x=7, lean=17, sq=.96, head=(1, -1, .30), q=(-14, 8, 14), gl=(3, -7, .35), lid=1.2, jaw=1., brow=-1., fe=(-18, -56), fw=(-31, -60), fr=-.5, cane=(36, -46, -.9, 34.), ne=(27, -56), hem=-5, f2=(-14, -6), strings=.6), dict(x=11, lean=21, sq=.93, head=(2, 0, .38), q=(-18, 5, 20), gl=(5, -12, .6), fw=(-32, -66), fr=-.7, hem=-6, f2=(-13, -9), f1=(11, 0)), dict(x=9, lean=11, sq=.95, head=(0, 1, .12), q=(12, -4, -8), gl=(1, -3, .2), jaw=.6, lid=.9, fe=(-18, -50), fw=(-30, -50), fr=.3, cane=(34, -40, -1.2, 34.), ne=(25, -52), hem=2, f2=(-9, 0), strings=0.), dict(x=6, lean=6, sq=.97, head=(-2, 1, 0.), q=(-7, 4, 6), gl=(0, 1, .06), jaw=.2, brow=1., fe=(-17, -45), fw=(-28, -43), fr=-.1, cane=(33, -37, -1.45, 34.), ne=(24, -50), hem=2, f1=(9, 0)), dict(x=3, lean=4, sq=.99, head=(-3, 0, 0.), q=(4, -2, -3), gl=(0, 0, 0.), jaw=0., brow=.7, lid=.7, fr=.2, hem=-1), dict(x=1, sq=1., q=(-2, 1, 1), brow=.3, fr=.1, hem=0, lid=.6), None)
def hurt(i): return idle(0) if i == 6 else figure(**{**HT[i], 't': i / 7})
DT = steps(BASE, dict(HT[0]), dict(HT[1]), dict(x=8, lean=9, sq=.96, head=(-1, 1, .08), q=(10, -4, -5), gl=(0, 0, .1), jaw=.6, lid=.9, brow=-1., fe=(-18, -48), fw=(-29, -47), fr=.3, cane=(34, -39, -1.3, 34.), ne=(25, -51), hem=2, f2=(-9, 0), strings=0.), dict(x=6, y=-5, lean=4, melt=.25, q=(6, -6, 0), pool=1.15, jaw=.3, lid=1.1, head=(-2, 1, -.10), brow=-1.2), dict(x=5, y=-17, lean=2, melt=.45, pool=1.3, jaw=.8, head=(-2, 0, -.04), fe=(-20, -56), fw=(-31, -62), fr=.1, cane=(34, -46, -1.35, 34.), ne=(25, -56), hem=3), dict(x=4, y=-34, melt=.6, pool=1.45, jaw=1., lid=1.2, head=(-2, 0, .06), fe=(-23, -70), fw=(-32, -86), fr=-.1, cane=(35, -60, -1.4, 34.), ne=(26, -64), hem=5), dict(x=4, y=-52, melt=.7, pool=1.55, jaw=.6, fe=(-25, -84), fw=(-31, -103), fr=.15, cane=(36, -76, -1.45, 34.), ne=(27, -74)), dict(y=-67, melt=.6, pool=1.65, jaw=.2, lid=1., head=(-2, 0, .10), fe=(-26, -96), fw=(-29, -112), fr=-.15, cane=(36, -88, -1.5, 34.)), dict(y=-78, melt=.4, pool=1.7, jaw=0., lid=.5, fw=(-28, -110), fr=.1, cane=(36, -92, -1.5, 34.)), dict(y=-84, melt=.3, fe=(-27, -92), fw=(-28, -106), fr=.35, lid=.15, cane=(36, -92, -1.42, 34.)), dict(y=-87, fw=(-28, -100), fr=.5, lid=0., cane=(36, -91, -1.38, 34.)), dict(y=-88, fw=(-28, -96)))
def death(i):
    f = figure(**{**DT[min(i, len(DT) - 1)], 't': i / 17, 'vapour': 0.})
    f.gone = {11: .10, 12: .27, 13: .47, 14: .68, 15: .90, 16: 9}.get(i, 0); return f
CLIPS = dict(idle=(idle, 24), attack=(attack, 10), cast=(cast, 12), hurt=(hurt, 7), death=(death, 17)); STRIKES = dict(attack=[5]); VOICE, LIGHT, BITS = 'plaguedoctor', POP, TAR
