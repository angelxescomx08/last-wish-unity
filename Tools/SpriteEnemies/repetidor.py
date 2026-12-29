"""El Que Repite: thirty-one years in the third form. What he says he says again, and the ones behind him are himself a moment ago."""
import kit; CANVAS = (328, 160, 168, 140); kit.canvas(*CANVAS)
from kit import *
SKY = ramp('16203e', '2c5088', '4c8cc6', '8ecaec', 'd6f2fa'); LINEN = ramp('484a6c', '9094b0', 'cccdd8', 'f6f3ee'); SKIN = ramp('3c1422', '8e3e3e', 'cc745a', 'f0aa82', 'ffdab8'); CARDB = ramp('2a1a1e', '5e4438', '96725a', 'caa684', 'eed6ae'); BOW = ramp('4a0c1c', 'a81c30', 'e8484c', 'ff9484'); NAVY = ramp('10101e', '262a4c', '444e7c'); SLATE = ramp('121a1c', '263634', '40564c'); SHOE = ramp('180c10', '40221a', '744226', 'ae7040')
VOX = ramp('6a2a10', 'e07a20', 'ffd050', 'fff8d8')
ECHO = (ramp('1a1a48', '323688', '5659c2', '8b90ea', 'c4cefc'), ramp('17163c', '292a68', '40429a', '6163be', '888cda'), ramp('131230', '1e1e4a', '2d2d6a', '424288', '5c5ca2'))
PALETTE = SKY + LINEN + SKIN + CARDB + BOW + NAVY + SLATE + SHOE + ECHO[0] + ECHO[1] + ECHO[2]
#  jaw: how far it drops (0 shut, 1 the whole classroom hears him); puff: air in the chest; ears: how the donkey's ears lie (0 up, 1 back, -1 forward); en, hn: near elbow and hand, ef, hf: far ones; shh: a finger up; sl: the slate he always carries: where, turned; rot: he goes over in one piece
BASE = dict(x=0., y=0., lean=-3., sq=1., wide=1., rot=0., head=(-9., -64., 0.), jaw=.22, puff=0., ears=0., en=(27., -38.), hn=(27., -22.), ef=(-23., -36.), hf=(-32., -26.), shh=0., sl=(-34., -16., -.12), f1=(-10., 0.), f2=(12., 0.), eyes=1., brow=0., hem=0., bow=0., drop=0.)
MADE = {}
def body(p):
    key = repr(sorted(p.items()))
    if key in MADE: return MADE[key]
    f = Fig(); cr, sr = math.cos(p['rot']), math.sin(p['rot'])
    def at(q):                                                      # he bends from the shoes up; and goes over about them
        h = -q[1] / 70; x, y = q[0] * p['wide'] + p['lean'] * math.copysign(abs(h) ** 1.5, h), q[1] * p['sq'] + 6; return (CX + p['x'] + x * cr - y * sr, min(GROUND + .5, GROUND - p['y'] - 6 + x * sr + y * cr)) + tuple(q[2:])
    P = lambda *L: [at(q) for q in L]; hm, pf = p['hem'], p['puff']; D = lambda x, y: (x + hm * max(0, (y + 50) / 34), y)
    def leg(q, hx_, lo, sock):                                      # hairy, with a boy's shoe at the end
        x, y = q; f.limb(P((hx_, -22), ((hx_ + x) / 2 + .6, -14 + y * .5), (x, y - 5)), (6.6, 5.2, 4.), SKIN, lo + .02, n=26)
        for u, v in ((-3, -14), (1, -12.6), (-1, -10.6), (3, -14.6)): f.stroke(P((x + u, y + v), (x + u - .8, y + v + 1.8)), SHOE[1], .4)
        k = -11 if sock else -7.4; f.form(P((x - 4.8, y + k), (x + 4.8, y + k), (x + 4.6, y - 2), (x - 5, y - 2)), LINEN, 2, lo + .06); f.stroke(P((x - 4.6, y + k + 1.8), (x + 4.4, y + k + 1.8)), BOW[2], .5)
        f.form(P((x + 6, y - 5.4), (x + 6.4, y + .5), (x - 11, y + .5), (x - 12.4, y - 2.4), (x - 9, y - 5.4), (x - 3, y - 5.8)), SHOE, 3, lo + .12); f.stroke(P((x - 3.6, y - 5.4), (x - 2.4, y - 1.6)), SHOE[0], .7); f.stroke(P((x - 10, y - 3.4), (x - 7, y - 4)), SHOE[3], .5)
    leg(p['f2'], 10, -.16, 0); leg(p['f1'], -8, .02, 1)
    f.form(P((-19, -26), (-20, -16.6, 1), (-1.4, -16, 1), (0, -20), (2, -16, 1), (20, -17, 1), (20, -28)), NAVY, 4, .06)
    def striped(m, w, R, lo, k0=0.):                                # the smock of every school there ever was: the stripes go round him
        ys = np.where(m.any(1))[0]; v = relief(m, R) + lo; f.part(m, LINEN, v + .06)
        for y in ys: xs = np.where(m[y])[0]; a, b = xs[0], xs[-1] + 1; u = np.arcsin(np.clip((X[y] - (a + b) / 2) / max(2, (b - a) / 2 + .5), -1, 1)); g = m[y] & ((u * (b - a) / 2 / w + 40.2 + k0) % 1 < .46); f.rgb[y, g] = np.array(SKY, np.uint8)[np.clip(np.floor((v[y, g]) * 5 + (BAYER[y, g] - .5) * .5), 0, 4).astype(int)]
    def sleeve(sh, e, h, lo):
        a, b, c = at(sh), at(e), at(h); mid = lambda u, v, t: (u[0] + (v[0] - u[0]) * t, u[1] + (v[1] - u[1]) * t); m1 = mid(b, c, .42)
        f.limb([b, mid(b, c, .5), c], (4.6, 4.2, 3.2), SKIN, lo, n=20); g = mid(b, c, .72); [f.stroke([(g[0] + u, g[1] + v), (g[0] + u - 1, g[1] + v + 1.4)], SHOE[1], .4) for u, v in ((-2, -1), (1, 0), (2.4, -2), (-.6, 2))]
        m, _, _, _ = tube([a, mid(a, b, .5), b, m1], (7., 7.4, 7.2, 5.6), 40); striped(m, 4.4, 6, lo); t = math.atan2(m1[1] - b[1], m1[0] - b[0]); n = (-math.sin(t), math.cos(t)); f.limb([(m1[0] + n[0] * 5, m1[1] + n[1] * 5), (m1[0] - n[0] * 5, m1[1] - n[1] * 5)], (1.7, 1.7), LINEN, .16 + lo, n=14); f.stroke([(b[0] - 3, b[1] + 1), (b[0] + 2, b[1] - 1.6)], LINEN[0], .6)
        return c, t
    def fist(c, t, lo): 
        L = lambda *M: [(c[0] + math.cos(t) * u - math.sin(t) * v, c[1] + math.sin(t) * u + math.cos(t) * v) for u, v in M]; f.form(L((-2, -3.6), (3, -4.8), (7.4, -3.2), (8, 1.6), (4.4, 4.6), (-2, 3.6)), SKIN, 4, lo + .08); [f.stroke(L((4 + k * .5, -2.6 + k * 1.9), (7.4, -2.2 + k * 1.7)), SKIN[1], .5) for k in range(3)]
    def slate():
        sx, sy, sa = p['sl']; S = lambda *M: P(*[(sx + u * math.cos(sa) - v * math.sin(sa), sy + u * math.sin(sa) + v * math.cos(sa)) for u, v in M]); f.slab(S((-11, -9), (11, -9), (11, 9), (-11, 9)), CARDB, .66, .2, .1); f.slab(S((-9, -7), (9, -7), (9, 7), (-9, 7)), SLATE, .55, .3)
        for k in range(3): y = -4.2 + 4.2 * k; f.stroke(S((-7, y), (-5.6, y - 1.6), (-4.4, y + .4), (-3, y - 1), (-1.6, y + .2)), LINEN[3], .42); f.stroke(S((.6, y), (2, y - 1.6), (3.2, y + .4), (4.6, y - 1), (6.4, y + .2)), LINEN[3], .42)          # I will not repeat, I will not repeat, I will not repeat
        return S
    c, t = sleeve((-13, -47), p['ef'], p['hf'], -.10)
    S = slate(); fist(c, t, -.02)
    # the smock, that was bought for him when he was eight and has been let out ever since
    m = ring(P((-9, -56), (-19 - 3 * pf, -46), (-25 - 5 * pf, -36), D(-26 - 3 * pf, -27), D(-27, -15.4, ) + (1,), D(-14, -13.4), D(0, -12.8), D(14, -13.4), D(27, -15.4) + (1,), D(25, -28), (24 + 2 * pf, -40), (19 + 2 * pf, -51), (8, -58))); striped(m, 5.6, 12, .02)
    f.stroke(P(D(-26, -18.4), D(-12, -16.4), D(2, -15.8), D(14, -16.4), D(26, -18.4)), LINEN[0], .5)
    for q in ((-8 - 3 * pf, -38), (-9 - 3 * pf, -29), D(-9, -20)): o = at(q); f.orb(o[0], o[1], 1.7, 1.7, BOW, .2)
    f.stroke(P((-11.4 - 3 * pf, -46), (-12 - 4 * pf, -34), D(-12, -14)), LINEN[0], .5)
    q = P((4, -33), (17, -33), (16.6, -21.4), (4.6, -21)); f.slab(q, LINEN, .84, .2); f.stroke(P((4, -30.6), (17, -30.6)), SKY[1], .5); [f.limb(P((x, -32), (x + .6, -38)), (1., 1.), r, .2, n=8) for x, r in ((8, BOW), (11.4, CARDB))]; f.stroke(P((7, -26), (9, -27.4), (10.6, -25.6), (12.6, -27), (14, -25.6)), BOW[1], .5)
    # head: all of him goes into the mouth
    hd = about((0, 0), p['head'][2], p['head'][:2]); K = lambda *L: P(*[hd(q) for q in L]); j = p['jaw']; J = 15 * j; wj = 4 * j; e_ = p['ears']; dr = p['drop']
    f.form(P((-22, -50), (-20, -43.6), (-9, -41), (6, -42.6), (16, -47), (14, -56), (-10, -58)), LINEN, 4, .10); f.stroke(P((-19, -45.4), (-9, -43), (5, -44.4), (13, -48)), SKY[2], .5)
    def ear(x, lo, s):                                              # donkey's ears, of cardboard: the prize for not knowing
        k = s * .42 + e_ * .55 + dr * 1.5 * (1 if s > 0 else -1); E = about((x, -13), k); u = 2.4 * e_ * (1 if s > 0 else 1); c_ = abs(e_) * 1.5
        f.form(K(*[E(q) for q in ((x - 3, -12), (x - 6.4, -19), (x - 6 + u * .5, -25), (x + u * 1.4, -38 + c_, 1), (x + 6 + u * .6, -26), (x + 6.6, -19), (x + 3, -12))]), SHOE, 3, lo + .30)
        f.form(K(*[E(q) for q in ((x - 1.4, -15), (x - 3.4, -20), (x - 3 + u * .5, -24.4), (x + u, -33 + c_, 1), (x + 3 + u * .5, -25), (x + 3.6, -20), (x + 1.4, -15))]), CARDB, 2, lo + .22, line=SHOE[1])
    ear(8.6, -.12, 1)
    f.form(K((13, -4), (19, -6), (21, -1), (18, 4), (13, 4)), SKIN, 3, -.02); f.stroke(K((15.6, -3), (18.4, -1.4), (16, 2)), SKIN[1], .6)
    h = f.form(K((-16, -9), (-9, -16), (3, -17), (12, -12), (15.6, -3), (15, 6 + J * .5), (10 + wj * .4, 13 + J * .9), (0, 16.6 + J), (-10 - wj * .6, 15.6 + J), (-17 - wj, 10 + J * .7), (-17.6 - wj * .4, 2)), SKIN, 10, .06)
    s_ = h & (BAYER < .42); low = np.zeros((H, W), bool); c1, c2 = K((0, 6 + J * .3))[0], K((0, 17 + J))[0]; g = ((X - c1[0]) * (c2[0] - c1[0]) + (Y - c1[1]) * (c2[1] - c1[1])) / max(1, (c2[0] - c1[0]) ** 2 + (c2[1] - c1[1]) ** 2); f.rgb[s_ & (g > .12)] = SKIN[1]              # he shaves twice a day
    for x, y in ((-13, 3.4), (8, 3.6)): u = K((x, y))[0]; f.flat((np.hypot((X - u[0]) / 3.4, (Y - u[1]) / 2.2) < 1) & h & CHECK, BOW[2])
    # the mouth
    if j > .06:
        M = K((-14.6 - wj, 6.4), (-6, 4.4 - 1.4 * j), (4, 5.4 - j), (9.6 + wj * .3, 8), (8.6 + wj * .2, 9 + J * .9), (1, 11.6 + J * .98), (-8, 11.4 + J * .98), (-14.4 - wj, 9 + J * .7)); o = ring(M) & h; f.flat(o, BOW[0])
        if j > .3: tq = ring(K((-11 - wj * .5, 9 + J * .92), (-6, 8.4 + J * .62), (-1, 9 + J * .66), (4, 8 + J * .62), (7, 9.6 + J * .9), (0, 13 + J * 1.02))) & o; f.flat(tq, BOW[2]); f.flat(tq & ring(K((-9 - wj * .4, 9.6 + J * .82), (-5, 8.8 + J * .68), (-1, 9.6 + J * .74), (3, 8.8 + J * .68), (0, 11 + J * .84))), BOW[3])
        if j > .55: f.limb(K((-3, 5), (-3.4, 6.4 + J * .24)), (1.3, 1.9), BOW, .3, n=10)
        a, b = K((-14 - wj, 6.2))[0], K((9 + wj * .3, 7.6))[0]; n = 7
        for i in range(n):                                          # teeth like tiles, and one that is missing
            if i == 4: continue
            z = lambda u: K((-14 - wj + (23 + wj * 1.3) * u, 6.4 - (2.4 + 1.4 * j) * math.sin(math.pi * u) + 1.2 * u))[0]; q0, q1 = z(i / n), z((i + .92) / n); t_ = min(3.6, 1.6 + 3 * j) * (1.2 if i in (2, 3) else .9); dn = K((0, 1))[0]; d0 = K((0, 0))[0]; vx, vy = dn[0] - d0[0], dn[1] - d0[1]; f.flat(poly([q0, q1, (q1[0] + vx * t_, q1[1] + vy * t_), (q0[0] + vx * t_, q0[1] + vy * t_)]) & o, LINEN[3 if i % 2 else 2])
    else: f.stroke(K((-13, 9), (-6, 7.6), (0, 8.4), (7, 7.4)), SKIN[0], .9)
    # small eyes, very near, under one single eyebrow; the nose of someone with a cold since October
    ey = p['eyes']; b = p['brow']
    for e, w in ((-10.4, 3.3), (-.6, 3.7)):
        u = K((e, -4.4 - 1.4 * j))[0]; q = np.hypot((X - u[0]) / w, (Y - u[1]) / 3.6) < 1; f.flat((np.hypot((X - u[0]) / (w + .9), (Y - u[1]) / 4.4) < 1) & h, SKIN[1])
        if ey > .15: v = q & h & (Y > u[1] - 3.6 + 5 * (1 - min(1, ey))); f.flat(v, LINEN[3]); f.flat(v & (np.hypot(X - u[0] + 1.2, Y - u[1] - .3) < 1.35), NAVY[0])
        else: f.stroke([(u[0] - w, u[1] + .2), (u[0], u[1] + 1.4), (u[0] + w, u[1] + .2)], SKIN[0], .7)
    f.limb(K((-15.4, -9.6 - 2 * j - b), (-10, -10.4 - 2 * j + b), (-5.4, -8.8 - 2 * j + 1.6 * b), (0, -10.6 - 2 * j + b), (6, -10 - 2 * j - b)), (1.2, 1.9, 1.5, 1.9, 1.2), SHOE, .04, n=34)
    o = K((-6.6, 1 - .8 * j))[0]; f.orb(o[0], o[1], 4.1, 3.5, BOW, .16, line=SKIN[1])
    f.limb(K((-15.4, -9), (-8, -15.4), (4, -16.4), (14, -9)), (1.7, 1.7, 1.7, 1.7), CARDB, .10, n=40); ear(-6, .04, -1)
    for a_, b_, c_ in (((3, -15.6), (5, -20), (8, -21)), ((6, -14.6), (10, -18), (13, -17.6))): f.stroke(K(a_, b_, c_), SHOE[1], .6, np.ones((H, W), bool))
    # the bow, that his mother still ties
    o = (-12 - 2 * pf, -42 + (4 + J * .5) * (j > .3)); B = lambda *L: P(*[(o[0] + u, o[1] + v + p['bow'] * abs(u) * .12) + tuple(z) for u, v, *z in L])
    f.form(B((0, 0), (-4, -4.6), (-11, -5.4), (-12, 1), (-9, 4.6), (-3, 2.6)), BOW, 3, .10); f.form(B((0, 0), (5, -4.4), (11, -4), (11.6, 2), (8, 5), (3, 2.6)), BOW, 3, .04); f.form(B((-1, 1), (-5, 6), (-6, 12, 1), (-1.6, 10), (.6, 3)), BOW, 2, .0); f.form(B((1, 1), (4, 6), (6.6, 11, 1), (2, 10.6), (-.6, 3)), BOW, 2, -.05); q = B((0, 0))[0]; f.orb(q[0], q[1], 2.7, 2.7, BOW, .22)
    if p['shh'] < .5: fist(*sleeve((15, -48), p['en'], p['hn'], .04), .04)
    else:                                                          # a finger to where the mouth was
        c, t = sleeve((15, -46), p['en'], p['hn'], .04); L = lambda *M: [(c[0] + math.cos(t) * u - math.sin(t) * v, c[1] + math.sin(t) * u + math.cos(t) * v) for u, v in M]; f.form(L((-2, -3.6), (3, -4.6), (7, -3), (7.4, 1.6), (4, 4.4), (-2, 3.6)), SKIN, 4, .12); g = K((-5.4, 9))[0]; g2 = K((-5.6, 1.4))[0]; k0 = L((5, 0))[0]; f.limb([k0, ((k0[0] + g[0]) / 2, (k0[1] + g[1]) / 2 + .6), g, g2], (2.1, 2., 1.9, 1.5), SKIN, .16, n=26)
        for k in range(3): f.stroke(L((4 - k * .4, -2 + k * 1.9), (7, -1.4 + k * 1.6)), SKIN[1], .5)
    f.at = at; f.mouth = K((-13, 8 + J * .5))[0]; MADE[key] = f; return f
def figure(back=(), **kw):
    """back: the ones behind him, the nearest first: (its pose, how far to the right, which echo it is)."""
    p = dict(BASE); p.update(kw); f = Fig()
    for q, dx, n in back[::-1]:
        e = body({**BASE, **q}); r = np.array(ECHO[n], np.uint8); lum = e.rgb.astype(float) @ (.30, .56, .14) / 255; k = np.clip(np.floor((lum * 1.06) * 5 + (BAYER - .5) * .5), 0, 4).astype(int); dx = int(round(dx)); m = np.roll(e.solid, dx, 1); m[:, :max(0, dx)] = False; g = grow(m) & ~m; f.rgb[g] = INK if n < 1 else r[0]; f.solid |= g & grow(f.solid) & f.solid; f.rgb[m] = np.roll(r[k], dx, 1)[m]; f.solid |= m
    b = body(p); m = b.solid; g = grow(m) & ~m & f.solid; f.rgb[g] = INK; f.rgb[m] = b.rgb[m]; f.solid |= m; f.at, f.mouth = b.at, b.mouth; f.p = p; return f
DX = (12, 23, 33)
def say(i, at_): d = (i - at_) % 24; return {0: .35, 1: 1., 2: .55, 3: .95, 4: .35}.get(d, 0.)               # two syllables; the ones behind say them after him
def one(i):
    i %= 24; t, b, l, l2, l3 = sway(i); w = say(i, 3)
    return {**BASE, **dict(sq=1 + .014 * b, lean=-3 + .8 * l - 1.6 * w, head=(-9 - .5 * l2 - 1.2 * w, -64 - .5 * b + .6 * w, .03 * l2 - .04 * w), jaw=.10 + .42 * w, puff=.10 * b, ears=.16 * l3 + .22 * w, en=(27 + .4 * l, -38 - .6 * l), hn=(27 + .8 * l2, -22 - .8 * l2 - 1.4 * w), ef=(-23 - .4 * l, -36 - .5 * l), hf=(-32 - .4 * l2, -26 - .7 * l2), sl=(-34 - .6 * l2, -16 - .7 * l2, -.12 + .05 * l3), hem=.7 * l3, bow=.5 * l3, brow=.5 * w, eyes={14: .5, 15: .05, 16: .6}.get(i, 1.))}
def idle(i): return figure(back=[(one(i - 3 * (n + 1)), DX[n], n) for n in range(3)], **one(i))
def chorus(P, i, d, k=1.):                                          # the pose of each echo is his own, a little earlier: d, how long ago
    def at_(t): return one(int(round(3 * t)) - 0) if t < 0 else mix(P[int(t)], P[min(len(P) - 1, int(t) + 1)], t - int(t))
    return figure(back=[(at_(i - d[n]), DX[n] * k, n) for n in range(3)], **P[i])
def ST(*L): return steps(one(0), *L)
def shout(f, i0, Rs, k, wide=.62, c=None):                          # what comes out of him can be seen
    x, y = c or f.mouth; d = np.hypot(X - x, (Y - y) * 1.05); an = np.abs(np.arctan2(Y - y, x - X)); hot = np.zeros((H, W)); w = 2.6 * np.sin(an * 11 + i0) + 1.6 * np.sin(an * 23)
    for n, R in enumerate(Rs): q = (d + w * R / 60 - R) / (2.2 + R * .055); g = np.clip(an / wide, 0, 1.2); hot = np.maximum(hot, np.where((an < wide), np.clip(1 - np.abs(q), 0, 1) * (1.15 - .8 * g ** 2) * k, 0))
    f.glow(hot * (~grow(f.solid)), VOX)
AT = ST(None, dict(x=3, lean=2, sq=.98, puff=.35, jaw=.12, head=(-8, -64, .06), ears=-.2, en=(27, -36), hn=(26, -21), brow=.6), dict(x=8, lean=8, sq=1.01, puff=.9, jaw=.10, head=(-6, -65, .17), ears=-.5, eyes=.6, brow=1.2, en=(29, -34), hn=(30, -19), ef=(-21, -33), hf=(-29, -22), sl=(-31, -13, .05), hem=-1.5), dict(x=13, lean=13, sq=1.05, puff=1.5, jaw=.0, head=(-4, -66, .30), ears=-.8, eyes=.1, brow=1.6, en=(31, -36), hn=(35, -20), ef=(-19, -32), hf=(-27, -20), sl=(-28, -11, .2), hem=-2.5, bow=-2),
    dict(x=-8, y=3, lean=-10, sq=1.02, puff=.6, jaw=.95, head=(-13, -64, -.02), ears=.9, eyes=1., brow=1.8, en=(31, -46), hn=(42, -38), ef=(12, -54), hf=(27, -58), sl=(33, -62, .7), hem=3, bow=3), dict(x=-26, y=0, lean=-20, sq=.95, puff=.1, jaw=1.5, head=(-18, -62, -.10), ears=1.1, eyes=1.1, brow=.9, en=(30, -51), hn=(44, -50), ef=(13, -57), hf=(28, -66), sl=(35, -71, .9), hem=6, bow=6, f1=(-14, 0), f2=(15, 0)), dict(x=-27, lean=-18, jaw=1.35, head=(-17, -62, -.05), ears=1., brow=.8, hn=(43, -46), en=(30, -48), hf=(27, -62), sl=(34, -67, .8), hem=4, bow=4),
    dict(x=-17, lean=-7, sq=.96, jaw=.62, puff=-.2, head=(-12, -62, .0), ears=.3, eyes=.8, brow=.8, en=(28, -42), hn=(33, -28), ef=(-18, -40), hf=(-27, -34), sl=(-29, -24, .1), hem=-1, bow=-1, f1=(-11, 0), f2=(12, 0)), dict(x=-7, lean=-4, sq=.985, jaw=.38, puff=0., head=(-10, -63, .02), ears=-.2, hn=(28, -23), en=(27, -38), ef=(-23, -36), hf=(-31, -27), sl=(-33, -17, -.08), hem=-1, eyes=.9, brow=.3), dict(x=-1, lean=-3, sq=1., jaw=.16, head=(-9, -64, 0.), ears=.05, hem=.3, bow=0., eyes=1., brow=0.))
def attack(i):
    if i == 0: return idle(0)
    f = chorus(AT, i, {7: (1., 1.6, 2.1), 8: (.8, 1.3, 1.6), 9: (.5, .8, .9)}.get(i, (1, 2, 3)))
    if i == 4: shout(f, 0, (16, 28), 1.)
    if i == 5: shout(f, 1, (22, 38, 54, 70), 1.1, .72); f.glow(blast(f.mouth[0] - 66, f.mouth[1] + 2, 11, .75, 4, 1.7) * (~f.solid), VOX); dust(f, CX - 112, GROUND - 1, 6, 20, .9, 3)
    if i == 6: shout(f, 2, (34, 52, 70), .8, .75); dust(f, CX - 116, GROUND - 2, 7, 24, .7, 3)
    if i == 7: shout(f, 3, (58, 74), .42, .6)                       # the last echo is still at it
    return f
HUSH = ramp('2c3c78', '6484d4', 'b0ccff', 'ffffff')
SH = dict(shh=1., jaw=0., en=(14., -30.), hn=(-4., -43.), ef=(-27., -38.), hf=(-34., -45.), sl=(-37., -53., -.06))
CT = ST(None, dict(jaw=.45, sq=.98, lean=-4, ears=-.3, head=(-9, -63, .02), en=(28, -36), hn=(26, -24)), dict(jaw=.12, sq=.96, lean=-2, head=(-8, -62, .06), eyes=1.1, en=(25, -30), hn=(14, -30), ef=(-25, -37), hf=(-33, -33), sl=(-36, -28, -.2), ears=-.5), dict(SH, sq=.97, head=(-9, -62, .04), brow=-.8, eyes=1.1, ears=-.3), dict(sq=.95, lean=-4, head=(-10, -61, 0.), ears=0., eyes=.9, brow=-.4), dict(sq=.96, eyes=.7, brow=.3, ears=.1), dict(sq=.97, eyes=.55, head=(-10, -61.4, .02)), dict(sq=.96, eyes=.55, head=(-10, -61, .04)), dict(sq=.96, eyes=.9, head=(-9, -61.4, -.02), brow=-.6),
    dict(shh=0., sq=.98, jaw=.06, head=(-9, -63, 0.), en=(26, -34), hn=(19, -27), ef=(-25, -37), hf=(-33, -34), sl=(-36, -28, -.1), eyes=1., brow=-.3), dict(one(0), hn=(26, -23), jaw=.14, sq=.99), None)
def cast(i):
    if i in (0, 11): return idle(0)
    f = chorus(CT, i, (1, 2, 3) if i < 8 else {8: (1, 1.6, 2.), 9: (.8, 1.2, 1.5), 10: (.3, .5, .7)}[i], {1: 1., 2: .95, 3: .85, 4: .7, 5: .6, 6: .55, 7: .55, 8: .6, 9: .8, 10: .95}[i])
    if 4 <= i <= 8:                                                # nothing is heard: it closes round them like a glass
        x, y = CX + 2, GROUND - 40; far = ~grow(grow(f.solid)) & (Y < GROUND - 1); d, an = np.hypot(X - x, (Y - y) * .98), np.arctan2(Y - y, X - x)
        for n, (R, k) in enumerate((((84, .6), (74, .9)), ((74, .7), (68, 1.)), ((66, 1.), (72, .35)), ((66, .95), (76, .22)), ((68, .55),))[i - 4]): f.glow(np.where((np.abs(d - R) < 1.25) & ((an * 14 + n * 2) % tau < 4.4), k, 0) * far, HUSH)
        for n in range(6): a = n * 1.05 + .5; R = 60 - ((n * 7 + (i - 4) * 5) % 18); sx, sy = x + R * 1.1 * math.cos(a), y + R * math.sin(a); f.glow(np.where((np.abs(X - .5 - round(sx)) < 1.6) & (np.abs(Y - .5 - round(sy)) < .6), .6, 0) * far, HUSH)
    return f
HT = ST(dict(x=8, y=2, lean=10, rot=.10, jaw=1.0, head=(-4, -65, .34), eyes=.1, brow=-1.6, ears=-1.2, en=(30, -48), hn=(38, -60), ef=(-26, -46), hf=(-38, -52), sl=(-42, -60, .5), hem=-3, bow=-4, f1=(-14, -5)), dict(x=15, y=4, lean=14, rot=.18, jaw=1.15, head=(-1, -65, .46), ears=-1.6, hn=(39, -66), hf=(-37, -60), sl=(-41, -69, .8), hem=-5, f1=(-16, -9)), dict(x=14, y=0, lean=6, rot=0., sq=.95, jaw=.5, head=(-7, -63, .16), eyes=.4, brow=-.6, ears=.6, en=(29, -40), hn=(31, -26), ef=(-24, -38), hf=(-34, -34), sl=(-37, -25, .1), hem=3, bow=3, f1=(-10, 0)), dict(x=10, lean=-1, sq=.96, jaw=.1, head=(-10, -62, -.03), eyes=.7, brow=1.8, ears=.3, hem=1.5, bow=1), dict(x=5, lean=-3, sq=.98, eyes=.85, brow=1.2, ears=0., hf=(-32, -27), sl=(-34, -17, -.1), hem=0, bow=0), dict(x=1, sq=1., head=(-9, -64, 0.), brow=.4, eyes=1., en=(27, -38), hn=(27, -22), ef=(-23, -36)), None)
def hurt(i): return idle(0) if i == 6 else chorus(HT, i, {4: (1, 1.6, 2.2), 5: (.6, .9, 1.2)}.get(i, (1, 2, 3)))
DOWN = dict(x=20., y=16., lean=2., rot=1.46, sq=.98, wide=.96, jaw=.7, head=(-9., -64., .12), eyes=0., brow=-1., ears=.4, en=(24., -30.), hn=(33., -20.), ef=(-10., -32.), hf=(-6., -22.), sl=(-29., -34., .02), f1=(-10., 0.), f2=(10., 0.), hem=2., drop=.35)
DT = ST(dict(HT[0]), dict(HT[1]), dict(HT[2], x=13, jaw=.7, eyes=1.1, brow=-1., head=(-8, -63, .02), lean=-2), dict(lean=-6, jaw=1.2, head=(-11, -62, -.04), ears=.4, eyes=1.1), dict(lean=-3, jaw=.5, head=(-9, -63, .06), ears=-.3, eyes=.6, hem=0, drop=.1), dict(x=13, lean=4, rot=.08, jaw=.2, head=(-7, -64, .16), eyes=.3, brow=-1.4, drop=.2, en=(28, -36), hn=(28, -20), sl=(-34, -16, .0), hf=(-32, -26)), dict(x=14, y=2, rot=.42, eyes=.05, jaw=.35, f1=(-12, -3), hn=(34, -30), en=(30, -38)), dict(x=16, y=8, rot=.98, jaw=.6, hn=(38, -34), hf=(-30, -34), sl=(-33, -26, .2)), dict(DOWN, y=15, rot=1.52), dict(DOWN, y=20, rot=1.40, jaw=1.), dict(DOWN), dict(DOWN, jaw=.55), dict(DOWN), dict(DOWN), dict(DOWN), dict(DOWN), dict(DOWN))
LEFT = [one(3), one(4), one(5), one(6), one(7)]
def death(i):                                                      # he goes over on the one behind, and that one on the next
    f = chorus(DT, i, (1, 2.4, 3.8) if i > 2 else (1, 2, 3))
    if i in (8, 9, 10): dust(f, CX + 58 + 9 * (i - 8), GROUND - 1, 9, 34, 1.1 - .25 * (i - 8), 4)
    if i in (3, 4): x, y = f.mouth; f.smoke([(x - 8 - 5 * n - 3 * (i - 3), y + 2 - 3 * n, 2.6 - .5 * n, 1.) for n in range(3)], SMOKE, seed=4)             # nothing comes out any more
    f.gone = {11: .10, 12: .27, 13: .47, 14: .68, 15: .90, 16: 9}.get(i, 0); return f
CLIPS = dict(idle=(idle, 24), attack=(attack, 10), cast=(cast, 12), hurt=(hurt, 7), death=(death, 17)); STRIKES = dict(attack=[5]); VOICE, LIGHT, BITS = 'imp', VOX, SKY
