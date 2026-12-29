"""Reina de los Carámbanos: a very old lady who wears the roof of her palace. Kiss her hand. It is what everybody did, and there they still are."""
import kit; CANVAS = (404, 242, 262, 216); kit.canvas(*CANVAS)
from kit import *
PLUM = ramp('180828', '40134e', '772470', 'b24490', 'ea8cb8'); WOOL = ramp('2e1420', '74351e', 'bf7426', 'f0b244', 'ffe79a'); SKIN = ramp('221c44', '4c4684', '7c80bc', 'aab4de', 'dfe8f8'); SNOW = ramp('4c5a86', '8fa3c8', 'c9d8ec', 'f0f8fc', 'ffffff')
TILE = ramp('0e1624', '1d3644', '35606a', '5c9490', '9acbb8'); ICE = ramp('123c78', '2b86c4', '6ed0ee', 'c0f6ff', 'ffffff'); BRICK = ramp('2c1218', '7a3428', 'c0664a', 'eaa680'); LIPS = ramp('3c0420', 'a01048', 'e8407c', 'ffa8c0'); EYE = ramp('0a4848', '1cae92', '90f8c8', 'f6fff0'); ROD = ramp('1c1c38', '5c628c', 'a8b4d0', 'eef4fc')
PALETTE = PLUM + WOOL + SKIN + SNOW + TILE + ICE + BRICK + LIPS + ROD
#  head, hat: place and turn (the hat's, over the head); ic: how long the icicles of the eaves are; e, w: elbow and wrist of the near arm; ha: how the hand hangs; dr: how much the fingers droop; lip: where the mouth of the sleeve hangs
#  hold: she has the sceptre in that hand (gk: how far along it), if not it waits behind her: rod, its middle and where the point looks; far: elbow, wrist and turn of the other arm, when it is seen; pout: the kiss; froze: how far the ice has gone from her cheek; palace: how much of it there is
BASE = dict(x=0., y=0., lean=0., sq=1., wide=1., head=(0., 0., 0.), hat=(0., 0., 0.), ic=1., e=(-15., -47.), w=(-43., -56.), ha=.06, dr=1., lip=(3., 24.), hold=False, gk=0., rod=(37., -60., 2.12), far=None, pout=.3, jaw=0., eyes=.62, brow=0., hem=0., braid=0., smoke=0., drip=1., froze=0., palace=0., lamp=1., back=False)
def icicle(f, x, y, l, w=2.2, dx=0., r=None, lo=.12):
    if l > 1.5: f.form([(x - w, y - 1), (x + w, y - 1), (x + w * .5 + dx * .5, y + l * .5), (x + dx, y + l, 1), (x - w * .5 + dx * .5, y + l * .5)], r or ICE, 2, lo)
def spear(f, x, y, l, w, a=math.pi / 2, k=1.):                     # an icicle of the great ones; x, y: its point
    c, s = math.cos(a), math.sin(a); Q = lambda *L: [(x - u * c - v * s, y - u * s + v * c) + tuple(z) for u, v, *z in L]
    m = f.form(Q((0, 0, 1), (l * .4, w * .45), (l * .75, w * .8), (l, w), (l + 3, w * .3), (l + 1, -w * .5), (l, -w), (l * .7, -w * .75), (l * .4, -w * .5)), ICE, 5, .06, .14); f.stroke(Q((l * .12, 0), (l * .5, w * .16), (l * .95, w * .4)), ICE[4], .7, m); f.stroke(Q((l * .3, -w * .2), (l * .8, -w * .45)), ICE[1], .6, m)
def sceptre(f, c0, a):                                             # one end is a snow globe with a house inside; the other is what it is for
    c, s = math.cos(a), math.sin(a); Q = lambda *L: [(c0[0] + u * c - v * s, c0[1] + u * s + v * c) + tuple(z) for u, v, *z in L]
    f.limb(Q((-26, 0), (12, 0)), (1.9, 2.1), ROD, .06, lambda q, d: .22 * np.sin(q * 46), n=40); m = f.form(Q((10, -3.4), (24, -2.6), (42, 0, 1), (24, 2.6), (10, 3.4)), ICE, 3, .10); f.stroke(Q((12, -.6), (34, -.2)), ICE[4], .6, m)
    f.limb(Q((11, -4.6), (9, 0), (11, 4.6)), (1.8, 2.2, 1.8), WOOL, .12, n=14); f.limb(Q((-24, -5), (-26.6, 0), (-24, 5)), (1.7, 2.6, 1.7), WOOL, .10, n=14)
    z = Q((-34, 0))[0]; g, nx, ny = f.orb(z[0], z[1], 8.2, 8.2, ICE, -.22); f.flat(g & (Y > z[1] + 3.6), SNOW[3]); f.slab([(z[0] - 3, z[1] + 4), (z[0] - 3, z[1] - .6), (z[0] + 3, z[1] - .6), (z[0] + 3, z[1] + 4)], BRICK, .7); f.slab([(z[0] - 4.4, z[1] - .4), (z[0], z[1] - 4.4), (z[0] + 4.4, z[1] - .4)], SNOW, .9)
    for u, v in ((-4.4, -4), (4.6, -3.2), (1.6, -6), (-5.4, 1)): f.flat((np.abs(X - z[0] - u) < .55) & (np.abs(Y - z[1] - v) < .55), SNOW[4])
    f.stroke([(z[0] - 5.6, z[1] - 1.4), (z[0] - 4.4, z[1] - 4.6), (z[0] - 1.6, z[1] - 6.4)], ICE[4], .7); return z
def figure(**kw):
    p = dict(BASE); p.update(kw); f = Fig(); at = bend(p['x'], p['y'], p['lean'], p['sq'] * .935, p['wide'], tall=95, dip=.05); P = lambda *L: [at(q) for q in L]; hm = p['hem']; D = lambda *L: [at((q[0] + hm * max(0, 1 + q[1] / 62),) + tuple(q[1:])) for q in L]
    # the floor under her has not been a floor for a long time
    z = ball(CX + p['x'] * .8 + 4, GROUND + .8, 56, 4.4)[0] & (Y < GROUND + 3); f.ink(z, ICE, .46 + .3 * (noise(X * .09, Y * .8, 4) - .5) - .06 * (Y - GROUND), .5); f.flat(z & (np.abs((X - CX) * .5 + (Y - GROUND) * 2.2 + 7 * noise(X * .1, Y * .3, 8)) % 17 < .9), ICE[4])
    if not p['hold']: sceptre(f, at(p['rod'][:2]), p['rod'][2] + .010 * p['lean'])
    def hand(b, d, lo, dr, grip):                                  # long, cold, and always held out
        c, s = math.cos(d), math.sin(d); B = lambda *L: [(b[0] + u * c - v * s, b[1] + u * s + v * c) for u, v in L]; mid = 1 if c > 0 else -1; k_ = 1.3
        f.limb(B((-9, 0), (1, 0)), (3.4, 3.), SKIN, lo, n=12)
        if grip:
            f.form(B((0, -4), (6, -5.4), (10, -3), (10.4, 3), (6, 5.4), (0, 4)), SKIN, 4, lo + .1)
            for v in (-3, -.6, 1.8, 4.2): f.limb(B((4.4, v), (9.4, v), (8, v + 1.2)), (1.6, 1.7, 1.2), SKIN, lo + .14, n=12)
            return
        f.form(B((0, -4), (7, -6), (14, -5), (16, .6), (12, 4.6), (3, 4.4)), SKIN, 4, lo + .08); f.limb(B((-3, -4.6), (-2, 0), (-3, 4.6)), (2.6, 3., 2.6), WOOL, lo + .04, n=14)
        sg = 1 if mid < 0 else -1                                  # down is down, whichever way she holds it
        for k, (u, v) in enumerate(((13., 3.4 * -sg), (14.6, 1.2 * -sg), (14.6, -1.4 * -sg), (13., -3.8 * -sg))):
            q = B((u, v))[0]; a1 = d + (.45 * dr - .22 * (k - 1.5)) * -sg; a2 = d + (1.2 * dr - .20 * (k - 1.5)) * -sg; l1, l2 = 8. - .6 * abs(k - 1.5), 8.6 - .8 * abs(k - 1.5); m1 = (q[0] + l1 * math.cos(a1), q[1] + l1 * math.sin(a1)); m2 = (m1[0] + l2 * math.cos(a2), m1[1] + l2 * math.sin(a2)); f.limb([q, m1, m2], (2.1, 1.8, 1.2), SKIN, lo + .16 - .06 * (3 - k), n=18, line=SKIN[0]); f.stroke([m2, (m2[0] + 3.4 * math.cos(a2), m2[1] + 3.4 * math.sin(a2))], LIPS[2], .9, np.ones((H, W), bool))
            if k == 2: r = (q[0] + 3.4 * math.cos(a1), q[1] + 3.4 * math.sin(a1)); R_ = r
        q = B((3, 3.4 * -sg))[0]; f.limb([q, B((10, 8 * -sg))[0], B((15, 9.4 * -sg))[0]], (2.1, 1.8, 1.2), SKIN, lo, n=14)
        f.orb(R_[0], R_[1] - 1, 3.6, 3.3, LIPS, .16); f.flat((np.abs(X - R_[0] + 1) < .8) & (np.abs(Y - R_[1] + 2) < .8), SNOW[4])
    def sleeve(s0, e, w, L, lo, back):
        u1, u2 = math.hypot(e[0] - s0[0], e[1] - s0[1]) or 1, math.hypot(w[0] - e[0], w[1] - e[1]) or 1; n1, n2 = (-(e[1] - s0[1]) / u1, (e[0] - s0[0]) / u1), (-(w[1] - e[1]) / u2, (w[0] - e[0]) / u2); g = 1 if n2[1] < 0 or (abs(n2[1]) < .2 and n2[0] > 0) else -1; v = lambda a, n, k: (a[0] + n[0] * k * g, a[1] + n[1] * k * g)
        f.form(P(v(s0, n1, 8), v(e, n1, 6.2), v(w, n2, 4), v(w, n2, -3), (w[0] + L[0], w[1] + L[1]), (w[0] + L[0] + 6, w[1] + L[1] + 3), (w[0] * .45 + e[0] * .55 + L[0] * .8, w[1] * .45 + e[1] * .55 + L[1] * .62), v(e, n1, -9), v(s0, n1, -11)), PLUM, 7, lo, .06)
        f.stroke(P(v(s0, n1, -2), v(e, n1, -2.4), ((w[0] + e[0]) / 2 + L[0] * .5, (w[1] + e[1]) / 2 + L[1] * .5)), PLUM[0], .9); f.stroke(P(v(s0, n1, 3.6), v(e, n1, 2.6), v(w, n2, 1.4)), PLUM[4], .6)
        M = P(v(w, n2, 4), v(w, n2, -3), (w[0] + L[0], w[1] + L[1]), (w[0] + L[0] + 6, w[1] + L[1] + 3)); f.limb(M, (1.9, 2.1, 2.1, 1.8), WOOL, lo + .06, n=26); [icicle(f, q[0], q[1] + 1.4, l, 1.6, p['braid'] * .4) for q, l in ((M[2], 6), (M[3], 8), (((M[2][0] + M[3][0]) / 2, (M[2][1] + M[3][1]) / 2), 4))]
    if p['far']:
        e2, w2, h2 = p['far'][:3]; sleeve((-2, -72), e2, w2, p['far'][3] if len(p['far']) > 3 else (5, 13), -.14, True); hand(at(w2), h2, -.10, p['far'][4] if len(p['far']) > 4 else .4, False)
    # one mass from the hump to the hem
    m = f.form(D((-10, -82), (-20, -70), (-19, -56), (-10, -45), (-13, -30), (-22, -13), (-33, -.5, 1), (-14, .5), (8, -.5), (28, .5), (49, -.5, 1), (39, -14), (31, -32), (31, -58), (25, -80), (10, -88)), PLUM, 14, .02, .06)
    for a, b, c, k in (((-2, -44), (-7, -22), (-14, -3), 0), ((6, -42), (4, -20), (2, -2), 1), ((15, -42), (15, -20), (18, -2), 0), ((23, -40), (26, -20), (33, -3), 0)): f.stroke(D(a, b, c), PLUM[k], 1.2); f.stroke(D((a[0] + 1.8, a[1]), (b[0] + 1.8, b[1]), (c[0] + 1.8, c[1])), PLUM[3], .6)
    bd = [D((-21.4 + 6. * k, -9.6 + .4 * (k % 2)))[0] for k in range(11)]; f.limb(bd, (2.9, 2.9), WOOL, -.06, n=60)          # embroidered by hand, in years with nothing else to do
    for k, q in enumerate(bd[:-1]): z = ((q[0] + bd[k + 1][0]) / 2, (q[1] + bd[k + 1][1]) / 2); f.flat(np.abs(X - z[0]) + np.abs(Y - z[1]) < 2.3, PLUM[1] if k % 2 else LIPS[2])
    for k in range(13): q = D((-28 + 6 * k, -2.4))[0]; f.orb(q[0], min(GROUND - .4, q[1] + .8), 4.2, 2.4 + (k % 2) * .8, SNOW, .02 + .05 * (k % 3), line=SNOW[0])
    # apron front, frozen stiff
    f.form(D((-7, -46), (4, -44), (5, -26), (4, -15), (-9, -14), (-17, -16), (-11, -30)), SNOW, 6, -.08, .08); [f.stroke(D((a, -43), (b, -30), (c, -16)), SNOW[1], .7) for a, b, c in ((-3, -6, -11), (1, 0, -3))]; f.stroke(D((-15, -19), (-6, -17.4), (4, -18)), LIPS[2], .7)
    # the shawl, crossed over the hump, with frost for a fringe
    F = ((-9, -52), (-2, -45), (6, -40), (15, -38), (24, -41), (31, -47)); [icicle(f, q[0], q[1], l, 1.8, p['braid'] * .7) for q, l in zip(P(*F), (6, 8, 10, 9, 8, 7))]
    m = f.form(P((-10, -82), (4, -92), (18, -91), (29, -80), (35, -62), (32, -46), (18, -38), (5, -40), (-7, -49), (-11, -64)), WOOL, 11, -.02, .12); q0 = at((8, -92)); d = np.hypot(X - q0[0], (Y - q0[1]) * 1.05); an = np.arctan2(Y - q0[1], X - q0[0]); w = d + 1.5 * np.abs(((an * 9) % 2) - 1); f.ink(m, WOOL, relief(m, 11) - .02 + .13 * np.sin(w * 2.1), .5)
    for r, c in ((20, PLUM[2]), (23, PLUM[1]), (33, LIPS[2]), (42, PLUM[2]), (45, PLUM[1])): f.flat(m & (np.abs(w - r) < 1.), c)
    hump, knit = m, w
    f.ink(m & (noise(X * .3, Y * .3, 9) > .60) & (Y < q0[1] + 13), SNOW, .8 - .02 * (X - q0[0]), .5)               # snow, on the shoulders: nobody has brushed it off
    def near():
        if p['hold']:
            w = p['w']; b, a = at(w), at(p['e']); d = math.atan2(b[1] - a[1], b[0] - a[0]); t = (b[0] + 6 * math.cos(d), b[1] + 6 * math.sin(d)); sa = p['rod'][2]; sceptre(f, (t[0] + p['gk'] * math.cos(sa), t[1] + p['gk'] * math.sin(sa)), sa); sleeve((6, -70), p['e'], w, p['lip'], .08, False); hand(b, d, .02, 0, True)
        else: sleeve((6, -70), p['e'], p['w'], p['lip'], .08, False); hand(at(p['w']), math.pi + p['ha'], .02, p['dr'], False)
        F = ((-3, -59), (4, -55.6), (11, -53), (17, -57)); [icicle(f, q[0], q[1] - 1, l, 1.7, p['braid'] * .7) for q, l in zip(P(*F), (6, 8, 7, 5))]      # the end of the shawl, over her shoulder
        m = ring(P((-5, -80), (8, -90), (22, -84), (26, -70), (21, -57), (11, -51, 1), (2, -56), (-7, -61), (-10, -70))); u = hump | m; e = grow(m) & ~m & f.solid & (Y > at((0, -73))[1]) & (X < at((23, 0))[0]); f.rgb[e] = WOOL[0]; f.lit &= ~m; f.ink(m, WOOL, relief(u, 11) - .02 + .13 * np.sin(knit * 2.1), .5); [f.flat(m & (np.abs(knit - r) < 1.), c) for r, c in ((20, PLUM[2]), (23, PLUM[1]), (33, LIPS[2]))]; k = m & grow(grow(e)); f.flat(k & grow(e), LIPS[2]); f.flat(k & ~grow(e), PLUM[1])
    if p['palace'] > .03: near(); T, br = face(f, p, at); palace(f, p['palace'], at((-20, -78)), p); roof(f, p, T, br)
    elif p['back']: near(); T, br = face(f, p, at); roof(f, p, T, br)
    else: T, br = face(f, p, at); roof(f, p, T, br); near()
    if p['froze'] > 0:                                             # what she touches turns to ice: herself too
        q = at((-20, -78)); g = f.solid & (np.hypot(X - q[0], (Y - q[1]) * .9) + 9 * noise(X * .15, Y * .15, 3) < 150 * p['froze']); lum = f.rgb.astype(float) @ np.array([.30, .55, .15]) / 255; f.lit &= ~g; f.ink(g, ICE, .10 + .92 * lum, .5)
    f.p = p; return f
def face(f, p, at):
    z0 = at((-16 + p['head'][0], -81 + p['head'][1])); hr = p['head'][2] + .009 * p['lean']; hc, hs = math.cos(hr), math.sin(hr); Q = lambda *L: [(z0[0] + q[0] * hc - q[1] * hs, min(GROUND + .6, z0[1] + q[0] * hs + q[1] * hc)) + tuple(q[2:]) for q in L]; ht = about((0, -12), p['hat'][2], p['hat'][:2]); T = lambda *L: Q(*[ht(q) for q in L]); j = p['jaw'] * 6; br = p['braid']
    # neck, out of the hump like a hook, and the hair that is left
    n0 = at((8, -78)); f.limb([n0, ((n0[0] + z0[0]) / 2 + 3, (n0[1] + z0[1]) / 2 + 6), Q((3, 5))[0]], (9, 7, 6.4), SKIN, -.18, n=20)
    f.form(Q((-2, -15), (9, -15), (16, -8), (17, 2), (12, 9), (5, 5), (4, -6)), SNOW, 5, -.06, .1); [f.stroke(Q((a, -12), (a + 3, -4), (a + 1, 5)), SNOW[1], .7) for a in (7, 11)]
    h = f.form(Q((-10, -18), (-15.4, -9), (-14.4, 1), (-14, 8), (-18.4, 14 + j), (-22, 13 + j), (-21.6, 18 + j), (-14, 21 + j * .9), (-3, 16 + j * .5), (5, 8), (9, -3), (8, -14), (0, -20)), SKIN, 8, .04, .08)
    # eyes that have looked down on four dynasties
    e = p['eyes']; b = p['brow']
    for x, y, w, sl in ((-12.2, -6.6, 3.4, .40), (.2, -4.2, 4.7, -.34)):
        q = Q((x, y))[0]; f.flat((np.hypot((X - q[0]) / (w + 1.2), (Y - q[1]) / 4.6) < 1) & h, PLUM[1])
        if e > .1: f.eye(q[0], q[1] + .4, w, 4.2, EYE, e + .2, sl * (.3 + b) + hr * .7, SKIN[0], look=(-1., .8), cut=h); f.flat((np.abs(X - q[0] + 1.4) < .9) & (np.abs(Y - q[1] - 1.1) < 1.9 * e) & h, SKIN[0])
        if e < .95: f.form(Q((x - w - 1., y - 1. + (1 - e) * 1.8), (x, y - 5.4), (x + w + 1.2, y - 2.6), (x + w + 1.6, y + (1 - e) * 1.6), (x, y - 2.4 + 4.6 * (1 - e)), (x - w - .6, y + .4 + (1 - e) * 1.8)), PLUM, 2, .24, cut=f.solid)      # the lids, painted
        if x > -5: [f.stroke(Q((u, y - 1 + 2.6 * (1 - e)), (u + 2.2, y - 4. + 2. * (1 - e))), SKIN[0], .6) for u in (x + 2, x + 4.4)]
    f.stroke(Q((-15.4, -11 + 2 * b), (-12, -13.6 + 1.6 * b), (-8.4, -11.4 + 2.6 * b)), SNOW[4], .9); f.stroke(Q((-4.4, -10.6 + 2.6 * b), (.6, -14 + b), (7.4, -11 - b)), SNOW[4], 1.)
    q = Q((3.4, 5))[0]; f.flat((np.hypot((X - q[0]) / 4.4, (Y - q[1]) / 3) < 1) & h & CHECK, LIPS[2]); f.stroke(Q((-5.4, 8.6), (-3, 12), (-6, 15.4)), SKIN[1], .7); f.stroke(Q((6, 0), (8, 1.4)), SKIN[1], .55); q = Q((-3.4, 11))[0]; f.flat((np.abs(X - q[0]) < .8) & (np.abs(Y - q[1]) < .8), PLUM[1])
    # mouth: painted small, in the shape of a kiss
    o = p['pout']
    if j > 1.4: f.flat(ring(Q((-18, 10.4), (-18.4, 12 + j), (-12, 14.4 + j), (-7, 12 + j * .5), (-9, 9.4))), SKIN[0]); f.teeth(Q((-16.6, 10.4))[0], Q((-9, 10.4))[0], 2, 3.2, SNOW, .85); f.stroke(Q((-18.4, 12.2 + j), (-12, 14.8 + j), (-7, 12.4 + j * .5)), LIPS[2], 1.2)
    else: q = Q((-14.6 - 3. * o, 10.8))[0]; f.orb(q[0], q[1], 2.9 + 1. * o, 1.8 + .5 * o, LIPS, .16); f.orb(q[0] + .4, q[1] + 2.9 + .5 * o, 2.6 + .8 * o, 1.7 + .5 * o, LIPS, .06); f.stroke([(q[0] - 1.6 - o, q[1] + 1.5), (q[0] + 2.8, q[1] + 1.5)], LIPS[0], .5)
    # the nose, that arrives before she does, and what hangs from it
    f.form(Q((-4.4, -3), (-8.4, -5), (-15, -2.4), (-22, 1.4), (-28.6, 6.4), (-29, 10), (-25, 10), (-20, 7), (-13, 7), (-6.4, 5.6), (-3.6, 2)), SKIN, 4, .16, .05); f.stroke(Q((-8, -2.4), (-15, .2), (-22, 4)), SKIN[4], .7); q = Q((-8.8, 5))[0]; f.flat(np.hypot((X - q[0]) / 1.5, Y - q[1]) < 1, SKIN[0]); q = Q((-16, .4))[0]; f.orb(q[0], q[1], 1.8, 1.6, SKIN, .22); q = Q((-27, 9.6))[0]; icicle(f, q[0], q[1], 7.5 * p['drip'], 1.6, br * .5)
    # a plait and an earring, always late
    a = Q((11, 4))[0]; L = [a, (a[0] + 3 + br * .5, a[1] + 10), (a[0] + 1.6 + br * 1.4, a[1] + 21), (a[0] + 2 + br * 2.6, a[1] + 31)]; f.limb(L, (4., 3.7, 3.2, 2.2), SNOW, .0, lambda q, d: .30 * np.abs(((q * 7) % 1) - .5) - .1, n=40); q = L[3]; f.orb(q[0], q[1], 2.6, 2.2, LIPS, .1); icicle(f, q[0], q[1] + 2, 9, 2.2, br * .8)
    q = Q((7.4, 2))[0]; f.orb(q[0], q[1], 1.7, 1.7, WOOL, .15); icicle(f, q[0], q[1] + 2, 6, 1.5, br * .8)
    return T, br
EAVES = ((-41, 9, 1.), (-36, 15, 1.), (-30.6, 10, 1.), (-25.4, 5, .5), (-20, 2.6, .3), (8, 4, .5), (13.6, 8, .8), (19, 14, 1.), (24.6, 9, 1.), (30, 17, 1.), (35, 8, 1.))
def roof(f, p, T, br):                                             # her hat: it was the highest part of the palace and it came with her
    ic = p['ic']; T0 = T; T = lambda *L: T0(*[(q[0], -15.4 + (q[1] + 12) * (.84 if q[1] < -12 else 1)) + tuple(q[2:]) for q in L])
    a, b = T((14, -40), (14, -26)); m = f.form(T((9, -46), (18, -46), (18.6, -24), (9.4, -24)), BRICK, 4, .02, .1, soft=False); [f.stroke(T((9, v), (18.6, v)), BRICK[0], .5, m) for v in (-42, -38, -34, -30)]; f.form(T((7.4, -49), (19.8, -49), (19.8, -45), (7.4, -45)), SNOW, 2, .1, soft=False)
    k = p['smoke']; q = T((13.6, -50))[0]
    if k is not None: f.smoke([(q[0] + 3 * u * 2.2 + 1.4 * math.sin(u * 7 + tau * k), q[1] - 6 * u, (1.3 + 1.5 * u) * (1 if u < .92 else .5), .95) for u in ((k * 1. + n / 3) % 1 for n in range(3))], SNOW[:4], seed=2)
    for x, l, g in EAVES: q = T((x, -13 + abs(x + 3) * .10 + (abs(x + 3) / 38) ** 3 * 4))[0]; icicle(f, q[0], q[1], l * (1 + (ic - 1) * g) if ic >= 1 else l * ic, 2.5, br * .35 * l / 9)
    m = f.form(T((-47, -6, 1), (-39, -17), (-29, -30), (-21, -39), (-8, -41), (8, -40), (20, -30), (30, -17), (40, -6, 1), (24, -12), (-3, -14.6), (-30, -12)), TILE, 7, .02, .06)
    c0 = T((-3, -60))[0]; d = np.hypot(X - c0[0], (Y - c0[1]) * 1.15); r = (d / 5.2) % 1; an = (X - c0[0]) / np.maximum(8, Y - c0[1]) * 9 + np.floor(d / 5.2) * .5; f.flat(m & (r < .17), TILE[0]); f.flat(m & (r > .3) & (np.abs(an % 1 - .5) > .44), TILE[1])
    f.stroke(T((-44, -7.6), (-29, -12.6), (-3, -15), (24, -12.6), (37, -7.6)), WOOL[2], 1.)
    s = f.form(T((-41, -12), (-36, -21), (-27, -34), (-19, -43), (-7, -45), (8, -44), (19, -35), (28, -22), (35, -12), (30, -16), (26, -14.6), (21, -20), (15, -17.6), (9, -23), (2, -21.6), (-5, -25), (-13, -22), (-19, -23), (-26, -17.6), (-31, -20.6), (-36, -14)), SNOW, 8, .08, .12)
    # the window of the attic: somebody has left the light on
    g = p['lamp']; f.form(T((-18, -18), (-18, -28), (-11, -35, 1), (-4, -28), (-4, -18)), TILE, 3, .1); w = f.slab(T((-15, -19), (-15, -27), (-7, -27), (-7, -19)), WOOL, .05)
    if g > .05: q = T((-11, -22.6))[0]; f.glow(np.where(w, np.clip(1.12 - np.hypot(X - q[0], Y - q[1]) / 9, 0, 1) * g, 0), LAMP)
    f.stroke(T((-11, -27.4), (-11, -18.6)), TILE[0], .6); f.stroke(T((-15, -23), (-7, -23)), TILE[0], .6); f.limb(T((-20.6, -26), (-11, -36), (-1.6, -26)), (2.2, 2.8, 2.2), SNOW, .16, n=24)
    f.crown = T((-3, -46))[0]
LAMP = ramp('8a3a10', 'e88a24', 'ffd45c', 'fff8d0')
def tower(f, x, y0, w, h, lo, flag=0.):
    if h < 6: return
    m = f.form([(x - w, y0), (x - w, y0 - h), (x + w, y0 - h), (x + w, y0)], ICE, 7, lo, .10, soft=False); [f.stroke([(x - w, y0 - h + 9 * k), (x + w, y0 - h + 9 * k)], ICE[1], .5, m) for k in range(1, int(h / 9) + 1)]
    q = y0 - h + 15; z = f.form([(x - 3, q + 7), (x - 3, q), (x, q - 4, 1), (x + 3, q), (x + 3, q + 7)], TILE, 2, -.2, cut=m); f.glow(np.where(z, .7, 0), LAMP)
    [icicle(f, x + u, y0 - h, 7 + 3 * (k % 2), 2.) for k, u in enumerate((-w - 1, -w * .3, w * .4, w + 1))]
    f.form([(x - w - 5, y0 - h + 2, 1), (x, y0 - h - 24, 1), (x + w + 5, y0 - h + 2, 1)], TILE, 5, .06, .1); f.form([(x - w * .7, y0 - h - 6), (x, y0 - h - 25, 1), (x + w * .7, y0 - h - 6), (x + 2, y0 - h - 9), (x - 2, y0 - h - 5)], SNOW, 3, .14)
    a = (x, y0 - h - 24); f.stroke([a, (x, a[1] - 9)], WOOL[2], .8, np.ones((H, W), bool)); f.form([(x, a[1] - 9), (x + 6, a[1] - 9 + flag), (x + 12, a[1] - 7), (x + 6, a[1] - 4 + flag), (x, a[1] - 4)], LIPS, 2, .1)
def palace(f, k, z, p):                                            # it takes a second. The furniture, longer
    g = GROUND + .5; tower(f, CX + p['x'] - 76, g, 11, 74 * k, .02, p['braid']); tower(f, CX + p['x'] + 52, g, 10, 58 * k, -.06, -p['braid'])
    x0, x1 = CX + p['x'] - 66, CX + p['x'] + 46; top = GROUND - 74 * k; hole = ((X - z[0]) / 19) ** 2 + ((Y - z[1] - 2) / 19) ** 2 < 1; hole |= (np.abs(X - z[0]) < 19) & (Y < z[1] + 2); fr = ((X - z[0]) / 24) ** 2 + ((Y - z[1] - 2) / 24) ** 2 < 1; fr |= (np.abs(X - z[0]) < 24) & (Y < z[1] + 2)
    L = [(x0, g), (x0, top)]; n = 8
    for i in range(n): a = x0 + (x1 - x0) * i / n; b = (x1 - x0) / n; L += [(a, top - 7), (a + b * .55, top - 7), (a + b * .55, top), (a + b, top)]
    m = poly(L + [(x1, g)]) & ~hole; f.part(m, ICE, relief(m, 6) - .06 + .16 * (noise(X * .12, Y * .12, 6) - .5) - .0012 * (X - x0))
    rows = np.floor((Y - GROUND) / 11); f.flat(m & (((Y - GROUND) % 11 < 1) | (((X + 8 * (rows % 2)) % 17) < 1)) & ~fr, ICE[1]); f.flat(m & (((Y - GROUND) % 11 >= 1) & ((Y - GROUND) % 11 < 2)) & ~fr & (((X + 8 * (rows % 2)) % 17) < 9), ICE[4]); e = m & fr; f.part(e, SNOW, relief(e, 3) + .04)
    if k > .7: q = CX + p['x'] + 26; d = f.form([(q - 9, g), (q - 9, g - 18), (q, g - 27, 1), (q + 9, g - 18), (q + 9, g)], PLUM, 4, .04, cut=m); f.flat(d & (np.abs(X - q) < .7), PLUM[0]); f.flat(d & (np.hypot(X - q + 3, Y - g + 10) < 1.2), WOOL[3])
def idle(i):
    t, b, l, l2, l3 = sway(i); w = {10: .4, 11: .8, 12: .2, 13: .8, 14: .2, 15: .7, 16: .3}.get(i, 0); o = {13: .5, 14: .8, 15: 1., 16: 1., 17: .8, 18: .5}.get(i, .3)          # well? She has not got all day. She has, but it is not for you
    return figure(sq=1 + .011 * b, lean=.9 * l, head=(-.5 * l2 - 1.2 * (o - .3), .5 * l2, .02 * l2 - .04 * w), hat=(0, -.4 * w, .018 * l3), e=(-15 + .3 * b, -47 - .4 * b), w=(-43 - .4 * l - 1.4 * w, -56 - .9 * l2 - 1.6 * w), ha=.06 + .05 * l2 + .10 * w, dr=1 - .75 * w, pout=o, eyes={3: .35, 4: .05, 5: .4, 13: .8, 14: .85, 15: .8}.get(i, .62), brow=.35 * w, hem=1.2 * l3, braid=1.1 * l3, smoke=t, lamp={20: .55, 21: .3, 22: .7}.get(i, 1.), drip=1 + .18 * l2)
def frost(f, x, y, R, n, k, seed=0):                                # a flower of ice, opening from where it touched
    for j in range(n): a = math.pi + (j - (n - 1) / 2) * 2.5 / n + .12 * ((j * 3 + seed) % 3 - 1); l = R * (.62 + .13 * ((j * 5 + seed) % 4)) * k; q = (x + l * math.cos(a), min(GROUND, y + l * math.sin(a))); spear(f, q[0], q[1], l, 2.6 + l * .07, a)
    f.glow(blast(x, y, R * .55, 1.1, seed + 2, 1.) * (k > .9), ICE)
SEEN = ((-19, -84), (-36, -100), -1.9, (6, 14), .2)
AT = steps(BASE, None, dict(lean=5, sq=.98, head=(1, 2, .04), eyes=.42, brow=.5, e=(-4, -44), w=(-28, -46), ha=.35, dr=.5, lip=(4, 20), hem=-1.4, braid=-1.6, pout=.2), dict(hold=True, lean=11, sq=.97, head=(2, 1, .08), brow=.9, eyes=.5, e=(34, -58), w=(14, -46), lip=(9, 15), gk=6., rod=(0, 0, math.pi - .10), hem=-3, braid=-3, pout=0.), dict(lean=17, sq=.96, x=6, head=(3, 0, .12), hat=(1, 0, .05), brow=1.2, eyes=.6, e=(42, -62), w=(24, -51), rod=(0, 0, math.pi + .04), hem=-4.6, braid=-3.6),
    dict(x=-22, lean=-13, sq=1.01, wide=.98, head=(-1, 0, -.04), hat=(3, -3, .12), jaw=.9, eyes=.9, e=(-4, -58), w=(-32, -62), lip=(14, 13), gk=2., rod=(0, 0, math.pi - .03), hem=7, braid=6), dict(x=-40, lean=-27, sq=.93, wide=1.03, head=(-3, 2, -.02), hat=(1, -2, .08), jaw=1.1, eyes=1., brow=1.1, e=(-28, -60), w=(-56, -57), lip=(14, 14), gk=0., rod=(0, 0, math.pi - .10), hem=5, braid=4), dict(lean=-24, sq=.95, hat=(0, 0, 0), jaw=.6, lip=(5, 19), hem=1, braid=-2),
    dict(x=-24, lean=-10, sq=.98, wide=1., head=(0, 1, 0), jaw=0., eyes=.6, brow=.5, e=(-8, -52), w=(-32, -52), lip=(3, 20), gk=2., rod=(0, 0, math.pi - .34), hem=-2, braid=-2.6), dict(x=-9, lean=1, e=(22, -54), w=(4, -42), lip=(7, 16), gk=4., rod=(0, 0, 2.6), hem=-2, braid=0, head=(1, 1, .03)), dict(BASE, x=-2, lean=1, e=(-10, -46), w=(-36, -52), ha=.2, dr=.6, hem=-.6, braid=.8, rod=(35, -58, 2.2)))
def attack(i):
    f = idle(0) if i == 0 else figure(**{**AT[i], 'smoke': i / 10})
    if i == 4: [f.glow(np.where((np.abs(Y - GROUND + v) < .8) & (X > CX + a) & (X < CX + a + l) & (noise(X * .2, Y, 3) > .3), .7 - (X - CX - a) / l * .5, 0) * (~grow(f.solid)), STEELARC) for v, a, l in ((92, 6, 60), (74, 20, 78), (60, 24, 58), (40, 22, 70), (24, 26, 50))]
    if i in (5, 6): x, y = CX - 162, GROUND - 40; frost(f, x + 4, y, 34, 8, (1., .86)[i - 5], 1); f.smoke([(x + 14 * math.cos(j * 1.3), y + 20 * math.sin(j * 1.3) + 6, 5 + j % 3, 1.) for j in range(7)], SNOW[:4], seed=i)
    if i == 5: f.glow(blast(x + 4, y, 30, 1.1, 4, 1.) * (~grow(f.solid)), ICE); sparks(f, [(x + 40 * math.cos(k * .8), y + 34 * math.sin(k * .8), 1.3) for k in range(8)], ICE)
    if i == 7: sparks(f, [(CX - 160 + 26 * math.cos(k * 1.3), GROUND - 30 + 28 * math.sin(k * 1.3), 1.3) for k in range(9)], ICE); dust(f, CX - 158, GROUND - 1, 6, 26, .6, 3, SNOW[:4])
    return f
UPS = dict(lean=11, sq=1.03, head=(3, -5, .16), hat=(2, -3, .10), ic=0., jaw=1.2, eyes=.95, brow=.4, back=True, e=(32, -80), w=(43, -103), ha=1.95, dr=-.1, lip=(-2, 21), far=((-24, -78), (-44, -98), 4.25, (6, 18), .0), hem=-3, braid=-3)
HV = steps(BASE, None, dict(lean=3, sq=.97, head=(0, 3, -.05), hat=(-1, 1, -.08), ic=1.25, e=(-8, -45), w=(-32, -46), ha=.3, dr=.5, lip=(4, 20), eyes=.4, brow=.7, hem=1, braid=1), dict(lean=-4, sq=.92, wide=1.02, head=(0, 6, -.12), hat=(-1, 3, -.16), ic=1.8, e=(2, -44), w=(-20, -36), ha=.1, brow=1.1, hem=2, braid=2.4, pout=0.), dict(lean=-8, sq=.87, wide=1.05, head=(-1, 9, -.16), hat=(-1, 4, -.22), ic=2.4, e=(4, -42), w=(-16, -32), eyes=.8, brow=1.3, hem=2.4, braid=3), dict(UPS, lean=14, sq=1.07, wide=.97, head=(3, -7, .24), hat=(3, -7, .20), hem=-5, braid=-5),
    dict(UPS), dict(UPS, lean=9, w=(45, -105), ha=1.8, jaw=.8, braid=2, hem=1, head=(3, -5, .12)), dict(UPS, back=False, x=-6, lean=-2, sq=1.02, head=(0, -2, 0.), hat=(1, -2, .06), e=(-18, -66), w=(-46, -80), ha=.4, dr=.3, far=((-22, -84), (-50, -98), 3.6, (8, 13), .3), hem=3, braid=3), dict(x=-14, lean=-15, sq=.94, wide=1.03, head=(-2, 3, -.05), hat=(-1, 2, -.05), jaw=1.3, eyes=1.05, brow=1., e=(-20, -54), w=(-47, -46), ha=-.35, dr=.0, lip=(8, 20), far=((-26, -64), (-54, -60), 2.9, (8, 14), .0), hem=6, braid=5), dict(lean=-13, sq=.96, jaw=.9, hem=2, braid=-2), dict(lean=-9, sq=.98, jaw=1.2, hem=-1, braid=-2, w=(-46, -50), ha=-.1),
    dict(x=-9, lean=-2, sq=.99, wide=1., head=(0, 1, .02), hat=(0, 0, 0), ic=.25, jaw=.4, eyes=.7, brow=.3, e=(-15, -48), w=(-38, -54), ha=.1, dr=.4, lip=(3, 22), far=None, hem=-2, braid=-1, pout=.5), dict(x=-5, lean=1, ic=.55, jaw=0., eyes=.6, w=(-41, -55), dr=.7, hem=-1, braid=1, pout=.8), dict(BASE, x=-1, ic=.85, lean=.6, braid=.6, pout=.5))
RAIN = ((-92, 48, 8, 1.50, 0), (-122, 66, 10, 1.60, 16), (-156, 58, 9.5, 1.52, 4), (-186, 46, 8, 1.64, 24))
def heavy(i):
    f = idle(0) if i == 0 else figure(**{**HV[i], 'smoke': i / 14})
    if i == 3: sparks(f, [(CX - 18 + 46 * math.cos(k * 1.1), GROUND - 74 + 26 * math.sin(k * 1.1), 1.3) for k in range(9)], ICE)
    if i in (4, 5):                                                # the eaves let go, upwards
        for k in range(8): u = -58 + 13 * k; h = 26 + 9 * ((k * 5) % 3) + 40 * (i - 4); q = GROUND - 122 - h * .9; x = CX + u * (1 + .1 * (i - 4)) + 2; f.glow(np.where((np.abs(X - x) < .8 + .5 * (k % 2)) & (Y > q + 14) & (Y < q + 34 + 7 * (k % 3)) & (q > 4), .72 - (Y - q) * .011, 0) * (~grow(f.solid)), ICE); spear(f, x, q, 13, 2.6, -math.pi / 2 + (u + 12) * .004) if q > 4 else None
    if i == 6: sparks(f, [(CX - 84 - 34 * (k % 4) + 5 * (k // 4), 8 + 7 * (k % 3), 1.4) for k in range(9)], ICE)
    if i in (7, 8, 9):
        for k, (x, l, w, a, up) in enumerate(RAIN):
            y = GROUND + 3 if i > 7 else GROUND - 52 - 2.4 * up; g = f.solid.copy(); spear(f, CX + x, y, l, w, -a - math.pi if False else a); u = (np.abs(X - CX - x) < w * .5) & (Y < y - l) & (Y > max(5, y - l - 60)) & (noise(X * .6, Y * .05 + i, k) > .5); f.glow(np.where(u & ~f.solid, .55, 0), ICE) if i == 7 else None
    if i == 8:
        for k, (x, l, w, a, up) in enumerate(RAIN): f.glow(blast(CX + x, GROUND - 4, 13 + w, 1.1, k + 2, .6) * (~grow(f.solid)), ICE)
        dust(f, CX - 140, GROUND - 1, 13, 74, 1.1, 5, SNOW[:4]); sparks(f, [(CX - 142 + 78 * math.cos(k * .42 + 3.2), GROUND - 8 - 62 * abs(math.sin(k * .9)), 1.4) for k in range(14)], ICE)
    if i == 9: dust(f, CX - 140, GROUND - 1, 13, 84, .9, 5, SNOW[:4]); [f.stroke([(CX + x - 5, GROUND - l * .5), (CX + x, GROUND - l * .42), (CX + x + 5, GROUND - l * .55)], ICE[0], .8) for x, l, *_ in RAIN]
    if i in (10, 11):
        for k, (x, l, w, a, up) in enumerate(RAIN): spear(f, CX + x + 2, GROUND + 3 + 12 * (i - 10), l * .55, w, a); [f.orb(CX + x + 9 * math.cos(j * 2 + k) * (1.2 + .4 * (i - 10)), GROUND - (2 if i > 10 else 8 + 11 * abs(math.sin(j * 1.7 + k))), 3., 2.4, ICE, .12) for j in range(4)]
        dust(f, CX - 140, GROUND - 1, 9, 80, .5, 7 + i, SNOW[:4])
    return f
HOME = dict(rod=(30, -34, 2.3), e=(6, -46), w=(-16, -42), ha=.1, dr=.4, lip=(4, 14), lean=0, x=0., sq=.98, wide=1., far=None)
CT = steps(BASE, None, dict(lean=3, sq=.99, head=(0, 1, .03), eyes=.35, brow=-.2, e=(-14, -52), w=(-36, -70), ha=.7, dr=.3, lip=(5, 20), hem=-1, braid=-1), dict(lean=6, sq=1.01, head=(2, -1, .08), eyes=.3, e=(-14, -64), w=(-33, -88), ha=1.2, dr=.8, lip=(7, 18), hem=-2, braid=-2, pout=.1), dict(lean=2, sq=.95, wide=1.02, head=(1, 1, .02), eyes=.9, brow=.6, w=(-35, -84), ha=.9, dr=-.2, jaw=.5, hat=(0, -3, 0), hem=2, braid=2, palace=.22), dict(HOME, sq=1., head=(0, -1, 0), hat=(0, -7, .03), jaw=0., eyes=.95, palace=.72, braid=3, hem=0, pout=.5), dict(HOME, palace=1.07, hat=(0, -1, -.02), eyes=.7, braid=-2), dict(HOME, palace=1., hat=(0, 0, 0), eyes=.55, head=(0, 0, .03), pout=1., braid=1), dict(HOME, palace=1., eyes=.1, head=(0, .4, .05), braid=0), dict(HOME, palace=1., eyes=.62, head=(0, 0, .02), pout=.6, braid=-1), dict(HOME, palace=.46, hat=(0, 1, .02), eyes=.6, braid=2, e=(-6, -46), w=(-30, -48)), dict(BASE, lean=1, ha=.3, dr=.3, w=(-41, -58), pout=1., eyes=.4, braid=1), None)
def cast(i):
    if i in (0, 11): return idle(0)
    f = figure(**{**CT[i], 'smoke': i / 12})
    if i == 3: q = (CX - 48, GROUND - 100); f.glow(blast(*q, 13, 1.1, 2), ICE); sparks(f, [(q[0] + 20 * math.cos(k * .8), q[1] + 20 * math.sin(k * .8), 1.4) for k in range(8)], ICE)
    if i in (3, 4, 9): dust(f, CX - 8, GROUND - 1, 13, 82, (.8, 1.2, 1.)[(i - 3) if i < 9 else 2], 4, SNOW[:4])
    if 5 <= i <= 8: q = (X - CX + 92) + (Y - GROUND + 40) * .8; w = 50 * (i - 5) + 14; m = f.solid & ((np.abs(q - w) < 1.6) | (np.abs(q - w + 5) < .8)) & (f.rgb[..., 2] > 180) & (f.rgb[..., 0] < 210); f.glow(np.where(m, .95, 0), ICE); sparks(f, [(CX - 12 + 88 * math.cos(k * .57 + i * .3 + 3.1), GROUND - 46 - 66 * abs(math.sin(k * .57 + i * .3)), 1.4) for k in range(10)], ICE)
    return f
def lost(f, k, seed=0):
    for j in range(5): x = CX - 58 - 7 * j - (20 + 6 * j) * k; y = min(GROUND, GROUND - 92 - 10 * (j % 3) - 24 * k * (1 - k) * 2 + 96 * k * k); spear(f, x, y, 11 + 2 * (j % 3), 2.4, 1.6 + (j - 2) * .5 * (1 + k)) if y < GROUND - 3 else f.form([(x - 6, y), (x, y - 3.4), (x + 6, y - .4), (x + 2, y + .5)], ICE, 2, .1)
HT = steps(BASE, dict(x=8, lean=13, sq=.98, head=(4, -3, .18), hat=(4, -7, .16), ic=.45, jaw=1.2, eyes=1., brow=-.8, e=(-16, -62), w=(-38, -78), ha=.9, dr=-.3, lip=(6, 18), hem=-4, braid=-5, lamp=.2), dict(x=13, lean=18, sq=.96, head=(5, -2, .26), hat=(6, -9, .24), ic=.3, eyes=.15, w=(-34, -84), ha=1.2, hem=-6, braid=-6, lamp=0.), dict(x=11, lean=8, sq=.96, head=(3, 1, .10), hat=(3, -2, .08), ic=.35, jaw=.6, eyes=.5, brow=.3, e=(-14, -52), w=(-38, -62), ha=.5, dr=.2, lip=(3, 22), hem=2, braid=3, lamp=.6), dict(x=7, lean=2, sq=.97, head=(1, 2, .02), hat=(0, 1, .02), ic=.55, jaw=0., eyes=.6, brow=1.1, e=(-14, -47), w=(-40, -56), ha=.2, dr=.6, hem=2, braid=2, lamp=1.), dict(x=4, lean=0, sq=.98, hat=(0, 0, 0), ic=.75, brow=.9, w=(-42, -56), ha=.1, dr=.8, hem=0, braid=-1), dict(x=1, sq=1., ic=.92, brow=.4, head=(0, 0, 0), braid=.4), None)
def hurt(i):
    f = idle(0) if i == 6 else figure(**{**HT[i], 'smoke': i / 7})
    if i < 5: lost(f, .1 + .24 * i)
    return f
CHEEK = dict(e=(-20, -42), w=(-36, -54), ha=1.75, dr=-.1, lip=(9, 17))
DT = steps(BASE, dict(HT[0]), dict(HT[1]), dict(HT[2], head=(2, -1, .06), eyes=.9, brow=-.6, jaw=.4, lamp=.7), dict(CHEEK, x=8, lean=3, sq=.99, head=(1, 0, .02), hat=(0, 0, .02), ic=.45, jaw=.5, eyes=1., brow=-1., hem=1, braid=2, lamp=.8), dict(jaw=.9, eyes=1.15, brow=-1.2, froze=.12, braid=0, lean=2), dict(froze=.26, lean=1.5, lamp=.6), dict(froze=.44, lean=1), dict(froze=.70, lamp=.3), dict(froze=1.2, lamp=0., smoke=None), dict(froze=1.2))
def shatter(f, k):                                                 # she touched her own cheek. It works on everybody
    rng = np.random.default_rng(11); s, rgb = f.solid.copy(), f.rgb.copy(); ys, xs = np.where(s); y0, x0 = ys.min(), xs.min(); S = np.stack([rng.uniform(x0, xs.max(), 46), rng.uniform(y0, ys.max(), 46)], 1); f.lit[:] = False
    i = np.argmin((xs[:, None] - S[None, :, 0]) ** 2 + (ys[:, None] - S[None, :, 1]) ** 2, 1); lab = np.full(s.shape, -1); lab[ys, xs] = i; e = s & ((lab != np.roll(lab, 1, 0)) | (lab != np.roll(lab, 1, 1)))
    if k <= 0: f.rgb[e] = ICE[0]; return
    rgb[e] = ICE[0]; f.solid[:] = False
    for j in np.argsort(-S[:, 1]):
        m = i == j
        if not m.any(): continue
        yy, xx = ys[m], xs[m]; d = max(0, k - .16 * (1 - (S[j, 1] - y0) / max(1, ys.max() - y0)) * 0 - .10 * ((j * 7) % 5) / 5); fall = int(min(GROUND - yy.max() - (j % 6) * 2.6 * (k > .5), 150 * d * d)); a = int(round((S[j, 0] - CX - 6) * .42 * min(1, d * 1.2) + ((j * 13) % 9 - 4) * min(1, d))); Y2, X2 = yy + fall, xx + a; g = (Y2 >= 0) & (Y2 < H) & (X2 >= 0) & (X2 < W); f.solid[Y2[g], X2[g]] = True; f.rgb[Y2[g], X2[g]] = rgb[yy[g], xx[g]]
def death(i):
    f = figure(**{**DT[min(i, len(DT) - 1)], **({} if i > 7 else {'smoke': i / 10})})
    if i == 2: lost(f, .6)
    if i >= 8: shatter(f, {8: 0., 9: .42, 10: .86}.get(i, 1.1))
    if i in (9, 10): dust(f, CX + 6, GROUND - 1, 12, 66, 1.2 if i == 9 else .8, 4, SNOW[:4]); sparks(f, [(CX + 4 + 60 * math.cos(k * .7 + i), GROUND - 20 - 60 * abs(math.sin(k * 1.1 + i)), 1.4) for k in range(12)], ICE)
    f.gone = {11: .10, 12: .27, 13: .47, 14: .68, 15: .90, 16: 9}.get(i, 0); return f
CLIPS = dict(idle=(idle, 24), attack=(attack, 10), heavy=(heavy, 14), cast=(cast, 12), hurt=(hurt, 7), death=(death, 17)); STRIKES = dict(attack=[5], heavy=[8]); VOICE, LIGHT, BITS = 'hag', EYE, PLUM; HEAVY_VOICE = 'frostwisp_icicles'
