"""Planta Carnívora: shut it is a stone, open it is a mouth. It has all the time in the world."""
import kit; CANVAS = (224, 172, 134, 156); kit.canvas(*CANVAS)
from kit import *
from fair import At, clips
LEAF = ramp('0c1c1c', '17402c', '2a6a34', '5a9a38', 'a4cc50', 'e4f08a'); FLESH = ramp('2a0818', '6a1230', 'a82844', 'e05a5c', 'ff9c84'); POT = ramp('241018', '5c2822', '94482c', 'c87840', 'eeb070'); SOIL = ramp('140c12', '2c1c20', '4a3230', '6a4c40'); THORN = ramp('5a5a34', 'a8a860', 'e8e4a8', 'fffce0')
PALETTE = LEAF + FLESH + POT + SOIL + THORN; DROOL = ramp('2a5a14', '5aa020', 'b0e040', 'f0ffa0', 'ffffff')
def figure(p, t):
    f = Fig(); A = At(p, CX, GROUND); s = lambda k: math.sin(tau * (t - k)); o = p['open']; n = p['neck']
    for sd, k in ((1, .1), (-1, .3), (1, .5)):                  # leaves out of the pot
        w = 30 + 8 * (k > .4); q = [A(sd * 4, 22), A(sd * w * .6, 40 + 3 * s(k)), A(sd * w, 28 + 5 * s(k)), A(sd * (w + 8), 16 + 6 * s(k))]; f.limb(q, (2.4, 7.5, 6.5, .8), LEAF, -.06 - .08 * (sd > 0), n=26); f.stroke(q[:3], LEAF[1], .5)
    f.form([A(-19, 24), A(-15, 0), A(15, 0), A(19, 24)], POT, 9, .02, soft=False); f.form([A(-22, 24), A(-22, 30), A(22, 30), A(22, 24)], POT, 3, .12, soft=False); f.stroke([A(-9, 22), A(-5, 14), A(-8, 6)], POT[0], .7); f.form([A(-19, 29), A(0, 33), A(19, 29), A(0, 27)], SOIL, 3, .1)
    hx, hy = -6 + n[0], 78 + n[1]; stem = [A(2, 28), A(16 + 2 * s(.1), 44), A(8 + n[0] * .3 + 2 * s(.2), 60 + n[1] * .5), A(hx + 8, hy - 6)]; f.limb(stem, (5.2, 4.6, 4.2, 5.), LEAF, .02, n=40)
    for k in (.25, .5, .75): z = curve(stem, k); f.form([(z[0] - 5, z[1] + 2), (z[0] - 10, z[1] - 2, 1), (z[0] - 4, z[1] - 3)], THORN, 2, .1)
    r = p['lean'] * 1.4 + p['tilt']; c, sn = math.cos(r), math.sin(r); H0 = A(hx, hy); Q = lambda a, b: (H0[0] + a * c + b * sn, H0[1] + a * sn - b * c); g = 25 * o
    if o > .12:                                                  # the throat, between the two lids
        f.form([Q(-30, 4 + g * .5), Q(-10, 12 + g * .3), Q(14, 4), Q(-8, -10 - g * .3), Q(-30, -4 - g * .5)], FLESH, 8, -.25)
        f.limb([Q(8, -2), Q(-10, -4 - 2 * s(.2)), Q(-26 - 8 * o, -2 + 4 * s(.1))], (4.6, 3.8, 1.6), FLESH, .22, n=24)
    for sd in (-1, 1):                                          # the lower lid first
        e = sd * g; P = [Q(16, sd * 2), Q(6, sd * 17 + e * .25), Q(-14, sd * 22 + e * .65), Q(-32, sd * 11 + e), Q(-36, sd * 2 + e, ) , Q(-20, sd * 1 + e * .7), Q(0, sd * 1 + e * .3)]; m = f.form(P, LEAF, 10, .02 if sd > 0 else -.10)
        for a, b in ((-24, 13), (-12, 17), (0, 13)): z = Q(a, sd * b * .8 + e * .6); f.orb(z[0], z[1], 2.2, 1.8, FLESH, -.05)
        lip = [Q(4, sd * 1.5 + e * .2), Q(-16, sd * 2 + e * .65), Q(-36, sd * 2.5 + e)]; f.limb(lip, (1.6, 2.2, 1.8), FLESH, .1, n=30)
        for j in range(7): u = .12 + j * .145; z = curve(lip, u); L = 8.5 - 3 * abs(u - .55); a = r + (1.45 if sd < 0 else -1.45) * (1 if o > .1 else -.55) * -1; d = (-.35, (1 if sd > 0 else -1) * -1. if o < .1 else (1 if sd > 0 else -1)); d = (d[0], d[1]); f.form([(z[0] - 1.8, z[1]), (z[0] + d[0] * L, z[1] + d[1] * L * (1 if o > .1 else .9)), (z[0] + 1.8, z[1])], THORN, 2, .15, soft=False)
    for a, b in ((-2, 16), (-16, 21)): z = Q(a, b + g * .55); f.eye(z[0], z[1], 3.4, 3., DROOL, p['eye'], .35, LEAF[0])
    if o > .3:
        for j in range(4): u = (t * 2 + j * .27) % 1; z = Q(-28 + j * 9, -4 - g * .4); f.orb(z[0], min(GROUND, z[1] + 26 * u * u), 1.5, 2.2, LEAF, .35)
    f.p = p; return f
KEYS = dict(open=dict(rest=.05, idle=lambda t: .05 + .05 * max(0, math.sin(tau * t * 2)), attack=[.05, .3, .8, 1.1, .9, .02, .05, .2, .1, .05], cast=[.05, .05, .1, .2, .7, 1., 1.05, 1., .8, .4, .15, .05], hurt=[.5, .7, .4, .2, .1, .05, .05], death=[.5, .8, 1.1, 1., .8, .6, .5, .4, .35, .3]),
    neck=dict(rest=(0, 0), idle=lambda t: (2.5 * math.sin(tau * (t - .2)), 1.5 * math.sin(tau * t)), attack=[(0, 0), (5, 2), (12, 5), (15, 7), (-22, -10), (-30, -20), (-22, -14), (-10, -5), (-3, 0), (0, 0)], cast=[(0, 0), (0, -3), (2, -7), (3, -9), (0, 6), (-1, 10), (1, 10), (0, 8), (0, 3), (0, -4), (0, -1), (0, 0)], hurt=[(8, 2), (15, 0), (10, -2), (0, 0), (-3, 1), (0, 0), (0, 0)], death=[(8, 2), (15, 0), (4, 8), (-4, -4), (-12, -18), (-18, -32), (-22, -44), (-24, -50), (-25, -52), (-25, -53)]),
    tilt=dict(rest=0., idle=lambda t: .06 * math.sin(tau * (t - .35)), attack=[0, .1, .25, .3, -.2, -.35, -.2, -.05, 0, 0], cast=[0, 0, -.05, -.05, .3, .4, .4, .35, .15, 0, 0, 0], death=[.1, .2, .3, 0, -.2, -.35, -.45, -.5, -.5, -.5]), eye=dict(rest=1., idle=lambda t: .1 if .42 < t < .47 else 1., hurt=[.3, .2, .4, .8, 1, 1, 1], death=[.3, .2, 1.1, .8, .6, .4, .3, .2, .1, .05]))
CLIPS = clips(figure, KEYS); STRIKES = dict(attack=[4], cast=[4])
