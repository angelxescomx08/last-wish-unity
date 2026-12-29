"""Mosquito Barón: he sits on the air as if it were an armchair and asks your blood group before he asks your name."""
import kit; CANVAS = (330, 184, 194, 160); kit.canvas(*CANVAS)
from kit import *
COAT = ramp('1d0815', '4e1128', '8e1f3a', 'ca434e', 'f28a72'); GOLD = ramp('46230f', '9c611c', 'dda030', 'ffdc70', 'fffad2'); WIG = ramp('474563', '8a8aac', 'c5c8dc', 'eef0f7', 'ffffff'); CHITIN = ramp('0b0a14', '221d35', '433960', '74648e', 'b0a0c2'); BLUE = ramp('0c1242', '1c36a6', '3f76ea', '8abcff', 'e4f4ff'); WING = ramp('3b3d68', '6e7aaa', 'aabedd', 'def0f8'); EYE = ramp('5a0828', 'd41e4a', 'ff7470', 'ffe8d0')
PALETTE = COAT + GOLD + WIG + CHITIN + BLUE + WING
#  x, y, r: where he hangs, how high and how he is turned; head; nee: how the needle hangs and how long; w: beat of the wings; fill: how much he has drunk; e1, h1, a1: near arm; e2, h2, a2: far arm; k1, f1, s1: near knee, ankle and turn of its shoe; k2, f2, s2: far ones; cup: 1 in the near hand; wig, mono: how far they have jumped
BASE = dict(x=0., y=8., r=0., k=1., head=(0., 0., 0.), nee=(0., 1.), eyes=1., w=0., fill=1., e1=(6., -44.), h1=(-13., -47.), a1=3.0, e2=(-17., -43.), h2=(-34., -47.), a2=3.3, k1=(-17., -34.), f1=(-13., -6.), s1=0., k2=(-24., -39.), f2=(-39., -17.), s2=.35, cup=0, cup2=1, tilt=0., wig=(0., 0., 0.), mono=(0., 0.), tails=0., bits=())
def figure(**kw):
    p = dict(BASE); p.update(kw); f = Fig(); B = about((4, -50), p['r'], (p['x'], -(p['y'] - 4 if p['y'] > 2 else p['y'])), p['k'])
    def at(q): z = B(q); return (CX + z[0], min(GROUND + .4, GROUND + z[1])) + tuple(z[2:])
    P = lambda *L: [at(q) for q in L]; fi = p['fill']
    def wing(root, a, L_, wd, lo):                                 # long, narrow, with its veins; it beats too fast to be seen well
        K = about(root, a); Q = lambda *l: P(*[K((root[0] + u * L_, root[1] + v * wd)) for u, v in l]); m = f.form(Q((0, -.10), (.3, -.52), (.66, -.62), (.94, -.36), (1.02, .06), (.88, .46), (.55, .56), (.2, .24)), WING, 5, lo, .12)
        for l in (((.02, 0), (.4, -.2), (.96, -.1)), ((.25, -.06), (.55, .12), (.86, .34)), ((.3, -.14), (.6, -.36), (.88, -.36)), ((.5, .06), (.6, .3), (.6, .5))): f.stroke(Q(*l), WING[0] if lo < .1 else WING[1], .55, m)
        f.stroke(Q((.05, -.2), (.34, -.5), (.68, -.58), (.93, -.34)), WING[3], .6, m)
    def shoe(q, a, lo):
        K = lambda *L: [(q[0] + u * math.cos(a) - v * math.sin(a), min(GROUND + .3, q[1] + u * math.sin(a) + v * math.cos(a))) + tuple(z) for u, v, *z in L]
        f.form(K((3, -3), (3.6, 1), (3.4, 5.6, 1), (1, 5.6), (.6, 3), (-4, 4), (-11, 4.6), (-14, 1.6), (-10, -.6), (-4, -3)), CHITIN, 2, lo + .06); f.flat(poly(K((3.4, 3), (3.4, 6), (.8, 6), (.6, 3))), COAT[2]); r = K((-4.6, -1.4))[0]; f.flat((np.abs(X - r[0]) < 2) & (np.abs(Y - r[1]) < 1.6), GOLD[3]); f.flat((np.abs(X - r[0]) < .8) & (np.abs(Y - r[1]) < .6), GOLD[1])
    def leg(hip, kn, an, s, lo):                                   # a silk stocking with a very thin gentleman inside
        a, b, c = at(hip), at(kn), at(an); f.limb([a, ((a[0] + b[0]) / 2, (a[1] + b[1]) / 2 - 1.4), b], (4.6, 4., 2.7), COAT, lo, n=26); f.limb([b, ((b[0] + c[0]) / 2 + 1.6, (b[1] + c[1]) / 2), c], (2.6, 2.7, 1.6), WIG, lo - .04, n=30)
        for u in (.25, .5, .75): q = curve([b, ((b[0] + c[0]) / 2 + 1.6, (b[1] + c[1]) / 2), c], u); d = math.atan2(c[1] - b[1], c[0] - b[0]); f.stroke([(q[0] - 2.6 * math.sin(d), q[1] + 2.6 * math.cos(d)), (q[0] + 2.6 * math.sin(d), q[1] - 2.6 * math.cos(d))], CHITIN[2], .8)
        f.orb(b[0], b[1], 2.8, 2.6, GOLD, lo); shoe(c, s + p['r'], lo)
    def arm(sh, e, h_, a, lo, cup):
        a0, b, c = at(sh), at(e), at(h_); d = math.atan2(c[1] - b[1], c[0] - b[0]); cs, sn = math.cos(d), math.sin(d); V = lambda *L: [(c[0] + u * cs - v * sn, c[1] + u * sn + v * cs) for u, v in L]
        f.limb([a0, ((a0[0] + b[0]) / 2 + 1, (a0[1] + b[1]) / 2 - 1), b, ((b[0] + c[0]) / 2, (b[1] + c[1]) / 2 + .6), V((-3, 0))[0]], (5.4, 4.8, 3.8, 3.8, 4.4), COAT, lo, n=36); f.limb(V((-4, -4.6), (-4, 4.6)), (1.8, 1.8), GOLD, lo, n=10)
        f.form(V((-3, -4), (1, -5.6), (.6, -3), (3, -2), (1, 0), (3, 2.6), (.4, 3.4), (1, 6.4), (-3, 4.4)), WIG, 2, lo + .1)
        g = a + p['r']; K = lambda *L: [(c[0] + u * math.cos(g) - v * math.sin(g), c[1] + u * math.sin(g) + v * math.cos(g)) for u, v in L]
        if cup:
            t = p['tilt']; q = K((5.4, 0))[0]; T = lambda *L: [(q[0] + u * math.cos(t) - v * math.sin(t), q[1] + u * math.sin(t) + v * math.cos(t)) + tuple(z) for u, v, *z in L]
            f.stroke(T((0, 5), (0, -1)), WING[3], .8, np.ones((H, W), bool)); f.limb(T((-3, 5.4), (3, 5.4)), (.9, .9), WING, .3, n=8); m = f.form(T((-5, -11, 1), (-5.4, -5), (-2.6, -1), (2.6, -1), (5.4, -5), (5, -11, 1)), WING, 3, .12); lv = q[1] - 6.6; f.flat(m & (Y > lv), BLUE[2]); f.flat(m & (Y > lv) & (Y < lv + 1.2), BLUE[3]); f.stroke(T((-3.4, -9), (-3.4, -5)), WIG[4], .5)
        for A in (((1, 1.4), (6, 3), (9, .4)), ((1, .2), (6.6, .4), (9.6, -1.6)), ((1, -1.4), (6, -4), (11, -5.6 - 2.4 * cup))): f.limb(K(*A), (1.4, 1.15, .7), CHITIN, lo + .2, n=14)          # the little finger, always up
    wv = p['w']; b_ = .5 * math.sin(tau * wv)
    wing((9, -63), -.52 + b_, 49, 16, -.02); leg((9, -40), p['k2'], p['f2'], p['s2'], -.12); arm((-5, -60), p['e2'], p['h2'], p['a2'], -.12, p['cup2'])
    # belly: a wineskin of somebody else's lineage. It shows through
    z = .55 + .45 * fi; A_ = about((9, -43), .10 * (fi - 1)); S = lambda *L: P(*[A_(q) for q in L])
    m = f.form(S((4, -50), (17, -51 - 4 * (z - .5)), (30 * z + 4, -46 - 3 * z), (43 * z, -33), (45 * z, -19 + 4 * z), (39 * z, -10 + 5 * z), (30 * z, -9 + 3 * z), (17 * z, -16 + 4 * z), (6, -30)), BLUE, 13 * z, -.06 + .06 * fi, .1)
    for u in (.3, .52, .74, .93): f.stroke(S((9 + 31 * u * z, -50 + 12 * u * u), (4 + 27 * u * z, -34 + 12 * u), (4 + 22 * u * z, -26 + 16 * u)), CHITIN[1], 1.5, m)
    f.stroke(S((14, -47), (28 * z, -43), (37 * z, -30)), BLUE[4], 1.1, m); q = S((35 * z, -13 + 5 * z))[0]; f.flat(m & (np.hypot((X - q[0]) / 3, (Y - q[1]) / 2) < 1), BLUE[3])
    # coat: a waist, two tails that fall over the belly, and a chest as a dove's
    tl = p['tails']; f.form(P((2, -46), (14, -50), (24, -46 - 2 * tl), (33 + 2 * tl, -36 - 8 * tl), (38 + 3 * tl, -22 - 14 * tl, 1), (27 + 2 * tl, -29 - 8 * tl), (20, -30 - 4 * tl, 1), (12, -35)), COAT, 4, -.04); f.stroke(P((8, -45), (22, -40 - 3 * tl), (35 + 3 * tl, -26 - 12 * tl)), GOLD[2], .7)
    f.form(P((-4, -66), (-12, -58), (-12, -50), (-4, -42), (5, -38), (14, -40), (18, -48), (17, -58), (10, -66)), COAT, 8, .03, .1); f.stroke(P((-10, -52), (-3, -45), (6, -41)), GOLD[2], .9)
    for x, y in ((-7.4, -54), (-4.6, -48.6), (0, -44)): q = at((x, y)); f.orb(q[0], q[1], 1.5, 1.4, GOLD, .16)
    f.stroke(P((9, -62), (6, -52), (8, -43)), COAT[1], .8)
    leg((3, -39), p['k1'], p['f1'], p['s1'], .05)
    for a, b, c in (((3, -48), (-6, -38), (-12, -44)),): f.limb(P(a, b, c), (1.8, 1.5, .9), CHITIN, .1, n=22)                                                             # a hand he has left over
    wing((11, -62), -.10 + b_ * 1.2, 52, 17, .12)
    # head
    hd = about((-6, -68), p['head'][2], p['head'][:2]); K = lambda *L: P(*[hd(q) for q in L]); wd = about((-8, -84), p['wig'][2], p['wig'][:2]); J = lambda *L: K(*[wd(q) for q in L])
    def tail_(): f.form(J((0, -84), (8, -82), (13, -74), (13, -66), (9, -60, 1), (6, -66), (3, -74)), WIG, 4, -.08); f.form(J((1, -78), (6, -83), (7, -77), (13, -76), (9, -73), (4, -74)), CHITIN, 2, .1)
    tail_(); f.limb(K((-3, -62), (-6, -67)), (4.4, 4.4), CHITIN, -.1, n=8)
    dn, ln = p['nee']; N = about((-19, -73), dn); f.limb(K(*[N(q) for q in ((-16, -74), (-26, -71.6), (-24 - 14 * ln, -68), (-24 - 32 * ln, -60))]), (3.4, 2.2, 1.4, .6), CHITIN, .12, n=60); f.stroke(K(*[N(q) for q in ((-22, -73.6), (-24 - 12 * ln, -69.4), (-24 - 28 * ln, -62.6))]), CHITIN[4], .5)
    f.limb(K((-15, -69), (-20, -64), (-26, -64)), (1.7, 1.3, .9), CHITIN, .06, n=20)
    h = f.form(K((-20, -78), (-15, -85), (-5, -85), (1, -79), (1, -71), (-5, -65), (-13, -65), (-20, -70)), CHITIN, 7, .04, .1)
    q = K((-18.4, -78))[0]; f.orb(q[0], q[1], 3.8, 4.8, CHITIN, -.2); f.glow(np.where(np.hypot((X - q[0]) / 3., (Y - q[1]) / (4. * max(.15, p['eyes']))) < 1, .55 + .3 * ((X.astype(int) + Y.astype(int)) % 2), 0), EYE)
    q = K((-8.4, -76.4))[0]; f.orb(q[0], q[1], 7., 7.6, CHITIN, -.2); o = p['eyes']; g = (np.hypot((X - q[0]) / 5.8, (Y - q[1]) / (6.4 * max(.12, o))) < 1) & (Y - q[1] > -6.4 * o * .7 - .25 * (X - q[0])); f.glow(np.where(g, 1.02 - .62 * np.hypot(X - q[0] + 2.4, Y - q[1] + 2.2) / 6.4 - .14 * (((X.astype(int) // 2) + (Y.astype(int) // 2)) % 2), 0), EYE)
    f.limb(K((-14, -83.6), (-8, -84.6), (-1, -80)), (1.3, 1.6, 1.2), CHITIN, .3, n=16)          # a heavy lid
    mx, my = p['mono']; q2 = (q[0] + mx, q[1] + my); f.flat(np.abs(np.hypot((X - q2[0]) / 7.4, (Y - q2[1]) / 8) - 1) < .095, GOLD[3]); f.stroke([(q2[0] + 6, q2[1] + 5), (q2[0] + 9, q2[1] + 12), at((0, -58))], GOLD[2], .5, np.ones((H, W), bool))
    # wig: rolls, all in their place
    f.form(J((-19, -82), (-20, -88), (-14, -94), (-5, -96), (4, -92), (8, -85), (6, -78), (2, -80), (-1, -84), (-8, -86.6), (-14, -85)), WIG, 6, .06, .08)
    for l in (((-17, -86), (-12, -91), (-4, -92.6)), ((-12, -87), (-6, -89), (0, -87)), ((-1, -92), (4, -88), (5, -82))): f.stroke(J(*l), WIG[1], .7)
    for x, y, r in ((5.4, -80, 4.2), (6.4, -73, 3.8), (-18.4, -84.6, 3.2)): q = J((x, y))[0]; f.orb(q[0], q[1], r, r * .92, WIG, .06); f.flat(np.hypot(X - q[0] - .3, Y - q[1]) < r * .36, WIG[1]); f.flat(np.hypot(X - q[0] - .3, Y - q[1]) < r * .16, WIG[0])
    for a, b, c in (((-15, -90), (-20, -96), (-28, -96)), ((-10, -93), (-13, -100), (-20, -102))):
        L = K(a, b, c); f.limb(L, (.9, .8, .6), CHITIN, .15, n=24)
        for u in (.45, .65, .85): z_ = curve(L, u); f.stroke([(z_[0], z_[1]), (z_[0] - 1, z_[1] - 4)], CHITIN[3], .5, np.ones((H, W), bool)); f.stroke([(z_[0], z_[1]), (z_[0] - 1.6, z_[1] + 3)], CHITIN[3], .5, np.ones((H, W), bool))
    # lace at the throat
    f.form(K((-13, -65), (-6, -67), (0, -64), (-1, -60), (-5, -58), (-4, -53), (-8, -50, 1), (-11, -53), (-14, -51, 1), (-14, -57), (-17, -60)), WIG, 3, .08); f.stroke(K((-12, -61), (-7, -62.6), (-2, -61)), WIG[1], .7); f.stroke(K((-10, -59), (-9, -53)), WIG[1], .6); q = K((-8, -61.6))[0]; f.orb(q[0], q[1], 1.9, 1.8, BLUE, .2)
    arm((6, -59), p['e1'], p['h1'], p['a1'], .08, p['cup'])
    for x, y, r in p['bits']: f.orb(CX + x, min(GROUND - r * .5, GROUND + y), r, r * (1.1 if y < -2 else .6), BLUE, .14)
    f.mouth = K((-20, -73))[0]; f.tip = K(N((-24 - 32 * ln, -60)))[0]; f.p = p; return f
def idle(i):
    t, b, l, l2, l3 = sway(i); sip = {9: .3, 10: .7, 11: 1., 12: 1., 13: 1., 14: 1., 15: .7, 16: .3}.get(i, 0)          # a sip with the tip of the needle, and the foot that hangs keeps the time
    return figure(w=i * .5 + .25, y=8 + 2.4 * b, r=.02 * l2, head=(-1. * sip + .4 * l2, 1.2 * sip + .4 * l, .03 * l2 - .16 * sip), nee=(-.10 * sip, 1), e2=(-17, -43 - .5 * l), h2=(-34 - 2.5 * sip, -47 + .8 * l2 - 1.2 * sip), tilt=.10 * l3 - .18 * sip, k2=(-24, -39 + .4 * l), f2=(-39 - 1.4 * l3, -17 - 2.4 * abs(math.sin(tau * 2 * t))), s2=.35 + .28 * math.sin(tau * 2 * t + .6), f1=(-13 + .8 * l2, -6), h1=(-13, -47 + .4 * l), fill=1 + .05 * b + .03 * sip, tails=.25 * l3, wig=(0, 0, .02 * l3), eyes={4: .5, 5: .1, 6: .6}.get(i, 1. - .45 * sip))
LANCE = dict(k1=(6., -26.), f1=(16., 0.), s1=-1.2, k2=(-3., -26.), f2=(4., -3.), s2=-1.3)
AT = steps(BASE, None, dict(w=.25, y=11, r=.04, head=(1, 0, .1), nee=(.12, 1), h2=(-31, -54), e2=(-17, -47), tilt=.3, eyes=.7, k2=(-20, -34), f2=(-26, -9), s2=.1, h1=(-14, -52), tails=.3), dict(w=.75, y=12, x=4, r=-.30, head=(-1, 1, -.30), nee=(-.2, 1), cup2=0, e2=(-14, -44), h2=(-10, -34), a2=2.2, e1=(16, -48), h1=(30, -56), a1=-.5, k1=(-6, -30), f1=(-3, -6), s1=0., k2=(-14, -31), f2=(-20, -8), s2=0., eyes=.5, tails=.6), dict(w=.25, y=20, x=12, r=.42, head=(1, 0, .16), nee=(.15, 1), e2=(-12, -52), h2=(0, -46), a2=.4, e1=(20, -48), h1=(26, -36), a1=1.2, k1=(-4, -30), f1=(6, -10), s1=-.6, k2=(-12, -32), f2=(-6, -12), s2=-.4, eyes=1.1, tails=0.),
    dict(LANCE, w=.75, x=-24, y=16, r=-.62, head=(-3, 1, .26), nee=(.30, 1.1), e2=(-2, -50), h2=(12, -40), a2=.8, e1=(18, -46), h1=(28, -34), a1=.9, tails=1.4, eyes=1.15, fill=.9), dict(w=.25, x=-46, y=10, r=-.74, head=(-4, 1, .30), nee=(.30, 1.2), fill=.92, tails=1.8), dict(w=.75, x=-45, y=10, r=-.70, nee=(.24, 1.12), head=(-3, 1, .24), fill=1.22, eyes=.4, tails=1.2, e2=(-14, -46), h2=(-16, -34), a2=1.8),
    dict(w=.25, x=-27, y=16, r=-.18, head=(0, 0, .05), nee=(.05, 1), fill=1.34, eyes=.5, e1=(8, -44), h1=(-8, -56), a1=3.6, e2=(-14, -44), h2=(-20, -38), a2=2.8, k1=(-10, -31), f1=(-4, -6), s1=-.2, k2=(-18, -34), f2=(-20, -10), s2=.0, tails=.3), dict(w=.75, x=-12, y=11, r=.02, fill=1.24, head=(0, 0, .03), e1=(6, -44), h1=(-13, -58), a1=3.8, e2=(-17, -44), h2=(-30, -44), a2=3.1, k1=(-15, -33), f1=(-10, -6), k2=(-22, -38), f2=(-34, -15), s2=.3), dict(w=.25, x=-2, y=8.6, r=0., fill=1.10, h1=(-13, -49), a1=3.1, e2=BASE['e2'], h2=(-33, -47), a2=3.3, cup2=1, eyes=.9, nee=(0, 1), head=(0, 0, 0.), k1=BASE['k1'], f1=BASE['f1'], s1=0., k2=BASE['k2'], f2=(-38, -17), s2=.35, tails=.1))
def attack(i):
    f = idle(0) if i == 0 else figure(**AT[i])
    if i in (2, 3): x, y, a = ((-46, -34, .9), (-52, -8, 2.2))[i - 2]; f.form([(CX + x + u * math.cos(a) - v * math.sin(a), GROUND + y + u * math.sin(a) + v * math.cos(a)) for u, v in ((-5, -6), (-5, 0), (-1, 4), (-1, 9), (1, 9), (1, 4), (5, 0), (5, -6))], WING, 3, .1); [f.orb(CX + x - 6 - 4 * k, min(GROUND - 1, GROUND + y + 5 * k), 1.8, 1.6, BLUE, .1) for k in range(3)]
    if i == 4:
        for k in range(5): x, y = CX - 4 + 16 * k, GROUND - 96 + 12 * k; f.glow(tube([(x, y), (x + 20, y - 11)], (.8, .2), 20)[0] * .55 * (~f.solid), STEELARC)
    x, y = f.tip[:2]
    if i == 5: f.glow(blast(x - 2, y, 14, 1., 3) * (~f.solid), EYE); sparks(f, [(x - 2 + 23 * math.cos(k * 1.05 + 2.4), y + 20 * math.sin(k * 1.05 + 2.4), 1.3) for k in range(6)], EYE)
    if i == 6: f.glow(blast(x - 2, y, 14, .36, 4) * (~f.solid), EYE); [f.orb(x + u, y + v, 1.8, 2.2, BLUE, .15) for u, v in ((-9, -8), (-4, 12), (6, 15))]
    if i in (6, 7):                                                # it goes up the needle and into the family
        for u in (.12, .4, .68): z = curve([f.tip[:2], f.mouth[:2]], u); f.glow(np.where(np.hypot(X - z[0], Y - z[1]) < 1.9, .8, 0), EYE)
    return f
CT = steps(BASE, None, dict(w=.25, y=12, head=(0, 0, .06), h2=(-30, -50), tilt=.1, eyes=.7, tails=.2), dict(w=.75, y=17, x=2, r=.12, head=(0, 0, .10), nee=(.1, 1), e1=(4, -46), h1=(-15, -54), a1=3.6, eyes=.5, k2=(-23, -36), f2=(-34, -12)), dict(w=.25, y=21, x=-2, r=.02, e1=(2, -48), h1=(-18, -57), a1=3.8, tails=.5, eyes=.35), dict(w=.75, y=23, x=-7, r=-.10, head=(-1, 0, -.06), nee=(-.04, 1), eyes=1.1, tails=.9), dict(w=.25, x=-6, y=22), dict(w=.75, x=-8, y=23), dict(w=.25, x=-6, y=22), dict(w=.75, x=-7, y=22), dict(w=.25, y=17, x=-3, r=-.03, eyes=.7, h1=(-15, -54), a1=3.5, tails=.4, head=(0, 0, 0.)), dict(w=.75, y=11, x=0, r=0., e1=BASE['e1'], h1=(-13, -50), a1=3.2, h2=(-33, -48), k2=BASE['k2'], f2=(-38, -16), tilt=0., tails=.1, eyes=1., nee=(0, 1)), None)
def cast(i):
    if i in (0, 11): return idle(0)
    f = figure(**CT[i])
    if 3 <= i <= 9:                                                # the noise: three threads that shake on their way to your ear
        q = (0, 0, 0, .4, .8, 1., 1., .9, .7, .35)[i]
        for k in range(2):
            y0 = GROUND - 88 + 34 * k; x1 = f.tip[0] - 5 + 6 * k; x0 = x1 - 14 - 62 * min(1, (i - 2) / 4); u = np.clip((x1 - X) / max(1, x1 - x0), 0, 1); yy = y0 + (1 - 2 * k) * 8 * u + 8.5 * np.sin(math.pi * u) ** .7 * np.sin(X * (.62 - .14 * k) + i * 2.6 + k * 2); f.glow(np.where((X > x0) & (X < x1) & (np.abs(Y - yy) < 1.7) & ~f.solid, q * (1. - .5 * u), 0), EYE)
    return f
HT = steps(BASE, dict(w=.25, x=9, y=13, r=.34, head=(3, -1, .30), nee=(.35, 1), wig=(3, -9, .3), mono=(-9, -5), eyes=1.2, e1=(16, -50), h1=(18, -70), a1=4.9, e2=(-12, -52), h2=(-24, -66), a2=4.2, cup2=0, k1=(-13, -36), f1=(-24, -16), s1=.5, k2=(-18, -42), f2=(-35, -31), s2=.8, tails=-.3, bits=((-44, -70, 2.2), (-52, -58, 1.8), (-38, -80, 1.6))), dict(w=.75, x=17, y=17, r=.48, wig=(6, -16, .6), mono=(-15, -2), eyes=.2, h1=(22, -74), h2=(-20, -74), bits=((-54, -72, 2.2), (-66, -52, 1.8), (-44, -86, 1.6))), dict(w=.25, x=15, y=9, r=.14, head=(1, 0, .1), nee=(.1, 1), wig=(3, -10, .3), mono=(-13, 12), eyes=.8, e1=(12, -46), h1=(-4, -58), a1=4., h2=(-28, -54), a2=3.7, e2=(-15, -47), k1=(-15, -35), f1=(-16, -10), s1=.2, k2=(-21, -40), f2=(-36, -22), s2=.5, bits=((-64, -44, 2.2), (-80, -26, 1.8), (-52, -58, 1.6))), dict(w=.75, x=10, y=5, r=-.04, head=(0, 1, -.05), nee=(0, 1), wig=(1, -3, .1), mono=(-6, 12), eyes=.7, e1=(6, -46), h1=(-14, -62), a1=4., h2=(-31, -48), a2=3.3, k1=BASE['k1'], f1=(-13, -5), s1=0., k2=BASE['k2'], f2=(-38, -18), s2=.4, bits=((-70, -6, 2.2), (-88, -1, 1.8), (-58, -10, 1.6))), dict(w=.25, x=5, y=6, r=0., wig=(0, 0, -.03), mono=(-1, 2), h1=(-15, -66), bits=((-72, -1, 2.2), (-60, -1, 1.6))), dict(w=.75, x=2, y=7.4, head=(0, 0, 0.), wig=(0, 0, 0.), mono=(0, 0), cup2=1, eyes=.9, h1=(-13, -52), a1=3.3, h2=(-33.6, -47), f2=(-39, -17), s2=.35, tails=0., bits=()), None)
def hurt(i): return idle(0) if i == 6 else figure(**HT[i])
DEAD = dict(k1=(-14., -38.), f1=(-34., -44.), s1=1.5, k2=(-18., -46.), f2=(-37., -54.), s2=1.5, e1=(-4., -56.), h1=(-20., -58.), a1=3.4, e2=(-14., -62.), h2=(-28., -66.), a2=3.5, cup2=0)
DT = steps(BASE, dict(HT[0]), dict(HT[1]), dict(HT[1], w=.25, x=6, y=26, r=-.4, head=(-1, 0, -.2), wig=(4, -20, .8), eyes=1.2, mono=(-22, 20), fill=.8, bits=()), dict(w=.75, x=-16, y=36, r=-1.3, fill=.55, wig=(6, -26, 1.), eyes=1.2), dict(w=.25, x=-10, y=48, r=-2.8, fill=.3, wig=(0, 0, 0.), k=.98), dict(w=.75, x=14, y=40, r=-4.2, fill=.05, k=.96), dict(DEAD, w=.25, x=14, y=10, r=-4.9, fill=-.15, head=(0, 0, .2), nee=(.2, 1), eyes=.5, k=.95, mono=(-3, 3)), dict(DEAD, w=.25, x=12, y=-22, r=-4.80, fill=-.3, head=(0, 0, .1), eyes=.35, wig=(1, -2, .1), f1=(-32, -38), f2=(-35, -49)), dict(x=12, y=-25, r=-4.74, fill=-.35, eyes=.2, f1=(-28, -34), f2=(-31, -45), h1=(-14, -52), h2=(-21, -60)), dict(eyes=.1, f1=(-25, -31), f2=(-28, -42), h1=(-10, -50), h2=(-16, -57)), dict(eyes=0.))
def death(i):
    f = figure(**DT[min(i, len(DT) - 1)])
    if 3 <= i <= 5:                                                # a balloon somebody let go of
        for k in range(9): a = -.5 - .42 * k - .9 * (i - 3); f.smoke([(CX - 4 + 34 * math.cos(a), GROUND - 76 + 24 * math.sin(a), 4.6 - .42 * k, 1.)], BLUE[1:4], seed=k)
    if 2 <= i <= 6: [f.orb(CX + 6 + (14 + 7 * (i - 2)) * math.cos(k * 1.7), min(GROUND - 1.4, GROUND - 60 + 10 * math.sin(k * 2.9) + 4.6 * (i - 2) ** 2), 1.9, 1.9, BLUE, .14) for k in range(6)]
    if i == 7: dust(f, CX + 6, GROUND - 1, 8, 36, .9, 4)
    if i >= 7: [f.orb(CX + x, GROUND - 1.2, 3.2 if x % 2 else 2.2, 1.3, BLUE, .1) for x in (-38, -23, 41, 52)]
    f.gone = {11: .10, 12: .27, 13: .47, 14: .68, 15: .90, 16: 9}.get(i, 0); return f
CLIPS = dict(idle=(idle, 24), attack=(attack, 10), cast=(cast, 12), hurt=(hurt, 7), death=(death, 17)); STRIKES = dict(attack=[5]); VOICE, LIGHT, BITS = 'bat', EYE, COAT
