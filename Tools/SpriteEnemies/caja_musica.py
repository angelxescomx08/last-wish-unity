"""Caja de Música: the box dances on its points and grins with its comb; the ballerina turns and turns on top, and her head never stops looking at you."""
import kit; CANVAS = (272, 178, 160, 154); kit.canvas(*CANVAS)
from kit import *
ENAM = ramp('0c1f2e', '1a4a58', '358488', '74c2b0', 'c4f2dc'); GOLD = ramp('3a1c12', '8c561c', 'd0962e', 'f8d668', 'fff8c8'); SATIN = ramp('260a24', '561240', '94285a', 'd04e78', 'f58ea2'); TULLE = ramp('6e3458', 'c25e86', 'f198b0', 'ffd2d6', 'fff6f2'); PORC = ramp('57466a', 'a38ba0', 'dcc8c6', 'f8ece2', 'fffefa'); HAIR = ramp('120a1a', '2c1830', '52304a', '8a5a6c'); STEEL = ramp('1a1e30', '4a5670', '8e9eb2', 'd6e2e8', 'ffffff'); VOID = ramp('07060e', '180c1c', '34183a'); GLINT = ramp('4a2008', 'c87818', 'ffd044', 'fff6b8')
PALETTE = ENAM + GOLD + SATIN + TULLE + PORC + HAIR + STEEL + VOID
#  open: how far the grin opens; th: how far she has turned; r: her tilt; arm: 1 crowned over her head, 0 open, -1 hanging; leg: how high the free leg goes; lid: 1 raised, 0 shut; key: its turn; pin: the tooth that sounds; ft: the four points (near left, near right, far left, far right); up: how much of the spindle shows
BASE = dict(x=0., y=0., lean=0., sq=1., wide=1., open=1., th=.6, r=0., up=0., arm=1., leg=7., tutu=0., saw=0., lid=1., key=.5, pin=-9., roll=0., ft=((0., 0.), (0., 0.), (0., 0.), (0., 0.)), eyes=1., brow=0., head=0., doll=1.)
def figure(**kw):
    p = dict(BASE); p.update(kw); f = Fig(); at = bend(p['x'], p['y'], p['lean'], p['sq'], p['wide'], tall=80); o = p['open']; M = lambda q: (q[0], q[1] - o * min(1, max(0, (-q[1] - 23) / 8))) + tuple(q[2:]); P = lambda *L: [at(M(q)) for q in L]; fl = bend(p['x'])
    # four cabriole legs that end in satin points
    def leg(hx_, d, s, lo):
        a = P((hx_, -19))[0]; t = fl((hx_ + s * 3 + d[0], .4 + d[1])); k = (t[0] - a[0], t[1] - a[1]); q = lambda u, v: (a[0] + k[0] * v + s * u, a[1] + k[1] * v)
        f.limb([(a[0] - s * 2, a[1] - 3), q(3.6, .16), q(1.6, .42), q(-.6, .62)], (5., 4.6, 2.7, 2.1), ENAM, lo + .08, n=26); f.stroke([q(4.4, .02), q(4.4, .18), q(2.2, .42)], GOLD[3 if lo > -.1 else 1], .6); f.limb([q(-3, .52), q(2.4, .53)], (1.2, 1.2), GOLD, lo + .1, n=10)
        f.form([q(-3, .56), q(2.6, .56), q(2.8, .74), q(1.7, 1.), q(-1.8, 1.), q(-3.2, .76)], TULLE, 2.4, lo + .02); f.stroke([q(-2.8, .60), q(2.4, .72)], SATIN[2], .55); f.stroke([q(2.6, .60), q(-2.8, .72)], SATIN[2], .55)
    leg(-19, p['ft'][2], -1, -.24); leg(20, p['ft'][3], 1, -.24)
    # the lid: a shell lined with satin, the curtain of her theatre
    l = p['lid']
    if l > .25:
        S = lambda q: (q[0] * (1.06 - .06 * l) + 3, -46 - (q[1]) * l - (1 - l) * 3); fan = [(-29, 0), (-34, 14), (-31, 27), (-22, 36), (-11, 41.5), (0, 43), (11, 41.5), (22, 36), (31, 27), (34, 14), (29, 0)]
        rim = []
        for k in range(len(fan) - 1): a, b = fan[k], fan[k + 1]; m = ((a[0] + b[0]) / 2 * 1.10, (a[1] + b[1]) / 2 * 1.08 + .6); rim += [a, m]
        rim.append(fan[-1]); f.form(P(*[S((x * 1.06 + 1.4, y * 1.05)) for x, y in rim]), ENAM, 4, -.10); f.form(P(*[S(q) for q in rim]), GOLD, 3, .04); g = f.form(P(*[S((x * .90, y * .90)) for x, y in rim]), SATIN, 6, -.20)
        c = P(S((0, -2)))[0]; an = np.arctan2(c[1] - Y, X - c[0]); f.ink(g, SATIN, .30 + .26 * np.cos(an * 20) + .10 * (np.hypot(X - c[0], Y - c[1]) / 40) - .05 * (X > c[0]), .4)
        for k in range(1, 10): a = k * math.pi / 10; f.stroke(P(S((math.cos(a) * 6, math.sin(a) * 6)), S((math.cos(a) * 34, 1 + math.sin(a) * 37))), SATIN[0], .5, g)
        for k in range(1, 10): x, y = fan[k]; q = P(S((x * .985, y * .985)))[0]; f.orb(q[0], q[1], 1.5, 1.5, PORC, .1, line=GOLD[0])
    # the body of the box
    BOX = [(-33, -45), (-37, -36), (-35, -26), (-29, -17), (-22, -14.4), (-15, -16.4), (-8, -13.6), (0, -11.6), (8, -13.6), (15, -16.4), (22, -14.4), (29, -17), (35, -26), (37, -36), (33, -45)]; body = f.form(P(*BOX), ENAM, 10, .06, .10)
    f.stroke(P((-34, -22.6), (-28, -15.4), (-22, -13.2), (-15, -15), (-8, -12.4), (0, -10.4), (8, -12.4), (15, -15), (22, -13.2), (28, -15.4), (34, -22.6)), GOLD[2], 1.); f.stroke(P((-34, -24), (-28, -16.8), (-22, -14.6), (-15, -16.4), (-8, -13.8), (0, -11.8)), GOLD[4], .45)
    # its key, turning by itself on the flank
    kx, ky = P((36, -29))[0]; c, s = math.cos(p['key']), math.sin(p['key']); f.limb([(kx - 2, ky), (kx + 7, ky + .4)], (2., 1.6), GOLD, .05, n=12)
    for e in ((1, -1) if s > 0 else (-1, 1)):
        qy = ky + e * 6.2 * c; w = 4.6 * max(.34, abs(c)); m = np.hypot((X - kx - 9.6) / 4.6, (Y - qy) / w); n = (m < 1); f.part(n, GOLD, .56 - .2 * (Y - qy) / 5 - .14 * (X - kx - 9.6) / 5 + .1 * (e * s < 0)); f.flat(m < .36, VOID[1])
    f.orb(kx + 8, ky + .3, 2., 2., GOLD, .16)
    # the grin: a comb of steel below, the pinned cylinder behind it
    lip = [(-27.4, -38.4, 1), (-15, -36.4), (0, -35.8), (15, -36.4), (27.4, -38.4, 1), (24.6, -27), (14, -18.6), (0, -16.4), (-14, -18.6), (-24.6, -27)]; f.form(P(*[(x * 1.055, y - (.7 if y < -30 else -1.3)) for x, y, *z in lip]), GOLD, 2.4, .10); m = ring(P(*lip)); f.flat(m, VOID[0])
    a, b = P((-22, -30.4))[0], P((22, -30.4))[0]; q = (Y - (a[1] + b[1]) / 2 - 1.8 * ((X - (a[0] + b[0]) / 2) / 24) ** 2 * -1) / 3.7; cy = m & (np.abs(q) < 1); f.ink(cy, GOLD, .60 - .42 * (q + .35) ** 2 - .20 * (q > .3), .4)
    for j in range(5):
        for k in range(11): z = (j / 5 + p['roll'] + k * .137) % 1.; v = -math.cos(z * math.pi); u = -20.5 + k * 4.1; e = ((a[0] + b[0]) / 2 + u, (a[1] + b[1]) / 2 + v * 3.3 + 1.8 * (u / 24) ** 2 * -1); n = (np.abs(X - e[0]) < .7) & (np.abs(Y - e[1]) < .7) & cy; f.flat(n, GOLD[0] if v > -.2 else GOLD[4])
    for k in range(13):
        u = -24 + k * 4; r_ = abs(u) / 24.6; h = (8.2 - .22 * k) * (1 - .40 * r_ ** 2) + 3.6 * math.exp(-((k - p['pin']) / .8) ** 2); y0 = -15.8 - 11.6 * r_ ** 2.3; w = 1.6; A = P((u - w, y0 + 1.4), (u + w, y0 + 1.4)); g = poly([A[0], (A[0][0] + .3, A[0][1] - h), ((A[0][0] + A[1][0]) / 2, A[0][1] - h - 3.2), (A[1][0] - .3, A[1][1] - h), A[1]]) & m; f.part(g, STEEL, .92 - .03 * k - .3 * (X > (A[0][0] + A[1][0]) / 2 + .4), .2, line=VOID[1])
    # garlands of enamel at both sides of it, and the gilt of the rim
    for s in (-1, 1):
        q = P((s * 32.4, -33))[0]
        for j in range(5): f.orb(q[0] + 1.9 * math.cos(j * tau / 5), q[1] + 2. * math.sin(j * tau / 5), 1.4, 1.4, TULLE, .1, line=ENAM[1])
        f.flat(np.hypot(X - q[0], Y - q[1]) < 1., GOLD[3]); f.stroke(P((s * 32, -28.6), (s * 30.4, -23), (s * 26, -18.6)), GOLD[3], .55, body); f.stroke(P((s * 33, -37), (s * 32.8, -40)), GOLD[3], .55, body)
    a, b = P((-34, -46))[0], P((34, -46))[0]; cx, cy, rx = (a[0] + b[0]) / 2, (a[1] + b[1]) / 2, (b[0] - a[0]) / 2; tilt = math.atan2(b[1] - a[1], b[0] - a[0]); f.orb(cx, cy + 1.6, rx + .6, 6., GOLD, -.06, tilt); f.orb(cx, cy, rx, 5.4, GOLD, .22, tilt)
    st = ball(cx, cy + .2, rx - 3, 4.2, tilt)[0]; f.flat(st, SATIN[0]); f.ink(st & (Y > cy + .6), SATIN, .14 + .5 * np.exp(-((X - cx) / 7) ** 2), .5)
    for k in range(17): g = math.pi * (k + .5) / 17; q = (cx + (rx - .4) * math.cos(g), cy + 5.4 * math.sin(g) + math.tan(tilt) * (rx * math.cos(g))); f.flat((np.abs(X - q[0]) < .8) & (np.abs(Y - q[1]) < .8), GOLD[4 if k > 7 else 1])
    leg(-26, p['ft'][0], -1, .06); leg(27, p['ft'][1], 1, -.02)
    # she
    if p['doll'] > .05:
        z = p['doll']; T = about((0, -46), p['r']); D = lambda *L: P(*[T((x, -46 + (y - p['up']) * z)) for x, y in L]); th = p['th']; c, s = math.cos(th), math.sin(th); aw = p['arm']; tl = p['tutu']; lf = p['leg']
        f.limb(D((0, 1 + p['up']), (0, -5)), (1.5, 1.2), GOLD, .05, n=14)
        def arm(e, lo):
            x = c * e if aw <= .5 else e * (.80 + .2 * abs(c))
            if aw > .5: L = [(x * 3.6, -29.6), (x * 12, -32.4 - 5 * aw), (x * 13, -42 - 4 * aw), (x * 5.4 + e * .6, -50.4 - 2.6 * aw)]
            elif aw > -.4: L = [(x * 3.6, -29.6), (x * 9, -29.4 - 3 * aw), (x * 15, -30.4 - 6 * aw), (x * 20.5, -32 - 9 * aw)]
            else: L = [(x * 3.6, -29.6), (x * 6.4, -26), (x * 6 - 1, -20), (x * 5 - 2.4, -14.6)]
            f.limb(D(*L), (1.7, 1.5, 1.3, 1.5), PORC, lo, n=26)
        far = 1 if s < 0 else -1; arm(far, -.16)
        # the leg that does not dance, and the one that cuts
        f.limb(D((0, -18), (.2, -12), (0, -7), (0, -3.4)), (2.5, 2.1, 1.6, 1.2), PORC, -.04, n=24); f.limb(D((0, -7), (0, -2.6)), (1.7, 1.), TULLE, .02, n=12)
        k = math.cos(th + 2.6) if p['saw'] < .5 else -1; kl = 1 + .62 * max(0, p['saw'] - .5) * 2; L = [(0, -18.4), (k * 9, -19 - lf * .5), (k * 18 * kl, -18 - lf), (k * 27 * kl, -17 - lf * 1.4)]; f.limb(D(*L), (2.6, 2.4, 1.8, 1.), PORC, .02, n=30); f.limb(D((k * 19.4 * kl, -18 - lf * 1.06), (k * 27 * kl, -17 - lf * 1.4)), (2., .9), TULLE, .02, n=14)
        # the tutu: tulle on top, and round it the teeth of a circular saw
        def disc(R_, r2, y, n, turn): return [(math.cos(j * math.pi / n + turn) * (R_ if j % 2 == 0 else r2), y + math.sin(j * math.pi / n + turn) * (R_ if j % 2 == 0 else r2) * .32 + tl * math.cos(j * math.pi / n + turn) * R_ * .02) for j in range(2 * n)]
        g = 21 + 6 * p['saw']; m2 = poly(D(*disc(g, g - 6, -20, 10, th))); f.part(m2, STEEL, .66 - .010 * (X - D((0, -20))[0][0]) + .22 * p['saw']); m3 = poly(D(*disc(15.4, 13.8, -21.4, 13, th * .9))); f.part(m3, TULLE, .60 - .014 * (X - D((0, -20))[0][0]), line=TULLE[1]); q0 = D((0, -22))[0]
        for j in range(12): a = j * tau / 12 + th; f.stroke([(q0[0] + 5 * math.cos(a), q0[1] + 1 * math.sin(a)), (q0[0] + 13.6 * math.cos(a), q0[1] + .8 + 3.6 * math.sin(a))], TULLE[1], .45, m3)
        f.form(D((-3.2, -21), (-3.4, -25), (-4.6, -30), (-1.6, -31.4), (1.6, -31.4), (4.6, -30), (3.6, -25), (3.4, -21), (0, -20)), SATIN, 3, .16); f.stroke(D((-1.6, -29), (.4, -27), (-1.4, -25), (.4, -23)), GOLD[3], .5)
        f.limb(D((0, -30.6), (0, -34)), (1.7, 1.6), PORC, -.14, n=10); arm(-far, .06)
        # her head stays where it is, whatever the rest does
        T2 = about((0, -34), p['head']); E = lambda *L: D(*[T2(q) for q in L]); h = E((0, -41))[0]; ey = p['eyes']
        q = E((5.4, -51))[0]; f.orb(q[0], q[1], 4.4, 4., HAIR, .10); f.orb(h[0] + .8, h[1] - .8, 10., 9.8, HAIR, .04, p['head'])
        fm = f.form(E((-8.6, -43.4), (-8.8, -39), (-6.4, -34.8), (-2.2, -32.2), (2.8, -33.4), (6, -37.4), (6.4, -42), (3.6, -45.6), (-1, -45), (-5, -46.4)), PORC, 6, .14, line=HAIR[0])
        for x, w in ((-4.6, 2.5), (2., 2.7)):
            q = E((x, -40.2))[0]; f.flat(np.hypot((X - q[0]) / w, (Y - q[1]) / (3.2 * max(.22, ey))) < 1, VOID[0])
            if ey > .3: g = (np.abs(X - q[0] + .5) + np.abs(Y - q[1] - .2) < 1.7); f.glow(np.where(g & (np.abs(Y - q[1]) < 3 * ey), .5 + .4 * (np.abs(X - q[0] + .5) + np.abs(Y - q[1] - .2) < .8), 0), GLINT)
            b = p['brow'] * (1 if x < 0 else -1); f.stroke(E((x - w, -44.2 - b * .9), (x + w, -44.2 + b * .9)), HAIR[1], .55, fm)
        for x in (-6.8, 4.6): q = E((x, -36.4))[0]; f.flat((np.hypot((X - q[0]) / 1.8, (Y - q[1]) / 1.2) < 1) & fm, TULLE[2])
        q = E((-1.8, -35.2))[0]; f.flat((np.hypot((X - q[0]) / 1.5, (Y - q[1]) / (.9 + .8 * max(0, p['brow']))) < 1), SATIN[2]); f.stroke(E((6, -44), (4.4, -43), (5.2, -40.8), (3.8, -37.6), (4.6, -35.6)), PORC[0], .5, fm)
        f.stroke(E((-8, -47), (-2.4, -48.8), (4, -48)), GOLD[2], .8)
        for x, y in ((-6, 3.4), (1.8, 3.8), (-2.2, 6)): f.slab(E((x - 1.7, -47.6), (x, -48 - y), (x + 1.7, -47.6)), GOLD, .86)
    if l <= .25:                                                   # shut: the shell from outside, on top of whatever has not got in
        u = l / .25; hgt = 13 + 8 * u; S = [(-35, -45 - 8 * u), (-34, -49 - 8 * u), (-26, -46 - hgt * .8), (-13, -46 - hgt * 1.02), (0, -46 - hgt * 1.1), (13, -46 - hgt * 1.02), (26, -46 - hgt * .8), (34, -49), (35, -45), (18, -41.4), (0, -40.4 - 2 * u), (-18, -41.4 - 5 * u)]; m = f.form(P(*S), ENAM, 8, .06, .1); q = P((0, -36))[0]
        for k in range(1, 8): x = -35 + k * 8.75; f.stroke(P((x * .35, -46 - hgt * 1.05), (x * .8, -46 - hgt * .6), (x, -42 - 6 * u * (1 - k / 8))), ENAM[1], .6, m); f.stroke(P((x * .35 - 1, -46 - hgt * 1.02), (x * .8 - 1.2, -46 - hgt * .6), (x - 1.2, -43 - 6 * u * (1 - k / 8))), ENAM[4], .4, m)
        p['doll'] > .05 or (f.limb(P((-27, -43), (-33, -43.6), (-38.6, -40), (-42, -34)), (2.2, 2.2, 1.9, 1.7), PORC, .06, n=24), f.limb(P((-40, -37.6), (-42, -33), (-43.4, -28.6)), (2.2, 2., .9), TULLE, .04, n=16), f.stroke(P((-42.4, -37), (-38.6, -35.6)), SATIN[2], .6)); f.stroke(P((-34, -44.6 - 8 * u), (-18, -41.2 - 5 * u), (0, -40.2 - 2 * u), (18, -41.2), (34, -44.6)), GOLD[3], 1.1); q = P((0, -40 - 2 * u))[0]; f.orb(q[0], q[1], 3., 2.6, GOLD, .16)
    f.p = p; return f
def notes(f, L):                                                   # the song, always the same one: quavers behind her
    for x, y, k, kind in L:
        x, y = CX + x, GROUND + y; m = (np.hypot((X - x + (Y - y) * .4) / 2.5, (Y - y) / 1.8) < 1) | ((np.abs(X - x - 2) < .6) & (Y < y) & (Y > y - 9)) | ((np.abs(Y - y + 8.4 - (X - x - 2) * .7) < .9) & (X > x + 1.6) & (X < x + 5.4))
        if kind: m |= (np.hypot((X - x - 7.4 + (Y - y - 1.6) * .4) / 2.5, (Y - y - 1.6) / 1.8) < 1) | ((np.abs(X - x - 9.4) < .6) & (Y < y + 1.6) & (Y > y - 5)) | ((np.abs(Y - y + 8. - (X - x - 2) * .3) < 1.) & (X > x + 1.6) & (X < x + 10))
        f.glow(np.where(m & ~f.solid, k, 0), GLINT)
def step(q): return (1.6 * math.sin(tau * q), -2.6 * max(0, math.sin(tau * q)))      # pas de bourree: she never puts her heels down
def idle(i):
    t, b, l, l2, l3 = sway(i); a, b2 = step(3 * t), step(3 * t + .5); k = (i - 13) % 24
    f = figure(th=.6 + tau * t, sq=1 + .012 * b, y=.5 * abs(math.sin(tau * 3 * t)), lean=1.8 * l, open=1 + {13: 1.5, 14: 3., 15: 2.5, 16: 1.2}.get(i, .5 * l2 + .5), pin={12: 3, 13: 3, 14: 5, 15: 8, 16: 8}.get(i, -9), key=.5 + math.pi * t, roll=t, ft=(a, b2, b2, a), eyes={7: .5, 8: .1, 9: .55}.get(i, 1.), leg=7 + 1.4 * l2, tutu=1.2 * l3, r=.04 * l2, head=-.04 * l3)
    if 14 <= i < 23: notes(f, [(-46 - 1.1 * k + 2.4 * math.sin(k * .9), -40 - 5.4 * k, .9 - .07 * k, 0)])
    return f
Z = idle(0).p
AT = steps(Z, None, dict(sq=.93, wide=1.03, lean=5, th=.1, arm=.0, leg=5, r=.10, brow=.8, key=.9, ft=((0, 0),) * 4, open=.4), dict(sq=.87, wide=1.06, lean=10, th=-.7, r=.24, leg=3, brow=1.4, key=1.6, open=0., head=-.2, x=4), dict(sq=1.05, wide=.97, lean=12, x=9, y=4, th=1.2, r=.30, saw=.4, leg=6, key=2.4, open=4, ft=((-3, -9), (0, 0), (-2, -6), (0, 0)), head=-.3),
    dict(sq=1.08, wide=.96, lean=-10, x=-24, y=23, th=3.0, r=-.30, saw=.8, leg=9, open=9, key=3.6, pin=5, ft=((-17, -17), (18, -15), (-10, -21), (13, -20)), tutu=-3, head=.15, brow=1.6), dict(sq=.90, wide=1.07, lean=-17, x=-45, y=0, th=4.8, r=.20, saw=1., leg=3, open=12, key=5., ft=((-7, 0), (6, -5), (-4, 0), (4, 0)), tutu=2, head=-.22), dict(sq=.93, wide=1.05, x=-45, lean=-15, th=6.6, r=.30, leg=9, open=8, key=5.8, ft=((-6, 0), (3, 0), (-3, 0), (3, 0)), tutu=5, head=-.3), dict(sq=1.02, wide=1., lean=-5, x=-33, y=4, th=.9, r=-.22, saw=.3, leg=6, open=3, pin=-9, brow=.8, head=.1, ft=((-2, -6), (3, 0), (0, 0), (3, -5)), tutu=0), dict(sq=.98, x=-16, y=0, lean=4, th=1.0, r=.08, saw=0., open=1, arm=.2, brow=.3, head=0., ft=((3, 0), (0, -4), (2, -4), (0, 0))), dict(sq=1., x=-4, lean=1, y=1, th=.8, r=.02, arm=.8, leg=7, brow=0., ft=((0, -3), (0, 0), (0, 0), (0, -3))))
def attack(i):
    f = idle(0) if i == 0 else figure(**AT[i])
    if i in (4, 5, 6):                                             # the full turn: her edge goes round and takes whoever is near
        x, y = {4: (-40, -88), 5: (-54, -64), 6: (-54, -68)}[i]; k = {4: .6, 5: 1., 6: .5}[i]; e = np.hypot((X - CX - x) / {4: 36, 5: 63, 6: 68}[i], (Y - GROUND - y) / {4: 12, 5: 23, 6: 26}[i]); g = np.arctan2(Y - GROUND - y, X - CX - x); q = ((g + (.6 if i == 5 else 2.)) % tau) / tau; f.glow(np.where((e < 1) & (e > .84 - .20 * q) & (noise(e * 40, q * 5, 3) > .28), k * (.25 + .75 * q), 0) * ~f.solid, STEEL)
    if i == 5: f.glow(blast(CX - 113, GROUND - 66, 13, 1.1, 4) * ~f.solid, GLINT); sparks(f, [(CX - 113 + math.cos(j * .85 + 1) * (17 + 5 * (j % 3)), GROUND - 65 + math.sin(j * .85 + 1) * (15 + 5 * (j % 2)), 1.1) for j in range(8)], GLINT); dust(f, CX - 46, GROUND - 1, 7, 30, .8, 4)
    if i == 6: sparks(f, [(CX - 113 + math.cos(j * .85 + 1) * (24 + 6 * (j % 3)), GROUND - 63 + math.sin(j * .85 + 1) * 21, .8) for j in range(8)], GLINT); dust(f, CX - 46, GROUND - 2, 7, 34, .5, 4)
    return f
CT = steps(Z, None, dict(sq=.97, wide=1.02, arm=0., leg=4, th=.9, key=.9, open=.5, ft=((0, 0),) * 4), dict(sq=.92, wide=1.04, arm=-1., leg=0, th=1.1, key=2.1, open=0., eyes=.7, r=-.06, head=-.12, y=0), dict(sq=.86, wide=1.07, key=3.6, eyes=.45, r=.05, head=.1, brow=.8), dict(sq=.79, wide=1.10, key=5.2, eyes=.25, r=-.03, head=0., brow=1.4, lean=-1), dict(sq=1.09, wide=.96, lean=0, y=7, arm=1., up=4, leg=11, th=2.2, saw=.0, key=6.0, open=8, eyes=1.1, brow=.4, pin=3, r=0., tutu=2, ft=((-2, -3), (2, -3), (0, -6), (0, -6))), dict(sq=1.05, wide=.98, y=3, th=3.6, up=3, key=5.4, open=6, pin=6, ft=((0, 0), (0, -5), (0, -5), (0, 0))), dict(sq=1.03, wide=1., y=2, th=4.9, up=2, key=4.8, open=5, pin=9, ft=((0, -5), (0, 0), (0, 0), (0, -5))), dict(sq=1.03, y=1, th=6.1, up=1, key=4.4, open=4, pin=6, leg=9, ft=((0, 0), (0, -4), (0, -4), (0, 0))), dict(sq=1.01, th=6.6, y=0, up=0, key=4., open=2.5, pin=-9, leg=8, tutu=0, brow=0., eyes=1., ft=((0, -3), (0, 0), (0, 0), (0, -3))), dict(sq=1., th=6.8, key=3.7, open=1.4, leg=7, ft=((0, 0),) * 4), None)
def cast(i):
    if i in (0, 11): return idle(0)
    f = figure(**CT[i]); kx, ky = CX + 47, GROUND - 29
    if 2 <= i <= 4:                                                # cric, cric, cric
        for a in (-.9, -.2, .5): f.glow(tube([(kx + (13 + i) * math.cos(a), ky + (12 + i) * math.sin(a)), (kx + (17 + 2 * i) * math.cos(a), ky + (16 + 2 * i) * math.sin(a))], (1., .6), 12)[0] * (.5 + .1 * i) * ~f.solid, GLINT)
    if 5 <= i <= 9:
        k = i - 5; notes(f, [(56 * math.cos(a) * (.86 + .05 * k), -56 - 44 * math.sin(a) * (.9 + .06 * k) - 3 * k, .95 - .10 * k, n % 2) for n, a in enumerate((3.4 - .22 * k, 2.6 - .22 * k, 1.9 - .22 * k, 1.1 - .22 * k, .4 - .22 * k))])
        e = np.hypot((X - CX) / (47 + 3 * k), (Y - GROUND + 2) / 5.4); f.glow(np.where((np.abs(e - 1) < .1) & ~f.solid, .7 - .12 * k, 0), GLINT)
    return f
CHIP = ((-4, -84, 2.), (8, -90, 1.4), (-10, -78, 1.2))
def chips(f, k):                                                   # porcelain does not bounce
    for x, y, r in CHIP: f.orb(CX + x * (1 + .9 * k) + 8, min(GROUND - 1, GROUND + y - 20 * k + 46 * k * k), r, r * .8, PORC, .1)
HT = steps(Z, dict(x=7, lean=12, sq=.97, r=.42, head=.4, arm=0., leg=10, open=9, eyes=.25, brow=-1., ft=((-5, -7), (2, 0), (-3, -4), (0, 0)), key=1.5, th=1.4, tutu=3, pin=2), dict(x=12, lean=16, r=.58, head=.5, arm=-.3, open=11, ft=((-7, -11), (4, 0), (-5, -7), (2, 0)), eyes=.12), dict(x=11, lean=5, sq=.93, wide=1.04, r=-.26, head=-.3, arm=0., leg=4, open=3, eyes=.55, ft=((0, 0), (2, 0), (0, 0), (0, 0)), key=1.1, pin=-9, tutu=-2), dict(x=7, lean=-3, sq=.98, wide=1.01, r=.14, head=.12, eyes=.85, brow=1., open=1, tutu=1, ft=((0, -3), (1, 0), (0, 0), (0, -3))), dict(x=3, lean=1, sq=1., wide=1., r=-.05, head=0., arm=.6, leg=6, brow=.6, tutu=0, ft=((0, 0), (0, -3), (0, -3), (0, 0)), th=1.), dict(x=1, r=0., arm=1., brow=.2, eyes=1., th=.7, ft=((0, 0),) * 4), None)
def hurt(i):
    if i == 6: return idle(0)
    f = figure(**HT[i])
    if 1 <= i <= 4: chips(f, .28 * i)
    return f
DT = steps(Z, dict(HT[0]), dict(HT[1]), dict(x=11, lean=6, sq=.96, r=-.34, head=-.4, arm=0., leg=8, open=6, eyes=1., brow=-1., th=2.2, key=1.2, ft=((0, 0), (3, -4), (0, 0), (0, 0)), pin=4, tutu=-2), dict(x=8, lean=-4, r=.24, head=.45, th=3., leg=4, open=3, arm=-.2, key=.6, pin=7, eyes=.8, ft=((-4, -4), (0, 0), (0, 0), (2, 0))), dict(x=8, lean=1, sq=.93, r=-.12, head=.6, arm=-1., leg=-2, th=3.4, open=1.5, key=.2, pin=-9, eyes=.5, tutu=2, ft=((-5, 0), (4, 0), (-2, 0), (2, 0))), dict(x=8, lean=2, sq=.82, wide=1.05, r=-.40, head=.8, th=3.6, doll=.9, open=.5, eyes=.3, key=-.1, leg=-6, ft=((-13, 0), (11, 0), (-7, 0), (7, 0)), lid=.96), dict(sq=.72, wide=1.08, r=-.9, head=.9, doll=.62, eyes=.1, lid=.55, open=0., ft=((-19, 0), (17, 0), (-12, 0), (11, 0)), key=-.3), dict(sq=.62, wide=1.11, lean=0, doll=0., lid=.02, open=-1., ft=((-23, 0), (21, 0), (-15, 0), (14, 0)), key=.4), dict(sq=.65, lid=.12, key=.1, open=.5), dict(sq=.63, lid=0., open=-1., key=-.2), dict(key=-.3))
def death(i):
    f = figure(**DT[min(i, len(DT) - 1)])
    if 1 <= i <= 4: chips(f, .28 * i)
    if i in (8, 9): dust(f, CX + 8, GROUND - 2, 10, 46, 1.1 if i == 8 else .65, 6)
    if 9 <= i <= 14: k = i - 9; notes(f, [(-8 + 5 * math.sin(k * .9), -52 - 8 * k, .95 - .12 * k, 0)])             # the last one, and it is flat
    f.gone = {11: .10, 12: .27, 13: .47, 14: .68, 15: .90, 16: 9}.get(i, 0); return f
CLIPS = dict(idle=(idle, 24), attack=(attack, 10), cast=(cast, 12), hurt=(hurt, 7), death=(death, 17)); STRIKES = dict(attack=[5]); VOICE, LIGHT, BITS = 'cardjack', GLINT, ENAM
