"""Abadesa Marchita: a lily somebody forgot in a vase, and it took orders. Her lips are sewn: she keeps the rule, and she carries it."""
import kit; CANVAS = (344, 196, 210, 176, .905); kit.canvas(*CANVAS)
from kit import *
HABIT = ramp('0a111c', '142a33', '24494c', '3f7466', '74a583', 'b4d2a0'); LILY = ramp('43374e', '8a7a86', 'c9b9a8', 'ebdfc6', 'fffbec'); DRY = ramp('3a1a1c', '7c4426', 'b98140', 'e0bb78'); SKIN = ramp('2a2230', '66555a', 'a1947c', 'd0c69e', 'f3eccb'); RULE = ramp('3a1812', '7e4420', 'c4812f', 'f0c266', 'fff2b8'); IRON = ramp('0f111d', '31384b', '65728a', 'a8b8c6', 'f2f8f4'); THREAD = ramp('4c0a1c', 'ae2036', 'f05c4c'); CANDLE = ramp('5c3208', 'c8821a', 'ffd45a', 'fffbe0')
PALETTE = HABIT + LILY + DRY + SKIN + RULE + IRON + THREAD
#  the corolla of her headdress, petal by petal (root to tip, and how wide): as it hangs, as it was one day, and as it ends
WILT = (((2, -8), (8, -21), (18, -29), (31, -24), 10.), ((-2, -9), (-9, -22), (-20, -29), (-32, -23), 10.), ((7, -5), (21, -11), (33, -4), (36, 12), 9.6), ((-6, -5), (-19, -10), (-31, -6), (-36, 7), 8.6), ((8, 2), (19, 5), (25, 16), (22, 31), 7.), ((0, -10), (0, -22), (4, -31), (14, -35), 9.4))
OPEN = (((2, -8), (10, -26), (19, -39), (31, -48), 11.), ((-2, -9), (-13, -26), (-25, -36), (-40, -42), 11.), ((7, -5), (24, -15), (38, -21), (54, -20), 11.), ((-6, -5), (-24, -10), (-39, -13), (-54, -9), 10.), ((8, 2), (24, 4), (38, 3), (50, 10), 9.), ((0, -10), (-2, -27), (-3, -42), (0, -56), 11.))
#  head: where, and its turn; bloom: from WILT (0) to OPEN (1); less than 0 it hangs more; gone_: how many petals she has left; e, w, lip: elbow and wrist of the arm that asks for silence and where its sleeve hangs; shh: 1 the finger up, 0 the hand open; ha: its turn
#  e2, w2, lip2: the arm of the rule; r: where the rule points; grip: how far from its end it is held; back: that arm passes behind the head; beads: the iron rosary, from her waist to its cross; cr: the turn of the cross
BASE = dict(x=0., y=0., lean=0., sq=1., wide=1., head=(-11., -99., 0.), eyes=.62, brow=0., bloom=0., petals=6, blow=0., e=(-24., -54.), w=(-26., -70.), lip=(-3., 24.), shh=1., ha=0., e2=(26., -66.), w2=(35., -51.), lip2=(-9., 5.), r=1.55, grip=49., back=0, grab=0, hem=0., train=0.,
            beads=((-9., -55.), (-15., -38.), (-17., -19.), (-26., -5.), (-40., -3.)), cr=3.0, halo=0., drop=(), t=0.)
def figure(**kw):
    p = dict(BASE); p.update(kw); f = Fig(); at = bend(p['x'], p['y'], p['lean'], p['sq'], p['wide'], 110., .05); P = lambda *L: [at(q) for q in L]; hm, tr = p['hem'], p['train']; D = lambda *L: P(*[(q[0] + hm * max(0, 1 + q[1] / 56) ** 1.4,) + tuple(q[1:]) for q in L])
    hx_, hy_, hr = p['head']; o = at((hx_, hy_)); hr += .012 * p['lean']; c, s = math.cos(hr), math.sin(hr); K = lambda *L: [(o[0] + 1.14 * (q[0] * c - q[1] * s), o[1] + 1.14 * (q[0] * s + q[1] * c)) + tuple(q[2:]) for q in L]
    nape = K((5, 4))[0]
    # the black veil falls from the nape to the train
    a, b = at((13, -78)), at((22, -40)); f.form([K((-4, -8))[0], K((9, -8))[0], (nape[0] + 7, nape[1] - 2), (a[0] + 5 + tr * .3, a[1]), (b[0] + 3 + tr * .7, b[1]), (at((33, -18))[0] + tr, at((33, -18))[1]), (at((24, -20))[0] + tr, at((24, -20))[1] + 3, 1), (at((13, -50))[0], b[1] - 6), at((5, -80)), K((0, 8))[0]], HABIT, 7, -.18)
    f.stroke([(nape[0] + 2, nape[1]), (a[0] + 1, a[1] + 2), (b[0] - 1 + tr * .5, b[1])], HABIT[0], 1.)
    if p['halo'] > .05:                                            # what is left of her saint
        d = np.hypot(X - o[0], Y - o[1] + 8); R = 30 + 16 * p['halo']; z = ((np.arctan2(Y - o[1] + 8, X - o[0]) * 20 / tau + p['t'] * 2) % 2); q = np.abs(z % 1 - .5) * 2; n = np.where(z < 1, 17, 9) * p['halo']; f.glow(np.where(np.abs(d - R) < 1.6, .95, np.where((d > R + 2) & (q < .62 * (1 - (d - R - 2) / np.maximum(n, .1))), .72, np.where(np.abs(d - R + 5) < .7, .45, 0))) * min(1, .3 + p['halo']) * (~f.solid), CANDLE)
    def petal(L, k, front=False):
        *S, w = L; S = K(*S); w *= 1.14; u = np.linspace(0, 1, 9); C = curve(S, u); T = np.gradient(C, axis=0); T /= np.maximum(np.hypot(T[:, 0], T[:, 1]), .01)[:, None]; wd = np.interp(u, (0, .18, .5, .8, 1), (.42, .74, 1., .62, 0)) * w; wave = 1 + .13 * np.sin(u * 17 + k * 2)
        up = [(C[i, 0] - T[i, 1] * wd[i] * wave[i], C[i, 1] + T[i, 0] * wd[i] * wave[i]) for i in range(9)]; dn = [(C[i, 0] + T[i, 1] * wd[i], C[i, 1] - T[i, 0] * wd[i]) for i in range(8, -1, -1)]; tip = (C[8, 0] + T[8, 0] * 2, C[8, 1] + T[8, 1] * 2, 1)
        m = ring(up[:8] + [tip] + dn[1:], 4); v = relief(m, 7) + (.02, .08, .04, .12, -.04, -.02)[k]; f.part(m, LILY, v, line=LILY[0]); dry = np.hypot(X - tip[0], Y - tip[1]) / (w * (1.7 - 1.4 * max(0, p['bloom']))) + .6 * (noise(X * .3, Y * .3, 5 + k) - .5); f.ink(m & (dry < .85), DRY, v + .14); f.ink(m & (dry < .36), DRY, v - .16)
        O = lambda z, I: [(C[i, 0] - T[i, 1] * wd[i] * z, C[i, 1] + T[i, 0] * wd[i] * z) for i in I]; f.stroke(O(0, (0, 2, 4, 6, 7)), LILY[1], .8, m); f.stroke(O(.22, (1, 3, 5, 6)), LILY[4], .55, m); f.stroke(O(.55, (1, 3, 5, 6)), LILY[2], .5, m); f.stroke(O(-.5, (1, 3, 5, 6)), LILY[1], .5, m)
        for i, z in ((1, .5), (2, .3), (2, -.6), (3, -.2)): q = O(z, (i,))[0]; f.flat((np.abs(X - q[0]) < .55) & (np.abs(Y - q[1]) < .55) & m, DRY[1])                                 # the freckles of a lily
        return m
    bl = p['bloom']; dead = tuple(tuple((x * (1 - .2 * (i / 3)), y + 13 * (i / 3) ** 1.5) for i, (x, y) in enumerate(L[:4])) + (L[4] * .8,) for L in WILT); C5 = mix(WILT, OPEN, bl) if bl >= 0 else mix(WILT, dead, min(1.3, -bl)); bw = p['blow']; C5 = tuple(tuple((q[0] + bw * (i / 3) ** 1.5, q[1] - .25 * abs(bw) * (i / 3)) for i, q in enumerate(L[:4])) + (L[4],) for L in C5)
    alive = (3, 1, 2, 5, 0, 4)[:max(0, p['petals'])]
    for k in (5, 4, 0, 1, 2, 3):
        if k in alive: petal(C5[k], k)
    # --- the arm of the rule: a sleeve like a bell, and what comes out of it is all bone
    def rule_arm():
        s0 = (9., -78.); e, w, L = p['e2'], p['w2'], p['lip2']; W_ = at(w); a = p['r']; ca, sa = math.cos(a), math.sin(a); g = p['grip']; B = lambda *Q: [(W_[0] + u * ca - v * sa, W_[1] + u * sa + v * ca) + tuple(z) for u, v, *z in Q]; n = 64
        f.slab(B((-n + g, -3.6), (-n + g, 3.6), (g, 3.6), (g, -3.6)), RULE, .62, .1); f.stroke(B((-n + g, -2.8), (g, -2.8)), RULE[4], .55)
        for k in range(1, 13): z = -n + g + k * 5; f.stroke(B((z, 3.6), (z, 3.6 - (4.4 if k % 3 == 0 else 2.2))), RULE[0], .55)
        for z in (-n + g, g - 3): f.slab(B((z, -4.4), (z, 4.4), (z + 3.4, 4.4), (z + 3.4, -4.4)), IRON, .56, .3)
        hand2(f, W_, B); d1 = math.atan2(e[1] - s0[1], e[0] - s0[0]); d2 = math.atan2(w[1] - e[1], w[0] - e[0]); v = lambda a_, d, k, u=0.: (a_[0] - math.sin(d) * k + math.cos(d) * u, a_[1] + math.cos(d) * k + math.sin(d) * u); z = 1 if math.sin(d2 - d1) >= 0 else -1
        if w[1] < e[1] - 6:                                         # up: the sleeve slides to the elbow and the arm comes out of it bare
            E = at(e); f.limb([E, ((E[0] + W_[0]) / 2 + 1, (E[1] + W_[1]) / 2 + .6), W_], (2.8, 2.1, 2.3), SKIN, 0, n=26); T = lambda *Q: P(*[(e[0] + q[0], e[1] + q[1]) + tuple(q[2:]) for q in Q]); f.form(P((s0[0] - 5, s0[1] - 4), (s0[0] + 2, s0[1] - 7)) + T((-4, -6), (4, -7), (8, 0), (8 + L[0] * .3, 9), (L[0] * .6 + 2, L[1] + 13, 1), (-4, 13)) + P((s0[0] + 6, s0[1] + 11), (s0[0] - 4, s0[1] + 9)), HABIT, 7, .06); f.form(T((-4.6, -5), (1, -8), (7, -4), (6, 0), (0, 0)), THREAD, 3, -.1); f.stroke(T((-6, 2), (0, 5), (L[0] * .5, L[1] + 8)), HABIT[1], 1.); return
        f.form(P((s0[0] - 6, s0[1] - 4), (s0[0] + 2, s0[1] - 6), v(e, (d1 + d2) / 2, -6.4 * z), v(w, d2, -5.4 * z, -4), v(w, d2, 3. * z, -4), (w[0] + L[0], w[1] + L[1]), (w[0] * .5 + e[0] * .5 + L[0] * .8, w[1] * .5 + e[1] * .5 + L[1] * .9), v(e, (d1 + d2) / 2, 6 * z), (s0[0] - 5, s0[1] + 9)), HABIT, 7, .06)
        f.form(P(v(w, d2, -5. * z, -4.4), v(w, d2, -4.6 * z, -1.6), (w[0] + L[0] + 1, w[1] + L[1] + .6), (w[0] + L[0] - 2, w[1] + L[1] - 1.4), v(w, d2, 1.6 * z, -5.6)), THREAD, 2, .1); f.stroke(P(s0, v(e, d1, 1 * z), ((w[0] + e[0]) / 2 + L[0] * .4, (w[1] + e[1]) / 2 + L[1] * .5)), HABIT[1], 1.); f.stroke(P((s0[0] + 1, s0[1] - 3), v(e, (d1 + d2) / 2, -3.6 * z), v(w, d2, -3 * z, -6)), HABIT[4], .7)
    if p['back']: rule_arm()
    # the habit: one long stem that only opens at the floor
    body = f.form(D((-12, -80), (-13, -70), (-8.6, -58), (-11, -44), (-17, -25), (-25, -9), (-33, -.5, 1), (-14, .6), (4, -.4), (22, .6), (44 + tr * .8, -.4, 1), (31 + tr * .4, -9), (22, -26), (16, -44), (12, -58), (16, -70), (13, -82), (0, -87)), HABIT, 12, .02, .06)
    for L, d in ((((12, -52), (17, -30), (27, -3)), 1), (((9, -52), (11, -28), (16, -2)), 0), (((-9, -50), (-15, -26), (-25, -3)), 0), (((14, -46), (22, -24), (36, -3)), 0), (((10, -78), (12.6, -68), (9, -59)), 0)): f.stroke(D(*L), HABIT[d], 1.1); f.stroke([(x + 1.8, y) for x, y in D(*L)], HABIT[4], .55)
    # scapular: old linen, with a border that was gold
    sc = f.form(D((-11, -80), (-10, -68), (-7.6, -57), (-10, -40), (-15, -22), (-20, -5, 1), (-9, -3), (7, -4.6, 1), (5, -24), (3.4, -42), (4, -57), (7, -69), (7, -82)), LILY, 7, -.10, .10); f.ink(sc & (Y > GROUND - 15 + 8 * noise(X * .2, X * 0, 3)), DRY, relief(sc, 7) + .12)
    f.stroke(D((-9, -55), (-11.6, -40), (-16.4, -22), (-21, -6)), RULE[2], .8, sc); f.stroke(D((3, -55), (2, -40), (3.6, -23), (5.4, -6)), RULE[2], .8, sc)
    for L in (((-4, -52), (-5, -34), (-9, -8)), ((0, -52), (0, -32), (-1, -8))): f.stroke(D(*L), LILY[1], .8, sc)
    f.stroke(D((-4, -10), (-4.4, -18), (-6, -23), (-9, -23)), HABIT[2], .8, sc); f.form(D((-8, -24.4), (-11, -22), (-12.4, -17, 1), (-10, -18.4), (-8.6, -16, 1), (-7.6, -20)), THREAD, 2, .1); f.stroke(D((-4.4, -15), (-1, -18)), HABIT[2], .7, sc)          # an embroidered flower, just as tired
    f.form(D((-10, -60), (1, -58), (13, -60), (13, -56), (1, -53.6), (-10, -56)), DRY, 2, .04); f.stroke(D((-10, -58.6), (1, -56.6), (13, -58.6)), DRY[0], .5)
    # bib and neck: a stalk wrapped in linen, and it is too long
    n0 = at((-1, -80)); n1 = K((1.5, 8))[0]; mid = ((n0[0] + n1[0]) / 2 + 3.4, (n0[1] + n1[1]) / 2 + 1); f.form(P((-13, -82), (-13, -75), (-7, -69), (0, -68), (8, -71), (12, -78), (9, -85), (0, -88), (-8, -86)), LILY, 5, .04); f.stroke(P((-11, -78), (-3, -73), (8, -77)), LILY[1], .7); f.stroke(P((-9, -82), (-2, -78), (7, -82)), LILY[1], .6)
    f.limb([n0, mid, n1], (6.4, 4.9, 5.6), LILY, -.02, n=40)
    for k in (.16, .36, .56, .76): q = curve([n0, mid, n1], k); f.stroke([(q[0] - 5, q[1] - .8), (q[0], q[1] + 1.2), (q[0] + 5, q[1] - 1.2)], LILY[1], .55)
    # the iron rosary: every bead weighs what a sin weighs
    R = [at(q) for q in p['beads']]; C = curve(R, np.linspace(0, 1, 160)); d = np.concatenate([[0], np.cumsum(np.hypot(*np.diff(C, axis=0).T))]); T_ = min(70., d[-1]); n = 11; L = [(float(np.interp(k * T_ / n, d, C[:, 0])), float(np.interp(k * T_ / n, d, C[:, 1]))) for k in range(n + 1)]; C = C[d <= T_ + .5]; f.stroke([tuple(q) for q in C[::8]], IRON[0], .8, n=120)
    e = L[-1]; a = p['cr']; X_ = lambda *Q: [(e[0] + z * math.cos(a) - v * math.sin(a), min(GROUND + .4, e[1] + z * math.sin(a) + v * math.cos(a)) ) for z, v in Q]; f.slab(X_((0, -2.4), (0, 2.4), (25, 2.4), (25, -2.4)), IRON, .44, 0, .3); f.slab(X_((5.6, -8.6), (5.6, 8.6), (10.6, 8.6), (10.6, -8.6)), IRON, .5, 0, .3); f.stroke(X_((1, -1), (24, -1)), IRON[3], .5); [f.orb(*X_((z, v))[0], 2.1, 2.1, IRON, .02) for z, v in ((8, 0), (25, 0), (8, 8), (8, -8))]
    for k, q in enumerate(L[:-1]): z = 4.1 if k % 4 == 2 else 3.; f.orb(q[0], min(q[1], GROUND - z + .4), z, z, IRON, -.12)
    ask(f, p, at, P, False)
    if not p['back']: rule_arm()
    for L in (((3, -86), (14, -85), (20, -77), (21, -66, 1), (13, -69), (5, -75)), ((-5, -86), (-14, -84), (-18, -76), (-17, -66, 1), (-11, -69), (-5, -75)), ((-7, -87), (-10, -77), (-6, -63, 1), (1, -73), (2, -86)), ((0, -87), (2, -74), (8, -63, 1), (12, -74), (9, -86))): f.form(P(*L), HABIT, 5, .14); z = L[3] if len(L) == 6 else L[2]; f.stroke(P((L[0][0] * .7 + z[0] * .3, L[0][1] * .7 + z[1] * .3), ((L[0][0] + z[0]) / 2, (L[0][1] + z[1]) / 2), (z[0], z[1] - 2)), HABIT[5], .55)
    f.form(P((-8, -84), (0, -82), (9, -84), (8, -88), (0, -87), (-7, -88)), LILY, 2, .1)
    # --- head: a face that dried inside its linen
    j = bl if bl > 0 else 0
    f.form(K((-11.6, -5), (-11, 6), (-8, 14), (-2, 18), (5, 16), (10.6, 8), (12, -3), (8, -12), (-1, -14.4), (-8, -12)), LILY, 5, .02)
    h = f.form(K((-8.6, -8), (-10, 0), (-8.8, 7), (-5.6, 12.4), (-1, 13.4), (3.6, 9.6), (6.8, 2), (6.4, -6), (0, -10)), SKIN, 6, .06, .10); f.stroke(K((4.6, 1), (1.8, 5), (1.6, 9)), SKIN[1], .9, h); f.stroke(K((-8.4, 3.4), (-7, 7), (-6.4, 10)), SKIN[1], .6, h)
    for e_, w, sl in ((-5.8, 2.9, .30), (2.2, 3.5, -.30)):
        q = K((e_, -1.2))[0]; f.flat((np.hypot((X - q[0]) / (w + 1.1), (Y - q[1]) / 4.4) < 1) & h, SKIN[1]); f.flat((np.hypot((X - q[0]) / (w + .3), (Y - q[1]) / 3.6) < 1) & h, SKIN[0])
        if p['eyes'] > .1: f.eye(q[0], q[1] + .4, w, 3., CANDLE, p['eyes'], sl * (1 + p['brow']) + hr, SKIN[0], look=(-1., .4), cut=h)
        g = 1 if e_ < 0 else -1; b = 1.7 * p['brow']; f.stroke(K((e_ - 4 * g, -6.8 - .3 * b), (e_ + 3.6 * g, -5. + b)), SKIN[1], .8, h)
    f.form(K((-3.4, -3), (-5, 2), (-11, 5.4), (-10, 7.4), (-4.6, 6.8), (-1.6, 4.4)), SKIN, 2, .18); f.stroke(K((-9.4, 7.8), (-4.6, 7.2)), SKIN[1], .6)
    f.form(K((-9, 9.6), (-4, 7.4), (2.4, 9), (2.6, 12), (-3, 13), (-8, 12.2)), SKIN, 2, .14, line=SKIN[1], cut=h); f.stroke(K((-8.4, 10.4), (-4, 9.9), (2.4, 10.4)), SKIN[0], .62, h); [f.stroke(K((u, 8.8), (u, 12)), SKIN[0], .5, h) for u in (-6.8, -3.8, -.8)]; q = K((2, 10.4))[0]; f.stroke([q, (q[0] + 1.6 + bw * .15, q[1] + 5), (q[0] + .2 + bw * .4, q[1] + 10)], HABIT[1], .55); f.stroke([(q[0] + .2 + bw * .4, q[1] + 9.6), (q[0] - .6 + bw * .55, q[1] + 14)], IRON[4], .55)      # sewn; the thread and the needle are still hanging
    f.form(K((-12, -4), (-12.4, -10), (-7, -15.4), (1, -17), (9, -14), (13, -5), (11, 2), (8.6, -4), (3, -8.6), (-3, -9.6), (-9, -8)), LILY, 4, .12); f.stroke(K((-11, -6), (-4, -11.4), (4, -10.4), (10, -3)), LILY[1], .6); f.stroke(K((-9.6, -9.4), (-3, -13.6), (5, -13)), RULE[2], .8)
    ask(f, p, at, P, True)
    for x, y, a, k in p['drop']:                                    # petals on their way to the floor
        x, y = CX + x, min(GROUND - 1.4, GROUND + y); ca, sa = math.cos(a), math.sin(a); z = lambda u, v: (x + k * (u * ca - v * sa), min(GROUND + .4, y + k * (u * sa + v * ca) * (.5 if y > GROUND - 3 else 1))); m = f.form([z(-9, 0) + (1,), z(-3, -4), z(5, -3.6), z(10, 1) + (1,), z(4, 4), z(-4, 3)], LILY, 3, .16); f.ink(m & (np.hypot(X - z(10, 1)[0], Y - z(10, 1)[1]) < 8 * k), DRY, .6); f.stroke([z(-7, 0), z(7, 0)], LILY[1], .5, m)
    f.p = p; return f
def ask(f, p, at, P, front):
    """The arm that asks for silence. When it is up the sleeve has slid to the elbow, and there is not much arm to see."""
    s0 = (-9., -77.); e, w, L, sh = p['e'], p['w'], p['lip'], p['shh'] > .5 or p['w'][1] < p['e'][1] - 12; fist = p['grab']; d2 = math.atan2(w[1] - e[1], w[0] - e[0]); nx, ny = -math.sin(d2), math.cos(d2); T = lambda *Q: P(*[(e[0] + q[0], e[1] + q[1]) + tuple(q[2:]) for q in Q])
    if not front and sh:
        tip = (L[0], L[1]); f.form(P((s0[0] + 5, s0[1] - 6), (s0[0] - 4, s0[1] - 3)) + T((2, -13), (-6, -4), (-9 + L[0] * .4, 5), (-7 + L[0] * .8, 15), tip + (1,), (6 + L[0] * .5, 15), (12, 4)) + P((s0[0] + 9, s0[1] + 15)), HABIT, 8, .09); f.form(T((-7, -3.4), (0, -6), (6, -3), (3, 1.4), (-4, 1.6)), THREAD, 3, -.14)
        f.stroke(T((8, -10), (3, 2), (L[0] + 1, L[1] - 5)), HABIT[1], 1.); f.stroke(T((-3, 3), (-3 + L[0] * .6, 14), (L[0], L[1] - 3)), HABIT[4], .7); f.stroke(T((-7, -3), (-3, 2), (4, 1.6), (6, -2)), THREAD[2], .8)
    if not front and not sh:
        f.form(P((s0[0] + 3, s0[1] - 5), ((s0[0] + e[0]) / 2 - nx * 6, (s0[1] + e[1]) / 2 - ny * 6), (e[0] - nx * 6, e[1] - ny * 6), (w[0] - nx * 5.6, w[1] - ny * 5.6), (w[0] + nx * 5, w[1] + ny * 5), (w[0] + L[0], w[1] + L[1], 1), ((e[0] + w[0]) / 2 + L[0] * .8, (e[1] + w[1]) / 2 + L[1] * .9), (e[0] + L[0] * .5 + 4, e[1] + L[1] * .7), (s0[0] + 8, s0[1] + 15)), HABIT, 7, .09); f.stroke(P(s0, (e[0] + 1, e[1] + 1), ((w[0] + e[0]) / 2 + L[0] * .5, (w[1] + e[1]) / 2 + L[1] * .5)), HABIT[1], 1.); f.stroke(P((s0[0], s0[1] - 3), (e[0] - nx * 3.6, e[1] - ny * 3.6), (w[0] - nx * 3.4, w[1] - ny * 3.4)), HABIT[4], .7)
        f.form(P((w[0] - nx * 5.6, w[1] - ny * 5.6), (w[0] - nx * 5 + math.cos(d2) * 2, w[1] - ny * 5 + math.sin(d2) * 2), (w[0] + L[0] + 1, w[1] + L[1] - .4), (w[0] + L[0] - 1, w[1] + L[1] - 1.6)), THREAD, 2, .1)
    if front != sh: return
    A = at(w); ha = p['ha'] + (0 if sh and p['shh'] > .5 else d2 + math.pi / 2); Hn = lambda *Q: [(A[0] + u * math.cos(ha) - v * math.sin(ha), A[1] + u * math.sin(ha) + v * math.cos(ha)) for u, v in Q]
    E = at(e); f.limb([(E[0], E[1] - 1), ((E[0] + A[0]) / 2 + (1 if sh else 0), (E[1] + A[1]) / 2), A], (2.7, 2.1, 2.3), SKIN, .02, n=26) if sh else f.limb(Hn((0, 7), (0, -1)), (2.2, 2.4), SKIN, 0, n=12)
    f.form(Hn((-2.6, 1), (-4.2, -4), (-2.6, -8.4), (2.6, -9), (4.4, -4.6), (2.8, 1)), SKIN, 3, .06)
    if fist: f.form(Hn((-4.6, -1), (-5, -7), (-1, -9.4), (4, -8.6), (5, -3), (3, 1)), SKIN, 3, .08); [f.stroke(Hn((-4.4 + 2.4 * k, -8.6 + .4 * k), (-4 + 2.4 * k, -3.6)), SKIN[1], .5) for k in range(1, 4)]
    elif p['shh'] > .5:
        for k in range(3): f.limb(Hn((-3.2 + 1.7 * k, -7.2 + k * 1.7), (.8 + k * .7, -6.6 + k * 1.9), (-1.6 + k, -4.6 + k * 1.8)), (1.5, 1.6, 1.3), SKIN, .05 - .05 * k, n=18, line=SKIN[1])
        f.limb(Hn((2.4, -7.4), (4., -11.6), (4.8, -17.)), (1.8, 1.5, .9), SKIN, .16, n=26, line=SKIN[0])
    else:
        for u, v, z in ((-8, -13, 0), (-4, -18, .04), (.6, -19, .08), (5, -16.4, .1), (8, -7, .1)): f.limb(Hn((u * .32, -6 if v < -9 else -2), (u * .8, v * .66), (u, v)), (1.8, 1.5, .8), SKIN, z, n=22, line=SKIN[0])
def hand2(f, W_, B):
    f.form(B((-4.6, -4.6), (4, -4.8), (4.6, 3.6), (0, 5), (-4.6, 3.6)), SKIN, 3, .06)
    for k in range(4): f.stroke(B((-3.4 + 2.2 * k, -4.4), (-3 + 2.2 * k, 2.6)), SKIN[1], .5); f.stroke(B((-2.6 + 2.2 * k, -3.6), (-2.4 + 2.2 * k, 0)), SKIN[4], .45)
def idle(i):
    t, b, l, l2, l3 = sway(i); hush = math.sin(tau * 2 * (i - 3) / 8) if 3 < i < 11 else 0.; tap = {12: .4, 13: .9, 14: 1., 15: .5}.get(i, 0.)          # twice she insists with the finger; once, with the rule
    k = (i - 5) / 17; leaf = ((34 + 7 * math.sin(k * 9), -86 + 85 * k, .6 + 5 * k, .42),) if 5 <= i <= 22 else ()
    return figure(t=t, sq=1 + .009 * b, lean=-1.2 * l, head=(-11 - .7 * l2, -99 + .4 * l2 - .6 * tap, .025 * l2 - .05 * abs(hush)), bloom=.05 * l2, blow=1.6 * l3, e=(-24 - .3 * l, -54 - .4 * l), w=(-26 + 2.2 * hush - .6 * abs(hush), -70 - .8 * l2 - abs(hush)), lip=(-3 + 1.5 * l3, 24 - .6 * l2), ha=.05 * l2 + .10 * hush, e2=(26, -66 - 2.4 * tap), w2=(35, -51 - 4.4 * tap), lip2=(-9 + l3, 5), r=1.55 + .02 * tap,
                  hem=.8 * l3, train=1.2 * l3, eyes={19: .35, 20: .08, 21: .4}.get(i, .62 + .16 * tap), brow=.5 * tap, drop=leaf)
DOWN = dict(shh=0., e=(-21., -60.), w=(-16., -43.), lip=(-6., 8.))
AT = steps(BASE, None, dict(lean=4, sq=.98, head=(-10, -98, .06), eyes=.5, brow=.5, w=(-29, -71), ha=-.25, e2=(29, -74), w2=(38, -64), r=1.15, lip2=(-8, 7), blow=-2, hem=-1), dict(back=1, lean=9, sq=.96, head=(-9, -97, .12), eyes=.7, brow=.9, shh=0., e=(-25, -62), w=(-40, -66), lip=(6, 17), e2=(33, -88), w2=(38, -106), r=-.8, lip2=(9, 9), grip=52, blow=-4, hem=-3, train=-3, beads=((-9, -55), (-17, -38), (-22, -19), (-30, -5), (-44, -3))), dict(lean=15, sq=.95, head=(-8, -96, .10), eyes=.9, brow=1.1, e=(-27, -66), w=(-44, -74), lip=(5, 19), e2=(27, -100), w2=(24, -121), r=-.22, lip2=(12, 7), blow=-6, bloom=-.1),
    dict(DOWN, x=-15, lean=-12, sq=1.04, head=(-13, -100, -.08), eyes=1., brow=1.2, e2=(-2, -104), w2=(-24, -116), r=-2.35, lip2=(10, 14), blow=11, bloom=.2, hem=6, train=8, beads=((-9, -55), (-15, -39), (-12, -22), (-8, -8), (-20, -3))), dict(back=0, x=-26, lean=-19, sq=.93, wide=1.04, head=(-15, -96, -.16), e2=(-17, -68), w2=(-39, -52), r=2.72, lip2=(8, 17), blow=-7, bloom=-.25, hem=5, train=9, e=(-15, -58), w=(-6, -46), lip=(2, 9), beads=((-9, -55), (-13, -37), (-8, -19), (-2, -6), (-14, -3))), dict(sq=.95, lean=-17, w2=(-38, -48), r=2.86, blow=-3, bloom=-.1, hem=2, train=5, lip2=(4, 15)),
    dict(x=-17, lean=-8, sq=.98, wide=1.01, head=(-12, -98, -.05), brow=.6, eyes=.8, e2=(6, -62), w2=(-8, -52), r=2.3, lip2=(-2, 14), blow=2, bloom=0., hem=-2, train=0, e=(-22, -58), w=(-20, -44), beads=((-9, -55), (-14, -38), (-14, -19), (-16, -5), (-30, -3))), dict(x=-8, lean=-1, sq=1., head=(-11, -99, 0.), brow=.3, eyes=.65, e2=(22, -64), w2=(24, -51), r=1.85, lip2=(-8, 7), shh=1., e=(-24, -55), w=(-29, -68), lip=(-5, 24), ha=-.3, blow=2.5, beads=((-9, -55), (-15, -38), (-16, -19), (-22, -5), (-36, -3))), dict(x=-2, lean=.5, w=(-27, -70), ha=-.08, lip=(-4, 24), e2=(26, -66), w2=(34, -52), r=1.6, lip2=(-9, 5), brow=.1, blow=1., hem=0, beads=BASE['beads']))
def behind(f, *a, **k):                                             # the trail of a blow, never over whoever gives it
    l, m = f.light.copy(), f.lit.copy(); sweep(f, *a, **k); s = f.solid; f.light[s] = l[s]; f.lit[s] = m[s]
def attack(i):
    f = idle(0) if i == 0 else figure(**{**AT[i], 't': i / 10})
    if i == 4: behind(f, CX - 10, GROUND - 74, 82, 5.7, 3.7, 15, 1.)
    if i == 5: behind(f, CX - 28, GROUND - 74, 86, 4.4, 2.75, 13, .8); f.glow(blast(CX - 120, GROUND - 34, 15, 1., 3) * (~f.solid), CANDLE); sparks(f, [(CX - 120 + 22 * math.cos(k * 1.1), GROUND - 34 + 19 * math.sin(k * 1.1), 1.2) for k in range(6)], CANDLE)
    if i == 6: sparks(f, [(CX - 120 + 30 * math.cos(k * 1.1 + .2), GROUND - 30 + 24 * math.sin(k * 1.1 + .2), .8) for k in range(6)], CANDLE)
    return f
PRAY = dict(shh=0., grab=1, e=(-24., -56.), w=(-17., -62.), lip=(0., 17.), e2=(9., -55.), w2=(-13., -60.), r=1.62, grip=57., lip2=(7., 15.))
CT = steps(BASE, None, dict(head=(-12, -97, -.06), eyes=.4, bloom=-.15, e2=(24, -60), w2=(20, -56), r=1.62, grip=53, lip2=(-6, 9), w=(-28, -68), ha=-.2), dict(PRAY, lean=-2, sq=.97, head=(-14, -94, -.16), eyes=.1, bloom=-.4), dict(sq=.92, lean=-4, wide=1.03, head=(-16, -91, -.28), eyes=0., bloom=-.75, blow=-2), dict(sq=.98, lean=1, wide=1., head=(-12, -97, .02), eyes=.3, bloom=.35, halo=.35), dict(sq=1.05, lean=3, head=(-9, -101, .14), eyes=1.1, bloom=.95, halo=.9, hem=-2, train=3), dict(sq=1.06, bloom=1.08, halo=1.), dict(sq=1.055, bloom=1., halo=.92, hem=0), dict(sq=1.04, bloom=.92, halo=.7, eyes=.9), dict(sq=1.01, lean=1, head=(-10, -100, .06), bloom=.5, halo=.25, eyes=.75, train=0), dict(sq=.99, lean=0, head=(-11, -99, 0.), bloom=.1, halo=0., eyes=.6, shh=1., grab=0, e=BASE['e'], w=(-29, -69), lip=(-4, 24), ha=-.2, e2=(23, -62), w2=(24, -54), grip=51, r=1.6, lip2=(-8, 7)), None)
def cast(i):
    if i in (0, 11): return idle(0)
    f = figure(**{**CT[i], 't': i / 12})
    if 4 <= i <= 9: sparks(f, [(CX - 8 + (34 + 10 * (j % 3)) * math.sin(j * 2.4 + i * .5), GROUND - 8 - (j * 17 + i * 11) % 128, 1.2 if (i + j) % 3 else .8) for j in range(14)], CANDLE)
    return f
HV = steps(BASE, None, dict(lean=-2, sq=.97, head=(-12, -96, -.10), eyes=.45, brow=.5, shh=0., grab=1, e=(-23, -60), w=(-16, -47), lip=(-3, 14)), dict(lean=3, sq=.98, head=(-11, -98, 0.), brow=.8, e=(-31, -68), w=(-33, -86), lip=(-2, 22), eyes=.7, blow=-1, beads=((-33, -91), (-33, -72), (-33, -50), (-33, -30), (-35, -14))), dict(lean=7, sq=1., head=(-9, -98, .08), brow=1., e=(-32, -88), w=(-30, -110), lip=(-2, 22), blow=5, hem=-2, beads=((-29, -116), (4, -136), (28, -139), (50, -128), (64, -112))),
    dict(lean=2, head=(-11, -98, 0.), eyes=.9, e=(-33, -86), w=(-35, -108), lip=(-6, 22), blow=-6, hem=3, beads=((-35, -114), (-50, -134), (-72, -136), (-90, -122), (-98, -108))), dict(lean=8, e=(-31, -90), w=(-28, -112), lip=(0, 22), blow=7, hem=-3, train=-2, beads=((-27, -118), (6, -142), (32, -144), (56, -130), (68, -110))), dict(lean=17, sq=.94, head=(-8, -95, .16), brow=1.2, eyes=1.05, e=(-34, -97), w=(-21, -119), lip=(-1, 22), blow=-3, hem=-4, train=-4, bloom=.2, e2=(31, -70), w2=(43, -58), r=1.3, beads=((-18, -125), (12, -138), (46, -126), (62, -106), (68, -84))),
    dict(x=-18, y=5, lean=-13, sq=1.07, wide=.97, head=(-14, -101, -.08), e=(-31, -90), w=(-43, -108), lip=(4, 24), blow=13, bloom=.35, hem=8, train=12, e2=(29, -80), w2=(45, -76), r=.75, beads=((-45, -114), (-36, -138), (-50, -156), (-74, -156), (-94, -142))), dict(x=-34, y=0, lean=-22, sq=.89, wide=1.06, head=(-15, -94, -.20), eyes=1.15, e=(-30, -66), w=(-47, -48), lip=(7, 18), blow=-10, bloom=-.35, hem=6, train=12, w2=(46, -66), r=.95, beads=((-52, -44), (-70, -40), (-86, -28), (-98, -12), (-112, -3))), dict(lean=-20, sq=.91, w=(-46, -44), blow=-5, bloom=-.15, hem=2, train=6, beads=((-52, -38), (-66, -46), (-84, -30), (-98, -8), (-114, -3))),
    dict(x=-30, lean=-14, sq=.95, wide=1.03, head=(-13, -96, -.10), brow=.8, eyes=.8, e=(-28, -62), w=(-42, -46), lip=(3, 17), blow=2, bloom=0., train=0, e2=(28, -70), w2=(39, -58), r=1.35, beads=((-48, -40), (-60, -24), (-72, -9), (-90, -3), (-110, -3))), dict(x=-19, lean=-6, sq=.98, wide=1.01, head=(-12, -98, -.04), brow=.4, e=(-25, -60), w=(-32, -46), lip=(-1, 15), blow=3, e2=(26, -67), w2=(36, -53), r=1.5, beads=((-34, -40), (-34, -20), (-40, -6), (-60, -3), (-90, -3))), dict(x=-8, lean=0, sq=1., head=(-11, -99, 0.), brow=.2, eyes=.65, grab=0, e=(-24, -58), w=(-18, -46), lip=(-4, 13), blow=1.5, e2=(26, -66), w2=(35, -51), r=1.55, beads=((-9, -55), (-16, -38), (-19, -19), (-29, -5), (-46, -3))), dict(x=-1, shh=1., e=BASE['e'], w=(-28, -69), lip=(-4, 24), ha=-.12, brow=0., blow=.6, beads=BASE['beads']))
def heavy(i):
    f = idle(0) if i == 0 else figure(**{**HV[i], 't': i / 14})
    if i in (3, 4, 5): behind(f, CX - 14, GROUND - 124, 84, *((.2, -2.4) if i != 4 else (-.4, -3.2)), 7, .75, sq=.30)
    if i == 7: behind(f, CX - 26, GROUND - 92, 88, 5.6, 3.7, 17, 1.)
    if i == 8:
        behind(f, CX - 40, GROUND - 74, 104, 4.5, 2.6, 18, .9); f.glow(blast(CX - 156, GROUND - 16, 27, 1.1, 5, .9) * (~f.solid), CANDLE); dust(f, CX - 146, GROUND - 1, 12, 34, 1.4, 3)
        f.glow(np.where((np.abs(Y - GROUND + 1.4 + 2.4 * noise(X * .25, X * 0, 4)) < .9) & (np.abs(X - CX + 132) < 50), .8, 0) * (~f.solid), CANDLE)
    if i == 9: f.glow(blast(CX - 156, GROUND - 22, 24, .5, 9) * (~f.solid), CANDLE); dust(f, CX - 146, GROUND - 2, 12, 42, 1.1, 3)
    if i == 10: dust(f, CX - 146, GROUND - 5, 10, 48, .6, 3)
    return f
HT = steps(BASE, dict(x=6, lean=12, sq=.97, head=(-7, -99, .26), eyes=.2, brow=-1., bloom=.15, blow=-10, shh=0., e=(-27, -68), w=(-41, -80), lip=(2, 20), e2=(29, -70), w2=(41, -60), r=1.25, hem=-4, train=-4, drop=((-52, -118, .5, .9),), petals=6), dict(x=11, lean=17, sq=.95, head=(-5, -98, .36), blow=-13, e=(-25, -72), w=(-37, -88), w2=(44, -63), r=1.1, drop=((-66, -108, 1.4, .9), (-50, -132, 2.4, .6))), dict(x=10, lean=8, sq=.96, head=(-9, -97, .12), eyes=.45, blow=6, bloom=-.2, e=(-26, -62), w=(-38, -66), lip=(4, 17), w2=(40, -56), r=1.35, hem=2, train=3, drop=((-76, -78, 2.6, .9), (-58, -98, 3.6, .6))), dict(x=6, lean=2, sq=.98, head=(-11, -98, 0.), eyes=.7, brow=.8, blow=3, bloom=-.1, e=(-24, -58), w=(-31, -62), lip=(0, 18), e2=(26, -66), w2=(36, -52), r=1.5, drop=((-82, -42, 3.4, .9), (-66, -56, 4.6, .6))), dict(x=3, lean=0, sq=1., brow=.8, blow=-1.5, bloom=0., shh=1., e=BASE['e'], w=(-31, -69), lip=(-4, 24), ha=-.35, hem=0, train=0, drop=((-90, -12, 3.1, .9), (-72, -18, 5.4, .6))), dict(x=1, w=(-28, -70), ha=-.1, brow=.3, blow=0., drop=((-90, -1, 3.1, .9), (-74, -1, 6.2, .6))), None)
def hurt(i): return idle(0) if i == 6 else figure(**{**HT[i], 't': i / 7})
DT = steps(BASE, dict(HT[0]), dict(HT[1]), dict(x=9, lean=8, sq=1., head=(-9, -99, .10), eyes=1.1, brow=-1., bloom=.2, blow=2, shh=0., e=(-25, -62), w=(-36, -68), lip=(3, 18), w2=(40, -56), r=1.3, petals=6), dict(x=8, lean=2, sq=.98, head=(-13, -98, -.12), eyes=.8, bloom=-.3, petals=5, e=(-24, -58), w=(-33, -58), lip=(0, 16)), dict(x=7, lean=-3, sq=.95, head=(-23, -92, -.42), eyes=.6, bloom=-.6, petals=4, e=(-22, -56), w=(-26, -44), lip=(-3, 9), w2=(38, -54), r=1.3), dict(x=6, lean=-5, sq=.89, wide=1.03, head=(-36, -80, -.80), eyes=.45, bloom=-.9, petals=3, e=(-20, -54), w=(-22, -40), w2=(38, -52), r=1.1), dict(x=5, lean=-6, sq=.79, wide=1.07, head=(-45, -62, -1.15), eyes=.3, bloom=-1.1, petals=2, w2=(39, -46), r=.85, w=(-21, -36), lip=(-5, 5)), dict(x=5, lean=-6, sq=.66, wide=1.12, head=(-48, -42, -1.40), eyes=.15, petals=1, w2=(40, -40), r=.6, w=(-22, -30)), dict(sq=.52, wide=1.17, head=(-48, -26, -1.52), eyes=0., petals=0, w2=(41, -36), r=.38), dict(sq=.44, wide=1.2, head=(-48, -21, -1.56), w2=(42, -33), r=.27), dict(sq=.42))
def shed(i):                                                      # petal by petal: he loves me, he loves me not
    out = []
    for k, (t0, x, y) in enumerate(((2, -58, -112), (4, -44, -118), (5, 26, -112), (6, -36, -112), (7, -8, -104), (8, -56, -74), (9, -62, -44))):
        q = (i - t0) / 4.5
        if q >= 0: out.append((x - 12 * q + 5 * math.sin(q * 5 + k), min(-1.2, y * (1 - q ** 1.4)) , .4 + k + 2.2 * min(1., q) * (1 if k % 2 else -1) if q < 1 else 3.14 * (k % 2) + .1, 1.))
    return tuple(out)
def death(i):
    f = figure(**{**DT[min(i, len(DT) - 1)], **({'drop': shed(i)} if i > 1 else {}), 't': i / 17})
    if i in (8, 9): dust(f, CX + 4, GROUND - 1, 8, 34, .9 if i == 8 else .5, 4)
    f.gone = {11: .10, 12: .27, 13: .47, 14: .68, 15: .90, 16: 9}.get(i, 0); return f
CLIPS = dict(idle=(idle, 24), attack=(attack, 10), cast=(cast, 12), heavy=(heavy, 14), hurt=(hurt, 7), death=(death, 17)); STRIKES = dict(attack=[5], heavy=[8]); VOICE, HEAVY_VOICE, LIGHT, BITS = 'mourner', 'jailer_drag', CANDLE, LILY
