"""Cometa de Papel: a boy drew her the ugliest face he could and let go of the string. He is a grandfather now; she still wears the face."""
import kit; CANVAS = (288, 176, 170, 152); kit.canvas(*CANVAS)
from kit import *
YELLOW = ramp('6e3812', 'bf7a1c', 'f0b830', 'ffe064', 'fff8bc'); RED = ramp('54122a', 'a42a34', 'e25238', 'ff9258', 'ffd09a'); TEAL = ramp('0c3648', '1a7c80', '42c0a6', 'b0f4d4'); PAPER = ramp('6c6480', 'b4acb4', 'ece4d6', 'ffffff'); NEWS = ramp('56525e', '96929a', 'cac6c0'); WOOD = ramp('28161e', '6c4430', 'b48452', 'e8c48c'); CRAYON = ramp('221238', '4a2e86', '7c5cc8')
PALETTE = YELLOW + RED + TEAL + PAPER + NEWS + WOOD + CRAYON
#  c: where the crossing of the sticks is; r: her turn; tw, th: how much of her width and height is seen (a sheet of paper: edge on she is nothing); bow: how the wind fills her; tail: from her foot to the last bow; reel: where the reel lies and its turn; line: how the string sags; fr: how the fringes fly; hole, rip: what she has lost
BASE = dict(c=(-6., -62.), r=.10, tw=1., th=1., bow=.5, tail=((-13., -19.), (-28., -15.), (-15., -6.), (-34., -3.), (-46., -9.)), reel=(28., 0., 0.), line=(20., 10.), cut=0., fr=0., eyes=1., look=(-.8, .2), brow=.4, jaw=.35, crush=0., hole=0, bits=(), tear=0.)
def figure(**kw):
    p = dict(BASE); p.update(kw); f = Fig(); G = lambda q: (CX + q[0], min(GROUND + .3, GROUND + q[1])) + tuple(q[2:]); cx, cy = G(p['c']); r = p['r']; co, si = math.cos(r), math.sin(r); tw, th, bw, cr = p['tw'], p['th'], p['bow'], p['crush']
    def kink(a, b): return (2.6 * cr * math.sin(a * .35 + b * .9), 2.6 * cr * math.cos(a * .8 - b * .3))
    def K(*L):                                                     # from the flat sheet to the air: the wind bends the two wings back
        out = []
        for a, b, *z in L: d = kink(a, b); u = (a + d[0]) * tw * (1 - .10 * bw * abs(a) / 27); v = (b + d[1] - 5. * bw * (a / 27) ** 2) * th; out.append((cx + u * co - v * si, min(GROUND + .3, cy + u * si + v * co)) + tuple(z))
        return out
    wr = lambda s: .16 * (noise((X - cx) * .22 + s * 9, (Y - cy) * .22, 7) - .5) + .10 * (noise((X - cx) * .7, (Y - cy) * .7, 5) - .5) + cr * .5 * (noise((X - cx) * .16 + s, (Y - cy) * .2 + 4, 3) - .5)
    # the string, with nobody at the other end
    o = K((0, 2))[0]; rx, ry, ra = p['reel']; e = G((rx, ry - 6)); sag = p['line']
    if p['cut'] < .5: L = [o, ((o[0] * 2 + e[0]) / 3 + sag[0] * .5, (o[1] * 2 + e[1]) / 3 + sag[1]), ((o[0] + e[0] * 2) / 3 + sag[0], min(GROUND - 1, (o[1] + e[1] * 2) / 3 + sag[1])), e]; f.flat(tube(L, (.62, .62), 90)[0], WOOD[3])
    else:
        L = [o, (o[0] + 5 + sag[0] * .3, o[1] + 9), (o[0] + 2 + sag[0] * .6, o[1] + 18), (o[0] + 7 + sag[0], o[1] + 25)]; f.flat(tube([(a, min(GROUND - .5, b)) for a, b in L], (.62, .62), 40)[0], WOOD[3]); f.flat(tube([e, (e[0] - 8, GROUND - 3), (e[0] - 17, GROUND - 1), (e[0] - 26, GROUND - 2)], (.62, .62), 40)[0], WOOD[3])
    c2, s2 = math.cos(ra), math.sin(ra); q = lambda *L: [(e[0] + a * c2 - b * s2, min(GROUND + .3, e[1] + a * s2 + b * c2)) for a, b in L]; f.limb(q((-9, 0), (9, 0)), (1.5, 1.5), WOOD, .05, n=16); f.form(q((-5, -4), (0, -5), (5, -4), (5, 4), (0, 5), (-5, 4)), PAPER, 4, -.08)
    for x in (-3.4, -1.4, .6, 2.6): f.stroke(q((x, -4), (x + 1.2, 4)), PAPER[0], .4)
    for x in (-5.4, 5.4): f.limb(q((x, -5), (x, 5)), (1.7, 1.7), WOOD, .12, n=12, line=WOOD[0])
    # tail: a cord with bows, each tied in a different year
    T = [K((0, 35))[0]] + [G(t) for t in p['tail']]; f.flat(tube(T, (.7, .7), 90)[0] & ~f.solid | tube(T, (.55, .55), 90)[0], WOOD[2])
    for k, u in enumerate((.20, .42, .62, .82)):
        a, b = curve(T, u - .02), curve(T, u + .02); z = math.atan2(b[1] - a[1], b[0] - a[0]) + math.pi / 2; m = curve(T, u); c3, s3 = math.cos(z), math.sin(z); w = 1 - .08 * k; g = lambda *L: [(m[0] + (a * c3 - b * s3) * w, min(GROUND + .3, m[1] + (a * s3 + b * c3) * w)) + tuple(t) for a, b, *t in L]; R = (TEAL, RED, TEAL, YELLOW)[k]
        f.form(g((0, 0), (-4, -3.6), (-8.4, -4.4, 1), (-7, 0), (-8, 4.6, 1), (-3.6, 3)), R, 3, .10); f.form(g((0, 0), (4, -3.6), (8.4, -4.4, 1), (7, 0), (8, 4.6, 1), (3.6, 3)), R, 3, -.06); f.orb(m[0], m[1], 2.1 * w, 2.1 * w, R, .18, line=R[0])
    e = T[-1]; a = curve(T, .96); z = math.atan2(e[1] - a[1], e[0] - a[0])
    for k in (-.5, 0, .5): f.limb([(e[0], e[1]), (e[0] + 4 * math.cos(z + k * .6), min(GROUND, e[1] + 4 * math.sin(z + k * .6))), (e[0] + 8 * math.cos(z + k), min(GROUND, e[1] + 8 * math.sin(z + k)))], (1.2, 1.4, .8), RED, .1, n=12)
    # paper fringes at the two corners, that she uses for hands
    for s in (1, -1):
        for k, (n, col) in enumerate(((15, TEAL), (18, RED), (14, TEAL))):
            w = p['fr'] * (1 + .4 * k) + 1.6 * math.sin(k * 2 + p['fr']); a = K((s * 26, -9))[0]; dx = -si * 0 + (s * 3 * tw + w * .55); f.limb([a, (a[0] + dx + (k - 1) * 2.2, a[1] + n * .42), (a[0] + dx * 1.7 + (k - 1) * 4.6 + w * .3, a[1] + n * (.95 - .03 * abs(w)))], (1.7, 1.8, 1.2), col, .06 - .1 * (s > 0), n=22, line=col[0])
    # the four pieces of paper, the sticks that show through them
    O = (0, -10); t_, r_, b_, l_ = (0, -37), (27, -10), (0, 37), (-27, -10); front = tw * th > 0; S = np.zeros((H, W), bool)
    def sail(A, B, col, v, s): M = [K(A)[0]] + K(*[(A[0] + (B[0] - A[0]) * k / 8 - (A[0] + B[0]) / 2 * .10 * math.sin(math.pi * k / 8), A[1] + (B[1] - A[1]) * k / 8 - ((A[1] + B[1]) / 2 + 10) * .10 * math.sin(math.pi * k / 8)) for k in range(1, 8)]) + [K(B)[0], K(O)[0]]; m = poly(M); f.part(m, col if front else PAPER, v + wr(s) - .006 * (Y - cy), line=col[0] if False else None); return m
    M = {}
    for n, A, B, col, v in (('a', l_, t_, YELLOW, .70), ('b', t_, r_, RED, .56), ('c', r_, b_, YELLOW, .56), ('d', b_, l_, RED, .64)): M[n] = sail(A, B, col, v + (0 if front else -.1), ord(n)); S |= M[n]
    e = S & ~(np.roll(S, 1, 0) & np.roll(S, -1, 0) & np.roll(S, 1, 1) & np.roll(S, -1, 1)); f.rgb[e & (np.roll(S, -1, 1) & np.roll(S, -1, 0))] = PAPER[2]          # the hem, folded over a thread and pasted
    for A, B in ((t_, b_), (l_, r_)): L = K(*[(A[0] + (B[0] - A[0]) * k / 6, A[1] + (B[1] - A[1]) * k / 6) for k in range(7)]); f.stroke(L, YELLOW[0] if front else WOOD[1], .8, inside=S); f.stroke([(x - 1.2, y - .4) for x, y in L], PAPER[2], .45, inside=S)
    for A, d in ((t_, (0, -4)), (r_, (4, 0)), (b_, (0, 3)), (l_, (-4, 0))): f.limb(K(A, (A[0] + d[0], A[1] + d[1])), (1.3, 1.2), WOOD, .15, n=6)
    if front and abs(tw) > .3:
        # patches: a page of newspaper, a strip of tape
        m = f.form(K((6, 4), (17, 1), (15, 12), (8, 17)), NEWS, 2, .16, soft=False, cut=S)
        for k in range(4): f.stroke(K((7.4 + .2 * k, 6 + k * 2.8), (15 - 1.2 * k, 4 + k * 2.6)), NEWS[0], .4, inside=m)
        m = f.form(K((8, -26), (16, -21), (14, -17.6), (6, -22.4)), PAPER, 2, .02, soft=False, cut=S)
        if p['tear'] > .02: k = p['tear']; m = poly(K((-22, -14), (-13, -13 + 2 * k), (-14, -8), (-6, -4), (-9, 1), (-4, 8 * k), (-12, 3 + 3 * k), (-15, -4 + 3 * k), (-20, -7))) & S; f.solid &= ~m; f.lit &= ~m
        for k, (x, y, z) in enumerate(((17, -14, 3.6), (-7, 23, 3.), (3, -30, 2.6))[:p['hole']]): q = K((x, y))[0]; d = np.hypot(X - q[0], Y - q[1]) + 1.6 * noise(X * .8, Y * .8, k); m = (d < z + 1) & S; f.flat((d < z + 2.4) & S & ~m, PAPER[3]); f.solid &= ~m; f.lit &= ~m
        # the face: wax crayon, pressed hard
        cray = lambda L, c=CRAYON[0], w=1.05: f.stroke(K(*L), c, w, inside=S & (noise(X * 1.3, Y * 1.3, 17) > .12), n=44)
        j = p['jaw'] * 11; mt = poly(K((-16, 1), (-9, -1), (-1, .6), (7, -1.6), (14, 0), (10, 5 + j * .7), (2, 7 + j), (-6, 6.6 + j), (-12, 5 + j * .6))) & S; f.flat(mt, CRAYON[0])
        for k in range(6): x = -14.4 + k * 4.7; u, v, w_ = K((x, .4 - (k % 2)), (x + 4.6, .2 - (k % 2) * .6), (x + 2 + (k % 3) * .6, 4.6 + (k % 2) * 1.6 + j * .10)); f.flat(poly([u, v, w_]) & mt, PAPER[3])
        for k in range(4): x = -9 + k * 4.8; u, v, w_ = K((x, 7.6 + j * .92 - .5 * abs(k - 1.5)), (x + 4.4, 7.6 + j * .92 - .5 * abs(k - 1.5)), (x + 2, 3.4 + j * .72)); f.flat(poly([u, v, w_]) & mt, PAPER[2])
        cray(((-18, 3), (-17, -1), (-9, -2.4), (-1, -.8), (7, -3), (15, -1), (16.4, -4)), w=.9)
        for (x, y), rx_, ry_ in (((-9.4, -14.6), 6.4, 6.6), ((7.2, -14.2), 4.9, 5.2)):          # one eye bigger than the other: he was six
            q = K((x, y))[0]; u, v = ((X - q[0]) * co + (Y - q[1]) * si) / tw, (-(X - q[0]) * si + (Y - q[1]) * co) / th; d = np.hypot(u / rx_, v / ry_) + .10 * (noise(X * .5, Y * .5, 9) - .5); op = p['eyes']
            if op > .12: f.flat((d < 1.18) & S, CRAYON[0])
            if op > .12: g = (d < .86) & (np.abs(v) < ry_ * op); f.glow(np.where(g & S, .92 - .5 * (d > .7), 0), WHITEHOT); lk = p['look']; f.flat((np.hypot(u - lk[0] * 2.6, v - lk[1] * 2.6) < 1.9) & g, CRAYON[0])
            else: cray(((x - rx_, y - 1), (x - rx_ * .5, y + 1.6), (x, y + 2.2), (x + rx_ * .5, y + 1.6), (x + rx_, y - 1)), CRAYON[0], 1.3)
        b = 3 * p['brow']; cray(((-17.6, -21 - b), (-12, -22.4 - b * .1), (-3.6, -19 + b)), CRAYON[1], 1.5); cray(((2, -18.6 + b), (8, -21.6 + b * .1), (14, -20.6 - b * .6)), CRAYON[1], 1.4)
        for x, y in ((-18, -5), (15, -6.6)): cray(((x - 2, y), (x + 1, y - 1.8), (x + 2.2, y + .6), (x, y + 1.8), (x - 1, y + .4)), RED[1] if x > 0 else RED[1], .6)
        cray(((-1.6, -9), (-3.6, -5), (-.6, -4.4)), CRAYON[1], .9)
    for x, y, z, k in p['bits']: q = (CX + x, min(GROUND - 1, GROUND + y)); c4, s4 = math.cos(k * 2.1 + x), math.sin(k * 2.1 + x); f.part(poly([(q[0] + a * c4 * z - b * s4 * z * .7, min(GROUND + .3, q[1] + a * s4 * z + b * c4 * z * .7)) for a, b in ((-1, -1), (1, -.8), (.7, 1), (-.8, .7))]), (YELLOW, RED, NEWS, YELLOW)[int(k) % 4], .7)
    f.p = p; return f
WHITEHOT = ramp('b07040', 'f4d090', 'fffae8', 'ffffff')
def idle(i):                                                       # the wind of a corridor is enough for her; every so often she pulls at the reel, in case it lets go this time
    t, b, l, l2, l3 = sway(i); tug = {13: .4, 14: 1., 15: .3, 16: .9, 17: 1.1, 18: .5, 19: .1}.get(i, 0); w = lambda k, a: a * math.sin(tau * (t - k))
    return figure(c=(-6 + 1.6 * l - 4.5 * tug, -62 - 2.4 * b - 3.5 * tug), r=.10 + .06 * l2 - .13 * tug, tw=1 - .06 * (1 + l3) * .5, bow=.5 + .4 * b * .5 + .4 * tug, fr=1.6 * l3 + 2.2 * tug, tail=((-13 + w(.1, 1.6) - 3 * tug, -19 + w(.1, 1.) - 2 * tug), (-28 + w(.2, 2.), -15 + w(.24, 1.8)), (-15 + w(.32, 2.2), -6 + w(.36, 1.4)), (-34 + w(.42, 2.4), -3 + min(1, w(.45, 1.6))), (-46 + w(.5, 2.), -9 + w(.55, 3.))),
        reel=(28 - 2.5 * tug, -2.6 * max(0, tug - .5) * 2, -.30 * tug), line=(20 * (1 - .8 * min(1, tug)), 10 * (1 - .9 * min(1, tug))), eyes={7: .4, 8: .1, 9: .5}.get(i, 1.), brow=.4 + .5 * tug, look=(-.8 + 1.5 * min(1, tug), .2 + .6 * min(1, tug)), jaw=.35 + .3 * tug)
AT = steps(BASE, None, dict(c=(0, -66), r=.02, tw=.94, bow=.8, brow=.7, fr=-2, line=(16, 8), tail=((-6, -22), (-22, -20), (-14, -9), (-32, -4), (-44, -7))), dict(c=(8, -80), r=-.35, tw=.86, bow=1.1, brow=1., jaw=.6, fr=-4, line=(8, 3), tail=((10, -36), (-4, -28), (4, -16), (-14, -9), (-26, -14)), reel=(27, -1, -.1)), dict(c=(12, -98), r=-1.15, tw=.78, bow=1.3, brow=1.2, jaw=1., fr=-5, line=(2, 0), tail=((52, -78), (58, -64), (46, -52), (52, -38), (40, -30)), reel=(25, -4, -.3)),
    dict(c=(-40, -74), r=-2.05, tw=.56, bow=1., jaw=1.1, fr=5, line=(0, -2), tail=((6, -100), (20, -96), (30, -108), (44, -104), (56, -114)), reel=(18, -9, -.7)), dict(c=(-82, -36), r=-2.22, tw=.46, bow=.6, jaw=1.2, brow=1.3, fr=7, line=(0, 0), tail=((-40, -70), (-26, -68), (-14, -80), (0, -78), (12, -90)), reel=(4, -5, -1.3)), dict(c=(-80, -39), r=-2.55, tw=.62, crush=.7, jaw=.6, fr=-3, line=(6, 4), tail=((-52, -74), (-38, -66), (-30, -54), (-14, -50), (-4, -38)), reel=(2, 0, -1.6)),
    dict(c=(-56, -58), r=-4.1, tw=.8, crush=.2, jaw=.5, brow=.7, fr=4, line=(8, 6), tail=((-92, -66), (-98, -50), (-86, -38), (-92, -24), (-80, -14)), reel=(8, 0, -.9)), dict(c=(-28, -78), r=-5.35, tw=.9, crush=0, bow=.9, fr=3, line=(12, 6), jaw=.4, tail=((-58, -44), (-66, -34), (-54, -22), (-64, -10), (-52, -5)), reel=(18, -2, -.4)), dict(c=(-9, -66), r=-6.12, tw=.97, bow=.6, fr=-1.5, brow=.5, line=(18, 9), tail=((-19, -23), (-32, -18), (-20, -8), (-38, -4), (-50, -8)), reel=(26, 0, -.1)))
def attack(i):
    f = idle(0) if i == 0 else figure(**AT[i])
    if i in (4, 5):                                                # a cut so thin that it is felt afterwards
        a, b = ((14, -118), (-58, -58)) if i == 4 else ((-46, -74), (-124, -6)); dx, dy = b[0] - a[0], b[1] - a[1]; L = math.hypot(dx, dy)
        for k in (-14, -5, 5, 14): ox, oy = -dy / L * k, dx / L * k; u = ((X - CX - a[0] - ox) * dx + (Y - GROUND - a[1] - oy) * dy) / L / L; v = np.abs(-(X - CX - a[0] - ox) * dy + (Y - GROUND - a[1] - oy) * dx) / L; f.glow(np.where((u > .1 + .02 * abs(k)) & (u < .98 - .012 * abs(k)) & (v < .5 + .9 * u), .25 + .7 * u, 0) * (~f.solid) * (Y < GROUND), STEELARC)
    if i in (5, 6):
        x, y = CX - 116, GROUND - 20; hot = np.zeros((H, W))
        for k, (a, n) in enumerate(((.62, 30), (.74, 36), (.88, 28))): u = (X - x) * math.cos(a * -1) + (Y - y) * math.sin(a * -1); v = -(X - x) * math.sin(a * -1) + (Y - y) * math.cos(a * -1) + (k - 1) * 7; hot = np.maximum(hot, np.where((np.abs(u) < n * (.8 if i == 5 else 1)) & (np.abs(v) < 1.7 * (1 - np.abs(u) / n / 1.05) * (1.2 if i == 5 else .6)), .95 - .2 * (i - 5), 0))
        f.glow(hot * (~f.solid) * (Y < GROUND), RED[1:] if i == 6 else (RED[2], RED[3], WHITEHOT[2], WHITEHOT[3]))
        if i == 5: dust(f, x + 6, GROUND - 1, 6, 16, .8, 2)
    return f
CT = steps(BASE, None, dict(c=(-6, -57), r=.05, bow=.2, fr=-1, eyes=.7, brow=.1, line=(22, 9)), dict(c=(-5, -53), r=-.05, th=.95, bow=.1, fr=-2, eyes=.4, look=(-.4, .8), jaw=.1, tail=((-12, -11), (-28, -9), (-18, -4), (-36, -3), (-48, -5))), dict(c=(-6, -62), r=0., th=1., bow=1.3, fr=3, eyes=1., look=(-.3, -.8), jaw=.5, brow=-.3, line=(12, 4)), dict(c=(-7, -78), r=-.07, bow=1.6, fr=6, jaw=1., tail=((-6, -30), (-16, -24), (-8, -13), (-20, -7), (-30, -4)), line=(2, 0), reel=(26, -2, -.2)), dict(c=(-8, -91), r=.07, fr=7, tail=((-10, -44), (-2, -34), (-12, -24), (-4, -14), (-14, -7)), reel=(22, -10, -.5)), dict(c=(-5, -94), r=.14, fr=6, look=(-.8, .3), brow=.8, tail=((-12, -47), (-20, -36), (-10, -26), (-20, -15), (-12, -6)), reel=(23, -13, .3)), dict(c=(-8, -92), r=.02, fr=7, tail=((-8, -45), (0, -34), (-10, -24), (-2, -14), (-12, -6)), reel=(24, -9, .1)), dict(c=(-7, -85), r=.08, bow=1.2, jaw=.7, fr=5, tail=((-10, -38), (-20, -30), (-10, -19), (-24, -11), (-32, -5)), reel=(27, -3, 0)), dict(c=(-7, -75), r=.12, bow=.9, jaw=.5, fr=3, brow=.5, tail=((-12, -29), (-25, -23), (-13, -12), (-30, -6), (-41, -6)), reel=(28, 0, 0), line=(12, 5)), dict(c=(-6, -66), r=.11, bow=.6, fr=1, jaw=.35, brow=.4, look=(-.8, .2), tail=((-13, -22), (-28, -17), (-15, -7), (-33, -3), (-45, -8)), line=(18, 9)), None)
def cast(i):
    if i in (0, 11): return idle(0)
    f = figure(**CT[i])
    if 3 <= i <= 9:                                                # the wind, drawn the way he would have drawn it
        hot = np.zeros((H, W)); k = (i - 3) / 6
        for x, h, s in ((-46, 58, 1), (-22, 78, -1), (20, 88, 1), (44, 62, -1)):
            y0 = GROUND - 4 - 62 * k - 6 * (s > 0); n = h * (.45 + .55 * math.sin(math.pi * min(1, k + .15))); q = CX + x; L = [(q, y0), (q + 5 * s, y0 - n * .35), (q - 3 * s, y0 - n * .7), (q + 5 * s, y0 - n), (q + 12 * s, y0 - n + 2), (q + 11 * s, y0 - n + 9), (q + 6 * s, y0 - n + 7)]; m, v, at_, d = tube(L, (.3, .9, 1.2, 1.3, 1.2, 1., .7), 60); hot = np.maximum(hot, m * (.35 + .55 * at_) * (1 - .35 * k))
        f.glow(hot * (~f.solid) * (Y < GROUND), TEAL)
    return f
HT = steps(BASE, dict(c=(6, -66), r=.55, tw=.84, crush=1., eyes=.15, brow=-.8, jaw=1., fr=-6, line=(6, 3), tail=((-22, -30), (-34, -34), (-30, -20), (-46, -16), (-52, -26)), reel=(30, -2, .3), bits=((-30, -80, 3., 0), (-22, -92, 2.6, 1), (-38, -64, 2.4, 2))), dict(c=(14, -72), r=.85, tw=.70, crush=1.4, fr=-8, tail=((-20, -44), (-30, -50), (-32, -36), (-46, -36), (-50, -46)), reel=(33, -5, .6), bits=((-42, -86, 3., 1), (-28, -104, 2.6, 2), (-52, -60, 2.4, 3))), dict(c=(8, -64), r=.38, tw=.88, crush=.7, eyes=.5, jaw=.6, fr=3, tail=((-10, -24), (-24, -24), (-18, -12), (-36, -10), (-46, -18)), reel=(32, 0, .3), line=(14, 8), bits=((-50, -70, 3., 2), (-30, -90, 2.6, 3), (-60, -40, 2.4, 0))), dict(c=(-2, -59), r=-.08, tw=.95, crush=.35, eyes=.9, brow=.9, jaw=.4, fr=3, tail=((-14, -16), (-28, -13), (-17, -5), (-35, -3), (-46, -7)), reel=(30, 0, .1), bits=((-46, -44, 3., 3), (-36, -62, 2.6, 0), (-66, -14, 2.4, 1))), dict(c=(-7, -61), r=.14, tw=.98, crush=.12, eyes=1., brow=.6, fr=-1, reel=(28, 0, 0), tail=BASE['tail'], line=(20, 10), bits=((-52, -16, 3., 4), (-34, -30, 2.6, 5), (-67, -1, 2.2, 2))), dict(c=(-6, -62), r=.10, crush=.03, brow=.45, bits=((-53, -1, 2.4, 4), (-37, -4, 2.2, 5))), None)
def hurt(i): return idle(0) if i == 6 else figure(**HT[i])
DT = steps(BASE, dict(HT[0]), dict(HT[1]), dict(HT[2], hole=2, tear=.35, brow=-.8), dict(c=(4, -72), r=.12, tw=1., crush=.3, cut=1, hole=2, tear=.45, eyes=1.1, brow=-1., look=(.9, .9), jaw=.7, bow=.8, fr=2, line=(4, 0), reel=(33, 0, .5), tail=((-4, -30), (-18, -24), (-8, -13), (-24, -8), (-34, -12)), bits=((-48, -30, 3., 2), (-36, -40, 2.6, 3))), dict(c=(-16, -66), r=-.55, tw=.9, look=(.8, 1.), line=(8, 0), fr=5, tail=((8, -30), (-4, -20), (6, -10), (-8, -5), (-20, -6)), bits=()), dict(c=(-26, -54), r=-.80, tw=.85, th=.92, bow=1.1, jaw=.4, line=(10, 0), hole=3, tail=((6, -26), (14, -16), (2, -8), (12, -4), (-2, -3))), dict(c=(-2, -44), r=.10, tw=1., th=.70, bow=.4, line=(-4, 0), fr=-3, eyes=.8, look=(-.3, .6), tail=((-2, -14), (8, -10), (16, -4), (2, -3), (-12, -4))), dict(c=(16, -32), r=.62, tw=.92, th=.62, bow=.9, line=(-8, 0), fr=-4, eyes=.7, tail=((-8, -12), (-18, -10), (-10, -4), (-24, -3), (-36, -5))), dict(c=(4, -20), r=.10, tw=1.02, th=.40, bow=.3, fr=2, eyes=.55, jaw=.2, brow=-.7, line=(-3, 0), tail=((-8, -5), (-20, -6), (-14, -2), (-32, -3), (-44, -5))), dict(c=(-6, -8), r=.03, tw=1.05, th=.24, bow=.1, fr=0, eyes=.4, tail=((-20, -2), (-30, -5), (-36, -2), (-48, -3), (-58, -2))), dict(c=(-7, -6), th=.17, r=0., eyes=.3, bow=0.))
def death(i):
    f = figure(**DT[min(i, len(DT) - 1)])
    if i == 9: dust(f, CX - 6, GROUND - 1, 7, 34, .7, 3)
    f.gone = {11: .10, 12: .27, 13: .47, 14: .68, 15: .90, 16: 9}.get(i, 0); return f
CLIPS = dict(idle=(idle, 24), attack=(attack, 10), cast=(cast, 12), hurt=(hurt, 7), death=(death, 17)); STRIKES = dict(attack=[5]); VOICE, LIGHT, BITS = 'crow', WHITEHOT, YELLOW
