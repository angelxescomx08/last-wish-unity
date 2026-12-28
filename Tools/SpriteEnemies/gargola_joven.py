"""Gárgola Joven: by day she is a statue. By night too, if you leave her alone. She has not learned to keep her tongue in."""
import kit; CANVAS = (264, 150, 156, 132); kit.canvas(*CANVAS)
from kit import *
STONE = ramp('12131f', '2c3048', '4e566e', '7f8aa0', 'b4bfc8', 'e4eae6'); WEB = ramp('1a1430', '352c5c', '584c8c', '8a80b8'); ROOF = ramp('1c1418', '43302e', '6e4e42', 'a07a5e', 'cda884'); MOSS = ramp('10241c', '25502c', '4c8638', '8fc04a'); TONGUE = ramp('4a0e24', 'a8344c', 'ee7a80'); EYE = ramp('5a1a08', 'd05a18', 'ffb040', 'fff4c8'); CLAW = ramp('5a5468', 'a8a4b0', 'ece8e0')
PALETTE = STONE + WEB + ROOF + MOSS + TONGUE + CLAW
#  sp: her back, from the neck to the rump; head: the middle of the head and its turn; p1, p2: near and far paw; k1: near foot; k2: far foot; w1, w2: near and far wing (wrist, tip of each of the three fingers); tail
BASE = dict(sp=((-10., -46.), (2., -50.), (13., -40.), (14., -28.)), head=(-20., -56., 0.), p1=(-15., -13.), p2=(-6., -13.), e1=(-15., -28.), e2=(-2., -27.), k1=(6., -12.), k2=(17., -12.), h1=(20., -28.),
            w1=((13., -74.), (30., -58.), (30., -42.), (22., -30.)), w2=((28., -72.), (44., -60.), (42., -46.), (32., -34.)), tail=((18., -22.), (30., -18.), (37., -24.), (36., -34.), (43., -38.)), jaw=.25, eyes=.85, brow=0., tongue_=.6, stone=0., perch=(0., 0.), ears=0., chips=())
def figure(**kw):
    p = dict(BASE); p.update(kw); f = Fig(); G = lambda q: (CX + q[0], min(GROUND + .5, GROUND + q[1])) + tuple(q[2:]); st = p['stone']; SK = STONE; grain = .22 + .2 * st; dk = -.10 * st
    # the piece of cornice she came with
    ox, oy = p['perch']; R = lambda *L: [(CX + ox + x, GROUND + oy + y) for x, y in L]
    f.slab(R((-24, -6), (-22, .5), (28, .5), (30, -6)), ROOF, .34, .2); f.slab(R((-29, -12), (-29, -6), (35, -6), (35, -12)), ROOF, .66, .35); f.stroke(R((-28, -10.6), (34, -10.6)), ROOF[4], .6); f.stroke(R((-28, -7), (34, -7)), ROOF[1], .7)
    for x in (-19, -9, 1, 11, 21): f.slab(R((x, -6), (x, -2.6), (x + 5, -2.6), (x + 5, -6)), ROOF, .52, .3)
    for x, n in ((-28, 4), (24, 5)):
        for k in range(n): q = R((x + k * 2.2, -11.6 + (k % 2)))[0]; f.orb(q[0], q[1], 1.9, 1.5, MOSS, .1 - .05 * (k % 3), line=MOSS[0])
    def wing(W4, root, lo):                                       # a bat's: arm, wrist and three fingers with the skin between them
        a = G(root); w, t1, t2, t3 = (G(q) for q in W4); mid = lambda u, v, k: ((u[0] + v[0]) / 2 + (a[0] - (u[0] + v[0]) / 2) * k, (u[1] + v[1]) / 2 + (a[1] - (u[1] + v[1]) / 2) * k)
        f.form([a, (w[0], w[1], 1), t1 + (1,), mid(t1, t2, .26), t2 + (1,), mid(t2, t3, .26), t3 + (1,), mid(t3, a, .2)], WEB, 5, lo + .02 + dk, .1)
        for t in (t1, t2, t3): f.limb([w, ((w[0] + t[0]) / 2 + (w[0] - a[0]) * .06, (w[1] + t[1]) / 2 - 1), t], (1.7, 1.3, .6), SK, lo + dk, n=30)
        f.limb([a, ((a[0] + w[0]) / 2 + 2, (a[1] + w[1]) / 2 + 2), w], (3.4, 2.6, 2.), SK, lo + .05 + dk, n=30); f.slab([(w[0] - 1.6, w[1] + 1), (w[0] + 1.6, w[1] + 1), (w[0] - 1.4, w[1] - 5)], CLAW, .7)
    def paw(q, lo, n=3):
        x, y = G(q); f.form([(x - 6, y - 1), (x - 4, y - 4.6), (x + 2, y - 4.6), (x + 4, y - .6), (x - 1, y + .8)], SK, 3, lo + dk)
        for k in range(n): f.slab([(x - 6 + k * 2.8, y - 2), (x - 3.8 + k * 2.8, y - 2), (x - 6 + k * 2.8, y + 2)], CLAW, .8)
    S = [G(q) for q in p['sp']]; wing(p['w2'], (p['sp'][1][0] + 3, p['sp'][1][1] + 2), -.14)
    T = [G(q) for q in p['tail']]; f.limb(T, (4.4, 3.2, 2.4, 1.8, 1.4), SK, -.05 + dk, n=60); e, e0 = T[-1], curve(T, .92); a = math.atan2(e[1] - e0[1], e[0] - e0[0]); f.form([(e[0] + math.cos(a + u) * v, e[1] + math.sin(a + u) * v) + z for u, v, z in ((0, 8, (1,)), (1.5, 4.6, (1,)), (3.14, 1, ()), (-1.5, 4.6, (1,)))], SK, 2, .05 + dk)
    # far arm and far leg
    a = G((p['sp'][0][0] + 7, p['sp'][0][1] + 5)); f.limb([a, G(p['e2']), G((p['p2'][0], p['p2'][1] - 3))], (4.4, 3.4, 2.8), SK, -.2 + dk, n=30); paw(p['p2'], -.18)
    h2 = (p['h1'][0] + 5, p['h1'][1] + 2); f.limb([G((p['sp'][3][0], p['sp'][3][1])), G(h2), G((p['k2'][0] + 2, p['k2'][1] - 3))], (7, 4.6, 3.2), SK, -.2 + dk, n=30); paw(p['k2'], -.18)
    # back, belly and thigh: one crouched body
    f.limb(S, (8.6, 11., 11.6, 10.6), SK, .03 + dk, lambda q, d: grain * (noise(X * .34, Y * .34, 9) - .5), n=60)
    for k in (.12, .3, .48, .66, .84): z, z2 = curve(S, k), curve(S, k + .04); a = math.atan2(z2[1] - z[1], z2[0] - z[0]); wd = np.interp(k, (0, .33, .66, 1), (8.6, 11, 11.6, 10.6)) - 1; nx, ny = math.sin(a), -math.cos(a); f.slab([(z[0] + nx * wd - 2.4 * math.cos(a), z[1] + ny * wd - 2.4 * math.sin(a)), (z[0] + nx * (wd + 5) + 1.4 * math.cos(a), z[1] + ny * (wd + 5) + 1.4 * math.sin(a)), (z[0] + nx * wd + 2.4 * math.cos(a), z[1] + ny * wd + 2.4 * math.sin(a))], SK, .66 + dk)
    q = curve(S, .30); f.stroke([(q[0] - 9, q[1] + 4), (q[0] - 5, q[1] + 8), (q[0] + 1, q[1] + 8.6)], SK[1], .8); q = curve(S, .55); f.stroke([(q[0] - 9, q[1] + 3), (q[0] - 5, q[1] + 7), (q[0] + 1, q[1] + 8)], SK[1], .7)
    hp = G((p['sp'][3][0] + .5, p['sp'][3][1] + 1)); kn = G(p['h1']); ft = G((p['k1'][0] + 3, p['k1'][1] - 3)); f.form([(hp[0] - 8, hp[1] - 4), (hp[0] + 1, hp[1] - 9), (kn[0] + 5, kn[1] - 2), (kn[0] + 4, kn[1] + 6), (ft[0] + 5, ft[1] - 1), (ft[0] - 3, ft[1] + 1), (hp[0] - 4, hp[1] + 7)], SK, 7, .08 + dk, grain); f.stroke([(hp[0] - 4, hp[1] + 5), ((hp[0] + kn[0]) / 2, (hp[1] + kn[1]) / 2 + 6), (kn[0] + 1, kn[1] + 5)], SK[1], .7); paw(p['k1'], .06)
    wing(p['w1'], (p['sp'][1][0] - 1, p['sp'][1][1] + 1), .04)
    # near arm
    a = G((p['sp'][0][0] + 1, p['sp'][0][1] + 5)); f.limb([a, G(p['e1']), G((p['p1'][0], p['p1'][1] - 3))], (5.2, 3.8, 3.), SK, .07 + dk, lambda q, d: grain * (noise(X * .34, Y * .34, 9) - .5), n=34); paw(p['p1'], .1)
    # head: too big for her, all of it mouth
    hx_, hy_, r = p['head']; hx_, hy_ = CX + hx_, GROUND + hy_; c, s = math.cos(r), math.sin(r); K = lambda *L: [(hx_ + q[0] * c - q[1] * s, hy_ + q[0] * s + q[1] * c) + tuple(q[2:]) for q in L]; j = p['jaw'] * 6; er = p['ears'] * 5
    f.limb([S[0], ((S[0][0] + hx_) / 2 + 2, (S[0][1] + hy_) / 2 + 2), (hx_ + 5, hy_ + 3)], (7.6, 6.6, 6.6), SK, -.03 + dk, n=20)
    f.form(K((9, -5), (17, -13 + er), (22, -14 + er * 1.6, 1), (19, -5 + er), (11, 2)), SK, 2, -.12 + dk); f.limb(K((6, -8), (11, -17), (18, -21), (21, -28)), (3.2, 2.7, 2., .7), CLAW, -.12, n=30)
    if j > .8: f.form(K((-13, 5), (-15, 9 + j), (-8, 12.6 + j * 1.1), (2, 10 + j * .8), (9, 5)), SK, 4, -.02 + dk); f.flat(ring(K((-12, 4), (-12.6, 8 + j * .8), (-7, 9.6 + j), (1, 7.4 + j * .7), (6, 4))), TONGUE[0])
    tg = p['tongue_']
    if tg > .05: f.form(K((-9, 5 + j * .3), (-13, 8 + j * .7 + 2 * tg), (-14.6, 11 + j * .7 + 6 * tg), (-10.6, 13 + j * .7 + 7 * tg), (-7.4, 9 + j * .7 + 2 * tg), (-3, 6 + j * .4)), TONGUE, 2, .25)
    h = f.form(K((-17, 1), (-15, -6), (-8, -11), (1, -12.6), (9, -9), (13, -2), (12, 5), (5, 8), (-4, 6.4), (-13, 6.6)), SK, 8, .08 + dk, grain)
    f.form(K((-13, 0), (-19, -1), (-21.4, 2.4), (-18, 5.6), (-12, 5)), SK, 3, .12 + dk); q = K((-19, 1.4))[0]; f.flat(np.hypot(X - q[0], Y - q[1]) < .9, SK[0])
    if j > .8: f.teeth(K((-17, 5.6))[0], K((4, 6.8))[0], 6, 2.6 + .25 * j, CLAW, .95); f.teeth(K((-12, 9 + j * .85))[0], K((1, 8.6 + j * .75))[0], 4, -2.6, CLAW, .85)
    else: f.stroke(K((-17, 5), (-8, 4.6), (2, 5.8), (8, 3)), SK[0], .9); f.slab(K((-13, 4.6), (-10.4, 4.6), (-12, 0.6)), CLAW, .9); f.slab(K((-2, 5), (.6, 5.2), (-.8, 1.4)), CLAW, .8)
    ey = p['eyes'] * (1 - st)
    for e, w, sl in ((-9.6, 3.2, .5), (-.6, 3.9, -.42)):
        q = K((e, -3.2))[0]; f.flat((np.hypot((X - q[0]) / (w + .8), (Y - q[1]) / 3.7) < 1) & h, SK[0])
        if ey > .06: f.eye(q[0], q[1], w, 3.2, EYE, ey, sl * (1 + .5 * p['brow']) + r * .8, SK[0], look=(-.9, .3), cut=h); g = (np.abs(X - q[0] + 1.) < .7) & (np.abs(Y - q[1]) < 1.7 * ey); f.flat(g & h, SK[0])
        k = 1 if e < -5 else -1; b = 1.2 * p['brow']; f.form(K((e - 4.6 * k, -8.4), (e + 1 * k, -8 + b * .4), (e + 5 * k, -4.6 + b), (e + 3.6 * k, -3.6 + b), (e - 1 * k, -5.8 + b * .3), (e - 5 * k, -6)), SK, 2, .2 + dk)
    f.form(K((4, -7), (12, -18 + er), (16, -21 + er * 1.6, 1), (15.6, -10 + er), (9, -1)), SK, 3, .1 + dk); f.form(K((7, -7), (12, -14.6 + er), (14, -16 + er * 1.4), (12.6, -8 + er)), WEB, 2, .1); f.limb(K((-3, -10), (-1, -19), (5, -25), (4, -33)), (3.6, 3., 2.2, .7), CLAW, .02, n=34)
    for v in (.25, .42, .58): q = curve(K((-3, -10), (-1, -19), (5, -25), (4, -33)), v); f.stroke([(q[0] - 2.4, q[1] + .4), (q[0] + 2.4, q[1] - .4)], CLAW[0], .5)
    if st > .5:                                                    # all of her is stone now, wings and tongue too
        for a, b in list(zip(WEB, STONE[1:5])) + list(zip(TONGUE, STONE[:3])): f.rgb[f.solid & (f.rgb == np.array(a, np.uint8)).all(-1)] = b
    for x, y, z in p['chips']: f.orb(CX + x, min(GROUND - z * .7, GROUND + y), z, z * .85, SK, .1)
    f.p = p; return f
def idle(i):
    t, b, l, l2, l3 = sway(i)
    return figure(sp=((-10 + .4 * l, -46 - .7 * b), (2, -50 - 1.3 * b), (13, -40 - .7 * b), (14, -28)), head=(-20 + .5 * l, -56 - 1.1 * b, .05 * l2), w1=((13 + 1.4 * l2, -74 - 2 * b), (30 + 2 * l3, -58 - 1.6 * l2), (30 + 2 * l3, -42 - 1.4 * l3), (22 + l3, -30)), w2=((28 + 1.4 * l2, -72 - 2 * b), (44 + 2 * l3, -60 - 1.6 * l2), (42 + 2 * l3, -46 - 1.4 * l3), (32 + l3, -34)),
        tail=((18, -22), (30, -18 + l), (37 + l2, -24 + l2), (36 + 2 * l3, -34 + l3), (43 + 4 * l3, -38 - 2 * l2)), tongue_=.6 + .35 * l2, ears=.35 if i in (6, 7) else 0, eyes={12: .5, 13: .1, 14: .6}.get(i, .85), jaw=.25 + .1 * b)
OPEN = dict(w1=((20., -92.), (52., -98.), (56., -72.), (40., -50.)), w2=((34., -90.), (66., -90.), (66., -66.), (48., -46.)))
AT = steps(BASE, None, dict(sp=((-7, -40), (4, -43), (14, -35), (15, -26)), head=(-17, -48, .1), brow=.6, tongue_=.1, w1=((18, -66), (36, -52), (34, -38), (25, -28)), w2=((32, -64), (48, -54), (45, -41), (34, -31)), ears=.6), dict(sp=((-4, -33), (7, -36), (17, -31), (17, -25)), head=(-13, -39, .16), brow=1., jaw=.1, e1=(-16, -25), e2=(-1, -23), w1=((24, -56), (44, -44), (39, -32), (28, -24)), w2=((37, -55), (54, -46), (48, -35), (36, -27)), tail=((21, -22), (32, -26), (38, -36), (47, -40), (54, -34)), ears=1.),
    dict(OPEN, sp=((-6, -48), (5, -52), (16, -45), (18, -33)), head=(-16, -56, -.1), jaw=.8, eyes=1., h1=(24, -32), p1=(-20, -34), e1=(-10, -34), p2=(-12, -36), e2=(-2, -36), tail=((22, -28), (33, -22), (40, -14), (48, -14), (55, -20))), dict(sp=((-36, -56), (-25, -62), (-13, -60), (-4, -52)), head=(-47, -60, -.05), jaw=1.25, eyes=1.15, p1=(-66, -40), e1=(-50, -46), p2=(-62, -56), e2=(-46, -56), h1=(6, -46), k1=(12, -32), k2=(20, -38), w1=((-8, -100), (28, -102), (30, -78), (12, -62)), w2=((8, -96), (42, -94), (44, -72), (26, -58)), tail=((0, -48), (14, -50), (26, -44), (36, -46), (46, -40)), chips=((-12, -14, 2.2), (16, -20, 1.8))),
    dict(sp=((-46, -40), (-36, -49), (-23, -49), (-13, -42)), head=(-57, -40, .12), jaw=.9, p1=(-78, -10), e1=(-62, -24), p2=(-70, -14), e2=(-55, -26), h1=(-3, -40), k1=(4, -26), k2=(12, -30), w1=((-26, -88), (8, -92), (14, -68), (-4, -52)), w2=((-10, -84), (24, -84), (28, -62), (10, -48)), tail=((-9, -38), (6, -42), (18, -38), (28, -42), (38, -38)), chips=((-20, -22, 2.2), (26, -18, 1.8), (-86, -20, 1.8))), dict(head=(-56, -42, .06), jaw=.6, w1=((-22, -86), (12, -84), (16, -62), (0, -48)), chips=((-26, -10, 2.2), (32, -6, 1.8), (-96, -14, 1.8))),
    dict(OPEN, sp=((-24, -52), (-13, -58), (-1, -52), (4, -41)), head=(-35, -58, -.1), jaw=.3, brow=.3, p1=(-32, -28), e1=(-28, -38), p2=(-22, -30), e2=(-18, -38), h1=(12, -40), k1=(2, -24), k2=(12, -26), w1=((4, -98), (38, -90), (38, -68), (22, -50)), w2=((20, -94), (52, -84), (50, -62), (34, -46)), tail=((8, -36), (22, -30), (32, -22), (40, -26), (48, -20)), chips=((-28, -1, 2.2), (34, -1, 1.8))), dict(BASE, sp=((-11, -42), (1, -46), (13, -38), (15, -27)), head=(-21, -51, .06), w1=((14, -80), (36, -72), (36, -52), (25, -36)), w2=((29, -78), (50, -70), (48, -52), (35, -38)), jaw=.2, ears=.4), dict(sp=((-10, -45), (2, -49), (13, -40), (14, -28)), head=(-20, -55, .02), w1=BASE['w1'], w2=BASE['w2'], ears=0.))
def attack(i):
    f = idle(0) if i == 0 else figure(**AT[i])
    if i == 4: dust(f, CX + 4, GROUND - 12, 6, 24, .8, 3)
    if i in (4, 5): [sweep(f, CX - 52, GROUND - 52 + 5 * k, 44 - 3 * k, 5.0 if i == 4 else 4.4, 3.6 if i == 4 else 2.7, 3.4, 1. if i == 4 else .7, STEELARC) for k in range(3)]
    return f
FOLD = dict(w1=((-2., -72.), (-17., -52.), (-14., -32.), (-2., -20.)), w2=((16., -70.), (26., -50.), (26., -34.), (20., -22.)))
CT = steps(BASE, None, dict(sp=((-9, -44), (3, -47), (13, -38), (14, -27)), head=(-18, -53, .08), jaw=.1, tongue_=.2, brow=.4), dict(sp=((-7, -42), (4, -44), (13, -36), (14, -27)), head=(-15, -50, .2), w1=((14, -80), (26, -66), (22, -50), (14, -36)), tail=((18, -22), (28, -16), (32, -14), (26, -13), (20, -13)), tongue_=0., eyes=.5, stone=.2), dict(FOLD, sp=((-5, -40), (5, -42), (13, -35), (14, -26)), head=(-12, -47, .3), eyes=.2, stone=.6, ears=.8, jaw=0.), dict(stone=1., eyes=0., head=(-11, -46, .34)), dict(stone=1.), dict(stone=1.), dict(stone=1.), dict(stone=.9, eyes=.1), dict(stone=.4, eyes=.7, head=(-13, -48, .24), chips=((-20, -40, 1.6), (18, -60, 1.6))), dict(w1=((14, -80), (30, -68), (28, -50), (20, -34)), w2=((29, -78), (46, -68), (43, -52), (33, -37)), sp=((-10, -46), (2, -50), (13, -40), (14, -28)), head=(-20, -57, -.04), stone=0., eyes=.9, ears=0., tongue_=.8, jaw=.5, tail=BASE['tail'], chips=((-30, -20, 1.6), (30, -36, 1.6))), None)
def cast(i):
    if i in (0, 11): return idle(0)
    f = figure(**CT[i])
    if i == 4: dust(f, CX, GROUND - 13, 9, 32, .9, 4)
    if 4 <= i <= 8: g = (X - CX) * .7 + (Y - GROUND + 40) * .7; q = -40 + 20 * (i - 4); m = f.solid & (np.abs(g - q) < 1.6) & (Y < GROUND - 12); f.flat(m, STONE[5])
    return f
HT = steps(BASE, dict(sp=((-4, -48), (7, -51), (16, -41), (16, -29)), head=(-10, -60, .5), jaw=1.1, eyes=.2, brow=-.8, ears=1., p1=(-24, -36), e1=(-14, -34), w1=((24, -80), (46, -74), (44, -56), (32, -40)), w2=((37, -78), (58, -70), (54, -54), (40, -42)), chips=((-24, -52, 2.), (-30, -64, 1.6)), tongue_=1.), dict(sp=((0, -49), (11, -51), (18, -41), (17, -29)), head=(-5, -62, .7), p1=(-22, -46), e1=(-10, -40), p2=(-10, -34), e2=(0, -36), jaw=1.2, eyes=.1, chips=((-32, -56, 2.), (-42, -60, 1.6))), dict(sp=((-6, -45), (6, -48), (15, -39), (15, -28)), head=(-15, -54, .15), p1=(-17, -13), e1=(-16, -28), p2=BASE['p2'], e2=BASE['e2'], jaw=.4, eyes=.6, w1=((16, -76), (36, -64), (35, -47), (25, -33)), w2=((31, -74), (48, -64), (46, -49), (35, -36)), chips=((-40, -34, 2.), (-52, -32, 1.6))), dict(sp=((-9, -44), (3, -48), (13, -39), (14, -28)), head=(-19, -53, .04), brow=.9, jaw=.2, eyes=.8, ears=.6, chips=((-46, -8, 2.), (-58, -4, 1.6))), dict(sp=BASE['sp'], head=(-20, -55, .02), w1=BASE['w1'], w2=BASE['w2'], ears=.3, brow=.5, tongue_=.3, chips=((-48, -1, 2.), (-60, -1, 1.6)), p1=BASE['p1'], e1=BASE['e1']), dict(brow=.2, ears=.1, tongue_=.5, chips=()), None)
def hurt(i): return idle(0) if i == 6 else figure(**HT[i])
DT = steps(BASE, dict(HT[0]), dict(HT[1]), dict(OPEN, sp=((-6, -48), (5, -51), (15, -41), (15, -29)), head=(-14, -60, .3), jaw=1.3, eyes=1.1, brow=-.8, p1=(-24, -42), e1=(-16, -38), chips=()), dict(w1=((18, -86), (46, -84), (48, -60), (34, -42)), head=(-16, -56, .1), sp=((-8, -46), (4, -49), (14, -40), (15, -28)), jaw=.9, eyes=.8, stone=.25, p1=(-17, -13), e1=(-16, -28)), dict(stone=.55, eyes=.5, jaw=.7, head=(-18, -53, 0.)), dict(stone=.85, eyes=.25), dict(stone=1., eyes=0.), dict(stone=1.), dict(stone=1.))
def crumble(f, k):                                                 # stone again, and this time for good: it cracks and comes down in blocks
    s, rgb = f.solid.copy(), f.rgb.copy(); f.solid[:] = False; f.lit[:] = False; bw = 11; gx, gy = np.floor((X - CX + 200 + 4 * np.floor((Y - GROUND + 200) / bw)) / bw).astype(int), np.floor((Y - GROUND + 200) / bw).astype(int)
    for b in sorted({(int(b), int(a)) for a, b in zip(gx[s], gy[s])}, reverse=True):
        m = s & (gx == b[1]) & (gy == b[0]); ys, xs = np.where(m)
        if not len(ys): continue
        q = ((b[1] * 7 + b[0] * 13) % 10) / 10; base = H - (H - GROUND); fall = max(0, k - .25 * q - .06 * (b[0] % 3)); room = base - ys.max() - (((b[1] * 5 + b[0] * 3) % 5) * 2.2 if k > .6 else 0); dy = int(min(max(0, room), 90 * fall * fall)); dx = int(round((xs.mean() - CX) * .35 * min(1, fall) + (q - .5) * 7 * min(1, fall)))
        yy, xx = ys + dy, xs + dx; g = (yy < H) & (xx >= 0) & (xx < W); e = np.zeros_like(s); e[yy[g], xx[g]] = True; f.solid |= e; f.rgb[yy[g], xx[g]] = rgb[ys[g], xs[g]]
        if k > .05: o = e & ~(np.roll(e, 1, 0) & np.roll(e, -1, 0) & np.roll(e, 1, 1) & np.roll(e, -1, 1)); f.rgb[o] = STONE[0]
def death(i):
    f = figure(**DT[min(i, len(DT) - 1)])
    if i >= 6: crumble(f, (.0, .12, .5, .85, 1.1, 1.2)[min(i - 6, 5)] + .0)
    if i in (8, 9, 10): dust(f, CX, GROUND - 1, 11, 42, 1.3 - .3 * (i - 8), 3)
    f.gone = {11: .10, 12: .27, 13: .47, 14: .68, 15: .90, 16: 9}.get(i, 0); return f
CLIPS = dict(idle=(idle, 24), attack=(attack, 10), cast=(cast, 12), hurt=(hurt, 7), death=(death, 17)); STRIKES = dict(attack=[4]); VOICE, LIGHT, BITS = 'gargoyle', EYE, STONE
