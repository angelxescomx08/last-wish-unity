"""Ancla sin Barco: a very long face of iron. The beam is its frown, the shank its nose, and what holds the bottom is its moustache."""
import kit; CANVAS = (280, 178, 168, 156); kit.canvas(*CANVAS)
from kit import *
IRON = ramp('0a0c20', '1a2250', '2f4680', '4c70a8', '86b0cc', 'dceef2'); RUST = ramp('2a1018', '6a2a20', 'a84e26', 'e08a3a', 'ffc878'); BEAM = ramp('1c0a14', '47182a', '7c2f36', 'b05a48', 'dc9470'); ROPE = ramp('3c2a30', '80624a', 'c0a06a', 'eedca0'); CRUST = ramp('50506a', 'a4a4a8', 'e6e2cc'); WATER = ramp('0a1a34', '12406a', '2a7ca4', '7cd0dc', 'eafcf8'); PIT = ramp('05050e', '120e20'); WEED = ramp('0e2420', '20563a', '529440'); DEEP = ramp('12408a', '3a98e8', '9ae0ff', 'f6ffff')
PALETTE = IRON + RUST + BEAM + ROPE + CRUST + WATER + PIT + WEED
CHAIN = ((0, 0), (12, 5), (24, 13), (33, 34), (34, 56), (40, 78), (51, 88), (59, 84))
#  r: its turn on the crown; y: how high it is (less than nothing: driven into the floor); frown: how much the beam breaks in the middle; a1, a2: what each fluke moves; ch: the chain, from the ring; jaw: the mouth; pool: the water under it; slabs: the floor it breaks
BASE = dict(x=0., y=0., r=0., lean=0., sq=1., wide=1., frown=.55, a1=(0., 0.), a2=(0., 0.), ch=CHAIN, eyes=.66, look=(-1., .6), jaw=.12, ring=0., pool=1., slabs=0., drip=-1., eat=0.)
def figure(**kw):
    p = dict(BASE); p.update(kw); f = Fig(); cr, sr = math.cos(p['r']), math.sin(p['r'])
    def at(q):                                                     # iron that bends a little, all of it at once
        h = -q[1] / 90; q = (q[0] * .95, q[1] * .93) + tuple(q[2:]); u = q[0] * p['wide'] + p['lean'] * abs(h) ** 1.6 * (1 if h > 0 else -1); v = q[1] * p['sq'] + 6; return (CX + p['x'] + u * cr - v * sr, GROUND - p['y'] - 6 + u * sr + v * cr) + tuple(q[2:])
    P = lambda *L: [at(q) for q in L]; ux, uy = X - CX - p['x'], Y - GROUND + p['y'] + 6; bx, by = ux * cr + uy * sr, -ux * sr + uy * cr      # where each pixel falls on its body: the rust goes with it
    rot = noise(bx * .13 + 3, by * .10 + 40, 12) + .35 * noise(bx * .5, by * .4, 13); wear = .24 * (noise(bx * .42, by * .42, 14) - .5)
    def iron(m, R, lo=0., much=.90):
        v = relief(m, R) + lo + wear; f.part(m, IRON, v); f.ink(m & (rot > much), RUST, v - .05); return m
    # the water it brought with it, what is behind
    w = p['pool']
    if w > .05: f.form([(CX - 50 * w, GROUND), (CX - 30 * w, GROUND - 3.4), (CX + 4, GROUND - 4.6), (CX + 36 * w, GROUND - 3.2), (CX + 54 * w, GROUND), (CX + 30 * w, GROUND + 2), (CX - 30 * w, GROUND + 2)], WATER, 3, -.12)
    # the arms of the anchor: one long moustache of iron with a spade at each end
    for s, (dx, dy), lo in ((1, p['a2'], -.12), (-1, p['a1'], .04)):
        a, b, c = (s * 21, -4.6 + dy * .2), (s * 34 + dx * .6, -15 + dy * .6), (s * 40 + dx, -29 + dy); m = np.zeros((H, W), bool)
        for x, y in ((0, 0),): m |= tube(P((0, -10), (s * 10, -6.6), a, b, c), (11.5, 8.6, 6.6, 5., 3.6), 50)[0]
        iron(m, 6, lo); e = [(c[0] + s * 5.4, c[1] - 14.6, 1), (c[0] - s * 13, c[1] - 1.6, 1), (c[0] - s * 5, c[1] + 1), (c[0] - s * 1.4, c[1] + 3.4), (c[0] + s * 3.6, c[1] + 2), (c[0] + s * 9.6, c[1] + 5.4, 1)]; m = ring(P(*e)); iron(m, 4, lo + .10, .98); f.stroke(P((c[0] + s * 4, c[1] - 11), (c[0] - s * .6, c[1] + 1)), IRON[1] if s < 0 else IRON[0], .6, m); f.stroke(P((c[0] + s * 3.6, c[1] - 12), (c[0] - s * 10, c[1] - 2.4)), IRON[5], .5, m)
    # its ring, that turns, and the chain that was left without a ship
    g = p['ring']; q = at((0, -94)); L = [(q[0] + 8.6 * math.cos(k) * (1 - .35 * abs(math.sin(g))), q[1] + 8.8 * math.sin(k)) for k in np.linspace(0, tau, 20)]; m = tube(L, (2.2, 2.2), 70)[0]; iron(m, 2.4, .06, .8); top = (q[0] + 7.6 * (1 - .35 * abs(math.sin(g))), q[1] + 1)
    C = curve([(top[0] + x, min(GROUND - 2.4, top[1] + y)) for x, y in p['ch']], np.linspace(p['eat'], 1, 260)); D = np.concatenate([[0], np.cumsum(np.hypot(*np.diff(C, axis=0).T))]); n = int(D[-1] / 6.2)
    def link(j):
        z = [np.interp(j * 6.2 + e, D, C[:, k]) for e in (-2.9, 0, 2.9) for k in (0, 1)]; dx, dy = z[4] - z[0], z[5] - z[1]; h = math.hypot(dx, dy) or 1; c, s = dx / h, dy / h; a, b = (X - z[2]) * c + (Y - z[3]) * s, -(X - z[2]) * s + (Y - z[3]) * c; r = RUST if (j * 7) % 5 == 0 else IRON
        if j % 2: f.part((np.abs(a) < 2.7) & (np.abs(b) < 1.1), r, np.full((H, W), .62) - .1 * b)
        else: e = np.hypot(a / 4.7, b / 3.2); f.part((e < 1) & (e > .46), r, .74 - .20 * b / 2.9 - .1 * a / 3.9); f.flat(e <= .46, IRON[0]) if h else None
    for j in range(n): link(j) if j % 2 == 0 else None
    for j in range(n): link(j) if j % 2 else None
    # the shank: a skull that is almost all nose
    m = ring(P((-5, -91), (-6, -84), (-18, -76), (-20, -65), (-15.6, -55), (-8, -48), (-6, -40), (-9.6, -29), (-10, -23.6), (-5, -20.4), (-8, -14), (0, -10), (8, -14), (5, -20.4), (10, -23.6), (9.6, -29), (6, -40), (8, -48), (15.6, -55), (20, -65), (18, -76), (6, -84), (5, -91), (0, -93))); iron(m, 7, .06)
    f.stroke(P((-5, -54), (-3.6, -40), (-6.4, -29)), IRON[5], .7, m); f.stroke(P((6.6, -50), (5.2, -40), (8, -31)), IRON[1], .7, m); [f.flat(np.hypot((X - at((x, -23))[0]) / 2.4, (Y - at((x, -23))[1]) / 1.7) < 1, PIT[0]) for x in (-5.2, 5.2)]
    f.stroke(P((-11, -26), (-13, -20)), IRON[0], .8, m); f.stroke(P((11, -26), (13, -20)), IRON[0], .8, m)
    # the mouth, in the crown: it opens it very little
    j = p['jaw'] * 7; m = ring(P((-17, -6), (-9, -13), (0, -15.4), (9, -13), (17, -6), (8, -7.4 + j), (0, -8 + j * 1.2), (-8, -7.4 + j))); f.flat(m, PIT[0]); f.teeth(at((-12, -11)), at((12, -11)), 6, 3.4 + j * .3, CRUST, .9, 1., -3.)
    if j > 2: f.teeth(at((-8, -7.2 + j)), at((8, -7.2 + j)), 4, -2.6, CRUST, .7)
    # eyes, sunk, with bags under them
    fr = p['frown']; lk = p['look']
    for s, w0 in ((-1, 6.4), (1, 6.6)):
        q = at((s * 9.6, -62.6)); f.flat(np.hypot((X - q[0]) / (w0 + 1.2), (Y - q[1]) / 6.6) < 1, PIT[0]); f.eye(q[0], q[1] + .4, w0, 5.6, DEEP, p['eyes'], -s * (.20 + .40 * fr) + p['r'] * .8, PIT[0], look=lk); z = np.hypot(X - q[0] - lk[0], Y - q[1] - lk[1] - .5) < 1.6; f.flat(z, PIT[0]) if p['eyes'] > .3 else None
        f.stroke(P((s * 4, -56), (s * 9.6, -53.6), (s * 15.6, -57)), IRON[4] if s < 0 else IRON[3], .7); f.stroke(P((s * 5.4, -53), (s * 8.6, -51.4), (s * 12, -53.4)), IRON[1], .6)
    # the beam, which is its brow: old wood with iron hoops, and a rope that nobody untied
    v = 5.4 * fr; B = [(-37, -82 - v * .5), (-35, -85.6 - v * .5), (-18, -84.4 - v * .1), (0, -83 + v * .5), (18, -84.4 - v * .1), (35, -85.6 - v * .5), (37, -82 - v * .5), (35, -77.4 - v * .5), (18, -73.4), (6, -71.4 + v), (0, -72.6 + v), (-6, -71.4 + v), (-18, -73.4), (-35, -77.4 - v * .5)]
    m = f.form(P(*B), BEAM, 5, .05, add=.22 * (noise(bx * .12, by * .9, 15) - .5)); [f.stroke(P((a, -80 - v * .3 * abs(a / 30)), ((a + b) / 2, -79 + v * .1), (b, -79.6 - v * .3 * abs(b / 30))), BEAM[0], .5, m) for a, b in ((-33, -23), (-16, -5), (6, 17), (24, 33))]
    for x in (-27, 27): k = abs(x) / 35; m = ring(P((x - 3, -85.8 - v * .5 * k), (x + 3, -85.8 - v * .5 * k), (x + 3, -74.6 - v * .3 * k), (x - 3, -74.6 - v * .3 * k))); iron(m, 3, .12, .7)
    for k in range(4): x = -5.4 + 3.6 * k; f.limb(P((x - 1.6, -84 + v * .5), (x + 1, -78 + v * .6), (x + .6, -73.4 + v)), (1.9, 2.1, 1.9), ROPE, .06, n=16, line=ROPE[0])
    # barnacles and weed: it has been down there a long time
    for x, y, z in ((-23, -8.6, 2.8), (-18.4, -5.4, 2.2), (-27.4, -11.6, 2.2), (14.6, -70, 2.), (4.6, -47, 1.9)): q = at((x, y)); f.orb(q[0], q[1], z, z * .9, CRUST, .04, line=IRON[0]); f.flat(np.hypot(X - q[0], Y - q[1] + .4) < .8, CRUST[0])
    lt = p['lean'] * .3 + p['r'] * -14
    for x, y, h in ((29, -10, 14), (24, -6.6, 9), (-38, -27, 11)): a = at((x + (p['a2'][0] if x > 0 else p['a1'][0]) * .7, y + (p['a2'][1] if x > 0 else p['a1'][1]) * .7)); f.limb([a, (a[0] + 1.6 + lt * .3, a[1] + h * .5), (a[0] - .6 + lt, a[1] + h)], (1.7, 1.9, .5), WEED, .06, n=20)
    if p['drip'] >= 0: q = at((0, -20)); f.glow(np.where(np.hypot(X - q[0], (Y - q[1] - 2 - 16 * p['drip'] ** 2) / 1.5) < 1.2, .9, 0) * (Y < GROUND - 2), WATER)
    low = Y > GROUND - 1; f.solid &= ~(low & (Y > GROUND + 1)); f.lit &= ~low
    # what is in front of its foot: water, or the floor it has broken
    if w > .05 and p['y'] < 7: k = min(1, w); f.form([(CX - 26 * k + p['x'] * .0, GROUND - .6), (CX - 10 * k, GROUND - 1.8), (CX + 10 * k, GROUND - 1.6), (CX + 28 * k, GROUND - .8), (CX + 24 * k, GROUND + 2), (CX - 24 * k, GROUND + 2)], WATER, 2, .10, line=WATER[1]); f.solid &= Y < GROUND + 1.2; [f.stroke([(CX + a, GROUND - .6), (CX + b, GROUND - .8)], WATER[3], .5) for a, b in ((-38 * w, -28 * w), (-8, 6), (32 * w, 44 * w))]
    sl = p['slabs']
    if sl > .05:
        for x, h, t in ((-34, 6, -.5), (-22, 10, -.3), (-9, 5, .1), (8, 6, -.1), (21, 11, .34), (34, 7, .5)): h *= sl; q = CX + p['x'] + x; f.form([(q - 6, GROUND + 1), (q - 5 + t * 9 * sl, GROUND - h * .8, 1), (q + 2 + t * 12 * sl, GROUND - h, 1), (q + 6, GROUND + 1)], STONE, 3, .02, .3)
        f.solid &= Y < GROUND + 1.2
    f.p = p; return f
STONE = ramp('1a1626', '3e3850', '6c667c', 'a49eac'); PALETTE = PALETTE + STONE
SLACK = (0, .15, .5, 1., 1.1, .6, .1, 0)
def hang(d, up=0.): return tuple((x + d * k, y - up * k) for (x, y), k in zip(CHAIN, SLACK))
def splash(f, x, k, R=30., n=9):                                   # drops that the blow takes out of the water
    sparks(f, [(x + math.cos(.35 + j * 2.45 / n) * R * (.5 + .16 * (j % 4)) * (1 + .5 * k) * (1 if j % 2 else -1), GROUND - 3 - (10 + 5 * (j * 3 % 5)) * math.sin(math.pi * min(1, .25 + .6 * k)), 1.1 if j % 3 else .8) for j in range(n)], WATER)
def idle(i):
    t, b, l, l2, l3 = sway(i); sigh = max(0, math.sin(tau * (t - .30) * 1.9)) if .30 < t < .56 else 0          # it remembers the ship, and lets out a sigh
    return figure(r=.035 * l, lean=1.8 * l2, sq=1 + .010 * b - .016 * sigh, wide=1 + .02 * sigh, ch=hang(3. * l3 - 2 * l), a1=(0, -1.2 * l2), a2=(0, 1.2 * l2), frown=.55 - .9 * sigh, jaw=.12 + .5 * sigh, eyes={18: .4, 19: .1, 20: .45}.get(i, .66 - .22 * sigh), look=(-1. + 1.6 * sigh, .6 + 1.4 * sigh), ring=.5 * l2, drip=(i - 14) / 7 if 14 <= i < 21 else -1.)
AT = steps(BASE, None, dict(sq=.96, wide=1.02, r=.05, lean=3, frown=.8, eyes=.6, ch=hang(3)), dict(sq=.91, wide=1.05, r=.13, lean=7, x=4, frown=1.1, eyes=.55, a1=(3, -5), a2=(-1, 3), ch=((0, 0), (12, 7), (22, 20), (26, 44), (34, 68), (44, 84), (56, 88), (64, 80)), ring=.4), dict(sq=1.03, wide=.98, r=.24, lean=5, x=4, y=17, eyes=.9, jaw=.5, a1=(-1, 5), a2=(0, 6), ch=((0, 0), (10, 9), (18, 26), (22, 48), (26, 72), (34, 94), (44, 108), (54, 112))),
    dict(sq=1.06, wide=.95, r=.10, lean=-5, x=-38, y=38, frown=1.3, jaw=.8, eyes=1., a1=(1, -6), a2=(-1, -6), ch=((0, 0), (12, -5), (26, -4), (39, 4), (50, 18), (58, 36), (64, 56), (68, 76)), ring=.9), dict(sq=.92, wide=1.07, r=-.17, lean=-8, x=-66, y=-8, frown=1.4, jaw=.1, eyes=.7, a1=(-4, 7), a2=(3, -4), slabs=1., ch=((0, 0), (7, -13), (-3, -26), (-19, -29), (-34, -20), (-45, -2), (-51, 18), (-50, 36)), ring=0.), dict(r=-.13, lean=-3, sq=.95, slabs=.95, ch=((0, 0), (-5, -9), (-19, -9), (-31, 4), (-37, 26), (-40, 50), (-48, 70), (-58, 76)), jaw=.4),
    dict(sq=1.02, wide=.99, r=.07, lean=3, x=-44, y=7, frown=.9, slabs=0., a1=(0, 3), a2=(0, 3), ch=((0, 0), (-3, -7), (-14, -4), (-20, 14), (-16, 40), (-14, 66), (-20, 86), (-30, 94))), dict(sq=.96, wide=1.03, r=.09, lean=4, x=-19, y=0, frown=.7, eyes=.66, jaw=.12, a1=(0, -2), a2=(0, 0), ch=((0, 0), (8, 6), (15, 20), (17, 42), (14, 66), (16, 84), (24, 88), (34, 86))), dict(sq=1.01, wide=1., r=-.02, lean=-1, x=-4, y=1, frown=.55, a1=(0, 0), ch=hang(-4)))
def attack(i):
    f = idle(0) if i == 0 else figure(**AT[i]); x = CX - 66
    if i == 3: splash(f, CX, .3, 30)
    if i == 4: f.glow(np.where((np.abs(X - CX + 24 - .5 * (Y - 60)) < 34) & (noise(X * .5 - Y * .25, Y * .03, 5) > .70) & (Y > 20) & (Y < GROUND - 52) & ~grow(grow(f.solid)), .34, 0), STEELARC)
    if i == 5: dust(f, x - 2, GROUND - 1, 13, 48, 1.4, 3, STONE); f.glow(blast(x - 34, GROUND - 5, 13, 1., 3, .8) + blast(x + 33, GROUND - 5, 11, .9, 6, .8), DEEP)
    if i == 6: dust(f, x - 2, GROUND - 2, 13, 58, .95, 3, STONE)
    return f
MOOR = ((0, 0), (9, 12), (18, 25), (27, 39), (36, 52), (45, 65), (54, 78), (62, 90))
CT = steps(BASE, None, dict(sq=.96, r=-.03, frown=.9, ch=hang(2)), dict(sq=1.02, y=9, r=.09, wide=.98, a1=(0, 5), a2=(0, 5), jaw=.4, ch=hang(-5), eyes=.9), dict(sq=1.05, wide=.96, y=17, r=-.08, a1=(0, 8), a2=(0, 8), ch=hang(-9, -8), jaw=.6, frown=1.2, ring=.8), dict(sq=.93, wide=1.07, y=-12, r=0., a1=(-5, 9), a2=(5, 9), slabs=1., jaw=0., eyes=.45, frown=1.4, ch=((0, 0), (12, 2), (24, 12), (32, 30), (40, 50), (48, 66), (56, 78), (62, 90)), ring=0.), dict(sq=.96, wide=1.04, y=-14, ch=MOOR, slabs=1.15, eyes=.55), dict(sq=.98, wide=1.02, eyes=.5), dict(sq=.975, eyes=.5), dict(sq=.97, eyes=.6, ch=hang(5)), dict(sq=1.02, wide=.98, y=-4, r=.04, slabs=.6, a1=(0, 4), a2=(0, 4), frown=.8, ch=hang(3), jaw=.3), dict(sq=.98, wide=1.01, y=0, r=.02, slabs=0., a1=(0, 0), a2=(0, 0), frown=.6, jaw=.12, eyes=.66, ch=hang(-2)), None)
def cast(i):
    if i in (0, 11): return idle(0)
    f = figure(**CT[i])
    if i == 4: dust(f, CX, GROUND - 1, 12, 48, 1.3, 5, STONE); splash(f, CX, .3, 40, 12)
    if i == 5: dust(f, CX, GROUND - 2, 12, 58, .8, 5, STONE); splash(f, CX, .7, 46, 12)
    if 4 <= i <= 8:                                                # what holds it: a cold light that comes up through the broken floor
        k = i - 4; hot = np.zeros((H, W))
        for n, x in enumerate((-43, -29, -15, 15, 29, 43)): h = (17 + 9 * ((n * 5 + i * 2) % 3)) * (1 - .16 * k); hot = np.maximum(hot, np.where((np.abs(X - CX - x - .10 * x * (GROUND - Y) / 14) < 3. * np.clip((Y - GROUND + h) / h, 0, 1)) & (Y < GROUND), .50 - .07 * k, 0))
        f.glow(hot * (~f.solid), DEEP)
    return f
HT = steps(BASE, dict(x=6, r=.24, lean=9, sq=.98, frown=-.7, jaw=.9, eyes=.25, look=(1, -1), a1=(2, -5), a2=(0, 4), ring=.8, ch=((0, 0), (9, -9), (4, -22), (-10, -26), (-24, -20), (-34, -4), (-38, 16), (-36, 34))), dict(x=11, r=.33, y=2, lean=11, eyes=.15, ch=((0, 0), (6, -12), (-6, -22), (-22, -20), (-36, -8), (-46, 10), (-50, 30), (-46, 48))), dict(x=10, r=.10, y=0, lean=2, sq=.94, wide=1.04, jaw=.5, eyes=.5, frown=.3, look=(-1, .6), ch=((0, 0), (8, 2), (8, 18), (4, 42), (8, 64), (18, 80), (30, 88), (40, 86)), a1=(0, 2), ring=.2), dict(x=6, r=-.10, lean=-4, sq=.98, wide=1.01, jaw=.2, eyes=.66, frown=1.1, ch=hang(9), a1=(0, 0), a2=(0, -2)), dict(x=3, r=.06, lean=2, sq=1., wide=1., frown=.9, ch=hang(-5)), dict(x=1, r=-.02, lean=-.5, frown=.7, jaw=.12, ch=hang(2)), None)
def hurt(i): return idle(0) if i == 6 else figure(**HT[i])
DT = steps(BASE, dict(HT[0]), dict(HT[1]), dict(x=8, r=.05, y=0, lean=0, sq=1., pool=1.1, frown=-1., eyes=1.1, look=(0, 3), jaw=.3, a1=(0, 0), a2=(0, 0), ch=hang(6)), dict(x=5, r=-.09, y=-9, pool=1.2, look=(-1, 3), jaw=.5, ch=hang(-4)), dict(x=3, r=.09, y=-23, pool=1.25, a1=(-3, -5), a2=(3, -5), ch=hang(4), jaw=.9), dict(x=2, r=-.08, y=-38, look=(-2, 0), eyes=1.1, a1=(-3, -10), a2=(3, -10), ch=((0, 0), (12, 4), (24, 12), (34, 26), (40, 42), (46, 50), (54, 52), (62, 50))), dict(x=1, r=.06, y=-52, eyes=.9, look=(-1.5, -1.5), ch=((0, 0), (12, 4), (24, 12), (34, 24), (42, 34), (50, 40), (58, 44), (66, 42))), dict(r=-.04, y=-65, eyes=.6, look=(-1, -2), pool=1.2, ch=((0, 0), (12, 4), (24, 10), (34, 18), (42, 26), (50, 30), (58, 32), (66, 32))), dict(r=.03, y=-77, frown=.2, ch=((0, 0), (12, 3), (22, 8), (32, 14), (42, 18), (50, 20), (58, 20), (66, 20))), dict(r=0., y=-89, pool=1.1, ch=((0, 0), (10, 2), (20, 6), (30, 8), (40, 8), (48, 8), (56, 8), (64, 8)), eat=.06), dict(y=-98, eat=.30, pool=1.05), dict(y=-108, eat=.62, pool=1.), dict(eat=.86, pool=.95), dict(eat=.985, y=-120, pool=.9))
def death(i):
    f = figure(**DT[min(i, len(DT) - 1)])
    if 3 <= i <= 10: splash(f, CX + 2, .2 + .3 * (i % 3), 26 + 2 * (i % 4), 7)
    if 7 <= i <= 15:                                               # the only thing it ever knew how to do, done to itself
        for n, x in enumerate((-9, 5, -1, 11)): k = i - 7 - n * 1.3; r = 2.8 - .5 * (n % 3); f.glow(np.where(np.abs(np.hypot(X - CX - x - 1.6 * math.sin(k + n), Y - GROUND + 7 + 5.4 * k) - r) < .62, .6, 0) * (0 < k < 6) * (~f.solid), WATER)
    f.gone = {13: .30, 14: .62, 15: .88, 16: 9}.get(i, 0); return f
CLIPS = dict(idle=(idle, 24), attack=(attack, 10), cast=(cast, 12), hurt=(hurt, 7), death=(death, 17)); STRIKES = dict(attack=[5]); VOICE, LIGHT, BITS = 'anvil', DEEP, IRON
