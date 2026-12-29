"""Barril de Ron: full to the brim, and it shows. The tap is its nose, and it has been running since breakfast."""
import kit; CANVAS = (272, 158, 164, 138); kit.canvas(*CANVAS)
from kit import *
OAK = ramp('1e0a14', '4c1a1e', '86342a', 'bc5c34', 'e29450', 'f8c888'); HOOP = ramp('10101e', '2c3048', '565e78', '949eb0', 'dce2e0'); TAP = ramp('341a0c', '80500e', 'c8901e', 'f8d458', 'fff8c0'); FOAM = ramp('7a5a58', 'c8a07c', 'f0dcae', 'fffcec'); CORK = ramp('3a2020', '845436', 'c08e58', 'e8c08a'); EYE = ramp('9a5a50', 'e8c8a0', 'fff4d4', 'ffffff'); HOLE = ramp('08050c', '1c0c14'); RUM = ramp('8a2c08', 'e0701a', 'ffb838', 'fff2a8')
PALETTE = OAK + HOOP + TAP + FOAM + CORK + EYE + HOLE + RUM
R0, R1, TOP, LOW = 20.5, 9.5, -79., -12.                            # the round of its ends, what the belly adds, its top and its bottom
#  lean: it bends like a banana, staves and all; r: how far it has gone over; hat: where its lid is (from the brim) and its turn; f1, f2: the two staves it walks on; o1, o2: each eye by itself; belt: the loose hoop; slosh: the slope of the rum; seam: rum light between the staves
BASE = dict(x=0., y=0., lean=0., sq=1., wide=1., r=0., hat=(-2., -5., -.16), f1=(0., 0.), f2=(0., 0.), o1=.62, o2=.40, look=(-1.2, .6), look2=(.8, 1.), jaw=.25, cork=1., belt=(0., 0., .10), slosh=0., seam=0., drop=.3, spit=(), apart=0., pool=0., fly=())
def girth(v): return R0 + R1 * max(0., 1 - ((v + 45.5) / 34.) ** 2)
def figure(**kw):
    p = dict(BASE); p.update(kw)
    if p['apart'] > 0: return ruin(p)
    f = Fig(); cr, sr = math.cos(p['r']), math.sin(p['r']); px, py = CX + p['x'], GROUND - p['y'] - 43 * p['sq']
    def at(q): h = -q[1] / 78; u, v = q[0] * p['wide'] + p['lean'] * math.copysign(abs(h) ** 1.7, h), q[1] * p['sq'] + 43 * p['sq'] + .10 * abs(p['lean']) * h * h * math.copysign(1, q[0] * p['lean']) * (abs(q[0]) / 20); return (px + u * cr - v * sr, min(GROUND + .8, py + u * sr + v * cr)) + tuple(q[2:])
    P = lambda *L: [at(q) for q in L]; B = lambda a, v, out=0.: at(((girth(v) + out) * math.sin(math.radians(a)), v + .19 * (girth(v) + out) * math.cos(math.radians(a)))); arc = lambda v, a0, a1, n=13, out=0.: [B(a0 + (a1 - a0) * k / (n - 1.), v, out) for k in range(n)]; tl = p['r'] + p['lean'] * .012
    if p['pool'] > .05: w = p['pool']; f.form([(CX + 6 - 58 * w, GROUND + .6), (CX - 34 * w, GROUND - 3.4 * min(1, w)), (CX + 4, GROUND - 4.4 * min(1, w)), (CX + 40 * w, GROUND - 3 * min(1, w)), (CX + 6 + 58 * w, GROUND + .6)], RUM, 3, -.06)
    # two staves too long: they are its legs
    for (dx, dy), x, lo in ((p['f2'], 9, -.16), (p['f1'], -9, .06)):
        a, b = at((x, -14)), at((x + dx, -dy)); fl = min(1, abs(cr)) if cr > 0 else -.6; c, s = math.cos(p['r'] + dx * .02), math.sin(p['r'] + dx * .02); K = lambda u, v: (b[0] + u * c - v * s, min(GROUND + .7, b[1] + u * s + v * c)); f.form([(a[0] - 5.4 * cr, a[1] - 5.4 * sr), (a[0] + 5.4 * cr, a[1] + 5.4 * sr), K(4.6, -4), K(3.6, .4), K(-9, .4), K(-9.6, -3), K(-4.6, -4.6)], OAK, 3, lo, .3); f.form([K(-9.6, .5), K(-10.4, -3.4), K(-5.2, -4.8), K(-4.6, .5)], HOOP, 2, lo + .06)
    # the brim, seen a little from above: dark, and the rum inside
    f.flat(ring([B(a, TOP) for a in range(0, 360, 24)]), HOLE[0]); q = at((0, TOP + 1)); m = ring([B(a, TOP) for a in range(0, 360, 24)])
    f.glow(np.where(m & (Y > q[1] - .8 + p['slosh'] * .06 * (X - q[0])), .74 + .2 * np.sin((X - q[0]) * .5), 0), RUM)
    # the body: staves that swell, all of one piece
    out = arc(TOP, -90, 90) + [B(90, v) for v in range(-70, -12, 9)] + arc(LOW, 90, -90) + [B(-90, v) for v in range(-17, -78, -9)]; m = poly(out); A = [arc(v, -90, 90, 9) for v in np.linspace(TOP, LOW, 9)]
    v_ = relief(m, 13); f.part(m, OAK, v_ - .02 + .10 * (noise((X - px) * .5 * cr + (Y - py) * .5 * sr, ((Y - py) * cr - (X - px) * sr) * .09, 7) - .5) * 3)
    for k, a in enumerate((-72, -54, -34, -14, 7, 28, 48, 68)):
        L = [B(a, v) for v in np.linspace(TOP, LOW, 9)]; f.stroke(L, OAK[0], .55, m, 50); f.stroke([(x + 1, y) for x, y in L], OAK[4] if a < 20 else OAK[3], .35, m, 50)
        if p['seam'] > .05: f.glow(tube(L, (.9, .9), 50)[0] * m * p['seam'], RUM)
    for a, v0, v1 in ((-44, -66, -60), (18, -60, -50), (37, -31, -22), (58, -52, -44), (-62, -30, -22)): f.stroke([B(a, v0), B(a + 2, v1)], OAK[1], .6, m)
    for a, s in ((32, 1), (56, .9)): [f.stroke([B(a - 6 * s, -61 + 4 * k), B(a + 6 * s, -61 - 4 * k)], OAK[0], 1., m) for k in (-1, 1)]             # XX: somebody marked it as strong
    # hoops, one of them no longer his size
    def hoop(v, dx=0., dy=0., g=0., w=2.3, out=.7, lo=0.):
        L = [(x + dx, y + dy + g * (x - px)) for x, y in arc(v, -90, 90, 15, out)]; U = [(x + dx, y + dy + g * (x - px)) for x, y in arc(v - 2 * w, -90, 90, 15, out)]; h = poly(L + U[::-1]); u = np.clip((X - L[0][0]) / (L[-1][0] - L[0][0] + 1e-6), 0, 1); f.part(h, HOOP, .74 - .55 * u + .34 * np.exp(-((u - .24) / .08) ** 2) + lo)
        for k in (4, 9): z = ((L[k][0] + U[k][0]) / 2, (L[k][1] + U[k][1]) / 2); f.flat(np.hypot(X - z[0], Y - z[1]) < 1.1, HOOP[4] if k < 6 else HOOP[3])
    hoop(TOP + 7.4); hoop(LOW - .6)
    # its face. The blush first
    fl = lambda a, v, rx, ry: (lambda q: np.hypot((X - q[0]) / rx, (Y - q[1]) / ry) < 1)(B(a, v))
    for a, w in ((-58, 4.6), (16, 6.4)): g = fl(a, -40.5, w, 3.8) & m; f.flat(g & ((BAYER < .72) | fl(a, -40.5, w - 1.6, 2.4)), BLUSH[1]); f.flat(fl(a - 3, -42, 1.4, 1.) & m, BLUSH[2])
    for a, w, o, lk, sl in ((-44, 5.8, p['o1'], p['look'], .10), (4, 7.2, p['o2'], p['look2'], -.16)):
        q = B(a, -56); c, s = math.cos(tl), math.sin(tl); K = lambda *L: [(q[0] + x * c - y * s, q[1] + x * s + y * c) for x, y in L]; f.form(K((-w - 2, 0), (-w * .7, -6.8), (w * .1, -8), (w * .8, -6.4), (w + 2, .4), (w * .7, 6), (-w * .1, 7.2), (-w * .8, 5.6)), OAK, 2, .10); e = np.hypot(((X - q[0]) * c + (Y - q[1]) * s) / w, (-(X - q[0]) * s + (Y - q[1]) * c) / 5.8); z = e < 1; f.ink(z, EYE, .98 - .55 * e ** 3, .2)
        g = K((lk[0], lk[1] + .8))[0]; d = np.hypot(X - g[0], Y - g[1]); f.flat(z & (d < 2.7), RUM[1]); f.flat(z & (d < 1.7), HOLE[0]); f.flat(z & (np.hypot(X - g[0] + 1, Y - g[1] + 1.2) < .75), EYE[3]); f.stroke(K((w * .9, 1), (w * .5, 2.4)), BLUSH[1], .4, z)
        y0 = -6.4 + 12 * (1 - min(1.05, o)); lid = z & ((-(X - q[0]) * s + (Y - q[1]) * c) < y0 + sl * ((X - q[0]) * c + (Y - q[1]) * s)); f.ink(lid, OAK, np.where(lid, .52 + .3 * (e < .75), 0), .3); f.flat(lid & ~np.roll(lid, -1, 0), HOLE[0])
        f.form(K((-w - .6, -7.6 - 2.4 * o - 14 * sl * (1 if a < -20 else -.2)), (0, -10.4 - 2.6 * o), (w + .4, -8.4 - 2.4 * o), (w - 1, -6 - 2.4 * o), (0, -7.6 - 2.6 * o), (-w + .6, -5.2 - 2.4 * o - 14 * sl * (1 if a < -20 else -.2))), OAK, 2, -.22)
    j = p['jaw'] * 8; M = [B(-56, -29), B(-40, -31), B(-22, -31.4), B(-2, -32), B(15, -35.4), B(10, -29 + j * .5), B(-6, -25.6 + j), B(-26, -23.6 + j * 1.15), B(-46, -25 + j * .6)]; mo = ring(M); f.flat(mo, HOLE[0]); q = B(-20, -23 + j * 1.05); f.flat(mo & (np.hypot((X - q[0]) / 8, (Y - q[1]) / (3.2 + j * .3)) < 1), BLUSH[1]); f.stroke(M[:5] + [B(18, -37)], OAK[0], .8)
    for a, h in ((-38, 3.), (-16, 3.6), (4, 3.)): q = B(a, -31.2 - max(0, a) * .06); f.slab([(q[0] - 2., q[1] - .4), (q[0] + 2., q[1] - .4), (q[0] + 1.7, q[1] + h), (q[0] - 1.7, q[1] + h)], FOAM, .82, .3)
    f.stroke([B(19, -39.6), B(21.6, -36), B(19, -33)], OAK[0], .7)
    # the hoop that slides down to where its knees would be
    dx, dy, g = p['belt']; hoop(-15.6, dx, dy, g, 2.4, 2.6)
    # the tap: a big brass nose, and the drop that never falls in time
    a, b = B(-30, -44), B(-30, -44, 13); c, s = math.cos(p['r'] + p['lean'] * .008), math.sin(p['r'] + p['lean'] * .008); T = lambda *L: [(a[0] + (x * c - y * s), a[1] + (x * s + y * c)) for x, y in L]; f.orb(a[0], a[1], 5., 5.6, TAP, -.08); f.limb(T((0, 0), (-10, -.8), (-17.6, 0), (-20.4, 3.6), (-20.4, 9)), (3.4, 3.2, 3.4, 3., 2.6), TAP, .06, n=30); f.stroke(T((-23.6, 9.6), (-17.4, 9.6)), TAP[1], .9)
    f.limb(T((-13, -2), (-13, -6)), (1.7, 1.7), TAP, .02, n=12); f.form(T((-18.6, -7.4), (-16, -9.6), (-13, -8.6), (-10, -9.6), (-7.4, -7.4), (-10, -5.4), (-13, -6.2), (-16, -5.4)), TAP, 2, .16)
    if 0 <= p['drop'] <= 1: k = p['drop']; q = T((-20.4, 11.6))[0]; y = q[1] + (0 if k < .5 else (k - .5) ** 2 * 150); z = 1.2 + 1.1 * min(1, k * 2); f.glow(np.where((np.hypot(X - q[0], (Y - y) / 1.35) < z) & (Y < GROUND), 1 - .2 * np.hypot(X - q[0] + .6, Y - y), 0), RUM)
    # the cork: it chews it like a cigar
    if p['cork'] > .1: q = B(6, -30 + j * .3); K = lambda u, v: (q[0] + u * math.cos(tl + .5) - v * math.sin(tl + .5), q[1] + u * math.sin(tl + .5) + v * math.cos(tl + .5)); f.form([K(-2, -2.6), K(7, -3.6), K(7.6, 0), K(7, 3.6), K(-2, 2.6)], CORK, 3, .10, .4); n = ring([K(6.4, -3.4), K(8.4, -1.6), K(8.4, 1.6), K(6.4, 3.4), K(5.4, 0)]); f.ink(n, CORK, .9, 0); f.flat(np.hypot(X - K(6.6, 0)[0], Y - K(6.6, 0)[1]) < .8, CORK[1])
    # foam that comes over the brim, and the lid that floats on it like a hat
    hx_, hy_, ht = p['hat']; 
    for a, z, d in ((160, 3.4, -1), (205, 3.2, -1), (120, 3.2, 0), (240, 3.2, 0), (-78, 4.2, 0), (-52, 4.6, 1), (-24, 4., 1), (4, 4.6, 1), (32, 3.8, 1), (60, 4.2, 0), (84, 3.6, 0)): q = B(a, TOP); f.orb(q[0], q[1] - .6, z, z * .82, FOAM, .10, line=FOAM[1])
    for a, h in ((-52, 13), (3, 8), (-44, 6)): f.limb([B(a, TOP), B(a + 1, TOP + h * .6), B(a, TOP + h)], (2.4, 2., 1.8), FOAM, .14, n=14, line=FOAM[1])
    o = at((hx_, TOP + hy_)); c, s = math.cos(tl + ht), math.sin(tl + ht); K = lambda u, v: (o[0] + u * c - v * s, o[1] + u * s + v * c); E = lambda rx, ry, v: [K(rx * math.cos(k), v + ry * math.sin(k)) for k in np.linspace(0, tau, 20)[:-1]]
    m = ring(E(17, 4.6, 0)) | ring(E(17, 4.6, 2)) | poly([K(-17, 0), K(17, 0), K(17, 2), K(-17, 2)]); f.part(m, OAK, .34); t = ring(E(17, 4.4, -.6)); f.part(t, OAK, .80 + .16 * (noise((X - o[0]) * .1, (Y - o[1]) * .9, 4) - .5) - .012 * (X - o[0]), line=OAK[1]); [f.stroke([K(-15.6, y - .6), K(15.6, y - .6)], OAK[2], .45, t) for y in (-1.6, 1.4)]
    f.limb([K(-5, -1), K(-3.4, -5), K(3.4, -5), K(5, -1)], (1.4, 1.5, 1.4), HOOP, .10, n=20)
    for x, y, z in p['spit']: f.glow(np.where(np.hypot(X - CX - x, Y - GROUND - y) < z, 1.05 - .5 * np.hypot(X - CX - x + z * .3, Y - GROUND - y + z * .3) / z, 0), RUM)
    for x, y, a in p['fly']: q = (CX + x, min(GROUND - 3, GROUND + y)); K = lambda u, v: (q[0] + u * math.cos(a) - v * math.sin(a), q[1] + u * math.sin(a) + v * math.cos(a)); f.form([K(-5, -2.8), K(4, -3.6), K(4.6, 0), K(4, 3.6), K(-5, 2.8)], CORK, 3, .10, .4)
    f.p = p; return f
BLUSH = ramp('7a1a24', 'd8463e', 'ff9a80'); PALETTE = PALETTE + BLUSH
def ruin(p):                                                        # its hoops have given up: every stave falls to its own side, and the rum goes home
    f = Fig(); k = p['apart']; w = p['pool']; ox = CX + p['x']; f.p = p
    f.form([(ox - 62 * w, GROUND + .6), (ox - 40 * w, GROUND - 3.6 * min(1, w)), (ox, GROUND - 5 * min(1, w)), (ox + 40 * w, GROUND - 3.6 * min(1, w)), (ox + 62 * w, GROUND + .6)], RUM, 3, -.06)
    def band(y, rx, g, front):                                      # a loose hoop, half of it behind
        L = [(ox + rx * math.cos(q), min(GROUND - 1.6, GROUND - y + 4.4 * math.sin(q) + g * rx * math.cos(q))) for q in (np.linspace(0, math.pi, 16) if front else np.linspace(math.pi, tau, 16))]; f.limb(L, (2.3, 2.5, 2.3), HOOP, .05 if front else -.2, n=50)
    bands = ((max(0, 58 * (1 - 1.7 * k)), 24 + 10 * k, .16), (max(0, 16 * (1 - 3 * k)), 26 + 16 * k, -.05)); [band(*b, False) for b in bands]
    def stave(a, j):
        sa, ca = math.sin(math.radians(a)), math.cos(math.radians(a)); sg = 1 if sa > .01 or (abs(sa) <= .01 and j % 2) else -1; u = sg * (abs(sa) + (max(.62, abs(sa)) - abs(sa)) * min(1, k * 1.4)); th = min(1.50, k * (1.32 + .09 * (j * 5 % 4))); L = 62 - 3 * (j * 7 % 4); b = (ox + 20 * sa + 6 * k * sg, GROUND - 5 + 3.4 * ca); d = (u * math.sin(th) + .02 * sa, -math.cos(th) + .05 * ca * math.sin(th)); n = 11 * (1 - .55 * k) * u
        return lambda t, v=0.: (b[0] + d[0] * L * t + n * math.sin(math.pi * t) + v * d[1], min(GROUND - 1.4 - .5 * (j % 3), b[1] + d[1] * L * t - v * d[0]))
    order = sorted(range(12), key=lambda j: math.cos(math.radians(30 * j + 12))); S = {}
    for j in order:
        a = 30 * j + 12; s = S[j] = stave(a, j); z = 5.6 * max(.5, abs(math.cos(math.radians(a))) * (1 - k) + k * .72); T = np.linspace(0, 1, 7); m = poly([s(t, -z) for t in T] + [s(t, z) for t in T[::-1]]); inner = math.cos(math.radians(a)) < 0
        f.part(m, OAK, (.30 if inner else .56) + .12 * (j % 3) + .22 * (noise(X * .16, Y * .5 + j * 9, 7) - .5)); f.stroke([s(t, z * .2) for t in T], OAK[1], .5, m); f.stroke([s(t, -z * .75) for t in T], OAK[4], .45, m); [f.flat((np.hypot(X - s(t)[0], Y - s(t)[1]) < 1.1) & m, HOOP[2]) for t in (.12, .88)]
        if j in (11, 0) and p['o1'] > 0:                              # each eye went with its own stave
            q = s(.70); w_ = 5.4 if j == 11 else 6.4; o = p['o1'] if j == 11 else p['o2']; e = np.hypot((X - q[0]) / w_, (Y - q[1]) / 5.); f.part(np.hypot((X - q[0]) / (w_ + 1.4), (Y - q[1]) / 6.4) < 1, OAK, .6); f.ink(e < 1, EYE, .98 - .55 * e ** 3, .2); g = np.hypot(X - q[0] - 1, Y - q[1] - .8); f.flat((e < 1) & (g < 2.6), RUM[1]); f.flat((e < 1) & (g < 1.5), HOLE[0]); l = (e < 1) & (Y < q[1] - 5 + 10.4 * (1 - o)); f.ink(l, OAK, np.where(l, .6, 0), 0); f.flat(l & ~np.roll(l, -1, 0), HOLE[0])
        if j == 11: q = s(.42 - .30 * k); f.orb(q[0], q[1], 4.6, 4.6, TAP, 0.); f.limb([q, (q[0] - 8, q[1] - .4), (q[0] - 14, q[1] + 1.4), (q[0] - 15, min(GROUND - 2, q[1] + 7))], (3.2, 3., 3., 2.4), TAP, .06, n=24)
    [band(*b, True) for b in bands]
    y, g = p['hat'][1], p['hat'][2]; o = (ox + p['hat'][0], GROUND + y); c, s = math.cos(g), math.sin(g); K = lambda u, v: (o[0] + u * c - v * s, o[1] + u * s + v * c); E = lambda v: ring([K(17 * math.cos(q), v + 4.4 * math.sin(q)) for q in np.linspace(0, tau, 20)[:-1]]); f.part(E(0) | E(2.2), OAK, .34); f.part(E(-.6), OAK, .82, line=OAK[1]); [f.stroke([K(-15.6, v), K(15.6, v)], OAK[2], .45, E(-.6)) for v in (-2.2, .8)]; f.limb([K(-5, -1), K(-3.4, -5), K(3.4, -5), K(5, -1)], (1.4, 1.5, 1.4), HOOP, .10, n=20)
    for x, y, z in p['spit']: f.glow(np.where(np.hypot(X - CX - x, Y - GROUND - y) < z, 1.05 - .5 * np.hypot(X - CX - x + z * .3, Y - GROUND - y + z * .3) / z, 0), RUM)
    for x, y, a in p['fly']: f.orb(CX + x, min(GROUND - 3, GROUND + y), 4.4, 3.4, CORK, .1)
    low = Y > GROUND + 1; f.solid &= ~low; f.lit &= ~low; return f
def idle(i):
    t, b, l, l2, l3 = sway(i); st = lambda k: max(0, math.sin(tau * (t + k))) * 3.4; hic = {15: .4, 16: 1., 17: .55, 18: -.35}.get(i, 0)          # it cannot stand still, and now and then it hiccups
    return figure(lean=6.5 * l + 1.5 * hic, x=1.6 * l2, sq=1 + .05 * hic, wide=1 - .03 * hic, f1=(-1.6 * l2, st(0)), f2=(-1.6 * l2, st(.5)), hat=(-2 + 1.6 * l2, -5 - 9 * max(0, hic), -.16 - .10 * l3 + .16 * hic), belt=(.6 * l3, 1.2 * l2 - 2 * hic, .10 + .05 * l3), slosh=l3, o1={6: .3, 7: .02, 8: .35}.get(i, .62) + .4 * max(0, hic), o2={5: .2, 6: .02, 7: .02, 8: .1}.get(i, .40) + .55 * max(0, hic), look=(-1.2 + .8 * l2, .6), look2=(.8 - .8 * l2, 1.), jaw=.25 + .1 * b + .3 * max(0, hic), drop=(t + .30) % 1)
def gush(k, x, y, s=1, n=7): return tuple((x + s * (5 + 9 * j) * k * (1 + .1 * (j % 3)), min(-2, y - (34 + 5 * (j * 3 % 5)) * k + 44 * k * k), 1.4 + 1.3 * (j * 2 % 3)) for j in range(n))
AT = steps(BASE, None, dict(lean=11, x=3, sq=.98, f1=(-1, 4), hat=(0, -5, -.02), belt=(1, 1, .16), o1=.8, o2=.7, drop=-1., slosh=1), dict(lean=20, x=8, f1=(-5, 11), f2=(-1, 0), hat=(2, -7, .16), belt=(2, 2, .22), o1=1., o2=.95, jaw=.5, look=(1.4, 0), look2=(1.6, 0), slosh=2), dict(lean=-7, x=-9, y=3, r=-.44, f1=(-3, 2), f2=(5, 9), hat=(4, -13, .34), belt=(-2, -2, -.1), o1=1.1, o2=1.1, jaw=1., look=(-1.6, .8), look2=(-1.4, .8), slosh=-2),
    dict(lean=6, x=-38, y=13, r=-2.75, sq=1.03, wide=.97, f1=(-5, 6), f2=(5, -2), hat=(-3, -7, -.3), belt=(0, -5, 0), jaw=.9, spit=gush(.45, -46, -28, -1)), dict(lean=-9, x=-66, y=-9, r=-4.95, sq=.93, wide=1.05, f1=(-3, -7), f2=(3, -6), hat=(3, -9, .4), belt=(0, 6, 0), jaw=.7, o1=.25, o2=.15, spit=gush(.35, -40, -24, 1)), dict(lean=-3, y=-6, r=-5.35, sq=.98, wide=1.02, f1=(-5, 2), f2=(2, -2), hat=(5, -12, .5), belt=(0, 1, 0), o1=.8, o2=.5, spit=gush(.75, -40, -24, 1)),
    dict(lean=-9, x=-46, y=0, r=.24, sq=.97, wide=1.02, f1=(-3, 0), f2=(3, 7), hat=(1, -4, -.3), belt=(-1, 2, .2), o1=.45, o2=.9, jaw=.4, look=(1.4, -.6), look2=(-1.4, 1), spit=gush(1.1, -40, -24, 1)), dict(lean=13, x=-26, r=0., sq=1., wide=1., f1=(3, 8), f2=(-2, 0), hat=(-1, -5, .05), belt=(1, 1, .14), look=(-1, 1.4), look2=(1.4, -.4), o2=.6, spit=()), dict(lean=-6, x=-8, f1=(0, 0), f2=(1, 5), hat=(-3, -5, -.26), belt=(0, 0, .06), o1=.6, o2=.4, jaw=.25, look=(-1.2, .6), look2=(.8, 1)))
def attack(i):
    f = idle(0) if i == 0 else figure(**AT[i])
    if i == 4: sweep(f, CX - 38, GROUND - 56, 58, 6.1, 3.3, 12, .8, STEELARC)
    if i == 5: f.glow(blast(CX - 116, GROUND - 26, 14, 1.1, 4), RUM); dust(f, CX - 62, GROUND - 1, 10, 42, 1.2, 3)
    if i == 6: dust(f, CX - 62, GROUND - 2, 10, 50, .8, 3); sparks(f, [(CX - 116 + math.cos(k * .8) * (16 + 5 * (k % 3)), GROUND - 28 + math.sin(k * .8) * 17, 1.) for k in range(8)], RUM)
    return f
CT = steps(BASE, None, dict(lean=-9, x=-3, f2=(1, 5), hat=(-3, -5, -.3), o1=.8, o2=.7, slosh=-1, drop=-1.), dict(lean=8, x=4, f1=(1, 6), f2=(2, 0), hat=(0, -6, 0), slosh=1, jaw=.5), dict(lean=22, x=12, r=.10, f1=(-7, 15), f2=(-3, 0), hat=(4, -8, .24), belt=(2, 2, .24), o1=1.05, o2=1., jaw=.8, seam=.35, slosh=2), dict(lean=29, x=17, r=.16, sq=.97, f1=(-9, 21), f2=(-6, 0), hat=(7, -13, .42), belt=(3, 3, .3), seam=.7, spit=gush(.5, 34, -78, 1, 5)), dict(lean=16, x=13, r=.04, sq=.93, wide=1.05, f1=(-3, 3), f2=(3, 0), hat=(5, -16, .2), belt=(1, 3, .1), seam=1., o1=.5, o2=.3, spit=gush(.8, 34, -78, 1, 5)), dict(lean=-14, x=0, r=-.04, sq=1.02, wide=1., f1=(-2, 0), f2=(6, 12), hat=(-3, -8, -.24), belt=(-2, -1, -.1), seam=.95, o1=.9, o2=.9, jaw=.9, spit=gush(1.1, 34, -78, 1, 5)), dict(lean=-23, x=-9, r=-.10, sq=1., f1=(3, 0), f2=(8, 18), hat=(-6, -7, -.42), belt=(-2, 1, -.16), seam=.75, spit=()), dict(lean=-6, x=-6, r=0., sq=.95, wide=1.04, f1=(0, 0), f2=(2, 3), hat=(-3, -4, -.2), belt=(0, 2, .1), seam=.5, o1=.5, o2=.3, jaw=.4), dict(lean=10, x=1, sq=1.01, wide=1., f1=(0, 4), f2=(0, 0), hat=(0, -6, -.05), seam=.25, o1=.7, o2=.6), dict(lean=-4, x=0, sq=1., f1=(0, 0), f2=(0, 2), hat=(-2, -5, -.2), belt=(0, 0, .1), seam=0., o1=.62, o2=.42, jaw=.25), None)
def cast(i):
    if i in (0, 11): return idle(0)
    f = figure(**CT[i])
    if 4 <= i <= 8:                                                # what goes round its head
        q = CX + f.p['x'] + f.p['lean'] * 1.1; h = GROUND - 92
        for n in range(6): a = n * tau / 6 + (i - 4) * .75; x, y = q + 34 * math.cos(a), h + 9 * math.sin(a); z = 3.1 - .5 * (n % 3); d = np.hypot(X - x, Y - y); f.glow(np.where(np.abs(d - z) < .7, .60, 0) * ((~f.solid) | (math.sin(a) > 0)), RUM); f.glow((np.hypot(X - x + 1, Y - y + 1) < .8) * .95 * ((~f.solid) | (math.sin(a) > 0)), RUM)
    return f
HT = steps(BASE, dict(x=6, r=.14, lean=14, sq=.97, f1=(-5, 9), hat=(5, -15, .4), o1=.15, o2=1.1, jaw=1., cork=0., fly=((-42, -46, .6),), belt=(2, -3, .2), drop=-1.), dict(x=11, r=.22, lean=18, f1=(-8, 14), hat=(8, -21, .7), fly=((-56, -52, 1.6),), o1=.05), dict(x=11, r=.04, lean=4, sq=.94, wide=1.04, f1=(0, 0), f2=(3, 3), hat=(3, -5, .1), o1=.5, o2=.8, jaw=.5, fly=((-68, -40, 2.8),), belt=(0, 3, -.1)), dict(x=7, r=0., lean=-10, sq=.98, wide=1.01, f1=(0, 5), f2=(0, 0), hat=(-2, -6, -.3), o1=.7, o2=.5, look=(1, 0), look2=(-1, 1), fly=((-76, -14, 4.),)), dict(x=3, lean=7, sq=1., wide=1., f1=(0, 0), f2=(0, 4), hat=(-1, -5, 0), cork=.0, jaw=.3, fly=((-80, -3, 4.7),)), dict(x=1, lean=-2, f2=(0, 0), hat=(-2, -5, -.2), cork=1., jaw=.25, o1=.62, o2=.4, look=(-1.2, .6), look2=(.8, 1), fly=()), None)
def hurt(i): return idle(0) if i == 6 else figure(**HT[i])
DT = steps(BASE, dict(HT[0]), dict(HT[1]), dict(x=9, r=.03, lean=-12, sq=1., f1=(0, 0), f2=(3, 6), hat=(-3, -9, -.4), o1=1., o2=1., jaw=.6, seam=.4, belt=(-1, 7, .1), fly=((-70, -30, 2.8),), pool=.2), dict(x=8, r=0., lean=13, sq=1.03, wide=1.05, f1=(0, 5), f2=(0, 0), hat=(3, -11, .2), seam=.8, belt=(1, 13, .06), look=(0, 2), look2=(0, 2), fly=((-78, -4, 4.4),), pool=.35), dict(x=7, lean=0, sq=.95, wide=1.17, f1=(-2, 0), hat=(0, -17, -.1), seam=1.1, o1=1.15, o2=1.15, jaw=1.1, look=(-.6, 0), look2=(.6, 0), belt=(0, 14, 0), pool=.5), dict(apart=.14, hat=(-2, -104, -.25), pool=.72, spit=gush(.4, 8, -40, 1, 6) + gush(.4, 4, -44, -1, 6)), dict(apart=.44, hat=(-3, -86, .3), pool=.9, spit=gush(.75, 8, -40, 1, 6) + gush(.75, 4, -44, -1, 6), o1=.9, o2=.8), dict(apart=.76, hat=(-2, -44, -.22), pool=1.05, spit=gush(1.05, 8, -40, 1, 6) + gush(1.05, 4, -44, -1, 6), o1=.7, o2=.6), dict(apart=1., hat=(-1, -14, .16), pool=1.15, spit=(), o1=.5, o2=.35), dict(apart=.95, hat=(-1, -19, .02), pool=1.2, o1=.35, o2=.2), dict(apart=1., hat=(-1, -13, .12), o1=.15, o2=.08), dict(o1=.03, o2=.03))
def death(i):
    f = figure(**DT[min(i, len(DT) - 1)])
    if i == 5: f.glow(blast(CX + 7, GROUND - 42, 30, .9, 4) * (~f.solid), RUM)
    if 9 <= i <= 14: k = i - 9; d = np.hypot(X - CX - 8 - 2 * math.sin(k), Y - GROUND + 26 + 8 * k); f.glow(np.where(np.abs(d - 3.6) < .7, .6, 0) + np.where(np.hypot(X - CX - 7 - 2 * math.sin(k), Y - GROUND + 27.4 + 8 * k) < .8, .9, 0), RUM)          # hic
    f.gone = {11: .10, 12: .27, 13: .47, 14: .68, 15: .90, 16: 9}.get(i, 0); return f
CLIPS = dict(idle=(idle, 24), attack=(attack, 10), cast=(cast, 12), hurt=(hurt, 7), death=(death, 17)); STRIKES = dict(attack=[5]); VOICE, LIGHT, BITS = 'bellows', RUM, OAK
