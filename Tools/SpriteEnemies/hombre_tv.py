"""Señor Televisor: a gentleman of the days of colour. He has come unplugged and has not noticed; the only thing on is you, losing."""
import kit; CANVAS = (344, 164, 206, 144); kit.canvas(*CANVAS)
from kit import *
SUIT = ramp('2a180c', '6c4212', 'b0781a', 'e2ac34', 'fadc7c'); CASE = ramp('1c0c12', '4c2218', '86482a', 'bc7a46', 'ecb67c'); GREY = ramp('20202e', '55566a', '9a9aa8', 'd2d0d2', 'fbf8f0'); TIE = ramp('4a1420', 'b8382c', 'f07840'); TUBE = ramp('060e18', '0c2432', '15465a', '2c7c8c'); AIR = ramp('12404e', '2aa0a8', '7cf0dc', 'eafff4', 'ffffff'); BARS = ramp('e8e4d8', 'e8d848', '48d0c8', '4cc050', 'c84cb8', 'd03c38', '3c50c0')
PALETTE = SUIT + CASE + GREY + TIE + TUBE + BARS
#  hip; k1, f1 / k2, f2: knees and feet (with the turn of the shoe); hd: where the set is, its turn, and stretch: the cable of the neck; e1, w1: elbow and wrist of the arm on the hip, h1: turn of that glove; e2, w2: the arm of the remote, rc: where it points
#  ch: what is on: 'face', 'snow', 'bars', 'you', 'loud', 'line', 'dot', 'off'; eye, mouth: of the face; hue: how bright; an: the two aerials; cord: the flex, late; vol: how big the case swells; tear: rows of the picture out of place; tint: 'grey' or 'bars' over all of him
BASE = dict(x=0., y=0., lean=0., sq=1., hip=(4., -39.), k1=(-3., -20.), f1=(-8., 0., 0.), k2=(13., -20.), f2=(17., 0., .0), hd=(-3., -76., -.05), e1=(29., -46.), w1=(18., -38.), h1=2.6, e2=(-22., -45.), w2=(-35., -53.), rc=-2.95, ch='face', eye=1., mouth=.3, hue=1., an=(-1.95, -1.05), al=1., cord=0., vol=0., tear=0., tint=None, t=0., tick=0, smug=1.)
def figure(**kw):
    p = dict(BASE); p.update(kw); f = Fig(); at = bend(p['x'], p['y'], p['lean'], p['sq'], 1., 80.); P = lambda *L: [at(q) for q in L]; t = p['t']
    G = lambda q: (CX + p['x'] + q[0], GROUND + q[1])
    # the flex: out of the back of the jacket, along the floor, to a plug that is in nothing
    c_ = p['cord']; L = [at((9, -40)), at((20, -33)), G((28 + c_, -14)), G((30 + c_, -3)), G((34 + c_ * .6, -1.6)), G((39, -2.4 - abs(c_) * .4)), G((44, -2.2))]; f.limb(L, (1.3,) * 3, GREY[:4], -.12, n=70); q = L[-1]; f.form([(q[0] - 1, q[1] - 2.6), (q[0] + 4, q[1] - 3.2), (q[0] + 6, q[1] - 1), (q[0] + 4, q[1] + 1.6), (q[0] - 1, q[1] + 1.4)], GREY, 2, -.1); [f.slab([(q[0] + 6, q[1] + v), (q[0] + 10, q[1] + v), (q[0] + 10, q[1] + v + 1.2), (q[0] + 6, q[1] + v + 1.2)], SUIT, .7) for v in (-2.4, .2)]
    def glove(w, a, lo, shape):
        W_ = w; c, s = math.cos(a), math.sin(a); Q = lambda *L: [(W_[0] + u * c - v * s, min(GROUND + .6, W_[1] + u * s + v * c)) for u, v in L]
        if shape == 'fist': f.form(Q((-2, -3.4), (3, -4.4), (7.4, -3.2), (8, 1.6), (4.6, 4), (-2, 3)), GREY, 3, lo + .08); [f.stroke(Q((3 + 1.7 * k, -3.4), (3.2 + 1.7 * k, 2)), GREY[1], .5) for k in range(3)]
        else:
            for k, L_ in enumerate((6.4, 7.6, 7.2, 5.6)): f.limb(Q((4, -2.6 + 1.7 * k), (4 + L_ * .5, -3.4 + 2.2 * k), (4 + L_, -3.6 + 2.5 * k)), (1.6, 1.5, 1.2), GREY, lo + .1, n=16, line=GREY[1])
            f.limb(Q((2, -2), (5, -6), (8, -7.4)), (1.6, 1.4, 1.1), GREY, lo + .1, n=16, line=GREY[1]); f.form(Q((-2, -3), (3, -4), (6.4, -3.2), (6.4, 3.4), (2, 4), (-2, 2.8)), GREY, 3, lo + .08)
        f.form(Q((-3.4, -3.8), (-.4, -4), (-.4, 3.8), (-3.4, 3.6)), GREY, 2, lo - .02); f.stroke(Q((0, 0), (3, -.4)), GREY[1], .5)
    def sleeve(s0, e, w, lo):                                      # one length of cloth: shoulder pad, elbow with its folds, cuff
        S = at(s0); E = G(e) if p['sq'] < .9 else at(e); W_ = G(w) if p['sq'] < .9 else at(w); f.limb([S, ((S[0] + E[0]) / 2, (S[1] + E[1]) / 2), E, ((E[0] + W_[0]) / 2, (E[1] + W_[1]) / 2), W_], (6., 5., 4.6, 4.3, 4.4), SUIT, lo + .05, lambda q, d: .10 * (np.sin(q * 34) > .6), n=50)
        d = (E[0] - S[0], E[1] - S[1]); n = math.hypot(*d) or 1; f.stroke([(E[0] - d[1] / n * 3, E[1] + d[0] / n * 3), E], SUIT[1], .7); f.stroke([(E[0] - d[1] / n * 2 - d[0] / n * 4, E[1] + d[0] / n * 2 - d[1] / n * 4), (E[0] - d[0] / n * 3, E[1] - d[1] / n * 3)], SUIT[1], .6); return W_
    # far arm: the remote, pointed like a duelling pistol
    W2 = sleeve((-9, -57), p['e2'], p['w2'], -.12); a = p['rc']; c, s = math.cos(a), math.sin(a); R = lambda *L: [(W2[0] + u * c - v * s, min(GROUND + .6, W2[1] + u * s + v * c)) for u, v in L]; up = 1 if c > 0 else -1
    f.form(R((3, -2.6), (17, -2.6), (18.4, 0), (17, 2.6), (3, 2.6)), GREY[:2] + GREY[:2] + GREY[1:3], 2, .0); [f.flat(np.hypot(X - q[0], Y - q[1]) < .9, BARS[k_]) for q, k_ in zip(R((8.4, -.9 * up), (11, -.9 * up), (13.6, -.9 * up)), (5, 1, 2))]; glove(W2, a, .02, 'fist')
    # legs: long, pressed, and very wide at the bottom
    def trouser(h, k, q, lo):
        K, F_ = at(k) if p['sq'] > .9 else G(k), G(q[:2]); o = lambda A, B: (lambda dx, dy: (dx / (math.hypot(dx, dy) or 1), dy / (math.hypot(dx, dy) or 1)))(B[0] - A[0], B[1] - A[1]); H_ = at(h); d1, d2 = o(H_, K), o(K, F_); an = (F_[0], F_[1] - 4.2)
        c, s = math.cos(q[2]), math.sin(q[2]); B = lambda *L: [(F_[0] + u * c - v * s, min(GROUND + .6, F_[1] + u * s + v * c)) + tuple(z) for u, v, *z in L]; f.form(B((-14, .5, 1), (-14.6, -2.4), (-11, -4.6), (-4, -6), (4, -6), (4.4, .5, 1)), CASE, 3, lo + .06); f.slab(B((-14, -1.2), (4.4, -1.2), (4.4, .6), (-14, .6)), CASE, .2); f.stroke(B((-12.6, -3), (-9.4, -4)), CASE[4], .7)
        m = f.form([(H_[0] + d1[1] * 6.6, H_[1] - d1[0] * 6.6), (K[0] + d1[1] * 4.6, K[1] - d1[0] * 4.6), (an[0] + d2[1] * 7.4 - 1, an[1] - d2[0] * 7.4 + 1, 1), (an[0], an[1] + 1.8), (an[0] - d2[1] * 7.4 + 1, an[1] + d2[0] * 7.4 + 1.4, 1), (K[0] - d1[1] * 4.4, K[1] + d1[0] * 4.4), (H_[0] - d1[1] * 6, H_[1] + d1[0] * 6)], SUIT, 5, lo + .05); f.stroke([(H_[0], H_[1] + 4), (K[0] + d1[1], K[1]), (an[0] + d2[1] * 2.4, an[1])], SUIT[4 if lo > -.05 else 3], .6, m); f.stroke([(K[0] - 3, K[1] - 1), (K[0] + 2, K[1] + .6)], SUIT[1], .6, m)
    hx_, hy_ = p['hip']; trouser((hx_ + 5, hy_), p['k2'], p['f2'], -.16); trouser((hx_ - 3, hy_ + 1), p['k1'], p['f1'], .02)
    # jacket: shoulders of a wardrobe, waist of a wasp
    j = f.form(P((-7, -61), (-15, -57), (-13, -48), (-7, -41), (-10, -31, 1), (0, -28.6), (9, -28.6), (18, -31.4, 1), (15, -42), (19, -50), (20, -58), (12, -62), (2, -63)), SUIT, 9, .06)
    for u in (-9, -2, 5, 12): f.stroke(P((u, -60), (u + 1, -45), (u + 1.6, -30)), SUIT[1], .4, j & (Y.astype(int) % 3 != 0))
    f.form(P((-7, -62), (6, -63), (4, -52), (0, -45, 1), (-5, -52)), GREY, 3, .08); f.form(P((-3, -60), (2, -60), (1.6, -57), (3.6, -48), (.2, -44.6, 1), (-3.6, -48), (-1.6, -57)), TIE, 2, .12); [f.stroke(P((-3, v), (3, v - 2)), BARS[0], .6) for v in (-53, -49.4)]
    f.form(P((-8, -62.6), (-13.6, -56), (-10, -54.6), (-11.4, -51.6, 1), (-1, -43.4, 1), (-5, -52)), SUIT, 2, .16); f.form(P((6, -63.6), (14, -57), (10.6, -55), (12, -51.6, 1), (1, -43, 1), (4.4, -52)), SUIT, 2, .20)
    f.stroke(P((0, -43), (.6, -36), (-1, -29)), SUIT[0], .8); [f.orb(q[0], q[1], 1.4, 1.4, CASE, .3) for q in P((-3.6, -40), (4.6, -40), (-3.4, -35.4), (4.8, -35.4))]; f.stroke(P((8, -36.6), (14.6, -37.4)), SUIT[1], .8); f.form(P((9, -52), (10.4, -56), (12, -53), (14, -56), (15, -51.6)), TUBE[2:] + AIR[1:3], 2, .1)
    # neck: a coil of cable in a starched collar
    hdx, hdy, hr = p['hd']; o = at((hdx, hdy)); n0 = at((-1, -60)); hc, hs = math.cos(hr + .008 * p['lean']), math.sin(hr + .008 * p['lean']); vs = 1 + .10 * p['vol']; N = lambda *L: [(o[0] + (u * hc - v * hs) * vs, min(GROUND + .6, o[1] + (u * hs + v * hc) * vs)) + tuple(z) for u, v, *z in L]; n1 = N((4, 13))[0]
    d = math.hypot(n1[0] - n0[0], n1[1] - n0[1]); f.limb([n0, ((n0[0] * 2 + n1[0]) / 3 - .05 * d, (n0[1] * 2 + n1[1]) / 3 - .10 * d), ((n0[0] + n1[0] * 2) / 3 + .05 * d, (n0[1] + n1[1] * 2) / 3 + .04 * d), n1], (3.4, 3., 3., 3.4), GREY[:4], .0, lambda q, z: -.4 * ((q * max(3, d / 4.6)) % 1 > .62), n=60)
    f.form(P((-8, -61), (-6, -65.4), (-1, -61.4, 1), (4, -65.8), (8, -62), (5, -59), (-1, -57.6, 1), (-6, -58.6)), GREY, 2, .16)
    # aerials behind the set
    b0 = N((5, -13))[0]
    for k, A in enumerate(p['an']): L_ = (13, 15)[k] * p['al']; e = (b0[0] + L_ * math.cos(A + hr), b0[1] + L_ * math.sin(A + hr)); f.limb([b0, ((b0[0] + e[0]) / 2, (b0[1] + e[1]) / 2 + .6), e], (1.1, .9, .8), GREY, .2, n=26); f.orb(e[0], e[1], 1.9, 1.9, TIE, .2)
    f.form(N((0, -13), (2, -17), (8, -17), (10, -13)), GREY[:4], 3, .1)
    # the set: walnut, round-shouldered, seen a little from its left
    f.slab(N((16, -13.6), (24, -10.6), (24, 9.6), (16, 13.6)), CASE, .34, .2, .1); [f.stroke(N((18.4, v), (22.2, v * .86)), CASE[0], .7) for v in (-7, -4, -1, 2, 5)]
    f.form(N((-19, -12), (-16, -14.6), (0, -15.4), (17, -14.8), (24, -11.4), (17, -12.6), (0, -13)), CASE, 3, .2)
    h = f.form(N((-20, -11), (-16.6, -14), (0, -14.6), (15, -14), (18, -11), (18, 11), (15, 14), (0, 14.4), (-16.6, 14), (-20, 11)), CASE, 6, .10); [f.stroke(N((-18, v), (-4, v + .8), (16, v - .4)), CASE[1], .45, h) for v in (-12.6, 12.4, 10.8)]
    f.form(N((-18, -8), (-15.6, -11.6), (-3, -12.4), (7, -11.6), (9.4, -8), (9.4, 7.6), (7, 11), (-3, 11.8), (-15.6, 11), (-18, 7.6)), GREY, 2, .04)
    m = f.form(N((-16.4, -7), (-14.4, -10), (-4, -10.8), (5.6, -10), (7.8, -7), (7.8, 6.6), (5.6, 9.4), (-4, 10.2), (-14.4, 9.4), (-16.4, 6.6)), TUBE, 6, .10)
    for v, k in ((-8, 0), (-1.6, 1)): q = N((13.4, v))[0]; f.orb(q[0], q[1], 2.5, 2.5, GREY, .1); z = p['tick'] * (1.3 if k else -.8) + k; f.stroke([q, (q[0] + 2 * math.cos(z), q[1] + 2 * math.sin(z))], GREY[0], .6)
    [f.stroke(N((11.2, v), (15.8, v)), CASE[0], .6) for v in (4, 6, 8, 10)]
    # what is on
    u = ((X - o[0]) * hc + (Y - o[1]) * hs) / vs + 4.3; v = (-(X - o[0]) * hs + (Y - o[1]) * hc) / vs + .3; hu = p['hue']; ch = p['ch']; lines = .10 * ((Y.astype(int) % 2) == 0); hot = np.where(m, (.20 + .10 * (1 - (u / 13) ** 2 - (v / 11) ** 2)) * hu, 0)
    def pic(g, k): hot[:] = np.where(m & g, k * hu, hot)
    if ch == 'face':
        ey, mo = p['eye'], p['mouth']
        for u0, w_ in ((-6.8, 2.5), (3.2, 3.1)):                   # two lit windows with a lid each, and somebody looking out of them to the left
            e_ = 3.6 * max(.2, ey); g = (np.abs(u - u0) < w_) & (np.abs(v + 3.4) < e_) & (v > -3.4 - e_ + p['smug'] * (1. + .62 * (u - u0) * (1 if u0 < 0 else -1))); pic(g, .95)
            if ey > .5: pic(g & (np.abs(u - u0 + 1.) < 1.05) & (np.abs(v + 2.6) < 1.5), .0)
        if mo < .5: q = 5. + 1.5 * mo * np.cos(u * .36 + .6) + (.5 * np.sin(u * 2.2 + t * 40) if mo < 0 else 0); pic((np.abs(v - q) < .8) & (np.abs(u + 1.8) < 6.4), .92); pic((np.abs(v - q + 1.2) < .7) & (np.abs(np.abs(u + 1.8) - 6.4) < .8), .92)
        else: g = ((u + 1.8) / 7.2) ** 2 + ((v - 5) / (3.4 * mo)) ** 2 < 1; pic(g, .92); pic(((u + 1.8) / 5.8) ** 2 + ((v - 5) / (3.4 * mo - 1.4)) ** 2 < 1, .30); pic(g & (np.abs(v - 5 + 3.4 * mo - 1.4) < .9), .92)
    elif ch == 'snow': rng = np.random.default_rng(int(t * 97) + 5); hot = np.where(m, rng.random((H, W)) ** 1.4 * hu, 0)
    elif ch == 'loud':
        for k in range(7): z = 2 + 8 * abs(math.sin(k * 1.7 + t * 30)); pic((np.abs(u + 9 - 3. * k) < 1.1) & (v > 7 - z * 1.4) & (v < 7.6), .95 if k % 2 else .7)
    elif ch == 'you':                                              # a very small hero, on her back, and a cross where the score goes
        pic(np.abs(v - 8.6) < .6, .5); iu, iv = np.floor(u + 12).astype(int), np.floor(v + 9).astype(int)
        for r_, row in enumerate(('.......#..#..##......', '.......#.#..#..#.....', '.......##...#..#.....', '.......#.#..#..#.....', '.......#..#..##......', '.....................', '..................#..', '.................###.', '..................#..', '..###.............#..', '.#####..........#.#..', '.#####.#####..#.###..', '.###############.##..', '..###.######..##..#..')):
            for c_, z in enumerate(row):
                if z == '#': pic((iv == r_) & (iu == c_ + 1), .95 if r_ > 5 else .7)
    elif ch == 'line': pic((np.abs(v) < .9) & (np.abs(u) < 11.6), 1.); pic((np.abs(v) < 2) & (np.abs(u) < 7) & (np.abs(v) >= .9), .5)
    elif ch == 'dot': z = np.hypot(u, v); hot = np.where(m, np.clip(1.15 - z / 3., 0, 1) * hu, 0)
    elif ch == 'off': hot = np.zeros((H, W))
    if ch == 'bars':
        for k in range(7): f.flat(m & (np.floor((u + 12.4) / 3.6) == k) & (v < 5), BARS[k])
        f.flat(m & (v >= 5), GREY[0]); f.flat(m & (v >= 5) & (np.abs(u + 2) < 4), GREY[4])
    elif ch != 'off': f.glow(np.where(m, np.clip(hot - lines * (hot > .15) * (hot < .5), 0, 1), 0), AIR)
    f.flat(m & (np.abs(u + 9.4 + v * .5) < .8) & (v < -5) & (v > -8.6), GREY[4])
    # near arm: hand on hip, elbow out, as in his best years
    W1 = sleeve((15, -57), p['e1'], p['w1'], .06); glove(W1, p['h1'], .08, 'open')
    if p['tint'] == 'grey':                                        # for a moment he is from before colour
        g = f.solid & ~m; lum = f.rgb[g].astype(float) @ np.array([.3, .59, .11]) / 255; f.rgb[g] = np.array(GREY, np.uint8)[np.clip((lum * 5.6).astype(int), 0, 4)]
    if p['tint'] == 'bars':
        g = f.solid & ~m; lum = f.rgb[g].astype(float) @ np.array([.3, .59, .11]) / 255; k = (np.floor((X[g] - CX - p['x'] + 60) / 8) % 7).astype(int); f.rgb[g] = np.where((lum < .26)[:, None], np.array(GREY[0], np.uint8), np.where((lum > .72)[:, None], np.array(GREY[4], np.uint8), np.array(BARS, np.uint8)[k]))
    if p['tear']:                                                  # the picture slips: whole bands of him go sideways
        for y0 in range(8, H - 4, 9):
            s_ = int(round(p['tear'] * math.sin(y0 * 2.7 + t * 31) * (1 if y0 % 2 else .5)))
            if s_:
                for A in (f.rgb, f.solid, f.light, f.lit): A[y0:y0 + 5] = np.roll(A[y0:y0 + 5], s_, 1)
    f.p = p; f.scr = o; f.tip = R((18, 0))[0]; f.aer = b0; f.m = m; return f
def idle(i):
    t, b, l, l2, l3 = sway(i); on = 11 <= i <= 17; tap = max(0., math.sin(tau * 3 * t)) * (i < 9)      # he poses; now and then he goes over to what he really wanted to show you
    return figure(t=t, sq=1 + .008 * b, lean=1.2 * l, hip=(4 + 1.2 * l, -39), hd=(-3 + 1. * l2, -76 + .6 * l2, -.05 + .05 * l2), an=(-1.95 + .10 * l3, -1.05 + .10 * l3), k1=(-3 + .4 * l, -20 - .8 * tap), f1=(-8, 0, .16 * tap), e1=(29 + .6 * l, -46 - .6 * b), e2=(-22 - .4 * l, -45 - .5 * l), w2=(-35 - .6 * l2, -53 - 1.2 * l2 + (1.6 if i in (11, 18) else 0)), rc=-2.95 + .06 * l3 + (.10 if i in (11, 18) else 0), cord=1.4 * l3,
        ch='snow' if i in (11, 18) else 'you' if on else 'face', eye=.16 if i in (4, 5) else 1., mouth=.3 + .15 * l if i < 19 else .62, tick=1 if 11 <= i < 18 else 0)
AT = steps(BASE, None,
    dict(ch='loud', tick=.6, lean=4, sq=.98, hd=(2, -75, .07), w2=(-30, -62), e2=(-23, -48), rc=-2.4, cord=-1, an=(-2.05, -1.0), vol=.4),
    dict(tick=1.4, lean=8, sq=.96, hd=(9, -79, .17), vol=1.1, w2=(-26, -68), rc=-2.1, e1=(31, -50), w1=(20, -40), k1=(-6, -21), f1=(-11, -2, -.15), an=(-2.3, -.8), cord=-2, hue=1.05),
    dict(tick=2.2, lean=12, sq=.95, hd=(14, -82, .26), vol=2., w2=(-22, -72), rc=-1.8, k1=(-10, -25), f1=(-17, -9, -.35), an=(-2.6, -.5), cord=-3, hue=1.15),
    dict(ch='face', smug=0., eye=1., mouth=1.1, x=-10, lean=-12, sq=1.02, hd=(-34, -78, -.10), vol=1., e1=(30, -56), w1=(42, -62), h1=-.4, e2=(-16, -44), w2=(-22, -30), rc=-4.1, k1=(-18, -22), f1=(-28, -6, -.2), k2=(14, -20), f2=(20, 0, .1), an=(-1.0, -.4), cord=5),
    dict(x=-18, lean=-20, sq=.93, hd=(-62, -68, -.06), vol=2.4, eye=.9, mouth=1.6, hue=1.2, e1=(32, -50), w1=(45, -58), w2=(-20, -26), k1=(-22, -18), f1=(-28, 0, 0), k2=(16, -16), f2=(27, -1, .4), an=(-1.5, -.1), cord=7),
    dict(ch='loud', hd=(-60, -67, -.02), vol=1.8, an=(-2.3, -.9), cord=3), dict(ch='face', eye=.16, mouth=.8, x=-11, lean=-6, sq=.97, hd=(-26, -72, .10), vol=.6, hue=1., e1=(30, -48), w1=(28, -36), h1=1.8, e2=(-21, -44), w2=(-31, -44), rc=-3.4, k1=(-12, -20), f1=(-19, 0, 0), k2=(14, -19), f2=(20, 0, 0), an=(-.9, -.3), cord=-3),
    dict(x=-4, lean=3, sq=1.02, hd=(3, -79, .07), vol=0., eye=1., mouth=.4, smug=1., e1=(29, -47), w1=(18, -38), h1=2.6, e2=(-22, -45), w2=(-34, -51), rc=-3.05, k1=(-6, -20), f1=(-11, 0, 0), k2=(13, -20), f2=(17, 0, 0), an=(-2.3, -1.4), cord=2), dict(x=-1, lean=0, sq=.99, hd=(-4, -75, -.07), an=(-1.8, -.95), cord=-1, k1=(-4, -20), f1=(-9, 0, 0)))
def attack(i):
    f = idle(0) if i == 0 else figure(**{**AT[i], 't': i / 10})
    if i in (2, 3): a = [(f.aer[0] + L * math.cos(A + .2), f.aer[1] + L * math.sin(A + .2)) for L, A in zip((13, 15), AT[i]['an'])]; f.glow(np.maximum(bolt(a[0], a[1], i, 3., 1., 1), bolt(a[0], a[1], i + 9, 5., .8, 1) * .7) * (~f.solid), AIR)
    if i in (5, 6):
        o = (f.scr[0] - 22, f.scr[1] + 2); k = 1. if i == 5 else .75; d = np.hypot(X - o[0], Y - o[1]); an = np.arctan2(Y - o[1], -(X - o[0])); hot = np.zeros((H, W))
        for j in range(4): R_ = 14 + 15 * j + 5 * (i - 5); z = np.where((np.abs(an) < .72 - .03 * j) & (np.abs(d - R_ - 2.2 * np.sign(np.sin(an * 16 + j))) < 1.9), 1.1 - .17 * j, 0); hot = np.maximum(hot, z)
        hot = np.maximum(hot, np.where((X < o[0]) & (np.abs(an) < .60) & (d < 62) & (noise(X * .9, Y * .9 + i * 7, 4) > .72), .8 - d / 110, 0))
        for j in range(3): hot = np.maximum(hot, bolt(o, (o[0] - 50 + 6 * j, o[1] - 24 + 24 * j), i * 7 + j, 7., 1.2, 2))
        f.glow(hot * k * (~f.solid), AIR); f.glow(blast(o[0] - 52, o[1] + 2, 12 * k, 1., i) * (~f.solid), AIR); dust(f, CX - 46, GROUND - 1, 6, 22, .8 * k, 2)
    return f
CT = steps(BASE, None,
    dict(w2=(-31, -62), e2=(-26, -47), rc=-.6, hd=(-2, -77, .02), smug=0., mouth=-.2, cord=1),
    dict(ch='line', w2=(-30, -64), rc=-.5, tick=1, hd=(-3, -73, -.02), sq=.97, an=(-1.7, -1.3)),
    dict(ch='bars', tint='bars', tick=1.6, sq=1.03, lean=0, hd=(-2, -79, 0.), hip=(3, -39), e1=(20, -45), w1=(19, -33), h1=1.6, e2=(-14, -45), w2=(-14, -33), rc=1.57, k1=(-3, -20), f1=(-6, 0, 0), k2=(11, -20), f2=(13, 0, 0), an=(-1.57, -1.5), cord=0),
    dict(ch='snow', tint=None, tick=2.2, tear=3, hd=(-3, -76, 0.)),
    dict(ch='face', tint='grey', tear=0, tick=2.8, smug=0., mouth=-.6, eye=.8, sq=.95, lean=-3, hip=(3, -37), hd=(-5, -74, -.14), e1=(27, -44), w1=(34, -32), h1=.6, e2=(-20, -42), w2=(-29, -30), rc=2.4, k1=(-14, -20), f1=(-9, 0, .0), k2=(21, -20), f2=(20, 0, 0), an=(-2.4, -.7), cord=2),
    dict(ch='snow', tint=None, tick=3.4, tear=-3, sq=1.),
    dict(ch='face', tick=4., tear=0, smug=0., eye=1., mouth=1., sq=1.03, lean=6, hip=(9, -39), hd=(-6, -78, -.18), e1=(30, -66), w1=(40, -84), h1=-1.3, e2=(-22, -48), w2=(-34, -40), rc=2.7, k1=(-4, -20), f1=(-12, 0, .1), k2=(17, -21), f2=(17, 0, 0), an=(-1.5, -.7), cord=4, hue=1.15),
    dict(tick=4., sq=1.02, lean=4, hd=(-5, -77, -.10), w1=(38, -87), h1=-1.5, mouth=.9, an=(-2.2, -1.3), cord=-2, hue=1.1),
    dict(smug=1., mouth=.6, lean=1, sq=.98, hip=(5, -39), hd=(-3, -75, -.03), e1=(31, -50), w1=(28, -42), h1=2.1, w2=(-35, -48), e2=(-22, -45), rc=-3.1, k1=(-3, -20), f1=(-9, 0, 0), k2=(13, -20), an=(-1.8, -.9), cord=-1, hue=1., tick=4.6), dict(sq=1., lean=0, e1=(29, -46), w1=(19, -38), h1=2.5, mouth=.4, w2=(-35, -52), rc=-3., f1=(-8, 0, 0), hip=(4, -39), an=(-2., -1.1), cord=.6, tick=6.28), None)
def cast(i):
    if i in (0, 11): return idle(0)
    f = figure(**{**CT[i], 't': i / 12}); o = f.scr; k = {3: .6, 4: .5, 5: .6, 6: .5, 7: 1., 8: .9, 9: .4}.get(i, 0)
    if i in (1, 2): q = f.tip; [f.glow(np.where((np.abs(np.hypot(X - q[0], Y - q[1]) - 5 - 5 * j) < .8) & (np.abs(np.arctan2(Y - q[1], X - q[0]) + .5) < .7), .8 - .2 * j, 0) * (~f.solid), AIR) for j in range(2)]
    if k:
        an = np.arctan2(Y - o[1], X - o[0]); d = np.maximum(np.abs(X - o[0]) / 1.15, np.abs(Y - o[1])); w = 24 + 3 * (i % 2); n = 14; z = an * n / tau + .5 * (i % 2); f.glow(np.where((np.abs(z % 1 - .5) * np.hypot(X - o[0], Y - o[1]) * tau / n < 1.2) & (d > w) & (d < w + 3 + 7 * k * (.6 + .4 * (np.floor(z) % 2))), .95 - .04 * (d - w), 0) * (~f.solid), AIR)
        sparks(f, [(o[0] + (34 + 10 * (j % 3)) * math.cos(j * 2.4 + i * .3), o[1] + (28 + 8 * (j % 3)) * math.sin(j * 2.4 + i * .3), .9 + .4 * (j % 2)) for j in range(8)], AIR)
    return f
HT = steps(BASE,
    dict(ch='snow', tear=5, x=7, lean=13, sq=.97, hd=(5, -77, .30), an=(-2.6, -1.7), e1=(30, -54), w1=(41, -64), h1=-.8, e2=(-20, -56), w2=(-30, -70), rc=-1.9, k1=(-5, -22), f1=(-12, -7, -.4), cord=-5, tick=1),
    dict(tear=8, x=12, lean=19, sq=.94, hd=(9, -74, .44), an=(-2.9, -2.), w1=(44, -70), w2=(-28, -75), f1=(-13, -11, -.6), k1=(-6, -24), f2=(20, 0, 0), cord=-7),
    dict(tear=4, x=11, lean=7, sq=.96, hd=(0, -76, .06), an=(-1.4, -.6), e1=(29, -48), w1=(33, -36), h1=1.6, e2=(-21, -46), w2=(-33, -46), rc=-3.4, k1=(-2, -20), f1=(-5, 0, 0), cord=4),
    dict(tear=2, ch='bars', x=6, lean=0, sq=.97, hd=(-4, -75, -.10), an=(-2.2, -1.2), cord=3, f2=(18, 0, 0)), dict(tear=0, ch='face', smug=1.6, mouth=-.8, x=2, lean=-1, sq=.99, hd=(-4, -76, -.08), e1=(29, -46), w1=(18, -38), h1=2.6, w2=(-35, -51), rc=-3., f1=(-7, 0, 0), f2=(17, 0, 0), an=(-1.9, -1.), cord=-1), dict(x=0, mouth=-.2, lean=0, smug=1.2, cord=.5, sq=1., hd=(-3, -76, -.05), f1=(-8, 0, 0), w2=(-35, -53), rc=-2.95, k1=(-3, -20)), None)
def hurt(i): return idle(0) if i == 6 else figure(**{**HT[i], 't': i / 7})
DT = steps(BASE, dict(HT[0]), dict(HT[1]),
    dict(new=1, ch='face', smug=0., eye=1., mouth=-.9, x=8, lean=3, sq=.99, hd=(-2, -76, .04), an=(-2.5, -.6), e1=(27, -48), w1=(31, -36), h1=1.6, e2=(-20, -46), w2=(-29, -40), rc=-3.6, cord=1, k1=(-5, -20)),
    dict(ch='you', tear=2, hue=.95, lean=1, hd=(-4, -74, -.10)), dict(ch='snow', tear=4, hue=.8, sq=.96, k1=(-8, -19), k2=(17, -19), an=(-2.7, -.3), cord=-2, hd=(-2, -75, .10)),
    dict(ch='line', tear=0, hue=1.1, sq=.84, lean=-2, hd=(-4, -76, -.04), e1=(26, -36), w1=(27, -22), h1=1.7, e2=(-18, -34), w2=(-21, -20), rc=-4.3, k1=(-13, -16), k2=(21, -16)),
    dict(ch='dot', sq=.62, lean=-6, hd=(-8, -76, -.12), e1=(27, -26), w1=(30, -12), e2=(-20, -24), w2=(-25, -10), rc=-4.4, k1=(-17, -14), f1=(-9, 0, 0), k2=(24, -14), f2=(18, 0, 0), an=(-2.9, -.1), cord=2),
    dict(hue=.9, sq=.40, lean=-10, hd=(-20, -58, -.30), e1=(26, -14), w1=(34, -5), h1=.6, e2=(-20, -14), w2=(-32, -5), rc=-3.2, k1=(-15, -9), k2=(24, -9), an=(-3.1, .1), cord=-1),
    dict(hue=.7, sq=.33, hd=(-28, -44, -.10), an=(-3.2, .2), cord=0, w1=(36, -4)), dict(hue=.5, sq=.31, hd=(-29, -46, -.14)), dict(hue=.35, hd=(-29, -46.4, -.13)), dict(ch='off'))
def death(i):
    f = figure(**{**DT[min(i, len(DT) - 1)], 't': i / 17}); q = f.aer
    if i in (4, 5): sparks(f, [(q[0] + (9 + 3 * k) * math.cos(-.3 - k * .5), q[1] + (9 + 3 * k) * math.sin(-.3 - k * .5), 1.3) for k in range(6)], AIR)
    if i in (7, 8): dust(f, CX - 4, GROUND - 1, 9, 40, 1. if i == 7 else .6, 4)
    if 6 <= i <= 12: f.smoke([(q[0] + 3 + 2.4 * math.sin(k * 1.4 + i), q[1] - 5 - 7 * k, 2.4 + .9 * k, 1.1) for k in range(min(5, i - 4))], GREY[:4])
    f.gone = {11: .10, 12: .27, 13: .47, 14: .68, 15: .90, 16: 9}.get(i, 0); return f
CLIPS = dict(idle=(idle, 24), attack=(attack, 10), cast=(cast, 12), hurt=(hurt, 7), death=(death, 17)); STRIKES = dict(attack=[5]); VOICE, LIGHT, BITS = 'automaton', AIR, SUIT
