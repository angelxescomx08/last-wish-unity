"""Polilla de Ropero: she has found your good cape. She has already eaten the lining."""
import kit; CANVAS = (280, 172, 166, 152); kit.canvas(*CANVAS)
from kit import *
WOOL = ramp('32202e', '74524e', 'b88f72', 'ecd0a2', 'fff8e0'); WING = ramp('241626', '553642', '93644e', 'cb9a62', 'f0d294'); SPOT = ramp('1a1838', '3c4a8c', '6aa2cc', 'd4f0ea'); CAPE = ramp('260a1c', '64122a', 'ae2238', 'e2503e', 'ff9a6a'); GOLD = ramp('5a2a10', 'b87420', 'f4c04a', 'fff0a8'); LEG = ramp('1c1020', '4a2c34', '86584a'); EYE = ramp('16341e', '3f8a2a', 'a8e03c', 'f2ffb4', 'ffffff'); LAMP = ramp('6a3410', 'c87a1c', 'ffc64a', 'fff0b0', 'ffffff'); DUST = ramp('5a4438', '8a6c50', 'bc9a6c', 'e8d09c')
PALETTE = WOOL + WING + SPOT + CAPE + GOLD + LEG + DUST
#  the wings, as they are at the top, in the middle and at the bottom of a beat (from the root: leading edge, tip, edge, corner, back)
NEAR = [((6, -26), (22, -46), (33, -40), (36, -22), (26, -6), (10, 2)), ((16, -18), (42, -30), (51, -20), (47, -4), (32, 6), (10, 8)), ((18, -4), (43, 6), (48, 18), (38, 28), (22, 26), (4, 12)), ((8, 8), (24, 30), (22, 42), (8, 40), (-2, 28), (-2, 10))]
HIND = [((20, -14), (36, -12), (38, 2), (26, 12), (8, 10)), ((26, -2), (42, 6), (40, 18), (26, 24), (6, 14)), ((20, 14), (33, 26), (26, 38), (12, 34), (2, 16)), ((10, 18), (18, 34), (8, 42), (-2, 34), (-4, 14))]
FAR = [((-10, -22), (-13, -44), (-2, -50), (9, -38), (12, -18), (8, -2)), ((-18, -16), (-36, -32), (-32, -42), (-14, -40), (2, -24), (6, -4)), ((-22, -6), (-46, -10), (-50, -22), (-34, -28), (-12, -20), (4, -4)), ((-20, 6), (-40, 14), (-48, 4), (-36, -8), (-14, -10), (4, -2))]
def beat(T, k):
    k = max(0., min(2.999, k)); a = int(k); return mix(T[a], T[a + 1], k - a)
#  b: move and turn of the body; near, far: where each wing is in its beat (0 up … 3 down); hem: how the cape trails (x, y); wave; belly: the curl of the abdomen; jaw, cheek: she chews; ant: her antennae; feet: do the legs hold on (1) or hang loose (0); shroud: how much of her the cape has covered
BASE = dict(b=(0., 0., 0.), near=.9, far=1., hem=(0., 0.), t=0., belly=0., jaw=.2, cheek=.3, ant=0., eyes=.9, look=(0., 0.), feet=1., shroud=0., bits=(), brow=0.)
def figure(**kw):
    p = dict(BASE); p.update(kw); f = Fig(); bx, by, br = p['b']; B = about((0, -60), br, (bx, by + 8)); S = lambda q: (CX + q[0], min(GROUND + .4, GROUND + q[1])) + tuple(q[2:]); Q = lambda *L: [S(B(q)) for q in L]; w = lambda k, a=1.: a * math.sin(tau * (p['t'] + k)); hx_, hy_ = p['hem']
    def wing(root, T, r, lo, spot, hind=False):
        R = lambda q: B((root[0] + q[0], root[1] + q[1])); P = [S(R(q)) for q in ((0, 0),) + tuple(T)]; L = P[1:]; n = len(L); out = [P[0], L[0], L[1] + (1,)]
        for k in range(1, n - 2): a, b = L[k], L[k + 1]; m = ((a[0] + b[0]) / 2, (a[1] + b[1]) / 2); c = (P[0][0] - m[0], P[0][1] - m[1]); d = math.hypot(*c) or 1; out += [(m[0] + c[0] / d * 2.6, m[1] + c[1] / d * 2.6), b + (1,)]      # a scalloped edge
        out += [L[-1]]; m = f.form(out, r, 5, lo, .16, 7)
        at = lambda u, v: tuple(P[0][z] + (L[1][z] - P[0][z]) * u * (1 - v) + (L[-2][z] - P[0][z]) * u * v + (L[2][z] - (L[1][z] + L[-2][z]) / 2) * u * math.sin(v * math.pi) * .7 for z in (0, 1))
        for v in (.12, .34, .56, .80): f.stroke([P[0], at(.5, v), at(.92, v)], r[1], .55, m)
        for u, c in ((.90, 0), (.82, 4), (.62, 1), (.36, 1)): f.stroke([at(u, v) for v in (0, .25, .5, .75, 1)], r[c], .9 if c else 1.1, m)
        x, y = at(.62, .42); z = spot; f.orb(x, y, z, z * .92, GOLD, .02, line=r[0]); f.flat(m & (np.hypot(X - x, Y - y) < z * .72), SPOT[0]); f.flat(m & (np.hypot(X - x, Y - y) < z * .46), SPOT[1]); f.flat(m & (np.hypot(X - x + z * .24, Y - y + z * .28) < z * .24), SPOT[3]); return m
    sh = p['shroud']
    # far wings, against the light
    wing((-1, -69), beat(FAR, p['far']), WING, -.20, 5.)
    # her belly: rings of wool that get narrower
    bl = p['belly']; C = [B(q) for q in ((4, -62), (14, -55), (23, -46 + 3 * bl), (28 - 3 * bl, -35 + 1 * bl), (26 - 9 * bl, -26 - 1 * bl))]; W_ = (10, 11, 9.6, 7., 3.4)
    for k in range(5, -1, -1):
        u = .10 + k * .16; q = S(curve(C, u)); z = np.interp(u, np.linspace(0, 1, 5), W_); a = S(curve(C, u + .05)); an = math.atan2(a[1] - q[1], a[0] - q[0]); f.orb(q[0], q[1], z * .78, z, WOOL if k % 2 else WING, .02 - .02 * k, rot=an, tex=.5, seed=k)
        for s_ in (-1, 1):
            for g in (-.5, .1, .7): d = an + s_ * (1.57 + g * .5); f.slab([(q[0] + math.cos(d - .22) * z * .9, q[1] + math.sin(d - .22) * z * .9), (q[0] + math.cos(d + .22) * z * .9, q[1] + math.sin(d + .22) * z * .9), (q[0] + math.cos(d) * (z + 2.6), q[1] + math.sin(d) * (z + 2.6))], WOOL if k % 2 else WING, .55 - .2 * (s_ > 0))
    wing((9, -64), beat(HIND, p['near']), WING, -.04, 4.4, True)
    # the cape: your cape. It hangs from her teeth and from her back feet, and it has holes
    mouth = B((-24.5, -58)); grip = B((3, -43)) if p['feet'] else B((3, -46)); g2 = B((-9, -45))
    if sh < .05:
        H_ = [(-31, -13), (-27, -7), (-21, -10), (-15, -3.4), (-8, -7), (-1, -2), (6, -6), (13, -1.6), (19, -5), (24, -9)]; hem = [(bx * .6 + hx_ + x + w(k * .11, 1.6), hy_ + by * .15 + y + w(k * .17 + .2, 1.4)) for k, (x, y) in enumerate(H_)]
        s0 = ((mouth[0] + hem[0][0]) / 2 - 3 + w(.1), (mouth[1] + hem[0][1]) / 2); s1 = ((grip[0] + hem[-1][0]) / 2 + 3 + w(.4), (grip[1] + hem[-1][1]) / 2); sag = ((mouth[0] + grip[0]) / 2 - 1, max(mouth[1], grip[1]) + 3)
        holes = np.zeros((H, W), bool)
        for u, v, z in ((.30, .56, 3.4), (.62, .72, 2.6), (.52, .36, 2.)): x, y = S(((s0[0] * (1 - u) + s1[0] * u) + (v - .5) * hx_ * .6, (mouth[1] * (1 - v) + (hem[4][1]) * v) + 6)); holes |= np.hypot((X - x) * (1 + .25 * np.sin(Y * 1.7)), (Y - y)) < z
        bite = [(s0[0] + .5, s0[1] - 7), (s0[0] + 5.5, s0[1] - 5.6, 1), (s0[0] + 3.4, s0[1] - 1.6), (s0[0] + 6, s0[1] + 1, 1), (s0[0] + 1, s0[1] + 3, 1)]
        m = f.form([S(q) for q in [mouth, (mouth[0] * .55 + s0[0] * .45 - 1.6, mouth[1] * .55 + s0[1] * .45)] + bite + [q + ((1,) if k % 2 else ()) for k, q in enumerate(hem)] + [s1, grip, sag]], CAPE, 7, .04, .06, 4, cut=~holes); f.flat(grow(holes) & m & (Y > 0) & ~holes, CAPE[0])
        for u, c in ((.10, 1), (.27, 1), (.45, 0), (.66, 1), (.85, 0)): k = u * 9; q = hem[int(k)]; z = hem[min(9, int(k) + 1)]; e = (q[0] + (z[0] - q[0]) * (k % 1), q[1] + (z[1] - q[1]) * (k % 1)); a = (mouth[0] + (grip[0] - mouth[0]) * u, mouth[1] + (grip[1] - mouth[1]) * u + 9 * math.sin(u * math.pi)); L = [S(a), S(((a[0] + e[0]) / 2 + 3 * math.sin(k * 3) + hx_ * .15, (a[1] + e[1]) / 2)), S(e)]; f.stroke(L, CAPE[c], 1., m); f.stroke([(x + 1.8, y) for x, y in L], CAPE[4 if u < .4 else 3], .6, m)
        f.stroke([S((x, y - 3.4)) for x, y in hem], GOLD[2], .9, m); f.stroke([S((x, y - 1.8)) for x, y in hem], GOLD[1], .5, m)
        for k in (2, 5, 8): f.stroke([S((hem[k][0], hem[k][1])), S((hem[k][0] + 1 + w(k * .1), hem[k][1] + 4))], CAPE[3], .55, np.ones((H, W), bool))          # loose threads
        q = S((grip[0] - 1, grip[1] + 3)); f.orb(q[0], q[1], 2.6, 2.6, GOLD, .1)                                                                                    # the clasp
    # legs
    def leg(a, k, b, lo): f.limb([S(a), S(k), S(b)], (2., 1.5, 1.), LEG, lo, n=20); f.orb(*S(b)[:2], 1.5, 1.3, LEG, lo + .3)
    fl = p['feet']
    for a, k, b, lo in (((6, -52), (13, -46), (3, -42), .0), ((-2, -52), (0, -45), (-9, -44), .1), ((-9, -54), (-18, -49), (-22, -55), .2)):
        if not fl: b = (b[0] + 5, b[1] + 1 - 4 * (b[0] > 0)); k = (k[0] + 3, k[1] - 1)
        leg(B(a), B(k), B(b), lo)
    # chest and ruff: she is all fur coat
    f.orb(*Q((1, -62))[0][:2], 13, 11.6, WOOL, .02, rot=br + .3, tex=.5, seed=3)
    N = [(-10, -75), (-15, -70), (-17, -63), (-16, -56), (-11, -51), (-4, -48.6), (4, -49.6), (9, -54), (11, -62), (8, -70), (2, -75), (-4, -77)]; ruff = []
    for k, q in enumerate(N): z = N[(k + 1) % 12]; o = (q[0] - -3, q[1] - -63); d = math.hypot(*o); ruff += [(q[0], q[1]), (q[0] + o[0] / d * 3.6 + (z[0] - q[0]) * .5, q[1] + o[1] / d * 3.6 + (z[1] - q[1]) * .5 + w(k * .1, .5), 1)]
    m = f.form(Q(*ruff), WOOL, 9, .10, .22, 2)
    for x, y in ((-8, -55), (-2, -54), (5, -57), (-1, -60), (6, -64), (1, -69), (-6, -71)): f.stroke(Q((x - 2.4, y - 1.4), (x, y + 1.8), (x + 2.4, y - 1.4)), WOOL[1], .62, m)
    wing((3, -66), beat(NEAR, p['near']), WING, .10, 7.4)
    # antennae: two feathers
    def feather(P_, lo):                                           # a comb of down: one leaf with its teeth cut in it
        L = Q(*P_); A, Z = [], []
        for k in range(11):
            u = k / 10; q, z = curve(L, max(0, u - .05)), curve(L, min(1, u + .05)); d = math.atan2(z[1] - q[1], z[0] - q[0]); c = curve(L, u); l = 4.8 * math.sin(math.pi * (.10 + .86 * u)) * (1 if k % 2 else .62) + .5
            A.append((c[0] + math.cos(d + 1.1) * l, c[1] + math.sin(d + 1.1) * l)); Z.append((c[0] + math.cos(d - 1.1) * l, c[1] + math.sin(d - 1.1) * l))
        m = f.form(A + Z[::-1], WOOL, 2, lo - .04, soft=False); f.stroke(L, WING[1], .7, m, 60)
        for k in range(1, 10, 2): f.stroke([A[k], curve(L, k / 10 - .06), Z[k]], WOOL[1], .5, m)
    an = p['ant']; feather(((-14, -74), (-17, -86 + an), (-13 + 2 * an, -96 + 1.5 * an), (-4 + 4 * an, -101 + 4 * an)), -.12)
    # head
    j, ck = p['jaw'], p['cheek']; h = f.form(Q((-9, -77), (-17, -79.6), (-25, -76), (-28.6, -68), (-27 - ck, -60), (-22, -55.6 + j), (-15, -54.6), (-9 + ck, -58), (-7, -67)), WOOL, 7, .06, .2, 6)
    feather(((-19, -76), (-25, -87 + an), (-33 + 2 * an, -94 + 2 * an), (-44 + 3 * an, -94 + 4 * an)), .10)
    lx, ly = p['look']
    for e, wd, y in ((-24.4, 3.8, -67.4), (-14, 5.6, -67)):        # eyes made to see one candle a league away
        q = Q((e, y))[0]; f.orb(q[0], q[1], wd + 1.1, wd + 1.3, WING, -.14); f.eye(q[0], q[1], wd, wd + .2, EYE, p['eyes'], .22 * p['brow'] * (1 if e < -20 else -1), LEG[0], look=(-1.6 + lx, -1.4 + ly))
        if p['eyes'] > .3: f.flat(np.hypot(X - q[0] + 1. - lx, Y - q[1] - .3 - ly) < wd * .34, LEG[0]); f.glow(np.where((np.abs(X - q[0] + 2.2 - lx) < .6) & (np.abs(Y - q[1] + 1.4 - ly) < .6), 1., 0), EYE)
    f.form(Q((-28 - ck, -61.6), (-23, -61), (-18.6, -60.4), (-18, -57.6), (-22, -56.4), (-27 - ck, -58)), WOOL, 2, .18)
    y1 = -56.6 + 2.6 * j; f.flat(ring(Q((-27, -58), (-22, -57.4), (-18.4, -57.8), (-20, y1), (-25, y1))) & (f.solid | True), LEG[0])
    for x in (-25.4, -22.6): f.slab(Q((x - 1.2, -58), (x + 1.2, -58), (x + 1., -54.8), (x - 1., -54.8)), WOOL, .95, line=LEG[0])
    if sh > .04:                                                   # it ends up being hers after all
        k = min(1, sh); T = [(-42, -.4, 1), (-37, -9), (-31, -21), (-21, -30), (-9, -29), (3, -22), (16, -21), (27, -14), (35, -6), (46, -.4, 1), (20, .4), (0, .4), (-20, .4)]; up = (1 - k) * -26; T = [(q[0] + bx + (1 - k) * 6 * math.sin(n), min(.4, q[1] * (.7 + .3 * k) + up * (1 if n not in (0, 9) else .4))) + tuple(q[2:]) for n, q in enumerate(T)]
        holes = np.zeros((H, W), bool)
        for x, y, z in ((-14, -18.6, 4.4), (12, -11, 2.6), (-26, -9, 1.8)): q = S((x + bx, y + up)); holes |= np.hypot(X - q[0], Y - q[1]) < z
        m = f.form([S(q) for q in T], CAPE, 8, .06, .06, 4, cut=~holes)
        for a, b, c in (((-25, -27), (-31, -14), (-34, -1)), ((-16, -13), (-19, -7), (-20, -1)), ((-4, -26), (-3, -14), (-6, -1)), ((8, -20), (8, -10), (6, -1)), ((19, -19), (24, -10), (28, -1))): L = [S((q[0] + bx, min(0, q[1] + up))) for q in (a, b, c)]; f.stroke(L, CAPE[1], 1., m); f.stroke([(x + 1.8, y) for x, y in L], CAPE[4], .6, m)
        f.stroke([S((q[0] + bx, min(-2.4, q[1] + up - 2))) for q in ((-37, -1), (-20, -1), (0, -1), (20, -1), (41, -1))], GOLD[2], .9, m)
    for x, y, a, z in p['bits']:                                   # what she drops: scales of her wings and lint
        x, y = CX + x, min(GROUND - 1, GROUND + y); f.form([(x + math.cos(a + u) * z * v, y + math.sin(a + u) * z * v * .8) for u, v in ((0, 1.5), (1.5, .8), (3.1, 1.3), (4.6, .8))], CAPE if int(z * 10) % 2 else WING, 1, .2)
    f.p = p; return f
def idle(i):
    t, b, l, l2, l3 = sway(i); s, c = math.sin(tau * 4 * t), math.cos(tau * 4 * t); chew = max(0, math.sin(tau * 5 * t)) if t > .3 else 0          # four beats, and the body goes up when the wings go down; she does not stop chewing
    return figure(b=(1.6 * l, 1.6 * c + 1.2 * l2, .03 * l2), near=1.5 - 1.0 * c, far=1.55 - .9 * math.cos(tau * (4 * t - .08)), hem=(1.6 * l3 - .8 * s, -.8 * c), t=t, belly=.35 * s + .3 * l, jaw=.15 + .8 * chew, cheek=.3 + .9 * (1 - chew) * (t > .3), ant=1.2 * l3 - .6 * s, eyes={9: .4, 10: .08, 11: .5}.get(i, .9), look=(0, -1.4 * min(1, max(0, 8 * (t - .6))) * (t < .85)))
AT = steps(BASE, None,
    dict(b=(5, -3, .10), near=.5, far=.5, hem=(-1, 0), t=.05, ant=-1, brow=.6, cheek=.2),
    dict(b=(11, -8, .22), near=.15, far=.2, hem=(-5, -2), t=.12, ant=-2, brow=1.2, belly=1., eyes=1.),
    dict(b=(16, -13, .34), near=0., far=0., hem=(-8, -5), t=.2, ant=-3, brow=1.6, belly=1.6, eyes=1.1, jaw=.6),
    dict(b=(-30, -3, -.30), near=1.5, far=.7, hem=(9, -3), t=.3, ant=5, belly=-.6, jaw=1.3, cheek=0., bits=((8, -58, .4, 1.6), (22, -40, 1.4, 1.5))),
    dict(b=(-54, -3, -.15), near=2.9, far=2.6, hem=(10, -3), t=.4, ant=6, belly=-1.4, jaw=1.8, eyes=1.15, bits=((-6, -62, 1.4, 1.6), (12, -30, 2.4, 1.5), (-20, -84, 2., 1.7))),
    dict(b=(-50, 3, -.14), near=2.2, far=2.3, hem=(0, 0), t=.5, ant=2, jaw=.4, cheek=1.2, bits=((-14, -50, 2.4, 1.6), (6, -14, 3.4, 1.5), (-30, -96, 3., 1.7))),
    dict(b=(-36, -4, .06), near=.5, far=.8, hem=(-6, 0), t=.62, ant=-2, belly=.6, jaw=1., cheek=.6, brow=.6, bits=((-20, -30, 3.4, 1.6), (2, -2, 4., 1.5), (-38, -84, 4., 1.7))),
    dict(b=(-19, 1, .08), near=1.9, far=1.7, hem=(-5, 0), t=.75, ant=1, belly=0., jaw=.2, cheek=1.2, eyes=.9, bits=((-24, -8, 4.4, 1.6), (-44, -56, 5., 1.7))),
    dict(b=(-6, -2, .04), near=.7, far=.8, hem=(-2, 0), t=.9, ant=0., brow=.1, jaw=.6, cheek=.5, bits=((-26, -1, 5., 1.6), (-46, -22, 6., 1.7))))
def powder(f, k, seed=2): f.smoke([(CX - 98 - 6 * n - 5 * k + 5 * math.sin(n * 2.2), GROUND - 50 + 21 * math.sin(n * 1.7 + .6) * (1 + .18 * k) + 5 * k, (7.5 + 2.2 * (n % 3)) * (1, 1.15, .95, .5)[k], .95) for n in range(-2, 5)], DUST, seed=seed)
def attack(i):
    f = idle(0) if i == 0 else figure(**AT[i])
    if i == 4: [f.glow(tube([(CX + 22 + 4 * k, GROUND - 92 + 13 * k), (CX + 4 + 4 * k, GROUND - 86 + 12 * k), (CX - 10 + 3 * k, GROUND - 78 + 12 * k)], (.2, 1., .3), 24)[0] * .6 * (~f.solid), LAMP) for k in range(4)]
    if i == 5: f.glow(blast(CX - 107, GROUND - 36, 14, 1., 4), LAMP); [sweep(f, CX - 60, GROUND - 58, 52 + 7 * k, 4.4, 2.9 + .1 * k, 3.4, .8, LAMP) for k in range(2)]
    if 5 <= i <= 8:
        powder(f, i - 5); sparks(f, [(CX - 90 - 6 * (i - 5) + 27 * math.cos(n * 1.9), GROUND - 48 + 5 * (i - 5) + 27 * math.sin(n * 1.9), 1.2 if (n + i) % 3 == 0 else .7) for n in range(9)], LAMP)
    return f
CT = steps(BASE, None,
    dict(b=(0, 2, .06), near=1.8, far=1.7, look=(.4, -1.8), t=.05, eyes=1., ant=1, jaw=0., cheek=0.),
    dict(b=(0, 5, .16), near=.2, far=.3, look=(.8, -2.2), t=.12, eyes=1.15, ant=-2, belly=.8, hem=(1, 0)),
    dict(b=(-2, -6, .20), near=2.7, far=2.6, look=(1., -2.4), t=.2, eyes=1.2, ant=4, belly=-.4, hem=(0, 0)),
    dict(b=(-7, -14, .16), near=.4, far=.5, t=.3, ant=2, hem=(3, -8), belly=.4),
    dict(b=(-2, -19, .20), near=2.5, far=2.4, t=.4, ant=4, hem=(-2, -11)),
    dict(b=(6, -18, .24), near=.4, far=.5, t=.5, ant=1, hem=(-5, -12), look=(-.6, -2.4)),
    dict(b=(8, -15, .20), near=2.5, far=2.4, t=.6, ant=4, hem=(-4, -9), look=(-1., -2.4)),
    dict(b=(3, -17, .16), near=.5, far=.6, t=.7, ant=1, hem=(2, -10), look=(0., -2.4)),
    dict(b=(1, -9, .08), near=2.2, far=2.1, t=.8, ant=3, hem=(1, -4), look=(0, -1.4), eyes=1.),
    dict(b=(0, -2, .03), near=.6, far=.7, t=.92, ant=0, hem=(0, -1), look=(0, 0), eyes=.9, belly=0., jaw=.15, cheek=.3), None)
def lamp(f, k, t):                                                 # a lamp that only she sees
    x, y = CX - 16, GROUND - 110; d = np.hypot(X - x, Y - y) * (1 + .06 * np.sin(np.arctan2(Y - y, X - x) * 7 + t * 3)) / k; g = (~f.solid) & (~f.lit); q = np.where(d < 7, 1., np.where(d < 11, .72, 0)); q = np.maximum(q, np.where((d < 19) & CHECK, .46, 0)); q = np.maximum(q, np.where((d < 29) & CHECK & (Y.astype(int) % 2 == 0), .30, 0)); q = np.maximum(q, np.where((d < 38) & (X.astype(int) % 4 == 1) & (Y.astype(int) % 4 == (X.astype(int) // 4 % 2) * 2), .28, 0)); f.glow(q * g * (Y > 3), LAMP)
def cast(i):
    if i in (0, 11): return idle(0)
    f = figure(**CT[i])
    if 2 <= i <= 9: lamp(f, (.35, .7, 1., 1.08, 1., 1.08, .95, .55)[i - 2], i * .3)
    if 4 <= i <= 9: sparks(f, [(CX - 14 + (30 + 7 * (n % 4)) * math.cos(n * 1.7 + i * .3), GROUND - 86 + 6 * (n % 5) + 3.5 * (i - 4) + 18 * math.sin(n * 2.3), 1.2 if (n + i) % 3 == 0 else .7) for n in range(12)], LAMP)
    return f
HT = steps(BASE,
    dict(b=(9, -5, .42), near=2.6, far=.3, hem=(-8, -6), t=.1, belly=-1.6, jaw=1.6, cheek=0., ant=-5, eyes=.15, brow=-1., feet=0., bits=((-16, -80, .5, 1.6), (-24, -62, 1.5, 1.7), (14, -94, 2.2, 1.5))),
    dict(b=(16, -8, .56), near=2.9, far=.1, hem=(-12, -10), t=.2, ant=-6, eyes=.1, bits=((-24, -86, 1.5, 1.6), (-34, -58, 2.5, 1.7), (18, -102, 3.2, 1.5))),
    dict(b=(17, 1, .20), near=.3, far=1.8, hem=(-6, -2), t=.35, ant=4, belly=.6, eyes=.5, jaw=.8, bits=((-28, -72, 2.5, 1.6), (-40, -40, 3.5, 1.7), (24, -88, 4.2, 1.5))),
    dict(b=(12, 4, -.08), near=2.4, far=2.2, hem=(3, 0), t=.5, ant=2, belly=0., eyes=.7, jaw=.2, brow=1., feet=1., bits=((-30, -48, 3.5, 1.6), (-43, -18, 4.5, 1.7), (27, -64, 5.2, 1.5))),
    dict(b=(7, -2, .05), near=.4, far=.5, hem=(-3, 0), t=.65, ant=-1, eyes=.85, bits=((-31, -22, 4.5, 1.6), (-44, -1, 5.5, 1.7), (28, -36, 6.2, 1.5))),
    dict(b=(3, 1, 0.), near=1.8, far=1.7, hem=(-1, 0), t=.8, ant=.5, brow=.4, eyes=.9, cheek=.3, bits=((-31, -1, 5., 1.6), (28, -10, 7., 1.5))), None)
def hurt(i): return idle(0) if i == 6 else figure(**HT[i])
DT = steps(BASE, dict(HT[0]), dict(HT[1]),
    dict(b=(15, -5, .10), near=2.4, far=1.6, hem=(-3, -2), t=.35, ant=3, belly=.4, eyes=1.15, brow=-1., jaw=.9, feet=1., bits=((-28, -72, 2.5, 1.6), (22, -88, 4.2, 1.5))),
    dict(b=(13, 4, -.10), near=1.3, far=2.4, hem=(0, 0), t=.5, ant=0, eyes=1., jaw=.5, bits=((-30, -44, 3.5, 1.6), (25, -62, 5., 1.5), (2, -98, 1., 1.6))),
    dict(b=(11, 20, -.16), near=.2, far=.1, hem=(-2, 6), t=.6, ant=-5, belly=-1., eyes=.9, jaw=1., bits=((26, -34, 6., 1.5), (4, -88, 2., 1.6), (-20, -84, 3., 1.7))),
    dict(b=(8, 40, -.02), near=1.6, far=1.9, shroud=.06, t=.7, ant=5, eyes=.5, jaw=1.2, belly=-3., bits=((26, -8, 7., 1.5), (6, -76, 3., 1.6), (-24, -66, 4., 1.7), (30, -60, 1., 1.5))),
    dict(b=(7, 41, .02), near=2.2, far=2.5, shroud=.55, ant=3, eyes=.8, jaw=.4, bits=((9, -58, 4., 1.6), (-28, -46, 5., 1.7), (34, -44, 2., 1.5))),
    dict(b=(6, 42, 0.), near=2.8, far=2.9, shroud=1., ant=2, eyes=1.1, jaw=.2, bits=((11, -44, 5., 1.6), (-32, -40, 6., 1.7), (37, -28, 3., 1.5))),
    dict(eyes=.6, ant=1, bits=((13, -34, 6., 1.6), (-46, -20, 7., 1.7), (40, -12, 4., 1.5))),
    dict(eyes=.12, ant=0, bits=((14, -26, 6.5, 1.6), (-50, -5, 8., 1.7), (52, -2, 5., 1.5))), dict(eyes=0., ant=-1, bits=((14, -24, 6.6, 1.6), (-51, -1, 8., 1.7), (53, -1, 5., 1.5))))
def death(i):
    f = figure(**DT[min(i, len(DT) - 1)])
    if i == 5: dust(f, CX + 6, GROUND - 1, 8, 38, 1., 3)
    if i in (6, 7): f.smoke([(CX + 6 + 17 * (n - 2.5), GROUND - 4 - 5 * (n % 2) - 3 * (i - 6), 5.5 - 1.6 * (i - 6), .9) for n in range(6)], DUST, seed=4)
    f.gone = {11: .10, 12: .27, 13: .47, 14: .68, 15: .90, 16: 9}.get(i, 0); return f
CLIPS = dict(idle=(idle, 24), attack=(attack, 10), cast=(cast, 12), hurt=(hurt, 7), death=(death, 17)); STRIKES = dict(attack=[5]); VOICE, LIGHT, BITS = 'bat', EYE, WOOL
