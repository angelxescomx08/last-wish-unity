"""Resorte Nervioso: he slept badly for thirty years inside a mattress. Press him, go on, press him."""
import kit; CANVAS = (340, 200, 210, 176); kit.canvas(*CANVAS)
from kit import *
STEEL = ramp('101c30', '274a62', '4a8a9a', '8ed0c8', 'e2fff0'); TEMPER = ramp('1c1638', '44357c', '7a68b8', 'b8b0e4'); STRAW = ramp('30161c', '7a4028', 'c88838', 'f4cc68', 'fff6c4'); TICK = ramp('4a1838', '9a3860', 'dc6a88', 'f8a8b0'); CREAM = ramp('5a4860', 'b09aa0', 'e8d8c8', 'fffaea'); FLUFF = ramp('6a6890', 'a8a8c4', 'dedee8', 'ffffff'); VEIN = ramp('8a1c34', 'e4485a')
JOLT = ramp('6a5210', 'ffd034', 'fff29a', 'ffffff')
PALETTE = STEEL + TEMPER + STRAW + TICK + CREAM + FLUFF + VEIN
#  ax: the line the coil winds around, from the floor up (four points); N: how many turns; rad: how wide it is at the foot, the waist and the top; head: how far the pillow is from the last turn, and its turn; hsq: how squashed it is
#  h1, h2: near and far hand, in the pillow's space; eye, look; pop: how far the eyes jump out; teeth: which half of the chatter; hot: the strain that shines between the turns; tag: the label that nobody has dared to remove
BASE = dict(ax=((0., -8.), (-1., -26.), (1., -43.), (0., -60.)), N=5., rad=(20., 10., 16.), head=(0., 0., 0.), hsq=1., h1=(10., 3.), h2=(-15., 3.), eye=1., look=(-.35, .1), pop=0., teeth=0, brow=0., hot=0., tag=0., drops=(), wire=2.7, tilt=.36, arms=1, jaw=0., t=0.)
def figure(**kw):
    p = dict(BASE); p.update(kw); f = Fig(); A = [(CX + x, GROUND + y) for x, y in p['ax']]; N = p['N']; ww = p['wire']; W3 = p['rad']; fr = 24
    def at(th):                                                   # a point of the coil: its place, by the angle it has already turned
        q = np.clip(th / (N * tau), 0, 1); a = curve(A, q); b = curve(A, np.minimum(1, q + .02)) - curve(A, np.maximum(0, q - .02)); n = np.maximum(1e-6, np.hypot(b[..., 0], b[..., 1])); tx, ty = b[..., 0] / n, b[..., 1] / n; r = np.interp(q, (0, .5, 1), W3); u, v = r * np.cos(th), p['tilt'] * r * np.sin(th)
        return np.stack([a[..., 0] - ty * u - tx * v, np.minimum(GROUND - ww + .4, a[..., 1] + tx * u - ty * v)], -1)
    halves = []
    for j in range(int(math.ceil(2 * N))):
        th = np.linspace(j * math.pi, min(2 * N, j + 1) * math.pi, 9); q = (j + .5) / (2 * N); halves.append((at(th), q, j % 2 == 0))
    def turn(L, q, front): f.limb([tuple(v) for v in L], (ww * .92, ww, ww * .92), STEEL, .05 - .06 * (q > .8) if front else -.34, n=fr)
    for L, q, fr_ in halves:
        if not fr_: turn(L, q, 0)
    if p['hot'] > 0:                                              # everything he is not saying, between turn and turn
        m = np.zeros((H, W))
        for k in np.linspace(.05, .95, 9): c = curve(A, k); r = np.interp(k, (0, .5, 1), W3); m = np.maximum(m, 1.05 - np.hypot((X - c[0]) / (r * 1.1), (Y - c[1]) / 7.))
        f.glow(np.where(Y < GROUND, np.clip(m, 0, 1) * p['hot'] * (.75 + .5 * noise(X * .25, Y * .3 - p['t'] * 20, 4)), 0), JOLT)
    e = at(np.array([0.]))[0]; e1 = at(np.array([-.5]))[0]; L, q, fr_ = halves[0]; halves[0] = (np.concatenate([[[e[0] + 6, min(GROUND - 2, e[1] - 4)], [e[0] + 3, min(GROUND - 2, e[1] - .6)]], L]), q, fr_)
    for L, q, fr_ in halves:
        if fr_: turn(L, q, 1)
    # the piece of mattress that came away with him
    top = curve(A, 1.); b = top - curve(A, .94); a = math.atan2(b[1], b[0]) + math.pi / 2; hx_, hy_, hr = p['head']; r = a * .8 + hr; c, s = math.cos(r), math.sin(r); hs = p['hsq']; o = (top[0] + hx_, top[1] + hy_); wd = 1 / math.sqrt(max(.3, hs))
    K = lambda *L: [(o[0] + q[0] * wd * c - q[1] * hs * s, min(GROUND + .4, o[1] + q[0] * wd * s + q[1] * hs * c)) + tuple(q[2:]) for q in L]; tg = p['tag']
    def arm(S, D, lo):                                            # an arm is a wire with one turn at the elbow, like a clothes peg
        S, D = K(S)[0], K(D)[0]; sg = 1 if S[0] > o[0] else -1; m0 = (max(S[0] * sg, D[0] * sg) * sg + sg * 7, max(S[1], D[1]) + 4)
        g = math.atan2(S[1] - m0[1], S[0] - m0[0]); f.limb([S] + [(m0[0] + 3.4 * math.cos(g - sg * k), m0[1] + 3.4 * math.sin(g - sg * k)) for k in np.linspace(-.6, tau + 1.4, 11)] + [D], (1.3, 1.3), STRAW, lo + .10, n=150)
    def glove(D, sg, lo):
        x, y = K(D)[0]; f.orb(x, y + 1, 4.8, 4.4, FLUFF, lo + .02); [f.limb([(x + sg * (1.6 - 2.2 * j), y - 1), (x + sg * (.6 - 2.4 * j), y - 5.4 + .5 * abs(j - 1))], (1.7, 1.5), FLUFF, lo + .12, n=12) for j in range(3)]; f.stroke([(x - 3.4, y + 4), (x + 3.4, y + 4)], TICK[2], .9)
    if p['arms']: arm((-20, -3), p['h2'], -.12)
    # stuffing that gets out through the top, like a fright of hair
    for x, y, n in ((9, -30, 5.4), (-7, -31, 5.), (1, -33, 6.4), (13, -28, 4), (5, -38, 4.4), (-3, -37, 3.6), (11, -34, 3.4)): q = K((x + tg * .1 * -y * .05, y))[0]; f.orb(q[0], q[1], n, n * .88, FLUFF, .02 - .05 * (x > 6), line=FLUFF[0])
    m = f.form(K((-25, 6.4, 1), (-22.6, -3), (-24, -13), (-23, -21), (-27, -31, 1), (-15, -28), (0, -30.4), (15, -28), (27.4, -31, 1), (24, -21), (25.4, -12), (23.6, -3), (26, 6.4, 1), (12, 4), (-10, 4)), CREAM, 11, .06)
    U = ((X - o[0]) * c + (Y - o[1]) * s) / wd; V = (-(X - o[0]) * s + (Y - o[1]) * c) / hs; z = m & (np.floor((U * (1 - .010 * (V + 13) ** 2 * .3) + 80) / 4.2) % 2 == 0); f.ink(z, TICK, relief(m, 11) + .10); f.stroke(K((-19, 1.4), (-8, 2.8), (8, 2.6), (18, 1.8)), CREAM[1], .6)
    f.stroke(K((-14, -28), (-9, -26), (-4, -28.4), (1, -26), (6, -28.6), (11, -26), (16, -27.4)), TICK[0], 1.)
    for x, y in ((-18.6, -3), (18.6, -4), (19.4, -21)): q = K((x, y))[0]; f.orb(q[0], q[1], 2.1, 2., STRAW, .06); [f.stroke([q, (q[0] + 4 * math.cos(g), q[1] + 4 * math.sin(g))], TICK[1], .5) for g in (.6, 2.4, 4.2, 5.6)]; f.orb(q[0], q[1], 1.8, 1.7, STRAW, .14)
    q = K((24, -11))[0]; q2 = (q[0] + 5 + 2.6 * math.sin(tg), q[1] + 11 * math.cos(tg * .5)); f.form([(q[0] - 1, q[1] - 2), (q[0] + 3, q[1] - 2), (q2[0] + 3.4, q2[1] - 1, 1), (q2[0] - 4, q2[1] + 1, 1)], FLUFF, 2, .2); [f.stroke([(q[0] * (1 - k) + (q2[0] - 2.4) * k, q[1] * (1 - k) + q2[1] * k), (q[0] * (1 - k) + (q2[0] + 2) * k + 1, q[1] * (1 - k) + q2[1] * k - .6)], FLUFF[0], .5) for k in (.35, .55, .75)]
    # a row of teeth that never stops
    j = p['jaw'] * 5; y0 = -4.6; ch_ = 1. if p['teeth'] else 0.; z = ring(K((-13, y0 - 1.6), (-4, y0 - 2.4), (7, y0 - 1.6), (9, y0 + 2 + j * .5), (6, y0 + 4.6 + j), (-3, y0 + 5.4 + j), (-12, y0 + 4.6 + j), (-14.4, y0 + 2 + j * .5))) & m; f.flat(grow(z) & m, TICK[0]); f.flat(z, STEEL[0])
    for k in range(6):
        x = -12 + 3.5 * k; f.slab(K((x, y0 - 1.6), (x + 3, y0 - 1.6), (x + 3, y0 + 1.6 - .8 * ch_ * (k % 2)), (x, y0 + 1.6 - .8 * ch_ * (k % 2))), CREAM, .95 - .1 * (k % 2)); f.slab(K((x + .4, y0 + 4.2 + j), (x + 3.2, y0 + 4.2 + j), (x + 3.2, y0 + 2.4 + j * .8 - ch_ * ((k + 1) % 2)), (x + .4, y0 + 2.4 + j * .8 - ch_ * ((k + 1) % 2))), CREAM, .72)
    # two eyes that have not closed since the shop
    for x, y, n, near in ((-10.4, -16, 7., 0), (5.6, -16.4, 8.6, 1)):
        e = p['eye']; q = K((x - (0 if near else 1.2) * p['pop'], y - 2.4 * p['pop']))[0]; nn = n * (1 + .12 * p['pop']); f.orb(q[0], q[1], nn + .6, (nn + .6) * max(.5, hs), FLUFF, .22, line=TICK[0]); d = np.hypot(X - q[0], (Y - q[1]) / max(.5, hs)); w = d < nn
        for g, l in ((.5, .5), (1.2, .4), (2.3, .5), (3.6, .44), (5.2, .5), (5.9, .4)): f.stroke([(q[0] + nn * .95 * math.cos(g), q[1] + nn * .95 * math.sin(g) * hs), (q[0] + nn * (1 - l * .7) * math.cos(g + .14), q[1] + nn * (1 - l * .7) * math.sin(g + .14) * hs), (q[0] + nn * (1 - l) * math.cos(g), q[1] + nn * (1 - l) * math.sin(g) * hs)], VEIN[1], .5, w)
        i_ = (math.floor(q[0] + p['look'][0] * nn) + .5, math.floor(q[1] + p['look'][1] * nn * hs) + .5); di = np.hypot(X - i_[0], Y - i_[1]); f.flat(w & (di < 3.5), STRAW[1]); f.glow(np.where(w & (di < 2.7), .72, 0), JOLT); f.flat(w & (di < 1.6), STEEL[0])
        if e < .95: lid = w & ((Y - q[1]) / hs < -nn + 2 * nn * (1 - e)); f.part(lid, TICK, relief(m | w, 9) + .05); f.stroke(K((x - n, y - n + 2 * n * (1 - e)), (x, y - n + 2 * n * (1 - e) + 1.4), (x + n, y - n + 2 * n * (1 - e))), TICK[0], .8, w)
        b = p['brow']; f.form(K((x - n * .8, y - n - 3.4 + (1.6 - 2.6 * b) * (-1 if near else 1) * .9), (x, y - n - 4.6), (x + n * .8, y - n - 3.4 - (1.6 - 2.6 * b) * (-1 if near else 1) * .9), (x + n * .7, y - n - 1.4 - (1.6 - 2.6 * b) * (-1 if near else 1) * .9), (x, y - n - 2.6), (x - n * .7, y - n - 1.4 + (1.6 - 2.6 * b) * (-1 if near else 1) * .9)), TEMPER, 2, -.02)
    if p['arms']: glove(p['h2'], 1, -.04); arm((20, -2), p['h1'], .06); glove(p['h1'], -1, .08)
    for x, y, k in p['drops']: q = (CX + x, GROUND + y); f.form([(q[0], q[1] - 3.6 * k, 1), (q[0] + 1.9 * k, q[1]), (q[0], q[1] + 1.9 * k), (q[0] - 1.9 * k, q[1])], STEEL, 2, .30)
    f.p = p; f.o = o; return f
def axis(x, L, lean=0., sag=0., y=0.): return tuple((x + lean * q ** 1.6 + sag * math.sin(math.pi * q), -y - 9.4 - L * q) for q in (0, 1 / 3., 2 / 3., 1))
def fit(L): k = 52. / max(8, L); return (min(27, 20 * k ** .32), min(20, 10 * k ** .55), min(23, 16 * k ** .34))          # what he loses in height he gains in width
BASE.update(ax=axis(0, 52))
def idle(i):
    t, b, l, l2, l3 = sway(i); j = 1 if i % 2 else -1; k = {13: .80, 14: .55, 15: 1.24, 16: 1.12, 17: .92, 18: 1.04}.get(i, 1.); L = (52 + 1.6 * math.sin(tau * 2 * t)) * k; fly = {15: 1, 16: .6, 17: .2}.get(i, 0)      # something fell in the next room
    return figure(t=t, ax=axis(0, L, 2.4 * l + .7 * j, .8 * l2), rad=fit(L), head=(.5 * j, 0, .03 * l2 + .012 * j), hsq=1 + .10 * (k - 1), teeth=i % 2, eye={6: .45, 7: .1, 8: .5, 13: .75, 14: .55}.get(i, 1.), pop=1.1 * fly, look=(-.35, .1) if i < 4 or i > 18 else (-.1, -.3) if i < 9 else (.35, 0) if i < 13 else (-.4, 0), h1=(10 + .6 * j + 12 * fly, 3 - 10 * fly), h2=(-15 - .5 * j - 10 * fly, 3 - 11 * fly), jaw=.9 * fly, tag=.5 * l3 + 1.4 * fly, brow=.4 * fly - .5 * (.55 <= k < .9),
        drops=((-30, -84 + 2.2 * (i - 2), 1.),) if 2 <= i <= 11 else ())
AT = steps(BASE, None, dict(ax=axis(2, 40, 2), rad=fit(40), eye=.75, brow=-.8, teeth=1, h1=(13, 2), h2=(-18, 2)), dict(ax=axis(4, 26, 3), rad=fit(26), hsq=.94, eye=.6, brow=-1.2, teeth=0, hot=.35, tag=-.5), dict(ax=axis(6, 14, 4), rad=fit(14), hsq=.80, eye=.45, teeth=1, hot=.7, brow=-1.6, tag=-.9, h1=(16, 0), h2=(-21, 0)),
    dict(ax=((-86., -62.), (-72., -72.), (-60., -86.), (-52., -104.)), rad=(13, 8, 12), hsq=1.08, eye=1., pop=1.2, jaw=1., hot=.2, brow=.6, teeth=0, look=(-.4, .4), h1=(33, -14), h2=(-31, -18), tag=2.2, head=(0, 0, .12)), dict(ax=axis(-92, 15, -6), rad=(29, 21, 24), hsq=.76, pop=.7, jaw=1.2, hot=.9, h1=(30, -22), h2=(-31, -20), tag=-1.2, look=(-.4, .2), head=(0, 0, -.06)), dict(ax=axis(-88, 74, 6, 4, 6), rad=(13, 7, 12), hsq=1.08, pop=1., jaw=.6, hot=.3, teeth=1, h1=(26, 10), h2=(-26, 10), tag=1.8, head=(0, 0, .04)),
    dict(ax=((-26., -34.), (-38., -50.), (-48., -68.), (-54., -86.)), rad=(14, 8, 13), hsq=1.02, pop=.5, jaw=.5, hot=0., teeth=0, h1=(27, -6), h2=(-27, -8), tag=1., look=(.35, .2), head=(0, 0, .10)), dict(ax=axis(-4, 28, 4), rad=fit(28), hsq=.90, pop=0., jaw=0., eye=.6, brow=-.6, teeth=1, h1=(13, 2), h2=(-18, 2), tag=-.8, head=(0, 0, 0.)), dict(ax=axis(0, 60, -3), rad=fit(60), hsq=1.03, eye=1., brow=0., teeth=0, h1=(11, 2), h2=(-16, 2), tag=.8, look=(-.35, .1)))
def attack(i):
    if i == 0: return idle(0)
    f = figure(**{**AT[i], 't': i / 10})
    if i == 4: dust(f, CX + 4, GROUND - 1, 6, 24, .9, 2); [f.glow(np.where(tube([(CX + 6 - 9 * k, GROUND - 14 - 5 * k), (CX - 22 - 9 * k, GROUND - 54 - 9 * k), (CX - 58 - 7 * k, GROUND - 82 - 12 * k)], (.4, 1.5, .5), 50)[0] & ~f.solid, .55 - .1 * k, 0), STEELARC) for k in (-1, 0, 1)]
    if i == 5:
        g = blast(CX - 94, GROUND - 6, 56, 1.0, 3, .42); f.glow(g * (~f.solid), JOLT); dust(f, CX - 94, GROUND - 1, 11, 50, 1.2, 2)
        for a in (.25, .7, 2.45, 2.9): c, s = math.cos(a), math.sin(a); f.glow(np.where(tube([(CX - 94 + 50 * c, GROUND - 14 - 50 * s), (CX - 94 + 74 * c, GROUND - 14 - 74 * s)], (2., .5), 20)[0] & ~f.solid, .9, 0), JOLT)
    if i == 6: dust(f, CX - 92, GROUND - 2, 11, 56, .8, 2)
    return f
HUG = dict(h1=(15., -31.), h2=(-15., -31.))
CT = steps(BASE, None, dict(ax=axis(0, 44), rad=fit(44), eye=.8, brow=-.6, h1=(20, -14), h2=(-22, -14), teeth=1), dict(HUG, ax=axis(0, 30), rad=fit(30), hsq=.94, eye=.5, brow=-1.2, teeth=0, hot=.3, tag=-.4), dict(ax=axis(1, 19), rad=fit(19), hsq=.88, eye=.25, teeth=1, hot=.6), dict(ax=axis(-1, 12), rad=fit(12), hsq=.80, eye=.08, brow=-1.6, teeth=0, hot=.85, tag=-.8), dict(ax=axis(1.4, 9), rad=(28, 22, 25), hsq=.74, teeth=1, hot=1.1), dict(ax=axis(-1.4, 10), teeth=0, hot=1., eye=.5, look=(-.4, .1)), dict(ax=axis(1.4, 9), teeth=1, hot=1.15, eye=.6), dict(ax=axis(-1, 11), teeth=0, hot=.9, eye=.35),
    dict(ax=axis(0, 86, 0, 3, 3), rad=(12, 6, 11), hsq=1.12, eye=1., pop=1.4, jaw=1.2, hot=.25, h1=(31, -16), h2=(-31, -16), tag=2., brow=.6), dict(ax=axis(0, 40, 3), rad=fit(40), hsq=.95, pop=0., jaw=0., hot=0., h1=(12, 2), h2=(-17, 2), tag=-.8, eye=.7, brow=0., teeth=1), None)
def cast(i):
    if i in (0, 11): return idle(0)
    f = figure(**{**CT[i], 't': i / 12})
    if 4 <= i <= 8:
        for j in range(5): a = .35 + j * .62 + .2 * math.sin(i * 2.3 + j); c, s = math.cos(a), math.sin(a); f.glow(bolt((CX + 36 * c, GROUND - 26 - 26 * s), (CX + (58 + 7 * ((i + j) % 3)) * c, GROUND - 26 - (50 + 6 * ((i + j) % 3)) * s), i * 7 + j, 4., 1., 0) * (~f.solid) * (Y < GROUND), JOLT)
    return f
HT = steps(BASE, dict(ax=((0., -9.4), (4., -28.), (18., -44.), (37., -50.)), rad=(18, 9, 14), eye=.12, jaw=1.1, brow=-1., h1=(30, -10), h2=(-30, -20), tag=-1.6, hsq=.96), dict(ax=((0., -9.4), (6., -27.), (25., -38.), (48., -37.)), rad=(18, 9, 14), h1=(30, -20), h2=(-32, -10), tag=-2.4, teeth=1), dict(ax=((0., -9.4), (-3., -30.), (-10., -49.), (-23., -65.)), rad=(17, 9, 14), eye=1., pop=1.3, jaw=.8, brow=.4, h1=(29, -14), h2=(-28, 4), tag=2.2, hsq=1.05, teeth=0, look=(.2, .2)), dict(ax=axis(0, 46, 14, -3), rad=fit(46), pop=.4, jaw=.4, tag=-1.2, h1=(20, 0), h2=(-22, 0), hsq=1., teeth=1), dict(ax=axis(0, 54, -9, 2), rad=fit(54), pop=0., jaw=0., tag=.8, teeth=0, look=(-.35, .1), h1=(12, 2), h2=(-17, 2)), dict(new=1, ax=axis(0, 50, 5, -1), rad=fit(50), teeth=1, tag=-.4), None)
def hurt(i): return idle(0) if i == 6 else figure(**{**HT[i], 't': i / 7})
#  what holds him together is that he never lets go; and he lets go
DT = steps(BASE, dict(HT[0]), dict(HT[1]), dict(HT[2]), dict(ax=axis(0, 30, 3), rad=fit(30), pop=.3, eye=1., jaw=0., teeth=1, h1=(14, 2), h2=(-19, 2), tag=-1., brow=.6, hsq=.92, look=(0, -.3), hot=.5), dict(ax=axis(0, 92, -4, 4), rad=(13, 6, 11), N=4.6, hsq=1.12, pop=1.4, jaw=1.2, hot=.2, h1=(31, -10), h2=(-31, -12), tag=2., look=(0, .3)), dict(ax=axis(0, 112, 10, -8), rad=(11, 5, 9), N=4., hot=0., pop=.8, jaw=.7, eye=.85, teeth=0, hsq=1.04, tag=.4, h1=(27, 6), h2=(-27, 8)), dict(ax=((0., -8.), (3., -56.), (24., -90.), (58., -84.)), N=3.6, rad=(12, 6, 9), eye=.6, pop=.2, jaw=.4, h1=(29, 0), h2=(-28, 12), tag=-1.6, brow=0.), dict(ax=((0., -8.), (14., -40.), (44., -52.), (76., -34.)), N=3.6, rad=(12, 7, 9), eye=.45, pop=0., head=(0, 0, -.2)),
    dict(ax=((-10., -9.), (20., -12.), (46., -10.), (70., -17.)), N=3.8, rad=(9, 8, 8), eye=.3, jaw=.2, head=(4, -4, -.55), hsq=.92, h1=(18, 8), h2=(-26, 6), tag=1.4), dict(ax=((-12., -9.), (20., -9.), (48., -9.), (73., -14.)), rad=(8, 8, 8), eye=.15, jaw=0., hsq=.98, tag=.6), dict(ax=((-13., -9.), (20., -9.), (48., -9.), (73., -14.)), eye=0., tag=.4))
def death(i):
    f = figure(**{**DT[min(i, len(DT) - 1)], 't': i / 17})
    if i == 8: dust(f, CX + 54, GROUND - 1, 9, 42, 1., 3)
    f.gone = {11: .10, 12: .27, 13: .47, 14: .68, 15: .90, 16: 9}.get(i, 0); return f
CLIPS = dict(idle=(idle, 24), attack=(attack, 10), cast=(cast, 12), hurt=(hurt, 7), death=(death, 17)); STRIKES = dict(attack=[5]); VOICE, LIGHT, BITS = 'jackbox', JOLT, STEEL
