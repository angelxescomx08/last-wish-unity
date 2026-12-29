"""El Obispo Enterrado: they buried him standing up so that he would go on saying Mass. He has not missed one. He goes through the floor like a ship."""
import kit; CANVAS = (384, 238, 228, 214); kit.canvas(*CANVAS)
from kit import *
COPE = ramp('1f0719', '4c0f33', '8c1d4d', 'c64068', 'f07f8e', 'ffc9bc'); LINEN = ramp('3b3049', '7d6d7b', 'b9aa9f', 'e6dabf', 'fffbec'); SKIN = ramp('171c2c', '3a4a4e', '667f74', '9cb394', 'd9e4ba'); GOLD = ramp('3e1c10', '8e5218', 'd8962c', 'ffd860', 'fff8c8'); EARTH = ramp('130b12', '301e1e', '5a392a', '8a5e3c', 'b98c5a'); SLAB = ramp('191b2a', '383e55', '626c82', '97a3b0', 'ced7d6')
NIGHT = ramp('0c3436', '1b867a', '5ce0b2', 'c9ffe2', 'ffffff')
PALETTE = COPE + LINEN + SKIN + GOLD + EARTH + SLAB
#  up: how much of him is out of the ground (0 as always, below that he goes under). e1, w1: elbow and wrist of the arm that blesses, g1: its gesture (bless, open, fist), a1: how the hand is turned. e2, w2: the arm of the crozier; cz: angle of the staff, and how much of it goes above and below the hand
#  book: how high the two of the choir hold it (0 under the ground), page: a leaf that turns. wick: how much each candle burns; dark: the light of the black mass. host: what he lifts, 0..1
BASE = dict(x=0., up=0., lean=0., sq=1., wide=1., head=(0., 0., 0.), mitre=0., jaw=.12, eyes=.8, brow=0., look=0., fin=0., low1=1, behind=0, dim=0, shut=0., e1=(-52., -46.), w1=(-55., -66.), g1='bless', a1=0., drag=0., e2=(51., -44.), w2=(56., -62.), cz=(-1.5, 76., 64.), front=0, lap=0., book=1., page=0., wick=(1., 1., 1., 1., 1.), dark=0., host=0., worm=0., rip=0., t=0., bits=(), choir=0., heap=6.)
def figure(**kw):
    p = dict(BASE); p.update(kw); f = Fig(); ln, sq, wd, up = p['lean'], p['sq'], p['wide'], p['up']; ox = CX + p['x']; t = p['t']
    def at(q): h = max(-.2, -q[1] / 150); return (ox + p['fin'] + q[0] * wd + ln * math.copysign(abs(h) ** 1.35, h), GROUND - up + q[1] * sq * .95 + .10 * abs(ln) * h * h) + tuple(q[2:])
    P = lambda *L: [at(q) for q in L]; G = lambda *L: [(ox + q[0], GROUND + q[1]) + tuple(q[2:]) for q in L]; LT = NIGHT if p['dark'] > .5 else FIRE
    def candle(x, y, h, k, j):                                    # a stub of a candle, its drips and its flame
        k = p['wick'][j]; f.form([(x - 2.8, y + .5), (x - 2.6, y - h + 1), (x - .6, y - h - 1), (x + 2.4, y - h + .6), (x + 2.8, y + .5)], LINEN, 2, .12); f.stroke([(x + 2.2, y - h + 1), (x + 2.6, y - h * .5)], LINEN[4], .8); f.form([(x - 5, y + 1), (x - 3, y - 2), (x + 3, y - 2), (x + 5, y + 1)], LINEN, 1.5, .02)
        f.stroke([(x, y - h - .5), (x + .3, y - h - 2.4)], EARTH[0], .6, np.ones((H, W), bool))
        if k > .05: f.glow(tongue(x + .2, y - h - 1.6, (9 + 2.4 * math.sin(tau * (t * 3 + j * .37))) * k, 2.9 * (.5 + .5 * k), 1.8 * math.sin(tau * (t * 2 + j * .3)) - .10 * p.get('wind', 0) * 30, t * 3 + j), LT)
        elif k > -.5: f.smoke([(x + 1.6 * math.sin(m * 1.3 + j + t * 9), y - h - 4 - m * 4.4, 2.1 - .3 * m, .9) for m in range(4)], seed=j)
    # the crozier: a shepherd's hook as big as he is
    def crozier():
        h = at(p['w2'] if p['host'] < .05 else BASE['w2']); a, hi, lo = p['cz'] if p['host'] < .05 else BASE['cz']; u = (math.cos(a), math.sin(a)); n = (u[1], -u[0]); Q = lambda i, j: (h[0] + u[0] * j + n[0] * i, h[1] + u[1] * j + n[1] * i)
        f.limb([Q(0, -lo), Q(0, 0), Q(0, hi - 28)], (2., 2.1, 2.1), GOLD, -.06, lambda q, d: .16 * (np.sin(q * 70) > .1), n=70)
        for j, r in ((hi - 34, 4.4), (hi - 27, 3.2)): z = Q(0, j); f.orb(z[0], z[1], r, r * .86, GOLD, .05)
        z = Q(0, hi - 34); f.flat(np.hypot(X - z[0], Y - z[1]) < 1.7, COPE[3])
        C = [Q(0, hi - 26), Q(1.4, hi - 14), Q(5.4 - 6, hi - 3), Q(11, hi + 3), Q(22, hi - 2), Q(27, hi - 12), Q(23, hi - 22), Q(14, hi - 22), Q(10.6, hi - 14), Q(15, hi - 9.6)]; C[2] = Q(3, hi - 4)
        for k in (.10, .22, .34, .46, .58): c, c2 = curve(C, k), curve(C, k + .02); b = math.atan2(c2[1] - c[1], c2[0] - c[0]) + (1.57 if u[1] * 1 < .3 else -1.57); s = 1
            # small leaves on the outside of the hook
        mid = Q(14, hi - 12)
        for k in (.12, .22, .32, .42, .52, .62):
            c = curve(C, k); d = math.hypot(c[0] - mid[0], c[1] - mid[1]) or 1; v = ((c[0] - mid[0]) / d, (c[1] - mid[1]) / d); f.form([(c[0] + v[0] * 2 - v[1] * 2.6, c[1] + v[1] * 2 + v[0] * 2.6), (c[0] + v[0] * 6.4, c[1] + v[1] * 6.4, 1), (c[0] + v[0] * 2 + v[1] * 2.6, c[1] + v[1] * 2 - v[0] * 2.6)], GOLD, 1.5, .02)
        f.limb(C, (2.6, 3., 3.3, 3.4, 3.3, 3., 2.7, 2.3, 1.9, 1.4), GOLD, .08, n=80); z = Q(15.6, hi - 11.4); f.orb(z[0], z[1], 3.1, 3.1, COPE, .16); f.glow(np.clip(1 - np.hypot(X - z[0], Y - z[1]) / 2.4, 0, 1), LT)
    def hand(w, a, kind, sd, lo=0.):                              # fat fingers and the ring one has to kiss. a: 0 the fingers point up; sd: 1 the thumb to the right
        c, s = math.cos(a), math.sin(a); Z = lambda *L: [(w[0] + q[0] * sd * c - q[1] * s, w[1] + q[0] * sd * s + q[1] * c) + tuple(q[2:]) for q in L]; F = lambda L, r=2.5, q=0.: f.limb(Z(*L), (r, r * .98, r * .78), SKIN, .10 + lo + q, n=22, line=SKIN[0])
        if kind == 'bless':
            F([(-.6, -12), (-1.6, -19), (-1.2, -25.5)], 2.7); F([(3.8, -12), (4.6, -19.6), (5.8, -26)], 2.7)
            f.form(Z((-6, 1), (-7, -7), (-4.6, -13), (2, -14.4), (6.6, -12), (7, -4), (5, 1)), SKIN, 4, .08 + lo); F([(-5.4, -10.6), (-5, -6.4), (-1.4, -5.8)], 2.5, .02); F([(-6, -6.6), (-5, -2.8), (-1.6, -2.4)], 2.2, .0); F([(6.6, -3), (5.4, -8), (.2, -9.4)], 2.3, .06)
            z = Z((-3.6, -9.6))[0]
        elif kind == 'open':
            for u, v, k in ((-9.4, -15, 0), (-4, -20, 1), (1.6, -21.5, 1), (6.8, -19, 0)): F([(u * .5, -8), (u * .85, v * .66), (u + .4 * u * .2, v)], 2.4)
            f.form(Z((-5.6, 1), (-7, -6), (-5.6, -11), (1, -12.6), (6, -11), (7, -4), (5, 1)), SKIN, 4, .08 + lo); F([(5, -3), (10, -6), (13.4, -10.6)], 2.4); f.stroke(Z((-4, -4), (0, -6.6), (4, -6)), SKIN[1], .6); z = Z((-6.6, -11.4))[0]
        else:                                                      # closed on something
            f.form(Z((-6, 1), (-8, -5), (-6, -11), (0, -12.4), (6, -10), (7, -4), (5, 1)), SKIN, 4, .06 + lo)
            for k in range(4): F([(-6 + k * .3, -10.4 + k * 3.1), (-8.4, -9.2 + k * 3.), (-4.6, -7.8 + k * 2.8)] if kind == 'fist' else [(-7 + k * .2, -10.6 + k * 3.1), (-1, -11.2 + k * 3.1), (5, -9.8 + k * 3.)], 2.1)
            z = Z((-5, -8.6) if kind == 'fist' else (-2, -7.6))[0]
        f.orb(z[0], z[1], 2.6, 2.2, GOLD, .2); f.flat(np.hypot(X - z[0], Y - z[1]) < 1.35, COPE[3]); f.flat((np.abs(X - z[0] + .5) < .5) & (np.abs(Y - z[1] + .5) < .5), COPE[5])
    def cuff(e, w, lo):                                           # the lace of the alb, out of the cope
        L = math.hypot(w[0] - e[0], w[1] - e[1]) or 1; u = ((w[0] - e[0]) / L, (w[1] - e[1]) / L); n = (-u[1], u[0]); K = lambda i, j: (w[0] + u[0] * j + n[0] * i, w[1] + u[1] * j + n[1] * i); f.form([K(-6.4, -9), K(-7.6, 1), K(-4, 2.6), K(0, 1.4), K(4, 2.6), K(7.6, 1), K(6.4, -9)], LINEN, 3, .08)
        for i in (-4.6, -1.6, 1.6, 4.6): z = K(i, -.8); f.flat(np.hypot(X - z[0], Y - z[1]) < .8, LINEN[1])
        f.stroke([K(-6.8, -4), K(6.8, -4)], GOLD[2], .9)
    # the great slab with his name, that he lifted from below with his head
    r = p['rip']; S = G((44 - r, 4), (49 - 2 * r, -47), (74 + r, -45), (79 + 3 * r, 4)); f.slab([(x + 4, y + 1.6) for x, y in S], SLAB, .16); m = f.slab(S, SLAB, .52, .16, .2); f.ink(m & (noise(X * .2, Y * .2, 5) > .62), SLAB, .40)
    [f.stroke(G(*[(u + d, v + d) for u, v in L_]), SLAB[c_], .9, m) for d, c_ in ((.9, 3), (0, 0)) for L_ in (((66.6, -41), (67, -25)), ((61, -36), (72.6, -35.4)))]; f.stroke(G((75, -44), (69, -30), (73, -22), (67, -10)), SLAB[0], .7, m)
    for k in range(3): [f.flat(m & (np.abs(X - ox - 60 - 3.4 * u) < .8) & (np.abs(Y - GROUND + 19 - 5 * k) < (1.8, 1.2, 1.8, .9, 1.8)[(u + k) % 5]), SLAB[0]) for u in range(5 - k % 2)]
    fx = p['fin']
    def home():
        # the hole he came out of
        cr = lambda x: 11 + 5 * math.sin(x * .13 + 1) + 3 * math.sin(x * .37); L = [(-70, 3)] + [(x, -max(1.5, cr(x) * min(1, (74 - abs(x)) / 26)) - (5 * r if abs(x) < 50 else 0)) for x in range(-66, 72, 6)] + [(76, 3)]; m = f.form(G(*L), EARTH, 9, .02, .5, 6)
        for x, y, s in ((-58, -4, 3.4), (-24, -7, 3.), (-6, -4, 4.), (16, -8, 3.2), (36, -4, 3.8), (60, -4, 3.), (6, -11, 2.6)): z = G((x, y))[0]; f.orb(z[0], z[1], s, s * .8, EARTH, .12)
        for x, y, a in ((-14, -9, .5), (44, -7, -.4)): z = G((x, y))[0]; u, v = math.cos(a) * 5, math.sin(a) * 5; f.limb([(z[0] - u, z[1] - v), (z[0] + u, z[1] + v)], (1.2, 1.2), LINEN, .05, n=14); [f.orb(z[0] + s * u, z[1] + s * v + d, 1.6, 1.4, LINEN, .1) for s in (-1, 1) for d in (-1, 1)]
        A = G((-68 - 3 * r, 3), (-52 - 2 * r, -19 - 2 * r), (-30, -10), (-40, 3)); f.slab([(x + 1.6, y + 3.4) for x, y in A], SLAB, .10); m = f.slab(A, SLAB, .74, .2, .2); f.ink(m & (noise(X * .2, Y * .2, 8) > .6), SLAB, .56); f.stroke(G((-56, -11), (-46, -7), (-44, 0)), SLAB[1], .7, m)
        A = G((20, 3), (27, -14 - 2 * r), (50 + r, -8), (52 + r, 3)); f.slab([(x + 1.6, y + 3) for x, y in A], SLAB, .10); m = f.slab(A, SLAB, .62, .2, .2); f.ink(m & (noise(X * .2, Y * .2, 9) > .6), SLAB, .46); f.stroke(G((36, -11), (34, -4), (40, 0)), SLAB[1], .7, m)
        # the choir: two that were buried next to him and hold the book
        b = p['book']
        if b > .03:
            cx, cy = -77., 26 - 56 * b; y0 = cy + 1.4 * math.sin(tau * t); sh_ = p['choir']; D = lambda *L: G(*[(cx + u + sh_ * (1 if u > 0 else -1), y0 + v) + tuple(z) for u, v, *z in L])
            def bone(a, bb, c): f.limb(G(a, bb, D0(c)), (1.5, 1.2, 1.5), LINEN, .04, n=24)
            D0 = lambda c: (cx + c[0], y0 + c[1])
            for s in (-1, 1):
                q0, q1, q2 = (cx + s * 7, 6), (cx + s * 9.4, (y0 + 12) / 2 + 2), (cx + s * 8, y0 + 9); f.limb(G(q0, q1, q2), (1.6, 1.2, 1.7), LINEN, .02, n=24); f.limb(G((q0[0] + 2.6, 6), (q1[0] + 2.4, q1[1]), (q2[0] + 1.6, q2[1])), (1.2, .9, 1.2), LINEN, -.08, n=24); f.form(D((s * 8 - 3.6, 9.4), (s * 8 - 3, 5), (s * 8 + 3, 5), (s * 8 + 3.6, 9.4)), LINEN, 2, .04)
            f.slab(D((-17, -7), (0, -3), (0, 9), (-17, 5)), COPE, .34, line=COPE[0]); f.slab(D((0, -3), (17, -7), (17, 5), (0, 9)), COPE, .26, line=COPE[0])
            f.slab(D((-15.4, -9), (-8, -9), (0, -5), (0, 6.6), (-15.4, 2.6)), LINEN, .92, .1, line=COPE[0]); f.slab(D((0, -5), (8, -9), (15.4, -9), (15.4, 2.6), (0, 6.6)), LINEN, .78, .1, line=COPE[0])
            for k in range(3): f.stroke(D((-12.8, -5.4 + 2.8 * k), (-3, -2.2 + 2.8 * k)), LINEN[1], .45); f.stroke(D((3, -2.2 + 2.8 * k), (12.8, -5.4 + 2.8 * k)), LINEN[1], .45)
            z = D((-11.6, -4.4))[0]; f.flat((np.abs(X - z[0]) < 1.4) & (np.abs(Y - z[1]) < 1.6), COPE[3]); f.stroke(D((1.4, 6), (2.4, 12), (.6 + 1.4 * p['lap'], 16)), COPE[3], .9, np.ones((H, W), bool))
            if p['shut'] > .5: f.slab(D((-9, -11), (8, -11), (9, 8), (-8, 8)), COPE, .5, .2, line=COPE[0]); f.slab(D((8, -11), (11, -9), (12, 8), (9, 8)), LINEN, .8, line=COPE[0]); z = D((-.6, -2))[0]; f.flat((np.abs(X - z[0]) < 1) & (np.abs(Y - z[1]) < 6) | (np.abs(Y - z[1] + 2) < 1) & (np.abs(X - z[0]) < 4), GOLD[3])
            pg = p['page']
            if 0 < pg < 1: a = math.pi * pg; f.slab(D((0, -5), (15 * math.cos(a), -7 - 12 * math.sin(a)), (15 * math.cos(a), 4 - 11 * math.sin(a)), (0, 6.6)), LINEN, .98, line=LINEN[0])
            for s in (-1, 1): [f.limb(D((s * 8 - 3 + 2 * n, 8), (s * 8 - 3 + 2 * n, 4.6), (s * 8 - 2.6 + 1.8 * n, 2.6)), (1., .9, .7), LINEN, .16, n=12, line=LINEN[0]) for n in range(4)]
        for j_, (x, y, h_) in enumerate(((-50, -17, 9), (-37, -11, 14), (30, -12, 10), (42, -9, 15), (56, -4, 8))): z = G((x, y - (2 * r)))[0]; candle(z[0], z[1], h_, 1, j_)
    hm = np.zeros((H, W), bool)
    if abs(fx) > 30: home(); hm = f.solid & (Y > GROUND - 3)
    back = not p['front']
    def fold(sd): z = at((0, -78)); q = np.clip((Y - z[1]) / 76, 0, 1); u = (X - z[0]) / (22 + 34 * q); return .13 * q ** .5 * np.sin(u * 11 + sd + 1.4 * np.sin(q * 3)) - .10 * q
    def brocade(S_):                                              # little gold flowers woven in the cope, in rows
        for a, b in ((-24, -56), (-34, -46), (-41, -30), (-34, -26), (-47, -14), (-38, -9), (26, -58), (33, -46), (36, -30), (40, -14), (32, -16), (31, -30)):
            if (a < 0) != (S_[0] < 0): continue
            z = at((a, b)); d = np.abs(X - z[0]) + np.abs(Y - z[1]); g = f.solid & (f.rgb[..., 0] > f.rgb[..., 1] * 1.7) & (f.rgb[..., 2] > f.rgb[..., 1]); f.flat((d > 1.2) & (d < 2.7) & g & ((np.abs(X - z[0]) < .7) | (np.abs(Y - z[1]) < .7)), GOLD[2]); f.flat((d < .8) & g, GOLD[3])
    if back: crozier()
    # the arm of the crozier, under the cope
    e, w = (p['e2'], p['w2']) if back else ((46., -34.), (40., -24.)); sx, sy = 24., -66.; La, Lb = math.hypot(e[0] - sx, e[1] - sy) or 1, math.hypot(w[0] - e[0], w[1] - e[1]) or 1; na, nb = ((e[1] - sy) / La, -(e[0] - sx) / La), ((w[1] - e[1]) / Lb, -(w[0] - e[0]) / Lb); O = lambda q, n, k: (q[0] + n[0] * k, q[1] + n[1] * k); nm = (na[0] + nb[0], na[1] + nb[1]); Lm = math.hypot(*nm) or 1; nm = (nm[0] / Lm, nm[1] / Lm); wi = (w[0] - (w[0] - e[0]) / Lb * 5, w[1] - (w[1] - e[1]) / Lb * 5)
    f.form(P((8, -72), (16, -77), (26, -75), O(((sx + e[0]) / 2, (sy + e[1]) / 2), na, 9), O(e, nm, 8), O(wi, nb, 7.4), O(wi, nb, -7.4), O(e, nm, -9), (max(48., (e[0] + 48) / 2), min(-20., max(e[1], w[1]) + 20)), (53 + p['drag'], -8), (56 + p['drag'], 6), (18, 6), (14, -40)), COPE, 9, -.10, .06, add=fold(3)); f.stroke(P((27, -64), (e[0] * .6 + 10, e[1] * .6 - 24), O(e, nm, 1), O(wi, nb, -1)), COPE[0], 1.1) if e[1] > -60 else None; f.stroke(P((30, -54), (42, -30), (46, -6)), COPE[1], 1.)
    # the belly: fifty years of good table under the alb
    bl = f.form(P((-12, -72), (8, -74), (22, -56), (31, -32), (31, -10), (28, 4), (-28, 4), (-32, -14), (-29, -36), (-20, -58)), LINEN, 16, .0, .10, 3)
    for a, b, c in (((-15, -52), (-21, -30), (-21, -2)), ((-6, -44), (-9, -24), (-8, 0)), ((7, -44), (9, -24), (8, 0)), ((17, -48), (22, -28), (22, -2))): f.stroke(P(a, b, c), LINEN[1], .8, bl); f.stroke([(x - 1.4, y) for x, y in P(a, b, c)], LINEN[4], .5, bl)
    q = at((0, -10)); f.ink(bl & (Y > q[1] - 5 * noise(X * .3, X * 0, 3) + 2) & (noise(X * .3, Y * .3, 14) > .34), EARTH, .5); f.ink(bl & (noise(X * .16, Y * .16, 23) > .74), LINEN, .42)
    # stole, crossed over the belly
    for sd in (-1, 1): f.form(P((sd * 9 - 2, -70), (sd * 15 - 1, -68), (sd * 12, -40), (sd * 13, 2), (sd * 6, 2), (sd * 5, -40)), GOLD, 3, -.02, .1); [f.stroke(P((sd * 6.4, v), (sd * 12, v + .6)), COPE[2], .9) for v in (-22, -19.6)]; z = at((sd * 9.2, -30)); f.flat((np.abs(X - z[0]) < .8) & (np.abs(Y - z[1]) < 3.4) | (np.abs(Y - z[1] + .8) < .8) & (np.abs(X - z[0]) < 2.4), COPE[2])
    # the chain and the cross of his chest
    k = p['lap']; c = (1.5 * k, -43 + .4 * abs(k)); f.stroke(P((-11, -66), (-7 + k * .5, -52), c), GOLD[3], .7); f.stroke(P((12, -66), (8 + k * .5, -52), c), GOLD[2], .7); c = at(c); Z = lambda *L: [(c[0] + u + v * .10 * k, c[1] + v) + tuple(z) for u, v, *z in L]; f.form(Z((-2, 0, 1), (2, 0, 1), (2.2, 5, 1), (7, 4.6, 1), (7, 9, 1), (2.2, 8.8, 1), (2.6, 19, 1), (-2.6, 19, 1), (-2.2, 8.8, 1), (-7, 9, 1), (-7, 4.6, 1), (-2.2, 5, 1)), GOLD, 2, .1); f.flat(np.hypot(X - Z((0, 7))[0][0], Y - Z((0, 7))[0][1]) < 1.5, COPE[3])
    # right side of the cope, that opens over the belly
    f.form(P((6, -78), (22, -77), (31, -66), (39, -44), (43, -20), (46, 6), (26, 6), (28, -22), (21, -48), (8, -68)), COPE, 9, -.02, .06, add=fold(2)); brocade((1,))
    f.stroke(P((22, -66), (32, -40), (37, -2)), COPE[1], 1.)
    E = P((8, -69), (21, -48), (28, -22), (26.4, 4)); f.limb(E, (2.4, 2.8, 3., 3.), GOLD, .0, lambda q, d: .16 * (np.sin(q * 34) > .3), n=60)
    # the arm that blesses, and the cope that hangs from it
    def near():
        e, w = p['e1'], p['w1']; e_, w_ = at(e), at(w); sx, sy = -24., -66.; Lu, Lw = math.hypot(e[0] - sx, e[1] - sy) or 1, math.hypot(w[0] - e[0], w[1] - e[1]) or 1; u0, u1 = ((e[0] - sx) / Lu, (e[1] - sy) / Lu), ((w[0] - e[0]) / Lw, (w[1] - e[1]) / Lw); n0, n1 = (-u0[1], u0[0]), (-u1[1], u1[0]); b = (n0[0] + n1[0], n0[1] + n1[1]); Lb = math.hypot(*b) or 1; b = (b[0] / Lb, b[1] / Lb); wi = (w[0] - u1[0] * 6, w[1] - u1[1] * 6); hy = min(-22., max(e[1], w[1]) + 20)
        A = lambda q, n, k: (q[0] + n[0] * k, q[1] + n[1] * k)
        f.form(P((-7, -68), (-15, -76), (-26, -75), A(((sx + e[0]) / 2, (sy + e[1]) / 2), n0, 9), A(e, b, 8), A(wi, n1, 8), A(wi, n1, -8), A(e, b, -9), (min(-48., (e[0] - 48) / 2) , hy), (-52 + p['drag'], -8), (-56 + p['drag'], 6), (-27, 6), (-30, -24), (-21, -48)), COPE, 10, .02, .06, add=fold(-1)); brocade((-1,))
        f.stroke(P((-26, -66), (e[0] * .5 - 13, e[1] * .55 - 28), (e[0] + 2, e[1] + 1), A(e, n1, -3)), COPE[1], 1.); f.stroke(P((-24, -58), (-37, -34), (-43, -4)), COPE[1], 1.)
        f.limb(P((-7, -67), (-20, -49), (-29, -24), (-27.4, 4)), (2.4, 2.8, 3., 3.), GOLD, .06, lambda q, d: .16 * (np.sin(q * 34) > .3), n=60)
        cuff(e_, w_, .0); hand(w_, p['a1'] + ln * .004, p['g1'], -1 if p['g1'] == 'bless' else 1, .03)
    def grip():                                                     # the hand that holds the crozier; when he strikes, the whole arm comes across
        if not back:
            e, w = p['e2'], p['w2']; sx, sy = 24., -66.; La, Lb = math.hypot(e[0] - sx, e[1] - sy) or 1, math.hypot(w[0] - e[0], w[1] - e[1]) or 1; na, nb = (-(e[1] - sy) / La, (e[0] - sx) / La), (-(w[1] - e[1]) / Lb, (w[0] - e[0]) / Lb); O = lambda q, n, k: (q[0] + n[0] * k, q[1] + n[1] * k); wi = (w[0] * .86 + e[0] * .14, w[1] * .86 + e[1] * .14); d = p['drag']
            f.form(P((30, -74), O(((sx + e[0]) / 2, (sy + e[1]) / 2), na, 10), O(e, ((na[0] + nb[0]) / 2, (na[1] + nb[1]) / 2), 9), O(wi, nb, 8), O(wi, nb, -8), (e[0] * .6 + w[0] * .4 + 6 + d, max(e[1], w[1]) + 16), (e[0] + 14 + d, e[1] + 24), (28 + d * .6, -34), (40, -46), (36, -66)), COPE, 9, .04, .06, add=fold(1)); f.stroke(P((28, -62), (e[0] + 6, e[1] + 2), O(wi, nb, -2)), COPE[1], 1.); f.stroke(P((32, -54), (e[0] + 14, e[1] + 12), (e[0] + 4, e[1] + 14)), COPE[1], .9)
            f.stroke(P((e[0] * .6 + w[0] * .4 + 6 + d, max(e[1], w[1]) + 14.6), (e[0] + 14 + d, e[1] + 22.4), (28 + d * .6, -36)), GOLD[2], 1.3)
        if p['host'] < .05:
            if not back: crozier()
            cuff(at(p['e2']), at(p['w2']), 0); w_ = at(p['w2']); a = p['cz'][0] + 1.571; hand((w_[0] - 1 * math.cos(a) - 5 * math.sin(a), w_[1] + 5 * math.cos(a) - math.sin(a)), a, 'grip', -1 if back else 1, -.04 if back else .04)
    if p['behind']: grip()
    if p.get('low1'): near()
    # ---- the head: three chins and a hat
    hd = about((-6, -78), p['head'][2], p['head'][:2]); Q = lambda *L: P(*[hd(q) for q in L]); j = p['jaw']; lk = p['look']; mt = about((-5, -103), p['mitre'], (0, 0)); M = lambda *L: Q(*[mt(q) for q in L]); k = p['lap']
    for sd in (1, -1):                                              # the two tails of the mitre, always late
        b = -5 + sd * 15; f.form(M((b - 3, -106), (b + 3, -106)) + Q((b + 4 + sd * 3 + 1.4 * k, -90), (b + 4 + sd * 6 + 3 * k, -74), (b - 3 + sd * 6 + 3 * k, -73), (b - 3 + sd * 3 + 1.4 * k, -90)), LINEN, 2, -.10); a = Q((b + sd * 6 + 3 * k, -76)); f.stroke(Q((b - 2.6 + sd * 5.6 + 2.8 * k, -77), (b + 3.6 + sd * 5.6 + 2.8 * k, -77.6)), GOLD[2], 1.1)
    # ears, neck and collar
    f.form(P((-26, -76), (-12, -83), (6, -83), (19, -76), (12, -67), (-4, -63), (-19, -67)), COPE, 5, .12); f.limb(P((-25, -75), (-14, -66.4), (-4, -64.6), (8, -66.4), (18, -75)), (2., 2.6, 2.8, 2.6, 2.), GOLD, .02, lambda q, d: .16 * (np.sin(q * 60) > .3), n=60)
    f.form(Q((-26, -95), (-31, -98), (-31.6, -90), (-26, -84)), SKIN, 2, -.02); f.form(Q((15, -95), (20, -98), (20.6, -90), (15, -84)), SKIN, 2, -.14)
    f.form(Q((-27, -79), (-19, -69 + 2 * j), (-6, -65.4 + 3 * j), (9, -69 + 2 * j), (18, -79), (4, -84), (-14, -84)), SKIN, 5, -.06)
    h = f.form(Q((-21, -106), (-24, -97), (-29, -87), (-29, -78 + j), (-21, -73 + 4 * j), (-7, -71.4 + 6 * j), (7, -73 + 4 * j), (16.6, -79 + j), (17.4, -88), (12, -97), (10, -106)), SKIN, 9, .05, .16, 2)
    f.ink(h & (noise(X * .24, Y * .24, 41) > .72), SKIN, .36)
    if p['dark'] > .5: f.ink(h & (noise(X * .5, Y * .5, 7) > .8), SKIN, .1)
    # mouth: it opens like a toad's when he sings
    if j > .3: L = Q((-22, -84), (-14, -86.4), (-6, -86.4 - .4 * j), (4, -86), (10, -84), (7, -79 + 6 * j), (-2, -77.4 + 9 * j), (-12, -77.4 + 9 * j), (-20, -80 + 6 * j)); mm = ring(L) & h; f.flat(mm, COPE[0]); z = Q((-7, -73 + 7 * j))[0]; f.ink(mm & (((X - z[0]) / 10) ** 2 + ((Y - z[1]) / 4.4) ** 2 < 1), COPE, .52, 0); f.teeth(Q((-20, -84.6))[0], Q((8, -85))[0], 5, 3.4, LINEN, .86, .62); f.teeth(Q((3, -78 + 7.4 * j))[0], Q((-15, -78 + 7.4 * j))[0], 3, 2.8, LINEN, .8, .6)
    else: f.stroke(Q((-23, -81.4), (-17, -83.6), (-7, -82.4), (3, -83.8), (10, -81)), SKIN[0], 1.1); f.stroke(Q((-14, -80.4), (-7, -79.6), (0, -80.6)), SKIN[4], .7); f.slab(Q((-13.4, -82.6), (-10.6, -82.4), (-11.8, -79.2)), LINEN, .95, line=SKIN[0])
    f.stroke(Q((-26, -84), (-22, -78 + 2 * j), (-17, -76.6 + 3 * j)), SKIN[1], .8); f.stroke(Q((14, -84), (9, -78 + 2 * j), (4, -76.6 + 3 * j)), SKIN[1], .8); f.stroke(Q((-16, -73.6 + 3 * j), (-6, -71 + 3 * j), (6, -73.6 + 3 * j)), SKIN[1], .7)
    # sunken eyes with a candle in each one, bags and brows
    for ex, w, sl in ((-17.4, 4.6, .42), (-.6, 5.4, -.36)):
        z = Q((ex, -93.6))[0]; f.flat((((X - z[0]) / (w + 1.4)) ** 2 + ((Y - z[1]) / 5.) ** 2 < 1) & h, SKIN[0]); o = p['eyes']
        if o > .06: f.eye(z[0], z[1] + .3, w, 4.1, LT, o, sl * (1 + .5 * p['brow']) + p['head'][2] * .7, SKIN[0], look=(-1.1 + lk, .5), cut=h); f.flat((np.abs(X - z[0] + 1.2 - lk) < .8) & (np.abs(Y - z[1] - .5) < 1.8 * min(1, o)) & h, SKIN[0])
        f.stroke(Q((ex - w - .4, -89.4), (ex, -87.4), (ex + w + .4, -89.6)), SKIN[1], .8); f.stroke(Q((ex - w * .6, -87.8), (ex, -86.2), (ex + w * .6, -87.8)), SKIN[4], .5)
        b = 1.6 * p['brow']; k_ = 1 if ex < -9 else -1; f.form(Q((ex - k_ * (w + 2.6), -99.4 - b), (ex, -100.6 - b * .3), (ex + k_ * (w + .6), -96.4 + b), (ex + k_ * (w), -94.6 + b), (ex - k_ * .6, -97.6), (ex - k_ * (w + 2.8), -96.6 - b)), LINEN, 1.6, .06)
    f.form(Q((-11.6, -95), (-7, -95), (-4.4, -89), (-5, -85.4), (-10, -84), (-16, -85.4), (-16.4, -89.4)), SKIN, 3.4, .16, .1); z = Q((-14.4, -86.6), (-8, -86.4)); [f.flat(np.hypot(X - q[0], Y - q[1]) < .9, SKIN[0]) for q in z]; f.stroke(Q((-14, -90.4), (-12, -91.6)), SKIN[4], .8)
    # the mitre: ivory and gold, with half the garden growing on it
    kk = Q((-5, -104))[0]; f.form(M((-23, -104), (-28, -120), (-25, -136), (-13, -148), (-5, -153, 1), (5, -147), (16, -134), (18, -119), (13, -104)), COPE, 6, -.20)
    m = f.form(M((-23, -103), (-27, -118), (-23, -132), (-14, -143), (-6, -150, 1), (2, -143), (11, -132), (15, -118), (12, -103), (-5, -100)), LINEN, 12, .06, .10, 5); f.ink(m & (noise(X * .2, Y * .2, 51) > .7), LINEN, .5)
    f.form(M((-8.6, -148, 1), (-5.8, -150.6, 1), (-3, -148, 1), (-2.4, -104, 1), (-9, -104, 1)), GOLD, 2.4, .02, .06); f.limb(M((-22.6, -132), (-14, -142.6), (-6, -150), (2, -142.6), (10.8, -132)), (1.3, 1.5, 1.7, 1.5, 1.3), GOLD, .14, n=50)
    f.form(M((-24.4, -109.6), (-5, -106.6), (13.6, -109.6), (12.8, -101.6), (-5, -98.4), (-23.6, -101.6)), GOLD, 3, .02, .08)
    for u, v, c in ((-19, -105, 0), (-12.4, -103.4, 1), (-5.4, -102.6, 0), (1.6, -103.4, 1), (8, -105, 0)): z = M((u, v))[0]; f.orb(z[0], z[1], 2.2 if c else 1.8, 1.9, SLAB if c else COPE, .22)
    z = M((-5.6, -122))[0]; f.orb(z[0], z[1], 5.4, 5.6, GOLD, .12); f.orb(z[0], z[1], 3.4, 3.6, COPE, .18); f.flat((np.abs(X - z[0] + 1.2) < .6) & (np.abs(Y - z[1] + 1.4) < .6), LINEN[4])
    for u in (-16.4, 5.4): z = M((u, -120))[0]; f.flat((np.abs(X - z[0]) < 1.) & (np.abs(Y - z[1]) < 5) | (np.abs(Y - z[1] + 1.2) < 1.) & (np.abs(X - z[0]) < 3.4), GOLD[2])
    f.stroke(M((13, -128), (7, -126), (8.6, -119), (3, -114), (5, -109)), LINEN[0], .7, m); f.stroke(M((-25, -114), (-20, -113), (-19, -109)), LINEN[1], .7, m)
    f.flat(np.hypot(X - M((-19, -131))[0][0], Y - M((-19, -131))[0][1]) < 2.4, LINEN[0])                 # a tenant in the hat
    v = p['worm']; O = M((-18, -130), (-25, -135 - v), (-31, -131 - 2 * v), (-36 - v, -134 - 3 * v), (-37 - 1.6 * v, -140 - 3 * v)); f.limb(O, (1.8, 2.1, 2.2, 2.2, 1.9), COPE, .26, lambda q, d: .14 * (np.sin(q * 34) > 0), n=30, line=COPE[1]); f.flat(np.hypot(X - O[-1][0] + .4, Y - O[-1][1] + .3) < .6, COPE[0])
    if not p.get('low1'): near()
    if not p['behind']: grip()
    if p['host'] >= .05:                                             # both hands up, and between them the host of the black mass
        cuff(at(p['e2']), at(p['w2']), 0); hand(at(p['w2']), .35, 'open', -1, -.04)
        z = at((-4, -174)); R = 13 * p['host']; d = np.hypot(X - z[0], Y - z[1]) if R > 4 else np.full((H, W), 999.); f.glow(np.where((d < R * 1.62) & ~f.solid, np.clip(1.25 - (d - R) / (R * .62) + .25 * np.sin(np.arctan2(Y - z[1], X - z[0]) * 12 + t * 40), 0, 1) * (d > R - .5), 0), NIGHT); f.part(d < R, COPE, .03); 
        if R > 4: f.stroke([(z[0], z[1] - R * .6), (z[0], z[1] + R * .6)], COPE[2], .9); f.stroke([(z[0] - R * .4, z[1] - R * .16), (z[0] + R * .4, z[1] - R * .16)], COPE[2], .9)
    if p['dim']:                                                    # the candles are out: only what he lifts gives light
        z = at((-4, -174)); far = np.hypot(X - z[0], (Y - z[1]) * .8) > 64; c = f.rgb.copy()
        for r_ in (COPE, LINEN, SKIN, GOLD):
            for k_ in range(1, len(r_)): f.rgb[far & f.solid & (c == np.array(r_[k_], np.uint8)).all(-1)] = r_[k_ - 1]
    # under the ground there is no more of him
    g = (Y > GROUND - 3) & ~hm; f.solid &= ~g; f.lit &= ~g; f.air &= ~g
    if abs(fx) > 3:                                                # away from home he brings the floor with him
        hh = p['heap']; L = [(fx - 62, 3)] + [(fx + x, -max(1., (6 + hh + 4 * math.sin(x * .3 + fx) + 3 * math.sin(x * .13)) * max(0, 1 - (abs(x) / 60) ** 2))) for x in range(-56, 60, 7)] + [(fx + 62, 3)]; f.form(G(*L), EARTH, 8, .04, .5, 3)
        for k, (u, v, a) in enumerate(((-44, 0, -.5), (-24, -hh * .7, .35), (22, -hh * .6, -.4), (42, 0, .5))): z = G((fx + u, v))[0]; c, s = math.cos(a), math.sin(a); f.slab([(z[0] + q * c - r_ * s, z[1] + q * s + r_ * c) for q, r_ in ((-11, -4), (10, -5), (12, 5), (-10, 6))], SLAB, .66 - .1 * (k % 2), .2, .2)
    if abs(fx) <= 30: home()
    for x, y, z in p['bits']: f.orb(CX + x, min(GROUND - z * .6, GROUND + y), z, z * .85, SLAB if int(x) % 2 else EARTH, .1)
    f.p = p; return f
def idle(i):
    t, b, l, l2, l3 = sway(i); return figure(t=t, sq=1 + .010 * b, wide=1 - .006 * b, lean=1.2 * l, head=(.4 * l2, -.3 * b, .02 * l2), mitre=.02 * l3, lap=l3, w1=(-55 - .6 * l2, -66 - 1.2 * l2), e1=(-52, -46 - .8 * l), a1=.05 * l3, w2=(56 + .3 * l, -62 - .8 * l2), jaw=.12, eyes={15: .45, 16: .08, 17: .5}.get(i, .8), worm=1.2 * l2, page={7: .1, 8: .3, 9: .55, 10: .8, 11: .95}.get(i, 0.), look=-.5 if 5 <= i <= 11 else 0.)
AT = steps(BASE, None, dict(lean=7, head=(1, 1, .05), brow=.5, e1=(-49, -44), w1=(-47, -62), a1=.15, e2=(54, -52), w2=(60, -76), cz=(-1.2, 76, 64), lap=-.8, book=.9, choir=.0, look=-.4), dict(lean=15, sq=.97, wide=1.02, head=(2, 2, .06), brow=1., jaw=.3, e1=(-46, -42), w1=(-36, -54), g1='fist', a1=.5, e2=(56, -70), w2=(62, -96), cz=(-.86, 76, 60), lap=-1.6, book=.5, mitre=.05), dict(x=3, lean=20, sq=.95, wide=1.03, head=(2, 3, .04), jaw=.5, eyes=1., e2=(54, -84), w2=(54, -112), cz=(-.55, 76, 52), book=.12, lap=-2, mitre=.08, drag=2),
    dict(behind=1, x=-18, lean=-14, sq=1.04, wide=.98, head=(-3, 0, -.08), jaw=1., eyes=1.1, brow=1.2, front=1, e1=(-50, -40), w1=(-62, -30), a1=-1.9, g1='open', e2=(8, -78), w2=(-28, -100), cz=(-2.5, 76, 40), lap=2.4, book=0., mitre=-.08, drag=8, bits=((-88, -14, 2.4), (-74, -26, 1.8))), dict(behind=0, x=-32, lean=-30, sq=.93, wide=1.04, head=(-5, 5, -.12), jaw=1.25, eyes=1.2, e1=(-46, -36), w1=(-58, -22), a1=-2.1, e2=(-2, -48), w2=(-46, -40), cz=(-3.36, 76, 34), lap=3., drag=10, bits=((-172, -30, 2.6), (-150, -42, 2.), (-128, -36, 2.4), (-100, -20, 2.), (-184, -14, 1.8))), dict(x=-31, lean=-27, sq=.95, head=(-4, 4, -.10), jaw=.9, w2=(-46, -42), cz=(-3.32, 76, 34), lap=.8, drag=3, bits=((-184, -8, 2.6), (-158, -20, 2.), (-124, -10, 2.4), (-96, -4, 2.), (-194, -1, 1.8))),
    dict(behind=1, x=-22, lean=-14, sq=.98, wide=1.02, head=(-2, 2, -.05), jaw=.4, eyes=1., brow=.7, e2=(4, -66), w2=(-30, -72), cz=(-2.9, 76, 42), lap=-1.4, drag=-2, mitre=0., bits=((-186, -1, 2.6), (-124, -1, 2.4))), dict(behind=0, x=-11, lean=-3, sq=1., wide=1., head=(0, 0, 0), jaw=.2, brow=.4, front=0, e1=(-50, -44), w1=(-54, -58), a1=-.3, e2=(53, -52), w2=(48, -78), cz=(-1.85, 76, 56), lap=-1., drag=0, book=.45, bits=()), dict(x=-3, lean=1, eyes=.8, jaw=.12, brow=.1, g1='bless', e1=BASE['e1'], w1=(-54, -64), a1=0, e2=BASE['e2'], w2=(55, -65), cz=(-1.55, 76, 64), lap=.3, book=.9))
def attack(i):                                                      # the hook of the shepherd: it was never for the sheep
    f = idle(0) if i == 0 else figure(**{**AT[i], 't': i / 10})
    if i == 4: sweep(f, CX - 30, GROUND - 88, 100, 5.6, 3.7, 20, 1., FIRE)
    if i == 5: sweep(f, CX - 60, GROUND - 74, 98, 4.5, 2.95, 13, .6, FIRE); f.glow(blast(CX - 152, GROUND - 10, 30, 1., 3, .8) * (~f.solid), FIRE); dust(f, CX - 150, GROUND - 1, 9, 26, 1.2, 2)
    if i in (4, 5): dust(f, CX - 92, GROUND, 6, 16, 1., 5)
    if i == 6: dust(f, CX - 146, GROUND - 2, 9, 30, .8, 2)
    return f
UPA = dict(e1=(-44, -96), w1=(-50, -122), a1=.0, g1='open', e2=(44, -92), w2=(54, -118), cz=(-1.42, 60, 64))
HV = steps(BASE, None, dict(up=5, sq=1.03, head=(0, -2, .04), jaw=.7, brow=.6, eyes=1., e1=(-50, -52), w1=(-54, -76), book=.8, lap=-1), dict(up=-22, sq=.97, wide=1.03, head=(0, 2, 0), jaw=.2, eyes=.6, brow=1., book=.3, e1=(-48, -50), w1=(-50, -70), g1='fist', lap=2, rip=-.5), dict(up=-70, book=0., lap=3, e1=(-40, -54), w1=(-42, -74), e2=(42, -56), w2=(46, -74), cz=(-1.55, 66, 64), eyes=1.), dict(up=-99, fin=-6., heap=4., eyes=1.1, w2=(40, -72)), dict(fin=-50., lean=20, heap=8., up=-92, jaw=.1), dict(fin=-80., lean=24), dict(fin=-98., lean=6, up=-124, heap=13.),
    dict(UPA, fin=-98., up=-40, lean=0, heap=16., sq=1.05, wide=.95, jaw=1.2, eyes=1.3, brow=1.2, head=(0, -2, 0), lap=-3), dict(up=10, fin=-100., heap=12., sq=1.10, wide=.94, jaw=1.6, eyes=1.4, e1=(-48, -98), w1=(-60, -122), a1=-.25, e2=(46, -94), w2=(60, -118), cz=(-1.2, 60, 64), head=(-1, -4, -.04), mitre=-.06, lap=2), dict(up=2, lean=-12, sq=.98, wide=1.04, jaw=1.4, e1=(-54, -80), w1=(-70, -98), a1=-.5, e2=(52, -78), w2=(68, -98), cz=(-1.05, 60, 64), head=(-2, 2, -.08), mitre=.05, lap=-1, heap=10.), dict(up=-34, lean=-4, wide=1.02, jaw=.6, eyes=1.1, e1=(-46, -58), w1=(-52, -78), a1=0, e2=(44, -60), w2=(50, -78), cz=(-1.5, 66, 64), heap=8., lap=2), dict(up=-110, fin=-58., lean=-14, jaw=.2, brow=.4), dict(up=-84, fin=-16., lean=-6, eyes=1., heap=5.), dict(up=-26, fin=0., lean=2, w1=(-53, -68), e1=(-50, -50), e2=(50, -48), w2=(54, -66), cz=(-1.5, 74, 64), g1='bless', book=.5, brow=.1, eyes=.8, rip=0., lap=-1))
def heavy(i):                                                       # he goes under, the hat comes like a fin, and he rises right below her
    if i == 0: return idle(0)
    q = i - 9; B = tuple((-100 + dx * (1 + .30 * max(0, q)) + (dx * .1 if q < 0 else 0), dy * (1, 1.25, .7, .01)[min(3, q + 1)], z) for dx, dy, z in ((-62, -40, 3.4), (-46, -86, 2.8), (-22, -116, 2.4), (24, -120, 3.), (50, -78, 2.6), (68, -50, 3.2), (-74, -18, 2.2), (78, -22, 2.4))) if 8 <= i <= 11 else ()
    f = figure(**{**HV[i], 't': i / 15, 'bits': B})
    if 4 <= i <= 7: x = CX + HV[i]['fin']; dust(f, x + 34, GROUND, 8, 22, .9, i); dust(f, x - 34, GROUND, 4, 10, .7, i + 2)
    if i == 8: dust(f, CX - 98, GROUND - 4, 12, 44, 1.3, 2)
    if i == 9: f.glow(blast(CX - 100, GROUND - 40, 84, .9, 5, .9) * (~f.solid) * (Y < GROUND), FIRE); dust(f, CX - 100, GROUND, 14, 62, 1.3, 3)
    if i == 10: dust(f, CX - 100, GROUND, 14, 74, 1.1, 3)
    if i in (11, 12): dust(f, CX - 100, GROUND, 9, 60, .7 - .3 * (i - 11), 3)
    return f
CT = steps(BASE, None, dict(lean=2, head=(0, 2, .06), eyes=.3, brow=.2, e1=(-48, -46), w1=(-34, -58), a1=.5, g1='open', jaw=0.), dict(lean=-6, head=(-2, 3, -.06), eyes=.7, brow=.5, jaw=.55, wick=(0., .2, .6, .5, .9), wind=1.), dict(lean=0, head=(0, 0, 0), jaw=.1, wick=(0., 0., 0., 0., 0.), wind=0., dim=1, eyes=1., dark=1., e1=(-44, -70), w1=(-44, -96), a1=.2, e2=(42, -72), w2=(40, -100), host=.12), dict(up=4, sq=1.02, e1=(-42, -96), w1=(-30, -134), a1=.35, e2=(38, -98), w2=(24, -136), host=.7, jaw=.6, eyes=1.2, brow=.8, wick=(-1., -1., -1., -1., -1.), lap=1), dict(up=6, sq=1.03, host=1., w1=(-32, -140), w2=(25, -142), jaw=1., wick=(1.5, 1.6, 1.5, 1.6, 1.5), lap=-1), dict(host=1.12, jaw=1.1, lap=1, choir=1.), dict(host=1.05, jaw=1., lap=-1, choir=0.), dict(host=.8, up=4, w1=(-30, -134), w2=(24, -136), jaw=.5, lap=.6), dict(host=.2, up=1, sq=1., e1=(-46, -72), w1=(-46, -98), a1=.1, e2=(44, -74), w2=(46, -100), jaw=.2, eyes=.9, wick=(.3, .3, .3, .3, .3)), dict(host=0., up=0, dim=0, dark=0., e1=(-50, -48), w1=(-53, -68), a1=0., g1='bless', e2=BASE['e2'], w2=(55, -64), jaw=.12, eyes=.8, brow=.1, wick=(.5, .6, .4, .7, .5), lap=0))
def cast(i):                                                        # one breath, no candles; and the other light comes from what he lifts
    if i in (0, 11): return idle(0)
    f = figure(**{**CT[i], 't': i / 12})
    if 4 <= i <= 8: sparks(f, [(CX + u + 3 * math.sin(i + k), GROUND - 34 - ((i - 4) * 17 + k * 23) % 118, 1.4 if k % 3 == 0 else .8) for k, u in enumerate((-72, -58, -64, 66, 70, 62, -60, 76, 58, -80))], NIGHT); f.lit &= ~(f.solid & (np.abs(X - CX) > 46) & (Y < GROUND - 50) & (X < CX - 46))
    return f
HT = steps(BASE, dict(x=5, lean=15, head=(3, 0, .16), mitre=.10, jaw=.9, eyes=.25, brow=-1., e1=(-50, -56), w1=(-62, -72), a1=-.4, g1='open', cz=(-1.2, 76, 64), w2=(58, -64), lap=-3, book=.7, choir=3., bits=((-50, -34, 2.2), (30, -30, 2.))), dict(x=10, lean=26, head=(5, 2, .26), mitre=.20, jaw=1.2, eyes=.1, e1=(-50, -62), w1=(-68, -80), a1=-.6, cz=(-1.0, 76, 64), lap=-4, book=.5, bits=((-62, -46, 2.2), (44, -36, 2.))), dict(x=8, lean=15, head=(2, 1, .12), mitre=.12, jaw=.6, eyes=.5, e1=(-50, -54), w1=(-60, -70), a1=-.3, cz=(-1.25, 76, 64), lap=1, bits=((-74, -20, 2.2), (56, -16, 2.))), dict(x=4, lean=-7, head=(-2, 1, -.08), mitre=-.05, jaw=.2, eyes=.8, brow=1., e1=(-52, -48), w1=(-56, -64), a1=-.1, g1='bless', cz=(-1.62, 76, 64), lap=2, book=.8, choir=0., bits=()), dict(x=2, lean=5, head=(1, 0, .04), mitre=.02, cz=(-1.45, 76, 64), lap=-1, book=.95), dict(x=1, lean=-2, head=(0, 0, -.01), mitre=0., brow=.4, cz=(-1.53, 76, 64), lap=.5, book=1.), None)
def hurt(i): return idle(0) if i == 6 else figure(**{**HT[i], 't': i / 12})
DT = steps(BASE, dict(HT[0]), dict(HT[1]), dict(x=9, lean=18, head=(3, 1, .18), mitre=.12, jaw=.8, eyes=.5, brow=-1., choir=0., book=.8, lap=2, bits=()), dict(x=7, lean=3, head=(0, 1, .04), mitre=.04, jaw=.3, eyes=.8, brow=-.6, e1=(-52, -46), w1=(-56, -66), a1=0., g1='bless', cz=(-1.5, 76, 64), w2=(56, -62), lap=-1, book=1.), dict(x=6, lean=-4, head=(-1, 2, -.06), eyes=.5, brow=-.4, jaw=.5, w1=(-58, -74), lap=.5, shut=0., page=.5), dict(lean=0, head=(0, 1, 0), eyes=.3, jaw=.1, shut=1., page=0., up=-8, e1=(-50, -62), w1=(-54, -90), wick=(0., 1., 1., 1., 1.)), dict(up=-34, eyes=.06, book=.8, e1=(-44, -84), w1=(-46, -116), wick=(-1., 0., 1., 1., 1.), lap=1), dict(up=-62, book=.5, e1=(-40, -98), w1=(-42, -134), wick=(-1., -1., 0., 1., 1.), rip=-1.), dict(up=-92, book=.2, e1=(-38, -108), w1=(-42, -146), wick=(-1., -1., -1., 0., 1.), rip=-2.), dict(up=-118, book=0., e1=(-38, -116), w1=(-42, -154), wick=(-1., -1., -1., -1., 1.), rip=-3.), dict(up=-126, wick=(-1., -1., -1., -1., .6)), dict(up=-130, wick=(-1., -1., -1., -1., 0.)))
def death(i):                                                       # go in peace, says the book; and he does, with two fingers up until the end
    f = figure(**{**DT[min(i, len(DT) - 1)], 't': i / 12}); f.gone = {11: .10, 12: .27, 13: .47, 14: .68, 15: .90, 16: 9}.get(i, 0); return f
CLIPS = dict(idle=(idle, 24), attack=(attack, 10), heavy=(heavy, 15), cast=(cast, 12), hurt=(hurt, 7), death=(death, 17)); STRIKES = dict(attack=[5], heavy=[9]); VOICE, HEAVY_VOICE, LIGHT, BITS = 'highpriest', 'highpriest_offering', FIRE, COPE
