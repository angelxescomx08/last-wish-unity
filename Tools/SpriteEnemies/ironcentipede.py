"""Ciempiés de Hierro: the forge has cellars. This is what they threw down there, still hot."""
import kit; CANVAS = (240, 150, 146, 134); kit.canvas(*CANVAS)
from kit import *
IRON = ramp('12101a', '2a2836', '4a4a5c', '757a8c', 'a8b2be', 'e0e8ea'); RUST = ramp('2a1218', '5f2a20', 'a4502a', 'd98848'); LEG = ramp('1a0f14', '402028', '7a3a34', 'b06648'); FANG = ramp('5a4038', 'a88460', 'ecd6a0', 'fffbe0')
PALETTE = IRON + RUST + LEG + FANG
#  sp: its whole length, from the head to the tail. gait: where the wave of its legs is
BASE = dict(x=0, sp=[(-34, -64), (-30, -44), (-14, -26), (4, -12), (24, -14), (40, -12), (54, -9)], hr=0., jaw=.3, eye=1., gait=0., hot=.7, ant=0., w=1., bury=None, hole=0., bits=())
def figure(q=None, **kw):
    p = {**BASE, **(q or {}), **kw}; f = Fig(); ox, oy = CX + p['x'], GROUND; S = [(ox + a, oy + b) for a, b in p['sp']]; n = 12; w = p['w'] * 1.22; C = [curve(S, .02 + k / n * .98) for k in range(n)]; D = [curve(S, min(1, .02 + k / n * .98 + .03)) for k in range(n)]
    ang = [math.atan2(d[1] - c[1], d[0] - c[0]) for c, d in zip(C, D)]
    def leg(k, far):
        a = ang[k]; c = C[k]; ph = math.sin(tau * p['gait'] * 2 + k * .9 + (1.6 if far else 0)); down = 1.57 if abs(math.cos(a)) > .5 else (math.pi - .2 if True else 0); up = abs(math.cos(a)) < .62; L = 17 - .4 * k
        if up: b = math.pi + .25 + .30 * ph + (.3 if far else 0); e = (c[0] + math.cos(b) * L, c[1] + math.sin(b) * L * .8 + 6); j = (c[0] + math.cos(b) * L * .62, c[1] - 4)
        else: e = (c[0] - 4 + 5 * ph + (4 if far else 0), min(GROUND, c[1] + 12) - 2 * max(0, math.cos(tau * p['gait'] * 2 + k * .9))); j = (c[0] - 5 + 3 * ph, c[1] + 2)
        o = 0 if far else (6.5 - .2 * k) * w; c = (c[0] - (o if up else 1), c[1] + (0 if up else o * .8)); f.limb([c, ((c[0] + j[0]) / 2, (c[1] + j[1]) / 2 - 1), e], (2.4, 1.9, .7), LEG, -.14 if far else .05, n=16)
    for k in range(1, n): leg(k, True)
    for k in range(n - 1, 0, -1):                               # rings: each one a plate over the one behind, and the fire between them
        c, a = C[k], ang[k]; r = (8.6 - .28 * k) * w * (1. if k > 0 else 1.1); u, v = (math.cos(a), math.sin(a)); P = lambda i, j: (c[0] + u[0] * i - u[1] * j, c[1] + u[1] * i + u[0] * j) if False else (c[0] + u * i - v * j, c[1] + v * i + u * j)
        z = P(3.6, 0); d = np.hypot(X - z[0], Y - z[1]); f.part(d < r * .82, RUST, .25); f.glow(np.where(d < r * .80, p['hot'] * (1.1 - d / r * .7), 0), FIRE)
        f.form([P(-4.6, -r), P(1.5, -r * 1.12), P(4.6, -r * .9), P(5.6, 0), P(4.6, r * .82), P(0, r * .9), P(-4.6, r * .8), P(-5.6, 0)], IRON, 6, .02 if k % 2 else -.05, .14, k); z = P(0, -r * .5); f.orb(z[0], z[1], 1.2, 1.2, IRON, .3)
        q0 = P(1, -r * 1.0); f.slab([P(-1.8, -r * .95), P(2.4, -r * .95), P(4.6, -r * 1.62)], RUST, .7, .3)
    for k in range(1, n): leg(k, False)
    e, a = C[-1], ang[-1]
    for sd in (-1, 1): f.limb([e, (e[0] + math.cos(a + sd * .5) * 9, e[1] + math.sin(a + sd * .5) * 9), (e[0] + math.cos(a + sd * .3) * 17, e[1] + math.sin(a + sd * .3) * 17)], (2.4, 1.8, .6), IRON, .05, n=16)
    # head
    hx_, hy_ = S[0]; h = p['hr'] ; c, s = math.cos(h), math.sin(h); Q = lambda a, b: (hx_ + a * c - b * s, hy_ + a * s + b * c); j = p['jaw']; an = p['ant']
    for sd, lo in ((1, -.1), (-1, .08)): f.limb([Q(2 + sd * 3, -9), Q(-2 + sd * 7, -22), Q(-12 + sd * 9 + an * 3, -31), Q(-24 + sd * 9 + an * 7, -30 + an * 2)], (1.9, 1.5, 1.3, .6), LEG, lo, n=34)
    f.flat(ring([Q(-6, 3), Q(-15, 6), Q(-10, 13), Q(0, 12), Q(4, 6)]), (24, 6, 10)); f.glow(np.where(np.hypot(X - Q(-6, 8)[0], Y - Q(-6, 8)[1]) < 4.6, p['hot'] * .9 + .1, 0), FIRE)
    for sd, lo in ((1, -.12), (-1, .08)): f.limb([Q(-3 + sd * 6, 6), Q(-11 + sd * (7 + 6 * j), 10), Q(-17 + sd * (4 + 7 * j), 16), Q(-19 + sd * (0 + 3 * j), 23)], (4.2, 3.8, 2.8, .7), FANG, lo, n=30)
    m = f.form([Q(-13, -1), Q(-9, -10), Q(1, -14), Q(11, -9), Q(14, 1), Q(9, 9), Q(-2, 8), Q(-11, 7)], IRON, 9, .05, .14, 9); f.form([Q(-12, -5), Q(-4, -12), Q(3, -15), Q(1, -7), Q(-6, -3)], RUST, 3, .15); 
    for a, b, r in ((-7, 0, 3.), (-1.4, 1.6, 2.5), (-9.6, 3.6, 1.7), (3.4, 3., 1.8)): f.eye(*Q(a, b), r, r, FIRE, p['eye'], 0, IRON[0], cut=m)
    for a, b in ((6, -6), (10, 0)): f.orb(*Q(a, b), 1.4, 1.4, IRON, .3)
    f.p = p
    if p['hole'] > 0:
        gx = p.get('gx', 0); hh = p['hole']; g = Y > GROUND - 1.5 * hh; f.solid &= ~g | (np.abs(X - CX - gx) > 60); d = ((X - CX - gx) / (27 * hh)) ** 2 + ((Y - GROUND + 1) / 4.4) ** 2; mm = (d < 1) & (Y > GROUND - 2.6); f.part(mm, IRON, .12)
        for k in range(8): a = -26 + k * 7.4; f.orb(CX + gx + a * hh, GROUND, 4.4 + k % 3, 3 + (k % 2), RUST, -.04, tex=.3, seed=k)
    for x, y, z in p['bits']: f.orb(CX + x, min(GROUND, GROUND + y), z, z * .85, RUST, .05)
    return f
def idle(i):
    t, b, l, l2, l3 = sway(i)
    return figure(gait=t, sp=[(-34 - 2 * l, -64 - 1.4 * b), (-30 - 1.2 * l2, -44 - .8 * b), (-14 - .8 * l3, -26), (4, -12), (24, -14 - 1.2 * l), (40, -12 - 1. * l2), (54, -9 - 1. * l3)], hr=.05 * l2, ant=l3, jaw=.30 + .16 * l2, hot=.68 + .16 * math.sin(tau * t * 2), eye=1.)
AT = steps(BASE, None, dict(sp=[(-28, -66), (-28, -46), (-14, -28), (4, -12), (24, -15), (40, -12), (54, -9)], hr=.1, jaw=.7, ant=1), dict(sp=[(-14, -74), (-18, -54), (-10, -32), (5, -13), (25, -14), (41, -12), (55, -9)], hr=.34, jaw=1.1, ant=2, hot=.95), dict(sp=[(-8, -77), (-14, -57), (-9, -34), (5, -13), (25, -14), (41, -12), (55, -9)], hr=.42, eye=1.2), dict(x=-14, sp=[(-66, -28), (-50, -42), (-28, -36), (-8, -18), (14, -12), (34, -12), (52, -9)], hr=-.42, jaw=1.5, ant=-2, hot=1.1), dict(x=-16, sp=[(-68, -20), (-53, -36), (-31, -34), (-9, -18), (14, -12), (34, -12), (52, -9)], hr=-.52, jaw=.1), dict(x=-12, sp=[(-58, -32), (-46, -42), (-26, -33), (-6, -16), (16, -13), (35, -12), (52, -9)], hr=-.28, jaw=.2, ant=-1, hot=.9), dict(x=-6, sp=[(-45, -52), (-38, -44), (-20, -29), (0, -14), (20, -14), (38, -12), (53, -9)], hr=-.08, jaw=.4, ant=1), dict(x=-2, sp=[(-37, -61), (-32, -44), (-15, -27), (3, -12), (23, -14), (40, -12), (54, -9)], hr=.02, jaw=.3, ant=.5, hot=.75), None)
def attack(i):
    if i in (0, 9): return idle(0)
    f = figure(AT[i], gait=i / 12)
    if i == 5: sparks(f, [(CX - 98 + math.cos(a) * 15, GROUND - 12 + math.sin(a) * 12, 1.3 if k % 2 else .9) for k, a in enumerate((1.9, 2.5, 3.1, 3.7, 4.3, 4.9))], FIRE)
    return f
DIG = [None, dict(sp=[(-40, -56), (-34, -46), (-16, -28), (4, -12), (24, -14), (40, -12), (54, -9)], hr=-.3), dict(sp=[(-44, -30), (-34, -46), (-14, -38), (6, -20), (24, -14), (40, -12), (54, -9)], hr=-.8, jaw=1., hole=.6, gx=-44), dict(sp=[(-44, -6), (-38, -34), (-16, -44), (4, -26), (22, -14), (38, -12), (52, -9)], hr=-1.2, jaw=1.2, hole=.9, gx=-44), dict(sp=[(-46, 20), (-44, -12), (-26, -38), (-4, -34), (14, -18), (32, -12), (46, -9)], hr=-1.3, hole=1.1, gx=-44), dict(sp=[(-46, 44), (-46, 10), (-36, -24), (-16, -36), (4, -24), (20, -13), (34, -9)], hr=-1.3, hole=1.2, gx=-44), dict(sp=[(-46, 70), (-46, 36), (-44, 0), (-32, -26), (-14, -30), (4, -18), (18, -10)], hr=-1.3, hole=1.2, gx=-44), dict(sp=[(-46, 96), (-46, 62), (-46, 28), (-43, -4), (-32, -24), (-16, -22), (0, -11)], hr=-1.3, hole=1.2, gx=-44)]
def cast(i):                                                    # it stokes its own joints
    if i in (0, 11): return idle(0)
    k = min(i, 11 - i) / 5; b = math.sin(i * 1.9) * 1.5; f = figure(BASE, gait=i / 10, sp=[(-34 + 6 * k, -64 + 12 * k * (i < 4) - 10 * k * (i >= 4) + b), (-32 + 5 * k, -44), (-15, -26 - 3 * k), (4, -12), (24, -14 - 5 * k), (40, -12 - 3 * k), (54, -9)], hr=.2 * k * (1 if i >= 4 else -1), jaw=.3 + .9 * k * (i >= 4), hot=.7 + .7 * k, w=1 + .12 * k, ant=b, eye=1 + .3 * k)
    if 4 <= i <= 8: sparks(f, [(CX - 30 + (j * 23) % 84, GROUND - 22 - ((j * 17 + i * 9) % 46), 1.2 if j % 2 else .8) for j in range(9)], FIRE); f.smoke([(CX - 6 + j * 16, GROUND - 32 - (i - 4) * 5 - j * 2, 4.4 - .7 * (i - 4), .9) for j in range(4)])
    return f
def dig(i):                                                     # under the floor
    if i == 0: return idle(0)
    f = figure(DIG[min(i, 7)], gait=i / 6, bits=[(-44 + math.cos(j * 1.4 + i) * (14 + 5 * (i % 3)), -8 - ((j * 13 + i * 11) % 26), 2.4 - .3 * (j % 3)) for j in range(6)] if 2 <= i <= 9 else ())
    if i >= 8: f = Fig(); g = figure(dict(DIG[7], sp=[(a, b + (i - 7) * 24) for a, b in DIG[7]['sp']], bits=()), gait=i / 6); f = g
    return f
def rise(i):                                                    # and up again, where she stands
    P = [dict(DIG[7], sp=[(a, b + 60) for a, b in DIG[7]['sp']])] * 2 + [dict(sp=[(-46, -20), (-42, 6), (-40, 30), (-40, 54), (-40, 78), (-40, 96), (-40, 110)], hr=1.2, jaw=1.2, hole=1.2, gx=-44, hot=1.1), dict(sp=[(-54, -70), (-46, -40), (-40, -8), (-38, 20), (-38, 46), (-38, 70), (-38, 90)], hr=.9, jaw=1.5, hole=1.3, gx=-44, hot=1.2, eye=1.3), dict(sp=[(-68, -84), (-52, -64), (-42, -32), (-39, 0), (-38, 26), (-38, 50), (-38, 74)], hr=.3, jaw=1.5, hole=1.3, gx=-44, hot=1.2), dict(sp=[(-78, -46), (-60, -58), (-42, -44), (-32, -18), (-28, 6), (-26, 28), (-24, 48)], hr=-.4, jaw=.1, hole=1.2, gx=-44, hot=1.), dict(sp=[(-66, -46), (-50, -46), (-32, -34), (-14, -16), (4, -12), (18, -8), (26, 2)], hr=-.2, jaw=.4, hole=1., gx=-44), dict(sp=[(-52, -58), (-40, -46), (-20, -30), (0, -14), (18, -14), (34, -12), (46, -8)], hr=0., jaw=.4, hole=.6, gx=-44), dict(sp=[(-40, -62), (-33, -44), (-16, -27), (3, -12), (23, -14), (39, -12), (53, -9)], hr=0., jaw=.3), None]
    if P[i] is None: return idle(0)
    f = figure({**BASE, **P[i]}, gait=i / 8, bits=[(-44 + math.cos(j * 1.1) * (10 + 9 * (i - 2)), -20 - ((j * 13) % 34) - 8 * (i - 2) + 6 * (i - 3) ** 2, 3 - .3 * (j % 3)) for j in range(9)] if 2 <= i <= 6 else ())
    if 2 <= i <= 4: dust(f, CX - 44, GROUND + 1, 10, (16, 26, 32)[i - 2], (1., .9, .5)[i - 2], 3)
    return f
HT = steps(BASE, dict(x=4, sp=[(-24, -70), (-26, -48), (-13, -29), (4, -13), (24, -16), (40, -12), (54, -9)], hr=.5, jaw=1., eye=.3, ant=3, hot=.4), dict(x=8, sp=[(-14, -74), (-22, -53), (-12, -32), (4, -14), (24, -18), (40, -13), (54, -9)], hr=.8, jaw=1.3, eye=.15, ant=4, hot=.3), dict(x=7, sp=[(-23, -69), (-27, -48), (-13, -29), (4, -13), (24, -15), (40, -12), (54, -9)], hr=.4, jaw=.8, eye=.5, ant=1, hot=.5), dict(x=4, sp=[(-36, -62), (-32, -43), (-15, -26), (4, -12), (24, -13), (40, -12), (54, -9)], hr=-.05, jaw=.5, eye=.9, ant=-2), dict(x=2, sp=[(-38, -61), (-32, -43), (-15, -26), (4, -12), (24, -14), (40, -12), (54, -9)], hr=-.06, jaw=.3, eye=1., ant=-.5, hot=.7), dict(x=1, sp=BASE['sp'], hr=0., ant=0.), None)
def hurt(i): return idle(0) if i == 6 else figure(HT[i], gait=i / 12, bits=[(-26 + k * 13 + i * (k - 2) * 2, -58 + (k * 11) % 24 + i * i * 5 - i * 5, 2.2) for k in range(5)] if i < 4 else ())
DT = steps(BASE, dict(HT[0]), dict(HT[1]), dict(x=7, sp=[(-22, -86), (-22, -62), (-13, -36), (3, -14), (24, -18), (40, -14), (54, -10)], hr=.3, jaw=1.5, eye=1.4, hot=1.4, ant=3), dict(sp=[(-40, -72), (-32, -60), (-16, -38), (2, -15), (22, -16), (40, -12), (54, -9)], hr=-.2, jaw=1., eye=1., hot=1.), dict(sp=[(-58, -44), (-44, -50), (-22, -36), (0, -15), (22, -13), (40, -11), (54, -8)], hr=-.6, jaw=.7, eye=.7, hot=.7, ant=-2), dict(sp=[(-68, -14), (-52, -28), (-29, -26), (-4, -12), (20, -10), (40, -9), (55, -7)], hr=-.7, jaw=.6, eye=.45, hot=.5), dict(sp=[(-72, -8), (-55, -13), (-31, -13), (-5, -9), (20, -8), (40, -8), (55, -7)], hr=-.35, jaw=.5, eye=.3, hot=.35, ant=0), dict(sp=[(-73, -8), (-55, -9), (-31, -9), (-5, -8), (20, -8), (40, -7), (55, -6)], hr=-.2, jaw=.4, eye=.15, hot=.22, ant=1), dict(hot=.12, eye=.08), dict(hot=.05, eye=.03))
def death(i):
    f = figure(DT[min(i, 9)], gait=.3 if i > 4 else i / 5); f.gone = {11: .10, 12: .27, 13: .47, 14: .68, 15: .90, 16: 9}.get(i, 0)
    if i in (5, 6, 7): dust(f, CX - 48, GROUND + 1, 9, (16, 24, 30)[i - 5], (1., .8, .4)[i - 5], 4)
    if 6 <= i <= 12: f.smoke([(CX - 50 + j * 24, GROUND - 16 - (i - 6) * 5 - j * 2, max(0, 3.8 - .5 * (i - 6)), .9) for j in range(4)])
    return f
def under(i):                                                   # only the earth that moves
    f = Fig(); k = math.sin(tau * i / 12); x = CX - 44
    for j in range(9): a = -28 + j * 7; f.orb(x + a, GROUND + .4 - 3.4 * max(0, 1 - abs(a - 10 * k) / 16), 4.8 + j % 3, 3.4 + (j % 2) + 2.2 * max(0, 1 - abs(a - 10 * k) / 14), RUST, -.02, tex=.3, seed=j)
    f.glow(np.where((np.abs(Y - GROUND + 2) < 1.2) & (np.abs(X - x - 10 * k) < 5) & CHECK, .5, 0), FIRE)
    for j in range(3): f.orb(x + 10 * k + (j - 1) * 9, GROUND - 7 - 5 * abs(math.sin(tau * i / 6 + j)), 1.6, 1.4, RUST, .1)
    return f
CLIPS = dict(idle=(idle, 24), attack=(attack, 10), cast=(cast, 12), dig=(dig, 12), under=(under, 12), rise=(rise, 10), hurt=(hurt, 7), death=(death, 17)); STRIKES = dict(attack=[5], rise=[4])
