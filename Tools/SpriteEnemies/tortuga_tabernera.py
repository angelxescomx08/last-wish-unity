"""Tortuga Tabernera: she carries the house wine on her back and has never once hurried with it."""
import kit; CANVAS = (280, 166, 176, 146); kit.canvas(*CANVAS)
from kit import *
SKIN = ramp('0e2430', '1c5058', '3c8a84', '7cc0a4', 'c8ecc4'); OAKW = ramp('24101a', '5c2a1e', '9a5226', 'd08a3c', 'f4c878'); HOOP = ramp('14182a', '3a4562', '7886a0', 'c4d0da'); PLAS = ramp('5c3c34', 'a8824e', 'dcc07a', 'f8ecb0'); LINEN = ramp('4c4a6c', '9a98b0', 'd8d6da', 'fffcf2'); SCARF = ramp('3c0a20', '8c1c30', 'cc3c40', 'f48a70'); BRASS = ramp('4c2810', 'a8681c', 'eab040', 'ffeea0'); FOAM = ramp('a8a0a0', 'e6dccc', 'fffdf4'); BEER = ramp('6a2c08', 'c06a10', 'f4a828', 'ffd868', 'fff8d0'); EYE = ramp('4a2408', 'c07a18', 'ffd048', 'fffbd8')
PALETTE = SKIN + OAKW + HOOP + PLAS + LINEN + SCARF + BRASS + FOAM + BEER
#  sh: the barrel (centre and turn); head: where the head is and its turn; a1: near arm (elbow, wrist); a2: far arm (elbow), its hand is always under the tray; tray: its centre, its turn; jugs: how each of the three has moved on it (x, y, turn); hide: 0 out, 1 shut; sign: how the notice swings; rot, drop: the whole of her turned over
BASE = dict(x=0., y=0., lean=0., sq=1., sh=(17., -41., -.16), head=(-25., -84., 0.), neck=(-15., -64.), eyes=.55, brow=0., jaw=0., a1=((13., -42.), (-7., -33.)), a2=(-27., -39.), tray=(-48., -47., 0.), jugs=((0., 0., 0.), (0., 0., 0.), (0., 0., 0.)), slosh=0., f1=(10., 0.), f2=(-10., 0.), hide=0., sign=0., tie=0., drip=0., rot=0., drop=(0., 0.), spill=(), hold=1, h2=(-30., -50.), pool=0.)
def figure(**kw):
    p = dict(BASE); p.update(kw); f = Fig(); at0 = bend(p['x'], p['y'], p['lean'], p['sq'], 1., 80.); tn = about((14, -22), p['rot'], p['drop']); at = lambda q: at0(tn(q)); P = lambda *L: [at(q) for q in L]; hd = p['hide']; free = np.ones((H, W), bool); rl = p['rot'] + p['lean'] * .01
    if p['pool'] > 0: w = p['pool']; f.form([(CX - 4 - 40 * w, GROUND), (CX - 28 * w, GROUND - 2.4), (CX + 10, GROUND - 3), (CX + 10 + 34 * w, GROUND - 2), (CX + 16 + 42 * w, GROUND), (CX + 10, GROUND + 1)], BEER, 3, -.05); [f.orb(CX + 6 + x * w, GROUND - 1.4, 2.2, 1.3, FOAM, .1, line=BEER[1]) for x in (-36, -22, 20, 33)]
    def jug(M, x, lo):                                            # thick glass, a finger of foam more than of beer
        J = lambda *L: [M((x + a, b)) + tuple(z) for a, b, *z in L]; f.limb(J((4.4, -10), (9.6, -9.6), (9.4, -3.6), (4.4, -3)), (1.3, 1.3), HOOP, .25 + lo, n=26)
        m = f.slab(J((-5.4, -13), (-4.8, 0), (4.8, 0), (5.4, -13)), BEER, .62 + lo, .5); f.stroke(J((-2.8, -11), (-2.6, -2)), BEER[4], .7, m); f.stroke(J((1.6, -10), (1.4, -2)), BEER[1], .6, m); f.stroke(J((-4.8, -.4), (4.8, -.4)), HOOP[2], .8, m)
        for a, b, z in ((-3.6, -13.6, 2.9), (3.6, -13.4, 2.9), (0, -15.2, 3.4), (-5.4, -10.4, 1.7)): q = J((a, b))[0]; f.orb(q[0], q[1], z, z * .86, FOAM, .16 + lo, line=FOAM[0])
    def tray(M):
        f.form([M((-18, -2.4)), M((-9, -3.2)), M((9, -3.2)), M((18, -2.4)), M((16, 1)), M((8, 2)), M((-8, 2)), M((-16, 1))], HOOP, 3, .22); f.stroke([M((-15, -1.4)), M((0, -2)), M((15, -1.4))], HOOP[3], .7)
    def full(M):
        tray(M)
        for (dx, dy, r), x, lo in zip(p['jugs'], (-11, 11, 0), (-.06, -.10, .06)): b = about(M((x + dx, dy - 2)), r); o = M((x + dx, dy - 2)); u = math.atan2(M((1, 0))[1] - M((0, 0))[1], M((1, 0))[0] - M((0, 0))[0]); jug(lambda q, o=o, a=r + u: (o[0] + q[0] * math.cos(a) - q[1] * math.sin(a), o[1] + q[0] * math.sin(a) + q[1] * math.cos(a)), 0, lo)
    tx, ty, tr = p['tray']; t0 = at((tx, ty)) if p['hold'] else (CX + tx, min(GROUND - 1, GROUND + ty)); ta = tr + (rl if p['hold'] else 0); TM = lambda q: (t0[0] + q[0] * math.cos(ta) - q[1] * math.sin(ta), t0[1] + q[0] * math.sin(ta) + q[1] * math.cos(ta))
    def leg(ft, hx, lo):                                          # an elephant's, with a slipper of its own skin
        if hd > .55: return
        h = at((hx, -20)); t = (CX + p['x'] + ft[0], min(GROUND, GROUND + ft[1])) if not p['rot'] else at((ft[0], ft[1])); v = (t[0] - h[0], t[1] - h[1]); L = math.hypot(*v) or 1; u = (v[0] / L, v[1] / L); n = (-u[1], u[0]); Q = lambda s, o: (h[0] + v[0] * s + n[0] * o, h[1] + v[1] * s + n[1] * o)
        m = f.form([Q(-.1, 8), Q(.4, 7), Q(.72, 7), Q(.86, 11.5), Q(1., 12, ), Q(1., -7), Q(.8, -7.4), Q(.4, -8), Q(-.1, -9)], SKIN, 6, lo, .12); f.stroke([Q(.42, 6), Q(.5, 1), Q(.42, -6)], SKIN[1], .7, m); f.stroke([Q(.62, 6), Q(.69, 0), Q(.62, -6)], SKIN[1], .6, m)
        for o in (10.4, 6.6, 2.8): q = Q(.95, o); f.orb(q[0], q[1], 1.9, 1.7, PLAS, .16 + lo, line=SKIN[0])
    def arm(s, e, w, lo, n=3):
        a, b, c = P(s, e, w); d = math.atan2(c[1] - b[1], c[0] - b[0]); f.limb([a, ((a[0] + b[0]) / 2, (a[1] + b[1]) / 2 + 1.6), b, ((b[0] + c[0]) / 2, (b[1] + c[1]) / 2 + 1), c], (6.4, 6.2, 5.2, 4.8, 4.2), SKIN, lo, lambda q, d: .14 * (noise(X * .4, Y * .4, 4) - .5) - .13 * (np.abs(((q * 7) % 1) - .5) > .42), n=50)
        for k in range(n): z = d + (k - (n - 1) / 2) * .55; f.limb([(c[0] + math.cos(z) * 1.5, c[1] + math.sin(z) * 1.5), (c[0] + math.cos(z) * 6.6, c[1] + math.sin(z) * 6.6)], (2.1, 1.7), SKIN, lo + .10, n=10); q = (c[0] + math.cos(z) * 7.4, c[1] + math.sin(z) * 7.4); f.orb(q[0], q[1], 1.2, 1.1, PLAS, .3, line=SKIN[0])
        return c
    # far side of her
    leg(p['f2'], -5, -.16)
    if hd < .55:
        up = p['hold'] and ty < -20; h = TM((1, 3)) if p['hold'] else at(p['h2']); a, b = at((-8, -56)), at(p['a2']); f.limb([a, ((a[0] + b[0]) / 2, (a[1] + b[1]) / 2 + 2), b, ((b[0] + h[0]) / 2, (b[1] + h[1]) / 2 + 1), h], (6.2, 5.8, 5., 4.6, 4.), SKIN, -.10, lambda q, d: -.13 * (np.abs(((q * 7) % 1) - .5) > .42), n=50)
        if p['hold']: [f.limb([TM((1 + k * .4, 4.4)), TM((k * 1., 2.6))], (2., 1.6), SKIN, .0, n=10) for k in (-5, 0, 5)]
        else: d = math.atan2(h[1] - b[1], h[0] - b[0]); [f.limb([h, (h[0] + math.cos(d + a) * 7, h[1] + math.sin(d + a) * 7)], (2.4, 1.7), SKIN, .02, n=12) for a in (-.6, 0, .6)]
    # belly, and the apron over it
    if hd < .9:
        z = hd * 14; f.form(P((4, -66), (-8 + z, -65), (-16 + z, -54), (-19 + z, -38), (-16 + z, -20), (-6 + z, -12), (10, -13), (16, -36), (14, -60)), PLAS, 9, .0, .06)
        for k in range(3): f.stroke(P((-18 + z + k, -48 + k * 4 - 8), (-10 + z, -45 + k * 4 - 8), (0 + z, -46 + k * 4 - 8)), PLAS[1], .6)
        ti = p['tie']; f.form(P((-17 + z, -46), (-12 + z, -57), (0 + z, -58), (4 + z, -46), (5 + z, -28), (7 + z + ti, -9), (-6 + z + ti, -6.6), (-21 + z + 1.4 * ti, -9), (-21 + z, -28)), LINEN, 7, .06, .05)
        for a, b in (((-13, -36), (-15, -10)), ((-6, -36), (-6, -8)), ((1, -36), (3, -10))): f.stroke(P((a[0] + z, a[1]), (a[0] + z - .6, -24), (b[0] + z + ti, b[1])), LINEN[1], .8); f.stroke(P((a[0] + z + 1.6, a[1]), (a[0] + z + 1.2, -24), (b[0] + z + ti + 1.8, b[1])), LINEN[3], .5)
        f.stroke(P((-21 + z, -40), (-8 + z, -38), (6 + z, -40)), LINEN[0], 1.); q = P((-14 + z, -20))[0]; f.flat((np.hypot((X - q[0]) / 3.2, (Y - q[1]) / 2.2) < 1) & f.solid, BEER[2]); q = P((-10.6 + z, -15.4))[0]; f.flat(np.hypot(X - q[0], Y - q[1]) < 1.2, BEER[1])
    leg(p['f1'], 12, .04)
    # the barrel that she has for a shell
    sx, sy, sr = p['sh']; S = about((sx, sy), sr); B = lambda *L: P(*[S((sx + q[0], sy + q[1])) + tuple(q[2:]) for q in L]); prof = lambda v: 16.4 + 6.4 * (1 - (v / 27.) ** 2)
    m = f.form(B((-16, -26), (-prof(-14), -14), (-prof(0), 0), (-prof(14), 14), (-16, 26), (0, 28.4), (16, 26), (prof(14), 14), (prof(0), 0), (prof(-14), -14), (16, -26), (0, -28)), OAKW, 15, .06, .10)
    o = at(S((sx, sy))); ca, sa = math.cos(sr + rl), math.sin(sr + rl); U, V = (X - o[0]) * ca + (Y - o[1]) * sa, -(X - o[0]) * sa + (Y - o[1]) * ca; q = U / (16.4 + 6.4 * np.clip(1 - (V / 27.) ** 2, 0, 1)); th = np.arcsin(np.clip(q, -1, 1)); k = (th + 1.57) * 2.6
    f.flat(m & ((k % 1) < .10), OAKW[0]); f.flat(m & ((k % 1) > .10) & ((k % 1) < .20) & (np.abs(q) < .9), OAKW[3]); f.flat(m & (noise(np.floor(k) * 9 + U * .1, V * .16, 5) > .78) & ((k % 1) > .3) & ((k % 1) < .55), OAKW[1])
    for v0, w in ((-22, 2.1), (-9, 1.9), (9, 1.9), (22, 2.1)):
        g = V - v0 - 2.2 * np.sqrt(np.clip(1 - q ** 2, 0, 1)); e = m & (np.abs(g) < w + .8); f.flat(e, HOOP[0]); e = m & (np.abs(g) < w); f.ink(e, HOOP, .75 - .5 * (q * .5 + .5) - .05 * g, .4)
        for a in (-.6, .25): z = B((a * prof(v0), v0 + 2.2 * math.sqrt(1 - a * a)))[0]; f.flat(np.hypot(X - z[0], Y - z[1]) < .9, HOOP[3])
    f.form(B((-15, -26.4), (-8, -29.6), (8, -29.6), (15, -26.4), (8, -24.2), (-8, -24.2)), OAKW, 3, .16); f.stroke(B((-9, -28.6), (-8, -25)), OAKW[1], .5); f.stroke(B((1, -29.4), (1, -24.6)), OAKW[1], .5); f.stroke(B((9, -28.6), (8, -25)), OAKW[1], .5)
    a, b, c = B((13, 15), (21.4, 14), (26, 14.4)); f.limb([a, b, c], (2.4, 2.2, 2.), BRASS, .05, n=20); q = B((26.6, 19))[0]; f.limb([c, q], (1.9, 1.5), BRASS, 0, n=12); f.limb(B((21.6, 13), (21.6, 8.4)), (1.2, 1.2), BRASS, .1, n=10); f.limb(B((18.6, 8.4), (24.6, 8.4)), (1.5, 1.5), BRASS, .2, n=10)
    if p['drip'] > 0: y = q[1] + 2 + (GROUND - 1 - q[1] - 2) * p['drip'] ** 2; f.glow(np.where(np.hypot(X - q[0], (Y - y) * .7) < 1.3, .8, 0) * (~f.solid), BEER)
    if hd > .45:                                                  # shut: two eyes in the dark and the notice on its nail
        k = min(1, (hd - .45) / .4); w = f.form(B((-14, -16), (-6, -18.4), (6, -18.4), (12, -16), (11.4, -9 + 1), (0, -6 + 1), (-13.4, -8 + 1)), HOOP, 2, -.3); w2 = ring(B((-12.4, -14.6), (-5, -16.8), (5, -16.8), (10.6, -14.8), (10, -8.8), (0, -6.8), (-12, -8.6))); f.flat(w2, OAKW[0])
        for e in (-6.4, 3.2): z = B((e, -11.6))[0]; f.eye(z[0], z[1], 3., 2.6, EYE, p['eyes'] * k, .3 if e < 0 else -.3, OAKW[0], cut=w2)
        z = B((-1, -1))[0]; g = p['sign']; N = about(z, g); f.stroke([z, N((z[0] - 8, z[1] + 6))], HOOP[1], .6); f.stroke([z, N((z[0] + 8, z[1] + 6))], HOOP[1], .6); f.orb(z[0], z[1], 1.5, 1.5, HOOP, .2); R = lambda *L: [N((z[0] + a, z[1] + b)) for a, b in L]
        f.slab(R((-11, 6), (-11, 20), (11, 20), (11, 6)), PLAS, .8, .3, .2); e = np.hypot(X - R((0, 13))[0][0], Y - R((0, 13))[0][1]); f.flat(poly(R((-3.4, 9.4), (-3, 17), (2.4, 17), (2.8, 9.4))), BEER[1]); f.flat(poly(R((-4, 8.6), (-4, 11), (3.4, 11), (3.4, 8.6))), FOAM[2]); f.stroke(R((2.4, 11.4), (5, 12.4), (2.4, 15)), BEER[1], .6); f.stroke(R((-6, 18.4), (6, 7.6)), SCARF[2], 1.2); f.flat(np.abs(e - 6.4) < .7, SCARF[2])
    # neck and head: a grandmother who has heard every excuse
    if hd < .55:
        n0 = P((4, -58))[0]; q = P(p['neck'])[0]; hx_, hy_, r = p['head']; h0 = P((hx_, hy_))[0]; r2 = r + rl; K_ = about(h0, r2); K = lambda *L: [K_((h0[0] + a[0], h0[1] + a[1])) + tuple(a[2:]) for a in L]; j = p['jaw']
        f.limb([n0, q, ((q[0] + h0[0]) / 2 - 1, (q[1] + h0[1]) / 2 + 1), K((4, 2))[0]], (9.5, 7.6, 6.4, 5.8), SKIN, .0, lambda t, d: -.16 * (np.abs(((t * 9) % 1) - .5) > .38) + .06 * (np.abs(((t * 9) % 1) - .5) < .12), n=50)
        f.form(K((4, 8), (0, 13), (-5, 17, 1), (2, 16), (6, 19, 1), (9, 10)), SCARF, 3, .02)
        if j > .05: f.form(K((-11, 3), (-11 + j, 6 + 5 * j), (-3, 9 + 4 * j), (5, 7), (4, 1)), SKIN, 3, -.08); f.flat(ring(K((-10, 3), (-9, 5 + 4 * j), (-3, 7 + 3 * j), (2, 4))), SCARF[0])
        h = f.form(K((-14, 1), (-14.6, 5, 1), (-11, 4), (-5, 6 if j <= .05 else 4.6), (4, 7), (10, 3), (11, -5), (5, -11), (-3, -11), (-10, -7)), SKIN, 7, .10, .12)
        f.form(K((-13.6, 1), (-14.8, 5.4, 1), (-10, 3.8), (-7, 2), (-9, -2)), PLAS, 2, .12, line=SKIN[1])
        if j <= .05: f.stroke(K((-11, 4), (-4, 4.4), (3, 2.4), (5, 3.6)), SKIN[0], .9)
        f.stroke(K((-1, 9 - 2), (3, 5)), SKIN[1], .6); f.stroke(K((5, 0), (7.4, 1.6)), SKIN[1], .6)
        f.form(K((-9, -9), (-4, -15), (5, -16), (13, -11), (15, -2), (12, 7), (7, 11), (3, 10), (8, 4), (8, -4), (3, -8), (-4, -8)), SCARF, 5, .06)
        for a, b in ((-3, -12), (4, -12.6), (10, -9), (11.6, -2.4), (10, 4)): z = K((a, b))[0]; f.flat(np.hypot(X - z[0], Y - z[1]) < 1.1, LINEN[3])
        f.form(K((-9, -8), (-5, -10.4), (2, -8.4), (6, -5), (0, -6.6), (-5, -6.4)), FOAM, 2, .0)
        for e, w, hh, sl in ((-8.6, 3., 3.2, .3), (-.6, 4.3, 4.1, -.25)):        # half-moon glasses, on their chain
            z = K((e, -2.2))[0]; g = np.hypot((X - z[0]) / w, (Y - z[1]) / hh); f.flat((g < 1.05) & h, SKIN[0]); f.flat((g < .86) & h, SKIN[2]); f.flat((g < .86) & h & (Y > z[1] + hh * .15), SKIN[1]); f.eye(z[0], z[1], w, hh * .92, EYE, p['eyes'], sl * (1 + p['brow']), SKIN[0], cut=h, k=1.)
            if p['eyes'] > .2: f.flat((np.abs(X - z[0] + 1.2) < 1.) & (np.abs(Y - z[1] - .2) < 1.4) & h, SKIN[0])
            f.flat((np.abs(g - 1.22) < .22) & (Y > z[1] - hh * .35 + (X - z[0]) * math.sin(r2)), BRASS[2])
        f.stroke(K((4, -1), (8, .4), (9, 6), (6, 12), (8, 17)), BRASS[2], .5); b = 1.6 * p['brow']; f.stroke(K((-4.4, -7 + b), (0, -7.4), (4, -5.6 - b * .3)), FOAM[2], 1.1)
    if p['hold']: full(TM) if hd < .55 else None
    if hd < .55: arm((2, -55), *p['a1'], .06)
    if hd >= .55 or not p['hold']: full(TM)
    for x, y, r in p['spill']: x, y = CX + x, min(GROUND - 1, GROUND + y); f.glow(np.clip(1.3 - np.hypot(X - x, (Y - y) * .85) / r, 0, 1) * (~f.solid | (r > 3)), BEER)
    f.p = p; f.sh = o; return f
def idle(i):                                                      # she nods off on her feet, a little lower every time, and wakes up because the jugs tinkle
    t, b, l, l2, l3 = sway(i); z = ease((i - 5) / 9.) if i < 15 else {15: .9, 16: -.35, 17: -.2, 18: -.08}.get(i, 0.); w = {16: 1., 17: -.7, 18: .4}.get(i, 0.)
    return figure(sq=1 + .008 * b, lean=-.6 * l, sh=(17, -41 - .5 * b, -.16 + .012 * l2), head=(-25 - 2.5 * z, -84 + 6.5 * z - .8 * b, -.24 * z + .02 * l), neck=(-15 - 1.5 * z, -64 + 2.5 * z), eyes=max(.05, min(.95, .62 - .62 * z)) if i else .62, brow=-.6 if i in (16, 17) else 0., a1=((13 + .4 * l, -42 - .6 * b), (-7 + .4 * l2, -33 - .7 * b)), a2=(-27, -39 - .5 * l2), tray=(-48 - .5 * l, -47 - 1.1 * l2 + .6 * w, .025 * l3 + .05 * w), jugs=((0, -.9 * max(0, w), .05 * w), (0, -1.4 * max(0, -w), -.06 * w), (0, -1. * max(0, w), .05 * w)), tie=.8 * l3, drip=(t * 2 + .5) % 1)
AT = steps(BASE, dict(eyes=.62, drip=.5), dict(lean=3, head=(-23, -83, .06), eyes=.8, brow=.6, sh=(18, -40, -.10), a1=((13, -44), (-4, -39)), a2=(-24, -52), tray=(-42, -62, .08), sq=.98), dict(x=3, lean=8, sq=.95, head=(-20, -80, .16), brow=1., sh=(19, -39, -.02), a1=((12, -46), (-9, -45)), a2=(-20, -74), tray=(-16, -96, .22), jugs=((-1, 0, .1), (1, 0, .12), (0, 0, .1)), tie=-1.5),
    dict(x=6, lean=14, sq=.92, head=(-19, -77, .22), jaw=.4, eyes=.95, sh=(20, -38, .06), a1=((11, -48), (-14, -52)), a2=(-10, -78), tray=(8, -98, .42), jugs=((-1, 0, .06), (-1, 0, .1), (-1, 0, .08)), tie=-2.5, f2=(-12, 0)), dict(x=-9, lean=-6, sq=1.05, head=(-31, -87, -.06), neck=(-18, -68), jaw=.8, eyes=1., brow=1.2, sh=(16, -43, -.24), a1=((17, -46), (24, -58)), a2=(-24, -78), tray=(-46, -94, -.66), jugs=((0, -2, -.1), (0, -1, -.1), (0, -2, -.1)), tie=3, f2=(-24, -6), f1=(10, 0)),
    dict(x=-20, lean=-22, sq=.93, head=(-34, -78, -.16), neck=(-22, -62), jaw=1., eyes=.8, sh=(14, -42, -.36), a1=((22, -48), (34, -60)), a2=(-34, -52), tray=(-57, -40, -1.32), jugs=((0, -3, .1), (1, -4, -.14), (0, -6, .05)), tie=5, f2=(-31, 0), f1=(8, 0), spill=((-104, -46, 4.4), (-110, -34, 3.2), (-98, -58, 3.), (-112, -52, 2.2), (-106, -22, 2.4))),
    dict(x=-19, lean=-19, sq=.94, jaw=.7, tray=(-56, -39, -.86), jugs=((-3, -14, .5), (3, -21, -.7), (0, -29, .2)), a1=((22, -46), (31, -54)), tie=2, spill=((-112, -38, 2.6), (-116, -22, 2.), (-104, -62, 2.2), (-120, -40, 1.6), (-108, -8, 2.))), dict(x=-13, lean=-10, sq=.97, head=(-29, -84, .1), neck=(-17, -66), jaw=.2, eyes=1.1, brow=-.5, sh=(16, -41, -.2), tray=(-52, -42, -.12), jugs=((-1, -27, .25), (2, -36, -.3), (0, -44, .1)), a1=((16, -44), (2, -44)), a2=(-29, -40), tie=-1, f2=(-22, 0), spill=((-114, -3, 1.8), (-104, -2, 1.6))),
    dict(x=-6, lean=-3, head=(-26, -84, .08), tray=(-49, -43, .03), jugs=((0, -7, .06), (0, -13, -.08), (0, -18, .05)), eyes=.9, brow=0., jaw=0., a1=((13, -42), (-6, -35)), a2=(-27, -37), f2=(-14, -3), spill=()), dict(x=-2, lean=0, sq=1., head=(-25, -83, 0.), eyes=.7, tray=(-48, -45, -.02), jugs=((0, 0, 0.), (0, 0, 0.), (0, -2, .03)), f2=(-11, 0), sh=(17, -41, -.16), tie=0))
def attack(i):
    f = idle(0) if i == 0 else figure(**AT[i])
    if i == 4: s, l, k = f.solid, f.light.copy(), f.lit.copy(); sweep(f, CX - 26, GROUND - 60, 58, 5.4, 3.7, 12, .9, STEELARC); f.light[s], f.lit[s] = l[s], k[s]       # it stays behind her
    if i == 5: f.glow(blast(CX - 102, GROUND - 34, 15, .95, 6, 1.25) * (~f.solid), BEER); dust(f, CX - 56, GROUND - 1, 6, 14, .9, 2)
    return f
SHUT = dict(hide=1., sh=(10., -28., 0.), a1=BASE['a1'], tray=(10., -60., 0.), jugs=((0., 0., 0.), (0., 0., 0.), (0., 0., 0.)))
CT = steps(BASE, dict(eyes=.62, drip=.5), dict(sq=.97, head=(-21, -78, .04), neck=(-12, -62), eyes=.5, tray=(-38, -66, 0.), a2=(-22, -52), a1=((12, -42), (-4, -38))), dict(sq=.92, head=(-15, -68, .04), neck=(-8, -60), eyes=.3, brow=.6, sh=(14, -37, -.08), tray=(-12, -80, .06), a2=(-14, -66), a1=((10, -40), (0, -40)), tie=1), dict(SHUT, y=6, eyes=0., tray=(10, -64, -.04), jugs=((0, -3, .06), (0, -5, -.05), (0, -4, 0.))), dict(y=0, sq=.94, eyes=.1, tray=(10, -60, 0.), sign=.5), dict(sq=1., eyes=.9, sign=-.35, jugs=SHUT['jugs']), dict(eyes=1., sign=.22), dict(sign=-.14, eyes=.95), dict(sign=.07, eyes=.9), dict(sign=0., eyes=.3), dict(hide=0., sq=.95, head=(-19, -76, .06), neck=(-11, -62), eyes=.7, brow=0., sh=(15, -38, -.10), tray=(-34, -62, .04), a2=(-20, -50), a1=((12, -42), (-4, -37)), tie=0), None)
def cast(i):
    if i in (0, 11): return idle(0)
    f = figure(**CT[i])
    if i == 4: dust(f, CX + 10, GROUND - 1, 10, 32, 1.1, 4)
    if 4 <= i <= 8:                                                # last orders: a golden rim round the house
        k = (.6, 1., .85, .9, .5)[i - 4]; c = f.sh; d = np.hypot((X - c[0]) / 33, (Y - c[1] + 2) / 41); an = np.arctan2(Y - c[1], X - c[0]); f.glow(np.where((np.abs(d - 1) < .055) & (np.sin(an * 6 + i * .9) > -.45), k * (.55 + .5 * np.clip(-np.cos(an), 0, 1)), 0) * (~f.solid) * (Y < GROUND), BEER); sparks(f, [(c[0] + 40 * math.cos(q * 1.3 + i), c[1] - 4 + 44 * math.sin(q * 1.3 + i), 1.1) for q in range(5)], BEER)
    return f
HT = steps(BASE, dict(x=5, lean=10, sq=.98, head=(-15, -84, .5), neck=(-9, -66), jaw=.9, eyes=.1, brow=-1., sh=(19, -41, -.02), a1=((18, -48), (4, -56)), a2=(-24, -46), tray=(-42, -56, .34), jugs=((-3, -8, -.4), (4, -11, .5), (0, -19, .1)), tie=-3, f2=(-6, -7), spill=((-76, -76, 3.2), (-84, -64, 2.4), (-68, -90, 2.4))), dict(x=9, lean=15, head=(-9, -83, .66), jaw=1., a1=((20, -50), (10, -62)), tray=(-40, -60, .46), jugs=((-7, -18, -.8), (6, -20, .9), (0, -34, .2)), f2=(-2, -11), tie=-4, spill=((-88, -72, 3.), (-98, -52, 2.4), (-80, -96, 2.2))), dict(x=8, lean=7, sq=.97, head=(-17, -84, .28), neck=(-11, -65), jaw=.4, eyes=.8, brow=-.6, sh=(18, -40, -.1), a1=((15, -44), (-2, -42)), a2=(-26, -40), tray=(-46, -48, .1), jugs=((-3, -24, -.4), (3, -27, .5), (0, -39, .1)), f2=(-5, 0), tie=1, spill=((-94, -30, 2.4), (-106, -12, 2.))),
    dict(x=5, lean=2, sq=.97, head=(-23, -82, .06), neck=(-14, -64), jaw=0., eyes=.9, tray=(-48, -44, .02), jugs=((0, -8, -.1), (0, -9, .1), (0, -17, 0.)), a1=BASE['a1'], a2=BASE['a2'], f2=(-8, 0), tie=2, spill=((-98, -2, 2.),)), dict(x=3, lean=0, sq=.99, head=(-25, -83, -.04), brow=1., eyes=.7, tray=(-48, -46, -.02), jugs=((0, 0, 0.), (0, 0, 0.), (0, -3, 0.)), sh=(17, -41, -.16), tie=-.6, spill=()), dict(x=1, sq=1., head=(-25, -84, 0.), brow=.5, jugs=BASE['jugs'], tray=BASE['tray'], f2=(-10, 0), tie=0), None)
def hurt(i): return idle(0) if i == 6 else figure(**HT[i])
DT = steps(BASE, dict(HT[0]), dict(HT[1]), dict(x=6, lean=10, sq=1., head=(-16, -86, .3), neck=(-10, -67), jaw=.8, eyes=1.1, brow=-1.2, sh=(18, -42, -.04), a1=((20, -54), (24, -70)), a2=(-26, -54), h2=(-34, -68), hold=0, tray=(-44, -66, -.3), jugs=((-3, -14, -.5), (4, -19, .6), (0, -30, .2)), tie=2, f2=(-6, -5), spill=((-70, -98, 2.4),)), dict(x=7, lean=5, rot=.42, drop=(3, 0), sh=(18, -42, 0.), head=(-10, -86, .1), a1=((22, -58), (22, -76)), a2=(-24, -60), h2=(-30, -76), tray=(-58, -52, -.7), jugs=((-5, -22, -1.2), (6, -28, 1.3), (0, -38, .7)), f1=(8, 0), f2=(-14, -8), spill=((-84, -70, 2.2), (-66, -92, 2.4))),
    dict(x=8, lean=0, rot=1., drop=(5, -3), head=(2, -84, 0.), neck=(-4, -68), a1=((18, -62), (12, -80)), h2=(-28, -78), tray=(-66, -28, -.3), jugs=((-9, -20, -1.9), (10, -24, 2.1), (0, -30, 1.4)), f1=(4, -2), f2=(-18, -10), spill=((-92, -34, 2.4), (-60, -60, 2.2), (-76, -52, 2.))), dict(rot=1.56, drop=(6, -2), sq=.94, head=(22, -76, -.05), neck=(10, -68), jaw=.9, a1=((4, -66), (-8, -76)), a2=(-22, -62), h2=(-32, -72), tray=(-68, -8, .1), jugs=((-14, -9, -1.57), (13, -9, 1.57), (1, -12, 1.8)), f1=(0, -6), f2=(-22, -12), pool=.3, spill=((-96, -8, 2.2), (-54, -14, 2.))), dict(sq=1., head=(26, -72, -.05), neck=(15, -68), jaw=.4, eyes=.6, brow=-.8, a1=((2, -60), (-14, -66)), a2=(-24, -54), h2=(-38, -58), tray=(-68, -2, 0.), jugs=((-15, -3.4, -1.57), (14, -3.4, 1.57), (1, -3.4, 1.57)), f1=(-12, -8), f2=(-20, -20), pool=.6, spill=()), dict(a1=((2, -56), (-16, -56)), h2=(-34, -66), f1=(-18, -16), f2=(-14, -8), eyes=.35, pool=.85, jaw=.2), dict(a1=((0, -60), (-14, -66)), h2=(-38, -56), f1=(-10, -6), f2=(-20, -18), eyes=.15, pool=1.),
    dict(a1=((4, -50), (-6, -44)), a2=(-20, -50), h2=(-24, -40), f1=(0, -4), f2=(-16, -8), eyes=.04, jaw=.1, head=(27, -70, -.05)), dict(a1=((6, -46), (-3, -38)), h2=(-21, -36), f1=(4, -2), f2=(-12, -4)))
def death(i):
    f = figure(**DT[min(i, len(DT) - 1)])
    if i in (6, 7): dust(f, CX + 30, GROUND - 1, 10, 36, 1.2 if i == 6 else .7, 4)
    f.gone = {11: .10, 12: .27, 13: .47, 14: .68, 15: .90, 16: 9}.get(i, 0); return f
CLIPS = dict(idle=(idle, 24), attack=(attack, 10), cast=(cast, 12), hurt=(hurt, 7), death=(death, 17)); STRIKES = dict(attack=[5]); VOICE, LIGHT, BITS = 'tombturtle', BEER, OAKW
