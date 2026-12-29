"""Titán de Bolsillo: he used to hold up the sky. He still does. He brings his own mountains, so that nobody gets the scale wrong."""
import kit; CANVAS = (330, 180, 206, 158); kit.canvas(*CANVAS)
from kit import *
SKIN = ramp('2a0f20', '6c2c2a', 'b25c38', 'e39852', 'ffd08c', 'fff0c4'); CURL = ramp('4a2210', 'a8651c', 'eab440', 'fff09a'); LAUREL = ramp('16402c', '46923c', 'aedb60'); CLOTH = ramp('46447a', '9a9ac8', 'dadaee', 'ffffff'); SKY = ramp('10143f', '29307c', '5a40a0', 'a4509e', 'e6748a', 'fcb878'); PEAK = ramp('1f2f42', '446478', '84a6a6', 'e6f0e6'); CARD = ramp('5e3a24', 'b07e48', 'dcb47c'); BUG = ramp('6a0c1c', 'e43a34')
STAR = ramp('5a4cc8', 'b0a0ff', 'fff0b0', 'ffffff')
PALETTE = SKIN + CURL + LAUREL + CLOTH + SKY + PEAK + CARD + BUG
#  z: his size (it was much bigger once); a1, a2: near and far arm (elbow, hand); flex: how the near arm swells; head: place and turn; f1, f2: feet; sky: where its floor is, its turn and its size; dim: how many stars have gone out
#  m1, m2: his two cardboard mountains (place, turn); bug: the ladybird; gust: how the toga flies
BASE = dict(x=0., y=0., lean=0., sq=1., wide=1., z=1., a1=((33., -49.), (25., -68.)), a2=((-32., -50.), (-24., -68.)), flex=0., grip=(1, 1), head=(-3., -48.5, 0.), f1=(-11., 0.), f2=(12., 0.), sky=(0., -71., 0., 1.), dim=0., m1=(-37., 0., 0.), m2=(41., 0., 0.), bug=(-37., -17.6), gust=0., eye=1., brow=0., grin=0., shoot=-1., t=0., shine=0., aura=0., hide=0)
def figure(**kw):
    p = dict(BASE); p.update(kw); f = Fig(); z = p['z']; at = bend(p['x'], p['y'], p['lean'], p['sq'], p['wide'], 70.); P = lambda *L: [at((q[0] * z, q[1] * z) + tuple(q[2:])) for q in L]; G = lambda *L: [(CX + q[0], min(GROUND + .5, GROUND + q[1])) + tuple(q[2:]) for q in L]; gs = p['gust']
    def mountain(q, w, h, seed, lo):                              # painted on a cereal box
        x, y, r = q; T = about((x, 0), r, (0, y)); M = lambda *L: G(*[T(v) for v in L]); D = lambda *L: G(*[T((v[0] + 2.6, v[1] - .2)) for v in L]); L = ((x - w, 0), (x - w * .52, -h * .50), (x - w * .34, -h * .46), (x - w * .02, -h), (x + w * .22, -h * .66), (x + w * .40, -h * .70), (x + w, 0))
        f.slab(D(*L), CARD, .5); f.stroke(D((x + w * .40, -h * .70), (x + w, 0)), CARD[2], .6); m = f.slab(M(*L), PEAK, .52 + lo, .5, -.2); s_ = M((x - w * .02, -h))[0]
        k = poly(M((x - w * .24, -h * .62), (x - w * .02, -h), (x + w * .18, -h * .70), (x + w * .10, -h * .60), (x + w * .02, -h * .68), (x - w * .08, -h * .54), (x - w * .15, -h * .66))) & m; f.flat(k, PEAK[3]); f.stroke(M((x - w * .02, -h * .66), (x + w * .06, -h * .4), (x - w * .04, -h * .12)), PEAK[0], .7); f.stroke(M((x - w * .5, -h * .34), (x - w * .42, -h * .12)), PEAK[0], .6); f.stroke(M((x + w * .42, -h * .5), (x + w * .5, -h * .18)), PEAK[1], .6)
        f.stroke(M((x - w + 1, -.7), (x + w - 1, -.7)), LAUREL[0], 1.); [f.flat((np.hypot(X - v[0], Y - v[1]) < 1.3) & grow(m), LAUREL[1]) for v in M(*[(x - w + 3 + 3.6 * j, -1.6 - .8 * (j % 2)) for j in range(int(w * 2 / 3.6))])]
    def ladybird(q):
        x, y = G(q)[0]; f.orb(x - 3.6, y - 2, 1.9, 1.8, SKY, -.3); m = f.orb(x, y - 2.6, 4.2, 3.4, BUG, .22)[0]; [f.flat(m & (np.hypot(X - x - a, Y - y - b) < 1.05), SKY[0]) for a, b in ((-1., -3.8), (2.2, -2.4))]
    def sky():
        ox, oy, r, k = p['sky']; o = P((ox, oy))[0]; k *= z; c, s = math.cos(r), math.sin(r); S = lambda *L: [(o[0] + (u * c - v * s) * k, min(GROUND + .5, o[1] + (u * s + v * c) * k)) + tuple(w) for u, v, *w in L]; U, V = ((X - o[0]) * c + (Y - o[1]) * s) / k, (-(X - o[0]) * s + (Y - o[1]) * c) / k
        m = poly(S(*[(33 * math.cos(a), 1 - 34 * math.sin(a)) for a in np.linspace(0, math.pi, 30)])); d = np.hypot(U / 33, (V - 1) / 34); h = np.clip(-V / 34, 0, 1); f.part(m, SKY, 1.0 - 1.12 * h ** .75 + .05 * np.sin(U * .30) * (1 - h) - .10 * (d > .93)); f.ink(m & (d > .86) & (U < -4) & (V < -9), SKY, .72 - .6 * h)      # the vault of a glass that is not there
        lit = 1 - p['dim']
        # moon, stars and one that falls
        q = S((13, -20))[0]; mo = (np.hypot(X - q[0], Y - q[1]) < 5.4 * k) & ~(np.hypot(X - q[0] - 3.2 * k * c, Y - q[1] + 1.8 * k) < 4.7 * k) & m
        if lit > .1: f.glow(np.where(mo, .9 * lit + .05, 0), STAR)
        else: f.flat(mo, SKY[2])
        for j, (a, b, n) in enumerate(((-18, -14, 1.3), (-9, -26, 1.2), (-3, -13, .9), (2, -29, .9), (-24, -9, .9), (23, -11, 1.2), (-13, -20, .9), (6, -10, .9), (20, -24, .9), (-6, -20, .85))):
            if (j * 7 % 10) / 10 >= lit: continue
            q = S((a, b))[0]; w = .75 + .25 * math.sin(tau * (p['t'] * 2 + j * .31)); dx, dy = np.abs(X - .5 - round(q[0])), np.abs(Y - .5 - round(q[1])); f.glow(np.where(m & ((dx + dy < .6) | (n > 1) & (dx + dy < 1.2) & (w > .7)), np.where(dx + dy < .6, 1., .55) * w, 0), STAR)
        if 0 <= p['shoot'] <= 1: u = p['shoot']; q0, q1 = S((-2 - 22 * u, -28 + 16 * u))[0], S((10 - 22 * u, -36 + 16 * u))[0]; m_, _, w_, d_ = tube([q0, q1], (1.2, .4), 20); f.glow(np.where(m_ & m, 1 - .7 * w_, 0), STAR)
        # clouds: the floor of the sky, where his hands go
        for a, b, n, lo in ((-26, 1, 7, -.14), (27, 0, 7, -.16), (17, -1, 6, -.06), (-15, -1, 6.4, -.02), (1, 0, 6, -.1), (-31, 3, 5, .02), (-21, 3.6, 5.4, .04), (-9, 4, 5.4, .06), (9, 3.4, 5.6, .02), (22, 3.6, 5.6, .0), (32, 3.4, 4.6, -.06)): q = S((a, b))[0]; f.orb(q[0], q[1], n * k, n * .78 * k, CLOTH, lo + .12 - .3 * p['dim'] * .5, line=CLOTH[1])
        f.sky = o
    mountain(p['m2'], 15, 25, 2, -.14)
    if not p['hide']:
        # far arm, sandals and two short legs under so much chest
        sh1, sh2 = (17, -45), (-19, -45)
        def arm(s, A, lo, fl, on):
            e, h = A; S, E, D = P(s, e, h); w = z * (1 + .0 * fl); u = ((S[0] + E[0]) / 2, (S[1] + E[1]) / 2 - 1.5 * fl * z); v = ((E[0] + D[0]) / 2, (E[1] + D[1]) / 2)
            f.limb([S, u, E, v, D], (8.6 * w, (8.4 + 3.4 * fl) * w, 6. * w, 6.6 * w, 4. * w), SKIN, lo, n=60); f.stroke([(u[0] - 4 * z, u[1] + (5 + fl) * z), (u[0] + 1 * z, u[1] + (6 + 2 * fl) * z), (u[0] + 5 * z, u[1] + 4 * z)], SKIN[1], .7); q = (E[0] * .22 + D[0] * .78, E[1] * .22 + D[1] * .78); q2 = (E[0] * .36 + D[0] * .64, E[1] * .36 + D[1] * .64); f.limb([q2, q], (6.2 * z, 5.4 * z), CURL, .04, n=14)
            f.orb(D[0], D[1], 5. * z, 4.4 * z, SKIN, lo + .08); a = -1.57 if on else math.atan2(D[1] - E[1], D[0] - E[0])
            for j in range(4): b = (j - 1.5) * 2.5; c, s_ = math.cos(a), math.sin(a); f.limb([(D[0] + (c * 1.6 - s_ * b) * z, D[1] + (s_ * 1.6 + c * b) * z), (D[0] + (c * 5 - s_ * b) * z, D[1] + (s_ * 5 + c * b) * z)], (1.6 * z, 1.4 * z), SKIN, lo + .16, n=12)
        def leg(hx_, g, lo):
            H_, (x, y) = P((hx_, -17))[0], G(g)[0]; k = ((H_[0] + x) / 2 + (-2 if hx_ < 0 else 2) * z, (H_[1] + y) / 2 - 1 * z); f.limb([H_, k, (x, y - 4 * z)], (7 * z, 6 * z, 4.2 * z), SKIN, lo, n=30); f.form([(x + 4.6 * z, y - 5 * z), (x + 5 * z, y + .5), (x - 9 * z, y + .5), (x - 10 * z, y - 2.6 * z), (x - 4 * z, y - 5.6 * z)], SKIN, 3 * z, lo + .08); f.slab([(x - 9.6 * z, y - 1), (x + 5 * z, y - 1), (x + 5 * z, y + .6), (x - 9.6 * z, y + .6)], CURL, .3); f.stroke([(x - 5 * z, y - 5 * z), (x - 3.4 * z, y - .8)], CURL[1], .8); f.stroke([(x - 4.4 * z, y - 7 * z), (x + 4.4 * z, y - 7.6 * z)], CURL[1], .8)
        arm(sh2, p['a2'], -.10, 0, p['grip'][1]); leg(8, p['f2'], -.12); leg(-7, p['f1'], .04)
        # a short tunic, all pleats
        f.form(P((-12, -27), (-15, -18), (-18 + gs * .3, -10, 1), (-9 + gs * .4, -11.6), (0 + gs * .5, -9.6), (9 + gs * .6, -11.6), (19 + gs * 1., -10, 1), (15, -18), (12, -27)), CLOTH, 6 * z, .04)
        for j, x in enumerate((-10, -3, 4, 11)): f.stroke(P((x * .8, -25), (x, -17), (x * 1.16 + gs * .5, -11.4)), CLOTH[1], .8)
        f.stroke(P((-16.4 + gs * .3, -12.4), (0 + gs * .5, -12), (17.4 + gs * .9, -12.4)), SKY[3], .9)
        # the chest: a wardrobe with two doors
        f.form(P((-20, -51), (-26, -45), (-24, -37), (-17, -30), (-12, -24), (0, -22), (12, -24), (17, -30), (24, -37), (25, -45), (19, -51), (0, -53)), SKIN, 12 * z, .04)
        f.stroke(P((-20, -39), (-11, -35.4), (-2, -38.4)), SKIN[1], .9); f.stroke(P((20, -39), (11, -35.4), (1, -38.4)), SKIN[1], .9); f.stroke(P((-.6, -46), (-.6, -38)), SKIN[1], .9); f.stroke(P((-19, -41), (-11, -37.6), (-3, -40)), SKIN[4], .6)
        for y in (-33, -29): f.stroke(P((-8, y), (-4.4, y + 1), (-1.4, y)), SKIN[1], .7); f.stroke(P((1, y), (4.4, y + 1), (8, y)), SKIN[1], .7)
        f.stroke(P((-.4, -36), (-.4, -26)), SKIN[1], .7)
        for x in (-14, 13): q = P((x, -40.4))[0]; f.flat(np.hypot(X - q[0], Y - q[1]) < 1.2 * z, SKIN[1])
        # sash over one shoulder, pinned with a brooch that says who he is
        f.form(P((10, -52), (19, -50), (14, -38), (3, -28), (-9, -23), (-13, -26), (-3, -33), (6, -42)), CLOTH, 4 * z, .10); f.stroke(P((13, -49), (8, -39), (-1, -31), (-10, -25.6)), CLOTH[1], .8); f.form(P((-13, -28), (0, -25.4), (13, -28), (13, -23.4), (0, -21), (-13, -23.4)), SKY, 3 * z, -.1); q = P((-1, -24.6))[0]; f.orb(q[0], q[1], 3.4 * z, 3. * z, CURL, .12)
        q = P((14, -47))[0]; f.orb(q[0], q[1], 3. * z, 3. * z, CURL, .16)
    if not p['hide']:
        near = lambda: arm(sh1, p['a1'], .05, p['flex'], p['grip'][0])
        near()
        # head: more jaw than skull, and more pride than both
        hx_, hy_, r = p['head']; hd = about((hx_, hy_), r); K = lambda *L: P(*[hd((hx_ + q[0], hy_ + q[1]) + tuple(q[2:])) for q in L]); g = p['grin']
        for a, b, n in ((9, -9, 4.4), (11, -4, 4), (10, 1, 3.4), (5, -12, 4.6)): q = K((a, b))[0]; f.orb(q[0], q[1], n * z, n * z, CURL, -.06)
        h = f.form(K((-9, -11), (-10.6, -4), (-13, 3), (-13, 9), (-9, 12.6), (-2, 13.4), (5, 12), (9, 7), (9, -2), (8, -11)), SKIN, 8 * z, .10)
        f.stroke(K((-5.4, 10.4), (-5, 13)), SKIN[1], .8); f.stroke(K((-11.6, 8), (-9, 10.6)), SKIN[4], .6); f.form(K((7, -4), (11.4, -5), (12, -1), (8.4, 2)), SKIN, 2 * z, .06)
        for a, w in ((-8.6, 2.5), (.8, 3.3)):
            q = K((a, -3.))[0]; f.flat((np.hypot((X - q[0]) / (w + .8) / z, (Y - q[1]) / 3.4 / z) < 1) & h, SKIN[0]); o = p['eye']
            if o > .2: f.eye(q[0], q[1], w * z, 3. * z, STAR[1:] + STAR[-1:], o, .1, SKIN[0], look=(-.8, .4), cut=h); f.flat((np.abs(X - q[0] + .9 * z) < .8 * z) & (np.abs(Y - q[1] - .3) < 1.5 * o * z) & h, SKY[0])
        b = p['brow']; f.form(K((-12.4, -8.4 + b), (-8, -9 - .6 * b), (-4, -7 + 1.4 * b), (1, -9.8 - .6 * b), (7.4, -9.2 + b), (6.4, -6.8 + b), (1, -7.4 - .3 * b), (-4, -4.8 + 1.4 * b), (-8.6, -6.6 - .3 * b), (-12, -6 + b)), CURL, 2 * z, -.12)
        f.form(K((-4.8, -4), (-2.6, 1), (-3.4, 3.4), (-7.6, 4.2), (-10.6, 3), (-8.4, .6), (-6, -4.4)), SKIN, 2 * z, .16); f.stroke(K((-9.4, 3.6), (-5.4, 4.2)), SKIN[1], .6)
        if g > .1: q = ring(K((-10.6, 5.4), (-4, 6.4), (4, 4.6), (2, 8 + g), (-3, 9.4 + 1.6 * g), (-9, 8.4 + g))) & h; f.flat(q, CLOTH[3]); f.stroke(K((-10, 6.8 + .4 * g), (-3, 7.8 + .5 * g), (3, 6 + .4 * g)), CLOTH[1], .6, q); [f.stroke(K((a, 5), (a - .2, 9 + g)), CLOTH[1], .5, q) for a in (-7.4, -4.4, -1.4, 1.4)]
        elif g < -.1: f.flat(ring(K((-9, 7), (-4, 5.6), (1, 7), (0, 10), (-4, 11 - g), (-8, 10))) & h, SKIN[0])
        else: f.stroke(K((-10.6, 7), (-6, 6.6), (0, 7), (4.4, 4.4)), SKIN[0], .9)
        for a, b_, n in ((-9, -10, 3.6), (-4.6, -12.4, 4.2), (.6, -13.2, 4.4), (5.4, -11.6, 4)): q = K((a, b_))[0]; f.orb(q[0], q[1], n * z, n * .92 * z, CURL, .10, line=CURL[0])
        for a, b_, d in ((-9.6, -8.4, 2.6), (-4.6, -9.6, 2.9), (.8, -9.8, 3.2), (6, -8.8, 3.5)): q, q2, q3 = K((a, b_), (a + 5 * math.cos(d), b_ - 2 + 5 * math.sin(d) * .5), (a + 2.4 * math.cos(d) + 1, b_ - 3)); f.form([q, q3, q2, (q[0] - 2 * z, q[1] + .6)], LAUREL, 2 * z, .16)
    if p['sky'][3] > 0: sky()
    if not p['hide']:                                              # the fingers that hold it go over the clouds
        for A, on, lo in ((p['a1'], p['grip'][0], .1), (p['a2'], p['grip'][1], -.02)):
            if on: q = P(A[1])[0]; [f.orb(q[0] + (-4.8 + 3.2 * j) * z, q[1] - (3.4 + .8 * (j in (1, 2))) * z, 2. * z, 3.1 * z, SKIN, lo + .12, line=SKIN[1]) for j in range(4)]
    mountain(p['m1'], 12, 19, 1, .06)
    if p['bug']: ladybird(p['bug'])
    if p['shine'] > 0 and not p['hide']: q = K((-7, 6))[0]; dx, dy = np.abs(X - .5 - round(q[0])), np.abs(Y - .5 - round(q[1])); k = 6 * p['shine']; f.glow(np.where((dx < .6) & (dy < k) | (dy < .6) & (dx < k), 1 - .10 * (dx + dy), 0), STAR)
    f.p = p; return f
def idle(i):
    t, b, l, l2, l3 = sway(i); k = {11: .35, 12: .85, 13: 1, 14: 1, 15: 1, 16: 1, 17: 1, 18: .8, 19: .3}.get(i, 0); m = lambda u, v: tuple(mix(u, v, k)); up = 1.2 * b      # one hand is enough: with the other he shows you why
    return figure(t=t, sq=1 + .012 * b, wide=1 + .012 * b, a1=(m((33 + .4 * b, -49), (39, -49 + .5 * l2)), m((25, -68 - .5 * up), (27, -62 + .6 * l2))), a2=(m((-32 - .4 * b, -50), (-29, -53)), m((-24, -68 - .5 * up), (-13, -69 - .5 * up))), grip=(int(k < .3), 1), flex=k * (1 + .12 * math.sin(tau * 4 * t)), head=(-3 + .5 * k, -48.5 - .4 * b - .5 * k, .02 * l2 + .10 * k),
        sky=(.8 * l2 - 5 * k, -71 - .9 * l2 - .8 * k, .025 * l3 - .05 * k, 1.), gust=1.4 * l3, eye={5: .5, 6: .1, 7: .6}.get(i, .95), grin=1.1 * k, brow=.3 - .8 * k, shine={14: .6, 15: 1, 16: .5}.get(i, 0), shoot=(i - 1) / 7 if 1 <= i <= 8 else -1, bug=(-37 + (0, .6, 1, .6)[(i // 3) % 4], -17.6 - (.8 if i % 6 == 3 else 0)))
HOLD = dict(grip=(1, 1))
AT = steps(BASE, None, dict(sq=.94, wide=1.04, sky=(1, -71, .03, 1.), brow=.8, gust=-1, head=(-3, -47, .03)), dict(x=5, sq=.86, wide=1.08, lean=4, sky=(4, -71, .12, 1.), brow=1.2, grin=0., gust=-2, head=(-2, -46, .06), eye=.8), dict(x=10, sq=.80, wide=1.11, lean=11, sky=(12, -71, .26, 1.), a1=((37, -50), (36, -68)), a2=((-28, -54), (-12, -69)), brow=1.4, eye=.7, gust=-3, f1=(-9, -4), f2=(20, 0)),
    dict(x=-28, y=24, sq=1.08, wide=.96, lean=-14, sky=(-12, -80, -.36, 1.), a1=((22, -60), (12, -78)), a2=((-34, -58), (-35, -74)), head=(-6, -50, -.08), grin=1.4, brow=1., eye=1.1, f1=(-44, -30), f2=(-14, -36), gust=8, bug=(-39, -34)), dict(x=-50, y=0, sq=.92, wide=1.04, lean=-18, sky=(-46, -35, -1.50, 1.), a1=((6, -46), (-33, -26)), a2=((-38, -56), (-41, -52)), head=(-9, -52, .02), grin=1.6, f1=(-64, 0), f2=(-26, 0), gust=6, m1=(-30, 0, .62), m2=(41, 0, .22), bug=(-22, -50)), dict(x=-48, sq=.95, lean=-15, sky=(-44, -36, -1.42, 1.), gust=-3, m1=(-30, 0, -.34), m2=(41, 0, -.14), bug=(-16, -56), grin=.8),
    dict(x=-34, y=12, sq=1.03, wide=.98, lean=-3, sky=(-14, -76, -.42, 1.), a1=((26, -56), (10, -76)), a2=((-36, -54), (-34, -68)), head=(-4, -49, .06), grin=.4, brow=.4, f1=(-44, -14), f2=(-22, -12), gust=-4, m1=(-37, 0, .16), m2=(41, 0, .06), bug=(-24, -46)), dict(x=-12, sq=.92, wide=1.04, lean=2, sky=(-2, -72, -.08, 1.), a1=BASE['a1'], a2=BASE['a2'], head=(-3, -47, .04), f1=(-22, 0), f2=(0, 0), gust=3, m1=(-37, 0, -.05), m2=(41, 0, 0), bug=(-34, -30), grin=0.), dict(x=-2, sq=1.01, wide=1., lean=0, sky=(0, -72, .05, 1.), head=(-3, -49, 0.), f1=(-12, 0), f2=(10, 0), gust=-1, m1=BASE['m1'], bug=BASE['bug'], brow=.2, eye=1.))
def attack(i):
    if i == 0: return idle(0)
    f = figure(**{**AT[i], 't': i / 10})
    if i == 4: dust(f, CX + 6, GROUND - 1, 6, 24, .8, 3)
    if i in (5, 6): x, y = f.sky; k = i - 5; f.glow(blast(x - 34 - 6 * k, y + 4, 34 + 5 * k, 1.1 - .5 * k, 3 + k) * (~f.solid), ARCANE); dust(f, x - 14, GROUND - 1, 9, 42 + 6 * k, 1.1 - .3 * k, 2)
    if i in (5, 6, 7):                                             # some stars come loose
        for j in range(8): a = 2.2 + j * .46; r_ = (44 + 5 * (j % 3)) * (1 + .28 * (i - 5)); q = (CX - 108 + r_ * math.cos(a), GROUND - 34 - r_ * .8 * math.sin(a - 1.2) + 5 * (i - 5) ** 2); dx, dy = np.abs(X - .5 - round(q[0])), np.abs(Y - .5 - round(q[1])); n = (3.4, 2.4, 1.2)[i - 5]; f.glow(np.where(~f.solid & (Y < GROUND) & ((dx < .6) & (dy < n) | (dy < .6) & (dx < n)), 1 - .14 * (dx + dy), 0), STAR)
    return f
ALL = dict(m1=(-14., -95., -.10), m2=(12., -95., .10), bug=(-15., -112.6))
CT = steps(BASE, None, dict(grip=(0, 1), a1=((36, -40), (38, -24)), a2=((-29, -53), (-11, -69)), sky=(-5, -72, -.05, 1.), head=(-2, -48, .10), brow=-.4, lean=2), dict(sq=.90, wide=1.04, lean=7, a1=((36, -34), (39, -14)), head=(0, -47, .16), m2=(43, -2, .1), gust=-2), dict(sq=.98, wide=1., lean=2, a1=((38, -58), (34, -78)), m2=(37, -78, .30), head=(-1, -49, .06), brow=0., gust=2), dict(grip=(1, 0), m2=(15, -99, .14), a1=((30, -52), (13, -69)), sky=(5, -72, .06, 1.), a2=((-37, -40), (-37, -20)), lean=-3, sq=.95, head=(-4, -47, -.08)), dict(m1=(-34, -74, -.3), m2=(14, -102, .10), bug=(-39, -92), a2=((-38, -56), (-33, -72)), sq=1., lean=0), dict(ALL, **HOLD, a1=BASE['a1'], a2=BASE['a2'], sky=(0, -71, 0., 1.), sq=.90, wide=1.05, x=1, grin=1.4, brow=-.4, head=(-3, -47, .04), aura=1., shine=1.), dict(x=-1, sq=.93, m1=(-14, -98, -.04), m2=(12, -98, .14), bug=(-15, -116), flex=.4, shine=.4), dict(x=1, sq=.90, m1=(-13, -95, -.14), m2=(13, -95, .06), bug=(-14, -112.6), aura=.8, shine=0.),
    dict(x=0, sq=1.04, wide=.98, sky=(0, -73, 0., 1.), m1=(-31, -70, -.7), m2=(35, -70, .8), bug=(-34, -98), aura=.4, flex=0., grin=.6), dict(new=1, sq=.96, wide=1.02, m1=(-37, 0, .12), m2=(41, 0, -.10), bug=(-37, -26), sky=(0, -71, -.02, 1.), grin=.3), None)
def cast(i):
    if i in (0, 11): return idle(0)
    f = figure(**{**CT[i], 't': i / 12}); u = f.p['aura']
    if u > 0:                                                      # the constellations come to see it
        for j in range(12): a = j * tau / 12 + i * .22; q = (CX + 58 * math.cos(a), GROUND - 60 - 56 * math.sin(a)); dx, dy = np.abs(X - .5 - round(q[0])), np.abs(Y - .5 - round(q[1])); n = (3.6 if (j + i) % 3 == 0 else 1.6) * u; f.glow(np.where(~f.solid & (Y < GROUND) & ((dx < .6) & (dy < n) | (dy < .6) & (dx < n)), 1 - .13 * (dx + dy), 0), STAR)
    return f
HT = steps(BASE, dict(x=8, lean=12, sq=.97, grip=(0, 0), sky=(4, -82, .20, 1.), a1=((38, -52), (47, -68)), a2=((-32, -56), (-34, -76)), head=(0, -49, .22), eye=.15, brow=-1., grin=-1.4, gust=-6, f1=(-10, -7), m1=(-37, 0, -.40), m2=(41, 0, .5), bug=(-46, -34)), dict(x=14, lean=15, sky=(8, -90, .34, 1.), head=(1, -49, .30), f1=(-5, -10), f2=(17, 0), a1=((40, -54), (50, -72)), m1=(-37, 0, -.7), m2=(41, 0, .8), bug=(-52, -44)), dict(x=13, lean=4, sq=1.01, sky=(5, -86, .10, 1.), head=(-1, -50, .12), a1=((33, -56), (30, -76)), a2=((-28, -58), (-20, -78)), f1=(0, 0), f2=(24, 0), eye=1.1, grin=-1., gust=3, m1=(-37, 0, -.2), m2=(41, 0, .3), bug=(-50, -38)), dict(HOLD, x=8, lean=0, sq=.87, wide=1.07, sky=(0, -71, .02, 1.), a1=BASE['a1'], a2=BASE['a2'], head=(-3, -47, .04), f1=(-6, 0), f2=(20, 0), eye=.8, brow=.6, grin=0., m1=(-37, 0, .16), m2=(41, 0, -.12), bug=(-43, -28)), dict(x=4, sq=.96, wide=1.02, f1=(-9, -2), f2=(16, 0), m1=(-37, 0, -.06), m2=(41, 0, .05), bug=(-39, -20), eye=.9, gust=-1), dict(new=1, x=1, sq=1.01, brow=.5, sky=(0, -71, -.02, 1.)), None)
def hurt(i): return idle(0) if i == 6 else figure(**{**HT[i], 't': i / 7})
#  it happened before: he shrinks, the sky shrinks, and only the cardboard keeps its size
def small(z, **kw): return dict(z=z, f1=(-11 * z + 6, 0), f2=(12 * z + 6, 0), x=6, lean=0, m1=BASE['m1'], m2=BASE['m2'], **kw)
DT = steps(BASE, dict(HT[0]), dict(HT[1]), dict(HT[2], bug=(-46, -30), m1=(-37, 0, -.1), m2=(41, 0, .1)), dict(HOLD, x=8, lean=0, sq=.84, wide=1.08, sky=(0, -71, .04, 1.), a1=BASE['a1'], a2=BASE['a2'], head=(-3, -47, .04), f1=(-6, 0), f2=(20, 0), eye=.7, brow=1., grin=0., dim=.2, gust=0, m1=BASE['m1'], m2=BASE['m2'], bug=(-39, -20)), small(.88, dim=.3, sq=.94, eye=1.1, brow=-.8, bug=(-37, -17.6), wide=1.), small(.70, dim=.45, grin=-1.), small(.54, dim=.55, sq=1.), small(.40, dim=.65, bug=(-30, -9)), small(.29, dim=.72, eye=1., grin=0., bug=(-24, -1)), small(.24, hide=1, sky=(0, -9, 0., 1.), dim=.80, bug=(-17, -1)), small(.24, dim=.88, bug=(-9, -1)))
def death(i):
    f = figure(**{**DT[min(i, len(DT) - 1)], 't': i / 17})
    if i == 9: dust(f, CX + 6, GROUND - 1, 6, 15, .8, 3)
    f.gone = {11: .10, 12: .27, 13: .47, 14: .68, 15: .90, 16: 9}.get(i, 0); return f
CLIPS = dict(idle=(idle, 24), attack=(attack, 10), cast=(cast, 12), hurt=(hurt, 7), death=(death, 17)); STRIKES = dict(attack=[5]); VOICE, LIGHT, BITS = 'fallenstar', STAR, SKY
