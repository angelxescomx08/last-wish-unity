"""Libélula de Vidrio: blown in one breath, wings cut by hand. There is a plaster where somebody once told her she was pretty."""
import kit; CANVAS = (340, 188, 200, 160); kit.canvas(*CANVAS)
from kit import *
AQUA = ramp('0e2a4a', '1e6488', '3cb0c8', '92e4e4', 'e2fffa'); ROSE = ramp('4a1a4c', '9c3c80', 'e67cac', 'ffbcd2', 'fff0f4'); LILAC = ramp('241c58', '54489c', '9086da', 'ccc2f8', 'f6f2ff'); CLEAR = ramp('28406a', '6c92b8', 'aed2e2', 'e4f8fa', 'ffffff'); SILVER = ramp('2a3048', '7c88a4', 'd4dce8', 'ffffff'); PLASTER = ramp('6a4438', 'c8906c', 'f2c8a0', 'ffe8cc'); EYE = ramp('3c1270', 'b440de', 'ff9ef0', 'fff6ff')
PALETTE = AQUA + ROSE + LILAC + CLEAR + SILVER + PLASTER
#  x, y, r: where the thorax floats and how she is turned; wa: angle of each wing (far front, far back, near front, near back), wl: how much of each is seen; tail: the line of beads; head: how it moves and turns; crack: how broken; ghost: 1 only the edges of her are seen
BASE = dict(x=0., y=6., r=0., head=(0., 0., 0.), eyes=1., wa=(-1.98, -1.06, 2.22, .74), wl=(1., 1., 1., 1.), tail=((9., -56.), (22., -55.), (36., -60.), (46., -72.), (45., -86.)), leg=0., jaw=.1, crack=.3, ghost=0., gleam=-1., bits=())
def figure(**kw):
    p = dict(BASE); p.update(kw); f = Fig(); B = about((0, -54), p['r'], (p['x'], 3 - p['y'])); at = lambda q: (CX + B(q)[0], min(GROUND + .3, GROUND + B(q)[1])) + tuple(q[2:]); P = lambda *L: [at(q) for q in L]; cr = p['crack']
    def wing(root, a, k, L_, W_, lo, tint, near):                  # a frame of silver and panes of three colours, each cut at its own angle
        c, s = math.cos(a + p['r']), math.sin(a + p['r']); o = at(root); side = 1 if near else -1; Q = lambda u, v: (o[0] + u * L_ * k * c - v * side * W_ * s * -1 * -1, o[1] + u * L_ * k * s + v * side * W_ * c)
        top = lambda u: float(np.interp(u, (0, .12, .35, .62, .86, 1), (-.08, -.20, -.36, -.46, -.40, -.06))); bot = lambda u: float(np.interp(u, (0, .12, .35, .62, .86, 1), (.08, .30, .56, .60, .40, .06)))
        U = (0, .12, .35, .62, .86, 1); E_ = [Q(u, top(u)) for u in U] + [Q(1.03, 0)] + [Q(u, bot(u)) for u in U[::-1]]; m = f.form(E_, AQUA, 3, -.46 + lo, line=LILAC[0])
        cols = (.05, .21, .38, .55, .72, .87, .99)
        for i, (u0, u1) in enumerate(zip(cols, cols[1:])):
            z0, z1 = .34 + .22 * (i % 2), .34 + .22 * ((i + 1) % 2)
            for j, (g0, g1, h0, h1) in enumerate(((0, z0, 0, z1), (z0, 1, z1, 1))):
                V = lambda u, g: Q(u, top(u) + (bot(u) - top(u)) * g); pts = [V(u0, g0), V(u1, h0), V(u1, h1), V(u0, g1)]; cx = sum(q[0] for q in pts) / 4; cy = sum(q[1] for q in pts) / 4; b = poly([(cx + (q[0] - cx) * .86, cy + (q[1] - cy) * .82) for q in pts]); n_ = (i * 5 + j * 3 + tint * 2) % 7; r = ROSE if n_ == 3 and i > 1 else LILAC if n_ in (1, 5) else CLEAR if i > 3 and n_ % 2 == 0 else AQUA
                f.ink(b, r, .40 + .055 * i + lo * 1.4 + .09 * (n_ % 3 - 1) - .022 * ((X - cx) * .8 + (Y - cy) * 1.2), .4)
        f.stroke([Q(u, top(u) + .03) for u in U], SILVER[2] if near else SILVER[1], .8, m); q = Q(.84, -.34); f.flat((np.hypot(X - q[0], Y - q[1]) < 2.) & m, ROSE[1])
        for u, v in ((.44, -.1), (.72, .22), (.26, .12)): q = Q(u, v); f.stroke([(q[0] - 2.4, q[1] + 2.4), (q[0] + 1.6, q[1] - 1.6)], CLEAR[4], .6, m)
        if cr > .1 and tint in (2, 1): f.stroke([Q(1., -.02), Q(.86, .12), Q(.80, -.08), Q(.80 - .5 * cr, .10), Q(.74 - .6 * cr, -.06)], SILVER[3], .6, m); f.stroke([Q(.80, -.08), Q(.72, -.3), Q(.66, -.34)], SILVER[3], .5, m)
        return Q
    # beads: every one with its own swirl inside, threaded on silver, and a pair of splinters at the end
    TL = [at(q) for q in p['tail']]
    def beads():
        n = 8; e, e0 = TL[-1], curve(TL, .94); a = math.atan2(e[1] - e0[1], e[0] - e0[0])
        for u in (-.42, .42): f.form([(e[0] - 2 * math.cos(a), e[1] - 2 * math.sin(a)), (e[0] + 6 * math.cos(a + u * 1.6), e[1] + 6 * math.sin(a + u * 1.6)), (e[0] + 15 * math.cos(a + u), e[1] + 15 * math.sin(a + u), 1), (e[0] + 5 * math.cos(a + u * .3), e[1] + 5 * math.sin(a + u * .3))], CLEAR, 2, .1, line=LILAC[0])
        for k in range(n - 1, -1, -1):
            u = (k + .5) / n; q, q2 = curve(TL, u), curve(TL, min(1, u + .03)); d = math.atan2(q2[1] - q[1], q2[0] - q[0]) if u < .97 else a; z = 6. - .42 * k; r = (AQUA, ROSE, CLEAR, LILAC)[k % 4]
            f.orb(q[0], q[1], z * 1.12, z, r, -.04, rot=d, line=LILAC[0]); m = ball(q[0], q[1], z * 1.12, z, d)[0]
            f.stroke([(q[0] - z * .8 * math.cos(d) + z * .5 * math.sin(d), q[1] - z * .8 * math.sin(d) - z * .5 * math.cos(d)), (q[0], q[1] + 1), (q[0] + z * .8 * math.cos(d) - z * .5 * math.sin(d), q[1] + z * .8 * math.sin(d) + z * .5 * math.cos(d))], r[3], .8, m); f.flat((np.hypot(X - q[0] + z * .38, Y - q[1] + z * .45) < 1.15) & m, CLEAR[4])
            j = curve(TL, k / n) if k else TL[0]; f.stroke([(j[0] - z * .5 * math.sin(d), j[1] + z * .5 * math.cos(d)), (j[0] + z * .5 * math.sin(d), j[1] - z * .5 * math.cos(d))], SILVER[2], .8)
    a, l = p['wa'], p['wl']; wing((-1, -60), a[0], l[0], 48, 17, -.10, 3, False); wing((7, -60), a[1], l[1], 47, 19, -.08, 1, False)
    beads()
    wing((-2, -50), a[2], l[2], 44, 16, .06, 0, True); Q = wing((5, -51), a[3], l[3], 47, 19, .04, 2, True); q0, q1 = Q(.52, .1), Q(.62, .1); an = math.atan2(q1[1] - q0[1], q1[0] - q0[0]); K = lambda *L: [(q0[0] + u * math.cos(an) - v * math.sin(an), q0[1] + u * math.sin(an) + v * math.cos(an)) for u, v in L]
    f.form(K((-6, -2), (6, -2), (6.6, 0), (6, 2), (-6, 2), (-6.6, 0)), PLASTER, 2, .16); f.form(K((-2, -6), (2, -6), (2.2, 0), (2, 6), (-2, 6), (-2.2, 0)), PLASTER, 2, .22); q = K((0, 0))[0]; f.flat((np.abs(X - q[0]) < .7) & (np.abs(Y - q[1]) < .7), PLASTER[1])
    # legs like pins, folded as if she carried a basket
    lg = p['leg']
    for k, (x, y) in enumerate(((-12, -47), (-6, -45), (0, -45))): f.limb(P((x, y), (x - 8 - 1.5 * k - 3 * lg, y + 7 + 2 * k + 3 * lg), (x - 11 + 2 * k - 9 * lg, y + 13 + 2 * k + 9 * lg)), (1.6, 1.2, .6), SILVER, -.12 + .05 * k, n=22)
    # thorax: the big drop, where the breath stayed
    m = f.form(P((-13, -57), (-7, -66), (4, -67), (13, -60), (13, -51), (6, -44), (-5, -42), (-13, -48)), AQUA, 9, .02, line=LILAC[0])
    for L, r, w_ in ((((-11, -52), (-4, -61), (5, -60), (8, -53), (2, -48), (-3, -51), (0, -55)), ROSE, 1.3), (((-8, -46), (2, -44.6), (11, -52)), LILAC, 1.2)): f.stroke(P(*L), r[2], w_, m); f.stroke([(x - .3, y - 1.) for x, y in P(*L)], r[3], .5, m)
    q = at((-6, -60))[:2]; f.flat(m & (np.hypot((X - q[0]) / 3.4, (Y - q[1]) / 1.9) < 1), CLEAR[4]); q = at((7, -48)); f.flat(m & (np.hypot((X - q[0]) / 2.6, (Y - q[1]) / 1.) < 1), AQUA[3])
    if cr > .1: f.stroke(P((9, -66), (5, -60), (8, -56), (4, -52), (6 - 8 * cr, -46)), CLEAR[4], .7, m); f.stroke(P((5, -60), (1, -58), (-3 - 12 * cr, -60 + 8 * cr)), CLEAR[4], .6, m)
    # head: two marbles with a chin
    hd = about((-13, -54), p['head'][2], p['head'][:2], 1.16); H_ = lambda *L: P(*[hd(q) for q in L]); j = p['jaw'] * 5
    f.limb(P((-11, -54), hd((-16, -54))), (5, 4.6), SILVER, -.1, n=8)
    f.form(H_((-25, -50), (-31, -46), (-32, -42 + j * .5), (-27, -40 + j), (-20, -42 + j * .6), (-18, -48)), ROSE, 4, .02, line=LILAC[0]); f.flat(ring(H_((-31.4, -44.6), (-26, -43.6), (-21, -45), (-22, -43.4 + j), (-28, -42.4 + j))), ROSE[0]) if j > .8 else f.stroke(H_((-31.4, -44.4), (-27, -42.6), (-22, -44.4), (-20.6, -46.4)), ROSE[0], .8)
    if j > .8: f.teeth(H_((-31, -45))[0], H_((-22, -45))[0], 4, 2.2, CLEAR, .95)
    f.form(H_((-30, -56), (-31, -50), (-26, -47), (-20, -49), (-20, -56)), CLEAR, 3, -.05, line=LILAC[0])
    o = p['eyes']
    for x, y, r_, lo in ((-28.8, -58, 7.2, -.24), (-19.2, -58.6, 9.8, -.12)):
        q = H_((x, y))[0]; m = f.orb(q[0], q[1], r_, r_ * 1.04, LILAC, lo, line=LILAC[0])[0]; hx_ = (np.floor((X + (np.floor(Y / 3) % 2) * 1.5) / 3) + np.floor(Y / 3)) % 2
        if o > .12: g = m & (np.hypot(X - q[0] - .3, (Y - q[1] - .8)) < r_ - 2.) & (Y - q[1] > -r_ * o * .82 + .3 * (X - q[0]) * (1 - o)); f.glow(np.where(g, (.56 - .40 * np.hypot(X - q[0] + r_ * .3, Y - q[1] - r_ * .1) / r_ - .07 * hx_), 0), EYE)
        else: f.stroke([(q[0] - r_ + 1, q[1] + 1), (q[0], q[1] + 3), (q[0] + r_ - 1, q[1] + 1)], LILAC[0], .8)
        g = np.hypot(X - q[0] + r_ * .42, Y - q[1] + r_ * .45) < r_ * .22; f.flat(g & m, CLEAR[4])
    for k in range(3): z = H_((-15.4 + 1.9 * k, -66.8 + 2.3 * k), (-12.6 + 3.2 * k, -72 + 3. * k)); f.slab([(z[0][0] - 1.2, z[0][1] + .4), (z[0][0] + 1.2, z[0][1] + 1), (z[1][0], z[1][1])], SILVER, .75 - .2 * k)          # lashes
    for a_, b, c in (((-24, -65), (-29, -71), (-35, -71)), ((-20, -67), (-22, -75), (-28, -78))): L = H_(a_, b, c); f.limb(L, (1., .8, .7), SILVER, .1, n=18); f.orb(L[-1][0], L[-1][1], 1.7, 1.6, ROSE, .2)
    if p['gleam'] >= 0: g = (X - CX - p['x']) * .75 + (Y - GROUND + 54) * .66; z = -62 + 124 * p['gleam']; m = f.solid & ~f.lit; f.flat(m & (np.abs(g - z) < 1.3), CLEAR[4]); f.flat(m & (np.abs(g - z + 5) < .7), CLEAR[3])
    if p['ghost'] > .5:                                            # seen against the light she is only an edge
        s = f.solid.copy(); lum = f.rgb.sum(-1) / 765.; e = s & ~(np.roll(s, 1, 0) & np.roll(s, -1, 0) & np.roll(s, 1, 1) & np.roll(s, -1, 1)); f.solid[:] = False; f.lit[:] = False; f.glow(np.where(e, .62, np.where(s & (lum > .93), .85, np.where(s & (BAYER < .14), .3, 0))), CLEAR)
    for x, y, r, k in p['bits']: x, y = CX + x, min(GROUND - 1.4, GROUND + y); f.slab([(x + r * math.cos(k + q), y + r * math.sin(k + q) * (1 if y < GROUND - 2 else .5)) for q in (0, 1.9, 3.6)], (AQUA, ROSE, CLEAR)[int(abs(x) + r * 7) % 3], .75)
    f.p = p; return f
def idle(i):
    t, b, l, l2, l3 = sway(i); z = .13 * math.sin(tau * i / 4 + .4); z2 = .13 * math.sin(tau * i / 4 + 2.4); lk = {13: .4, 14: .8, 15: 1., 16: 1., 17: 1., 18: .8, 19: .4}.get(i, 0)          # the front wings go down when the back ones go up; and now and then she turns so that the light finds her
    return figure(y=6 + 2.2 * b, x=.6 * l2, r=.025 * l2 + .05 * lk, head=(-.5 * lk, -.4 * l - .8 * lk, .04 * l2 + .10 * lk), wa=(-1.98 + z, -1.06 + z2, 2.22 - z * .8, .74 - z2 * .8), tail=((9, -56), (22, -55 + .6 * l), (36, -60 + 1.4 * l2), (46 + 1.2 * l3, -72 + 1.4 * l3), (45 + 2.6 * l3, -86 + .8 * l3)), leg=.12 * l3, eyes={6: .5, 7: .08, 8: .5, 9: .1, 10: .6}.get(i, 1. - .3 * lk), gleam=(i - 12) / 7 if 13 <= i <= 18 else -1.)
SWEPT = dict(wa=(-.62, -.34, .62, .30), tail=((9., -56.), (24., -56.), (40., -58.), (55., -60.), (70., -58.)))
AT = steps(BASE, None, dict(x=4, y=8, r=.10, head=(1, 0, .05), wa=(-1.7, -.9, 2.45, .55), eyes=.7, tail=((9, -56), (22, -53), (36, -55), (48, -64), (52, -77)), jaw=.1), dict(x=11, y=13, r=.22, head=(2, 0, .05), wa=(-1.35, -.7, 2.0, .45), eyes=1., tail=((9, -56), (21, -50), (33, -46), (46, -48), (56, -57)), leg=-.3, jaw=.4), dict(SWEPT, x=17, y=17, r=.20, head=(2, 0, -.05), ghost=1), dict(SWEPT, x=-24, y=12, r=-.08, head=(-2, 1, -.1), ghost=1),
    dict(x=-54, y=10, r=-.34, head=(-2, 2, .12), wa=(-2.42, -.72, 2.95, 1.05), wl=(1.08, 1, 1.05, 1), ghost=0, eyes=1.15, jaw=.9, tail=((9, -56), (24, -57), (39, -61), (53, -68), (66, -78)), leg=.8), dict(x=-56, y=8, r=-.40, wa=(-2.75, -.60, 3.2, .85), jaw=.6, tail=((9, -56), (24, -55), (39, -55), (54, -58), (67, -65))), dict(x=-38, y=18, r=.06, head=(0, 0, .05), wa=(-1.6, -.8, 2.0, .60), wl=(1, 1, 1, 1), jaw=.2, eyes=.8, leg=.1, tail=((9, -56), (22, -60), (35, -67), (45, -78), (46, -92))), dict(x=-17, y=14, r=.08, head=(0, 0, 0.), wa=(-2.1, -1.1, 2.3, .8), tail=((9, -56), (22, -57), (36, -64), (46, -76), (44, -90))), dict(x=-4, y=8, r=.02, wa=(-1.9, -1.0, 2.2, .72), leg=0., jaw=.1, eyes=.9, tail=((9, -56), (22, -55.6), (36, -61), (46.6, -73), (45, -87))))
def attack(i):
    f = idle(0) if i == 0 else figure(**AT[i])
    if i == 3: sparks(f, [(CX - 14, GROUND - 78, 1.4), (CX + 30, GROUND - 92, 1.2), (CX + 60, GROUND - 74, .9)], CLEAR)
    if i == 4: [f.glow(tube([(CX - 10 + 13 * k, GROUND - 96 + 17 * k), (CX + 34 + 13 * k, GROUND - 99 + 17 * k)], (1., .2), 24)[0] * .5 * (~f.lit), CLEAR) for k in range(5)]
    if i == 5:
        for k, r_ in enumerate((CLEAR, AQUA, ROSE)): sweep(f, CX - 78 + 5 * k, GROUND - 58, 60 - 4 * k, 4.75, 2.05, 7.5 - 1.6 * k, 1. - .1 * k, r_, 1.0)
        f.glow(blast(CX - 131, GROUND - 58, 11, 1., 3) * (~f.solid), CLEAR); sparks(f, [(CX - 132 + 22 * math.cos(k * 1.05 + 2.4), GROUND - 58 + 26 * math.sin(k * 1.05 + 2.4), 1.3) for k in range(6)], CLEAR)
    if i == 6: [sweep(f, CX - 80 + 6 * k, GROUND - 56, 60 - 5 * k, 3.7, 1.8, 4., .6, (AQUA, ROSE)[k]) for k in range(2)]
    return f
CT = steps(BASE, None, dict(y=9, head=(0, 0, .1), eyes=.6, wa=(-1.75, -1.25, 1.95, 1.0), leg=.2), dict(y=14, head=(1, 0, .22), eyes=.12, wa=(-1.62, -1.42, 1.75, 1.35), wl=(1., 1., .9, .9), gleam=.2), dict(y=18, head=(1, 0, .25), gleam=.55, wa=(-1.6, -1.5, 1.7, 1.45)), dict(y=20, head=(0, 0, 0.), eyes=1.1, wa=(-2.2, -.9, 2.45, .55), wl=(1.05, 1.05, 1., 1.), gleam=.9, jaw=.4), dict(wa=(-2.0, -1.05, 2.25, .75), gleam=-1., y=20), dict(wa=(-2.15, -.95, 2.35, .65)), dict(wa=(-2.0, -1.05, 2.25, .75)), dict(wa=(-2.1, -1., 2.3, .7), jaw=.2), dict(y=14, wa=(-1.9, -1.1, 2.15, .8), wl=(1, 1, 1, 1), jaw=.1, eyes=.8), dict(y=9, wa=(-2.0, -1.04, 2.24, .72), eyes=1.), None)
def cast(i):
    if i in (0, 11): return idle(0)
    k = {4: .55, 5: 1., 6: 1., 7: 1., 8: .55}.get(i, 0); a0 = .55 + .42 * (i - 4); p = dict(CT[i])
    if k: p['x'], p['y'] = 50 * k * math.cos(a0), 20 + 17 * k * math.sin(a0)
    f = figure(**p)
    if k:                                                          # six of her in the cut of the glass: five are only light
        s = f.solid | f.lit; lum = np.where(f.lit, f.light.sum(-1), f.rgb.sum(-1)) / 765.; e = s & ~(np.roll(s, 1, 0) & np.roll(s, -1, 0) & np.roll(s, 1, 1) & np.roll(s, -1, 1)); busy = grow(grow(s)); lit = f.lit.copy()
        for j in (1, 5, 2, 4, 3):
            a = a0 + tau * j / 6; dx, dy = int(round(50 * k * (math.cos(a) - math.cos(a0)))), int(round(-17 * k * (math.sin(a) - math.sin(a0)))); sh = lambda m: np.roll(np.roll(m, dx, 1), dy, 0); m, ed = sh(s) & ~busy & (Y < GROUND + .5), sh(e); hot = np.where(m & (CHECK | ed), .16 + .62 * sh(lum) + .12 * ed, 0); f.glow(hot, (AQUA, LILAC, ROSE)[j % 3]); busy |= grow(m)
    if i in (3, 9): sparks(f, [(CX + 40 * math.cos(j * 1.3 + i), GROUND - 74 + 36 * math.sin(j * 1.3 + i), 1.4 if j % 2 else .9) for j in range(6)], CLEAR)
    return f
HT = steps(BASE, dict(x=9, y=9, r=.32, head=(3, -1, .25), eyes=.15, jaw=1., crack=.9, wa=(-1.5, -.7, 2.7, .3), tail=((9, -56), (20, -48), (32, -42), (46, -40), (58, -46)), leg=1., bits=((-38, -72, 4, .4), (-46, -56, 3, 1.4), (-30, -88, 3, 2.2), (-26, -36, 3.4, .9))), dict(x=17, y=12, r=.46, wa=(-1.3, -.5, 2.9, .1), eyes=.1, tail=((9, -56), (19, -46), (30, -37), (44, -32), (58, -35)), bits=((-52, -80, 4, 1.2), (-66, -54, 3, 2.4), (-42, -102, 3, 3.2), (-40, -24, 3.4, 1.9))), dict(x=15, y=5, r=.12, head=(1, 0, .05), eyes=.7, jaw=.4, wa=(-2.2, -1.2, 2.1, .9), leg=.3, tail=((9, -56), (22, -58), (35, -65), (43, -78), (39, -91)), bits=((-66, -58, 4, 2.4), (-82, -26, 3, 3.4), (-56, -80, 3, 4.2), (-48, -1, 3.4, 2.2))), dict(x=10, y=2, r=-.06, eyes=.9, wa=(-1.8, -.95, 2.35, .7), jaw=.1, crack=.7, tail=((9, -56), (22, -54), (36, -57), (48, -67), (50, -81)), bits=((-72, -20, 4, 3.4), (-88, -1, 3, 3.6), (-64, -36, 3, 5.), (-49, -1, 3.4, 2.2))), dict(x=5, y=4, r=0., crack=.5, wa=(-2.05, -1.1, 2.2, .75), leg=.1, tail=((9, -56), (22, -55.6), (36, -61), (46, -73), (44, -87)), bits=((-74, -1, 4, 3.6), (-89, -1, 3, 3.6), (-66, -1, 3, 5.), (-49, -1, 3.4, 2.2))), dict(x=2, y=5.4, crack=.36, wa=(-1.95, -1.05, 2.25, .73), leg=0., head=(0, 0, 0.), eyes=1., bits=()), None)
def hurt(i): return idle(0) if i == 6 else figure(**HT[i])
DT = steps(BASE, dict(HT[0]), dict(HT[1]), dict(x=11, y=7, r=.05, head=(0, 0, -.05), eyes=1.2, jaw=.2, crack=1.1, wa=(-1.98, -1.06, 2.22, .74), tail=BASE['tail'], leg=.4, bits=()), dict(x=10, y=6, crack=1.45, head=(0, 1, -.12), eyes=1.2, gleam=.25), dict(x=11, y=6, crack=1.6, gleam=.7, eyes=.9, jaw=.6), dict(gleam=-1., eyes=1.))
rng = np.random.default_rng(11); SEED = np.column_stack([rng.uniform(-62, 72, 62), rng.uniform(-112, 0, 62)])
def shatter(f, k):
    """She goes the way glass goes: all at once, outwards, and then a rain of it. k: how long ago."""
    s = f.solid | f.lit; rgb = np.where(f.lit[..., None], f.light, f.rgb); f.solid[:] = False; f.lit[:] = False; ys, xs = np.where(s); own = np.argmin((xs[:, None] - CX - SEED[None, :, 0]) ** 2 + (ys[:, None] - GROUND - SEED[None, :, 1]) ** 2, 1); order = np.argsort(SEED[:, 1])
    for n in order:
        g = own == n
        if g.sum() < 5: continue
        y, x = ys[g].astype(float), xs[g].astype(float); my, mx = y.mean(), x.mean(); u = (n * 7 % 10) / 10; vx, vy = (mx - CX - 8) * (.35 + .5 * u), (my - GROUND + 58) * .55 - 26 - 16 * u; t = min(k, 1.9); cx, cy = mx + vx * min(1., t * 1.15), my + vy * t + 112 * t * t; z = 1 - .12 * min(1, k); a = (u - .5) * 5 * min(1, t); c, s_ = math.cos(a), math.sin(a)
        top = GROUND - 2.6 - 13 * u * max(0, 1 - abs(cx - CX - 6) / 62); flat_ = .55 if cy > top else 1.; cy = min(cy, top);
        R = max(np.abs(x - mx).max(), np.abs(y - my).max()) + 2; b = box(cx - R, cy - R * 2, cx + R, cy + R * 2); dx, dy = (X[b] - cx) / z, (Y[b] - cy) / z / flat_; sx, sy = (mx + dx * c + dy * s_), (my - dx * s_ + dy * c); ix, iy = np.clip(np.round(sx).astype(int), 0, W - 1), np.clip(np.round(sy).astype(int), 0, H - 1); lab = np.zeros((H, W), bool); lab[ys[g], xs[g]] = True; hit = lab[iy, ix] & (np.hypot(dx, dy) < R)
        m = np.zeros((H, W), bool); m[b] = hit; m &= Y < GROUND + .5
        if not m.any(): continue
        col = np.zeros((H, W, 3), np.uint8); col[b] = rgb[iy, ix]; e = m & ~(np.roll(m, -1, 0) & np.roll(m, -1, 1)); hi = m & ~(np.roll(m, 1, 0) & np.roll(m, 1, 1)); o = grow(m) & ~m & f.solid; f.rgb[o] = LILAC[0]; f.rgb[m] = col[m]; f.rgb[e] = AQUA[1]; f.rgb[hi & ~e] = CLEAR[4]; f.solid |= m
def death(i):
    f = figure(**DT[min(i, len(DT) - 1)])
    if i >= 5:
        k = (.14, .42, .78, 1.12, 1.5, 1.9)[min(i - 5, 5)]; shatter(f, k)
        if i == 5: f.glow(blast(CX + 6, GROUND - 62, 26, .9, 5) * (~f.solid), CLEAR)
        x = CX - 26 - 9 * min(i - 5, 6); y = min(GROUND - 6.4, GROUND - 66 + 105 * k * k); m = f.orb(x, y, 6.6, 6.6, LILAC, -.1, line=LILAC[0])[0]; g = (i - 5) * 1.1; f.glow(np.where(m & (np.hypot(X - x - 1.6 * math.cos(g), Y - y - 1.6 * math.sin(g)) < 4), .5 - .09 * np.hypot(X - x - 1.6 * math.cos(g) + 1, Y - y - 1.6 * math.sin(g) + 1), 0), EYE); f.flat((np.hypot(X - x + 2.6, Y - y + 2.8) < 1.3) & m, CLEAR[4])          # one of her marbles gets away
        if i >= 6: sparks(f, [(CX + 13 * (j - 3.4) + 3 * (i % 3), GROUND - 4 - (j * 5 + i * 3) % 9, 1.4 if (j + i) % 3 == 0 else .8) for j in range(8) if (j + i) % 2], CLEAR)
    f.gone = {11: .10, 12: .27, 13: .47, 14: .68, 15: .90, 16: 9}.get(i, 0); return f
CLIPS = dict(idle=(idle, 24), attack=(attack, 10), cast=(cast, 12), hurt=(hurt, 7), death=(death, 17)); STRIKES = dict(attack=[5]); VOICE, LIGHT, BITS = 'shard', EYE, AQUA
