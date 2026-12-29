"""Despensa Congelada: open, it is a mouth. It keeps its eyes in jam jars on the top shelf, licks the floor with a string of sausages, and moves the way everybody moves one: corner by corner."""
import kit; CANVAS = (296, 164, 184, 142); kit.canvas(*CANVAS)
from kit import *
CREAM = ramp('38283e', '7e6672', 'c6ae9c', 'f0e0bc', 'fffbea'); ICE = ramp('0b1236', '1c3c78', '3c80b8', '8accea', 'e4faff'); BRASS = ramp('38200e', '93641e', 'dca83c', 'fff0a0'); SAUS = ramp('3e0c1a', '8e2422', 'd6533a', 'fc9c74'); CLOTH = ramp('5a0f24', 'c02a34', 'f2745a', 'ffe6cc'); JAR = ramp('16382e', '3f7a4c', '9ec46c', 'e6f0ac'); YOLK = ramp('8a4a10', 'f0b428', 'fff2b0'); CARD = ramp('281650', '6038a8', 'b894f0', 'fff8e8'); VOID = ramp('06060f', '10132c'); COLD = ramp('17417c', '3a9ad8', '9cecfa', 'ffffff')
PALETTE = CREAM + ICE + BRASS + SAUS + CLOTH + JAR + YOLK + CARD + VOID
WD = 48.
#  r: how it tips, always on one of its corners; th: how far the door is open (0 shut, 1.57 edge on, 3 flung back); j1, j2: where each jar has slid (x, y, tilt); eyes, brow, look; s: the string of sausages, four points from the sill; rim: how much frost has grown on it; jaw: how far the ice of above and below part; drip: how much of it has melted; food: whether the shelves are still full; cards: the corners of what it swallowed
BASE = dict(x=0., y=0., r=0., sq=1., wide=1., lean=0., th=1.95, j1=(0., 0., 0.), j2=(0., 0., 0.), eyes=.95, brow=.5, look=(-1.8, .4), s=((-13., 4.), (-21., 12.), (-33., 14.), (-43., 9.)), rim=0., jaw=0., drip=0., food=1., off=(0., 0., 0.), dial=0., tongue=1.)
def figure(**kw):
    p = dict(BASE); p.update(kw); f = Fig(); at = bend(p['x'], p['y'], p['lean'], p['sq'], p['wide'], tall=90); tip = about((-22, 0) if p['r'] < 0 else (30, 0), p['r']); G = lambda q: at(tip(q)); P = lambda *L: [G(q) for q in L]; sc = lambda k=.2: k * (noise((X - p['x']) * .12, (Y + p['y']) * .12, 5) - .5)
    dr = p['drip']
    # its flank, and the feet it hardly uses
    for x in (31, -19, 18): q = P((x, -2.4 - (3 if x > 30 else 0)))[0]; f.orb(q[0], min(GROUND - 1.4, q[1]), 4., 2.8, BRASS, -.1)
    m = f.form(P((14, -86), (26, -91), (34, -86), (37, -74), (38, -42), (36.6, -8), (31, -5), (18, -2)), CREAM, 6, -.32, .10); f.stroke(P((35, -80), (36, -44), (34.6, -9)), CREAM[1], .6, m)
    for y in (-20, -28, -36): f.stroke(P((29.6, y), (34, y - 1.4)), CREAM[0], .7, m)
    # the front, round-shouldered, with a belly
    F_ = [(-24, -2), (-26, -20), (-26.6, -44), (-25.6, -72), (-22, -83), (-12, -87.4), (12, -87.4), (22, -83), (25.6, -72), (26.6, -44), (26, -20), (24, -2)]; body = f.form(P(*F_), CREAM, 7, .06, .12)
    # inside: blue, cold, and further back than it should be
    IN = P((-21, -14), (-22, -40), (-21.4, -68), (-17, -77), (0, -79.6), (17, -77), (21.4, -68), (22, -40), (21, -14), (0, -12.6)); inn = ring(IN); f.flat(grow(inn), CREAM[0]); o = G((0, -44)); f.ink(inn, VOID + ICE[:3], .10 + .34 * np.clip((Y - o[1]) / -36, 0, 1) ** 1.4 + .16 * (noise(X * .22, Y * .3, 6) - .5), .5)
    up = -45 - p['jaw'] * .5; lo_ = -16 + p['jaw'] * .1
    # the top shelf and what is on it: preserves
    if p['food'] > .1:
        for x, h, w in ((-19, 9, 2.6), (19.4, 11, 2.4)): f.form(P((x - w, up - 1), (x - w, up - h), (x - w * .4, up - h - 3), (x + w * .4, up - h - 3), (x + w, up - h), (x + w, up - 1)), ICE, 2, -.26)
    for x, w, h, d, n in ((-11.2, 8.2, 9.8, p['j1'], 1), (8.6, 9.8, 11.2, p['j2'], -1)):
        g = d[2] + n * .10 * p['brow']; J = about((x, up - 1), g, (d[0], d[1])); K = lambda *L: P(*[J((x + u, up - 1 - v)) for u, v in L]); c = K((0, h * .92))[0]; e = p['eyes']
        m = f.form(K((-w * .9, 1), (-w, h * .5), (-w * .98, h * 1.3), (-w * .7, h * 1.8), (w * .7, h * 1.8), (w * .98, h * 1.3), (w, h * .5), (w * .9, 1), (0, 0)), JAR, 4, .02, line=VOID[0])
        z = np.hypot((X - c[0]) / (w * .80), (Y - c[1]) / (h * .80)) < 1; f.flat(z & m, CARD[3]); lid = (Y - c[1]) < h * .8 * (1 - 2 * min(1, e)) + (X - c[0]) * n * .34 * p['brow'] * (e < 1.1); i_ = np.hypot(X - c[0] - p['look'][0], Y - c[1] - p['look'][1])
        f.glow(np.where(z & m & ~lid & (i_ < w * .50), .37 - .15 * (Y > c[1] + p['look'][1] + 1.4), 0), COLD); f.flat(z & m & ~lid & (i_ < w * .23), VOID[0]); f.ink(z & m & lid, JAR, .55 - .03 * (X - c[0]), .3); f.flat(z & m & lid & ((Y - c[1]) > h * .8 * (1 - 2 * min(1, e)) + (X - c[0]) * n * .34 * p['brow'] - 1.5), JAR[0]); f.stroke(K((-w * .72, h * .5), (-w * .74, h * 1.2)), CARD[3], .6, m)
        f.form(K((-w * 1.12, h * 1.46), (-w * .9, h * 2.02), (0, h * 2.22), (w * .9, h * 2.02), (w * 1.12, h * 1.46), (w * .5, h * 1.66), (0, h * 1.54), (-w * .5, h * 1.66)), CLOTH, 3, .04); [f.stroke(K((u * w, h * 1.62), (u * w * .8, h * 2.06)), CLOTH[3], .55) for u in (-.5, 0, .5)]; f.stroke(K((-w * .8, h * 1.68), (0, h * 1.76), (w * .8, h * 1.68)), BRASS[2], .55)
    f.form(P((-22, up - 1.6), (22, up - 1.6), (22, up + 2), (-22, up + 2)), ICE, 1.6, .06)
    # its teeth: the ice of above, and the ice of below
    jw = p['jaw'] * .1 + 1
    for k, h in enumerate((9, 13, 8, 11.6, 7.4, 13.6, 9)):
        x = -18.6 + k * 6.2; h = h * (1 - .8 * dr) * jw; f.form(P((x - 3.2, up + 1), (x - 1.8, up + 1 + h * .55), (x + .2, up + 1.6 + h, 1), (x + 1.8, up + 1 + h * .5), (x + 3.2, up + 1)), ICE, 2.2, .20, line=VOID[0]); f.stroke(P((x - 1.2, up + 2), (x - .4, up + 1 + h * .6)), ICE[4], .5)
    if p['food'] > .1:                                             # what it has kept: a cheese, and the corner of a couple of cards
        f.form(P((1, -17, 1), (1, -23.6, 1), (17, -30, 1), (19.4, -25, 1), (19.4, -17, 1)), YOLK, 2, -.10); [f.flat(np.hypot((X - q[0]) / 1.6, (Y - q[1]) / 1.3) < 1, YOLK[0]) for q in P((8, -21), (14, -23.4), (13, -19))]
        for x, y, g in ((-9., -23, .16), (-16.4, -22.6, -.24)): J = about((x, y), g); m = f.slab(P(*[J((x + u, y + v)) for u, v in ((-4.4, -8), (4.4, -8), (4.4, 8), (-4.4, 8))]), CARD, .97); f.slab(P(*[J((x + u, y + v)) for u, v in ((-3, -6.6), (3, -6.6), (3, 8), (-3, 8))]), CARD, .42, line=CARD[1]); q = P(J((x, y - 2)))[0]; f.flat((np.abs(X - q[0]) + np.abs(Y - q[1]) < 2.3), CARD[2])
    for k, h in enumerate((7, 10, 6, 8.6, 5.4, 9.4, 7)):
        x = -18.6 + k * 6.2; h = h * (1 - .8 * dr) * jw; f.form(P((x - 3.2, lo_ + 3.4), (x - 1.6, lo_ - h * .4), (x, lo_ - h, 1), (x + 1.8, lo_ - h * .3), (x + 3.2, lo_ + 3.4)), ICE, 2.2, .10, line=VOID[0])
    sill = f.form(P((-24, -15.6), (0, -13.8), (24, -15.6), (24, -11.6), (0, -9.8), (-24, -11.6)), CREAM, 2.4, .14)
    # the drawer of the ice, a plate with its maker's name scratched off, and rust
    f.stroke(P((-20, -9), (0, -7.4), (20, -9)), CREAM[1], .6, body); q = P((0, -5))[0]; f.form(P((-6, -6.4), (6, -6.4), (5, -3), (-5, -3)), BRASS, 2, .1); f.stroke(P((-3.4, -4.8), (3.4, -4.6)), BRASS[0], .5)
    for x, y, z in ((22.6, -20, 1.8), (-23.6, -30, 1.4), (23.4, -66, 1.5)): q = P((x, y))[0]; f.flat((np.hypot((X - q[0]) / z, (Y - q[1]) / (z * 1.5)) < 1) & body, CREAM[1]); f.flat((np.hypot((X - q[0]) / z, (Y - q[1]) / (z * 1.5)) < .5) & body, SAUS[1])
    q = P((0, -82.6))[0]; f.orb(q[0], q[1], 4.6, 4., BRASS, .06); f.orb(q[0], q[1], 2.8, 2.4, CREAM, .2); a = -2.4 + p['dial']; f.stroke([q, (q[0] + 2.8 * math.cos(a), q[1] + 2.4 * math.sin(a))], SAUS[1], .6)        # the wheel of the cold
    # the tongue
    if p['tongue'] > .02:
        A = G((-7, -19)); z = p['tongue']; L = [A] + [(CX + p['x'] + x * z - 7 * (1 - z), min(GROUND - 2.4, G((0, -14))[1] + y * z)) for x, y in p['s']]; n_ = 5
        for k in range(n_):
            a, b = curve(L, (k + .04) / n_), curve(L, (k + .96) / n_); mid = curve(L, (k + .5) / n_); d = math.dist(a, b) or 1; nx, ny = (b[1] - a[1]) / d, -(b[0] - a[0]) / d; mid = (mid[0] + nx * 1.4, mid[1] + ny * 1.4); f.limb([a, ((a[0] + mid[0]) / 2 + nx * .4, (a[1] + mid[1]) / 2 + ny * .4), mid, ((b[0] + mid[0]) / 2 + nx * .4, (b[1] + mid[1]) / 2 + ny * .4), b], (1.5, 3.7, 4., 3.7, 1.5), SAUS, .10 - .07 * (k % 2), n=26); f.stroke([(mid[0] - 2.2, mid[1] - 1.8), (mid[0] + .8, mid[1] - 2.2)], SAUS[3], .7)
            if k: q = curve(L, k / n_); f.flat(np.hypot(X - q[0], Y - q[1]) < 1.5, CLOTH[3]); f.flat(np.hypot(X - q[0] - .6, Y - q[1] - .6) < .8, SAUS[0])
    # the snow on its head, and the ice of its eaves
    if dr < .95:
        z = 1 - dr; f.form(P((-26, -76), (-27, -82), (-20, -88 - 2 * z), (-8, -89 - 5 * z), (6, -90 - 4 * z), (20, -91 - 4 * z), (33, -90 - 3 * z), (38, -84), (36, -78), (30, -83), (24, -81), (16, -86), (8, -84.6), (0, -87), (-9, -85), (-15, -86), (-21, -79)), ICE, 4, .26, .10)
        for x, y, h in ((-24, -78, 9), (26, -81, 7), (33.6, -82, 11), (18, -84, 5)): f.form(P((x - 2, y), (x - .4, y + h * z, 1), (x + 2, y)), ICE, 2, .24)
    # the door: an arm forty pounds heavy
    th = p['th']; c, s = math.cos(th), math.sin(th); ox, oy, og = p['off']; loose = about((-25, -10), og, (ox, oy)); D = lambda a, v, t=0.: G(loose((-25 + a * WD * c - t * s, -9 - v + a * WD * s * .13 + t * c * .13))); OUT = [(0, 3), (0, 64), (.05, 71), (.16, 75.6), (.84, 75.6), (.95, 71), (1, 64), (1, 3), (.96, .4), (.04, .4)]
    for t in (0, 1.4, 2.8, 4.2): f.part(poly([D(a, v, t) for a, v in OUT]), CREAM, .30 if t < 4 or c < .12 else .62, line=CREAM[0])
    if c > .10:                                                    # from outside: enamel, a latch, and a note
        m = poly([D(a, v, 4.2) for a, v in OUT]); f.ink(m, CREAM, relief(m, 6) + .02 + sc(), .5); f.stroke([D(a, v, 4.2) for a, v in ((.09, 6), (.09, 63), (.2, 70), (.8, 70), (.91, 63), (.91, 6), (.09, 6))], CREAM[2], .7, m, 90); q = [D(a, v, 5) for a, v in ((.80, 34), (.97, 34), (.97, 42), (.80, 42))]; f.slab(q, BRASS, .6, .2, .3); f.limb([D(.88, 38, 6), D(.80, 33, 8), D(.66, 31, 8)], (2., 1.8, 2.2), BRASS, .1, n=16)
        for v in (10, 60): f.slab([D(a, w, 4.6) for a, w in ((0, v), (.16, v), (.16, v + 5), (0, v + 5))], BRASS, .55, .1, .3)
        f.slab([D(a, v, 4.4) for a, v in ((.24, 62), (.52, 63), (.54, 48), (.26, 47))], CARD, .97, .0, .1); [f.stroke([D(.29, v, 4.4), D(.29 + w, v + .6, 4.4)], CARD[1], .5) for v, w in ((58, .18), (55, .14), (52, .2))]; q = D(.38, 62, 4.6); f.orb(q[0], q[1], 1.9, 1.9, CLOTH, .1)
    elif c < -.10:                                                 # from inside: eggs, milk and whatever that was
        m = poly([D(a, v) for a, v in OUT]); f.part(m, CREAM, .72 + sc(.12)); m2 = ring([D(a, v) for a, v in ((.10, 7), (.10, 62), (.24, 69), (.76, 69), (.90, 62), (.90, 7), (.5, 5))]); f.flat(grow(m2) & m, CREAM[1]); f.ink(m2, ICE, .52 + .12 * (noise(X * .3, Y * .3, 2) - .5) + .003 * (o[1] - Y), .5); wd = WD * abs(c)
        if p['food'] > .1:
            for a in (.24, .42, .60, .78): q = D(a, 53); f.orb(q[0], q[1], max(1.6, 3.6 * min(1, wd / 26)), 4.4, CREAM, .22, line=ICE[0])
            q = D(.32, 26); f.form([(q[0] + u * min(1, wd / 30), q[1] + v) for u, v in ((-4, 8), (-4, -2), (-1.8, -7), (-1.8, -11), (1.8, -11), (1.8, -7), (4, -2), (4, 8))], CARD[:1] + CREAM[2:], 2, .2, line=ICE[0]); q = D(.68, 24); f.form([(q[0] + u * min(1, wd / 30), q[1] + v) for u, v in ((-4, 7), (-4.4, -3), (0, -5), (4.4, -3), (4, 7))], SAUS, 2, .1, line=ICE[0])
        for v in (47, 16): f.form([D(.10, v), D(.90, v), D(.90, v + 4.6), D(.10, v + 4.6)], CREAM, 1.6, .12)
    else: f.stroke([D(1, 5, 2), D(1, 68, 2)], CREAM[3], .9)
    if p['rim'] > .05:                                             # frost that grows from the corners: it wears it like plate
        z = p['rim']; fr = f.solid & (noise(X * .20, Y * .20, 15) + .9 * np.abs((X - o[0] - 5) / 34) ** 2 + .7 * np.abs((Y - o[1]) / 46) ** 2.2 > 1.66 - .98 * z); f.rgb[fr] = np.array(ICE, np.uint8)[np.clip((2.2 + 1.9 * noise(X * .16 + Y * .10, Y * .12 - X * .05, 3) + .7 * (np.abs((X * .8 + Y * .5) % 13 - 6) < .7) + (BAYER - .5) * .5).astype(int), 2, 4)][fr]; f.lit &= ~fr
        for x, y, a, h in ((-26, -66, 3.5, 13), (-27, -46, 3.1, 15), (-26, -24, 2.8, 12), (37, -72, -.4, 12), (38, -48, 0., 15), (37, -26, .3, 12), (-12, -88, 4.4, 12), (6, -92, 4.7, 16), (24, -92, 5.0, 13)): c, s = math.cos(a), math.sin(a); h = h * z; f.form(P((x - 4 * s, y + 4 * c), (x + c * h * .5 - 2.4 * s, y + s * h * .5 + 2.4 * c), (x + c * h, y + s * h, 1), (x + c * h * .5 + 2.4 * s, y + s * h * .5 - 2.4 * c), (x + 4 * s, y - 4 * c)), ICE, 2.6, .22)
    if dr > .02:                                                   # what is left when somebody turns off the winter
        z = dr; m = (np.hypot((X - CX - p['x'] - 2) / (58 * z ** .5), (Y - GROUND + 1) / 3.6) < 1) & ~f.solid & (Y < GROUND + 1); f.part(m, ICE, .50 + .2 * (np.sin(X * .4) > .4)); f.norim |= m
    f.p = p; return f
def breath(f, L): f.smoke([(CX + x, GROUND + y, r, .98) for x, y, r in L], ICE[1:], seed=7)
def shards(f, L):                                                  # ice that breaks, always in splinters
    for x, y, a, z in L: y = min(-1.6, y); c, s = math.cos(a), math.sin(a); f.form([(CX + x + u * c - v * s, GROUND + y + u * s + v * c) + tuple(e) for u, v, *e in ((-z, 0), (-z * .2, -z * .42), (z * 1.2, 0, 1), (-z * .2, z * .42))], ICE, 1.6, .24)
def egg(f, x, y, broken=False):                                    # one that was not well held
    if not broken: f.orb(CX + x, GROUND + y, 3.2, 4., CREAM, .2)
    else: f.orb(CX + x, GROUND - 1.2, 8, 1.7, CARD[3:] * 4, .2); f.orb(CX + x + 1, GROUND - 2., 2.8, 1.8, YOLK, .2)
def dealt(f, L):                                                   # what it had swallowed, given back
    for x, y, a, w in L:
        c, s = math.cos(a), math.sin(a); y = min(-1.6, y); K = lambda z: [(CX + x + u * z * w * c - v * z * s, min(GROUND + .6, GROUND + y + u * z * w * s + v * z * c)) for u, v in ((-4.6, -7), (4.6, -7), (4.6, 7), (-4.6, 7))]; f.slab(K(1.), CARD, .97)
        if abs(w) > .35 and y < -2: f.slab(K(.72), CARD, .42, line=CARD[1]); f.flat(np.abs(X - CX - x) + np.abs(Y - GROUND - y) < 2.2, CARD[2])
def idle(i):
    t, b, l, l2, l3 = sway(i); c = {11: -.25, 12: -.55, 13: -.72, 14: -.30, 15: .28, 16: .14, 17: -.06}.get(i, 0.); hop = {14: -2.6, 15: -1.4}.get(i, 0.); w = .034 * l
    f = figure(r=w, sq=1 + .010 * b, lean=.8 * l2, th=1.95 + .10 * l3 + c, j1=(-.6 * l2, hop, .05 * l2), j2=(-.7 * l2, hop * .8, -.05 * l3), jaw={11: 1.5, 12: 3., 13: 4., 14: -1., 15: 0.}.get(i, .5 + .5 * l2), eyes={14: .5, 15: .7, 20: .5, 21: .08, 22: .55}.get(i, .95), look=(-1.8 + (2.4 if 3 < i < 9 else 0), .4), s=((-13, 4), (-21 - .4 * l2, 12), (-33 - .8 * l3, 14), (-43 - .8 * l3, 9 - 1.8 * l3)), dial=.12 * l3, tongue=1. - (.10 if i in (13, 14) else 0))
    k = (i % 12) / 12; breath(f, [(-50 - 13 * k, -5 - 2 * k, 2.2 + 3.4 * math.sin(math.pi * k)), (-46 - 14 * ((k + .5) % 1), -11 - 3 * ((k + .5) % 1), 1.6 + 2.8 * math.sin(math.pi * ((k + .5) % 1)))]); return f
Z = idle(0).p
AT = steps(Z, None, dict(r=.05, x=2, th=1.40, tongue=.75, brow=.9, j1=(1., 0, .04), j2=(1., 0, -.02), jaw=0., look=(-2.4, .6)), dict(r=.11, x=5, sq=.98, th=.85, tongue=.35, brow=1.3, j1=(2, 0, .06), j2=(1.6, 0, .02)), dict(r=.17, x=10, sq=.95, wide=1.03, th=.40, tongue=0., j1=(2.4, 0, .08), j2=(2., 0, .05), eyes=.8), dict(r=-.05, x=-18, y=13, sq=1.03, wide=.98, lean=-4, th=1.30, jaw=5., tongue=.7, eyes=1.05, brow=1.5, j1=(-1, -3, -.1), j2=(-1, -4, .1), s=((-8, 6), (-8, 18), (2, 27), (13, 27))),
    dict(r=-.17, x=-41, y=0, sq=.97, wide=1.04, lean=-5, th=2.78, jaw=9., tongue=1., eyes=1.1, brow=1.7, j1=(-3, -1, -.14), j2=(-3, -2, -.06), s=((-18, 1), (-33, -7), (-48, -3), (-60, -14)), look=(-2.6, .8)), dict(r=-.13, th=2.52, jaw=6., sq=.98, s=((-16, 4), (-29, 6), (-43, 12), (-55, 8)), j1=(-2, 0, -.08), j2=(-2, 0, -.03)), dict(r=.05, x=-31, y=3, sq=1.01, wide=1., lean=2, th=2.15, jaw=2., brow=1.1, eyes=.95, s=((-13, 6), (-22, 14), (-34, 17), (-44, 11)), j1=(1, 0, .04), j2=(1, 0, .02)), dict(r=-.05, x=-16, y=0, th=1.80, jaw=1., brow=.8, lean=0, s=((-12, 4), (-18, 12), (-29, 14), (-38, 7)), j1=(-1, 0, -.03), j2=(-1, 0, 0)), dict(r=.03, x=-4, sq=1., th=2.02, jaw=.5, brow=.6, look=(-1.8, .4), s=((-13, 4), (-21, 12), (-33, 14), (-43, 11)), j1=(0, 0, 0), j2=(0, 0, 0)))
def attack(i):
    f = idle(0) if i == 0 else figure(**AT[i])
    if i == 3: breath(f, [(-24, -8, 5), (-32, -4, 4), (-20, -30, 3.4), (-22, -54, 3)])
    if i == 5:
        f.glow(blast(CX - 124, GROUND - 48, 17, 1.1, 5) * ~f.solid, COLD); shards(f, [(-124 + math.cos(j * .9 + .8) * (22 + 7 * (j % 3)), -48 + math.sin(j * .9 + .8) * (20 + 6 * (j % 2)), j * .9 + .8, 4.6 - .8 * (j % 3)) for j in range(7)]); breath(f, [(-92, -5, 6), (-108, -7, 7), (-122, -4, 5), (-76, -4, 5)])
        for y, x0, x1 in ((-78, -58, -112), (-30, -70, -118)): f.glow(tube([(CX + x0, GROUND + y - 9), ((2 * CX + x0 + x1) / 2, GROUND + y - 5), (CX + x1, GROUND + y + 6)], (.3, 1.6, .8), 30)[0] * .7 * ~f.solid, COLD)
    if i == 6: f.glow(blast(CX - 122, GROUND - 48, 19, .40, 6) * ~f.solid, COLD); shards(f, [(-124 + math.cos(j * .9 + .8) * (32 + 9 * (j % 3)), -44 + math.sin(j * .9 + .8) * (27 + 6 * (j % 2)) + 6, j * .9 + 1.6, 3.6 - .7 * (j % 3)) for j in range(7)]); breath(f, [(-94, -6, 6), (-114, -9, 6), (-130, -6, 4)])
    return f
CT = steps(Z, None, dict(look=(-.4, -3.4), brow=0., th=1.75, dial=.9, r=-.02, j1=(0, 0, -.12), j2=(0, 0, .12), tongue=.9), dict(dial=1.9, th=1.30, brow=.8, tongue=.5, r=.02, look=(-.8, -2.6)), dict(dial=2.9, th=.75, tongue=.2, brow=1.2, look=(-2, .4), sq=.98, rim=.10), dict(dial=3.6, th=.05, tongue=0., r=0., sq=.92, wide=1.05, rim=.45), dict(dial=4.2, th=0., sq=1.02, wide=1., rim=.85), dict(dial=4.4, sq=1.0, rim=1.), dict(dial=4.5, sq=1.01, rim=1.), dict(th=.62, sq=1., rim=.92, brow=1.4, eyes=.8, dial=4.5, look=(-3, .4)), dict(th=1.50, rim=.5, sq=1.01, tongue=.4, dial=3.4, brow=1., eyes=.95), dict(th=2.12, rim=.12, tongue=.85, dial=1.2, brow=.7, look=(-1.8, .4), r=-.02), None)
def cast(i):
    if i in (0, 11): return idle(0)
    f = figure(**CT[i]); k = i - 4
    if 0 <= k <= 4: breath(f, [(-38 - 6 * k - 13 * n, -4 - 3 * (n % 2), (6.4, 7.4, 7, 6, 4)[k] * (1 - .16 * n)) for n in range(4)] + [(46 + 5 * k + 12 * n, -4 - 3 * (n % 2), (6, 7, 6.6, 5.6, 4)[k] * (1 - .2 * n)) for n in range(3)])
    if 0 <= k <= 5:
        for n, (x, y, z) in enumerate(((-58, -34, 5), (-46, -92, 6), (56, -78, 5), (62, -30, 4.4), (2, -122, 5))):          # flakes, big and with six points
            z = z * (.6, 1, 1.15, 1.15, 1., .6)[k]; cx, cy = CX + x * (1 + .04 * k), GROUND + y + 2.4 * k; a = np.zeros((H, W))
            for j in range(3): g = j * math.pi / 3 + .12 * k + n; dx, dy = (X - cx), (Y - cy); u, v = dx * math.cos(g) + dy * math.sin(g), -dx * math.sin(g) + dy * math.cos(g); a = np.maximum(a, (np.abs(v) < .7) & (np.abs(u) < z)); a = np.maximum(a, (np.abs(np.abs(v) - (np.abs(u) - z * .52)) < .6) & (np.abs(u) < z * .9) & (np.abs(u) > z * .5))
            f.glow(a * (.95 if k < 4 else .4) * ~f.solid, COLD)
    if i == 9: shards(f, [(-44, -64, 2.6, 4), (-50, -34, 3., 3.4), (48, -58, .4, 4), (50, -24, .2, 3.4), (-8, -106, 4.5, 4)])
    if i == 10: shards(f, [(-52, -44, 2.2, 3), (-58, -10, 2.4, 2.6), (56, -34, .9, 3), (58, -8, .8, 2.6)])
    return f
HT = steps(Z, dict(x=8, r=.17, th=2.62, jaw=8., eyes=.35, brow=-1., j1=(6, -3, .4), j2=(3, -5, .3), look=(1, 1), s=((-16, -3), (-24, -14), (-18, -26), (-26, -34)), dial=1.), dict(x=13, r=.23, y=3, th=2.86, jaw=10., eyes=.25, j1=(8, -2, .5), j2=(4, -3, .36), s=((-15, -5), (-20, -18), (-10, -28), (-14, -38))), dict(x=12, y=0, r=-.05, sq=.95, wide=1.03, th=1.50, jaw=0., eyes=.6, brow=.4, j1=(-2, 0, -.2), j2=(-2, 0, -.14), s=((-12, 6), (-18, 14), (-29, 16), (-39, 16))), dict(x=8, r=.05, sq=1., wide=1., th=2.10, jaw=2., eyes=.85, brow=1.2, look=(-2.4, .6), j1=(1, 0, .06), j2=(1, 0, .04), s=((-13, 4), (-21, 11), (-32, 12), (-40, 5)), dial=.4), dict(x=3, r=-.02, th=1.85, jaw=1., eyes=.95, j1=(0, 0, 0), j2=(0, 0, 0), s=((-13, 4), (-21, 12), (-33, 14), (-43, 11)), dial=.1), dict(x=1, r=0., th=1.97, brow=.7, jaw=.5), None)
def hurt(i):
    if i == 6: return idle(0)
    f = figure(**HT[i])
    if 1 <= i <= 5: egg(f, -40 - 4 * i, *((-58, False), (-40, False), (-14, False), (0, True), (0, True))[i - 1])
    return f
DT = steps(Z, dict(HT[0]), dict(HT[1]), dict(x=11, y=0, r=-.04, sq=.98, th=1.7, jaw=3., eyes=1.1, brow=-1., look=(0, -2.6), j1=(-2, 0, -.2), j2=(-1, 0, -.1), s=((-12, 6), (-18, 14), (-29, 16), (-39, 16)), dial=-1.5, drip=.12), dict(r=.05, x=9, th=2.2, jaw=5., dial=-2.8, drip=.28, look=(-1.5, 1.5), j1=(1, 0, .16), j2=(1, 0, .1)), dict(r=-.06, x=7, sq=1.03, th=2.75, jaw=11., eyes=1.1, drip=.42, j1=(-2, -2, -.3), j2=(0, -3, .2), s=((-16, 4), (-30, 5), (-43, 14), (-56, 16))), dict(r=-.02, sq=.97, th=2.6, jaw=6., drip=.58, eyes=.75, look=(-1, 2), j1=(-3, 3, -.4), j2=(1, 1, .3), off=(-1, 1, -.12), s=((-14, 6), (-26, 14), (-41, 16), (-55, 16.4))), dict(sq=.94, wide=1.01, r=.02, th=2.4, jaw=3., drip=.74, eyes=.5, j1=(2, 19, -.5), j2=(-2, 4, .4), off=(-4, 3, -.55), food=1.), dict(sq=.91, wide=1.02, th=2.3, jaw=1., drip=.88, eyes=.35, j1=(4, 30, -.5), j2=(-5, 22, .5), off=(-9, 5, -1.25)), dict(sq=.89, drip=1., jaw=0., eyes=.22, j1=(4, 30, -.4), j2=(-6, 31, .35), off=(-10, 6, -1.47), brow=-.6), dict(eyes=.1), dict(eyes=.03))
def death(i):
    f = figure(**DT[min(i, len(DT) - 1)])
    if 1 <= i <= 6: egg(f, -40 - 4 * min(i, 4), *((-58, False), (-40, False), (-14, False), (0, True), (0, True), (0, True))[i - 1])
    if 5 <= i <= 12:                                               # las devuelve cuando muere
        k = (i - 5) * .30; dealt(f, [(x0 + vx * k, y0 + vy * k + 74 * k * k, a + w * k if y0 + vy * k + 74 * k * k < -2 else 0., math.cos(1.6 * k * n + .3) if y0 + vy * k + 74 * k * k < -2 else 1.) for n, (x0, y0, vx, vy, a, w) in enumerate(((-16, -34, -44, -96, -.3, 2.2), (-8, -40, -22, -122, .2, 1.6), (0, -36, 16, -104, .5, -2.4), (-12, -30, -66, -60, 0., 3.)))])
    if i in (8, 9): dust(f, CX - 52, GROUND - 1, 8, 38, 1. if i == 8 else .6, 6, ICE[1:])
    f.gone = {11: .10, 12: .27, 13: .47, 14: .68, 15: .90, 16: 9}.get(i, 0); return f
CLIPS = dict(idle=(idle, 24), attack=(attack, 10), cast=(cast, 12), hurt=(hurt, 7), death=(death, 17)); STRIKES = dict(attack=[5]); VOICE, LIGHT, BITS = 'golem', COLD, CREAM
