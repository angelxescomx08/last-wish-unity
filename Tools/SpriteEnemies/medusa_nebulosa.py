"""Nebulosa: eleven light years of her lie on one elbow. Do not wake the children."""
import kit; CANVAS = (300, 162, 178, 140); kit.canvas(*CANVAS)
from kit import *
ROSE = ramp('260c46', '641c84', 'b0329c', 'ee5a9c', 'ff96b8', 'ffd6e4'); BLUE = ramp('120a34', '2a1c6c', '4a38ac', '7a68e0', 'b0a8ff', 'e4e6ff'); TEAL = ramp('0a2450', '12547c', '1f9aa0', '6cdcc4', 'c8fbe4', 'f4fff4'); DEEP = ramp('070616', '120c2c', '241a50'); BABE = ramp('8a2c1c', 'e8762a', 'ffc044', 'ffec9c', 'ffffff'); LIP = ramp('4a0c3c', 'c0286c', 'ff7a98')
PALETTE = ROSE + BLUE + TEAL + DEEP + LIP
#  chest, hip: the two heaps of her; hd: head and turn; el, ch: elbow on the floor and the hand under the chin; sh, e, h: the free arm; tail: where she stops being anyone. gas: how swollen, t: how it boils, far: how it drifts apart. kids: the three she has had, x, y, size
GRAIN = [.20 * (noise(X * .16 + 3, Y * .16 + 9, 41) - .5) + .10 * (noise(X * .42, Y * .42, 42) - .5), .34 * (noise(X * .11 + 7, Y * .15 + 2, 43) - .5), 1.1 * (noise(X * .10 + 20, Y * .10, 44) - .5) + (BAYER - .5) * .5, .55 + .9 * noise(X * .09 + 4, Y * .12 + 1, 45)]          # the grain of the sky stays where it is
BASE = dict(chest=(-14., -28.), hip=(27., -33.), hd=(-29., -57., -.10), el=(-47., -5.), ch=(-45., -41.), e=(6., -14.), h=(-17., -8.), hand=0., tail=((44., -15.), (60., -13.), (66., -28.), (54., -34.)), gas=1., t=0., far=0., eyes=.45, look=(-.6, .1), brow=.3, mouth=0., kids=((15., -52., 1.), (28., -56., 1.15), (41., -49.5, .9)), nap=1., bun=(4., -23.), stars=1., prop=1.)
def figure(**kw):
    p = dict(BASE); p.update(kw); f = Fig(); t = p['t']; g = p['gas']; far = p['far']; O = lambda x, y: (CX + x, GROUND + y); sky = np.zeros((H, W), bool)
    def gas(L, lo=0., cut=None, deep=0., grain=1.):                                   # x, y, radius, how near, colour (0 rose, 1 blue, 2 teal): heaps of cloud that melt into each other
        best = np.full((H, W), -9e9); v = np.zeros((H, W)); hue = np.zeros((H, W)); nn = GRAIN[0]
        for k, (x, y, r, z, c) in enumerate(L):
            r = r * g * (1 + .045 * math.sin(tau * t + k * 2.1)); a = k * 2.4; x, y = x + far * 26 * math.cos(a) * (1 + .4 * (k % 3)), y - far * 14 * (1 + (k % 4) * .5); r *= max(0, 1 - far * (.55 + .2 * (k % 3)))
            if r < 1.2: continue
            x, y = O(x, y); b = kit.box(x - r * 1.2, y - r * 1.2, x + r * 1.2, y + r * 1.2); nx, ny = (X[b] - x) / r, (Y[b] - y) / r; e = nx * nx + ny * ny; d = e / (1 + nn[b]) ** 2; zz = z * 4 + np.sqrt(np.clip(1 - d, 0, 1)) * r; w = (d < 1) & (zz > best[b]); l = .30 + .60 * (nx * LX + ny * LY + np.sqrt(np.clip(1 - e, 0, 1)) * LZ); best[b][w] = zz[w]; v[b][w] = l[w]; hue[b][w] = c
        m = (best > -9e8) & (Y < GROUND + .5)
        if cut is not None: m &= cut
        v = np.clip(v * .74 + .26 * relief(m, 12) + lo + GRAIN[1], .02, .98); hue = hue + GRAIN[2] * grain; f.part(m, ROSE, v, .7)
        if deep:                                                    # the light is on her edges: inside there is only night
            ys, xs = np.where(m); b = slice(ys.min(), ys.max() + 2), slice(max(0, xs.min() - 1), xs.max() + 2); e, dd = m[b].copy(), np.zeros((H, W)); e[-1] = False
            for _ in range(11): q = e.copy(); q[1:] &= e[:-1]; q[:-1] &= e[1:]; q[:, 1:] &= e[:, :-1]; q[:, :-1] &= e[:, 1:]; e = q; dd[b] += e
            dd = np.clip(dd / 11 - .12, 0, 1) * GRAIN[3]; v = np.clip(v - deep * dd, .02, .98); f.ink(m, ROSE, v, .7); hue = hue + .9 * dd * deep
        for R, a, b in ((BLUE, .5, 1.5), (TEAL, 1.5, 9)): q = m & (hue >= a) & (hue < b); f.ink(q, R, v, .7)
        sky[m] = True; return m, v
    # what trails off behind her
    nar = lambda q: (q[0] * (.87 if q[0] > 0 else 1), q[1]); T = [nar(p['hip'])] + [nar(q) for q in p['tail']]; C = curve(T, np.linspace(.12, 1, 13)); gas([(x, y, 15.5 * (1 - k / 12.6) ** .72 + .6, -k * .1, 1.5 + k * .07) for k, (x, y) in enumerate(C)], .02, deep=.35)
    hx_, hy_, r = p['hd']; hc, hs = math.cos(r), math.sin(r); K = lambda *L: [O(hx_ + (q[0] * hc - q[1] * hs), hy_ + (q[0] * hs + q[1] * hc)) + tuple(q[2:]) for q in L]; Kb = lambda x, y, *z: (hx_ + x * hc - y * hs, hy_ + x * hs + y * hc) + z
    cx, cy = p['chest']; px, py = nar(p['hip']); mx, my = (cx + px) / 2, (cy + py) / 2 + 9; ex, ey = p['el']; ax, ay = p['ch']
    # hair: a small galaxy, tied up
    bx, by = p['bun']; gas([Kb(bx - 9, by + 9, 9, 0, .2), Kb(bx + 13, by + 13, 9, 0, .9), Kb(bx + 17, by + 25, 8, -1, 1.3), Kb(bx + 20, by + 36, 6, -1, 1.7), Kb(bx, by, 11.5, 1, .1)], .02)
    q = K((bx, by))[0]; a = np.arctan2(Y - q[1], X - q[0]); d = np.hypot(X - q[0], (Y - q[1])) / g; sp = (np.sin(a * 2 + d * .82 - tau * t) > .30) & (d < 9.6) & (d > 1.2) & f.solid; f.glow(np.where(sp, .95 - d * .065, 0), BABE) if far < .3 else None
    # the great heap: belly on the floor, hip up in the air
    gas([(px + 14, py + 18, 17, -1, 1.7), (px + 3, -8, 11, 0, 1.6), (px - 14, -7, 11, 1, 1.4), (mx - 4, -8, 11, 1, 1.2), (cx - 8, -7, 10, 1, 1.2), (cx - 19, -5, 8, 0, 1.5), (px + 20, -7, 10, 0, 1.9), (px + 1, py + 6, 21, 0, .75), (px - 9, py + 2, 14, 1, .3), (px + 9, py - 3, 13, 1, .2), (mx, my, 17, 1, .5), (cx + 5, cy + 7, 15, 1, .6), (cx, cy, 14, 2, .3), (cx - 7, cy + 9, 11, 1, .8)], .10, deep=.62)
    # the arm she leans on
    if p['prop'] > .5: s0 = (cx - 6, cy - 2); gas([(s0[0] + (ex - s0[0]) * k, s0[1] + (ey - s0[1]) * k, 9 - 1.6 * k, 0, .6 + .4 * k) for k in (.1, .4, .7, 1.)], -.04); A = curve([(ex, ey - 2), (ex - 3 + (ax - ex) * .3, ey + (ay - ey) * .45), (ax, ay + 4)], np.linspace(0, 1, 6)); gas([(x, y, 8. - .6 * k, k, 1.5 - .28 * k) for k, (x, y) in enumerate(A)], .02)
    def fist(x, y):
        f.form([O(x - 6, y - 5), O(x, y - 8), O(x + 7, y - 5), O(x + 6, y + 3), O(x, y + 5), O(x - 5, y + 3)], ROSE, 4, .10); [f.stroke([O(x - 4 + k * 3, y - 6), O(x - 4 + k * 3, y - 2)], ROSE[1], .6) for k in range(3)]
    if p['prop'] > .5 and far < .4: fist(ax, ay)
    # face: a big round moon of gas that has seen it all
    m, v = gas([Kb(0, 0, 17, 2, .95), Kb(-9, 6, 9.6, 3, .85), Kb(9, 6.4, 10, 3, 1.), Kb(0, 10, 9.4, 3, .9), Kb(-3, -9, 11, 2, .9)], .05, grain=.45)
    if far < .6:
        o = p['eyes']; lx, ly = p['look']
        for e, w, sl in ((-9.6, 5.4, .14), (4.6, 6.2, -.14)):
            q = K((e, -2.4))[0]; pit = (np.hypot((X - q[0]) / (w + .6), (Y - q[1]) / 5.8) < 1) & m; f.flat(pit, DEEP[0]); f.flat(pit & (np.hypot((X - q[0]) / w, (Y - q[1] - 2) / 4) < 1), DEEP[1])
            for u, z in ((-2.4, 2.4), (2.8, 1.), (1., 3.4)): f.flat(pit & (np.abs(X - q[0] - u) < .55) & (np.abs(Y - q[1] - z) < .55), BLUE[4])          # there is sky behind her eyes
            c_ = (q[0] + lx * 2, q[1] + 1.2 + ly * 2); s4 = np.abs(X - c_[0]) * np.abs(Y - c_[1]); f.glow(np.where(pit & (np.abs(X - c_[0]) < 3.6) & (np.abs(Y - c_[1]) < 3.8) & (s4 < 1.9), 1.05 - .09 * np.hypot(X - c_[0], Y - c_[1]) ** 1.5, 0), BABE)
            lid = pit & (Y < q[1] - 5.8 + 11.6 * (1 - o) + sl * (X - q[0]) * (1 + p['brow'])); f.ink(lid, ROSE, v - .16, .6); e2 = lid & ~np.roll(lid, -1, 0) & pit; f.flat(e2, DEEP[0]); f.lit &= ~lid
            z = 1 if e > 0 else -1; b = p['brow'] * 1.8; f.stroke(K((e - w - .6 * (z < 0), -8.6 + (b if z > 0 else -b * .4)), (e, -10.4), (e + w + .6 * (z > 0), -8.6 + (b if z < 0 else -b * .4))), BLUE[0], 1.1, m)
            f.stroke(K((e + z * w, -1 + 3 * (1 - o)), (e + z * (w + 2.8), -2.6 + 3 * (1 - o))), DEEP[0], .7)          # lashes
        j = p['mouth']; q = K((-3.6, 9.6))[0]
        if j > .1: h = np.hypot((X - q[0]) / (4 + 3.4 * j), (Y - q[1] - 1.5 * j) / (1.6 + 5.4 * j)); f.flat((h < 1) & m, LIP[1]); f.flat((h < .72) & m, DEEP[0]); [f.flat((h < .6) & (np.abs(X - q[0] - u) < .6) & (np.abs(Y - q[1] - w) < .6), BLUE[5]) for u, w in ((-1.6, 1), (2, 3), (.4, 4.6 * j))]
        else: f.form(K((-9, 9), (-5.6, 7), (-3.8, 8), (-2, 7), (1.6, 9.4), (-1.4, 12.4), (-5.4, 12.6)), LIP, 2, .22, line=ROSE[1]); f.stroke(K((-9, 9.4), (-4, 9.6), (1.6, 9.8)), LIP[0], .6)
        f.stroke(K((2.4, 7.4), (4, 9.2), (3.4, 11)), BLUE[1], .7, m); q = K((-13, 5))[0]; [f.flat((np.hypot(X - w[0], (Y - w[1]) * 1.6) < 3.) & m & CHECK, ROSE[3]) for w in (q, K((9.6, 5.4))[0])]
        q = K((3.6, 13))[0]; f.flat((np.abs(X - q[0]) < .7) & (np.abs(Y - q[1]) < .7), DEEP[0])          # a beauty spot
    # the free arm lies where it fell; its fingers drum on the floor
    e, h = p['e'], p['h']; A = curve([(cx + 8, cy - 4), (e[0] + 1, (e[1] + cy) / 2 + 2), e, ((e[0] + h[0]) / 2, (e[1] + h[1]) / 2 - 1.5), h], np.linspace(0, 1, 10)); gas([(x, y, 9. - .45 * k, 2 + k * .4, 1.2 - .1 * k) for k, (x, y) in enumerate(A)], .05); a = math.atan2(h[1] - e[1], h[0] - e[0]) + .2; dr = p['hand']
    for k in range(4 if far < .4 else 0): z = (k - 1.5) * (.24 + .16 * max(0, dr)); u = a + z + (.3 * math.sin(tau * 3 * t + k * .9) if dr < .02 else 0); f.limb([O(h[0] + 2 * math.cos(u), h[1] + 2 * math.sin(u)), O(h[0] + 7 * math.cos(u), h[1] + 7 * math.sin(u) - 1.4), O(h[0] + 12 * math.cos(u + .15), min(-1, h[1] + 12 * math.sin(u + .15)))], (2.8, 2.5, 1.6), ROSE, .10, n=14)
    if far < .8: f.orb(*O(*h), 5. * (1 - far), 4.8 * (1 - far), ROSE, .08)
    # what shines inside her, very far away
    rng = np.random.default_rng(12); dark = f.rgb.astype(int).sum(-1) < 235; face = np.hypot(X - CX - hx_, Y - GROUND - hy_) < 18
    for k in range(int(90 * p['stars'])):
        x, y = CX + int(rng.integers(-62, 72)), GROUND - int(rng.integers(3, 66)); tw = (k * 5 + int(round(t * 24))) % 24; big = k % 6 == 0 and 4 < tw < 16
        if tw < 20: q = (np.abs(X - .5 - x) + np.abs(Y - .5 - y)) < (1.2 if big else .6); q &= sky & f.solid & ~f.lit & dark & ~face; f.flat(q, (BLUE, TEAL, ROSE, BLUE)[k % 4][5 if big or k % 3 else 3])
    # the children
    for k, (x, y, z) in enumerate(p['kids']):
        if z < .15: continue
        x, y = O(x, y); R = 5.6 * z; d = np.hypot(X - x, Y - y); an = np.arctan2(Y - y, X - x); star = R * (1.02 + .24 * np.cos(an * 5 + 1.57 + .25 * math.sin(tau * 2 * t + k * 2))); f.glow(np.where((d < star + 2.4) & ~f.solid & CHECK, .3, 0), BABE); q = d < star; e = grow(q) & ~q & f.solid; f.flat(e, BABE[0]); f.glow(np.where(q, 1.0 - .085 * np.hypot(X - x + 1.6, Y - y + 1.8) / z - .10 * (d > star - 1.2), 0), BABE)
        if z > .55:
            nap = p['nap'] > .5; cx_, cy_ = math.floor(x) + .5, math.floor(y) + .5
            def dot(q, c): f.light[q & f.lit] = c
            for u in (-2, 2): dot((np.abs(X - cx_ - u) < (1.1 if nap else .6)) & (np.abs(Y - cy_ - (.5 if nap else 0)) < (.55 if nap else 1.1)), BABE[0])
            dot((np.abs(X - cx_) < .6) & (np.abs(Y - cy_ - 3) < .6), BABE[0]); [dot((np.abs(X - cx_ - u) < .6) & (np.abs(Y - cy_ - 2) < .6), BABE[1]) for u in (-3, 3) if not nap]
    f.p = p; return f
KIDS = BASE['kids']
def idle(i):
    t, b, l, l2, l3 = sway(i); sigh = max(0., math.sin(tau * (t - .55))) ** 2          # a long sigh, and the children go up and down with it
    return figure(t=t, chest=(-14 + .4 * l2, -28 - 1.2 * b), hip=(27 + .3 * l3, -33 - 1.6 * b), hd=(-29 + .5 * l2, -57 + .5 * b + 1.2 * sigh, -.10 - .06 * sigh), ch=(-45 + .5 * l2, -41 + .4 * b + 1.1 * sigh), gas=1 + .016 * b, tail=((44, -15 - .6 * l), (60, -13 - 1.4 * l2), (66 + l3, -28 - 2 * l3), (54 + 2 * l3, -34 - 3 * l3)), bun=(4 + .8 * l3, -23), hand=0 if i % 12 in (2, 3, 4, 5, 6) else .1,
        kids=tuple((x, y - 1.8 * b - (3.5 if i in (9, 10) and k == 1 else 0) - (1.5 if i in (8, 11) and k == 1 else 0), z) for k, (x, y, z) in enumerate(KIDS)), eyes={15: .25, 16: .02, 17: .02, 18: .25}.get(i, .45 + .06 * b), look=(.9, -.5) if i in (9, 10, 11, 12) else (-.6, .1), mouth=0.)
UP = dict(el=(-37., -5.), ch=(-54., -7.))
AT = steps(BASE, None, dict(t=.05, hd=(-27, -58, -.02), look=(1., -.4), eyes=.7, brow=.6, e=(8, -22), h=(2, -34), hand=.3, nap=0.), dict(UP, t=.12, chest=(-9, -35), hip=(28, -31), hd=(-20, -69, .06), e=(14, -46), h=(24, -61), hand=.5, kids=((20, -76, 1.05), (31, -82, 1.2), (39, -72, .95)), look=(1., -.6), eyes=.8), dict(t=.2, chest=(-5, -39), hip=(31, -29), hd=(-13, -73, .16), e=(20, -60), h=(37, -76), hand=.7, kids=((33, -92, 1.15), (45, -99, 1.3), (54, -87, 1.05)), look=(-.9, .3), eyes=.95, brow=1.2, mouth=.25, tail=((48, -12), (62, -10), (72, -20), (66, -32)), bun=(7, -22)),
    dict(t=.28, chest=(-32, -35), hip=(14, -33), hd=(-45, -65, -.18), el=(-48, -5), ch=(-64, -7), e=(-46, -36), h=(-72, -45), hand=.9, kids=((-92, -72, 1.1), (-86, -52, 1.25), (-104, -58, 1.)), mouth=.8, eyes=1., gas=1.02, tail=((36, -18), (56, -20), (74, -26), (84, -38)), bun=(9, -21)), dict(t=.36, chest=(-37, -31), hip=(9, -34), hd=(-50, -59, -.24), e=(-50, -30), h=(-74, -30), kids=((-112, -52, 1.2), (-98, -22, 1.3), (-124, -26, 1.1)), mouth=1., tail=((32, -20), (54, -24), (74, -34), (82, -50))), dict(t=.44, hd=(-49, -60, -.2), h=(-73, -27), hand=.4, mouth=.35, kids=((0, 0, 0.), (0, 0, 0.), (0, 0, 0.)), eyes=.7),
    dict(t=.54, chest=(-25, -31), hip=(19, -34), hd=(-37, -61, -.1), e=(-14, -20), h=(-34, -10), hand=.2, mouth=0., eyes=.4, brow=.3, tail=((42, -14), (60, -14), (70, -24), (64, -38))), dict(BASE, t=.68, chest=(-16, -27), hip=(25, -32), hd=(-31, -57, -.12), h=(-20, -8), hand=.1, eyes=.3, kids=((15, -50, .3), (28, -53, .4), (41, -47, 0.)), nap=1.), dict(t=.84, chest=(-14, -28), hip=(27, -33), hd=(-29, -57, -.1), h=(-17, -8), eyes=.42, kids=((15, -53, .8), (28, -57, .95), (41, -49, .55))))
def attack(i):
    f = idle(0) if i == 0 else figure(**AT[i]); fr = ~f.solid
    if i in (4, 5):
        for k, (x, y, z) in enumerate(AT[i]['kids']):               # each one with its little tail of fire
            x0, y0 = CX + x, GROUND + y; q = ((X - x0) * .90 - (Y - y0) * .42); w = np.abs((X - x0) * .42 + (Y - y0) * .90); L = (30, 26)[i - 4]; f.glow(np.where((q > 3) & (q < L) & (w < 4.6 * z * (1 - q / L)) & ~f.lit, .92 - .75 * q / L, 0) * fr, BABE)
    if i == 5:
        for k, (x, y, z) in enumerate(AT[5]['kids']): f.glow(blast(CX + x - 2, GROUND + y + 1, 15 * z, 1., 3 + k) * fr * (np.hypot(X - CX - x, Y - GROUND - y) > 6 * z), BABE)
        dust(f, CX - 106, GROUND - 1, 7, 24, .9, 3); sparks(f, [(CX - 110 + 30 * math.cos(k * 1.2 + 2), GROUND - 34 + 28 * math.sin(k * 1.2 + 2), 1.2) for k in range(6)], BABE)
    if i == 6: [f.glow(blast(CX + x - 2, GROUND + y, 14, .40, 6 + k) * fr, BABE) for k, (x, y, z) in enumerate(AT[5]['kids'])]; dust(f, CX - 106, GROUND - 2, 7, 28, .6, 3)
    return f
CT = steps(BASE, None, dict(t=.06, gas=.97, eyes=.25, hd=(-28, -56, -.05), brow=.1), dict(t=.12, gas=.92, eyes=.02, hd=(-26, -53, .02), chest=(-12, -26), hip=(26, -30), mouth=.12, kids=((15, -48, .95), (27, -51, 1.05), (39, -45, .85))), dict(t=.2, gas=.88, hd=(-24, -51, .06), mouth=.25), dict(UP, t=.28, gas=1.12, chest=(-13, -34), hip=(30, -38), hd=(-26, -71, -.04), eyes=.9, brow=-.5, mouth=0., bun=(5, -26), e=(4, -20), h=(-22, -12), hand=.6, tail=((52, -18), (72, -18), (82, -38), (66, -50)), kids=((14, -68, 1.1), (32, -73, 1.3), (48, -64, 1.)), nap=0., look=(-.8, -.1)), dict(t=.36, gas=1.22, hd=(-26, -74, 0.), hip=(31, -40), kids=((12, -76, 1.15), (33, -82, 1.35), (52, -71, 1.05))), dict(t=.45, gas=1.25, eyes=.6, hd=(-26, -75, .02), kids=((11, -79, 1.15), (33, -85, 1.35), (54, -73, 1.05))), dict(t=.54, gas=1.23, eyes=.5, hd=(-26, -74, 0.), kids=((12, -77, 1.15), (33, -83, 1.3), (53, -71, 1.05))),
    dict(t=.64, gas=1.14, hd=(-26, -69, -.03), chest=(-13, -32), hip=(29, -37), kids=((13, -68, 1.1), (31, -73, 1.25), (48, -63, 1.))), dict(t=.76, gas=1.06, hd=(-28, -62, -.07), chest=(-14, -30), hip=(28, -35), el=BASE['el'], ch=(-45, -44), h=(-18, -9), e=BASE['e'], hand=.2, bun=BASE['bun'], tail=BASE['tail'], kids=((14, -59, 1.05), (29, -63, 1.2), (43, -55, .95)), brow=.2, eyes=.45), dict(t=.9, gas=1.02, hd=(-29, -58, -.1), chest=(-14, -28.6), hip=(27, -33.6), ch=(-45, -41.6), hand=.1, h=BASE['h'], kids=((15, -54, 1.), (28, -57.6, 1.15), (41, -51, .9)), nap=1.), None)
def cast(i):
    if i in (0, 11): return idle(0)
    f = figure(**CT[i])
    if 4 <= i <= 8:
        k = (.6, .95, 1., .8, .5)[i - 4]; e = np.hypot((X - CX - 6) / 92, (Y - GROUND + 34) / 72); a = np.arctan2(Y - GROUND + 34, (X - CX - 6) * .8); arm = .5 + .5 * np.sin(a * 2 - np.log(np.maximum(e, .05)) * 5 + i * .7); q = np.clip(1.05 - e, 0, 1) * (.35 + .65 * arm) * k; f.glow(np.where((e < 1) & (Y < GROUND) & (CHECK | (q > .34)), q * .95, 0) * (~f.solid & ~f.lit), ARCANE)
        rng = np.random.default_rng(5); sparks(f, [(CX + 6 + 84 * math.cos(z) * w, GROUND - 34 - 66 * abs(math.sin(z)) * w, 1.2 if (j + i) % 3 else .7) for j, (z, w) in enumerate(zip(rng.uniform(0, tau, 12), rng.uniform(.75, 1., 12)))], BABE)
    return f
HT = steps(BASE, dict(t=.1, far=.10, chest=(-6, -30), hip=(32, -34), hd=(-13, -61, .28), el=(-40, -5), ch=(-48, -22), e=(4, -30), h=(-16, -44), hand=1., eyes=1., look=(-1, -.3), brow=-1., mouth=1., nap=0., bun=(10, -20), kids=((22, -70, 1.), (38, -76, 1.15), (54, -66, .9)), tail=((52, -18), (68, -22), (74, -40), (62, -48))), dict(t=.2, far=.17, chest=(0, -30), hip=(38, -33), hd=(-3, -60, .42), h=(-8, -50), kids=((30, -80, 1.), (48, -86, 1.15), (66, -72, .9)), eyes=.1), dict(t=.35, far=.07, chest=(-3, -29), hip=(35, -32), hd=(-11, -59, .2), h=(-12, -36), eyes=.8, mouth=.5, kids=((25, -70, 1.), (42, -76, 1.15), (59, -62, .9))), dict(t=.5, far=.02, chest=(-9, -28), hip=(30, -32), hd=(-22, -58, 0.), el=(-46, -5), ch=(-46, -34), e=(6, -18), h=(-15, -14), hand=.3, brow=1.2, eyes=.7, mouth=0., kids=((18, -56, 1.), (33, -60, 1.15), (47, -51, .9)), tail=BASE['tail'], bun=BASE['bun']), dict(t=.66, far=0., chest=(-12, -28), hip=(28, -33), hd=(-27, -57, -.06), el=BASE['el'], ch=(-45, -40), e=BASE['e'], h=BASE['h'], hand=.1, eyes=.6, brow=1., kids=((15, -51, 1.), (28, -55, 1.15), (42, -48, .9))), dict(t=.84, hd=(-29, -57, -.1), ch=BASE['ch'], chest=BASE['chest'], hip=BASE['hip'], eyes=.5, brow=.6, kids=KIDS, nap=1.), None)
def hurt(i): return idle(0) if i == 6 else figure(**HT[i])
DT = steps(BASE, dict(HT[0]), dict(HT[1]), dict(t=.3, far=.08, chest=(-4, -31), hip=(33, -33), hd=(-10, -62, .30), el=(-38, -5), ch=(-54, -7), e=(16, -52), h=(2, -78), hand=.4, eyes=.5, look=(-.2, -1.), brow=-1.2, mouth=.8, nap=0., kids=((26, -58, 1.), (39, -61, 1.15), (52, -53, .9))), dict(t=.38, far=.12, hd=(-7, -60, .42), h=(4, -78), mouth=1., eyes=.3, kids=((25, -54, 1.), (39, -57, 1.15), (52, -49, .9))), dict(t=.46, far=.2, hd=(-4, -56, .55), e=(18, -46), h=(6, -70), eyes=.15, kids=((24, -50, 1.), (38, -52, 1.15), (51, -44, .9))), dict(t=.54, far=.33, hd=(-2, -48, .7), chest=(0, -26), hip=(33, -28), e=(18, -36), h=(6, -52), eyes=.02, mouth=.3, kids=((22, -42, 1.), (37, -43, 1.15), (50, -35, .9))), dict(t=.62, far=.46, hd=(0, -40, .85), chest=(2, -22), hip=(32, -23), gas=.95, e=(16, -26), h=(4, -34), mouth=0., stars=.7, kids=((20, -30, 1.), (35, -30, 1.15), (49, -24, .9))),
    dict(t=.70, far=.62, hd=(2, -32, .9), gas=.9, prop=0., kids=((18, -18, 1.), (33, -18, 1.15), (47, -14, .9)), stars=.4), dict(t=.78, far=.76, hd=(4, -26, .9), gas=.85, kids=((16, -9, 1.), (32, -9, 1.15), (46, -8, .9)), stars=0.), dict(t=.86, far=.86, kids=((16, -7, 1.), (31, -8, 1.15), (45, -6.6, .9))), dict(t=.94, far=.93, kids=((16, -7, 1.), (30, -8, 1.15), (43, -6.6, .9)), nap=0.), dict(t=1.02, far=.97, kids=((17, -7, .95), (30, -8, 1.1), (42, -6.6, .85)), nap=1.), dict(t=1.1, far=1., kids=((17, -7, .9), (30, -8, 1.05), (42, -6.6, .8))))
def death(i):
    f = figure(**DT[min(i, len(DT) - 1)])
    if i >= 5: rng = np.random.default_rng(3); sparks(f, [(CX + 8 + x * (1 + .06 * (i - 5)), GROUND - y - 3.4 * (i - 5), 1.2 if (j + i) % 3 == 0 else .75) for j, (x, y) in enumerate(zip(rng.uniform(-52, 58, 16), rng.uniform(8, 56, 16)))], BABE)
    f.gone = {11: .10, 12: .27, 13: .47, 14: .68, 15: .90, 16: 9}.get(i, 0); return f
CLIPS = dict(idle=(idle, 24), attack=(attack, 10), cast=(cast, 12), hurt=(hurt, 7), death=(death, 17)); STRIKES = dict(attack=[5]); VOICE, LIGHT, BITS = 'djinn', BABE, ROSE
