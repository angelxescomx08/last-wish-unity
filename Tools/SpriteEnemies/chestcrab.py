"""Cangrejo de Cofre: it found a house with a lock. The gold came with it, and it does not know what it is for."""
import kit; CANVAS = (240, 150, 146, 134); kit.canvas(*CANVAS)
from kit import *
from fair import At, clips
SHELL = ramp('260a14', '6a1a22', 'b63a2c', 'ee7440', 'ffb874'); WOOD = ramp('1c0f12', '3e2220', '6e4028', 'a26a38', 'd49c58'); IRON = ramp('15161f', '383c4c', '6e7688', 'b4bec8'); GOLD = ramp('4a2a0c', 'a86a1a', 'f0c044', 'fff4a8')
PALETTE = SHELL + WOOD + IRON + GOLD; GAZE = ramp('0c3a4a', '1c90a0', '70f0e0', 'f0fffa')
def claw(f, z, ang, o, k, lo=0.):
    c, s = math.cos(ang), math.sin(ang); Q = lambda a, b: (z[0] + (a * c + b * s) * k, min(GROUND + 1, z[1] - (a * s - b * c) * k)); f.form([Q(-4, 6), Q(2, 14 + 7 * o), Q(14, 14 + 9 * o), Q(25, 5 + 8 * o), Q(12, 5 + 3 * o), Q(4, 1)], SHELL, 6, lo - .05)
    f.form([Q(-6, 3), Q(-3, -12), Q(10, -17 - 5 * o), Q(24, -11 - 7 * o), Q(29, -1 - 6 * o), Q(17, -4 - 3 * o), Q(5, 2)], SHELL, 8, lo + .05); f.teeth(Q(8, -.5), Q(24, -5 - 5 * o), 4, 3. * k, GOLD, .75); f.orb(*Q(3, -8), 2.4 * k, 2. * k, SHELL, .3)
def figure(p, t):
    f = Fig(); A = At(p, CX, GROUND); s = lambda k: math.sin(tau * (t - k)); lid = p['lid']; o = p['pinch']; hid = p['hide']; e = p['eyes']
    for j, sd in enumerate((1, 1, 1)):                                                                              # the far legs, behind
        x = 10 + j * 9; st = 2.2 * s(j * .3) if p['clip'] == 'idle' else 0; f.limb([A(x, 16), A(x + 12, 25 + st), A(x + 19 + j * 2, 1)], (3.6, 3., 1.2), SHELL, -.14)
    f.form([A(-22, 14), A(35, 14), A(39, 46), A(-19, 46)], WOOD, 8, .02, soft=False)                                 # its house
    for y in (24, 35): f.stroke([A(-20, y), A(37, y)], WOOD[0], .7)
    for x in (-12, 26): f.form([A(x, 13), A(x + 7, 13), A(x + 9, 47), A(x + 2, 47)], IRON, 2, .02, soft=False); [f.orb(*A(x + 4.5 + y * .06, y), 1.3, 1.3, IRON, .3) for y in (19, 40)]
    if lid > .06:
        f.form([A(-17, 46), A(-10, 50 + 9 * lid), A(8, 53 + 8 * lid), A(26, 51 + 8 * lid), A(36, 46)], GOLD, 5, .0, tex=.5)
        for k in range(9): z = A(-12 + k * 5.4, 50 + 7 * lid + 2.5 * (k % 3) - abs(k - 4) * .8); f.orb(z[0], z[1], 3.4, 2.6, GOLD, .1 + .08 * (k % 3), rot=k)
    r = lid * .95 + p['lean']; c0, s0 = math.cos(r), math.sin(r); H0 = A(38, 46); L = lambda a, b: (H0[0] - a * c0 + b * s0, H0[1] - a * s0 - b * c0)
    f.form([L(0, 0) + (1,), L(-1, 12), L(8, 21), L(28, 25), L(48, 21), L(58, 11), L(58, 0) + (1,)], WOOD, 9, .06); f.stroke([L(2, 10), L(28, 13), L(56, 9)], WOOD[0], .7)
    for a in (10, 44): f.limb([L(a, 0), L(a, 12), L(a + 2, 22)], (3.2, 3.2, 2.6), IRON, .02, n=18)
    f.form([L(-1, -2), L(59, -2), L(59, 3), L(-1, 3)], IRON, 2, .08, soft=False); f.form([L(50, 5), L(59, 5), L(58, -8), L(51, -8)], GOLD, 3, .1, soft=False); z = L(54.5, -1); f.flat(np.hypot(X - z[0], Y - z[1]) < 1.6, WOOD[0])
    hx = -24 + 13 * hid                                                                                             # the animal, at the door
    f.form([A(hx - 11, 13), A(hx - 13, 24), A(hx - 2, 33 - 3 * hid), A(hx + 13, 32), A(hx + 18, 18), A(hx + 8, 9)], SHELL, 9, .05)
    for k in range(3): f.orb(*A(hx - 4 + k * 6, 27 - k), 1.7, 1.4, SHELL, .3)
    for sd, dx in ((1, 5), (0, -6)):
        b, tp = A(hx + dx, 28), A(hx + dx - 4 + 2 * s(.1 + sd * .2), 28 + (17 + 3 * sd) * e); f.limb([b, (b[0] + 1.5, (b[1] + tp[1]) / 2), tp], (2.4, 2., 2.2), SHELL, .06, n=16); f.orb(tp[0], tp[1], 4.6, 4.6, SHELL, .15); f.eye(tp[0] - 1, tp[1], 3.1, 3.1, GAZE, p['eye'], .4, SHELL[0])
    m0 = A(hx - 8, 17); f.stroke([A(hx - 11, 17), m0, A(hx, 15.5)], SHELL[0], 1.1 + 1.6 * p['mouth']); [f.orb(*A(hx - 9 + k * 4, 13 - 1.5 * abs(s(k * .3))), 1.6, 2.6, SHELL, .22) for k in range(3)]
    for j in range(3):
        x = -14 + j * 11; st = 2.2 * s(.5 + j * .3) if p['clip'] == 'idle' else 0; f.limb([A(x + 6 * hid, 13), A(x - 9, 21 + st), A(x - 15 - j * 1.5, 0)], (3.9, 3.2, 1.2), SHELL, .04)
    for which, k, lo in (('far', .78, -.08), ('near', 1.12, .04)):
        a, b, g = p[which]; root = A(hx + (4 if which == 'far' else -4), 20 if which == 'near' else 25); z = A(hx + a, b); f.limb([root, ((root[0] + z[0]) / 2, (root[1] + z[1]) / 2 + 6), z], (3.6, 3.2, 3.8), SHELL, lo); claw(f, z, g, o, k, lo)
    f.p = p; return f
N, R = (-23, 21, 2.5), (-15, 42, 2.1)
KEYS = dict(lid=dict(rest=.03, idle=lambda t: .05 + .05 * max(0, math.sin(tau * t)), attack=[.03, .06, .1, .1, .35, .2, .1, .05, .03, .03], cast=[.03, .1, .3, .45, .5, .3, 0, 0, 0, 0, .02, .03], hurt=[.6, .8, .5, .25, .1, .05, .03], death=[.6, .8, 1.2, 1.4, 1.5, 1.55, 1.55, 1.55, 1.55, 1.55]),
    hide=dict(rest=0, cast=[0, .1, .1, 0, .3, .8, 1.3, 1.4, 1.3, .8, .3, 0]), eyes=dict(rest=1., idle=lambda t: 1 + .08 * math.sin(tau * (t - .1)), attack=[1, .9, .8, .8, 1.15, 1.1, 1, 1, 1, 1], cast=[1, 1.1, 1.2, 1.2, .8, .4, .2, .2, .3, .6, .9, 1], hurt=[.6, .5, .7, .9, 1, 1, 1], death=[.6, .5, 1.3, 1.1, .8, .6, .4, .3, .2, .2]),
    eye=dict(rest=1., idle=lambda t: .1 if .3 < t < .36 else 1., hurt=[.3, .2, .5, .9, 1, 1, 1], death=[.3, .2, 1.2, .8, .6, .4, .2, .1, .05, .05]), mouth=dict(rest=0, attack=[0, 0, .3, .5, 1.2, 1, .5, .2, 0, 0], hurt=[1, 1, .6, .2, 0, 0, 0], death=[1, 1.2, 1.4, 1, .8, .6, .5, .5, .5, .5]),
    pinch=dict(rest=.3, idle=lambda t: .35 + .25 * math.sin(tau * t * 2), attack=[.3, .7, 1.1, 1.3, 1.2, -.05, -.05, .1, .2, .3], cast=[.3, .5, .9, 1.1, .4, 0, 0, 0, 0, .1, .2, .3], hurt=[1, 1.2, .8, .5, .3, .3, .3], death=[1, 1.2, 1.3, 1, .7, .4, .3, .2, .2, .2]),
    near=dict(rest=N, idle=lambda t: (-23 + 1.5 * math.sin(tau * t), 21 + 2 * math.sin(tau * (t - .2)), 2.5 + .08 * math.sin(tau * (t - .3))), attack=[N, (-18, 24, 2.3), (-10, 34, 2.), (-7, 40, 1.8), (-42, 26, 3.), (-50, 20, 3.15), (-44, 18, 3.), (-34, 19, 2.8), (-27, 20, 2.6), N], cast=[N, (-26, 26, 2.3), (-30, 36, 2.), (-30, 42, 1.8), (-22, 34, 1.9), (-15, 26, 1.8), (-14, 23, 1.7), (-14, 23, 1.7), (-14, 23, 1.7), (-17, 23, 2.), (-20, 22, 2.3), N], hurt=[(-20, 30, 2.), (-17, 36, 1.8), (-20, 30, 2.1), (-23, 24, 2.4), N, N, N], death=[(-20, 30, 2.), (-17, 36, 1.8), (-24, 40, 1.9), (-28, 32, 2.4), (-32, 22, 2.9), (-33, 16, 3.2), (-34, 12, 3.3), (-34, 10, 3.35), (-34, 9, 3.4), (-34, 9, 3.4)]),
    far=dict(rest=R, idle=lambda t: (-15 + 1.2 * math.sin(tau * (t - .4)), 42 + 2.2 * math.sin(tau * (t - .5)), 2.1 - .08 * math.sin(tau * t)), attack=[R, (-13, 44, 2.), (-8, 48, 1.8), (-7, 49, 1.7), (-26, 42, 2.6), (-30, 38, 2.8), (-26, 38, 2.6), (-20, 40, 2.3), (-16, 42, 2.1), R], cast=[R, (-17, 46, 2.), (-22, 52, 1.8), (-22, 56, 1.7), (-14, 46, 1.9), (-8, 38, 2.), (-7, 36, 2.), (-7, 36, 2.), (-7, 36, 2.), (-10, 38, 2.), (-13, 41, 2.1), R], hurt=[(-10, 48, 1.7), (-7, 52, 1.5), (-10, 48, 1.8), (-14, 44, 2.), R, R, R], death=[(-10, 48, 1.7), (-7, 52, 1.5), (-13, 54, 1.8), (-17, 44, 2.3), (-20, 34, 2.7), (-22, 26, 3.), (-23, 22, 3.1), (-23, 20, 3.1), (-23, 20, 3.1), (-23, 20, 3.1)]))
CLIPS = clips(figure, KEYS, soft=.6, breath=1.2, sway=.012); STRIKES = dict(attack=[4])
