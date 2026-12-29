"""Serpiente de Cadena: her head is the padlock, her tongue is the key, and her tail is the ball. One link is tied with red thread. Do not look at it. She is already looking."""
import kit; CANVAS = (330, 170, 196, 146); kit.canvas(*CANVAS)
from kit import *
LINK = ramp('10162c', '38466a', '6c7f9e', 'a4b6c8', 'd8e4e8', 'ffffff'); RUST = ramp('2a1016', '6e2e22', 'b0602c', 'e0a054'); LOCK = ramp('22121c', '5e3a24', '9a6c2e', 'cfa244', 'f0d67c', 'fff8cc'); BALL = ramp('08080f', '1a1a28', '32334a', '565a78', '8f96b4'); THREAD = ramp('4a0a20', 'b01c38', 'f04c54', 'ffa49a'); MOUTH = ramp('12060f', '3c1024', '7a2438'); CHALK = ramp('8a90a4', 'dfe4e8')
GAZE = ramp('0c2e5e', '1a7ab8', '46cdf0', 'b6f6ff', 'ffffff'); CLANG = ramp('6a3a12', 'd8882a', 'ffd05a', 'fff4c0', 'ffffff')
PALETTE = LINK + RUST + LOCK + BALL + THREAD + MOUTH + CHALK
WEAK, N = 13, 23
#  sp: from the ball to the head, where the chain goes; ball: its turn; hd: the head from the end of the chain, and its turn; jaw; key: how far the tongue is out; weak: how open the bad link is; bow: how the thread swings; fall: how much of her has come loose; thick: size of the links
BASE = dict(sp=((40., -16.), (24., -7.), (2., -6.), (-20., -6.), (-33., -16.), (-22., -29.), (0., -33.), (17., -43.), (15., -59.), (0., -69.), (-10., -80.)), ball=(47., -14., 0.), hd=(-19., -80., .0), jaw=.08, key=0., eyes=.9, brow=.5, weak=.15, bow=0., fall=0., thick=1., gleam=-1., front=0., shut=0.)
def figure(**kw):
    p = dict(BASE); p.update(kw); f = Fig(); G = lambda q: (CX + q[0], min(GROUND - 1.6, GROUND + q[1])); S = [G(q) for q in p['sp']]; L = np.linspace(0, 1, 160); C = curve(S, L); D = np.concatenate([[0], np.cumsum(np.hypot(*np.diff(C, axis=0).T))]); fk = p['fall']
    def shackle(c, d, a, b, th, R, lo, gap=0.):                   # one link seen from the front: a ring pulled long
        cs, sn = math.cos(d), math.sin(d); u, v = (X - c[0]) * cs + (Y - c[1]) * sn, -(X - c[0]) * sn + (Y - c[1]) * cs; e = np.sign(u) * np.maximum(np.abs(u) - (a - b), 0); q = np.maximum(np.hypot(e, v), .01); mid = b - th / 2; rr = (q - mid) / (th / 2); m = np.abs(rr) < 1
        if gap > 0: m &= ~((np.abs(u - .5 * v) < gap * 2.6) & (v < 0))
        nu, nv = e / q * rr, v / q * rr; nx, ny = nu * cs - nv * sn, nu * sn + nv * cs; f.part(m, R, np.clip(.32 + .62 * (nx * LX + ny * LY + np.sqrt(np.clip(1 - rr * rr, 0, 1)) * LZ), 0, 1) + lo + .10 * (noise(X * .5, Y * .5, 4) - .5)); return m
    def ball_():
        x, y, a = p['ball']; x, y = CX + x, min(GROUND - 14, GROUND + y); m, nx, ny = f.orb(x, y, 14.4, 14.4, BALL, .0, 0., .16, 3); q = ((nx * .5 + ny * .7) > .52) & m; f.ink(q & (noise(X * .3, Y * .3, 8) > .5), LINK, np.full((H, W), .22)); f.flat(m & (np.hypot(X - x + 5.4, Y - y + 7) < 2.2), BALL[4]); f.flat(m & (np.hypot(X - x + 6, Y - y + 7.6) < 1), CHALK[1])
        c, s = math.cos(a), math.sin(a); Z = lambda *L: [(x + u * c - v * s, y + u * s + v * c) for u, v in L]          # her number
        for L_ in (((-4.6, -1.6), (-2.6, -3.6), (-2.6, 4.4)), ((.6, -3), (3.6, -3.8), (4.8, -1.6), (2.2, .2), (5, 2), (3.8, 4.4), (.4, 4))): f.stroke(Z(*L_), CHALK[0], .8, m)
        return x, y
    if not p['front']: bx, by = ball_()
    pos = []
    for k in range(N):                                            # every link at its own place along the curve
        s = D[-1] * (k + .3) / (N - .4); t = np.interp(s, D, L); c, a, b = curve(C, t) if 0 else curve(S, t), curve(S, max(0, t - .015)), curve(S, min(1, t + .015)); d = math.atan2(b[1] - a[1], b[0] - a[0]); r = p['thick'] * np.interp(k / (N - 1), (0, .25, .6, 1), (.84, 1.16, 1.12, .90)); c = [c[0], c[1]]
        if fk > 0:
            w = min(1, max(0, fk * 1.9 - .055 * abs(k - WEAK) - .03 * (k % 3))); y = min(1, (w * 1.15) ** 2); h = GROUND - 3.6 - 3.2 * ((k * 7) % 3) - (5 if k % 5 == 2 else 0); c[1] += max(0, h - c[1]) * y - 6 * math.sin(math.pi * min(1, max(0, (w - .86) / .14))); c[0] += ((k * 29) % 13 - 6) * 1.7 * w; e = ((k * 37) % 9 - 4) * .16; d = d + (round((d - e) / math.pi) * math.pi + e - d) * w
        pos.append((c, d, r))
    sp_ = D[-1] / N * .5
    for k, (c, d, r) in enumerate(pos):
        a = min(9., max(6.4, sp_ * 1.72)) * r
        if k % 2: continue_ = f.limb([(c[0] - math.cos(d) * a * .88, c[1] - math.sin(d) * a * .88), (c[0], c[1]), (c[0] + math.cos(d) * a * .88, c[1] + math.sin(d) * a * .88)], (2.5 * r, 2.9 * r, 2.5 * r), RUST if k == WEAK else LINK, -.04, n=18) if k != WEAK else shackle(c, d, a * 1.05, 5.2 * r, 3.2 * r, RUST, .04, p['weak'])
        else:
            m = shackle(c, d, a, 5.8 * r, 3.4 * r, LINK, .03); g = m & (noise(X * .24 + 3 * k, Y * .24, 12) > .76); f.ink(g, RUST, np.full((H, W), .55))
        if p['gleam'] >= 0: q = (X - CX) * .8 + (Y - GROUND + 34) * .6; f.flat(f.solid & (np.abs(q + 52 - 104 * p['gleam']) < 1.6) & (np.hypot(X - c[0], Y - c[1]) < 9), LINK[5])
    if fk < .05:                                                  # tied, with a bow, as if that were a repair
        c, d, r = pos[WEAK]; x, y = c; w = max(-3.4, min(3.4, p["bow"])); nx, ny = -math.sin(d), math.cos(d)
        for u in (-1.6, 1.6): f.limb([(x + math.cos(d) * u - nx * 5.4, y + math.sin(d) * u - ny * 5.4), (x + math.cos(d) * u + nx * 5.4, y + math.sin(d) * u + ny * 5.4)], (1.3, 1.3), THREAD, .04, n=12)
        for sd in (-1, 1): m = f.form([(x, y), (x + sd * 4.4, y - 6), (x + sd * 10, y - 6.4), (x + sd * 11, y - .6), (x + sd * 6, y + 1.8)], THREAD, 3, .06); f.flat(m & (np.hypot((X - x - sd * 7.2) / 2.3, (Y - y + 2.4) / 1.4) < 1), THREAD[0]); f.limb([(x, y), (x + sd * 2.4 + w, y + 6), (x + sd * 5.4 + 2.4 * w, y + 12 + sd)], (1.5, 1.4, 1.2), THREAD, .0, n=16)
        f.orb(x, y, 2.6, 2.4, THREAD, .2)
    if p['front']: bx, by = ball_()
    # the head: a padlock, and she is the only one who has the key
    x0, y0, r = p['hd']; e = pos[-1][0]
    if fk > 0: w = min(1, max(0, fk * 1.5 - .42)); y0 = y0 + (-14.4 - y0) * min(1, (w * 1.1) ** 2); r = r + (.12 - r) * w; x0 -= 9 * w
    x0, y0 = CX + x0, min(GROUND - 13.4, GROUND + y0); cs, sn = math.cos(r), math.sin(r); K = lambda *L: [(x0 + q[0] * cs - q[1] * sn, min(GROUND, y0 + q[0] * sn + q[1] * cs)) + tuple(q[2:]) for q in L]; j = p['jaw']; J = about((11, 2), -.62 * j); M = lambda *L: K(*[J(q) for q in L]); U = about((11, 0), .26 * j); T_ = lambda *L: K(*[U(q) for q in L])
    f.limb(K((9, -9), (18, -11), (24.6, -4), (24.6, 4), (18, 10), (9, 8)), (2.8, 3., 3.1, 3.1, 3., 2.8), LINK, .0, n=60)
    f.form(M((12, 0), (12, 8), (7, 12), (-8, 12), (-15, 8), (-16, 1, 1), (-9, 2.4)), LOCK, 5, -.06, .1)
    if j > .12:
        f.flat(ring([*T_((-14, -1), (0, -3), (10, -2)), *M((10, 3), (0, 5), (-13, 3.4))]), MOUTH[0]); f.flat(ring([*T_((-2, -1), (8, -1)), *M((9, 3), (-1, 4))]), MOUTH[1])
    ky = p['key']
    if ky > .05:                                                  # a tongue with teeth of its own
        a = K((2, 1.6 + 2.4 * j))[0]; d = math.pi + r - .10 - .30 * j + .16 * math.sin(ky * 9); L_ = 9 + 22 * ky; q = (a[0] + math.cos(d) * L_, a[1] + math.sin(d) * L_); f.limb([a, ((a[0] + q[0]) / 2, (a[1] + q[1]) / 2 + .8), q], (1.7, 1.6, 1.6), LINK, .14, n=26); nx, ny = -math.sin(d), math.cos(d)
        for u, h in ((1., 5.4), (5, 4.2)): f.slab([(q[0] - math.cos(d) * (u - 1.3), q[1] - math.sin(d) * (u - 1.3)), (q[0] - math.cos(d) * (u + 1.3), q[1] - math.sin(d) * (u + 1.3)), (q[0] - math.cos(d) * (u + 1.3) - nx * h, q[1] - math.sin(d) * (u + 1.3) - ny * h), (q[0] - math.cos(d) * (u - 1.3) - nx * h, q[1] - math.sin(d) * (u - 1.3) - ny * h)], LINK, .85)
    f.teeth(M((-14.6, 2.6))[0], M((3, 3.4))[0], 5, -3.4 - 1.4 * j, LINK, .82)
    h = f.form(T_((12.6, 2), (13, -8), (8, -13.4), (-7, -13.4), (-15, -9.4), (-17.4, -2), (-16.4, 2, 1), (-4, 1)), LOCK, 7, .06, .12)
    f.teeth(T_((-15.6, 1.4))[0], T_((2, .8))[0], 5, 4. + 1.4 * j, LINK, .98)
    f.stroke(T_((-14.6, -1), (-4, -1.6), (9, -.8)), LOCK[1], .7, h); f.stroke(T_((-12.6, -10.4), (-5, -12), (6, -12)), LOCK[5], .6, h)
    for q in ((10, -9.6), (10, -2.6), (-14.4, -3.4)): z = T_(q)[0]; f.orb(z[0], z[1], 1.5, 1.4, LINK, .1)
    f.ink(h & (noise(X * .3 + 5, Y * .3, 19) > .80), RUST, relief(h, 7))
    for ex, R in ((-10.6, 2.9), (-.6, 3.7)):                         # eyes: two keyholes, with somebody behind them
        k = 1 if ex < -5 else -1; z = T_((ex, -7.4))[0]; b = T_((ex, -2.6))[0]; o = p['eyes']; hole = (np.hypot(X - z[0], Y - z[1]) < R + .9) | poly(T_((ex - 1.2, -6), (ex + 1.2, -6), (ex + 2.8, -.8), (ex - 2.8, -.8))); f.flat(hole & h, LOCK[0]); cut = (Y - z[1]) > -R + 2.2 * R * (1 - o) + p['brow'] * (1.4 + k * .55 * (X - z[0]))
        f.glow(np.where(hole & h & cut & ((np.hypot(X - z[0], Y - z[1]) < R) | (np.abs(X - b[0]) < .9) & (Y > z[1]) & (Y < b[1] + 1.4)), 1.15 - np.hypot(X - z[0] + .5, Y - z[1] - .5) / (R * 1.7), 0) * min(1, .3 + o) * (o > .06), GAZE)
        w = p['brow']; f.form(T_((ex - 5 * k, -13 + .2 * w), (ex + 1.4 * k, -12.4 + 1.2 * w), (ex + 5 * k, -9.6 + 1.8 * w), (ex + 4.4 * k, -8.4 + 1.8 * w), (ex, -10.6 + 1. * w), (ex - 5 * k, -11)), LOCK, 2, .16)
    f.pos = pos; f.p = p; f.nose = K((-17, 0))[0]; return f
def idle(i):
    t, b, l, l2, l3 = sway(i); w = lambda k, a: a * math.sin(tau * (t - k)); z = math.sin(math.pi * (t - .52) / .22) if .52 < t < .74 else 0.; z = max(0, z)          # a wave goes up the links, and she tries the air with the key
    sp = ((40, -16), (24, -7), (2 + w(0, 1), -6), (-20 + w(.05, 1.6), -6), (-33 + w(.1, 2), -16 + w(.1, .8)), (-22 + w(.16, 2.2), -29 + w(.16, 1)), (0 + w(.24, 2.4), -33 + w(.24, 1.6)), (17 + w(.32, 2.2), -43 + w(.3, 1.8)), (15 + w(.4, 2.4), -59 + w(.36, 1.8)), (0 + w(.46, 2.6), -69 + w(.42, 1.8)), (-10 + w(.5, 2.8), -80 + w(.46, 2)))
    e = sp[-1]; r = .05 * math.sin(tau * (t - .62)) - .06 * z; return figure(sp=sp, ball=(47, -14, .04 * l), hd=(e[0] - 9 * math.cos(r), e[1] - 9 * math.sin(r), r), jaw=.08 + .42 * z, key=z * (1. + .06 * (i % 2)), brow=.5 + .25 * l3, eyes={5: .45, 6: .05, 7: .5}.get(i, .9), bow=1.6 * math.sin(tau * (t - .4)), weak=.15 + .10 * max(0, l2))
AT = steps(BASE, None, dict(sp=((46, -18), (31, -8), (10, -6), (-12, -6), (-26, -15), (-16, -28), (6, -33), (24, -42), (24, -58), (10, -69), (0, -80)), ball=(53, -14, .3), hd=(-9, -81, .08), brow=.8, bow=1), dict(sp=((54, -24), (41, -13), (22, -6), (1, -6), (-14, -14), (-8, -28), (12, -34), (30, -43), (30, -59), (17, -69), (8, -79)), ball=(62, -26, .7), hd=(-1, -80, .12), brow=1.1, jaw=.2, bow=2), dict(sp=((66, -54), (55, -36), (38, -18), (18, -7), (-2, -9), (-8, -23), (8, -34), (28, -42), (31, -56), (22, -67), (13, -76)), ball=(74, -64, 1.3), hd=(4, -77, .14), brow=1.4, jaw=.4, bow=2.6),
    dict(sp=((-16, -112), (8, -109), (32, -93), (42, -69), (37, -44), (22, -22), (5, -8), (-9, -11), (-16, -23), (-15, -35), (-16, -46)), ball=(-28, -112, 3.6), hd=(-37, -50, .0), jaw=.9, eyes=1.1, bow=-4), dict(sp=((-109, -22), (-94, -45), (-70, -62), (-42, -66), (-16, -55), (-1, -35), (-3, -15), (-14, -7), (-28, -9), (-35, -19), (-35, -30)), ball=(-118, -14, 6.), hd=(-55, -35, -.08), jaw=.5, eyes=1., bow=5, weak=.5), dict(sp=((-110, -18), (-95, -34), (-72, -49), (-45, -55), (-19, -48), (-3, -31), (-5, -14), (-16, -7), (-28, -9), (-34, -20), (-34, -34)), ball=(-120, -14, 6.3), hd=(-54, -39, .04), jaw=.2, bow=-3, weak=.3),
    dict(sp=((-78, -17), (-62, -9), (-40, -6), (-16, -6), (4, -12), (4, -26), (-13, -33), (-20, -45), (-9, -57), (-12, -69), (-22, -77)), ball=(-87, -14, 4.), hd=(-31, -77, .02), front=1, jaw=.1, brow=.8, bow=2, weak=.15), dict(sp=((-24, -17), (-10, -7), (8, -6), (22, -12), (21, -27), (4, -33), (-7, -42), (0, -55), (6, -65), (-4, -74), (-13, -81)), ball=(-33, -14, 1.9), hd=(-22, -81, 0.), bow=-2), dict(sp=((24, -16), (10, -7), (-6, -5), (-20, -7), (-29, -17), (-20, -29), (0, -33), (15, -43), (14, -59), (0, -69), (-10, -80)), ball=(32, -14, .5), hd=(-19, -80, 0.), front=0, brow=.6, bow=1))
def attack(i):
    f = idle(0) if i == 0 else figure(**AT[i])
    if i in (4, 5):
        s, l = f.solid.copy(), f.lit.copy(); [sweep(f, CX - 18, GROUND - 26, 101 - 7 * k, 5.9 if i == 4 else 4.9, 4.6 if i == 4 else 3.4, 4.4, .85, STEELARC) for k in (0, 1)]; f.lit = np.where(s, l, f.lit)
    if i in (5, 6):
        x = CX - 119; f.glow(blast(x - 4, GROUND - 10, 28 if i == 5 else 25, 1.15 if i == 5 else .42, 3 + i, .85) * (~f.solid), CLANG); dust(f, x + 6, GROUND - 1, 10, 34, 1.1 if i == 5 else .8, 2); sparks(f, [(x + (25 + 6 * (i - 5)) * math.cos(k * .42 + 3.3), GROUND - 8 + (25 + 6 * (i - 5)) * math.sin(k * .42 + 3.3), 1.3) for k in range(7)], CLANG)
    if i == 7: dust(f, CX - 100, GROUND - 1, 5, 18, .6, 5)
    return f
def coil(R0, R1, turns=1.55, a0=.5, c=(2., -30.), n=18): return tuple((c[0] + (R0 + (R1 - R0) * k / (n - 1)) * math.cos(a0 + tau * turns * k / (n - 1)), min(-6.4, c[1] + (R0 + (R1 - R0) * k / (n - 1)) * .92 * math.sin(a0 + tau * turns * k / (n - 1)))) for k in range(n))
KNOT = dict(sp=coil(27., 19.), ball=(39., -14., .2), hd=(-3., -30., .0), jaw=0., key=0., brow=1.1, eyes=.7, thick=1.06, weak=0.)
CT = steps(BASE, None, dict(sp=((40, -16), (24, -7), (4, -6), (-16, -6), (-29, -16), (-19, -30), (2, -36), (17, -48), (15, -65), (3, -77), (-6, -89)), hd=(-15, -89, .06), eyes=1.1, brow=.9, bow=-1), dict(sp=((38, -16), (24, -7), (2, -6), (-20, -7), (-32, -19), (-24, -34), (-4, -42), (16, -42), (24, -30), (14, -22), (4, -34)), hd=(-7, -42, .2), jaw=.1, brow=1., bow=3, eyes=.8), dict(KNOT, sp=coil(33, 22, 1.4, .5), hd=(-3, -36, .12), bow=-2), dict(KNOT, bow=2), dict(KNOT, sp=coil(26.4, 18.4), gleam=.08, eyes=.5), dict(KNOT, sp=coil(27, 19), gleam=.36, eyes=.5), dict(KNOT, sp=coil(26.4, 18.4), gleam=.64, eyes=.5), dict(KNOT, sp=coil(27, 19), gleam=.92, eyes=.6), dict(KNOT, sp=coil(32, 22, 1.4, .5), hd=(-3, -35, .1), bow=2, gleam=-1.), dict(new=1, sp=((40, -16), (24, -7), (3, -6), (-18, -6), (-31, -16), (-21, -29), (1, -34), (19, -42), (19, -56), (5, -65), (-6, -74)), hd=(-15, -74, .06), brow=.7, bow=-2, eyes=.8), None)
def cast(i):
    if i in (0, 11): return idle(0)
    f = figure(**CT[i])
    if i == 4: dust(f, CX + 2, GROUND - 1, 9, 38, .9, 3)
    if 4 <= i <= 8: sparks(f, [(CX + 2 + 41 * math.cos(k * 1.05 + 3.1 + i * .3), GROUND - 30 + 38 * math.sin(k * 1.05 + 3.1 + i * .3), 1.3 if (k + i) % 2 else .9) for k in range(4)], GAZE); sparks(f, [(CX + 2 + 24 * math.cos(k * 1.7 + i), GROUND - 29 + 22 * math.sin(k * 1.7 + i), 1.2) for k in range(3)], CLANG)
    return f
HT = steps(BASE, dict(sp=((46, -18), (32, -8), (13, -6), (-6, -8), (-14, -20), (-2, -33), (18, -39), (34, -51), (31, -67), (18, -78), (12, -90)), ball=(54, -14, .4), hd=(4, -93, .42), jaw=1.1, eyes=.15, brow=-1., bow=6, weak=.8, key=.7), dict(sp=((52, -20), (39, -9), (22, -6), (5, -9), (-2, -22), (12, -34), (32, -40), (48, -52), (44, -68), (31, -79), (26, -91)), ball=(61, -14, .7), hd=(18, -95, .55), jaw=1.3, bow=8, weak=1.1, key=1.), dict(sp=((52, -18), (37, -8), (17, -6), (-4, -7), (-15, -17), (-3, -30), (18, -35), (33, -46), (29, -61), (15, -70), (6, -80)), ball=(60, -14, .6), hd=(-3, -80, .02), jaw=.4, eyes=.5, bow=-4, weak=.5, key=.3), dict(sp=((49, -17), (34, -7), (13, -6), (-9, -6), (-22, -16), (-11, -29), (10, -33), (26, -42), (22, -57), (7, -66), (-3, -76)), ball=(57, -14, .5), hd=(-12, -76, -.05), jaw=.1, eyes=.8, brow=.8, bow=3, weak=.3, key=0.), dict(sp=((45, -16), (29, -7), (8, -6), (-14, -6), (-27, -16), (-16, -29), (5, -33), (21, -43), (18, -59), (3, -69), (-7, -79)), ball=(52, -14, .25), hd=(-16, -79, .0), brow=.9, bow=-2, weak=.2), dict(sp=((41.4, -16), (25.4, -7), (4, -6), (-18, -6), (-31, -16), (-20, -29), (1.6, -33), (18, -43), (16, -59), (1, -69), (-9, -80)), ball=(48.4, -14, .06), hd=(-18, -80, 0.), brow=.6, bow=1, weak=.15), None)
def hurt(i): return idle(0) if i == 6 else figure(**HT[i])
LOOK = dict(sp=((46., -17.), (31., -7.), (10., -6.), (-12., -6.), (-25., -16.), (-14., -29.), (7., -34.), (24., -43.), (26., -60.), (12., -72.), (-2., -74.)), ball=(54., -14., .3), hd=(-9., -69., -.42), jaw=0., key=0., eyes=1.1, brow=-1.)
DT = steps(BASE, dict(HT[0]), dict(HT[1]), dict(HT[2]), dict(LOOK, bow=2, weak=.5), dict(LOOK, bow=5, weak=1.1, brow=-1.4), dict(LOOK, hd=(-8, -72, -.30), weak=1.6, fall=.05, jaw=.25), dict(LOOK, hd=(-8, -72, -.30), weak=2., fall=.30, jaw=.5), dict(LOOK, weak=2., fall=.55, jaw=.6, hd=(-8, -72, -.30)), dict(LOOK, weak=2., fall=.8, jaw=.7, eyes=.8, key=.3, hd=(-8, -72, -.30)), dict(LOOK, weak=2., fall=1.15, jaw=.35, eyes=.35, key=.6, hd=(-8, -72, -.30)), dict(LOOK, weak=2., fall=1.15, jaw=.3, eyes=.05, key=.75, hd=(-8, -72, -.30)))
def death(i):
    f = figure(**DT[min(i, len(DT) - 1)])
    if i in (4, 5): c = f.pos[WEAK][0]; sparks(f, [(c[0] + (7 + 7 * (i - 4)) * math.cos(k * 1.1), c[1] + (7 + 7 * (i - 4)) * math.sin(k * 1.1), 1.3) for k in range(6)], CLANG); f.glow(np.clip(1.1 - np.hypot(X - c[0], Y - c[1]) / 4, 0, 1) * (i == 4), CLANG)
    if 6 <= i <= 9: dust(f, CX + 4, GROUND - 1, 10, 48, (.5, .9, .9, .5)[i - 6], i); sparks(f, [(CX - 30 + (k * 29 + i * 13) % 70, GROUND - 4 - (k * 11 + i * 5) % 16, 1.2) for k in range(5)], CLANG)
    f.gone = {11: .10, 12: .27, 13: .47, 14: .68, 15: .90, 16: 9}.get(i, 0); return f
CLIPS = dict(idle=(idle, 24), attack=(attack, 10), cast=(cast, 12), hurt=(hurt, 7), death=(death, 17)); STRIKES = dict(attack=[5]); VOICE, LIGHT, BITS = 'jailer', GAZE, LINK
