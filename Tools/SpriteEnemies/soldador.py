"""Soldador Ciego: he put the mask on for one minute, years ago. The beard has gone on without him."""
import kit; CANVAS = (316, 160, 176, 140); kit.canvas(*CANVAS)
from kit import *
TEAL = ramp('081c28', '12404a', '207066', '45a382', '9cd8a0'); STEEL = ramp('0e1020', '2a3044', '525c70', '8894a2', 'ccd6d8', 'fafcf4'); BEARD = ramp('2c0e18', '6e2418', 'b8491c', 'ea8436', 'ffc472'); GLOVE = ramp('2a1822', '6a463a', 'aa7c56', 'e0b888'); YELLOW = ramp('3a2010', '8a5a14', 'd8a01e', 'ffd848', 'fff4a8'); RUBBER = ramp('0a0910', '20202c', '444456', '74748a'); GLASS = ramp('030a10', '0a2028', '16404a'); PLATE = ramp('0b0c18', '1d2231', '363f52', '5a677c', '8c9aaa', 'd4dcda'); ARC = ramp('0e3a6c', '1f86d0', '58d4f4', 'c8fbff', 'ffffff')
PALETTE = TEAL + STEEL + PLATE + BEARD + GLOVE + YELLOW + RUBBER + GLASS
#  mask: where, turned; lift: how far it is up; cane: hand and tip of the rod he feels his way with; ce: far elbow; ne, nw, ta: near elbow, wrist, where the torch points; fl: its flame; lens: the light behind the glass; pu: where each eye believes it is looking
#  hair: how late the beard comes; tank: the bottles, how they swing; fall: the bottles go down on their side; heap: he is no more than a beard under a mask
BASE = dict(x=0., y=0., lean=0., sq=1., wide=1., mask=(0., 0., 0.), lift=0., cane=(-38., -35., -55., -.5), ce=(-29., -33.), ne=(19., -27.), nw=(2., -22.), ta=2.85, fl=1., lens=.8, pu=((0., .6), (0., -.8)), hair=0., tank=0., fall=0., heap=0., blink=1., f1=(12., 0.), f2=(-9., 0.), t=0., smoulder=1.)
def figure(**kw):
    p = dict(BASE); p.update(kw); f = Fig(); at = bend(p['x'], p['y'], p['lean'], p['sq'], p['wide'], 74.); P = lambda *L: [at(q) for q in L]; F = lambda x, y: (CX + p['x'] + x, min(GROUND + .5, GROUND - p['y'] + y)); tk, hr, t = p['tank'], p['hair'], p['t']
    # the two bottles he carries, taller than he is
    def bottle(L, r, h, R, mark):
        f.form(L((-r, 0), (-r, -h + r * .9), (-r * .62, -h + r * .1), (0, -h - r * .16), (r * .62, -h + r * .1), (r, -h + r * .9), (r, 0), (r * .8, 1.4), (-r * .8, 1.4)), R, 5, .02, .06)
        f.stroke(L((-r + .4, -h + r * 1.2), (0, -h + r * 1.5), (r - .4, -h + r * 1.2)), R[0], .7); f.stroke(L((-r + 1.8, -h * .72), (-r + 1.8, -8)), R[-1], .7); f.form(L((-r * .5, -h + .6), (-r * .5, -h - 4), (r * .5, -h - 4), (r * .5, -h + .6)), STEEL, 2, .04); f.slab(L((-r * .72, -h - 4), (r * .72, -h - 4), (r * .72, -h - 6), (-r * .72, -h - 6)), STEEL, .8, .3)
        if mark: q = L((.4, -h * .52))[0]; f.flat((np.hypot((X - q[0]) / 4., (Y - q[1]) / 4.6) < 1), YELLOW[0]); m = ring([(q[0] - 2, q[1] + 2.4), (q[0] - 1.6, q[1] - .6), (q[0] + .4, q[1] - 3.6), (q[0] + 1, q[1] - .8), (q[0] + 2.2, q[1] + 1), (q[0] + .6, q[1] + 3)]); f.flat(m, BEARD[3])
    fa = p['fall']; o1, o2 = at((25, -8)), at((36, -9)); k = min(1., fa / 1.4); o1, o2 = (o1[0], o1[1] + (GROUND - 8 - o1[1]) * k), (o2[0] + 5 * fa, o2[1] + (GROUND - 19 - o2[1]) * k); r1, r2 = .10 + .02 * tk + fa + .006 * p['lean'], .13 + .03 * tk + fa * .97 + .006 * p['lean']
    Z = lambda o, r: lambda *L: [(o[0] + u * math.cos(r) - v * math.sin(r), min(GROUND + .5, o[1] + u * math.sin(r) + v * math.cos(r))) + tuple(z) for u, v, *z in L]
    T1, T2 = Z(o1, r1), Z(o2, r2); bottle(T2, 5.4, 63, STEEL, 0); bottle(T1, 7.6, 72, YELLOW, 1)
    q = T2((0, -67))[0]; f.orb(q[0] + 3.4, q[1] + 1.4, 3.4, 3.4, STEEL, .26); f.stroke([(q[0] + 3.4, q[1] + 1.6), (q[0] + 4.8, q[1] - .4)], RUBBER[0], .5)
    def boot(q_, lo):
        x, y = F(*q_); f.form([(x + 8, y - 13), (x + 9, y - 3), (x + 9, y + .5, 1), (x - 11, y + .5, 1), (x - 13, y - 3.6), (x - 9, y - 8), (x - 6.6, y - 13)], RUBBER, 4, lo + .06); f.stroke([(x - 11, y - 1), (x + 8.6, y - 1)], RUBBER[0], .8); f.stroke([(x - 9, y - 5.6), (x - 6, y - 6.8)], RUBBER[3], .7)
        h = at((q_[0] * .8 + 2, -20)); f.form([(h[0] - 9, h[1] - 4), (h[0] + 10, h[1] - 4), ((h[0] + x) / 2 + 11, (h[1] + y) / 2 - 3), (x + 9.6, y - 7), (x + 1, y - 5.6), (x - 8, y - 7), ((h[0] + x) / 2 - 10, (h[1] + y) / 2 - 3)], TEAL, 6, lo); f.stroke([(x - 7, y - 9.4), (x + 1, y - 8.2), (x + 9, y - 9.6)], TEAL[1], .7)
    boot(p['f2'], -.16)
    # far arm, and the rod he feels the floor with
    cx, cy, tx, ty = p['cane']; ch, ct = at((cx, cy)), F(tx, ty); s2, e2 = at((-13, -47)), at(p['ce']); L_ = math.hypot(ct[0] - ch[0], ct[1] - ch[1]) or 1; u_ = ((ct[0] - ch[0]) / L_, (ct[1] - ch[1]) / L_); top = (ch[0] - u_[0] * 15, ch[1] - u_[1] * 15)
    f.limb([s2, ((s2[0] + e2[0]) / 2 - 1, (s2[1] + e2[1]) / 2), e2, (e2[0] * .4 + ch[0] * .6, e2[1] * .4 + ch[1] * .6)], (7.6, 7., 6., 5.), TEAL, -.10, n=36)
    m, _, u, d = tube([top, ct], (1.5, 1.4), 30); f.part(m, STEEL, .86 - .3 * d); f.flat(m & (u > .82), BEARD[2]); f.flat(m & (np.abs(u - .8) < .02), RUBBER[0])
    f.form([(ch[0] + 9, ch[1] - 6), (ch[0] + 3, ch[1] - 6.4), (ch[0] - 4, ch[1] - 4), (ch[0] - 5.4, ch[1] + 1), (ch[0] - 2, ch[1] + 5), (ch[0] + 4, ch[1] + 4.6), (ch[0] + 9, ch[1] + 5)], GLOVE, 3, .04); [f.stroke([(ch[0] - 4.6, ch[1] + v), (ch[0] - .6, ch[1] + v - .8)], GLOVE[0], .5) for v in (-1.4, .8, 3)]; f.stroke([(ch[0] + 4.6, ch[1] - 6), (ch[0] + 5, ch[1] + 4.6)], GLOVE[1], .7)
    # a barrel of a man in green canvas
    b = f.form(P((-8, -56), (-20, -48), (-24, -34), (-22, -20), (-12, -12), (4, -10), (18, -14), (25, -26), (25, -41), (17, -53), (5, -58)), TEAL, 13, .03, .10)
    boot(p['f1'], .02); f.form(P((-15, -17), (0, -14), (16, -17), (22, -22), (20, -13), (8, -9), (-6, -9), (-16, -12)), TEAL, 5, .02)
    for L in (((10, -30), (13, -22), (11, -14)), ((20, -44), (15, -40)), ((22, -32), (17, -29)), ((-18, -24), (-10, -19))): f.stroke(P(*L), TEAL[1], .9); f.stroke([(x - .4, y - 1.5) for x, y in P(*L)], TEAL[4], .5)
    for u, v, r in ((16, -24, 1.6), (6, -18, 1.3), (19, -37, 1.2)): q = at((u, v)); f.flat(np.hypot(X - q[0], Y - q[1]) < r, TEAL[0]); f.flat(np.abs(np.hypot(X - q[0], Y - q[1]) - r - .5) < .4, BEARD[1])     # where the sparks have fallen
    f.stroke(P((8, -56), (15, -44), (16, -30), (22, -20)), RUBBER[0], 2.6); f.stroke(P((8, -56), (15, -44), (16, -30), (22, -20)), GLOVE[1], 1.6); q = at((15.6, -36)); f.slab([(q[0] - 3, q[1] - 2.4), (q[0] + 3, q[1] - 2.4), (q[0] + 3, q[1] + 2.4), (q[0] - 3, q[1] + 2.4)], STEEL, .75, .3); f.flat((np.abs(X - q[0]) < 1.2) & (np.abs(Y - q[1]) < 1), RUBBER[0])
    # the beard: all the years are in it
    dk = p['heap']; mx, my, mr = p['mask']; hd = about((-4, -52), mr + .006 * p['lean'], (mx, my)); lf = p['lift']; ne_ = at((-4 + mx, -52 + my)); K = lambda *L: [(ne_[0] + hd(q)[0] + 4 - mx, min(GROUND + .5, ne_[1] + hd(q)[1] + 52 - my)) + tuple(q[2:]) for q in L]
    f.form(K((8, -60), (16, -58), (19, -50), (16, -42), (18, -36, 1), (11, -40), (5, -48)), BEARD, 3, -.16)
    H = lambda *L: [(lambda z, u: (z[0] + (hr * 1.6 + 8 * dk * (q[0] + 14) / 14.) * u ** 1.3, min(GROUND + .5, ne_[1] + (z[1] - ne_[1]) * (1 - .15 * dk))))(K(q)[0], max(0, q[1] + 48) / 42.) + tuple(q[2:]) for q in L]
    br = f.form(H((-29, -54), (-33, -41), (-33, -28), (-31, -15, 1), (-26, -20), (-24, -7, 1), (-18, -14), (-14, -3.4, 1), (-9, -13), (-4, -7, 1), (-2, -18), (2, -30), (7, -44), (5, -56)), BEARD, 8, .06, .10, 5)
    for L, c in ((((-26, -46), (-29, -32), (-29, -20)), 1), (((-18, -44), (-22, -28), (-22, -13)), 1), (((-10, -44), (-14, -28), (-14, -9)), 1), (((-2, -44), (-6, -30), (-5, -12)), 1), (((-23, -44), (-26, -30), (-25.6, -19)), 4), (((-14, -44), (-18, -28), (-17.6, -14)), 4), (((-6, -44), (-10, -30), (-9.6, -15)), 4)): f.stroke(H(*L), BEARD[c], .7 if c == 1 else .55, br)
    if dk > .1:                                                    # with nobody to hold it up, it is everywhere
        g = lambda *L: [F(-14 + u * dk, v * dk) + tuple(z) for u, v, *z in L]; q = f.form(g((-40, .5, 1), (-31, -3), (-36, -6, 1), (-22, -8), (-14, -13), (6, -14), (20, -9), (33, -7, 1), (27, -3), (38, .5, 1)), BEARD, 6, .06, .1, 5)
        for u in (-27, -20, -13, 9, 16, 24): f.stroke(g((u * .6, -11), (u * .9, -6), (u * 1.2, -1)), BEARD[1 if u % 2 else 4], .7, q)
    # the mask
    def visor(k, up, lens):                                       # k: its size; up: how far it has turned on its hinge
        O = about((8, -70), up * 1.15, (0, -3 * up), k); V = lambda *L: K(*[O(q) for q in L])
        m = f.form(V((-32, -80), (-23, -89), (-6, -91), (8, -86), (15, -73), (13.4, -60), (5, -55), (1, -46, 1), (-9, -40.6, 1), (-25, -41.6, 1), (-31, -51), (-34, -66)), PLATE, 9, .05, .08, 1)
        f.stroke(V((-3, -90), (-1, -76), (1, -60), (-1, -46)), PLATE[0], .8, m); f.stroke(V((-1.4, -89), (.6, -76), (2.6, -60)), PLATE[4], .5, m); f.stroke(V((-31, -52), (-20, -49), (-2, -51)), PLATE[0], .8, m); f.stroke(V((-30, -50.4), (-20, -47.4), (-2, -49.4)), PLATE[4], .5, m)
        for L in (((-26, -49), (-22, -46)), ((8, -84), (11, -77)), ((-14, -87), (-9, -89))): f.stroke(V(*L), PLATE[5], .7, m)
        for u, v, r in ((9, -60, 2.6), (-24, -83, 1.8), (-17, -45.6, 1.7)): q = V((u, v))[0]; f.flat((np.hypot(X - q[0], (Y - q[1]) * 1.3) < r) & m & (BAYER < .6), BEARD[1])      # rust
        fr = f.form(V((-32, -76, 1), (-5, -79, 1), (-3, -61, 1), (-31, -57, 1)), PLATE, 2, .22); g = poly(V((-29.6, -73), (-7.4, -75.6), (-5.6, -63.2), (-28.8, -60))); f.flat(g, GLASS[0]); f.ink(g, GLASS, .2 + .8 * (relief(g, 5) - .3), .6)
        for u, v in ((-30.6, -75), (-6, -77.4), (-4.4, -62.4), (-29.8, -58.4)): q = V((u, v))[0]; f.flat((np.abs(X - q[0]) < .7) & (np.abs(Y - q[1]) < .7), PLATE[0])
        if lens > .05:
            for (u, r), (a, b_) in zip(((-22.6, 3.6), (-12.4, 4.2)), p['pu']): q = V((u + a * 2.2, -67.6 + b_ * 1.6))[0]; o = p.get('blink', 1.); d = np.hypot((X - q[0]) / r, (Y - q[1]) / (r * max(.2, o))); f.glow(np.where(g, np.clip(1.15 - d, 0, 1) * lens * 1.15, 0), ARC); f.flat(g & (np.hypot(X - q[0] + .2, Y - q[1]) < 1.1) & (o > .5) & (lens < 1.1), GLASS[0])
        f.stroke(V((-27, -63), (-22, -72.6)), STEEL[4], .55, g & ~f.lit); q = V((8, -70))[0]; f.orb(q[0], q[1], 4.2 * k, 4.2 * k, YELLOW, .06); f.stroke([(q[0] - 1.6, q[1] + 1.2), (q[0] + 1.6, q[1] - 1.2)], YELLOW[0], .6)
        for j in range(4): f.flat(poly(V((-24 + j * 6.4, -86.6 - .5 * j), (-21 + j * 6.4, -87 - .5 * j), (-23.6 + j * 6.4, -81 - .4 * j), (-26.6 + j * 6.4, -80.6 - .4 * j))) & m, YELLOW[2])
    if lf > .05: visor(.84, 0., p['lens'] * (1 if lf > .5 else .4))
    visor(1., lf, p['lens'] if lf <= .05 else 0.)
    # the hose, the near arm and the torch, that is always too close to the beard
    s1, e1, w = at((13, -46)), at(p['ne']), at(p['nw']); a = p['ta']; c, s = math.cos(a), math.sin(a); V = lambda *L: [(w[0] + u * c + v * s, w[1] + u * s - v * c) + tuple(z) for u, v, *z in L]; q0 = T1((3.6, -74))[0]
    f.limb([q0, (q0[0] + 13, q0[1] + 6), at((46 + 2 * tk + 12 * fa, -42 + 14 * fa)), at((40 + tk, -12)), at((26, -7)), at((17, -14)), V((-9, 0))[0]], (1.7, 1.7, 1.7), BEARD, -.12, n=80)
    f.slab(V((-10, -2), (8, -2), (8, 2), (-10, 2)), YELLOW, .5, 0, .4); f.limb(V((8, 0), (15, .6), (19, -2.6)), (1.4, 1.2, 1.5), YELLOW, .16, n=20); q = V((-2, 2.6))[0]; f.orb(q[0], q[1], 2.2, 2., STEEL, .16)
    f.limb([s1, ((s1[0] + e1[0]) / 2 + 1.6, (s1[1] + e1[1]) / 2 - 1), e1, (e1[0] * .45 + w[0] * .55, e1[1] * .45 + w[1] * .55)], (8.6, 8.2, 7., 5.6), TEAL, .08, lambda q, d: .10 * (noise(X * .3, Y * .3, 4) - .5), n=44); f.stroke([((s1[0] + e1[0]) / 2 + 4, (s1[1] + e1[1]) / 2 + 1), (e1[0] - 1, e1[1] - 4)], TEAL[1], .8); g = math.atan2(w[1] - e1[1], w[0] - e1[0]); G_ = lambda *L: [(w[0] + u * math.cos(g) - v * math.sin(g), w[1] + u * math.sin(g) + v * math.cos(g)) + tuple(z) for u, v, *z in L]
    f.form(G_((-13, -7.4, 1), (-5, -4.6), (1, -5), (5, -3), (5.4, 2.6), (1, 5), (-5, 4.6), (-13, 7, 1), (-11, 0)), GLOVE, 3, .10); f.stroke(G_((-6, -4.6), (-5, 0), (-6, 4.6)), GLOVE[1], .7); [f.stroke(G_((.6, v), (5, v + .3)), GLOVE[0], .5) for v in (-1.8, .4, 2.4)]
    q = V((20, -3.6))[0]; k = p['fl']; p['tip'] = q
    if k > .05: an = a - .22; j = jet(q[0], q[1], an, 9 + 5 * k, 2.6, t, heat=1.2, root=.8); f.glow(j, ARC); f.glow(np.clip(1.2 - np.hypot(X - q[0], Y - q[1]) / 2.6, 0, 1), ARC)
    if p['smoulder']: q = H((-24, -8))[0]; f.glow(np.where(br, np.clip(1 - np.hypot((X - q[0]) / 3.4, (Y - q[1]) / 4.4), 0, 1) * (.8 + .25 * math.sin(tau * 3 * t)), 0), FIRE); f.smoke([(q[0] - 10 - 1.2 * j + 1.6 * math.sin(j * 1.3 + tau * t), q[1] - 6 - 6 * ((j * .33 + t) % 1) * 3, 2.6 - 1.4 * ((j * .33 + t) % 1), 1.2) for j in range(3)], RUBBER[1:], seed=2)
    f.p = p; return f
CANE = {0: (-55, -.5), 1: (-55, -.5), 2: (-55, -.5), 3: (-55, -.5), 4: (-54, -3), 5: (-51, -5), 6: (-47, -4), 7: (-45, -.5), 8: (-45, -.5), 9: (-45, -3), 10: (-45, -.5), 11: (-45, -.5), 12: (-45, -.5), 13: (-46, -4), 14: (-51, -7), 15: (-56, -6), 16: (-60, -3), 17: (-61, -.5), 18: (-61, -.5), 19: (-61, -3), 20: (-61, -.5), 21: (-60, -2.6), 22: (-57, -2.6), 23: (-55.4, -1.4)}
def idle(i):
    t, b, l, l2, l3 = sway(i); c = CANE[i]; tap = i in (7, 10, 17, 20)                                       # toc, toc: here there is nobody; toc, toc: here neither
    return figure(t=t, sq=1 + .012 * b, lean=-.7 * l, mask=(-.5 * l2, .5 * l2 + (.8 if tap else 0), .03 * l2 + (.05 if i in (8, 9, 10, 11, 12) else -.05 if i in (18, 19, 20, 21) else 0)), cane=(-38 + (c[0] + 55) * .28, -35 + .5 * l + .3 * c[1], *c), ce=(-29 + (c[0] + 55) * .1, -33 + .5 * l), ne=(19 + .4 * l, -27 - .5 * b), nw=(2 - .5 * l2, -22 - .7 * l2), ta=2.85 + .05 * l3, fl=1 + .25 * math.sin(tau * 5 * t), lens=.8 + .06 * math.sin(tau * 3 * t),
        pu=((math.sin(tau * t), .6 * math.cos(tau * 2 * t)), (-math.sin(tau * (t - .22)), -.8 * math.cos(tau * (t - .1)))), hair=1.1 * l3, tank=1. * l3, blink={13: .55, 14: .1, 15: .6}.get(i, 1.))
AT = steps(BASE, None, dict(x=3, lean=4, sq=.95, mask=(1, 1, -.06), nw=(9, -27), ne=(22, -30), ta=2.95, fl=1.6, cane=(-33, -36, -47, -.5), pu=((-1, .3), (-1, .3)), hair=-1, tank=1), dict(x=6, lean=9, sq=.92, mask=(3, 1, .10), ne=(29, -38), nw=(38, -30), ta=-.12, fl=2.4, cane=(-31, -38, -44, -.5), ce=(-26, -34), pu=((1.6, 0), (1.3, 0)), hair=2, tank=3), dict(x=9, lean=13, sq=.87, mask=(1, 2, -.12), ne=(33, -42), nw=(25, -30), ta=3.0, fl=.5, lens=1.1, cane=(-32, -38, -42, -.5), pu=((-1.4, .3), (-1.2, .3)), hair=-3, tank=5),
    dict(x=-9, lean=-9, sq=1.03, wide=.98, mask=(-2, 0, .06), ne=(8, -34), nw=(-19, -35), ta=3.06, fl=2.6, cane=(-33, -28, -47, -.5), ce=(-29, -36), hair=5, tank=-4, f1=(17, -4), f2=(-19, -4)), dict(x=-20, lean=-17, sq=.90, wide=1.04, mask=(-1, 2, -.02), ne=(1, -36), nw=(-28, -37), ta=3.12, fl=3., lens=1.3, cane=(-30, -22, -40, -.5), ce=(-29, -36), hair=3, tank=-6, f1=(20, 0), f2=(-20, 0)), dict(x=-21, lean=-15, sq=.92, nw=(-27, -38), ta=3.05, fl=3., lens=1.2, hair=-1, tank=-3, cane=(-30, -22, -40, -.5)),
    dict(x=-14, lean=-8, sq=.96, wide=1., mask=(0, 1, -.02), ne=(10, -32), nw=(-14, -31), ta=2.95, fl=1.4, lens=.9, cane=(-34, -28, -44, -.5), ce=(-29, -36), hair=-2, tank=2, f1=(18, -2), f2=(-15, 0)), dict(x=-6, lean=-2, sq=.98, mask=(0, 0, .02), ne=(17, -29), nw=(-3, -25), ta=2.88, fl=1., cane=(-37, -36, -56, -.5), ce=(-29, -34), hair=1, tank=1, f1=(14, 0), f2=(-11, -2), pu=((-.6, .5), (-.4, -.6))), dict(x=-1, lean=0, sq=1., mask=(0, 0, 0.), ne=(19, -27), nw=(1, -22), cane=(-38, -35, -55, -.5), hair=.3, tank=0, f1=(12, 0), f2=(-9, 0), pu=((-.2, .6), (-.1, -.8)), lens=.8))
def attack(i):
    if i == 0: return idle(0)
    f = figure(**{**AT[i], 't': i / 10}); x, y = f.p['tip']; out = ~f.solid
    if i == 3: f.glow(np.clip(1 - np.hypot(X - x, Y - y) / 11, 0, 1) * .8 * out, ARC); sparks(f, [(x + 13 * math.cos(j * 1.25), y + 12 * math.sin(j * 1.25), 1.2) for j in range(5)], ARC)
    if i == 4: f.glow(jet(x, y, 3.05, 30, 9, .4, heat=1.15) * out, ARC)
    if i in (5, 6):
        k = 1. if i == 5 else .72; f.glow(jet(x, y, 3.16, 74 * k + 6, 21 * k, i * .37, heat=1.25, root=.2) * out, ARC); f.glow(blast(x - 72 * k, y + 2, 21 * k, 1.05 * k, 3 + i) * out, ARC)
        sparks(f, [(x - 62 * k + (26 + 6 * (j % 4)) * math.cos(j * .83 + i), min(GROUND - 1, y + 4 + (24 + 7 * (j % 3)) * math.sin(j * .83 + i) + (8 if i == 6 else 0)), 1.5 if j % 2 else 1.) for j in range(13)], FIRE)
    if i == 7: sparks(f, [(x - 46 + 40 * math.cos(j * 1.3), GROUND - 1 - (j * 5) % 9, .9) for j in range(8)], FIRE); f.smoke([(x - 20 - 13 * j, y - 5 - 3 * j, 5.4 - .8 * j, 1.) for j in range(4)], RUBBER[1:], seed=4)
    return f
CT = steps(BASE, None, dict(lean=1, sq=.98, mask=(0, 1, -.10), fl=.5, nw=(4, -20), pu=((0, .8), (0, .8)), hair=-.6), dict(lean=5, sq=1.02, mask=(2, -1, .20), lift=.45, fl=.2, nw=(7, -20), ne=(22, -28), hair=2, tank=2), dict(lean=7, sq=1.03, mask=(3, -1, .22), lift=1., fl=0., lens=.9, pu=((-.6, -.8), (.8, -.8)), hair=.5, tank=1), dict(lean=6, mask=(3, -1, .16), lift=1.06, blink=.12, hair=-.5), dict(lean=5, mask=(2, 0, .12), lift=.98, blink=1., pu=((-1.2, 0), (-1., 0))), dict(lean=-6, sq=.90, wide=1.04, mask=(-2, 3, -.14), lift=0., lens=1.4, pu=((0, 0), (0, 0)), hair=-4, tank=-3, cane=(-38, -33, -55, -.5)), dict(lean=-4, sq=.93, mask=(-1, 2, -.08), hair=3, tank=2, lens=1.3), dict(lean=-2, sq=.97, wide=1.02, mask=(-1, 1, -.04), hair=1, tank=0, lens=1.15),
    dict(lean=-1, sq=1., wide=1., mask=(0, 0, 0.), hair=-1, lens=1., fl=.4, nw=(4, -21), ne=(20, -27)), dict(lean=0, fl=.9, hair=0, lens=.85, nw=(2, -22), ne=(19, -27), pu=((0, .5), (0, -.5))), None)
def cast(i):
    if i in (0, 11): return idle(0)
    f = figure(**{**CT[i], 't': i / 12}); out = ~f.solid; x, y = CX - 16, GROUND - 54
    if i in (3, 4, 5): sparks(f, [(CX - 28 + 20 * math.cos(j * 1.1 + i), GROUND - 80 + 15 * math.sin(j * 1.9 + i), .9) for j in range(5)], ARC)
    if i in (6, 7, 8):
        R, k = {6: (56, 1.7), 7: (72, 1.4), 8: (78, .9)}[i]; an = np.arctan2(Y - y, X - x); d = np.hypot(X - x, Y - y) / R; ray = np.abs(np.sin(an * 5.5 + .4 + i * .13)) ** (1.2 + 1.3 * (i - 6)); w = .62 + .38 * noise(np.cos(an) * 5 + 9, np.sin(an) * 5 + i, 8)
        f.glow(np.where(Y < GROUND, k * np.clip(1.12 - d / (w * (.42 + .58 * ray)), 0, 1) ** .8, 0) * out, ARC); sparks(f, [(x + (R + 6) * math.cos(j * .66 + i * .2), min(GROUND - 1, y + (R + 4) * math.sin(j * .66 + i * .2)), 1.6 - .2 * (i - 6)) for j in range(10)], ARC)
    if i == 9: sparks(f, [(x + (62 + 3 * (j % 3)) * math.cos(j * .66 + 2), min(GROUND - 1, y + 58 * math.sin(j * .66 + 2)), .8) for j in range(10)], ARC)
    return f
HT = steps(BASE, dict(x=7, lean=13, sq=.95, mask=(3, -2, .50), ne=(24, -36), nw=(15, -40), ta=2.2, fl=.5, cane=(-38, -50, -62, -28), ce=(-29, -48), pu=((1.6, 1), (-1.6, -1)), lens=1.1, hair=-5, tank=7, f2=(-13, -5)), dict(x=11, lean=17, sq=.93, mask=(4, -1, .62), nw=(17, -46), ta=1.9, cane=(-36, -56, -66, -42), hair=-6, tank=9, f2=(-10, -8), f1=(15, 0)), dict(x=9, lean=8, sq=.95, mask=(2, 0, .26), nw=(9, -34), ne=(22, -32), ta=2.6, cane=(-37, -46, -60, -18), ce=(-29, -42), hair=2, tank=2, f2=(-8, 0)), dict(x=6, lean=2, sq=.96, mask=(0, 1, -.10), nw=(4, -26), ta=2.8, fl=.8, cane=(-38, -38, -55, -.5), ce=(-29, -35), hair=2, tank=-2, lens=.8, pu=((.6, .6), (-.6, -.6)), f1=(13, 0)), dict(x=3, lean=1, sq=.99, mask=(0, 0, .03), nw=(2, -23), ne=(19, -28), cane=(-38, -36, -55, -.5), hair=-1, tank=0), dict(x=1, lean=0, sq=1., mask=(0, 0, 0.), hair=0, ne=(19, -27)), None)
def hurt(i): return idle(0) if i == 6 else figure(**{**HT[i], 't': i / 7})
DT = steps(BASE, dict(HT[0]), dict(HT[1]), dict(x=10, lean=9, sq=.95, mask=(2, 0, .24), nw=(10, -30), ne=(22, -30), ta=2.5, fl=.7, cane=(-37, -44, -62, -12), ce=(-29, -40), hair=2, tank=4, f2=(-8, 0), f1=(14, 0)), dict(x=9, lean=3, sq=.96, mask=(0, 1, -.06), nw=(6, -24), ta=2.7, fl=.3, cane=(-38, -36, -58, -.5), ce=(-29, -34), tank=8, lens=.7, pu=((-1.4, .8), (1.6, -.8)), hair=1), dict(x=8, lean=-2, sq=.88, wide=1.04, mask=(-1, 2, -.12), fl=0., smoulder=0., fall=.30, tank=6, cane=(-38, -36, -64, -.5), lens=.62, blink=.6, hair=0), dict(x=6, lean=-4, sq=.72, wide=1.10, mask=(-2, 4, -.05), fall=.86, tank=0, heap=.3, cane=(-42, -24, -70, -.5), ce=(-32, -26), nw=(4, -18), ne=(20, -22), blink=.4), dict(x=4, lean=-5, sq=.52, wide=1.16, mask=(-3, 7, .04), fall=1.40, heap=.6, cane=(-48, -10, -78, -.5), ce=(-34, -16), nw=(0, -12), blink=.8, lens=.5, pu=((-1.6, 1), (1.8, -1)), f1=(16, 0), f2=(-13, 0)), dict(x=3, lean=-4, sq=.36, wide=1.24, mask=(-3, 11, -.10), fall=1.47, heap=1., cane=(-52, -7, -82, -.5), ce=(-38, -10), nw=(0, -10), ne=(18, -14), blink=1.), dict(sq=.30, mask=(-3, 14, .05), lens=.42), dict(mask=(-3, 16, 0.), lens=.36, blink=.35), dict(lens=.30, blink=.9), dict(lens=.26, blink=.2), dict(lens=0.))
def death(i):
    f = figure(**{**DT[min(i, len(DT) - 1)], 't': i / 17})
    if i in (3, 4): f.smoke([(f.p['tip'][0] - 3 - 2 * j, f.p['tip'][1] - 5 - 6 * j - 3 * (i - 3), 3.6 - .5 * j, 1.1) for j in range(4)], RUBBER[1:], seed=i)
    if i in (6, 7): dust(f, CX + (60 if i == 6 else -20), GROUND - 1, 8, 32, .95 if i == 6 else .8, 3); sparks(f, [(CX - 14 + (18 + 5 * i) * math.cos(j * .7 + 3.2), GROUND - 6 + 20 * math.sin(j * .7 + 3.2), 1.2) for j in range(5)] if i == 7 else [], ARC)
    f.gone = {11: .10, 12: .27, 13: .47, 14: .68, 15: .90, 16: 9}.get(i, 0); return f
CLIPS = dict(idle=(idle, 24), attack=(attack, 10), cast=(cast, 12), hurt=(hurt, 7), death=(death, 17)); STRIKES = dict(attack=[5]); VOICE, LIGHT, BITS = 'tinkerer', ARC, STEEL
