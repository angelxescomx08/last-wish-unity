"""Portero de la Cloaca: a wardrobe with teeth. He has a list, and you are not on it. Nobody is on it."""
import kit; CANVAS = (304, 158, 190, 138); kit.canvas(*CANVAS)
from kit import *
SCUTE = ramp('0a1a1e', '16383a', '2f6350', '669a60', 'bcd48c'); JAW = ramp('4c4a34', '9a9058', 'd8cc86', 'faf2c0'); SUIT = ramp('08080f', '131526', '232742', '3b4166', '6e76a0'); SHIRT = ramp('4a4a70', 'a4a4c4', 'e4e2ee', 'ffffff'); BOW = ramp('36061a', '88142c', 'd23040', 'ff8a78'); BRASS = ramp('4a2610', 'a0641c', 'e6ac3a', 'fff0a0'); PAPER = ramp('8a6c4c', 'e4d0a0', 'fffbe4'); WOOD = ramp('28141a', '6a3a28', 'a86c3c'); GLASS = ramp('0a0a18', '30305a', 'a8b4e8'); FANG = ramp('b0a084', 'fffbea'); NEON = ramp('4c0826', 'c01a48', 'ff5468', 'ffb48c', 'fff4d8'); EYE = ramp('5a2008', 'd87014', 'ffc040', 'fff8c0')
PALETTE = SCUTE + JAW + SUIT + SHIRT + BOW + BRASS + PAPER + WOOD + GLASS + FANG
#  s1, a1: near shoulder, elbow and wrist; s2, a2: the far ones; fist: 0 it holds the pencil, 1 closed, 2 open palm; board: the list (from the far hand: x, y, turn; loose=1: on the paper); tail: five points; post: how the two posts tilt; rope: how high its belly is, and how it burns; shades: where the glasses are (from his snout, or loose); cross: the arms crossed
BASE = dict(x=0., y=0., lean=0., sq=1., wide=1., head=(0., 0., 0.), jaw=0., eyes=.6, brow=.3, s1=(20., -67.), a1=((31., -47.), (3., -43.)), s2=(-24., -66.), a2=((-39., -50.), (-32., -41.)), fist=0, board=(-6., -10., -.22), lboard=0, f1=(13., 0.), f2=(-13., 0.), tail=((16., -24.), (34., -16.), (45., -5.), (55., -4.), (61., -12.)), post=(0., 0.), rope=(-19., 0.), shades=(0., 0., 0.), lshades=0, cross=0, rot=0., drop=(0., 0.), pages=(), tick=0., wrap=0)
def figure(**kw):
    p = dict(BASE); p.update(kw); f = Fig(); at0 = bend(p['x'], p['y'], p['lean'], p['sq'], 1., 90.); tn = about((-8, 0), p['rot'], p['drop']); at = lambda q: at0(tn((q[0] * p['wide'],) + tuple(q[1:]))); P = lambda *L: [at(q) for q in L]; free = np.ones((H, W), bool); ro = p['rot']; hideous = lambda q, d: .12 * (noise(X * .45, Y * .45, 7) - .5)
    # the door: two brass posts and a velvet rope
    tops = []
    for x, t in ((-41, p['post'][0]), (45, p['post'][1])):
        B = about((CX + x, GROUND - 1), t); up = lambda a, b: B((CX + x + a, GROUND - 1 + b)); f.form([up(-8, 1), up(-7, -2.4), up(-3, -4), up(3, -4), up(7, -2.4), up(8, 1)], BRASS, 3, .02); f.limb([up(0, -3), up(0, -34)], (1.8, 1.6), BRASS, .06, n=30); f.limb([up(-2.6, -31), up(2.6, -31)], (1.6, 1.6), BRASS, .1, n=8); z = up(0, -37); f.orb(z[0], z[1], 3.4, 3.4, BRASS, .16); tops.append(up(0, -31))
    a, b = tops; m = ((a[0] + b[0]) / 2, GROUND + p['rope'][0]); R_ = [a, ((a[0] * 3 + b[0]) / 4, (a[1] + 2.6 * m[1]) / 3.6), m, ((a[0] + 3 * b[0]) / 4, (b[1] + 2.6 * m[1]) / 3.6), b]; hot = p['rope'][1]
    f.limb(R_, (2.5, 2.7, 2.7, 2.5), BOW, .10, lambda q, d: -.22 * (np.abs(((q * 34) % 1) - .5) > .34), n=90)
    # tail
    def tail():
        T = P(*p['tail']); f.limb(T, (9.5, 7.6, 5.4, 3.4, 1.2), SCUTE, -.03, hideous, n=80)
        for t in np.linspace(.16, .92, 9): c, d = curve(T, t), curve(T, t + .03); L = math.hypot(d[0] - c[0], d[1] - c[1]) or 1; u = ((d[0] - c[0]) / L, (d[1] - c[1]) / L); n = (u[1], -u[0]); w = np.interp(t, np.linspace(0, 1, 5), (9.5, 7.6, 5.4, 3.4, 1.2)) - .6; f.form([(c[0] + n[0] * w - u[0] * 2.4, c[1] + n[1] * w - u[1] * 2.4), (c[0] + n[0] * (w + 3.8) + u[0], c[1] + n[1] * (w + 3.8) + u[1], 1), (c[0] + n[0] * w + u[0] * 2.6, c[1] + n[1] * w + u[1] * 2.6)], SCUTE, 2, .12)
    if not p['wrap']: tail()
    def leg(ft, hx, lo):                                          # trousers made for somebody else, and his own feet
        h, t = at((hx, -28)), ((CX + p['x'] + ft[0], min(GROUND, GROUND + ft[1])) if not ro else at(ft)); v = (t[0] - h[0], t[1] - h[1]); L = math.hypot(*v) or 1; n = (-v[1] / L, v[0] / L); Q = lambda s, o: (h[0] + v[0] * s + n[0] * o, h[1] + v[1] * s + n[1] * o)
        f.form([Q(.6, 5), Q(.84, 5.4), Q(.9, 12), Q(1., 14.6), Q(1., -5), Q(.8, -5.4), Q(.6, -5)], SCUTE, 4, lo + .04, .1); [f.slab([Q(.93, o + 1.6), Q(.93, o - 1.4), Q(1.03, o + 2.2)], FANG, .9) for o in (12.4, 8.6, 4.8)]
        m = f.form([Q(-.2, 10), Q(.3, 9.4), Q(.76, 7.6), Q(.78, -7.6), Q(.3, -9), Q(-.2, -10)], SUIT, 6, lo + .04); f.stroke([Q(.0, 1), Q(.4, 2.4), Q(.76, 1.6)], SUIT[4] if lo > 0 else SUIT[3], .5, m); f.stroke([Q(.5, 8), Q(.56, 3), Q(.5, -3)], SUIT[0], .7, m)
    def hand(c, d, lo, kind):
        u, n = (math.cos(d), math.sin(d)), (-math.sin(d), math.cos(d)); Q = lambda a, b: (c[0] + u[0] * a + n[0] * b, c[1] + u[1] * a + n[1] * b)
        if kind == 2:                                             # talk to the hand
            for a, b in ((-.75, 9), (-.2, 11.5), (.3, 11), (.95, 8.6)): e = (c[0] + math.cos(d + a) * b, c[1] + math.sin(d + a) * b); f.limb([Q(2, 0), e], (3.6, 2.4), SCUTE, lo + .06, n=12); f.slab([(e[0] - n[0] * 1.5, e[1] - n[1] * 1.5), (e[0] + n[0] * 1.5, e[1] + n[1] * 1.5), (e[0] + math.cos(d + a) * 4.6, e[1] + math.sin(d + a) * 4.6)], FANG, .9)
            f.form([Q(-1, -5), Q(5, -6), Q(7, 0), Q(5, 6), Q(-1, 5)], SCUTE, 4, lo + .08); return
        g = f.form([Q(-1, -5.4), Q(5, -6.4), Q(9.4, -4), Q(9.8, 2.6), Q(6, 6), Q(-1, 5.2)], SCUTE, 5, lo + .08, .1)
        for k in (-3, 0, 3): f.stroke([Q(4.6, k - .4), Q(9.6, k)], SCUTE[1], .6, g)
        for k in (-4.4, -1.4, 1.6): f.slab([Q(9, k - 1), Q(9, k + 1.4), Q(12, k + .4)], FANG, .85)
    def arm(s, A, lo, kind, hd=True):
        a, e, w = P(s, *A); d = math.atan2(w[1] - e[1], w[0] - e[0]); m, q, r = f.limb([a, ((a[0] + e[0]) / 2, (a[1] + e[1]) / 2), e, ((w[0] + e[0]) / 2, (w[1] + e[1]) / 2), w], (11.6, 11., 8.6, 7.6, 5.8), SUIT, lo + .05, n=50)
        for t in (.42, .5, .6): c, c2 = curve([a, e, w], t), curve([a, e, w], t + .04); f.stroke([(c[0] - 5 * math.sin(d), c[1] + 5 * math.cos(d)), (c2[0], c2[1]), (c[0] + 4 * math.sin(d), c[1] - 4 * math.cos(d))], SUIT[0], .6, m)
        c = (w[0] + math.cos(d) * 3, w[1] + math.sin(d) * 3); f.limb([w, c], (6., 5.6), SHIRT, .05 + lo, n=8); c = (c[0] + math.cos(d) * 3, c[1] + math.sin(d) * 3)
        if hd: hand(c, d, lo, kind)
        return c, d
    def board(o, r):
        B = about(o, r); Q = lambda *L: [B((o[0] + a, o[1] + b)) for a, b in L]; f.slab(Q((-10, -14), (-10, 13), (10, 13), (10, -14)), WOOD, .6, .3); f.slab(Q((-8.4, -11), (-8.4, 11.4), (8.4, 11.4), (8.4, -11)), PAPER, .85, .2); f.slab(Q((-4, -15.6), (-4, -11.6), (4, -11.6), (4, -15.6)), BRASS, .7)
        for k in range(6): y = -8 + k * 3.4; f.stroke(Q((-6.4, y), (3.6 - (k * 5) % 4, y)), SUIT[2], .5); f.stroke(Q((4.8, y - 1.2), (7, y + 1.2)), BOW[2], .55); f.stroke(Q((7, y - 1.2), (4.8, y + 1.2)), BOW[2], .55)
    # far side
    leg(p['f2'], -9, -.10)
    if not p['cross']:
        c2, d2 = arm(p['s2'], p['a2'], -.10, 1, False)
    leg(p['f1'], 11, .04)
    # the jacket, one size under
    J_ = f.form(P((-12, -77), (-27, -73), (-35, -62), (-31, -47), (-22, -34), (-23, -20), (-10, -17.6), (4, -20), (20, -18), (25, -22), (22, -36), (30, -48), (34, -62), (27, -74), (12, -79)), SUIT, 12, .03)
    f.form(P((-19, -76), (-19, -62), (-12, -45), (-5, -58), (4, -77)), SHIRT, 5, .10); f.stroke(P((-12.6, -68), (-12, -47)), SHIRT[1], .6); [f.flat(np.hypot(X - q[0], Y - q[1]) < .9, SUIT[1]) for q in P((-11.6, -60), (-11.4, -53))]
    f.form(P((-19, -78), (-26, -70), (-23, -66), (-25, -62), (-12, -43), (-14, -56), (-17, -66)), SUIT, 3, .22); f.form(P((3, -79), (12, -72), (7, -66), (9, -61), (-11, -42), (-5, -56), (0, -66)), SUIT, 3, .20)
    if not p['cross']:
        if not p['lboard']: board((c2[0] + p['board'][0], c2[1] + p['board'][1]), p['board'][2])
        hand(c2, d2, .0, 1)
    f.stroke(P((-11.6, -43), (-12, -30), (-10, -18)), SUIT[0], .9); f.stroke(P((-10.2, -43), (-10.6, -30), (-8.6, -18)), SUIT[3], .5); q = P((-8, -38))[0]; f.orb(q[0], q[1], 1.5, 1.5, BRASS, .1); q = P((-8, -30))[0]; f.orb(q[0], q[1], 1.5, 1.5, BRASS, .1)
    f.stroke(P((8, -32), (18, -34)), SUIT[4], .7); f.stroke(P((9, -60), (17, -62)), SUIT[4], .6); f.form(P((10, -61), (12, -66), (14, -62.4), (17, -66), (17, -62)), BOW, 2, .1)
    for a, b in (((-5, -38), (4, -40)), ((-14, -37), (-20, -39)), ((-6, -34), (2, -34))): f.stroke(P(a, b), SUIT[0], .7)       # the button is suffering
    q = P((-12, -69.6))[0]; r = p['lean'] * .01 + ro; B = about(q, r); Q = lambda *L: [B((q[0] + a, q[1] + b)) + tuple(z) for a, b, *z in L]
    # head: neck and head are the same thing
    hx_, hy_, hr = p['head']; o = at((-1, -84.6)); o = (o[0] + hx_, o[1] + hy_); hr += r; j = p['jaw']; T_ = about(o, hr); K = lambda *L: [T_((o[0] + a, o[1] + b)) + tuple(z) for a, b, *z in L]; jj = about((8, 4), -.62 * j); D = lambda *L: K(*[jj(z) + tuple(z[2:]) for z in L])
    f.form(P((-15, -75), (18, -76)) + K((15, -4), (10, -12), (-4, -6), (-10, 6)), SCUTE, 9, -.05, .12)
    for a, b in ((14, -11), (16.6, -4), (18, 3)): z = K((a, b))[0]; f.form(K((a - 2.6, b - 2.6), (a + 4.4, b - 3.4, 1), (a + 1, b + 3)), SCUTE, 2, .04)
    f.form(Q((0, -1), (-8, -6, 1), (-9, 0), (-8, 6, 1), (0, 2), (8, 6, 1), (9, 0), (8, -6, 1)), BOW, 3, .08); f.orb(q[0], q[1] + .4, 2.4, 2.8, BOW, .2)
    if j > .05: f.flat(ring([*K((8, 4), (-12, 3), (-34, 2)), *D((-33, 4), (-14, 6), (6, 8))]), BOW[0]); f.form(D((4, 6), (-10, 3), (-24, 4.6), (-24, 7), (-6, 9)), BOW, 3, .16)
    f.form(D((13, 3), (4, 5), (-12, 5), (-28, 3.4), (-35, 4), (-36, 7), (-30, 11), (-16, 13), (0, 14), (12, 10)), JAW, 5, .02, .08); f.stroke(D((-30, 9), (-14, 10.6), (4, 10.6)), JAW[1], .6)
    if j > .05: f.teeth(D((-33, 4.4))[0], D((-6, 5.4))[0], 6, 4., FANG, .95, .8)
    f.orb(*K((-9, -12))[0], 4.8, 4.4, SCUTE, -.08)
    h = f.form(K((14, -2), (13, -10), (7, -15), (-1, -14.6), (-8, -11), (-17, -8.6), (-28, -9), (-37, -6), (-40, 0), (-36, 4.6), (-26, 5), (-14, 3.6), (-4, 5.6), (8, 7)), SCUTE, 9, .08, .14)
    f.stroke(K((-38, 3.6), (-26, 4.4), (-14, 3), (-4, 5), (7, 6.4), (11, 3)), SCUTE[0], 1., h)
    for a, b in ((-35, 4), (-29, 4.8), (-21, 4), (-10, 3.8)): z = K((a, b))[0]; f.slab(K((a - 1.7, b - .6), (a + 1.7, b - .6), (a - .3, b + 5)), FANG, .95)
    for a, b, w in ((-20, -4.6, 1.7), (-26, -5.4, 1.6), (-31, -5.6, 1.4), (-15, -3.8, 1.6), (-24, -.8, 1.4), (-17, .2, 1.3), (6, -4, 1.8), (9, 1, 1.6), (2, .4, 1.4), (-31, -.6, 1.4)): z = K((a, b))[0]; f.orb(z[0], z[1], w, w * .85, SCUTE, .12, line=SCUTE[1])
    z = K((-37, -5.6))[0]; f.orb(z[0], z[1], 3., 2.4, SCUTE, .16); f.flat(np.hypot(X - z[0] + .6, (Y - z[1]) * 1.3) < 1.1, SCUTE[0])
    # eyes, that look at you over the glasses
    for ex, ey, w, sl in ((-11., -12.6, 3., .5), (-1.4, -13.8, 4., -.55)):
        z = K((ex, ey))[0]; f.orb(z[0] + .6, z[1], w + 2.4, w + 1.7, SCUTE, .08); f.flat(np.hypot((X - z[0]) / (w + .5), (Y - z[1]) / (w + .1)) < 1, SCUTE[0]); f.eye(z[0], z[1] + .3, w, w * .9, EYE, p['eyes'], sl * (1 + .5 * p['brow']) + hr * .6, SCUTE[0], look=(-.8, .3), k=.75)
        if p['eyes'] > .25: f.flat((np.abs(X - z[0] + .9) < .7) & (np.abs(Y - z[1] - .5) < w * .5), SCUTE[0])
        b = p['brow']; s = 1 if ex < -5 else -1; f.form(K((ex - w - 2, ey - 3.6 + (b if s < 0 else -b * .2)), (ex, ey - w - 2.4), (ex + w + 2, ey - 3.4 + (b if s > 0 else -b * .2)), (ex + w + .6, ey - 1.4 + (b * 1.2 if s > 0 else 0)), (ex, ey - w + .6), (ex - w - 1, ey - 1.4 + (b * 1.2 if s < 0 else 0))), SCUTE, 2, .18)
    z = K((9, -5)); w = [z[0], (z[0][0] + 2.6, z[0][1] + 5), (z[0][0] + .4, z[0][1] + 9), (z[0][0] + 3.6, z[0][1] + 13), P((14, -68))[0]]; f.stroke(w, SHIRT[2], .6); f.orb(z[0][0], z[0][1], 1.8, 1.8, SHIRT, .1)          # the earpiece
    gx, gy, gr = p['shades']; go = (CX + gx, min(GROUND - 2, GROUND + gy)) if p['lshades'] else (lambda q: (q[0] + gx, q[1] + gy))(K((-13, -7.4))[0]); gr = gr + (0 if p['lshades'] else hr); G_ = about(go, gr); g = lambda *L: [G_((go[0] + a, go[1] + b)) for a, b in L]
    f.stroke(g((-6, -.6), (3, -.8), (14, -3.4) if not p['lshades'] else (12, .6)), GLASS[0], .8, free)
    for a, w in ((-7.6, 3.8), (2.4, 4.8)): z = g((a, .8))[0]; m = np.hypot((X - z[0]) / w, (Y - z[1]) / 3.7) < 1; f.part(m, GLASS, np.full((H, W), .2)); c = (X - z[0]) + (Y - z[1]); f.flat(m & (c < -1.2) & (c > -3.4), GLASS[2]); f.flat(m & (c > 2) & (c < 3.2), GLASS[1])
    # near arm, and the pencil
    if p['wrap']: tail()
    if p['cross']:                                                # the wall
        board(at((-13, -62)), -.5)
        arm((-25, -65), ((-33, -50), (6, -46)), -.03, 1); c, d = arm((21, -67), ((31, -49), (-16, -53)), .06, 1)
    else:
        c, d = arm(p['s1'], p['a1'], .06, p['fist'])
        if not p['fist']: e = d + .5 + .5 * p['tick']; f.limb([(c[0] + math.cos(d) * 6 - math.cos(e) * 7, c[1] + math.sin(d) * 6 - math.sin(e) * 7), (c[0] + math.cos(d) * 6 + math.cos(e) * 8, c[1] + math.sin(d) * 6 + math.sin(e) * 8)], (1.1, .9), BRASS, .1, n=16)
    if p['lboard']: board((CX + p['board'][0], min(GROUND - 3, GROUND + p['board'][1])), p['board'][2])
    for x, y, r in p['pages']: x, y = CX + x, min(GROUND - 2, GROUND + y); c, s = math.cos(r), math.sin(r); k = .35 + .65 * abs(math.cos(r * 1.7)); f.slab([(x + (a * c - b * s), y + (a * s + b * c) * k) for a, b in ((-6, -8), (6, -8), (6, 8), (-6, 8))], PAPER, .85, .3); f.stroke([(x + (a * c - b * s), y + (a * s + b * c) * k) for a, b in ((-3, -3), (3, -3))], SUIT[2], .5); f.stroke([(x + (a * c - b * s), y + (a * s + b * c) * k) for a, b in ((-3, 2), (3, 2))], SUIT[2], .5)
    if hot > 0: f.glow(np.where(tube(R_, (2.6, 2.9, 2.6), 90)[0] & ~J_, hot * (.62 + .3 * np.sin(X * .5 + hot * 9)), 0), NEON)
    f.p = p; return f
def idle(i):                                                      # down the list with the pencil, to the end; he looks up; no
    t, b, l, l2, l3 = sway(i); rd = max(0., math.sin(math.pi * i / 11.)) if i < 11 else 0.; no = {14: -1.6, 15: -2.4, 16: 0., 17: 2., 18: 2.2, 19: 0., 20: -1.2, 21: -.6}.get(i, 0.)
    return figure(sq=1 + .010 * b, lean=-.8 * l, head=(no - .8 * rd, 1.4 * rd - .8 * b, -.10 * rd + .02 * l2 + .012 * no), eyes={11: .3, 12: .06, 13: .4}.get(i, .6 - .18 * rd + (.12 if 14 <= i <= 21 else 0)), brow=.3 + (.7 if 14 <= i <= 21 else 0), a1=((31 + .4 * l, -47 - .7 * b), (3 - 1.6 * rd * math.sin(tau * 3 * t), -43 - .8 * b - 1.2 * rd)), a2=((-39, -50 - .6 * b), (-32, -41 - .8 * l2)), board=(-6, -10, -.22 + .03 * l2), tick=.7 * rd * math.sin(tau * 5 * t), tail=((16, -24), (34, -16), (45, -5 - .3 * b), (55 + .6 * l2, -4 - .8 * max(0, l2)), (61 + l3, -12 - 3 * l3)), rope=(-19 + .8 * l3, 0.))
AT = steps(BASE, None, dict(lean=4, sq=.98, head=(2, 1, .04), brow=.9, a1=((36, -50), (16, -45)), fist=1, a2=((-40, -53), (-37, -49)), board=(-6, -9, -.1), tail=((16, -24), (32, -14), (43, -4), (52, -8), (54, -18))), dict(x=3, lean=9, sq=.95, head=(4, 1, .08), brow=1.2, eyes=.8, s1=(23, -66), a1=((43, -56), (31, -68)), a2=((-41, -56), (-46, -58)), board=(-7, -9, 0.), tail=((16, -24), (30, -12), (38, -4), (42, -14), (36, -24))),
    dict(x=5, lean=13, sq=.93, head=(5, 1, .10), jaw=.25, s1=(25, -66), a1=((46, -62), (38, -78)), a2=((-41, -58), (-49, -62)), tail=((16, -24), (29, -11), (34, -4), (33, -16), (24, -25))), dict(x=-13, lean=-6, sq=1.05, head=(-4, -1, -.02), jaw=.5, eyes=1., s1=(12, -68), a1=((24, -58), (-6, -66)), a2=((-38, -48), (-24, -36)), board=(-3, -6, -.8), f2=(-27, -6), f1=(19, 0), tail=((16, -24), (33, -20), (48, -16), (60, -20), (70, -16)), post=(-.15, 0)),
    dict(x=-29, lean=-19, sq=.97, head=(-5, 3, .02), jaw=.7, brow=1.5, eyes=.9, s1=(-3, -62), a1=((-30, -59), (-60, -55)), a2=((-36, -46), (-22, -30)), board=(0, -5, -1.2), f2=(-28, 0), f1=(36, 0), tail=((17, -25), (35, -30), (50, -38), (62, -46), (74, -44)), post=(-.75, 0), rope=(-9, 0.)), dict(x=-30, lean=-20, sq=.95, a1=((-30, -57), (-60, -51)), jaw=.4, post=(-1.15, .04), rope=(-6, 0.), tail=((17, -25), (36, -28), (52, -32), (65, -32), (76, -24))),
    dict(x=-18, lean=-7, sq=.98, head=(-2, 1, .02), jaw=.0, brow=.6, eyes=.6, s1=(10, -68), a1=((20, -50), (-8, -62)), a2=((-39, -50), (-32, -39)), board=(-6, -9, -.4), f2=(-22, 0), f1=(25, 0), tail=((16, -24), (34, -18), (46, -10), (58, -10), (67, -18)), post=(-.55, 0), rope=(-14, 0.)), dict(x=-7, lean=-1, sq=1., head=(0, 0, 0.), s1=(18, -67), a1=((29, -47), (-4, -52)), f2=(-16, -3), f1=(17, 0), board=(-6, -10, -.2), post=(.22, 0), rope=(-20, 0.), tail=((16, -24), (34, -16), (45, -5), (57, -4), (65, -9))), dict(x=-1, head=(0, 0, 0.), s1=(20, -67), a1=((31, -47), (2, -44)), a2=BASE['a2'], fist=0, f2=(-13, 0), f1=(13, 0), post=(-.08, 0), brow=.4, rope=(-19, 0.)))
def attack(i):
    f = idle(0) if i == 0 else figure(**AT[i])
    if i == 4: dust(f, CX + 14, GROUND - 1, 5, 12, .8, 3)
    if i == 5: f.glow(blast(CX - 116, GROUND - 53, 19, 1., 4, 1.1) * (~f.solid), NEON); sparks(f, [(CX - 116 + 27 * math.cos(q * .8), GROUND - 53 + 25 * math.sin(q * .8), 1.2) for q in range(8)], NEON); dust(f, CX - 60, GROUND - 1, 7, 16, 1., 2)
    if i == 6: dust(f, CX - 60, GROUND - 2, 7, 20, .7, 2); f.glow(blast(CX - 120, GROUND - 53, 17, .36, 5) * (~f.solid), NEON)
    return f
WALL = dict(cross=1, wrap=1, tail=((17., -22.), (35., -12.), (33., -2.), (6., -3.), (-28., -7.)))
CT = steps(BASE, None, dict(lean=2, sq=.98, head=(1, 0, .02), a1=((33, -46), (12, -40)), fist=1, a2=((-38, -48), (-24, -44)), board=(-4, -9, -.3), brow=.6, tail=((16, -24), (33, -13), (42, -3), (50, -3), (54, -8))), dict(lean=3, sq=.96, head=(2, 1, .04), a1=((34, -48), (8, -52)), a2=((-36, -46), (-16, -46)), board=(-2, -10, -.4), tail=((16, -24), (33, -11), (36, -2), (30, -2), (24, -5)), rope=(-23, .25)), dict(WALL, lean=4, sq=1., tail=((17, -22), (34, -11), (30, -2), (12, -2), (-6, -5)), head=(3, -1, .06), eyes=.4, rope=(-27, .55)),
    dict(lean=4, sq=1.03, head=(4, -3, .09), eyes=.75, brow=1.2, rope=(-30, 1.), tail=WALL['tail']), dict(sq=1.035, rope=(-31, .9), tail=((17, -22), (35, -12), (33, -2), (6, -3), (-30, -10))), dict(rope=(-30, 1.), tail=((17, -22), (35, -12), (33, -2), (6, -3), (-30, -6))), dict(rope=(-31, .85), tail=((17, -22), (35, -12), (33, -2), (6, -3), (-31, -11))), dict(rope=(-29, .6), sq=1.02), dict(lean=2, sq=1., rope=(-24, .2), tail=((17, -22), (34, -11), (30, -2), (12, -2), (-6, -5)), head=(2, 0, .04), eyes=.6, brow=.5),
    dict(cross=0, wrap=0, lean=0, a1=((32, -47), (8, -46)), a2=((-38, -49), (-28, -42)), board=(-5, -10, -.26), tail=((16, -24), (34, -14), (43, -4), (52, -3), (58, -8)), rope=(-18, 0.), head=(0, 0, 0.), fist=0), None)
def cast(i):
    if i in (0, 11): return idle(0)
    f = figure(**CT[i])
    if 4 <= i <= 8:                                                # nobody goes through
        k = (.7, 1., .8, .95, .5)[i - 4]; hot = np.zeros((H, W)); x0, x1 = CX - 41, CX + 45
        for q in range(3): y = GROUND - 45 - 15 * q; hot = np.maximum(hot, np.where((X > x0) & (X < x1) & (np.abs(Y - y - .9 * np.sin(X * .33 + i * 2 + q)) < 1.1), k * (1. - .16 * q), 0))
        for x in (x0, x1): hot = np.maximum(hot, np.where((np.abs(X - x) < 1.6) & (Y < GROUND - 40) & (Y > GROUND - 80), k * np.clip((Y - GROUND + 86) / 40, 0, 1), 0))
        f.glow(hot * (~f.solid), NEON)
    return f
HT = steps(BASE, dict(x=5, lean=11, sq=.98, head=(6, -1, .30), jaw=.7, eyes=.1, brow=-.6, a1=((38, -58), (28, -72)), fist=1, a2=((-40, -58), (-48, -66)), board=(-6, -9, .5), f2=(-9, -7), shades=(-13, -10, -.7), pages=((-54, -84, .4),), post=(-.1, 0), tail=((16, -24), (34, -20), (47, -16), (56, -24), (58, -35)), rope=(-15, 0.)), dict(x=10, lean=16, head=(9, 0, .42), jaw=.9, a1=((40, -62), (32, -78)), a2=((-39, -61), (-46, -73)), board=(-6, -9, .8), f2=(-5, -11), shades=(-24, -17, -1.6), pages=((-66, -90, 1.4), (-52, -70, 2.4)), tail=((16, -24), (35, -22), (48, -22), (55, -34), (50, -44))), dict(x=8, lean=8, sq=.97, head=(4, 1, .16), jaw=.3, eyes=.5, brow=.6, a1=((34, -52), (18, -58)), a2=((-39, -54), (-40, -52)), board=(-6, -9, .1), f2=(-9, 0), shades=(-16, -16, -.9), pages=((-76, -62, 2.6), (-60, -48, 3.6))),
    dict(x=5, lean=2, sq=.96, head=(1, 2, -.04), jaw=0., eyes=.8, brow=1.4, a1=((32, -47), (6, -50)), a2=((-39, -50), (-33, -42)), board=(-6, -10, -.2), shades=(-4, -6, -.2), pages=((-80, -22, 4.), (-66, -14, 4.8)), f2=(-12, 0), tail=BASE['tail'], post=(.04, 0), rope=(-20, 0.)), dict(x=2, lean=0, sq=.99, head=(0, 1, -.02), brow=1.2, a1=((31, -47), (3, -45)), shades=(0, 0, 0.), pages=((-80, -2, 4.7), (-68, -2, 6.2)), fist=0, post=(0, 0), rope=(-19, 0.)), dict(x=1, sq=1., brow=.6, eyes=.65, head=(0, 0, 0.), pages=()), None)
def hurt(i): return idle(0) if i == 6 else figure(**HT[i])
LIE = dict(a1=((14., -48.), (10., -26.)), s1=(16., -66.), a2=((-16., -48.), (-12., -28.)), fist=1, lboard=1, lshades=1)
DT = steps(BASE, dict(HT[0]), dict(HT[1]), dict(x=9, lean=5, sq=1.02, head=(4, -2, .2), jaw=.5, eyes=1.1, brow=-1., a1=((36, -54), (26, -40)), fist=2, a2=((-40, -54), (-46, -44)), lboard=1, board=(-52, -84, 1.2), lshades=1, shades=(-44, -110, -1.4), pages=((-64, -96, 1.4), (-40, -104, 2.4)), f2=(-10, 0)), dict(LIE, x=6, lean=0, sq=1.03, head=(0, -2, .06), jaw=.2, eyes=.6, board=(-60, -66, 2.), shades=(-52, -118, -2.4), pages=((-76, -92, 2.), (-36, -112, 3.), (-56, -108, .5)), f1=(8, 0), f2=(-10, 0), tail=((16, -24), (32, -16), (44, -14), (54, -20), (60, -30))),     # like a wardrobe: all at once
    dict(x=4, rot=-.30, wide=.92, drop=(2, -4), head=(-1, 0, .22), eyes=.3, brow=0., board=(-66, -36, 2.8), shades=(-60, -114, -3.4), pages=((-88, -80, 2.6), (-34, -112, 3.6), (-62, -104, 1.2)), tail=((16, -24), (33, -24), (46, -26), (56, -32), (64, -40)), post=(-.1, 0), f1=(8, 0), f2=(-12, 0)), dict(x=2, rot=-.95, wide=.76, drop=(10, -12), head=(-4, 2, .8), eyes=.1, board=(-70, -10, 3.1), shades=(-72, -98, -4.4), pages=((-98, -62, 3.2), (-30, -106, 4.2), (-66, -96, 2.)), post=(-1.0, 0), rope=(-8, 0.), tail=((14, -24), (26, -18), (36, -12), (44, -2), (54, 2)), f1=(4, 0), f2=(-14, 0)),
    dict(x=0, sq=.94, rot=-1.52, wide=.66, drop=(22, -13), head=(4, -7, 1.42), jaw=.3, eyes=.0, board=(-74, -2, 3.14), shades=(-86, -70, -5.4), pages=((-108, -40, 3.8), (-24, -92, 4.8), (-60, -84, 2.8)), post=(-1.45, .1), rope=(-4, 0.), f1=(-10, 6), f2=(-24, 4), tail=((8, -22), (6, -6), (8, 10), (16, 22), (28, 30))), dict(rot=-1.46, drop=(22, -16), jaw=.12, shades=(-96, -36, -6.), pages=((-114, -20, 4.4), (-18, -74, 5.4), (-54, -70, 3.6)), tail=((8, -22), (2, -6), (-6, 10), (-14, 22), (-14, 34)), post=(-1.38, 0)), dict(sq=.92, rot=-1.52, drop=(22, -13), jaw=.06, shades=(-104, -4, -6.3), pages=((-116, -2, 4.7), (-12, -58, 6.), (-50, -58, 4.4)), tail=((8, -22), (0, -6), (-14, 10), (-28, 22), (-32, 36)), post=(-1.45, 0)), dict(shades=(-106, -1, -6.28), pages=((-116, -2, 4.7), (-10, -42, 6.28), (-48, -45, 4.8))), dict(pages=((-116, -2, 4.7), (-10, -39, 6.28), (-48, -43, 4.7))))
def death(i):
    f = figure(**DT[min(i, len(DT) - 1)])
    if i in (7, 8): dust(f, CX - 44, GROUND - 1, 13, 74, 1.4 if i == 7 else .8, 4)
    f.gone = {11: .10, 12: .27, 13: .47, 14: .68, 15: .90, 16: 9}.get(i, 0); return f
CLIPS = dict(idle=(idle, 24), attack=(attack, 10), cast=(cast, 12), hurt=(hurt, 7), death=(death, 17)); STRIKES = dict(attack=[5]); VOICE, LIGHT, BITS = 'troll', NEON, SCUTE
