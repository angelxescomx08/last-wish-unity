"""Armadura de Gala: made for a coronation, never worn, still on its stand. The moustache is on the outside; inside there is only a moth."""
import kit; CANVAS = (300, 180, 180, 158); kit.canvas(*CANVAS)
from kit import *
IVORY = ramp('2d2238', '665470', 'a6959f', 'd9cac0', 'f8eedd', 'ffffff'); GOLD = ramp('4e2412', 'a4621c', 'e2a636', 'ffdf78', 'fffbd2'); PLUME = ramp('3c0a34', '86184e', 'd2366a', 'ff7e94', 'ffd0cc'); WOOD = ramp('1c1018', '4a2b22', '80522f', 'b88448'); VOID = ramp('05040b', '15112a', '2c2450'); STEEL = ramp('242a40', '5a688a', 'a4b6cc', 'e6f2f6'); MOTH = ramp('5a4838', 'a08c68', 'e4d4a8')
PALETTE = IVORY + GOLD + PLUME + WOOD + VOID + STEEL + MOTH
#  nothing joins the pieces, so each has its own place (x, y, turn) away from its spot on the stand: helm, chest, skirt; g1: the gauntlet on the sword, g2: the other one, both in the drawing; sw: where the sword points (pi/2 down, pi left... ), grip: how far from the pommel he has it; visor: 0 shut, 1 up; pl: how the plume lags; roll: how far the wheels have turned; mask: whether somebody seems to look
BASE = dict(x=0., y=0., lean=0., helm=(0., 0., 0.), chest=(0., 0., 0.), skirt=(0., 0., 0.), g1=(-35., -54., 0.), g2=(24., -44., 0.), pd=((0., 0.), (0., 0.)), sw=1.5708, visor=0., pl=0., roll=0., eyes=.75, fist=0., moth=None, bow=0., stand=1., glint=-1.)
def figure(**kw):
    p = dict(BASE); p.update(kw); f = Fig(); at = bend(p['x'], p['y'], p['lean'], tall=90, dip=.04); P = lambda *L: [at(q) for q in L]; F = lambda *L: [(CX + q[0], min(GROUND + .4, GROUND + q[1])) + tuple(q[2:]) for q in L]
    def piece(o, t): z = about(o, t[2], (t[0], t[1] + 3.)); return lambda *L: P(*[z(q) for q in L])
    chase = .16 * (noise(X * .34, Y * .34, 8) - .5)                  # hammered, not smooth
    shine = np.exp(-(((X + Y * .6) - (CX - 86 + 150 * p['glint'])) / 5) ** 2) * .5 if p['glint'] >= 0 else 0
    def plate(L, lo=0., R=7., r=IVORY): m = ring(L); f.part(m, r, relief(m, R) + chase + lo + shine, line=r[0]); return m
    def trim(L, w=1.2, c=2, inside=None): f.stroke([(x + .3, y + 1.) for x, y in L], GOLD[0], w, inside=inside); f.stroke(L, GOLD[c], w, inside=inside); f.stroke([(x - .3, y - .5) for x, y in L], GOLD[c + 1], w * .5, inside=inside)
    H_ = piece((0, -78), (p['helm'][0], p['helm'][1] - 1.4, p['helm'][2])); B = piece((0, -50), p['chest']); S = piece((0, -34), p['skirt'])
    # the stand it was delivered on: a turned pole, a foot with a brass plate, three castors
    if p['stand'] > .1:
        a, b = at((0, -5)), S((0, -26))[0]; f.limb([a, ((a[0] + b[0]) / 2, (a[1] + b[1]) / 2), b], (3., 2.6, 3.), WOOD, .04, n=24); q = at((0, -13)); f.orb(q[0], q[1], 4.6, 2.6, WOOD, .12)
        for x in (-15, 1, 16): q = at((x, -2.4)); f.orb(q[0], q[1], 3.2, 2.9, GOLD, -.06 - .004 * x, line=WOOD[0]); u = p['roll'] + x; f.flat(np.hypot(X - q[0] - 1.5 * math.cos(u), Y - q[1] - 1.4 * math.sin(u)) < .8, GOLD[0])
        f.form(P((-20, -5), (-19, -8.6), (-10, -10), (10, -10), (19, -8.6), (20, -5), (10, -3.4), (-10, -3.4)), WOOD, 3, .14, .25); f.slab(P((-9, -8), (-9, -4.4), (3, -4.4), (3, -8)), GOLD, .7, .2); f.stroke(P((-7, -6.8), (1, -6.8)), GOLD[0], .4); f.stroke(P((-7, -5.4), (-1, -5.4)), GOLD[0], .4)
    def gauntlet(q, lo, k, mirror=1):                              # an empty glove with a cuff like a bell, and its fringe
        o = at(q[:2]); c, s = math.cos(q[2]), math.sin(q[2]); g = lambda *L: [(o[0] + a * mirror * c - b * s, o[1] + a * mirror * s + b * c) + tuple(z) for a, b, *z in L]
        fr = f.form(g((-7.6, -13), (7.6, -13), (8.6, -9.6), (-8.6, -9.6)), PLUME, 2, lo); e = g((0, -13))[0]; m = plate(g((-7, -13), (7, -13), (4.4, -4), (4, 1), (-4, 1), (-4.4, -4)), lo, 4); h = (np.hypot(((X - e[0]) * c + (Y - e[1]) * s) / 7, (-(X - e[0]) * s + (Y - e[1]) * c) / 2.4) < 1); f.part(h, IVORY, .8 + lo); f.flat(np.hypot(((X - e[0]) * c + (Y - e[1]) * s) / 5.4, (-(X - e[0]) * s + (Y - e[1]) * c) / 1.4) < 1, VOID[0]); trim(g((-5.4, -6), (0, -5), (5.4, -6)), .9, inside=m)
        if k > .5:
            plate(g((-5, -1), (4.6, -1.4), (6, 3), (5, 8), (-1, 9), (-6, 7), (-6.6, 3)), lo + .05, 3)
            for y in (1.6, 4.2, 6.6): f.stroke(g((-6, y), (-1, y + .8)), IVORY[1], .6)
            f.orb(*g((3.4, 1))[0], 2.6, 3., IVORY, lo + .1)
        else:
            for a, b, l, z in ((-4, 0, 10, -.30), (-1.4, .6, 12, -.06), (1.4, .6, 11.4, .14), (4, 0, 8, .5)): f.limb(g((a, b), (a - math.sin(z) * -l * .5, b + l * .5), (a + math.sin(z) * l * .8, b + l * .95)), (2.1, 1.9, 1.1), IVORY, lo + .08, n=16, line=IVORY[0])
            plate(g((-5, -2), (4.6, -2), (4.8, 3), (0, 4), (-5, 3)), lo + .05, 3)
    gauntlet(p['g2'], -.10, p['fist'], 1)
    def pauldron(o, d, lo, z):
        q = at(d[:2]) if len(d) > 2 else B((o[0] + d[0], o[1] + d[1]))[0]
        for k, (dy, rx, ry) in enumerate(((7.4, 6.6, 4.6), (3.6, 7.8, 5.6), (-1, 8.8, 7.4))): e = (q[0] + z * (1.8 - k * .8), q[1] + dy); f.orb(e[0], e[1], rx, ry, IVORY, lo + .03 * k, line=IVORY[0]); L = [(e[0] - rx * .86, e[1] + ry * .45), (e[0], e[1] + ry * .86), (e[0] + rx * .86, e[1] + ry * .45)]; trim(L, .7)
        f.orb(q[0] - 1, q[1] - 2, 2.6, 2.6, GOLD, .12 + lo)
    pauldron((16, -62), p['pd'][1], -.14, 1)
    # skirt of steel, all pleats, like a bell with nobody ringing it
    e = S((0, -20))[0]; sk = p['skirt'][2]; f.flat(np.hypot((X - e[0]) / 24, (Y - e[1]) / 4.4) < 1, VOID[1])
    L = S((-13, -39), (13, -39), (18, -31), (26, -21), (20, -18.6), (10, -16.6), (0, -16), (-10, -16.6), (-20, -18.6), (-26, -21), (-18, -31)); m = plate(L, -.02, 8)
    for k in range(-4, 5): a, b, c = S((k * 2.8, -38), (k * 3.8, -30), (k * 5.6, -17)); f.stroke([a, b, c], IVORY[1], .8, inside=m); f.stroke([(x + 1.5, y) for x, y in (a, b, c)], IVORY[5 if k < 1 else 4], .6, inside=m)
    trim(S((-25, -21), (-19, -19), (-10, -17.2), (0, -16.6), (10, -17.2), (19, -19), (25, -21)), 1.5, inside=m)
    for k in range(-3, 4): q = S((k * 7.4, -20.6 + .22 * k * k))[0]; f.orb(q[0], q[1], 1.6, 1.6, PLUME, .16, line=GOLD[0])
    # breastplate with the belly that was the fashion
    m = plate(B((-10, -65), (-18, -57), (-22, -47), (-17, -39), (-8, -35.6), (6, -36), (14, -40), (17, -50), (15, -61), (8, -66)), .02, 10)
    trim(B((-6, -65), (-13, -52), (-12, -37)), 1.1, inside=m); trim(B((-17, -40.6), (-8, -37.6), (6, -38), (14, -42)), 1.2, inside=m)
    for a, b in (((-1, -63), (1, -40)), ((7, -63), (9, -41))): f.stroke(B(a, ((a[0] + b[0]) / 2 - 2.4, -52), b), IVORY[1], .8, inside=m); f.stroke(B((a[0] + 1.6, a[1]), ((a[0] + b[0]) / 2 - .8, -52), (b[0] + 1.6, b[1])), IVORY[5], .55, inside=m)
    f.form(B((14, -62), (17, -56), (4, -46), (-12, -38), (-19, -40), (-16, -45), (0, -54)), PLUME, 3, .04, cut=m); f.stroke(B((15, -60), (0, -50), (-17, -42)), PLUME[4], .5, inside=m); q = B((-3, -49))[0]; f.orb(q[0], q[1], 4.4, 4.2, GOLD, .12, line=GOLD[0]); f.flat((np.abs(X - q[0]) + np.abs(Y - q[1])) < 2.2, PLUME[2]); f.flat((np.abs(X - q[0]) < .6) & (np.abs(Y - q[1]) < 2.6), PLUME[3])
    pauldron((-15, -61), p['pd'][0], .04, -1)
    e = B((-1, -66.4))[0]; f.part(np.hypot((X - e[0]) / 9.6, (Y - e[1]) / 3.8) < 1, GOLD, .62 - .02 * (X - e[0])); f.flat(np.hypot((X - e[0]) / 7.4, (Y - e[1] + .6) / 2.4) < 1, VOID[0])          # the neck: look down it if you like
    # plume: five feathers in one fall
    pl = p['pl']; w = lambda x, y, k: H_((x + pl * k, y + abs(pl) * k * .35))[0]
    for L, wd, lo in ((((7, -86), (16, -93), (27, -90), (33, -79), (31, -68)), (2.4, 5., 6., 5., 1.4), -.14), (((5, -87), (10, -94), (21, -95), (29, -89), (31, -79)), (2.2, 5., 6.2, 5., 1.6), -.02), (((3, -88), (3, -94), (12, -98), (22, -96), (26, -90)), (2., 4.6, 6., 4.6, 1.4), .08)):
        q = [w(x, y, z) for (x, y), z in zip(L, (0, .35, .8, 1.2, 1.7))]; mm, _, _ = f.limb(q, wd, PLUME, lo, lambda u, d: .20 * np.sin(u * 46 + d * 2.4) * d, n=50, line=PLUME[0]); f.stroke(q[:-1] + [q[-1]], PLUME[4], .5, inside=mm)
    q = H_((5, -88.6))[0]; f.orb(q[0], q[1], 3., 2.8, GOLD, .1, line=GOLD[0])
    # helm: a skull of steel, the hole, and in front of the hole a face with better manners than anybody
    m = plate(H_((-9, -86), (-2, -90), (6, -89.6), (12, -84), (13, -76), (10, -69), (2, -66.4), (-6, -68), (-10, -76)), -.02, 8); trim(H_((-7, -88), (1, -90), (8, -88), (12.6, -82)), .9, inside=m); trim(H_((10, -69.6), (2, -67.4), (-6, -69)), 1., inside=m)
    v = p['visor']; f.flat(ring(H_((-11, -84), (-3, -86.4), (4, -84), (5.4, -76), (3, -70), (-5, -69), (-11, -73))), VOID[0]); f.stroke(H_((3.4, -83), (4.4, -76), (2.4, -71)), VOID[2], .8)
    if v > .3:
        for a, b in (((-10, -76), (3, -80)), ((-8, -83), (0, -71)), ((-9, -71.6), (2, -83))): f.stroke(H_(a, b), VOID[2], .4)          # a cobweb
    vz = about((8, -78), v * 1.15); V = lambda *L: H_(*[vz(q) for q in L]); m = plate(V((-12, -86), (-4, -88), (4, -86), (6.4, -78), (4.4, -71), (-1, -65.6), (-7, -65), (-12, -70), (-14, -78)), .07, 6)
    for x, wd in ((-9.6, 3.1), (0, 3.9)):                           # two slits, and behind them what cannot be
        q = V((x, -79.6))[0]; h = np.hypot((X - q[0]) / (wd + .6), (Y - q[1]) / 3.1) < 1; f.flat(h, VOID[0])
        if v < .3 and p['eyes'] > .05: f.glow(np.where(np.hypot((X - q[0] + .7) / 1.9, (Y - q[1]) / (2. * p['eyes'] + .1)) < 1, .95 - .22 * np.hypot(X - q[0] + .9, Y - q[1]), 0), LAMP)
        trim(V((x - wd - .6, -82 - .5 * (x > -5) + p['bow']), (x, -84.4 - p['bow'] * .4), (x + wd + .8, -82.4 + p['bow'] * .6)), 1.05)
    f.form(V((-6.6, -81), (-4.2, -79), (-4.6, -74.6), (-8.6, -72.6), (-13.4, -73.4), (-12, -76.4)), IVORY, 3, .16)
    for L in (((-8.4, -72.4), (-12, -70), (-16.4, -70.6), (-19.4, -74.4), (-17.4, -77)), ((-6, -72.4), (-1, -69.6), (4, -70.6), (7.6, -74.6), (5.4, -77.6))): f.limb(V(*L), (1.5, 2.2, 1.9, 1.3, .8), GOLD, .16, n=36, line=GOLD[0])
    for x, y in ((-8.6, -68), (-5.6, -67.4), (-2.6, -68)): q = V((x, y))[0]; f.flat(np.hypot(X - q[0], Y - q[1]) < .8, VOID[0])
    q = H_((8, -78))[0]; f.orb(q[0], q[1], 3.8, 3.8, GOLD, .08, line=GOLD[0]); f.flat(np.hypot(X - q[0], Y - q[1]) < 1.1, PLUME[2])
    # the sword: two hands long and useless until you are under it
    o = at(p['g1'][:2]); u = p['sw']; c, s = math.cos(u), math.sin(u); Q = lambda *L: [(o[0] + a * c - b * s, o[1] + a * s + b * c) + tuple(z) for a, b, *z in L]
    bl = [(10 + k * 2.6, 3.5 * (1 - .25 * k / 16) + 1.1 * math.sin(k * 1.9)) for k in range(16)]; m = poly(Q(*bl, (55, 0), *[(a, -b + 2.2 * math.sin(k * 1.9)) for (a, b), k in zip(bl[::-1], range(15, -1, -1))])) & (Y < GROUND + .4); lf = (-(X - o[0]) * s + (Y - o[1]) * c); f.part(m, STEEL, .55 + .30 * np.where((lf > 0) == (c * .7 - s * .5 < 0), 1, -.6) + chase + shine, line=STEEL[0]); f.stroke(Q((12, 0), (48, 0)), STEEL[1], .6, inside=m)
    f.limb(Q((8.6, -11), (7.6, -5), (7.6, 5), (8.6, 11)), (2.1, 1.9, 1.9, 2.1), GOLD, .06, n=30, line=GOLD[0]); [f.orb(*Q((8.6, z))[0], 2.6, 2.6, GOLD, .12, line=GOLD[0]) for z in (-11, 11)]; f.limb(Q((-6, 0), (7, 0)), (1.9, 1.9), PLUME, .0, n=14, line=PLUME[0]); f.orb(*Q((-8, 0))[0], 3.2, 3.2, GOLD, .12, line=GOLD[0])
    gauntlet(p['g1'], .05, 1.)
    if p['moth']:
        x, y, z = p['moth']; x, y = CX + x, GROUND + y; h = 3.4 * abs(math.cos(z)) + .6; f.flat(poly([(x, y - 1), (x - 4.4, y - 1 - h), (x - 3.6, y + 1.4)]) | poly([(x, y - 1), (x + 4.4, y - 1 - h), (x + 3.6, y + 1.4)]), MOTH[2]); f.flat((np.abs(X - x) < .8) & (np.abs(Y - y) < 1.9), MOTH[0])
    f.p = p; return f
LAMP = ramp('3a2a78', '8a74e0', 'd6ccff', 'ffffff')
def idle(i):                                                       # each piece breathes when it remembers; sometimes the visor goes up by itself, and what comes out is a moth
    t, b, l, l2, l3 = sway(i); w = lambda k, a: a * math.sin(tau * (t - k)); vis = {12: .25, 13: .75, 14: 1.06, 15: 1., 16: 1., 17: 1., 18: .7, 19: 0., 20: .10, 21: .0}.get(i, 0); clk = {19: 1.8, 20: .8}.get(i, 0)
    mth = {14: (-15, -80, .3), 15: (-21, -86, 1.4), 16: (-25, -93, 2.8), 17: (-23, -101, 1.2), 18: (-29, -107, 3.), 19: (-36, -110, .9), 20: (-44, -116, 2.6), 21: (-52, -124, .8)}.get(i)
    return figure(helm=(w(.30, .9), w(.12, 1.3) + clk, w(.34, .035) - .05 * vis), chest=(w(.10, .5), w(.04, .9), w(.2, .012)), skirt=(w(.2, .8), w(0, .5), w(.26, .03)), g1=(-35, -54 + w(.2, .8), 0), g2=(24 + w(.3, .9), -44 + w(.26, 1.6), w(.4, .10)), pd=((w(.2, .5), w(.12, .8)), (w(.26, .5), w(.18, .8))), sw=1.5708 + w(.2, .012), pl=w(.42, 1.6) - 1.2 * clk, visor=vis, moth=mth, eyes={5: .4, 6: .05, 7: .5}.get(i, .75), lean=w(.1, .5))
AT = steps(BASE, None, dict(lean=3, x=1, g1=(-36, -58, .1), sw=1.90, g2=(14, -56, -.4), helm=(0, -1, -.06), chest=(1, 0, .03), pl=1, roll=.6, bow=.6), dict(lean=7, x=4, g1=(-36, -80, .7), sw=3.55, g2=(-8, -70, -.8), helm=(2, -1, .06), chest=(2, 0, .06), skirt=(2, 0, -.06), pl=-2, roll=1.4, fist=1., bow=1.), dict(lean=17, x=10, y=0, g1=(4, -108, 2.4), sw=5.62, g2=(12, -100, 2.6), helm=(3, 0, .20), chest=(4, -2, .12), skirt=(4, 0, .14), pd=((3, -6), (2, -6)), pl=-3, roll=2.4, eyes=1.1),
    dict(lean=-7, x=-24, y=5, g1=(-40, -98, .4), sw=4.05, g2=(-26, -94, .6), helm=(-2, -4, -.10), chest=(-1, -4, -.10), skirt=(5, -3, .26), pd=((-6, -5), (-2, -5)), pl=5, roll=4.), dict(lean=-17, x=-34, y=0, g1=(-52, -39, -.9), sw=2.40, g2=(-37, -40, -.8), helm=(-7, 5, -.30), chest=(-5, 4, -.20), skirt=(4, 1, .20), pd=((-7, 5), (-5, 5)), pl=7, visor=.0, roll=5.), dict(lean=-14, visor=.8, helm=(-5, 2, -.16), chest=(-4, 2, -.14), skirt=(-2, 0, -.10), pl=-2, eyes=0., g2=(-34, -44, -.8)), dict(lean=2, x=-22, g1=(-46, -44, -.6), sw=2.22, g2=(-32, -48, -.7), helm=(1, 0, .10), chest=(2, 0, .06), skirt=(1, 0, .06), pd=((-3, 1), (-1, 1)), visor=0., eyes=.9, pl=2, roll=3.6), dict(lean=3, x=-9, g1=(-38, -55, -.1), sw=1.80, g2=(6, -50, -.4), fist=0., helm=(0, 0, .03), chest=(1, 0, .02), skirt=(-1, 0, -.05), pd=((0, 0), (0, 0)), pl=-2, roll=1.4, bow=.4), dict(lean=.6, x=-1.5, g1=(-35, -54.5, 0), sw=1.61, g2=(21, -45, 0), helm=(0, 0, 0), chest=(0, 0, 0), skirt=(.6, 0, .02), pl=.8, roll=.3, bow=0., eyes=.75))
def attack(i):
    f = idle(0) if i == 0 else figure(**AT[i])
    if i == 4: sweep(f, CX - 60, GROUND - 98, 58, 5.5, 4.05, 15, 1.)
    if i == 5: sweep(f, CX - 76, GROUND - 44, 66, 4.7, 2.62, 17, .9); x = CX - 136; f.glow(blast(x, GROUND - 5, 16, 1., 3, .85) * (~f.solid), LAMP); dust(f, x + 6, GROUND - 1, 9, 28, 1.3, 2)
    if i == 6: dust(f, CX - 130, GROUND - 2, 9, 34, .9, 2); [f.orb(CX - 136 + a, GROUND + b, r, r * .8, WOOD, .1) for a, b, r in ((-16, -18, 2.), (10, -26, 1.6), (22, -12, 2.2), (-24, -5, 1.5))]
    return f
CT = steps(BASE, None, dict(g2=(12, -62, -.8), fist=0., helm=(0, 0, .06), visor=.2, lean=1), dict(g2=(-12, -92, -.5), helm=(1, 0, .12), visor=.95, eyes=0., lean=3, pl=-1, moth=(-20, -84, .4)), dict(g2=(-14, -96, -.4), visor=1.1, helm=(1, -3, .14), chest=(0, -2, 0), skirt=(0, -1, 0), pd=((-1, -2), (1, -2)), moth=(-30, -92, 2.8)), dict(g2=(-22, -78, -1.2), fist=1., visor=0., helm=(-1, 5.4, -.08), chest=(0, 2.4, 0), skirt=(0, 1.2, 0), pd=((2, 3), (-2, 3)), lean=-1, eyes=1.2, bow=1.2, pl=3, moth=(-40, -98, .5)), dict(g2=(0, -52, -1.1), helm=(0, 4, 0), pl=-2, glint=.15, moth=None, lean=0), dict(helm=(0, 4.4, 0), pl=1, glint=.38), dict(glint=.60, pl=0), dict(glint=.82), dict(g2=(8, -50, -.8), helm=(0, 2.6, 0), chest=(0, 1, 0), pd=((1, 1), (-1, 1)), skirt=(0, .5, 0), glint=1.05, eyes=.95, bow=.6), dict(g2=(19, -46, -.3), fist=0., helm=(0, .8, 0), chest=(0, .3, 0), pd=((0, 0), (0, 0)), skirt=(0, 0, 0), glint=-1., eyes=.8, bow=.2), None)
def cast(i):
    if i in (0, 11): return idle(0)
    f = figure(**CT[i])
    if 4 <= i <= 8:                                                # clang: it is heard, and it is seen
        k = i - 4; x, y = CX - 3, GROUND - 72; d = np.hypot(X - x, Y - y); an = np.arctan2(Y - y, X - x)
        if k < 3: f.glow(np.where((np.abs(((an * 14 / tau) % 1) - .5) < .10 - .02 * k) & (d > 24 + 11 * k) & (d < 40 + 14 * k + 6 * np.sin(np.floor(an * 14 / tau) * 2.3)) & (Y < GROUND), .85 - .15 * k, 0) * (~f.solid), GOLD[1:])
        e = f.solid & ~(np.roll(f.solid, 2, 1) & np.roll(f.solid, 2, 0)) & (Y < GROUND - 8) & (BAYER < .9 - .12 * k); f.glow(e * (.9 - .1 * k), LAMP)
    return f
HT = steps(BASE, dict(x=5, lean=11, helm=(9, -8, .55), chest=(5, -3, .16), skirt=(2, -1, .20), g1=(-30, -62, .5), sw=1.25, g2=(34, -58, -.7), pd=((-3, -6), (7, -5)), visor=.7, eyes=0., pl=-5, roll=1.), dict(x=12, lean=15, helm=(17, -13, .95), chest=(9, -5, .24), skirt=(4, -2, .28), g1=(-26, -68, .7), sw=1.08, g2=(42, -66, -1.), pd=((-5, -10), (13, -8)), visor=1.1, pl=-6, roll=2.4, moth=(-8, -92, .5)), dict(x=12, lean=5, helm=(7, -4, .30), chest=(3, 1, .05), skirt=(-3, 0, -.18), g1=(-32, -57, .2), sw=1.42, g2=(30, -50, -.3), pd=((-2, 2), (4, 1)), visor=.4, pl=3, roll=2.6, moth=(-18, -102, 2.4)), dict(x=7, lean=-3, helm=(-3, 3, -.20), chest=(-1, 1, -.05), skirt=(2, 0, .12), g1=(-36, -53, 0), sw=1.62, g2=(22, -42, .1), pd=((-1, 1), (0, 1)), visor=0., eyes=.9, bow=.8, pl=3, roll=1.4, moth=(-27, -112, .8)), dict(x=3, lean=1, helm=(1, 0, .06), chest=(0, 0, .02), skirt=(-1, 0, -.05), g1=(-35, -54, 0), sw=1.56, g2=(25, -45, 0), pd=((0, 0), (0, 0)), pl=-1, roll=.6, moth=(-36, -124, 2.6)), dict(x=1, lean=0, helm=(0, .3, 0), chest=(0, 0, 0), skirt=(0, 0, 0), pl=.4, roll=.2, bow=.2, eyes=.8, moth=None), None)
def hurt(i): return idle(0) if i == 6 else figure(**HT[i])
DT = steps(BASE, dict(HT[0]), dict(HT[1]), dict(x=10, moth=None, lean=3, helm=(4, -4, .2), chest=(2, 0, .04), skirt=(0, 0, .05), g1=(-34, -52, .1), sw=1.9, g2=(30, -46, -.3), pd=((-4, 2), (6, 2)), visor=0., eyes=1.1, bow=-1., pl=2, roll=2.), dict(x=9, lean=0, g1=(-44, -34, -.6), sw=2.5, g2=(34, -26, .5), helm=(0, -5, -.1), pd=((-10, 14), (14, 12))), dict(g1=(-52, -9, -1.2), sw=2.98, g2=(38, -9, 1.2), fist=0., pd=((-32, -14, 1), (44, -12, 1)), chest=(4, 2, .10), helm=(0, -6, .12), pl=-1), dict(g1=(-53, -6, -1.4), sw=3.12, g2=(40, -7, 1.4), pd=((-37, -8, 1), (52, -8, 1)), chest=(18, 14, .7), helm=(0, -5, -.16), eyes=1.2, skirt=(0, 4, -.08)), dict(chest=(33, 27, 1.45), skirt=(0, 10, .06), helm=(0, -3, .20)), dict(chest=(34, 29, 1.6), skirt=(0, 13, 0), helm=(0, 0, -.22), eyes=.9, pl=1), dict(helm=(-6, 22, -.5), pl=-6, eyes=1.1), dict(helm=(-24, 62, -.95), pl=-3, visor=.0, eyes=.6), dict(helm=(-26, 61, -.9), pl=0, visor=.5, eyes=0., moth=(-34, -22, .5)), dict(visor=.62, moth=(-42, -36, 2.6)), dict(moth=(-52, -52, .8)), dict(moth=(-60, -70, 2.8)), dict(moth=(-71, -90, .6)))
def death(i):
    f = figure(**DT[min(i, len(DT) - 1)])
    if i in (5, 6): dust(f, CX - 24, GROUND - 1, 6, 28, .7, 2); dust(f, CX + 42, GROUND - 1, 5, 14, .8, 4)
    if i in (7, 8, 10): dust(f, CX + (24 if i < 9 else -26), GROUND - 1, 8, 30, 1.1, 3)
    f.gone = {11: .10, 12: .27, 13: .47, 14: .68, 15: .90, 16: 9}.get(i, 0); return f
CLIPS = dict(idle=(idle, 24), attack=(attack, 10), cast=(cast, 12), hurt=(hurt, 7), death=(death, 17)); STRIKES = dict(attack=[5]); VOICE, LIGHT, BITS = 'livingmail', LAMP, IVORY
