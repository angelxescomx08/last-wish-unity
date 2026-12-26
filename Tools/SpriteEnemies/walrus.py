"""Morsa Rompehielos: it does not go round a wall."""
import kit; CANVAS = kit.SMALL; kit.canvas(*CANVAS)
from kit import *
HIDE = ramp('1c1420', '40283a', '6d4650', '9c6e68', 'c99a86', 'ecc9ac'); TUSK = ramp('5a5a72', 'a4a6b4', 'e6e4da', 'ffffff'); IRON = ramp('141824', '333c50', '64738c', 'a3b4c6', 'e2edf2'); ICE = ramp('28508c', '4d8fc6', '92d0ec', 'e2fbff'); SNOUT = ramp('4a2c38', '8a5a5c', 'c8948a', 'f0cdb8'); LEATHER = ramp('2a161a', '5a3128', '8f5a3c')
PALETTE = HIDE + TUSK + IRON + ICE + SNOUT + LEATHER
BASE = dict(x=0, y=0, h=(-19, -44, 0.), b=0., sq=1., f1=(-13, 0), f2=(4, 0), jaw=0., eye=1., tail=0., bits=(), br=0.)
def figure(q=None, **kw):
    p = {**BASE, **(q or {}), **kw}; f = Fig(); ox, oy = CX + p['x'], GROUND - p['y']; sq, bl = p['sq'], p['b']; at = lambda a, b: (ox + a + bl * -b / 40., min(GROUND + 1, oy + b * sq)); t = p['tail']
    f.form([at(36, -9), at(47, -9 - t * 3), at(58, -14 - t * 6) + (1,), at(54, -5 - t * 3), at(58, 1 - t) + (1,), at(46, 0), at(36, -1)], HIDE, 4, -.08)
    f.form([at(4, -18), at(p['f2'][0] - 1, -10), at(p['f2'][0] - 9, p['f2'][1] - 1) + (1,), at(p['f2'][0] + 7, p['f2'][1] + 1), at(16, -10)], HIDE, 5, -.18)
    m = f.form([at(-20, -52), at(-6, -58), at(9, -50), at(24, -36), at(38, -20), at(42, -6), at(32, 1), at(10, 1), at(-12, 1), at(-25, -8), at(-29, -26), at(-28, -42)], HIDE, 17, .03, .10, 1)
    for k in range(3): f.stroke([at(-22 + k * 2, -13 - k * 7), at(-8 + k * 3, -9 - k * 7), at(6 + k * 4, -12 - k * 7)], HIDE[1], .7, m)
    for a, b, z in ((20, -24, 2.4), (28, -14, 1.8), (13, -34, 2), (4, -20, 1.6), (22, -8, 1.8)): f.ink((((X - at(a, b)[0]) / z) ** 2 + ((Y - at(a, b)[1]) / z / .7) ** 2 < 1) & m, HIDE, .46 - (Y - at(a, b)[1]) * .04, .3)
    # harness and the plate on its back
    f.limb([at(-27, -30), at(-8, -22), at(12, -28), at(17, -44)], (2.3, 2.4, 2.4, 2.2), LEATHER, .12, n=40); z = at(-6, -22.5); f.orb(z[0], z[1], 3.4, 3.4, IRON, .1)
    f.form([at(-4, -60), at(9, -55), at(22, -41), at(24, -33), at(12, -39), at(0, -50)], IRON, 5, .04); 
    for a, b in ((1, -55), (9, -50), (17, -42)): z = at(a, b); f.orb(z[0], z[1], 1.3, 1.3, IRON, .25); f.slab([(z[0] - 1, z[1] - 4), (z[0] + 5, z[1] - 13), (z[0] + 5, z[1] - 1)], ICE, .7, .4)
    # head
    hx_, hy_ = at(*p['h'][:2]); r = p['h'][2]; c, s = math.cos(r), math.sin(r); R = lambda a, b: (hx_ + a * c - b * s, hy_ + a * s + b * c); j = p['jaw']
    f.form([R(4, 5), R(-10, 9 + j * 3), R(-15, 13 + j * 6), R(-6, 17 + j * 6), R(6, 13)], HIDE, 5, -.08); 
    if j > .1: f.flat(ring([R(-14, 8), R(-3, 8), R(-3, 11 + j * 4), R(-13, 13 + j * 5)]), LEATHER[0])
    h = f.form([R(12, -8), R(5, -15), R(-5, -15), R(-13, -9), R(-17, 0), R(-10, 8), R(4, 10), R(13, 5)], HIDE, 9, .06, .1, 2)
    f.form([R(-9, -11), R(-2, -17.6), R(8, -16.6), R(13, -8), R(4, -10.6), R(-4, -9.6)], IRON, 4, .08); f.slab([R(-6, -16), R(-1, -28), R(3, -17)], ICE, .72, .4); f.slab([R(3, -17), R(9, -26), R(9, -14.6)], ICE, .6, .4)
    f.eye(*R(-5.6, -4.8), 2.7, 2.4, FROST, p['eye'], .3, HIDE[0], cut=h)
    tk = lambda a, b, L, lo, k: (f.limb([R(a, b), R(a - 1.5, b + L * .5), R(a - 6 + k, b + L)], (3., 2.6, .6), TUSK, lo, n=30), f.limb([R(a, b + 1), R(a - .6, b + 5)], (3.2, 3.1), IRON, lo, n=8))
    tk(-8, 5, 24, -.12, 1)
    for a, b, w in ((-8, 3, 6), (-17, 2.6, 7)): z = R(a, b); f.orb(z[0], z[1], w, 5.8, SNOUT, .04); [f.flat((np.abs(X - z[0] - i * 2.6 + .8) < .6) & (np.abs(Y - z[1] - k * 2 + .5) < .6), SNOUT[0]) for i in (-1, 0, 1) for k in (0, 1)]
    z = R(-14, -2.6); f.orb(z[0], z[1], 3.6, 2.2, LEATHER, .0)
    for k in range(5): z = R(-20 + k * 3.4, 6); f.stroke([z, (z[0] - 2 + k * .4, z[1] + 4), (z[0] - 1.6 + k * .8, z[1] + 7.4)], TUSK[1], .5, np.ones((H, W), bool), 10)
    tk(-18, 5, 26, .05, 0)
    f1 = p['f1']; f.form([at(-12, -22), at(f1[0] - 8, -11 + f1[1] * .5), at(f1[0] - 17, f1[1] - 2) + (1,), at(f1[0] - 12, f1[1] + 1), at(f1[0] + 5, f1[1] + 1), at(3, -9), at(2, -20)], HIDE, 6, .08); 
    for k in range(3): f.stroke([at(f1[0] - 13 + k * 4.4, f1[1]), at(f1[0] - 11 + k * 4, f1[1] - 4)], HIDE[0], .6)
    for x, y, z in p['bits']: a = x * .7; f.slab([(CX + x - z, GROUND + min(0, y)), (CX + x, GROUND + min(0, y) - z * 1.5), (CX + x + z * .9, GROUND + min(0, y) - z * .3), (CX + x + z * .2, GROUND + min(0, y) + z * .7)], ICE, .75, .5)
    if p['br'] > 0: z = R(-21, 5); f.smoke([(z[0] - 4 - k * 5 * p['br'], z[1] + 1 - k * 1.5, (1.6 + k * .8) * (1.2 - p['br'] * .7), .95) for k in range(3)], ICE, seed=2)
    f.p = p; return f
def idle(i):
    t, b, l, l2, l3 = sway(i); q = (t * 2) % 1
    return figure(sq=1 + .016 * b, h=(-19 - .8 * l, -44 - .9 * l, .03 * l2), b=.6 * l, tail=.5 * l3, br=q if q < .75 else 0, eye={7: .4, 8: .1, 9: .5}.get(i, 1.), f1=(-13, 0))
AT = steps(BASE, None, dict(x=3, b=6, h=(-14, -48, .14), sq=.98, tail=.8), dict(x=7, b=14, h=(-6, -55, .42), sq=1.02, f1=(-15, -4), jaw=.4, tail=-.5), dict(x=8, b=17, h=(-4, -58, .56), sq=1.06, f1=(-18, -9), jaw=.7, eye=1.25), dict(x=-13, b=-15, h=(-32, -32, -.40), sq=.88, f1=(-22, 0), f2=(-4, 0), jaw=.9, eye=1.3, tail=1.5), dict(x=-15, b=-17, h=(-34, -29, -.44), sq=.86, jaw=.5), dict(x=-12, b=-10, h=(-28, -35, -.24), sq=.93, jaw=.2, tail=.4), dict(x=-7, b=-3, h=(-21, -43, -.05), sq=1.01, f1=(-16, 0), f2=(1, 0), jaw=0., eye=1.), dict(x=-3, b=1, h=(-18, -45, .04), sq=1.01, f1=(-13, 0), f2=(4, 0), tail=0.), None)
def attack(i):
    if i in (0, 9): return idle(0)
    k = i - 4; f = figure(AT[i], bits=[(-62 - j * 5 - k * 5, -4 - ((j * 13) % 22) - 12 * k + 6 * k * k, 3.4 - .4 * (j % 3)) for j in range(7)] if 0 <= k <= 3 else ())
    if 0 <= k <= 2: dust(f, CX - 58, GROUND + 1, 9, (13, 20, 25)[k], (1.1, .9, .45)[k], 3, ICE)
    if k == 0: sweep(f, CX - 22, GROUND - 40, 44, 5.0, 2.7, 9, 1., FROST)
    return f
CT = steps(BASE, None, dict(b=3, h=(-17, -42, .06), sq=.95, eye=.6), dict(b=6, h=(-14, -47, .22), sq=1.04, eye=.4, tail=-.6), dict(b=9, h=(-11, -52, .44), sq=1.08, jaw=.5, eye=.8), dict(b=11, h=(-9, -55, .62), sq=1.10, jaw=1.2, eye=1.2, f1=(-14, -3), tail=1.), dict(h=(-9, -56, .70), jaw=1.4, sq=1.11, tail=-1.), dict(h=(-10, -55, .64), jaw=1.3, tail=1.), dict(h=(-9, -56, .70), jaw=1.4, tail=-1.), dict(b=8, h=(-12, -52, .46), jaw=1., sq=1.06, tail=.6, f1=(-13, 0)), dict(b=4, h=(-16, -48, .2), jaw=.5, sq=1.02, tail=0.), dict(b=1, h=(-18, -45, .06), jaw=.1, sq=1., eye=1.), None)
def cast(i):
    if i in (0, 11): return idle(0)
    f = figure(CT[i])
    if 4 <= i <= 8:                                              # a roar that freezes over
        for q in range(3): r = 12 + ((q / 3 + i * .21) % 1) * 34; d = np.hypot(X - CX + 26, Y - GROUND + 62); an = np.abs(np.arctan2(Y - GROUND + 62, X - CX + 26) + 2.45); f.glow(np.where((np.abs(d - r) < 1.5) & (np.minimum(an, tau - an) < .6) & ~f.solid, 1. - r / 60, 0), FROST)
    return f
HT = steps(BASE, dict(x=4, b=8, h=(-9, -50, .40), jaw=.7, eye=.2, sq=.97, f1=(-12, -3), tail=1.2), dict(x=9, b=14, h=(-2, -53, .62), jaw=1.1, eye=.1, sq=.95, f1=(-13, -7), tail=-1.), dict(x=8, b=9, h=(-9, -50, .36), jaw=.6, eye=.5, sq=.98, f1=(-12, -2)), dict(x=5, b=1, h=(-18, -44, .02), jaw=.3, eye=.8, sq=1.02, f1=(-13, 0), tail=.4), dict(x=2, b=-2, h=(-21, -43, -.06), jaw=.1, eye=1., sq=1.01, tail=0.), dict(x=1, b=0, h=(-19, -44, 0)), None)
def hurt(i): return idle(0) if i == 6 else figure(HT[i], bits=[(-22 + k * 14, -58 - (k * 7) % 9 - i * 5 + i * i * 4, 2.6) for k in range(4)] if i < 4 else ())
DT = steps(BASE, dict(HT[0]), dict(HT[1]), dict(x=8, b=9, h=(-10, -55, .7), jaw=1.4, eye=1.3, sq=1.06, tail=1.4), dict(x=6, b=-2, h=(-21, -45, .2), jaw=.9, eye=.8, sq=.98, tail=0., f1=(-16, 0)), dict(b=-10, h=(-30, -34, -.15), jaw=.6, eye=.5, sq=.90, f1=(-22, 0)), dict(b=-14, h=(-36, -22, -.35), jaw=.4, eye=.35, sq=.80, f1=(-26, 0), f2=(10, 0)), dict(b=-15, h=(-40, -13, -.52), jaw=.3, eye=.2, sq=.72, tail=-.6), dict(h=(-41, -12, -.6), sq=.66, eye=.12), dict(sq=.64, eye=.06), dict(sq=.63))
def death(i):
    f = figure(DT[min(i, 9)]); f.gone = {11: .10, 12: .27, 13: .47, 14: .68, 15: .90, 16: 9}.get(i, 0)
    if i in (6, 7, 8): dust(f, CX - 20, GROUND + 1, 11, (30, 40, 46)[i - 6], (1., .8, .4)[i - 6], 5, ICE, .3)
    return f
CLIPS = dict(idle=(idle, 24), attack=(attack, 10), cast=(cast, 12), hurt=(hurt, 7), death=(death, 17)); STRIKES = dict(attack=[4])
