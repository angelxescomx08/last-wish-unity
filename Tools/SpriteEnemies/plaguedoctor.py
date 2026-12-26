"""Doctor de la Peste: it has never cured anybody. It keeps the fever in a censer and is generous with it."""
import kit; CANVAS = kit.BIG; kit.canvas(*CANVAS)
from kit import *
COAT = ramp('100f18', '1f1f2e', '34364a', '51566e', '7c849c'); HAT = ramp('0d0b14', '1d1a28', '35303f', '574e5c'); BEAK = ramp('4a3a36', '8c7356', 'c9b083', 'efe0b6', 'fffbe2'); GAS = ramp('16301a', '2c6b2a', '6cc23a', 'c8f36a', 'fbffd6'); BRASS = ramp('2e1a14', '6e4420', 'b98132', 'efc95e', 'fff3b8'); GLOVE = ramp('21131a', '46242c', '7a3f3c', 'aa6a52'); MIST = ramp('1c3322', '2f5a2e', '55913a', '93c455'); RED = ramp('3f0d1e', '86202d', 'cc443b')
PALETTE = COAT + HAT + BEAK + BRASS + GLOVE + MIST + RED
#  cane: angle and length out of the front hand; cen: where the censer hangs, from its tip
BASE = dict(x=0, y=0, lean=0., sh=(0, -66), hem=[(-24, 0), (-12, 2), (2, 1), (15, 2), (27, 0)], head=(-6, -82, 0.), armF=[(-11, -64), (-22, -56), (-28, -46), (-37, -44)], armB=[(12, -64), (23, -57), (27, -46), (20, -37)], cane=-1.72, cl=33, cen=(-3, 15), vial=1, eyes=1., cape=0., gas=(), lit=.7, bow=0.)
def figure(**kw):
    p = dict(BASE); p.update(kw); f = Fig(); ox, oy, L = CX + p['x'], GROUND - p['y'], p['lean']; at = lambda q: (ox + q[0] + L * -q[1] / 66., min(GROUND - 1, oy + q[1]))
    # back arm and the vial
    B = [at(q) for q in p['armB']]; f.limb(B, (6., 5.6, 5.4, 6.4), COAT, -.14, lambda q, d: .08 * np.sin(q * 20)); e = B[-1]; f.orb(e[0] - 2, e[1] + 2, 3.8, 3.5, GLOVE, .0)
    if p['vial']: x, y = e[0] - 6, e[1] - 3; f.orb(x, y, 4.6, 4.8, COAT, .1); f.glow(np.where(np.hypot(X - x, (Y - y)) < 3.9, (.95 - np.hypot(X - x + 1, Y - y - 1) * .13) * (Y > y - 1.6), 0), GAS); f.slab([(x - 1.6, y - 8), (x + 1.6, y - 8), (x + 1.6, y - 4), (x - 1.6, y - 4)], COAT, .8); f.slab([(x - 2, y - 10), (x + 2, y - 10), (x + 2, y - 7.6), (x - 2, y - 7.6)], GLOVE, .8)
    # the coat
    s = at(p['sh']); H_ = [(ox + q[0], min(GROUND + 1, oy + q[1])) for q in p['hem']]; W0 = at((0, -40)); f.robe([at((-9, -44)), at((0, -46)), at((10, -44))], H_, COAT, 6, .0, 3., 2); 
    m = f.form([at((-12, -66)), at((0, -70)), at((13, -66)), at((14, -54)), at((11, -42)), at((0, -39)), at((-10, -42)), at((-13, -54))], COAT, 8, .04, .08, 1); f.limb([at((-10.5, -43)), at((0, -41)), at((11.5, -43))], (2., 2.2, 2.), GLOVE, .1); z = at((-3, -41)); f.slab([(z[0] - 2.6, z[1] - 2.6), (z[0] + 2.6, z[1] - 2.6), (z[0] + 2.6, z[1] + 2.6), (z[0] - 2.6, z[1] + 2.6)], BRASS, .75)
    for k in range(4): z = at((-3.5, -62 + k * 5.5)); f.orb(z[0], z[1], 1.3, 1.3, BRASS, .15)
    for k, (a, b) in enumerate(((7, -37), (11, -36))): z = at((a, b)); f.slab([(z[0] - 1.6, z[1] - 1), (z[0] + 1.6, z[1] - 1), (z[0] + 1.6, z[1] + 5), (z[0] - 1.6, z[1] + 5)], (RED, BRASS)[k], .7)
    f.stroke([at((-3, -40)), (ox + H_[1][0] * 0 - 3, oy - 20), (H_[1][0] + 5, H_[1][1] - 3)], COAT[0], .8)
    # head: hood, glass eyes, the beak
    hx_, hy_ = at(p['head'][:2]); r = p['head'][2]; c, k = math.cos(r), math.sin(r); R = lambda a, b: (hx_ + a * c - b * k, hy_ + a * k + b * c)
    h = f.form([R(-8, -8), R(2, -11), R(10, -7), R(12, 3), R(10, 12), R(0, 14), R(-8, 11), R(-10, 1)], COAT, 7, .02)
    f.form([R(-9, -5), R(-3, -7), R(1, -3), R(1, 5), R(-4, 8), R(-14, 9.5), R(-24, 13.5), R(-32, 19.5) + (1,), R(-26, 9), R(-17, 1.5)], BEAK, 6, .06, .10, 3); f.stroke([R(-31, 18.6), R(-20, 9), R(-8, 5), R(0, 4)], BEAK[0], .7); 
    for a in (-14, -19): f.stroke([R(a, 1.5 + (-14 - a) * .5), R(a + 1, 6 + (-14 - a) * .4)], BEAK[1], .6)
    q = R(-4, -1.6); f.orb(q[0], q[1], 5., 5., BRASS, .1); f.eye(q[0] - .4, q[1] + .1, 3.7, 3.7, GAS, p['eyes'], 0, COAT[0]); f.light[(np.hypot(X - q[0] + 1.6, Y - q[1] + 1.4) < 1.) & f.lit] = GAS[4]
    # collar cape over the shoulders
    cp = p['cape']; f.form([at((-15 - cp, -62)), at((-9, -70)), at((0, -72)), at((10, -70)), at((17 + cp, -62)), at((19 + cp * 1.6, -52 - cp)), at((9, -55)), at((1, -52)), at((-8, -55)), at((-18 - cp * 1.6, -52 - cp))], COAT, 5, .10, .1, 5)
    # hat
    f.form([R(-9, -8), R(-8, -20), R(0, -22), R(8, -20.5), R(10, -8)], HAT, 6, .08); f.limb([R(-9, -10), R(0, -8.6), R(10, -10)], (1.7, 1.7, 1.7), RED, .1); f.form([R(-22, -6), R(-10, -10), R(1, -9), R(12, -10), R(23, -7), R(12, -4), R(0, -3.6), R(-12, -3.8)], HAT, 3, .16)
    # front arm, cane and censer
    F_ = [at(q) for q in p['armF']]; e = F_[-1]; a = p['cane']; tip = (e[0] + math.cos(a) * p['cl'], e[1] + math.sin(a) * p['cl']); butt = (e[0] - math.cos(a) * (62 - p['cl']) * .55, e[1] - math.sin(a) * (62 - p['cl']) * .55); f.limb([butt, e, tip], (1.7, 1.7, 1.6), GLOVE, .05); f.orb(tip[0], tip[1], 2.6, 2.6, BRASS, .15)
    tip = (tip[0], min(GROUND - 2, tip[1])); q = (tip[0] + p['cen'][0], min(GROUND - 8, tip[1] + p['cen'][1])); n = 6
    for j in range(1, n): z = (tip[0] + (q[0] - tip[0]) * j / n, tip[1] + (q[1] - tip[1]) * j / n + math.sin(math.pi * j / n) * 1.5); f.orb(z[0], z[1], 1.1, 1.1, BRASS, .1)
    b = math.atan2(p['cen'][1], p['cen'][0]) - 1.57; Q = lambda u, v: (q[0] + u * math.cos(b) - v * math.sin(b), q[1] + u * math.sin(b) + v * math.cos(b)); f.form([Q(-2, -4), Q(2, -4), Q(6.4, 1), Q(5.4, 7), Q(0, 10), Q(-5.4, 7), Q(-6.4, 1)], BRASS, 5, .02); z = Q(0, 3); d = np.hypot(X - z[0], Y - z[1]); f.glow(np.where((d < 4.6) & (np.abs((np.arctan2(Y - z[1], X - z[0]) * 5 / tau) % 1 - .5) < .33), (1.1 - d * .12) * p['lit'], 0), GAS); f.slab([Q(-1.6, -7), Q(1.6, -7), Q(3, -4), Q(-3, -4)], BRASS, .8)
    f.limb(F_, (6.4, 6., 5.8, 7.4), COAT, .06, lambda q, d: .08 * np.sin(q * 20)); f.orb(e[0], e[1], 4.4, 4.2, GLOVE, .06)
    if p['gas']: f.smoke([(ox + x, oy + y, r_, v) for x, y, r_, v in p['gas']], MIST, seed=3)
    f.cen = q; f.p = p; return f
def idle(i):
    t, b, l, l2, l3 = sway(i); f = figure(lean=.6 * b, y=0, head=(-6 - .6 * l, -82 - .7 * b, .03 * l2 - .02), cape=.5 * l, armF=[(-11, -64), (-22, -56 - .4 * b), (-28, -46 - .8 * l), (-37, -44 - 1.1 * l)], armB=[(12, -64), (23, -57 - .4 * b), (27, -46 - .7 * l), (20, -37 - 1. * l2)], cen=(-3 + 3. * l2, 15), hem=[(-24 + .5 * l3, 0), (-12 + 1.2 * l3, 2), (2 + 1.2 * l3, 1), (15 + 1. * l3, 2), (27 + .4 * l3, 0)], lit=.7 + .2 * l2, eyes={12: .4, 13: .1, 14: .5}.get(i, 1.),
        gas=[(-52 + 4 * math.sin(k * 2.1 + tau * t) + 3 * l2, -64 - ((t + k / 4) % 1) * 34, (1 - abs(((t + k / 4) % 1) * 2 - .9)) * 5.2, .95) for k in range(4)])
    return f
AT = steps(BASE, None, dict(lean=5, head=(-3, -82, .08), armF=[(-10, -65), (-18, -62), (-17, -54), (-22, -50)], cane=-2.3, cl=26, cen=(6, 13), cape=1), dict(x=4, lean=10, head=(0, -81, .16), armF=[(-8, -65), (-8, -62), (4, -56), (-2, -52)], cane=-2.9, cl=34, cen=(9, 11), cape=2.4, armB=[(12, -65), (24, -62), (32, -54), (30, -44)], eyes=1.2), dict(x=5, lean=12, head=(1, -81, .18), armF=[(-7, -65), (-2, -61), (10, -55), (5, -51)], cane=-3.05, cen=(13, 7)), dict(x=-10, lean=-13, head=(-14, -79, -.18), armF=[(-14, -62), (-28, -57), (-40, -51), (-52, -47)], cane=-3.25, cl=42, cen=(-4, -12), cape=-1.5, armB=[(10, -64), (22, -67), (30, -62), (34, -54)], hem=[(-18, 0), (-4, 2), (11, 1), (25, 2), (38, -1)], lit=1.1, eyes=1.3), dict(x=-11, lean=-14, armF=[(-14, -62), (-28, -56), (-40, -49), (-51, -44)], cen=(-13, 4), cape=-1.), dict(x=-8, lean=-9, head=(-11, -80, -.12), armF=[(-13, -63), (-26, -57), (-36, -50), (-46, -46)], cane=-3.0, cl=38, cen=(-6, 14), cape=1, hem=[(-26, 0), (-13, 2), (3, 1), (18, 2), (32, 0)]), dict(x=-5, lean=-4, head=(-8, -81, -.04), armF=[(-12, -64), (-24, -56), (-32, -47), (-41, -44)], cane=-2.4, cl=35, cen=(5, 14), lit=.9, armB=BASE['armB']), dict(x=-2, lean=-1, head=(-6, -82, 0.), armF=BASE['armF'], cane=-1.95, cl=33, cen=(-7, 13), hem=BASE['hem'], eyes=1., cape=0), None)
def attack(i):
    if i in (0, 9): return idle(0)
    f = figure(**AT[i])
    if i in (4, 5, 6):
        x, y = f.cen; k = i - 4; f.smoke([(x - 6 + math.cos(j * 2.3) * (6 + 5 * k), y + math.sin(j * 1.7) * (5 + 4 * k), (7 - 1.6 * k) * (.7 + .3 * (j % 2)), 1.) for j in range(7)], MIST, seed=k + 5)
        if k == 0: f.glow(np.maximum(0, blast(x - 3, y, 15, 1.2, 3)) * ~f.solid, GAS); sparks(f, [(x - 14, y - 9, 1.2), (x - 17, y + 3, 1.2), (x - 8, y + 13, .8), (x - 4, y - 15, .8)], GAS)
    return f
#  the great swing: the censer goes all the way round
def heavy(i):
    if i in (0, 11): return idle(0)
    A = [None, 1.0, .4, -.6, -1.5, -2.6, -3.55, -4.1, -4.5, -4.7, -4.75][i]; P = [None, dict(lean=2, cape=.5), dict(lean=6, x=3, cape=1.5), dict(lean=8, x=4, cape=2.5), dict(lean=4, x=0, cape=3), dict(lean=-6, x=-6, cape=1), dict(lean=-13, x=-11, cape=-1), dict(lean=-12, x=-11, cape=-1.5), dict(lean=-7, x=-7, cape=0), dict(lean=-3, x=-4, cape=.8), dict(lean=-1, x=-1, cape=.3)][i]
    ang = {1: -1.3, 2: -.8, 3: -1.1, 4: -1.7, 5: -2.4, 6: -3.0, 7: -3.3, 8: -2.9, 9: -2.3, 10: -1.9}[i]; ex, ey = {1: (-24, -52), 2: (-8, -60), 3: (2, -76), 4: (-14, -90), 5: (-36, -82), 6: (-49, -60), 7: (-49, -46), 8: (-46, -43), 9: (-42, -43), 10: (-39, -44)}[i]; L = 20 if 2 <= i <= 7 else 15
    f = figure(**P, armF=[(-11, -64), ((-11 + ex) / 2 - 3, (-64 + ey) / 2 + (5 if i > 5 or i < 3 else -4)), (ex * .8 - 2, ey * .8 - 12), (ex, ey)], cane=ang, cl=28, cen=(math.cos(A) * L, math.sin(-A if False else A) * L) if i < 6 else {6: (-19, 6), 7: (-12, 16), 8: (4, 15), 9: (-4, 15), 10: (-5, 14)}[i], head=(-6 + P['lean'] * -.1, -82, P['lean'] * .014), hem=[(-24 + P['lean'], 0), (-12 + P['lean'] * 1.3, 2), (2 + P['lean'], 1), (15 - P['lean'] * .3, 2), (27 - P['lean'] * .6, 0)], lit=1.2 if 3 <= i <= 7 else .8, eyes=1.25)
    x, y = f.cen
    if i in (4, 5, 6): sweep(f, CX - 6, GROUND - 62, 64, [0, 0, 0, 0, 5.2, 4.6, 3.9][i], [0, 0, 0, 0, 4.3, 3.7, 2.9][i], 13, [0, 0, 0, 0, .7, .9, 1.][i], GAS)
    if i in (6, 7, 8): dust(f, x - 4, y + 10, 9, (9, 15, 19)[i - 6], (1.1, .9, .5)[i - 6], 4, MIST, .9)
    return f
CT = steps(BASE, None, dict(lean=2, head=(-5, -81, .06), armB=[(12, -64), (22, -54), (20, -44), (8, -42)], cape=.5), dict(lean=5, head=(-3, -80, .12), armB=[(12, -64), (25, -58), (28, -48), (22, -42)], cape=1), dict(lean=8, head=(0, -82, .16), armB=[(12, -65), (24, -68), (31, -78), (25, -88)], armF=[(-11, -65), (-24, -62), (-33, -58), (-41, -58)], cane=-1.3, cape=2, eyes=1.2), dict(x=-4, lean=-6, head=(-10, -81, -.1), armB=[(10, -66), (12, -80), (-2, -90), (-18, -86)], cape=2.4, cane=-1.5), dict(x=-7, lean=-11, head=(-13, -79, -.16), armB=[(8, -65), (-4, -74), (-20, -72), (-33, -64)], vial=0, cape=.5, eyes=1.35, hem=[(-20, 0), (-7, 2), (8, 1), (22, 2), (35, 0)]), dict(armB=[(8, -65), (-4, -70), (-18, -65), (-29, -57)]), dict(x=-6, lean=-8, head=(-11, -80, -.1), armB=[(9, -65), (4, -62), (-6, -54), (-16, -50)], cape=0), dict(x=-4, lean=-4, head=(-8, -81, -.05), armB=[(11, -64), (18, -57), (16, -47), (6, -43)], hem=BASE['hem']), dict(x=-2, lean=-1, head=(-6, -82, 0), armB=[(12, -64), (22, -57), (24, -46), (14, -39)], armF=BASE['armF'], cane=-1.72, eyes=1.), dict(x=0, lean=0, armB=BASE['armB'], vial=1), None)
def cast(i):
    if i in (0, 11): return idle(0)
    f = figure(**CT[i])
    if i == 5: x, y = CX - 54, GROUND - 52; f.orb(x, y, 4.4, 4.6, COAT, .1); f.glow(np.where(np.hypot(X - x, Y - y) < 3.6, .9, 0), GAS); sweep(f, CX - 34, GROUND - 34, 34, 4.6, 3.9, 4, .6, GAS)
    if i >= 6 and i < 11: k = i - 6; dust(f, CX - 78, GROUND + 1, 11, (12, 20, 24, 26, 27)[k], (1.15, 1.15, .95, .65, .3)[k], 2, MIST, 1.3); 
    if i in (6, 7): f.glow(blast(CX - 76, GROUND - 6, (20, 25)[i - 6], (1.3, .7)[i - 6], i, .8), GAS)
    return f
HT = steps(BASE, dict(x=5, lean=10, head=(1, -81, .28), armF=[(-9, -65), (-22, -66), (-33, -63), (-42, -56)], cane=-1.2, cen=(-9, 12), armB=[(13, -65), (25, -68), (33, -75), (34, -85)], cape=3, eyes=.3), dict(x=10, lean=17, head=(5, -79, .42), armF=[(-7, -65), (-21, -70), (-33, -72), (-44, -68)], cane=-.9, cen=(-13, 7), armB=[(14, -65), (25, -72), (30, -82), (27, -92)], cape=4, eyes=.12, hem=[(-34, 0), (-20, 2), (-5, 1), (9, 2), (22, 0)]), dict(x=9, lean=11, head=(2, -80, .28), armF=[(-9, -64), (-22, -63), (-33, -60), (-42, -54)], cane=-1.2, cen=(-4, 14), armB=[(13, -65), (25, -66), (33, -70), (37, -78)], cape=2, eyes=.5), dict(x=6, lean=4, head=(-3, -82, .1), armF=[(-11, -64), (-22, -58), (-30, -50), (-39, -47)], cane=-1.5, cen=(5, 14), armB=[(12, -64), (24, -60), (31, -54), (30, -45)], cape=.6, eyes=.8, hem=[(-28, 0), (-15, 2), (0, 1), (14, 2), (27, 0)]), dict(x=3, lean=-1, head=(-7, -82, -.04), cane=-1.7, cen=(3, 15), armF=BASE['armF'], armB=[(12, -64), (23, -58), (28, -48), (24, -39)], cape=-.3, eyes=1.), dict(x=1, lean=0, hem=BASE['hem'], cen=(-5, 14), armB=BASE['armB'], cape=0.), None)
def hurt(i): return idle(0) if i == 6 else figure(**HT[i])
DT = steps(BASE, dict(HT[0]), dict(HT[1]), dict(x=9, lean=8, y=0, head=(-2, -80, .1), armF=[(-9, -64), (-14, -54), (-10, -46), (-2, -52)], cane=-.6, cl=20, cen=(4, 13), armB=[(12, -64), (18, -54), (10, -48), (0, -54)], vial=0, eyes=1.4, cape=1), dict(lean=2, sh=(0, -60), head=(-9, -74, -.2), eyes=1.1, armF=[(-11, -60), (-19, -48), (-15, -40), (-5, -46)], armB=[(12, -60), (20, -50), (14, -42), (3, -47)], hem=[(-26, 0), (-13, 2), (2, 1), (16, 2), (30, 0)]), dict(lean=-7, y=-8, head=(-13, -68, -.4), eyes=.8, cane=.2, cen=(6, 12)), dict(lean=-16, y=-18, head=(-17, -62, -.6), eyes=.6, armF=[(-12, -58), (-24, -46), (-29, -34), (-32, -22)], cane=2.9, cl=30, cen=(-9, 3), armB=[(10, -58), (16, -44), (16, -32), (18, -21)], hem=[(-30, -18), (-14, -16), (2, -17), (18, -16), (34, -18)]), dict(lean=-30, y=-30, head=(-22, -58, -.85), eyes=.4, armF=[(-14, -54), (-27, -44), (-34, -36), (-41, -31)], hem=[(-32, -30), (-14, -28), (4, -29), (22, -28), (38, -30)]), dict(lean=-44, y=-40, head=(-24, -56, -1.1), eyes=.25, cape=2, armF=[(-14, -50), (-28, -46), (-38, -43), (-47, -41)], armB=[(10, -52), (18, -45), (24, -42), (32, -41)], hem=[(-32, -40), (-14, -38), (4, -39), (24, -38), (42, -40)]), dict(lean=-50, y=-45, head=(-24, -54, -1.2), eyes=.15, cen=(-10, 2), lit=.4), dict(y=-46, eyes=.08, lit=.2))
def death(i):
    f = figure(**DT[min(i, 9)]); f.gone = {11: .10, 12: .27, 13: .47, 14: .68, 15: .90, 16: 9}.get(i, 0)
    if 6 <= i <= 14: k = i - 6; dust(f, CX - 30, GROUND + 1, 11, 16 + 4 * k, (.5, .8, 1., 1.05, 1., .85, .65, .45, .2)[k], 4, MIST, 1.1)
    return f
CLIPS = dict(idle=(idle, 24), attack=(attack, 10), heavy=(heavy, 12), cast=(cast, 12), hurt=(hurt, 7), death=(death, 17)); STRIKES = dict(attack=[4], heavy=[6], cast=[6])
