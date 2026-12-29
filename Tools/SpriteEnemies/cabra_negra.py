"""Cabra Negra: she has not come to take anybody's soul. She has come to eat the contract."""
import kit; CANVAS = (280, 164, 168, 142); kit.canvas(*CANVAS)
from kit import *
HAIR = ramp('0a0914', '161828', '272d44', '455270', '8296b2'); FACE = ramp('1c1826', '4a4450', '887e80', 'c4bab0', 'eee6d4'); HORN = ramp('24161a', '583c30', '96703f', 'd2ac68', 'f6e4ac'); PAPER = ramp('5a4a44', 'b09a74', 'e6d4a4', 'fff6d8'); WAX_ = ramp('3a0a14', '92202a', 'd84a3c', 'ff9a70'); HOOF = ramp('161016', '3c2e30', '746054', 'b09c80'); GUM = ramp('3a1626', '84404e', 'c87c7c')
EYE = ramp('5a2c06', 'd08a18', 'ffd83c', 'fffac0'); GRASS = ramp('10241c', '2c5a2c', '5a9238')
PALETTE = HAIR + FACE + HORN + PAPER + WAX_ + HOOF + GUM
#  sp: the spine, from the neck to the rump; the wool hangs from it: long (how much), flow (where the air takes it), puff (how it stands on end); hd: head and its turn; e, p: knees and hooves in front; k, q: hocks and hooves behind; chew: where the jaw goes; paper: how much of the contract is still outside; curl, pa: how it swings; fly: where it is when nobody holds it; roll: all of her turned over (about pv)
BASE = dict(sp=((-14., -56.), (-2., -55.), (12., -52.), (25., -54.), (35., -51.)), long=1., flow=0., puff=0., hd=(-25., -66., 0.), e1=(-13., -14.), p1=(-14., 0.), e2=(-21., -14.), p2=(-23., 0.), k1=(29., -13.), q1=(25., 0.), k2=(37., -14.), q2=(35., 0.), chew=(0., 0.), paper=1., curl=0., beard=0., ears=0., eyes=.72, brow=0., tail=0., gulp=-1., roll=0., pv=(10., -30.), pa=0., fly=None)
def figure(**kw):
    p = dict(BASE); p.update(kw); f = Fig(); cr, sr = math.cos(p['roll']), math.sin(p['roll']); ox, oy = p['pv']; S = p['sp']; fl, pf, lg = p['flow'], p['puff'], p['long']
    def G(q): x, y = q[0] - ox, q[1] - oy; return (CX + ox + x * cr - y * sr, min(GROUND + .4, GROUND + oy + x * sr + y * cr)) + tuple(q[2:])
    L_ = lambda *L: [G(q) for q in L]
    def leg(a, e, q, lo):                                         # short, straight, and not one step back
        a, e, q = G(a), G(e), G(q); d = math.atan2(q[1] - e[1], q[0] - e[0]); c, s = math.cos(d - math.pi / 2), math.sin(d - math.pi / 2); K = lambda *L: [(q[0] + u * c - v * s, min(GROUND + .4, q[1] + u * s + v * c)) + tuple(w) for u, v, *w in L]
        f.limb([a, ((a[0] + e[0]) / 2, (a[1] + e[1]) / 2), e, K((0, -6))[0]], (7, 5.4, 4, 3.4), HAIR, lo, n=34)
        f.form(K((3.6, -7), (5, -.4, 1), (.6, 0, 1), (.4, -6)), HOOF, 2, lo); f.form(K((.6, -7), (.2, 0, 1), (-6.4, 0, 1), (-4, -7)), HOOF, 2, .12 + lo)
        f.form(K((-4.4, -11), (4.4, -11), (5.4, -6.4, 1), (2.6, -7.4), (.6, -4.6, 1), (-1.6, -7.2), (-5, -5.4, 1)), HAIR, 3, .06 + lo)
    top = lambda t: curve(S, t)
    a, b = top(.12), top(.93); rel = lambda z, dx, dy: (z[0] + dx, z[1] + dy)
    leg(rel(b, 4, 20), p['k2'], p['q2'], -.12); leg(rel(a, -3, 22), p['e2'], p['p2'], -.12)
    z = S[-1]; tl = p['tail']; f.form(L_((z[0] - 2, z[1] - 4), (z[0] + 5 + tl, z[1] - 15), (z[0] + 11 + 2 * tl, z[1] - 19, 1), (z[0] + 11 + tl, z[1] - 13), (z[0] + 15 + tl, z[1] - 12, 1), (z[0] + 8, z[1] - 4), (z[0] + 5, z[1] + 3)), HAIR, 4, .06)
    leg(rel(b, -5, 22), p['k1'], p['q1'], .04); leg(rel(a, 3, 24), p['e1'], p['p1'], .04)
    def wool(t0, t1, n, long, lo, seed, up, r):                  # hair that hangs from the spine to where it wants
        T = np.linspace(t0, t1, n); hem = []
        for i, t in enumerate(T):
            c = top(t); w = (i / (n - 1) - .5) * 2; l = long * (1. if i % 2 else .80) * (1 + .10 * math.sin(i * 2.7 + seed)) * (1 - .10 * w * w); x = c[0] + w * (4 + 7 * pf) + fl * (l / 40) * (1 + .3 * math.sin(i * 1.9)); y = min(-5, c[1] + l - 5 * pf * abs(w)); hem.append((x, y) + ((1,) if i % 2 else ()))
        head = [(top(t)[0], top(t)[1] - up - 5 * pf * (1 + .4 * (i % 2))) + ((1,) if pf > .3 and i % 2 else ()) for i, t in enumerate(np.linspace(t0, t1, 9))]; e = top(t1); o = top(t0)
        m = f.form(L_(*(head + [(e[0] + 7 + 7 * pf, e[1] - 1), (e[0] + 9 + 8 * pf, e[1] + long * .45)] + hem[::-1] + [(o[0] - 9 - 7 * pf, o[1] + long * .52), (o[0] - 8 - 5 * pf, o[1] + 4)])), HAIR, r, lo, .10)
        for i in range(1, 2 * n - 1):
            q = i / (2 * n - 1); c = top(t0 + (t1 - t0) * q); h = curve([z[:2] for z in hem], q); k = .22 + .13 * ((i * 5) % 4); a0 = (c[0] + (h[0] - c[0]) * k * .8, c[1] + (h[1] - c[1]) * k); b0 = (c[0] + (h[0] - c[0]) * (.9 + .06 * (i % 2)), c[1] + (h[1] - c[1]) * (.86 + .1 * (i % 2))); mid = ((a0[0] + b0[0]) / 2 + 1.4 * math.sin(i * 2.1), (a0[1] + b0[1]) / 2); f.stroke(L_(a0, mid, b0), HAIR[0] if i % 3 else HAIR[3], .75 if i % 3 else .6, m)
        for i in range(0, n - 1): c = top(t0 + (t1 - t0) * (i + .5) / (n - 1)); f.stroke(L_((c[0] - 1, c[1] - up + 3), (c[0] + .6 + fl * .1, c[1] - up + 9 + 4 * (i % 2))), HAIR[4], .55, m)
        return m
    wool(.02, 1., 15, 46 * lg, .0, 1, 7, 11)
    # neck, then a second coat over the shoulders
    hx_, hy_, r = p['hd']; c, s = math.cos(r), math.sin(r); K = lambda *L: [G((hx_ + q[0] * c - q[1] * s, hy_ + q[0] * s + q[1] * c) + tuple(q[2:])) for q in L]
    nk = [(S[0][0] + 5, S[0][1] + 5), ((S[0][0] + hx_) / 2 + 5, (S[0][1] + hy_) / 2 + 2), (hx_ + 5, hy_ + 1)]
    # far horn and far ear, behind everything
    def horn(A, wd, lo):
        A = K(*A); f.limb(A, wd, HORN, lo, n=60); t = np.linspace(.08, .8, 8)
        for q in t: z, z2 = curve(A, q), curve(A, q + .03); d = math.atan2(z2[1] - z[1], z2[0] - z[0]); w = np.interp(q, np.linspace(0, 1, len(wd)), wd) - .3; f.stroke([(z[0] - math.sin(d) * w, z[1] + math.cos(d) * w), (z[0] + 1.2 * math.cos(d), z[1] + 1.2 * math.sin(d)), (z[0] + math.sin(d) * w, z[1] - math.cos(d) * w)], HORN[1 if lo > 0 else 0], .7)
    er = p['ears'] * 6
    horn(((-6, -12), (-5, -25), (4, -36), (18, -39), (28, -31)), (4.6, 4.4, 3.8, 2.6, .8), -.14)
    f.form(K((-9, -10), (-17, -15 + er), (-26, -13 + er * 1.6, 1), (-20, -8 + er), (-11, -5)), HAIR, 2, -.02)
    f.limb(L_(*nk), (12.5, 11, 9.4), HAIR, .0, n=26); wool(.0, .46, 9, 27 * lg, .10, 4, 8, 8)
    for i in range(5): q = curve(nk, .25 + .16 * i); f.form(L_((q[0] + 6, q[1] - 6), (q[0] + 13 + 5 * pf + .3 * fl, q[1] - 7 - 3 * pf, 1), (q[0] + 11 + .3 * fl, q[1] + 1), (q[0] + 4, q[1] + 3)), HAIR, 3, .06)
    # beard, that has a life of its own
    bd = p['beard']; cx_, cy_ = p['chew']
    f.form(K((-15 + cx_, 17 + cy_), (-18 + cx_ + bd * .5, 25), (-17 + bd, 36, 1), (-13.4 + bd * .7, 28), (-10 + bd * 1.2, 34, 1), (-8 + bd * .5, 25), (-3 + bd * .8, 28, 1), (-3, 13)), HAIR, 4, .10); f.stroke(K((-12, 18), (-14 + bd * .5, 26), (-15 + bd, 32)), HAIR[4], .5)
    # the jaw, that grinds sideways, and the long face
    f.form(K((-22 + cx_, 15 + cy_), (-21.6 + cx_, 20 + cy_), (-15 + cx_, 22.4 + cy_), (-7 + cx_ * .6, 18.6 + cy_), (1, 9), (-8, 8)), FACE, 4, -.10); f.stroke(K((-21 + cx_ * .7, 16.6 + cy_ * .6), (-14 + cx_ * .7, 17.6 + cy_ * .6), (-8, 14.6)), GUM[0], .9 + .22 * max(0, cy_))
    h = f.form(K((12, -2), (11, -11), (2, -15), (-7, -13), (-12, -7), (-16.6, 2), (-22, 9), (-25, 13), (-23.6, 17), (-17, 17.6), (-9, 15), (0, 12), (8, 8)), HAIR, 8, .10, .1)
    w = relief(h, 8); f.ink(ring(K((-14.4, 1), (-19, 6), (-28, 13), (-24, 20), (-14, 19), (-8.6, 12), (-10, 5))) & h, FACE, w + .10); f.ink(ring(K((-9.6, -14), (-5.4, -14), (-6.4, -4), (-10.4, 5), (-14, 4), (-11, -5))) & h, FACE, w + .14)
    f.stroke(K((-20, 6), (-14.6, 8), (-11, 13)), FACE[1], .5)
    for u, v in ((-22.6, 11.4), (-18.4, 10.4)): f.stroke(K((u - 1, v + .4), (u + .8, v - .6)), FACE[0], .8)
    # eyes: gold, with a slot across them; it does not matter how she turns, the slot is always level
    for u, v, rx, ry, k in ((-12.8, -3.4, 3.2, 3.5, 1), (-1.6, -2.8, 4.8, 4.4, -1)):
        q = K((u, v))[0]; dx, dy = X - q[0], Y - q[1]; o = p['eyes']; e = (dx / rx) ** 2 + (dy / ry) ** 2 < 1; f.flat(((dx / (rx + 1.2)) ** 2 + (dy / (ry + 1.1)) ** 2 < 1) & h, HAIR[0]); lid = dy > ry * (1 - 2 * min(1, o)) + k * dx * .22 * (.6 + p['brow'])
        if o > .08: f.glow(np.where(e & lid & h, (.27 + .15 * (1.2 - np.hypot(dx + 1, dy - .5) / rx)), 0), EYE); f.flat(e & lid & h & (np.abs(dy - .5) < 1.) & (np.abs(dx + .4) < rx * .68), HAIR[0])
        f.stroke([(q[0] - k * rx * 1.25, q[1] - ry - .6), (q[0] + k * .4, q[1] - ry * (.95 - .2 * p['brow']) - .4), (q[0] + k * rx * 1.3, q[1] - ry * (.45 - .5 * p['brow']) - .4)], HAIR[3], 1.)
    f.form(K((-7, -13), (-5, -7), (-7.4, -2, 1), (-1, -7), (2, -4, 1), (5, -9), (7, -7, 1), (8, -13), (2, -16.6), (-5, -16)), HAIR, 3, .12)
    horn(((3, -13), (6, -24), (16, -31), (28, -30), (35, -21)), (5.2, 4.8, 4.2, 3., .8), .06)
    f.form(K((8, -8), (16, -9 + er * .6), (26, -4 + er * 1.6, 1), (19, 0 + er), (9, -1)), HAIR, 3, .14); f.form(K((11, -6), (17, -6 + er * .7), (22, -3.6 + er * 1.4), (16, -2.4 + er * .8)), GUM, 2, .02)
    contract(f, p, K((-20 + cx_ * .8, 17 + cy_ * .4))[0] if p['fly'] is None else (CX + p['fly'][0], GROUND + p['fly'][1]))
    if p['gulp'] >= 0: q = curve(L_(*nk[::-1]), p['gulp']); f.orb(q[0] - 6, q[1] + 4, 5, 4.4, HAIR, .16)
    f.p = p; return f
def contract(f, p, o):                                            # the small print, half eaten
    k = p['paper']
    if k < .05: return
    cu, l = p['curl'], 30 * k; c, s = math.cos(p['pa']), math.sin(p['pa'])
    def A(u, v): u, v = u - 7 + cu * (max(0, v) / 30) ** 1.5 * 9 - 5 * (v / 30), v - 1 + u * .12; return o[0] + u * c + v * s, min(GROUND, o[1] - u * s + v * c)
    m = f.form([A(3, -1) + (1,), A(9, -1.6) + (1,), A(12, 3), A(11.6 + 1.4 * math.sin(cu * 2), l * .5), A(13, l) + (1,), A(8, l + 1.4), A(3, l - 1), A(-3, l + 2.6), A(-6, l + 1) + (1,), A(-5 + 1.2 * math.sin(cu * 2 + 1), l * .5), A(-4, 3)], PAPER, 4, .22, .06)
    for j in range(5):
        v = 5 + j * 3.6
        if v < l - 9: f.stroke([A(-2, v), A(8.6 - 2.4 * (j % 2), v + .4)], PAPER[1], .5, m)
    if l > 14: q = A(6.4, l - 4.6); f.form([(q[0] - 1, q[1]), (q[0] - 3, q[1] + 9), (q[0] - .4, q[1] + 7), (q[0] + 2.4, q[1] + 9.4), (q[0] + 2, q[1])], WAX_, 2, -.1); f.orb(q[0], q[1], 3.7, 3.4, WAX_, .10); f.flat(np.hypot(X - q[0], Y - q[1]) < 1.1, WAX_[1]); f.stroke([A(-3, l - 3), A(-.6, l - 5.6), A(.6, l - 2.6), A(2, l - 4.4)], HAIR[2], .5, m)
def idle(i):
    t, b, l, l2, l3 = sway(i); m = 0. if 13 <= i <= 17 else 1.; w = tau * 4 * t; stare = {12: .5, 13: 1., 14: 1., 15: 1., 16: 1., 17: .5}.get(i, 0.)            # she chews and chews, and in the middle she stops and looks at you
    return figure(sp=((-14 + .3 * l, -56 - .6 * b), (-2, -55 - .9 * b), (12, -52 - .9 * b), (25, -54 - .6 * b), (35, -51 - .3 * b)), hd=(-25 - .5 * l2 - 1.2 * stare, -66 - .7 * l2 + .5 * math.sin(w) * m + 1. * stare, .02 * l2 + .02 * math.sin(w) * m - .05 * stare), chew=(1.8 * math.sin(w) * m, 1.1 * (1 - math.cos(w)) * m), curl=.12 * l3 + .16 * math.sin(w - 1.) * m, beard=1.2 * math.sin(w - .8) * m + .8 * l3, flow=1.4 * l3, ears=.7 if i in (8, 9) else .1 * l2, tail=3 if i in (3, 5, 20) else -1.5 if i in (4, 21) else 0, eyes={7: .4, 8: .06, 9: .5}.get(i, .72 + .22 * stare), brow=.4 * stare)
AT = steps(BASE, None, dict(sp=((-9, -54), (3, -54), (16, -52), (29, -54), (38, -50)), hd=(-19, -61, -.35), brow=.5, eyes=.8, flow=-4, e1=(-10, -14), curl=-.3, beard=-3, ears=.6), dict(sp=((6, -72), (10, -62), (17, -52), (26, -45), (34, -39)), hd=(-4, -86, -.55), brow=.8, e1=(-14, -56), p1=(-8, -40), e2=(-20, -60), p2=(-18, -44), k1=(32, -13), q1=(29, 0), k2=(40, -13), q2=(38, 0), flow=5, long=.94, curl=.3, beard=3, ears=1., tail=2), dict(sp=((9, -81), (13, -70), (19, -57), (27, -47), (34, -39)), hd=(0, -95, -.85), brow=1., eyes=.9, e1=(-12, -68), p1=(-4, -54), e2=(-18, -72), p2=(-13, -57), flow=8, curl=.6, pa=.2, beard=4, tail=4),
    dict(sp=((-30, -66), (-18, -64), (-4, -58), (10, -53), (20, -47)), hd=(-48, -64, -1.05), e1=(-34, -40), p1=(-44, -30), e2=(-40, -44), p2=(-52, -36), k1=(20, -20), q1=(30, -2), k2=(28, -20), q2=(39, -1), flow=17, long=.9, curl=.4, pa=1.2, beard=10, tail=-3, ears=.2), dict(sp=((-48, -43), (-35, -47), (-20, -50), (-6, -51), (5, -49)), hd=(-66, -40, -1.2), e1=(-41, -16), p1=(-34, 0), e2=(-49, -17), p2=(-46, 0), k1=(8, -18), q1=(18, 0), k2=(16, -18), q2=(28, 0), flow=12, long=.86, curl=-.2, pa=1.4, beard=6, eyes=.5, brow=1.2, tail=5), dict(sp=((-46, -45), (-33, -48), (-18, -50), (-4, -51), (7, -49)), hd=(-63, -44, -1.05), flow=-7, eyes=.7, pa=.7, beard=-5, curl=.1, tail=-2),
    dict(sp=((-34, -54), (-22, -54), (-8, -52), (6, -53), (16, -50)), hd=(-47, -62, -.4), e1=(-26, -15), p1=(-20, -4), e2=(-36, -14), p2=(-36, 0), k1=(16, -14), q1=(16, 0), k2=(24, -14), q2=(26, 0), flow=4, long=.96, brow=.6, pa=.2, beard=3, ears=.1, tail=0), dict(sp=((-23, -57), (-11, -56), (3, -53), (16, -54), (26, -51)), hd=(-34, -68, -.1), e1=(-20, -14), p1=(-20, 0), e2=(-28, -16), p2=(-26, -4), k1=(23, -14), q1=(20, 0), k2=(31, -14), q2=(29, -3), flow=-3, long=1., brow=.2, eyes=.72, pa=0., beard=-2), dict(new=1, sp=((-16, -56), (-4, -55), (10, -52), (23, -54), (33, -51)), hd=(-27, -66, 0.), flow=1.5, chew=(1.4, .8), beard=1))
def attack(i):
    f = idle(0) if i == 0 else figure(**AT[i]); s, l = f.solid.copy(), f.lit.copy()
    if i == 4: [sweep(f, CX - 30, GROUND - 44, 58 - 6 * k, 5.4, 3.7, 4., .8, HORN) for k in range(3)]
    if i == 5: f.glow(blast(CX - 96, GROUND - 40, 20, 1., 3, 1.05), EYE); dust(f, CX - 40, GROUND - 1, 8, 26, .9, 3); dust(f, CX + 22, GROUND - 1, 4, 10, .7, 5)
    if i == 6: sparks(f, [(CX - 98 + 24 * math.cos(j * 2.3), GROUND - 40 + 22 * math.sin(j * 1.7), 1.2) for j in range(9)], EYE); dust(f, CX - 40, GROUND - 2, 8, 32, .6, 3)
    f.lit = np.where(s, l, f.lit); return f
CT = steps(BASE, None, dict(hd=(-24, -64, -.06), chew=(2.2, 2.4), paper=.8, brow=.3, beard=2, ears=.3), dict(hd=(-24, -67, .10), chew=(-2., 1.), paper=.52, beard=-2, eyes=.6), dict(hd=(-23, -64, -.04), chew=(2.2, 2.6), paper=.26, beard=2, curl=.2), dict(hd=(-22, -70, .30), chew=(0, .6), paper=0., gulp=.12, eyes=.3, beard=3, ears=.6), dict(hd=(-20, -71, .26), gulp=.62, eyes=.1, puff=.15, beard=2), dict(sp=((-13, -57), (-1, -57), (13, -54), (26, -56), (36, -53)), hd=(-23, -67, -.05), gulp=-1., puff=.65, eyes=1.1, brow=.5, beard=0, ears=.9, tail=2, long=.96), dict(puff=1.1, hd=(-23, -68, -.08), long=.94, tail=4), dict(puff=.95, hd=(-23, -67, -.06), tail=3), dict(new=1, hd=(-23, -63, .14), puff=.35, gulp=.55, eyes=.5, paper=0., chew=(0, .6), beard=-2), dict(new=1, hd=(-26, -66, -.08), puff=.08, chew=(-1.6, 2.6), paper=.7, eyes=.6, curl=-.4, beard=3), None)
def cast(i):
    if i in (0, 11): return idle(0)
    f = figure(**CT[i])
    if 5 <= i <= 8:                                                # everything she looks at gets the shape of her pupils
        k = (.5, .8, 1., .7)[i - 5]; s, l = f.solid.copy(), f.lit.copy(); hot = np.zeros((H, W))
        for j in range(16):
            a = j * tau / 16 + .2; d = (.55 + .45 * k) * (1 + .12 * ((j * 5) % 3)) + .05 * (i - 5); x, y = CX + 8 + 66 * d * math.cos(a), GROUND - 52 + 52 * d * math.sin(a)
            if y < GROUND - 3: g = (np.abs(X - x) < 4.6 * k + (j % 2)) & (np.abs(Y - y) < 1.6); hot = np.maximum(hot, np.where(g, .30 + .2 * (j % 2), 0)); hot = np.maximum(hot, np.where((np.abs(X - x) < 3. * k) & (np.abs(Y - y) < .6), .5, 0))
        f.glow(hot, EYE); f.lit = np.where(s, l, f.lit)
    return f
HT = steps(BASE, dict(sp=((-5, -60), (7, -58), (20, -53), (32, -51), (41, -46)), hd=(-12, -75, .42), chew=(-1, 3), eyes=.12, brow=-1., e1=(-10, -28), p1=(-16, -14), e2=(-18, -30), p2=(-27, -18), k1=(34, -14), q1=(32, 0), k2=(42, -14), q2=(42, 0), flow=-13, pa=-.7, curl=-.5, beard=-9, ears=-.8, tail=-4), dict(sp=((-1, -62), (11, -59), (24, -53), (36, -50), (45, -45)), hd=(-6, -78, .58), flow=-16, p1=(-15, -20), p2=(-26, -26), pa=-.9, beard=-11), dict(sp=((-6, -56), (6, -55), (20, -52), (33, -53), (42, -49)), hd=(-14, -68, .2), eyes=.4, e1=(-5, -14), p1=(-8, 0), e2=(-14, -16), p2=(-20, -3), flow=6, pa=.2, curl=.3, beard=5, ears=.4, tail=2), dict(sp=((-11, -55), (1, -54), (15, -51), (28, -53), (38, -50)), hd=(-21, -62, -.12), eyes=.6, brow=.9, chew=(0, .4), e1=(-12, -14), p1=(-13, 0), e2=(-19, -14), p2=(-22, 0), k1=(31, -13), q1=(29, 0), k2=(39, -14), q2=(38, 0), flow=-3, pa=0., curl=0, beard=-2, ears=.1), dict(new=1, hd=(-24, -64, -.06), brow=.9, eyes=.6, flow=2, beard=1), dict(brow=.5, hd=(-25, -66, -.02), chew=(1.4, .8), flow=.5), None)
def hurt(i): return idle(0) if i == 6 else figure(**HT[i])
STIFF = dict(e1=(-15., -14.), p1=(-17., 0.), e2=(-24., -14.), p2=(-28., 0.), k1=(29., -13.), q1=(31., 0.), k2=(38., -14.), q2=(42., 0.), paper=1.)
DT = steps(BASE, dict(HT[0]), dict(HT[1]), dict(STIFF, new=1, sp=((-10, -57), (2, -56), (15, -53), (28, -55), (38, -52)), hd=(-20, -70, .16), eyes=1.15, brow=-.9, chew=(0, 2.4), ears=-1., tail=4, puff=.25, fly=(-52, -58), pa=-.4, curl=.4), dict(hd=(-20, -71, .18), sp=((-10, -58), (2, -57), (15, -54), (28, -56), (38, -53)), puff=.3, fly=(-60, -66), pa=.3, curl=-.4), dict(roll=.32, pv=(26., 0.), puff=.1, fly=(-62, -74), pa=.7, curl=.5, beard=4), dict(roll=.95, pv=(12., -6.), fly=(-54, -84), pa=.1, curl=-.5, flow=-6, beard=5, long=.9), dict(roll=1.75, pv=(8., -20.), fly=(-38, -92), pa=-.5, curl=.5, hd=(-18, -64, -.5), flow=-6, long=.8), dict(roll=2.75, pv=(2., -31.), hd=(-24, -52, -1.45), fly=(-20, -92), pa=.2, curl=-.5, long=.62, flow=0, eyes=1., beard=0, sp=((-10, -53), (2, -54), (15, -53), (28, -54), (38, -51))), dict(roll=3.0, pv=(0., -30.), hd=(-24, -51, -1.8), fly=(-2, -78), pa=.6, curl=.5, long=.5, eyes=.6), dict(roll=2.94, fly=(8, -62), pa=1.1, curl=-.3, eyes=.25), dict(fly=(14, -44), pa=1.4, curl=-.55, eyes=.05), dict(fly=(15, -40), pa=1.45, curl=-.65, eyes=0.))
def death(i):
    f = figure(**DT[min(i, len(DT) - 1)])
    if i in (7, 8): dust(f, CX + 10, GROUND - 1, 10, 44, 1.1 if i == 7 else .7, 4)
    f.gone = {11: .10, 12: .27, 13: .47, 14: .68, 15: .90, 16: 9}.get(i, 0); return f
CLIPS = dict(idle=(idle, 24), attack=(attack, 10), cast=(cast, 12), hurt=(hurt, 7), death=(death, 17)); STRIKES = dict(attack=[5]); VOICE, LIGHT, BITS = 'minotaur', EYE, PAPER
