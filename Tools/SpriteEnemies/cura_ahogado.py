"""Párroco Ahogado: he baptises by total immersion and always forgets the second half. His hat is still full of the last one."""
import kit; CANVAS = (284, 168, 158, 148); kit.canvas(*CANVAS)
from kit import *
CLOTH = ramp('06070e', '131a2a', '24324c', '42587c', '7a92b4'); SKIN = ramp('2a2238', '66587a', 'a698b0', 'd8ccd4', 'f8f2ee'); STOLE = ramp('4a240e', '9c641a', 'dca834', 'fae88c'); LINEN = ramp('5a587a', 'b4b6cc', 'f2f2f4'); IRON = ramp('16161f', '444a5c', '848ea0', 'd0d8de'); WATER = ramp('0a1e34', '14506e', '2c94a8', '74d4d4', 'd2faee'); RED = ramp('4a1024', 'a82c44', 'f0686c'); HOLY = ramp('0e4a70', '1f9ec8', '6fe0f0', 'd4fbff', 'ffffff')
PALETTE = CLOTH + SKIN + STOLE + LINEN + IRON + WATER + RED
#  cv: the bow of his back; head, hat; n1, n2: elbow and hand of the arm of the chain, ball: where the sprinkler hangs, slack: how much chain hangs; m1, m2, pail: elbow and hand of the other arm and how its pail tips; gush: what comes out of his mouth; low: how far down he is in his own puddle; holy: the puddle blessed
BASE = dict(x=0., lean=0., cv=5., sq=1., head=(0., 0., 0.), hat=(0., 0., 0.), n1=(24., -52.), n2=(28., -38.), ball=(32., -11.), slack=0., m1=(-20., -50.), m2=(-32., -44.), pail=0., pour=.5, gush=.25, jaw=.2, eyes=1., brow=0., hem=0., low=0., holy=0., drip=1., bless=0, R=44., t=0.)
def figure(**kw):
    p = dict(BASE); p.update(kw); f = Fig(); t = p['t']
    def at(q): h = max(0., -q[1]) / 90; return (CX + p['x'] + q[0] + p['lean'] * h ** 1.4 + p['cv'] * math.sin(min(1., h) * math.pi), GROUND + p['low'] + q[1] * p['sq'] + abs(p['lean']) * .07 * h * h) + tuple(q[2:])
    P = lambda *L: [at(q) for q in L]; hm = p['hem']; floor = GROUND + .6
    def fall(x, y0, y1, w, k=1.):                                # a thread of water that never ends
        if y1 - y0 < 3: return
        y1 = min(y1, GROUND); u = np.clip((Y - y0) / (y1 - y0), 0, 1); xx = X - x - .8 * np.sin(Y * .22 - t * tau * 2) * u; wd = w * (1.15 - .4 * u); gap = np.sin(Y * .75 - t * tau * 3) > 1.05 - 1.5 * np.clip(u - .45, 0, 1) * k; m = (np.abs(xx) < wd) & (Y > y0) & (Y < y1) & ~gap; f.part(m, WATER, np.where(xx < -wd * .15, .95, .66) - .12 * (np.sin(Y * .5 - t * tau * 3) > .5), 0, line=WATER[0])
    # far arm and the holy-water pail, that never empties
    def arm(a_, e_, w_, lo):
        a, e, w = at(a_), at(e_), at(w_); d = math.atan2(w[1] - e[1], w[0] - e[0]); ux, uy = math.cos(d), math.sin(d); n = (-uy, ux) if ux > -.2 else (uy, -ux); n = n if n[1] > -.2 else (-n[0], -n[1])
        f.limb([a, ((a[0] + e[0]) / 2, (a[1] + e[1]) / 2 - 1), e, (w[0] - ux * 5, w[1] - uy * 5)], (5.6, 5., 4.6, 4.4), CLOTH, lo, n=40); m = (w[0] - ux * 5, w[1] - uy * 5)
        f.form([(m[0] + uy * 4.4 + ux, m[1] - ux * 4.4 + uy), (m[0] - ux * 7, m[1] - uy * 7 - 1), (m[0] - ux * 8 + n[0] * 3, m[1] - uy * 8 + 5), (m[0] - ux * 3 + hm * .5, m[1] + 13), (m[0] + ux * 1. + hm * .5, m[1] + 9), (m[0] + ux * 2 + n[0] * 3, m[1] + uy * 2 + 3)], CLOTH, 4, lo + .06); f.stroke([(m[0] + uy * 4 + ux, m[1] - ux * 4 + uy), (m[0] + ux * 2 + n[0] * 3, m[1] + uy * 2 + 3), (m[0] + ux * 1. + hm * .5, m[1] + 8)], RED[1], .7)
        f.limb([m, (w[0] - ux * 1, w[1] - uy * 1)], (2.4, 2.1), SKIN, lo + .06, n=10); f.form([(w[0] - ux * 2 + uy * 2.6, w[1] - uy * 2 - ux * 2.6), (w[0] + ux * 4 + uy * 2.6, w[1] + uy * 4 - ux * 2.6), (w[0] + ux * 5 - uy * 1.4, w[1] + uy * 5 + ux * 1.4), (w[0] + ux * 2 - uy * 3, w[1] + uy * 2 + ux * 3), (w[0] - ux * 2 - uy * 2.4, w[1] - uy * 2 + ux * 2.4)], SKIN, 2.4, lo + .12)
        return w, d
    w = at(p['m2']); a = p['pail']; c, s = math.cos(a), math.sin(a); B = lambda *L: [(w[0] + u * c - v * s, w[1] + u * s + v * c) + tuple(z) for u, v, *z in L]
    if not p['bless']:
        f.stroke(B((-6.4, 9), (-5, 2), (0, .4), (5, 2), (6.4, 9)), IRON[2], .8, np.ones((H, W), bool)); f.form(B((-7, 8.6), (0, 6.8), (7, 8.6), (5.6, 20, 1), (0, 21.4), (-5.6, 20, 1)), STOLE, 5, -.02); f.flat(ring(B((-6.6, 8.6), (0, 7), (6.6, 8.6), (0, 10.2))), WATER[4]); f.stroke(B((-6.2, 13), (0, 14.6), (6.2, 13)), STOLE[0], .6); f.stroke(B((-6., 17), (0, 18.6), (6., 17)), STOLE[3], .5)
        if p['pour'] > 0: z = B((-6.8, 9))[0]; fall(z[0] - .6, z[1] - .4, GROUND, 1.2 + 1.2 * p['pour'])
    arm((-7, -65), p['m1'], p['m2'], -.10)
    if p['bless']: [f.limb([w, (w[0] + u * .6, w[1] - 5), (w[0] + u, w[1] - 10)], (1.6, 1.4, .9), SKIN, .08, n=12) for u in (-2.6, .8)]; f.limb([w, (w[0] + 3.6, w[1] - 2.6), (w[0] + 5, w[1] - 5.6)], (1.5, 1.2, .8), SKIN, .08, n=10)
    else: [f.stroke([(w[0] - 3 + 2 * k, w[1] - 2.2), (w[0] - 3.4 + 2 * k, w[1] + 2)], SKIN[1], .5) for k in range(3)]
    # cassock: long, black, and stuck to the bones; the hem already belongs to the puddle
    f.form(P((-8, -74), (-11, -64), (-9, -50), (-8, -36), (-12 + hm * .3, -18), (-24 + hm * .6, -1, 1), (-13 + hm * .4, -3), (-4, .5), (9, -2), (18 + hm * .5, .6), (34 + hm, -.6, 1), (22 + hm * .5, -13), (13, -30), (11, -46), (14, -60), (10, -72), (0, -77)), CLOTH, 9, -.13, .10, 2)
    for L in (((-6, -46), (-5, -28), (-14 + hm * .4, -3)), ((6, -46), (6, -26), (8, -3)), ((9, -40), (12, -20), (24 + hm * .6, -3)), ((-1, -30), (-3, -16), (-5, -1))): f.stroke(P(*L), CLOTH[0], .95); f.stroke([(x + 1.7, y) for x, y in P(*L)], CLOTH[3], .55)
    for x, y in ((-11, -24), (-16, -10), (11, -26), (19, -11), (24, -6)): q = at((x, y)); f.stroke([q, (q[0] - .6, q[1] + 5)], CLOTH[4], .5)
    for k in range(11): q = at((-3.6 - .10 * k * (k > 6) * 3, -54 + 4.8 * k)); f.flat(np.hypot(X - q[0], Y - q[1]) < 1.15, RED[2 if k % 2 else 1])
    # stole, gold when it was dry
    for sg, x0, x1, x2, yb in ((-1, -6.4, -7.6, -9.4, -25), (1, 3.2, 3., 4., -21)):
        f.form(P((x0 - 2.4, -66), (x1 - 2.6, -48), (x2 - 3.4 + hm * .3, yb, 1), (x2 + 3.2 + hm * .3, yb + 1, 1), (x1 + 2.6, -48), (x0 + 2.4, -66)), STOLE, 3, .0 + .08 * sg, .1, 3); q = at((x2 + hm * .3, yb - 6)); f.flat((np.abs(X - q[0]) < .8) & (np.abs(Y - q[1]) < 3.6) | (np.abs(Y - q[1] + 1) < .8) & (np.abs(X - q[0]) < 2.4), RED[1])
        for j in range(4): z = at((x2 - 2.6 + 1.8 * j + hm * .3, yb + 1)); f.stroke([z, (z[0] + hm * .2, z[1] + 3.4)], STOLE[3 if j % 2 else 1], .5, np.ones((H, W), bool))
    # little cape, and the collar, the only dry-clean thing about him
    f.form(P((-9, -70), (-13, -62), (-12.4, -54), (-5, -51.6), (6, -51.6), (15, -54), (17, -63), (12, -73), (2, -77)), CLOTH, 7, -.05, .1, 4); f.stroke(P((-12, -55), (-5, -52.8), (6, -52.8), (15, -55.4)), RED[1], .8)
    for L in (((-3, -70), (-5, -62), (-6, -54)), ((7, -71), (10, -63), (11, -55))): f.stroke(P(*L), CLOTH[0], .8); f.stroke([(x + 1.4, y) for x, y in P(*L)], CLOTH[4], .45)
    # head, thrust forward on a long neck to look at whoever is next
    o = at((-15 + p['head'][0], -80 + p['head'][1])); r = p['head'][2] + .010 * p['lean']; c, s = math.cos(r) * 1.1, math.sin(r) * 1.1; Q = lambda *L: [(o[0] + u * c - v * s, o[1] + u * s + v * c) + tuple(z) for u, v, *z in L]; j = p['jaw']
    n0 = at((3, -70)); n1 = Q((4, 7))[0]; f.limb([n0, ((n0[0] + n1[0]) / 2 + 1, (n0[1] + n1[1]) / 2 + 1), n1], (5.6, 4.6, 5.), SKIN, -.16, n=20)
    f.form(P((-8, -70.6), (-2, -68.4), (7, -70.6), (8.6, -75.4), (0, -73.6), (-7, -74.6)), LINEN, 2.4, .10)
    # hair that stuck to him the day it happened
    for A in (((7, -5), (11, 2), (10.4, 10), (12, 17)), ((4, -6), (9, 0), (13.4, 5), (15.4, 12))): f.limb(Q(*A), (2., 1.8, 1.3, .5), LINEN, -.06, n=26)
    hd = f.form(Q((-9.6, -8), (2, -9.6), (8.4, -5), (9.6, 3), (6.4, 10 + j), (2, 15 + 4 * j), (-4, 17 + 5 * j), (-9, 14 + 4 * j), (-10.4, 7), (-10.6, 0)), SKIN, 7, .02, .06)
    f.form(Q((7, -2), (11.4, -4), (12, 2), (9, 6), (6.6, 4)), SKIN, 2, .04); f.stroke(Q((8.4, -1), (10.2, -1), (9.4, 2.4)), SKIN[1], .5)
    for u, r_, k in ((-7.4, 3.4, -1), (2.2, 4.8, 1)):              # wet dog's eyes
        q = Q((u, .2))[0]; op = p['eyes']; f.flat((np.hypot((X - q[0]) / (r_ + 1.3), (Y - q[1] - 1) / (r_ + 1.8)) < 1) & hd, SKIN[1]); f.eye(q[0], q[1], r_, r_, HOLY, op, 0, SKIN[0], look=(-.8, .6), cut=hd, k=1.05); (op > .35) and f.flat((np.hypot(X - q[0] + 1., Y - q[1] - .7) < 1.2), SKIN[0])
        lid = (np.hypot((X - q[0]) / (r_ + .7), (Y - q[1]) / (r_ + .7)) < 1) & (Y < q[1] - r_ * (.30 + .5 * (op > 1.05)) + (X - q[0]) * k * (.34 - .7 * p['brow'])) & hd; f.flat(lid, SKIN[3]); f.flat(lid & ~np.roll(lid, -1, 0), SKIN[0]); f.stroke(Q((u - r_, 5.6), (u, 7.2), (u + r_, 5.4)), SKIN[2], .5, hd)
    b = 1.8 * p['brow']; f.stroke(Q((-11.4, -3.6 - b * .3), (-8, -5.8 + b), (-4.4, -5.6 + b)), LINEN[2], .9); f.stroke(Q((-1.4, -5.8 + b), (3, -6), (7.6, -3.4 - b * .3)), LINEN[2], .9)
    f.form(Q((-3.4, 0), (-7.6, 2.4), (-11.8, 6.6), (-13.2, 11.4), (-11, 12.4), (-7.6, 9.6), (-3.2, 8), (-1.6, 4)), SKIN, 3.4, .08); q = Q((-10, 10.8))[0]; f.flat(np.hypot((X - q[0]) / 1.2, (Y - q[1]) / .7) < 1, SKIN[0]); f.flat(np.hypot((X - Q((-11.6, 9))[0][0]) / 1.4, (Y - Q((-11.6, 9))[0][1]) / 1.8) < 1, SKIN[2])
    f.stroke(Q((5, 6.6), (3.4, 9.6), (3.6, 12)), SKIN[1], .55, hd); q = Q((-3.6, 13 + 1.4 * j))[0]; mo = np.hypot((X - q[0]) / (3.6 + .6 * j), (Y - q[1]) / (.9 + 3.6 * j)) < 1; f.flat(grow(mo) & hd, SKIN[1]); f.flat(mo & hd, SKIN[0])
    if p['gush'] > 0: fall(q[0] - 1.6, q[1] + .6, min(GROUND, q[1] + 9 + 100 * max(0, p['gush'] - .3)), .9 + 2.8 * max(0, p['gush'] - .2))
    # near arm, chain and sprinkler
    def chain():
        a, b_ = at(p['n2']), (CX + p['x'] + p['ball'][0], min(GROUND - 6, GROUND + p['ball'][1]) if not p['low'] else GROUND + p['low'] + p['ball'][1]); L = math.hypot(b_[0] - a[0], b_[1] - a[1]); n = max(3, int(L / 3.6)); mid = ((a[0] + b_[0]) / 2, (a[1] + b_[1]) / 2 + p['slack'])
        for k in range(n): u = (k + .6) / n; x = (1 - u) ** 2 * a[0] + 2 * u * (1 - u) * mid[0] + u * u * b_[0]; y = (1 - u) ** 2 * a[1] + 2 * u * (1 - u) * mid[1] + u * u * b_[1]; f.orb(x, y, 1.9 if k % 2 else 1.3, 1.5 if k % 2 else 1.9, IRON, .16)
        f.orb(b_[0], b_[1], 7., 7., IRON, .04); an = np.arctan2(Y - b_[1], X - b_[0]); d = np.hypot(X - b_[0], Y - b_[1]); f.flat((np.abs(Y - b_[1] - .10 * (X - b_[0])) < .9) & (d < 6.6), STOLE[2])
        for u, v in ((-3.2, -3.4), (1, -4), (4, -2.6), (-4, 3), (-.4, 3.8), (3.4, 3)): f.flat(np.hypot(X - b_[0] - u, Y - b_[1] - v) < 1.05, IRON[0]); f.glow(np.where(np.hypot(X - b_[0] - u, Y - b_[1] - v) < .8, .7, 0), HOLY)
        d_ = math.atan2(b_[1] - a[1] , b_[0] - a[0]); f.limb([(a[0] - math.cos(d_) * 8, a[1] - math.sin(d_) * 8), (a[0] + math.cos(d_) * 3, a[1] + math.sin(d_) * 3)], (1.8, 2.), STOLE, .1, n=12); return b_
    f.b = chain(); w, d = arm((9, -66), p['n1'], p['n2'], .08); [f.stroke([(w[0] - 2.4 + 1.9 * k, w[1] - 2.4), (w[0] - 2.8 + 1.9 * k, w[1] + 2)], SKIN[1], .5) for k in range(3)]
    # the hat: round, black, and a font
    c, s = c / 1.1, s / 1.1; o = Q((-1 + p['hat'][0], -7.4 + p['hat'][1]))[0]; o = (o[0], min(o[1], GROUND - 2.4)); r2 = r + p['hat'][2] - .08; c, s = math.cos(r2), math.sin(r2); K = lambda *L: [(o[0] + u * c - v * s, o[1] + u * s + v * c) + tuple(z) for u, v, *z in L]; dr = p['drip']
    if dr > 0:
        for u, L, w_ in ((-24.6, 30, 1.2), (19, 36, 1.7), (24.4, 52, 1.3)): z = K((u, .6))[0]; fall(z[0], z[1], min(GROUND, z[1] + L * dr), w_)
    f.form(K((-26, -.6), (-17, -4.4), (0, -6), (17, -4.4), (26, -.6), (17, 3.4), (0, 4.8), (-17, 3.4)), CLOTH, 5, -.10); e = K((0, -2.2))[0]; U, V = (X - e[0]) * c + (Y - e[1]) * s, -(X - e[0]) * s + (Y - e[1]) * c; m = (U / 22) ** 2 + (V / 2.6) ** 2 < 1; f.ink(m, WATER, .72 + .22 * np.sin(U * .5 - t * tau * 2), 0); f.stroke(K((-25, .4), (-12, 3.8), (4, 4.2), (18, 2.6), (25, .2)), CLOTH[4], .55)
    f.form(K((-11.6, -1.4), (-11.4, -6), (-7.4, -10), (0, -11.4), (7.4, -10), (11.4, -6), (11.6, -1.4), (0, 1)), CLOTH, 5, -.10, .06, 5); f.stroke(K((-11.2, -3.4), (0, -1.4), (11.2, -3.4)), RED[1], 1.1); f.stroke(K((-8, -7.6), (-3, -9.6), (1, -9.8)), CLOTH[4], .7)
    if p['low'] > 0: f.solid &= Y < floor; f.lit &= Y < floor     # what goes under is not seen again
    # the puddle he brings with him
    R = p['R'] + 3 * math.sin(tau * t); x0 = CX + p['x'] + 2; d = np.hypot((X - x0) / R, (Y - GROUND - .2) / 3.4); m = (d < 1) & ~f.solid; f.ink(m, WATER, .34 + .26 * np.sin(d * 12 - t * tau * 3)); f.norim |= m
    if p['holy'] > 0:
        k = p['holy']; hot = np.where(d < 1, (.35 + .5 * (np.sin(d * 12 - t * tau * 3) > .2)) * k, 0)
        for q, (u, L, w_) in enumerate(((-40, 40, 5), (-28, 62, 6), (-15, 84, 6), (0, 94, 7), (15, 88, 6), (29, 66, 6), (41, 44, 5))): L *= k * (1 + .10 * math.sin(t * tau * 3 + q * 1.9)); v_ = (GROUND - Y) / max(1, L); xx = np.abs(X - x0 - u - 1.6 * np.sin(Y * .16 + t * tau * 4 + q)) / (w_ * (1.05 - .75 * np.clip(v_, 0, 1) ** 2)); hot = np.maximum(hot, np.where((v_ > 0) & (v_ < 1) & (xx < 1), (1 - xx ** 2) * (1.05 - .78 * v_) * (.92 + .10 * np.sin(Y * .3 + t * tau * 6 + q)), 0))
        f.glow(np.where(~f.solid | (d < 1) & (Y > GROUND - 1), hot, 0), HOLY)
    f.p = p; f.at = at; return f
def idle(i):
    t, b, l, l2, l3 = sway(i); g = {9: .4, 10: .7, 11: .9, 12: .8, 13: .5}.get(i, 0)     # now and then what he swallowed comes up
    a = .30 * math.sin(tau * t); n2 = (28 + .8 * l, -38 - .8 * b)
    return figure(t=t, lean=-1.4 * l, cv=5 + 1. * l2, sq=1 + .010 * b, head=(-.7 * l2 - 1.4 * g, .5 * l2 + .8 * g, .04 * l2 - .05 * g), hat=(0, 0, .035 * l3), n1=(24 + .5 * l, -52 - .6 * b), n2=n2, ball=(n2[0] + 3 + 27 * math.sin(a), n2[1] + 27 * math.cos(a)), m1=(-20, -50 - .6 * b), m2=(-32 - .5 * l2, -44 - 1. * l2), pail=.10 * l3, pour=.5 + .2 * l3, gush=.25 + .5 * g, jaw=.2 + .7 * g, eyes={12: .5, 13: .15, 14: .7}.get(i, 1.), hem=1.2 * l3)
AT = steps(BASE, None, dict(lean=3, cv=6, head=(0, 1, .03), n1=(28, -56), n2=(37, -47), ball=(58, -30), slack=5, brow=.5, gush=0, jaw=.1, hem=-1), dict(lean=8, cv=7, sq=.99, head=(1, 1, .08), hat=(0, 0, .04), n1=(29, -70), n2=(39, -80), ball=(64, -88), slack=-5, brow=.8, jaw=.4, m1=(-21, -52), m2=(-33, -50), pail=.2, hem=-2), dict(lean=14, cv=8, sq=.97, head=(2, 2, .12), hat=(0, 0, .06), n1=(29, -80), n2=(33, -97), ball=(14, -121), slack=-3, brow=1., jaw=.7, eyes=1.1, m2=(-34, -54), pail=.35, hem=-3),
    dict(x=-15, lean=-10, cv=4, sq=1.02, head=(-1, 0, -.04), hat=(0, -1, -.05), n1=(26, -82), n2=(22, -100), ball=(-32, -116), slack=-7, jaw=1., m1=(-22, -56), m2=(-36, -58), pail=-.4, hem=4), dict(x=-30, lean=-30, cv=9, sq=.90, head=(-3, 4, -.10), hat=(0, 0, -.08), n1=(2, -48), n2=(-24, -47), ball=(-72, -8), slack=-2, jaw=1.1, eyes=1.2, m1=(-19, -42), m2=(-27, -28), pail=.5, pour=0, drip=.7, hem=6), dict(sq=.92, lean=-28, ball=(-73, -6), slack=3, jaw=.6, pail=-.2, pour=.4, hem=1),
    dict(x=-19, lean=-13, cv=8, sq=.96, head=(-1, 2, 0.), hat=(0, 0, 0.), n1=(16, -48), n2=(4, -42), ball=(-40, -6), slack=9, jaw=.3, brow=.4, eyes=1., m1=(-20, -48), m2=(-31, -40), pail=.1, pour=.5, drip=1., hem=-2), dict(x=-8, lean=-4, cv=6, sq=.99, head=(0, 1, .02), n1=(24, -50), n2=(22, -37), ball=(10, -7), slack=7, jaw=.2, brow=.1, m2=(-32, -43), hem=-1), dict(x=-2, lean=0, cv=5, sq=1., head=(0, 0, 0.), n1=(24, -52), n2=(28, -38), ball=(37, -12), slack=0, brow=0., gush=.25, hem=.6))
def splash(f, x, y, k, n=11, R=26, seed=0, up=1.):
    f.smoke([(x + R * k * math.cos(j * 2.4 + seed) * (.5 + .5 * ((j * 7) % 5) / 4), y - R * k * up * abs(math.sin(j * 1.7 + seed)) * (.6 + .5 * ((j * 3) % 4) / 3), (4.4 - 2.8 * k) * (.7 + .6 * ((j * 5) % 4) / 3), 1.1) for j in range(n)], WATER[2:], seed=seed + 3)
def behind(f, fn): was = f.lit.copy(); fn(); f.lit &= was | ~f.solid
def attack(i):
    if i == 0: return idle(0)
    f = figure(**{**AT[i], 't': i / 10})
    if i == 3: behind(f, lambda: sweep(f, CX + 34, GROUND - 92, 38, 6.2, 4.2, 9, .8, HOLY))
    if i == 4: behind(f, lambda: sweep(f, CX - 4, GROUND - 86, 58, 5.4, 3.7, 13, 1., HOLY))
    if i == 5: behind(f, lambda: (sweep(f, CX - 46, GROUND - 62, 74, 4.3, 2.75, 15, .9, HOLY), f.glow(blast(CX - 108, GROUND - 12, 18, 1., 3, .9), HOLY))); splash(f, CX - 102, GROUND - 3, .5, 12, 38, 3)
    if i == 6: behind(f, lambda: [f.glow(tongue(CX - 103 + u, GROUND, L, w, .1 * u, .3) * .95, HOLY) for u, L, w in ((-15, 26, 5), (-6, 44, 6), (4, 50, 6), (14, 30, 5))]); splash(f, CX - 102, GROUND - 3, .9, 14, 40, 3)
    if i == 7: splash(f, CX - 100, GROUND - 1, 1.25, 10, 40, 4, .4)
    return f
RISE = dict(lean=3, cv=2, sq=1.02, head=(0, -1, .06), hat=(0, 0, .04), bless=1, m1=(-27, -57), m2=(-43, -68), n1=(29, -62), n2=(41, -74), ball=(42, -47), jaw=.8, gush=0, drip=.45, brow=-.4)
CT = steps(BASE, None, dict(lean=-3, cv=7, head=(-1, 3, -.10), hat=(0, 0, -.05), m1=(-22, -48), m2=(-36, -44), pail=-.35, pour=1., n2=(28, -37), gush=0, jaw=.1, eyes=.7), dict(lean=-5, cv=8, sq=.97, head=(-2, 5, -.16), hat=(0, 0, -.10), m2=(-37, -40), pail=-1., pour=2., eyes=.5, holy=.16, brow=.2, drip=1.2), dict(lean=-1, cv=5, sq=.99, head=(0, 1, -.02), hat=(0, 0, 0.), m1=(-26, -54), m2=(-41, -54), pail=-.3, pour=0, n1=(27, -57), n2=(36, -54), ball=(40, -27), holy=.45, eyes=1., jaw=.4, drip=.8), dict(RISE, holy=.85, eyes=1.2), dict(holy=1., head=(0, -2, .09), ball=(45, -48), hat=(0, -1, .06)), dict(holy=.94, ball=(40, -47), head=(0, -1, .07)), dict(holy=1., ball=(44, -48), head=(0, -2, .09)), dict(holy=.7, ball=(41, -47), head=(0, -1, .05), jaw=.5), dict(lean=1, cv=4, sq=1., head=(0, 0, .02), hat=(0, 0, 0.), m1=(-24, -53), m2=(-39, -57), n1=(27, -56), n2=(35, -50), ball=(38, -23), holy=.35, eyes=1., jaw=.3, brow=0., drip=.8), dict(lean=0, cv=5, bless=0, m1=(-21, -50), m2=(-33, -45), pail=.1, pour=.4, n1=(25, -53), n2=(29, -40), ball=(33, -13), holy=.08, gush=.2, jaw=.2, drip=1.), None)
def cast(i):
    if i in (0, 11): return idle(0)
    f = figure(**{**CT[i], 't': i / 12, 'R': 44 + (4 if 4 <= i <= 8 else 0)})
    if 4 <= i <= 8: sparks(f, [(CX + 46 * math.cos(j * 2.4 + i * .3), GROUND - 34 - (j * 13 + i * 9) % 70, .9 + .4 * (j % 2)) for j in range(10)], HOLY)
    return f
HT = steps(BASE, dict(x=4, lean=15, cv=-2, sq=.98, head=(3, -1, .20), hat=(1, -6, .22), n1=(30, -64), n2=(42, -70), ball=(64, -56), slack=-4, m1=(-19, -60), m2=(-29, -70), pail=.9, pour=0, gush=.95, jaw=1.1, eyes=1.2, brow=-1., drip=.5, hem=-5), dict(x=8, lean=22, cv=-4, sq=.96, head=(5, 0, .30), hat=(3, -12, .40), n2=(44, -76), ball=(62, -84), m1=(-18, -64), m2=(-25, -78), pail=1.3, gush=.8, drip=.3, hem=-7), dict(x=7, lean=8, cv=2, sq=.97, head=(1, 1, .08), hat=(1, -5, .16), n1=(27, -56), n2=(34, -48), ball=(54, -30), slack=2, m1=(-20, -52), m2=(-32, -52), pail=.4, gush=.55, jaw=.7, eyes=.8, drip=1.3, hem=3), dict(x=4, lean=-2, cv=7, sq=.98, head=(-1, 2, -.06), hat=(0, 0, -.06), n1=(25, -51), n2=(28, -37), ball=(22, -11), slack=2, m2=(-33, -42), pail=-.2, pour=.8, gush=.35, jaw=.3, eyes=1., brow=.8, drip=1.2, hem=3), dict(x=2, lean=-1, cv=5, sq=1., head=(0, 0, 0.), hat=(0, 0, 0.), ball=(36, -12), slack=0, m1=BASE['m1'], m2=BASE['m2'], pail=.1, pour=.5, gush=.25, jaw=.2, drip=1., hem=-1), dict(x=0, lean=0, n1=BASE['n1'], n2=BASE['n2'], ball=(30, -11), brow=.4, pail=0., hem=0.), None)
def hurt(i):
    if i == 6: return idle(0)
    f = figure(**{**HT[i], 't': i / 7})
    if i < 3: splash(f, CX + 8, GROUND - 104, .45 + .35 * i, 9, 24, 2, .8)
    return f
DT = steps(BASE, dict(HT[0]), dict(HT[1]), dict(x=6, lean=2, cv=5, sq=1., head=(0, 3, -.08), hat=(0, -2, .02), n1=(24, -50), n2=(28, -34), ball=(32, -7), slack=0, m1=(-21, -51), m2=(-33, -47), pail=.2, gush=.1, jaw=.4, eyes=1.25, brow=-1., drip=1., hem=0, R=50.), dict(x=5, lean=0, low=9, head=(0, 2, -.05), hat=(0, 0, 0.), n2=(29, -30), ball=(32, -3), jaw=.8, m2=(-34, -54), R=52.), dict(low=24, n1=(22, -48), n2=(27, -26), ball=(31, 1), m1=(-28, -58), m2=(-46, -72), bless=1, jaw=1., gush=0, drip=.7), dict(low=42, n2=(26, -24), ball=(30, 6), m1=(-29, -66), m2=(-47, -86), head=(0, 0, .03), drip=.5), dict(low=60, m1=(-28, -76), m2=(-46, -98), head=(0, -1, .08), eyes=.8, brow=.2, drip=.3), dict(low=78, m1=(-29, -86), m2=(-44, -109), head=(0, -2, .12), eyes=.5, drip=0), dict(low=94, m1=(-34, -94), m2=(-43, -118), hat=(0, 0, .05), R=50.), dict(low=112, m2=(-43, -126), hat=(1, 0, -.04), R=46.), dict(low=140, hat=(1, 0, .06), R=44.), dict(low=140, hat=(1, 0, -.03)), dict(low=140, hat=(1, 0, .03)))
def death(i):
    f = figure(**{**DT[min(i, len(DT) - 1)], 't': i / 12})
    if i == 3: splash(f, CX + 4, GROUND - 1, .8, 12, 48, 3, .25)
    if 7 <= i <= 12:                                               # nobody took him out either
        hot = np.zeros((H, W))
        for j in range(6): u = (i - 7) / 6 + j * .17; u = u % 1; r_ = 2.2 + 1.8 * (j % 3) * .6; d = np.hypot(X - CX - 6 - 20 * math.sin(j * 2.1), Y - GROUND + 6 + 34 * u); hot = np.maximum(hot, np.where((d < r_) & (d > r_ - 1.1), .95 - .5 * u, 0))
        f.glow(np.where(~f.solid, hot, 0), HOLY)
    f.gone = {11: .10, 12: .27, 13: .47, 14: .68, 15: .90, 16: 9}.get(i, 0); return f
CLIPS = dict(idle=(idle, 24), attack=(attack, 10), cast=(cast, 12), hurt=(hurt, 7), death=(death, 17)); STRIKES = dict(attack=[5]); VOICE, LIGHT, BITS = 'ferryman', HOLY, CLOTH
