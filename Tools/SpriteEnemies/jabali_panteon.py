"""Jabalí del Panteón: nine parts of shoulder and one of bad temper. The wreath he found on; he did not ask for whom it was."""
import kit; CANVAS = (300, 156, 186, 134); kit.canvas(*CANVAS)
from kit import *
FUR = ramp('1a0c12', '46211f', '7e3e29', 'b4673a', 'e09e5e'); MANE = ramp('100a14', '281a24', '48303a', '7c5854'); SNOUT = ramp('40202c', '8c5058', 'c88a80', 'f0c4ac'); IVORY = ramp('6a5648', 'c4ac84', 'f2e6c0', 'fffcec'); MUD = ramp('1a1216', '3a2a28', '5c4236', '7e5e48', 'a48466'); LEAF = ramp('0e2420', '22503a', '478a48', '96c05a')
ROSE = ramp('5a1c40', 'b84470', 'f088a0', 'ffd8d8'); LILY = ramp('6a6488', 'b8b4d0', 'f8f6ff'); BAND = ramp('1e1440', '46308a', '8468cc'); EYE = ramp('5a1008', 'd23c10', 'ffa030', 'fff2b8')
PALETTE = FUR + MANE + SNOUT + IVORY + MUD + LEAF + ROSE + LILY + BAND
#  sh, hp: the hump and the haunch (the body goes from one to the other); hd: head and its turn; e, p: knee and trotter in front; k, q: hock and trotter behind; mane: how far the bristles stand; sy: -1 when he is on his back; mud: how much of him is mud; wr: the wreath when it is not round his neck
BASE = dict(x=0., sh=(0., -45.), hp=(28., -35.), hd=(-23., -31., -.20), jaw=.1, eyes=.8, brow=.7, e1=(-3., -11.), p1=(-7., 0.), e2=(-13., -11.), p2=(-19., 0.), k1=(32., -14.), q1=(25., 0.), k2=(41., -15.), q2=(37., 0.), mane=0., sy=1., pvy=-24., mud=.26, wr=None, sway=0., sniff=0., tail=0., snort=0., clods=(), glad=0., pool=0.)
def figure(**kw):
    p = dict(BASE); p.update(kw); f = Fig(); sy, py = p['sy'], p['pvy']; G = lambda q: (CX + p['x'] + q[0], min(GROUND + .4, GROUND + py + (q[1] - py) * sy)) + tuple(q[2:]); L_ = lambda *L: [G(q) for q in L]
    (ax, ay), (bx, by) = p['sh'], p['hp']; th = math.atan2(by - ay, bx - ax) - math.atan2(8, 30); c0, s0 = math.cos(th), math.sin(th); A = lambda u, v, *z: (ax + u * c0 - v * s0, ay + u * s0 + v * c0) + z; B = lambda u, v, *z: (bx + u * c0 - v * s0, by + u * s0 + v * c0) + z
    def leg(a, e, q, lo, w=(8.5, 5.2, 3.)):                         # ridiculous little legs under all that
        a, e, q = G(a), G(e), G(q); dn = 1 if sy > 0 else -1; m, t, d = f.limb([a, ((a[0] + e[0]) / 2, (a[1] + e[1]) / 2), e, (q[0] + 1.4, q[1] - 5 * dn)], (w[0], w[1], w[2] + .4, w[2]), FUR, lo, lambda q, d: .14 * (noise(X * .4, Y * .4, 9) - .5), n=40); f.ink(m & (t > .56 + .1 * noise(X * .5, Y * .1, 3)), MANE, relief(m, 5) + lo + .1)
        f.form([(q[0] - 3, q[1] - 6 * dn), (q[0] + 4, q[1] - 6 * dn), (q[0] + 4.6, q[1], 1), (q[0] + .4, q[1], 1), (q[0], q[1] - 2 * dn), (q[0] - 1, q[1], 1), (q[0] - 6, q[1], 1)], MUD, 2, .06 + lo); q = (q[0] + 4.6, q[1] - 6.6 * dn); f.orb(q[0], q[1], 1.5, 1.2, MUD, .1 + lo)
    if p['pool']: k = p['pool']; f.form([(CX - 58 * k, GROUND + .5), (CX - 44 * k, GROUND - 4 * k), (CX - 10, GROUND - 6 * k), (CX + 30 * k, GROUND - 5 * k), (CX + 58 * k, GROUND - 2.4 * k), (CX + 68 * k, GROUND + .5)], MUD, 3, -.1, .2)
    leg(B(6, 6), p['k2'], p['q2'], -.10, (9, 5.4, 2.8)); leg(A(-8, 14), p['e2'], p['p2'], -.10)
    t = p['tail']; T = L_(B(14, -6), B(18 + t, -13), B(22.5 + 2 * t, -8), B(18.5 + 2 * t, -3.4), B(23 + 3 * t, -1)); f.limb(T, (2.6, 2., 1.6, 1.5, 1.2), FUR, -.06, n=44); e = T[-1]; f.form([(e[0] - 1.4, e[1] - 1), (e[0] + 2, e[1] - 1), (e[0] + 4 + t, e[1] + 6 * sy, 1), (e[0] + 1, e[1] + 4 * sy), (e[0] - 1 + t, e[1] + 6 * sy, 1)], MANE, 2, .1)
    # the crest: bristles like nails, that stand when he is angry
    mn = p['mane']; ridge = [A(-24, -8), A(-15, -22), A(-1, -29), A(14, -26), A(27, -18), B(6, -14)]; n = 19; P = []
    for i in range(n):
        u = i / (n - 1); c = curve(ridge, u); l = (6.5 + 5 * math.sin(math.pi * min(1, u * 1.2)) + 5 * mn) * (.72 + .40 * (i % 2) + .1 * (i % 3)); a = -1.35 + 1.05 * u * (1 - .35 * mn) + th - .45 * mn; P += [(c[0] - 2.6 * math.cos(a + 1.57), c[1] - 2.6 * math.sin(a + 1.57) - 2.5), (c[0] + math.cos(a) * l + p['sway'] * u, c[1] + math.sin(a) * l, 1)]
    f.form(L_(*P, B(4, 4), A(0, 0), A(-22, 4)), MANE, 4, .0)
    # one wedge: all hump in front, nothing behind
    b = f.form(L_(A(-27, 4), A(-25, -11), A(-15, -24), A(0, -29.6), A(15, -25), A(27, -18), B(4, -16.4), B(13, -12), B(17, -1), B(13, 10), B(2, 14), A(20, 17), A(6, 24), A(-10, 25), A(-22, 18)), FUR, 20, -.01, .12)
    q0, q1 = G(A(-2, -6)), G(A(18, 6)); lit = relief(b, 20)
    for i in range(70):                                            # coat of wire, all of it combed backwards
        u, v = ((i * 37) % 71) / 71, ((i * 23) % 67) / 67; a = A(-24 + 74 * u, -26 + 48 * v); a = (a[0], a[1] + (6 * u if v < .4 else 0)); g = G(a); xi, yi = int(g[0]), int(g[1])
        if not (0 <= xi < W and 0 <= yi < H and b[yi, xi]): continue
        z = G((a[0] + 4.6 * c0 + 1, a[1] + 4.6 * s0 + 2.4)); k = lit[yi, xi]; f.stroke([g, z], FUR[4 if k > .74 and i % 3 else 1 if k < .5 or i % 2 else 3], .55, b, 10)
    f.stroke(L_(A(17, -20), A(22, -4), A(14, 14)), FUR[1], 1.); f.stroke(L_(A(18.6, -19), A(23.6, -4), A(16, 13)), FUR[4], .5)       # where the shoulder ends and the rest begins
    leg(B(-1, 6), p['k1'], p['q1'], .04, (10.5, 6., 3.)); leg(A(-1, 18), p['e1'], p['p1'], .06, (9.5, 5.6, 3.2))
    f.form(L_(A(-12, 14), A(-10, 6), A(0, 4), A(9, 8), A(9, 17), A(4, 24, 1), A(0, 20), A(-4, 26, 1), A(-7, 21), A(-11, 24, 1)), FUR, 6, .06, .1)
    if p['wr'] is None: wreath(f, L_, A(-21, -1), th + .10, 15, 26, p['sway'], sy)
    # head: a wedge with a disc on the end, and four tusks
    hx_, hy_, r = p['hd']; c, s = math.cos(r), math.sin(r); K = lambda *L: [G((hx_ + q[0] * c - q[1] * s, hy_ + q[0] * s + q[1] * c) + tuple(q[2:])) for q in L]; j = p['jaw'] * 8; sn = p['sniff']
    f.form(K((0, -14), (3, -24), (-1, -31, 1), (-7, -25), (-9, -14)), MANE, 3, .02)
    f.limb(K((-20, 6 + j * .5), (-28, 6 + j * .4), (-32, -1), (-30.4, -9)), (3., 2.8, 2.2, .6), IVORY, -.16, n=30)
    f.form(K((-6, 8), (-18, 8 + .8 * j), (-28, 7 + 1.1 * j), (-30, 9.6 + 1.1 * j), (-24, 13 + j), (-8, 16 + .5 * j), (8, 12)), FUR, 4, -.10)
    if j > 1: f.flat(ring(K((-28, 5), (-27, 7.6 + j), (-16, 9 + .7 * j), (-6, 10), (-6, 4))), SNOUT[0])
    h = f.form(K((17, 2), (16, -10), (7, -17), (-4, -16), (-14, -10), (-24, -7), (-32, -6.4), (-35, 0), (-33, 7), (-24, 8.6), (-14, 9), (-6, 13), (5, 15), (14, 11)), FUR, 10, .06, .12); w = relief(h, 10)
    f.ink(ring(K((-18, -10), (-37, -8), (-37, 9), (-22, 10), (-17, 3))) & h, SNOUT, w - .06)
    for k in range(4): f.stroke(K((-20.5 - k * 3, -7.6 + .3 * k), (-19.6 - k * 3, -4), (-21 - k * 3, -1)), FUR[1] if k < 1 else SNOUT[1], .6)
    g = ball(*K((-35 - .5 * sn, .6 - 1.6 * sn))[0], 4.2, 8.2 + .4 * sn, r * sy); f.part(g[0], SNOUT, g[1] + .14, line=SNOUT[0])
    for v in (-3.2, 3.4): q = K((-36 - .5 * sn, .4 + v - 1.6 * sn))[0]; f.flat(((X - q[0]) / 1.5) ** 2 + ((Y - q[1]) / (1.9 + .4 * sn)) ** 2 < 1, SNOUT[0])
    if j <= 1: f.stroke(K((-31, 8), (-20, 9), (-9, 7.4), (-4, 3.6)), FUR[0], .9)
    f.limb(K((-14, 8 + j * .5), (-21, 10.4 + j * .5), (-27, 6), (-27.4, -3), (-23, -10)), (3., 3.2, 2.8, 2., .6), IVORY, .04, n=40); f.limb(K((-10, 7), (-14.6, 6), (-17, .6)), (2.1, 1.9, .6), IVORY, .1, n=20)
    for u, v, l in ((8, 6, 12), (3, 10, 11), (-3, 11, 8), (12, 1, 11)): f.form(K((u - 3, v - 3), (u + 3, v - 3), (u + 4.6, v + l * .6, 1), (u - .4, v + l * .3)), FUR, 2, .14)       # whiskers
    for u, v, w_, k in ((-12.6, -4.8, 2.7, 1), (-3.4, -4., 3.5, -1)):
        q = K((u, v))[0]; f.flat((np.hypot((X - q[0]) / (w_ + 1.8), (Y - q[1]) / 4.2) < 1) & h, MANE[0])
        if p['glad']: f.stroke(K((u - 2.8, v + 1.2), (u, v - 1.8), (u + 2.8, v + 1.2)), IVORY[2], .8)
        elif p['eyes'] > .05: f.eye(q[0], q[1], w_, 2.8, EYE, p['eyes'], (.5 * k + .5 * p['brow'] * k) * sy + r, MANE[0], look=(-.8, .4), cut=h, k=.62); f.flat((np.abs(X - q[0] + .9) < .7) & (np.abs(Y - q[1] - .4) < 1.) & (p['eyes'] > .3), MANE[0])
        b_ = 1.6 * p['brow']; f.form(K((u - 5 * k, -10.4), (u + 1 * k, -9.4 + b_ * .4), (u + 5 * k, -6.4 + b_ * .8), (u + 3 * k, -5.6 + b_ * .8), (u - 1.6 * k, -7.4 + b_ * .3), (u - 5 * k, -7.6)), MANE, 2, .12)
    f.form(K((2, -13), (5, -23), (13, -32, 1), (15, -21), (12, -10)), FUR, 4, .1); f.form(K((6, -14), (8, -22), (12, -27.6), (12.6, -20), (10, -12)), MANE, 2, -.04); f.form(K((-2, -12), (-1, -19, 1), (2, -16), (4, -21, 1), (6, -15), (8, -11)), MANE, 2, .16)
    if p['mud'] > 0:                                              # mud from the feet up, or from wherever he has been rolling
        up = (GROUND - Y) / 74 if sy > 0 else np.clip((GROUND - Y) / 50, 0, 1) * .5; m = f.solid & (up + .5 * (noise(X * .15, Y * .17, 14) - .5) < p['mud'] * 1.15); src = f.rgb.copy()
        for a, b_ in list(zip(FUR, MUD)) + list(zip(MANE[1:], MUD[1:4])): f.rgb[m & (src == np.array(a, np.uint8)).all(-1)] = b_
    if p['wr'] is not None: x, y, a, wd = p['wr']; wreath(f, lambda *L: [(CX + q[0], min(GROUND + .4, GROUND + q[1])) + tuple(q[2:]) for q in L], (x, y), a, wd, 22, p['sway'], 1, True)
    if p['pool']:
        k = p['pool']; f.form([(CX - 62 * k, GROUND + .5), (CX - 48 * k, GROUND - 3 * k), (CX - 20 * k, GROUND - 4.6 * k), (CX + 6, GROUND - 2.6 * k), (CX + 34 * k, GROUND - 4.4 * k), (CX + 60 * k, GROUND - 2.4 * k), (CX + 72 * k, GROUND + .5)], MUD, 3, .06, .3)
        for u, z in ((-40, 7), (-6, 5), (28, 8), (48, 4)): f.stroke([(CX + u * k, GROUND - 1.6), (CX + u * k + z, GROUND - 2)], MUD[4], .5)
    if p['snort'] > 0: k = p['snort']; q = K((-38, 2))[0]; f.smoke([(q[0] - 5 * k - z * 5 * k, q[1] + 3 * math.sin(z * 2) - z * 1.4, (3.4 - .4 * z) * (1.2 - .4 * k), 1.) for z in range(4)])
    for x, y, r_ in p['clods']: f.orb(CX + x, min(GROUND - r_ * .7, GROUND + y), r_, r_ * .85, MUD, .16)
    f.p = p; return f
def wreath(f, L_, o, a, rx, ry, sw, sy, whole=False):             # from the funeral of somebody who was well liked
    c, s = math.cos(a), math.sin(a); R = lambda t: L_((o[0] + rx * math.cos(t) * c - ry * math.sin(t) * s, o[1] + rx * math.cos(t) * s + ry * math.sin(t) * c))[0]
    t0, t1 = (0, tau) if whole else (-1.62, 1.62); n = 26 if whole else 16
    for i in range(n): t = t0 + (t1 - t0) * i / (n - (0 if whole else 1)); q = R(t); d = t * 2.6 + i; f.form([(q[0] - 3.4 * math.cos(d), q[1] - 3.4 * math.sin(d)), (q[0] + 2.4 * math.sin(d), q[1] - 2.4 * math.cos(d)), (q[0] + 7.6 * math.cos(d), q[1] + 7.6 * math.sin(d), 1), (q[0] - 2.4 * math.sin(d), q[1] + 2.4 * math.cos(d))], LEAF, 2, .10 + .10 * (i % 3), line=LEAF[0])
    m = 11 if whole else 7
    for i in range(m):
        q = R(t0 + (t1 - t0) * (i + .5) / m); r = ROSE if i % 2 == 0 else LILY
        for k in range(5): z = k * tau / 5 + i; f.orb(q[0] + 2.4 * math.cos(z), q[1] + 2.4 * math.sin(z), 2.1, 2.1, r, .10, line=r[0])
        f.flat(np.hypot(X - q[0], Y - q[1]) < 1.1, EYE[2])
    q = R(math.pi * .5 if whole else .72); d = 1 if sy > 0 else -1
    for u, l in ((-3, 15), (3, 12)): f.form([(q[0] - 1.6, q[1]), (q[0] + 1.6, q[1]), (q[0] + u + 3 + sw, min(GROUND, q[1] + l * d), 1), (q[0] + u * .8 + sw, min(GROUND, q[1] + (l - 3) * d)), (q[0] + u - 2 + sw, min(GROUND, q[1] + (l + .6) * d), 1)], BAND, 2, .16)
    f.orb(q[0], q[1], 2.6, 2.2, BAND, .2)
def idle(i):
    t, b, l, l2, l3 = sway(i); d = max(0., math.sin(tau * (t - .40) * 1.9)) if .40 < t < .93 else 0.; w = math.sin(tau * 6 * t) * d                    # he keeps going back to the ground: something there smells wonderful
    return figure(sh=(-.3 * l, -45 - 1.3 * b + 1.6 * d), hp=(28, -35 - .7 * b), hd=(-23 - .5 * l2 - 1.5 * d + .8 * w, -31 - .8 * l2 + 6.4 * d, -.20 + .02 * l2 - .16 * d), sniff=.5 * l3 * (1 - d) + 1.4 * w, mane=.12 * b, sway=1.1 * l3, tail=1.2 * l3 + (2 if i in (3, 5) else -1 if i == 4 else 0), eyes={6: .4, 7: .06, 8: .5}.get(i, .8 - .1 * d), snort={19: .3, 20: .7, 21: 1.1}.get(i, 0), clods=tuple((-60 - 5 * math.cos(k * 2 + i * .8), -2 - 7 * abs(math.sin(i * .9 + k * 1.3)) * d, 1.7) for k in range(3)) if d > .3 else ())
AT = steps(BASE, None, dict(x=5, sh=(1, -43), hp=(28, -37), hd=(-21, -27, -.32), mane=.5, brow=1., e1=(-6, -16), p1=(-12, -7), sway=-1, tail=2, jaw=.2), dict(x=12, sh=(3, -39), hp=(28, -38), hd=(-20, -24, -.40), mane=.9, brow=1.2, e1=(2, -10), p1=(4, 0), snort=.8, sway=-2, tail=-2, clods=((14, -9, 2.), (24, -16, 1.8), (34, -7, 2.2))), dict(x=18, sh=(5, -36), hp=(27, -33), hd=(-17, -24, -.45), mane=1.1, eyes=1., e1=(-2, -11), p1=(-8, 0), k1=(34, -10), k2=(43, -11), snort=.4, sway=-3, clods=((20, -1, 2.), (36, -8, 1.8), (48, -1, 2.2))),
    dict(x=-18, sh=(-2, -48), hp=(29, -43), hd=(-29, -36, -.30), mane=.8, jaw=.3, e1=(-17, -23), p1=(-29, -13), e2=(-23, -26), p2=(-37, -18), k1=(41, -25), q1=(50, -13), k2=(46, -28), q2=(58, -18), snort=0., sway=5, tail=5, clods=()), dict(x=-42, sh=(-2, -45), hp=(29, -40), hd=(-29, -43, .42), jaw=1., mane=1.2, brow=1.2, e1=(-9, -14), p1=(-20, 0), e2=(-17, -14), p2=(-31, 0), k1=(37, -17), q1=(43, 0), k2=(44, -18), q2=(54, 0), sway=-6, tail=-3), dict(x=-41, hd=(-28, -41, .28), jaw=.7, sway=3, tail=3, mane=.9),
    dict(x=-28, sh=(0, -46), hp=(29, -37), hd=(-24, -36, .02), jaw=.3, mane=.5, brow=.9, e1=(-4, -16), p1=(-8, -5), e2=(-14, -11), p2=(-20, 0), k1=(33, -14), q1=(28, 0), k2=(43, -18), q2=(42, -5), sway=1, tail=0), dict(x=-14, sh=(0, -44), hp=(28, -36), hd=(-23, -32, -.12), jaw=.1, mane=.3, eyes=.8, e1=(-3, -11), p1=(-8, 0), e2=(-14, -16), p2=(-19, -5), k1=(32, -17), q1=(25, -4), k2=(41, -15), q2=(37, 0), sway=-1), dict(new=1, x=-4, mane=.1, hd=(-23, -30, -.2), e1=(-3, -13), p1=(-7, -2)))
def attack(i):
    f = idle(0) if i == 0 else figure(**AT[i]); s, l = f.solid.copy(), f.lit.copy()
    if i == 2: dust(f, CX + 34, GROUND - 1, 5, 13, .8, 3, MUD[1:])
    if i == 4: dust(f, CX + 44, GROUND - 1, 10, 34, 1.1, 3, MUD[1:])
    if i == 5: f.glow(blast(CX - 114, GROUND - 48, 20, .9, 6, 1.1), EYE); [sweep(f, CX - 74, GROUND - 40, 50 - 5 * k, 2.1, 3.7, 4., .8, IVORY) for k in range(3)]; dust(f, CX - 60, GROUND - 1, 8, 26, .9, 2, MUD[1:])
    if i == 6: sparks(f, [(CX - 112 + 20 * math.cos(j * 2.3), GROUND - 54 + 22 * math.sin(j * 1.7), 1.2) for j in range(8)], EYE); dust(f, CX - 60, GROUND - 1, 8, 32, .6, 2, MUD[1:])
    f.lit = np.where(s, l, f.lit); return f
def drops(k, R, n=11): return tuple((8 + math.cos(j * 2.4 + 1) * R * (.5 + .5 * ((j * 5) % 7) / 6) * (.5 + k), min(-1., -14 - abs(math.sin(j * 1.7 + .6)) * R * 1.5 * k * (1.6 - .7 * k)), 1.6 + .5 * (j % 3)) for j in range(n))
BACK = dict(sy=-1., pvy=-35., glad=1., brow=0., mane=0., sh=(0., -42.), hp=(30., -48.), hd=(-28., -46., .10), jaw=.5, e1=(-6., -14.), p1=(-14., -4.), e2=(-14., -16.), p2=(-24., -8.), k1=(32., -20.), q1=(26., -8.), k2=(42., -22.), q2=(42., -10.))
CT = steps(BASE, None, dict(hd=(-25, -23, -.40), sniff=2, pool=.4, brow=.1, clods=((-60, -7, 1.8), (-68, -12, 1.6)), sh=(0, -42)), dict(sh=(-3, -31), hp=(29, -36), hd=(-29, -22, -.25), e1=(-16, -5), p1=(-4, -1), e2=(-22, -6), p2=(-12, -1), pool=.8, glad=1, mud=.36, clods=()), dict(sh=(-1, -30), hp=(29, -24), hd=(-28, -27, -.05), k1=(38, -7), q1=(24, 0), k2=(46, -8), q2=(34, 0), pool=1., mud=.5, clods=drops(.5, 40)), dict(BACK, mud=.55, clods=drops(1., 46), sway=-3), dict(sh=(4, -42), hp=(32, -49), hd=(-23, -47, .0), p1=(-8, 2), e1=(0, -12), p2=(-30, -2), e2=(-18, -14), q1=(38, -4), k1=(38, -20), q2=(36, -14), k2=(44, -26), mud=.75, clods=drops(.7, 60), sway=4, tail=3), dict(sh=(-3, -42), hp=(28, -48), hd=(-32, -46, .18), p1=(-20, -8), e1=(-10, -18), p2=(-20, 0), e2=(-16, -14), q1=(20, -10), k1=(28, -24), q2=(48, -6), k2=(44, -22), mud=.95, clods=drops(1., 54), sway=-4, tail=-3), dict(sh=(3, -42), hp=(31, -49), hd=(-24, -47, .02), p1=(-8, 0), e1=(0, -12), p2=(-28, -6), e2=(-18, -16), q1=(36, -4), k1=(37, -20), q2=(38, -12), k2=(44, -26), mud=1.15, clods=drops(.6, 62), sway=4, tail=2),
    dict(new=1, sh=(-1, -30), hp=(29, -26), hd=(-27, -27, -.05), e1=(-14, -5), p1=(-4, -1), e2=(-22, -6), p2=(-12, -1), k1=(38, -8), q1=(24, 0), k2=(46, -9), q2=(34, 0), pool=1., mud=1.3, eyes=.5, clods=drops(.4, 52)), dict(new=1, sh=(0, -47), hp=(28, -37), hd=(-22, -38, .10), mane=1., mud=1.3, eyes=1., brow=1., pool=.7, snort=.6, sway=-3), dict(sh=(0, -43), hp=(29, -34), hd=(-24, -30, -.30), mane=1.2, mud=.7, eyes=.3, pool=.3, snort=0., sway=5, tail=4, clods=drops(1., 62, 15)), None)
def cast(i):
    if i in (0, 11): return idle(0)
    f = figure(**CT[i])
    if i in (3, 4, 8): dust(f, CX + 6, GROUND - 4, 12, 54, 1. if i < 8 else .7, 3, MUD[1:]); f.air &= Y < GROUND
    return f
HT = steps(BASE, dict(x=9, sh=(3, -49), hp=(30, -36), hd=(-17, -46, .48), jaw=1.1, eyes=.15, brow=-.6, mane=1.2, e1=(-6, -24), p1=(-15, -13), e2=(-14, -26), p2=(-26, -18), sway=-6, tail=-3), dict(x=15, sh=(4, -51), hp=(31, -35), hd=(-13, -49, .62), p1=(-14, -20), p2=(-25, -26), sway=-8), dict(x=12, sh=(2, -46), hp=(30, -36), hd=(-19, -37, .12), jaw=.5, eyes=.4, e1=(-3, -13), p1=(-8, -2), e2=(-13, -12), p2=(-20, 0), mane=.8, sway=4, tail=2), dict(x=7, sh=(0, -42), hp=(29, -36), hd=(-23, -28, -.30), jaw=.2, eyes=.7, brow=1.2, e1=BASE['e1'], p1=BASE['p1'], e2=BASE['e2'], p2=BASE['p2'], sway=-2, tail=0, snort=.5), dict(x=4, sh=(0, -44), hp=(28, -35), hd=(-23, -29, -.26), snort=1., mane=.5, brow=1.1, sway=1), dict(new=1, x=1, mane=.2, brow=.9), None)
def hurt(i): return idle(0) if i == 6 else figure(**HT[i])
DOWN = dict(sh=(-2., -29.), hp=(30., -22.), hd=(-30., -17., .06), e1=(-14., -5.), p1=(-28., 0.), e2=(-20., -6.), p2=(-38., 0.), k1=(42., -6.), q1=(52., 0.), k2=(46., -7.), q2=(60., 0.), jaw=.3, mane=0.)
DT = steps(BASE, dict(HT[0]), dict(HT[1]), dict(HT[2], hd=(-18, -42, .3), jaw=.9, eyes=1., brow=-.6), dict(new=1, x=10, sh=(-1, -38), hp=(29, -37), hd=(-25, -25, -.2), eyes=.8, brow=-.6, jaw=.4, e1=(-14, -8), p1=(-3, 0), e2=(-20, -9), p2=(-12, 0), sway=3), dict(x=6, sh=(-4, -30), hp=(29, -39), hd=(-32, -15, .02), eyes=.6, e1=(-18, -5), p1=(-4, -1), e2=(-24, -6), p2=(-13, -1), sway=-3, tail=2, clods=((-64, -12, 2.2), (-54, -20, 1.8), (-72, -4, 2.))), dict(x=3, sh=(-5, -29), hp=(29, -40), hd=(-34, -14, .06), tail=-1, sway=1, clods=((-72, -1, 2.2), (-58, -6, 1.8), (-78, -1, 2.))), dict(x=2, sh=(-3, -29), hp=(30, -31), hd=(-32, -16, .04), eyes=.4, k1=(38, -9), q1=(34, 0), k2=(46, -10), q2=(46, 0), wr=(-14, -48, .3, 12.), tail=0, clods=()), dict(DOWN, x=2, eyes=.25, wr=(6, -74, .9, 18.), sway=-2), dict(wr=(14, -40, 1.5, 20.), sway=2, eyes=.15), dict(wr=(16, -23, 1.57, 20.), sway=0, eyes=.06, jaw=.15), dict(eyes=0.))
def death(i):
    f = figure(**DT[min(i, len(DT) - 1)])
    if i in (4, 7): dust(f, CX + (-40 if i == 4 else 16), GROUND - 1, 9, 24 if i == 4 else 46, 1., 4, MUD[1:])
    f.gone = {11: .10, 12: .27, 13: .47, 14: .68, 15: .90, 16: 9}.get(i, 0); return f
CLIPS = dict(idle=(idle, 24), attack=(attack, 10), cast=(cast, 12), hurt=(hurt, 7), death=(death, 17)); STRIKES = dict(attack=[5]); VOICE, LIGHT, BITS = 'walrus', EYE, MUD
