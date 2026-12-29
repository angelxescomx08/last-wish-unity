"""Medusa Farolera: she found a street lamp at the bottom and moved in. Now she takes her work very seriously."""
import kit; CANVAS = (280, 160, 172, 138); kit.canvas(*CANVAS)
from kit import *
VERD = ramp('06181e', '123a3e', '286660', '52988a', '92caa6', 'daf2cc'); BRASS = ramp('38180e', '8a4e1c', 'd4983a', 'ffe08a'); JELLY = ramp('3a0e30', '78224e', 'c04668', 'f08682', 'ffc4a6', 'fff0da'); ARM = ramp('1e0a34', '461a5e', '7e3682', 'c066a2', 'f4b0c4'); GLASS = ramp('1c0e1c', '3c1c26', '6a3228'); LAMP = ramp('6a2408', 'c86414', 'ffab38', 'ffe48c', 'fffbe6')
PALETTE = VERD + BRASS + JELLY + ARM + GLASS
#  o: the middle of the foot of the lamp; tilt; pulse: how the skirt beats (-1 shut, 1 open); to: where the tentacles stream (angle, 90 is straight down); wav, t: their wave; cu: how the tips curl; ln: how long; lit: her light; ey, look; mouth; wrap: the ones in front hold the lamp; broken: the glass; loose: the light that leaves
BASE = dict(o=(-4., -43.), tilt=-.10, pulse=.2, to=62., wav=.38, t=0., cu=.7, ln=.92, lit=.85, ey=.9, look=(-.6, .15), mouth=.1, brow=0., wrap=0., broken=0., spill=0., fan=1.)
#  every tentacle: where it is born, how long, how thick, its own turn, its place in the wave
THIN = ((-14, 30, 1.9, .30, .0), (-9, 45, 2.1, .10, .37), (-3, 40, 1.9, -.12, .71), (4, 52, 2.2, .06, .15), (9, 38, 2., -.24, .55), (14, 46, 2., -.42, .86))
def figure(**kw):
    p = dict(BASE); p.update(kw); f = Fig(); ox, oy = CX + p['o'][0], GROUND + p['o'][1]; a = p['tilt']; c, s = math.cos(a), math.sin(a); K = lambda *L: [(ox + q[0] * c - q[1] * s, oy + q[0] * s + q[1] * c) + tuple(q[2:]) for q in L]; pu = p['pulse']; lit = p['lit']; t = p['t']
    def path(x, L, own, ph, m=11):                                 # a tentacle walks from the skirt towards where the water takes it
        q = K((x * (1 + .16 * pu), 5))[0]; th = a + math.pi / 2 - x * .022 * p['fan']; end = math.radians(p['to']) + own * p['fan']; out = [q]
        for k in range(m):
            z = (k + .5) / m; g = th + (end - th) * ease(z * 1.25) + p['cu'] * z ** 3 * (1 if own > -.2 else -1) * 1.6 + p['wav'] * math.sin(tau * (t - z * .85 + ph)) * min(1, z * 2); q = (q[0] + math.cos(g) * L * p['ln'] / m, min(GROUND - 1.2, q[1] + math.sin(g) * L * p['ln'] / m)); out.append(q)
        return out
    def thin(T):
        x, L, w, own, ph = T; P = path(x, L, own, ph); f.limb(P, (w + .7, w, w * .8, w * .62, .7), ARM, .10 + .12 * (x < 0), lambda q, d: .16 * (np.sin(q * 34) > .5), n=70)
        for z, r in ((.42, 1.3), (.70, 1.5), (1., 2.1)):
            q = curve(P, z); f.flat(np.hypot(X - q[0], Y - q[1]) < r + .8, ARM[0]); f.flat(np.hypot(X - q[0], Y - q[1]) < r, BRASS[1])
            if lit > .1: f.glow(np.where(np.hypot(X - q[0], Y - q[1]) < r, (.5 + .5 * lit) * (1.1 - .35 * np.hypot(X - q[0], Y - q[1]) / r), 0), LAMP)
    def frill(x, L, w, own, ph):                                   # the two arms with ruffles
        P = path(x, L, own, ph, 9); z = np.linspace(0, 1, 34); C = curve(P, z); D = np.gradient(C, axis=0); l = np.hypot(*D.T) + 1e-6; N = np.stack([-D[:, 1], D[:, 0]], 1) / l[:, None]; W1 = w * (1 - .72 * z) * (1 + .34 * np.sin(z * 26 - tau * t)); W2 = w * (1 - .72 * z) * (1 + .34 * np.sin(z * 26 + 2 - tau * t)); O = [tuple(q) for q in C + N * W1[:, None]] + [tuple(q) for q in (C - N * W2[:, None])[::-1]]
        m = f.form(O, JELLY, 4, .06, soft=False); f.stroke([tuple(q) for q in C[1:-4:4]], JELLY[1], .9, m); [f.stroke([tuple(C[k]), tuple(C[k] + N[k] * W1[k] * .8)], JELLY[2], .5, m) for k in range(3, 28, 4)]
    if p['spill'] < .6: thin(THIN[1]); thin(THIN[4]); thin(THIN[2])
    if p['spill'] > .05:                                           # what was inside, now outside
        z = p['spill']; e = ox - 12; f.form([(e - 52 * z, GROUND + .5), (e - 43 * z, GROUND - 3.6), (e - 20 * z, GROUND - 7), (e + 8, GROUND - 6), (e + 38 * z, GROUND - 4.6), (e + 50 * z, GROUND + .5)], JELLY, 4, -.05); f.stroke([(e - 42 * z, GROUND - 2.2), (e - 30 * z, GROUND - 4)], JELLY[5], .6)
    frill(5, 34, 5.4, -.10, .3); frill(-6, 38, 5.8, .16, .05)
    if p['spill'] < .6: [thin(THIN[k]) for k in (5, 3, 0)] if not p['wrap'] else None
    # the skirt of jelly that comes out from under the lamp
    w, h = 21 + 4.6 * pu, 11.5 - 3. * pu; n = 6; sk = [(-15, -4), (-w * .86, .5)]
    for k in range(n): x0 = -w + 2 * w * k / n; b = h * (.55 + .45 * math.sin(math.pi * (k + .5) / n)); sk += [(x0 + .4, b * .52, 1), (x0 + w / n, b + 2.4 + .9 * math.sin(tau * (t + k * .17)))]
    sk += [(w, h * .30, 1), (w * .86, .5), (15, -4)]; m = f.form(K(*sk), JELLY, 6, .10 + .10 * lit)
    for k in range(1, n): x0 = -w + 2 * w * k / n; f.stroke(K((x0 * .72, -2), (x0 * .96, h * .5)), JELLY[1], .6, m)
    f.stroke(K((-w * .8, 1.6), (0, 3.2), (w * .8, 1.6)), JELLY[5], .7, m)
    # the lamp: a cage of old copper, wider above
    B, T, y0, y1 = 15., 22., -3., -31.; wall = lambda u, y: (u * (B + (T - B) * (y0 - y) / (y0 - y1)), y)
    pane = poly(K(wall(-1, y0), wall(-1, y1), wall(1, y1), wall(1, y0))); f.part(pane, GLASS, .5); q = K((-1, -15))[0]
    if lit > .02:
        u = (X - ox) * c + (Y - oy) * s; v = -(X - ox) * s + (Y - oy) * c; hot = lit * (1.12 - np.hypot(u / 25, (v + 15) / 21) * .80); hot = np.where(np.abs(u) > .62 * (B + (T - B) * (y0 - v) / (y0 - y1)), hot * .72, hot); f.glow(np.where(pane, np.clip(hot, .14, 1.2), 0), LAMP)
    # her, looking out
    j = p['mouth']; br = .4 * math.sin(tau * t)
    if p['spill'] < .5:
        KF = lambda *L: K(*[(q[0], q[1] - 2.6) for q in L])
        hd = f.form(KF((-11.6, -1), (-13, -8), (-12, -16 - br), (-6.6, -21.6 - br), (1, -23 - br), (8.4, -20.6 - br), (12.4, -14), (12.6, -6), (11.6, -1)), JELLY, 9, -.10 + .13 * lit) & pane
        f.stroke(KF((-9, -17.4 - br), (-5, -20.2 - br), (0, -21.2 - br)), JELLY[5], .9, hd); f.stroke(KF((10.6, -13), (11, -7)), JELLY[4], .6, hd)
        for x, y, r in ((6.6, -18.6, 1.3), (9.4, -15.6, .9), (3.4, -20.6, .9)): q = KF((x, y - br))[0]; f.flat((np.hypot(X - q[0], Y - q[1]) < r) & hd, JELLY[1])
        for e, r in ((-6.2, 3.9), (4., 4.7)):
            k = 1 if e > 0 else -1; q = KF((e, -11.6))[0]; op = p['ey']; b = p['brow']; E = (np.hypot((X - q[0]) / (r + .3), (Y - q[1]) / (r * 1.12)) < 1) & hd; f.flat(E, JELLY[0])
            if op > .12:
                f.eye(q[0], q[1], r * .96, r * 1.06, LAMP, op, 0, JELLY[0], look=(p['look'][0], p['look'][1]), cut=hd, k=1.1); g = KF((e + p['look'][0] * r * .42, -11.4 + p['look'][1] * r * .5))[0]; f.flat((np.hypot((X - g[0]) / (r * .40), (Y - g[1]) / (r * .54)) < min(1, op)) & E, JELLY[0]); g = KF((e + p['look'][0] * r * .42 - .9, -12.6 + p['look'][1] * r * .5))[0]; f.flat((np.abs(X - g[0]) < .6) & (np.abs(Y - g[1]) < .6) & E, JELLY[5])
                u, v = (X - q[0]) * c + (Y - q[1]) * s, -(X - q[0]) * s + (Y - q[1]) * c; ld = E & (v < -r * (.62 - .34 * b) + k * u * -.42 * (.5 + b)); f.ink(ld, JELLY, .46, .3); f.flat(grow(ld) & ~ld & E, JELLY[0]); f.lit &= ~ld        # her lids
            else: f.ink(E, JELLY, .44, .3); f.stroke(KF((e - r * .9, -11.4), (e, -9.4), (e + r * .9, -11.4)), JELLY[0], .8, hd)
            for z in (0, 1): f.stroke(KF((e + k * (r + .2), -13.4 + z * 1.8), (e + k * (r + 2.4), -15.4 + z * 2.4)), JELLY[0], .5, hd)          # and lashes
        q = KF((-2.2, -4.4))[0]
        if j > .25: f.flat((np.hypot((X - q[0]) / (1.6 + 1.5 * j), (Y - q[1]) / (.9 + 2.2 * j)) < 1) & hd, JELLY[0])
        else: f.stroke(KF((-5, -5), (-2.2, -3.8), (.8, -5.2)), JELLY[0], .8, hd)
        for x in (-10.4, 9.4): q = KF((x, -5.6))[0]; f.flat((np.hypot((X - q[0]) / 1.8, Y - q[1]) < 1.1) & hd, JELLY[4])
    if p['broken'] > .1: [f.stroke(K(*L), GLASS[0] if lit > .1 else VERD[4], .6, pane) for L in (((-4, -30), (-1, -22), (-6, -17), (0, -9)), ((-1, -22), (7, -20), (12, -25)), ((-6, -17), (-13, -14)), ((0, -9), (8, -5)))]
    [f.stroke(K((x - .1 * y, y), (x - 5 - .1 * y, y + 9)), LAMP[4] if lit > .3 else VERD[3], .6, pane) for x, y in ((14, -29), (10, -29))]            # a shine on the glass
    for u, wd, l in ((-.80, .8, .5), (.82, .8, .4), (-1, 1.8, .72), (1, 1.8, .42)): f.slab(K(*[(x + g * wd, y) for (x, y), g in ((wall(u, y0 + 1), -1), (wall(u, y1), -1), (wall(u, y1), 1), (wall(u, y0 + 1), 1))]), VERD, l, line=VERD[0])
    f.form(K((-17, -4.6), (-17.6, -1), (-13, .8), (0, 1.6), (13, .8), (17.6, -1), (17, -4.6), (0, -3)), VERD, 3, .1, .2); f.stroke(K((-16, -2.6), (0, -.8), (16, -2.6)), BRASS[2], .7)
    for x in (-17, 17): q = K((x, -2))[0]; f.orb(q[0], q[1], 2.4, 2.4, BRASS, .1)
    r_ = f.form(K((-27, -29, 1), (-24, -33.6), (-13, -37.4), (-8, -43, 1), (8, -43, 1), (13, -37.4), (24, -33.6), (27, -29, 1), (12, -30.6), (0, -31), (-12, -30.6)), VERD, 8, .06, .26, 3)
    for x0, x1 in ((-3, -9), (3, 9), (-6, -19), (6, 19)): f.stroke(K((x0, -42), ((x0 + x1) / 2 * .92, -37.4), (x1, -32)), VERD[1], .7, r_)
    f.stroke(K((-23, -33), (-13, -36.2), (-8, -41)), VERD[5], .6, r_); f.stroke(K((-25, -30.4), (0, -32.4), (25, -30.4)), BRASS[2], .8, r_)
    for x in (-26, -13, 0, 13, 26): q = K((x, -28 - .06 * abs(x) * .3))[0]; f.orb(q[0], q[1] + .6, 1.7, 2.1, BRASS, .16)
    f.form(K((-8.6, -42), (-9, -45), (-5, -49), (0, -50.4), (5, -49), (9, -45), (8.6, -42), (0, -41)), VERD, 4, .12); [f.flat(np.hypot(X - q[0], Y - q[1]) < 1., LAMP[2] if lit > .3 else VERD[0]) for q in K((-5, -45), (0, -45.4), (5, -45))]
    q = K((0, -54.2))[0]; f.part(np.abs(np.hypot(X - q[0], Y - q[1]) - 3.2) < 1.15, BRASS, .62 - .06 * (Y - q[1]))
    if p['spill'] > .3: z = p['spill']; e = ox - 12; f.form([(e - 46 * z, GROUND + .6), (e - 36 * z, GROUND - 2.4), (e - 24 * z, GROUND - 1.6), (e - 8, GROUND - 4.4), (e + 8 * z, GROUND - 2.4), (e + 26 * z, GROUND - 4), (e + 44 * z, GROUND + .6)], JELLY, 3, .10); f.stroke([(e + 18 * z, GROUND - 2), (e + 32 * z, GROUND - 2)], JELLY[5], .6)
    if p['wrap'] and p['spill'] < .6: [thin(THIN[k]) for k in (3, 5, 0)]
    low = Y > GROUND + 1; f.solid &= ~low; f.lit &= ~low; f.at = K; f.p = p; return f
def idle(i):
    t, b, l, l2, l3 = sway(i); beat = math.sin(tau * 2 * t); up = -math.cos(tau * 2 * t - 1.1)        # two beats of the skirt in every loop: up at once, down slowly
    return figure(o=(-4 + 1.2 * l2, -43 - 1.7 * up - .8 * b), tilt=-.10 + .05 * l2, pulse=.2 - .8 * beat, to=62 + 9 * l3 + 5 * up, wav=.38 + .08 * up, t=t, cu=.7 + .2 * l3, lit=.85 + .06 * math.sin(tau * 5 * t) - (.3 if i == 17 else 0), ey={8: .5, 9: .08, 10: .55}.get(i, .9), look=(-.6, .15) if not 14 <= i <= 19 else (.5, .5), mouth=.1 + .06 * b)
AT = steps(BASE, None, dict(o=(0, -45), tilt=-.24, pulse=-.6, to=40, wav=.3, t=.15, brow=.6, look=(-.7, 0), cu=.9), dict(o=(8, -49), tilt=-.50, pulse=-1., to=14, wav=.25, t=.3, brow=1., cu=1.2, mouth=.2), dict(o=(14, -53), tilt=-.74, pulse=-.8, to=-12, wav=.2, t=.45, cu=1., ey=1.05, mouth=.5, ln=.85, lit=1.), dict(o=(-10, -46), tilt=.25, pulse=.8, to=150, wav=.5, t=.55, cu=.5, mouth=.8, ln=1.12, fan=.8), dict(o=(-32, -50), tilt=.86, pulse=1., to=172, wav=.10, t=.62, cu=-.1, mouth=1., ln=1.32, fan=.65, lit=1.15), dict(o=(-31, -49), tilt=.78, pulse=.5, to=166, wav=.24, t=.72, mouth=.7, ln=1.2, cu=.3, fan=.8), dict(o=(-22, -46), tilt=.40, pulse=0., to=128, wav=.45, t=.84, mouth=.2, ln=1., cu=.7, fan=1., lit=.95, brow=.4), dict(o=(-11, -44), tilt=.05, pulse=-.4, to=94, wav=.45, t=.92, brow=.1, lit=.88, ey=.9, look=(-.6, .1)), dict(o=(-6, -43), tilt=-.07, pulse=0., to=72, wav=.4, t=.98, brow=0., ln=.94))
def attack(i):
    if i == 0: return idle(0)
    f = figure(**AT[i])
    if i == 4: [sweep(f, CX - 6, GROUND - 62, 58 + 7 * k, 1.1, 2.6, 3.2, .85, HEXED) for k in range(3)]
    if i in (5, 6):                                                # three stings, one after the other
        k = 1. if i == 5 else .6; hot = np.zeros((H, W))
        for n, (x, y, r) in enumerate(((-100, -66, 15), (-108, -42, 19), (-97, -20, 13))): d, e = np.abs(X - CX - x), np.abs(Y - GROUND - y); hot = np.maximum(hot, 1.25 * k * np.clip(1 - (np.sqrt(d / r) + np.sqrt(e / r)) * .92, 0, 1) ** .55); hot = np.maximum(hot, np.clip(1.3 - np.hypot(d, e) / (r * .34), 0, 1) * k)
        f.glow(hot * (~f.solid), HEXED); sparks(f, [(CX - 112, GROUND - 60, 1.2), (CX - 92, GROUND - 52, .9), (CX - 118, GROUND - 28, 1.2), (CX - 104, GROUND - 10, .9), (CX - 90, GROUND - 76, .9)], HEXED)
    return f
CT = steps(BASE, None, dict(o=(-3, -41), pulse=.9, to=86, lit=.6, ey=.6, t=.1, fan=1.4), dict(o=(-2, -42), pulse=.4, tilt=-.05, to=20, lit=.38, ey=.3, t=.2, cu=-1.6, fan=1.8, wav=.15, ln=.95, mouth=0.), dict(o=(-1, -46), pulse=-.6, tilt=0., to=-50, lit=.22, ey=.08, t=.3, cu=-1.3, fan=.6, wrap=1., wav=.12, ln=1.), dict(o=(-1, -50), to=-72, pulse=-1., lit=.55, t=.4, ln=1.06, cu=-1.1), dict(o=(-1, -52), lit=.9, t=.5, to=-78), dict(o=(-1, -53), lit=1.1, t=.6), dict(o=(-1, -52), lit=1., t=.7, to=-74), dict(o=(-1, -50), lit=.95, t=.8, to=-60, ey=.4, pulse=-.4), dict(o=(-2, -45), lit=1.1, ey=1.05, pulse=1., to=30, fan=1.6, cu=-.3, t=.86, ln=1., wav=.3, wrap=0., mouth=.6), dict(o=(-4, -42), tilt=-.08, lit=.95, ey=.95, pulse=.5, to=58, fan=1.15, cu=.5, t=.95, ln=.93, wav=.36, mouth=.2), None)
def cast(i):
    if i in (0, 11): return idle(0)
    f = figure(**CT[i])
    if 4 <= i <= 9:
        k = {4: .4, 5: .75, 6: 1., 7: .85, 8: .6, 9: .35}[i]; q = f.at((0, -16))[0]; d = np.hypot(X - q[0], Y - q[1]); a = np.arctan2(Y - q[1], X - q[0]); hot = np.zeros((H, W))
        for n in range(12): g = n * tau / 12 + i * .06; u = (X - q[0]) * math.cos(g) + (Y - q[1]) * math.sin(g); v = -(X - q[0]) * math.sin(g) + (Y - q[1]) * math.cos(g); r0, r1 = 42, 42 + (9 + 7 * (n % 2)) * k + 2; hot = np.maximum(hot, np.where((u > r0) & (u < r1), np.clip(1.1 - np.abs(v) / (1.9 * (1 - (u - r0) / (r1 - r0)) + .5), 0, 1) * (.35 + .5 * k), 0))
        hot = np.maximum(hot, np.clip(1 - np.abs(d - 37) / 2., 0, 1) * (.34 + .36 * k)); f.glow(hot * (~f.solid) * (Y < GROUND), LAMP)
    return f
HT = steps(BASE, dict(o=(8, -48), tilt=.42, pulse=1., to=128, wav=.6, t=.2, lit=.3, ey=.2, brow=-1., mouth=1., cu=1.2), dict(o=(18, -51), tilt=.64, pulse=.6, to=142, wav=.7, t=.35, lit=.15, ey=.1, mouth=1.1), dict(o=(14, -47), tilt=.18, pulse=-.4, to=100, wav=.6, t=.5, lit=.95, ey=1., mouth=.5, cu=.8), dict(o=(6, -44), tilt=-.24, pulse=-.8, to=54, wav=.5, t=.65, lit=.4, ey=.7, brow=.6, mouth=.2), dict(o=(0, -43), tilt=-.18, pulse=0., to=52, t=.8, wav=.42, lit=.95, ey=.85, brow=.8, mouth=.1), dict(o=(-3, -43), tilt=-.12, pulse=.2, to=60, t=.93, wav=.38, lit=.7, brow=.3, cu=.7), None)
def hurt(i): return idle(0) if i == 6 else figure(**HT[i])
DT = steps(BASE, dict(HT[0]), dict(HT[1]), dict(o=(12, -50), tilt=.2, pulse=-.6, to=96, wav=.7, t=.5, lit=1.15, ey=1.1, mouth=.9, cu=.8), dict(o=(8, -54), tilt=-.12, pulse=.6, to=70, wav=.5, t=.62, lit=.12, ey=.5, mouth=.4), dict(o=(5, -52), tilt=.10, pulse=-.2, to=84, wav=.4, t=.74, lit=.8, ey=.7, mouth=.3), dict(o=(3, -46), tilt=-.14, pulse=.4, to=96, wav=.3, t=.84, lit=.06, ey=.35, mouth=.2, ln=.8), dict(o=(0, -30), tilt=-.42, pulse=1., to=24, wav=.2, t=.9, lit=.35, ey=.2, ln=.72, cu=-.4), dict(o=(-2, -12), tilt=-.86, pulse=1., to=4, wav=.15, t=.95, lit=.0, ey=.08, broken=1., ln=.7, cu=.1), dict(o=(2, -9), tilt=-1.16, to=2, broken=1., wav=.1, spill=.45, t=1.), dict(o=(3, -10.6), tilt=-1.36, spill=.8), dict(o=(3, -11.4), tilt=-1.44, spill=1.))
def death(i):
    f = figure(**DT[min(i, len(DT) - 1)])
    if i in (7, 8): dust(f, CX - 12, GROUND - 1, 7, 28, .9 if i == 7 else .6, 5); [f.slab([(CX + x, GROUND + y), (CX + x + 3, GROUND + y - 2), (CX + x + 2, GROUND + y + 2.4)], LAMP[1:4], .9, line=GLASS[0]) for x, y in (((-52, -18), (-34, -34), (-10, -30), (20, -24)) if i == 7 else ((-60, -4), (-40, -8), (-4, -6), (30, -5)))]
    if i >= 8: z = i - 8; x, y = CX - 26 + 5 * math.sin(z * 1.1), GROUND - 28 - 6.5 * z; f.glow(np.clip(1.25 - np.hypot(X - x, (Y - y) / 1.15) / 3.6, 0, 1), LAMP); sparks(f, [(x + 4 * math.sin(z * 2.1), y + 9, .8), (x - 3, y + 16 + z % 2, .6)], LAMP)      # the light goes away by itself
    f.gone = {11: .10, 12: .27, 13: .47, 14: .68, 15: .90, 16: 9}.get(i, 0); return f
CLIPS = dict(idle=(idle, 24), attack=(attack, 10), cast=(cast, 12), hurt=(hurt, 7), death=(death, 17)); STRIKES = dict(attack=[5]); VOICE, LIGHT, BITS = 'jellyfish', LAMP, JELLY
