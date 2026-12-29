"""Fregona Poseída: whoever cleaned here left, and she did not. She has a scarf, a bucket and a very clear idea of what is dirt."""
import kit; CANVAS = (284, 160, 176, 140); kit.canvas(*CANVAS)
from kit import *
COT = ramp('453c56', '857a88', 'bfb2a6', 'e8dfca', 'fffdf0'); GRIME = ramp('243034', '4c5c48', '7e8a5e', 'a8ae7a', 'ccce9c'); STICK = ramp('0c2234', '16505e', '2a8e94', '74cec4', 'dcf8ec'); SCARF = ramp('360a20', '861a34', 'cc3448', 'f27a72', 'ffd8c8'); TIN = ramp('14182a', '384058', '68788e', 'a2b4c2', 'e4eeee'); PIT = ramp('07060e', '141424'); SWILL = ramp('1c3a30', '3c6a40', '74a04c'); HEX = ramp('1c6a24', '4ccc38', 'b4fa68', 'faffdc')
PALETTE = COT + GRIME + STICK + SCARF + TIN + PIT + SWILL
#  C: where the strands are tied (from the feet); T: the other end of the stick; hang: towards where the strands fall (1.57 is straight down) and how much they open; long: how long they are; curl: what lags in the middle; a1, a2: elbow and hand of each arm; pail: where the bucket is, and its turn; into: she is inside it; grime: how dirty the hem is; twist: wrung out
BASE = dict(C=(-2., -53.), T=(15., -101.), hang=(1.62, .50), long=52., curl=0., a1=((-27., -37.), (-37., -27.)), a2=((18., -40.), (29., -35.)), pail=(36., 0., 0.), into=0., grime=1., twist=0., eyes=.9, brow=.6, look=(-1.4, .4), jaw=.35, late=0., knot=0., swill=1., splat=0., limp=0., drops=())
def figure(**kw):
    p = dict(BASE); p.update(kw); f = Fig(); G = lambda q: (CX + q[0], GROUND + q[1]); C = G(p['C']); T = G((p['C'][0] + .92 * (p['T'][0] - p['C'][0]), p['C'][1] + .92 * (p['T'][1] - p['C'][1]))); dx, dy = C[0] - T[0], C[1] - T[1]; n = math.hypot(dx, dy); dx, dy = dx / n, dy / n; px, py = -dy, dx          # d: out of the stick, towards the strands; p: her right hand
    if px * math.sin(p['hang'][0]) - py * math.cos(p['hang'][0]) < 0: px, py = -px, -py
    s2 = -1 if p['splat'] or px < 0 else 1
    N = lambda u, v: (C[0] + dx * v + px * u, C[1] + dy * v + py * u); la = p['late']; bx, by, bt = p['pail']; bo = G((bx, min(0, by) - 1)); cb, sb = math.cos(bt), math.sin(bt); K = lambda u, v: (bo[0] + u * cb - v * sb, min(GROUND + .6, bo[1] + u * sb + v * cb)); E = lambda rx, ry, v, a0=0., a1=tau: [K(rx * math.cos(a), v + ry * math.sin(a)) for a in np.linspace(a0, a1, 22)]
    def pail(front):
        if not front:                                              # the far side, its handle and the filthy water
            m = ring(E(14.6, 4.2, -21)[:-1]); f.part(m, TIN, .22); m = ring(E(12.4, 3., -20.4)[:-1]); f.flat(m, PIT[0])
            if p['swill'] > .1: f.ink(ring(E(11.6, 2.6, -19.4)[:-1]) & m, SWILL, .6 - .02 * (X - bo[0]) + .3 * (noise(X * .4, Y * .9, 3) - .5), .4); q = K(-4, -19.6); f.glow(np.where(np.hypot((X - q[0]) / 4, Y - q[1]) < 1, .5, 0), HEX)
            return
        m = poly([K(-14.4, -21), K(-10.8, -1.4)] + E(10.8, 2.6, -1.4, math.pi, 0)[1:-1] + [K(10.8, -1.4), K(14.4, -21)] + E(14.4, 4., -21, 0, math.pi)[1:-1]); u = ((X - bo[0]) * cb + (Y - bo[1]) * sb) / 14.; f.part(m, TIN, .60 - .36 * u + .34 * np.exp(-((u + .52) / .16) ** 2) - .12 * (u > .7) + .10 * (noise(X * .4, Y * .15, 4) - .5))
        for v, r in ((-15.4, 13.2), (-6, 11.4)): f.stroke(E(r, 3.4, v, math.pi, 0), TIN[1], .8, m); f.stroke(E(r, 3.4, v - 1.2, math.pi, 0), TIN[4], .45, m)
        f.limb(E(14.6, 4.2, -21, math.pi, 0), (1.3, 1.5, 1.3), TIN, .22, n=30); [f.flat(np.hypot(X - K(s * 13.6, -17.6)[0], Y - K(s * 13.6, -17.6)[1]) < 1.6, TIN[0]) for s in (-1, 1)]
        f.stroke([K(-9, -15), K(-8, -9.6)], SWILL[1], .9, m); f.stroke([K(-4.4, -16.6), K(-4, -13)], SWILL[1], .8, m)
    def bail(): a = K(-13.6, -18), K(13.6, -18); h = K(-3 + (0 if p['into'] else -3), -34) if not p['into'] else K(-15, -9); f.limb([a[0], ((a[0][0] + h[0]) / 2 - 3, (a[0][1] + h[1]) / 2 - 3), h, ((a[1][0] + h[0]) / 2 + 4, (a[1][1] + h[1]) / 2 - 4), a[1]], (1., 1., 1.3, 1., 1.), TIN, .1, n=50)
    ha, sp = p['hang']; Lg = p['long']; tw = p['twist']
    def strand(u, lo, w=2.7, lk=1., v0=2.):                         # one rope of cotton: it leaves the knot along the stick and then hangs
        a = ha + sp * -u; j = int(round(u * 40)); L = Lg * lk * (1 + .10 * abs(u)) * (.95 + .07 * math.sin(j * 1.7)); s0 = N(u * 7.4, v0); s1 = N(u * 13.5 + 2 * p['curl'] * (1 - abs(u)), 13); e = (C[0] + math.cos(a) * L + 2. * la * math.sin(j * .9 + 1), C[1] + math.sin(a) * L); g = GROUND - 1.6 - (j * 7 % 3) * .9
        if e[1] > g: e = (e[0] + (e[0] - C[0]) * .012 * (e[1] - g) + (6 * u + (2.6 if j % 2 else -2.6)) * p['limp'], g)
        m2 = ((s1[0] + e[0]) / 2 + math.sin(a) * 3.4 * u + p['curl'] * 2.6, min(g, (s1[1] + e[1]) / 2 - math.cos(a) * 2 * u + abs(p['curl']) * .5)); Q = [s0, s1, m2, e]
        if tw: Q = [(q[0] + tw * 3.2 * math.sin(k * 1.9 + u * 3.1), q[1]) for k, q in enumerate(Q)]
        m, v, q, d = tube(Q, (w * .84, w, w * 1.06, w * .9), 36); v = v + lo + .17 * np.sin(q * L * .95 + d * 2.); f.part(m, COT, v, line=COT[0]); ed = Y + 5 * (noise(X * .3, X * 0 + j, 6) - .5); lim = GROUND - 15 * p['grime'] if not p['splat'] else -99; z = m & ((ed > lim) if not p['splat'] else (q > .62 - .2 * noise(X * .3, Y * .3, 6))) & (p['grime'] > .05); f.ink(z, GRIME, v + .02)
        for w_ in (-1, 1): f.stroke([e, (e[0] + 1.6 * w_, min(GROUND - .4, e[1] + 2.4))], GRIME[2] if p['grime'] > .05 else COT[3], .5, np.ones((H, W), bool), 6)
    def arm(el, hd, lo, sh):                                       # some of the strands have learned to be an arm
        s, e, h = N(*sh), G(el), G(hd); m, v, q, d = tube([s, ((s[0] * .45 + e[0] * .55), s[1] * .45 + e[1] * .55 - 1), e, ((e[0] + h[0]) / 2, (e[1] + h[1]) / 2 + .6), h], (4.6, 4.2, 3.7, 3.2, 3.), 50); f.part(m, COT, v + lo + .20 * np.sin(q * 30 + d * 2.4)); a = math.atan2(h[1] - e[1], h[0] - e[0])
        for k, b in enumerate((-.75, -.25, .25, .8)): f.limb([(h[0], h[1]), (h[0] + math.cos(a + b * .7) * 4, h[1] + math.sin(a + b * .7) * 4), (h[0] + math.cos(a + b) * (7.4 + k % 2), min(GROUND - .8, h[1] + math.sin(a + b) * (7.4 + k % 2)))], (1.9, 1.7, 1.1), COT, lo + .05, n=16, line=COT[0])
        q_ = ((e[0] * .3 + h[0] * .7), (e[1] * .3 + h[1] * .7)); f.limb([(q_[0] - math.sin(a) * 3.4, q_[1] + math.cos(a) * 3.4), (q_[0] + math.sin(a) * 3.4, q_[1] - math.cos(a) * 3.4)], (1.4, 1.4), SCARF, lo, n=10)
    if p['into'] > .5: pail(False)
    # the stick, from its hook down
    m, v, q, d = tube([T, ((T[0] + C[0]) / 2 + py * 0 + 1.2 * la * -py, (T[1] + C[1]) / 2 + 1.2 * la * px * 0), C], (2.3, 2.5, 2.7), 50); f.part(m, STICK, v + .08 * (noise(X * .5, Y * .5, 2) - .5)); [f.stroke([(T[0] + dx * n * k + px * 3, T[1] + dy * n * k + py * 3), (T[0] + dx * n * k - px * 3, T[1] + dy * n * k - py * 3)], STICK[4] if k < .2 else STICK[0], 1. if k < .2 else .6, m) for k in (.09, .17, .42, .66)]
    q = (T[0] - dx * 3.4, T[1] - dy * 3.4); f.limb([(q[0] + 2.8 * math.cos(a), q[1] + 3. * math.sin(a)) for a in np.linspace(0, tau, 12)], (1.1, 1.1), TIN, .15, n=30)
    if not p['into'] and by > -30: pail(False)
    arm(*p['a2'], -.16, (11 * s2, 9))
    if p['splat']: arm(*p['a1'], -.04, (9 * s2, 14))          # flat on the floor: both arms on the side that can be seen
    # the strands: first those behind, then those in front, and the hollow she looks from
    for u in (-.86, -.5, -.12, .26, .64, .95): strand(u, -.26, 2.9, .97)
    for u in (-.36, .36, -.18, .18, 0.): strand(u, -.02)
    o = p['jaw']; z = (dx + math.cos(ha) * 1.6, dy + math.sin(ha) * 1.6); z_ = math.hypot(*z) or 1; fx, fy = z[0] / z_, z[1] / z_; rx_, ry_ = (-fy, fx) if (-fy * px + fx * py) > 0 else (fy, -fx); M_ = lambda u, v: (C[0] + fx * v + rx_ * u, C[1] + fy * v + ry_ * u); tn = math.atan2(ry_, rx_); F = lambda *L: [M_(u, v) for u, v in L]; f.flat(ring(F((-10.6, 10), (0, 8), (11, 10), (14.4, 21), (11.4, 34 + 3 * o), (0, 38 + 5 * o), (-11.4, 34 + 3 * o), (-14.2, 21))), PIT[0])
    b = p['brow']
    for u, w, s in ((-6.2, 5.2, 1), (5.6, 5.8, -1)):
        if p['eyes'] <= .05: break
        q = M_(u, 21.4); f.eye(q[0], q[1], w, 5.8, HEX, p['eyes'], s * (.08 + .34 * b) * (abs(tn) < 1.1) + tn * .8 * (abs(tn) < .9), PIT[0], look=p['look'], k=1.2)
        if p['eyes'] > .3: z = np.hypot((X - q[0] - p['look'][0] * .8) / .9, (Y - q[1] - p['look'][1]) / 1.8) < 1; f.flat(z, PIT[0])
    if p['eyes'] > .05:                                     # a mouth: the light of what is inside, between threads
        M = ring(F((-7.4, 28.6), (0, 30.4), (7.8, 28), (6, 32 + 3.6 * o), (0, 33.6 + 5 * o), (-5.6, 32 + 3.4 * o))); f.glow(np.where(M, .26 + .30 * o, 0), HEX)
        for u in (-4.4, -1.4, 1.8, 4.8): f.limb(F((u, 28.2), (u + .5 * math.sin(u * 3), 32), (u * .9, 35.4 + 5 * o)), (1.1, .8, 1.), COT, .02, n=12, line=PIT[0])
    for u in (-.70, .70): strand(u, .02)
    for u in (-.88, .88, -1.08, 1.08): strand(u, .10 - .16 * (u > 0), 3.)
    for u, h, t_ in ((-10, 13.6, -3.4), (9.6, 13.4, 3.), (-5.8, 11.6, -2.4), (5.2, 11.4, 1.6), (-.4, 14.4, -.4)): f.limb(F((u * .8, 2), (u, 8), (u + t_ + la * .5, h)), (2.4, 2.3, 1.), COT, .14, n=16, line=COT[0])          # her fringe
    if not p['splat']: arm(*p['a1'], .08, (-11 * s2, 9))
    # the scarf, tied as one ties it to work
    sc = f.form(F((-3, -6), (-9, -1), (-13.4, 7), (-10, 8.4), (-6, 5.6), (0, 7), (6.4, 5.4), (10.6, 8), (13.6, 6.4), (9, -1.4), (3.4, -6)), SCARF, 5, -.08); [f.flat((np.hypot(X - N(u, v)[0], Y - N(u, v)[1]) < 1.15) & sc, SCARF[4]) for u, v in ((-6, .4), (-1.4, 2.8), (3.8, .6), (8.6, 4), (-9.6, 5), (0, -3.4))]
    kn = p['knot']; q = N(11, 4.4); s = 1 if kn > -.5 else -1; f.form([q, (q[0] + 5 + 2 * la * .4, q[1] - 4.4 + kn), (q[0] + 10 + la, q[1] - 2 + kn * 2), (q[0] + 6 + la * .6, q[1] + .8 + kn)], SCARF, 2, .02); f.form([(q[0], q[1]), (q[0] + 6 + la * .7, q[1] + 2.6 + kn), (q[0] + 8 + la * 1.4, q[1] + 8.4 + kn * 2), (q[0] + 2 + la * .4, q[1] + 4.4 + kn)], SCARF, 2, -.08); f.orb(q[0], q[1], 2.5, 2.5, SCARF, .12)
    f.limb([N(-3.4, -6), N(3.4, -6)], (2.2, 2.2), TIN, .08, n=12)
    if p['into'] > .5: pail(True); bail()
    elif by > -30:
        pail(True); bail()
        if p['a2'][1][1] < -20 and abs(p['a2'][1][0] - bx + 7) < 8: h = G(p['a2'][1]); [f.orb(h[0] + 2 + k * 2.3, h[1] + 1 + .5 * k, 1.8, 2.3, COT, -.04 * k, line=COT[0]) for k in range(3)]
    for x, y, r in p['drops']: f.glow(np.where(np.hypot(X - CX - x, (Y - GROUND - y) / 1.2) < r, .95 - .5 * np.hypot(X - CX - x + r * .3, Y - GROUND - y + r * .3) / r, 0) * (~f.solid), HEX)
    low = Y > GROUND + 1; f.solid &= ~low; f.lit &= ~low; f.p = p; return f
def glint(f, x, y, z):                                             # what a floor does when it has just been mopped
    dx, dy = np.abs(X - .5 - round(x)), np.abs(Y - .5 - round(y)); f.glow(np.where((dx < .6) & (dy < z) | (dy < .6) & (dx < z * 1.3), 1.05 - .5 * (dx + dy) / z, 0) * (Y < GROUND + 1), HEX)
def idle(i):
    t, b, l, l2, l3 = sway(i); g = math.sin(math.pi * (t - .33) / .34) ** 2 if .33 < t < .67 else 0; rub = g * math.sin(tau * (t - .33) * 6)          # every now and then it goes over the same tile again
    f = figure(C=(-2 + 1.2 * l - 2.4 * g + 2.6 * rub, -53 + .8 * b + 2.4 * g), T=(15 + 2.6 * l2 + 3 * g - 2.6 * rub, -101 + .5 * b + 3 * g), hang=(1.62 + .04 * l2 - .10 * rub, .50 + .02 * b + .05 * g), curl=.7 * l3 + 1.2 * rub, late=l3, knot=.8 * l3, a1=((-27 + .8 * l, -37 + .8 * l2), (-37 + 1.6 * l2 + 3 * g, -27 + 2.2 * l3 + 5 * g)), a2=((18 + .6 * l, -40 + .6 * b), (29, -35)), eyes={20: .5, 21: .1, 22: .6}.get(i, .9), look=(-1.4 + 1.2 * g, .4 + 1.4 * g), jaw=.35 + .12 * b)
    z = {17: 2.4, 18: 4.4, 19: 5.6, 20: 3.}.get(i, 0)
    if z: glint(f, CX - 38, GROUND - 3, z)
    return f
def slop(k, x, y, s=1., n=12, v=60.): return tuple((x + s * (14 + v * k) * math.cos(.25 + j * 2.7 / n) * (.7 + .1 * (j % 4)), min(-1.5, y - (12 + v * k) * math.sin(.25 + j * 2.7 / n) * (.5 + .14 * (j * 3 % 4)) + 60 * k * k), 1.1 + .7 * (j * 2 % 3)) for j in range(n))
AT = steps(BASE, None, dict(C=(3, -50), T=(24, -96.5), hang=(1.74, .52), curl=-.8, late=-1, a1=((-20, -40), (-20, -54)), a2=((21, -39), (29, -35)), brow=.8), dict(C=(10, -43), T=(43, -82), hang=(1.98, .46), curl=-1.6, late=-2, knot=-1, a1=((-11, -50), (-4, -66)), a2=((24, -33), (29, -34)), eyes=.65, brow=1.1, jaw=.1), dict(C=(12, -41), T=(59, -61), hang=(2.24, .42), curl=-2, late=-3, knot=-2, a1=((-8, -56), (4, -71)), a2=((22, -28), (29, -34)), eyes=1., jaw=.8),
    dict(C=(-4, -52), T=(20, -5), hang=(-1.80, .50), long=50, curl=.6, late=5, knot=3, a1=((-26, -62), (-41, -55)), a2=((19, -66), (34, -58)), eyes=1.05, jaw=1.), dict(C=(-52, -18), T=(-5, -38), hang=(3.04, .46), long=57, curl=0, late=0, knot=-3, splat=1., a1=((-78, -42), (-98, -34)), a2=((-54, -40), (-41, -50)), look=(-1.4, 0), brow=1., jaw=.9), dict(C=(-41, -17), T=(7, -34), hang=(3.08, .52), long=58, late=1, knot=-1, a1=((-66, -40), (-86, -28)), a2=((-40, -38), (-25, -44)), jaw=.6, eyes=.9),
    dict(C=(-33, -36), T=(5, -70), hang=(2.05, .44), long=52, splat=0., curl=1.6, late=-2, knot=1, a1=((-54, -36), (-66, -26)), a2=((-14, -24), (-4, -17)), jaw=.35), dict(C=(-19, -53), T=(-13, -104), hang=(1.88, .42), curl=1.2, late=-1, a1=((-42, -42), (-51, -30)), a2=((2, -35), (12, -27)), brow=.8), dict(C=(-4, -54), T=(17, -101), hang=(1.50, .50), curl=-1., late=1, knot=.5, a1=((-29, -38), (-39, -29)), a2=((17, -40), (28, -35)), brow=.6))
def attack(i):
    f = idle(0) if i == 0 else figure(**{**AT[i], **(dict(drops=slop((.25, .55)[i - 5], -96, -6)) if i in (5, 6) else {})})
    if i == 4: o, l = f.solid.copy(), f.lit.copy(); sweep(f, CX + 14, GROUND - 24, 92, 6.0, 3.9, 13, .75, STEELARC); f.lit &= ~(o & ~l)
    if i == 5: f.glow(blast(CX - 104, GROUND - 9, 21, 1., 5, .7) * (~f.solid) * (Y < GROUND + 1), HEX); dust(f, CX - 76, GROUND - 1, 9, 38, 1., 3, GRIME[:4])
    if i == 6: dust(f, CX - 80, GROUND - 2, 9, 46, .7, 3, GRIME[:4])
    return f
CT = steps(BASE, None, dict(C=(0, -51), T=(9, -101), look=(1.8, 1.2), pail=(30, 0, .06), a2=((18, -40), (24, -35)), brow=.2, curl=.6), dict(C=(-5, -63), T=(10, -112), hang=(1.66, .40), pail=(13, 0, -.05), a1=((-29, -52), (-40, -46)), a2=((16, -52), (7, -36)), look=(1, 2), curl=-1), dict(C=(0, -80), T=(9, -130), hang=(1.57, .22), long=48, pail=(1, 0, 0), into=1., a1=((-20, -84), (-31, -94)), a2=((22, -84), (33, -94)), jaw=.9, eyes=1.05, look=(-.4, 2), late=2, knot=3), dict(C=(1, -47), T=(4, -98), hang=(1.57, .14), long=38, a1=((-20, -44), (-29, -56)), a2=((22, -44), (31, -56)), eyes=.5, jaw=.2, late=-2, knot=-3, grime=.8), dict(C=(-2, -46), T=(10, -96), twist=1., a1=((-17, -33), (-14, -21)), a2=((19, -33), (16, -21)), eyes=.12, brow=1.2, grime=.5), dict(C=(4, -48), T=(-9, -97), twist=-1.1, late=2, knot=2, grime=.25), dict(C=(-1, -46), T=(8, -96), twist=1., late=-2, knot=-1, grime=0.), dict(C=(0, -75), T=(3, -126), hang=(1.57, .62), long=48, twist=0., a1=((-24, -76), (-36, -88)), a2=((25, -76), (37, -88)), eyes=1.1, jaw=.8, brow=.6, late=0, knot=3, look=(-1.4, 0), swill=.6), dict(C=(-7, -48), T=(6, -98), hang=(1.60, .60), long=50, into=0., pail=(21, 0, .05), a1=((-31, -36), (-43, -34)), a2=((12, -36), (15, -34)), eyes=.9, jaw=.4, knot=-2, swill=1.), dict(C=(-2, -54), T=(16, -102), hang=(1.62, .48), long=52, pail=(33, 0, 0), a1=((-27, -38), (-37, -29)), a2=((17, -41), (26, -35)), grime=.55, knot=.5), None)
def cast(i):
    if i in (0, 11): return idle(0)
    dr = {4: slop(.32, 0, -24, 1, 14, 74), 5: slop(.55, 0, -24, 1, 14, 74), 6: slop(.30, 2, -26, 1, 12, 66), 7: slop(.52, 0, -26, 1, 12, 66)}.get(i, ()); f = figure(**{**CT[i], 'drops': dr})
    if i in (4, 5, 6, 7): g = np.clip(1 - np.hypot((X - CX - 1) / 24, (Y - GROUND + 25) / 15), 0, 1); f.glow(g * (.75 if i == 4 else .5) * (~f.solid), HEX)
    for x, y, a, z in ((-28, -60, 8, 5.), (20, -46, 8, 4.), (-8, -34, 8, 3.6), (30, -70, 9, 4.6), (-30, -22, 9, 5.), (8, -26, 9, 3.6), (-20, -50, 7, 3.)):
        if 0 <= i - a < 2: glint(f, CX + x, GROUND + y, z * (1 if i == a else .6))
    return f
HT = steps(BASE, dict(C=(6, -52), T=(38, -91), hang=(2.05, .56), curl=-2, late=-4, knot=-3, a1=((-12, -58), (-26, -66)), a2=((26, -52), (38, -62)), eyes=.2, brow=-.6, jaw=.9, pail=(38, 0, .16)), dict(C=(12, -50), T=(53, -80), hang=(2.18, .60), late=-5, a1=((-8, -60), (-22, -72)), a2=((32, -50), (45, -58)), eyes=.1, pail=(39, 0, .22)), dict(C=(5, -48), T=(18, -97), hang=(1.56, .54), curl=1, late=3, knot=2, a1=((-20, -36), (-29, -23)), a2=((25, -38), (31, -34)), eyes=.5, jaw=.5, brow=.4, pail=(37, 0, -.10)), dict(C=(3, -52), T=(6, -103), hang=(1.74, .50), curl=-1, late=-2, knot=-1, a1=((-24, -42), (-36, -38)), a2=((22, -41), (30, -35)), eyes=.85, jaw=.2, brow=1.1, pail=(36, 0, .04)), dict(C=(0, -53), T=(19, -100), hang=(1.56, .50), curl=.6, late=1, knot=1, pail=(36, 0, 0), brow=.9), dict(C=(-1.5, -53), T=(13.5, -101.5), hang=(1.64, .50), curl=0, late=0, knot=0, a1=BASE['a1'], a2=BASE['a2'], brow=.7, eyes=.9, jaw=.35), None)
def hurt(i): return idle(0) if i == 6 else figure(**HT[i])
DT = steps(BASE, dict(HT[0]), dict(HT[1]), dict(C=(8, -56), T=(12, -107), hang=(1.57, .56), curl=0, late=1, knot=3, a1=((-20, -62), (-28, -77)), a2=((33, -62), (42, -77)), eyes=1.15, jaw=1.1, brow=-.5, look=(0, -1.6), pail=(37, 0, 0)), dict(C=(7, -59), T=(6, -110), hang=(1.57, .48), late=-2, a1=((-21, -66), (-30, -82)), a2=((32, -66), (42, -82)), jaw=1.3), dict(C=(8, -47), T=(14, -98), hang=(1.57, .66), long=52, limp=.5, late=2, knot=-1, a1=((-18, -36), (-26, -22)), a2=((31, -36), (31, -22)), eyes=.55, jaw=.5, brow=-.8, look=(0, 1)), dict(C=(8, -29), T=(12, -80), hang=(1.57, .92), limp=1., a1=((-14, -20), (-26, -8)), a2=((30, -18), (33, -8)), eyes=.15, jaw=.1), dict(C=(7, -17), T=(28, -63), hang=(1.57, 1.15), limp=1.6, late=-1, a1=((-12, -10), (-28, -4)), a2=((26, -9), (38, -4)), eyes=0., jaw=0., pail=(38, 0, .10)), dict(C=(5, -11), T=(47, -40), hang=(2.0, 1.0), limp=2., pail=(45, 0, .55)), dict(C=(3, -8), T=(54, -6), hang=(2.75, .62), limp=1.4, a1=((-20, -8), (-38, -3)), a2=((-4, -4), (-16, -3)), knot=1, pail=(55, -9, 1.36), swill=0.), dict(C=(3, -8), T=(53, -9), pail=(58, -11, 1.58), knot=0), dict(T=(54, -5), pail=(58, -11, 1.54)))
def spirit(f, x, y, k, h):                                         # what was wearing her: it leaves without having finished the corridor
    yy = (Y - y) / 1.25; d = np.hypot(X - x, yy); tail = np.abs(X - x - 3.4 * np.sin((Y - y) * .22 + k) * np.clip((Y - y) / 16, 0, 1.4)) / np.maximum(.5, 9.5 * (1 - (Y - y) / 27)); m = np.where(Y < y, np.clip(1.1 - d / 10, 0, 1), np.where(Y < y + 26, np.clip(1.1 - tail, 0, 1) * np.clip(1.05 - (Y - y) / 30, 0, 1), 0))
    e = (np.hypot((X - x + 5) / 2.6, (Y - y + 1) / 3.2) < 1) | (np.hypot((X - x - 3) / 2.8, (Y - y + 1) / 3.2) < 1) | (np.hypot((X - x + 1) / 3.4, (Y - y - 6.4) / 2.6) < 1); f.glow(np.where(e, 0, m * h) * ((~f.solid) | (Y < GROUND - 34)), HEX)
def death(i):
    f = figure(**DT[min(i, len(DT) - 1)])
    if 4 <= i <= 14: k = i - 4; spirit(f, CX + 6 - 5 * math.sin(k * .8), GROUND - 34 - 7.4 * k, k, .95 - .055 * k)
    if i in (8, 9): dust(f, CX + 24, GROUND - 1, 9, 42, 1.1 if i == 8 else .6, 6)
    f.gone = {11: .10, 12: .27, 13: .47, 14: .68, 15: .90, 16: 9}.get(i, 0); return f
CLIPS = dict(idle=(idle, 24), attack=(attack, 10), cast=(cast, 12), hurt=(hurt, 7), death=(death, 17)); STRIKES = dict(attack=[5]); VOICE, LIGHT, BITS = 'hag', HEX, COT
