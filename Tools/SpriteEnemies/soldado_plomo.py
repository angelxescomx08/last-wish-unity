"""Soldadito de Plomo: there was no lead left for the second leg. He weighs what he weighs, and he does not want to talk about it."""
import kit; CANVAS = (320, 160, 200, 138); kit.canvas(*CANVAS)
from kit import *
LEAD = ramp('191b28', '434859', '777f90', 'aeb5be', 'dfe4e6', 'ffffff'); BLUE = ramp('101a4a', '1f3d92', '3d70d4', '82b0f2'); CREAM = ramp('564c66', 'a69a98', 'e0d4b8', 'fdf6de'); FLESH = ramp('5a2434', 'b8604c', 'eca27a', 'ffd8ae'); BLACK = ramp('08070f', '1d1b2d', '3e3c58', '72708e'); GRASS = ramp('0e2c24', '22603c', '4c9844', 'a2d25a'); RED = ramp('3a0c1c', 'a02434', 'e8504c', 'ffa084'); GOLD = ramp('5a3010', 'c08228', 'ffd45a', 'fff6c4'); SHINE = ramp('34507c', '74a0cc', 'bce0f4', 'ffffff')
PALETTE = LEAD + BLUE + CREAM + FLESH + BLACK + GRASS + RED + GOLD
#  tilt: he and his base turn in one piece (+ to the right) over its edge; dent: lead gives: how far his middle has gone in; gun: where the hand holds it, its angle (0 level, + the muzzle rises); worn: how much paint is gone; melt: 0..1 he goes back to being a spoon; sink: how much of the head is under; heart: it does not melt
BASE = dict(x=0., y=0., tilt=0., dent=0., sq=1., gun=(7., -48., .20), h2=27., el=(19., -52.), e2=(-14., -46.), head=(0., 0., 0.), hat=(0., 0., 0.), worn=0., melt=0., eyes=1., brow=0., jaw=0., chips=(), heart=0., smoke=0.)
def figure(**kw):
    p = dict(BASE); p.update(kw); f = Fig(); T, M_ = p['tilt'], p['melt']; e0 = complex(CX + p['x'] + (24 if T > 0 else -27), GROUND - p['y']); spin = complex(math.cos(T), math.sin(T))
    def at(q):
        x, y = q[0], q[1] * p['sq']; h = min(1, max(0, -y / 84)); x += p['dent'] * math.sin(math.pi * h ** .8)
        if M_ > 0: k = M_ * (1 - .25 * h); y = y * (1 - k * .93) + 1.5 * M_ * math.sin(x * .5); x = x * (1 + 1.1 * M_ * (1 - h) ** 1.5) + 4 * M_ * math.sin(h * 9)
        z = e0 + (complex(CX + p['x'] + x, GROUND - p['y'] + y) - e0) * spin; return (z.real, min(GROUND + .6, z.imag)) + tuple(q[2:])
    P = lambda *L: [at(q) for q in L]; o = at((0, -40)); iu, iv = (X - o[0]) * spin.real + (Y - o[1]) * spin.imag, -(X - o[0]) * spin.imag + (Y - o[1]) * spin.real; wear = noise(iu * .19 + 40, iv * .19 + 40, 3) * .72 + noise(iu * .47 + 9, iv * .47 + 70, 5) * .28
    def painted(m, r, v, hold=.60):                                       # a coat of paint over the lead, and where it has come off
        f.part(m, r, v, line=LEAD[0]); c = m & (wear > hold - p['worn']); f.ink(c, LEAD, v * .92 + .04); e = c & ~np.roll(c, 1, 0) & m & np.roll(m, 1, 0); f.flat(e, r[0]); return m
    def form(L, r, R=7., lo=0., hold=.60, cut=None):
        m = ring(L)
        if cut is not None: m &= cut
        return painted(m, r, relief(m, R) + lo, hold)
    def bare(L, R=5., lo=0.): m = ring(L); f.part(m, LEAD, relief(m, R) * 1.1 - .04 + lo); return m
    if M_ > .02:                                                          # what he was, going back to the floor
        w = 30 + 34 * M_; a = np.arctan2(Y - GROUND, X - CX - p['x']); m = (((X - CX - p['x'] + 3) / (w * (1 + .10 * np.sin(a * 5 + 1)))) ** 2 + ((Y - GROUND + 2) / (3 + 3.4 * M_)) ** 2 < 1) & (Y < GROUND + 1); f.part(m, LEAD, .34 + .5 * np.exp(-((Y - GROUND + 5.4) / 1.5) ** 2) * (np.sin(X * .13) > -.3) + .22 * np.clip(-(X - CX) / 70, -1, 1))
    # the base: a slice of meadow, with the hole for the foot that never came
    b0 = P(*[(-2 + 30 * math.cos(a), -2.4 + 5. * math.sin(a)) for a in np.linspace(0, tau, 28)[:-1]]); b1 = P(*[(-2 + 28 * math.cos(a), -6.4 + 4.6 * math.sin(a)) for a in np.linspace(0, tau, 28)[:-1]])
    if M_ < .6:
        m = poly(b0); f.part(m, LEAD, .52 - .010 * iu - .03 * (iv - 34)); m = poly(b1); painted(m, GRASS, .62 - .007 * iu + .10 * np.sin(iu * 1.9) * (wear > .4), .64)
        for u, v, c in ((-21, -7.4, CREAM[3]), (-14, -4.6, GOLD[2]), (19, -8, CREAM[3]), (-5, -9.4, GOLD[2])): q = at((u, v)); f.flat(np.hypot(X - q[0], Y - q[1]) < 1.05, c)
        q = at((13, -6)); f.flat(np.hypot((X - q[0]) / 4., (Y - q[1]) / 1.8) < 1, LEAD[0]); f.stroke([(q[0] - 3, q[1] + 1.8), (q[0] + 3, q[1] + 1.8)], LEAD[4], .5)
    # knapsack with its rolled blanket
    form(P((11, -62), (24, -61), (26, -50), (25, -38), (12, -37)), BLACK, 5, .12, .58); f.stroke(P((14, -50), (25, -50)), LEAD[2], .7); form(P((9, -69), (13, -72), (25, -70), (28, -66), (25, -61), (12, -61)), RED, 4, .04, .60); [f.stroke(P((u, -71), (u + .6, -61.6)), CREAM[2], 1.) for u in (14.6, 22)]
    # far arm goes to the gun from behind
    g = p['gun']; ga = g[2] + T; W_ = at(g[:2]); c, s = math.cos(ga), math.sin(ga); B = lambda *L: [(W_[0] - u * c + v * s * 1., min(GROUND + .6, W_[1] - u * s - v * c)) + tuple(z) for u, v, *z in L]
    h2 = B((p['h2'], -1))[0]; s2 = at((-11, -57)); e2 = at(p['e2'])
    arm_far = lambda: form([(s2[0] + 1, s2[1] - 6), (s2[0] - 6, s2[1] - 2), (e2[0] - 5, e2[1] + 1), (e2[0] - 1, e2[1] + 5), (h2[0] + 4, h2[1] + 4), (h2[0] + 3, h2[1] - 3), (e2[0] + 4, e2[1] - 3), (s2[0] + 6, s2[1] + 3)], BLUE, 5, -.10, .62)
    arm_far()
    # the leg there is, and the stump there is instead of the other
    form(P((-6, -36), (-4.4, -22), (-5, -12), (4, -12), (5, -22), (8, -36)), CREAM, 5, .02, .62); f.stroke(P((4.4, -34), (3.2, -22), (3, -13)), RED[2], .9); form(P((-5.6, -18), (4.6, -18), (4.6, -11), (5.4, -6), (-12, -6), (-12.6, -9), (-6, -11)), BLACK, 4, .06, .60); f.stroke(P((-4, -16.6), (-3.4, -11.6)), BLACK[3], .7)
    form(P((5, -37), (17, -38), (18.4, -31), (17, -27), (6, -26)), CREAM, 4, -.02, .60); bare(P((6, -28.6), (17.6, -29), (18, -24.6), (15, -21), (12, -23), (9, -20.4), (6.4, -23.4)), 3, .06); f.stroke(P((7.4, -27.4), (17, -27.6)), LEAD[1], .7); [f.flat(np.hypot(X - q[0], Y - q[1]) < 1., LEAD[0]) for q in P((10.4, -24.4), (14, -25.4))]
    # coat: chest out, tails behind
    form(P((8, -40), (18, -39), (25, -25), (18, -24), (15, -28), (9, -32)), BLUE, 4, -.12, .56); f.stroke(P((12, -36), (19, -26)), RED[1], 1.)
    m = form(P((-13, -61), (-17.6, -53), (-15.6, -43), (-11, -36), (-10, -31), (2, -29), (15, -31.6), (15.6, -42), (17, -54), (13, -63), (0, -66)), BLUE, 9, .04, .635)
    def band(L, r, w): z = tube(P(*L), (w, w), 36)[0] & m; painted(z, r, relief(m, 9) + .08, .66)
    band(((-12, -61), (0, -46), (14, -34)), CREAM, 2.3); band(((12, -62), (0, -46), (-11, -36)), CREAM, 2.3); band(((-12, -33), (2, -31.4), (16, -34)), BLACK, 1.9); q = at((0, -46.6)); f.orb(q[0], q[1], 3., 3., GOLD, .06)
    f.stroke(P((-15.4, -57), (-14, -44), (-10, -34)), LEAD[4], .5, m)      # the line where the two halves of the mould met
    # the gun, longer than his patience, and the bayonet
    f.form(B((-22, -7, 1), (-20, 1.6), (-10, 2.4), (4, 1.8), (34, 1.6), (34, -1.4), (6, -2.), (-6, -3.4), (-14, -8.6)), FLESH, 3, -.20); f.slab(B((-2, 1.4), (-2, 3.4), (49, 3.0), (49, .6)), LEAD, .62, 0, -.3); [f.slab(B((u, -2.2), (u, 3.6), (u + 2, 3.6), (u + 2, -2.2)), GOLD, .7) for u in (16, 30)]
    f.form(B((-3, 3), (1, 6.4), (4, 6.), (4, 2.6)), LEAD, 1, .1); f.slab(B((47, 0), (47, 4), (50, 4), (50, 0)), LEAD, .4); f.form(B((49, 2.4), (52, 3.4), (69, 2.6, 1), (52, .8)), LEAD, 1.6, .30); f.stroke(B((52, 2.2), (66, 2.5)), LEAD[5], .5)
    q = h2; f.orb(q[0], q[1], 4., 3.8, CREAM, .02)
    # head: a ball, a chinstrap and somebody's idea of a face
    n = at((-1, -62)); hd = about((-1, -62), p['head'][2] + T, (n[0] - CX + 1 + p['head'][0], n[1] - GROUND + 62 + p['head'][1])); hs = 1 - .35 * M_; K = lambda *L: [(CX + z[0], min(GROUND + .6, GROUND + z[1])) + tuple(z[2:]) for z in (hd(((q[0] + 1) * (1 + .5 * M_) - 1, -62 + (q[1] + 62) * hs) + tuple(q[2:])) for q in L)]
    form(K((-9, -65), (0, -67), (9, -65), (10, -60), (0, -58), (-10, -60.6)), RED, 3, .04, .64)
    h = form(K((-14, -80), (-15, -72), (-12, -64.6), (-4, -61.6), (6, -63), (12, -70), (12, -80), (0, -86)), FLESH, 8, .08, .72)
    for u, w in ((-11, 2.4), (5, 3.2)): q = K((u, -69.4))[0]; f.flat((np.hypot((X - q[0]) / w, (Y - q[1]) / 2.6) < 1) & h & (wear < .62 - p['worn']), RED[2])
    for u, w, z in ((-9.6, 3.2, .3), (-.4, 4., -.3)):
        q = K((u, -75))[0]; f.flat((np.hypot((X - q[0]) / (w + .9), (Y - q[1]) / (w + .4)) < 1) & h, BLACK[0]); f.eye(q[0], q[1], w, w * .92 * hs, SHINE, p['eyes'], z * p['brow'], BLACK[0], cut=h, k=1.35)
        if p['eyes'] > .35: f.flat(np.hypot(X - q[0] + 1., Y - q[1] - .2) < 1.35, BLACK[0])
        b = 1.8 * p['brow'] * (1 if u < -5 else -1); f.stroke(K((u - w, -80 - b * .5), (u + w, -80 + b * .5)), BLACK[1], 1.2)
    f.form(K((-6, -73), (-10.4, -71.6), (-9.8, -68.8), (-5.4, -69)), FLESH, 2, .2); j = p['jaw']
    if j > .1: q = K((-5, -65.4))[0]; f.flat(np.hypot((X - q[0]) / 3.4, (Y - q[1]) / (.8 + 2.4 * j)) < 1, BLACK[0])
    f.form(K((-4, -69.4), (-10, -67.4), (-16, -69.6, 1), (-12, -65.6), (-5, -66.4), (2, -65), (8, -69, 1), (2, -68.4)), BLACK, 2, .10)
    f.stroke(K((11, -78), (8.4, -68), (0, -62.6), (-9, -62.8), (-13.4, -68)), GOLD[1], 1.); f.stroke(K((10.6, -78), (8, -68.4), (0, -63.2)), GOLD[2], .5)
    # bearskin, or lead that remembers being one
    t = about((0, -80), p['hat'][2], p['hat'][:2]); N = lambda *L: K(*[t(q) for q in L])
    form(N((13, -101), (18, -106), (22, -104), (20, -96), (15, -90)), RED, 3, .06, .66)
    m = ring(N((-16, -79), (-19, -90), (-15, -101), (-5, -107), (6, -106), (15, -98), (17, -87), (14, -78), (0, -80.6))); v = relief(m, 10) + .10 * np.sin(iu * 1.1 + 2.4 * np.sin(iv * .5)); painted(m, BLACK, v + .02, .61); f.stroke(N((-13, -96), (-8, -102), (0, -104)), BLACK[3], .8, m)
    q = N((-7, -89))[0]; f.orb(q[0], q[1], 4.2, 4.4 * hs, GOLD, .02); f.flat((np.abs(X - q[0]) < .8) & (np.abs(Y - q[1]) < 2.6 * hs) | (np.abs(Y - q[1]) < .8) & (np.abs(X - q[0]) < 2.6), GOLD[0])
    # near arm: elbow out, hand on the lock
    e, w = at(p['el']), B((-3, -1))[0]; s0 = at((10, -58)); a = ring([(s0[0] - 6, s0[1] - 4), (s0[0] + 3, s0[1] - 6), (e[0] + 5, e[1] - 4), (e[0] + 5.4, e[1] + 3), (e[0], e[1] + 6), (w[0] + 4, w[1] + 5), (w[0] + 1, w[1] - 4), (e[0] - 5, e[1] - 3), (s0[0] - 5, s0[1] + 4)]); painted(a, BLUE, relief(a, 6) + .08, .65)
    f.form([(w[0] + 1.6, w[1] - 5), (w[0] + 5.6, w[1] - 4), (w[0] + 6.4, w[1] + 4), (w[0] + 2, w[1] + 6)], RED, 2, .04); f.orb(w[0] - .6, w[1] + .4, 4.2, 4.2, CREAM, .06); [f.stroke([(w[0] - 3.6, w[1] - 1.2 + 1.7 * k), (w[0] + .4, w[1] - 1.4 + 1.7 * k)], CREAM[1], .4) for k in range(3)]
    form([(s0[0] - 8, s0[1] - 1), (s0[0] - 6, s0[1] - 6), (s0[0] + 2, s0[1] - 7.4), (s0[0] + 7, s0[1] - 3), (s0[0] + 6, s0[1] + .6)], GOLD, 3, .0, .66)
    if p['heart'] > .05: k = p['heart']; x, y = CX + p['x'] - 36, GROUND - 7 - 3 * k; f.form([(x, y + 6 * k, 1), (x - 6.4 * k, y - 1), (x - 5 * k, y - 5 * k), (x - 1.6 * k, y - 4.6 * k), (x, y - 2.6 * k, 1), (x + 1.6 * k, y - 4.6 * k), (x + 5 * k, y - 5 * k), (x + 6.4 * k, y - 1)], RED, 3, .16); f.flat(np.hypot(X - x + 2.6 * k, Y - y + 2.4 * k) < 1., RED[3])
    for k, (x, y, r_) in enumerate(p['chips']): f.form([(CX + x - r_, GROUND + min(-.5, y)), (CX + x, GROUND + min(-.5, y) - r_ * .9), (CX + x + r_, GROUND + min(-.5, y) - .2), (CX + x, min(GROUND + .5, GROUND + y + r_ * .7))], (BLUE, LEAD, CREAM)[k % 3], 1, .2, soft=False)
    f.B, f.at, f.K = B, at, K; f.p = p; return f
def idle(i):
    t, b, l, l2, l3 = sway(i); k = i - 9                                   # he does not breathe: he rocks on his bit of meadow; a flake of paint comes off and he watches it go
    fall = {0: (-15, -56), 1: (-19, -53), 2: (-25, -47), 3: (-30, -37), 4: (-33, -24), 5: (-35, -8), 6: (-35, -.5), 7: (-35, -.5), 8: (-35, -.5)}.get(k); down = 1. if 11 <= i <= 17 else 0.
    return figure(tilt=.022 * l, dent=.8 * b, gun=(7 - .3 * l2, -48 - .5 * b, .20 + .022 * l2), el=(19, -52 - .5 * b), head=(-.5 * down, .5 * down - .4 * b, .02 * l2 - .05 * down), hat=(0, .5 * (l3 > .8), .022 * l3), eyes={4: .45, 5: .1, 6: .5}.get(i, 1. - .12 * down), brow=-.5 * down, chips=((*fall, 1.9),) if fall else ())
AT = steps(BASE, None, dict(tilt=.06, dent=2, gun=(11, -47, .16), h2=25, el=(23, -52), brow=.8, head=(0, 0, .02), hat=(0, 0, -.02)), dict(x=4, tilt=.15, dent=4, gun=(15, -46, .10), h2=23, el=(27, -52), brow=1.1, head=(1, 1, .03), hat=(0, 0, -.04)), dict(x=8, tilt=.25, dent=6, sq=.97, gun=(18, -45, .02), h2=21, el=(30, -53), brow=1.3, eyes=1.1, head=(1, 1, .04), hat=(0, 0, -.06)),
    dict(x=-24, y=15, tilt=-.14, dent=-4, sq=1.05, gun=(-1, -50, .10), h2=25, el=(14, -56), head=(-1, -1, -.02), hat=(2, -4, .10), jaw=.6), dict(x=-50, y=0, tilt=-.44, dent=-7, sq=1.02, gun=(-13, -51, .30), h2=24, el=(4, -58), head=(-1, 0, .10), hat=(1, -2, -.03), jaw=1., eyes=1.15, chips=((-40, -40, 2.4), (-20, -52, 2.), (-64, -16, 2.))), dict(x=-49, tilt=-.37, dent=-5, sq=1., gun=(-9, -51, .30), el=(7, -57), jaw=.7, hat=(0, 1, -.08), chips=((-34, -24, 2.4), (-6, -40, 2.), (-74, -1, 2.))),
    dict(x=-37, y=5, tilt=-.10, dent=0, gun=(3, -49, .22), h2=27, el=(17, -53), jaw=.2, eyes=1., brow=.7, head=(0, 0, .02), hat=(0, -3, .05), chips=((-28, -1, 2.4), (8, -12, 2.), (-76, -1, 2.))), dict(x=-17, y=7, tilt=.07, dent=1, gun=(8, -48, .18), el=(20, -52), jaw=0., hat=(0, -1, -.03), chips=((-26, -1, 2.4), (10, -1, 2.))), dict(x=-4, y=0, tilt=-.04, dent=.6, gun=(7, -48, .20), el=(19, -52), brow=.3, head=(0, 0, 0.), hat=(0, 1, .03), chips=()))
def attack(i):
    if i == 0: return idle(0)
    f = figure(**AT[i])
    if i in (4, 5, 6):
        e = f.B((68, 2.4))[0]; b = f.B((36, 2))[0]; k = i - 5
        if i == 4: [f.glow(np.where(tube([(e[0] + 8, e[1] + d * .6), (e[0] + L * .5, e[1] + d - 3), (e[0] + L, e[1] + d - 9)], (1.6, 1.2, .3), 40)[0] & ~f.solid, h_, 0), SHINE) for d, h_, L in ((-6, .55, 60), (1, .9, 84), (8, .5, 56))]
        else:
            f.glow(blast(e[0] - 3, e[1], 18 - 5 * k, 1.05 - .5 * k, 4) * (~f.solid), FIRE)
            for j in range(9): a = j * tau / 9 + .2; r0 = 15 + 10 * k; f.glow(np.where(tube([(e[0] - 3 + r0 * math.cos(a), e[1] + r0 * math.sin(a)), (e[0] - 3 + (r0 + 11 - 4 * k) * math.cos(a), e[1] + (r0 + 11 - 4 * k) * math.sin(a))], (1.5, .3), 16)[0] & ~f.solid, .9 - .35 * k, 0), SHINE)
            f.smoke([(b[0] + 6 + 7 * j, b[1] - 8 - 5 * k - 3 * (j % 2), (3.6 + 1.2 * k) * (1 - .18 * j), 1.) for j in range(4)], CREAM, seed=2); dust(f, CX - 62, GROUND - 1, 7, 26, 1. - .3 * k, 2)
    if i == 9: dust(f, CX - 4, GROUND - 1, 6, 26, .6, 2)
    return f
UPRIGHT = dict(gun=(-20, -44, 1.52), h2=17, el=(8, -40), e2=(-20, -58))
CT = steps(BASE, None, dict(sq=.96, dent=2.4, gun=(7, -45, .10), head=(0, 1, .03), brow=.5, eyes=.6), dict(sq=1.01, dent=0, gun=(-3, -48, .75), h2=22, el=(14, -46), e2=(-16, -50), head=(0, 0, 0.), eyes=1., hat=(0, -1, .02)), dict(UPRIGHT, y=6, sq=1.03, dent=-1, gun=(-17, -47, 1.35), tilt=.05, hat=(0, -3, .04), brow=.8), dict(UPRIGHT, y=0, sq=1.00, dent=-2, tilt=0., head=(0, -1, -.04), hat=(0, 1, 0.), brow=1., eyes=1.1), dict(UPRIGHT, sq=1.045, dent=-2.6, head=(0, -2, -.06), hat=(0, 0, 0.)), dict(sq=1.05), dict(sq=1.045), dict(sq=1.035, head=(0, -1, -.04)), dict(sq=1.01, dent=0, gun=(-4, -48, .80), h2=22, el=(14, -46), e2=(-16, -50), head=(0, 0, 0.), brow=.5, eyes=1.), dict(sq=.99, dent=1, gun=(6, -47, .28), h2=27, el=(18, -51), e2=(-14, -46), tilt=.02, brow=.2), None)
def cast(i):                                                        # «firmes»: the lead remembers what it is for, and it shines
    if i in (0, 11): return idle(0)
    f = figure(**CT[i])
    if i == 4: dust(f, CX, GROUND - 1, 9, 34, 1., 3)
    if 4 <= i <= 8:
        k = i - 4; q = (X - CX) * .62 + (Y - GROUND + 52) * .78; s_ = -58 + 27 * k; m = f.solid & (np.abs(q - s_) < 3.2); f.ink(m, LEAD, np.full((H, W), .97), 0); m = f.solid & (np.abs(q - s_ + 7) < 1.2); f.ink(m, LEAD, np.full((H, W), .97), 0)
        g = f.solid
        for n in range(1, 8):
            z = grow(g); e = z & ~g; g = z
            if n in (3, 6): f.glow(np.where(e & (Y < GROUND - 1) & (noise(X * .16 + n * 9, Y * .16 - i * .7, 7) > (.30 if n == 3 else .44) + .05 * abs(k - 2)), .82 - .30 * (n == 6) - .08 * abs(k - 2), 0), SHINE)
        sparks(f, [(CX + 32 * math.cos(j * 2.4 + i * .6), GROUND - 50 + 52 * math.sin(j * 1.9 + i * .4), 1.3) for j in range(5)], SHINE)
    return f
HT = steps(BASE, dict(x=6, tilt=.20, dent=9, sq=.97, head=(3, 0, .14), hat=(3, -7, .16), gun=(10, -50, .55), el=(22, -54), eyes=.15, brow=-1.2, jaw=1., chips=((-22, -58, 2.6), (-32, -44, 2.2), (-26, -70, 2.))), dict(x=12, tilt=.36, dent=13, sq=.95, head=(4, 1, .22), hat=(5, -13, .30), gun=(11, -52, .70), chips=((-34, -62, 2.6), (-46, -42, 2.2), (-38, -80, 2.))), dict(x=11, tilt=.08, dent=11, sq=.96, head=(3, 1, .12), hat=(2, -4, .10), gun=(9, -48, .30), el=(21, -52), eyes=.6, jaw=.5, chips=((-46, -44, 2.6), (-60, -18, 2.2), (-54, -60, 2.))), dict(x=8, tilt=-.11, dent=8, sq=.98, head=(1, 0, 0.), hat=(0, 1, -.06), gun=(8, -48, .26), eyes=.85, brow=.6, jaw=.1, chips=((-54, -14, 2.6), (-66, -1, 2.2), (-68, -26, 2.))), dict(x=4, tilt=.05, dent=3, sq=1.01, head=(0, 0, .02), hat=(0, -2, .03), gun=(7, -48, .18), brow=1., eyes=1., jaw=0., chips=((-56, -1, 2.6), (-66, -1, 2.2), (-74, -1, 2.))), dict(x=1, tilt=-.025, dent=-1, sq=1., head=(0, 0, 0.), hat=(0, 0, -.02), gun=(7, -48, .20), el=(19, -52), brow=.6, chips=((-56, -1, 2.2),)), None)
def hurt(i): return idle(0) if i == 6 else figure(**HT[i])
DT = steps(BASE, dict(HT[0]), dict(HT[1]), dict(x=11, tilt=-.05, dent=8, sq=.99, head=(2, 0, .06), hat=(1, -2, .05), gun=(8, -48, .24), el=(20, -52), eyes=1.15, brow=-1., jaw=.5, worn=.04, chips=((-46, -30, 2.6), (-60, -1, 2.2), (-54, -40, 2.))), dict(x=10, tilt=0., dent=5, melt=.14, worn=.08, head=(1, 0, 0.), hat=(0, 0, 0.), eyes=1.15, jaw=.8, chips=((-52, -1, 2.2), (-60, -1, 2.))), dict(dent=3, melt=.30, worn=.13, head=(0, 1, -.05), gun=(7, -47, .20), eyes=1.1, chips=()), dict(dent=-2, melt=.46, worn=.18, head=(-1, 2, -.09), hat=(0, 1, -.05), gun=(6, -46, .16), jaw=.6), dict(dent=-3, melt=.60, worn=.23, head=(-1, 4, -.10), hat=(0, 2, -.06), gun=(4, -44, .12), eyes=.9, jaw=.4), dict(dent=0, melt=.74, worn=.30, head=(0, 8, -.06), hat=(0, 4, -.02), gun=(2, -40, .08), eyes=.75, brow=-.6, jaw=.2), dict(melt=.87, worn=.36, head=(1, 13, 0.), hat=(0, 5, .03), gun=(0, -34, .05), eyes=.45, heart=.3), dict(melt=.96, worn=.40, head=(2, 21, .04), hat=(0, 6, .06), gun=(-2, -26, .02), eyes=.1, jaw=0., heart=.9), dict(melt=1., worn=.42, head=(2, 24, .05), hat=(0, 6, .08), gun=(-2, -22, .02), heart=1.))
def death(i):
    f = figure(**DT[min(i, len(DT) - 1)])
    if 4 <= i <= 8: f.smoke([(CX + 10 + (j * 17 + i * 5) % 60 - 30, GROUND - 8 - ((j * 11 + i * 9) % 44), 1.6 + (j % 3) * .8, 1.) for j in range(6)], CREAM, seed=i)
    if i >= 10: sparks(f, [(CX - 26 + 13 * math.cos(j * 1.3 + i), GROUND - 11 + 8 * math.sin(j * 1.3 + i), 1.2) for j in range(4 if i < 13 else 0)], SHINE)
    f.gone = {11: .10, 12: .27, 13: .47, 14: .68, 15: .90, 16: 9}.get(i, 0); return f
CLIPS = dict(idle=(idle, 24), attack=(attack, 10), cast=(cast, 12), hurt=(hurt, 7), death=(death, 17)); STRIKES = dict(attack=[5]); VOICE, LIGHT, BITS = 'livingmail', SHINE, LEAD
