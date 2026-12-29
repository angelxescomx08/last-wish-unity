"""Jardinero del Fin: the only flower in his garden is him. The petals are finger bones, the stalk is a backbone and the ribs make a good greenhouse. He waters with a can that cries, so as not to use his own tears."""
import kit; CANVAS = (296, 168, 178, 150); kit.canvas(*CANVAS)
from kit import *
SMOCK = ramp('170c26', '341a4a', '5a3070', '8a58a0', 'c094cc'); BONE = ramp('4c3a42', '988074', 'd8c6a4', 'f6ecd0', 'fffef4'); STEM = ramp('10301e', '2a6a30', '66a83a', 'bce466'); PINK = ramp('5c1440', 'c83c78', 'ff8cb0', 'ffd8e0'); ROOT = ramp('20131a', '4a2e28', '7e5638', 'b48c54'); TIN = ramp('182838', '446478', '84aab8', 'cce6e6', 'ffffff'); CORE = ramp('0d0712', '24111f', '48222e', '7c3e34'); POLLEN = ramp('8a5414', 'eeb234', 'ffe88a'); TEAR = ramp('2a78b0', '7cd4f0', 'eaffff')
BLOOM = ramp('2f6a18', '8cc828', 'dcf860', 'faffc8', 'ffffff')
PALETTE = SMOCK + BONE + STEM + PINK + ROOT + TIN + CORE + POLLEN + TEAR
#  nk: the two bends of the neck between the shoulders and the head; hd: head and its turn; op: petals (0 bud, 1 open); lost: petals that have fallen; e1, h1, sk: near elbow, hand and angle of the sickle; e2, h2, cn: far elbow, hand and how the can tips; rt: how the roots spread, up: how much they come out of the ground; wv: smock
BASE = dict(x=0., y=0., lean=0., sq=1., wide=1., nk=((11., -78.), (6., -92.), (-8., -94.)), hd=(-25., -76., -.12), op=1., lost=(), e1=(29., -40.), h1=(31., -24.), sk=.5, e2=(-22., -44.), h2=(-34., -36.), cn=0., rt=1., up=(0., 0., 0., 0., 0., 0.), wv=0., eyes=.9, brow=0., jaw=.2, t=0., drip=(), fall=(), leaf=0., bud=1., sad=0., gar=())
def figure(**kw):
    p = dict(BASE); p.update(kw); f = Fig(); t = p['t']; at = bend(p['x'], p['y'], p['lean'], p['sq'], p['wide'], tall=74.); P = lambda *L: [at(q) for q in L]; w = p['wv']; D = lambda *L: [at((q[0] + w * max(0, 1 + q[1] / 44) ** 1.3,) + tuple(q[1:])) for q in L]; anyw = np.ones_like(f.solid)
    def sprout(x, y0, h, z):                                       # what comes out where he waters: his sisters
        if h < 1.5: return
        a = (CX + x, GROUND + y0); q = (a[0] - 2.4 * z, a[1] - h); f.limb([a, (a[0] + 2 * z, a[1] - h * .5), q], (1.3, 1.1, 1.), STEM, .1, n=20)
        if h > 7: [f.form([(a[0] + 1, a[1] - h * .4), (a[0] + 1 + sg * 4, a[1] - h * .4 - 4), (a[0] + 1 + sg * 7.4, a[1] - h * .4 - 2.4, 1), (a[0] + 1 + sg * 4, a[1] - h * .4 + .6)], STEM, 2, .1) for sg in (1, -1)]
        if z > .2:
            for k in range(7): b_ = k * tau / 7 + .3; f.limb([q, (q[0] + 6.4 * z * math.cos(b_), q[1] + 6.4 * z * math.sin(b_))], (1.3, 1.6 * z + .3), BONE, .1, n=10, line=BONE[0])
            f.orb(q[0], q[1], 2.7 * z, 2.7 * z, PINK, .14, line=PINK[0]); f.flat(np.hypot(X - q[0], Y - q[1]) < 1.1 * z, POLLEN[2])
        else: f.orb(q[0], q[1], 2., 2.6, STEM, .2)
    for g_ in p['gar']:
        if not g_[4]: sprout(*g_[:4])
    # roots: he pulls them up to walk, and it hurts the floor
    def root(k, x0, x1, bend_, lo):
        a = at((x0, -15)); u = p['up'][k]; b = (CX + p['x'] + x1 * p['rt'], GROUND - 1.2 - u); m = ((a[0] + b[0]) / 2 + bend_, (a[1] + b[1]) / 2 - 3 - u * .5); f.limb([a, m, (b[0] - (b[0] - a[0]) * .18, b[1] - 1.6 + u * .3), b], (3.9, 2.9, 1.9, .6), ROOT, lo, n=40); f.stroke([a, (m[0] + .6, m[1] - .6), b], ROOT[3 if lo > -.1 else 2], .45)
        for z, d in ((.62, 1), (.8, -1)): q = (a[0] + (b[0] - a[0]) * z + bend_ * .5, m[1] + (b[1] - m[1]) * z); f.limb([q, (q[0] + (4 if x1 > x0 else -4), min(GROUND - .8, q[1] + 3 + d))], (1.2, .5), ROOT, lo, n=8)
    for k, x0, x1, bd in ((1, -6, -19, -5), (3, 10, 6, -3), (4, 24, 41, 5)): root(k, x0, x1, bd, -.16)
    # far arm, with the can that cries
    def bones(e, h, lo):                                           # two thin bones with a tendril round them
        a = math.atan2(h[1] - e[1], h[0] - e[0]); n = (-math.sin(a), math.cos(a))
        for z in (-1.5, 1.5): f.limb([(e[0] + n[0] * z, e[1] + n[1] * z), (e[0] * .5 + h[0] * .5 + n[0] * z * 1.5, e[1] * .5 + h[1] * .5 + n[1] * z * 1.5), (h[0] + n[0] * z * .8, h[1] + n[1] * z * .8)], (1.7, 1.2, 1.5), BONE, lo, n=18)
        f.stroke([(e[0] * (1 - z) + h[0] * z + n[0] * 3 * math.sin(z * 14), e[1] * (1 - z) + h[1] * z + n[1] * 3 * math.sin(z * 14)) for z in (.05, .2, .35, .5, .65, .8, .95)], STEM[2 if lo > -.1 else 1], .6)
    def grip(h, a, lo):                                            # knuckles
        c, s = math.cos(a), math.sin(a); B = lambda i, j: (h[0] + i * c - j * s, h[1] + i * s + j * c); f.orb(h[0], h[1], 3.2, 2.8, BONE, lo + .02)
        for j in (-3, -1, 1, 3): f.limb([B(0, j * .7), B(3, j), B(2.6, j * .9 + .4)], (1.4, 1.4, 1.1), BONE, lo + .1, n=10, line=BONE[0])
    def sleeve(s0, e, lo):
        a, b = at(s0), at(e); u = math.atan2(b[1] - a[1], b[0] - a[0]); n = (-math.sin(u), math.cos(u)); d = (math.cos(u), math.sin(u)); f.form([(a[0] - n[0] * 6, a[1] - n[1] * 6), ((a[0] + b[0]) / 2 - n[0] * 6.4, (a[1] + b[1]) / 2 - n[1] * 6.4), (b[0] - n[0] * 5.6, b[1] - n[1] * 5.6), (b[0] + d[0] * 3 - n[0] * 3, b[1] + d[1] * 3 - n[1] * 3), (b[0] + d[0] * 1.4, b[1] + d[1] * 1.4), (b[0] + d[0] * 3.4 + n[0] * 3, b[1] + d[1] * 3.4 + n[1] * 3), (b[0] + n[0] * 5.8, b[1] + n[1] * 5.8), ((a[0] + b[0]) / 2 + n[0] * 6, (a[1] + b[1]) / 2 + n[1] * 6), (a[0] + n[0] * 6, a[1] + n[1] * 6), (a[0] - d[0] * 4, a[1] - d[1] * 4)], SMOCK, 5, lo + .04); f.stroke([(b[0] - n[0] * 5 - d[0] * 2.6, b[1] - n[1] * 5 - d[1] * 2.6), (b[0] - d[0] * 1.6, b[1] - d[1] * 1.6), (b[0] + n[0] * 5 - d[0] * 2.6, b[1] + n[1] * 5 - d[1] * 2.6)], SMOCK[4 if lo > -.1 else 2], .7)
        return b
    b = sleeve((-7, -52), p['e2'], -.16); h2 = at(p['h2']); bones(b, h2, -.14)
    def can():
        z = p['cn']; c, s = math.cos(z), math.sin(z); X0, Y0 = h2[0] + 13 * -s * -1 * 0, h2[1]; C = lambda *L: [(h2[0] + i * c - j * s, min(GROUND + .4, h2[1] + i * s + j * c)) + tuple(q) for i, j, *q in L]
        f.limb(C((-8, 9), (-6, 1), (1, -1), (8, 2), (9, 10)), (1.5, 1.5, 1.6, 1.5, 1.5), TIN, .0, n=30)
        f.limb(C((-8, 18), (-16, 13), (-21, 4)), (2.6, 2., 1.7), TIN, -.04, n=24); f.form(C((-25, 5.4), (-19.4, 1.2), (-22, -2.4), (-27.6, 2.2)), TIN, 2, .1); q = C((-25.6, 1.4))[0]; [f.flat(np.hypot(X - q[0] - a_, Y - q[1] - b_) < .6, TIN[0]) for a_, b_ in ((-1, 1), (1, -1), (0, 0), (-2, 2.6))]
        f.form(C((-9, 7, 1), (9, 7, 1), (10.4, 15), (10, 24, 1), (0, 25.4), (-10, 24, 1), (-10.4, 15)), TIN, 6, .06); f.stroke(C((-9.2, 9), (0, 10), (9.2, 9)), TIN[1], .7); f.stroke(C((-10, 22), (0, 23.4), (10, 22)), TIN[1], .7)
        for e in (-5, 3.6):                                        # a very sad can
            f.stroke(C((e - 2.6, 13.4 + (1 if e < 0 else -.6)), (e, 12.8), (e + 2.6, 13.4 + (-.6 if e < 0 else 1))), TIN[0], .7) if not p['sad'] else None; q = C((e, 15.6))[0]; f.flat((np.hypot((X - q[0]) / 2.6, (Y - q[1]) / 1.9) < 1), TIN[0]); f.flat(np.hypot(X - q[0] + .8, Y - q[1] - .3) < 1., TEAR[2]); q = C((e - .4, 18.6))[0]; f.orb(q[0], q[1], 1., 1.6, TEAR, .2, line=TIN[1])
        f.stroke(C((-3.6, 21), (-.6, 19.4), (2.4, 21)), TIN[0], .8); f.stroke(C((-7.6, 10.6), (-8.6, 17)), TIN[4], .6)
    can(); grip(h2, .2, -.06)
    # smock: one heavy fall from a back like a hill
    m = f.form(D((-6, -58), (-13, -48), (-16, -34), (-19, -22), (-23, -12, 1), (-17, -16), (-13, -10, 1), (-6, -15), (0, -9, 1), (8, -15), (14, -9, 1), (20, -15), (27, -9, 1), (31, -15), (37, -11, 1), (33, -26), (33, -42), (28, -58), (16, -68), (3, -67)), SMOCK, 13, .0, .08)
    for a_, b_, c_, col in (((-9, -44), (-13, -28), (-16, -13), 1), ((-3, -30), (-5, -20), (-6, -12), 1), ((27, -30), (28, -20), (30, -11), 0), ((8, -24), (8, -18), (7, -11), 1), ((18, -24), (20, -18), (20, -11), 0)): f.stroke(D(a_, b_, c_), SMOCK[col], 1.1); f.stroke([(x + 1.6, y) for x, y in D(a_, b_, c_)], SMOCK[3], .55)
    # the greenhouse: ribs, and what he keeps in there for the spring
    hole = ring(P((6, -61), (17, -62), (25, -54), (27, -42), (22, -32), (11, -31), (3, -38), (1, -51))) & m; f.part(hole, CORE, np.clip(.30 - .012 * (Y - at((0, -60))[1]), 0, 1), dith=.6, line=SMOCK[4]); g = p['bud']; y_ = at((0, -40))[1]; soil = hole & (Y > y_ + .7 * np.sin(X * .9)); f.part(soil, ROOT, np.clip(.62 - .05 * (Y - y_) + .3 * (noise(X * .6, Y * .6, 5) - .5), 0, 1), line=ROOT[0])
    q = at((14, -40)); z = at((13, -51)); f.limb([q, ((q[0] + z[0]) / 2 + 2, (q[1] + z[1]) / 2), z], (1.2, 1.1, 1.), STEM, .3, n=14); [f.form([(q[0] + s_ * 1, q[1] - 1 - k_), (q[0] + s_ * 5, q[1] - 4 - k_), (q[0] + s_ * 7, q[1] - 2 - k_), (q[0] + s_ * 4, q[1] - k_)], STEM, 2, .1) for s_, k_ in ((1, 1), (-1, -1))]
    for k in range(5): a_ = k * tau / 5 - .3; f.orb(z[0] + 2.8 * g * math.cos(a_), z[1] + 2.8 * g * math.sin(a_), 2.2 * g, 2.2 * g, PINK, .12, line=PINK[0])
    f.flat(np.hypot(X - z[0], Y - z[1]) < 1.4 * g, POLLEN[1])
    for k, y in enumerate((-58, -51, -44, -37)): d = 1.4 * (k in (1, 2)); L = P((25 + d - (k == 0) * 3, y - 1), (17, y - 3.6), (8, y - 1), (2.6 - d + (k == 0) * 3 + (k == 3) * 3, y + 4.4)); f.limb(L, (1.9, 1.7, 1.6, 1.3), BONE, -.06 - .05 * k, n=30)
    L = P((26, -62), (30, -50), (30, -36), (26, -27)); [f.orb(*curve(L, v), 2.5, 2.1, BONE, -.12) for v in np.linspace(0, 1, 7)]
    # rope with packets of seeds
    f.stroke(P((-14.6, -30), (-4, -26), (12, -25.4), (32, -29)), ROOT[3], 1.3); f.stroke(P((-14.6, -29), (-4, -25), (12, -24.4), (32, -28)), ROOT[1], .5)
    for x, y, col in ((-8, -26, PINK), (0, -24.6, STEM)): q = at((x + w * .3, y)); f.slab([(q[0] - 3.2, q[1]), (q[0] - 3.2, q[1] + 8), (q[0] + 3.2, q[1] + 8), (q[0] + 3.2, q[1])], BONE, .72, .1, .2); f.flat(np.hypot(X - q[0], Y - q[1] - 4.6) < 1.7, col[1]); f.flat(np.hypot(X - q[0], Y - q[1] - 4.6) < .8, col[2])
    for k, x0, x1, bd in ((0, -14, -34, -5), (2, 2, -8, -4), (5, 18, 26, 4)): root(k, x0, x1, bd, .02)
    # stalk: a backbone with leaves
    hx_, hy_, hr = p['hd']; H0 = at((hx_, hy_)); s0 = at((6, -64)); N = [s0] + P(*p['nk']) + [(H0[0] + 6, H0[1] - 5)]; f.limb(N, (4.6, 3.4, 3., 2.8, 3.), STEM, -.04, n=60)
    for v in np.linspace(.06, .92, 11): q, z = curve(N, v), curve(N, v + .02); a = math.atan2(z[1] - q[1], z[0] - q[0]) + 1.57; f.limb([(q[0] - 4.6 * math.cos(a), q[1] - 4.6 * math.sin(a)), (q[0], q[1]), (q[0] + 4.6 * math.cos(a), q[1] + 4.6 * math.sin(a))], (1., 2.3, 1.), BONE, .02, n=12)
    for v, sg in ((.20, 1), (.44, 1), (.62, 1)):
        q = curve(N, v); a = {.2: .1, .44: -.45, .62: -1.1}[v] + p['leaf'] * sg; l = 12 - 3 * (v > .5) - 2 * (v > .4); c, s = math.cos(a), math.sin(a); f.form([(q[0], q[1]), (q[0] + l * .5 * c + 3 * s, q[1] + l * .5 * s - 3 * c), (q[0] + l * c, q[1] + l * s, 1), (q[0] + l * .5 * c - 3 * s, q[1] + l * .5 * s + 3 * c)], STEM, 2, .1); f.stroke([(q[0] + c, q[1] + s), (q[0] + l * .8 * c, q[1] + l * .8 * s)], STEM[0], .5)
    # a collar of leaves where the stalk comes out
    for a, l, lo, x_ in ((.5, 15, -.2, 9), (2.7, 16, -.06, 1), (1.0, 14, -.02, 8), (1.75, 14, .08, 4)):
        q = at((x_, -66)); c, s = math.cos(a), math.sin(a); f.form([(q[0], q[1]), (q[0] + l * .5 * c + 6 * s, q[1] + l * .5 * s - 6 * c), (q[0] + l * c, q[1] + l * s, 1), (q[0] + l * .5 * c - 6 * s, q[1] + l * .5 * s + 6 * c)], STEM, 3, lo); f.stroke([(q[0] + 2 * c, q[1] + 2 * s), (q[0] + l * .85 * c, q[1] + l * .85 * s)], STEM[0], .55)
    # head: a flower of finger bones
    o = p['op']; r_ = hr + p['lean'] * .008; n_ = 9; K = lambda i, j: (H0[0] + (i * math.cos(r_) - j * math.sin(r_)) , H0[1] + (i * math.sin(r_) + j * math.cos(r_)))
    def petal(a, l, lo, wd=2.5):
        a += r_; c, s = math.cos(a), math.sin(a); g_ = lambda d, e=0.: (H0[0] + d * c * .96 - e * s, H0[1] + d * s + e * c); q = g_(8 + l); f.limb([g_(7), g_(8 + l * .5), q], (wd * .9, wd * .62, wd * .8), BONE, lo, n=20); [f.orb(*g_(8 + l + .9, e), 2.1, 2.1, BONE, lo + .04, line=BONE[0] if e < 0 else BONE[1]) for e in (1.8, -1.8)]
    for k in range(n_): (k + 20 not in p['lost']) and petal((k + .5) * tau / n_ + .1, 8.6 * (.35 + .65 * o), -.40)
    for k in range(5): a = k * tau / 5 + .5 + r_; f.form([(H0[0] + 8 * math.cos(a - .3), H0[1] + 8 * math.sin(a - .3)), (H0[0] + 14 * math.cos(a), H0[1] + 14 * math.sin(a), 1), (H0[0] + 8 * math.cos(a + .3), H0[1] + 8 * math.sin(a + .3))], STEM, 2, .0)
    for k in range(n_): (k not in p['lost']) and petal(k * tau / n_ + .1 + .03 * math.sin(tau * t + k), (12.6 + 1.2 * (k % 2)) * (.30 + .70 * o), .05)
    f.orb(H0[0], H0[1], 11.6, 11.6, POLLEN, -.05); h = np.hypot(X - H0[0], Y - H0[1]) < 10.4; f.part(h, CORE, relief(h, 6) * .7 + .02, line=POLLEN[0]); an, rr = np.arctan2(Y - H0[1], X - H0[0]) - r_, np.hypot(X - H0[0], Y - H0[1]); f.flat(h & (rr > 7.8) & (np.abs((an / tau * 20 + 40) % 1 - .5) < .22), POLLEN[1])
    for e, wd in ((-4.8, 3.), (2.6, 3.4)): q = K(e, -1.6); f.eye(q[0], q[1], wd, 3.2, BLOOM, p['eyes'], (.4 if e < 0 else -.4) * (1 + p['brow']), CORE[0], look=(-.6, 0), cut=h); (p['eyes'] > .35) and f.flat(h & (np.abs(X - q[0] + 1) < .6) & (np.abs(Y - q[1]) < 1.4), CORE[0])
    j = p['jaw']; q0, q1 = K(-6, 4), K(4, 4); m = ring([K(-7, 3.4), K(-1, 5.), K(5.4, 3.2), K(3.6, 6. + 2 * j), K(-1.4, 7.4 + 2.6 * j), K(-5.4, 6.2 + 2 * j)]) & h; f.flat(m, CORE[0]); [f.flat(m & (np.abs(X - H0[0] - z) < .7) & (Y < H0[1] + 6.4 + .3 * (k % 2)), BONE[3]) for k, z in enumerate((-5, -3, -1, 1, 3))]
    # near arm and the sickle
    b = sleeve((24, -54), p['e1'], .05); h1 = at(p['h1']); bones(b, h1, .04); a = p['sk']; c, s = math.cos(a), math.sin(a); B = lambda i, j: (h1[0] + i * c - j * s, h1[1] + i * s + j * c)
    f.limb([B(0, 6), B(0, -8)], (1.8, 1.5), ROOT, .16, n=14); O = B(-9, -17); an2 = np.arctan2(Y - O[1], X - O[0]) - a; an2 = (an2 + math.pi) % tau - math.pi; d1 = np.hypot(X - O[0], Y - O[1]); u = np.clip((.75 - an2) / 3.5, 0, 1); inside = (an2 < .78) & (an2 > -2.75); m = inside & (d1 < 13.6) & (d1 > 13.6 - 6.4 * np.sin(np.clip(u, 0, 1) ** .7 * math.pi * .98 + .06) - .5); f.part(m, TIN, .35 + .55 * (d1 < 11) + .12 * (Y < O[1])); f.limb([B(0, -6), B(.6, -10)], (2.2, 2.), ROOT, -.05, n=8); grip(h1, a + math.pi, .06)
    for x, y in p['drip']: x, y = CX + x, min(GROUND - 1.4, GROUND + y); f.form([(x, y - 3.4), (x + 1.7, y), (x, y + 1.8), (x - 1.7, y)], TEAR, 2, .2)
    for x, y, a in p['fall']: x, y = CX + x, min(GROUND - 2, GROUND + y); c, s = math.cos(a), math.sin(a); f.limb([(x - 5 * c, min(GROUND - 1.6, y - 5 * s)), (x + 5 * c, min(GROUND - 1.6, y + 5 * s))], (2., 1.8), BONE, .05, n=10); [f.orb(x + 6 * c * z - e * s, min(GROUND - 1.6, y + 6 * s * z + e * c), 1.9, 1.9, BONE, .08) for z in (1,) for e in (-1.5, 1.5)]
    for g_ in p['gar']:
        if g_[4]: sprout(*g_[:4])
    f.p = p; return f
def idle(i):
    t, b, l, l2, l3 = sway(i); d, d2 = (i - 3) % 24, (i - 15) % 24; tap = lambda k: 3.4 * max(0., math.sin(tau * (2 * t - k)))                 # he drums on the floor with his toes; the can cannot hold back the tears
    return figure(t=t, lean=.9 * l2, sq=1 + .012 * b, nk=((11 + .5 * l, -78 - .6 * b), (6 + 1.2 * l2, -92 - 1.2 * b), (-8 + 1.6 * l3, -94 - 1. * b)), hd=(-25 + 1.8 * l3, -76 + 1.8 * l2, -.12 + .09 * l3), op=1 + .07 * b, e1=(29, -40 + .5 * l), h1=(31, -24 + .8 * l2), sk=.5 + .05 * l3, e2=(-22, -44 + .5 * l2), h2=(-34 - .4 * l3, -36 + .8 * l3), cn=.06 * l3, up=(tap(.0), 0., tap(.16), 0., 0., tap(.5) * .7), wv=.9 * l3, leaf=.10 * l3, bud=1 + .16 * b, eyes={8: .45, 9: .08, 10: .5}.get(i, .92), jaw=.2 + .12 * b, drip=tuple((-60.6 + z_, -30 + 1.0 * q * q) for q, z_ in ((d, 0), (d2, .6)) if q <= 5))
AT = steps(BASE, None, dict(t=.06, x=3, lean=4, sq=.98, nk=((13, -77), (10, -91), (-4, -95)), hd=(-21, -78, .0), e1=(35, -44), h1=(41, -30), sk=.9, brow=.5, up=(4., 0., 1., 0., 0., 0.), wv=-1), dict(t=.12, x=6, lean=8, sq=.95, nk=((15, -77), (15, -91), (3, -97)), hd=(-15, -82, .12), op=.86, e1=(41, -52), h1=(51, -44), sk=1.25, brow=.9, up=(9., 3., 4., 0., 0., 0.), wv=-2, h2=(-31, -40), cn=.2, jaw=.4), dict(t=.18, x=8, lean=11, sq=.96, nk=((16, -77), (18, -91), (7, -98)), hd=(-11, -85, .2), op=.74, e1=(43, -62), h1=(54, -62), sk=1.15, brow=1.2, eyes=1.05, up=(14., 6., 7., 2., 0., 0.), wv=-3, h2=(-28, -42), cn=.3, jaw=.6),
    dict(t=.24, x=-14, y=7, lean=-12, sq=1.02, nk=((8, -80), (-2, -92), (-16, -92)), hd=(-33, -76, -.2), op=1.1, e1=(30, -78), h1=(18, -98), sk=-.2, up=(5., 6., 7., 8., 9., 10.), rt=.8, wv=6, e2=(-13, -40), h2=(-9, -34), cn=.7, jaw=1.2, eyes=1.1), dict(t=.3, x=-28, y=0, lean=-20, sq=.92, wide=1.03, nk=((4, -80), (-8, -90), (-22, -87)), hd=(-36, -72, -.28), op=1.18, e1=(4, -42), h1=(-28, -34), sk=-1.45, up=(0., 0., 0., 0., 3., 5.), rt=1.12, wv=9, h2=(-4, -32), cn=.9, jaw=1.4), dict(t=.38, x=-27, lean=-17, h1=(-25, -30), sk=-1.7, wv=4, op=1.05, up=(0., 0., 0., 0., 0., 0.), jaw=.7),
    dict(t=.5, x=-18, lean=-5, sq=.97, wide=1., nk=((10, -79), (4, -92), (-10, -93)), hd=(-27, -74, -.1), op=1., e1=(24, -36), h1=(8, -24), sk=-.8, rt=1., wv=-3, e2=(-20, -43), h2=(-30, -34), cn=.3, jaw=.4, eyes=.95, brow=.6, up=(4., 0., 4., 0., 0., 4.)), dict(t=.7, x=-8, lean=2, sq=1., nk=((12, -78), (8, -92), (-6, -95)), hd=(-23, -77, -.04), e1=(29, -39), h1=(27, -23), sk=.2, wv=-1, e2=(-22, -44), h2=(-34, -36), cn=-.1, jaw=.2, brow=.2, up=(0., 4., 0., 4., 0., 0.)), dict(t=.88, x=-2, lean=1, nk=BASE['nk'], hd=(-24, -76, -.1), h1=(31, -24), sk=.45, wv=.5, cn=.03, brow=0., eyes=.92, up=(0., 0., 0., 0., 0., 0.)))
def attack(i):
    f = idle(0) if i == 0 else figure(**AT[i])
    if i == 4: sweep(f, CX - 26, GROUND - 58, 62, 5.7, 4.2, 9, .8, BLOOM)
    if i in (5, 6):                                                # a clean cut, in the shape of the blade
        x, y, k = CX - 66, GROUND - 42, 1. if i == 5 else .45; d0, d1 = np.hypot(X - x, Y - y), np.hypot(X - x - 13, Y - y + 5); f.glow(np.where((d0 < 40) & (d1 > 38 - 5 * k), (.4 + .75 * np.clip((d1 - 36) / 12, 0, 1)) * k, 0) * (~f.solid) * (Y < GROUND), BLOOM)
        sparks(f, [(CX - 96 + 20 * math.cos(j * 2.1) - 2 * (i - 5), GROUND - 34 + 24 * math.sin(j * 2.1) + 6 * (i - 5), 1.2 if j % 2 else .8) for j in range(9)], BLOOM)
    return f
def garden(k): return tuple((x, 0., h * ease((k - d) * 1.5), min(1., max(0., (k - d - .3) * 2.2)), 0) for x, h, d in ((-72, 22, .0), (-56, 31, .12), (-43, 18, .3), (44, 27, .2), (57, 19, .36)))
POUR = dict(e2=(-24., -52.), h2=(-36., -56.))
CT = steps(BASE, None, dict(t=.08, h2=(-35, -44), e2=(-23, -47), hd=(-22, -78, -.02), jaw=.5), dict(POUR, t=.16, cn=-.25, hd=(-20, -80, .06), nk=((13, -78), (10, -92), (-3, -96)), lean=2, up=(3., 0., 0., 0., 0., 3.)), dict(t=.25, cn=-.62, hd=(-18, -82, .12), jaw=.9, op=1.08, gar=garden(.25)), dict(t=.33, cn=-.70, op=1.22, eyes=1.05, jaw=1.3, hd=(-17, -84, .16), nk=((14, -78), (13, -93), (1, -99)), gar=garden(.6), bud=1.4, brow=-.6), dict(t=.42, cn=-.64, op=1.28, hd=(-18, -84, .04), gar=garden(.9), bud=1.6, up=(0., 3., 0., 3., 0., 0.)), dict(t=.5, cn=-.72, op=1.3, hd=(-17, -85, .18), gar=garden(1.2), up=(3., 0., 3., 0., 0., 3.)), dict(t=.58, cn=-.64, op=1.28, hd=(-18, -84, .05), eyes=.08, gar=garden(1.3), up=(0., 3., 0., 3., 0., 0.)), dict(t=.67, cn=-.45, op=1.2, eyes=1., hd=(-19, -82, .10), gar=garden(1.3), up=(0.,) * 6), dict(t=.76, cn=-.1, e2=(-23, -48), h2=(-35, -46), op=1.1, jaw=.5, bud=1.2, hd=(-22, -79, -.02), nk=((12, -78), (8, -92), (-6, -95)), lean=1, gar=garden(.75), brow=0.), dict(t=.88, cn=.0, e2=BASE['e2'], h2=(-34, -38), op=1.03, jaw=.3, hd=(-24, -77, -.08), nk=BASE['nk'], lean=0, gar=garden(.3), bud=1.), None)
def cast(i):
    if i in (0, 11): return idle(0)
    d = dict(CT[i])
    if 3 <= i <= 8: d['drip'] = tuple((-66 - 5 * math.sin(j * 2.1) * 1. - (3 if i > 3 else 0), -30 + 30 * ((j * .29 + i * .37) % 1) ** 1.4) for j in range(6))
    f = figure(**d)
    if 4 <= i <= 8:
        k = {4: .6, 5: .9, 6: 1., 7: 1., 8: .6}[i]
        for x0, w_ in ((-57, 27), (50, 18)): e = ((X - CX - x0) / w_) ** 2 + ((Y - GROUND + .5) / 3.4) ** 2; f.glow(np.where((e < 1) & ~f.solid & (Y < GROUND + 1.5), (.85 - .55 * e) * k, 0), BLOOM)
        for x0, h_ in ((-74, 22), (-58, 31), (-45, 18), (42, 27), (55, 19)): d_ = np.hypot(X - CX - x0, Y - GROUND + h_); an = np.arctan2(Y - GROUND + h_, X - CX - x0) + i * .3; f.glow(np.where((d_ > 9.4) & (d_ < 9.4 + 5 * k) & (np.abs((an + 4 * tau) % (tau / 8) - tau / 16) * d_ < .8) & ~f.solid & (Y < GROUND), .8 * k, 0), BLOOM)
        sparks(f, [(CX + x + 4 * math.sin(i + j), GROUND - 14 - ((j * 17 + i * 9) % 70), 1.1 if j % 3 == 0 else .8) for j, x in enumerate((-78, -64, -50, -40, 40, 48, 58, 66))], BLOOM)
    return f
def loosened(k): return tuple((x + dx * k, y - 26 * k + 34 * k * k, a + 3 * k if y - 26 * k + 34 * k * k < -3 else 0.) for x, y, dx, a in ((-10, -104, 16, .4), (-26, -98, -20, 1.6), (4, -90, 26, 2.6)))
HT = steps(BASE, dict(t=.1, x=8, lean=11, sq=.97, nk=((16, -77), (21, -90), (13, -100)), hd=(-3, -90, .55), jaw=1.3, eyes=.25, brow=-1., op=1.1, lost=(1, 4, 6), fall=loosened(.1), h2=(-38, -48), e2=(-23, -50), cn=.6, h1=(42, -34), e1=(35, -46), sk=.9, wv=-4, up=(10., 5., 2., 0., 0., 0.), leaf=-.5), dict(t=.2, x=15, lean=16, sq=.95, nk=((18, -76), (26, -87), (22, -99)), hd=(8, -94, .85), fall=loosened(.55), h2=(-40, -54), cn=.8, h1=(47, -40), sk=1.2, wv=-6, up=(15., 8., 4., 0., 0., 0.)), dict(t=.35, x=14, lean=5, nk=((12, -78), (8, -93), (-6, -96)), hd=(-24, -80, -.05), jaw=.7, eyes=.7, fall=loosened(1.1), h2=(-34, -36), e2=BASE['e2'], cn=.1, h1=(33, -26), e1=(31, -41), sk=.5, wv=4, up=(0.,) * 6, leaf=.3), dict(t=.5, x=9, lean=-3, nk=((10, -78), (4, -92), (-11, -92)), hd=(-29, -71, -.25), jaw=.2, eyes=.85, brow=.8, fall=loosened(1.6), wv=2, op=.9, cn=-.1), dict(t=.65, x=5, lean=-1, nk=BASE['nk'], hd=(-26, -75, -.14), lost=(), op=.72, fall=loosened(1.9), wv=-1, cn=0., e1=BASE['e1'], h1=BASE['h1'], up=(4., 0., 0., 0., 0., 3.)), dict(t=.85, x=1, lean=0, op=.92, brow=.3, fall=(), wv=0, up=(0.,) * 6, hd=(-25, -76, -.12)), None)
def hurt(i): return idle(0) if i == 6 else figure(**HT[i])
ORDER = (1, 4, 6, 8, 20, 2, 25, 0, 23, 5, 3, 22, 7, 27, 21, 24, 26, 28)
BED = ((-6., -3.6, .45), (-24., -1.8, .0), (-55., -3.2, -.4), (-68., -1.8, 3.1), (57., -3.4, .5), (-15., -3., 2.7), (66., -1.8, 3.1))
DT = steps(BASE, dict(HT[0]), dict(HT[1]), dict(t=.3, x=11, lean=3, nk=((11, -78), (6, -92), (-9, -92)), hd=(-26, -73, -.2), jaw=.9, eyes=.9, brow=-1., op=.95, lost=ORDER[:4], fall=loosened(1.2), cn=0., wv=1), dict(t=.38, x=9, lean=0, nk=((10, -78), (2, -91), (-15, -86)), hd=(-30, -62, -.4), eyes=.7, lost=ORDER[:6], fall=loosened(1.9) + BED[:1], leaf=.5, h1=(32, -20), sk=.8), dict(t=.45, x=8, lean=-3, sq=.96, nk=((8, -79), (-5, -88), (-22, -74)), hd=(-34, -44, -.65), eyes=.5, op=.85, lost=ORDER[:9], fall=BED[:3], leaf=.8, e2=(-14, -42), h2=(-12, -30), bud=.7), dict(t=.52, x=7, lean=-5, sq=.90, nk=((6, -79), (-10, -82), (-27, -62)), hd=(-37, -26, -.9), eyes=.3, op=.75, jaw=.5, lost=ORDER[:11], fall=BED[:5], h1=(35, -14), e1=(31, -32), sk=1.3, h2=(-12, -29), rt=1.05), dict(t=.6, x=6, lean=-5, sq=.76, wide=1.04, nk=((5, -78), (-12, -74), (-29, -46)), hd=(-39, -17, -1.05), eyes=.12, op=.6, lost=ORDER[:13], fall=BED[:7], bud=.4, h1=(37, -9), e1=(32, -26), sk=1.45, h2=(-12, -34)),
    dict(t=.68, sq=.56, wide=1.1, nk=((4, -76), (-12, -66), (-29, -36)), hd=(-39, -21, -1.1), eyes=.0, jaw=.1, op=.5, lost=ORDER[:15], fall=BED, h1=(37, -8), e1=(32, -24), sk=1.5, h2=(-11, -46), rt=1.1), dict(t=.76, sq=.40, wide=1.16, nk=((3, -72), (-12, -58), (-28, -36)), hd=(-38, -28, -1.1), h2=(-11, -64), bud=.2), dict(t=.84, sq=.32, wide=1.2, hd=(-37, -35, -1.1), h2=(-11, -80), gar=((22, -17, 5, 0., 1),)), dict(t=.92, gar=((22, -17, 11, .1, 1),)), dict(t=1., gar=((22, -17, 16, .5, 1),)), dict(gar=((22, -17, 19, .9, 1),)), dict(gar=((22, -17, 20, 1.05, 1),)), dict(gar=((22, -17, 20, 1., 1),)), dict(gar=((22, -17, 20, 1., 1),)))
def death(i):
    f = figure(**DT[min(i, len(DT) - 1)])
    if i in (7, 8): dust(f, CX + 8, GROUND - 1, 9, 36, .8 if i == 7 else .45, 5)
    if 11 <= i <= 14: x, y = CX + DT[i]['x'] + 14, GROUND - 36; d, an = np.hypot(X - x, Y - y), np.arctan2(Y - y, X - x) + i * .3; f.glow(np.where((d > 10) & (d < 16) & (np.abs((an + 4 * tau) % (tau / 8) - tau / 16) * d < .8) & ~f.solid, .8, 0), BLOOM)          # everything sprouts
    f.gone = {11: .10, 12: .27, 13: .47, 14: .68, 15: .90, 16: 9}.get(i, 0); return f
CLIPS = dict(idle=(idle, 24), attack=(attack, 10), cast=(cast, 12), hurt=(hurt, 7), death=(death, 17)); STRIKES = dict(attack=[5]); VOICE, LIGHT, BITS = 'scarecrow', BLOOM, BONE
