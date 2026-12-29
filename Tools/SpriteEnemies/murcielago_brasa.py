"""Murciélago de Hollín: he sweeps chimneys with the brush in his feet and has not cleaned his goggles since he started. He flies by ear. Nobody knows what colour he is underneath."""
import kit; CANVAS = (300, 176, 180, 152); kit.canvas(*CANVAS)
from kit import *
SOOT = ramp('0a0c16', '1a2130', '303b4a', '51606c', '8798 9c'.replace(' ', ''), 'c4d0cc'); HIDE = ramp('26120f', '5a301a', '94592a', 'c98c46', 'eec684'); SKIN = ramp('40182c', '8a4450', 'c67c74', 'efb69c'); BRASS = ramp('3e2210', '94621c', 'dca83a', 'fff0a4'); SCARF = ramp('101c44', '27509a', '4f92d0', 'aadcf0'); WIRE = ramp('16141e', '3c3a44', '6e6a70', 'a8a29c'); FANG = ramp('6a6070', 'd8d0c4', 'fffcf0'); GLASS = ramp('04050c', '141a28', '2c3a4c'); LOOK = ramp('3a5a10', '9ccc28', 'e4ff6c', 'fbffe0')
CLEAN = ramp('3c3a54', '7c7a96', 'b4b0c6', 'dcd8e4', 'f4f0f4', 'ffffff')
PALETTE = SOOT + HIDE + SKIN + BRASS + SCARF + WIRE + FANG + GLASS + CLEAN
#  o, r: where he hangs in the air and how much he tilts; wing: -1 up, 0 out, 1 down (near, far); fold: how closed the wings are; hd: how the head moves and turns; ears: turn of each ear; brush: turn of the cane in his feet and how far it slides; scarf: how it flies; grime: soot that falls from him; clean: the truth
UP = ((13., -92.), (37., -110.), (55., -90.), (53., -66.)); OUT = ((29., -76.), (61., -80.), (64., -58.), (46., -42.)); DOWN = ((29., -54.), (54., -32.), (40., -18.), (23., -20.)); SHUT = ((22., -62.), (30., -40.), (24., -30.), (17., -26.))
BASE = dict(o=(0., 0.), r=0., wing=(-.9, -.8), fold=0., hd=(0., 0., 0.), ears=(0., 0.), jaw=.12, eyes=.9, brush=(2.76, 0.), scarf=(0., 0.), legs=0., grime=(), clean=0., gog=0., puff=1.12)
def figure(**kw):
    p = dict(BASE); p.update(kw); f = Fig(); B_ = about((0, -50), p['r'], p['o']); G = lambda q: (CX + q[0], min(GROUND + .4, GROUND + q[1])) + tuple(q[2:]); B = lambda *L: [G(B_(q)) for q in L]; FUR = CLEAN if p['clean'] else SOOT
    def tufts(P, n, a, ph=0.):                                    # a round thing made of hair: every other point sticks out
        P = [tuple(q[:2]) for q in P]; C = P + [P[0]]; cx, cy = sum(q[0] for q in P) / len(P), sum(q[1] for q in P) / len(P); out = []
        for k in range(n): x, y = curve(C, k / n); d = math.hypot(x - cx, y - cy) or 1; e = a * (1. + .5 * math.sin(k * 2.7 + ph)) if k % 2 else -.6; out.append((x + (x - cx) / d * e + (1.2 if k % 2 else 0), min(GROUND, y + (y - cy) / d * e + (1.4 if k % 2 else 0))))
        return out
    def wing(w, lo, off, k):
        a = mix(UP, OUT, w + 1) if w < 0 else mix(OUT, DOWN, w); a = mix(a, SHUT, p['fold']); a = [(5 + (x - 5) * k + off[0], -56 + (y + 56) * k + off[1]) for x, y in a]; s0 = (3 + off[0], -58 + off[1]); b0 = (11 + off[0] * .6, -40 + off[1]); W_, t1, t2, t3 = B(*a); s, b = B(s0, b0); sc = lambda u, v, q: ((u[0] + v[0]) / 2 + (s[0] - (u[0] + v[0]) / 2) * q, (u[1] + v[1]) / 2 + (s[1] - (u[1] + v[1]) / 2) * q)
        P = [s, W_ + (1,), t1 + (1,), sc(t1, t2, .24), t2 + (1,), sc(t2, t3, .24), t3 + (1,), sc(t3, b, .16), b + (1,)]; m = ring(P, 6) | poly([s, W_, t1, sc(t1, t2, .24), t2, sc(t2, t3, .24), t3, sc(t3, b, .16), b]); dk = np.zeros((H, W))
        for t in (t1, t2, t3, b): vx, vy = t[0] - W_[0], t[1] - W_[1]; u = np.clip(((X - W_[0]) * vx + (Y - W_[1]) * vy) / (vx * vx + vy * vy + .01), 0, 1); q = (X - W_[0]) * vy - (Y - W_[1]) * vx; d = np.hypot(X - W_[0] - vx * u, Y - W_[1] - vy * u); dk = np.maximum(dk, np.exp(-d / 5.) * np.where(q < 0, 1., .25))
        v = relief(m, 4) * .55 + .40 + lo - .42 * dk + .16 * (noise(X * .22, Y * .22, 5) - .5); f.part(m, HIDE, v)
        for q, r in (((.62, .30, .4), 1.6), ((.30, .62, .5), 1.2)): x = W_[0] + (t2[0] - W_[0]) * q[0] + (t3[0] - W_[0]) * q[1] * .5; y = W_[1] + (t2[1] - W_[1]) * q[0] + (t3[1] - W_[1]) * q[1] * .5; f.flat(m & (np.hypot(X - x, Y - y) < r + 1), HIDE[0]); f.flat(m & (np.hypot(X - x, Y - y) < r), FUR[1])       # holes burnt by sparks, darned with soot
        for t, u in ((t1, .0), (t2, .06), (t3, .10)): mid = ((W_[0] + t[0]) / 2 + (W_[0] - s[0]) * u, (W_[1] + t[1]) / 2 + (W_[1] - s[1]) * u - 1); f.limb([W_, mid, t], (1.9, 1.3, .6), SKIN, lo - .05, n=26)
        f.limb([s, ((s[0] + W_[0]) / 2 + (s[1] - W_[1]) * -.05, (s[1] + W_[1]) / 2 + 2.4), W_], (4.2, 2.7, 2.1), SKIN, lo - .02, n=28); f.slab([(W_[0] - 1.6, W_[1] + 1), (W_[0] + 1.6, W_[1] + 1), (W_[0] - 2.6, W_[1] - 5.4)], FANG, .75 + lo)
    wing(p['wing'][1], -.20, (-15., -4.), .88)
    hx_, hy_, hr = p['hd']; H0 = about((-14, -58), hr, (hx_, hy_)); K = lambda *L: B(*[H0(q) for q in L]); e1, e2 = p['ears']
    def ear(o, r, lo, L):                                         # as long as he is: this is what he sees with
        E = about(o, r); f.form(K(*[E(q) for q in ((o[0] - 5, o[1] + 3), (o[0] - 7.4, o[1] - .45 * L), (o[0] - 3, o[1] - .86 * L), (o[0] + 2, o[1] - L, 1), (o[0] + 6.6, o[1] - .7 * L), (o[0] + 8, o[1] - .34 * L), (o[0] + 5, o[1] + 3))]), FUR, 3, lo + .02)
        m = f.form(K(*[E(q) for q in ((o[0] - 3.4, o[1] + 1), (o[0] - 5, o[1] - .45 * L), (o[0] - 1.6, o[1] - .80 * L), (o[0] + 1.4, o[1] - .88 * L, 1), (o[0] + 3.4, o[1] - .6 * L), (o[0] + 3.6, o[1] - .2 * L), (o[0] + 2, o[1] + 1))]), SKIN, 4, lo - .02)
        for k in range(4): f.stroke(K(*[E(q) for q in ((o[0] - 4.6, o[1] - (.22 + .16 * k) * L), (o[0] - .4, o[1] - (.27 + .16 * k) * L), (o[0] + 3.6, o[1] - (.25 + .15 * k) * L))]), SKIN[1 if lo > -.1 else 0], .55, m)
    ear((-22, -70), -.24 + e2, -.16, 32)
    # what he works with: a cane and a round brush of wire
    ba, bs = p['brush']; c0 = B_((3, -25 + 3 * p['legs'])); ang = ba + p['r']; dx, dy = math.cos(ang), math.sin(ang); at = lambda u: G((c0[0] + dx * (u + bs), c0[1] + dy * (u + bs)))
    f.limb([at(-22), at(0), at(24)], (1.7, 1.8, 1.7), HIDE, .05, n=30); q = at(30); nb = 26
    P = [(q[0] + math.cos(k * tau / nb + ang) * (12.6 if k % 2 else 8.4) * (.86 if abs(math.cos(k * tau / nb)) > .5 else 1), min(GROUND, q[1] + math.sin(k * tau / nb + ang) * (12.6 if k % 2 else 8.4))) for k in range(nb)]; m = poly(P); an = np.arctan2(Y - q[1], X - q[0]) - ang; d = np.hypot(X - q[0], Y - q[1]); f.part(m, WIRE, np.clip(.20 + .045 * d + .26 * np.sin(an * nb) + .10 * ((X - q[0]) * LX + (Y - q[1]) * LY) / 6, 0, .99))
    f.orb(q[0], q[1], 3.6, 3.4, BRASS, -.06); f.flat(np.hypot(X - q[0], Y - q[1]) < 1.1, BRASS[0])
    for x, lo in ((8, -.16), (-3, .04)):                          # and the feet that hold it
        a = B((x, -36))[0]; z = at(3 - x * .9); f.limb([a, ((a[0] + z[0]) / 2 + 2, (a[1] + z[1]) / 2), (z[0], z[1] - 2)], (3.4, 2.2, 1.8), FUR, lo, n=20)
        for u in (-2.4, 0, 2.4): f.limb([(z[0] + u * .8, z[1] - 3), (z[0] + u * 1.2 - 1, z[1]), (z[0] + u, z[1] + 2.6)], (1.3, 1.3, .7), SKIN, lo + .1, n=12)
    # the body: a ball of soot with a paler front
    b = p['puff']; m = f.form(tufts(B((-10, -66), (4, -66), (13 * b, -56), (15 * b, -44), (9, -34), (-2, -30.6), (-12 * b, -35), (-17 * b, -46), (-16, -58)), 38, 2.6), FUR, 11, .0, .3, 3, soft=False)
    z = f.form(tufts(B((-14, -56), (-5, -52), (-1, -44), (-5, -36), (-12, -37), (-16, -46)), 22, 1.8, 2.), FUR, 6, .22, .3, 4, line=FUR[2], soft=False, cut=m)
    for k, (x, y) in enumerate(((3, -52), (9, -47), (4, -42), (8, -37), (2, -60), (10, -56))): q = B((x, y), (x + 1, y + 3), (x + 3.4, y + 3.4)); f.stroke(q, FUR[1 if k % 2 else 3], .55, m)
    wing(p['wing'][0], .02, (0., 0.), 1.)
    # scarf, and its two ends on the wind
    sx, sy = p['scarf']
    for k, (u, lo) in enumerate(((0, -.12), (5, .04))): L = B((0, -58 + k), (12 + sx * .4, -58 + u + sy * .3), (22 + sx * .8 - u, -54 + u + sy * .8 + k), (32 + sx - u * 1.6, -56 + 1.6 * u + sy * 1.3)); f.limb(L, (3., 3.2, 3.6, 3.), SCARF, lo, lambda q, d: -.22 * (np.sin(q * 34) > .6), n=50)
    f.limb(K((-24, -51), (-14, -48), (-3, -52), (2, -57)), (4.2, 4.6, 4.4, 3.6), SCARF, .02, lambda q, d: .14 * np.sin(q * 26), n=40)
    # head
    j = p['jaw'] * 8
    if j > .3: f.form(tufts(K((-24, -53), (-28, -50 + j * .9), (-20, -46.6 + j), (-10, -49 + j * .5), (-9, -56)), 14, 1.2), FUR, 4, .0, soft=False); f.flat(ring(K((-31, -56), (-28, -51.4 + j * .8), (-20, -49.4 + j * .8), (-12, -53), (-16, -58))), SKIN[0]); f.form(K((-26, -51.6 + j * .5), (-20, -53 + j * .5), (-14, -53), (-18, -50 + j * .6)), SKIN, 2, .1)
    h = f.form(tufts(K((-16, -74), (-6, -71), (-1, -63), (-4, -55), (-13, -52), (-23, -53.6), (-30, -56), (-32, -62), (-28, -69), (-23, -73)), 34, 2.), FUR, 8, .05, .3, 5, soft=False)
    f.form(K((-24, -60), (-32, -62), (-36, -59), (-35.4, -54), (-29, -52.6), (-22, -54)), FUR, 4, .16); f.form(K((-33, -61), (-36.4, -66, 1), (-39, -61), (-39, -56.6), (-35.4, -55.4), (-32.6, -58)), SKIN, 2, .14); f.flat((np.hypot(*(np.array([X, Y]) - np.array(K((-37.4, -58.4))[0])[:, None, None])) < 1.), SKIN[0]); f.flat((np.hypot(*(np.array([X, Y]) - np.array(K((-34.8, -57.8))[0])[:, None, None])) < .9), SKIN[0])
    f.stroke(K((-35, -54), (-30, -51.8 - .3 * j), (-22, -52.6), (-14, -55)), FUR[0], .8)
    for x, L in ((-32, 5), (-24.6, 5.4), (-28.6, 2.6)): f.slab(K((x - 1.4, -53.4), (x + 1.4, -53.2), (x - .2, -53.4 + L)), FANG, .9)
    # goggles: the far glass is black, and in the near one he has wiped a stripe with his thumb
    gx, gy = p['gog'] * 3, p['gog'] * -5; f.limb(K((-20 + gx, -64 + gy), (-9, -66.4 + gy * .6), (-1, -65)), (1.7, 1.9, 1.7), HIDE, -.1, n=20)
    for x, R in ((-28.8, 4.4), (-16.6, 6.4)):
        q = K((x + gx, -62.4 + gy))[0]; f.orb(q[0], q[1], R + 1.5, R + 1.5, BRASS, .0); g = np.hypot(X - q[0], Y - q[1]) < R - .2; f.flat(g, GLASS[0]); f.flat(g & (np.hypot(X - q[0] - 1.4, Y - q[1] - 1.6) > R + .3), GLASS[2])
        if x > -20:
            w = g & (np.abs((X - q[0]) * .26 + (Y - q[1])) < 2.9); f.flat(w, GLASS[1]); o = p['eyes']; f.glow(np.where(w & (np.abs((X - q[0]) * .26 + (Y - q[1])) < 2.9 * o), 1.05 - np.hypot(X - q[0] + 1.2, Y - q[1] - .2) / 6.4, 0), LOOK)
            if o > .3: f.flat(w & (np.abs(X - q[0] + 1.6) < .9) & (np.abs(Y - q[1]) < 2.2 * o), GLASS[0])
        else: f.flat(g & (np.abs((X - q[0]) * .8 + (Y - q[1]) - .6) < .7) & (np.abs(X - q[0]) < 2.6), GLASS[2])
    f.orb(*K((-23 + gx, -64.4 + gy))[0], 1.7, 1.5, BRASS, -.1); ear((-9, -71.4), .22 + e1, .04, 34)
    for x, y, r in p['grime']: f.flat((np.abs(X - CX - x) + np.abs(Y - GROUND - y) < r) & (Y < GROUND), SOOT[2]) if r < 1.6 else f.orb(CX + x, min(GROUND - r * .7, GROUND + y), r, r * .9, SOOT, .1)
    f.p = p; return f
def idle(i):
    t, b, l, l2, l3 = sway(i); u = 2 * t; w = math.cos(tau * u); w2 = math.cos(tau * (u - .07)); lift = math.sin(tau * u)          # two strokes of the wings a turn; the ears turn on their own, like two watchmen
    return figure(o=(1.2 * b, -1. + 2.6 * lift), r=.03 * l2, wing=(-.15 - .75 * w, -.10 - .75 * w2), hd=(-.4 * l, .5 * math.sin(tau * (u - .2)), .05 * l3), ears=(.16 * math.sin(tau * (t - .1)) + .10 * (i in (10, 11)), -.05 + .13 * math.sin(tau * (2 * t - .3)) - .14 * (i in (15, 16, 17))), brush=(2.76 + .10 * math.sin(tau * (u - .25)), .8 * l), scarf=(2.4 * l3, 3. * math.sin(tau * (u - .4))), jaw=.12 + .10 * max(0, l2), eyes={6: .4, 7: .08, 8: .5}.get(i, .9),
        grime=tuple((x + 1.5 * math.sin(tau * (2 * t + o)), y - y * ((t * 1. + o) % 1), 1.5 if k % 2 else 1.1) for k, (x, y, o) in enumerate(((-6, -30, .1), (8, -34, .45), (-29, -16, .7), (14, -38, .85), (-24, -14, .3)))))
AT = steps(BASE, None, dict(o=(8, -6), r=-.10, wing=(.3, .3), hd=(1, 1, .1), ears=(.3, .1), scarf=(-3, 4), brush=(2.95, -2)), dict(o=(17, -14), r=-.22, wing=(-.5, -.5), hd=(3, 2, .2), ears=(.5, .3), jaw=.3, scarf=(-6, 6), brush=(3.2, -5), legs=.4), dict(o=(24, -20), r=-.34, wing=(-1., -1.), hd=(4, 2, .3), ears=(.7, .4), jaw=.6, scarf=(-8, 9), brush=(3.5, -7), legs=.8),
    dict(o=(-34, -14), r=.30, wing=(-1., -1.), fold=.42, hd=(-6, 2, -.18), ears=(1.1, .9), jaw=1.4, eyes=1., scarf=(8, -14), brush=(.7, 0), legs=.6), dict(o=(-74, 5), r=.16, wing=(.75, .75), fold=0., hd=(-7, 1, -.1), ears=(1.2, 1.), jaw=.35, scarf=(10, -10), brush=(.1, 2)), dict(o=(-72, 2), r=-.04, wing=(1., 1.), hd=(-5, 2, .14), jaw=.1, ears=(.5, .3), scarf=(2, 6), brush=(.35, 0), eyes=.5),
    dict(o=(-50, -13), r=-.16, wing=(-.7, -.7), hd=(-1, 0, .1), jaw=.2, eyes=.9, ears=(-.1, -.2), scarf=(-4, 8), brush=(2.5, 0), legs=0.), dict(o=(-24, -12), r=-.10, wing=(.4, .4), ears=(.3, .1), scarf=(-3, 4), brush=(3., 0)), dict(o=(-8, -5), r=-.03, wing=(-.4, -.4), hd=(0, 0, .03), ears=(.1, 0), scarf=(0, 1), brush=(2.8, 0), jaw=.12))
def attack(i):
    f = idle(0) if i == 0 else figure(**AT[i])
    if i in (4, 5):                                               # what a chimney coughs: his own black trail
        s, l = f.solid.copy(), f.lit.copy(); a, b = ((30, -84), (-20, -70)) if i == 4 else ((8, -88), (-52, -56)); f.smoke([(CX + a[0] + (b[0] - a[0]) * u + 3 * math.sin(k * 2.1), GROUND + a[1] + (b[1] - a[1]) * u + 9 * math.sin(k * 1.7), (2.5 + 5 * u) * (1 if i == 4 else .8), .8) for k, u in enumerate(np.linspace(0, 1, 9))], SOOT[1:5], seed=i)
        [sweep(f, CX - 66, GROUND - 84 + 7 * k, 50 - 3 * k, 5.3 if i == 4 else 4.2, 3.5 if i == 4 else 2.7, 3., .7, SMOKE_LIGHT) for k in (0, 1)]; f.lit = np.where(s, l, f.lit)
    if i in (5, 6): f.glow(blast(CX - 122, GROUND - 48, 18 if i == 5 else 15, 1.1 if i == 5 else .45, 4 + i) * (~f.solid), RED); sparks(f, [(CX - 121 + (13 + 5 * (i - 5)) * math.cos(k * 1.1), GROUND - 48 + (13 + 5 * (i - 5)) * math.sin(k * 1.1), 1.2) for k in range(6)], RED)
    if i == 7: sparks(f, [(CX - 112 + 22 * k, GROUND - 52 - 9 * math.sin(k * 1.5), 1.2 - .1 * k) for k in range(4)], RED)      # what he takes goes home with him
    return f
SMOKE_LIGHT = ramp('30384a', '5a6678', '9aa6b0', 'd4dcdc', 'f6f8f4'); RED = ramp('4a0a1c', 'a81c34', 'ec4a4a', 'ffa080', 'fff0dc')
CT = steps(BASE, None, dict(o=(5, -8), r=-.10, wing=(.4, .4), brush=(2.2, -1), legs=0., ears=(.2, .1), scarf=(-3, 5)), dict(o=(11, -14), r=-.26, wing=(-.8, -.8), brush=(1.35, 2), legs=0., ears=(.4, .3), hd=(1, 1, .2), scarf=(-6, 7)), dict(o=(13, -17), r=-.38, wing=(-1., -1.), brush=(.75, 4), jaw=.4, hd=(2, 2, .3)), dict(o=(-8, -14), r=.22, wing=(.6, .6), brush=(2.5, 7), legs=.5, hd=(-2, 0, -.1), ears=(.9, .7), jaw=.8, scarf=(8, -8)), dict(o=(-10, -10), r=.10, wing=(1., 1.), brush=(2.85, 9), jaw=.5, ears=(.6, .5), scarf=(4, 0)), dict(o=(-8, -18), r=-.12, wing=(-.9, -.9), brush=(3.25, 9), ears=(.1, .1), scarf=(-4, 8)), dict(o=(-10, -9), r=.12, wing=(1., 1.), brush=(2.75, 9), ears=(.6, .4), scarf=(5, -2)), dict(o=(-7, -16), r=-.10, wing=(-.9, -.9), brush=(3.2, 7), jaw=.2, ears=(.1, .1), scarf=(-3, 7)), dict(o=(-4, -8), r=.05, wing=(.7, .7), brush=(2.8, 4), legs=.2, ears=(.4, .2), scarf=(3, 0)), dict(o=(-1, -6), r=0., wing=(-.5, -.5), brush=(2.8, 1), legs=0., ears=(.05, 0), scarf=(0, 2), jaw=.12), None)
def cast(i):
    if i in (0, 11): return idle(0)
    f = figure(**CT[i])
    if i == 3: f.smoke([(CX + 48 + 5 * math.cos(k * 2), GROUND - 28 + 5 * math.sin(k * 2), 3.4, .8) for k in range(4)], SOOT[1:5], seed=2)
    if 4 <= i <= 9:                                               # one good knock on the brush, and twenty years of chimneys go to you
        k = i - 4; q = min(1, .4 + .25 * k); x0 = -46 - 13 * k; s, a0 = f.solid.copy(), f.air.copy(); sc = (1, 1, 1, .95, .75, .45)[k]; B = [(CX + x0 + 9 * k * math.cos(j * 2.4) * .8 + 10 * math.cos(j * 2.4), GROUND - 36 + (9 + 3 * k) * math.sin(j * 1.7 + .5), (5 + 2 * (j % 3) + 1.5 * k) * sc, 1.) for j in range(12)]
        f.smoke(B, SOOT[1:5], seed=4 + i % 2, over=False); h = (noise(X * .4 + i * 3, Y * .4 + i, 19) - .84) * 4.; f.glow(np.where(f.air & ~s & ~a0 & (h > 0), .25 + h, 0) * sc, LOOK)
        if i == 4: sparks(f, [(CX - 40 + 15 * math.cos(n * .9), GROUND - 38 + 15 * math.sin(n * .9), 1.2) for n in range(7)], SMOKE_LIGHT)
    return f
HT = steps(BASE, dict(o=(20, -8), r=.42, wing=(.4, -.6), fold=.25, hd=(3, -2, .4), ears=(1.2, -.7), jaw=1.1, eyes=.15, gog=1., brush=(1.9, 3), scarf=(-16, 6), grime=((-22, -60, 2.), (-30, -48, 1.6), (-26, -76, 1.5), (-34, -66, 1.2))), dict(o=(31, -5), r=.62, wing=(.7, -.3), fold=.35, hd=(4, -2, .5), ears=(1.4, -.9), gog=1.5, brush=(2.3, 5), grime=((-30, -54, 2.), (-42, -40, 1.6), (-36, -80, 1.5), (-46, -64, 1.2))), dict(o=(29, 5), r=.30, wing=(1., .8), fold=0., hd=(1, 1, .1), ears=(.6, .4), jaw=.4, eyes=.4, gog=.8, brush=(2.7, 2), scarf=(-4, 10), grime=((-34, -26, 2.), (-50, -18, 1.6), (-42, -52, 1.5), (-52, -34, 1.2))), dict(o=(20, -7), r=.04, wing=(-.8, -.8), hd=(0, 0, 0.), ears=(.1, -.2), jaw=.3, eyes=.7, gog=.4, brush=(2.8, 0), scarf=(4, 6), grime=((-36, -3, 2.), (-44, -14, 1.5))), dict(o=(10, -4), r=-.05, wing=(.6, .6), ears=(.4, .2), gog=.1, jaw=.2, eyes=.9, scarf=(2, -2), grime=()), dict(o=(3, -2), r=0., wing=(-.5, -.5), ears=(.1, 0), gog=0., jaw=.12, scarf=(1, 2)), None)
def hurt(i): return idle(0) if i == 6 else figure(**HT[i])
DT = steps(BASE, dict(HT[0]), dict(HT[1]), dict(o=(30, -14), r=.9, wing=(-1., -.6), fold=.3, hd=(3, -1, .4), ears=(.9, -.4), jaw=1., eyes=.5, gog=1., brush=(1.2, 6), scarf=(-10, -8), grime=((-20, -30, 1.6), (-30, -20, 1.4))), dict(o=(22, 0), r=1.7, wing=(-.7, -1.), fold=.4, ears=(.3, .8), brush=(.4, 10), scarf=(-14, -14), grime=()), dict(o=(12, 17), r=2.5, wing=(-1., -.8), fold=.2, ears=(-.4, .3), brush=(-.2, 14), scarf=(0, -10), eyes=.3), dict(o=(6, 31), r=3.0, wing=(-.4, -.6), fold=.1, ears=(.9, -.6), hd=(0, -6, -.4), jaw=.3, brush=(-.4, 16), scarf=(4, 0), eyes=.2, legs=1.), dict(o=(4, 33), r=2.9, wing=(.1, -.2), fold=.0, ears=(1.1, -.8), hd=(0, -7, -.5), eyes=.1, clean=1.), dict(eyes=.8, clean=1., ears=(.7, -.4)), dict(eyes=.1), dict(eyes=.7, ears=(1.1, -.8)), dict(eyes=.05, ears=(1.4, -1.1), wing=(.2, 0.)))
def death(i):
    f = figure(**DT[min(i, len(DT) - 1)])
    if 5 <= i <= 10:                                              # the only bath of his life: it all comes off at once, and he was white
        k = i - 5; q = (.7, 1.25, 1.15, .9, .6, .3)[k]; s = f.solid.copy(); f.smoke([(CX + 6 + (30 + 9 * k) * math.cos(j * 1.13) * (.5 + .5 * ((j * 7) % 5) / 4), GROUND - 7 - (10 + 5 * k) * abs(math.sin(j * 1.9 + .3)) - 2 * k, (7 + 2.5 * (j % 3)) * q, 1.) for j in range(17)], SOOT[1:5], over=i == 6, seed=3)
    f.gone = {11: .10, 12: .27, 13: .47, 14: .68, 15: .90, 16: 9}.get(i, 0); return f
CLIPS = dict(idle=(idle, 24), attack=(attack, 10), cast=(cast, 12), hurt=(hurt, 7), death=(death, 17)); STRIKES = dict(attack=[5]); VOICE, LIGHT, BITS = 'bat', LOOK, SOOT
