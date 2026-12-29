"""Metrónomo Tirano: the weight of the pendulum has put on a general's hat, and everything that is not on the beat is treason."""
import kit; CANVAS = (296, 196, 172, 176); kit.canvas(*CANVAS)
from kit import *
LACQ = ramp('04120f', '0b3029', '135647', '238a68', '62c494', 'c8f4cc'); GOLD = ramp('3c1a0e', '86501a', 'cc922a', 'f6d468', 'fffad0'); IVORY = ramp('6e5a56', 'bcaa90', 'ece0bc', 'fffdf0'); FELT = ramp('0a0a1c', '1a1c3c', '34386a', '6066a0'); CRIM = ramp('3e0716', '8e1828', 'd43c38', 'ff8c70'); STEEL = ramp('1c1e2c', '565c74', 'a4adbe', 'f0f4f6'); BOOT = ramp('08070e', '1b1926', '403c54', '9a98b8'); PIT = ramp('07050c', '1c0d18'); MINT = ramp('0a5a48', '20b888', '90f6be', 'f6fff2')
PALETTE = LACQ + GOLD + IVORY + FELT + CRIM + STEEL + BOOT + PIT
#  a: where the pendulum is (0: up; less: towards her); cv: how the rod bends behind it; long: how far the head is up the rod; mo: how the moustache lags; jaw; lid: the cover of the case; key: the turn of its key; b1, b2: near and far boot (x, y, turn); hat: (x, y, turn) from its head; coil: the mainspring, once it is out
BASE = dict(x=0., y=0., lean=0., sq=1., wide=1., a=0., cv=0., long=51., mo=0., jaw=.45, eyes=.92, brow=.7, look=(-1.5, .4), lid=0., key=0., b1=(-9., 0., 0.), b2=(12., 0., 0.), hat=(0., 0., 0.), coil=0., med=0.)
def figure(**kw):
    p = dict(BASE); p.update(kw); f = Fig(); at = bend(p['x'], p['y'], p['lean'], p['sq'], p['wide'], tall=64); P = lambda *L: [at(q) for q in L]
    # riding boots under white breeches: what it stamps with
    def boot(d, x0, lo):
        ax, ay, c, s = CX + d[0], min(GROUND, GROUND + d[1]) - 6, math.cos(d[2]), math.sin(d[2]); h = at((x0, -15)); F = lambda *L: [(ax + u * c - v * s, ay + u * s + v * c) + tuple(e) for u, v, *e in L]; t = F((.5, -8))[0]
        f.limb([(h[0], h[1] - 3), ((h[0] + t[0]) / 2 + 1, (h[1] + t[1]) / 2), t], (6., 5.4, 4.6), IVORY, lo - .05, n=20)
        f.form(F((-4.6, -10.4, 1), (6, -10.4, 1), (5.2, -3), (6, 2.6), (6, 6, 1), (-11, 6, 1), (-12, 2.6), (-8.6, .2), (-4.4, -2)), BOOT, 4, .06 + lo); f.stroke(F((-9, 1.4), (-6, .4)), BOOT[3], .8); f.stroke(F((-2.6, -8), (-2.8, -3)), BOOT[3], .6); f.slab(F((-5.2, -12), (6.6, -12), (6.4, -9), (-5, -9)), GOLD, .66 + lo, .2)
    boot(p['b2'], 11, -.14); boot(p['b1'], -9, .04)
    HW = lambda y: 25.5 + (y + 14) * .375                             # half its width at each height
    # the winding key in its back: nobody else has a copy
    k = p['key']; q = P((29, -34))[0]; f.limb([q, (q[0] + 9, q[1] - .6)], (1.9, 1.7), STEEL, -.05, n=12); w = math.cos(k)
    for s in (1, -1): f.part((np.hypot((X - q[0] - 12) / 4.2, (Y - q[1] + .6 + s * 6.4 * w) / (5.6 * abs(w) + 1.5)) < 1) & ~(np.hypot((X - q[0] - 12) / 1.7, (Y - q[1] + .6 + s * 6.4 * w) / (2.6 * abs(w) + .1)) < 1), GOLD, .62 - .12 * s * w - .05 * (X - q[0] - 12)) if abs(w) > .12 or s > 0 else None
    # what comes out when it is wound too far
    if p['coil'] > .05:
        g = p['coil']; q = P((22, -40))[0]; e = p['mo'] * 1.5; C = curve([(0, 0), (13 * g, -12 * g), (27 * g, -14 * g + e), (38 * g, 0 + 2 * e)], np.linspace(0, 1, 150)); w = np.linspace(0, 7 * tau, 150)
        f.part(tube([(q[0] + c[0] + 2.8 * math.sin(k), q[1] + c[1] - 6.4 * math.cos(k) * (.55 + .45 * g)) for c, k in zip(C, w)], (1.15, 1.15), 420)[0], STEEL, .80 - .06 * (Y - q[1] + 14 * g) * .6)
    # the case: its side, its front, and the plate with the tempos
    D = (8.5, -3.4); S = P((HW(-14), -14), (HW(-52), -52), (HW(-52) + D[0], -52 + D[1]), (HW(-14) + D[0] + 1, -14 + D[1])); f.slab(S, LACQ, .24, .10, .1); f.stroke(P((HW(-20) + 4, -21), (HW(-47) + 4, -49)), LACQ[3], .5)
    f.slab(P((-HW(-52), -52), (HW(-52), -52), (HW(-52) + D[0], -52 + D[1]), (-HW(-52) + D[0], -52 + D[1])), GOLD, .84, .2)
    m = f.slab(P((-HW(-14), -14), (-HW(-52), -52), (HW(-52), -52), (HW(-14), -14)), LACQ, .48, .26, -.10); u = (X - CX - p['x']); f.ink(m & (np.abs(u + (Y - GROUND) * -.345 + 27) < 1.6), LACQ, .80, .3); f.ink(m & (np.abs(u + (Y - GROUND) * -.345 + 23.6) < .7), LACQ, .74, .3)
    W_ = lambda y, e: HW(y) - 6.2 - e; m = f.flat(poly(P((-W_(-21, 0), -20), (-W_(-52, 0), -52), (W_(-52, 0), -52), (W_(-21, 0), -20))), GOLD[1]); m = poly(P((-W_(-21, 1.3), -21.2), (-W_(-52, 1.3), -52), (W_(-52, 1.3), -52), (W_(-21, 1.3), -21.2))); f.ink(m, IVORY, .80 - .012 * (X - CX - p['x']) - .25 * (Y < at((0, -49))[1]) + .12 * (noise(X * .3, Y * .3, 4) - .5), .4)
    for n in range(6):
        y = -26 - 4 * n; e = W_(y, 2.4); f.stroke(P((-e, y), (-e + (4.6 if n % 2 == 0 else 2.6), y)), IVORY[0], .66, m); f.stroke(P((e, y - 2), (e - (4.6 if n % 2 else 2.6), y - 2)), IVORY[0], .66, m)
    for x, y in ((-8.4, -28), (7, -36), (-5.6, -40)): f.flat((np.hypot(X - at((x, y))[0], Y - at((x, y))[1]) < 1.5) & m, CRIM[2])
    piv = at((0, -24)); la = p['a'] + .012 * p['lean']; sa, ca = math.sin(la), math.cos(la); R = p['long']; E = (piv[0] + R * sa, piv[1] - R * ca); M = (piv[0] + R * .5 * sa + p['cv'] * ca, piv[1] - R * .5 * ca + p['cv'] * sa); ang = math.atan2(E[0] - M[0] + .0001, M[1] - E[1]) if p['cv'] else la
    hc, hs = math.cos(ang), math.sin(ang); g_ = .80; H_ = lambda q: (E[0] + g_ * (q[0] * hc - q[1] * hs), E[1] + g_ * (q[0] * hs + q[1] * hc)) + tuple(q[2:]); K = lambda *L: [H_(q) for q in L]
    def pendulum():
        f.orb(piv[0], piv[1], 3.4, 3.4, GOLD, .05); f.limb([piv, ((piv[0] + M[0]) / 2 + p['cv'] * .25 * ca, (piv[1] + M[1]) / 2 + p['cv'] * .25 * sa), M, E], (1.5, 1.5, 1.5), STEEL, .16, n=60); f.orb(piv[0], piv[1], 1.7, 1.7, STEEL, .3)
        # the weight: a head of brass, wider above than below, with ears that are the screw that holds it
        for s in (-1, 1): f.orb(*H_((s * 18.4, -1))[:2], 2.6, 3.4, GOLD, -.08 - .1 * (s > 0), ang)
        m = ring(K((-15.6, -13, 1), (15.6, -13, 1), (18, -9), (17, 2), (14, 13), (10, 15.4), (0, 16.4), (-10, 15.4), (-14, 13), (-17, 2), (-18, -9))); f.part(m, GOLD, relief(m, 8) + .06 + .10 * (noise(X * .3, Y * .3, 6) - .5))
        j = p['jaw']; mo = p['mo']; f.flat(ring(K((-7.6, 7.4), (0, 6.4), (7.6, 7.4), (5.4, 9.4 + 3.4 * j), (0, 10.4 + 4 * j), (-5.4, 9.4 + 3.4 * j))) & m, PIT[0])
        if j > .5: f.form(K((-4, 10.4 + 3 * j), (0, 8.4 + 2.4 * j), (4, 10.4 + 3 * j), (0, 11 + 3.4 * j)), CRIM, 2, .2, cut=m)
        for x in (-5.4, -1.8, 1.8): f.slab(K((x, 6.4), (x + 3.2, 6.4), (x + 3, 9.2), (x + .2, 9.2)), IVORY, .92 - .03 * x)
        b = p['brow']
        for x, n in ((-7.2, 1), (7.4, -1)):
            q = H_((x, -4)); f.flat(np.hypot((X - q[0]) / 5.6, (Y - q[1]) / 5.2) < 1, GOLD[0]); f.eye(q[0], q[1], 4.9, 4.5, MINT, p['eyes'], n * (.22 + .34 * b) + ang * .8, PIT[0], look=p['look']); f.flat((np.hypot(X - q[0] - p['look'][0], Y - q[1] - p['look'][1]) < 1.3) & (p['eyes'] > .35), PIT[0])
            f.form(K((x - 7 * n, -9.6 - 1.6 * b), (x, -9 - .2 * b), (x + 5.6 * n, -6.6 + 2.2 * b), (x + 5 * n, -4.6 + 2 * b), (x - 1 * n, -6.6 + .4 * b), (x - 7 * n, -7.6 - 1.2 * b)), FELT, 2, .12)
        for s in (-1, 1): f.form(K((0, 1.8), (s * 5, 1.6), (s * 11, 4.8 + s * mo), (s * 17, 4 + 2 * s * mo), (s * 21.4, -1.6 + 3.4 * s * mo, 1), (s * 19.4, 6.4 + 2.6 * s * mo), (s * 12.6, 9 + 1.6 * s * mo), (s * 5, 7), (0, 5.4)), FELT, 3, .14 - .08 * (s > 0))
        q = H_((0, 1)); f.orb(q[0], q[1], 2.7, 2.4, GOLD, .16); f.stroke(K((-13, -10.6), (-15, -4)), GOLD[4], .7, m)
    def hat():
        hx_, hy, hr = p['hat']; T = about((0, -14), hr, (hx_, hy)); L = [H_(T(q)) for q in ((-27, -14.6), (-22, -19), (-15, -24), (-6, -30), (1, -32), (8, -29.6), (16, -23), (23, -18), (27, -13.4), (22, -11.8), (12, -13.6), (0, -14.4), (-12, -13.4), (-22, -12.4))]; d = min(0, GROUND - max(q[1] for q in L)); U = lambda *W_: [(lambda z: (z[0], z[1] + d) + tuple(z[2:]))(H_(T(q))) for q in W_]
        f.limb(U((7, -27), (13, -33 - .4 * p['mo']), (22 - 2 * p['mo'], -33), (29 - 5 * p['mo'], -26)), (1.8, 3., 3.1, 1.3), CRIM, .10, lambda t, r: .14 * np.sin(t * 34), n=36)
        m = f.form([(x, y + d) for x, y in L], FELT, 6, .10); f.limb(U((-26, -14.4), (-15, -22.6), (-6, -28.6), (1, -30.6), (8, -28.2), (16, -21.8), (26, -13.2)), (1, 1, 1), GOLD, .16, n=50, line=FELT[0]); f.stroke(U((-22, -13), (-11, -14.2), (0, -15.2), (11, -14.4), (22, -12.6)), GOLD[2], .6, m)
        for r, c in ((3.4, IVORY[2]), (2.4, CRIM[2]), (1.1, GOLD[3])): q = U((1, -22))[0]; f.flat(np.hypot(X - q[0], Y - q[1]) < r, c)
    shut = p['lid']
    if shut > .3: pendulum(); hat()
    if shut > .02:                                                    # the cover, that comes up from below and shuts with a click
        y1 = -18 - 35 * shut; m = f.slab(P((-HW(-17) + 2, -17), (-HW(y1) + 2, y1), (HW(y1) - 2, y1), (HW(-17) - 2, -17)), LACQ, .74, .34, -.1); f.ink(m & (np.abs((X - CX - p['x']) + (Y - GROUND) * -.345 + 21) < 1.4), LACQ, .98, .2); IN = P((-HW(-20) + 6, -20.6), (-HW(y1 + 4) + 6, y1 + 4), (HW(y1 + 4) - 6, y1 + 4), (HW(-20) - 6, -20.6))
        if shut > .3: [f.stroke([IN[n], IN[(n + 1) % 4]], GOLD[2 if n < 2 else 1], .7, m) for n in range(4)]
        if shut > .8: q = at((-4, -27)); f.orb(q[0], q[1], 5, 3.8, GOLD, .14, -.3); f.limb(P((.2, -28), (.4, -35), (.2, -43)), (1.2, 1.2, 1.2), GOLD, .2, n=20); f.limb(P((.6, -42.6), (5, -39), (6.2, -35.4), (4.2, -32)), (1.9, 2., 1.5, .7), GOLD, .16, n=24)
    # mouldings; and on its chest the medals it has given itself
    f.form(P((-HW(-14) - 2.4, -11, 1), (-HW(-14) - 2.4, -15.4, 1), (-HW(-14) - .4, -18.4, 1), (HW(-14) + 6, -18.4, 1), (HW(-14) + 11.4, -17, 1), (HW(-14) + 11.4, -11, 1)), GOLD, 4, .02); f.stroke(P((-HW(-14) - 2, -14.6), (HW(-14) + 11, -14.6)), GOLD[1], .6); f.stroke(P((-HW(-14) - .6, -18.2), (HW(-14) + 5, -18.2)), GOLD[4], .6)
    if shut < .5:
        for n, (x, y, c) in enumerate(((-16.6, -34, CRIM),)): q = at((x, y)); z = p['med'] * 1.5; f.slab([(q[0] - 2, q[1] - 4), (q[0] + 2, q[1] - 4), (q[0] + 2 + z * .4, q[1] + 1), (q[0] - 2 + z * .4, q[1] + 1)], c, .7); f.orb(q[0] + z, q[1] + 3.6, 2.6, 2.6, GOLD, .22)
    # gilt corners, as on the furniture of somebody who gives himself importance
    for s_ in (-1, 1):
        e = lambda y, d: (s_ * (HW(y) - d), y); f.form(P((*e(-51.6, .2), 1), (*e(-51.6, 6.6), 1), e(-47.6, 5), e(-44.6, 3.4), (*e(-40.6, .2), 1)), GOLD, 2, .10 - .12 * (s_ > 0)); f.form(P((*e(-19, .2), 1), (*e(-19, 8.6), 1), e(-23, 5.6), e(-26, 3.6), (*e(-31, .2), 1)), GOLD, 2, .06 - .12 * (s_ > 0))
    if shut <= .3: pendulum(); hat()
    f.p = p; f.E = E; f.piv = piv; return f
def note(f, x, y, k=1., two=False, r=MINT):                          # a note of light: its head leans and its flag trails
    x, y = CX + x, GROUND + y; h = np.hypot(((X - x) + (Y - y) * .3) / 3.4, (Y - y) / 2.3) < 1; h |= (np.abs(X - x - 2.7) < .75) & (Y < y) & (Y > y - 13)
    if two: h |= (np.hypot(((X - x - 10) + (Y - y - 1) * .3) / 3.4, (Y - y - 1) / 2.3) < 1) | ((np.abs(X - x - 12.7) < .75) & (Y < y + 1) & (Y > y - 12)) | ((np.abs(Y - y + 12.4 - (X - x - 2.7) * .1) < 1.5) & (X > x + 2) & (X < x + 13.4))
    else: h |= (np.abs(X - x - 3.4 - (Y - y + 13) * .7) < 1.2) & (Y > y - 13) & (Y < y - 7)
    f.glow(np.where(h & ~f.solid, .85, 0) * k, r)
def arc(f, a0, a1, k=1.):                                            # what the head leaves behind it, never over it
    x, y = f.piv; R = math.hypot(f.E[0] - x, f.E[1] - y); L, l, q = f.light.copy(), f.lit.copy(), f.solid; sweep(f, x, y, R + 13, a0 - math.pi / 2, a1 - math.pi / 2, 24, k, MINT); f.light[q] = L[q]; f.lit[q] = l[q]
def idle(i):
    t, b, l, l2, l3 = sway(i); g = tau * 2 * t; a = .47 * math.sin(g); late = math.cos(g); stop = max(0, abs(math.sin(g)) - .8) * 5     # tock at each end: the whole case notices, and a boot stamps
    return figure(a=a, cv=-3.4 * late, mo=1.15 * math.cos(g), lean=-1.6 * math.sin(g), sq=1 - .018 * stop, wide=1 + .012 * stop, jaw=.25 + .4 * stop, eyes={3: .45, 4: .1, 5: .5}.get(i, .92), brow=.55 + .35 * stop, look=(-1.5, .4), key=t * tau, b1=(-9, -3.4 * max(0, -math.cos(g)) * (i > 11), -.10 * (i > 11) * max(0, -math.cos(g))), b2=(12, 0, 0.), med=-.8 * late)
ZERO = idle(0).p
AT = steps(ZERO, None, dict(a=.45, cv=3, sq=.97, lean=3, mo=-.6, jaw=.2, brow=.9, med=.4), dict(a=.98, cv=8, sq=.93, wide=1.03, lean=8, x=3, mo=-1., jaw=.0, brow=1.1, eyes=.7, med=.8, key=.5, b2=(16, 0, 0.)), dict(a=1.42, cv=11, sq=.96, wide=1.01, lean=12, x=5, mo=-1.2, b1=(-20, -13, .35), b2=(16, 0, 0.), eyes=.6, long=48, med=1.), dict(a=-.35, cv=20, sq=1.06, wide=.97, lean=-9, x=-22, y=8, long=60, mo=1.6, jaw=1.2, eyes=1.1, brow=1.2, med=-1.6, b1=(-44, -9, .2), b2=(0, -5, -.5), key=1.), dict(a=-1.36, cv=9, sq=.90, wide=1.06, lean=-13, x=-36, y=0, long=59, mo=1.8, jaw=1.3, med=-1.2, b1=(-50, 0, 0.), b2=(-20, 0, -.1)), dict(a=-1.30, cv=-5, sq=.94, wide=1.04, lean=-11, long=54, mo=-1., jaw=.6, med=.7), dict(a=-.70, cv=-9, sq=1.0, wide=1., lean=-4, x=-27, long=51, mo=-1.2, jaw=.4, eyes=.92, brow=.8, b1=(-37, 0, 0.), b2=(-14, -6, -.2), med=.6), dict(a=.34, cv=-5, sq=1.01, lean=3, x=-13, mo=-.4, b1=(-22, -8, .15), b2=(0, 0, 0.), med=.3, key=.4), dict(a=.16, cv=3, sq=.98, lean=1, x=-3, mo=.9, b1=(-11, 0, 0.), b2=(10, -3, 0.), brow=.6, med=-.5, key=.1))
def attack(i):
    f = idle(0) if i == 0 else figure(**AT[i])
    if i == 4: arc(f, 1.2, f.p['a'], .85)
    if i == 5: arc(f, .25, f.p['a'], 1.); f.glow(blast(CX - 104, GROUND - 26, 21, 1.15, 5) * ~f.solid, MINT); dust(f, CX - 62, GROUND - 1, 9, 40, 1., 4); note(f, -112, -46, 1.); note(f, -76, -58, .9, True)
    if i == 6: dust(f, CX - 62, GROUND - 2, 8, 46, .6, 4); note(f, -120, -58, .8); note(f, -78, -70, .7, True)
    return f
CT = steps(ZERO, None, dict(a=-.25, cv=2, mo=.6, brow=.3, eyes=.8, lean=1), dict(a=-.10, cv=-1, sq=1.02, mo=-.2, jaw=.7, eyes=.6, hat=(0, -4, -.05)), dict(a=.0, cv=0, sq=.97, long=44, lid=.45, mo=0., jaw=.3, eyes=.5, hat=(0, -2, 0.), lean=0), dict(long=33, lid=1., sq=.90, wide=1.05, hat=(0, 1, 0.), eyes=.35, jaw=0., mo=-.8, b1=(-10, 0, 0.), b2=(13, 0, 0.), key=.8), dict(sq=.97, wide=1.02, long=35, eyes=.5, mo=.7, key=1.6), dict(sq=1.0, wide=1., long=34, eyes=.45, look=(-1.5, .4), mo=.3, lean=1.4, key=2.4), dict(lean=0, look=(1.4, .3), mo=0., key=3.2), dict(lean=-1.4, look=(-1.5, .4), key=4.), dict(long=42, lid=.45, sq=1.03, lean=0, eyes=.8, hat=(0, -2, .05), mo=.7, key=4.7), dict(long=51, lid=0., sq=.99, a=-.18, cv=2, hat=(0, 0, 0.), eyes=.92, brow=.5, mo=.8, key=5.6, jaw=.3), None)
def cast(i):
    if i in (0, 11): return idle(0)
    f = figure(**CT[i]); k = i - 4
    if 4 <= i <= 8:                                                # andante: the bars of a stave that walks round it without hurry
        x0, y0 = CX + f.p['x'], GROUND - 36; an = np.arctan2((Y - y0) * 1.0, X - x0) % tau; d = np.hypot(X - x0, (Y - y0) * .92)
        for n in range(3): f.glow(np.where((np.abs(d - 47 - 5 * n - 1.6 * np.sin(an * 3 + k * .8)) < .7) & (an > math.pi - .75) & (an < math.pi + 1.05) & ~f.solid & (Y < GROUND - 2), .55 - .1 * abs(k - 2), 0), MINT); f.glow(np.where((np.abs(d - 47 - 5 * n - 1.6 * np.sin(an * 3 + k * .8)) < .7) & ((an < .75) | (an > tau - 1.05)) & ~f.solid & (Y < GROUND - 2), .55 - .1 * abs(k - 2), 0), MINT)
        for n, (a0, two) in enumerate(((2.75, False), (3.5, True), (5.75, False), (6.6, False))): a = a0 + .07 * k; note(f, 52 * math.cos(a), -34 + 55 * math.sin(a) + 2 * math.sin(k * 1.3 + n), 1. - .12 * abs(k - 2), two)
    if i == 4: dust(f, CX + 2, GROUND - 1, 8, 40, .8, 5)
    return f
HT = steps(ZERO, dict(x=7, lean=11, a=-.62, cv=-9, sq=.97, eyes=.2, brow=-.5, jaw=1., mo=-1.6, hat=(3, -11, .28), b1=(-6, -9, .45), b2=(20, 0, 0.), key=1.4, med=-1.6), dict(x=11, lean=14, a=-.80, cv=-11, eyes=.14, mo=-1.9, hat=(6, -20, .5), b1=(-2, -14, .6), b2=(24, 0, 0.), key=2.6), dict(x=11, lean=4, a=.40, cv=9, sq=.94, wide=1.03, eyes=.6, brow=.2, mo=1.5, hat=(2, -15, -.2), b1=(1, 0, 0.), b2=(24, 0, 0.), key=3.6, med=1.2, jaw=.6), dict(x=7, lean=-3, a=-.24, cv=-5, sq=.98, wide=1.01, eyes=.85, brow=1.2, mo=-.8, hat=(0, -3, -.12), b1=(-3, 0, 0.), b2=(20, -4, 0.), key=5., med=-.6), dict(x=3, lean=1, a=.14, cv=3, sq=1., wide=1., mo=.5, hat=(0, 0, .05), b1=(-7, -4, .1), b2=(15, 0, 0.), brow=1.), dict(x=1, lean=0, a=-.05, cv=-1, eyes=.92, hat=(0, 0, 0.), b1=(-9, 0, 0.), b2=(12, 0, 0.), brow=.8, med=0., key=6.), None)
def hurt(i): return idle(0) if i == 6 else figure(**HT[i])
DT = steps(ZERO, dict(HT[0]), dict(HT[1]), dict(x=10, lean=-5, a=.95, cv=11, sq=.98, eyes=1.1, brow=-.7, look=(0, 0), jaw=.8, mo=1.8, hat=(-3, -9, -.25), b1=(1, 0, 0.), b2=(24, -3, 0.), key=5., med=1.4), dict(lean=6, a=-1.05, cv=-13, mo=-1.8, hat=(4, -8, .3), key=9., med=-1.6, b1=(1, -4, 0.), b2=(24, 0, 0.)), dict(lean=-7, a=1.20, cv=15, mo=2., hat=(-4, -10, -.3), key=13.5, coil=.3, med=1.8), dict(lean=5, a=-1.25, cv=-15, mo=-2., hat=(-8, -20, .5), key=18., coil=.75, b1=(0, 0, 0.), b2=(25, 0, 0.)), dict(lean=2, a=-1.35, cv=18, sq=.95, mo=1.2, hat=(-16, 4, -.7), key=19., coil=1.05, long=54, eyes=.9, jaw=1.), dict(lean=-2, a=-1.55, cv=24, sq=.90, wide=1.03, mo=1.6, hat=(-20, 30, -.45), coil=.92, long=55, eyes=.7, med=.4), dict(lean=0, a=-1.68, cv=21, sq=.88, mo=.4, hat=(-20, 45, .05), coil=1., eyes=.5, jaw=.6, brow=-1.), dict(a=-1.66, cv=22, coil=.95, eyes=.3, mo=.8), dict(a=-1.67, coil=.97, eyes=.06, mo=.6))
def death(i):
    f = figure(**DT[min(i, len(DT) - 1)])
    if 2 <= i <= 5: arc(f, -f.p['a'] * .9, f.p['a'], .62)
    if i in (6, 7): sparks(f, [(CX + 34 + (n * 13) % 40, GROUND - 40 - (n * 19 + i * 7) % 44, 1.1) for n in range(7)], MINT)
    if i == 8: dust(f, CX - 46, GROUND - 1, 6, 24, .8, 6)
    f.gone = {11: .10, 12: .27, 13: .47, 14: .68, 15: .90, 16: 9}.get(i, 0); return f
CLIPS = dict(idle=(idle, 24), attack=(attack, 10), cast=(cast, 12), hurt=(hurt, 7), death=(death, 17)); STRIKES = dict(attack=[5]); VOICE, LIGHT, BITS = 'clockmaker', MINT, LACQ
