"""Canalón de Nieve: three metres of copper gutter that came off the roof with the snow still in it, and walks on its own drainpipes."""
import kit; CANVAS = (296, 156, 176, 134); kit.canvas(*CANVAS)
from kit import *
VERD = ramp('0c1c2a', '16404a', '2a716c', '4faa92', '93dab6', 'dcf8dc'); COPPER = ramp('2c1210', '702e1a', 'b8602a', 'ee9c4c', 'ffdc9e'); SNOW = ramp('35457a', '7a92c6', 'b8cdea', 'e8f2fa', 'ffffff'); ICE = ramp('235296', '4f9cdc', 'a2e2fa', 'f2feff'); TILE = ramp('2c111c', '66282e', 'a24a38', 'd98458'); EYE = ramp('5a3a08', 'd0941c', 'ffe26a', 'fffde4'); HOLE = ramp('070810', '121628')
PALETTE = VERD + COPPER + SNOW + ICE + TILE + HOLE
#  sp: the gutter, from the neck to its far end; neck: the bend of the neck; head: place and turn; puff: how full his cheeks are; feet: near fore, far fore, near hind, far hind; tail: the loose bracket behind; snow: how much he carries; spikes: how much of it is ice; sag: how the icicles lean; brow: how cross
BASE = dict(sp=((-11., -35.), (6., -38.), (25., -37.), (43., -34.)), neck=(-23., -38.), head=(-28., -56., 0.), puff=.25, eyes=.8, brow=.1, feet=((-10., 0.), (2., 0.), (32., 0.), (43., 0.)), tail=((44., -36.), (52., -42.), (53., -53.), (46., -57.)), snow=1., spikes=0., sag=0., drip=0., drops=(), spout=1., ice=1., lumps=(), puddle=0.)
def figure(**kw):
    p = dict(BASE); p.update(kw); f = Fig(); G = lambda q: (CX + q[0], min(GROUND + .5, GROUND + q[1])) + tuple(q[2:]); S = [G(q) for q in p['sp']]; ts = [k / 20 for k in range(21)]; C = [curve(S, t) for t in ts]
    N = []
    for k in range(21): a, b = C[max(0, k - 1)], C[min(20, k + 1)]; u = math.atan2(b[1] - a[1], b[0] - a[0]); N.append((-math.sin(u), math.cos(u)))
    dep = lambda t: 16. * min(1, .74 + 1.6 * t, .70 + 2.2 * (1 - t)); low = lambda k, z=1.: (C[k][0] + N[k][0] * dep(ts[k]) * z, C[k][1] + N[k][1] * dep(ts[k]) * z)
    patina = .30 * (noise(X * .16 - S[0][0] * .16, Y * .30, 8) - .5) + .16 * (noise(X * .5, Y * .12, 9) - .5)
    def metal(m, v, lo=0., worn=.72):                              # green where the rain sat, bare copper where it still runs
        f.part(m, VERD, v + patina + lo); w = m & (noise(X * .11 - S[0][0] * .11 + 5, Y * .22, 21) > worn); f.ink(w, COPPER, v + lo + .02)
    def pipe(L, wd, lo=0., n=40, rings=()):
        m, v, q, d = tube(L, wd, n); m &= Y < GROUND + .4; metal(m, v, lo)
        for r in rings: a, b = curve(L, max(0, r - .02)), curve(L, min(1, r + .02)); u = math.atan2(b[1] - a[1], b[0] - a[0]); c = curve(L, r); w = np.interp(r, np.linspace(0, 1, len(wd)), wd); g = (np.abs((X - c[0]) * math.cos(u) + (Y - c[1]) * math.sin(u)) < 1.4) & (np.abs(-(X - c[0]) * math.sin(u) + (Y - c[1]) * math.cos(u)) < w + 1.3); f.part(g, COPPER, v * .9 + .22 + lo)
    def leg(k, ft, lo, fore):                                      # a drainpipe with its elbow and its shoe
        a = low(k, .7); x, y = G(ft); s = -1 if fore else 1; hy = (a[1] + y) / 2; L = [a, (a[0] + s * 2.4, hy - 1), ((a[0] + x) / 2 + s * 5., hy + 3), (x + 2, y - 6)]; pipe(L, (4.6, 4.2, 4.2, 4.), lo, 34, (.60,)); g = ring([(x + 7, y - 8), (x - 1, y - 8.6), (x - 7.6, y - 4), (x - 9, y + .4, 1), (x + 7.4, y + .4, 1)]) & (Y < GROUND + .4); metal(g, relief(g, 4), lo + .04); f.stroke([(x - 9, y - 1), (x + 7, y - 1)], COPPER[3 if lo > -.05 else 2], .7, inside=g)
    def icicle(x, y, n, w=2., r=ICE):
        if n < 1.5: return
        e = x + p['sag'] * n * .12; m = poly([(x - w, y - 1), (x + w, y - 1), (e + .3, y + n)]) & (Y < GROUND + .3); f.part(m, r, .62 - .10 * (X - x) + .3 * (Y - y) / max(1, n), line=r[0])
    if p['puddle'] > .5: g = (np.hypot((X - CX + 14) / p['puddle'], (Y - GROUND + 1.6) / 2.6) < 1) & (Y < GROUND + .4); f.ink(g, ICE, .45 + .3 * np.sin(X * .3) * (Y < GROUND - 1.6))
    # the tail: the bracket that held him to the wall, with its nail
    T = [G(q) for q in p['tail']]; f.limb(T, (2.6, 2.4, 2.2, 1.8), COPPER, -.02, n=40); f.orb(T[-1][0], T[-1][1], 3., 3., COPPER, .1); f.flat(np.hypot(X - T[-1][0], Y - T[-1][1]) < 1.1, COPPER[0])
    leg(3, p['feet'][1], -.16, True); leg(18, p['feet'][3], -.16, False)
    # two rows of roof came along, hanging from the far side
    for k, (z, h) in enumerate(((8, 9), (10, 12), (12, 11), (14, 13), (16, 10))): c = C[z]; f.form([(c[0] - 4, c[1] + 2), (c[0] - 4.4, c[1] - h - 1), (c[0], c[1] - h - 3.4), (c[0] + 4.4, c[1] - h), (c[0] + 4, c[1] + 2)], TILE, 3, -.12 + .05 * (k % 2), .3, seed=k)
    # the snow that fills him, heaped over the lip
    sn = p['snow']
    if sn > .05:
        up = [(C[k][0] - N[k][0] * h, C[k][1] - N[k][1] * h) for k in range(0, 21) for h in ((4 + 6.5 * math.sin(math.pi * min(1, .12 + ts[k] * .95)) + 2.2 * math.sin(k * 1.9 + 1)) * sn,)]; dn = [(C[k][0] + N[k][0] * 3, C[k][1] + N[k][1] * 3) for k in range(20, -1, -1)]; m = poly(up + dn); f.part(m, SNOW, relief(m, 7) + .16 + .10 * (noise(X * .4, Y * .4, 4) - .5))
        for k, z in ((4, 5), (9, 7), (15, 6)): x, y = up[k]; f.stroke([(x - z, y + 5.5), (x - 1, y + 4), (x + z - 1, y + 5.8)], SNOW[1], .7, inside=m)
    if p['spikes'] > .05:                                          # it sets hard: a comb of ice all along the back
        for z, h in ((17, 16), (14, 24), (11, 30), (8, 27), (5, 21), (2, 14)):
            c, nn = C[z], N[z]; h *= p['spikes']; b = 6.; t = (c[0] - nn[0] * (6 * sn + h) + 4 - z * .2, c[1] - nn[1] * (6 * sn + h)); m = poly([(c[0] - b, c[1] - 2), (c[0] + b, c[1] - 2), (c[0] + b - 1.4, c[1] - 6 * sn), t]); f.part(m, ICE, .42 + .25 * (X < c[0] + (t[0] - c[0]) * np.clip((c[1] - Y) / max(4, c[1] - t[1]), 0, 1)) + .25 * np.clip((c[1] - Y) / 28, 0, 1), line=ICE[0])
    # the gutter: half a pipe with a rolled lip, seams and straps
    m = poly([tuple(q) for q in C] + [low(k) for k in range(20, -1, -1)]); v = relief(m, 9); metal(m, v, .02)
    for z in (5, 10, 15): L = [tuple(C[z]), low(z, .5), low(z, .98)]; f.stroke(L, VERD[0], .8, inside=m); f.stroke([(x + 1.6, y) for x, y in L], VERD[4], .6, inside=m)
    for z in (2, 13): L = [tuple(C[z]), low(z, .5), low(z, 1.)]; f.stroke(L, COPPER[1], 2.2, inside=m); f.stroke([(x - .6, y) for x, y in L], COPPER[3], 1., inside=m); q = low(z, .3); f.flat(np.hypot(X - q[0], Y - q[1]) < 1., COPPER[4])
    for z, n in ((4, 5), (7, 8), (12, 6), (18, 7)): x, y = low(z, .15); f.stroke([(x, y), (x + .6, y + n)], VERD[5], .6, inside=m); f.stroke([(x + 1.2, y), (x + 1.6, y + n * .7)], VERD[1], .5, inside=m)
    e = low(20, .48); e0 = C[20]; f.part(poly([(e0[0] - 1, e0[1] - 1), (e0[0] + 4, e0[1] + 2), (e0[0] + 4.4, e0[1] + 7), (e0[0] + 1, low(20)[1] + .5), (e0[0] - 2, low(20)[1])]) & (Y < GROUND + .4), COPPER, .5)
    f.limb([tuple(q) for q in C[::4]], (2.1,) * 3, COPPER, .16, n=60)
    if sn > .05:                                                    # what spills over
        for z, w, h in ((3, 5, 4.6), (8, 5.6, 7), (13, 3.6, 3.6), (18, 4.6, 5.4)): c = C[z]; h *= sn; f.form([(c[0] - w, c[1] - 3), (c[0] - w - .6, c[1] + h * .4), (c[0] - w * .5, c[1] + h), (c[0], c[1] + h * .6), (c[0] + w * .5, c[1] + h * .9), (c[0] + w + .4, c[1] + h * .2), (c[0] + w, c[1] - 3)], SNOW, 4, .16)
    for z, n, w in ((4, 7, 1.7), (6, 12, 2.2), (9, 8, 1.8), (11, 14, 2.4), (14, 7, 1.6), (16, 11, 2.1)): q = low(z, .98); icicle(q[0], q[1], n * p['ice'], w)
    leg(2, p['feet'][0], .06, True); leg(17, p['feet'][2], .04, False)
    # neck: an elbow of pipe
    hx_, hy_, r = p['head']; hd = about((hx_, hy_), r); K = lambda *L: [G(hd((hx_ + q[0], hy_ + q[1]) + tuple(q[2:]))) for q in L]; pf = p['puff']
    pipe([(S[0][0] + 5, S[0][1] + 6), G(p['neck']), K((3, 7))[0]], (8., 7.4, 7.6), -.04, 40, (.14, .52))
    # leaves of acanthus round the face: somebody took a lot of trouble with him
    for a, n, lo in ((1.10, 18, -.16), (.60, 23, -.10), (.10, 25, -.02), (-.40, 26, .04), (-.88, 26, .10), (-1.38, 25, .12), (-1.90, 22, .06)):
        c, s = math.cos(a), math.sin(a); o = (1.5, -.5); q = lambda u, v: (o[0] + c * u - s * v, o[1] + s * u + c * v); tip = q(n + 1.6 * p['brow'], 2.4); m = f.form(K(q(5, -5), q(13, -7), q(18, -3.4), tip + (1,), q(16, 5.4), q(5, 5)), VERD, 3, lo + .02); f.stroke(K(q(6, 0), q(n - 3, 1.2)), VERD[1], .7, inside=m); f.stroke(K(q(6, -1.4), q(n - 4, -.4)), VERD[4], .5, inside=m)
    m = ring(K((-12, -8), (-5, -13), (5, -12), (12, -5), (13, 5), (8, 13), (-2, 15), (-11, 12), (-14, 3))); metal(m, relief(m, 8), .06, .78)
    # cheeks, nose, the spout he blows through
    q = K((-11, 5))[0]; g = np.hypot((X - q[0]) / (5 + 2.6 * pf), (Y - q[1]) / (5.6 + 2.6 * pf)) < 1; v = kit.ball(q[0], q[1], 5 + 2.6 * pf, 5.6 + 2.6 * pf)[1]; metal(g, v, -.02, .8)
    sp = p['spout']; L = K((-9, 7), (-15 - 2 * sp, 7.6), (-19 - 5 * sp, 8.4)); mm, vv, _, _ = tube(L, (4.4, 4.2, 5.6), 24); f.part(mm, COPPER, vv + .04); e = L[-1]; u = r; g = lambda a, b: ((((X - e[0]) * math.cos(u) + (Y - e[1]) * math.sin(u)) / a) ** 2 + ((-(X - e[0]) * math.sin(u) + (Y - e[1]) * math.cos(u)) / b) ** 2) < 1; f.part(g(3.6, 7.2), COPPER, .82 - .03 * (Y - e[1] + 5)); f.flat(g(2.2, 5.2), HOLE[0])
    q = K((2, 6))[0]; rx, ry = 7. + 4.4 * pf, 6.8 + 3.8 * pf; g = np.hypot((X - q[0]) / rx, (Y - q[1]) / ry) < 1; metal(g, kit.ball(q[0], q[1], rx, ry)[1], .06, .8); f.stroke(K((-6, 2 - pf), (-6.6 - pf, 6), (-5 - pf, 11)), VERD[1], .7)
    q = K((-8, 0))[0]; f.orb(q[0], q[1], 3., 2.6, COPPER, .12)
    for x, w, lo in ((-10.4, 3., 1), (.4, 3.9, -1)):
        q = K((x, -5.4))[0]; f.flat(np.hypot((X - q[0]) / (w + 1.1), (Y - q[1]) / 4.1) < 1, VERD[0]); f.eye(q[0], q[1], w, 3.4, EYE, p['eyes'], .3 * lo * (p['brow'] * 1.6 - .5), VERD[0], look=(-.8, .4)); f.flat((np.abs(X - q[0] + 1.3) < 1.) & (np.abs(Y - q[1] - .3) < 1.5 * min(1, p['eyes'])), HOLE[0])
        b = p['brow'] * 3.4; L = K((x - (w + 2.4), -9 + (b if lo < 0 else -b * .4)), (x, -11.4), (x + w + 2.4, -8.4 + (b if lo > 0 else -b * .4))) if lo > 0 else K((x - (w + 1.6), -9.4 + b), (x + 1, -11.4 + b * .2), (x + w + 3.4, -7.8 - b * .4), (x + 1.5, -8.8 + b * .2)); f.limb(L[:3], (1.5, 2.2, 1.2), VERD, .22, n=24)
    if sn > .05: f.form(K((-9, -11), (-6, -17 * (.6 + .4 * sn)), (3, -18.4 * (.6 + .4 * sn)), (11, -15), (13, -8), (8, -10), (4, -8.4), (-1, -11), (-5, -9)), SNOW, 4, .16)
    e = L = K((-24 * .5 - 19 * .5 - 2.5 * sp, 15))[0]
    for dx, n, w in ((-2.4, 6, 1.4), (1.2, 11, 1.9), (4.6, 5, 1.4)): icicle(e[0] + dx, e[1] - 1.4 - .4 * abs(dx - 1), n * p['ice'], w)
    if p['drip'] > .05: d = p['drip']; q = (e[0] + 1.2, e[1] + 10 * p['ice']); f.glow((np.hypot((X - q[0]) / (1.2 * d + .3), (Y - q[1]) / (1.7 * d + .3)) < 1) * .75, COLD)
    for x, y, z in p['drops']: f.glow((np.hypot((X - CX - x) / z, (Y - min(GROUND - .6, GROUND + y)) / (z * (1.5 if y < -2 else .5))) < 1) * .75, COLD)
    for x, y, z in p['lumps']: f.orb(CX + x, min(GROUND - z * .7, GROUND + y), z, z * .85, SNOW, .16)
    f.p = p; return f
COLD = ramp('2a62b4', '58b4ec', 'b6f0ff', 'ffffff')
def idle(i):                                                       # a drop swells, hangs and falls; later he hiccups, as he has since the frost set in
    t, b, l, l2, l3 = sway(i); hic = {15: .35, 16: .8, 17: 1.1, 18: -.35, 19: -.12}.get(i, 0); up = 2.6 * max(0, -hic) * 2.4
    dr = {1: .3, 2: .5, 3: .7, 4: .9, 5: 1.}.get(i, 0); D = {6: ((-48, -27, 1.3),), 7: ((-48, -13, 1.3),), 8: ((-48, -.6, 2.2),), 9: ((-51, -3, 1.), (-45, -4, 1.)), 18: ((-56, -48, 1.3),), 19: ((-66, -38, 1.3),), 20: ((-73, -18, 1.3),), 21: ((-76, -.6, 2.2),)}.get(i, ())
    return figure(sp=((-11, -35 - .8 * b), (6, -38 - 1.2 * math.sin(tau * (t - .08))), (25, -37 - 1.2 * math.sin(tau * (t - .22))), (43, -34 - .9 * l3)), neck=(-23 + .4 * l, -38 - .8 * b - up * .5), head=(-28 + .7 * l2 + 1.6 * max(0, hic), -56 - 1. * b - up, .035 * l2 + .07 * hic), puff=.25 + .06 * b + .62 * max(0, hic), tail=((44, -36 - l3 * .8), (52 + .6 * l2, -42 - l2), (53 + 2.2 * l3, -53 - .5 * l2), (46 + 3.6 * l3, -57 - .4 * l3)), eyes={10: .4, 11: .08, 12: .5, 17: 1.05, 18: .3, 19: .6}.get(i, .8), brow=.1 - .3 * max(0, hic), drip=dr, drops=D, sag=.8 * l3)
AT = steps(BASE, None, dict(sp=((-8, -32), (9, -35), (27, -34), (44, -31)), neck=(-19, -36), head=(-23, -54, .10), brow=.7, puff=.5, tail=((45, -33), (54, -36), (59, -45), (55, -52))), dict(sp=((-2, -39), (12, -38), (28, -34), (43, -29)), neck=(-11, -46), head=(-14, -64, .22), brow=1., puff=.9, feet=((-13, -9), (0, -5), (31, 0), (43, 0)), tail=((44, -31), (55, -30), (62, -37), (62, -46)), sag=2), dict(sp=((3, -51), (13, -45), (26, -36), (40, -27)), neck=(-3, -60), head=(-4, -77, .34), puff=1.35, eyes=1.1, feet=((-14, -29), (-1, -25), (29, 0), (43, 0)), tail=((41, -29), (53, -25), (62, -30), (66, -39)), sag=4, lumps=((22, -62, 2.4), (34, -52, 2.))),
    dict(sp=((-30, -44), (-12, -47), (7, -42), (25, -33)), neck=(-44, -46), head=(-55, -58, -.10), puff=.5, spout=1.5, brow=1.2, feet=((-40, -20), (-26, -14), (22, 0), (36, 0)), tail=((26, -35), (36, -42), (45, -50), (50, -58)), sag=-5, lumps=((12, -72, 2.4), (32, -60, 2.), (-2, -66, 1.8))), dict(sp=((-41, -33), (-22, -37), (-3, -37), (15, -33)), neck=(-55, -36), head=(-68, -47, -.04), puff=0., spout=2., eyes=1., feet=((-44, 0), (-31, 0), (6, 0), (20, 0)), tail=((16, -35), (25, -44), (32, -54), (31, -63)), sag=-2, lumps=((10, -50, 2.4), (36, -36, 2.), (-14, -60, 1.8))), dict(head=(-64, -48, 0.), spout=1.4, puff=.05, tail=((16, -35), (25, -40), (29, -51), (24, -58)), sag=1, lumps=((14, -18, 2.4), (42, -8, 2.), (-20, -30, 1.8))),
    dict(sp=((-28, -36), (-10, -40), (9, -38), (28, -34)), neck=(-41, -39), head=(-46, -58, .06), puff=.2, spout=1.1, brow=.5, eyes=.8, feet=((-30, -5), (-17, 0), (18, -4), (30, 0)), tail=((29, -36), (38, -41), (41, -52), (35, -57)), sag=1, lumps=((16, -1, 2.), (46, -1, 1.6))), dict(sp=((-15, -35), (3, -39), (22, -37), (40, -34)), neck=(-27, -38), head=(-31, -57, .04), spout=1., feet=((-14, 0), (0, -4), (29, 0), (40, -4)), tail=((41, -36), (49, -41), (51, -52), (45, -57)), brow=.3, lumps=()), dict(BASE, sp=((-11, -34.4), (6, -37.4), (25, -36.4), (43, -33.6)), head=(-28, -55, .02), puff=.3))
def lance(f, x, y, n, w=3.2):                                       # an icicle on its way, point first
    m = poly([(x - n * .62, y), (x + n * .30, y - w), (x + n * .38, y), (x + n * .30, y + w)]); f.part(m, ICE, .62 + .30 * (Y < y) - .1 * (X > x + n * .2), line=ICE[0])
def attack(i):
    f = idle(0) if i == 0 else figure(**AT[i])
    if i in (2, 3): sparks(f, [(CX + AT[i]['head'][0] - 32 - 5 * k + 3 * i, GROUND + AT[i]['head'][1] + 9 + (k * 7 % 11) - 5, .9) for k in range(5)], COLD)          # he breathes in
    if i == 4: x, y = CX - 84, GROUND - 50; f.glow(blast(x + 1, y, 8, .8, 3), COLD); lance(f, x - 9, y - 1, 24)
    if i == 5:
        for k, (dx, dy, n) in enumerate(((-134, 2, 26), (-116, -9, 24), (-108, 10, 24))): f.glow(np.where((np.abs(Y - GROUND + 38 - dy) < 1.1) & (X > CX + dx + 9) & (X < CX - 96) & (noise(X * .3, Y * 0, k) > .3), .55, 0), COLD); lance(f, CX + dx, GROUND - 38 + dy, n)
        f.glow(blast(CX - 146, GROUND - 36, 14, 1., 5) * (~f.solid), COLD); f.glow(blast(CX - 96, GROUND - 38, 7, .8, 3), COLD)
    if i == 6: sparks(f, [(CX - 144 + 19 * math.cos(k * .8), GROUND - 34 + 18 * math.sin(k * .8), 1.1 if k % 2 else .8) for k in range(8)], COLD); [f.part(poly([(CX - 142 + a, GROUND - 34 + b), (CX - 138 + a, GROUND - 32 + b), (CX - 141 + a, GROUND - 28 + b)]), ICE, .7) for a, b in ((-8, 6), (7, 12), (12, -8), (0, 20))]
    if i in (4, 5): dust(f, CX + 24, GROUND - 1, 6, 20, .9, 2, SNOW[:4])
    return f
CT = steps(BASE, None, dict(sp=((-10, -32), (7, -35), (25, -34), (42, -31)), neck=(-22, -34), head=(-26, -50, .08), eyes=.5, brow=-.3, puff=.4), dict(sp=((-9, -29), (8, -33), (25, -32), (41, -28)), neck=(-20, -30), head=(-23, -44, .16), eyes=.1, puff=.7, snow=1.25, tail=((42, -30), (50, -33), (54, -42), (49, -48))), dict(sp=((-9, -30), (8, -36), (25, -36), (41, -29)), head=(-22, -43, .2), snow=1.3, spikes=.35, eyes=.4, brow=.6, ice=1.3), dict(sp=((-8, -33), (8, -42), (25, -42), (40, -32)), neck=(-20, -32), head=(-23, -44, .14), spikes=1.12, eyes=1.1, brow=1.1, ice=1.7, puff=.2, tail=((41, -34), (51, -40), (56, -52), (54, -62))), dict(spikes=1.0, head=(-24, -46, .10)), dict(spikes=1.04), dict(spikes=1.), dict(sp=((-9, -34), (7, -40), (25, -40), (41, -33)), spikes=.7, head=(-26, -50, .06), neck=(-21, -35), ice=1.4, brow=.7, eyes=.9), dict(sp=((-10, -34), (6, -37), (25, -36), (42, -33)), spikes=.38, snow=1.15, head=(-28, -54, .02), neck=(-23, -37), ice=1.15, brow=.4, tail=BASE['tail']), dict(BASE, spikes=.12, snow=1.05, brow=.2), None)
def cast(i):
    if i in (0, 11): return idle(0)
    f = figure(**CT[i])
    if 4 <= i <= 8:                                                # the cold comes off him in a ring
        k = i - 4; f.smoke([(CX + 14 + (n - 3.5) * (15 + 1.6 * k), GROUND - 3 - 3.4 * k * (.6 + .4 * (n % 2)) - 4 * (n % 3), (5.5 + (n * 5 % 3)) * (1, 1.15, 1.1, .85, .55)[k], .95) for n in range(8)], SNOW[:4], seed=5)
        for n in range(7):                                          # six-pointed stars of frost, that open and go up
            x, y, z = CX + 16 + 58 * math.cos(n * 2.4 + 1), GROUND - 52 - 30 * abs(math.sin(n * 1.7 + .6)) - 3 * k, (1.5 + (n + k) % 3) * (1 if k < 4 else .6); h = np.zeros((H, W))
            for a in (0, tau / 6, tau / 3): u, v = (X - x) * math.cos(a) + (Y - y) * math.sin(a), -(X - x) * math.sin(a) + (Y - y) * math.cos(a); h = np.maximum(h, (np.abs(u) < z) & (np.abs(v) < .55))
            f.glow(h * .72 * (~f.solid), COLD)
    return f
HT = steps(BASE, dict(sp=((-3, -42), (12, -42), (29, -37), (45, -32)), neck=(-9, -52), head=(-8, -68, .5), eyes=.15, brow=-1., puff=0., spout=.6, feet=((-20, -14), (-6, -10), (33, 0), (45, 0)), tail=((46, -34), (55, -34), (62, -41), (63, -51)), sag=-4, snow=.85, lumps=((-10, -70, 2.8), (10, -66, 2.4), (24, -64, 2.)), drops=((-42, -62, 1.4), (-48, -56, 1.2))), dict(sp=((5, -46), (19, -45), (35, -39), (50, -33)), neck=(1, -57), head=(4, -73, .66), feet=((-14, -24), (0, -19), (38, 0), (51, 0)), tail=((51, -35), (61, -34), (68, -42), (68, -52)), snow=.75, lumps=((-20, -78, 2.8), (6, -80, 2.4), (30, -74, 2.)), drops=((-54, -58, 1.4), (-62, -44, 1.2))), dict(sp=((2, -36), (18, -38), (35, -36), (51, -32)), neck=(-9, -40), head=(-12, -57, .22), eyes=.4, feet=((-5, 0), (8, 0), (39, 0), (51, 0)), tail=((52, -34), (61, -38), (65, -48), (60, -54)), sag=3, spout=.9, lumps=((-28, -56, 2.8), (2, -60, 2.4), (38, -56, 2.)), drops=()), dict(sp=((-4, -34), (13, -37), (31, -36), (48, -33)), neck=(-16, -36), head=(-22, -53, .02), eyes=.8, brow=.8, snow=.85, feet=((-8, 0), (4, 0), (36, 0), (48, 0)), tail=((49, -35), (57, -40), (59, -51), (53, -56)), sag=0, spout=1., puff=.3, lumps=((-32, -18, 2.8), (0, -20, 2.4), (44, -20, 2.))), dict(sp=((-8, -35), (9, -38), (28, -37), (45, -34)), neck=(-20, -38), head=(-26, -56, .04), brow=.5, snow=.95, feet=((-10, 0), (2, -3), (34, 0), (45, -3)), tail=((46, -36), (54, -41), (56, -52), (49, -57)), lumps=((-34, -1, 2.4), (0, -1, 2.), (46, -1, 1.8))), dict(BASE, brow=.3, head=(-27.6, -55.6, .02), lumps=()), None)
def hurt(i): return idle(0) if i == 6 else figure(**HT[i])
DT = steps(BASE, dict(HT[0]), dict(HT[1]), dict(HT[2], brow=-.8, eyes=.9), dict(sp=((-3, -34), (14, -35), (32, -34), (48, -32)), neck=(-14, -36), head=(-20, -53, .05), brow=-1., eyes=1., puff=.7, snow=.75, ice=.8, lumps=(), feet=((-6, 0), (6, 0), (37, 0), (49, 0)), puddle=14), dict(sp=((-4, -32), (13, -30), (31, -29), (48, -31)), head=(-23, -48, -.04), neck=(-16, -34), puff=1.2, snow=.6, ice=.5, puddle=24), dict(sp=((-5, -30), (12, -25), (30, -24), (48, -29)), head=(-26, -44, -.08), neck=(-18, -31), puff=.5, snow=.42, ice=.25, spout=1.4, eyes=.9, puddle=36), dict(sp=((-7, -26), (11, -19), (30, -18), (49, -26)), head=(-30, -37, -.14), neck=(-21, -26), puff=.25, snow=.26, ice=0., eyes=.7, feet=((-12, 0), (12, 0), (32, 0), (54, 0)), puddle=48, tail=((50, -28), (59, -29), (64, -36), (61, -43))), dict(sp=((-9, -20), (10, -15), (30, -14.6), (50, -19)), head=(-35, -28, -.2), neck=(-25, -19), snow=.12, eyes=.5, puff=.1, feet=((-20, 0), (6, 0), (30, 0), (61, 0)), puddle=58, tail=((51, -20), (60, -18), (67, -22), (67, -30))), dict(sp=((-10, -15.4), (10, -14.6), (30, -14.6), (50, -15.4)), head=(-39, -18, -.26), neck=(-27, -13), snow=0., eyes=.3, puff=0., spout=1.1, feet=((-24, 0), (0, 0), (30, 0), (64, 0)), puddle=66, tail=((51, -16), (60, -13), (68, -14), (70, -20))), dict(eyes=.14, puddle=70), dict(eyes=.05, puddle=72))
def death(i):
    d = DT[min(i, len(DT) - 1)]; f = figure(**d)
    if 4 <= i <= 9:                                                # water at last, after so many years: he had forgotten how it felt
        k = (.4, 1., 1., .8, .45, .2)[i - 4]; hx_, hy_, r = d['head']; x, y = CX + hx_ - 23 - 2 * d.get('spout', 1), GROUND + hy_ + 9 + 3 * (i > 6)
        h = max(2., GROUND - y); u = (x - X) / (17 * k + 6); yy = y + h * np.clip(u, 0, 2) ** 2; w = 1.1 + 2.1 * k; g = (u > -.05) & (u < 1.03) & (np.abs(Y - yy) < w * (1 + 1.5 * np.clip(u, 0, 1))) & (Y < GROUND + .4); f.glow(np.where(g, .24 + .56 * noise(X * .3 + i * 3, Y * .22 - i * 2.4, 5), 0), COLD); sparks(f, [(x - 17 * k - 6 + 6 * math.cos(n * 2 + i), GROUND - 2 - 5 * abs(math.sin(n * 1.7 + i)), .9) for n in range(5)], COLD)
    f.gone = {11: .10, 12: .27, 13: .47, 14: .68, 15: .90, 16: 9}.get(i, 0); return f
CLIPS = dict(idle=(idle, 24), attack=(attack, 10), cast=(cast, 12), hurt=(hurt, 7), death=(death, 17)); STRIKES = dict(attack=[5]); VOICE, LIGHT, BITS = 'bronzebull', COLD, VERD
