"""Sastre de Pieles: he has been taking your measurements since you came in. Legs, fingers and teeth are needles, the hump is his own pincushion, and the coat is made of the last customers, who also said it was a bit tight."""
import kit; CANVAS = (296, 168, 176, 150); kit.canvas(*CANVAS)
from kit import *
STEEL = ramp('1a2030', '48566c', '8c9cb0', 'c8d6e0', 'ffffff'); PALE = ramp('4a2a3c', '9a6a74', 'd8a8a0', 'f8dcc8'); ROSE = ramp('44162c', '8e3a50', 'd0707a', 'f4a8a0'); TAN = ramp('3a1e1a', '7c4c30', 'b88450', 'e4bc80'); MOLD = ramp('1e2c30', '486258', '84a080', 'c0d0a0'); TOMATO = ramp('3a0818', '901a28', 'dc3a34', 'ff7a58'); TAPE = ramp('6a4410', 'd09a28', 'ffdc58', 'fff6b0'); INKY = ramp('0c0a16', '221c34', '443a5c', '766a90'); LEAF = ramp('163a20', '3c8a40')
THREAD = ramp('7a0a34', 'd81c50', 'ff5a78', 'ffb8b8', 'fff4ee'); PINS = ((92, 200, 232), (255, 220, 88), (255, 255, 255), (150, 224, 120))
PALETTE = STEEL + PALE + ROSE + TAN + MOLD + TOMATO + TAPE + INKY + LEAF + list(PINS)
SKINS = (PALE, ROSE, TAN, MOLD, ROSE, PALE, TAN)
SEED = ((.10, -.5), (.18, .55), (.45, .0), (.52, -.9), (.80, .6), (.92, -.35), (.60, .9))
#  hip, ch: where the coat begins and where the shoulders are; hd: the head and its turn; k1, t1, k2, t2: near and far knee and the point of each needle. e1, sc, op: elbow of the scissors, their pivot with its angle, and how open they are; e2, h2, g2: far elbow, hand and its angle. tp: the loose end of the tape. tails: how the coat flies; pins: how the pins stand; hat: the thimble (lift, turn)
BASE = dict(x=0., hip=(13., -42.), ch=(8., -70.), hd=(-17., -78., 0.), k1=(33., -54.), t1=(28., 0.), k2=(-9., -52.), t2=(-15., 0.), e1=(20., -45.), sc=(-24., -39., .06), op=.42, e2=(-19., -62.), h2=(-39., -58.), g2=3.0, tp=((-46., -46.), (-41., -34.), (-45., -23.)), tails=(0., 0.), pins=1., hat=(0., 0., 0.), eyes=.9, brow=0., jaw=0., loose=(), fly=(), t=0., taut=1., unr=0.)
def figure(**kw):
    p = dict(BASE); p.update(kw); f = Fig(); t = p['t']; G = lambda q: (CX + p['x'] + q[0], min(GROUND + .4, GROUND + q[1])) + tuple(q[2:]); P = lambda *L: [G(q) for q in L]; anyw = np.ones_like(f.solid); hp, ch = p['hip'], p['ch']; tx, ty = p['tails']
    def needle(a, b, w=2.1, lo=0., eye=1):                          # a from the eye, b the point
        L = math.hypot(b[0] - a[0], b[1] - a[1]) or 1; d = ((b[0] - a[0]) / L, (b[1] - a[1]) / L); n = (-d[1], d[0]); f.limb([a, (a[0] + d[0] * L * .5, a[1] + d[1] * L * .5), b], (w, w * .85, .55), STEEL, lo, n=int(18 + L * .8)); f.stroke([(a[0] - n[0] * w * .3 + d[0] * 6, a[1] - n[1] * w * .3 + d[1] * 6), (a[0] + d[0] * L * .7, a[1] + d[1] * L * .7)], STEEL[4 if lo > -.1 else 3], .5)
        if eye: f.stroke([(a[0] + d[0] * 1., a[1] + d[1] * 1.), (a[0] + d[0] * 4.4, a[1] + d[1] * 4.4)], INKY[0], .7)
    def leg(k, tip, lo):                                           # thigh of a cricket in pinstripes, and from the knee down a needle
        h, K_, T_ = G((hp[0] + (2 if lo > -.1 else -3), hp[1] + 1)), G(k), G(tip); L = math.hypot(T_[0] - K_[0], T_[1] - K_[1]) or 1; d = ((T_[0] - K_[0]) / L, (T_[1] - K_[1]) / L); needle((K_[0] - d[0] * 8, K_[1] - d[1] * 8), T_, 2.5, lo + .05)
        m, v, q = f.limb([h, ((h[0] + K_[0]) / 2, (h[1] + K_[1]) / 2 - 1.5), K_], (6.6, 5.4, 3.4), INKY, lo + .10, n=30); s_ = (X - h[0]) * -(K_[1] - h[1]) + (Y - h[1]) * (K_[0] - h[0]); s_ = s_ / (math.hypot(K_[0] - h[0], K_[1] - h[1]) or 1); f.flat(m & (np.abs((s_ + 30) % 3.4 - 1.7) < .5) & (q < .85), INKY[3 if lo > -.1 else 2]); f.limb([(K_[0] - d[0] * .5, K_[1] - d[1] * .5), (K_[0] + d[0] * 3, K_[1] + d[1] * 3)], (3.4, 2.8), TOMATO, lo + .1, n=8)
    def patches(m, lo, R, a, b, wd):                               # leather of several people, sewn with red thread
        A, B = G(a), G(b); ax, ay = B[0] - A[0], B[1] - A[1]; L2 = ax * ax + ay * ay or 1; u = ((X - A[0]) * ax + (Y - A[1]) * ay) / L2; v = ((X - A[0]) * -ay + (Y - A[1]) * ax) / math.sqrt(L2) / wd; D = np.array([np.hypot((u - q[0]) * 1.5, (v - q[1]) * .8) for q in SEED]); o = np.sort(D, 0); k = D.argmin(0); r_ = relief(m, R) + lo; f.part(m, ROSE, r_)
        for i, S in enumerate(SKINS): f.ink(m & (k == i), S, r_ + (.12 * ((np.sin(X * 1.7) * np.sin(Y * 1.9 + X)) > .55) * (S is MOLD) - .20 * (np.hypot((X + 2 * Y) % 7 - 3, (Y - X * .4) % 6 - 3) < 1.4) * (S is TAN)))
        seam = m & ~grow(~m) & (o[1] - o[0] < .055); f.flat(seam, ROSE[0]); f.flat(m & ~grow(~m) & (o[1] - o[0] < .15) & (((X * 1. + Y * 1.3).astype(int) % 4) == 0), THREAD[1] if lo > -.1 else ROSE[0])
    leg(p['k2'], p['t2'], -.14)
    # far arm: it holds the tape against whatever is in front
    def claw(h, a, lo, n=5, sp=.26, l=10.):
        for j in range(n): z = a + (j - (n - 1) / 2) * sp; needle((h[0] + 2 * math.cos(z), h[1] + 2 * math.sin(z)), (h[0] + (l + 2 * (j % 2)) * math.cos(z), h[1] + (l + 2 * (j % 2)) * math.sin(z)), 1.1, lo + .1, 0)
        f.orb(h[0], h[1], 3.2, 3.2, INKY, lo + .1)
    def arm(s0, e, h, lo):
        a, b, d = G(s0), G(e), G(h); f.limb([b, ((b[0] + d[0]) / 2, (b[1] + d[1]) / 2 + .6), d], (3.2, 2.6, 2.4), PALE, lo, n=24); m, v, q = f.limb([a, ((a[0] + b[0]) / 2, (a[1] + b[1]) / 2 - .6), b, (b[0] * .72 + d[0] * .28, b[1] * .72 + d[1] * .28)], (6., 5., 4.4, 4.2), PALE, lo + .06, n=61); f.flat(m & (np.abs((v * 7) % 1 - .5) < .2) & (q < .95), ROSE[2 if lo > -.1 else 1]); f.flat(m & (np.abs((v * 7) % 1 - .5) < .2) & (q < .95) & (q > .6) & (Y > a[1]), ROSE[1 if lo > -.1 else 0]); q = (a[0] * .35 + b[0] * .65, a[1] * .35 + b[1] * .65); f.stroke([(q[0] - 4, q[1] - 1), (q[0] + 4, q[1] + 1)], INKY[0], 1.1, inside=m)
    arm((ch[0] - 8, ch[1] + 4), p['e2'], p['h2'], -.16)
    # tails of the coat, behind
    T = lambda x, y, k: (hp[0] + x + tx * k, hp[1] + y - ty * k); m = ring(P((ch[0] + 8, ch[1] + 8), (hp[0] + 10, hp[1] - 8), T(16, 8, .4), T(24, 24, .9), T(25, 34, 1.) + (1,), T(17, 27, .9), T(12, 20, .6), T(10, 32, .9) + (1,), T(3, 20, .6), T(-4, 4, 0), (ch[0] - 2, ch[1] + 16))); patches(m, -.18, 7, (hp[0] + 18, hp[1] + 30), (ch[0] + 4, ch[1] + 6), 15)
    # hump: a tomato full of pins
    c0 = (ch[0] + 11, ch[1] - 3); C = G(c0)
    for j, (a, l) in enumerate(((-2.5, 21), (-2.1, 25), (-1.75, 22), (-1.4, 27), (-1.05, 23), (-.72, 26), (-.38, 22), (-.04, 24), (.3, 20))):
        l *= p['pins']; a += .05 * math.sin(tau * t + j * 1.7); q = (C[0] + l * math.cos(a), C[1] + l * math.sin(a))
        if j not in p['loose']: f.limb([(C[0] + 9 * math.cos(a), C[1] + 9 * math.sin(a)), q], (.8, .8), STEEL, .1, n=20); f.orb(q[0], q[1], 1.9, 1.9, STEEL, .2); f.flat(np.hypot(X - q[0], Y - q[1]) < 1.6, PINS[j % 4])
    f.orb(C[0], C[1], 14, 12.6, TOMATO, .02); [f.stroke([(C[0] - 3, C[1] - 10), (C[0] - 3 + math.cos(a) * 9, C[1] - 2 + math.sin(a) * 5), (C[0] - 3 + math.cos(a) * 11, C[1] + 7 + 3 * math.sin(a))], TOMATO[0], .8) for a in (.2, 1.5, 2.8)]; f.form([(C[0] - 9, C[1] - 7, 1), (C[0] - 4, C[1] - 9.6), (C[0] - 6, C[1] - 13, 1), (C[0] - 1, C[1] - 11), (C[0] + 3, C[1] - 13, 1), (C[0] + 1, C[1] - 9), (C[0] + 6, C[1] - 6, 1), (C[0] - 1, C[1] - 7)], LEAF, 2, .3)
    # coat: a wasp's waist
    a, b = np.array(hp), np.array(ch); d = (b - a) / (np.hypot(*(b - a)) or 1); n = np.array((d[1], -d[0])); L = np.hypot(*(b - a)); q = lambda u, v: tuple(a + d * L * u + n * v * -1); m = ring(P(q(-.10, -7), q(.10, -6.4), q(.42, -12), q(.76, -16), q(1.05, -14), q(1.22, -4), q(1.16, 6), q(.92, 11), q(.5, 10), q(.15, 6.4), q(-.10, 7))); patches(m, .04, 9, hp, ch, 14)
    f.stroke(P(q(1.1, -11), q(.5, -6.6), q(.02, -4)), ROSE[0], .8); [f.orb(*G(q(z, -9.4 * z - 4)), 1.4, 1.4, STEEL, .3) for z in (.2, .47, .74)]
    f.stroke(P(q(.02, -6.4), q(.0, 0), q(.02, 6.4)), INKY[0], 1.4)
    leg(p['k1'], p['t1'], .04)
    # neck, that comes out like a worm; tape round it
    hx_, hy_, hr = p['hd']; hd = about((0, 0), hr, (hx_, hy_), 1.16); K = lambda *L_: P(*[hd(z) for z in L_]); s0 = q(1.08, -4); f.limb([G(s0), G(((s0[0] + hx_) / 2 + 1, (s0[1] + hy_) / 2 + 3)), K((5, 3))[0]], (4.6, 3.8, 3.6), PALE, -.12, n=24)
    w0, h2 = G((s0[0] - 1, s0[1] + 3)), G(p['h2']); sag = 0 if p['taut'] else 9; mid = ((w0[0] + h2[0]) / 2, (w0[1] + h2[1]) / 2 + 2 + sag); Q = [w0, mid, h2] + P(*p['tp'])
    def ribbon(L_, w=2.):                                          # yellow, with its centimetres
        c = curve(L_, np.linspace(0, 1, 70)); m, v, q_, D = tube(L_, (w, w), 70); f.part(m, TAPE, .62 + .22 * np.sin(v * 9 + 1)); ln = np.concatenate([[0], np.cumsum(np.hypot(*np.diff(c, axis=0).T))]); s_ = np.interp(q_, np.linspace(0, 1, 70), ln); f.flat(m & (s_ % 4 < 1) & (D > .15), INKY[1])
    ribbon(Q)
    f.limb([G((s0[0] + 5, s0[1] - 2)), G((s0[0] - 1, s0[1] + 3)), G((s0[0] - 6, s0[1] - 1))], (2.2, 2.4, 2.2), TAPE, .16, lambda q_, D: -.5 * ((q_ * 6) % 1 < .25), n=20); claw(h2, p['g2'], -.10)
    # head: a face that was cut for somebody longer
    j = p['jaw']; h = f.form(K((-9, -10), (-1, -12), (7, -8), (8, 0), (4, 8 + j), (-3, 14 + 1.4 * j), (-8, 14 + 1.4 * j), (-10, 6 + j), (-12, -2)), PALE, 7, .06)
    f.flat(ring(K((2, -12), (8, -8), (8, 0), (4, 8), (2, 0))) & h & ~grow(~h), ROSE[2]); f.flat(ring(K((4, -10), (8, -6), (8, 0), (5, 6), (4, -1))) & h & ~grow(~h), ROSE[1]); f.stroke(K((2, -12), (2, -1), (4, 8)), ROSE[0], .6); [f.stroke(K((.6, z), (3.6, z + .8)), THREAD[1], .45) for z in (-8, -4, 0, 4)]
    if j > .6: m = ring(K((-10, 6), (-5, 5), (1, 6), (.4, 9 + j), (-5, 11 + 1.3 * j), (-9, 9 + j))); f.flat(m & h, INKY[0])
    else: f.stroke(K((-10, 7.6), (-5, 6.6), (1.4, 8)), INKY[0], .9)
    for k, (a_, b_) in enumerate(((-18, 6.4), (-17.4, 10.4), (-14, 14.2))): u_, v_ = K((-7.4 + k, 7.4 + .4 * j))[0], K((a_, b_ + .5 * j))[0]; f.stroke([u_, v_], STEEL[4], .55, inside=anyw); f.flat(np.hypot(X - v_[0], Y - v_[1]) < 1.4, PINS[k])          # he keeps them between his lips
    for e, w in ((-8, 3.4), (-1.2, 4.1)):
        z = K((e, -2.4))[0]; f.flat((np.hypot((X - z[0]) / (w + .9), (Y - z[1]) / 4.5) < 1) & h, ROSE[1]); f.eye(z[0], z[1], w, 3.5, THREAD, p['eyes'], (.3 if e < -4 else -.3) * (1 + p['brow']), INKY[0], look=(-.8, 0), cut=h)
        if p['eyes'] > .3: f.flat(h & (np.abs(X - z[0] + 1.2) < .6) & (np.abs(Y - z[1]) < 1.6), INKY[0])
    z = K((-2, -3))[0]; f.flat(np.abs(np.hypot(X - z[0], Y - z[1]) - 5.8) < .6, TAPE[2]); f.stroke([(z[0] + 5.4, z[1] + 2), (z[0] + 8, z[1] + 8), (z[0] + 13, z[1] + 11)], TAPE[1], .5, inside=anyw)
    f.form(K((-7, -3), (-13, 2), (-18, 5.4, 1), (-11, 5.6), (-5, 4)), PALE, 2, .16); f.stroke(K((-13, 4.6), (-8, 5.4)), ROSE[1], .6)
    b = p['brow'] * 1.6; f.stroke(K((-11, -7.4 - b * .4), (-7, -6.4 + b)), INKY[0], .9); f.stroke(K((-4.6, -6.4 + b), (2, -8.6 - b * .4)), INKY[0], 1.)
    u_, sd, hz = p['hat']; Hh = about((-1, -11), hz + .14, (sd, -u_)); TH = lambda *L_: K(*[Hh(z_) for z_ in L_]); m = f.form(TH((-8., -9), (-6.8, -17), (-3.6, -20.6), (2.8, -20.6), (5.4, -17), (7., -9), (0, -7.4)), STEEL, 7, .04)
    a_ = K(Hh((0, 0)))[0]; r_ = hr + hz + .14; du, dv = (X - a_[0]) * math.cos(r_) + (Y - a_[1]) * math.sin(r_), -(X - a_[0]) * math.sin(r_) + (Y - a_[1]) * math.cos(r_); f.flat(m & ~grow(~m) & (np.hypot((du + 1.5 * (np.floor(dv / 3) % 2)) % 3 - 1.5, dv % 3 - 1.5) < .75) & (dv < -11.6), STEEL[1]); f.form(TH((-10, -10), (0, -8.6), (9, -10), (9.4, -6.6), (0, -5), (-10.4, -6.6)), STEEL, 2, .16)
    # near arm: the scissors are the hand
    X0, Y0 = G(p['sc'][:2]); a = p['sc'][2]; o = p['op']; arm((ch[0] + 5, ch[1] + 6), p['e1'], (p['sc'][0] + 11 * math.cos(a), p['sc'][1] + 11 * math.sin(a)), .06)
    for sg, lo in ((1, -.10), (-1, .06)):
        z = a + math.pi + sg * o * .62; c, s = math.cos(z), math.sin(z); B = lambda *L_: [(X0 + i * c - k * s * sg, min(GROUND + .4, Y0 + i * s + k * c * sg)) + tuple(q_) for i, k, *q_ in L_]
        q_ = B((-13, 3.4))[0]; f.limb([B((0, 0))[0], B((-6, 1.4))[0], B((-9, 2))[0]], (2., 1.7, 1.6), STEEL, lo - .1, n=12); r1, r2 = np.hypot((X - q_[0]), (Y - q_[1])), 5.2; f.part((r1 < r2) & (r1 > r2 - 2.5), INKY, .75 - .5 * (Y > q_[1]))
        f.form(B((-3, -2.4), (6, -3), (18, -2.6), (31, .8, 1), (18, 2.6), (6, 2.8), (-3, 2.4)), STEEL, 3, lo + .10); f.stroke(B((2, 1.4), (18, 1.4), (28, .8)), STEEL[4], .5)
    f.orb(X0, Y0, 2., 2., TAPE, .1); f.flat((np.abs(X - X0) < 1.4) & (np.abs(Y - Y0) < .6), TAPE[0])
    h = (X0 + 11.4 * math.cos(a), Y0 + 11.4 * math.sin(a)); f.orb(h[0] + 1, h[1], 3.4, 3.4, INKY, .12); [f.stroke([(h[0], h[1] + k), (h[0] - 5.4, h[1] + k * 2.1)], STEEL[4 if k < 0 else 3], .7) for k in (-2, 0, 2)]
    for x, y, a_, k in p['fly']: x, y = CX + x, min(GROUND - 1.6, GROUND + y); f.limb([(x, y), (x + 9 * math.cos(a_), min(GROUND - .4, y + 9 * math.sin(a_)))], (.8, .6), STEEL, .3, n=12); f.flat(np.hypot(X - x, Y - y) < 1.6, PINS[int(k)])
    if p['unr'] > .05:                                             # the thread that held him together
        u_ = p['unr']; a_ = G((hp[0] - 5, hp[1] - 5)); W_ = [a_, (a_[0] - 5, (a_[1] + GROUND) / 2), (a_[0] - 9, GROUND - 1.4)] + [(a_[0] - 9 - 34 * u_ * z + 5 * math.sin(z * 15), GROUND - 1.6 - 3 * abs(math.sin(z * 9))) for z in (.2, .4, .6, .8, 1.)]; f.stroke(W_, THREAD[1], .7, inside=anyw, n=120)
    f.p = p; return f
def body(dx=0., dy=0., cx=0., cy=0., r=0., **kw):                     # the whole of him over the points of his needles: dx, dy the hips; cx, cy what the shoulders lean on top of that
    B = BASE; o = lambda q, k=1.: (q[0] + dx + cx * k, q[1] + dy + cy * k); d = dict(hip=(B['hip'][0] + dx, B['hip'][1] + dy), ch=o(B['ch']), hd=o(B['hd'], 1.5) + (r,), k1=(B['k1'][0] + dx * .6, B['k1'][1] + dy * .75), k2=(B['k2'][0] + dx * .6, B['k2'][1] + dy * .75), e1=o(B['e1']), sc=o(B['sc']) + (B['sc'][2],), e2=o(B['e2'], 1.2), h2=o(B['h2'], 1.2), tp=tuple(o(q, 1.2) for q in B['tp']), t1=B['t1'], t2=B['t2']); d.update(kw); return d
def idle(i):
    t, b, l, l2, l3 = sway(i); st = (0., .6, 2.4, 1.6, .3, 0.)[i % 6]; foot = (0., 2.4, 0., 0., 0., 0.)[i % 6]; m = (i // 6) % 2                       # he goes up and down like the machine, a stitch with each foot
    d = body(.5 * l2, st, -.7 * l2, .3 * b, .035 * l3); d.update(t1=(28, -foot * m * 1.6), t2=(-15, -foot * (1 - m) * 1.6), op={9: .12, 10: .42, 11: .06, 12: .44, 13: .46}.get(i, .42 + .03 * b), sc=(-24 - .4 * l2, -39 + .7 * st + .5 * l, .06 + .03 * l2), tp=((-46 - .4 * l2, -46 + st), (-41 + 1.6 * l2, -34 + st), (-45 + 3.4 * l3, -23 + st)), tails=(1.4 * l3, 1.2 * l3 - st * .6), eyes={18: .4, 19: .08, 20: .5}.get(i, .92), t=t, hat=(max(0, st - 1.6) * 1.2 if st > 2 else 0., 0., .03 * l2)); return figure(**d)
AT = [None, body(4, 5, 1, 1, .06, t=.06, sc=(-14, -34, .1), e1=(27, -40), op=.6, brow=.4, tails=(-1, -1)), body(8, 11, 1, 3, .10, t=.12, sc=(0, -27, -.04), e1=(36, -33), op=.95, h2=(-32, -45), e2=(-13, -46), tp=((-37, -34), (-33, -22), (-37, -12)), brow=.9, eyes=1., tails=(-2, -2), jaw=.4), body(11, 16, 1, 4, .16, t=.18, sc=(8, -21, -.06), e1=(43, -28), op=1.15, h2=(-28, -40), e2=(-9, -40), tp=((-32, -28), (-28, -17), (-31, -8)), brow=1.2, eyes=1.1, tails=(-3, -3), jaw=.8, pins=.9),
    dict(t=.24, x=-26, hip=(10, -52), ch=(-6, -76), hd=(-34, -80, -.06), k1=(32, -50), t1=(46, -12), k2=(-2, -46), t2=(16, -8), e1=(-6, -50), sc=(-48, -60, .22), op=1.25, e2=(-30, -72), h2=(-46, -84), g2=3.6, tp=((-38, -90), (-26, -96), (-14, -98)), taut=0., tails=(10, 14), brow=1.2, eyes=1.1, jaw=2.4, hat=(3., 1.4, .1), pins=1.1), dict(t=.3, x=-36, hip=(6, -42), ch=(-14, -62), hd=(-42, -62, -.10), k1=(28, -52), t1=(36, 0), k2=(-16, -50), t2=(-22, 0), e1=(-14, -36), sc=(-56, -36, .04), op=.02, e2=(-34, -64), h2=(-50, -76), g2=3.7, tp=((-40, -86), (-26, -92), (-10, -90)), taut=0., tails=(12, 12), brow=1.2, eyes=1.1, jaw=2.8, hat=(5., 1., .14), pins=1.15), dict(t=.38, x=-36, hip=(7, -43), ch=(-13, -63), hd=(-40, -64, -.08), k1=(29, -53), t1=(36, 0), k2=(-15, -51), t2=(-22, 0), e1=(-13, -37), sc=(-54, -37, .06), op=.06, e2=(-34, -62), h2=(-51, -68), g2=3.3, tp=((-50, -74), (-42, -70), (-40, -60)), taut=0., tails=(5, 4), brow=.9, eyes=1., jaw=1.2, hat=(0., 0., .02), pins=1.),
    dict(t=.5, x=-24, **body(3, -4, 2, 0, .05, sc=(-24, -46, .2), op=.7, tails=(-3, 0), t1=(32, 0), t2=(-14, -6), k2=(-10, -54))), dict(t=.7, x=-11, **body(1, 2, 0, 0, -.03, op=.25, brow=.2, tails=(-1, 0), t1=(26, -4))), dict(t=.88, x=-3, **body(0, .8, 0, 0, .0, op=.4, tails=(.4, 0)))]
def attack(i):
    f = idle(0) if i == 0 else figure(**AT[i])
    if i in (5, 6):                                                # the cut, and what it leaves hanging
        x, y, k = CX - 116, GROUND - 38, 1. if i == 5 else .5; hot = np.zeros_like(X)
        for sg in (1, -1): u = (X - x) * .82 + (Y - y) * .57 * sg; v = np.abs(-(X - x) * .57 * sg + (Y - y) * .82 + sg * (u / 13) ** 2); hot = np.maximum(hot, np.where(np.abs(u) < 27, np.clip(1.25 - v / (.4 + 3.2 * (1 - (u / 27) ** 2) * k), 0, 1) * (.5 + .5 * k), 0))
        f.glow(hot * (~f.solid), THREAD)
        if i == 5: f.glow(blast(x, y, 13, .95, 3) * (~f.solid) * (hot < .2), THREAD)
        sparks(f, [(x + 25 * math.cos(j * 1.9), y + 20 * math.sin(j * 1.9) + (6 if i == 6 else 0), 1.2 if j % 2 else .8) for j in range(8)], THREAD)
    return f
def sew(j, k): d = body(2, 1.8 * (j % 2), 1, -2, .06); d.update(t=.33 + .08 * j, h2=(-40 + 5 * (j % 2), -84 + 9 * j - 3 * (j % 2)), e2=(-21, -72 + 5 * j), g2=2.9, tp=((-34, -76 + 7 * j), (-31, -62 + 6 * j), (-35, -51 + 6 * j)), taut=0., sc=(-20, -36, -.25), op=.15 + .4 * (j % 2), eyes=1.1, brow=-.5, jaw=.8 * (j % 2), tails=(3 * k, 3 * k), pins=1.12, hat=(2.2 * (j % 2), 0., 0.)); return d
CT = [None, body(1, 2, -2, 1, -.12, t=.08, h2=(-42, -50), op=.2, eyes=.6), body(2, 4, 0, 2, -.16, t=.16, h2=(-36, -46), e2=(-20, -52), op=.08, sc=(-20, -34, -.2), eyes=.45, taut=0.), body(3, -3, 3, -2, .10, t=.25, h2=(-38, -80), e2=(-22, -72), g2=3.4, tp=((-34, -76), (-32, -62), (-36, -51)), taut=0., op=.3, sc=(-20, -40, -.2), eyes=1.1, brow=-.8, jaw=1.), sew(0, 1), sew(1, 0), sew(2, 1), sew(3, 0), sew(4, 1), body(1, -3, 1, 0, .04, t=.76, h2=(-41, -56), op=.7, eyes=1., brow=-.3, jaw=1.4), body(0, 1, 0, 0, .0, t=.88, op=.3), None]
CUT = ((0, -50), (9, -48), (28, -42), (52, 2), (41, 9), (25, -14), (22, 8), (31, 47), (0, 47))
def pattern(f, k, dim=1.):                                         # a coat of light, to measure: yours, or nearly
    x0, y0 = CX + 2, GROUND - 54; hot = np.zeros_like(X); total = sum(math.dist(a, b) for a, b in zip(CUT, CUT[1:])); s0 = 0.; tip = None
    for a, b in zip(CUT, CUT[1:]):
        L = math.dist(a, b)
        for sg in (1, -1):
            ax, ay, bx, by = x0 + sg * a[0], y0 + a[1], x0 + sg * b[0], y0 + b[1]; u = ((X - ax) * (bx - ax) + (Y - ay) * (by - ay)) / L; v = np.abs((X - ax) * (by - ay) - (Y - ay) * (bx - ax)) / L; g = (u > 0) & (u < min(L, k * total - s0)); hot = np.maximum(hot, np.where(g & (v < 1.) & ((u + s0) % 7 < 4.4), .82, np.where(g & (v < .6), .26, 0)) * dim)
            if s0 <= k * total < s0 + L: z = (k * total - s0) / L; tip = (tip or []) + [(ax + (bx - ax) * z, ay + (by - ay) * z, 1.4)]
        s0 += L
    f.glow(hot * (~f.solid) * (Y < GROUND), THREAD); sparks(f, tip or [], THREAD)
def cast(i):
    if i in (0, 11): return idle(0)
    f = figure(**CT[i])
    if 4 <= i <= 8: pattern(f, {4: .22, 5: .52, 6: .80, 7: 1.01, 8: 1.01}[i], .55 if i == 8 else 1.)
    return f
def shot(k): return tuple((x + (dx * k), y - 30 * k + 34 * k * k, a + 2.6 * k if y - 30 * k + 34 * k * k < -2 else (0. if n % 2 else 3.1), n) for n, (x, y, dx, a) in enumerate(((28, -92, -22, -1.2), (40, -90, 7, -.8), (46, -80, 14, -.3), (22, -94, -36, -1.8))))
HT = [dict(t=.1, x=7, loose=(3, 5, 7), fly=shot(.1), **body(5, -3, 7, 0, .36, t2=(-20, -9), k2=(-12, -54), sc=(-12, -56, .7), e1=(18, -46), op=1.1, h2=(-30, -84), e2=(-16, -70), g2=3.9, tp=((-24, -88), (-16, -80), (-18, -68)), taut=0., jaw=3., eyes=.3, brow=-1., hat=(9., -1., -.3), pins=1.2, tails=(-6, 3))), dict(t=.2, x=14, loose=(3, 5, 7), fly=shot(.6), **body(8, -4, 9, 1, .5, t2=(-22, -16), k2=(-10, -56), sc=(-8, -62, .95), e1=(20, -48), op=1.2, h2=(-26, -90), e2=(-12, -72), g2=4.1, tp=((-20, -92), (-10, -84), (-10, -72)), taut=0., jaw=3.4, eyes=.15, brow=-1., hat=(14., -2., -.55), pins=1.25, tails=(-9, 5))), dict(t=.35, x=13, loose=(3, 5, 7), fly=shot(1.2), **body(3, 4, 3, 2, .12, sc=(-20, -40, .2), op=.8, h2=(-36, -64), taut=0., jaw=1.4, eyes=.6, hat=(8., 0., -.1), tails=(4, -2))), dict(t=.5, x=9, loose=(3, 5, 7), fly=shot(1.8), **body(0, 7, -3, 2, -.08, op=.5, jaw=.4, eyes=.8, brow=.8, hat=(0., 0., .12), tails=(3, -2))), dict(t=.65, x=5, loose=(3, 7), **body(0, 3, -1, 1, .02, op=.2, eyes=.85, brow=.8, tails=(-1, 0), t1=(28, -4))), dict(t=.85, x=1, loose=(3,), **body(0, 1, 0, 0, 0., op=.45, brow=.3)), None]
def hurt(i): return idle(0) if i == 6 else figure(**HT[i])
FLAT = dict(x=6, hip=(16, -9), ch=(4, -13), hd=(-24, -12, -.34), k1=(38, -7), t1=(72, -1.5), k2=(-6, -5), t2=(-42, -1.2), e1=(12, -4), sc=(-17, -3.4, .04), op=.12, e2=(-18, -8), h2=(-30, -3), g2=3.1, tp=((-40, -2), (-50, -5), (-60, -2)), taut=0., tails=(6, 14), eyes=0., jaw=2.)
DT = [HT[0], HT[1], dict(t=.3, x=11, unr=.25, loose=(3, 5, 7), fly=shot(1.2), **body(2, 1, 0, 2, -.16, op=.5, taut=0., h2=(-30, -58), jaw=1., eyes=1., brow=-1., hat=(0., 0., -.1))), dict(t=.38, x=10, unr=.6, loose=(3, 5, 7), fly=shot(1.8), **body(1, 6, -2, 3, -.24, op=.7, taut=0., h2=(-26, -44), e2=(-16, -52), tp=((-30, -34), (-27, -22), (-30, -12)), sc=(-20, -30, -.3), jaw=1.4, eyes=.9, brow=-1.2, k1=(38, -50), t1=(34, 0), k2=(-15, -48), t2=(-22, 0))), dict(t=.45, x=8, unr=.9, loose=(3, 5, 7), hip=(13, -30), ch=(6, -54), hd=(-18, -56, -.2), k1=(42, -40), t1=(48, 0), k2=(-22, -38), t2=(-34, 0), e1=(20, -32), sc=(-22, -22, -.35), op=.8, e2=(-14, -40), h2=(-24, -30), g2=2.4, tp=((-28, -20), (-24, -10), (-32, -3)), taut=0., jaw=2., eyes=.7, brow=-1., tails=(2, 2), hat=(2., 0., .1), fly=shot(2.4)), dict(t=.52, x=7, unr=1., loose=(3, 5, 7), hip=(14, -18), ch=(6, -38), hd=(-19, -36, -.24), k1=(44, -24), t1=(62, 0), k2=(-22, -22), t2=(-44, 0), e1=(20, -20), sc=(-26, -12, -.3), op=.7, e2=(-14, -26), h2=(-26, -16), g2=2.8, tp=((-32, -8), (-36, -3), (-46, -2)), taut=0., jaw=2.4, eyes=.45, brow=-1., tails=(4, 5), hat=(6., -3., -.3), fly=shot(2.4)),
    dict(FLAT, t=.6, unr=1., loose=(3, 5, 7), hip=(15, -12), ch=(5, -24), hd=(-22, -20, -.3), eyes=.2, hat=(4., -13., -1.1), sc=(-20, -5, .1), tails=(5, 10), fly=shot(2.4)), dict(FLAT, t=.68, unr=1., loose=(3, 5, 7), hat=(-3., -27., -2.4), pins=.95, fly=shot(2.4)), dict(FLAT, t=.76, unr=1., loose=(3, 5, 7), hat=(-1., -34., -3.4), pins=.9, fly=shot(2.4)), dict(FLAT, t=.84, unr=1., loose=(3, 5, 7), hat=(0., -38., -4.3), pins=.9, fly=shot(2.4)), dict(FLAT, t=.92, unr=1., loose=(3, 5, 7), hat=(0., -39., -4.5), pins=.9, fly=shot(2.4))]
def death(i):
    f = figure(**DT[min(i, len(DT) - 1)])
    if i in (6, 7): dust(f, CX + 8, GROUND - 1, 9, 36, .9 if i == 6 else .5, 5)
    f.gone = {11: .10, 12: .27, 13: .47, 14: .68, 15: .90, 16: 9}.get(i, 0); return f
CLIPS = dict(idle=(idle, 24), attack=(attack, 10), cast=(cast, 12), hurt=(hurt, 7), death=(death, 17)); STRIKES = dict(attack=[5]); VOICE, LIGHT, BITS = 'mannequin', THREAD, STEEL
