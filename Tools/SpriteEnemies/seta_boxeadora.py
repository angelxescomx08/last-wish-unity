"""Seta Púgil: it trains at night, in the damp. It has never lost by points: nobody has got to the points."""
import kit; CANVAS = (232, 144, 140, 126); kit.canvas(*CANVAS)
from kit import *
CAP = ramp('0c1230', '1c2c66', '2f55a4', '4f8ed8', '9cd0f8'); FLESH = ramp('3a2838', '7a5c64', 'b8988c', 'e4cdb0', 'fdf4dc'); GILL = ramp('2a1c30', '5a4258', '8a6a78', 'b8949a'); GLOVE = ramp('360816', '7c1424', 'c42e34', 'ee6448', 'ffb48a'); SHORT = ramp('1c1018', '4a3014', '9a6a1c', 'dca838', 'fff0a0'); BOOT = ramp('0d0a16', '241c34', '453858', '8a7ca0'); LACE = ramp('b8b0c0', 'fbf6ee'); EYE = ramp('0c3a4a', '1f9ab0', '6ae8e0', 'e8fff8'); BRUISE = ramp('4a2050', '86407c'); ROPE = ramp('4a2c1c', '9a6a3c', 'dcb070')
PALETTE = CAP + FLESH + GILL + GLOVE + SHORT + BOOT + LACE + BRUISE + ROPE
#  hip: where the waist is; ch: the chest, from the hip; cap: tilt of the cap and how far it lags; g1, g2: near and far glove; e1, e2: their elbows (chest coordinates); f1, f2: the boots
BASE = dict(x=0., y=0., hip=(0., -21.), ch=(-3., -23.), cap=0., capd=(0., 0.), sq=1., g1=(-24., 3.), e1=(-13., 14.), g2=(-20., -5.), e2=(1., 9.), f1=(-13., 0.), f2=(13., 0.), jaw=0., eyes=.8, brow=0., rope=None, t=0., big=1., drip=0.)
def figure(**kw):
    p = dict(BASE); p.update(kw); f = Fig(); ox, oy = CX + p['x'], GROUND - p['y']; G = lambda x, y: (ox + x, min(GROUND + .5, oy + y)); hx0, hy0 = p['hip']; tx, ty = hx0 + p['ch'][0], hy0 + p['ch'][1]; r = p['cap']; c, s = math.cos(r), math.sin(r)
    if p['rope'] is not None and math.cos(p['rope']) < 0: rope(f, p, G, tx, ty)
    def boot(d, hipx, lo):
        a = G(hx0 + hipx, hy0 + 4); b = G(*d); k = ((a[0] + b[0]) / 2 - 3.6, (a[1] + b[1]) / 2 - 1); f.limb([a, k, (b[0], b[1] - 9)], (6.2, 4.4, 3.4), FLESH, lo, n=26)
        f.form([(b[0] - 4.6, b[1] - 13), (b[0] + 4.4, b[1] - 13), (b[0] + 5, b[1] - 5), (b[0] + 5.4, b[1] + .5, 1), (b[0] - 10, b[1] + .5, 1), (b[0] - 10.4, b[1] - 4), (b[0] - 5.4, b[1] - 6.4)], BOOT, 4, lo + .1)
        for q in (-10.6, -8.2, -5.8): f.stroke([(b[0] - 5, b[1] + q), (b[0] - 1.4, b[1] + q + 1)], LACE[1], .6)
        f.stroke([(b[0] - 9.6, b[1] - .8), (b[0] + 4.6, b[1] - .8)], LACE[0], .6)
    def glove(A, lo, sh, z=1.):
        a = G(tx + sh[0], ty + sh[1]); e = G(tx + A[0][0], ty + A[0][1]); h = G(tx + A[1][0], ty + A[1][1]); d = math.atan2(h[1] - e[1], h[0] - e[0]); f.limb([a, ((a[0] + e[0]) / 2, (a[1] + e[1]) / 2 + 1.4), e, ((e[0] + h[0]) / 2, (e[1] + h[1]) / 2), h], (4., 3.8, 3., 3.5, 2.8), FLESH, lo, n=44)
        q = lambda u, v: (h[0] + (u * math.cos(d) - v * math.sin(d)) * z, h[1] + (u * math.sin(d) + v * math.cos(d)) * z); w = -1 if math.cos(d) < 0 else 1; f.form([q(-4.4, -4), q(-4.4, 4), q(1, 4.8), q(1, -4.8)], SHORT, 2, lo + .1)
        f.form([q(0, -5.4), q(6, -8.2), q(13, -7), q(16.6, -1), q(14.6, 5.4), q(7, 7.4), q(0, 5.4)], GLOVE, 7, lo + .07); f.form([q(3, -6.4 * w), q(7, -10 * w), q(11.4, -8.4 * w), q(9, -4.4 * w)], GLOVE, 3, lo + .14); f.stroke([q(12, -5), q(13.8, 0), q(12, 4)], GLOVE[1], .7); f.stroke([q(3, 1.8 * w), q(8, 3 * w)], GLOVE[4], .7)
    boot(p['f2'], 5, -.14); glove((p['e2'], p['g2']), -.12, (6, 2))
    # the stem: legs, belly and chest are the same trunk
    B = lambda u, v: G(hx0 + (tx - hx0) * v + u, hy0 + (ty - hy0) * v)
    m = f.form([B(-12, -.22), B(-13.4, .1), B(-11.4, .55), B(-10.6, 1.), B(-11.4, 1.5), B(-10, 1.95), B(10, 1.95), B(11.6, 1.5), B(11.4, 1.), B(12.6, .5), B(14.4, .1), B(13, -.22), B(0, -.34)], FLESH, 10, .05, .10)
    for v in (.30, .46, .62): f.stroke([B(-8, v), B(-2.4, v - .04), B(3, v)], FLESH[2], .7)
    f.stroke([B(-2.4, .2), B(-2, .8)], FLESH[2], .6); f.stroke([B(-9.4, .82), B(-3, .78), B(2, .84), B(8, .8)], FLESH[2], .8)
    f.form([B(-13.6, .14), B(-15, -.26), B(-12.6, -.46), B(-2, -.40), B(2, -.32), B(11, -.44), B(15, -.26), B(14.6, .14), B(0, .06)], SHORT, 5, -.02); f.form([B(-13.8, .20), B(0, .10), B(14.8, .20), B(14.8, .02), B(0, -.08), B(-13.8, .02)], SHORT, 2, .28); q = B(-3, .04); f.orb(q[0], q[1], 3.6, 3.2, SHORT, .2); f.flat(np.hypot(X - q[0], Y - q[1]) < 1.2, GLOVE[2])
    boot(p['f1'], -5, .04); a = G(hx0 - 5, hy0 + 2); b = G(*p['f1']); k = ((a[0] + b[0]) / 2 - 2.4, (a[1] + b[1] - 9) / 2); d = math.atan2(k[1] - a[1], k[0] - a[0]); u, v = math.cos(d), math.sin(d); q = lambda i, j: (a[0] + u * i - v * j, a[1] + v * i + u * j); z = math.hypot(k[0] - a[0], k[1] - a[1]) - 1; f.form([q(-5, -5.6), q(z, -6.8, ), q(z + .6, 0), q(z, 6.8), q(-5, 6.4)], SHORT, 5, -.03); f.stroke([q(-1, 1), q(z - 1, 2)], SHORT[1], .7); f.stroke([q(z - 1.6, -6), q(z - .9, 0), q(z - 1.6, 6)], GLOVE[2], .9)        # the leg of the shorts
    # face: under the brim, in the shade of its own hat
    fx, fy = tx - 1, ty - 3; j = p['jaw']; F = lambda u, v: G(fx + u, fy + v)
    for e, w, sl, o in ((-6.6, 3.7, .5, 1.), (3, 4., -.5, .66)): q = F(e, -7.4); f.eye(q[0], q[1], w, 3.7, EYE, p['eyes'] * o, sl + p['brow'] * (.3 if e < 0 else -.3), FLESH[0], cut=m, look=(-.8, .3))
    b = 1.4 * p['brow']; f.stroke([F(-11, -13.4), F(-7, -12 + b), F(-2.6, -9.4 + b)], FLESH[0], 1.); f.stroke([F(.4, -9.4 + b), F(4, -11.4 + b), F(8, -12.8)], FLESH[0], 1.)
    f.stroke([F(-.6, -4.2), F(2.4, -3.4), F(5, -4.8)], BRUISE[1], 1.); f.stroke([F(6.6, -2.6), F(9.6, 1.6)], LACE[1], 1.3); f.stroke([F(6.2, 1.2), F(9.8, -1.8)], LACE[1], 1.3)                                 # the plaster
    if j > .3: f.flat(ring([F(-8.4, -1), F(-3, -2.2), F(2.6, -1), F(1.4, 1.6 + 3 * j), F(-3, 2.6 + 3.4 * j), F(-7, 1.6 + 3 * j)]), FLESH[0]); f.stroke([F(-7, .4), F(-3, -.4), F(1.4, .4)], LACE[1], 1.2)
    else: f.stroke([F(-8.4, .8), F(-4, -.8), F(2.4, 1.)], FLESH[0], 1.); f.stroke([F(-6, 1.4), F(-1, .9)], LACE[1], .7)
    # the cap: a dome that tips over the brow; the gills show below
    kx, ky = p['capd']; o = (tx - .6 + kx * .5, ty - 20.5 + ky); C = lambda u, v: G(o[0] + u * c - v * s * 1. + kx * max(0, -v) / 26, o[1] + (u * s + v * c) * p['sq'])
    f.form([C(-24, -1.4), C(-13, 4), C(0, 5.4), C(13, 4), C(25, -1.4), C(12, -5), C(-12, -5)], GILL, 5, .0)
    for k in range(-5, 6): f.stroke([C(k * 2.2, -1.5), C(k * 4.2, 3.6 - .05 * k * k)], GILL[0], .55)
    m = f.form([C(-25.6, -1), C(-26.4, -5.6), C(-22, -15), C(-12, -23), C(1, -26), C(14, -22.6), C(23, -14), C(27, -5), C(25.8, -1), C(14, -2.6), C(0, -1.4), C(-14, -2.6)], CAP, 13, .05)
    for u, v, a, b in ((-15, -12, 4.2, 3.4), (-1, -18.4, 5.2, 3.6), (13, -13, 4.4, 3.8), (-4.6, -7.4, 3.2, 2.4), (21, -6.4, 2.6, 2.6), (6, -7, 2., 1.6), (-22, -5, 1.8, 2)): q = C(u, v); g = ball(q[0], q[1], a, b, r); f.part(g[0] & m, FLESH, g[1] + .12, line=CAP[1])
    glove((p['e1'], p['g1']), .05, (-7, 5), p['big'])
    if p['rope'] is not None and math.cos(p['rope']) >= 0: rope(f, p, G, tx, ty)
    if p['drip']:
        for k in range(3): q = F(-13 + 11 * k, -22 - 9 * p['drip'] - 3 * (k % 2)); f.glow(np.where(np.hypot((X - q[0]) * 1.5, Y - q[1]) < 1.8, .7 * (1.2 - p['drip']), 0), EYE)
    f.p = p; return f
def rope(f, p, G, tx, ty):                                         # it goes round: over the cap when the angle is pi, under the boots when it is 0
    a = p['rope']; L = G(tx + p['g1'][0] - 6, ty + p['g1'][1] + 2); R = G(tx + p['g2'][0] + 6, ty + p['g2'][1] + 2); m = ((L[0] + R[0]) / 2, (L[1] + R[1]) / 2); y = m[1] + (GROUND + 1 - m[1] if math.cos(a) > 0 else 74) * math.cos(a); w = 1.25
    t = tube([L, (m[0] + (L[0] - m[0]) * w, (L[1] + y) / 2), (m[0] + (L[0] - m[0]) * .5, y), (m[0] + (R[0] - m[0]) * .5, y), (m[0] + (R[0] - m[0]) * w, (R[1] + y) / 2), R], (1.1, 1.1), 90)
    if math.cos(a) >= 0: f.part(t[0], ROPE, t[1] + .15)
    else: f.part(t[0], ROPE, t[1] - .1)
def idle(i):
    t = i / 24; b = abs(math.sin(tau * 1.5 * t + .3)) if 0 else abs(math.sin(tau * t)); l = math.sin(tau * t); l2 = math.sin(tau * (t - .12)); d = math.sin(tau * 2 * t)     # it bounces on its boots, never still
    return figure(hip=(1.2 * l, -21 - 1.8 * b), ch=(-3 - .8 * l, -23 - .5 * b), cap=.03 * l2, capd=(-.8 * l2, .7 * b), g1=(-24 + 1.6 * d, 3 - 1.6 * l2), e1=(-13 + .6 * d, 14 - .6 * l2), g2=(-20 - 1.4 * d, -5 + 1.4 * l2), e2=(1, 9 + .8 * l2), f1=(-13, -1.2 * max(0, l)), f2=(13, -1.6 * max(0, -l)), eyes={7: .4, 8: .1, 9: .5}.get(i, .8))
AT = steps(BASE, None, dict(hip=(3, -19), ch=(1, -21), cap=.08, capd=(1, 1), e1=(1, 13), g1=(-8, 9), e2=(-3, 8), g2=(-21, -2), brow=.6), dict(hip=(7, -17), ch=(5, -19), cap=.20, capd=(2, 2), e1=(14, 7), g1=(24, -3), e2=(-6, 7), g2=(-22, 1), brow=1., eyes=.9, f1=(-14, 0), f2=(16, 0)), dict(hip=(8, -17), ch=(7, -20), cap=.27, e1=(16, 5), g1=(29, -8), jaw=.3, eyes=1.), dict(x=-9, hip=(-3, -20), ch=(-9, -21), cap=-.16, capd=(5, -1), e1=(-16, 7), g1=(-31, 2), e2=(8, 5), g2=(4, -8), jaw=.9, eyes=1.1, big=1.25, f1=(-21, 0), f2=(20, 0)), dict(x=-13, hip=(-6, -19), ch=(-13, -19), cap=-.28, capd=(6, 0), e1=(-20, -2), g1=(-37, -7), e2=(11, 7), g2=(8, -6), jaw=1., big=1.35, f1=(-22, 0), f2=(23, 0)), dict(ch=(-12, -19), cap=-.22, capd=(1, 1), e1=(-19, 0), g1=(-34, -9), big=1.2), dict(x=-10, hip=(-2, -20), ch=(-7, -22), cap=-.05, capd=(-2, 1), e1=(-14, 11), g1=(-23, -1), e2=(4, 9), g2=(-14, -4), jaw=.2, big=1., brow=.5, f1=(-17, 0), f2=(17, 0)), dict(x=-4, y=2, hip=(0, -21), ch=(-3, -23), cap=.03, capd=(-1, 0), e1=(-13, 13), g1=(-24, 1), e2=(1, 9), g2=(-20, -5), jaw=0., f1=(-14, 0), f2=(14, 0), brow=.2, eyes=.8), dict(x=-1, y=0, hip=(0, -20), cap=.02, capd=(0, 1), g1=(-24, 3), e1=(-13, 14), f1=(-13, 0), f2=(13, 0), brow=0.))
def attack(i):
    f = idle(0) if i == 0 else figure(**AT[i])
    if i == 4: sweep(f, CX - 20, GROUND - 46, 42, 6.5, 3.5, 12, 1., HEXED, .42)
    if i == 5: f.glow(blast(CX - 84, GROUND - 47, 15, 1., 3), STEELARC); [f.glow(tube([(CX - 84 + 17 * math.cos(a), GROUND - 47 + 15 * math.sin(a)), (CX - 84 + 24 * math.cos(a), GROUND - 47 + 21 * math.sin(a))], (1.2, .3), 14)[0] * .9, HEXED) for a in (2.2, 2.9, 3.6, 4.3, 1.5)]; dust(f, CX - 10, GROUND - 1, 6, 24, .7, 2)
    if i == 6: f.glow(blast(CX - 84, GROUND - 47, 17, .4, 4), STEELARC)
    return f
def cast(i):
    if i in (0, 11): return idle(0)
    a = (0, .5, 1.6, 2.7, 4.0, 5.3, 0, 1.4, 2.8, 4.2, 5.4)[i]; up = (0, 0, 1, 0, 0, 3, 9, 3, 0, 1, 8)[i]; sit = (0, 1, 1, 2, 1, 2, 0, 0, 2, 1, 0)[i]; W_ = dict(e1=(-15, 12), g1=(-26, 8), e2=(15, 11), g2=(26, 7)); u = 1 if up > 4 else 0
    p = dict(W_, rope=a if 0 < i < 11 else None, y=up, hip=(0, -21 + sit), ch=(-2, -23 + sit * .4), cap=.05 * math.sin(a), capd=(0, 2.4 * u - 1.4 * (sit > 1)), sq=1.04 if u else .97, f1=(-8, 0 if not u else 1), f2=(8, 0 if not u else 2), eyes=.8 + .03 * i, brow=.08 * i, jaw=.4 if u else 0., drip=(i % 4) / 4 + .1)
    if i == 1: p.update(e1=(-14, 13), g1=(-25, 6), e2=(9, 11), g2=(6, 2))
    f = figure(**p)
    if i in (7, 8): dust(f, CX, GROUND - 1, 5, 18, .6, 3)
    if i >= 6: sparks(f, [(CX + 34 * math.cos(k * 2.2 + i), GROUND - 40 - 34 * math.sin(k * 1.4 + i * .5) * .8, 1.1 if k % 2 else .8) for k in range(7)], HEXED)          # it is warming up
    return f
HT = steps(BASE, dict(x=5, hip=(3, -21), ch=(9, -22), cap=.5, capd=(-3, -4), e1=(-10, 2), g1=(-17, -14), e2=(12, 2), g2=(18, -12), jaw=1., eyes=.15, brow=-.8, f1=(-12, -4), f2=(12, 0), drip=.4), dict(x=11, hip=(4, -20), ch=(13, -20), cap=.68, capd=(-4, -6), g1=(-12, -20), g2=(24, -16), eyes=.1, f1=(-12, -8), f2=(12, 0), drip=.8), dict(x=11, hip=(2, -18), ch=(4, -21), cap=.15, capd=(3, 2), e1=(-10, 8), g1=(-17, 0), e2=(9, 6), g2=(6, -6), jaw=.5, eyes=.4, f1=(-14, 0), f2=(14, 0), drip=0), dict(x=8, hip=(0, -19), ch=(-4, -21), cap=-.08, capd=(1, 1), e1=(-13, 12), g1=(-23, 0), e2=(0, 9), g2=(-18, -6), jaw=.2, brow=.8, eyes=.7), dict(x=4, hip=(0, -21), ch=(-3, -23), cap=.02, capd=(0, 0), g1=(-24, 1), g2=(-20, -6), e1=(-13, 14), jaw=0., f1=(-13, 0), f2=(13, 0), eyes=.9), dict(x=1, g1=(-24, 2), g2=(-20, -5), brow=.3, eyes=.8), None)
def hurt(i): return idle(0) if i == 6 else figure(**HT[i])
DT = steps(BASE, dict(HT[0]), dict(HT[1]), dict(x=10, hip=(2, -20), ch=(3, -22), cap=.1, capd=(2, 0), e1=(-9, 9), g1=(-13, 18), e2=(10, 8), g2=(13, 17), jaw=.8, eyes=.9, brow=-.8, f1=(-11, 0), f2=(12, 0), drip=0), dict(ch=(-4, -21), cap=-.22, capd=(-1, 0), g1=(-14, 19), jaw=.5, eyes=.5, hip=(0, -20)), dict(ch=(6, -22), cap=.25, capd=(1, 0), hip=(3, -19), eyes=.35, g1=(-10, 20), g2=(14, 18)), dict(x=9, hip=(6, -15), ch=(12, -17), cap=.55, capd=(-1, -1), e1=(-4, 10), g1=(-12, 18), e2=(14, 8), g2=(24, 9), jaw=.7, eyes=.3, f1=(-10, 0), f2=(14, 0)), dict(hip=(10, -10), ch=(19, -9), cap=1.0, capd=(0, -2), e1=(-8, 4), g1=(-16, 2), e2=(10, 1), g2=(20, -5), f1=(-13, -3), f2=(8, 0)), dict(hip=(12, -7), ch=(23, -2), cap=1.36, capd=(0, 0), e1=(-9, -1), g1=(-18, 1), e2=(6, -5), g2=(14, 2), f1=(-14, -6), f2=(-9, 0), jaw=.4, eyes=.2), dict(ch=(23, -1), cap=1.42, f1=(-15, 0), f2=(-10, 0), eyes=.1, hip=(12, -6)), dict(eyes=.05, jaw=.3))
def death(i):
    f = figure(**DT[min(i, len(DT) - 1)])
    if i in (7, 8): dust(f, CX + 30, GROUND - 1, 9, 34, 1. if i == 7 else .6, 4)
    if 8 <= i <= 12:                                               # it sees stars
        for k in range(4): a = i * .8 + k * tau / 4; x, y = CX + 66 + 15 * math.cos(a), GROUND - 40 + 4 * math.sin(a); f.glow(np.where((np.abs(X - x) + np.abs(Y - y) < 2.4) | (np.abs(X - x) < .6) & (np.abs(Y - y) < 3.4) | (np.abs(Y - y) < .6) & (np.abs(X - x) < 3.4), .8, 0), FIRE)
    f.gone = {11: .10, 12: .27, 13: .47, 14: .68, 15: .90, 16: 9}.get(i, 0); return f
CLIPS = dict(idle=(idle, 24), attack=(attack, 10), cast=(cast, 12), hurt=(hurt, 7), death=(death, 17)); STRIKES = dict(attack=[5]); VOICE, LIGHT, BITS = 'mycelid', EYE, CAP
