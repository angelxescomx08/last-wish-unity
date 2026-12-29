"""Zorro de Nueve Pelajes: nine coats, one on top of the other, and not one of them is his. He would rather you did not touch."""
import kit; CANVAS = (300, 164, 180, 138); kit.canvas(*CANVAS)
from kit import *
SNOW = ramp('4a3e68', '9a92b8', 'd4cee0', 'f4f0f4', 'ffffff'); RUST = ramp('3a1018', '8c2c20', 'd05a28', 'f4944a', 'ffc88c'); SILVER = ramp('2c3040', '606a80', 'a0aabc', 'dce2ea'); NIGHT = ramp('0e0c1c', '26233e', '48456c', '78769c'); HONEY = ramp('4a2410', 'b06a1c', 'f0b040', 'ffe28c'); ROSE = ramp('4c0e34', 'b03068', 'f06c94', 'ffb8c4'); PLUM = ramp('240c34', '582472', '9048ac', 'c88ad8'); LAGOON = ramp('0c3444', '18708a', '3cb4bc', 'a4ecdc'); GEM = ramp('0a4a3c', '1cb078', '9affb4', 'f6ffe8')
PALETTE = SNOW + RUST + SILVER + NIGHT + HONEY + ROSE + PLUM + LAGOON
OATS = [PLUM[1], HONEY[1], HONEY[3], SNOW[4]]
COATS = [SNOW, RUST, LAGOON, NIGHT, HONEY, ROSE, SILVER, PLUM, OATS]  # from the outside in: nine
#  hd: head place and turn; out: how many coats he has lost; sw: the hems swing (the lower, the later); fl: how much they open; n1, n2: elbow and wrist of the near and the far arm; pa: turn of the far paw; leg: knee, hock and toe of the leg he shows; tail; ear; fly: a coat that leaves (place, turn, which)
BASE = dict(x=0., y=0., lean=0., sq=1., wide=1., hd=(-9., -64., .10), jaw=0., eyes=.62, brow=.5, out=0, sw=0., fl=0., n1=((20., -33.), (6., -38.)), n2=((-17., -34.), (-29., -42.)), pa=.5, leg=((-17., -16.), (-13., -7.), (-23., 0.)), tail=((20., -14.), (38., -11.), (49., -24.), (45., -42.), (52., -58.)), ear=1., fly=None, wink=0., pile=0, hid=0)
HEAP = ((38, 0, 13), (54, 0, 11), (24, 0, 11), (46, -6, 12), (31, -7, 12), (60, -5, 8), (39, -12, 12), (50, -12, 9), (31, -15, 9))          # where each coat ends up: place and how much it takes
def figure(**kw):
    p = dict(BASE); p.update(kw); f = Fig(); at = bend(p['x'], p['y'], p['lean'], p['sq'], p['wide'], tall=80, dip=.06); P = lambda *L: [at(q) for q in L]; ox, oy = at((0, -30)); sw, fl, out = p['sw'], p['fl'], int(p['out'])
    soft = .24 * (noise((X - ox) * .75, (Y - oy) * .34, 4) - .5)
    def dress(m, k, v):                                            # what makes one coat different from the next, when it is on top
        u, w = X - ox + 200, Y - oy + 200
        if k == 4: s = (np.hypot((u + 4 * (np.floor(w / 7) % 2)) % 8 - 4, (w % 7) - 3.5) < 1.9); f.ink(m & s, HONEY, v - .5)
        if k == 6: s = ((w + 1.5 * np.sin(u * .5)) % 6 < 1.7); f.ink(m & s, SILVER, v - .34)
        if k == 2: s = ((u + w * .4) % 7 < 1.5); f.ink(m & s, LAGOON, v - .3)
        if k == 5: s = ((u % 7 < 1) & (w % 7 < 1)) | (((u + 3.5) % 7 < 1) & ((w + 3.5) % 7 < 1)); f.flat(m & s & (v > .2), ROSE[3])
    def fluff(pts, r, lo, n, d, seed=0, R=5., k=-1):               # a rim of fur: a soft mass whose border is all little points
        C = [ring_ for ring_ in pts]; m = ring(C); cx, cy = sum(q[0] for q in C) / len(C), sum(q[1] for q in C) / len(C); an = np.arctan2(Y - cy, X - cx); g = m.copy()
        for _ in range(int(d)): g = grow(g)
        z = np.abs(((an / tau * n + seed * .3) % 1) - .5) * 2; e = m.copy(); q = m.copy()
        for j in range(int(d)): q = grow(q); e |= q & (z > (j + 1) / (d + .6))
        v = relief(e, R) + lo + soft; f.part(e, r, v, line=r[0]); dress(e, k, v); return e
    def heap():
        for k in range(p['pile']): x, y, q = HEAP[k]; x += CX; y += GROUND; fluff([(x - q, min(GROUND - 1, y - 1)), (x - q * .8, y - 5), (x - q * .2, y - 8), (x + q * .5, y - 7), (x + q, y - 3), (x + q * .9, min(GROUND - 1, y + 1)), (x, min(GROUND - 1, y + 2))], COATS[k], .10, 17, 2, k, 4, k); f.solid &= ~(Y > GROUND + 1)
    if not p['hid']: heap()
    bare = out > 8
    # tail: one, and more than enough
    T = P(*p['tail']); m, v, q, _ = tube(T, (3.4, 7.4, 10.5, 9.4, 3.), 60); f.part(m, RUST, v + soft, line=RUST[0])
    for k in range(13):                                            # it bristles towards the tip
        t = .16 + .062 * k; z, z0 = curve(T, t), curve(T, t - .04); a = math.atan2(z[1] - z0[1], z[0] - z0[0]); wd = np.interp(t, np.linspace(0, 1, 5), (3.4, 7.4, 10.5, 9.4, 3.)); d = 1 if k % 2 else -1; n = (-math.sin(a) * d, math.cos(a) * d); o = (z[0] + n[0] * (wd - 2.4), z[1] + n[1] * (wd - 2.4)); u = (math.cos(a + .5 * d), math.sin(a + .5 * d)); f.form([(o[0] - u[0] * 3, o[1] - u[1] * 3), (o[0] + n[0] * 2 + u[0] * 2, o[1] + n[1] * 2 + u[1] * 2), (o[0] + u[0] * 8.6, o[1] + u[1] * 8.6, 1), (o[0] - n[0] * 3 + u[0] * 2, o[1] - n[1] * 3 + u[1] * 2)], SNOW if t > .64 else RUST, 2, .02 + .06 * (d < 0), line=SNOW[1] if t > .64 else RUST[1])
    u = 0; tip = m & (q > .66 + .05 * np.sin((X + Y) * 1.1)); f.ink(tip, SNOW, v + .08 + soft)
    e, e0 = T[-1], curve(T, .90); a = math.atan2(e[1] - e0[1], e[0] - e0[0])
    for d, n, w in ((-.95, 9, 3.4), (.95, 9, 3.4), (-.42, 13, 4), (.42, 13, 4), (0, 17, 4.6)): c, s = math.cos(a + d), math.sin(a + d); b = (e[0] - 3 * math.cos(a), e[1] - 3 * math.sin(a)); f.slab([(b[0] - s * w * .5, b[1] + c * w * .5), (b[0] + c * n * .5 - s * w * .6, b[1] + s * n * .5 + c * w * .6), (b[0] + c * n, b[1] + s * n), (b[0] + c * n * .5 + s * w * .6, b[1] + s * n * .5 - c * w * .6), (b[0] + s * w * .5, b[1] - c * w * .5)], FROST[1:], .78 - .18 * (d > 0), 0, .2, line=FROST[0])
    # far arm: a wrist with nothing better to do
    top = RUST if bare else COATS[out]; e, w = p['n2']; A = P((-6 if bare else -8, -44), e, w); f.limb(A, (2.8, 2.2, 1.9) if bare else (5.4, 5.8, 3.4), top, -.18, lambda q, d: soft, n=30); a = math.atan2(A[2][1] - A[1][1], A[2][0] - A[1][0]); z = A[2]; b = a - p['pa'] - .9
    f.limb([z, (z[0] + 4 * math.cos(a), z[1] + 4 * math.sin(a)), (z[0] + 5 * math.cos(a) + 5 * math.cos(b), z[1] + 5 * math.sin(a) + 5 * math.sin(b)), (z[0] + 5 * math.cos(a) + 9.6 * math.cos(b), z[1] + 5 * math.sin(a) + 9.6 * math.sin(b))], (2.4, 2.5, 2.6, 1.1), NIGHT, .08, n=24)
    if not bare: fluff([(z[0] + 3.6 * math.cos(t), z[1] + 3.6 * math.sin(t)) for t in (0, 1.05, 2.1, 3.14, 4.2, 5.2)], top, .0, 9, 2, 1, 3)
    # far foot, a point under everything
    x, y = at((-3 + sw * .2, 0)); y = GROUND if p['y'] < 1 else y; f.form([(x - 7, y + .3, 1), (x - 2, y - 4), (x + 3, y - 5), (x + 4, y + .3)], NIGHT, 2, .02)
    def coat(k, short=False):
        j = k; yh = -32 + 3.55 * j; s = sw * (.25 + j * .095); xl, xr = -13 - 1.15 * j - fl * (3 + j * .9), 15 + 1.5 * j + .13 * j * j + fl * (3 + j * .9); lift = fl * (2 + .5 * j); hem = [(xl + s, yh - lift), ((xl * .55 + 2 * .45) + s, yh + 2.4), ((xr * .5 + 2 * .5) + s, yh + 2.8), (xr + s, yh - 1 - lift * .7)]; n = 7 + (j > 3) + (j > 6); H_ = [curve(hem, i / (2 * n)) for i in range(2 * n + 1)]; Q = [(q[0], q[1] + (2.1 if i % 2 else -1.1)) for i, q in enumerate(H_)]
        pts = P((-8, -50), (4, -53), (13, -48), *[((xr + s * .7) * t + 13 * (1 - t), (yh - lift) * t - 48 * (1 - t)) for t in (.35, .7)]) + P(*Q[::-1]) + P(*[((xl + s * .7) * t - 8 * (1 - t), (yh - lift) * t - 48 * (1 - t)) for t in (.7, .35)]); m = ring(pts)
        if k == out: f.part(m, COATS[k], relief(m, 9) + .06 + soft, line=COATS[k][0])
        else: f.part(m, COATS[k], .60 + .9 * soft + .15 * np.sin((X - ox) * .55 + k) - .012 * (X - ox - 2) + .30 * (np.clip((X - ox + 8) / 6, -1, 0)), line=COATS[k][0])
        if k == out: dress(m, k, relief(m, 9) + .06 + soft)
        return m
    for k in range(8, out, -1): coat(k)
    if bare:                                                       # and under the nine, this
        z = P((4, -24), (9, -14), (5, -6), (2, 0)); f.limb(z[:3] + [(z[3][0] + 4, z[3][1] - 3)], (4, 2.4, 1.8, 1.9), RUST, -.16, n=30); f.form([(z[3][0] - 3, z[3][1] + .4, 1), (z[3][0] + 2, z[3][1] - 3), (z[3][0] + 7, z[3][1] - 3), (z[3][0] + 6, z[3][1] + .4)], NIGHT, 2, 0)
        B = P((1, -50), (-2, -41), (0, -32), (3, -25)); f.limb(B, (4.6, 6., 4.2, 5.4), RUST, .04, lambda q, d: soft, n=40)
        for k in range(4): f.stroke(P((-6 + .5 * k, -43 + 3 * k), (-2, -41.6 + 3 * k), (2, -43 + 3 * k)), RUST[1], .55)
    # the leg, that he puts where it can be seen
    n, c, t = p['leg']; z = P((-4, -27), n, c, t); f.limb([z[0], z[1], z[2], (z[3][0] + 5, z[3][1] - 3)], (6.4, 3.7, 2.2, 2.1), RUST, .06, lambda q, d: soft, n=40); g = tube([z[1], z[2], (z[3][0] + 5, z[3][1] - 3)], (3.9, 2.4, 2.3), 36); f.ink(g[0] & (g[2] > .12), NIGHT, g[1] + .10); x, y = z[3]; f.form([(x - 3, y + .4, 1), (x + 1, y - 2.4), (x + 6, y - 5), (x + 8.6, y - 2.6), (x + 6, y + .4)], NIGHT, 2, .12); f.stroke([(x + .6, y - .6), (x + 3, y - 1.6)], NIGHT[3], .5)
    if not bare:
        coat(out); q = P((-3, -46), (-5, -38), (-6 + sw * .3, -32 + 3.55 * out)); f.stroke(q, top[1], .8)
        for t in (.5, .85): z = curve(q, t); f.orb(z[0] - 1.5, z[1], 1.6, 1.6, GEM[:3], .2, line=top[0])
    else:                                                          # with hearts
        q = P((-7, -31), (2, -32.4), (10, -30), (12, -21), (5, -19), (2, -23), (-3, -18.6), (-9, -21)); g = f.form(q, SNOW, 4, .06, line=SNOW[0], add=soft * .5); f.stroke(P((-6.6, -29.4), (2, -30.6), (9.6, -28.4)), ROSE[1], .8)
        for u, w in ((-4.6, -26), (1.6, -27.4), (7.6, -26.4), (-5, -21.6), (8.6, -21.6)): z = P((u, w))[0]; a, b = np.floor(X) - round(z[0]), np.floor(Y) - round(z[1]); f.flat((((b == 0) & (np.abs(a) == 1)) | ((b == 1) & (np.abs(a) <= 1)) | ((b == 2) & (a == 0))) & g, ROSE[1])
    # near arm: it keeps the collar closed
    e, w = p['n1']; A = P((9, -46), e, w); m, _, d_ = f.limb(A, (2.8, 2.3, 1.9) if bare else (5.8, 6.4, 3.8), top, .10, lambda q, d: soft, n=36); a = math.atan2(A[2][1] - A[1][1], A[2][0] - A[1][0]); z = A[2]
    paw = [(z[0] + 2 * math.cos(a), z[1] + 2 * math.sin(a)), (z[0] + 6 * math.cos(a), z[1] + 6 * math.sin(a)), (z[0] + 10.6 * math.cos(a + .25), z[1] + 10.6 * math.sin(a + .25))]
    # collar, head
    hx_, hy_, r = p['hd']; hq = at((hx_, hy_)); c_, s_ = math.cos(r), math.sin(r); K = lambda *L: [(hq[0] + u * c_ - v * s_, hq[1] + u * s_ + v * c_) + tuple(z) for u, v, *z in L]; N = P((2, -47))[0]; M_ = ((N[0] + hq[0]) / 2 + 1, (N[1] + hq[1]) / 2 + 1)
    f.limb([N, M_, K((3, 3))[0]], (7, 5.6, 5.4), RUST, -.08, lambda q, d: soft, n=20); ea = p['ear']
    if not bare: fluff(P((-13, -46), (-10, -52), (0, -55), (11, -54), (18, -48), (14, -42), (3, -39.6), (-7, -40)), top, .06, 19, 3, 2, 6, out)
    f.form(K((-9, -6), (-9 + 2 * (1 - ea), -16 * ea - 3), (-6 + 9 * (1 - ea), -25 * ea - 2, 1), (-1.6, -9)), NIGHT, 2, -.04)
    j = p['jaw']; J = about((-3, 4), -j * .6); M = lambda *L: K(*[J(q) for q in L])
    if j > .1: f.form(M((0, 4), (-6, 8.6), (-15, 7.6), (-22, 5.6), (-15, 4), (-6, 3)), SNOW, 2.4, -.04, line=RUST[0]); f.flat(ring(K((-21, 4), (-4, 4)) + M((-6, 6), (-18, 5.6))), ROSE[0]); f.teeth(M((-20, 5.2))[0], M((-8, 5.8))[0], 5, -2.4, SNOW, .95)
    h = f.form(K((10, 1), (8, -7), (1, -10.4), (-6, -9), (-12, -5), (-20, -1.6), (-27, 1.6), (-26.6, 4.4), (-19, 5.6), (-10, 6), (-3, 9.6), (6, 9)), RUST, 7, .08, line=RUST[0], add=soft)
    w_ = f.form(K((-25, 2.6), (-17, 1.6), (-10, 1.8), (-5, 3.4), (2, 1.6), (8, -2), (15, 3, 1), (10, 5), (12, 10, 1), (5, 9), (3, 13, 1), (-3, 9.4), (-11, 6.2), (-19, 5.6)), SNOW, 4, .02, line=RUST[1], add=soft)
    f.form(K((-24.6, .2), (-29, .6), (-30, 3), (-27, 4.8), (-24, 3.4)), NIGHT, 2, .04, line=NIGHT[0]); q = K((-27.6, 1.6))[0]; f.flat(np.hypot(X - q[0], Y - q[1]) < .8, NIGHT[3])
    if j <= .1: f.stroke(K((-24, 4.8), (-15, 4.6), (-8, 5.4), (-3, 3.2)), RUST[0], .8)
    else: f.teeth(K((-24, 4.4))[0], K((-7, 5.4))[0], 6, 2.6, SNOW, .98)
    z = K((-18.6, 4.6)); f.slab(K((-20, 4.4), (-17.6, 4.4), (-19.2, 8.4)), SNOW, .95, line=RUST[0])
    for q in ((-14, 3.4), (-16.6, 2.6), (-12, 2)): z = K(q)[0]; f.flat(np.hypot(X - z[0], Y - z[1]) < .6, RUST[1])
    for e, w, sl, o in ((-12.4, 2.8, .5, p['eyes']), (-3.4, 4.8, -.40, p['eyes'] * (1 - p['wink']))):        # all the paint in the world round two very small eyes
        q = K((e, -2.8))[0]; f.flat((np.hypot((X - q[0]) / (w + 1.2), (Y - q[1]) / (1.6 + 2 * min(1, o))) < 1) & h, NIGHT[0])
        if o <= .1: f.flat((np.hypot((X - q[0]) / (w + 1.2), (Y - q[1]) / 1.8) < 1) & h, RUST[3]); f.stroke(K((e - w, -3.4), (e, -1.8), (e + w, -3.6)), NIGHT[0], .9)
        else: f.eye(q[0], q[1], w, 3.3, GEM, o, sl * (.5 + p['brow']) + r * .6, NIGHT[0], look=(-1, .3), cut=h, k=.86); f.flat((np.abs(X - q[0] + .8) < .7) & (np.abs(Y - q[1] - .2) < 2 * o) & h, NIGHT[0])
    f.stroke(K((-.4, -3.4), (2.6, -5.2), (5.4, -7.4)), NIGHT[0], .8); f.stroke(K((-15.4, -4.4), (-17, -5.4)), NIGHT[0], .6); f.stroke(K((-6.6, -6.4 + p['brow']), (-3, -8.2), (.8, -8.4 - p['brow'])), SNOW[4], .8)
    f.form(K((-1, -8), (.6 + 5 * (1 - ea), -17 * ea - 3), (6.4 + 9 * (1 - ea), -27 * ea - 2, 1), (9.6 + 4 * (1 - ea), -14 * ea - 2), (9, -3)), NIGHT, 3, .10, line=NIGHT[0]); f.form(K((1.6, -8.4), (3 + 4 * (1 - ea), -15 * ea - 3), (6 + 8 * (1 - ea), -21 * ea - 2, 1), (7 + 3 * (1 - ea), -12 * ea - 2), (6.4, -6)), ROSE, 2, .04, line=NIGHT[0])
    f.limb(paw, (2.7, 3., 1.8), NIGHT, .12, n=18)
    for k in (-1, 0, 1): q = (paw[2][0] - math.sin(a) * k * 1.6, paw[2][1] + math.cos(a) * k * 1.6); f.slab([(q[0] - .8, q[1] - .7), (q[0] + .6, q[1] + .8), (q[0] + 3.2 * math.cos(a + .3), q[1] + 3.2 * math.sin(a + .3))], ROSE, .7, line=NIGHT[0])
    if not bare: fluff([(z_[0], z_[1]) for z_ in [(A[2][0] + 4.6 * math.cos(t), A[2][1] + 4.6 * math.sin(t)) for t in (0, 1.05, 2.1, 3.14, 4.2, 5.2)]], top, .02, 9, 1, 4, 3)
    if p['fly']:                                                   # the one he had on until a moment ago
        x, y, a, k = p['fly']; c, s = math.cos(a), math.sin(a); Z = lambda *L: [(CX + x + u * c - v * s, min(GROUND, GROUND + y + u * s + v * c)) + tuple(z) for u, v, *z in L]; r_ = COATS[int(k)]
        f.limb(Z((-8, -9), (-17, -3), (-22, 7)), (4.4, 5, 5), r_, -.04, lambda q, d: soft, n=24); f.limb(Z((8, -9), (18, -4), (25, 4)), (4.4, 5, 5), r_, -.1, lambda q, d: soft, n=24); m = f.form(Z((-8, -13), (0, -10), (8, -13), (12, 0), (17, 17), (13, 15, 1), (10, 19, 1), (6, 16, 1), (2, 20, 1), (-2, 16, 1), (-6, 20, 1), (-10, 15.6, 1), (-14, 18, 1), (-16, 14), (-11, -1)), r_, 7, .06, line=r_[0], add=soft); dress(m, int(k), relief(m, 7) + .06); f.stroke(Z((0, -9), (1, 2), (0, 15)), r_[0], .8); fluff(Z((-10, -13), (0, -9), (10, -13), (8, -8), (0, -5), (-8, -8)), r_, .1, 13, 2, 3, 3)
    if p['hid']: heap()
    f.p = p; f.nose = K((-28, 3))[0]; return f
DRIFT = ramp('6a6490', 'a8a4c8', 'dcdcee', 'ffffff')
def idle(i):
    t, b, l, l2, l3 = sway(i); sn = {14: .4, 15: .8, 16: 1., 17: 1., 18: 1., 19: .8, 20: .4}.get(i, 0.); fk = math.sin((i - 14) * 1.5) * sn          # he smells the audience, and waves it away with two fingers
    return figure(sq=1 + .011 * b, lean=.8 * l, hd=(-9 + .4 * l + 1.2 * sn, -64 - .7 * b - 1.2 * sn, .10 + .03 * l2 + .12 * sn), eyes={6: .4, 7: .08, 8: .4}.get(i, .62 - .22 * sn), brow=.5 + .5 * sn, sw=1.5 * l3, fl=.05 * b, n1=((20 + .3 * l, -33 - .5 * b), (6 + .3 * l, -38 - .6 * b)), n2=((-17 - .4 * l2 - sn, -34 - .5 * b - 1.5 * sn), (-29 - .6 * l2 - 1.5 * sn, -42 - .6 * b - 4 * sn - 1.5 * fk)), pa=.5 + .15 * l2 - .8 * fk - .2 * sn, ear=1 - .28 * (i in (3, 4)) - .10 * sn,
        tail=((20, -14), (38 + .8 * l, -11 + .4 * l), (49 + 2 * l2, -24 - .6 * l), (45 + 3.4 * l2, -42 - .8 * l2), (52 + 5.6 * l3, -58 - 1.4 * l3)))
def ghost(f, k, **kw):                                             # where he was
    g = figure(**kw).solid & ~f.solid & ~f.lit; f.glow(np.where(g & (((X + 2 * Y).astype(int) % 3) == 0), k, 0), FROST)
AT = steps(BASE, None, dict(lean=3, sq=.98, hd=(-8, -63, .0), brow=1., eyes=.7, sw=-1.5, n1=((19, -34), (4, -39)), pa=.9), dict(lean=9, sq=.93, hd=(-6, -61, -.10), ear=.6, eyes=.85, sw=-4., n1=((20, -36), (8, -44)), n2=((-14, -32), (-17, -44)), pa=1.4, leg=((-14, -17), (-7, -9), (-13, 0)), tail=((21, -14), (38, -12), (48, -27), (40, -44), (44, -62)), brow=1.4), dict(lean=15, sq=.85, wide=1.03, hd=(-3, -60, -.16), ear=.3, eyes=1., sw=-7., fl=.15, n2=((-12, -32), (-9, -46)), pa=1.7, leg=((-12, -17), (-3, -10), (-8, 0)), tail=((22, -15), (39, -16), (45, -32), (34, -48), (35, -66))),
    dict(x=-34, y=9, lean=-30, sq=.86, wide=1.05, hd=(-19, -61, .04), ear=.12, jaw=1.1, eyes=1.1, sw=15., fl=.1, n1=((14, -37), (27, -34)), n2=((0, -38), (12, -42)), pa=-.6, leg=((-2, -14), (10, -9), (13, -5)), tail=((21, -18), (37, -22), (52, -20), (66, -26), (80, -24))), dict(x=-58, y=4, lean=-32, sq=.82, hd=(-24, -60, -.12), jaw=.12, eyes=1., sw=17., leg=((0, -13), (13, -9), (18, -3)), tail=((21, -18), (37, -23), (52, -25), (66, -20), (80, -26))), dict(x=-30, y=6, lean=9, sq=1.02, wide=1., hd=(-7, -65, .12), jaw=0., eyes=.6, brow=.8, ear=.8, sw=-9., fl=.25, n1=((22, -38), (17, -50)), n2=((-18, -38), (-29, -48)), pa=.2, leg=((-17, -20), (-16, -9), (-25, -4)), tail=((20, -16), (30, -6), (18, 0), (2, -4), (-12, -3))),
    dict(x=-14, y=3, lean=5, hd=(-8, -65, .20), eyes=.4, sw=5., fl=.12, n1=((21, -34), (8, -41)), n2=((-18, -36), (-31, -45)), pa=1., leg=((-17, -16), (-14, -7), (-23, 0)), tail=((20, -14), (38, -8), (52, -18), (52, -36), (62, -50)), ear=1.), dict(x=-4, y=0, lean=1, sq=.98, hd=(-9, -63, .22), eyes=.3, sw=-3., fl=0., pa=.3, tail=((20, -14), (38, -12), (47, -26), (41, -43), (46, -60)), n1=((20, -33), (5, -39))), dict(new=1, x=-1, hd=(-9, -64, .15), eyes=.5, sw=1.5, wink=1.))
def attack(i):
    f = idle(0) if i == 0 else figure(**AT[i])
    if i == 4: ghost(f, .30, **AT[3]); dust(f, CX + 14, GROUND - 1, 7, 20, .8, 2, DRIFT)
    if i in (4, 5):
        for k in range(4): x0 = CX - (40 if i == 4 else 70); m = tube([(x0 + 30 + 9 * k, GROUND - 58 + 15 * k), (x0 + 66 + 6 * k, GROUND - 60 + 15 * k), (x0 + 116 - 6 * k, GROUND - 52 + 13 * k)], (.3, 1.2, .3))[0]; f.glow(np.where(m & ~f.solid, .7, 0), FROST)
    if i == 5:
        ghost(f, .30, **AT[4]); x, y = f.nose; f.glow(blast(x - 6, y + 2, 17, 1., 3) * (~f.solid), FROST)
        for d in (-1, 1): m = tube([(x - 16, y - 13 * d), (x - 3, y - 2 * d), (x + 9, y - 12 * d)], (.4, 2., .4))[0]; f.glow(np.where(m & ~f.solid, .95, 0), FROST)
        sparks(f, [(x - 6 + 24 * math.cos(k * 1.1 + 1.6), y + 21 * math.sin(k * 1.1 + 1.6), 1.2) for k in range(6)], FROST)
    if i == 6: ghost(f, .36, **AT[5]); dust(f, CX - 74, GROUND - 2, 6, 20, .7, 3, DRIFT)
    if i == 7: ghost(f, .24, **AT[6])
    return f
LEFT = ((-6., -13.), (-24., -9.), (-40., -14.), (-47., -28.), (-58., -38.)); RIGHT = ((20., -13.), (36., -9.), (52., -14.), (59., -28.), (70., -38.))
CT = steps(BASE, None, dict(eyes=.45, hd=(-8, -63, -.04), n1=((21, -36), (9, -45)), n2=((-16, -34), (-19, -44)), pa=1.5, sw=-1.5), dict(lean=3, sq=.96, fl=.35, hd=(-8, -65, .16), eyes=.3, n1=((22, -42), (25, -53)), n2=((-20, -39), (-32, -46)), pa=.2, sw=2.), dict(lean=6, sq=1.03, out=1, fl=.6, fly=(42, -96, .5, 0), hd=(-7, -67, .24), n1=((22, -46), (26, -60)), n2=((-21, -40), (-34, -47)), pa=.1, eyes=.1, sw=4.), dict(new=1, y=5, out=3, fl=1., sq=1.02, sw=-7., hd=(-9, -65, .12), eyes=.08, n1=((22, -40), (34, -44)), n2=((-20, -42), (-33, -47)), pa=0., tail=LEFT, fly=(48, -100, 1.3, 1), leg=((-14, -20), (-16, -11), (-24, -5))), dict(out=5, sw=7., tail=RIGHT, fly=(-54, -100, -.6, 3)), dict(out=7, y=6, sw=-7., tail=LEFT, fly=(40, -98, .9, 5)), dict(out=4, y=4, sw=7., tail=RIGHT, fly=(-50, -102, -1.1, 7)),
    dict(new=1, y=2, out=0, fl=.7, sq=1.03, sw=3., hd=(-8, -67, .28), eyes=.5, n1=((22, -46), (28, -59)), n2=((-21, -40), (-34, -48)), pa=.0, brow=.8), dict(new=1, fl=.25, sq=.98, sw=-3., hd=(-9, -64, .22), eyes=.4, wink=1., n1=((21, -36), (10, -44)), n2=((-18, -36), (-30, -47)), pa=.1), dict(new=1, sq=.99, sw=1.5, hd=(-9, -64, .16), eyes=.5), None)
def cast(i):
    if i in (0, 11): return idle(0)
    f = figure(**CT[i])
    if 3 <= i <= 8:                                                # a turn on tiptoe, and the furs go round with him
        k = (.6, 1., 1., 1., .9, .5)[i - 3]
        for j, (h, R) in enumerate(((8, 52), (32, 44), (56, 36), (80, 27))):
            a = i * 1.9 + j * 1.3; d = np.hypot(X - CX - 3, (Y - GROUND + h) / .27); an = (np.arctan2((Y - GROUND + h) / .27, X - CX - 3) - a) % tau; q = np.clip(an / 4.2, 0, 1); w = 8 * np.sin(q ** 1.4 * math.pi) + .3
            f.glow(np.where((an < 4.2) & (d < R) & (d > R - w) & ~f.solid & (Y < GROUND), k * (.22 + .7 * q ** 1.4) * (.75 + .5 * noise(d * .5, q * 9 + i, 17)), 0), FROST)
        sparks(f, [(CX + 3 + (26 + 7 * (j % 4)) * math.cos(j * 1.9 + i), GROUND - 10 - (j * 23 + i * 13) % 90, 1.25 if (i + j) % 3 == 0 else .85) for j in range(12)], FROST)
    return f
NO = dict(eyes=1.15, brow=-.6, jaw=.9, ear=.5)
HT = steps(BASE, dict(NO, x=8, lean=14, sq=.98, out=1, fly=(30, -88, .7, 0), hd=(-5, -65, .42), n1=((24, -46), (34, -56)), n2=((-20, -46), (-32, -54)), pa=-.4, sw=-6., fl=.3, leg=((-19, -20), (-22, -10), (-32, -6)), tail=((22, -16), (40, -18), (52, -8), (66, -10), (78, -22))), dict(x=14, lean=19, sq=.95, fly=(44, -96, 1.2, 0), hd=(-3, -65, .56), sw=-8.), dict(x=11, lean=5, sq=.94, fly=(56, -68, 1.9, 0), hd=(-9, -62, -.06), jaw=.35, brow=-.3, eyes=1., n1=((19, -33), (3, -41)), n2=((-14, -34), (-7, -45)), pa=1.6, sw=5., fl=.05, leg=((-14, -16), (-8, -8), (-15, 0)), tail=((20, -14), (38, -8), (52, -14), (54, -30), (64, -42))), dict(x=7, lean=1, sq=.96, fly=(60, -34, 2.5, 0), hd=(-10, -62, -.10), jaw=.5, brow=1.5, eyes=.9, sw=-3., ear=.4), dict(new=1, x=4, out=1, fly=(60, -12, 3.0, 0), hd=(-9, -63, .0), brow=1.4, eyes=.75, sw=2.5, ear=.7), dict(new=1, x=1, fl=.35, sq=1.01, hd=(-9, -64, .16), eyes=.35, sw=-2., n1=((21, -36), (9, -43))), None)
def hurt(i):
    if i == 6: return idle(0)
    f = figure(**HT[i])
    if i == 5: sparks(f, [(CX + 2 + 27 * math.cos(k * .9), GROUND - 36 + 24 * math.sin(k * .9), 1.1 if k % 2 else .8) for k in range(8)], FROST)
    return f
COLD = dict(new=1, out=9, pile=9, eyes=1.15, brow=-1., n1=((10., -36.), (1., -31.)), n2=((-11., -36.), (-3., -30.)), pa=2.2, leg=((-9., -14.), (-3., -7.), (-10., 0.)), tail=((8., -26.), (20., -20.), (26., -30.), (20., -42.), (24., -54.)), ear=.35)
DT = steps(BASE, dict(HT[0]), dict(HT[1]), dict(HT[2], out=2, fly=(40, -84, .9, 1), pile=1), dict(new=1, x=7, lean=8, out=4, fly=(44, -72, 1.2, 3), pile=3, hd=(-7, -65, .22), jaw=.6, eyes=1.1, brow=-.8, ear=.7, n1=((23, -42), (32, -50)), n2=((-20, -42), (-31, -48)), sw=6., fl=.3), dict(new=1, x=5, lean=-4, out=6, fly=(38, -66, 1.6, 5), pile=5, hd=(-10, -62, -.06), jaw=.5, eyes=1.15, brow=-.9, ear=.6, n1=((22, -38), (26, -52)), n2=((-18, -40), (-27, -50)), sw=-6., fl=.3), dict(new=1, x=3, lean=4, out=8, fly=(36, -58, 1.9, 7), pile=7, hd=(-8, -64, .16), jaw=.8, eyes=1.2, brow=-1., ear=.5, n1=((21, -40), (30, -46)), n2=((-18, -40), (-29, -46)), sw=5., fl=.2), dict(COLD, x=1, hd=(-9, -62, .0), jaw=.1), dict(COLD, x=.0, sq=.95, hd=(-10, -59, -.14), eyes=.9, look=0), dict(COLD, x=10, y=9, lean=12, sq=1.0, hd=(-5, -64, .2), jaw=.7, eyes=1.1, n1=((12, -44), (22, -52)), n2=((4, -44), (14, -54)), pa=-.4), dict(COLD, hid=1, x=42, y=-36, hd=(-9, -64, .06), eyes=.7, jaw=0., brow=-.8, ear=.6), dict(COLD, hid=1, x=42, y=-39, hd=(-9, -64, .0), eyes=.3, brow=-.5, ear=.3), dict(COLD, hid=1, x=42, y=-41, hd=(-9, -64, -.04), eyes=.05, ear=.1), dict(COLD, hid=1, x=42, y=-42, hd=(-9, -64, -.06), eyes=.05, ear=.0))
def death(i):
    q = {k: v for k, v in DT[min(i, len(DT) - 1)].items() if k != 'look'}
    if i in (6, 7): q['x'] += .8 * (1 if i % 2 else -1)
    f = figure(**q)
    if i == 7: x, y = f.nose; f.smoke([(x - 4 - 6 * j, y + 1 + 2 * (j % 2), 2.6 + 1.2 * j, 1.1) for j in range(3)], DRIFT, seed=3)
    if i == 9: dust(f, CX + 42, GROUND - 16, 9, 34, .8, 4, DRIFT)
    f.gone = {11: .10, 12: .27, 13: .47, 14: .68, 15: .90, 16: 9}.get(i, 0); return f
CLIPS = dict(idle=(idle, 24), attack=(attack, 10), cast=(cast, 12), hurt=(hurt, 7), death=(death, 17)); STRIKES = dict(attack=[5]); VOICE, LIGHT, BITS = 'cat', FROST, SNOW
