"""Gárgola Obispo: eight hundred years holding up a gutter with great dignity. The pigeon is convinced that he is a statue; he lets it think so."""
import kit; CANVAS = (440, 250, 262, 222, .86); kit.canvas(*CANVAS)
from kit import *
STONE = ramp('1c1420', '46363e', '78645a', 'a98f72', 'd6c096', 'f4e8c8'); PAINT = ramp('34121e', '74283a', 'aa4a48', 'd08a6c'); MOSS = ramp('1a2614', '46602a', '86a03a', 'c4cc68'); SNOW = ramp('6a7ab4', 'b4c4e6', 'f0f6ff'); BLUE = ramp('121c52', '2650b4', '58a0ec'); RUBY = ramp('4c0c26', 'b82440', 'ff705e'); AMBER = ramp('6a3a12', 'd08a24', 'ffd45c'); BIRD = ramp('24283e', '566084', '96a4bc', 'dfe8ec')
HOLY = ramp('3a0f5e', '8424b8', 'd452e0', 'ff9cf0', 'fff0ff')
PALETTE = STONE + PAINT + MOSS + SNOW + BLUE + RUBY + AMBER + BIRD
#  r, piv: he can fall in one piece; lean, sq: the trunk; head: shift and turn; E, W, fist: the near arm (0 knuckles on the floor, 1 an open claw, 2 one finger); E2, W2, sa: the arm of the crozier and where the crozier points; w1, w2: near and far wing (wrist and the four ribs)
#  wg: light behind the glass; st: how much of a statue he is; pig: the pigeon (x, y over the mitre, what it does: 0 stands, 1 pecks, 2 flies up, 3 asleep; wing beat); legs: near and far foot; crack; chips; gone_glass: panes that have fallen
W1 = ((25., -115.), (50., -138.), (80., -110.), (85., -68.), (66., -30.)); WF = ((4., -112.), (4., -146.), (30., -146.), (56., -126.), (56., -80.))
BASE = dict(x=0., y=0., r=0., piv=30., lean=0., sq=1., head=(0., 0., 0.), jaw=.1, eye=.8, brow=.2, E=(5., -44.), W=(-17., -5.), fist=0, E2=(-40., -66.), W2=(-60., -54.), sa=-1.68, w1=W1, w2=WF, wf=0, wg=.0, st=0., pig=(0., 0., 0, 0.), pigabs=None, f1=(10., 0.), f2=(-12., 0.), tail=0., crack=0., chips=(), panes=0, snow=1., beard=0., glint=None, heap=None, staff=1, t=0.)
def figure(**kw):
    p = dict(BASE); p.update(kw); f = Fig(); cr, sr = math.cos(p['r']), math.sin(p['r']); ln = lambda a, b, k: (a[0] + (b[0] - a[0]) * k, a[1] + (b[1] - a[1]) * k); st = p['st']; lit = p['wg']; grain = .16 + .06 * st
    def A(q):                                                      # he leans from the haunches; and, if he has to, goes over like a wardrobe
        h = max(0., -q[1] - 16) / 80; x, y = q[0] + p['lean'] * h ** 1.3, q[1] * p['sq'] + abs(p['lean']) * .10 * h * h; pv = p['piv']; return (CX + p['x'] + pv + (x - pv) * cr - y * sr, min(GROUND + .5, GROUND - p['y'] + (x - pv) * sr + y * cr)) + tuple(q[2:])
    P = lambda *L: [A(q) for q in L]; tx = lambda q, d: grain * (noise(X * .36, Y * .36, 9) - .5)
    def blocks(L, w, n, c=STONE[1]):                                  # joints between the ashlars of a rib
        for k in range(1, n): a, b = curve(L, (k - .1) / n), curve(L, (k + .1) / n); an = math.atan2(b[1] - a[1], b[0] - a[0]); q = curve(L, k / n); f.stroke([(q[0] - math.sin(an) * w, q[1] + math.cos(an) * w), (q[0] + math.sin(an) * w, q[1] - math.cos(an) * w)], c, .6)
    def wing(Wg, root, lo, k0):                                       # a flying buttress with its windows: this one really flies
        a = A(root); w = A(Wg[0]); T = [A(q) for q in Wg[1:]]; cols = (BLUE, RUBY, AMBER) if k0 == 0 else (RUBY, AMBER, BLUE); inn = A((root[0] + 4, root[1] + 26))
        for k in range(3):
            t1, t2 = T[k], T[k + 1]; g = ln(ln(t1, t2, .5), w, -.10); base = ln(w, a, .22 + .26 * k)
            f.form([w + (1,), t1 + (1,), ln(t1, g, .55), g + (1,), ln(g, t2, .45), t2 + (1,), base + (1,)], STONE, 4, lo - .10, grain)
            u = lambda i, j: ln(ln(ln(w, base, .5), t1, i), ln(ln(w, base, .5), t2, i), j); G_ = [u(.22, .30), u(.66, .15), u(.86, .22), ln(u(.86, .5), g, .66) + (1,), u(.86, .78), u(.66, .85), u(.22, .70)]
            m = ring(G_); f.flat(grow(m), STONE[0]); gone = (p['panes'] >> (k + 3 * k0)) & 1
            if gone: f.flat(m, STONE[0]); f.flat(m & (noise(X * .4, Y * .4, 3 + k) > .74), cols[k][1]); continue
            o = ln(w, base, .5); d = np.hypot(X - o[0], Y - o[1]); L = math.hypot(g[0] - o[0], g[1] - o[1]) or 1; cell = np.floor(d / L * 5.2).astype(int) + (((X - o[0]) * (g[1] - o[1]) - (Y - o[1]) * (g[0] - o[0])) > 0); z = .42 + .2 * lo + .3 * (noise(X * .3, Y * .3, 4 + k) > .5) + .35 * lit
            for j, r_ in enumerate((cols[k], cols[(k + 1) % 3])): f.ink(m & (cell % 3 == (0 if j else 1)), r_, z, .5)
            f.ink(m & (cell % 3 == 2), cols[k], z + .24, .5); lead = m & ((np.abs((d / L * 5.2) % 1 - .5) > .44) | (np.abs((X - o[0]) * (g[1] - o[1]) - (Y - o[1]) * (g[0] - o[0])) / L < .55)); f.flat(lead, STONE[0])
            if lit > .42: f.glow(np.where(m & ~lead, np.clip((.36 + (lit - .42) * .74) * (.74 + .5 * noise(X * .25, Y * .25 + p['t'] * 5, 6)), 0, 1), 0), HOLY)
        for k, t in enumerate(T): r_ = [ln(w, a, .06 * k), ln(ln(w, t, .5), a, -.03), t]; f.limb(r_, (3.4, 2.7, 1.9), STONE, lo + .06, tx, n=34); blocks(r_, 2.6, 5); f.orb(t[0], t[1], 2.8, 2.8, STONE, lo + .14); q = ln(t, w, -.10); f.form([(t[0] - 2, t[1] + 1), q + (1,), (t[0] + 2, t[1] + 1)], STONE, 2, lo + .14) if k < 3 else None
        L = [a, ln(ln(a, w, .5), (CX + 999, GROUND - 40), .004), w]; f.limb(L, (6.4, 5.2, 4.2), STONE, lo + .08, tx, n=34); blocks(L, 4.8, 5); f.orb(w[0], w[1], 4.4, 4.4, STONE, lo + .12)
    if p['heap'] is None: wing(p['w2'], (6, -84), -.20, 1)
    # the crozier: the knot is a cathedral, to scale. The weight is not
    f.tip = None
    if p['staff']:
        o = A(p['W2']); a = p['sa'] + p['r']; c, s = math.cos(a), math.sin(a); Z = lambda *L: [(o[0] + u * c - v * s, min(GROUND + .5, o[1] + u * s + v * c)) + tuple(z) for u, v, *z in L]
        L = Z((-58, 0), (-20, 0), (20, 0), (34, 0)); f.limb(L, (3.4, 3., 3.2, 3.6), STONE, -.06, tx, n=60); blocks(L, 3.2, 9)
        L = Z((46, 1), (58, 1), (68, -4), (71, -14), (65, -23), (55, -24), (49, -17), (52, -10), (59, -11)); f.limb(L, (4., 4.4, 4.6, 4.4, 4., 3.6, 3.2, 2.8, 3.), STONE, .02, tx, n=90); blocks(L, 4, 13); [f.orb(q[0], q[1], 2.2, 2.2, STONE, .16) for q in Z((62, 5), (72, 0), (77, -10), (74, -22), (66, -30), (55, -31))]; q = Z((60, -12))[0]; f.orb(q[0], q[1], 3.6, 3.6, STONE, .1); f.glow(np.clip(1.3 - np.hypot(X - q[0], Y - q[1]) / 2.4, 0, 1) * (.55 + .45 * lit), HOLY)
        f.form(Z((30, -9, 1), (34, -9), (44, -8), (49, -11, 1), (52, -5), (62, 0, 1), (52, 5), (49, 11, 1), (44, 8), (34, 9), (30, 9, 1)), STONE, 3, .08); f.stroke(Z((33, -9), (33, 9)), STONE[1], .7); f.stroke(Z((44, -7), (44, 7)), STONE[1], .7)
        for v in (-5, 0, 5): m = ring(Z((35, v - 1.5), (40, v - 1.6), (42.6, v, 1), (40, v + 1.6), (35, v + 1.5))); f.flat(m, STONE[0]); f.ink(m & (noise(X * .9, Y * .9, 2) > .25), AMBER, .75, .4)
        hand2 = lambda: (f.form(Z((-6, -5), (0, -6.4), (6, -5), (6.6, 3), (3, 6), (-4, 6), (-7, 2)), STONE, 3, -.02, .1), [f.stroke(Z((-3.6 + 3.4 * k, -5.4), (-3.8 + 3.4 * k, 3)), STONE[0], .6) for k in range(4)])
        f.tip = Z((62, -10))[0]; a0, e = A((-14, -78)), A(p['E2']); f.limb([a0, ln(a0, e, .5), e, ln(e, o, .5), o], (10, 9., 6.6, 7., 5.), STONE, -.16, tx, n=54); hand2()
    if p['heap'] is None:
        # tail: it ends in a lily, as they all did that year
        tl = p['tail']; L = P((36, -14), (50, -8), (62, -10 - tl), (68, -20 - tl * 1.4), (62, -27 - tl * 1.6)); f.limb(L, (6, 4.6, 3.4, 2.6, 2.4), STONE, -.06, tx, n=50); q = L[-1]; f.form([(q[0] + 2, q[1] + 2), (q[0] - 5, q[1] + 3), (q[0] - 8, q[1] - 3, 1), (q[0] - 3, q[1] - 3), (q[0] - 3, q[1] - 10, 1), (q[0] + 2, q[1] - 4), (q[0] + 7, q[1] - 6, 1), (q[0] + 5, q[1])], STONE, 2, .06)
        def leg(ft, hip, lo):
            h = A(hip); e = A((ft[0], ft[1] - 5)); f.form([(h[0] - 12, h[1] - 6), (h[0] + 2, h[1] - 14), (h[0] + 15, h[1] - 6), (h[0] + 17, h[1] + 8), (e[0] + 14, e[1] - 4), (e[0] + 8, e[1] + 4), (e[0] - 7, e[1] + 2), (h[0] - 14, h[1] + 8)], STONE, 10, lo, grain); f.stroke([(h[0] - 9, h[1] + 9), (h[0] + 2, h[1] + 14), (h[0] + 12, h[1] + 9)], STONE[1], .7)
            Q = lambda *L: [A((ft[0] + u, ft[1] + v)) + tuple(z) for u, v, *z in L]; f.form(Q((-15, .5), (-15, -5), (-6, -10), (6, -10), (13, -4), (12, .5)), STONE, 4, lo + .06, grain)
            for k in range(3): f.form(Q((-19 + 7.4 * k, .5, 1), (-17 + 7.4 * k, -4.4), (-13.4 + 7.4 * k, -5.6), (-11 + 7.4 * k, -2), (-13 + 7.4 * k, .5)), STONE, 2, lo + .2)
        leg(p['f2'], (-6, -26), -.22)
        if not p['wf']: wing(p['w1'], (20, -84), .0, 0)
        # trunk and, over it, a cope carved from the same block, that once was red
        f.form(P((-22, -84), (-26, -66), (-22, -44), (-16, -22), (2, -14), (24, -16), (34, -40), (30, -76), (10, -92)), STONE, 13, -.10, grain); [f.stroke(P((-23 + k * 1.2, -62 + k * 9), (-14 + k, -58 + k * 9), (-5, -61 + k * 9)), STONE[1], .7) for k in range(4)]
        m = f.form(P((-14, -88), (0, -98), (18, -99), (34, -90), (42, -72), (46, -50), (50, -28), (55, -8, 1), (46, -5), (42, -9), (33, -3), (27, -8), (17, -4), (9, -9), (2, -24), (-3, -44), (-9, -66)), STONE, 12, .0, grain); wn = noise(X * .16 - p['x'] * .16, Y * .16, 23) + .3 * noise(X * .5, Y * .5, 24); f.ink(m & (wn > .56), PAINT, np.clip(relief(m, 12) - .02, 0, 1), .5)
        for a, b, c in (((4, -92), (14, -56), (20, -8)), ((16, -96), (30, -60), (36, -8)), ((28, -92), (40, -58), (48, -10)), ((-6, -80), (4, -48), (10, -14))): f.stroke(P(a, b, c), STONE[0], .9, m); f.stroke([(q[0] + 1.7, q[1]) for q in P(a, b, c)], STONE[4], .5, m)
        B_ = P((-13, -87), (-8, -66), (-2, -44), (3, -24), (10, -10)); f.limb(B_, (3.2, 3.2, 3.2, 3., 2.6), STONE, .16, n=60); [f.flat(np.hypot(X - q[0], Y - q[1]) < 1.4, c) for q, c in ((curve(B_, .08 + .115 * k), (RUBY[1], BLUE[1])[k % 2]) for k in range(8))]
        f.stroke(P((8, -11), (17, -7), (27, -11), (33, -6), (43, -12), (52, -11)), STONE[4], .9, m); f.stroke(P((9, -14.4), (17, -10.4), (27, -14.4), (33, -9.4), (43, -15.4), (51, -14)), STONE[1], .6, m)
        leg(p['f1'], (18, -26), .04)
        # near arm: a column with a grudge
        a0, e, w = A((4, -78)), A(p['E']), A(p['W']); mid = ln(a0, e, .5); L_ = [a0, (mid[0] + 2, mid[1]), e, ln(e, w, .45), ln(e, w, .86)]; f.limb(L_, (13, 11.4, 8., 9.4, 6.4), STONE, .05, tx, n=70)
        f.form([(a0[0] - 14, a0[1] + 3), (a0[0] - 11, a0[1] - 10), (a0[0] + 2, a0[1] - 14), (a0[0] + 13, a0[1] - 7), (a0[0] + 15, a0[1] + 6, 1), (a0[0] + 8, a0[1] + 3), (a0[0] + 3, a0[1] + 11, 1), (a0[0] - 3, a0[1] + 4), (a0[0] - 10, a0[1] + 10, 1)], STONE, 6, .08, grain); q = ln(a0, e, .75); f.stroke([(q[0] - 6, q[1] - 5), (q[0] - 3, q[1] + 1), (q[0] - 7, q[1] + 5)], STONE[1], .6)
        for u, x_ in ((.62, 7.4), (.72, 7.)): q = ln(e, w, u); d = math.hypot(w[0] - e[0], w[1] - e[1]) or 1; n = (-(w[1] - e[1]) / d, (w[0] - e[0]) / d); f.stroke([(q[0] + n[0] * x_, q[1] + n[1] * x_), (q[0] - n[0] * x_, q[1] - n[1] * x_)], STONE[1], .7)
        fist = p['fist']; an = math.atan2(w[1] - e[1], w[0] - e[0]); ca, sa = math.cos(an), math.sin(an)
        if fist == 0:
            f.form([(w[0] - 11, w[1] + 5.5), (w[0] - 12, w[1] - 3), (w[0] - 6, w[1] - 8), (w[0] + 6, w[1] - 8), (w[0] + 10, w[1] - 1), (w[0] + 9, w[1] + 5.5)], STONE, 5, .10, grain); [f.stroke([(w[0] - 7 + 4.8 * k, w[1] - 4), (w[0] - 7.6 + 4.8 * k, w[1] + 5)], STONE[0], .7) for k in range(4)]; [f.form([(w[0] - 11 + 4.8 * k, w[1] + 5.6, 1), (w[0] - 10 + 4.8 * k, w[1] + 1), (w[0] - 7.4 + 4.8 * k, w[1] + 5.6, 1)], STONE, 2, .3) for k in range(4)]
        else:
            K = lambda *L: [(w[0] + u * ca - v * sa, min(GROUND + .5, w[1] + u * sa + v * ca)) + tuple(z) for u, v, *z in L]; f.form(K((-5, -6), (3, -8), (9, -6), (10, 3), (4, 8), (-5, 6)), STONE, 4, .08, grain); sgn = 1 if ca < 0 else -1
            for k, (v, u, d) in enumerate(((-6, 20, -8), (-2.4, 23, -3), (1.8, 22, 3), (5.4, 17, 9))):
                if fist == 2 and k != 1: L = K((5, v), (12, v * 1.1), (10, v * 1.1 + 4), (6, v + 3))
                else: L = K((5, v), (13, v * 1.2 + d * .3), (u - 3, v * 1.2 + d * .8))
                f.limb(L, (3.4, 3., 2.2), STONE, .1, n=20)
                if not (fist == 2 and k != 1): f.form(K((u - 5, v * 1.2 + d * .8 - 2.4), (u + 5, v * 1.2 + d * 1.2, 1), (u - 4, v * 1.2 + d * .8 + 2.4)), STONE, 2, .3)
            if fist == 1: f.limb(K((0, 6 * sgn), (6, 13 * sgn), (13, 14 * sgn)), (3.4, 2.8, 1.2), STONE, .06, n=18)
        # head: half lion, half drain. The water stopped the winter they finished the roof
        hd = A((-26 + p['head'][0], -88 + p['head'][1])); a = p['head'][2] + p['r'] + p['lean'] * .004; c, s = math.cos(a), math.sin(a); K = lambda *L: [(hd[0] + u * c - v * s, min(GROUND + .5, hd[1] + u * s + v * c)) + tuple(z) for u, v, *z in L]; j = p['jaw'] * 7
        n0 = A((2, -82)); f.limb([n0, ln(n0, K((4, 4))[0], .5), K((2, 3))[0]], (15, 14, 13), STONE, -.10, tx, n=24)
        for q in ((13, -3), (15, 4)): f.form(K((q[0] - 4, -9 + q[1]), (q[0] + 4, -6 + q[1]), (q[0] + 7, 4 + q[1]), (q[0] + 3, 16 + q[1]), (q[0] + 6, 26 + q[1], 1), (q[0] - 1, 22 + q[1]), (q[0] - 4, 6 + q[1])), STONE, 3, -.08, grain); f.stroke(K((q[0] - 3, 17 + q[1]), (q[0] + 4, 19 + q[1])), PAINT[2], 1.)
        f.form(K((1, -14), (4, -30), (13, -44, 1), (19, -30), (17, -13)), STONE, 5, -.16, grain)
        f.form(K((8, -9), (16, -15), (27, -17, 1), (23, -8), (15, 1), (9, 3)), STONE, 3, .02, grain); f.form(K((11, -8), (17, -12), (22, -13.6), (19, -8), (13, -3)), PAINT, 2, -.08)
        f.form(K((-22, 8), (-22, 14 + j), (-15, 19 + j * 1.1), (-4, 18 + j), (6, 11 + j * .4), (8, 4)), STONE, 5, -.06, grain)
        bd = p['beard']; L = ((-20, 13, 13), (-16.4, 17, 19), (-12, 18.6, 27), (-7.4, 18.4, 21), (-3, 17, 15), (1, 14.6, 10))
        for k, (u, v, z) in enumerate(L): q = K((u, v + j * (1.1 - .1 * k)))[0]; f.form([(q[0] - 2.8, q[1] - 2), (q[0] + 2.8, q[1] - 2), (q[0] + 1.2 + bd * .3, q[1] + z * .55), (q[0] + bd * (.6 + .1 * k), q[1] + z, 1), (q[0] - 1.6 + bd * .3, q[1] + z * .5)], SNOW, 3, .10 + .12 * (k % 2), line=SNOW[0]); f.stroke([(q[0] - .8, q[1]), (q[0] - .6 + bd * .3, q[1] + z * .6)], SNOW[2], .5)
        if j > 1.6: f.flat(ring(K((-24, 7), (-21, 10 + j * .9), (-13, 13 + j), (-3, 11 + j * .8), (3, 6), (-10, 5))), STONE[0]); f.glow(np.clip(1.1 - np.hypot((X - K((-10, 8 + j * .5))[0][0]) / 9, (Y - K((-10, 8 + j * .5))[0][1]) / (2 + j * .5)), 0, 1) * lit * ring(K((-22, 7), (-20, 9 + j * .9), (-13, 11 + j), (-4, 10 + j * .8), (1, 6), (-10, 5))), HOLY); f.teeth(K((-20, 11 + j))[0], K((-3, 11 + j * .8))[0], 5, -4.4, STONE, .92)
        h = f.form(K((-20, -13), (-4, -16), (9, -12), (13, -3), (9, 7), (0, 10), (-8, 9), (-16, 9.6), (-25, 9), (-28.6, 5), (-28, -1), (-23, -5)), STONE, 9, .04, grain)
        f.form(K((-20, -5), (-26.6, -5), (-31, -1.6), (-30.4, 2.6), (-24, 3), (-19, 0)), STONE, 3, .12); [f.flat(((X - K((u, 1))[0][0]) / 1.7) ** 2 + ((Y - K((u, 1))[0][1]) / 1.1) ** 2 < 1, STONE[0]) for u in (-28.4, -23.4)]; f.stroke(K((-21, -6), (-17, -3), (-19, 1)), STONE[1], .6)
        if j <= 1.6: f.stroke(K((-27, 8.4), (-20, 7), (-12, 8.6), (-3, 7.4), (5, 2)), STONE[0], 1.)
        for u, v in ((-22.6, 8.6), (-8, 8.8)): f.form(K((u - 2, v), (u + 2.4, v), (u + .4, v - 7.6 + (6 if j > 1.6 else 0) * 0, 1)) if j <= 1.6 else K((u - 2, v - 2), (u + 2.4, v - 2), (u + .2, v + 6, 1)), STONE, 2, .34)
        f.stroke(K((-13, 1), (-10, 5), (-3, 5)), STONE[1], .7); f.stroke(K((-1, -1), (4, 2), (3, 7)), STONE[1], .7)
        ey = p['eye'] * (1 - st)
        for u, wd, k in ((-18.6, 3.2, 1), (-6.6, 4.4, -1)):
            q = K((u, -5.4))[0]; f.flat((((X - q[0]) / (wd + 1.4)) ** 2 + ((Y - q[1]) / 4.6) ** 2 < 1) & h, STONE[0])
            if ey > .06: f.eye(q[0], q[1] + .2, wd + .2, 3.8, HOLY, ey, .42 * k, STONE[0], look=(-.8, .4), cut=h)
            else: f.flat((((X - q[0]) / wd) ** 2 + ((Y - q[1] - .6) / 2.8) ** 2 < 1) & h, STONE[3])
        br = p['brow'] * 2.4; f.form(K((-25, -13), (-19, -13), (-13, -8 + br * .5), (-9, -9 + br * .5), (-2, -13), (5, -11.6), (3, -7.4), (-4, -7.6 + br * .3), (-11, -4.6 + br), (-14, -4.8 + br), (-19, -7.6 + br * .4), (-24, -9)), STONE, 3, .12, grain)
        # mitre: cracked by a bell in 1348
        m = f.form(K((-23, -13), (-25, -27), (-17, -41), (-9.6, -50, 1), (-8, -44, 1), (-4, -46, 1), (4, -32), (8, -14), (-6, -17)), STONE, 7, .06, grain); f.ink(m & (wn > .62), PAINT, np.clip(relief(m, 7) + .02, 0, 1), .5); B2 = K((-24, -14.6), (-15, -18.4), (-3, -18.6), (9, -14.6)); f.limb(B2, (3., 3., 3., 3.), STONE, .16, n=40); [f.flat(np.hypot(X - q[0], Y - q[1]) < 1.5, cc) for q, cc in ((curve(B2, .12 + .19 * k), (BLUE[1], RUBY[1], AMBER[1])[k % 3]) for k in range(5))]
        f.limb(K((-10, -20), (-11, -32), (-9.6, -47)), (1.6, 1.8, 1.), STONE, .22, n=24); z = K((-10.4, -31))[0]
        for u, v in ((-4, 0), (4, 0), (0, -4.6), (0, 4.6)): f.orb(z[0] + u, z[1] + v, 3.2, 3.2, STONE, .16)
        f.flat(np.hypot(X - z[0], Y - z[1]) < 3, STONE[0]); f.glow(np.clip(1.25 - np.hypot(X - z[0], Y - z[1]) / 3., 0, 1) * (.62 + .38 * lit) * (1 - .6 * st), HOLY); f.stroke(K((-4, -45), (-5, -38), (-1, -34), (-2.4, -28), (2, -24)), STONE[0], .7, m)
        if p['wf']: wing(p['w1'], (20, -84), .04, 0)
        # what the weather has done to him
        ms = noise(X * .5 - p['x'] * .5, Y * .5, 31) + .4 * noise(X * 1.1, Y * 1.1, 32)
        for q, z_ in (((37, -90), 9), ((46, -62), 7), ((14, -36), 8), ((52, -22), 8), ((-4, -8), 6), ((70, -22), 7)): z = A(q); m = f.solid & (np.hypot(X - z[0], (Y - z[1]) * 1.2) < z_) & (ms > .62); f.ink(m, MOSS, np.clip(.35 + .5 * (ms - .5) - .04 * (Y - z[1]), 0, 1), .6)
        ck = p['crack']
        if ck > 0:
            for L in (((-2, -92), (4, -80), (0, -70), (8, -58), (5, -46), (12, -34)), ((26, -92), (24, -76), (32, -64), (28, -48)), ((-14, -66), (-20, -54), (-12, -42), (-16, -28)), ((20, -44), (12, -30), (18, -16), (10, -4))): n_ = max(2, int(round(len(L) * min(1, ck)))); Q = P(*L[:n_]); m = np.zeros((H, W), bool); [np.logical_or(m, tube([Q[k], Q[k + 1]], (1.1 + .5 * ck,) * 2, 14)[0], out=m) for k in range(n_ - 1)]; f.flat(m & f.solid, STONE[0]); f.glow(np.where(m & f.solid & (noise(X * .5, Y * .5, 6) > .4), .5 * lit + .3 * (ck > .9), 0), HOLY)
        if st > .4:                                                # stone all of it: paint, glass, eyes
            for r_, k in ((BLUE, 1), (RUBY, 1), (AMBER, 2), (PAINT, 1), (MOSS, 1)):
                for q, col in enumerate(r_): f.rgb[f.solid & (f.rgb == np.array(col, np.uint8)).all(-1)] = STONE[min(5, k + q)]
        if p['glint'] is not None: g = (X - CX) * .75 + (Y - GROUND + 60) * .7 - p['glint']; f.flat(f.solid & (np.abs(g) < 2.) & (Y < GROUND - 4), STONE[5]); f.flat(f.solid & (np.abs(g - 6) < .8) & (Y < GROUND - 4), STONE[5])
        if p['snow'] > 0:
            up = f.solid & ~np.roll(f.solid, 1, 0); th = noise(X * .22 - p['x'] * .22, X * 0, 13); own = np.zeros((H, W), bool)
            for col in STONE[1:] + PAINT[1:]: own |= (f.rgb == np.array(col, np.uint8)).all(-1)
            for k in range(3): z = np.roll(up, k, 0) & own & f.solid & ~f.lit & (th > .42 + .09 * k + .5 * (1 - p['snow'])) & (Y < GROUND - 24); f.flat(z, SNOW[2] if k < 2 else SNOW[1])
        top = K((-9 + p['pig'][0], -50 + p['pig'][1]))[0]
    else: top = (CX, GROUND - 60)
    if p['heap'] is not None:                                      # a bishop, in kit form
        k = p['heap']; Z = lambda *L: [(CX + p['x'] + u, min(GROUND + .5, GROUND + v)) + tuple(z) for u, v, *z in L]
        def rock(x, y, r_, a, sd, lo=0.): c, s = math.cos(a), math.sin(a); L = [(x + r_ * (1 + .22 * math.sin(sd * 3 + q * 2.3)) * math.cos(a + q * tau / 6), min(0, y + r_ * .82 * (1 + .2 * math.cos(sd + q * 1.7)) * math.sin(a + q * tau / 6)), 1) for q in range(6)]; m = f.form(Z(*L), STONE, 4, lo, .22, sd); f.stroke(Z((x - r_ * .5, y - r_ * .2), (x + r_ * .1, y + r_ * .1), (x + r_ * .4, y + r_ * .6)), STONE[1], .6, m); return m
        for x, y, r_, a, sd in ((4, -8, 13, .2, 1), (28, -9, 14, 1., 2), (54, -7, 12, .5, 3), (76, -5, 9, .9, 4), (-14, -5, 8, 1.4, 5), (92, -3, 6, .3, 6), (16, -22, 12, .7, 7), (42, -23, 13, .1, 8), (62, -18, 9, 1.2, 9)): rock(x, y, r_, a, sd, -.04 + .05 * (sd % 3))
        m = f.form(Z((58, -14), (66, -40, 1), (78, -48), (92, -38, 1), (94, -12)), STONE, 4, -.04, .2); g = ring(Z((68, -16), (70, -34), (79, -42, 1), (87, -33), (88, -14))); f.flat(g, STONE[0]); f.ink(g & (noise(X * .3, Y * .3, 5) > .5), BLUE, .6); f.ink(g & (noise(X * .3, Y * .3, 5) < .36), RUBY, .6)
        m = f.form(Z((-30, 0), (-34, -12), (-30, -24), (-16, -32), (0, -30), (6, -18), (4, -4), (-8, 0)), STONE, 8, .06, .2); f.form(Z((-28, -10), (-40, -10), (-45, -4), (-40, .5), (-26, 0)), STONE, 4, .1, .2)
        for u, wd in ((-27, 3), (-13, 4)): q = Z((u, -18))[0]; f.flat(((X - q[0]) / wd) ** 2 + ((Y - q[1]) / 2.8) ** 2 < 1, STONE[0]); e_ = p['eye']; f.glow(np.where(((X - q[0]) / (wd - .6)) ** 2 + ((Y - q[1] - .3) / (2.4 * max(.1, e_))) ** 2 < 1, .8 * e_, 0), HOLY) if e_ > .05 else None
        f.form(Z((-32, -22), (-22, -20), (-12, -24), (0, -24), (-8, -28), (-22, -27)), STONE, 2, .14); f.form(Z((26, -30), (24, -46), (32, -60, 1), (41, -48), (44, -32), (35, -28)), STONE, 5, .08, .2); q = Z((33, -44))[0]; [f.orb(q[0] + u, q[1] + v, 2.6, 2.6, STONE, .16) for u, v in ((-3, 0), (3, 0), (0, -3.6), (0, 3.6))]; f.flat(np.hypot(X - q[0], Y - q[1]) < 1.8, STONE[0]); top = Z((-15, -31))[0]
    # the pigeon
    if p['pigabs'] is not None: top = (CX + p['pigabs'][0], GROUND + p['pigabs'][1])
    if p['pig'][2] >= 0:
        x, y = top[0], top[1]; mode, fl = p['pig'][2], p['pig'][3]; V = lambda *L: [(x + u, y + v) + tuple(z) for u, v, *z in L]
        if mode == 2:
            f.form(V((3, -6), (13, -10 - 9 * fl), (16, -16 - 14 * fl, 1), (8, -12 - 10 * fl), (0, -9)), BIRD, 2, -.1); f.form(V((-7, -9), (-2, -11), (5, -8), (13, -5, 1), (12, -2), (4, -3), (-4, -4)), BIRD, 4, .08); f.orb(x - 7, y - 11, 3., 2.9, BIRD, .16); f.form(V((-1, -7), (5, -13 - 11 * fl), (4, -21 - 14 * fl, 1), (-3, -14 - 10 * fl), (-5, -8)), BIRD, 2, .14); f.form(V((-9.4, -12), (-13, -10.4, 1), (-9.4, -9.6)), AMBER, 2, .1); f.flat(np.hypot(X - x + 7.6, Y - y + 11.6) < .9, STONE[0])
        else:
            [f.stroke(V((u, -3), (u - .6, 1)), AMBER[1], .7, np.ones((H, W), bool)) for u in (-1.4, 1.6)] if mode != 3 else None; f.form(V((-5, -7), (-2, -11), (4, -9), (10, -5), (15, -3, 1), (11, -1), (3, -1.6), (-3, -2.4)) if mode != 3 else V((-6, -4), (-4, -9), (3, -9), (9, -4), (13, -2, 1), (8, .4), (-2, .6)), BIRD, 4, .04); f.stroke(V((2, -6), (6, -4), (11, -3)), BIRD[0], .5); f.stroke(V((4, -7.4), (8, -5.4)), BIRD[0], .5)
            hx_, hy_ = (-5.4, -13) if mode == 0 else (-8.6, -4) if mode == 1 else (-3.6, -9.4); f.orb(x + hx_, y + hy_, 3.1, 3., BIRD, .14); f.form(V((hx_ - 2.4, hy_ - 1), (hx_ - 6.4, hy_ + .8, 1), (hx_ - 2.4, hy_ + 1.4)) if mode != 1 else V((hx_ - 2, hy_ + .6), (hx_ - 3.4, hy_ + 5, 1), (hx_ + .6, hy_ + 2)), AMBER, 2, .1); f.flat(np.hypot(X - x - hx_ + .8, Y - y - hy_ + .6) < 1.1, AMBER[2] if mode != 3 else BIRD[0]); f.flat(np.hypot(X - x - hx_ + .8, Y - y - hy_ + .6) < .6, STONE[0]); f.stroke(V((hx_ + 2.4, hy_ + 2.4), (hx_ + .4, hy_ + 3.4)), MOSS[2], .6)
    for x, y, z in p['chips']: x, y = CX + x, min(GROUND - z * .8, GROUND + y); f.form([(x + z * (1 + .3 * math.sin(k * 2.1 + z)) * math.cos(k * tau / 5), y + z * .9 * math.sin(k * tau / 5), 1) for k in range(5)], STONE, 2, .1)
    f.p = p; f.A = A; return f
def mv(Wg, dx=0., dy=0., k=1.): return tuple((x + dx * (.4 + .2 * j) * k, y + dy * (.4 + .2 * j) * k) for j, (x, y) in enumerate(Wg))
def idle(i):
    t, b, l, l2, l3 = sway(i); a = {9: .25, 10: .8, 11: 1.05, 12: 1., 13: 1., 14: 1., 15: 1., 16: 1., 17: .9, 18: .3, 19: -.05}.get(i, 0.)       # while you look he is a statue; when you blink he is a hand's breadth nearer
    pig = {3: (0, 0, 1, 0), 4: (0, 0, 0, 0), 5: (0, 0, 1, 0), 10: (1, -6, 2, .6), 11: (3, -16, 2, -.4), 12: (4, -18, 2, .8), 13: (3, -10, 2, -.2), 14: (1, -3, 2, .7), 21: (-1, 0, 0, 0), 22: (-1, 0, 0, 0)}.get(i, (0, 0, 0, 0))
    return figure(t=t, lean=.5 * l - 5 * a, sq=1 + .006 * b - .02 * a, head=(-5 * a, 3 * a + .4 * b, -.05 * a + .015 * l2), jaw=.1 + .5 * max(0, a) * (i in (12, 13, 14, 15)), eye={0: .8, 1: .8, 2: .78, 3: .76, 7: .5, 8: .4, 18: .5, 19: .3, 20: .5, 21: .7}.get(i, 1.1 if a > .7 else .74), brow=.2 + 1.0 * a, E=(5 - 2 * a, -44), w1=mv(W1, 1.4 * l2 + 2 * a, 1.6 * b - 3 * a), w2=mv(WF, 1. * l2 + 1 * a, 1.4 * b - 3 * a), wg=.12 + .06 * l + .22 * a, pig=pig, tail=2 * l3 + 5 * a, beard=1.2 * l3 + 1.5 * a)
OPN, OPF = ((32., -120.), (50., -160.), (96., -142.), (114., -94.), (88., -44.)), ((-2., -118.), (-18., -158.), (18., -168.), (56., -150.), (60., -96.))
BAK, BAF = ((40., -112.), (74., -134.), (104., -106.), (104., -66.), (80., -30.)), ((20., -116.), (34., -148.), (62., -142.), (84., -116.), (76., -76.))
UP2 = lambda x, y, fl: dict(pigabs=(x, y), pig=(0, 0, 2, fl))
DOWN = dict(pigabs=None, pig=(0, 0, 0, 0.))
def rub(L): return tuple(L)
AT = steps(BASE, None,
    dict(lean=4, sq=.98, head=(1, 0, .06), brow=.8, eye=1., W2=(-58, -60), E2=(-39, -70), sa=-1.62, w1=mv(W1, 2, 3), w2=mv(WF, 2, 3), tail=-2, beard=-1, wg=.3),
    dict(lean=9, sq=.96, head=(2, 1, .10), brow=1.1, W2=(-46, -84), E2=(-36, -82), sa=-1.42, w1=mv(W1, 4, 6), w2=mv(WF, 4, 6), jaw=.4, tail=-4, beard=-2, pig=(0, 0, 0, 0)),
    dict(lean=15, sq=.99, head=(2, 0, .16), W2=(-24, -116), E2=(-34, -98), sa=-1.02, w1=OPN, w2=OPF, jaw=.8, wg=.6, tail=-6, beard=-3, **UP2(-22, -164, .8)),
    dict(x=-14, lean=-6, sq=1.03, head=(-1, 0, 0.), W2=(-60, -108), E2=(-40, -98), sa=-2.25, w1=mv(OPN, 6, 2), w2=mv(OPF, 6, 2), jaw=1.1, wg=.7, E=(-4, -46), W=(-24, -10), tail=4, beard=5, **UP2(-4, -182, -.5)),
    dict(x=-27, lean=-24, sq=.92, head=(-4, 3, -.10), W2=(-68, -44), E2=(-50, -66), sa=-3.52, w1=BAK, w2=BAF, brow=1.4, eye=1.2, jaw=1.2, wg=.9, E=(-10, -42), W=(-32, -5), tail=9, beard=9, chips=((-150, -34, 3.4), (-128, -52, 2.8), (-104, -40, 3.), (-164, -14, 2.4), (-92, -20, 2.4)), **UP2(8, -192, .9)),
    dict(x=-27, lean=-21, sq=.94, head=(-3, 2, -.06), W2=(-67, -46), sa=-3.46, w1=mv(BAK, -4, 4), w2=mv(BAF, -4, 4), jaw=.8, wg=.6, tail=3, beard=2, chips=((-164, -22, 3.4), (-134, -44, 2.8), (-96, -30, 3.), (-178, -3, 2.4), (-84, -6, 2.4)), **UP2(6, -186, -.4)),
    dict(x=-18, lean=-10, sq=.98, head=(-1, 1, 0.), W2=(-62, -58), E2=(-44, -72), sa=-2.7, w1=W1, w2=WF, jaw=.3, brow=.8, eye=.9, wg=.3, E=(-1, -44), W=(-23, -9), tail=-3, beard=-3, chips=((-172, -3, 3.4), (-140, -4, 2.8), (-90, -3, 3.)), **UP2(-12, -172, .7)),
    dict(x=-8, lean=-3, sq=1., head=(0, 0, .02), W2=(-60, -58), E2=(-41, -68), sa=-2.05, jaw=.15, brow=.5, wg=.2, E=(3, -44), W=(-19, -5), tail=-1, beard=-1, chips=(), **UP2(-34, -152, -.3)), dict(x=-2, lean=-.6, W2=(-60, -55), sa=-1.75, brow=.3, E=(5, -44), W=(-17, -5), tail=.5, beard=.5, eye=.85, **DOWN))
GR = STONE[1:5]
def rubble(f, x, y, n, R, k, seed=0): dust(f, CX + x, GROUND + y, n, R, k, seed, GR)
def attack(i):
    f = idle(0) if i == 0 else figure(**{**AT[i], 't': i / 10})
    if i == 4: sweep(f, CX - 60, GROUND - 92, 82, 5.3, 3.9, 16, .9, HOLY)
    if i == 5:
        sweep(f, CX - 80, GROUND - 60, 92, 4.6, 2.8, 26, 1., HOLY); q = f.tip; f.glow(blast(q[0] - 4, GROUND - 16, 30, 1.1, 3, .95) * (~f.solid), HOLY); rubble(f, q[0] - CX, -1, 10, 34, 1.1, 2)
        for a, L in ((3.3, 44), (3.7, 40), (4.2, 48), (4.9, 40), (5.6, 34)): f.glow(np.where(tube([(q[0], GROUND - 8), (q[0] + math.cos(a) * L, GROUND - 8 + math.sin(a) * L)], (3., .4), 20)[0], .85, 0) * (~f.solid), HOLY)
    if i == 6: rubble(f, f.tip[0] - CX, -3, 10, 46, .8, 2); f.glow(blast(f.tip[0] - 6, GROUND - 18, 18, .6, 6, .9) * (~f.solid), HOLY)
    return f
CRW, CRF = ((34., -102.), (62., -112.), (88., -84.), (88., -46.), (64., -14.)), ((18., -108.), (28., -136.), (54., -134.), (74., -104.), (68., -62.))
TOP, TOF = ((30., -128.), (24., -172.), (72., -170.), (108., -130.), (104., -80.)), ((-8., -124.), (-44., -158.), (-8., -178.), (36., -174.), (56., -126.))
SW1, SF1 = ((22., -132.), (-26., -176.), (30., -184.), (76., -156.), (92., -108.)), ((-34., -126.), (-110., -146.), (-116., -98.), (-92., -56.), (-50., -46.))
SW2, SF2 = ((-6., -136.), (-84., -160.), (-54., -186.), (0., -182.), (50., -140.)), ((-40., -112.), (-124., -104.), (-138., -58.), (-128., -12.), (-84., -8.))
SW3, SF3 = ((-26., -122.), (-116., -122.), (-140., -80.), (-140., -34.), (-104., -6.)), ((-42., -96.), (-122., -64.), (-128., -36.), (-122., -4.), (-84., -4.))
HV = steps(BASE, None,
    dict(lean=1, head=(-1, 1, -.04), eye=.5, brow=.6, w1=mv(W1, 1, 4), w2=mv(WF, 1, 4), beard=-1, wg=.2), dict(lean=6, sq=.92, head=(1, 4, .04), eye=1., brow=1.1, w1=CRW, w2=CRF, tail=-4, beard=-2, wg=.35, pig=(0, 0, 1, 0)),
    dict(lean=9, sq=.86, head=(2, 7, .08), jaw=.4, w1=mv(CRW, 3, 6), w2=mv(CRF, 3, 6), tail=-6, wg=.5, pig=(0, 0, 0, 0)), dict(lean=5, sq=1.02, y=4, head=(0, -2, .14), jaw=.9, w1=TOP, w2=TOF, tail=3, beard=4, wg=.75, f1=(12, 1), E=(4, -48), W=(-22, -16), fist=1, **UP2(-26, -186, .8)),
    dict(lean=8, sq=1.05, y=16, head=(0, -3, .2), jaw=1.2, eye=1.2, w1=mv(TOP, 4, -4), w2=mv(TOF, -2, -4), wg=.95, tail=6, beard=2, E=(-2, -58), W=(-32, -40), f1=(14, 3), f2=(-8, 4), **UP2(-10, -206, -.5)), dict(y=20, lean=9, w1=mv(TOP, 6, -6), w2=mv(TOF, 0, -6), wg=1., **UP2(2, -214, .9)),
    dict(x=-22, y=10, lean=-10, sq=1.02, head=(-2, 0, -.02), w1=SW1, w2=SF1, jaw=1.2, brow=1.4, tail=8, beard=6, E=(-6, -50), W=(-34, -18), wg=.9, f1=(12, 0), f2=(-14, 0), **UP2(16, -212, -.3)),
    dict(x=-34, y=0, lean=-19, sq=.95, head=(-3, 2, -.10), w1=SW2, w2=SF2, eye=1.25, wg=1., fist=0, E=(-10, -43), W=(-34, -5), tail=9, beard=9, f1=(10, 0), f2=(-12, 0), chips=((-168, -40, 3.4), (-140, -70, 2.8), (-190, -20, 3.), (-110, -40, 2.6)), **UP2(26, -204, .8)),
    dict(x=-38, lean=-23, sq=.90, head=(-4, 3, -.14), w1=SW3, w2=SF3, tail=5, beard=4, chips=((-184, -44, 3.8), (-150, -84, 3.), (-206, -10, 3.2), (-120, -90, 2.8), (-212, -50, 2.6)), **UP2(30, -198, -.4)), dict(x=-37, lean=-20, sq=.92, head=(-3, 2, -.10), w1=mv(SW3, 4, -4), w2=mv(SF3, 2, -2), jaw=.8, wg=.8, tail=1, beard=0, chips=((-196, -18, 3.8), (-158, -50, 3.), (-214, -2, 3.2), (-112, -40, 2.8), (-222, -16, 2.6)), **UP2(24, -190, .6)),
    dict(x=-26, lean=-10, sq=.97, head=(-1, 1, -.02), w1=SW2, w2=((-14., -124.), (-60., -156.), (-22., -172.), (24., -160.), (50., -112.)), jaw=.4, eye=1., brow=.8, wg=.5, E=(-2, -44), W=(-25, -9), tail=-3, beard=-3, chips=((-200, -3, 3.8), (-162, -4, 3.), (-108, -3, 2.8)), **UP2(4, -178, -.3)), dict(x=-13, lean=-3, sq=1., head=(0, 0, .03), w1=TOP, w2=mv(OPF, 0, 6), wg=.25, jaw=.2, E=(3, -44), W=(-19, -5), tail=-1, beard=-1, chips=(), brow=.4, **UP2(-26, -160, .6)), dict(x=-3, lean=0, head=(0, 0, 0), w1=mv(W1, 3, -6), w2=mv(WF, 2, -6), wg=.15, E=(5, -44), W=(-17, -5), tail=.5, beard=.5, eye=.85, brow=.25, jaw=.1, **DOWN))
def beams(f, x0, k, n=6):                                          # what falls on you when a window falls on you
    for j in range(n):
        a = CX - 62 - j * 17; b = CX + x0 - 34 + j * 17; m = poly([(a - 4, GROUND - 170), (a + 4, GROUND - 170), (b + 9, GROUND), (b - 5, GROUND)]); f.glow(np.where(m & (Y > GROUND - 150), k * np.clip((Y - GROUND + 150) / 150, 0, 1) * (.34 + .28 * (j % 2)), 0) * (~f.solid), HOLY)
def heavy(i):
    if i == 0: return idle(0)
    f = figure(**{**HV[i], 't': i / 14})
    if i in (4, 5): rubble(f, 0, -1, 9, 44, .9 - .3 * (i - 4), 3)
    if i == 7: sweep(f, CX - 30, GROUND - 80, 128, 5.1, 3.4, 16, .7, HOLY)
    if i in (8, 9):
        x = -166 if i == 8 else -176; f.glow(blast(CX + x, GROUND - 30, 34 if i == 8 else 46, 1.12, 3 + i, 1.) * (~f.solid) * (X > CX - 300), HOLY); rubble(f, x + 14, -1, 14, 58 + 10 * (i - 8), 1.3, i)
        for a, L in ((3.4, 60), (3.9, 66), (4.4, 74), (4.9, 62), (5.5, 50)): f.glow(np.where(tube([(CX + x + 10, GROUND - 8), (CX + x + 10 + math.cos(a + .2 * (i - 8)) * L, GROUND - 8 + math.sin(a + .2 * (i - 8)) * L)], (4., .5), 20)[0], .8, 0) * (~f.solid), HOLY)
    if i == 9: sparks(f, [(CX - 150 + 70 * math.cos(j * 2.4), GROUND - 60 + 66 * math.sin(j * 1.9), 1.4) for j in range(18)], HOLY)
    if i == 10: rubble(f, -160, -3, 14, 74, .9, 9); sparks(f, [(CX - 156 + 82 * math.cos(j * 2.4), GROUND - 56 + 74 * math.sin(j * 1.9), 1.) for j in range(16)], HOLY)
    return f
NI1, NI2 = ((24., -114.), (6., -158.), (54., -146.), (78., -104.), (74., -56.)), ((-6., -114.), (0., -156.), (-52., -146.), (-80., -106.), (-78., -62.))
PRAY = dict(E2=(-36, -64), W2=(-54, -56), sa=-1.60)
CT = steps(BASE, None,
    dict(lean=2, head=(1, 0, .02), eye=.6, w1=mv(W1, -2, -5), w2=mv(WF, -4, -4), brow=0.), dict(PRAY, lean=4, sq=.98, head=(3, 1, .04), eye=.5, w1=mv(NI1, 8, 8), w2=((0, -112), (2, -150), (-14, -154), (4, -134), (20, -90)), wg=.4, jaw=0., pig=(0, 0, 2, .4)),
    dict(lean=6, sq=.97, head=(4, 1, .03), w1=mv(NI1, 2, 3), w2=mv(NI2, 6, 3), wg=.8, eye=.3, st=.1, pig=(0, 0, 0, 0), tail=-4), dict(lean=7, sq=.96, head=(5, 2, .02), w1=NI1, w2=NI2, wg=.9, eye=.1, st=.5, brow=-.2, chips=((-70, -8, 2.), (70, -6, 2.))), dict(st=1., wg=0., eye=0., glint=-46., pig=(0, 0, 3, 0), chips=()), dict(glint=-12.), dict(glint=24.), dict(glint=60.),
    dict(st=.3, glint=None, eye=.5, wg=.5, pig=(0, 0, 0, 0), crack=0., lean=4, head=(3, 1, .02), chips=((-60, -70, 1.8), (50, -90, 2.), (20, -40, 1.6))), dict(st=0., lean=1, sq=1., head=(0, 0, 0), E2=(-39, -66), W2=(-59, -54), sa=-1.67, w1=mv(W1, -2, -8), w2=mv(WF, -8, -6), eye=.8, wg=.3, brow=.2, tail=0., jaw=.1, chips=((-66, -4, 1.8), (56, -10, 2.), (24, -3, 1.6))), None)
def cast(i):
    if i in (0, 11): return idle(0)
    f = figure(**{**CT[i], 't': i / 12}); k = {3: .35, 4: .75, 5: 1., 6: 1., 7: 1., 8: .85, 9: .35}.get(i, 0)
    if k:                                                          # a rose window opens in the air, behind him
        cx, cy = CX - 1, GROUND - 92; d = np.hypot(X - cx, Y - cy); an = np.arctan2(Y - cy, X - cx) + .04 * i; R = 100 * (.7 + .3 * k); u = np.abs(np.mod(an * 16 / tau, 1) - .5); air = (~f.solid) & (Y < GROUND - 1)
        petal = np.hypot((d - R * .90) / (R * .13), (u - .0) * 1.0 * tau * d / 16 / (R * .10) * 1.) ; pt = np.hypot((d - R * .90) / (R * .125), (.5 - u) * tau * d / 16 / (R * .145)); f.glow(np.where(pt < .8, k * (.50 - .22 * pt + .2 * (np.floor(an * 16 / tau) % 2)), 0) * air, HOLY); f.glow(np.where((np.abs(d - R * 1.07) < 1.3) | (np.abs(d - R * .74) < .9) | (np.abs(pt - .94) < .10), .82 * k, 0) * air, HOLY)
        for j in range(16): a = (j + .5) * tau / 16 - .04 * i; q = np.hypot(X - cx - R * 1.15 * math.cos(a), Y - cy - R * 1.15 * math.sin(a)); f.glow(np.where(q < 2.6, .9 * k, 0) * air, HOLY)
    if i == 5: rubble(f, 0, -1, 10, 60, .8, 3)
    return f
HT = steps(BASE, dict(x=9, lean=15, sq=.98, head=(3, -1, .30), jaw=1.2, eye=.2, brow=-.8, crack=.7, E=(8, -48), W=(-20, -18), fist=1, W2=(-52, -66), E2=(-37, -74), sa=-1.4, w1=mv(OPN, 6, 6), w2=mv(OPF, 6, 6), tail=-7, beard=-6, wg=.6, chips=((-62, -92, 3.), (-72, -70, 2.4), (-56, -112, 2.2), (30, -140, 2.4)), **UP2(-6, -178, .9)),
    dict(x=14, lean=20, head=(4, 1, .42), crack=1., W=(-26, -26), sa=-1.25, beard=-8, chips=((-78, -98, 3.), (-90, -66, 2.4), (-66, -126, 2.2), (44, -150, 2.4)), **UP2(8, -192, -.5)), dict(x=11, lean=10, sq=.97, head=(2, 1, .14), jaw=.5, eye=.6, crack=.8, E=(6, -44), W=(-16, -6), fist=0, W2=(-56, -56), E2=(-39, -68), sa=-1.6, w1=mv(W1, 5, 8), w2=mv(WF, 5, 8), tail=3, beard=3, wg=.4, chips=((-92, -62, 3.), (-104, -30, 2.4), (-74, -84, 2.2), (56, -110, 2.4)), **UP2(16, -186, .8)),
    dict(x=7, lean=4, sq=.98, head=(0, 1, .02), jaw=.1, eye=1., brow=1.2, crack=.5, sa=-1.68, W2=(-60, -54), E2=(-40, -66), w1=mv(W1, 2, 4), w2=mv(WF, 2, 4), tail=1, beard=1, chips=((-102, -10, 3.), (-116, -3, 2.4), (-82, -30, 2.2), (64, -50, 2.4)), **UP2(6, -172, -.3)), dict(x=3, lean=1, sq=1., crack=.25, brow=.9, w1=W1, w2=WF, chips=((-104, -3, 3.), (-86, -3, 2.2), (68, -3, 2.4)), wg=.2, **UP2(-14, -158, .7)), dict(x=1, lean=0., crack=0., brow=.5, chips=(), wg=.12, W=(-17, -5), E=(5, -44), pigabs=(-32, -146), pig=(0, 0, 2, -.2)), None)
def hurt(i): return idle(0) if i == 6 else figure(**{**HT[i], 't': i / 7})
DT = steps(BASE, dict(HT[0]), dict(HT[1]), dict(x=11, lean=6, sq=.97, head=(1, 2, .08), jaw=.7, eye=1., brow=-1., crack=.9, E=(6, -44), W=(-16, -6), fist=0, W2=(-57, -55), E2=(-39, -67), sa=-1.62, w1=mv(W1, 3, 12), w2=mv(WF, 3, 12), wg=.5, panes=0b000010, chips=((-92, -40, 3.), (-104, -12, 2.4), (60, -60, 2.4)), **UP2(14, -184, .8)),
    dict(x=10, lean=-3, sq=.98, head=(-1, 1, -.04), jaw=.9, eye=1.1, crack=1., E=(-14, -56), W=(-42, -46), fist=2, w1=mv(W1, 2, 18), w2=mv(WF, 2, 16), wg=.6, panes=0b100110, chips=((-98, -3, 3.), (66, -10, 2.4), (76, -52, 2.8)), **UP2(8, -172, -.4)),
    dict(st=.6, eye=.35, wg=.3, jaw=.9, panes=0b101110, chips=((66, -3, 2.4), (78, -8, 2.8)), **UP2(-12, -160, .6)), dict(st=1., eye=0., wg=0., r=.03, panes=0b111111, chips=(), **DOWN), dict(r=.15), dict(r=.42, **UP2(28, -160, .9)), dict(r=.86, panes=63, chips=((-20, -30, 3.), (30, -60, 3.)), **UP2(26, -150, -.4)),
    dict(heap=1., eye=.7, chips=((-50, -30, 3.), (110, -34, 3.4), (60, -84, 3.), (16, -70, 2.6)), staff=0, r=0., x=0, **UP2(20, -124, .8)), dict(eye=.35, chips=((-66, -3, 3.), (124, -3, 3.4), (100, -20, 3.)), pigabs=(-8, -40), pig=(0, 0, 2, -.3)), dict(eye=.1, chips=((-66, -3, 3.), (124, -3, 3.4)), pigabs=None, pig=(0, 0, 0, 0)), dict(eye=0.), dict(eye=0., pig=(0, 0, 1, 0)), dict(pig=(0, 0, 0, 0)))
def death(i):
    f = figure(**{**DT[min(i, len(DT) - 1)], 't': i / 17})
    if i in (3, 4, 5): sparks(f, [(CX + 40 + 30 * math.cos(j * 2.4), GROUND - 80 + (i - 3) * 22 + 20 * math.sin(j * 1.9), 1.) for j in range(6)], HOLY)
    if i in (9, 10, 11): rubble(f, 32, -1 - 3 * (i - 9), 15, 78 + 8 * (i - 9), 1.5 - .4 * (i - 9), 3)
    f.gone = {12: .10, 13: .30, 14: .58, 15: .86, 16: 9}.get(i, 0); return f
CLIPS = dict(idle=(idle, 24), attack=(attack, 10), cast=(cast, 12), hurt=(hurt, 7), death=(death, 17), heavy=(heavy, 14)); STRIKES = dict(attack=[5], heavy=[8]); VOICE, LIGHT, BITS, HEAVY_VOICE = 'gargoyle', HOLY, STONE, 'colossus_hammer'
