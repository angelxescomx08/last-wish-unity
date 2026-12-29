"""Madre de las Brasas: she has been sitting on that nest for four hundred years and she is not going to get up for you. Until she does."""
import kit; CANVAS = (448, 222, 296, 196); kit.canvas(*CANVAS)
from kit import *
GOLD = ramp('3c1636', '8c3f38', 'd4882a', 'f5c63a', 'ffea86', 'fffbdc'); PLUM = ramp('120720', '2c1344', '50287a', '8a5ab8'); GILL = ramp('460828', '9c1546', 'ec4470', 'ffa898'); BELLY = ramp('7a3440', 'd08a5c', 'f8cc90', 'fff2cc'); COAL = ramp('0c0914', '211a2e', '3d3450', '6a5e80'); ASH = ramp('1e1a2a', '423c50', '6e687c', '9c96a6', 'cac6cc'); CLAW = ramp('5a4a58', 'c8b8a8', 'fff8e8')
HEAT = ramp('7a1406', 'e04a14', 'ff9e2c', 'ffe676', 'fffce8')
PALETTE = GOLD + PLUM + GILL + BELLY + COAL + ASH + CLAW
#  sp, w: her body from the rump to the nape, and how thick; head: where the nape holds it, its turn; jaw; e1, h1: elbow and hand of the near arm, e2, h2 the far one; sp1, sp2: how open their claws are; g: the gills (three near, two far): where the middle and the tip of each fall from its root; tail: from the rump, round the nest; hot: how far the fire is up; eggs: how they shine; kids: (x, y, turn, who faces) of her three; ash: how cold she is
GILLS = (((8., -13.), (9., -27.)), ((17., -9.), (29., -19.)), ((18., 1.), (34., 1.)), ((-5., -12.), (-13., -24.)), ((2., -12.), (1., -25.)))
TAIL = ((30., -24.), (53., -14.), (45., -4.), (12., -4.), (-22., -5.), (-54., -8.), (-70., -20.), (-66., -37.))
BASE = dict(sp=((18., -28.), (13., -45.), (3., -62.), (-7., -73.)), w=(24., 23.5, 18.5, 13.), head=(-14., -78., 0.), jaw=.0, eyes=.85, brow=.3, e1=(1., -37.), h1=(-19., -33.), sp1=.3, a1=.35, e2=(-35., -56.), h2=(-52., -47.), sp2=.6, a2=-.2, g=GILLS, tail=TAIL, hot=.15, eggs=.5, kids=((37., -17., .1, 1), (27., -65., -1.0, 1), (-49., -33., .1, 1)), ash=0., t=0., nest=1., hatch=0., haunch=(0., 0.), fire=1., blink=0.)
def figure(**kw):
    p = dict(BASE); p.update(kw); f = Fig(); G = lambda q: (CX + q[0], min(GROUND + .5, GROUND + q[1])) + tuple(q[2:]); P = lambda *L: [G(q) for q in L]; t = p['t']; hot = p['hot']
    S = P(*p['sp']); W_ = p['w']; hx_, hy_, r = p['head']; hx_, hy_ = CX + hx_, GROUND + hy_; k = 1.2; c, s = math.cos(r), math.sin(r); K = lambda *L: [(hx_ + (q[0] * c - q[1] * s) * k, hy_ + (q[0] * s + q[1] * c) * k) + tuple(q[2:]) for q in L]
    def blot(m, x, y, rx, ry, seed, v):                               # the black of her skin, with the edge of a burn
        a = np.arctan2(Y - y, X - x); d = np.hypot((X - x) / rx, (Y - y) / ry) / (1 + .22 * np.sin(a * 3 + seed) + .12 * np.sin(a * 5 + seed * 2.3)); z = m & (d < 1); f.ink(z, PLUM, v - .08, .4); return z
    def plume(root, mid, end, wd, lo, n=9):                           # a gill: a stalk, its feathers, and a flame where the feathers end
        b = K(root)[0]; L = [b, (b[0] + mid[0], b[1] + mid[1]), (b[0] + end[0], b[1] + end[1])]; up, dn = [], []
        for i in range(n):
            u = .16 + .84 * i / (n - 1); q, q2 = curve(L, u), curve(L, min(1, u + .03)) if u < .97 else curve(L, u); q0 = curve(L, u - .03); a = math.atan2(q2[1] - q0[1], q2[0] - q0[0]); w = wd * math.sin(math.pi * (.12 + .84 * u)) ** .7 * (1.25 if i % 2 else .62); up.append((q[0] + math.sin(a) * w + math.cos(a) * w * .5, q[1] - math.cos(a) * w + math.sin(a) * w * .5)); dn.append((q[0] - math.sin(a) * w + math.cos(a) * w * .5, q[1] + math.cos(a) * w + math.sin(a) * w * .5))
        m = f.form([b] + up + [L[-1]] + dn[::-1], GILL, 5, lo + .04, soft=False)
        for i in range(1, n, 2): q = curve(L, .10 + .80 * i / (n - 1)); f.stroke([q, up[i]], GILL[1], .5, m, 14); f.stroke([q, dn[i]], GILL[0], .5, m, 14)
        f.limb(L, (3., 2.4, 1.2), GILL, lo + .16, n=30); e = L[-1]; h = (11 + 9 * hot) * p['fire']
        if h > 1: f.glow(tongue(e[0], e[1] + 3, h * (.85 + .2 * math.sin(tau * 2 * t + e[0])), 3.6 + 1.6 * hot, 2.4 * math.sin(tau * 2 * t + e[0] * .3) + (e[0] - b[0]) * .10, t * 3 + e[0] * .1) * (~f.solid), HEAT)
    def hand(q, a, sp, lo):                                           # four fingers of an amphibian and four nails of coal
        for n in range(4):
            u = a + (n - 1.5) * (.26 + .26 * sp); l = 12.5 - 1.4 * abs(n - 1.4); m = (q[0] - l * .55 * math.cos(u), q[1] - l * .55 * math.sin(u) - 1.6 * sp); e = (q[0] - l * math.cos(u + .2 * sp), min(GROUND, q[1] - l * math.sin(u + .2 * sp))); f.limb([q, m, e], (3.2, 2.7, 2.1), GOLD, lo + .04, n=16); f.limb([e, (e[0] - 5.4 * math.cos(u - .5), min(GROUND, e[1] - 5.4 * math.sin(u - .5) + 1.4))], (2., .4), PLUM, .16, n=10)
        f.orb(q[0], q[1], 5.2, 4.8, GOLD, lo + .06)
    def arm(a, e, h, ang, sp, lo):
        a, e, h = G(a) if len(a) == 2 and abs(a[0]) < 300 and a[1] < 0 else a, G(e), G(h); L = [a, ((a[0] + e[0]) / 2, (a[1] + e[1]) / 2), e, ((e[0] + h[0]) / 2, (e[1] + h[1]) / 2), h]; wd = (9.6, 8.6, 6.8, 6.4, 4.4); m, v, q, d = tube(L, wd, 44); f.part(m, GOLD, v + lo + .10 * (noise(X * .3, Y * .3, 4) - .5))
        for u, rx, ry in ((.22, 6, 5), (.60, 4.6, 5.4), (.86, 3, 2.6)): z = curve(L, u); blot(m, z[0] + 2, z[1] - 1.5, rx, ry, u * 9, v + lo)
        hand(h, ang, sp, lo)
    def kid(x, y, a, d):                                              # one of hers: all eyes and appetite
        o = G((x, y)); ca, sa = math.cos(a), math.sin(a); Z = lambda *L: [(o[0] + (u * ca - v * sa) * d, o[1] + u * sa + v * ca) + tuple(z) for u, v, *z in L]
        f.limb(Z((3, 0), (8, 1.4), (13, .6), (17, -3)), (2.8, 2.9, 1.9, .7), GILL, .06, n=24); [f.limb(Z((u, 2), (u - 1.6, 5)), (1.3, 1.), GILL, -.05, n=8) for u in (5, 10)]
        for u, v in ((3.6, -4.6), (6, -2.4), (6, .6)): f.limb(Z((2.4, -1.4), (u, v)), (1.3, .8), GOLD, .1, n=8)
        f.orb(*Z((-1, -1))[0], 5., 4., GILL, .14)
        for u in (-3.4, 1.): q = Z((u, -2.))[0]; f.flat(np.hypot(X - q[0], Y - q[1]) < 1.7, GOLD[5]); f.flat((np.abs(X - q[0] + .4) < .9) & (np.abs(Y - q[1]) < .9), PLUM[0])
        f.stroke(Z((-4, 1), (-1.4, 1.8), (1.4, .6)), PLUM[1], .5)
    # behind her: the far gills, the far arm
    root = ((-2, -10), (0, -6), (0, -1), (-15, -15), (-9, -16))
    for n in (3, 4): plume(root[n], *p['g'][n], 5.6, -.16)
    if p['sp2'] is not None: arm((S[2][0] - 9, S[2][1] + 3), p['e2'], p['h2'], p['a2'], p['sp2'], -.16)
    T = P(*p['tail']); tw = (13., 11.4, 9., 8., 7.4, 6., 4.2, 1.6); n0 = 80
    def tail(front):
        q = np.linspace(0, 1, 60); C = curve(T, q); wd = np.interp(q, np.linspace(0, 1, 8), tw); m, v, u, d = tube(T, tw, n0); z = (u > .20) if front else (u <= .24); fin = []
        if front:                                                     # its crest burns lower than the gills, but it burns
            for i in range(38, 60): a = math.atan2(C[min(59, i + 1)][1] - C[i - 1][1], C[min(59, i + 1)][0] - C[i - 1][0]); h = wd[i] + (2.2 + 7. * math.sin(math.pi * (i - 38) / 22) ** .8) * (1 if i % 3 else .55); fin.append((C[i][0] - math.sin(a) * h, C[i][1] + math.cos(a) * h))
            f.form([tuple(C[38])] + fin + [tuple(C[59])] + [tuple(C[i]) for i in range(58, 39, -4)], GILL, 5, .02, soft=False)
        f.part(m & z, GOLD, v + .02 + .10 * (noise(X * .3, Y * .3, 4) - .5)); f.ink(m & z & (d > .55) & (((Y - np.interp(u, q, C[:, 1])) > 0)), BELLY, v + .1, .5)
        for a, rx, ry, sd in ((.12, 9, 7, 1), (.30, 8, 5, 2), (.44, 9, 4.6, 3), (.57, 7, 4.4, 4), (.70, 7, 4, 5), (.82, 4, 4, 6), (.92, 3, 4, 7)): o = curve(T, a); blot(m & z, o[0], o[1] - 2, rx, ry, sd, v)
        if front: e = T[-1]; h = (12 + 8 * hot) * p['fire']; h > 1 and f.glow(tongue(e[0], e[1] + 4, h, 4.2, 3 * math.sin(tau * 2 * t), t * 3) * (~f.solid), HEAT)
    tail(0)
    ne = p['nest']; bed = lambda L, lo, sd: [(f.form([(CX + x + rr * 1.15 * math.cos(a) * (1 + .2 * math.sin(a * 3 + x + sd)), min(GROUND + .5, GROUND + y + rr * .85 * math.sin(a) * (1 + .2 * math.cos(a * 2 + x)))) for a in (0, .9, 1.8, 2.7, 3.6, 4.5, 5.4)], COAL, 4, lo, .2, line=COAL[0])) for x, y, rr in L]
    bed(((-36, -15, 9), (-20, -19, 8), (50, -16, 10), (38, -22, 9)), -.10, 0)
    # her body: one great sack of heat
    m, v, u, d = tube(S, W_, 60); f.part(m, GOLD, v + .03 + .12 * (noise(X * .28, Y * .28, 4) - .5)); H_ = (G((p['sp'][0][0] + 5 + p['haunch'][0], p['sp'][0][1] + 3 + p['haunch'][1])))
    for a, sx, rx, ry, sd in ((.18, .55, 11, 9, 1), (.36, .72, 9, 10, 2), (.50, .22, 8, 8, 3), (.62, .74, 7, 8, 4), (.78, .35, 8, 6, 5), (.30, .05, 6, 6, 6), (.92, .8, 5, 6, 7)):
        o = curve(S, a); o2 = curve(S, a + .03); an = math.atan2(o2[1] - o[1], o2[0] - o[0]); wd = np.interp(a, (0, .33, .66, 1), W_) * sx; blot(m, o[0] - math.sin(an) * wd, o[1] + math.cos(an) * wd, rx, ry, sd, v)
    C = [curve(S, a) for a in np.linspace(.02, 1, 9)]; edge = []; inner = []
    for i, a in enumerate(np.linspace(.02, 1, 9)): o2, o1 = curve(S, min(1, a + .02)), curve(S, max(0, a - .02)); an = math.atan2(o2[1] - o1[1], o2[0] - o1[0]); wd = np.interp(a, (0, .33, .66, 1), W_); edge.append((C[i][0] + math.sin(an) * wd * 1.0, C[i][1] - math.cos(an) * wd * 1.0)); inner.append((C[i][0] + math.sin(an) * wd * .12, C[i][1] - math.cos(an) * wd * .12))
    bm = ring(edge + inner[::-1]) & m; f.part(bm, BELLY, v + .10, line=GOLD[1])
    for i in range(1, 8): f.stroke([edge[i], ((edge[i][0] + inner[i][0]) / 2, (edge[i][1] + inner[i][1]) / 2 + 2.4), inner[i]], BELLY[0], .8, bm, 24)
    if hot > .05:                                                    # what she keeps inside shows between the folds
        o = curve(S, .52); q = np.clip(1.1 - np.hypot((X - o[0] + 8) / (15 + 16 * hot), (Y - o[1]) / (20 + 24 * hot)), 0, 1) * min(1.25, .2 + 1.05 * hot); fold = np.zeros((H, W), bool)
        for i in range(1, 8): fold |= tube([edge[i], ((edge[i][0] + inner[i][0]) / 2, (edge[i][1] + inner[i][1]) / 2 + 2.4), inner[i]], (1.5, 1.5), 24)[0]
        f.glow(np.where(bm & (fold & (q > .14) | (q > .62)), np.maximum(.27, q * (1.1 if hot > .4 else 1.3)), 0), HEAT)
    # haunch and foot
    fo = (CX + p['sp'][0][0] - 22 + p['haunch'][0], GROUND - 17 + p['haunch'][1] * .4); m2 = f.form([(H_[0] - 14, H_[1] - 10), (H_[0] - 2, H_[1] - 17), (H_[0] + 13, H_[1] - 11), (H_[0] + 18, H_[1] + 4), (H_[0] + 8, H_[1] + 14), (H_[0] - 10, H_[1] + 14), (fo[0] - 3, fo[1] + 5), (fo[0] - 2, fo[1] - 3), (H_[0] - 14, H_[1] + 1)], GOLD, 10, .07, .10); vv = relief(m2, 10); blot(m2, H_[0] + 5, H_[1] - 5, 8, 7, 2, vv); blot(m2, H_[0] - 7, H_[1] + 5, 5, 4, 5, vv); blot(m2, H_[0] + 11, H_[1] + 7, 5, 4, 8, vv)
    for n in range(3): e = (fo[0] - 11 + 2 * n, fo[1] - 1 + 4 * n); f.limb([(fo[0], fo[1] + 1.4 * n), e], (3., 2.2), GOLD, .08, n=12); f.limb([e, (e[0] - 4.4, e[1] + 1.6)], (1.9, .4), PLUM, .16, n=8)
    # the nest: coals, and what they are for
    if ne:
        EG = ((-32, -27, 7.8, 9.4), (-15, -24, 8, 9.8), (-47, -20, 7, 8.6), (2, -18, 6.8, 8))
        for n, (x, y, rx, ry) in enumerate(EG):
            o = (CX + x, GROUND + y); w = .6 * math.sin(tau * t * 2 + n * 2) * p['eggs']; a, _, _ = f.orb(o[0] + w, o[1], rx, ry, BELLY, .02, -.2 + .1 * n + w * .06); h_ = np.clip(1.15 - np.hypot((X - o[0] - w - .8) / (rx * .98), (Y - o[1] - 1) / (ry * .98)), 0, 1) * (.35 + .75 * p['eggs']); f.glow(np.where(a & (h_ > .16), h_, 0), HEAT)
            if p['eggs'] > .1: q = np.hypot((X - o[0] - w - 1) / 2.6, (Y - o[1] - 2) / 2.2) < 1; f.flat(q | (np.hypot((X - o[0] - w + 1.6) / 1.8, (Y - o[1] + .6) / 1.6) < 1), GILL[0])
            if n == 0 and p['hatch']: f.stroke([(o[0] - 7, o[1] - 2), (o[0] - 3, o[1] - 4.4), (o[0], o[1] - 1.6), (o[0] + 3, o[1] - 4.4), (o[0] + 7, o[1] - 2)], PLUM[0], .8); p['hatch'] > 1 and not p['ash'] and kid(x + 1, y - 10, 0., 1)
        bed(((-59, -8, 8), (-46, -11, 7), (-34, -13, 8), (-20, -12, 7.4), (-7, -12, 8), (7, -12, 7.4), (21, -12, 9), (38, -12, 9), (55, -9, 8)), .04, 1); g = f.solid & (f.rgb == np.array(COAL[0], np.uint8)).all(-1) & (Y > GROUND - 25) & (np.abs(X - CX) < 62) & (noise(X * .09 + t * 2.0 * 0, Y * .12, 8) > .42); f.glow(np.where(g, .32 + .4 * p['eggs'] * noise(X * .2, Y * .2 + 3 * math.sin(tau * t), 12), 0), HEAT)
    near = lambda: arm((S[2][0] + 3, S[2][1] + 7), p['e1'], p['h1'], p['a1'], p['sp1'], .06)
    kids = [q for q in p['kids'] if q]; ash = p['ash'] > 0; ash or len(kids) > 1 and kid(*kids[1])
    # head
    j = p['jaw'] * 13; f.limb([S[-1], ((S[-1][0] + hx_) / 2, (S[-1][1] + hy_) / 2), (hx_ - 4 * c, hy_ - 4 * s)], (W_[3], W_[3] * .98, 14), GOLD, .0, n=16)
    for n in (2, 1, 0): plume(root[n], *p['g'][n], 6.8, .02)
    ash or len(kids) > 2 and kid(*kids[2])
    if j > 1:
        f.form(K((-35, 2), (-34, 7 + j * 1.05), (-25, 11 + j * 1.05), (-10, 10 + j * .7), (4, 5), (0, -2)), BELLY, 6, .02); mo = ring(K((-33, 1), (-31.6, 6 + j * .96), (-22, 7.6 + j * .96), (-8, 5 + j * .6), (0, 1))); f.flat(mo, GILL[0]); f.form(K((-26, 6 + j * .9), (-24, 2 + j * .72), (-14, 2 + j * .5), (-5, 3), (-9, 6 + j * .5)), GILL, 3, .1, cut=mo)
        if hot > .35: o = K((-10, 3 + j * .3))[0]; f.glow(np.where(mo, np.clip(1.15 - np.hypot((X - o[0]) / (12 + 16 * hot), (Y - o[1]) / (5 + 10 * hot)), 0, 1) * min(1.2, hot * 1.3), 0), HEAT)
        f.teeth(K((-32, 6 + j * .95))[0], K((-6, 5 + j * .62))[0], 7, -2.6, CLAW, .9)
    else: f.form(K((-37, 0), (-35.6, 5), (-26, 9.4), (-10, 9.6), (3, 6), (3, -2)), BELLY, 6, .04)
    h = f.form(K((3, 3), (6, -6), (1, -14), (-8, -18), (-20, -17), (-31, -12.4), (-38.4, -6), (-39.6, -1), (-36, 2), (-24, 1), (-10, 2.4)), GOLD, 9, .06, .10); vh = relief(h, 9)
    o = K((-3, -8))[0]; blot(h, o[0], o[1], 8, 7, 3, vh); o = K((-13.6, -13))[0]; blot(h, o[0], o[1], 9.5, 7.6, 1, vh); o = K((-26.6, -12))[0]; blot(h, o[0], o[1], 6.6, 5.6, 5, vh); o = K((-20, -3.4))[0]; blot(h, o[0], o[1], 3.4, 2.4, 6, vh); o = K((-9, -1.4))[0]; blot(h, o[0], o[1], 3, 2, 7, vh)
    if j > 1: f.teeth(K((-36, 1.4))[0], K((-6, 1.8))[0], 9, 3.4, CLAW, .95)
    else:
        f.stroke(K((-38.6, .6), (-28, 2.6), (-14, 3.4), (-3, .6), (1, -3.4)), PLUM[0], 1.); [f.slab(K((x, 1.6), (x + 3, 1.8), (x + 1.4, 6)), CLAW, .9) for x in (-33, -24, -13)]
    q = K((-36.4, -5.6))[0]; f.flat(np.hypot(X - q[0], Y - q[1]) < 1.1, PLUM[0]); f.stroke(K((-34, -8), (-31, -5), (-32, -2)), GOLD[2], .6, h)
    for e, w, sl in ((-27, 5., .55), (-13.4, 6.2, -.45)):
        q = K((e, -13.4))[0]; f.orb(q[0], q[1], w + 1.8, w + .9, PLUM, .10); o_ = p['eyes']; f.stroke(K((e - w * .8, -13), (e, -11.4), (e + w * .8, -13)), PLUM[0], .8) if o_ < .06 else f.eye(q[0], q[1], w, w * .86, HEAT, o_, sl * (1 + .4 * p['brow']) + r * .8, PLUM[0], look=(-1.4, .6)); f.flat((np.abs(X - q[0] + 1.6) < 1.1) & (np.abs(Y - q[1] - .4) < w * .62 * o_) & (o_ > .25), PLUM[0])
        b = 2.2 * p['brow']; z = 1 if e < -20 else -1; f.form(K((e - 6 * z, -18.6 - b * .3), (e, -19.6), (e + 5.6 * z, -16 + b), (e + 5 * z, -13.6 + b), (e, -16.6 + b * .4), (e - 5.6 * z, -15.6)), GOLD, 2, .16)
    near(); tail(1); ash or kids and kid(*kids[0])
    if p['ash']:                                                     # from the tail up, she goes the colour of what is left in the morning
        q = np.clip((GROUND - Y) / 120, 0, 1) * .75 + .35 * noise(X * .12, Y * .12, 15) < p['ash'] * 1.15
        for R in (GOLD, PLUM, GILL, BELLY, CLAW):
            for n, a in enumerate(R): f.rgb[q & f.solid & (f.rgb == np.array(a, np.uint8)).all(-1)] = ASH[min(4, int(n * 5 / len(R)) if R is not PLUM else max(0, n - 1))]
        for z in p['kids'] + ((((-31, -37, 0., 1),)) if p['hatch'] > 1 else ()): kid(*z)
    f.p = p; return f
def fan(t, amp=1., base=GILLS, dx=0., dy=0.): return tuple(((m[0] + dx * .4 + amp * .8 * math.sin(tau * (t - .1 * n)), m[1] + dy * .4), (e[0] + dx + amp * 2.4 * math.sin(tau * (t - .1 * n - .12)), e[1] + dy + amp * 1.6 * math.cos(tau * (t - .1 * n - .12)))) for n, (m, e) in enumerate(base))
def behind(f, draw):                                                # light at her back
    k, l, c = f.solid.copy(), f.lit.copy(), f.light.copy(); draw(); f.lit = np.where(k, l, f.lit); f.light[k] = c[k]
def idle(i):
    t, b, l, l2, l3 = sway(i); g = {9: .3, 10: .7, 11: 1., 12: 1., 13: 1., 14: 1., 15: .6, 16: .2}.get(i, 0.); u = .5 - .5 * math.cos(tau * t)          # she counts them; then she looks at you again
    return figure(t=t, sp=((18, -28), (13 - .3 * b, -45 - .5 * b), (3 - .2 * b, -62 - 1.1 * b), (-7 - .3 * l - 1.5 * g, -73 - 1.3 * b + 1.5 * g)), w=(24 + .3 * b, 23.5 + .8 * b, 18.5 + .8 * b, 13 + .2 * b), head=(-14 - .4 * l - 2.5 * g, -78 - 1.4 * b + 4 * g, .03 * l2 - .16 * g), g=fan(t), e1=(1, -37 - .5 * b), h1=(-19 - 1.5 * g, -33 + 1.5 * g), e2=(-35 - .6 * l, -56 - 1. * l), h2=(-52 - 1.4 * l2, -47 - 1.4 * l2), a2=-.2 + .06 * l3, sp2=.6 + .15 * l2, tail=TAIL[:6] + ((-70 + .8 * l2, -20 - .4 * l2), (-66 + 4 * l3, -37 - 1. * l2)),
        kids=((37 - 9 * u, -17 + .5 * abs(math.sin(tau * 3 * t)), .1, 1), (27 + 1.4 * math.sin(tau * t), -65 - 1. * b + 2.4 * math.sin(tau * t), -1.0, 1), (-49 + g, -33 + 1.6 * math.sin(tau * 2 * t) - 2 * g, .1 + .3 * g, 1)), hot=.15 + .06 * b, eggs=.5 + .12 * l2, eyes={18: .5, 19: .1, 20: .5}.get(i, .85 - .15 * g), brow=.3 - .5 * g)
BACK = (((13., -9.), (24., -20.)), ((19., -4.), (36., -8.)), ((18., 4.), (35., 9.)), ((2., -13.), (6., -27.)), ((9., -12.), (18., -25.)))          # swept back by the wind of her own leap
AT = steps(BASE, None, dict(sp=((19, -28), (16, -45), (9, -63), (2, -75)), head=(-4, -81, .10), e1=(16, -52), h1=(10, -66), sp1=.8, a1=.9, e2=(-28, -66), h2=(-42, -72), a2=.4, sp2=.9, brow=.7, hot=.2, g=fan(.2, 1.5), kids=((37, -17, .1, 1), (31, -64, -1., 1), (-48, -31, .1, 1)), t=.1), dict(sp=((20, -29), (20, -47), (16, -66), (10, -79)), head=(5, -86, .22), e1=(38, -78), h1=(42, -100), sp1=1.1, a1=1.6, e2=(-20, -80), h2=(-32, -96), a2=1.1, sp2=1.1, brow=1., jaw=.35, hot=.3, g=fan(.4, 1.5, dy=3), kids=((38, -17, .1, 1), (34, -66, -1., 1), (-47, -28, .1, 1)), tail=TAIL[:6] + ((-68, -17), (-76, -31)), t=.2), dict(sp=((21, -28), (23, -45), (20, -64), (15, -77)), head=(11, -84, .28), e1=(46, -84), h1=(54, -106), sp1=1.2, a1=1.8, e2=(-14, -84), h2=(-24, -104), a2=1.4, jaw=.6, eyes=1., brow=1.3, hot=.4, eggs=.6, kids=((39, -17, .1, 1), (37, -64, -1., 1), (-46, -25, .1, 1)), tail=TAIL[:6] + ((-65, -15), (-78, -25)), t=.3),
    dict(sp=((12, -32), (-2, -52), (-24, -70), (-40, -78)), w=(23, 21, 17.5, 13), head=(-48, -82, -.02), e1=(-26, -104), h1=(-50, -122), sp1=1.3, a1=.6, e2=(-62, -92), h2=(-88, -96), a2=.2, sp2=1.3, jaw=1., eyes=1.1, hot=.5, g=fan(.5, 1., BACK), haunch=(-4, -5), kids=((39, -17, .1, 1), (16, -68, -.8, 1), (-48, -28, .1, 1)), tail=TAIL[:5] + ((-52, -9), (-62, -24), (-50, -36)), t=.4), dict(sp=((6, -32), (-14, -47), (-40, -56), (-58, -62)), w=(22, 20, 17, 13), head=(-68, -67, .06), e1=(-74, -40), h1=(-112, -28), sp1=1.3, a1=-.25, e2=(-92, -58), h2=(-122, -52), a2=-.1, jaw=1.15, brow=1.5, hot=.55, haunch=(-9, -5), g=fan(.6, 1., BACK, 3, 2), kids=((38, -17, .1, 1), (-8, -67, -.3, 1), (-46, -26, .1, 1)), t=.5), dict(head=(-66, -65, .04), h1=(-106, -21), e1=(-72, -36), h2=(-112, -40), e2=(-88, -50), jaw=.8, g=fan(.7, 1.5, BACK), t=.6),
    dict(sp=((12, -30), (0, -46), (-20, -59), (-34, -68)), w=(23, 22, 18, 13), head=(-42, -73, 0), e1=(-28, -40), h1=(-58, -28), sp1=.8, a1=.1, e2=(-62, -56), h2=(-82, -48), sp2=.9, jaw=.4, eyes=.95, brow=.9, hot=.35, haunch=(-4, -2), g=fan(.8, 2., dx=3, dy=2), kids=((37, -17, .1, 1), (13, -66, -.7, 1), (-48, -29, .1, 1)), tail=TAIL[:6] + ((-68, -20), (-60, -38)), t=.7), dict(sp=((17, -29), (10, -45), (-4, -61), (-16, -72)), w=(24, 23, 18.5, 13), head=(-23, -77, .02), e1=(-7, -38), h1=(-30, -32), sp1=.4, a1=.3, e2=(-43, -56), h2=(-61, -48), sp2=.7, jaw=.1, brow=.5, hot=.22, haunch=(-1, 0), g=fan(.9, 1.5), kids=((37, -17, .1, 1), (21, -67, -.9, 1), (-49, -32, .1, 1)), t=.85), dict(sp=((18, -28), (13, -45), (2, -62), (-8, -73)), head=(-15, -78, 0), e1=(0, -37), h1=(-20, -33), h2=(-53, -47), e2=(-36, -56), sp1=.3, sp2=.6, jaw=0., hot=.16, haunch=(0, 0), brow=.35, eyes=.85, kids=BASE['kids'], g=fan(.95, 1.), tail=TAIL, t=.95))
def attack(i):
    f = idle(0) if i == 0 else figure(**AT[i])
    if i == 4: [sweep(f, CX - 28 - 4 * k, GROUND - 74, 62 - 8 * k, 5.4, 3.7, 4., .95 - .12 * k, HEAT) for k in range(3)]
    if i == 5:
        for k in range(3): sweep(f, CX - 74 - 5 * k, GROUND - 62 + 9 * k, 74 - 6 * k, 4.5, 2.62, 6.5, 1.1 - .08 * k, HEAT)
        sparks(f, [(CX - 140 + 22 * math.cos(a * 1.7), GROUND - 34 + 26 * math.sin(a * 2.3), 1.3 if a % 2 else .9) for a in range(12)], HEAT); dust(f, CX - 126, GROUND - 1, 7, 28, .9, 3)
    if i == 6:
        for k in range(3): sweep(f, CX - 74 - 5 * k, GROUND - 58 + 9 * k, 76 - 6 * k, 3.5, 2.4, 3.4, .55, HEAT)
        sparks(f, [(CX - 144 + 30 * math.cos(a * 1.7), GROUND - 26 + 24 * math.sin(a * 2.3), .9) for a in range(9)], HEAT)
    return f
WIDE = (((11., -14.), (19., -29.)), ((22., -7.), (39., -15.)), ((21., 5.), (39., 10.)), ((-9., -12.), (-22., -23.)), ((0., -15.), (-3., -30.)))
DUCK = ((37., -10., .1, 1), (32., -58., -1.2, 1), (-50., -21., .1, 1))
MT = steps(BASE, None, dict(sp=((18, -28), (15, -46), (7, -64), (-1, -76)), w=(24, 24.5, 20, 13.5), head=(-8, -83, .10), jaw=.25, brow=.6, hot=.3, eggs=.6, e1=(6, -42), h1=(-12, -36), e2=(-30, -60), h2=(-46, -54), g=fan(.1, 1.), t=.07), dict(sp=((19, -28), (18, -47), (13, -67), (6, -81)), w=(24.5, 26.5, 22.5, 14), head=(0, -89, .22), jaw=.5, brow=.9, hot=.5, eggs=.7, h2=(-42, -62), e2=(-25, -66), g=fan(.2, 1., WIDE), kids=((37, -14, .1, 1), (33, -66, -1., 1), (-50, -27, .1, 1)), t=.14), dict(sp=((20, -28), (20, -48), (17, -69), (11, -84)), w=(25, 29, 25.5, 15), head=(6, -93, .32), jaw=.55, hot=.8, eggs=.85, eyes=1., e1=(10, -44), h1=(-10, -36), e2=(-20, -72), h2=(-38, -72), sp2=1., g=fan(.3, 1.4, WIDE, 0, -2), kids=DUCK, t=.21), dict(w=(25.5, 31, 28, 16.5), sp=((20, -28), (21, -49), (20, -70), (15, -85)), head=(11, -94, .40), jaw=0., hot=1., eggs=1., brow=1.4, g=fan(.4, 1.6, WIDE, 2, -3), t=.28), dict(w=(25.5, 31.5, 29, 17.5), head=(12, -95, .43), hot=1.2, eggs=1.1, eyes=1.1, g=fan(.55, 2.4, WIDE, 2, -4), t=.35),
    dict(sp=((18, -29), (12, -48), (1, -66), (-10, -77)), w=(25, 28, 26, 17), head=(-16, -84, .12), jaw=.5, hot=1.15, g=fan(.6, 1., WIDE), e1=(-4, -40), h1=(-24, -32), e2=(-34, -62), h2=(-52, -58), t=.42), dict(sp=((15, -30), (3, -48), (-18, -62), (-34, -69)), w=(24, 25, 22, 15.5), head=(-43, -73, -.06), jaw=1.15, hot=1.1, eyes=1.15, brow=1.6, haunch=(-3, -2), e1=(-22, -40), h1=(-44, -30), sp1=.7, e2=(-54, -56), h2=(-70, -40), sp2=1., g=fan(.7, 1., BACK), kids=((37, -11, .1, 1), (12, -66, -.6, 1), (-54, -20, .1, 1)), t=.49), dict(sp=((14, -30), (1, -47), (-21, -60), (-38, -66)), w=(24, 24, 20.5, 14.5), head=(-48, -70, -.05), jaw=1.3, hot=1., g=fan(.8, 1.4, BACK, 4, 3), t=.56), dict(head=(-47, -69, -.02), hot=.85, w=(24, 23, 19.5, 14), g=fan(.95, 1.8, BACK, 4, 2), t=.63), dict(head=(-46, -69, .02), hot=.55, jaw=1.15, w=(23.5, 22, 18, 13), g=fan(1.1, 1.8, BACK, 2, 2), eggs=.7, t=.70),
    dict(sp=((16, -29), (5, -45), (-12, -58), (-25, -66)), w=(23.5, 21.5, 17, 12.5), head=(-34, -69, -.10), jaw=.5, hot=.1, fire=.3, eyes=.6, brow=.2, eggs=.4, haunch=(-1, 0), g=fan(.2, 1., GILLS, 3, 9), e1=(-10, -38), h1=(-32, -31), sp1=.3, e2=(-46, -52), h2=(-62, -42), kids=((37, -14, .1, 1), (18, -66, -.9, 1), (-51, -28, .1, 1)), t=.78), dict(sp=((18, -28), (11, -44), (-2, -59), (-13, -69)), w=(24, 22.5, 18, 13), head=(-21, -73, -.08), jaw=.15, hot=.05, fire=.4, g=fan(.4, 1., GILLS, 2, 6), e1=(-3, -37), h1=(-23, -32), e2=(-38, -54), h2=(-55, -45), haunch=(0, 0), kids=((37, -17, .1, 1), (24, -65, -1., 1), (-49, -32, .1, 1)), t=.86), dict(sp=((18, -28), (13, -45), (2, -61), (-8, -72)), w=BASE['w'], head=(-15, -77, -.02), jaw=0., hot=.1, fire=.8, eyes=.8, brow=.3, eggs=.5, e1=(1, -37), h1=(-19, -33), e2=(-35, -56), h2=(-52, -47), sp2=.6, g=fan(.7, 1., GILLS, 0, 2), kids=BASE['kids'], t=.94))
def heavy(i):
    f = idle(0) if i == 0 else figure(**MT[i]); p = f.p; hx_, hy_, r = p['head']; c, s = math.cos(r), math.sin(r); mo = lambda u, v: (CX + hx_ + (u * c - v * s) * 1.2, GROUND + hy_ + (u * s + v * c) * 1.2)
    if i in (1, 2, 3):                                               # all the heat of the floor goes in
        m = mo(-36, 4)
        def inn():
            for a in range(7): u = ((a * .39 + i * .31) % 1); g = 2.4 + a * .32; R = 58 * (1 - u) + 8; f.glow(tongue(m[0] + R * math.cos(g), m[1] - R * .8 * math.sin(g) + 6, 11 * (.4 + .6 * (1 - u)), 2.8, -8 * math.cos(g), i * .3) * (Y < GROUND), HEAT)
        behind(f, inn)
    if i in (4, 5):                                                  # and for a moment nothing is heard but the air burning round her
        def crown():
            for n in range(17): g = math.pi * (-.02 + 1.04 * n / 16); R = 72 + 6 * (n % 2) + 5 * (i - 4); x, y = CX + 12 + R * 1.02 * math.cos(g), GROUND - 52 - R * math.sin(g); f.glow(tongue(x, y + 12, (18 + 9 * (i - 4)) * (1.25 if n % 2 else .85), 5. + 1.6 * (i - 4), 7 * math.cos(g), i * .29 + n * .23, 9 * math.cos(g)) * (Y < GROUND - 1), HEAT)
            d = np.hypot((X - CX - 12) / 70, (Y - GROUND + 58) / 74); f.glow(np.where(~f.lit, np.clip(1 - np.abs(d - 1.) * (7.5 - 2 * (i - 4)) + .9 * (noise(X * .13, Y * .13 + i * 3, 9) - .5), 0, 1) * (.34 + .16 * (i - 4)), 0) * (Y < GROUND - 1), HEAT)
        behind(f, crown)
    if i in (7, 8, 9, 10):
        R, w, h, st = {7: (96, 17, 1.25, 0.), 8: (158, 34, 1.4, 0.), 9: (164, 38, 1.2, .06), 10: (158, 32, .85, .30)}[i]; m = mo(-28, 7 + 4 * p['jaw']); a = math.pi - .16 - r
        hot = np.maximum(jet(m[0], m[1], a, R, w, i * .23, st, h, .26), jet(m[0], m[1], a, R * .8, w * .5, i * .31 + 2, st, h * 1.25, .3)); low = Y > GROUND - 1; keep = f.solid & ((X > m[0]) | (np.hypot(X - m[0], Y - m[1]) < 11) & (Y < m[1] - 3)); f.glow(np.where(keep | low, 0, hot), HEAT)
        if i > 7: f.glow(np.where(f.solid, 0, blast(m[0] - R * .86, GROUND - 24, 38 + 5 * (i - 8), (1.15, .95, .55)[i - 8], i, .9)) * (Y < GROUND - 1), HEAT); dust(f, m[0] - R * .7, GROUND - 1, 10, 62, .8 + .1 * (i - 8), 3 + i, up=.8)
        sparks(f, [(m[0] - R * ((q * .37 + i * .21) % 1), m[1] + 10 - 34 * math.sin(q * 2.1 + i), 1.3 if q % 2 else .9) for q in range(12)], HEAT)
    if i in (11, 12): m = mo(-36, 0); f.smoke([(m[0] - 5 - 4 * a + 3 * math.sin(a * 1.4), m[1] - 9 * a - 8 * (i - 11), (5.4 - .6 * a) * (1 - .35 * (i - 11)), 1.) for a in range(6)], SMOKE, seed=i)
    return f
FOLD = (((13., -5.), (24., 5.)), ((17., 2.), (29., 14.)), ((12., 9.), (20., 24.)), ((-2., -10.), (10., -18.)), ((8., -10.), (20., -12.)))
CT = steps(BASE, None, dict(sp=((18, -28), (12, -44), (0, -60), (-12, -69)), head=(-20, -72, -.14), eyes=.7, brow=-.4, g=fan(.1, 1.), h1=(-22, -31), eggs=.6, t=.08), dict(sp=((18, -27), (11, -41), (-4, -54), (-18, -61)), head=(-27, -62, -.14), eyes=.55, g=fan(.2, 1., GILLS, 2, 8), e1=(-2, -34), h1=(-28, -31), e2=(-46, -48), h2=(-62, -38), a2=-.6, sp2=.3, eggs=.75, hot=.3, kids=((33, -17, .1, 1), (25, -58, -.9, 1), (-50, -31, .1, 1)), t=.17), dict(sp=((18, -26), (10, -38), (-7, -48), (-21, -54)), w=(24.5, 24, 19.5, 13.5), head=(-29, -55, -.08), eyes=.35, brow=0., g=fan(.3, .8, FOLD), e1=(8, -31), h1=(-11, -28), e2=(-50, -42), h2=(-66, -31), a2=-.9, eggs=.95, hot=.5, kids=((28, -17, .1, 1), (20, -52, -.7, 1), (-52, -30, .1, 1)), tail=TAIL[:5] + ((-56, -9), (-74, -20), (-72, -40)), t=.25), dict(eggs=1.1, hot=.7, w=(25, 25, 20.5, 14), g=fan(.42, 1., FOLD), t=.33), dict(eggs=1.25, hot=.85, eyes=.2, w=(25.2, 25.6, 21, 14), hatch=0., g=fan(.5, 1., FOLD), t=.42), dict(eggs=1.1, hot=.95, hatch=1., w=(25, 25, 20.5, 14), g=fan(.6, 1., FOLD), t=.5), dict(eggs=1.25, hot=1., hatch=1., eyes=.45, w=(25.2, 25.6, 21, 14), g=fan(.68, 1., FOLD), t=.58), dict(eggs=1.05, hot=.8, hatch=2., eyes=.8, brow=-.6, head=(-31, -57, -.10), g=fan(.76, 1., FOLD, 0, -3), t=.66),
    dict(sp=((18, -27), (11, -41), (-4, -54), (-18, -62)), w=BASE['w'], head=(-27, -66, -.12), eyes=.8, hatch=2., g=fan(.84, 1., GILLS, 2, 5), e1=(6, -34), h1=(-13, -30), e2=(-44, -50), h2=(-60, -40), a2=-.5, eggs=.8, hot=.5, kids=((31, -17, .1, 1), (25, -58, -.9, 1), (-50, -32, .1, 1)), tail=TAIL, t=.75), dict(sp=((18, -28), (13, -44), (1, -60), (-10, -71)), head=(-17, -75, -.05), hatch=0., brow=.2, eyes=.85, g=fan(.92, 1., GILLS, 0, 2), e1=(0, -36), h1=(-21, -33), e2=(-37, -55), h2=(-54, -46), a2=-.3, sp2=.5, eggs=.6, hot=.25, kids=((35, -17, .1, 1), (27, -63, -1., 1), (-49, -33, .1, 1)), t=.88), None)
def cast(i):
    if i in (0, 11): return idle(0)
    f = figure(**CT[i]); k = {4: .6, 5: .9, 6: 1., 7: 1., 8: .7}.get(i, 0.)
    if k:                                                            # the air over the nest boils
        def dome():
            d = np.hypot((X - CX + 4) / 84, (Y - GROUND + 20) / 78) + .09 * (noise(X * .09, Y * .09 + i * .7, 9) - .5)
            for n in range(3): u = (n / 3 + i * .17) % 1; f.glow(np.clip(1 - np.abs(d - .72 - .34 * u) * 21, 0, 1) * (.75 - .5 * u) * k * (Y < GROUND - 1), HEAT)
            for a in range(8): x = CX - 70 + 20 * a; u = (a * .37 + i * .19) % 1; f.glow(tongue(x, GROUND - 34 - 66 * u, 13 * (1 - .6 * u) * k, 3. * (1 - .5 * u), 3 * math.sin(a * 2 + i), i * .3 + a * .2), HEAT)
        behind(f, dome)
    if i == 8: sparks(f, [(CX - 14 + 20 * math.cos(a * 1.3), GROUND - 36 - 14 * abs(math.sin(a * 1.9)), 1.2) for a in range(6)], HEAT)
    return f
HT = steps(BASE, dict(sp=((20, -29), (20, -47), (16, -65), (12, -77)), head=(8, -85, .42), jaw=.9, eyes=1.1, brow=-1., e1=(18, -58), h1=(2, -74), sp1=1.2, a1=.8, e2=(-22, -76), h2=(-36, -90), a2=1., sp2=1.3, g=(((-3, -13), (-10, -26)), ((8, -13), (8, -29)), ((17, -8), (26, -21)), ((-14, -8), (-27, -14)), ((-9, -13), (-21, -24))), kids=((40, -24, .3, 1), (36, -92, -.4, 1), (-52, -38, .1, 1)), hot=.6, eggs=.8, t=.1), dict(sp=((23, -28), (27, -46), (27, -64), (25, -76)), head=(24, -84, .55), jaw=1., eyes=.2, e1=(28, -66), h1=(16, -88), e2=(-10, -80), h2=(-20, -98), kids=((43, -28, .6, 1), (44, -116, .8, 1), (-54, -40, .1, 1)), hot=.8, t=.2), dict(sp=((20, -28), (19, -45), (12, -62), (4, -73)), head=(-2, -80, .14), jaw=.4, eyes=.7, brow=0., g=fan(.3, 1.5, BACK), e1=(8, -46), h1=(-10, -46), sp1=.8, a1=.5, e2=(-28, -62), h2=(-44, -60), a2=.2, sp2=.9, kids=((40, -18, .1, 1), (42, -106, 1.6, 1), (-51, -34, .1, 1)), hot=.6, eggs=.7, t=.36), dict(sp=((18, -28), (13, -44), (1, -59), (-10, -69)), head=(-18, -73, -.04), jaw=.1, eyes=.95, brow=1.3, g=fan(.5, 1.5), e1=(2, -39), h1=(-17, -35), sp1=.4, a1=.35, e2=(-37, -54), h2=(-55, -44), a2=-.2, sp2=.7, kids=((38, -17, .1, 1), (34, -78, -.4, 1), (-50, -33, .1, 1)), hot=.45, t=.55), dict(sp=((18, -28), (13, -45), (2, -61), (-8, -72)), head=(-15, -77, -.01), jaw=0., brow=1., kids=((37, -17, .1, 1), (28, -64, -1., 1), (-49, -33, .1, 1)), e1=(1, -37), h1=(-19, -33), sp1=.3, e2=(-35, -56), h2=(-52, -47), sp2=.6, hot=.3, eggs=.55, g=fan(.8, 1.), t=.75), dict(brow=.6, hot=.2, head=(-14, -78, 0), t=.9), None)
def hurt(i): return idle(0) if i == 6 else figure(**HT[i])
LAST = ((30., -17., .1, 1), (18., -56., -.5, 1), (-52., -31., .1, 1))
DT = steps(BASE, dict(HT[0]), dict(HT[1]), dict(sp=((19, -29), (17, -47), (9, -66), (2, -79)), head=(-4, -87, .16), jaw=.8, eyes=1.2, brow=-1.2, g=fan(.2, 2., WIDE), e1=(12, -50), h1=(-4, -54), sp1=1.1, e2=(-28, -64), h2=(-46, -66), a2=.4, kids=((38, -17, .1, 1), (36, -76, -.6, 1), (-49, -33, .1, 1)), hot=.9, eggs=.8, fire=1.3, t=.3), dict(sp=((18, -28), (13, -45), (1, -60), (-11, -69)), head=(-19, -73, -.12), jaw=.35, eyes=.8, brow=-1., hot=.45, fire=.8, g=fan(.4, 1., GILLS, 2, 6), e1=(0, -37), h1=(-22, -33), sp1=.4, e2=(-40, -54), h2=(-58, -44), a2=-.4, sp2=.5, kids=((35, -17, .1, 1), (28, -64, -1., 1), (-49, -33, .1, 1)), t=.4),
    dict(sp=((18, -26), (11, -39), (-5, -50), (-20, -56)), head=(-28, -58, -.12), jaw=.1, eyes=.6, hot=.25, fire=.5, g=fan(.5, .8, FOLD), e1=(8, -31), h1=(-11, -28), e2=(-49, -43), h2=(-66, -32), a2=-.9, kids=LAST, tail=TAIL[:5] + ((-56, -9), (-74, -20), (-72, -40)), ash=.14, t=.5), dict(head=(-29, -54, -.08), sp=((18, -25), (10, -37), (-7, -47), (-21, -53)), jaw=0., eyes=.4, hot=.12, fire=.25, ash=.34, eggs=.9, t=.6), dict(ash=.56, eyes=.25, hot=.0, fire=.12, eggs=1., t=.7), dict(ash=.8, eyes=.12, fire=0., t=.8), dict(ash=1.05, eyes=0., hatch=1., t=.9), dict(ash=1.3, hatch=1., eggs=1., t=1.), dict(hatch=2., t=1.1), dict(hatch=2., t=1.2))
def death(i):
    f = figure(**DT[min(i, len(DT) - 1)])
    if 6 <= i <= 12:
        for x, y, sd in ((-8, -62, 1), (24, -52, 2), (-44, -52, 3)): f.smoke([(CX + x + (2 + a) * math.sin(a * .9 - i * .8 + sd), GROUND + y - 7 * a, (3.6 - .36 * a) * (1 if i < 10 else .7), .95) for a in range(7)], SMOKE, seed=sd)
    f.gone = {11: .10, 12: .27, 13: .47, 14: .68, 15: .90, 16: 9}.get(i, 0); return f
CLIPS = dict(idle=(idle, 24), attack=(attack, 10), heavy=(heavy, 14), cast=(cast, 12), hurt=(hurt, 7), death=(death, 17)); STRIKES = dict(attack=[5], heavy=[8]); VOICE, HEAVY_VOICE, LIGHT, BITS = 'salamander', 'frostdragon_breath', HEAT, GOLD
