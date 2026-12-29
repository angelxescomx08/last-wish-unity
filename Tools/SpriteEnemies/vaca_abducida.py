"""Vaca Devuelta: they put her back together from memory, and at night. She says she is fine. She has not said anything."""
import kit; CANVAS = (292, 190, 172, 160); kit.canvas(*CANVAS)
from kit import *
HIDE = ramp('3e2c50', '8c7490', 'cfbcc0', 'f4e8dc', 'fffaf0'); RUST = ramp('2a1020', '5c2428', '94402c', 'c8683c', 'ec9c5c'); PINK = ramp('5a1c3c', 'b84c68', 'f08c94', 'ffc4bc', 'ffe8e0'); HOOF = ramp('140e1e', '322a40', '5e5468', '948a94'); TIN = ramp('20283a', '586880', 'a0b4c0', 'eaf6f4'); TAG = ramp('7c4a08', 'f0b41c', 'ffee78'); ACID = ramp('0c4a30', '1c9a40', '66e03c', 'd0ff70', 'ffffff')
PALETTE = HIDE + RUST + PINK + HOOF + TIN + TAG
#  x, y: where she floats; tilt: she turns all in one piece, like a toy; k: her size. legs: the four hoofs (near front, near back, far front, far back). hd: head, from where it should be, and its turn; chew: the jaw, to one side; p1, p2: what each eye looks at; ring: how much they shine; milk: what comes out of what she has on her back; tail; led
BASE = dict(x=0., y=7., tilt=0., k=1., legs=((-21., -1.), (32., -1.), (-10., -4.), (22., -4.)), hd=(0., 0., 0.), chew=0., p1=(-1., .3), p2=(1., -.2), ring=0., milk=0., tail=((42., -60.), (49., -55.), (50., -46.)), led=1., tongue_=.4, sq=1., bell=None, mooo=0., veil=1., t=0.)
def figure(**kw):
    p = dict(BASE); p.update(kw); f = Fig(); z = p['k']; c, s = math.cos(p['tilt']), math.sin(p['tilt']); ox, oy = CX + 4 + p['x'], GROUND - 40 - p['y']; sq = p['sq']; t = p['t']
    A = lambda q: (ox + ((q[0] - 4) * c - (q[1] + 40) * s) * z / math.sqrt(sq), min(GROUND + .5, oy + ((q[0] - 4) * s + (q[1] + 40) * c) * z * sq)) + tuple(q[2:]); P = lambda *L: [A(q) for q in L]; W = lambda *w: tuple(v * z for v in w); alive = z > .12
    if p['bell']: x, y, r = p['bell']; B = lambda *L: [(CX + x + (u * math.cos(r) - v * math.sin(r)), min(GROUND, GROUND + y + u * math.sin(r) + v * math.cos(r))) for u, v in L]
    def gadget(B, k=1.):                                           # it was a bell. Now it counts
        f.form(B((-5, -1), (-4, -7), (0, -9), (4, -7), (5, -1), (4, 2), (-4, 2)), TIN, 3, .08); q = B((0, -3))[0]; f.flat(np.hypot(X - q[0], Y - q[1]) < 2.6 * k, HOOF[0]); f.glow(np.where(np.hypot(X - q[0], Y - q[1]) < 1.9 * k, .5 + .45 * p['led'], 0), ACID); f.stroke(B((-4.4, .4), (4.4, .4)), TIN[0], .6)
    if alive:
        tl = p['tail']; T = P((34, -56), *tl); f.limb(T, W(2.8, 2., 1.6, 1.6), HIDE, -.04, n=50); e, e0 = T[-1], curve(T, .9); a = math.atan2(e[1] - e0[1], e[0] - e0[0]); f.form([(e[0] + math.cos(a + u) * v * z, e[1] + math.sin(a + u) * v * z) + w for u, v, w in ((3.14, 2, ()), (1.2, 4.6, ()), (.3, 10, (1,)), (0, 7, ()), (-.3, 11, (1,)), (-1.2, 4.6, ()))], RUST, 3, .06)
        def leg(hip, ft, lo, back):                                # it does not bend: they did not know that it should
            h, g = A(hip), A(ft); L = math.hypot(g[0] - h[0], g[1] - h[1]) or 1; u = ((g[0] - h[0]) / L, (g[1] - h[1]) / L); n = (-u[1], u[0]); V = lambda a, b: (h[0] + u[0] * L * a + n[0] * b * z, h[1] + u[1] * L * a + n[1] * b * z)
            f.form([V(-.12, 8), V(.24, 6.4), V(.50, 5.), V(.62, 5.4), V(.84, 4.2), V(.84, -4.2), V(.62, -4.8), V(.46, -4), V(.2, -6.6), V(-.12, -8)], HIDE, 5, lo, .1); f.stroke([V(.52, -3), V(.56, 0), V(.52, 3)], HIDE[1], .6)
            f.form([V(.80, 4.6), V(.92, 5.4), V(1.02, 5.8, ), V(1.02, -5.8), V(.92, -5.4), V(.80, -4.6)], HOOF, 3, lo + .1); f.stroke([V(.9, 0), V(1.03, 0)], HOOF[0], .8)
        l1, l2, l3, l4 = p['legs']; leg((-8, -34), l3, -.20, 0); leg((23, -34), l4, -.20, 1)
        # body: a good cow, more or less
        m = f.form(P((-27, -50), (-23, -60), (-8, -64), (12, -62), (29, -63), (37, -55), (37, -40), (29, -30), (10, -26), (-10, -27), (-24, -35)), HIDE, 13, .04, .08); u, v = ((X - ox) * c + (Y - oy) * s) / z + 4, (-(X - ox) * s + (Y - oy) * c) / z - 40; lum = relief(m, 13 * z)
        def patch(x, y, rx, ry, seed, w=.34): g = m & (np.hypot((u - x) / rx, (v - y) / ry) < 1 + w * (noise(u * .16 + seed, v * .16, 5) - .5) * 2); f.ink(g, RUST, lum + .02 + .10 * (noise(u * .4, v * .4, 6) - .5)); return g
        patch(28, -58, 13, 10, 3); patch(-19, -36, 9, 8, 9); patch(34, -34, 8, 8, 15)
        g = patch(7, -45, 13.5, 12.5, 21, .10); d = np.hypot(u - 7, v + 45)          # this one was not there when she left
        f.flat(g & (np.abs(d - 9.4) < .8), HIDE[3]); f.flat(g & (np.abs(d - 5) < .7), HIDE[3]); [f.flat(g & (np.hypot(u - 7 - 9.4 * math.cos(a), v + 45 - 9.4 * math.sin(a)) < 2.1), HIDE[4]) for a in (.5, 2.6, 4.7)]; f.flat(g & (d < 1.6), HIDE[4])
        for L in (((-22, -56), (-17, -50), (-18, -44)), ((26, -36), (30, -42), (31, -48))): f.stroke(P(*L), HIDE[1], .8, m)
        # the udder, on her back. They were so close
        U = f.form(P((-6, -60), (-7, -67), (0, -73), (9, -74.4), (18, -72.4), (24, -66), (22, -60), (8, -58)), PINK, 7, .06, .08)
        for x, dy, lo in ((-3, -.5, -.05), (15.4, -.6, -.05), (3.6, -2.4, .08), (10.4, -2.4, .04)): f.limb(P((x + .6, -70 + dy), (x, -76 + dy), (x - .4, -80 + dy)), W(3.2, 2.6, 2.), PINK, lo + .06, n=16); q = A((x - .4, -80.6 + dy)); f.flat(np.hypot(X - q[0], Y - q[1]) < 1.1 * z, PINK[1])
        A_ = P((-8, -59), (0, -57.4), (9, -57), (17, -57.6), (25, -60)); f.stroke(A_, RUST[0], .8)
        for w in np.linspace(.04, .96, 9): q = curve(A_, w); f.stroke([(q[0] - s * -2.6 * z, q[1] - 2.8 * c * z), (q[0] + s * -2.6 * z, q[1] + 2.6 * c * z)], RUST[0], .6)
        ml = p['milk']
        if ml > .05:                                               # it is green. It is better not to ask
            for x, w in ((-3.4, -1.), (3.2, -.35), (10, .35), (15, 1.)):
                q0 = A((x, -82)); h = 25 * ml; L = [(q0[0] + w * 12 * ml * k - 9 * ml * k * k, q0[1] - h * (2.1 * k - 1.5 * k * k)) for k in (0, .35, .7, 1.05)]; mm, _, at, _ = tube(L, (1.5, 1.9, 1.5, .8), 30); f.glow(np.where(mm & ((at * 9 - t * 12) % 1 < .82), .95 - .35 * at, 0), ACID)
        elif p['led'] > .6: q = A((15, -80)); f.glow(np.where(np.hypot(X - q[0], (Y - q[1]) * .8) < 1.6 * z, .8, 0), ACID)
        leg((-17, -34), l1, .03, 0); leg((29, -34), l2, .03, 1)
        # neck, and the collar with what they left her
        dx, dy, dr = p['hd']; hx0, hy0 = -33 + dx, -66 + dy; hc, hs = math.cos(dr), math.sin(dr); K = lambda *L: P(*[(hx0 + (q[0] * hc - q[1] * hs), hy0 + (q[0] * hs + q[1] * hc)) + tuple(q[2:]) for q in L])
        f.limb(P((-18, -49), (-24, -56), (hx0 + 3, hy0 + 5)), W(12.4, 10.4, 9.4), HIDE, -.10, n=30); f.limb(P((-33 + dx * .3, -49), (-26 + dx * .3, -45), (-17, -47), (-13, -55)), W(2., 2., 2., 2.), RUST, .12, n=30)
        if not p['bell']: gadget(lambda *L: P(*[(-27 + dx * .3 + u_ * .95, -39.6 + v_ * .95) for u_, v_ in L]), z)
        # head: straight at you
        for sd in (1, -1):
            f.form(K((sd * 10, -12), (sd * 18, -16), (sd * 26, -13, 1), (sd * 22, -7), (sd * 12, -6)), RUST if sd > 0 else HIDE, 3, .04 - .06 * (sd > 0)); f.form(K((sd * 13, -11), (sd * 19, -13), (sd * 23, -12), (sd * 19, -8.6), (sd * 13, -8)), PINK, 2, -.05)
        f.slab(K((-24, -10), (-18, -9), (-19, -1), (-25, -2)), TAG, .7, .2); [f.stroke(K((-23.4 + k * 1.5, -7.6), (-23.8 + k * 1.5, -3.6)), HOOF[0], .4) for k in range(4)]
        f.limb(K((-8, -14), (-13, -19), (-13, -26)), W(3.4, 2.7, .8), HIDE, .08, n=24); f.stroke(K((-13.4, -18.4), (-10, -19.6)), HIDE[1], .6)
        f.limb(K((7, -14), (9, -21), (8, -29)), W(1.5, 1.1, 1.1), TIN, .1, n=20); [f.limb(K((8.6 - w_, -20 - 2.6 * k), (8.6 + w_, -20.4 - 2.6 * k)), W(1., 1.), TIN, .2, n=8) for k, w_ in ((0, 3.4), (1, 2.4))]; q = K((8, -30.6))[0]; f.orb(q[0], q[1], 2.9 * z, 2.9 * z, HOOF, .1); f.glow(np.where(np.hypot(X - q[0], Y - q[1]) < 2.3 * z, .35 + .6 * p['led'], 0), ACID)
        if p['led'] > .6: d = np.hypot(X - q[0], Y - q[1]); f.glow(np.where((d < 5 * z) & (d > 3 * z) & CHECK & ~f.solid, .34, 0), ACID)
        h = f.form(K((-11, -14), (-4, -17.4), (5, -17.4), (11, -14), (14, -5), (10, 6), (-10, 6), (-14, -5)), HIDE, 7, .06); hu, hv = ((X - A((hx0, hy0))[0]) / z, (Y - A((hx0, hy0))[1]) / z); g = h & (np.hypot((hu * math.cos(-dr - p['tilt']) - hv * math.sin(-dr - p['tilt']) - 9) / 8.4, (hu * math.sin(-dr - p['tilt']) + hv * math.cos(-dr - p['tilt']) + 8) / 12) < 1); f.ink(g, RUST, relief(h, 7 * z) + .04)
        f.form(K((-4, -15), (-2, -21), (0, -17), (3, -22), (4, -17), (7, -18), (5, -13), (0, -11.6), (-4, -12)), RUST, 2, .1)
        ch = p['chew']; mo = p['mooo']; f.form(K((-9 + ch, 13), (-8 + 1.6 * ch, 19 + 5 * mo), (ch * 1.7, 21 + 7 * mo), (8 + 1.6 * ch, 19 + 5 * mo), (9 + ch, 13)), PINK, 4, -.10)
        if mo > .2: f.flat(ring(K((-7 + ch, 14), (-6 + ch, 17.6 + 4 * mo), (ch, 19 + 5 * mo), (6 + ch, 17.6 + 4 * mo), (7 + ch, 14))), PINK[0])
        tg = p['tongue_']
        if tg > .05: f.form(K((2 + ch, 16), (8 + ch, 16), (10.4 + ch, 20 + 5 * tg), (8 + ch, 24 + 6 * tg), (3.4 + ch, 21 + 5 * tg)), PINK, 2, .20, line=PINK[0])
        f.form(K((-13, 9), (-10, 3), (0, 1.4), (10, 3), (13, 9), (11, 15.4), (0, 17.4), (-11, 15.4)), PINK, 6, .10, .06); f.stroke(K((-10, 14.6), (-4, 15.8), (4, 15.8), (10, 14.6)), PINK[1], .7)
        for x in (-5.6, 5.6): q = K((x, 8))[0]; f.flat(np.hypot((X - q[0]) / 1.4, Y - q[1]) < 2.2 * z, PINK[0])
        # two eyes that have seen the inside of a light
        for x, w, pp, r in ((-8.4, 7.4, p['p1'], 1.7), (7.8, 8.2, p['p2'], 1.1)):
            q = K((x, -5))[0]; d = np.hypot(X - q[0], Y - q[1]) / z; e = grow(d < w) & ~(d < w) & f.solid; f.flat(e, HOOF[0]); f.flat(d < w, HOOF[0]); f.glow(np.where(d < w - .7, np.clip(1.02 - .012 * d * d, .72, 1), 0), ACID); f.norim |= grow(d < w); c2 = np.hypot(X - q[0] - pp[0] * 2.6 * z, Y - q[1] - pp[1] * 2.6 * z) / z
            f.glow(np.where((c2 < 3.8 + .4 * p['ring']) & (d < w - .7), .42, 0), ACID); f.light[(c2 < r + .5) & (d < w - .7)] = HOOF[0]
            if p['ring'] > .1:
                for n in range(3): f.light[(np.abs(d - ((n * 2.7 + t * 24 * .9) % (w - .8))) < .5) & (d < w - .7) & (c2 > r + .5)] = ACID[1]
            f.stroke(K((x - w * .8, 1.6), (x, 3.4), (x + w * .8, 1.6)), HIDE[1], .6, h)
    if p['bell']: gadget(B)
    g = ((X - ox) / (34 + 4 * p['led'])) ** 2 + ((Y - GROUND + .5) / 2.6) ** 2; w = p['veil']; f.glow(np.where((g < 1) & (CHECK | (g < .25)) & (Y < GROUND + 2), (.18 + .24 * (1 - g) + .06 * p['led']) * w, 0) * (~f.solid), ACID)
    f.p = p; return f
def idle(i):
    t, b, l, l2, l3 = sway(i); at_you = 12 <= i <= 17; g = lambda k: math.sin(tau * (t + k))          # each eye goes about its own business; now and then the two agree
    return figure(t=t, y=7 + 2.4 * b, tilt=.045 * l, x=.8 * l2, chew=0 if at_you else 1.5 * math.sin(tau * 3 * t), p1=(-.5, .3) if at_you else (.9 * g(.3), .8 * g(.05)), p2=(-.5, .3) if at_you else (.9 * g(.75), .8 * g(.55)), ring=.8 if at_you else 0., hd=(0, .5 * b, .03 * l2 + (.07 if at_you else 0)), tail=((42, -60 + .5 * l2), (49 + l3, -55 + l3), (50 + 3 * l3, -46 + .8 * l2)), led=1. if i % 8 < 3 else .25, tongue_=.4 + .15 * l3)
FLY = ((-2., -9.), (54., -14.), (8., -12.), (46., -18.))
AT = steps(BASE, None, dict(t=.05, x=2, y=8, tilt=.06, p1=(-1, .2), p2=(-1, .2), led=1., tongue_=.2), dict(t=.1, x=9, y=11, tilt=.20, hd=(1, 0, .06), ring=.6, tail=((42, -58), (50, -56), (56, -52))), dict(t=.16, x=17, y=15, tilt=.40, hd=(2, 1, .10), ring=1., tongue_=0., milk=.35, tail=((42, -56), (49, -48), (50, -38))), dict(t=.24, x=-26, y=20, tilt=-.22, sq=.88, hd=(-5, 7, -.30), legs=FLY, milk=0., tongue_=1., tail=((44, -58), (56, -60), (68, -60))), dict(t=.3, x=-50, y=6, tilt=-.27, sq=1., hd=(-3, 9, -.42), tail=((43, -60), (54, -66), (62, -74)), tongue_=1.4), dict(t=.36, x=-46, y=8, tilt=-.19, hd=(-1, 7, -.28), legs=((-10, -5), (44, -8), (0, -8), (34, -10)), p1=(1, 0), p2=(-1, 0), ring=0., tail=((42, -58), (50, -50), (54, -40)), tongue_=1.),
    dict(t=.5, x=-32, y=13, tilt=.10, hd=(0, 1, .05), legs=BASE['legs'], p1=(.4, -.9), p2=(-.8, .6), tongue_=.5, tail=BASE['tail'], led=.3), dict(t=.66, x=-15, y=11, tilt=.05, hd=(0, 0, 0.), p1=(-.6, .8), p2=(.9, -.1), led=1.), dict(t=.84, x=-4, y=8, tilt=.0, led=.3, p1=(-.2, .6), p2=(.2, -.7), tongue_=.4))
def attack(i):
    f = idle(0) if i == 0 else figure(**AT[i]); fr = ~f.solid
    if i == 4:
        for x, y in ((58, -26), (66, -40), (40, -22), (70, -58)): q = (X - CX - x + 24) * .97 - (Y - GROUND - y) * .22; w = np.abs((X - CX - x + 24) * .22 + (Y - GROUND - y) * .97); f.glow(np.where((q > 0) & (q < 40) & (w < 3.4 * (1 - q / 40)), .95 - .8 * q / 40, 0) * fr, ACID)
    if i == 5:
        x, y = CX - 114, GROUND - 38; a = np.arctan2(Y - y, X - x); d = np.hypot(X - x, Y - y); R = 15 + 17 * np.abs(np.cos(a * 3.5)) ** 4; f.glow(np.where(d < R, 1.15 - d / R, 0) * fr, ACID); f.glow(np.where(np.abs(np.hypot((X - x) * 1.5, Y - y) - 36) < 1.3, .5, 0) * (fr & ~f.lit), ACID); sparks(f, [(x + 30 * math.cos(k * .9 + .5), y + 34 * math.sin(k * .9 + .5), 1.3) for k in range(7)], ACID); dust(f, CX - 100, GROUND - 1, 8, 30, .9, 3)
    if i == 6: f.glow(blast(CX - 112, GROUND - 38, 21, .42, 4) * fr, ACID); dust(f, CX - 100, GROUND - 2, 8, 34, .55, 3)
    return f
def beam(f, x, a, b, k, t, top=152):                               # the one they took her with
    q = np.clip((Y - GROUND + top) / top, 0, 1); w = a + (b - a) * q; d = np.abs(X - CX - x) / w; g = (d < 1) & (Y < GROUND + 1) & (Y > GROUND - top); st = noise(X * .16 + 3, Y * .05 + t * 9, 14); v = k * (.20 + .34 * (1 - d) + .16 * (st - .5) + .22 * (d > .90)); f.glow(np.where(g & (CHECK | (d > .90) | (st > .62)), v, 0) * (~f.solid & ~f.lit), ACID)
CT = steps(BASE, None, dict(t=.05, p1=(-.4, .3), p2=(-.4, .3), led=1., y=8, tongue_=.2, hd=(-1, 0, .04)), dict(t=.12, y=6, ring=.7, hd=(-2, 1, .08), tongue_=0., p1=(-.2, .2), p2=(-.2, .2)), dict(t=.2, y=5, ring=1., hd=(-3, 2, .10), milk=.25), dict(t=.28, y=13, tilt=.03, hd=(-2, -2, .02), p1=(0, 0), p2=(0, 0), milk=.75), dict(t=.36, y=17, tilt=0., hd=(-2, -3, 0.), milk=1.), dict(t=.44, y=18, milk=1.05, tilt=-.02), dict(t=.52, y=17, milk=.95), dict(t=.6, y=14, milk=.6, hd=(-1, -1, 0.), ring=.8), dict(t=.7, y=10, milk=.2, ring=.4, hd=(0, 0, 0.), led=.3, tongue_=.3), dict(t=.85, y=8, milk=0., ring=0., p1=(-.1, .6), p2=(.1, -.6), tongue_=.4, tilt=0., led=1.), None)
def cast(i):
    if i in (0, 11): return idle(0)
    f = figure(**CT[i])
    if 4 <= i <= 8:
        k = (.6, 1., 1., .8, .45)[i - 4]; x, y = CX - 35, GROUND - 74 - CT[i]['y']; d = np.hypot(X - x, Y - y); fr = ~f.solid & ~f.lit
        f.glow(np.where(((d - 6 * (i - 4)) % 15 < 3.2) & (d > 22) & (d < 60) & (Y < GROUND) & (CHECK | (d < 40)), k * (.86 - d / 90), 0) * fr, ACID); beam(f, 4, 20, 48, k * .9, i * .1)
    return f
HT = steps(BASE, dict(t=.1, x=9, y=13, tilt=.42, p1=(1, 0), p2=(-1, 0), hd=(3, -1, .30), tongue_=1.6, chew=2, mooo=.6, led=0., tail=((42, -62), (48, -70), (44, -80)), milk=.3), dict(t=.2, x=18, y=17, tilt=.78, hd=(4, -1, .42), mooo=.8, milk=.5, tail=((42, -64), (46, -74), (40, -84))), dict(t=.3, x=16, y=13, tilt=.40, hd=(1, 0, .10), mooo=0., milk=0., tongue_=1., chew=0, tail=((43, -56), (52, -52), (58, -44)), led=1.), dict(t=.45, x=9, y=9, tilt=-.14, hd=(0, 0, -.05), p1=(-1, .2), p2=(1, .2), tail=((43, -62), (52, -62), (58, -56)), led=0.), dict(t=.6, x=4, y=7, tilt=.07, hd=(0, 0, .02), p1=(-1, .2), p2=(-1, .2), tongue_=.6, tail=BASE['tail'], led=1.), dict(t=.8, x=1, y=7, tilt=-.02, led=.3, p1=(-.4, .3), p2=(-.2, .1), tongue_=.4), None)
def hurt(i): return idle(0) if i == 6 else figure(**HT[i])
DT = steps(BASE, dict(HT[0]), dict(HT[1]), dict(t=.3, x=10, y=10, tilt=.28, hd=(0, 0, .05), mooo=0., milk=0., p1=(.1, -1), p2=(-.1, -1), led=0., tongue_=1., chew=0, tail=((43, -58), (52, -54), (57, -46))), dict(t=.4, x=4, y=14, tilt=.06, led=1., tongue_=.8), dict(t=.5, x=1, y=27, tilt=-.22, bell=(-25, -58, .1), hd=(0, -1, -.05)), dict(t=.6, x=0, y=43, tilt=-.75, k=.92, bell=(-26, -26, .9)), dict(t=.7, x=-1, y=60, tilt=-1.6, k=.76, bell=(-26, -3, 1.5), p1=(-.4, .3), p2=(-.4, .3)), dict(t=.8, x=-2, y=75, tilt=-2.6, k=.56, bell=(-24, -9, 1.0)), dict(t=.9, x=-3, y=88, tilt=-3.8, k=.36, bell=(-22, -3, .3)), dict(t=1., x=-3.4, y=98, tilt=-5.2, k=.20, bell=(-22, -2, 0.), led=1.), dict(k=0., bell=(-22, -2, 0.), led=0.), dict(led=1.), dict(led=0.), dict(led=1.), dict(led=0.))
def death(i):
    f = figure(**{**DT[min(i, len(DT) - 1)], 'veil': 1. if i < 9 else 0.}); k = {2: .35, 3: .8, 4: 1., 5: 1., 6: 1., 7: .95, 8: .8, 9: .55, 10: .25}.get(i, 0)
    if k: beam(f, 3, 12 if i < 9 else 5, 46 if i < 9 else 20, k, i * .1)
    if i == 10: x, y = CX + 1, GROUND - 140; f.glow(np.where(np.abs(X - x) * np.abs(Y - y) < 8, np.clip(1.15 - np.hypot(X - x, Y - y) / 17, 0, 1), 0) * ~f.solid, ACID)
    f.gone = {13: .30, 14: .62, 15: .90, 16: 9}.get(i, 0); return f
CLIPS = dict(idle=(idle, 24), attack=(attack, 10), cast=(cast, 12), hurt=(hurt, 7), death=(death, 17)); STRIKES = dict(attack=[5]); VOICE, LIGHT, BITS = 'minotaur', ACID, HIDE
