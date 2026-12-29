"""Ermitaño en una Olla: he moved into a blue enamel pot while the soup was still on. He considers it a hot tub."""
import kit; CANVAS = (264, 164, 156, 142); kit.canvas(*CANVAS)
from kit import *
CRAB = ramp('2e0d26', '782a48', 'c25c62', 'f0a286', 'ffe6c8'); ENAMEL = ramp('0b1230', '17306a', '2552a0', '3f82cc', '8cc4ee'); BLACK = ramp('0a0a14', '1e1e2c', '3a3c4e', '6c7084'); BROTH = ramp('5a1c0c', 'b04a14', 'e88a24', 'ffc850'); BONE = ramp('8a6c5c', 'dcc49c', 'fff6dc'); LEAF = ramp('12301c', '2f6a2c', '78a83c'); STEAM = ramp('3a3a58', '5c5e7e', '8a90ac', 'c4cce0'); RUST = ramp('2c1410', '6a3018', 'a8582a'); GAZE = ramp('0c3a4a', '1c9094', '86f0d0', 'f4fff0'); HOT = ramp('8a2a08', 'e07018', 'ffb838', 'fff0a0')
PALETTE = CRAB + ENAMEL + BLACK + BROTH + BONE + LEAF + STEAM + RUST
SPECK = [((k * 37.7) % 50 - 25, -5 - (k * 17.3 + 5 * math.sin(k * 2.1)) % 36, k % 5) for k in range(64)]
#  pot: how the pot is moved and how much it tips over; body: the animal, out of the soup (y > 0 it sinks); claw: wrist, turn and how open; small: the other hand, that carries the lid; lid: its middle and turn; legs: knee and foot of each one, from left to right; ant: the tips of its feelers
LEGS = (((-37., -57.), (-43., 0.)), ((-27., -52.), (-28., 1.)), ((29., -53.), (31., 1.)), ((38., -58.), (46., 0.)))
BASE = dict(pot=(0., 0., 0.), body=(0., 0., 0.), claw=(-29., -47., -.42, .35), elb=(-24., -61.), small=(30., -68.), lid=(28., -84., .34), legs=LEGS, s1=(-9., -20.), s2=(5., -22.), ant=((-34., -30.), (-16., -38.)), eyes=.9, brow=.3, mouth=0., soup=0., slosh=0., boil=0., steam=1., drops=(), front=0, veg=0., cin=0, peek=0., pour=None, foam=0.)
def figure(**kw):
    p = dict(BASE); p.update(kw); f = Fig(); G = lambda q: (CX + q[0], min(GROUND + .6, GROUND + q[1])) + tuple(q[2:]); tx, ty, tr = p['pot']; V = about((0, -4), tr, (tx, ty)); Q = lambda *L: [G(V(q)) for q in L]; bx, by, br = p['body']; Bd = about((0, -50), br, (bx, by)); B = lambda *L: [G(V(Bd(q))) for q in L]
    def leg(k, lo):                                               # over the edge of the pot and down to the floor: a fat thigh, a thin shin, a point
        (kx, ky), (fx, fy) = p['legs'][k]; sd = -1 if k < 2 else 1; h = V((sd * (17 if k in (1, 2) else 14), -47 + min(0, by * .0))); L = [G(h), G(((h[0] + kx) / 2, (h[1] + ky) / 2 - 3)), G((kx, ky)), G((kx + (fx - kx) * .42 + sd * 3.4, ky + (fy - ky) * .46)), G((fx, fy))]
        f.limb(L, (3.4, 4.4, 4., 2.7, .7), CRAB, lo, lambda q, d: -.36 * ((np.abs(q - .36) < .04) | (np.abs(q - .60) < .035) | (np.abs(q - .74) < .03) | (np.abs(q - .87) < .025)) + .08 * (q < .5), n=60)
        z = L[2]; f.stroke([(z[0] - sd * 1.5 - 1, z[1] - 1.8), (z[0] + 1, z[1] - 1.6)], CRAB[4], .6)
    if p['legs']:
        for k in (0, 3): leg(k, -.10)
    # inside of the pot: the far edge and the soup
    f.form(Q((-25, -46), (-17, -50.6), (0, -52), (17, -50.6), (25, -46), (17, -41), (-17, -41)), BLACK, 3, -.06); s = p['slosh']; su = p['soup']
    f.flat(ring(Q((-22.6, -46), (-15, -49.4), (0, -50.4), (15, -49.4), (22.6, -46), (15, -40), (-15, -40))), ENAMEL[0]); f.form(Q((-21, -45 + su - s), (-12, -48.4 + su - s * .5), (0, -49 + su), (12, -48.4 + su + s * .5), (21, -45 + su + s), (14, -38), (-14, -38)), BROTH, 3, .22)
    # carrot, bone and bay leaf that were already in there
    v = p['veg']; f.limb(Q((14, -46 - v), (17.6, -54 - v), (19, -59 - v)), (2.8, 2.4, .8), BROTH, .1, n=20); f.form(Q((16, -48 - v), (20.6, -52 - v), (22, -58 - v, 1), (17.6, -54 - v)), LEAF, 2, .1)
    def lid():
        x, y, r = p['lid']; L = about((x, y), r); K = lambda *C: [G(L((x + a, y + b))) for a, b in C]; f.form(K((-25, 2.4), (-22, -1.6), (-12, -6), (0, -7.4), (12, -6), (22, -1.6), (25, 2.4), (14, 4.6), (0, 5.2), (-14, 4.6)), ENAMEL, 6, .08); f.stroke(K((-25, 2.4), (-14, 4.8), (0, 5.4), (14, 4.8), (25, 2.4)), BLACK[2], 1.2)
        for a, b in ((-15, -1), (-9, -3), (-4, 1), (2, -4), (7, 0), (12, -3), (17, .6), (-19, 1), (-1, -1), (10, 2.6)): q = K((a, b))[0]; f.flat((np.abs(X - q[0]) < .6) & (np.abs(Y - q[1]) < .6), BONE[2])
        f.form(K((-5, -7), (-4, -11), (0, -12.4), (4, -11), (5, -7), (0, -6)), BLACK, 3, .12)
    # the hand that keeps the lid, behind its head
    a = B((12, -54))[0]; w = G(p['small'])
    if by < 24: f.limb([a, ((a[0] + w[0]) / 2 + 4, (a[1] + w[1]) / 2 + 3), (w[0], w[1] + 2)], (3.6, 3.4, 3.), CRAB, -.08, lambda q, d: -.2 * (np.abs(q - .5) < .07), n=30)
    if not p['front']: lid(); f.form([(w[0] - 5, w[1] + 3), (w[0] - 6, w[1] - 5), (w[0] - 3, w[1] - 11, 1), (w[0] - 1.6, w[1] - 5), (w[0] + 1.6, w[1] - 5), (w[0] + 5, w[1] - 10, 1), (w[0] + 6, w[1] - 3), (w[0] + 3, w[1] + 4)], CRAB, 3, .06)
    # feelers, body and stalks
    for (x, y), r0 in zip(p['ant'], (-6, -1)) if by < 24 else (): e = Bd((r0, -58)); f.limb([G(V(e)), G(V((e[0] + x * .35, e[1] + y * .8))), G(V((e[0] + x * .8, e[1] + y * 1.06))), G(V((e[0] + x, e[1] + y * .8)))], (1.1, .9, .75, .6), CRAB, .12, n=44)
    if by < 24:
        f.form(B((-15, -43), (-17, -52), (-12, -61), (-1, -64.6), (10, -62), (16, -53), (15, -43)), CRAB, 9, .04, .12); f.stroke(B((-12, -56), (-4, -58.6), (5, -58), (13, -54)), CRAB[1], .9)
        for x, y in ((3, -61.4), (8, -59.6), (11, -56.6), (-1, -62)): q = B((x, y))[0]; f.orb(q[0], q[1], 1.2, 1., CRAB, .3, line=CRAB[2])
        for (x, y), T, lo in (((3, -60), p['s2'], -.04), ((-7, -60), p['s1'], .08)):
            b0 = Bd((x, y)); L = [G(V(b0)), G(V((b0[0] + T[0] * .4, b0[1] + T[1] * .55))), G(V((b0[0] + T[0], b0[1] + T[1])))]; f.limb(L, (3., 2.2, 2.4), CRAB, lo, n=26); e = L[-1]; f.orb(e[0], e[1], 4.7, 4.6, CRAB, lo + .1); f.eye(e[0] - .9, e[1] + .3, 3.5, 3.2, GAZE, p['eyes'], (.4 + p['brow']) * (1 if lo < 0 else -1) * -1, CRAB[0], look=(-1, .3))
            g = (np.abs(X - e[0] + 1.9) < .8) & (np.abs(Y - e[1] - .5) < 1.7 * p['eyes']); f.flat(g, CRAB[0]); k = 1.5 * p['brow'] * (1 if lo > 0 else -1); f.stroke([(e[0] - 4.6, e[1] - 3.2 - k), (e[0] + 3.4, e[1] - 3.2 + k)], CRAB[0], 1.)
        m = p['mouth']; q = B((-6, -50))[0]; f.flat(((X - q[0]) / 6) ** 2 + ((Y - q[1]) / (1.6 + 2.6 * m)) ** 2 < 1, CRAB[0])
        for k in range(4): z = B((-11 + k * 3.4, -49 + 1.6 * abs(k - 1.5) * .5 + 2 * m))[0]; f.orb(z[0], z[1], 1.5, 2.8, CRAB, .16)
    # the big hand: twice the size it should be
    def hand():
        w = G(p['claw'][:2]); a0 = B((-12, -53))[0] if by < 24 else Q((-7, -36))[0]; e = G(p['elb']); f.limb([a0, e, w], (4., 5., 4.6), CRAB, .05, lambda q, d: -.22 * (np.abs(q - .5) < .05), n=34); r, o_ = p['claw'][2], p['claw'][3]
        c, sn = math.cos(r), math.sin(r); K = lambda *L: [(w[0] + q[0] * c - q[1] * sn, min(GROUND + .6, w[1] + q[0] * sn + q[1] * c)) + tuple(q[2:]) for q in L]; J = about((-13, -7), .75 * o_)
        f.form(K(*[J(q) for q in ((-8, -11), (-15, -15.4), (-25, -14), (-33, -7), (-36, -.4, 1), (-28, -4), (-19, -4.6), (-11, -3))]), CRAB, 5, .02)
        m = f.form(K((4, -3), (0, -10), (-9, -12.4), (-16, -7), (-19, -1.4), (-27, -.4), (-35, 1, 1), (-31, 7), (-20, 12), (-7, 11.6), (3, 6)), CRAB, 8, .07, .14); f.teeth(K((-17.6, -1.6))[0], K((-30, .2))[0], 4, 2.8, BONE, .95); z = K(*[J(q) for q in ((-17, -4.4), (-31, -3.4))]); f.teeth(z[0], z[1], 4, -2.4, BONE, .8)
        for x, y in ((-3, -5), (-8, -8), (-10, -2), (-3, 2), (-14, 4), (-9, 7), (-20, 7), (1, 0)): q = K((x, y))[0]; f.orb(q[0], q[1], 1.4, 1.2, CRAB, .32, line=CRAB[2])
        f.stroke(K((-31, 7), (-35, 1.6)), CRAB[1], .8)
    if p['cin'] == 1: hand()
    f.form(Q((-23, -46.4 - s), (-12, -43.4 + su), (0, -42.6 + su), (12, -43.4 + su), (23, -46.4 + s), (18, -38), (-18, -38)), BROTH, 3, .24); f.stroke(Q((-19, -44.4 - s), (-8, -42 + su), (2, -41.6 + su)), BROTH[3], .6)
    for k in range(3): z = Q((-15 + 12 * k + 2 * math.sin(k + 9 * p['boil']), -42.4 + su))[0]; h = 1.1 + 1.1 * abs(math.sin(math.pi * (p['boil'] * 3 + k * .37))); f.orb(z[0], z[1], h, h, BROTH, .34, line=BROTH[1])
    if p['foam']:
        for k in range(7): z = Q((-19 + 6.4 * k, -45.6 - 2.4 * math.sin(math.pi * k / 6) + abs(k - 3) * .9 - 1.5 * math.sin(2 * k + 40 * p['boil'])))[0]; f.orb(z[0], z[1], (2.6 + 1.2 * (k % 2)) * p['foam'], (2.4 + 1.2 * (k % 2)) * p['foam'], BROTH, .3 + .06 * (k % 2))
    if p['peek']:
        f.flat(ring(Q((-22, -46), (-12, -50), (0, -51), (12, -50), (22, -46), (12, -41.6), (0, -40.4), (-12, -41.6))), CRAB[0])
        for x in (-9, 3): z = Q((x, -45.4))[0]; f.eye(z[0], z[1], 3.8, 3.4, GAZE, p['peek'], .3 if x < 0 else -.3, CRAB[0], look=(-1, 0)); f.flat((np.abs(X - z[0] + 1.6) < .8) & (np.abs(Y - z[1] - .3) < 1.8 * p['peek']), CRAB[0])
    if p['front']: lid()
    # the pot: enamel, chipped, with soot under it
    pot = f.form(Q((-24.6, -45.4), (-14, -40.4), (0, -38.6), (14, -40.4), (24.6, -45.4), (26.6, -34), (27.4, -22), (25.6, -9), (20, -1.6), (8, .4), (-8, .4), (-20, -1.6), (-25.6, -9), (-27.4, -22), (-26.6, -34)), ENAMEL, 15, .02)
    c, sn = math.cos(tr), math.sin(tr); o = G(V((0, 0))); u, w_ = (X - o[0]) * c + (Y - o[1]) * sn, -(X - o[0]) * sn + (Y - o[1]) * c
    f.flat(pot & (w_ > -6 + 2.6 * (noise(X * .25 + 7, X * 0 + 3, 4) - .5) * 2) & (BAYER < .72), BLACK[1]); f.stroke(Q((-18, -35), (-20, -24), (-18.6, -12)), ENAMEL[4], 1.2, pot); f.stroke(Q((-13.6, -36), (-14.6, -29)), ENAMEL[4], .7, pot)
    for x, y, k in SPECK: q = Q((x, y))[0]; f.flat(pot & (np.abs(X - q[0]) < (1.1 if k == 0 else .6)) & (np.abs(Y - q[1]) < .6) & (np.hypot((X - o[0]) * c + (Y - o[1]) * sn - x, 0) < 3), BONE[2] if x < 12 else ENAMEL[4])
    for L in (((9, -13), (12, -15.6), (16, -14.6), (15, -11), (11, -10.6)), ((-9, -34), (-5, -36.4), (-3, -33), (-7, -31))): m = ring(Q(*L)) & pot; f.flat(m, RUST[1]); f.flat(m & np.roll(m, 1, 0) & np.roll(m, 1, 1), BLACK[0])
    for sd in (-1, 1): L = Q((sd * 25.6, -35), (sd * 32, -37), (sd * 35, -30), (sd * 32, -22.6), (sd * 26.4, -24)); f.limb(L, (2., 2.1, 2.2, 2.1, 2.), BLACK, .2, n=40)
    f.limb(Q((-25.4, -46), (-14, -40.8), (0, -39), (14, -40.8), (25.4, -46)), (1.9,) * 5, BLACK, .14, n=60); f.stroke(Q((-21, -44.6), (-10, -41), (0, -40)), BLACK[3], .5)
    for x, L in ((-6, 9), (3, 5), (18, 7)): L += 2 * math.sin(tau * p['boil'] + x); q = Q((x, -41), (x + .3, -41 + L)); f.limb(q, (1.6, 1.7), BROTH, .22, n=14)          # it always boils over a little
    if p['legs']:
        for k in (1, 2): leg(k, .06)
    if p['pour']: L = [G(q) for q in p['pour']]; f.limb(L, (2., 4.4, 3.8, 5.4), BROTH, .2, lambda q, d: .16 * np.sin(q * 26 - 30 * p['boil']), n=50)
    if not p['cin']: hand()
    for x, y, z in p['drops']: f.orb(CX + x, min(GROUND - z * .6, GROUND + y), z, z * (.55 if y > -1.5 else 1.1), BROTH, .3)
    if p['steam'] > .05:                                          # and a ribbon of steam, always
        b = p['boil']; q0 = G(V((9, -58))); U = [((k + (b * 4) % 1) / 7) for k in range(7)]; f.smoke([(q0[0] + 5 * math.sin(4.2 * u + tau * b) + 5 * u, q0[1] - 50 * u, 5.4 * p['steam'] * math.sin(math.pi * min(1, u * .9 + .12)) ** .8, .8 + .2 * u) for u in U], STEAM[:3], seed=2)
    f.p = p; return f
def idle(i):
    t, b, l, l2, l3 = sway(i); clat = {8: 2.4, 9: 0, 10: 1.6, 11: 0}.get(i, 0); tap = {16: 4., 17: 6., 18: 0., 19: 4., 20: 0.}.get(i, 0)                             # the lid rattles; one foot loses its patience
    lg = list(LEGS); lg[1] = ((-27 - .1 * tap, -52 - .3 * tap), (-28 - .3 * tap, 1 - tap)); lg[0] = ((-37 - .5 * l, -57 - .6 * b), (-43, 0)); lg[3] = ((38 + .5 * l, -58 - .6 * b), (46, 0))
    return figure(body=(.6 * l, -1.3 * b, .02 * l), claw=(-29 + .8 * l2, -47 - 1.2 * l2, -.42 + .05 * l3, .35 + .2 * max(0, l3)), elb=(-24, -61 - b), small=(30 + .4 * l, -68 - .8 * b - .5 * clat), lid=(28 + .5 * l2, -84 - b - clat, .34 + .02 * l3 - .03 * clat), legs=tuple(lg), s1=(-9 - 1.4 * l2, -20 - .8 * l3), s2=(5 - 1.2 * l3, -22 + .8 * l2),
        ant=((-34 - 2 * l3, -30 + 4 * l2), (-16 + 3 * l2, -38 + 2 * l3)), eyes={13: .5, 14: .1, 15: .6}.get(i, .9), slosh=.8 * l2, boil=t, veg=.8 * l3)
LOW = ((-41., -48.), (-46., 0.)), ((-31., -44.), (-31., 1.)), ((33., -45.), (35., 1.)), ((42., -49.), (50., 0.))
AT = steps(BASE, None, dict(pot=(1, 1, .04), body=(2, 0, .06), claw=(-22, -54, -.1, .6), elb=(-20, -66), small=(32, -66), lid=(32, -82, .45), legs=LOW, brow=.6, slosh=-1, ant=((-26, -36), (-6, -40)), boil=.1), dict(pot=(4, 1, .13), body=(5, 0, .14), claw=(-12, -66, .5, 1.), elb=(-8, -78), small=(38, -62), lid=(41, -77, .6), brow=1., slosh=-3, s1=(-4, -20), s2=(9, -20), ant=((-10, -44), (10, -42)), boil=.2), dict(pot=(7, 1, .20), body=(6, 1, .2), claw=(-4, -72, .8, 1.35), elb=(4, -84), small=(44, -58), lid=(49, -72, .8), slosh=-4, s1=(-1, -20), s2=(11, -18), ant=((0, -46), (20, -40)), mouth=.6, boil=.3),
    dict(pot=(-22, -13, -.24), body=(-5, -2, -.2), claw=(-62, -52, -.12, 1.4), elb=(-44, -66), small=(8, -84), lid=(12, -101, -.2), legs=(((-62, -62), (-80, -10)), ((-49, -56), (-60, -4)), ((9, -58), (20, -3)), ((18, -60), (32, 0))), s1=(-12, -17), s2=(1, -21), slosh=5, ant=((22, -34), (34, -24)), mouth=1., drops=((-52, -70, 2.4), (-30, -84, 1.8), (-66, -76, 1.6)), boil=.42), dict(pot=(-33, -4, -.50), body=(-5, -2, -.16), claw=(-74, -30, -.24, -.06), elb=(-66, -52), small=(-8, -80), lid=(-2, -97, -.5), legs=(((-72, -48), (-88, 0)), ((-60, -40), (-66, 1)), ((0, -54), (10, 1)), ((12, -56), (26, 0))), s1=(-13, -13), s2=(-1, -20), slosh=8, pour=((-70, -34), (-82, -34), (-92, -18), (-95, -1)), ant=((-10, -36), (14, -36)), mouth=.6, drops=((-98, -44, 2.4), (-84, -58, 1.8), (-116, -30, 2.), (-108, -14, 1.6)), boil=.5),
    dict(pot=(-32, -3, -.42), claw=(-72, -31, -.3, -.02), pour=((-68, -37), (-78, -34), (-86, -16), (-89, -1)), small=(-6, -81), lid=(1, -98, -.3), slosh=5, mouth=.3, drops=((-112, -10, 2.4), (-74, -20, 1.8), (-124, -1, 2.6), (-104, -1, 3.)), boil=.58), dict(pot=(-20, -3, -.14), body=(-2, 0, -.06), claw=(-52, -44, -.5, .2), elb=(-46, -62), small=(12, -74), lid=(14, -90, .2), legs=(((-52, -58), (-62, -5)), ((-44, -54), (-50, 0)), ((14, -54), (14, 1)), ((24, -58), (30, 0))), s1=(-10, -19), s2=(4, -22), pour=None, slosh=-3, ant=((-30, -28), (-12, -38)), mouth=0., brow=.5, drops=((-124, -1, 2.4), (-98, -1, 3.), (-84, -1, 1.8)), boil=.7),
    dict(pot=(-8, -1, .05), body=(1, 0, .04), claw=(-36, -48, -.4, .5), elb=(-31, -63), small=(24, -68), lid=(24, -84, .5), legs=(((-44, -58), (-50, 0)), ((-34, -53), (-36, -4)), ((22, -54), (24, -3)), ((32, -58), (40, 0))), slosh=2, drops=(), ant=((-36, -26), (-20, -36)), boil=.8), dict(pot=(-1, 0, -.02), body=(0, 1, 0.), claw=(-29, -46, -.42, .3), elb=(-24, -61), small=(30, -67), lid=(28, -83, .3), legs=LEGS, s1=(-9, -20), s2=(5, -21), slosh=0, brow=.3, ant=BASE['ant'], boil=.92))
def attack(i):
    if i == 0: return idle(0)
    f = figure(**AT[i])
    if i == 4: dust(f, CX + 24, GROUND - 1, 6, 14, .8, 3); sweep(f, CX - 52, GROUND - 42, 46, 4.6, 3.3, 5, .8)
    if i == 5: f.glow(blast(CX - 103, GROUND - 22, 21, 1., 4) * (~f.solid), HOT); f.smoke([(CX - 96 + 9 * k, GROUND - 6 - 4 * (k % 2), 5 - abs(k - 1), .95) for k in range(-1, 4)], STEAM, seed=5)
    if i == 6: f.glow(blast(CX - 106, GROUND - 22, 22, .42, 6) * (~f.solid), HOT); f.smoke([(CX - 102 + 10 * k, GROUND - 14 - 6 * (k % 2), 5.4 - abs(k - 1), .95) for k in range(-1, 4)], STEAM, seed=5)
    if i == 7: f.smoke([(CX - 100 + 13 * k, GROUND - 28 - 7 * (k % 2), 3.4 - .5 * k, .95) for k in range(4)], STEAM, seed=6)
    return f
IN = ((-30., -58.), (-24., -45.)), ((-20., -60.), (-15., -46.)), ((21., -60.), (16., -46.)), ((31., -58.), (25., -45.))
CT = steps(BASE, None, dict(body=(1, -3, .04), claw=(-27, -52, -.2, .7), elb=(-22, -67), small=(29, -73), lid=(25, -91, .1), eyes=1.1, brow=-.4, s1=(-13, -20), s2=(9, -23), legs=LEGS, boil=.1), dict(pot=(0, -2, 0.), body=(0, 6, 0.), cin=1, claw=(-13, -62, .9, .9), elb=(-14, -58), small=(20, -80), lid=(6, -100, -.1), legs=IN, brow=0., s1=(-8, -20), s2=(4, -22), boil=.2, slosh=1), dict(pot=(0, 1, 0.), body=(0, 22, 0.), claw=(-10, -44, 1.3, .3), elb=(-10, -44), small=(10, -62), lid=(1, -76, -.12), legs=None, s1=(-5, -16), s2=(3, -17), ant=((-16, -26), (12, -26)), steam=0., eyes=.6, foam=.8, boil=.3),
    dict(pot=(0, .5, 0.), body=(0, 60, 0.), cin=2, small=(4, -40), lid=(0, -46, 0.), front=1, ant=((0, 0), (0, 0)), foam=1.1, drops=((-32, -54, 2.), (32, -56, 1.8), (-38, -40, 1.6), (39, -38, 2.)), boil=.4), dict(foam=.7, lid=(0, -47.5, .03), drops=((-42, -30, 2.), (42, -34, 1.8), (-46, -12, 1.6), (47, -10, 2.)), boil=.5), dict(lid=(0, -54, -.05), foam=0., peek=.5, drops=((-48, -1, 2.4), (47, -1, 2.4)), boil=.6), dict(lid=(0, -55, .06), peek=1., boil=.7), dict(lid=(0, -46, 0.), peek=0., foam=.6, drops=(), boil=.8), dict(pot=(0, -1, 0.), front=0, body=(0, 14, 0.), cin=1, claw=(-12, -56, 1.1, .6), elb=(-12, -52), small=(18, -72), lid=(8, -92, .1), s1=(-7, -19), s2=(4, -20), ant=((-20, -30), (4, -34)), eyes=.9, foam=0., legs=IN, brow=.4, steam=1., boil=.88), dict(pot=(0, 0, 0.), body=(0, 1, 0.), cin=0, claw=(-27, -50, -.2, .5), elb=(-23, -63), small=(29, -69), lid=(26, -86, .25), legs=LEGS, s1=(-9, -20), s2=(5, -22), ant=((-32, -30), (-14, -38)), brow=.3, boil=.95), None)
def cast(i):
    if i in (0, 11): return idle(0)
    f = figure(**CT[i]); q = i - 4
    if 0 <= q <= 3:                                               # clang: what the lid says when it shuts
        d = np.hypot((X - CX) / 1.15, Y - GROUND + 40); an = np.arctan2(Y - GROUND + 40, X - CX); f.glow(np.where((np.abs(d - 40 - 7 * q) < 1.7 - .3 * q) & (np.sin(an * 9 + q) > -.2) & (Y < GROUND - 8), .95 - .2 * q, 0) * (~f.solid), HOT)
    if q in (1, 2, 3): g = (X - CX) + .5 * (Y - GROUND + 25); f.flat(f.solid & (np.abs(g + 26 - 22 * (q - 1)) < 1.6) & (Y > GROUND - 38) & (Y < GROUND - 7) & (np.abs(X - CX) < 25), ENAMEL[4])
    return f
HT = steps(BASE, dict(pot=(6, -4, .30), body=(4, -4, .24), claw=(-10, -74, .7, 1.2), elb=(0, -82), small=(42, -72), lid=(50, -96, .9), legs=(((-28, -62), (-38, -16)), ((-16, -58), (-24, -9)), ((36, -50), (38, 1)), ((46, -52), (54, 0))), eyes=.25, brow=-.8, mouth=1., slosh=-6, ant=((-40, -12), (-34, -24)), s1=(-15, -13), s2=(-4, -19), drops=((-24, -66, 2.4), (-36, -52, 1.8), (-20, -84, 1.6)), boil=.1), dict(pot=(12, -5, .42), body=(5, -4, .3), claw=(-6, -82, .95, 1.3), elb=(8, -86), small=(50, -70), lid=(60, -104, 1.6), legs=(((-20, -66), (-34, -26)), ((-8, -62), (-18, -18)), ((42, -48), (44, 1)), ((53, -48), (60, 0))), eyes=.18, drops=((-34, -60, 2.4), (-48, -40, 1.8), (-32, -82, 1.6)), slosh=-8, boil=.2),
    dict(pot=(9, -1, .14), body=(2, 0, .1), claw=(-18, -60, .1, .8), elb=(-10, -74), small=(42, -72), lid=(50, -100, 2.6), legs=(((-31, -56), (-38, -4)), ((-20, -52), (-22, 0)), ((38, -50), (40, 1)), ((47, -54), (56, 0))), eyes=.6, brow=0., mouth=.5, slosh=5, s1=(-4, -21), s2=(10, -20), ant=((-16, -38), (6, -38)), drops=((-48, -30, 2.4), (-60, -8, 1.8)), boil=.35), dict(pot=(5, 0, -.08), body=(0, 1, -.06), claw=(-26, -50, -.3, .3), elb=(-20, -64), small=(36, -70), lid=(38, -93, 3.3), legs=LEGS, eyes=.8, brow=.6, mouth=0., slosh=-3, s1=(-11, -18), s2=(3, -22), ant=((-32, -30), (-18, -36)), drops=((-54, -1, 2.4), (-66, -1, 1.8)), boil=.5), dict(pot=(2, 0, .03), body=(0, 0, 0.), claw=(-29, -47, -.45, .2), elb=(-24, -61), small=(31, -68), lid=(30, -84, .5), slosh=1, s1=(-9, -20), s2=(5, -22), ant=BASE['ant'], drops=(), boil=.7), dict(pot=(0, 0, 0.), lid=(28, -84, .34), small=(30, -68), slosh=0, brow=.5, boil=.86), None)
HT[3]['lid'], HT[4]['lid'] = (38, -92, .15), (30, -84, .42)
def hurt(i): return idle(0) if i == 6 else figure(**HT[i])
FLOP = ((-42., -26.), (-60., 0.)), ((-33., -22.), (-46., 1.)), ((35., -23.), (50., 1.)), ((44., -27.), (62., 0.))
LIMP = ((-36., -12.), (-58., 0.)), ((-31., -8.), (-46., 1.)), ((33., -9.), (50., 1.)), ((38., -13.), (61., 0.))
DT = steps(BASE, dict(HT[0]), dict(HT[1]), dict(pot=(8, 0, -.14), body=(0, -2, -.1), claw=(-26, -64, .3, 1.3), elb=(-16, -76), small=(34, -80), lid=(20, -108, 2.2), legs=LEGS, eyes=1.15, brow=-.8, mouth=1.1, slosh=5, s1=(-13, -20), s2=(8, -23), ant=((-30, -34), (24, -38)), drops=((-50, -20, 2.4), (-66, -1, 1.8), (-38, -54, 1.8)), boil=.35), dict(pot=(6, 0, .10), body=(2, 8, .1), cin=1, claw=(-12, -72, 1.4, 1.3), elb=(-10, -58), small=(26, -72), lid=(18, -106, 2.9), legs=FLOP, eyes=1., s1=(-10, -18), s2=(6, -20), slosh=-4, foam=.7, drops=((-32, -40, 2.4), (36, -44, 1.8), (-66, -1, 1.8)), boil=.48), dict(pot=(5, 0, -.05), body=(1, 19, 0.), claw=(-9, -66, 1.6, 1.), elb=(-9, -48), small=(20, -62), lid=(16, -102, 3.14), legs=LIMP, eyes=.7, s1=(-7, -17), s2=(4, -17), ant=((-24, -20), (18, -22)), foam=.9, slosh=3, drops=((-40, -1, 2.4), (44, -1, 2.2)), boil=.58),
    dict(pot=(5, 0, .03), body=(1, 60, 0.), claw=(-7, -60, 1.8, 1.2), elb=(-7, -40), small=(16, -38), lid=(14, -98, 3.0), ant=((0, 0), (0, 0)), foam=1.1, slosh=-1, boil=.68), dict(claw=(-6, -53, 1.35, .9), lid=(10, -92, 2.6), slosh=1, boil=.78), dict(claw=(-6, -42, 1.65, .2), lid=(7, -84, 1.6), foam=1., boil=.88), dict(claw=(-6, -30, 1.57, 0.), lid=(4, -66, .7), foam=.8, boil=.96, small=(5, -36)), dict(claw=(-6, -10, 1.57, 0.), cin=2, small=(4, -40), lid=(5, -47, .10), front=1, foam=.5, steam=0., drops=((-28, -48, 1.8), (38, -46, 1.6)), boil=.99), dict(lid=(5, -46.5, .05), foam=0., drops=()))
DT[2]['lid'], DT[3]['lid'], DT[4]['lid'], DT[5]['lid'], DT[6]['lid'], DT[7]['lid'], DT[8]['lid'] = (36, -104, .2), (32, -102, -.25), (26, -100, -.45), (20, -98, -.3), (14, -94, 0.), (10, -88, .3), (6, -68, .3)
def death(i):
    f = figure(**DT[min(i, len(DT) - 1)])
    if i in (9, 10, 11): k = i - 9; f.smoke([(CX + 5 + s * (20 + 8 * k) + 2 * j * s, GROUND - 50 - 9 * k - 5 * j, (5 - .8 * j) * (1 - .22 * k), .95) for s in (-1, 1) for j in range(3)], STEAM, seed=4)
    f.gone = {11: .10, 12: .27, 13: .47, 14: .68, 15: .90, 16: 9}.get(i, 0); return f
CLIPS = dict(idle=(idle, 24), attack=(attack, 10), cast=(cast, 12), hurt=(hurt, 7), death=(death, 17)); STRIKES = dict(attack=[5]); VOICE, LIGHT, BITS = 'chestcrab', HOT, CRAB
