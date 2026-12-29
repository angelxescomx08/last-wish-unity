"""Astróloga Agorera: she rocks in a slice of moon with your birth chart on her knees. She has read it already; that is why she makes that face. Her hair is last night, and two planets live in it."""
import kit; CANVAS = (300, 176, 168, 156); kit.canvas(*CANVAS)
from kit import *
MOON = ramp('3a2434', '8c5a44', 'd8a254', 'f7d98a', 'fff8d8'); NIGHT = ramp('0a0a22', '17194a', '2a3080', '4a5cba', '8aa4ea'); DRESS = ramp('0a2030', '134656', '1f7c80', '54bca4', 'b6ecc8'); SHAWL = ramp('360e30', '7e2150', 'c8485e', 'f08c78', 'ffd2b0'); SKIN = ramp('2a1424', '693a38', 'a86848', 'd89a68', 'f6cc98'); PAPER = ramp('4c3a44', '9a8470', 'd8c6a0', 'f6ecd0'); GOLD = ramp('5a3010', 'c08428', 'ffd65c'); MARS = ramp('3c0c1c', '94262a', 'e2583a', 'ffa866'); JOVE = ramp('1c3a5a', '4a86a4', 'a4d4cc', 'f2f6e0')
STAR = ramp('8a5a10', 'f0b030', 'ffe88a', 'fffbe0', 'ffffff')
PALETTE = MOON + NIGHT + DRESS + SHAWL + SKIN + PAPER + GOLD + MARS + JOVE
C0, RM = (6., -36.), 36.
#  q: how the moon has rolled (+ back). head: where, its turn. sc: middle of the chart, its turn; un: how unrolled. n1, n2: near and far hand when they let go of the chart (None: they hold it). o: where the planets are in their round; pl: or where they are, written. gl: the glasses, off her nose. hs: the hair, that comes late. st: the star that hangs from the front horn
BASE = dict(x=0., y=0., q=.04, head=(-1., -60., 0.), sc=(-24., -39., -.12), un=1., n1=None, n2=None, o=.12, pl=None, gl=(0., 0., 0.), hs=0., st=0., jaw=.0, eyes=.9, brow=0., t=0., on=1., lap=0., sink=0., wheel=0., smile=0., foot=0., ga=None)
def figure(**kw):
    p = dict(BASE); p.update(kw); f = Fig(); q0, t = p['q'], p['t']; c, s = math.cos(q0), math.sin(q0); ox, oy = CX + p['x'] + C0[0] + RM * q0, GROUND + C0[1] - p['y'] + p['sink']
    G = lambda a: (ox + (a[0] - C0[0]) * c - (a[1] - C0[1]) * s, oy + (a[0] - C0[0]) * s + (a[1] - C0[1]) * c) + tuple(a[2:]); P = lambda *L: [G(a) for a in L]
    # where the head is: it stays more upright than the chair
    hx_, hy_ = G(p['head'][:2]); hr = q0 * .35 + p['head'][2]; ch, sh = math.cos(hr), math.sin(hr); K = lambda *L: [(hx_ + a[0] * ch - a[1] * sh, hy_ + a[0] * sh + a[1] * ch) + tuple(a[2:]) for a in L]; hs = p['hs']; HH = lambda *L: K(*[(a[0] + hs * max(0, -a[1] - 4) ** 1.4 * .03, *a[1:]) for a in L])
    # the planets and their brass wires
    orb = [(1 + 27 * math.cos(tau * (p['o'] + k)), -27 + z * 27 * math.cos(tau * (p['o'] + k)) * .22 + 7.5 * math.sin(tau * (p['o'] + k)), math.sin(tau * (p['o'] + k))) for k, z in ((0, 1), (.5, 1))]; PL = []
    for k in (0, 1):
        if p['pl']: x, y = p['pl'][k]; PL.append((CX + x, min(GROUND - 4.6, GROUND + y), 1., False))
        else: (x, y) = HH(orb[k][:2])[0]; PL.append((x, y, orb[k][2], True))
    def planet(k):
        x, y, z, held = PL[k]
        if held: a = HH((1, -27))[0]; f.limb([a, ((a[0] + x) / 2, (a[1] + y) / 2 - 2.4), (x, y)], (.8, .8, .8), GOLD, .2, n=30)
        r_ = (6.4, 5.6)[k]; m, v, nx, ny = ball(x, y, r_, r_); R = (MARS, JOVE)[k]
        if k: v = v + .16 * np.sin((Y - y) * 1.5 + (X - x) * .35 + .5)
        else: v = v - .3 * ((np.hypot(X - x - 1.6, Y - y + 1.6) < 1.7) | (np.hypot(X - x + 2.6, Y - y - 1.8) < 1.3)) + .1 * (noise(X * .5, Y * .5, 3) - .5)
        f.part(m, R, v)
    for k in (0, 1):
        if PL[k][3] and PL[k][2] < 0: planet(k)
    # hair, all of it behind and above: a night with its stars in it
    def curl(a, b, R, lo, w=1):                                     # each curl is a small spiral: together they are a cloud, or a galaxy
        x, y = HH((a, b))[0]; f.orb(x, y, R, R * .94, NIGHT, lo); f.stroke([(x + R * (.86 - .15 * n) * math.cos(-.9 + w * n * .95 + hr), y + R * (.86 - .15 * n) * math.sin(-.9 + w * n * .95 + hr)) for n in range(6)], NIGHT[0], .6, inside=f.solid)
    f.solid[:] &= True; pre = f.solid.copy(); 
    for a, b, R, lo, w in ((14, 6, 7, -.34, 1), (17, -4, 7.4, -.3, 1), (17, -15, 8, -.28, 1), (-13, -13, 6.6, -.12, -1), (14, -26, 8, -.24, 1), (-12, -23, 7.4, -.1, -1), (-5, -33, 8, -.08, -1), (7, -34, 8.4, -.16, 1), (4, -16, 11, -.24, -1), (1, -25, 9, -.18, -1)): curl(a, b, R, lo, w)
    hair = np.zeros_like(pre)
    for a, b, R in ((14, 6, 7), (17, -4, 7.4), (17, -15, 8), (-13, -13, 6.6), (14, -26, 8), (-12, -23, 7.4), (-5, -33, 8), (7, -34, 8.4), (4, -16, 11), (1, -25, 9)): x, y = HH((a, b))[0]; hair |= np.hypot(X - x, (Y - y) / .94) < R
    u, v = (X - hx_) * ch + (Y - hy_) * sh, -(X - hx_) * sh + (Y - hy_) * ch; u = u - hs * np.maximum(0, -v - 4) ** 1.4 * .03
    milk = np.clip(1 - np.abs(u * .75 + (v + 22) * .55 + 2 * np.sin(v * .3)) / 4.4, 0, 1) * (noise(u * .35 + 5, v * .35, 61) > .42); f.flat(hair & (milk > .3) & (BAYER < .6), NIGHT[3]); f.flat(hair & (milk > .6) & (BAYER < .4), NIGHT[4])
    for k, (a, b, z) in enumerate(((-10, -19, 1), (-3, -31, 0), (6, -22, 1), (12, -14, 0), (12, -27, 1), (2, -34, 0), (14, -3, 1), (-7, -26, 0), (4, -14, 0))):
        x, y = HH((a, b))[0]; w = p['on'] * (.75 + .3 * math.sin(tau * (2 * t + k * .37))); g = np.abs(X - .5 - round(x)) + np.abs(Y - .5 - round(y))
        if w * 9 > k * .9: f.glow(np.where(hair & (g < .6), .9, 0) + np.where(hair & (g > .6) & (g < 1.2) & (z * w > .7), .5, 0), STAR)
    # the slice of moon
    o1 = G((C0[0] - 9, C0[1] - 12)); d0, d1 = np.hypot(X - ox, Y - oy), np.hypot(X - o1[0], Y - o1[1]); m = (d0 < RM) & (d1 > 33.4); f.part(m, MOON, relief(m, 8) * .75 + .26 - .22 * np.clip((X - ox) / RM, 0, 1) + .10 * (noise(X * .22, Y * .22, 14) - .5))
    for a, d, z in ((.55, 31, 3.6), (1.05, 28.5, 2.6), (1.35, 32, 2.), (.12, 32.4, 2.4), (1.9, 32.6, 2.2), (-.35, 33.4, 1.7)): x, y = ox + d * math.cos(a + q0), oy + d * math.sin(a + q0); f.flat((np.hypot(X - x, (Y - y) * 1.15) < z) & m, MOON[2]); f.flat((np.hypot(X - x, (Y - y) * 1.15) < z) & (np.hypot(X - x - .9, (Y - y - .9) * 1.15) > z - .5) & m, MOON[1])
    a = G((-28.4, -29)); b = (a[0] + 5 * p['st'], a[1] + 11); f.stroke([a, ((a[0] + b[0]) / 2 + p['st'], (a[1] + b[1]) / 2), b], GOLD[1], .6, inside=np.ones_like(f.solid)); f.form([(b[0] + math.cos(k * tau / 10 - tau / 4 + .2 * p['st']) * (5 if k % 2 == 0 else 2.2), b[1] + 4 + math.sin(k * tau / 10 - tau / 4 + .2 * p['st']) * (5 if k % 2 == 0 else 2.2)) for k in range(10)], GOLD, 2, .25, soft=False)
    # she: a round lady who fills her seat. Dress over the knees and over the edge
    f.form(P((14, -49), (22, -38), (25, -27), (20, -18), (8, -13), (-6, -14), (-12, -24), (-7, -40), (0, -50)), DRESS, 9, -.16)
    k = p['lap']; FT = p['foot']; shoe = lambda x, y, lo: (f.form(P((x + 6, y - 3), (x + 5, y + 2.8), (x - 2, y + 3.4), (x - 8, y + 1.4), (x - 12.4, y - 5, 1), (x - 7, y - 2.4), (x - 1, y - 3.6)), SHAWL, 2, lo + .06), f.orb(*G((x - 12.2, y - 5.4)), 1.7, 1.7, GOLD, .3))
    shoe(-20, -23 - 1.6 * FT, -.16); shoe(-16, -17 + 1.6 * FT, .0)
    hem = [(-17, -21), (-15, -16), (-11, -13.6), (-6, -14), (-2, -10.4), (4, -10.6), (9, -8.6), (14, -11), (18, -13)]; f.form(P((-2, -34 - k), (-13, -35 - k), (-18, -29), *hem, (22, -20), (18, -28), (8, -33)), DRESS, 8, -.08)
    for a, b, d in (((-11, -30), (-13, -23), (-11.6, -16)), ((-4, -30), (-4, -21), (-2.4, -13)), ((5, -29), (7, -20), (8.4, -11))): f.stroke(P(a, b, d), DRESS[0], .9); f.stroke([(x - 1.6, y) for x, y in P(a, b, d)], DRESS[3], .5)
    f.stroke(P(*[(x + .4, y - 2.2) for x, y in hem]), GOLD[1], .9); f.stroke(P(*[(x + .4, y - 2.8) for x, y in hem]), GOLD[2], .45)
    for a, b in ((-15, -26), (-8, -24), (1, -22), (12, -19), (15, -26), (-1, -30)): x, y = G((a, b)); f.flat(np.abs(X - .5 - round(x)) + np.abs(Y - .5 - round(y)) < 1.1, GOLD[2])
    # the chart
    X0, Y0 = G(p['sc'][:2]); sa = p['sc'][2] + q0 * .6; cs, ss = math.cos(sa), math.sin(sa); S = lambda *L: [(X0 + a * cs - b * ss, Y0 + a * ss + b * cs) for a, b in L]; un = p['un']; h1 = 13 * un
    def sleeve(s0, e, w, lo, lip=6.5):
        a, b, d = s0, e, w; an = math.atan2(d[1] - b[1], d[0] - b[0]); n = (-math.sin(an), math.cos(an)); n = n if n[1] > 0 else (-n[0], -n[1]); g = (b[0] + (d[0] - b[0]) * .74, b[1] + (d[1] - b[1]) * .74)
        f.limb([b, d], (3., 2.5), SKIN, lo, n=14); f.form([(a[0] - 3, a[1] - 5), ((a[0] + b[0]) / 2 - 2, (a[1] + b[1]) / 2 - 5), (g[0] - n[0] * 4, g[1] - n[1] * 4), (g[0] + n[0] * lip, g[1] + n[1] * lip), (b[0] + n[0] * 6.4, b[1] + n[1] * 6.4), (a[0] + 5, a[1] + 6), (a[0] + 5, a[1] - 3)], DRESS, 5, lo + .08); f.stroke([(g[0] - n[0] * 3.6, g[1] - n[1] * 3.6), (g[0] + n[0] * lip * .95, g[1] + n[1] * lip * .95)], GOLD[2], .8)
    def hand(h, a, lo, point):                                     # thin hand full of rings; point: it warns you
        ca, sa_ = math.cos(a), math.sin(a); B = lambda *L: [(h[0] + i * ca - j * sa_, h[1] + i * sa_ + j * ca) for i, j in L]
        for j, l in ((-2.2, 9), (-.6, 5 if point else 9.4), (1., 4.6 if point else 9), (2.4, 4 if point else 7.6)): f.limb(B((1, j), (1 + l * .5, j * 1.1), (1 + l, j * 1.2 + (0 if l > 6 else 1))), (1.6, 1.4, 1.), SKIN, lo + .14, n=14, line=SKIN[1])
        f.form(B((-2, -3), (3, -3.6), (5, 0), (3, 3.6), (-2, 3)), SKIN, 2, lo + .1); f.stroke(B((3.4, -2.6), (3.6, -1.6)), GOLD[2], .8); f.limb(B((0, -2), (2, -5), (5, -6)), (1.5, 1.3, 1.), SKIN, lo + .16, n=10, line=SKIN[1])
    s2 = G((-6, -45)); h2 = G(p['n2'][:2]) if p['n2'] else S((-13, -h1 * .5))[0]; sleeve(s2, ((s2[0] + h2[0]) / 2 - 1, (s2[1] + h2[1]) / 2 + 5), h2, -.16, 5)
    if p['n2']: hand(h2, p['n2'][2], -.12, 1)
    if un > .06:
        f.slab(S((-12, -h1), (-12.6, h1), (11.4, h1), (12, -h1)), PAPER, .80, .12, .16)
        w0 = S((0, 0))[0]; du, dv = (X - w0[0]) * cs + (Y - w0[1]) * ss, (-(X - w0[0]) * ss + (Y - w0[1]) * cs) / max(.1, un); pap = poly(S((-12, -h1), (-12.6, h1), (11.4, h1), (12, -h1))); d = np.hypot(du, dv); an = np.arctan2(dv, du) + p['wheel']
        for g in (np.abs(d - 9) < .55, np.abs(d - 5.4) < .5, (d > 5.4) & (d < 9) & (np.abs(((an + tau) % (tau / 6)) - tau / 12) * d < .45)): f.flat(g & pap, NIGHT[2])
        f.flat((np.hypot(du - .4, dv) < 2.6) & (np.hypot(du - 1.8, dv + .4) > 2.2) & pap, SHAWL[2])
        for j in range(6): a_ = j * tau / 6 - p['wheel']; f.flat((np.hypot(du - 7.2 * math.cos(a_), dv - 7.2 * math.sin(a_)) < 1.) & pap, (SHAWL[2], GOLD[1], DRESS[2])[j % 3])
    for sg, y in ((-1, -h1), (1, h1)): f.limb(S((-14, y), (0, y + .4 * sg), (13.6, y)), (2.6, 2.4, 2.6), PAPER, .04, n=30); [f.orb(*S((i, y))[0], 1.7, 1.9, GOLD, .1) for i in (-15.4, 15)]
    if not p['n2']: [f.limb(S((-14.4, -h1 * .5 - 3 + j * 2.1), (-10.4, -h1 * .5 - 3.2 + j * 2.1)), (1.5, 1.3), SKIN, .12, n=10, line=SKIN[0]) for j in range(4)]
    # near arm, and the shawl over it with its fringe
    s1 = G((11, -43)); h1_ = G(p['n1'][:2]) if p['n1'] else S((11, h1 * .3))[0]; sleeve(s1, ((s1[0] + h1_[0]) / 2 + 5, (s1[1] + h1_[1]) / 2 + 7), h1_, -.10)
    if p['n1']: hand(h1_, p['n1'][2], .06, p['n1'][3])
    else: f.form(S((14, h1 * .3 - 4), (9, h1 * .3 - 4.4), (6.4, h1 * .3 - 1), (7, h1 * .3 + 4), (13, h1 * .3 + 4)), SKIN, 2, .1, line=SKIN[0]); [f.stroke(S((6.6, h1 * .3 - 2 + j * 2.1), (10.6, h1 * .3 - 2 + j * 2.1)), SKIN[1], .5) for j in range(3)]; f.stroke(S((8, h1 * .3 - 1), (8, h1 * .3)), GOLD[2], .8)
    fr = [(-8, -43), (-4, -39), (2, -37), (9, -36), (16, -36), (22, -39)]
    for a, b in fr: x, y = G((a, b)); [f.stroke([(x + j, y - 1), (x + j - hs * .6 - .6 * p['st'], y + 4 + (j == 0))], SHAWL[3 if j else 2], .55, inside=np.ones_like(f.solid)) for j in (-1.8, 0, 1.8)]
    f.form(P((-4, -51), (-9, -47), *fr, (21, -47), (14, -53), (4, -54)), SHAWL, 7, .06)
    f.stroke(P(*[(x * .93 + .4, y - 3.4) for x, y in fr]), GOLD[2], .6)
    for a, b, d in (((1, -51), (2, -45), (3, -39)), ((9, -51), (12, -45), (13, -38)), ((-4, -50), (-6, -46), (-5, -41))): f.stroke(P(a, b, d), SHAWL[1], .9); f.stroke([(x + 1.6, y) for x, y in P(a, b, d)], SHAWL[4], .5)
    # head: a chin that rests on another chin
    f.form(K((-8, 8), (-6, 15), (2, 16), (10, 13), (11, 5)), SKIN, 3, -.10)
    h = f.form(K((-13, -2), (-13.4, 6), (-9, 12 + p['jaw']), (-1, 13 + p['jaw'] * .6), (8, 9.6), (12.4, 1), (11, -8), (4, -13), (-6, -13), (-12, -8)), SKIN, 8, .08)
    for x, y in ((-10, 7.4), (3.6, 7.8)): a = K((x, y))[0]; f.flat((np.hypot((X - a[0]) / 2.6, (Y - a[1]) / 1.6) < 1) & h & CHECK, SHAWL[2])
    j = p['jaw']
    if j > .8: m = ring(K((-7.4, 7.8), (-4, 6.8), (-.2, 7.8), (-1, 9.4 + j * .7), (-4, 10.2 + j * .8), (-6.8, 9.2 + j * .7))); f.flat(m & h, SKIN[0]); f.flat(m & h & (Y > K((-3, 9 + j * .5))[0][1]), SHAWL[1])
    else: z = p['smile']; f.stroke(K((-7.4, 9.4 - 1.6 * z), (-4.6, 8.4 + 1.2 * z), (-2, 8.6 + 1.1 * z), (.8, 9.2 - 2 * z)), SHAWL[1], 1.2); f.stroke(K((-5.4, 7.9 + z), (-2, 8 + z)), SHAWL[2], .7); f.stroke(K((-4.8, 10.6 + z), (-2, 10.6 + z)), SKIN[2], .6)
    f.form(HH((-13, -3), (-15.6, -9), (-11, -16), (0, -18), (11, -15), (16, -6), (14, 3), (11, 2), (10, -5), (4, -11), (-3, -9.8), (-8, -11), (-11.4, -7)), NIGHT, 5, -.10); [f.stroke(HH(*L), NIGHT[c_], .6) for L, c_ in ((((-9, -11.4), (-6, -14), (1, -17)), 0), (((-3, -10.4), (1, -13.6), (7, -15.6)), 0), (((5, -10.6), (9, -10), (12.6, -11)), 0), (((10.4, -4), (12.4, -5), (15, -6)), 0), (((-11, -11), (-7, -14.6), (-1, -16.6)), 3), (((8.4, -8.6), (11, -8.4), (14, -9)), 3))]
    a = K((12.4, 4))[0]; f.orb(a[0], a[1], 1.8, 2.2, SKIN, .06); f.stroke([(a[0], a[1] + 2), (a[0] + p['st'], a[1] + 5)], GOLD[1], .6, inside=np.ones_like(f.solid)); f.orb(a[0] + p['st'], a[1] + 6.4, 1.9, 1.9, GOLD, .25)
    # the glasses: she sees more than you would like
    gx, gy, gr = p['gl']; L_ = about((-2, -1), gr, (gx, gy)); ey = p['eyes']; off = abs(gx) + abs(gy) > 4 or p['ga'] is not None
    def glasses():
        at = (lambda q: (CX + p['ga'][0] + q[0], GROUND + p['ga'][1] + q[1])) if p['ga'] else (lambda q: K(L_(q))[0])
        for e, R in ((-7.8, 5.3), (4.4, 6.2)):
            a = at((e, -2.4)); b = K((e, -2.4))[0]; a = (round(a[0]) + .5, round(a[1]) + .5)
            if off and not p['ga']: f.flat((np.hypot((X - b[0]) / 3, (Y - b[1]) / .9) < 1) & h, SKIN[0])
            f.orb(a[0], a[1], R + 1.3, R + 1.3, GOLD, .12); g = np.hypot(X - a[0], Y - a[1]) < R; f.flat(g, NIGHT[0]); f.flat(g & (np.hypot(X - a[0] - 1, Y - a[1] - 1) > R - .4), NIGHT[2])
            if not off:
                o = max(.05, ey); br = p['brow'] * (1 if e < 0 else -1); w = np.hypot((X - a[0]) / (R - 1.3), (Y - a[1]) / ((R - 1.3) * min(1, o))); lid = (Y - a[1]) > -(R - 1.6) * 1.1 + max(0, abs(p['brow'])) * 1.2 + br * .5 * (X - a[0]) if abs(p['brow']) > .1 else np.ones_like(g)
                f.glow(np.where((w < 1) & lid, 1. - .34 * w, 0), STAR); 
                if o > .3: ax, ay = np.abs(X - a[0] + 1), np.abs(Y - a[1]); f.flat(((ax < .6) & (ay < 2.6 * min(1, o))) | ((ax < 1.6) & (ay < 1.6 * min(1, o))), NIGHT[0]); f.flat((np.abs(X - a[0] + 2) < .6) & (np.abs(Y - a[1] + 1) < .6) & (o > .6), STAR[4])
            f.stroke([(a[0] - R * .55, a[1] - R * .5), (a[0] - R * .2, a[1] - R * .75)], STAR[3], .6)
        f.stroke([at((-2.6, -3.4)), at((-1.4, -3.8))], GOLD[2], .9); f.stroke([at((11, -3)), at((14, -1.6))], GOLD[1], .8)
    if not p['ga']: glasses()
    else:
        for e in (-7.8, 4.4): a = K((e, -1.6))[0]; f.stroke([(a[0] - 3, a[1]), (a[0], a[1] + 1), (a[0] + 3, a[1])], SKIN[0], .7)
    a = K((-3.6, 2.8))[0]; f.orb(a[0], a[1], 3., 2.5, SKIN, .22, line=SKIN[1])
    for e, z in ((-8, 1), (5, -1)): y = -11.2 - 1.2 * max(0, -p['brow']); f.stroke(K((e - 4, y + (0 if z > 0 else 1) - p['brow'] * z), (e, y - 1), (e + 4, y + (1 if z > 0 else 0) + p['brow'] * z)), NIGHT[3], .9) if not gy else None
    if p['sink'] > 0: low = Y > GROUND + .6; f.solid &= ~low; f.lit &= ~low       # she sets, like what she sits on
    if p['ga']: glasses()
    for k in (0, 1):
        if not (PL[k][3] and PL[k][2] < 0): planet(k)
    f.p = p; return f
def idle(i):
    t, b, l, l2, l3 = sway(i); look = max(0., math.sin(tau * (t - .55))) * (t > .55)                         # she looks up from the chart: yes, it is about you
    return figure(t=t, q=.04 + .075 * b, head=(-1 - .5 * l2, -60 + .3 * l, .03 * l2 - .05 + .10 * look), sc=(-24, -39 + .8 * l2 + 2 * look, -.12 - .03 * l2), o=.12 + t, hs=-.7 * l2, st=1.1 * l3, foot=.8 * l3, eyes={5: .5, 6: .06, 7: .5}.get(i, .9 + .12 * look), brow=-.8 * look, wheel=.12 * l2, smile=.5 * look)
AT = steps(BASE, None, dict(t=.06, q=.16, o=.20, hs=.6, st=-1, head=(-1, -60, .06), eyes=.75, brow=.6, sc=(-20, -37, -.05), n1=(22, -57, -1.3, 1)), dict(t=.12, q=.32, x=2, hs=1.2, st=-2, brow=1., head=(-1, -59, .10), n1=(28, -62, -1.2, 1), pl=((35, -112), (50, -88)), sc=(-17, -35, .1), foot=2.), dict(t=.18, q=.42, x=3, hs=1.5, st=-2.4, brow=1.3, jaw=.0, n1=(31, -58, -.9, 1), pl=((56, -106), (62, -80)), head=(0, -58, .14)),
    dict(t=.26, q=-.06, x=-8, hs=-1.6, st=2.5, head=(-3, -60, -.10), jaw=2.4, eyes=1., n1=(-24, -57, 2.9, 1), sc=(-16, -30, -.5), pl=((-46, -102), (-34, -42)), foot=-1.), dict(t=.34, q=-.32, x=-14, hs=-2.4, st=3.2, head=(-5, -59, -.16), jaw=3.4, n1=(-36, -50, 3.1, 1), sc=(-17, -28, -.6), pl=((-97, -60), (-85, -46))), dict(t=.40, q=-.27, x=-14, hs=-1., st=.5, jaw=1.6, n1=(-35, -51, 3.1, 1), pl=((-116, -76), (-74, -72))),
    dict(t=.52, q=.10, x=-9, hs=1.6, st=-2., head=(-1, -60, .08), jaw=0., brow=.4, eyes=.8, n1=(-12, -44, 2.8, 0), sc=(-22, -36, -.2), pl=((-84, -112), (-40, -106)), foot=1.), dict(t=.7, q=.13, x=-3, hs=.6, st=-1, n1=None, pl=None, o=.98, sc=(-23, -38, -.08), brow=.1, smile=.6), dict(t=.86, q=.01, x=-1, hs=-.5, st=.6, o=1.06, head=(-1, -60, -.03), sc=BASE['sc'], eyes=.9, brow=0., smile=.3, foot=0.))
def attack(i):
    f = idle(0) if i == 0 else figure(**AT[i])
    if i in (4, 5):                                                # the two of them leave a tail
        for k, (R, a, b) in enumerate(((MARS, AT[i - 1]['pl'][0], AT[i]['pl'][0]), (JOVE, AT[i - 1]['pl'][1], AT[i]['pl'][1]))):
            n = 14; hot = np.zeros((kit.H, kit.W))
            for j in range(n): z = j / (n - 1); x, y = CX + b[0] + (a[0] - b[0]) * z * .55, GROUND + b[1] + (a[1] - b[1]) * z * .55 - (26 if k == 0 else -14) * z * (1 - z); np.maximum(hot, np.clip(1.15 - np.hypot(X - x, Y - y) / (6.4 * (1 - z) + .8), 0, 1) * (1 - .7 * z), out=hot)
            f.glow(hot * (~f.solid), STAR)
    if i == 5:
        x, y = CX - 91, GROUND - 53; f.glow(blast(x, y, 24, 1.1, 7) * (~f.solid), STAR); d = np.hypot(X - x, (Y - y) * 2.6 + (X - x) * .5); f.glow(np.where((np.abs(d - 33) < 2.2) & ~f.solid, .72, 0), STAR)
    if i == 6: x, y = CX - 91, GROUND - 53; d = np.hypot(X - x, (Y - y) * 2.6 + (X - x) * .5); f.glow(np.where((np.abs(d - 44) < 1.6) & CHECK & ~f.solid, .5, 0), STAR); sparks(f, [(x + 26 * math.cos(j * 1.7 + 1), y + 22 * math.sin(j * 1.7 + 1), 1.1 if j % 2 else .8) for j in range(9)], STAR)
    return f
CT = steps(BASE, None, dict(t=.08, q=.10, sc=(-21, -42, -.02), head=(-3, -59, -.12), eyes=.6, o=.2, hs=.4), dict(t=.16, q=.16, un=.45, sc=(-20, -44, .05), eyes=.4, o=.28), dict(t=.24, q=.20, un=.12, sc=(-20, -46, .12), eyes=.2, head=(-2, -60, .02), o=.36, brow=-.4), dict(t=.33, q=.10, un=1.25, sc=(-26, -44, -.10), eyes=1.05, brow=-1., head=(0, -61, .10), smile=1., pl=((-14, -124), (6, -126)), wheel=.5, on=1.3, hs=-.8, st=1.5), dict(t=.42, q=.04, un=1.32, wheel=1.2, pl=((-10, -125), (4, -125)), hs=.4), dict(t=.5, q=.02, un=1.3, wheel=1.9, pl=((-9, -125), (3, -125)), foot=2.), dict(t=.58, q=.04, wheel=2.5, pl=((-10, -125), (4, -125)), eyes=.05, foot=-1.), dict(t=.67, q=.08, un=1.2, wheel=3., pl=((-16, -122), (12, -124)), eyes=1., hs=-.3, foot=2.), dict(t=.76, q=.12, un=1.06, sc=(-25, -41, -.12), wheel=3.4, pl=None, o=.86, brow=-.4, foot=0., on=1.), dict(t=.88, q=.07, un=1., sc=(-24, -39, -.12), wheel=0., o=.98, smile=.5, brow=0., head=(-1, -60, 0.), st=.4, eyes=.9), None)
def cast(i):
    if i in (0, 11): return idle(0)
    f = figure(**CT[i])
    if 4 <= i <= 8:                                                # the wheel of the sky, for once in her favour
        z = {4: .55, 5: .95, 6: 1., 7: .95, 8: .6}[i]; x, y = CX + 2, GROUND - 58; d, an = np.hypot(X - x, Y - y), np.arctan2(Y - y, X - x) + i * .11; R = 50 + 4 * min(1, z); g = lambda n, w: np.abs((an + 4 * tau) % (tau / n) - tau / n / 2) * d < w
        hot = np.where(np.abs(d - R) < .8, .78 * z, 0); hot = np.maximum(hot, np.where(np.abs(d - R + 9) < .6, .5 * z, 0)); hot = np.maximum(hot, np.where((d < R) & (d > R - 9) & g(12, .6), .5 * z, 0)); hot = np.maximum(hot, np.where((d > R + 2) & (d < R + 2 + 7 * z) & g(24, 1.5 * (1 - 0)) & (np.abs((an + 4 * tau) % (tau / 24) - tau / 48) * d < 1.7 * (1 - (d - R - 2) / 7)), .62 * z, 0)); f.glow(hot * (~f.solid) * (Y < GROUND - 1), STAR)
        for k in range(12): a = (k + .0) * tau / 12 - i * .11 + tau / 24 * 0; q = (x + (R - 4.5) * math.cos(a), y + (R - 4.5) * math.sin(a)); f.glow(np.where((np.abs(X - q[0]) + np.abs(Y - q[1]) < 2.4) & ~f.solid & (Y < GROUND - 1), .9 * z, 0), STAR)
    return f
HT = steps(BASE, dict(t=.1, q=.34, x=3, hs=-1.4, st=-3, head=(2, -60, .30), jaw=3.4, eyes=1.1, gl=(-8, -13, -.5), brow=-1., n1=(26, -64, -1., 0), sc=(-22, -42, .3), pl=((-34, -122), (42, -116)), foot=3.), dict(t=.2, q=.52, x=5, hs=-2., st=-3.4, head=(4, -59, .42), jaw=3.8, gl=(-13, -17, -.9), n1=(30, -62, -.8, 0), sc=(-21, -43, .45), pl=((-48, -112), (54, -100))), dict(t=.35, q=.28, x=4, hs=1.2, st=2., head=(0, -60, .10), jaw=2., gl=(-9, -10, -.4), n1=(20, -56, -1.4, 0), sc=(-23, -39, .1), pl=((-52, -92), (58, -76)), foot=0.), dict(t=.5, q=-.10, x=1, hs=1.4, st=2.4, head=(-2, -60, -.12), jaw=1., gl=(-1, 2.5, -.15), eyes=.7, brow=.8, n1=None, sc=(-24, -38, -.2), pl=((-44, -100), (48, -92))), dict(t=.65, q=.12, x=1, hs=-.8, st=-1., head=(-1, -60, .04), jaw=0., gl=(0, 0, 0.), brow=.9, eyes=.7, pl=None, o=-.10, sc=BASE['sc']), dict(t=.85, q=.0, x=0, hs=.4, st=.6, head=BASE['head'], brow=.4, eyes=.85, o=.03), None)
def hurt(i): return idle(0) if i == 6 else figure(**HT[i])
DT = steps(BASE, dict(HT[0]), dict(HT[1]), dict(t=.3, q=.22, x=4, hs=.8, st=2., head=(-3, -59, -.14), gl=(0, 1.4, -.1), jaw=1.6, eyes=1.1, brow=-1., n1=None, sc=(-23, -41, -.05), pl=((-50, -96), (56, -86)), foot=0.), dict(t=.38, q=.02, hs=.5, st=.5, head=(-1, -60, .08), jaw=0., eyes=.45, brow=-.8, smile=-.5, pl=((-50, -78), (57, -62)), on=.9), dict(t=.45, q=.10, hs=-.5, eyes=.1, head=(-1, -59, -.10), un=.5, pl=((-52, -46), (58, -26)), on=.75), dict(t=.52, q=.03, sink=12, eyes=.05, un=.1, sc=(-22, -36, -.1), pl=((-54, -5), (60, -12)), on=.6), dict(t=.6, q=.08, sink=30, pl=((-58, -14), (64, -5)), on=.5, ga=(-26, -48)), dict(t=.68, q=.04, sink=50, pl=((-62, -6), (68, -8)), on=.4, ga=(-32, -28)), dict(t=.76, q=.06, sink=68, pl=((-66, -5), (71, -5)), on=.3, ga=(-34, -6)), dict(t=.84, sink=84, pl=((-68, -5), (73, -5)), on=.2, ga=(-35, -9)), dict(t=.92, sink=96, on=.1, ga=(-36, -5)), dict(sink=104, on=0.), dict(sink=110))
def death(i):
    f = figure(**DT[min(i, len(DT) - 1)]); k = DT[min(i, len(DT) - 1)]['sink']
    if 5 <= i <= 12:                                               # the light that is left on the horizon
        w = {5: 30, 6: 44, 7: 48, 8: 44, 9: 36, 10: 26, 11: 18, 12: 10}[i]; e = ((X - CX - 8) / w) ** 2 + ((Y - GROUND) / 5.) ** 2; f.glow(np.where((e < 1) & ~f.solid & (Y < GROUND + 1.5), .75 * (1 - e) + .12, 0), STAR)
    f.gone = {11: .10, 12: .27, 13: .47, 14: .68, 15: .90, 16: 9}.get(i, 0); return f
CLIPS = dict(idle=(idle, 24), attack=(attack, 10), cast=(cast, 12), hurt=(hurt, 7), death=(death, 17)); STRIKES = dict(attack=[5]); VOICE, LIGHT, BITS = 'hag', STAR, NIGHT
