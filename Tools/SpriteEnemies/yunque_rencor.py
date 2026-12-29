"""Yunque Rencoroso: it has kept the count of every blow, on the stump that carries it. The horn is a nose somebody has broken more than once."""
import kit; CANVAS = (284, 206, 176, 186); kit.canvas(*CANVAS)
from kit import *
STEEL = ramp('100d20', '2c2648', '524a7a', '847cae', 'bdb6da', 'f4f0fc'); BARK = ramp('1e0d0e', '45221a', '774220', 'a8682c', 'd29a48'); CUT = ramp('6e3a1c', 'b87a38', 'e6b868', 'fbe4a8'); HOOP = ramp('140e14', '3e2e34', '78605c', 'b8a08c'); BRUISE = ramp('2e0c34', '641c56', 'a83a72', 'e8789a'); PLASTER = ramp('8a4c3c', 'd89268', 'f8cc9c', 'fff0d4'); TOOTH = ramp('6a6480', 'b4b0c4', 'eeecee', 'ffffff'); PIT = ramp('07050d', '181024'); LAMP = ramp('5a1c06', 'e07010', 'ffd23c', 'fffbd8'); MOSS = ramp('16301e', '3a6a2c', '7ea63c')
PALETTE = STEEL + BARK + CUT + HOOP + BRUISE + PLASTER + TOOTH + PIT + MOSS
#  x..wide: the stump; ax, ay, ar: where the anvil is, from its seat; aq: how much it is flattened; feet: its four roots (far left, far right, near left, near right); jaw: the arch of its base; horn: what the horn has come off (x, y, turn); stick: the hammer it keeps in the hole; crack
BASE = dict(x=0., y=0., lean=0., sq=1., wide=1., ax=0., ay=0., ar=0., aq=1., feet=((0., 0.),) * 4, jaw=.3, eyes=.9, brow=.6, look=(-1.4, .5), stick=0., horn=(0., 0., 0.), crack=0., moss=0.)
def figure(**kw):
    p = dict(BASE); p.update(kw); f = Fig(); at0 = bend(p['x'], p['y'], p['lean'], p['sq'], p['wide'], tall=37); at = lambda q: at0((q[0], q[1] * .90) + tuple(q[2:])); P = lambda *L: [at(q) for q in L]; fl = bend(p['x'])
    a, b = at((0, -37)), at((0, -28)); tilt = .8 * math.atan2(a[0] - b[0], b[1] - a[1]) + p['ar']; ca, sa = math.cos(tilt), math.sin(tilt); ox, oy = a[0] + p['ax'], a[1] - p['ay'] - 11 * abs(sa) * (abs(p['ay']) < 12); aq = p['aq']
    A = lambda q: (ox + q[0] / aq ** .5 * ca - q[1] * aq * sa, oy + q[0] / aq ** .5 * sa + q[1] * aq * ca) + tuple(q[2:]); K = lambda *L: [A(q) for q in L]; ux, uy = (X - ox) * ca + (Y - oy) * sa, -(X - ox) * sa + (Y - oy) * ca
    # roots: it had never needed them for walking
    def root(x0, x1, d, lo):
        s = 1 if x1 > 0 else -1; q = [at((x0, -19)), at((x0 + s * 4, -13)), fl((x1 - s * 1 + d[0], -8 - d[1])), fl((x1 + s * 3 + d[0], -2.6 - d[1])), fl((x1 + s * 11 + d[0], min(-1, -1 - d[1])))]
        f.limb([fl((x1 + s * 1 + d[0], -4 - d[1])), fl((x1 - s * 5 + d[0], -1.8 - d[1])), fl((x1 - s * 9 + d[0], -.8 - d[1]))], (3, 2.4, 1.2), BARK, lo - .06, n=20); f.limb(q, (7, 6, 4.6, 3.6, 1.5), BARK, lo, lambda t, r: .16 * np.sin(t * 5 + r * 9), n=40)
    root(-12, -19, p['feet'][0], -.18); root(12, 20, p['feet'][1], -.24)
    # the stump, its bark, and the cut above
    B = P((-20.5, -37), (-21.5, -26), (-20, -17), (-13, -10), (0, -8), (13, -10), (20, -17), (21.5, -26), (20.5, -37)); m = ring([(*B[0], 1), *B[1:-1], (*B[-1], 1)]); sx = X - at((0, -24))[0]; f.part(m, BARK, relief(m, 9) - .02 + .30 * (noise(sx * .42 + 2 * noise(Y * .12, X * 0, 4), Y * .09, 5) - .5) - .16 * (noise(sx * .62 + 9, Y * .16, 6) > .70))
    root(-13, -15, p['feet'][2], .04); root(11, 13, p['feet'][3], -.04)
    c = at((0, -37.4)); e = np.hypot((X - c[0]) / (21.4 * p['wide']), (Y - c[1]) / 5.4); f.part(e < 1, CUT, .74 + .10 * np.sin(e * 21) - .12 * (X > c[0] + 9)); f.stroke(P((-20, -38), (-8, -33), (8, -33), (20, -38)), BARK[4], .8)
    # what it has scored on the stump: every blow, in fives
    for k, (x, y) in enumerate(((-15, -29), (-4, -29.6), (7, -29), (-10, -20.4), (1, -20.8))):
        for j in range(4 if k < 4 else 3): f.stroke(P((x + j * 2.1, y - 2.8 + .3 * (j % 2)), (x + j * 2.1 + .3, y + 3)), CUT[2], .55)
        if k < 4: f.stroke(P((x - 1.6, y + 2), (x + 8, y - 1.8)), CUT[3], .55)
    w = m & f.solid & (noise(sx * .3 + 4, Y * .3, 11) + .035 * (sx - 12) - .03 * np.abs(Y - at((0, -31))[1]) > .52) & (f.rgb[..., 1] > f.rgb[..., 2]); f.ink(w, MOSS, relief(m, 9) + .1 + .3 * (noise(X * .5, Y * .5, 3) - .5))
    # the hammer that broke on it: it keeps it in the hole, as a feather
    s = p['stick']; q = A((27, -47)); c, z = math.cos(tilt + .34 + s), math.sin(tilt + .34 + s); J = lambda x, y: (q[0] + x * c - (y + 3.6) * z, q[1] + x * z + (y + 3.6) * c)
    f.limb([J(0, 1), J(.6, -8), J(0, -19)], (2.2, 1.9, 2.1), CUT, -.08, n=24); m = f.form([J(-10.4, -17) + (1,), J(-11, -24.6) + (1,), J(-4, -26), J(4, -24.4), (*J(9, -28.6), 1), (*J(11.4, -19.6), 1), J(4, -17), J(-3, -16)], HOOP, 3, .10, .2); f.stroke([J(-10, -23.8), J(-4, -25), J(3, -23.6)], HOOP[3], .6, m); f.stroke([J(1, -25), J(-.8, -22), J(1.6, -19.6), J(.2, -16.6)], PIT[0], .7, m)
    # the horn: a cone that ends in a point, with the bend of an old break
    hx_, hy, hr = p['horn']; H_ = about((-24, -36), hr, (hx_, hy)); worn = .20 * (noise(ux * .20, uy * .5, 7) - .5); hc = lambda m: None
    N = ((-14, -47.4, 1), (-26, -47.6), (-36, -49.4), (-45, -49), (-56, -52, 1), (-50, -45), (-42, -39.4), (-32, -34), (-22, -30.6), (-13, -29, 1)); drop = min(0, GROUND - max(A(H_(q))[1] for q in N)); A0 = A; A = lambda q: (lambda z: (z[0], z[1] + drop) + tuple(z[2:]))(A0(q))
    m = ring([A(H_(q)) for q in ((-14, -47.4, 1), (-26, -47.6), (-36, -49.4), (-45, -49), (-56, -52, 1), (-50, -45), (-42, -39.4), (-32, -34), (-22, -30.6), (-13, -29, 1))]); f.part(m, STEEL, relief(m, 8) + worn - .02); f.stroke([A(H_(q)) for q in ((-15, -45.4), (-26, -45.4), (-36, -47), (-46, -47))], STEEL[5], .7, m); f.stroke([A(H_(q)) for q in ((-35, -48), (-33.6, -43), (-35.4, -38))], STEEL[1], .7, m)
    m = f.form([A(H_(q)) for q in ((-33, -49, 1), (-28.6, -48.6, 1), (-26.6, -34, 1), (-31, -34, 1))], PLASTER, 3, .06); [f.flat(np.hypot(X - A(H_(q))[0], Y - A(H_(q))[1]) < .7, PLASTER[1]) for q in ((-30.4, -45), (-29, -41.6), (-30, -38))]
    A = A0
    # its body, from the table down to the feet, all of one piece
    m = ring(K((-19, -46, 1), (-20, -34), (-19, -25), (-15.6, -18), (-18, -12.6), (-27, -8.4), (-29, -5), (-29, 1, 1), (-14, 1.4, 1), (14, 1.4, 1), (30, 1, 1), (30, -5), (28, -8.4), (19, -12.6), (16.6, -18), (20, -25), (24, -32), (33, -39), (40, -46, 1))); f.part(m, STEEL, relief(m, 9) + worn + .03 - .14 * (ux > 12)); body = m
    f.stroke(K((-27.4, -6.6), (-18, -10.6), (-14.6, -15.6)), STEEL[5], .6, m); f.stroke(K((26, -7), (19, -10.4), (14.6, -15.4)), STEEL[2], .6, m)
    # table: what they have been hitting
    T = K((-21, -50.6, 1), (-20, -54, 1), (42, -54, 1), (44, -50.6, 1), (43.4, -43, 1), (-20.4, -43, 1)); m0 = m = ring(T); f.part(m, STEEL, .60 + worn - .010 * (ux - 6) - .05 * (uy + 47)); m = f.slab(K((-21, -50.8), (-18, -54.6), (41, -54.6), (44, -50.8)), STEEL, .90, .2, line=STEEL[1]); f.stroke(K((-20, -49), (42.6, -49)), STEEL[5], .5, m0)
    for x, y, w in ((-9, -47.4, 2.6), (3, -46, 3.4), (15, -47.8, 2.4), (22, -45.6, 2), (36, -47, 3)): f.stroke(K((x - w, y - .6), (x, y + 1.2), (x + w, y - .4)), STEEL[1], .7); f.stroke(K((x - w * .7, y + 1.4), (x + w * .4, y + 2.2)), STEEL[4], .5)
    # a bump of a blow that did hurt, with its cross of plaster
    q = A((4, -54)); m = f.form([(q[0] - 10, q[1] + 1.6), (q[0] - 7.6, q[1] - 5), (q[0] - .4, q[1] - 9.6), (q[0] + 7, q[1] - 5.4), (q[0] + 10, q[1] + 1.6)], BRUISE, 5, .16)
    for g in (.7, -.8): L = [(q[0] + math.cos(g) * k - 1, q[1] - 4.4 + math.sin(g) * k) for k in (-5.4, 5.4)]; f.part(tube(L, (1.7, 1.7), 14)[0] & (Y < q[1] + 1.6), PLASTER, .74 - .1 * (g < 0))
    # the mouth: the arch of the base, turned down for good
    j = p['jaw']; m = ring(K((-17, 1.8, 1), (-13, -5 - 2.4 * j), (-6, -8.6 - 4 * j), (3, -9 - 4 * j), (11, -6.4 - 3 * j), (17, 1.8, 1))); f.flat(m & body, PIT[0])
    for k in range(7): x = -12.4 + 3.9 * k; y = -5 - 4.4 * math.sin(math.pi * (k + .7) / 7.4) - 3 * j * math.sin(math.pi * (k + .7) / 7.4); f.slab(K((x, y), (x + 3.3, y - .2), (x + 3., y + 4.4), (x + .3, y + 4.6)), TOOTH, .84 - .03 * k - (.4 if k == 4 else 0), .2)
    f.stroke(K((-19, -2), (-16, -7), (-10, -11 - 3 * j)), STEEL[1], .7, body); f.stroke(K((20, -2), (17, -7), (11, -11 - 3 * j)), STEEL[1], .7, body)
    # eyes under the table, one of them black
    br = p['brow']; q = A((9.6, -31)); f.ink((np.hypot((X - q[0]) / 9.4, (Y - q[1]) / 8.6) < 1) & body, BRUISE, .46 + .3 * (Y - q[1]) / 9); q = A((-9, -31))
    for x, w, n in ((-8.6, 6.4, 1), (9.4, 6., -1)):
        q = A((x, -30.6)); f.flat((np.hypot((X - q[0]) / (w + 1), (Y - q[1]) / 6.6) < 1), PIT[0]); o = p['eyes'] * (1 if n > 0 else .72); f.eye(q[0], q[1], w, 5.8, LAMP, o, n * (.24 + .34 * br) + tilt * .8, PIT[0], look=p['look']); f.flat((np.hypot(X - q[0] - p['look'][0], Y - q[1] - p['look'][1] - .5) < 1.7) & (o > .28), PIT[0])
        f.form(K((x - 8.4 * n, -39.6), (x + 7.6 * n, -39.6), (x + 7.4 * n, -34.4 + 3.4 * br), (x + 3 * n, -33.8 + 1.6 * br), (x - 3 * n, -36 - .6 * br), (x - 8.6 * n, -37.4)), STEEL, 2.4, .10 if n > 0 else -.02)
        f.stroke(K((x - 4.6 * n, -23.4), (x, -22.2), (x + 5 * n, -23.8)), STEEL[1] if n > 0 else BRUISE[0], .6)
    k = p['crack']
    if k > .05:
        L = [(12, -55), (8, -48), (14, -42), (6, -36), (1, -28), (5, -22), (-2, -15), (1, -8)]; n = max(2, int(round(len(L) * min(1, k)))); f.stroke(K(*L[:n]), PIT[0], .9 + .9 * k, body | f.solid)
        if k > .5: f.stroke(K((14, -42), (22, -40), (26, -36)), PIT[0], .9); f.stroke(K((1, -28), (-8, -24), (-12, -26)), PIT[0], .8)
    f.p = p; f.A = A; return f
def blow(f, x, y, g, k):                                            # the smith it remembers: a hammer of nothing but light
    c, s = math.cos(g), math.sin(g); u, v = (X - CX - x) * c + (Y - GROUND - y) * s, -(X - CX - x) * s + (Y - GROUND - y) * c; head = (np.abs(u) < 11 + 2.4 * (np.abs(v) > 6.4)) & (np.abs(v) < 11.4 - .012 * u * u); m = head | (np.abs(v) < 2.6 + .5 * np.sin(u * .5)) & (u > 9) & (u < 47)
    e = m & grow(~m); f.glow(np.where(m & ~f.solid, np.where(e, .95, .30 + .24 * (v < -3) + .16 * (noise(X * .3, Y * .3, 4) > .55)), 0) * k, LAMP)
def rings(f, x, y, k, a=1., n0=3):                                  # what goes on sounding: arcs on both sides
    an = np.arctan2(Y - GROUND - y, X - CX - x); d = np.hypot(X - CX - x, (Y - GROUND - y) * 1.1)
    for n in range(n0): w = .52 + .05 * n; f.glow(np.where((np.abs(d - 47 - 9 * n - 6 * k) < 1.3 - .25 * n) & ((np.abs(an) < w) | (np.abs(an) > math.pi - w)) & ~f.solid & (Y < GROUND - 1), (.92 - .24 * n) * a, 0), LAMP)
def idle(i):
    t, b, l, l2, l3 = sway(i); g = {13: .35, 14: .8, 15: .2, 16: .75, 17: .25, 18: .5}.get(i, .3)
    return figure(sq=1 + .022 * b, wide=1 - .012 * b, lean=.9 * l, ar=.018 * l2, stick=.09 * l3, jaw=g, eyes={6: .45, 7: .08, 8: .5}.get(i, .9), look=(.6, -2.2) if 12 < i < 19 else (-1.4, .5), brow=.6 + .5 * (12 < i < 19), feet=((0., 0.), (0., 0.), (0., 1.6 * max(0, math.sin(tau * (t * 2 + .1)))), (0., 0.)))
R0 = ((0., 0.),) * 4
AT = steps(BASE, None, dict(sq=.93, wide=1.03, lean=5, ar=.04, stick=.15, brow=.8), dict(sq=.76, wide=1.10, lean=10, ar=.10, stick=.35, brow=1.1, eyes=.7, jaw=.1, feet=((-3, 0), (3, 0), (-3, 0), (3, 0))), dict(sq=1.13, wide=.93, lean=-7, ax=-8, ay=13, ar=-.02, stick=-.4, eyes=1.1, jaw=.9, look=(-2.4, 2.4), feet=((2, 0), (-2, 0), (2, 0), (-2, 0))), dict(sq=1., wide=1., lean=-6, ax=-44, ay=38, ar=-.34, stick=-.8, jaw=1.3, y=3, feet=R0), dict(sq=1.07, wide=.96, lean=5, x=2, y=8, ax=-68, ay=-45.6, ar=-.2, aq=.84, stick=.7, jaw=0., eyes=.8, look=(-2, 1.6), feet=((3, 4), (-4, 5), (4, 3), (-3, 3))), dict(sq=.92, wide=1.04, lean=-5, y=0, ay=-34, ar=-.02, aq=1.05, stick=-.4, jaw=.3, eyes=.95, look=(-1.4, .5), feet=R0), dict(x=-47, sq=.86, wide=1.05, lean=-3, ax=-12, ay=8, ar=.16, aq=1., stick=.6, jaw=.7, feet=((-4, 0), (5, 2), (-6, 4), (2, 0))), dict(x=-27, y=2, sq=1.02, wide=1., lean=5, ax=0, ay=0, ar=.05, stick=-.3, jaw=.3, brow=.8, feet=((6, 3), (-4, 0), (-6, 0), (5, 4))), dict(x=-8, y=0, sq=.96, lean=2, ar=.02, stick=.2, brow=.6, eyes=.9, feet=((-3, 0), (4, 2), (3, 3), (-3, 0))))
def attack(i):
    f = idle(0) if i == 0 else figure(**AT[i])
    if i == 5: f.glow(blast(CX - 70, GROUND - 5, 25, 1.1, 5, .62) * ~f.solid, FIRE); dust(f, CX - 66, GROUND - 1, 12, 52, 1.3, 3); sparks(f, [(CX - 70 + math.cos(k * .62 + 3.3) * (46 + 7 * (k % 3)), GROUND - 6 + math.sin(k * .62 + 3.3) * (24 + 6 * (k % 2)), 1.2) for k in range(6)]); rings(f, -68, -28, .6, .9, 2)
    if i == 6: dust(f, CX - 66, GROUND - 2, 11, 60, .8, 3); rings(f, -68, -28, 2., .6, 2)
    return f
CT = steps(BASE, None, dict(sq=.98, look=(.6, -2.4), eyes=1.05, brow=.1), dict(sq=.95, wide=1.03, look=(1, -2.8), eyes=1.1, brow=0., jaw=.1), dict(sq=.90, wide=1.05, eyes=.35, brow=1.1, jaw=0., stick=.1, feet=((-3, 0), (3, 0), (-3, 0), (3, 0))), dict(sq=.72, wide=1.14, aq=.90, eyes=.08, stick=-.5, feet=((-6, 0), (6, 0), (-6, 0), (6, 0))), dict(sq=.82, wide=1.08, aq=1.04, eyes=.5, stick=.6, look=(-1.4, .5)), dict(sq=.90, wide=1.04, aq=1., eyes=.62, brow=.9, stick=-.4, jaw=.2), dict(sq=.94, stick=.3), dict(sq=.96, wide=1.02, eyes=.7, stick=-.2, look=(.6, -2.2)), dict(sq=.98, eyes=.8, stick=.1, feet=((-3, 0), (3, 0), (-3, 0), (3, 0))), dict(sq=1., wide=1., eyes=.9, look=(-1.4, .5), brow=.7, jaw=.3, stick=0., feet=R0), None)
def cast(i):
    if i in (0, 11): return idle(0)
    f = figure(**CT[i])
    if i == 2: blow(f, 30, -126, .30, .55)
    if i == 3: blow(f, 40, -136, .66, .95)
    if i == 4: blow(f, 6, -90, -.08, 1.); f.glow(blast(CX + 8, GROUND - 79, 24, 1.2, 3, .6) * ~f.solid, FIRE); dust(f, CX, GROUND - 1, 10, 42, 1., 5)
    if i == 5: blow(f, 30, -124, .9, .6)
    if i in (5, 6): sparks(f, [(CX + 8 + math.cos(k * .75 + 3.1) * (28 + 14 * (i - 5) + 5 * (k % 3)), GROUND - 86 + math.sin(k * .75 + 3.1) * (18 + 8 * (i - 5)), 1.1) for k in range(8)])
    if 4 <= i <= 8:
        rings(f, -2, -58, (i - 4) * .9, 1 - .17 * (i - 4)); q = (X - CX) * .7 + (Y - GROUND) * .7; w = -92 + 25 * (i - 4); m = f.solid & (np.abs(q - w) < 3) & (Y < GROUND - 32) & (f.rgb[..., 2] > 90); f.flat(m, STEEL[5])
    return f
HT = steps(BASE, dict(x=6, lean=10, sq=.97, ax=4, ay=2, ar=.16, stick=.9, eyes=.2, brow=-.5, jaw=1., feet=((0, 2), (0, 0), (0, 5), (0, 0))), dict(x=10, lean=13, ax=6, ay=3, ar=.24, stick=1.2, eyes=.14, feet=((1, 4), (0, 0), (1, 8), (0, 0))), dict(x=10, lean=3, sq=.90, wide=1.05, ax=2, ay=0, ar=.04, stick=-.6, eyes=.5, brow=.4, jaw=.4, feet=R0), dict(x=7, lean=-3, sq=.96, wide=1.02, ax=0, ar=-.05, stick=-.5, eyes=.8, brow=1.2), dict(x=3, lean=1, sq=1.01, wide=1., ar=.02, stick=.3, eyes=.9, brow=1., feet=((0, 0), (0, 2), (0, 0), (0, 3))), dict(x=1, lean=0, ar=0., stick=-.1, brow=.8, feet=R0), None)
def hurt(i): return idle(0) if i == 6 else figure(**HT[i])
DT = steps(BASE, dict(HT[0]), dict(HT[1]), dict(x=8, lean=-3, sq=.95, ax=0, ay=0, ar=-.06, crack=.35, eyes=1.1, brow=-.9, jaw=.8, stick=-.5, feet=R0, look=(1.4, 0)), dict(crack=.6, ar=.05, lean=2, sq=.98, stick=.3, look=(1.6, 1)), dict(crack=1., ar=-.05, lean=-2, horn=(-2, 7, -.35), eyes=1.15, sq=.95, jaw=1.1, look=(-2.6, 1)), dict(horn=(-7, 28, -1.0), ar=.04, sq=.84, wide=1.05, look=(-2.6, 3), stick=.5, eyes=1.), dict(horn=(-10, 62, -1.5), sq=.62, wide=1.13, lean=3, ar=.09, eyes=.8, jaw=.5, stick=1., feet=((-5, 0), (5, 0), (-6, 0), (6, 0))), dict(horn=(-12, 90, -.30), sq=.42, wide=1.2, lean=0, ar=.02, aq=.96, eyes=.55, stick=.7, brow=-1., feet=((-8, 0), (8, 0), (-9, 0), (9, 0))), dict(sq=.44, aq=1.01, ar=-.02, eyes=.38, jaw=.2, stick=1.1), dict(sq=.42, aq=1., eyes=.2, stick=1.), dict(eyes=.05, stick=1.05, jaw=.1))
def death(i):
    f = figure(**DT[min(i, len(DT) - 1)])
    if i in (4, 5): L = [f.A(q) for q in ((12, -54), (8, -48), (14, -42), (6, -36), (1, -28), (5, -22), (-2, -15))]; sparks(f, [(x + 2 * (k % 2) - 1, y, 1.1) for k, (x, y, *_) in enumerate(L) if k % 2 == i % 2], LAMP)
    if i in (7, 8): dust(f, CX + 6, GROUND - 1, 11, 46, 1.2 if i == 7 else .7, 6)
    f.gone = {11: .10, 12: .27, 13: .47, 14: .68, 15: .90, 16: 9}.get(i, 0); return f
CLIPS = dict(idle=(idle, 24), attack=(attack, 10), cast=(cast, 12), hurt=(hurt, 7), death=(death, 17)); STRIKES = dict(attack=[5]); VOICE, LIGHT, BITS = 'anvil', LAMP, STEEL
