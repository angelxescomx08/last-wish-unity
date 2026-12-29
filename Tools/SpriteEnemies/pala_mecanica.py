"""Excavadora con Hambre: the bucket is its head, the arm its neck, and the cabin, where somebody used to sit, its stomach. It has been left without earth."""
import kit; CANVAS = (330, 196, 204, 176); kit.canvas(*CANVAS)
from kit import *
YEL = ramp('34140e', '84420e', 'd2851a', 'f7c02e', 'ffe77c', 'fffbdc'); TRAK = ramp('08070e', '1c1b28', '363548', '5c5b72', '9694a8'); STEEL = ramp('242a40', '66728e', 'aebccc', 'f4f8f8'); EARTH = ramp('1e0e14', '4a2820', '7c4a30', 'b07c4c', 'dcb07c'); PIT = ramp('07050a', '1c0e12', '3c1c18'); GLASS = ramp('0c1c2c', '1e4250', '3e7a82', 'a8dcd4'); CARD = ramp('7e4038', 'e8d8b4', 'fffbee'); BACK = ramp('5a1430', 'b83048', 'f08070'); LAMP = ramp('8a2c08', 'f89020', 'ffe06a', 'fffdf0'); HOT = ramp('5a0e14', 'c42c18', 'ff7a22', 'ffd05a', 'fff6cc')
PALETTE = YEL + TRAK + STEEL + EARTH + PIT + GLASS + CARD + BACK
#  neck: three points from its shoulder to the wrist (from the feet); hr: the turn of its head; op: how far it opens its jaws; tr: how much the tracks have run; gulp: where the mouthful is on its way down; fill: how much there is in the stomach; load: earth in its mouth; heat: the engine; flap: the lid of the exhaust; off: the light that goes out of its lamps; slip: the track that comes off
BASE = dict(x=0., y=0., lean=0., sq=1., wide=1., neck=((-12., -72.), (-16., -80.), (-21., -67.)), hr=-.04, op=.36, tr=0., gulp=-1., fill=.6, load=0., heat=.35, flap=0., eyes=.9, brow=.5, look=(-1.5, .6), off=0., slip=0., beacon=0.)
def figure(**kw):
    p = dict(BASE); p.update(kw); f = Fig(); at = bend(p['x'], p['y'], p['lean'], p['sq'], p['wide'], tall=60); P = lambda *L: [at(q) for q in L]; ux, uy = X - CX - p['x'], Y - GROUND
    wear = noise(ux * .15 + 11, uy * .15, 31) + .35 * noise(ux * .55, uy * .55, 32); fx = CX + p['x']
    def paint(m, R, lo=0., much=1.03, grime=wear):
        v = relief(m, R) + lo + .07 * (noise(ux * .3, uy * .3, 3) - .5); f.part(m, YEL, v); z = m & (grime > much); f.ink(z, EARTH, v + .02, .4); return m
    # the tracks: a chain of plates round five wheels
    sl = p['slip']; T = [(-24, -8), (-19, -16), (-8, -17.6), (14, -17.6), (33, -17), (42, -10), (40, -2), (31, 0), (10, 0), (-12, 0), (-21, -2)]; T = [(x + (3 * sl if x > 30 else 0), y + (5 * sl if y < -15 and -10 < x < 40 else 0)) for x, y in T]; m = ring([(fx + a, GROUND + b) for a, b in T]); f.part(m, TRAK, relief(m, 5) + .02); inn = m & ~grow(grow(grow(grow(~m)))); f.flat(inn, TRAK[0])
    C = curve([(fx + a, GROUND + b) for a, b in T + T[:1]], np.linspace(0, 1, 400)); D = np.concatenate([[0], np.cumsum(np.hypot(*np.diff(C, axis=0).T))]); n_ = 26
    for k in range(n_):
        s = ((k / n_ + p['tr'] / 100.) % 1.) * D[-1]; x, y = np.interp(s, D, C[:, 0]), np.interp(s, D, C[:, 1]); x2, y2 = np.interp((s + 2) % D[-1], D, C[:, 0]), np.interp((s + 2) % D[-1], D, C[:, 1]); g = math.atan2(y2 - y, x2 - x); a, b = (X - x) * math.cos(g) + (Y - y) * math.sin(g), -(X - x) * math.sin(g) + (Y - y) * math.cos(g); e = (np.abs(a) < 1.7) & (b > -1.7) & (b < 3.6) & (Y < GROUND + .5); f.ink(e & (b < 2.8), TRAK, .74 - .16 * (y > GROUND - 8) - .06 * b, .2); f.flat((np.abs(a - 2.4) < .6) & (b > -1.4) & (b < 3.4) & m, TRAK[0])
    for k, x in enumerate((-13, -1, 10, 21, 31)):
        r = 5.8 if k in (0, 4) else 4.6; q = (fx + x, GROUND - 8.6 + (.8 if k in (1, 2, 3) else 0)); f.orb(q[0], q[1], r, r, TRAK, .22); f.orb(q[0], q[1], r * .52, r * .52, YEL, -.02); g = -p['tr'] * .28 + k; [f.flat(np.hypot(X - q[0] - r * .74 * math.cos(g + j * tau / 3), Y - q[1] - r * .74 * math.sin(g + j * tau / 3)) < .7, TRAK[0]) for j in range(3)]
    f.form(P((-6, -16), (32, -16), (30, -22), (-4, -22)), TRAK, 3, .12)
    # the exhaust, that is its other end
    a = at((35, -44)); b = at((35.6, -62)); f.limb([a, ((a[0] + b[0]) / 2, (a[1] + b[1]) / 2), b], (3., 2.8, 3.4), TRAK, .22, n=24); f.orb(b[0], b[1], 3.6, 1.6, PIT, 0); g = p['flap']; f.limb([(b[0] + 3.4, b[1] - .4), (b[0] + 3.4 - 6.4 * math.cos(g), b[1] - .8 - 6.4 * math.sin(g))], (1.1, 1.3), TRAK, .3, n=12); f.vent = (b[0], b[1] - 2)
    # the house: cabin in front, engine behind, and the counterweight with its stripes
    m = ring(P((-9, -20, 1), (-10.4, -44), (-6, -60, 1), (21, -61.4, 1), (25.6, -47, 1), (40, -45.6), (45.4, -39), (46, -27), (43, -20, 1))); paint(m, 9, .02); house = m; q = at((0, 0)); w = (ux > at((36, -30))[0] - CX - p['x']) & m & ~grow(~m); f.ink(w & (((ux + uy) % 9) < 4.5), TRAK, .22 + .3 * relief(m, 9)); f.stroke(P((35.6, -45.6), (36, -20.4)), YEL[0], .7, m); f.stroke(P((25.4, -46), (25.6, -21)), YEL[0], .7, m); f.stroke(P((-6, -59.4), (20.4, -60.6)), YEL[5], .8, m)
    for k in range(4): z = P((28, -40.4 + 4.4 * k), (33.6, -40.6 + 4.4 * k), (33.6, -38 + 4.4 * k), (28, -37.8 + 4.4 * k)); f.flat(poly(z), PIT[0]); h = p['heat']; f.glow(poly(z) * (.16 + .70 * h * (.7 + .5 * noise(X * .3, Y * .3 + p['tr'], 6))) * (h > .05), HOT)
    # the stomach: what it has eaten is seen through the glass
    W0 = P((-6.4, -54.6, 1), (17.8, -55.8, 1), (21.8, -45), (21.8, -29.6, 1), (-7, -29.6, 1)); gl = ring(W0); f.part(gl, GLASS, .30 + .010 * (at((0, -30))[1] - Y), line=YEL[0]); gi = gl & ~grow(~gl); fl = p['fill']
    if fl > .02:
        def card(x, y, g, red):
            q = at((x, y)); c, s = math.cos(g), math.sin(g); u, v = (X - q[0]) * c + (Y - q[1]) * s, -(X - q[0]) * s + (Y - q[1]) * c; m = (np.abs(u) < 4.6) & (np.abs(v) < 6.4) & gi; f.flat(grow(m) & gi, PIT[0]); f.flat(m, CARD[1]); f.flat(m & (np.abs(u) < 3.2) & (np.abs(v) < 5), (BACK if red else CARD)[1 if red else 2]); f.flat(m & (np.abs(u) + np.abs(v) * .7 < 2.1), (BACK[2] if red else BACK[1]))
        top = lambda x: -30 - 15 * fl - 2.4 * math.sin(x * .5); [card(x, top(x) - 1.6 - 1.6 * (k % 2), g, k % 2 == 0) for k, (x, g) in enumerate(((1, -.4), (12, .5), (17.6, -.2)))] if fl > .3 else None
        z = [(-7, -29), (-7, top(-6) + 2)] + [(x, top(x) + (1.6 if x % 4 else 0)) for x in range(-4, 23, 3)] + [(22, -29)]; m = ring(P(*z)) & gi; f.ink(m, EARTH, .46 + .5 * (noise(ux * .3, uy * .3, 17) - .5) + .012 * (at((0, -30))[1] - Y), .6); [f.part((np.hypot((X - q[0]) / 3.2, (Y - q[1]) / 2.4) < 1) & gi, EARTH, .70 - .1 * (Y - q[1])) for q in P((-1, -33), (8, -35), (15, -32.4))]
    f.flat(gi & (np.abs(ux + uy * .55 + 26.4) < 1.5), GLASS[3]); f.flat(gi & (np.abs(ux + uy * .55 + 22.4) < .6), GLASS[2]); f.stroke(P((8.4, -55), (8, -29.8)), YEL[2], 1.1, gl)
    q = at((12, -61.6)); f.slab([(q[0] - 4.4, q[1] + .8), (q[0] + 4.4, q[1] + .8), (q[0] + 3.6, q[1] - 1.6), (q[0] - 3.6, q[1] - 1.6)], TRAK, .7); f.orb(q[0], q[1] - 3.2, 3.2, 3.6, BACK, .1); bc = p['beacon']; f.glow((np.hypot((X - q[0] + 1.6 * math.cos(bc)) / 2.6, (Y - q[1] + 3.6) / 2.8) < 1) * (.36 + .5 * max(0, math.cos(bc))) * (1 - p['off']), HOT)
    # the neck: one arm of plate, that bends as no machine bends
    a0 = at((-3, -40)); N = [a0] + [(fx + a, GROUND + b - p['y']) for a, b in p['neck']]; t = np.linspace(0, 1, 34); K = curve(N, t); G = np.gradient(K, axis=0); L_ = np.hypot(G[:, 0], G[:, 1]) + 1e-6; nx, ny = -G[:, 1] / L_, G[:, 0] / L_; wd = np.interp(t, (0, .16, .45, .8, 1), (7.4, 8.4, 7.2, 5.6, 5.2)); gu = p['gulp']
    if gu >= 0: wd = wd + 6. * np.exp(-((t - 1 + gu) / .085) ** 2)
    pt = lambda k, o: (float(np.interp(k, t, K[:, 0]) + np.interp(k, t, nx) * o), float(np.interp(k, t, K[:, 1]) + np.interp(k, t, ny) * o))
    def ram(A, B_, k0): M_ = (A[0] + (B_[0] - A[0]) * k0, A[1] + (B_[1] - A[1]) * k0); f.limb([M_, B_], (1.5, 1.5), STEEL, .20, n=16); f.limb([A, M_], (3., 3.), TRAK, .20, n=20); [f.orb(q[0], q[1], 2.4, 2.4, TRAK, .3) for q in (A, B_)]
    ram(at((-7, -27)), pt(.40, -5.4), .58)
    m = poly([(K[k, 0] + nx[k] * wd[k], K[k, 1] + ny[k] * wd[k]) for k in range(34)] + [(K[k, 0] - nx[k] * wd[k], K[k, 1] - ny[k] * wd[k]) for k in range(33, -1, -1)]) | (np.hypot(X - a0[0], Y - a0[1]) < 7.4); ga = noise(X * .15 + 3 - p['x'] * .15, Y * .15, 33) + .3 * noise(X * .5, Y * .5, 34); paint(m, 4, .06, 1.0, ga); neck = m
    for o in (-.42, .42): f.stroke([pt(k, o * np.interp(k, t, wd)) for k in np.linspace(.08, .92, 9)], YEL[1], .72, m, 80)
    for k in (.20, .34, .62, .76): q = pt(k, 0); f.flat(np.hypot(X - q[0], Y - q[1]) < 1.5, YEL[0]); f.flat(np.hypot(X - q[0] + .5, Y - q[1] + .5) < .8, YEL[4])
    f.orb(a0[0], a0[1], 4.8, 4.8, TRAK, .18); f.orb(a0[0], a0[1], 2., 2., STEEL, .2); ram(pt(.46, 7.6), pt(.93, 6.4), .62)
    # the head: a bucket above, a bucket below, and between them everything that fits
    wr = (float(K[-1, 0]), float(K[-1, 1])); hr, op = p['hr'], p['op']
    def J(q, g, o=(0, 0)): c, s = math.cos(hr + g), math.sin(hr + g); return (wr[0] + o[0] + q[0] * c - q[1] * s, wr[1] + o[1] + q[0] * s + q[1] * c) + tuple(q[2:])
    gu_, gd = op * .30, -op * .75; U = lambda *L: [J(q, gu_) for q in L]; V = lambda *L: [J(q, gd) for q in L]; sv, cv_ = math.sin(hr), math.cos(hr); ha = ga
    dn = ring(V((5, 1), (3, 10), (-8, 17), (-22, 18.6), (-34, 15), (-42, 7.4, 1), (-37, 6.6), (-20, 8.4), (-6, 4))); mouth = ring([*U((-3, 0), (-20, -3), (-36, 0)), *V((-37, 8), (-20, 11), (-4, 8))]); f.flat(mouth, PIT[0]); f.ink(mouth & (noise(X * .2, Y * .2, 9) > .62), PIT, .5, 0)
    ld = p['load']
    if ld > .05:                                                      # the mouthful
        q = J((-22, 6 - 2 * ld), gd * .6); m = f.form([*V((-6, 8), (-20, 10), (-36, 7)), *[J((-38 + 6.6 * k, -2 - 8 * ld * math.sin(math.pi * (k + .6) / 5.4) + 2 * (k % 2)), gd * .5) for k in range(5)]], EARTH, 5, .08, .5)
        for z, c, r in (((-28, -4 - 5 * ld), .2, 3.4), ((-15, -3 - 6 * ld), .3, 2.8)): z = J(z, gd * .5); f.orb(z[0], z[1], r, r * .8, EARTH, c)
    for k in range(5): x = -9 - 6.4 * k; f.slab(V((x + 2.6, 8.4 + .01 * x), (x - 2.6, 8.4), (x - 1.6, 1.6 - .3 * k), (x + .4, 1.4 - .3 * k)), STEEL, .78 - .05 * (4 - k))
    paint(dn, 5, -.10, 1.0, ha); f.stroke(V((0, 9), (-10, 14), (-24, 15.4), (-36, 11)), YEL[1], .6, dn); [f.flat(np.hypot(X - z[0], Y - z[1]) < .9, YEL[0]) for z in V((-4, 9.4), (-16, 13), (-28, 13.4))]
    # its eyes are two headlamps bolted on the bucket: first the one that is further away
    def lamp(x, y, r, n):
        q = J((x, y), gu_); f.limb([J((x + 1, y + r + 4), gu_), q], (3, 3), TRAK, .15, n=10); f.orb(q[0] + 1.2, q[1], r + 2, r + 1.6, TRAK, .16); f.orb(q[0], q[1], r + .9, r + .8, STEEL, .06); f.flat(np.hypot(X - q[0], Y - q[1]) < r, PIT[0]); o = p['eyes']; f.eye(q[0], q[1], r - .3, r - .4, LAMP, o * (1 - .85 * p['off']) + .05, n * (.12 + .34 * p['brow']) + (hr + gu_) * .8, PIT[0], look=p['look'], k=1 - .55 * p['off']); f.flat((np.hypot((X - q[0] - p['look'][0]) / 1.5, (Y - q[1] - p['look'][1]) / 2.2) < 1) & (o > .3), PIT[0])
        b = p['brow']; f.form([J(z, gu_) for z in ((x - (r + 2.4) * n, y - r * .7 - .8 * b), (x - r * .6 * n, y - r - 2.8), (x + r * .7 * n, y - r - 2.4), (x + (r + 2.6) * n, y - r * .45 + 2 * b), (x + r * .8 * n, y - r * .55 + 1.8 * b), (x - .5 * n, y - r * .8 + .5 * b))], YEL, 2, .16)
    lamp(-27.5, -24, 5.6, 1)
    up = ring(U((7, -4), (5, -13), (-6, -20.4), (-20, -22), (-33, -18), (-42, -8), (-45.4, 1.6, 1), (-41, 1.2), (-24, -2.4), (-8, 1.6), (2, 5)))
    for k in range(6): x = -11 - 6.3 * k; z = -.6 - 1.4 * math.sin(math.pi * k / 5.6); f.slab(U((x + 2.9, z - 1), (x - 2.9, z - 1), (x - 1.8, z + 7.6 + (k == 5) * 1.4), (x + .3, z + 8 + (k == 5) * 1.4)), STEEL, .95 - .05 * (5 - k))
    paint(up, 7, .06, 1.02, ha); f.stroke(U((-6, -3.4), (-22, -6.6), (-38, -4)), YEL[1], .7, up); f.stroke(U((-10, -18), (-22, -19.4), (-32, -15.6)), YEL[5], .8, up)
    lx = (X - wr[0]) * math.cos(hr + gu_) + (Y - wr[1]) * math.sin(hr + gu_); ly = -(X - wr[0]) * math.sin(hr + gu_) + (Y - wr[1]) * math.cos(hr + gu_); st = up & (ly > -5.6 + 2.2 * np.sin(np.clip((-lx - 4) / 36, 0, 1) * math.pi) * -1) & (lx < -3) & ~grow(~up); f.ink(st & (((lx + ly * 1.0 + 200) % 8) < 4), TRAK, .30)
    [f.flat(np.hypot(X - z[0], Y - z[1]) < 1., YEL[0]) for z in U((-3, -14), (-14, -15.4), (-38, -10))]; q = J((-37, -6.4), gu_)
    lamp(-13.6, -23.4, 6.6, -1); q = J((0, 0), 0); f.orb(q[0], q[1], 5.4, 5.4, TRAK, .20); f.orb(q[0], q[1], 2.2, 2.2, STEEL, .2)
    f.p = p; f.J = J; f.tip = J((-34, 8), gd * .5); f.wr = wr; return f
def puff(f, k, n=5, r=1., sm=SMOKE):                                 # a cough from the exhaust
    x, y = f.vent; f.smoke([(x + 1.2 + 2.2 * j * (.5 + .12 * k) + 1.4 * math.sin(j * 1.7 + k), y - 4 - 5.4 * j - 2.6 * k, (2.2 + .9 * j) * r, .95) for j in range(n)], sm, seed=3)
def clods(f, L, r=EARTH):                                            # earth in the air
    for x, y, q in L: y = min(GROUND - q * .6, GROUND + y); f.part((np.hypot((X - CX - x) / q, (Y - y) / (q * .8)) < 1), r, .66 - .12 * (Y - y) / q + .1 * (noise(X * .5, Y * .5, 4) - .5))
def idle(i):
    t, b, l, l2, l3 = sway(i); ch = {1: .30, 2: .10, 3: .34, 4: .08, 5: .30, 6: .04, 7: .02, 8: .02, 9: .08}.get(i, .36 + .05 * l3); g = (i - 6) / 9 if 6 <= i <= 15 else -1; up = math.sin(math.pi * (i - 5) / 11) if 5 < i < 16 else 0; q = .5 * math.sin(tau * 6 * t)          # it chews what is left, swallows, and brings it up again, as cows do
    f = figure(neck=((-12 + .6 * l + 3 * up, -72 - .7 * b), (-16 + 1.4 * l2 + 5 * up, -80 - 1.3 * b - 3 * up), (-21 + 1.8 * l3 + 5 * up, -67 - 1.4 * b - 6 * up)), hr=-.04 + .05 * l3 + .30 * up, op=ch, sq=1 + .008 * b, y=0, lean=.35 * q, tr=0, gulp=g, load=.32 * (1 - i / 9) if i < 7 else .32 * (i - 18) / 6 if i > 18 else 0., flap=.12 + .10 * q + (.8 if i in (18, 19) else .4 if i == 20 else 0), heat=.35 + .12 * math.sin(tau * 3 * t), eyes={10: .5, 11: .1, 12: .5, 18: 1.05}.get(i, .9 - .2 * up), beacon=tau * t * 2, fill=.60 + (.06 if i in (15, 16) else .03 if i == 17 else 0))
    if 18 <= i <= 22: puff(f, i - 18, 3, 1 - .14 * (i - 18))
    return f
ZERO = idle(0).p
AT = steps(ZERO, None, dict(x=4, lean=2, tr=-4, neck=((-9, -73), (-12, -86), (-18, -76)), hr=.08, op=.24, brow=.8, heat=.5, load=0.), dict(x=9, lean=5, sq=.96, tr=-9, neck=((-3, -72), (0, -90), (-6, -86)), hr=.28, op=.62, brow=1.1, eyes=.7, heat=.75, flap=.7), dict(x=11, lean=7, sq=.94, tr=-11, neck=((2, -70), (11, -88), (4, -95)), hr=.44, op=1.05, brow=1.2, eyes=.6, heat=1., flap=1.2), dict(x=-13, lean=-7, sq=1.03, tr=14, neck=((-23, -78), (-46, -90), (-63, -74)), hr=-.24, op=1.42, brow=1., eyes=1.1, look=(-2, 1.4), heat=.9, flap=.9), dict(x=-24, lean=-9, sq=.95, wide=1.02, tr=25, neck=((-27, -68), (-52, -66), (-60, -39)), hr=-.58, op=-.04, brow=1.4, eyes=.7, load=0., heat=.7, flap=.3), dict(x=-24, lean=-6, sq=.97, neck=((-26, -68), (-50, -68), (-59, -43)), hr=-.44, op=.30, load=1., eyes=.8, flap=.5), dict(x=-17, lean=2, sq=1., wide=1., tr=18, neck=((-18, -76), (-34, -84), (-43, -68)), hr=.10, op=.26, load=.9, brow=.7, eyes=.9, look=(-1.5, .6), heat=.5), dict(x=-8, lean=1, tr=9, neck=((-10, -76), (-15, -89), (-22, -82)), hr=.52, op=.10, load=.2, gulp=.18, eyes=.45, brow=.3), dict(x=-1, lean=0, tr=1, neck=((-12, -73), (-16, -82), (-21, -70)), hr=.06, op=.05, load=0., gulp=.72, eyes=.9, brow=.5, heat=.4, flap=.2, fill=.72))
def attack(i):
    f = idle(0) if i == 0 else figure(**AT[i])
    if i in (2, 3): puff(f, i - 2, 4)
    if i == 4: puff(f, 1, 6, 1.1); dust(f, CX + 24, GROUND - 1, 6, 20, .9, 3)
    if i in (5, 6):
        k = i - 5; x, y = CX - 118, GROUND - 14
        if not k: f.glow(blast(x, y, 24, 1.15, 4) * ~f.solid, LAMP)
        dust(f, CX - 112, GROUND - 1, 11, 34 + 8 * k, 1.35 - .4 * k, 3, EARTH[1:]); clods(f, [(-116 + math.cos(a) * d * (1 + .5 * k), -16 - math.sin(a) * d * (1 + .3 * k) + 9 * k * k, q) for a, d, q in ((.4, 34, 2.6), (.9, 44, 3.4), (1.4, 38, 2.4), (1.9, 46, 3.2), (2.4, 38, 2.8), (2.9, 34, 2.2))]); puff(f, 1 + k, 4, .9)
    if i in (7, 8): clods(f, [(-98 + 22 * (i - 7), -30 + 20 * (i - 7), 2.4), (-86 + 16 * (i - 7), -22 + 18 * (i - 7), 1.9)])
    return f
CT = steps(ZERO, None, dict(neck=((-12, -70), (-21, -76), (-27, -61)), hr=-.18, op=.2, load=0., brow=.8, heat=.5, sq=.98), dict(neck=((-12, -65), (-23, -68), (-27, -52)), hr=-.52, op=.06, heat=.7, eyes=.7, brow=1., sq=.96), dict(neck=((-13, -61), (-25, -63), (-28, -46)), hr=-.86, op=.0, heat=.85, eyes=.5, flap=.5), dict(neck=((-13, -60), (-25, -61), (-27, -44)), hr=-.98, op=-.03, heat=1.1, eyes=1.05, brow=1.3, sq=.94, wide=1.02, lean=-1, flap=1.2, beacon=0), dict(lean=1, sq=.96, heat=1.25, beacon=1.6), dict(lean=-1, sq=.94, heat=1.3, beacon=3.1), dict(lean=1, sq=.96, beacon=4.7), dict(lean=-1, sq=.95, heat=1.15, beacon=6.2), dict(lean=0, sq=.98, wide=1., neck=((-13, -64), (-24, -68), (-28, -52)), hr=-.55, op=.04, heat=.8, flap=.6, eyes=.9, brow=.9), dict(sq=1., neck=((-14, -70), (-22, -77), (-29, -63)), hr=-.18, op=.24, heat=.5, flap=.2, brow=.6, load=.2), None)
def cast(i):
    if i in (0, 11): return idle(0)
    f = figure(**CT[i]); x, y = f.vent
    if 4 <= i <= 8:                                                # it idles, and the whole floor notices
        k = i - 4; e = ~f.solid
        for n, (u, h) in enumerate(((-3, 32), (3, 25), (0, 40))): f.glow(tongue(x + 1 + u, y + 2, h * (1 - .10 * abs(k - 2)) * (1 + .16 * math.sin(k * 2.1 + n * 2)), 6.4, 6 + 2 * math.sin(k + n), k * .31 + n * .4, 3) * e, HOT)
        for n in range(3): d = np.hypot((X - CX - 28) / 1.0, (Y - GROUND + 34) * 1.05); an = np.arctan2(Y - GROUND + 34, X - CX - 28); f.glow(np.where((np.abs(d - 33 - 8 * n - 2.6 * (k % 3) - .9 * np.sin(an * 26)) < 1.1) & (np.abs(an + .15) < .72) & e & (Y < GROUND - 1), .84 - .2 * n, 0), HOT)
        dust(f, CX + 8, GROUND - 1, 9, 44, .8, 5 + k); sparks(f, [(x - 4 + (n * 13 + i * 7) % 18, y - 18 - (n * 11 + i * 9) % 34, 1.1) for n in range(6)], HOT)
    elif i in (2, 3, 9): puff(f, i % 3, 4)
    return f
HT = steps(ZERO, dict(x=7, lean=8, sq=.98, neck=((-8, -76), (-8, -92), (-20, -90)), hr=.46, op=1.05, eyes=.2, brow=-.5, load=0., tr=-6, flap=1.2, heat=.6), dict(x=12, lean=10, neck=((-5, -76), (-1, -92), (-13, -96)), hr=.62, op=1.2, eyes=.14, tr=-10), dict(x=11, lean=1, sq=.95, wide=1.02, neck=((-14, -72), (-26, -78), (-31, -60)), hr=-.24, op=.5, eyes=.6, brow=.3, flap=.4), dict(x=7, lean=-3, sq=.99, wide=1., neck=((-16, -72), (-28, -78), (-37, -62)), hr=-.12, op=.12, eyes=.85, brow=1.3, tr=-6), dict(x=3, lean=1, sq=1., neck=((-13, -73), (-20, -83), (-28, -72)), hr=.08, op=.36, brow=1., tr=-2, flap=.2), dict(x=1, lean=0, neck=((-12, -72), (-17, -80), (-22, -67)), hr=-.02, op=.28, brow=.7, tr=-1, eyes=.9, load=.2), None)
def hurt(i):
    if i == 6: return idle(0)
    f = figure(**HT[i])
    if i < 3: clods(f, [(-52 - 10 * n - 5 * i, -84 + 10 * i * i + 6 * n, 2.6 - .4 * n) for n in range(3)]); puff(f, i, 3)
    return f
DT = steps(ZERO, dict(HT[0]), dict(HT[1]), dict(x=11, lean=2, sq=.98, neck=((-12, -74), (-20, -84), (-30, -76)), hr=.10, op=.7, eyes=1.1, brow=-.7, flap=1.3, heat=.8, tr=-10, look=(0, 0)), dict(lean=-2, neck=((-14, -70), (-25, -76), (-33, -62)), hr=-.20, op=.3, flap=.2, heat=.4, off=.35), dict(lean=2, neck=((-12, -74), (-22, -84), (-32, -74)), hr=.14, op=.75, flap=1.4, heat=.7, off=.0), dict(lean=-1, neck=((-17, -66), (-34, -68), (-44, -50)), hr=-.34, op=.4, flap=.1, heat=.25, off=.4, sq=.96), dict(lean=-2, neck=((-20, -56), (-42, -48), (-54, -31)), hr=-.30, op=.2, heat=.12, off=.55, sq=.93, wide=1.02, slip=.5), dict(lean=-1, neck=((-19, -50), (-41, -41), (-55, -29)), hr=.04, op=.72, heat=.05, off=.3, eyes=1., slip=1., fill=.35, load=.6, sq=.92), dict(neck=((-19, -49), (-41, -40), (-55, -26)), hr=.0, op=.52, fill=.12, load=.2, off=.6, eyes=.7), dict(op=.46, fill=.05, load=0., off=.8, heat=0., eyes=.45, neck=((-19, -49), (-41, -39), (-55, -25))), dict(off=1., eyes=.1, beacon=3.1))
def heap(f, k):                                                      # what it had eaten, and it was not only earth
    m = f.form([(CX - 108 - 10 * k, GROUND), (CX - 98 - 6 * k, GROUND - 5 * k), (CX - 84, GROUND - 8 * k), (CX - 68, GROUND - 5 * k), (CX - 56, GROUND)], EARTH, 4, .08, .5)
    for x, y, g, c in ((-104, -5, -.30, 0), (-84, -9, .22, 1), (-68, -6, -.12, 0)):
        x, y = CX + x - 5 * k, GROUND + y * k; q = [(x - 6 + 2 * g, y - 1.6 - 5 * g), (x + 4, y - 3 + 3 * g), (x + 7, y + 1.6 + 5 * g), (x - 3, y + 3 - 3 * g)]; f.slab(q, CARD, .5, line=EARTH[0]); z = [(x + (a - x) * .62, y + (b - y) * .62) for a, b in q]; f.flat(poly(z), BACK[1] if c else CARD[2]); f.flat(np.abs(X - x) + np.abs(Y - y) * 1.6 < 1.8, BACK[2] if c else BACK[1])
def death(i):
    f = figure(**DT[min(i, len(DT) - 1)])
    if i in (2, 4): puff(f, 0, 5, 1.2); sparks(f, [(f.vent[0] - 6 + (n * 7) % 14, f.vent[1] - 4 - (n * 5) % 14, 1.1) for n in range(4)], HOT)
    if i in (3, 5): puff(f, 2, 3, .8)
    if i in (6, 7): dust(f, CX - 60, GROUND - 1, 10, 42, 1.2 if i == 6 else .7, 6)
    if i >= 7: heap(f, min(1, .45 + .28 * (i - 7)))
    f.gone = {11: .10, 12: .27, 13: .47, 14: .68, 15: .90, 16: 9}.get(i, 0); return f
CLIPS = dict(idle=(idle, 24), attack=(attack, 10), cast=(cast, 12), hurt=(hurt, 7), death=(death, 17)); STRIKES = dict(attack=[5]); VOICE, LIGHT, BITS = 'hellengine', LAMP, YEL
