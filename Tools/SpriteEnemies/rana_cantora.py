"""Rana Cantora: a tree frog with a boa, a plume and no ear at all. She sings to the last row, and the last row leaves."""
import kit; CANVAS = (284, 158, 170, 138); kit.canvas(*CANVAS)
from kit import *
SKIN = ramp('0c2420', '1d5a30', '44a03a', '92d448', 'dcf48c'); CREAM = ramp('5a4660', 'a8909a', 'e2d4b8', 'fffbe6'); FLANK = ramp('161c4c', '2c4cac', '62a4ec'); FEET = ramp('4a1a14', 'b04a1c', 'f28e30', 'ffd27a'); BOA = ramp('3c0a38', '8c1c62', 'da408e', 'ff8cba', 'ffd8e6'); MAW = ramp('2a0616', '6c1028', 'bc3448', 'f48088'); SAC = ramp('6a3a5a', 'b87088', 'eab0a4', 'ffe2c8', 'fffdf0'); SONG = ramp('5c1440', 'd83a78', 'ff9a6a', 'ffe49a', 'fffdf0'); EYE = ramp('5a0a14', 'd4301e', 'ff8038', 'ffe49a')
PALETTE = SKIN + CREAM + FLANK + FEET + BOA + MAW + SAC
#  head: where it goes and how far her nose points up; jaw, sac: mouth and throat; f1, f2: near and far foot (heel) and how much the toes lift; a1, a2: near and far arm (elbow, wrist, turn of the hand); boa: how its two ends hang (x of the front one, x of the back one); plume: how the feather falls
BASE = dict(x=0., y=0., lean=0., sq=1., wide=1., head=(0., 0., .16), jaw=.30, sac=.5, eyes=.62, brow=0., f1=(17., 0., 0.), f2=(-4., 0., 0.), a1=((17., -45.), (4., -39.), .0), a2=((-26., -52.), (-40., -62.), 0.), boa=(0., 0.), plume=0., notes=(), rot=0., drop=(0., 0.), feather=None)
def note(f, x, y, z, r=SONG):                                      # an eighth, written in light
    e = np.clip(1.35 - np.hypot((X - x) / (2.6 * z), (Y - y + (X - x) * .25) / (2. * z)), 0, 1); s = np.where((np.abs(X - x - 2 * z) < .8) & (Y < y) & (Y > y - 9 * z), .85, 0); u = (X - x - 2 * z) / (4 * z); g = np.where((u > 0) & (u < 1) & (np.abs(Y - (y - 9 * z + 5 * z * np.abs(u) ** .8)) < 1.3 * z * (1.1 - u)), .7, 0); f.glow(np.maximum(np.maximum(e, s), g) * (~f.solid), r)
def figure(**kw):
    p = dict(BASE); p.update(kw); f = Fig(); at0 = bend(p['x'], p['y'], p['lean'], p['sq'], p['wide']); turn = about((3, -30), p['rot'], p['drop']); at = lambda q: at0(turn(q)); P = lambda *L: [at(q) for q in L]; spots = lambda q, d: .16 * (noise(X * .4, Y * .4, 5) - .5)
    def leg(ft, hip, lo):                                         # folded in three, like every frog's: thigh, shin and a foot as long as both
        h = P(hip)[0]; x, y, u = CX + ft[0], min(GROUND, GROUND + ft[1]), ft[2]; a = (x, y - 5.5); dx, dy = a[0] - h[0], a[1] - h[1]; L = max(1, math.hypot(dx, dy)); L1, L2 = 19., 20.; c = max(-1, min(1, (L1 * L1 + L * L - L2 * L2) / (2 * L1 * L))); w = math.atan2(dy, dx) + math.acos(c); k = (h[0] + math.cos(w) * L1, h[1] + math.sin(w) * L1)
        T = about((x, y - 1), u); B = lambda *q: [T((x + a_, y + b_)) + tuple(z) for a_, b_, *z in q]
        f.form(B((3, -1), (1, -6), (-7, -5), (-15, -5.4, 1), (-15, -3.6), (-19, -3.2, 1), (-17, -1.6), (-21, 0, 1), (-8, .4)), FEET, 3, lo - .16)
        for a_, b_ in ((-21, -.4), (-18.6, -3.2), (-15, -5.4)): t = B((a_, b_))[0]; f.limb([B((-4, -3))[0], B((a_ * .6, b_ * .9 - 1.4))[0], t], (1.6, 1.1, 1.), FEET, lo + .1, n=20, line=FEET[1]); f.orb(t[0], min(GROUND - 1.2, t[1]), 2.3, 1.8, FEET, lo + .12)
        f.limb([k, ((k[0] + a[0]) / 2 + 1.5, (k[1] + a[1]) / 2), B((1, -4))[0], B((-6, -2.6))[0]], (3.6, 3., 2.5, 2.2), SKIN, lo, n=34)
        d = math.atan2(k[1] - h[1], k[0] - h[0]); nx, ny = -math.sin(d), math.cos(d); V = lambda t, o: (h[0] + (k[0] - h[0]) * t + nx * o, h[1] + (k[1] - h[1]) * t + ny * o)
        m = f.form([V(-.25, -6), V(.2, -6.6), V(.75, -5), V(1.12, -3), V(1.16, 2), V(.7, 5), V(.15, 7), V(-.25, 5)], SKIN, 6, lo + .06, .14)
        for t in (.3, .55, .8): f.stroke([V(t, 6), V(t - .05, 1.6)], FLANK[1], 1.1, m); f.stroke([V(t + .1, 6), V(t + .06, 2.6)], FEET[2], .55, m)
    def hand(w, d, lo, sgn=1):
        for a, L in ((-1.25, 8.), (-.5, 11.), (.14, 11.), (.85, 8.)): t = (w[0] + math.cos(d + a) * L, w[1] + math.sin(d + a) * L); f.limb([w, ((w[0] + t[0]) / 2, (w[1] + t[1]) / 2 - .6), t], (1.5, .9, .8), FEET, lo + .16, n=14, line=FEET[0]); f.orb(t[0], t[1], 1.9, 1.8, FEET, lo + .24, line=FEET[0])
    def arm(A, s, lo):
        a, e, w = P(s, A[0], A[1]); d = math.atan2(w[1] - e[1], w[0] - e[0]) + A[2]; hand((w[0] + math.cos(d) * 1.5, w[1] + math.sin(d) * 1.5), d, lo); f.limb([a, ((a[0] + e[0]) / 2, (a[1] + e[1]) / 2 + 1), e, ((w[0] + e[0]) / 2, (w[1] + e[1]) / 2 + .6), w], (4.4, 3.6, 3., 2.7, 2.), SKIN, lo + .04, spots, n=40)
    def feathers(pts, n, w0, lo, seed=0):                         # the boa: tufts, one over the other, all along it
        C = curve(pts, np.linspace(0, 1, n))
        for k, (x, y) in enumerate(C):
            z = w0 * (1 - .25 * abs(2 * k / (n - 1) - 1)); a0 = k * 2.1 + seed; O = []
            for q in range(12): a = a0 + q * tau / 12; r = z * (1.16 if q % 2 else .86) * (1 + .12 * math.sin(k * 3 + q * 2)); O.append((x + math.cos(a) * r, y + math.sin(a) * r) + ((1,) if q % 2 else ()))
            f.form(O, BOA, 6, lo + (.06 if k % 2 else -.06), line=BOA[1])
    b0, b1 = p['boa']
    # behind: the far arm that reaches for the high note, the far leg, the tail of the boa
    feathers(P((9, -60), (20, -56), (25 + b1 * .4, -44), (24 + b1, -30), (27 + 1.5 * b1, -18)), 13, 5.4, -.10, 1)
    leg(p['f2'], (-1, -32), -.16); arm(p['a2'], (-10, -56), -.10)
    # her body: a pear that stands on its narrow end and sticks its chest out
    m = f.form(P((-10, -60), (-17, -51), (-17, -41), (-11, -31), (0, -25), (11, -27), (16, -36), (14, -48), (9, -60), (0, -65)), SKIN, 11, .05, .12)
    f.form(P((-10, -59), (-15.6, -51), (-15.8, -41.4), (-10.4, -32), (-1, -26.6), (3, -31), (2, -42), (0, -54), (-3, -60)), CREAM, 8, .08, .06, line=SKIN[1])
    for k in range(3): f.stroke(P((-13.6 + k * 1.2, -36 + k * 3.4), (-6, -33.6 + k * 3.2), (1, -36.4 + k * 3)), CREAM[1], .55)
    for k in range(4): f.stroke(P((6.4 + .4 * k, -50 + k * 5.4), (9.6, -47.6 + k * 5.4), (14, -48 + k * 5)), FLANK[2 if k % 2 else 1], 1.2, m)
    leg(p['f1'], (9, -33), .05)
    # head: hinge of the jaw at (10, 2); the throat hangs from the lower one
    hx_, hy_, r = p['head']; o = at((-5, -74)); o = (o[0] + hx_, o[1] + hy_); r2 = r + p['lean'] * .012 + p['rot']; T = about(o, r2); K = lambda *L: [T((o[0] + q[0], o[1] + q[1])) + tuple(q[2:]) for q in L]; j = p['jaw']; J_ = about((10, 2), -.86 * j); J = lambda *L: K(*[J_(q) for q in L]); sac = p['sac']
    f.form(P((-9, -58), (9, -58)) + K((13, 2), (4, 9), (-8, 8)), SKIN, 7, -.06)
    q = K((9, -12))[0] if p['feather'] is None else (CX + p['feather'][0], GROUND + p['feather'][1]); pl = p['plume']; A = [q, (q[0] + 5, q[1] - 8), (q[0] + 13 + pl, q[1] - 13 + .2 * abs(pl)), (q[0] + 23 + 1.6 * pl, q[1] - 13 + .8 * pl), (q[0] + 30 + 2 * pl, q[1] - 4 + 1.6 * pl)]          # the plume
    C = curve(A, np.linspace(0, 1, 15)); up, dn = [], []
    for k in range(15): a, b = C[max(0, k - 1)], C[min(14, k + 1)]; L = math.hypot(b[0] - a[0], b[1] - a[1]) or 1; n_ = ((b[1] - a[1]) / L, -(b[0] - a[0]) / L); w = 7.2 * math.sin(math.pi * min(1, (k + 1.6) / 15.5) ** .75) * (1.1 if k % 2 else .72); up.append((C[k][0] - n_[0] * w * .8, C[k][1] - n_[1] * w * .8)); dn.append((C[k][0] + n_[0] * w, C[k][1] + n_[1] * w))
    f.form([C[0]] + up[1:] + [tuple(C[-1])] + dn[1:][::-1], BOA, 4, .06, soft=False); f.stroke(A, BOA[4], .7)
    for k in (3, 5, 7, 9, 11): f.stroke([C[k], up[k + 1]], BOA[1], .5); f.stroke([C[k], dn[k + 1]], BOA[1], .5)
    feathers(P((12, -62), (8, -54), (-2, -50), (-11, -53)), 9, 5.2, .02, 2); feathers(P((-12, -54), (-18, -47), (-19 + b0 * .5, -38), (-17 + b0, -27)), 10, 4.8, .04, 4)       # the boa, round her shoulders
    if sac > .02:
        R = 5 + 14 * sac; c = J((-7, 6))[0]; dr = T((0, 1)); c = (c[0] - .15 * R, c[1] + R * .62); f.sac = c + (R,); m2, nx, ny = f.orb(c[0], c[1], R * 1.12, R * .94, SAC, .06); f.flat(m2 & (np.hypot(X - c[0] + R * .45, (Y - c[1] + R * .34) * 1.3) < R * .20), SAC[4])
        for a in (-.6, .1, .8): f.stroke([(c[0] + R * .95 * math.sin(a), c[1] - R * .5), (c[0] + R * .75 * math.sin(a), c[1] + R * .1), (c[0] + R * .5 * math.sin(a), c[1] + R * .62)], SAC[1], .5, m2 & (np.hypot(X - c[0], Y - c[1]) > R * .45))
    f.form(J((12, 0), (0, 2.6), (-12, 2.4), (-20, 2.), (-20, 6), (-12, 10), (0, 11), (11, 8)), SKIN, 5, .02, .1); f.form(J((8, 5), (-4, 6), (-16, 5), (-14, 9), (-4, 10.4), (6, 9)), CREAM, 3, .05, line=SKIN[2])
    if j > .08:
        w = ring([*K((11, 2), (0, 1), (-11, 1), (-19, 0)), *J((-18, 3), (-8, 4), (2, 4))]); f.flat(w, MAW[0]); f.flat(w & ring(J((8, 1.6), (0, .2 - 2 * j), (-9, -.4 - 1.5 * j), (-16, 2), (-10, 6), (0, 6))), MAW[2]); f.stroke(J((3, 1), (-5, .6 - j), (-12, 1.6)), MAW[3], .7, w)
        f.stroke(J((8, 3.6), (-2, 3.4), (-12, 3), (-19.4, 2.4)), BOA[2], 1.)
    h = f.form(K((-21, -1), (-19, -7), (-11, -12), (0, -14), (10, -12), (16, -5), (16, 3), (10, 5), (0, 3), (-11, 3), (-19, 2.6)), SKIN, 8, .10, .14)
    f.stroke(K((-20.6, 1.6), (-11, 2.4), (0, 2.2), (11, 3.4), (14.4, .4)), BOA[1] if j > .08 else SKIN[0], .9); f.stroke(K((-20.6, .4), (-11, 1.2), (0, 1.), (9, 2)), BOA[2], .6)
    q = K((-18, -5.4))[0]; f.flat(np.hypot(X - q[0], Y - q[1]) < .8, SKIN[0]); q = K((-4.6, -2.4))[0]; f.flat(np.hypot(X - q[0], Y - q[1]) < 1., SKIN[0])
    # eyes on the roof of her head, painted lids, lashes
    for (ex, ey), z, lo in (((-10.6, -13), 6., -.04), ((2.6, -14.4), 7.2, .10)):
        q = K((ex, ey))[0]; f.orb(q[0], q[1], z, z * .96, SKIN, lo); w = np.hypot(X - q[0] + .8, Y - q[1]) < z - 1.7; f.flat(w, SKIN[0]); c, s = math.cos(r2), math.sin(r2); v = -(X - q[0]) * s + (Y - q[1]) * c; op = p['eyes']; lid = z * (1 - 1.9 * op) * .9
        e = w & (v > lid + p['brow'] * .3 * (X - q[0]) * (1 if ex > 0 else -1)); f.flat(w & ~e, FLANK[2]); f.flat(w & ~e & (v > lid - 1.3), FLANK[1])
        if op > .08: f.glow(np.where(e, .56 - .5 * np.hypot(X - q[0] + 1.6, Y - q[1] - .4) / z, 0), EYE); f.flat(e & (np.abs(X - q[0] + 1.6) < 1.1) & (np.abs(Y - q[1] - .3) < z * .42), SKIN[0])
        for a in (-1.9, -1.3, -.7) if ex > 0 else (-2.5, -1.9, -1.3): f.stroke([(q[0] + math.cos(a + r2) * z * .9, q[1] + math.sin(a + r2) * z * .9 + 1), (q[0] + math.cos(a + r2) * (z + 3.6) - .8, q[1] + math.sin(a + r2) * (z + 3.6))], SKIN[0], .7, np.ones((H, W), bool), 8)
    # the hand she lays on her heart
    arm(p['a1'], (9, -52), .08)
    for x, y, z in p['notes']: note(f, CX + x, GROUND + y, z)
    f.p = p; return f
def idle(i):                                                      # two notes to every breath, the second one worse; the foot keeps a time of its own
    t, b, l, l2, l3 = sway(i); s1 = max(0., math.sin(tau * 2 * t)); tap = max(0., math.sin(tau * 3 * t + .6)) if i else 0.; u = (i - 5) / 15.; nt = ((-42 - 9 * u + 3 * math.sin(tau * u * 1.5), -76 - 22 * u, 1.),) if 0 <= u < 1 else ()
    return figure(sq=1 + .014 * b, lean=-1.2 * l, head=(-1.2 * s1, -.8 * b - .8 * s1, .16 + .07 * s1 + .03 * l2), jaw=.30 + .34 * s1, sac=.5 + .10 * math.sin(tau * 2 * t + 2.4) - .10 * math.sin(2.4), a1=((17 + .6 * l, -45 - .6 * b), (4 + .6 * l2, -39 - .9 * l), .06 * l2), a2=((-26 - 1.2 * l2, -52 - 1.4 * b), (-40 - 1.4 * s1 - l2, -62 - 2.6 * s1 - 1.4 * l2), .14 * l3), f2=(-4, 0, -.22 * tap), boa=(2 * l3, 3 * l3), plume=1.6 * l3, eyes={14: .4, 15: .08, 16: .45}.get(i, .62 - .16 * s1), notes=nt)
def scream(f, x, y, k, n=3, wide=.75, a0=math.pi):                # out of tune: the rings of her voice come out broken
    an = np.arctan2(Y - y, X - x); d = np.hypot(X - x, Y - y); da = np.abs((an - a0 + math.pi) % tau - math.pi); hot = np.zeros((H, W))
    for q in range(n): r = 13 + 15 * q + 9 * k; z = d - r - 2.4 * np.sign(np.sin(an * 13 + q * 1.7)) * np.abs(np.sin(an * 13 + q * 1.7)) ** .6; hot = np.maximum(hot, np.where((np.abs(z) < 2.3 - .25 * q) & (da < wide + .05 * q), (1.05 - .2 * q) * (1.15 - np.abs(z) / 3) * (1.1 - .5 * da), 0))
    f.glow(np.clip(hot, 0, 1) * (~f.solid), SONG)
AT = steps(BASE, None, dict(lean=5, sq=.97, head=(1, 1, .02), jaw=.42, sac=.2, eyes=.4, a1=((18, -46), (3, -47), .1), a2=((-23, -46), (-32, -58), -.1), plume=-2, boa=(-2, -3)),
    dict(x=3, lean=10, sq=.93, wide=1.03, head=(2, 2, -.14), jaw=.1, sac=.8, eyes=.2, brow=.4, a1=((20, -48), (7, -52), .3), a2=((-20, -40), (-30, -50), -.2), plume=-4, boa=(-3, -6), f2=(-4, 0, -.2)),
    dict(x=6, lean=15, sq=.89, wide=1.05, head=(4, 3, -.24), jaw=.0, sac=1.25, eyes=.06, a1=((22, -50), (10, -58), .5), a2=((-16, -36), (-27, -44), -.2), plume=-5, boa=(-4, -8), f2=(-5, -3, -.3)),
    dict(x=-6, lean=-3, sq=1.09, wide=.96, head=(-3, -3, .42), jaw=.75, sac=.9, eyes=.5, brow=-.4, a1=((23, -60), (30, -76), .3), a2=((-26, -58), (-34, -76), .3), plume=5, boa=(4, 8), f1=(12, 0, .5), f2=(-18, -5, .3)),
    dict(x=-20, lean=-17, sq=.97, wide=1.03, head=(-8, 1, .06), jaw=1.12, sac=.22, eyes=1.1, brow=-.8, a1=((25, -66), (40, -80), .1), a2=((-20, -66), (-27, -86), .4), plume=11, boa=(9, 13), f1=(8, 0, .35), f2=(-27, 0, 0.)),
    dict(x=-22, lean=-20, sq=.94, head=(-9, 2, .02), jaw=1.18, sac=.16, a1=((26, -64), (42, -76), -.1), a2=((-21, -64), (-30, -83), .2), plume=8, boa=(6, 8), f1=(6, 0, .3)),
    dict(x=-13, lean=-9, sq=.96, head=(-4, 1, .1), jaw=.7, sac=.3, eyes=.7, brow=0., a1=((22, -52), (22, -52 - 12), .2), a2=((-25, -56), (-38, -68), .2), plume=-3, boa=(-1, -3), f1=(10, 0, 0.), f2=(-20, 0, 0.)),
    dict(x=-6, lean=-3, sq=.99, head=(-1, 0, .16), jaw=.35, sac=.42, eyes=.62, a1=((19, -46), (8, -46), .1), a2=((-26, -53), (-40, -63), 0.), plume=-2, boa=(-1, -2), f1=(14, 0, 0.), f2=(-10, -3, 0.)),
    dict(x=-2, lean=-1, sq=1., head=(0, 0, .16), jaw=.3, sac=.5, a1=((17, -45), (5, -40), .0), plume=1, boa=(0, 0), f1=(17, 0, 0.), f2=(-4, 0, 0.)))
def attack(i):
    f = idle(0) if i == 0 else figure(**{**AT[i], 'notes': ((-94, -88, 1.), (-74, -100, .9)) if i == 6 else ((-102, -96, 1.),) if i == 7 else ()})
    if i == 4: scream(f, CX - 32, GROUND - 82, -.4, 1, .6, -2.8)
    if i in (5, 6): scream(f, CX - 50, GROUND - 66, i - 5, 4, .72 if i == 5 else .6)
    if i == 5: f.glow(blast(CX - 98, GROUND - 66, 11, .9, 4, 2.1) * (~f.solid), SONG); sparks(f, [(CX - 104 + 9 * math.cos(k * 2.1), GROUND - 66 + 30 * math.sin(k * 1.3), 1.2) for k in range(8)], SONG)
    if i == 5: dust(f, CX - 36, GROUND - 1, 5, 12, .8, 2)
    if i == 7: scream(f, CX - 60, GROUND - 74, 3.2, 1, .5)
    return f
CT = steps(BASE, None, dict(lean=2, sq=.97, head=(0, 1, .08), jaw=.5, sac=.2, eyes=.5, a1=((19, -46), (9, -52), .3), a2=((-24, -48), (-34, -56), 0.), boa=(-1, -2)), dict(lean=3, sq=.95, head=(1, 0, .0), jaw=.0, sac=.8, eyes=.3, a1=((21, -48), (16, -60), .5), a2=((-22, -46), (-30, -58), .3), plume=-2),
    dict(lean=4, sq=1., head=(4, -6, .12), sac=1.25, a1=((24, -54), (32, -64), .4), a2=((-24, -52), (-38, -58), .2), eyes=.2, plume=2, boa=(-3, 5)), dict(lean=5, sq=1.05, wide=.97, head=(7, -13, .30), sac=1.72, a1=((27, -58), (41, -62), -.2), a2=((-22, -58), (-37, -74), .4), eyes=1.05, brow=.6, plume=5, boa=(-6, 9), f1=(16, 0, .3), f2=(-5, 0, .3)),
    dict(lean=6, sq=1.06, head=(8, -15, .36), sac=1.95, a1=((27, -60), (42, -68), .1), a2=((-22, -60), (-36, -78), .2), plume=3), dict(sac=1.86, head=(8, -14, .33), a1=((27, -58), (42, -63), -.1), a2=((-22, -58), (-37, -74), .4), plume=1), dict(sac=2.0, head=(8, -15, .37), a1=((27, -60), (42, -69), .1), a2=((-22, -60), (-36, -78), .2), plume=3), dict(sac=1.8, head=(7, -13, .30), a1=((26, -57), (40, -62), -.1), plume=2),
    dict(lean=2, sq=1., wide=1., head=(3, -5, .24), sac=1.2, jaw=.2, a1=((22, -52), (28, -54), 0.), a2=((-25, -54), (-39, -66), .2), eyes=.8, brow=.2, plume=-2, boa=(2, -4), f1=(17, 0, 0.), f2=(-4, 0, 0.)), dict(lean=0, head=(1, -1, .2), sac=.8, jaw=.3, a1=((18, -46), (9, -43), 0.), a2=((-26, -52), (-40, -62), 0.), eyes=.6, brow=0., plume=-1, boa=(1, -1)), None)
def cast(i):
    if i in (0, 11): return idle(0)
    q = i - 4; f = figure(**{**CT[i], 'notes': tuple((-34 + 58 * math.cos(tau * (k / 4 + i * .06)), -62 + 34 * math.sin(tau * (k / 4 + i * .06)), 1.) for k in range(4)) if 0 <= q <= 4 else ()})
    if 0 <= q <= 4:
        c = f.sac; d = np.hypot((X - c[0]) / 1.12, (Y - c[1]) / .94) - c[2]; an = np.arctan2(Y - c[1], X - c[0]); L = 5 + 3 * (i % 2); f.glow(np.where((d > 4) & (d < 4 + L * (1 + .5 * np.sign(np.sin(an * 5)))) & (np.abs(np.sin(an * 10)) < .14 + .5 / np.maximum(4, d)), (.7, .95, .8, .95, .55)[q] * (1.1 - (d - 4) / 18), 0) * (~f.solid), SONG)
    return f
HT = steps(BASE, dict(x=6, lean=13, sq=.97, head=(5, -2, .55), jaw=.9, sac=.1, eyes=.1, brow=1., a1=((26, -58), (36, -72), .3), a2=((-20, -64), (-31, -78), .5), plume=-7, boa=(-9, -6), f1=(20, 0, 0.), f2=(-2, -9, .5)), dict(x=11, lean=17, head=(7, -1, .7), jaw=1.1, sac=.06, a1=((27, -62), (35, -78), .5), a2=((-17, -66), (-25, -83), .5), plume=-4, boa=(-12, 2), f1=(24, 0, .3), f2=(2, -13, .7)), dict(x=9, lean=9, sq=.96, head=(4, 1, .3), jaw=.6, sac=.2, eyes=.4, a1=((23, -52), (28, -62), .2), a2=((-22, -56), (-33, -68), .2), plume=4, boa=(2, 8), f1=(24, 0, 0.), f2=(2, -4, .2)),
    dict(x=6, lean=3, sq=.95, head=(1, 1, .06), jaw=.2, sac=.3, eyes=.5, brow=.9, a1=((20, -47), (12, -48), .1), a2=((-24, -52), (-36, -60), 0.), plume=3, boa=(3, 1), f1=(22, 0, 0.), f2=(0, 0, 0.)), dict(x=3, lean=1, sq=.99, head=(0, 0, .1), sac=.42, brow=.6, a1=((18, -46), (7, -42), 0.), plume=-1, boa=(-1, -2), f1=(19, -2, 0.), f2=(-3, 0, 0.)), dict(x=1, brow=.2, lean=0, sq=1., head=(0, 0, .15), jaw=.3, sac=.48, eyes=.6, f1=(17, 0, 0.), f2=(-4, 0, 0.), a1=BASE['a1'], a2=((-25, -52), (-39, -61), 0.), plume=0, boa=(0, 0)), None)
def hurt(i): return idle(0) if i == 6 else figure(**HT[i])
DT = steps(BASE, dict(HT[0]), dict(HT[1]), dict(x=8, lean=6, sq=1., head=(3, -1, .3), jaw=.9, sac=.2, eyes=.9, brow=-1., a1=((22, -60), (6, -80), .4), a2=((-24, -56), (-36, -66), .3), plume=3, boa=(3, 6), f1=(22, 0, 0.), f2=(0, 0, 0.)),       # the back of the hand to the forehead, and her last note
    dict(x=8, lean=10, head=(5, -2, .5), jaw=1.1, sac=.6, eyes=.3, a1=((22, -64), (4, -88), .4), a2=((-25, -58), (-39, -70), .3), plume=1, notes=((-40, -98, 1.),)), dict(x=9, lean=8, rot=.3, drop=(2, 1), head=(4, -1, .5), jaw=.8, sac=.3, eyes=.15, f2=(-1, -7, .4), notes=((-46, -106, 1.),), boa=(-3, 3), plume=-3),
    dict(x=10, lean=5, rot=.85, drop=(5, 8), head=(3, 0, .3), a2=((-22, -62), (-30, -78), .3), f1=(20, -3, .4), f2=(-5, -20, .8), plume=-7, boa=(-8, -4), sac=.1, notes=()), dict(x=10, lean=0, rot=1.35, drop=(6, 19), head=(2, 1, .16), jaw=.6, eyes=.05, f1=(8, -21, 1.1), f2=(-10, -34, 1.3), a2=((-16, -66), (-18, -84), .2), plume=-3), dict(rot=1.52, drop=(5, 24), sq=.94, head=(2, 3, .1), jaw=.4, f1=(4, -15, .9), f2=(-10, -22, 1.), a1=((20, -58), (10, -78), .2), a2=((-24, -56), (-32, -66), .2), plume=0, boa=(-10, -5)),
    dict(drop=(5, 24), f1=(3, -8, .6), f2=(-13, -10, .6), jaw=.3, a2=((-26, -52), (-36, -56), 0.), sac=.05), dict(f1=(1, -1, 0.), f2=(-15, -1, 0.), a2=((-20, -58), (-24, -74), 0.)), dict(a2=((-13, -72), (-3, -90), 0.)))
def death(i):
    f = figure(**DT[min(i, len(DT) - 1)])
    if i in (8, 9): dust(f, CX + 34, GROUND - 1, 8, 26, 1. if i == 8 else .6, 4)
    f.gone = {11: .10, 12: .27, 13: .47, 14: .68, 15: .90, 16: 9}.get(i, 0); return f
CLIPS = dict(idle=(idle, 24), attack=(attack, 10), cast=(cast, 12), hurt=(hurt, 7), death=(death, 17)); STRIKES = dict(attack=[5]); VOICE, LIGHT, BITS = 'siren', SONG, SKIN
