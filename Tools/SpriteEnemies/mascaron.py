"""Mascarón de Proa: the lady that a ship used to push through the waves. The ship is gone; she has not noticed, she only looks ahead."""
import kit; CANVAS = (304, 160, 194, 140); kit.canvas(*CANVAS)
from kit import *
SKIN = ramp('4e2a3a', '9c6660', 'd8a486', 'f6dab4', 'fff8e2'); ROBE = ramp('2a0818', '6c1430', 'b42a3a', 'e45e4c', 'ffae8a'); GILD = ramp('3c1a10', '8a5014', 'd49628', 'f8d660', 'fffad2'); HULL = ramp('0e0c18', '2a2030', '4e3a40', '7e6052', 'b2906e', 'e0c8a0'); BLUE = ramp('0e1438', '22408a', '4a80d0', 'a4d0f4'); MOUTH = ramp('0a0510', '30101c'); GREEN = ramp('0e2a24', '24603c', '5aa050'); SEA = ramp('1e4c80', '3e90ba', '9adee6', 'f6ffff'); GLOSS = ramp('b0641c', 'f4b848', 'ffeeb0', 'ffffff')
PALETTE = SKIN + ROBE + GILD + HULL + BLUE + MOUTH + GREEN + SEA
#  r: how it rocks on its keel; chest: how far she throws her chest forward; head: moves and turns; arm: shoulder, elbow, wrist and hand; hair: how it streams (late); worn: the paint that is missing; fall: the planks that let go
ARM = ((-13., -71.), (-3., -62.), (2., -52.), (13., -47.))
BASE = dict(x=0., y=0., r=0., lean=0., sq=1., wide=1., chest=6., head=(-3., 1., .06), arm=ARM, front=1., hair=(0., 0.), jaw=.0, eyes=.86, brow=1., worn=.90, fall=0., crack=0., gloss=-9., chips=())
def figure(**kw):
    p = dict(BASE); p.update(kw); f = Fig(); cr, sr = math.cos(p['r']), math.sin(p['r'])
    def at(q): q = (q[0] * .94, q[1] * .92) + tuple(q[2:]); h = -q[1] / 90; u, v = q[0] * p['wide'] + p['lean'] * math.copysign(abs(h) ** 1.6, h), q[1] * p['sq'] + 12; return (CX + p['x'] + u * cr - v * sr, min(GROUND + .6, GROUND - p['y'] - 12 - 23 * max(0, sr) + u * sr + v * cr)) + tuple(q[2:])
    ch = p['chest']; T = lambda q: (q[0] - ch * max(0, min(1, (-q[1] - 38) / 26)), q[1]) + tuple(q[2:]); P = lambda *L: [at(T(q)) for q in L]; hd = about((-22 - ch, -74), p['head'][2], p['head'][:2]); HK = 1.22; F = lambda *L: [at(hd((-27 - ch + q[0] * HK, -87 + q[1] * HK) + tuple(q[2:]))) for q in L]
    ux, uy = X - CX - p['x'], Y - GROUND + p['y'] + 12 + 23 * max(0, sr); bx, by = ux * cr + uy * sr, -ux * sr + uy * cr; peel = noise(bx * .17 + 9, by * .15 + 60, 22) + .30 * noise(bx * .6, by * .6, 23); veta = noise(bx * .55, by * .10, 24) - .5; tab = noise(bx * .09, by * .8, 25) - .5
    def paint(m, r, R, lo=0., grain=.14, line=None, chip=True):     # painted wood: where the paint is gone, wood
        v = relief(m, R) + lo + grain * veta; f.part(m, r, v, line=line); q = m & (peel > p['worn']) & chip; f.ink(q, HULL, v * .9 + .10); return m
    # what is left of the ship: strakes that end in splinters, and the ribs behind them
    k = p['fall']
    for x, y in ((25, -47), (12, -50)): f.limb(P((x - 4, y + 14), (x, y), (x + 5, y - 9)), (3., 2.6, 2.), HULL, -.10, n=20) if k < .3 else None
    S = [((-22, -46), 47, 9.4), ((-23, -37), 38, 9.4), ((-22, -28), 45, 9), ((-19, -19), 34, 8.6), ((-12, -10.4), 26, 8.4)]
    for j, ((x, y), L, h) in reversed(list(enumerate(S))):
        d = max(0, min(1, k * 1.7 - .16 * ((j * 2) % 5))); dn = d * d * (-y - h - 2 - 2.4 * ((j * 3) % 4)); g = about((x + 30, y), math.sin(d * 3.1) * .5 * (1 if j % 2 else -1) + .06 * d * (j - 2)); e = x + L + 8; W_ = lambda z: (CX + z[0] + (6 + 5 * j) * d, min(GROUND - 1.2, GROUND + z[1] + dn)); K = lambda *Q: [(lambda z: (lambda a, b: (a[0] * (1 - d) + b[0] * d, a[1] * (1 - d) + b[1] * d))(at(z), W_(z)))(g(q)) for q in Q]
        m = poly(K((x, y), (x + L * .4, y + 1.4), (e - 9, y + 1.8), (e, y + .4), (e - 5, y + h * .28), (e + 3.4, y + h * .42), (e - 7, y + h * .62), (e - 2, y + h * .8), (e - 11, y + h + 1.4), (x + L * .4, y + h + 1.2), (x + 2, y + h)))
        f.part(m, HULL if j != 1 else BLUE, (.60, .62, .50, .42, .34)[j] - .10 * (X - K((x, y))[0][0]) / 40 + .46 * tab); f.stroke(K((x + 3, y + 1.4), (x + L * .5, y + 2.6), (e - 8, y + 3)), HULL[4] if j != 1 else BLUE[3], .5, m); [f.flat((np.hypot(X - K((x + u, y + h * .55))[0][0], Y - K((x + u, y + h * .55))[0][1]) < 1.) & m, HULL[0]) for u in (13, 27)]
        if j == 1: f.stroke(K((x + 2, y + h - 1), (x + L * .5, y + h), (e - 10, y + h)), GILD[2], 1., m)
        f.stroke(K((e - 13, y + h * .5), (e - 3, y + h * .44)), HULL[0], .5, m)
    # the stem: one timber that comes up from the keel and becomes her
    m = ring(P((-15, -48), (-24, -46), (-31, -38), (-29, -24), (-22, -9), (-8, -.6), (10, 1), (27, -1.4), (28, -5), (10, -6.4), (-6, -9), (-15, -19), (-18, -33))); paint(m, HULL, 5, .08, .2, chip=False); f.stroke(P((-26, -38), (-24, -24), (-17, -10), (-4, -3), (14, -2)), HULL[5], .55, m); [f.flat(np.hypot(X - q[0], Y - q[1]) < 1.2, GILD[3]) for q in P((-22.5, -30), (-18, -17), (-7, -6), (9, -3.4))]
    for x, y, z in ((-14, -5, 2.4), (-9.6, -2.8, 2.), (17, -3, 2.2), (-19, -10, 1.9)): q = P((x, y))[0]; f.orb(q[0], q[1], z, z * .9, SKIN, .10, line=HULL[0]); f.flat(np.hypot(X - q[0], Y - q[1] + .4) < .8, HULL[0])
    for x, y, h in ((25, -5, 8), (17, -6, 9)): a = P((x, y))[0]; f.limb([a, (a[0] + 1.4 + p['hair'][0] * .3, a[1] + h * .5), (a[0] - .4 + p['hair'][0] * .5, min(GROUND - .6, a[1] + h))], (1.7, 1.8, .5), GREEN, .06, n=18)
    # hair, all in one carved wave that ends in curls
    a, b = p['hair']; H1 = [(-7, -9), (-1, -14), (7, -13), (13 + a * .3, -9 + b * .3), (18 + a * .6, -3 + b * .5), (26 + a, -2 + b), (32 + a * 1.3, -6 + b * 1.2), (33 + a * 1.4, 1 + b * 1.3), (27 + a, 7 + b), (20 + a * .8, 8 + b * .7), (25 + a * .9, 13 + b), (24 + a, 20 + b), (16 + a * .6, 21 + b * .6), (10 + a * .3, 17 + b * .3), (3, 14), (1, 6)]
    m = ring(F(*H1)); paint(m, GILD, 6, .02, .3)
    for L in (((0, -11), (9, -7), (16 + a * .6, 1 + b * .5), (27 + a, 1 + b)), ((2, -6), (9, -1), (15 + a * .6, 6 + b * .5), (24 + a, 5 + b)), ((3, 0), (8, 6), (13 + a * .5, 12 + b * .5), (20 + a, 16 + b)), ((1, 7), (6, 13), (13 + a * .3, 17 + b * .4))): f.stroke(F(*L), GILD[1], .7, m); f.stroke(F(*[(x + .2, y - 1.3) for x, y in L]), GILD[4], .45, m)
    for x, y in ((29.6 + a * 1.2, -.6 + b * 1.1), (20.6 + a * .9, 16 + b * .9)): q = F((x, y))[0]; f.stroke([(q[0] + 2.4 * math.cos(t_) * (1 - t_ / 9), q[1] + 2.4 * math.sin(t_) * (1 - t_ / 9)) for t_ in np.linspace(0, 7, 14)], GILD[0], .5, m)
    def arm():                                                     # one arm, with the sleeve that the wind stuck to it for ever
        A = P(*p['arm']); up = [A[0], ((A[0][0] + A[1][0]) / 2, (A[0][1] + A[1][1]) / 2), A[1], ((A[1][0] * .5 + A[2][0] * .5), (A[1][1] + A[2][1]) / 2), A[2]]; m = tube([A[1], up[3], A[2], A[3]], (4.4, 3.8, 2.8, 2.9), 40)[0]; paint(m, SKIN, 3, .05)
        d = (A[3][0] - A[2][0], A[3][1] - A[2][1]); n = math.hypot(*d) or 1; d = (d[0] / n, d[1] / n); [f.limb([(A[3][0] - d[1] * w, A[3][1] + d[0] * w), (A[3][0] + d[0] * z - d[1] * w * 1.4, A[3][1] + d[1] * z + d[0] * w * 1.4)], (1.4, 1.1), SKIN, .06, n=10, line=SKIN[1]) for w, z in ((-2.1, 4.2), (-.4, 5.4), (1.4, 4.8))]
        m = tube([A[0], up[1], A[1]], (6.8, 6.6, 5.4), 30)[0]; paint(m, ROBE, 4, .10); q = A[1]; e = tube([(q[0] - 4.6 * (A[1][1] - A[0][1]) / 14, q[1] + 4.6 * (A[1][0] - A[0][0]) / 14), (q[0] + 4.6 * (A[1][1] - A[0][1]) / 14, q[1] - 4.6 * (A[1][0] - A[0][0]) / 14)], (1.7, 1.7), 16)[0]; f.part(e, GILD, .72); f.stroke([(A[0][0] - 2, A[0][1] + 2), up[1], (A[1][0] - 2, A[1][1])], ROBE[1], .6)
    if p['front'] < .5: arm()
    # her body: chest out, and below the waist the cloth turns into leaves and a scroll
    m = ring(P((-9, -76), (-17, -78), (-25, -74), (-34, -69), (-41, -62), (-39.6, -55.6), (-31, -49), (-29, -42), (-24, -37), (-12, -39), (-7, -48), (-4, -60), (-4, -70))); paint(m, ROBE, 8, .04)
    for L in (((-10, -72), (-16, -58), (-24, -42)), ((-7, -62), (-13, -51), (-21, -41)), ((-19, -70), (-28, -57), (-28, -46))): f.stroke(P(*L), ROBE[1], .8, m); f.stroke(P(*[(x - 1.4, y - .4) for x, y in L]), ROBE[4], .45, m)
    m = ring(P((-14, -79), (-22, -77.6), (-31, -72), (-37.6, -65.6), (-31, -62.6), (-22, -65.4), (-14, -70), (-10, -75))); paint(m, SKIN, 5, .06); f.stroke(P((-38, -65), (-31, -61.6), (-22, -64.4), (-13.6, -69.4), (-9.4, -75)), GILD[3], 1.2); f.stroke(P((-38, -63.8), (-31, -60.4), (-22, -63.2), (-13, -68)), GILD[1], .5)
    f.form(P((-34, -56.4), (-28, -52), (-20, -50.4), (-12, -51.6), (-6, -55), (-7, -49.6), (-13, -46), (-21, -44.4), (-29, -45.6), (-33.6, -50)), BLUE, 3, .10, line=BLUE[0]); f.stroke(P((-32, -52.4), (-24, -48.6), (-14, -49.2), (-8, -52)), BLUE[3], .5)
    for x, y, z, tn in ((-13, -45, 11, -.2), (-20, -43, 12, .3), (-28, -43, 11, .7)): c, s = math.cos(tn), math.sin(tn); K = lambda u, v: P((x - v * s - u * c * .9, y + v * c - u * s * .9))[0]; f.form([K(-4, 0), K(-4.6, z * .55), K(0, z) + (1,), K(4.6, z * .55), K(4, 0)], GILD, 3, .02); f.stroke([K(0, 1), K(0, z - 2)], GILD[1], .6)
    V = [(-31 + (6.4 - .62 * t_) * math.cos(t_ + 4.4), -31 + (6.4 - .62 * t_) * math.sin(t_ + 4.4)) for t_ in np.linspace(0, 8.4, 24)]; q = P((-31, -31))[0]; f.orb(q[0], q[1], 7., 7., GILD, -.04); f.stroke(P(*V), GILD[0], .7); f.stroke(P(*[(x - .8, y - .8) for x, y in V[:16]]), GILD[4], .45)
    # the head: a profile that was carved to arrive before anybody else
    jw = p['jaw'] * 5; f.limb([*P((-17, -74)), *F((3, 11), (1, 6))], (6.2, 5.2, 6.), SKIN, -.24, n=24)
    J = ring(F((3, 5), (4, 9 + jw * .5), (-1, 14 + jw), (-7, 17 + jw), (-12.6, 16.4 + jw), (-14, 12.8 + jw), (-10.4, 10 + jw), (-11, 7 + jw), (-8, 6 + jw), (-2, 5))); f.flat(ring(F((-9, 4), (-9.4, 8 + jw), (-3, 9 + jw), (1, 4))), MOUTH[0]); paint(J, SKIN, 5, .02); f.stroke(F((-10.8, 6.8 + jw), (-9, 7.2 + jw), (-6, 6.6 + jw)), ROBE[2], .9)
    if jw > 1: f.teeth(F((-8.6, 6.6 + jw))[0], F((-3, 6 + jw))[0], 3, -2.2, SKIN, .95)
    m = ring(F((-4, -11), (-8.4, -7), (-9.4, -3.4), (-10.2, -2), (-16.6, 1.6), (-16, 3.8), (-10.6, 3.6), (-11.8, 5.2), (-9, 6), (-3, 5.8), (2, 7.4), (6, 4), (7, -5), (2, -11))); paint(m, SKIN, 6, .08)
    if jw > 1: f.teeth(F((-9.4, 5.4))[0], F((-3, 5.4))[0], 3, 2.2, SKIN, .95)
    f.stroke(F((-11.4, 5.2), (-8.8, 5.6), (-6, 5)), ROBE[2], 1.); f.stroke(F((-12.6, 3.4), (-11, 2.2)), SKIN[1], .6); f.stroke(F((-9, 5.8), (-3, 5.6), (2, 7.4), (4, 9 + jw * .4)), SKIN[0], .55)          # the cut of the jaw: like a nutcracker's
    q = F((-1, 2.4))[0]; f.flat((np.hypot((X - q[0]) / 3.2, (Y - q[1]) / 2.6) < 1) & m & (BAYER < .8), ROBE[3])
    # an eye that was painted open
    q = F((-5.2, -2.4))[0]; o = p['eyes']; an = p['r'] + p['head'][2]; f.flat(ring(F((-10, -2), (-6, -5.6), (-1, -4.4), (1.8, -1.2), (-3, 1.4), (-8, 1))) & m, BLUE[1]); f.eye(q[0], q[1], 5., 4.2, GLOSS, o, .20 + an, MOUTH[0], look=(-1, 0), k=1.3); z = F((-7, -2.2))[0]
    if o <= .3: lid = ring(F((-9.6, -2), (-6, -5), (-1, -4), (1.4, -1.2), (-3, 1.2), (-8, .9))) & m; f.ink(lid, SKIN, .66 - .03 * (Y - q[1]), .2); f.lit &= ~lid; f.stroke(F((-9.4, -.6), (-5, 1.4), (1, -.4)), GILD[0], .8)
    if o > .3: f.flat((np.hypot((X - z[0]) / 1.5, (Y - z[1]) / 2.) < 1), BLUE[1]); f.flat(np.hypot(X - z[0] + .4, Y - z[1] - .1) < .8, MOUTH[0])
    f.form(F((-11.4, -5.4 + 1.6 * p['brow']), (-6, -8.4 + .6 * p['brow']), (1.6, -7.6 - 1.2 * p['brow']), (2.6, -5.6 - 1.2 * p['brow']), (-5, -5.4 + .8 * p['brow']), (-11, -3 + 1.6 * p['brow'])), GILD, 2, -.12); f.stroke(F((3, -5), (4, -1), (2, 3)), SKIN[2], .5)
    # fringe and diadem
    m = ring(F((-9.6, -7.4), (-9, -13), (-2, -16), (6, -14), (11, -8), (8, -2), (6, 3), (3.4, -2), (0, -8), (-5, -8.6))); paint(m, GILD, 4, .12, .3); f.stroke(F((-7, -10), (0, -12), (6, -7), (6.6, -1)), GILD[1], .6, m); f.stroke(F((-6, -12.4), (1, -13.6), (8, -8)), GILD[4], .5, m)
    f.stroke(F((-10.4, -8), (-6, -11.6), (0, -13), (7, -11.4)), BLUE[2], 1.5); q = F((-9.6, -13.4))[0]; f.form([(q[0] + math.cos(j * tau / 10 - 1.57 + an) * (6.4 if j % 2 == 0 else 2.7), q[1] + math.sin(j * tau / 10 - 1.57 + an) * (6.4 if j % 2 == 0 else 2.7)) for j in range(10)], GILD, 2, .16, soft=False)
    if p['front'] >= .5: arm()
    if p['crack'] > .02: C = P((-34, -92), (-26, -84), (-29, -74), (-20, -64), (-24, -52), (-15, -42), (-20, -28), (-10, -12)); f.stroke([tuple(q) for q in curve(C, np.linspace(0, p['crack'], 16))], MOUTH[0], 1.2, n=80)
    if p['gloss'] > -8:                                            # the varnish goes over her, and what was missing comes back with it
        g = (X - CX - p['x']) * .82 + (Y - GROUND + 50) * .56; m = f.solid & ~f.lit & (np.abs(g - p['gloss']) < 3.4) & (Y < GROUND - 3); lum = f.rgb.sum(-1); f.flat(m & (lum > 150), SKIN[4]); f.flat(m & (lum > 60) & (lum <= 150), SKIN[2]); m = f.solid & ~f.lit & (np.abs(g - p['gloss'] - 7) < 1.1) & (f.rgb.sum(-1) > 200); f.flat(m, SKIN[4])
    for x, y, z in p['chips']: q = (CX + x, min(GROUND - 1.2, GROUND + y)); f.form([(q[0] - z * 1.9, q[1] + .6), (q[0] - z * .3, q[1] - z * .7), (q[0] + z * 1.9, q[1] - .6), (q[0] + z * .2, q[1] + z * .7)], HULL, 1.5, .24)
    f.p = p; return f
def star(f, x, y, z, k=1.):                                        # a glint on fresh varnish
    dx, dy = np.abs(X - .5 - round(x)), np.abs(Y - .5 - round(y)); f.glow(np.where((dx < .6) & (dy < z) | (dy < .6) & (dx < z) | (dx + dy < z * .42), k * (1.1 - .6 * np.maximum(dx, dy) / z), 0), GLOSS)
def surf(f, x, k):                                                 # the wave she breaks: two crests that open to her sides, curl, and come down
    for s, z, hot in ((1, .62, -.10), (-1, 1., .04)):               # the one behind, low; the one in front, that curls towards the heroine
        W_ = lambda u, v, *c: (x + (-s if s < 0 else s) * 0 + s * u * z * (1 + .30 * k) + (26 if s > 0 else 0), GROUND + 1 + v * z * (1 - .42 * k)) + c; L = [W_(-14, 0), W_(-6, -14), W_(4, -32), W_(18, -45), W_(33, -48), W_(46, -41), W_(52, -30 + 14 * k, 1), W_(43, -34 + 5 * k), W_(33, -35), W_(27, -27), W_(27, -14), W_(33, 0)]
        m = f.form(L, SEA, 6, hot - .10 * k, line=SEA[0]); [f.stroke([W_(*q) for q in Q], SEA[c], .7, m) for Q, c in ((((-4, -8), (8, -28), (20, -39), (34, -42)), 3), (((4, -4), (13, -22), (23, -33)), 1), (((14, -3), (19, -16), (26, -27)), 3))]
        for j, (u, v, r) in enumerate(((51, -31 + 14 * k, 3.6), (45, -39 + 6 * k, 4.2), (36, -46, 4.4), (24, -47, 3.8), (12, -40, 3.), (30, -2, 4.4), (38, -3, 3.4), (-10, -3, 4.), (22, -3, 4.))): q = W_(u, v); f.orb(q[0], min(GROUND - 1, q[1]), r * (1 - .25 * k), r * .84 * (1 - .25 * k), SEA, .24 - .04 * (j % 3), line=SEA[1])
    sparks(f, [(x - 26 + (34 + 26 * k) * math.cos(a), GROUND - 34 + 20 * k - (22 + 8 * (j % 3)) * math.sin(a), 1.2 if j % 2 else .8) for j, a in enumerate(np.linspace(.1, 3.0, 13))], SEA)
def idle(i):
    t, b, l, l2, l3 = sway(i); g = {10: .4, 11: 1., 12: 1., 13: .7, 14: .3}.get(i, 0)          # she rocks as if there were still a sea under her; and she lifts her chin a little more
    return figure(r=.050 * l, lean=-1.2 * l2, chest=6 + .9 * b, head=(-3 - .5 * b, 1 + .3 * l2, .06 + .02 * l2 + .09 * g), hair=(1.3 * l3, -1.6 * l2), arm=((-13, -71), (-3 + .4 * b, -62 - .4 * b), (2, -52), (13, -47)), eyes={19: .5, 20: .12, 21: .55}.get(i, .86), brow=1. + .3 * g)
BACK = ((-13., -71.), (-1., -65.), (11., -61.), (22., -58.))
AT = steps(BASE, None, dict(r=.07, lean=2, chest=4, head=(-1, 1, .10), hair=(-1, 1)), dict(r=.20, lean=5, x=6, chest=2, head=(1, 2, .10), hair=(-4, 3), arm=((-13, -71), (-2, -60), (3, -49), (12, -42)), eyes=.7, brow=1.4), dict(r=.33, lean=8, x=10, chest=0, head=(3, 3, .02), hair=(-7, 5), brow=1.8, eyes=.95), dict(r=-.02, lean=-7, x=-26, y=9, sq=1.03, chest=11, head=(-8, 1, .02), hair=(8, -6), arm=BACK, jaw=.6, eyes=1.05), dict(r=-.33, lean=-9, x=-56, y=0, sq=.97, chest=13, head=(-10, 3, -.04), hair=(11, -10), jaw=1., eyes=1.), dict(r=-.22, lean=-5, chest=10, head=(-7, 2, 0.), hair=(2, 5), jaw=.4), dict(r=.10, lean=1, x=-41, y=3, sq=1., chest=6, head=(-3, 1, .08), hair=(-5, 4), arm=ARM, jaw=0., brow=1.3, eyes=.86), dict(r=-.07, lean=-1, x=-20, y=0, chest=6, hair=(3, -2), brow=1.1, head=(-3, 1, .05)), dict(r=.05, lean=1, x=-5, hair=(-2, 1), brow=1.))
def attack(i):
    f = idle(0) if i == 0 else figure(**AT[i])
    if i == 4: f.smoke([(CX - 12 + 5.6 * n, GROUND - 2.4 - 1.6 * (n % 2), 5.4 - .5 * n, .9) for n in range(9)], SEA, seed=2)
    if i in (5, 6, 7): surf(f, CX - 108 + 3 * (i - 5), (.34, .75, 1.65)[i - 5])
    return f
PRIMP = ((-13., -71.), (0., -76.), (3., -88.), (-7., -97.))
CT = steps(BASE, None, dict(r=.03, chest=5, head=(-3, 1, .02), eyes=.5, arm=((-13, -71), (-1, -63), (7, -55), (15, -57)), hair=(-1, 1)), dict(r=.06, chest=7, head=(-3, 0, .12), eyes=.2, front=0., arm=((-13, -71), (1, -69), (10, -76), (8, -88)), hair=(-2, -2)), dict(r=.09, lean=2, chest=9, head=(-3, 0, .20), eyes=.12, arm=PRIMP, hair=(2, -5), gloss=-52), dict(r=.10, chest=10, sq=1.02, head=(-3, -1, .24), gloss=-30, worn=.95), dict(gloss=-8, worn=1.0, hair=(4, -7)), dict(gloss=14, worn=1.1, r=.08, hair=(3, -5)), dict(gloss=36, worn=2., eyes=.5, r=.03, head=(-3, 0, .16)), dict(gloss=56, eyes=1.05, brow=1.5, r=-.04, lean=-3, chest=11, head=(-6, 1, .06), front=1., arm=BACK, hair=(9, -8)), dict(gloss=-9, r=-.05, lean=-2, chest=9, head=(-5, 1, .05), hair=(3, 2), arm=((-13, -71), (-2, -63), (6, -56), (17, -52)), eyes=.95, brow=1.2), dict(r=.03, lean=0, sq=1., chest=6, head=(-3, 1, .06), hair=(-2, 1), arm=ARM, eyes=.86, brow=1., worn=.95), None)
def cast(i):
    if i in (0, 11): return idle(0)
    f = figure(**CT[i])
    for j, (x, y, a) in enumerate(((-46, -92, 3), (-24, -112, 4), (6, -96, 5), (-52, -58, 5), (20, -62, 6), (34, -40, 7), (-34, -30, 7), (2, -78, 8), (-44, -76, 8), (-14, -54, 4))):
        z = {0: 3.4, 1: 5.6, 2: 2.6}.get(i - a, 0)
        if z: star(f, CX + x, GROUND + y, z, 1.)
    return f
CH = ((-38, -58, 2.6, -1.), (-22, -84, 2., -.4), (10, -60, 2.6, .7), (-30, -42, 1.8, -1.4), (26, -48, 2.2, 1.2))
def shards(k): return tuple((x + v * 26 * k, y - 22 * k + 62 * k * k, z) for x, y, z, v in CH)
HT = steps(BASE, dict(x=7, r=.22, lean=8, chest=-2, head=(5, 2, .36), hair=(-7, -7), jaw=1.1, eyes=.25, brow=-.6, arm=((-13, -71), (-4, -58), (-14, -50), (-26, -54)), chips=shards(.15)), dict(x=13, r=.32, lean=11, chest=-4, head=(8, 3, .48), hair=(-9, -3), eyes=.15, chips=shards(.4)), dict(x=11, r=.06, lean=2, sq=.97, chest=3, head=(1, 2, .12), hair=(5, 4), jaw=.4, eyes=.6, brow=.6, arm=ARM, chips=shards(.7)), dict(x=7, r=-.12, lean=-3, sq=1., chest=8, head=(-4, 2, -.02), hair=(4, -3), jaw=0., eyes=.9, brow=1.6, chips=shards(.95)), dict(x=3, r=.06, lean=1, chest=6, head=(-3, 1, .07), hair=(-3, 1), brow=1.4, chips=shards(1.15)), dict(x=1, r=-.02, lean=0, hair=(1, 0), brow=1.1, eyes=.86, chips=()), None)
def hurt(i): return idle(0) if i == 6 else figure(**HT[i])
DT = steps(BASE, dict(HT[0], crack=.12), dict(HT[1], crack=.25), dict(x=9, r=.10, lean=3, chest=4, head=(-1, 1, .16), hair=(3, 3), jaw=.8, eyes=1.1, brow=-.8, arm=ARM, crack=.45, chips=shards(.8)), dict(r=-.07, lean=-2, x=6, crack=.70, worn=.74, head=(-3, 1, .02), chips=(), hair=(-2, -1)), dict(r=.05, x=5, crack=1., worn=.62, fall=.18, jaw=.5, brow=.4, eyes=1.), dict(r=-.12, x=2, fall=.45, lean=-3, chest=8, worn=.56, brow=1.2, jaw=.2, head=(-5, 1, .04), hair=(3, -3)), dict(r=-.50, x=-2, fall=.75, hair=(6, -8), brow=1.6, jaw=0., arm=BACK, eyes=.95), dict(r=-1.02, x=-6, y=3, fall=1.02, hair=(9, -10)), dict(r=-1.42, x=-8, y=9, lean=0, fall=1.2, chest=4, head=(0, 1, .02), hair=(-5, 5), eyes=.8), dict(r=-1.36, y=10, hair=(3, -2)), dict(r=-1.41, y=9, hair=(0, 1), eyes=.55, brow=1.), dict(eyes=.3))
def death(i):
    f = figure(**DT[min(i, len(DT) - 1)])
    if 6 <= i <= 9: dust(f, CX + 22, GROUND - 1, 9, 36, (.8, 1.2, 1., .5)[i - 6], 6)
    if i in (8, 9): dust(f, CX - 62, GROUND - 1, 9, 30, 1.2 if i == 8 else .7, 4)
    f.gone = {11: .10, 12: .27, 13: .47, 14: .68, 15: .90, 16: 9}.get(i, 0); return f
CLIPS = dict(idle=(idle, 24), attack=(attack, 10), cast=(cast, 12), hurt=(hurt, 7), death=(death, 17)); STRIKES = dict(attack=[5]); VOICE, LIGHT, BITS = 'mannequin', GLOSS, HULL
