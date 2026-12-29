"""Sonámbulo: sound asleep, one palm above the floor. The one who is wide awake is his shadow, that takes him where it likes and pushes him when it is time to hit somebody."""
import kit; CANVAS = (300, 164, 176, 146); kit.canvas(*CANVAS)
from kit import *
BLUE = ramp('1a2450', '35559c', '5f90d0', '9cc8f0', 'd8f2ff'); CREAM = ramp('4c4a68', '938fa6', 'cfc8c8', 'f2ead8', 'fffcee'); SKIN = ramp('3c1c30', '8c4a50', 'd08a74', 'f4bc98', 'ffe4c4'); CAP = ramp('3e0c28', '8e2040', 'dc4a50', 'ff8c70', 'ffc8a0'); SHADE = ramp('0c0618', '1e0f36', '3c1f64', '6a3c9c'); PLUSH = ramp('5a3a58', 'a87a94', 'e6b8c4', 'fff0f0'); GOLDY = ramp('4a2014', 'a8602a', 'eca638', 'ffd868', 'fff4b8'); BUB = ramp('3a78a8', '7cc4e4', 'bfeefa', 'f6ffff')
DREAM = ramp('6a2a8c', 'c04cc0', 'ff8cd4', 'ffd4ec', 'ffffff'); WAKE = ramp('5a1008', 'd84818', 'ffb038', 'fff8c0')
PALETTE = BLUE + CREAM + SKIN + CAP + GOLDY + SHADE + PLUSH + BUB
#  y: middle of the belly over the floor; r: how he has tipped (- falls on his face); k: how full of air. head: where it hangs and its turn; jaw; ey: 0 asleep, 1 awake. a1, a2: near and far arm (elbow, wrist, how the hand hangs). l1, l2: ankles and turn of the feet. cap: the five points of the nightcap from the crown to the pompom. bub: the bubble of his nose. sh: the shadow (x, half its width, how open its eyes, how wide it grins); s1, s2: its two arms, if it takes them out (elbow, hand, turn of the hand)
CAPS = ((2., -17.), (9., -23.), (18., -22.), (25., -14.), (33., -17.))
BASE = dict(x=0., y=47., r=0., k=1., head=(-7., -30., -.12), jaw=.35, ey=0., a1=((-19., -11.), (-34., -13.), 1.3), a2=((-24., -17.), (-39., -21.), 1.15), l1=((10., 23.), -.45), l2=((-7., 23.), -.2), cap=CAPS, bub=.7, sh=(2., 31., .9, .6), s1=None, s2=None, t=0., mad=0., drool=1.)
def figure(**kw):
    p = dict(BASE); p.update(kw); f = Fig(); t, k = p['t'], p['k']; c, s = math.cos(p['r']), math.sin(p['r']); ox, oy = CX + 6 + p['x'], GROUND - p['y']
    G = lambda q: (ox + q[0] * c - q[1] * s, min(GROUND + .4, oy + q[0] * s + q[1] * c)) + tuple(q[2:]); P = lambda *L: [G(q) for q in L]
    lx, ly = (X - ox) * c + (Y - oy) * s, -(X - ox) * s + (Y - oy) * c
    # the shadow: a puddle with a face
    sx, sw, se, sg = p['sh']; sx += CX; sy = GROUND - 5.6
    def shadow():
        f.form([(sx + math.cos(j * tau / 14) * sw * (1 + .06 * math.sin(j * 2.7 + tau * t)), min(GROUND + .5, sy + math.sin(j * tau / 14) * 6.4 * (1 + .10 * math.sin(j * 1.9 + tau * t)))) for j in range(14)], SHADE, 5, -.22)
        if se > .02:
            for e, w, z in ((-13, 4.4, .55), (-1.5, 4.8, -.5)): f.eye(sx + e - 4, sy - 2.4, w, 2.7, DREAM, se, z, SHADE[0], look=(-1, 0))
        else: [f.stroke([(sx + e - 7, sy - 1.6), (sx + e - 4, sy - .8), (sx + e - 1, sy - 1.6)], SHADE[3], .7) for e in (-13, -1.5)]
        if sg > .05:                                               # and a smile
            w, x = 7 + 7 * sg, sx - 11.; q = (X - x) / w; m = (np.abs(q) < 1) & (Y > sy + 1.6 + 1.4 * (1 - q * q) - 1.4 * np.abs(q)) & (Y < sy + 2.8 + (1.6 + 2. * sg) * (1 - q * q)); f.flat(grow(m) & f.solid, SHADE[0]); f.glow(np.where(m & (((X - x + 40) % 3.4 > .9) | (np.abs(Y - sy - 3.4 - .8 * (1 - q * q)) > 2.4)), .62, 0), DREAM)
    def grab(q, lo):                                               # what it takes out of the floor to handle him
        if not q: return
        e, h, a = q; e, h = (CX + e[0], GROUND + e[1]), (CX + h[0], GROUND + h[1]); r0 = (e[0] * .55 + sx * .45 + (6 if e[0] > sx else -6), GROUND - 4)
        for z, l in ((-.75, 9), (-.28, 12), (.18, 12), (.62, 10)): f.limb([(h[0] + 2 * math.cos(a + z), h[1] + 2 * math.sin(a + z)), (h[0] + l * .6 * math.cos(a + z * 1.1), h[1] + l * .6 * math.sin(a + z * 1.1)), (h[0] + l * math.cos(a + z * .7), h[1] + l * math.sin(a + z * .7))], (2.3, 1.9, .7), SHADE, lo + .1, n=14)
        f.limb([r0, ((r0[0] + e[0]) / 2 + 1, (r0[1] + e[1]) / 2 + 2), e, h], (5.6, 4.2, 3.4, 3.6), SHADE, lo, n=40); f.orb(h[0], h[1], 4., 4., SHADE, lo + .06)
    shadow(); grab(p['s2'], -.12)
    def foot(q, lo, slip):                                         # it hangs, toes down
        a, z = q; h = (a[0] * .7 + (4 if slip else -2), 13 * k); m, v, d = f.limb(P(h, ((h[0] + a[0]) / 2 + 1, (h[1] + a[1]) / 2), a), (9.4, 7.4, 6.4), BLUE, lo, n=26); u = d * 0 + (lx - (h[0] + (a[0] - h[0]) * v)) / 7; f.flat(m & (np.abs(np.abs(u) - .42) < .16), CREAM[3 if lo > -.1 else 2]); f.stroke(P((a[0] - 6, a[1] - 1), (a[0], a[1] + 1.4), (a[0] + 6, a[1] - 1)), BLUE[1], .8)
        x, y = G(a); z += p['r']; ca, sa = math.cos(z), math.sin(z); B = lambda *L: [(x + i * ca - j * sa, min(GROUND + .4, y + i * sa + j * ca)) for i, j in L]
        if slip:
            f.form(B((-4, 0), (5, 0), (6, 5), (3, 8.6), (-6, 9), (-12, 7.6), (-13, 3.6), (-8, 1.6)), PLUSH, 4, lo + .06); [f.limb(B((i, 2), (i + 2.4, -3.6), (i + 6, -4.6 + j)), (1.9, 1.9, 1.2), PLUSH, lo + .1, n=14, line=PLUSH[0]) for i, j in ((-9, 0), (-6, 1.4))]; f.flat((np.hypot(X - B((-10.6, 5))[0][0], Y - B((-10.6, 5))[0][1]) < .9), PLUSH[0]); f.flat((np.hypot(X - B((-13, 5))[0][0], Y - B((-13, 5))[0][1]) < 1.1), CAP[2])
        else:
            f.form(B((-3.4, -1), (3.6, -1), (4.6, 4), (2, 7), (-5, 7), (-11, 6), (-11.6, 3), (-6, 1.6)), SKIN, 3, lo); [f.orb(*B((-11.4 + j * .5, 2.4 + j * 1.6))[0], 1.6 - .1 * j, 1.5 - .1 * j, SKIN, lo + .1, line=SKIN[1]) for j in range(4)]
    foot(p['l2'], -.18, 0)
    def arm(q, s0, lo):                                            # sleeve wide as a sack, and a hand that nobody is holding up
        e, w, z = q; S, E, Wr = G(s0), G(e), G(w); a = math.atan2(Wr[1] - E[1], Wr[0] - E[0]); n = (-math.sin(a), math.cos(a)); n = n if n[1] > 0 else (-n[0], -n[1])
        hx_, hy_ = Wr[0] - 3 * math.cos(z * .55), Wr[1] + 3 * math.sin(z * .55); dx, dy = -math.cos(z), math.sin(z); nx, ny = -dy, dx; H_ = lambda i, j: (hx_ + dx * i + nx * j, min(GROUND + .4, hy_ + dy * i + ny * j))
        for j, l in ((-3.6, 9.6), (-1.2, 11.4), (1.2, 11), (3.6, 9)): f.limb([H_(2, j * .8), H_(l * .6, j * 1.05), H_(l, j * .95)], (2., 1.8, 1.4), SKIN, lo + .06, n=14, line=SKIN[1])
        f.form([H_(-2, -3.4), H_(3, -4.6), H_(6, -3.6), H_(6, 3.6), H_(3, 4.6), H_(-2, 3.4)], SKIN, 3, lo + .08); f.limb([H_(0, -3), H_(4, -6.4), H_(7, -6)], (1.8, 1.6, 1.2), SKIN, lo + .1, n=12, line=SKIN[1])
        m = f.form([(S[0], S[1] - 6.6), ((S[0] + E[0]) / 2, (S[1] + E[1]) / 2 - 6), (E[0] - n[0] * 4.6, E[1] - n[1] * 4.6), (Wr[0] - n[0] * 4.8, Wr[1] - n[1] * 4.8), (Wr[0] - 1 + n[0] * 4, Wr[1] + n[1] * 4), (Wr[0] + 1 + n[0] * 12, Wr[1] + n[1] * 12), (Wr[0] * .66 + E[0] * .34 + n[0] * 9, Wr[1] * .66 + E[1] * .34 + n[1] * 9), (E[0] + n[0] * 5, E[1] + n[1] * 5), (S[0] - 1, S[1] + 6.6), (S[0] + 5, S[1] + 4), (S[0] + 5, S[1] - 2)], BLUE, 6, lo + .04)
        g = ((X - S[0]) * (Wr[0] - S[0]) + (Y - S[1]) * (Wr[1] - S[1])) / max(9, (Wr[0] - S[0]) ** 2 + (Wr[1] - S[1]) ** 2); v = relief(m, 6) + lo + .06; f.ink(m & ~grow(~m) & ((g * 4.4 + .1) % 1 < .42) & (g > .02), CREAM, v); f.stroke([(Wr[0] - n[0] * 5, Wr[1] - n[1] * 5), (Wr[0] - .5 + n[0] * 4, Wr[1] + n[1] * 4), (Wr[0] + 1 + n[0] * 11.4, Wr[1] + n[1] * 11.4)], CAP[2 if lo > -.1 else 1], 1.2)
    arm(p['a2'], (-10, -17), -.18)
    # belly: the biggest thing in the room, with its stripes
    rx, ry = 24. * k, 18.6 * k; m = f.form(P((-4, -23 * k), (10, -23 * k), (rx * .82, -ry * .66), (rx, -ry * .05), (rx * .93, ry * .52), (rx * .5, ry * .95), (0, ry * 1.03), (-rx * .55, ry * .92), (-rx * .94, ry * .45), (-rx, -ry * .1), (-rx * .72, -ry * .72)), BLUE, 13, .0)
    hw = rx * np.sqrt(np.clip(1.06 - (ly / (ry * 1.12)) ** 2, .08, 1)); u = np.arcsin(np.clip(lx / hw, -1, 1)); v = relief(m, 13); inner = m & ~grow(~m); f.ink(inner & ((u * 2.6 + .25) % 1 < .38), CREAM, v + .02)
    fr = lambda q: (-.42 * rx * math.sqrt(max(.08, 1.06 - (q / (ry * 1.12)) ** 2)), q)                                            # where the shirt is buttoned
    f.stroke(P(*[fr(q * k) for q in (-21, -13, -5, 3, 10)]), BLUE[0], .8); a, b = fr(9 * k), fr(20 * k); op = ring(P(fr(7 * k), (a[0] + 6 * k, 13 * k), (b[0] + 7 * k, 20 * k), (b[0] - 5 * k, 19.6 * k), (a[0] - 6 * k, 13 * k))) & m; f.part(op, SKIN, relief(op, 7) * .7 + .3, line=BLUE[0]); q = G((a[0] + .4, 14.6 * k)); f.flat((np.hypot(X - q[0], (Y - q[1]) * .7) < 1.2) & op, SKIN[0])
    for y in (-15, -5, 4.6): q = G(fr(y * k)); f.orb(q[0], q[1], 1.9, 1.9, CAP, .24)
    f.stroke(P((-rx * .8, ry * .62), (a[0] - 6 * k, ry * .80)), BLUE[1], .7); f.stroke(P((a[0] + 7 * k, ry * .84), (rx * .4, ry * .82), (rx * .86, ry * .52)), BLUE[1], .8)
    q = P((5, -4), (15, -5), (15.4, 5), (10, 7), (5, 5.4)) if k < 1.6 else 0; w = ring(q); f.stroke(q + [q[0]], BLUE[1], .7); f.stroke(P((5, -3), (15, -3.6)), CREAM[1], .7)
    q = G((10.4, -5)); f.form([(q[0] - 3, q[1] + 1), (q[0] - 3.6, q[1] - 4), (q[0], q[1] - 2.6), (q[0] + 2.4, q[1] - 5), (q[0] + 3.6, q[1] + 1)], CAP, 2, .16)          # a handkerchief, in case he cries in dreams
    foot(p['l1'], .02, 1)
    # head: no neck, three chins
    hx_, hy_, hr = p['head']; K = lambda *L: P(*[about((0, 0), hr, (hx_, hy_ * (1 + .8 * (k - 1))))(q) for q in L]); j = p['jaw']; o = p['ey']
    f.form(K((-9, 6), (-8, 11 + 2 * j), (0, 13.6 + 2 * j), (10, 11), (13, 4)), SKIN, 4, -.08); f.form(P((-15, -20 * k), (-9, -18 * k), (2, -17.6 * k), (12, -20 * k), (15, -25 * k), (4, -23 * k), (-8, -24 * k)), CREAM, 2, .0)
    h = f.form(K((-12.6, -3), (-13.6, 4), (-10, 9.6 + 3 * j), (-2, 10.6 + 3 * j), (7, 9), (12, 2), (12, -7), (6, -12), (-5, -12), (-11, -8)), SKIN, 8, .08)
    f.form(K((9, -3), (13, -5), (15.4, -1), (13, 3.6), (9.6, 3)), SKIN, 2, .03); f.stroke(K((11, -2.4), (13, -1), (11.4, 1.4)), SKIN[1], .6)
    for x, y in ((-10, 3.4), (3, 4)): q = K((x, y))[0]; f.flat((np.hypot((X - q[0]) / 3.2, (Y - q[1]) / 2.) < 1) & h & CHECK, CAP[3])
    for e, w in ((-8, 3.6), (1.6, 4.)):
        q = K((e, -2.4))[0]
        if o > .08:                                                # do NOT wake him
            f.flat((np.hypot((X - q[0]) / (w + 1), (Y - q[1]) / 4.6) < 1) & h, SKIN[0] if o > .9 else SKIN[2]); g = (np.hypot((X - q[0]) / w, (Y - q[1]) / 3.8) < 1) & h & ((Y - q[1]) > 3.8 - 8 * min(1, o) + p['mad'] * (.6 if e < 0 else -.6) * (X - q[0])); f.glow(np.where(g, 1. - .25 * np.hypot(X - q[0] + 1, Y - q[1]) / 3, 0), WAKE); f.flat(g & (np.abs(X - q[0] + 1) < 1.1) & (np.abs(Y - q[1]) < 1.6), SKIN[0])
        else: f.flat((np.hypot((X - q[0]) / (w + 1), (Y - q[1] + .6) / 3.8) < 1) & h, SKIN[1]); f.flat((np.hypot((X - q[0]) / (w + .3), (Y - q[1] + .4) / 3.2) < 1) & h, SKIN[3]); f.stroke(K((e - w, -1.8), (e - w * .4, .2), (e + w * .5, .2), (e + w, -2.)), SKIN[0], .9)
        z = p['mad'] * 2 * (1 if e < 0 else -1); f.stroke(K((e - 3.4, -7.4 - z * .5 + o), (e, -8.4 + o), (e + 3.6, -7.2 + z * .6 + o)), CAP[0], 1.)
    if j > .12: q = ring(K((-8.6, 6), (-5, 4.8), (-1, 6), (-1.6, 8 + 3 * j), (-5, 9 + 4.4 * j), (-8, 7.8 + 3 * j))); f.flat(q & h, SKIN[0]); f.flat(q & h & (Y > K((-5, 7 + 3 * j))[0][1]), CAP[2])
    else: f.stroke(K((-8, 6.8), (-5, 6.2), (-1.4, 7)), SKIN[0], .8)
    if p['drool'] > .1: q = K((-7.6, 7.4 + 2 * j))[0]; f.stroke([q, (q[0] - .4, q[1] + 4 * p['drool'])], BUB[1], .7, inside=np.ones_like(h)); f.orb(q[0] - .4, q[1] + 4.6 * p['drool'], 1.2, 1.4, BUB, .2, line=BUB[0])
    f.orb(*K((-4.4, 1.6))[0], 3.6, 3., SKIN, .20, line=SKIN[1])
    # the nightcap, that floats as if the room were full of water
    C = K(*p['cap']); top = K((0, -11))[0]; f.form(K((-11, -10), (-9, -17), (-3, -22), (6, -23), (13, -17), (13, -8), (4, -11), (-5, -12)), GOLDY, 6, -.02); f.limb(C, (8.4, 7.4, 5.4, 3.8, 2.4), GOLDY, .0, n=70)
    
    for v, w in ((.02, 8.), (.27, 6.6), (.50, 4.8), (.73, 3.)): q = curve(C, v); z = curve(C, v + .04); a = math.atan2(z[1] - q[1], z[0] - q[0]) + 1.57; f.stroke([(q[0] - w * math.cos(a), q[1] - w * math.sin(a)), (q[0] + 2 * math.sin(a), q[1] - 2 * math.cos(a)), (q[0] + w * math.cos(a), q[1] + w * math.sin(a))], BLUE[2], 1.2)
    f.orb(*C[-1], 4.8, 4.8, CREAM, .06, tex=.3); f.form(K((-13.6, -7), (-13, -12), (-4, -15.4), (8, -14.6), (14, -8), (13, -3.6), (5, -8.6), (-5, -9.4), (-11.6, -5.4)), CREAM, 3, .08, .2)
    arm(p['a1'], (3, -11), .06)
    if p['bub'] > .1:
        q = K((-11.4, 4))[0]; R = 7.6 * p['bub']; x, y = q[0] - R * .95, q[1] + R * .1; f.stroke([K((-6.6, 3.4))[0], (q[0] - 1, q[1])], BUB[1], .5, inside=np.ones_like(h)); d = np.hypot(X - x, Y - y); f.orb(x, y, R, R, BUB, -.04); f.flat(d < R - 1.6, BUB[1]); f.flat((d < R - 1.6) & (X + Y > x + y + 1), BUB[2]); f.flat(np.hypot(X - x + R * .42, Y - y + R * .42) < max(.8, R * .24), BUB[3])
    grab(p['s1'], .04)
    f.p = p; return f
def idle(i):
    t, b, l, l2, l3 = sway(i); w = lambda q, a=1.6: a * math.sin(tau * (t - q)); plot = max(0., math.sin(tau * (t - .45))) * (t > .45)                          # the shadow has just had an idea
    return figure(t=t, y=47 + 2.2 * b, r=.035 * l2, k=1 + .022 * b, head=(-7 - .5 * l2, -30 - .3 * b, -.12 - .05 * l2), jaw=.35 - .15 * b, a1=((-19 - .4 * l2, -11 + .5 * l2), (-34 - .4 * l3, -13 + 1.3 * l3), 1.3 + .10 * l3), a2=((-24, -17 + .5 * l3), (-39, -21 + 1.3 * l2), 1.15 + .10 * l2), l1=((10 + .9 * l3, 23), -.45 + .10 * l3), l2=((-7 + .9 * l2, 23), -.2 + .10 * l2), bub=.7 + .22 * b, drool=1 + .35 * l2,
        cap=((2, -17), (9 + w(.1, .5), -23), (18 + w(.2, .8), -22 + w(.1, 1.2)), (25 + w(.3, .8), -14 + w(.2, 1.6)), (33 + w(.4, 1.), -17 + w(.32, 2.6))), sh=(2, 31 - .8 * b, {4: .4, 5: .08, 6: .5}.get(i, .9 + .1 * plot), .6 + .4 * plot))
AT = steps(BASE, None, dict(t=.06, x=2, y=49, r=.10, sh=(6, 32, 1., .9), a1=((-19, -14), (-33, -19), 1.1), a2=((-24, -20), (-38, -27), 1.), cap=((2, -17), (8, -23), (17, -23), (24, -17), (31, -22))), dict(t=.12, x=5, y=52, r=.20, sh=(12, 33, 1.1, 1.), s1=((52, -24), (44, -48), 3.0), a1=((-20, -16), (-34, -23), 1.), jaw=.2, l1=((9, 24), -.3), l2=((-8, 24), 0.)), dict(t=.18, x=8, y=54, r=.28, sh=(14, 34, 1.15, 1.), s1=((62, -30), (56, -54), 2.9), a1=((-20, -18), (-34, -27), .9), a2=((-24, -23), (-37, -33), .8), cap=((2, -17), (6, -24), (13, -28), (20, -25), (25, -31)), bub=.9),
    dict(t=.24, x=-13, y=41, r=-.52, sh=(0, 32, 1.15, 1.), s1=((46, -40), (26, -47), 3.0), a1=((-21, -14), (-36, -22), .5), a2=((-23, -24), (-36, -36), .4), jaw=.9, bub=.4, head=(-7, -30, -.05), l1=((12, 23), .1), l2=((-4, 24), .2), cap=((3, -17), (12, -22), (21, -20), (29, -24), (37, -19))), dict(t=.3, x=-30, y=24, r=-1.12, sh=(-22, 34, 1., 1.), s1=((26, -36), (8, -39), 3.1), a1=((-22, -14), (-36, -27), .15), a2=((-22, -26), (-33, -42), .15), jaw=1.2, bub=0., k=1.03, head=(-7, -30, .16), l1=((13, 23), .5), l2=((-2, 24), .6), cap=((4, -17), (13, -19), (21, -14), (30, -15), (37, -8))), dict(t=.4, y=23, k=1., jaw=.5, bub=.25, s1=None, sh=(-20, 32, 1., 1.), head=(-7, -30, .10), cap=((3, -17), (12, -21), (18, -26), (19, -34), (14, -40))),
    dict(t=.55, x=-22, y=33, r=-.66, bub=.5, jaw=.35, sh=(-12, 32, .9, .4), s1=((8, -10), (0, -17), -1.7), s2=((-44, -14), (-36, -24), -1.2), a1=((-20, -12), (-35, -18), .9), a2=((-24, -20), (-38, -30), .8), head=(-7, -30, .0), l1=((11, 23), -.1), l2=((-5, 24), .1), cap=((2, -17), (10, -23), (19, -23), (26, -17), (30, -9))), dict(t=.72, x=-10, y=44, r=-.22, sh=(-4, 31, .9, .5), s1=((22, -12), (12, -23), -1.8), s2=None, a1=((-19, -11), (-34, -12), 1.4), a2=((-24, -17), (-39, -21), 1.3), head=(-7, -30, -.08), l1=((9, 23), -.5), l2=((-8, 23), -.3), bub=.6, cap=((2, -17), (9, -23), (18, -21), (25, -12), (32, -10))), dict(t=.88, x=-2, y=49, r=.03, sh=(1, 31, .9, .6), s1=None, a1=((-19, -11), (-34, -14), 1.3), a2=((-24, -17), (-39, -22), 1.15), l1=BASE['l1'], l2=BASE['l2'], head=BASE['head'], cap=CAPS))
def zed(f, x, y, z, k=.9):                                         # a letter that weighs what it sounds
    x, y = round(x) + .5, round(y) + .5; w, h = 2.6 * z, 2.8 * z; g = lambda a, b: tube([a, b], (.28 * z + .4, .28 * z + .4), 16)[0]; f.glow(np.where((g((x - w, y - h), (x + w, y - h)) | g((x + w, y - h), (x - w, y + h)) | g((x - w, y + h), (x + w, y + h))) & ~f.solid, k, 0), DREAM)
def attack(i):
    f = idle(0) if i == 0 else figure(**AT[i])
    if i == 5: f.glow(blast(CX - 74, GROUND - 14, 21, 1.05, 4, .85) * (~f.solid), DREAM); dust(f, CX - 66, GROUND - 1, 9, 26, 1.1, 2)
    if i == 6: dust(f, CX - 66, GROUND - 2, 9, 32, .8, 2); zed(f, CX - 34, GROUND - 58, 1.4); zed(f, CX - 24, GROUND - 70, 1.9)
    return f
EARS = dict(s1=((-46., -10.), (-34., -15.), .5), s2=((30., -12.), (12., -15.), 2.8))
CT = steps(BASE, None, dict(t=.08, k=1.06, y=48, jaw=.1, head=(-6, -30, .02), bub=.4, sh=(2, 31, 1.05, .3)), dict(t=.16, k=1.13, y=50, jaw=.05, head=(-5, -31, .12), bub=.2, sh=(2, 31, 1.15, .1), a1=((-20, -14), (-34, -19), 1.1), a2=((-25, -20), (-39, -26), 1.)), dict(EARS, t=.25, k=1.2, y=52, jaw=.0, head=(-4, -32, .2), bub=0., sh=(2, 30, .5, 0.), a1=((-21, -16), (-35, -23), 1.)), dict(t=.33, k=1.07, y=50, jaw=1.3, head=(-9, -30, -.10), sh=(2, 33, 0., 0.), a1=((-20, -12), (-36, -13), .9), a2=((-25, -18), (-41, -21), .8), drool=0., cap=((2, -17), (11, -21), (20, -17), (28, -8), (38, -7))), dict(t=.42, k=.98, y=48, jaw=1.5, head=(-9, -29, -.14)), dict(t=.5, k=1.10, y=50, jaw=.4, head=(-6, -31, .06), bub=.0, cap=((2, -17), (9, -23), (18, -22), (25, -15), (31, -20))), dict(t=.58, k=1.05, y=50, jaw=1.4, head=(-9, -30, -.10), cap=((2, -17), (11, -21), (20, -17), (28, -9), (38, -9))), dict(t=.67, k=.97, y=48, jaw=1.3, head=(-9, -29, -.14)),
    dict(t=.76, k=.98, y=47, jaw=.6, head=(-8, -29, -.14), s1=None, s2=((30, -10), (16, -14), -2.4), sh=(2, 31, .5, 0.), a1=((-19, -11), (-34, -13), 1.2), bub=.3), dict(t=.88, k=1., jaw=.4, head=BASE['head'], bub=.55, s2=None, sh=(2, 31, .9, .4), a1=BASE['a1'], a2=BASE['a2'], cap=CAPS, drool=.8), None)
def cast(i):
    if i in (0, 11): return idle(0)
    f = figure(**CT[i])
    if 4 <= i <= 8:                                                # the walls shake
        x, y = CX - 14, GROUND - 74; dx, dy = X - x, Y - y; d, an = np.hypot(dx, dy * 1.1), np.abs(np.arctan2(dy, -dx)); q = {4: 0, 5: 1, 6: 2, 7: .4, 8: 1.4}[i]
        for n in range(4): R = 24 + 13 * n + 6 * q; w = 2.2 - .35 * n; f.glow(np.where((np.abs(d - R - 1.6 * np.sin(an * 16 + i * 2)) < w) & (an < .95 - .06 * n) & ~f.solid & (Y < GROUND), .92 - .17 * n, 0), DREAM)
        for n in range(3): z = ((i - 4) * .2 + n / 3.) % 1; zed(f, CX + 24 + 46 * z + 4 * math.sin(z * 9), GROUND - 92 - 36 * z, 1.2 + 1.7 * z, .95 - .35 * z)
    return f
HT = steps(BASE, dict(t=.1, x=9, y=50, r=.30, ey=1.2, jaw=1.2, bub=0., drool=0., head=(-6, -31, .10), a1=((-20, -18), (-32, -30), .1), a2=((-24, -24), (-36, -38), .0), l1=((6, 24), -.1), l2=((-12, 22), .3), sh=(6, 30, 1.2, 0.), cap=((1, -18), (4, -28), (0, -36), (-8, -40), (-16, -36))), dict(t=.2, x=16, y=52, r=.44, a1=((-20, -20), (-29, -34), -.2), a2=((-24, -26), (-33, -42), -.3), l1=((4, 24), .2), l2=((-15, 20), .5), sh=(12, 29, 1.2, 0.)), dict(t=.35, x=15, y=50, r=.18, ey=1., mad=1.2, jaw=.7, head=(-8, -30, -.10), a1=((-19, -11), (-32, -12), .6), a2=((-24, -17), (-37, -21), .5), l1=((9, 23), -.4), l2=((-7, 23), -.1), sh=(13, 30, 1.1, 0.), s1=((56, -50), (46, -78), -2.4), cap=((2, -17), (9, -23), (17, -24), (24, -19), (29, -26))), dict(t=.5, x=11, y=48, r=.06, ey=.55, mad=.6, jaw=.4, s1=((52, -72), (30, -96), 2.7), sh=(9, 31, 1., .2), cap=((2, -17), (9, -21), (17, -18), (24, -10), (32, -12))), dict(t=.65, x=6, y=47, r=.0, ey=.2, mad=0., jaw=.5, s1=((48, -70), (24, -93), 2.8), a1=((-19, -11), (-34, -12), 1.2), a2=((-24, -17), (-39, -20), 1.1), bub=.25, drool=.4, sh=(5, 31, .9, .5)), dict(t=.85, x=2, y=47, ey=0., s1=None, bub=.5, jaw=.35, drool=.8, a1=BASE['a1'], a2=BASE['a2'], l1=BASE['l1'], l2=BASE['l2'], head=BASE['head'], sh=(3, 31, .9, .6), cap=CAPS), None)
def hurt(i): return idle(0) if i == 6 else figure(**HT[i])
DT = steps(BASE, dict(HT[0]), dict(HT[1]), dict(t=.3, x=14, y=48, r=.12, ey=.7, mad=0., jaw=1.5, head=(-7, -30, .06), a1=((-19, -14), (-30, -22), .6), a2=((-23, -20), (-35, -29), .5), l1=((9, 23), -.4), l2=((-7, 23), -.1), sh=(11, 31, 1.1, 0.), cap=((2, -17), (9, -23), (17, -24), (24, -18), (31, -23))), dict(t=.37, x=12, y=47, r=.10, ey=.25, jaw=.8, a1=((-18, -9), (-32, -8), 1.2), a2=((-23, -16), (-37, -17), 1.1)), dict(t=.44, x=11, y=45, r=.2, ey=0., jaw=.4, bub=.35, sh=(12, 34, .9, 0.), s1=((54, -20), (44, -34), -2.4), s2=((-26, -16), (-18, -24), -.6), a1=((-17, -4), (-26, 3), 1.3), a2=((-20, -12), (-30, -8), 1.2)), dict(t=.5, x=9, y=37, r=.55, bub=.5, s1=((54, -14), (46, -26), -2.3), s2=((-32, -12), (-22, -18), -.7), a1=((-17, 1), (-25, 9), 1.3), sh=(12, 38, .7, 0.)), dict(t=.57, x=7, y=29, r=.98, bub=.6, s1=((58, -10), (52, -20), -2.2), s2=((-36, -8), (-28, -12), -.8), a1=((-19, -3), (-25, 7), 3.6), a2=((-20, -8), (-27, 1), 3.5), sh=(12, 42, .5, .2), cap=((2, -17), (8, -24), (17, -26), (24, -20), (27, -12))), dict(t=.64, x=6, y=24, r=1.38, k=.98, s1=None, s2=None, bub=.75, sh=(12, 46, .4, .3), cap=((2, -17), (6, -24), (13, -28), (17, -24), (18, -16)), l1=((9, 24), .2), l2=((-3, 25), .4)), dict(t=.72, y=23.5, r=1.44, k=1.02, bub=.95, jaw=.3, sh=(12, 47, .2, .35)), dict(t=.8, k=.98, bub=1.1, sh=(12, 47, 0., .35)), dict(t=.88, k=.96, bub=0., jaw=.2), dict(t=.95, sh=(12, 44, 0., .3)), dict(sh=(12, 40, 0., .3)), dict(sh=(12, 34, 0., .3)))
def death(i):
    f = figure(**DT[min(i, len(DT) - 1)])
    if 7 <= i <= 13:                                               # and this time nobody wakes him
        for n in range(3):
            z = (i - 7) * .13 + n * .24 - .3
            if 0 < z < 1: zed(f, CX + 36 + 14 * math.sin(z * 7) + 8 * z, GROUND - 40 - 52 * z, 1.1 + 1.3 * z, .95 - .5 * z)
    f.gone = {11: .10, 12: .27, 13: .47, 14: .68, 15: .90, 16: 9}.get(i, 0); return f
CLIPS = dict(idle=(idle, 24), attack=(attack, 10), cast=(cast, 12), hurt=(hurt, 7), death=(death, 17)); STRIKES = dict(attack=[5]); VOICE, LIGHT, BITS = 'walrus', DREAM, BLUE
