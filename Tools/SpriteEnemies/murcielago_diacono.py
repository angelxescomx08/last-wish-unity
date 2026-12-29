"""Murciélago Diácono: he says his office upside down, wrapped in his own cassock, and comes down only for the kiss of peace. On the neck."""
import kit; CANVAS = (292, 206, 184, 182); kit.canvas(*CANVAS)
from kit import *
FUR = ramp('2a0f18', '6e2e22', 'b2602e', 'e29e4a', 'f9d88e'); SKIN = ramp('071218', '10303a', '1d525a', '3c8280', '80baa8'); LINEN = ramp('4a4460', 'a49cae', 'e2dad2', 'fffaec'); GOLD = ramp('4a2410', 'a0621c', 'e0a030', 'ffdc6a'); RED = ramp('3a0a1c', '96203a', 'dc4450', 'ff9a88'); PINK = ramp('4a2030', 'a85a5c', 'e8a08c'); WOOD = ramp('161016', '3a2c2c', '63504a', '8e766a', 'baa48e'); MOSS = ramp('10241c', '2c5a34', '66963e')
EYE = ramp('5c0a20', 'd42c4a', 'ff8c7c', 'fff2e0'); HOLY = ramp('6a3c10', 'd8922a', 'ffdc6a', 'fffbdc')
PALETTE = FUR + SKIN + LINEN + GOLD + RED + PINK + WOOD + MOSS
#  sw: how he swings from the beam (o None), or o, rot, sy: where he flies, how he is turned, and -1 while he is upside down; wrap: 1 the wings are his cassock, 0 they are open: w1 near, w2 far (wrist and three tips, from the body); hd: head; ft: feet; snug: how tight
BASE = dict(sw=0., o=None, rot=0., sy=-1., wrap=1, snug=0., hd=(-1., -31., 0.), jaw=0., eyes=.62, brow=.35, ears=0., w1=((20., -30.), (44., -18.), (40., 4.), (24., 18.)), w2=((-14., -32.), (-36., -26.), (-36., -6.), (-20., 12.)), ft=((-5., 38.), (5., 38.)), grip=1., halo=0., hide=0., lick=0., creak=0., kiss=None)
def figure(**kw):
    p = dict(BASE); p.update(kw); f = Fig(); C = lambda *L: [(CX + q[0], min(GROUND + .4, GROUND + q[1])) + tuple(q[2:]) for q in L]; ck = p['creak']; perch(f, C, ck)
    sy = p['sy']; px, py = -9., -97. + ck
    if p['o'] is None: a = p['sw']; ox, oy, rot = px + 38 * math.sin(a), py + 38 * math.cos(a), -a
    else: (ox, oy), rot = p['o'], p['rot']
    c, s = math.cos(rot), math.sin(rot); at = lambda q: (CX + ox + q[0] * c - q[1] * sy * s, min(GROUND + .4, GROUND + oy + q[0] * s + q[1] * sy * c)) + tuple(q[2:]); P = lambda *L: [at(q) for q in L]
    grain = lambda q, d: .14 * (noise(X * .4, Y * .4, 9) - .5)
    def foot(q, lo):
        a, b = P(((q[0] * .8), 18))[0], at(q); f.limb([a, ((a[0] + b[0]) / 2 + 1, (a[1] + b[1]) / 2), b], (3., 2., 1.8), SKIN, lo, n=24)
        for k in (-1, 0, 1):
            if p['grip']: f.limb([b, (b[0] + k * 2.3, b[1] - 2.4), (b[0] + k * 2.8, b[1] + 1.4)], (1.3, 1.2, .6), PINK, lo + .1, n=12)
            else: z = P((q[0] + k * 2.8, q[1] + 5))[0]; f.limb([b, z], (1.3, .6), PINK, lo + .1, n=12)
    def wing(root, W4, low, lo):                                  # four long fingers with the leather between them, darned in two places
        r, w, t1, t2, t3, e = (at(q) for q in (root, *W4, low)); bite = lambda u, v, k: ((u[0] + v[0]) / 2 * (1 - k) + w[0] * k, (u[1] + v[1]) / 2 * (1 - k) + w[1] * k)
        m = f.form([r, ((r[0] + w[0]) / 2 + (w[1] - r[1]) * .10, (r[1] + w[1]) / 2 - (w[0] - r[0]) * .10 * (1 if sy > 0 else -1)), w + (1,), t1 + (1,), bite(t1, t2, .24), t2 + (1,), bite(t2, t3, .22), t3 + (1,), bite(t3, e, .16), e + (1,)], SKIN, 6, lo, .12)
        for t in (t1, t2, t3): f.limb([w, ((w[0] + t[0]) / 2 + (w[0] - r[0]) * .05, (w[1] + t[1]) / 2 + (w[1] - r[1]) * .05), t], (1.7, 1.2, .5), SKIN, lo + .24, n=34)
        f.limb([r, ((r[0] + w[0]) / 2 + (w[1] - r[1]) * .10, (r[1] + w[1]) / 2 - (w[0] - r[0]) * .10 * (1 if sy > 0 else -1)), w], (4., 3., 2.2), FUR if lo > 0 else SKIN, lo + .06, n=34); z = (w[0] + (w[0] - e[0]) * .10, w[1] + (w[1] - e[1]) * .10); f.limb([w, z], (1.6, .5), LINEN, .1, n=10)
        q = (t2[0] * .5 + w[0] * .3 + e[0] * .2, t2[1] * .5 + w[1] * .3 + e[1] * .2); h = f.form([(q[0] - 4, q[1] - 3), (q[0] + 3, q[1] - 4), (q[0] + 4, q[1] + 3), (q[0] - 3, q[1] + 4)], SKIN, 2, lo + .30, line=SKIN[1], cut=m)
        for k in (-1, 1): f.stroke([(q[0] - 5, q[1] + 2.4 * k), (q[0] - 2.4, q[1] + 2 * k)], LINEN[1], .5, m); f.stroke([(q[0] + 2.4, q[1] + 2 * k), (q[0] + 5, q[1] + 1.8 * k)], LINEN[1], .5, m)
    hx_, hy_, r = p['hd']; cr, sr = math.cos(r), math.sin(r); K = lambda *L: [at((hx_ + q[0] * cr - q[1] * sr, hy_ + q[0] * sr + q[1] * cr) + tuple(q[2:])) for q in L]
    if p['halo'] > 0:                                             # his halo obeys nobody's idea of up
        o = K((-1, -29))[0]; d = np.hypot((X - o[0]) / 15, (Y - o[1]) / 4.4); f.glow(np.where(np.abs(d - 1) < .2, .6 * p['halo'], np.where(np.abs(d - 1) < .42, .22 * p['halo'], 0)) * (~f.solid), HOLY)
    if not p['wrap']: wing((-6, -13), p['w2'], (-5, 14), -.12)
    foot(p['ft'][0], -.1); foot(p['ft'][1], .06)
    if p['wrap']:
        g = p['snug']                                              # the wings are the cassock: folded right over left and buttoned to the chin
        b = f.form(P((-8, -20), (-17 - g, -16), (-21 - g, -4), (-18 - g, 10), (-12, 23), (-7, 33, 1), (-4, 29), (0, 35, 1), (4, 29), (8, 33, 1), (12, 23), (19 + g, 9), (22 + g, -5), (18 + g, -17), (7, -21)), SKIN, 12, .0, .10)
        for u, v, k in ((-15, -13, -9), (-12, -16, -5), (15, -14, 9), (12, -17, 6)): f.stroke(P((u - (g if u < 0 else -g), v), (u * 1.12 + (g if u > 0 else -g), 2), (k * 1.15, 20), (k * .8, 31)), SKIN[3], .8, b); f.stroke(P((u * .86, v), (u * .92 + (g if u > 0 else -g), 2), (k * .9, 20), (k * .55, 30)), SKIN[0], .7, b)
        f.form(P((-3, -21), (5, -14), (6, 2), (4, 18), (0, 34, 1), (12, 24), (19 + g, 9), (22 + g, -5), (18 + g, -17), (7, -21)), SKIN, 9, .05, .10)
        for u, v, k in ((16, -14, 8), (12, -17, 4)): f.stroke(P((u + g, v), (u * 1.12 + g, 2), (k * 1.3, 20), (k * .9, 29)), SKIN[4], .7); f.stroke(P((u * .86, v), (u * .96 + g, 2), (k * 1.05, 20), (k * .6, 28)), SKIN[0], .7)
        for v in (-12, -5, 2, 9, 16, 23): z = P((3.4 - abs(v - 2) * .05 + (1.6 if -8 < v < 12 else 0), v))[0]; f.orb(z[0], z[1], 1.5, 1.5, GOLD, .2)
        stole(f, P, ((17 + g, -15), (9, -2), (-6, 12), (-13, 18)), p)
        for u in (-17, 17): z = P((u * 1.08 + (g if u > 0 else -g), -17), (u * 1.2 + (g if u > 0 else -g), -23)); f.limb(z, (1.8, .5), LINEN, .1, n=10)
    else:
        b = f.form(P((-7, -19), (-12, -8), (-11, 6), (-6, 19), (5, 19), (11, 6), (12, -8), (8, -19)), FUR, 9, -.04, .24)
        for u, v in ((-4, -2), (2, 4), (-3, 9), (4, -5), (6, 9), (-7, 3)): f.stroke(P((u, v), (u + .4, v + 3.4)), FUR[1 if u > 0 else 4], .6)
        stole(f, P, ((8, -17), (4, -6), (-4, 5), (-9, 12)), p); wing((8, -13), p['w1'], (7, 14), .05)
    # ruff of fur, and the white collar
    n = [K((8, 9))[0], P((0, -19))[0]]; R = []
    for i in range(13): a = i * tau / 13; l = (15.6 if i % 2 else 12.4); q = P((-1 + l * math.cos(a) * 1.1, -20 + l * math.sin(a) * .62))[0]; R.append(q + ((1,) if i % 2 else ()))
    f.form(R, FUR, 5, -.03, .1); f.form(P((-12, -20), (-6, -15.6), (4, -15), (12, -18.6), (12, -22), (4, -19), (-6, -19.4), (-12, -23)), LINEN, 2, .14); f.form(P((-6.4, -19.6), (-1.4, -19.2), (-1.4, -15), (-6.4, -15.6)), LINEN, 1, .3)
    # head
    er = p['ears'] * 6; j = p['jaw'] * 7
    for E, I, lo in ((((-10, -8), (-14, -18), (-14 - er * .6, -28 + er, 1), (-6 - er * .3, -22 + er * .5), (-2, -12)), ((-9.6, -11), (-12, -18), (-12.6 - er * .5, -24 + er), (-7.4, -19), (-5, -12)), -.08), (((2, -11), (4, -22), (12 + er, -34 + er * 1.4, 1), (18 + er * .5, -21 + er * .8), (14, -6)), ((5, -11), (7, -21), (12 + er * .9, -29 + er * 1.3), (15 + er * .4, -19 + er * .7), (12, -8)), .08)): f.form(K(*E), FUR, 4, lo); f.form(K(*I), PINK, 3, lo - .04)
    if j > .7: f.form(K((-17, 5), (-17, 8 + j), (-9, 11 + j * 1.1), (0, 10 + j * .6), (4, 6)), FUR, 3, -.08); f.flat(ring(K((-16, 4), (-15.4, 7 + j * .85), (-9, 8.6 + j * .9), (-2, 7.4 + j * .5), (0, 4))), RED[0]); f.form(K((-13, 8 + j * .5), (-8, 6.4 + j * .5), (-4, 8 + j * .4), (-8, 9.4 + j * .8)), RED, 2, .1)
    h = f.form(K((13, 2), (13.6, -7), (7, -13), (-3, -14), (-11, -11), (-15, -5), (-20, -1), (-21, 4), (-15, 7.6), (-6, 8), (-1, 11), (7, 10)), FUR, 9, .08, .12); f.form(K((-12, -1), (-19, -1.6), (-21.6, 2.4), (-18, 7), (-10, 8), (-6, 4)), FUR, 4, .22, line=FUR[2])
    f.form(K((-22.6, -3), (-20, -6.4, 1), (-17.4, -2.4), (-18.4, 1.4), (-22, 1.6)), PINK, 2, .14); z = K((-21, -.2))[0]; f.flat(np.hypot(X - z[0], Y - z[1]) < .8, PINK[0])
    f.stroke(K((-20, 4.6), (-14, 6.4), (-8, 5.6), (-4, 2.6)), FUR[0], .8)
    for u, l in ((-17, 5), (-9.6, 5.6)): f.form(K((u - 1.5, 5), (u + 1.5, 5.4), (u + .2, 5.4 + l, 1)), LINEN, 1, .3, line=FUR[0])
    if p['lick'] > 0: k = p['lick']; f.form(K((-13, 6), (-10, 6), (-12 - 5 * k, 7 + 3 * k), (-18 * (.6 + .4 * k), 5 + 1 * k)), RED, 2, .2)
    for u, v in ((8, -9), (10, -3), (7, 4), (2, -11), (10, 6)): f.stroke(K((u, v), (u + 2.6, v + 1.6)), FUR[1], .6)
    eyes(f, p, P, K, h, sy)
    if p['hide'] > .05:                                           # one wing up to the eyes, as in the old plays
        k = p['hide'] * 13; m = f.form(P((22, -6), (20, -16 - k * .6), (9, -22 - k * .8), (-6, -20 - k), (-20, -17 - k), (-27, -14 - k, 1), (-24, -8), (-17, 6), (-9, 20), (-2, 30, 1), (4, 16), (14, 6)), SKIN, 7, .07, .1); w = P((-27, -14 - k))[0]
        for u, v in ((-2, 29), (6, 15), (15, 5)): f.stroke([w, ((w[0] + P((u, v))[0][0]) / 2, (w[1] + P((u, v))[0][1]) / 2 + 2), P((u, v))[0]], SKIN[4], .8, m); f.stroke([(w[0] + 1, w[1] - 1.5), ((w[0] + P((u, v))[0][0]) / 2 + 1, (w[1] + P((u, v))[0][1]) / 2 + .4), P((u, v))[0]], SKIN[0], .6, m)
        f.limb([w, P((-31, -19 - k))[0]], (1.8, .5), LINEN, .1, n=10)
    if p['kiss']:                                                 # a heart, of the kind that drips
        x, y, k = p['kiss']; x, y = CX + x, GROUND + y; u, v = (X - x) / (8.5 * k), -(Y - y) / (8.5 * k); q = (u * u + v * v - 1) ** 3 - u * u * v ** 3; f.glow(np.where(q < 0, np.where((np.hypot(u + .45, v - .45) < .3), .5, np.where(q < -.55, .22, .30)), 0) * (~f.solid), EYE)
        for a, l in ((-6, 9), (0, 15), (5, 7)): g = (np.abs(X - x - a * k) < 1.) & (Y > y + 3 * k) & (Y < y + (6 + l) * k); f.glow(np.where(g, .22, 0) * (~f.solid), EYE)
    f.p = p; return f
def eyes(f, p, P, K, h, sy):
    for u, v, w, k in ((-9.6, -3.6, 3.4, 1), (1.6, -3., 4.8, -1)):
        q, a, b = K((u, v), (u + 1, v), (u, v + 1)); dx, dy = X - q[0], Y - q[1]; up, la = dx * (b[0] - q[0]) + dy * (b[1] - q[1]), dx * (a[0] - q[0]) + dy * (a[1] - q[1]); e = (la / w) ** 2 + (up / 4.4) ** 2 < 1; m = np.ones((H, W), bool) if h is None else h; f.flat(((la / (w + 1.2)) ** 2 + (up / 5.5) ** 2 < 1) & m, FUR[0] if p['eyes'] > .1 else FUR[1]); o = p['eyes']; lid = up > 4.4 * (1 - 2 * min(1, o)) + k * la * .30 * (.5 + p['brow'])
        if o > .06: g = e & lid & m; f.glow(np.where(g, .34 + .26 * (1.05 - np.hypot(la + .4, up - .6) / w), 0), EYE); f.flat(g & (np.hypot(la + 1., up - .8) < 1.7), FUR[0])
        if h is not None:
            z = e & ~lid & m; f.ink(z, FUR, np.full((H, W), .5), .3)
            if o <= .06: f.stroke(K((u - w, v + 1), (u, v + 3), (u + w, v + 1)), FUR[0], .8)
            f.stroke(K((u - w * k, v - 6.4), (u + .5 * k, v - 5.4 + p['brow']), (u + w * k * 1.1, v - 3.2 + 1.8 * p['brow'])), FUR[1], 1.1)
def stole(f, P, L, p):                                            # a deacon wears it across
    A = P(*L); m, t, d = f.limb(A, (3.6, 3.6, 3.6, 4.2), RED, .06, n=50); f.flat(m & (d > .62) & (d < .98) & (t > .02) & (t < .98), GOLD[2])
    for k in (.24, .56, .86): q = curve(A, k); f.flat(((np.abs(X - q[0]) < .8) & (np.abs(Y - q[1]) < 2.2) | (np.abs(Y - q[1]) < .8) & (np.abs(X - q[0]) < 2.2)) & m, GOLD[3])
    e, g = A[-1], curve(A, .9); a = math.atan2(e[1] - g[1], e[0] - g[0]); c, s = math.cos(a), math.sin(a)
    for k in range(4): v = -3 + 2 * k; f.stroke([(e[0] + 3 * c - v * s, e[1] + 3 * s + v * c), (e[0] + 7 * c - v * s, e[1] + 7 * s + v * c)], GOLD[3 if k % 2 else 2], .6, np.ones((H, W), bool), 8)
def perch(f, C, ck):                                              # what is left of the crypt's roof: a post, a beam and its brace
    f.form(C((12, .4), (15, -5), (25, -8), (36, -7), (45, -4), (49, .4)), WOOD, 4, -.10, .3)
    for x, y, r in ((17, -3, 3.4), (43, -2.6, 3.), (24, -4, 3.)): f.orb(CX + x, GROUND + y, r, r * .8, WOOD, .12)
    f.slab(C((25, -3), (26, -102), (35, -102), (36, -3)), WOOD, .52, .34)
    for x, a, b in ((28, -96, -58), (31.6, -84, -20), (29, -46, -8), (33.4, -98, -66)): f.stroke(C((x, a), (x + .8, (a + b) / 2), (x - .2, b)), WOOD[0 if x < 30 else 1], .6)
    f.form(C((28, -66), (31, -60, 1), (4, -93 + ck * .6), (0, -95 + ck * .6, 1), (4, -99 + ck)), WOOD, 3, -.06, .2)
    B = C((40, -96), (40, -105), (10, -105 + ck * .5), (-26, -104 + ck), (-31, -102 + ck, 1), (-28, -100 + ck, 1), (-32, -97.6 + ck, 1), (-24, -95 + ck), (10, -96 + ck * .5)); f.form([q[:2] for q in B], WOOD, 4, .06, .3, soft=False)
    for a, b, y in ((-22, 4, -101.4), (8, 36, -99), (-14, 20, -97.6)): f.stroke(C((a, y + ck * (1 if a < 0 else .5)), ((a + b) / 2, y - .6 + ck * .7), (b, y + .4 + ck * .3)), WOOD[1], .6)
    for x, y in ((30.6, -100.4), (30, -92)): q = C((x, y))[0]; f.orb(q[0], q[1], 1.6, 1.6, SKIN, .3)
    for x, l in ((14, 5), (17, 8), (20, 4), (-24, 5), (-21, 3)): f.form(C((x - 1.6, -96.4 + ck * .6), (x + 1.6, -96.4 + ck * .6), (x + .4, -96 + l, 1)), MOSS, 2, .1, line=MOSS[0])
def idle(i):
    t, b, l, l2, l3 = sway(i); a = {13: .4, 14: .8, 15: 1., 16: .9, 17: .55, 18: .2}.get(i, 0.)           # he swings like a bell with no hurry, and licks a fang while he looks you over
    return figure(sw=.055 * l, snug=.9 * b, hd=(-1 + .4 * l2 - .8 * a, -31 - .5 * b, .04 * l2 - .16 * a), eyes={5: .4, 6: .04, 7: .5}.get(i, .62 + .25 * a), brow=.35 + .5 * a, ears=.16 * l3 + (.7 if i in (9, 10) else 0), lick=a, ft=((-5, 38), (5, 38)), creak=.4 * l2)
AT = steps(BASE, None, dict(sw=.10, snug=-1.5, hd=(-2, -31, -.12), eyes=1., brow=.7, jaw=.3, creak=.6), dict(wrap=0, sw=.24, jaw=.6, w1=((18, -30), (34, -36), (40, -16), (28, 8)), w2=((-18, -30), (-32, -38), (-40, -18), (-26, 6)), creak=1.), dict(sw=.42, jaw=.9, hd=(-3, -31, -.2), brow=1., w1=((26, -36), (50, -38), (54, -10), (34, 14)), w2=((-26, -36), (-46, -42), (-50, -14), (-30, 10)), creak=1.6, ears=.4),
    dict(o=(-40., -78.), sy=1., rot=-.62, grip=0., jaw=1.2, hd=(-3, -31, .15), eyes=1.1, w1=((26, -24), (54, -40), (62, -14), (38, 10)), w2=((8, -44), (10, -78), (36, -70), (32, -36)), ft=((2, 34), (11, 36)), creak=-1.6, ears=1.), dict(o=(-66., -58.), rot=-.90, jaw=.45, hd=(-3, -31, .34), eyes=.9, brow=1.2, w1=((30, -14), (60, -22), (62, 4), (36, 20)), w2=((18, -44), (36, -76), (56, -58), (40, -28)), ft=((4, 33), (13, 32)), creak=1., ears=.7), dict(o=(-65., -57.), eyes=0., jaw=.3, w1=((28, -20), (56, -36), (62, -10), (38, 12)), w2=((20, -40), (42, -70), (58, -50), (40, -24)), kiss=(-124, -86, 1.25), creak=-.6, ears=.3),
    dict(o=(-42., -74.), rot=-.20, hd=(-1, -31, .1), eyes=.6, brow=.2, jaw=.1, w1=((24, -4), (46, 14), (34, 28), (20, 24)), w2=((-18, -6), (-38, 12), (-28, 26), (-14, 22)), ft=((-3, 36), (6, 35)), kiss=None, creak=0., lick=.8, ears=0.), dict(o=None, sy=-1., grip=1., sw=-.26, hd=(-1, -31, .14), ft=BASE['ft'], eyes=.5, w1=((20, -28), (38, -30), (40, -8), (26, 12)), w2=((-18, -30), (-34, -34), (-38, -12), (-24, 8)), creak=2.2, lick=1.), dict(wrap=1, sw=-.10, snug=-1.2, hd=(-1, -31, .06), eyes=.6, lick=.4, creak=.8))
def attack(i):
    f = idle(0) if i == 0 else figure(**AT[i]); s, l = f.solid.copy(), f.lit.copy()
    if i == 4: [sweep(f, CX - 24, GROUND - 66, 62 - 7 * k, 5.9, 4.3, 3.2, .7, HOLY) for k in range(3)]
    if i == 5: f.glow(blast(CX - 118, GROUND - 60, 13, .62, 3, 1.), EYE)
    f.lit = np.where(s, l, f.lit); return f
CT = steps(BASE, None, dict(sw=-.06, snug=1., hide=.12, hd=(-1, -30, .05), eyes=.5), dict(sw=-.16, snug=2., hide=.32, hd=(-1, -29, .08), eyes=.35, ears=.4), dict(sw=.04, hide=.52, eyes=.6, brow=.6, ears=0., halo=.35), dict(sw=.26, eyes=.95, halo=.7, creak=.8), dict(sw=.38, halo=1., creak=1.4, hide=.56), dict(sw=.14, halo=1., creak=.4), dict(sw=-.18, halo=1., creak=.8), dict(sw=-.30, halo=.8, creak=1.2, hide=.5), dict(sw=-.10, halo=.45, eyes=.7, hide=.36, creak=.2, brow=.2), dict(sw=.06, halo=0., eyes=.62, hide=.14, snug=.8, brow=.35, hd=(-1, -31, 0.), creak=0.), None)
def cast(i):
    if i in (0, 11): return idle(0)
    f = figure(**CT[i])
    if 4 <= i <= 8: a = CT[i]['sw']; x, y = CX - 9 + 97 * math.sin(a), GROUND - 97 + 92 * math.cos(a); s, l = f.solid.copy(), f.lit.copy(); sparks(f, [(x + (22 + 7 * (j % 3)) * math.cos(j * .74 + i * .5), y - 24 + (18 + 6 * (j % 2)) * math.sin(j * .74 + i * .5), 1.2 if (j + i) % 3 == 0 else .8) for j in range(9)], HOLY); f.lit = np.where(s, l, f.lit)
    return f
HT = steps(BASE, dict(wrap=0, sw=.40, hd=(1, -31, .45), jaw=1.1, eyes=1.1, brow=-.9, ears=1., w1=((22, -34), (42, -48), (50, -24), (32, 4)), w2=((-22, -30), (-46, -30), (-44, -6), (-24, 12)), creak=2.4), dict(sw=.56, hd=(2, -31, .6), eyes=.15, w1=((24, -38), (40, -58), (52, -34), (34, 0)), w2=((-24, -26), (-48, -20), (-42, 4), (-22, 16)), creak=-1.5), dict(sw=.26, hd=(0, -31, .2), jaw=.6, eyes=.5, ears=.6, w1=((20, -30), (38, -32), (40, -10), (26, 10)), w2=((-18, -30), (-34, -36), (-38, -14), (-24, 8)), creak=1.6), dict(wrap=1, sw=-.18, snug=-1.5, hd=(-1, -31, -.08), jaw=.2, eyes=.6, brow=.9, ears=.3, creak=.6), dict(sw=.10, snug=1., jaw=0., brow=.8, creak=-.4), dict(sw=-.04, snug=.4, brow=.4, ears=.1, creak=.1), None)
def hurt(i): return idle(0) if i == 6 else figure(**HT[i])
DT = steps(BASE, dict(HT[0]), dict(HT[1]), dict(HT[2], eyes=1.), dict(new=1, sw=-.14, snug=-1., eyes=.7, brow=-.8, jaw=.4, creak=1.), dict(sw=.06, snug=1., eyes=.4, jaw=.1, hd=(-1, -31, .1)), dict(o=(-8., -58.), rot=-.05, grip=0., ft=((-6, 33), (5, 36)), eyes=.9, jaw=.7, creak=-2.), dict(o=(-10., -46.), rot=.05, snug=2., ears=1.6, eyes=.2, jaw=.2, hd=(-1, -28, .1), ft=((-4, 36), (6, 37)), creak=1.6), dict(o=(-10., -40.), rot=.36, ears=1.4, eyes=.1, jaw=0., creak=-.8, hd=(-1, -30, .1)), dict(o=(-4., -25.), rot=1.05, ears=.8, creak=.4), dict(o=(-2., -17.), rot=1.52, ears=.2, eyes=.05, hd=(-1, -31, .0), snug=0., creak=0.), dict(eyes=0., lick=.7, o=(-2., -16.), snug=-.6))
def death(i):
    f = figure(**DT[min(i, len(DT) - 1)])
    if i in (6, 9): dust(f, CX - 14, GROUND - 1, 8, 18 if i == 6 else 40, .8, 4)
    f.gone = {11: .10, 12: .27, 13: .47, 14: .68, 15: .90, 16: 9}.get(i, 0); return f
CLIPS = dict(idle=(idle, 24), attack=(attack, 10), cast=(cast, 12), hurt=(hurt, 7), death=(death, 17)); STRIKES = dict(attack=[5]); VOICE, LIGHT, BITS = 'bat', HOLY, SKIN
