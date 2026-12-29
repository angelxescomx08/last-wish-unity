"""Medialuna Gruñona: you woke him up. He is only going to talk to you. What he has behind his back is nothing."""
import kit; CANVAS = (276, 164, 166, 142); kit.canvas(*CANVAS)
from kit import *
MOON = ramp('3a2a52', '7c6478', 'c0a27c', 'ead494', 'fbf0c0', 'fffdea'); BED = ramp('1c1e4e', '34489c', '6a92dc', 'aed4f6'); WOOL = ramp('4a4672', '9a98c0', 'dcdcea', 'ffffff'); TARTAN = ramp('3c0c24', '8a1c34', 'd03c40', 'f08058'); SKY = ramp('1c2a6a', '4470c8', '86bcf4', 'd4f0ff', 'ffffff'); DARK = ramp('0c0a1e', '1c1838', '342e5c')
PALETTE = MOON + BED + WOOL + TARTAN + DARK
#  roll: he rocks on his back like a cradle. hand, fing: the hand that scolds and where its finger points; s, w: elbow and wrist of the arm with the slipper, back: whether it is behind him, sl: how the slipper is turned; cap: how the cap hangs (its last two points), pull: how far down he has pulled it; f1, f2: near and far foot
BASE = dict(x=0., y=3., lean=0., sq=1., wide=1., roll=0., jaw=.12, eye=.62, brow=.6, look=(-1., .2), nose=0., hand=(-41., -20.), el=(-26., -11.), fing=-2.75, s=(26., -38.), w=(35., -25.), back=1, sl=-.72, cap=((33., -84.), (41., -64.)), pull=0., f1=(17., 0.), f2=(-5., 0.), ecl=0., shut=0.)
def figure(**kw):
    p = dict(BASE); p.update(kw); f = Fig(); at = bend(p['x'], p['y'], p['lean'], p['sq'], p['wide'], tall=90, dip=.06); P = lambda *L: [at(q) for q in L]; rk = about((3, -44), p['roll']); K = lambda *L: P(*[rk(q) for q in L])
    def slipper():
        x, y = at(p['w']); a = p['sl']; c, s = math.cos(a), math.sin(a); Q = lambda *L: [(x + q[0] * c - q[1] * s, min(GROUND + .5, y + q[0] * s + q[1] * c)) + tuple(q[2:]) for q in L]          # it is held by the heel, and points where a says
        f.form(Q((-9, 2), (-9, 5.4), (4, 7.6), (18, 7.4), (32, 7), (36, 3), (20, 0), (6, 0)), MOON, 2, -.12)          # crepe sole
        f.form(Q((-9, 3.4), (-10, -1), (-4, -3), (6, -1.4), (14, 0), (14, 4), (4, 4.6)), WOOL, 3, .05); f.stroke(Q((-6, .8), (4, 1.6), (12, 2)), WOOL[1], .8); m = f.form(Q((12, 4.6), (12, -2), (17, -6.4), (26, -6.6), (33, -3), (35.4, 2.6), (30, 5.2)), TARTAN, 5, .10)
        u, v = (X - x) * c + (Y - y) * s, -(X - x) * s + (Y - y) * c; f.flat(m & (((u + 40) % 7 < 1.1) | ((v + 40) % 6 < 1.)), TARTAN[0]); f.flat(m & (((u + 43.4) % 7 < .9) | ((v + 43) % 6 < .8)), TARTAN[3])
        f.form(Q((10, 4.4), (10, -2), (15.6, -8.4), (18.4, -6.4), (14.4, -1), (13.6, 4.6)), WOOL, 2, .10); q = Q((25.6, -7.2))[0]; f.orb(q[0], q[1], 3., 2.8, WOOL, .16)
    def hold():                                                    # his fist round the heel
        x, y = at(p['w']); a = p['sl']; c, s = math.cos(a), math.sin(a); Q = lambda *L: [(x + q[0] * c - q[1] * s, y + q[0] * s + q[1] * c) + tuple(q[2:]) for q in L]; f.form(Q((-5, -4), (1, -6), (5, -3), (5, 5), (1, 8.4), (-5, 7)), MOON, 3, .06); [f.stroke(Q((-1, k * 3.4 - 3), (4.6, k * 3.4 - 2.6)), MOON[1], .6) for k in range(1, 4)]
    def arm():
        s0, e, w = rk((21, -39)), p['s'], p['w']; A = P(s0, e, ((e[0] + w[0]) / 2, (e[1] + w[1]) / 2 - 1), w); f.limb(A, (7.4, 5.8, 5., 3.8), MOON, .0, n=60)
    if p['back']: slipper(); hold() if p['back'] == 1 else None          # 2: he has let go of it
    # legs: pyjamas, one slipper on and one foot bare (the other slipper is busy)
    def leg(hip, ft, lo, bare):
        a, b = at(hip), (CX + p['x'] * .6 + ft[0], GROUND - ft[1]); m, q, d = f.limb([a, ((a[0] + b[0]) / 2 + 2, (a[1] + b[1]) / 2), (b[0] + 1, b[1] - 6)], (9, 8, 6.), WOOL, lo, n=30); f.ink(m & ((q * 4.2) % 1 < .5), BED, .62 + lo - .3 * d); x, y = b
        if bare:
            f.form([(x - 11, y - 1), (x - 10, y - 4.4), (x - 3, y - 7), (x + 5, y - 6), (x + 6, y - 1), (x - 2, y + .4)], MOON, 3, lo); [f.orb(x - 11.4 + k * 2.7, y - 2 - .4 * k, 2.1, 2. - .15 * k, MOON, lo + .1) for k in range(4)]
        else: f.form([(x - 13, y), (x - 13, y - 5), (x - 6, y - 8.4), (x + 1, y - 6), (x + 7, y - 5), (x + 7, y)], TARTAN, 4, lo + .04); f.form([(x - 5, y - 7.4), (x, y - 9), (x + 7, y - 7), (x + 7, y - 3), (x, y - 3.6)], WOOL, 2, lo + .05); f.orb(x - 9, y - 7.4, 2.6, 2.4, WOOL, lo + .1); f.slab([(x - 14, y - 1.4), (x - 14, y + .4), (x + 7.6, y + .4), (x + 7.6, y - 1.4)], DARK, .4)
    leg(rk((1, -18)), p['f2'], -.14, False); leg(rk((14, -18)), p['f1'], .02, True)
    # the arm that scolds comes out from behind his chin
    h = p['hand']; ha = p['fing']; hp = at(h); f.limb([at(rk((-4, -24))), at(p['el']), hp], (5.6, 5., 4.), MOON, -.14, n=26); fl = -1 if math.cos(ha) < 0 else 1; V = lambda *L: [(hp[0] + u * math.cos(ha) - fl * v * math.sin(ha), hp[1] + u * math.sin(ha) + fl * v * math.cos(ha)) for u, v in L]
    # the moon: a crescent seen from the side, all nose and chin
    j = p['jaw'] * 9; n_ = p['nose']; sh = lambda x, y: (x + .3 * j, y + j)
    face = [(-20, -80, 1), (-17, -74), (-13, -67), (-15, -61), (-13, -56.6), (-20, -51 + n_), (-27, -44.4 + n_), (-26.4, -40 + n_), (-20, -39.4 + n_), (-11, -40.4), (-14.6, -36.4), (-11, -33.4), sh(-5, -32.8), sh(-12.4, -31), sh(-11.4, -27.6), sh(-9, -25.6), sh(-20, -27), sh(-31, -34) + (1,), sh(-29, -22)]
    B = f.form(K(*face, sh(-18, -13), (0, -9.6 + .3 * j), (16, -12.6), (28, -23), (33.6, -39), (32.6, -56), (24, -70), (10, -80), (-6, -82)), MOON, 15, .05, .16)
    tone = lambda m, lo: f.ink(m & B, MOON, relief(B, 15) + lo, .5)
    for x, y, r_ in ((22, -58, 6.4), (27, -38, 5), (12, -24, 4.4), (10, -66, 3.6), (18, -45, 3.), (0, -17, 2.8), (29, -50, 2.4)):          # craters
        q = K((x, y))[0]; d = np.hypot(X - q[0], (Y - q[1]) * 1.1); tone(d < r_, -.20); tone((d >= r_ - 1.2) & (d < r_ + .4) & (X - q[0] + Y - q[1] > 0), .16); tone((d >= r_ - 1.2) & (d < r_ + .2) & (X - q[0] + Y - q[1] < -r_ * .8), -.36)
    if p['jaw'] > .2: f.flat(ring(K((-11, -34), (-5, -35.2), (2, -31.6), sh(-2, -32), sh(-10, -31))) & B, DARK[0]); f.teeth(K((-10.4, -34.4))[0], K((-1.4, -34.4))[0], 2, 3., WOOL, .95); f.teeth(K(sh(-9.4, -31))[0], K(sh(-4.4, -31.8))[0], 1, -3., WOOL, .9)
    else: f.stroke(K((-11, -33), (-4, -33.2), (1, -29.8)), MOON[0], .9, B)
    for L, c in ((((3, -37), (7, -32), (5, -25)), 1), (((8, -38), (12, -32), (10, -25)), 2), (((-17, -40 + n_), (-12, -43), (-10, -47)), 1)): f.stroke(K(*L), MOON[c], .8, B)
    f.stroke(K((-24, -47 + n_), (-19, -51 + n_), (-13, -56)), MOON[5], .9, B); q = K((-21.4, -42 + n_))[0]; f.flat(np.hypot((X - q[0]) / 1.7, Y - q[1]) < 1, MOON[1])
    # one eye, with all its bags
    q = K((-2.4, -53.6))[0]; o = p['eye']; pit = (np.hypot((X - q[0]) / 8.4, (Y - q[1]) / 6.8) < 1) & B; f.ink(pit, MOON, np.full((H, W), .24), .3); e = (np.hypot((X - q[0]) / 6.4, (Y - q[1]) / 5.2) < 1) & B; f.flat(e, DARK[0]); see = e & (Y - q[1] > 5.2 * (1 - 2 * o) + .16 * (X - q[0])); f.glow(np.where(see, .98 - .035 * np.hypot(X - q[0], Y - q[1]), 0), SKY); lx, ly = p['look']; f.norim |= pit
    if o > .15: f.flat(see & (np.hypot(X - q[0] - lx * 2.4, Y - q[1] - 1.4 - ly * 2) < 2.3), DARK[0]); f.glow(np.where(see & (np.abs(X - q[0] - lx * 2.4 + 1) + np.abs(Y - q[1] - .4 - ly * 2) < 1), .99, 0), SKY)
    tone(e & ~see, -.10); f.stroke(K((-8.6, -53.6 + 5.2 * (1 - 2 * o) - 1), (-2, -53.2 + 5.2 * (1 - 2 * o)), (4.6, -52.2 + 5.2 * (1 - 2 * o))), MOON[0], .8, B)
    for k in range(2): f.stroke(K((-8, -47.6 + 2.6 * k), (-2, -45.4 + 2.8 * k), (5, -48 + 3 * k)), MOON[1], .7, B)
    # what is left of the hand: a finger as long as a night without sleep
    f.form(V((-5, -4), (1, -5.6), (6, -4), (6.4, 3), (2, 6), (-4, 5)), MOON, 4, .02); f.limb(V((3, -3), (9, -3.6), (15, -2.6)), (2.6, 2.3, 1.7), MOON, .12, n=16, line=MOON[1]); [f.stroke(V((1.4 + .4 * k, -1 + 2.2 * k), (6, -.6 + 2.2 * k)), MOON[1], .6) for k in range(3)]; f.limb(V((-2, -4), (0, -8.4), (3, -11)), (2.3, 2.1, 1.6), MOON, .06, n=12, line=MOON[1])
    # the nightcap
    u = p['pull']; c1, c2 = p['cap']; S = [rk((-4, -83 + 22 * u)), rk((1, -88 + 12 * u)), rk((15, -90 + 3 * u)), c1, c2]; A = P(*S); m, q, d = f.limb(A, (15.4 + 3 * u, 13.4 + 5 * u, 9.6 + 5 * u, 6., 3.2), WOOL, .02, n=70); f.ink(m & ((q * 9.4) % 1 < .5), BED, .74 - .42 * d + .3 * (((X - A[0][0]) * LX + (Y - A[1][1]) * LY) / 40), .5); f.orb(A[-1][0] + .6, A[-1][1] + 4, 6.2, 5.8, WOOL, .1, tex=.5)
    f.limb(K((-24, -76 + 30 * u), (-10, -73 + 31 * u), (4, -74 + 28 * u), (17, -79 + 24 * u)), (4.2, 5., 5., 4.4), WOOL, .10, lambda q, d: .16 * np.sin(q * 60), n=40)
    b = p['brow']                                                  # and the eyebrow, over the wool
    if u < .4: f.form(K((-14, -60 + 1.6 * b), (-12, -64.6 + 1.4 * b), (-4, -65.6 - .4 * b), (6, -64.4 - 2. * b), (11, -61 - 3 * b, 1), (3, -60 - 1.2 * b), (-5, -59.6 + .4 * b)), WOOL, 3, .14)
    if not p['back']: arm(); slipper(); hold()
    k = p['ecl']
    if k > .05:                                                    # the hidden face comes round from behind and covers the other one
        q = K((3, -46))[0]; g = f.solid & (Y < GROUND) & ((X - q[0]) < -78 + 128 * k + 26 * np.sqrt(np.clip(1 - ((Y - q[1]) / 60) ** 2, 0, 1))); lum = f.rgb.astype(int).sum(-1) / 765.; f.rgb[g] = np.array(DARK + [BED[0]], np.uint8)[np.clip(lum * 4.2 + (BAYER - .5) * .6, 0, 3.99).astype(int)[g]]; f.lit &= ~g
        if u > .4: q = K((-7, -44))[0]; f.eye(q[0], q[1], 4.6, 2.6, SKY, 1., .2, DARK[0], look=(-1, 0)) if k > .8 else None
    f.p = p; return f
def idle(i):
    t, b, l, l2, l3 = sway(i); wag = math.sin(tau * 4 * t) if 3 <= i <= 14 else 0.; tap = {17: .16, 18: -.10, 19: .14, 20: -.06}.get(i, 0.)          # first he scolds, then what he has not got behind his back taps
    return figure(y=3 + .7 * b, sq=1 + .008 * b, lean=1.2 * l, roll=.030 * l2, hand=(-38 + 1.4 * wag, -20 - .8 * b - .8 * abs(wag)), el=(-26 + .4 * wag, -11 - .4 * b), fing=-2.75 + .24 * wag, w=(32 + 6 * tap, -25 - .6 * b), sl=-.80 + tap - .03 * l2, cap=((33 + .8 * l2, -84 - .6 * b), (41 + 2.6 * l3, -64 - 1.4 * l3)), jaw=.12 if not 3 <= i <= 14 else .30 + .22 * math.sin(tau * 3 * t + 1), eye={15: .3, 16: .02, 17: .35}.get(i, .62), look=(1.2, .3) if 18 <= i <= 21 else (-1, .2), brow=.6 + .2 * abs(wag), nose=.3 * l2)
AT = steps(BASE, None, dict(lean=4, sq=.98, roll=.05, hand=(-35, -21), w=(37, -29), sl=-.9, brow=1., eye=.8, cap=((34, -84), (45, -66))), dict(back=0, x=3, lean=8, sq=.95, roll=.10, hand=(-29, -26), el=(-22, -12), fing=-2.2, s=(33, -54), w=(43, -72), sl=-1.0, jaw=.3, cap=((36, -84), (50, -68))), dict(x=6, y=6, lean=13, sq=1.03, roll=.16, hand=(-25, -34), el=(-20, -16), fing=-1.9, s=(30, -72), w=(36, -98), sl=-.35, jaw=.8, eye=1., brow=1.3, cap=((38, -78), (54, -60)), f2=(-3, 3)),
    dict(x=-24, y=12, lean=-13, sq=1.02, roll=-.12, s=(22, -84), w=(-28, -97), sl=-2.5, hand=(-34, -10), el=(-24, -8), fing=2.6, jaw=1., cap=((36, -98), (58, -96)), f1=(38, 13), f2=(16, 7)), dict(x=-36, y=1, lean=-24, sq=.92, wide=1.03, roll=-.20, s=(-6, -20), w=(-58, -25), sl=2.68, hand=(-22, -8), el=(-14, -7), fing=2.2, jaw=.9, eye=.9, cap=((30, -98), (46, -108)), f1=(31, 0), f2=(4, 0)), dict(sq=.95, lean=-22, w=(-57, -23), sl=2.62, jaw=.4, eye=.7, cap=((32, -88), (46, -76))),
    dict(x=-20, y=4, lean=-4, sq=1., wide=1., roll=-.03, s=(34, -52), w=(42, -62), sl=-1.2, hand=(-30, -16), el=(-20, -10), fing=-2.9, jaw=.15, brow=.4, eye=.6, cap=((30, -82), (30, -62)), f1=(24, 0), f2=(2, 0)), dict(x=-8, y=3, lean=2, roll=.02, back=1, s=BASE['s'], w=(37, -31), sl=-.92, look=(.2, -1.), brow=-.7, eye=.8, jaw=.02, hand=(-36, -17), el=(-25, -10), cap=((34, -84), (46, -66)), f1=(19, 0), f2=(-3, 0)), dict(x=-2, lean=1, roll=.01, w=(33, -26), sl=-.82, brow=-.2, look=(-.4, -.6), eye=.7, hand=(-40, -19), cap=((33, -84), (42, -64)), f1=(17, 0), f2=(-5, 0)))
def attack(i):
    f = idle(0) if i == 0 else figure(**AT[i]); fr = ~f.solid
    was, was0 = f.solid.copy(), f.lit.copy()
    if i in (4, 5): [sweep(f, CX - 42, GROUND - 58 + 5 * k, 66 - 8 * k, 5.6 if i == 4 else 4.9, 4.0 if i == 4 else 2.9, 7., 1. if i == 4 else .75, SKY) for k in range(2)]; f.lit &= ~was | was0
    if i in (5, 6):                                                # it does not cut: it slaps
        k = (1., .55)[i - 5]; x0, y0 = CX - 112, GROUND - 12; a = np.arctan2(Y - y0, X - x0); d = np.hypot(X - x0, Y - y0); R = (17 + 15 * np.abs(np.cos(a * 4 + .3)) ** 5) * (1 if i == 5 else 1.2); f.glow(np.where(d < R, np.clip(1.15 - d / R, 0, 1) * k * 1.1, 0) * fr, SKY); dust(f, x0 + 6, GROUND - 1, 8, 28, 1.1 if i == 5 else .7, 3)
        if i == 5: sparks(f, [(x0 + 36 * math.cos(j * .8 + 2.4), y0 - 4 + 30 * math.sin(j * .8 + 2.4), 1.3) for j in range(7)], SKY)
    return f
CT = steps(BASE, None, dict(jaw=.9, eye=.15, brow=-.3, roll=.05, hand=(-32, -30), el=(-26, -14), fing=-1.9, cap=((34, -84), (43, -65))), dict(roll=.02, jaw=.2, eye=.5, brow=1., hand=(-31, -62), el=(-37, -34), fing=-.9, pull=.15, look=(-.2, -1.)), dict(sq=.96, roll=-.04, hand=(-29, -46), el=(-38, -26), pull=.62, eye=.3, cap=((32, -80), (42, -60))), dict(sq=.94, hand=(-31, -36), el=(-38, -20), pull=1., eye=0., ecl=.55, cap=((31, -76), (42, -56)), fing=-1.4), dict(sq=.98, ecl=1.05, roll=0., hand=(-40, -20), el=(-26, -11), fing=-2.75), dict(sq=1.01, roll=.03), dict(sq=1.0, roll=0.), dict(sq=.99, ecl=.62, roll=-.03), dict(ecl=0., pull=.7, hand=(-30, -44), el=(-37, -25), fing=-1.1, eye=.3), dict(ecl=0., pull=.1, sq=1., hand=(-35, -30), el=(-30, -15), fing=-2.2, eye=.55, roll=0., brow=.7, cap=((33, -84), (41, -63))), None)
def cast(i):
    if i in (0, 11): return idle(0)
    f = figure(**CT[i])
    if 4 <= i <= 8:
        k = (.35, .9, 1., .85, .4)[i - 4]; x0, y0 = CX + 3, GROUND - 49; d = np.hypot(X - x0, (Y - y0) * .92); a = np.arctan2(Y - y0, X - x0); R = 50 + (8 + 13 * k) * (.35 + .65 * np.abs(np.sin(a * 4.5 + .5 * math.sin(i))) ** 2 * (.6 + .4 * np.sin(a * 11 + i)))
        f.glow(np.where((d < R) & (Y < GROUND) & (CHECK | (d < 49)), np.clip(1.12 - (d - 34) / (R - 34), 0, 1) * (.20 + .60 * k) * (.72 + .4 * noise(np.cos(a) * 9 + 20, np.sin(a) * 9 + 20 + i, 5)), 0) * (~f.solid), SKY); sparks(f, [(x0 + 66 * math.cos(j * .9 + .2 * i), min(GROUND - 4, y0 + 58 * math.sin(j * .9 + .2 * i)), 1.2 if (i + j) % 2 else .8) for j in range(7) if math.sin(j * .9 + .2 * i) < .7], SKY)
    return f
HT = steps(BASE, dict(x=8, y=5, lean=13, roll=.24, jaw=1., eye=0., brow=-1., hand=(-36, -44), el=(-30, -24), fing=-2.0, w=(42, -34), sl=-.3, cap=((28, -92), (18, -108)), f2=(-6, 6), f1=(18, 0)), dict(x=15, y=7, lean=17, roll=.36, hand=(-32, -52), el=(-28, -28), w=(46, -32), sl=-.1, cap=((22, -98), (6, -110)), f2=(-10, 11), jaw=1.2), dict(x=13, y=3, lean=7, roll=.16, jaw=.5, eye=.9, hand=(-36, -30), el=(-28, -16), fing=-2.5, w=(38, -28), sl=-.6, cap=((38, -84), (50, -74)), f2=(-3, 0), brow=.4), dict(x=8, lean=0, roll=-.05, sq=.97, eye=.8, brow=1.4, jaw=.15, hand=(-40, -22), el=(-26, -12), fing=-2.9, sl=-.75, w=(35, -26), cap=((36, -80), (48, -58)), f1=(18, 0)), dict(x=4, roll=.02, sq=1., jaw=.4, brow=1.2, cap=((33, -84), (38, -63))), dict(x=1, roll=0., jaw=.2, brow=.9, cap=((33, -84), (42, -64)), fing=-2.75), None)
def hurt(i): return idle(0) if i == 6 else figure(**HT[i])
def zed(f, x, y, s, k):
    for a, b in (((-1, -1), (1, -1)), ((1, -1), (-1, 1)), ((-1, 1), (1, 1))): f.glow(np.where(tube([(x + a[0] * s, y + a[1] * s), (x + b[0] * s, y + b[1] * s)], (.8, .8), 14)[0], k, 0), SKY)
DT = steps(BASE, dict(HT[0]), dict(HT[1]), dict(x=11, y=3, lean=5, roll=.12, jaw=.4, eye=.5, brow=-.6, hand=(-34, -26), el=(-28, -14), fing=-2.4, w=(38, -24), sl=-.5, cap=((36, -84), (47, -68)), f1=(18, 0), f2=(-4, 0), look=(-.4, .8)), dict(x=9, lean=6, roll=.18, sq=1.03, jaw=1.2, eye=.05, brow=-1., hand=(-30, -36), el=(-28, -18), fing=-1.9), dict(jaw=1.35, roll=.22, sq=1.04, eye=0.), dict(x=8, sq=.97, roll=.30, jaw=.5, eye=.2, hand=(-30, -18), el=(-24, -11), fing=2.6, w=(40, -14), sl=.1, back=2, brow=-.5, cap=((40, -78), (52, -56))),
    dict(x=7, y=-1, sq=1., lean=0, roll=.68, jaw=.2, eye=.1, w=(50, -6), sl=.05, cap=((52, -66), (62, -44)), f1=(10, 0), f2=(-14, 0), hand=(-28, -10), el=(-22, -9)), dict(x=5, y=-10, roll=1.18, eye=0., cap=((60, -46), (66, -26)), w=(56, 6), sl=0., f1=(-10, 0), f2=(-32, 0), hand=(-20, -6), el=(-10, -10), brow=-.7), dict(x=4, y=-12.5, roll=1.42, cap=((62, -38), (68, -20)), jaw=.35, w=(57, 9)), dict(roll=1.34, jaw=.1, cap=((62, -40), (68, -20))), dict(roll=1.38, jaw=.3), dict(roll=1.34, jaw=.1), dict(roll=1.37, jaw=.3))
def death(i):
    f = figure(**DT[min(i, len(DT) - 1)])
    if i in (8, 9): dust(f, CX + 6, GROUND - 1, 9, 40, 1. if i == 8 else .6, 3)
    if i >= 9:
        for k in range(3): u = ((i - 9) * .22 + k * .33) % 1; zed(f, CX + 22 - 30 * u + 5 * math.sin(u * 7), GROUND - 74 - 34 * u, 2. + 3 * u, .95 - .4 * u)
    f.gone = {11: .10, 12: .27, 13: .47, 14: .68, 15: .90, 16: 9}.get(i, 0); return f
CLIPS = dict(idle=(idle, 24), attack=(attack, 10), cast=(cast, 12), hurt=(hurt, 7), death=(death, 17)); STRIKES = dict(attack=[5]); VOICE, LIGHT, BITS = 'mourner', SKY, MOON
