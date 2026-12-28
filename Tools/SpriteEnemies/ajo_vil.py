"""Ajo Vil: it grew on top of a vampire. It has kept the teeth."""
import kit; CANVAS = (240, 138, 150, 120); kit.canvas(*CANVAS)
from kit import *
BULB = ramp('2a1c36', '6d4f74', 'b295ae', 'e2d2d6', 'fdf8ee'); VEIN = ramp('4a1f52', '8a3f84', 'c078b4'); GREEN = ramp('0f2418', '27512a', '4f8a34', '94c24a', 'dcf08a'); ROOT = ramp('2a1a20', '5f4438', '9a7a5a', 'cdb48a'); GUM = ramp('30081e', '6e1a3a', 'b8405c'); FANG = ramp('b8a88c', 'f4ecd0', 'ffffff'); EYE = ramp('4a0a24', 'b0203a', 'ff5a4a', 'ffe0c0'); STINK = ramp('1c3a1c', '3f7a2a', '86c43a', 'd6f27a', 'fbffd8'); FOG = ramp('24401e', '456e2a', '76a03a', 'b2cc5c')
PALETTE = BULB + VEIN + GREEN + ROOT + GUM + FANG + FOG
#  c: where it sits; sq/wide: how it is squeezed; lean: where its tip goes; r: its turn; sprout: the bend of the shoot; peel: how open its papery skin is (0 closed, 1 fallen); feet: its two clumps of root
BASE = dict(x=0., y=0., lean=0., sq=1., wide=1., jaw=.25, eyes=.8, brow=0., cheeks=0., sprout=0., peel=0., f1=(0., 0.), f2=(0., 0.), look=0., t=0., paper=(), tongue_=0.)
def figure(**kw):
    p = dict(BASE); p.update(kw); f = Fig(); at = bend(p['x'], p['y'], p['lean'], p['sq'], p['wide'], tall=52); P = lambda *L: [at(q) for q in L]; fl = bend(p['x']); ch = p['cheeks'] * 5
    # roots: a beard of them, gathered in two feet that walk
    for sx, d, lo in ((9, p['f2'], -.12), (-9, p['f1'], .06)):
        a = P((sx, -6))[0]; b = fl((sx * 1.25 + d[0], -d[1]))
        for k in range(5): u = (k - 2) * 2.7; f.limb([(a[0] + u * .6, a[1]), ((a[0] + b[0]) / 2 + u * .9, (a[1] + b[1]) / 2 + 1), (b[0] + u * 1.35 - 1.5, min(GROUND + .4, b[1] - .8 - .5 * (k % 2)))], (1.7, 1.4, .7), ROOT, lo + .06 * (k % 2), n=18)
    # the shoot: three green leaves that whip behind the head
    s = p['sprout']
    for A, w, lo in ((((4, -48), (10, -60), (20 + 7 * s, -68), (31 + 13 * s, -66 + 4 * s)), 3.4, -.08), (((-2, -48), (-6, -62), (-15 + 7 * s, -72), (-27 + 14 * s, -72 + 3 * s)), 3.2, .02), (((1, -48), (3, -64), (5 + 6 * s, -78), (-1 + 14 * s, -92)), 3.7, .08)): L = P(*A); f.limb(L, (w * .8, w, w * .8, .5), GREEN, lo, n=50); f.stroke([(q[0] - .6, q[1]) for q in curve(L, np.linspace(0, .85, 6))], GREEN[4], .5)
    # the bulb: one body with its cloves, that ends in a neck
    pe = p['peel']
    m = f.form(P((0, -50), (-4.5, -45), (-9, -40), (-20, -34), (-29 - ch, -23), (-28 - ch, -10), (-17, -2.6), (0, -1.4), (17, -2.6), (28 + ch, -10), (29 + ch, -23), (20, -34), (9, -40), (4.5, -45)), BULB, 13, .06)
    for a, b, c in ((-17, -21, -14), (-6.5, -8, -5), (8, 10, 6), (18, 22.6, 14)): f.stroke(P((a * .22, -47), (a * .72, -38), (b * 1.08, -22), (c * 1.1, -4)), BULB[1], .9); f.stroke(P((a * .22 + 1.8, -46), (a * .72 + 2, -37), (b * 1.08 + 2, -22), (c * 1.1 + 1.6, -5)), BULB[4], .55)
    for a, y0, y1 in ((-24, -30, -24), (-12.6, -36, -27), (2, -42, -34), (14, -37, -28), (24.4, -29, -20)): f.stroke(P((a * .8, y0), (a, y1)), VEIN[2], .6); f.stroke(P((a * .75 + 1, y0 - 1.6), (a * .92 + 1.6, y1 - 3)), VEIN[1], .5)
    # its papery skin, that comes off like petals
    if pe < .98:
        for x, sg in ((-1, -1), (1, 1)):
            o = pe * 16; f.form(P((x * 3, -49 + o * .1), (x * (8 + o * .4), -44 + o * .3), (x * (22 + o), -34 + o * .2), (x * (32 + o * 1.3 + ch), -20 + o * .8), (x * (30 + o * 1.5 + ch), -8 + o * .5, 1), (x * (25 + o * 1.1 + ch), -14 + o * .5), (x * (22.6 + o * .8), -26 + o * .4), (x * (13 + o * .4), -36 + o * .3)), BULB, 3, .14 if x < 0 else -.12); f.stroke(P((x * (9 + o * .4), -42 + o * .3), (x * (25 + o), -30 + o * .3), (x * (30 + o * 1.4 + ch), -15 + o * .6)), VEIN[2], .5)
    # face: the brow is a fold of its own flesh
    j = p['jaw']; lk = p['look']; h = m
    for e, w, sl in ((-11.5, 5., .42), (5.5, 5.4, -.42)):
        q = P((e + lk, -25))[0]; f.eye(q[0], q[1], w, 4.4, EYE, p['eyes'], sl * (1 + .5 * p['brow']), VEIN[0], look=(-1.4 + lk, .6), cut=h); g = (np.abs(X - q[0] + 1.6 - lk) < .8) & (np.abs(Y - q[1] - .8) < 1.9 * min(1, p['eyes'])); f.flat(g & h, VEIN[0])
        b = 1.6 * p['brow'] - 3.2 * max(0, .8 - p['eyes']) * -1; s_ = 1 if e < 0 else -1; f.stroke(P((e - 5.6 * s_ + lk, -31.6 + b * .3), (e + 1 * s_ + lk, -29.4 + b), (e + 6.4 * s_ + lk, -25.4 + b * .8)), BULB[0], 1.3)
    f.stroke(P((-4.6 + lk, -21), (-6.4 + lk, -18.6), (-3.6 + lk, -17.8)), VEIN[1], .7)
    lo_ = -9.6 + 7 * j; f.form(P((-19 - ch * .5, -16.4), (-10, -15 - 1.5 * j), (0, -14.4 - 1.5 * j), (12 + ch * .5, -16.8), (10, lo_ - 1), (-3, lo_ + 2), (-15, lo_ - 1)), GUM, 5, -.05, line=BULB[0]); f.flat(ring(P((-16.5, -14.8), (-10, -13 - 1.2 * j), (0, -12.4 - 1.2 * j), (9.6, -14.8), (7.6, lo_ - 2.6), (-3, lo_ + .2), (-13, lo_ - 2.6))), GUM[0])
    if p['tongue_'] or j > .6: f.form(P((-9, lo_ - .5), (-7, lo_ - 5), (-1, lo_ - 5.6), (5, lo_ - 3.6), (3, lo_)), GUM, 2, .3)
    for x, l in ((-13.6, 6.4), (6, 6.8)): f.slab(P((x - 2, -15.4 - j), (x + 2, -15.2 - j), (x - .2, -15 - j + l)), FANG, .7, .3)                                       # the vampire's
    for k in range(5): x = -9.6 + k * 3.5; f.slab(P((x - 1.3, -14.4 - 1.2 * j), (x + 1.5, -14.2 - 1.2 * j), (x + .2, -12 - 1.2 * j)), FANG, .5)
    for k in range(4): x = -9 + k * 3.9; f.slab(P((x - 1.4, lo_ + .4), (x + 1.5, lo_ + .6), (x + .2, lo_ - 2.8)), FANG, .45)
    for x, y, r, k in p['paper']: x, y = CX + x, min(GROUND - 1, GROUND + y); c, s_ = math.cos(r), math.sin(r); f.form([(x + u * c - v * s_, y + u * s_ + v * c) for u, v in ((-7 * k, 0), (-2 * k, -3.4 * k), (7 * k, -1 * k), (2 * k, 2.4 * k))], BULB, 2, .1); f.stroke([(x - 4 * k * c, y - 4 * k * s_), (x + 4 * k * c, y + 4 * k * s_)], VEIN[2], .4)
    f.p = p; return f
def fumes(f, t, k=1.):                                             # what follows it everywhere: three threads that wave
    for n in range(3): f.glow(tube([(CX - 20 + 19 * n + 3 * math.sin(tau * (t + n * .3) + j * 1.6), GROUND - 60 - 6 * n % 9 - 5 * j - 14 * ((t + n / 3) % 1)) for j in range(5)], (.3, 1.1, .3), 30)[0] * k * (.62 - .5 * abs(((t + n / 3) % 1) - .4)) * (~f.solid), STINK)
def idle(i):
    t, b, l, l2, l3 = sway(i); f = figure(sq=1 + .035 * b, wide=1 - .02 * b, lean=1.6 * l, sprout=.32 * l3, jaw=.25 + .12 * b, look=-1 if 5 < i < 12 else 0, eyes={16: .4, 17: .1, 18: .5}.get(i, .8), t=t); fumes(f, t); return f
AT = steps(BASE, None, dict(sq=.92, wide=1.05, lean=4, jaw=.1, sprout=-.3, brow=.4, eyes=.7), dict(sq=.98, wide=1.03, lean=9, cheeks=.6, jaw=0., sprout=-.7, brow=.8, eyes=.5), dict(x=4, sq=1.08, wide=1.02, lean=13, cheeks=1.3, jaw=0., sprout=-1., eyes=.35, f1=(2, 2)), dict(x=-10, sq=1.0, wide=.98, lean=-13, cheeks=-.3, jaw=1.15, sprout=1.4, eyes=1.1, brow=1.2, f1=(-4, 0), f2=(2, 0)), dict(x=-13, sq=.90, wide=1.02, lean=-16, jaw=1.3, sprout=1.1, eyes=1.1), dict(x=-13, sq=.91, lean=-15, jaw=1.2, sprout=.9), dict(x=-11, sq=.94, lean=-9, jaw=.7, sprout=-.2, brow=.6, eyes=.7), dict(x=-6, sq=.98, lean=-2, jaw=.3, cheeks=0., wide=1., sprout=-.5, brow=.2, eyes=.6, f1=(0, 2), f2=(0, 0)), dict(x=-1, sq=1.01, lean=1, sprout=.1, brow=0., eyes=.8, jaw=.25, f1=(0, 0)))
def attack(i):
    f = idle(0) if i == 0 else figure(**AT[i])
    if 4 <= i <= 7:
        k = i - 4; x, y = CX - 26 - (3 if k else 0), GROUND - 11; f.glow(jet(x, y, math.pi - .06, (46, 82, 88, 84)[k], (13, 19, 22, 24)[k], i * .23, (0, 0, .22, .62)[k], (1., 1., .8, .5)[k]), STINK); f.smoke([(x - 20 - 17 * n - 9 * k, y - 9 * math.sin(n * 2.1 + k) - 3 * k, (5, 8, 9, 7)[k] * (.6 + .14 * n), .9) for n in range(2 + (k > 0) * 2)], FOG, seed=k + 2)
    return f
CT = steps(BASE, None, dict(sq=.93, wide=1.05, eyes=.4, jaw=.1, sprout=-.3), dict(sq=.87, wide=1.09, eyes=.1, cheeks=.4, brow=.5, sprout=-.6, lean=2), dict(sq=.85, wide=1.11, eyes=.06, cheeks=.7, sprout=-.7, peel=.06), dict(y=9, sq=1.13, wide=.94, eyes=1.1, cheeks=0., jaw=.9, sprout=.4, brow=-.4, peel=.55, lean=0, paper=((-34, -40, .5, 1.), (36, -44, 2.4, 1.), (-16, -62, 1.2, .8), (20, -66, 3.6, .8))), dict(y=11, sq=1.08, peel=.9, jaw=.8, paper=((-48, -48, 1.1, 1.), (50, -52, 3.1, 1.), (-24, -78, 2., .8), (28, -82, 4.4, .8))), dict(y=3, sq=1., wide=1., peel=1., jaw=.5, sprout=-.4, eyes=1., brow=.4, paper=((-56, -42, 1.7, 1.), (58, -46, 3.8, 1.), (-32, -76, 2.8, .8), (36, -78, 5.2, .8))), dict(y=0, sq=.92, wide=1.06, sprout=-.8, jaw=.4, paper=((-60, -30, 2.3, 1.), (62, -34, 4.4, 1.), (-38, -60, 3.6, .8), (42, -62, 6., .8))), dict(sq=1.02, wide=.99, sprout=.3, jaw=.35, eyes=.9, paper=((-64, -16, 2.9, 1.), (66, -20, 5., 1.), (-46, -42, 4.4, .8), (48, -44, 6.8, .8))), dict(sq=1., wide=1., sprout=.1, peel=0., brow=.2, paper=((-66, -4, 3.1, 1.), (68, -7, 5.4, 1.), (-52, -22, 5.2, .8), (52, -24, 7.6, .8))), dict(eyes=.8, brow=0., jaw=.25, sprout=0., paper=((-66, -1, 3.14, 1.), (68, -1, 6.2, 1.), (-56, -4, 6., .8), (54, -5, 8.4, .8))), None)
def cast(i):
    if i in (0, 11): return idle(0)
    f = figure(**CT[i])
    if 4 <= i <= 8: k = i - 4; e = np.hypot((X - CX) / 1.1, Y - GROUND + 24); f.glow(np.where(np.abs(e - 34 - 6 * k) < 1.6 - .25 * k, .9 - .17 * k, 0) * (~f.solid), STINK); sparks(f, [(CX + 40 * math.cos(n * 1.9 + k * .3), GROUND - 30 - 26 * math.sin(n * 1.3) - 4 * k, 1.1 if n % 2 else .8) for n in range(8)], BULB)
    return f
HT = steps(BASE, dict(x=6, lean=13, sq=.95, wide=1.03, jaw=.8, eyes=.15, brow=-.8, sprout=-1.1, f1=(-1, 4), peel=.12, paper=((-20, -44, .8, .7),)), dict(x=12, y=3, lean=17, sq=.92, wide=1.05, jaw=.95, eyes=.1, sprout=-1.3, f1=(-2, 7), f2=(0, 2), paper=((-28, -54, 1.6, .7), (6, -62, .2, .6))), dict(x=12, y=0, lean=5, sq=.90, wide=1.07, jaw=.5, eyes=.4, sprout=.9, f1=(0, 0), f2=(0, 0), peel=.05, paper=((-36, -46, 2.4, .7), (14, -60, 1., .6))), dict(x=8, lean=-4, sq=.97, wide=1.02, jaw=.3, eyes=.7, brow=.6, sprout=.4, peel=0., paper=((-42, -28, 3.2, .7), (22, -40, 1.8, .6))), dict(x=4, lean=1, sq=1.02, wide=1., sprout=-.3, brow=.4, paper=((-46, -10, 4., .7), (28, -16, 2.6, .6))), dict(x=1, lean=0, sq=1., sprout=0., brow=.1, eyes=.8, jaw=.25, paper=((-47, -1, 4.6, .7), (30, -1, 3., .6))), None)
def hurt(i): return idle(0) if i == 6 else figure(**HT[i])
DT = steps(BASE, dict(HT[0]), dict(HT[1]), dict(x=11, y=0, lean=4, sq=1.03, jaw=1.1, eyes=1.1, brow=-.8, sprout=.5, f1=(0, 0), f2=(0, 0), peel=.15, paper=()), dict(x=10, lean=-3, sq=.98, jaw=.9, eyes=.9, sprout=.9, peel=.3), dict(x=9, lean=-6, sq=.90, wide=1.04, jaw=.7, eyes=.7, sprout=1.2, peel=.5), dict(x=8, lean=-9, sq=.80, wide=1.09, jaw=.55, eyes=.5, sprout=1.6, peel=.7, f1=(-6, 0), f2=(6, 0)), dict(x=7, lean=-11, sq=.70, wide=1.14, jaw=.4, eyes=.35, sprout=2., peel=.85, f1=(-9, 0), f2=(9, 0)), dict(sq=.62, wide=1.18, lean=-12, jaw=.3, eyes=.2, sprout=2.3, peel=.95), dict(sq=.57, wide=1.2, eyes=.1, sprout=2.5, jaw=.2), dict(sq=.55, eyes=.05))
def death(i):
    f = figure(**DT[min(i, len(DT) - 1)])
    if 4 <= i <= 10: k = i - 4; f.smoke([(CX + 6 + (n - 2) * 15 + 3 * math.sin(k + n), GROUND - 34 - 6 * k - 5 * (n % 2), (5 + .9 * k) * (1 if k < 4 else 1 - .22 * (k - 3)), .9) for n in range(5)], FOG, seed=3)          # its last breath is the worst
    f.gone = {11: .10, 12: .27, 13: .47, 14: .68, 15: .90, 16: 9}.get(i, 0); return f
CLIPS = dict(idle=(idle, 24), attack=(attack, 10), cast=(cast, 12), hurt=(hurt, 7), death=(death, 17)); STRIKES = dict(attack=[5]); VOICE, LIGHT, BITS = 'toad', STINK, BULB
