"""Estrella de Mar Matona: five arms, five fists and nobody to talk to. He cracks the knuckles he has not got."""
import kit; CANVAS = (280, 160, 166, 140); kit.canvas(*CANVAS)
from kit import *
SKIN = ramp('1a0a30', '3c1a66', '652f98', '9450b8', 'c284cc', 'f0c0e0'); SOLE = ramp('4a1434', '943c58', 'd07a78', 'f2b49c'); CUP = ramp('8a4a54', 'e8b896', 'fff0d4'); MAW = ramp('16061a', '3c0e2c', '7a1e40'); TOOTH = ramp('a8907c', 'f0e2c4', 'fffdf4'); GOLD = ramp('7a4614', 'd89428', 'ffe884'); LEATHER = ramp('100c14', '2c2028', '54383a', '80584c'); STUD = ramp('3c3e4e', '9aa0ae', 'f0f4f8'); GAZE = ramp('123a18', '3c9a34', 'b4ee54', 'fbffd8'); NEW = ramp('8a4a7a', 'd88ab0', 'ffc4d0', 'fff0ec'); HIT = ramp('5a2a08', 'd87a1a', 'ffc840', 'fff4b0', 'ffffff')
PALETTE = SKIN + SOLE + CUP + MAW + TOOTH + GOLD + LEATHER + STUD + NEW
#  c: his middle; each arm: three points from his middle and the last one is the fist (top, near hand, far hand, near leg, far leg); fists: how big each one is; turn: how his face is turned; w: how thick he is
BASE = dict(c=(1., -45.), top=((3., -24.), (-2., -39.), (-17., -40.)), near=((-20., -7.), (-32., 4.), (-41., -10.)), far=((21., -7.), (33., 1.), (38., -15.)), legn=((-9., 17.), (-18., 31.), (-28., 41.)), legf=((12., 17.), (20., 31.), (30., 41.)), fists=(6.6, 9.4, 8.6, 0., 0.), turn=0., jaw=.0, eyes=.85, brow=.6, look=(-1., .2), w=1., over=(), six=None, grow=0., drops=(), sq=1.)
CURL = (-1, 1, -1, 1, -1)
def figure(**kw):
    p = dict(BASE); p.update(kw); f = Fig(); cx, cy = CX + p['c'][0], GROUND + p['c'][1]; sq = p['sq']; G = lambda q: (cx + q[0], min(GROUND - 3., cy + q[1] * sq)); k = p['w']; names = ('top', 'near', 'far', 'legn', 'legf'); arms = {}
    for j, n in enumerate(names):
        a, b, c = p[n]; leg = j > 2; z0 = .7 if n in p['over'] else .16; L = [(cx + a[0] * z0, cy + a[1] * z0 * sq), G(a), G(b), G(c)]; arms[n] = (L, tuple(z * k for z in ((14., 12.4, 9.4, 5.2) if leg else (14., 10.6, 7., 5.8))))
    # one single body: the five arms melt into each other
    def body(which, lo=0., heart=True):
        T = {n: tube(*arms[n], 44) for n in which}; e = sum(np.exp(-7 * np.minimum(T[n][3], 8)) for n in which)
        if heart: e = e + np.exp(-7 * np.minimum(ball(cx, cy, 1, 1)[0] * 0 + np.hypot((X - cx) / (19.5 * k), (Y - cy) / (18.6 * k * sq ** .7)), 8))
        m = (-np.log(e + 1e-30) / 7 < 1) & (Y < GROUND + .6); net = np.abs(noise(X * .20 + 3, Y * .20, 5) - .5) < .055; f.part(m, SKIN, relief(m, 9) + lo + .10 * (noise(X * .3, Y * .3, 8) - .5) + .12 * net * (relief(m, 9) > .3)); return m
    def detail(n, lo=0.):                                          # the groove of the arm, two rows of suckers, and a row of warts at each edge
        L, w = arms[n]; j = names.index(n); t = np.linspace(.30, .93 if p['fists'][j] < 1 else .84, 9); q = curve(L, t); q2 = curve(L, t + .02); W_ = np.interp(t, np.linspace(0, 1, 4), w)
        f.limb([tuple(z) for z in q[::2]], tuple(z * .46 for z in W_[::2]), SOLE, .02 + lo, n=40, line=SKIN[1]); f.stroke([tuple(z) for z in q], SOLE[0], .7)
        for i in range(9):
            a = math.atan2(q2[i][1] - q[i][1], q2[i][0] - q[i][0]); nx, ny = -math.sin(a), math.cos(a); r = W_[i]
            for s in (-1, 1):
                x, y = q[i][0] + nx * r * .40 * s, q[i][1] + ny * r * .40 * s; f.orb(x, y, 1.5, 1.5, CUP, .25, line=SOLE[1])
                if i % 2 == (s > 0): x, y = q[i][0] + nx * r * .80 * s, q[i][1] + ny * r * .80 * s; f.flat((np.abs(X - x) < 1.05) & (np.abs(Y - y) < .8) & f.solid, SKIN[5])
    def fist(n, L=None, R=0., Z0=SKIN, s=1):                        # the tip rolled up on itself: a fist, for want of fingers
        if L is None: j = names.index(n); R, L, s = p['fists'][j], arms[n][0], CURL[j]
        if R < 1: return
        q = curve(L, .97); b = curve(L, .86); a = math.atan2(q[1] - b[1], q[0] - b[0]); c, sn = math.cos(a), math.sin(a); K = lambda *Z: [(q[0] + (u * c - v * s * sn) * R / 9, q[1] + (u * sn + v * s * c) * R / 9) for u, v in Z]
        m = f.form(K((-5, -5), (0, -8.6), (6, -8.6), (10, -5), (11, 0), (9.6, 5), (5, 8.4), (-1, 8.6), (-6, 5)), Z0, 6, .10)
        f.stroke(K((-4, 4.4), (1, 6), (6, 4.4), (7.6, 0), (5, -3.6), (1, -3.6), (-.6, -.6), (1.6, 1.4)), Z0[0], .8, m)
        for u, v in ((8.6, -4.6), (9.6, 0), (8, 4.6)): z = K((u, v))[0]; f.orb(z[0], z[1], 1.7 * R / 9, 1.7 * R / 9, CUP, .2, line=Z0[1])
    behind = [n for n in names if n not in p['over']]
    if p['six']:                                                   # one more, pink and brand new
        L = [G(q) for q in p['six']]; g = p['grow']; w6 = (10.5 * g, 8.6 * g, 6.4 * g, 5.4 * g); f.limb(L, w6, NEW, -.08, lambda q, d: .16 * (noise(X * .4, Y * .4, 3) - .5), n=60); f.limb([tuple(curve(L, t)) for t in (.3, .5, .7, .86)], tuple(z * .46 for z in w6), SOLE, .14, n=40, line=NEW[1])
        for t in np.linspace(.32, .84, 7):
            q, q2 = curve(L, t), curve(L, t + .02); a = math.atan2(q2[1] - q[1], q2[0] - q[0]); z = .42 * np.interp(t, (0, .33, .67, 1), w6)
            for v in (-1, 1): f.orb(q[0] - math.sin(a) * z * v, q[1] + math.cos(a) * z * v, 1.4 * g, 1.4 * g, CUP, .28, line=SOLE[1])
        fist('', L, 8.8 * g, NEW, -1)
    body(behind)
    for n in behind: detail(n)
    for n in behind: fist(n)
    # studs on the wrist of the good hand
    def band(n):
        L, w = arms[n]; q, q2 = curve(L, .70), curve(L, .73); a = math.atan2(q2[1] - q[1], q2[0] - q[0]); c, s = math.cos(a), math.sin(a); r = np.interp(.70, np.linspace(0, 1, 4), w) + .8; K = lambda *Z: [(q[0] + u * c - v * s, q[1] + u * s + v * c) for u, v in Z]
        f.form(K((-3, -r), (3, -r), (4, 0), (3, r), (-3, r), (-2, 0)), LEATHER, 3, .15)
        for v in (-.66, 0, .66): z = K((.6, v * r))[0]; f.orb(z[0], z[1], 1.5, 1.5, STUD, .2)
    if 'near' in behind: band('near')
    # the face, on the side that sticks to things
    r = p['turn']; c, s = math.cos(r), math.sin(r); K = lambda *Z: [(cx + (q[0] * c - q[1] * s) * k, cy + (q[0] * s + q[1] * c) * k * sq) + tuple(q[2:]) for q in Z]; j = p['jaw']; b = p['brow']
    f.form(K((-15, 1), (-14, 10 + 3 * j), (-7, 14.6 + 5 * j), (3, 14 + 5 * j), (10, 9 + 3 * j), (11, 1), (0, -2)), SKIN, 6, .06, .1)                     # a jaw like a drawer
    f.flat(ring(K((-13, 2.4), (-11.6, 7 + 4 * j), (-5, 9.2 + 6 * j), (3, 8.4 + 6 * j), (8, 5 + 3 * j), (9, .6), (-1, 2))), MAW[0])
    if j > .4: f.form(K((-8, 7 + 5 * j), (-3, 4 + 4 * j), (3, 6 + 5 * j), (0, 8.6 + 6 * j), (-6, 8.6 + 6 * j)), MAW, 2, .5)
    f.teeth(K((-12, 7.2 + 4.6 * j))[0], K((7.4, 5.4 + 4 * j))[0], 6, -4.4 - .4 * j, TOOTH, .95, .95, 2.); f.teeth(K((-11.6, 2.4))[0], K((7.6, 1.4))[0], 6, 2. + 1.4 * j, TOOTH, .8)
    g = K((-7.2, 7.2 + 5 * j), (-6.8, 2 + 5 * j), (-4, 2 + 5 * j), (-4, 8 + 5.4 * j)); f.slab(g, GOLD, .8, .3)
    for x, z, sl in ((-8.6, 4.2, .5), (3.4, 4.8, -.45)):
        q = K((x, -6.4))[0]; f.flat(np.hypot((X - q[0]) / (z + 1.6), (Y - q[1]) / ((z + .8) * sq)) < 1, SKIN[0]); f.eye(q[0], q[1], z, z * .9 * sq, GAZE, p['eyes'], sl * (1 + .4 * b) + r * .7, SKIN[0], look=p['look']); f.flat((np.hypot(X - q[0] - p['look'][0], Y - q[1] - p['look'][1]) < 1.35) & (np.abs(Y - q[1]) < 3 * p['eyes']), SKIN[0])
    f.form(K((-15, -11.6 - .8 * b), (-9, -13), (-3, -9.4 + 1.2 * b), (3, -12.6), (10, -13 - .6 * b), (12, -9.6 - 1.4 * b), (5, -8.4), (-2.4, -4.6 + 1.6 * b), (-8, -8.2), (-14, -8.6 - 1.4 * b)), SKIN, 3, .16)                 # one eyebrow for both eyes
    f.stroke(K((7.4, -13), (6.6, -8), (8.6, -2)), SOLE[2], .8); [f.stroke(K((6 + u, -10 + 3 * v), (9.4 + u, -10.6 + 3 * v)), SOLE[2], .5) for u, v in ((-.4, 0), (-.2, 2.2))]
    for n in p['over']: body([n], .05, False); detail(n, .05); fist(n); n == 'near' and band(n)
    for x, y, z in p['drops']: f.orb(CX + x, min(GROUND - z * .6, GROUND + y), z, z, TOOTH if z < 1.7 else GOLD, .2)
    f.p = p; return f
def idle(i):
    t, b, l, l2, l3 = sway(i); hit = max(0, math.sin(tau * (2 * t - .1))) ** 2 * (.45 < t < 1.); wg = 2.2 * l                                     # he shifts his weight from one arm to the other, and shakes a fist at her
    M = lambda q, dx, dy: (q[0] + dx, q[1] + dy); B = BASE
    return figure(c=(1 + wg, -45 - 1.1 * b), top=(M(B['top'][0], .6 * l2, 0), M(B['top'][1], 2 * l2, .8 * l3), M(B['top'][2], 2.6 * l3, 2.4 * l2)), near=(M(B['near'][0], 0, -.6 * b), M(B['near'][1], 0, 1.4 * hit - .8 * l2), M(B['near'][2], -3 * hit, 1.2 * l2 + 3.4 * hit)), far=(M(B['far'][0], 0, -.6 * b), M(B['far'][1], .6 * l2, .8 * l2), M(B['far'][2], l3, -1.4 * l3)),
        legn=(M(B['legn'][0], -.3 * wg, 0), M(B['legn'][1], -.8 * wg, 0), M(B['legn'][2], -wg, 1.1 * b)), legf=(M(B['legf'][0], -.3 * wg, 0), M(B['legf'][1], -.8 * wg, 0), M(B['legf'][2], -wg, 1.1 * b)), turn=.05 * l, eyes={6: .4, 7: .1, 8: .5}.get(i, .85), jaw=.18 * hit, look=(-1 + .4 * l3, .2))
def feet(c, a=(-27., -4.), b=(31., -4.), k=0.): return dict(c=c, legn=((-9 - k, 17), ((a[0] - c[0]) * .62 - 1, (a[1] - c[1]) * .74), (a[0] - c[0], a[1] - c[1])), legf=((12 + k, 17), ((b[0] - c[0]) * .62 + 1, (b[1] - c[1]) * .74), (b[0] - c[0], b[1] - c[1])))      # both feet stay where they are while the rest of him goes
def wheel(c, r, lag, long=(43, 43, 43, 43, 43)): return dict(c=c, turn=r, **{n: tuple((q * math.cos(a0 + r + lag * u), q * math.sin(a0 + r + lag * u)) for q, u in ((21, 0), (z * .78, .45), (z, 1))) for (n, a0), z in zip((('top', -1.57), ('near', -2.83), ('far', -.31), ('legn', 2.2), ('legf', .94)), long)})
AT = steps(BASE, None, dict(feet((6, -42)), top=((6, -23), (8, -38), (-6, -43)), near=((-19, -9), (-30, -4), (-34, -20)), far=((21, -4), (33, 5), (40, -9)), turn=.08, brow=.9), dict(feet((13, -38)), top=((12, -21), (22, -34), (12, -44)), near=((-15, -13), (-24, -20), (-16, -34)), far=((21, 2), (35, 9), (44, -3)), turn=.22, brow=1.2, jaw=.2), dict(feet((17, -42), (-34, -16)), top=((17, -18), (32, -27), (30, -42)), near=((-9, -20), (-12, -36), (2, -44)), far=((20, 9), (33, 19), (44, 10)), turn=.42, jaw=.5, eyes=1.),
    dict(wheel((-20, -62), -2.35, .55), jaw=1., eyes=1.1, fists=(9.5, 10, 9, 0, 0)), dict(c=(-46, -40), turn=-.30, top=((-17, -15), (-37, -13), (-51, 2)), near=((-19, 6), (-34, 16), (-42, 28)), far=((9, -21), (3, -38), (-14, -44)), legn=((-2, 18), (-4, 29), (-12, 36)), legf=((18, 10), (34, 16), (49, 12)), fists=(12, 10.5, 8.6, 0, 0), jaw=.7, eyes=1., drops=()),
    dict(c=(-47, -41), turn=-.16, near=((-20, -4), (-38, -6), (-54, -10)), top=((-6, -24), (-18, -37), (-33, -33)), far=((20, -9), (30, -22), (22, -36)), legn=((-6, 18), (-14, 30), (-20, 37)), legf=((16, 14), (28, 24), (40, 26)), fists=(7.5, 12, 8.6, 0, 0)), dict(c=(-28, -50), turn=.10, near=((-20, -9), (-31, -16), (-40, -30)), top=((2, -24), (-4, -39), (-19, -44)), far=((21, -3), (33, 6), (41, -6)), legn=((-10, 17), (-20, 28), (-20, 41)), legf=((12, 17), (18, 32), (30, 38)), fists=BASE['fists'], jaw=.2, eyes=.9), dict(feet((-9, -42), (-32, -4), (22, -4)), near=((-20, -6), (-32, 2), (-40, -14)), turn=.04, jaw=.05, brow=.8), dict(feet((-1, -44), (-28, -4), (30, -4)), top=((3, -24), (-1, -39), (-16, -41)), near=((-20, -7), (-32, 4), (-41, -11)), far=BASE['far'], turn=0., jaw=0., brow=.6, eyes=.85))
def attack(i):
    if i == 0: return idle(0)
    f = figure(**AT[i])
    if i == 3: dust(f, CX + 40, GROUND - 1, 5, 9, .7, 3)
    if i == 4: [sweep(f, CX - 20, GROUND - 62, 52 - 5 * n, 5.6 + 1.257 * n, 4.7 + 1.257 * n, 5, 1. - .1 * n, HIT) for n in range(5)]
    if i == 5: f.glow(blast(CX - 104, GROUND - 32, 20, 1., 4) * (~f.solid), HIT); f.glow(blast(CX - 96, GROUND - 8, 13, .8, 7) * (~f.solid), HIT); dust(f, CX - 70, GROUND - 1, 7, 24, 1., 2)
    if i == 6: f.glow(blast(CX - 108, GROUND - 50, 19, .95, 8) * (~f.solid), HIT); f.glow(blast(CX - 104, GROUND - 26, 14, .4, 5) * (~f.solid), HIT); dust(f, CX - 70, GROUND - 2, 7, 28, .6, 2)
    return f
CT = steps(BASE, None, dict(feet((1, -42)), near=((-20, -2), (-31, 8), (-32, -6)), far=((21, -2), (31, 8), (30, -7)), top=((2, -24), (-5, -37), (-20, -32)), eyes=.6, brow=1., jaw=.1, turn=-.04), dict(feet((1, -37), k=3), near=((-20, 3), (-32, 10), (-28, -3)), far=((21, 3), (33, 9), (28, -4)), top=((-2, -23), (-12, -34), (-26, -26)), eyes=.12, brow=1.3, jaw=.3, six=((10, -12), (15, -19), (18, -23), (20, -26)), grow=.45), dict(feet((2, -36), k=3), turn=.05, six=((10, -12), (17, -21), (21, -26), (22, -30)), grow=.72, jaw=.45),
    dict(feet((0, -52), (-24, -5), (28, -5)), near=((-20, -10), (-33, -14), (-44, -26)), far=((22, -2), (36, 4), (48, -2)), top=((-4, -24), (-16, -36), (-32, -36)), six=((11, -14), (22, -27), (34, -38), (39, -52)), grow=1.25, eyes=1.15, brow=-.4, jaw=.9, look=(1., -.8), turn=-.05), dict(feet((0, -46)), near=((-20, -8), (-35, -7), (-33, -23)), far=((21, 0), (34, 8), (26, 16)), six=((11, -14), (27, -24), (42, -26), (39, -42)), grow=1.12, look=(1.6, -.8), jaw=.5, brow=.2, eyes=1.), dict(feet((0, -44)), near=((-20, -7), (-36, -4), (-36, -21)), six=((11, -14), (27, -22), (43, -23), (42, -39)), grow=1.06, jaw=.7), dict(feet((0, -46)), near=((-20, -8), (-35, -7), (-32, -24)), six=((11, -14), (27, -24), (42, -27), (38, -43)), grow=1.12, look=(-1.2, .2), brow=.8), dict(feet((1, -44)), near=((-20, -7), (-35, -2), (-38, -18)), jaw=.4, six=((11, -14), (25, -24), (38, -30), (36, -44)), grow=1.),
    dict(feet((1, -43)), near=((-20, -7), (-33, 3), (-40, -11)), far=((21, -5), (33, 4), (36, -11)), top=((0, -24), (-8, -38), (-23, -38)), six=((10, -12), (19, -22), (26, -28), (28, -36)), grow=.66, jaw=.1), dict(feet((1, -44)), top=((2, -24), (-4, -39), (-19, -40)), far=BASE['far'], six=((10, -12), (14, -18), (16, -21), (17, -24)), grow=.36, jaw=0., brow=.6, eyes=.85), None)
def cast(i):
    if i in (0, 11): return idle(0)
    f = figure(**CT[i]); q = i - 4
    if 0 <= q <= 4: x, y = CX + 30, GROUND - 78; an = np.arctan2(Y - y, X - x); d = np.hypot(X - x, Y - y); f.glow(np.where((np.abs(np.sin(an * 5 + q * .3)) * d < 1.5) & (d > 20 + 4 * q) & (d < 32 + 5 * q), .95 - .16 * q, 0) * (~f.solid), HIT)
    return f
HT = steps(BASE, dict(feet((9, -47), (-25, -8)), turn=.34, near=((-21, -3), (-37, -1), (-51, -9)), top=((-2, -24), (-14, -37), (-31, -36)), far=((18, -13), (25, -28), (15, -40)), eyes=.2, brow=-.8, jaw=1., drops=((-20, -64, 1.6), (-26, -50, 2.))), dict(feet((17, -49), (-18, -16)), turn=.5, near=((-20, 1), (-35, 8), (-50, 6)), top=((-3, -24), (-18, -34), (-34, -30)), far=((14, -17), (15, -34), (2, -43)), eyes=.15, drops=((-32, -70, 1.6), (-40, -46, 2.))), dict(feet((13, -43), (-24, -4), (34, -4)), turn=.2, near=((-20, 3), (-32, 14), (-42, 6)), top=((3, -24), (0, -39), (-13, -46)), far=((21, -7), (31, -16), (34, -30)), eyes=.5, brow=.2, jaw=.5, drops=((-44, -50, 1.6), (-54, -20, 2.))), dict(feet((7, -41)), turn=-.05, near=((-20, -3), (-33, 6), (-38, -8)), top=((6, -24), (8, -39), (-7, -45)), far=((21, -5), (33, 4), (39, -11)), eyes=.7, brow=1.2, jaw=.2, drops=((-54, -1, 1.6), (-66, -1, 2.))),
    dict(feet((3, -44)), turn=0., near=((-20, -7), (-32, 4), (-42, -9)), top=((4, -24), (1, -39), (-14, -42)), far=BASE['far'], jaw=.1, drops=()), dict(feet((1, -45)), top=BASE['top'], near=BASE['near'], jaw=0., brow=.8, eyes=.85), None)
def hurt(i): return idle(0) if i == 6 else figure(**HT[i])
DT = steps(BASE, dict(HT[0]), dict(HT[1]), dict(feet((11, -47)), turn=.12, near=((-21, -4), (-36, -6), (-46, -20)), top=((4, -24), (6, -40), (20, -44)), far=((22, -5), (37, -5), (48, -18)), eyes=1.2, brow=-.9, look=(0, 0), jaw=1.2, drops=()), dict(feet((2, -44)), turn=-.22, near=((-21, 3), (-32, 15), (-34, 28)), top=((-4, -24), (-16, -34), (-30, -24)), far=((21, 0), (33, 10), (36, 24)), eyes=1., look=(-1.4, .8), jaw=.8), dict(feet((9, -40), (-29, -4), (36, -4), 2), turn=.24, near=((-20, 6), (-28, 20), (-26, 33)), top=((9, -22), (21, -30), (31, -18)), far=((21, 4), (32, 17), (36, 31)), eyes=.8, look=(1.4, .8), jaw=.6),
    dict(feet((6, -31), (-34, -4), (42, -4), 4), turn=-.12, near=((-21, 6), (-34, 16), (-44, 25)), top=((-3, -23), (-13, -33), (-28, -28)), far=((21, 6), (35, 15), (46, 24)), eyes=.6, look=(0, 1.), jaw=.9), dict(wheel((4, -23), -.10, .0, (36, 45, 45, 44, 44)), sq=.74, eyes=.5, jaw=1.1, brow=-.6, drops=((-26, -44, 2.),)), dict(wheel((3, -17), -.06, .0, (40, 50, 50, 48, 48)), sq=.50, jaw=.9, eyes=.4, fists=(6, 8.6, 8, 0, 0), drops=((-46, -34, 2.),)), dict(wheel((3, -18), -.06, .12, (40, 51, 51, 48, 48)), sq=.46, eyes=.3, jaw=.6, drops=((-62, -14, 2.),)), dict(wheel((3, -15), -.06, .22, (38, 50, 50, 47, 47)), sq=.42, eyes=.15, jaw=.5, drops=((-72, -1, 2.),)), dict(wheel((3, -15), -.06, .34, (34, 46, 46, 44, 44)), sq=.42, eyes=.04, drops=((-76, -1, 2.),)))
def death(i):
    f = figure(**DT[min(i, len(DT) - 1)])
    if i in (7, 8): dust(f, CX + 3, GROUND - 1, 11, 52, 1.1 - .4 * (i - 7), 4)
    f.gone = {11: .10, 12: .27, 13: .47, 14: .68, 15: .90, 16: 9}.get(i, 0); return f
CLIPS = dict(idle=(idle, 24), attack=(attack, 10), cast=(cast, 12), hurt=(hurt, 7), death=(death, 17)); STRIKES = dict(attack=[5]); VOICE, LIGHT, BITS = 'kraken', HIT, SKIN
