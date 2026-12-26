"""La Locomotora Infernal: it has been late since the world was new. When it whistles, get off the track."""
import kit; CANVAS = (312, 164, 196, 146); kit.canvas(*CANVAS)
from kit import *
IRON = ramp('0f0d18', '232233', '3d3d54', '5f647e', '909ab0', 'd4dce6'); BRASS = ramp('2e1a14', '6e4420', 'b98132', 'efc95e', 'fff3b8'); RED = ramp('2f0a18', '6f1424', 'b82a30', 'ec6a42'); BONE = ramp('4a3a46', '8a7468', 'c9b79a', 'efe6c8', 'fffdf0'); COAL = ramp('08060e', '1a1624', '322c40')
PALETTE = IRON + BRASS + RED + BONE + COAL
#  wh: how far its wheels have turned. rise: the nose lifts. hands: two arms of rod and piston that pull it along
BASE = dict(x=0, y=0, r=0., wh=0., jaw=.25, eye=1., fire=.8, hf=(-54, -14), hb=(26, -12), puff=0., t=0., smoke=1., lamp=1., sq=1., speed=0., bits=())
def wheel(f, x, y, r, a, lo):
    d = np.hypot(X - x, Y - y); an = np.arctan2(Y - y, X - x) - a; f.part(d < r, IRON, .42 + lo - (Y - y) / r * .16); f.ink(d < r * .80, COAL, np.full((H, W), .4), 0); sp = (np.abs((an * 8 / tau) % 1 - .5) < .10 + .5 / np.maximum(d, 2)) & (d < r * .84); f.ink(sp, RED, .66 + lo - (Y - y) / r * .2, .3); f.ink((d < r) & (d > r * .80), IRON, .60 + lo - (X - x + Y - y) / r * .20, .4); f.ink(d < r * .26, BRASS, .72 + lo, .3)
def figure(q=None, **kw):
    p = {**BASE, **(q or {}), **kw}; f = Fig(); ox, oy = CX + 6 + p['x'], GROUND - p['y']; r = p['r']; c, s = math.cos(r), math.sin(r); R = lambda a, b: (ox + 20 + (a - 20) * c - (b + 14) * s, oy - 14 + (a - 20) * s + (b + 14) * c); t = p['t']; g = p['fire']; W0 = p['wh']
    # smoke from the chimney
    ch = R(-22, -86)
    if p['smoke'] > 0:
        for k in range(5): u = (k / 5 + t * 2) % 1; f.smoke([(ch[0] + 6 + u * (34 + 60 * p['speed']) + 3 * math.sin(k * 2 + t * 9), ch[1] - 4 - u * 34 * (1 - .5 * p['speed']), (4 + 8 * u) * p['smoke'] * (1 - max(0, u - .75) * 3.2), .95 - .25 * u), (ch[0] + 9 + u * (30 + 60 * p['speed']), ch[1] - 9 - u * 30, (3 + 6 * u) * p['smoke'] * (1 - max(0, u - .7) * 3.2), 1.)], seed=k + 1)
    for x in (12, 40): wheel(f, *R(x + 5, -15), 13, W0 + 1, -.16)
    # cab, tender of bones
    f.form([R(34, -14) + (1,), R(34, -66) + (1,), R(62, -66) + (1,), R(62, -14) + (1,)], IRON, 6, -.05, .08, 2); f.form([R(30, -65), R(33, -72), R(48, -76), R(64, -72), R(68, -65), R(48, -67)], RED, 4, .04); w = ring([R(40, -56) + (1,), R(56, -56) + (1,), R(56, -42) + (1,), R(40, -42) + (1,)]); f.flat(w, COAL[0]); f.glow(np.where(w, g * (.5 + .5 * noise(X * .2, Y * .2 - t * 9, 5)) * (1.2 - np.abs(Y - R(48, -44)[1]) / 16), 0), FIRE); f.limb([R(48, -56), R(48, -42)], (1.3, 1.3), IRON, .1, n=10); f.limb([R(34, -38), R(62, -38)], (1.6, 1.6), BRASS, .1, n=20)
    # the boiler
    m = f.form([R(-36, -16), R(-38, -34), R(-34, -56), R(-22, -62), R(34, -60) + (1,), R(36, -14) + (1,)], IRON, 17, .02, .10, 1)
    for k in range(4): x = -20 + k * 15; f.limb([R(x, -61), R(x + 1.5, -38), R(x, -16)], (2.1, 2.3, 2.1), BRASS, .02, n=30)
    for k in range(9): f.orb(*R(-28 + k * 7.2, -23), 1.2, 1.2, IRON, .3)
    vent = [R(-2 + 0, -47), R(10, -47)]; 
    for k in range(3): z = ring([R(-9 + k * 15, -46) + (1,), R(0 + k * 15 - 2, -46) + (1,), R(0 + k * 15 - 2, -41) + (1,), R(-9 + k * 15, -41) + (1,)]) & m; f.flat(z, COAL[0]); f.glow(np.where(z, g * (.6 + .5 * noise(X * .3 + k, Y * .3 - t * 8, 6)), 0), FIRE)
    f.form([R(4, -60), R(5, -70), R(12, -73), R(19, -70), R(20, -60)], BRASS, 5, .04); f.limb([R(27, -60), R(27, -70)], (2, 2), BRASS, .1, n=8); f.orb(*R(27, -72), 3., 2.6, BRASS, .15)
    if p['puff'] > 0: z = R(27, -76); f.smoke([(z[0] + math.sin(k * 2.) * 3 - k * 1.5, z[1] - k * 6 * p['puff'], (2.6 + k * 1.2) * p['puff'], 1.2) for k in range(5)], ramp('7a7a9a', 'b8bccc', 'e8ecf2', 'ffffff'), seed=3)
    # chimney: a crown
    f.form([R(-29, -58), R(-28, -72), R(-33, -84), R(-11, -84), R(-16, -72), R(-15, -58)], IRON, 5, .05); f.limb([R(-34, -84), R(-22, -82), R(-10, -84)], (2.6, 2.8, 2.6), BRASS, .08, n=20)
    for k in range(4): z = R(-33 + k * 7.4, -85); f.slab([(z[0] - 2.4, z[1]), (z[0] + 2.4, z[1]), (z[0], z[1] - 7)], BRASS, .75, .3)
    f.glow(np.where((np.abs(X - ch[0]) < 8) & (Y < ch[1] + 1) & (Y > ch[1] - 3) & f.solid, g * .7, 0), FIRE)
    for x in (-4, 24, 52): wheel(f, *R(x, -13), 14, W0, .04)
    a = W0; q0, q1 = R(-4 + math.cos(a) * 8, -13 + math.sin(a) * 8), R(52 + math.cos(a) * 8, -13 + math.sin(a) * 8); f.limb([q0, ((q0[0] + q1[0]) / 2, (q0[1] + q1[1]) / 2), q1], (2.6, 2.4, 2.6), IRON, .28, n=40); f.orb(*q0, 3, 3, BRASS, .1); f.orb(*q1, 3, 3, BRASS, .1)
    def arm(root, e, lo):
        a0 = R(*root); e = (ox + e[0], min(GROUND - 3, oy + e[1])); mid = ((a0[0] + e[0]) / 2 - 3, min(a0[1], e[1]) - 8); f.limb([a0, mid], (4.6, 3.8), IRON, lo, n=16); f.orb(*mid, 4.6, 4.6, BRASS, lo + .05); f.limb([mid, e], (3.4, 3.4), IRON, lo + .08, n=16); f.orb(e[0], e[1], 5.4, 4.6, IRON, lo + .1)
        for k in range(3): b = 2.2 + k * .5; f.limb([e, (e[0] + math.cos(b) * 7, e[1] + math.sin(b) * 5), (e[0] + math.cos(b + .4) * 11, min(GROUND, e[1] + 4))], (2.4, 2., .7), IRON, lo + .15, n=12)
    if p.get('arms', 1): arm((-22, -26), p['hf'], .05)
    # the face: a smokebox door with teeth
    fx, fy = R(-38, -38); U, V = (X - fx) * c + (Y - fy) * s, -(X - fx) * s + (Y - fy) * c; j = p['jaw']
    f.form([R(-40, -62), R(-50, -58), R(-56, -40), R(-52, -22), R(-40, -16), R(-31, -22), R(-28, -40), R(-32, -58)], IRON, 9, .06, .08, 4); f.limb([R(-40, -63), R(-52, -58), R(-58, -40), R(-54, -21), R(-41, -14)], (2.4, 2.6, 2.8, 2.6, 2.4), BRASS, .08, lambda q, d: .10 * (np.sin(q * 60) > .5), n=44)
    for ex, w_, sl in ((-50, 4.4, .35), (-39, 5., -.35)): z = R(ex, -48); f.orb(z[0], z[1], w_ + 1.8, 5.8, BRASS, -.02); f.eye(z[0], z[1], w_, 4.4, FIRE, p['eye'], sl, COAL[0], k=p['lamp'])
    M = [R(-55, -36), R(-46, -38 - j * 2), R(-34, -36), R(-33, -28 + j * 6), R(-42, -23 + j * 10), R(-52, -26 + j * 7)]; mm = ring(M); f.flat(mm, COAL[0]); f.glow(np.where(mm, np.minimum(.70, g * (.42 + .5 * noise(X * .2, Y * .2 - t * 9, 5)) * (.4 + j)), 0), FIRE); f.teeth(R(-55, -35.6), R(-33, -36), 6, 4 + 3 * j, BONE, .92, .8); f.teeth(R(-34, -27 + j * 7), R(-52, -26 + j * 7), 5, 3.4 + 3 * j, BONE, .85, .8)
    # the cowcatcher: ribs of something that did not get out of the way
    f.form([R(-34, -14) + (1,), R(-60, -14) + (1,), R(-64, -9), R(-34, -6)], IRON, 4, -.05)
    for k in range(6): f.limb([R(-36 - k * 4.4, -13), R(-44 - k * 5.2, -7), R(-52 - k * 5.4, 1 - .2 * k)], (2.2, 2., .9), BONE, .02 + .02 * k, n=18)
    f.orb(*R(-46, -14), 4.6, 4.2, BONE, .05); z = R(-46, -14); f.flat((np.hypot(np.abs(X - z[0]) - 1.7, Y - z[1]) < 1.1), COAL[0])
    if p.get('arms', 1): arm((8, -24), p['hb'], .10)
    for x, y, z in p['bits']: sparks(f, [(CX + x, min(GROUND - 1, GROUND + y), z)], FIRE)
    f.p = p; return f
def idle(i):
    t, b, l, l2, l3 = sway(i); sh = .5 * math.sin(tau * t * 6)
    return figure(t=t, y=.5 + sh, r=.006 * math.sin(tau * t * 3), wh=.10 * math.sin(tau * t), fire=.78 + .14 * math.sin(tau * t * 3), jaw=.22 + .08 * b, hf=(-54 - 1.6 * l, -14 - 1.4 * max(0, l)), hb=(26 - 1.4 * l2, -12 - 1.2 * max(0, l2)), smoke=.8 + .2 * l, eye={7: .5, 8: .1, 9: .6}.get(i, 1.))
AT = steps(BASE, None, dict(x=4, r=.01, hf=(-50, -30), jaw=.1), dict(x=9, r=.03, hf=(-34, -62), hb=(30, -12), jaw=.5, fire=1., wh=.4), dict(x=11, r=.04, hf=(-22, -78), jaw=.8, wh=.55, eye=1.2), dict(x=-10, r=-.03, hf=(-92, -6), jaw=1., fire=1.2, wh=-1., eye=1.3, hb=(18, -10)), dict(x=-12, r=-.035, hf=(-93, -3), wh=-1.2, jaw=.7), dict(x=-9, r=-.02, hf=(-86, -8), wh=-1.1, jaw=.4, fire=1.), dict(x=-5, r=0., hf=(-72, -16), wh=-.7, jaw=.3, eye=1.), dict(x=-2, hf=(-60, -16), hb=(24, -12), wh=-.3, fire=.85), None)
def attack(i):
    if i in (0, 9): return idle(0)
    f = figure(AT[i], t=i / 12, bits=[(-96 - (k * 7) % 22, -6 - (k * 13) % 26 - 8 * (i - 4) + 5 * (i - 4) ** 2, 1.3 if k % 2 else .9) for k in range(9)] if 4 <= i <= 6 else ())
    if i == 4: sweep(f, CX - 30, GROUND - 40, 72, 5.0, 2.9, 12, 1., FIRE)
    if i in (4, 5, 6): dust(f, CX - 92, GROUND + 1, 9, (14, 22, 28)[i - 4], (1.1, .9, .5)[i - 4], 3)
    return f
#  it arrives
HV = steps(BASE, None, dict(x=8, jaw=.1, fire=1., arms=0, wh=.6, puff=.6), dict(x=22, r=.02, wh=1.6, fire=1.2, puff=1.1, jaw=.3, smoke=1.3, eye=1.3), dict(x=30, r=.05, wh=2.2, puff=1.3, fire=1.4, speed=.2), dict(x=18, r=.03, wh=0., speed=.6, puff=.5, jaw=.8), dict(x=-18, r=-.03, wh=-3.4, speed=1., puff=0., jaw=1.1, fire=1.5), dict(x=-56, r=-.02, wh=-7., jaw=1.2, eye=1.5), dict(x=-62, r=.04, y=3, wh=-7.6, jaw=.9, speed=.7), dict(x=-56, r=0., y=0, wh=-7.2, speed=.2, jaw=.5, fire=1.1, smoke=1.4, eye=1.1), dict(x=-34, wh=-5., speed=0., jaw=.3, smoke=1.1), dict(x=-12, wh=-1.8, fire=.9, smoke=1., eye=1.), None)
def heavy(i):
    if i in (0, 11): return idle(0)
    f = figure(HV[i], t=i / 12, bits=[(40 + HV[i]['x'] - (k * 17) % 90, -2 - (k * 7) % 9, 1.2) for k in range(9)] if 3 <= i <= 8 else ())
    if i in (6, 7, 8): f.glow(blast(CX - 124, GROUND - 26, (26, 32, 26)[i - 6], (1.2, .7, .35)[i - 6], i) * ~f.solid, FIRE); dust(f, CX - 112, GROUND + 1, 11, (22, 34, 42)[i - 6], (1.1, .9, .5)[i - 6], 3)
    if 4 <= i <= 6:
        for k in range(6): y = GROUND - 12 - k * 11; x0 = CX + 78 + HV[i]['x']; L = 24 + (k * 13) % 26; f.glow(np.where((np.abs(Y - y) < .7) & (X > x0) & (X < x0 + L), .55 * (1 - (X - x0) / L), 0) * ~f.solid, STEELARC)
    return f
CT = steps(BASE, None, dict(puff=.3, jaw=.1, sq=.98, eye=.7), dict(puff=.8, fire=1., jaw=.2, r=.01), dict(puff=1.4, fire=1.2, jaw=.7, r=.02, eye=1.3, hf=(-52, -24)), dict(puff=1.9, fire=1.4, jaw=1., smoke=1.5), dict(puff=2.1, fire=1.5, r=.025), dict(puff=2., r=.02), dict(puff=1.8, fire=1.4, r=.025), dict(puff=1.3, fire=1.2, jaw=.7, r=.015, smoke=1.3), dict(puff=.8, jaw=.4, r=.005, eye=1.1, hf=(-54, -18)), dict(puff=.3, fire=.95, jaw=.3, r=0., smoke=1.1, eye=1., hf=BASE['hf']), None)
def cast(i): return idle(0) if i in (0, 11) else figure(CT[i], t=i / 10, y=.8 * (i % 2))
HT = steps(BASE, dict(x=5, r=.05, jaw=.8, eye=.3, fire=.5, hf=(-46, -30), wh=.3, smoke=.6), dict(x=11, r=.09, jaw=1.1, eye=.15, fire=.35, hf=(-38, -42), hb=(34, -22), wh=.7), dict(x=9, r=.05, jaw=.7, eye=.5, fire=.6, hf=(-44, -30), hb=(32, -14), wh=.6), dict(x=5, r=-.01, jaw=.4, eye=.8, fire=.9, hf=(-52, -16), hb=(28, -12), wh=.3, smoke=1.), dict(x=3, r=-.01, jaw=.3, eye=1., wh=.2), dict(x=1, r=0., hf=BASE['hf'], hb=BASE['hb'], wh=.05), None)
def hurt(i): return idle(0) if i == 6 else figure(HT[i], t=i / 12, bits=[(-40 + k * 13 + i * (k - 3) * 3, -56 - (k * 11) % 26 + i * i * 5 - i * 6, 1.3) for k in range(7)] if i < 5 else ())
DT = steps(BASE, dict(HT[0]), dict(HT[1]), dict(x=10, r=.02, jaw=1.2, eye=1.4, fire=1.6, puff=1.4, smoke=1.6, arms=0), dict(r=-.02, fire=1.9, puff=1.8), dict(r=.03, fire=2.1, puff=2.1), dict(r=.10, y=-3, fire=1.2, jaw=1., eye=.9, puff=0., smoke=2.), dict(r=.16, y=-7, fire=.7, eye=.6, jaw=.8), dict(r=.19, y=-10, fire=.45, eye=.4, smoke=1.6), dict(r=.20, y=-11, fire=.3, eye=.25, smoke=1.3), dict(fire=.16, eye=.12, smoke=1.), dict(fire=.08, eye=.05, smoke=.6))
def death(i):
    f = figure(DT[min(i, 10)], t=i / 12, bits=[(-20 + math.cos(k * 1.1) * (16 + 14 * (i - 5)), -44 + math.sin(k * 1.1) * (12 + 10 * (i - 5)) + 3 * (i - 5) ** 2, 1.3) for k in range(12)] if 5 <= i <= 8 else ()); f.gone = {11: .10, 12: .27, 13: .47, 14: .68, 15: .90, 16: 9}.get(i, 0)
    if i in (5, 6, 7): f.glow(np.maximum(blast(CX + 8, GROUND - 46, (30, 42, 40)[i - 5], (1.5, .95, .45)[i - 5], i), 0), FIRE); dust(f, CX, GROUND + 1, 12, (40, 56, 66)[i - 5], (1., .9, .5)[i - 5], 4, None, .3)
    return f
CLIPS = dict(idle=(idle, 24), attack=(attack, 10), heavy=(heavy, 12), cast=(cast, 12), hurt=(hurt, 7), death=(death, 17)); STRIKES = dict(attack=[4], heavy=[6])
