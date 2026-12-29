"""Cerebro en Frasco: he has had nothing to do but think for a hundred and twelve years. He taps the glass where his forehead would be: he already knew."""
import kit; CANVAS = (300, 168, 176, 146); kit.canvas(*CANVAS)
from kit import *
BRAIN = ramp('48102e', '96305a', 'd8607e', 'f6a0a4', 'ffd8ca'); JUICE = ramp('0e2a1e', '24602c', '5ca434', 'a8d844', 'e6f68c'); COPPER = ramp('28100f', '6c2c1e', 'b45c30', 'e6964e', 'fdd394'); RUBBER = ramp('0a2230', '155464', '2c929c', '72ccc8', 'c8f6ea'); IRON = ramp('12121e', '303448', '5e667e', '9ea8b4', 'dce2e0'); BALL = ramp('6a4a66', 'c0aebc', 'f0e8e4', 'ffffff'); PANE = ramp('16303a', '4a7a80', 'a4d4cc', 'eafff4')
ZAP = ramp('5a1a7a', 'a836c4', 'ea6adc', 'ffbcec', 'ffffff')
PALETTE = BRAIN + JUICE + COPPER + RUBBER + IRON + BALL + PANE
#  o, r: where the base is and its turn; lean: how far the jar goes with it; lv: how full it is, slo: how the liquid slopes; br: where the brain floats and its turn, sw: how swollen; ea, eb: each eye (x, y); look, eyes, brow; talk: the loudspeaker
#  h1, a1, g1, k1: elbow, wrist, where the fingers point and what they do (0 open, 1 one finger, 2 fist) of the glove in front; the 2s, the other; feet: the four of them; bub: where the bubbles are in their way up; need: the needle
BASE = dict(o=(2., -30.), r=0., lean=0., sq=1., lv=.86, slo=0., br=(0., 0., 0.), sw=1., ea=(-8.6, -20.), eb=(5.4, -19.4), look=(-.8, .1), eyes=.8, brow=.3, talk=0., h1=(-39., -46.), a1=(-32., -70.), g1=-.25, k1=1, h2=(38., -44.), a2=(31., -27.), g2=2.7, k2=2, feet=((-29., 0.), (-13., -1.), (17., -1.), (32., 0.)), bub=0., need=.2, crack=0, glass=1., wire=0., spark=0., puddle=0., stem=0., limp=0.)
def figure(**kw):
    p = dict(BASE); p.update(kw); f = Fig(); c, s = math.cos(p['r']), math.sin(p['r']); ox, oy = CX + p['o'][0], GROUND + p['o'][1]
    def at(q): v = q[1] * (p['sq'] if q[1] < 0 else 1); x = q[0] + p['lean'] * (min(0, v) / 54) ** 2; return (ox + x * c - v * s, min(GROUND + .5, oy + x * s + v * c)) + tuple(q[2:])
    P = lambda *L: [at(q) for q in L]; F = lambda q: (CX + q[0], min(GROUND + .5, GROUND + q[1]))
    if p['puddle'] > 0:
        k = p['puddle']; m = f.form([(CX + x * k + 2, GROUND + min(.6, y)) for x, y in ((-46, .6), (-38, -2), (-22, -3.6), (-4, -2.6), (12, -4), (30, -2.4), (44, .6), (20, 1), (-20, 1))], JUICE, 3, .16)
    def leg(root, q, lo, out):                                      # a crab's, of copper and iron, that somebody took from a piano
        a, z = at(root), F(q); kx, ky = (a[0] * .42 + z[0] * .58) + out * 6, min(a[1] - 3, z[1] - 22 + .3 * (z[1] - GROUND)); d = math.atan2(ky - a[1], kx - a[0]); n = (-math.sin(d), math.cos(d))
        f.form([(kx - out * 3.4, ky - 1), (kx + out * 1.6, ky - 3), (kx + out * 3.2, ky + 2), (z[0] + 1.6 * out, z[1] - 7), (z[0] + 2.4, z[1] + .4), (z[0], z[1] - 1.6), (z[0] - 2.6, z[1] + .4), (z[0] - 1.4 * out, z[1] - 7), (kx - out * 2.4, ky + 6)], IRON, 3, lo + .06)
        f.form([(a[0] - n[0] * 5, a[1] - n[1] * 5), (kx - n[0] * 3.6, ky - n[1] * 3.6), (kx + math.cos(d) * 3, ky + math.sin(d) * 3), (kx + n[0] * 3.4, ky + n[1] * 3.4), (a[0] + n[0] * 5.4, a[1] + n[1] * 5.4)], COPPER, 4, lo + .04); f.orb(kx, ky, 2.6, 2.6, IRON, lo + .16)
    leg((-12, 9), p['feet'][1], -.22, -1); leg((14, 9), p['feet'][2], -.22, 1)
    # the hose that goes round behind, from the base to the lid
    w = p['wire']; f.limb(P((20, 6), (31 + w, 2), (33 + 2 * w, -18), (30 + 2 * w, -40), (20 + w, -56), (8, -58)), (2.6, 2.6, 2.6, 2.6, 2.6), IRON, .02, lambda t_, d_: np.where((t_ * 26) % 1 < .3, -.2, .06), n=70)
    def arm(port, e, h, g, kind, lo, near):                         # a rubber gauntlet, of those for touching what must not be touched, put on from inside
        a, E, B = at(port), F(e), F(h); f.orb(a[0], a[1], 6.6, 6.6, COPPER, lo + .04); m = np.hypot(X - a[0], Y - a[1]) < 4.6; f.flat(m, RUBBER[0])
        mid = ((a[0] + E[0]) / 2 + (0 if near else 1), (a[1] + E[1]) / 2 + 3.4); m2 = ((E[0] + B[0]) / 2 + (-1.6 if near else 1.6), (E[1] + B[1]) / 2 + .6)
        f.limb([a, mid, E, m2, B], (4.2, 5., 5.8, 5., 5.2, 4.4, 3.2), RUBBER, lo - .04, lambda t_, d_: np.where((t_ < .62) & ((t_ * 17) % 1 < .30), -.24, .04), n=60)
        z = 1. - .0 * p['limp']; t, n = (math.cos(g), math.sin(g)), (-math.sin(g), math.cos(g)); L = lambda *M: [(B[0] + t[0] * u + n[0] * v, min(GROUND + .5, B[1] + t[1] * u + n[1] * v)) + tuple(q) for u, v, *q in M]; sd = 1 if near else -1
        if kind == 2:
            f.form(L((-4, -4.6), (1, -6), (7, -5.6), (9.4, -1), (8.6, 4.4), (2, 5.6), (-4, 4.4)), RUBBER, 4, lo + .10); [f.stroke(L((4.4 + k * .5, -4 + k * 2.6), (8.8, -3.4 + k * 2.4)), RUBBER[1], .5) for k in range(3)]; f.limb(L((0, 4 * sd), (4, 5.4 * sd), (7, 2.4 * sd)), (2.2, 2.2, 1.6), RUBBER, lo + .16, n=16, line=RUBBER[0])
        else:
            for k in range(4):
                v = -4.6 + 3.1 * k; cu = (kind == 1 and k != (0 if near else 3)); ln_ = (6.4 if cu else 13.6) - abs(k - 1.5) * .9
                if cu: f.limb(L((3, v), (7.6, v * 1.1), (6.2, v + 1.4 * sd)), (2.3, 2.2, 1.8), RUBBER, lo + .06, n=14, line=RUBBER[0])
                else: f.limb(L((3, v), (ln_ * .6, v * 1.35), (ln_, v * (1.5 + .3 * p['limp']) + 3 * p['limp'])), (2.4, 2.2, 1.6), RUBBER, lo + .10, n=20, line=RUBBER[0])
            f.form(L((-4, -4.4), (1, -6), (6, -5), (6.4, 4.6), (1, 5.8), (-4, 4.2)), RUBBER, 4, lo + .08); f.limb(L((0, 4 * sd), (3.4, 7.4 * sd), (7.4, 8.4 * sd)), (2.4, 2.2, 1.7), RUBBER, lo + .12, n=16, line=RUBBER[0])
        f.form(L((-7.4, -4), (-3.4, -5.8), (-2, -4.6), (-2, 4.6), (-3.4, 5.8), (-7.4, 4)), RUBBER, 2, lo + .20)              # the rolled edge
    arm((21, -13), p['h2'], p['a2'], p['g2'], p['k2'], -.08, 0)
    # the jar
    out = [(-20, 1), (-23, -9), (-23.6, -27), (-22, -41), (-16.4, -50), (-9, -54), (9, -54), (16.4, -50), (22, -41), (23.6, -27), (23, -9), (20, 1)]; J = f.form(P(*out), PANE, 4, -.02); I = ring(P(*[(x * .925, -26 + (y + 26) * .955) for x, y in out])) & J
    U, V = (X - ox) * c + (Y - oy) * s, -(X - ox) * s + (Y - oy) * c; bx, by, ba = p['br']
    f.rgb[I] = PANE[0]; g = I & (np.abs(U + 14 - V * .02) < 1.4); f.rgb[g & CHECK] = PANE[1]
    sy = 2 - 54 * p['lv']; mid_ = at((0, sy)); line = mid_[1] + p['slo'] * (X - mid_[0]) + .8 * np.sin(X * .35 + p['bub'] * tau) * min(1, abs(p['slo']) * 6 + .3); q = I & (Y > line)
    v = .74 - .019 * np.abs(U + 4) - .006 * (Y - line) + .10 * (noise(U * .13, V * .13 + p['bub'] * 2, 3) - .5); f.rgb[q] = np.array(JUICE, np.uint8)[np.clip(np.floor(v * 5 + (BAYER - .5) * .7), 0, 4).astype(int)[q]]; f.rgb[q & (Y < line + 1.5)] = JUICE[4]
    clip = lambda m: m & I
    def inside(draw):                                               # what is drawn in here does not come out of the glass
        a_, b_ = f.solid.copy(), f.rgb.copy(); draw(); o = ~I; f.rgb[o] = b_[o]; f.solid = a_; f.lit &= I
    def guts():
        Bq = about((0, 0), ba, (bx + .6, by - 32)); K = lambda *L: P(*[Bq((q_[0] * p['sw'], q_[1] * p['sw']) + tuple(q_[2:])) for q_ in L]); st = p['stem']
        for n_ in range(13):                                         # bubbles, that rise from the bottom and get lost at the top
            t_ = (p['bub'] * (1 + n_ % 2) + n_ * .37) % 1; x, y = at((-17 + (n_ * 13) % 35 + 1.4 * math.sin(t_ * 9 + n_), 0 - 50 * t_))[:2]; z = .5 + .45 * (n_ % 3)
            if y > line[0, min(W - 1, max(0, int(x)))] + 1.5 and p['lv'] > .1: k = np.hypot(X - x, Y - y); f.rgb[I & (k < z + .5)] = JUICE[4]; f.rgb[I & (k < z - .5)] = JUICE[3]
        # the marrow and the nerves that hang from it
        f.limb(K((7, 8), (9 + st, 16), (6 + 2.4 * st, 23), (8 + 4 * st, 30)), (3.4, 2.8, 2.2, 1.2), BRAIN, -.10, lambda t_, d_: np.where((t_ * 7) % 1 < .3, -.16, 0), n=40)
        for a, b_, w_ in ((3, 17, 1.), (12, 15, -1.2), (15, 12, .6)): f.limb(K((a, 7), (a + 1.6 * w_ + st, 7 + b_ * .5), (a - w_ + 2.4 * st, 7 + b_)), (1., .9, .6), BRAIN, .0, n=24)
        for (ex, ey), z in ((p['eb'], 5.6), (p['ea'], 6.4)):          # nerve of each eye
            e = at((ex, ey)); r0 = K((-5 if z > 6 else 3, 8))[0]; f.limb([r0, ((r0[0] + e[0]) / 2 + 2, (r0[1] + e[1]) / 2 + 1), (e[0] + 2, e[1] - 1)], (2., 1.7, 1.9), BRAIN, -.02, n=20)
        f.form(K((8, 3), (15, 2), (18, 7), (14, 12), (8, 11)), BRAIN, 3, -.12); [f.stroke(K((9, 5 + k * 2.2), (13, 5.6 + k * 2), (17, 5 + k * 1.8)), BRAIN[0], .45) for k in range(3)]
        m = f.form(K((-17, 3), (-18.6, -3), (-16, -9), (-11, -12), (-7, -15.4), (0, -14.6), (4, -16), (10, -13.6), (14, -10.4), (18, -6), (18.6, 1), (15, 6), (9, 6.6), (3, 9), (-4, 7.4), (-10, 9), (-15, 7)), BRAIN, 6, .08, .10)
        for L in (((-14.6, 2), (-12, -2), (-14, -6), (-10, -9)), ((-9, 5), (-8.6, 1), (-5, -1), (-7.4, -5), (-4, -8)), ((-3, 6), (0, 3), (-1.4, -1), (2.4, -3), (.6, -8), (3, -12)), ((5.4, 5), (5, 1), (9, -1), (7, -5), (10, -9)), ((12.4, 3), (11.6, -.6), (15.4, -2.4), (13.4, -6)), ((-9.4, -11.6), (-5, -12), (-2.4, -10)), ((-17, -1), (-15.6, -2.6)), ((5, -14), (8, -12), (7, -9.6))): f.stroke(K(*L), BRAIN[0], .85); f.stroke([(x_ - 1.1, y_ - 1.1) for x_, y_ in K(*L)], BRAIN[4], .5, m)
        for (ex, ey), z, n_ in ((p['eb'], 5.6, 1), (p['ea'], 6.4, 0)):
            x, y = at((ex, ey))[:2]; f.orb(x, y, z, z, BALL, .20); b_ = np.hypot(X - x, Y - y) < z; o = p['eyes']
            u, w_ = x + p['look'][0] * z * .36, y + p['look'][1] * z * .36; f.flat(b_ & (np.hypot(X - u, Y - w_) < z * .58), COPPER[1]); f.glow(np.where(b_ & (np.hypot(X - u, Y - w_) < z * .46), .80 - .13 * np.hypot(X - u + 1, Y - w_ + 1), 0), ZAP); f.flat(b_ & (np.hypot(X - u, Y - w_) < z * .24), BRAIN[0]); f.flat(b_ & (np.hypot(X - u + z * .34, Y - w_ + z * .36) < .75), BALL[3]); f.stroke([(x + z * .5, y + z * .5), (x + z * .82, y + z * .2)], BRAIN[2], .4, b_)
            if o < 1: k = b_ & (Y < y - z + 2 * z * (1 - o) + (.36 * p['brow'] * (-1 if n_ else 1)) * (X - x)); f.ink(k, BRAIN, np.clip(.62 - .05 * (Y - y), 0, 1)); e_ = k & ~np.roll(k, -1, 0) & np.roll(b_, 0, 0); f.flat(e_, BRAIN[0])
    inside(guts)
    for a, b_, w_, col in (((-19.6, -40), (-20.4, -12), 1.3, 3), ((-16.8, -44), (-17, -38), .8, 3), ((-16.6, -18), (-16.4, -9), .7, 2), ((18.6, -38), (19.6, -14), .6, 2)): f.stroke(P(a, ((a[0] + b_[0]) / 2 - .6, (a[1] + b_[1]) / 2), b_), PANE[col], w_, J)
    if p['crack']:
        for n_, L in enumerate((((-6, -20), (-11, -14), (-9, -8), (-14, -4)), ((-6, -20), (0, -25), (-2, -34), (4, -41)), ((-6, -20), (-13, -26), (-20, -25)), ((0, -25), (9, -22), (13, -28), (21, -27)), ((-8, -7), (1, -9), (7, -3)))):
            if n_ < p['crack']: f.stroke(P(*L), PANE[3], .55, J); f.stroke([(x_ + 1, y_ + 1) for x_, y_ in P(*L)], PANE[0], .4, J)
    # lid, with its two horns, and the wheel that nobody should turn
    for x, h_, l_ in ((-7, 66, -4), (8, 65, 4)):
        f.limb(P((x, -58), (x + l_ * .5, -62), (x + l_, -h_)), (1.5, 1.2, 1.), IRON, .1, n=20); q_ = at((x + l_, -h_ - 1.4)); f.orb(q_[0], q_[1], 2.9, 2.9, COPPER, .16)
        if p['spark'] > .05: f.glow(np.clip((.45 + .6 * p['spark']) * (1.25 - np.hypot(X - q_[0], Y - q_[1]) / (2.6 + 2.2 * p['spark'])), 0, 1) * (np.hypot(X - q_[0], Y - q_[1]) < 2.6 + 2.2 * p['spark']), ZAP)
    f.form(P((-11.4, -52), (-12.4, -55.6), (-9, -58.4), (0, -60), (9, -58.4), (12.4, -55.6), (11.4, -52), (0, -50.6)), COPPER, 4, .08); f.stroke(P((-11.6, -54.4), (0, -52.8), (11.6, -54.4)), COPPER[0], .6); [f.flat(np.hypot(X - at((x, -55.4 + .02 * x * x * -.3))[0], Y - at((x, -55.6))[1]) < .75, COPPER[4]) for x in (-8, -3, 3, 8)]
    # the base: loudspeaker, dial and patience
    leg((-17, 10), p['feet'][0], .02, -1); leg((19, 10), p['feet'][3], -.06, 1)
    b = f.form(P((-22, -4), (0, -2.4), (22, -4), (25, 0), (25.4, 7), (22, 14), (10, 16.4), (-10, 16.4), (-22, 14), (-25.4, 7), (-25, 0)), COPPER, 6, .04, .08); vg = b & (noise(X * .3 - ox * .3 + 9, Y * .3 - oy * .3, 17) > .80); f.rgb[vg] = RUBBER[2]; f.rgb[vg & CHECK] = RUBBER[1]
    f.stroke(P((-24.6, .4), (0, 2.4), (24.6, .4)), COPPER[4], .6); f.stroke(P((-24.6, 1.8), (0, 3.8), (24.6, 1.8)), COPPER[0], .6); f.stroke(P((-22, 13), (0, 15), (22, 13)), COPPER[1], .6)
    tk = p['talk']; m = ring(P((-19, 4.6), (-7, 5.6), (5, 5.4), (6.4, 8.6), (4.6, 12.6 + tk), (-7, 13.4 + 1.6 * tk), (-18.6, 11.6 + tk), (-20.4, 8))) & b; f.flat(m, IRON[0]); f.glow(np.where(m, tk * (.62 - .035 * np.abs(U + 7)) * (.75 + .25 * np.sin(U * 2.2)), 0), ZAP) if tk > .15 else None
    for k in range(7): x = -17.4 + 3.6 * k; f.stroke(P((x, 5.6), (x + .3, 12.4 + tk)), IRON[3 if k % 2 else 4], .85, m)
    x, y = at((14.4, 8.6))[:2]; f.orb(x, y, 5., 5., IRON, .1); f.flat(np.hypot(X - x, Y - y) < 3.7, BALL[2]); a = -2.6 + 2.2 * p['need']; f.stroke([(x, y + 1), (x + 3 * math.cos(a), y + 1 + 3 * math.sin(a))], BRAIN[1], .55); [f.flat((np.abs(X - .5 - round(x + 2.8 * math.cos(u) - .5)) < .5) & (np.abs(Y - .5 - round(y + 2.8 * math.sin(u) - .5)) < .5), IRON[1]) for u in (-2.6, -1.57, -.54)]
    arm((-21, -10.6), p['h1'], p['a1'], p['g1'], p['k1'], .04, 1)
    f.at = at; f.p = p; return f
def idle(i):
    t, b, l, l2, l3 = sway(i); k = {4: 1., 5: .1, 7: 1., 8: .1}.get(i, 0.); hm_ = max(0., math.sin(tau * (t - .42)))                     # tac, tac: he is waiting for you to get there on your own
    return figure(o=(2 + .5 * l2, -30 + 1.0 * b), r=.012 * l2, lean=.5 * l3, slo=.05 * l2, br=(.9 * l3, -1.3 * l2, .035 * l3), sw=1 + .022 * l, ea=(-8.6 + .6 * l3, -20 - .9 * l2), eb=(5.4 + .7 * l3, -19.4 - 1.0 * l3), stem=.8 * l3, look=(-.8 + .5 * k + 1.2 * hm_ * (i > 12), .1 - .9 * hm_), eyes={13: .4, 14: .04, 15: .5}.get(i, .84), brow=.3 - .8 * hm_, bub=t, need=.2 + .06 * math.sin(tau * 3 * t) + .3 * k, talk=.5 * max(0, math.sin(tau * (t * 4 + .2))) * hm_,
        a1=(-32 + 2.6 * k + .4 * l2, -70 + .7 * b), h1=(-39 + .5 * k, -46 + 1.0 * b), g1=-.25 + .18 * k + .04 * l2, h2=(38 + .5 * l2, -44 + .8 * b), a2=(31, -27 + b), wire=.5 * l3, spark=.35 * max(0, math.sin(tau * (t * 2 - .1))) ** 6)
def ST(*L): return steps(dict(BASE, bub=.0), *L)
AT = ST(None, dict(o=(7, -28), r=.07, lean=2, slo=-.08, br=(-1, 1, -.08), eyes=.7, brow=.7, a1=(-26, -58), h1=(-37, -39), g1=.1, k1=0, a2=(35, -44), h2=(42, -32), g2=-2.4, k2=0, need=.5, spark=.4, bub=.1), dict(o=(13, -25), r=.16, lean=4, slo=-.18, br=(-2.4, 1.6, -.14), sw=1.05, eyes=.5, brow=1.1, a1=(-16, -66), h1=(-32, -48), g1=.35, a2=(39, -62), h2=(47, -45), g2=-2.7, need=.75, spark=.7, look=(-.6, .3), feet=((-24, 0), (-9, -1), (22, -1), (37, 0)), bub=.22), dict(o=(18, -22), r=.27, lean=6, slo=-.28, br=(-3, 2.4, -.2), sw=1.10, eyes=.26, brow=1.6, a1=(-10, -70), h1=(-28, -54), g1=.45, a2=(43, -66), h2=(52, -48), g2=-2.8, need=1., spark=1.1, feet=((-17, 0), (-3, -1), (28, -1), (43, 0)), bub=.36, talk=.4),
    dict(o=(-6, -35), r=-.10, lean=-5, sq=1.05, slo=.22, br=(3, -1, .12), sw=1.06, eyes=1., brow=1.2, ea=(-7, -20), a1=(-50, -52), h1=(-44, -34), g1=-2.7, k1=0, a2=(38, -34), h2=(44, -52), g2=.9, spark=1.4, talk=.8, feet=((-38, -9), (-22, -5), (16, -1), (31, 0)), look=(-1.1, .1), bub=.5), dict(o=(-31, -27), r=-.36, lean=-8, sq=.98, slo=.40, br=(-3.6, -1.6, -.12), sw=1.14, ea=(-12.6, -19), eb=(1.4, -20), eyes=1.15, brow=1.6, a1=(-82, -40), h1=(-68, -50), g1=2.9, k1=0, a2=(24, -42), h2=(14, -56), g2=.2, spark=1.6, talk=1.2, feet=((-62, 0), (-46, -1), (0, -1), (17, 0)), look=(-1.1, .3), need=1.2, bub=.6, wire=3),
    dict(o=(-31, -26), r=-.32, lean=-6, slo=.18, a1=(-80, -36), h1=(-68, -46), g1=2.7, br=(-3, -1, -.08), sw=1.05, spark=.9, talk=.7, eyes=1., brow=1.2, bub=.7, wire=1), dict(o=(-19, -28), r=-.10, lean=-1, slo=-.22, br=(1.6, 0, .1), sw=1., ea=(-8, -20), eb=(6, -19), eyes=.7, brow=.5, a1=(-58, -40), h1=(-56, -26), g1=2.6, a2=(17, -30), h2=(23, -46), g2=2.2, spark=.4, talk=.2, feet=((-49, 0), (-33, -5), (0, -1), (15, 0)), look=(-.8, .1), need=.6, bub=.8, wire=-1), dict(o=(-6, -29.4), r=.03, lean=1, slo=.12, br=(-1, .5, -.05), ea=(-8.6, -20), eb=(5.4, -19.4), a1=(-42, -58), h1=(-46, -40), g1=.6, k1=1, a2=(24, -28), h2=(31, -45), g2=2.6, k2=2, spark=.15, talk=0, feet=((-34, 0), (-20, -1), (12, -4), (27, 0)), need=.3, bub=.88, wire=0),
    dict(o=(1, -30), r=.0, lean=0, slo=-.04, br=(.3, 0, .01), a1=(-33, -69), h1=(-39.6, -46), g1=-.18, a2=(31, -27), h2=(38, -44), g2=2.7, feet=BASE['feet'], eyes=.8, brow=.3, spark=0, need=.22, bub=.96))
def attack(i):
    f = idle(0) if i == 0 else figure(**AT[i]); air = ~grow(f.solid); h = [f.at((-11, -67.4)), f.at((12, -66.4))]
    if i in (2, 3): f.glow(bolt(h[0], h[1], 11 + i, 3.4, 1. if i == 2 else 1.4, 1) * air, ZAP)
    if i == 4: f.glow(np.maximum(bolt(h[0], h[1], 21, 4, 1.4, 2), bolt(h[0], (CX - 62, GROUND - 66), 5, 6, 1.1, 2) * .8) * air, ZAP)
    if i == 5:
        t_ = (CX - 124, GROUND - 26); b_ = np.maximum(bolt(h[0], t_, 8, 8, 1.9, 3), .8 * bolt(h[1], (t_[0] + 6, t_[1] - 8), 30, 6, 1.1, 2)); f.glow(np.maximum(b_, blast(*t_, 19, 1., 6)) * air, ZAP); dust(f, CX - 122, GROUND - 1, 6, 17, .9, 3)
        for n in range(3): d = np.hypot(X - h[0][0] - 8, Y - h[0][1] - 12); f.glow(np.where((np.abs(d - 34 - 9 * n) < 1.1) & (np.abs(np.arctan2(Y - h[0][1] - 12, h[0][0] + 8 - X)) < .75) & ((d * 0 + np.arctan2(Y - h[0][1] - 12, X - h[0][0] - 8) * 20) % 2.4 < 1.7), .5 - .12 * n, 0) * air, ZAP)          # a headache, seen from outside
    if i == 6: t_ = (CX - 124, GROUND - 26); f.glow(np.maximum(bolt(h[0], t_, 17, 10, .8, 2) * .62, blast(*t_, 20, .42, 9)) * air, ZAP); dust(f, CX - 122, GROUND - 3, 6, 21, .7, 3)
    return f
SIT = dict(o=(4., -19.), r=-.04, lean=-1.5, feet=((-36., 0.), (-24., -1.), (28., -1.), (42., 0.)), h1=(-33., -11.), a1=(-26., -27.), g1=-.95, k1=2, h2=(39., -26.), a2=(20., -15.), g2=3., k2=0)
CT = ST(None, dict(o=(3, -27), a1=(-34, -58), h1=(-40, -38), g1=-.4, a2=(30, -24), h2=(39, -38), eyes=.6, bub=.1, slo=.06), dict(o=(4, -22), r=-.01, feet=((-33, 0), (-19, -1), (23, -1), (37, 0)), a1=(-31, -40), h1=(-37, -22), g1=-.7, k1=2, a2=(26, -20), h2=(40, -32), g2=2.9, k2=0, eyes=.45, slo=-.10, br=(0, 1.6, -.05), bub=.2), dict(SIT, eyes=.3, slo=.08, look=(-.3, -.8), br=(-1, 1, -.08), bub=.3, talk=.2), dict(eyes=.9, look=(-.6, -1.), brow=-.6, sw=1.05, br=(-1, -.6, -.06), spark=.5, bub=.42, slo=0), dict(sw=1.11, br=(-1, -1.4, -.04), spark=.7, bub=.54, talk=.4), dict(eyes=.62, brow=1.2, look=(-.9, -.4), sw=1.07, spark=.8, bub=.66), dict(sw=1.12, brow=1.5, eyes=.55, talk=.7, bub=.78), dict(sw=1.05, spark=.5, eyes=.7, look=(-1., 0), talk=.3, bub=.9),
    dict(o=(4, -25), r=0, lean=0, feet=((-31, 0), (-15, -1), (19, -1), (34, 0)), a1=(-33, -48), h1=(-39, -30), g1=-.6, k1=1, a2=(28, -23), h2=(39, -36), g2=2.8, k2=2, sw=1.02, slo=-.12, eyes=.8, brow=.4, spark=.1, talk=0, br=(1, 1.5, .05), bub=1.02), dict(o=(2, -29), feet=BASE['feet'], a1=(-32.6, -66), h1=(-39, -43), g1=-.3, a2=(31, -26.4), h2=(38, -43), g2=2.7, sw=1., slo=.06, br=(.4, -.6, .02), brow=.3, spark=0, bub=1.1), None)
def cast(i):
    if i in (0, 11): return idle(0)
    f = figure(**CT[i])
    if 4 <= i <= 8:                                                # what he is thinking can be seen, and it is about you
        far = ~grow(grow(f.solid)); k = (.55, .85, 1., 1., .6)[i - 4]; x, y = CX - 58, GROUND - 92; a = np.arctan2(Y - y, X - x); d = np.hypot((X - x) / 1.25, Y - y); R = 19.5 + 2.2 * np.abs(np.sin(a * 3.5 + .4)); z = min(1., .55 + .22 * (i - 4))
        f.glow(np.where(np.abs(d - R * z) < 1.05, .82 * k, 0) * far, ZAP)
        for u, v, q in ((-34, -66, 3.4), (-26, -62, 2.2)): f.glow(np.where(np.abs(np.hypot(X - CX - u, Y - GROUND - v) - q) < .8, .6 * k, 0) * far, ZAP)
        if i >= 5:                                                 # you, small, with your sword; and then you, less well
            fall = (i >= 7); w = lambda pts, wd=.8: tube([(x + (-(v + 1) * 1. if fall else u), y + (u * .9 + 9 if fall else v)) for u, v in pts], (wd, wd), 14)[0]
            m = w(((0, -2), (0, 5)), 1.5) | w(((0, 5), (-3, 11))) | w(((0, 5), (3, 11))) | w(((0, 0), (-5, 1))) | w(((0, 0), (5, 2))) | (np.hypot(X - x - (6 if fall else 0), Y - y - (9 if fall else -6)) < 2.9); sw_ = w(((-5, 3), (-6, -8)), .6) if not fall else tube([(x - 10, y + 12), (x - 17, y + 7)], (.6, .6), 10)[0]
            f.glow(np.where(m | sw_, .74, 0) * k * far, ZAP)
            if i >= 6: f.glow(bolt((x + 4, y - 17), (x - 1, y + (3 if fall else -9)), 3 + i, 4, 1.1, 1) * k * far * (d < R * z - 2), ZAP)
        for n in range(3): e = np.hypot(X - CX - 3, Y - GROUND + 52); f.glow(np.where((np.abs(e - 42 - 6 * n - (i % 2) * 2) < .8) & (np.sin(np.arctan2(Y - GROUND + 52, X - CX - 3) * 6 + n * 2 + i) > .1) & (X > CX - 6) & (Y < GROUND - 20), (.5 - .12 * n) * k, 0) * far, ZAP)
    return f
HT = ST(dict(o=(11, -33), r=.24, lean=5, slo=-.42, br=(5, -2, .3), ea=(-3, -23), eb=(11, -22), eyes=.12, brow=-1.6, a1=(-26, -78), h1=(-34, -58), g1=-1.9, k1=0, a2=(45, -58), h2=(44, -40), g2=-.9, k2=0, feet=((-28, -8), (-12, -4), (22, -1), (38, 0)), need=1.2, spark=.8, crack=2, wire=-3, stem=3, bub=.1), dict(o=(18, -34), r=.38, lean=7, slo=-.58, br=(7, -3, .42), ea=(0, -25), eb=(13, -24), eyes=.06, a1=(-20, -86), h1=(-28, -64), a2=(54, -62), h2=(52, -44), feet=((-22, -15), (-6, -9), (26, -1), (43, 0)), bub=.2, wire=-5, stem=4), dict(o=(17, -26), r=.13, lean=2, slo=.34, br=(-3, 2, -.2), ea=(-12, -18), eb=(2, -17), eyes=.5, brow=-.6, a1=(-26, -46), h1=(-33, -30), g1=.4, a2=(42, -30), h2=(50, -44), g2=1.6, feet=((-20, 0), (-6, -1), (27, -1), (42, 0)), spark=.3, stem=-2, wire=3, bub=.35, crack=2),
    dict(o=(11, -28), r=.0, lean=-1, slo=-.20, br=(2, 0, .1), ea=(-7, -20), eb=(7, -20), eyes=.7, brow=1.4, a1=(-34, -52), h1=(-37, -34), g1=.3, a2=(37, -27), h2=(46, -42), g2=2.4, k2=2, feet=((-24, 0), (-9, -1), (22, -1), (37, 0)), spark=0, need=.4, stem=1, wire=-1, bub=.5, crack=1), dict(o=(6, -29.4), slo=.10, br=(-.8, 0, -.03), ea=(-8.6, -20), eb=(5.4, -19.4), brow=.9, a1=(-31, -66), h1=(-37, -44), g1=-.1, k1=1, a2=(33, -27), h2=(41, -44), g2=2.7, feet=((-27, 0), (-12, -1), (19, -1), (34, 0)), stem=0, wire=0, bub=.7, crack=0), dict(o=(3, -30), slo=-.04, br=(.3, 0, 0), brow=.5, eyes=.8, a1=(-32, -69.6), h1=(-39, -46), g1=-.22, a2=(31, -27), h2=(38, -44), feet=BASE['feet'], need=.24, bub=.9), None)
def hurt(i): return idle(0) if i == 6 else figure(**HT[i])
DT = ST(dict(HT[0]), dict(HT[1]), dict(HT[2], crack=5, eyes=1.1, brow=-1.4, look=(-.2, .9), talk=.6), dict(o=(12, -27), r=.04, lean=0, slo=-.1, crack=5, lv=.80, br=(0, 1, .05), ea=(-8, -20), eb=(6, -20), eyes=1.15, look=(-.6, 1.1), a1=(-12, -44), h1=(-31, -36), g1=.5, k1=0, a2=(34, -44), h2=(44, -34), g2=-2.6, k2=0, feet=((-22, 0), (-8, -1), (25, -1), (40, 0)), puddle=.25, bub=.5, talk=.8, stem=0, wire=0, spark=0), dict(lv=.62, br=(-1, 6, .02), ea=(-8, -15), eb=(6, -14), eyes=.95, brow=-1.6, puddle=.6, bub=.6, talk=.3, need=.0, a1=(-14, -40)), dict(lv=.42, br=(-1, 12, -.05), ea=(-10, -12), eb=(5, -11.4), eyes=.8, puddle=.85, bub=.7, o=(11, -25), r=-.03, talk=.1, look=(-.8, .4), a1=(-22, -32), h1=(-35, -30), g1=1.1), dict(lv=.24, br=(-1, 16.6, -.12), ea=(-12, -10.4), eb=(4, -10), eyes=.6, puddle=1., bub=.8, o=(9, -20), r=.05, a1=(-31, -16), h1=(-34, -28), g1=1.7, a2=(41, -20), h2=(44, -32), g2=1.4, limp=1., feet=((-30, 0), (-16, -1), (31, -1), (46, 0)), talk=0),
    dict(lv=.10, br=(-1.5, 18.6, -.16), sw=.98, ea=(-12.6, -9.8), eb=(3.4, -9.6), eyes=.4, puddle=1.12, o=(8, -14.6), r=-.05, a1=(-36, -8), h1=(-32, -22), g1=2.4, a2=(45, -9), h2=(41, -23), g2=.7, feet=((-38, 0), (-24, -1), (38, -1), (54, 0))), dict(lv=.04, o=(8, -13.8), r=.015, sw=.95, br=(-1.5, 19.6, -.17), eyes=.2, puddle=1.2, look=(-.8, -.2)), dict(eyes=.0, r=0, sw=.92, spark=.6), dict(spark=0, sw=.90, puddle=1.22), dict(), dict())
def death(i):                                                      # he had thought of everything, except of the glass
    f = figure(**DT[min(i, len(DT) - 1)])
    if 3 <= i <= 6:                                                # the hole it goes out by
        x, y = f.at((-14, -5)); L = (24, 20, 14, 7)[i - 3]; ex = x - L; m = tube([(x, y), (x - L * .5, y + 2 - L * .04), (ex, GROUND - 2)], (2.6, 2.2, 2.8) if i < 6 else (1.4, 1.2, 1.6), 40)[0]; g = grow(m) & ~m; f.rgb[g & f.solid] = JUICE[0]; f.ink(m, JUICE, .74 + .3 * (noise(X * .5, Y * .2 - i * 2, 5) - .4)); [f.orb(ex + 5 * math.cos(n * 2.1 + i), GROUND - 4 - 6 * abs(math.sin(n * 1.7 + i)), 1.2 + .4 * (n % 2), 1.2, JUICE, .3) for n in range(4)]
    if i == 9: h = [f.at((-11, -67.4)), f.at((12, -66.4))]; f.glow(bolt(h[0], h[1], 4, 3, .8, 1) * .7 * ~grow(f.solid), ZAP)          # one last idea
    f.gone = {11: .10, 12: .27, 13: .47, 14: .68, 15: .90, 16: 9}.get(i, 0); return f
CLIPS = dict(idle=(idle, 24), attack=(attack, 10), cast=(cast, 12), hurt=(hurt, 7), death=(death, 17)); STRIKES = dict(attack=[5]); VOICE, LIGHT, BITS = 'jellyfish', ZAP, BRAIN
