"""Barquero de los Muertos: he takes everybody across. First the coin."""
import kit; CANVAS = kit.SMALL; kit.canvas(*CANVAS)
from kit import *
ROBE = ramp('0e1420', '1b2a3a', '2d4456', '4a6a78', '7c9a9c'); BONE = ramp('4a3a46', '8a7468', 'c9b79a', 'efe6c8', 'fffdf0'); WOOD = ramp('17101a', '2f2028', '553a36', '80604a', 'ab8a62'); LAMP = ramp('123a4a', '1f8a96', '58d8c8', 'c2fff0', 'ffffff'); GOLD = ramp('3a2014', '8a5a28', 'd39a3a', 'f8d66e', 'fff3b8'); WATER = ramp('0c1c2c', '15364a', '2a6070', '6fb0b0'); IRON = ramp('14161f', '33384a', '666f84', 'a8b4c4')
PALETTE = ROBE + BONE + WOOD + GOLD + WATER + IRON
#  oar: where the front hand holds it, its angle; bob: the boat
BASE = dict(x=0, y=0, roll=0., lean=0., head=(-5, -71, .05), armF=[(-9, -60), (-20, -56), (-26, -47), (-24, -38)], armB=[(9, -60), (17, -54), (12, -45), (-4, -50)], oar=(-24, -40, 1.86), up=34, dn=44, lamp=0., eyes=1., jaw=0., coin=None, wake=0., hood=0.)
def figure(q=None, **kw):
    p = {**BASE, **(q or {}), **kw}; f = Fig(); ox, oy = CX + p['x'], GROUND - 4 - p['y']; r = p['roll']; c, s = math.cos(r), math.sin(r); D = lambda a, b: (ox + a * c - b * s, oy + a * s + b * c); L = p['lean']; at = lambda q: D(q[0] + L * -(q[1] + 12) / 55., q[1])
    # stern lamp, on its crook
    f.limb([D(26, -9), D(33, -28), D(31, -44), D(23, -45)], (1.8, 1.6, 1.5, 1.2), WOOD, -.05); z = D(23, -45); a = 1.57 + p['lamp']; q0 = (z[0] + math.cos(a) * 8, z[1] + math.sin(a) * 8); f.stroke([z, q0], IRON[1], .6, np.ones((H, W), bool)); f.slab([(q0[0] - 3, q0[1]), (q0[0] + 3, q0[1]), (q0[0] + 4.4, q0[1] + 3), (q0[0] - 4.4, q0[1] + 3)], IRON, .6); f.slab([(q0[0] - 4, q0[1] + 3), (q0[0] + 4, q0[1] + 3), (q0[0] + 3.2, q0[1] + 12), (q0[0] - 3.2, q0[1] + 12)], IRON, .2); f.glow(np.where((np.abs(X - q0[0]) < 3) & (np.abs(Y - q0[1] - 7.5) < 4), 1.05 - np.hypot(X - q0[0], Y - q0[1] - 8) * .16, 0), LAMP)
    # the oar: behind the boat, its blade in the water
    hx0, hy0, oa = p['oar']; h = at((hx0, hy0)); u = (math.cos(oa), math.sin(oa)); A, B = (h[0] - u[0] * p['up'], h[1] - u[1] * p['up']), (h[0] + u[0] * p['dn'], h[1] + u[1] * p['dn'])
    def oar():
        f.limb([A, h, B], (1.8, 1.9, 1.9), WOOD, .10, n=50); n = (-u[1], u[0]); E = lambda a, b: (B[0] + u[0] * a + n[0] * b, B[1] + u[1] * a + n[1] * b); f.form([E(-6, -1.6), E(0, -4), E(10, -4.6), E(15, 0), E(10, 4.6), E(0, 4), E(-6, 1.6)], WOOD, 3, .14, .15); f.stroke([E(-3, 0), E(11, 0)], WOOD[1], .6)
    if p.get('front') is None: oar()
    f.limb([at(q) for q in p['armB']], (5., 4.8, 4.6, 5.2), ROBE, -.14, lambda q, d: .08 * np.sin(q * 22)); e = at(p['armB'][-1]); hand(f, e, -2.6)
    # robe
    top = [at((-10, -60)), at((0, -65)), at((11, -60))]; hem = [at((-15, -9)), at((-6, -6)), at((4, -6)), at((14, -7)), at((20, -9))]; f.robe(top, hem, ROBE, 5, .03, 0, 1); f.limb([at((-10, -36)), at((1, -33)), at((13, -36))], (1.6, 1.6, 1.6), BONE, -.05, lambda q, d: .15 * (np.sin(q * 40) > 0)); 
    for k in range(3): z = at((-6 + k * 5, -30 + (k % 2) * 3)); f.orb(z[0], z[1], 2.4, 2.4, GOLD, .08); f.flat(np.hypot(X - z[0], Y - z[1]) < .8, GOLD[0])
    # head
    hx_, hy_ = at(p['head'][:2]); hr = p['head'][2] + r; hc, hs = math.cos(hr), math.sin(hr); R = lambda a, b: (hx_ + a * hc - b * hs, hy_ + a * hs + b * hc); w = p['hood']
    f.form([R(-9 - w, -8), R(-2, -14), R(7, -13), R(17 + w * 3, -9 - w * 2) + (1,), R(12, -2), R(13, 9), R(2, 15), R(-9, 12), R(-12, 2)], ROBE, 6, .06); face = ring([R(-9, -7), R(-1, -9), R(5, -4), R(5, 6), R(-2, 10), R(-9, 8), R(-10, 0)]); f.flat(face, ROBE[0])
    sk = f.form([R(-8.4, -4), R(-3, -7), R(3, -4), R(3.4, 2), R(-1, 5), R(-7, 5), R(-9, 1)], BONE, 5, .02, cut=face); f.eye(*R(-5.4, -.4), 2.5, 2.4, LAMP, p['eyes'], .1, ROBE[0], cut=sk); f.eye(*R(.9, -.4), 2.4, 2.4, LAMP, p['eyes'], -.1, ROBE[0], cut=sk); q1 = R(-3, 3); f.flat((np.abs(X - q1[0]) < 1.1) & (np.abs(Y - q1[1]) < 1.2), ROBE[0]); j = p['jaw']; f.form([R(-7, 5.4 + j * 2), R(-1, 5.6 + j * 2), R(1, 8 + j * 3), R(-4, 10 + j * 4), R(-7.4, 8.6 + j * 3)], BONE, 3, .0, cut=grow(face) if j < .1 else None); f.teeth(R(-7, 5.2), R(0, 5.2), 4, 2 + j, BONE, .95, .7)
    # the boat: prow to the left, a skull of a stag on it
    f.form([D(-44, -21) + (1,), D(-37, -13), D(-20, -9), D(6, -8), D(27, -10), D(35, -17) + (1,), D(34, -6), D(26, 3), D(4, 6), D(-20, 5), D(-35, -1)], WOOD, 7, .05, .1, 3); 
    for k in range(3): f.stroke([D(-38 + k * 4, -10 + k * 4.4), D(-14, -5 + k * 4), D(10, -4 + k * 4), D(32 - k * 3, -10 + k * 5)], WOOD[1], .6)
    f.limb([D(-43, -21), D(-36, -14), D(-20, -10), D(6, -9), D(27, -11), D(35, -18)], (1.7, 1.8, 1.8, 1.8, 1.8, 1.6), WOOD, .22, n=70); 
    z = D(-43, -24); f.orb(z[0], z[1], 4., 3.6, BONE, .02); f.form([(z[0] - 3, z[1]), (z[0] + 1, z[1] + 2), (z[0] - 5, z[1] + 8), (z[0] - 8, z[1] + 6)], BONE, 2, 0); f.flat(np.hypot(X - z[0] + 1.4, Y - z[1]) < 1.2, ROBE[0]); f.limb([(z[0] + 1, z[1] - 3), (z[0] + 5, z[1] - 9), (z[0] + 2, z[1] - 14)], (1.3, 1.1, .5), BONE, 0, n=16); f.limb([(z[0] - 1, z[1] - 3), (z[0] - 2, z[1] - 9), (z[0] - 7, z[1] - 13)], (1.3, 1.1, .5), BONE, .1, n=16)
    # the front arm
    F_ = [at(q) for q in p['armF']]; f.limb(F_, (5.4, 5.4, 5.4, 6.2), ROBE, .06, lambda q, d: .08 * np.sin(q * 20)); 
    if p.get('front'): oar()
    hand(f, F_[-1], p.get('grip', 2.4))
    if p['coin']: x, y, k = p['coin']; x, y = ox + x, oy + y; f.orb(x, y, max(.8, 4.2 * abs(math.cos(k))), 4.2, GOLD, .2); f.glow(np.where(np.hypot(X - x + 1, Y - y + 1) < 1.2, 1., 0), LAMP)
    # the water it brought with it
    wy = GROUND - 1; k = p['wake']; t = p.get('t', 0)
    g = Y > wy + 3; f.solid &= ~g; f.lit &= ~g
    d = ((X - ox + 3) / (50 + 8 * k)) ** 2 + ((Y - wy) / 4.2) ** 2; m = d < 1 + .14 * np.sin(X * .35 + tau * t); f.part(m, WATER, .30 + .30 * np.sin(X * .23 + Y * 1.3 - tau * t) * (1 - d) + .25 * (d > .78), line=WATER[0]); f.norim |= m
    for x, h_ in ((-46, 4), (-40, 7), (36, 5)): f.part(((X - ox - x) / 5) ** 2 + ((Y - wy + 1) / (h_ * (.55 + .5 * k))) ** 2 < 1, WATER, .8 - (Y - wy + h_) * .06, line=WATER[1])
    f.p = p; return f
def hand(f, e, a):
    f.orb(e[0], e[1], 2.9, 2.7, BONE, .02)
    for k in range(3): b = a + (k - 1) * .5; f.limb([e, (e[0] + math.cos(b) * 3.4, e[1] + math.sin(b) * 3.4), (e[0] + math.cos(b + .5) * 5.4, e[1] + math.sin(b + .5) * 5.4)], (1.2, 1.1, .7), BONE, .1, n=10)
def idle(i):
    t, b, l, l2, l3 = sway(i); a = 1.86 + .06 * l2
    return figure(t=t, y=1.2 * b, roll=.025 * l, lean=.8 * l2, head=(-5 - .5 * l, -71, .05 + .05 * l2), oar=(-24 - .8 * l, -40 + .8 * l2, a), armF=[(-9, -60), (-20, -56), (-26 - .5 * l, -47), (-24 - .8 * l, -38 + .8 * l2)], armB=[(9, -60), (17, -54), (12, -45), (-7 - .4 * l, -52)], lamp=-.16 * l3, eyes={5: .4, 6: .1, 7: .5}.get(i, 1.), hood=.4 * l3, wake=.12 * l)
AT = steps(BASE, None, dict(lean=5, head=(-3, -71, .12), oar=(-14, -46, 1.5), armF=[(-8, -60), (-17, -58), (-20, -51), (-14, -45)], armB=[(10, -60), (20, -60), (18, -66), (-4, -66)], roll=.05), dict(lean=11, head=(0, -70, .2), oar=(4, -66, .35), up=26, dn=52, armF=[(-6, -60), (-14, -66), (-8, -72), (4, -68)], armB=[(12, -60), (22, -58), (24, -66), (16, -62)], roll=.09, front=1, eyes=1.2), dict(x=3, lean=14, head=(2, -70, .22), oar=(10, -76, -.05), armF=[(-4, -61), (-9, -72), (0, -80), (10, -78)], armB=[(13, -60), (24, -62), (27, -72), (20, -76)], roll=.12, lamp=.5),
    dict(x=-9, lean=-13, head=(-12, -68, -.2), oar=(-34, -52, 2.78), up=24, dn=56, armF=[(-12, -57), (-22, -60), (-32, -58), (-36, -52)], armB=[(5, -59), (-4, -64), (-14, -62), (-18, -58)], roll=-.12, wake=1., lamp=-.7, eyes=1.3, jaw=.8, hood=2.), dict(x=-10, lean=-15, oar=(-36, -46, 2.5), roll=-.10, lamp=-.3, hood=1.), dict(x=-7, lean=-9, head=(-9, -70, -.1), oar=(-32, -42, 2.25), up=30, dn=48, armF=[(-10, -59), (-21, -57), (-30, -49), (-32, -42)], armB=[(8, -60), (10, -58), (0, -54), (-14, -52)], roll=-.04, wake=.7, lamp=.4, jaw=.3), dict(x=-4, lean=-3, head=(-6, -71, 0), oar=(-27, -40, 2.02), up=33, dn=45, armF=[(-9, -60), (-20, -57), (-28, -48), (-27, -39)], armB=[(9, -60), (15, -55), (9, -47), (-9, -52)], roll=.03, wake=.3, lamp=.2, hood=0., front=None, jaw=0), dict(x=-1, lean=0, roll=.02, oar=(-24, -40, 1.9), armF=BASE['armF'], armB=BASE['armB'], wake=.1, lamp=-.1, eyes=1.), None)
def attack(i):
    if i in (0, 9): return idle(0)
    f = figure(AT[i], t=i / 12)
    if i == 4: sweep(f, CX - 26, GROUND - 58, 62, 5.4, 2.85, 12, 1.)
    if i in (4, 5, 6):
        for k in range(8): a = math.pi + .25 + k * .36; q = (i - 3.4) * 11; f.orb(CX - 80 + math.cos(a) * q * 1.1, GROUND - 4 + math.sin(a) * q * 1.2 + (i - 4) ** 2 * 3, 2.2 - .4 * (i - 4), 2.2 - .4 * (i - 4), WATER, .4)
    return f
CT = steps(BASE, None, dict(armB=[(9, -60), (14, -55), (6, -48), (-8, -46)], head=(-5, -70, .0), eyes=.6), dict(armB=[(8, -60), (4, -58), (-12, -56), (-26, -58)], lean=-2, head=(-7, -70, -.06), eyes=1.), dict(armB=[(7, -60), (-4, -62), (-22, -64), (-37, -66)], lean=-5, head=(-9, -70, -.1), jaw=.4, eyes=1.2), dict(coin=(-41, -76, .2), jaw=.6), dict(coin=(-42, -92, 1.2), eyes=1.35, hood=1.), dict(coin=(-42, -98, 2.4), jaw=.9), dict(coin=(-42, -90, 3.6)), dict(coin=(-41, -74, 4.7), jaw=.4, eyes=1.2), dict(coin=None, armB=[(7, -60), (0, -60), (-14, -58), (-26, -56)], lean=-3, eyes=1.1, jaw=.2, hood=0.), dict(armB=[(9, -60), (15, -55), (8, -46), (-8, -50)], lean=-1, head=(-5, -71, .03), eyes=1., jaw=0), None)
def cast(i):
    if i in (0, 11): return idle(0)
    f = figure(CT[i], t=i / 12, y=.6 * math.sin(i))
    if 4 <= i <= 8:
        x, y = CX - 42, GROUND - 4 + CT[i]['coin'][1]; sparks(f, [(x + math.cos(a + i) * 9, y + math.sin(a + i) * 9, 1.2 if a % 2 else .8) for a in range(6)], LAMP)
    return f
HT = steps(BASE, dict(x=4, lean=9, roll=.10, head=(1, -71, .32), jaw=.8, eyes=.3, armF=[(-8, -60), (-20, -62), (-28, -56), (-30, -46)], oar=(-30, -47, 2.0), armB=[(10, -60), (21, -62), (28, -70), (30, -80)], lamp=.6, hood=2., wake=.7), dict(x=8, lean=16, roll=.18, head=(4, -69, .5), jaw=1.1, eyes=.15, armF=[(-6, -60), (-20, -66), (-30, -63), (-35, -53)], oar=(-34, -53, 2.15), armB=[(12, -60), (23, -65), (30, -75), (27, -86)], lamp=1., hood=3.5), dict(x=7, lean=9, roll=.06, head=(0, -71, .28), jaw=.6, eyes=.5, armF=[(-8, -60), (-20, -61), (-28, -55), (-30, -45)], oar=(-30, -45, 2.0), armB=[(10, -60), (21, -62), (29, -66), (33, -74)], lamp=.2, hood=1.), dict(x=4, lean=0, roll=-.06, head=(-5, -71, .05), jaw=.3, eyes=.8, armF=BASE['armF'], oar=(-25, -40, 1.92), armB=[(9, -60), (19, -56), (20, -47), (8, -46)], lamp=-.5, hood=-.4, wake=.3), dict(x=2, lean=-1, roll=-.02, jaw=0, eyes=1., armB=[(9, -60), (17, -54), (13, -45), (-3, -49)], lamp=-.2, hood=0.), dict(x=1, lean=0, roll=.02, oar=BASE['oar'], armB=BASE['armB'], lamp=.1, wake=.1), None)
def hurt(i): return idle(0) if i == 6 else figure(HT[i], t=i / 12)
DT = steps(BASE, dict(HT[0]), dict(HT[1]), dict(x=7, lean=6, roll=.05, head=(-2, -71, .1), jaw=1.2, eyes=1.4, armF=[(-8, -60), (-20, -66), (-27, -76), (-24, -86)], armB=[(10, -60), (21, -66), (27, -76), (24, -87)], oar=(-30, -36, 2.6), wake=1., lamp=-.4), dict(y=-6, roll=-.12, lean=-4, head=(-6, -69, -.2), jaw=.8, eyes=1., armF=[(-9, -58), (-21, -56), (-30, -62), (-33, -72)], armB=[(9, -58), (21, -57), (28, -65), (30, -75)], oar=(-34, -30, 2.9)), dict(y=-15, roll=-.22, lean=-8, head=(-8, -66, -.35), jaw=.6, eyes=.8, lamp=.5), dict(y=-26, roll=-.32, head=(-10, -63, -.5), eyes=.6, armF=[(-10, -56), (-22, -60), (-29, -70), (-28, -81)], armB=[(8, -56), (19, -61), (25, -72), (24, -83)]), dict(y=-38, roll=-.40, eyes=.5, hood=2), dict(y=-50, roll=-.46, eyes=.35), dict(y=-61, roll=-.5, eyes=.25), dict(y=-72), dict(y=-82), dict(y=-92))
def death(i):                                                   # the water takes him back
    q = dict(DT[min(i, 11)]); f = figure(q, t=i / 12); f.gone = {12: .05, 13: .25, 14: .5, 15: .85, 16: 9}.get(i, 0)
    if i >= 3:
        wy = GROUND - 1; g = Y > wy + 1; f.solid &= ~g; f.lit &= ~g; k = min(1, (i - 2) / 6); d = ((X - CX - 4) / (42 + 12 * k)) ** 2 + ((Y - wy + 1) / 5.) ** 2; m = d < 1 + .12 * np.sin(X * .35 + i); m &= (Y > wy - 2.5 + 1.4 * np.sin(X * .3 + i * .9)); f.part(m, WATER, .34 + .30 * np.sin(X * .23 + Y * 1.3 - i) + .2 * (d > .75), line=WATER[0]); f.norim |= m
        if 4 <= i < 12: sparks(f, [(CX - 20 + (k * 17) % 48, wy - 5 - ((k * 11 + i * 5) % 26), .8) for k in range(5)], LAMP)
    return f
CLIPS = dict(idle=(idle, 24), attack=(attack, 10), cast=(cast, 12), hurt=(hurt, 7), death=(death, 17)); STRIKES = dict(attack=[4])
