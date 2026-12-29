"""Payaso Detonador: the box is bigger than he is and the fuse is shorter than the joke. He has been told not to run with it."""
import kit; CANVAS = (300, 180, 184, 160); kit.canvas(*CANVAS)
from kit import *
FACE = ramp('4a4668', '9c96b4', 'dcd6e0', 'fffaf4'); SUIT = ramp('082236', '125470', '1f94a4', '5cd0c0', 'c4f8dc'); DOT = ramp('5c2a08', 'c06a14', 'f8b42c', 'ffee90'); HAIR = ramp('4a1008', 'a83410', 'f0701c', 'ffb45c'); NOSE = ramp('4e0a1c', 'b01c30', 'f04848', 'ffa48c'); WOOD = ramp('24121a', '5a3324', '945a30', 'c88c4c', 'eec684'); PAINT = ramp('3a0818', '8a1626', 'cc3034', 'f0685a'); SHOE = ramp('2a0c2e', '64205c', 'aa3c80', 'ec7cac'); GLOVE = ramp('5a5470', 'b4acc0', 'fcf8f4'); SPARK = ramp('6a1408', 'e2541a', 'ffae34', 'ffe88c', 'fffff0')
COAL = ramp('14101c', '322b3e', '564d62', '867c8c'); PALETTE = COAL + FACE + SUIT + DOT + HAIR + NOSE + WOOD + PAINT + SHOE + GLOVE
#  hip: where his backside is; ch: his neck; head: from the neck, turned; box: the middle of its base, turned, and how far its lid has jumped (None: there is no box any more); bk: 1 the box is behind him; e1, w1, e2, w2: elbows and wrists (None: that hand is on the box); f1, f2: feet (and how much each shoe is turned: r1, r2); fuse: how much is left; soot: how burnt he is; hair: how his two tufts lag; dyn: the stick in his hand (0 none); over: his near arm passes in front of everything; cower: he hides behind it
BASE = dict(hip=(3., -19.), ch=(1., -37.), head=(-1., -47., 0.), jaw=.4, eyes=(1., 1.), look=0., brow=0., box=(1., -62., 0., 0.), bk=0, e1=None, w1=None, e2=None, w2=None, f1=(-12., 0.), f2=(14., 0.), r1=0., r2=0., k1=(-13., -12.), k2=(15., -12.), fuse=1., lit=1., hair=0., soot=0., dyn=0, t=0., wob=0., bits=(), sticks=(), cower=0, over=0)
def figure(**kw):
    p = dict(BASE); p.update(kw); f = Fig(); F = lambda *L: [(CX + q[0], min(GROUND + .5, GROUND + q[1])) + tuple(q[2:]) for q in L]; ANY = np.ones((kit.H, kit.W), bool); hp, ch = p['hip'], p['ch']; so = p['soot']; L_ = math.hypot(ch[0] - hp[0], ch[1] - hp[1]); U = ((ch[0] - hp[0]) / L_, (ch[1] - hp[1]) / L_); N = (-U[1], U[0]); T = lambda k, v: (hp[0] + U[0] * k + N[0] * v, hp[1] + U[1] * k + N[1] * v)
    S1, S2, W1, W2, E1, E2 = T(L_ - 6, -9), T(L_ - 6, 10), p['w1'], p['w2'], p['e1'], p['e2']
    if p['box']:
        q = p['box']; c, s = math.cos(q[2]), math.sin(q[2]); on = lambda u: (q[0] + u * c, q[1] + u * s - .6)
        if W1 is None: W1 = on(-20)
        if W2 is None: W2 = on(21)
    if E1 is None: E1 = (W1[0] * .55 + S1[0] * .45 - 7, (W1[1] + S1[1]) / 2 + 2)
    if E2 is None: E2 = (W2[0] * .55 + S2[0] * .45 + 7, (W2[1] + S2[1]) / 2 + 2)
    def flame(x, y, k): f.glow(np.maximum(blast(x, y, 6.4 * k, 1.05, 3 + p['t'] * 20), np.where(np.hypot(X - x, Y - y) < 2.4 * k, 1., 0)), SPARK); sparks(f, [(x + 8 * k * math.cos(a * 1.9 + p['t'] * 40), y + 7 * k * math.sin(a * 2.3 + p['t'] * 31), 1.2) for a in range(4)], SPARK)
    def stick(x, y, a, l=15., burn=1):                               # one of the small ones
        c, s = math.cos(a), math.sin(a); Z = lambda u, v: (x + u * c - v * s, min(GROUND + .5, y + u * s + v * c)); f.limb([Z(-l / 2, 0), Z(l / 2, 0)], (3., 3.), PAINT, .10, n=16); f.stroke([Z(-l * .2, -2.6), Z(-l * .2, 2.6)], DOT[3], .9); f.stroke([Z(l * .22, -2.6), Z(l * .22, 2.6)], DOT[3], .9); q = [Z(l / 2 + 1, 0), Z(l / 2 + 4, -1.4), Z(l / 2 + 6, -4)]; f.stroke(q, FACE[1], .7, ANY, 14); burn and flame(q[-1][0], q[-1][1], .6)
    def crate():
        bx, by, a, lid = p['box']; c, s = math.cos(a), math.sin(a); o = F((bx, by))[0]; Z = lambda *L: [(o[0] + u * c - v * s, min(GROUND + .5, o[1] + u * s + v * c)) + tuple(q_) for u, v, *q_ in L]; W_, H_ = 26., 29.
        if lid > .05: f.slab(Z((-W_ + 2, -H_), (W_ + 6, -H_), (W_ + 8, -H_ - 4), (-W_ + 8, -H_ - 4)), WOOD, .06)
        f.slab(Z((W_, -H_), (W_, 0), (W_ + 8, -4), (W_ + 8, -H_ - 4)), WOOD, .30, 0, .1); f.slab(Z((-W_, -H_), (-W_, 0), (W_, 0), (W_, -H_)), WOOD, .56, .22, .12)
        for v in (-H_ * .74, -H_ * .5, -H_ * .26): f.stroke(Z((-W_, v), (W_, v)), WOOD[0], .7); f.stroke(Z((-W_, v + 1.2), (W_, v + 1.2)), WOOD[3], .45); f.stroke(Z((W_, v), (W_ + 8, v - 4)), WOOD[0], .6)
        for u, v, l in ((-14, -30, 9), (6, -21, 12), (-19, -13, 8), (9, -4, 9), (12, -30, 7)): f.stroke(Z((u, v), (u + l * .5, v + .8), (u + l, v)), WOOD[1], .45)          # the grain
        for u in (-W_, W_ - 5): f.slab(Z((u, -H_), (u, 0), (u + 5, 0), (u + 5, -H_)), WOOD, .80, .3, .12); [f.flat(np.hypot(X - q[0], Y - q[1]) < .9, WOOD[0]) for q in Z((u + 2.5, -H_ + 3), (u + 2.5, -3.4), (u + 2.5, -H_ / 2))]
        # what is in it, painted by somebody careful: a bomb that smiles
        q = Z((0, -H_ / 2 + .6))[0]; m = np.hypot(X - q[0], Y - q[1]) < 11.; f.flat(m, PAINT[2]); f.flat(m & (np.hypot(X - q[0], Y - q[1]) > 9.7), PAINT[1]); f.flat(np.hypot(X - q[0], Y - q[1] - 1) < 6.6, WOOD[0]); f.stroke(Z((3.4, -H_ / 2 - 4), (6, -H_ / 2 - 7.4), (8, -H_ / 2 - 6)), WOOD[0], 1.); [f.flat((np.abs(X - q[0] - k) < .9) & (np.abs(Y - q[1]) < 1.6), FACE[3]) for k in (-2.4, 2.)]; f.stroke(Z((-3.4, -H_ / 2 + 3.4), (0, -H_ / 2 + 5.4), (3, -H_ / 2 + 3.4)), FACE[3], .6)
        n = 0
        if lid > .05:                                               # open: it was not only clothes
            for u, h in ((-18, 9), (-10, 13), (-2, 10), (6, 14), (14, 10), (21, 8)): f.limb(Z((u, -H_ + 1), (u + 1, -H_ - h * lid)), (3.4, 3.4), PAINT, .08, n=12); f.stroke(Z((u - 2.6, -H_ - h * lid * .5), (u + 3.4, -H_ - h * lid * .5)), DOT[3], .8)
            f.slab(Z((-W_ + 6, -H_ - 15 * lid), (W_ + 4, -H_ - 21 * lid), (W_ + 10, -H_ - 4 - 21 * lid), (-W_ + 12, -H_ - 4 - 15 * lid)), WOOD, .9, .1); f.slab(Z((-W_ + 6, -H_ - 15 * lid), (W_ + 4, -H_ - 21 * lid), (W_ + 4, -H_ + 2.6 - 21 * lid), (-W_ + 6, -H_ + 2.6 - 15 * lid)), WOOD, .5)
        else: f.slab(Z((-W_, -H_), (W_, -H_), (W_ + 8, -H_ - 4), (-W_ + 8, -H_ - 4)), WOOD, .92, .1); f.stroke(Z((-W_ + 5, -H_ - 1.6), (W_ + 4, -H_ - 1.6)), WOOD[2], .5)
        if p['fuse'] > .02 and lid < .05:
            k = p['fuse']; L = Z((3, -H_ - 2), (4, -H_ - 7 * k), (9 * k, -H_ - 10 * k), (12 * k + 2, -H_ - 6 * k - 3 + 2 * p['wob'])); f.limb(L, (1.6, 1.4, 1.3, 1.2), FACE, -.1, lambda q, d: .4 * np.sin(q * 40), n=40); p['lit'] > .05 and flame(L[-1][0], L[-1][1], p['lit'])
    def shoe(q, r, lo):                                             # forty-nine, extra wide
        x, y = F(q)[0]; c, s = math.cos(r), math.sin(r); Z = lambda *L: [(x + u * c - v * s, min(GROUND + .5, y + u * s + v * c)) for u, v in L]; f.form(Z((5, -8), (7, -3), (6, .5), (-16, .5), (-20, -3), (-18, -8.4), (-11, -9.4), (-5, -6.6), (-3, -9)), SHOE, 5, lo + .08); f.stroke(Z((-18, -1), (5.6, -1)), SHOE[0], .7); f.stroke(Z((-17, -6.4), (-13, -8)), SHOE[3], .9); f.form(Z((-9, -7.6), (-6.4, -10.6), (-5, -7.6), (-3, -10.4), (-2, -7), (-5, -6)), DOT, 2, .1)
    def leg(k, q, r, lo):
        h, k, a = F((hp[0], hp[1] + 1))[0], F(k)[0], F((q[0] + math.cos(r) + 7 * math.sin(r), q[1] + math.sin(r) - 7 * math.cos(r)))[0]; f.limb([a, (a[0] - 3 * math.sin(r), a[1] + 3 * math.cos(r))], (2.6, 2.6), FACE, lo - .1, n=8); f.stroke([(a[0] - 2.4, a[1] + 1.4), (a[0] + 2.4, a[1] + 1.4)], NOSE[2], .8); m, z, d = f.limb([h, k, a], (9., 9.4, 6.4), SUIT, lo, n=40); spots(m, lo, 3); f.stroke([(a[0] - 6, a[1] + .4), (a[0], a[1] + 1.6), (a[0] + 6, a[1] + .4)], DOT[2], 1.2); shoe(q, r, lo)
    def spots(m, lo, seed):                                          # yellow, like a warning
        gx, gy = np.floor((X - CX + 300) / 9 + .5 * (np.floor((Y + 300) / 8) % 2)), np.floor((Y + 300) / 8); u, v = (X - CX + 300) / 9 + .5 * (gy % 2) - gx - .5, (Y + 300) / 8 - gy - .5; g = m & (np.hypot(u * 9, v * 8) < 2.1); f.ink(g, DOT, relief(m, 6) + lo + .1, .3)
    def arm(s, e, w, lo, back=0):
        s, e, w = F(s)[0], F(e)[0], F(w)[0]; an = math.atan2(w[1] - e[1], w[0] - e[0]); m, q, d = f.limb([s, ((s[0] + e[0]) / 2, (s[1] + e[1]) / 2 + 1), e, w], (6., 7.4, 6.8, 4.), SUIT, lo, n=50); spots(m, lo, 5); H = lambda *L: [(w[0] + x * math.cos(an) - y * math.sin(an), min(GROUND + .5, w[1] + x * math.sin(an) + y * math.cos(an))) for x, y in L]
        f.limb(H((-1, -5), (.4, 0), (-1, 5)), (2., 2.4, 2.), DOT, lo + .1, n=16); f.form(H((1, -4), (5, -5.4), (9.4, -3.4), (10, 1), (8, 4.6), (1, 4)), GLOVE, 3, lo + .12); [f.stroke(H((6, -2.6 + 2.6 * k), (9.8, -2.4 + 2.4 * k)), GLOVE[0], .5) for k in range(3)]; f.form(H((2, -4), (4, -8.4), (6.4, -7.4), (6, -4)), GLOVE, 2, lo + .14); return H((6, 0))[0], an
    if p['bk'] and p['box']: crate()
    leg(p['k2'], p['f2'], p['r2'], -.14); leg(p['k1'], p['f1'], p['r1'], .04)
    # the suit: a barrel of cloth with somebody in it
    cx, cy = ch; m = f.form(F(*[T(k, v) for k, v in ((L_ + 1, -8), (L_ - 7, -13), (L_ * .5 - 4, -17), (-3, -16.4), (-9, -9), (-9, 9), (-3, 17), (L_ * .5 - 3, 18), (L_ - 7, 14), (L_ + 1, 9))]), SUIT, 12, .06); spots(m, 0, 1); f.stroke(F(T(L_ - 4, -1), T(L_ * .5, -3), T(-8, -4)), SUIT[0], .9)
    for k in (.52, .12): q = F(T(L_ * k, -3))[0]; f.orb(q[0], q[1], 4., 3.8, NOSE, .08, tex=.5)
    def arms():
        b = arm(S2, E2, W2, -.06); a = arm(S1, E1, W1, .08); return a, b
    def head():
        hd = about((0, 0), p['head'][2], p['head'][:2]); K = lambda *L: F(*[hd(q) + tuple(q[2:]) for q in L]); j = p['jaw'] * 6; hr = p['hair']
        x, y = F((cx, cy))[0]; m = np.hypot((X - x) / (16 + 1.3 * np.cos((X - x) * 1.1)), (Y - y) / (5.4 + .9 * np.sin((X - x) * 1.1))) < 1; f.part(m, NOSE, .62 - .012 * (X - x) + .24 * np.sin((X - x) * 1.1)); f.stroke([(x - 14, y - 1), (x, y + 1), (x + 14, y - 1)], NOSE[0], .5, m, 40)
        for u, v, z in ((13, 3, 4.6), (18, -1, 5.2), (13.6, -9, 5.4), (19.4, -7, 5.), (15, -3, 5.4)): q = K((u + hr * (u - 10) * .2, v - hr * .6))[0]; f.orb(q[0], q[1], z, z, HAIR, .02, tex=.6, seed=u)
        for u, v, z in ((-13, 1, 3.6), (-16.4, -3, 3.8), (-13.4, -7, 3.6)): q = K((u + hr * .6, v - hr * .6))[0]; f.orb(q[0], q[1], z, z, WOOD, -.30, tex=.6, seed=u)          # one side has already been to an accident
        for u, v, x2, y2 in ((-16, -8, -19, -12), (-18.6, -3, -22.6, -4), (-15, 3, -18.6, 5.6)): f.stroke(K((u, v), (x2 + hr, y2)), WOOD[1], .7, ANY, 10)
        if j > .6: f.form(K((-9, 5), (-9, 10 + j), (-2, 12.4 + j), (6, 10 + j), (9, 5)), FACE, 4, -.02); f.flat(ring(K((-8.6, 4), (-8, 8.6 + j), (-2, 10.4 + j), (4, 8.4 + j), (6.6, 4))), NOSE[0]); f.form(K((-5, 8.4 + j), (-1, 6.6 + j * .7), (4, 7.6 + j * .8), (0, 10 + j)), NOSE, 2, .1, line=NOSE[1])
        h = f.form(K((-12, 1), (-10.6, -8), (-4, -13), (5, -13), (11.4, -7), (12, 2), (8, 9.4), (0, 11.6 if j <= .6 else 8), (-9, 9)), FACE, 9, .16)
        f.form(K((-6, -11), (-3, -17), (2, -18), (6, -15), (8, -10), (1, -13)), HAIR, 3, .1) if 0 else None
        for e, r_, o, s in ((-6., 3.5, p['eyes'][0], 1), (3.6, 4.3, p['eyes'][1], -1)):
            q = K((e, -3.4))[0]; dd = np.hypot(X - q[0], Y - q[1]); f.flat((np.abs(X - q[0]) < 1.2) & (np.abs(Y - q[1]) < r_ * 2.1) & h, SUIT[2]); f.flat((dd < r_ + .9) & h, SUIT[1] if so < .5 else FACE[0])
            if o < .15: f.flat((dd < r_ + .2) & h, FACE[1]); f.stroke(K((e - r_, -3), (e, -4.6), (e + r_, -3)), SUIT[0], .8); continue
            m = (np.hypot(X - q[0], (Y - q[1]) / min(1.1, o)) < r_) & h; f.glow(np.where(m, 1.02 - .1 * dd / r_, 0), SPARK); f.flat(m & (np.hypot(X - q[0] + .9 - 2. * p['look'], Y - q[1] + 1.2 * abs(p['look']) * (p['look'] < 0)) < 1.25), SUIT[0])
            f.stroke(K((e - r_, -10.4 + p['brow'] * s), (e, -11.6), (e + r_, -10.4 - p['brow'] * s)), HAIR[1], .8)
        if j <= .6: L = K((-9.6, 4.6), (-5, 8), (2, 8), (8, 3)); f.limb(L, (1.4, 2.6, 2.6, 1.2), NOSE, .1, n=40); f.stroke(K((-8, 5.6), (-4, 7.8), (2, 7.8), (6.6, 4.4)), NOSE[0], .7)
        else: m = tube(K((-9.6, 4.4), (-4, 5.4), (3, 5.2), (8, 3)), (1.6, 1.7, 1.7, 1.4), 40)[0]; f.part(m, NOSE, .62); f.teeth(K((-7.4, 6.6))[0], K((4.6, 6.2))[0], 4, 2.8, FACE, .95)
        q = K((-3.4, 1.6))[0]; f.orb(q[0], q[1], 4., 3.8, NOSE, .16); f.flat(np.hypot(X - q[0] + 1.3, Y - q[1] + 1.4) < .9, FACE[3])
    if p['cower'] or p['bk'] or not p['box']:
        head(); g = arms()
        if p['box'] and not p['bk']: crate()
    elif p['over']: head(); crate(); g = arms()
    else: g = arms(); head(); crate()
    if not p['cower'] and p['dyn']: w = g[0][0]; stick(w[0], w[1], g[0][1] - 1.57, 17.)
    if not p['bk']:                                                 # the hands that hold it up come over its edge
        for (x, y), s, held in ((W1, 1, p['w1'] is None), (W2, -1, p['w2'] is None)):
            if not held or p['cower'] or not p['box']: continue
            q = F((x, y))[0]; u = p['box'][2]; f.form([(q[0] - 4.4, q[1] - 7), (q[0] + 4.4, q[1] - 7), (q[0] + 4.6, q[1] + 1), (q[0] - 4.6, q[1] + 1)], GLOVE, 3, .12); [f.stroke([(q[0] - 2 + 2.2 * k, q[1] - 6.6), (q[0] - 2 + 2.2 * k, q[1] - 3)], GLOVE[0], .5) for k in range(3)]
    if so > .02:                                                    # what is left is charcoal, with two eyes in it
        for r in (FACE, SUIT, DOT, HAIR, NOSE, GLOVE, SHOE):
            for k, c in enumerate(r): g = f.solid & (f.rgb == np.array(c, np.uint8)).all(-1) & (noise(X * .22, Y * .22, 12) < so * (1.3 if r is not NOSE else .52)); f.rgb[g] = COAL[min(3, int(k * 4 / len(r)))]
    for x, y, a in p['sticks']: stick(CX + x, GROUND + y, a, 15.)
    for x, y, a, n in p['bits']:                                    # confetti; about one in three is a nail
        x, y = CX + x, min(GROUND - 1.2, GROUND + y)
        if n % 3 == 2: c, s = math.cos(a), math.sin(a); f.stroke([(x - 3.4 * c, y - 3.4 * s), (x + 3.4 * c, y + 3.4 * s)], FACE[1], .7, ANY, 10); f.stroke([(x - 3.4 * c - 1.6 * s, y - 3.4 * s + 1.6 * c), (x - 3.4 * c + 1.6 * s, y - 3.4 * s - 1.6 * c)], FACE[2], .7, ANY, 8)
        else: f.slab([(x - 2, y - 1.4 * math.cos(a)), (x + 2, y - 1.4 * math.cos(a + .6)), (x + 2, y + 1.4 * math.cos(a)), (x - 2, y + 1.4 * math.cos(a + .6))], (DOT, NOSE, SUIT, SHOE)[n % 4], .72)
    f.p = p; return f
def idle(i):
    t, b, l, l2, l3 = sway(i); q = sum(math.exp(-((i - m) / 1.6) ** 2) for m in (15, 19)); up = 1. if 13 <= i <= 20 else 0.          # it slides one way, he goes after it; and then he remembers the fuse
    return figure(t=t, hip=(3 + 2.6 * l2, -19 + .9 * abs(l)), ch=(1 + 3.4 * l2, -37 + .8 * abs(l) - .4 * b), head=(-1 + 3. * l2, -47 + .7 * abs(l) + .8 * up, .05 * l2 - .06 * up), box=(1 + 4.6 * l, -62 + .6 * abs(l), .085 * l2, 0.), k1=(-13 + 1.6 * l2, -12), k2=(15 + 1.6 * l2, -12), f1=(-12, 2.6 * max(0, l2 - .3) * -1), f2=(14, 0), r1=.12 * max(0, l2 - .3), jaw=.4 + .25 * up, look=-1. * up, eyes=(1., 1.) if i not in (6, 7) else (.05, .05), brow=-1.2 * up, hair=.5 * l3, wob=l3, lit=1. + .25 * q)
def behind(f, draw):                                                # light that passes at his back
    k, l, c = f.solid.copy(), f.lit.copy(), f.light.copy(); draw(); f.lit = np.where(k, l, f.lit); f.light[k] = c[k]
def party(k, x, y, n=22, w=17., s=0): return tuple((x + (w + 6 * (a % 4)) * k ** .75 * math.cos(a * 2.4 + s) * 1.3, min(-1.4, y - (20 + 8 * (a % 4)) * k * abs(math.sin(a * 1.7 + .4 + s)) * (1.9 - .55 * k) + 13 * k * k), a * 1.7 + k * 4, a) for a in range(n))
AT = steps(BASE, None, dict(hip=(5, -18), ch=(4, -35), head=(2, -45, .06), box=(7, -60, .10, 0.), e1=(-16, -28), w1=(-7, -20), dyn=1, over=1, look=-.6, brow=-.8, jaw=.2, hair=-.4, t=.1), dict(hip=(8, -17), ch=(9, -34), head=(8, -44, .12), box=(12, -59, .14, 0.), e1=(6, -22), w1=(23, -17), jaw=.7, look=0., brow=.6, hair=-.8, wob=-1, t=.2), dict(hip=(12, -19), ch=(16, -35), head=(16, -45, .20), box=(23, -60, .24, 0.), e1=(20, -20), w1=(38, -24), f1=(-14, -5), r1=.45, k1=(-5, -17), brow=1.2, hair=-1.4, wob=-2, t=.3),
    dict(hip=(-9, -18), ch=(-14, -35), head=(-19, -44, -.16), box=(-10, -60, -.20, 0.), dyn=0, e1=(-33, -28), w1=(-49, -33), f1=(-36, 0), r1=0., k1=(-29, -17), f2=(12, 0), k2=(8, -10), jaw=1.1, brow=0., eyes=(1.1, 1.1), hair=1.6, wob=2, sticks=((-76, -44, .7),), t=.4), dict(hip=(-15, -17), ch=(-20, -33), head=(-24, -43, -.10), box=(-17, -58, -.24, 0.), e1=(-39, -36), w1=(-51, -52), jaw=1.3, hair=2.2, f2=(10, -3), r2=-.3, sticks=(), bits=party(.5, -106, -20), t=.5), dict(hip=(-13, -17), ch=(-15, -34), head=(-15, -44, .16), box=(-10, -60, -.05, 0.), e1=(-34, -32), w1=(-42, -46), eyes=(.05, .05), jaw=.7, hair=2.6, f2=(10, 0), r2=0., bits=party(1.05, -106, -20), wob=-1, t=.6),
    dict(over=0, hip=(-5, -18), ch=(-3, -35), head=(-3, -45, .10), box=(8, -60, .26, 0.), e1=None, w1=None, eyes=(1.1, 1.1), look=.7, jaw=.6, hair=-1., f1=(-22, 0), k1=(-20, -13), f2=(16, -5), r2=.2, k2=(12, -16), bits=party(1.7, -106, -20), wob=-2, t=.7), dict(hip=(4, -18), ch=(6, -35), head=(5, -45, .08), box=(6, -60, -.16, 0.), eyes=(1., 1.), look=0., f1=(-12, -5), r1=-.2, k1=(-10, -15), f2=(16, 0), r2=0., k2=(16, -12), bits=party(2.1, -106, -20), wob=1.4, hair=.8, t=.85), dict(hip=(3, -19), ch=(1, -36), head=(-1, -46, .01), box=(1, -61, .04, 0.), jaw=.4, f1=(-12, 0), r1=0., k1=(-13, -12), f2=(14, 0), k2=(15, -12), bits=(), wob=-.4, hair=-.2, t=.95))
def attack(i):
    f = idle(0) if i == 0 else figure(**AT[i])
    if i == 4: behind(f, lambda: sweep(f, CX - 12, GROUND - 46, 58, 1.0, 3.2, 12, .7, SPARK))
    if i == 5: behind(f, lambda: (f.glow(blast(CX - 106, GROUND - 24, 46, 1.15, 5, .95), SPARK))); sparks(f, [(CX - 106 + 52 * math.cos(a), GROUND - 26 - 44 * abs(math.sin(a * 1.7)), 1.3) for a in range(12)], SPARK); dust(f, CX - 104, GROUND - 1, 9, 44, 1.2, 3)
    if i == 6: behind(f, lambda: f.glow(blast(CX - 106, GROUND - 32, 38, .40, 7), SPARK)); f.smoke([(CX - 106 + 14 * math.sin(a * 2.1), GROUND - 12 - 11 * a, 11 - a, 1.) for a in range(6)], SMOKE, seed=4); dust(f, CX - 104, GROUND - 2, 9, 50, .9, 3)
    if i == 7: f.smoke([(CX - 106 + 16 * math.sin(a * 2.1), GROUND - 26 - 12 * a, 7 - .8 * a, .9) for a in range(5)], SMOKE, seed=4)
    return f
HIDE = dict(cower=1, hip=(25, -14), ch=(25, -32), head=(23, -41, -.04), e1=(9, -30), w1=(10, -46), e2=(43, -31), w2=(39, -46), k1=(18, -9), f1=(14, 0), k2=(38, -9), f2=(40, 0), jaw=.1, eyes=(.05, .05))
CT = steps(BASE, None, dict(hip=(4, -17), ch=(3, -34), head=(1, -44, -.04), box=(-6, -57, -.12, 0.), jaw=.2, brow=-.8, k1=(-13, -11), t=.08), dict(hip=(9, -15), ch=(7, -31), head=(6, -43, -.08), box=(-24, -17, -.12, 0.), over=0, bk=0, jaw=.5, look=-.5, t=.17, wob=1.), dict(HIDE, box=(-21, 0, 0., 0.), eyes=(1.1, 1.1), look=0., brow=-1.2, lit=1.2, t=.25), dict(HIDE, box=(-21, -2.6, .05, 0.), fuse=.75, lit=1.5, eyes=(.05, .05), wob=-1, t=.33), dict(box=(-21, 0, 0., 0.), head=(23, -40, 0.), fuse=.55, lit=1.7, wob=1, t=.42), dict(box=(-21, -7, -.07, .55), head=(24, -38, .06), lit=0., bits=party(.6, -20, -38, 20, 12.), hair=1., t=.5), dict(box=(-21, 0, 0., .9), head=(23, -41, 0.), eyes=(1.1, .05), bits=party(1.15, -20, -38, 20, 12.), hair=.4, t=.58), dict(box=(-21, 0, 0., .35), head=(21, -44, -.05), eyes=(1.1, 1.1), brow=-1., jaw=.5, bits=party(1.7, -20, -38, 20, 12.), t=.67),
    dict(BASE, hip=(9, -15), ch=(7, -31), head=(6, -43, -.06), box=(-23, -14, -.10, 0.), fuse=.6, lit=.7, jaw=.7, bits=party(2.1, -20, -38, 20, 12.), t=.75), dict(hip=(4, -18), ch=(3, -35), head=(1, -45, -.02), box=(-1, -58, -.05, 0.), fuse=.85, lit=.9, jaw=.4, bits=(), t=.88), None)
def cast(i):
    if i in (0, 11): return idle(0)
    f = figure(**CT[i]); k = {4: .55, 5: .8, 6: 1.1, 7: .7, 8: .35}.get(i, 0)
    if k:                                                           # it was going to go off. It was only the paper
        def glare():
            q = (CX - 18, GROUND - 34); d = np.hypot(X - q[0], Y - q[1]); an = np.arctan2(Y - q[1], X - q[0]) + i * .22; f.glow(np.where(np.abs(np.sin(an * 5.5)) * d > d - 9 - d * .06, np.clip(k * (1.15 - d / 78), 0, 1) * .85, np.clip(k * (.85 - d / 50), 0, 1) * .75) * (Y < GROUND), SPARK)
        behind(f, glare); sparks(f, [(CX - 18 + 60 * math.cos(a * 1.3 + i), GROUND - 40 - 46 * abs(math.sin(a * 1.9 + i)), 1.3) for a in range(8)], SPARK)
    return f
HT = steps(BASE, dict(hip=(9, -20), ch=(13, -38), head=(16, -47, .34), box=(9, -72, .24, 0.), e1=(-6, -50), w1=(-13, -62), e2=(30, -50), w2=(38, -60), jaw=1.2, eyes=(1.15, 1.15), brow=-1.2, hair=-2., f1=(-10, -6), r1=.4, k1=(-4, -18), wob=-2, t=.1), dict(hip=(14, -20), ch=(20, -37), head=(24, -45, .48), box=(8, -82, .42, 0.), e1=(2, -52), w1=(-5, -66), e2=(38, -48), w2=(48, -56), jaw=1.4, hair=-3., f1=(-6, -11), r1=.7, k1=(1, -22), wob=-3, t=.2), dict(hip=(12, -18), ch=(13, -35), head=(13, -45, .10), box=(12, -64, .24, 0.), e1=None, w1=None, e2=None, w2=None, jaw=.8, hair=1.4, f1=(-8, 0), r1=0., k1=(-5, -12), f2=(22, 0), k2=(24, -12), wob=1, t=.35), dict(hip=(8, -17), ch=(7, -34), head=(5, -43, -.02), box=(7, -58, -.12, 0.), jaw=.2, brow=1., eyes=(.8, .8), hair=-.6, f1=(-10, 0), k1=(-10, -11), f2=(18, 0), k2=(20, -11), wob=-1, t=.5), dict(hip=(5, -18), ch=(4, -36), head=(2, -46, 0.), box=(4, -61, .06, 0.), brow=.8, eyes=(.9, .9), hair=.3, f1=(-12, 0), k1=(-12, -12), wob=.5, f2=(15, 0), k2=(16, -12), t=.7), dict(hip=(3, -19), ch=(1, -37), head=(-1, -47, 0.), box=(1, -62, -.02, 0.), brow=.4, eyes=(1., 1.), jaw=.4, hair=0., f2=(14, 0), k2=(15, -12), wob=0., t=.9), None)
def hurt(i): return idle(0) if i == 6 else figure(**HT[i])
STAND = dict(box=None, hip=(4, -19), ch=(3, -37), head=(1, -47, 0.), e1=(-20, -26), w1=(-24, -14), e2=(26, -26), w2=(30, -14), f1=(-12, 0), r1=0., k1=(-13, -12), f2=(16, 0), r2=0., k2=(17, -12), soot=1.)
DT = steps(BASE, dict(HT[0]), dict(HT[1]), dict(HT[2], fuse=.45, look=-1., brow=-1., jaw=.5, eyes=(1.15, 1.15), t=.3), dict(hip=(5, -18), ch=(4, -35), head=(1, -46, 0.), box=(3, -58, 0., 0.), fuse=.2, look=0., jaw=.8, brow=0., eyes=(1.15, 1.15), hair=0., f1=(-12, 0), k1=(-12, -12), f2=(16, 0), k2=(17, -12), lit=1.3, t=.4), dict(STAND, soot=.5, hair=3., head=(1, -48, 0.), eyes=(1.1, 1.1), jaw=1., bits=party(.6, 2, -50, 26, 24.), t=.5), dict(STAND, hair=4., eyes=(1.1, 1.1), jaw=0., bits=party(1.2, 2, -50, 26, 24.), t=.6), dict(STAND, hair=3., eyes=(.05, .05), jaw=0., bits=party(1.8, 2, -50, 26, 24.), t=.7), dict(STAND, hair=2.6, eyes=(1.1, 1.1), jaw=.6, head=(1, -46.4, -.03), bits=party(2.2, 2, -50, 26, 24.), t=.75),
    dict(STAND, hip=(4, -17), ch=(15, -31), head=(20, -40, .62), eyes=(1.1, .05), jaw=.1, hair=3., e1=(-4, -32), w1=(-16, -36), e2=(30, -22), w2=(38, -14), f1=(-18, -4), r1=.8, k1=(-10, -18), f2=(-2, -1), r2=.4, k2=(6, -13), bits=party(2.3, 2, -50, 26, 24.), t=.8), dict(STAND, hip=(0, -10), ch=(18, -11), head=(29, -13, 1.36), eyes=(.05, .05), jaw=0., hair=2., e1=(8, -22), w1=(-4, -24), e2=(16, -5), w2=(4, -4), f1=(-27, -7), r1=1.45, k1=(-15, -14), f2=(-22, -7), r2=1.3, k2=(-12, -9), bits=party(2.35, 2, -50, 26, 24.), t=.85))
def death(i):
    f = figure(**DT[min(i, len(DT) - 1)]); q = (CX + 2, GROUND - 52)
    if i == 4: behind(f, lambda: f.glow(blast(q[0], q[1], 80, 1.2, 5, .85), SPARK)); sparks(f, [(q[0] + 78 * math.cos(a * 1.1), q[1] - 58 * math.sin(a * 1.9), 1.4) for a in range(14)], SPARK)
    if i == 5: behind(f, lambda: f.glow(blast(q[0], q[1] - 8, 66, .45, 7, .85), SPARK)); f.smoke([(q[0] + 34 * math.cos(a * 1.9), q[1] - 14 - 24 * abs(math.sin(a * 1.3)), 15 - .8 * a, 1.) for a in range(8)], SMOKE, seed=4); dust(f, CX, GROUND - 1, 10, 58, 1.2, 3)
    if i == 6: f.smoke([(q[0] + 30 * math.cos(a * 1.9), q[1] - 30 - 22 * abs(math.sin(a * 1.3)), 11 - .9 * a, .95) for a in range(7)], SMOKE, seed=4)
    if i == 7: f.smoke([(CX - 14 - 6 * a, GROUND - 40 - 3 * a, 3.4 + .8 * a, 1.) for a in range(3)], SMOKE, seed=6)
    if 7 <= i <= 10: f.smoke([((CX + (2 if i == 7 else 20 if i == 8 else 34)) + 3 * math.sin(a * 1.7 + i), GROUND - (62 if i == 7 else 56 if i == 8 else 24) - 7 * a, 3.6 - .5 * a, .9) for a in range(5)], SMOKE, seed=8)
    if i == 9: dust(f, CX + 6, GROUND - 1, 8, 42, .8, 4)
    f.gone = {11: .10, 12: .27, 13: .47, 14: .68, 15: .90, 16: 9}.get(i, 0); return f
CLIPS = dict(idle=(idle, 24), attack=(attack, 10), cast=(cast, 12), hurt=(hurt, 7), death=(death, 17)); STRIKES = dict(attack=[5]); VOICE, LIGHT, BITS = 'bomb', SPARK, NOSE
