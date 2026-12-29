"""Hombre de Musgo: he sat down for a while a hundred years ago. The hill, the tree and the bird came later."""
import kit; CANVAS = (330, 186, 190, 164); kit.canvas(*CANVAS)
from kit import *
MOSS = ramp('10211f', '1d4030', '37692f', '679a34', 'a6c84a', 'e4f090'); EARTH = ramp('23161f', '55383a', '886250', 'bb916c', 'e6c89e'); BARK = ramp('1e121a', '46302e', '745240', 'a47e58'); LEAF = ramp('0e3036', '1c6050', '3c9a5c', '8ad468'); BUD = ramp('5a1844', 'c84a80', 'ff9cb4', 'ffe6dc'); BIRD = ramp('12204e', '2c56b4', '5aa2ec', 'c8ecff'); BEAK = ramp('7a3410', 'f0a030', 'ffe08a'); EYE = ramp('3a4a08', '9cb020', 'eef060', 'fffee0')
PALETTE = MOSS + EARTH + BARK + LEAF + BUD + BIRD + BEAK
#  the hill sits on the floor (up: how far he has got off it). head: place and turn. e, h, ha, op: elbow, wrist, turn of the hand and how open it is, near and far arm; k, a: knee and ankle of each leg; bird: where it is and what it does (0 sits, 1 flies, -1 it is not there)
BASE = dict(x=0., y=0., lean=0., sq=1., wide=1., up=0., head=(-20., -57., 0.), jaw=.1, eyes=.36, e=(7., -29.), h=(-20., -36.), ha=1.9, op=.25, e2=(-10., -40.), h2=(-9., -38.), ha2=2.9, op2=.1, k=(-9., -31.), a=(-15., -7.), k2=(-20., -28.), a2=(-29., -7.), bird=(12., -78., 0.), tree=0., bloom=.35, grass=0., cover=0., peek=0.)
def figure(**kw):
    p = dict(BASE); p.update(kw); f = Fig(); at = bend(p['x'], p['y'], p['lean'], p['sq'], p['wide'], tall=80, dip=.05); P = lambda *L: [at(q) for q in L]; ox, oy = at((16, -40)); up = p['up']; xi = X.astype(int)
    def moss(m, v, lo=0., drop=4., row=8., seed=0, r=MOSS):       # it hangs: every mass gets a fringe, and grows in rows like thatch
        u = X - ox + seed * 5; d = drop * np.abs(((u * .19) % 1) - .5) * 2 * (.5 + .7 * noise(u * .13, u * 0, 5)); yi = np.clip((Y - d).astype(int), 0, H - 1); m2 = (m[yi, xi] | m) & (Y < GROUND + .4); v = np.where(m, v, v[yi, xi])
        q = ((Y - oy + 90 + 6 * np.abs((u * .13) % 1 - .5) + 5 * noise(u * .09, Y * .05, 3)) / row) % 1; f.part(m2, r, v + lo + .20 * (.5 - q) + .20 * (noise(u * .45, (Y - oy) * .45, 8) - .5)); return m2
    def tuft(*L):                                                  # blades of grass on the outline; d: where they point
        for x, y, d in L:
            q = at((x, y - up))
            for k in (-1, 0, 1): a = d + k * .42 + .16 * p['grass']; n = 6.4 - abs(k) * 1.4 + 3 * p['bloom'] * (k == 0); c, s_ = math.cos(a), math.sin(a); f.slab([(q[0] - 1.1 * s_ - 2 * c, q[1] + 1.1 * c - 2 * s_), (q[0] + 1.1 * s_ - 2 * c, q[1] - 1.1 * c - 2 * s_), (q[0] + c * n, q[1] + s_ * n)], MOSS, .78 - .16 * k)
    def flower(x, y, s, r=BUD):
        z = (1.4 + 1.6 * p['bloom']) * s; [f.orb(x + z * math.cos(a), y + z * math.sin(a) * .8, 1.7 * s, 1.5 * s, r, .1) for a in (.3, 1.6, 2.9, 4.1, 5.3)]; f.orb(x, y, 1.3, 1.2, BEAK, .3)
    def limb(pts, wid, lo, seed): m, v, _, _ = tube(pts, wid, 40); return moss(m, v, lo, 3.4, 7., seed)
    def hand(q, a, op, lo):                                        # four fat fingers and a thumb, of earth
        K = lambda *L: [(q[0] + u * math.cos(a) - v * math.sin(a), q[1] + u * math.sin(a) + v * math.cos(a)) for u, v in L]; c = 1 - op
        f.limb(K((2, -5), (6, -9 - 2 * op), (10 - 2 * c, -10 - 4 * op)), (3., 2.8, 2.2), EARTH, lo - .06, n=16)
        f.form(K((-3, -5), (4, -7), (10, -6), (11, 0), (10, 6), (4, 6.6), (-3, 5)), EARTH, 5, lo)
        for k in range(4): z = -5 + k * 3.5; f.limb(K((8, z), (13, z * (1 + .35 * op) - 1.5 * c), (17 + 2.4 * op - 4 * c - (k in (0, 3)) * 1.4, z * (1 + .8 * op) + 4 * c)), (2.5, 2.4, 1.8), EARTH, lo + .08, n=16)
    def leg(hip, kn, an, lo, seed):
        x, y = at(an); g = min(GROUND, y + 7); f.form([(x - 15, g - 1), (x - 14, g - 6), (x - 5, g - 9), (x + 6, g - 8), (x + 9, g - 1), (x, g + .4)], EARTH, 4, lo + .02)
        for k in range(4): f.orb(x - 15 + k * 3.6, g - 2.4 - .4 * k, 2.5, 2.5 - .2 * k, EARTH, lo + .1); f.flat((np.abs(X - x + 16 - k * 3.6) < .9) & (np.abs(Y - g + 3.4 + .4 * k) < .6), EARTH[4])
        limb([at(hip), at(kn), (x + 1, g - 9)], (14, 10.5, 7.4), lo, seed)
    # the little tree that took him for a hill
    t = p['tree']; T = lambda *L: P(*[(q[0] + t * max(0, -q[1] - 70) * .1, q[1] - up * .8) for q in L]); f.limb(T((30, -66), (31, -76), (28, -84), (31, -92)), (3.2, 2.4, 2., 1.2), BARK, .0, n=30); f.limb(T((29, -82), (34, -87), (38, -92)), (1.5, 1.2, .8), BARK, .05, n=20)
    for x, y, r, lo in ((38, -95, 7, -.14), (24, -95, 6.6, -.02), (31, -101, 8.4, .06), (29, -92, 5, -.1)): q = T((x, y))[0]; f.orb(q[0], q[1], r, r * .84, LEAF, lo, tex=.5, seed=int(x))
    limb(P((4, -56 - up), p['e2'], p['h2']), (9, 8.4, 6.4), -.22, 3); hand(at(p['h2']), p['ha2'], p['op2'], -.14)
    leg((14, -16 - up), p['k2'], p['a2'], -.2, 2)
    # the hill
    m = ring(P((-12, -1 - up), (-17, -20 - up), (-14, -42 - up), (-8, -60 - up), (3, -73 - up), (17, -79 - up), (31, -74 - up), (39, -63 - up), (47, -55 - up), (50, -40 - up), (56, -28 - up), (55, -14 - up), (60, -1 - up * .8), (24, 1 - up))); B = moss(m, relief(m, 22) - .16 * np.clip((Y - oy + 30) / 70, 0, 1), -.05, 5., 9., 1); tuft((-7, -62, -2.3), (3, -73, -2.), (22, -78, -1.5), (36, -68, -1.), (47, -54, -.8), (52, -38, -.5), (56, -26, -.6), (58, -8, -.6))
    for x, y, r in ((40, -34, 5), (32, -16, 4), (18, -64, 4)):      # stones he has swallowed
        q = at((x, y - up)); f.orb(q[0], q[1], r, r * .72, EARTH, -.08, tex=.4, seed=x); f.stroke([(q[0] - r, q[1] - 1), (q[0], q[1] - r * .75), (q[0] + r, q[1] - 1)], MOSS[4], .9)
    leg((26, -15 - up), p['k'], p['a'], .04, 5)
    limb(P((8, -56 - up), (12, -44 - up * .8), p['e'], p['h']), (11.5, 11, 9.4, 7), .06, 7); hand(at(p['h']), p['ha'], p['op'], .05)
    # head: earth inside a hood of moss
    hx_, hy_, r = p['head']; hd = about((hx_, hy_), r); K = lambda *L: P(*[hd((hx_ + q[0] * 1.14, hy_ + q[1] * 1.1) + tuple(q[2:])) for q in L]); j = p['jaw'] * 7
    m = ring(K((-13, 4), (-12, 12 + j), (-7, 20 + j), (0, 22 + j), (7, 18 + j * .6), (14, 8), (16, -4), (10, -14), (0, -17), (-9, -13))); moss(m, relief(m, 8), -.06, 5., 7., 4)          # hood and beard
    h = f.form(K((-13, 6), (-14, -3), (-8, -11), (2, -11), (9, -6), (9, 6), (2, 11 + j * .5), (-8, 11 + j * .5)), EARTH, 6, .02, .2)
    if j > 1.6: f.flat(ring(K((-10, 9), (-3, 8.4), (4, 9.4), (2, 11 + j), (-8, 11 + j))), EARTH[0]); f.teeth(K((-6, 11 + j))[0], K((0, 11 + j))[0], 2, -3.6, EARTH, .95)
    else: f.stroke(K((-10, 10), (-4, 9), (3, 10.4)), EARTH[0], .9)
    for e, w, s in ((-10.4, 3.1, .25), (1.6, 4.3, -.25)):
        q = K((e, -3.4))[0]; f.flat((np.hypot((X - q[0]) / (w + 1.2), (Y - q[1]) / 3.6) < 1) & h, EARTH[0])
        if p['eyes'] > .12: f.eye(q[0], q[1] + 1 - p['eyes'], w, 3.2, EYE, p['eyes'], s, EARTH[0], look=(-.8, .4), cut=h)
        L = K((e - w - .2, -3.4 - 1.6 * p['eyes']), (e, -3.8 - 3 * p['eyes']), (e + w + .2, -3.2 - 1.6 * p['eyes'])); f.stroke(L, EARTH[3], 1.2); f.stroke([(x, y + 1.2) for x, y in L], EARTH[1], .5)          # heavy lids
    f.form(K((-6.4, -4), (-3.4, 2), (-3, 6), (-7, 9), (-14, 9.6), (-19, 6.6), (-17.6, 1), (-10, -4)), EARTH, 5, .12, .15); q = K((-15, 7.4))[0]; f.flat(np.hypot((X - q[0]) / 1.4, Y - q[1]) < .9, EARTH[1])
    m = ring(K((-14, -4), (-16, -10), (-9, -17), (1, -20), (12, -16), (17, -4), (15, 9), (10, 7), (9.4, -4), (5, -9), (-3, -10.6), (-9, -9.4))); moss(m, relief(m, 5), .10, 5., 6., 6)
    # what grows on him
    for x, y, s in ((-6, -20, 1.), (4, -19.4, .8)): q = K((x, y))[0]; flower(q[0], q[1], s)
    for x, y, s in ((43, -58, 1.), (48, -50, .75)): q = at((x, y - up)); f.limb([(q[0], q[1] + 4), (q[0] + .6, q[1] - 2 * s)], (1.7 * s, 1.4 * s), EARTH, .2, n=8); f.form([(q[0] - 5 * s, q[1] - 1), (q[0] - 3 * s, q[1] - 5.4 * s), (q[0] + 2 * s, q[1] - 6 * s), (q[0] + 6 * s, q[1] - 1.4), (q[0] + .6, q[1] - .2)], BUD, 3, .02); f.flat(np.hypot(X - q[0] - .4, Y - q[1] + 3.6 * s) < .9, BUD[3])
    c = p['cover']
    if c > .05:                                                    # he goes back to being a hill
        m = ring(P((-37, 0), (-40, -16 * c), (-38, -40 * c), (-30, -60 * c), (-15, -73 * c), (3, -72 * c), (17, -58 * c), (28, -30 * c), (36, 0))); moss(m, relief(m, 18) - .14 * np.clip((Y - oy + 30) / 70, 0, 1), .02, 5., 9., 9)
        for x, y, s in ((-30, -31, 1.1), (-13, -61, 1.2), (-8, -26, 1.), (6, -48, 1.1), (17, -22, .9), (-24, -12, .9)): q = at((x, y * c)); flower(q[0], q[1], s * (.4 + .6 * p['bloom']), BUD if x % 4 else BIRD)
        if p['peek'] > .1: q = at((-27, -47 * c)); f.flat(np.hypot((X - q[0]) / 6.4, (Y - q[1]) / 4.2) < 1, MOSS[0]); f.eye(q[0], q[1], 5., 3.6, EYE, p['peek'], -.2, MOSS[0], look=(-1, .3))
    if p['bird'][2] >= 0:
        fly = p['bird'][2]; q = at((p['bird'][0], p['bird'][1] - up)) if fly < .5 else (CX + p['bird'][0], GROUND + p['bird'][1]); x, y = q[0], q[1]
        f.slab([(x + 3, y - 3), (x + 9, y - 5), (x + 9.6, y - 3), (x + 3, y - .4)], BIRD, .3); f.orb(x, y - 3.4, 5, 3.9, BIRD, .02, rot=.25); f.orb(x - 4, y - 7, 3.2, 3., BIRD, .12); f.slab([(x - 6.4, y - 7.6), (x - 10, y - 6.4), (x - 6.4, y - 5.4)], BEAK, .6); f.flat((np.abs(X - x + 4.8) < .7) & (np.abs(Y - y + 7.4) < .7), MOSS[0]); f.form([(x - 3.4, y - 2), (x - 1, y), (x + 3, y - .6), (x + 1, y - 2.6)], BIRD, 2, .4)
        if fly > .5: w = -1 if int(fly * 10) % 2 else 1; f.form([(x - 1, y - 5), (x + 3, y - 4), (x + 8, y - 5 - 9 * w, 1), (x + 2, y - 5 - 8 * w)], BIRD, 2, .15)
        else: f.form([(x - 1, y - 5), (x + 4, y - 5), (x + 7, y - 2.4, 1), (x + 1, y - 2)], BIRD, 2, -.1)
    f.p = p; return f
def idle(i):
    t, b, l, l2, l3 = sway(i); nod = {8: .1, 9: .25, 10: .45, 11: .65, 12: .85, 13: 1., 14: 1.05, 15: 1.08, 16: 1.1, 17: -.35, 18: -.2, 19: -.08}.get(i, 0)          # he nods off, and his own chin wakes him
    return figure(sq=1 + .016 * b, wide=1 - .006 * b, lean=.6 * l, head=(-20 - 1.4 * nod + .4 * l2, -57 + 3.6 * nod - .5 * b, -.10 * nod), eyes=max(.05, .36 - .34 * nod) if nod >= 0 else .36 - .9 * nod, jaw=.1 + (.35 + .1 * b) * max(0, nod), h=(-20, -36 + .5 * l2), tree=1.1 * l2 + (2.4 if i == 17 else 0), grass=1.2 * l3, bloom=.35 + .12 * b,
        bird=(12 - (4 if 5 <= i <= 19 else {4: 2, 20: 2}.get(i, 0)), -78.4 - {4: 4, 17: 5, 18: 2, 20: 4}.get(i, 0) + (.8 if i in (2, 7, 13, 22) else 0), 0.))
STAND = dict(k=(20., -20.), a=(24., -7.), k2=(-3., -20.), a2=(-6., -7.))
AT = steps(BASE, None, dict(lean=5, head=(-18, -59, .08), eyes=.8, jaw=.1, h=(-19, -33), tree=2, bird=(6, -84, .6), bloom=.3), dict(STAND, up=9, x=3, lean=9, head=(-15, -68, .16), eyes=1., jaw=.5, e=(-6, -46), h=(-24, -56), ha=3.6, op=.7, e2=(-18, -56), h2=(-34, -66), ha2=3.9, op2=.7, tree=5, grass=2, bird=(-14, -122, .7)), dict(up=17, x=7, lean=16, sq=1.04, head=(-11, -80, .28), eyes=1.1, jaw=1.1, e=(12, -80), h=(2, -102), ha=4.5, op=1., e2=(-20, -78), h2=(-32, -98), ha2=4.4, op2=1., tree=8, bird=(-40, -134, .6)),
    dict(up=15, x=-18, lean=-10, sq=1., head=(-24, -74, -.1), jaw=1., e=(-14, -54), h=(-42, -62), ha=3.5, op=1., e2=(-26, -72), h2=(-52, -86), ha2=3.5, op2=1., tree=-6, grass=-3, bird=(-70, -128, .7), k=(14, -20), a=(26, -7), k2=(-14, -20), a2=(-20, -7)), dict(up=4, x=-34, lean=-24, sq=.90, wide=1.04, head=(-30, -56, -.16), jaw=.7, eyes=.9, e=(-22, -30), h=(-48, -26), ha=2.7, op=.35, e2=(-34, -52), h2=(-54, -50), ha2=2.5, op2=.35, tree=-10, grass=-4, bird=(-96, -112, .6), k=(12, -16), a=(34, -7), k2=(-10, -18), a2=(-8, -7)), dict(sq=.92, lean=-22, h=(-45, -24), h2=(-51, -44), jaw=.3, eyes=.5, tree=-3, grass=1, bird=(-86, -106, .7)),
    dict(up=8, x=-20, lean=-8, sq=.97, wide=1.01, head=(-23, -62, -.06), jaw=.2, eyes=.4, e=(-8, -36), h=(-32, -40), ha=2.6, op=.3, e2=(-22, -50), h2=(-36, -52), ha2=2.8, op2=.2, tree=3, bird=(-58, -112, .6), k=(14, -20), a=(22, -7), k2=(-10, -20), a2=(-14, -7)), dict(up=3, x=-8, lean=-1, sq=.99, wide=1., head=(-21, -59, 0.), jaw=.1, e=(3, -32), h=(-23, -38), ha=2.1, e2=(-12, -42), h2=(-14, -40), k=(-6, -30), a=(-10, -7), k2=(-18, -28), a2=(-25, -7), tree=1, bird=(-14, -104, .7), grass=0), dict(up=0, x=-1, sq=.985, head=(-20, -56, -.02), eyes=.3, e=BASE['e'], h=(-20, -35.4), ha=1.9, op=.25, e2=BASE['e2'], h2=BASE['h2'], k=BASE['k'], a=BASE['a'], k2=BASE['k2'], a2=BASE['a2'], tree=-.6, bird=(10, -92, .6)))
def attack(i):
    f = idle(0) if i == 0 else figure(**AT[i])
    if i == 2: dust(f, CX + 30, GROUND - 2, 6, 22, .7, 2, MOSS[:4])
    if i in (4, 5): [sweep(f, CX - 76, GROUND - 56 + 7 * k, 44 - 3 * k, 4.9 if i == 4 else 4.1, 3.4 if i == 4 else 2.5, 3.2, 1. if i == 4 else .7, EYE) for k in range(3)]
    if i == 5: f.glow(blast(CX - 104, GROUND - 30, 17, 1., 3) * (~f.solid), EYE); dust(f, CX - 60, GROUND - 1, 10, 44, 1.1, 3, MOSS[:4]); sparks(f, [(CX - 104 + 26 * math.cos(k * 1.3 + 2), GROUND - 34 + 22 * math.sin(k * 1.3 + 2), 1.2) for k in range(6)], BUD)
    if i == 6: f.glow(blast(CX - 108, GROUND - 32, 17, .36, 4) * (~f.solid), EYE); dust(f, CX - 60, GROUND - 2, 9, 48, .6, 3, MOSS[:4])
    return f
CT = steps(BASE, None, dict(lean=2, sq=.97, head=(-18, -54, -.12), eyes=.25, h=(-18, -33), tree=-1), dict(lean=0, sq=.93, wide=1.02, head=(-15, -49, -.3), eyes=.12, h=(-14, -29), e=(6, -27), e2=(-8, -34), h2=(-6, -30), k=(-8, -34), bird=(12, -80, 0.), cover=.25, bloom=.2), dict(sq=.90, wide=1.03, head=(-13, -46, -.42), eyes=0., cover=.62, tree=1), dict(sq=.94, cover=1.06, bloom=.6, tree=2.4, grass=2, bird=(12, -86, .6)), dict(sq=.96, cover=1.02, bloom=1.3, tree=1, bird=(12, -79, 0.), grass=-1), dict(sq=.95, cover=1., bloom=1.5, peek=.5, tree=0, grass=0), dict(sq=.945, bloom=1.4, peek=.8, grass=1), dict(sq=.95, bloom=1.1, peek=.1, tree=.6, grass=.5), dict(sq=.95, cover=.55, bloom=.8, peek=0., head=(-16, -50, -.25), eyes=.15), dict(sq=.985, wide=1.01, cover=.18, bloom=.5, head=(-19, -55, -.06), eyes=.3, h=(-19, -35), e=BASE['e'], e2=BASE['e2'], h2=BASE['h2'], k=BASE['k'], tree=0, grass=0), None)
def cast(i):
    if i in (0, 11): return idle(0)
    f = figure(**CT[i]); f_ = ~f.solid
    if 4 <= i <= 8:
        q = (0, 0, 0, 0, .30, .40, .32, .24, .14)[i]; e = np.hypot((X - CX - 8) / (66 + 3 * (i - 4)), (Y - GROUND + 26) / (62 + 3 * (i - 4))) + .10 * (noise(X * .09, Y * .09 + i * .4, 5) - .5); f.glow(np.where(f_ & (Y < GROUND), np.clip(1.06 - e, 0, .5) * 2 * q, 0), EYE)
        sparks(f, [(CX + 8 + (52 + 5 * (k % 3)) * math.cos(k * .74 + 3.0), GROUND - 34 - 5 * (i - 4) - 38 * abs(math.sin(k * .74 + 3.0)) + 3 * math.sin(k * 3 + i), 1.2 if (k + i) % 2 else .8) for k in range(9)], EYE if i % 2 else BUD)
    return f
HT = steps(BASE, dict(x=8, lean=15, sq=.98, head=(-13, -62, .42), jaw=1., eyes=1.1, e=(0, -44), h=(-24, -58), ha=3.9, op=1., e2=(-16, -56), h2=(-30, -70), ha2=4.1, op2=1., tree=8, grass=4, bird=(2, -100, .6)), dict(x=14, lean=20, sq=.95, head=(-9, -62, .6), eyes=.2, h=(-20, -66), h2=(-24, -78), tree=12, grass=5, bird=(-12, -116, .7)), dict(x=11, lean=8, sq=.97, head=(-17, -58, .15), jaw=.5, eyes=.9, e=(4, -36), h=(-22, -46), ha=3., op=.6, e2=(-12, -46), h2=(-24, -52), ha2=3.2, tree=-5, grass=-2, bird=(-26, -118, .6)), dict(x=6, lean=1, sq=.98, head=(-20, -56, -.02), jaw=.15, eyes=.75, e=BASE['e'], h=(-21, -39), ha=2.2, op=.3, e2=BASE['e2'], h2=BASE['h2'], tree=-3, bird=(-18, -106, .7)), dict(x=3, lean=0, eyes=.5, h=(-20, -36), ha=1.9, op=.25, tree=2, grass=1, bird=(-4, -98, .6)), dict(x=1, sq=.99, eyes=.4, jaw=.1, tree=.6, grass=0, bird=(9, -90, .7)), None)
def hurt(i): return idle(0) if i == 6 else figure(**HT[i])
DT = steps(BASE, dict(HT[0]), dict(HT[1]), dict(x=9, lean=4, sq=1.02, up=5, head=(-15, -66, .22), jaw=.6, eyes=1.1, e=(-2, -50), h=(-22, -68), ha=4.2, op=.9, e2=(-18, -64), h2=(-28, -82), ha2=4.3, op2=.9, k=(4, -24), a=(6, -7), k2=(-14, -22), a2=(-18, -7), tree=3, grass=0, bird=(-30, -122, .6)), dict(x=7, up=8, sq=1.05, lean=5, head=(-13, -74, .4), jaw=1.5, eyes=.12, h=(-14, -88), ha=4.6, e=(4, -62), e2=(-16, -76), h2=(-22, -98), ha2=4.7, bird=(-44, -118, .7)), dict(up=8, sq=1.06, jaw=1.7, bird=(-52, -108, .6)), dict(x=5, up=3, sq=.99, lean=0, head=(-18, -62, .05), jaw=.7, eyes=.3, e=(2, -40), h=(-22, -46), ha=3., op=.5, e2=(-14, -48), h2=(-22, -52), ha2=3.1, tree=-2, bird=(-48, -96, .7)), dict(x=3, up=0, sq=.88, wide=1.04, lean=-4, head=(-20, -54, -.14), jaw=.35, eyes=.2, e=BASE['e'], h=(-20, -34), ha=2., op=.2, e2=BASE['e2'], h2=BASE['h2'], k=BASE['k'], a=BASE['a'], k2=BASE['k2'], a2=BASE['a2'], bird=(-36, -90, .6), cover=.15),
    dict(x=2, sq=.76, wide=1.10, lean=-6, head=(-18, -50, -.3), jaw=.2, eyes=.08, cover=.5, bloom=.3, bird=(-18, -84, .7), tree=1), dict(x=1, sq=.66, wide=1.15, cover=.85, bloom=.7, eyes=0., bird=(-2, -72, .6), tree=0), dict(x=0, sq=.60, wide=1.18, cover=1.05, bloom=1.1, bird=(8, -80, 0.)), dict(sq=.58, wide=1.19, cover=1.02, bloom=1.4, bird=(8, -79, 0.)), dict(sq=.575, bloom=1.5))
def death(i):
    f = figure(**DT[min(i, len(DT) - 1)])
    if i in (6, 7): dust(f, CX, GROUND - 1, 9, 50, .8 if i == 6 else .5, 4, MOSS[:4])
    if i >= 9: sparks(f, [(CX + 4 + 13 * (k - 3), GROUND - 48 - 6 * (i - 9) - 9 * (k * 3 % 4) + 2 * math.sin(k + i), 1.1 if (k + i) % 2 else .7) for k in range(7)], EYE)
    f.gone = {11: .10, 12: .27, 13: .47, 14: .68, 15: .90, 16: 9}.get(i, 0); return f
CLIPS = dict(idle=(idle, 24), attack=(attack, 10), cast=(cast, 12), hurt=(hurt, 7), death=(death, 17)); STRIKES = dict(attack=[5]); VOICE, LIGHT, BITS = 'troll', EYE, MOSS
