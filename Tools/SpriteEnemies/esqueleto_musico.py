"""Esqueleto Laudista: he took out three ribs to make himself a lute. He sits on its case, that is a coffin, and plays for coins."""
import kit; CANVAS = (256, 160, 162, 142); kit.canvas(*CANVAS)
from kit import *
BONE = ramp('241c34', '63566c', 'a59490', 'dccbae', 'fcf4de'); RED = ramp('260a1e', '5a1234', '9e2444', 'd84e56', 'ff9c84'); TEAL = ramp('0a1f2e', '164a5a', '2a8688', '74ceb4'); LUTE = ramp('2a1222', '642e22', 'a65e2a', 'e09a44', 'ffd888'); CASE = ramp('100b18', '2a1c2e', '4a3242', '745256'); GOLD = ramp('4a2410', 'a0621c', 'e0a030', 'ffe07a'); SONG = ramp('4a1060', 'b03cb0', 'f58ae0', 'fff0ff')
PALETTE = BONE + RED + TEAL + LUTE + CASE + GOLD
#  hip, ch, head: pelvis, chest and skull (place, turn); lute: the middle of its bowl and where the neck points; grip: 0 he plays it, 1 he has it by the neck, as a club; e1, h1: near elbow and hand; e2, h2: the far ones; k1, f1: near knee and foot (its turn); k2, f2: far ones
BASE = dict(hip=(11., -28.), ch=(8., -54., 0.), head=(-5., -77.5, 0.), neck=1, jaw=.25, eyes=.85, lute=(4., -39., 3.42), grip=0, e1=(25., -45.), h1=(9., -37.), e2=(-10., -47.), k1=(-18., -33.), f1=(-28., -14., .35), k2=(-12., -26.), f2=(-15., 0., 0.), hat=0., plume=0., cape=0., tip=0., coins=(), notes=(), strings=0., case=0.)
def figure(**kw):
    p = dict(BASE); p.update(kw); f = Fig(); G = lambda x, y: (CX + x, min(GROUND + .5, GROUND + y)); frame = lambda o, a, k=1.: (lambda u, v, *z: G(o[0] + (u * math.cos(a) - v * math.sin(a)) * k, o[1] + (u * math.sin(a) + v * math.cos(a)) * k) + z)
    C, S, L = frame(p['ch'], p['ch'][2]), frame(p['head'], p['head'][2]), frame(p['lute'], p['lute'][2]); hp = p['hip']
    # the case he sits on: a small coffin, with its handle and its brass
    k = p['case']; B = lambda *q: [G(x + (y * -.12) * k, y) for x, y in q]
    f.form([z + (1,) for z in B((-9, 0), (-9, -8), (2, -22), (30, -22), (38, -14), (38, 0))], CASE, 5, .10, .1); f.stroke(B((-8, -7.6), (3, -18.6), (30, -18.6), (37, -12)), CASE[0], .7); f.stroke(B((3, -20.6), (29, -20.6)), CASE[3], .6); f.stroke(B((8, -18), (8, -1)), CASE[1], .6); f.stroke(B((22, -18), (22, -1)), CASE[1], .6)
    for x, y in ((-7, -2), (35, -2), (33, -14)): q = B((x, y))[0]; f.orb(q[0], q[1], 1.8, 1.8, GOLD, .05)
    f.slab(B((13, -15), (17, -15), (17, -3), (13, -3)), GOLD, .42); f.slab(B((10, -12.4), (20, -12.4), (20, -9.4), (10, -9.4)), GOLD, .58)
    # his cap on the floor, for whoever wants to pay
    q = G(-40, 0); f.form([(q[0] - 9, q[1] - 5), (q[0] - 6, q[1] + .4), (q[0] + 6, q[1] + .4), (q[0] + 9, q[1] - 5)], BONE, 4, -.06); f.flat(ball(q[0], q[1] - 5.4, 8.4, 1.8)[0], BONE[0]); [f.orb(q[0] + a, q[1] - 5.8 - b, 2., 1.2, GOLD, .15) for a, b in ((-4, 0), (3, .2), (-.6, 1.4))]
    # half cape, that hangs behind
    c = p['cape']; f.form([C(1, -9), C(9, -10), C(16 + c, 0), C(21 + 3 * c, 14), C(22 + 5 * c, 27) + (1,), C(17 + 4 * c, 23), C(13 + 4 * c, 29) + (1,), C(8 + 2 * c, 20), C(4, 6)], RED, 7, -.10); [f.stroke([C(a, -5), C(a + 5 + c, 8), C(a + 7 + 3 * c, 21)], RED[1 if j else 3], .8) for j, a in enumerate((6, 9))]
    def leg(K, F, lo, side):                                       # a stocking that has lost its calf, a shin and a shoe with too much point
        a, b, d = G(hp[0] + side, hp[1] + 1), G(*K), G(F[0], F[1] - 4); u, v = (b[0] - a[0]), (b[1] - a[1]); n = math.hypot(u, v) or 1; nx, ny = -v / n, u / n
        f.limb([(a[0] + u * .3, a[1] + v * .3), (a[0] + u * .8, a[1] + v * .8), b], (2.4, 2., 3.3), BONE, lo, n=24); m = [((b[0] * (1 - t) + d[0] * t), (b[1] * (1 - t) + d[1] * t)) for t in (0, .2, .55, .85, 1)]; f.limb(m, (3.2, 2., 1.5, 1.8, 2.4), BONE, lo + .04, n=30); f.stroke([(b[0] - 1.6, b[1] + 1), (b[0] + 1.4, b[1] + 1.8)], BONE[1], .6)
        T = frame((F[0], F[1]), F[2]); q = p['tip']; f.form([T(3.4, -7), T(4.6, -2), T(4, .4), T(-6, .6), T(-12, -.6), T(-17, -4 - q), T(-17.4, -8.4 - 1.6 * q) + (1,), T(-13, -5 - .6 * q), T(-7, -4.4), T(-2.6, -8)], TEAL, 3, lo + .1); q2 = T(-17.4, -9.4 - 1.6 * q); f.orb(q2[0], q2[1], 1.9, 1.9, GOLD, .2); f.form([T(-4, -8.4), T(4.6, -8), T(4.4, -5.6), T(-4, -6)], RED, 2, lo + .2)
        w = lambda t, s: (a[0] + u * t + nx * s, a[1] + v * t + ny * s); f.form([w(-.25, -7), w(.2, -8.6), w(.56, -6.2), w(.66, -3), w(.66, 3), w(.56, 6), w(.2, 7.6), w(-.25, 6)], TEAL, 6, lo + .04); [f.stroke([w(-.1, s), w(.25, s * 1.25), w(.6, s * .7)], RED[2 + (lo > -.05)], 1.2) for s in (-4.6, 0, 4.6)]; f.stroke([w(.62, -3.6), w(.64, 0), w(.62, 3.6)], GOLD[2], .8)
    def neck_hand(u, lo): [f.limb([L(u - 1.6 + 2 * j, 3.4), L(u - 1.9 + 2 * j, -.4), L(u - 1.3 + 2 * j, -3)], (1.3, 1.2, .9), BONE, lo + .06, n=12, line=BONE[0]) for j in range(3)]
    def arm(sh, E, h, lo):                                          # a puffed sleeve with its slashes; from the elbow down, what is left of him
        a, b = C(*sh), G(*E); d = ((b[0] + h[0]) / 2, (b[1] + h[1]) / 2); f.limb([((a[0] + b[0] * 2) / 3, (a[1] + b[1] * 2) / 3), b, ((b[0] * 2 + h[0]) / 3, (b[1] * 2 + h[1]) / 3), d, h], (2., 2.8, 1.7, 1.5, 2.2), BONE, lo + .02, n=36); f.stroke([((b[0] * 2 + h[0]) / 3 + 1.2, (b[1] * 2 + h[1]) / 3 + 1.4), ((b[0] + 2 * h[0]) / 3 + .8, (b[1] + 2 * h[1]) / 3 + 1.2)], BONE[1], .5)
        u, v = b[0] - a[0], b[1] - a[1]; n = math.hypot(u, v) or 1; w = lambda t, s: (a[0] + u * t - v / n * s, a[1] + v * t + u / n * s); f.form([w(-.35, -3), w(-.2, 5), w(.2, 7.4), w(.6, 5.4), w(.76, 2.6), w(.76, -2.6), w(.6, -5.6), w(.2, -7.6), w(-.2, -6)], RED, 6, lo + .06); [f.stroke([w(-.1, s * .8), w(.2, s * 1.3), w(.6, s * .8)], TEAL[3 if lo > -.05 else 2], 1.) for s in (-3, 1.6)]; f.stroke([w(.72, -3.2), w(.76, 0), w(.72, 3.2)], GOLD[2], .8)
    def lute():                                                     # its bowl is made with what he took from his own side
        for x, a in ((-10.6, 9), (-4.6, 12.4), (2, 11.6), (8, 8)): f.limb([L(x, 4 - a), L(x - 1.4, -.8 - a), L(x + .4, -4.6 - a), L(x + 4.4, -5.4 - a)], (1.9, 1.9, 1.6, .7), BONE, .06, n=20, line=BONE[0])
        f.slab([L(12, -3.4), L(43, -2.6), L(43, 2.6), L(12, 3.4)], CASE, .5, .1); f.slab([L(43, -2), L(46.4, -2.4), L(50, 9), L(46.6, 10.6), L(42.6, 2)], LUTE, .45); [f.limb([L(44.4 + j * 1.5, 1.6 + j * 2.8), L(49 + j * 1.5, -.2 + j * 2.8)], (.9, 1.2), BONE, .1, n=8) for j in range(3)]; [f.limb([L(44 + j * 1.5, 3 + j * 2.8), L(40.4 + j * 1.4, 4.8 + j * 2.8)], (.9, 1.2), BONE, 0, n=8) for j in range(3)]
        m = f.form([L(-15, 0), L(-13, -8.6), L(-6, -12.6), L(3, -11.4), L(11, -6), L(17, -2.8), L(17, 2.8), L(11, 6), L(3, 11.4), L(-6, 12.6), L(-13, 8.6)], LUTE, 4, .10, .06); [f.stroke([L(-13, j), L(11, j * .6)], LUTE[2], .5) for j in (-7, 7)]; [f.stroke([L(x, -1.8), L(x, 1.8)], GOLD[2], .5) for x in (22, 27, 32, 37)]
        q = L(5, 0); d = np.hypot(X - q[0], Y - q[1]); f.flat(d < 5.6, LUTE[1]); f.flat(d < 4.4, CASE[0]); f.flat(d < 1.3, LUTE[2]); f.slab([L(-10.6, -4.6), L(-8, -4.6), L(-8, 4.6), L(-10.6, 4.6)], CASE, .4)
        for j in range(3): s = p['strings'] * (1 if j % 2 else -1); f.stroke([L(-9, -2.6 + 2.6 * j), L(8, -2.4 + 2.4 * j + s), L(26, -2 + 2 * j - s * .6), L(43, -1.6 + 1.6 * j)], BONE[3] if j != 1 else GOLD[3], .6, inside=f.solid, n=110)
        return m
    ng = p['grip']; h2 = L(33, 0) if not ng else L(26, 0); h1 = G(*p['h1']) if not ng else L(37, 0)
    leg(p['k2'], p['f2'], -.16, -1)
    if ng: arm((-3, -6), p['e2'], h2, -.14)
    # his back and his side: where the ribs were there are now stumps
    f.limb([G(hp[0], hp[1] - 1), G(hp[0] + 3, hp[1] - 9), C(6, 7), C(3, -8)] + ([S(6, 8)] if p['neck'] else [C(0, -14)]), (3.2, 2.7, 2.5, 2.3, 2.), BONE, -.12, lambda q, d: -.22 * (np.sin(q * 62) > .45), n=50)
    f.form([C(-10, -3), C(-8, -9), C(0, -11), C(8, -8), C(10, 0), C(8, 9), C(2, 13), C(-6, 11), C(-10, 5)], CASE, 6, -.12)
    f.limb([C(-9, -8), C(-10.6, 0), C(-8.6, 8)], (1.6, 1.8, 1.4), BONE, .1, n=20)
    for j, y in enumerate((-7.4, -3.2, 1., 5.2, 9.2)):
        if j == 2: f.limb([C(8, y - 1), C(6.6, y + 1.6)], (1.7, 1.2), BONE, -.02, n=10); f.limb([C(-10, y + .6), C(-7, y + 1.4)], (1.5, 1.), BONE, .08, n=10); continue
        f.limb([C(8.4 - .4 * j, y - 1.6), C(5, y + 2.), C(-2, y + 2.6), C(-9.4 + .5 * j, y - .2)], (1.7, 1.7, 1.6, 1.2), BONE, .06, n=26)
    f.form([C(-9, -9.4), C(-3, -12.6), C(6, -11.6), C(10, -7.6), C(4, -7.4), C(-4, -8)], RED, 3, .08); f.stroke([C(-8, -9.2), C(-2, -8.6), C(6, -8.2)], GOLD[2], .8)
    f.form([G(hp[0] - 10, hp[1] - 4), G(hp[0] - 2, hp[1] - 8), G(hp[0] + 8, hp[1] - 6), G(hp[0] + 12, hp[1] + 1), G(hp[0] + 9, hp[1] + 7), G(hp[0] - 7, hp[1] + 7)], TEAL, 6, -.04); [f.stroke([G(hp[0] + x, hp[1] - 6), G(hp[0] + x * 1.3, hp[1] + 6)], RED[2], 1.3) for x in (2, 7)]
    leg(p['k1'], p['f1'], .04, 1)
    if ng: lute(); neck_hand(26, -.02); arm((8, -6), p['e1'], h1, .06); neck_hand(37, .06)
    # skull: long, thin and pleased with himself
    def skull():
        j = p['jaw']; f.form([S(-9, 7), S(-9.6, 11 + 5 * j), S(-6, 16 + 6 * j), S(-2, 15.4 + 6 * j), S(4, 10 + 3 * j), S(6.4, 4), S(3, 3)], BONE, 4, -.06); f.flat(ring([S(-8.4, 7.6), S(-8.4, 9.6 + 4 * j), S(-2, 9.8 + 4.4 * j), S(2.6, 7)]), BONE[0]); f.teeth(S(-8.6, 11 + 5 * j), S(-.6, 11 + 5 * j), 4, -2.4, BONE, .8, .95); f.form([S(-7.4, 14 + 6 * j), S(-3, 15 + 6 * j), S(-6.6, 21 + 6 * j) + (1,)], CASE, 2, .2)
        h = f.form([S(-9.6, -3), S(-8, -11), S(0, -14.4), S(8, -11.6), S(10.6, -4), S(8.6, 2), S(5, 4.4), S(2.6, 8.4), S(-9, 8.6), S(-10.8, 3)], BONE, 8, .07)
        for x, w, o in ((-6.4, 2.7, -.2), (1.8, 3.5, .15)): q = S(x, -1.2); f.flat((ball(q[0], q[1], w + .3, 4., p['head'][2] + o)[0]) & h, BONE[0]); f.eye(q[0], q[1] + .4, w - .5, 2.8, SONG, p['eyes'], -.3 if x < 0 else .25, BONE[0], look=(-.6, .2), cut=h)
        f.flat(ring([S(-4.6, 2.2), S(-6, 5), S(-3, 5.2)]) & h, BONE[0]); f.stroke([S(3.4, 4.4), S(6.4, 1.8)], BONE[1], .7); f.stroke([S(6, -7), S(8, -4), S(7.2, -1.4)], BONE[1], .5); f.teeth(S(-9, 7), S(1.6, 6.8), 5, 2.6, BONE, .98, .95)
        # the hat: velvet, fallen to one side, and the feather, that always arrives late
        a, w = p['hat'], p['plume']; f.form([S(4, -12), S(11 + a, -19 - w), S(22 + 2 * a, -23 - 2 * w), S(32 + 2 * a, -17 - 5 * w), S(37 + 3 * a, -6 - 7 * w) + (1,), S(29 + 2 * a, -10 - 4 * w), S(20 + a, -14 - 2 * w), S(10, -11)], TEAL, 4, .10); f.stroke([S(6, -13), S(20 + 2 * a, -18.6 - 2 * w), S(34 + 3 * a, -9 - 6 * w)], TEAL[0], .5); [f.stroke([S(13 + 5 * t + a, -17.4 - w + t * t), S(15.6 + 5.4 * t + a, -21 - w + 1.4 * t * t)], TEAL[1], .5) for t in range(4)]
        f.form([S(-12, -5.6), S(-12.8, -9), S(-10, -14.4), S(-2, -18.6 + a), S(9 + a, -19 + a), S(18 + a, -13.4 + 2 * a), S(20 + a, -5 + 2 * a), S(15 + a, -2.6 + 2 * a), S(11, -5.4), S(4, -9), S(-4, -8.6)], RED, 7, .08); f.stroke([S(-10, -13), S(-2, -14.6), S(6 + a, -18 + a)], RED[1], .7); f.stroke([S(0, -11), S(8 + a, -12 + a), S(14 + a, -10 + a)], RED[1], .7); f.form([S(-13, -6), S(-12, -9.6), S(-4, -11.2), S(4, -11), S(11.6, -7.4), S(11.4, -4.4), S(4, -7.8), S(-4, -7.8), S(-12, -4.4)], RED, 3, -.04); q = S(4, -10.4); f.orb(q[0], q[1], 2.2, 2.2, GOLD, .18)
    if p['neck']: skull()
    if not ng:
        arm((-3, -6), p['e2'], L(33, 4), -.08); lute(); neck_hand(33, .04); arm((8, -6), p['e1'], h1, .06)
        for t, z in ((-.5, 5.4), (0, 6.4), (.5, 5.6)): f.limb([h1, (h1[0] - z * .5, h1[1] + z * t * .6), (h1[0] - z * .8, h1[1] + z * t + 1.8)], (1.5, 1.2, .8), BONE, .12, n=14, line=BONE[0])
        f.limb([(h1[0] - 4, h1[1] - 1.6), (h1[0] - 7.4, h1[1] + 1.4), (h1[0] - 7, h1[1] + 5.4)], (1.2, 1.3, .7), BONE, .2, n=14)
    if not p['neck']: skull()
    for x, y, z in p['coins']: x, y = CX + x, min(GROUND - 1.4, GROUND + y); f.orb(x, y, .8 + 1.4 * abs(math.cos(z)), 2. if y < GROUND - 1.5 else 1.2, GOLD, .2)
    for x, y, z, k in p['notes']: note(f, CX + x, GROUND + y, z, k)
    f.p = p; return f
def note(f, x, y, z, k):                                            # a note that comes out crooked
    c, s = math.cos(z), math.sin(z); R = lambda u, v: (x + u * c - v * s, y + u * s + v * c); a = R(0, 0); hot = np.where(ball(a[0], a[1], 2.8, 2.1, z - .4)[0], k, 0)
    hot = np.maximum(hot, np.where(tube([R(2, -.6), R(2.2, -10)], (.75, .75), 24)[0], k * .9, 0)); hot = np.maximum(hot, np.where(tube([R(2.2, -10), R(6, -7.4), R(6, -4)], (1.1, .7), 18)[0], k * .75, 0)); f.glow(hot * (~f.solid), SONG)
def idle(i):
    t, b, l, l2, l3 = sway(i); st = math.sin(tau * 3 * t); tap = max(0., math.sin(tau * 2 * t))                 # three strums a breath, and the foot that keeps the wrong time
    N = [((i / 24 + k * .5) % 1) for k in range(2)]
    return figure(ch=(8 + .5 * l, -54 - .9 * b, -.02 * l), head=(-5 + .8 * l2, -77.5 - .9 * b + .3 * l2, .07 * l2), lute=(4, -39 - .4 * b, 3.42 + .025 * l2), h1=(9 + .5 * st, -37 - .4 * b + 2.6 * st), e1=(25 + .4 * l, -45 - .5 * b + .7 * st), e2=(-10, -47 - .5 * b), f1=(-28 - .8 * tap, -14 - 1.4 * tap, .35 - .3 * tap), tip=1.2 * tap, hat=.8 * l2, plume=.7 * l3, cape=.5 * l3, strings=.5 * abs(st), eyes={13: .5, 14: .1, 15: .55}.get(i, .85), jaw=.2 + .16 * max(0, l2),
        notes=[(-46 - 10 * u + 4 * math.sin(6 * u + k), -66 - 22 * u, -.2 + .5 * math.sin(5 * u + k), .5 * min(1, 5 * u) * min(1, 3 * (1 - u))) for k, u in enumerate(N) if .04 < u < .96])
# he stands up with it by the neck: what he does to it is no longer music
UP = dict(grip=1, coins=(), notes=())
AT = steps(BASE, None, dict(hip=(13, -28), ch=(14, -53, .16), head=(4, -77, .12), lute=(8, -37, 3.7), e1=(30, -44), h1=(8, -40), jaw=.1, eyes=.6, plume=-.5, cape=-.4, k1=(-14, -34), f1=(-22, -14, .2), tip=.8),
    dict(UP, hip=(16, -34), ch=(20, -60, .24), head=(8, -83, .06), lute=(50, -72, 2.86), e1=(33, -52), e2=(6, -52), k1=(-3, -22), f1=(-12, 0, 0.), k2=(6, -20), f2=(14, 0, 0.), jaw=.3, eyes=.9, hat=-1., plume=-1., cape=-1.),
    dict(UP, hip=(20, -33), ch=(27, -58, .40), head=(12, -80, .16), lute=(58, -92, 2.62), e1=(43, -62), e2=(16, -66), k1=(-2, -24), f1=(-14, 0, -.25), k2=(9, -18), f2=(20, 0, 0.), jaw=.7, eyes=1.05, hat=-1.5, plume=-1.4, cape=-1.6),
    dict(UP, hip=(-10, -42), ch=(-24, -65, -.50), head=(-38, -83, -.22), lute=(-66, -114, .86), e1=(-22, -80), e2=(-40, -82), k1=(-30, -34), f1=(-38, -13, -.2), k2=(6, -30), f2=(20, -17, .7), jaw=1.1, eyes=1.15, hat=2., plume=1.8, cape=3.),
    dict(UP, hip=(-24, -29), ch=(-42, -45, -.86), head=(-60, -56, -.30), lute=(-92, -12, -.62), e1=(-52, -30), e2=(-64, -36), k1=(-46, -22), f1=(-50, 0, 0.), k2=(-10, -16), f2=(6, -1, .5), jaw=1.25, eyes=1.2, hat=-1., plume=2.6, cape=4., strings=2.4, coins=((-82, -30, .4), (-104, -26, 1.2), (-70, -20, 2.)), notes=((-104, -36, -.7, .5), (-84, -46, .5, .4))),
    dict(UP, lute=(-91, -15, -.66), hip=(-23, -30), ch=(-41, -47, -.80), head=(-59, -58, -.38), jaw=.8, hat=-2., plume=-.4, cape=1.4, strings=1.6, coins=((-78, -22, 1.), (-112, -16, 2.2), (-62, -8, .4)), notes=((-110, -48, -1., .4), (-82, -60, .8, .3))),
    dict(UP, hip=(-14, -35), ch=(-22, -60, -.28), head=(-34, -82, -.12), lute=(-50, -26, -1.05), e1=(-12, -44), e2=(-34, -48), k1=(-28, -22), f1=(-32, 0, 0.), k2=(-6, -18), f2=(2, 0, 0.), jaw=.3, eyes=.9, hat=0., plume=-1.2, cape=-.6, strings=.6, coins=((-70, -1, 0), (-116, -1, 0))),
    dict(BASE, hip=(3, -34), ch=(1, -60, -.06), head=(-12, -83, -.05), lute=(-3, -43, 3.86), h1=(3, -42), e1=(19, -51), e2=(-17, -54), k1=(-9, -21), f1=(-16, 0, 0.), k2=(2, -18), f2=(-3, 0, 0.), plume=-.6, cape=-.8), dict(BASE, hip=(10, -29), ch=(6, -55, -.03), head=(-7, -78, -.04), lute=(3, -39, 3.5), k1=(-16, -31), f1=(-26, -9, .2), plume=.5, cape=.6))
def attack(i):
    f = idle(0) if i == 0 else figure(**AT[i])
    if i == 4: lit = f.lit.copy(); sweep(f, CX - 26, GROUND - 60, 74, 5.55, 4.02, 20, 1.); f.lit = lit | f.lit & ~f.solid
    if i == 5: f.glow(blast(CX - 104, GROUND - 8, 13, 1., 3, .8), SONG); dust(f, CX - 90, GROUND - 1, 8, 20, 1., 2); [f.glow(np.where((np.abs(np.hypot(X - CX + 92, Y - GROUND + 14) - q) < .8) & (Y < GROUND - 22) & ~f.solid, k, 0), SONG) for q, k in ((27, .6), (34, .35))]
    if i == 6: dust(f, CX - 90, GROUND - 2, 8, 24, .7, 2); f.glow(np.where((np.abs(np.hypot(X - CX + 92, Y - GROUND + 14) - 41) < .8) & (Y < GROUND - 30) & ~f.solid, .3, 0), SONG)
    return f
# he puts his ear to it, turns a peg, and one good chord stands round him like a wall
CT = steps(BASE, None, dict(head=(-10, -74, -.24), ch=(6, -53, -.06), e2=(-14, -49), jaw=.05, eyes=.5, lute=(4, -40, 3.50), h1=(11, -36), plume=.4), dict(head=(-15, -71, -.36), ch=(4, -52, -.12), eyes=.12, lute=(4, -41, 3.58), hat=.6, plume=.8), dict(head=(-16, -72, -.30), eyes=.2, jaw=.4, lute=(4, -41, 3.64), h1=(4, -46), e1=(23, -51)),
    dict(head=(-2, -80, .16), ch=(11, -56, .08), eyes=1.1, jaw=1., lute=(5, -40, 3.40), h1=(14, -28), e1=(28, -42), strings=2.2, hat=-1.4, plume=-1.4, cape=1.2, f1=(-31, -19, .0), tip=1.4), dict(h1=(15, -29), strings=2., head=(-1, -80, .2), plume=-.4, cape=1.6), dict(h1=(5, -44), e1=(25, -50), strings=2.2, head=(-3, -80, .1), jaw=.8, f1=(-28, -14, .35), tip=0.), dict(h1=(14, -30), e1=(28, -43), strings=1.8, head=(-1, -80, .18), jaw=1., plume=-.8, f1=(-30, -18, .1), tip=1.2), dict(h1=(9, -36), e1=(26, -45), strings=1.2, head=(-3, -79, .08), jaw=.6, eyes=1., cape=.6, plume=.4, f1=(-28, -14, .35), tip=0.),
    dict(ch=(9, -55, .02), head=(-4, -78, .02), strings=.6, jaw=.3, eyes=.95, plume=.9, cape=-.2), dict(ch=(8, -54, 0.), head=(-5, -77.5, -.03), strings=.2, eyes=.85, plume=.3), None)
def cast(i):
    if i in (0, 11): return idle(0)
    k = {4: .6, 5: 1., 6: 1., 7: .85, 8: .5, 9: .2}.get(i, 0); R = {4: 26, 5: 40, 6: 46, 7: 49, 8: 51, 9: 52}.get(i, 0)
    f = figure(**{**CT[i], 'notes': [(6 + R * math.cos(a), -44 + R * .92 * math.sin(a), .4 * math.sin(3 * a + i), .55 * k) for a in (3.5 + i * .16 + j * .72 for j in range(5))] if i > 3 and k > .3 else ()})
    if k:
        d = np.hypot(X - CX - 6, (Y - GROUND + 44) * 1.08); w = 1.5 * np.sin(np.arctan2(Y - GROUND + 44, X - CX - 6) * 9 + i * 2.1)              # the air trembles like a string
        for q, z in ((R, .62), (R - 7, .34), (R - 14, .2)): f.glow(np.where((np.abs(d + w - q) < .8) & ~f.solid & ~f.lit & (Y < GROUND - 3), z * k, 0), SONG)
    return f
HT = steps(BASE, dict(hip=(15, -30), ch=(18, -55, .34), head=(9, -78, .50), jaw=1.1, eyes=.2, lute=(12, -44, 3.72), e1=(38, -52), h1=(38, -66), e2=(-6, -56), k1=(-13, -40), f1=(-26, -27, .1), f2=(-14, -4, -.3), k2=(-10, -30), hat=-1., plume=-1.6, cape=2., strings=1.8, tip=1.2, coins=((-44, -14, .5), (-34, -18, 1.4))), dict(hip=(19, -31), ch=(24, -55, .48), head=(17, -77, .70), jaw=1.3, eyes=.1, lute=(17, -47, 3.95), e1=(43, -54), h1=(47, -68), k1=(-9, -44), f1=(-24, -34, -.2), f2=(-12, -9, -.5), hat=-2., plume=-2., cape=3., coins=((-52, -18, 1.5), (-28, -22, 2.4))),
    dict(hip=(16, -29), ch=(15, -54, .16), head=(5, -78, .2), jaw=.7, eyes=.6, lute=(10, -41, 3.6), e1=(32, -46), h1=(24, -52), e2=(-6, -49), k1=(-13, -36), f1=(-24, -20, .2), f2=(-14, 0, 0.), k2=(-11, -26), hat=1., plume=1.4, cape=-1., strings=.8, coins=((-58, -8, 2.4), (-26, -10, 3.))), dict(hip=(13, -28), ch=(10, -54, .02), head=(-4, -76, -.08), jaw=.2, eyes=.95, lute=(6, -39, 3.45), e1=(27, -45), h1=(13, -40), e2=(-9, -47), k1=(-17, -33), f1=(-27, -14, .35), hat=.6, plume=.8, cape=-.6, strings=.3, coins=((-60, -1, 0), (-27, -1, 0))), dict(BASE, head=(-6, -77, -.05), plume=-.4, cape=.3, coins=((-60, -1, 0),)), dict(BASE, head=(-5, -77.5, -.02), plume=.1), None)
def hurt(i): return idle(0) if i == 6 else figure(**HT[i])
# one last chord; then the head goes for the tips
DT = steps(BASE, dict(HT[0]), dict(HT[1]), dict(HT[2], jaw=.9, eyes=1., coins=()), dict(hip=(12, -28), ch=(9, -53, -.08), head=(-6, -75, -.18), jaw=.3, eyes=.7, lute=(5, -38, 3.42), e1=(26, -44), h1=(12, -33), e2=(-10, -46), k1=(-17, -32), f1=(-27, -13, .35), plume=.8, cape=-.4, strings=1.2), dict(ch=(8, -51, -.2), head=(-11, -71, -.42), eyes=.5, h1=(10, -30), strings=.5, plume=.2, cape=0.), dict(ch=(7, -48, -.34), head=(-18, -60, -.8), neck=0, jaw=.5, eyes=.6, h1=(12, -28), e1=(27, -40), hat=-1., plume=-1.6), dict(ch=(9, -44, -.3), head=(-33, -34, -1.7), lute=(6, -34, 3.3), h1=(16, -24), e1=(28, -36), e2=(-9, -40), plume=-2.2, k1=(-15, -26), f1=(-23, -5, .1)),
    dict(ch=(13, -38, .1), head=(-41, -13, -.22), lute=(-2, -24, 3.0), h1=(24, -18), e1=(31, -31), e2=(-6, -31), hip=(13, -26), hat=1.4, plume=2., k1=(-13, -20), f1=(-20, 0, 0.), k2=(-10, -18), jaw=.6, eyes=.7, coins=((-52, -16, .3), (-30, -14, 1.2), (-56, -10, 2.))), dict(ch=(19, -33, .5), head=(-41, -15, -.10), lute=(-5, -14, 2.92), h1=(30, -8), e1=(34, -22), e2=(-2, -24), hip=(14, -24), hat=.4, plume=-.8, cape=-1., jaw=.2, eyes=.6, coins=((-58, -1, 0), (-24, -1, 0))), dict(ch=(21, -31, .62), lute=(-6, -13, 2.9), h1=(31, -4), head=(-41, -14, -.12), jaw=.35, eyes=.45, hat=0., plume=.2, cape=0.), dict(eyes=.3, jaw=.2), dict(eyes=.12), dict(eyes=.0))
def death(i):
    f = figure(**DT[min(i, len(DT) - 1)])
    if i in (2, 3): note(f, CX - 48 + 2 * i, GROUND - 74 + 8 * i, 2.6, .5)
    if i in (7, 8): dust(f, CX + 6, GROUND - 1, 7, 26, .8 if i == 7 else .5, 4)
    f.gone = {11: .10, 12: .27, 13: .47, 14: .68, 15: .90, 16: 9}.get(i, 0); return f
CLIPS = dict(idle=(idle, 24), attack=(attack, 10), cast=(cast, 12), hurt=(hurt, 7), death=(death, 17)); STRIKES = dict(attack=[5]); VOICE, LIGHT, BITS = 'skeleton', SONG, BONE
