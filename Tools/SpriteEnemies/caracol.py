"""Caracol Fortaleza: it has carried its house so long that somebody built a castle on it."""
import kit; CANVAS = (224, 152, 134, 136); kit.canvas(*CANVAS)
from kit import *
FLESH = ramp('241428', '5a3348', '96596a', 'cf9088', 'f4c8a8'); SHELL = ramp('1a1018', '44261f', '7a4628', 'b67a3c', 'e8b868'); STONE = ramp('161622', '343648', '5c6074', '8f94a2', 'c6cacc'); MOSS = ramp('10241c', '25502c', '4c8638', '8fc04a'); RED = ramp('3a0c1c', '861f2e', 'd0443a', 'f08a5a'); WOOD = ramp('1c0f16', '42261f', '744828', 'a8743a'); LIT = ramp('5a2a08', 'c8761a', 'ffc840', 'fff8c8'); SLIME = ramp('2a4a58', '5a98a0', 'a8e0d8', 'f0fff8')
PALETTE = FLESH + SHELL + STONE + MOSS + RED + WOOD + SLIME
#  neck: how far the head is from where it rests; s1, s2: the tips of its two stalks, from the head; crawl: the wave under the foot; sh: the shell, moved and turned; flag: how the flag waves; hide: 0 out, 1 inside; tower: how far the castle has risen
BASE = dict(x=0., y=0., neck=(0., 0.), s1=(-7., -26.), s2=(8., -25.), crawl=0., sh=(0., 0., 0.), flag=0., wind=1., jaw=.15, eyes=.8, brow=0., tail=0., hide=0., tower=0., shot=None, fall=0.)
def figure(**kw):
    p = dict(BASE); p.update(kw); f = Fig(); at = bend(p['x'], p['y']); P = lambda *L: [at(q) for q in L]; nx, ny = p['neck']; h = p['hide']; j = p['jaw']; wv = lambda k: math.sin(tau * (p['crawl'] + k))
    f.form(P((-24, -1), (-10, -3), (30, -3), (50, -2), (60, .4), (40, 1), (-20, 1)), SLIME, 3, -.2)
    S = about((15, -10), p['sh'][2], p['sh'][:2]); Q = lambda *L: P(*[S(q) for q in L]); up = 9 * p['tower']
    def wall(x0, x1, y0, y1, v, g, off=0):
        L = Q((x0, y0), (x0, y1), (x1, y1), (x1, y0)); m = f.slab(L, STONE, v, g); a = math.cos(p['sh'][2]), math.sin(p['sh'][2]); o = at(S((0, 0))); u, w = (X - o[0]) * a[0] + (Y - o[1]) * a[1], -(X - o[0]) * a[1] + (Y - o[1]) * a[0]; k = np.floor(w / 4)
        f.flat(m & ((w % 4) < 1), STONE[1]); f.flat(m & (((u + (k % 2) * 3) % 6) < 1), STONE[1])
    def window(x, y, w, l): f.flat(ring(Q((x - w, y), (x - w, y - l), (x, y - l - 3), (x + w, y - l), (x + w, y))), STONE[0]); f.glow(np.where(ring(Q((x - w + .9, y - 1), (x - w + .9, y - l + .4), (x, y - l - 1.2), (x + w - .9, y - l + .4), (x + w - .9, y - 1))), .8, 0), LIT)
    # the castle, that comes out of the top of the shell
    t = -84 - up; wall(11, 27, -48, t, .6, .44); f.slab(Q((9, t), (9, t - 4), (29, t - 4), (29, t)), STONE, .74, .4)
    for k in range(4): f.slab(Q((9 + k * 5.6, t - 4), (9 + k * 5.6, t - 9), (12.4 + k * 5.6, t - 9), (12.4 + k * 5.6, t - 4)), STONE, .72 - .1 * k)
    window(18.4, t + 17, 2.4, 8); f.limb(Q((21, t - 5), (21, t - 24)), (1.1, 1.1), WOOD, .1, n=30)
    g = lambda k: 1.8 * p['wind'] * k * math.sin(tau * (p['flag'] - k * .55)); w = p['wind']; f.form(Q((21, t - 23), (28, t - 23.5 + g(.35)), (21 + 14 * w, t - 21.5 + g(.7)), (21 + 21 * w, t - 21.5 + g(1), 1), (21 + 16.5 * w, t - 17.4 + g(.85)), (21 + 21 * w, t - 13 + g(1), 1), (21 + 12 * w, t - 13.4 + g(.6)), (27, t - 14.4 + g(.3)), (21, t - 13.6)), RED, 4, .1)
    wall(-4, 12, -44, -66 - up * .6, .62, .3)
    for k in range(4): f.slab(Q((-5 + k * 4.8, -66 - up * .6), (-5 + k * 4.8, -70.6 - up * .6), (-2 + k * 4.8, -70.6 - up * .6), (-2 + k * 4.8, -66 - up * .6)), STONE, .76 - .08 * k)
    window(3, -55 - up * .6, 1.8, 3.4)
    # the foot and the neck, one single animal
    n = lambda q, k: (q[0] * (1 - .0 * h) + nx * k + h * k * 26, q[1] + ny * k + h * k * 26); tl = p['tail']
    f.form(P(n((-22, -46), 1), n((-31, -44), 1), n((-37, -37), 1), n((-35, -30), 1), n((-29, -26), .9), n((-27, -17), .5), n((-32, -8), .12), (-37 + 2 * wv(0) + 9 * h, -3), (-36 + 2 * wv(0) + 9 * h, .4), (-18, .8), (20, .8), (48, .8), (66 + 4 * tl, .4, 1), (56 + 2 * tl, -5 - 1.2 * wv(.5)), (44, -10 - 1.2 * wv(.35)), (30, -14), (4, -16), (-10, -20), n((-14, -32), .4), n((-16, -41), .9)), FLESH, 8, .06, .14)
    for k in range(9): c = 2.4 * wv(k * .16); f.stroke(P((-28 + 9 * h + k * 9 + c, -6 - (k % 2)), (-26 + 9 * h + k * 9 + c, -3), (-27 + 9 * h + k * 9 + c, -.6)), FLESH[1], .7)
    for (x, y), k in (((-24, -14), .35), ((-20, -22), .6), ((-22, -32), .8), ((-14, -10), 0), ((0, -9), 0), ((30, -7), 0), ((42, -5), 0)): q = P(n((x, y), k))[0]; f.orb(q[0], q[1], 1.5, 1.2, FLESH, .2, line=FLESH[2])
    head = lambda: heads(f, p, P, n)
    if h > .3: head()
    # shell: a great curl, with its lines of growth
    s = f.form(Q((-14, -20), (-18, -34), (-13, -48), (0, -58), (18, -61), (34, -54), (44, -40), (43, -24), (34, -12), (18, -8), (0, -9)), SHELL, 17, .05, .10)
    c0 = Q((15, -32))[0]; an = (np.arctan2(Y - c0[1], X - c0[0]) - p['sh'][2] + math.pi) % tau - math.pi; r = np.hypot((X - c0[0]) / 1.12, Y - c0[1]); turn = (r - 7.6 * (an / tau)) % 7.6
    f.flat(s & (turn < 1.1) & (r > 3) & (r < 27), SHELL[0]); f.flat(s & (turn > 1.1) & (turn < 2.1) & (r > 3) & (r < 27) & (BAYER < .75), SHELL[4]); f.flat(s & (np.abs(((an * 8 / tau + r * .05) % 1) - .5) > .46) & (turn > 2) & (r > 9), SHELL[1])
    f.form(Q((-13, -15), (-14, -27), (-9, -33), (-3, -31), (0, -25), (0, -13)), STONE, 3, .1); f.flat(ring(Q((-11, -15), (-12, -26), (-8.4, -30.4), (-3.6, -29), (-2, -24), (-2, -14))), WOOD[1])
    for k in range(3): f.stroke(Q((-9.6 + k * 2.8, -28.6), (-9.4 + k * 2.8, -15)), WOOD[0], .6); f.stroke(Q((-8.6 + k * 2.8, -28), (-8.4 + k * 2.8, -15)), WOOD[3], .45)
    f.stroke(Q((-12, -22), (-2, -20.6)), STONE[3], .7); q = Q((-4, -19))[0]; f.orb(q[0], q[1], 1.1, 1.1, LIT, .2)
    for x, y, c in ((-5, -46, 5), (8, -59, 7), (26, -57, 8), (38, -46, 6), (11, -50, 4), (-14, -38, 4)):       # moss that hangs from every ledge
        for k in range(c): o = .8 * math.sin(tau * p['flag'] + k + x); f.form(Q((x + k * 1.6 - 1.4, y - 1.5), (x + k * 1.6 + 1.4, y - 1.5), (x + k * 1.6 + .3 + o, y + 2.4 + 2.4 * ((k * 7) % 3) / 2)), MOSS, 2, .12 - .05 * (k % 3), line=MOSS[0])
    if h <= .3: head()
    if p['shot']: x, y = CX + p['shot'][0], GROUND + p['shot'][1]; f.orb(x, y, 5.2, 5, STONE, .05, tex=.4); f.stroke([(x - 3, y - 1), (x, y + 1), (x + 1, y + 3)], STONE[1], .7)
    f.p = p; return f
def heads(f, p, P, n):
    j, h = p['jaw'], p['hide']
    if h < .85:
        for (x, y), T, lo in (((-27, -43), p['s2'], -.1), ((-32, -42), p['s1'], .08)):        # eyes on their stalks, and very little patience
            b = n((x, y), 1); k = 1 - .75 * h; t = (b[0] + T[0] * k + (5 if lo > 0 else -5) * 0, b[1] + T[1] * k + 5); m = ((b[0] + t[0]) / 2 + (-2 if lo > 0 else 1.5), (b[1] + t[1]) / 2 + 1); A = P(b, m, t); f.limb(A, (3.4, 2.4, 1.9), FLESH, lo, n=40, line=FLESH[1]); e = A[-1]
            f.orb(e[0] - .4, e[1] - 2, 4.4, 4.2, FLESH, lo + .06); f.eye(e[0] - 1.4, e[1] - 1.6, 3.1, 2.9, LIT, p['eyes'], (.45 + p['brow']) * (1 if lo < 0 else -1), FLESH[0]); c = 1.1 + p['brow']
            if p['eyes'] > .3: f.stroke([(e[0] - 4.6, e[1] - 4.6 - (c if lo > 0 else -c)), (e[0] + 2.4, e[1] - 4.6 + (c if lo > 0 else -c))], FLESH[0], 1.)
    M = lambda *L: P(*[n(q, 1) for q in L])
    if j > .3: f.form(M((-37, -34), (-37 + j, -29 + 4 * j), (-31, -26 + 5 * j), (-24, -29 + 3 * j), (-22, -36)), FLESH, 4, -.02); f.flat(ring(M((-36, -34), (-35, -30 + 3 * j), (-30, -28.6 + 4 * j), (-26, -31 + 2 * j), (-25, -35))), FLESH[0]); f.teeth(M((-36, -34.4))[0], M((-26, -34.6))[0], 4, 3., SLIME, .95)
    else: f.stroke(M((-37.6, -33.6), (-32, -31.6), (-26, -33.8), (-23.4, -37)), FLESH[0], 1.1); f.teeth(M((-35.6, -33))[0], M((-27, -32.6))[0], 3, -2.2, SLIME, .95)
    f.stroke(M((-34, -41.4), (-30, -42.4)), FLESH[4], .8); q = M((-36.6, -37.4))[0]; f.orb(q[0], q[1], 1, 1, FLESH, -.4)
def idle(i):
    t, b, l, l2, l3 = sway(i); look = -5 if 8 < i < 16 else 0                       # its eyes go their own way: one looks at her, the other at the road
    return figure(neck=(-.8 * l, -1.2 * b), s1=(-7 - 1.2 * l2 + .2 * look, -26 - 1.2 * l3), s2=(8 + 1.4 * l3 + .6 * look, -25 - 1.4 * l2 - .3 * look), crawl=t, flag=2 * t, sh=(0, -.7 * b, .008 * l2), tail=.5 * l3, eyes={4: .3, 5: .1, 6: .4}.get(i, .8))
AT = steps(BASE, None, dict(neck=(7, 1), s1=(-2, -22), s2=(10, -20), brow=.3, sh=(1, 0, .04), crawl=.2, wind=.9, flag=.2), dict(x=4, neck=(16, 0), s1=(3, -20), s2=(13, -17), brow=.5, jaw=.3, sh=(3, 0, .10), crawl=.35, tail=-1, flag=.4), dict(x=6, neck=(19, -3), s1=(8, -20), s2=(16, -14), jaw=.8, sh=(4, 0, .14), eyes=1., crawl=.4, flag=.5, wind=1.1), dict(x=-16, neck=(-17, 6), s1=(14, -18), s2=(20, -14), jaw=1.2, brow=.6, sh=(-1, -1, -.06), crawl=.6, tail=2, flag=.9), dict(x=-19, neck=(-20, 13), s1=(6, -22), s2=(15, -19), jaw=.5, sh=(-5, 0, -.13), tail=2.4, flag=1.1), dict(x=-18, neck=(-14, 9), s1=(-9, -20), s2=(4, -21), jaw=.4, sh=(-4, 0, -.09), tail=1.5, flag=1.3), dict(x=-12, neck=(-6, 3), s1=(-11, -24), s2=(3, -25), jaw=.2, brow=.2, sh=(-1, 0, .02), tail=.5, flag=1.6, eyes=.8), dict(x=-6, neck=(1, -1), s1=(-7, -27), s2=(8, -26), brow=0., sh=(0, 0, .02), tail=0., flag=1.8), dict(x=-2, neck=(1, 0), s1=(-6, -26), s2=(9, -25), sh=(0, 0, 0.), flag=1.95))
def attack(i):
    f = idle(0) if i == 0 else figure(**AT[i])
    if i == 4: dust(f, CX + 42, GROUND - 1, 6, 12, .8, 3)
    if i == 5: f.glow(blast(CX - 80, GROUND - 24, 14, 1., 5), STEELARC); dust(f, CX - 60, GROUND - 1, 6, 14, .9, 2)
    if i == 6: f.glow(blast(CX - 82, GROUND - 24, 16, .42, 6), STEELARC); dust(f, CX - 60, GROUND - 2, 6, 17, .6, 2)
    return f
CT = steps(BASE, None, dict(neck=(4, 3), s1=(-3, -20), s2=(8, -19), hide=.15, brow=.4, flag=.2), dict(neck=(2, 4), s1=(-1, -16), s2=(6, -15), hide=.55, jaw=.1, flag=.35, sh=(0, 1, 0.)), dict(neck=(0, 0), hide=.8, s1=(-2, -13), s2=(5, -12), flag=.5, sh=(0, 2, 0.), tower=-.25), dict(hide=.95, tower=-.4, sh=(0, 2.4, 0.), flag=.6), dict(tower=1.25, sh=(0, -2, 0.), flag=.9, wind=1.15), dict(tower=.95, sh=(0, 0, 0.), flag=1.1, wind=1.), dict(tower=1.05, flag=1.3), dict(tower=1., hide=.8, flag=1.5), dict(tower=.8, hide=.45, neck=(0, 2), s1=(-5, -19), s2=(6, -18), brow=.2, flag=1.7), dict(tower=.35, hide=.12, neck=(0, 0), s1=(-7, -25), s2=(8, -24), brow=0., flag=1.85), None)
def cast(i):
    if i in (0, 11): return idle(0)
    f = figure(**CT[i])
    if i in (5, 6): dust(f, CX + 14, GROUND - 58, 8, 22, 1. if i == 5 else .6, 5)
    if i in (5, 6, 7): sparks(f, [(CX + 14 + 30 * math.cos(k * 2.1 + i), GROUND - 74 + 18 * math.sin(k * 1.3 + i), .9 + (k % 2)) for k in range(7)], LIT)
    return f
HT = steps(BASE, dict(x=6, neck=(11, -4), s1=(-15, -15), s2=(-6, -22), jaw=1.1, eyes=.25, brow=-.6, sh=(3, 0, .10), tail=-1, flag=.3, wind=1.1), dict(x=11, neck=(16, -5), s1=(-14, -21), s2=(-3, -26), jaw=1., eyes=.2, sh=(5, 0, .16), tail=-2, flag=.5), dict(x=10, neck=(9, 1), s1=(5, -25), s2=(16, -19), jaw=.6, eyes=.5, sh=(3, 0, .06), tail=-1, flag=.7), dict(x=7, neck=(2, 3), s1=(3, -22), s2=(15, -20), jaw=.3, brow=.4, sh=(0, 0, -.04), tail=0, flag=.9), dict(x=4, neck=(0, 1), s1=(-8, -23), s2=(5, -24), jaw=.15, eyes=.8, sh=(0, 0, 0.), flag=1.1), dict(x=1, neck=(0, 0), s1=(-8, -26), s2=(7, -26), brow=.1, flag=1.25), None)
def hurt(i): return idle(0) if i == 6 else figure(**HT[i])
DT = steps(BASE, dict(HT[0]), dict(HT[1]), dict(x=9, neck=(10, -6), s1=(-9, -25), s2=(6, -26), jaw=1.2, eyes=1.1, brow=-.6, sh=(3, 0, .08), flag=.8), dict(x=8, neck=(4, 0), s1=(-12, -21), s2=(-1, -23), jaw=.8, eyes=.8, sh=(1, 1, -.02), flag=1.), dict(neck=(-3, 8), s1=(-15, -14), s2=(-9, -17), jaw=.5, eyes=.6, sh=(-1, 2, -.07), flag=1.1, wind=.8, tower=-.3), dict(neck=(-6, 17), s1=(-17, -8), s2=(-13, -13), eyes=.45, sh=(-2, 3, -.10), wind=.6, tower=-.8), dict(neck=(-7, 24), s1=(-19, -1), s2=(-16, -7), jaw=.3, eyes=.3, sh=(-2, 5, -.12), wind=.45, tower=-1.6), dict(neck=(-8, 26), s1=(-20, 1), s2=(-18, -5), eyes=.18, jaw=.2, sh=(-2, 6, -.13), wind=.35, tower=-2.3), dict(neck=(-8, 26.5), eyes=.05, tower=-2.7), dict(tower=-2.8), dict())
def death(i):
    f = figure(**DT[min(i, len(DT) - 1)])
    if 5 <= i <= 9: dust(f, CX + 20, GROUND - 52 + 2 * (i - 5), 9, 20 + (i - 5), 1.1 - .2 * (i - 5), 3 + i)
    f.gone = {11: .10, 12: .27, 13: .47, 14: .68, 15: .90, 16: 9}.get(i, 0); return f
CLIPS = dict(idle=(idle, 24), attack=(attack, 10), cast=(cast, 12), hurt=(hurt, 7), death=(death, 17)); STRIKES = dict(attack=[5]); VOICE, LIGHT, BITS = 'tombturtle', LIT, SHELL
