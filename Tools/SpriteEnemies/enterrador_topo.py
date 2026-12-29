"""Topo Enterrador: blind as a stone and proud of it. The hole he is best at is the one he hides in."""
import kit; CANVAS = (276, 172, 168, 148); kit.canvas(*CANVAS)
from kit import *
FUR = ramp('150f18', '30252d', '54434a', '806a68', 'b39c8e'); PINK = ramp('4a1a30', '963f56', 'd8787c', 'f6b0a0', 'ffdccb'); CLAW = ramp('5c4a50', 'b8a490', 'f6ecd2'); HIDE = ramp('1e1016', '46261e', '76452a', 'a8703c', 'd49c5c'); BRASS = ramp('3a1c10', '80501c', 'c88e2c', 'f4cc58', 'fff2b0')
STEEL = ramp('12141f', '343c50', '66748a', 'a2b2bc', 'e2ece8'); EARTH = ramp('150e14', '32222a', '553a34', '7d5a42', 'a88458'); WAX = ramp('8a6a58', 'd8c0a0', 'fff4dc'); CLOTH = ramp('0e1a1c', '1d3835', '356050', '5c8c62', '96b67e'); LENS = ramp('4a3018', 'c08a30', 'ffdc70', 'fffce4')
PALETTE = FUR + PINK + CLAW + HIDE + BRASS + STEEL + EARTH + WAX + CLOTH
#  rot: the whole mole turned about his belly; sink: how deep he is in his hole; head: moved and turned; fh, nh: far and near wrist and where the fingers point; stuck: the spade, planted there, when he is not holding it (sp None); sp: turn of the spade in the near hand; grip: 1 the far hand is on it too
BASE = dict(x=0., y=0., lean=0., sq=1., wide=1., rot=0., sink=0., head=(0., 0., 0.), jaw=.15, eyes=.72, brow=0., fh=(-33., -31., 1.9), nh=(-7., -33.), sp=-.62, slide=0., grip=0., over=0., f1=(-9., 0.), f2=(14., 0.), hole=0., flame=0., load=0., helm=None, stuck=None, clods=(), star=0., only=0)
def figure(**kw):
    p = dict(BASE); p.update(kw); f = Fig(); free = p['sp'] is None; cr, sr = math.cos(p['rot']), math.sin(p['rot']); hl = p['hole']
    def at(q):                                                    # he leans and squashes from the feet, and turns whole about the belly when he dives
        h = -q[1] / 70; a, b = q[0] * p['wide'] + p['lean'] * math.copysign(abs(h) ** 1.4, h), q[1] * p['sq'] + 36
        x, y = a * cr - b * sr, a * sr + b * cr - 36; return (CX + p['x'] + x, GROUND + p['y'] + y + p['sink']) + tuple(q[2:])
    P = lambda *L: [at(q) for q in L]
    def spade(Q):
        f.limb(Q((-17, 0), (12, 0), (42, 0)), (1.7, 1.7, 1.7), HIDE, .16, n=60); f.limb(Q((-18, -4.4), (-18, 4.4)), (1.8, 1.8), HIDE, .2, n=20)
        f.form(Q((38, -2.4), (38, 2.4), (43, 3), (44, 8.6, 1), (55, 8.4), (64, 0, 1), (55, -8.4), (44, -8.6, 1), (43, -3)), STEEL, 4, .12, .12); f.stroke(Q((42, 0), (54, 0)), STEEL[1], .7); f.stroke(Q((45, -6.6), (55, -6.4), (61, -1.8)), STEEL[4], .6)
        if p['load'] > 0:
            k = p['load']; f.form(Q((43, -6), (45, -11 * k - 3), (52, -14 * k - 3), (59, -9 * k - 2), (62, -1), (52, 3)), EARTH, 5, .1, .4)
            for u, v, r in ((48, -9, 2.2), (55, -11, 1.8), (52, -4, 1.6)): e = Q((u, v * k - 1))[0]; f.orb(e[0], e[1], r, r * .85, EARTH, .24)
    def held(*L): g, a = p['nh'], p['sp']; c, s = math.cos(a), math.sin(a); return P(*[(g[0] + (u + p['slide']) * c - v * s, g[1] + (u + p['slide']) * s + v * c) + tuple(w) for u, v, *w in L])
    def paw(w, a, lo, n=5):                                        # each hand is a shovel already
        c, s = math.cos(a), math.sin(a); Q = lambda *L: P(*[(w[0] + u * c - v * s, w[1] + u * s + v * c) + tuple(z) for u, v, *z in L])
        for k in range(n): v = -7 + 14 * k / (n - 1); f.form(Q((8, v - 1.7), (12.5, v * 1.16 - 1.7), (18.5 - abs(v) * .35, v * 1.36, 1), (12.5, v * 1.16 + 1.7), (8, v + 1.7)), CLAW, 2, .12 + lo, line=PINK[0])
        f.form(Q((-3, -4), (3, -7.6), (9, -8.6), (11.6, -4), (11.8, 3), (9.4, 8.4), (3, 7.6), (-3, 4)), PINK, 5, .06 + lo)
        for v in (-4.4, -.6, 3.6): f.stroke(Q((4.4, v * .8), (10.4, v)), PINK[1], .6)
        f.stroke(Q((1.4, -5), (0, 0), (1.4, 5)), PINK[1], .6)
    if hl: f.form([(CX - 36, GROUND + 1), (CX - 26, GROUND - 7 * hl), (CX - 6, GROUND - 11 * hl), (CX + 16, GROUND - 10 * hl), (CX + 32, GROUND - 6 * hl), (CX + 42, GROUND + 1)], EARTH, 5, -.14, .2)
    if p['stuck']: x, a = p['stuck']; c, s = math.cos(a), math.sin(a); spade(lambda *L: [(CX + x + (u - 58) * c - v * s, GROUND + 1 + (u - 58) * s + v * c) + tuple(w) for u, v, *w in L])
    if p['only']:                                                  # nobody home: two bottle ends that shine at the bottom of the hole
        f.flat(((X - CX - 2) / 27) ** 2 + ((Y - GROUND + 9 * hl) / 6.5) ** 2 < 1, EARTH[0])
        for u, w in ((-8, 3.6), (3, 4.4)): d2 = np.hypot(X - CX - u, Y - GROUND + 11.4 * hl) / w; f.glow(np.where(d2 < 1, .84 - .34 * d2 ** 2, 0), LENS); f.flat(np.hypot(X - CX - u + 1, Y - GROUND + 11 * hl) < 1.1, FUR[0])
        loose(f, p); return ground(f, p)
    # tail, stubby, and the feet
    f.limb(P((22, -12), (31, -10), (36, -14)), (3.4, 2.6, 1.2), PINK, -.12, n=20)
    def foot(q, lo):
        x, y = q
        for k in range(4): f.form(P((x - 9 + k * 3.2, y - 4), (x - 15 + k * 3.6, y - .4, 1), (x - 7 + k * 3.2, y - .2)), CLAW, 2, .1 + lo, line=PINK[0])
        f.form(P((x + 8, y - 7), (x - 1, y - 8.4), (x - 9, y - 5), (x - 10, y - 1), (x - 4, y), (x + 8, y)), PINK, 4, lo)
    foot(p['f2'], -.1)
    # far arm
    w = p['fh']; f.limb(P((-13, -47), (-24, -44), ((w[0] - 24) / 2 - 2, (w[1] - 44) / 2 - 1), (w[0], w[1])), (8, 7.4, 6, 4.4), FUR, -.10, n=40)
    if p['grip']: paw((w[0], w[1]), w[2], -.06, 5)
    else: paw((w[0], w[1]), w[2], .0)
    # one pear of velvet
    b = f.form(P((-14, -3), (-24, -12), (-27, -26), (-24, -41), (-16, -54), (0, -62), (15, -58), (26, -46), (31, -29), (29, -13), (20, -3), (3, -1)), FUR, 15, .02, .16)
    for x, y, k in ((22, -34, 1), (25, -22, 1), (19, -26, 0), (22, -12, 1), (17, -44, 0), (27, -30, 0)): f.stroke(P((x, y), (x - 1.6, y + 5)), FUR[4 if k else 1], .55)
    # canvas apron, with a bone in the pocket
    f.form(P((-23, -38), (-18, -45), (4, -45), (9, -38), (16, -22), (15, -10), (4, -7), (-14, -8), (-22, -13), (-26, -24)), CLOTH, 7, .05, .12); f.stroke(P((-21, -36), (-24, -24), (-20.4, -14.6), (-13, -10), (3, -9), (13, -12)), CLOTH[4], .5); f.limb(P((4, -44), (13, -51), (18, -57)), (2., 2., 2.), HIDE, .12, n=20)
    f.limb(P((12, -28), (21, -26), (29.6, -29)), (1.5, 1.5, 1.5), HIDE, 0, n=20)
    f.form(P((-21, -24), (-1, -23), (1, -13), (-8, -10.6), (-19, -13.4)), CLOTH, 3, .02); f.stroke(P((-19.6, -22), (-2, -21)), CLOTH[4], .5); f.stroke(P((8, -36), (11, -26), (10, -14)), CLOTH[1], .8)
    q = P((-10, -18.6))[0]; f.orb(q[0], q[1], 1.3, 1.3, BRASS, .2)
    foot(p['f1'], .06)
    near = lambda: hand(f, p, P, spade, held, paw)
    if not p['over']: near()
    # head: a wedge with a star at the end
    o, r, d = (-4, -64), p['head'][2], p['head'][:2]; T = about(o, r, d); K = lambda *L: P(*[T((o[0] + q[0], o[1] + q[1]) + tuple(q[2:])) for q in L]); j = p['jaw']
    if j > .1:
        f.form(K((-20, 6), (-21, 10 + 5 * j), (-14, 13 + 6 * j), (-3, 13 + 3 * j), (2, 6)), FUR, 4, -.08); f.flat(ring(K((-20, 6), (-19.6, 9 + 4 * j), (-14, 11 + 4.6 * j), (-6, 9 + 3 * j), (-4, 6))), PINK[0]); f.form(K((-14, 11 + 3.6 * j), (-10, 8.6 + 2 * j), (-6, 10 + 2 * j), (-9, 11 + 4 * j)), PINK, 2, -.02)
    h = f.form(K((17, 6), (18, -8), (11, -18), (0, -21), (-11, -17), (-18, -8), (-26, -3), (-31, 0), (-30, 6), (-22, 8.6), (-12, 10), (0, 14), (10, 13)), FUR, 10, .07, .14)
    for k, (u, v) in enumerate(((-24.4, 8.4), (-20.4, 9))): f.form(K((u - 2, v - 1.6), (u + 2, v - 1.4), (u + 1.6, v + 6.6), (u - 1.8, v + 6.4)), CLAW, 2, .3 - .12 * k, line=PINK[0])
    n = K((-31, 2.4))[0]; an = p['rot'] + r + math.pi                # the star: eleven fingers that never stop feeling the air
    for k in range(11): z = an - 2.5 + 5. * k / 10; l = 8.6 + 1.6 * math.sin(p['star'] * tau + k * 1.7) - 1.4 * (k % 2); f.limb([n, (n[0] + math.cos(z) * l * .6, n[1] + math.sin(z) * l * .6), (n[0] + math.cos(z + .1 * math.sin(k + p['star'] * tau)) * l, n[1] + math.sin(z) * l)], (2., 1.6, 1.1), PINK, .16 - .1 * (k % 2), n=14, line=PINK[1])
    f.orb(n[0], n[1], 3.9, 3.7, PINK, .14); f.flat(np.hypot(X - n[0] + 1.6, Y - n[1] - .8) < .8, PINK[0]); f.flat(np.hypot(X - n[0] - 1.2, Y - n[1] - .9) < .8, PINK[0])
    for a, c in (((-18, 3.6), (-12, 9)), ((-14, 4), (-7, 8))): f.stroke(K(a, ((a[0] + c[0]) / 2 - .6, (a[1] + c[1]) / 2 + 1), c), CLAW[1], .4)
    # glasses as thick as bottle ends
    f.stroke(K((-6, -5), (4, -7), (15, -6)), STEEL[0], .9)
    for u, v, w, k in ((-15.4, -5.6, 5., 1), (-3.4, -5.2, 6.4, -1)):
        q = K((u, v))[0]; f.orb(q[0], q[1], w + 1.5, w + 1.3, STEEL, -.02); d2 = np.hypot(X - q[0], Y - q[1]); L = d2 < w; f.flat(L, FUR[0]); ey = p['eyes']
        if ey > .06:
            up = -(X - q[0]) * math.sin(r + p['rot']) + (Y - q[1]) * math.cos(r + p['rot']); la = (X - q[0]) * math.cos(r + p['rot']) + (Y - q[1]) * math.sin(r + p['rot']); lid = up > w * (1 - 2 * min(1, ey)) + k * la * .34 * (.4 + p['brow'])
            f.glow(np.where(L & lid, .84 - .34 * (d2 / w) ** 2, 0), LENS); f.flat((np.hypot(X - q[0] + 1.5, Y - q[1] - .6) < 1.5) & lid & L, FUR[0]); e2 = f.lit & L & (np.hypot(X - q[0] - w * .32, Y - q[1] + w * .42) < 1.1) & lid; f.flat(e2, WAX[2])
    f.stroke(K((-11, -6.6), (-9.6, -7.2)), STEEL[2], .9)
    if p['helm'] is None: helmet(f, K, p)
    if p['over']: near()
    loose(f, p)
    return ground(f, p)
def loose(f, p):
    if p['helm'] is not None: x, y, z = p['helm']; c, s = math.cos(z), math.sin(z); helmet(f, lambda *L: [(CX + x + q[0] * c - (q[1] + 14) * s, GROUND + y + q[0] * s + (q[1] + 14) * c) + tuple(q[2:]) for q in L], p)
def helmet(f, K, p):                                              # brass, dented, with the candle stuck on the front
    fl = p['flame']; c = K((-9, -22), (-10, -30)); f.limb(c, (2.7, 2.5), WAX, .05, n=20)
    f.form(K((-17, -11), (-14, -20), (-4, -26), (8, -24), (16, -15), (18, -7), (4, -10), (-8, -13)), BRASS, 7, .02, .1); f.form(K((-23, -9), (-16, -14), (-2, -13.6), (12, -9), (20, -3), (15, -2.6), (2, -8.4), (-12, -9.6)), BRASS, 2, .14)
    f.stroke(K((-1, -25), (3, -18), (4, -12)), BRASS[1], .7); f.stroke(K((.8, -25), (4.8, -18), (5.8, -12)), BRASS[4], .5); f.form(K((-14, -19), (-12, -23), (-7, -23.6), (-5, -20), (-9, -17)), BRASS, 2, .14)
    if fl > -.9: a, b = K((-10, -31))[0], K((-10, -32))[0]; f.glow(tongue(a[0], a[1] + .4, 10 + 1.6 * math.sin(fl * tau * 3), 3.1, bend=2.2 * math.sin(fl * tau * 2) , t=fl * 3) * (~f.solid), FIRE)
def hand(f, p, P, spade, held, paw):                               # near arm, one mass from the shoulder, and the fist round the handle
    w = p['nh']; m = ((w[0] + 15) / 2 + 5, (w[1] - 46) / 2 + 6); free = p['sp'] is None
    if not free: spade(held)
    f.limb(P((15, -46), (18, -37), m, (w[0] + 3, w[1] + 1) if not free else w[:2]), (8.6, 8.2, 6.8, 5.2), FUR, .10, lambda q, d: .16 * (noise(X * .34, Y * .34, 9) - .5), n=44)
    if free: paw(w[:2], w[2], .06); return
    c, s = math.cos(p['sp']), math.sin(p['sp']); Q = lambda *L: P(*[(w[0] + u * c - v * s, w[1] + u * s + v * c) for u, v in L])
    f.form(Q((-6, -5), (0, -6.6), (6, -5), (7, 1), (5, 6.4), (-2, 7), (-7, 4)), PINK, 5, .08)
    for u in (-3.4, .2, 3.8): f.stroke(Q((u, -4.6), (u + .4, 2)), PINK[1], .6)
    for u in (-4.8, -1.4, 2.2, 5.4): f.form(Q((u - 1.4, 2.6), (u + 1.4, 2.6), (u + .4, 8.4)), CLAW, 2, .12, line=PINK[0])
def ground(f, p):
    hl = p['hole']
    if p['sink'] or p['rot'] or hl: low = Y > GROUND + .6; f.solid &= ~low; f.lit &= ~low
    if hl:
        f.form([(CX - 46, GROUND + .5), (CX - 36, GROUND - 5 * hl), (CX - 20, GROUND - 7.4 * hl), (CX - 4, GROUND - 5 * hl), (CX + 14, GROUND - 5.6 * hl), (CX + 30, GROUND - 7.6 * hl), (CX + 44, GROUND - 4.6 * hl), (CX + 54, GROUND + .5)], EARTH, 5, .06, .3)
        for x, y, r in ((-32, -2, 2.4), (-9, -1.8, 1.9), (18, -2.6, 2.6), (38, -2, 2.2)): f.orb(CX + x, GROUND + y * hl, r, r * .8, EARTH, .2)
    for x, y, r in p['clods']: f.orb(CX + x, min(GROUND - r * .7, GROUND + y), r, r * .85, EARTH, .14)
    low = Y > GROUND + .6; f.solid &= ~low; f.lit &= ~low; f.p = p; return f
def idle(i):
    t, b, l, l2, l3 = sway(i); s = max(0., math.sin(tau * (t - .5) * 2)) if .5 < t < 1 else 0.     # once in every breath he lifts the star and smells who is there
    return figure(sq=1 + .014 * b, lean=-.8 * l, head=(-.5 * l2 - 1.6 * s, .5 * l2 - 1.4 * s, .03 * l2 + .10 * s), jaw=.15 + .25 * s, fh=(-33 - .8 * l2 - 1.5 * s, -31 - .9 * l2 - 2 * s, 1.9 + .12 * l3 - .2 * s), nh=(-7, -33 - .7 * l), sp=-.62 + .03 * l2, star=t * (1 if s == 0 else 1) * 3, flame=t * 2, eyes={6: .4, 7: .08, 8: .5}.get(i, .72 + .12 * s))
AT = steps(BASE, None, dict(x=3, lean=5, sq=.97, head=(2, 1, .06), brow=.5, fh=(-12, -34, .6), nh=(6, -32), sp=.10, star=.3, flame=.2), dict(x=8, lean=10, sq=.90, wide=1.03, head=(1, 3, -.04), brow=.8, eyes=.6, fh=(-2, -34, .5), nh=(14, -28), sp=.42, load=.4, star=.6, flame=.4, clods=((84, -10, 2.), (72, -18, 1.6))), dict(x=9, lean=13, sq=.98, wide=1., head=(-1, 1, -.10), jaw=.5, brow=1., eyes=.7, fh=(4, -44, .2), nh=(20, -48), sp=-.55, load=1., star=.9, flame=.6, clods=((90, -1, 2.), (78, -4, 1.6))),
    dict(x=-14, y=5, lean=-12, sq=1.06, head=(-1, 0, .10), jaw=1., eyes=.95, fh=(-34, -58, -2.6), nh=(-18, -54), sp=-2.55, over=1, f1=(-14, -4), f2=(20, -3), star=1.2, flame=.8, clods=()), dict(x=-30, y=0, lean=-20, sq=.84, wide=1.06, head=(-3, 4, -.10), jaw=.9, brow=1.1, eyes=.9, fh=(-38, -20, 2.6), nh=(-25, -28), sp=2.72, load=0., f1=(-14, 0), f2=(24, 0), star=1.5, flame=1., clods=((-90, -34, 4.), (-72, -74, 3.), (-112, -22, 3.4), (-56, -86, 2.4), (-116, -44, 2.4), (-98, -56, 2.))), dict(x=-29, lean=-17, sq=.88, head=(-3, 3, -.06), jaw=.5, star=1.8, flame=1.2, clods=((-104, -30, 4.), (-78, -66, 3.), (-124, -8, 3.4), (-50, -78, 2.4), (-128, -34, 2.4), (-112, -56, 2.))),
    dict(x=-18, lean=-9, sq=.95, wide=1.02, head=(-1, 1, 0.), jaw=.2, brow=.4, eyes=.7, fh=(-32, -34, 2.8), nh=(-19, -36), sp=-3.0, over=0, f1=(-10, 0), f2=(18, 0), star=2.1, flame=1.4, clods=((-116, -1, 4.), (-86, -10, 3.), (-60, -1, 2.4), (-128, -1, 2.4))), dict(x=-8, lean=-3, sq=1.01, wide=1., head=(0, 0, .03), fh=(-32, -36, 2.4), nh=(-12, -38), sp=-1.9, brow=0., f1=BASE['f1'], f2=BASE['f2'], star=2.4, flame=1.6, clods=((-88, -1, 3.), (-116, -1, 3.))), dict(x=-2, lean=0, sq=1., head=(0, 0, 0.), fh=(-33, -32, 2.), nh=(-8, -35), sp=-1.05, star=2.7, flame=1.8, clods=()))
def attack(i):
    f = idle(0) if i == 0 else figure(**AT[i])
    if i == 2: dust(f, CX + 74, GROUND - 1, 6, 12, .8, 3, EARTH[1:4])
    if i == 4: s, l = f.solid.copy(), f.lit.copy(); [sweep(f, CX - 26, GROUND - 48, 68 - 4 * k, 5.6, 3.8, 4., .8, LENS) for k in range(3)]; f.lit = np.where(s, l, f.lit)      # it passes behind him
    if i == 5: f.glow(blast(CX - 106, GROUND - 9, 19, 1., 4, .8) * (~f.solid), LENS); dust(f, CX - 100, GROUND - 4, 11, 30, 1.3, 3, EARTH[1:4], 1.1)
    if i == 6: dust(f, CX - 100, GROUND - 5, 11, 36, .9, 3, EARTH[1:4], 1.1)
    return f
OUT = dict(sp=None, stuck=(42., 1.5))
CT = steps(BASE, None, dict(lean=4, sq=.96, head=(1, 2, -.12), fh=(-29, -27, 1.6), nh=(8, -42), sp=-1.0, brow=.3, eyes=.8, star=.4, flame=.2), dict(lean=8, sq=.98, head=(2, 1, -.18), nh=(33, -52), sp=1.55, slide=-4, fh=(-29, -24, 1.7), jaw=.5, hole=.2, star=.8, flame=.4, clods=((56, -8, 1.8),)), dict(OUT, x=-4, rot=-.55, lean=0, sq=.96, sink=6, head=(-1, 2, -.25), fh=(-30, -18, 1.5), nh=(-10, -20, 1.9), over=1, hole=.8, brow=.7, star=1.2, flame=.6, clods=((-50, -20, 2.4), (-34, -44, 2.), (22, -30, 2.2), (-66, -8, 1.8))),
    dict(x=-2, rot=-2.3, sink=22, sq=1.04, head=(0, 0, .1), fh=(-30, -62, -1.9), nh=(0, -66, -1.5), helm=(14, -92, .5), hole=1., f1=(-15, 3), f2=(10, -3), star=1.6, flame=.8, clods=((-60, -30, 2.6), (-30, -60, 2.2), (36, -52, 2.2), (-76, -14, 2.), (-14, -74, 1.8))), dict(rot=-2.7, sink=46, helm=(32, -98, .25), f1=(-14, -2), f2=(12, 3), hole=1.2, flame=1., clods=((-74, -12, 2.6), (-40, -44, 2.2), (46, -30, 2.2), (-88, -1, 2.), (-18, -52, 1.8))), dict(only=1, helm=(41, -78, -.06), hole=1.3, flame=1.2, clods=((-78, -1, 2.6), (-50, -10, 2.2), (52, -4, 2.2), (-20, -20, 1.8), (18, -17, 1.6))), dict(helm=(41, -77, .06), hole=1.15, flame=1.4, clods=((-78, -1, 2.6), (-52, -1, 2.2), (-26, -14, 1.8), (26, -13, 1.6))),
    dict(only=0, over=0, x=0, rot=0., sink=56, sq=1., head=(0, 0, .06), fh=(-26, -60, -1.7), nh=(16, -58, -1.2), jaw=0., eyes=.9, brow=0., f1=BASE['f1'], f2=BASE['f2'], helm=(41, -77, 0.), hole=1.2, star=2., flame=1.6, clods=((-20, -26, 1.8), (18, -30, 1.8))), dict(sink=26, lean=5, head=(1, 0, .04), nh=(29, -61, -.1), over=1, fh=(-34, -34, 1.4), helm=None, hole=1., star=2.4, flame=1.8, clods=((-32, -10, 1.8), (26, -8, 1.8))), dict(sink=0, y=3, sq=1.03, lean=-1, over=0, stuck=None, sp=-.95, slide=0., nh=(-2, -38), fh=(-34, -34, 1.8), hole=.45, star=2.8, flame=2., clods=((-38, -1, 1.8), (30, -1, 1.8))), None)
def cast(i):
    if i in (0, 11): return idle(0)
    f = figure(**CT[i])
    if i in (3, 4, 5): dust(f, CX - 6, GROUND - 5, 10, 34, (.8, 1.1, .8)[i - 3], 2, EARTH[1:4]); f.air &= Y < GROUND
    return f
HT = steps(BASE, dict(x=6, lean=11, sq=.97, head=(4, -2, .34), jaw=1.1, eyes=1., brow=-1., fh=(-36, -56, -2.4), nh=(2, -36), sp=-.35, helm=(16, -92, .5), star=.5, flame=.3), dict(x=11, lean=15, sq=.94, head=(6, 0, .46), fh=(-32, -64, -2.1), nh=(6, -36), sp=-.2, helm=(26, -112, 1.), star=.9, flame=.5), dict(x=9, lean=8, sq=.95, head=(3, 1, .22), jaw=.7, eyes=.5, fh=(-34, -46, 2.8), helm=(18, -108, .5), star=1.3, flame=.7), dict(x=5, lean=2, sq=.97, head=(1, 2, .04), jaw=.3, eyes=.4, brow=.7, fh=(-33, -34, 2.2), nh=(-4, -33), sp=-.5, helm=(4, -90, .1), star=1.7, flame=.9), dict(x=3, lean=1, sq=.96, head=(0, 2, -.02), helm=None, eyes=.5, star=2.1, flame=1.1), dict(x=1, lean=0, sq=.99, head=(0, 1, 0.), brow=.3, eyes=.65, fh=(-33, -32, 1.9), nh=BASE['nh'], sp=-.6, star=2.5, flame=1.3), None)
def hurt(i): return idle(0) if i == 6 else figure(**HT[i])
RIP = dict(sp=None, stuck=(-52., 1.62))
DT = steps(BASE, dict(HT[0]), dict(HT[1]), dict(x=9, lean=9, sq=1., head=(3, 0, .2), jaw=.8, eyes=1., brow=-1., fh=(-34, -48, 3.), nh=(-8, -48), sp=1.6, slide=4, helm=(18, -106, .4), flame=.8), dict(RIP, x=8, lean=5, sq=.98, head=(1, 1, .0), jaw=.5, fh=(-38, -52, -3.), nh=(-14, -44, -2.8), slide=0., helm=(2, -102, 0.), flame=1.), dict(x=10, lean=4, sq=.95, wide=1.03, head=(2, 2, .1), eyes=.6, fh=(-30, -34, 2.4), nh=(-2, -30, 2.2), helm=(-26, -94, -.3), flame=1.2), dict(x=13, y=0, rot=.5, lean=6, head=(2, 0, .1), jaw=.8, eyes=.9, fh=(-28, -44, -2.4), nh=(6, -50, -1.8), helm=(-46, -86, -.2), flame=1.4), dict(x=18, y=6, rot=1.15, lean=0, sq=1., head=(1, 0, .1), fh=(-32, -46, -2.6), nh=(-6, -44, -2.4), f1=(-12, 3), f2=(12, 4), helm=(-52, -77, .1), flame=1.6, over=1), dict(x=20, y=9, rot=1.62, head=(0, 0, -.1), jaw=1., eyes=.5, fh=(-24, -32, 1.), nh=(-10, -28, 2.6), helm=(-52, -77, -.03), flame=1.8), dict(x=20, y=8, jaw=.6, eyes=.3, fh=(-24, -30, 1.1), flame=2.), dict(eyes=.12, y=8.5, flame=2.2), dict(eyes=0., jaw=.3, flame=-1))
def death(i):
    f = figure(**DT[min(i, len(DT) - 1)])
    if i in (7, 8): dust(f, CX + 24, GROUND - 1, 9, 34, 1. if i == 7 else .6, 4, EARTH[1:4])
    if i in (10, 11, 12): f.smoke([(CX - 62 + 2 * math.sin(k + i), GROUND - 92 - k * 5 - (i - 10) * 4, 2.6 - .5 * k, 1.) for k in range(4)])
    f.gone = {11: .10, 12: .27, 13: .47, 14: .68, 15: .90, 16: 9}.get(i, 0); return f
CLIPS = dict(idle=(idle, 24), attack=(attack, 10), cast=(cast, 12), hurt=(hurt, 7), death=(death, 17)); STRIKES = dict(attack=[5]); VOICE, LIGHT, BITS = 'walrus', LENS, EARTH
