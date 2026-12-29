"""Fuego Fatuo: it knows the way. It has not said which way. It burns its own wick to walk, and it is in no hurry to arrive."""
import kit; CANVAS = (292, 158, 170, 138); kit.canvas(*CANVAS)
from kit import *
BLUE = ramp('0a1046', '16329a', '2468dc', '3cb0f2', '96e8fc', 'f2fffc'); ROPE = ramp('2a1a1e', '6c4a38', 'b08c5c', 'e6cc92', 'fff2cc'); CHAR = ramp('0a0810', '1e1822', '3c303a', '5e4c52'); WOOD = ramp('1e1014', '50301f', '8a5a30', 'bc8a4c', 'e6c07c'); NAVY = ramp('050826', '0e1550'); TONGUE = ramp('2a1478', '6a3ad8', 'b48aff'); AMBER = ramp('5a2408', 'd06a14', 'ffc23c', 'fff0a0', 'fffff0'); WISP = ramp('142a8c', '2a78e8', '5ad0ff', 'c0f8ff', 'ffffff')
PALETTE = BLUE + ROPE + CHAR + WOOD + NAVY + TONGUE + AMBER[1:4]
#  b: where its flame begins (the end of the wick); k: size of the flame; r, cv: its lean and how much its tip lags; t: flicker; tip: the end of its cowlick; a1: elbow, hand and curl of the finger that calls; a2: elbow and hand that hold the sign; post: foot, top of the stick; sg: turn of the arrow; mouth 0..1; eyes; lost: pairs of eyes with no flame; coil: how squashed the rope is; ember
BASE = dict(x=0., b=(0., -23.), k=1., r=0., cv=-3., sq=1., wide=1., t=0., tip=(19., -74.), a1=((-31., -17.), (-39., -30.), .2), a2=((29., -13.), (37., -25.)), post=((41., 0.), (38., -46.)), sg=-.12, mouth=.35, eyes=.9, brow=.4, look=-1., lost=(), coil=1., ember=1., hold=1, tg=0., rope=None)
OUT = ((0, 1), (-9, -2), (-17.5, -9), (-22.4, -20), (-22, -31), (-28, -42, 1), (-18.4, -40.6), (-15.6, -49), (-8, -59), (3, -66.6), 'tip', (10.6, -58), (10, -51), (16, -47), (25.4, -50, 1), (20.6, -38), (22.4, -25), (17.6, -10), (9, -2))
def depth(m, R):                                                   # how far each point is from the edge, 0..1: a flame is lit from inside
    ys, xs = np.where(m.any(1))[0], np.where(m.any(0))[0]; out = np.zeros((H, W))
    if not len(ys): return out
    q = slice(max(0, ys[0] - 1), ys[-1] + 2), slice(max(0, xs[0] - 1), xs[-1] + 2); e = m[q].copy(); d = np.zeros(e.shape)
    for n in range(R):
        d += e; z = e.copy(); z[1:] &= e[:-1]; z[:-1] &= e[1:]; z[:, 1:] &= e[:, :-1]; z[:, :-1] &= e[:, 1:]; e = z
    out[q] = d / R; return out
def figure(**kw):
    p = dict(BASE); p.update(kw); f = Fig(); bx, by = CX + p['x'] + p['b'][0], GROUND + p['b'][1]; k = p['k']; c, s = math.cos(p['r']), math.sin(p['r']); t = p['t']
    def T(q): v = q[1] * k * p['sq']; h = -v / 70; u = q[0] * k * p['wide'] + p['cv'] * h * abs(h); return (bx + u * c - v * s, min(GROUND, by + u * s + v * c)) + tuple(q[2:])
    P = lambda *L: [T(q) for q in L]; G = lambda q: (CX + p['x'] + q[0], min(GROUND + .4, GROUND + q[1]))
    wob = lambda q, n: (q[0] + (1.5 * math.sin(tau * (2 * t + n * .29)) if len(q) > 2 else .8 * math.sin(tau * (t + n * .37))), q[1] + (2.2 * math.sin(tau * (3 * t + n * .41)) if len(q) > 2 else .6 * math.sin(tau * (2 * t + n * .23)))) + tuple(q[2:])
    def fire(m, v): f.part(m, BLUE, v, .55)
    # the false signpost: a stick, and an arrow that has never been right
    (fx, fy), (ux, uy) = p['post']; A, B = G((fx, fy)), G((ux, uy)); f.limb([A, ((A[0] + B[0]) / 2 + .8, (A[1] + B[1]) / 2), B], (1.9, 1.6, 1.7), WOOD, -.04, lambda q, d: .16 * np.sin(q * 34), n=36); th = math.atan2(B[0] - A[0], A[1] - B[1]); g = about((0, 0), th + p['sg']); V = lambda *L: [(B[0] + g(q)[0], B[1] + 4 + g(q)[1]) + tuple(q[2:]) for q in L]
    m = f.form(V((-13, -8.6, 1), (0, -9.4), (11, -8.4, 1), (11, -13, 1), (22, -3, 1), (11.4, 6.6, 1), (11, 2.4, 1), (0, 1.6), (-14, 2.8, 1), (-11.4, -.4, 1), (-15, -3, 1), (-11.6, -5.6, 1)), WOOD, 3, .10, .22); f.stroke(V((-12, -3.6), (-2, -4), (9, -3.4)), WOOD[1], .6, m); f.stroke(V((9, -6), (14, -5)), WOOD[1], .5, m)
    for u, v, w in ((-8, -6.2, 3), (-3.4, -6.4, 2), (1, -6.2, 4), (-7, -1.2, 5), (1, -1, 3)): f.stroke(V((u, v), (u + w, v - .2)), CHAR[1], .55, m)          # what it said, crossed out
    q = V((0, -3.4))[0]; f.orb(q[0], q[1], 1.5, 1.5, CHAR, .3); q = V((20, -3))[0]; f.flat((np.hypot(X - q[0], Y - q[1]) < 3.4 + noise(X, Y, 3)) & m, CHAR[1])
    # the wick: a coil of rope that it unwinds to hop, burnt where the flame bites it
    z = p['coil']; C = p['rope'] and [G(q) for q in p['rope']] or [G(q) for q in ((18, -2), (3, -.8), (-14, -2.4), (-15, -7 * z), (-2, -9 * z), (11, -8.4 * z), (12, -12.6 * z), (2, -15 * z))] + [(bx - 1.4 * s, by + 3)]; m, a, d = f.limb(C, (1.8, 2.8, 3.1, 3.1, 3., 2.9, 2.9, 2.8, 2.3), ROPE, .10, n=110); ch = m & (a > .84); f.ink(ch, CHAR, .72 - 2. * (a - .84), .5)
    for n in range(26):                                            # its strands
        u = (n + .5) / 26; q, q1 = curve(C, u), curve(C, min(1, u + .012)); g = math.dist(q, q1) or 1; tx, ty = (q1[0] - q[0]) / g, (q1[1] - q[1]) / g; f.stroke([(q[0] + ty * 3 - tx * 1.5, q[1] - tx * 3 - ty * 1.5), (q[0] - ty * 3 + tx * 1.5, q[1] + tx * 3 + ty * 1.5)], ROPE[1] if u < .84 else CHAR[0], .5, m, 14)
    em = m & (a > .90) & (a < .97)
    if p['ember'] > .1: f.glow(np.where(em, .3 + .65 * p['ember'] * (.7 + .3 * math.sin(tau * 3 * t)), 0), AMBER)
    def arm(root, e, h, lo, call=None):                            # an arm of fire: thin where it is born, wide at the wrist
        a0 = T(root); e, h = G(e), G(h); w = math.atan2(h[1] - e[1], h[0] - e[0]); y = min(1, .42 + .58 * k); cs, sn = math.cos(w) * y, math.sin(w) * y; K = lambda u, v: (h[0] + u * cs - v * sn, h[1] + u * sn + v * cs); C = [a0, ((a0[0] + e[0]) / 2, (a0[1] + e[1]) / 2 + 1), e, ((e[0] + h[0]) / 2 - .5, (e[1] + h[1]) / 2), h]; m = tube(C, [v * y for v in (4.6, 3.2, 4.4, 4.6, 3.)], 44)[0]; way = 1 if h[0] < a0[0] else -1
        for n, (u, L, g) in enumerate(((.30, 7 * y, 2.6 * y), (.52, 11 * y, 3.4 * y), (.74, 9 * y, 3. * y))): q = curve(C, u); fl = 1.6 * math.sin(tau * (2 * t + n * .33)); m |= ring([(q[0] - g, q[1] - .5), (q[0] + g, q[1] - .5), (q[0] + g * .8 + way * 1.5, q[1] + L * .5), (q[0] + way * (4 + fl), q[1] + L + fl, 1), (q[0] - g * .4, q[1] + L * .55)])          # licks of flame that hang from it like a torn sleeve
        f.part(m, BLUE, .10 + .95 * depth(m, 5) + lo, .5)
        if call is None: return K, h
        f.form([K(-2, -4), K(3, -5.4), K(7.6, -4), K(8, 2), K(5, 5), K(-1, 4)], BLUE, 4, .26 + lo)
        for v, L in ((3.6, 4.4), (.9, 5.)): f.limb([K(5, v), K(8.6, v + .4), K(7.4, v + 2.6), K(4.4, v + 2.4)], [v_ * y for v_ in (1.8, 1.7, 1.5, 1.2)], BLUE, .26 + lo, n=16)
        q = call; f.limb([K(5, -2.6), K(9.6, -4.4), K(13.4 - 3.4 * q, -5.4 - 2.2 * q), K(16.6 - 9.4 * q, -5.6 - 1.4 * q + 1.)], [v_ * y for v_ in (2., 1.8, 1.5, .8)], BLUE, .32 + lo, n=22); f.limb([K(1, -3.6), K(3, -8), K(6.4, -9.6)], [v_ * y for v_ in (2., 1.6, .9)], BLUE, .2 + lo, n=14)
    if k > .12:
        if p['hold']: K2 = arm((19, -20), *p['a2'], -.18)
        # the flame, all in one go
        L = [wob(p['tip'] + (1,), 5) if q == 'tip' else wob(q, n) for n, q in enumerate(OUT)]; m = ring(P(*L)); D = depth(m, max(3, int(15 * k))); core = T((-2, -24)); hh = np.clip(1 - np.hypot((X - core[0]) / (30 * k), (Y - core[1]) / (46 * k)), 0, 1); lick = noise((X - bx) * .16 + 3 * math.sin(tau * t), (Y - by) * .10 + 6 * math.cos(tau * t), 5) - .5
        fire(m, .10 + .62 * D ** .72 + .42 * hh + .20 * lick * (Y < T((0, -34))[1])); f.norim |= m
        # locks inside: a second tongue that rises through the first
        for a_, b_, n in ((-10, -44, 0), (6, -50, 1)): q = T((a_, b_ - 2 * math.sin(tau * (2 * t + .3 * n)))); q0 = T((a_ - 3, b_ + 14)); f.stroke([q0, ((q[0] + q0[0]) / 2 - 2 * k, (q[1] + q0[1]) / 2), q], BLUE[4], .9 * k, m)
        # its face: holes with something that is not good will at the bottom
        o = p['eyes']; b = p['brow']; lk = p['look']
        for x, w, h_, sl in ((-11.6, 5.2, 6.4, .38), (3.6, 5.8, 6.8, -.36)):
            q = T((x, -31)); e = (np.hypot((X - q[0]) / (w * k), (Y - q[1]) / (h_ * k * max(.16, o))) < 1) & (Y - q[1] > -h_ * k * .72 + (sl * (1 + b) + p['r'] * .7) * (X - q[0])) & m; f.flat(grow(e) & m & ~e, BLUE[1]); f.flat(e, NAVY[0])
            if o > .3: u = (q[0] + lk * 1.5 * k, q[1] + .8 * k); f.glow(np.where((np.hypot((X - u[0]) / 2.1, (Y - u[1]) / 2.9) < max(.55, k)) & e, 1.05 - .22 * np.hypot(X - u[0] + .6, Y - u[1] + .8), 0), AMBER)
        j = p['mouth']; up = [(-17, -19.4), (-11, -16.4), (-4, -15), (4, -16), (11.4, -20.6)]; dn = [(10, -15 + 2 * j), (4, -10.4 + 6 * j), (-4, -8.6 + 8 * j), (-12, -11.6 + 5 * j)]; mo = ring(P(*[q + ((1,) if n in (0, 4) else ()) for n, q in enumerate(up)], *dn)) & m; f.flat(grow(mo) & m, BLUE[1]); f.flat(mo, NAVY[0])
        q = T((-3, -7.6 + 7 * j)); f.flat(mo & (np.hypot((X - q[0]) / (7 * k), (Y - q[1]) / (4.6 * k)) < 1), TONGUE[0] if j > .3 else NAVY[1])
        N = 7
        for n in range(N):
            a_ = curve(P(*up), (n + .5) / N); w = 2.1 * k; f.ink(poly([(a_[0] - w, a_[1] - 1.6), (a_[0] + w, a_[1] - 1.6), (a_[0], a_[1] + (3.2 + 1.6 * j) * k)]) & m, BLUE, np.full((H, W), .97), 0)
        f.stroke(P((-19, -20.6), (-17, -19), (-15.6, -20.6)), BLUE[1], .7 * k, m); f.stroke(P((10, -22), (12, -20), (13.6, -21.4)), BLUE[1], .7 * k, m)
        g = p['tg']
        if g > .02: a0 = T((-7, -12 + 5 * j)); f.limb([a0, (a0[0] - 12 * g, a0[1] + 3), (a0[0] - 24 * g, a0[1] - 2), (a0[0] - 36 * g, a0[1] + 3)], (4.2, 4.6, 3.8, 1.4), TONGUE, .1, n=40)
        arm((-18, -13), p['a1'][0], p['a1'][1], .04, p['a1'][2])
        if p['hold']:                                              # fingers, all round the stick
            K, h = K2; f.form([(h[0] - 2, h[1] - 5), (h[0] + 4, h[1] - 5.4), (h[0] + 6.4, h[1] - 1), (h[0] + 5, h[1] + 5), (h[0] - 1, h[1] + 5.4), (h[0] - 4, h[1])], BLUE, 4, .10); [f.stroke([(h[0] - .6, h[1] + v), (h[0] + 5.4, h[1] + v - .5)], BLUE[1], .55) for v in (-2.4, .4, 3.)]
    for x, y, o in p['lost']:                                      # only the eyes
        for d_, sl in ((-7.6, .4), (7.6, -.4)): f.eye(CX + x + d_, GROUND + y, 5., 5.4 * o, AMBER, 1., sl, NAVY[0], look=(-1.5, .5))
    f.mouth = T((-9, -11.5)); f.p = p; return f
def ghost(f, dx, dy, z, t=0., k=1.):                               # where it was a moment ago
    L = [((19 if q == 'tip' else q[0]) * k, (-74 if q == 'tip' else q[1]) * k) + tuple(q[2:] if q != 'tip' else (1,)) for q in OUT]; m = ring([(CX + dx + x + 1.5 * math.sin(tau * t + y * .1), GROUND - 23 + dy + y) + tuple(q) for x, y, *q in L]); e = m & ~grow(grow(f.solid)); d = depth(m, 9); f.glow(np.where(e & (BAYER < z), .16 + .5 * (1 - d), 0), WISP)
def idle(i):
    t, b, l, l2, l3 = sway(i); c = .5 + .5 * math.sin(tau * 2 * t - 1.2); dip = {15: .10, 16: .24, 17: .30, 18: .12, 19: -.05, 20: -.03}.get(i, 0)      # it calls with one finger, and now and then it almost goes out
    return figure(x=.6 * l, b=(1.4 * l, -23 - 1.4 * b), k=1 - dip, r=.03 * l, cv=-3 + 2.4 * l2, t=t, tip=(19 + 3. * l3, -74 + 1.5 * l2), a1=((-31 + l, -17 - b), (-39 + 1.2 * l2, -30 - 1.6 * l2), .1 + .85 * c), a2=((29 + .5 * l, -13 - .5 * b), (37.4, -25)), post=((41 - .6 * l, 0), (38 + .5 * l, -46)), sg=-.12 + .10 * math.sin(tau * 2 * t) * (1 if t < .5 else .3), eyes={16: .6, 17: .3, 18: .7, 7: .2, 8: .5}.get(i, .9), mouth=.35 + .10 * l2, coil=1 + .05 * b, ember=1.)
ZERO = idle(0).p
AT = steps(ZERO, None, dict(b=(4, -20), r=.08, k=.98, sq=.94, wide=1.05, cv=2, coil=.85, mouth=.12, brow=.7, tip=(21, -72), a1=((-24, -14), (-33, -25), .9), t=.1), dict(b=(9, -17), r=.20, k=1.04, sq=.90, wide=1.12, cv=7, coil=.7, mouth=.0, eyes=.75, brow=1., tip=(24, -68), a1=((-18, -20), (-24, -34), 1.), sg=.1, t=.2), dict(b=(12, -17), r=.30, k=1.10, sq=.92, wide=1.16, cv=10, mouth=.05, eyes=.55, tip=(25, -66), a1=((-14, -26), (-13, -42), 1.), sg=.25, t=.32),
    dict(b=(-12, -28), r=-.42, k=1.0, sq=1.12, wide=.92, cv=13, coil=1.25, mouth=1.0, eyes=1.1, tip=(26, -78), a1=((-34, -14), (-47, -10), 0.), a2=((22, -20), (37.4, -28)), sg=-.5, t=.42), dict(b=(-19, -29), r=-.55, k=.92, sq=1.08, wide=.95, cv=20, coil=1.3, mouth=1.25, eyes=1.15, tip=(28, -76), a1=((-38, -10), (-51, -5), 0.), a2=((14, -20), (37.4, -28)), sg=-.7, t=.52), dict(b=(-17, -28), r=-.44, k=.80, cv=9, mouth=1., t=.6, a1=((-34, -11), (-46, -8), .1), sg=-.3), dict(b=(-9, -25), r=-.18, k=.72, sq=1., wide=1., cv=0, coil=1.1, mouth=.55, eyes=.7, brow=.2, tip=(20, -72), a1=((-34, -16), (-41, -27), .3), a2=((23, -15), (37.4, -26)), t=.7, sg=.1), dict(b=(-3, -23), r=.02, k=.84, cv=1, coil=1., mouth=.4, eyes=.8, a1=((-31, -16), (-38, -28), .5), a2=((27, -13), (37.4, -25)), t=.8, sg=-.05), dict(b=(0, -23), r=0., k=.95, cv=-2, mouth=.35, brow=.4, t=.92, sg=-.12))
def attack(i):
    f = idle(0) if i == 0 else figure(**AT[i])
    if i in (4, 5, 6):                                             # the blue tongue: it licks, and it burns
        x, y = f.mouth; an = {4: 3.10, 5: 3.02, 6: 3.04}[i]; h = jet(x, y, an, {4: 34, 5: 74, 6: 78}[i], {4: 9, 5: 16, 6: 12}[i], i * .13, .42 if i == 6 else 0, {4: 1., 5: 1.3, 6: .7}[i], .26); f.glow(np.where(~f.solid | (X < x + 2) & (np.abs(Y - y) < 7), h, 0), WISP)
        if i == 5: e = (x + 70 * math.cos(an), y + 70 * math.sin(an)); f.glow(blast(e[0], e[1], 19, 1., 4) * ~f.solid, WISP); sparks(f, [(e[0] - 4 - 22 * math.cos(n * 1.7), e[1] + 26 * math.sin(n * 2.3 + 1), 1.1) for n in range(9)], WISP)
    return f
CT = steps(ZERO, None, dict(k=.9, sq=.94, mouth=.5, eyes=1., a1=((-29, -20), (-33, -36), 0.), t=.1, sg=.0), dict(k=.62, eyes=.6, b=(0, -21), coil=.9, a1=((-20, -16), (-26, -28), .4), a2=((23, -14), (37.4, -25)), mouth=.6, t=.2, sg=.4), dict(k=.30, eyes=.2, b=(0, -20), coil=.8, hold=0, a1=((-8, -20), (-12, -26), .5), mouth=.2, t=.3, sg=1.0), dict(k=0, hold=0, lost=((-2, -46, .9),), ember=.5, sg=1.8), dict(lost=((-32, -62, 1.),), ember=.35, sg=2.7), dict(lost=((22, -78, 1.),), sg=3.5, ember=.5), dict(lost=((-4, -52, .3),), sg=4.6, ember=.9), dict(k=1.16, sq=1.06, wide=1.02, lost=(), hold=1, ember=1., b=(0, -26), coil=1.15, eyes=1.15, mouth=.8, a1=((-34, -28), (-45, -44), 0.), a2=((29, -16), (37.4, -27)), sg=5.6, t=.75, tip=(16, -78)), dict(k=1.04, sq=1., wide=1., b=(0, -23), coil=1., eyes=1., mouth=.5, sg=6.3, a1=((-32, -19), (-41, -33), .2), t=.85, tip=(19, -74)), dict(k=1., eyes=.9, mouth=.38, sg=6.283 - .12, a1=((-31, -17), (-39, -30), .15), a2=((29, -13), (37.4, -25)), t=.94), None)
def cast(i):
    if i in (0, 11): return idle(0)
    f = figure(**CT[i])
    if i == 3: ghost(f, 0, 0, .62, .3)
    if i == 4: ghost(f, 0, 0, .40, .5); f.smoke([(CX + 6 * math.sin(n), GROUND - 27 - 7 * n, 3.6 - .5 * n, .9) for n in range(5)], seed=3)
    if i == 5: ghost(f, -30, -10, .55, .1, .86); ghost(f, 0, 0, .18, .6)
    if i == 6: ghost(f, 24, -24, .55, .4, .86); ghost(f, -30, -10, .22, .2, .86)
    if i == 7: ghost(f, 24, -24, .2, .5, .86); ghost(f, -2, 0, .6, .2)
    if i == 8:                                                     # and there it is again, as if nothing
        f.glow(blast(CX - 1, GROUND - 58, 60, .8, 3, 1.06) * (Y < GROUND - 8) * ~grow(grow(grow(f.solid))), WISP)
    if 8 <= i <= 9: sparks(f, [(CX + (40 + 8 * (i - 8)) * math.cos(n * 1.31), GROUND - 56 - (38 + 9 * (i - 8)) * math.sin(n * 1.31), 1.1 if n % 2 else .8) for n in range(9) if math.sin(n * 1.31) > -.7], WISP)
    return f
HT = steps(ZERO, dict(x=3, b=(6, -23), k=.92, r=.34, cv=16, sq=1.04, wide=.94, eyes=.22, brow=-.6, mouth=.8, tip=(30, -66), a1=((-20, -28), (-30, -40), 0.), a2=((31, -18), (39, -27)), post=((43, 0), (42, -46)), sg=.7, t=.15, coil=.9), dict(x=5, b=(10, -23), k=.80, r=.52, cv=23, eyes=.18, tip=(33, -62), a1=((-12, -34), (-20, -48), 0.), sg=1.1, post=((45, 0), (46, -45)), t=.3), dict(x=5, b=(7, -21), k=.76, r=.20, cv=6, sq=.95, wide=1.04, eyes=.6, mouth=.3, tip=(24, -70), a1=((-21, -14), (-29, -22), .8), a2=((29, -14), (38, -25)), post=((42, 0), (40, -46)), sg=.3, t=.45), dict(x=3, b=(3, -22), k=.86, r=-.06, cv=-6, sq=1., wide=1., eyes=.8, brow=1., mouth=.15, tip=(17, -74), a1=((-27, -15), (-35, -26), .7), sg=-.3, t=.6), dict(x=1, b=(1, -23), k=.95, r=0., cv=-1, brow=.8, mouth=.25, a1=((-30, -16), (-38, -29), .5), a2=((29, -13), (37.4, -25)), post=((41, 0), (38, -46)), sg=-.05, t=.75), dict(x=0, k=.99, cv=-3, brow=.5, eyes=.9, mouth=.35, t=.9, sg=-.12, tip=(19, -74)), None)
def hurt(i):
    f = idle(0) if i == 6 else figure(**HT[i])
    if i in (1, 2, 3): sparks(f, [(CX + 26 + 9 * i + 11 * math.cos(n * 2.1), GROUND - 74 + 5 * i + 20 * math.sin(n * 1.7), 1.1 if n % 2 else .8) for n in range(7)], WISP)
    return f
LIE = lambda z: ((18, -2), (3, -.8), (-14, -2.4), (-15, -6), (-2, -7.6), (9, -8 + z), (4, -13 + 5 * z), (-8, -15 + 6 * z), (-17 - 2 * z, -11 + 7 * z))      # the wick, letting itself fall
DT = steps(ZERO, dict(HT[0]), dict(HT[1]), dict(x=4, b=(4, -23), r=.05, cv=2, k=1.02, sq=1.06, wide=.95, eyes=1.1, brow=-.8, mouth=.7, tip=(20, -78), a1=((-24, -26), (-34, -38), 0.), a2=((29, -14), (38, -25)), post=((41, 0), (39, -46)), sg=.2, t=.3), dict(k=.84, sq=1., wide=1., eyes=1., mouth=.5, a1=((-24, -14), (-32, -26), .9), t=.42, b=(3, -22)), dict(k=.68, eyes=.9, a1=((-18, -14), (-26, -24), .1), hold=0, post=((41, 0), (52, -43)), sg=.4, t=.54, mouth=.35, cv=0), dict(k=.52, eyes=.8, a1=((-13, -15), (-20, -23), .9), post=((41, 0), (70, -30)), sg=.3, t=.66, mouth=.25, b=(2, -21)), dict(k=.38, eyes=.7, a1=((-9, -16), (-15, -22), .2), post=((41, 0), (84, -7)), sg=.05, t=.78, mouth=.2, b=(1, -20)), dict(k=.26, eyes=.6, a1=((-6, -17), (-11, -21), .9), post=((41, -1), (84, -5)), t=.9, mouth=.1, b=(0, -20)), dict(k=0, ember=.9, rope=LIE(-.4)), dict(ember=.6, rope=LIE(.6)), dict(ember=.35, rope=LIE(1.5)), dict(ember=.12))
def death(i):
    f = figure(**DT[min(i, len(DT) - 1)])
    if 8 <= i <= 13: q = i - 8; tip = DT[min(i, len(DT) - 1)]['rope'][-1]; f.smoke([(CX + 4 + tip[0] + 4 * math.sin(n * .9 + q * .8), GROUND + tip[1] - 5 - 8 * n - 2 * q, (4.4 - .5 * n) * (1 - .13 * q), .95) for n in range(6)], seed=2)
    if i == 6: dust(f, CX + 74, GROUND - 1, 5, 14, .7, 3)
    f.gone = {11: .10, 12: .27, 13: .47, 14: .68, 15: .90, 16: 9}.get(i, 0); return f
CLIPS = dict(idle=(idle, 24), attack=(attack, 10), cast=(cast, 12), hurt=(hurt, 7), death=(death, 17)); STRIKES = dict(attack=[5]); VOICE, LIGHT, BITS = 'frostwisp', WISP, BLUE
