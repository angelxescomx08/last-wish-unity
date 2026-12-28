"""Candelabro Andante: three flames, and it uses them all. The wax has been running for so long that it is part of the metal."""
import kit; CANVAS = (248, 150, 150, 132); kit.canvas(*CANVAS)
from kit import *
BRASS = ramp('1e1016', '5a2e18', 'a4661e', 'dca23a', 'f8dc80', 'fffbdc'); WAX = ramp('5a3a52', 'a87c74', 'dcbc94', 'f8e8c0', 'fffdf0'); WICK = ramp('140c14', '3a2a30'); SOCK = ramp('0c0810', '241420'); ROSY = ramp('4a1018', 'a03428', 'e07a3c')
PALETTE = BRASS + WAX + WICK + SOCK + ROSY
#  lean: how it bends from its feet; a1, a2: where the cup of each arm is (from the head); f1..f3: its three claws; fl: the size of the flames (left, middle, right); wind: where they lie
BASE = dict(x=0., y=0., lean=0., sq=1., head=(0., 0., 0.), a1=(-27., -13.), a2=(27., -13.), t1=0., t2=0., f1=(-20., 0.), f2=(2., 0.), f3=(21., 0.), fl=(1., 1., 1.), wind=0., t=0., jaw=.1, eyes=.8, brow=0., drip=0., melt=0.)
def figure(**kw):
    p = dict(BASE); p.update(kw); f = Fig(); at = bend(p['x'], p['y'], p['lean'], p['sq'], tall=70); P = lambda *L: [at(q) for q in L]; fl = bend(p['x'], p['y']); hd = about((0, -50), p['head'][2], p['head'][:2]); Q = lambda *L: P(*[hd(q) for q in L]); me = p['melt']
    # three clawed legs that come out of one knot, like those of a table
    k0 = P((0, -19))[0]
    for d, u, lo in ((p['f2'], 0, -.16), (p['f3'], 1, -.06), (p['f1'], -1, .05)):
        b = fl((d[0], d[1])); b = (b[0], min(GROUND - 2.4, b[1] - 2.4)); s = 1 if d[0] > 4 else -1 if d[0] < -4 else 0; f.limb([(k0[0] + u * 4, k0[1]), (k0[0] + (b[0] - k0[0]) * .52 + s * 2, k0[1] - 3.4 + (b[1] - k0[1]) * .06), (k0[0] + (b[0] - k0[0]) * .84 + s * 2.6, k0[1] + (b[1] - k0[1]) * .36), (k0[0] + (b[0] - k0[0]) * .80, k0[1] + (b[1] - k0[1]) * .76), b], (3.4, 4.4, 3.6, 2., 2.6), BRASS, lo, n=44)
        for k in (-1, 0, 1): f.orb(b[0] - 2 + k * 2.6 - (1 if s <= 0 else -2), b[1] + 1.1, 2.1, 1.7, BRASS, lo + .1)
    # the column: turned metal, all of one piece
    f.form(P((-4, -15), (-8.4, -19), (-7, -24), (-3, -26), (-2.8, -30), (-6.6, -33.4), (-5, -37), (-3, -39), (-4, -44), (4, -44), (3, -39), (5, -37), (6.6, -33.4), (2.8, -30), (3, -26), (7, -24), (8.4, -19), (4, -15), (0, -13)), BRASS, 5, .03)
    for y, w in ((-25.6, 3.), (-31, 3.2), (-39, 3.2)): f.stroke(P((-w, y), (0, y + .9), (w, y)), BRASS[1], .7)
    f.stroke(P((-3.4, -17), (-4, -21)), BRASS[5], .7)
    # its two arms, a scroll each, that carry a cup
    C = []
    for (ax, ay), sg, tl, lo in ((p['a2'], 1, p['t2'], -.10), (p['a1'], -1, p['t1'], .05)):
        e = P((ax, -50 + ay))[0]; r = P((sg * 5, -41))[0]; m1 = P((sg * 15 + (ax - sg * 27) * .4, -33 + (ay + 13) * .25))[0]; m2 = (e[0] * .82 + m1[0] * .18 + sg * 5, (e[1] + 7 + m1[1]) / 2); f.limb([r, m1, m2, (e[0], e[1] + 5)], (3., 2.1, 1.9, 1.6), BRASS, lo, n=50); q = curve([r, m1, m2, (e[0], e[1] + 5)], .64); f.orb(q[0], q[1], 3.2, 2.7, BRASS, lo + .06); z = curve([r, m1, m2, (e[0], e[1] + 5)], .36); f.limb([z, (z[0] - sg * 3, z[1] + 5), (z[0] - sg * 8, z[1] + 4), (z[0] - sg * 7, z[1])], (1.5, 1.2, 1.), BRASS, lo + .05, n=24); C.append((e, tl + p['lean'] * .012, lo))
    def candle(e, r, h, w, lo, size, k):
        c, s = math.cos(r), math.sin(r); K = lambda u, v: (e[0] + u * c - v * s, e[1] + u * s + v * c); h *= 1 - .55 * me
        f.form([K(-w - 2.6, 2), K(-w - 3.4, -1.4), K(0, .2), K(w + 3.4, -1.4), K(w + 2.6, 2), K(0, 6)], BRASS, 3, lo + .08); f.form([K(-w, 0), K(-w + .2, -h + 1), K(-w * .3, -h - .6), K(w * .5, -h + .8), K(w, -h - .4), K(w, 0), K(0, 1.4)], WAX, 4, lo + .10)
        for u, a, b in ((-w + .6, .2, .75), (w * .35, .1, .5), (-w * .3, .1, .35)): q0, q1 = K(u, -h * (1 - a)), K(u, -h * (1 - b) + 3 * p['drip'] * (u < 0)); f.limb([q0, q1], (1., 1.4), WAX, lo + .18, n=12, line=WAX[1])
        for u, n in ((-w - 2, 5.5), (w + 1.4, 3.6)): q0, q1 = K(u, 0), K(u, n + 1.5 * p['drip'] + 5 * me); f.limb([q0, (q1[0], q1[1])], (1.4, .7), WAX, lo + .12, n=12, line=WAX[1])          # what hangs from the saucer
        q = K(0, -h); f.stroke([q, K(.4, -h - 3)], WICK[1], .7, np.ones((H, W), bool), 10); q = K(.3, -h - 2.2)
        if size > .08: f.glow(tongue(q[0], q[1] + 1, 15 * size, 4.2 * min(1.2, size ** .6), 2 * math.sin(tau * p['t'] * 2 + k * 2) + p['wind'], p['t'] * 3 + k * .3), FIRE)
        elif size >= 0: f.smoke([(q[0] + 1.4 * math.sin(j * 1.7 + p['t'] * 9), q[1] - 3 - 4.4 * j, 2.4 - .4 * j, .9) for j in range(4)], seed=k)
        return q
    candle(C[0][0], C[0][1], 15, 3.4, C[0][2], p['fl'][2], 2)
    # the head: the big cup of the middle, with a face nobody asked for
    h = f.form(Q((-15, -60), (-16.4, -53), (-13.4, -45), (-6, -40.4), (6, -40.4), (13.4, -45), (16.4, -53), (15, -60), (0, -62)), BRASS, 7, .04)
    j = p['jaw'] * 3.4; b = p['brow'] * 1.5
    for e, w, sl in ((-6.8, 4.2, .4), (5.4, 4.4, -.4)): q = Q((e, -52.8))[0]; f.flat(np.hypot((X - q[0]) / (w + 1.6), (Y - q[1]) / 5.) < 1, SOCK[0]); f.eye(q[0], q[1], w, 3.8, FIRE, p['eyes'], sl * (1 + .7 * p['brow']) + .5 * p['head'][2], SOCK[0], look=(-.9, .3)); k = 1 if e < 0 else -1; f.stroke(Q((e - 6 * k, -58.4), (e, -57 + b * .5), (e + 5.4 * k, -53 + b)), BRASS[5], 1.2)
    f.flat(ring(Q((-8.6, -47.2), (0, -47.6 - j * .2), (8, -47.4), (4.6, -43.4 + j), (-5.4, -43.4 + j))), SOCK[0]); f.teeth(Q((-7, -47.4))[0], Q((6.8, -47.6))[0], 5, 2.2 + .3 * j, WAX, .9); f.stroke(Q((-1.8, -50), (-2.4, -48.6), (0, -48.6)), BRASS[1], .7)
    f.form(Q((-19, -60), (-17.6, -64), (0, -62.4), (17.6, -64), (19, -60), (10, -59.4), (-10, -59.4)), BRASS, 3, .12)
    for u, n in ((-16, 9), (-12.6, 4), (-1.6, 3), (12, 3.4), (16, 11)): q0, q1 = Q((u, -60.6))[0], Q((u, -60.6 + n + 1.6 * p['drip'] + 4 * me))[0]; f.limb([q0, q1], (1.8, 1.), WAX, .14, n=14, line=WAX[1])
    top = Q((0, -62.6))[0]; candle(top, p['head'][2] + p['lean'] * .012, 19, 4.8, .04, p['fl'][1], 1); candle(C[1][0], C[1][1], 15, 3.4, C[1][2], p['fl'][0], 0)
    if me > .1:                                                    # the puddle
        f.form([(CX + p['x'] - 30 * me - 8, GROUND + .5), (CX + p['x'] - 18, GROUND - 3.4 * me), (CX + p['x'], GROUND - 4.6 * me), (CX + p['x'] + 20, GROUND - 3 * me), (CX + p['x'] + 32 * me + 8, GROUND + .5)], WAX, 3, .06)
    f.p = p; return f
def idle(i):
    t, b, l, l2, l3 = sway(i); st = lambda k: -2.6 * max(0, math.sin(tau * (2 * t + k)))      # it drums on the floor with its claws
    return figure(lean=1.6 * l, sq=1 + .008 * b, head=(.5 * l2, 0, .03 * l2), a1=(-27 + .5 * l2, -13 - 1.6 * l3), a2=(27 + .5 * l2, -13 + 1.6 * l3), t1=.05 * l3, t2=.05 * l3, f1=(-20, st(0) * (t < .5)), f3=(21, st(.5) * (t >= .5)), wind=-.8 * l2, t=t, drip=(t * 1.0) % 1, eyes={6: .4, 7: .1, 8: .5}.get(i, .8))
AT = steps(BASE, None, dict(lean=6, sq=.96, a1=(-23, -9), a2=(28, -9), head=(1, 1, .06), brow=.5, wind=-2, t=.1, fl=(.8, .8, .8)), dict(lean=13, sq=.93, a1=(-14, -18), a2=(32, -16), t1=.25, t2=.2, head=(2, 1, .14), brow=1., wind=-4, fl=(.6, .6, .6), f1=(-18, -3), eyes=.6, t=.2), dict(lean=17, sq=1.02, a1=(-8, -28), a2=(34, -24), t1=.45, t2=.35, head=(2, 0, .18), fl=(1.3, 1.3, 1.3), f1=(-16, -8), eyes=1., t=.3), dict(x=-8, lean=-15, sq=1.0, a1=(-37, -12), a2=(16, -24), t1=-1., t2=-.7, head=(-3, 0, -.22), jaw=1.2, fl=(1.7, 1.7, 1.7), wind=9, f1=(-28, 0), f3=(24, 0), eyes=1.2, t=.4), dict(x=-11, lean=-20, sq=.95, a1=(-40, 0), a2=(8, -20), t1=-1.4, t2=-1.1, head=(-4, 2, -.32), fl=(.5, .5, .5), wind=6, t=.5), dict(lean=-17, a1=(-38, -3), a2=(10, -19), t1=-1.2, t2=-.9, fl=(.35, .35, .35), wind=2, jaw=.6, t=.6), dict(x=-7, lean=-6, sq=.98, a1=(-30, -8), a2=(22, -10), t1=-.4, t2=-.3, head=(-1, 1, -.08), fl=(.55, .55, .55), wind=-3, jaw=.1, brow=.4, f1=(-23, 0), t=.7), dict(x=-3, lean=2, sq=1.01, a1=(-26, -15), a2=(28, -15), t1=.1, t2=.1, head=(0, 0, .03), fl=(.8, .8, .8), wind=-1, f1=(-20, -2), f3=(21, 0), eyes=.8, brow=.1, t=.8), dict(x=0, lean=1, sq=1., a1=(-27, -13), a2=(27, -13), t1=0., t2=0., fl=(.95, .95, .95), wind=0., f1=(-20, 0), brow=0., t=.9))
def attack(i):
    f = idle(0) if i == 0 else figure(**AT[i])
    for n, (x0, y0) in enumerate(((-50, -40), (-34, -74), (-6, -70))):          # one burn for every flame
        k = {4: .30, 5: .72, 6: 1.}.get(i, -1) - .10 * n
        if k > 0 and i < 6: x, y = CX + x0 + (-92 - x0) * k, GROUND + y0 + (-30 - 14 * n + 14 - y0) * k - 16 * math.sin(math.pi * k); f.glow(blast(x, y, 6.5, 1.1, n + i, .9), FIRE); f.glow(tube([(x, y), (x + 9, y - 4), (x + 20, y - 7 + 2 * n)], (4, 2.4, .4), 24)[0] * .55, FIRE)
        if i == 6 or i == 5 and n == 0: f.glow(blast(CX - 92 + 5 * n, GROUND - 16 - 14 * n, 11, .9 if i == 6 else 1.1, n + 3), FIRE)
        if i == 7: f.glow(blast(CX - 92 + 5 * n, GROUND - 19 - 14 * n, 12, .4, n + 6), FIRE)
    return f
CT = steps(BASE, None, dict(sq=.96, a1=(-25, -9), a2=(25, -9), fl=(1.2, 1.2, 1.2), t=.1, brow=.3), dict(sq=.92, a1=(-21, -6), a2=(21, -6), fl=(1.5, 1.6, 1.5), eyes=.3, t=.2, drip=.6), dict(sq=.90, a1=(-17, -9), a2=(17, -9), t1=.3, t2=-.3, fl=(1.8, 2., 1.8), eyes=.15, melt=.2, t=.3, drip=1.), dict(sq=.93, a1=(-14, -14), a2=(14, -14), t1=.45, t2=-.45, fl=(1.9, 2.2, 1.9), melt=.42, eyes=.9, jaw=.6, t=.4), dict(melt=.5, sq=.95, t=.5, fl=(1.6, 1.9, 1.6)), dict(melt=.48, t=.6, fl=(1.3, 1.5, 1.3)), dict(sq=.97, a1=(-19, -13), a2=(19, -13), t1=.25, t2=-.25, melt=.36, t=.7, fl=(1.1, 1.3, 1.1), jaw=.2), dict(sq=1.01, a1=(-26, -16), a2=(26, -16), t1=0., t2=0., melt=.2, fl=(1.2, 1.2, 1.2), t=.8, brow=.6), dict(melt=.1, sq=1., a1=(-27, -14), a2=(27, -14), t=.88, fl=(1.1, 1.1, 1.1), brow=.3), dict(melt=.03, t=.95, a1=(-27, -13), a2=(27, -13), jaw=.1, eyes=.8, fl=(1., 1., 1.), drip=.2), None)
def cast(i):
    if i in (0, 11): return idle(0)
    f = figure(**CT[i])
    if 4 <= i <= 8:
        k = i - 4; e = np.hypot((X - CX) / .92, (Y - GROUND + 44)); a = np.arctan2(Y - GROUND + 44, X - CX); f.glow(np.where((np.abs(e - 50 - 1.5 * k) < 1.6 - .2 * k) & (np.sin(a * 9 + k) > -.3), .85 - .13 * k, 0) * (~f.solid), FIRE)          # the wax it covers itself with, still hot
    return f
HT = steps(BASE, dict(x=5, lean=12, head=(2, -1, .24), a1=(-20, -24), a2=(34, -20), t1=.5, t2=.6, fl=(.3, .3, .3), wind=-5, jaw=1., eyes=.2, brow=-.7, f1=(-17, -7), t=.1), dict(x=10, lean=17, head=(3, -1, .36), a1=(-15, -30), a2=(36, -26), t1=.7, t2=.8, fl=(.15, .2, .15), f1=(-14, -11), t=.2), dict(x=10, lean=5, sq=.96, head=(1, 1, .08), a1=(-26, -8), a2=(30, -5), t1=-.3, t2=-.2, fl=(.4, .4, .4), wind=3, eyes=.5, jaw=.4, f1=(-18, 0), t=.35), dict(x=6, lean=-4, sq=.98, head=(0, 0, -.06), a1=(-28, -10), a2=(26, -15), t1=-.1, t2=.1, fl=(.6, .7, .6), wind=1, eyes=.8, brow=.5, jaw=.1, t=.5), dict(x=3, lean=1, sq=1., head=(0, 0, 0.), a1=(-27, -14), a2=(27, -12), t1=0., t2=0., fl=(.85, .9, .85), wind=0., t=.7), dict(x=1, lean=0, fl=(.95, 1., .95), brow=.2, t=.85), None)
def hurt(i): return idle(0) if i == 6 else figure(**HT[i])
DT = steps(BASE, dict(HT[0]), dict(HT[1]), dict(x=9, lean=6, sq=1., head=(1, -1, .12), a1=(-22, -22), a2=(30, -20), t1=.3, t2=.3, fl=(.9, 1.1, 0.), wind=1, jaw=1., eyes=1., brow=-.7, f1=(-18, 0), t=.3), dict(x=8, lean=-3, a1=(-26, -12), a2=(29, -4), t1=0., t2=.6, fl=(.8, 1., 0.), t=.4, jaw=.6), dict(lean=2, a1=(-28, -6), a2=(30, 4), t1=-.3, t2=1., fl=(0., .9, -1), t=.5, melt=.15, eyes=.8), dict(lean=-4, sq=.92, a1=(-31, 6), a2=(30, 8), t1=-.8, t2=1.3, fl=(0., .7, -1), t=.6, melt=.35, head=(0, 2, -.1), f1=(-24, 0), f3=(26, 0)), dict(lean=-8, sq=.80, a1=(-32, 14), a2=(30, 14), t1=-1.2, t2=1.5, fl=(-1, .45, -1), t=.7, melt=.55, head=(-1, 3, -.2), f1=(-28, 0), f3=(30, 0), eyes=.5, jaw=.4), dict(lean=-12, sq=.66, a1=(-32, 19), a2=(30, 18), t1=-1.4, t2=1.6, fl=(-1, .2, -1), melt=.75, head=(-2, 4, -.3), f1=(-32, 0), f3=(33, 0), eyes=.35, t=.8), dict(lean=-14, sq=.56, a1=(-32, 21), a2=(30, 20), fl=(-1, 0., -1), melt=.9, eyes=.2, t=.9, head=(-3, 5, -.36)), dict(sq=.53, melt=.95, eyes=.08, t=1.), dict(sq=.52, melt=1., eyes=.05, fl=(-1, -1, -1)))
def death(i):
    f = figure(**DT[min(i, len(DT) - 1)]); f.gone = {11: .10, 12: .27, 13: .47, 14: .68, 15: .90, 16: 9}.get(i, 0); return f
CLIPS = dict(idle=(idle, 24), attack=(attack, 10), cast=(cast, 12), hurt=(hurt, 7), death=(death, 17)); STRIKES = dict(attack=[5, 6]); VOICE, LIGHT, BITS = 'candle', FIRE, BRASS
