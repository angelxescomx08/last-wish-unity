"""General de Invierno: he has never lost a battle, nor a medal. His Guard goes with him everywhere: it stands sentry on his hat."""
import kit; CANVAS = (404, 234, 262, 208); kit.canvas(*CANVAS)
from kit import *
COAT = ramp('1e0616', '4c0f28', '821c38', 'b83a48', 'e8786a'); WOOL = ramp('10121f', '222a44', '3b4a6c', '64779a'); FUR = ramp('4a5070', '8b95b4', 'c3cede', 'eef4f8', 'ffffff'); BEAR = ramp('0e0b18', '262032', '463a4c', '6e5c68', 'a08c90'); GOLD = ramp('4a2210', 'a05c1a', 'e2a02c', 'ffdc66', 'fffbd2')
LEATHER = ramp('08080f', '1b1b2b', '3a3c54', '7a82a0'); SKIN = ramp('2c1a34', '6c4258', 'a87478', 'd8a698', 'f8d8c4'); STEEL = ramp('26304c', '5f7698', 'a2bed2', 'e0f2f6', 'ffffff'); EYE = ramp('0c3e6a', '2398d0', '8cecff', 'f8ffff'); ICE = ramp('1b3f78', '3c86c4', '80cdec', 'c8f4ff', 'ffffff')
PALETTE = COAT + BEAR + WOOL + FUR + GOLD + LEATHER + SKIN + STEEL + ICE
ENAMEL = ('b01e2c', '2398d0', '64779a', 'a05c1a')
#  head, hat: place and turn (the hat's, over the head); up: how much of each guard is seen over the battlement; aim: 0 at ease, 1 aiming at her; shot: which ones have just fired; flag: they give up
#  e, w: elbow and wrist of the near arm; e2, w2: of the far one; sa: where the blade points; gr: how far along it is held; stuck: the sword alone, where it was left; hold: 1 both hands on it, 2 and in front of him; f1, f2: near and far boot (across, up); mus: the tips of his moustache; ribbon: the medals, that arrive late
BASE = dict(x=0., y=0., lean=0., sq=1., wide=1., head=(0., 0., 0.), hat=(0., 0., 0.), up=(1., 1., 1.), aim=(0., 0., 0.), shot=(), flag=0., jaw=0., eyes=.8, brow=.3, mus=0., e=(31., -55.), w=(17., -42.), e2=(-38., -62.), w2=(-45., -70.), sa=1.571, gr=11., hold=0, f1=(9., 0.), f2=(-13., 0.), belly=0., hem=0., ribbon=0., medals=1., lost=(), glint=-1., stuck=None, trench=0.)
def blade(f, g, a, glint=-1.):                                     # the dress sword: longer than any use he has found for it
    c, s = math.cos(a), math.sin(a); Q = lambda *L: [(g[0] + u * c - v * s, g[1] + u * s + v * c) + tuple(z) for u, v, *z in L]
    m = f.form(Q((7, -4.6), (30, -4.2), (56, -3.6), (66, 0), (56, 3.6), (30, 4.2), (7, 4.6)), STEEL, 3, .16, soft=False); d = (X - g[0]) * -s + (Y - g[1]) * c; u = (X - g[0]) * c + (Y - g[1]) * s
    f.flat(m & (np.abs(d) < .8) & (u < 52), STEEL[1]); f.flat(m & (np.abs(d - 1.4) < .55) & (u < 50), STEEL[4])
    for k in (14, 21, 28): z = Q((k, 0))[0]; f.flat((np.abs(X - z[0]) + np.abs(Y - z[1]) < 1.9), GOLD[2])
    if glint >= 0: f.flat(m & (np.abs(u + d * .8 - 6 - 64 * glint) < 2.6), STEEL[4])
    f.limb(Q((-8, 0), (5, 0)), (2.1, 2.1), LEATHER, .1, n=10); [f.stroke(Q((k, -2), (k + 1.4, 2)), GOLD[2], .5) for k in (-5, -1.6, 1.8)]
    f.limb(Q((8.6, -12), (5.6, -6), (5.4, 0), (5.6, 6), (8.6, 12)), (2.1, 2.2, 2.6, 2.2, 2.1), GOLD, .1, n=26); z = Q((-10, 0))[0]; f.orb(z[0], z[1], 3.4, 3.4, GOLD, .12); f.flat(np.hypot(X - z[0], Y - z[1]) < 1.3, COAT[3]); z = Q((6, 0))[0]; f.orb(z[0], z[1], 2.3, 2.3, ICE, .2)
def spikes(f, x0, n, k, seed=0):                                   # winter coming up through the floor, towards her
    for j in range(n):
        h = (16 + 9 * ((j * 5 + seed) % 4) + 5 * j) * max(0, min(1, k * 1.6 - .1 * j)); x = CX + x0 - 13 * j; w = 5.5 + (j % 2) * 1.6
        if h > 3: f.form([(x + w, GROUND + .5, 1), (x + w * .4 - 4, GROUND - h * .5), (x - 9 - j, GROUND - h, 1), (x - w * .8 - 3, GROUND - h * .4), (x - w, GROUND + .5, 1)], ICE, 4, .10, .1); f.stroke([(x + 1, GROUND - 2), (x - 3, GROUND - h * .5), (x - 7 - j, GROUND - h * .86)], ICE[4], .6)
def figure(**kw):
    p = dict(BASE); p.update(kw); f = Fig(); at = bend(p['x'], p['y'], p['lean'], p['sq'] * .947, p['wide'], tall=100, dip=.05); P = lambda *L: [at(q) for q in L]; bl = p['belly']; hm = p['hem']; D = lambda *L: [at((q[0] + hm * max(0, 1 + q[1] / 80),) + tuple(q[1:])) for q in L]
    foot = lambda q: (CX + p['x'] + q[0], min(GROUND + .5, GROUND - q[1]))
    # the campaign cloak: a bear gave it up, not willingly
    c0 = f.form(D((0, -86), (14, -93), (30, -88), (40, -74), (41, -52), (45, -26), (54, -2, 1), (45, -4), (42, .5, 1), (34, -4), (29, .5, 1), (22, -4), (15, .5, 1), (9, -4), (4, -1), (4, -40)), BEAR, 12, .02, .16)
    for k, (a, b, c) in enumerate(((22, -58, -24), (28, -66, -34), (35, -60, -28), (39, -44, -14), (26, -34, -6), (33, -26, -4), (17, -30, -8), (44, -18, -3), (36, -80, -58), (28, -84, -70))): f.stroke(D((a, b), (a + 2, (b + c) / 2), (a + 5.4, c)), BEAR[0 if k % 2 else 1], 1.); f.stroke(D((a - 2, b + 3), (a, (b + c) / 2), (a + 2.6, c - 3)), BEAR[4 if k % 3 else 3], .6)
    q = D((19, -97))[0]; f.orb(q[0], q[1], 4.6, 4.6, BEAR, -.1); z = f.form(D((12, -88), (18, -96), (29, -98), (38, -94), (42, -88), (50, -86), (53, -81), (51, -75), (42, -72), (30, -72)), BEAR, 7, .12, .24); f.teeth(D((51, -74.6))[0], D((41, -72))[0], 3, -3.4, FUR, .9)
    q = D((51, -84.6))[0]; f.orb(q[0], q[1], 3.2, 2.5, LEATHER, -.05); q = D((38.6, -87))[0]; [f.stroke([(q[0] - 2.2, q[1] - 2.2 * g), (q[0] + 2.2, q[1] + 2.2 * g)], BEAR[0], .7) for g in (-1, 1)]; f.stroke(D((51, -78), (46, -76.6), (40, -78)), BEAR[0], .7); q = D((29, -98))[0]; f.orb(q[0], q[1], 5.2, 5.2, BEAR, .14); f.orb(q[0] - .2, q[1] + .8, 2.6, 2.8, BEAR, -.2)
    for k, (a, b) in enumerate(((22, -90), (27, -84), (33, -79), (21, -82), (36, -91))): f.stroke(D((a, b), (a + 3, b + 1.6), (a + 5, b + 5)), BEAR[4 if k % 2 else 1], .6)
    for k, (x, l) in enumerate(((43, 6), (30, 8), (16, 5))): q = D((x, -4.5))[0]; f.form([(q[0] - 2, q[1] - 1), (q[0] + 2, q[1] - 1), (q[0] + .3, min(GROUND, q[1] + l), 1)], ICE, 2, .1)
    # legs: he keeps them short so that the coat looks longer
    for (fx, fy), hx_, lo in ((p['f2'], -13, -.14), (p['f1'], 7, .06)):
        a, b = at((hx_, -36)), foot((fx, fy)); f.form([(a[0] - 10, a[1] - 2), (a[0] + 11, a[1] - 2), (b[0] + 8, b[1] - 19), (b[0] - 6, b[1] - 19)], WOOL, 7, lo + .12, .06); f.stroke([(a[0] + 5, a[1] + 2), ((a[0] + b[0]) / 2 + 6, (a[1] + b[1]) / 2 - 6), (b[0] + 4, b[1] - 20)], GOLD[2], .8)
        f.form([(b[0] - 7.4, b[1] - 22), (b[0] - 1, b[1] - 20), (b[0] + 8, b[1] - 23), (b[0] + 7, b[1] - 10), (b[0] + 8.4, b[1] - 3), (b[0] + 8, b[1]), (b[0] - 15, b[1]), (b[0] - 15, b[1] - 4), (b[0] - 7, b[1] - 8)], LEATHER, 5, lo + .08); f.stroke([(b[0] - 4.4, b[1] - 18), (b[0] - 4.2, b[1] - 9), (b[0] - 10, b[1] - 4)], LEATHER[3], .8); f.stroke([(b[0] - 15, b[1] - .9), (b[0] + 8, b[1] - .9)], LEATHER[0], .6)
        f.limb([(b[0] - 7, b[1] - 22), (b[0] - .5, b[1] - 20), (b[0] + 7.6, b[1] - 23)], (1.4, 1.4), GOLD, lo + .1, n=14); q = (b[0] + 10.6, b[1] - 6); f.stroke([(b[0] + 7, b[1] - 6), q], GOLD[1], .7, np.ones((H, W), bool)); f.orb(q[0], q[1], 1.8, 1.8, GOLD, .1)
    # tails of the coat, turned back
    f.form(D((8, -42), (24, -44), (33, -26), (34, -10, 1), (24, -15), (14, -26)), COAT, 6, -.06); f.form(D((20, -36), (30, -24), (34, -10, 1), (25, -18)), GOLD, 3, -.12)
    # far arm, on the pommel of the sword or on its grip
    sa = p['sa']; au = lambda q, a, k: (q[0] + math.cos(a) * k, q[1] + math.sin(a) * k)
    def sleeve(s0, e, b, lo, wd=(9.4, 9., 7.4, 7., 5.6)):
        a0, a = at(s0), at(e); f.limb([a0, ((a0[0] + a[0]) / 2 + (1.5 if s0[0] > 0 else -1.5), (a0[1] + a[1]) / 2 - 1.5), a, ((a[0] + b[0]) / 2, (a[1] + b[1]) / 2 + .5), b], wd, COAT, lo, lambda q, d: .10 * (noise(X * .3, Y * .3, 8) - .5) - .12 * (np.abs(q - .52) < .035), n=46)
        d = math.atan2(b[1] - a[1], b[0] - a[0]); c, s = math.cos(d), math.sin(d); B = lambda *L: [(b[0] + u * c - v * s, b[1] + u * s + v * c) for u, v in L]
        f.limb(B((-3, -6.4), (-2, 0), (-3, 6.4)), (3.6, 4., 3.6), BEAR, lo + .16, lambda q, d: .3 * (noise(X * .5, Y * .5, 3) - .5), n=18); f.stroke(B((-7, -5.6), (-6.4, 0), (-7, 5.6)), GOLD[3 if lo > 0 else 2], .8); return b, d
    b2, a2 = at(p['w2']), at(p['e2']); d2 = math.atan2(b2[1] - a2[1], b2[0] - a2[0]); sg = au(au(b2, d2, 5), sa, p['gr'])
    def fist(b, d, lo, open_=False):
        c, s = math.cos(d), math.sin(d); B = lambda *L: [(b[0] + u * c - v * s, b[1] + u * s + v * c) for u, v in L]; f.form(B((0, -4.6), (6, -5.6), (10, -2.6), (10.4, 2.6), (6.4, 5.4), (0, 4.6)), LEATHER, 4, lo + .20); [f.stroke(B((5.6, v), (10, v * 1.05)), LEATHER[0], .55) for v in (-2.4, .3, 2.8)]
    far = lambda: (lambda z: (blade(f, sg, sa, p['glint']) if not p['stuck'] else None, fist(*z, -.02)))(sleeve((-20, -72), p['e2'], b2, -.06))
    if p['stuck']: blade(f, (CX + p['stuck'][0], GROUND + p['stuck'][1]), p['stuck'][2])
    front = p['hold'] == 2
    if not front: far()
    # the great barrel of his chest, in its dress breastplate
    f.form(P((-14, -84), (-27 - bl, -75), (-36 - 2 * bl, -61), (-36 - 2 * bl, -47), (-26 - bl, -34), (-4, -29), (17, -32), (27, -46), (26, -64), (17, -79), (2, -85)), COAT, 14, .02, .10)
    q = at((-16, -58)); m = f.form(P((-15, -85), (-28 - bl, -76), (-38 - 2 * bl, -62), (-38 - 2 * bl, -49), (-29 - bl, -39), (-8, -34), (12, -37), (20, -50), (19, -68), (10, -82), (0, -86)), STEEL, 15, .02, .04, add=-.05 + .10 * np.sin((X - q[0]) * .16 - (Y - q[1]) * .05 + .6) - .10 * ((X - q[0]) > 20))
    f.ink(m & (Y > q[1] + 13 + 5 * noise(X * .22, X * 0, 5)) & (noise(X * .4, Y * .4, 12) > .34), ICE, .50 + .35 * noise(X * .3, Y * .3, 2) - .012 * (X - q[0]), .7)       # frost: nobody has dared to tell him
    f.stroke(P((-20, -82), (-30 - bl, -68), (-32 - 2 * bl, -55), (-25 - bl, -40)), STEEL[1], .9); f.stroke(P((-18.6, -82), (-28.6 - bl, -68), (-30.6 - 2 * bl, -55), (-23.6 - bl, -40)), STEEL[4], .7)
    f.limb(P((-37 - 2 * bl, -51), (-29 - bl, -39.5), (-8, -34.6), (12, -37.6), (20, -50)), (1.7, 1.7), GOLD, .08, n=50); [f.flat(np.hypot(X - z[0], Y - z[1]) < 1.2, GOLD[4]) for z in P((-30 - bl, -41), (-19, -36.4), (-7, -34.8), (5, -36), (15, -41.6))]
    # the belt, that has given up looking for his waist
    f.form(P((-31 - bl, -37), (-18, -32), (-2, -29.6), (18, -31), (25, -39), (24, -33), (16, -26), (-4, -24.6), (-22, -27.6)), LEATHER, 3, .10); q = at((-14, -29.6)); f.orb(q[0], q[1], 5., 4.2, GOLD, .1); f.orb(q[0], q[1], 2.2, 1.9, ICE, .2)
    # the sash of some other king
    f.form(P((3, -84), (9, -83), (2, -66), (-12, -50), (-30 - bl, -38), (-33 - bl, -43), (-17, -55), (-5, -69)), COAT, 3, .24); f.stroke(P((5, -82), (-3, -67), (-15, -52), (-31 - bl, -41)), GOLD[2], .5)
    # medals: the ones that fit
    if p['medals'] > .05:
        r = p['ribbon']; G = [(5.6, -73), (11.6, -73), (2.6, -61), (8.8, -61), (14.8, -61), (-3.4, -50), (3., -49), (9.4, -49)]
        for k, (u, v) in enumerate(G[:int(round(len(G) * p['medals']))]):
            q = at((u, v)); z = (q[0] + r * (1 + .3 * (k % 3)), q[1] + 6.4); f.slab([(q[0] - 2.2, q[1]), (q[0] + 2.2, q[1]), (z[0] + 1.6, z[1] - 1), (z[0] - 1.6, z[1] - 1)], (ICE, COAT, WOOL, COAT, ICE, WOOL, WOOL, COAT)[k], .72, .3)
            if k % 3 == 1: f.form([(z[0] + 3.4 * math.cos(g) * (1 if n % 2 else .5), z[1] + 1.6 + 3.4 * math.sin(g) * (1 if n % 2 else .5)) for n, g in enumerate(np.arange(10) * tau / 10 - tau / 4 + tau / 10)], GOLD, 2, .16, soft=False)
            else: f.orb(z[0], z[1] + 1.6, 2.8, 2.8, GOLD if k % 3 else STEEL, .12); f.flat(np.hypot(X - z[0], Y - z[1] - 1.8) < 1.1, hx(ENAMEL[k % 4]))
    for k, (x, y) in enumerate(p['lost']): f.orb(CX + x, min(GROUND - 1.6, GROUND + y), 2.8, 2.8 if y < -3 else 1.6, GOLD if k % 2 else STEEL, .14)
    if front: far()
    # near arm; its epaulette is an avalanche waiting
    def near():
        w = at(p['w'])
        if p['hold']: t, a = au(sg, sa, -5), at(p['e']); w = au(t, math.atan2(t[1] - a[1], t[0] - a[0]), -5)
        b, d = sleeve((14, -73), p['e'], w, .08, (10.6, 10., 8., 7.6, 5.8)); fist(b, d, .02); ep = P((3, -80), (15, -84), (25, -78), (27, -71), (15, -72), (3, -74)); f.form(ep, GOLD, 4, .10)
        for k in range(8): u = 3 + k * 3.4; q = at((u, -73.6 + abs(k - 3) * .1)); f.limb([q, (q[0] + .5 + p['ribbon'] * .6, q[1] + 8 + (k % 2) * 1.6)], (1.7, .9), GOLD, .02 + .16 * (k % 2), n=9)
        f.stroke(P((6, -78), (15, -80.6), (23, -76)), GOLD[4], .7); q = at((15, -77)); f.orb(q[0], q[1], 2.2, 2.2, ICE, .2)
    if p['hold'] != 3: near()
    face(f, p, at)
    if p['hold'] == 3: near()
    if p['trench'] > .03: trench(f, p['trench'])
    f.p = p; return f
def guard(f, o, r, k, aim, shot, lo):                              # one of the Guard: four inches of discipline
    c, s = math.cos(r), math.sin(r); K = lambda *L: [(o[0] + u * c - v * s, o[1] + u * s + v * c) for u, v in L]; b = -13 * k
    f.form(K((-3.6, 4), (-3.4, b + 7), (0, b + 5.4), (3.4, b + 7), (3.6, 4)), COAT, 3, lo); f.stroke(K((-3, b + 8), (2.6, 4)), FUR[3], .6)
    q = K((-.4, b + 3.2))[0]; f.orb(q[0], q[1], 3., 3., SKIN, .12 + lo); f.flat((np.abs(X - q[0] + 1.4) < .55) & (np.abs(Y - q[1] + .1) < .9), SKIN[0]); f.flat((np.abs(X - q[0] - .8) < .55) & (np.abs(Y - q[1] + .1) < .9), SKIN[0]); f.flat((np.abs(X - q[0] + .6) < 2.) & (np.abs(Y - q[1] - 1.7) < .5), FUR[4])     # he has let his moustache grow, like the General
    f.form(K((-3.4, b + 1.6), (-3.8, b - 5), (0, b - 7), (3.8, b - 5), (3.4, b + 1.6)), LEATHER, 3, .06 + lo); f.flat(np.hypot(X - K((-.6, b - 2.4))[0][0], Y - K((-.6, b - 2.4))[0][1]) < 1.1, GOLD[3])
    g = r - 1.75 * (1 - aim) + math.pi * aim + (0 if aim > .5 else 0); h = K((-1.5 - 3.6 * (1 - aim), b + 8))[0]; g = (-1.62 + r) * (1 - aim) + (-math.pi + .10 + r) * aim; u, v = math.cos(g), math.sin(g)
    f.stroke([(h[0] - u * 5, h[1] - v * 5), (h[0] + u * 3, h[1] + v * 3)], GOLD[1], 1.3, np.ones((H, W), bool)); f.norim |= f.stroke([(h[0] + u * 2, h[1] + v * 2), (h[0] + u * 12, h[1] + v * 12)], STEEL[2], .9, np.ones((H, W), bool)); f.norim |= f.stroke([(h[0] + u * 12, h[1] + v * 12), (h[0] + u * 17, h[1] + v * 17)], STEEL[4], .7, np.ones((H, W), bool)); q = K((-2.4, b + 8))[0]; f.orb(q[0], q[1], 1.5, 1.5, FUR, .2)
    f.muzzle.append((h[0] + u * 17, h[1] + v * 17, g))
def face(f, p, at):
    z0 = at((-14 + p['head'][0], -82 + p['head'][1])); hr = p['head'][2] + .010 * p['lean']; hc, hs = math.cos(hr), math.sin(hr)      # the head keeps its shape whatever becomes of the rest
    Q = lambda *L: [(z0[0] + (q[0] + 14) * hc - (q[1] + 82) * .96 * hs, min(GROUND + .6, z0[1] + (q[0] + 14) * hs + (q[1] + 82) * .96 * hc)) + tuple(q[2:]) for q in L]; ht = about((-14, -92), p['hat'][2], (p['hat'][0], p['hat'][1] - 5.6)); T = lambda *L: Q(*[ht(q) for q in L]); j = 7 * p['jaw']; mu = p['mus']
    # a collar of fur up to the ears
    f.form(Q((-28, -78), (-33, -73), (-28, -69), (-22, -66), (-14, -68), (-6, -65), (2, -68), (9, -68), (12, -74), (10, -82), (2, -86), (-20, -84)), BEAR, 5, .10, .4)
    h = f.form(Q((-25, -98), (-28, -86), (-25, -76), (-17, -71 + j * .7), (-7, -72 + j * .5), (0, -78), (1, -88), (-2, -100)), SKIN, 8, .04, .06)
    if j > 1: m = ring(Q((-23, -78), (-22, -73 + j), (-15, -71 + j), (-9, -74 + j * .7), (-9, -79))); f.flat(m & f.solid, LEATHER[0]); f.teeth(Q((-22, -78))[0], Q((-10, -78))[0], 5, 2.4, FUR, .8)
    # whiskers down the cheek
    f.form(Q((-5, -94), (1, -95), (5, -87), (4, -76), (-2, -69), (-8, -70), (-3, -78), (-4, -87)), FUR, 3, .02, .3); [f.stroke(Q((a, -90), (a + 1.4, -82), (a - 2.6, -73)), FUR[1], .5) for a in (-1.6, 1.6)]
    e = p['eyes']
    for x, w, sl in ((-23.4, 3.1, .5), (-10.8, 3.9, -.42)):
        q = Q((x, -89.8))[0]; f.flat((np.hypot((X - q[0]) / (w + .8), (Y - q[1]) / 4.2) < 1) & h, SKIN[0])
        if e > .1: f.eye(q[0], q[1], w, 3.5, EYE, e, sl * (.5 + p['brow']) + p['head'][2] * .7, SKIN[0], look=(-.8, .3), cut=h); f.flat((np.abs(X - q[0] + 1.) < .7) & (np.abs(Y - q[1] - .1) < 1.2 * e) & h, SKIN[0])
        else: f.stroke([(q[0] - w, q[1]), (q[0] + w, q[1] + .5)], SKIN[3], .7, h)
    q = Q((-10.8, -89.4))[0]; r = np.hypot(X - q[0], Y - q[1]); f.flat(np.abs(r - 5.2) < .6, GOLD[3]); f.flat((np.abs(r - 5.2) < .6) & (Y > q[1] + 1), GOLD[2]); z = Q((-3, -72))[0]; f.stroke([(q[0] + 4, q[1] + 3), (q[0] + 7.4, q[1] + 10), (z[0] + 1, z[1] + 6 + p['ribbon'])], GOLD[2], .5)      # the monocle has its own chain
    b = 2.4 * p['brow']; f.form(Q((-32, -96.6 - b * .3), (-26, -96.8 + b * .4), (-18.4, -92 + b), (-18.4, -89.2 + b), (-25, -92.6 + b * .5), (-30, -94.6)), FUR, 2, .14); f.form(Q((-17.6, -90.6 + b), (-11, -96 + b * .4), (-2, -98 - b * .5), (1, -96 - b * .4), (-4, -93.6 - b * .3), (-11, -92.2 + b * .4), (-16.6, -87.6 + b)), FUR, 2, .14)
    # nose, red since the first campaign, and the moustache: two frozen waterfalls
    for sd, tip, body in ((-1, (-49, -86 - 7 * mu), ((-20, -82), (-28, -84.6 - mu), (-38, -83 - 4 * mu), (-49, -87 - 7 * mu, 1), (-41, -77.4 - 4 * mu), (-32, -73.6 - 2 * mu), (-22, -76))), (1, (11, -84 - 7 * mu), ((-18, -82), (-10, -83 - mu), (0, -80.6 - 4 * mu), (12, -84.6 - 7 * mu, 1), (5, -75 - 4 * mu), (-5, -72 - 2 * mu), (-16, -75.6)))):
        for k in range(4):                                         # icicles that hang from it
            u = (-24.6 - 5. * k) if sd < 0 else (-14 + 5. * k); v = -76 + (0, .6, -1.8, -4.6)[k] - mu * (k + .5); L = (7, 10, 7.5, 5.)[k]; q = Q((u, v))[0]; f.form([(q[0] - 1.9, q[1] - 1), (q[0] + 1.9, q[1] - 1), (q[0] + .2 + p['ribbon'] * .5, q[1] + L, 1)], ICE, 2, .16)
        m = f.form(Q(*body), FUR, 5, .10, .16)
        for a, b2, c in (((-22, -80), (-31, -80.6 - 2 * mu), (-44, -84 - 6 * mu)), ((-22, -77.6), (-31, -76.8 - 2 * mu), (-40, -79.4 - 4 * mu))): f.stroke(Q(*[(z if sd < 0 else (-38 - z[0], z[1] + 1)) for z in (a, b2, c)]), FUR[1], .6, m)
    f.form(Q((-18.6, -88.4), (-22, -86.6), (-26.8, -83), (-26, -79), (-20, -77.6), (-15.4, -79.6), (-15.6, -85)), SKIN, 5, .10); q = Q((-22, -82))[0]; f.flat((np.hypot((X - q[0]) / 4, (Y - q[1] - 1) / 3.2) < 1) & f.solid & (BAYER < .6), COAT[3]); q = Q((-24.6, -85.6))[0]; f.flat(np.hypot(X - q[0], Y - q[1]) < 1.2, SKIN[4])
    # the hat: a tower with its garrison
    f.muzzle = []; order = (2, 1, 0); base = T((-24, -107), (-13.4, -107.6), (-2.6, -107))
    bk = f.form(T((-28, -109), (-15, -111.6), (2, -109), (0, -104), (-26, -104)), ICE, 3, -.32)
    for k in order:
        if p['up'][k] > .1: guard(f, base[k], p['hat'][2] + p['head'][2], p['up'][k], p['aim'][k], k in p['shot'], .04)
    if p['flag'] > .05:
        a, c = T((3, -105), (5 + 2 * p['ribbon'], -105 - 30 * p['flag'])); f.stroke([a, c], GOLD[1], 1., np.ones((H, W), bool)); z = 3 * p['ribbon']; f.form([c, (c[0] + 7, c[1] + 1 + z * .3), (c[0] + 16, c[1] - 1 + z), (c[0] + 15, c[1] + 10 + z), (c[0] + 7, c[1] + 10 + z * .3), (c[0] - .6, c[1] + 11)], FUR, 3, .16)
    d = f.form(T((-25, -94), (-27, -98), (-31, -107, 1), (-14, -105.4), (5, -107, 1), (1, -98), (-1, -94), (-13, -92)), WOOL, 8, .02, .3)
    f.limb(T((-30, -106), (-22, -99.6), (-13, -97), (-5, -99.6), (4, -106)), (1.3, 1.3), GOLD, .12, n=40); q = T((-14.4, -98.6))[0]
    f.orb(q[0], q[1], 5.6, 5.6, GOLD, .06); [f.stroke([(q[0] + 4 * math.cos(g), q[1] + 4 * math.sin(g)), (q[0] - 4 * math.cos(g), q[1] - 4 * math.sin(g))], WOOL[0], .55) for g in (p['hat'][2] + .3, p['hat'][2] + 1.35, p['hat'][2] + 2.4)]
    L = [(-32.5, -105.6), (-32.5, -114), (-27, -114), (-27, -109.6), (-21.4, -109.4), (-21.4, -114), (-15.6, -114), (-15.6, -109), (-10, -109.2), (-10, -114), (-4.2, -114), (-4.2, -109.4), (1.2, -109.6), (1.2, -114), (6.6, -114), (6.6, -105.6), (-13, -103.6)]; m = f.form(T(*L), ICE, 3, .06, .12, soft=False)
    for a, b2 in (((-32, -109.2), (6, -109.2)), ((-24, -109), (-24, -105)), ((-13, -109), (-13, -104)), ((-2, -109), (-2, -105))): f.stroke(T(a, b2), ICE[1], .5, m)
    f.form(T((-31.4, -92), (-26, -95.6), (-13, -96.4), (0, -95.4), (3, -92.6), (-6, -92), (-14, -90.6), (-24, -89.4)), LEATHER, 3, .06); f.stroke(T((-28, -92), (-20, -93.6), (-12, -94)), LEATHER[3], .8); f.stroke(T((-26, -95), (-13, -96), (0, -95)), GOLD[2], .8)
def trench(f, k):                                                  # Digging In: four courses of snow, laid while she blinked
    rows = 5; h = 50 * k
    for j in range(rows):
        y = GROUND + .5 - h * (j / rows); y1 = GROUND + .5 - h * ((j + 1) / rows); n = 5; w = 98 - 4 * j; x0 = CX - 84 + 2 * j; bw = w / n
        for i in range(-1, n + 1):
            a = max(x0, x0 + bw * (i + .5 * (j % 2))); b = min(x0 + w, x0 + bw * (i + 1 + .5 * (j % 2)))
            if b - a < 4: continue
            f.form([(a, y), (a, y1), (b, y1), (b, y)], FUR if (i * 3 + j * 5) % 4 else ICE, 4, -.04 - .05 * (i > 2) + .04 * ((i + j) % 2), .18, soft=False)
    if k > .5:
        L = [(CX - 82 + 10.4 * i, GROUND - h - (2.6 if i % 2 else .6)) for i in range(10)]; f.limb(L, (4.4, 4.8, 4.6, 5., 4.2), FUR, .16, n=70)
        for x, l in ((-76, 9), (-62, 6), (-30, 8), (-14, 11), (2, 6)): f.form([(CX + x - 2, GROUND - h + 3), (CX + x + 2, GROUND - h + 3), (CX + x + .2, GROUND - h + 4 + l, 1)], ICE, 2, .16)
def idle(i):
    t, b, l, l2, l3 = sway(i); g = lambda k: max(0., 1 - abs(i - k) / 1.6); hum = {13: .5, 14: 1., 15: .3, 16: .9, 17: .4}.get(i, 0)           # his moustache says «hum», and the hat jumps
    return figure(sq=1 + .012 * b, lean=.7 * l, belly=1.1 * b, head=(.3 * l2, -.4 * b, .015 * l2), hat=(0, -1.6 * hum, .02 * l3), mus=.12 * l2 + .5 * hum, brow=.3 + .5 * hum, up=tuple(1 + .05 * l2 + .32 * g(6 + 2.4 * k) - (.25 if i in (14, 16) else 0) for k in range(3)), eyes={3: .45, 4: .05, 5: .5}.get(i, .8), hem=1.6 * l3, ribbon=.8 * l2, glint=(i - 18) / 5 if 18 <= i <= 23 else -1.,
                  e=(31 + .6 * b, -55 - .3 * b), w=(17 + .3 * b, -42), e2=(-38 - .4 * b, -62 - .3 * b))
DUCK = (.45, .5, .4)
RAISE = dict(hold=1, w2=(6, -108), e2=(-14, -98), e=(36, -90), sa=-.95, gr=2.)
SLASH = dict(hold=2, x=-30, lean=-24, sq=.90, wide=1.04, w2=(-54, -46), e2=(-42, -60), e=(-6, -50), sa=2.62, gr=2., f1=(16, 0), f2=(-24, 0), head=(-3, 3, -.12), hat=(-2, 1, -.12), jaw=.9, brow=1.2, eyes=1., belly=-2)
AT = steps(BASE, None, dict(hold=1, lean=5, sq=.96, w2=(-37, -62), e2=(-32, -58), e=(22, -52), sa=1.95, gr=3., head=(1, 1, .04), brow=.8, mus=-.2, up=(.9, .8, .9), hem=-1, ribbon=-1), dict(RAISE, lean=9, sq=.98, w2=(-2, -100), sa=-1.7, head=(2, 0, .06), hat=(1, 0, .04), brow=1.1, jaw=.3, mus=.3, up=DUCK, hem=-2.5, ribbon=-2, belly=1), dict(RAISE, lean=14, sq=1.03, x=4, sa=-.55, head=(2, -1, .10), hat=(2, 0, .08), jaw=.7, mus=.6, up=(.3, .35, .3), hem=-4, ribbon=-2.4, belly=2.5, f2=(-20, 6)),
    dict(SLASH, x=-20, y=4, lean=-13, sq=1.05, wide=.98, w2=(-42, -92), e2=(-40, -74), e=(-8, -74), sa=-2.7, head=(-2, 0, -.05), hat=(2, -3, .08), jaw=1., mus=1.2, hem=6, ribbon=3, up=(.3, .35, .3), f1=(17, 3), f2=(-30, 8)), dict(SLASH, hem=4, ribbon=2, mus=.6, up=(.2, .25, .2)), dict(SLASH, lean=-21, sq=.93, hem=1, ribbon=-1, mus=-.1, jaw=.4, hat=(-1, 0, -.06), up=(.5, .4, .6)),
    dict(x=-18, lean=-10, sq=.97, wide=1.01, w2=(-46, -56), e2=(-38, -58), e=(8, -50), sa=2.25, head=(-1, 1, -.05), hat=(0, 0, 0), jaw=.1, brow=.8, f1=(12, 3), f2=(-18, 0), hem=-2, ribbon=-1.6, mus=-.2, up=(.8, .7, .9), belly=0), dict(x=-7, lean=-3, sq=.99, wide=1., w2=(-42, -64), e2=(-37, -60), e=(24, -52), sa=1.86, gr=5., head=(0, 0, 0), hem=-1.4, ribbon=1, f1=(10, 0), f2=(-15, 2), up=(1, .9, 1)), dict(BASE, x=-1, sa=1.62, gr=10, w=(20, -43), brow=.5, hem=-.6, ribbon=.6))
def crack(f, x, R, seed=3): f.glow(blast(x, GROUND - R * .5, R, 1.1, seed, .8) * (~grow(f.solid)), ICE)
def attack(i):
    f = idle(0) if i == 0 else figure(**{**AT[i], 'glint': {2: .3, 3: .7, 6: .5}.get(i, -1.)})
    if i == 4: sweep(f, CX - 44, GROUND - 74, 92, 5.4, 3.55, 17, 1.)
    if i == 5: sweep(f, CX - 48, GROUND - 58, 94, 4.4, 2.75, 14, .75); crack(f, CX - 148, 24); dust(f, CX - 144, GROUND - 1, 9, 34, 1.1, 2, FUR[:4]); sparks(f, [(CX - 146 + math.cos(k * .8 + 3) * (26 + 6 * (k % 3)), GROUND - 12 - abs(math.sin(k * .8)) * (24 + 5 * (k % 2)), 1.2) for k in range(8)], ICE)
    if i == 6: dust(f, CX - 142, GROUND - 2, 9, 40, .7, 2, FUR[:4])
    return f
UPW = dict(hold=0, w2=(-37, -112), e2=(-34, -88), gr=2.)
HV = steps(BASE, None, dict(lean=5, sq=.94, wide=1.03, head=(1, 2, .05), brow=1., mus=-.4, w2=(-40, -58), e2=(-32, -56), gr=5., sa=1.8, up=DUCK, hem=-1.6, belly=1), dict(UPW, lean=6, sq=1.01, head=(1, -1, .08), sa=-2.1, jaw=.6, mus=.5, up=(1.1, 1.1, 1.1), aim=(.0, .0, .0), hem=-2, ribbon=-2, belly=3), dict(UPW, lean=7, sq=1.05, wide=1., w2=(-36, -118), sa=-1.45, head=(1, -2, .12), hat=(0, 0, -.06), jaw=1.1, brow=1.3, eyes=1., mus=1., up=(1.3, 1.3, 1.3), aim=(1., 1., 1.), belly=4),
    dict(x=-3, lean=-4, sq=1., w2=(-48, -80), e2=(-38, -72), sa=-3.02, head=(-1, 0, -.04), hat=(0, 0, -.10), shot=(0,), jaw=1.2, mus=.8, belly=-1, hem=2, ribbon=2), dict(x=0, lean=1, hat=(1.5, 0, -.02), head=(0, 0, 0.), shot=(1,), sa=-3.1, w2=(-47, -79), hem=0, ribbon=-1, up=(1., 1.3, 1.3)), dict(x=4, lean=5, hat=(3, 0, .06), head=(1, 0, .06), shot=(2,), sa=-2.8, w2=(-44, -84), up=(1., 1., 1.3), hem=-2, ribbon=-2),
    dict(RAISE, x=-14, y=20, lean=12, sq=1.08, w2=(0, -112), sa=-.4, head=(1, -2, .08), hat=(1, -7, .06), jaw=1.2, eyes=1.1, mus=1.4, up=(.6, .7, .6), aim=(0., 0., 0.), shot=(), hem=6, ribbon=3, f1=(14, -7), f2=(-22, -3), belly=2), dict(SLASH, x=-46, lean=-27, sq=.84, wide=1.08, sa=2.72, w2=(-55, -42), hem=5, ribbon=3, mus=1.4, jaw=1.2, y=0, up=(.15, .2, .15), hat=(-3, 2, -.14)), dict(SLASH, x=-46, lean=-25, sq=.88, sa=2.74, w2=(-54, -44), mus=.4, hem=2, ribbon=-2, up=(.2, .3, .2)), dict(SLASH, x=-44, lean=-22, sq=.92, mus=-.2, jaw=.4, hem=-1, ribbon=-1, w2=(-53, -47), up=(.6, .5, .7), hat=(-1, 0, -.06)),
    dict(x=-28, y=3, lean=-10, sq=.98, wide=1.01, w2=(-46, -58), e2=(-38, -58), e=(8, -50), sa=2.2, head=(-1, 1, -.05), hat=(0, -2, .03), jaw=.1, brow=.8, f1=(12, 2), f2=(-18, 1), hem=-3, ribbon=-1.6, up=(.9, .8, 1.), belly=0), dict(x=-11, y=0, lean=-3, sq=.98, wide=1., w2=(-42, -64), e2=(-37, -60), e=(24, -52), sa=1.86, gr=5., head=(0, 0, 0), hat=(0, 0, 0.), hem=-1.4, ribbon=1, f1=(10, 0), f2=(-15, 3), up=(1, .9, 1)), dict(BASE, x=-2, sa=1.62, gr=10, w=(20, -43), brow=.5, hem=.8, ribbon=.6))
def heavy(i):
    f = idle(0) if i == 0 else figure(**{**HV[i], 'glint': {3: .5, 7: .6, 9: .4}.get(i, -1.)})
    for k in HV[i]['shot']:                                        # the salute of the Guard. It is always loaded
        x, y, g = f.muzzle[2 - k]; q = 118 - 14 * k; f.glow(np.maximum(jet(x, y, g, 34, 9, .1 * i, 0, 1.2, .2), blast(x - 4, y, 9, 1., k, 1.)), EYE); u = X < x - 26; w = np.abs(Y - y - (x - X) * .16) < .9; f.glow(np.where(u & w & (X > x - q) & (noise(X * .16, Y * 0, k + 3) > .3), .75, 0), EYE); f.glow(blast(x - q, y + q * .16, 13, 1., k + 2, 1.), ICE); f.smoke([(x - 10, y - 3, 5, 1.), (x - 17, y - 1, 4, 1.), (x - 4, y - 7, 4, 1.)], FUR[:4], seed=k)
    if i in (5, 6): x, y, g = f.muzzle[0]; f.smoke([(x - 12 - 5 * j, y - 12 - 4 * (j % 2) - 3 * (i - 5), 5.5 - j * .6, 1.) for j in range(4)], FUR[:4], seed=i)
    if i == 7: dust(f, CX - 6, GROUND - 1, 7, 34, .9, 3, FUR[:4]); sweep(f, CX - 6, GROUND - 100, 74, 3.6, 5.6, 11, .5)
    if i == 8: sweep(f, CX - 60, GROUND - 62, 108, 5.0, 2.8, 22, 1.); spikes(f, -146, 5, .55, 1); crack(f, CX - 150, 34, 5); dust(f, CX - 130, GROUND - 1, 11, 52, 1.2, 4, FUR[:4])
    if i in (9, 10, 11): spikes(f, -112, 8, (1., .96, .5)[i - 9], 1); dust(f, CX - 140, GROUND - 1, 11, 66, (1.2, .8, .9)[i - 9], 4 + i, FUR[:4])
    if i == 9: crack(f, CX - 196, 26, 7); sparks(f, [(CX - 150 + 17 * math.cos(k * 2.4) * (1 + k * .4), GROUND - 40 - 9 * (k % 5) - 2 * k, 1.2) for k in range(11)], ICE)
    if i == 12: dust(f, CX - 140, GROUND - 1, 8, 60, .5, 6, FUR[:4])
    return f
LOW = dict(sq=.84, wide=1.05, lean=-3, hold=0, sa=1.571, gr=11., w2=(-45, -70), e2=(-38, -62), trench=1., brow=1.1, up=(1.2, 1.2, 1.2), aim=(1., 1., 1.), hat=(0, 0, 0), e=(31, -55), w=(17, -42))
CT = steps(BASE, None, dict(lean=4, sq=.96, brow=.8, w2=(-40, -62), e2=(-34, -58), gr=5., sa=1.75, mus=-.2, up=DUCK, hem=-1), dict(UPW, lean=7, sq=1.03, sa=1.571, w2=(-38, -104), e2=(-36, -84), gr=11., head=(1, -1, .08), jaw=.6, mus=.6, up=(.7, .7, .7), hem=-2.4, ribbon=-2, belly=2), dict(LOW, sq=.88, w2=(-42, -66), trench=.42, jaw=.8, mus=.9, up=(.3, .3, .3), aim=(0., 0., 0.), hem=3, ribbon=2.4, hat=(0, -4, .03)), dict(LOW, sq=.80, trench=1.06, jaw=.1, mus=.2, up=(.7, .8, .7), aim=(.5, .5, .5)), dict(LOW, trench=1., ribbon=-1, eyes=1.1), dict(LOW, sq=.85, eyes=1.1, head=(-3, 0, 0)), dict(LOW, sq=.84, eyes=1.1, head=(2, 0, 0)), dict(LOW, sq=.85, eyes=1.), dict(LOW, sq=.92, wide=1.02, trench=.55, aim=(0., 0., 0.), up=(1, 1, 1), brow=.7, eyes=.8, mus=-.3), dict(BASE, sq=1.02, lean=1, mus=.4, trench=0., brow=.5, hem=1), None)
def cast(i):
    if i in (0, 11): return idle(0)
    f = figure(**CT[i])
    if i in (3, 4): dust(f, CX - 36, GROUND - 1, 11, 58, (1.1, .9)[i - 3], 5, FUR[:4])
    if i == 4: sparks(f, [(CX - 36 + 56 * math.cos(k * .62 + 3.2), GROUND - 26 - 40 * abs(math.sin(k * .62 + .1)), 1.3) for k in range(10)], ICE)
    if 4 <= i <= 8: q = (X - CX + 84) + (Y - GROUND) * .7; w = 24 * (i - 4) + 4; m = f.solid & (Y > GROUND - 56) & (np.abs(X - CX + 36) < 52) & (np.abs(q - w) < 3) & (f.rgb[..., 2] > 150); f.glow(np.where(m, .95, 0), ICE); u = np.hypot((X - CX + 36) / 66, (Y - GROUND) / 74); f.glow(np.where((np.abs(u - 1) < .035) & (Y < GROUND) & (noise(X * .16, Y * .16 + i, 4) > .22), .8 - .1 * abs(i - 6), 0) * (~grow(f.solid)), ICE)
    if i == 9: dust(f, CX - 36, GROUND - 1, 10, 54, .9, 6, FUR[:4])
    return f
HT = steps(BASE, dict(x=7, lean=12, sq=.98, head=(3, -1, .16), hat=(3, -7, .16), jaw=1.2, eyes=.2, brow=-.9, mus=1.6, up=(.4, 1.3, .3), e=(36, -58), w=(24, -50), w2=(-42, -76), e2=(-38, -68), sa=1.9, gr=4., hem=-4, ribbon=-3, belly=-2, lost=((-46, -60), (-54, -50)), medals=.75), dict(x=12, lean=17, sq=.95, head=(4, 0, .22), hat=(5, -9, .24), up=(.2, 1.4, .2), mus=2., w2=(-39, -80), sa=2.15, hem=-6, ribbon=-4, lost=((-58, -62), (-68, -44))), dict(x=11, lean=8, sq=.96, head=(2, 1, .08), hat=(3, -2, .08), jaw=.6, eyes=.4, brow=.2, mus=.6, up=(.4, .8, .4), w2=(-42, -72), sa=1.8, hem=1, ribbon=2, lost=((-64, -40), (-78, -18))), dict(x=7, lean=2, sq=.96, head=(0, 1, 0.), hat=(1, 0, .02), jaw=.2, eyes=.8, brow=1.1, mus=-.4, up=(.8, .7, .9), e=(31, -55), w=(17, -42), w2=(-44, -70), e2=(-38, -62), sa=1.65, gr=9., hem=2, ribbon=2, belly=0, lost=((-68, -1), (-84, -1))), dict(x=4, lean=0, sq=.98, brow=1., mus=-.2, jaw=0., hat=(0, 0, 0), up=(1, .9, 1), gr=11., sa=1.6, w2=(-45, -70), ribbon=-1, hem=1), dict(x=1, sq=1., brow=.6, mus=0., medals=1., lost=(), ribbon=0., hem=0.), None)
def hurt(i): return idle(0) if i == 6 else figure(**HT[i])
def rain(k): return tuple((-6 + (9 + a * 4.6) * (1 if a % 2 else -1) * k ** .7, min(-1., -58 + 5 * (a % 3) - 26 * k * (1.4 - k) + 62 * max(0, k - .25) ** 1.6)) for a in range(7))
FELL = dict(stuck=(-62, -52, 1.72), hold=0)
DT = steps(BASE, dict(HT[0]), dict(HT[1]), dict(x=9, lean=6, sq=1., head=(1, 0, .06), hat=(2, -3, .06), jaw=.9, eyes=1.1, brow=-.9, mus=.8, up=(1., 1.2, 1.), w2=(-44, -72), e2=(-38, -64), sa=1.7, gr=7., hem=1, ribbon=2, medals=.75), dict(FELL, x=8, lean=1, sq=.96, jaw=.6, w2=(-40, -60), e2=(-36, -60), w=(24, -46), hat=(0, 0, 0), mus=0., medals=.4, up=(1.3, 1.1, 1.3), hem=2), dict(x=7, lean=-4, sq=.86, wide=1.04, head=(-1, 2, -.04), hat=(-1, 1, -.05), eyes=.7, brow=-.5, mus=-.6, jaw=.3, w2=(-42, -50), e2=(-36, -58), w=(26, -38), e=(33, -50), medals=.1, up=(.8, .6, .8)), dict(x=6, lean=-6, sq=.68, wide=1.10, head=(-1, 3, -.05), hat=(-1, 4, -.06), eyes=.35, mus=-1., jaw=.1, w2=(-44, -40), w=(32, -30), e=(36, -46), belly=2), dict(x=5, lean=-7, sq=.50, wide=1.15, head=(-1, 4, -.06), hat=(0, 9, .02), eyes=.05, mus=-1.2, w2=(-46, -26), e2=(-38, -44), w=(36, -20), e=(38, -40), belly=3, up=(.2, .2, .2)),
    dict(lean=-7, sq=.40, wide=1.2, hat=(1, 15, .10), mus=-1.3, w2=(-50, -20), w=(38, -14), up=(0., 0., 0.)), dict(sq=.38, wide=1.21, hat=(1, 14, .06), up=(0., .8, 0.), flag=.4), dict(hat=(1, 14.4, .08), up=(.8, 1., .9), flag=1., ribbon=1.4), dict(ribbon=-1.2, flag=1.05), dict(ribbon=1.4, flag=1.), dict(ribbon=-1.2, flag=1.05), dict(ribbon=1.4, flag=1.))
def death(i):
    f = figure(**{**DT[min(i, len(DT) - 1)], 'lost': HT[i]['lost'] if i < 2 else rain(min(2., (i - 2) * .3))})
    if i in (7, 8): dust(f, CX, GROUND - 1, 10, 52, 1.1 if i == 7 else .7, 4, FUR[:4])
    f.gone = {11: .10, 12: .27, 13: .47, 14: .68, 15: .90, 16: 9}.get(i, 0); return f
CLIPS = dict(idle=(idle, 24), attack=(attack, 10), heavy=(heavy, 14), cast=(cast, 12), hurt=(hurt, 7), death=(death, 17)); STRIKES = dict(attack=[5], heavy=[8]); VOICE, LIGHT, BITS = 'commander', EYE, COAT; HEAVY_VOICE = 'colossus_hammer'
