"""Autómata Oxidado: one, strike; two, cover; three, strike twice. Four was in the manual, and the manual rusted first."""
import kit; CANVAS = (300, 176, 178, 154); kit.canvas(*CANVAS)
from kit import *
TEAL = ramp('0c1f28', '1c4148', '32706c', '5aa08c', '98ccaa', 'dcf0cc'); RUST = ramp('2a1016', '5e2618', '98441c', 'ce6e2a', 'f0a452'); IRON = ramp('12131e', '2e3446', '586274', '8f9aa6', 'cdd4d2'); BRASS = ramp('38200e', '855420', 'cc963a', 'f4da80'); BONE = ramp('4a4038', 'b8a684', 'f0e6c4'); HOLE = ramp('07060e', '1a1420', '32202a')
AMBER = ramp('5a2408', 'c86a14', 'ffbe3c', 'fff6cc'); ALARM = ramp('4a0a14', 'b81c20', 'ff5a3c', 'ffd0a0')
PALETTE = TEAL + RUST + IRON + BRASS + BONE + HOLE
DIGIT = {0: '111101101101111', 1: '010110010010111', 2: '111001111100111', 3: '111001111001111', 4: '101101111001001'}
#  b: where the box is and its turn (he does not bend: he is a cupboard); head: the lid with eyes; e, w, ha: the hose of the hammer arm (bend, wrist) and where the hammer looks; d: the oven door he uses as a shield, its turn (1 flat to us, 0 on edge) and roll; kn: elbow of that arm
#  hand: where that hose ends when it no longer holds the door; bits: screws in the air
#  num, roll: the counter; eye; dang: the eye that hangs; bulb: the lamp on his head; f1, f2: feet
BASE = dict(b=(0., 0., 0.), head=(0., 4., 0.), jaw=0., e=(-40., -66.), w=(-47., -25.), ha=1.57, d=(26., -34.), dw=.8, dr=0., kn=(34., -58.), num=1, roll=0., eye=1., dang=0., bulb=0., f1=(-13., 0.), f2=(14., 0.), brow=0., puff=0., hand=None, bits=(), steam=(), halo=0., t=0.)
def grain(m, fn):                                                 # noise, only where it is going to be seen
    out = np.zeros((H, W)); ys, xs = np.where(m.any(1))[0], np.where(m.any(0))[0]
    if len(ys): q = slice(ys[0], ys[-1] + 1), slice(xs[0], xs[-1] + 1); out[q] = fn(q)
    return out
def figure(**kw):
    p = dict(BASE); p.update(kw); f = Fig(); bx, by, br = p['b']; T = about((0, -24), br, (bx, by)); P = lambda *L: [(CX + q[0], GROUND + q[1]) + tuple(q[2:]) for q in (T(q) for q in L)]; G = lambda *L: [(CX + q[0], min(GROUND + .5, GROUND + q[1])) + tuple(q[2:]) for q in L]
    c0, s0 = math.cos(br), math.sin(br); ox, oy = P((0, -24))[0]; U, V = (X - ox) * c0 + (Y - oy) * s0, -(X - ox) * s0 + (Y - oy) * c0 - 24      # the box's own coordinates: the rust travels with it
    def plate(m, v, seed=0, amount=.5, u=None, w=None, r=TEAL):  # old paint: whole in the middle of the sheet, eaten from the edges, and the rust runs down from every wound
        u, w = (U, V) if u is None else (u, w); f.part(m, r, v); u, w = u + 0 * X, w + 0 * Y; n = grain(m, lambda q: noise(u[q] * .13 + seed * 9, w[q] * .11 + seed * 5, 5) * .62 + noise(u[q] * .42 + seed, w[q] * .20, 6) * .38); e = m & ~grow(m & ~grow(grow(~m)))
        z = m & ((n > 1 - amount) | e & (n > .92 - amount)); f.ink(z, RUST, v * .92 + .04 + .25 * (grain(m, lambda q: noise(u[q] * .6, w[q] * .6, 3)) - .5)); b = grow(z) & m & ~z; f.rgb[b & (grain(m, lambda q: noise(u[q] * .5, w[q] * .5, 9)) > .5)] = r[1]; return m
    def rivet(*L):
        for x, y in L: q = P((x, y))[0]; f.flat((np.abs(X - q[0]) < 1.) & (np.abs(Y - q[1]) < 1.), RUST[3]); f.flat((np.abs(X - q[0] - .5) < 1.) & (np.abs(Y - q[1] - 1.) < .5), TEAL[0])
    # legs: two short bellows of iron that end in irons for pressing clothes
    def leg(hip, g, lo):
        (hx0, hy0), (x, y) = P(hip)[0], G(g)[0]; pts = [(hx0, hy0), ((hx0 + x) / 2 + (2 if lo < 0 else -2), (hy0 + y - 7) / 2), (x, y - 7)]; f.limb(pts, (5.6, 6.4, 5.8), IRON, lo - .04, lambda q, d: .20 * np.sin(q * 21), n=40)
        m = f.form([(x - 15, y - 2), (x - 9, y - 7), (x - 4, y - 10), (x + 6, y - 10), (x + 8, y - 6), (x + 8, y + .5, 1), (x - 15, y + .5, 1)], TEAL, 4, lo + .04); plate(m, relief(m, 4) + lo + .04, 3 + int(lo > 0), .5, X - x, Y - y); f.stroke([(x - 13, y - .9), (x + 7, y - .9)], TEAL[0], .6)
    leg((13, -25), p['f2'], -.16)
    # the hammer arm: one hose of iron from the shoulder to the fist, that stretches like a hose
    a = P((-21, -66))[0]; e, w = G(p['e'])[0], G(p['w'])[0]; h = p['ha']; ch, sh = math.cos(h), math.sin(h); F = lambda *L: [(w[0] + u * ch - v * sh, min(GROUND + .5, w[1] + u * sh + v * ch)) + tuple(z) for u, v, *z in L]
    f.limb([a, ((a[0] + e[0]) / 2 - .06 * (w[1] - a[1]), (a[1] + e[1]) / 2 - 3), e, w], (6., 5.6, 5.4, 6.2), IRON, .02, lambda q, d: .30 * np.sin(q * 52) - .12, n=90)
    m = f.form(F((-5, -7.4), (2, -9), (5, -9), (5, 9), (2, 9), (-5, 7.4)), RUST, 3, .04); f.stroke(F((2, -9), (2, 9)), RUST[0], .7)
    m = ring(F((4, -12, 1), (8, -14), (23, -14), (26, -11, 1), (26, 11, 1), (23, 14), (8, 14), (4, 12, 1))); hu, hv = (X - w[0]) * ch + (Y - w[1]) * sh, -(X - w[0]) * sh + (Y - w[1]) * ch; plate(m, relief(m, 7) + .06, 7, .38, hu, hv)
    f.stroke(F((20.6, -13), (20.6, 13)), TEAL[0], .7); f.stroke(F((9, -13.4), (9, 13.4)), TEAL[0], .7)
    for v in (-8, 0, 8): q = F((14.8, v))[0]; f.orb(q[0], q[1], 1.7, 1.7, BRASS, .12)
    leg((-12, -25), p['f1'], .04)
    # the box: a kitchen range that somebody taught to stand up
    m = ring(P((-25, -66), (-23, -73), (-15, -76), (13, -77), (24, -74), (28, -66), (27, -44), (22, -28), (15, -23), (-13, -22), (-21, -27), (-26, -45))); plate(m, relief(m, 12) + .05 - .20 * np.clip((U - 13) / 5, 0, 1), 1, .44); body = m
    f.stroke(P((14.4, -76), (15.6, -60), (15, -40), (12, -23)), TEAL[0], .8); f.stroke(P((13, -75), (14.2, -60), (13.6, -40), (10.8, -24)), TEAL[4], .55)
    f.stroke(P((-24, -68), (-6, -70), (15, -70.4), (27, -67)), TEAL[0], .6); f.stroke(P((-24.6, -33), (-6, -31), (14, -31), (25, -34)), TEAL[0], .7)
    rivet(*[(x, -72.6 - .1 * x * 0) for x in (-18, -10, -2, 6)], *[(x, -27) for x in (-16, -8, 0, 8)], (20, -71), (19, -30))
    for k in range(3): f.stroke(P((18, -58 + 5 * k), (25, -58.6 + 5 * k)), HOLE[0], 1.)
    # the counter: a window of glass, a drum of numbers, and four lamps of which one is lit
    f.form(P((-18, -64), (-17, -66), (6, -67), (8, -65), (8, -47), (6, -45), (-16, -45), (-18, -47)), BRASS, 2, .02); z = poly(P((-14, -63), (4.6, -63.6), (4.6, -48.6), (-14, -48.6))); v = np.clip((V + 63) / 14.5, 0, 1); f.ink(z, BONE, .12 + .95 * np.sin(v * math.pi) ** .7, .3)
    cx, cy = P((-4.7, -56))[0]; cx, cy = int(round(cx)) - 4, int(round(cy)) - 7; n = p['num'] % 5; r_ = int(round(p['roll'] * 16))
    for g, o in ((n, -r_), ((n + 1) if n < 4 else 1, 16 - r_)):
        for k, bit in enumerate(DIGIT[g]):
            x, y, y2 = cx + k % 3 * 3, cy + (0, 2, 5, 7, 10)[k // 3] + 1 + o, cy + (2, 5, 7, 10, 12)[k // 3] + 1 + o
            if bit == '1': f.flat((X >= x) & (X < x + 3) & (Y >= y) & (Y < y2) & z, HOLE[1])
    f.stroke(P((-13.4, -48.8), (4.6, -48.8)), HOLE[0], .5, z); f.stroke(P((-12, -61), (-12, -52)), BONE[2], .6, z); lit_n = n if r_ < 9 else (n % 4) + 1
    for k in range(4):
        q = P((-14.6 + 6.6 * k, -39.4))[0]; f.orb(q[0], q[1], 2.7, 2.7, BRASS if k < 3 else RUST, -.12); d = np.hypot(X - q[0], Y - q[1]) / 1.9
        if k + 1 == lit_n: f.glow(np.where(d < 1, 1.05 - .4 * d * d, 0), AMBER if k < 3 else ALARM)
        else: f.flat(d < 1, HOLE[2])
    # shield arm and the oven door
    def shield():
        q0, k_, d_ = P((24, -66))[0], G(p['kn'])[0], G(p['d'])[0]; h_ = G(p['hand'])[0] if p['hand'] else (d_[0] + 2, d_[1]); f.orb(q0[0], q0[1], 7.6, 7.6, IRON, -.02)
        f.limb([q0, k_, h_], (5.4, 5.2, 5.), IRON, .02, lambda q, d: .30 * np.sin(q * 38) - .12, n=60)
        if p['hand']: f.form([(h_[0] - 6, h_[1] - 5), (h_[0] + 5, h_[1] - 5), (h_[0] + 6, min(GROUND, h_[1] + 5)), (h_[0] - 6, min(GROUND, h_[1] + 5))], RUST, 3, .02)
        a_ = p['dr']; w_ = p['dw']; D = lambda *L: [(d_[0] + (u * w_) * math.cos(a_) - v * math.sin(a_), min(GROUND + .5, d_[1] + (u * w_) * math.sin(a_) + v * math.cos(a_))) + tuple(z) for u, v, *z in L]; O = lambda r, o=0: [(r * math.cos(k * tau / 16) + o, r * math.sin(k * tau / 16)) for k in range(16)]
        if w_ < .95: f.form(D(*O(17.4, 4.5)), RUST, 3, -.2)
        m = ring(D(*O(17.4))); du, dv = X - d_[0], Y - d_[1]; plate(m, relief(m, 5) + .06, 12, .40, du, dv); f.stroke(D(*O(12.8), O(12.8)[0]), TEAL[0], .7, n=70)
        for k in range(8): q = D(*O(15.1)[k * 2:k * 2 + 1])[0]; f.flat((np.abs(X - q[0]) < 1.) & (np.abs(Y - q[1]) < 1.), RUST[3])
        z = ring(D((-8, -7), (-6, -8.6), (6, -8.6), (8, -7), (8, 0), (6, 1.6), (-6, 1.6), (-8, 0))); f.part(z, HOLE, np.full((H, W), .5)); g = np.clip(1 - np.hypot((X - d_[0]) / 11, (Y - d_[1] + 1) / 7), 0, 1); f.glow(np.where(z, g * (.62 + .5 * p['puff']), 0), FIRE)
        for u in (-4, 0, 4): f.stroke(D((u, -8), (u, 1)), IRON[1], .8)
        f.limb(D((-7, 7.6), (0, 8.6), (7, 7.6)), (1.4, 1.6, 1.4), BRASS, .14, n=20)
    # the head: a lid with two eyes that slides in the neck of the box. One of them gave up.
    hx_, hy_, hr = p['head']; N = about((-6, -76), hr, (hx_, hy_)); K = lambda *L: P(*[N(q) for q in L]); j = p['jaw'] * 6
    f.form(K((-18, -80), (8, -80)) + P((10, -75), (-19, -74)), IRON, 3, -.1)
    for v in range(1, 9): (a0, b0), (a1, b1) = P(N((-17.6, -80)), (-18.6, -74))[0:2], P(N((7.6, -80)), (9.6, -74))[0:2]; q = v / 9; n_ = math.hypot(b0[0] - a0[0], b0[1] - a0[1]) / 9; v_ = [(a0[0] + (b0[0] - a0[0]) * q, a0[1] + (b0[1] - a0[1]) * q), (a1[0] + (b1[0] - a1[0]) * q, a1[1] + (b1[1] - a1[1]) * q)]; n_ > 1.6 and f.stroke([v_[0], ((v_[0][0] + v_[1][0]) / 2, (v_[0][1] + v_[1][1]) / 2 + 1.6), v_[1]], IRON[0] if v % 2 else IRON[4], .8)
    f.form(K((-26, -79), (-27, -73 + j), (-24, -70 + j), (0, -70 + j), (4, -73 + j), (4, -80)), IRON, 4, .04, .2, 3)
    if j > 1: f.flat(poly(K((-24, -79), (-24, -76.6 + j), (0, -76.6 + j), (1, -79))), HOLE[0])
    m = ring(K((-26, -79), (-27, -86), (-22, -95), (-11, -99.6), (2, -97.6), (10, -90), (12, -80, 1), (-6, -77.6))); q = K((-8, -88))[0]; plate(m, relief(m, 9) + .08, 21, .36, X - q[0], Y - q[1]); head = m
    f.stroke(K((-26, -81.6), (-8, -80.2), (11.4, -82)), TEAL[0], .6); f.stroke(K((3, -97), (6.4, -90), (6.8, -81)), TEAL[0], .7)
    for x, y in ((9, -85), (-24, -84), (5, -93.6)): q = K((x, y))[0]; f.flat((np.abs(X - q[0]) < 1.) & (np.abs(Y - q[1]) < 1.), RUST[3])
    for k in range(5): f.slab(K((-24 + 5 * k, -79.4 + .3 * k), (-20.6 + 5 * k, -79.4 + .3 * k), (-20.8 + 5 * k, -75 + (k % 2)), (-23.8 + 5 * k, -75 + (k % 2))), BONE, .9 - .3 * (k == 2), .4)
    f.teeth(K((-23, -73.6 + j))[0], K((-1, -73.6 + j))[0], 5, -2.6, BONE, .8, .7)
    # near eye, with its lid of rust; the other one hangs by its cable
    q = K((-3.4, -88.6))[0]; f.orb(q[0], q[1], 6.6, 6.6, BRASS, .02); f.flat(np.hypot(X - q[0], Y - q[1]) < 5., HOLE[0]); ey = p['eye']; d = np.hypot(X - q[0] + 1.2, Y - q[1])
    if ey > .05: f.glow(np.where((np.hypot(X - q[0], Y - q[1]) < 4.7) & (np.abs(Y - q[1]) < 5 * ey), np.clip((1.12 - .10 * d) * (.35 + .75 * min(1, ey)), 0, 1), 0), AMBER); f.flat(np.hypot(X - q[0] + 1.6, Y - q[1]) < 1.3, HOLE[0])
    b = p['brow']; f.form(K((-10.4, -91.6 + 1.6 * b), (-9, -95.6), (-2, -97), (4, -94.4), (4.4, -91 - 1.4 * b), (-3, -92 + .4 * b)), RUST, 2, .06)
    q = K((-18.6, -88.6))[0]; f.orb(q[0], q[1], 5., 5.4, BRASS, -.04); f.flat(np.hypot((X - q[0]) / 3.6, (Y - q[1]) / 4) < 1, HOLE[0]); g = p['dang']; o_ = (q[0] - 8.6, q[1] + 1.4); z = (o_[0] - 1 + 17 * math.sin(g), min(GROUND - 4, o_[1] + 17 * math.cos(g)))
    f.limb([(q[0] - .6, q[1] + .6), (q[0] - 5, q[1] - 2.6), (o_[0] + 1.6 * math.sin(g), o_[1] + 1.6), ((o_[0] + z[0]) / 2 - 1, (o_[1] + z[1]) / 2), z], (1.1, 1.1, 1.1), RUST, .16, n=50); f.orb(z[0], z[1], 3.9, 3.9, BRASS, .06); f.flat(np.hypot(X - z[0] + .6, Y - z[1] - .3) < 2.7, BONE[2]); f.flat(np.hypot(X - z[0] + 1.2, Y - z[1] - .8) < 1.2, HOLE[0])
    # the lamp that says he is about to get to four
    f.form(K((-13, -98), (-12, -101), (0, -101), (1, -98)), IRON, 2, .06); q = K((-6, -103.6))[0]; m, _, _ = f.orb(q[0], q[1], 4.6, 4.8, RUST, -.02); u = p['bulb']
    if u > .05: d = np.hypot(X - q[0] + 1, Y - q[1] + 1); f.glow(np.where(m, np.clip(1.15 - .11 * d, 0, 1) * (.3 + .75 * u), 0), ALARM); f.glow(np.where(~f.solid, np.clip(.75 - d / 16, 0, 1) * u, 0), ALARM)
    else: f.flat(np.hypot(X - q[0] + 1.6, Y - q[1] + 2) < 1.1, RUST[4])
    shield()
    if p['halo'] > 0: d = np.hypot(X - CX - p['d'][0], Y - GROUND - p['d'][1]); f.glow(np.where(~f.solid & (np.abs(d - 26 - 10 * p['halo']) < 1.7 - .9 * p['halo']) & (noise(X * .3, Y * .3, 4) > .34), .75 - .3 * p['halo'], 0), AMBER)
    for k, (x, y) in enumerate(p['bits']):                          # nobody will miss them
        x, y = G((x, min(y, -1.5)))[0]; f.slab([(x - 2, y - 1.4), (x + 1, y - 2), (x + 2, y + 1), (x - 1, y + 1.6)], (BRASS, IRON, RUST)[k % 3], .75); f.flat((np.abs(X - x) < .6) & (np.abs(Y - y) < .6), HOLE[0])
    if p['steam']: f.smoke([(CX + x, GROUND + y, q, 1.) for x, y, q in p['steam']], SMOKE, over=False, seed=int(p['t'] * 20))
    f.p = p; return f
def idle(i):
    k, s = divmod(i, 6); sd = -1 if k % 2 else 1; a = (.2, 1.35, .86, 1.04, 1., 1.)[s]; b = sd * (2 * a - 1); four = k == 3          # he does not breathe: he ticks, and between tick and tick only what hangs moves
    t, l, l2, l3, _ = sway(i, 12); on = four and s in (1, 2, 4)
    return figure(num=k + 1, roll=.5 if s == 5 else 0, b=(.8 * b, -(1.6 if s == 1 else .4 if s == 2 else 0) - .7 * (four and s % 2), .022 * b), head=(.4 * b, 4 - (1. if s == 1 else 0) + .3 * l2, -.05 * b + .02 * l3), e=(-40 - 1.2 * b, -66 + .8 * l), w=(-47 + .4 * b, -25 - (3 if s == 1 else 1 if s == 2 else 0) * (sd > 0)), ha=1.57 + (.08 if s == 1 else 0) * (sd > 0), kn=(34 + .8 * b, -58 + .8 * l2), d=(26 + 1. * b, -34 + 1.1 * l2), dr=.06 * l3, dang=.10 * l2 + .22 * l3 * (1.5 if four else 1),
        eye={9: .5, 10: .08, 11: .5}.get(i, 1.) * (1.15 if four else 1), bulb=1. if on else 0., puff=.3 + .3 * l2, brow=.6 if four else 0., f1=(-13, -1.6 if s == 1 and sd < 0 else 0), f2=(14, 0))
AT = steps(BASE, None, dict(roll=.5, b=(2, 0, .05), head=(1, 3, .05), e=(-43, -72), w=(-50, -44), ha=2.1, d=(29, -36), kn=(37, -60), dang=.3), dict(roll=0., b=(6, 0, .12), head=(1, 2, .08), e=(-38, -100), w=(-22, -112), ha=-2.2, d=(33, -40), kn=(41, -62), dang=.6, brow=.6, puff=.6, f1=(-13, -2)), dict(b=(10, 1, .19), head=(2, 2, .06), e=(-20, -119), w=(10, -121), ha=-.7, d=(38, -44), kn=(45, -62), dr=.2, dang=.75, brow=1., puff=1., f1=(-14, -8)),
    dict(b=(-10, -6, -.12), head=(-3, 0, -.12), jaw=.7, e=(-36, -118), w=(-62, -112), ha=3.35, d=(24, -52), kn=(30, -72), dr=-.2, dang=-.7, f1=(-42, -9), f2=(4, -3), bulb=1., eye=1.15), dict(b=(-24, 5, -.24), head=(-5, 2, -.10), jaw=1.1, e=(-70, -78), w=(-93, -26), ha=1.66, d=(14, -48), kn=(20, -66), dr=-.3, dang=-.2, f1=(-46, 0), f2=(-1, 0), bulb=1.), dict(b=(-23, 3, -.21), head=(-3, 4, -.04), jaw=.5, e=(-72, -70), w=(-92, -27), ha=1.60, d=(16, -38), kn=(23, -60), dr=0., dang=.8, bulb=.4),
    dict(b=(-16, 0, -.10), head=(-1, 3, 0.), jaw=.1, e=(-64, -76), w=(-80, -44), ha=1.9, d=(20, -36), kn=(28, -60), dang=.4, bulb=0., f1=(-34, -6), f2=(3, 0), brow=.5, puff=.5), dict(b=(-7, 0, -.03), head=(0, 3, .03), e=(-50, -70), w=(-60, -34), ha=1.72, d=(24, -34), kn=(32, -58), dang=-.3, f1=(-20, 0), f2=(9, -3), brow=.2), dict(b=(-1, -1, .01), head=(0, 3, 0.), e=(-42, -67), w=(-49, -25), ha=1.57, d=(26, -34), kn=(34, -58), dang=.12, f1=(-13, 0), f2=(14, 0), brow=0., puff=0.))
def attack(i):
    f = idle(0) if i == 0 else figure(**AT[i])
    if i == 4: sweep(f, CX - 22, GROUND - 74, 78, 5.0, 3.3, 20, 1.)
    if i == 5: sweep(f, CX - 30, GROUND - 62, 88, 3.75, 2.75, 18, .8); f.glow(blast(CX - 92, GROUND - 4, 24, 1.05, 3, .55) * (~f.solid), FIRE); dust(f, CX - 92, GROUND - 1, 9, 34, 1.1, 2); sparks(f, [(CX - 92 + 30 * math.cos(j * 1.3), GROUND - 8 - 24 * abs(math.sin(j * 2.2)), 1.2) for j in range(7)])
    if i == 6: dust(f, CX - 92, GROUND - 2, 9, 40, .8, 2)
    return f
CT = steps(BASE, None, dict(num=1, roll=.5, b=(1, 1, .02), head=(0, 3, .04), d=(30, -42), kn=(39, -62), dw=.9, dang=.2), dict(num=2, roll=0., b=(3, 3, .05), head=(0, 5, .02), d=(22, -58), kn=(38, -76), dw=1., dr=-.3, e=(-41, -62), w=(-42, -25), dang=.4, eye=.8, brow=.5), dict(b=(4, 5, .02), head=(-1, 9, 0.), d=(-6, -56), kn=(20, -68), dw=1.05, dr=-.5, e=(-38, -58), w=(-36, -25), dang=.5, f1=(-16, 0), f2=(17, 0), puff=.5), dict(b=(4, 9, -.02), head=(-2, 11, 0.), d=(-25, -40), kn=(12, -47), dw=1.12, dr=0., e=(-30, -52), w=(-22, -25), dang=-.2, puff=.9, brow=1., eye=.7, f1=(-19, 0), f2=(20, 0)), dict(b=(5, 11, -.02), head=(-2, 12, 0.), d=(-27, -37), kn=(12, -43), puff=1.2, bulb=.6, halo=.15), dict(b=(5, 10, -.01), d=(-27, -38), halo=.5, puff=1.4, dang=.1), dict(b=(5, 11, -.02), d=(-26, -37), halo=.9, puff=1.2, bulb=0.),
    dict(b=(4, 9, 0.), head=(-1, 11, 0.), halo=0., puff=.9, dang=-.1, eye=1.), dict(b=(3, 5, .02), head=(0, 6, 0.), d=(-6, -52), kn=(22, -66), dw=1.02, dr=-.4, e=(-36, -60), w=(-36, -25), dang=.4, puff=.5, brow=.3, f1=(-16, 0), f2=(17, 0)), dict(num=2, roll=.5, b=(1, 0, .02), head=(0, 3, .02), d=(22, -44), kn=(36, -64), dw=.9, dr=-.1, e=(-40, -65), w=(-45, -25), dang=.3, puff=.2, f1=BASE['f1'], f2=BASE['f2']), None)
def cast(i): return idle(0) if i in (0, 11) else figure(**CT[i])
HT = steps(BASE, dict(num=3, roll=.6, b=(8, -3, .17), head=(6, -9, .30), jaw=1.2, eye=.35, brow=-.6, e=(-46, -80), w=(-52, -56), ha=2.3, d=(42, -46), kn=(44, -68), dr=.5, dang=-.9, f1=(-11, -6), bits=((-30, -84), (-36, -70), (22, -96)), bulb=1.), dict(num=0, roll=.3, b=(14, -1, .22), head=(9, -13, .42), e=(-42, -88), w=(-46, -66), ha=2.7, d=(50, -50), kn=(50, -70), dr=.8, dang=-1.3, f1=(-5, -9), f2=(18, 0), bits=((-42, -92), (-50, -66), (34, -108)), eye=.2), dict(num=2, roll=.4, b=(11, 0, .06), head=(4, -2, .10), jaw=.5, e=(-42, -72), w=(-44, -38), ha=1.9, d=(42, -38), kn=(46, -62), dr=.3, dang=.9, f1=(-4, 0), f2=(20, 0), bits=((-54, -70), (-64, -36), (46, -80)), bulb=0., eye=.6), dict(num=4, roll=.5, b=(7, 0, -.05), head=(1, 4, -.06), jaw=0., e=(-37, -66), w=(-42, -25), ha=1.57, d=(33, -32), kn=(40, -58), dr=0., dang=.7, bits=((-64, -30), (-74, -2), (56, -30)), brow=.8, f1=(-8, -3)),
    dict(num=1, roll=.6, b=(4, 0, .02), head=(0, 3, .03), dang=-.4, bits=((-70, -2), (60, -2)), eye=1., f1=(-11, 0), f2=(16, -2), w=(-45, -25)), dict(roll=0., b=(1, 0, -.01), head=(0, 3, 0.), dang=.2, bits=(), brow=.3, f1=(-13, 0), f2=(14, 0), w=(-47, -25), e=BASE['e'], d=BASE['d'], kn=BASE['kn']), None)
def hurt(i): return idle(0) if i == 6 else figure(**HT[i])
#  he dies in order: two, three, and four at last. The manual was right about four.
DT = steps(BASE, dict(HT[0]), dict(HT[1]), dict(HT[2], num=2, roll=0.), dict(num=3, roll=0., b=(6, 0, -.03), head=(0, 3, -.05), jaw=.1, eye=.9, brow=.4, e=(-42, -70), w=(-46, -25), ha=1.57, d=(33, -34), kn=(40, -60), dr=0., dang=.6, bits=(), f1=(-9, 0), f2=(19, 0)), dict(num=4, b=(5, -2, 0.), head=(0, 0, 0.), jaw=.4, eye=1.2, bulb=1., dang=-.3, puff=1.4), dict(b=(7, -1, .03), head=(1, -3, .04), jaw=.9, bulb=1.2, dang=.5, steam=((-14, -88, 7), (8, -88, 6))), dict(num=4, roll=.6, b=(4, 0, -.03), head=(6, -26, .35), jaw=1.3, eye=1.2, bulb=.5, dang=1.4, steam=((-10, -92, 13), (4, -84, 11), (-22, -80, 9), (16, -96, 9)), e=(-46, -76), w=(-52, -40), ha=2., hand=(38, -30), kn=(42, -56), d=(48, -30), dr=.6, bits=((-28, -96), (22, -104), (30, -84), (-34, -78))),
    dict(num=0, roll=0., b=(4, 10, .05), head=(9, -20, .7), jaw=.7, eye=.5, bulb=0., dang=.6, e=(-42, -44), w=(-50, -22), ha=1.57, hand=(42, -12), kn=(43, -40), d=(60, -18), dr=1.6, f1=(-24, 0), f2=(28, 0), steam=((-8, -86, 14), (8, -96, 11), (-20, -98, 8)), bits=((-44, -70), (38, -86), (48, -60), (-50, -44)), puff=.4), dict(b=(4, 20, .09), head=(1, 1, .16), jaw=1.1, eye=.35, dang=.2, e=(-44, -26), w=(-52, -20), hand=(42, -6), kn=(42, -24), d=(70, -18), dr=2.4, f1=(-34, 0), f2=(38, 0), steam=((2, -88, 11), (16, -102, 8)), bits=((-60, -20), (52, -40), (62, -2), (-62, -2)), puff=0.), dict(b=(4, 19, .06), head=(-2, 4, -.10), jaw=.5, eye=.2, dang=-.1, d=(76, -18), dr=2.9, steam=((8, -96, 8),), bits=((-68, -2), (62, -2), (-60, -2))), dict(b=(4, 20, .08), head=(-3, 6, -.16), jaw=.8, eye=.06, dang=.06, d=(78, -18), dr=3.1, steam=()), dict(eye=0.))
def death(i):
    f = figure(**{**DT[min(i, len(DT) - 1)], 't': i / 17})
    if i == 8: dust(f, CX + 4, GROUND - 1, 10, 44, 1.1, 3)
    if i == 9: dust(f, CX + 4, GROUND - 2, 10, 52, .7, 3)
    f.gone = {11: .10, 12: .27, 13: .47, 14: .68, 15: .90, 16: 9}.get(i, 0); return f
CLIPS = dict(idle=(idle, 24), attack=(attack, 10), cast=(cast, 12), hurt=(hurt, 7), death=(death, 17)); STRIKES = dict(attack=[5]); VOICE, LIGHT, BITS = 'automaton', AMBER, RUST
