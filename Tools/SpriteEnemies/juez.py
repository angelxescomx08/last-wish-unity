"""Juez de los Condenados: nobody has ever seen him out of the bench. The horns are his; the curls, on loan; and those already sentenced listen to the next one from downstairs."""
import kit; CANVAS = (480, 288, 296, 264); kit.canvas(*CANVAS)
from kit import *
WOOD = ramp('1b0c16', '44191f', '78302a', 'b0563a', 'e29a62'); GOLD = ramp('42200e', '9a6218', 'e2a834', 'ffe07e', 'fffbdc'); ROBE = ramp('09080f', '1b1927', '343247', '58586f', '8e90a6'); WIG = ramp('454a68', '8a90ac', 'c4cad6', 'ececec', 'ffffff'); SKIN = ramp('24231f', '575a3e', '90925c', 'c8c688', 'f0ebbc'); HORN = ramp('1e1520', '4e3a40', '8c6e62', 'c8ac8c'); CRIM = ramp('3a0a1a', '94182c', 'dc3c3e', 'ff8c74')
LAW = ramp('5a0c22', 'c81c38', 'ff5048', 'ffb08c', 'fff4e0'); SOUL = ramp('0f4a34', '2cb468', '96f09a', 'f2ffe0')
PALETTE = WOOD + GOLD + ROBE + WIG + SKIN + HORN + CRIM
#  b: the bench (x, height of the jump, tilt); tr: how far he leans out of it, or stands up; head; e1, w1, ga: the arm of the gavel and where it points; grip: he holds it; loose: where it is when nobody does (x, y, angle); e2, w2, h2: the other hand (0 on the desk, 1 fist, 2 open, 3 with the cup)
#  low: he has gone down behind the desk; over: he hangs over the front; back: the near arm goes behind the head; wig: how far it has slipped (x, y, turn), 0 at the end if he has lost it; wl: the curls arrive late; spec: the glasses jump; paper: how the sentence waves and how long it is; sign: court is out; cell: how the ones inside look; free: they get out
BASE = dict(b=(0., 0., 0.), tr=(0., 0.), head=(0., 0., -.05), e1=(35., -69.), w1=(49., -84.), ga=-1.36, grip=1, loose=None, e2=(-35., -77.), w2=(-45., -70.), h2=0, low=0, over=0, back=0, jaw=0., eyes=.8, brow=.5, look=0., wig=(0., 0., 0.), bald=0, wl=0., spec=(0., 0., 0.), paper=(0., 1.), sign=0., cell=(0., 1.), free=(), tap=0., crack=0., feet=(0., 0., 0.), t=0., boards=0., hair=None)
def figure(**kw):
    p = dict(BASE); p.update(kw); f = Fig(); bx, by, br = p['b']; cb, sb = math.cos(br), math.sin(br); T = p['t']; low_ = p['boards']
    B = lambda q: (CX + bx + q[0] * cb - (q[1] * .90 + 24) * sb, min(GROUND + .5, GROUND - by - 24 + q[0] * sb + (q[1] * .90 + 24) * cb + low_ * max(0, 0 - q[1] - 12) * .6)) + tuple(q[2:]); BB = lambda *L: [B(q) for q in L]; tx, ty = p['tr']; J = lambda q: B((q[0] + tx, q[1] + ty) + tuple(q[2:])); JJ = lambda *L: [J(q) for q in L]
    # --- the trunk: a black robe with somebody inside, presumably
    def trunk():
        g = 1 if p['over'] else 0
        m = f.form([B((-22 + tx * .16, -64 + 4 * g)), J((-18, -80)), J((-10, -92)), J((6, -96)), J((22, -93)), J((34, -84)), B((40 + tx * .16, -62 + 2 * g)), B((10 + tx * .1, -56))], ROBE, 13, .04, .06)
        for a, b, c, d in ((2, 4, 6, 0), (14, 17, 18, 0), (24, 28, 31, 0), (18, 21, 23, 3)): f.stroke([J((a, -90)), ((J((b, -78))[0] + B((c, -70))[0]) / 2, (J((b, -78))[1] + B((c, -70))[1]) / 2), B((c + tx * .12, -64))], ROBE[d], .9 if d == 0 else .6, m)
        f.form([J((-12, -88)), J((-3, -91)), J((4, -80)), B((4 + tx * .14, -65)), B((-8 + tx * .14, -65)), J((-9, -78))], CRIM, 3, .02)
    def lion(x, y, lo):                                              # it walks, when it must
        q = B((x, -13)); g = (CX + bx + x * cb + p['feet'][y] , min(GROUND, B((x, 0))[1])); f.form([(q[0] - 6, q[1] - 2), (q[0] + 6, q[1] - 2), (g[0] + 7, g[1] - 7), (g[0] + 7, g[1] + .5, 1), (g[0] - 9, g[1] + .5, 1), (g[0] - 9.6, g[1] - 5), (g[0] - 5, g[1] - 9)], GOLD, 5, lo); [f.stroke([(g[0] - 6.6 + 3.7 * k, g[1] - 5.4), (g[0] - 7 + 3.7 * k, g[1] - .4)], GOLD[0], .6) for k in range(4)]
    def bench():
        lion(40, 2, -.2); f.slab(BB((26, -60), (26, -10), (45, -14), (47, -64)), WOOD, .30, .1, .1); [f.stroke(BB(*L), GOLD[1], .7) for L in (((30, -56), (30, -16)), ((30, -16), (42, -18)), ((42, -18), (43, -59)), ((43, -59), (30, -56)))]; [f.stroke(BB(*L), GOLD[2], .7) for L in (((36.4, -52), (36, -26)), ((31.6, -47), (36.4, -50), (41, -49)), ((31.4, -47), (31.4, -39)), ((41, -49), (41, -41)), ((33, -25), (39.6, -26)))]; [f.form(BB((x - 2.6, y), (x + 2.6, y - .4), (x, y + 3)), GOLD, 2, .1) for x, y in ((31.4, -39), (41, -41))]
        lion(-32, 0, .06); lion(18, 1, .0)
        m = f.form(BB((-40, -61, 1), (-38, -9, 1), (26, -9, 1), (27, -61, 1)), WOOD, 5, -.03, .0, add=.16 * (noise(X * .12, Y * .7, 14) - .5)); f.slab(BB((-42, -14), (-42, -8), (28, -8), (28, -14)), WOOD, .62, .2, .2); f.stroke(BB((-41, -13.2), (27, -13.2)), GOLD[2], .8)
        for x0, x1 in ((-37, -30), (18, 25)): f.slab(BB((x0, -58), (x0, -16), (x1, -16), (x1, -58)), WOOD, .66, .3); [f.stroke(BB((x0 + 2.2 * k + 1.6, -55), (x0 + 2.2 * k + 1.6, -19)), WOOD[1], .6) for k in range(3)]; f.slab(BB((x0 - 1, -59), (x0 - 1, -55), (x1 + 1, -55), (x1 + 1, -59)), GOLD, .5, .3); f.slab(BB((x0 - 1, -19), (x0 - 1, -15), (x1 + 1, -15), (x1 + 1, -19)), GOLD, .46, .3)
        # the cell: those of this morning
        w = f.form(BB((-27, -18, 1), (-27, -42), (-22, -52), (-6, -56), (10, -52), (15, -42), (15, -18, 1)), GOLD, 3, -.02); o = f.form(BB((-24, -20, 1), (-24, -41), (-19, -49), (-6, -52.6), (7, -49), (12, -41), (12, -20, 1)), ROBE, 3, -.5)
        lk, op = p['cell']
        if op > .02:
            for k, (x, y, z) in enumerate(((-16.5, -34, 1.), (-2.6, -39, .95), (4.6, -29, 1.05), (-9.5, -27, .9))):
                e = op * (0. if (T * 24 + k * 7) % 24 < 1.5 else 1.)
                for u in (-1.6, 1.6): q = B((x + u + .9 * lk, y + .5 * math.sin(tau * T + k))); f.glow(np.where((np.hypot((X - q[0]) / (1.25 * z), (Y - q[1]) / (2.1 * z * max(.1, e))) < 1) & o, .56, 0), SOUL)
        for x in (-20, -13, -6, 1, 8):
            if not (p['free'] and x in (-13, -6, 1)): f.limb(BB((x, -51 + abs(x + 6) * .14), (x, -20)), (1.3, 1.3), ROBE, .25, n=14)
            else: f.limb(BB((x, -51 + abs(x + 6) * .14), (x + (x + 6) * .3 - 1.5, -44), (x + (x + 6) * .9 - 3, -40)), (1.3, 1.2), ROBE, .25, n=12); f.limb(BB((x, -20), (x + (x + 6) * .5, -26)), (1.3, 1.2), ROBE, .25, n=10)
        if not p['free'] and op > .3: [(f.form(BB((x - 2.4, y), (x - 2, y - 3.4), (x + 2, y - 3.4), (x + 2.6, y), (x + 2, y + 2.4), (x - 2, y + 2.4)), SKIN, 2, -.12), f.stroke(BB((x - 1.6, y - 1), (x + 1.8, y - 1)), SKIN[1], .5)) for x, y in ((-20, -25), (1, -34), (8, -24))]
        for u, s in ((-1, 1), (1, -1)): f.form(BB((-6, -58), (-6 + u * 7, -61.6), (-6 + u * 15, -58.6, 1), (-6 + u * 8, -57)), GOLD, 2, .1)
        q = B((-6, -58))[:2]; f.orb(q[0], q[1], 4., 4., CRIM, .1); f.flat(np.hypot(X - q[0] + 1, Y - q[1] + 1) < 1., CRIM[3])
        f.form(BB((-47, -60, 1), (-48, -66.5, 1), (30, -66.5, 1), (51, -70.5, 1), (51, -64, 1), (30, -60, 1)), WOOD, 3, .16); f.stroke(BB((-47, -65.6), (30, -65.6), (50, -69.4)), WOOD[4], .7); f.stroke(BB((-46, -60.6), (30, -60.6), (50, -64.4)), GOLD[2], .8)
        if p['crack'] > .05: [f.stroke(BB(*L), WOOD[0], 1.1, m) for L in (((-10, -60), (-16, -52), (-12, -44)), ((20, -10), (14, -20), (20, -32)), ((-34, -40), (-28, -30), (-34, -20)))]
    # --- the sentence, and it is not a short one
    def paper():
        wv, L = p['paper']; n = 9; P = [(-47 + 2.2 * math.sin(k * .9 + wv) * (k / n) * 1.6 - .5 * k, -67 + 6.4 * k * L) for k in range(n)]; a = [B((x - 7.5, y)) for x, y in P]; b = [B((x + 7.5, y + .8)) for x, y in P]; m = poly([(x, min(GROUND - .4, y)) for x, y in a + b[::-1]]); f.part(m, WIG, relief(m, 4) + .10 + .10 * np.sin((Y - GROUND) * .33 - wv))
        for k in range(1, n - 1): f.stroke([(a[k][0] + 2.6, a[k][1] - 1), (b[k][0] - 2.6 - 2.5 * (k % 3), b[k][1] - 1)], WIG[0], .5, m); f.stroke([(a[k][0] + 2.6, a[k][1] + 2), (b[k][0] - 2.6 - 3 * ((k + 1) % 2), b[k][1] + 2)], WIG[1], .5, m)
        e = ((a[-1][0] + b[-1][0]) / 2, min(GROUND - 3, a[-1][1])); f.orb(e[0], e[1], 8.6, 3., WIG, .04); f.flat((np.hypot((X - e[0] - 6.6) / 1.6, (Y - e[1]) / 1.8) < 1), WIG[1]); q = B((P[6][0] + 2.6, P[6][1]))
        if q[1] < GROUND - 8: f.orb(q[0], q[1], 3.8, 3.8, CRIM, .1); f.flat(np.abs(np.hypot(X - q[0], Y - q[1]) - 1.9) < .5, CRIM[0]); [f.stroke([q[:2], (q[0] + u, q[1] + 8)], CRIM[1], .9) for u in (-2, 2.6)]
    # --- the gavel: oak, gold, and a dent for every case
    def gavel(q, a):
        c, s = math.cos(a), math.sin(a); M = lambda *L: [(q[0] + u * c - v * s, min(GROUND + .4, q[1] + u * s + v * c)) + tuple(w) for u, v, *w in L]; f.limb(M((-13, 0), (0, 0), (24, 0)), (2.3, 2.5, 2.9), WOOD, .2, n=30); f.limb(M((-14, 0), (-11.6, 0)), (3.3, 3.3), GOLD, .1, n=6); f.limb(M((17, 0), (21, 0)), (3.8, 3.8), GOLD, .06, n=6)
        f.form(M((22, -20, 1), (40, -20, 1), (42, -14), (40.6, 0), (42, 14), (40, 20, 1), (22, 20, 1), (20, 14), (21.4, 0), (20, -14)), WOOD, 8, .12, .22, 3)
        for v in (-1, 1): f.form(M((20.4, 11 * v), (42, 11 * v), (42, 15.4 * v), (20.4, 15.4 * v)), GOLD, 3, .08); f.form(M((22, 19 * v, 1), (40, 19 * v, 1), (39.4, 22 * v), (22.6, 22 * v)), GOLD, 2, -.04)
        for u, v in ((26, -4), (34, 5), (30, 1)): z = M((u, v))[0]; f.flat(np.hypot(X - z[0], Y - z[1]) < 1.1, WOOD[1])
        return M((31, 0))[0], M((31, -21))[0], M((31, 21))[0]
    def hand(q, d, kind=1, lo=.06):
        c, s = math.cos(d), math.sin(d); M = lambda *L: [(q[0] + u * c - v * s, min(GROUND, q[1] + u * s + v * c)) for u, v in L]; f.form(M((-4, -4), (2, -5.6), (6, -4.4), (7, 0), (6, 4.6), (1, 5.4), (-4, 4)), SKIN, 4, lo)
        for k in range(4):
            v = -4 + 2.7 * k
            if kind == 1: f.stroke(M((6.8, v), (1, v * .9)), SKIN[1], .55)
            else: f.limb(M((5, v), (11, v * 1.35), (17 - abs(k - 1.4), v * 1.7 - 1)), (1.9, 1.6, 1.2), SKIN, lo + .04, n=16); f.limb(M((16.6 - abs(k - 1.4), v * 1.68 - 1), (21 - abs(k - 1.4), v * 1.9)), (1.1, .4), HORN, .1, n=8)
    def sleeve(a, b, c, lo, hang):                                   # black cloth to hide an ace, or a warrant
        u = math.atan2(c[1] - b[1], c[0] - b[0]); n = (-math.sin(u), math.cos(u)); n = n if n[1] > 0 or abs(n[1]) < .2 and n[0] > 0 else (-n[0], -n[1]); u0 = math.atan2(b[1] - a[1], b[0] - a[0]); n0 = (-math.sin(u0), math.cos(u0)); n0 = n0 if n0[0] * n[0] + n0[1] * n[1] > 0 else (-n0[0], -n0[1])
        f.limb([(b[0] * .5 + c[0] * .5, b[1] * .5 + c[1] * .5), c], (4.4, 3.6), SKIN, lo, n=14); w = (b[0] * .24 + c[0] * .76, b[1] * .24 + c[1] * .76)
        m = f.form([(a[0] - n0[0] * 9, a[1] - n0[1] * 9), ((a[0] + b[0]) / 2 - n0[0] * 8.6, (a[1] + b[1]) / 2 - n0[1] * 8.6), (b[0] - (n[0] + n0[0]) * 3.6 + 3 * math.cos(u0), b[1] - (n[1] + n0[1]) * 3.6 + 3 * math.sin(u0)), (w[0] - n[0] * 5.6, w[1] - n[1] * 5.6), (w[0] + n[0] * 5 + 1 * math.cos(u), w[1] + n[1] * 5 + 1), (w[0] + n[0] * 8 + hang * .4, w[1] + n[1] * 8 + 9, 1), ((w[0] + b[0]) / 2 + n[0] * 9 + hang * .3, (w[1] + b[1]) / 2 + n[1] * 9 + 8), (b[0] + n[0] * 6, b[1] + n[1] * 6 + 3), ((a[0] + b[0]) / 2 + n0[0] * 9, (a[1] + b[1]) / 2 + n0[1] * 9), (a[0] + n0[0] * 9, a[1] + n0[1] * 9)], ROBE, 8, lo)
        f.stroke([(w[0] - n[0] * 5, w[1] - n[1] * 5), (w[0] + n[0] * 5, w[1] + n[1] * 5 + 1), (w[0] + n[0] * 8 + hang * .4, w[1] + n[1] * 8 + 9)], CRIM[2], 1.3, m); f.stroke([a, (b[0] + n[0] * 1, b[1] + n[1] * 1), ((b[0] + w[0]) / 2 + n[0] * 5, (b[1] + w[1]) / 2 + n[1] * 5 + 3)], ROBE[0], .9, m); f.stroke([(a[0] - n0[0] * 6, a[1] - n0[1] * 6), ((a[0] + b[0]) / 2 - n0[0] * 6, (a[1] + b[1]) / 2 - n0[1] * 6)], ROBE[4], .7, m)
    W1, W2 = J(p['w1']), (B if p['h2'] == 0 else J)(p['w2'])
    def near():
        if p['grip']: f.head_ = gavel(W1, p['ga'] + br)
        b = J(p['e1']); sleeve(J((24, -86)), b, W1, .06, -3 * p['wl']); hand(W1, (p['ga'] + br + math.pi / 2) if p['grip'] else math.atan2(W1[1] - b[1], W1[0] - b[0]), 1 if p['grip'] else 2)
    def far():
        b = J(p['e2']); sleeve(J((-10, -86)), b, W2, -.05, -3 * p['wl']); d = math.atan2(W2[1] - b[1], W2[0] - b[0])
        if p['h2'] == 0:                                             # four nails that drum on the desk
            f.form([(W2[0] - 6, W2[1] - 2), (W2[0] - 2, W2[1] - 5), (W2[0] + 5, W2[1] - 4), (W2[0] + 6, W2[1] + 2), (W2[0], W2[1] + 4), (W2[0] - 6, W2[1] + 3)], SKIN, 3, .08)
            for k in range(4): z = 2.4 * max(0, math.sin(p['tap'] - .8 * k)) if p['tap'] else 0; x = W2[0] - 6 + 3.3 * k; f.limb([(x, W2[1]), (x - 1.6, W2[1] + 4 - 1.5 * z), (x - 1.4, W2[1] + 9 - 2 * z)], (1.9, 1.7, 1.2), SKIN, .12, n=14); f.limb([(x - 1.4, W2[1] + 9 - 2 * z), (x - 1.2, W2[1] + 13 - 2 * z)], (1.1, .4), HORN, .1, n=8)
        elif p['h2'] == 3:                                           # ten minutes, with two lumps
            hand(W2, d, 1); x, y = W2[0] - 8, W2[1] - 3; f.form([(x - 7, y - 6, 1), (x - 5.6, y + 1), (x - 2, y + 4), (x + 3, y + 4), (x + 6, y + 1), (x + 7, y - 6, 1)], WIG, 4, .1); f.form([(x - 7, y - 6), (x, y - 8), (x + 7, y - 6), (x, y - 4.4)], WIG, 2, .1); f.flat(ring([(x - 5, y - 6), (x, y - 7.2), (x + 5, y - 6), (x, y - 5)]), WOOD[1]); f.stroke([(x - 5.6, y - 2), (x + 5.8, y - 2)], CRIM[2], .7); f.limb([(x + 9, y + 2), (x + 14, y - 3), (x + 15, y - 8)], (1.6, 1.4, 1.), SKIN, .1, n=12)
        else: hand(W2, d, p['h2'])
    # --- head: long sentences have pulled it down
    def head():
        hx_, hy_, r = p['head']; r += br; oh = J((-15 + hx_, -108 + hy_)); c, s = math.cos(r), math.sin(r); K = lambda *L: [(oh[0] + (q[0] * c - q[1] * s) * 1.08, min(GROUND + .4, oh[1] + (q[0] * s + q[1] * c) * 1.08)) + tuple(q[2:]) for q in L]; j = p['jaw'] * 6; wx, wy, wr = p['wig']; cw, sw_ = math.cos(wr), math.sin(wr); G = lambda *L: K(*[(q[0] * cw - (q[1] + 10) * sw_ + wx, q[0] * sw_ + (q[1] + 10) * cw - 10 + wy) + tuple(q[2:]) for q in L]); wl = p['wl']
        def horn(L, lo): f.limb(K(*L), (5.6, 5.4, 4.8, 4, 2.8, 1.2), HORN, lo, n=50); C = curve(K(*L), np.linspace(.08, .9, 9)); D = np.gradient(C, axis=0); [f.stroke([(q[0] - d[1] / (np.hypot(*d) + .01) * 4.4, q[1] + d[0] / (np.hypot(*d) + .01) * 4.4), (q[0] + d[1] / (np.hypot(*d) + .01) * 4.4, q[1] - d[0] / (np.hypot(*d) + .01) * 4.4)], HORN[0], .55) for q, d in zip(C, D)]
        def curl(x, y, rx, ry, lo): q = G((x, y))[0]; f.orb(q[0], q[1], rx, ry, WIG, lo, r + wr); z = G((x + .6, y + .4))[0]; f.stroke([(z[0] - rx * .5, z[1] + .3), (z[0], z[1] - ry * .30), (z[0] + rx * .45, z[1] + .5), (z[0], z[1] + ry * .4)], WIG[1], .5)
        on = not p['bald']
        horn(((-11, -16), (-20, -22), (-28, -18), (-30, -9), (-24, -4), (-20, -9)), -.14)
        if on:
            f.form(G((-15, -10), (-21, 0), (-23, 16), (-21, 30), (-11, 32), (-6, 10)), WIG, 5, -.2); [curl(-17.6 - .4 * k + .5 * wl * k / 4, -4 + 7.4 * k, 6.4, 4.4, -.14) for k in range(5)]
            f.form(G((6, -10), (20, -10), (25, 4), (27 + wl * .5, 24), (26 + wl, 42), (12 + wl, 44), (8, 24)), WIG, 6, -.18)
        # bands of the law
        for u in (-1, 1): f.form(K((-3 + 2 * u, 24), (-3 + 6 * u, 25), (-3 + 8 * u - 1, 41), (-3 + 1.4 * u, 42)), WIG, 2, .06)
        h = f.form(K((-13, -10), (0, -14), (12, -10), (14, 4), (17, 14), (14, 25 + j * .5), (4, 28 + j), (-6, 29 + j), (-14, 25 + j * .7), (-18, 16), (-15, 4)), SKIN, 9, .03, .10)
        if p['bald']: f.form(K((-14, -8), (-12, -20), (0, -25), (11, -20), (14, -8), (0, -6)), SKIN, 9, .10, .06); f.ink(poly(K((-12.6, -10), (12.6, -10), (12.6, -5), (-13.4, -5))) & f.solid & h, SKIN, .62); [f.stroke(K((x, -23), (x + 2 * math.sin(x), -29), (x + 4, -31 + abs(x) * .3)), WIG[2], .5, np.ones((H, W), bool)) for x in (-5, 0, 5)]; f.stroke(K((-6, -16), (0, -17.4), (7, -16)), SKIN[1], .6)
        for a, b_, c_ in (((-14, 8), (-15.4, 15), (-12, 22)), ((10, 10), (12.6, 17), (10, 24)), ((-10, 7), (-7.6, 8.6), (-4.4, 7.6)), ((1, 7.6), (5, 9), (9, 7))): f.stroke(K(a, b_, c_), SKIN[1], .75, h)
        if j > .8: f.flat(ring(K((-11, 20), (-4, 17.8), (5, 20), (4, 23 + j), (-4, 25 + j), (-10, 23 + j))), SKIN[0]); f.teeth(K((-10, 19.8))[0], K((4, 19.8))[0], 5, 2.6, WIG, .8); f.form(K((-7, 23 + j * .8), (-3, 21.4 + j * .7), (2, 23 + j * .8), (-3, 24.8 + j)), CRIM, 2, .1)
        else: f.stroke(K((-13, 22.6), (-9.6, 19.4), (-3.6, 18), (3, 19.4), (7.6, 23)), SKIN[0], .95); f.stroke(K((-8, 22.4), (-3.4, 21), (2, 22.4)), SKIN[4], .6, h)
        for x, w, sl in ((-10, 3., .5), (4.4, 3.8, -.46)):
            q = K((x, -1))[0]; f.flat((np.hypot((X - q[0]) / (w + 1.8), (Y - q[1]) / 4.6) < 1), SKIN[0]); f.eye(q[0], q[1] + .4, w, 3.1, LAW, p['eyes'], sl * (1 + .8 * p['brow']) + r, SKIN[0], look=(-.8 + p['look'], .6)) if p['eyes'] > .1 else f.stroke(K((x - w, .4), (x, 1.4), (x + w, .4)), SKIN[2], .7)
            g = 1 if x < 0 else -1; b_ = 1.8 * p['brow']; f.form(K((x - 6 * g, -9 - b_ * .5), (x - 1 * g, -8.6), (x + 5 * g, -4.6 + b_ * .6), (x + 4 * g, -2.4 + b_ * .6), (x - 1 * g, -5), (x - 5 * g, -5.4 - b_ * .3), (x - 8 * g, -4.6 - b_, 1)), WIG, 2, -.02)
        f.form(K((-4, -4), (-8, 4), (-13, 11), (-12.6, 16), (-7, 17.6), (-1.6, 15), (0, 8), (0, -2)), SKIN, 4, .18); f.stroke(K((-9, 8), (-6, 1)), SKIN[4], .8); q = K((-9.4, 15.6))[0]; f.flat((np.abs(X - q[0]) < 1.4) & (np.abs(Y - q[1]) < .8), SKIN[0]); q = K((9.4, 14))[0]; f.orb(q[0], q[1], 1.6, 1.6, SKIN, .2)
        # half-moons, halfway down the nose, to look at you over them
        ox, oy, orr = p['spec']; S = lambda *L: K(*[(q[0] * math.cos(orr) - q[1] * math.sin(orr) + ox, q[0] * math.sin(orr) + q[1] * math.cos(orr) + oy) for q in L]); solid = np.ones((H, W), bool)
        for x, w in ((-12.4, 4.6), (3., 5.6)): L = S((x - w, 5), (x - w * .8, 8.4), (x, 10.4), (x + w * .8, 8.4), (x + w, 5)); f.flat(ring(S((x - w, 5.4), (x, 10), (x + w, 5.4), (x, 5))) & (BAYER < .4), WIG[4]); f.stroke(L, GOLD[2], .75, solid); f.stroke(S((x - w, 5), (x + w, 5)), GOLD[3], .55, solid)
        f.stroke(S((-7.8, 5.4), (-5, 3.4), (-2.6, 5.4)), GOLD[2], .7, solid)
        if on:                                                       # four generations of horsehair
            f.form(G((-17, 0), (-18, -12), (-13, -21), (-5, -25), (-2, -19), (-5, -12), (-12, -8), (-13.6, -1)), WIG, 6, .04); f.form(G((-5, -25), (5, -26), (16, -20), (21, -9), (20, 2), (14, 2), (12.6, -7), (5, -11), (-5, -12), (-2.6, -19)), WIG, 7, .06)
            for L in (((-6, -22), (-12, -16), (-15, -7)), ((-1, -20), (7, -17), (13.6, -9)), ((2, -23.4), (12, -18), (17.6, -8))): f.stroke(G(*L), WIG[1], .6)
            f.stroke(G((-4.6, -25), (-2, -18), (-4.4, -12.4)), WIG[0], .8); [curl(19 + .9 * k + wl * k / 5, 5 + 7.6 * k, 7.4, 4.8, .06 - .02 * k) for k in range(6)]; [curl(9.6 + .8 * k + wl * k / 5, 26 + 7.6 * k, 5.2, 4.2, -.06) for k in range(3)]
        horn(((13, -17), (23, -23), (32, -18), (34, -8), (27, -3), (22, -9)), .06); f.K = K
    if p['back']: near()
    if not p['over'] and p['low'] < 2: trunk()
    if p['low'] == 1:
        head()
        if p['h2'] == 3: far()
    bench(); paper()
    if p['over']: trunk()
    if p['sign'] > .02:                                              # court is adjourned
        z = p['sign']; o = B((-6, -60)); a = .25 * p['wl']; c, s = math.cos(a), math.sin(a); M = lambda *L: [(o[0] + u * c - v * s, o[1] + (u * s + v * c) * z) for u, v in L]; f.stroke(M((-14, 9), (0, 0), (14, 9)), GOLD[1], .8); f.form([q + (1,) for q in M((-22, 8), (22, 8), (22, 40), (-22, 40))], WIG, 4, -.04); q = M((-8, 24))[0]; d = np.hypot(X - q[0], (Y - q[1]) / z)
        f.flat(d < 10.4, ROBE[0]); f.flat(d < 9, WIG[4]); f.glow(np.where((d < 8.4) & (((np.arctan2(Y - q[1], X - q[0]) + math.pi / 2) % tau) < tau / 6 * (1 if True else 0)), .55, 0), LAW); f.stroke([q, (q[0], q[1] - 7 * z)], ROBE[0], .7); f.stroke([q, (q[0] + 5 * math.cos(-.52), q[1] + 5 * math.sin(-.52) * z)], ROBE[0], .7)
        [f.stroke(M(*L), CRIM[1], 1.1) for L in (((8, 18), (8, 31)), ((13, 19), (13, 30)), ((18, 19), (18, 30)), ((13, 18), (18, 18)), ((13, 31), (18, 31)))]
    if p['loose']: f.head_ = gavel((CX + p['loose'][0], GROUND + p['loose'][1]), p['loose'][2])
    if not p['low']:
        far()
        if p['grip'] != -1 and not p['back']: near()
        head()
    if p['hair']: periwig(f, *p['hair'])
    for k, (x, y, z) in enumerate(p['free']):                        # good behaviour
        x, y = CX + x, GROUND + y; g = tongue(x, y + 7 * z, 25 * z, 7.4 * z, 5 * math.sin(k + 9 * T), .3 * k + 2 * T); f.glow(g * .52, SOUL)
        for u in (-2.4, 2.4): f.lit[(np.hypot((X - x - u * z) / 1.3, (Y - y) / (2. * z)) < 1)] = False; f.flat(np.hypot((X - x - u * z) / 1.3, (Y - y) / (2. * z)) < 1, ROBE[0])
        f.flat(np.hypot((X - x) / 2.2, (Y - y - 4.4 * z) / 1.4) < 1, ROBE[0])
    f.p = p; f.B = B; f.J = J; return f
def periwig(f, x, y, a, fl=0.):                                         # a hundred and thirty years of horsehair, on its own at last
    c, s = math.cos(a), math.sin(a); G = lambda *L: [(CX + x + u * c - v * s, min(GROUND + .3, GROUND + y + (u * s + v * c) * (1 - .3 * fl))) + tuple(w) for u, v, *w in L]
    f.form(G((-20, -4), (-24 - 5 * fl, 14), (-26 - 8 * fl, 32), (-10 - 5 * fl, 34), (-6, 14), (8, 14), (12 + 5 * fl, 36), (28 + 8 * fl, 34), (25 + 5 * fl, 14), (21, -4)), WIG, 7, -.16)
    for z in (-1, 1):
        for k in range(5): q = G((z * (18 + .7 * k + 1.7 * fl * k), 2 + 7.4 * k))[0]; f.orb(q[0], q[1], 7.2, 4.8, WIG, .02 - .02 * k, a); f.stroke([(q[0] - 3.4, q[1] + .4), (q[0], q[1] - 1.2), (q[0] + 3, q[1] + .8), (q[0], q[1] + 2)], WIG[1], .5)
    f.form(G((-20, 0), (-17, -13), (-6, -20), (6, -20), (17, -13), (21, 0), (10, 3), (0, -1), (-10, 3)), WIG, 8, .06); f.stroke(G((-1, -20), (1, -10), (0, -2)), WIG[0], .8)
    for z in (-1, 1): f.stroke(G((z * 4, -17), (z * 11, -11), (z * 15, -2)), WIG[1], .6)
def wrath(f, n, k, seed, r=LAW):                                         # the majesty of the court, from outside
    m = f.solid.copy(); hot = np.zeros((H, W))
    for j in range(n): g = grow(m); e = g & ~m & (noise(X * .20 + seed * .8, Y * .10 + seed * 1.1, 23) > .08 + .8 * j / n); hot[e] = k * (1.4 - j / n); m = m | e
    f.glow(hot * (~f.solid) * (Y < GROUND), r)
def heard(f, x, y, R, k):                                                # it is heard all over hell
    for j, q in enumerate(R): d = np.hypot(X - x, (Y - y) * 1.1); an = np.arctan2(Y - y, X - x); f.glow(np.where((np.abs(d - q) < 1.5 - .3 * j) & (np.sin(an * 7 + j) > -.45) & (Y < GROUND), (.8 - .16 * j) * k, 0) * (~f.solid), LAW)
def fault(f, x, k, seed, L=80):                                          # the floor takes note
    for z in (-1, 1): f.glow(bolt((x, GROUND - 1), (x + z * L, GROUND - 1), seed + z, 2.2, 1.5, 0) * k * (~f.solid) * (Y < GROUND + 3), LAW)
    for j, (u, h) in enumerate(((-34, 20), (-18, 30), (10, 34), (26, 22))): q = (x + u, GROUND - h * k); f.form([(q[0] - 4, q[1] + 2), (q[0] - 1, q[1] - 4), (q[0] + 4, q[1] - 2), (q[0] + 3, q[1] + 4)], ROBE, 2, .1)
def idle(i):
    t, b, l, l2, l3 = sway(i); z = {13: .3, 14: .8, 15: 1., 16: 1., 17: 1., 18: 1., 19: .7, 20: .25}.get(i, 0.)      # now and then he looks at you over the glasses, and you confess
    return figure(t=t, tr=(.5 * l - 2.5 * z, -1.3 * b + 1.5 * z), head=(.4 * l2 - 2.5 * z, .5 * l2 + 2. * z, -.05 + .02 * l2 - .10 * z), wl=1.5 * l3 - 1.6 * z, e1=(35 + 1.5 * z, -69 + .3 * b), w1=(49 - .5 * l + 1.5 * z, -84 - .8 * l2 - 2 * z), ga=-1.36 + .035 * l2 + .10 * z, eyes={9: .45, 10: .1, 11: .5}.get(i, .8 + .3 * z), brow=.5 + .7 * z, paper=(tau * t, 1.), cell=(math.sin(tau * t + .6) * (1 - z) - 1. * z, 1.), tap=(i - 1) * 1.7 if 1 <= i <= 8 else 0.)
AT = steps(BASE, None, dict(tr=(4, -3), head=(1, 0, .02), e1=(38, -72), w1=(51, -97), ga=-1.12, brow=1., wl=-1, paper=(1., 1.)), dict(b=(5, 0, .05), tr=(10, -7), head=(1, 1, .08), back=1, e1=(46, -96), w1=(42, -122), ga=-.85, brow=1.3, jaw=.2, wl=-3, paper=(2., .98), eyes=1.), dict(b=(9, 0, .11), tr=(15, -9), head=(2, 2, .14), e1=(44, -102), w1=(32, -132), ga=-.42, jaw=.5, wl=-4, paper=(2.6, .97), cell=(-1, 1.2)),
    dict(b=(-4, 0, -.04), tr=(-18, -12), head=(-3, 0, -.10), e1=(14, -116), w1=(-22, -122), ga=-2.5, jaw=1., brow=1.5, wl=6, paper=(4., .96), feet=(-6, 0, 0)), dict(b=(-11, 0, -.12), tr=(-40, 9), over=1, back=0, head=(-4, 4, -.18), e1=(-16, -62), w1=(-46, -50), ga=2.32, wl=8, paper=(5.4, .9), e2=(-12, -70), feet=(-4, 0, 0), cell=(0, 1.5)), dict(b=(-10, 0, -.09), tr=(-38, 6), head=(-3, 2, -.10), ga=2.10, w1=(-46, -56), jaw=.6, wl=-3, paper=(6.6, .95)),
    dict(b=(-6, 0, -.03), tr=(-22, 0), over=0, head=(-1, 1, -.06), e1=(6, -64), w1=(-22, -78), ga=3.35, jaw=.1, brow=1., wl=-4, paper=(7.6, 1.), e2=(-28, -76), feet=(0, 0, 0)), dict(b=(-2, 0, 0.), tr=(-8, -1), head=(0, 0, -.03), back=1, e1=(34, -74), w1=(34, -98), ga=-1.75, wl=2, paper=(8.6, 1.), e2=(-35, -77), brow=.8, cell=(0, 1.)), dict(b=(0, 0, 0), tr=(-1, 0), back=0, e1=(35, -70), w1=(47, -86), ga=-1.44, wl=-.6, paper=(tau * 1.5, 1.), brow=.6))
def attack(i):
    if i == 0: return idle(0)
    f = figure(**{**AT[i], 't': i / 10})
    if i == 4: sweep(f, CX - 26, GROUND - 82, 78, 5.7, 3.7, 19, 1.)
    if i == 5:
        x = f.head_[0][0] - 6; sweep(f, CX - 34, GROUND - 78, 92, 4.3, 2.55, 17, .9); f.glow(blast(x, GROUND - 10, 27, 1.15, 3, .85) * (~f.solid) * (Y < GROUND + 1), LAW); heard(f, x, GROUND - 8, (38, 47), 1.); fault(f, x, 1., 5, 46); dust(f, x, GROUND - 1, 9, 32, 1.1, 2)
    if i == 6: x = f.head_[0][0] - 6; heard(f, x, GROUND - 8, (54, 63), .75); fault(f, x, .6, 5, 50); dust(f, x, GROUND - 2, 9, 38, .8, 2)
    return f
GAVEL = (36., -106.5, 1.571)
CT = steps(BASE, None, dict(tr=(2, -2), head=(2, 0, .08), eyes=.5, brow=.1, wl=-1, w1=(50, -88), ga=-1.2), dict(grip=0, loose=GAVEL, tr=(3, 3), head=(2, 2, .10), e1=(40, -76), w1=(44, -96), eyes=.35, brow=0., wl=2, paper=(1.4, 1.)), dict(grip=-1, tr=(0, 17), low=1, head=(0, 2, .02), eyes=.5, wl=3, paper=(2.4, 1.), sign=.35, h2=0), dict(low=1, h2=3, tr=(1, 31), head=(0, 0, .0), e2=(-32, -90), w2=(-52, -109), eyes=.5, sign=1.06, wl=-2, cell=(0, 1.), paper=(3.4, 1.)), dict(tr=(1, 29), w2=(-53, -110), wl=1, sign=.98, eyes=.15), dict(w2=(-50, -113), tr=(1, 30), head=(0, 0, .05), wl=.5, sign=1., eyes=.05), dict(w2=(-52, -111), wl=-.5, eyes=.12), dict(w2=(-53, -108), eyes=.9, brow=1.2, wl=0, tr=(1, 28), head=(-1, 0, -.04)),
    dict(low=0, h2=0, w2=(-45, -70), e2=(-35, -77), tr=(1, 6), sign=.25, eyes=.9, grip=0, e1=(38, -80), w1=(40, -98), wl=-4, head=(0, 0, .02), paper=(5., 1.)), dict(grip=1, loose=None, tr=(0, -3), sign=0., e1=(36, -71), w1=(50, -87), ga=-1.3, brow=.8, wl=2, head=(0, 0, -.03), paper=(5.8, 1.)), None)
def cast(i):
    if i in (0, 11): return idle(0)
    f = figure(**{**CT[i], 't': i / 12})
    if 4 <= i <= 8:
        k = i - 4; wrath(f, (6, 9, 11, 10, 6)[k], (.42, .5, .55, .5, .36)[k], i); x, y = f.J(f.p['w2'])[:2]; f.smoke([(x - 8 + 2.4 * math.sin(j * 1.4 + i), y - 14 - 5.4 * j, 3.6 - .3 * j + .5 * (j == 1), 1.) for j in range(6)], ramp('8a90ac', 'c4cad6', 'ececec', 'ffffff'), seed=3); sparks(f, [(CX + 4 + (62 + 5 * (j % 3)) * math.cos(j * 2.4 + .25 * i), GROUND - 58 - 56 * math.sin(j * 1.9 + .2 * i), 1.2 if j % 3 == 0 else .9) for j in range(10)], LAW)
    return f
TWO = dict(h2=1, back=1)
HV = steps(BASE, None, dict(tr=(1, -4), head=(-1, 1, -.12), eyes=1.1, brow=1.2, wl=-1.5, cell=(1, 1.3), paper=(1., 1.)), dict(b=(2, 0, .02), tr=(3, 9), head=(0, 3, -.04), eyes=.6, brow=1.5, wl=4, e1=(38, -70), w1=(44, -84), ga=-1.2, paper=(2., 1.)), dict(TWO, b=(3, 0, .03), tr=(1, -16), head=(1, 0, .04), e1=(44, -96), w1=(30, -118), ga=-1.25, e2=(-22, -106), w2=(20, -108), jaw=.7, eyes=1., wl=-6, paper=(3., .98), cell=(0, 1.5)), dict(b=(6, 0, .06), tr=(4, -28), head=(2, 0, .10), e1=(44, -102), w1=(24, -130), ga=-.85, e2=(-20, -114), w2=(13, -122), jaw=.4, wl=-3), dict(b=(9, 0, .13), tr=(8, -30), head=(2, 1, .16), ga=-.45, w1=(22, -132), w2=(10, -127), wl=-5, eyes=1.2, brow=1.7, paper=(4., .96)),
    dict(b=(-12, 28, .20), tr=(5, -32), ga=-.35, jaw=1., wl=6, feet=(4, 6, 6), paper=(5., .9)), dict(b=(-34, 50, .06), tr=(0, -32), head=(0, 1, .02), ga=-.75, w1=(16, -134), w2=(4, -128), wl=3, paper=(6., .84), feet=(6, 8, 6)), dict(b=(-52, 34, -.12), tr=(-18, -18), head=(-3, 1, -.12), e1=(16, -112), w1=(-22, -120), ga=-2.3, e2=(-32, -104), w2=(-32, -112), wl=9, jaw=1.2, paper=(7., .84), feet=(0, 0, 0)), dict(b=(-60, 0, -.13), tr=(-42, 12), over=1, back=0, head=(-4, 5, -.20), e1=(-16, -62), w1=(-46, -50), ga=2.34, e2=(-34, -66), w2=(-40, -58), wl=11, paper=(8., .8), cell=(0, 1.8), jaw=.8), dict(b=(-59, 0, -.10), tr=(-40, 9), head=(-3, 3, -.12), ga=2.18, w1=(-46, -54), w2=(-40, -62), wl=-5, jaw=.5, paper=(9., .9)),
    dict(b=(-46, 9, .03), tr=(-24, 0), over=0, h2=0, w2=(-45, -70), e2=(-30, -76), head=(-1, 1, -.06), e1=(6, -64), w1=(-22, -78), ga=3.35, jaw=.1, brow=1., wl=-6, paper=(10., 1.), eyes=.9), dict(b=(-24, 0, -.02), tr=(-9, 1), back=1, e1=(34, -74), w1=(34, -98), ga=-1.75, wl=4, e2=(-35, -77), paper=(11., 1.), cell=(0, 1.), head=(0, 0, -.03)), dict(b=(-7, 0, .01), tr=(-1, 0), back=0, e1=(35, -70), w1=(47, -86), ga=-1.44, wl=-1.5, paper=(tau * 2 - .4, 1.), brow=.6, eyes=.8, jaw=0.))
def heavy(i):
    if i == 0: return idle(0)
    f = figure(**{**HV[i], 't': i / 14})
    if i in (3, 4, 5):
        x, y = f.head_[0]; f.glow(np.maximum(blast(x, y, 17 + 5 * i, .34 + .07 * i, i), blast(x + 2, y - 5, 11 + 4 * i, .5 + .08 * i, i + 4)) * (~f.solid), LAW); f.glow(sum(np.clip(1 - np.hypot(X - x - (46 - 6 * i) * math.cos(k * 1.05 + i), Y - y - (46 - 6 * i) * math.sin(k * 1.05 + i)) / 2.6, 0, 1) for k in range(6)) * (~f.solid), LAW)
    if i == 6: dust(f, CX + 2, GROUND - 1, 11, 46, 1.2, 3)
    if i in (6, 7): wrath(f, 5, .4, i)
    if i == 8: sweep(f, CX - 70, GROUND - 116, 80, 6.0, 3.8, 22, 1., LAW)
    if i in (9, 10):
        k = i - 9; x = f.head_[0][0] - 6; f.glow(blast(x, GROUND - 14, 46 - 4 * k, 1.2 - .45 * k, 3 + k, .9) * (~f.solid) * (Y < GROUND + 1), LAW); heard(f, x, GROUND - 10, ((58, 72, 86), (76, 92, 108))[k], 1.1 - .25 * k); fault(f, x, 1.1 - .35 * k, 5, 88); dust(f, x + 30, GROUND - 1, 14, 74 + 8 * k, 1.8 - .4 * k, 2)
        if k == 0: sweep(f, CX - 92, GROUND - 74, 92, 4.4, 2.6, 20, .9, LAW); [f.glow(tube([(x + 42 * math.cos(a), GROUND - 14 + 40 * math.sin(a)), (x + (66 + 12 * (j % 2)) * math.cos(a), GROUND - 14 + (62 + 12 * (j % 2)) * math.sin(a))], (2.2, .3), 18)[0] * .95 * (~f.solid) * (Y < GROUND), STEELARC) for j, a in enumerate((-3.0, -2.65, -2.3, -1.95, -1.6, -1.25))]
    if i == 11: dust(f, CX - 120, GROUND - 5, 12, 78, .9, 2); fault(f, CX - 158, .35, 5, 70)
    return f
HT = steps(BASE, dict(b=(8, 0, .10), tr=(12, -3), head=(4, -2, .20), jaw=1., eyes=.1, brow=-1., wig=(4, -5, .22), spec=(-7, -7, -.35), e1=(48, -80), w1=(60, -96), ga=-.75, wl=-9, paper=(2.4, .9), cell=(1, 1.5), e2=(-24, -80), feet=(-3, 0, 0)), dict(b=(13, 0, .15), tr=(17, -2), head=(6, 0, .30), wig=(6, -8, .34), spec=(-11, -11, -.6), w1=(63, -98), ga=-.55, wl=-11, paper=(3.2, .86), feet=(-5, 0, 0)), dict(b=(11, 0, .03), tr=(6, 2), head=(1, 1, .05), wig=(2, 4, -.18), spec=(-3, 2, .12), jaw=.4, eyes=.4, brow=0., e1=(40, -72), w1=(54, -88), ga=-1.1, wl=7, paper=(4., 1.), feet=(0, 0, 0), e2=(-33, -77)), dict(b=(7, 0, -.02), tr=(0, 1), head=(0, 1, -.06), wig=(-1, 2, -.08), spec=(0, 0, 0), jaw=.1, eyes=.8, brow=1.3, w1=(49, -83), ga=-1.42, wl=-4, paper=(5., 1.), cell=(-1, 1.), e1=(35, -69), e2=(-35, -77)), dict(b=(3, 0, .01), tr=(-1, -1), head=(-1, 0, -.09), wig=(0, 0, 0), brow=1.4, wl=2, paper=(5.8, 1.)), dict(b=(1, 0, 0), tr=(0, 0), head=(0, 0, -.06), brow=.9, wl=-.5, paper=(tau, 1.), cell=(0, 1.)), None)
def hurt(i): return idle(0) if i == 6 else figure(**{**HT[i], 't': i / 7})
DT = steps(BASE, dict(HT[0]), dict(HT[1]), dict(b=(12, 0, .02), tr=(4, -2), head=(1, 0, .02), wig=(3, -14, .16), spec=(0, 0, 0), eyes=1.1, brow=-1.2, jaw=.8, wl=2, w1=(52, -92), e1=(40, -74), ga=-1.3, feet=(0, 0, 0), cell=(0, 1.6), paper=(4., 1.)), dict(b=(11, 0, 0), bald=1, hair=(20, -150, .3), jaw=1.1, h2=2, e2=(-36, -92), w2=(-32, -124), grip=0, w1=(40, -120), e1=(46, -92), loose=(40, -128, -1.0), eyes=1.2, wig=(0, 0, 0)), dict(hair=(34, -168, .7), tr=(2, 0), loose=(14, -168, .5), head=(1, 1, .10), w2=(-34, -122), w1=(42, -118), cell=(1, 1.8)), dict(hair=(44, -166, 1.1), tr=(0, 14), head=(0, 6, -.12), loose=(-8, -144, 1.40), jaw=1.3, eyes=.1, spec=(-10, 6, -.5), w2=(-44, -106), e2=(-38, -86), w1=(50, -100), e1=(46, -80), crack=1., paper=(5., .9)),
    dict(low=1, grip=-1, h2=0, tr=(2, 30), head=(3, 0, .16), hair=(46, -140, 1.0), loose=(2, -119, 1.62), spec=(-12, 10, -.7), free=((-22, -40, .9), (-40, -64, .8)), cell=(0, 1.), eyes=.1, jaw=.5, paper=(6., .9)), dict(low=2, boards=.45, b=(11, 0, .05), hair=(36, -112, .6), loose=(4, -98, 1.7), free=((-34, -84, 1.), (-62, -102, .95), (-14, -56, .9)), cell=(0, 0.), feet=(-6, 5, 7), paper=(7., .8)), dict(boards=1.05, b=(11, 0, -.05), hair=(22, -82, .2), loose=(4, -72, 1.85), free=((-46, -124, .95), (-86, -138, .9), (-14, -104, 1.), (18, -66, .8)), feet=(-12, 8, 12), paper=(8., .7)), dict(boards=1.15, b=(11, 0, .03), hair=(12, -56, -.08, .5), loose=(48, -44, 2.3), free=((-52, -158, .8), (-100, -168, .7), (-10, -148, .85), (34, -116, .9)), feet=(-16, 10, 16), paper=(8.4, .6)), dict(boards=1.25, hair=(12, -47, .03, 1.), loose=(70, -12, 3.0), free=((-54, -184, .5), (-6, -182, .6), (46, -158, .7))), dict(free=((52, -186, .4),), hair=(12, -46, .0, .9)), dict(free=()))
def death(i):
    f = figure(**{**DT[min(i, len(DT) - 1)], 't': i / 17})
    if i == 5: x, y = f.K((4, -24))[0]; f.glow(blast(x, y, 17, 1.1, 4) * (~f.solid), LAW); [f.glow(tube([(x + 20 * math.cos(a), y + 18 * math.sin(a)), (x + 34 * math.cos(a), y + 30 * math.sin(a))], (1.7, .3), 14)[0] * .95 * (~f.solid), STEELARC) for a in (-2.8, -2.2, -1.57, -.95, -.35)]
    if i in (6, 7): f.glow(blast(CX + 6, GROUND - 30, 22, .8 - .3 * (i - 6), 4) * (~f.solid), SOUL)
    if i in (7, 8, 9, 10): dust(f, CX + 12, GROUND - 1, 13, 62, (1., 1.6, 1.3, .8)[i - 7], 4)
    f.gone = {11: .10, 12: .27, 13: .47, 14: .68, 15: .90, 16: 9}.get(i, 0); return f
CLIPS = dict(idle=(idle, 24), attack=(attack, 10), cast=(cast, 12), heavy=(heavy, 14), hurt=(hurt, 7), death=(death, 17)); STRIKES = dict(attack=[5], heavy=[9]); VOICE, HEAVY_VOICE, LIGHT, BITS = 'highpriest', 'inquisitor_judgment', LAW, WOOD
