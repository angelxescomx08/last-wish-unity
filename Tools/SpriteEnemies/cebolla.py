"""Cebolla Triste: under every layer there is another one, and under all of them somebody who is having a very bad day."""
import kit; CANVAS = (270, 150, 160, 128); kit.canvas(*CANVAS)
from kit import *
SKIN = ramp('2a0f1a', '672a22', 'a9582c', 'da9142', 'f6c878', 'fff0c0'); AMB = ramp('4a2024', '9c5c38', 'd49c5c', 'f2ce92', 'fff2d0'); GRN = ramp('2e3a3c', '6e8a6c', 'aec48c', 'dcebba', 'fbffe8'); CORE = ramp('4c5068', '94a09c', 'd0dcc0', 'f2f8e0', 'ffffff'); SHOOT = ramp('14241e', '335228', '6a8634', 'a6b254', 'e0dc90'); ROOTS = ramp('2c1a22', '6a5044', 'a88a68', 'e0cc9c'); MAW = ramp('1c0a20', '5a1e3a', 'b04a5c'); TEAR = ramp('17407e', '2f88cf', '70ccf4', 'd4f8ff', 'ffffff'); POOL = ramp('16294e', '2a5a94', '4e9cd0', 'a4e0f4')
PALETTE = SKIN + AMB + GRN + CORE + SHOOT + ROOTS + MAW + POOL
COATS = (SKIN, AMB, GRN, CORE)
#  bare: how many layers she has lost (0 none … 3 only the heart); hood: how open the hood is (1 the whole face, .2 a slit); tip: where the wilted shoots fall (x, y); hands: where each hand is; wring; eyes; brow; jaw: how much she cries out; cry: the strength of the tears; pool: the puddle; hem: how the skirt flares; peels: skins in the air or on the floor (x, y, turn, size, which)
BASE = dict(x=0., y=0., lean=-3., sq=1., wide=1., bare=0, hood=1., tip=(0., 0.), h1=(-20., -13.), h2=(-7., -12.), eyes=1., brow=1., jaw=.35, cry=.7, pool=.8, hem=0., t=0., peels=(), look=(0., 0.), lip=0.)
def figure(**kw):
    p = dict(BASE); p.update(kw); f = Fig(); nb = int(p['bare']); k = (1., .87, .70, .50)[nb]; at0 = bend(p['x'], p['y'], p['lean'], p['sq'], p['wide'], tall=60); at = lambda q: at0((q[0] * k, q[1] * k) + tuple(q[2:])); P = lambda *L: [at(q) for q in L]; w = lambda z, a=1.: a * math.sin(tau * (p['t'] + z)); R = COATS[nb]; hm = p['hem'] * 4; tx, ty = p['tip']
    # the puddle she stands in
    pl = p['pool']
    if pl > .05:
        px = CX + p['x'] - 8; d = np.hypot((X - px) / (43 * pl), (Y - GROUND + .8) / 3.6) + .10 * np.sin(X * .35 + tau * p['t']) ; m = (d < 1) & (Y < GROUND + 2.6); f.part(m, POOL, .55 - .35 * d); f.flat(m & (np.abs(d - .72) < .07) & (X < px), POOL[3]); f.flat(m & (np.abs(d - .42) < .08) & (X > px + 4), POOL[2]); f.norim |= m
    def peel(x, y, a, z, n):                                       # one layer by itself: a curved scale, shiny outside and pale inside
        c, s = math.cos(a), math.sin(a); V = lambda *L: [(CX + x + (u * c - v * s) * z, min(GROUND + .4, GROUND + y + (u * s + v * c) * z)) + tuple(g) for u, v, *g in L]; r = COATS[n]
        f.form(V((-15, 4, 1), (-12, -5), (-4, -11), (5, -11), (13, -5), (16, 5, 1), (8, .6), (0, -1.4), (-8, .4)), COATS[min(3, n + 1)], 3, -.14); m = f.form(V((-15, 4, 1), (-12.6, -6), (-4, -12.6), (5, -12.6), (13.6, -6), (16, 5, 1), (10, -3.4), (1, -7.4), (-8, -4)), r, 4, .06)
        for u in (-8, -2, 4, 10): f.stroke(V((u * 1.2, -2 - 6 * (1 - abs(u) / 14)), (u * .9, -11 + abs(u) * .5)), r[1], .5, m)
    for q in p['peels']:
        if q[5] < 0: peel(*q[:5])
    # roots: her feet
    for x in (-19, -14, -8, 6, 12, 18): a = P((x, -5))[0]; f.limb([a, (a[0] + x * .10, a[1] + 3), (a[0] + x * .22 - 2, min(GROUND, a[1] + 5.4 * k + 1))], (2., 1.6, .8), ROOTS, -.04 + .08 * (x % 4 == 0), n=14)
    # what is left of the shoots: they hang from the point of the hood, and do not stand up any more
    tp = lambda x, y, g: (x + tx * g, y + ty * g); N0 = tp(29, -82, 1.)
    for A, wd, lo in (((N0, tp(38, -88, 1.1), tp(49, -82, 1.4), tp(54 + w(.12), -68, 1.8)), 2.8, -.08), ((N0, tp(35, -80, 1.1), tp(40, -70, 1.3), tp(38 + w(.25), -55, 1.7)), 2.7, .08), ((N0, tp(37, -84, 1.1), tp(45, -76, 1.35), tp(47 + w(.18, 1.4), -60, 1.8)), 3., .0)):
        L = P(*A); f.limb(L, (wd * .8, wd, wd * .85, .5), SHOOT, lo, n=50); f.stroke([(q[0] - .5, q[1] - .4) for q in curve(L, np.linspace(.05, .8, 6))], SHOOT[4], .5); f.flat(tube(list(curve(L, np.linspace(.84, 1, 4))), (1.5, .5), 10)[0] & f.solid, SKIN[3])          # brown at the tips
    # the bulb, that is a hooded cloak
    H_ = [(-35 - hm, -1.4), (-29, 0), (-24, -3), (-17, .4), (-10, -2.6), (-3, .4), (5, -2.6), (12, .4), (19, -2.8), (26, .4), (31, -2), (37 + hm, -1)]
    body = [tp(13, -89, .7), tp(3, -81, .4), (-5, -69), (-13, -58), (-24, -48), (-31.6, -36), (-34, -22), (-32.6, -10)] + [q + ((1,) if n % 2 == 0 else ()) for n, q in enumerate(H_)] + [(34, -10), (35, -22), (32, -36), (25, -47), (17, -56), (13.4, -64), tp(14, -72, .4), tp(20, -78, .7), tp(28, -78, 1.), tp(33, -81, 1.), tp(31, -87, 1.), tp(23, -90, .9)]
    m = f.form(P(*body), R, 14, .02, .08, 3)
    for a, b, c, d in ((-1.4, -28, -31, -30), (1, -17, -21, -20), (3.6, -2, -3, -4), (6, 12, 13, 12), (8.4, 22, 25, 22), (10.4, 29, 32.6, 30)): L = P(tp(25 + a * .25, -86 + a * .5, .9), tp(11 + a * .4, -81 + a * .55, .6), (a, -66), (a * 1.0 + b * .40, -56), (b, -38), (c, -20), (d, -2)); f.stroke(L, R[1], .7, m, 70); f.stroke([(q[0] + 1.6, q[1]) for q in L], R[min(4, len(R) - 1)] if a < 4 else R[-3], .5, m, 70)
    for a, b, y0, y1 in ((-24, -26, -40, -30), (8, 9, -52, -42), (18, 20, -42, -31), (27, 28, -30, -16), (14, 14.6, -26, -12), (24, 25, -14, -5)): f.stroke(P((a, y0), (b, y1)), R[2] if a < 10 else R[1], .5, m)
    if nb < 2: f.form(P((25, -30), (31, -25), (35.6, -16, 1), (30, -18), (27, -12, 1), (24.6, -20)), COATS[nb + 1], 2, -.10, line=R[0])          # a tear in the skin: there is another one below
    # the opening: hood after hood after hood
    hd = p['hood']; cx_, cy_ = -8, -32; n = 4 - nb; rs = {4: ((21.5, 24), (18.4, 20.6), (15.4, 17.4)), 3: ((19.6, 22.4), (16, 18)), 2: ((17.4, 20),), 1: ()}[n]
    E = lambda rx, ry, o=0.: P(*[(cx_ + o + rx * math.cos(tau * z / 18) * (.8 + .2 * hd), cy_ - o * .4 + ry * math.sin(tau * z / 18) * hd * (1.10 if math.sin(tau * z / 18) < 0 else .92)) for z in range(18)])
    for z, (rx, ry) in enumerate(rs):
        r = COATS[min(3, nb + 1 + z)]; g = f.form(E(rx, ry, .6 * z), r, 3.4, .02 - .02 * z, line=COATS[nb + z][0]); f.stroke(E(rx - .9, ry - .9, .6 * z)[9:17], r[-1], .5, g)
    fk = (1., .95, .92, 1.02)[nb] / k if nb < 3 else 1.74; fx, fy = cx_ + 1.4, cy_ + (1 if nb < 3 else 0)
    if nb < 3: h = f.form(E(12.6 * fk, 14.6 * fk, 1.4), CORE, 6, -.04, line=COATS[min(3, nb + len(rs))][0])
    else: h = m; fx, fy = -5, -29
    F_ = lambda *L: P(*[(fx + q[0] * fk, fy + q[1] * fk) + tuple(q[2:]) for q in L])
    # face
    e_, br, j, lx, ly = p['eyes'], p['brow'], p['jaw'], *p['look']
    for x, wd, sg in ((-6.4, 4.2, -1), (3.6, 4.8, 1)):
        q = F_((x, -4))[0]; f.flat((np.hypot((X - q[0]) / (wd + 1), (Y - q[1]) / 5.2) < 1) & h, CORE[1]); f.flat((np.hypot((X - q[0]) / (wd + .1), (Y - q[1]) / (4.6 * max(.14, min(1, e_)))) < 1) & h, MAW[0])
        if e_ > .3:
            g = (np.hypot((X - q[0]) / (wd - .7), (Y - q[1]) / (4. * min(1, e_))) < 1) & h; f.glow(np.where(g, np.clip(.42 + (Y - q[1]) * .10, .16, .7), 0), TEAR); o = (np.hypot(X - q[0] + .4 - lx, Y - q[1] - .4 - ly) < 2.) & h; f.flat(o, MAW[0]); f.glow(np.where(((np.abs(X - q[0] + 1.7 - lx) < 1.) & (np.abs(Y - q[1] + 1.4 - ly) < 1.)) | ((np.abs(X - q[0] - 1.2 - lx) < .55) & (np.abs(Y - q[1] - 1.8 - ly) < .55)), 1., 0) * h, TEAR)
        f.stroke(F_((x + sg * wd * 1.05, -8 + .8 * br), (x + sg * .4, -9.8 - .4 * br), (x - sg * wd * .55, -10.6 - 2. * br)), SKIN[1], .95, h)                                       # brows that ask for forgiveness
    q = 7 + p['lip']
    if j > .15: f.flat(ring(F_((-5.4 - j, q + 1 + 2.4 * j), (-4, q - 1.4), (-1, q - 2.4 - .6 * j), (2, q - 1.4), (3.6 + j, q + 1 + 2.4 * j), (1.4, q + .4 + 2. * j), (-1, q - .2 + 1.8 * j), (-3.4, q + .4 + 2. * j))) & h, MAW[0]); j > .6 and f.flat(ring(F_((-3, q + .6 + 1.2 * j), (-1, q - 1), (1.4, q + .6 + 1.2 * j), (-1, q - .2 + 1.4 * j))) & h, MAW[2])
    else: f.stroke(F_((-4.4, q + .8), (-1, q - 1.2), (2.6, q + .8)), MAW[0], .8, h)
    f.stroke(F_((-1.8, 1.4), (-.4, 2.4), (1, 1.4)), CORE[1], .6, h)
    # tears: they run down the face, over the cloak and into the puddle
    c = p['cry']; f.eyes_ = F_((-7, -1), (4.4, -1)); hot = np.zeros((H, W))
    if c > .05:
        for z, (x, sg) in enumerate(((-8.8, -1), (6.6, 1))):
            a = F_((x, 0))[0]; L = [a, F_((x + sg * 1.6, 8))[0], (a[0] + sg * 3.4, min(GROUND, a[1] + 20 * k + 4)), (a[0] + sg * 4.4 - 1, GROUND - 1)]; u, v, at_, d_ = tube(L, (1.4 * c + .3, 1.8 * c, 1.3 * c, 1. * c), 50); ph = (at_ * 5 - p['t'] * 4 + z * .4) % 1; hot = np.maximum(hot, np.where(u & ((ph < .42 + .45 * c) | (at_ < .25)), .42 + .45 * (ph < .22) + .2 * (d_ < .4), 0))
        f.glow(hot * f.solid, TEAR)
    # hands: they do not know what to do with themselves
    if nb < 3:
        for (sx, sy), q, lo in (((2, -22), p['h2'], -.02), ((-27, -20), p['h1'], .10)):
            a, b = P((sx, sy))[0], P(q)[0]; f.limb([a, ((a[0] + b[0]) / 2 + (2 if sx > 0 else -3), (a[1] + b[1]) / 2 + 3), b], (2.4, 1.9, 1.5), ROOTS, lo, n=22); s_ = -1 if sx > 0 else 1
            for g in (-.7, -.1, .5): f.limb([b, (b[0] + s_ * 2.8 * math.cos(g), b[1] + 2.8 * math.sin(g)), (b[0] + s_ * 5 * math.cos(g * .5), b[1] + 5 * math.sin(g * .5) + 1)], (1.2, 1., .6), ROOTS, lo + .1, n=10, line=ROOTS[0])
    for q in p['peels']:
        if q[5] >= 0: peel(*q[:5])
    f.p = p; return f
def idle(i):
    t, b, l, l2, l3 = sway(i); sob = {6: .8, 7: .2, 8: 1., 9: .3, 10: .9, 11: .2}.get(i, 0); sigh = max(0, math.sin(tau * (t - .55) * 1.4)) if .55 < t < .9 else 0; wr = math.sin(tau * 2 * t)          # three sobs, a long sigh, and she begins again
    return figure(sq=1 + .014 * b - .035 * sob + .035 * sigh, wide=1 + .018 * sob - .012 * sigh, lean=-3 + 1.2 * l - 1.4 * sob + 1.5 * sigh, tip=(1.2 * l3 + 1.6 * sob, 1.2 * l2 + 2. * sob - sigh), h1=(-20 + 1.1 * wr, -13 - .8 * wr), h2=(-7 + 1.1 * wr, -12 + .8 * wr), hem=.12 * l3, jaw=.35 + .55 * sob, brow=1 + .3 * sob, eyes={8: .5, 17: .4, 18: .1, 19: .55}.get(i, 1.), cry=.7 + .35 * sob, pool=.8 + .05 * b, lip=.5 * wr * (sob > 0), look=(0, .7 * sigh), t=t)
AT = steps(BASE, None,
    dict(x=3, lean=4, sq=.95, wide=1.03, h1=(-29, -33), h2=(10, -34), jaw=.15, brow=.7, eyes=.8, tip=(2, 3), hood=.95, t=.08),
    dict(x=7, lean=13, sq=.93, wide=1.05, h1=(-24, -40), h2=(20, -42), jaw=.6, brow=.3, eyes=.6, tip=(5, 5), hem=.8, hood=.85, cry=1., t=.16),
    dict(x=12, lean=20, sq=1.02, wide=1., bare=1, h1=(-20, -30), h2=(34, -50), jaw=.9, brow=0., eyes=.5, tip=(7, 2), hem=.2, hood=1., t=.24, peels=((49, -56, .7, 1.35, 0, -1),)),
    dict(x=-9, lean=-19, sq=1.04, h1=(-52, -40), h2=(22, -32), jaw=1.3, eyes=.7, tip=(9, -3), hem=-.6, t=.32, peels=((-72, -52, -.6, 1.35, 0, 1),)),
    dict(x=-15, lean=-27, sq=.96, wide=1.02, h1=(-52, -28), h2=(21, -14), jaw=1.4, eyes=.3, tip=(3, 4), hem=.4, cry=1.2, t=.4, peels=((-104, -38, -2.2, 1.3, 0, 1),)),
    dict(x=-14, lean=-22, sq=.97, h1=(-43, -20), h2=(12, -12), jaw=.9, eyes=.6, tip=(-1, 3), hem=.2, t=.48, peels=((-111, -26, -3.3, 1.1, 0, 1), (-84, -58, -1.2, .7, 0, 1))),
    dict(x=-9, lean=-9, sq=1., wide=1., h1=(-30, -14), h2=(-16, -14), jaw=.5, eyes=.9, brow=1., tip=(-2, 0), hem=0., cry=.8, t=.58, peels=((-114, -15, -3.1, 1.05, 0, 1), (-80, -36, -2.6, .7, 0, 1))),
    dict(x=-4, lean=1, sq=.93, wide=1.04, bare=0, hood=.55, h1=(-24, -34), h2=(6, -34), jaw=.3, brow=.8, tip=(-1, 3), t=.72, peels=((-115, -11.6, -3.3, 1.0, 0, 1), (-78, -14, -3., .7, 0, 1))),
    dict(x=-1, lean=-1, sq=1.02, wide=.99, hood=.88, h1=(-21, -16), h2=(-6, -15), brow=1., eyes=1., tip=(1, -1), t=.88, cry=.7, peels=((-115, -11.6, -3.1, 1.0, 0, 1), (-77, -7.6, -3.2, .7, 0, 1),)))
def splash(f, x, y, k, n=9, s=0): sparks(f, [(x + (13 + 11 * k + 3 * (q % 3)) * math.cos(q * 2.4 + s), y - (9 + 9 * k) * math.sin(q * 1.7 + s) - 4 * k, 1.3 if q % 2 else .8) for q in range(n)], TEAR)
def attack(i):
    f = idle(0) if i == 0 else figure(**AT[i])
    if i == 4: [f.glow(tube([(CX - 26 + 5 * k, GROUND - 66 + 9 * k), (CX - 44 + 4 * k, GROUND - 64 + 9 * k), (CX - 58 + 3 * k, GROUND - 60 + 9 * k)], (.2, 1., .4), 24)[0] * .7 * (~f.solid), TEAR) for k in range(3)]
    if i == 5: f.glow(blast(CX - 109, GROUND - 38, 18, 1., 3) * (~f.solid), TEAR); splash(f, CX - 104, GROUND - 38, 1, 12)
    if i == 6: splash(f, CX - 104, GROUND - 32, 1.8, 11, 1); dust(f, CX - 106, GROUND - 2, 5, 14, .7, 2)
    return f
CT = steps(BASE, None,
    dict(lean=-1, sq=.96, wide=1.02, h1=(-28, -32), h2=(9, -33), jaw=.2, hood=.9, tip=(0, 2), t=.1),
    dict(lean=0, sq=.91, wide=1.05, h1=(-24, -35), h2=(4, -36), jaw=.5, eyes=.6, hood=.66, tip=(1, 5), cry=1., t=.2, peels=((-52, -10, -1.2, 1.2, 0, -1), (52, -12, 1.2, 1.2, 0, -1))),
    dict(lean=-2, sq=.97, wide=1.04, h1=(-19, -34), h2=(-1, -35), jaw=.2, eyes=.8, hood=.40, tip=(0, 2), t=.3, peels=((-40, -26, -1.3, 1.5, 0, 1), (40, -28, 1.3, 1.5, 0, 1))),
    dict(lean=-2, sq=1.07, wide=1.10, h1=(-17, -33), h2=(-2, -34), hood=.27, eyes=1., tip=(-2, -4), cry=.9, t=.4, hem=.5, peels=()),
    dict(sq=1.03, wide=1.12, lean=-1, tip=(1, 2), hem=.8, t=.5, look=(-1., 0)), dict(sq=1.05, wide=1.10, lean=-3, tip=(0, 0), hem=.6, t=.6, look=(1.2, 0), pool=.95), dict(sq=1.04, wide=1.11, lean=-2, tip=(1, 1), t=.7, look=(1.2, 0), pool=1.), dict(sq=1.05, wide=1.09, lean=-3, tip=(0, 0), hem=.5, t=.8, look=(0, 0), hood=.32),
    dict(sq=1.03, wide=1.05, hood=.5, h1=(-22, -30), h2=(3, -30), jaw=.2, tip=(1, -1), hem=.3, t=.9, cry=.7, pool=.9), dict(sq=1.01, wide=1.02, hood=.85, h1=(-21, -18), h2=(-5, -17), jaw=.3, tip=(0, 1), hem=.1, t=.96, pool=.84), None)
def cast(i):
    if i in (0, 11): return idle(0)
    f = figure(**CT[i])
    if 4 <= i <= 9:                                                # rings of skin that close one over the other
        k = (1., .95, .85, .75, .55, .3)[i - 4]; g = (~f.solid) & (~f.lit); d = np.hypot((X - CX + 2) / 1.08, (Y - GROUND + 36) * .98); an = np.arctan2(Y - GROUND + 36, X - CX + 2); hot = np.zeros((H, W))
        for q in range(3): R_ = 47 + 7 * q + (2 if (i + q) % 2 else 0); a0 = -1.6 + q * 2.1 + i * .55; hot = np.maximum(hot, np.where((np.abs(d - R_) < 1.1 - .2 * q) & (((an - a0) % tau) < 2.3) & (Y < GROUND - 1), (.9 - .22 * q) * k, 0))
        f.glow(hot * g, TEAR); sparks(f, [(CX - 2 + 54 * math.cos(n * 1.3 + i * .4), GROUND - 36 + 46 * math.sin(n * 1.3 + i * .4), 1.2 if (n + i) % 2 else .7) for n in range(7) if GROUND - 36 + 46 * math.sin(n * 1.3 + i * .4) < GROUND - 2], TEAR)
    if i == 4: dust(f, CX, GROUND - 1, 8, 42, .8, 3)
    return f
HT = steps(BASE,
    dict(x=7, lean=17, sq=.93, wide=1.04, h1=(-36, -34), h2=(12, -40), jaw=1.3, eyes=.14, brow=1.4, cry=1.3, tip=(-8, -3), hem=-.6, t=.1, peels=((-34, -46, -1.1, 1.2, 0, 1),)),
    dict(x=13, lean=23, sq=.91, bare=1, h1=(-38, -42), h2=(14, -46), jaw=1.4, tip=(-10, -5), hem=-.8, t=.2, peels=((-46, -66, -2.2, 1.25, 0, 1),)),
    dict(x=12, lean=6, sq=.95, wide=1.03, h1=(-26, -24), h2=(2, -22), jaw=1., eyes=.6, tip=(5, 3), hem=.5, cry=1.1, t=.35, peels=((-58, -56, -3.2, 1.2, 0, 1),)),
    dict(x=9, lean=-4, sq=1.01, wide=1., h1=(-24, -18), h2=(-4, -17), jaw=.6, eyes=1., tip=(2, 0), hem=.2, t=.5, peels=((-66, -26, -4.2, 1.15, 0, 1),)),
    dict(x=5, lean=-1, sq=.94, wide=1.04, bare=0, hood=.55, h1=(-25, -33), h2=(5, -34), jaw=.3, eyes=.9, tip=(-1, 3), hem=0., cry=.8, t=.68, peels=((-70, -13, -3.0, 1.1, 0, 1),)),
    dict(x=2, lean=-3, sq=1.02, wide=.99, hood=.88, h1=(-21, -16), h2=(-6, -15), jaw=.35, eyes=1., brow=1.1, tip=(1, -1), cry=.7, t=.85, peels=((-70, -12, -3.2, 1.05, 0, 1),)), None)
def hurt(i):
    if i == 6: return idle(0)
    f = figure(**HT[i]); (i < 3) and splash(f, CX - 14 - 6 * i, GROUND - 40 - 4 * i, .5 + .5 * i, 9, i); return f
PA, PB, PC = (-54, -12.6, -3.0, 1.1, 0, 1), (49, -11.6, 3.3, 1., 1, -1), (-27, -9.6, -3.2, .85, 2, 1)
DT = steps(BASE, dict(HT[0]), dict(HT[1]),
    dict(x=11, lean=2, sq=.98, wide=1.01, bare=1, h1=(-26, -26), h2=(4, -24), jaw=.8, eyes=1., brow=1.4, tip=(4, 1), cry=1.1, pool=.9, t=.35, peels=((-56, -46, -3., 1.15, 0, 1),)),
    dict(x=9, lean=9, sq=.90, wide=1.06, h1=(-28, -34), h2=(14, -36), jaw=1.2, eyes=.3, tip=(6, 4), hem=.9, t=.48, peels=(PA,)),
    dict(x=8, lean=-5, sq=1.05, wide=.98, bare=2, h1=(-30, -30), h2=(8, -32), jaw=.9, eyes=1., tip=(-5, -4), hem=0., pool=.95, t=.58, peels=(PA, (44, -48, 1.7, 1.05, 1, -1))),
    dict(x=7, lean=5, sq=.90, wide=1.07, h1=(-26, -20), h2=(6, -20), jaw=1.2, eyes=.25, tip=(5, 3), hem=.8, t=.68, peels=(PA, PB)),
    dict(x=5, lean=-3, sq=1.08, wide=.96, bare=3, jaw=.7, eyes=1.1, tip=(-4, -4), hem=0., pool=1., t=.76, cry=.8, peels=(PA, PB, (-32, -34, -2., .9, 2, 1))),
    dict(x=5, lean=-1, sq=1., wide=1., jaw=.1, eyes=1.1, look=(-1.4, .6), tip=(0, 2), t=.84, peels=(PA, PB, PC)),
    dict(x=5, lean=-1, sq=.93, wide=1.04, jaw=.3, eyes=.8, look=(.8, 1.2), tip=(3, 5), pool=1.1, t=.92, cry=1.),
    dict(x=5, lean=-2, sq=.80, wide=1.09, jaw=.1, eyes=.35, tip=(3, 8), pool=1.2, t=.0, cry=.8), dict(sq=.66, wide=1.14, eyes=.1, tip=(4, 10), pool=1.28, cry=.5, jaw=0.))
def death(i):
    f = figure(**DT[min(i, len(DT) - 1)])
    if i in (4, 6): splash(f, CX + 6, GROUND - 38 + 4 * (i - 4), 1.1, 11, i); dust(f, CX + 6, GROUND - 1, 6, 30, .6, 3)
    f.gone = {11: .10, 12: .27, 13: .47, 14: .68, 15: .90, 16: 9}.get(i, 0); return f
CLIPS = dict(idle=(idle, 24), attack=(attack, 10), cast=(cast, 12), hurt=(hurt, 7), death=(death, 17)); STRIKES = dict(attack=[5]); VOICE, LIGHT, BITS = 'mourner', TEAR, SKIN
