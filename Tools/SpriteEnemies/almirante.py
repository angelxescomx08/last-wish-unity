"""El Almirante Ahogado: he went down with the whole fleet and did not notice. He wants YOU: there are vacancies below."""
import kit; CANVAS = (506, 268, 282, 242); kit.canvas(*CANVAS)
from kit import *
COAT = ramp('2e2a44', '6a6480', 'b0a596', 'e6d6b4', 'fffae4'); SAIL = ramp('260c1a', '5a2028', '99402e', 'cd6e3e', 'f2a866'); SKIN = ramp('0b2234', '20586a', '479694', '8ed2ba', 'dcf8da'); GOLD = ramp('48220e', '9e5e1a', 'e0a430', 'ffe07a', 'fffbd8')
CORAL = ramp('4a0c34', '9e2250', 'e64e6c', 'ff9c96'); HULL = ramp('0a1226', '1b3150', '34607c', '7aaab0'); SEA = ramp('0a1a3a', '11466e', '2284a2', '6cd0ca', 'ecfff6'); STEEL = ramp('26304c', '6c82a0', 'b6ccd8', 'f4fdfc'); GHOST = ramp('0e4a3c', '1fa070', '7cf0a0', 'e6ffcc', 'ffffff')
PALETTE = COAT + SAIL + SKIN + GOLD + CORAL + HULL + SEA + STEEL
#  y: how far he comes out of the water (below 0 he goes down). e, w: elbow and wrist of the arm that recruits, pa: where it points, hand: 0 the finger, 1 a fist, 2 open; e2, w2: the arm of the sabre, sa: its angle, sc: how curved it looks
#  tel: how far the telescope is out; can: how far each of the five guns runs out; bil: 0 the mainsail hangs from his shoulders, 1 it is set and full; crew: the three recruits (up, hand to the cap); hat: moves of the boat he wears
BASE = dict(x=0., y=0., lean=0., sq=1., wide=1., head=(0., 0., 0.), hat=(0., 0., 0.), tel=.45, eye=.85, brow=.4, jaw=.05, e=(-56., -73.), w=(-78., -82.), pa=3.16, hand=0, e2=(56., -66.), w2=(62., -46.), sa=-1.30, sab=1, can=(0., 0., 0., 0., 0.), bil=0., hem=0., beard=0., crew=((1., 1.), (1., 0.), (1., 1.)), sea=1., t=0., arm=1, front=0, hatoff=None, glint=-1., pre=None)
GUNS = ((-37, -71, 5.4), (-41, -53, 5.8), (-38, -35, 5.6), (-9, -64, 6.), (-10, -44, 6.2))
def sabre(f, h, a, glint=-1.):                                     # full dress: longer than the regulations and a good deal greener
    c, s = math.cos(a), math.sin(a); Q = lambda *L: [(h[0] + u * c - v * s, h[1] + u * s + v * c) + tuple(z) for u, v, *z in L]
    m = f.form(Q((4, -3.2), (24, -5.2), (46, -4.6), (66, -.6), (84, 8, 1), (66, 6.2), (46, 2.6), (24, 1.4), (4, 3)), STEEL, 3, .12); u = (X - h[0]) * c + (Y - h[1]) * s; f.stroke(Q((8, -.2), (26, -2.2), (46, -1.), (66, 3.)), STEEL[1], .55, m); f.stroke(Q((8, -2.2), (26, -4.2), (46, -3.6), (66, .4), (80, 6)), STEEL[3], .6, m)
    f.ink(m & (u > 14) & (noise(X * .3, Y * .3, 5) > .70), SKIN, .62)
    if glint >= 0: f.flat(m & (np.abs(u - 8 - 74 * glint) < 3), STEEL[3])
    f.limb(Q((-9, .4), (4, 0)), (2.3, 2.3), COAT, -.1, n=10); [f.stroke(Q((k, -2.2), (k + 1.2, 2.2)), GOLD[2], .5) for k in (-6, -3, 0)]
    f.form(Q((3, -7), (6, -5), (6.4, 4), (3, 9), (-6, 9.4), (-10, 5), (-9, 2), (-5, 5.6), (1, 5), (3, 1)), GOLD, 3, .10); q = Q((-10.6, 0))[0]; f.orb(q[0], q[1], 3., 3., GOLD, .12)
    return Q((84, 8))[0]
def figure(**kw):
    p = dict(BASE); p.update(kw); f = Fig(); at = bend(p['x'], p['y'], p['lean'], p['sq'], p['wide'], tall=100, dip=.05); P = lambda *L: [at(q) for q in L]; t = p['t']; hm = p['hem']; bil = p['bil']
    if p['pre']: p['pre'](f)
    wv = lambda k, a=1.: a * math.sin(tau * (t + k)); ox = CX + p['x']
    # --- the mainsail: at rest it is his cloak
    C0 = [(-18, -92), (10, -100), (38, -94), (62, -82), (77 + hm * .2, -58), (89 + hm * .6, -32), (101 + hm, -4, 1), (52 + hm * .8, 2), (20, 2), (-20, 2), (-40, 2), (-30, -50)]
    C1 = [(-66, -158, 1), (4, -164), (76, -166, 1), (72, -140), (70, -112), (76, -86), (88, -58, 1), (50, -68), (4, -70), (-42, -62), (-86, -52, 1), (-82, -108)]; C = mix([q[:2] for q in C0], [q[:2] for q in C1], bil); C = [q + ((1,) if len((C1 if bil > .5 else C0)[k]) > 2 else ()) for k, q in enumerate(C)]
    if bil > .12:                                                  # its mast comes up out of the sea behind him
        a, b = P((14, 0), (8 + 2 * bil, -100 - 74 * bil)); f.limb([a, ((a[0] + b[0]) / 2, (a[1] + b[1]) / 2), b], (4.4, 3.6, 2.6), SAIL, -.30, lambda q, d: .08 * np.sin(q * 60), n=60); f.orb(b[0], b[1] - 2, 3, 3, GOLD, .1)
        z = 6 * math.sin(tau * t * 2); f.form([(b[0], b[1] - 1), (b[0] - 14, b[1] - 2 + z * .3), (b[0] - 30, b[1] + 1 - z * .4, 1), (b[0] - 15, b[1] + 5 + z * .3), (b[0], b[1] + 7)], CORAL, 2, .06)
    S = P(*C); m = f.form(S, SAIL, 15, .02, .08, 2); x0, x1 = min(q[0] for q in S), max(q[0] for q in S); y0, y1 = min(q[1] for q in S), max(q[1] for q in S)
    u = (X - x0) / max(1, x1 - x0); f.ink(m, SAIL, relief(m, 15) + .02 + .13 * np.sin((X - ox) * (.30 - .20 * bil) + (Y - GROUND) * .035 * (1 - bil) + hm * .12) - .10 * (1 - bil) * ((X - ox) < 34) + .06 * bil + .07 * (noise(X * .3, Y * .3, 8) - .5))
    e_ = m & ~np.roll(m, -2, 1) | m & ~np.roll(m, 2, 1) | m & ~np.roll(m, -2, 0) | m & ~np.roll(m, 2, 0); f.flat(e_ & (np.sin((X + Y) * 1.3) > -.2), GOLD[2]); f.flat(e_ & ~(np.sin((X + Y) * 1.3) > -.2), GOLD[1])      # bolt rope
    if bil < .5:
        for a, b, c in ((-78, -52, -20), (-60, -34, -8)): f.stroke(P((36, a), (64, (a + b) / 2 + 2), (88 + hm * .5, b)), SAIL[0], .6, m, 110)
        L = P((74, -42), (84, -38), (88, -24), (76, -27)); f.slab(L, COAT, .62, .2, .2); [f.stroke([((L[k][0] * (1 - w_) + L[(k + 1) % 4][0] * w_) - 1.4, (L[k][1] * (1 - w_) + L[(k + 1) % 4][1] * w_) - 1), ((L[k][0] * (1 - w_) + L[(k + 1) % 4][0] * w_) + 1.4, (L[k][1] * (1 - w_) + L[(k + 1) % 4][1] * w_) + 1)], GOLD[2], .5) for k in range(4) for w_ in (.25, .75)]
        for a, b in ((68, -15), (80, -14), (92, -15)): q = at((a + hm * .5, b)); f.limb([q, (q[0] + wv(.1, .6), q[1] + 4), (q[0] + wv(.2, 1.4), q[1] + 8)], (.9, .8, .6), COAT, .0, n=10)
        q = at((58 + hm, -8)); f.flat(m & (Y > q[1] - 5 + 5 * noise(X * .2, X * 0, 4)), SAIL[0])
    else:
        for w_ in (.25, .5, .75): f.stroke([(x0 + (x1 - x0) * w_, y0), (x0 + (x1 - x0) * w_ + 3, (y0 + y1) / 2), (x0 + (x1 - x0) * w_, y1)], SAIL[1], .6, m)
        for w_ in (.30, .62):
            for k in range(9): q = (x0 + (x1 - x0) * (.1 + .1 * k), y0 + (y1 - y0) * w_ + 3 * math.sin(k * .8)); f.stroke([q, (q[0] + 1.4, q[1] + 5)], COAT[3], .6, m)
        L = P((36, -146), (56, -148), (58, -130), (38, -128)); f.slab(L, COAT, .66, .2, .2)
        a, b = P((C[0][0] - 9, C[0][1] - 1), (C[2][0] + 9, C[2][1] - 1)); f.limb([a, ((a[0] + b[0]) / 2, (a[1] + b[1]) / 2 - 2), b], (2.2, 3.4, 2.2), SAIL, -.28, n=60); [f.stroke([(a[0] + (b[0] - a[0]) * k / 10, a[1] + (b[1] - a[1]) * k / 10 - 4), (a[0] + (b[0] - a[0]) * k / 10 + 1, a[1] + (b[1] - a[1]) * k / 10 + 3)], GOLD[2], .8) for k in range(1, 10)]
    f.sail = m
    # --- the swell behind him
    def waves(y, h, x0_, x1_, ph, lo, k=1.):
        n = 13; L = [(CX + x0_ + (x1_ - x0_) * j / n, GROUND + y - (h * (.55 + .45 * math.sin(tau * (t + ph) + j * 2.1)) + 2.4 * math.sin(j * 1.7 - tau * t)) * min(1, 2.6 * math.sin(math.pi * min(1, max(0, j / n))) + .06) * k) for j in range(n + 1)]
        q = f.form([(L[0][0] - 3, GROUND + 1.5, 1)] + L + [(L[-1][0] + 3, GROUND + 1.5, 1)], SEA, 7, lo, add=-.20 + .13 * np.sin((X - CX) * .22 + Y * .75 + tau * t)); c = np.zeros((H, W), bool); c |= q & ~np.roll(q, 1, 0); c |= np.roll(c, 1, 0) & q & (noise(X * .4, Y * 0 + t * 0, 7 + int(ph * 10)) > .45); f.flat(c, SEA[4]); f.flat(q & np.roll(q & ~np.roll(q, 1, 0), 4, 0) & (noise(X * .3, Y * 0, 3 + int(ph * 10)) > .62), SEA[3]); f.norim |= q; return q
    if p['sea'] > 0: waves(-6, 9 * p['sea'], -92, 96, .3, -.22)
    # --- the arm that recruits
    def farm():
        if not p['arm']: return
        a0, a, b = at((-26, -82)), at(p['e']), at(p['w']); d = math.atan2(b[1] - a[1], b[0] - a[0]); f.limb([a0, ((a0[0] + a[0]) / 2, (a0[1] + a[1]) / 2 + 2), a, ((a[0] + b[0]) / 2, (a[1] + b[1]) / 2 + 1), b], (12, 12.4, 10.6, 9., 7.), COAT, -.02, lambda q, d_: .10 * np.sin(q * 26 + d_ * 3) * (q > .25), n=54)
        c, s = math.cos(d), math.sin(d); B = lambda *L: [(b[0] + u * c - v * s, b[1] + u * s + v * c) + tuple(z) for u, v, *z in L]
        f.form(B((-9, -8.4), (0, -8.8), (3, -9.6), (3, 9.6), (0, 9.4), (-9, 8)), SAIL, 5, .08); [f.stroke(B((k, -8.6), (k + 1, 0), (k, 8.8)), GOLD[2 if k < 0 else 3], .8) for k in (-8, 1.6)]; [f.orb(*B((-3.6, v))[0], 1.5, 1.5, GOLD, .14) for v in (-4, 3.4)]
        f.form(B((2, -6), (6, -6.4), (6, 6.6), (2, 6.4)), COAT, 2, .16); a = p['pa']; c, s = math.cos(a), math.sin(a); g = B((6, 0))[0]; G = lambda *L: [(g[0] + u * c + v * s, g[1] + u * s - v * c) + tuple(z) for u, v, *z in L]          # v up is the thumb
        if p['hand'] == 0:
            f.form(G((-2, -5.4), (5, -6.4), (10, -4.4), (11, 0), (10, 5), (3, 6.4), (-2, 5)), SKIN, 5, .06); f.limb(G((6, 3.6), (14, 4.2), (23, 3.8)), (3.1, 2.7, 1.9), SKIN, .14, n=26); f.stroke(G((14, 6), (14.4, 2.6)), SKIN[1], .5); q = G((22.6, 4.4))[0]; f.flat(np.hypot(X - q[0], Y - q[1]) < 1.2, SKIN[4])
            for k, v in enumerate((.4, -2.6, -5.2)): f.limb(G((7, v), (12.4 - k * .6, v), (9.6 - k * .6, v - .8)), (1.9, 1.9, 1.4), SKIN, .04 - .05 * k, n=14)
            f.limb(G((1, 5), (6, 9), (11, 8.4)), (2.3, 2.1, 1.5), SKIN, .16, n=16)
        elif p['hand'] == 1:
            f.form(G((-2, -6), (6, -7), (11, -4), (11.6, 2), (8, 6.4), (-2, 6)), SKIN, 5, .06); [f.stroke(G((6, v), (11.4, v)), SKIN[0], .6) for v in (-3.6, -.4, 2.8)]; f.limb(G((1, 5), (7, 5.4), (10, 2.6)), (2.3, 2.2, 1.6), SKIN, .16, n=14)
        else:
            f.form(G((-2, -5.6), (6, -6.6), (9, 0), (7, 6), (-2, 5.4)), SKIN, 5, .06); [f.limb(G((6, v), (12, v * 1.25), (l, v * 1.5)), (2., 1.9, 1.3), SKIN, .04 + .03 * v, n=16) for v, l in ((-5, 15), (-1.8, 18), (1.6, 18.4), (4.8, 17))]; f.limb(G((0, 5), (4, 10), (9, 12.6)), (2.3, 2.1, 1.4), SKIN, .16, n=14)
    if not p['front']: farm()
    if p['sab'] == 2: sabre(f, at(p['w2']), p['sa'], p['glint'])
    # --- the great coat, white once
    b = f.form(P((-14, -94), (-31, -89), (-42, -74), (-48, -54), (-47, -34), (-53, -14), (-58, 4, 1), (62, 4, 1), (55, -16), (47, -36), (45, -56), (40, -76), (29, -90), (10, -96)), COAT, 20, .02, .08)
    f.stroke(P((36, -78), (30, -58), (33, -34)), COAT[1], .7, b); f.stroke(P((43, -70), (40, -52), (41, -34)), COAT[2], .6, b); f.stroke(P((14, -26), (19, -12), (22, 2)), COAT[1], .8, b); f.stroke(P((32, -28), (39, -14), (44, 2)), COAT[1], .8, b); f.stroke(P((34, -28), (41, -14), (46, 2)), COAT[4], .5, b)
    # plastron, with its gold lace
    pl = P((-33, -87), (-16, -92), (2, -90), (7, -76), (5, -52), (0, -28), (-30, -27), (-46, -32), (-47, -54), (-42, -74)); m = ring(pl) & b; f.part(m, SAIL, relief(b, 20) + .02 + .07 * (noise(X * .3, Y * .3, 8) - .5)); g = grow(grow(m)) & ~m & b; f.flat(g, GOLD[2]); f.flat(g & (np.sin((X - Y) * 1.6) > .3), GOLD[3])
    for v0 in (-71, -53, -35):                                     # frogging from port to port
        f.stroke(P((-37, v0 + 1), (-24, v0 + 5), (-9, v0 + 8)), GOLD[1], 1.3, m); f.stroke(P((-37, v0), (-24, v0 + 4), (-9, v0 + 7)), GOLD[3], .7, m)
    # skirts turned back: tan lining, and the sea climbing up the cloth
    f.form(P((-28, -26), (-10, -26), (-4, -14), (-2, 4, 1), (-34, 4, 1), (-34, -10)), SAIL, 5, -.12); f.stroke(P((-10, -26), (-4, -14), (-2, 4)), GOLD[2], .9); f.stroke(P((-28, -26), (-34, -10), (-34, 4)), GOLD[2], .9)
    zz = at((0, -20))[1]; soak = b & (Y > zz + 9 * noise(X * .16, X * 0, 5) - 2); f.ink(soak, SKIN, .34 + .30 * (relief(b, 20) - .4) + .10 * np.sin(X * .5) - .010 * (Y - zz))
    f.limb(P((-49, -29), (-30, -24.6), (0, -23.4), (28, -26), (48, -32)), (3., 3.2, 3.2, 3.2, 3.), GOLD, -.02, lambda q, d: .30 * (np.sin(q * 120 + d * 2.4) > 0) - .15, n=70)                                          # he uses an anchor cable for a belt
    q = at((14, -24)); f.orb(q[0], q[1], 5.4, 4.8, GOLD, .04); f.limb([(q[0] + 1, q[1] + 2), (q[0] + 3 + hm * .2, q[1] + 9), (q[0] + 2 + hm * .5, q[1] + 16)], (2.4, 2.2, 2.8), GOLD, -.06, lambda q_, d: .26 * (np.sin(q_ * 30 + d * 2) > 0) - .13, n=20)
    # decorations: what the sea has pinned on him
    for u, v, k in ((16, -70, 0), (27, -68, 1), (20, -55, 2)):
        q = at((u, v)); f.slab([(q[0] - 2.4, q[1] - 6), (q[0] + 2.4, q[1] - 6), (q[0] + 1.8, q[1] - 1), (q[0] - 1.8, q[1] - 1)], (CORAL, SKIN, SAIL)[k], .66, .3)
        if k == 0: f.form([(q[0] + (4.6 if n % 2 == 0 else 2.) * math.cos(n * tau / 10 - tau / 4 + .2), q[1] + 3 + (4.6 if n % 2 == 0 else 2.) * math.sin(n * tau / 10 - tau / 4 + .2)) for n in range(10)], CORAL, 3, .22, soft=False)
        elif k == 1: f.orb(q[0], q[1] + 2.6, 3.4, 3.4, GOLD, .10); f.flat(np.hypot(X - q[0], Y - q[1] - 2.6) < 1.2, SEA[2])
        else: f.form([(q[0] - 4, q[1] + 1), (q[0], q[1] - 1), (q[0] + 4, q[1] + 1), (q[0] + 2, q[1] + 6), (q[0] - 2, q[1] + 6)], COAT, 2, .16); [f.stroke([(q[0] + d, q[1] + 1), (q[0] + d * .4, q[1] + 5.4)], SAIL[2], .45) for d in (-2.4, 0, 2.4)]
    # --- the buttons of the double-breasted coat. They are loaded
    f.muz = []
    for k in (3, 4, 0, 1, 2):
        u, v, r = GUNS[k]; q = at((u, v)); g = p['can'][k]; L = 3.6 + 23 * g; d = 3.06 - .05 * (k - 1); c, s = math.cos(d), math.sin(d); e_ = (q[0] + c * L, q[1] - s * L * .5 + .06 * L); sx = .92 - .42 * min(1, max(0, g))
        f.orb(q[0], q[1], (r + 2.6) * .95, r + 2.6, GOLD, -.10); f.orb(q[0] - .4, q[1], (r + .8) * .95, r + .8, GOLD, -.34)
        f.limb([q, ((q[0] + e_[0]) / 2, (q[1] + e_[1]) / 2), e_], (r * .94, r * .86, r * .84), GOLD, .04, n=24)
        if g > .3: z = ((q[0] * .5 + e_[0] * .5), (q[1] * .5 + e_[1] * .5)); f.stroke([(z[0], z[1] - r), (z[0] - 1, z[1]), (z[0], z[1] + r)], GOLD[1], .8)
        f.orb(e_[0] - .4, e_[1], (r + .5) * sx, r + .5, GOLD, .12); f.flat(((X - e_[0] + 1.) / ((r - 1.7) * sx)) ** 2 + ((Y - e_[1]) / (r - 1.7)) ** 2 < 1, HULL[0]); f.muz.append((k, e_[0], e_[1]))
    f.muz = [z[1:] for z in sorted(f.muz)]
    # --- the head, that keeps its own shape
    h0 = at((-10 + p['head'][0], -106.6 + p['head'][1])); hr = p['head'][2] + .009 * p['lean']; c, s = math.cos(hr), math.sin(hr); Q = lambda *L: [(h0[0] + (q[0] * c - q[1] * s) * 1.12, min(GROUND + 1, h0[1] + (q[0] * s + q[1] * c) * 1.12)) + tuple(q[2:]) for q in L]; j = 7 * p['jaw']; bd = p['beard']
    f.form(P((-32, -88), (-22, -97), (-4, -100), (14, -97), (24, -89), (14, -84), (-6, -83), (-22, -84)), COAT, 4, .06); f.stroke(P((-30, -88.6), (-20, -95.6), (-3, -98), (13, -95.4), (22, -89)), GOLD[2], .9)
    f.form(Q((-12, -17), (-15, -6), (-17, 3), (-18, 9 + j * .6), (-13, 16 + j), (-3, 18 + j), (8, 15 + j * .6), (15, 6), (16, -5), (13, -17)), SKIN, 9, .04, .10)
    f.stroke(Q((4, 2), (7, 8), (4, 14)), SKIN[1], .7); f.stroke(Q((8, -2), (12, 3), (10, 9)), SKIN[1], .6); f.form(Q((12, -6), (17, -9), (19, -3), (17, 4), (13, 5)), SKIN, 3, .08); q = Q((17, 5.4))[0]; f.flat(np.abs(np.hypot(X - q[0], Y - q[1]) - 2.2) < .7, GOLD[3])
    # mouth, and the coral that has taken the place of his beard
    m = ring(Q((-16.6, 8), (-9, 7), (-1, 9), (-2, 11 + j), (-9, 12 + j * 1.3), (-16, 10.6 + j))); f.flat(m, SKIN[0]); f.teeth(Q((-15.6, 7.8))[0], Q((-3, 8.4))[0], 5, 2.4, COAT, .95, .8)
    def coral(o, a, L, w, k, lo):
        o = (o[0], o[1]); a += bd * .10 * (1 + .2 * k); e_ = (o[0] + math.cos(a) * L, o[1] + math.sin(a) * L); m_ = ((o[0] + e_[0]) / 2 + math.sin(a) * 1.6 * (1 if k % 2 else -1), (o[1] + e_[1]) / 2 - math.cos(a) * 1.6 * (1 if k % 2 else -1)); f.limb([o, m_, e_], (w, w * .82, w * .74), CORAL, lo, n=22)
        for q_, da, l in ((.42, .8 if k % 2 else -.8, .46), (.72, -.75 if k % 2 else .75, .40)): z = (o[0] + (e_[0] - o[0]) * q_, o[1] + (e_[1] - o[1]) * q_); f.limb([z, (z[0] + math.cos(a + da) * L * l, z[1] + math.sin(a + da) * L * l)], (w * .66, w * .62), CORAL, lo + .05, n=12, line=CORAL[0])
        f.flat((np.hypot(X - e_[0], Y - e_[1]) < w * .5), CORAL[3])
    J = [(-16, 13, 2.75, 12), (12, 11, .45, 11), (-12.5, 16, 2.25, 17), (8, 14, .95, 14), (-7.5, 17.5, 1.9, 20), (3.5, 16.5, 1.25, 18), (-2, 18, 1.55, 22)]
    for k, (u, v, a, L) in enumerate(J): coral(Q((u, v + j))[0], a + hr, L, 2.6, k, -.06 + .02 * k)
    f.form(Q((-18, 11 + j), (-14, 13 + j), (-7, 14.6 + j), (1, 14 + j), (9, 10 + j * .8), (14, 4 + j * .4), (15, 9 + j * .5), (9, 16 + j), (-2, 20 + j), (-12, 18.6 + j), (-17.6, 15 + j)), CORAL, 3, .10, .5, 3)
    [f.flat(np.hypot(X - q[0], Y - q[1]) < .8, CORAL[3]) for q in Q((-14, 15.4 + j), (-9, 17 + j), (-3, 17.6 + j), (3, 16.4 + j), (8, 13.6 + j), (12, 9.4 + j))]
    # eyes: one looks, the other one measures
    fl = f.eye; q = Q((1.6, -4.6))[0]; f.flat((np.hypot((X - q[0]) / 6., (Y - q[1]) / 5.) < 1), SKIN[0])
    if p['eye'] > .1: f.eye(q[0] - .4, q[1] + .3, 4.6, 4.2, GHOST, p['eye'], -.30 - .25 * p['brow'] + hr * .7, SKIN[0], look=(-1.4, .2)); f.flat((np.abs(X - q[0] + 1.8) < .8) & (np.abs(Y - q[1] - .3) < 1.5 * p['eye']), SKIN[0])
    else: f.stroke([(q[0] - 4, q[1] + .6), (q[0] + 4, q[1] + .6)], SKIN[3], .8)
    f.form(Q((-16, -2), (-21, 1), (-23.6, 5), (-20.6, 8), (-14, 7.4), (-9.4, 5), (-9, -1)), SKIN, 5, .12); f.flat(np.hypot(X - Q((-21, 3))[0][0], Y - Q((-21, 3))[0][1]) < 1.3, SKIN[4]); f.stroke(Q((-16, 6.6), (-13, 5.6), (-13.4, 3)), SKIN[1], .6)
    bw = 2.6 * p['brow']; f.form(Q((-7, -5.6 + bw), (-1, -9.6 + bw * .5), (8, -12 - bw * .3), (12, -9.6 - bw * .3), (4, -7.4 + bw * .3), (-5.6, -2.6 + bw)), COAT, 2, .12)
    # the telescope: it has been so long at that eye that it has stayed there
    tl = p['tel']; a = math.pi - .02 + hr; c2, s2 = math.cos(a), math.sin(a); T = lambda *L: [(Q((-8, -5.4))[0][0] + u * c2 + v * s2, Q((-8, -5.4))[0][1] + u * s2 - v * c2) + tuple(z) for u, v, *z in L]
    f.orb(*T((1, 0))[0], 4., 5.6, GOLD, -.2); r0, r1, r2 = 7, 10 + 15 * tl, 16 + 33 * tl
    f.limb(T((0, 0), (r0, 0)), (4.6, 4.6), GOLD, .02, n=12); f.limb(T((r0 - 1, 0), (r1, 0)), (3.7, 3.7), SAIL, .06, n=20); f.limb(T((r1, 0), (r2, 0)), (4.7, 5.4), GOLD, .06, n=24)
    for u, w_ in ((r0, 5), (r1, 5.2), (r2 - 1, 6.2)): f.limb(T((u, -w_), (u, w_)), (1.2, 1.2), GOLD, .16, n=12)
    q = T((r2 + .8, 0))[0]; e_ = ((X - q[0]) / 2.4) ** 2 + ((Y - q[1]) / 5.4) ** 2 < 1; f.flat(e_, SKIN[0]); f.glow(np.where(e_, .5 + .5 * p['eye'], 0) * (1.15 - np.hypot(X - q[0] + .6, Y - q[1] + 1) * .12), GHOST); f.lens = q
    # --- the hat: it was the last lifeboat
    def boat(o, r, weed=1):
        cc, ss = math.cos(r), math.sin(r); R = lambda *L: [(o[0] + u * cc - v * ss, o[1] + u * ss + v * cc) + tuple(z) for u, v, *z in L]
        for u, l, k in ((34, 15, 0), (29, 10, 1), (39, 9, 1)) * weed:
            q = R((u, -2))[0]; f.limb([q, (q[0] + wv(.1 * k + u * .02, 1.4), q[1] + l * .5), (q[0] + wv(.3 + .1 * k, 2.6) - bd * .5, q[1] + l)], (1.9, 2., .7), SKIN, -.14 + .10 * k, n=16)
        f.form(R((35, -15), (43, -21, 1), (53, -22.6, 1), (50, -11), (45, -3, 1), (39, -6)), SAIL, 3, .06); [f.stroke(R(a_, b_), GOLD[2], .9) for a_, b_ in (((41, -11), (50, -12)), ((42, -16.4), (51, -18)))]            # the rudder: a plume
        m = f.form(R((-50, -7, 1), (-37, -1.8), (-18, 1), (8, 1.4), (30, -.6), (45, -5, 1), (43, -15), (31, -22), (8, -25.4), (-16, -23), (-36, -16)), HULL, 11, .06, .12)
        w_ = (X - o[0]) * cc + (Y - o[1]) * ss; z_ = (-(X - o[0]) * ss + (Y - o[1]) * cc)
        for k in (.36, .66): f.stroke(R((-47 + 6 * k, -7 - 4 * k), (-37, -1.8 - 14.2 * k), (-18, 1 - 24 * k), (8, 1.4 - 26.8 * k), (30, -.6 - 21.4 * k), (44, -5 - 10 * k)), HULL[0], .8, m, 110); f.stroke(R((-47 + 6 * k, -5.6 - 4 * k), (-37, -.4 - 14.2 * k), (-18, 2.4 - 24 * k), (8, 2.8 - 26.8 * k), (30, .8 - 21.4 * k), (44, -3.4 - 10 * k)), HULL[3], .6, m, 110)
        f.limb(R((-51, -8), (-37, -2.8), (-18, 0), (8, .4), (30, -1.6), (47, -6)), (1.5, 2.1, 2.3, 2.3, 2.2, 1.7), COAT, .12, n=60)
        f.limb(R((-49, -10), (-36, -17), (-16, -24.4), (8, -26.8), (31, -23.4), (43, -16)), (1.5, 1.9, 2.1, 2.1, 2., 1.6), SAIL, .04, n=60); f.ink(m & (noise(X * .2, Y * .26, 9) > .70) & (z_ < -9), SKIN, .52)
        q = R((17, -12.4))[0]; hl = ring([(q[0] - 7, q[1] - 2), (q[0] - 3, q[1] - 5, 1), (q[0] + 2, q[1] - 3.6), (q[0] + 8, q[1] - 5, 1), (q[0] + 7, q[1] + 2), (q[0] + 1, q[1] + 5, 1), (q[0] - 5, q[1] + 3)]) & m; f.flat(grow(hl) & m, HULL[3]); f.flat(hl, HULL[0])
        f.flat(hl & (np.hypot(X - q[0] + 1, Y - q[1]) < 1.3), GHOST[2]); f.flat(hl & (np.hypot(X - q[0] - 3, Y - q[1]) < 1.3), GHOST[2])
        q = R((-14, -11.6))[0]; d = np.hypot(X - q[0], Y - q[1]); rg = (d < 8.) & (d > 4.); f.part(rg, COAT, .74 - .02 * (X - q[0] + Y - q[1])); an = np.arctan2(Y - q[1], X - q[0]) - r; f.ink(rg & (np.abs((an / tau * 4 + .5) % 1 - .5) < .22), CORAL, .62 - .03 * (X - q[0] + Y - q[1])); f.flat(d < 3.6, HULL[0]); f.orb(q[0], q[1], 2.8, 2.8, GOLD, .14)         # cockade: a life buoy
        for u, v, z in ((35, -17, 2.2), (31, -20, 1.7), (-33, -13, 1.9), (-28, -17, 2.3), (3, -23, 1.8)): q = R((u, v))[0]; f.form([(q[0] - z, q[1] + z * .8), (q[0] - z * .5, q[1] - z), (q[0] + z * .5, q[1] - z), (q[0] + z, q[1] + z * .8)], COAT, 2, -.02); f.flat((np.abs(X - q[0]) < .8) & (np.abs(Y - q[1] + z * .5) < .6), HULL[0])
    f.boat = boat
    if p['hatoff'] is None: q = Q((5 + p['hat'][0], -13.4 + p['hat'][1]))[0]; boat(q, hr + p['hat'][2] - .04)
    elif not p['hatoff'][4]: x, y, r = p['hatoff'][:3]; boat((CX + x, GROUND + y), r)
    if p['front']: farm()
    # --- the arm of the sabre, with a scallop for an epaulette
    def narm():
        a0, a, b = at((30, -82)), at(p['e2']), at(p['w2']); d = math.atan2(b[1] - a[1], b[0] - a[0])
        if p['sab'] == 1: sabre(f, (b[0] + math.cos(d) * 6, b[1] + math.sin(d) * 6), p['sa'], p['glint'])
        f.limb([a0, ((a0[0] + a[0]) / 2 + 2, (a0[1] + a[1]) / 2 - 1), a, ((a[0] + b[0]) / 2 + 1, (a[1] + b[1]) / 2 + 1), b], (12.6, 12.6, 11., 9.4, 7.4), COAT, .06, lambda q, d_: .10 * np.sin(q * 24 + d_ * 3) * (q > .3), n=54); c, s = math.cos(d), math.sin(d); B = lambda *L: [(b[0] + u * c - v * s, b[1] + u * s + v * c) + tuple(z) for u, v, *z in L]
        f.form(B((-10, -8.6), (0, -9), (3, -10), (3, 10), (0, 9.6), (-10, 8.4)), SAIL, 5, .10); [f.stroke(B((k, -9), (k + 1, 0), (k, 9)), GOLD[2 if k < 0 else 3], .8) for k in (-9, 1.6)]; [f.orb(*B((-4, v))[0], 1.6, 1.6, GOLD, .14) for v in (-4, 3.6)]
        f.form(B((2, -5.4), (8, -6.4), (12, -3), (12, 3.6), (7, 6.4), (2, 5.4)), SKIN, 5, .10); [f.stroke(B((7, v), (12.4, v * 1.1)), SKIN[0], .6) for v in (-2.6, .6, 3.6)]
    narm()
    for (u, v), sd, lo in (((30, -87), 1, .08), ((-28, -86), -1, -.06)):
        if sd < 0 and p['front']: continue
        o = at((u, v)); w_ = .55 * hm
        for k in range(7): x = o[0] + (k - 3) * 4. * (1 if sd > 0 else .72); f.limb([(x, o[1] + 1), (x + w_ * .3 + (k - 3) * .4, o[1] + 11 + 1.4 * (k % 2))], (1.8, 1.4), GOLD, lo - .06 + .14 * (k % 2), n=9)
        kx = 1 if sd > 0 else .74; f.form([(o[0] - 14 * kx, o[1] + 3), (o[0] - 15 * kx, o[1] - 4), (o[0] - 9 * kx, o[1] - 9.4), (o[0], o[1] - 11.4), (o[0] + 9 * kx, o[1] - 9.4), (o[0] + 15 * kx, o[1] - 4), (o[0] + 14 * kx, o[1] + 3), (o[0], o[1] + 5)], CORAL, 5, lo + .04)
        for k in range(5): f.stroke([(o[0] + (k - 2) * 6.4 * kx, o[1] + 3), (o[0] + (k - 2) * 4.4 * kx, o[1] - 5), (o[0] + (k - 2) * 1.4 * kx, o[1] - 10)], CORAL[1], .6)
        f.stroke([(o[0] - 13 * kx, o[1] + 2.6), (o[0], o[1] + 4.6), (o[0] + 13 * kx, o[1] + 2.6)], GOLD[3], .8)
    # --- the new recruits
    def sailor(x, up, sal, k):
        if up < .06: return
        y = GROUND - 2 - 15 * up + wv(.21 * k, 1.1); x = CX + x; Z = lambda *L: [(x + u, min(GROUND + .5, y + v)) + tuple(z) for u, v, *z in L]; lo = (.06, -.02, .0)[k]
        if sal > .05:                                              # hand to the cap: a bone and three more
            a = Z((8.4, 12), (13.6, 3 + 4 * (1 - sal)), (7. + 5 * (1 - sal), -5 + 8 * (1 - sal))); f.limb(a, (2.2, 1.9, 1.5), COAT, lo - .04, n=20); q = a[-1]; f.limb([q, (q[0] - 4.6, q[1] - 1.8)], (1.8, 1.1), COAT, lo + .08, n=8)
        f.form(Z((-9, 14), (-5, 6), (5, 6), (9, 14)), HULL, 3, .10); [f.stroke(Z((-7, 9 + d), (0, 8 + d), (7, 9 + d)), COAT[3], .5) for d in (0, 3)]
        f.form(Z((-6.6, -3), (-6, 4), (-3.4, 5.6), (-3, 8), (3, 8), (3.6, 5), (6.4, 2), (6.4, -4), (0, -7)), COAT, 5, lo + .04)
        for u, r in ((-3.2, 2.), (2.4, 2.1)): f.flat(np.hypot(X - x - u, Y - y - .6) < r, HULL[0]); f.glow(np.where(np.hypot(X - x - u + .4, Y - y - .7) < 1.1, .72, 0), GHOST)
        f.flat((np.abs(X - x + .8) < .7) & (np.abs(Y - y - 3.4) < .8), HULL[0]); f.teeth(Z((-3, 5.4))[0], Z((3, 5.4))[0], 3, 2., COAT, .9, .7)
        f.form(Z((-8.4, -3), (-7.4, -8), (0, -10), (7.4, -8), (8.4, -3), (0, -1.4)), COAT, 3, lo + .22); f.stroke(Z((-8, -3.4), (0, -2), (8, -3.4)), HULL[1], 1.1); f.orb(x + .4, y - 10.6, 2.2, 2., CORAL, .14)
    if p['y'] < -8: g = Y > GROUND - 6; f.solid &= ~g; f.lit &= ~g
    if p['hatoff'] and p['hatoff'][4]: x, y, r = p['hatoff'][:3]; boat((CX + x, GROUND + y), r, 0)
    X_ = (-72, -34, 72)
    if p['sea'] > 0:
        for k in (2, 0): sailor(X_[k], *p['crew'][k], k)
        waves(-1.5, 9 * p['sea'], -100, 104, .0, .04); sailor(X_[1], *p['crew'][1], 1); waves(0, 5.4 * p['sea'], -78, 84, .55, .12)
    low = Y > GROUND + 1.6; f.solid &= ~low; f.lit &= ~low; f.p = p; f.at = at; return f
def idle(i):
    t, b, l, l2, l3 = sway(i); bell = lambda a, w: max(0., 1 - abs(i - a) / w); say = {13: .5, 14: 1., 15: .5, 16: .9, 17: .4}.get(i, 0)      # he takes a good look at you, and says «You!»
    look = {5: .2, 6: .6, 7: .9, 8: 1., 9: 1., 10: .85, 11: .4}.get(i, 0)
    return figure(t=t, y=1.4 * b, lean=2.4 * l, sq=1 + .008 * b, head=(-1.2 * look + .5 * l2 - 1.5 * say, -.5 * b - look, .02 * l2 - .03 * look - .05 * say), hat=(0, -1.2 * say, .015 * l3), tel=.45 + .55 * look, eye={19: .45, 20: .05, 21: .5}.get(i, .85 - .3 * look), brow=.4 + .5 * look, jaw=.05 + .55 * say, e=(-56 - .4 * b - 2 * say, -73 - .5 * l), w=(-78 - .6 * l - 5 * say, -82 - 1.1 * l + 1.5 * say), pa=3.16 + .04 * l2 - .05 * say,
                  e2=(56 + .4 * b, -66 - .4 * b), w2=(62 + .5 * l, -46 - .6 * l), sa=-1.30 + .03 * l2, hem=3 * l3, beard=.7 * l2, can=tuple(.05 * math.sin(tau * (t + .2 * k)) for k in range(5)), crew=tuple((1 + .12 * wv, max(0., min(1., 1.35 - 2.2 * bell((3 + 8 * k + 20) % 24, 3)))) for k, wv in enumerate((l, l2, l3))), glint=(i - 1) / 4 if 1 <= i <= 5 else -1.)
DUCK, HAIL = ((.45, 0.), (.4, 0.), (.45, 0.)), ((1.35, 1.), (1.3, 1.), (1.4, 1.))
OFF = (0., 0., 0., 0., 0.)
def gun(f, k, k2, seed, ball=1):                                   # one of the buttons goes off
    x, y = f.muz[k]; f.glow(np.maximum(jet(x + 2, y, math.pi + .04, 44 * k2, 10 * k2, .13 * seed, 0, 1.25, .3), blast(x - 5, y, 12 * k2, 1.1, seed)), FIRE); f.smoke([(x - 12 - 9 * j, y - 5 - 4 * (j % 2), 5.5 * k2 - .5 * j, 1.) for j in range(4)], SMOKE, seed=seed)
def hit(f, x, y, R, seed, k=1.): f.glow(blast(CX + x, GROUND + y, R, 1.12 * k, seed) * (~f.solid), FIRE)
def spray(f, x, R, h, k, seed=0):                                  # what the sea does when it is struck: a crown, and then rain
    rg = np.random.default_rng(seed + 5); L = [(CX + x - R, GROUND + .8, 1)]; n = 7
    for j in range(n):
        u = (j - (n - 1) / 2) / ((n - 1) / 2); q = h * k * (1 - .55 * u * u) * (.62 + .38 * rg.random()); X0 = CX + x + u * R * .86; L += [(X0 + u * 13 * k - 4.6, GROUND - q * .84), (X0 + u * 18 * k, GROUND - q), (X0 + u * 14 * k + 4.8, GROUND - q * .78)]
        if j < n - 1: L.append((CX + x + (u + .165) * R * .9, GROUND - h * k * (.50 - .20 * abs(u))))
    m = f.form(L + [(CX + x + R, GROUND + .8, 1)], SEA, 6, -.06, .3, seed, add=.17 * np.sin(np.arctan2(Y - GROUND - 26, X - CX - x) * 26 + 1.5 * np.sin(Y * .2))); e = m & ~np.roll(m, 1, 0); f.flat(e | np.roll(e, 1, 0) & m & (BAYER < .5), SEA[4])
    for j in range(12): u = rg.uniform(-1, 1); f.orb(CX + x + u * (R + 22), GROUND - h * k * (1.1 - .5 * u * u) * rg.uniform(.7, 1.35) - 5, 1.2 + 1.3 * rg.random() * k, 1.2 + 1.5 * rg.random() * k, SEA, .26)
AT = steps(BASE, None,
    dict(lean=5, sq=.98, x=2, e=(-50, -88), w=(-66, -104), pa=4.1, hand=1, head=(1, 0, .05), jaw=.5, tel=.8, brow=.8, can=(.12,) * 5, hem=-2, beard=-1, crew=((.9, 0.), (.9, 0.), (.9, 0.)), t=.05),
    dict(lean=9, sq=1., x=4, e=(-46, -98), w=(-58, -122), pa=4.5, head=(2, 0, .09), jaw=.8, tel=.3, brow=1., can=(.35, .3, .35, .3, .35), hem=-4, beard=-2, w2=(64, -50), sa=-1.15, crew=DUCK, t=.1),
    dict(lean=14, sq=.95, x=7, e=(-42, -100), w=(-52, -126), pa=4.7, head=(3, 1, .13), jaw=.3, tel=.2, can=(-.15,) * 5, hem=-6, beard=-3, w2=(66, -50), sa=-1.0, t=.15),
    dict(x=-12, y=3, lean=-9, sq=1.04, e=(-60, -88), w=(-84, -100), pa=3.5, hand=0, head=(-3, -1, -.06), hat=(2, -4, .05), jaw=1.2, tel=1., eye=1., can=(.95, 1., .95, .6, .6), hem=6, beard=3, w2=(58, -52), sa=-1.4, t=.2),
    dict(x=-19, y=0, lean=-17, sq=.95, wide=1.03, e=(-64, -72), w=(-90, -70), pa=3.05, head=(-4, 1, -.08), hat=(1, -1, .0), can=(1.1, 1.15, 1.1, .8, .8), hem=9, beard=5, sa=-1.55, t=.25),
    dict(x=6, y=2, lean=9, sq=1.02, wide=1., e=(-58, -78), w=(-82, -84), pa=3.3, head=(1, 0, .07), hat=(3, -6, .08), can=(.45, .4, .45, 1.1, 1.1), jaw=.9, tel=.6, hem=-7, beard=-4, sa=-1.05, w2=(66, -50), t=.32),
    dict(x=8, y=0, lean=8, sq=.98, head=(1, 0, .04), hat=(1, -1, .03), can=(.6, .6, .6, .3, .3), jaw=.4, hem=-3, beard=-1, w2=(64, -47), sa=-1.2, t=.4, crew=((.7, 0.), (.6, 0.), (.7, 0.))),
    dict(x=4, lean=2, sq=1., head=(0, 0, 0.), hat=(0, 0, 0.), can=(.35, .3, .35, .2, .2), jaw=.1, tel=.45, brow=.5, eye=.85, e=(-56, -74), w=(-78, -83), pa=3.18, hem=2, beard=1, crew=((.9, .4), (.9, 0.), (.9, .4)), t=.5),
    dict(x=1, lean=-1, can=(.1,) * 5, hem=1, beard=0, w2=(62, -46), sa=-1.30, crew=((1., 1.), (1., 0.), (1., .9)), t=.6))
def attack(i):
    if i == 0: return idle(0)
    f = figure(**AT[i])
    if i == 4: [f.glow(blast(x - 3, y, 6, .9, 3 + k), FIRE) for k, (x, y) in enumerate(f.muz[:3])]
    if i == 5:
        for k in (0, 1, 2): gun(f, k, 1.15, 3 + k)
        for x, y, R, s_ in ((-160, -92, 21, 3), (-176, -52, 25, 5), (-150, -16, 20, 8)): hit(f, x, y, R, s_)
        for k, (x, y) in enumerate(((-118, -84), (-124, -54), (-112, -24))): f.orb(CX + x, GROUND + y, 4.4, 4.4, HULL, .0)
        sparks(f, [(CX - 162 + 46 * math.cos(j * 2.4), GROUND - 54 + 50 * math.sin(j * 1.9), 1.3) for j in range(16)])
    if i == 6:
        for k in (3, 4): gun(f, k, 1., 7 + k)
        for x, y, R, s_ in ((-154, -76, 22, 4), (-168, -34, 23, 9)): hit(f, x, y, R, s_, .9)
        f.smoke([(CX - 104 - 9 * j, GROUND - 40 - 12 * (j % 3) - 4 * j, 8 - .5 * j, 1.) for j in range(6)], SMOKE, seed=4); dust(f, CX - 158, GROUND - 1, 9, 34, .9, 3)
    if i in (7, 8): f.smoke([(CX - 74 - 14 * j, GROUND - 52 - 15 * (j % 3) - 7 * (i - 7) - 3 * j, (8 - .6 * j) * (1. if i == 7 else .55), 1.) for j in range(7)], SMOKE, seed=5 + i); dust(f, CX - 158, GROUND - 3, 8, 38, .55 - .25 * (i - 7), 4)
    return f
FAR = dict(e=(-40, -60), w=(-32, -42), hand=1, pa=2.6)
HV = steps(BASE, None,
    dict(lean=1, e=(-48, -64), w=(-60, -52), hand=1, pa=2.4, e2=(50, -72), w2=(38, -90), sa=-1.5, tel=.2, brow=.2, crew=((1.1, 1.), (1.1, 1.), (1.1, 1.)), t=.04),
    dict(lean=2, sq=1.02, w2=(36, -94), sa=-1.6, glint=.5, head=(0, -1, .02), eye=.5, t=.08),
    dict(lean=7, sq=.99, e2=(60, -88), w2=(72, -106), sa=-.9, glint=-1., e=(-54, -82), w=(-76, -92), hand=0, pa=3.24, tel=.9, eye=1., brow=1., head=(1, 0, .04), hem=-4, beard=-1, t=.12, crew=((.8, 0.), (.8, 0.), (.8, 0.))),
    dict(x=6, y=-5, lean=14, sq=.93, wide=1.03, e2=(66, -90), w2=(78, -108), sa=-.72, head=(2, 1, .08), jaw=.4, hem=-7, beard=-3, sea=1.25, crew=DUCK, t=.16),
    dict(x=9, y=-9, lean=18, sq=.89, wide=1.05, w2=(80, -103), sa=-.52, head=(3, 1, .10), jaw=.6, hem=-9, sea=1.5, crew=((.1, 0.), (.1, 0.), (.1, 0.)), t=.2),
    dict(FAR, x=-10, y=12, lean=2, sq=1.08, wide=.97, e2=(58, -106), w2=(64, -130), sa=-1.05, head=(0, -2, .02), hat=(3, -7, .10), jaw=1.1, tel=.2, hem=10, beard=4, sea=1.7, t=.26),
    dict(x=-34, y=11, lean=-17, sq=1.05, wide=.98, e2=(42, -110), w2=(26, -136), sa=-2.35, head=(-2, 0, -.06), hat=(3, -6, .12), jaw=1.3, hem=15, beard=6, sea=1.5, t=.32),
    dict(x=-52, y=-3, lean=-30, sq=.89, wide=1.06, e2=(-10, -70), w2=(-46, -64), sa=2.92, head=(-5, 3, -.12), hat=(1, 0, -.04), jaw=1.3, eye=1.1, hem=18, beard=7, sea=1.9, t=.38),
    dict(x=-53, lean=-28, sq=.90, w2=(-44, -56), sa=2.78, hem=8, beard=0, sea=1.6, jaw=.9, t=.44),
    dict(x=-52, lean=-24, sq=.93, wide=1.03, sa=2.72, hem=-3, beard=-3, jaw=.3, head=(-3, 1, -.08), sea=1.3, t=.5),
    dict(x=-35, y=0, lean=-11, sq=.98, wide=1.01, e2=(30, -64), w2=(6, -48), sa=2.2, head=(-1, 0, -.02), tel=.35, hem=-5, beard=-2, brow=.6, e=(-46, -66), w=(-56, -52), hand=1, pa=2.6, sea=1.1, crew=((.4, 0.), (.4, 0.), (.4, 0.)), eye=.85, t=.58),
    dict(x=-18, lean=-3, sq=1., wide=1., e2=(56, -68), w2=(62, -56), sa=-2.0, e=(-54, -72), w=(-72, -76), hand=0, pa=3.0, hem=-2, beard=-1, head=(0, 0, 0.), jaw=.05, sea=1., crew=((.8, .3), (.8, 0.), (.8, .3)), t=.66),
    dict(x=-6, lean=1, e2=(56, -66), w2=(62, -47), sa=-1.36, e=(-56, -73), w=(-77, -81), pa=3.14, tel=.45, hem=1, beard=1, brow=.4, crew=((1., 1.), (1., 0.), (1., .9)), t=.74))
def breaker(f, x, h, k, t):                                        # the wave that comes with the blow
    if h < 6: return
    L = [(-46, 1, 1), (-50, -.34), (-60, -.72), (-78, -.90), (-88, -.70, 1), (-84, -1.06), (-62, -1.16), (-32, -1.), (-6, -.62), (22, -.26), (58, 1, 1)]; P = [(CX + x + u, (GROUND + 1.) if len(z) else GROUND + v * h) + ((1,) if z else ()) for u, v, *z in L]; P = [(a[0], GROUND + v * h if v < 0 else GROUND + 1.) + tuple(a[2:]) for a, (u, v, *z) in zip(P, L)]
    m = f.form(P, SEA, 9, -.14, .16, 2, add=.16 * np.sin((X - CX) * .16 + (Y - GROUND) * .22 + t)); e = m & ~np.roll(m, 1, 0); e |= np.roll(e, 1, 0) & m & (noise(X * .3, Y * 0, 3) > .4) | np.roll(e, 2, 0) & m & (noise(X * .3, Y * 0, 6) > .62); f.flat(e, SEA[4])
    for j in range(8): f.orb(CX + x - 88 + 13 * j + 3 * math.sin(j * 2.2), GROUND - h * (1.02 + .22 * ((j * 3) % 4) / 3 - .012 * j * j), 2.2 - .2 * (j % 3), 2.2 - .2 * (j % 3), SEA, .3)
def heavy(i):
    if i == 0: return idle(0)
    f = figure(**{**HV[i], 'pre': {8: lambda f: breaker(f, -96, 66, 1., .5), 9: lambda f: breaker(f, -112, 50, 1., 1.6), 10: lambda f: breaker(f, -122, 28, 1., 2.7)}.get(i)})
    if i == 7: sweep(f, CX - 10, GROUND - 92, 122, 5.7, 4.1, 18, .8)
    if i == 8: sweep(f, CX - 62, GROUND - 74, 142, 4.75, 2.96, 26, 1.); spray(f, -182, 27, 62, 1., 1)
    if i == 9: sweep(f, CX - 62, GROUND - 66, 140, 3.9, 2.9, 15, .6); spray(f, -190, 34, 76, 1., 2)
    if i == 10: spray(f, -192, 38, 50, .9, 3)
    if i == 11: spray(f, -190, 38, 24, .8, 4)
    return f
CT = steps(BASE, None,
    dict(lean=3, e=(-52, -88), w=(-66, -106), hand=2, pa=4.0, jaw=.7, head=(1, 0, .06), brow=.2, tel=.3, hem=-3, crew=((1.2, 1.), (1.2, 1.), (1.2, 1.)), t=.04),
    dict(lean=6, sq=.96, y=-2, e=(-52, -62), w=(-64, -56), hand=1, pa=2.4, jaw=.2, head=(1, 1, .03), bil=.14, hem=4, crew=((.8, 0.), (.8, 0.), (.8, 0.)), t=.1),
    dict(lean=4, sq=1.02, y=1, e=(-50, -94), w=(-58, -118), hand=1, pa=4.6, bil=.42, jaw=.5, head=(1, -1, .08), e2=(58, -78), w2=(68, -66), sa=-1.2, crew=HAIL, t=.18),
    dict(lean=5, sq=.96, y=-1, e=(-54, -64), w=(-66, -60), pa=2.5, bil=.82, jaw=.3, head=(1, 1, .02), hat=(0, -2, .02), sa=-1.05, crew=((.9, 0.), (.9, 0.), (.9, 0.)), t=.26),
    dict(lean=-4, sq=1.04, y=4, e=(-58, -80), w=(-80, -92), hand=0, pa=3.35, bil=1.08, jaw=1.1, tel=.9, eye=1., brow=.8, head=(-2, -2, -.03), hat=(1, -4, .05), e2=(58, -92), w2=(64, -114), sa=-1.45, beard=4, crew=HAIL, sea=1.3, t=.34),
    dict(lean=-6, bil=1., y=3, glint=.4, beard=5, jaw=.6, t=.42), dict(lean=-7, bil=1.05, y=4, glint=.8, jaw=1., beard=4, t=.5), dict(lean=-5, bil=.98, y=3, glint=-1., jaw=.4, beard=5, t=.58),
    dict(lean=-1, bil=.62, y=1, sq=1., e2=(58, -80), w2=(66, -72), sa=-1.2, jaw=.1, head=(0, 0, 0.), hat=(0, 0, 0.), tel=.5, beard=2, e=(-57, -76), w=(-80, -85), pa=3.2, crew=((1.1, 1.), (1.1, .5), (1.1, 1.)), sea=1.1, eye=.85, t=.68),
    dict(lean=1, bil=.2, y=0, e2=(56, -68), w2=(63, -50), sa=-1.28, beard=0, hem=5, brow=.4, tel=.45, w=(-78, -82), pa=3.16, crew=((1., 1.), (1., 0.), (1., 1.)), sea=1., t=.8), None)
def cast(i):
    if i in (0, 11): return idle(0)
    f = figure(**CT[i]); k = {4: .5, 5: 1., 6: 1., 7: 1., 8: .85, 9: .4}.get(i, 0)
    if k:                                                          # a fair wind: it blows towards you
        for j in range(9):
            y = GROUND - 150 + 15.5 * j + 4 * math.sin(j * 2.1); q = ((i - 4) * .27 + j * .37) % 1; x0 = CX + 120 - 235 * q; L = 46 + 12 * (j % 3); u = (X - x0) / L; w = 2.2 * np.sin(u * 3 + j); d = np.abs(Y - y - w); hot = np.where((u > 0) & (u < 1) & (d < .55 + .7 * (1 - u)), k * (.98 - .72 * u), 0)
            if j % 3 == 0: r_ = np.hypot(X - x0, Y - y - 4.5); hot = np.maximum(hot, np.where((np.abs(r_ - 4.5) < .8) & ((X < x0 + 1) | (Y > y + 5)), .8 * k, 0))
            f.glow(hot * (~f.solid), GHOST)
        m = f.sail & f.solid; e = m & ~np.roll(m, 1, 1) | m & ~np.roll(m, -1, 0); f.glow(np.where(e & (np.sin((X + Y) * .16 - i * 1.4) > .2), .8 * k, 0), GHOST)
        sparks(f, [(CX - 100 + (j * 41) % 210, GROUND - 26 - (j * 29 + i * 9) % 130, 1.2) for j in range(9)], GHOST)
    return f
HT = steps(BASE, dict(x=9, lean=13, sq=.98, head=(4, -1, .16), hat=(4, -10, .22), tel=1.25, eye=.2, brow=-.8, jaw=1.2, e=(-46, -88), w=(-60, -108), hand=2, pa=4.0, e2=(62, -74), w2=(76, -62), sa=-.75, can=(.4, -.1, .3, .2, .35), hem=-8, beard=-4, crew=DUCK, t=.05, sea=1.3),
    dict(x=15, lean=19, sq=.95, head=(5, 0, .24), hat=(9, -19, .5), tel=1.45, e=(-42, -92), w=(-50, -116), pa=4.4, w2=(80, -68), sa=-.5, hem=-11, beard=-6, crew=((.15, 0.), (.1, 0.), (.15, 0.)), t=.1),
    dict(x=11, lean=8, sq=.98, head=(2, 0, .08), hat=(5, -10, .22), tel=.7, eye=.5, jaw=.6, e=(-48, -86), w=(-62, -104), w2=(72, -56), sa=-.95, can=OFF, hem=3, beard=2, sea=1.1, t=.18),
    dict(x=6, lean=-1, sq=1., head=(0, 1, -.02), hat=(0, 1, -.08), tel=.2, eye=.8, brow=.9, jaw=.2, e=(-52, -82), w=(-68, -92), hand=1, pa=3.6, e2=(57, -68), w2=(64, -49), sa=-1.25, hem=5, beard=3, crew=((.6, 0.), (.6, 0.), (.6, 0.)), sea=1., t=.28),
    dict(x=3, lean=-2, head=(0, 0, 0.), hat=(0, 0, 0.), tel=.4, jaw=.4, e=(-56, -75), w=(-78, -85), hand=0, pa=3.2, w2=(62, -46), sa=-1.32, hem=2, beard=1, crew=((.9, .5), (.9, 0.), (.9, .5)), t=.36), dict(x=1, lean=0, jaw=.05, w=(-78, -82), hem=1, beard=0, brow=.5, crew=((1., 1.), (1., 0.), (1., 1.)), t=.42), None)
def hurt(i): return idle(0) if i == 6 else figure(**HT[i])
SAL = dict(e=(-66, -92), w=(-54, -112), hand=2, pa=-.42, front=1, tel=0.)
DT = steps(BASE, dict(HT[0]), dict(HT[1]),
    dict(x=8, lean=5, head=(0, 0, .02), hat=(2, -3, .10), tel=.1, eye=1.1, brow=-.9, jaw=.8, e=(-50, -80), w=(-64, -84), hand=2, pa=3.6, e2=(56, -68), w2=(64, -48), sa=-1.1, can=OFF, crew=((.8, 0.), (.7, 0.), (.8, 0.)), sea=1., t=.2, hem=2, beard=1),
    dict(SAL, x=6, y=-4, lean=1, hat=(0, 0, 0.), eye=.8, brow=-.3, jaw=.05, sa=-1.5, w2=(58, -56), crew=((1.1, 1.), (1.1, 1.), (1.1, 1.)), t=.28),
    dict(y=-16, lean=3, sea=1.2, t=.34), dict(y=-34, lean=7, head=(0, 0, .04), sea=1.3, hem=6, t=.4), dict(y=-54, lean=10, head=(0, 0, .06), eye=.6, sea=1.5, t=.46, crew=((1., 1.), (1., 1.), (1., 1.))),
    dict(y=-76, lean=13, head=(1, 0, .06), eye=.4, sea=1.6, hatoff=(16, -44, .14, 0, 0), t=.52), dict(y=-98, lean=14, e=(-60, -112), w=(-64, -130), pa=3.2, hand=0, front=0, hatoff=(22, -40, 1.1, 0, 1), sab=0, sea=1.6, crew=((.8, 1.), (.8, 1.), (.8, 1.)), t=.58),
    dict(y=-112, w=(-66, -138), e=(-62, -122), hatoff=(24, -33, 2.35, 0, 1), crew=((.45, 1.), (.4, 1.), (.45, 1.)), sea=1.5, t=.64), dict(y=-128, w=(-66, -144), hatoff=(26, -27, 3.2, 0, 1), crew=((0., 0.),) * 3, sea=1.3, t=.7), dict(y=-170, arm=0, hatoff=(26, -28, 3.06, 0, 1), sea=1., t=.8), dict(hatoff=(27, -26, 3.2, 0, 1), sea=.9, t=.9), dict(hatoff=(28, -27, 3.1, 0, 1), sea=.8, t=1.))
def death(i):                                                      # an admiral goes down with himself
    f = figure(**DT[min(i, len(DT) - 1)])
    if 5 <= i <= 11: sparks(f, [(CX - 50 + (j * 37) % 116, GROUND - 6 - (j * 23 + i * 13) % (18 + 5 * i), 1.3 if j % 2 else .9) for j in range(12)], SEA)
    if i in (8, 9): spray(f, 26, 26, 24, 1. - .4 * (i - 8), i)
    f.gone = {11: .10, 12: .27, 13: .47, 14: .68, 15: .90, 16: 9}.get(i, 0); return f
CLIPS = dict(idle=(idle, 24), attack=(attack, 10), heavy=(heavy, 14), cast=(cast, 12), hurt=(hurt, 7), death=(death, 17)); STRIKES = dict(attack=[5], heavy=[8]); VOICE, LIGHT, BITS = 'bombard', GHOST, COAT; HEAVY_VOICE = 'kraken_heavy'
