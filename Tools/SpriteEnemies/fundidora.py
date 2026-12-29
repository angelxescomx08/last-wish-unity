"""Matrona del Crisol: she wears the crucible on her head like a hat for Sundays. The spoons on her belt used to be people; they still look worried."""
import kit; CANVAS = (412, 206, 250, 184); kit.canvas(*CANVAS)
from kit import *
SKIN = ramp('10121f', '2a3248', '4c5a74', '7f91a6', 'bccbd2'); HOT = ramp('4a1424', 'a02a20', 'ea6222', 'ffb23e', 'fff2ae'); DRESS = ramp('260a22', '5a1538', '98244a', 'd04c5e', 'f29a88'); APRON = ramp('3a2a30', '7a5f54', 'b89a78', 'e2cba0', 'fbf2d8'); IRON = ramp('0c0b14', '24232f', '434150', '6e6c7a', 'a8a4ac'); SPOON = ramp('2c3244', '6c7a90', 'b8c8d0', 'f6fbfa'); WATER = ramp('12305e', '2a72b0', '6cc4e4', 'd8f6ff'); MELT = ramp('8a2010', 'e8501a', 'ff9c2c', 'ffe272', 'fffce4')
PALETTE = SKIN + HOT + DRESS + APRON + IRON + SPOON + WATER
#  hip: the waist goes to one side and the pot does not; head; pot: how far it is from her head, and its tilt; fill: what is left inside; e1, w1, la, lt: the arm of the ladle, where it points and how its bowl is turned; lad: 1 in her hand, 0 on her belt; lf: full
#  e2, w2, g2: the arm of the pot (0 palm on the iron, 1 fist, 2 fingers wide open); back: the arm of the ladle goes behind the head; sp: the spoons swing; heat: how hot each hand is; f1, f2: her clogs; crust: molten iron over her own shoulders
BASE = dict(x=0., y=0., lean=0., sq=1., wide=1., hip=0., head=(0., 0., 0.), pot=(0., 0., 0.), fill=1., eyes=.8, brow=.4, jaw=0., puff=0., e1=(-42., -50.), w1=(-54., -63.), la=3.02, lt=0., lad=1, lf=1., e2=(45., -83.), w2=(24., -114.), g2=0, g1=1, bow=1, back=0, up=1, face=1, dip=0, boil=0., cool=0, free=(), pabs=None, last=0, sp=0., sp2=0., hem=0., heat=(1., 1.), f1=(-19., 0.), f2=(14., 0.), crust=0., drip=0., t=0., tub=1, wet=0.)
def figure(**kw):
    p = dict(BASE); p.update(kw); f = Fig(); b_ = bend(p['x'], p['y'], p['lean'], p['sq'] * .89, p['wide'] * 1.05, 96., .07); at = lambda q: b_((q[0] + p['hip'] * math.exp(-((q[1] + 42) / 26) ** 2),) + tuple(q[1:])); P = lambda *L: [at(q) for q in L]; hm = p['hem']; T = p['t']; G = lambda *L: [(CX + a, GROUND + b) for a, b in L]
    # --- the tub where things go to say pfff
    def tub(front=0):
        cut = None if not front else (Y > GROUND - 21 + 3.2 * np.sqrt(np.clip(1 - ((X - CX + 52) / 14) ** 2, 0, 1)))
        f.form(G((-66, -21), (-64, -.5), (-52, .8), (-40, -.5), (-37, -21), (-52, -18)), APRON, 8, -.24, .1, cut=cut); f.form(G((-67, -21), (-52, -25.4), (-36, -21), (-52, -17)), APRON, 2, -.05, cut=cut)
        if not front:
            f.flat(ring(G((-63.6, -21), (-52, -23.8), (-39.6, -21), (-52, -18.6))), WATER[1])
            if p['boil'] < .1: f.stroke(G((-59 + 2 * math.sin(tau * T), -21), (-53, -20)), WATER[2], .7); f.stroke(G((-50, -22), (-45 + 2 * math.sin(tau * T), -21.4)), WATER[3], .5)
            else: [f.orb(CX - 60 + 4 * k, GROUND - 22 - 2 * p['boil'] * abs(math.sin(k * 2.1 + T * 30)), 2.4, 2.2, WATER, .2) for k in range(5)]
        for x in (-60, -54.6, -49, -43.6): f.stroke(G((x, -17 + abs(x + 52) * .1), (x * .97 - 1.6, -.6)), APRON[0], .55)
        for y in (-13, -4.6): f.stroke(G((-65.4 - y * .05, y - 1), (-52, y + 1.6), (-38 + y * .05, y - 1)), IRON[3], 1.); f.stroke(G((-65.4 - y * .05, y), (-52, y + 2.6), (-38 + y * .05, y)), IRON[1], .5)
    if p['tub']: tub()
    # --- clogs of cast iron
    for (x, y), lo in ((p['f2'], -.05), (p['f1'], .1)): q = (CX + p['x'] + x, GROUND + y); f.form([(q[0] - 15, q[1] - 3), (q[0] - 12, q[1] - 7.4), (q[0] - 2, q[1] - 10), (q[0] + 9, q[1] - 9), (q[0] + 10, q[1] + .5, 1), (q[0] - 14, q[1] + .5, 1)], IRON, 4, lo); f.stroke([(q[0] - 12, q[1] - 5), (q[0] - 6, q[1] - 7)], IRON[4], .6)
    # --- how her arms are made: iron, more and more red, and white where she touches things
    def hot(m, v, q, h):
        if h < .03: return
        z = q + .05 * (noise(X * .35, Y * .35, 5) - .5) + (BAYER - .5) * .09; f.ink(m & (z > 1.02 - .52 * h), HOT, v * .62 - .10); f.ink(m & (z > 1.06 - .36 * h), HOT, v * .8 + .08); f.ink(m & (z > 1.10 - .24 * h), HOT, v * .6 + .38)
    def arm(a, b, c, lo, h, out=1, k_=1.):
        u = math.atan2(c[1] - b[1], c[0] - b[0]); n = (-math.sin(u) * out, math.cos(u) * out); m1 = ((a[0] + b[0]) / 2 + 1, (a[1] + b[1]) / 2 + 1.5); m2 = (b[0] * .6 + c[0] * .4 + n[0] * 2.2, b[1] * .6 + c[1] * .4 + n[1] * 2.2); L = [a, m1, b, m2, c]; m, v, q, d = tube(L, (8.6, 9., 6.6, 8.4, 5.), 60); f.part(m, SKIN, v + lo + .10 * (noise(X * .5, Y * .5, 6) - .5)); hot(m, v, q, h)
        r = curve(L, .82); f.stroke([(r[0] + n[0] * 4 - 1, r[1] + n[1] * 4), (r[0], r[1])], SKIN[0] if h < .3 else HOT[0], .6)
        g = [a, ((a[0] + m1[0]) / 2 + .4, (a[1] + m1[1]) / 2), (b[0] * .22 + m1[0] * .78, b[1] * .22 + m1[1] * .78)]; f.limb(g, (9.4 * k_, 11.4 * k_, 9.6 * k_), DRESS, lo + .02, n=34); k = math.atan2(g[2][1] - g[1][1], g[2][0] - g[1][0]); Z = lambda i, j: (g[2][0] + i * math.cos(k) - j * math.sin(k), g[2][1] + i * math.sin(k) + j * math.cos(k)); f.form([Z(-2, -10.2 * k_), Z(3, -9.8 * k_), Z(4, 0), Z(3, 9.8 * k_), Z(-2, 10.2 * k_), Z(-1, 0)], APRON, 2, lo + .06)
        for i, j in ((-7, -5), (-9, 4), (-15, -2), (-4, 0)): r = Z(i, j); f.flat((np.hypot(X - r[0], Y - r[1]) < 1.35), APRON[3])
        f.stroke([(a[0] - 3, a[1] - 7), (m1[0] - 5, m1[1] - 7)], DRESS[4], .7); f.stroke([Z(-4, 3), Z(-10, 5), Z(-16, 3)], DRESS[0], .7)
    def fist(q, d, h, lo=.05, s=1.):
        c, z = math.cos(d), math.sin(d); B = lambda *L: [(q[0] + (u * c - v * z) * s, q[1] + (u * z + v * c) * s) for u, v in L]; R = HOT if h > .3 else SKIN; k = .3 if h > .3 else lo; f.form(B((-6, -5), (0, -7), (6, -5.6), (7.4, 0), (6, 6), (0, 6.8), (-6, 5)), R, 5, k)
        for i in range(4): f.stroke(B((6.6, -4.4 + i * 3), (.6, -4 + i * 2.8)), R[2] if h > .3 else R[1], .55)
    # --- the skirt
    HM = [(-37 + hm, -5.5), (-30 + hm, -3), (-23 + hm, -5), (-15 + hm, -2.6), (-7 + hm, -4.6), (1 + hm, -2.6), (10 + hm, -4.6), (18 + hm, -2.6), (26 + hm, -4.6), (33 + hm, -2.8), (39 + hm, -6)]
    sk = f.form(P((-16, -50), (-24, -38), (-31 + hm * .3, -22), (-36 + hm * .7, -10), *HM, (36 + hm * .7, -14), (31 + hm * .3, -28), (24, -42), (16, -51)), DRESS, 13, .02, .05)
    dots = lambda m, L: [f.flat((((X - q[0]) / 1.5) ** 2 + ((Y - q[1]) / 1.5) ** 2 < 1) & m, APRON[3]) for q in P(*L)]
    for a, b, c, d in ((12, 15, 17, 0), (20, 25, 28, 0), (25, 31, 35, 1), (-22, -30, -32, 1)): f.stroke(P((a, -46), (b + hm * .3, -22), (c + hm, -2)), DRESS[d], 1.1, sk); f.stroke(P((a - 2, -44), (b - 2 + hm * .3, -22), (c - 2.4 + hm, -3)), DRESS[3], .6, sk)
    dots(sk, [(x + (4 if j % 2 else 0) + hm * (1 + y / 44), y) for j, y in enumerate((-39, -31, -23, -15, -7)) for x in (9, 18, 27, 34)])
    f.stroke(P(*[(x, y - 4) for x, y in HM]), DRESS[1], .6, sk)
    # --- the trunk: a safe with a bosom
    tr = f.form(P((-15, -45), (-22, -54), (-31, -60), (-32, -68), (-25, -77), (-8, -82), (10, -83), (24, -80), (32, -70), (28, -57), (19, -46), (2, -42)), DRESS, 14, .04, .05); dots(tr, [(12, -76), (22, -73), (17, -66), (27, -64), (10, -58), (20, -56)])
    f.stroke(P((9, -80), (13, -66), (10, -50)), DRESS[1], .8)
    ap = f.form(P((-15, -80), (-24, -72), (-31, -64), (-27, -56), (-21, -48), (-28 + hm * .3, -30), (-32 + hm * .8, -8, 1), (-20 + hm, -5), (-8 + hm, -6.6), (2 + hm, -4.6, 1), (3 + hm * .3, -28), (4, -48), (4, -64), (-1, -79), (-8, -76)), APRON, 9, .03, .10)
    f.stroke(P((-28, -59), (-20, -55.6), (-10, -56.6), (2, -58)), APRON[1], .9, ap); f.stroke(P((-26, -69), (-20, -71)), APRON[4], .8, ap)
    for x, y, r in ((-22, -22, 2.6), (-8, -31, 2.), (-14, -13, 3.), (-6, -66, 1.8), (-19, -36, 1.4)): q = P((x + hm * max(0, 1 + y / 44), y))[0]; d = np.hypot(X - q[0], Y - q[1]) + 1.4 * (noise(X * .7, Y * .7, int(r * 9)) - .5); f.flat((d < r + 1) & ap, APRON[1]); f.flat((d < r - .3) & ap, DRESS[1] if y > -60 else APRON[0])
    f.stroke(P((-15, -80), (-6, -84), (4, -83)), APRON[2], 1.2)
    # --- the belt and those who were not careful
    f.form(P((-23, -51), (-22, -45), (-6, -41.6), (10, -42), (21, -46), (21, -51.6), (8, -47.4), (-8, -47)), IRON, 2, .1); q = P((-10, -44.4))[0]; f.form([(q[0] - 4.4, q[1] - 4), (q[0] + 4.4, q[1] - 4), (q[0] + 4.4, q[1] + 4), (q[0] - 4.4, q[1] + 4)], HOT, 2, .15); f.flat((np.abs(X - q[0]) < 1.8) & (np.abs(Y - q[1]) < 1.8), IRON[0])
    def spoon(i, x, y, L, s):
        a = at((x, y)); s = s + .12 * math.sin(i * 2.1); c, z = math.cos(s), math.sin(s); B = lambda *Q: [(a[0] + u * c + v * z, a[1] - u * z + v * c) for u, v in Q]; f.limb(B((0, 0), (0, L)), (1.2, 1.1), SPOON, .1, n=12); f.form(B((-1.4, L - 1), (-4.2, L + 3), (-3.9, L + 7.8), (0, L + 10.4), (3.9, L + 7.8), (4.2, L + 3), (1.4, L - 1)), SPOON, 3, .12)
        for u in (-1.4, 1.4): r = B((u, L + 3.6))[0]; f.flat((np.abs(X - r[0]) < .6) & (np.abs(Y - r[1]) < .95), SPOON[0])
        r = B((0, L + 6.8))[0]; f.flat((np.abs(X - r[0]) < (.6 if i % 2 else 1.1)) & (np.abs(Y - r[1]) < (1. if i % 2 else .55)), SPOON[0])
        if i == 1: [f.stroke(B((u, L + 1), (u * 1.9, L - 1.4)), APRON[3], .7) for u in (-2.8, 2.8)]             # this one had a helmet
        if i == 3: r = B((0, L - .6))[0]; f.stroke(B((-2.6, L + .6), (0, L - 1.6), (2.6, L + .6)), HOT[2], .9)      # and this one red hair
    for i, (x, y, L) in enumerate(((-19, -46, 8), (-2, -42, 12), (6, -42, 6), (13, -44, 13), (20, -47, 8))): spoon(i, x, y, L, p['sp'] + (p['sp2'] if i % 2 else -.4 * p['sp2']))
    if not p['lad']: ladle(f, at((24, -46)), 1.75 - p['sp'], 0., 0, T)
    hx_, hy_, r = p['head']; r += .008 * p['lean']; oh = at((-6 + hx_, -80 + hy_)); hd = about((-6, -80), r, (0, 0), 1.1); K = lambda *L: [(q[0] + 6 + oh[0], q[1] + 80 + oh[1]) + tuple(q[2:]) for q in (hd(q) for q in L)]; j = p['jaw']; pf = p['puff']
    o = K((-7.5, -104))[0]; px, py, pr = o[0] + p['pot'][0], o[1] + p['pot'][1], p['pot'][2]; px, py = (CX + p['pabs'][0], GROUND + p['pabs'][1]) if p['pabs'] else (px, py); pc, ps = math.cos(pr), math.sin(pr); PB = lambda u, v: (px + u * pc - v * ps, py + u * ps + v * pc)
    # --- the arm that holds the pot
    W1 = PB(-24, -11) if p['g1'] == 0 else at(p['w1']); W2 = PB(26, -12) if p['g2'] == 0 else at(p['w2'])
    far = lambda: arm(at((25, -73)), at(p['e2']), W2, -.08, p['heat'][1], -1)
    near = lambda: arm(at((-25, -66)), at(p['e1']), W1, .04, p['heat'][0], p['bow'], .86)
    if p['up']: far()
    if p['back']: p['lad'] and ladle(f, W1, p['la'], p['lt'], p['lf'], T); near(); fist(W1, p['la'], p['heat'][0])
    # --- head
    def face():
        f.form(K((-14, -84), (6, -86), (12, -78), (4, -71), (-10, -70), (-20, -74)), SKIN, 6, -.12)
        f.form(K((-2, -100), (6, -101), (13, -94), (13, -85), (8, -80), (2, -84)), IRON, 5, .02); [f.stroke(K((1 + k * 3.4, -99 + k), (6 + k * 2.8, -91), (4 + k * 1.6, -83)), IRON[3], .5) for k in range(3)]                          # hair, in its net
        if j > .1: f.form(K((-22, -80), (-22, -75 + 5 * j), (-15, -71 + 6 * j), (-6, -73 + 4 * j), (-3, -80)), SKIN, 4, .0); f.flat(ring(K((-20, -80), (-20, -76 + 4.4 * j), (-14.6, -74 + 5.4 * j), (-9, -76 + 4 * j), (-8, -80))), HOT[0]); f.teeth(K((-19.4, -79.4))[0], K((-9, -79.4))[0], 4, 2.2, APRON, .9)
        h = f.form(K((-19, -101), (-8, -104), (2, -101), (5, -92), (4, -82), (-3, -75.4), (-13, -74.6), (-22, -78), (-25, -86), (-24, -95)), SKIN, 9, .07, .06)
        f.form(K((-6, -82), (0, -83), (3, -79), (-3, -75), (-10, -74.6)), SKIN, 3, .06); f.stroke(K((-7, -84), (-4, -80), (-6, -77)), SKIN[1], .7)                              # jowl
        for x, w, sl in ((-20.8, 2.6, .44), (-10.6, 3.2, -.40)):
            q = K((x, -90.4))[0]; f.flat((np.hypot((X - q[0]) / (w + 1.5), (Y - q[1]) / 3.5) < 1) & h, SKIN[0])
            if p['eyes'] > .1: f.eye(q[0], q[1] + .2, w, 2.5, MELT, p['eyes'], sl * (1 + p['brow']) + r, SKIN[0], look=(-.8, .3), cut=h)
            else: f.stroke(K((x - w, -89.6), (x, -88.6), (x + w, -89.6)), SKIN[2], .7)
            g = 1 if x < -15 else -1; b = 1.7 * p['brow']; f.form(K((x - 4.6 * g, -96.6 - b * .3), (x, -97 + b * .4), (x + 4.4 * g, -94 + b), (x + 3.4 * g, -91.8 + b), (x - 1 * g, -93.8 + b * .3), (x - 4.6 * g, -94)), IRON, 2, .06)
        f.form(K((-15.4, -90), (-20, -87), (-24.6, -83.4), (-24, -80), (-18, -79.6), (-13, -81), (-12, -86)), SKIN, 4, .16); q = K((-20.6, -80.6))[0]; f.flat((np.abs(X - q[0]) < 1.1) & (np.abs(Y - q[1]) < .7), SKIN[0]); f.stroke(K((-22, -84.4), (-19, -87)), SKIN[4], .7)
        if pf > .1: q = K((-20.5 - pf, -76.8))[0]; f.orb(q[0], q[1], 3.2, 2.8, DRESS, .2); f.flat(np.hypot(X - q[0] + .8, Y - q[1]) < 1.2, DRESS[0])
        elif j <= .1: f.form(K((-22, -77.6), (-18, -79), (-14, -78), (-9, -78.6), (-10, -76), (-15, -74.6), (-20, -75)), DRESS, 2, .16); f.stroke(K((-22, -77), (-15, -76.6), (-9, -78.4)), DRESS[0], .6)
        q = K((-6.6, -79.4))[0]; f.flat(np.hypot(X - q[0], Y - q[1]) < 1.1, SKIN[0])                                         # the mole every aunt has
        f.form(K((1, -92), (6, -93), (7, -88), (4, -84), (1, -86)), SKIN, 2, .06); q = K((4.6, -80.6))[0]; f.flat(np.abs(np.hypot(X - q[0] - 1.5 * p['sp'], Y - q[1]) - 2.8) < .85, HOT[3])
    if p['face']: face()
    # --- the ring of cloth, and the crucible
    if p['face'] == 1: f.form(K((-24, -101), (-22, -107), (-8, -109), (6, -107), (9, -101), (6, -97), (-8, -96), (-21, -97.4)), APRON, 4, .10); [f.stroke(K((x, -108), (x + 3, -102), (x + 1, -97)), DRESS[2], .9) for x in (-19, -11, -3, 4)]
    if not p['last']: crucible(f, px, py, pr, p['fill'], T, p['drip'])
    if not p['up']: far()
    def open_hand(q, d, h, L=1.): fist(q, d, h, -.05, .8); [f.limb([(q[0] + 4 * math.cos(d + a), q[1] + 4 * math.sin(d + a)), (q[0] + 12 * L * math.cos(d + a * 1.2), q[1] + 12 * L * math.sin(d + a * 1.2))], (2.1, 1.3), HOT if h > .3 else SKIN, .2, n=14) for a in (-.9, -.35, .15, .65)]
    def palm(q, z, h):                                               # the hand, flat against the iron: z -1 on its left side, 1 on its right
        R = HOT if h > .3 else SKIN; M = lambda u, v: (q[0] + z * (u * pc) - v * ps, q[1] + z * (u * ps) + v * pc); f.form([M(u, v) for u, v in ((3, 8), (5, 0), (2, -6), (-4, -8), (-8, -5), (-6, 1), (-2, 6))], R, 4, .24)
        for k in range(4): f.limb([M(-1 - k * .3, -5 + k * 2.9), M(-6, -7.6 + k * 3.1), M(-11.4 + abs(k - 1.4), -7.4 + k * 3.4)], (2., 1.9, 1.4), R, .24, n=18, line=R[1])
    if p['g2'] == 0: palm(W2, 1, p['heat'][1])
    elif p['g2'] == 1: fist(W2, -.6, p['heat'][1], -.05)
    else: open_hand(W2, math.atan2(W2[1] - at(p['e2'])[1], W2[0] - at(p['e2'])[0]), p['heat'][1])
    def shed():                                                      # what was in the pot comes down over her
        if p['last']: crucible(f, px, py, pr, p['fill'], T, p['drip'])
        k = p['crust']
        for i, (u, L) in enumerate(((-20, 26), (-13, 44), (-5, 22), (4, 50), (12, 30), (20, 40)) if k > .02 else ()): a = PB(-u, -24); b = (a[0] + 2 * math.sin(i * 1.7), max(a[1] + 2, min(GROUND - 1.5 - i % 2, a[1] + L * k))); m, v, q, d = tube([a, ((a[0] + b[0]) / 2 + 1, (a[1] + b[1]) / 2), b], (3.6, 2.4, 3.3), 30); f.glow(np.where(m, .45 + .6 * v, 0), MELT) if not p['cool'] else f.part(m, IRON, v + .12)
    # --- the arm of the ladle, in front of all
    if not p['back']:
        if p['lad']: ladle(f, W1, p['la'], p['lt'], p['lf'], T)
        near()
        if p['g1'] == 0: palm(W1, -1, p['heat'][0])
        elif p['g1'] == 1: fist(W1, p['la'], p['heat'][0])
        elif p['g1'] == 2: open_hand(W1, p['la'], p['heat'][0])
        if p['dip']: tub(1)
    shed()
    for k, (x, y, a) in enumerate(p['free']): q = (CX + x, GROUND + y); loose(f, q, a, k)
    f.p = p; f.mouth = PB(-6, -29); f.bowl = (W1[0] + 40 * math.cos(p['la']), W1[1] + 40 * math.sin(p['la'])); f.pot = PB(0, -13); return f
def loose(f, q, a, k):                                               # a spoon that nobody holds any more, and is glad of it
    c, s = math.cos(a), math.sin(a); B = lambda *L: [(q[0] + u * c - v * s, min(GROUND + .4, q[1] + u * s + v * c)) for u, v in L]; f.limb(B((0, 0), (0, -10)), (1.1, 1.2), SPOON, .1, n=12); f.form(B((-1.4, -9), (-4.2, -13), (-3.9, -17.8), (0, -20.4), (3.9, -17.8), (4.2, -13), (1.4, -9)), SPOON, 3, .12)
    for u in (-1.5, 1.5): r = B((u, -16))[0]; f.flat((np.abs(X - r[0]) < .6) & (np.abs(Y - r[1]) < .95), SPOON[0])
    f.stroke(B((-1.8, -13), (0, -12), (1.8, -13)), SPOON[0], .5)
def ladle(f, q, a, lt, full, T):
    c, s = math.cos(a), math.sin(a); E = (q[0] + 27 * c, q[1] + 27 * s); f.limb([(q[0] - 13 * c, q[1] - 13 * s), q, E], (1.6, 1.7, 1.9), IRON, .16, n=40); r = (q[0] - 14 * c, q[1] - 14 * s); f.flat(np.abs(np.hypot(X - r[0], Y - r[1]) - 2.4) < .9, IRON[3])
    z = -1 if c < 0 else 1; cc, ss = math.cos(lt), math.sin(lt); B = lambda *L: [(E[0] + u * z * cc - v * ss, E[1] + u * z * ss + v * cc) + tuple(w) for u, v, *w in L]; f.form(B((-1, -3, 1), (1, 5), (7, 10), (14, 9.6), (20, 4), (21.6, -3, 1)), IRON, 6, .12); f.stroke(B((3, 5), (8, 8.4)), IRON[4], .6); f.form(B((-2, -3), (10, -6.4), (24.6, -4), (10, -.4)), IRON, 2, .2)
    m = ring(B((1, -3.2), (10, -5.4), (20.4, -3.6), (10, -1.4)))
    if full > .1:
        f.glow(np.where(m, .62 + .4 * noise(X * .5 + T * 6, Y * .5, 3), 0), MELT); r = B((22.4, -2))[0]; k = (T * 2) % 1; f.glow(np.where((np.abs(X - r[0]) < 1.1) & (Y > r[1] - 1) & (Y < r[1] + 5), .8, 0), MELT)
        if full >= 1 and k < .8: y = r[1] + 5 + 34 * k * k; f.glow(np.where(((X - r[0]) / 1.3) ** 2 + ((Y - y) / 2.) ** 2 < 1, .8, 0) * (Y < GROUND), MELT)
    else: f.flat(m, IRON[0])
def crucible(f, x, y, r, fill, T, drip):
    c, s = math.cos(r), math.sin(r); B = lambda *L: [(x + u * c - v * s, y + u * s + v * c) + tuple(w) for u, v, *w in L]; pv = (X - x) * -s + (Y - y) * c; pu = (X - x) * c + (Y - y) * s
    for z in (-1, 1): f.limb(B((z * 21, -17), (z * 29, -18), (z * 28, -10), (z * 19, -8)), (2.2, 2.4, 2.4, 2.2), IRON, .1, n=30)
    m = f.form(B((-11, 1), (-18, -4), (-22.4, -13), (-22, -22), (-24, -26, 1), (24, -26, 1), (22, -22), (22.4, -13), (18, -4), (11, 1)), IRON, 11, .06, .16); f.form(B((-24.6, -21), (-24, -27.4, 1), (-30, -29, 1), (-27, -22)), IRON, 2, .16)                  # the lip it pours from
    f.ink(m & (np.abs(pv + 19.6) < 1.7), IRON, relief(m, 11) + .22); [f.flat(np.hypot(X - q[0], Y - q[1]) < .9, IRON[4]) for q in B(*[(u, -19.6) for u in (-16, -8, 0, 8, 16)])]
    for L in (((-13, -3), (-10, -8), (-13, -13)), ((3, 0), (5, -6), (2, -10), (5, -15)), ((14, -3), (12, -7), (15, -10))):                              # it is old, and it is full
        g = tube(B(*L), (1.5, 1.1, .5), 26)[0] & m; f.glow(np.where(g, .30 + .34 * fill, 0), MELT)
    f.form(B((-25, -26), (0, -31.6), (25, -26), (0, -21)), IRON, 2, .18); w = ring(B((-21.6, -26.2), (0, -30.4), (21.6, -26.2), (0, -22.6))); f.flat(w, IRON[0])
    if fill > .05:
        f.glow(np.where(w, .55 + .5 * noise(pu * .22 + T * 5, pv * .5, 3), 0), MELT)
        for k, (u, ph) in enumerate(((-9, .1), (6, .45), (14, .8))): z = (T * 2 + ph) % 1; q = B((u, -26 - .6))[0]; g = np.hypot((X - q[0]) / (3.4 * z + .6), (Y - q[1]) / (3. * z + .5)); f.glow(np.where((g < 1) & (z < .85), 1.05 - .5 * g, 0), MELT)
        for u, L in ((-20, 8 + 7 * drip), (-14.6, 4.6), (9, 6), (18.4, 3.4 + 4 * drip)) if fill > .4 else (): a, b = B((u, -24.4 + abs(u) * -.06), (u * .99, -24 + L)); g = tube([a, b], (1.7, 1.5), 14)[0]; f.glow(np.where(g, .86 - .02 * np.hypot(X - a[0], Y - a[1]), 0), MELT)
def pour(f, a, b, w0, w1, seed, k=1., curl=0.):                          # molten metal in the air, from a to b: one body with torn edges, that opens as it falls
    m = (a[0] * .62 + b[0] * .38 + curl, a[1] * .8 + b[1] * .2); L = [a, m, ((m[0] + b[0]) / 2 + curl * .5, (m[1] + b[1]) / 2), b]; t = np.linspace(0, 1, 70); C = curve(L, t); W_ = w0 + (w1 - w0) * t ** 1.4; best = np.full((H, W), 9.)
    for (x, y), w, u in zip(C, W_, t): best = np.minimum(best, np.hypot(X - x, Y - y) / (w * (.74 + .5 * noise(Y * .16 - seed * 1.7, X * .2, 5))))
    st = noise(X * .34 + seed, Y * .10 - seed * 1.3, 8); f.glow(np.where(best < 1, (1.12 - .5 * best ** 2 - .24 * st) * k, 0), MELT)
def splash(f, x, y, R, k, seed, n=11):                                   # where it lands: a crown of drops and the puddle
    f.glow(blast(x, y - R * .35, R, 1.1 * k, seed, .8), MELT); f.glow(np.where(((X - x) / (R * 1.9)) ** 2 + ((Y - GROUND + 1) / 3.2) ** 2 < 1, .95 * k - .35 * np.abs(X - x) / (R * 1.9), 0) * (Y < GROUND + 3), MELT)
    for i in range(n): a = -math.pi * (i + .5) / n; d = R * (1.15 + .5 * ((i * 7 + seed) % 5) / 4); q = (x + 1.35 * d * math.cos(a), y + d * math.sin(a)); f.glow(np.where(((X - q[0]) / 2.) ** 2 + ((Y - q[1]) / 2.4) ** 2 < 1, .9 * k, 0), MELT)
def puddle(f, x, R, k): f.glow(np.where(((X - x) / R) ** 2 + ((Y - GROUND + .4) / 2.6) ** 2 < 1, k - .3 * np.abs(X - x) / R + .2 * (noise(X * .3, Y * .3, 4) - .5), 0) * (~f.solid), MELT)
def idle(i):
    t, b, l, l2, l3 = sway(i); z = {11: .3, 12: .8, 13: 1., 14: 1., 15: 1., 16: .9, 17: .6, 18: .2}.get(i, 0.)      # it is soup, and it is too hot
    f = figure(t=t, sq=1 + .012 * b, hip=2.4 * l, lean=-.6 * l, head=(.8 * l2 - 1.5 * z, .4 * l2 + .5 * z, -.02 * l2 - .03 * z), pot=(0, 0, .03 * l3), drip=.4 + .4 * l2, sp=.10 * l2, sp2=.07 * l3, hem=.8 * l3, e1=(-42 - .4 * l - 1 * z, -50 - .8 * l - 4 * z), w1=(-54 + .5 * l2 + 3 * z, -63 - 1.2 * l2 - 4 * z), la=3.02 + .03 * l2, e2=(45 + 1.2 * l2, -83 - .6 * b), puff=z if z > .5 else 0., eyes={4: .4, 5: .1, 6: .5}.get(i, .8 - .25 * z), brow=.4 - .3 * z)
    if 13 <= i <= 17: q = i - 13; f.smoke([(CX - 40 - 5 * k - 2.4 * q, GROUND - 74.5 - .8 * k, 1.6 + .75 * k, 1.) for k in range(2 + min(q, 4))], ramp('6e6c7a', 'a8a4ac', 'e2e0e4'), True, seed=3)
    return f
AT = steps(BASE, None, dict(lean=3, sq=.96, hip=3, head=(1, 1, .04), e1=(-46, -80), w1=(-42, -112), la=-.62, lt=.25, lf=.05, brow=.8, sp=-.2, bow=-1), dict(lean=5, sq=.92, hip=4, head=(1, 2, .02), e1=(-46, -76), w1=(-38, -108), la=-.42, lt=.5, pot=(0, 0, -.10), drip=1.6, brow=.9, sp=.15),
    dict(lean=11, sq=.93, hip=6, head=(0, 1, -.10), e1=(-12, -52), w1=(20, -58), la=-.28, lt=-.1, lf=.9, bow=1, pot=(0, 0, .10), brow=1.3, eyes=1., sp=.5, sp2=-.2, hem=4, f1=(-14, 0)), dict(x=-10, lean=-9, sq=.99, hip=-5, head=(-2, 0, -.10), e1=(-46, -58), w1=(-66, -66), la=3.3, lt=.4, lf=.9, pot=(0, -1, -.12), jaw=.8, brow=1.3, sp=-.7, sp2=.2, hem=-6, f1=(-26, -4)),
    dict(x=-17, lean=-19, sq=.93, wide=1.03, hip=-8, head=(-3, 1, -.12), e1=(-52, -52), w1=(-76, -52), la=2.86, lt=-1.2, lf=0., pot=(0, 0, -.16), jaw=1., sp=-.9, sp2=.3, hem=-4, f1=(-33, 0)), dict(lean=-17, sq=.94, e1=(-52, -50), w1=(-75, -46), la=2.7, lt=-1.4, pot=(0, 0, -.08), jaw=.5, sp=-.2, sp2=-.3, hem=2),
    dict(x=-10, lean=-8, sq=.96, hip=-2, head=(-1, 1, -.04), e1=(-46, -48), w1=(-62, -46), la=2.7, lt=-.5, pot=(0, 0, .05), jaw=0., brow=.8, sp=.5, hem=4, f1=(-26, 0)), dict(x=-4, lean=-2, sq=.985, hip=1, head=(0, 0, 0), e1=(-43, -49), w1=(-56, -56), la=2.86, lt=0., pot=(0, 0, .03), sp=.2, sp2=0., hem=1, f1=(-21, 0), brow=.6), dict(x=-1, lean=0, sq=1., hip=0, e1=(-42, -50), w1=(-54, -61), la=2.98, lf=.6, pot=(0, 0, 0), sp=-.08, hem=-1, f1=(-19, 0)))
def attack(i):
    if i == 0: return idle(0)
    f = figure(**{**AT[i], 't': i / 10})
    if i == 2: f.glow(blast(CX - 4, GROUND - 124, 9, .9, 3), MELT)
    if i == 3: sweep(f, CX - 6, GROUND - 52, 58, 5.6, 6.3, 7, .7, MELT)
    if i == 4: sweep(f, CX - 22, GROUND - 54, 84, 1.0, 3.2, 15, 1., MELT, sq=.42)
    if i == 5: x, y = f.bowl; pour(f, (x - 1, y + 2), (CX - 146, GROUND - 5), 4, 9, 2, 1., -12); splash(f, CX - 148, GROUND - 4, 18, 1., 3)
    if i == 6: splash(f, CX - 148, GROUND - 2, 19, .62, 6, 9); f.smoke([(CX - 148 + 7 * k, GROUND - 24 - 7 * (k % 2), 7, .8) for k in (-1, 0, 1)], seed=4)
    if i in (7, 8): puddle(f, CX - 148, 30 - 6 * (i - 7), .62 - .22 * (i - 7)); f.smoke([(CX - 150 + 3 * k + 3 * (k % 2), GROUND - 20 - 8 * (i - 7) - 7 * k, 6.5 - k - 1.6 * (i - 7), .8) for k in range(4)], seed=4)
    return f
IN = dict(g1=2, lad=0)
CT = steps(BASE, None, dict(IN, lean=2, hip=2, head=(-1, 1, -.06), e1=(-46, -50), w1=(-52, -70), la=-1.5, heat=(1.15, 1.), eyes=.6, brow=.1, sp=.1, tub=1), dict(lean=-6, sq=.95, hip=5, head=(-3, 2, -.12), pot=(0, 0, .08), e1=(-52, -52), w1=(-58, -46), la=1.6, brow=.6, sp=-.2, hem=-2), dict(g1=3, dip=1, lean=-11, sq=.90, hip=8, head=(-4, 3, -.14), pot=(0, 0, .14), e1=(-54, -48), w1=(-52, -23), boil=.7, eyes=.9, brow=.2, sp=-.3, heat=(.9, 1.)),
    dict(sq=.88, boil=2., eyes=.1, jaw=.9, brow=-.8, heat=(.55, .8), w1=(-52, -22)), dict(sq=.89, boil=2.4, eyes=.08, jaw=.5, heat=(.2, .5), head=(-4, 2, -.04), sp=.1), dict(sq=.90, boil=1.6, jaw=0., puff=1., heat=(0., .3), head=(-3, 1, .04), sp=.2), dict(sq=.92, boil=1., heat=(0., .2), w1=(-52, -24), lean=-9), dict(g1=2, dip=0, boil=.3, lean=-1, sq=1.01, hip=1, head=(0, -1, .05), pot=(0, 0, 0.), e1=(-46, -50), w1=(-54, -74), la=-1.7, puff=0., eyes=.85, brow=.2, heat=(0., .3), sp=.2),
    dict(g1=1, lean=1, w1=(-52, -72), la=-1.2, heat=(.4, .6), boil=0., brow=.7, sp=-.1), dict(lad=1, lean=0, sq=1., hip=0, head=(0, 0, 0), e1=(-42, -50), w1=(-53, -61), la=2.96, lf=.6, heat=(.8, .9), brow=.5), None)
def aura(f, n, r, k, seed):                                            # light that clings to her outline
    m = f.solid.copy(); hot = np.zeros((H, W))
    for j in range(n): g = grow(m); e = g & ~m & (noise(X * .16, Y * .16 + seed * .7, 9) > .10 + .75 * j / n); hot[e] = k * (1.5 - 1.1 * j / n); m = m | e
    f.glow(hot * (~f.solid) * (Y < GROUND), r)
STEAM = ramp('4c6a8c', '8fb4cc', 'cfe6ee', 'ffffff')
def cast(i):
    if i in (0, 11): return idle(0)
    f = figure(**{**CT[i], 't': i / 12})
    if 4 <= i <= 9:
        k = i - 4; aura(f, (0, 5, 7, 7, 6, 3)[k] + 2, WATER, .36, i)
        n = (4, 7, 9, 9, 8, 6)[k]; g = (1., 1.1, 1., .85, .62, .36)[k]; L = [(-52 - 5 * j * (.4 + .12 * k) + 5 * math.sin(j * 1.9 + k), -22 - (3 + 1.6 * k) * j - 3 * k * (k > 3), (8 + .9 * j) * g * (1 if j < n - 2 else .75), 1.) for j in range(n)] + [(-46 + 7 * j, -25 - 3 * k - 5 * (j % 2), 7 * g * (k < 4), 1.) for j in range(3)]
        f.smoke([(CX + a, GROUND + b, c, d) for a, b, c, d in L], STEAM, seed=2); f.smoke([(CX + a - 2, GROUND + b, c * .85, d) for a, b, c, d in L if b > -44], STEAM, True, seed=3) if k < 4 else None
        sparks(f, [(CX - 52 + (14 + 6 * k) * math.cos(j * 2.4), GROUND - 34 - 12 * k * ((j * 5) % 7) / 6 - 6 * j % 23, 1.2 if j % 3 == 0 else .9) for j in range(10)], WATER)
    return f
HV = steps(BASE, None, dict(lad=0, g1=0, bow=-1, lean=2, sq=.93, hip=0, head=(0, 2, 0.), e1=(-48, -78), pot=(0, 0, 0), brow=.8, sp=.15), dict(sq=.88, lean=3, wide=1.03, head=(0, 3, 0.), e1=(-48, -74), e2=(46, -78), brow=1.2, eyes=.6, sp=-.1, drip=1.5), dict(sq=.98, lean=2, wide=1., head=(0, 1, .04), pot=(0, -13, .04), e1=(-46, -86), e2=(44, -90), jaw=.7, eyes=1., sp=.2), dict(sq=1.03, lean=9, hip=5, head=(1, 0, .10), pot=(8, -21, .16), e1=(-38, -92), e2=(48, -94), jaw=.9, drip=2., sp=.4, hem=3, f1=(-22, 0)),
    dict(sq=1.0, lean=14, hip=8, head=(2, 0, .14), pot=(16, -19, .30), e1=(-34, -92), e2=(52, -90), jaw=.4, brow=1.4, sp=.6, sp2=.2, hem=5, f1=(-24, -5), drip=2.4), dict(sq=1.03, lean=15, pot=(18, -20, .34), f1=(-30, -9), sp=.4, sp2=-.2), dict(x=-12, sq=1.04, lean=-4, hip=-4, head=(-1, -1, -.05), pot=(-18, -22, -.7), e1=(-46, -88), e2=(24, -102), jaw=1., sp=-.5, sp2=.2, hem=-5, f1=(-34, -4), fill=.95, drip=3.),
    dict(x=-22, sq=.97, lean=-18, wide=1.02, hip=-10, head=(-3, 1, -.10), pot=(-44, 4, -1.9), e1=(-54, -78), e2=(4, -96), fill=.75, sp=-1., sp2=.3, hem=-7, f1=(-42, 0), eyes=1.1), dict(x=-24, sq=.93, lean=-20, pot=(-46, 8, -2.1), fill=.5, sp=-.5, sp2=-.3, hem=-2, e2=(3, -94)), dict(sq=.94, lean=-18, pot=(-44, 6, -2.2), fill=.25, jaw=.5, sp=.1, hem=3), dict(x=-15, sq=.98, lean=-6, hip=-3, head=(-1, 0, 0.), pot=(-16, -18, -.6), fill=.2, e1=(-46, -86), e2=(28, -100), jaw=0., brow=.8, f1=(-32, 0), sp=.6, hem=4),
    dict(x=-6, sq=.95, lean=1, hip=0, head=(0, 2, 0), pot=(0, 0, .04), fill=.5, e1=(-47, -78), e2=(45, -82), f1=(-23, 0), sp=-.3, hem=-2, brow=.5, drip=.4), dict(x=-1, sq=.985, lean=0, lad=1, g1=1, bow=1, head=(0, 0, 0), e1=(-42, -50), w1=(-53, -60), la=2.96, lf=.6, fill=.85, pot=(0, 0, 0), f1=(-19, 0), sp=.1, hem=0, eyes=.8, brow=.4, drip=.4))
def heavy(i):
    if i == 0: return idle(0)
    f = figure(**{**HV[i], 't': i / 14})
    if i in (3, 4, 5, 6): sparks(f, [(CX + f.p['pot'][0] + 30 * math.cos(j * 2.4 + i), GROUND - 124 - 5 * i + 13 * math.sin(j * 1.7 + i), 1. + .3 * (j % 2)) for j in range(9)], MELT)
    if i == 7: x, y = f.mouth; pour(f, (x - 6, y + 2), (x - 34, y + 46), 7, 8, 1, 1., -10)
    if i in (8, 9, 10):
        k = i - 8; x = CX - 146 - 4 * k; a, b = f.mouth; pour(f, (a - 4, b + 3), (x, GROUND - 4), (13, 12, 5)[k], (23, 26, 10)[k], 3 + k, 1.06, -20)
        splash(f, x, GROUND - 3, (29, 34, 26)[k], (1.1, 1.05, .8)[k], 5 + k, 15); dust(f, x + 6, GROUND - 1, 12, 58 + 6 * k, 1.2 - .1 * k, 3)
    if i in (11, 12): puddle(f, CX - 150, 52 - 12 * (i - 11), .72 - .24 * (i - 11)); f.smoke([(CX - 146 + 9 * k, GROUND - 22 - 10 * (i - 11) - 7 * (k % 2), 10 - abs(k) - 3 * (i - 11), .8) for k in (-3, -2, -1, 0, 1, 2, 3)], seed=4)
    return f
HT = steps(BASE, dict(x=6, lean=12, sq=.97, hip=5, head=(4, -1, .14), pot=(3, -9, .28), eyes=.1, brow=-1., jaw=1., e1=(-46, -66), w1=(-50, -88), la=-2.1, lt=.5, lf=.05, e2=(50, -88), sp=-.8, sp2=.3, hem=-5, f1=(-20, -5), drip=2.), dict(x=11, lean=17, sq=.95, hip=7, head=(5, 0, .20), pot=(6, -13, .40), w1=(-46, -94), la=-1.8, sp=-1.1, hem=-7, f1=(-18, -8)), dict(x=9, lean=7, sq=.93, hip=2, head=(2, 2, .04), pot=(2, 0, -.12), eyes=.5, jaw=.5, e1=(-43, -52), w1=(-54, -70), la=3.4, lt=0., sp=.7, sp2=-.2, hem=5, f1=(-14, 0), drip=1.), dict(x=6, lean=1, sq=.97, hip=-1, head=(0, 1, -.02), pot=(0, 0, .08), eyes=.7, brow=1.3, jaw=0., w1=(-54, -61), la=2.9, lf=.5, sp=-.3, hem=-2, f1=(-16, 0)), dict(x=3, sq=1.01, hip=0, head=(0, 0, 0), pot=(0, 0, -.04), eyes=.8, brow=1.2, w1=(-55, -65), la=3.06, lf=.8, sp=.15, hem=1), dict(x=1, lean=0, sq=1., pot=(0, 0, 0), brow=.8, w1=(-54, -63), la=3.02, sp=-.05, hem=0, f1=(-19, 0)), None)
def hurt(i):
    if i == 6: return idle(0)
    f = figure(**{**HT[i], 't': i / 7})
    if i in (0, 1): [f.glow(np.where(((X - CX - a - 6 * i) / 2.6) ** 2 + ((Y - GROUND + b - 5 * i) / 2.2) ** 2 < 1, .9, 0), MELT) for a, b in ((-14, 138), (-4, 143), (40, 137), (-26, 126), (48, 122))]
    return f
FLAIL = dict(g1=2, g2=2, lad=0, up=1)
DT = steps(BASE, dict(HT[0]), dict(HT[1]), dict(x=9, lean=4, sq=1., hip=-4, head=(1, 0, -.06), pot=(-3, -3, -.34), eyes=1.1, brow=-1., jaw=.8, lad=0, g1=0, e1=(-46, -84), e2=(46, -88), sp=.3, hem=3, f1=(-14, 0), drip=2.4), dict(x=8, lean=-3, hip=5, head=(0, 0, .06), pot=(6, -5, .42), sp=-.3, hem=-3), dict(FLAIL, sq=1.02, lean=2, hip=0, head=(0, 0, .02), pot=(-6, -34, -1.7), e1=(-46, -78), w1=(-54, -104), la=-1.8, e2=(44, -86), w2=(48, -112), eyes=1.2, jaw=1., fill=.8, sp=.1),
    dict(sq=.92, lean=0, head=(0, 2, 0), pot=(0, 0, -3.14), pabs=(-2, -97), last=1, fill=0., crust=.35, e1=(-48, -64), w1=(-62, -84), la=-2.3, e2=(46, -66), w2=(60, -86), sp=.6, sp2=.3, face=2), dict(sq=.95, lean=-6, hip=-5, crust=.75, pot=(0, 0, -3.28), pabs=(-9, -94), e1=(-48, -60), w1=(-66, -62), la=3.1, e2=(46, -70), w2=(58, -94), sp=-.5, free=((-44, -30, .5),)), dict(sq=.82, lean=5, hip=5, crust=1., pot=(0, 0, -3.0), pabs=(5, -80), wide=1.05, e1=(-46, -58), w1=(-62, -76), la=-2.2, e2=(46, -58), w2=(64, -60), face=0, free=((-60, -18, -.6), (46, -34, .4))), dict(sq=.62, lean=2, hip=0, wide=1.1, pot=(0, 0, -3.2), pabs=(0, -58), e1=(-46, -50), w1=(-64, -60), e2=(46, -50), w2=(66, -52), heat=(.6, .6), free=((-74, 0, .3), (62, -12, -.5), (-52, -26, 1.))),
    dict(sq=.36, wide=1.2, pot=(0, 0, -3.06), pabs=(1, -38), e1=(-42, -44), w1=(-60, -22), la=2.6, e2=(44, -40), w2=(64, -20), heat=(.4, .4), cool=1, crust=.8, free=((-88, -8, -.2), (76, 0, .4), (-66, 0, .3), (54, -16, .2))), dict(sq=.20, wide=1.28, pot=(0, 0, -3.20), pabs=(0, -29), e1=(-40, -40), w1=(-58, -10), la=2.8, e2=(42, -36), w2=(60, -8), heat=(.2, .2), free=((-98, 0, -.3), (86, -6, .2), (-74, -5, .1), (62, 0, -.2))), dict(sq=.18, pot=(0, 0, -3.14), pabs=(0, -27), heat=(0., 0.), free=((-104, -4, .1), (92, 0, .3), (-78, 0, -.2), (66, -5, .1))))
def death(i):
    d = dict(DT[min(i, len(DT) - 1)]); n = max(0, i - 11)
    if n: d['free'] = tuple((x * (1 + .05 * n), -abs(5 * math.sin(n * 1.5 + k)), .25 * math.sin(n * 2 + k)) for k, (x, y, a) in enumerate(d['free']))
    f = figure(**{**d, 't': i / 17})
    if i in (9, 10, 11): dust(f, CX, GROUND - 1, 12, 56, 1.4 - .4 * (i - 9), 4)
    if 5 <= i <= 10: q = f.p['pabs'] or (0, -90); f.smoke([(CX + q[0] - 14 + 6 * k + 2 * math.sin(k + i), GROUND + q[1] - 1 - 5 * (k % 2) - 3 * k, 7 - .5 * abs(i - 7), .8) for k in range(6)], seed=6)
    f.gone = {11: .10, 12: .27, 13: .47, 14: .68, 15: .90, 16: 9}.get(i, 0); return f
CLIPS = dict(idle=(idle, 24), attack=(attack, 10), cast=(cast, 12), heavy=(heavy, 14), hurt=(hurt, 7), death=(death, 17)); STRIKES = dict(attack=[5], heavy=[8]); VOICE, HEAVY_VOICE, LIGHT, BITS = 'smelter', 'smelter_splash', MELT, SKIN
