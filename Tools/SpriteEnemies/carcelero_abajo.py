"""Carcelera de Abajo: there is no door she cannot open, if you give her the afternoon. She wears every key of the house, and never the one she wants."""
import kit; CANVAS = (304, 190, 184, 170); kit.canvas(*CANVAS)
from kit import *
SKIN = ramp('24163a', '54386e', '8a64a0', 'c090c4', 'ecc4dc'); DRESS = ramp('1c0a12', '4a1a1c', '823022', 'b85430', 'e8904e'); IRON = ramp('10141e', '34404e', '667888', 'a4b4bc', 'e4ecea'); BRASS = ramp('3c1e10', '8c5a1c', 'd09a30', 'f8dc78'); HAIR = ramp('22202e', '504e62', '8a8a9a', 'c4c4cc'); LEATHER = ramp('160e14', '33242a', '58424a', '84666a'); BONE = ramp('6a5a5c', 'c4b498', 'f6ecd0'); LIPS = ramp('4a0e24', 'a02a3c', 'e8605c'); LAMP = ramp('0c3a2c', '1c8a4c', '6ada5c', 'd0ff8c', 'fdffe4')
PALETTE = SKIN + DRESS + IRON + BRASS + HAIR + LEATHER + BONE + LIPS
#  hoop: the great ring she wears for a belt (its middle, its two radii, its turn); spin: how far its keys have run round it; fly: 0 they hang, 1 they stand out; lamp: how the lantern swings; lit: its light; e1, w1: elbow and wrist of the lantern arm; e2, w2: of the other one; g2: 0 fist with keys, 1 open; f1, f2: boots; own: she has taken the hoop off and swings it; nk: how many keys are left on it; bk2: her near arm goes behind her head; pick: she holds one key up to look at it, shine: and it is the good one; carry: she still has the lantern
BASE = dict(x=0., y=0., lean=0., sq=1., wide=1., head=(0., 0., 0.), jaw=0., eyes=.8, brow=0., look=0., hoop=(2., -46., 37., 9., 0.), spin=0., fly=0., sway=0., own=0, e1=(-33., -58.), w1=(-41., -72.), e2=(41., -58.), w2=(29., -46.), g2=1, lamp=0., lit=1., f1=(-14., 0.), f2=(15., 0.), hem=0., bun=0., t=0., loose=(), nk=17, carry=1, back=0, bk2=0, pick=0., shine=0.)
KEYS = ((22, 0, IRON), (29, 1, BRASS), (19, 2, IRON), (26, 0, IRON), (32, 2, IRON), (20, 1, BRASS), (27, 0, IRON), (23, 2, BRASS), (31, 1, IRON), (19, 0, IRON), (26, 2, IRON), (22, 1, BRASS), (29, 0, IRON), (20, 2, IRON), (25, 1, IRON), (21, 0, BRASS), (28, 2, IRON))      # length, shape of the handle, metal
def figure(**kw):
    p = dict(BASE); p.update(kw); f = Fig(); at = bend(p['x'], p['y'], p['lean'], p['sq'] * .885, p['wide'], tall=88.); hm = p['hem']; P = lambda *L: [at((q[0] + hm * max(0, 1 + q[1] / 46),) + tuple(q[1:])) for q in L]; ANY = np.ones((kit.H, kit.W), bool); floor = lambda y: min(GROUND - .8, y)
    def key(x, y, a, l, shape, r, k=1., lo=0.):                      # handle at x, y; the rest of it goes the way of a (0: down)
        dx, dy = math.sin(a), math.cos(a); n = (dy, -dx); Z = lambda u, v: (x + dx * u + n[0] * v, floor(y + dy * u + n[1] * v)); R = 3.5 * k
        f.limb([Z(R * 1.6, 0), Z(l, 0)], (1.35 * k, 1.2 * k), r, lo + .06, n=16)
        for u, w in ((l - 1.2 * k, 4.6 * k), (l - 4.4 * k, 3.4 * k)): f.slab([Z(u - 1.1 * k, .4), Z(u - 1.1 * k, w), Z(u + 1.1 * k, w), Z(u + 1.1 * k, .4)], r, .68 + lo)
        if shape == 0: f.orb(*Z(R * .6, 0), R, R, r, lo + .06); q = Z(R * .6, 0); f.flat(np.hypot(X - q[0], Y - q[1]) < R * .46, r[0])
        elif shape == 1:
            for u, v in ((R * 1.1, -R * .72), (R * 1.1, R * .72), (-R * .1, 0)): f.orb(*Z(u, v), R * .72, R * .72, r, lo + .08)
            for u, v in ((R * 1.1, -R * .72), (R * 1.1, R * .72), (-R * .1, 0)): q = Z(u, v); f.flat(np.hypot(X - q[0], Y - q[1]) < R * .3, r[0])
        else: f.form([Z(-R * .5, 0), Z(R * .2, -R * 1.1), Z(R * 1.5, -R * .8), Z(R * 1.9, 0), Z(R * 1.5, R * .8), Z(R * .2, R * 1.1)], r, 2, lo + .06); q = Z(R * .7, 0); f.flat(np.hypot(X - q[0], Y - q[1]) < R * .5, r[0])
    hx_, hy_, ra, rb, rr = p['hoop']; own = p['own']; hc = (CX + hx_, GROUND + hy_) if own else at((hx_, hy_)); c0, s0 = math.cos(rr), math.sin(rr); O = lambda th, k=1.: (hc[0] + (ra * k * math.cos(th)) * c0 - (rb * k * math.sin(th)) * s0, floor(hc[1] + (ra * k * math.cos(th)) * s0 + (rb * k * math.sin(th)) * c0))
    def hoop(front):                                                # its near half and its far half; the keys arrive late to everything
        if not p['nk']: return
        a, b = (0, math.pi) if front else (math.pi, tau)
        L = []
        for n in range(p['nk']):
            th = (tau * n / 17 + .10 + p['spin']) % tau
            if (th < math.pi) != bool(front) and not (own and front == 2): continue
            L.append((math.sin(th), th, n))
        T = [O(a + (b - a) * k / 24) for k in range(25)] if front != 2 else [O(tau * k / 40) for k in range(41)]; f.limb(T, (2., 2.), IRON, .04 if front else -.16, n=90)
        for _, th, n in sorted(L):
            q = O(th); l, sh, r = KEYS[n]; out = math.atan2(q[0] - hc[0], q[1] - hc[1]); hang = -.12 * math.cos(th) * -1 + p['sway'] * (.30 + .10 * math.sin(n * 2.1)); d = ((out - hang + math.pi) % tau) - math.pi; key(q[0], q[1] - 1.4, hang + d * p['fly'], l * (.8 if not front or own else 1.), sh, r, 1.12 if front else .9, 0. if front else -.2)
    def boot(q, lo):
        x, y = CX + p['x'] + q[0], GROUND - p['y'] - q[1]; f.form([(x - 5, y - 11), (x + 7, y - 11), (x + 8, y - 2), (x + 8, y + .5), (x - 13, y + .5), (x - 14.4, y - 3), (x - 10, y - 6.6), (x - 5, y - 7)], LEATHER, 4, lo + .08); f.stroke([(x - 12, y - 1.4), (x + 7, y - 1.4)], LEATHER[0], .6); f.form([(x - 14, y - .6), (x - 14, y - 4), (x - 10, y - 6), (x - 8.6, y - 1)], IRON, 2, lo + .06)
    if not own: hoop(0)
    boot(p['f2'], -.12); boot(p['f1'], .04)
    # her: a bell with a bosom
    body = f.form(P((-15, -83), (-24, -74), (-29, -61), (-26, -48), (-31, -34), (-37, -18), (-41, -5, 1), (-28, -3), (-14, -6), (1, -3), (16, -6), (30, -3), (42, -6, 1), (37, -20), (31, -36), (27, -48), (28, -62), (24, -76), (13, -84), (-1, -86)), DRESS, 14, .02, .08)
    for a, b, c, d in (((-20, -40), (-26, -22), (-30, -5), 1), ((-8, -38), (-10, -20), (-13, -7), 0), ((14, -38), (15, -22), (16, -7), 1), ((23, -40), (28, -22), (31, -5), 0)): f.stroke(P(a, b, c), DRESS[d], 1.2); f.stroke([(x + 1.8, y) for x, y in P(a, b, c)], DRESS[4], .6)
    f.stroke(P((-39, -10), (-20, -8.6), (0, -9.6), (20, -8.6), (40, -10.4)), DRESS[1], .8)
    ap = f.form(P((-17, -46), (-20, -30), (-22, -12), (-9, -10), (5, -11), (9, -30), (7, -46)), LEATHER, 6, .06, .12); f.stroke(P((-19, -28), (-20.6, -13.6), (-8, -12), (3.6, -13), (7, -30)), LEATHER[3], .5, ap); f.form(P((-14, -30), (-14.6, -20), (0, -20), (1, -30)), LEATHER, 3, .12); f.stroke(P((-14, -28.4), (1, -28.4)), LEATHER[0], .5)
    # bodice: a seam, a row of padlocks for buttons, and what holds it all up
    f.stroke(P((-26, -62), (-14, -53), (0, -54), (12, -52), (26, -61)), DRESS[0], 1.1); f.stroke(P((-6, -82), (-9, -68), (-7, -53)), DRESS[1], .8); f.stroke(P((8, -83), (15, -72), (18, -58)), DRESS[1], .7)
    for x, y in ((-7.6, -74), (-8.4, -65.6)): q = P((x, y))[0]; r = np.hypot(X - q[0], Y - q[1] + 2.4); f.flat((r < 2.9) & (r > 1.5) & (Y < q[1] - 1), IRON[3]); f.form([(q[0] - 3, q[1] - 1.8), (q[0] + 3, q[1] - 1.8), (q[0] + 3, q[1] + 3), (q[0] - 3, q[1] + 3)], BRASS, 2, .12); f.flat((np.abs(X - q[0]) < .7) & (np.abs(Y - q[1] - .8) < 1.4), BRASS[0])
    def sleeve(s, e, w, lo):                                         # a leg-of-mutton sleeve: a balloon, a tight cuff, a forearm to open cells with
        s, e, w = at(s), at(e), at(w); an = math.atan2(e[1] - s[1], e[0] - s[0]); n = (-math.sin(an), math.cos(an)); a2 = math.atan2(w[1] - e[1], w[0] - e[0]); u = (math.cos(a2), math.sin(a2))
        f.limb([(e[0] - u[0] * 1.6, e[1] - u[1] * 1.6), ((e[0] + w[0]) / 2, (e[1] + w[1]) / 2), w], (5.4, 5.6, 3.7), SKIN, lo + .02, n=30)
        f.form([(s[0] - n[0] * 5 - 2, s[1] - n[1] * 5), ((s[0] * .6 + e[0] * .4) - n[0] * 10, (s[1] * .6 + e[1] * .4) - n[1] * 10), (e[0] - n[0] * 7 + u[0], e[1] - n[1] * 7 + u[1]), (e[0] + u[0] * 4 - u[1] * 5, e[1] + u[1] * 4 + u[0] * 5), (e[0] + u[0] * 4 + u[1] * 5, e[1] + u[1] * 4 - u[0] * 5), (e[0] + n[0] * 6, e[1] + n[1] * 6), ((s[0] * .6 + e[0] * .4) + n[0] * 8, (s[1] * .6 + e[1] * .4) + n[1] * 8), (s[0] + n[0] * 6, s[1] + n[1] * 6)] if 0 else [(s[0] - n[0] * 7, s[1] - n[1] * 7), ((s[0] + e[0]) / 2 - n[0] * 9.4, (s[1] + e[1]) / 2 - n[1] * 9.4), (e[0] - n[0] * 6.4, e[1] - n[1] * 6.4), (e[0] + math.cos(an) * 5, e[1] + math.sin(an) * 5), (e[0] + n[0] * 6.4, e[1] + n[1] * 6.4), ((s[0] + e[0]) / 2 + n[0] * 8, (s[1] + e[1]) / 2 + n[1] * 8), (s[0] + n[0] * 6, s[1] + n[1] * 6)], DRESS, 7, lo + .08)
        f.stroke([(s[0], s[1]), ((s[0] + e[0]) / 2 - n[0] * 3, (s[1] + e[1]) / 2 - n[1] * 3), e], DRESS[1], .7); f.limb([(e[0] + u[0] * 4 - u[1] * 5.4, e[1] + u[1] * 4 + u[0] * 5.4), (e[0] + u[0] * 5, e[1] + u[1] * 5), (e[0] + u[0] * 4 + u[1] * 5.4, e[1] + u[1] * 4 - u[0] * 5.4)], (1.3, 1.5, 1.3), BONE, lo + .1, n=16); return w, a2
    def fist(w, a, lo, keys, k=1.):
        H = lambda *L: [(w[0] + (x * math.cos(a) - y * math.sin(a)) * k, floor(w[1] + (x * math.sin(a) + y * math.cos(a)) * k)) for x, y in L]
        if keys:                                                    # between the knuckles, the way she was taught
            for j, l in ((0, 13), (1, 15), (2, 12)): q = H((5, -3.6 + 3.4 * j))[0]; key(q[0], q[1], math.pi / 2 - a + (-.22 + .2 * j), l, 0, IRON if j != 1 else BRASS, .8)
        f.form(H((-1, -5), (5, -6), (9.4, -4), (9.6, 3), (6, 6), (-1, 5)), SKIN, 4, lo + .08)
        for j in range(3): f.stroke(H((6, -2.6 + 2.8 * j), (9.4, -2.4 + 2.8 * j)), SKIN[1], .5)
    def lantern():
        e, w = at(p['e1']), at(p['w1']); a = math.atan2(w[1] - e[1], w[0] - e[0]); q = (w[0] + 5 * math.cos(a) - 2, w[1] + 5 * math.sin(a) + 3); a = p['lamp']; q = q if p['carry'] == 1 else (CX + p['carry'][0], GROUND + p['carry'][1]); c, s = math.cos(a), math.sin(a); Z = lambda *L: [(q[0] + x * c + y * s, floor(q[1] - x * s + y * c)) for x, y in L]
        f.stroke(Z((-4.6, 10), (-4, 4), (0, 1), (4, 4), (4.6, 10)), IRON[2], .9, ANY, 30); f.form(Z((-6, 10), (0, 5.4), (6, 10)), IRON, 2, .1, soft=False); f.slab(Z((-6, 10), (-7, 25), (7, 25), (6, 10)), LEATHER, .1); f.form(Z((-8, 24.6), (8, 24.6), (7, 28.6), (-7, 28.6)), IRON, 2, .08, soft=False)
        o = Z((0, 18))[0]
        if p['lit'] > .05: d = np.hypot((X - o[0]) / 5.6, (Y - o[1]) / 7.2); f.glow(np.where(d < 1, (1.1 - .8 * d) * min(1, .55 + .45 * p['lit']), 0), LAMP); f.glow(np.maximum(f.lit * 0., tongue(o[0], o[1] + 4, 11 * p['lit'], 3.2, math.sin(tau * 3 * p['t']) - 5 * a, p['t'] * 3)), LAMP)
        for x in (-3, 3): f.stroke(Z((x, 10), (x * 1.12, 25)), IRON[1], .6, ANY, 14)
        f.stroke(Z((-6.4, 10), (-7.2, 25)), IRON[3], .7, ANY, 14); f.stroke(Z((6.4, 10), (7.2, 25)), IRON[1], .8, ANY, 14)
    s1, s2 = (-19, -72), (20, -73)
    def lamp_arm():
        if p['carry']: lantern()
        w, a = sleeve(s1, p['e1'], p['w1'], .02); fist(w, a, .04, 0)
    def near_arm():
        w, a = sleeve(s2, p['e2'], p['w2'], .06)
        if p['pick'] > .05:
            q = (w[0] + 7 * math.cos(a), w[1] + 7 * math.sin(a)); key(q[0], q[1], math.pi - .25 + p['sway'] * .1, 25 * p['pick'], 1, BRASS, 1.2)
            if p['shine']: d = np.hypot(X - q[0] - 4, Y - q[1] + 16); an = np.arctan2(Y - q[1] + 16, X - q[0] - 4); f.glow(np.where((np.abs(np.sin(an * 4)) * d < 2.4) & (d < 22 * p['shine']) & (d > 7), 1.05 - d / 26, 0) * (~f.solid), LAMP)
        fist(w, a, .08, p['g2'] == 0)
    if p['back']: lamp_arm()
    if p['bk2']: hoop(2); near_arm()
    if not own: hoop(1)
    # head: chin first; the bun is held by the key of the chapel, which is why nobody has been able to open it
    hd = about((-3, -84), p['head'][2], p['head'][:2]); nk_ = at((-3, -84)); K = lambda *L: [(nk_[0] + z[0] + 3, min(GROUND + .5, nk_[1] + (z[1] + 84) * .93)) + tuple(z[2:]) for z in (hd(q) for q in L)]; j = p['jaw']; bn = p['bun']
    q, q2 = K((30 + bn, -113 - .4 * bn), (6, -95)); key(q[0], q[1], math.atan2(q2[0] - q[0], q2[1] - q[1]), 27, 1, BRASS, 1.2)
    f.form(K((8, -103), (9, -110), (16, -113), (23, -109), (24, -101), (18, -95.6), (11, -97)), HAIR, 6, .08); f.stroke(K((11, -108), (16, -106), (22, -107.6)), HAIR[1], .6); f.stroke(K((10, -103.6), (16, -101), (23, -103)), HAIR[1], .6); f.stroke(K((13, -99), (17, -97.6), (21, -99)), HAIR[1], .5)
    f.form(K((-13, -83), (-11, -78), (0, -76), (13, -78), (15, -84), (6, -88), (-8, -88)), BONE, 3, .0); f.stroke(K((-9, -83), (-6, -79), (0, -80), (6, -79), (11, -83)), BONE[0], .6)       # the collar, starched
    if j > .8: f.form(K((-19, -90), (-20, -84 + j), (-13, -80 + j), (0, -80 + j), (10, -84 + j * .6), (12, -92)), SKIN, 5, -.02); f.flat(ring(K((-18, -91), (-18, -86 + j), (-11, -83.6 + j), (0, -84 + j), (5, -91))), LIPS[0]); f.form(K((-14, -84 + j), (-7, -87 + j * .8), (0, -85 + j), (-7, -82.6 + j)), LIPS, 2, .1, line=LIPS[0])
    h = f.form(K((-19, -92), (-17, -101), (-9, -106), (2, -106), (11, -101), (15, -92), (14, -84), (6, -79.4 - (3 if j > .8 else 0)), (-8, -78 - (5 if j > .8 else 0)), (-17, -81 - (4 if j > .8 else 0)), (-20, -86)), SKIN, 9, .08, .06)
    f.form(K((8, -94), (13, -96), (16, -91), (12, -87)), SKIN, 2, .02, line=SKIN[1]); q = K((13.6, -87))[0]; key(q[0], q[1], p['sway'] * .5, 9, 0, BRASS, .62)
    f.form(K((-14.6, -103), (-9, -107.6), (2, -108.4), (12, -103.6), (17, -94), (13.6, -92.6), (9, -98), (3, -102.4), (-6, -103)), HAIR, 4, .10)
    for a, b, c in (((8, -106), (-2, -106.4), (-10, -104)), ((11, -104), (7, -103), (3, -103)), ((13, -102), (13, -98), (13.6, -94))): f.stroke(K(a, b, c), HAIR[1], .6)
    for e, r_, s in ((-13.6, 3.2, 1), (-1.6, 4.2, -1)):
        q = K((e, -93))[0]; o = p['eyes']; b_ = (.5 + p['brow']) * s; f.flat((np.hypot((X - q[0]) / (r_ + 1.4), (Y - q[1] - .4) / (r_ + 1.2)) < 1) & h, SKIN[1]); m = (np.hypot(X - q[0], (Y - q[1]) / .92) < r_) & h; f.flat(m, SKIN[0]); lid = Y > q[1] - r_ + 2 * r_ * (1 - min(1., o)) + b_ * .5 * (X - q[0]); f.glow(np.where(m & lid, 1. - .14 * np.hypot(X - q[0] + 1, Y - q[1]), 0), LAMP); f.flat(m & lid & (np.hypot(X - q[0] + .9 - 1.2 * p['look'], Y - q[1] - .3 - .8 * abs(p['look'])) < 1.15), SKIN[0])
    b_ = p['brow']; f.form(K((-19.4, -98.4 - b_), (-11, -96.4 + 1.4 * b_), (-7.6, -95.4 + 1.4 * b_), (-3, -97 + b_), (5, -99.6 - b_), (4.4, -101.6 - b_), (-3, -99.4 + b_), (-8, -97.6 + 1.4 * b_), (-17, -100.6)), HAIR, 2, -.28, line=HAIR[0])
    f.form(K((-11, -95), (-14.6, -91), (-15, -87.6), (-9, -86.6), (-5.6, -89), (-7, -94)), SKIN, 3, .16); q = K((-11.6, -88))[0]; f.flat(np.hypot(X - q[0], Y - q[1]) < .7, SKIN[0])
    q = K((3.4, -87.6))[0]; f.orb(q[0], q[1], 1.5, 1.4, SKIN, -.2, line=SKIN[1])
    if j <= .8: f.form(K((-17, -83.4), (-10, -85.6), (-2, -84), (-8, -81.4)), LIPS, 2, .12, line=LIPS[0]); f.stroke(K((-17, -83.2), (-10, -83.6), (-2, -84)), LIPS[0], .6); f.slab(K((-15, -83.4), (-12.4, -83.6), (-14, -88)), BONE, .9); f.slab(K((-5.4, -84), (-2.8, -84.4), (-3.4, -88.4)), BONE, .8)
    else: f.teeth(K((-17, -88))[0], K((2, -88.6))[0], 5, 2.4, BONE, .9); f.slab(K((-15.6, -84 + j), (-12.6, -83.6 + j), (-14.6, -89 + j)), BONE, .9); f.slab(K((-3, -83.6 + j), (0, -84 + j), (-.6, -89 + j)), BONE, .8)
    f.stroke(K((5, -92), (7, -86), (4, -82)), SKIN[1], .6)
    if not p['back']: lamp_arm()
    if own and not p['bk2']: hoop(2)
    if not p['bk2']: near_arm()
    for x, y, a, n in p['loose']: l, sh, r = KEYS[n % 17]; key(CX + x, GROUND + y, a, l, sh, r)
    f.p = p; return f
def idle(i):
    t, b, l, l2, l3 = sway(i); k = ease((i - 6) / 3.) * (1 - ease((i - 16) / 3.)); no = math.sin((i - 10) * 2.2) * (10 <= i <= 15)          # this one? no. this one neither
    return figure(t=t, sq=1 + .012 * b, lean=-1. * l, head=(-.4 * l2 + 1.6 * no, .4 * l2 + 1.4 * k, .03 * l2 + .10 * k), look=.9 * k, brow=.5 * k, eyes={2: .4, 3: .06, 4: .5}.get(i, .8 - .15 * k), e2=(41 - 4 * k, -58 + 3 * k), w2=(29 - 22 * k, -46 - 12 * k), pick=k if k > .3 else 0, e1=(-33 - .4 * l, -58 - .5 * b), w1=(-41 - .5 * l, -72 - b), lamp=.09 * l3, sway=.32 * l3 + .16 * no, hem=.7 * l3, bun=.4 * l3)
def behind(f, draw):                                                # light that passes at her back
    k, l, c = f.solid.copy(), f.lit.copy(), f.light.copy(); draw(); f.lit = np.where(k, l, f.lit); f.light[k] = c[k]
def lost(k, n=6, x=0, y=-40, w=16.): return tuple((x + (w * (.5 + (a * 7 % 5) / 3.)) * k ** .8 * math.cos(a * 2.3 + .6) * 1.2, min(-3., y - (20 + 6 * (a % 3)) * k * abs(math.sin(a * 1.7 + .5)) * (2 - k) + 16 * k * k * k), (a * 1.3 + k * 4) if k < 1.6 else (1.57 if a % 2 else -1.57), a * 3 + 1) for a in range(n))
AT = steps(BASE, None, dict(lean=5, sq=.96, head=(1, 1, .06), brow=.8, e2=(40, -52), w2=(33, -41), sway=-.6, spin=.12, lamp=.25, w1=(-39, -68), t=.1), dict(own=1, x=3, lean=9, sq=.95, head=(1, 1, .08), brow=1., hoop=(50, -58, 27, 17, .5), fly=.55, spin=.9, sway=.5, e2=(44, -62), w2=(50, -72), e1=(-31, -54), w1=(-40, -62), lamp=.5, hem=1., t=.2), dict(x=6, lean=14, sq=.93, wide=1.02, head=(2, 2, .14), jaw=2., brow=1.2, hoop=(50, -104, 24, 21, .3), fly=.9, spin=2., sway=0., bk2=1, e2=(36, -86), w2=(16, -102), lamp=.9, hem=-1.5, bun=2., f1=(-15, 3), t=.3),
    dict(x=-14, lean=-9, sq=1.03, wide=.99, head=(-1, 0, -.10), jaw=5., eyes=1.05, hoop=(-46, -116, 25, 23, -.2), fly=1., spin=3.4, e2=(20, -98), w2=(1, -106), e1=(-38, -56), w1=(-50, -64), lamp=-.9, hem=3., bun=-3., f1=(-22, 6), f2=(14, 0), t=.4), dict(bk2=0, x=-22, lean=-21, sq=.91, wide=1.05, head=(-3, 3, -.22), jaw=7., eyes=1.1, hoop=(-94, -13, 32, 10.5, -.05), fly=.85, spin=4.6, sway=-.4, e2=(-20, -52), w2=(-46, -40), e1=(-42, -66), w1=(-47, -84), lamp=-1.3, hem=5., bun=-4., f1=(-26, 0), f2=(20, 0), loose=lost(.6, 7, -94, -14, 22.), t=.5), dict(lean=-18, sq=.90, head=(-3, 3, -.16), jaw=3., eyes=.9, hoop=(-94, -10, 33, 9, 0.), fly=.95, sway=.3, lamp=.5, hem=1., bun=0., loose=lost(1.2, 7, -94, -14, 22.), t=.6),
    dict(x=-16, lean=-5, sq=.95, wide=1.01, head=(0, 1, .02), jaw=0., eyes=.8, hoop=(-46, -30, 34, 13, .25), fly=.4, spin=5.2, sway=1.2, e2=(16, -44), w2=(-4, -36), e1=(-34, -58), w1=(-43, -70), lamp=.6, hem=-2., bun=1.5, f1=(-17, 0), f2=(16, 0), loose=lost(1.7, 7, -94, -14, 22.), t=.7), dict(own=0, x=-6, lean=2, sq=.97, wide=1., head=(1, 1, .05), brow=.4, hoop=(1, -36, 38, 10, .08), fly=.1, spin=6., sway=-.8, e2=(41, -52), w2=(34, -39), w1=(-41, -72), e1=(-33, -58), lamp=-.4, hem=1., bun=-.5, f1=(-14, 2), t=.85), dict(x=-1, lean=0, sq=.99, head=(0, 0, .01), brow=.1, hoop=(2, -44.6, 37, 9, 0.), fly=0., spin=6.283, sway=.35, e2=(41, -57), w2=(30, -45), lamp=.15, hem=-.3, bun=0., f1=(-14, 0), f2=(15, 0), loose=(), t=.95))
def attack(i):
    f = idle(0) if i == 0 else figure(**AT[i])
    if i == 4: behind(f, lambda: sweep(f, CX - 4, GROUND - 58, 92, 5.8, 4.25, 20, .85, STEELARC))
    if i == 5: behind(f, lambda: (sweep(f, CX - 26, GROUND - 46, 92, 4.6, 3.1, 14, .55, STEELARC), f.glow(blast(CX - 98, GROUND - 10, 40, 1.1, 5, .62), LAMP))); dust(f, CX - 94, GROUND - 1, 9, 42, 1.1, 3); sparks(f, [(CX - 94 + 44 * math.cos(a), GROUND - 12 - 30 * abs(math.sin(a * 1.7)), 1.3) for a in range(9)], LAMP)
    if i == 6: behind(f, lambda: f.glow(blast(CX - 98, GROUND - 12, 32, .34, 7, .6), LAMP)); dust(f, CX - 94, GROUND - 2, 8, 46, .7, 3)
    return f
CT = steps(BASE, None, dict(sq=.97, head=(0, 1, .03), w1=(-40, -66), e1=(-32, -55), lamp=.3, brow=.5, sway=-.3, t=.08), dict(sq=.95, lean=3, head=(1, 2, .06), w1=(-37, -58), e1=(-31, -50), lamp=.5, lit=.6, eyes=.5, sway=.4, e2=(40, -54), w2=(26, -42), t=.17), dict(sq=1.02, lean=-1, head=(-1, -1, -.05), w1=(-41, -86), e1=(-34, -65), lamp=-.5, lit=1.1, eyes=.9, brow=.2, sway=-.7, t=.25), dict(sq=1.03, lean=-3, head=(-2, -2, -.10), w1=(-46, -95), e1=(-38, -73), lamp=.3, lit=1.4, eyes=1.1, brow=.8, sway=.5, t=.33), dict(x=-3, look=-.4, head=(-3, -1, -.10), f1=(-14, 4), lean=-5, lamp=-.25, sway=-.6, t=.42), dict(x=-5, f1=(-14, 0), lean=-3, look=.3, head=(0, -1, .02), lamp=.2, sway=.6, t=.5), dict(x=-2, look=.8, f2=(15, 4), lean=2, head=(2, -1, .10), lamp=-.2, sway=-.6, t=.58), dict(x=0, f2=(15, 0), look=0., lean=0, head=(0, -1, 0.), lamp=.2, lit=1.2, sway=.5, t=.67), dict(sq=.99, w1=(-41, -84), e1=(-34, -66), head=(0, 0, 0), lamp=-.3, lit=1.1, eyes=.85, brow=.3, sway=-.4, e2=(41, -57), w2=(28, -45), t=.75), dict(sq=.98, w1=(-41, -73), e1=(-33, -58), lamp=.25, lit=1., brow=.1, sway=.3, t=.88), None)
def cast(i):
    if i in (0, 11): return idle(0)
    f = figure(**CT[i]); k = {3: .45, 4: .85, 5: 1., 6: 1., 7: 1., 8: .8, 9: .35}.get(i, 0)
    if k:                                                           # her light, and the shadow that every bar in the house throws in it
        def cell():
            q = (CX - 45 + p_[0], GROUND - 88); g = np.zeros((kit.H, kit.W))
            for n in range(9): x = CX - 60 + 15 * n; top = GROUND - (56 + 58 * k) - 12 * math.cos((n - 4) * .36); g = np.maximum(g, np.where((np.abs(X - x) < 1.7) & (Y > top) & (Y < GROUND), .50 * k + .18 * (X < x), 0)); g = np.maximum(g, np.where(np.abs(X - x) + np.abs(Y - top + 2) < 3.6, .72 * k, 0))
            for y in (18, 78): g = np.maximum(g, np.where((np.abs(Y - GROUND + y * (.6 + .4 * k)) < 1.5) & (np.abs(X - CX) < 63), .5 * k, 0))
            f.glow(g, LAMP)
        p_ = (f.p['x'],); behind(f, cell); sparks(f, [(CX - 58 + (a * 37 % 116), GROUND - 22 - ((a * 29 + i * 9) % 92), .9 + (a % 3 == 0)) for a in range(8)], LAMP)
    return f
HT = steps(BASE, dict(x=7, lean=13, sq=.97, head=(3, -2, .28), jaw=6., eyes=1.05, brow=-1., hoop=(0, -52, 38, 11, -.2), sway=-1.5, e1=(-36, -70), w1=(-41, -88), lamp=1.2, e2=(43, -66), w2=(50, -82), bun=5., hem=-3., loose=lost(.4, 3), f1=(-15, 3), t=.1), dict(x=12, lean=18, sq=.94, head=(5, -1, .40), jaw=7., hoop=(-1, -54, 39, 13, -.32), sway=-2.2, w1=(-37, -94), lamp=1.7, e2=(44, -72), w2=(48, -92), bun=7., hem=-5., loose=lost(.8, 3), f1=(-15, 6), t=.2), dict(x=9, lean=9, sq=.95, head=(2, 1, .16), jaw=2., eyes=.5, hoop=(2, -44, 38, 9, .1), sway=1.2, e1=(-34, -62), w1=(-42, -76), lamp=-.8, e2=(42, -60), w2=(40, -62), bun=-2., hem=1., loose=lost(1.2, 3), f1=(-14, 0), t=.35), dict(x=5, lean=2, sq=.97, head=(0, 1, 0), jaw=0., eyes=.8, brow=1., hoop=(2, -44, 37, 9, 0.), sway=-.7, w1=(-41, -71), e1=(-33, -58), lamp=.5, e2=(41, -57), w2=(32, -48), bun=1., hem=-.5, loose=lost(1.7, 3), t=.5), dict(x=2, lean=0, sq=.99, head=(0, 0, 0), brow=.8, hoop=BASE['hoop'], sway=.4, lamp=-.2, w2=(29, -46), bun=0., hem=.3, look=.5, t=.7), dict(x=0, sq=1., brow=.4, sway=-.1, lamp=.1, e2=(41, -58), w1=(-41, -72), hem=0., look=0., loose=(), t=.9), None)
def hurt(i): return idle(0) if i == 6 else figure(**HT[i])
def spill(k): return tuple((2 + 37 * math.cos(tau * n / 17 + .1) * (1 + .42 * min(1., k)), min(-2.6 - 1.6 * (n % 3), -44 + 54 * k * k * (.8 + .06 * (n % 4))), (0. if k < .3 else (1.5 if n % 2 else -1.5) * min(1, k)) + .12 * math.sin(n), n) for n in range(17))
DT = steps(BASE, dict(HT[0]), dict(HT[1]), dict(HT[3], nk=0, eyes=1., brow=-1., look=.9, jaw=2., head=(0, 2, .08), loose=spill(.35), t=.3), dict(x=4, lean=0, sq=.98, head=(0, 3, .12), jaw=5., brow=-1.2, e1=(-34, -62), w1=(-33, -76), lamp=-.5, e2=(38, -62), w2=(20, -78), loose=spill(.8), hem=0., lit=.8, t=.4), dict(sq=.86, wide=1.04, lean=-6, head=(-2, 6, -.10), jaw=3., carry=(-58, -31), lamp=0., lit=.7, e1=(-34, -46), w1=(-42, -28), e2=(36, -46), w2=(31, -26), loose=spill(1.1), t=.5), dict(sq=.66, wide=1.12, lean=-12, head=(-4, 4, -.18), jaw=0., eyes=.8, brow=0., look=-.4, lit=.55, e1=(-36, -36), w1=(-46, -12), e2=(34, -36), w2=(22, -14), t=.6), dict(sq=.56, wide=1.17, lean=-10, head=(-4, 3, -.10), eyes=1., brow=-1., jaw=3., look=.6, e2=(33, -44), w2=(24, -66), pick=1., shine=.6, lit=.45, t=.7), dict(sq=.55, head=(-3, 1, .04), e2=(31, -50), w2=(22, -78), shine=1., jaw=5., t=.75), dict(sq=.50, wide=1.2, head=(-5, 5, -.24), jaw=1., eyes=.4, w2=(27, -66), e2=(33, -44), shine=.5, lit=.3, t=.8), dict(sq=.46, wide=1.22, head=(-8, 10, -.42), jaw=0., eyes=.05, brow=0., e2=(42, -30), w2=(56, -18), shine=0., lit=.18, t=.85), dict(sq=.45, lit=0., t=.9))
def death(i):
    f = figure(**DT[min(i, len(DT) - 1)])
    if i in (4, 5, 6): dust(f, CX + 2, GROUND - 1, 10, 52, (.6, .9, .6)[i - 4], 4)
    f.gone = {11: .10, 12: .27, 13: .47, 14: .68, 15: .90, 16: 9}.get(i, 0); return f
CLIPS = dict(idle=(idle, 24), attack=(attack, 10), cast=(cast, 12), hurt=(hurt, 7), death=(death, 17)); STRIKES = dict(attack=[5]); VOICE, LIGHT, BITS = 'jailer', LAMP, DRESS
