"""Pez Linterna: what shines in the dark is not a way out."""
import kit; CANVAS = kit.SMALL; kit.canvas(*CANVAS)
from kit import *
SKIN = ramp('0f0c1e', '21203f', '383a66', '57638f', '8b9cb8'); BELLY = ramp('2a2036', '5b4458', '94727a', 'cba99a'); FIN = ramp('2a0f2c', '5f1f4a', 'a3386a', 'e77a8c'); BONE = ramp('4a4a5c', '94a0a4', 'd9e6d6', 'ffffff'); LURE = ramp('4a2a10', 'b06a14', 'ffc23a', 'fff0a0', 'ffffff'); GUM = ramp('2a0a1c', '6a1a34', 'b0394e'); DROP = ramp('1b3f66', '3f86b4', '9fdcec')
PALETTE = SKIN + BELLY + FIN + BONE + GUM + DROP
BASE = dict(x=0, y=0, r=0., jaw=.55, lure=[(-4, -26), (-14, -46), (-34, -52), (-44, -38)], lamp=.8, eye=1., tail=0., fin=0., drops=(), sq=1., look=(-1, 0))
def figure(q=None, **kw):
    p = {**BASE, **(q or {}), **kw}; f = Fig(); ox, oy = CX + 6 + p['x'], GROUND - 40 - p['y']; r = p['r']; c, s = math.cos(r), math.sin(r); sq = p['sq']; R = lambda a, b: (ox + a * c * sq - b * s, oy + a * s * sq + b * c); j = p['jaw']; t = p['tail']
    # tail and fins behind
    f.form([R(24, -5), R(36, -8 + t * 2), R(52, -20 + t * 7) + (1,), R(46, -4 + t * 6), R(53, 13 + t * 7) + (1,), R(36, 6 + t * 3), R(24, 6)], FIN, 4, .0, add=.12 * np.sin((Y - oy) * .9)); f.limb([R(14, 0), R(28, 0 + t), R(38, -1 + t * 3)], (13, 7, 4.4), SKIN, -.02, n=24)
    for k in range(5): a = -1.95 + k * .28 + p['fin'] * .1; q0 = R(2 + k * 5, -21 + abs(k - 1) * 1.6); e = (q0[0] + math.cos(a + r) * (15 - k), q0[1] + math.sin(a + r) * (15 - k)); f.form([(q0[0] - 2.4, q0[1] + 2), (e[0], e[1], 1), (q0[0] + 3.4, q0[1] + 2)], FIN, 2, .1)
    # lower jaw, the hole and the body over it
    jy = j * 17; f.form([R(10, 8), R(-6, 14 + jy * .4), R(-27, 11 + jy * .9), R(-34, 3 + jy * .8), R(-34, 10 + jy), R(-24, 21 + jy), R(-4, 25 + jy * .6), R(14, 18)], SKIN, 7, .0, .1, 2); f.form([R(-26, 17 + jy), R(-4, 21 + jy * .6), R(12, 17), R(4, 25 + jy * .4), R(-14, 25.6 + jy * .8)], BELLY, 4, .02)
    mouth = ring([R(8, 2), R(-10, -6), R(-31, -7), R(-34, 5 + jy * .9), R(-26, 13 + jy), R(-6, 15 + jy * .5), R(9, 9)]); f.flat(mouth, (12, 5, 16)); f.ink(mouth & ring([R(8, 4), R(-8, 6 + jy * .3), R(-26, 10 + jy * .9), R(-24, 15 + jy), R(-4, 16 + jy * .5)]), GUM, .3 + .4 * noise(X * .2, Y * .3, 5)); f.form([R(4, 7), R(-8, 7 + jy * .4), R(-21, 6 + jy * .8), R(-18, 10 + jy * .9), R(-4, 12 + jy * .5)], GUM, 3, .2, cut=mouth)
    f.teeth(R(-33, 5 + jy * .85), R(-4, 13 + jy * .5), 7, -9.5, BONE, .9, .62, 2)
    b = f.form([R(-31, -7), R(-29, -17), R(-15, -25), R(4, -25), R(20, -17), R(27, -4), R(24, 10), R(12, 19), R(4, 14), R(5, 4), R(-8, -5), R(-22, -5.5)], SKIN, 10, .05, .16, 1)
    for a, bb, z in ((8, -14, 2.4), (14, -6, 1.8), (2, -19, 1.6), (17, 4, 1.7), (10, 5, 1.5)): f.orb(*R(a, bb), z, z * .85, SKIN, .22)
    f.teeth(R(-4, -4.6), R(-31, -7), 8, -11, BONE, .95, .6, 2)
    f.stroke([R(9, -4), R(13, 3), R(10, 11)], SKIN[0], .9, b); f.stroke([R(14, -3), R(17, 3), R(15, 9)], SKIN[0], .7, b)
    # eye: small, useless
    e = R(-15, -14.5); f.orb(e[0], e[1], 5.4, 5., SKIN, .16); f.orb(e[0], e[1], 4., 3.9, BONE, .02 if p['eye'] > .3 else -.6); 
    if p['eye'] > .3: f.flat(np.hypot(X - e[0] - p['look'][0], Y - e[1] - p['look'][1]) < 1.7 * p['eye'], SKIN[0])
    f.form([R(-21, -17), R(-14, -21.5), R(-8.5, -17), R(-14, -18 + (1 - p['eye']) * 4)], SKIN, 2, .1)
    # side fin
    a = .5 + p['fin'] * .35; q0 = R(14, 6); f.form([q0, (q0[0] + math.cos(a + r - .5) * 12, q0[1] + math.sin(a + r - .5) * 12), (q0[0] + math.cos(a + r) * 21, q0[1] + math.sin(a + r) * 21, 1), (q0[0] + math.cos(a + r + .55) * 15, q0[1] + math.sin(a + r + .55) * 15), (q0[0] - 2, q0[1] + 6)], FIN, 3, .1, add=.12 * np.sin((X - q0[0]) * .8 + (Y - q0[1]) * .8))
    # the lure
    L = [R(*q) for q in p['lure']]; f.limb(L, (2.6, 1.8, 1.4, 1.2), SKIN, .1, n=50); z = L[-1]; k = p['lamp']; f.orb(z[0], z[1] + 1, 5.4, 5.6, BELLY, .15); f.glow(np.where(np.hypot(X - z[0], Y - z[1] - 1) < 4.7, k * (1.15 - np.hypot(X - z[0] + .8, Y - z[1]) * .13), 0), LURE)
    for q in range(3): f.limb([(z[0] - 2 + q * 2, z[1] + 5), (z[0] - 3 + q * 3 + p['fin'], z[1] + 9), (z[0] - 2 + q * 2.4 + p['fin'] * 2, z[1] + 12 + q % 2 * 2)], (.9, .8, .4), BELLY, .1, n=10)
    if k > 1: d = np.hypot(X - z[0], Y - z[1] - 1); f.glow(np.where(~f.solid & (d < 7 + 10 * (k - 1)), (k - .7) * (1 - d / (8 + 11 * (k - 1))), 0), LURE)
    for x, y, z_ in p['drops']: f.orb(ox + x, oy + y, z_, z_ * 1.15, DROP, .1); f.flat((np.abs(X - ox - x + z_ * .4) < .6) & (np.abs(Y - oy - y + z_ * .4) < .6), (255, 255, 255))
    f.p = p; f.z = z; return f
def bub(t, n=5): return [(-38 + 23 * k + 3 * math.sin(tau * (t * 2 + k * .4)), 26 - ((t + k * .23) % 1) * 78, (1.1 + .5 * (k % 3)) * min(1, 6 * (1 - (t + k * .23) % 1))) for k in range(n)]
def idle(i):
    t, b, l, l2, l3 = sway(i)
    return figure(y=2.2 * b, r=.03 * l, jaw=.50 + .10 * l2, tail=math.sin(tau * t * 2) * .8, fin=math.sin(tau * (t * 2 - .15)), lure=[(-4, -26), (-14, -46 + .6 * l), (-34 + 1.2 * l2, -52 + 1.2 * l2), (-44 + 3. * l3, -38 + 1.6 * l2)], lamp=.86 + .12 * math.sin(tau * t * 2), drops=bub(t), eye={18: .5, 19: .1, 20: .6}.get(i, 1.), look=(-1.4 + .5 * l3, .3 * l2))
AT = steps(BASE, None, dict(x=4, r=.10, jaw=.2, lure=[(-4, -26), (-8, -46), (-22, -56), (-34, -48)], tail=1.5, sq=.96, eye=.8), dict(x=11, y=2, r=.22, jaw=.05, lure=[(-4, -26), (2, -47), (-6, -60), (-20, -58)], tail=-1.6, sq=.90, lamp=1.2), dict(x=12, y=4, r=.26, jaw=.4, lure=[(-4, -26), (6, -46), (4, -62), (-8, -66)], tail=1.8, lamp=1.3, eye=1.2), dict(x=-26, y=-2, r=-.10, jaw=1.5, sq=1.14, lure=[(-4, -26), (10, -42), (26, -48), (38, -42)], tail=-2.2, lamp=.7, fin=-1.5, look=(-2, .6)), dict(x=-31, y=-3, r=-.06, jaw=.0, sq=1.08, lure=[(-4, -26), (2, -44), (12, -56), (26, -58)], tail=1.), dict(x=-26, y=-1, r=-.02, jaw=.12, sq=1.02, lure=[(-4, -26), (-10, -46), (-24, -56), (-34, -50)], tail=-1.2, fin=.6), dict(x=-15, y=1, r=.03, jaw=.35, sq=1., lure=[(-4, -26), (-16, -46), (-36, -50), (-44, -34)], tail=1.2, lamp=.8, look=(-1, 0)), dict(x=-6, y=1, r=.02, jaw=.5, lure=[(-4, -26), (-15, -46), (-36, -52), (-47, -37)], tail=-.6, eye=1.), None)
def attack(i):
    if i in (0, 9): return idle(0)
    f = figure(AT[i], drops=[(20 + k * 7 + (i - 4) * 4, -8 + k * 6 - i * 2, 1.8 - .2 * k) for k in range(4)] if i in (4, 5, 6) else bub(i / 24))
    if i == 5: sparks(f, [(CX - 62 + math.cos(a) * 14, GROUND - 40 + math.sin(a) * 17, 1.2) for a in (1.6, 2.3, 3.1, 3.9, 4.6)], STEELARC)
    return f
CT = steps(BASE, None, dict(lamp=.5, jaw=.3, lure=[(-4, -26), (-14, -44), (-32, -48), (-41, -33)], eye=.8), dict(lamp=.15, jaw=.15, r=.04, lure=[(-4, -26), (-12, -44), (-28, -48), (-37, -34)], eye=.6), dict(lamp=.05, y=-1), dict(lamp=1.5, r=-.05, jaw=.8, lure=[(-4, -26), (-16, -48), (-38, -56), (-52, -44)], eye=1.3, y=2), dict(lamp=2.5, jaw=1.1, lure=[(-4, -26), (-17, -49), (-40, -58), (-55, -47)], r=-.08), dict(lamp=2.9, jaw=1.2), dict(lamp=2.4, jaw=1.1), dict(lamp=1.9, jaw=.9, r=-.05), dict(lamp=1.4, jaw=.7, lure=[(-4, -26), (-15, -47), (-36, -54), (-48, -42)], y=1, eye=1.), dict(lamp=1.05, jaw=.6, r=0, lure=BASE['lure'], y=0), None)
def cast(i):
    if i in (0, 11): return idle(0)
    f = figure(CT[i], drops=bub(i / 24), tail=math.sin(i), fin=math.sin(i * .9)); z = f.z
    if 5 <= i <= 8:
        q = i - 4; an = np.arctan2(Y - z[1], X - z[0]); d = np.hypot(X - z[0], Y - z[1]); f.glow(np.where(~f.solid & (np.abs((an * 8 / tau + .1 * i) % 1 - .5) < .10) & (d > 9 + q * 3) & (d < 15 + q * 7), .95 - q * .17, 0), LURE)
    return f
HT = steps(BASE, dict(x=6, y=2, r=.22, jaw=.9, eye=.2, lure=[(-4, -26), (-18, -42), (-36, -40), (-42, -26)], lamp=.3, tail=2., fin=-1.5), dict(x=13, y=4, r=.42, jaw=1.2, eye=.1, sq=.94, lure=[(-4, -26), (-20, -38), (-36, -32), (-40, -18)], tail=-2., fin=1.5), dict(x=11, y=2, r=.24, jaw=.8, eye=.4, sq=1., lamp=.5, tail=1.4), dict(x=6, y=0, r=-.02, jaw=.5, eye=.8, lure=[(-4, -26), (-10, -46), (-26, -56), (-38, -48)], lamp=.7, tail=-1.), dict(x=3, y=-1, r=-.05, eye=1., lure=[(-4, -26), (-13, -47), (-33, -54), (-45, -42)], tail=.6, fin=.4), dict(x=1, y=0, r=0., lamp=.85, tail=-.3), None)
def hurt(i): return idle(0) if i == 6 else figure(HT[i], drops=[(-20 + k * 9, -30 - i * 5 - (k * 7) % 12, 1.9 - .2 * i) for k in range(4)])
DT = steps(BASE, dict(HT[0]), dict(HT[1]), dict(x=11, y=5, r=.2, jaw=1.4, eye=1.4, lamp=1.6, lure=[(-4, -26), (-10, -48), (-26, -60), (-42, -58)], tail=1.8), dict(x=10, y=0, r=.5, jaw=1., eye=.8, lamp=.9, lure=[(-4, -26), (-18, -42), (-34, -38), (-40, -22)], tail=-1.4), dict(x=9, y=-7, r=1.1, jaw=.8, eye=.5, lamp=.6), dict(x=9, y=-12, r=1.75, jaw=.7, eye=.3, lamp=.4, tail=1., lure=[(-4, -26), (-14, -38), (-28, -38), (-36, -28)]), dict(x=8, y=-15, r=2.35, jaw=.6, eye=.2, lamp=.3, tail=-.6), dict(x=8, y=-17, r=2.75, jaw=.5, lamp=.2, tail=.4, lure=[(-4, -26), (-13, -28), (-26, -26), (-37, -20)]), dict(y=-17.6, r=2.85, jaw=.45, lamp=.12, eye=.1, tail=.2), dict(lamp=.05))
def death(i): f = figure(DT[min(i, 9)], drops=[(-8 + k * 8, -26 - ((i * 6 + k * 13) % 46), 1.7) for k in range(3)] if i < 11 else ()); f.gone = {11: .10, 12: .27, 13: .47, 14: .68, 15: .90, 16: 9}.get(i, 0); return f
CLIPS = dict(idle=(idle, 24), attack=(attack, 10), cast=(cast, 12), hurt=(hurt, 7), death=(death, 17)); STRIKES = dict(attack=[5])
