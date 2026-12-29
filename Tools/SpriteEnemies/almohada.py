"""Almohada Enemiga: a pillow in its case. The open end of the case is a mouth, its buttons are the teeth, and it has already chosen which side of it is cold."""
import kit; CANVAS = (296, 172, 184, 150); kit.canvas(*CANVAS)
from kit import *
CASE = ramp('1b2154', '3c4b96', '6a86cc', '9fbeea', 'd3e7fa', 'ffffff'); TICK = ramp('5b4a5c', 'b09a8c', 'e8d9b4', 'fffbe8'); STRIPE = ramp('10163c', '24387a', '3f66b4'); SATIN = ramp('4c0e36', '9c2456', 'e0567e', 'ff9ca4', 'ffdcd4'); PEARL = ramp('6a5a7c', 'b8a8bc', 'f2e8e4', 'ffffff'); THREAD = ramp('7a3c10', 'd8902a', 'ffd86a'); MAW = ramp('0a0716', '1d1030', '3a1c48'); DOWN = ramp('8088b8', 'c4cce8', 'f4f8ff', 'ffffff'); MOON = ramp('1e4a8e', '3f9edc', '92e6f8', 'f4fffc')
PALETTE = CASE + TICK + STRIPE + SATIN + PEARL + THREAD + MAW + DOWN
#  n: its eight knots (corner, middle of the edge, corner…, from the upper lip and round by the back); open: the mouth; fat: how full of feathers; eyes; brow; mask: how far down the sleeping mask is; tip: where the four corners flop; tong: how far the inner pillow comes out
REST = ((-42., -63.), (-2., -72.), (42., -60.), (50., -31.), (45., -5.), (4., .4), (-36., -5.), (-46., -33.))
BASE = dict(n=REST, open=.35, fat=0., eyes=.62, brow=0., mask=0., tip=((0., 0.),) * 4, tong=.12, tw=(0., 0.), look=(-1.4, .4), fl=(), t=0.)
def figure(**kw):
    p = dict(BASE); p.update(kw); f = Fig(); N = p['n']; o = p['open']
    def S(u, v):                                                   # any point of the cloth, wherever its eight knots are
        a, b = u * u, v * v; w = (-(1 - u) * (1 - v) * (1 + u + v) / 4, (1 - a) * (1 - v) / 2, -(1 + u) * (1 - v) * (1 - u + v) / 4, (1 - b) * (1 + u) / 2, -(1 + u) * (1 + v) * (1 - u - v) / 4, (1 - a) * (1 + v) / 2, -(1 - u) * (1 + v) * (1 + u - v) / 4, (1 - b) * (1 - u) / 2)
        return CX + sum(k * q[0] for k, q in zip(w, N)), min(GROUND + .6, GROUND + sum(k * q[1] for k, q in zip(w, N)))
    C = lambda *L: [S(q[0], q[1]) + tuple(q[2:]) for q in L]; mid = S(.1, 0)
    # the four corners: tufts that flop on their own, like ears above and like feet below
    tips = []
    for k, (u, v) in enumerate(((-1, -1), (1, -1), (1, 1), (-1, 1))):
        a = S(u, v); d = math.hypot(a[0] - mid[0], a[1] - mid[1]) or 1; e = p['tip'][k]; tips.append((a[0] + (a[0] - mid[0]) / d * (11, 13, 11, 11)[k] + e[0], min(GROUND + .5, a[1] + (a[1] - mid[1]) / d * (13, 13, 9, 9)[k] + e[1])))
    edge = [tips[0] + (1,)] + C((-.78, -.95), (-.45, -1.0), (0, -1.02), (.45, -1.0), (.78, -.95)) + [tips[1] + (1,)] + C((.96, -.74), (1.02, -.3), (1.02, .3), (.97, .74)) + [tips[2] + (1,)] + C((.74, 1.), (0, 1.), (-.74, 1.)) + [tips[3] + (1,)] + C((-.96, .74), (-1., .3), (-1., -.3), (-.95, -.74))
    m = ring(edge, 9); L = relief(m, 17); print_ = .10 * (noise(X * .16, Y * .16, 8) - .5)
    f.part(m, CASE, L + .02 + print_)
    # piping all round, and the folds that every corner pulls
    for a, b in ((0, 6), (6, 11), (11, 15)): q = [z[:2] for z in edge[a:b + 1]]; q = [(x + (mid[0] - x) * .045, y + (mid[1] - y) * .05) for x, y in q]; f.stroke(q, CASE[1], .6, m, 60)
    for u, v, L_ in ((1, -1, (((.90, -.82), (.62, -.50)), ((.92, -.66), (.74, -.26)), ((.72, -.86), (.36, -.70)))), (1, 1, (((.90, .84), (.60, .56)), ((.92, .66), (.78, .30)), ((.72, .88), (.34, .76)))), (-1, 1, (((-.70, .90), (-.34, .78)),))):
        for a, b in L_: c = ((a[0] + b[0]) / 2 + .04 * v, (a[1] + b[1]) / 2 - .05 * u); f.stroke(C(a, c, b), CASE[1], .8, m); f.stroke([(x - .9, y - 1.) for x, y in C(a, c, b)], CASE[5], .5, m)
    # a patch where it burst once, and what still gets out of there
    q = S(.60, -.42); f.part(poly([(q[0] - 6.5, q[1] - 5), (q[0] + 5, q[1] - 6.4), (q[0] + 7, q[1] + 4), (q[0] - 5, q[1] + 5.6)]) & m, TICK, .72 + .1 * L, line=CASE[1]); pt = poly([(q[0] - 6.5, q[1] - 5), (q[0] + 5, q[1] - 6.4), (q[0] + 7, q[1] + 4), (q[0] - 5, q[1] + 5.6)]) & m
    for d in (-4, 0, 4): f.stroke([(q[0] + d - .8, q[1] - 6), (q[0] + d + 1, q[1] + 5)], STRIPE[2], .6, pt)
    for a, b in (((-7.6, -2.6), (-4.6, -3)), ((-7, 2), (-4, 1.6)), ((-2, -7.4), (-1.6, -4.4)), ((3, -8), (3.4, -5)), ((5, -2), (8, -2.4)), ((5.4, 1.8), (8.4, 1.4)), ((-2, 3.6), (-1.6, 6.8)), ((3, 3), (3.4, 6))): f.stroke([(q[0] + a[0], q[1] + a[1]), (q[0] + b[0], q[1] + b[1])], SATIN[1], .6, m)
    # a moon and its stars, embroidered by somebody's grandmother
    q = S(.50, .30); mo = (np.hypot(X - q[0], Y - q[1]) < 8.6) & (np.hypot(X - q[0] - 3.8, Y - q[1] + 2.2) >= 7.2) & m; f.part(mo, THREAD, .55 - .06 * (X - q[0]) - .04 * (Y - q[1]) + .3 * ((X + Y).astype(int) % 3 == 0), 0, line=CASE[2]); f.flat((np.abs(X - q[0] + 6) < .8) & (np.abs(Y - q[1] + 1) < .8), CASE[1]); f.stroke([(q[0] - 5, q[1] + 3.6), (q[0] - 3, q[1] + 3)], CASE[1], .6)
    for u, v, r in ((.66, .10, 2.4), (.76, .44, 1.5), (.24, .02, 1.5)): q = S(u, v); f.flat(((np.abs(X - q[0]) + np.abs(Y - q[1])) < r) & m, THREAD[1]); f.flat(np.hypot(X - q[0], Y - q[1]) < r * .45, THREAD[2])
    # the mouth: the open end of the case
    up = [(-1.01, -.30 - .36 * o), (-.78, -.06 - .24 * o), (-.48, .16 - .06 * o), (-.16, .30)]; dn = [(-.16, .32), (-.46, .44 + .12 * o), (-.76, .52 + .24 * o), (-1.01, .56 + .30 * o)]
    if o > .04:
        gm = ring(C((-1.05, -.22 - .36 * o), *up, *dn[1:], (-1.05, .50 + .30 * o)), 9) & grow(m); f.flat(gm, MAW[0]); f.flat(gm & (X > S(-.62, 0)[0]) & (Y > S(-.3, .3)[1]), MAW[1])
    def hem(L, side, lo):                                          # its hem, wide and hemstitched
        q = C(*L); t = [curve(q, z) for z in np.linspace(0, 1, 13)]; out = []
        for j, z in enumerate(t):
            a, b = t[max(0, j - 1)], t[min(12, j + 1)]; d = math.hypot(b[0] - a[0], b[1] - a[1]) or 1; nx, ny = (b[1] - a[1]) / d, -(b[0] - a[0]) / d; w = (7.2 if side > 0 else 6.4) * (1 - .55 * (j / 12.) ** 2); out.append((z[0] + nx * w, z[1] + ny * w))
        P = [tuple(z) for z in t] + out[::-1]; hm = poly(P) & grow(m); f.part(hm, CASE, relief(hm, 4) + lo, line=CASE[1]); mid_ = [((a[0] * .25 + b[0] * .75), (a[1] * .25 + b[1] * .75)) for a, b in zip(t, out)]
        for j in range(24): z = curve(mid_, j / 23.); f.flat((np.abs(X - z[0]) < .7) & (np.abs(Y - z[1]) < .7) & hm, SATIN[2]) if j % 2 else None
        return t
    hem(dn, 1, 0.)
    if o > .04:                                                    # what is inside of it: the other pillow, in its ticking, and it comes out like a tongue
        k = p['tong']; w = p['tw']; T = [S(-.34, .34), S(-.70, .34 + .10 * o), S(-1.0, .42 + .20 * o)]; z = T[-1]; T += [(z[0] - 5 - 13 * k, z[1] + 1.5 + w[1] * .4 + 2 * k), (z[0] - 8 - 21 * k + w[0], min(GROUND - 4, z[1] + 5 + 12 * k + w[1]))]
        tm, q, d = f.limb(T, (3.6, 5.6 + o, 6.6 + 1.5 * o, 7.2 + 1.6 * o, 5.6 + o), TICK, .10, line=MAW[0], n=50); c_ = [curve(T, j / 11.) for j in range(12)]
        for side in (-.62, -.2, .2, .62):
            L_ = [(a[0] + (b[1] - a[1]) / (math.hypot(b[0] - a[0], b[1] - a[1]) or 1) * side * (5.2 + 1.4 * math.sin(math.pi * j / 11.)), a[1] - (b[0] - a[0]) / (math.hypot(b[0] - a[0], b[1] - a[1]) or 1) * side * (5.2 + 1.4 * math.sin(math.pi * j / 11.))) for j, (a, b) in enumerate(zip(c_, c_[1:] + [(2 * c_[-1][0] - c_[-2][0], 2 * c_[-1][1] - c_[-2][1])]))]; f.stroke(L_, STRIPE[1 if abs(side) < .5 else 2], .85 if abs(side) < .5 else .6, tm)
    u_ = hem(up, 1, .14)
    # its teeth: five pearl buttons
    for j in (.4, 2.9, 5.4, 7.8, 10.):
        z = curve([tuple(q) for q in u_], j / 12.); r = 3.3 - .10 * j; f.stroke([(z[0], z[1] - 3), (z[0], z[1])], SATIN[1], .7); f.orb(z[0], z[1] + 1.6, r, r, PEARL, .14); f.flat((np.abs(np.abs(X - z[0]) - 1.) < .5) & (np.abs(Y - z[1] - 1.6) < .5), PEARL[0])
    # two heavy eyes among the folds
    for u, v, w, k in ((-.72, -.52, 6.2, 1), (-.20, -.44, 7.4, -1)):
        q = S(u, v); e = p['eyes']; b = p['brow']; f.flat((np.hypot((X - q[0]) / (w + 1.2), (Y - q[1]) / 5.2) < 1) & m, CASE[2]); so = (np.hypot((X - q[0]) / w, (Y - q[1]) / 4.6) < 1) & m; f.flat(so, MAW[0]); y = q[1] - 4.4 + 7.6 * (1 - e) + b * k * .46 * (X - q[0]); vis = so & (Y > y); hot = np.where(vis, 1.1 - .55 * np.hypot((X - q[0] - p['look'][0]) / w, (Y - q[1] - p['look'][1]) / 4.6), 0)
        f.glow(hot, MOON); f.flat(vis & (np.abs(X - q[0] - p['look'][0]) < 1.1) & (np.abs(Y - q[1] - p['look'][1]) < 3.2), MAW[0]); lid = so & (Y <= y); f.ink(lid, CASE, .74 - .05 * (Y - q[1])); f.stroke([(q[0] - w, q[1] - 4.4 + 7.6 * (1 - e) - b * k * .46 * w), (q[0] + w, q[1] - 4.4 + 7.6 * (1 - e) + b * k * .46 * w)], CASE[0], .8, so)
        f.stroke([(q[0] - w * .8, q[1] + 5.2), (q[0], q[1] + 6.6), (q[0] + w * .9, q[1] + 5.)], CASE[1], .7, m)
    # the sleeping mask, pushed up on its forehead, that does sleep
    d = p['mask']; q = S(-.46, -.86 + d); 
    M = C((-.92, -.98 + d), (-.70, -1.10 + d), (-.44, -1.03 + d), (-.18, -1.12 + d), (.10, -.98 + d), (.10, -.76 + d), (-.12, -.66 + d), (-.36, -.76 + d), (-.46, -.86 + d), (-.56, -.76 + d), (-.80, -.68 + d), (-.95, -.80 + d)); f.stroke(C((.05, -.90 + d), (.45, -.92 + d * .6), (.99, -.70)), SATIN[1], 1.3, m); mm = f.form(M, SATIN, 5, .06)
    for u in (-.74, -.12): f.stroke(C((u - .15, -.90 + d), (u, -.80 + d), (u + .15, -.90 + d)), SATIN[0], .7, mm); [f.stroke(C((u + z, -.84 + d), (u + z * 1.4, -.75 + d)), SATIN[0], .5, mm) for z in (-.10, 0, .10)]
    # down: what it is full of
    for x, y, r, z in (q for q in p['fl'] if q[3] > .3):
        z *= 1.45; x, y = CX + x, min(GROUND - 2, GROUND + y); c, s_ = math.cos(r), math.sin(r); K = [(x + (a * c - b * s_) * z, y + (a * s_ + b * c) * z) for a, b in ((-4.6, .3), (-2.4, -1.7), (1., -2.1), (4., -.6), (2.6, 1.5), (-1., 1.6))]; fm = ring(K, 5); f.part(fm, DOWN, .86 - .10 * ((Y - y) * c - (X - x) * s_) / z, 0, line=DOWN[0]); f.stroke([K[0], (x, y), (x + 3 * c * z, y + 3 * s_ * z)], DOWN[1], .45, fm)
    f.p = p; return f
def push(n, **d):                                                  # the same eight knots with some of them somewhere else: a=(dx, dy)
    n = list(n)
    for k, (x, y) in d.items(): j = int(k[1:]); n[j] = (n[j][0] + x, n[j][1] + y)
    return tuple(n)
def tip_over(n, r, o, d=(0, 0), k=1.): g = about(o, r, d, k); return tuple(g(q) for q in n)
def idle(i):
    t, b, l, l2, l3 = sway(i); u = (t * 2) % 1; k = 1.5 * b
    # one feather that lives on its breath: it goes up when it snores and comes back to be snored at again
    fx = -52 + 4 * math.sin(tau * t - .6); fy = -64 - 13 * math.sin(tau * t)
    return figure(n=push(REST, n0=(-.4 * l, -k * .8), n1=(.8 * l, -2.2 * k), n2=(.5 * l2, -k), n3=(1.5 * k, -.4 * k), n7=(-1. * k, -.5 * k)), open=.35 + .16 * l2, tip=((.9 * l2, 1.3 * l2), (1.2 * l3, 2.4 * l3), (0, 0), (0, 0)), mask=.012 * l2, tong=.12 + .10 * l3, tw=(.5 * l3, .6 * l3),
                  eyes={8: .55, 9: .42, 10: .28, 11: .14, 12: .08, 13: .08, 14: .16, 15: .75, 16: .72}.get(i, .62), look=(-1.4 + (2. if i in (17, 18, 19, 20) else 0), .4), fl=((fx, fy, .5 * math.sin(tau * t + .9), .95),), t=t)
UP = ((-26., -88.), (12., -96.), (47., -72.), (52., -40.), (40., -4.), (14., -1.), (-14., -22.), (-28., -54.))
SLAM = ((-104., -36.), (-62., -45.), (-18., -40.), (-7., -24.), (-13., -5.), (-60., .4), (-103., -5.), (-113., -20.))
AT = steps(BASE, None, dict(n=push(REST, n0=(5, 7), n1=(6, 9), n2=(6, 5), n3=(7, 2), n7=(4, 3)), open=.15, brow=.6, eyes=.5, tip=((3, 3), (3, 4), (0, 0), (0, 0)), tong=.05, fl=((-60, -52, .6, .95),)), dict(n=tip_over(push(REST, n1=(6, 2), n3=(4, 6)), .34, (36, -6), (4, 0)), open=.3, brow=1., eyes=.8, mask=-.02, tip=((6, 1), (5, 6), (0, 0), (2, 6)), fl=((-64, -38, 1., .95),)), dict(n=UP, open=.75, brow=1.3, eyes=1., mask=-.05, tip=((10, 0), (7, 8), (0, 0), (2, 8)), tong=.35, tw=(6, -10), fl=((-66, -20, .8, .95),)),
    dict(n=((-74., -78.), (-30., -98.), (18., -96.), (32., -66.), (16., -40.), (-24., -32.), (-66., -28.), (-82., -52.)), open=1.1, brow=1.5, eyes=1.05, mask=-.10, tip=((12, -8), (14, -2), (12, 4), (10, 2)), tong=.8, tw=(26, -14), fl=((20, -46, .4, .9), (36, -62, 1.5, .8))),
    dict(n=SLAM, open=.55, brow=1.6, eyes=.7, mask=.05, tip=((-7, 3), (6, -10), (4, 0), (-6, 0)), tong=.45, tw=(-6, 4), fl=((-122, -62, .5, 1.1), (-98, -76, -.6, 1.), (-66, -82, .9, 1.15), (-34, -74, -.3, 1.), (-6, -58, .7, .9), (-136, -40, 1.3, .9))),
    dict(n=push(SLAM, n0=(4, -10), n1=(4, -13), n2=(4, -9), n3=(3, -4), n7=(3, -5)), open=.3, brow=1., eyes=.55, mask=0., tip=((3, -5), (2, -4), (0, 0), (0, 0)), tong=.25, tw=(0, 0), fl=((-130, -44, .9, 1.1), (-104, -60, -.2, 1.), (-70, -68, .4, 1.15), (-30, -60, -.7, 1.), (4, -42, 1.1, .9), (-146, -24, .8, .9))),
    dict(n=tip_over(push(REST, n1=(-6, 4), n3=(-3, 4)), .10, (30, -4), (-40, -9)), open=.35, brow=.4, eyes=.7, tip=((4, 4), (4, 6), (2, 4), (2, 4)), fl=((-134, -26, .4, 1.1), (-110, -40, -.7, 1.), (-74, -50, .8, 1.15), (-24, -44, -.2, 1.), (12, -24, .6, .9), (-148, -8, .2, .9))),
    dict(n=push(tip_over(REST, 0., (0, 0), (-16, 0)), n0=(1, 6), n1=(2, 9), n2=(2, 5), n3=(4, 3), n7=(-3, 3)), open=.25, brow=.1, eyes=.5, tip=((-2, 4), (2, 5), (0, 0), (0, 0)), fl=((-140, -8, .1, 1.1), (-114, -20, -.3, 1.), (-78, -30, .4, 1.15), (-12, -24, -.6, 1.), (16, -6, .2, .9))),
    dict(n=push(REST, n0=(-3, -2), n1=(-3, -4), n2=(-2, -2)), open=.32, brow=0., eyes=.6, tip=((0, -2), (0, -3), (0, 0), (0, 0)), fl=((-60, -52, -.3, .95), (-116, -3, 0., 1.), (-80, -10, 0., 1.15), (-4, -4, 0., 1.))))
def attack(i):
    f = idle(0) if i == 0 else figure(**AT[i])
    if i == 4: own, was = f.light.copy(), f.lit.copy(); sweep(f, CX - 18, GROUND - 22, 92, 5.5, 3.75, 20, .8, MOON); f.light[f.solid] = own[f.solid]; f.lit = np.where(f.solid, was, f.lit)
    if i == 5: f.glow(blast(CX - 122, GROUND - 12, 20, 1.05, 3, .8) * (~f.solid), MOON); dust(f, CX - 62, GROUND - 1, 11, 66, 1.15, 3, [CASE[1], CASE[2], CASE[3], CASE[4]])
    if i == 6: dust(f, CX - 62, GROUND - 2, 11, 74, .75, 3, [CASE[1], CASE[2], CASE[3], CASE[4]])
    f.air &= Y < GROUND + 1; f.lit &= Y < GROUND + 1; return f
FLAT = ((-46., -30.), (-2., -31.), (46., -28.), (55., -16.), (49., -4.), (4., .4), (-40., -4.), (-52., -18.))
BIG = ((-46., -76.), (0., -97.), (48., -73.), (66., -38.), (50., -5.), (4., .4), (-40., -5.), (-58., -38.))
CT = steps(BASE, None, dict(n=push(REST, n0=(0, -4), n1=(0, -7), n2=(0, -4), n3=(-3, 0), n7=(3, 0)), open=.7, eyes=.8, mask=-.03, tong=.1), .5, dict(n=FLAT, open=.12, eyes=.12, brow=-.5, mask=.10, tip=((-2, 4), (2, 6), (4, 0), (-4, 0)), tong=.05, fl=((-60, -20, .9, .95),)), dict(n=BIG, open=.55, eyes=1.05, brow=.4, mask=-.05, tip=((-8, -5), (8, -6), (3, 0), (-3, 0)), tong=.35, fl=((-70, -84, .5, 1.), (-34, -106, -.6, 1.1), (34, -108, .7, 1.), (74, -78, -.4, .9))),
    dict(n=push(BIG, n0=(2, 4), n1=(0, 9), n2=(-2, 5), n3=(-5, 1), n7=(5, 1)), open=.35, eyes=.75, brow=.3, tip=((2, 2), (-1, 3), (0, 0), (0, 0)), mask=0., tong=.2, fl=((-78, -92, .1, 1.), (-38, -116, .4, 1.1), (40, -117, -.3, 1.), (82, -84, .6, .9))), dict(n=push(BIG, n0=(0, 1), n1=(0, 3), n2=(0, 2), n3=(-1, 0), n7=(1, 0)), eyes=.5, tip=((-1, 0), (1, -1), (0, 0), (0, 0)), fl=((-83, -82, .7, 1.), (-44, -108, -.2, 1.1), (45, -110, .5, 1.), (86, -74, -.3, .9))), dict(n=push(BIG, n0=(1, 3), n1=(0, 6), n2=(-1, 3), n3=(-3, 0), n7=(3, 0)), eyes=.35, brow=0., fl=((-80, -66, .2, 1.), (-40, -94, .6, 1.1), (42, -96, -.4, 1.), (82, -58, .4, .9))), dict(n=push(BIG, n0=(2, 7), n1=(0, 13), n2=(-3, 7), n3=(-8, 2), n7=(6, 2)), eyes=.5, fl=((-84, -44, .7, 1.), (-46, -76, -.3, 1.1), (47, -78, .6, 1.), (86, -38, -.2, .9))),
    dict(n=push(REST, n0=(0, 5), n1=(0, 7), n2=(0, 4), n3=(4, 1), n7=(-3, 2)), eyes=.55, tip=((0, 3), (0, 4), (0, 0), (0, 0)), fl=((-66, -46, .1, .95), (52, -96, 0., .0))), dict(n=push(REST, n1=(0, -2), n3=(1, 0)), eyes=.6, tip=((0, 0), (0, -1), (0, 0), (0, 0)), open=.36, tong=.13, fl=((-60, -56, .1, .95),)), None)
def cast(i):
    if i in (0, 11): return idle(0)
    f = figure(**CT[i])
    if i == 4: f.glow(blast(CX + 2, GROUND - 46, 78, .8, 5, .92) * (~f.solid), MOON); dust(f, CX, GROUND - 1, 10, 66, 1.1, 4, [CASE[1], CASE[2], CASE[3], CASE[4]])
    if 5 <= i <= 8:                                                # it is the cold side: stars of frost come off it
        for n, (x, y) in enumerate(((-72, -30), (-64, -72), (-22, -112), (30, -104), (70, -66), (78, -22))):
            k = .5 + .5 * math.sin(i * 1.9 + n * 2.1); x, y = CX + x * (1 + .03 * (i - 5)), GROUND + y - 2 * (i - 5); r = 2 + 4.5 * k; f.glow(np.maximum(np.clip(1 - np.abs(X - .5 - round(x)) / r, 0, 1) * (np.abs(Y - .5 - round(y)) < .6), np.clip(1 - np.abs(Y - .5 - round(y)) / r, 0, 1) * (np.abs(X - .5 - round(x)) < .6)) * (~f.solid), MOON)
    f.air &= Y < GROUND + 1; f.lit &= Y < GROUND + 1; return f
HT = steps(BASE, dict(n=((-26., -70.), (12., -80.), (54., -64.), (62., -34.), (52., -5.), (14., .4), (-22., -5.), (-14., -36.)), open=1., eyes=1.15, brow=-1., mask=-.16, tip=((-12, -6), (-6, -9), (4, 0), (-10, 0)), tong=.7, tw=(-6, -8), fl=((-64, -70, .4, 1.), (-52, -88, -.5, .9))), dict(n=((-20., -76.), (22., -83.), (63., -64.), (72., -36.), (62., -6.), (26., -1.), (-8., -8.), (-4., -40.)), open=.9, eyes=1.2, mask=-.22, tip=((-14, 0), (-8, -8), (4, -1), (-12, -3)), fl=((-74, -78, .9, 1.), (-56, -100, 0., .9))), dict(n=((-24., -60.), (16., -70.), (58., -56.), (69., -30.), (61., -5.), (18., .4), (-22., -5.), (-30., -31.)), open=.4, eyes=.9, brow=-.5, mask=.02, tip=((4, 6), (6, 4), (0, 0), (0, 0)), tong=.3, tw=(4, 4), fl=((-80, -66, .3, 1.), (-60, -88, .7, .9))), dict(n=push(tip_over(REST, 0, (0, 0), (8, 0)), n1=(0, 6), n3=(3, 1), n7=(-4, 1)), eyes=.4, brow=.4, open=.25, mask=.04, tip=((-2, 2), (2, 3), (0, 0), (0, 0)), tong=.1, tw=(0, 0), fl=((-76, -52, -.3, 1.), (-64, -70, .2, .9))), dict(n=push(tip_over(REST, 0, (0, 0), (4, 0)), n1=(0, -3), n3=(-1, 0)), eyes=.7, brow=.5, mask=0., tip=((0, -1), (0, -2), (0, 0), (0, 0)), fl=((-68, -44, .4, .95), (-68, -46, 0, 0.))), dict(n=push(REST, n1=(1, 1)), eyes=.62, brow=.2, tip=((0, 0),) * 4, open=.33, fl=((-60, -56, .1, .95),)), None)
def hurt(i): return idle(0) if i == 6 else figure(**HT[i])
def spill(k): return tuple((36 + 7 * j + 9 * math.sin(j * 2.3 + k * .5) * (.4 + .12 * k) + (j % 3 - 1) * 2.6 * k, min(-2, -66 - (9 - 3 * (j % 3)) * k + .95 * k * k + 5 * (j % 2) - 2 * (j % 4)), .9 * math.sin(j * 1.7 + k * .7), .85 + .1 * (j % 3)) for j in range(-3, min(6, -1 + k)))
DT = steps(BASE, dict(HT[0]), dict(HT[1]), dict(n=push(tip_over(REST, 0, (0, 0), (10, 0)), n1=(4, 2), n3=(4, 0)), open=.5, eyes=1.1, brow=-1., mask=-.08, tip=((-3, -2), (-2, -4), (0, 0), (0, 0)), tong=.2, tw=(0, 0), fl=()), dict(n=push(tip_over(REST, 0, (0, 0), (9, 0)), n0=(0, 5), n1=(3, 9), n2=(0, 8), n3=(4, 3)), eyes=1., brow=-.8, mask=.02, tip=((-2, 1), (-1, 3), (0, 0), (0, 0))), dict(n=((-34., -52.), (6., -56.), (48., -44.), (62., -25.), (55., -4.), (12., .4), (-30., -4.), (-40., -28.)), open=.4, eyes=.72, brow=-.6, mask=.08), dict(n=((-35., -45.), (4., -44.), (50., -34.), (65., -20.), (57., -4.), (12., .4), (-31., -4.), (-42., -24.)), open=.3, eyes=.5, mask=.18, tip=((-3, 5), (2, 6), (2, 0), (-2, 0))), dict(n=((-37., -38.), (2., -34.), (52., -26.), (67., -15.), (58., -3.), (12., .4), (-32., -4.), (-44., -20.)), open=.25, eyes=.3, mask=.30, tip=((-4, 7), (3, 8), (3, 0), (-3, 0))), dict(n=((-39., -31.), (1., -25.), (53., -18.), (68., -11.), (59., -2.), (12., .4), (-33., -3.), (-46., -17.)), open=.2, eyes=.12, mask=.42, tong=.05, tip=((-4, 8), (4, 9), (4, 0), (-4, 0))), dict(n=((-40., -28.), (0., -19.), (54., -13.), (69., -8.), (60., -2.), (12., .4), (-34., -3.), (-47., -15.)), eyes=.05, mask=.50), dict(n=((-41., -26.), (0., -16.), (54., -10.), (70., -6.), (60., -1.), (12., .4), (-34., -3.), (-48., -14.))))
def death(i):
    p = dict(DT[min(i, len(DT) - 1)])
    if i > 1: p['fl'] = spill(i - 1)
    if i > 9: p['n'] = push(p['n'], n0=(0, -2 * math.sin(i * 1.2)), n1=(0, -1.5 * math.sin(i * 1.2)))      # asleep, at last
    f = figure(**p); f.gone = {11: .10, 12: .27, 13: .47, 14: .68, 15: .90, 16: 9}.get(i, 0); return f
CLIPS = dict(idle=(idle, 24), attack=(attack, 10), cast=(cast, 12), hurt=(hurt, 7), death=(death, 17)); STRIKES = dict(attack=[5]); VOICE, LIGHT, BITS = 'ooze', MOON, CASE
