"""Dado del Diablo: he lost his soul to it on the last throw. He would like yours to try again."""
import kit; CANVAS = kit.SMALL; kit.canvas(*CANVAS)
from kit import *
IVORY = ramp('4a2a34', '8f5a4c', 'cf9f74', 'f2d9a8', 'fff6dc'); RED = ramp('2f0a18', '6f1424', 'b82a30', 'ec6a42', 'ffb070'); GOLD = ramp('3a2014', '8a5a28', 'd39a3a', 'f8d66e', 'fff3b8'); PIT = ramp('1a0812', '3a0f1c', '6a1c26')
PALETTE = IVORY + RED + GOLD + PIT
#  a die seen from a corner: turn about its three axes. n: the face it shows to the hero
BASE = dict(x=0, y=0, ax=.42, ay=.62, az=0., s=1., eye=1., mouth=.35, armF=[(-20, 2), (-30, 6), (-36, 0), (-41, -6)], armB=[(20, 0), (30, 4), (36, -2), (39, -10)], l1=(-10, 0), l2=(10, 0), horn=0., tail=0., t=0., hot=.5, limbs=1., mini=())
NORM = {(-1, 0, 0): 2, (1, 0, 0): 5, (0, -1, 0): 6, (0, 1, 0): 1, (0, 0, 1): 0, (0, 0, -1): 4}      # 0: its face
PIPS = {1: ((0, 0),), 2: ((-.5, -.5), (.5, .5)), 4: ((-.5, -.5), (.5, .5), (-.5, .5), (.5, -.5)), 5: ((-.5, -.5), (.5, .5), (-.5, .5), (.5, -.5), (0, 0)), 6: ((-.5, -.55), (-.5, 0), (-.5, .55), (.5, -.55), (.5, 0), (.5, .55))}
def rot(v, ax, ay, az):
    x, y, z = v; x, z = x * math.cos(ay) + z * math.sin(ay), -x * math.sin(ay) + z * math.cos(ay); y, z = y * math.cos(ax) - z * math.sin(ax), y * math.sin(ax) + z * math.cos(ax); return x * math.cos(az) - y * math.sin(az), x * math.sin(az) + y * math.cos(az), z
def die(f, cx, cy, h, ax, ay, az, eye, mouth, hot, face=True, t=0.):
    A = lambda v: (lambda q: (cx + q[0] * h, cy + q[1] * h))(rot(v, ax, ay, az)); vis = []
    for nv, k in NORM.items():
        q = rot(nv, ax, ay, az)
        if q[2] > .03: vis.append((q[2], nv, k, q))
    hull = np.zeros((H, W), bool); faces = []
    for z, nv, k, q in sorted(vis, key=lambda v: v[0]):
        u = (0, 0, -nv[0]) if nv[0] else (1, 0, 0) if nv[1] else (nv[2], 0, 0); v = (0, 1, 0) if not nv[1] else (0, 0, nv[1]); P = lambda a, b, d=1., n=nv, u=u, v=v: A(tuple(n[i] * d + u[i] * a + v[i] * b for i in range(3))); m = poly([P(-1, -1), P(1, -1), P(1, 1), P(-1, 1)]); hull |= m; faces.append((k, q, P, m))
    f.part(hull, IVORY, .5); f.solid |= hull
    for k, q, P, m in faces:
        lum = .30 + .60 * max(0, q[0] * LX + q[1] * LY + q[2] * LZ); f.ink(m, IVORY, lum + .10 * (noise(X * .25, Y * .25, k) - .5), .5); o, a, b = P(0, 0), P(1, 0), P(0, 1); ux, uy, vx, vy = a[0] - o[0], a[1] - o[1], b[0] - o[0], b[1] - o[1]; det = ux * vy - uy * vx or 1e-6; U, V = ((X - o[0]) * vy - (Y - o[1]) * vx) / det, ((Y - o[1]) * ux - (X - o[0]) * uy) / det
        edge = m & (np.maximum(np.abs(U), np.abs(V)) > .87); f.ink(edge, IVORY, lum + .16, .4)
        if k:
            for a, b in PIPS[k]: d = ((U - a) ** 2 + (V - b) ** 2) ** .5; f.flat(m & (d < .19), PIT[0]); f.glow(np.where(m & (d < .16), (.45 + hot * .6) * (1.2 - d * 4), 0), FIRE)
        elif face:
            for ex, s in ((-.42, 1), (.42, -1)): e = ((U - ex) / .30) ** 2 + ((V + .28) / (.30 * max(.15, eye))) ** 2 < 1; e &= V + .28 > -.24 * eye + .5 * (U - ex) * s; f.flat(e & m, PIT[0]); f.glow(np.where(e & m, (.35 + .7 * eye) * (1.15 - np.hypot(U - ex + .05, V + .24) * 2.6), 0), FIRE)
            g = mouth; w = np.sqrt(np.clip(1 - (U / .74) ** 2, 0, 1)); top = .30 - .10 * (1 - w) - .12 * g; bot = top + .10 + .50 * g * w; mm = m & (np.abs(U) < .74) & (V > top) & (V < bot); f.flat(mm, PIT[0]); z = np.abs((U * 4.2) % 1 - .5) * 2; f.ink(mm & ((V < top + (.10 + .22 * g) * (1 - z)) | (V > bot - (.06 + .20 * g) * z)), IVORY, np.full((H, W), .97), 0); f.glow(np.where(mm & ~f.solid, 0, 0), FIRE)
        else:
            d = (U ** 2 + V ** 2) ** .5; f.flat(m & (d < .2), PIT[0])
    return A
def figure(q=None, **kw):
    p = {**BASE, **(q or {}), **kw}; f = Fig(); h = 17.5 * p['s']; ox, oy = CX + p['x'], GROUND - 40 - p['y']; lim = p['limbs']
    def arm(P, lo):
        P = [(ox + a, oy + b) for a, b in P]; f.limb(P, (3.6, 3.2, 3., 3.), RED, lo, n=30); e = P[-1]; a = math.atan2(P[-1][1] - P[-2][1], P[-1][0] - P[-2][0]); f.orb(e[0], e[1], 4.4, 4.2, RED, lo + .06)
        for k in range(3): b = a + (k - 1) * .6; f.limb([e, (e[0] + math.cos(b) * 5, e[1] + math.sin(b) * 5), (e[0] + math.cos(b + .3) * 9, e[1] + math.sin(b + .3) * 9)], (2., 1.7, .5), RED, lo + .1, n=12)
    if lim:
        T = [(ox + 8, oy + 14), (ox + 24, oy + 20), (ox + 35, oy + 8 + 4 * p['tail']), (ox + 44, oy + 14 + 7 * p['tail'])]; f.limb(T, (3., 2.4, 2., 1.4), RED, -.12, n=30); e = T[-1]; f.form([(e[0] - 1, e[1] - 5), (e[0] + 9, e[1] + 1, 1), (e[0] - 1, e[1] + 6)], RED, 2, .05)
        arm(p['armB'], -.14)
        for d, lo in ((p['l2'], -.14), (p['l1'], .02)):
            b = (ox + d[0] * .7, oy + 16); e = (ox + d[0] * 1.3, min(GROUND, GROUND - p['y'] * (p['y'] > 0) + d[1])); f.limb([b, ((b[0] + e[0]) / 2 + (5 if d[0] > 0 else -5), (b[1] + e[1]) / 2 - 2), (e[0], e[1] - 3)], (4.6, 3.4, 2.8), RED, lo, n=20); f.form([(e[0] - 9, e[1] + 1, 1), (e[0] - 3, e[1] - 5), (e[0] + 4, e[1] - 4), (e[0] + 5, e[1] + 1)], PIT, 3, .25)
        for sd in (1, -1): z = (ox + sd * 11, oy - 19); f.limb([z, (z[0] + sd * 7, z[1] - 6), (z[0] + sd * 8 + 2, z[1] - 14 - p['horn'] * 2), (z[0] + sd * 3 + 2, z[1] - 20 - p['horn'] * 3)], (4.4, 3.8, 2.6, .6), RED, .05 - .08 * (sd > 0), lambda q, d: .16 * (np.sin(q * 34) > .3), n=30)
    die(f, ox, oy, h, p['ax'], p['ay'], p['az'], p['eye'], p['mouth'], p['hot'], True, p['t'])
    if lim: arm(p['armF'], .06)
    for x, y, a, z in p['mini']: die(f, CX + x, min(GROUND - z, GROUND + y), z, a, a * 1.3, a * .7, 1, 0, .8, False)
    f.p = p; return f
def idle(i):
    t, b, l, l2, l3 = sway(i); m = [(-41 - .8 * l2 + 3 * math.sin(tau * t * 2), -49 - 9 * abs(math.sin(tau * t * 2)), tau * t, 3.6)]
    return figure(t=t, y=1.4 * b, ax=.40 + .05 * l, ay=.58 + .08 * l2, az=.04 * b, armF=[(-20, 2), (-30, 6 + l), (-36, 0 + l), (-41 - .8 * l2, -5 - 1.4 * l2)], armB=[(20, 0), (30, 4 - l), (36, -2 - l), (39 + .8 * l2, -10 - 1.6 * l2)], tail=l3, hot=.5 + .2 * l2, eye={14: .4, 15: .1, 16: .5}.get(i, 1.), mouth=.32 + .08 * b, mini=m)
AT = steps(BASE, None, dict(x=4, ay=.9, az=.12, armF=[(-19, 0), (-24, -10), (-20, -20), (-12, -26)], mini=((-10, -72, 1, 3.6),)), dict(x=9, y=2, ay=1.2, ax=.5, az=.25, armF=[(-17, -2), (-16, -16), (-4, -26), (8, -30)], armB=[(20, 0), (30, 8), (38, 12), (44, 10)], eye=1.2, mouth=.6, mini=((10, -78, 2, 3.8),), l1=(-10, -3)), dict(x=10, y=4, ay=1.3, armF=[(-16, -2), (-12, -18), (2, -29), (16, -31)], mini=((19, -80, 2.6, 4),)), dict(x=-12, y=0, ay=.25, ax=.6, az=-.30, armF=[(-22, 2), (-36, 4), (-48, 0), (-58, 2)], armB=[(20, -2), (29, -10), (34, -20), (32, -30)], eye=1.35, mouth=1., l1=(-15, 0), l2=(14, 0), mini=((-80, -30, 3.4, 5),), hot=1.1), dict(x=-14, ay=.2, az=-.34, armF=[(-22, 4), (-34, 10), (-43, 14), (-50, 20)], mini=((-86, -8, 4.6, 5),)), dict(x=-10, ay=.4, az=-.18, armF=[(-21, 3), (-32, 8), (-40, 8), (-47, 8)], mini=((-92, -14, 5.6, 5),), hot=.9), dict(x=-5, ay=.55, az=-.05, armF=[(-20, 2), (-31, 6), (-37, 2), (-42, -1)], armB=BASE['armB'], mouth=.5, eye=1., mini=((-97, -5, 6.28, 5),), l1=(-10, 0), l2=(10, 0)), dict(x=-2, ay=.62, az=0., armF=BASE['armF'], mouth=.35, hot=.6, mini=()), None)
def attack(i):
    if i in (0, 9): return idle(0)
    f = figure(AT[i], t=i / 12, tail=math.sin(i))
    if i in (4, 5): f.glow(jet(CX - 56, GROUND - 36, math.pi - .1, (26, 34)[i - 4], (6, 9)[i - 4], i / 9, 0, (.9, .5)[i - 4]) * ~f.solid, FIRE)
    if i == 5: f.glow(blast(CX - 86, GROUND - 6, 13, 1.1, 5) * ~f.solid, FIRE)
    return f
def cast(i):                                                    # it throws itself
    if i in (0, 11): return idle(0)
    k = i - 1; y = (-2, -4, 14, 26, 32, 28, 14, -2, 0, 0)[k]; a = (0, -.2, 1.2, 3.2, 5.4, 7.6, 9.4, 10.2, 10., 10.)[k]; end = k >= 7
    f = figure(BASE, y=y, limbs=0 if 2 <= k <= 6 else 1, ax=.42 + (0 if end else a * .7), ay=.62 + (0 if end else a), az=(0 if end else a * .4), eye=(.6, .3, 1.3, 1.3, 1.3, 1.3, 1.3, 1.5, 1.3, 1.1)[k], mouth=(.1, .05, .8, .9, .9, .9, .9, 1.1, .8, .5)[k], hot=(.6, .8, 1.1, 1.2, 1.2, 1.2, 1.2, 1.3, 1., .7)[k], s=(.97, .94, 1.04, 1., 1., 1., 1., .95, 1.02, 1.)[k], t=i / 12, armF=[(-20, 2), (-30, 2), (-37, -8), (-40, -18)] if end else BASE['armF'], armB=[(20, 0), (30, 0), (37, -10), (39, -21)] if end else BASE['armB'], horn=1 if end else 0)
    if 2 <= k <= 6: f.glow(tongue(CX + 8 - k * 2, GROUND - 28 - y, 26, 9, 8, i * .3) * ~f.solid * .9, FIRE); sparks(f, [(CX + math.cos(j * 1.1 + i) * 30, GROUND - 40 - y + math.sin(j * 1.1 + i) * 27, 1.2) for j in range(6)], FIRE)
    if k == 7: dust(f, CX, GROUND + 1, 9, 34, .9, 3, None, .2)
    return f
HT = steps(BASE, dict(x=5, y=2, az=.30, ay=.9, eye=.25, mouth=.8, armF=[(-18, -2), (-28, -8), (-37, -10), (-45, -8)], armB=[(20, -2), (29, -10), (31, -20), (28, -29)], l1=(-10, -4), tail=1.5), dict(x=11, y=3, az=.60, ay=1.1, eye=.12, mouth=1., armF=[(-16, -4), (-27, -13), (-38, -17), (-48, -17)], armB=[(19, -4), (26, -14), (26, -25), (20, -33)], l1=(-11, -9), tail=-1.5), dict(x=9, y=0, az=.30, ay=.8, eye=.5, mouth=.6, armF=[(-18, -1), (-29, -4), (-37, -4), (-45, -1)], l1=(-10, -3)), dict(x=5, az=-.08, ay=.5, eye=.8, mouth=.4, armF=BASE['armF'], armB=BASE['armB'], l1=(-10, 0), tail=.6), dict(x=2, az=-.05, eye=1., mouth=.35, tail=0.), dict(x=1, az=.02, ay=.62), None)
def hurt(i): return idle(0) if i == 6 else figure(HT[i], t=i / 12)
def death(i):
    if i < 3: return figure(HT[(0, 1, 1)[i]], t=i / 12, hot=(.5, .5, 1.2)[i], mouth=(.8, 1., 1.3)[i], eye=(.25, .12, 1.4)[i])
    k = i - 3; q = (0, .7, 1.6, 2.7, 3.7, 4.4, 4.71, 4.71)[min(k, 7)]; y = (4, 12, 14, 8, -14, -8, -20, -22)[min(k, 7)]; f = figure(BASE, x=11 - k * 1.5 if k < 7 else 0, y=y, limbs=0, ax=.42 + (q if k < 6 else .35), ay=.62 + q * .8 * (k < 6) + (.2 if k >= 6 else 0), az=q * .3 * (k < 6), eye=max(.05, 1 - k * .16), mouth=.4, hot=max(0, .8 - k * .11), t=i / 12)
    if k == 0: f.glow(blast(CX + 10, GROUND - 42, 34, .8, 3) * ~f.solid, FIRE)
    if k in (4, 6): dust(f, CX + 2, GROUND + 1, 8, 28, .8, k, None, .25)
    if 1 <= k <= 8: f.smoke([(CX + 6 + j * 6, GROUND - 62 - k * 4 - j * 5, max(0, 4.6 - .5 * k), .9) for j in range(-1, 2)])
    f.gone = {11: .10, 12: .27, 13: .47, 14: .68, 15: .90, 16: 9}.get(i, 0); return f
CLIPS = dict(idle=(idle, 24), attack=(attack, 10), cast=(cast, 12), hurt=(hurt, 7), death=(death, 17)); STRIKES = dict(attack=[5], cast=[8])
