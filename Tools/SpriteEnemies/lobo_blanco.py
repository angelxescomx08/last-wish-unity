"""Lobo de la Tormenta: nobody brought him. The blizzard was already walking on four legs when it got here."""
import kit; CANVAS = (300, 170, 176, 146); kit.canvas(*CANVAS)
from kit import *
FUR = ramp('1a2044', '43568c', '7f9ac6', 'b6cde8', 'e2eefa', 'ffffff'); STORM = ramp('10122a', '232c52', '3c4d7a', '5f78a6', '8fa9cc'); GUM = ramp('34081a', '8a1830', 'd8445a', 'ff9a9c'); TOOTH = ramp('6a6478', 'c8c0c0', 'fffaf0'); EYE = ramp('5a2a00', 'd88a10', 'ffd83c', 'fffbd0'); SNOW = ramp('4a5f94', '86a2cc', 'c0d8f0', 'f4faff')
PALETTE = FUR + STORM + GUM + TOOTH
#  sh, rp: top of the shoulders and of the rump; belly: how low it hangs; hd: middle of the head and its turn (+ the muzzle goes up); f1, f2: elbow, wrist and paw of the fore legs (near, far); h1, h2: knee, hock and paw behind; wind: how the mane is blown (along, up); tail: its curve; ear: -1 flat 1 up
BASE = dict(sh=(1., -60.), rp=(26., -48.), belly=0., hd=(-26., -38., -.08), jaw=.30, snarl=1., eyes=.9, brow=.7, ear=.3, f1=((-6., -24.), (-13., -12.), (-17., 0.)), f2=((8., -24.), (7., -12.), (7., 0.)), h1=((21., -23.), (33., -14.), (27., 0.)), h2=((31., -24.), (44., -17.), (43., 0.)),
            wind=(1., -.10), puff=1., tail=((30., -44.), (37., -41.), (44., -43.), (49., -50.), (51., -58.)), lick=0., drift=0., gust=0., wrap=0, bury=0.)
def figure(**kw):
    p = dict(BASE); p.update(kw); f = Fig(); G = lambda q: (CX + q[0], min(GROUND + .4, GROUND + q[1])) + tuple(q[2:]); wx, wy = p['wind']; pf = p['puff']
    sx, sy = p['sh']; rx, ry = p['rp']; L = math.hypot(rx - sx, ry - sy); ux, uy = (rx - sx) / L, (ry - sy) / L; B = lambda s, n: G((sx + ux * s * L - uy * n, sy + uy * s * L + ux * n)); an = math.atan2(uy, ux)
    U, V = (X - CX) * math.cos(an) + (Y - GROUND) * math.sin(an), -(X - CX) * math.sin(an) + (Y - GROUND) * math.cos(an); coat = .26 * (noise(U * .13, V * .55, 4) - .5) + .10 * (noise(U * .4, V * .7, 6) - .5); hair = lambda q, d: coat * .9
    def lock(x, y, a, n, w, r, lo, line, b=0.):                    # one tongue of fur: broad root, the tip where the wind leaves it
        c, s = math.cos(a), math.sin(a); q = lambda u, v: (x + u * c - v * s, min(GROUND + .4, y + u * s + v * c)); f.form([q(-w * .5, 0), q(n * .12, -w * .62), q(n * .55, -w * .42 + b * .5), q(n, b) + (1,), q(n * .5, w * .40 + b * .5), q(n * .1, w * .6)], r, 3.4, lo, line=line)
    def paw(q, lo):
        x, y = q; f.form([(x - 8, y + .4), (x - 8, y - 3.6), (x - 3, y - 6), (x + 3, y - 5), (x + 4.6, y - 1), (x + 3, y + .4)], FUR, 4, lo, line=FUR[1])
        for k in range(3): f.stroke([(x - 5.4 + k * 2.8, y - 3.6), (x - 5.8 + k * 2.8, y - .6)], FUR[1], .5); f.slab([(x - 8.4 + k * 2.8, y - 1.2), (x - 6.6 + k * 2.8, y - 1.2), (x - 8.8 + k * 2.8, y + 1.6)], STORM, .2)
    def fore(top, J, lo):
        e, w, q = (G(z) for z in J); a = G(top); f.limb([a, ((a[0] + e[0]) / 2 + 1, (a[1] + e[1]) / 2), e, w, (q[0] + 1.4, q[1] - 3)], (10, 8., 5.4, 3.7, 3.5), FUR, lo, hair, n=50, line=FUR[1]); paw(q, lo + .06)
        for k in (0, 1): lock(e[0] + 3 - k, e[1] + 1 + 4 * k, 1.0 - .2 * k, 7 - k, 4, FUR, lo - .05, FUR[1])
    def hind(top, J, lo):
        n, c, q = (G(z) for z in J); a = G(top); f.limb([c, ((c[0] + q[0]) / 2 + .8, (c[1] + q[1]) / 2), (q[0] + 1.4, q[1] - 3)], (3.6, 3.1, 3.4), FUR, lo, n=26, line=FUR[1]); paw(q, lo + .06)
        T_ = [(a[0], a[1]), ((a[0] + n[0]) / 2 - 2, (a[1] + n[1]) / 2 + 1), n, ((n[0] + c[0]) / 2 + 1, (n[1] + c[1]) / 2), c]; f.limb(T_, (11.5, 10, 6.8, 4.4, 3.4), FUR, lo - .08, hair, n=56, line=FUR[1])
        for t, o, n_ in ((.42, 4.6, 7), (.30, 6, 9), (.36, -4, 8), (.18, 6.6, 9), (.20, -3, 9), (.08, 2, 9)): z = curve(T_, t); lock(z[0] + o, z[1] - 2, 1.0 if o > 0 else 1.5, n_, 5.4, FUR, lo - .04 + (.06 if o < 0 else 0), FUR[1] if o > 0 else FUR[2])
    # the tail is already weather: locks that open and go
    hind((rx + 3 , ry + 11), p['h2'], -.24); fore((sx + 8, sy + 22), p['f2'], -.24)
    def brush():
        T = [G(q) for q in p['tail']]
        for k in range(7):
            t = .94 - .15 * k; z, z0 = curve(T, t), curve(T, max(0, t - .1)); a = math.atan2(z[1] - z0[1], z[0] - z0[0])
            for s in (-1, 1): lock(z[0], z[1], a + s * (.42 + .05 * k), 15 - .8 * k, 7.6, STORM if s < 0 and k > 1 else FUR, (-.04 if s > 0 else .06) - .02 * k, STORM[1] if s < 0 and k > 1 else FUR[1], 2 * wy)
    if not p['wrap']: brush()
    # one long body, that hangs from the shoulders
    bl = p['belly']; m = f.form([B(-.10, 3), B(.06, -3), B(.3, 2), B(.6, 1.6), B(.88, -2.6), B(1.12, 1), B(1.26, 11), B(1.14, 22), B(.86, 23 + bl), B(.55, 24 + bl), B(.28, 31 + bl), B(.02, 37), B(-.2, 32), B(-.26, 16)], FUR, 13, .02, line=FUR[0], add=coat)
    for k in range(7): z = B(.22 + .11 * k, 22 + bl + 5.5 * (1 - k / 6)); lock(z[0], z[1], an + .75, 9 - .4 * k, 5.4, FUR, -.16, FUR[1])          # the fringe of the belly
    s_ = ring([B(-.1, -4), B(.3, -2), B(.88, -6), B(1.16, -2), B(1.3, 9), B(1.12, 14), B(.9, 9), B(.72, 12), B(.55, 8), B(.34, 12), B(.1, 8)]) & m; f.ink(s_, STORM, relief(m, 13) + coat * 1.4 - .14)          # a saddle the colour of the sky he came with
    for k in range(6): z = B(.34 + .14 * k, 7 + 3 * (k % 2)); lock(z[0], z[1], an + .55, 9, 5, STORM, -.16 + .06 * (k % 2), STORM[0])
    for k in range(6): z = B(.40 + .12 * k, 1 + .6 * (k % 2)); lock(z[0], z[1], an - .12 + wy, 10 * pf, 4.6, STORM, -.06, STORM[0])                                  # hackles
    hind((rx - .5, ry + 12), p['h1'], .06); fore((sx - 3, sy + 24), p['f1'], .05)
    # mane: rings of locks around the neck, the wind takes them all to the same side
    hx_, hy_, r = p['hd']; nx, ny = G((sx * .55 + hx_ * .45 + 1, (sy + 14) * .55 + hy_ * .45)); toh = math.atan2(hy_ - sy - 14, hx_ - sx)
    for q, (n, r0, ln, w, R_, lo) in enumerate(((11, 15, 25, 9.5, STORM, .02), (11, 12, 22, 9., FUR, -.12), (10, 8.5, 19, 8.6, FUR, .02), (9, 4., 16, 8., FUR, .12))):
        for k in sorted(range(n), key=lambda k: -abs(k - (n - 1) / 2)):
            u = -1 + 2 * k / (n - 1); a = toh + math.pi - u * (2.15 - .1 * q); dx, dy = math.cos(a), math.sin(a); x, y = nx + (hx_ - sx) * .10 * q + dx * r0 * .8, ny + (hy_ - sy - 14) * .10 * q + dy * r0 * 1.12; vx, vy = dx * .9 + wx * .62 * pf, dy * .9 + wy * .8 + .10 * math.sin(k * 2.4 + q) + .13 * math.sin(tau * p['gust'] - k * .8 - q)
            if q == 0 and u < -.35: continue
            lock(x, y, math.atan2(vy, vx), ln * pf * (.86 + .22 * ((k * 5 + q * 3) % 4) / 3), w, R_, lo + .05 * math.sin(k * 1.9 + q), STORM[0] if R_ is STORM else FUR[1] if q > 1 else FUR[0], 3 * wy * pf)
    for k in range(4): z = B(-.24 + .03 * k, 13 + 6 * k); lock(z[0] - 1, z[1], 1.75 - .16 * k + .12 * wy, 12, 7, FUR, .0 - .05 * k, FUR[1], 1.5 * wx)          # bib
    # head: a long wedge, low, with the brow over the eyes
    hx_, hy_ = CX + hx_, GROUND + hy_; c, s = math.cos(r), math.sin(r); K = lambda *L: [(hx_ + (q[0] * c - q[1] * s) * 1.12, hy_ + (q[0] * s + q[1] * c) * 1.12) + tuple(q[2:]) for q in L]; j = p['jaw']; sn = p['snarl']; ea = p['ear']
    ear = lambda x, y, lo, k: (f.form(K((x - 4.4, y + 3), (x + 1 + 4 * (1 - ea), y - 13 * k * (.55 + .45 * ea), 1), (x + 6.4 + 1 * (1 - ea), y - 4 * ea), (x + 7, y + 5)), STORM, 3, lo, line=STORM[0]), f.form(K((x - 1.6, y + 2), (x + 1.4 + 3.6 * (1 - ea), y - 9 * k * (.55 + .45 * ea), 1), (x + 3.6, y + 2)), GUM, 2, -.04, line=STORM[1]))
    ear(-5, -11, -.12, .92)
    J = about((5, 5), -j * .72); M = lambda *L: K(*[J(q) for q in L])
    f.form(M((7, 3), (5, 10), (-4, 12.4), (-14, 11), (-21, 9.4), (-22.4, 6.6), (-14, 5.6), (-4, 5)), FUR, 4, -.10, line=FUR[0])
    if j > .2:
        f.flat(ring(K((-20, 3), (5, 4)) + M((2, 8), (-8, 9.4), (-19, 7.8))), GUM[0]); f.form(M((2, 6.4), (-7, 4.6), (-15, 4.4 - 1.5 * j), (-18.6, 6.4 - 1.5 * j), (-14, 8), (-4, 9)), GUM, 2, .16, line=GUM[1])
        f.teeth(M((-21, 7.6))[0], M((-6, 8.6))[0], 6, -3.8, TOOTH, .97)
    for a_, n_ in ((.9, 13), (.55, 15), (.25, 14)): z = K((8, 6 - 5 * (.9 - a_)))[0]; lock(z[0], z[1], a_ + r * .5 + .2 * wy, n_ * (.8 + .2 * pf), 8, FUR, .02, FUR[1])          # cheeks
    h = f.form(K((15, 1), (13, -8), (6, -13), (-2, -13), (-7, -9.4), (-14, -7.4), (-22, -6), (-26.4, -3.4), (-26, .6), (-22, 3.6 - sn), (-14, 4.4 - 1.4 * sn), (-7, 6 - sn), (-1, 10), (7, 11)), FUR, 8, .10, line=FUR[0], add=coat * .5)
    f.ink(ring(K((16, -4), (13, -10), (6, -15), (-3, -15), (-9, -10), (-18, -8), (-25, -7), (-25, -4.4), (-17, -4.2), (-10, -4.8), (-7.4, -2), (-5.6, -5.4), (0, -7.4), (6, -5), (10, 0), (15, 3))) & h, STORM, relief(h, 7) - .13 + coat * .4)
    f.form(K((-22, -6.6), (-27.4, -6.4), (-29, -3.6), (-26.6, -1.2), (-22.8, -2.6)), STORM, 2, -.12); f.flat(ring(K((-27.6, -5.6), (-25.6, -6), (-25.4, -5), (-27.2, -4.6))), STORM[4])
    for k in range(3): f.stroke(K((-19.4 + k * 3.6, -3.6), (-18.2 + k * 3.4, -1.2), (-19.8 + k * 3.4, 1.4 - .5 * sn)), FUR[1], .55)
    f.stroke(K((-25, 1.2), (-21.6, 4 - 1.4 * sn), (-14, 4.8 - 1.4 * sn), (-7, 6.4 - sn), (-1.4, 10)), GUM[1], .9); f.teeth(K((-24, 2 - .6 * sn))[0], K((-6, 6 - sn))[0], 7, 2.6 + 1.2 * sn, TOOTH, .98); z = K((-21.4, 2))[0]; q = K((-20.6, 9.4))[0]; f.slab([(z[0] - 1.6, z[1]), (z[0] + 1.7, z[1]), q], TOOTH, .95)
    if p['lick'] > .05: k = p['lick']; f.form(K((-20, 3), (-26 , 4 - 2 * k), (-30, 0 - 7 * k), (-28, -3 - 6 * k), (-26, 1 - 3 * k), (-21, 1)), GUM, 2, .24)
    for x, w, sl in ((-12.6, 2.6, .5), (-2.8, 4.4, -.4)):
        q = K((x, -4.6))[0]; f.flat((np.hypot((X - q[0]) / (w + 1.1), (Y - q[1]) / (1.4 + 2.3 * min(1, p['eyes']))) < 1) & h, STORM[0] if p['eyes'] > .06 else FUR[3])
        if p['eyes'] <= .06: f.stroke(K((x - w, -4.4), (x, -2.8), (x + w, -4.8)), STORM[0], .9)
        else: f.eye(q[0], q[1] + .5, w, 3.6, EYE, p['eyes'], sl * (1 + .5 * p['brow']) + r * .7, STORM[0], look=(-1., .4), cut=h); f.flat((np.abs(X - q[0] + 1.) < .7) & (np.abs(Y - q[1] - .3) < 1.8 * p['eyes']) & h, STORM[0])
    b = 1.4 * p['brow']; f.form(K((-9.4, -7 + b * .6), (-7, -10), (0, -12.4), (5, -10.4), (1.4, -9.2), (-5, -7.6 + b * .7)), FUR, 2, .24, line=STORM[0]); f.form(K((-10, -7 + b * .5), (-12, -10), (-16.4, -9.2), (-15.6, -7.8)), FUR, 2, .14, line=STORM[0])
    for a_, x, y, n_ in ((-.1, 13, -4, 14), (.25, 12, 1, 14)): z = K((x, y))[0]; lock(z[0], z[1], a_ + r * .5 + .3 * wy, n_ * pf, 7, FUR, .14, FUR[1])
    ear(5, -9, .10, 1.25)
    if p['wrap']: brush()
    if p['bury'] > .02:                                            # his own weather puts him to bed
        b = p['bury']; n = 15; m = f.form([(CX - 50 - 8 * b, GROUND + .4)] + [(CX - 50 + 7.2 * k, GROUND + 1 - b * (30 * math.sin(math.pi * (k + 1) / (n + 1)) ** .8 + 3 * math.sin(k * 2.3))) for k in range(n)] + [(CX + 58 + 8 * b, GROUND + .4)], FUR, 9, .10, .12, line=FUR[2])
        f.solid &= ~(Y > GROUND + 1)
    f.p = p; f.mane = (nx, ny); return f
def flakes(f, t, k=1., n=8):                                      # what the mane loses, always downwind
    sparks(f, [(CX + 14 + 46 * u, GROUND - 74 + 26 * (j * 5 % n) / n + 5 * math.sin(tau * u + j) - 4 * u, (1.15 if j % 3 == 0 else .8) * k * (1 - .4 * u)) for j in range(n) for u in [(t + j / n) % 1] if .06 < u < .94], FROST)
def idle(i):
    t, b, l, l2, l3 = sway(i); step = max(0., math.sin(tau * (t - .30) * 2.0)) if .30 < t < .55 else 0.; g = math.sin(tau * 2 * t)
    f = figure(sh=(1 + 1.6 * l, -60 - .9 * b + .8 * step), rp=(26 + 1. * l, -48 + .7 * l2), hd=(-26 + 2.2 * l2, -38 + 1.7 * l3 - .4 * b, -.08 + .05 * l2), jaw=.30 + .07 * b, f1=((-6 - 2.5 * step, -24 - 3 * step), (-13 - 2.5 * step, -12 - 5 * step), (-17 - 1.5 * step, -6.5 * step)), wind=(1 + .10 * g, -.10 + .10 * l2), gust=2 * t, puff=1 + .025 * g,
        tail=((30, -44), (37, -41 + .6 * l), (44, -43 + 1.4 * l2), (49 + 1.4 * l3, -50 + 1.6 * l2), (51 + 3 * l3, -58 - 1.4 * l3)), ear=-.35 if i in (4, 5) else .3, eyes={12: .5, 13: .05, 14: .55}.get(i, .9), lick={17: .35, 18: .9, 19: .95, 20: .4}.get(i, 0))
    flakes(f, t); return f
RUN = dict(tail=((9., -50.), (19., -53.), (29., -56.), (38., -56.), (47., -52.)), wind=(1.35, .0), ear=-.6)
AT = steps(BASE, None, dict(sh=(5, -54), rp=(28, -49), hd=(-20, -34, -.12), jaw=.12, ear=-.3, brow=1., f1=((-3, -22), (-12, -11), (-17, 0)), tail=((32, -45), (40, -44), (46, -49), (50, -57), (48, -65)), gust=.2), dict(sh=(11, -45), rp=(31, -51), hd=(-12, -27, -.16), ear=-.8, f1=((2, -18), (-9, -9), (-15, 0)), f2=((15, -18), (9, -9), (7, 0)), h1=((26, -24), (39, -15), (31, 0)), h2=((36, -26), (48, -18), (45, 0)), tail=((35, -46), (43, -44), (52, -47), (58, -54), (60, -62)), puff=1.05, gust=.4),
    dict(sh=(16, -39), rp=(34, -48), hd=(-6, -23, -.10), ear=-1., eyes=1.1, jaw=.2, f1=((6, -14), (-6, -7), (-13, 0)), f2=((19, -14), (11, -7), (8, 0)), h1=((27, -22), (43, -15), (34, 0)), h2=((38, -24), (52, -17), (47, 0)), tail=((38, -43), (47, -41), (56, -45), (61, -53), (60, -61)), puff=1.12, wind=(.9, -.3), gust=.6),
    dict(RUN, sh=(-34, -64), rp=(-2, -56), hd=(-66, -62, .10), jaw=1.05, eyes=1.1, brow=1., puff=1.05, f1=((-52, -47), (-68, -47), (-82, -42)), f2=((-46, -44), (-62, -38), (-74, -32)), h1=((4, -34), (21, -30), (33, -18)), h2=((10, -38), (27, -37), (41, -27)), gust=.8),
    dict(RUN, sh=(-60, -56), rp=(-26, -60), hd=(-93, -46, -.22), jaw=.16, eyes=1., f1=((-76, -32), (-86, -22), (-94, -10)), f2=((-62, -30), (-66, -18), (-74, -6)), h1=((-24, -36), (-8, -30), (0, -14)), h2=((-16, -40), (1, -38), (13, -26)), tail=((-19, -58), (-9, -63), (1, -67), (11, -67), (20, -62)), gust=1.), dict(sh=(-56, -50), rp=(-27, -49), hd=(-88, -38, .22), jaw=.10, eyes=.7, f1=((-62, -22), (-71, -11), (-76, 0)), f2=((-49, -22), (-51, -11), (-53, 0)), h1=((-31, -23), (-18, -14), (-24, 0)), h2=((-20, -24), (-7, -17), (-7, 0)), tail=((-20, -46), (-11, -47), (-3, -52), (2, -60), (1, -68)), wind=(.7, -.3), puff=1.08, gust=1.2),
    dict(sh=(-30, -65), rp=(-3, -54), hd=(-57, -49, .02), jaw=.25, ear=.1, f1=((-37, -33), (-46, -24), (-46, -12)), f2=((-24, -33), (-28, -22), (-27, -9)), h1=((-9, -30), (4, -21), (-4, -6)), h2=((2, -30), (15, -23), (11, -8)), tail=((2, -50), (9, -45), (17, -42), (25, -44), (31, -50)), wind=(.6, .3), puff=1., gust=1.4), dict(new=1, sh=(-3, -53), rp=(24, -45), hd=(-31, -32, -.12), ear=0., f1=((-9, -21), (-16, -11), (-19, 0)), f2=((6, -21), (5, -11), (6, 0)), h1=((18, -21), (32, -13), (26, 0)), wind=(.9, -.4), tail=((28, -42), (36, -40), (43, -45), (46, -53), (44, -61)), gust=1.6), dict(new=1, sh=(0, -59), hd=(-27, -37, -.10), gust=1.8))
def attack(i):
    f = idle(0) if i == 0 else figure(**AT[i])
    if i == 4: dust(f, CX + 30, GROUND - 2, 7, 22, .9, 2, SNOW); flakes(f, .3, 1.1)
    if i == 5:
        f.glow(blast(CX - 124, GROUND - 40, 19, 1., 3, 1.1) * (~f.solid), FROST); sparks(f, [(CX - 122 + 27 * math.cos(k * 1.1 + 1.7), GROUND - 42 + 24 * math.sin(k * 1.1 + 1.7), 1.3) for k in range(6)], HEXED[:4] + [GUM[2]])
        for k in range(3): m = tube([(CX - 34 + 8 * k, GROUND - 66 + 14 * k), (CX - 4 + 6 * k, GROUND - 68 + 14 * k), (CX + 30 - 6 * k, GROUND - 62 + 13 * k)], (.3, 1.1, .3))[0]; f.glow(np.where(m & ~f.solid, .6, 0), FROST)
    if i == 6: f.glow(blast(CX - 124, GROUND - 38, 17, .34, 5) * (~f.solid), FROST); dust(f, CX - 60, GROUND - 1, 8, 32, .8, 4, SNOW)
    if i == 8: dust(f, CX + 4, GROUND - 1, 6, 26, .6, 3, SNOW)
    return f
SIT = dict(h1=((11., -18.), (31., -8.), (17., 0.)), h2=((22., -18.), (42., -8.), (30., 0.)), f1=((-6., -26.), (-10., -13.), (-13., 0.)), f2=((7., -26.), (5., -13.), (4., 0.)))
CT = steps(BASE, None, dict(sh=(3, -60), rp=(27, -45), hd=(-24, -46, .16), jaw=.12, brow=.2, ear=.8, wind=(.8, .1), gust=.15), dict(SIT, sh=(2, -61), rp=(25, -36), hd=(-20, -59, .45), eyes=.5, brow=0., tail=((33, -20), (42, -14), (50, -13), (57, -18), (60, -26)), gust=.3), dict(sh=(2, -63), rp=(24, -31), hd=(-16, -70, .84), eyes=.2, ear=-.2, jaw=.1, wind=(.8, .3), gust=.45), dict(sh=(0, -65), hd=(-13, -78, 1.10), jaw=.42, eyes=.05, ear=-.6, wind=(1., .5), puff=1.10, tail=((33, -20), (43, -16), (52, -20), (58, -28), (58, -37)), gust=.7), dict(hd=(-13, -80, 1.18), jaw=.55, puff=1.18, wind=(1.1, .2), gust=.95), dict(hd=(-14, -80, 1.14), jaw=.60, puff=1.20, wind=(1.1, -.2), gust=1.2), dict(hd=(-13, -79, 1.20), jaw=.55, puff=1.17, wind=(1.1, .1), gust=1.45), dict(hd=(-14, -76, 1.02), jaw=.35, puff=1.10, wind=(1., .1), gust=1.7),
    dict(sh=(2, -62), rp=(25, -37), hd=(-20, -59, .40), jaw=.12, eyes=.9, ear=.5, brow=.9, puff=1.04, wind=(1., -.1), gust=1.9), dict(new=1, sh=(2, -60), rp=(26, -46), hd=(-25, -43, .04), jaw=.2, brow=1., gust=2.), None)
def cast(i):
    if i in (0, 11): return idle(0)
    f = figure(**CT[i])
    if 3 <= i <= 9:                                                # the storm answers, and comes to see who called
        k = (.4, .85, 1., 1., .9, .7, .35)[i - 3]
        for j, (h, R) in enumerate(((10, 58), (34, 48), (60, 40), (88, 34), (112, 26))):
            a = i * 1.25 + j * 1.7; d = np.hypot(X - CX - 4, (Y - GROUND + h) / .26); an = (np.arctan2((Y - GROUND + h) / .26, X - CX - 4) - a) % tau; q = np.clip(an / 4.4, 0, 1); w = 7 * np.sin(q ** 1.4 * math.pi) + .3
            f.glow(np.where((an < 4.4) & (d < R) & (d > R - w) & ~f.solid & (Y < GROUND), k * (.2 + .7 * q ** 1.4) * (.75 + .5 * noise(d * .5, q * 9 + i, 17)), 0), FROST)
        sparks(f, [(CX + 4 + (30 + 7 * (j % 5)) * math.cos(j * 1.7 + i * .9), GROUND - 8 - (j * 29 + i * 9) % 118, 1.25 if (i + j) % 3 == 0 else .85) for j in range(16)], FROST)
        f.smoke([(CX + 4 + 54 * math.cos(j * 1.26 + i * .6), GROUND - 4 - 3 * abs(math.sin(j * 2 + i)), 6.5 * k, 1.) for j in range(7)], SNOW, seed=3)
    return f
HT = steps(BASE, dict(sh=(10, -60), rp=(34, -53), hd=(-10, -60, .62), jaw=.95, eyes=.05, ear=-1., snarl=.2, brow=-.6, f1=((-2, -36), (-16, -34), (-24, -24)), f2=((14, -30), (4, -22), (-2, -12)), h1=((32, -26), (45, -17), (39, 0)), h2=((41, -27), (54, -18), (51, 0)), tail=((39, -48), (47, -52), (54, -48), (60, -40), (68, -36)), wind=(1.3, -.5), puff=1.1, gust=.3), dict(sh=(16, -58), rp=(39, -54), hd=(-3, -62, .85), f1=((4, -36), (-9, -40), (-18, -36)), f2=((20, -32), (8, -28), (0, -22)), wind=(1.4, -.2), gust=.6), dict(sh=(13, -52), rp=(37, -46), hd=(-12, -40, .2), jaw=.4, eyes=.4, f1=((3, -21), (-4, -11), (-6, 0)), f2=((20, -21), (19, -11), (18, 0)), h1=((31, -22), (44, -13), (37, 0)), h2=((41, -22), (54, -16), (52, 0)), wind=(.7, .6), tail=((42, -42), (50, -38), (58, -36), (65, -40), (69, -48)), gust=.9), dict(new=1, sh=(7, -54), rp=(31, -46), hd=(-19, -33, -.14), jaw=.45, ear=-.6, brow=1.1, f1=((-1, -21), (-8, -11), (-11, 0)), f2=((14, -21), (12, -11), (12, 0)), h1=((26, -22), (38, -13), (32, 0)), h2=((36, -23), (49, -16), (47, 0)), tail=((35, -42), (43, -40), (50, -45), (54, -53), (54, -61)), puff=1.12, wind=(.9, -.4), gust=1.2), dict(new=1, sh=(3, -58), rp=(28, -47), hd=(-24, -36, -.10), jaw=.4, ear=-.2, brow=1., puff=1.06, gust=1.5), dict(new=1, sh=(1, -59), gust=1.8), None)
def hurt(i): return idle(0) if i == 6 else figure(**HT[i])
LIE = dict(sh=(0., -31.), rp=(27., -30.), f1=((-10., -8.), (-22., -4.), (-31., 0.)), f2=((2., -9.), (-12., -5.), (-22., 0.)), h1=((14., -14.), (34., -5.), (16., 0.)), h2=((26., -14.), (44., -6.), (34., 0.)))
DT = steps(BASE, dict(HT[0]), dict(HT[1]), dict(HT[2]), dict(SIT, new=1, sh=(6, -56), rp=(28, -34), hd=(-13, -62, .75), jaw=.3, eyes=.3, snarl=.3, brow=-.6, ear=-.4, wind=(.7, .3), puff=.98, tail=((37, -18), (46, -12), (54, -9), (61, -9), (68, -12)), gust=.4), dict(sh=(5, -57), hd=(-10, -70, 1.05), jaw=.40, eyes=.05, gust=.7), dict(sh=(5, -52), rp=(29, -32), hd=(-16, -56, .5), jaw=.14, wind=(.6, .5), puff=.94, gust=1.), dict(LIE, sh=(2, -38), hd=(-24, -29, .05), jaw=.1, eyes=.15, snarl=0., brow=-.4, puff=.88, wind=(.7, .5), tail=((36, -16), (46, -10), (55, -7), (62, -8), (68, -12)), bury=.12, gust=1.2), dict(sh=(0, -31), hd=(-27, -17, -.05), eyes=.05, wind=(.7, .3), puff=.84, tail=((38, -12), (42, -4), (30, -3), (16, -4), (4, -5)), wrap=1, bury=.25, gust=1.4), dict(sh=(-1, -30), hd=(-27, -15, -.08), tail=((36, -9), (32, -3), (16, -4), (-2, -5), (-20, -6)), bury=.5, gust=1.5), dict(bury=.72, gust=1.6), dict(bury=.9, gust=1.7), dict(bury=1., gust=1.75))
def death(i):
    f = figure(**DT[min(i, len(DT) - 1)])
    if i >= 6: flakes(f, i * .13, 1., 11); sparks(f, [(CX - 46 + (j * 37 + i * 5) % 104, GROUND - 74 + (j * 23 + i * 9) % 70, .9 + .3 * (j % 2)) for j in range(12)], FROST)
    if i in (6, 7, 8): dust(f, CX, GROUND - 2, 9, 50, .8, 4, SNOW)
    f.gone = {11: .10, 12: .27, 13: .47, 14: .68, 15: .90, 16: 9}.get(i, 0); return f
CLIPS = dict(idle=(idle, 24), attack=(attack, 10), cast=(cast, 12), hurt=(hurt, 7), death=(death, 17)); STRIKES = dict(attack=[5]); VOICE, LIGHT, BITS = 'emberhound', FROST, FUR
