"""Profesor de Nada: he knows more about nothing than anybody, and it shows, because he is nothing: a cap, a pair of glasses and a moustache that have not noticed. His eyes exist only through the lenses; his hands, only because of the chalk."""
import kit; CANVAS = (304, 172, 180, 154); kit.canvas(*CANVAS)
from kit import *
GOWN = ramp('1a0818', '46132e', '7c2242', 'b4404c', 'e6866a'); OCHRE = ramp('3e2010', '8e5a1e', 'd0962e', 'f6cc62'); SHIRT = ramp('4a4664', '9c98b0', 'dad6da', 'fffaf0'); TWEED = ramp('16141f', '33303e', '5a5560', '8e8684'); HAIR = ramp('3a3c50', '868a9e', 'ccd0d8', 'fbfcf8'); BLACK = ramp('0a0912', '1f1c30', '3e3a58', '6e6a90'); SLATE = ramp('0c2220', '16403a', '256052', '3f8a70'); WOOD = ramp('3a1c14', '7e4a26', 'c08a44', 'ecc07c'); DUSTY = ramp('5a5878', 'aaaac0', 'e2e2ea', 'ffffff')
CHALK = ramp('1f6a58', '46b08c', 'a8f0c4', 'effff0', 'ffffff')
PALETTE = GOWN + OCHRE + SHIRT + TWEED + HAIR + BLACK + SLATE + WOOD + DUSTY
#  head: where the head would be, its turn. e1, h1, g1: elbow, hand and angle of the arm of the chalk; ch: he has it; e2, sl: far elbow, and the slate (middle, turn); wr: what it says. k1, f1, k2, f2: knees and feet (x, y, turn). tail: how the gown flies; tas: the tassel. br: eyebrows; ey: eyes; mo: how the moustache speaks. ap: how far his things are from each other. fall: things that are already on the floor
BASE = dict(x=0., y=0., lean=0., sq=.95, wide=1., head=(-6., -82., 0.), e1=(30., -58.), h1=(30., -78.), g1=-1.75, ch=1, e2=(-21., -50.), sl=(-34., -45., -.10), wr=0, k1=(-7., -17.), f1=(-10., 0., 0.), k2=(8., -18.), f2=(13., 0., 0.), tail=(0., 0.), tas=0., br=0., ey=(.9, .9), mo=0., ap=0., fall=None, t=0., empty=0., rec=0.)
def figure(**kw):
    p = dict(BASE); p.update(kw); f = Fig(); t = p['t']; at = bend(p['x'], p['y'], p['lean'], p['sq'], p['wide'], tall=84.); P = lambda *L: [at(q) for q in L]; tx, ty = p['tail']; anyw = np.ones_like(f.solid); void = p['empty']
    T = lambda x, y, k=1.: (x + tx * k * max(0, (y + 58) / 58) ** 1.4, y - ty * k * max(0, (y + 58) / 58) ** 1.4)
    # gown, the half that falls behind him
    f.form(P((-8, -66), (10, -66), (20, -56), T(27, -38), T(31, -20), T(43, -8), T(33, -10), T(28, -3.6), T(18, -8), T(12, -4), T(4, -9), T(-4, -5, .7), T(-10, -10, .5), T(-14, -30, .3), (-13, -50)), GOWN, 9, -.24)
    def leg(k, ft, hip, lo):                                       # thin as a stork's, with the crease ironed
        x, y, a = ft; an = (x + 2, y - 5); f.form(P((hip[0] - 5.4, hip[1]), ((hip[0] + k[0]) / 2 - 5, (hip[1] + k[1]) / 2), (k[0] - 4.2, k[1] - 1), ((k[0] + an[0]) / 2 - 3.6, (k[1] + an[1]) / 2 + 1), (an[0] - 3.8, an[1] + .6), (an[0] + 3.6, an[1] + .6), ((k[0] + an[0]) / 2 + 3, (k[1] + an[1]) / 2), (k[0] + 4, k[1] + 1), ((hip[0] + k[0]) / 2 + 5, (hip[1] + k[1]) / 2), (hip[0] + 5.6, hip[1])), TWEED, 4, lo + .06)
        for z in (.3, .62): f.stroke(P((hip[0] + (k[0] - hip[0]) * z - 4, hip[1] + (k[1] - hip[1]) * z + .6), (hip[0] + (k[0] - hip[0]) * z + 4, hip[1] + (k[1] - hip[1]) * z - .6)), TWEED[3], .45); f.stroke(P((k[0] + (an[0] - k[0]) * z - 3, k[1] + (an[1] - k[1]) * z + .4), (k[0] + (an[0] - k[0]) * z + 3, k[1] + (an[1] - k[1]) * z - .4)), TWEED[3], .45)
        f.stroke(P((hip[0] - .6, hip[1] + 2), (k[0] - .8, k[1]), (an[0] - .6, an[1])), TWEED[1], .7)
    def shoe(ft, lo):
        x, y, a = ft; o = at((x, y)); c, s = math.cos(a), math.sin(a); B = lambda *L: [(o[0] + i * c - j * s, min(GROUND + .4, o[1] + i * s + j * c)) + tuple(z) for i, j, *z in L]
        f.form(B((6, -5), (6.4, .4, 1), (-13, .4), (-17, -1.6), (-12, -3.4), (-4, -5.6), (0, -7), (4, -7)), BLACK, 3, lo + .12); f.form(B((5.4, -7.6), (6, -3), (0, -1.8), (-5, -3.4), (-1.6, -7.6)), SHIRT, 2, lo + .04); [f.stroke(B((3.4 - z, -6), (3.4 - z, -5.6)), BLACK[1], .6) for z in (0, 2.6)]; f.stroke(B((-13, -2.2), (-8, -3)), BLACK[3], .6)
    if void < .5: leg(p['k2'], p['f2'], (5, -33), -.20)
    shoe(p['f2'], -.18)
    if void < .5: leg(p['k1'], p['f1'], (-3, -33), .02)
    shoe(p['f1'], .04)
    # far arm and its slate
    X0, Y0 = at(p['sl'][:2]); sa = p['sl'][2]; cs, ss = math.cos(sa), math.sin(sa); S = lambda *L: [(X0 + a * cs - b * ss, min(GROUND + .4, Y0 + a * ss + b * cs)) + tuple(z) for a, b, *z in L]
    def hand(h, a, lo, hold):                                      # what you see is the chalk on it
        c, s = math.cos(a), math.sin(a); B = lambda *L: [(h[0] + i * c - j * s, h[1] + i * s + j * c) for i, j in L]
        if hold == 1: f.limb(B((1, -.6), (12.6, -2)), (1.7, 1.6), OCHRE, .3, n=14)                               # the stick
        for j, l in (((-2.6, 7.4), (-.8, 7.6), (1., 7.2), (2.6, 6)) if hold else ((-3.2, 9.4), (-1.1, 10.8), (1.1, 10.4), (3, 8.6))): f.limb(B((1, j), (1 + l * .5, j * 1.15), (l * (.62 if hold else 1), j * (1. if hold else 1.4))), (1.7, 1.6, 1.2), DUSTY, lo + .04, n=12, line=DUSTY[0])
        f.form(B((-2.6, -3), (2.6, -3.6), (4, 0), (2.6, 3.4), (-2.6, 3)), DUSTY, 2, lo + .06); f.limb(B((0, -2.6), (3, -5), (5.4, -4.4)), (1.5, 1.4, 1.1), DUSTY, lo + .12, n=10, line=DUSTY[0])
    def sleeve(s0, e, w, lo, bell):                                # a doctor's sleeve: half of it is for show
        a, b, d = at(s0), at(e), w; u = math.atan2(d[1] - b[1], d[0] - b[0]); n = (-math.sin(u), math.cos(u)); z = 1 if n[1] + .35 * n[0] * (1 if b[0] > a[0] else -1) > 0 else -1; L = (n[0] * z, n[1] * z); u2 = math.atan2(b[1] - a[1], b[0] - a[0]); m = (math.sin(u2), -math.cos(u2)); m = m if m[1] < 0 else (-m[0], -m[1])
        g = (d[0] * .72 + b[0] * .28, d[1] * .72 + b[1] * .28); c0 = ((a[0] + b[0]) / 2, (a[1] + b[1]) / 2); sag = (g[0] * .4 + b[0] * .6 + L[0] * 5 + tx * .2, max(b[1], g[1]) + bell - ty * .2); void < .7 and f.limb([b, d], (3.4, 2.8), SHIRT, lo, n=14)
        f.form([(a[0] - 3, a[1] - 5), (c0[0] + m[0] * 5, c0[1] + m[1] * 5), (b[0] - L[0] * 4.4, b[1] - L[1] * 4.4), (g[0] - L[0] * 4.6, g[1] - L[1] * 4.6), (g[0] + L[0] * 5, g[1] + L[1] * 5), ((g[0] + sag[0]) / 2 + L[0] * 2, (g[1] + sag[1]) / 2 + 1), sag + (1,), (b[0] * .5 + c0[0] * .5 - m[0] * 7, b[1] * .5 + c0[1] * .5 - m[1] * 7), (a[0] + 2, a[1] + 8), (a[0] - 5, a[1] + 3)], GOWN, 6, lo + .04)
        f.stroke([(g[0] - L[0] * 4.2, g[1] - L[1] * 4.2), (g[0] + L[0] * 4.6, g[1] + L[1] * 4.6), ((g[0] + sag[0]) / 2 + L[0] * 1.4, (g[1] + sag[1]) / 2 + 1), sag], OCHRE[2 if lo > -.1 else 1], 1.); f.stroke([(a[0], a[1] + 2), (c0[0], c0[1] + 2), (b[0] + L[0], b[1] + L[1] + 1)], GOWN[1 if lo > -.1 else 0], .9)
    hs = S((12, 3))[0]; sleeve((-11, -60), p['e2'], (hs[0] + 3, hs[1]), -.16, 9)
    f.slab(S((-13.6, -11), (-13.6, 11), (12.6, 11), (12.6, -11)), WOOD, .66, .2, .2); f.slab(S((-11.4, -8.8), (-11.4, 8.8), (10.4, 8.8), (10.4, -8.8)), SLATE, .42, .2, .24, line=WOOD[0]); q = S((11.6, -9.8))[0]; f.flat(np.hypot(X - q[0], Y - q[1]) < 1, WOOD[0])
    du, dv = (X - X0) * cs + (Y - Y0) * ss + .5, -(X - X0) * ss + (Y - Y0) * cs; face = (np.abs(du) < 10.4) & (np.abs(dv) < 8.6); w = p['wr']; f.flat(face & (np.abs(dv + du * .3 - 5) < 2.4) & CHECK, SLATE[3])
    if w in (0, 1): f.flat(face & (np.abs(np.hypot(du / .74, dv) - 5.6) < .95), DUSTY[3])
    if w == 1: f.flat(face & (np.abs(du + dv * .8) < .8) & (np.abs(dv) < 7.6), DUSTY[3])
    if w == 2: f.flat(face & ((np.abs(du - dv) < 1.2) | (np.abs(du + dv) < 1.2)) & (np.abs(dv) < 5.6), DUSTY[3])
    if w == 3: f.flat(face & (((np.abs(np.hypot(du, dv + 3) - 3) < .8) & ((dv < -2.6) | (du > 0))) | ((np.abs(du) < .8) & (dv > 0) & (dv < 2.6)) | (np.hypot(du, dv - 5) < 1.1)), DUSTY[3])
    if void < .7: f.form([(hs[0] - 5, hs[1] - 3.4), (hs[0] + 2, hs[1] - 4), (hs[0] + 4, hs[1]), (hs[0] + 2, hs[1] + 4), (hs[0] - 5, hs[1] + 3.6)], DUSTY, 2, -.04); [f.stroke([(hs[0] - 5, hs[1] - 1.6 + 2 * k), (hs[0] - .6, hs[1] - 1.6 + 2 * k)], DUSTY[1], .5) for k in range(3)]
    # chest: a waistcoat full of himself, and of nobody
    f.form(P((-11, -64), (-15, -54), (-15.6, -44), (-12, -34), (-7, -29, 1), (-3, -32), (2, -29, 1), (9, -34), (12, -48), (9, -64)), OCHRE, 9, .04)
    f.stroke(P((-7, -58), (-8, -45), (-5.4, -31)), OCHRE[0], .8); [f.orb(*at((-9.4 - .6 * math.sin(k * 1.1), -54 + 6.4 * k)), 1.2, 1.2, BLACK, .3) for k in range(4)]; f.stroke(P((-9.6, -42), (-4, -38), (2, -41)), SHIRT[3], .6); f.stroke(P((1, -42), (7, -43)), OCHRE[0], .7); [f.stroke(P((x, -60 + abs(x) * .3), (x + .6, -34)), OCHRE[1], .45) for x in (-1.6, 2.6)]
    # the neck, where there is nothing
    f.form(P((-10, -72), (-12, -66), (-7, -59), (-2, -57), (4, -61), (6, -68), (3, -73)), SHIRT, 3, .02); q = at((-3.4, -70)); m = np.hypot((X - q[0]) / 7., (Y - q[1]) / 3.4) < 1; f.part(m, BLACK, np.zeros_like(X) + .1, line=SHIRT[3]); f.flat(m & (Y < q[1] - 1), SHIRT[0])
    b = 3 * p['mo']; f.form(P((-7, -63), (-14, -66 - b * .3), (-13, -59), (-7, -61), (-1, -58), (0, -65 - b * .3)), SLATE, 2, .26); f.orb(*at((-7, -62)), 1.8, 1.8, SLATE, .3)
    # gown in front: two falls open over the waistcoat, with their velvet band
    f.form(P((3, -69), (13, -67), (21, -57), T(24, -40), T(27, -22), T(31, -7), T(24, -11), T(19, -5), T(13, -11), (9, -26), (7, -44), (5, -58)), GOWN, 8, .02); f.stroke(P((4.6, -67), (7.4, -48), (10, -28), T(14, -12)), OCHRE[2], 1.1); f.form(P((-12, -68), (-17, -62), (-18.6, -48), T(-19, -28, .4), T(-20, -10, .5), T(-15.4, -13, .5), (-14, -30), (-14.6, -48), (-10, -62)), GOWN, 4, .04); f.stroke(P((-10.6, -65), (-14.4, -48), (-14, -30), T(-15.4, -13, .5)), OCHRE[2], .9)
    for a, c_, d in (((15, -55), (17, -34), (19, -10)), ((20, -52), (22, -34), (26, -12))): f.stroke(P(a, T(*c_), T(*d)), GOWN[1], 1.); f.stroke([(x + 1.6, y) for x, y in P(a, T(*c_), T(*d))], GOWN[4], .5)
    def near():
        h = at(p['h1']); sleeve((12, -61), p['e1'], h, .06, 13); void < .7 and hand(h, p['g1'], .06, p['ch'])
    if p['h1'][1] < -60: near()
    # head: every thing in its place and nothing among them
    hx_, hy_, hr = p['head']; HO = at((hx_, hy_)); lr = hr + p['lean'] * .006
    def place(n, d):
        z = (p['fall'] or {}).get(n)
        if z: ox, oy, r_ = CX + z[0], GROUND + z[1], z[2]
        else: ox, oy, r_ = HO[0] + d[0] * p['ap'], HO[1] + d[1] * p['ap'], lr + d[2] * p['ap']
        c, s = math.cos(r_), math.sin(r_); return lambda *L: [(ox + a * c - b * s, min(GROUND + .4, oy + a * s + b * c)) + tuple(k) for a, b, *k in L]
    H1, H2, GL, MO, CA = place('h1', (-11, 2, -.5)), place('h2', (12, 0, .6)), place('gl', (-7, -3, -.35)), place('mo', (-6, 9, .5)), place('cap', (6, -17, .5))
    f.form(H2((11, -10), (15, -11), (20, -7), (23, -3), (19, -1), (22, 4), (17, 4), (17, 8), (13, 5), (13, -2)), HAIR, 3, .0); f.stroke(H2((14, -8), (18, -5), (18, -2)), HAIR[1], .6); f.stroke(H2((15, 0), (17, 2), (17, 5)), HAIR[1], .6)
    f.form(H1((-17, -9), (-20, -8), (-23, -3), (-20.6, 0), (-22, 5), (-18, 3), (-17.4, -3)), HAIR, 3, .02); f.stroke(H1((-19, -6), (-20, -2)), HAIR[1], .6)
    b, m_ = p['br'], p['mo']; k = 1.6 * m_
    f.form(MO((-4, 7.4), (-9, 6.6 + k), (-14, 10 + k * 1.4), (-18, 7.4 + k), (-15.6, 12.6 + k * 1.4), (-8, 13 + k), (-3.6, 11), (1, 13.4 + k), (9, 12.6 + k * 1.2), (13, 7 + k), (8, 9.8 + k), (2, 6.6 + k)), HAIR, 3, .08); f.stroke(MO((-3.8, 8), (-3.7, 11)), HAIR[1], .7); f.stroke(MO((-6, 9 + k * .5), (-10, 9.4 + k), (-13, 11.4 + k)), HAIR[1], .5); f.stroke(MO((-1, 9 + k * .5), (3, 9.4 + k), (7, 11 + k)), HAIR[1], .5)
    f.form(MO((-6., 17 + k * 2), (-1.6, 17 + k * 2), (-2.4, 20 + k * 2), (-4.6, 24 + k * 2, 1)), HAIR, 2, .06) if not p['fall'] or 'mo' in p['fall'] else None
    for n, (e, R) in enumerate(((-9.6, 5.2), (4.4, 5.8))):
        q = GL((e, -2))[0]; q = (round(q[0]) + .5, round(q[1]) + .5); d = np.hypot(X - q[0], Y - q[1]); f.part(d < R + 1.1, BLACK, np.where(X + Y < q[0] + q[1], .7, .3), dith=0); f.flat(d < R, SLATE[0]); o = p['ey'][n]
        if o > .1:
            z = 1 if n == 0 else -1; g = (np.hypot((X - q[0]) / (R - 1), (Y - q[1]) / ((R - 1) * min(1, o))) < 1) & (Y - q[1] > -(R - 1) + 2.4 * max(0, b) + .5 * b * z * (X - q[0])); f.glow(np.where(g, 1.02 - .3 * d / R, 0), CHALK); pu = (np.abs(X - q[0] + 1.) < 1.1) & (np.abs(Y - q[1]) < 1.6 * min(1, o) + .3); f.flat(pu, BLACK[0])
        elif o > -.5: f.stroke([(q[0] - R * .6, q[1]), (q[0], q[1] + 1.2), (q[0] + R * .6, q[1])], CHALK[1], .6)
        f.stroke([(q[0] - R * .6, q[1] - R * .45), (q[0] - R * .2, q[1] - R * .78)], DUSTY[3], .55)
        if not p['fall']: z = 1 if n == 0 else -1; f.form(GL((e - 4.8, -11 - (b * z) * 1.2), (e - 1, -13 - .4 * abs(b)), (e + 4.8, -11 + (b * z) * 1.2), (e + 4, -9 + (b * z) * 1.2), (e, -10.4), (e - 4, -9 - (b * z) * 1.2)), HAIR, 2, .14)
    f.stroke(GL((-3.6, -2.6), (-2.4, -3.4), (-1.4, -3)), BLACK[2], .8, inside=anyw); f.stroke(GL((11, -3), (15, -4)), BLACK[2], .7, inside=anyw)
    f.form(CA((-11.4, -19), (-12, -15.4), (-5, -14), (4, -14), (10, -16), (9.6, -20)), BLACK, 3, .0); f.stroke(CA((-11.4, -16), (-5, -14.8), (4, -14.8), (9.4, -16.6)), GOWN[3], .8); f.slab(CA((-23, -20), (-2, -15.4), (21, -20.6), (0, -25.6)), BLACK, .66, .3, -.2); f.stroke(CA((-23, -19.4), (-2, -14.8), (21, -20)), BLACK[0], .8); f.stroke(CA((-21.6, -20.4), (0, -25)), BLACK[3], .5)
    z = p['tas'] if not p['fall'] else 0; a, c_, d = CA((-1, -20.6), (-17 - .4 * z, -18.4), (-20 - 2 * z, -11 + .5 * abs(z))); f.orb(a[0], a[1], 1.4, 1., OCHRE, .3); f.stroke([a, c_, d], OCHRE[2], .7, inside=anyw); f.form([(d[0] - 1, d[1] - 1), (d[0] + 1, d[1] - 1), (d[0] + 2.2 - z * .5, d[1] + 6), (d[0] - 2.4 - z * .5, d[1] + 6)], OCHRE, 2, .2)
    if p['h1'][1] >= -60: near()
    f.p = p; return f
def idle(i):
    t, b, l, l2, l3 = sway(i); say = max(0., math.sin(tau * 4 * t)) * (.12 < t < .62); u = tau * 2 * t                      # he explains it twice, in case somebody has understood
    return figure(t=t, y=.8 + .8 * b if 3 < i < 18 else 0., sq=.95 + .010 * b, lean=.9 * l2, head=(-6 - .5 * l2, -82 - .8 * say, .035 * l2), h1=(30 - 2.4 * math.sin(u) * (.1 < t < .62), -78 - 1.6 * say), g1=-1.75 - .22 * math.sin(u) * (.1 < t < .62), e1=(30, -58 + .5 * l), sl=(-34, -45 + .8 * l2, -.10 + .04 * l2), wr=1 if 12 <= i < 21 else 0, tail=(1.4 * l3, .8 * l3), tas=1.1 * l3, br=-.5 * say + (.8 if i in (18, 19, 20) else 0), mo=.7 * say, ey=((.08, .08) if i == 8 else (.5, .5) if i in (7, 9) else (.55, 1.) if i in (18, 19, 20) else (.9, .9)))
AT = steps(BASE, None, dict(t=.06, lean=4, e1=(28, -56), h1=(33, -74), g1=-1.2, br=.5, ey=(.8, .7), sl=(-34, -47, -.05), tail=(-1, 0), tas=-.8), dict(t=.12, x=3, lean=9, sq=.93, e1=(30, -58), h1=(43, -71), g1=-.7, k1=(-15, -28), f1=(-18, -11, .25), br=1., ey=(.25, 1.), sl=(-36, -52, .05), tail=(-3, 1), tas=-1.6), dict(t=.18, x=6, lean=13, sq=.96, e1=(31, -65), h1=(44, -80), g1=-.8, k1=(-18, -35), f1=(-22, -18, .45), br=1.4, ey=(.12, 1.05), sl=(-37, -57, .14), tail=(-5, 2), tas=-2.2),
    dict(t=.24, x=-12, lean=-9, sq=.97, e1=(27, -84), h1=(9, -109), g1=-2.7, k1=(-17, -20), f1=(-27, -3, .28), k2=(10, -18), f2=(20, 0, -.2), ey=(1., 1.), mo=.8, sl=(-32, -40, -.3), tail=(9, 6), tas=2.4), dict(t=.3, x=-24, lean=-23, sq=.89, wide=1.03, e1=(-15, -57), h1=(-40, -52), g1=2.95, ch=0, k1=(-15, -18), f1=(-22, 0, 0.), k2=(12, -19), f2=(27, 0, -.5), mo=1.5, br=1.2, sl=(-19, -30, .5), tail=(18, 11), tas=3., ap=.10, wr=2), dict(t=.38, lean=-19, h1=(-39, -50), mo=.6, tail=(11, 5), tas=1., ap=.04),
    dict(t=.5, x=-15, lean=-5, sq=.93, wide=1., e1=(30, -50), h1=(33, -66), g1=-1.3, k1=(-9, -17), f1=(-14, 0, 0.), k2=(9, -18), f2=(17, 0, -.1), mo=0., br=-.6, sl=(-34, -52, -.06), tail=(-3, 0), tas=-1.6, ap=0.), dict(t=.7, x=-7, lean=3, sq=.95, e1=(31, -54), h1=(31, -72), g1=-1.7, ch=1, k1=BASE['k1'], f1=(-10, 0, 0.), k2=BASE['k2'], f2=(13, 0, 0.), br=.6, ey=(.6, .9), sl=(-35, -49, -.1), tail=(-2, 0), tas=-.6), dict(t=.88, x=-2, lean=1, h1=(30, -77), e1=(30, -57), g1=-1.75, br=.1, ey=(.9, .9), sl=(-34, -46, -.1), wr=0, tail=(1, 0), tas=.4))
def attack(i):
    f = idle(0) if i == 0 else figure(**AT[i])
    if i == 5:                                                     # the chalk goes where years of practice send it
        x0, y0, x1, y1 = CX - 82, GROUND - 47, CX - 112, GROUND - 42; f.glow(np.where((X > x1) & (X < x0) & (np.abs(Y - y0 - (y1 - y0) * (x0 - X) / (x0 - x1)) < .5 + 1.5 * np.clip((x0 - X) / (x0 - x1), 0, 1)), .85, 0) * (~f.solid), CHALK); f.glow(blast(x1, y1, 21, 1.1, 6) * (~f.solid), CHALK)
        for j in range(5): a = 2. + j * .55; f.limb([(x1 + 17 * math.cos(a), y1 + 15 * math.sin(a)), (x1 + 21 * math.cos(a), y1 + 19 * math.sin(a))], (1.4, 1.2), OCHRE, .3, n=8)
    if i in (6, 7): f.smoke([(CX - 112 + 13 * math.cos(j * 2.2) * (1 + .3 * (i - 6)), GROUND - 44 - 9 * math.sin(j * 1.7) - 4 * (i - 6), (6.6 - 1.2 * (j % 3)) * (1 if i == 6 else .6), 1.05) for j in range(6)], DUSTY, seed=3 + i)
    return f
CT = steps(BASE, None, dict(t=.08, lean=-2, br=.6, ey=(.6, .6), sl=(-31, -48, .06), head=(-7, -81, -.08), h1=(18, -72), e1=(27, -54), g1=-2.2), dict(t=.16, lean=2, br=-.6, mo=1., ey=(1., 1.), h1=(8, -92), e1=(20, -72), g1=-2.6, head=(-5, -82, .05), tas=1.), dict(t=.24, lean=-3, e1=(-4, -70), h1=(-28, -92), g1=2.95, mo=.2, br=.4, sl=(-26, -36, .1), wr=3, tas=-.6), dict(t=.32, h1=(-30, -88), mo=1.), dict(t=.4, h1=(-30, -81), mo=.1, lean=-4), dict(t=.48, h1=(-30, -74), mo=1.1, br=.9), dict(t=.56, h1=(-30, -67), mo=.1, lean=-5), dict(t=.64, h1=(-29, -60.5), mo=1.1, br=1.2, ey=(.7, 1.)), dict(t=.76, lean=3, sq=.93, e1=(27, -46), h1=(41, -53), g1=-.5, ch=0, br=-1., mo=.4, ey=(1.05, 1.05), sl=(-38, -46, -.35), tas=.8, head=(-6, -80, .14)), dict(t=.88, lean=1, sq=.95, e1=(30, -56), h1=(31, -75), g1=-1.6, ch=1, br=-.2, mo=0., ey=(.9, .9), sl=(-35, -45, -.15), wr=0, tas=.3, head=(-6, -82, .03)), None)
def cast(i):
    if i in (0, 11): return idle(0)
    f = figure(**CT[i])
    if 4 <= i <= 8:                                                # the roll: all absent
        x0, y0, n = CX - 79, GROUND - 100, i - 3; k = {8: .7}.get(i, 1.); hot = np.zeros_like(X); dx, dy = X - x0, Y - y0; box_ = (dx > 0) & (dx < 41) & (dy > 0) & (dy < 50); hot[box_ & ((dx < 1) | (dx > 40) | (dy < 1) | (dy > 49))] = .3; hot[(dx > 9) & (dx < 32) & (np.abs(dy - 4.5) < .6)] = .5
        for j in range(5):
            y = 12.5 + j * 8; m = (dx > 4) & (dx < 25 - 4 * (j % 3)) & (np.abs(dy - y - 1.3 * np.sin(dx * (1.1 + .13 * j) + j) * np.cos(dx * .5 + j)) < .75); hot[m] = .42 if j >= n else .62
            if j < n: m = (np.abs(dx - 34) < 3.4) & ((np.abs(dx - 34 - dy + y) < .8) | (np.abs(dx - 34 + dy - y) < .8)); hot[m] = 1. if j == n - 1 else .72
        f.glow(hot * k * (~f.solid), CHALK)
    return f
HT = steps(BASE, dict(t=.1, x=8, lean=12, sq=.93, ap=.7, e1=(30, -62), h1=(42, -76), g1=-1., ch=0, sl=(-30, -52, .3), k1=(-10, -22), f1=(-15, -6, .3), br=-1.2, ey=(1.1, 1.1), mo=1., tail=(-6, 2), tas=-2, wr=3), dict(t=.2, x=15, lean=17, sq=.91, ap=1.15, h1=(44, -82), sl=(-29, -56, .42), k1=(-12, -25), f1=(-19, -10, .4), tail=(-9, 4)), dict(t=.35, x=14, lean=7, sq=.93, ap=.85, e1=(29, -56), h1=(36, -68), sl=(-32, -50, .1), k1=BASE['k1'], f1=(-10, 0, 0.), br=-.6, tail=(4, 0), tas=1.6), dict(t=.5, x=9, lean=-2, sq=.93, ap=.45, h1=(12, -66), e1=(26, -48), g1=-2.4, br=.8, ey=(.8, .8), mo=.2, sl=(-34, -46, -.1), tail=(3, 0)), dict(t=.65, x=5, lean=0, sq=.95, ap=.16, h1=(22, -74), e1=(29, -54), g1=-2., br=1., mo=0., tail=(-1, 0), tas=-.5, wr=0), dict(t=.85, x=1, ap=.03, h1=(29, -78), e1=(30, -58), g1=-1.8, ch=1, br=.4, ey=(.9, .9), tail=(0, 0), tas=0.), None)
def hurt(i): return idle(0) if i == 6 else figure(**HT[i])
F0 = dict(cap=(-2., -78., 0.), gl=(-6., -78., 0.), mo=(-6., -78., 0.), h1=(-6., -78., 0.), h2=(-6., -78., 0.))
F1 = dict(cap=(-3., -60., -.10), gl=(-7., -58., .10), mo=(-9., -72., -.15), h1=(-14., -70., -.4), h2=(4., -70., .4))
F2 = dict(cap=(-2., -40., .12), gl=(-14., -34., .25), mo=(-2., -64., .22), h1=(-24., -52., -.9), h2=(16., -54., .9))
F3 = dict(cap=(0., -18., -.08), gl=(-16., -8., .30), mo=(-14., -54., -.25), h1=(-30., -32., -1.3), h2=(24., -34., 1.3))
F4 = dict(cap=(3., -4., .12), gl=(-14., -7., .12), mo=(-2., -45., .25), h1=(-36., -14., -1.5), h2=(28., -14., 1.5))
F5 = dict(cap=(3., -2., .10), gl=(-13., -5., .06), mo=(-16., -36., -.22), h1=(-38., -4., -1.5), h2=(30., -4., 1.5))
F6 = dict(F5, mo=(-6., -28., .16)); F7 = dict(F5, mo=(-14., -20., -.10)); F8 = dict(F5, mo=(-12., -16., .0))
DT = steps(BASE, dict(HT[0]), dict(HT[1]), dict(t=.3, x=12, lean=5, sq=.94, ap=.4, e1=(27, -46), h1=(18, -66), g1=-2., k1=BASE['k1'], f1=(-10, 0, 0.), br=-1., ey=(1., 1.), mo=0., sl=(-33, -48, .1), tail=(3, 0), tas=1, wr=3), dict(t=.38, x=11, lean=1, sq=.95, ap=.05, h1=(12, -62), e1=(25, -44), g1=-2.5, ey=(.7, .7), br=-1.2, tail=(0, 0), tas=0.), dict(t=.45, ap=0., fall=F0, ey=(.35, .35), sq=.92, h1=(25, -34), e1=(24, -50), g1=1.7, sl=(-34, -40, -.2), wr=0), dict(t=.52, fall=F1, empty=.6, ey=(.12, .12), sq=.72, wide=1.04, h1=(22, -30), e1=(24, -44), g1=1.9, sl=(-35, -38, -.5)), dict(t=.6, fall=F2, empty=1., ey=(0., 0.), sq=.50, wide=1.1, h1=(26, -20), e1=(24, -40), sl=(-37, -28, -.3), tail=(2, 3)), dict(t=.68, fall=F3, ey=(-1., -1.), sq=.33, wide=1.17, h1=(30, -12), e1=(26, -34), sl=(-40, -33, -.12), tail=(4, 2), f1=(-12, 0, 0.), f2=(18, 0, 0.)), dict(t=.76, fall=F4, sq=.23, wide=1.23, sl=(-41, -47, 0.)), dict(t=.84, fall=F5, sq=.20, wide=1.25, sl=(-41, -55, 0.)), dict(t=.92, fall=F6), dict(t=1., fall=F7), dict(fall=F8), dict(fall=F8))
def death(i):
    f = figure(**DT[min(i, len(DT) - 1)])
    if i in (7, 8, 9): f.smoke([(CX + 14 + 34 * math.cos(j * 1.9), GROUND - 3 - (4 + 3 * (i - 7)) * abs(math.sin(j * 2.3)), (5.4 - (j % 3)) * (1.1 - .25 * (i - 7)), 1.) for j in range(7)], DUSTY, seed=i)
    f.gone = {11: .10, 12: .27, 13: .47, 14: .68, 15: .90, 16: 9}.get(i, 0); return f
CLIPS = dict(idle=(idle, 24), attack=(attack, 10), cast=(cast, 12), hurt=(hurt, 7), death=(death, 17)); STRIKES = dict(attack=[5]); VOICE, LIGHT, BITS = 'plaguedoctor', CHALK, DUSTY
