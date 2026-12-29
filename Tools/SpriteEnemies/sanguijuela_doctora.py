"""Sanguijuela Titulada: top of her year, and she never tires of showing it. She only knows one treatment."""
import kit; CANVAS = (276, 158, 168, 138); kit.canvas(*CANVAS)
from kit import *
SLUG = ramp('12100c', '322a18', '5a5024', '8a8036', 'bcb45a', 'e6e09a'); COAT = ramp('1e3440', '4c6c76', '8cb0b0', 'c8dcd6', 'f8fffa'); BLOOD = ramp('28040e', '64101e', 'a8202c', 'e2504a', 'ff9c84'); BRASS = ramp('32180e', '86501e', 'd29e40', 'ffe496'); HAIR = ramp('342e42', '6e667e', 'aea6b2', 'e4dee0'); INKY = ramp('0c0c18', '26263a', '484a62'); PAPER = ramp('8a6c4c', 'd8c08c', 'fbf0ca'); EYE = ramp('5a2208', 'cc6a18', 'ffbe40', 'fff8cc'); LAMP = ramp('14503c', '2c9a6c', '8cecb0', 'eafff0')
PALETTE = SLUG + COAT + BLOOD + BRASS + HAIR + INKY + PAPER
#  nk: her neck, from the collar to the mouth; maw: how open; full: how much blood is in the belly; e1, h1: elbow and hand that has the syringe; syr: its turn (0: the needle looks at the heroine), what is in it, how far the plunger is out; e2, h2: the arm of the bag; bag, dip: how the bag and the diploma swing; hem: how the coat trails
BASE = dict(x=0., lean=0., sq=1., wide=1., nk=((2., -58.), (3., -72.), (-4., -82.), (-15., -84.), (-26., -79.)), maw=.25, eyes=.85, lid=.22, brow=.2, look=(-.5, .1), full=.42, e1=(-25., -39.), h1=(-37., -44.), syr=(1.22, .25, .3), e2=(27., -41.), h2=(28., -26.), bag=0., dip=0., hem=0., foot=1., fallen=None, cross=0., drops=(), bagat=None, title=None)
def syringe(f, x, y, a, fill, out, flat=False):
    c, s = math.cos(a), math.sin(a); Q = lambda *L: [(x - u * c - v * s, min(GROUND, y - u * s + v * c)) + tuple(z) for u, v, *z in L]                # u: towards the needle
    f.limb(Q((-8, 0), (-14 - 11 * out, 0)), (1.2, 1.2), COAT, .0, n=12); o = -14.6 - 11 * out; f.slab(Q((o, -5), (o, 5), (o - 2.4, 5), (o - 2.4, -5)), BRASS, .7)
    f.stroke(Q((16, 0), (32, 0)), COAT[3], .75, np.ones((H, W), bool), 40); f.stroke(Q((17, .8), (27, .8)), COAT[1], .4, np.ones((H, W), bool), 20)
    m = f.form(Q((-10, -4.8), (11, -4.8), (11, 4.8), (-10, 4.8)), COAT, 4, -.02, soft=False); z = -9 + 20 * min(1, fill)
    if fill > .03: g = poly(Q((-7, -3.4), (-7 + 17 * min(1, fill), -3.4), (-7 + 17 * min(1, fill), 3.4), (-7, 3.4))) & m; f.ink(g, BLOOD, relief(m, 4) + .18, .4)
    for u in (-3, 1, 5, 9): f.stroke(Q((u, -4.6), (u, -1.4)), INKY[1], .45, m)
    f.stroke(Q((-8, -2.8), (9, -2.8)), COAT[4], .6, m); f.slab(Q((11, -5.4), (13.4, -5.4), (13.4, 5.4), (11, 5.4)), BRASS, .72); f.slab(Q((13.4, -2.6), (17, -1.4), (17, 1.4), (13.4, 2.6)), BRASS, .5); f.slab(Q((-10, -8), (-12.6, -8), (-12.6, 8), (-10, 8)), BRASS, .72)
    return Q((33, 0))[0]
def title(f, K, crack=False):                                       # doctor in bleeding, with honours
    f.slab(K((-10.5, -8), (10.5, -8), (10.5, 8), (-10.5, 8)), BRASS, .74, .3, .2); m = f.slab(K((-8.3, -5.8), (8.3, -5.8), (8.3, 5.8), (-8.3, 5.8)), PAPER, .95, line=BRASS[1])
    for y, x1 in ((-3.4, 5.1), (-.8, 2.9), (1.6, .5)): f.stroke(K((-6.1, y), (x1, y)), PAPER[0], .5)
    q = K((4.5, 2.6))[0]; f.orb(q[0], q[1], 2.5, 2.5, BLOOD, .2)
    if crack: f.stroke(K((-8, -4), (-2, -1), (-3, 2), (5, 5.6)), INKY[1], .5, m); f.stroke(K((-2, -1), (3, -5.4)), INKY[1], .5, m)
def figure(**kw):
    p = dict(BASE); p.update(kw); f = Fig(); at = bend(p['x'], 0, p['lean'], p['sq'], p['wide'], 92); P = lambda *L: [at(q) for q in L]; hm = p['hem']; T = lambda x, y, *z: at((x + hm * max(0, 1 + (y + 4) / 44) ** 1.3, y) + tuple(z)); F = p['foot']; full = p['full']
    def sleeve(sh, e, h, lo, hand=True):                           # a sleeve of doctor, too long, and what comes out of it
        a, b, c = at(sh), at(e), at(h); u1 = math.atan2(b[1] - a[1], b[0] - a[0]); u2 = math.atan2(c[1] - b[1], c[0] - b[0]); n1, n2 = (-math.sin(u1), math.cos(u1)), (-math.sin(u2), math.cos(u2)); nm = ((n1[0] + n2[0]) / 2, (n1[1] + n2[1]) / 2); v = lambda q, n, k: (q[0] + n[0] * k, q[1] + n[1] * k)
        if hand: t = (c[0] + math.cos(u2) * 6, c[1] + math.sin(u2) * 6); f.limb([b, c, t], (3.6, 3.2, 3.), SLUG, lo + .05, n=20); f.orb(t[0], t[1], 3.9, 3.9, SLUG, lo + .10); f.flat(np.hypot(X - t[0] - .4, Y - t[1] - .2) < 1.5, SLUG[1])
        m = f.form([v(a, n1, -6), v(b, nm, -6), v(c, n2, -5.4) + (1,), v(c, n2, 5.8) + (1,), v(b, nm, 5.6), v(a, n1, 6), (a[0] - math.cos(u1) * 4, a[1] - math.sin(u1) * 4)], COAT, 6, lo); f.stroke([v(a, n1, 1), v(b, nm, 2.4), v(((b[0] + c[0]) / 2, (b[1] + c[1]) / 2), n2, 1)], COAT[1], .7, m); w = ((c[0] - math.cos(u2) * 3), (c[1] - math.sin(u2) * 3)); f.stroke([v(w, n2, -5), v(w, n2, 5.4)], COAT[1], .6, m)
        return (c[0] + math.cos(u2) * 5, c[1] + math.sin(u2) * 5)
    # what trails of the coat behind her
    f.form([at((12, -58)), T(26, -44), T(29, -24), T(34, -5, 1), T(20, -8), T(6, -6), at((2, -40))], COAT, 7, -.22)
    if p['fallen'] is None: hx1 = sleeve((-7, -51), p['e1'], p['h1'], -.10); f.tip = syringe(f, hx1[0], hx1[1], *p['syr']); a = p['syr'][0]; n_ = (math.sin(a), -math.cos(a)); f.limb([(hx1[0] - n_[0] * 4.6, hx1[1] - n_[1] * 4.6), (hx1[0] - math.cos(a), hx1[1] - math.sin(a)), (hx1[0] + n_[0] * 5, hx1[1] + n_[1] * 5)], (2.5, 2.2, 1.7), SLUG, .14, n=14)
    # her foot is one sucker, and sticks to the floor
    m = f.form(P((-23 * F, .5, 1), (-18 * F, -6), (-10, -12), (12, -12), (20 * F, -6), (26 * F, .5, 1)), SLUG, 5, .02, .15)
    for k in range(-3, 5): f.stroke(P((k * 2.6 + 1, -11), (k * 5.4 * F + 1, -.5)), SLUG[1], .6, m)
    # the belly: rings, and through it you can see what she has had
    z = 5 * (full - .42); B = [at(q) for q in ((-8, -7), (-17 - z, -16), (-21.6 - 1.5 * z, -29), (-18 - z, -42), (-11, -54), (-3, -61), (9, -62), (18, -52), (21, -34), (18, -16), (11, -7), (0, -5))]; m = f.form(B, SLUG, 12, .0, .1); L = at((0, -10 - 48 * full))[1]; rel = relief(ring(B), 12)
    by = lambda y: [at((-24, y + 2)), at((-10, y + 4.4)), at((6, y + 2.6)), at((22, y - 1))]; wv = 1.1 * math.sin(p['dip'] * 6 + 1); bl = m & (Y > L + wv * np.sin(X * .35)) & (relief(ring(B), 4) > .0) ; f.ink(bl, BLOOD, rel * .95 + .06, .5); f.flat(m & (np.abs(Y - L - wv * np.sin(X * .35)) < .8), BLOOD[4])
    for y in (-52, -45.5, -39, -32.5, -26, -19.5, -13): f.stroke(by(y), SLUG[1] if at((0, y))[1] < L else BLOOD[1], .75, m); 
    for y in (-49, -42.4, -36, -29.4, -23, -16.4): q = at((-12 - z * .5, y + 4)); f.flat((np.hypot((X - q[0]) / 2.6, (Y - q[1]) / 1.3) < 1) & m, SLUG[5] if q[1] < L else BLOOD[4])
    # the coat, white once
    m = f.form([at((-1, -62)), at((-3, -50)), at((1, -36)), T(1, -20), T(-3, -5, 1), T(12, -2.6), T(24, -4.6), T(35, -5, 1), T(29, -22), at((25, -40)), at((21, -54)), at((13, -62))], COAT, 9, .02)
    for a, b, c in (((9, -34), (8, -18), (7, -4)), ((17, -36), (19, -20), (22, -5))): f.stroke([at(a), T(*b), T(*c)], COAT[1], .9, m); f.stroke([(q[0] + 1.7, q[1]) for q in (at(a), T(*b), T(*c))], COAT[4], .6, m)
    f.form([at((-1, -62)), at((-5, -52)), at((-2, -41), ) + (1,), at((4, -48)), at((6, -56)), at((8, -62))], COAT, 3, .16); q = at((13, -30)); f.form([at((8, -28)), at((18, -28.6)), T(18.6, -18), T(13, -16), T(8, -18)], COAT, 2, .10)
    for k, col in ((0, BLOOD[2]), (1, BRASS[2])): f.stroke([at((11 + k * 4, -27)), at((11.4 + k * 4, -33))], col, .8, np.ones((H, W), bool), 10)
    for y in (-37, -28, -19): q = T(3.4, y); f.flat(np.hypot(X - q[0], Y - q[1]) < 1.2, COAT[1])
    f.form([at((-11, -58)), at((-17, -46)), at((-22 - z, -32)), T(-25 - z, -16), T(-26, -6, 1), T(-19, -7), at((-19 - z, -22)), at((-16 - z, -36)), at((-9, -48)), at((-5, -58))], COAT, 4, .08)
    if p['fallen'] is None:                                        # the diploma, where everybody can read it
        d = about((4, -58), p['dip']); K = lambda *L: [at(d(q)) for q in L]; f.stroke(K((-3, -61), (-1, -53), (3, -46)), BRASS[1], .7); f.stroke(K((11, -61), (8, -53), (5, -46)), BRASS[1], .7); title(f, lambda *L: K(*[(x + 4.5, y - 39) for x, y in L]))
    # neck and head
    N = [at(q) for q in p['nk']]; j = p['maw']; C = curve(N, np.linspace(0, 1, 40)); f.form([at((-9, -60)), at((-3, -66)), at((8, -67)), at((15, -61)), at((8, -57)), at((-3, -56))], COAT, 3, .12)
    m, q, d = f.limb(N, (9.4, 9., 10.4, 9.6, 7.6), SLUG, .04, lambda q, d: -.17 * (((q * 13) % 1) > .80) + .1 * (noise(X * .3, Y * .3, 5) - .5), n=60); D = np.gradient(C, axis=0); l = np.hypot(*D.T); up = np.stack([-D[:, 1], D[:, 0]], 1) / l[:, None]; wq = np.interp(np.linspace(0, 1, 40), np.linspace(0, 1, 5), (9.4, 9., 10.4, 9.6, 7.6))
    off = lambda u, k: (np.interp(u, np.linspace(0, 1, 40), C[:, 0]) + np.interp(u, np.linspace(0, 1, 40), up[:, 0]) * k * np.interp(u, np.linspace(0, 1, 40), wq), np.interp(u, np.linspace(0, 1, 40), C[:, 1]) + np.interp(u, np.linspace(0, 1, 40), up[:, 1]) * k * np.interp(u, np.linspace(0, 1, 40), wq))      # k: 1 the top of the head, -1 the throat
    for k in (.12, -.52): f.stroke([off(u, k) for u in (0, .12, .24, .36)], BLOOD[3], .8, m)                  # the red lines of a leech of good family
    a = math.atan2(D[-1][1], D[-1][0]); c, s = math.cos(a), math.sin(a); M = lambda *L: [(N[-1][0] + u * c - v * s, N[-1][1] + u * s + v * c) for u, v in L]; R = 9.4 + 2.6 * j
    f.form(M((-4, -6.6), (2, -R * .9), (6.4, -R), (8.6, 0), (6.4, R), (2, R * .9), (-4, 6.6)), SLUG, 5, .12); o = M((6.2, 0))[0]; e = np.hypot(((X - o[0]) * c + (Y - o[1]) * s) / (3.4 + 2.2 * j), (-(X - o[0]) * s + (Y - o[1]) * c) / (R - 1.4)); f.flat(e < 1, SLUG[5]); f.flat(e < .80, BLOOD[2]); f.flat(e < .60, BLOOD[0])
    for k in range(3): g = k * tau / 3 + .5; V = lambda r, t: (o[0] + math.cos(t) * r * (3.4 + 2.2 * j) * c - math.sin(t) * r * (R - 1.4) * s, o[1] + math.cos(t) * r * (3.4 + 2.2 * j) * s + math.sin(t) * r * (R - 1.4) * c); f.slab([V(.82, g - .36), V(.82, g + .36), V(.14, g)], PAPER, .95, line=BLOOD[0])       # three jaws, like all of them
    # her eyes: she has ten; four are enough to look down on you
    for u, k, r, main in ((.875, .22, 1.4, 0), (.765, .26, 3.4, 1), (.605, .26, 4.5, 1), (.47, .30, 1.6, 0)):
        x, y = off(u, k); f.flat((np.hypot(X - x, Y - y) < r + 1) & m, SLUG[0])
        if p['cross']: [f.stroke([(x - r * .6, y - g * r * .6), (x + r * .6, y + g * r * .6)], EYE[2], .7) for g in (1, -1)] if main else None; continue
        E = (np.hypot(X - x, Y - y) < r) & m; f.glow(np.where(E, p['eyes'] * (1.12 - .5 * np.hypot(X - x - p['look'][0] * 1.4, Y - y - p['look'][1] * 1.4) / r), 0), EYE)
        if main: f.flat((np.hypot(X - x - p['look'][0] * 2, (Y - y - .5 - p['look'][1] * 2) / 1.5) < r * .34) & E, SLUG[0])
        a_ = -.22 + (.5 if u > .7 else -.42) * p['brow']; ld = E & (Y - y < -r + 2 * r * p['lid'] + (X - x) * a_); f.ink(ld, SLUG, .58, .3); f.flat(grow(ld) & ~ld & E, SLUG[0]); f.lit &= ~ld
    # hair in a bun, held with a scalpel, and the mirror of looking at throats
    b0, b1, b2 = off(.20, .7), off(.36, 1.02), off(.50, 1.04); bx, by_ = off(.27, 1.75)
    f.form([off(.10, .5), off(.16, 1.15), off(.30, 1.34), off(.44, 1.24), off(.55, 1.10), off(.50, .74), off(.38, .62), off(.24, .30), off(.12, .1)], HAIR, 4, .06); f.stroke([off(.14, .6), off(.28, .95), off(.46, 1.0)], HAIR[1], .6); f.stroke([(bx - 9, by_ + 6), (bx + 10, by_ - 7)], COAT[3], .8, np.ones((H, W), bool), 20)
    f.orb(bx, by_, 6.4, 5.8, HAIR, .06); f.stroke([(bx - 4, by_ + 1), (bx, by_ - 2.4), (bx + 4, by_ + 1)], HAIR[1], .6); f.stroke([(bx - 3, by_ + 3), (bx + 1, by_ + .6), (bx + 4, by_ + 3)], HAIR[1], .5); f.limb([(bx + 5.4, by_ - 3.8), (bx + 11, by_ - 7.6)], (1.3, 1.5), BRASS, .1, n=10)
    f.stroke([off(.30, .45), off(.40, .98), off(.50, 1.02), off(.66, .98)], INKY[1], 1.1); q = off(.50, 1.10); f.orb(q[0], q[1], 5.6, 5.2, BRASS, .1); f.orb(q[0], q[1], 4.2, 3.9, COAT, -.16, line=BRASS[1]); u_ = (X - q[0]) + (Y - q[1]); mm = np.hypot((X - q[0]) / 4.2, (Y - q[1]) / 3.9) < .92; f.flat(mm & (np.abs(u_ + 1.8) < 1.3), COAT[4]); f.flat(mm & (np.abs(u_ - 2.6) < .7), COAT[3])
    # near arm and the bag
    if p['fallen'] is None: hx2 = sleeve((15, -52), p['e2'], p['h2'], .06)
    bg = p['bagat'] or (hx2[0] - CX + 3 * p['bag'], min(-6, hx2[1] - GROUND + 12), .22 * p['bag']); c, s = math.cos(bg[2]), math.sin(bg[2]); Q = lambda *L: [(CX + bg[0] + u * c - v * s, min(GROUND + .5, GROUND + bg[1] + u * s + v * c)) for u, v in L]
    f.limb(Q((-5, -7), (-4.4, -12), (4.4, -12), (5, -7)), (1.3, 1.3, 1.3), INKY, .3, n=20); mm = f.form(Q((-12, 6), (-12.6, -2), (-8, -8), (8, -8), (12.6, -2), (12, 6)), INKY, 5, .14); f.stroke(Q((-12, -1.6), (0, -.4), (12, -1.6)), INKY[0], .7, mm); f.slab(Q((-2, -2.6), (2, -2.6), (2, 1.4), (-2, 1.4)), BRASS, .7); f.stroke(Q((-7.6, -7), (7.6, -7)), BRASS[2], .7, mm); f.flat(((np.hypot(X - Q((7, 2))[0][0], Y - Q((7, 2))[0][1]) < 1.7)) & mm, BLOOD[3])
    if p['fallen'] is not None: x, y, a, fi = p['fallen']; syringe(f, CX + x, GROUND + y, a, fi, .2)
    if p['title'] is not None: x, y, a = p['title']; c, s = math.cos(a), math.sin(a); title(f, lambda *L: [(CX + x + u * c - v * s, min(GROUND + .5, GROUND + y + u * s + v * c)) for u, v in L], True)
    for x, y, r in p['drops']: f.orb(CX + x, min(GROUND - r * .5, GROUND + y), r, r * 1.2, BLOOD, .22)
    low = Y > GROUND + 1; f.solid &= ~low; f.lit &= ~low; f.mouth_ = o; f.p = p; return f
def idle(i):
    t, b, l, l2, l3 = sway(i); tap = {15: .5, 16: 1., 17: .3, 18: .9, 19: .3}.get(i, 0)            # she raises it to the light and gives it two little taps
    tip = figure_tip(1.22 - .10 * l2 + .12 * tap, (-37 - .6 * l2 - 1.5 * tap, -44 - .8 * b - 3 * tap))
    return figure(sq=1 + .012 * b, lean=-.8 * l2, nk=((2, -58), (3 + .3 * l, -72 - .5 * b), (-4 + .6 * l2, -82 - .8 * b), (-15 + 1. * l3, -84 - 1. * b + .5 * l2), (-26 + 1.4 * l3 - tap, -79 - .8 * b + 1.2 * l2 - 2 * tap)), maw=.25 + .14 * b, full=.42 + .015 * b, e1=(-25 - .4 * l2, -39 - .8 * b - 1.5 * tap), h1=(-37 - .6 * l2 - 1.5 * tap, -44 - .8 * b - 3 * tap), syr=(1.22 - .10 * l2 + .12 * tap, .25, .3 - .1 * tap), e2=(27, -41 - .5 * b), h2=(28 + .3 * l3, -26 - .3 * b), bag=.5 * l3, dip=.05 * l3, hem=1.2 * l3, lid={7: .6, 8: 1.05, 9: .6}.get(i, .22 + .16 * (tap > .2)), look=(-.5, .1) if not tap else (-.9, .5),
        drops=((tip[0], tip[1] + 34 * ((t - .74) * 4.4) ** 2, 1.2),) if .74 < t < .95 else ())
def figure_tip(a, h): return h[0] - 1 - 33 * math.cos(a), h[1] - 4 - 33 * math.sin(a)
AT = steps(BASE, None, dict(lean=5, sq=.98, nk=((3, -58), (7, -71), (3, -82), (-8, -86), (-19, -82)), e1=(-24, -44), h1=(-31, -54), syr=(.75, .1, .5), brow=.7, hem=-1, dip=-.06, bag=-.3, e2=(28, -43), h2=(31, -28)), dict(lean=10, sq=.96, nk=((4, -58), (10, -70), (8, -81), (-2, -87), (-13, -85)), e1=(-15, -46), h1=(-22, -55), syr=(.22, .05, .8), brow=1., hem=-3, dip=-.12, bag=-.8, maw=.5, e2=(29, -44), h2=(34, -30)), dict(lean=15, sq=.93, wide=1.03, nk=((5, -58), (13, -68), (12, -79), (3, -86), (-8, -85)), e1=(-4, -46), h1=(-9, -50), syr=(.05, .0, 1.), brow=1.2, hem=-4, dip=-.16, bag=-1., maw=.2, lid=.1),
    dict(x=-10, lean=-12, sq=1.02, wide=1., nk=((0, -58), (-3, -72), (-12, -81), (-24, -82), (-35, -77)), e1=(-30, -49), h1=(-50, -49), syr=(-.02, .0, 1.), maw=.9, hem=9, dip=.3, bag=1.4, e2=(30, -47), h2=(38, -36)), dict(x=-15, lean=-19, sq=.95, nk=((-1, -58), (-6, -71), (-17, -79), (-29, -79), (-40, -73)), e1=(-34, -45), h1=(-60, -41), syr=(-.08, .15, .1), maw=1.1, brow=1.3, hem=13, dip=.42, bag=1.8, e2=(32, -46), h2=(42, -36), foot=1.06, drops=((-104, -46, 1.8), (-98, -30, 1.4))), dict(x=-15, lean=-18, h1=(-58, -41), syr=(-.10, .75, .7), hem=9, dip=.2, bag=.9, maw=.8, lid=.35, drops=((-110, -34, 1.8), (-102, -14, 1.4))),
    dict(x=-8, lean=-6, sq=1., nk=((1, -58), (1, -72), (-6, -83), (-17, -86), (-27, -83)), e1=(-27, -42), h1=(-40, -49), syr=(.9, 1., 1.), maw=.4, brow=.4, hem=-3, dip=-.15, bag=-.6, e2=(28, -42), h2=(30, -27), foot=1., drops=((-96, -1, 1.4),)), dict(x=-2, lean=1, nk=((2, -58), (4, -72), (-1, -84), (-12, -88), (-24, -84)), e1=(-28, -34), h1=(-37, -40), syr=(1.80, .45, .3), maw=.6, lid=.75, full=.74, brow=0., hem=-1, dip=.06, bag=.4, drops=()), dict(x=0, lean=0, nk=((2, -58), (3, -72), (-4, -82.6), (-15, -84.6), (-26, -79.6)), e1=(-25, -38), h1=(-37, -43), syr=(1.4, .28, .3), maw=.3, lid=.4, full=.60, hem=.5, dip=-.02, bag=.1, brow=.2))
def attack(i):
    if i == 0: return idle(0)
    f = figure(**AT[i])
    if i == 4: [f.glow(np.where((np.abs(Y - f.tip[1] - h) < .9) & (X > f.tip[0] + 16) & (X < f.tip[0] + 46 + 8 * k), .7 - (X - f.tip[0] - 16) / 70, 0) * (~f.solid), HEXED) for k, h in enumerate((-11, 12))]
    if i in (5, 6):
        x, y = f.tip; k = 1. if i == 5 else .5; hot = blast(x - 3, y, 17 * (1 if i == 5 else 1.1), 1.15 * k, 4 + i, .95)
        for g in range(6): a = math.pi + (g - 2.5) * .42; u, v = (X - x) * math.cos(a) + (Y - y) * math.sin(a), -(X - x) * math.sin(a) + (Y - y) * math.cos(a); hot = np.maximum(hot, np.where((u > 12) & (u < 25) & (np.abs(v) < 1.6 * (1 - (u - 12) / 14)), .8 * k, 0))
        f.glow(hot * ((~f.solid) | (X < x + 9)), HEXED)
    if i == 8: x, y = CX + 1, GROUND - 26; [f.glow(np.where((np.abs(X - x - u) < 1.1) & (np.abs(Y - y - v) < 3.1) | (np.abs(Y - y - v) < 1.1) & (np.abs(X - x - u) < 3.1), .95, 0) * (~f.solid), LAMP) for u, v in ((-34, -30), (38, -52), (-40, 6))]      # it did her good
    return f
CT = steps(BASE, None, dict(lean=2, nk=((2, -58), (4, -72), (-1, -83), (-12, -86), (-22, -82)), look=(.6, .3), lid=.4, e2=(28, -44), h2=(33, -32), bag=.8, syr=(1.35, .25, .3)), dict(lean=5, nk=((3, -58), (7, -72), (5, -83), (-5, -88), (-16, -86)), lid=1.05, maw=.1, e2=(29, -46), h2=(36, -36), bag=1.2, e1=(-24, -42), h1=(-34, -50)), dict(x=4, lean=3, lid=.3, e1=(-24, -46), h1=(-34, -57), syr=(1.45, .25, .5), bag=.3), dict(x=6, lean=0, h1=(-33, -60), e1=(-25, -46), syr=(1.5, .4, .7), full=.5), dict(lean=-3, nk=((2, -58), (3, -73), (-3, -85), (-13, -90), (-24, -90)), h1=(-34, -52), e1=(-26, -41), syr=(1.75, .7, .9), full=.55, maw=.9, e2=(29, -52), h2=(35, -64), bagat=(38, -6, 0.)), dict(lean=-1, h1=(-35, -50), syr=(1.80, .45, .5), full=.68, h2=(31, -67)), dict(lean=-3, h1=(-34, -51), syr=(1.80, .15, .2), full=.80, h2=(36, -63)), dict(lean=1, nk=((2, -58), (3, -72), (-3, -83), (-14, -86), (-25, -82)), h1=(-36, -48), e1=(-25, -40), syr=(1.4, .1, .1), maw=.3, full=.78, e2=(28, -42), h2=(30, -27), bagat=None),
    dict(x=3, lean=2, lid=.2, brow=.6, full=.7, bag=-.6, dip=-.06), dict(x=1, lean=.5, nk=((2, -58), (3, -72), (-4, -82), (-15, -84.6), (-26, -80)), h1=(-37, -45), syr=(1.28, .2, .3), full=.56, brow=.3, bag=.3, dip=.04), None)
def screen(f, k, i):                                                # the folding screen of the surgery: with the lamp behind, you see what she is having
    s, w, x0 = f.solid.copy(), 30 * k, CX - 47; pan = []; lit0 = np.zeros((H, W), bool)
    for j in range(3): a, b = x0 + w * j, x0 + w * (j + 1); u, v = ((0, -5), (-5, 0), (0, -5))[j]; pan.append(((a, GROUND - 99 + u * .6), (b, GROUND - 99 + v * .6), (b, GROUND - 5 + v), (a, GROUND - 5 + u), j))
    for A, B_, C_, D_, j in pan:
        m = poly([A, B_, C_, D_]); q = (X - A[0]) / max(1, w); f.lit &= ~m; sh = s & m; f.part(m, COAT, .66 + .13 * np.sin(q * 17 + j) - .10 * (j == 1)); f.ink(sh, COAT, .30 + .07 * np.sin(q * 17 + j), .3); g = m & ~sh; d = np.hypot((X - CX) / 52, (Y - GROUND + 58) / 50); f.glow(np.where(g, np.clip(.95 - .62 * d + .12 * np.sin(q * 17 + j), .16, .84) * min(1, k), 0), LAMP)
        T_ = lambda z: [(A[0] + (D_[0] - A[0]) * z, A[1] + (D_[1] - A[1]) * z), (B_[0] + (C_[0] - B_[0]) * z, B_[1] + (C_[1] - B_[1]) * z)]
        for z in (0, .9, 1.): (xa, ya), (xb, yb) = T_(z); f.slab([(xa, ya - 1.2), (xb, yb - 1.2), (xb, yb + 1.2), (xa, ya + 1.2)], BRASS, .55 - .2 * (z > .95))
    for n, x in enumerate([pan[0][0][0]] + [p_[1][0] for p_ in pan]): lo = n % 2; y0, y1 = GROUND - (99 if lo else 103), GROUND + (.5 if lo else -3.5); f.slab([(x - 1.5, y0), (x + 1.5, y0), (x + 1.5, y1), (x - 1.5, y1)], BRASS, .62, .7); f.orb(x, y0 - 1.6, 2.5, 2.5, BRASS, .15); f.slab([(x - 2.4, y1), (x - 1.4, y1 - 3), (x + 1.4, y1 - 3), (x + 2.4, y1)], INKY, .7)
    if k > .9:                                                     # and a little sign: it will be a while
        x, y = pan[1][0][0] + w / 2 - 1, GROUND - 26; f.stroke([(x - 7, y - 9), (x, y - 15), (x + 7, y - 9)], BRASS[1], .6, np.ones((H, W), bool), 20); f.slab([(x - 10, y - 9), (x + 10, y - 9), (x + 10, y + 9), (x - 10, y + 9)], PAPER, .95); f.flat(np.abs(np.hypot(X - x, Y - y) - 6) < .8, INKY[1]); a = i * 1.1; f.stroke([(x, y), (x + 4.4 * math.sin(a), y - 4.4 * math.cos(a))], BLOOD[2], .7); f.stroke([(x, y), (x + 2.6, y)], INKY[1], .8)
def cast(i):
    if i in (0, 11): return idle(0)
    f = figure(**CT[i]); k = {3: .30, 4: .74, 5: 1., 6: 1., 7: 1., 8: .92, 9: .34}.get(i, 0)
    if k: screen(f, k, i)
    return f
HT = steps(BASE, dict(x=6, lean=12, sq=.97, nk=((4, -58), (10, -71), (10, -83), (1, -91), (-9, -94)), maw=1.1, lid=.9, brow=-.8, e1=(-26, -52), h1=(-37, -62), syr=(1.0, .2, .6), e2=(30, -50), h2=(40, -42), bag=1.6, dip=.4, hem=-4, full=.36, drops=((-34, -66, 1.6), (-42, -50, 1.3))), dict(x=10, lean=17, nk=((5, -58), (14, -69), (17, -81), (9, -91), (-1, -96)), maw=1.2, lid=1.05, h1=(-36, -68), e1=(-24, -56), syr=(.7, .2, .7), h2=(44, -48), bag=2., dip=.6, hem=-6, full=.32, drops=((-46, -58, 1.6), (-54, -34, 1.3))), dict(x=7, lean=7, sq=.98, nk=((3, -58), (7, -72), (3, -84), (-8, -88), (-19, -86)), maw=.6, lid=.3, brow=-.3, e1=(-26, -44), h1=(-37, -52), syr=(1.1, .2, .4), e2=(28, -43), h2=(33, -30), bag=-1., dip=-.3, hem=2, full=.36, drops=((-52, -26, 1.6), (-60, -4, 1.3))), dict(x=3, lean=1, sq=.99, nk=((2, -58), (3, -71), (-4, -81), (-16, -82), (-27, -76)), maw=.2, brow=1., lid=.35, e1=(-25, -39), h1=(-37, -44), syr=(1.15, .24, .3), e2=(27, -41), h2=(28, -26), bag=.8, dip=.16, hem=2, full=.4, drops=((-54, -1, 1.4),)), dict(x=1, sq=1., nk=((2, -58), (3, -72), (-4, -82), (-16, -83), (-27, -77.6)), brow=.8, bag=-.4, dip=-.06, hem=.8, drops=()), dict(x=0, lean=0, nk=BASE['nk'], brow=.4, bag=.1, dip=.02, hem=.2, full=.42, syr=(1.2, .25, .3)), None)
def hurt(i): return idle(0) if i == 6 else figure(**HT[i])
DT = steps(BASE, dict(HT[0]), dict(HT[1]), dict(x=8, lean=5, sq=1.03, nk=((3, -58), (6, -73), (1, -87), (-10, -94), (-21, -95)), maw=1.2, eyes=1., lid=.0, brow=-1., e1=(-26, -52), h1=(-38, -60), syr=(.9, .2, .9), e2=(30, -50), h2=(40, -46), bag=1., dip=-.2, hem=1, full=.30, drops=((-36, -40, 1.6), (-30, -16, 1.4))), dict(x=6, lean=0, sq=.97, nk=((3, -58), (6, -71), (0, -82), (-11, -85), (-22, -80)), maw=.8, lid=.3, fallen=(-52, -48, .2, .2), bagat=(42, -10, .3), title=(-10, -36, .5), full=.20, drops=((-44, -18, 1.6), (-26, -1, 1.4))), dict(x=5, lean=-4, sq=.86, wide=1.05, nk=((3, -58), (5, -69), (-3, -78), (-14, -78), (-24, -70)), maw=.5, lid=.5, fallen=(-62, -26, -.4, .2), bagat=(46, -6, 0.), title=(-24, -22, 1.3), full=.10, foot=1.1, drops=((-46, -1, 1.6),)), dict(x=3, lean=-9, sq=.70, wide=1.12, nk=((2, -58), (1, -68), (-9, -73), (-20, -70), (-29, -60)), maw=.4, lid=.7, fallen=(-68, -4, -.05, .2), title=(-36, -12, 1.55), full=.02, foot=1.2), dict(x=1, lean=-14, sq=.52, wide=1.2, nk=((0, -58), (-4, -66), (-15, -66), (-26, -58), (-35, -44)), maw=.3, lid=.9, eyes=.5, fallen=(-72, -4.8, 0., .2), title=(-54, -8.5, 1.5708), foot=1.3, hem=3),
    dict(lean=-17, sq=.37, wide=1.28, nk=((-3, -58), (-10, -62), (-22, -56), (-32, -42), (-39, -24)), cross=1, foot=1.36, maw=.25, title=(-66, -8.5, 1.5708), fallen=(-80, -4.8, 0., .2)), dict(lean=-18, sq=.31, wide=1.32, nk=((-4, -56), (-13, -58), (-25, -50), (-35, -37), (-42, -22)), maw=.2, foot=1.4, hem=4, title=(-73, -8.5, 1.62)), dict(sq=.30, title=(-74, -8.4, 1.5708), lean=-18), dict(sq=.29))
def death(i):
    f = figure(**DT[min(i, len(DT) - 1)])
    if i in (7, 8): dust(f, CX - 16, GROUND - 1, 8, 34, .8 if i == 7 else .5, 4)
    f.gone = {11: .10, 12: .27, 13: .47, 14: .68, 15: .90, 16: 9}.get(i, 0); return f
CLIPS = dict(idle=(idle, 24), attack=(attack, 10), cast=(cast, 12), hurt=(hurt, 7), death=(death, 17)); STRIKES = dict(attack=[5]); VOICE, LIGHT, BITS = 'leech', LAMP, BLOOD
