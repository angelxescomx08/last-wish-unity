"""Escarabajo de Oro: his shell is solid gold. So is the ball. Nobody asks what is inside the ball."""
import kit; CANVAS = (264, 130, 150, 112); kit.canvas(*CANVAS)
from kit import *
GOLD = ramp('2c1410', '7a3d14', 'c07c1e', 'f0b93a', 'ffe58a', 'fffbe0'); DARKG = ramp('1a0c12', '4a2214', '8a5018', 'b8842c'); BODY = ramp('0a0c18', '16233a', '244a62', '3c7c8a', '7ac0b4'); LAPIS = ramp('101844', '2440a0', '4a7ae0', 'a8d0ff'); RUBY = ramp('4a0a20', 'b02040', 'ff6a6a', 'ffd8c8'); EYE = ramp('0f3a34', '1f8a6c', '5ae8a8', 'd8ffe4'); WING = ramp('3a2a4a', '7a5c86', 'c09cc0', 'f0dcf0')
PALETTE = GOLD + DARKG + BODY + LAPIS + RUBY + WING
#  c: the middle of the shell; r: its turn; legs: where each foot stands (far 3, near 3); head: how it is moved and turned; ball: x, y, turn of the ball; wings: how open the shell is
BASE = dict(c=(8., -27.), r=-.06, rx=29., ry=21., near=((-14., 0.), (6., 0.), (30., 0.)), far=((-8., 0.), (14., 0.), (36., 0.)), head=(0., 0., 0.), jaw=.2, eyes=.85, ball=(-44., -15., 0.), wings=0., shut=0., gleam=-1., ant=0.)
def figure(**kw):
    p = dict(BASE); p.update(kw); f = Fig(); cx, cy = CX + p['c'][0], GROUND + p['c'][1]; c, s = math.cos(p['r']), math.sin(p['r']); rx, ry = p['rx'], p['ry']; V = lambda u, v: (cx + u * c - v * s, cy + u * s + v * c); Q = lambda *L: [V(q[0] * rx / 29, q[1] * ry / 21) + tuple(q[2:]) for q in L]; G = lambda q: (CX + q[0], min(GROUND - .6, GROUND + q[1] - .6)); sh = p['shut']
    def leg(root, foot, lo, kn):                                   # two stretches and a hook, never a tube: the thigh is thick and the shin has spines
        a = Q(root)[0]; b = G(foot); k = ((a[0] + b[0]) / 2 + kn[0], min(a[1], b[1]) - kn[1] + (b[1] - a[1]) * .25)
        if sh > .7: k = ((a[0] + b[0]) / 2, a[1] - 1)
        d = math.atan2(k[1] - a[1], k[0] - a[0]); nx, ny = -math.sin(d), math.cos(d); f.form([(a[0] - nx * 2.6, a[1] - ny * 2.6), ((a[0] + k[0]) / 2 - nx * 3.6, (a[1] + k[1]) / 2 - ny * 3.6), (k[0], k[1] - 1.6), (k[0] + 1, k[1] + 1.6), ((a[0] + k[0]) / 2 + nx * 2.6, (a[1] + k[1]) / 2 + ny * 2.6), (a[0] + nx * 2.4, a[1] + ny * 2.4)], BODY, 3, lo)
        d = math.atan2(b[1] - k[1], b[0] - k[0]); nx, ny = -math.sin(d), math.cos(d); m = ((k[0] + b[0]) / 2, (k[1] + b[1]) / 2); f.form([(k[0] - nx * 1.6, k[1] - ny * 1.6), (m[0] - nx * 2.4, m[1] - ny * 2.4), (b[0] - nx * .8, b[1] - 1), (b[0] - 4, b[1] + .6), (b[0] + 1.4, b[1] + .6), (m[0] + nx * 1.6, m[1] + ny * 1.6), (k[0] + nx * 1.8, k[1] + ny * 1.8)], BODY, 2, lo + .06)
        for u in (.35, .62): q = (k[0] + (b[0] - k[0]) * u, k[1] + (b[1] - k[1]) * u); sd = 1 if nx * -1 < 0 else -1; f.slab([(q[0] - 1, q[1] - 1), (q[0] + 1, q[1] + 1.4), (q[0] - nx * 5.2, q[1] - ny * 5.2 + 1.4)], BODY, .5 + lo)
    for (x, y), r, kn, z in zip(p['far'], ((-10, 8), (9, 10), (24, 7)), ((-3, 6), (5, 7), (9, 6)), (7, 6, 6)): leg(r, (x + z, y), -.2, kn)
    if p['wings'] > .1:                                            # what it keeps under the gold
        w = p['wings']; f.form(Q((6, -8), (18 + 14 * w, -20 - 16 * w), (44 + 14 * w, -24 - 18 * w), (54 + 10 * w, -14 - 14 * w), (38, -4 - 5 * w), (16, 0)), WING, 5, .02)
        for z in (.3, .55, .8): f.stroke(Q((8, -6), (20 + 20 * w * z, -10 - 24 * w * z), (46 + 10 * w, -10 - 22 * w * z)), WING[1], .5)
    if p['ball']: ball_(f, CX + p['ball'][0] - 8, GROUND + p['ball'][1], p['ball'][2])
    # belly
    f.form(Q((-24, 6), (-10, 15), (10, 16.6), (28, 11), (30, 4), (0, 0)), BODY, 6, -.08)
    for k in range(5): f.stroke(Q((-14 + k * 9, 5), (-12 + k * 9, 14.5)), BODY[1], .7)
    # head and its horn: one prow
    hx_, hy_, hr = p['head']; o = (-24 + hx_ + 10 * sh, 0 + hy_ + 3 * sh); K = about(o, hr); q0 = lambda *L: Q(*[K((q[0] + o[0] + 24, q[1] + o[1]) + tuple(q[2:])) for q in L]); j = p['jaw'] * 4
    f.form(q0((-28, 6), (-34 - j * .4, 9 + j), (-41, 9.4 + j * .6), (-42.6, 6 + j * .3), (-36, 4)), BODY, 2, -.04); f.form(q0((-26, 7), (-31, 12 + j), (-39, 14 + j), (-41.6, 11 + j, 1), (-34, 8 + j * .5)), BODY, 2, .1)          # its pincers
    f.form(q0((-20, -10), (-28, -12), (-34, -8), (-39, -1), (-38, 5), (-31, 8), (-20, 9)), BODY, 6, .07)
    f.form(q0((-23, -9), (-33, -7), (-41, -13), (-46, -23), (-44, -34), (-36.6, -42, 1), (-39, -32), (-38, -23), (-33, -16.4), (-25, -14)), GOLD, 4, .08); f.stroke(q0((-33, -10), (-39.6, -15), (-43.6, -23), (-42.6, -32)), GOLD[5], .7)
    for z in ((-39, -11.6, -35, -16.4), (-43.4, -17, -38.6, -20.6), (-45.4, -24, -40.6, -26)): f.stroke(q0(z[:2], z[2:]), GOLD[1], .7)
    q = q0((-32.6, -2.4))[0]; f.orb(q[0], q[1], 5., 4.6, GOLD, -.05); f.eye(q[0] - .2, q[1], 3.9, 3.4, EYE, p['eyes'], -.4 - .3 * p['jaw'], BODY[0], look=(-1, 0))
    for dy, u in ((-1, 0), (2, .14)): a = p['ant']; L = q0((-35, -5 + dy), (-42 + 2 * a, -8 - 4 * u * 10 + dy), (-52 + 4 * a, -7 + 2 * a + dy - 20 * u)); f.limb(L, (1.1, .8, .8), BODY, .08, n=26); f.orb(*L[-1][:2], 2., 1.5, BODY, .2)
    # neck shield
    f.form(Q((-12, -17), (-20 + 3 * sh, -15), (-26 + 5 * sh, -8), (-27 + 5 * sh, 2), (-22 + 3 * sh, 9), (-13, 9), (-9, -4)), GOLD, 6, .0); f.stroke(Q((-19, -11), (-22.4, -4), (-20.4, 4)), GOLD[5], .7); f.stroke(Q((-14.6, -14.4), (-13, -4), (-15, 7)), GOLD[1], .7)
    # the wing case: the treasure
    w = p['wings']; up = about((28, -2), .55 * w) if w > .01 else (lambda q: q); U = lambda *L: Q(*[up(q) for q in L])
    m = f.form(U((-14, 5), (-15, -5), (-9, -15), (2, -21), (15, -20.4), (25, -14), (30.6, -4), (31, 5), (24, 9), (8, 9.4), (-6, 8.6)), GOLD, 13, .04)
    f.stroke(U((-12, -9), (4, -8.4), (20, -7), (30, -1)), GOLD[1], 1.); f.stroke(U((-12, -10.4), (4, -10), (20, -8.6), (29.6, -2.8)), GOLD[5], .55)          # where it parts
    for y0, y1, y2 in ((-15.6, -15.4, -11.4), (-3, -2, 2), (2.6, 4, 5.6)): f.stroke(U((-10 + (3 if y0 < -10 else 0), y0), (6, y1), (22, y2)), GOLD[2], .7)
    q = U((6, -1.4))[0]; f.orb(q[0], q[1], 6., 5.4, DARKG, .1); f.orb(q[0], q[1], 4.4, 4., LAPIS, .06); f.flat((np.abs(X - q[0] + 1.4) < .8) & (np.abs(Y - q[1] + 1.4) < .8), LAPIS[3])          # an eye of lapis
    f.stroke(U((-2, -2.6), (-7, -4.4), (-11, -2.6)), DARKG[1], .9); f.stroke(U((13, -.6), (19, 0), (24, 3)), DARKG[1], .9)
    for x, y in ((-7, 3.6), (18.6, 4.2), (25, -4.4), (-3, -13)): q = U((x, y))[0]; f.orb(q[0], q[1], 1.7, 1.5, RUBY, .1)
    if p['gleam'] >= 0:
        g = -20 + 62 * p['gleam']; q = (X - cx) * .8 + (Y - cy) * .6; f.flat(m & (np.abs(q - g + 10) < 1.7) & f.solid, GOLD[5]); f.flat(m & (np.abs(q - g + 5) < .8), GOLD[4])
    for (x, y), r, kn in zip(p['near'], ((-17, 7), (0, 9.6), (18, 8)), ((-8, 5), (-4, 7), (10, 7))): leg(r, (x, y), .05, kn)
    f.p = p; return f
def ball_(f, x, y, a, R=14.6):
    y = min(GROUND - R + .4, y); m = ball(x, y, R); f.part(m[0], GOLD, m[1] - .02 + .16 * (noise(X * .22, Y * .22, 5) - .5)); c, s = math.cos(a), math.sin(a)
    for u, v, w, h in ((-6, -5, 3.4, 2.4), (5, 3, 3., 3.), (-2, 7.4, 2.4, 1.8), (7.4, -6, 2.4, 1.8), (-9, 3, 1.8, 2.)): qx, qy = x + u * c - v * s, y + u * s + v * c; k = ball(qx, qy, w, h, a); f.flat(k[0] & m[0] & (k[2] * LX + k[3] * LY < .2), GOLD[2]); f.flat(k[0] & m[0] & (k[2] * LX + k[3] * LY < -.35), GOLD[1])          # coins and rings, squashed into it
    for u, v, col in ((1, -3, RUBY), (-5, 1.4, LAPIS)): qx, qy = x + u * c - v * s, y + u * s + v * c; f.orb(qx, qy, 1.8, 1.6, col, .1)
    f.stroke([(x - 8, y - 7), (x - 4, y - 10.6)], GOLD[5], .9)
def idle(i):
    t, b, l, l2, l3 = sway(i); r = .5 * math.sin(tau * t)                    # it rolls the ball a little and brings it back: it cannot leave it alone
    return figure(c=(8, -27 - .9 * b), r=-.06 + .015 * l2, head=(.8 * l2, .5 * l, .05 * l2), jaw=.2 + .15 * max(0, math.sin(tau * 3 * t)), ball=(-44 - 14.6 * r * .55, -15, -r * .55), ant=.8 * l3, near=((-14 - 5 * r, 0), (6, 0), (30, 0)), gleam=(t - .35) / .4 if .35 < t < .75 else -1, eyes={20: .4, 21: .1, 22: .5}.get(i, .85))
AT = steps(BASE, None, dict(c=(12, -26), r=-.10, near=((-20, 0), (8, 0), (32, 0)), head=(2, 1, .1), ball=(-37, -15, .5), ant=.6), dict(c=(17, -25), r=-.22, near=((-26, -8), (10, 0), (36, 0)), far=((-18, -6), (18, 0), (40, 0)), head=(4, 0, .15), ball=(-32, -15, .85), jaw=.6), dict(c=(20, -26), r=-.34, near=((-22, -18), (12, 0), (40, 0)), far=((-14, -15), (20, 0), (44, 0)), ball=(-32, -15, .9), jaw=.9, eyes=1.1, ant=1.6), dict(c=(4, -27), r=.12, near=((-42, -10), (-8, 0), (28, 0)), far=((-36, -8), (4, 0), (34, 0)), head=(-3, 2, -.2), ball=(-74, -15, -2.4), jaw=1.1, ant=-1.5), dict(c=(-2, -26), r=.16, near=((-46, -4), (-12, 0), (24, 0)), far=((-38, -3), (0, 0), (30, 0)), head=(-4, 3, -.24), ball=(-92, -19, -4.), jaw=.8), dict(c=(0, -26), r=.08, near=((-36, 0), (-8, 0), (26, 0)), head=(-2, 2, -.1), ball=(-84, -24, -3.2), ant=0.), dict(c=(4, -27), r=-.02, near=((-26, 0), (0, -3), (28, 0)), far=((-20, 0), (8, 0), (36, 0)), head=(0, 0, 0.), ball=(-67, -15, -1.7), jaw=.3), dict(c=(7, -27), r=-.05, near=((-20, 0), (5, 0), (29, -2)), far=((-12, 0), (13, 0), (36, 0)), ball=(-52, -15, -.6), eyes=.85), dict(c=(8, -27.6), r=-.06, near=((-15, 0), (6, 0), (30, 0)), far=BASE['far'], ball=(-45, -15, -.07), jaw=.2))
def attack(i):
    f = idle(0) if i == 0 else figure(**AT[i])
    if i == 4: dust(f, CX - 54, GROUND - 1, 7, 18, 1., 4); sparks(f, [(CX - 58 + 7 * k, GROUND - 6 - (k * 5) % 9, 1.1) for k in range(5)], GOLD[1:])
    if i == 5: f.glow(blast(CX - 113, GROUND - 20, 13, 1., 3), FIRE); dust(f, CX - 92, GROUND - 1, 7, 18, 1., 2); sparks(f, [(CX - 114 - 9 * k % 14, GROUND - 14 - 8 * k, 1.2) for k in range(4)], GOLD[1:])
    if i == 6: f.glow(blast(CX - 114, GROUND - 22, 14, .4, 4), FIRE); dust(f, CX - 92, GROUND - 2, 7, 22, .7, 2)
    return f
CT = steps(BASE, None, dict(wings=.3, c=(8, -29), jaw=.5, ant=.8), dict(wings=.85, c=(8, -31), jaw=.9, r=-.10, eyes=1.1, ant=1.4), dict(wings=.35, c=(7, -27), jaw=.4), dict(wings=0., c=(4, -21), r=0., shut=1., near=((-10, 0), (2, 0), (20, 0)), far=((-4, 0), (8, 0), (26, 0)), jaw=0., eyes=.3, ant=-1.2, ball=(-43, -15, 0.), ry=22, rx=30), dict(c=(4, -20), gleam=.1, ry=21.4), dict(c=(4, -20.6), gleam=.32), dict(gleam=.54), dict(gleam=.76), dict(c=(5, -22), shut=.6, gleam=.95, near=((-12, 0), (4, 0), (25, 0)), far=((-6, 0), (11, 0), (31, 0)), eyes=.6, rx=29, ry=21), dict(c=(7, -25), shut=.2, r=-.04, gleam=-1., near=BASE['near'], far=BASE['far'], eyes=.8, ant=0.), None)
def cast(i):
    if i in (0, 11): return idle(0)
    f = figure(**CT[i])
    if i == 2: [f.glow(tube([(CX + 42 + 5 * k, GROUND - 60 + 4 * k), (CX + 54 + 6 * k, GROUND - 66 + 5 * k)], (.4, 1.1), 14)[0] * .5 * (~f.solid), WING) for k in range(3)]
    if i == 4: dust(f, CX + 4, GROUND - 1, 8, 32, .9, 3); sparks(f, [(CX + 4 + 34 * math.cos(k * .8 + 3.2), GROUND - 22 + 26 * math.sin(k * .8 + 3.2), 1.2) for k in range(5)], GOLD[1:])
    if 5 <= i <= 8: sparks(f, [(CX + 4 + 38 * math.cos(k * 1.1 + 3.1 + i * .2), GROUND - 22 + 30 * math.sin(k * 1.1 + 3.1 + i * .2), 1.1 if (k + i) % 2 else .8) for k in range(4)], GOLD[1:])
    return f
HT = steps(BASE, dict(c=(14, -30), r=.22, near=((-10, -10), (8, -4), (32, 0)), far=((-4, -12), (18, -4), (38, 0)), head=(3, -3, .4), jaw=1., eyes=.2, ant=2.4, wings=.35, ball=(-46, -15, -.2)), dict(c=(20, -32), r=.30, near=((-4, -15), (12, -9), (36, 0)), far=((2, -17), (22, -9), (42, 0)), jaw=1.1, eyes=.15, wings=.55, ball=(-49, -15, -.4)), dict(c=(18, -26), r=.05, near=((-6, 0), (14, 0), (38, 0)), far=((0, 0), (22, 0), (44, 0)), head=(1, 1, .1), jaw=.5, eyes=.5, wings=.2, ant=-1., ball=(-50, -15, -.45)), dict(c=(14, -26), r=-.08, head=(0, 0, -.05), near=((-10, -3), (11, 0), (35, 0)), wings=0., jaw=.3, eyes=.8, ant=.4, ball=(-49, -15, -.38)), dict(c=(11, -27), r=-.06, near=((-12, 0), (8, -3), (32, 0)), far=((-4, 0), (18, 0), (40, 0)), ball=(-46, -15, -.18)), dict(c=(9, -27), near=((-14, 0), (6, 0), (31, 0)), far=BASE['far'], ball=(-44.4, -15, -.03)), None)
def hurt(i): return idle(0) if i == 6 else figure(**HT[i])
DT = steps(BASE, dict(HT[0]), dict(HT[1]), dict(c=(18, -29), r=.12, near=((-4, 0), (14, 0), (38, 0)), far=((2, 0), (22, 0), (44, 0)), head=(2, -2, .2), jaw=1.2, eyes=1.1, wings=.5, ant=1.6, ball=(-54, -15, -.7)), dict(c=(16, -31), r=.5, near=((-4, -16), (12, -8), (36, 0)), far=((4, -18), (20, -8), (42, 0)), jaw=.9, wings=.8, eyes=.8, ball=(-60, -15, -1.1)), dict(c=(18, -36), r=1.5, near=((-10, -44), (-6, -30), (4, -12)), far=((-2, -50), (2, -34), (10, -14)), wings=.6, eyes=.6, ball=(-68, -15, -1.65)), dict(c=(16, -24), r=2.7, near=((36, -46), (18, -50), (-6, -44)), far=((30, -50), (12, -54), (-12, -46)), wings=.2, jaw=.6, eyes=.45, head=(0, 0, .3), ball=(-77, -15, -2.3)), dict(c=(16, -19), r=3.14, near=((40, -40), (22, -46), (0, -42)), far=((34, -44), (16, -50), (-6, -44)), wings=0., ball=(-86, -15, -2.9), eyes=.35), dict(c=(16, -20), r=3.24, near=((38, -43), (24, -43), (-4, -45)), far=((36, -40), (14, -50), (-4, -41)), ball=(-94, -15, -3.45), eyes=.3), dict(c=(16, -19), r=3.10, near=((36, -36), (20, -44), (2, -39)), far=((32, -44), (16, -44), (-6, -44)), ball=(-100, -15, -3.85), eyes=.2), dict(r=3.14, near=((32, -34), (18, -38), (6, -36)), far=((28, -37), (16, -41), (2, -38)), ball=(-103, -15, -4.05), eyes=.1), dict(near=((30, -32), (17, -35), (8, -33)), far=((27, -34), (15, -37), (4, -35)), eyes=.05))
def death(i):
    f = figure(**DT[min(i, len(DT) - 1)])
    if i == 6: dust(f, CX + 16, GROUND - 1, 9, 34, 1., 4)
    if i == 7: dust(f, CX + 16, GROUND - 2, 9, 40, .6, 4)
    f.gone = {11: .10, 12: .27, 13: .47, 14: .68, 15: .90, 16: 9}.get(i, 0); return f
CLIPS = dict(idle=(idle, 24), attack=(attack, 10), cast=(cast, 12), hurt=(hurt, 7), death=(death, 17)); STRIKES = dict(attack=[5]); VOICE, LIGHT, BITS = 'beetle', EYE, GOLD
