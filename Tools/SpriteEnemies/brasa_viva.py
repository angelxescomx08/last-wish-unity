"""Brasa Enfadada: a lump of coal that nobody has to light. She brought her own fan, to get angrier on her own."""
import kit; CANVAS = (322, 186, 168, 166); kit.canvas(*CANVAS)
from kit import *
COAL = ramp('0e0a18', '211b32', '37304e', '565272', '8a88a8', 'd2d6e6'); HOT = ramp('3e0820', '9c1238', 'e83442', 'ff7c48', 'ffd074', 'fffbe2'); PALM = ramp('2a2416', '6a5c22', 'a89a3c', 'dcd070', 'fbf4b8'); BAND = ramp('0c3440', '1c7a80', '54c8b4', 'c4f4dc'); ASH = ramp('4c4860', '8a889c', 'c2c0cc', 'f0eef0'); FUME = ramp('241c30', '3a3048', '584c68', '80748e')
PALETTE = COAL + PALM + BAND + ASH + FUME
#  hot: how lit she is inside (0 out, 1 white). k: how swollen. e1, h1: elbow and fist of the near arm, the one of the fan; fan: its turn and how squashed we see it; e2, h2: the far one. l1, l2: feet. mouth: how open; brow; eyes; top: the flames that come out of her crown; cheek: air held in
BASE = dict(x=0., y=0., lean=0., sq=1., wide=1., k=1., hot=.5, e1=(44., -29.), h1=(45., -47.), fan=(.12, 1.), e2=(-46., -30.), h2=(-37., -18.), l1=(15., 0.), l2=(-14., 0.), mouth=.35, brow=1., eyes=1., top=.62, cheek=0., t=0., loose=(), fall=0., fanat=None)
OUT = ((-29, -12), (-37, -33), (-32, -57), (-14, -72), (10, -78), (29, -63), (38, -39), (31, -14), (9, -6), (-13, -7))
IN = ((-23, -17), (-29, -34), (-25, -51), (-7, -60), (13, -56), (22, -38), (16, -18), (-4, -12))
FACETS = (((0, 1), (1, 0), .40), ((1, 2), (2, 1), .60), ((2, 3), (3, 2), .80), ((3, 4), (4, 3), .66), ((4, 5), (4,), .42), ((5, 6), (5, 4), .27), ((6, 7), (6, 5), .15), ((7, 8), (6,), .10), ((8, 9), (7, 6), .16), ((9, 0), (0, 7), .30))
def figure(**kw):
    p = dict(BASE); p.update(kw); f = Fig(); at = bend(p['x'], p['y'], p['lean'], p['sq'], p['wide'], tall=80); gr = about((0, -36), 0, (0, 0), p['k']); P = lambda *L: [at(gr(q)) for q in L]; R = lambda *L: [at(q) for q in L]; h = p['hot']; t = p['t']; fl = bend(p['x'])
    glow = lambda pts, w, k=1., n=26: tube(pts, w, n)[0] * np.clip(k * (.30 + .72 * h) * (.80 + .4 * noise(X * .22 + t * 6, Y * .22 - t * 9, 5)), 0, 1)
    def lump(pts, c, lo):                                         # a small piece of the same coal: three faces cut with a chisel
        m = poly(pts); x, y = np.mean([q[0] for q in pts]), np.mean([q[1] for q in pts]); f.part(m, COAL, .40 + lo + np.where((X - x) * .55 + (Y - y) < -c * .3, .34, 0.) - np.where((X - x) + (Y - y) * .5 > c * .55, .20, 0.), .3); return m
    def foot(q, hip, lo):
        a = P(hip)[0]; x, y = fl((q[0], q[1])); y = min(GROUND, y); f.slab([(a[0] - 8, a[1]), (x - 7, y - 6), (x + 6, y - 6), (a[0] + 8, a[1])], COAL, .26 + lo, .3); lump([(x - 13, y), (x - 12, y - 5), (x - 5, y - 9), (x + 5, y - 8), (x + 9, y - 3), (x + 8, y)], 8, .06 + lo)
        f.glow(glow([(x - 9, y - 6), (x - 6, y - 3), (x - 7, y - .6)], (.7, .7), .8), HOT); f.glow(glow([(x - 1, y - 8), (x + 1, y - 4), (x, y - .6)], (.6, .6), .7), HOT)
    def arm(sh, el, ha, lo):
        a, e, w = P(sh)[0], R(el)[0], R(ha)[0]; f.limb([a, ((a[0] + e[0]) / 2, (a[1] + e[1]) / 2 - 1), e, ((e[0] + w[0]) / 2, (e[1] + w[1]) / 2), w], (6.4, 5.2, 5.6, 6., 4.6), COAL, lo, lambda q, d: .30 * (np.floor(noise(X * .2, Y * .2, 6) * 3) / 3 - .33), n=36)
        f.glow(glow([(e[0] - 4, e[1] - 3), (e[0], e[1] + 1), (e[0] + 4, e[1] + 3)], (.8, .8), .9), HOT); return w
    def fist(w, lo, s=1.):
        x, y = w; lump([(x - 8 * s, y + 3), (x - 7.4 * s, y - 5), (x - 1 * s, y - 8), (x + 6 * s, y - 6), (x + 7.6 * s, y + 2), (x + 3 * s, y + 7), (x - 5 * s, y + 7)], 8, lo)
        for z in (-3.6, .2, 3.8): f.stroke([(x + z * s, y + 1), (x + (z - .4) * s, y + 6)], COAL[0], .7)
        f.glow(glow([(x - 5 * s, y - 2), (x + 1 * s, y - 3), (x + 5 * s, y - 1)], (.6, .6), .8), HOT)
    # what smokes behind her crown
    n = p['top']
    for x, y, s, z in ((-13, -70, .7, 0.), (3, -74, 1., .3), (16, -70, .75, .6), (26, -61, .5, .15)):
        q = P((x, y))[0]
        if n > .08: f.glow(tongue(q[0], q[1] + 3, 26 * n * s * (1 + .16 * math.sin(tau * (t * 3 + z))), 6.4 * s * min(1, .4 + n), 4 * n * math.sin(tau * (t * 2 + z)) + p['lean'] * .2, t * 3 + z), HOT)
    if p['fall'] > 0: return ruin(f, p, P, lump)
    foot(p['l2'], (-13, -13), -.14); arm((-30, -42), p['e2'], p['h2'], -.10)
    foot(p['l1'], (14, -13), .02)
    # the lump: ten faces around a flat one, and the fire in the joints
    O, I = P(*OUT), P(*IN); f.part(poly(O), COAL, .2)
    for a, b, v in FACETS:
        m = poly([O[k] for k in a] + [I[k] for k in b]); f.ink(m, COAL, v + .16 * (noise(X * .5, Y * .5, 3) - .5) + .10 * (np.floor(noise(X * .13, Y * .13, 6) * 3) / 3 - .33), .35)
    face = poly(I); c = P((-6, -38))[0]; f.ink(face, COAL, .47 - .0065 * (X - c[0]) - .0075 * (Y - c[1]) + .12 * (noise(X * .45, Y * .45, 4) - .5) + .12 * (np.floor(noise(X * .12, Y * .12, 9) * 3) / 3 - .33), .35)
    for a, b in ((O[2], I[2]), (O[3], I[3]), (I[2], I[3])): f.stroke([a, b], COAL[5], .5)
    if h > .7:                                                      # the coal itself starts to go red, from the joints outwards
        for a in range(8): d = tube([I[a], I[(a + 1) % 8]], (7 * (h - .6) * 2,) * 2, 16); f.glow(np.where(d[0] & f.solid & poly(O), .30 * (1.1 - d[3]) * (h - .3) * 1.8, 0), HOT)
    for L, w, k in (((I[0], I[1], ((I[1][0] + I[2][0]) / 2 + 2, (I[1][1] + I[2][1]) / 2), I[2]), .9, .9), ((I[2], I[3], ((I[3][0] + I[4][0]) / 2, I[3][1] + 3), I[4]), .8, .7), ((I[4], ((I[4][0] + I[5][0]) / 2 + 2, (I[4][1] + I[5][1]) / 2), I[5], I[6]), 1.1, 1.), ((I[6], I[7], I[0]), 1.1, 1.), ((I[5], P((30, -44))[0], O[6]), .9, .9), ((I[1], O[1]), .8, .8), ((I[3], P((-9, -66))[0], P((-5, -71))[0], P((-7, -75))[0]), .9, .9), ((I[6], P((22, -11))[0]), .9, .9), ((P((13, -56))[0], P((20, -61))[0], P((18, -66))[0], P((24, -68))[0]), .8, .9)): f.glow(np.where(poly(O), glow(L, (w * .9, w * 1.1, w, w * .8), k), 0), HOT)
    for x, y in ((-24, -63), (-19, -67.4), (3, -75.4), (7, -76.6), (-34, -48)): q = P((x, y))[0]; f.orb(q[0], q[1], 3.4, 1.5, ASH, .1, line=COAL[1])      # ash on her shoulders
    # the face
    ck = p['cheek']
    if ck > .05:
        for x, y, s in ((-29, -30, 1.), (13, -27, 1.1)): q = P((x, y))[0]; m, nx, ny = f.orb(q[0], q[1], (6 + 5 * ck) * s, (5 + 5 * ck) * s, COAL, .06); f.glow(np.where(m, np.clip(.30 + .5 * ck - .35 * (nx * nx + ny * ny), 0, 1), 0), HOT)
    o = p['mouth']; lip = P((-25, -31 + 2 * ck), (-19, -34 - 2 * o), (-10, -31.6 - 2 * o), (-2, -34.4 - 2 * o), (7, -31 - o), (13, -34 + 2 * ck), (12, -26 + 4 * o), (5, -23 + 9 * o), (-7, -21.6 + 10 * o), (-18, -23 + 9 * o), (-24, -26 + 4 * o))
    if ck > .5: q = P((-10, -27))[0]; f.orb(q[0], q[1], 4.4, 3.6, COAL, .1); f.glow(np.where(np.hypot((X - q[0]) / 2.6, (Y - q[1]) / 1.8) < 1, .8, 0), HOT)
    else:
        m = poly(lip); f.flat(m, COAL[0]); q = P((-6, -20 + 6 * o))[0]; f.glow(np.where(m, np.clip((.42 + .62 * h) * (1.25 - np.hypot((X - q[0]) / 24, (Y - q[1]) / 13)), .16, 1), 0), HOT)
        T = lambda a, b, d: f.slab(P((a - 2.6, b), (a + 2.6, b), (a + .4, b + d)), COAL, .72 if d > 0 else .5)
        for a, b, d in ((-20, -33.6 - 2 * o, 5.6 + 2 * o), (-13.4, -32.8 - 2 * o, 4.8 + 2 * o), (-6, -33.4 - 2 * o, 5 + 2 * o), (1, -33.6 - 1.6 * o, 5.4 + 2 * o), (8, -32.4 - o, 5 + o), (-16, -22.4 + 9 * o, -4 - 2 * o), (-9, -21 + 10 * o, -4.4 - 2 * o), (-1.6, -21.6 + 10 * o, -4.4 - 2 * o), (6, -23.4 + 8.6 * o, -4 - o)): T(a, b, d)
    for x, w, s in ((-18, 5.2, 1), (2, 6.2, -1)):
        q = P((x, -44))[0]; f.flat((np.hypot((X - q[0]) / (w + 1.4), (Y - q[1]) / 5.6) < 1) & poly(O), COAL[0]); ey = p['eyes']
        if ey > .1: f.eye(q[0], q[1], w, 4.6, HOT, ey, (.55 * p['brow']) * s, COAL[0], look=(-1, .6), k=1.15); f.flat((np.abs(X - q[0] + 1.4) < .9) & (np.abs(Y - q[1] - .8) < 1.7 * ey), COAL[0])
        else: f.glow(tube([(q[0] - w, q[1] + s), (q[0] + w, q[1] - s)], (.8, .8), 12)[0] * .6, HOT)
        b = 2.4 * p['brow']; z = -1.6 + 1.6 * min(1, ey); f.slab(P((x - s * 9, -52.4 - b - z * 0), (x - s * 7, -47.6 - b), (x + s * 7.4, -45.4 + b - z), (x + s * 8.6, -49.6 + b - z)), COAL, .78, .25); f.stroke(P((x - s * 8.4, -51.6 - b), (x + s * 8, -49 + b - z)), COAL[5], .6)
    # the fan of plaited palm, and the fist that holds it
    w = arm((30, -42), p['e1'], p['h1'], .08); palm(f, *(p['fanat'] or (*w, *p['fan'])))
    fist(w, .06, -1)
    fist(R(p['h2'])[0], -.04)
    for x, y, s in p['loose']: q = (CX + x, min(GROUND - s, GROUND + y)); lump([(q[0] - s, q[1] + s * .8), (q[0] - s, q[1] - s * .4), (q[0], q[1] - s), (q[0] + s, q[1] - s * .2), (q[0] + s * .7, q[1] + s * .9)], s, .1)
    f.p = p; return f
def palm(f, x, y, a, z):                                          # her fan: plaited palm with a painted hem
    F = lambda u, v: (x + u * z * math.cos(a) + v * math.sin(a), y + u * z * math.sin(a) - v * math.cos(a)); f.limb([F(0, -12), F(0, 2), F(0, 16)], (2.2, 2., 2.2), PALM, -.05, n=20)
    m = ring([F(*q) for q in ((-5, 13), (-13, 15), (-15.6, 24), (-14, 34), (-5, 37.6), (5, 37.6), (14, 34), (15.6, 24), (13, 15), (5, 13))]); u = ((X - x) * math.cos(a) + (Y - y) * math.sin(a)) / math.copysign(max(.25, abs(z)), z); v = (X - x) * math.sin(a) - (Y - y) * math.cos(a)
    k = (np.floor(u / 4) + np.floor(v / 4)) % 2; ch = np.where(k == 0, np.floor(u / 1.34) % 3 == 1, np.floor(v / 1.34) % 3 == 1); f.part(m, PALM, relief(m, 4) * .5 + .34 - .20 * ch - .10 * k, .2)
    e = (np.abs(u) / 15) ** 4 + (np.abs(v - 25) / 12.4) ** 4; e = m & (e > .52) & (e < .86); f.flat(e, BAND[2]); f.flat(e & ((np.floor(u / 2.6) + np.floor(v / 2.6)) % 2 == 0), BAND[1])
def ruin(f, p, P, lump):                                           # she comes apart along her own joints
    k = p['fall']; O, I = P(*OUT), P(*IN); C = P((-4, -36))[0]; parts = [([O[q] for q in a] + [I[q] for q in b], v) for a, b, v in FACETS] + [([I[0], I[1], I[2], C, I[7]], .36), ([I[2], I[3], I[4], C], .5), ([I[4], I[5], I[6], C], .34), ([I[6], I[7], C], .24)]
    order = sorted(range(len(parts)), key=lambda n: np.mean([q[1] for q in parts[n][0]]))
    if k > .6: [lump([(CX + p['x'] + a - 9, GROUND), (CX + p['x'] + a - 10, GROUND - 7 * k), (CX + p['x'] + a, GROUND - 13 * k), (CX + p['x'] + a + 9, GROUND - 8 * k), (CX + p['x'] + a + 10, GROUND)], 9, -.16) for a in (-22, 18, -4)]
    for n in order:
        pts, v = parts[n]; x, y = np.mean([q[0] for q in pts]), np.mean([q[1] for q in pts]); d = (n * 7 % 5) / 5; e = min(1, max(0, k * 1.5 - .5 * d)); e = e * e; low = max(q[1] for q in pts) - y; tx = CX + p['x'] + (x - CX - p['x']) * 1.10 + (d - .4) * 10; rr = 9.5 + 3.5 * d; ty = GROUND - rr * .74 - max(0, 24 - abs(tx - CX - p['x'] + 2) * .8) * (.25 + .85 * d); r = (d - .4) * 1.2 * e; s = 1.; X0, Y0 = x + (tx - x) * e, y + (ty - y) * e; c, z = math.cos(r) * s, math.sin(r) * s
        g = [math.atan2(b - y, a - x) for a, b in pts]; pts = [(a + (x + rr * (1.1 + .25 * math.cos(u * 3 + n)) * math.cos(u) - a) * e, b + (y + rr * (.8 + .2 * math.sin(u * 2 + n)) * math.sin(u) - b) * e) for (a, b), u in zip(pts, g)]
        q = [(X0 + (a - x) * c - (b - y) * z, min(GROUND + .5, Y0 + (a - x) * z + (b - y) * c)) for a, b in pts]; m = lump(q, rr, v - .30) if e > .45 else poly(q); e > .45 or f.part(m, COAL, v + .06 + .14 * (noise(X * .4, Y * .4, 3) - .5) + .12 * (np.floor(noise(X * .13, Y * .13, 6) * 3) / 3 - .33), .35); e > .45 or f.stroke(q[:2], COAL[4], .5, m)
        if p['hot'] > .05 and n % 2: f.glow(np.where(m, tube([((q[0][0] + q[1][0]) / 2, (q[0][1] + q[1][1]) / 2), (X0, Y0), (X0 + 3, Y0 + 3)], (.8, .8), 14)[0] * p['hot'], 0), HOT)
        if n % 3 == 0 and k > .5: f.orb(X0 - 2, min(y for _, y in q) + 1.4, 3.6, 1.4, ASH, .06, line=COAL[1])
    if p['fanat']: palm(f, *p['fanat'])
    f.p = p; return f
def idle(i):
    t, b, l, l2, l3 = sway(i); fan = {5: (-.20, .75), 6: (.30, .45), 7: (-.24, .8), 8: (.32, .45), 9: (-.20, .85), 10: (.2, .7)}.get(i, (.12 + .05 * l2, 1.)); w = 5 <= i <= 10; tap = 4 if i in (14, 15, 18, 19) else 0      # she fans herself: nobody asked her to
    return figure(k=1 + .018 * b, sq=1 + .010 * l, lean=1.2 * l, hot=.5 + .08 * l + (.05 * (i - 4) if w else max(0, .3 - .05 * (i - 10)) if i > 10 else 0), top=.62 + .10 * l2 + (.14 * (i - 4) if w else max(0, .7 - .12 * (i - 10)) if i > 10 else 0), t=t, fan=fan, h1=(45 - (3 if w and i % 2 else 0), -47 - .8 * b), e1=(44, -29 - .4 * b), h2=(-37 - .6 * l2, -18 - .5 * b), e2=(-46 - .5 * l2, -30 - .6 * b), l2=(-14, -tap * .5) if tap else (-14, 0), mouth=.35 + .08 * l + (.1 if w else 0), eyes={20: .5, 21: .06, 22: .55}.get(i, 1.), brow=1 + .15 * b)
AT = steps(BASE, None, dict(lean=5, sq=.96, k=.98, hot=.62, mouth=.2, cheek=.2, brow=1.2, h1=(43, -52), e1=(45, -33), fan=(-.25, .7), h2=(-36, -26), e2=(-47, -34), top=.8, t=.1), dict(lean=11, sq=.92, k=1.06, hot=.8, cheek=.65, eyes=.7, h1=(45, -56), e1=(48, -36), fan=(.5, .6), h2=(-34, -34), e2=(-48, -36), top=1.1, t=.2, x=5), dict(lean=16, sq=.98, k=1.17, hot=1.02, cheek=1., eyes=.45, h1=(52, -66), e1=(54, -42), fan=(.9, .9), h2=(-40, -46), e2=(-54, -40), top=1.6, t=.3, x=8, l2=(-10, -3)),
    dict(x=-16, y=13, lean=-15, sq=1.05, k=1.10, hot=1.12, cheek=0., mouth=.9, eyes=1.15, h1=(34, -84), e1=(48, -64), fan=(.6, 1.), h2=(-54, -56), e2=(-52, -44), l1=(24, -9), l2=(-6, -14), top=1.5, t=.4), dict(x=-32, y=0, lean=-20, sq=.93, wide=1.05, k=1.04, hot=1.05, mouth=1.45, h1=(8, -76), e1=(36, -70), fan=(-1.0, 1.), h2=(-58, -34), e2=(-52, -44), l1=(24, 0), l2=(-22, 0), top=.5, t=.5), dict(x=-32, lean=-16, sq=.90, k=.98, hot=.55, mouth=1.1, eyes=.9, h1=(10, -70), e1=(36, -64), fan=(-1.1, 1.), top=.2, t=.6),
    dict(x=-20, y=5, lean=-4, sq=.99, wide=1., k=.95, hot=.26, mouth=.4, brow=.5, h1=(34, -54), e1=(42, -40), fan=(-.4, .9), h2=(-42, -24), e2=(-48, -34), l1=(16, -5), l2=(-16, -2), top=.12, t=.7), dict(x=-7, y=0, lean=3, sq=.97, k=.97, hot=.34, mouth=.25, h1=(42, -46), e1=(44, -31), fan=(.3, .6), h2=(-37, -20), e2=(-46, -31), l1=(15, 0), l2=(-14, -4), top=.3, t=.8, brow=.8), dict(x=-1, lean=1, sq=.99, k=.99, hot=.44, l2=(-14, 0), h1=(45, -46), fan=(-.05, .85), top=.5, t=.9, brow=1.))
def attack(i):
    f = idle(0) if i == 0 else figure(**AT[i]); q = f.p
    if i == 3: sparks(f, [(CX + 8 + 46 * math.cos(k * .9), GROUND - 44 + 42 * math.sin(k * .9), 1.2) for k in range(7)], HOT)
    if i == 4: dust(f, CX + 14, GROUND - 1, 7, 26, .9, 3, FUME)
    if i == 5: f.glow(np.maximum(blast(CX - 92, GROUND - 30, 32, 1.1, 5), jet(CX - 58, GROUND - 26, math.pi + .05, 44, 22, .3, 0., 1.1)) * (~f.solid | (X < CX - 74)), HOT); dust(f, CX - 60, GROUND - 1, 9, 42, 1., 5, FUME); sparks(f, [(CX - 92 + 38 * math.cos(k * .8 + 1.4), GROUND - 32 + 34 * math.sin(k * .8 + 1.4), 1.3) for k in range(8)], HOT); f.smoke([(CX - 14 + 13 * k, GROUND - 78 - 5 * k, 5 + k, .9) for k in range(3)], FUME, seed=3)
    if i == 6: f.glow(blast(CX - 96, GROUND - 34, 34, .42, 7) * (~f.solid), HOT); f.smoke([(CX - 96 + 13 * math.cos(k * 1.6), GROUND - 46 + 11 * math.sin(k * 1.6), 9 - k % 3, .9) for k in range(5)] + [(CX - 24 + 12 * k, GROUND - 82 - 6 * k, 6 + k, .9) for k in range(4)], FUME, seed=4)
    if i == 7: f.smoke([(CX - 16 + 9 * math.sin(k * 2), GROUND - 78 - 9 * k, 6.5 - k, .9) for k in range(4)] + [(CX - 98, GROUND - 58, 6, .9), (CX - 88, GROUND - 66, 4, .9)], FUME, seed=5)
    if i == 8: f.smoke([(CX - 2 + 6 * math.sin(k * 2), GROUND - 80 - 8 * k, 4.4 - k, .9) for k in range(3)], FUME, seed=6)
    return f
CT = steps(BASE, None, dict(lean=3, sq=.97, h1=(40, -48), fan=(-.35, .8), e1=(44, -31), hot=.45, mouth=.2, t=.1), dict(lean=6, sq=.94, h1=(46, -50), fan=(.5, .45), eyes=.7, hot=.55, h2=(-34, -30), e2=(-46, -34), t=.2), dict(lean=3, sq=.97, k=1.02, h1=(38, -50), fan=(-.55, .9), hot=.68, top=.9, eyes=.4, mouth=.1, t=.3), dict(lean=1, sq=1., k=1.05, h1=(47, -54), fan=(.55, .5), hot=.82, top=1.3, h2=(-40, -44), e2=(-52, -36), eyes=.3, t=.42), dict(sq=1.03, k=1.09, h1=(38, -54), fan=(-.6, .95), hot=.96, top=1.8, h2=(-44, -52), e2=(-55, -38), eyes=.2, t=.5), dict(lean=-2, sq=1.05, k=1.13, h1=(50, -58), fan=(.6, .5), hot=1.1, top=2.2, eyes=1.2, brow=1.4, mouth=.9, t=.58), dict(lean=-3, k=1.12, h1=(42, -58), fan=(-.4, 1.), hot=1.12, top=2.1, mouth=1.05, t=.66), dict(lean=-1, sq=1.02, k=1.08, h1=(48, -54), fan=(.4, .6), hot=1., top=1.7, mouth=.7, h2=(-42, -38), e2=(-52, -36), t=.75), dict(sq=1., lean=0, k=1.04, h1=(44, -50), e1=(44, -30), fan=(-.1, .9), hot=.84, top=1.2, mouth=.45, brow=1.1, h2=(-39, -26), e2=(-48, -32), eyes=1.05, t=.84), dict(k=1.01, hot=.66, top=.85, h1=(45, -48), fan=(.15, 1.), h2=(-37, -19), e2=(-46, -30), mouth=.36, brow=1., eyes=1., t=.93), None)
def cast(i):
    if i in (0, 11): return idle(0)
    f = figure(**CT[i])
    if i in (3, 5, 7): f.glow(sum(tube([(CX + 60, GROUND - 60 + 9 * k), (CX + 50, GROUND - 56 + 9 * k), (CX + 40, GROUND - 58 + 9 * k)], (.6, .9), 14)[0] * .5 for k in range(3)) * (~f.solid), BAND)
    if 4 <= i <= 8:
        q = (.55, .8, 1.1, 1., .6)[i - 4]                          # the fire she has fanned goes up round her
        for x, h, w, z in ((-60, 30, 7, .1), (-48, 58, 9, .45), (-34, 88, 10, .8), (-14, 104, 11, .2), (12, 112, 11, .6), (34, 92, 10, .95), (50, 62, 9, .35), (62, 34, 7, .7)): f.glow(np.where(~f.solid & (Y < GROUND), tongue(CX + x, GROUND - 1, h * q * (1 + .16 * math.sin(tau * (i * .37 + z))), w * (.7 + .4 * q), -x * .16, i * .37 + z) * .56, 0), HOT)
        sparks(f, [(CX - 44 + 11 * k + 3 * math.sin(k * 2 + i), GROUND - 40 - (k * 29 + i * 13) % 74, 1.3 if (k + i) % 2 else .8) for k in range(9)], HOT)
    return f
HT = steps(BASE, dict(x=9, lean=17, sq=.96, hot=.8, mouth=1.1, eyes=1.15, brow=.2, h1=(56, -66), e1=(52, -42), fan=(1.2, .9), h2=(-52, -56), e2=(-52, -40), l1=(18, 0), l2=(-9, -9), top=1.3, t=.1), dict(x=15, y=5, lean=22, sq=.95, hot=.95, mouth=1.3, eyes=.3, h1=(60, -72), fan=(1.6, .7), h2=(-56, -64), l1=(20, -4), l2=(-6, -15), top=1.6, t=.2), dict(x=14, y=0, lean=9, sq=.90, wide=1.05, hot=1., mouth=.4, eyes=.6, brow=1.2, h1=(50, -46), e1=(50, -28), fan=(.9, .9), h2=(-42, -26), e2=(-50, -32), l1=(16, 0), l2=(-15, 0), top=1.3, t=.35), dict(x=9, lean=-4, sq=1., wide=1., hot=.95, mouth=.8, eyes=1.1, brow=1.5, h1=(46, -54), e1=(47, -34), fan=(-.2, 1.), h2=(-44, -34), e2=(-52, -34), top=1.2, k=1.05, t=.5), dict(x=4, lean=-1, hot=.78, mouth=.5, brow=1.2, eyes=1., h1=(45, -49), e1=(44, -30), fan=(.2, .9), h2=(-38, -21), e2=(-47, -31), k=1.02, top=.9, t=.7, l2=(-14, -4)), dict(x=1, lean=0, hot=.6, mouth=.4, k=1., top=.7, l2=(-14, 0), h1=(45, -47), fan=(.12, 1.), t=.9), None)
def hurt(i):
    f = idle(0) if i == 6 else figure(**HT[i])
    if i in (1, 2): sparks(f, [(CX - 40 + 11 * k, GROUND - 82 - (k * 17 + 8 * i) % 26, 1.2) for k in range(6)], HOT)
    return f
DT = steps(BASE, dict(HT[0]), dict(HT[1]), dict(x=12, y=0, lean=6, sq=.98, k=1.12, hot=1.15, cheek=1., mouth=0., eyes=1.1, brow=.4, h1=(52, -54), e1=(54, -36), fan=(.5, .9), h2=(-46, -44), e2=(-56, -36), l1=(16, 0), l2=(-14, 0), top=2., t=.3), dict(k=1.2, lean=3, hot=1.2, eyes=.35, brow=-.3, top=2.3, t=.4, h1=(56, -58), fan=(.8, .9)), dict(k=1.04, lean=1, sq=.96, hot=.5, cheek=.55, eyes=.6, brow=-.7, top=.3, t=.5, h1=(50, -44), e1=(50, -28), fan=(1., .8), h2=(-42, -20), e2=(-50, -30)), dict(k=.98, sq=.93, hot=.2, cheek=0., mouth=.12, eyes=.4, brow=-1., top=0., t=.6, h1=(46, -30), e1=(46, -26), fan=(1.6, .8), h2=(-38, -13), e2=(-46, -26)), dict(sq=.91, hot=.06, mouth=.05, eyes=.05, h1=(44, -24), e1=(44, -24), fan=(1.9, .8)), dict(fall=.36, hot=.25, fanat=(CX + 60, GROUND - 22, 2.2, .8)), dict(fall=.68, hot=.18, fanat=(CX + 66, GROUND - 9, 1.9, .6)), dict(fall=1., hot=.14, fanat=(CX + 60, GROUND - 5, 1.55, .32)), dict(hot=.1))
def death(i):
    f = figure(**DT[min(i, len(DT) - 1)])
    if i in (4, 5, 6): f.smoke([(CX + 6 - 9 * k - 5 * (i - 4), GROUND - 34 - 80 * (k > 9) - 5 * k, 0, .9) for k in range(1)] + [(CX - 6 + 9 * math.sin(k * 2 + i), GROUND - 80 - 9 * k - 4 * (i - 4), 7.5 - 1.2 * k + (i - 4), .9) for k in range(4)], FUME, seed=3)
    if 7 <= i <= 9: dust(f, CX + 8, GROUND - 1, 10, 42 + 4 * (i - 7), 1.2 - .25 * (i - 7), 5, FUME)
    if i >= 9: f.smoke([(CX + 6 + 4 * math.sin(k * 1.4 + i * .8), GROUND - 26 - 9 * k - 2 * (i - 9), max(0, 4.4 - .7 * k), .9) for k in range(5)], FUME, seed=8)
    f.gone = {11: .10, 12: .27, 13: .47, 14: .68, 15: .90, 16: 9}.get(i, 0); return f
CLIPS = dict(idle=(idle, 24), attack=(attack, 10), cast=(cast, 12), hurt=(hurt, 7), death=(death, 17)); STRIKES = dict(attack=[5]); VOICE, LIGHT, BITS = 'cinderling', HOT, COAL
