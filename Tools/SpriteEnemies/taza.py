"""Taza de Té Furiosa: the best cup of the set, and what is in it has been boiling since five o'clock. Sugar for teeth, a slice of lemon for a hat and very good manners until the spoon comes out."""
import kit; CANVAS = (300, 194, 176, 168); kit.canvas(*CANVAS)
from kit import *
CHINA = ramp('2a2848', '686a96', 'a6b0ce', 'dbe4ee', 'ffffff'); COBALT = ramp('16205c', '2c49a6', '5c8ade'); GOLD = ramp('4a2410', 'a8681a', 'eab43a', 'fff2a4'); TEA = ramp('2a0a12', '641c16', 'a8441a', 'dc842a', 'f6c25a', 'fff0b4'); THROAT = ramp('19060e', '3e0e14'); SUGAR = ramp('8c7c94', 'cfc4d0', 'f8f2f0', 'ffffff'); LEMON = ramp('5a7a1c', 'c8c22c', 'f8ec5c', 'fffcc4'); SPOON = ramp('2a3046', '6c7892', 'b8c4d4', 'f6fafc'); STEAM = ramp('5a5472', '8e88a6', 'c4c0d0', 'f0ecf2'); HOT = ramp('7a2410', 'd8641c', 'ffb43c', 'ffe894', 'fffdf0'); TAG = ramp('5a1428', 'c03040', 'f0e6cc')
PALETTE = CHINA + COBALT + GOLD + TEA + THROAT + SUGAR + LEMON + SPOON + STEAM + TAG
RX, RY, TOP = 30., 9.6, 45.                                       # the mouth of the cup, and how high it is over the saucer
#  x, y; r: how the cup tips over its foot (- towards her); h: how far the tea stands over the rim; dl: how it slops to a side; eyes, brow, jaw, look; hand, elb: of the arm with the spoon; sp: where the spoon points; plate: the saucer (x, y, its two radii, its turn, and whether it is in front); hat: the lemon (dx, dy, turn); st: steam; puffs; tag: how the label of the bag swings; pool; warm: how hot the tea still is
BASE = dict(x=0., y=0., r=0., h=33., dl=0., eyes=.85, brow=1., jaw=.5, look=(-1.4, .4), hand=(-45., -45.), elb=(-39., -57.), sp=-1.92, plate=(0., -4.6, 40., 7.6, 0.), front=0, hat=(0., 0., -.16), st=1., puffs=(), tag=0., pool=0., warm=1., t=0., fat=0., drops=(), noarm=0, spoon=1)
def figure(**kw):
    p = dict(BASE); p.update(kw); f = Fig(); r = p['r']; tip = about((-12., -7.) if r < 0 else (12., -7.), r); G = lambda q: (CX + p['x'] + q[0], min(GROUND + .5, GROUND - p['y'] + q[1])) + tuple(q[2:]); K = lambda *L: [G(tip(q)) for q in L]; F = lambda *L: [G(q) for q in L]; h = p['h']
    lag = lambda x, y: (x * (1 + .02 * p['fat'] * math.sin(math.pi * min(1, max(0, (-y - TOP) / max(4, h))))) + p['dl'] * max(0, (-y - TOP + 4) / 34) ** 1.3, y); T = lambda *L: K(*[lag(q[0], q[1]) + tuple(q[2:]) for q in L])
    if p['puffs']: f.smoke([(CX + a, GROUND + b, z, 1.) for a, b, z in p['puffs']], STEAM, seed=7)
    if p['pool'] > .02: k = p['pool']; f.form([(CX + p['x'] - 30 + a * k, GROUND + b) for a, b in ((-46, .4), (-34, -3.4), (-12, -4.4), (14, -4.), (36, -3.), (44, .4), (10, .5), (-20, .5))], TEA, 3, -.10); f.stroke([(CX + p['x'] - 30 - 24 * k, GROUND - 2.4), (CX + p['x'] - 30 + 6 * k, GROUND - 3)], TEA[4], .5)
    # the saucer
    def saucer():
        px, py, a, b, g = p['plate']; q = G((px, py)); c, s = math.cos(g), math.sin(g); u, v = ((X - q[0]) * c + (Y - q[1]) * s), (-(X - q[0]) * s + (Y - q[1]) * c); flat = b < 14; dw = 3. if flat else 0
        if flat: f.part((np.hypot(u / a, (v - dw) / b) < 1) & (Y < GROUND + .6), CHINA, .30 - .004 * u); f.part((np.hypot(u / (a * .42), (v - 5) / (b * .5)) < 1) & (Y < GROUND + .6), CHINA, .22)
        d = np.hypot(u / a, v / b); m = d < 1; f.part(m, CHINA, .80 - .24 * (d > .62) * (u * .7 + v * a / b) / a + .10 * (d < .60)); f.flat(m & (d > .94 if not flat else (d > .955)), GOLD[2]); f.flat(m & (d > .94 if not flat else (d > .955)) & (u < -a * .3), GOLD[3])
        an = np.arctan2(v / b, u / a); f.flat(m & (np.abs(d - .80) < (.035 if not flat else .05)) & ((an * 14 / tau) % 1 < .62), COBALT[1])
        if not flat:
            f.flat(m & (np.abs(d - .56) < .022), COBALT[2])
            for k in range(6): z = k * tau / 6 + .3; e = np.hypot(u / a - .27 * math.cos(z), v / b - .27 * math.sin(z)); f.flat(m & (e < .155), COBALT[1]); f.flat(m & (e < .08), COBALT[2])
            f.flat(m & (d < .13), GOLD[2])
    if not p['front']: saucer()
    # the handle: an ear, or an arm on its hip
    H_ = K((26, -38), (37, -43), (45, -36), (42, -24), (31, -16), (18, -14)); f.limb(H_, (3.4, 3.2, 3.4, 3.2, 3., 2.6), CHINA, -.02, n=50); f.stroke([(x - .6, y - 1.6) for x, y in H_], GOLD[2], .7, None, 50); f.orb(*K((41, -45.6))[0], 2.4, 2.2, CHINA, .10)
    # the inside of the cup and, coming out of it, the tea
    el = lambda a0, a1, k=1., n=22, dy=0.: [(RX * k * math.cos(a0 + (a1 - a0) * j / n), -TOP + dy + RY * k * math.sin(a0 + (a1 - a0) * j / n)) for j in range(n + 1)]
    f.part(poly(K(*el(0, tau, 1., 40))), CHINA, .46); f.flat(poly(K(*el(0, tau, .90, 40))), CHINA[1]); f.stroke(K(*el(math.pi, tau, .97)), GOLD[2], .9, None, 60)
    z_ = min(1, h / 24.); wm = p['warm']; top = -TOP - h; body = np.zeros((H, W), bool) if h < 1 else f.form(T((-25, -TOP + 1), (-27.4, -TOP - h * .34), (-24, -TOP - h * .72), (-22, top + 2), (-27, top + 1.6 - 2 * z_), (-31 * z_ - 27 * (1 - z_), top + 3 * z_, 1), (-28, top - 6.6 * z_), (-18, top - 9.4 * z_), (-7, top - 4.6 * z_), (3, top - .6), (13, top - 1.4), (22, -TOP - h * .84), (27.6, -TOP - h * .56), (27, -TOP - h * .30), (25.4, -TOP + 1), (12, -TOP + 7.4), (-12, -TOP + 7.4)), TEA, 11, -.06 * wm - .12 * (1 - wm), .16); lt = K((0, -TOP))[0]
    f.ink(body & (relief(body, 11) > .62) & (noise(X * .24, Y * .24 + 1.4 * math.sin(tau * p['t']), 5) > .60), TEA, .88 if wm > .4 else .6, .3)
    for k in range(6):                                             # it boils
        a, b, z = -20 + (k * 17.3) % 42, (k * .37 + p['t'] * (1 + k % 2)) % 1, 1.3 + .5 * (k % 3)
        if wm > .35 and h > 12: q = T((a * (1 - .3 * b), -TOP - 2 - (h - 7) * b))[0]; e = np.hypot(X - q[0], Y - q[1]); f.flat((e < z) & body, TEA[4]); f.flat((e < z * .45) & body, TEA[2]); f.flat((np.hypot(X - q[0] + z * .4, Y - q[1] + z * .4) < .7) & body, TEA[5])
    f.stroke(T((-21, -TOP - h * .62), (-15, -TOP - h * .90), (-6, top + 1.6)), TEA[5], .9, body)
    # its face: it is not made to have one, and it is making it out of rage
    ey, j, o, br = -TOP - h * .60, p['jaw'], p['eyes'], p['brow']
    if h > 9:
        w = 13.5; my = -TOP - h * .30; dn = 3 + 11 * j; up = [(-3 - w, my + 1.6), (-3 - w * .5, my - 1.6), (-3, my - .6), (-3 + w * .5, my - 1.8), (-3 + w, my + 1.)]; lo_ = [(-3 + w * .84, my + dn * .7), (-3 + w * .3, my + dn), (-3 - w * .4, my + dn), (-3 - w * .88, my + dn * .7)]; mm = ring(T(*up, *lo_)) & body; f.flat(mm, THROAT[0]); f.flat(mm & (Y > T((0, my + dn * .62))[0][1]), THROAT[1])
        for k in range(5):                                         # lumps of sugar
            if k == 3: continue
            a = -3 - w + 2.6 + k * 5.1; q = T((a, my - .4 + (1.2 if k in (0, 4) else 0)), (a + 4.4, my - .4), (a + 4.4, my + min(4.4, dn * .55)), (a, my + min(4.4, dn * .55))); f.slab(q, SUGAR, .84 - .05 * k, .2, .25, line=THROAT[0])
        if j > .3:
            for k in range(3): a = -3 - w * .62 + k * 5.6; q = T((a, my + dn - 3.4), (a + 4.4, my + dn - 3.6), (a + 4.4, my + dn + .4), (a, my + dn + .4)); f.slab(q, SUGAR, .66 - .05 * k, .2, .2, line=THROAT[0])
        for x, wd, k in ((-12.5, 6., 1), (6.6, 6.8, -1)):
            q = T((x, ey))[0]; s = (np.hypot((X - q[0]) / (wd + 1.4), (Y - q[1]) / 5.6) < 1) & body; f.flat(s, TEA[0]); f.eye(q[0], q[1], wd, 4.7, HOT, o, (.46 * br * k) + r, THROAT[0], look=p['look'], cut=body, k=1.15 if wm > .4 else .55); pu = (np.abs(X - q[0] - p['look'][0]) < 1.) & (np.abs(Y - q[1] - p['look'][1]) < 2.4 * min(1, o)) & body
            if o > .25: f.flat(pu, THROAT[0])
            f.form(T((x - 7.4, ey - 4.6 - 1.6 * br * k), (x, ey - 7.4), (x + 7.4, ey - 4.6 + 1.6 * br * k), (x + 6.4, ey - 2.2 + 2.6 * br * k), (x, ey - 4.2), (x - 6.4, ey - 2.2 - 2.6 * br * k)), TEA, 2, .16)
    # its hat: a slice of lemon
    hx_, hy_, hr = p['hat']; q = T((6 + hx_, top - 1.6 + hy_))[0]; g = hr + r; q = (q[0], min(GROUND - 3, q[1])); c, s = math.cos(g), math.sin(g); u, v = (X - q[0]) * c + (Y - q[1]) * s, -(X - q[0]) * s + (Y - q[1]) * c
    f.part(np.hypot(u / 12.4, (v - 2.2) / 5.) < 1, LEMON, .28); d = np.hypot(u / 12.4, v / 5.); m = d < 1; f.part(m, LEMON, np.full((H, W), .60)); f.flat(m & (d < .84), LEMON[3]); an = (np.arctan2(v / 5., u / 12.4) * 8 / tau) % 1; f.flat(m & (d < .74) & (d > .12) & (an > .14) & (an < .86), LEMON[2]); f.flat(m & (d < .66) & (d > .5) & (an > .3) & (an < .6), LEMON[3])
    # the cup itself, in front of what it holds
    rim = el(math.pi, 0, 1., 24); side = [(30, -TOP), (30.6, -TOP + 5), (28.4, -30), (22.6, -18), (14.4, -11), (12.6, -8.4), (15, -5.6), (15, -4)]; foot = [(15 * math.cos(z), -4.2 + 2.6 * math.sin(z)) for z in np.linspace(.1, math.pi - .1, 9)]; sd = [tuple(z) for z in curve(side, np.linspace(0, 1, 26))]; P = K(*rim, *sd, *foot, *[(-x, y) for x, y in sd[::-1]]); cup = poly(P); q0, q1 = K((-30, -28))[0], K((30, -28))[0]; ax = ((X - q0[0]) * (q1[0] - q0[0]) + (Y - q0[1]) * (q1[1] - q0[1])) / 3600.
    f.part(cup, CHINA, .30 + .52 * relief(cup, 13) + .30 * np.exp(-((ax - .27) / .10) ** 2) - .26 * np.clip(ax - .62, 0, 1) - .05); f.flat(cup & (np.abs(ax - .235) < .022) & (np.sin((Y - q0[1]) * .22) > -.35), CHINA[4])
    wid = lambda y: float(np.interp(-y, [z[1] * -1 for z in sd[::-1]], [z[0] for z in sd[::-1]])); on = lambda a, y: (math.sin(a) * wid(y), y + RY * math.cos(a) * wid(y) / 30. * .92)                              # a point painted on its belly
    f.stroke(K(*[on(a, -39.5) for a in np.linspace(-1.5, 1.5, 19)]), COBALT[1], 1., cup, 60); f.stroke(K(*[on(a, -37.4) for a in np.linspace(-1.5, 1.5, 19)]), COBALT[2], .5, cup, 60)
    for a in np.linspace(-1.3, 1.3, 11): q = K(on(a, -35.6))[0]; f.flat(cup & (np.abs(X - q[0]) < 1.) & (np.abs(Y - q[1]) < 1.), COBALT[1])
    for a, y, z in ((-.92, -26, .8), (-.02, -26.6, 1.), (.88, -26, .8)):                                                # three roses, by hand
        o_ = on(a, y); n = math.cos(a) * .35 + .65
        for b, l in ((-.5, 9.6), (.5, 9.6), (2.65, 9.6), (3.63, 9.6)): L_ = K((o_[0] + math.cos(b) * 4 * n * z, o_[1] + math.sin(b) * 4 * z), (o_[0] + math.cos(b) * l * n * z, o_[1] + math.sin(b) * l * z * .8 + 1.4)); f.stroke(L_, COBALT[2], 1., cup)
        q = K(o_)[0]; e = np.hypot((X - q[0]) / n, Y - q[1]); w = np.arctan2(Y - q[1], (X - q[0]) / n); f.flat(cup & (e < 4.7 * z + .8 * np.sin(w * 5)), COBALT[1]); f.flat(cup & (e < 3.2 * z) & (e > 1.9 * z) & ((w * 5 / tau) % 1 < .6), COBALT[2]); f.flat(cup & (e < 1.3 * z), GOLD[2])
    for a in np.linspace(-1.2, 1.2, 9): y = -13.6; q = on(a, y); f.stroke(K(q, (q[0] * 1.32, q[1] - 5)), COBALT[2], .5, cup)
    f.stroke(K((-13.6, -7.4), (0, -5.4), (13.6, -7.4)), GOLD[2], .9, cup); f.stroke(K(*[(x, y + .9) for x, y in rim]), GOLD[2], 1.2, None, 70); f.stroke(K(*[(x, y + .4) for x, y in rim[2:13]]), GOLD[3], .8, None, 50); f.stroke(K((25.4, -40), (22, -36), (23.4, -32), (18.8, -28.4), (19.6, -24.4)), GOLD[2], .7, cup, 40); f.stroke(K((23.4, -32), (26.4, -30)), GOLD[2], .6, cup)      # it was broken once, and mended with gold
    # what boils over
    for x, l, z in ((-17, 8, 2.1), (-10.6, 4.4, 1.7), (13, 10, 2.2)):
        if h > 14: y = -TOP + RY * math.sqrt(max(0, 1 - (x / RX) ** 2)); f.limb(K((x, y - 2.4), (x + .2, y + l * .5), (x, y + l)), (z * 1.3, z * .8, z * 1.15), TEA, .14, n=16); f.flat(np.hypot(X - K((x - .6, y + l - .6))[0][0], Y - K((x - .6, y + l - .6))[0][1]) < .8, TEA[5])
    # the label of the bag
    q = K((21.6, -TOP + 6.8))[0]; g = p['tag'] + .06; J = about(q, g); L_ = [J((q[0] + a, q[1] + b)) for a, b in ((0, -1.4), (.8, 4), (.2, 9))]; f.stroke(L_, SUGAR[2], .6, None, 14); f.slab([J((q[0] + a, q[1] + b)) for a, b in ((-4, 9), (4.4, 9), (4.4, 18.6), (-4, 18.6))], TAG, .9, 0, .1, line=CHINA[0]); f.slab([J((q[0] + a, q[1] + b)) for a, b in ((-2.6, 10.6), (3, 10.6), (3, 15), (-2.6, 15))], TAG, .5, line=TAG[2]); f.flat(np.hypot(X - J((q[0] + .2, q[1] + 12.6))[0], Y - J((q[0] + .2, q[1] + 12.6))[1]) < 1.1, TAG[2])
    # the arm that it has made for itself, and the spoon
    if p['spoon']:
        a = T((-23, -TOP - h * .16))[0]; e, b = F(p['elb'])[0], F(p['hand'])[0]; g = p['sp']; S = lambda u, v: (b[0] + math.cos(g) * u - math.sin(g) * v, b[1] + math.sin(g) * u + math.cos(g) * v)
        f.limb([S(-9, 0), S(0, 0), S(12, 0), S(23, 0)], (1.9, 1.45, 1.45, 1.8), SPOON, .12, n=26); f.orb(*S(-9.4, 0), 2.5, 2.5, SPOON, .1); bw = f.form([S(22, -2), S(25, -5.4), (S(31, -6.6)), S(37.4, -4.4), S(39.4, 0), S(37.4, 4.4), S(31, 6.6), S(25, 5.4), S(22, 2)], SPOON, 4, .10); f.form([S(26, -2.4), S(31, -4.2), S(36, -2.2), S(36, 2.2), S(31, 4.2), S(26, 2.4)], SPOON, 3, -.26, line=SPOON[1]); f.stroke([S(27, 4.8), S(34, 5)], SPOON[3], .6, bw)
        if not p['noarm']:
            f.limb([a, e, ((e[0] + b[0]) / 2, (e[1] + b[1]) / 2), b], (6., 5., 4.2, 4.6), TEA, .04, n=34); f.orb(b[0], b[1], 5.2, 4.8, TEA, .12)
            for k in (-1, 0, 1): z = S(k * 3., 0); f.limb([(z[0] - math.sin(g) * -4.6, z[1] + math.cos(g) * -4.6), (z[0] - math.sin(g) * 1, z[1] + math.cos(g) * 1), (z[0] - math.sin(g) * 3.4, z[1] + math.cos(g) * 3.4)], (1.7, 1.6, 1.2), TEA, .16, n=12)
    for x, y, z in p['drops']: x, y = CX + x, min(GROUND - z * .5, GROUND + y); f.orb(x, y, z, z, TEA, .18); f.flat(np.hypot(X - x + z * .3, Y - y + z * .3) < .8, TEA[5])
    if p['front']: saucer()
    f.p = p; return f
GLINT = ramp('3a5ab8', '8cb8f0', 'dff0ff', 'ffffff')
def vapour(t, k=1., n=3):                                          # what comes off it: three puffs, one after the other, and the loop closes
    L = []
    for j in range(n): q = (t + j / n) % 1; z = math.sin(math.pi * q) ** .6 * k; L += [(24 + 9 * q + 5 * math.sin(q * 6 + j), -76 - 27 * q, 5.4 * z), (28 + 11 * q + 4 * math.sin(q * 6 + j + 1), -71 - 27 * q, 4. * z)]
    return tuple(L)
def idle(i):
    t, b, l, l2, l3 = sway(i); z = (i in range(13, 19)) * (1 if i % 2 else -1)                                       # it comes to the boil and the whole cup rattles on its plate
    return figure(t=t, h=33 + .9 * b + (1.6 if z else 0), dl=1.5 * l2, r=.028 * z, y=.6 * (z > 0), jaw=.5 + .10 * l + (.28 if z else 0), brow=1. + (.3 if z else 0), eyes={5: .45, 6: .08, 7: .5}.get(i, .85 + (.15 if z else 0)), look=(-1.4 + (1.6 if 8 <= i <= 11 else 0), .4), hand=(-45 + .8 * l2, -45 - 1.2 * l), elb=(-39 + .6 * l, -57 - .9 * b), sp=-1.92 + .07 * l3, hat=(0., -.2 * b - (1.4 if z > 0 else 0), -.16 + .04 * l3), tag=.10 * l3 + .05 * z, puffs=vapour(t))
AT = steps(BASE, None, dict(x=4, r=.06, dl=4, hand=(-40., -76.), elb=(-43., -61.), sp=-1.25, jaw=.3, eyes=.7, brow=1.2, tag=-.1, puffs=vapour(.1), t=.1), dict(x=9, r=.13, dl=7, h=35, hand=(-23., -97.), elb=(-44., -76.), sp=-.62, jaw=.2, brow=1.4, tag=-.25, t=.2, puffs=vapour(.2), hat=(2., 1., -.02)), dict(x=13, r=.20, dl=9, h=36, hand=(-15., -103.), elb=(-43., -84.), sp=.05, jaw=.35, eyes=1., brow=1.6, tag=-.35, t=.3, puffs=vapour(.3)), dict(x=-26, y=15, r=-.20, dl=-3, h=38, hand=(-63., -82.), elb=(-54., -68.), sp=-2.2, jaw=.9, eyes=1.05, look=(-2., 1.), tag=.7, hat=(6., -7., .1), t=.4, puffs=(), drops=((2, -98, 2.2), (14, -88, 1.7))),
    dict(x=-42, y=0, r=-.34, dl=-9, h=33, hand=(-62., -33.), elb=(-50., -52.), sp=2.78, jaw=1.1, look=(-2.2, 1.6), tag=.4, hat=(4., -3., -.3), t=.5, drops=((-112, -58, 2.6), (-94, -66, 2.2), (-128, -46, 2.), (-78, -78, 1.8))), dict(x=-41, r=-.28, dl=-6, hand=(-62., -31.), sp=2.70, jaw=.7, eyes=.85, tag=.1, hat=(2., 0., -.2), t=.6, drops=((-122, -40, 2.6), (-90, -48, 2.2), (-140, -26, 2.), (-72, -60, 1.8))), dict(x=-27, y=7, r=.03, dl=5, hand=(-52., -52.), elb=(-43., -61.), sp=-2.75, jaw=.3, tag=-.3, hat=(0., -1., -.1), look=(-1.4, .4), t=.72, drops=((-130, -8, 2.4), (-86, -14, 2.))), dict(x=-11, y=0, r=.05, dl=4, h=32, hand=(-47., -48.), elb=(-41., -59.), sp=-2.15, jaw=.4, brow=1.1, tag=.2, t=.84, drops=((-130, -1, 2.2), (-86, -1, 1.8)), puffs=vapour(.8, .6)), dict(x=-2, r=-.015, dl=-1.5, h=33, hand=(-45., -46.), elb=(-39., -57.), sp=-1.95, jaw=.5, brow=1., eyes=.85, tag=-.05, hat=BASE['hat'], t=.94, drops=(), puffs=vapour(.93)))
def behind(f, draw): own, was = f.light.copy(), f.lit.copy(); draw(); f.light[f.solid] = own[f.solid]; f.lit = np.where(f.solid, was, f.lit)
def attack(i):
    f = idle(0) if i == 0 else figure(**AT[i])
    if i == 2: behind(f, lambda: sweep(f, CX - 10, GROUND - 92, 44, 2.9, 5.7, 9, .8, HOT, .5))
    if i == 3: behind(f, lambda: (sweep(f, CX + 2, GROUND - 98, 50, .4, 3.4, 9, .7, HOT, .42), sweep(f, CX + 2, GROUND - 98, 42, 3.3, 6.2, 8, .85, HOT, .42)))
    if i == 4: behind(f, lambda: sweep(f, CX - 40, GROUND - 58, 92, 5.6, 4.0, 15, .85, HOT))
    if i == 5: behind(f, lambda: (sweep(f, CX - 52, GROUND - 40, 88, 4.5, 3.4, 12, .7, HOT), f.glow(blast(CX - 140, GROUND - 16, 23, 1.1, 4, .95), HOT))); dust(f, CX - 126, GROUND - 1, 7, 24, .9, 3, STEAM)
    if i == 6: dust(f, CX - 128, GROUND - 4, 8, 28, 1., 3, STEAM, .9)
    f.air &= Y < GROUND + 1; f.lit &= Y < GROUND + 1; return f
CT = steps(BASE, None, dict(h=30, brow=.3, eyes=.6, look=(-1., 2.6), jaw=.1, hand=(-44., -30.), elb=(-42., -47.), sp=-2.1, t=.1), dict(y=15, h=36, plate=(-7., -3., 39., 9., -.10), hand=(-46., -22.), elb=(-45., -44.), eyes=.9, sp=-1.7, dl=1, tag=.4, hat=(0., -4., -.1), t=.2), dict(y=17, plate=(-34., -24., 34., 23., -.35), front=1, hand=(-42., -34.), elb=(-41., -50.), sp=-1.35, tag=.5, t=.3), dict(y=-2, r=-.05, h=29, dl=-2, plate=(-46., -45., 25., 34., 0.), hand=(-40., -44.), elb=(-34., -55.), sp=-1.25, eyes=1., brow=1.1, look=(-2., .4), jaw=.05, tag=-.3, hat=(0., 0., -.2), t=.4),
    dict(h=32, r=0., dl=0, eyes=.5, brow=.2, plate=(-46., -46., 25., 34.4, .04), tag=.1, t=.5), dict(eyes=.42, brow=0., h=33, plate=(-46., -46.6, 25., 34.4, 0.), look=(-1.6, .4), t=.6), dict(eyes=.45, plate=(-46., -46., 25., 34.4, -.03), h=32.4, t=.7), dict(eyes=.6, brow=.4, plate=(-46., -45., 25., 34.2, 0.), h=33, t=.78), dict(y=13, front=1, plate=(-30., -20., 34., 21., -.3), hand=(-43., -32.), elb=(-42., -49.), sp=-1.5, h=35, eyes=.9, brow=.7, hat=(0., -4., -.1), tag=.4, t=.86), dict(y=1, front=0, plate=BASE['plate'], h=31, hand=(-45., -42.), elb=(-40., -55.), sp=-1.85, eyes=.7, brow=1., jaw=.4, look=(-1.4, .4), hat=BASE['hat'], tag=-.1, t=.95), None)
def cast(i):
    if i in (0, 11): return idle(0)
    p = dict(CT[i]); p['puffs'] = vapour(p['t'], .8); f = figure(**p); keep = ~f.solid
    if i == 4:                                                     # clink
        x, y = CX - 72, GROUND - 58
        for a, l in ((0, 24), (1.57, 24), (.785, 13), (2.356, 13)): u, v = (X - x) * math.cos(a) + (Y - y) * math.sin(a), -(X - x) * math.sin(a) + (Y - y) * math.cos(a); f.glow(np.where(np.abs(v) < 2.6 * np.clip(1 - np.abs(u) / l, 0, 1), 1.05 - np.abs(u) / l * .8, 0), GLINT)
    if 5 <= i <= 8:
        k = i - 5; w = -30 + 24 * k; q = (X - CX + 46) + (Y - GROUND + 46) * .5; m = f.solid & (np.abs(q - w) < 3) & (np.hypot((X - CX + 46) / 23, (Y - GROUND + 46) / 32) < 1); f.flat(m, CHINA[4])
        for n in range(5): a = 2.1 + n * .52; r = 1.5 + 2.6 * abs(math.sin(i * 1.4 + n)); x, y = CX - 46 + math.cos(a) * 35, GROUND - 46 - math.sin(a) * 46 + 4; f.glow(((np.abs(X - .5 - round(x)) < .6) & (np.abs(Y - .5 - round(y)) < r) | (np.abs(Y - .5 - round(y)) < .6) & (np.abs(X - .5 - round(x)) < r)) * .9 * keep, GLINT)
    return f
HT = steps(BASE, dict(x=6, r=.18, dl=-9, h=35, eyes=1.2, brow=-.7, jaw=1.1, look=(.6, -1.), hand=(-60., -62.), elb=(-46., -64.), sp=-2.6, hat=(-3., -13., -.7), tag=.7, drops=((-34, -92, 2.4), (-46, -80, 2.)), t=.1), dict(x=12, r=.27, dl=-13, hand=(-62., -70.), elb=(-46., -68.), sp=-2.9, hat=(0., -21., .4), tag=.9, drops=((-48, -98, 2.4), (-62, -76, 2.), (-36, -106, 1.6)), t=.2), dict(x=11, r=-.04, dl=9, h=31, eyes=.4, brow=.2, jaw=.4, hand=(-48., -52.), elb=(-41., -60.), sp=-2.2, hat=(2., -9., .2), tag=-.5, drops=((-60, -64, 2.4), (-78, -36, 2.)), t=.35), dict(x=7, r=.03, dl=-5, h=34, eyes=.8, brow=1.3, hat=(0., 0., -.2), tag=.3, look=(-1.8, .4), drops=((-64, -14, 2.2), (-86, -1, 1.8)), t=.5, puffs=vapour(.5, .7)), dict(x=3, r=-.01, dl=3, h=33, hand=(-46., -47.), elb=(-39., -57.), sp=-2., tag=-.15, drops=(), jaw=.6, t=.7, puffs=vapour(.7)), dict(x=1, r=0., dl=-1, hand=(-45., -45.), sp=-1.92, hat=BASE['hat'], jaw=.5, brow=1.1, eyes=.85, tag=.05, t=.86, puffs=vapour(.86)), None)
def hurt(i): return idle(0) if i == 6 else figure(**HT[i])
DT = steps(BASE, dict(HT[0]), dict(HT[1]), dict(x=9, r=0., dl=4, h=32, eyes=1., brow=-.6, jaw=.5, look=(0., 2.), hand=(-46., -46.), elb=(-39., -57.), sp=-2., hat=(0., 0., -.1), tag=-.3, drops=(), puffs=vapour(.4, .6), warm=.8, t=.3), dict(x=8, dl=-2, h=28, warm=.55, eyes=.8, brow=-1., jaw=.3, puffs=vapour(.6, .3), look=(0., -2.4), tag=.15, t=.4), dict(h=24, dl=1, warm=.35, eyes=.6, jaw=.2, puffs=(), look=(-1.4, .6), hand=(-45., -39.), elb=(-39., -51.), sp=-2.3, tag=-.08, t=.45), dict(h=20, dl=0, warm=.15, eyes=.42, jaw=.12, hand=(-44., -31.), elb=(-38., -47.), sp=-2.8, t=.5), dict(h=15.5, warm=0., eyes=.22, jaw=.06, hand=(-43., -20.), elb=(-37., -41.), sp=-3.3, hat=(1., 0., -.1), t=.5), dict(h=8, eyes=0., noarm=1, hand=(-46., -2.4), sp=-3.14, r=-.06, hat=(2., 0., -.05), tag=.1), dict(r=-.42, x=6, h=5, dl=-3, hat=(-10., 0., -.2), tag=.6, hand=(-50., -2.4)), dict(r=-1.12, x=2, h=0, hat=(-24., 10., -1.2), tag=.9, pool=.66, plate=(14., -4.6, 40., 7.6, 0.), hand=(-72., -2.4)), dict(pool=1.08, hat=(-50., 0., 1.12), tag=1.12, hand=(-78., -2.4)), dict(pool=1.2), dict(pool=1.26))
def death(i):
    f = figure(**DT[min(i, len(DT) - 1)])
    if i == 9: dust(f, CX - 30, GROUND - 2, 8, 42, .9, 4, STEAM); f.air &= Y < GROUND + 1
    f.gone = {11: .10, 12: .27, 13: .47, 14: .68, 15: .90, 16: 9}.get(i, 0); return f
CLIPS = dict(idle=(idle, 24), attack=(attack, 10), cast=(cast, 12), hurt=(hurt, 7), death=(death, 17)); STRIKES = dict(attack=[5]); VOICE, LIGHT, BITS = 'cinderling', HOT, CHINA
