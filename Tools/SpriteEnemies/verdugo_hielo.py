"""Verdugo Novato: first day. The hood went into the wash with something white, the axe weighs more than he does, and it still has its price on."""
import kit; CANVAS = (304, 186, 162, 166); kit.canvas(*CANVAS)
from kit import *
HOOD = ramp('3a1030', '86295a', 'cc5a84', 'f093aa', 'ffcfcc'); SKIN = ramp('34203c', '7c5068', 'bb8686', 'e8b89c', 'ffe4c4'); SHIRT = ramp('32345a', '737a9e', 'b2bcd0', 'f0f2ee'); PANTS = ramp('121a38', '27396c', '43629c', '7a9cc8'); HIDE = ramp('1a0f18', '452a28', '744a32', 'aa7a48', 'd8b070'); STEEL = ramp('141a2e', '34425e', '6a7f9e', 'aac0d0', 'eef8fa'); CARD = ramp('5a4a50', 'c8b48c', 'f6eccc'); BREATH = ramp('2c6ea0', '6cc0e0', 'c8f4fa', 'ffffff'); RED = ramp('5a0f20', 'd8333c'); APRON = ramp('120d1a', '2a2030', '4a3844', '75606a', 'a08c8c')
PALETTE = HOOD + SKIN + SHIRT + PANTS + HIDE + STEEL + CARD + RED + APRON
#  g: where the near hand grips and a: where the axe points; u2: how far down the handle the far hand is; e1, e2: elbows; k1, k2, f1, f2: knees and feet (and how their toes turn); head: moved, turned; tip: the point of the hood; puff: air in the chest
BASE = dict(x=0., y=0., lean=2.5, sq=1., wide=1., roll=0., head=(0., 0., 0.), tip=(0., 0.), g=(-7., -42.), a=-.60, u2=-13., free=None, e1=(9., -37.), e2=(-16., -48.), k1=(-1., -21.), k2=(5., -21.), f1=(-13., 0., 0.), f2=(14., 0., 0.),
            jaw=.35, eye=1., look=(-.8, .4), brow=.5, puff=0., tag=0., sweat=0., book=None, axe=None, cross=0, back=0)
def figure(**kw):
    p = dict(BASE); p.update(kw); f = Fig(); bn = bend(p['x'], p['y'], p['lean'], p['sq'], p['wide'], 80.); r = p['roll']; pv = (CX + p['x'] + 10, GROUND - 3); cr, sr = math.cos(r), math.sin(r)
    def at(q):
        z = bn(q); return z if not r else (pv[0] + (z[0] - pv[0]) * cr - (z[1] - pv[1]) * sr, min(GROUND + .8, pv[1] + (z[0] - pv[0]) * sr + (z[1] - pv[1]) * cr)) + tuple(z[2:])
    P = lambda *L: [at(q) for q in L]; pf = p['puff']
    # the axe: rigid, wherever the hands take it
    G_, a = (at(p['g']), p['a'] + r) if p['axe'] is None else ((CX + p['axe'][0], GROUND + p['axe'][1]), p['axe'][2]); c, s = math.cos(a), math.sin(a); A = lambda *L: [(G_[0] + u * c - v * s, min(GROUND + .8, G_[1] + u * s + v * c)) + tuple(z) for u, v, *z in L]
    def axe():
        f.limb(A((-19, 1), (0, 0), (28, -.6), (60, 0)), (2.1, 1.9, 1.8, 2.1), HIDE, .12, lambda q, d: .16 * np.sin(q * 60), n=60); f.form(A((-21, -2), (-17, -2.4), (-17, 3.4), (-21, 3)), STEEL, 2, .1)
        f.form(A((46, -3), (43, -10), (36, -15), (26, -17.6, 1), (31, -26), (40, -32), (52, -34), (64, -31), (73, -24), (78, -15, 1), (67, -14.4), (60, -10), (57, -3), (57, 4), (46, 4)), STEEL, 7, .02, .14, 4)
        f.stroke(A((28, -18.6), (33, -25), (41, -30), (52, -31.8), (63, -29), (71, -22.6), (75.6, -16)), STEEL[4], 1.); f.stroke(A((37, -18.4), (43, -23), (52, -25), (61, -23), (67.6, -17.4)), STEEL[1], .7); f.stroke(A((47, -8), (52, -9), (57, -8)), STEEL[1], .6)
        f.form(A((48, 3), (55, 3), (55, 8), (51.4, 14, 1), (48, 8)), STEEL, 3, .06); f.form(A((45, -4), (58.4, -4), (58.4, 4.4), (45, 4.4)), HIDE, 3, -.02); f.stroke(A((47.4, -3.4), (47.4, 4)), HIDE[4], .5); f.stroke(A((56, -3.4), (56, 4)), HIDE[4], .5)
        q = A((51.6, .2))[0]; f.flat(np.hypot(X - q[0], Y - q[1]) < 1.5, STEEL[3])
        # the price, on its string: always hangs straight down
        q = A((39, 1))[0]; z = p['tag']; e = (q[0] + 3 * z, min(GROUND - 8, q[1] + 8)); f.stroke([q, ((q[0] + e[0]) / 2 + z, (q[1] + e[1]) / 2), e], CARD[1], .55, np.ones((H, W), bool)); t = lambda u, v: (e[0] + u + z * .22 * v, e[1] + v - z * .2 * u)
        f.slab([t(-2, -1), t(2, -1), t(4.4, 2), t(4.4, 9), t(-4.4, 9), t(-4.4, 2)], CARD, .9, .2, .2); f.stroke([t(-2, 3.6), t(2.4, 3.4)], RED[1], .6); f.stroke([t(-2.4, 6), t(2.4, 6)], RED[0], .5)
    # far arm first: bare, thin, with the leather cuff of someone twice his size
    s1, s2 = (6., -54. - pf), (-5. - pf, -53. - pf); hb = A((p['u2'], 0))[0] if p['free'] is None else at(p['free'])
    def thin(s, e, h, lo):
        e, S = at(e), at(s); f.limb([S, ((S[0] + e[0]) / 2, (S[1] + e[1]) / 2), e, ((e[0] + h[0]) / 2, (e[1] + h[1]) / 2), h], (3.6, 2.7, 2.5, 2.4, 1.9), SKIN, lo, n=34); d = (h[0] - e[0], h[1] - e[1]); n = math.hypot(*d) or 1; d = (d[0] / n, d[1] / n); C = lambda *L: [(h[0] - d[0] * u - d[1] * v, h[1] - d[1] * u + d[0] * v) for u, v in L]
        f.form(C((3.4, -3.6), (3.2, 3.6), (8.6, 3), (8.6, -3)), HIDE, 3, lo + .06); f.stroke(C((4.8, -3.2), (4.6, 3.2)), HIDE[4], .5); q = C((6.8, -.6))[0]; f.flat(np.hypot(X - q[0], Y - q[1]) < 1., STEEL[4])
    def fist(h, lo, ang):
        c_, s_ = math.cos(ang), math.sin(ang); K = lambda *L: [(h[0] + u * c_ - v * s_, h[1] + u * s_ + v * c_) for u, v in L]; f.form(K((-4, -3), (0, -4), (4, -3), (4.2, 2.4), (0, 3.6), (-4, 2.6)), SKIN, 3, lo + .06)
        for k in (-2, .2, 2.4): f.stroke(K((k, -2.8), (k - .2, 2.4)), SKIN[1], .5)
    if p['axe'] is not None: axe()
    # legs: knees that knock, and boots of another number
    def leg(h, k, q, lo):
        x, y, t = q; o = (CX + x, GROUND + y) if not r else at((x - p['x'], y)); c_, s_ = math.cos(t + r), math.sin(t + r); B = lambda *L: [(o[0] + u * c_ - v * s_, min(GROUND + .6, o[1] + u * s_ + v * c_)) + tuple(z) for u, v, *z in L]; K_, H_ = at(k), at(h); an = B((1.4, -8))[0]
        f.limb([H_, ((H_[0] + K_[0]) / 2 - .6, (H_[1] + K_[1]) / 2), K_, ((K_[0] + an[0]) / 2 + .4, (K_[1] + an[1]) / 2), an], (6., 4.6, 3.8, 3.4, 3.), PANTS, lo, n=34); f.form([(K_[0] - 3, K_[1] - 3), (K_[0] + 2.4, K_[1] - 3.2), (K_[0] + 2.6, K_[1] + 2), (K_[0] - 2.6, K_[1] + 2.4)], PANTS, 2, lo + .24); f.stroke([(K_[0] - 2, K_[1] - .6), (K_[0] + 1.4, K_[1] - .8)], PANTS[0], .45)
        f.form(B((-4, -10.4), (6, -11, 1), (6, -6), (8, -2.6), (7.6, .5, 1), (-11, .5, 1), (-12.6, -3.4), (-9, -6.4), (-4, -7)), HIDE, 4, lo - .04, .1); f.stroke(B((-11.4, -1), (7, -1)), HIDE[0], .6); f.form(B((-5, -12), (7, -12.4), (7, -9), (-4.8, -8.6)), HIDE, 2, lo + .16); f.stroke(B((-6, -6), (-3, -4.6), (0, -4.4)), HIDE[0], .5)
    leg((8, -34), p['k2'], p['f2'], -.16); leg((0, -34), p['k1'], p['f1'], .04)
    if p['book'] is None: thin(s2, p['e2'], hb, -.12)
    # trunk: a vest that would fit two of him, and the apron over it
    f.form(P((-6 - pf, -57 - pf), (-9 - 1.6 * pf, -48 - pf), (-7.4 - pf * .8, -40), (-6, -32), (3, -29), (12, -31), (12 + .3 * pf, -41), (12 + .7 * pf, -50 - pf), (9, -58 - pf), (2, -60 - pf)), SHIRT, 7, .06, .06); f.form(P((-3, -60 - pf), (-2, -54 - pf), (3, -51 - pf), (8, -55 - pf), (8, -61 - pf)), SKIN, 3, -.16)
    for q in ((-3 - pf, -46 - .5 * pf), (4, -45 - .5 * pf), (9, -46 - .5 * pf)): f.stroke(P(q, (q[0] + 1.4, q[1] + 6), (q[0] + .6, q[1] + 11)), SHIRT[1], .7)
    f.form(P((-7 - pf * .7, -46 - .4 * pf, 1), (6 + pf * .2, -45 - .4 * pf, 1), (9.4, -39), (11, -33), (10, -27.4, 1), (0, -25), (-9, -28, 1), (-9.4, -34), (-8.4 - pf * .4, -38)), APRON, 5, .04, .16, 3)
    f.stroke(P((-6, -44.4 - .4 * pf), (5, -43.4 - .4 * pf)), APRON[4], .5); f.stroke(P((-8.2, -29.4), (0, -26.6), (9, -28.8)), APRON[4], .45); f.stroke(P((-9, -36), (0, -34.4), (10.6, -36)), HIDE[3], 1.1); f.stroke(P((4, -45 - .4 * pf), (7, -51 - pf), (8, -57 - pf)), APRON[2], 1.)
    q = at((-3.4, -31)); f.stroke([(q[0] - 2.4, q[1] - 2), (q[0] + 2.4, q[1] + 1.6)], APRON[0], .5); f.stroke([(q[0] + 2, q[1] - 2.4), (q[0] - 2, q[1] + 2.2)], APRON[0], .5)
    # the manual, folded in his belt behind him
    if p['book'] is None: f.slab(P((11, -39), (17, -37.4), (16, -26), (10, -27)), RED, .7, .2); f.slab(P((16.4, -37), (18, -36.6), (17, -26.4), (15.6, -26.4)), CARD, .9); f.stroke(P((12, -36), (15.4, -35)), CARD[2], .6)
    # visitor's badge: day one
    q = at((8.4, -48 - pf)); f.slab([(q[0] - 3.4, q[1] - 3), (q[0] + 3.4, q[1] - 2.6), (q[0] + 3.4, q[1] + 3.4), (q[0] - 3.4, q[1] + 3)], CARD, .95); f.stroke([(q[0] + .2, q[1] - 1.6), (q[0] + .2, q[1] + 1.8)], RED[1], .6); f.flat((np.abs(X - q[0] + 1.) < .6) & (np.abs(Y - q[1] + 1.) < .6), RED[1])
    if p['axe'] is None: axe()
    def arms():
        h1 = A((0, 0))[0] if p['axe'] is None else at(p['g']); thin(s1, p['e1'], h1, .10); fist(h1, .08, a if p['axe'] is None else .4)
    if p['back']: fist(hb, 0., a); arms()
    # head: a pink sack, sewn by someone who had never seen a head
    o = at((-2 + p['head'][0], -62 + p['head'][1] - 1.4 * pf)); hr = p['head'][2] + .009 * p['lean'] + r; hd = about((-2, -62), hr, (o[0] + 2, o[1] + 62), 1 + .05 * pf); N = lambda *L: [hd(q) for q in L]; tx, ty = p['tip']; j = p['jaw']
    f.form(N((-10, -60), (-15, -55), (-16, -49, 1), (-11, -51.4), (-8, -45.6, 1), (-4, -50), (1, -45, 1), (4, -50), (10, -46.4, 1), (12, -51.4), (17, -51, 1), (13, -57), (8, -62)), HOOD, 5, -.10)
    h = f.form(N((-17, -72), (-17.6, -64), (-13, -57), (-4, -54.6), (6, -56.4), (12, -62), (13, -72), (10.4, -83), (6 + tx * .4, -92 + ty * .4), (-1 + tx * .8, -97.4 + ty * .8), (-9 + tx, -99 + ty), (-14 + tx * 1.2, -94 + ty * 1.2, 1), (-7 + tx * .8, -94 + ty * .8), (-7, -87), (-13, -81)), HOOD, 10, .06, .10, 2)
    f.stroke(N((9, -80), (3, -83.6), (-5, -83.4)), HOOD[1], .8); f.stroke(N((10.4, -61), (5, -65), (5.6, -72)), HOOD[1], .7); f.stroke(N((1 + tx * .5, -93 + ty * .5), (-3 + tx * .5, -91 + ty * .5), (-3, -87)), HOOD[1], .7); f.stroke(N((-12, -79.4), (-7, -83), (-3 + tx * .5, -90 + ty * .5)), HOOD[4], .7)
    # a patch, with its stitches
    f.slab(N((5, -77), (11, -76), (10.4, -69.4), (4.6, -70)), PANTS, .85, .3); [f.stroke(N(b_, c_), SHIRT[3], .5) for b_, c_ in (((4, -75), (6, -75)), ((4, -72), (6, -72)), ((7, -78), (7, -76)), ((9.4, -77.4), (9.4, -75.6)), ((7, -71), (7, -69)))]
    # two holes that do not agree, and what looks out of them
    for (u, v), w, b_ in (((-12., -70.4), 4.1, 1), ((-1.4, -72.8), 5.2, -1)):
        q = N((u, v))[0]; k = max(.12, p['eye']); f.flat((np.hypot((X - q[0]) / (w + 1.1), (Y - q[1]) / (w + .5)) < 1) & h, HOOD[0]); f.flat((np.hypot((X - q[0]) / w, (Y - q[1]) / (w - .3)) < 1) & h, SKIN[1])
        if p['cross']: [f.stroke([(q[0] - 2.4, q[1] - 2.4 * z), (q[0] + 2.4, q[1] + 2.4 * z)], SHIRT[3], .8) for z in (1, -1)]; continue
        e_ = (np.hypot((X - q[0]) / (w - .6), (Y - q[1]) / ((w - .8) * k)) < 1) & h; f.flat(e_, SHIRT[3]); f.flat((np.hypot(X - q[0] - p['look'][0] * w * .4, Y - q[1] - p['look'][1] * w * .3) < 1.35) & e_, HOOD[0])
        y0 = v - w - 1.2; z = p['brow'] * 2.2; f.stroke(N((u - 3.4, y0 + (z if b_ > 0 else -z) * .6 + .6), (u, y0 - .8), (u + 3.4, y0 - (z if b_ > 0 else -z) * .6 + .6)), HOOD[1], .9)
    f.form(N((-14.6, -66), (-19.6, -65), (-20, -61.6), (-15, -61)), HOOD, 2, .14)
    # mouth hole: he is wearing a brace, and the teeth knock
    f.flat(ring(N((-15, -60), (-10, -61.6), (-3, -61.6), (-1, -59), (-4, -56.4 + 4 * j), (-10, -55.6 + 5 * j), (-14.6, -57.4 + 3 * j))), HOOD[0]); f.slab(N((-13.4, -60.4), (-3, -61), (-3, -58.4), (-13, -57.8)), SHIRT, .95)
    if j > .15: f.slab(N((-12.6, -56.6 + 3.2 * j), (-4, -57 + 3.2 * j), (-4.4, -58.6 + 3.4 * j), (-12.4, -58.2 + 3.4 * j)), SHIRT, .7)
    f.stroke(N((-13.4, -59.2), (-3, -59.8)), STEEL[2], .5); [f.flat((np.abs(X - q[0]) < .5) & (np.abs(Y - q[1]) < 1), STEEL[2]) for q in N((-11, -59.4), (-8, -59.4), (-5.4, -59.6))]
    f.stroke(N((-12, -52.4), (-8, -50), (0, -49.6), (8, -51)), HOOD[3], .55)
    # hands last: they hold on for dear life
    def manual():
        q = at(p['book'][:2]); z, t = p['book'][2], p['book'][3]; c_, s_ = math.cos(t), math.sin(t); M = lambda *L: [(q[0] + u * c_ - v * s_, q[1] + u * s_ + v * c_) for u, v in L]
        f.slab(M((-1, 8), (-1 - 11 * z, 6), (-1 - 11 * z, -9), (-1, -7)), RED, .8, .3); f.slab(M((-1, 8), (-1 + 12 * z, 7), (-1 + 12 * z, -8), (-1, -7)), RED, .4)
        f.slab(M((-1, 6.4), (-1 - 9.6 * z, 4.6), (-1 - 9.6 * z, -8.4), (-1, -7)), CARD, .95, .1); f.slab(M((-1, 6.4), (-1 + 10.4 * z, 5.6), (-1 + 10.4 * z, -7.6), (-1, -7)), CARD, .7, .1)
        for k in range(4): f.stroke(M((-3, -4 + 2.6 * k), (-3 - 6 * z, -5 + 2.6 * k)), CARD[0], .45); f.stroke(M((1.4, -4 + 2.6 * k), (1.4 + (7 - 2 * (k % 2)) * z, -4.4 + 2.6 * k)), CARD[0], .45)
    if p['book'] is not None: manual(); hb = at((p['book'][0] + 1, p['book'][1] + 9)); thin(s2, p['e2'], hb, -.02); fist(hb, .02, p['book'][3])
    elif not p['back'] and (p['free'] is not None or p['axe'] is None): fist(hb, 0., a if p['free'] is None else a + 1)
    if not p['back']: arms()
    if p['sweat']:
        for u, v, z in ((15, -88, .1), (19, -78, .5), (-20, -84, .8)): k = (p['sweat'] + z) % 1; q = N((u + (4 if u > 0 else -4) * k, v + 7 * k * k - 3 * k))[0]; f.glow(np.clip(1.2 - np.hypot(X - q[0], (Y - q[1]) * .7) / (1.9 * (1 - .5 * k)), 0, 1) * (~f.solid), BREATH)
    f.p = p; f.mouth = N((-17, -58))[0]; return f
def idle(i):
    t, b, l, l2, l3 = sway(i); z = .7 * (i % 2) * (i not in (9, 10, 11, 12)); slip = {8: .4, 9: 1., 10: 1.3, 11: .9, 12: .3}.get(i, 0)      # he shivers; once per turn the axe wins a little
    return figure(x=z, sq=1 + .010 * b, lean=2.5 + 1.2 * l + 5 * slip, a=-.60 + .02 * l2 + .16 * slip, g=(-7 + slip, -42 - .7 * b - 2 * slip), e1=(9, -37 - .5 * b), e2=(-16 + slip, -48 - .5 * b), head=(-.6 * slip, .5 * l2, .04 * l2 - .08 * slip), tip=(1.6 * l3 + 2 * slip, .8 * l2), tag=.8 * l3 - 1.6 * slip, jaw=.35 if i % 2 else .1, f1=(-13, -2.4 * slip, -.10 * slip),
        eye={17: .5, 18: .1, 19: .6}.get(i, 1. + .1 * slip), look=(-.8, .4) if i < 8 else (.9, -.3) if i < 13 else (-.8, .4) if i < 20 else (-.2, .7), brow=.5 + .5 * slip, sweat=(t * 2) % 1 + .001, puff=.25 * b)
AT = steps(BASE, None,
    dict(x=2, lean=7, sq=.92, g=(-4, -40), a=-.42, e1=(12, -35), e2=(-13, -46), k1=(-3, -20), k2=(8, -21), head=(1, 1, .02), tip=(2, 1), tag=-1.4, jaw=.1, eye=.6, brow=-.9, look=(-1, .2)),
    dict(back=1, x=4, lean=6, sq=1.03, g=(12, -80), a=-.95, u2=-12, e1=(19, -66), e2=(-14, -70), k1=(0, -20), k2=(7, -21), head=(0, -1, -.06), tip=(4, 3), tag=1.6, jaw=.8, eye=1.1, brow=.2),
    dict(back=1, x=10, lean=20, sq=1.0, g=(15, -84), a=.12, e1=(22, -68), e2=(-6, -74), f1=(-12, -9, -.5), k1=(-6, -26), k2=(5, -21), head=(-1, 0, -.16), tip=(-3, 2), tag=-2., jaw=1., eye=1.2, brow=1., look=(1, -.8)),
    dict(back=1, x=-14, y=12, lean=-20, sq=1.06, wide=.95, g=(-10, -84), a=-2.1, e1=(8, -78), e2=(-20, -72), k1=(8, -18), k2=(14, -26), f1=(12, -18, .7), f2=(24, -24, 1.), head=(-1, 1, .02), tip=(9, 4), tag=3, jaw=1.2, eye=1.2, brow=.8, look=(-1, .6)),
    dict(back=0, x=-34, y=9, lean=-26, sq=.86, wide=1.04, g=(-23, -31), a=-3.30, u2=-11, e1=(-6, -36), e2=(-22, -44), k1=(16, -30), k2=(20, -36), f1=(10, -26, 1.1), f2=(20, -36, 1.4), head=(-2, 4, -.16), tip=(-6, 9), tag=-2, jaw=1.1, eye=.12, brow=-1.),
    dict(x=-36, y=0, lean=-22, sq=.72, wide=1.06, g=(-21, -31), a=-3.33, e1=(-4, -38), e2=(-20, -46), k1=(6, -12), k2=(16, -14), f1=(-2, -4, .8), f2=(12, -2, .6), head=(-2, 5, -.24), tip=(-9, 12), tag=.5, jaw=.6, eye=.5, brow=.8, look=(-.6, .9)),
    dict(x=-22, lean=9, sq=.90, wide=1., g=(-22, -36), a=-3.30, u2=-10, e1=(-6, -36), e2=(-20, -46), k1=(-5, -17), k2=(6, -18), f1=(-34, 0, -.25), f2=(-6, 0, 0), head=(0, 1, .12), tip=(3, 1), tag=0., jaw=.1, eye=.2, brow=-1.),
    dict(x=-9, lean=10, sq=1.02, g=(-12, -50), a=-1.75, u2=-13, e1=(3, -42), e2=(-17, -52), k1=(-1, -21), k2=(5, -21), f1=(-26, -7, -.4), f2=(4, 0, 0), head=(-1, 0, -.05), tip=(-3, 2), tag=2.4, jaw=.8, eye=1.2, brow=1., look=(.6, -.9)),
    dict(x=-3, lean=5, sq=.97, g=(-8, -43), a=-.86, u2=-13, e1=(8, -38), e2=(-16, -48), f1=(-15, 0, 0), f2=(12, 0, 0), head=(0, 1, 0), tip=(2, 2), tag=-1.6, jaw=.35, eye=1., brow=.6, look=(-.8, .4)))
def attack(i):
    f = idle(0) if i == 0 else figure(**{**AT[i], 'sweat': (i * .13) % 1 + .001})
    if i == 4: sweep(f, CX - 38, GROUND - 88, 72, 6.1, 4.55, 24, 1.)
    if i == 5: sweep(f, CX - 60, GROUND - 40, 80, 4.9, 3.3, 22, .85); f.glow(blast(CX - 100, GROUND - 6, 17, 1., 3, .8) * (~f.solid), BREATH); dust(f, CX - 100, GROUND - 1, 8, 24, 1.2, 2)
    if i == 6: dust(f, CX - 98, GROUND - 2, 8, 30, .8, 2)
    return f
CT = steps(BASE, None,
    dict(lean=3, e2=(-9, -40), free=(8, -30), head=(1, 1, .10), look=(.8, .9), jaw=.1, brow=.3, tag=.6),
    dict(book=(-21, -50, .15, .1), e2=(-14, -38), free=None, head=(0, 1, 0), look=(-.9, .8), eye=.8, tip=(-1, 1)),
    dict(book=(-22, -53, 1., -.06), e2=(-13, -37), head=(-1, 2, -.06), eye=.75, brow=0., look=(-1, .9), jaw=.1),
    dict(puff=1.4, lean=4, sq=1.01, head=(1, 0, .06), jaw=.75, eye=.9, brow=.2, tip=(1, 1), book=(-23, -52, 1., -.04)),
    dict(puff=3., lean=6, sq=1.03, head=(2, -1, .12), jaw=1., eye=1., tip=(2, 0)),
    dict(puff=4.6, lean=7, sq=1.05, head=(2, -2, .16), jaw=.9, eye=1.15, brow=.6, tip=(3, -2), tag=-1),
    dict(puff=5.4, lean=6, sq=1.05, head=(1, -2, .08), jaw=0., eye=1.25, brow=1., tip=(2, -3), tag=.8, look=(-.4, .2)),
    dict(puff=.6, lean=-6, sq=.96, head=(-2, 2, -.12), jaw=1.1, eye=.2, brow=.2, tip=(-3, 3), tag=1.6, book=(-20, -38, 1., .25), e2=(-12, -34)),
    dict(puff=-.6, lean=-2, sq=.95, head=(-1, 3, -.04), jaw=.2, eye=.5, brow=0., tip=(0, 2), tag=-.6, book=(-20, -40, .8, .2)),
    dict(puff=0., lean=2, sq=.98, book=(-20, -50, .2, .1), head=(0, 1, 0), eye=.9, jaw=.1, look=(-.9, .5), tip=(0, 0), tag=.2), None)
def cast(i):
    if i in (0, 11): return idle(0)
    f = figure(**CT[i]); mx, my = f.mouth
    if 4 <= i <= 6:                                                # the air of the whole floor goes in
        hot = np.zeros((H, W))
        for k in range(5): a0 = -.75 + .36 * k; z = (i * .37 + k * .29) % 1; L = [(mx - 4 - (12 + 24 * z) * math.cos(a0), my + (12 + 24 * z) * math.sin(a0)), (mx - 3 - (7 + 14 * z) * math.cos(a0 * .8), my + (7 + 14 * z) * math.sin(a0 * .8)), (mx - 2, my)]; m, _, u, d = tube(L, (.6, 1.2, 1.7), 30); hot = np.maximum(hot, np.where(m, (.95 - .4 * d) * (.35 + .65 * u), 0))
        f.glow(hot * (~f.solid), BREATH)
    if i == 7: sparks(f, [(mx - 8 - 5 * k, my - 6 + 5 * k, 1.2) for k in range(3)], BREATH)
    if i == 8: f.glow(jet(mx - 1, my + 1, math.pi - .05, 58, 15, i * .1) * (~f.solid), BREATH)
    if i == 9: f.smoke([(mx - 34, my - 5, 7, 1.2), (mx - 45, my - 10, 5.5, 1.2), (mx - 22, my - 1, 4.6, 1.2), (mx - 12, my + 1, 3, 1.2)], SHIRT)
    return f
HT = steps(BASE,
    dict(x=7, lean=15, sq=.96, g=(-2, -50), a=-.25, e1=(13, -42), e2=(-13, -56), head=(3, -1, .28), tip=(-8, 2), f1=(-14, -8, -.4), tag=-3, jaw=1.2, eye=.15, brow=-1.),
    dict(x=12, lean=20, sq=.93, g=(1, -52), a=-.02, head=(5, 0, .40), tip=(-10, 5), f1=(-12, -12, -.6), f2=(17, 0, 0), k1=(-6, -26), jaw=1.3, eye=.12, tag=-1),
    dict(x=11, lean=8, sq=.95, g=(-3, -46), a=-.38, head=(2, 1, .12), tip=(-3, 5), f1=(-6, -2, 0), k1=(-1, -21), jaw=.8, eye=1.2, brow=1., tag=2.4, look=(.5, -.6)),
    dict(x=6, lean=0, sq=.93, g=(-6, -41), a=-.70, e1=(9, -37), e2=(-16, -47), head=(-1, 2, -.06), tip=(4, 3), f1=(-10, 0, 0), jaw=.5, tag=1, look=(-1, .2)),
    dict(x=3, lean=1, sq=.97, g=(-7, -42), a=-.66, head=(0, 1, 0), tip=(2, 1), f1=(-12, 0, 0), f2=(15, 0, 0), jaw=.35, tag=-1.),
    dict(x=1, lean=2, sq=.99, a=-.61, head=(0, 0, 0), tip=(0, 0), tag=.3, f1=(-13, 0, 0), f2=(14, 0, 0)), None)
def hurt(i): return idle(0) if i == 6 else figure(**{**HT[i], 'sweat': .3 + .1 * i})
FALL = dict(e1=(12, -44), g=(14, -34), e2=(-9, -44), free=(-9, -34))
DT = steps(BASE, dict(HT[0]), dict(HT[1]),
    dict(x=8, lean=6, sq=.98, axe=(-10, -46, -1.5), g=(4, -44), e1=(13, -44), e2=(-14, -46), free=(-18, -56), head=(1, 0, .06), tip=(2, 2), f1=(-8, 0, 0), f2=(17, 0, 0), k1=(1, -21), k2=(8, -21), jaw=.9, eye=1.2, brow=1., look=(-1, .6), tag=2),
    dict(x=8, lean=5, sq=.99, axe=(-15, -33, -2.3), g=(9, -66), e1=(18, -56), free=(-12, -40), e2=(-13, -42), look=(-1, 1), jaw=.6, head=(1, 0, .10), tag=-2),
    dict(axe=(-22, -20, -3.22), lean=8, sq=1.02, look=(0, -1), eye=.7, jaw=.2, head=(1, -1, .16), tip=(-3, 2), tag=2, roll=.08),
    dict(FALL, axe=(-22, -19, -3.26), roll=.30, lean=3, eye=.3, jaw=.1, f1=(-6, 0, 0), f2=(12, 0, 0), k1=(0, -20), k2=(6, -20), tip=(-7, 0), tag=-1),
    dict(FALL, roll=.85, tip=(-10, -2), eye=.12, tag=.5), dict(FALL, roll=1.42, y=2, tip=(-11, 4), eye=.12, jaw=.8, cross=1, tag=0), dict(FALL, roll=1.50, y=0, tip=(-6, 10), jaw=.5, head=(0, 0, -.1)), dict(FALL, tip=(-3, 12), jaw=.3), dict(FALL, tip=(-3, 12.5), jaw=.2))
def death(i):
    f = figure(**DT[min(i, len(DT) - 1)])
    if i == 4: dust(f, CX - 76, GROUND - 1, 6, 16, .9, 5)
    if i in (7, 8): dust(f, CX + 40, GROUND - 1, 9, 40, 1.1 if i == 7 else .7, 4)
    if 8 <= i <= 11: q = (i - 7) * .8; sparks(f, [(CX + 78 + 13 * math.cos(q + k * 2.1), GROUND - 34 + 4 * math.sin(q + k * 2.1), 1.3) for k in range(3)], FIRE)
    f.gone = {11: .10, 12: .27, 13: .47, 14: .68, 15: .90, 16: 9}.get(i, 0); return f
CLIPS = dict(idle=(idle, 24), attack=(attack, 10), cast=(cast, 12), hurt=(hurt, 7), death=(death, 17)); STRIKES = dict(attack=[5]); VOICE, LIGHT, BITS = 'squire', BREATH, HOOD
