"""Espejo Vanidoso: a hand mirror that has only ever had eyes for itself. What lives in the glass puts an arm out to hold a smaller mirror, and looks at itself in it."""
import kit; CANVAS = (288, 168, 180, 144); kit.canvas(*CANVAS)
from kit import *
SILV = ramp('1c1530', '4c4470', '8c86b0', 'cccade', 'fffdff'); GLASS = ramp('0b2440', '1c5a80', '3c9cb8', '86d8da', 'dcfff4'); PLUM = ramp('28093a', '5e1c70', 'a03c9e', 'e27ec2', 'ffcce6'); LIPS = ramp('520a26', 'bc1c40', 'f8565c', 'ffb29e'); PEARL = ramp('786a88', 'd8ccc4', 'fffaea', 'ffffff'); LEAF = ramp('12382e', '3c8a48', '9cd468'); FOG = ramp('6c8cae', 'a4c2d8', 'd8ecf2', 'ffffff'); VOID = ramp('0a0614', '1e1430'); IRIS = ramp('5a1a00', 'd06a10', 'ffc83c', 'fff8c0')
PALETTE = SILV + GLASS + PLUM + LIPS + PEARL + LEAF + FOG + VOID
#  n: where its neck is over its foot; h1, h2: the hips and the waist of the handle; r: the tilt of the glass; w: how much it shows its face (1 full); hand: the end of the glove, from the middle of the glass, and el its elbow; hr: how the hand turns; item: 0 the little mirror, 1 the splinter; lids: 0 wide open .. 1 shut; lip: 0 pout, 1 a scream; late: ribbon, pearls; crack: 0..3; fog 0..1; draw: how much of the drawing on the fog there is; out: how many pieces have fallen
BASE = dict(x=0., y=0., n=(-2., -35.), h1=4., h2=-3., r=-.06, w=1., hand=(-34., -6.), el=(-24., 20.), hr=0., item=0., reach=1., lids=.32, brow=0., lip=0., look=(-2.2, -.4), late=0., crack=0, fog=0., draw=0., out=0, rose=1., drop=None, peep=1.)
CRK = (((3, -24), (0, -13), (5, -6), (-2, 3), (2, 12), (-4, 24)), ((5, -6), (12, -9), (20, -4)), ((-2, 3), (-10, 0), (-19, 6)), ((0, -13), (-9, -16), (-13, -20)), ((2, 12), (10, 15), (13, 21)))
def figure(**kw):
    p = dict(BASE); p.update(kw); f = Fig(); fx, fy = CX + p['x'], GROUND - p['y']; N = (fx + p['n'][0], min(GROUND - 8, fy + p['n'][1])); c, s = math.cos(p['r']), math.sin(p['r']); w = p['w']
    def T(q): u, v = q[0] * w * .94, (q[1] if q[1] > -27 else -27 + (q[1] + 27) * .82) * .82; return (N[0] + u * c - (v - 26.2) * s, N[1] + u * s + (v - 26.2) * c) + tuple(q[2:])          # the middle of the glass is (0, 0)
    P = lambda *L: [T(q) for q in L]; U = ((X - N[0]) * c + (Y - N[1]) * s) / max(.08, abs(w)) / .94; V = (-(X - N[0]) * s + (Y - N[1]) * c + 26.2) / .82; la = p['late']; o = T((0, 0))
    # the ribbon it wears at its neck
    b = T((0, 33))
    for k, (dx, dy, L) in enumerate(((7, 9, 21), (3, 12, 24))): f.limb([(b[0] + 2, b[1]), (b[0] + dx + la * 1.5, b[1] + dy), (b[0] + dx + 4 + la * 4 - 3 * k, b[1] + dy + 7), (b[0] + dx + 2 + la * 7 - 2 * k, b[1] + L)], (1.4, 2.6, 2.8, 2.2), PLUM, -.10 + .08 * k, lambda q, d: .2 * np.sin(q * 9 + k), n=30)
    # the handle: hips, waist and the curl it stands on
    H_ = [(fx + 5.4, fy - 5.6), (fx + 2.6, fy - 8.6), (fx - 1.6, fy - 6.4), (fx - 1.4, fy - 2.2), (fx + 3.4, fy - 1.8), (fx + 8.4, fy - 5.6), (fx + 7 + p['h1'] * .3, fy - 13)]; K = (N[1] - fy) / 40.
    f.limb(H_, (1.3, 1.6, 1.8, 2., 2.2, 2.5, 2.8), SILV, -.02, n=44); f.limb([(fx + 7 + p['h1'] * .3, fy - 12), (fx + p['h1'] + 2, fy + 20 * K), (fx + p['h2'], fy + 28 * K), (N[0], N[1] + 1)], (2.8, 5.4, 2.6, 3.4), SILV, .04, n=44); [f.limb([(z[0] - z_, z[1] + .4), (z[0] + z_, z[1] - .2)], (1.3, 1.3), SILV, .12, n=8) for z, z_ in (((fx + p['h2'] + .1, fy + 28 * K), 3.4), ((fx + 6 + p['h1'] * .5, fy + 12.6 * K), 4.))]
    q = (fx + p['h1'] + 2, fy + 20 * K); f.form([(q[0] - 3.4, q[1] + .6), (q[0], q[1] - 4), (q[0] + 3, q[1] + .4), (q[0], q[1] + 4)], PLUM, 3, .16, line=SILV[0]); f.flat(np.hypot(X - q[0] + .8, Y - q[1] + 1) < .8, PLUM[4])
    # the frame: a wreath of silver curls with its hair done
    f.form(P(*[(x * 1.0 + 3.4 / max(.3, w), y + .6) for x, y in ((0, 33), (-20, 25), (-28, 0), (-22, -24), (0, -36), (22, -24), (28, 0), (20, 25))]), SILV, 5, -.24)
    for sx in (-1, 1):                                              # its curls, one after the other, down both sides
        for a, z, k in ((-1.22, 6.2, 0), (-.78, 7., 1), (-.32, 6., 0), (.12, 6.6, 1), (.55, 5.6, 0), (.95, 6., 1)): q = T((sx * 24.6 * math.cos(a), 29.4 * math.sin(a)))[:2]; f.orb(q[0], q[1], z * max(.35, w ** .5), z, SILV, .02 - .06 * (sx > 0) + .04 * k); q2 = T((sx * 25.6 * math.cos(a), 30.4 * math.sin(a) - .5)); f.stroke([(q2[0] - 2.4, q2[1] + 1), (q2[0], q2[1] - 2.2), (q2[0] + 2.4, q2[1] + .6), (q2[0] + .4, q2[1] + 1.8)], SILV[1], .55, n=16)
    for x, y, z, k in ((14, -35, 8.8, 1), (-14.6, -34.6, 8.6, -1), (0, -42, 10.6, -1)):          # its hairdo: three rolls that take all morning
        q = T((x, y)); f.orb(q[0], q[1], z * max(.4, w), z * .92, SILV, .06 - .08 * (k > 0)); f.stroke([(q[0] + k * (z - r_ * 1.) * .94 * math.cos(a) * max(.4, w) * -1 * (1 - t_ * .86), q[1] - z * .86 * math.sin(a) * (1 - t_ * .86)) for r_, t_, a in ((1.4, t_, 5.4 - 9.4 * t_) for t_ in np.linspace(0, 1, 22))], SILV[1], .6, n=80); f.stroke([(q[0] - z * .5, q[1] - z * .62), (q[0] + z * .1, q[1] - z * .80)], SILV[4], .7)
    f.form(P(*[(22 * math.cos(a), 27.6 * math.sin(a)) for a in np.linspace(0, tau, 17)[:-1]]), SILV, 3, .20)
    # the glass
    g = (np.abs(U / 19.4) ** 2.1 + np.abs(V / 25.) ** 2.1) < 1
    if p['out'] >= 9: f.flat(g, VOID[1]); f.ink(g & (V > -18), VOID, .5 + .4 * (noise(U * .3, V * .06, 4) > .6), 0)
    else:
        f.ink(g, GLASS, .50 - .012 * U - .010 * V + .10 * (noise(X * .1, Y * .1, 2) - .5), .5)
        for d, z, k in ((-20, 3.6, .30), (-12, 1.3, .24), (17, 2.2, .16)): m = g & (np.abs(U + V * .62 - d) < z); f.ink(m, GLASS, .50 - .012 * U - .010 * V + k, .4)
    f.stroke(P(*[(19.4 * math.cos(a), 25 * math.sin(a)) for a in np.linspace(-.6, 2.2, 14)]), GLASS[0], .7, g, 60)
    # what lives in it: lids painted, lips painted, and nothing on its mind
    def face(ox=0., oy=0., k=1., cut=g):
        E = lambda *L: P(*[(ox + x * k, oy + y * k) for x, y in L]); ld = p['lids']; lk = p['look']
        for x, y, a, h, n in ((-10.4, -5.6, 5., 6.4, 1), (5., -6., 5.8, 7., -1)):
            q = E((x, y))[0]; e = (np.hypot((U - ox - x * k) / a / k, (V - oy - y * k) / h / k) < 1) & cut; z = (np.hypot((U - ox - x * k) / (a + 1.3) / k, (V - oy - y * k) / (h + 1.2) / k) < 1) & cut; f.flat(z, PLUM[0]); f.flat(e, PEARL[2]); top = V - oy - y * k < (-h + 2 * h * min(1, ld)) * k + n * p['brow'] * .36 * (U - ox - x * k)
            i_ = np.hypot((U - ox - x * k) - lk[0], (V - oy - y * k) - lk[1] - .8); f.glow(np.where(e & ~top & (i_ < 3.4 * k), .37 - .15 * (V > oy + y * k + 2.2), 0), IRIS); f.flat(e & ~top & (i_ < 1.9 * k), VOID[0]); f.ink(e & top, PLUM, .62 - .05 * (V - oy - y * k + h), .3); f.flat(e & ~top & (V - oy - y * k < (-h + 2 * h * min(1, ld)) * k + n * p['brow'] * .36 * (U - ox - x * k) + 1.5), PLUM[0])
            for j in (-1, 0, 1): t0 = E((x + n * -a * .55 + j * 1.9 - n * 1.2, y - h + .4 + abs(j) * .6))[0]; f.stroke([t0, (t0[0] - n * 1.6 + j * .9, t0[1] - 3)], PLUM[0], .6, cut, 8)          # lashes
            f.stroke(E((x - a, y - h - 3.4 - 1.4 * (n < 0) - n * p['brow'] * 2), (x, y - h - 6 + .6 * p['brow']), (x + a, y - h - 3.4 - 1.4 * (n > 0) + n * p['brow'] * 2)), PLUM[1], .8, cut)
        f.stroke(E((-4.6, -1), (-6, 3.4), (-3.4, 4)), GLASS[0], .55, cut); q = E((3.4, 7.4))[0]; f.flat((np.abs(X - q[0]) < .8) & (np.abs(Y - q[1]) < .8) & cut, PLUM[0]); l = p['lip']
        if l < .3: m = f.form(E((-8.4, 10.8), (-5.6, 8.4), (-4, 9.4), (-2.4, 8.4), (.8, 10.8), (-1, 13.8 + l * 4), (-4, 15.2 + l * 5), (-7, 13.8 + l * 4)), LIPS, 3, .12, cut=cut, line=LIPS[0]); f.stroke(E((-7.8, 11.2), (-4, 11 + l), (.2, 11.2)), LIPS[0], .6, cut); f.stroke(E((-5.6, 13.4), (-3.4, 13.8)), LIPS[3], .55, cut)
        else: f.form(E((-9.6, 10), (-5.6, 7.6), (-3.6, 8.6), (-1.6, 7.6), (2.6, 10), (1.4, 14 + 3.4 * l), (-3.4, 16.4 + 4 * l), (-8.4, 14 + 3.4 * l)), LIPS, 3, .12, cut=cut, line=LIPS[0]); m = ring(E((-7.4, 11), (-3.6, 10), (.4, 11), (-.4, 13.4 + 3 * l), (-3.4, 14.4 + 3.6 * l), (-6.4, 13.4 + 3 * l))) & cut; f.flat(m, VOID[0]); f.stroke(E((-6.4, 11.4), (-3.6, 10.8), (-.8, 11.4)), PEARL[2], .8, m)
    if p['out'] < 9:
        face()
        if p['crack']:
            for L in CRK[:(0, 1, 3, 5)[p['crack']]]: f.stroke(P(*[(x + .9, y + .6) for x, y in L]), GLASS[0], .75, g, 50); f.stroke(P(*L), PEARL[3], .55, g, 50)
        for j in range(p['out']):                                  # what has already fallen out
            a, b2 = ((-2.4, -.6), (-1.2, .5), (.5, 1.6), (2.2, 3.5), (3.5, 3.9))[j]; m = g & (((np.arctan2(V - 1, U - 1) - a) % tau) < b2 - a) & (np.hypot(U, V) > 5 + 4 * (j % 2)); f.flat(m, VOID[1])
        if p['fog'] > .04:
            k = p['fog']; nz = noise(X * .16, Y * .16, 12); m = g & (V > 26 - 54 * k * (1 + .3 * (nz - .5))); m &= ~((V < 29 - 54 * k * (1 + .3 * (nz - .5))) & CHECK); f.ink(m, FOG, .56 + .4 * (nz - .5) - .012 * U - .006 * V, .5)
            D = [(-10, -9), (-10, -4)], [(3, -10), (3, -5)], [(-14, 3), (-10, 10), (-3, 12), (4, 9.6), (8, 2)]; t = p['draw'] * 3
            for j, L in enumerate(D):
                if t > j: z = max(.05, min(1, t - j)); f.stroke(P(*[tuple(curve(L, u * z)) for u in np.linspace(0, 1, 9)]), GLASS[1], 1.35, m, 40)
            if t >= 3:
                for x, y, L in ((8, 3, 9), (-10, -3, 7), (3, -4, 5)): f.stroke(P((x, y), (x + .4, y + L)), GLASS[2], .6, m)
    # pearls from its ears, and the rose
    for x, k in ((-26.4, -1), (26.6, 1)):
        a = T((x, 10)); g_ = la * .22 * (1 if k > 0 else 1); [f.orb(a[0] + math.sin(g_) * d, a[1] + math.cos(g_) * d, z, z * (1.2 if d > 9 else 1), PEARL, .02, line=SILV[0]) for d, z in ((2, 1.6), (5, 1.6), (10, 3.))]
    if p['rose']:
        q = T((19, -31)); f.form([(q[0] + 3, q[1] + 3), (q[0] + 10, q[1] + 1), (q[0] + 13, q[1] + 6), (q[0] + 6, q[1] + 8)], LEAF, 3, .1); f.form([(q[0] - 3, q[1] + 4), (q[0] - 8, q[1] + 8), (q[0] - 10, q[1] + 3), (q[0] - 5, q[1])], LEAF, 3, .1)
        f.form([(q[0] + math.cos(j * tau / 10) * (8 if j % 2 else 6.4), q[1] + math.sin(j * tau / 10) * (7.4 if j % 2 else 6)) for j in range(10)], LIPS, 4, .04); f.orb(q[0] - .4, q[1] - .4, 4.4, 4., LIPS, .12); f.stroke([(q[0] - 2.4, q[1] + .6), (q[0] - .6, q[1] - 2.2), (q[0] + 1.6, q[1] - .4), (q[0], q[1] + 1.4), (q[0] - .8, q[1])], LIPS[0], .6)
    b = T((0, 32)); [f.form([(b[0], b[1]), (b[0] + k * 5, b[1] - 5.4), (b[0] + k * 10.6, b[1] - 4 + la * .6 * k), (b[0] + k * 10, b[1] + 3.4 + la * .6 * k), (b[0] + k * 5, b[1] + 3)], PLUM, 3, .10 - .08 * (k > 0)) for k in (1, -1)]; f.orb(b[0], b[1] - .4, 2.9, 2.9, PLUM, .16)
    def little(Q):                                                 # the little mirror, with somebody irresistible in it
        hr = math.atan2(Q((1, 0))[0][1] - Q((0, 0))[0][1], Q((1, 0))[0][0] - Q((0, 0))[0][0]); f.limb(Q((0, 5), (0, -5)), (1.5, 1.2), SILV, .1, n=12); f.orb(*Q((0, -12.6))[0][:2], 6.6, 7.6, SILV, .12, hr); m = ball(*Q((-.4, -12.6))[0][:2], 4.6, 5.6, hr)[0]; f.ink(m, GLASS, .70 - .05 * (Y - Q((0, -12.6))[0][1]), .3); ee = Q((-.6, -13.4))[0]; o_ = p['peep']; f.flat((np.hypot((X - ee[0]) / 2.8, (Y - ee[1]) / max(.6, 2.2 * o_)) < 1) & m, PEARL[2] if o_ > .3 else PLUM[0]); o_ > .3 and f.flat((np.hypot(X - ee[0] - p['look'][0] * -.2, Y - ee[1]) < 1.2) & m, VOID[0]); f.stroke(Q((-3.2, -9.4), (-1, -8.6), (1.2, -9.4)), LIPS[1], .8, m)
    if p['drop']: d_ = p['drop']; cd, sd = math.cos(d_[2]), math.sin(d_[2]); little(lambda *L: [(CX + d_[0] + x * cd - y * sd, GROUND + d_[1] + x * sd + y * cd) for x, y, *t in L])
    # the arm: it comes out of the glass, in its opera glove
    if p['reach'] > .02:
        a = T((1, 21.4)); e = T(p['el']); q = T(p['hand']); z = p['reach']; e = (a[0] + (e[0] - a[0]) * z, a[1] + (e[1] - a[1]) * z); q = (a[0] + (q[0] - a[0]) * z, a[1] + (q[1] - a[1]) * z); rp = np.hypot((X - a[0]) / 7.6, (Y - a[1]) / 4.6)
        f.flat((np.abs(rp - 1) < .16) & g, GLASS[4]); f.flat((np.abs(rp - 1.45) < .11) & g & (Y > a[1] - 3), GLASS[3]); hr = p['hr']; cz, sz = math.cos(hr), math.sin(hr); Q = lambda *L: [(q[0] + x * cz - y * sz, q[1] + x * sz + y * cz) + tuple(t) for x, y, *t in L]
        if p['item'] < .5: little(Q)
        else: f.slab(Q((2.4, 5), (5, -7), (2.4, -17), (3, -21), (-1.6, -37), (-5, -22), (-7, -16), (-4, -4)), GLASS, .92, .5, .2, line=GLASS[0]); f.stroke(Q((1, 3), (-.6, -16), (-1.6, -34)), PEARL[3], .7); f.stroke(Q((4, -7), (-3, -17)), GLASS[2], .5)
        f.limb([a, ((a[0] + e[0]) / 2, (a[1] + e[1]) / 2 + 1.5), e, ((e[0] + q[0]) / 2 - .6, (e[1] + q[1]) / 2), q], (4.2, 4.2, 3.7, 3.1, 2.6), PLUM, .06, lambda t_, d: .12 * (np.sin(t_ * 34) > .82) * -1, n=48); f.form(Q((-3.4, 2.4), (-3.8, -1.4), (-1.4, -3), (2.6, -2.4), (3.6, .8), (2.4, 3.8), (-1, 4.4)), PLUM, 3, .14); [f.stroke(Q((-3.4, y), (-.4, y + .4)), PLUM[0], .5) for y in (-.6, 1.4)]; f.flat(np.hypot(X - Q((-2, 3))[0][0], Y - Q((-2, 3))[0][1]) < 1.1, IRIS[2])
    f.p = p; return f
def bits(f, L):                                                    # pieces of glass, each with its edge
    for x, y, a, z in L: y = min(-2.4, y); f.slab([(CX + x + z * u * math.cos(a) - z * v * math.sin(a), GROUND + y + z * u * math.sin(a) + z * v * math.cos(a)) for u, v in ((-1, -.7), (.3, -1.3), (1.1, .2), (-.2, 1))], GLASS, .80, .5, .2)
def idle(i):
    t, b, l, l2, l3 = sway(i); k = {12: .3, 13: .8, 14: 1., 15: 1., 16: .7, 17: .3}.get(i, 0.)                 # she blows herself a kiss
    f = figure(n=(-2 + 2.2 * l, -35 - .7 * b), h1=4 + 1.8 * l2, h2=-3 - 1.8 * l2, r=-.06 + .05 * l2 - .10 * k, hand=(-34 + 6 * k, -6 - 1.4 * l3 + 3 * k), el=(-24 - 1.5 * k, 20 + .8 * l2), hr=.10 * l3 + .16 * k, late=1.1 * l3, lids={5: .6, 6: 1., 7: .6, 13: .55, 14: .8, 15: .8, 16: .5}.get(i, .32), lip=.12 * k, look=(-2.4, -.6), peep={18: 0., 19: 0.}.get(i, 1.))
    if 15 <= i <= 21: q = i - 15; x, y = CX - 25 - 3.4 * q, GROUND - 58 - 4.6 * q - .2 * q * q; z = 2.4 - .1 * q; m = ((np.hypot(X - x + z * .7, Y - y) < z * .95) | (np.hypot(X - x - z * .7, Y - y) < z * .95) | ((Y >= y) & (np.abs(X - x) * .95 + (Y - y) < z * 1.6))) & ~f.solid; f.flat(m, LIPS[1]); f.flat(m & (np.hypot(X - x + z * .7, Y - y + .4) < z * .5), LIPS[3])
    return f
Z = idle(0).p
AT = steps(Z, None, dict(n=(2, -33), h1=6, h2=-1, r=.05, lids=.5, brow=.4, hand=(-29, -2), el=(-22, 22), hr=.25, late=-.6), dict(n=(7, -29), h1=9, h2=2, r=.16, lids=.30, brow=1., item=1., hand=(-6, 31), el=(-15, 27), hr=-.95, late=-1.4, lip=.0), dict(x=4, n=(10, -25), h1=12, h2=4, r=.27, brow=1.4, hand=(13, 32), el=(-2, 33), hr=-1.25, late=-2.), dict(x=-22, y=18, n=(-8, -38), h1=-5, h2=-3, r=-.22, lids=.08, lip=.7, hand=(-27, 20), el=(-12, 28), hr=-1.3, late=2.4),
    dict(x=-46, y=0, n=(-14, -29), h1=-6, h2=-13, r=-.34, lids=.05, lip=1., brow=1.7, hand=(-66, 3), el=(-34, 14), hr=-1.35, late=3.2, w=.94), dict(n=(-13, -31), r=-.28, hand=(-60, 16), el=(-33, 19), hr=-1.85, late=.6, lip=.7), dict(x=-34, y=7, n=(-4, -35), h1=2, h2=-5, r=-.10, w=1., lip=.0, lids=.2, brow=.9, hand=(-38, 14), el=(-24, 24), hr=-1.0, late=-1.6), dict(x=-17, y=0, n=(2, -32), h1=7, h2=0, r=.05, lids=.45, brow=.3, item=0., hand=(-30, 0), el=(-23, 22), hr=.3, late=-1.), dict(x=-4, y=3, n=(-1, -36), h1=4, h2=-2, r=-.04, lids=.36, brow=0., hand=(-33, -5), el=(-24, 20), hr=.1, late=.6))
def attack(i):
    f = idle(0) if i == 0 else figure(**AT[i])
    if i == 2: bits(f, [(-32, -52, .4, 2.6), (-24, -46, 1.6, 2.), (-38, -44, 2.4, 1.8)])
    if i == 3: bits(f, [(-36, -20, 1.4, 2.6), (-22, -14, 2.6, 2.), (-44, -12, .4, 1.8)])
    if i == 4: sweep(f, CX - 34, GROUND - 66, 62, 1.5, 2.6, 9, .75, GLASS); f.lit &= ~f.solid
    if i == 5:
        sweep(f, CX - 70, GROUND - 52, 64, 1.35, 3.6, 18, 1.1, GLASS); f.lit &= ~f.solid; f.glow(blast(CX - 134, GROUND - 46, 13, 1.1, 4), IRIS); sparks(f, [(CX - 133 + math.cos(j * .85 + .4) * (18 + 6 * (j % 3)), GROUND - 42 + math.sin(j * .85 + .4) * (17 + 5 * (j % 2)), 1.1) for j in range(8)], IRIS); dust(f, CX - 46, GROUND - 1, 6, 20, .8, 4, FOG)
    if i == 6: sweep(f, CX - 70, GROUND - 52, 67, 2.3, 4.2, 11, .55, GLASS); f.lit &= ~f.solid; sparks(f, [(CX - 133 + math.cos(j * .85 + .4) * (26 + 6 * (j % 3)), GROUND - 40 + math.sin(j * .85 + .4) * 24, .8) for j in range(8)], IRIS)
    if i == 8: q = (CX - 45, GROUND - 66); f.glow(np.where(((np.abs(X - q[0]) < .8) & (np.abs(Y - q[1]) < 5)) | ((np.abs(Y - q[1]) < .8) & (np.abs(X - q[0]) < 5)) | (np.abs(X - q[0]) + np.abs(Y - q[1]) < 2.4), .95, 0) * ~f.solid, IRIS)     # there is always another one
    return f
CT = steps(Z, None, dict(n=(-1, -33), r=.02, lids=.55, hand=(-31, 13), el=(-19, 25), reach=.85, hr=-.7, late=-.4), dict(n=(1, -31), h1=7, r=.06, lids=.75, reach=.45, hand=(-32, 23), el=(-18, 26), hr=-1.4, lip=0., late=-.8), dict(n=(3, -30), h1=8, h2=-1, r=.10, reach=0., lids=.9, lip=.5, brow=-.4, late=-1.), dict(n=(-4, -37), h1=1, h2=-5, r=-.10, lids=.3, lip=1., fog=.45, late=1.2, brow=0.), dict(n=(-2, -34), h1=5, h2=-3, r=-.04, lids=.6, lip=.6, fog=1., draw=.10, late=1.6), dict(n=(0, -33), r=.03, draw=.45, late=.4), dict(n=(-3, -35), r=-.06, draw=.85, late=-.6), dict(n=(-1, -34), r=.04, draw=1., late=.4), dict(n=(-2, -34), r=-.02, lip=0., lids=.4, fog=.55, reach=.5, hand=(-32, 22), el=(-18, 26), hr=-1.3), dict(n=(-2, -35), h1=4, r=-.05, fog=.12, draw=0., reach=.95, late=.2, lids=.34, hand=(-33, 3), el=(-23, 22), hr=-.35), None)
def cast(i):
    if i in (0, 11): return idle(0)
    f = figure(**CT[i]); k = i - 4
    if 0 <= k <= 5:
        z = (5.2, 7.4, 7.8, 7., 5.6, 3.6)[k]; f.smoke([(CX + 34 * math.cos(a) * (1 + .05 * k) - 3, GROUND - 62 - 33 * math.sin(a) * (1 + .05 * k) - 1.6 * k, z * (.75 + .35 * math.sin(n * 2.3 + 1)), .98) for n, a in enumerate(np.arange(0, tau, tau / 11) + .10 * k)], FOG, seed=5)
    if 1 <= k <= 4: sparks(f, [(CX - 3 + 46 * math.cos(n * 1.27 + k * .3), GROUND - 62 - 44 * math.sin(n * 1.27 + k * .3), 1.1 if (n + k) % 2 else .8) for n in range(8)], IRIS)
    return f
HT = steps(Z, dict(x=7, n=(12, -34), h1=-3, h2=5, r=.30, lids=.0, lip=1., brow=-1., look=(1, 1), hand=(-24, -26), el=(-28, 2), hr=-.7, late=-2.6, crack=1), dict(x=12, y=5, n=(16, -33), h1=-6, h2=7, r=.42, hand=(-16, -36), el=(-28, -6), hr=-1.1, late=-3.4, crack=2), dict(x=11, y=0, n=(4, -30), h1=9, h2=-2, r=.02, w=1.04, lids=.1, lip=.4, hand=(-34, 6), el=(-24, 24), hr=.5, late=2., look=(-2.4, 1)), dict(x=7, n=(-2, -34), h1=5, h2=-3, r=-.10, w=1., brow=1., lids=.30, lip=0., crack=1, hand=(-35, -8), el=(-25, 18), hr=.1, late=1.), dict(x=3, n=(0, -35), r=-.02, brow=.6, late=-.6, look=(-2.4, -.6)), dict(x=1, n=(-2, -35), r=-.06, brow=.2, crack=0, late=.2), None)
def hurt(i):
    if i == 6: return idle(0)
    f = figure(**HT[i]); q = .28 * i
    if 1 <= i <= 3: bits(f, [(-14 - 30 * q, -66 - 26 * q + 70 * q * q, 1 + 3 * q, 2.2), (6 - 16 * q, -80 - 30 * q + 74 * q * q, 2 - 4 * q, 1.8)])
    return f
DT = steps(Z, dict(HT[0]), dict(HT[1]), dict(x=10, y=0, n=(2, -32), h1=8, h2=-2, r=.0, w=1., crack=2, lids=.0, lip=.4, brow=-1., look=(-2.6, 0), hand=(-32, -2), el=(-23, 21), hr=.05, late=1.6), dict(n=(3, -33), r=.05, crack=3, lip=1., look=(-2.8, .2), hand=(-30, -4), late=.4), dict(n=(5, -33), r=.10, out=1, lids=.0, hand=(-32, 2), hr=-.4, late=-.8), dict(n=(4, -31), h1=8, r=.04, out=3, reach=.8, lids=.5, hand=(-26, 12), hr=-.9, drop=None, late=.8), dict(n=(8, -32), h1=2, h2=4, r=.22, out=9, reach=0., crack=0, drop=(-27, -26, -.6), look=(2, 0), late=-1.6), dict(n=(16, -27), h1=2, h2=8, r=.72, w=.72, drop=(-31, -5, -1.2), rose=1., late=-3.), dict(n=(25, -12), h1=10, h2=18, r=1.30, w=.42, drop=(-32, -9, -1.5), late=-1.2), dict(n=(26, -9.5), h1=11, h2=19, r=1.47, w=.34, drop=(-33, -5.6, -1.57), late=-1.), dict(peep=0.), dict(peep=1., look=(6, 0)))
def death(i):
    f = figure(**DT[min(i, len(DT) - 1)])
    if 4 <= i: q = min(i - 4, 5); bits(f, [(x, y + 5 * q + 5.4 * q * q, a + q * .9 * (1 if -2.4 > y + 5 * q + 5.4 * q * q else 0) , z) for x, y, a, z in ((-6, -58, .3, 3.4), (4, -50, 1.4, 2.8), (12, -64, 2.2, 3.), (-13, -72, .9, 2.6), (20, -56, 2.9, 2.4))[:1 + 2 * q]])
    if i in (9, 10): dust(f, CX + 44, GROUND - 1, 9, 40, 1.1 if i == 9 else .65, 6)
    f.gone = {11: .10, 12: .27, 13: .47, 14: .68, 15: .90, 16: 9}.get(i, 0); return f
CLIPS = dict(idle=(idle, 24), attack=(attack, 10), cast=(cast, 12), hurt=(hurt, 7), death=(death, 17)); STRIKES = dict(attack=[5]); VOICE, LIGHT, BITS = 'glassgolem', IRIS, SILV
