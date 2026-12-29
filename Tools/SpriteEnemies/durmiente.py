"""El Durmiente: his hair is the dream, and in the dream there is a corridor, a warrior and a bed. Let him sleep."""
import kit; CANVAS = (360, 210, 214, 188); kit.canvas(*CANVAS)
from kit import *
SKIN = ramp('2b1530', '64344e', 'a05c66', 'd08e7c', 'efc09a', 'ffe9c6'); CLOUD = ramp('4a3a78', '7d69ae', 'b0a0d4', 'dccfe8', 'f8eef0', 'ffffff'); WINE = ramp('240a20', '561838', '8e2c48', 'c4565a'); TEAL = ramp('08202c', '12444e', '247470', '5aaa8c'); OCHRE = ramp('3c1e14', '7e4a1e', 'c08430', 'eebf5c'); WOOD = ramp('160a14', '361a22', '633230', '945a40', 'c48c58'); NIGHT = ramp('0b0920', '1b1a48', '34367c', '6468b4'); IRON = ramp('4a5068', '98a2b4', 'e6ecee'); DREAM = ramp('5c2a72', 'c4589c', 'ffa878', 'ffe69a', 'ffffff')
PALETTE = SKIN + CLOUD + WINE + TEAL + OCHRE + WOOD + NIGHT + IRON
PUFF = ((-62, -83, 6), (-62, -91, 7), (-55, -99, 8.5), (-43, -106, 10.5), (-30, -116, 13), (-14, -125, 14.5), (6, -130, 16), (28, -131, 16.5), (49, -127, 15), (65, -118, 12.5), (76, -110, 8), (54, -109, 11), (32, -106, 11.5), (8, -105, 11.5), (-14, -107, 11))
#  top: the ridge of the quilt, from the neck to the feet; fold: its turned edge (up, middle, down); hem: where it begins below. head: its middle and its turn (-1: cheek on the pillow). arm: shoulder, elbow, wrist, how the hand is turned, 0 it holds the doll / 1 open / 2 fist
BASE = dict(x=0., hop=0., tilt=0., top=((-13., -60.), (0., -74.), (16., -82.), (32., -76.), (48., -80.), (62., -74.), (76., -58.), (86., -44.)), fold=((-12., -61.), (-8., -42.), (-4., -17.)), head=(-46., -62., -.74), eyes=(0., 0.), brow=0., mouth=.35, drool=.5,
            arm=((12., -68.), (10., -53.), (-3., -48.)), ha=0., grip=0, front=1, sw=0., doll=None, foot=(88., -56., 0.), toes=0., cl=(0., 0., 1.), storm=0., win=1., burst=0., under=.8, claws=0., t=0., stars=0., cover=0., who=1, look=(-1.6, 0.), shards=())
def figure(**kw):
    p = dict(BASE); p.update(kw); f = Fig(); c, s = math.cos(p['tilt']), math.sin(p['tilt'])
    B = lambda q: (CX + p['x'] + q[0] * c - (q[1] + 16) * s, min(GROUND + .6, GROUND - 16 - p['hop'] + q[0] * s + (q[1] + 16) * c)) + tuple(q[2:]); P = lambda *L: [B(q) for q in L]; t = p['t']
    # ---- what lives under the bed
    f.flat(ring([(CX - 70, GROUND - 16), (CX + 84, GROUND - 16), (CX + 86, GROUND - 3), (CX + 60, GROUND + .4), (CX + 20, GROUND - .6), (CX - 30, GROUND + .6), (CX - 72, GROUND - 1)]), NIGHT[0])
    if p['under'] > .06:
        for k, (ex, ey, w) in enumerate(((-50, -7, 3.2), (-26, -8.4, 2.3), (28, -8, 3.4), (52, -7.4, 2.4))):
            o = p['under'] * (.12 if (int(t * 24) + k * 6) % 24 in (3, 4) else 1)
            for sd in (-1, 1): f.eye(CX + ex + sd * (w + .5), GROUND + ey, w, w * .95, DREAM, o, -.45 * sd, NIGHT[0], look=(-1, .3), k=.9)
            if k in (0, 2): f.glow(np.where((np.abs(X - CX - ex) < w * 2.2) & (np.abs(Y - GROUND - ey - w - 1.6 + .10 * (X - CX - ex) ** 2 / w * .5) < .8) & ((X.astype(int) % 3) > 0), .5 * o, 0), DREAM)
    def post(x, y0, w, lo): f.form(P((x - w, y0), (x + w, y0), (x + w * .7, y0 + 4), (x + w * 1.1, y0 + 8), (x + w * .5, y0 + 12), (x + w * .9, .4), (x - w * .9, .4), (x - w * .5, y0 + 12), (x - w * 1.1, y0 + 8), (x - w * .7, y0 + 4)), WOOD, 3, lo)
    post(-64, -16, 3.4, -.22); post(66, -16, 3.4, -.22)
    # ---- the dream: it grows out of his head, and we are in it
    cx, cy, cs = p['cl']; o0 = B((-62, -84)); stm = p['storm']; C = lambda x, y: (CX + 14 + p['x'] + cx + (x - 14) * cs, GROUND - 84 + cy + (y + 84) * cs); best = np.full((H, W), -9e9); lv = np.zeros((H, W))
    hx0, hy0 = B((p['head'][0], p['head'][1])); cr, sr = math.cos(p['head'][2]), math.sin(p['head'][2]); crown = (hx0 + 27 * sr, hy0 - 27 * cr)
    for k, (x, y, r) in enumerate(PUFF):
        x, y = C(x + 1.4 * math.sin(tau * (t + k * .19)), y + 1.2 * math.cos(tau * (t + k * .27)))
        if k < 4: g = (1, .72, .42, .15)[k]; x, y = x + (crown[0] - C(*PUFF[0][:2])[0]) * g, y + (crown[1] - C(*PUFF[0][:2])[1]) * g
        r *= cs * (1 + .05 * math.sin(tau * (t * 2 + k * .3))); d2 = ((X - x) ** 2 + (Y - y) ** 2) / (r * r); z = np.where(d2 < 1, np.sqrt(np.clip(1 - d2, 0, 1)) * r + (k % 3) * 1.5, -9e9); q = z > best; best[q] = z[q]; nz = np.sqrt(np.clip(1 - d2, 0, 1)); lv[q] = np.clip(.42 + .56 * ((X - x) / r * LX + (Y - y) / r * LY + nz * LZ), 0, 1)[q]
    m = best > -1e8
    if m.any() and cs > .05:
        f.part(m, CLOUD, lv - .10 + .12 * (noise(X * .2, Y * .2, 5) - .5) - stm * (.34 + .22 * noise(X * .09, Y * .12 - t * 2, 6)), line=CLOUD[0])
        wn = p['win'] * cs
        if wn > .1:
            O = C(17, -118); K = lambda x, y: (O[0] + x * wn, O[1] + y * wn); w = ring([K(*q) for q in ((-42, -4), (-34, -12), (-20, -11), (-6, -15), (12, -14), (28, -15), (41, -9), (46, 1), (40, 10), (26, 11), (8, 13), (-14, 12), (-32, 12), (-42, 6))]); R = lambda a, b, c_, d_: (X > K(a, 0)[0]) & (X < K(c_, 0)[0]) & (Y > K(0, b)[1]) & (Y < K(0, d_)[1]) & w
            f.flat(grow(w), CLOUD[1]); f.flat(w, NIGHT[1]); br = ((((Y - O[1]) / wn) % 4 < 1) | (((X - O[0]) / wn + 4 * (np.floor((Y - O[1]) / wn / 4) % 2)) % 8 < 1)); f.flat(w & br, NIGHT[0])
            for x in (-20, 10, 38): f.flat(R(x - 2.4, -16, x + 2.4, 8), NIGHT[2]); f.flat(R(x - 2.4, -16, x - 1.2, 8), NIGHT[3]); f.flat(R(x - 4, -11, x + 4, -8.6), NIGHT[2]); f.flat(R(x - 4, 5, x + 4, 8), NIGHT[2])
            f.flat(R(-50, 7.4, 60, 20), WOOD[2]); f.flat(R(-50, 7.4, 60, 8.6), WOOD[4]); f.flat(R(-50, 7, 60, 20) & (((X - O[0]) / wn + (Y - O[1]) / wn * .8) % 7 < 1), WOOD[1])
            for x in (-31, -5, 25): f.flat(R(x - .8, -5, x + .8, 0), WOOD[3]); g = K(x, -6.8); f.glow(np.clip(1.05 - np.hypot((X - g[0]) / 1.5, (Y - g[1]) / 2.6) * .6, 0, 1) * w * (np.hypot((X - g[0]) / 1.5, (Y - g[1]) / 2.6) < 1.5) * (1 - .8 * (stm > .6) * (x == -5)), DREAM)
            a = 1.2 * math.sin(tau * 2 * t); hx_ = -16 + a      # the warrior, very small, very brave
            f.flat(R(hx_ - 2.4, 1, hx_ + 2.4, 5), IRON[0]); f.flat(R(hx_ - 2.4, 4.6, hx_ - .8, 7.6) | R(hx_ + .8, 4.6, hx_ + 2.4, 7.6), WINE[2]); f.flat(R(hx_ - 2.2, -4, hx_ + 2.4, 1), IRON[2]); f.flat(R(hx_ + .2, -2.4, hx_ + 2.4, -1), NIGHT[0]); f.flat(R(hx_ - 4.6, -6, hx_ + .4, -4), WINE[3]); f.flat(R(hx_ + 2.4, 1.6, hx_ + 8, 2.8), IRON[2]); f.flat(R(hx_ + 2.2, .4, hx_ + 3.4, 4), OCHRE[2])
            f.flat(R(14, 3, 34, 5.4), WOOD[4]); f.flat(R(14, 1, 15.4, 7.6) | R(33, 1, 34.4, 7.6), WOOD[4]); f.flat(R(16, -.6, 21, 3.4), SKIN[4]); f.flat(R(17.4, .4, 18.8, 1.4), SKIN[1]); f.flat(R(21, -1.6 - .5 * math.sin(tau * t), 33, 4.6), WINE[3]); f.flat(R(25, -1.2, 28, 4.6), OCHRE[2])
            for q in ((17, -3.4, 1), (20, -5.4, 1.4), (25, -7, 2.2), (29, -7, 1.8)): g = K(q[0], q[1]); f.flat((np.hypot(X - g[0], Y - g[1]) < q[2] * wn) & w, CLOUD[4])
    # ---- the bed: too small, and older than the house
    fx, fy, fr = p['foot']
    if p['who']:
        F = about((0, 0), fr, (fx, fy)); FQ = lambda *L: P(*[F(q) for q in L]); f.form(FQ((-14, 12), (-9, -2), (-7, -14), (0, -21), (8, -20), (12, -11), (10, 2), (8, 14), (0, 20)), SKIN, 8, -.05); f.stroke(FQ((-3, -12), (-1, -2), (-3, 8)), SKIN[2], .8); f.stroke(FQ((3, -11), (6, -4)), SKIN[2], .6)
        for k, (a, b, r) in enumerate(((-7, -21, 5), (-.6, -25.4, 3.7), (4.6, -25, 3.3), (9, -22.6, 2.9), (12, -18.6, 2.5))): a += (k - 2) * .75 * p['toes']; z = FQ((a, b - .5 * p['toes']))[0]; f.orb(z[0], z[1], r * .95, r * 1.08, SKIN, .05 - .03 * k); f.flat(np.hypot((X - z[0] + .4) / 1.3, Y - z[1] + r * .5) < 1, SKIN[5])
    f.slab(P((86, -38), (96, -32), (96, -4), (86, -7)), WOOD, .34); f.form(P((84, -40), (88, -44), (98, -37), (98, -31), (92, -34), (85, -36)), WOOD, 2, .12); post(91, -16, 4, -.04)
    f.form(P((-77, -78), (-86, -72), (-92, -60), (-91, -16), (-76, -20)), WOOD, 5, -.04); f.stroke(P((-79, -70), (-85, -65), (-88, -56), (-87, -26), (-79, -28), (-79, -70)), WOOD[4], .7); f.stroke(P((-81, -64), (-85, -58), (-84, -32)), WOOD[0], .8); z = P((-83, -46))[0]; d = np.hypot((X - z[0]) / .7, Y - z[1]); f.flat((d < 5.6) & (np.hypot((X - z[0] - 1.6) / .7, Y - z[1] + 1) > 4.4), OCHRE[3])
    f.form(P((-96, -57), (-92, -72), (-80, -84), (-73, -80), (-76, -73), (-86, -66), (-89, -55)), WOOD, 3, .14); z = P((-78, -86))[0]; f.orb(z[0], z[1], 4.4, 4.4, OCHRE, .1)
    mt = f.form(P((-78, -38), (-40, -36), (4, -34), (50, -35), (86, -38), (87, -24), (50, -21), (4, -19), (-40, -21), (-78, -24)), CLOUD, 5, -.10); f.flat(mt & (((X - CX - p['x'] + 200 + 2 * np.sin(Y * .4)) % 9) < 1.6), CLOUD[1])
    f.form(P((-82, -27), (-40, -24.4), (4, -22.4), (50, -24), (90, -27), (90, -15), (50, -12.6), (4, -11), (-40, -13), (-82, -15)), WOOD, 5, .02, add=.10 * np.sin(X * .13 + np.sin(Y * .8) * 1.4 + 2 * np.sin(X * .05))); f.stroke(P((-80, -24), (-40, -21.6), (4, -19.6), (50, -21), (88, -24)), WOOD[4], .7); post(-79, -26, 5.4, .06)
    if p['claws'] > .05:                                          # four of them, and they all want to say hello
        k0 = p['claws']
        for k, (x, L, lo) in enumerate(((-60, 58, 0), (-46, 34, .06), (-28, 46, 0), (-40, 74, .04))):
            x1, y1 = CX + x - L * k0, GROUND - (7, 20, 3.5, 13)[k] * k0 - 2; f.limb([(CX + x + 14, GROUND - 6), (CX + x - L * k0 * .4, GROUND - 8 - (6, 22, 1, 12)[k] * k0), (x1 + 5, y1 - 2)], (4.4, 3., 2.4), NIGHT, .10 + lo, n=34)
            for a in (-.75, -.25, .25, .75): f.limb([(x1 + 5, y1 - 1), (x1 - 1 + abs(a) * 2, y1 + a * 7 - 1.6), (x1 - 8 + abs(a) * 5, y1 + a * 9 + 1.4)], (2.4, 1.8, .5), NIGHT, .24 + lo, n=16)
    f.form(P((-84, -44), (-80, -58), (-60, -62), (-30, -58), (-12, -50), (-8, -36), (-30, -30), (-78, -31)), CLOUD, 9, -.02); f.stroke(P((-78, -52), (-70, -48), (-66, -42)), CLOUD[2], .8); f.stroke(P((-20, -52), (-18, -44), (-22, -38)), CLOUD[2], .8)
    # ---- his arm
    def hand(w, a, kind):
        U_ = about((0, 0), a, w); Q = lambda *L: P(*[U_(q) for q in L])
        if kind == 1:                                             # open, and coming down
            for k, (u, v, L) in enumerate(((-8, 9, 15), (-3, 12, 18), (3, 12, 17), (8.4, 9, 13))): f.limb(Q((u * .7, 8), (u * 1.05, v + L * .4), (u * 1.35, v + L)), (4.2, 4., 2.8), SKIN, .02 + .05 * (k % 2), n=20); z = Q((u * 1.3, v + L - 1))[0]; f.orb(z[0], z[1], 1.7, 1.5, SKIN, .4)
            f.form(Q((-7, -3), (7, -3), (12, 6), (11, 16), (0, 19), (-11, 16), (-11, 6)), SKIN, 7, .05); f.limb(Q((-8, 3), (-15, 6), (-19, 13)), (4.2, 3.9, 2.7), SKIN, .1, n=18)
            for u in (-6, 0, 6): f.stroke(Q((u, 14), (u * .8, 7)), SKIN[2], .6)
        else:
            f.form(Q((-7, -3), (6, -4), (11, 4), (10, 13), (2, 17), (-8, 15), (-11, 6)), SKIN, 7, .04)
            for k in range(4): u = -7.6 + k * 4.9; f.limb(Q((u + .8, 8), (u, 15 - abs(k - 1.4)), (u + .8, 18 - abs(k - 1.4)), (u + 1.4, 13)), (2.9, 3., 2.8, 2.2), SKIN, .04 + .05 * (k % 2), n=18); z = Q((u + .3, 9.4))[0]; f.stroke(Q((u - .8, 9.6), (u + 1.6, 9.4)), SKIN[2], .5)
            f.limb(Q((-9, 4), (-12.6, 10), (-7, 14)), (3.8, 3.6, 2.6), SKIN, .12, n=16)
    def doll(x, y, a):                                            # it is you, more or less
        U_ = about((0, 0), a, (x, y)); D = lambda *L: P(*[U_(q) for q in L]); f.limb(D((0, 0), (1, 5), (4, 9)), (1.9, 1.7, 1.7), IRON, -.1, n=14)
        for sd in (0, 1): f.limb(D((4 + sd * 4, 17), (3.4 + sd * 5.4, 21), (3 + sd * 6.4, 25)), (2.1, 1.9, 2.3), WINE, .1 - .1 * sd, n=12)
        f.form(D((1.6, 9), (9, 9), (11, 18), (6, 20), (1, 18)), IRON, 3, 0.); f.stroke(D((5.4, 10), (5.6, 19)), WINE[2], .7); f.limb(D((9, 10.6), (12.6, 14), (13.4, 18)), (1.6, 1.5, 1.4), IRON, -.1, n=12)
        f.form(D((1, 3), (5, -1.6), (11, 0), (12.6, 5.4), (9, 10), (3, 9.6)), IRON, 4, .06); f.stroke(D((1.4, 5), (6.4, 5.4)), WOOD[0], 1.4); f.form(D((5, -1), (8, -6), (14, -7), (17.4, -2), (12.6, -2.4), (10, 1)), WINE, 2, .3); z = D((3, 5.2))[0]; f.flat(np.hypot(X - z[0], Y - z[1]) < 1.1, OCHRE[3])
    def arm():
        sh, el, wr = p['arm']; a = p['ha'] + p['sw'] * .3
        if p['grip'] == 0 and p['doll'] is None: q = about((0, 0), a, wr)((-1, 15)); doll(q[0] - 2, q[1] + 2.5, p['sw'])
        f.limb(P(sh, ((sh[0] + el[0]) / 2 + (el[1] - sh[1]) * .06, (sh[1] + el[1]) / 2), el, ((el[0] + wr[0]) / 2, (el[1] + wr[1]) / 2), wr), (9.4, 9.4, 8.8, 7.6, 5.4), SKIN, .02, n=50); dx, dy = el[0] - sh[0], el[1] - sh[1]; L = math.hypot(dx, dy) or 1; nx, ny = -dy / L, dx / L; m0 = (sh[0] + dx * .75, sh[1] + dy * .75)
        v2 = lambda k, w: (sh[0] + dx * k + nx * w, sh[1] + dy * k + ny * w); sl = f.form(P(v2(-.45, 4), v2(-.3, 11), v2(.2, 14), v2(.66, 12.5), v2(.86, 13.5), v2(.80, 6), v2(.92, 0), v2(.80, -6), v2(.86, -13.5), v2(.66, -12), v2(.2, -13), v2(-.3, -10), v2(-.45, -4)), CLOUD, 8, -.02)
        for w0, w1 in ((8, 9.5), (2.6, 3), (-3, -3.6), (-8, -9.4)): f.stroke(P(v2(.62, w1), v2(.36, w0), v2(.06, w0 * .7)), CLOUD[1], .8, sl)
        f.stroke(P(v2(.64, 12), v2(.70, 0), v2(.64, -12)), WINE[2], 1.1, sl); hand(wr, a, p['grip'])
    if p['front'] == 0: arm()
    # ---- his head
    T0 = p['top']; hx_, hy_, r = p['head']; A = about((0, 0), r, (hx_, hy_)); Q = lambda *L: P(*[A(q) for q in L]); r1 = r + p['tilt']; o = Q((0, 0))[0]; cr, sr = math.cos(r1), math.sin(r1); U = (X - o[0]) * cr + (Y - o[1]) * sr; V = -(X - o[0]) * sr + (Y - o[1]) * cr
    if p['who']:
        nk = about((0, 0), r, (hx_, hy_))((7, 16)); s0 = (T0[1][0] + 8, T0[1][1] + 16); f.limb(P(s0, ((s0[0] + nk[0]) / 2 + 2, (s0[1] + nk[1]) / 2 + 3), nk), (15, 13.5, 12.5), SKIN, -.12, n=24); f.limb(P((s0[0] - 9, s0[1] - 13), (s0[0] - 14, s0[1] + 2), (s0[0] - 8, s0[1] + 14)), (4.6, 5, 4.6), CLOUD, .04, lambda q, d: .16 * np.sin(q * 26), n=20)
        f.form(Q((20, -8), (27, -14), (32, -8), (31, 3), (25, 9), (20, 6)), SKIN, 4, -.02); f.stroke(Q((24, 4), (28.4, -2), (27, -9)), SKIN[1], .8)
        h = f.form(Q((-24, -10), (-19, -25), (-4, -32), (12, -30), (23, -18), (26, -2), (23, 12), (17, 21), (6, 28), (-8, 28), (-19, 22), (-26, 9)), SKIN, 17, .07, .08, 2)
        f.ink(h & (((U + 17) / 8) ** 2 + ((V - 11) / 6) ** 2 < 1), SKIN, .60, .5); f.ink(h & (((U - 15) / 7) ** 2 + ((V - 11) / 6) ** 2 < 1), SKIN, .54, .5)
        for a_, b_, c_ in ((9, -30, 4.4), (-11, -29.5, 5.2), (-1, -32.5, 5.8)): z = Q((a_, b_))[0]; f.orb(z[0], z[1], c_, c_ * .86, CLOUD, .10, r1, line=CLOUD[1])
        for a, b in (((-8, -20), (-2, -26)), ((-2, -26), (7, -23)), ((7, -23), (11, -15)), ((7, -23), (15, -27))): f.stroke(Q(a, b), SKIN[2], .5, h)
        for k, q in enumerate(((-8, -20), (-2, -26), (7, -23), (11, -15), (15, -27))): z = Q(q)[0]; f.glow(np.where(np.abs(X - z[0]) + np.abs(Y - z[1]) < (1.9 if k % 2 else 1.4), .55 + .35 * math.sin(tau * (t + k * .3)) + .3, 0), DREAM)
        for a, b, d_ in (((-20, -13), (-10, -15.6), (-2, -13)), ((3, -13), (12, -15.6), (20, -11))): f.stroke(Q(a, b, d_), SKIN[2], .7, h)
        for k, (ex, w) in enumerate(((-13.6, 8.2), (9.4, 9.4))):
            e = p['eyes'][k]; z = Q((ex, -1))[0]; f.orb(z[0], z[1], w + 1, 7.6, SKIN, -.13, r1, line=SKIN[1])
            if e > .04:
                g = ((U - ex) / (w + .4)) ** 2 + ((V + 1) / (8.4 * e)) ** 2 < 1; f.flat(grow(g), SKIN[0]); f.flat(g, CLOUD[4]); lx, ly = ex + p['look'][0], -1 + p['look'][1]; q = np.hypot(U - lx, V - ly); f.glow(np.where(g & (q < 6.6), 1.0 - q * .10 + .12 * np.sin(np.arctan2(V - ly, U - lx) * 9 + tau * t), 0), DREAM); f.flat(g & (q < 2.7), NIGHT[0]); f.glow(np.where(g & (np.hypot(U - lx + 1, V - ly + 1) < 1.1), 1., 0), DREAM)
                f.stroke(Q((ex - w - 1, 0), (ex - w * .5, -8 * e - 1), (ex + w * .5, -8.4 * e - 1), (ex + w + 1, 0)), SKIN[0], 1.)
            else:
                f.stroke(Q((ex - w - .6, -.4), (ex - w * .45, 3.6), (ex + w * .45, 4), (ex + w + .6, 0)), SKIN[0], 1.35)
                for u in (-.8, -.3, .25, .8): f.stroke(Q((ex + u * w, 3 - abs(u) * 1.6), (ex + u * w * 1.3, 8.4 - abs(u) * 2.6)), SKIN[0], .7)
            b = 2.2 * p['brow']; b1, b2 = (b, -b * .5) if k else (-b * .5, b); f.form(Q((ex - w - 1.6, -8.6 + b1), (ex - w * .3, -13 + b1 * .4), (ex + w * .6, -12.6 + b2 * .4), (ex + w + 1.6, -8.4 + b2), (ex + w * .3, -9.6)), CLOUD, 2, .0, line=SKIN[1])
        f.form(Q((-6.6, -5), (-2.4, -5), (.6, 3), (.6, 9), (-11, 9), (-9.4, 3)), SKIN, 4, .10); z = Q((1.6, 10.4))[0]; f.orb(z[0], z[1], 3.8, 3.2, SKIN, .02, r1); z = Q((-11.6, 10))[0]; f.orb(z[0], z[1], 3.4, 3., SKIN, .06, r1); z = Q((-5.6, 8.6))[0]; f.orb(z[0], z[1], 6.6, 5.8, SKIN, .15, r1); z = Q((-7.4, 5.8))[0]; f.flat(np.hypot((X - z[0]) / 1.8, Y - z[1]) < 1, SKIN[5])
        for e in ((-9.4, 12.8), (-1.4, 13)): z = Q(e)[0]; f.flat(np.hypot((X - z[0]) / 1.5, Y - z[1]) < 1, SKIN[0])
        mo = p['mouth']; g = ((U + 4) / (8.6 + 1.4 * mo)) ** 2 + ((V - 20) / (1. + 8 * mo)) ** 2 < 1; f.flat(grow(g) & h, SKIN[1]); f.flat(g, WINE[0])
        if mo > .15: f.ink(g & (V > 20 + 3 * mo), WINE, np.full((H, W), .6), 0); f.flat(g & (V < 20 - 8 * mo + 3.6) & (U > -8.4) & (U < -3), CLOUD[5])
        if p['drool'] > 0: z = Q((2.6, 21 + 5 * mo))[0]; f.limb([z, (z[0] + .4, z[1] + 2 + 3 * p['drool']), (z[0] + .6, z[1] + 4 + 5 * p['drool'])], (.9, .8, 1.7), IRON, .4, n=14, line=SKIN[1])
        if hy_ > -66: f.form(P((-85, -42), (-73, -44), (-60, -36), (-42, -32.6), (-22, -35), (-10, -38), (-9, -31), (-24, -27), (-54, -25.6), (-81, -29)), CLOUD, 5, .04); f.stroke(P((-68, -39), (-65, -33)), CLOUD[2], .7); f.stroke(P((-20, -34), (-24, -30)), CLOUD[2], .7)
    # ---- the quilt: five floors, sewn one to the next
    T = p['top']; F0, F1, F2 = p['fold']; hem = [(89, -34), (88, -20), (74, -16), (60, -19), (46, -15), (32, -18), (18, -14), (F2[0] + 8, -17)]; m = ring(P(*T, *hem, F2, F1)); yt = np.where(m.any(0), m.argmax(0), 0)[None, :]; yb = B((0, -14))[1]; v = np.clip((Y - yt) / np.maximum(8, yb - yt), 0, 1); vv = v ** .78 * 3.05 + .02 * np.sin(X * .2); u = (X - CX - p['x'] - .55 * (F1[0] + 8)) / 17.5 + .10 * np.sin(v * 2.6 + .7) + 10.12; iu, iv = np.floor(u).astype(int), np.floor(vv).astype(int); a, b = u - iu - .5, vv - iv - .5
    sh = relief(m, 17) - .02 + .15 * np.sin((X - CX) * .11 + 1.2 + v * 1.4) * (.3 + .7 * v) - .13 * np.exp(-((X - CX - 31) / 9) ** 2) * (1 - v) - .10 * v; f.part(m, WINE, sh); kind = (iu * 2 + iv * 3) % 5; RM = (WINE, TEAL, NIGHT, OCHRE, TEAL)
    for k, rr in ((1, TEAL), (2, NIGHT), (3, OCHRE)): f.ink(m & (kind == k), rr, sh + (.12 if k == 2 else .02), .5)
    f.ink(m & (kind == 4), CLOUD[:4], sh - .12, .5)
    mo_ = {0: ((np.abs(a) < .20) & (b > -.10) & (b < .30) | (np.hypot(a, b + .10) < .20)) & ~((np.abs(a) < .10) & (np.abs((b * 8) % 1 - .5) < .2) & (b > -.12) & (b < .14)) | ((np.abs(a) < .30) & (np.abs(b - .28) < .05)), 1: np.abs(((b + .12 * np.sin(a * 13) + .5) * 3) % 1 - .5) < .16, 2: ((np.abs(a) < .05) | (np.abs(a * .5 + b * .87) < .05) | (np.abs(a * .5 - b * .87) < .05)) & (np.hypot(a, b) < .32), 3: (np.abs(a - .06 * np.sin(b * 9)) < .24 * np.clip((b + .36) / .5, 0, 1) * (b < .3)) & (b > -.36), 4: np.abs(a) + np.abs(b) + 1.6 * np.minimum(np.abs(a), np.abs(b)) < .34}
    for k, col in ((0, CLOUD[2]), (1, TEAL[3]), (2, CLOUD[3]), (3, WINE[3]), (4, OCHRE[3])): f.flat(m & (kind == k) & mo_[k] & (sh > .16), col)
    seam = (np.abs(a) > .5 - .055) | (np.abs(b) > .5 - .055); f.flat(m & seam & (v > .02), WOOD[1]); f.flat(m & seam & (((X + Y).astype(int)) % 4 == 0) & (sh > .3), CLOUD[3])
    if p['stars'] > 0: f.glow(np.where(m & mo_[4] | m & mo_[2] & (kind == 2) | m & (kind == 3) & mo_[3], p['stars'] * (.7 + .3 * np.sin(X * .3 + t * tau * 2)), 0) * (((kind == 4) | (kind == 2) | (kind == 3)) & m), DREAM)
    f.limb(P(*hem[1:], F2), (3.,) * 4, CLOUD, .0, lambda q, d: .20 * np.sin(q * 60), n=80)
    f.limb(P(F0, F1, F2), (5.6, 7., 5.4), NIGHT, .18, lambda q, d: .10 * np.sin(q * 11 + d), n=40)
    for k, q in enumerate((.10, .26, .42, .60, .76, .90)): z = curve(P(F0, F1, F2), q); z = (z[0] + (-2.4, 2.4, -.6)[k % 3], z[1]); g = np.abs(X - z[0]) + np.abs(Y - z[1]) < (1.8 if k % 2 else 1.2); f.flat(g & m | g & f.solid, OCHRE[3])
    if p['cover'] > .3:                                            # eight fingers that hold it tight
        for q0, sd in ((.30, 1), (.66, 1)):
            for k in range(4): z = curve(P(F0, F1, F2), q0 + k * .055); f.limb([(z[0] + 9, z[1] - 1), (z[0] + 1, z[1] - 1.6), (z[0] - 5, z[1] + 1)], (2.6, 2.8, 2.1), SKIN, .06 + .05 * (k % 2), n=14)
    if p['front'] == 1: arm()
    if p['doll'] is not None: doll(*p['doll'])
    for k, (x, y, z, a) in enumerate(p['shards']): q = [(CX + x + math.cos(a + u) * z * v, GROUND + y + math.sin(a + u) * z * v) for u, v in ((.3, 1.2), (1.9, .9), (3.3, 1.25), (4.9, .85))]; m = poly(q); f.part(m, NIGHT, .5, line=NIGHT[0]); f.flat(m & (((Y - GROUND - y) % 5 < 1) | ((X - CX - x + 3 * (k % 2)) % 7 < 1)), NIGHT[0])
    f.p = p; return f
def idle(i):
    t, b, l, l2, l3 = sway(i); top = [(x + .5 * l * (k / 7), y - (0, 1.6, 3.4, 2.6, 2.6, 2, 1, 0)[k] * b) for k, (x, y) in enumerate(BASE['top'])]; tw = 1.4 if i in (15, 16, 17) else 0
    return figure(t=t, top=top, fold=((-12 - .5 * b, -61 - 1.2 * b), (-8 - .8 * b, -42), (-4, -17)), head=(-46, -62 - .8 * b, -.74 + .025 * l), mouth=.35 + .22 * l, drool=.5 + .4 * l2, arm=((12, -68 - 2 * b), (10, -53 - 1.4 * b), (-3, -48 - .8 * b)), sw=.10 * l2, toes=.3 + .3 * l3 + tw, foot=(88, -56, .03 * l3 + (.09 if tw else 0)), cl=(0, -1.5 * l2, 1 + .008 * l), brow=.5 if i in (8, 9, 10) else 0, under=.8 + .12 * l3)
def pose(d, i, **k): return figure(**{**d, **k, 't': i / 24})
#  he turns over, and an arm comes with him
AT = steps(BASE, None, dict(top=((-14, -62), (0, -80), (16, -90), (32, -82), (48, -84), (62, -76), (76, -58), (86, -44)), fold=((-14, -63), (-10, -43), (-4, -17)), brow=.6, mouth=.1, drool=0, arm=((12, -73), (18, -58), (6, -54)), sw=.3, toes=.8, tilt=.01),
    dict(top=((-8, -64), (4, -86), (20, -94), (36, -84), (50, -82), (64, -76), (78, -60), (88, -44)), fold=((-9, -64), (-6, -43), (-4, -17)), head=(-42, -63, -.62), brow=1., arm=((10, -78), (26, -92), (20, -106)), ha=2.9, grip=2, front=0, doll=(-6, -34, .5), cl=(8, -8, .97), tilt=.03, foot=(90, -52, .2)),
    dict(top=((-4, -64), (10, -88), (26, -96), (40, -84), (54, -80), (66, -76), (79, -60), (88, -44)), fold=((-5, -64), (-3, -43), (-4, -17)), head=(-39, -64, -.52), arm=((14, -82), (38, -104), (40, -126)), ha=3.3, grip=1, doll=(-4, -26, 1.1), cl=(14, -16, .94), storm=.3, tilt=.055, hop=1, claws=.12, under=1.),
    dict(x=-6, top=((-22, -66), (-10, -92), (8, -98), (28, -86), (46, -78), (62, -68), (76, -54), (86, -42)), fold=((-22, -66), (-15, -44), (-6, -17)), head=(-50, -60, -.95), mouth=.9, arm=((-6, -84), (-46, -114), (-84, -104)), ha=1.3, doll=(2, -12, 1.5), cl=(-4, -8, 1.), tilt=-.03, hop=5, foot=(86, -60, -.25), claws=.45),
    dict(x=-10, hop=0, top=((-28, -60), (-16, -84), (4, -90), (26, -80), (46, -72), (62, -62), (76, -52), (86, -42)), fold=((-28, -61), (-20, -42), (-8, -17)), head=(-52, -56, -1.1), mouth=1.1, arm=((-14, -78), (-66, -74), (-100, -24)), ha=.95, doll=(8, -34, 2.6), cl=(-8, 4, 1.03), storm=.5, tilt=-.075, foot=(86, -62, -.35), toes=1.6, claws=.75),
    dict(mouth=.8, arm=((-14, -78), (-66, -70), (-100, -20)), ha=1.1, doll=(10, -42, 4.), tilt=-.045, cl=(-6, 6, 1.01), claws=.6),
    dict(x=-5, top=((-20, -62), (-8, -84), (10, -90), (30, -80), (48, -77), (62, -70), (76, -56), (86, -44)), fold=((-20, -62), (-13, -43), (-6, -17)), head=(-48, -59, -.9), mouth=.4, brow=.5, arm=((-4, -80), (-40, -102), (-66, -88)), ha=.8, grip=2, doll=(6, -36, 5.4), tilt=-.02, cl=(-2, 0, 1.), storm=.2, foot=(87, -58, -.1), toes=.8, claws=.25),
    dict(BASE, x=-1, top=((-14, -61), (0, -78), (16, -86), (32, -78), (48, -80), (62, -74), (76, -58), (86, -44)), arm=((12, -72), (14, -56), (0, -52)), sw=.35, brow=.2, mouth=.3, drool=.2), dict(BASE, sw=-.2, drool=.3, arm=((12, -69), (11, -54), (-3, -49))))
def attack(i):
    if i == 0: return idle(0)
    f = pose(AT[i], i)
    if i == 4: sweep(f, CX - 40, GROUND - 70, 72, 5.3, 3.4, 13, .95, DREAM)
    if i in (5, 6): k = i - 5; dust(f, CX - 116, GROUND + 1, 13, (34, 48)[k], (1.3, .8)[k], 3, None, .7); f.glow(blast(CX - 122, GROUND - 6, 30 + 8 * k, 1.2 - .5 * k, 2 + k, .8) * (~f.solid) * (Y < GROUND), DREAM)
    if i in (5, 6, 7): dust(f, CX + 66, GROUND + 1, 7, 16 + 5 * (i - 5), 1. - .3 * (i - 5), 5)
    return f
#  one eye. Only one, and only for a moment
UPT = ((-20, -68), (-8, -84), (12, -92), (32, -83), (50, -80), (64, -74), (77, -58), (87, -44)); PROP = ((8, -72), (0, -52), (-10, -42))
HV = steps(BASE, None, dict(brow=1., mouth=.12, drool=0., sw=.2, storm=.2), dict(head=(-46, -66, -.62), brow=1.4, mouth=.05, storm=.5, under=1.1, toes=1., cl=(1, -2, .98), top=((-12, -63), (0, -80), (16, -87), (32, -78), (48, -80), (62, -74), (76, -58), (86, -44))),
    dict(head=(-45, -74, -.45), top=UPT, fold=((-21, -69), (-15, -45), (-6, -17)), storm=.8, arm=((10, -76), (8, -60), (-3, -54)), cl=(3, -5, .97), sw=-.3), dict(head=(-44, -82, -.28), eyes=(0, .10), storm=1., cl=(5, -9, .95), under=.5, tilt=.01), dict(eyes=(0, .22), head=(-43, -85, -.2), mouth=.2, tilt=-.01, cl=(3, -10, .94)), dict(head=(-41, -87, -.12), eyes=(0, .38), tilt=.012, cl=(7, -12, .92), under=.2, toes=1.8, foot=(89, -54, .15)),
    dict(head=(-37, -88, .0), eyes=(0, .12), brow=1.8, mouth=.05, tilt=.03, cl=(12, -14, .9)), dict(x=-6, head=(-52, -82, -.22), eyes=(0, 1.25), look=(-3., .6), brow=-.6, mouth=1.15, tilt=-.04, cl=(-6, -8, 1.04), burst=1., under=0., top=((-18, -68), (-6, -90), (12, -95), (32, -84), (48, -78), (62, -70), (76, -56), (86, -44)), fold=((-18, -68), (-13, -45), (-6, -17)), arm=((2, -78), (-2, -60), (-12, -53)), sw=.6, foot=(86, -60, -.2)),
    dict(eyes=(0, 1.2), tilt=-.03, mouth=1.), dict(eyes=(0, 1.05), tilt=-.015, mouth=.8, cl=(-3, -8, 1.02)), dict(x=-3, eyes=(0, .6), head=(-48, -82, -.25), brow=0., mouth=.5, burst=.4, cl=(0, -7, 1.), storm=.7, tilt=0.), dict(eyes=(0, .2), x=0, head=(-44, -82, -.2), mouth=1.4, storm=.4, burst=0., top=UPT, fold=((-21, -69), (-15, -45), (-6, -17)), arm=((10, -75), (8, -59), (-3, -53)), sw=0.), dict(eyes=(0, 0), head=(-45, -76, -.42), mouth=1.2, storm=.2, under=.3, cl=(0, -3, 1.)), dict(BASE, head=(-46, -67, -.62), mouth=.6, drool=0., under=.6), dict(BASE, mouth=.4, drool=.2, sw=-.1))
def heavy(i):
    if i == 0: return idle(0)
    f = pose(HV[i], i, shards=[(-96 - (k * 37) % 62 - (i - 8) * (6 + 3 * (k % 3)), -24 - (k * 29) % 96 + (i - 8) ** 2 * 5 - (i - 8) * 8, 6.5 - 1.1 * (i - 8) + (k % 3), k * 1.3 + i * .5) for k in range(9)] if 8 <= i <= 11 else ()); p = f.p
    if p['eyes'][1] > .05:                                          # what comes out of it
        e = about((0, 0), p['head'][2], p['head'][:2])((8, -1)); x0, y0 = CX + p['x'] + e[0] - 6, GROUND + e[1]; an = np.arctan2(Y - y0 - 4, x0 - X); d = np.hypot(X - x0, Y - y0); o = p['eyes'][1]; w = .07 + .42 * min(1., o) * (i >= 8) * (1 if i < 10 else .8 if i == 10 else .3)
        st = noise(an * 14 + 30, d * .02 - i * 1.7, 9); L = (118, 126, 112, 90, 40)[i - 8] if 8 <= i <= 12 else 26 + 60 * o; f.glow(np.where(~f.solid & (np.abs(an - .10) < w * (.75 + .5 * st)) & (d < L * 1.1) & (X < x0), np.clip((.35 + .75 * o) * (1.1 - (np.abs(an - .10) / w) ** 2 * .7) * np.clip((1.08 - d / L) * 3.2, 0, 1) * (.72 + .5 * st), 0, 1.05), 0), DREAM)
    if i in (8, 9, 10):                                             # where he looks, the world cracks
        k = i - 8; o = (CX - 142, GROUND - 58)
        for j in range(5): a = 1.2 + j * 1.26; f.glow(bolt(o, (o[0] + math.cos(a) * (40 + 9 * k), o[1] + math.sin(a) * (44 + 10 * k)), 5 + j, 7, 1.7 - .4 * k, 2) * (1 - .25 * k) * (Y < GROUND), DREAM)
        f.glow(blast(o[0], o[1], 34 + 12 * k, 1.35 - .4 * k, 4 + k) * ~f.solid, DREAM)
    return f
#  under the covers nothing can get you
OVER = dict(top=((-80, -60), (-62, -92), (-36, -99), (-6, -90), (24, -84), (48, -82), (70, -64), (86, -44)), fold=((-78, -64), (-88, -44), (-78, -20)), who=1, cover=1., front=2)
CT = steps(BASE, None, dict(brow=.8, mouth=.1, drool=0., arm=((12, -70), (12, -56), (-2, -58)), grip=2, ha=.5, doll=(-2, -30, .3), toes=.8), dict(brow=1.2, top=((-22, -66), (-8, -82), (12, -86), (32, -78), (48, -80), (62, -74), (76, -58), (86, -44)), fold=((-24, -68), (-18, -46), (-8, -17)), arm=((4, -72), (-2, -62), (-20, -66)), ha=.8, doll=(0, -22, 1.), foot=(84, -52, .1)), dict(top=((-52, -76), (-38, -94), (-12, -92), (16, -84), (40, -81), (58, -76), (74, -60), (86, -44)), fold=((-54, -78), (-52, -50), (-40, -18)), cover=.6, front=2, foot=(80, -44, .15), cl=(0, -4, .98), doll=(4, -14, 1.5), stars=.5), dict(OVER, stars=.8, cl=(0, -7, .97), foot=(76, -36, .2), under=.4), dict(stars=1.1, top=((-79, -58), (-62, -89), (-36, -95), (-6, -88), (24, -82), (48, -80), (70, -62), (86, -44)), cl=(0, -4, 1.)), dict(stars=1.2, top=((-80, -61), (-62, -94), (-36, -102), (-6, -93), (24, -87), (48, -84), (70, -65), (86, -44)), cl=(0, -8, 1.03)), dict(stars=1.1, cl=(0, -7, 1.04)), dict(OVER, stars=.8, cl=(0, -4, 1.02)), dict(stars=.6, top=((-50, -74), (-36, -90), (-10, -90), (16, -84), (40, -81), (58, -76), (74, -60), (86, -44)), fold=((-52, -76), (-48, -50), (-36, -18)), foot=(82, -46, .1), cover=.6), dict(BASE, drool=0., mouth=.2, stars=0., top=((-20, -64), (-6, -80), (14, -84), (32, -77), (48, -80), (62, -74), (76, -58), (86, -44)), fold=((-21, -66), (-15, -45), (-7, -17)), arm=((8, -72), (6, -58), (-6, -56)), grip=2, doll=(-2, -30, .2)), None)
def cast(i):
    if i in (0, 11): return idle(0)
    f = pose(CT[i], i)
    if 4 <= i <= 8:
        k = i - 4; hot = np.zeros((H, W))
        for j in range(9): x, y, r = CX - 104 + (j * 83) % 208, GROUND - 26 - (j * 37) % 74 - 7 * k, (3.2, 4.6, 6., 5., 3.4)[(k + j) % 5]; dx, dy = np.abs(X - x), np.abs(Y - y); hot = np.maximum(hot, np.clip(1.1 - (dx + dy + 1.6 * np.minimum(dx, dy)) / r, 0, 1))
        f.glow(hot * ~f.solid, DREAM); sparks(f, [(CX - 100 + (j * 47) % 200, GROUND - 20 - ((j * 31) % 60) - 12 * k, 1.4 if (j + k) % 3 else .8) for j in range(13)], DREAM)
    return f
HT = steps(BASE, dict(hop=7, tilt=.06, x=5, head=(-34, -74, -.2), brow=1.8, mouth=1.1, drool=0., arm=((16, -78), (30, -84), (18, -98)), ha=2.6, grip=1, front=0, doll=(-20, -70, 1.4), cl=(12, -12, .92), storm=.7, top=((-4, -68), (8, -88), (24, -92), (38, -80), (52, -84), (66, -72), (78, -58), (87, -44)), fold=((-5, -68), (-4, -44), (-4, -17)), toes=2., foot=(92, -60, .3), under=1.1), dict(hop=11, tilt=.10, x=11, head=(-28, -78, .05), mouth=1.3, arm=((18, -80), (36, -92), (32, -110)), ha=3., doll=(-30, -92, 3.), cl=(20, -14, .88), storm=.9, foot=(94, -58, .45)),
    dict(hop=1, tilt=.03, x=7, head=(-40, -68, -.5), mouth=.6, arm=((14, -76), (24, -66), (10, -72)), ha=1.4, grip=2, front=1, doll=(-28, -72, 4.6), cl=(10, -4, .96), storm=.5, foot=(89, -58, .15), toes=1.), dict(hop=0, tilt=-.012, x=3, head=(-46, -60, -.85), brow=1., mouth=.3, doll=(-16, -46, 5.9), arm=((12, -70), (14, -56), (2, -52)), ha=.6, top=BASE['top'], fold=BASE['fold'], cl=(4, 0, 1.), storm=.25, toes=.6), dict(BASE, brow=.6, x=1, mouth=.2, drool=.1, sw=.4, cl=(1, 0, 1.)), dict(BASE, brow=.25, mouth=.3, drool=.3, sw=-.2), None)
def hurt(i): return idle(0) if i == 6 else pose(HT[i], i)
FLAT = dict(who=0, front=2, brow=0.)
DT = steps(BASE, dict(HT[0]), dict(HT[1]), dict(BASE, x=5, head=(-42, -78, -.3), eyes=(.12, .2), brow=.6, mouth=.2, drool=0., storm=.4, top=UPT, fold=((-21, -69), (-15, -45), (-6, -17)), arm=PROP, grip=2, doll=(-20, -34, 1.2), cl=(4, -8, .96), under=.5), dict(x=2, head=(-44, -84, -.12), eyes=(.6, .7), brow=-.6, mouth=.3, storm=0., doll=(-14, -26, 1.5), under=.2), dict(x=0, head=(-44, -87, .02), eyes=(1.15, 1.2), brow=-1.6, mouth=.5, look=(-2, .4), cl=(4, -11, .92), win=.8, under=0.), dict(look=(1.6, -1.6), eyes=(1.05, 1.1), cl=(6, -12, .82), win=.5, head=(-43, -87, .08)), dict(look=(-1, 1.), mouth=.75, cl=(8, -12, .66), win=0., eyes=(.9, .95), head=(-43, -86, .02), brow=-1.),
    dict(cl=(10, -12, .42), eyes=(1.2, 1.2), mouth=.9), dict(FLAT, cl=(12, -10, .001), top=((-12, -58), (0, -72), (16, -76), (32, -68), (48, -70), (62, -62), (76, -52), (86, -42)), fold=((-12, -58), (-8, -40), (-4, -17))), dict(top=((-11, -50), (0, -58), (16, -58), (32, -54), (48, -55), (62, -50), (76, -46), (86, -41)), fold=((-11, -50), (-8, -38), (-4, -17))), dict(top=((-10, -44), (0, -47), (16, -46), (32, -45), (48, -45), (62, -44), (76, -43), (86, -41)), fold=((-10, -45), (-7, -36), (-4, -17))), dict(top=((-10, -42), (0, -43), (16, -42), (32, -41.6), (48, -42), (62, -41), (76, -41.6), (86, -40)), fold=((-10, -43), (-7, -35), (-4, -17))))
def death(i):                                                       # he wakes up. That was all
    f = pose(DT[min(i, len(DT) - 1)], i)
    if i in (7, 8, 9, 10):
        k = i - 7; o = (CX - 44, GROUND - 84); f.glow(blast(o[0], o[1], (30, 50, 58, 60)[k], (.9, 1.35, .8, .35)[k], 3 + k) * (~f.solid if k in (0,) else 1) * (Y < GROUND - 40 if k else True), DREAM)
        sparks(f, [(CX - 80 + (j * 53) % 160, GROUND - 54 - (j * 37) % 40 - 15 * k, 1.5 - .3 * k) for j in range(16)], DREAM)
    f.gone = {11: .10, 12: .27, 13: .47, 14: .68, 15: .90, 16: 9}.get(i, 0); return f
CLIPS = dict(idle=(idle, 24), attack=(attack, 10), heavy=(heavy, 16), cast=(cast, 12), hurt=(hurt, 7), death=(death, 17)); STRIKES = dict(attack=[5], heavy=[8]); VOICE, LIGHT, BITS = 'oldwinter', DREAM, SKIN; HEAVY_VOICE = 'oldgod_heavy'
