"""El Emperador de Brasas: they poured the crown over his head still melted, and he asked for more. All coal under the ermine; the hem has been burning since the coronation."""
import kit; CANVAS = (404, 222, 240, 200); kit.canvas(*CANVAS)
from kit import *
FUR = ramp('3c3450', '7c7288', 'b9aeb4', 'e2dad2', 'fffaf0'); CHAR = ramp('140d14', '2c1a1e', '54302a', '8a5a40'); COAL = ramp('16081a', '3a142c', '6a2038', 'a03e46', 'dc8468'); GOLD = ramp('45200e', '95561a', 'd89c2c', 'ffd860', 'fffbd4'); CRIM = ramp('160c28', '33204e', '583a7c', '8c68a8'); IRON = ramp('14141f', '383c50', '6a7288', 'a8b0c0', 'e2e8ec'); GEM = ramp('4a0a22', 'b01c3c', 'ff7a80'); FACE = ramp('0b0911', '1b1822', '302b38', '4a4450', '766e78'); SUN = ramp('5c1016', 'b02c1c', 'ee6a22', 'ffb23e', 'ffe88a', 'fffdf0')
PALETTE = FUR + CHAR + COAL + GOLD + CRIM + GEM + FACE + IRON
#  far hand on the sword: s = the fist, sa = where the blade points (radians, down = pi/2), se = its elbow. near hand: w wrist, e elbow, ha its turn. sun: x, y, radius. crown: how far it is from the head, its turn. cape: how high the tail of the mantle floats
BASE = dict(x=0., y=0., lean=0., sq=.93, wide=1., f1=(-24., 0.), f2=(10., 0.), head=(0., 0., 0.), jaw=.0, eyes=.62, brow=0., fire=1., crown=(0., 0., 0.), s=(-55., -65.), sa=1.571, se=(-46., -76.), heat=.35, w=(8., -50.), e=(27., -53.), ha=0., sun=(5., -66., 8.), cape=0., wave=0., t=0., wrap=0., low=0., out=0., held=0, blaze=0., heap=None, bits=())
SEEDS = ((-13, -18), (-2, -21), (9, -19), (14, -8), (3, -11), (-7, -9), (-16, -6), (10, 3), (0, 1), (-9, 4), (14, 12), (4, 11), (-5, 14), (-14, 13), (3, 20), (-7, 22))
def figure(**kw):
    p = dict(BASE); p.update(kw); f = Fig(); at = bend(p['x'], p['y'], p['lean'], p['sq'], p['wide'], 100.); P = lambda *L: [at(q) for q in L]; t = p['t']; live = 1 - p['out']
    G = lambda q: (CX + p['x'] + q[0], min(GROUND + .5, GROUND + q[1])) + tuple(q[2:])
    def lit(pts, wid, k=1., r=SUN, n=36): m, _, q, d = tube(pts, wid, n); f.glow(np.where(m, k * (1.15 - .75 * d), 0), r)
    def spot(q, m): x, y = np.abs(X - .5 - round(q[0])), Y - .5 - round(q[1]); f.flat(((x < .5) & (y > -3.1) & (y < 0) | (x < 1.5) & (y > -.6) & (y < 2.1)) & m, FACE[1])   # an ermine's tail
    # the lining, on the far side
    f.form(P((-26, -90), (-38, -76), (-42, -52), (-40, -26), (-43, -8), (-30, -3), (-14, -8), (-6, -60)), CRIM, 8, -.12); f.stroke(P((-34, -70), (-34, -40), (-36, -8)), CRIM[0], 1.); f.stroke(P((-26, -60), (-25, -30), (-27, -6)), CRIM[0], .9)
    # legs: short, planted, in black plate
    for hip, ft, lo in (((-18, -36), p['f1'], -.06), ((6, -36), p['f2'], .04)):
        h, a = at(hip), G(ft); k = ((h[0] + a[0]) / 2 - 3, (h[1] + a[1]) / 2 - 1); f.limb([h, k, (a[0] + 1, a[1] - 6)], (9.5, 7.4, 5.4), COAL, lo, n=26)
        f.form([(a[0] - 17, a[1] - .5, 1), (a[0] - 9, a[1] - 6), (a[0] - 3, a[1] - 11), (a[0] + 6, a[1] - 10), (a[0] + 8, a[1] - 3), (a[0] + 7, a[1] + .5, 1)], COAL, 4, lo + .1)
        for u in (0, 4, 8): f.stroke([(a[0] - 10 + u, a[1] - 6.5 - u * .4), (a[0] - 8 + u, a[1])], COAL[0], .6)
        f.stroke([(a[0] - 16, a[1] - 1), (a[0] + 6, a[1] - 1)], GOLD[2], .8); f.limb([(a[0] - 5, a[1] - 11.5), (a[0] + 7.5, a[1] - 11)], (1.7, 1.7), GOLD, .05, n=10)
        f.form([(k[0] - 8, k[1] - 1), (k[0] - 5, k[1] - 7), (k[0] + 3, k[1] - 7), (k[0] + 5, k[1]), (k[0] - 1, k[1] + 6, 1)], GOLD, 3, lo + .02); lit([(k[0] - 2.4, k[1] - 4), (k[0] - 2, k[1] + 1)], (1.2, .8), .9 * live)
    # the barrel of the chest
    m = f.form(P((-37, -74), (-31, -87), (-12, -93), (8, -90), (18, -76), (17, -56), (12, -41), (-4, -37), (-22, -38), (-34, -48), (-39, -62)), COAL, 15, .02, .08, 2)
    f.stroke(P((-20, -90), (-24, -66), (-20, -42)), COAL[0], 1., m); f.stroke(P((-18.4, -90), (-22.4, -66), (-18.4, -42)), COAL[4], .6, m)
    for a, b, c in (((-37, -58), (-22, -52), (14, -57)), ((-35, -50), (-20, -45), (13, -49))): f.stroke(P(a, b, c), COAL[0], .9, m); f.stroke([(x, y + 1.4) for x, y in P(a, b, c)], COAL[3], .55, m)
    for L, s in ((((-34, -76), (-29, -72), (-31, -67), (-26, -62)), 0), (((-14, -82), (-10, -76), (-13, -70), (-7, -66), (-9, -60)), 1), (((-29, -72), (-24, -72)), 2), (((4, -84), (6, -76), (12, -72)), 3)): lit(P(*L), (1.1, 1.3, .9, .4), live * (.62 + .3 * math.sin(tau * (t + s * .23))), n=26)
    f.stroke(P((-37, -73), (-31, -84), (-14, -89), (6, -87)), GOLD[2], 1.1, m)
    # belt, and the plates that hang from it over the crimson skirt
    f.form(P((-32, -41), (-20, -36), (0, -35), (14, -40), (16, -26), (10, -20), (-6, -17), (-22, -19), (-34, -24)), CRIM, 6, .04)
    for x0, x1, y in ((-33, -23, -22), (-22, -10, -18), (-9, 3, -18), (4, 14, -21)): f.form(P((x0 + 1, -41 + abs(x0 + 10) * .02), (x1, -41), (x1 + .6, y - 5), ((x0 + x1) / 2, y, 1), (x0, y - 5)), COAL, 3, .10); f.stroke(P((x0 + .8, y - 5.4), ((x0 + x1) / 2, y - 1.4), (x1 - .4, y - 5.4)), GOLD[2], .8); q = at(((x0 + x1) / 2, -30)); f.orb(q[0], q[1], 1.5, 1.5, GOLD, .15)
    f.limb(P((-35, -44), (-20, -39), (0, -38), (15, -43)), (3.2, 3.4, 3.4, 3.), GOLD, .0, lambda q, d: .12 * (np.sin(q * 60) > 0)); q = at((-19, -40)); f.orb(q[0], q[1], 6.2, 5.6, GOLD, .08); f.flat(np.hypot((X - q[0]) / 3.6, (Y - q[1]) / 3.2) < 1, COAL[0]); f.glow(np.where(np.hypot((X - q[0]) / 3.4, (Y - q[1]) / 3) < 1, live * (.75 + .2 * math.sin(tau * t * 2)), 0), SUN)
    def sword():
        hx_, hy_ = at(p['s'])[:2]; a = p['sa']; c, s = math.cos(a), math.sin(a); Q = lambda *L: [(hx_ + u * c - v * s, hy_ + u * s + v * c) + tuple(z) for u, v, *z in L]; g = p['heat']; n = 63
        b = f.form(Q((6, -5), (20, -4.6), (30, -6.2), (48, -6), (56, -4), (n, 0, 1), (56, 4), (48, 6), (30, 6.2), (20, 4.6), (6, 5)), IRON, 3, .10, soft=True); u = (X - hx_) * c + (Y - hy_) * s; v = -(X - hx_) * s + (Y - hy_) * c
        f.stroke(Q((8, 0), (46, 0)), IRON[0], 1.1, b); k = np.clip((u - 58 + 62 * g) / 26, 0, 1) * (.72 + .5 * g + .25 * noise(X * .3, Y * .3 - t * 6, 5)) * (1 - .35 * (np.abs(v) < 1.2)); f.glow(np.where(b & (k > .12), k, 0), SUN)
        f.form(Q((3.5, -13, 1), (7, -11), (5.6, 0), (7, 11), (3.5, 13, 1), (1.4, 5), (1.4, -5)), GOLD, 3, .05); f.limb(Q((-9, 0), (3, 0)), (2.2, 2.2), CRIM, .2, lambda q, d: .2 * (np.sin(q * 26) > 0), n=12); z = Q((-11, 0))[0]; f.orb(z[0], z[1], 4., 4., GOLD, .1); f.flat(np.hypot(X - z[0], Y - z[1]) < 1.8, GEM[1])
        for k in range(3):
            if g > .75: z = Q((26 + 13 * k, -5))[0]; f.glow(tongue(z[0], z[1] + 2, 9 + 8 * g + 3 * math.sin(tau * (t * 2 + k * .3)), 4.4, 3, t * 2 + k * .3) * 1.1 * (~f.solid), SUN)
    def fararm():
        s0, e, w = at((-27, -83)), at(p['se']), at(p['s']); f.limb([s0, e, w], (7.6, 6.2, 4.4), COAL, -.02, n=30); q = curve([s0, e, w], .78); f.limb([curve([s0, e, w], .62), q], (6.4, 5.2), GOLD, -.04, n=12)
    def fist(w, lo): f.form([(w[0] - 6, w[1] - 3), (w[0] - 3, w[1] - 6), (w[0] + 4, w[1] - 5.4), (w[0] + 6, w[1] + 1), (w[0] + 3, w[1] + 5.4), (w[0] - 4, w[1] + 5)], COAL, 3, lo); [f.stroke([(w[0] - 5.4 + k * 3, w[1] - 2.6), (w[0] - 5 + k * 3, w[1] + 3.6)], COAL[0], .6) for k in range(3)]
    raised = p['s'][1] < -84
    if raised: fararm(); sword(); fist(at(p['s']), .12)
    # the near arm: a gauntlet that comes out of the mantle, and a sun for an orb
    hd = about((-14, -90), p['head'][2], p['head'][:2], 1.17); Q = lambda *L: P(*[hd(q) for q in L]); cr = about((-14, -119), p['crown'][2], (p['crown'][0], p['crown'][1] - 6.4)); K = lambda *L: Q(*[cr(q) for q in L]) if p['low'] < 1 else P(*[cr(q) for q in L])
    nup = p['w'][1] < -84 and not p['held']; W0 = K((7, -119))[0] if p['held'] else at(p['w']); S0, E0 = at((20, -75)), at(p['e']); a = math.atan2(W0[1] - E0[1], W0[0] - E0[0]) + p['ha']; ca, sa = math.cos(a), math.sin(a); N = lambda *L: [(W0[0] + u * ca - v * sa, W0[1] + u * sa + v * ca) + tuple(z) for u, v, *z in L]
    def neararm():
        f.limb([S0, E0, W0], (7.4, 7., 4.6), COAL, .04, n=34); q = curve([S0, E0, W0], .56), curve([S0, E0, W0], .88); f.limb([q[0], q[1]], (7.4, 5.4), GOLD, .02, n=14); f.stroke([curve([S0, E0, W0], .66), curve([S0, E0, W0], .8)], GEM[1], 1.2)
        f.form([(S0[0] - 10, S0[1] + 1), (S0[0] - 6, S0[1] - 8), (S0[0] + 5, S0[1] - 8), (S0[0] + 10, S0[1] + 1), (S0[0] + 8, S0[1] + 8), (S0[0] - 7, S0[1] + 8)], COAL, 5, .1); f.stroke([(S0[0] - 8, S0[1] + 6), (S0[0], S0[1] + 7.6), (S0[0] + 8, S0[1] + 6)], GOLD[3], 1.)
    def sunhand():
        if p['sun'] and p['sun'][2] > .5:
            x, y = at(p['sun'][:2]); r = p['sun'][2]; an = np.arctan2(Y - y, X - x); d = np.hypot(X - x, Y - y) / r; ray = 1.3 + 1.6 / r + (.02 + 2 / r) * np.sin(an * 9 + tau * t * 2) * (r < 13) + .5 * noise(np.cos(an) * (2 + r * .13) + 9, np.sin(an) * (2 + r * .13) + t * 5, 4) - .12
            f.flat((d < 1.18) & f.solid, SUN[0]); f.glow(np.where(d < 1, 1.12 - .62 * d ** 2 + .3 * (noise(X * (.12 + 1.3 / r) + t * 4, Y * (.12 + 1.3 / r), 6) - .5), np.where((d < ray), .52 - .36 * (d - 1) / .5, 0)), SUN)
        f.form(N((-3, -4), (2, -5.4), (7, -3), (8, 3), (3, 5.4), (-3, 4)), COAL, 3, .10)
        for k, (u, v) in enumerate(((4, -5), (8, -2.6), (9, 1.4), (6, 5))): f.limb(N((u * .7, v * .8), (u * 1.3 + 1, v * 1.1), (u * 1.5 + 1.4, v * 1.1 + (-2 if p['held'] else 4.6 if k % 2 else 3.8))), (2.1, 1.8, 1.1), COAL, .16, n=14)
    if nup: neararm(); sunhand()
    # the mantle: ermine outside, and its tail floats in the heat of its own fire
    cp, wv = p['cape'], p['wave']; T = lambda x, y, k: (x + wv * 3 * k + p['x'] * 0, y - cp * 16 * k - wv * 2.4 * k)
    hem = [T(24, -1, 0), T(42, -1, .1), T(58, -5, .3), T(80, -1 - 3 * cp, .5), T(88, -13, .7), T(103, -17, .9), T(103, -32, .95), T(115, -47, 1.15), T(104, -60, 1.1), T(88, -56, .9)]
    ed = P(*hem); WR = p['wrap']; front = [(16, -8), (13 - 28 * WR, -30), (17 - 42 * WR, -54), (8 - 26 * WR, -74), (-4 - 8 * WR, -88)]
    M = f.form(P((0, -96), (18, -97), (33, -87), (42, -69), (55, -56), (72, -52)) + ed[::-1] + P(*front), FUR, 14, .06, .10, 4)
    for L, w in ((((26, -88), (30, -62), (46, -32), (72, -22)), 1.2), (((18, -84), (22, -54), (34, -24), (50, -10)), 1.2), (((34, -78), (46, -52), (66, -40), (90, -42)), 1.1), (((14, -60), (16, -34), (22, -8)), 1.)): L = [(x + (wv * 2 + 0) * max(0, (x - 30) / 60), y - cp * 16 * max(0, (x - 40) / 60)) for x, y in L]; f.stroke(P(*L), FUR[1], w, M); f.stroke([(x + 1.8, y + .4) for x, y in P(*L)], FUR[4], .8, M)
    for x, y in ((24, -70), (34, -58), (24, -44), (42, -42), (30, -28), (54, -34), (44, -20), (66, -36), (62, -20), (34, -12), (80, -32)):
        q = at((x + wv * 2 * max(0, (x - 30) / 60), y - cp * 16 * max(0, (x - 40) / 60))); spot(q, M)
    _, _, _, d = tube([q[:2] for q in ed], (14, 14), 60); d = d * 14 + 5 * (noise(X * .24, Y * .24, 12) - .5); z = M & (d < 13); f.ink(z & (d < 11), CHAR, np.clip((d - 3) / 9, 0, .99)); f.flat(M & (d < 4.6), CHAR[0]); f.glow(np.where(M & (d < 4.2) & (d > .2), live * (1.05 - d * .16) * (.65 + .5 * noise(X * .3, Y * .3 - t * 5, 6)), 0), SUN)
    if live > .15:
        hot = np.zeros((H, W)); n = 26
        for k in range(n):
            u = k / (n - 1); q = curve([z[:2] for z in ed], u); r1 = ((k * 7) % 11) / 10; h = (6 + 15 * u ** .8 * (.45 + .75 * r1)) * live * (1 + .24 * math.sin(tau * (t * 2 + k * .37))); a = at((58, -34)); l = math.hypot(a[0] - q[0], a[1] - q[1]) or 1; hot = np.maximum(hot, tongue(q[0] + (a[0] - q[0]) / l * 4, min(GROUND - 1, q[1] + (a[1] - q[1]) / l * 4 + 1), h + 3, (3.4 + 2.6 * u * (.5 + .5 * r1)) * live ** .5, 4 + 5 * u + 3 * wv, t * 2 + k * .31))
        f.glow(hot * (~f.solid | M & (d < 3.4 + 7 * (Y > GROUND - 12))) * (Y < GROUND + 1), SUN)
    # the collar: a whole beast of white fur
    C = [(-41, -76), (-45, -83), (-40, -91), (-30, -97), (-14, -96), (4, -100), (20, -99), (34, -90), (41, -78), (37, -72), (31, -76, 1), (27, -68), (20, -73, 1), (14, -66), (7, -73, 1), (-1, -68), (-7, -76, 1), (-14, -70), (-20, -78, 1), (-27, -72), (-32, -78, 1), (-37, -72)]
    def collar():
        c = f.form(P(*C), FUR, 10, .10, .12, 7)
        for x, y in ((-37, -83), (-26, -86), (-24, -77), (-12, -80), (-1, -76), (2, -88), (12, -80), (16, -92), (24, -82), (33, -80)): q = at((x, y)); spot(q, c)
        for a, b in (((-32, -92), (-35, -86)), ((-18, -92), (-19, -85)), ((8, -94), (8, -87)), ((22, -92), (26, -87)), ((-6, -82), (-6, -77)), ((18, -78), (19, -73))): f.stroke(P(a, b), FUR[1], .7, c)
    if not nup: neararm()
    if not raised: fararm()
    collar()
    if not raised: sword(); fist(at(p['s']), .12)
    # the head: coal, and very pleased. The gold has never finished running down
    j = p['jaw'] * 6
    if p['low'] < 1:
        f.form(Q((-24, -92), (-20, -80), (-6, -80), (3, -90), (-4, -104)), FACE, 4, -.16)
        h = f.form(Q((-32, -112), (-29, -120), (-16, -123), (-4, -120), (2, -111), (1, -99), (-3, -90 + j * .4), (-9, -83 + j), (-19, -80.6 + j), (-27, -84 + j), (-32, -94)), FACE, 9, .05, .16, 3)
        c0 = Q((-14, -100))[0]; r0 = -(p['head'][2]); a, b = (X - c0[0]) * math.cos(r0) - (Y - c0[1]) * math.sin(r0), (X - c0[0]) * math.sin(r0) + (Y - c0[1]) * math.cos(r0); D = np.stack([np.hypot(a - u, (b - v) * 1.1) for u, v in SEEDS]); o = np.sort(D, 0); g = o[1] - o[0]; w = np.argmin(D, 0)
        f.ink(h & (g > 1.5), FACE, relief(h, 9) + .02 + .13 * ((w * 5) % 4 - 1.5) / 1.5 + .012 * (o[0] * 0 - (a * .5 + b * .8) % 7)); f.flat(h & (g <= 1.5), FACE[0]); f.glow(np.where(h & (g < 1.1), live * np.clip(.12 + .5 * noise(a * .16 + 3, b * .16, 14) ** 1.3 + .10 * math.sin(tau * t * 2), 0, .6), 0), SUN)
        f.form(Q((-1, -110), (4.6, -113), (7, -107), (2, -101), (-1, -102)), FACE, 2, .10); f.stroke(Q((1, -109), (4, -109), (2, -104)), FACE[0], .7)
        if j > 1: f.flat(ring(Q((-30, -92, 1), (-26, -86 + j * .9), (-18, -83.6 + j), (-9, -87 + j * .7), (-4, -94, 1), (-18, -91.6))), COAL[0]); f.glow(np.where(ring(Q((-28.6, -90.6), (-25, -86.6 + j * .8), (-18, -85 + j * .9), (-10, -88 + j * .6), (-7, -92), (-18, -90))), live * (.16 + .42 * noise(X * .3, Y * .3 - t * 8, 3)), 0), SUN); f.teeth(Q((-28, -92))[0], Q((-7, -93.4))[0], 6, 3.8, GOLD, .9); f.teeth(Q((-24, -86.6 + j * .85))[0], Q((-11, -87.4 + j * .75))[0], 4, -2.6, GOLD, .75)
        else:
            z = ring(Q((-30.4, -92, 1), (-24, -90), (-15, -89.6), (-4, -95, 1), (-7.6, -88.4), (-16, -84.6), (-25, -85.8))); f.flat(z, COAL[0]); z2 = ring(Q((-28.8, -90.8, 1), (-24, -89), (-15, -88.6), (-5.4, -93, 1), (-8.4, -88.4), (-16, -85.8), (-24.6, -86.8))); f.flat(z2, GOLD[3]); f.flat(z2 & (Y > Q((0, -87.4))[0][1] - .1 * (X - Q((-16, 0))[0][0])), GOLD[2])
            for u in range(6): f.stroke(Q((-26 + u * 3.7, -92), (-25.6 + u * 3.6, -84)), COAL[0], .45, z)
        for ex, w, sl in ((-28, 3.6, .45), (-14, 5.2, -.32)):
            q = Q((ex, -109))[0]; f.flat((np.hypot((X - q[0]) / (w + 1.8), (Y - q[1]) / 5.4) < 1) & h, FACE[0]); f.eye(q[0], q[1], w + .3, 4.4, SUN, p['eyes'], sl * (1 + .4 * p['brow']) + p['head'][2] * .8, FACE[0], look=(-1., .4), cut=h, k=max(.02, live) * 1.15); k = 1 if ex < -20 else -1; b = 1.3 * p['brow']
            if live > .3: f.flat((np.abs(X - q[0] + 1.2) < .9) & (np.abs(Y - q[1] - .6) < 1.4 * min(1, p['eyes'] * 1.4)) & h, FACE[0])
            f.form(Q((ex - 5 * k, -116.6), (ex + 1 * k, -116.6 + b * .4), (ex + 6.4 * k, -112.2 + b), (ex + 4.6 * k, -110.6 + b), (ex - k, -113.2 + b * .4), (ex - 5.6 * k, -112.6)), FACE, 2, .34)
        f.form(Q((-24, -106), (-28.6, -106.6), (-35, -103), (-38, -98.4), (-35, -95.6), (-27, -95.6), (-21, -98.6)), FACE, 4, .26); q = Q((-32.4, -97.4))[0]; f.flat(np.hypot((X - q[0]) / 1.6, Y - q[1]) < 1, COAL[0]); lit(Q((-29, -105.6), (-29.6, -102), (-33, -100)), (.9, .9, .4), live * .6)
        # moustache and goatee, of the fire itself
        if live > .1:
            w = math.sin(tau * t * 2) * .8; lit(Q((-31, -96), (-37, -93), (-44, -94), (-48.6 - w, -100), (-47 - w, -106 - w), (-42.4, -107 - w)), (2.4 * live, 3.2 * live, 2.7 * live, 2. * live, 1.3, .6), 1.); lit(Q((-29, -96), (-22, -93.8), (-12, -94.6), (-5 + w, -99), (-3.6 + w, -105 - w), (-8, -106 - w)), (2.4 * live, 3.2 * live, 2.6 * live, 1.8 * live, 1.2, .5), 1.)
            z = Q((-20, -82.6 + j))[0]
            for u, v, L in ((3.4, 3.2, 12 - w), (-2.6, 3.8, 19 + w)): m = ring([(z[0] + u - v, z[1] - 1), (z[0] + u + v, z[1] - 1), (z[0] + u + v * .8 + w * 1.2, z[1] + L * .45), (z[0] + u + w * 2.4 - 3, z[1] + L, 1), (z[0] + u - v * 1.05 + w, z[1] + L * .45)]); f.glow(np.where(m, live * np.clip(.92 - .72 * (Y - z[1]) / L + .16 * np.cos((X - z[0] - u) * .7), .16, 1), 0), SUN)
    def crown():
        g = p['fire'] * live; z = K((-15, -127))[0]
        f.form(K((-31, -122), (-27, -128), (-14, -130), (0, -128), (4, -121), (-6, -118), (-20, -118)), CHAR, 4, -.3)
        for x, y, tip in ((-20, -127, -141), (-6, -127, -141)): f.form(K((x - 4, y, 1), (x - 3.6, y - 8), (x - 1 + (x + 14) * .2, tip + 5, 1), (x + 3.6, y - 8), (x + 4, y, 1)), GOLD, 2, -.18)
        if g > .06:
            for x, h_, w_, k in ((-23, 19, 7, 0), (-5, 20, 7, .4), (-14, 29, 9, .7)): b = K((x, -123))[0]; f.glow(tongue(b[0], b[1], h_ * g * (1 + .1 * math.sin(tau * (t * 2 + k))), w_ * min(1.35, g ** .5), 6 + 5 * wv, t * 2 + k) * 1.12, SUN)
        for x, tip, o in ((-30, -137, -5), (-14, -139, -1), (1, -137, 5)): f.form(K((x - 4.6, -122, 1), (x - 5 + o * .4, -129), (x + o, tip, 1), (x + 5 + o * .4, -129), (x + 4.6, -122, 1)), GOLD, 3, .04); b = K((x + o, tip))[0]; f.orb(b[0], b[1], 2.3, 2.3, GOLD, .14)
        b = f.form(K((-36, -125), (-26, -121.6), (-14, -120.4), (-2, -121.6), (6, -125), (5.4, -117), (-3, -113.4), (-14, -112), (-27, -113.4), (-35, -117)), GOLD, 4, .06); f.stroke(K((-35, -123), (-14, -118.6), (5, -123)), GOLD[4], .6, b)
        if g > .06: v = (Y - K((-14, -119))[0][1]); f.glow(np.where(b & (v > 2.4 + 1.6 * noise(X * .3, Y * .1 + 3, 5)), live * .5 + .28 * noise(X * .25, Y * .2 + t * 3, 9), 0), SUN)
        for x, c in ((-26, 0), (-13.6, 1), (-2, 0)): q = K((x, -117.4 + abs(x + 14) * -.06))[0]; f.flat(np.hypot((X - q[0]) / 2.8, (Y - q[1]) / 2.6) < 1, COAL[0]); f.flat(np.hypot((X - q[0]) / 2., (Y - q[1]) / 1.9) < 1, GEM[2] if c else GEM[1]); f.flat(np.hypot(X - q[0] + .8, Y - q[1] + .8) < .7, FUR[4])
    if p['low'] < 1:                                               # drips on the forehead, the cheek and the collar
        def drip(x, y, L, w, lx=0.):
            z = f.solid.copy(); m = ring(Q((x - w * 1.9, y, 1), (x - w * .55 + lx * .3, y + L * .3), (x - w * .5 + lx * .7, y + L * .62), (x - w + lx, y + L * .88), (x + lx, y + L + w * .5), (x + w + lx, y + L * .88), (x + w * .5 + lx * .7, y + L * .62), (x + w * .55 + lx * .3, y + L * .3), (x + w * 1.9, y, 1))); c = Q((x + lx, 0))[0][0]
            f.part(m, GOLD, .74, 0, GOLD[0]); f.flat(m & (X > c + w * .35), GOLD[2]); e = Q((x + lx, y + L * .9))[0]; f.flat((np.hypot(X - e[0] + w * .35, Y - e[1]) < w * .6) & m, GOLD[4])
        u = .5 - .5 * math.cos(tau * t); drip(-21, -120, 9 + 2 * u, 1.8); drip(-5.4, -120, 13.4 + 1.6 * (1 - u), 2.); drip(2.4, -120, 26 + 3 * u, 2.3, 1.4); drip(-32, -119, 7, 1.6)
        if p['blaze'] > .05:
            f.form(Q((-31, -117), (-28, -123), (-14, -126), (0, -123), (4, -117), (-6, -119.6), (-14, -120.6), (-22, -119.6)), GOLD, 3, .02)
            for x, h_, w_, k in ((-25, 30, 8, 0), (-3, 33, 8, .4), (-14, 50, 12, .7), (2, 20, 5, .2)): z = Q((x, -119))[0]; f.glow(tongue(z[0], z[1], h_ * p['blaze'] * (1 + .1 * math.sin(tau * (t * 2 + k))), w_ * min(1.2, p['blaze'] ** .6), 9 + 5 * wv, t * 2 + k) * 1.14, SUN)
    crown()
    if not nup: sunhand()
    for x, y, k in p['bits']: sparks(f, [(CX + x, min(GROUND - 1, GROUND + y), k)], SUN)
    f.p = p; f.at = at; return f
def idle(i):
    t, b, l, l2, l3 = sway(i); u = max(0., math.sin(tau * (t - .3) * 1.7)) if .3 < t < .594 else 0.      # once in every breath he tosses the sun, to see it come back
    return figure(t=t, sq=.93 + .010 * b, head=(-.5 * l, .5 * l2, .022 * l2), s=(-55, -65 - .5 * b), cape=.10 * l2, wave=l3, w=(8, -50 - 1.2 * b - 2.4 * u), e=(27 - .4 * u, -53 - .7 * b), sun=(5, -66 - 1.2 * b - 13 * u, 8), brow=-.7 * u, eyes={20: .4, 21: .06, 22: .4}.get(i, .66 + .16 * u), heat=.33 + .05 * l, fire=1 + .08 * l2)
FAR, NEAR = dict(w=(36., -64.), e=(37., -52.), ha=.3, sun=(39., -80., 7.)), dict(w=(8., -50.), e=(27., -53.), ha=0., sun=(5., -66., 8.))
AT = steps(BASE, None, dict(lean=4, sq=.90, head=(1, 1, .06), s=(-50, -66), sa=1.95, se=(-46, -78), heat=.5, w=(18, -54), e=(30, -52), sun=(18, -70, 8), brow=.5, wave=-1), dict(lean=9, sq=.90, head=(2, 1, .12), s=(-46, -90), sa=3.5, se=(-52, -78), heat=.75, brow=1., eyes=.75, f1=(-26, 0), wave=-2, **FAR), dict(lean=15, sq=.96, head=(2, 0, .16), s=(-45, -110), sa=4.86, se=(-52, -92), heat=.95, jaw=.4, eyes=.9, cape=-.2, f1=(-22, -5), fire=1.3),
    dict(x=-24, lean=-10, sq=.95, head=(-3, 1, -.08), s=(-64, -98), sa=3.95, se=(-52, -90), heat=1.05, jaw=.9, f1=(-42, -4), f2=(14, 0), cape=.7, wave=3), dict(x=-40, lean=-21, sq=.86, head=(-5, 3, -.16), s=(-68, -48), sa=2.62, se=(-56, -66), heat=1.15, jaw=1., eyes=1., f1=(-46, 0), f2=(20, 0), cape=.5, wave=2, w=(40, -70), e=(40, -56), sun=(45, -86, 7)), dict(x=-41, lean=-19, sq=.87, s=(-68, -49), sa=2.5, heat=.95, jaw=.6, cape=.1, wave=-2),
    dict(x=-28, lean=-9, sq=.90, head=(-2, 2, -.06), s=(-60, -58), sa=2.1, se=(-50, -74), heat=.7, jaw=0., brow=.3, eyes=.7, f1=(-36, -3), f2=(14, 0), cape=0, wave=-1, w=(24, -57), e=(33, -52), sun=(24, -73, 7.5), fire=1.1), dict(x=-10, lean=-3, sq=.92, head=(0, 1, 0), s=(-56, -63), sa=1.75, se=(-46, -76), heat=.5, f1=(-24, -3), f2=(10, 0), brow=0, fire=1., **NEAR), dict(x=-2, lean=-1, sq=.925, s=(-55, -65), sa=1.6, heat=.4, f1=(-24, 0)))
def attack(i):
    if i == 0: return idle(0)
    f = figure(**{**AT[i], 't': i / 10})
    if i in (4, 5): z = f.at(f.p['s']); sweep(f, z[0] + 4 * (i - 4), z[1], 70, (4.95, 4.2)[i - 4], (4.0, 2.75)[i - 4], (26, 20)[i - 4], (1., .75)[i - 4], SUN)
    if i in (5, 6): b = np.maximum(blast(CX - 154, GROUND - 15, (32, 25)[i - 5], (1.2, .7)[i - 5], i, .8), sum(tongue(CX - 182 + 16 * k, GROUND, (26, 18)[i - 5] * (1 - .16 * abs(k - 1)), 6, -5, i * .3 + k * .3) for k in range(5))); f.glow(b * (~f.solid), SUN); dust(f, CX - 152, GROUND, 8, (30, 42)[i - 5], (1., .8)[i - 5], 3)
    return f
HV = steps(BASE, None, dict(lean=5, sq=.88, head=(1, 2, .06), w=(20, -46), e=(31, -53), sun=(20, -64, 9.5), eyes=.8, brow=.6, wave=-1, fire=1.1), dict(lean=8, sq=.86, head=(2, 2, .10), w=(38, -56), e=(38, -48), ha=.2, sun=(43, -74, 11.5), brow=1., wave=-2), dict(lean=9, sq=.92, head=(2, 1, .16), w=(40, -98), e=(46, -76), ha=0., sun=(42, -121, 15), cape=.3, wave=0, fire=1.3), dict(lean=5, sq=.97, head=(1, 0, .20), w=(23, -120), e=(38, -100), sun=(15, -148, 19), eyes=1., jaw=.5, cape=.6, wave=1), dict(lean=7, sq=.985, sun=(15, -153, 24), jaw=.8, cape=.8, heat=.7), dict(lean=9, sq=.99, w=(25, -121), sun=(18, -156, 27), jaw=1., cape=1., fire=1.7, heat=.9),
    dict(x=-16, lean=-9, sq=.94, head=(-3, 1, -.10), f1=(-38, -6), f2=(12, 0), w=(-46, -106), e=(-16, -104), sun=(-78, -112, 26), brow=1.3, cape=.5, wave=4), dict(x=-30, lean=-19, sq=.86, head=(-4, 3, -.16), f1=(-42, 0), f2=(18, 0), w=(-50, -58), e=(-22, -58), ha=-.2, sun=(0, 0, 0), cape=.9, wave=3), dict(lean=-17, sq=.87, cape=1.1, wave=1), dict(lean=-13, sq=.89, w=(-38, -54), e=(-10, -54), jaw=1.1, brow=.4, cape=.7, wave=-1, fire=1.2), dict(x=-18, lean=-6, sq=.91, head=(-1, 1, -.04), f1=(-32, -3), f2=(14, 0), w=(-12, -50), e=(16, -52), jaw=.5, cape=.3, sun=(-15, -61, 2.5), heat=.6), dict(x=-6, lean=-2, sq=.92, head=(0, 1, 0), f1=(-26, 0), f2=(10, -2), w=(4, -50), e=(25, -53), ha=0., jaw=0., cape=.1, wave=0, sun=(1, -64, 5), brow=0., eyes=.7, fire=1., heat=.4), dict(x=-1, lean=0, sq=.93, f1=(-24, 0), f2=(10, 0), w=(8, -50), e=(27, -53), sun=(5, -66, 7.4)))
def heavy(i):
    if i == 0: return idle(0)
    f = figure(**{**HV[i], 't': i / 14})
    if 3 <= i <= 6: sparks(f, [(CX + HV[i]['sun'][0] + math.cos(k * 2.4 + i) * (44 - (i * 7 + k * 5) % 22), GROUND + HV[i]['sun'][1] * .95 + math.sin(k * 2.4 + i) * (40 - (i * 7 + k * 5) % 22), 1.3) for k in range(9)], SUN)
    if i == 7: f.glow(sum(np.where(np.hypot(X - (CX - 66 + 9 * k), Y - (GROUND - 122 - 4 * k)) < 17 - 3 * k, .5 - .1 * k, 0) for k in range(5)) * (~f.solid) * (~f.lit), SUN)
    if 8 <= i <= 11:
        k = i - 8; b = blast(CX - 144, GROUND - 20, (54, 60, 46, 0.1)[k], (1.08, .9, .56, 0)[k], i, .92)
        for q in range(9): x = CX - 206 + q * 17; b = np.maximum(b, tongue(x, GROUND + .5, ((58, 84, 60, 24)[k]) * (.5 + .5 * math.sin(q * 1.9 + 1) ** 2) * (1.15 - .07 * abs(q - 4)), 9 - k, -6, i * .23 + q * .31) * (1.1, 1.1, 1., .8)[k])
        f.glow(b * (~f.solid), SUN); dust(f, CX - 140, GROUND, 12, (50, 62, 66, 52)[k], (.9, 1.1, .9, .7)[k], 3, None, (.55, .55, .5, .3)[k]); sparks(f, [(CX - 140 + math.cos(q * 2.4) * (30 + 14 * k), GROUND - 24 - abs(math.sin(q * 1.7)) * (34 + 16 * k) + 5 * k * k, 1.3) for q in range(10)], SUN)
    return f
OFF = dict(held=1, w=(20, -100))
CT = steps(BASE, None, dict(lean=2, sq=.92, head=(0, 0, -.04), w=(18, -70), e=(32, -58), ha=.3, sun=(24, -92, 7), brow=-.6, eyes=.8, wave=-1), dict(OFF, lean=1, head=(1, 0, .05), e=(38, -88), sun=(38, -122, 4.5), eyes=.5, brow=.2), dict(OFF, head=(0, 1, .08), crown=(5, -11, .14), e=(40, -92), sun=(46, -150, 2), blaze=.45, fire=.7, eyes=.8, cape=.2), dict(OFF, lean=-1, sq=.95, head=(-1, 0, -.04), crown=(34, 2, .5), e=(46, -84), sun=(0, 0, 0), blaze=.85, fire=.5, eyes=1.1, brow=.8, jaw=.3, cape=.6, wrap=.25, heat=.7), dict(sq=.98, crown=(43, 10, .7), e=(48, -78), blaze=1.2, eyes=1.2, brow=1.2, jaw=.9, cape=1., wrap=.5, wave=2, heat=1.), dict(blaze=1.3, sq=.985, jaw=1.), dict(blaze=1.2, sq=.97, wave=0, jaw=.7),
    dict(crown=(36, 2, .5), e=(46, -84), blaze=.9, jaw=.2, cape=.6, wrap=.3, brow=.5, eyes=.9, heat=.7), dict(crown=(6, -12, .16), e=(40, -92), sq=.94, head=(0, 1, .05), blaze=.4, cape=.2, wrap=.1, fire=.8, jaw=0.), dict(crown=(0, 0, 0), sq=.91, head=(0, 2, .02), e=(37, -86), blaze=0., wrap=0., cape=0., brow=0., eyes=.5, fire=1.3, heat=.5), None)
def cast(i):
    if i in (0, 11): return idle(0)
    f = figure(**{**CT[i], 't': i / 12})
    if 4 <= i <= 8: sparks(f, [(CX - 12 + math.sin(k * 2.1 + i * .5) * (18 + (k * 7) % 19), GROUND - 136 - (k * 17 + i * 11) % 56, 1.2) for k in range(9)], SUN)
    return f
HT = steps(BASE, dict(x=9, lean=13, sq=.90, head=(3, 2, .22), jaw=1., eyes=.12, brow=-.8, crown=(4, -7, .16), fire=.5, w=(20, -62), e=(33, -56), sun=(27, -84, 7), f1=(-26, -8), cape=.5, wave=-4, heat=.6), dict(x=17, lean=17, sq=.88, head=(5, 3, .34), jaw=1.2, eyes=.08, crown=(8, -13, .30), fire=.3, sun=(34, -96, 6.4), f1=(-24, -5), wave=-5), dict(x=15, lean=10, head=(3, 2, .2), jaw=.7, eyes=.4, brow=.4, crown=(5, -8, .2), fire=.6, sun=(28, -88, 7), f1=(-26, 0), cape=.2, wave=-1), dict(x=10, lean=3, sq=.91, head=(0, 2, .02), jaw=.4, eyes=.8, brow=1., crown=(0, 1, -.04), fire=1.4, w=(13, -54), e=(29, -54), sun=(12, -72, 7.6), wave=2, cape=0.), dict(x=5, lean=1, sq=.92, head=(0, 1, 0), jaw=0., crown=(0, 0, 0), fire=1.2, brow=.6, wave=1, w=(9, -51), e=(27, -53), sun=(7, -68, 8)), dict(x=2, lean=0, sq=.93, brow=.3, fire=1.05, wave=0), None)
def hurt(i): return idle(0) if i == 6 else figure(**{**HT[i], 't': i / 12, 'bits': [(-20 + k * 9 + i * (k - 3) * 4, -112 + (k * 11) % 30 + i * i * 5 - i * 9, 1.3) for k in range(7)] if i < 5 else ()})
def heap(k, t):                                                    # what is left of him: the fur, the sword that nobody pulled out, and the crown
    f = Fig(); G = lambda *L: [(CX + x, GROUND + y) + tuple(z) for x, y, *z in L]; h = 1 - k
    b = f.form(G((-61, -60, 1), (-61, -40), (-61.6, -14), (-61, -6), (-55, 1, 1), (-49, -6), (-48.4, -14), (-49, -40), (-49, -60, 1)), IRON, 3, .02); f.stroke(G((-55, -56), (-55, -4)), IRON[0], 1., b); f.form(G((-68, -62, 1), (-55, -65), (-42, -62, 1), (-55, -59)), GOLD, 3, 0.); f.limb(G((-55, -73), (-55, -64)), (2.2, 2.2), CRIM, .2, n=10); q = G((-55, -76))[0]; f.orb(*q, 4, 4, GOLD, .1); f.flat(np.hypot(X - q[0], Y - q[1]) < 1.8, GEM[1])
    f.form(G((-40, .5, 1), (-36, -9), (-20, -15 - 6 * h), (4, -12), (10, .5, 1)), CRIM, 5, -.05)
    M = f.form(G((-34, .5, 1), (-31, -10 - 4 * h), (-18, -20 - 14 * h), (0, -25 - 20 * h), (18, -22 - 16 * h), (34, -14 - 8 * h), (56, -11), (74, -6), (92, -8), (98, .5, 1)), FUR, 10, .04, .10, 4)
    for L in (((-18, -18 - 10 * h), (-12, -10), (-16, 0)), ((2, -23 - 14 * h), (10, -12), (8, 0)), ((20, -18 - 10 * h), (32, -9), (34, 0)), ((40, -11), (56, -6), (60, 0))): f.stroke(G(*L), FUR[1], 1.2, M); f.stroke([(x + 1.8, y + .4) for x, y in G(*L)], FUR[4], .8, M)
    for x, y in ((-24, -6), (-6, -9), (-4, -18), (14, -16), (20, -7), (30, -14), (46, -6), (70, -3)): q = G((x, y))[0]; a, c = np.abs(X - .5 - round(q[0])), Y - .5 - round(q[1]); f.flat(((a < .5) & (c > -3.1) & (c < 0) | (a < 1.5) & (c > -.6) & (c < 2.1)) & M, FACE[1])
    _, _, _, d = tube(G((-34, 1), (0, 2), (40, 2), (70, 2), (98, 1), (92, -8), (76, -6)), (12, 12), 60); d = d * 12 + 4 * (noise(X * .24, Y * .24, 12) - .5); f.ink(M & (d < 7), CHAR, np.clip(d / 9, 0, .99))
    f.limb(G((-26, -8), (-38, -7), (-46, -3)), (6, 6.4, 4.6), COAL, .02, n=20); f.limb(G((-36, -7), (-43, -4.4)), (6.6, 5.2), GOLD, .0, n=10); [f.limb(G((-47, -4 + u), (-52, -4.6 + u * 1.3), (-55, -1.4 + u * .6)), (2., 1.7, 1.1), COAL, .14, n=12) for u in (-1.5, 1, 3)]
    for x, y, r in ((-20, -1, 4.6), (-6, 0, 3.6), (-28, 0, 3.), (10, -1, 4.)): f.orb(CX + x, GROUND + y, r, r * .8, FACE, .05, tex=.3, seed=int(x))
    return f, G
def lonecrown(f, x, y, r):                                         # it has survived him, and it is still warm
    c, s = math.cos(r), math.sin(r); K = lambda *L: [(CX + x + (a * c - b * s) * 1.1, GROUND + y + (a * s + b * c) * 1.1) + tuple(z) for a, b, *z in L]
    f.form(K((-17, -6), (-13, -10), (0, -12), (13, -10), (17, -6), (0, -2)), CHAR, 4, -.3)
    for u in (-7, 7): f.form(K((u - 4, -8, 1), (u - 3, -16), (u, -22, 1), (u + 3, -16), (u + 4, -8, 1)), GOLD, 2, -.2)
    for u, o in ((-15.4, -5), (0, 0), (15.4, 5)): f.form(K((u - 4.6, -3, 1), (u - 5 + o * .4, -10), (u + o, -20, 1), (u + 5 + o * .4, -10), (u + 4.6, -3, 1)), GOLD, 3, -.02); q = K((u + o, -20))[0]; f.orb(q[0], q[1], 2.4, 2.4, GOLD, .1)
    f.form(K((-21, -6), (-12, -2.6), (0, -1.6), (12, -2.6), (21, -6), (20, 2), (11, 5.4), (0, 6.6), (-11, 5.4), (-20, 2)), GOLD, 4, .0)
    for u in (-12, 0, 12): q = K((u, 1.8 - abs(u) * .06))[0]; f.flat(np.hypot((X - q[0]) / 2.8, (Y - q[1]) / 2.6) < 1, COAL[0]); f.flat(np.hypot((X - q[0]) / 2, (Y - q[1]) / 1.9) < 1, GEM[1])
DT = steps(BASE, dict(HT[0]), dict(HT[1]), dict(x=8, lean=4, sq=.95, head=(0, 0, .1), jaw=1.2, eyes=1.2, brow=-.6, crown=(0, -2, .04), fire=2., w=(24, -66), e=(35, -56), sun=(26, -84, 5), f1=(-24, 0), cape=1., wave=3, heat=.8), dict(x=5, lean=1, sq=.93, head=(0, 1, .05), jaw=.7, eyes=1., fire=1., sun=(24, -80, 3), out=.25, cape=.5, wave=1, heat=.5), dict(x=4, sq=.91, head=(-1, 2, -.02), jaw=.3, eyes=.7, fire=.6, out=.55, sun=(0, 0, 0), w=(18, -50), e=(31, -52), brow=-1., cape=.1, heat=.2, crown=(0, 0, 0)), dict(sq=.88, head=(-2, 4, -.08), eyes=.45, fire=.35, out=.8, w=(12, -44), cape=-.1, heat=.05), dict(sq=.85, head=(-3, 6, -.14), jaw=0., eyes=.2, fire=0., out=1., w=(8, -40), heat=0., wave=0.), dict(sq=.83, head=(-3, 7, -.16), eyes=0.))
def death(i):
    if i < 8:
        f = figure(**{**DT[i], 't': i / 12})
        if i in (6, 7): z = f.at((-14, -140)); f.smoke([(z[0] + 4 * math.sin(j + i), z[1] - 6 - j * 8, 3 + j * 1.6, 1.1) for j in range(4)], seed=5)
    else:
        k = (0., .55, .9, 1.)[min(i - 8, 3)]; f, G = heap(k, i / 12); x, y, r = ((-10, -84, -.3), (-8, -42, .12), (-6, -30, -.16), (-6, -28.6, -.10))[min(i - 8, 3)]
        lonecrown(f, x, y, r)
        if i < 11: f.smoke([(CX - 14 + math.cos(j * 2.4) * (12 + 12 * (i - 8)), GROUND - 34 - (30 - 12 * (i - 8)) * abs(math.sin(j * 1.7)), (9, 7, 4)[i - 8] * (.7 + .5 * (j % 3) / 2), .8) for j in range(11)], ramp('140d14', '231f30', '3c374a', '5e5868') and SMOKE, True if i == 8 else False, 3); dust(f, CX + 10, GROUND, 12, (50, 66, 74)[i - 8], (1., .8, .4)[i - 8], 4)
        f.smoke([(CX + x + 6 * math.sin(j * .9 + i * .8), GROUND + y - 22 - j * 9, 2.2 + j * 1.3, 1.1) for j in range(4)], seed=8)
    f.gone = {11: .10, 12: .27, 13: .47, 14: .68, 15: .90, 16: 9}.get(i, 0); return f
CLIPS = dict(idle=(idle, 24), attack=(attack, 10), heavy=(heavy, 14), cast=(cast, 12), hurt=(hurt, 7), death=(death, 17)); STRIKES = dict(attack=[5], heavy=[8]); VOICE, HEAVY_VOICE, LIGHT, BITS = 'ashqueen', 'pyromancer_meteor', SUN, COAL
