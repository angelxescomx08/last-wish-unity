"""Pulga Dimensional: other fleas jump from dog to dog. In her belly she keeps a sip of every sky she has been to."""
import kit; CANVAS = (328, 174, 192, 152); kit.canvas(*CANVAS)
from kit import *
SHELL = ramp('1e0718', '4e0f30', '8a1a38', 'b82838', 'dc4a3e', 'ff9c70'); SKY = ramp('0a0a26', '1a1c58', '363c9e', '7468e0', 'e6b8ff'); HIDE = ramp('22121a', '4c2a26', '7e4a30', 'b47c48'); BRASS = ramp('4a2a16', 'a06a20', 'e4b440', 'fff2ac'); GLASS = ramp('8a7a70', 'e4e0c4', 'fffdf0'); HAIR = ramp('140a1a', '3a2038')
RIFT = ramp('5a1688', 'b03ad8', 'ff7cd8', 'ffd0ee', 'ffffff')
PALETTE = SHELL + SKY + HIDE + BRASS + GLASS + HAIR
STARS = [((k * 37.7) % 44 - 22, (k * 23.3 + 3 * math.sin(k * 1.7)) % 26 - 6, k % 4) for k in range(26)]
#  x, y, rot: where she is, turned about her belly; fat: how much sky she holds; hind, hind2: near and far leg that jumps: knee, heel, toe; fore: knee and foot of the four small ones; head: moved and turned; needle: from her mouth, points; lens: where the eye looks; lid; clip: what there is of her on this side
HIND, HIND2 = ((43., -62.), (31., -11.), (52., 0.)), ((31., -74.), (24., -12.), (40., -1.))
FORE = ((-32., -23.), (-40., 0.)), ((-19., -19.), (-22., 0.)), ((-26., -25.), (-31., -1.)), ((-9., -18.), (-10., -1.))
BASE = dict(x=0., y=0., rot=0., fat=1., hind=HIND, hind2=HIND2, fore=FORE, head=(0., 0., 0.), needle=((-41., -26.), (-46., -17.), (-50., -7.)), ant=(0., 0.), look=(-1.2, .6), lid=.30, swirl=0., bod=(0., 0.), clip=None, copy=(), rifts=(), tip=None, stars=(), pale=0., deep=0)
def flea(f, p):
    cr, sr = math.cos(p['rot']), math.sin(p['rot'])
    def at(q): a, b = q[0] - 2, q[1] + 40; return (CX + p['x'] + 2 + a * cr - b * sr, min(GROUND + (99 if p['deep'] else .6), GROUND + p['y'] - 40 + a * sr + b * cr)) + tuple(q[2:])
    ux_, uy_ = p['bod']; P = lambda *L: [at((q[0] + ux_, q[1] + uy_) + tuple(q[2:])) for q in L]; ft = p['fat']
    def hind(L, hip, lo):                                         # a thigh like a ham, and a shin that is all spring
        k, a, t = (at(q) for q in L); h = P(hip)[0]; dx, dy = k[0] - h[0], k[1] - h[1]; n = math.hypot(dx, dy) or 1; nx, ny = -dy / n, dx / n
        w = lambda u, v: (h[0] + dx * u + nx * v, h[1] + dy * u + ny * v)
        tb = [k, ((k[0] + a[0]) / 2 + (a[1] - k[1]) * .05, (k[1] + a[1]) / 2 - (a[0] - k[0]) * .05), a]; m = math.hypot(a[0] - k[0], a[1] - k[1]) or 1; ux, uy = (a[0] - k[0]) / m, (a[1] - k[1]) / m
        for i in range(6): q = curve(tb, .16 + .14 * i); f.form([(q[0] - ux * 1.6, q[1] - uy * 1.6), (q[0] + uy * 6.4 + ux * 3.6, q[1] - ux * 6.4 + uy * 3.6, 1), (q[0] + ux * 1.6, q[1] + uy * 1.6)], HAIR, 1, .5, line=HAIR[0])
        mid = ((a[0] + t[0]) / 2 - (t[1] - a[1]) * .10, (a[1] + t[1]) / 2 + (t[0] - a[0]) * .04); f.limb([a, mid, t], (2.4, 1.9, 1.1), SHELL, lo, lambda q, d: -.3 * (np.abs(q - .5) < .08), n=30); e = math.atan2(t[1] - mid[1], t[0] - mid[0]); [f.stroke([(t[0] - math.cos(e) * 2, t[1] - math.sin(e) * 2), (t[0] + math.cos(e + z) * 2.6, t[1] + math.sin(e + z) * 2.6)], HAIR[0], .6) for z in (-.7, .5)]
        f.limb(tb, (4., 2.7, 2.1), SHELL, .06 + lo, n=44)
        f.form([w(-.10, -3), w(.10, -7.6), w(.42, -9.4), w(.78, -5.6), w(1.05, -3.4), w(1.08, 3), w(.74, 5), (w(.36, 7.8)), w(.05, 7)], SHELL, 8, .08 + lo, .08); f.stroke([w(.06, 1), w(.4, 1.6), w(.86, .4)], SHELL[1], .7); f.stroke([w(.14, -5), w(.42, -6.4), w(.74, -3.6)], SHELL[5 if lo > -.1 else 4], .7)
        for u in (.24, .44, .64): q = w(u, 4.6); f.stroke([q, (q[0] + nx * 2.4 + dx / n * 1.4, q[1] + ny * 2.4 + dy / n * 1.4)], HAIR[0], .5)
    def fore(L, hip, lo):
        k, t = at(L[0]), at(L[1]); h = P(hip)[0]; q = (k[0] + (t[0] - k[0]) * .66, k[1] + (t[1] - k[1]) * .62); f.limb([h, ((h[0] + k[0]) / 2, (h[1] + k[1]) / 2 - 2), k, q, (t[0], t[1])], (3.8, 3.8, 2.6, 1.9, 1.), SHELL, lo, lambda u, d: -.3 * ((np.abs(u - .5) < .04) | (np.abs(u - .76) < .03)), n=40); f.stroke([(q[0] + 1, q[1] - 4), (q[0] + 3.4, q[1] - 2)], HAIR[0], .5); f.limb([(t[0] - .4, t[1] - 1), (t[0] - 3.4, t[1] + .2)], (1., .6), SHELL, lo, n=8)
    hind(p['hind2'], (12, -31), -.17); fore(p['fore'][2], (-18, -32), -.18); fore(p['fore'][3], (-8, -28), -.18)
    # the comb along her back
    B = [(-22, -47), (-14, -53 - 2 * ft), (-2, -60 - 3 * ft), (12, -61 - 3 * ft), (24, -54 - 2 * ft), (32, -42)]
    for k in range(15): q0, q1 = curve(B, .04 + k / 15.5), curve(B, .09 + k / 15.5); d = (q1[0] - q0[0], q1[1] - q0[1]); f.form(P((q0[0] - d[0] * .3, q0[1] - d[1] * .3 + 2), (q0[0] + d[0] * 1.7 + d[1] * 1.1, q0[1] + d[1] * 1.7 - abs(d[0]) * 1.1 - 2.4, 1), (q0[0] + d[0] * .5, q0[1] + d[1] * .5 + 2)), HAIR, 1, .5)
    # body: seven plates one over the other, and underneath, the sky
    O = [(-24, -46), (-14, -53 - 2 * ft), (-1, -60 - 3 * ft), (13, -60.6 - 3 * ft), (25, -54 - 2 * ft), (33, -42), (31, -31 + 2 * ft), (20, -22 + 3 * ft), (4, -18 + 4 * ft), (-10, -22 + 3 * ft), (-21, -32)]
    a, b = (X - CX - p['x'] - 2) * cr + (Y - GROUND - p['y'] + 40) * sr - ux_, -(X - CX - p['x'] - 2) * sr + (Y - GROUND - p['y'] + 40) * cr - uy_; u = (a + 24 - .012 * (b + 2) ** 2) / 8.2; fr = u % 1; seg = np.where((fr < .13) & (u > .3), -.62, .15 - .20 * fr)
    body = f.form(P(*O), SHELL, 12, .06, .06, add=seg); win = ring(P((-13, -31), (-8, -36), (2, -39), (12, -39), (22, -36), (27, -31), (20, -22 + 3.4 * ft - 2), (4, -19 + 4 * ft - 1), (-8, -23 + 3 * ft))) & body
    f.flat(grow(win) & body & ~win, SHELL[0]); w = p['swirl'] * tau; r_, th = np.hypot((a - 6) / 1.5, b - 11), np.arctan2(b - 11, (a - 6) / 1.5); neb = .20 + .9 * (noise(np.cos(th + r_ * .22 - w) * 2.4 + 9, np.sin(th + r_ * .22 - w) * 2.4 + r_ * .22, 5) - .28) - .012 * r_; f.rgb[win] = np.array(SKY, np.uint8)[np.clip(np.floor((neb * (1 - p['pale'])) * 5 + (BAYER - .5) * .8), 0, 4).astype(int)][win]
    for x, y, k in STARS:
        x = (x + 3.2 * math.sin(w + k)) * (.6 + .4 * ft); q = P((6 + x, -31 + y * .5 * (1 + .5 * ft)))[0]; tw = .5 + .5 * math.sin(w * 2 + x)
        if k < 3 and p['pale'] < .6: d = np.abs(X - .5 - round(q[0])) + np.abs(Y - .5 - round(q[1])); f.glow(np.where(win & ((d < .6) | (d < 1.2) & (k == 0) & (tw > .45)), np.where(d < .6, .95, .5), 0), RIFT)
    f.stroke(P((-6, -34), (3, -36.6), (13, -36.4)), SKY[4], .6, win)
    fore(p['fore'][0], (-20, -34), .06); fore(p['fore'][1], (-10, -29), .06); hind(p['hind'], (17, -30), .05)
    # head: leather cap, one lens and a half, and the needle
    o, d = (-22, -41), p['head']; T = about(o, d[2], d[:2]); K = lambda *L: P(*[T((o[0] + q[0], o[1] + q[1]) + tuple(q[2:])) for q in L]); f.limb(P((-16, -42)) + K((-2, 0)), (9, 7.6), SHELL, -.12, n=12)
    for z, lo in ((1, -.3), (0, 0)): aa = p['ant'][z]; L = K((-6 + 3 * z, -9), (-9 + 4 * z + aa * .4, -17), (-13 + 5 * z + aa, -21 - z)); f.limb(L, (1., .9, .9), HAIR, .4, n=20); f.orb(L[-1][0], L[-1][1], 2.6, 2.3, SHELL, .2 + lo)
    if p['needle']: N = P(*p['needle']); f.limb([K((-13, 6))[0]] + N, (2.8, 1.9, 1.3, .5), HAIR, .3, n=50); f.limb([K((-13, 5.4))[0]] + [(q[0] - .5, q[1] - .3) for q in N[:2]], (1.2, .7, .5), SHELL, .5, n=30, line=HAIR[0])
    h = f.form(K((-15, 7), (-17, 0), (-13, -7), (-4, -11), (5, -10), (10, -3), (9, 6), (2, 10), (-8, 10)), SHELL, 7, .06, .08)
    f.form(K((-15.4, -3.6), (-12.6, -8), (-4, -12), (5, -11), (11, -4), (12.6, 6), (10, 13, 1), (5.4, 7), (3, 0), (-5, -4)), HIDE, 5, .12, .16); f.stroke(K((-4, -11), (0, -6), (1.4, -2)), HIDE[0], .6); f.stroke(K((9, 11), (10.6, 4), (8.6, -4)), HIDE[3], .5)
    for k in range(6): f.form(K((-11 + 3 * k, 6.4 + .3 * k), (-12.4 + 3.2 * k, 13.6 + (k % 2) * 1.6, 1), (-8.8 + 3 * k, 6.8 + .3 * k)), HAIR, 1, .35)
    f.stroke(K((-1, -1), (5, -2.4), (11, -2)), HAIR[0], 1.5); f.stroke(K((-1, -1.6), (5, -3), (11, -2.6)), HIDE[3], .5)
    for uu, r, z in ((-14.6, 4.2, 0), (-6, 6.2, 1)):
        q = K((uu, -.6))[0]; f.orb(q[0], q[1], r + 1.8, r + 1.7, BRASS, .06); g = np.hypot(X - q[0], Y - q[1]) < r; f.flat(g, GLASS[1]); f.flat(g & (np.hypot(X - q[0] - .6, Y - q[1] - .6) < r * .84), GLASS[2]); L = p['look']; f.flat(g & (np.hypot(X - q[0] - L[0], Y - q[1] - L[1]) < (2.1 if z else 1.6)), HAIR[0]); e = p['lid'] * 2.1 * r - 1.05 * r; ld = g & (Y - q[1] < e + (.34 if z else -.16) * (X - q[0])); f.flat(ld, SHELL[2]); f.flat(ld & ~np.roll(ld, -1, 0) & g, SHELL[0]); f.stroke([(q[0] - r * .7, q[1] - r * .1), (q[0] - r * .2, q[1] - r * .75)], GLASS[2], .55)
def rift(f, x, y, rx, ry, t, front=False):                        # a tear with another sky behind it
    if min(rx, ry) < 1.2: return
    x, y = CX + x, GROUND + y; an = np.arctan2((Y - y) / ry, (X - x) / rx); d = np.hypot((X - x) / rx, (Y - y) / ry); w = 1 + .07 * np.sin(an * 5 + tau * t) + .05 * np.sin(an * 8 - tau * 2 * t); d = d / w; g = d < 1; k = min(rx, ry)
    if front: g = g & ~f.solid
    f.ink(g, SKY, .10 + .55 * (noise(np.cos(an + d * 3 - tau * t) * 3 + 5, np.sin(an + d * 3 - tau * t) * 3 + d * 3, 9) - .1) * d, .8); e = np.abs(d - .95) * np.hypot(X - x, Y - y) / np.maximum(d, .05); f.glow(np.where((e < 1.8) & (d < 1.6) & (g | ~f.solid), .98 - .36 * e, np.where((d > 1) & (e < 4.6) & ~f.solid & (noise(X * .5, Y * .5 + t * 9, 3) > .55), .3, 0)), RIFT)
def figure(**kw):
    p = dict(BASE); p.update(kw); f = Fig()
    for x, y, rx, ry, *_ in p['rifts']: rift(f, x, y, rx, ry, p['swirl'] * 3)
    if p['tip']: f.limb([(CX + q[0], GROUND + q[1]) for q in p['tip']], (1.9, 1.3, .5), HAIR, .3, n=24)
    for o in (p,) + tuple({**p, **c} for c in p['copy']):         # each piece of her, on its own side
        c = o['clip']
        if c == 'none': continue
        if c is None: flea(f, o); continue
        g = Fig(); flea(g, o); k = ((X - CX - c[1]) / c[3]) ** 2 + ((Y - GROUND - c[2]) / c[4]) ** 2 < 1 if c[0] == 'o' else ((X - CX if c[0] == 'x' else Y - GROUND) - c[2]) * c[1] > 0; s = g.solid & k; e = grow(s) & ~s & f.solid & k; f.flat(e, HAIR[0]); f.rgb[s] = g.rgb[s]; f.solid |= s; f.lit &= ~s; li = g.lit & s; f.light[li] = g.light[li]; f.lit |= li
    if p['stars']: sparks(f, [(CX + a, GROUND + b, z) for a, b, z in p['stars']], RIFT)
    f.p = p; return f
def idle(i):                                                      # she tries a hole for size: in through here, out through… ow
    t, b, l, l2, l3 = sway(i); o = {7: .25, 8: .6, 9: .9, 10: 1., 11: 1., 12: 1., 13: 1., 14: .8, 15: .45, 16: .2}.get(i, 0); go = {9: .3, 10: .6, 11: .8, 12: 1., 13: 1.}.get(i, 0); ow = {13: 1., 14: .9, 15: .6, 16: .3, 17: .12}.get(i, 0); m = lambda u, v, k: tuple(tuple(x + (z - x) * k for x, z in zip(q, w)) for q, w in zip(u, v)); hp = -9 * ow if i in (14, 15) else 0
    return figure(y=hp, fat=1 + .035 * b, bod=(-2 * go + 1.5 * ow, -.8 * b + 1.4 * go - 3 * ow), head=(-1.5 * go + 3 * ow, 1.6 * go - 3 * ow, -.10 * go + .22 * ow + .02 * l), needle=m(BASE['needle'], ((-41, -27), (-45, -20), (-48, -14.6)), min(1, o * 1.2) * (1 if go or o < .7 and i < 9 else 0)), ant=(1.6 * l2 + 4 * ow, 1.6 * l3 + 5 * ow), look=(-1.6, 1.8) if go and not ow else (.4, -.6) if ow > .5 else (-1.2 + .3 * l, .6), lid={2: .9, 3: .7}.get(i, .30 + .16 * go * (1 - ow) - .30 * ow), swirl=t,
        hind=((43 + .5 * l, -62 - .7 * b - 2 * ow), HIND[1], HIND[2]), hind2=((31 + .4 * l, -74 - .8 * b - 2 * ow), HIND2[1], HIND2[2]), rifts=((-50, -13, 4.4 * o, 8 * o), (6, -86, 10 * o, 3.8 * o)) if o else (), tip=((6, -86), (6.4, -86 + 9 * go), (6, -86 + 18 * go)) if go else None, stars=((8, -74, 1.4), (-2, -78, 1.), (15, -79, 1.)) if i == 13 else ())
LEAP = dict(hind=((40, -34), (50, -10), (62, 2)), hind2=((36, -44), (48, -24), (62, -14)), fore=(((-34, -30), (-42, -14)), ((-20, -20), (-24, -6)), ((-30, -34), (-42, -24)), ((-12, -18), (-14, -4))))
AT = steps(BASE, None, dict(bod=(4, 5), hind=((49, -58), (33, -10), (53, 0)), hind2=((37, -70), (26, -11), (41, -1)), head=(1, 1, .10), look=(-1.6, -.8), lid=.2, ant=(3, 4), rifts=((4, -100, 9, 3),), needle=((-44, -30), (-52, -24), (-59, -18)), swirl=.1), dict(bod=(7, 10), hind=((54, -51), (35, -9), (54, 0)), hind2=((43, -62), (28, -10), (42, -1)), fore=(((-34, -20), (-44, 0)), ((-18, -15), (-24, 0)), ((-28, -21), (-35, -1)), ((-8, -14), (-11, -1))), head=(2, 0, .24), look=(-.6, -2.2), lid=.05, rifts=((4, -104, 22, 6),), swirl=.25), dict(bod=(8, 15), hind=((58, -44), (36, -8), (55, 0)), hind2=((47, -55), (29, -9), (43, -1)), head=(3, -1, .34), rifts=((4, -106, 34, 9), (-88, -112, 12, 4)), ant=(6, 7), swirl=.4),
    dict(LEAP, x=2, y=-46, rot=.95, bod=(0, 0), clip=('y', 1, -104), head=(0, -2, .1), rifts=((4, -104, 36, 9), (-84, -112, 36, 9)), copy=(dict(x=-88, y=-60, rot=-.95, clip=('y', 1, -112), head=(-2, 2, .1), look=(-1.4, 1.8), needle=((-46, -30), (-58, -24), (-68, -18))),), needle=((-46, -30), (-56, -24), (-64, -18)), swirl=.55), dict(LEAP, x=-66, y=-22, rot=-.30, fore=(((-36, -30), (-50, -18)), ((-22, -20), (-34, -4)), ((-32, -36), (-48, -28)), ((-12, -18), (-20, -2))), hind=((46, -54), (58, -26), (72, -34)), hind2=((38, -66), (54, -44), (68, -54)), clip=None, copy=(), head=(-4, 1, .06), needle=((-48, -29), (-59, -23), (-70, -17)), look=(-1.6, 1.4), lid=.1, ant=(9, 10), rifts=((-62, -120, 24, 6),), swirl=.7),
    dict(x=-64, y=-20, rot=-.24, fat=1.35, look=(-1, 1.6), lid=.55, ant=(-2, -3), hind=((46, -58), (52, -26), (66, -24)), rifts=((-60, -120, 8, 2.4),), stars=((-126, -40, 1.3), (-112, -46, 1.), (-100, -34, 1.2), (-134, -26, 1.)), swirl=.95), dict(LEAP, x=-46, y=-22, rot=.10, fat=1.3, clip=('x', -1, -26), copy=(dict(x=-20, clip=('x', 1, 0)),), head=(0, 0, 0.), needle=BASE['needle'], rifts=((-26, -58, 7, 38), (0, -58, 7, 38)), look=(1.6, .4), lid=.2, stars=(), swirl=1.15), dict(x=0, y=0, rot=0., fat=1.2, bod=(3, 10), hind=((52, -53), (34, -9), (53, 0)), hind2=((41, -64), (27, -10), (41, -1)), fore=(((-34, -20), (-43, 0)), ((-18, -15), (-23, 0)), ((-28, -21), (-34, -1)), ((-8, -14), (-10, -1))), clip=None, copy=(), rifts=((-2, -58, 2.4, 15),), look=(-1.2, .6), lid=.6, ant=(-3, -4), swirl=1.35),
    dict(bod=(0, -2), fat=1.08, hind=((43, -64), (31, -11), (52, 0)), hind2=((31, -76), (24, -12), (40, -1)), fore=FORE, rifts=(), ant=(3, 3), lid=.4, swirl=1.6))
def attack(i):
    if i == 0: return idle(0)
    f = figure(**AT[i])
    if i == 5: f.glow(blast(CX - 133, GROUND - 32, 24, 1., 5) * (~f.solid), RIFT)
    if i == 6: f.glow(blast(CX - 133, GROUND - 32, 20, .42, 6) * (~f.solid), RIFT)
    if i == 8: dust(f, CX + 6, GROUND - 1, 7, 34, .7, 2)
    return f
CT = steps(BASE, None, dict(bod=(0, 1), head=(0, 1, -.16), look=(-.6, 2.4), lid=.2, rifts=((4, -2, 24, 3.4),), ant=(-2, -3), swirl=.1), dict(bod=(0, -3), head=(1, -2, .10), look=(.6, 2.2), lid=0., ant=(5, 6), rifts=((4, -2, 60, 7),), swirl=.25), dict(LEAP, y=42, deep=1, rot=.10, clip=('y', -1, -2), hind=((36, -76), (50, -52), (62, -64)), hind2=((28, -84), (38, -62), (52, -76)), fore=(((-34, -40), (-46, -52)), ((-18, -30), (-30, -46)), ((-28, -44), (-42, -60)), ((-8, -26), (-16, -40))), head=(0, -4, .30), look=(0, -2), needle=((-46, -40), (-54, -46), (-60, -52)), swirl=.4), dict(y=74, rifts=((4, -2, 46, 6),), swirl=.55),
    dict(clip='none', rifts=((4, -2, 14, 2.6), (-22, -62, 6, 6)), stars=((-12, -20, 1.2), (14, -14, 1.), (24, -26, 1.)), swirl=.7), dict(BASE, x=3, y=-20, clip=('o', -22, -62, 15, 14.4), rifts=((-22, -62, 16.6, 16),), look=(-2.4, .4), lid=.1, swirl=.85), dict(look=(2.6, .4), lid=.1, head=(1, 0, .04), swirl=1.), dict(clip='none', copy=(), rifts=((-22, -62, 5, 5), (6, -108, 26, 7)), stars=((-34, -70, 1.), (-14, -76, 1.), (-24, -48, 1.)), swirl=1.15), dict(LEAP, y=-44, rot=-.10, head=(0, -2, .1), clip=('y', 1, -110), rifts=((6, -110, 48, 9),), hind=((40, -66), (46, -34), (58, -20)), hind2=((30, -78), (38, -46), (52, -32)), ant=(6, 7), look=(-.8, 2.), lid=0., stars=(), swirl=1.3), dict(BASE, bod=(2, 9), hind=((51, -54), (34, -9), (53, 0)), hind2=((40, -65), (27, -10), (41, -1)), rifts=((6, -108, 12, 3),), ant=(-4, -5), lid=.55, swirl=1.45), None)
def cast(i): return idle(0) if i in (0, 11) else figure(**CT[i])
FLAIL = dict(hind=((48, -58), (58, -28), (74, -30)), hind2=((36, -74), (54, -58), (70, -66)), fore=(((-32, -34), (-46, -40)), ((-20, -22), (-34, -18)), ((-28, -38), (-42, -52)), ((-10, -18), (-22, -8))))
HT = steps(BASE, dict(FLAIL, x=14, y=-8, rot=.34, head=(4, -2, .20), look=(1.4, -1.4), lid=0., ant=(-7, -8), needle=((-42, -34), (-50, -38), (-58, -36)), fat=.92, stars=((-20, -14, 1.3), (-34, -26, 1.), (-4, -8, 1.)), swirl=.1), dict(x=25, y=-15, rot=.58, look=(1.6, -.6), ant=(-9, -10), hind=((48, -48), (62, -22), (78, -16)), stars=((-24, -6, 1.3), (-46, -22, 1.), (-6, -2, 1.), (-36, -42, 1.)), swirl=.2), dict(x=16, y=0, rot=.08, bod=(2, 8), hind=((51, -55), (34, -9), (53, 0)), hind2=((40, -66), (27, -10), (41, -1)), fore=(((-34, -20), (-44, 0)), ((-18, -15), (-26, 0)), ((-28, -22), (-35, -1)), ((-8, -14), (-12, -1))), head=(1, 1, .02), look=(-1, 1), lid=.6, ant=(4, 5), needle=BASE['needle'], fat=.95, stars=((-30, -2, 1.), (-52, -6, 1.)), swirl=.35), dict(x=9, rot=0., bod=(0, -2), hind=HIND, hind2=HIND2, fore=FORE, look=(-1.8, .2), lid=.42, ant=(-2, -2), stars=(), swirl=.55), dict(x=4, bod=(1, 3), hind=((45, -60), (31, -11), (52, 0)), fat=.98, ant=(1, 1), swirl=.75), dict(x=1, bod=(0, 0), hind=HIND, fat=1., ant=(0, 0), look=(-1.2, .6), lid=.35, swirl=.9), None)
def hurt(i): return idle(0) if i == 6 else figure(**HT[i])
CURL = dict(hind=((40, -42), (35, -8), (18, 0)), hind2=((32, -30), (28, 0), (12, 6)), fore=(((-26, -16), (-17, -6)), ((-14, -12), (-4, -4)), ((-22, -14), (-11, -2)), ((-6, -10), (4, -2))))
def leak(i, n):                                                   # every sky goes back to where it was
    h = min(i, 10) - 5 + .25 * max(0, i - 10); return [(18 + 34 * math.sin(k * 2.3 + .5) * (.35 + .11 * h) + 3 * math.sin(k + i), -26 - (9 + (k * 5) % 7) * h - (k * 11) % 16, 1.4 - .4 * (k % 2)) for k in range(n)]
DT = steps(BASE, dict(HT[0]), dict(HT[1]), dict(HT[2], stars=((-30, -2, 1.), (-52, -6, 1.), (-14, -10, 1.2))), dict(x=13, rot=0., bod=(0, 2), look=(-1.8, .8), lid=.1, head=(-1, 1, -.06), needle=((-41, -27), (-45, -20), (-49, -14)), rifts=((-38, -14, 6, 12),), stars=((8, -10, 1.), (20, -4, 1.)), hind=HIND, hind2=HIND2, fore=FORE, swirl=.5), dict(x=14, bod=(3, 5), rifts=((-38, -14, 2, 5),), look=(-1.4, 1.6), lid=0., head=(1, 0, .08), ant=(-5, -6), hind=((47, -59), (32, -10), (52, 0)), stars=((-26, -20, 1.4), (-34, -6, 1.), (-46, -16, 1.), (16, -4, 1.)), fat=.86, swirl=.65), dict(FLAIL, x=16, y=-6, rot=.55, bod=(0, 0), rifts=(), fat=.8, look=(.4, -1.6), needle=((-42, -34), (-50, -38), (-58, -36)), stars=leak(6, 5), pale=.1, swirl=.8),
    dict(FLAIL, x=20, y=-4, rot=1.45, look=(1.5, -.6), fat=.7, stars=leak(7, 8), pale=.25, swirl=.9), dict(CURL, x=20, y=8, rot=2.50, fat=.55, hind=((48, -44), (50, -10), (36, 4)), lid=.3, look=(0, 0), stars=leak(8, 11), pale=.4, swirl=1.), dict(CURL, x=20, y=17, rot=3.02, fat=.38, lid=.7, ant=(4, 5), needle=((-42, -30), (-50, -29), (-57, -31)), stars=leak(9, 13), pale=.55, swirl=1.08), dict(y=18, rot=3.12, fat=.2, lid=1., stars=leak(10, 13), pale=.75, swirl=1.12), dict(fat=.12, pale=.95, stars=leak(11, 12), swirl=1.14), dict(fat=.08, stars=leak(12, 10)), dict(stars=leak(13, 8)), dict(stars=leak(14, 6)), dict(stars=leak(15, 3)))
def death(i):
    f = figure(**DT[min(i, len(DT) - 1)])
    if i == 9: dust(f, CX + 22, GROUND - 1, 8, 36, .8, 3)
    f.gone = {11: .10, 12: .27, 13: .47, 14: .68, 15: .90, 16: 9}.get(i, 0); return f
CLIPS = dict(idle=(idle, 24), attack=(attack, 10), cast=(cast, 12), hurt=(hurt, 7), death=(death, 17)); STRIKES = dict(attack=[5]); VOICE, LIGHT, BITS = 'beetle', RIFT, SHELL
