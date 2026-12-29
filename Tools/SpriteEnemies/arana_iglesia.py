"""Araña de Campanario: a very devout old spider. She wears the bell as a skirt, her Sunday mantilla (she wove it herself), and she never puts the needles down."""
import kit; CANVAS = (264, 176, 158, 156); kit.canvas(*CANVAS)
from kit import *
PAT = ramp('0b1a20', '17393f', '2a635f', '4f9684', '8fcbaa', 'd4f0cc'); BRONZE = ramp('26120f', '64351c', 'a86a2a', 'e0a648', 'ffe6a0'); FUR = ramp('10060e', '2c0f1e', '541c2c', '86343a', 'c2664e'); SILK = ramp('3c3c62', '7a7ca6', 'b8bed8', 'e6eaf4', 'ffffff'); FANG = ramp('3a1a10', 'b88a4a', 'ffe8b0'); DARK = ramp('07060d', '141322', '232338'); EYE = ramp('4a0a38', 'b01e62', 'ff5c86', 'ffd2d0', 'ffffff'); WEBL = ramp('2e3f78', '5a78b8', '9cc0ea', 'e4f6ff', 'ffffff')
PALETTE = PAT + BRONZE + FUR + SILK + FANG + DARK
#  bell: how the bell is moved and how far it swings; clap: the clapper, always late; near, far: feet of the legs of each side, (x, lift); knee: how high the knees go; head: move and turn; h1, h2: her two hands; n1, n2: where each needle points; knit: how long the piece she knits is and how it sways
BASE = dict(bell=(0., 0., 0.), clap=0., left=((-22., 0.), (-37., 0.), (-50., 0.)), right=((20., 0.), (35., 0.), (48., 0.)), knee=0., head=(0., 0., 0.), eyes=.85, jaw=.1, brow=0., h1=(-37., -52.), h2=(-19., -49.), e1=(-27., -64.), e2=(-3., -44.), n1=-1.02, n2=-2.14, knit=(22., 0.), veil=0., thread=0., yarn=1, t=0., web=0.)
def figure(**kw):
    p = dict(BASE); p.update(kw); f = Fig(); bx, by, br = p['bell']; B = about((0, -40), br, (bx, by + 3)); P = lambda *L: [(CX + q[0], GROUND + q[1]) + tuple(q[2:]) for q in L]; Q = lambda *L: P(*[B(q) for q in L]); kn = p['knee']
    if p['thread'] > 0:                                            # the thread she goes up by
        a = Q((6, -100))[0]; g = (np.abs(X - a[0] - .8 * np.sin(Y * .2)) < .8) & (Y < a[1] + 6) & (Y > 3) & ((Y > 26) | CHECK) & ((Y > 12) | (Y.astype(int) % 3 == 0)); f.glow(np.where(g, .7, 0), WEBL)
    def leg(root, foot, k, lo, sg):                                # it climbs out of the bell, breaks high and comes down to a point: thick and hairy above, a needle below
        a = Q(root)[0]; b = P((foot[0], -.6 - foot[1]))[0]; K = (a[0] + (b[0] - a[0]) * .70 + sg * (3 - kn * .3), min(a[1], GROUND - 18) - k - kn); d = math.atan2(K[1] - a[1], K[0] - a[0]); n = (math.sin(d) * sg, -math.cos(d) * sg); m = ((a[0] + K[0]) / 2, (a[1] + K[1]) / 2); z = (K[0] + (b[0] - K[0]) * .30 + sg * 2.6, K[1] + (b[1] - K[1]) * .34)
        for u, l in ((.3, 4.4), (.55, 5.4), (.8, 5.)): q = (a[0] + (K[0] - a[0]) * u + n[0] * 3, a[1] + (K[1] - a[1]) * u + n[1] * 3); f.slab([(q[0] - 1.6, q[1] + .8), (q[0] + 1.6, q[1] + .8), (q[0] + n[0] * l + sg * 1.4, q[1] + n[1] * l)], FUR, .5 + lo)
        f.limb([K, z, b], (2.3, 2.5, 1.5, .7), FUR, lo - .02, lambda q, d: .42 * (np.abs(q - .34) < .07) + .42 * (np.abs(q - .68) < .05), n=34)
        for u, l in ((.18, 4.), (.45, 3.4)): q = curve([K, z, b], u); f.slab([(q[0] + sg * 1, q[1] - 1.6), (q[0] + sg * 1, q[1] + 1.4), (q[0] + sg * (2 + l), q[1] - l * .7)], FUR, .4 + lo)
        f.form([(a[0] - n[0] * 2, a[1] - n[1] * 2), (m[0] - n[0] * 2.6, m[1] - n[1] * 2.6), (K[0] - n[0] * 1.6, K[1] - n[1] * 1.6 + 1), (K[0] + sg * 2.4, K[1] + .6), (K[0] + n[0] * 2, K[1] + n[1] * 2 - .6), (m[0] + n[0] * 3.8, m[1] + n[1] * 3.8), (a[0] + n[0] * 2.6, a[1] + n[1] * 2.6)], FUR, 4, lo + .06, .4, 2)
    # what is seen inside the bell: the dark, the clapper and the thread that comes out
    if by < 14: f.flat(ring(Q((-25, -23), (-14, -18.6), (0, -17), (14, -18.6), (25, -23), (14, -28), (-14, -28))), DARK[1])
    for (r, ft, k, lo) in (((-15, -24), p['left'][2], 27, -.10), ((-13, -22), p['left'][1], 14, -.02), ((-10, -21), p['left'][0], 3, .04)): leg(r, ft, k, lo, -1)
    for (r, ft, k, lo) in (((15, -24), p['right'][2], 27, -.16), ((13, -22), p['right'][1], 14, -.08), ((10, -21), p['right'][0], 3, -.02)): leg(r, ft, k, lo, 1)
    c = p['clap']; q0 = Q((0, -30))[0]; q1 = (q0[0] + 13 * math.sin(c), q0[1] + 17 * math.cos(c))
    if by < 14: f.limb([q0, q1], (1.2, 1.4), BRONZE, -.16, n=12); f.orb(q1[0], q1[1], 3.6, 3.8, BRONZE, .02); f.orb(q1[0] + math.sin(c) * 4, q1[1] + 4.4, 1.5, 1.6, BRONZE, .0)
    # the comb and what is behind the head: the mantilla, woven like a web
    hx_, hy_, hr = p['head']; H_ = about((-4, -76), hr + br * .35, (bx + hx_ - 34 * math.sin(-br) * 1., by + hy_ + 4)); K = lambda *L: P(*[H_(q) for q in L]); v = p['veil']; w = lambda k, a=1.: a * math.sin(tau * (p['t'] + k)); sag = lambda x, y, k=0.: (x + v * (y + 100) * .22 + w(k, .7), y - abs(v) * (y + 100) * .10)
    comb = K((-3, -88), (-10, -97), (-9, -103), (-4, -104), (-1, -107.4), (4, -106), (9, -107.6), (12, -104), (17, -102.6), (17, -96), (13, -88)); f.form(comb, BRONZE, 4, -.06)
    for x, y in ((-5, -99.6), (-.6, -102.6), (4.4, -102.4), (9, -102.4), (13.2, -98.6)): q = K((x, y))[0]; f.flat(np.hypot((X - q[0]) / 1.5, (Y - q[1]) / 2.) < 1, BRONZE[0])
    top = K((4, -99))[0]; hem = [sag(-12, -62, .1), sag(-5, -55, .2), sag(4, -58, .3), sag(12, -52, .4), sag(20, -56, .5), sag(27, -51, .6), sag(31, -59, .7)]
    vm = f.form(K((-6, -95), (4, -100), (14, -95), sag(20, -88, .1), sag(25, -76, .3), *[q + (1,) for q in hem[::-1]], sag(-14, -72, .1), (-11, -88)), SILK, 7, -.02)
    for q in hem: f.stroke([top, ((top[0] + K(q)[0][0]) / 2 + 1.6, (top[1] + K(q)[0][1]) / 2 - .6), K(q)[0]], SILK[1], .68, vm)
    for u in (.42, .68, .9): L = [(top[0] + (K(q)[0][0] - top[0]) * u, top[1] + (K(q)[0][1] - top[1]) * u + (1.6 if k % 2 else 0)) for k, q in enumerate(hem)]; f.stroke(L, SILK[1], .68, vm)
    # far arm
    def arm(sh, e, h, lo):
        a, b, c_ = Q(sh)[0], P((bx + e[0], by + e[1]))[0], P((bx + h[0], by + h[1]))[0]; d = math.atan2(b[1] - a[1], b[0] - a[0]); n = (-math.sin(d), math.cos(d)); n = n if n[1] > 0 else (-n[0], -n[1]); m = ((a[0] + b[0]) / 2, (a[1] + b[1]) / 2)
        f.limb([b, ((b[0] + c_[0]) / 2, (b[1] + c_[1]) / 2 + 1), c_], (2., 1.9, 1.1), FUR, lo, lambda q, d: .42 * (np.abs(q - .5) < .09), n=26)
        f.form([(a[0] - n[0] * 2.4, a[1] - n[1] * 2.4), (m[0] - n[0] * 2.8, m[1] - n[1] * 2.8), (b[0] - n[0] * 2, b[1] - n[1] * 2), (b[0] + (b[0] - a[0]) * .10, b[1] + (b[1] - a[1]) * .10), (b[0] + n[0] * 1.8, b[1] + n[1] * 1.8), (m[0] + n[0] * 3.4, m[1] + n[1] * 3.4), (a[0] + n[0] * 3, a[1] + n[1] * 3)], FUR, 4, lo + .04, .4, 6)
        for u in (.35, .7): q = (a[0] + (b[0] - a[0]) * u - n[0] * 2.2, a[1] + (b[1] - a[1]) * u - n[1] * 2.2); f.slab([(q[0] - 1.4, q[1] + .8), (q[0] + 1.4, q[1] + .8), (q[0] - n[0] * 4.4, q[1] - n[1] * 4.4)], FUR, .55 + lo)
    arm((-6, -66), p['e1'], p['h1'], -.08)
    # the bell: old bronze gone green, worn to the metal where the clapper and the hands have been
    m = f.form(Q((-6, -67), (-12, -63.6), (-14.4, -56), (-15.4, -46), (-18.6, -36), (-24.6, -29), (-27, -23.4, 1), (-14, -26), (0, -27), (14, -26), (27, -23.4, 1), (24.6, -29), (18.6, -36), (15.4, -46), (14.4, -56), (12, -63.6), (6, -67)), PAT, 13, .02, .30, 3)
    band = lambda y, h, wd, r, lo: f.form(Q((-wd, y), (-wd * .5, y + 1.6 - 3), (0, y - 2), (wd * .5, y + 1.6 - 3), (wd, y), (wd, y + h), (wd * .5, y + h - 1.4), (0, y + h - 2), (-wd * .5, y + h - 1.4), (-wd, y + h)), r, 3, lo, cut=grow(m))
    band(-27.6, 4.6, 27, BRONZE, .08); f.stroke(Q((-25, -28.2), (-13, -29.8), (0, -30.4), (13, -29.8), (25, -28.2)), PAT[0], .7)
    for y, wd in ((-39.6, 17.), (-59, 13.4)): f.stroke(Q((-wd, y), (-wd * .5, y - 1.4), (0, y - 1.8), (wd * .5, y - 1.4), (wd, y)), PAT[0], .7, m); f.stroke(Q((-wd, y - 1.6), (-wd * .5, y - 3), (0, y - 3.4), (wd * .5, y - 3), (wd, y - 1.6)), PAT[4], .8, m)
    for x, y, z in ((-9, -53, 2.6), (-3, -50, 2.), (12, -56, 2.4), (10, -34, 2.6), (-14, -35, 2.2)): q = Q((x, y))[0]; g = ball(q[0], q[1], z * 1.5, z)[0] & m & (noise(X * .5, Y * .5, 11) > .32); f.flat(g, BRONZE[2]); f.flat(g & (np.hypot(X - q[0] + .8, Y - q[1] + .8) < z * .6), BRONZE[3])
    f.slab(Q((6.6, -51), (9.6, -51), (9.6, -39), (6.6, -39)), BRONZE, .62, .2); f.slab(Q((3.4, -47.8), (12.4, -47.8), (12.4, -45), (3.4, -45)), BRONZE, .66, .2, line=BRONZE[0])          # its cross
    f.stroke(Q((17, -26), (14, -33), (16, -38), (12.6, -44)), PAT[0], .8); f.stroke(Q((14, -33), (10, -36)), PAT[0], .6)                                                  # and its crack
    f.stroke(Q((-10.6, -61), (-12, -52), (-14, -43), (-18, -34)), PAT[5], .7, m)
    # head: a ball of hair with eight eyes, two of them behind glasses
    for x, y in ((-13, -67), (-8, -63), (-1, -62), (6, -64), (10, -68)): f.form(K((x - 3.4, y - 5), (x + 3.4, y - 5), (x + .6 + w(.2, .5), y + 3.4, 1)), FUR, 2, -.02)
    j = p['jaw']
    h = f.form(K((-15.4, -76), (-14, -84), (-7, -90), (2, -90.6), (9, -86), (12, -78), (9, -69), (1, -65), (-8, -65.6), (-13.6, -70)), FUR, 9, .04, .34, 5)
    for x, y, d in ((11, -83, .4), (12, -77, .8), (-12.8, -86, -2.4), (-7.6, -90, -1.9), (8, -88, -.6)): q = K((x, y))[0]; f.slab([(q[0] - 1, q[1] - 1), (q[0] + 1, q[1] + 1), (q[0] + 4.4 * math.cos(d), q[1] + 4.4 * math.sin(d))], FUR, .4)
    for x, sg, lo in ((-3.4, 1, -.06), (-9.6, -1, .1)):            # two fat jaws, each with its hook
        o = sg * j * 4; f.form(K((x + o - 3.2, -71), (x + o + 3, -71), (x + o + 2.8, -65), (x + o + .4, -62.6), (x + o - 2.6, -64.6)), FUR, 3, .10 + lo); f.form(K((x + o - 1.2, -64.4), (x + o + 1.6, -64.4), (x + o * 1.2 + .6 - sg * .4, -60.4 + j), (x + o * .6 - sg * 1.8, -57.6 + 2 * j, 1), (x + o - 1.4, -61)), FANG, 2, .1)
    for x, y, z in ((-12.6, -80.4, 1.3), (-7.4, -85.2, 1.5), (-1, -86, 1.5), (6.4, -81.6, 1.5), (7.6, -76.4, 1.2)): q = K((x, y))[0]; f.eye(q[0], q[1], z + .5, z + .4, EYE, p['eyes'], 0, FUR[0], cut=h)
    for x, z in ((-9.8, 3.3), (.6, 3.9)):
        q = K((x, -76.6))[0]; f.flat(np.hypot(X - q[0], Y - q[1]) < z + 1.5, BRONZE[3]); f.flat((np.hypot(X - q[0], Y - q[1]) < z + 1.5) & (X - q[0] + Y - q[1] > 1), BRONZE[2]); f.flat(np.hypot(X - q[0], Y - q[1]) < z + .4, FUR[0]); f.eye(q[0], q[1], z, z, EYE, p['eyes'], .3 * p['brow'] * (1 if x < -5 else -1), FUR[0], look=(-1.2, .9)); f.flat((np.abs(X - q[0] + 1.) < .8) & (np.abs(Y - q[1] - .6) < 1.5 * min(1, p['eyes'])), FUR[0])
    f.stroke(K((-6, -77.4), (-4.6, -78.2), (-3.6, -77.6)), BRONZE[3], .6); f.stroke(K((5.6, -77.6), (11, -79)), BRONZE[2], .55)
    # the mantilla falls over the forehead
    f.form(K((-13.4, -84.4, 1), (-10, -92), (-4, -95.4), (4, -98), (12, -94), (15.4, -86), (16, -76, 1), (12.6, -81), (10, -86, 1), (5.6, -86.4), (1, -90, 1), (-4, -88), (-8, -90.4, 1)), SILK, 3, .02); f.stroke(K((-11, -88), (-4, -92.6), (4, -93.6), (11, -90)), SILK[1], .6); f.stroke(K((-7, -90), (-1, -95), (3, -97.4)), SILK[1], .5); f.stroke(K((4, -91), (4.6, -97.4)), SILK[1], .5); f.stroke(K((12.6, -86), (9.6, -93), (5, -97.4)), SILK[1], .5)
    # her knitting: a strip of web that grows from the needles
    a, b = P((bx + p['h1'][0], by + p['h1'][1]))[0], P((bx + p['h2'][0], by + p['h2'][1]))[0]; L_, sw = p['knit']; nd = lambda q, an, u: (q[0] + math.cos(an) * u, q[1] + math.sin(an) * u)
    if L_ > 1:                                                     # her knitting: a strip of web that hangs from the needles and is never finished
        xm, ym = (a[0] + b[0]) / 2, (a[1] + b[1]) / 2; wd = 6.4; n = 6; lf = [(xm - wd - (1. if k % 2 else 0) + sw * (k / n) ** 1.5 * 8, ym - 2 + L_ * k / n) for k in range(n + 1)]; rg = [(xm + wd + (1. if k % 2 else 0) + sw * (k / n) ** 1.5 * 8, ym - 2 + L_ * k / n) for k in range(n + 1)]
        z = f.form(lf + [((lf[-1][0] * (1 - u) + rg[-1][0] * u), lf[-1][1] + v_) for u, v_ in ((.17, 3), (.34, 0), (.5, 3.4), (.67, 0), (.84, 3))] + rg[::-1], SILK, 3, .06, soft=False)
        for k in range(1, n + 1): f.stroke([lf[k], ((lf[k][0] + rg[k][0]) / 2, lf[k][1] + 2), rg[k]], SILK[1], .5, z)
        for u in (.25, .5, .75): f.stroke([(lf[k][0] + (rg[k][0] - lf[k][0]) * u, lf[k][1]) for k in range(n + 1)], SILK[1], .5, z)
    arm((9, -58), p['e2'], p['h2'], .10)
    for q, an in ((a, p['n1']), (b, p['n2'])): f.slab([nd(nd(q, an, -5), an + 1.57, 1.), nd(nd(q, an, -5), an - 1.57, 1.), nd(nd(q, an, 18), an - 1.57, .8), nd(q, an, 22), nd(nd(q, an, 18), an + 1.57, .8)], SILK, .74); q_ = nd(q, an, -6); f.orb(q_[0], q_[1], 2.1, 2.1, BRONZE, .1)
    for q in (a, b): f.orb(q[0], q[1], 2.7, 2.4, FUR, .12)
    f.p = p; return f
def idle(i):
    t, b, l, l2, l3 = sway(i); s, z = math.sin(tau * 4 * t), math.cos(tau * 4 * t); tap = max(0, math.sin(tau * 2 * t)) if .55 < t < .95 else 0          # four stitches a breath, and one foot that keeps time
    return figure(bell=(.5 * l, .9 * b, .018 * l2), clap=.28 * l3, head=(-.5 * l2, .5 * l, -.03 * l2 + (.09 if 14 <= i <= 19 else 0)), h1=(-37 + 1.2 * s, -52 + .8 * z), h2=(-19 - 1.2 * z, -49 + 1.2 * s), n1=-1.02 + .10 * z, n2=-2.14 + .10 * s, e1=(-27 + .4 * s, -64 + .5 * l), e2=(-3 - .4 * z, -44 + .6 * s), knit=(22 + 1.4 * l, .16 * l3), veil=.10 * l3, t=t, left=((-22, 3.4 * tap), (-37, 0), (-50, 0)), knee=.8 * b, jaw=.1 + .22 * max(0, math.sin(tau * 3 * t)), eyes={8: .4, 9: .08, 10: .5}.get(i, .85))
AT = steps(BASE, None,
    dict(bell=(4, 1, .10), clap=-.3, head=(1, 1, .06), h1=(-31, -56), h2=(-17, -54), n1=-1.5, n2=-1.9, e1=(-25, -66), e2=(-1, -47), brow=.5, veil=-.06, knit=(20, .4)),
    dict(bell=(9, 0, .24), clap=-.7, head=(2, 1, .10), h1=(-25, -66), h2=(-11, -68), n1=-2.5, n2=-2.6, e1=(-24, -56), e2=(6, -58), brow=1., eyes=1., left=((-26, 13), (-42, 7), (-50, 0)), right=((26, 0), (40, 0), (52, 0)), jaw=.5, veil=-.2, knit=(18, .8), knee=2),
    dict(bell=(13, -2, .38), clap=-1., head=(2, 0, .10), h1=(-29, -74), h2=(-15, -62), n1=-2.86, n2=-2.96, e1=(-19, -60), e2=(9, -54), left=((-30, 30), (-46, 19), (-49, 0)), right=((30, 0), (43, 0), (55, 0)), jaw=.9, eyes=1.15, veil=-.3, knit=(17, 1.1), knee=4),
    dict(bell=(-16, -3, -.26), clap=.5, head=(-5, 1, -.06), h1=(-49, -57), h2=(-37, -53), n1=3.10, n2=3.16, e1=(-33, -68), e2=(-14, -52), left=((-52, 9), (-66, 5), (-62, 0)), right=((12, 0), (28, 0), (44, 0)), jaw=1.1, brow=1.4, veil=.45, knit=(18, 2.4), knee=0),
    dict(bell=(-28, 2, -.44), clap=1.2, head=(-7, 4, -.08), h1=(-52, -40), h2=(-41, -37), n1=2.86, n2=2.98, e1=(-37, -56), e2=(-18, -40), left=((-58, 0), (-74, 0), (-82, 0)), right=((-4, 0), (14, 0), (33, 0)), jaw=1.3, veil=.6, knit=(17, 2.6), knee=-3),
    dict(bell=(-26, 3, -.38), clap=.2, head=(-6, 4, -.06), h1=(-46, -42), h2=(-36, -39), jaw=.9, veil=.3, knit=(19, 1.)),
    dict(bell=(-17, 1, -.16), clap=-.8, head=(-3, 2, .02), h1=(-33, -52), h2=(-23, -49), n1=-2.7, n2=-2.7, e1=(-26, -64), e2=(-7, -44), left=((-40, 6), (-54, 0), (-66, 0)), right=((2, 0), (20, 0), (38, 0)), jaw=.4, brow=.6, eyes=.9, veil=-.15, knit=(21, -.6), knee=0),
    dict(bell=(-8, 0, .05), clap=.5, head=(0, 1, .06), h1=(-34, -54), h2=(-20, -51), n1=-1.5, n2=-2.0, e1=(-26, -65), e2=(-3, -45), left=((-28, 0), (-46, 6), (-58, 0)), right=((12, 0), (27, 4), (43, 0)), jaw=.2, brow=.2, veil=-.2, knit=(22, -.4)),
    dict(bell=(-2, 0, .03), clap=-.25, head=(0, 0, .02), h1=(-37, -53), h2=(-19, -50), n1=-1.1, n2=-2.1, left=((-23, 0), (-39, 0), (-53, 4)), right=((18, 0), (33, 0), (46, 0)), brow=0., eyes=.85, veil=-.05, knit=(22, .1), jaw=.1))
def ding(f, k, seed=0):                                            # the bell rings: two broken rings of sound behind it
    x, y = CX + AT[5]['bell'][0], GROUND - 44; d = np.hypot((X - x) / 1.12, Y - y); an = np.arctan2(Y - y, X - x)
    for q, w_ in ((34 + 13 * k, 1.5), (43 + 17 * k, 1.)): f.glow(np.where((np.abs(d - q) < w_) & (np.sin(an * 5 + seed + q) > -.25) & (Y < GROUND - 10), .8 - .28 * k, 0) * (~f.solid), WEBL)
def attack(i):
    f = idle(0) if i == 0 else figure(**AT[i])
    if i == 4: [f.glow(tube([(CX - 34 + 10 * k, GROUND - 62 + 6 * k), (CX - 66 + 6 * k, GROUND - 62 + 7 * k), (CX - 92 + 4 * k, GROUND - 56 + 7 * k)], (.3, 1.2, .3), 30)[0] * .7 * (~f.solid), WEBL) for k in range(3)]
    if i == 5: x, y = CX - 103, GROUND - 33; ding(f, 0); f.glow(blast(x, y, 13, 1., 3), EYE); f.glow(bolt((x, y), (x - 16, y - 15), 3, 3, .9, 1), WEBL); f.glow(bolt((x, y), (x - 17, y + 12), 5, 3, .9, 1), WEBL); dust(f, CX - 80, GROUND - 1, 5, 12, .8, 2)
    if i == 6: ding(f, 1, 2); f.glow(tube([(CX - 92, GROUND - 35), (CX - 100, GROUND - 28), (CX - 112, GROUND - 31)], (.7, .6, .3), 30)[0] * .8 * (~f.solid), WEBL)
    return f
UPL = dict(left=((-13, 21), (-26, 27), (-33, 37)), right=((11, 20), (24, 28), (31, 38)))
CT = steps(BASE, None,
    dict(bell=(0, 5, 0), clap=.2, head=(0, 2, .04), knee=5, h1=(-34, -55), h2=(-19, -53), brow=.3, veil=.05, knit=(18, .1)),
    dict(bell=(0, 9, .02), clap=-.2, head=(1, 4, .10), knee=9, h1=(-28, -61), h2=(-13, -58), e1=(-25, -58), e2=(1, -48), eyes=.6, veil=.1, knit=(14, 0.)),
    dict(bell=(0, -13, -.05), clap=.5, head=(0, -2, .14), knee=-3, left=((-19, 6), (-33, 9), (-44, 12)), right=((17, 6), (31, 9), (42, 12)), h1=(-34, -64), h2=(-17, -57), e1=(-28, -58), e2=(0, -47), n1=-1.2, n2=-2.0, thread=1., eyes=1., veil=.5, knit=(16, -.5)),
    dict(UPL, bell=(1, -22, .06), clap=-.6, knee=0, head=(0, 0, .02), h1=(-36, -54), h2=(-18, -51), e1=(-27, -64), e2=(-3, -46), n1=-.95, n2=-2.2, eyes=1.15, jaw=.6, veil=-.1, web=.35, knit=(20, .3)),
    dict(bell=(2, -24, .09), clap=-.3, h1=(-38, -52), h2=(-20, -53), n1=-1.1, n2=-2.05, web=.7, veil=-.2, knit=(24, .5)),
    dict(bell=(0, -24, .0), clap=.4, h1=(-35, -54), h2=(-17, -50), n1=-.92, n2=-2.22, web=1., veil=0., knit=(28, 0.)),
    dict(bell=(-2, -24, -.08), clap=.6, h1=(-38, -52), h2=(-20, -53), n1=-1.1, n2=-2.05, web=1., veil=.2, knit=(31, -.4)),
    dict(bell=(0, -22, -.02), clap=.1, h1=(-36, -54), h2=(-18, -51), n1=-.95, n2=-2.2, web=.6, veil=.1, knit=(31, 0.)),
    dict(bell=(0, -10, .02), left=((-20, 7), (-34, 10), (-46, 12)), right=((18, 7), (32, 10), (44, 12)), clap=-.3, eyes=.9, jaw=.2, web=.2, veil=-.45, knit=(28, .1)),
    dict(bell=(0, 5, 0), left=BASE['left'], right=BASE['right'], thread=0., clap=.4, knee=5, head=(0, 3, -.05), web=0., veil=.2, knit=(23, 0.), h1=(-36, -51), h2=(-19, -48), eyes=.7), None)
def cast(i):
    if i in (0, 11): return idle(0)
    f = figure(**CT[i]); k = CT[i]['web']
    if k:                                                          # and the web she has been thinking about, behind her
        x, y = CX + 2, GROUND - 70; d = np.hypot((X - x) / 1.1, Y - y); an = (np.arctan2(Y - y, X - x) + .2) / tau * 11; fr = an - np.floor(an); R = 66 * min(1, .3 + k); spoke = (np.minimum(fr, 1 - fr) * tau / 11 * d < .62); hot = np.zeros((H, W))
        for n in range(1, 6): q = R * n / 5.4; hot = np.maximum(hot, np.where(np.abs(d - q + 5 * (n / 5) * np.sin(fr * math.pi)) < .62, .62 - .05 * n, 0))
        f.glow(np.maximum(hot, np.where(spoke, .5, 0)) * (d < R) * (~f.solid) * (.6 + .5 * k) * (Y < GROUND - 3), WEBL); sparks(f, [(x + R * .74 * math.cos(n * 1.7 + i), y + R * .7 * math.sin(n * 1.7 + i), 1.2 if (n + i) % 2 else .8) for n in range(7)], WEBL)
    if i == 10: dust(f, CX, GROUND - 1, 8, 44, .7, 3)
    return f
HT = steps(BASE,
    dict(bell=(8, -3, .34), clap=1.1, head=(3, -2, .26), jaw=1.2, eyes=.2, brow=-1., h1=(-34, -76), h2=(-8, -70), e1=(-28, -62), e2=(6, -58), n1=-2.3, n2=-1.2, left=((-15, 11), (-30, 8), (-44, 0)), right=((27, 0), (41, 0), (54, 0)), veil=-.5, knit=(18, -1.6)),
    dict(bell=(14, -2, .46), clap=1.4, head=(4, -2, .34), h1=(-30, -84), h2=(-3, -76), e1=(-28, -68), e2=(10, -64), n1=-2.6, n2=-.9, left=((-8, 16), (-24, 13), (-40, 0)), right=((33, 0), (46, 0), (58, 0)), veil=-.3, knit=(18, -2.)),
    dict(bell=(12, 1, .10), clap=-1.2, head=(1, 1, .10), jaw=.6, eyes=.5, h1=(-34, -64), h2=(-14, -58), e1=(-27, -68), e2=(2, -50), n1=-1.8, n2=-1.6, left=((-11, 0), (-27, 0), (-41, 0)), veil=.5, knit=(20, 1.)),
    dict(bell=(9, 2, -.12), clap=.8, head=(-1, 2, -.06), jaw=.3, eyes=.7, brow=1., h1=(-36, -53), h2=(-18, -50), e1=(-27, -64), e2=(-3, -45), n1=-1.1, n2=-2.1, right=((29, 0), (43, 0), (55, 0)), veil=.3, knit=(22, .8)),
    dict(bell=(5, 1, .05), clap=-.5, head=(0, 1, .02), eyes=.8, left=((-17, 4), (-32, 0), (-45, 0)), right=((25, 0), (39, 4), (51, 0)), veil=-.15, knit=(22, -.4)),
    dict(bell=(2, 0, -.02), clap=.25, head=(0, 0, 0), brow=.3, left=((-21, 0), (-36, 3), (-49, 0)), right=((21, 0), (36, 0), (49, 0)), veil=.05, knit=(22, .1), h1=BASE['h1'], h2=BASE['h2'], n1=BASE['n1'], n2=BASE['n2'], e2=BASE['e2']), None)
def hurt(i): return idle(0) if i == 6 else figure(**HT[i])
DT = steps(BASE, dict(HT[0]), dict(HT[1]),
    dict(bell=(12, 0, .16), clap=-1., head=(0, -1, .10), jaw=1., eyes=1.1, brow=-1., h1=(-33, -66), h2=(-10, -62), e1=(-27, -60), e2=(6, -52), n1=-1.9, n2=-1.4, left=((-11, 0), (-27, 0), (-41, 0)), right=((31, 0), (45, 0), (57, 0)), veil=.3, knit=(20, .6)),
    dict(bell=(9, 3, -.16), clap=.8, head=(-2, 2, -.10), eyes=.9, jaw=.7, h1=(-34, -58), h2=(-14, -54), n1=-1.4, n2=-1.9, left=((-16, 0), (-35, 0), (-52, 0)), right=((32, 0), (48, 0), (62, 0)), knee=-3, veil=.2),
    dict(bell=(8, 10, .10), clap=-.5, head=(0, 4, .06), eyes=.8, jaw=.5, h1=(-34, -50), h2=(-14, -46), n1=-1.8, n2=-1.5, e2=(1, -42), left=((-20, 0), (-41, 0), (-58, 0)), right=((36, 0), (54, 0), (67, 0)), knee=-6, veil=-.3, knit=(16, -.4)),
    dict(bell=(8, 20, -.03), clap=0, head=(0, 8, -.10), eyes=1.1, jaw=1., h1=(-35, -40), h2=(-14, -36), n1=-2.4, n2=-1., e1=(-26, -52), e2=(0, -34), left=((-26, 0), (-46, 0), (-62, 0)), right=((42, 0), (60, 0), (72, 0)), knee=-14, veil=.7, knit=(9, 0.)),
    dict(bell=(8, 20, .05), head=(-2, 12, -.26), eyes=.7, jaw=.6, h1=(-36, -30), h2=(-14, -29), n1=2.9, n2=-.5, e1=(-26, -45), e2=(0, -30), knee=-13, veil=.3, knit=(4, 0.)),
    dict(bell=(8, 20, -.02), head=(-4, 16, -.42), eyes=.45, jaw=.4, h1=(-38, -23), h2=(-15, -24), n1=3.1, n2=-.1, e1=(-27, -39), left=((-25, 0), (-42, 1), (-55, 3)), right=((41, 0), (56, 1), (66, 3)), knee=-10, veil=.1, knit=(0, 0.)),
    dict(bell=(8, 20, 0.), head=(-5, 18, -.50), eyes=.25, jaw=.2, e1=(-28, -35), left=((-24, 0), (-37, 3), (-44, 8)), right=((40, 0), (52, 3), (56, 8)), knee=-8, veil=0.),
    dict(head=(-6, 19, -.55), eyes=.08, left=((-23, 0), (-33, 4), (-36, 12)), right=((39, 0), (48, 4), (48, 12)), knee=-7), dict(eyes=0., head=(-6, 19.6, -.57)))
def death(i):
    f = figure(**DT[min(i, len(DT) - 1)])
    if i == 5: dust(f, CX + 8, GROUND - 1, 9, 40, 1.1, 3)
    if i == 6: dust(f, CX + 8, GROUND - 2, 9, 48, .8, 3)
    f.gone = {11: .10, 12: .27, 13: .47, 14: .68, 15: .90, 16: 9}.get(i, 0); return f
CLIPS = dict(idle=(idle, 24), attack=(attack, 10), cast=(cast, 12), hurt=(hurt, 7), death=(death, 17)); STRIKES = dict(attack=[5]); VOICE, LIGHT, BITS = 'weaver', EYE, PAT
