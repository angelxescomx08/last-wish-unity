"""Tenazas Vivas: a pair of tongs that walks on its own handles. The rivet is its only eye, and it goes everywhere with what it bit off the last shield."""
import kit; CANVAS = (296, 190, 176, 170); kit.canvas(*CANVAS)
from kit import *
IRON = ramp('0b0b16', '21273a', '414b62', '707e96', 'a9b7c8', 'ebf3f4'); SCALE = ramp('2a1218', '5e2c22', '98502c', 'cc8446'); HOT = ramp('4a0f1c', '9c2018', 'e2541a', 'ff9c34', 'ffd880', 'fffbe6'); GRIP = ramp('2c0818', '6c1426', 'ac2c30', 'e06448', 'ffae80'); BRASS = ramp('3a1c10', '8a541a', 'd0962e', 'f8da74', 'fffbd2'); PIT = ramp('06050c', '15101e'); SHIELD = ramp('0e1844', '20408e', '3f78cc', '8cc0f0'); WOOD = ramp('3a1c14', '7a4424', 'b87c40', 'ecc07c'); LAMP = ramp('6a1408', 'f07818', 'ffdc50', 'fffce0')
PALETTE = IRON + SCALE + HOT + GRIP + BRASS + PIT + SHIELD + WOOD
#  hip: where the rivet is; hd: the turn of its head; op: how far it opens; near, far: (foot x, foot y, bow of the handle, turn of the foot); heat: how red the jaws are; prey: the piece of shield (None: in its mouth; or x, y, turn on the floor); eye: where it is when it is no longer in its place
BASE = dict(hip=(13., -63.), hd=.06, op=.13, near=(25., 0., 6., 0.), far=(-11., 0., -5., 0.), heat=.42, eyes=.95, brow=.5, look=(-2., .3), prey=None, eye=None, chew=0., part=0., hold=1.)
def figure(**kw):
    p = dict(BASE); p.update(kw); f = Fig(); hx_, hy = CX + p['hip'][0], GROUND + p['hip'][1]; hd, op = p['hd'], p['op']; pr = p['part']
    def iron(m, R, lo=0., seed=0):
        v = relief(m, R) + lo + .20 * (noise(X * .33 + seed, Y * .33, 5) - .5); f.part(m, IRON, v); f.ink(m & (noise((X - hx_) * .16 + seed * 3, (Y - hy) * .16, 9) > .70), SCALE, v + .02); return m
    # a handle that is a leg: iron above, and the leather of the grip as a stocking
    def leg(d, lo, seed):
        fx, fy, bow, turn = d; ax, ay = CX + fx, min(GROUND, GROUND + fy) - 5; a, b = hx_ + (pr * 9 if lo > -.05 else -pr * 9), hy + pr * 3; dx, dy = ax - a, ay - b; L = math.hypot(dx, dy) or 1; nx, ny = dy / L, -dx / L
        C = [(a - dx * .05, b - dy * .05), (a + dx * .20 + nx * bow * .95, b + dy * .20 + ny * bow * .95), (a + dx * .46 + nx * bow * 1.1, b + dy * .46 + ny * bow * 1.1), (a + dx * .76 - nx * bow * .30, b + dy * .76 - ny * bow * .30), (ax, ay)]
        iron(tube(C, (7., 5.4, 4., 3.8, 4.2), 56)[0], 5, lo, seed); c, s = math.cos(turn), math.sin(turn); F = lambda *W_: [(ax + u * c - v * s, ay + u * s + v * c) + tuple(e) for u, v, *e in W_]
        # its foot: the end of the handle, beaten flat and curled
        iron(ring(F((4, -3), (5.4, 1), (4.6, 5.4, 1), (-9, 5.4, 1), (-13.4, 3.8), (-13.6, .4), (-10.6, -1.2), (-8, .4), (-4, -1.4))), 3, lo + .06, seed); f.flat(np.hypot(X - F((-11.2, 1.8))[0][0], Y - F((-11.2, 1.8))[0][1]) < 1, IRON[0])
        t = np.linspace(.50, .97, 60); q = curve(C, t); w = np.interp(t, (.5, .55, .75, .94, .97), (4.4, 5.1, 4.7, 5., 4.4)); best = np.full((H, W), 9.); at_ = np.zeros((H, W))
        for (x, y), r, k in zip(q, w, t): e = np.hypot(X - x, Y - y) / r; z = e < best; best = np.where(z, e, best); at_ = np.where(z, k, at_)
        m = best < 1; side = (X - np.interp(at_, t, q[:, 0])) * nx + (Y - np.interp(at_, t, q[:, 1])) * ny; g = np.sin(at_ * 95 + side * .55); f.part(m, GRIP, relief(m, 6) + lo + .02 + .13 * g); f.flat(m & (g < -.90) & (best < .95), GRIP[0])
        for e, r in ((.50, 5.), (.97, 4.8)): z = curve(C, e); z2 = curve(C, e + .02); u, v = z2[0] - z[0], z2[1] - z[1]; h = math.hypot(u, v) or 1; f.limb([(z[0] - v / h * r, z[1] + u / h * r), (z[0], z[1] + .6), (z[0] + v / h * r, z[1] - u / h * r)], (1.6, 1.9, 1.6), BRASS, lo + .1, n=14)
        return C
    far = leg(p['far'], -.20, 2.)
    # the jaws: each one bows out of the rivet and comes back to meet the other; what they bite they bite with the flat
    c, s = math.cos(hd), math.sin(hd)
    def J(q, k, off=(0., 0.)): a = hd + k; ca, sa = math.cos(a), math.sin(a); return (hx_ + off[0] + q[0] * ca - q[1] * sa, hy + off[1] + q[0] * sa + q[1] * ca) + tuple(q[2:])
    kd, ku = -op * .55, op * .60; ofu, ofd = (pr * 9, pr * 3), (-pr * 9, pr * 6)
    def red(m, k, off, lo):                                            # the colour of the heat, from the tip inwards
        z = J((-58, 0), k, off); d = np.hypot(X - z[0], Y - z[1]); h = p['heat'] * 1.28 - d / 58 + .16 * (noise(X * .3, Y * .3, 14) - .5) + (BAYER - .5) * .10; v = relief(m, 6) - .5
        for n in range(5): f.ink(m & (h > n * .155), HOT, .10 + .165 * n + v * .30 + lo * .5, .3)
        if p['heat'] > .7: f.glow(np.where(m & (h > 1.0), .62 + .35 * (h - 1.), 0), HOT)
    # what is left of a shield: it takes it everywhere
    if p['hold'] > .5 or p['prey']:
        if p['prey']: sx, sy, sr = CX + p['prey'][0], GROUND + p['prey'][1], p['prey'][2]
        else: q = J((-46 + p['chew'], 5), 0); sx, sy, sr = q[0], q[1], hd * .7 + .14 + p['chew'] * .06
        cs, ss = math.cos(sr), math.sin(sr); U = lambda *L: [(sx + u * cs - v * ss, sy + u * ss + v * cs) + tuple(e) for u, v, *e in L]; lu, lv = (X - sx) * cs + (Y - sy) * ss, -(X - sx) * ss + (Y - sy) * cs
        m = ring(U((-15, -4, 1), (-9, -1.6, 1), (-6, -6.4, 1), (1, -3.6, 1), (5, -6.6, 1), (9, -2, 1), (16, -4, 1), (15.6, 6), (12, 16), (6, 23), (0, 27), (-6, 23), (-12, 16), (-15.6, 6))); f.part(m, BRASS, relief(m, 4) + .04); e = np.hypot(lu / 13., (lv + 2) / 25.4) + .10 * (np.abs(lu) > 9); m2 = m & (e < .93) & ~grow(grow(~m)); band = np.abs(lu * .8 + lv * .55 - 6) < 4.2
        f.part(m2, SHIELD, .66 - .022 * lu - .008 * lv + .16 * (noise(lu * .7, lv * .10, 3) - .5)); f.ink(m2 & band, WOOD, .86 - .02 * lu); [f.stroke(U((x, -4), (x * .96, 12), (x * .8, 24)), SHIELD[0], .5, m2) for x in (-7.4, 0, 7.4)]; b = U((0, 7))[0]; f.orb(b[0], b[1], 4.2, 4.2, BRASS, .12); f.stroke(U((-9, 14), (-5, 16.6), (-6.6, 20)), SHIELD[0], .6, m2)
        for u, v in ((-13, 2), (13, 2), (-9.6, 15.4), (9.6, 15.4), (0, 23.6)): q = U((u, v))[0]; f.flat(np.hypot(X - q[0], Y - q[1]) < .9, BRASS[4])
        [f.slab(U((u - 1.6, -2), (u + 1.6, -3), (u + .6, -7.4)), WOOD, .8) for u in (-10.4, 3, 12)] if p['prey'] or op > .5 else None
    if p['prey']: leg(p['near'], .04, 0.)
    DN = ((5, 6), (0, 12), (-9, 18), (-20, 20.6), (-30, 17), (-37, 11.4), (-46, 10.4), (-56, 9), (-60, 4, 1), (-57, .6, 1), (-46, 1), (-38, 1.4), (-32, 7), (-26, 11.4), (-19, 12), (-12, 8), (-6, 1), (0, -6)); m = ring([J(q, kd, ofd) for q in DN]); iron(m, 6, -.10, 4.); red(m, kd, ofd, -.1)
    for k in range(5): x = -40 - 3.9 * k; f.slab([J((x + 1.9, 1.8), kd, ofd), J((x - 1.9, 1.8), kd, ofd), J((x - .3, -3.6 + .5 * (k % 2)), kd, ofd)], HOT if p['heat'] > .5 else IRON, .84)
    if not p['prey']: leg(p['near'], .04, 0.)
    UP = ((-5, 6), (-1, -7), (-8, -15), (-19, -21), (-30, -20), (-38, -14), (-48, -13), (-57, -11.6), (-63, -6), (-62, .4, 1), (-58, -2.4, 1), (-48, -3.2), (-38, -3.4), (-32, -9), (-25, -12.6), (-18, -11.4), (-12, -6), (-4, 4)); UP = ((4, 7), (6, -3), (1, -11), (-8, -18), (-20, -22), (-31, -19.6), (-38, -14), (-48, -13), (-57, -11.6), (-63, -6), (-62.4, 1, 1), (-58, -2, 1), (-47, -2.8), (-38, -3), (-32, -8.4), (-26, -12.4), (-19, -12.6), (-13, -8), (-7, 0), (-4, 6))
    m = ring([J(q, ku, ofu) for q in UP]); iron(m, 6, .08, 1.); red(m, ku, ofu, .1)
    for k in range(5): x = -41 - 3.9 * k; f.slab([J((x + 1.9, -3.6), ku, ofu), J((x - 1.9, -3.6), ku, ofu), J((x + .3, 2.2 - .5 * (k % 2)), ku, ofu)], HOT if p['heat'] > .5 else IRON, .94)
    f.stroke([J(q, ku, ofu) for q in ((0, -9), (-9, -16), (-20, -19.8), (-30, -17.8))], IRON[5], .7, m); f.stroke([J(q, ku, ofu) for q in ((-40, -12), (-50, -11), (-57, -9.6))], HOT[5] if p['heat'] > .35 else IRON[5], .5, m)
    # the rivet: an eye with its iron lid and its washer
    ex, ey, er = (hx_, hy, hd) if not p['eye'] else (CX + p['eye'][0], GROUND + p['eye'][1], p['eye'][2])
    if p['eye']: f.orb(hx_ + pr * 9, hy + pr * 3, 4., 4., PIT, .2)
    f.orb(ex, ey, 11.4, 11.2, BRASS, .02)
    for k in range(8): a = er + k * tau / 8 + .3; f.flat(np.hypot(X - ex - 9.7 * math.cos(a), Y - ey - 9.5 * math.sin(a)) < .95, BRASS[0])
    f.flat(np.hypot((X - ex) / 8.2, (Y - ey) / 8.) < 1, PIT[0]); o = p['eyes']; f.eye(ex, ey, 7.2, 7., LAMP, o, .16 * p['brow'] + er * .4, PIT[0], look=p['look']); f.flat((np.hypot((X - ex - p['look'][0]) / 1.7, (Y - ey - p['look'][1]) / 3.) < 1) & (o > .3), PIT[0])
    if not p['eye']: br = p['brow']; f.form([J(q, 0) for q in ((-12, -3 + 3.4 * br), (-10.4, -8.4 + 2 * br), (-2, -13), (8, -12.4), (13, -8), (10, -7), (3, -8.6), (-4, -6 + br), (-9, -1 + 3 * br))], IRON, 3, .12)
    f.p = p; f.ex = (ex, ey); return f
def crack(f, x, y, k, r=HOT):                                       # what jumps when two irons meet: short straight lines, long and short by turns
    for n in range(11): a = n * tau / 11 + .2; d0, d1 = 9 + 7 * k, (20 if n % 2 else 30) + 9 * k; f.glow(tube([(x + d0 * math.cos(a), y + d0 * math.sin(a)), (x + d1 * math.cos(a), y + d1 * math.sin(a))], (1.7 - k, .3), 16)[0] * (.95 - .3 * k) * ~f.solid * (Y < GROUND), r)
def idle(i):
    t, b, l, l2, l3 = sway(i); g = {12: -.05, 13: .09, 14: -.10, 15: .10, 16: -.09, 17: .07, 18: -.03}.get(i, 0.); tap = max(0, math.sin(tau * (t * 4))) if i < 7 else 0      # it worries its piece of shield as a dog its shoe
    return figure(hip=(13 + .8 * l - 14 * g * .4, -63 - 1.3 * b + (2 if g else 0)), hd=.06 + .03 * l2 + g, op=.13 + .03 * l3 - .05 * (g != 0), near=(25, 0, 6 - 1.2 * b, 0.), far=(-11, -3.4 * tap, -5 + 1.2 * b, -.25 * tap), eyes={8: .5, 9: .08, 10: .5}.get(i, .95 - .25 * (g != 0)), brow=.5 + .5 * (g != 0), chew=6 * g, heat=.42 + .05 * l2)
ZERO = idle(0).p
AT = steps(ZERO, None, dict(hip=(18, -56), hd=.0, op=.04, near=(25, 0, 10, 0.), far=(-11, 0, -9, 0.), brow=.9, eyes=.8), dict(hip=(27, -45), hd=.40, op=.02, near=(26, 0, 17, 0.), far=(-10, 0, -15, 0.), brow=1.2, eyes=.65), dict(hip=(21, -62), hd=.40, op=1.2, near=(27, 0, 4, 0.), far=(-22, -9, -7, -.3), prey=(-34, -24, .7), eyes=1.1, brow=.8),
    dict(hip=(-24, -72), hd=.26, op=1.32, near=(26, -9, 9, .75), far=(-62, -22, -9, -.45), prey=(-36, -14, 1.45), eyes=1.15, heat=.55), dict(hip=(-46, -50), hd=-.20, op=-.03, near=(-4, 0, 14, .1), far=(-82, 0, -9, 0.), eyes=.6, brow=1.3, heat=.72), dict(hip=(-43, -46), hd=-.30, op=-.04, near=(-4, 0, 17, 0.), far=(-82, 0, -13, 0.), heat=.6), dict(hip=(-1, -40), hd=-.50, op=.34, near=(21, 0, 18, 0.), far=(-20, 0, -15, 0.), prey=(-44, -15, 1.25), eyes=.95, brow=.6, heat=.5), dict(hip=(8, -58), hd=.16, op=.16, prey=None, near=(23, 0, 9, 0.), far=(-14, -5, -7, -.2), heat=.45, chew=1.), dict(hip=(13, -61), hd=.02, op=.10, near=(25, 0, 7, 0.), far=(-11, 0, -6, 0.), brow=.5, chew=0., heat=.42))
def attack(i):
    f = idle(0) if i == 0 else figure(**AT[i])
    if i == 4: dust(f, CX + 14, GROUND - 1, 6, 18, .8, 3)
    if i == 5: x, y = CX - 104, GROUND - 38; f.glow(blast(x, y, 15, 1.2, 4) * ~f.solid, HOT); crack(f, x, y, 0); dust(f, CX - 56, GROUND - 1, 8, 36, .9, 4)
    if i == 6: crack(f, CX - 100, GROUND - 32, .8); dust(f, CX - 56, GROUND - 2, 8, 42, .6, 4)
    return f
CT = steps(ZERO, None, dict(hip=(14, -58), hd=.0, op=.03, near=(26, 0, 9, 0.), far=(-12, 0, -8, 0.), eyes=.7, brow=1., heat=.55), dict(hip=(15, -52), hd=-.10, op=.0, near=(29, 0, 13, 0.), far=(-15, 0, -11, 0.), eyes=.4, heat=.75), dict(hip=(14, -49), hd=-.14, near=(31, 0, 15, 0.), far=(-17, 0, -13, 0.), eyes=.25, heat=.95), dict(hip=(13, -60), hd=.12, op=.05, near=(31, 0, 7, 0.), far=(-17, 0, -6, 0.), eyes=1.15, brow=1.3, heat=1.25), dict(hip=(13, -64), hd=.18, op=.07, heat=1.5), dict(hip=(13, -62), hd=.15, heat=1.6), dict(hip=(13, -63), hd=.17, heat=1.5), dict(hip=(13, -61), hd=.14, op=.06, heat=1.25, eyes=1.), dict(hip=(13, -60), hd=.10, near=(28, 0, 7, 0.), far=(-14, 0, -6, 0.), heat=.95, brow=.9), dict(hip=(13, -62), hd=.07, op=.1, near=(26, 0, 6, 0.), far=(-12, 0, -5, 0.), heat=.65, brow=.6, eyes=.95), None)
def cast(i):
    if i in (0, 11): return idle(0)
    f = figure(**CT[i])
    if 4 <= i <= 9:                                                # the iron breathes fire: small tongues along both jaws, and what it lets go
        k = 1 - abs(i - 6) / 5; hx_, hy = CX + f.p['hip'][0], GROUND + f.p['hip'][1]; a = f.p['hd'] + .07; back = ~f.solid
        for n in range(8): u, v = -16 - 6.4 * n, (-22 if 1 < n < 3 else -20 if n < 2 else -13); x, y = hx_ + u * math.cos(a) - v * math.sin(a), hy + u * math.sin(a) + v * math.cos(a); q = tongue(x, y + 5, (13 + 7 * ((n * 5 + i * 3) % 4)) * k * (.6 + .06 * n), 5.5, 3 * math.sin(n * 2 + i), i * .29 + n * .37, 3); f.glow(q * back, HOT)
        sparks(f, [(hx_ - 8 - (n * 23 + i * 5) % 62, hy - 20 - (n * 17 + i * 11) % 46, 1.1 if n % 2 else .8) for n in range(9)], HOT)
    return f
HT = steps(ZERO, dict(hip=(21, -65), hd=.48, op=.95, near=(28, 0, 3, 0.), far=(4, -18, -7, .5), prey=(-24, -92, -.7), eyes=.2, brow=-.5), dict(hip=(28, -62), hd=.58, op=1.05, near=(31, 0, 3, 0.), far=(10, -24, -8, .7), prey=(-32, -106, -1.8), eyes=.14), dict(hip=(26, -55), hd=.44, op=1.0, near=(32, 0, 9, 0.), far=(-4, 0, -9, 0.), prey=(-30, -104, -3.), eyes=1.15, brow=-.2, look=(-1.4, -3)), dict(hip=(21, -54), hd=.34, op=.95, near=(30, 0, 10, 0.), prey=(-27, -86, -4.4), look=(-2.4, -2.4)), dict(hip=(16, -54), hd=-.04, op=.08, near=(27, 0, 11, 0.), far=(-9, 0, -10, 0.), prey=None, eyes=.5, brow=1., look=(-2, .3), chew=1.5), dict(hip=(13, -61), hd=.10, op=.14, near=(25, 0, 7, 0.), far=(-11, 0, -6, 0.), eyes=.9, brow=.7, chew=0.), None)
def hurt(i): return idle(0) if i == 6 else figure(**HT[i])
DT = steps(ZERO, dict(HT[0]), dict(HT[1]), dict(hip=(26, -57), hd=.30, op=.8, near=(32, 0, 8, 0.), far=(-4, 0, -9, 0.), prey=(-40, -58, -3.4), eyes=1.15, brow=-.8, look=(0, 0)), dict(hip=(24, -58), hd=.12, op=.5, prey=(-44, -15, -4.9), eye=(17, -60, -.7), eyes=1.2, part=.12, heat=.36), dict(eye=(4, -44, -1.9), part=.45, hip=(24, -52), hd=.10, op=.7, near=(38, 0, 6, .1), far=(-10, 0, -4, 0.), look=(1, 1)), dict(eye=(-8, -11.6, -3.4), part=.8, hip=(24, -40), hd=.16, op=.62, near=(48, 0, 4, .1), far=(-20, 0, -4, 0.), heat=.28), dict(eye=(-22, -14, -5.), part=1., hip=(26, -27), hd=.30, op=.50, near=(60, 0, 3, .1), far=(-30, 0, -3, 0.), heat=.2), dict(eye=(-40, -11.6, -7.6), hip=(27, -21), hd=.24, op=.34, near=(68, 0, 2, .0), far=(-36, 0, -2, 0.), heat=.12), dict(eye=(-58, -11.6, -10.2), eyes=1., heat=.05), dict(eye=(-66, -11.6, -11.7), eyes=.6, look=(1, 1)), dict(eye=(-69, -11.6, -12.4), eyes=.12, heat=0.))
def death(i):
    f = figure(**DT[min(i, len(DT) - 1)])
    if i in (6, 7): dust(f, CX + 24, GROUND - 1, 10, 42, 1.1 if i == 6 else .65, 6)
    f.gone = {11: .10, 12: .27, 13: .47, 14: .68, 15: .90, 16: 9}.get(i, 0); return f
CLIPS = dict(idle=(idle, 24), attack=(attack, 10), cast=(cast, 12), hurt=(hurt, 7), death=(death, 17)); STRIKES = dict(attack=[5]); VOICE, LIGHT, BITS = 'guillotine', HOT, IRON
