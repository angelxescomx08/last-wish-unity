"""Genio Quemado: three thousand years granting wishes and not one day off. There are three left, and they are all his."""
import kit; CANVAS = (320, 200, 200, 178); kit.canvas(*CANVAS)
from kit import *
ASH = ramp('1b1a30', '46466a', '7d7e9c', 'b6b4c4', 'e9e4e2'); CHAR = ramp('0c0914', '221a2a', '40313f'); COPPER = ramp('1f0e1c', '55253a', '9a4a40', 'd88a55', 'fbd29a'); VEST = ramp('240830', '5e164e', 'a82a5e', 'e8646e'); GOLD = ramp('4a2a10', 'a86c1e', 'ecb83e', 'fff2a6'); HAZE = ramp('2a273a', '464258', '6b667e', '9a94a8'); LEAF = ramp('1c5a50', '58c49c')
PALETTE = ASH + CHAR + COPPER + VEST + GOLD + HAZE + LEAF
#  lamp: where it is, its turn and how swollen; sp, wd: the genie's spine from the mouth of the lamp to the neck, and how wide he is along it; head: place, turn, size
#  deep: he is going down the mouth of the lamp, so the lamp hides his chin
#  a1, a2: near and far arm (shoulder, elbow, hand); fs1, fs2: size of each hand; n1: fingers up on the near hand (-1 a fist); lid: None on his head like a cap, or its place and turn; heat: how alive the embers are; gems: how many wishes are lit; cup: the drink
BASE = dict(lamp=(0., 0., 0., 0.), sp=((8., -26.), (17., -40.), (8., -53.), (-6., -58.)), wd=(9., 17., 16., 11.), head=(-17., -70., -.10, 1.), a1=((13., -56.), (31., -47.), (35., -31.)), a2=((-12., -54.), (-34., -37.), (-31., -57.)), fs1=1., fs2=1., n1=0, r1=1.5, eye=.42, brow=0., jaw=0., lid=None, heat=.6, gems=1, cup=0., inside=0, heap=0., embers=(), puff=(), t=0., halo=0., deep=0)
def figure(**kw):
    p = dict(BASE); p.update(kw); f = Fig(); lx, ly, lr, lb = p['lamp']; T = about((4, 0), lr, (lx, ly)); G = lambda *L: [(CX + q[0], min(GROUND + .5, GROUND + q[1])) + tuple(q[2:]) for q in L]
    L_ = lambda *L: G(*[T(((q[0] - 4) * (1 + lb) + 4, q[1] * (1 + lb * .8)) + tuple(q[2:])) for q in L]); ht = p['heat']
    def grain(m, fn):
        out = np.zeros((H, W)); ys, xs = np.where(m.any(1))[0], np.where(m.any(0))[0]
        if len(ys): q = slice(ys[0], ys[-1] + 1), slice(xs[0], xs[-1] + 1); out[q] = fn(q)
        return out
    def burn(m, ox, oy, k=1., s=0):                               # what is left of the fire: it runs under the ash like in a log
        if ht < .04: return
        n = grain(m, lambda q: np.abs(noise((X[q] - ox) * .105 + 40 + s, (Y[q] - oy) * .13 + 9 * s, 14) - .5)); g = m & (n < .030 * k) & f.solid; e = grow(g) & m & ~g; f.flat(e, CHAR[1]); v = grain(m, lambda q: noise((X[q] - ox) * .08 + s, (Y[q] - oy) * .08 - p['t'] * 3, 15)); f.glow(np.where(g, np.clip(ht * (.42 + .95 * v), 0, 1), 0), FIRE)
    # the lamp, in one piece with its foot and its spout: once it was the good silver
    H_ = L_((36, -26), (45, -33), (53, -27), (49, -15), (36, -11)); f.limb(H_, (2.4, 2.8, 2.8, 2.6, 2.), COPPER, -.04, n=50); q = L_((48, -34))[0]; f.orb(q[0], q[1], 3., 2.6, COPPER, .1)
    f.form(L_((-4, -28), (8, -31), (20, -28), (8, -24)), CHAR, 2, -.2)
    def lid(o, r, k=1.):
        K = lambda *L: [(o[0] + (u * math.cos(r) - v * math.sin(r)) * k, min(GROUND + .5, o[1] + (u * math.sin(r) + v * math.cos(r)) * k)) + tuple(z) for u, v, *z in L]
        f.form(K((-13, 0, 1), (-11.6, -5), (-6, -9), (0, -10), (6, -9), (11.6, -5), (13, 0, 1), (0, 2.6)), COPPER, 4, .08); f.stroke(K((-12, -1.4), (0, 1), (12, -1.4)), GOLD[2], .8); f.stroke(K((-7, -6.6), (-1, -8.2)), COPPER[4], .8); f.form(K((-2, -9), (-3, -12), (0, -16, 1), (3, -12), (2, -9)), GOLD, 2, .06)
        for a, b in ((-4, -4), (5, -5)): z = K((a, b))[0]; f.flat((np.hypot((X - z[0]) / 2.6, (Y - z[1]) / 1.3) < 1) & f.solid, COPPER[1])
        return K
    hx_, hy_, hr, hk = p['head']; ho = G((hx_, hy_))[0]; ch, sh = math.cos(hr), math.sin(hr); K = lambda *L: [(ho[0] + (q[0] * ch - q[1] * sh) * hk, min(GROUND + .5, ho[1] + (q[0] * sh + q[1] * ch) * hk)) + tuple(q[2:]) for q in L]
    def hand(o, a, k, n, lo, r=ASH):                               # a hand with its fingers: n of them up, -1 a fist, 0 it hangs
        c, s = math.cos(a), math.sin(a); Q = lambda *L: [(o[0] + (u * c - v * s) * k, min(GROUND + .5, o[1] + (u * s + v * c) * k)) + tuple(z) for u, v, *z in L]
        if n < 0:
            m = f.form(Q((-5, -5), (2, -7), (9, -6), (11, 0), (9, 6), (2, 7), (-5, 5)), r, 5 * k, lo); [f.limb(Q((3.6, -5 + 3.4 * j), (9.6, -5.2 + 3.5 * j), (10, -5 + 3.4 * j)), (2.2 * k, 2.5 * k, 2. * k), r, lo + .1, n=16) for j in range(4)]; f.limb(Q((-1, 5), (4, 6.4), (8, 3)), (2.2 * k, 2.3 * k, 1.8 * k), r, lo + .16, n=16); burn(m, *o, 1.2, 3); return
        m = f.form(Q((-4, -3.6), (2, -5), (6, -4), (6, 4), (2, 5), (-4, 3.6)), r, 4 * k, lo)
        for j in range(4):
            v = -3.6 + 2.5 * j; up = j < n if n else True; L = ((5, v), (9, v * 1.2), (13, v * 1.5)) if n and up else ((4.4, v), (7.6, v * 1.1), (5.6, v * .9)) if n else ((5, v), (9, v * 1.1 + 1), (12, v * 1.1 + 3.4)); f.limb(Q(*L), (1.9 * k, 1.7 * k, 1.2 * k), r, lo + .1, n=16)
        f.limb(Q((0, 4), (4, 7), (7, 6.6)), (1.9 * k, 1.7 * k, 1.2 * k), r, lo + .12, n=14)
    def arm(A, k, lo, n, a, s):
        S, E, D = G(*A); u = ((E[0] * .3 + D[0] * .7), (E[1] * .3 + D[1] * .7)); kk = .6 + .4 * k
        m = f.limb([S, ((S[0] + E[0]) / 2, (S[1] + E[1]) / 2 - 1), E, u, D], (7.4, 6.2, 5.4 * kk, 5.2 * k, 3.6 * k), ASH, lo, n=50)[0]; burn(m, *E, 1., s); f.limb([u, ((u[0] + D[0]) / 2, (u[1] + D[1]) / 2)], (5.2 * k, 4.6 * k), GOLD, .02, n=12); hand(D, a, k, n, lo + .04); return S
    S = G(*p['sp']); sm = S[2]
    if not p['inside']:
        a2 = p['a2']; ang2 = math.atan2(a2[2][1] - a2[1][1], a2[2][0] - a2[1][0])
        # his bulk: smoke below, ash above
        m, q, d = f.limb(S, p['wd'], ASH, -.02, n=70); body = m; low = m & (q < .16); f.ink(low, HAZE, .25 + 1.6 * q); burn(m & (q > .12), *sm, 1.1, 1)
        w = p['wd']; c1, c2, c3 = curve(S, .30), curve(S, .55), curve(S, .97); a = math.atan2(c3[1] - c1[1], c3[0] - c1[0]); nx, ny = -math.sin(a), math.cos(a)
        # waistcoat, singed at the hem
        t_ = np.linspace(.40, 1., 9); up = [curve(S, k) for k in t_]; wd_ = np.interp(t_, np.linspace(0, 1, len(w)), w); sd = []
        for sg in (-1, 1):
            O = [(u[0] + sg * nx * (v + 1), u[1] + sg * ny * (v + 1)) for u, v in zip(up, wd_)]; I = [(u[0] + sg * nx * v * (.52 + .10 * math.sin(j * 2.2)), u[1] + sg * ny * v * (.52 + .10 * math.sin(j * 2.2))) for j, (u, v) in enumerate(zip(up, wd_))]
            z = poly(O + I[::-1]) & grow(body); f.part(z, VEST, relief(z | body, 9) + .04); f.stroke(I, GOLD[2], .8); e = [O[0], ((O[0][0] + I[0][0]) / 2, (O[0][1] + I[0][1]) / 2), I[0]]; f.stroke(e, CHAR[0], 1.3); f.glow(np.where(tube(e, (.7, .7), 20)[0] & f.solid & (noise(X * .5, Y * .5, 3) > .4), ht * .9, 0), FIRE)
        n0 = curve(S, .36); n0 = (n0[0] - nx * w[1] * .3, n0[1] - ny * w[1] * .3); f.flat(np.hypot((X - n0[0]) / 1.4, (Y - n0[1]) / 2) < 1, CHAR[0])
        arm(a2, p['fs2'], -.10, -1, ang2, 5)
    if p['deep']: face(f, p, K, S, hk, burn, ht, lid, hr)
    # foot, belly and spout
    f.form(L_((-10, -5), (-14, .5, 1), (22, .5, 1), (18, -5), (4, -8)), COPPER, 4, -.10); f.stroke(L_((-12, -1), (20, -1)), COPPER[3], .6)
    s_ = f.limb(L_((-14, -14), (-26, -14), (-35, -23), (-42, -34), (-53, -39)), (8.4, 6.8, 4.8, 3.6, 3.4), COPPER, .02, n=60)[0]; z = L_((-54, -39.4))[0]; f.orb(z[0], z[1], 2.6, 4.6, COPPER, .1, rot=.4 + lr); f.flat(np.hypot((X - z[0] + .6) / 1.7, (Y - z[1]) / 3.2) < 1, CHAR[0]); f.glow(np.where(np.hypot((X - z[0] + .6) / 1.7, (Y - z[1]) / 3.2) < 1, .25 + .6 * ht, 0), FIRE)
    m = f.form(L_((-22, -14), (-17, -23), (-6, -28), (8, -26), (22, -28), (33, -23), (38, -15), (30, -7), (16, -4), (-4, -4), (-16, -7)), COPPER, 12, .04, .12, 3)
    f.form(L_((-6, -27.6), (8, -25.4), (22, -27.6), (23, -31), (8, -28.6), (-7, -31)), GOLD, 2, .04)
    f.stroke(L_((-20, -17), (-4, -20.4), (14, -20.4), (36, -17)), GOLD[2], .8); f.stroke(L_((-18.6, -9), (-2, -6.6), (16, -6.6), (34, -9.4)), GOLD[1], .8)
    n = grain(m, lambda q: noise((X[q] - CX) * .11 + 3, (Y[q] - GROUND) * .16, 21)); so = m & (n > .60) & (f.rgb != np.array(GOLD[2], np.uint8)).any(-1); f.ink(so, COPPER[:3], relief(m, 12) * .8 - .1 + .9 * (.66 - n)); f.ink(s_ & (X < L_((-37, 0))[0][0]) & (noise(X * .3, Y * .3, 5) > .42), COPPER[:3], .5 + .02 * (Y - GROUND + 34)); z = L_((27, -21))[0]; f.stroke([(z[0] - 3, z[1] - 1), (z[0], z[1] + 2.4), (z[0] + 3.4, z[1] + 1.4)], COPPER[0], .8); f.stroke([(z[0] - 2, z[1] + 1.6), (z[0], z[1] + 4), (z[0] + 3, z[1] + 3)], COPPER[4], .6)
    for k in range(3):                                            # three wishes set in the belly of the lamp
        z = L_((-7 + 12 * k, -13.4))[0]; f.orb(z[0], z[1], 4.2, 4.4, GOLD, .02); g = np.hypot(X - z[0], Y - z[1]) < 2.9
        if k < p['gems']: f.glow(np.where(g, 1.05 - .16 * np.hypot(X - z[0] + .8, Y - z[1] + .8), 0), FIRE)
        else: f.flat(g, CHAR[1]); f.flat(g & (np.hypot(X - z[0] + 1, Y - z[1] + 1.2) < .9), VEST[2])
    if p['heap'] > 0:                                              # what is left of him, on the lamp and around it
        k = p['heap']; f.form(L_((-10 - 3 * k, -26), (-3, -30 - 7 * k), (6, -33 - 13 * k), (14, -31 - 9 * k), (25 + 2 * k, -26), (8, -24)), ASH, 6, -.04, .3, 2)
        for x, w_ in ((-26, 13), (34, 15)): z = G((x + lx, 0))[0]; f.form([(z[0] - w_, z[1] + .5), (z[0] - w_ * .4, z[1] - 5.4), (z[0] + 1, z[1] - 7), (z[0] + w_ * .6, z[1] - 3.4), (z[0] + w_, z[1] + .5)], ASH, 5, -.08, .3, 5)
    if not p['inside'] and not p['deep']: face(f, p, K, S, hk, burn, ht, lid, hr)
    if p['lid'] is not None: lo_ = G(p['lid'][:2])[0]; lid(lo_, p['lid'][2])
    if p['inside'] == 2:                                           # two eyes in the slit
        for u, w_ in ((1, 3), (12, 3.8)): z = L_((u, -29.6))[0]; f.eye(z[0], z[1], w_, 3.2, FIRE[2:] + FIRE[-1:], p['eye'], 0., CHAR[0], look=(-.8, 0))
    if not p['inside']: arm(p['a1'], p['fs1'], .06, p['n1'], p['r1'], 7); s1 = G(p['a1'][0])[0]; f.form([(s1[0] - 7.6, s1[1] + 4), (s1[0] - 5, s1[1] - 6), (s1[0] + 3, s1[1] - 7.4), (s1[0] + 8.4, s1[1] - 1), (s1[0] + 4, s1[1] + 5)], VEST, 4, .14); f.stroke([(s1[0] - 6.4, s1[1] + 3.6), (s1[0] + 2, s1[1] + 4.4), (s1[0] + 7.4, s1[1] - .6)], GOLD[2], .8)
    if p['cup'] > 0: z = G(p['a1'][2])[0]; x, y = z[0] - 1, z[1] - 8; f.slab([(x - 5, y - 9), (x + 5, y - 9), (x + 1, y), (x - 1, y)], LEAF, .75); f.slab([(x - 4, y - 9), (x + 4, y - 9), (x + 2, y - 5), (x - 2, y - 5)], VEST, .8); f.limb([(x + 1, y - 7), (x + 5, y - 17)], (.8, .8), GOLD, .2, n=16); f.form([(x - 1, y - 14, 1), (x + 3, y - 19.4), (x + 10, y - 17.4), (x + 11, y - 12, 1), (x + 5, y - 14.6)], VEST, 2, .25)
    if p['halo'] > 0: c = L_((6, -22))[0]; d = np.hypot((X - c[0]) / 1.35, Y - c[1]); ray = noise((np.arctan2(Y - c[1], X - c[0]) + 7) * 5 + p['t'] * 6, 0 * X, 8); f.glow(np.where(~f.solid & (Y < GROUND), p['halo'] * np.clip(1.05 - d / 40, 0, 1) * np.where(ray > .5, .74, .40) * (Y < c[1] + 14) * (BAYER < 1.25 - d / 38 + .2 * (ray > .5)), 0), FIRE)
    if p['embers']: sparks(f, [(CX + x, GROUND + y, k) for x, y, k in p['embers']])
    if p['puff']: f.smoke([(CX + x, GROUND + y, r, k) for x, y, r, k in p['puff']], HAZE, seed=2)
    f.p = p; f.top = K((0, -30))[0]; return f
def face(f, p, K, S, hk, burn, ht, lid, hr):
    j = p['jaw']; f.limb([S[3], K((2, 9))[0]], (8 * hk ** .5, 7.4 * hk), ASH, -.14, n=16)
    f.form(K((9, -6), (19, -12), (23, -10, 1), (17, 0), (10, 5)), ASH, 3, -.02); z = K((14.6, 3))[0]; f.flat(np.abs(np.hypot((X - z[0]) / hk, (Y - z[1] - 3 * hk) / hk) - 3.) < .8, GOLD[2])
    f.form(K((-15, 5), (-15, 10 + 4 * max(0, j)), (-9, 14.6 + 7 * max(0, j)), (1, 15.6 + 6 * max(0, j)), (10, 12 + 3 * max(0, j)), (13, 3)), ASH, 6 * hk, -.03)
    h = f.form(K((-14.6, 0), (-15, -8), (-10, -15), (0, -18), (10, -15), (14.6, -6), (14, 3), (9, 9), (-1, 10), (-11, 8)), ASH, 9 * hk, .08); burn(h, *K((0, 0))[0], .8, 2)
    if j > .15: f.flat(ring(K((-11, 7), (-2, 8), (6, 7), (4, 10 + 6 * j), (-3, 12 + 6.6 * j), (-9, 10 + 5 * j))), CHAR[0]); z = K((-3, 10 + 5 * j))[0]; f.glow(np.where(ring(K((-11, 7), (-2, 8), (6, 7), (4, 10 + 6 * j), (-3, 12 + 6.6 * j), (-9, 10 + 5 * j))), np.clip(.9 * ht * (1.3 - np.hypot(X - z[0], Y - z[1]) / (9 * hk)), 0, 1), 0), FIRE); f.teeth(K((-9, 7.4))[0], K((4, 7.6))[0], 4, 3. * hk, ASH, .95)
    elif j < 0: f.stroke(K((-11.4, 7.6), (-7, 11), (0, 11.6), (6.4, 7.4)), CHAR[0], 1.); f.stroke(K((7.4, 6), (6.4, 9)), CHAR[1], .7)
    else: f.stroke(K((-10, 11), (-6, 9), (-1, 8.8), (5, 11.4)), CHAR[0], 1.); f.stroke(K((-6, 13.4), (-1, 13)), ASH[1], .7)
    for e, w, s in ((-9, 4.2, .12), (3, 5.2, -.12)):              # tired: a lid that weighs and a bag that could carry coal
        z = K((e, -3))[0]; f.flat((np.hypot((X - z[0]) / (w + 1) / hk, (Y - z[1]) / 4.6 / hk) < 1) & h, CHAR[1]); f.eye(z[0], z[1] + (1.6 - 1.6 * min(1, p['eye'])) * hk, w * hk, 4. * hk, FIRE[1:], p['eye'], (s + (.45 if e < 0 else -.45) * p['brow']) + hr * .6, CHAR[0], look=(-1.2, .6), cut=h)
        if p['eye'] > .3: f.flat((np.abs(X - z[0] + 1.4 * hk) < .8 * hk) & (np.abs(Y - z[1] - .8) < 1.9 * p['eye'] * hk) & h, CHAR[0])
        o = min(1.2, p['eye']); f.form(K((e - w - 1, -3.4 - 1.6 * o), (e - w * .5, -8.4), (e + w * .6, -8.6), (e + w + 1.2, -3.8 - 1.4 * o), (e, -3.4 - 3.2 * o)), ASH, 2, .12); f.stroke(K((e - w, 1), (e, 3), (e + w, .8)), CHAR[2], .9, h); f.stroke(K((e - w + 1, 3), (e + .4, 4.8), (e + w - 1.4, 3)), ASH[1], .6, h)
        b = p['brow']; f.form(K((e - w - 2, -9 - (b if e < 0 else -b)), (e, -12.4 + .4 * b), (e + w + 2, -8.4 + (b if e < 0 else -b) * 1.2), (e + w, -6.8 + (b if e < 0 else -b) * 1.2), (e, -9.6), (e - w - 1, -7.2 - (b if e < 0 else -b))), CHAR, 2, .1)
    f.form(K((-5, -3), (-2.4, 2), (-2, 6.4), (-7, 8.4), (-13, 7.6), (-14, 4), (-10, 1), (-8, -4)), ASH, 4, .14); z = K((-9.6, 7))[0]; f.flat((np.abs(X - z[0]) < 1.4) & (np.abs(Y - z[1]) < .7), CHAR[1])
    if p['lid'] is None: o = K((3, -13))[0]; lid(o, hr + .22, hk ** .6)
def wisp(f, t, k=1.):                                             # the smoke of a match that has just been blown out
    x, y = f.top; f.smoke([(x + 3.4 * math.sin(tau * (q * .9 + t)) * q, y + 5 - 24 * q, k * (1.5 + 2.6 * math.sin(math.pi * q)), .95) for q in np.linspace(.05, 1, 8)], HAZE, seed=2)
def idle(i):
    t, b, l, l2, l3 = sway(i); k = {8: .25, 9: .7, 10: 1, 11: 1, 12: 1, 13: 1, 14: 1, 15: .75, 16: .35, 17: .1}.get(i, 0); z = {19: .3, 20: .8, 21: 1, 22: .5}.get(i, 0); m = lambda u, v: tuple(mix(u, v, k))      # three wishes, he counts them for you; and then he nods off on his own fist
    f = figure(t=t, sp=((8, -26), (17 + .8 * l, -40 - .4 * b), (8 + .6 * l2, -53 - 1. * b + .6 * z), (-6 + .4 * l2, -58 - 1.2 * b + 1.6 * z)), wd=(9, 17 + .5 * b, 16 + .5 * b, 11), head=(-17 + .3 * l2, -70 - .9 * b + 2.6 * z, -.10 - .10 * z + .015 * l3, 1.), a1=(m((13, -56 - b), (14, -57 - b)), m((31 + .4 * l, -47 - .6 * b), (37, -49)), m((35 + .5 * l2, -31 + .6 * l2), (41 + .6 * l, -66))),
        a2=((-12, -54 - .8 * b), (-34, -37), (-31, -57 - .4 * b + 2. * z)), n1=(3 if i < 13 else 2) if k > .6 else 0, r1=1.5 - 3.05 * k + .06 * l3, eye={18: .3, 19: .16, 20: .1, 21: .1, 22: .5}.get(i, .42 + .1 * k), brow=.3 * k, heat=.55 + .18 * math.sin(tau * 2 * t), embers=tuple((-6 + 40 * math.sin(j * 2.4) * .8 + 3 * math.sin(tau * (t + j * .3)), -44 - 58 * ((t + j / 5) % 1), .75 * (1 - (t + j / 5) % 1) + .1) for j in range(5)))
    wisp(f, t); return f
AT = steps(BASE, None, dict(sp=((8, -26), (20, -40), (19, -56), (8, -63)), head=(-3, -76, .10, 1.), a1=((25, -59), (46, -58), (46, -76)), a2=((-2, -60), (-22, -50), (-26, -36)), n1=-1, r1=-1.4, fs1=1.25, eye=.75, brow=.6, heat=.8, lamp=(0, 0, .03, 0)), dict(sp=((8, -26), (25, -39), (31, -55), (22, -66)), head=(12, -80, .22, 1.), a1=((37, -61), (60, -68), (57, -90)), a2=((10, -64), (-10, -60), (-24, -52)), fs1=1.6, r1=-1.9, eye=.9, brow=1., heat=1., lamp=(2, 0, .10, .02), jaw=.3), dict(sp=((9, -26), (30, -38), (41, -52), (35, -66)), wd=(9, 16, 16, 12), head=(26, -82, .30, 1.), a1=((50, -60), (75, -64), (76, -90)), a2=((22, -66), (2, -70), (-14, -66)), fs1=2., r1=-2.1, heat=1.2, lamp=(4, -1, .20, .04), jaw=.5),
    dict(sp=((7, -26), (10, -66), (-10, -88), (-32, -86)), wd=(7, 11, 14, 12), head=(-46, -92, -.16, 1.1), a1=((-24, -88), (-46, -116), (-82, -112)), a2=((-34, -78), (-18, -62), (-2, -66)), fs1=2.4, r1=-3.5, eye=1.1, jaw=1., lamp=(-2, 0, -.10, -.04)), dict(sp=((5, -26), (-4, -60), (-34, -78), (-60, -74)), wd=(7, 10, 14, 12), head=(-73, -90, -.04, 1.12), a1=((-50, -66), (-88, -58), (-118, -30)), a2=((-60, -62), (-50, -42), (-64, -30)), fs1=2.5, r1=1.75, eye=1.15, jaw=1.2, lamp=(-6, 0, -.16, -.06)), dict(sp=((6, -26), (-1, -56), (-28, -71), (-52, -69)), head=(-64, -84, .02, 1.1), a1=((-44, -61), (-84, -55), (-114, -28)), fs1=2.3, jaw=.5, eye=.8, heat=.9, lamp=(-4, 0, -.06, 0)),
    dict(sp=((8, -26), (12, -46), (-6, -60), (-24, -62)), wd=(8, 14, 15, 11), head=(-36, -76, .02, 1.03), a1=((-14, -58), (-44, -48), (-66, -34)), a2=((-32, -52), (-40, -38), (-28, -30)), n1=0, fs1=1.5, r1=1.7, eye=.5, brow=.2, jaw=0., heat=.6, lamp=(-1, 0, .03, 0)), dict(sp=((8, -26), (16, -41), (4, -55), (-12, -59)), wd=BASE['wd'], head=(-24, -70, -.02, 1.), a1=((8, -58), (24, -46), (12, -30)), a2=((-18, -54), (-35, -37), (-32, -50)), fs1=1.1, r1=1.9, eye=.3, lamp=(0, 0, 0, 0)), dict(BASE, a1=((12, -56), (32, -46), (33, -30)), eye=.35, heat=.5))
def attack(i):
    if i == 0: return idle(0)
    f = figure(**{**AT[i], 't': i / 10})
    if i in (1, 9): wisp(f, i / 10)
    if i == 4: sweep(f, CX - 4, GROUND - 74, 92, 5.6, 3.65, 26, .95, FIRE)
    if i == 5: sweep(f, CX - 24, GROUND - 68, 104, 4.25, 2.95, 26, .8, FIRE); f.glow(blast(CX - 122, GROUND - 8, 33, 1.1, 3, .72) * (~f.solid), FIRE); dust(f, CX - 116, GROUND - 1, 10, 42, 1.2, 2, HAZE); sparks(f, [(CX - 120 + 38 * math.cos(j * 1.3), GROUND - 16 - 30 * abs(math.sin(j * 2.2)), 1.2) for j in range(8)])
    if i == 6: f.glow(blast(CX - 122, GROUND - 6, 27, .55, 4, .6) * (~f.solid), FIRE); dust(f, CX - 118, GROUND - 2, 10, 48, .9, 2, HAZE)
    return f
CT = steps(BASE, None, dict(sp=((8, -26), (17, -41), (9, -56), (-3, -62)), head=(-12, -76, -.02, 1.), a1=((15, -59), (37, -54), (38, -73)), a2=((-9, -58), (-26, -45), (-22, -36)), n1=3, r1=-1.57, eye=1., brow=-.3, gems=2), dict(sp=((8, -26), (13, -36), (9, -45), (1, -50)), wd=(9, 14, 14, 10), head=(-3, -61, .02, .95), a1=((15, -46), (30, -42), (25, -31)), a2=((-7, -46), (-18, -40), (-9, -31)), n1=0, r1=1.9, eye=.6, gems=3, heat=.9), dict(deep=1, sp=((8, -26), (9, -29), (9, -32), (8, -35)), wd=(8, 9, 10, 8), head=(8, -40, 0., .86), a1=((27, -27), (29, -35), (23, -30)), a2=((-4, -32), (-8, -36), (-5, -30)), fs2=.8, fs1=.8, eye=.9, halo=.2, lamp=(0, 0, 0, .05)), dict(deep=0, inside=2, lid=(4, -44, -.34), eye=1., halo=.45, lamp=(0, 0, -.03, .10)), dict(lid=(8, -30, 0.), inside=1, halo=.85, lamp=(0, 0, 0, -.05)), dict(halo=1., lamp=(0, 0, .03, .08)), dict(inside=2, lid=(7, -33.4, -.07), eye=.9, halo=.9, lamp=(0, 0, -.03, .04)),
    dict(new=1, sp=((8, -26), (15, -43), (9, -60), (-2, -68)), wd=(8, 16, 16, 11), head=(-10, -82, .04, 1.05), a1=((16, -64), (38, -56), (30, -66)), a2=((-8, -64), (-28, -58), (-38, -68)), n1=-1, r1=-1.5, cup=1., eye=1., brow=-1., jaw=-1., heat=1.2, gems=3, halo=.5, embers=((-40, -90, 1.2), (30, -94, 1.2), (44, -70, 1), (-52, -60, 1))), dict(sp=((8, -26), (18, -41), (12, -55), (-1, -61)), head=(-11, -73, -.06, 1.), a1=((17, -58), (36, -42), (17, -56)), a2=((-7, -57), (-33, -38), (-31, -56)), r1=-1.75, eye=.08, brow=-.8, halo=.15, heat=.9, embers=((-44, -104, .8), (36, -104, .8))), dict(new=1, gems=2, heat=.7, a1=((13, -56), (33, -46), (36, -34)), eye=.3), None)
def cast(i):
    if i in (0, 11): return idle(0)
    f = figure(**{**CT[i], 't': i / 12}); 
    if i in (1, 10): wisp(f, i / 12)
    if i == 5: f.smoke([(CX + 8 + 22 * s_, GROUND - 34 - 3 * k, 5. - k, .9) for s_ in (-1, 1) for k in range(3)], HAZE, seed=3)
    return f
HT = steps(BASE, dict(sp=((8, -26), (23, -39), (28, -54), (21, -63)), head=(15, -75, .42, 1.), a1=((37, -58), (56, -66), (62, -84)), a2=((8, -62), (-14, -66), (-26, -78)), n1=4, r1=-1., jaw=1., eye=.12, brow=-1., heat=1.4, lamp=(4, -1, .13, 0), embers=((-24, -80, 1.2), (-34, -58, 1.2), (4, -104, 1.2), (-44, -92, 1))), dict(sp=((9, -26), (28, -37), (37, -51), (32, -62)), head=(27, -73, .60, 1.), a1=((47, -54), (66, -60), (75, -76)), a2=((20, -62), (-2, -70), (-10, -86)), lamp=(9, -2, .22, 0), embers=((-38, -92, 1.2), (-52, -56, 1), (0, -120, 1), (-62, -100, 1))), dict(sp=((9, -26), (22, -40), (20, -55), (8, -62)), head=(-3, -74, .06, 1.), a1=((26, -58), (46, -46), (48, -28)), a2=((-2, -60), (-24, -46), (-28, -30)), n1=0, r1=1.4, jaw=.4, eye=.6, lamp=(7, 0, -.06, 0), heat=.4, embers=((-50, -84, .8), (-66, -44, .7))), dict(sp=((9, -26), (17, -40), (6, -53), (-9, -57)), head=(-20, -68, -.16, 1.), a1=((11, -56), (31, -45), (34, -29)), a2=((-15, -53), (-33, -37), (-34, -48)), jaw=0., eye=.7, brow=.9, lamp=(4, 0, .03, 0), heat=.8, embers=()),
    dict(lamp=(2, 0, -.01, 0), eye=.6, brow=.6, heat=.7, a2=((-12, -54), (-34, -37), (-31, -55))), dict(new=1, eye=.5, brow=.3, lamp=(1, 0, 0, 0)), None)
def hurt(i):
    if i == 6: return idle(0)
    f = figure(**{**HT[i], 't': i / 7}); i > 3 and wisp(f, i / 7); return f
#  somebody has to blow out the match
DT = steps(BASE, dict(HT[0]), dict(HT[1]), dict(HT[2], heat=1.4, eye=1.15, jaw=.8, brow=-1., sp=((9, -26), (17, -43), (12, -60), (3, -70)), head=(-4, -84, .05, 1.02), a1=((20, -66), (38, -50), (16, -48)), r1=2.8, a2=((-6, -66), (-24, -52), (-6, -46)), lamp=(5, 0, 0, 0)), dict(heat=.7, eye=.9, jaw=.5, sp=((9, -26), (18, -42), (11, -57), (0, -65)), head=(-8, -78, .02, 1.), gems=0, embers=((-20, -104, .7), (10, -110, .6), (28, -90, .6))), dict(heat=.25, eye=.5, jaw=.2, brow=-.6, sp=((9, -26), (20, -40), (12, -51), (-4, -55)), head=(-14, -65, -.12, 1.), a1=((14, -53), (32, -40), (33, -24)), r1=1.6, a2=((-12, -50), (-28, -36), (-35, -22)), embers=((-24, -92, .5), (16, -96, .4))), dict(heat=.0, eye=0., jaw=0., sp=((9, -26), (20, -36), (10, -43), (-8, -43)), wd=(9, 15, 13, 9), head=(-19, -48, -.34, .98), a1=((12, -44), (30, -32), (34, -16)), a2=((-14, -40), (-26, -26), (-34, -14)), embers=()),
    dict(sp=((9, -26), (16, -30), (8, -34), (-4, -35)), wd=(9, 13, 11, 7), head=(-13, -37, -.42, .92), a1=((11, -36), (30, -20), (34, -8)), a2=((-12, -32), (-24, -14), (-30, -6)), heap=.35, lid=(0, -56, .5), puff=((2, -54, 9, .9), (14, -60, 7, .9), (-12, -50, 7, .9))), dict(inside=1, heap=1., lid=(4, -62, -.5), puff=((-20, -40, 10, .9), (28, -44, 11, .9), (4, -58, 9, .9), (-34, -20, 8, .8), (40, -20, 8, .8))), dict(heap=.94, lid=(8, -45, .16), puff=((-26, -50, 7, .9), (34, -54, 8, .9), (10, -66, 6, .9))), dict(heap=.9, lid=(8, -44, -.08), puff=((-30, -58, 4, .9), (38, -64, 5, .9))), dict(lid=(8, -43.6, .05), puff=()), dict())
def death(i):
    f = figure(**{**DT[min(i, len(DT) - 1)], 't': i / 17})
    if i == 5: wisp(f, .3, 1.5)
    if i in (9, 10, 11): z = f.p['lamp'][0]; f.smoke([(CX + z - 56 - 2.4 * k, GROUND - 44 - 5 * k, (2.2 + .5 * k) * (1 - .25 * (i - 9)), .95) for k in range(4)], HAZE, seed=4)
    f.gone = {11: .10, 12: .27, 13: .47, 14: .68, 15: .90, 16: 9}.get(i, 0); return f
CLIPS = dict(idle=(idle, 24), attack=(attack, 10), cast=(cast, 12), hurt=(hurt, 7), death=(death, 17)); STRIKES = dict(attack=[5]); VOICE, LIGHT, BITS = 'djinn', FIRE, ASH
