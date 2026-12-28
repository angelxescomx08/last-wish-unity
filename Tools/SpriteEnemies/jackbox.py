"""Caja Sorpresa: the tune always stops at the same note. Somebody has to turn the handle one more time, and somebody always does."""
import kit; CANVAS = (240, 176, 146, 160); kit.canvas(*CANVAS)
from kit import *
from fair import At, clips, gaze
BOX = ramp('160e2c', '33205e', '5c3a9a', '8e68cc', 'c8a8f0'); GOLD = ramp('4a2208', 'a8641a', 'f0b83c', 'fff0a0'); RED = ramp('300818', '8a1830', 'dc3a44', 'ff8a6a'); PALE = ramp('544a68', '9c94b0', 'dcd6e0', 'fffaf4'); STEEL = ramp('20283a', '5a6c84', 'b4c8d8', 'ffffff'); TEAL = ramp('082c34', '147078', '34b8a8', 'a4f4d4')
PALETTE = BOX + GOLD + RED + PALE + STEEL + TEAL; GAZE = ramp('5a3a08', 'd8901c', 'ffd840', 'fff8a0')
def glove(f, z, a, k=1., o=0., lo=0.):
    c, s = math.cos(a), math.sin(a); Q = lambda i, j: (z[0] + (i * c - j * s) * k, z[1] - (i * s + j * c) * k); f.orb(z[0], z[1], 6 * k, 5.6 * k, PALE, lo + .06)
    for j, l in ((-3.6, 6), (0, 7.5 + o), (3.6, 6)): f.limb([Q(3, j), Q(5 + l, j * (1 + .4 * o))], (2.5 * k, 2.2 * k), PALE, lo + .06, n=10)
    f.limb([Q(-1, 4), Q(4, 8 + o)], (2.3 * k, 1.9 * k), PALE, lo + .1, n=10); f.limb([Q(-6, -4), Q(-6, 4)], (2.4 * k, 2.4 * k), RED, lo + .1, n=10)
def figure(p, t):
    f = Fig(); A = At(p, CX, GROUND); s = lambda k: math.sin(tau * (t - k)); out = p['out']; hx, hy, hr = p['head']; lid = p['lid']; T0 = 46
    r = 2.6 * lid; c0, s0 = math.cos(r), math.sin(r); K = lambda a, b: A(27 - a * c0 + b * s0, T0 + a * s0 + b * c0)                         # the lid swings on the back edge
    if lid > .35: f.form([K(0, 0), K(58, 0), K(58, 6), K(0, 6)], BOX, 3, -.12, soft=False); f.form([K(3, -1), K(55, -1), K(55, 1.6), K(3, 1.6)], GOLD, 2, -.1, soft=False)
    f.form([A(27, 3), A(37, 9), A(37, 48), A(27, T0)], BOX, 5, -.25, soft=False)
    a = p['crank']; z = A(33, 28); e = (z[0] + 5 + 10 * math.cos(a), z[1] - 10 * math.sin(a)); f.limb([z, (z[0] + 5, z[1]), e], (2, 2, 1.8), STEEL, 0, n=20); f.limb([e, (e[0] + 6, e[1])], (2.8, 2.8), RED, .1, n=8)
    f.form([A(-31, 3), A(27, 3), A(27, T0), A(-31, T0)], BOX, 9, .02, soft=False)
    if lid > .06: f.form([A(-29, T0 - 1), A(25, T0 - 1), A(34, T0 + 4), A(-20, T0 + 4)], BOX, 2, -.6, soft=False)
    if out > .06:                                                                                                   # the spring, and what is at the end of it
        B, E = A(-1, T0), A(-1 + hx, T0 + hy - 13); n = 7; dx, dy = E[0] - B[0], E[1] - B[1]; L = math.hypot(dx, dy) or 1; u = (dx / L, dy / L)
        cc = curve([B, ((B[0] + E[0]) / 2 + p['bow'], (B[1] + E[1]) / 2), E], np.linspace(0, 1, n * 2 + 1))
        for k in range(n * 2): q = cc[k], cc[k + 1]; w = 9 - 3 * k / (n * 2); sd = 1 if k % 2 else -1; f.limb([(q[0][0] - u[1] * w * sd, q[0][1] + u[0] * w * sd), (q[1][0] + u[1] * w * sd, q[1][1] - u[0] * w * sd)], (1.9, 1.9), STEEL, -.3 if k % 2 else .06, n=14)
        c, sn = math.cos(hr), math.sin(hr); H0 = A(-1 + hx, T0 + hy); Q = lambda i, j: (H0[0] + i * c + j * sn, H0[1] + i * sn - j * c)
        for sd, key in ((1, 'gfar'), (-1, 'gnear')):
            if sd < 0: continue
            g = p[key]; z = Q(g[0], g[1]); f.limb([Q(8, -13), Q((8 + g[0]) / 2 + 7, min(-15, g[1] - 5)), z], (3.4, 2.8, 2.6), TEAL, -.12); glove(f, z, g[2], .95, p['mouth'] * .5, -.1)
        for k in range(7): a = math.pi * (1.05 + .15 * k); z = Q(16 * math.cos(a), -13 + 7 * math.sin(a)); f.orb(z[0], z[1], 5.4, 4.6, (RED, GOLD)[k % 2], .05)                    # ruff
        for sd in (-1, 1): [f.orb(*Q(sd * (15 + j), 3 + i * 5), 5, 5, RED, -.08 if sd > 0 else .05) for i, j in ((-1, 0), (0, 3), (1, 1))]
        f.orb(*Q(0, 0), 16, 15, PALE, .06, rot=hr)
        for x, y in ((-7, 4), (5.5, 4.5)): z = Q(x, y); f.stroke([Q(x, y + 8), Q(x, y - 6)], TEAL[2], 1.5); gaze(f, z, 3.9, 4.2, GAZE, p['eye'], .45 if x < 0 else -.45, BOX[0])
        mo = p['mouth']; M = [Q(-11, -4), Q(0, -5.5), Q(9.5, -3), Q(6, -8 - 5 * mo), Q(-1, -10 - 6 * mo), Q(-8, -8 - 5 * mo)]; f.form([(x, y) for x, y in M], RED, 3, .12); mm = ring([Q(-8.5, -5.4), Q(0, -6.6), Q(7, -4.8), Q(4.4, -7.4 - 4 * mo), Q(-1, -8.6 - 5 * mo), Q(-6, -7.4 - 4 * mo)]); f.flat(mm, BOX[0]); f.teeth(Q(-8, -5.6), Q(6.6, -5), 6, 2.6 + 1.6 * mo, PALE, .9)
        f.orb(*Q(-3, -1), 3.6, 3.4, RED, .22)
        tip = [Q(0, 12), Q(6, 24), Q(17 + 2 * s(.2) + p['hat'], 27), Q(24 + 3 * s(.3) + p['hat'] * 1.6, 17)]; f.form([Q(-13, 9), Q(-9, 16), Q(1, 25), Q(9, 21), Q(14, 9), Q(0, 12)], BOX, 7, .05); f.limb(tip[1:], (6, 4.6, 1.6), BOX, .03); f.orb(tip[3][0], tip[3][1], 3.6, 3.6, GOLD, .15); f.limb([Q(-13.5, 9), Q(0, 13), Q(14, 9)], (2.4, 2.6, 2.4), GOLD, .05, n=24)
        g = p['gnear']; z = Q(g[0], g[1]); f.limb([Q(-8, -13), Q((-8 + g[0]) / 2 - 7, min(-15, g[1] - 5)), z], (3.6, 3., 2.8), TEAL, .05); glove(f, z, g[2], 1.05, p['mouth'] * .5, .05)
    # the box itself: a star, corners, and a lid that never closes well
    if out > .06 or lid > .35: f.form([A(-33, T0 - 6), A(27, T0 - 6), A(27, T0), A(-33, T0)], GOLD, 3, .02, soft=False)
    else:
        w = 13 * lid / .35; f.flat(poly([A(-29, T0 - 2), A(26, T0 - 2), A(26, T0 + w + 1), A(-29, T0 + w + 1)]), BOX[0])
        for x in (-11, 3): z = A(x, T0 + w * .42); f.eye(z[0], z[1], 4.4, 3.4, GAZE, p['eye'] * min(1, lid / .2), 0, BOX[0])
        f.form([A(-34, T0 + w), A(28, T0 + 1), A(39, T0 + 4), A(39, T0 + 9), A(29, T0 + 8), A(-34, T0 + w + 7)], BOX, 4, .12, soft=False); f.form([A(-34, T0 + w - 1), A(28, T0), A(28, T0 + 3), A(-34, T0 + w + 2)], GOLD, 2, .05, soft=False)
        if w > 2: [f.limb([A(x, T0 + w + 1), A(x - .5, T0 - 5)], (2.2, 2.), PALE, .06, n=8) for x in (-24, -20, 16, 20)]
    for x, y in ((-31, 3), (21, 3)): f.form([A(x, y), A(x + 6, y), A(x + 6, y + 6), A(x, y + 6)], GOLD, 2, .05, soft=False)
    f.form([A(-32, 0), A(28, 0), A(28, 5), A(-32, 5)], GOLD, 2, -.05, soft=False); q = A(-2, 23); st = [(q[0] + (12 if k % 2 == 0 else 5.4) * math.sin(k * math.pi / 5), q[1] - (12 if k % 2 == 0 else 5.4) * math.cos(k * math.pi / 5)) for k in range(10)]; f.form(st, GOLD, 5, .02, soft=False); f.orb(q[0], q[1], 3, 3, RED, .15)
    if p['conf'][0]:
        u = p['conf'][1]
        for k in range(p['conf'][0]): a = 1.0 + (k * .618 % 1) * 2.4; v = 26 + (k * 7) % 22; x, y = CX + p['x'] - 1 + hx * .6 + math.cos(a) * v * (.6 + u * 1.3), GROUND - T0 - hy - math.sin(a) * v * u * 1.3 + 40 * u * u; y = min(GROUND, y); q = k * 1.7 + u * 6; f.slab([(x - 2.6 * math.cos(q), y - 1.4), (x + 2.6 * math.cos(q), y - 2.2), (x + 2 * math.cos(q), y + 2), (x - 2.2 * math.cos(q), y + 1.6)], (GOLD, RED, TEAL, PALE)[k % 4], .75)
    f.p = p; return f
GF, GN = (24, -10, .6), (-24, -10, 2.6)
KEYS = dict(out=dict(rest=0, attack=[0, 0, 0, 0, 1, 1, 1, 1, 0, 0], cast=[0, 0, 0, 0, 1, 1, 1, 1, 1, 1, 0, 0], hurt=[1, 1, 1, 1, 0, 0, 0], death=[1] * 10), lid=dict(rest=.2, idle=lambda t: .13 + .1 * max(0, math.sin(tau * t)) + .05 * max(0, math.sin(tau * 2 * t)), attack=[.15, .05, 0, .0, 1, 1, .95, .8, .3, .15], cast=[.15, .05, 0, .02, .9, 1, 1, 1, .95, .7, .3, .15], hurt=[.8, 1, .9, .6, .3, .2, .2], death=[.8, 1, 1, 1, 1, 1, 1, 1, 1, 1]),
    crank=dict(rest=1.2, idle=lambda t: 1.2 + .5 * math.sin(tau * t), attack=[1.2, -.6, -3, -5, -5, -5, -5, -5, -5.1, -5.1], cast=[1.2, 0, -2, -4, -6, -8, -10, -11, -11.3, -11.3, -11.3, -11.3], hurt=[2, 2.6, 2.2, 1.5, 1.2, 1.2, 1.2], death=[2, 3, 3.4, 3.8, 4.2, 4.6, 4.7, 4.7, 4.7, 4.7]),
    head=dict(rest=(0, 0, 0.), attack=[(0, 0, 0.)] * 4 + [(-54, 12, -.5), (-60, 4, -.6), (-34, 24, -.2), (-10, 14, .1), (0, 0, 0.), (0, 0, 0.)], cast=[(0, 0, 0.)] * 4 + [(-2, 40, 0.), (3, 48, .15), (-5, 42, -.18), (4, 45, .16), (-3, 40, -.1), (0, 16, 0.), (0, 0, 0.), (0, 0, 0.)], hurt=[(6, 22, .3), (13, 28, .5), (8, 22, .3), (2, 12, 0.), (0, 0, 0.), (0, 0, 0.), (0, 0, 0.)], death=[(6, 22, .3), (13, 28, .5), (4, 48, -.1), (-14, 44, -.5), (-34, 26, -1.), (-46, 0, -1.5), (-50, -20, -1.8), (-51, -24, -1.85), (-52, -26, -1.9), (-52, -26, -1.9)]), bow=dict(rest=0, attack=[0, 0, 0, 0, 6, 4, -6, 3, 0, 0], cast=[0, 0, 0, 0, 0, -5, 6, -5, 4, 0, 0, 0], death=[0, -4, 4, 8, 4, -6, -14, -16, -16, -16]),
    eye=dict(rest=1., idle=lambda t: .1 if .45 < t < .5 or .54 < t < .57 else 1., hurt=[.2, .2, .4, .8, 1, 1, 1], death=[.2, .2, 1.2, .9, .6, .4, .2, .1, .05, .05]), mouth=dict(rest=.3, attack=[.3, .3, .3, .3, 1.4, 1.3, .8, .4, .3, .3], cast=[0, 0, 0, 0, 1.2, .5, 1.3, .5, 1.2, .5, .3, .3], hurt=[1, 1, .6, .3, .3, .3, .3], death=[1, 1.1, 1.4, 1.2, .9, .7, .6, .6, .6, .6]), hat=dict(rest=0, attack=[0, 0, 0, 0, 12, 4, -8, -2, 0, 0], cast=[0, 0, 0, 0, -6, 6, -6, 6, -4, 0, 0, 0]),
    gfar=dict(rest=GF, attack=[GF] * 4 + [(-14, -26, 2.8), (-20, -24, 3.), (14, -16, 1.4), (20, -12, .8), GF, GF], cast=[GF] * 4 + [(26, 8, 1.2), (30, 2, .8), (27, 12, 1.2), (30, 4, .8), (26, 0, .7), GF, GF, GF], death=[GF, GF, (28, 14, 1.2), (28, 6, 1.), (24, -4, .8), (20, -10, .6), GF, GF, GF, GF]), gnear=dict(rest=GN, attack=[GN] * 4 + [(-32, -4, 3.1), (-36, -8, 3.2), (-28, -14, 2.8), (-22, -12, 2.6), GN, GN], cast=[GN] * 4 + [(-26, 8, 2.), (-30, 2, 2.4), (-27, 12, 2.), (-30, 4, 2.4), (-26, 0, 2.5), GN, GN, GN], death=[GN, GN, (-28, 14, 2.), (-28, 6, 2.2), (-24, -4, 2.4), (-22, -8, 2.6), GN, GN, GN, GN]),
    conf=dict(rest=(0, 0.), cast=[(0, 0.)] * 4 + [(14, .15), (18, .4), (18, .65), (18, .9), (16, 1.1), (10, 1.25), (0, 0.), (0, 0.)], attack=[(0, 0.)] * 4 + [(10, .2), (10, .5), (9, .8), (6, 1.1), (0, 0.), (0, 0.)], death=[(0, 0.), (0, 0.), (12, .3), (12, .6), (12, .9), (12, 1.2), (12, 1.4), (12, 1.5), (12, 1.5), (12, 1.5)]))
CLIPS = clips(figure, KEYS, soft=.7, breath=1.1, sway=.012); STRIKES = dict(attack=[4], cast=[4])
