"""La Que Forjó el Mundo: she is still wearing it. The first try went on at the waist and never came off; the second is on the anvil; the others are on the floor and she would rather you did not look at them."""
import kit; CANVAS = (484, 236, 292, 210); kit.canvas(*CANVAS)
from kit import *
SKIN = ramp('22103a', '4c286a', '835098', 'be88c0', 'f2cade'); CREAM = ramp('564362', '9c8792', 'dccbb6', 'fff7e2'); HAIR = ramp('0f1446', '223e98', '3e86d8', '8ad6f4', 'ecfdff'); GRASS = ramp('0d2826', '1e5536', '488c3c', '96c84a', 'def28c'); EARTH = ramp('1d0f18', '45232a', '7e4632', 'ba7a4a', 'eabe82')
ROCK = ramp('0d0c19', '252439', '46475f', '74788f', 'adb2c2'); GOLD = ramp('48230f', 'a8641e', 'e9b438', 'fff2a0'); LAVA = ramp('5c1020', 'c9331e', 'ff8b2c', 'ffda64', 'fff9dc'); STAR = ramp('27379c', '4c90f2', '8ee2ff', 'dafbff', 'ffffff')
PALETTE = SKIN + CREAM + HAIR + GRASS + EARTH + ROCK + GOLD
#  x, y, lean, sq, wide: the mountain, that is to say the skirt. U: her body over it: across, down, how it turns at the waist. H: the head: moved, turned
#  E1, W1: elbow and wrist of the arm with the tongs, ta: where the tongs point; G: the world: x, y, radius, how hot (None: not there); held: it is in the tongs. E2, W2, ha: elbow, wrist and turn of the hammer (0: upright)
#  spin: how far the new world has turned; flow: the hair; sway: the trees; grow: how much is green; core: the fire below; crack: it comes apart; eye, brow, jaw; loupe: 1 on her eye
BASE = dict(x=0., y=0., lean=0., sq=1., wide=1., U=(0., 0., 0.), H=(0., 0., 0.), E1=(-35., -76.), W1=(-41., -64.), ta=3.05, G=(-72., -74., 15., .2), squash=0., E2=(45., -80.), W2=(49., -91.), ha=.42, front=0, spin=0., flow=0., t=0., sway=0., grow=1., core=.7, crack=0., eye=.8, brow=0., jaw=0., loupe=1., look=(-1., 1.), scraps=(0., 0., 0.), ham=1, glint=-1., rune=.35, dim=0., grip=1, chips=())


def figure(**kw):
    p = dict(BASE); p.update(kw); f = Fig(); t = p['t']; c0, s0_ = .7 * math.cos(tau * t), .7 * math.sin(tau * t); at = bend(p['x'], p['y'], p['lean'], p['sq'], p['wide'], tall=70., dip=.05); P = lambda *L: [at(q) for q in L]; ux, uy, ur = p['U']; bd = about((4, -62), ur, (ux, uy)); U = lambda *L: P(*[bd((q[0], q[1] + 8) + tuple(q[2:])) for q in L])
    hd = about((0, -108), p['H'][2], p['H'][:2]); Q = lambda *L: U(*[hd(q) for q in L]); gx = CX + p['x']; dm = -.3 * p['dim']
    def local(o, a, k=1.): c, s = math.cos(a) * k, math.sin(a) * k; return lambda *L: [(o[0] + u * c - v * s, min(GROUND + .6, o[1] + u * s + v * c)) + tuple(z) for u, v, *z in L]
    dot = lambda q, r, c, m=None: f.flat((np.hypot(X - q[0], Y - q[1]) < r) & (True if m is None else m), c)

    # ---- things she has made
    def world(x, y, r, heat, sq=0.):                                   # sea, land, ice; still soft
        m, v, nx, ny = ball(x, y, r * (1 + .3 * sq), r * (1 - .3 * sq)); s = p['spin']; a = np.arcsin(np.clip(nx / np.sqrt(np.clip(1 - ny * ny, .02, 1)), -1, 1)) * 1.5 + s * tau; n = noise(np.cos(a) * 1.6 + 7, ny * 2.6 + np.sin(a) * 1.6 + 5, 41) + .35 * (noise(np.cos(a) * 4 + 2, ny * 5 + np.sin(a) * 4, 42) - .5)
        f.part(m, HAIR, v * .86 + .05); land = m & (n > .52); f.ink(land, GRASS, v + .04); f.ink(land & (n > .66), EARTH, v + .12); f.ink(m & (ny < -.80 + .1 * np.sin(a * 5)), CREAM, v + .15); f.ink(m & (noise(np.cos(a) * 2 + 30, ny * 7 + 9, 43) > .80), CREAM, v + .2)
        if heat > .02: k = np.abs(n - .52) < .02 + .06 * heat; f.glow(np.where(m & (k | (noise(X * .12, Y * .12, 9) < heat * .75 - .15)), np.clip(heat * (.55 + .6 * noise(X * .25 + c0, Y * .25 + s0_, 4)), 0, 1.1), 0), LAVA)
        if heat > .8: d = np.hypot((X - x) / r, (Y - y) / r); f.glow(np.where((d >= 1.06) & (d < 1.5) & ~f.solid, (1.5 - d) * 1.5 * heat, 0), LAVA)
        return m
    def scrap():                                                       # attempts two, three and four
        a, b, c = p['scraps']; x, y = CX + 91, GROUND - 13 - a; Z = local((x, y), .12 + .1 * math.sin(a)); g = lambda m, v: (f.part(m, HAIR, v), f.ink(m & (noise(X * .22 + 3, Y * .22 + a * .2, 12) > .5), GRASS, v + .06), f.ink(m & (noise(X * .22 + 3, Y * .22 + a * .2, 12) > .68), EARTH, v + .14))
        for q, v in ((((-12, -8), (3, -3), (3, 13), (-12, 8)), .60), (((3, -3), (13, -9), (13, 6), (3, 13)), .20), (((-12, -8), (-2, -13), (13, -9), (3, -3)), .74)): m = poly(Z(*q)); g(m, np.where(m, v, 0))
        f.stroke(Z((-6, 1), (-3.6, 2)), ROCK[0], .8); f.stroke(Z((-9.6, -1.4), (-7.6, -.8)), ROCK[0], .8)
        x, y = CX + 116, GROUND - 7.4 - b; d = np.hypot((X - x) / 14, (Y - y) / 7.6); m = (d < 1) & (np.hypot((X - x) / 5.6, (Y - y + 1.4) / 2.2) > 1); g(m, .70 - .42 * ((Y - y) / 7.6) - .1 * (X - x) / 14)
        x, y = CX + 106, GROUND - 25 - max(b, c); m, v, _, _ = ball(x, y, 7.6, 8.2); g(m, v); f.stroke([(x - 7, y - 1), (x - 3, y + 2), (x, y - 2), (x + 3, y + 2), (x + 7, y - 1)], ROCK[0], .9, m); f.glow(np.where(tube([(x - 6, y - .6), (x - 3, y + 2), (x, y - 2), (x + 3, y + 2), (x + 6, y - .6)], (.6, .6), 30)[0] & m, .4 + .15 * math.sin(tau * t * 2), 0), LAVA)
    def hammer(w, a):                                                  # the first thing that ever was, so that there could be a second
        Z = local(w, a); f.limb(Z((0, 18), (.6, 0), (0, -30)), (2.7, 2.4, 2.6), EARTH, .10, lambda q, d: .10 * np.sin(q * 60), n=40); [f.stroke(Z((-2.6, v), (2.6, v - 2)), GOLD[1], .8) for v in (-8, -4, 0, 4, 8)]; f.orb(*Z((0, 19))[0], 3.4, 3.4, GOLD, .1)
        m = f.form(Z((-19, -47, 1), (-21, -38), (-19, -28, 1), (-9, -29.6), (9, -29.6), (19, -28, 1), (21, -38), (19, -47, 1), (9, -46.4), (-9, -46.4)), ROCK, 7, .13, .14, 3); f.stroke(Z((-17, -45.4), (0, -45), (17, -45.4)), ROCK[4], .7, m); [f.stroke(Z(*q), ROCK[1], .7, m) for q in (((-16, -36), (-12, -33), (-14, -30)), ((14, -44), (16, -39), (13, -36)))]
        for u in (-10.4, 10.4): f.limb(Z((u, -47.4), (u, -28.6)), (2., 2.), GOLD, .12, n=18)
        o = Z((0, -38))[0]; d = np.hypot(X - o[0], Y - o[1]); an = np.arctan2(Y - o[1], X - o[0]) - a; f.flat((d < 6) & m, ROCK[0]); f.glow(np.where(((d < 1.8) | (np.abs(d - 4.4) < .8) & (np.sin(an * 3 + 1) > -.6)) & m, .35 + .65 * p['rune'], 0), STAR)
    def tongs(w, a, o, r):
        Z = local(w, a); n = math.hypot(o[0] - w[0], o[1] - w[1]) if o else 24
        for sd in (-1, 1): f.limb(Z((-9, sd * 4), (4, sd * 1.4), (10, -sd * .6), (max(12, n - r * .5), -sd * r * .86), (n + r * .2, -sd * (r + .6))), (1.5, 1.6, 1.8, 1.6, 1.2), ROCK, .16, n=40)
        f.orb(*Z((8, 0))[0], 2.4, 2.4, GOLD, .1)
    def arm(s0, e, w, r0, lo, n=1):                                    # she has lifted heavier things than you: continents, for instance
        f.limb([s0, ((s0[0] + e[0]) / 2 + (e[1] - s0[1]) * .06, (s0[1] + e[1]) / 2 - abs(e[0] - s0[0]) * .05), e, ((e[0] * .55 + w[0] * .45), (e[1] * .55 + w[1] * .45)), w], (10., 10.6, 7.8, 8.8, 5.4), SKIN, lo + dm, lambda q, d: .10 * np.exp(-((q - .30) / .10) ** 2) + .08 * np.exp(-((q - .68) / .08) ** 2) - .10 * np.exp(-((q - .5) / .04) ** 2), n=54)
        k = .52; m = (s0[0] + (e[0] - s0[0]) * k, s0[1] + (e[1] - s0[1]) * k); a = math.atan2(e[1] - s0[1], e[0] - s0[0]); Z = local(m, a); f.form([(s0[0] - math.cos(a) * 8 + math.sin(a) * 9, s0[1] - math.sin(a) * 8 - math.cos(a) * 9), Z((-2, -11.6))[0], Z((3, -10.8))[0], Z((4, 0))[0], Z((3, 10.8))[0], Z((-3, 11.6))[0], (s0[0] - math.cos(a) * 6 - math.sin(a) * 9, s0[1] - math.sin(a) * 6 + math.cos(a) * 9)], CREAM, 7, lo + .02 + dm)
        f.limb(Z((3, -10), (4.4, 0), (3, 10)), (2.8, 3.2, 2.8), CREAM, lo + .10 + dm, n=24); f.stroke(Z((-9, -7), (-3, -3), (1, -5)), CREAM[1], .8); f.stroke(Z((-8, 4), (-3, 3), (0, 7)), CREAM[1], .8); a = math.atan2(w[1] - e[1], w[0] - e[0]); f.limb(local(w, a)((-3, -5.4), (-2.4, 0), (-3, 5.4)), (1.4, 1.5, 1.4), GOLD, .1 + dm, n=14); return a
    def hand(w, a, lo):
        Z = local(w, a); f.form(Z((0, -5), (6, -7), (11.4, -5), (12.4, 1), (10, 6), (3, 6)), SKIN, 5, lo + .10 + dm); [f.stroke(Z((6.4, v), (12, v * 1.08)), SKIN[1], .65) for v in (-3, .2, 3.2)]; f.limb(Z((2, 5), (7, 6), (10, 2.6)), (2.3, 2.1, 1.7), SKIN, lo + .18 + dm, n=12)

    # ---- her hair: what was there before
    fl = p['flow']; fq = lambda k: math.sin(tau * (t - .16 * k)) * (1.2 + .9 * k)
    L = Q((10, -132), (26, -124))[:2] + [(a[0] + 7 * k * fl * .5, a[1] + fq(k)) for k, a in enumerate(U((36, -106), (50, -94), (66, -92), (82, -84), (98, -88)), 1)]
    if p['dim'] < .95:
        f.limb(L, (11, 12, 10, 8.4, 6.4, 4., .8), HAIR, -.02 + dm, lambda q, d: .24 * np.sin(d * 7 + q * 9 - t * tau) * (d < .95), n=80); tm, tv, tq, td = tube(L, (11, 12, 10, 8.4, 6.4, 4., .8), 80); f.glow(np.where(tm & (tq > .62) & (noise(X * .3 + c0, Y * .5 + s0_, 7) < (tq - .55) * 2.2), .30 + .7 * tq * (1 - p['dim']), 0), STAR)
        for k in range(9): q = curve(L, .16 + k * .085); s = math.sin(tau * (t * 2 + k * .37)); f.glow(np.where(np.abs(X - q[0] - 3 * math.sin(k * 2.2)) + np.abs(Y - q[1] - 4 * math.cos(k * 1.7)) < .9 + .8 * (s > .55), .85 + .15 * s, 0) * (1 - p['dim']), STAR)

    # ---- her body: a clean shirt (it was) and a leather apron
    neck = U((2, -96), (0, -108)); f.limb(neck, (8.6, 8.), SKIN, -.12 + dm, n=16)
    m = f.form(U((-14, -60), (-15, -74), (-21, -88), (-20, -98), (-8, -104), (4, -105), (18, -104), (29, -98), (30, -86), (24, -72), (23, -60)), CREAM, 13, .0 + dm)
    for a in (((-18, -90), (-13, -80), (-13, -68)), ((26, -92), (21, -82), (21, -68)), ((19, -100), (17, -92), (19, -84))): f.stroke(U(*a), CREAM[1], .9, m)
    f.form(U((-9, -105), (1, -99), (12, -105), (8, -92), (1, -88), (-6, -93)), SKIN, 4, .02 + dm); f.form(U((-12, -105), (-5, -101), (-1, -90), (-9, -94)), CREAM, 2, .1 + dm); f.form(U((14, -106), (7, -101), (2, -90), (10, -94)), CREAM, 2, .04 + dm)
    ap = f.form(U((-12, -89, 1), (1, -86), (16, -90, 1), (21, -72), (23, -58, 1), (-14, -58, 1), (-14, -72)), EARTH, 7, .04 + dm, .08); f.stroke(U((-11, -86.6), (1, -83.6), (15, -87.4)), EARTH[4], .6, ap); f.stroke(U((-11, -90), (-14, -98), (-10, -104)), EARTH[1], 2.1); f.stroke(U((15, -91), (19, -98), (16, -104)), EARTH[1], 2.1); [dot(q, 1.7, GOLD[2]) for q in U((-10.4, -87.6), (14.6, -88.4))]
    f.form(U((0, -79), (17, -80), (18, -66), (0, -65)), EARTH, 3, .16 + dm); f.stroke(U((1, -77.4), (16, -78.2)), EARTH[1], .7)
    for a, b, r, c in (((4, -76), (2, -92), 2.6, HAIR), ((9.6, -76), (10.4, -88), 1.5, GOLD), ((14, -77), (17, -87), 1.3, ROCK)): f.limb(U(a, b), (r, r), c, .12 + dm, n=12)
    f.stroke(U((.6, -89), (4.4, -89.6)), HAIR[4], .6)
    hammered = p['front']
    s2 = U((25, -94))[0]; e2, w2 = P(p['E2'], p['W2'])
    def second(): a = arm(s2, e2, w2, 0, -.06); g = local(w2, a)((6, 0))[0]; hammer(g, p['ha']) if p['ham'] else None; hand(w2, a, -.04)
    if not hammered: second()

    # ---- the first world: from the fire up
    v_ = (GROUND - p['y'] - Y) / p['sq']; crk = p['crack']
    m = f.form(P((-14, -61), (-28, -52), (-40, -42), (-50, -26), (-58, -10), (-64, .5, 1), (6, .5, 1), (78, .5, 1), (73, -8), (66, -13), (64, -24), (55, -34), (46, -43), (36, -53), (24, -61), (4, -64)), EARTH, 18, .06 + dm, .10, 2)
    h = v_ + 3.4 * (noise(X * .06 + 3, X * 0, 5) - .5) * 2 + 1.2 * np.sin(X * .21); rl = relief(m, 18)
    f.ink(m & (h > 28) & (h < 32), EARTH, rl + .26 + dm); f.ink(m & (h < 24), ROCK, rl + .06 + .12 * (np.sin(h * .9) > .3) + .14 * (noise(X * .22, Y * .4, 6) - .5) + dm); f.flat(m & (np.abs(h - 24) < .7), EARTH[0]); f.flat(m & (np.abs(h - 32.4) < .5), EARTH[1]); f.ink(m & (h < 7.6), ROCK, rl * .5 + dm)
    vein = np.abs(noise(X * .11 + 4, Y * .17 + 2, 14) - .5) < .055 + .05 * np.clip(1 - h / 13, 0, 1); f.glow(np.where(m & vein & (h < 15), np.clip(p['core'] * (1.15 - h / 17) * (.7 + .5 * noise(X * .12 + c0, Y * .12 + s0_, 15)), 0, 1.1), 0), LAVA)
    # what got left inside: a snail, a fish, somebody's bone
    q = P((52, -15))[0]; d = np.hypot(X - q[0], Y - q[1]); an = np.arctan2(Y - q[1], X - q[0]) / tau; dot(q, 6.4, ROCK[1]); f.flat((d < 5.6) & (((d / 2.4 - an) % 1) < .5), CREAM[1])
    f.limb(P((22, -12), (30, -11), (37, -13)), (1.7, 2.4, .8), CREAM, -.18, n=20); f.form(P((36, -13), (41, -17, 1), (40, -12), (42, -9, 1)), CREAM, 1, -.12); [f.stroke(P((u, -14.4), (u + 1, -9)), CREAM[0], .6) for u in (26, 30, 34)]; dot(P((23.6, -12.6))[0], .8, ROCK[0]); [dot(q, 1.2, GOLD[3]) for q in P((-40, -20), (-10, -14), (62, -22))]
    # grass: it came out so well that she let it drip
    gw = p['grow']; gm = f.form(P((-15, -62), (-28, -53), (-39, -43), (-42, -35), (-36, -31), (-30, -37), (-24, -28), (-18, -25), (-13, -33), (-7, -31), (-1, -22), (5, -21), (9, -31), (18, -34), (25, -26), (31, -24), (36, -33), (43, -31), (49, -25), (55, -27), (56, -35), (47, -44), (37, -54), (25, -62), (4, -65)), GRASS, 8, .03 + dm + .06 * (gw - 1), .16, 4)
    for a in (((-24, -52), (-30, -44), (-32, -36)), ((-8, -56), (-14, -44), (-16, -31)), ((26, -56), (30, -44), (29, -30)), ((38, -50), (44, -42), (47, -31))): f.stroke(P(*a), GRASS[1], 1., gm); f.stroke([(x - 1.6, y) for x, y in P(*a)], GRASS[4], .5, gm)
    # a river that starts under her belt and ends where it can
    R = P((12, -62), (17, -54), (9, -46), (13, -38), (12, -31)); rm = tube(R, (1.6, 2., 2.4, 2.8, 3.2), 50)[0] & m; f.flat(grow(rm) & m & ~rm, GRASS[0]); f.ink(rm, HAIR, .58 + .4 * np.sin(Y * .8 - t * tau * 3 + X * .3) * .6); W_ = P((12, -32), (12.6, -18), (12, -1)); wm = tube(W_, (3., 3.6, 4.6), 40)[0] & m; f.flat(grow(wm) & m & ~wm & ~rm, ROCK[0]); f.ink(wm, HAIR, .60 + .34 * np.sin(X * 1.9 + .3 * np.sin(Y * .2)) + .22 * np.sin(Y * .5 - t * tau * 4))
    if p['core'] > .1 and p['dim'] < .5: q = P((12, -2))[0]; f.smoke([(q[0] + u, q[1] - 2 - 3 * ((t * 2 + k * .3) % 1), 2.6 + 1.2 * ((t * 2 + k * .3) % 1), 1.3) for k, u in enumerate((-6, -1, 5))], CREAM, over=True, seed=5)
    # trees, houses and a church: they have not been told
    def tree(x, y, s, b=0.):
        q = at((x, y)); s *= gw; sw = p['sway'] * s; f.flat((np.abs(X - q[0]) < .9) & (Y <= q[1] + 1) & (Y > q[1] - 3), EARTH[1])
        for k in range(3): z = q[1] - 2 - 3.6 * k * s; w = (4.6 - 1.2 * k) * s; c = q[0] + sw * k * .5; f.form([(c - w, z), (c + sw * .5, z - 5.6 * s), (c + w, z)], GRASS, 2, -.16 + .10 * k + b + dm, soft=False)
    for x, y, s, b in ((32, -55, 1., 0), (40, -47, 1.25, .04), (47, -41, 1., 0), (27, -50, .9, .06), (-26, -50, 1.1, 0), (-33, -45, .9, .04), (37, -38, .9, .1)): tree(x, y, s, b)
    def house(x, y, w, h_, tw=0):
        Z = lambda *L: [(at((x, y))[0] + u, at((x, y))[1] + v) for u, v in L]; f.slab(Z((-w, 0), (-w, -h_), (w, -h_), (w, 0)), CREAM, .74 + dm, .3); f.slab(Z((-w - 1.2, -h_), (0, -h_ - 4.4 - tw), (w + 1.2, -h_)), GOLD, .36 + dm, .3); q = Z((0, -h_ * .45))[0]; f.glow(np.where((np.abs(X - q[0]) < .9) & (np.abs(Y - q[1]) < 1.1), .7 * (1 - p['dim']), 0), LAVA)
    house(-17, -42, 2.6, 4); house(-3, -45, 2.4, 3.8); house(-10, -46, 2.2, 7, 5); house(-9, -37, 3., 4.4)
    if gw > 1.05: [f.flat((np.abs(X - q[0]) + np.abs(Y - q[1]) < 1.7) & gm, (CREAM[3], GOLD[3], SKIN[4])[k % 3]) for k, q in enumerate(P(*[(-34 + (k * 23) % 84, -34 - (k * 17) % 24) for k in range(int(26 * (gw - 1)))]))]
    if crk > .05:
        for k, a in enumerate((((-20, -58), (-28, -44), (-22, -30), (-34, -14), (-28, -1)), ((22, -60), (28, -44), (22, -30), (36, -18), (30, -1)), ((44, -44), (40, -32), (52, -20), (48, -4)))): z = tube(P(*a), (.6 + 2.2 * crk, .8 + 1.6 * crk, .6), 50)[0] & m; f.flat(z, ROCK[0]); f.glow(np.where(z, p['core'] * (.5 + .6 * noise(X * .2 + c0, Y * .2 + s0_, 6)), 0), LAVA)
    # her belt is weather
    for k in range(8): u = -15 + k * 5.6; q = P((u + 1.6 * math.sin(tau * t + k), -62.6 + (2.2 if k % 2 else 0) - .8 * math.sin(math.pi * k / 7) + ux * 0))[0]; f.orb(q[0] + ux * .5, q[1], 5.6 - .5 * (k % 3), 4. - .4 * (k % 2), CREAM, .10 + .06 * (k % 2) + dm)
    # and in front, the cliff that turned out to be an anvil
    m = f.form(P((-101, -50, 1), (-90, -57), (-76, -59), (-45, -59, 1), (-42, -50, 1), (-52, -44), (-58, -34), (-56, -20), (-46, -10), (-40, .5, 1), (-90, .5, 1), (-85, -10), (-76, -20), (-74, -34), (-80, -43), (-91, -46)), ROCK, 9, .05 + dm, .20, 7); f.stroke(P((-97, -51), (-88, -55.6), (-76, -57.2), (-47, -57.2)), ROCK[4], .8, m)
    for a in (((-70, -40), (-66, -28), (-69, -14)), ((-62, -38), (-61, -24), (-54, -10)), ((-82, -52), (-74, -48), (-62, -50))): f.stroke(P(*a), ROCK[0], .8, m)
    f.glow(np.where(m & vein & (h < 11), np.clip(p['core'] * (1.1 - h / 13), 0, 1), 0), LAVA); g = p['G']
    [f.form(P((x - 3, -.5), (x - 1.4, -6 - k), (x + 2, -5), (x + 3, -.5)), GRASS, 2, .05 + dm) for x, k in ((-88, 0), (-44, 2), (-38, 0))]
    scrap()
    if not p['ham']: hammer((CX + p['x'] + 76, GROUND - 15), 2.02)

    # ---- the head: nothing has ever been good enough for it
    j = p['jaw'] * 8
    f.form(Q((8, -127), (17, -126), (19, -118), (12, -114)), SKIN, 3, .0 + dm); f.stroke(Q((11, -123.6), (15.4, -123), (14, -118.6)), SKIN[1], .7); q = Q((14.6, -110))[0]; f.orb(q[0], q[1], 3.2, 3.2, GOLD, .1 + dm); f.limb([(q[0] - 5, q[1] + 1.4), (q[0], q[1] + .4), (q[0] + 5, q[1] - 1.4)], (.8, 1., .8), CREAM, .2, n=12)
    if j > 1: f.form(Q((-19, -108), (-18, -101 + j), (-10, -97 + j), (0, -101 + j * .6), (2, -110)), SKIN, 4, -.04 + dm)
    h_ = f.form(Q((-20, -128), (-14, -136), (-2, -139), (9, -135), (13, -124), (10, -112), (4, -104 + j * .4), (-5, -99 + j * .2), (-13, -99.6) if j < 1 else (-12, -103), (-19, -104), (-22, -111), (-20.6, -120)), SKIN, 10, .06 + dm, .03)
    if j > 1: f.flat(ring(Q((-19, -107), (-12, -108.6), (-4, -106), (-6, -101 + j * .8), (-13, -99 + j * .8), (-18, -102 + j * .6))), SKIN[0]); f.teeth(Q((-18, -107))[0], Q((-6, -106.6))[0], 4, 2, CREAM, .9)
    else: f.form(Q((-21, -107.6), (-16, -109.6), (-9, -107), (-14, -104.2), (-20, -104.4)), SKIN, 2, .20 + dm); f.stroke(Q((-21, -106.8), (-15, -106.6), (-8, -105)), SKIN[0], .8)
    f.stroke(Q((-13, -115), (-6.6, -110), (-6, -104)), SKIN[1], .7); f.stroke(Q((4, -112), (1.4, -107)), SKIN[1], .6); [dot(q, .8, SKIN[4], h_) for q in Q((-9, -114), (-5, -112), (0, -116), (-2, -109), (5, -118))]
    f.form(Q((-20, -124), (-26.6, -118), (-30, -111.4), (-26, -108.8), (-20.6, -110.4), (-15.6, -112.6), (-15, -121)), SKIN, 5, .15 + dm); f.stroke(Q((-27, -109.8), (-23, -112)), SKIN[0], .8); f.stroke(Q((-21, -121), (-26, -114.6)), SKIN[4], .7)
    ey, lk, b = p['eye'], p['look'], p['brow'] * 2.4
    q = Q((-18.4, -123.4))[0]; f.eye(q[0], q[1], 3.2, 3., STAR, ey, .2, SKIN[0], look=lk, cut=h_); f.flat((np.abs(X - q[0] - lk[0]) < 1.) & (np.abs(Y - q[1] - lk[1] * .7) < 1.2) & (ey > .3), SKIN[0])
    q = Q((-6, -123))[0]
    if p['loupe'] > .5:                                                # she sees every mistake, and there are many
        f.stroke(Q((0, -125), (8, -127), (14, -129)), EARTH[1], 1.4, h_); f.orb(q[0], q[1], 8., 8., GOLD, .02 + dm); f.orb(q[0] - 1, q[1] - .2, 6., 6., SKIN, -.6); f.eye(q[0] - 1, q[1], 5., 5., STAR, max(.2, ey * 1.1), 0, SKIN[0], look=(lk[0] * 1.6, lk[1] * 1.4)); f.flat((np.hypot(X - q[0] + 1 - lk[0] * 1.8, Y - q[1] - lk[1] * 1.4) < 1.9) & (ey > .3), SKIN[0]); f.flat(np.hypot(X - q[0] + 3.6, Y - q[1] + 2.8) < 1.1, CREAM[3])
        if p['glint'] >= 0: f.glow(np.where((np.abs(X - q[0] + Y - q[1] - 14 * p['glint'] + 7) < 1.6) & (np.hypot(X - q[0] + 1, Y - q[1]) < 6), 1., 0), STAR)
    else: f.eye(q[0], q[1], 4.2, 3.6, STAR, ey, -.2, SKIN[0], look=lk, cut=h_); f.flat((np.abs(X - q[0] - lk[0]) < 1.1) & (np.abs(Y - q[1] - lk[1] * .7) < 1.4) & (ey > .3), SKIN[0])
    f.limb(Q((-24, -128 + b * .4), (-19, -130 + b), (-14.6, -127.6 + b)), (1.3, 2., 1.4), HAIR, .24 + dm, n=16); f.limb(Q((-11, -130.6 + b * .6), (-4, -134 - b * .6), (4, -131)), (1.5, 2.3, 1.2), HAIR, .24 + dm, n=18)
    # the knot of her hair: a galaxy, with a pencil through it
    f.limb(Q((-4, -152), (31, -134)), (1.9, 1.9), GOLD, .14 + dm, n=20); f.limb(Q((-4, -152), (-9, -154.6)), (1.9, .5), CREAM, .1, n=8); f.limb(Q((29, -135), (32, -133.6)), (2.1, 2.1), SKIN, .1, n=6)
    f.form(Q((-19, -129), (-13, -139), (0, -143), (12, -140), (18, -130), (17, -118), (12, -121), (8, -130), (-2, -134.6), (-12, -132.6)), HAIR, 6, .06 + dm); [f.stroke(Q(*a), HAIR[c], .7) for a, c in ((((-14, -134), (-2, -139), (10, -134)), 3), (((-10, -133.6), (0, -136.4), (10, -130)), 1), (((13, -134), (15.6, -127), (15, -121)), 3))]
    q = Q((12, -145))[0]; r_ = 12.6 * (1 - .25 * p['dim']); m = f.orb(q[0], q[1], r_, r_ * .92, HAIR, -.12 + dm)[0]; d = np.hypot(X - q[0], (Y - q[1]) / .92); an = np.arctan2((Y - q[1]) / .92, X - q[0]); sp = np.sin(2 * an + d * .62 - tau * t); f.ink(m & (sp > .1) & (d < r_ - 1), HAIR, .62 + .3 * sp - .02 * d + dm)
    f.glow(np.where(m & ((d < 2.6) | (sp > .82) & (d < r_ - 2.4)), (1.1 - d / 15) * (1 - p['dim']), 0), STAR)
    for k in range(7):
        a = -.9 + .5 * k + .10 * math.sin(tau * t + k); z = (q[0] + math.cos(a) * (r_ + 1.5 + 3 * (k % 3)), q[1] + math.sin(a) * (r_ + 1 + 2.4 * (k % 3)) * .9); s = math.sin(tau * (t * 3 + k * .31)); f.glow(np.where((np.abs(X - z[0]) + np.abs(Y - z[1]) < .8 + .8 * (s > .4)) & ~f.solid, .7 + .3 * s, 0) * (1 - p['dim']), STAR)

    # ---- the arm with the tongs, and what they hold
    s1 = U((-16, -92))[0]; e1, w1 = P(p['E1'], p['W1']); g = p['G']; o = None
    if g is not None: o = P(g[:2])[0]
    held = g is not None and p['grip'] == 1
    if g is not None and not held: world(o[0], o[1], g[2], g[3], p['squash'])
    a1 = math.atan2(w1[1] - e1[1], w1[0] - e1[0]); h0 = local(w1, a1)((6, 0))[0]
    if held: tongs(h0, math.atan2(o[1] - h0[1], o[0] - h0[0]), o, g[2]); world(o[0], o[1], g[2], g[3], p['squash']); k = local(h0, math.atan2(o[1] - h0[1], o[0] - h0[0])); n = math.hypot(o[0] - h0[0], o[1] - h0[1]); f.limb(k((n - g[2] * 1.1, g[2] * .8), (n - 2, g[2] * .62), (n + 3, g[2] * .3)), (1.7, 1.9, 1.2), ROCK, .22, n=16)
    elif p['grip'] != 2: tongs(h0, p['ta'], None, 7)
    arm(s1, e1, w1, 0, .06); hand(w1, a1, .06)
    if hammered: second()
    for x, y, r, a in p['chips']: Z = local((CX + x, min(GROUND - 2, GROUND + y)), a); f.form(Z((-r, r * .4), (-r * .4, -r), (r * .7, -r * .7), (r, r * .5), (0, r)), (ROCK, EARTH, GRASS)[int(abs(x)) % 3], 3, .1, soft=False)
    f.p = p; f.o = o; return f


def idle(i):
    t, b, l, l2, l3 = sway(i); chk = ease(max(0, 1 - abs(t - .55) / .26))                           # she comes closer: there it is, a mistake
    return figure(t=t, spin=t, U=(-.4 * l - 1.2 * chk, -.9 * b + .8 * chk, -.012 * l - .035 * chk), H=(-1. * chk + .4 * l2, .5 * l2 + 1.4 * chk, .025 * l2 - .07 * chk), eye={3: .4, 4: .1, 5: .5}.get(i, .8) - .15 * chk, brow=.9 * chk, E2=(45. + .4 * l, -80. - .8 * b), W2=(49. + .5 * l2, -91. - 1.1 * l), ha=.42 + .035 * l2, E1=(-35., -76. - .6 * b), W1=(-41. - .3 * l, -64. - .4 * l), G=(-72., -74., 15., .22 + .10 * math.sin(tau * 2 * t)),
                  flow=l3, sway=.8 * l2, core=.7 + .16 * math.sin(tau * 2 * t), scraps=(0., 0., 5 * max(0, math.sin(tau * 3 * t)) * (t < .34)), glint=(i - 11) / 5 if 11 <= i <= 16 else -1., rune=.35 + .25 * max(0, l3))
AT = steps(BASE, None, dict(U=(1., 0., .06), H=(1., 0., .05), E2=(47., -90.), W2=(54., -104.), ha=.55, E1=(-34., -78.), W1=(-32., -68.), G=(-62., -80., 15., .2), brow=.6, sway=-.6), dict(x=3, lean=2, U=(3., -1., .15), H=(1., 0., .08), E2=(48., -102.), W2=(59., -119.), ha=.85, E1=(-32., -76.), W1=(-16., -64.), G=(-45., -76., 15., .2), brow=1., rune=.7, sway=-2., flow=-1.), dict(x=6, y=2, lean=5, U=(4., -2., .24), H=(2., 0., .10), E2=(44., -112.), W2=(56., -131.), ha=1.2, W1=(-8., -62.), G=(-37., -74., 15., .2), jaw=.4, rune=1., sway=-3., flow=-2., scraps=(0., 0., 3.)),
    dict(x=-10, y=9, lean=-7, sq=1.04, U=(-5., -2., -.20), H=(-3., 1., -.12), front=1, E2=(4., -128.), W2=(-24., -134.), ha=-.75, W1=(-4., -60.), E1=(-28., -70.), G=(-32., -72., 15., .2), jaw=.8, eye=1.1, sway=4., flow=3., scraps=(6., 10., 16.)), dict(x=-22, y=0, lean=-5, sq=.95, wide=1.03, U=(-11., 0., -.27), H=(-3., -1., -.02), E2=(-20., -71.), W2=(-45., -79.), ha=-1.60, E1=(-26., -60.), W1=(2., -58.), G=(-24., -66., 15., .2), jaw=1., eye=1.2, brow=1.4, sway=-5., flow=-2., core=1.1, scraps=(3., 14., 22.)),
    dict(sq=.98, U=(-11., 0., -.25), E2=(-19., -73.), W2=(-44., -86.), ha=-1.45, jaw=.7, sway=3., flow=1., scraps=(0., 6., 14.), rune=.8), dict(x=-14, lean=-2, sq=1., wide=1., U=(-6., 1., -.14), H=(-1., 0., 0.), E2=(-6., -72.), W2=(-26., -88.), ha=-.85, E1=(-31., -70.), W1=(-16., -62.), G=(-45., -74., 15., .2), jaw=.2, eye=.8, brow=.5, sway=-1.5, flow=-1., rune=.5, core=.9, scraps=(0., 0., 3.)), dict(x=-6, lean=0, U=(-1., 0., -.03), H=(0., 0., 0.), front=0, E2=(40., -92.), W2=(40., -106.), ha=.10, E1=(-34., -75.), W1=(-34., -64.), G=(-64., -76., 15., .2), jaw=0., brow=.2, sway=.8, flow=.5, scraps=(0., 0., 0.), core=.7), None)
def wave(f, x, y, rs, k):                                            # everything rings
    d = np.hypot(X - x, (Y - y) / .92); a = np.abs(np.arctan2(Y - y, x - X)); z = np.zeros((H, W))
    for n, r in enumerate(rs): z = np.maximum(z, np.where((np.abs(d - r) < 2.6 - .4 * n) & (a < 1.15), (1.05 - .22 * n) * np.clip(1.35 - a, 0, 1), 0))
    f.glow(np.where(f.solid, 0, z * k), STAR)
def attack(i):
    if i in (0, 9): return idle(0)
    f = figure(**{**AT[i], 't': i / 9, 'spin': i / 9}); o = (CX - 104, GROUND - 55)
    if i == 4: sweep(f, CX - 10, GROUND - 92, 88, 5.6, 3.5, 22, .9, STAR)
    if i == 5: f.glow(np.where(f.solid, 0, blast(o[0] - 4, o[1], 26, 1.2, 3, .8)), STAR); wave(f, o[0], o[1], (34, 50, 64), 1.); sparks(f, [(o[0] - 12 - (n * 13) % 58, o[1] + 34 - (n * 23) % 74, 1.4) for n in range(12)], LAVA)
    if i == 6: wave(f, o[0], o[1], (56, 74), .7); sparks(f, [(o[0] - 24 - (n * 17) % 66, o[1] + 50 - (n * 29) % 90, 1.2) for n in range(10)], LAVA)
    if i in (5, 6, 7): [dust(f, CX + x, GROUND, 4, (11, 15, 17)[i - 5], (1.1, .8, .4)[i - 5], 2 + x, ROCK[1:]) for x in (-120, -60, 66)]
    return f
HV = steps(BASE, None, dict(U=(-2., 1., -.06), H=(-2., 3., -.10), eye=.5, brow=1.2, G=(-72., -74., 15., .2), glint=.4), dict(U=(1., 0., .04), H=(2., 0., .10), eye=.8, brow=-.4, jaw=.25, E1=(-37., -80.), W1=(-43., -76.), G=(-74., -84., 15., .3), glint=-1.), dict(E1=(-40., -84.), W1=(-46., -94.), grip=0, ta=-2.4, G=(-76., -118., 15., .6), H=(1., -1., .14), look=(-1., -1.4), U=(2., -1., .08), E2=(48., -84.), W2=(57., -94.), ha=.62, jaw=.4, brow=1., sway=-1.), dict(x=3, lean=2, W1=(-42., -88.), ta=-2.8, G=(-78., -141., 16., .95), U=(4., -1., .17), H=(1., -1., .16), E2=(49., -100.), W2=(61., -116.), ha=.85, rune=.8, sway=-2., flow=-1.5),
    dict(x=6, lean=5, E1=(-36., -80.), W1=(-34., -72.), ta=3.0, G=(-80., -138., 17.5, 1.25), U=(6., 0., .28), H=(0., 0., .08), look=(-1.4, -1.), E2=(44., -112.), W2=(56., -131.), ha=1.2, rune=1., jaw=.6, eye=1.1, sway=-3., flow=-2.6), dict(x=-3, y=5, lean=-3, sq=1.03, front=1, U=(-3., -1., -.12), H=(-2., 0., -.06), G=(-84., -106., 18.5, 1.45), E2=(12., -127.), W2=(-10., -138.), ha=-.45, E1=(-32., -74.), W1=(-22., -62.), look=(-1.4, 0.), jaw=.9, sway=2., flow=2.), dict(x=-16, y=0, lean=-5, sq=.96, U=(-11., 0., -.27), H=(-3., -1., -.02), G=(-90., -70., 18.5, 1.6), squash=.75, E2=(-20., -76.), W2=(-46., -94.), ha=-1.42, E1=(-30., -66.), W1=(-8., -56.), jaw=1., eye=1.3, brow=1.5, sway=4., flow=3.4, scraps=(5., 8., 14.)),
    dict(x=-20, lean=-5, sq=.98, U=(-11., 0., -.29), G=(-136., -76., 18.5, 1.7), squash=.35, E2=(-20., -71.), W2=(-46., -79.), ha=-1.62, sway=1., scraps=(2., 10., 20.)), dict(x=-20, sq=.97, U=(-11., 1., -.27), G=None, squash=0., W2=(-46., -83.), ha=-1.5, jaw=.8, sway=-5., flow=-3., scraps=(8., 16., 26.), core=1.2), dict(x=-17, sq=1., U=(-10., 1., -.24), W2=(-45., -82.), ha=-1.5, jaw=.5, sway=4., flow=2., scraps=(3., 9., 22.)), dict(x=-12, lean=-3, U=(-6., 1., -.14), H=(-1., 0., 0.), E2=(-6., -72.), W2=(-26., -88.), ha=-.85, jaw=.2, eye=.8, brow=.6, sway=-2., flow=-1., scraps=(0., 1., 9.), rune=.6, core=.9),
    dict(x=-6, lean=0, front=0, U=(0., 0., -.02), H=(-1., 1., -.06), E2=(42., -86.), W2=(42., -99.), ha=.15, E1=(-40., -62.), W1=(-52., -44.), G=(-60., -24., 7., 1.6), grip=1, look=(-.6, 2.), jaw=0., brow=-.3, sway=1., flow=.4, scraps=(0., 0., 0.), rune=.4, core=1.), dict(x=-3, E1=(-38., -70.), W1=(-44., -62.), G=(-70., -66., 8.5, 1.3), look=(-1., 1.), core=.8, sway=0.), dict(x=-1, E1=(-35., -76.), W1=(-41., -64.), G=(-72., -70., 11.5, .75), H=(0., 0., 0.), brow=.4, E2=BASE['E2'], W2=BASE['W2'], ha=.42, core=.7), None)
def heavy(i):                                                    # start again: she does not even keep the pieces
    if i in (0, 15): return idle(0)
    f = figure(**{**HV[i], 't': i / 9, 'spin': i / 5}); c = (CX - 176, GROUND - 34)
    if i == 7: q = f.o; f.glow(np.where(f.solid, 0, blast(q[0] - 4, q[1] + 2, 42, 1.15, 2, .8)), STAR); sweep(f, CX - 16, GROUND - 88, 92, 5.4, 3.3, 20, .8, STAR); sparks(f, [(q[0] - 16 - (n * 13) % 50, q[1] + 22 - (n * 23) % 66, 1.4) for n in range(10)], LAVA)
    if i == 8:
        q = f.o; f.glow(np.where(f.solid, 0, np.maximum(tube([(q[0] + 52, q[1] + 8), (q[0] + 28, q[1] + 1), q], (3, 11, 18), 40)[0] * (.28 + .5 * noise(X * .10 + Y * .05, Y * .32 - X * .12, 6)), 0)), LAVA)
    if 9 <= i <= 12:
        k = i - 9; f.glow(np.where(f.solid, 0, np.maximum(blast(c[0], c[1], (54, 60, 50, 26)[k], (1.35, .95, .6, .4)[k], 5 + k, .92), blast(c[0], GROUND, (92, 104, 84, 30)[k], (.8, .6, .35, .1)[k], 11, .20))), LAVA)
        d = np.hypot(X - c[0], (Y - c[1]) / .9); r_ = (50, 66, 80, 92)[k]; f.glow(np.where(~f.solid & (np.abs(d - r_) < 3.2 - .6 * k) & (noise(X * .09, Y * .09, 20 + k) > .28 + .1 * k), (1., .8, .6, .4)[k], 0), STAR)
        for n in range(11):                                         # what was going to be five continents
            a = n * 1.9 + .3; r_ = (26, 48, 64, 72)[k] * (.6 + .08 * ((n * 3) % 6)); x, y = c[0] + math.cos(a) * r_, min(GROUND - 3, c[1] + math.sin(a) * r_ * .8 + (0, 2, 12, 26)[k]); s = 4.6 - .6 * k - (n % 3) * .7; f.form([(x - s, y + s * .3), (x - s * .3, y - s * .8), (x + s * .8, y - s * .5), (x + s, y + s * .4), (x, y + s * .8)], (GRASS, EARTH, HAIR)[n % 3], 3, .12, soft=False)
        [dust(f, c[0] + x, GROUND, 5, (16, 22, 25, 27)[k], (1.2, 1.1, .8, .4)[k], 3 + x, ROCK[1:]) for x in (-54, -10, 40)]
    return f
CT = steps(BASE, None, dict(U=(-1., 1., -.05), H=(-1., 2., -.08), look=(-.4, 2.2), brow=-.6, eye=.7), dict(E1=(-39., -82.), W1=(-45., -78.), G=(-74., -90., 15., .1), look=(-1., .8), brow=0.), dict(U=(0., 0., .03), H=(0., 0., .04), E1=(-43., -82.), W1=(-42., -94.), G=(-66., -108., 15., .0), jaw=.35, brow=-.6, look=(-1.4, .4), flow=-1.), dict(U=(-2., 0., -.06), H=(-2., 1., -.06), G=(-68., -107., 15.4, 0.), jaw=.6, eye=.5, grow=1.12, sq=1.02, flow=2., sway=1.5, rune=.7), dict(grow=1.32, sq=1.04, flow=3., sway=2.5, G=(-70., -108., 16., 0.), rune=1.), dict(grow=1.5, sq=1.05, flow=2.4, sway=-1.5, G=(-70., -109., 16.4, 0.), eye=.3), dict(grow=1.6, sway=1.8, flow=3.2, U=(-1., -1., -.02), H=(-1., 0., 0.), jaw=.3), dict(grow=1.55, U=(0., -1., .03), H=(1., -1., .08), jaw=0., brow=-1.2, eye=.35, look=(-1., .4), sway=.6, flow=1.4, G=(-68., -106., 16., 0.)), dict(grow=1.35, sq=1.03, E1=(-39., -82.), W1=(-45., -80.), G=(-74., -92., 15.4, .0), eye=.6, sway=-.6, flow=.4, rune=.6, U=(0., 0., 0.), H=(0., 0., .03)), dict(grow=1.14, sq=1.01, E1=(-36., -77.), W1=(-41., -67.), G=(-72., -77., 15., .1), eye=.8, brow=-.2, sway=0., flow=0., look=(-1., 1.), rune=.4), None)
def cast(i):                                                      # she breathes on it, and it is the old one that turns green
    if i in (0, 11): return idle(0)
    f = figure(**{**CT[i], 't': i / 11, 'spin': i / 6}); k = {4: .5, 5: .8, 6: 1., 7: 1., 8: .75, 9: .4}.get(i, 0)
    if 4 <= i <= 7: g = f.o; z = ((g[0] + CX - 27) / 2, g[1] + 3); f.glow(np.where((np.abs(X - z[0]) < 13) & (np.abs(Y - z[1] + 1.6 * np.sin(X * .5 + i)) < 1 + 2.4 * np.clip((CX - 24 - X) / 26, 0, 1)) & ~f.solid, .55 + .4 * noise(X * .3 + i, Y * .5, 3), 0), STAR)
    if k:
        z = np.zeros((H, W))
        for n in range(6): x = CX - 58 + n * 25; h_ = (GROUND + 2 - Y) / (76 + 60 * k); d = np.abs(X - x - 9 * np.sin(Y * .045 + n * 1.3 + i * .6)) / 12; z = np.maximum(z, np.where((h_ > 0) & (h_ < 1), np.clip(1 - d * d, 0, 1) * np.clip(1.1 - h_, 0, 1) * np.clip(h_ * 5, 0, 1) * (.42 + .30 * noise(X * .5, Y * .03 + i * .5, n)), 0))
        f.glow(np.where(f.solid | f.air, 0, z * min(1.1, .55 + .5 * k)), STAR)
        sparks(f, [(CX - 84 + (n * 41) % 172, GROUND - 22 - (n * 31 + i * 13) % 118, 1.3 if n % 2 else .8) for n in range(16)], STAR)
    return f
HT = steps(BASE, dict(x=9, y=2, lean=7, U=(4., -1., .20), H=(3., -2., .24), jaw=1., eye=1.2, brow=-1.2, loupe=0., E1=(-34., -90.), W1=(-42., -104.), grip=0, ta=-2.2, G=(-78., -104., 15., .3), E2=(54., -90.), W2=(62., -106.), ha=.9, sway=-6., flow=-3., scraps=(6., 10., 18.), look=(-.4, -1.), core=1.1, chips=((-60, -20, 4, .4), (58, -40, 3, 1.), (-30, -4, 3, 2.))), dict(x=16, y=0, lean=11, U=(7., 0., .32), H=(4., -2., .34), eye=.1, W1=(-34., -112.), E1=(-30., -94.), G=(-84., -118., 15., .3), W2=(68., -108.), ha=1.2, sway=-8., flow=-4., scraps=(9., 16., 30.), chips=((-74, -34, 4, 1.4), (74, -58, 3, 2.), (-42, -16, 3, 3.))), dict(x=14, lean=5, U=(3., 0., .14), H=(2., 0., .16), jaw=.7, eye=.6, W1=(-44., -96.), E1=(-37., -86.), G=(-86., -114., 15., .3), E2=(50., -86.), W2=(58., -98.), ha=.7, sway=5., flow=2., scraps=(2., 6., 22.), chips=((-86, -20, 4, 2.4), (84, -34, 3, 3.))), dict(x=8, lean=0, U=(-1., 1., -.05), H=(-1., 1., -.04), jaw=.3, eye=1., brow=1., E1=(-37., -80.), W1=(-46., -80.), ta=-2.9, G=(-80., -98., 15., .25), E2=BASE['E2'], W2=BASE['W2'], ha=.45, sway=-2.5, flow=1., scraps=(0., 0., 10.), look=(-1., .4), core=.9, chips=((-92, -3, 4, 3.),)), dict(x=4, U=(-1., 1., -.03), H=(0., 1., 0.), jaw=0., loupe=1., grip=1, E1=BASE['E1'], W1=BASE['W1'], ta=3.05, G=(-72., -78., 15., .25), sway=1., flow=0., scraps=(0., 0., 2.), core=.7, chips=()), dict(x=1, U=(0., 0., 0.), brow=.4, G=(-72., -74., 15., .2), sway=0., eye=.8, look=(-1., 1.), scraps=(0., 0., 0.)), None)
def hurt(i): return idle(0) if i == 6 else figure(**{**HT[i], 't': i / 9, 'spin': -i / 9})
#  she puts the new one where it will not fall, folds her arms on the old one and goes to sleep: that is what hills are
DT = steps(BASE, dict(HT[0]), dict(HT[1]), dict(new=1, x=11, U=(1., 1., .05), H=(1., 2., .06), eye=.6, brow=-1., jaw=.4, loupe=0., E1=(-37., -78.), W1=(-45., -76.), G=(-78., -88., 15., .2), crack=.25, core=1.1, sway=2., look=(-1., 1.)), dict(x=9, U=(0., 3., -.04), H=(-1., 3., -.05), W1=(-41., -64.), E1=(-35., -75.), G=(-72., -74., 15., .2), jaw=.1, crack=.5, core=1.2, E2=(48., -72.), W2=(56., -80.), ha=.65, sway=-1.), dict(x=8, U=(-1., 6., -.07), H=(-2., 3., -.10), grip=2, E1=(-36., -80.), W1=(-52., -88.), eye=.45, jaw=0., crack=.75, E2=(50., -62.), W2=(60., -62.), ha=1.0, rune=.2), dict(sq=.96, U=(-1., 15., -.08), E1=(-34., -72.), W1=(-50., -86.), H=(-2., 3., -.10), crack=.9, core=1., E2=(50., -52.), W2=(62., -40.), ha=1.5, dim=.1, sway=2.), dict(sq=.91, wide=1.03, U=(-2., 25., -.10), E1=(-42., -50.), W1=(-32., -40.), eye=.3, crack=1., core=.8, W2=(62., -22.), E2=(48., -42.), ha=1.75, rune=.1, dim=.2, sway=-2., scraps=(0., 0., 4.)), dict(sq=.87, wide=1.05, U=(-3., 34., -.14), H=(-2., 4., -.14), E1=(-41., -37.), W1=(-18., -33.), eye=.2, crack=.8, core=.55, E2=(36., -36.), W2=(12., -33.), ham=0, front=1, grip=2, dim=.35, sway=1.), dict(sq=.85, U=(-3., 38., -.18), H=(-2., 4., -.20), eye=.08, core=.35, dim=.55, crack=.6), dict(sq=.84, eye=.05, core=.18, dim=.8, crack=.45, sway=0.), dict(core=.05, dim=1., eye=.03, crack=.35))
def death(i):
    f = figure(**{**DT[min(i, 10)], 't': i / 11, 'spin': i / 11}); f.gone = {11: .10, 12: .27, 13: .47, 14: .68, 15: .90, 16: 9}.get(i, 0)
    if i in (4, 5, 6, 7, 8): [dust(f, CX + x, GROUND, 4, (8, 13, 16, 18, 19)[i - 4], (.7, 1., 1., .6, .3)[i - 4], 3 + x, ROCK[1:]) for x in (-96, -52, 20, 70)]
    return f
CLIPS = dict(idle=(idle, 24), attack=(attack, 10), heavy=(heavy, 16), cast=(cast, 12), hurt=(hurt, 7), death=(death, 17)); STRIKES = dict(attack=[5], heavy=[9])
VOICE, LIGHT, BITS, HEAVY_VOICE = 'soulsmith', STAR, ROCK, 'fallenstar_nova'
