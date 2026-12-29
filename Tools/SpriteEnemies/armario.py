"""Armario de Sacristía: robes inside, hanging. And whoever wore them, hanging on."""
import kit; CANVAS = (306, 172, 186, 150); kit.canvas(*CANVAS)
from kit import *
TEAL = ramp('081622', '123a48', '256a72', '4c9c92', '92d0b6', 'dcf4da'); ROBLE = ramp('20101a', '56302a', '915c38', 'c69456', 'eed492'); CREAM = ramp('5e5462', 'baa890', 'ecdfb8', 'fffcec'); BRASS = ramp('32200c', '8a6418', 'dcae34', 'fff0a0'); ROJO = ramp('38081a', '8a1a2e', 'cc3e3e', 'f4825e'); MORA = ramp('180e30', '40306c', '7660b0', 'b4a0e0'); HAND = ramp('46344e', '9a8a98', 'd8ccc4', 'fbf4e8'); NIGHT = ramp('06050e', '12102a'); ROSE = ramp('4a0a34', 'c42a72', 'ff6ea4', 'ffcade', 'ffffff')
PALETTE = TEAL + ROBLE + CREAM + BRASS + ROJO + MORA + HAND + NIGHT
#  d1, d2: how far each door is open (radians); dr: how far its drawer (its jaw) hangs; arms: the sleeves that come out: (which robe, elbow, wrist, fist 0/1); fing: the fingers in the gap; who: how lit are the eyes inside; legs: near left, near right, far left, far right (x, up); slv: the sleeve caught in the doors; key: its turn; top: the crest that slips (x, y, turn)
BASE = dict(x=0., y=0., lean=0., sq=1., wide=1., d1=0., d2=0., dr=.3, arms=(), fing=1., who=1., legs=((0., 0.), (0., 0.), (0., 0.), (0., 0.)), slv=0., key=0., eyes=.9, brow=.3, look=-1., top=(0., 0., 0.), hang=0., splay=0., robes=1, lit=0.)
def figure(**kw):
    p = dict(BASE); p.update(kw); f = Fig(); ba = bend(p['x'], p['y'], p['lean'], p['sq'], p['wide'], tall=102); at = lambda q: ba((q[0], q[1] * .92 - 4) + tuple(q[2:])); P = lambda *L: [at(q) for q in L]; fl = bend(p['x']); sp = p['splay']
    def orb(q, rx, ry, r, lo=0., **k): a = at(q); f.orb(a[0], a[1], rx, ry, r, lo, **k)
    # four bowed legs, each with its claw on a ball: it goes on tiptoe
    for n, (x, s, lo) in ((2, (-19, -1, -.2)), (3, (33, 1, -.22)), (0, (-27, -1, .04)), (1, (21, 1, -.02))):
        d = p['legs'][n]; a = at((x, -20 + 8 * sp)); g = (CX + p['x'] + x + s * (3 + 13 * sp) + d[0], GROUND - d[1]); f.limb([(a[0], a[1] - 2), (a[0] + s * (3.4 + 3 * sp), a[1] + (g[1] - a[1]) * .26), ((a[0] + g[0]) / 2 + s * 1.4, (a[1] + g[1]) / 2 + 1), (g[0] - s * 1., g[1] - 5)], (5.4, 5., 3.2, 2.4), TEAL, lo, n=30)
        f.orb(g[0], g[1] - 2.8, 3.8, 3.3, BRASS, lo + .05); [f.stroke([(g[0] + k * 1.2, g[1] - 7), (g[0] + k * 2.6, g[1] - 4.6), (g[0] + k * 2.8, g[1] - 2)], TEAL[3 if lo > -.1 else 2], .8) for k in (-1, 0, 1)]
    # flank
    m = f.slab(P((26, -90), (37, -93), (37, -22), (27, -17)), TEAL, .26, .12, .1); f.stroke(P((29.4, -84), (34, -85.4), (34, -58), (29.4, -56), (29.4, -84)), TEAL[0], .6); f.stroke(P((29.4, -50), (34, -51.6), (34, -30), (29.4, -27.4), (29.4, -50)), TEAL[0], .6)
    grain = .16 * (noise((X - CX) * .7, (Y - GROUND) * .12, 4) - .5); worn = noise((X - CX) * .19, (Y - GROUND) * .23, 13)
    def paint(m, v): f.part(m, TEAL, v + grain, .4)
    def peel(m, k=.80):                                             # where the paint has gone, the oak shows
        z = m & (worn > k); f.flat(grow(z) & m & ~z, TEAL[0]); f.ink(z, ROBLE, .62 + grain, .4)
    # crest: two scrolls that meet in a frown, and a finial
    tx, ty, tr = p['top']; tp = about((-2, -90), tr, (tx, ty)); K = lambda *L: [at(tp(q)) for q in L]; b = 2.6 * p['brow']
    f.slab(K((25, -93), (38, -96), (38, -91), (25, -88)), TEAL, .2)
    m = f.form(K((-32, -88), (-32.6, -97), (-27, -106), (-17, -109), (-7, -103 + b * .4), (-2, -99 + b * .5), (3, -103 + b * .4), (13, -109), (23, -106), (28.6, -97), (28, -88)), TEAL, 7, .06, .12); peel(m, .84)
    q = K((-2, -104 + b * .5))[0]; f.form(K((-6, -98 + b * .5), (-5, -104 + b * .5), (-2, -114 + b * .5, 1), (1, -104 + b * .5), (2, -98 + b * .5)), BRASS, 3, .1); f.orb(q[0], q[1] + 2.4, 2.6, 2.4, BRASS, .15)
    er = p['eyes']
    for x, s in ((-17.4, 1), (13.4, -1)):                            # carved roses for sockets
        for k in range(9): a = k * tau / 9 + .2; q = K((x + 9.4 * math.cos(a), -95 + 8.4 * math.sin(a)))[0]; f.orb(q[0], q[1], 3., 2.8, CREAM if 0 else TEAL, .20)
        q = K((x, -95))[0]; f.orb(q[0], q[1], 9., 8., BRASS, .05); f.flat(np.hypot((X - q[0]) / 7.4, (Y - q[1]) / 6.5) < 1, NIGHT[0]); f.eye(q[0], q[1], 6.8, 5.9, ROSE, er, s * (.30 + .3 * p['brow']), NIGHT[0], look=(p['look'] * 1.6, .4)); e = (q[0] + p['look'] * 1.9, q[1] + .8); er > .35 and f.flat(np.hypot((X - e[0]) / 1.9, (Y - e[1]) / 2.5) < 1, NIGHT[0]); er > .35 and f.glow((np.hypot(X - e[0] + 1.1, Y - e[1] + 1.4) < .8) * 1., ROSE)
        f.form(K((x - 12 * s, -102.6 - .4 * b), (x - 4 * s, -106 + .2 * b), (x + 6 * s, -103 + b), (x + 13 * s, -96 + 1.5 * b), (x + 11 * s, -94 + 1.5 * b), (x + 4 * s, -99 + b), (x - 4 * s, -102 + .2 * b), (x - 11 * s, -98.6 - .4 * b)), ROBLE, 3, .24); q = K((x + 11 * s, -95.6 + 1.5 * b))[0]; f.orb(q[0], q[1], 2.6, 2.6, ROBLE, .28); f.flat(np.hypot(X - q[0], Y - q[1]) < .8, ROBLE[1])
    # the case
    m = poly(P((-30, -88), (26, -88), (27, -18), (-31, -18))); paint(m, .50); peel(m, .86); f.stroke(P((-29, -87), (-30, -19)), TEAL[4], .7)
    # inside: a rail, three robes and nobody
    o1, o2 = p['d1'], p['d2']; hole = poly(P((-27, -77), (23, -77), (23, -32), (-27, -32)))
    if o1 > .03 or o2 > .03 or 1:
        f.flat(grow(hole) & m, ROBLE[1]); f.flat(hole, NIGHT[0]); f.flat(hole & (np.hypot((X - at((-2, -50))[0]) / 22, (Y - at((-2, -50))[1]) / 20) < 1), NIGHT[1]); h = p['hang']
        if p['lit'] > .05: q = at((-2, -52)); f.glow(np.where(hole, p['lit'] * (1.05 - np.hypot((X - q[0]) / 34, (Y - q[1]) / 30)), 0), ROSE)
        if p['robes']:
            f.limb(P((-27, -75), (23, -75)), (1.1, 1.1), BRASS, .1, n=20)
            for n, (x, r, lo) in enumerate(((14.6, MORA, -.12), (-17.4, CREAM, -.10), (-1.6, ROJO, .02))):
                w = h * 3.4; f.form(P((x - 7, -62), (x - 2.4, -66), (x + 2.4, -66), (x + 7, -62), (x + 7.6 + w * .5, -48), (x + 8.6 + w, -32.6), (x - 8.6 + w, -32.6), (x - 7.6 + w * .5, -48)), r, 4, lo, cut=hole); [f.stroke(P((x + k * .6, -58), (x + k + w * .5, -46), (x + k * 1.2 + w, -33)), r[1], .6, hole) for k in (-4, 0, 4)]
                if n == 2: f.stroke(P((x + w * .1, -61), (x + w * .9, -34)), BRASS[2], 1., hole); f.stroke(P((x - 4 + w * .3, -54), (x + 4 + w * .3, -54)), BRASS[2], 1., hole)
                f.form(P((x - 4.6, -63), (x - 4.8, -69), (x, -73.6), (x + 4.8, -69), (x + 4.6, -63), (x, -61)), r, 3, lo - .05, cut=hole); q = at((x - .5, -67)); f.flat((np.hypot((X - q[0]) / 3.5, (Y - q[1]) / 4) < 1) & hole, NIGHT[0])
                if p['who'] > .08: [f.glow(np.where((np.hypot((X - e[0]) / 1.2, (Y - e[1]) / (1.6 * p['who'])) < 1) & hole, .95, 0), ROSE) for e in P((x - 2.2, -67), (x + 1.4, -67))]
    # sleeves: the ones that reach out
    def sleeve(A):                                                 # wide sleeves, cut for a bigger person: they hang from the wrist
        n, e, w, fist = A; r = (CREAM, ROJO, MORA)[n]; a = at(((-15, -1, 13)[n], (-60, -56, -58)[n])); e, w = [(CX + q[0], GROUND + q[1]) for q in (e, w)]; C = [curve([a, e, w], t) for t in np.linspace(0, 1, 11)]; up, dn, L = [], [], len(C) - 1
        for k, q in enumerate(C): u, v = C[min(L, k + 1)], C[max(0, k - 1)]; g = math.dist(u, v) or 1; nx, ny = (u[1] - v[1]) / g, -(u[0] - v[0]) / g; nx, ny = (nx, ny) if ny < 0 else (-nx, -ny); t = k / L; up.append((q[0] + nx * (4 + .6 * t), q[1] + ny * (4 + .6 * t))); dn.append((q[0] - nx * (4 + 2 * t), q[1] + 4 + 8.5 * t ** 1.6 + (1.1 if k % 3 == 1 else 0)))
        d = math.atan2(w[1] - e[1], w[0] - e[0]); c, s = math.cos(d), math.sin(d); T = lambda u, v: (w[0] + u * c - v * s, w[1] + u * s + v * c); m = f.form(up + dn[::-1], r, 6, .08, .1); [f.stroke([up[k], ((up[k][0] + dn[k][0]) / 2 + 1.5, (up[k][1] + dn[k][1]) / 2), dn[min(L, k + 1)]], r[1], .6, m) for k in (3, 5, 7, 9)]; f.stroke([(q[0], q[1] - 1.6) for q in dn[3:]], BRASS[2] if n else CREAM[1], .8, m, 60)
        z = -1 if c < 0 else 1
        if fist: f.form([T(3, -4), T(7, -6.4), T(12.6, -5.6), T(14, 0), T(12.4, 5.2), T(7, 6), T(3, 4)], HAND, 4, .12); [f.stroke([T(9.6, v), T(13.4, v * .95)], HAND[1], .55) for v in (-2.8, .2, 3)]; f.form([T(4, -4 * z), T(8, -7.4 * z), T(11, -5.4 * z), T(8, -2.6 * z)], HAND, 2, .2)
        else:
            f.form([T(3, -3), T(7, -4.4), T(9.6, -3.4), T(10, 3), T(7, 4), T(3, 3)], HAND, 3, .08)
            for v, g, L in ((-3.2, -.42, 7), (-1, -.12, 9), (1.4, .14, 9), (3.4, .4, 7)): f.limb([T(8, v), T(8 + L * .6, v + g * 5), T(8 + L, v + g * 5 + 1.6 * z)], (1.5, 1.2, .8), HAND, .14, n=14)
        f.form([T(-1, -4.6), T(3.4, -4.6), T(4., 0), T(3.4, 4.6), T(-1, 4.6)], CREAM if n else BRASS, 2, .14)
    # doors
    def door(s, a, lo):
        xh = -28. if s > 0 else 24.; ca, sa = math.cos(a), math.sin(a); W_ = 26.; D = lambda u, v: at((xh + s * u * ca - u * sa * .34, -54.5 + (v + 54.5) * (1 + u / W_ * sa * .20) + u * sa * .06)); L = lambda *Z: [D(*q[:2]) + tuple(q[2:]) for q in Z]; m = poly(L((0, -78), (W_, -78), (W_, -31), (0, -31)))
        th = np.zeros((H, W), bool)
        for k in range(1, 4): th |= poly([(x + s * sa * k * .8, y + .3 * k) for x, y in L((0, -78), (W_, -78), (W_, -31), (0, -31))])
        if sa > .1: f.part(th, ROBLE, .3)
        if ca > .06:
            paint(m, .60 + lo); peel(m, .80); f.stroke(L((1, -77), (W_ - 1, -77)), TEAL[4], .6); s > 0 and f.stroke(L((1, -77), (1, -32)), TEAL[5], .6)
            pm = f.form(L((4, -35.6, 1), (4, -66), (8, -72.4), (W_ / 2, -74.6), (W_ - 8, -72.4), (W_ - 4, -66), (W_ - 4, -35.6, 1)), CREAM, 3, .06 + lo, .10, line=TEAL[0]); f.stroke(L((5.6, -37), (5.6, -65), (9, -71), (W_ / 2, -73)), BRASS[2], .5, pm)
            # a painted bunch of flowers, one on each cheek
            f.stroke(L((W_ / 2, -40), (W_ / 2 - 1, -50), (W_ / 2, -62)), TEAL[2], .7, pm); f.stroke(L((W_ / 2, -44), (W_ / 2 - 5, -52)), TEAL[2], .6, pm); f.stroke(L((W_ / 2, -46), (W_ / 2 + 5, -55)), TEAL[2], .6, pm)
            for u, v, r, c in ((0, -64, 3.4, ROJO), (-5, -54, 2.8, MORA), (5, -57, 2.8, ROJO), (0, -51.5, 2.2, BRASS)): q = D(W_ / 2 + u, v); g = np.hypot((X - q[0]) / max(.4, ca), Y - q[1]); f.flat((g < r) & pm, c[1]); f.flat((np.hypot((X - q[0] + .6) / max(.4, ca), Y - q[1] + .6) < r * .72) & pm, c[2]); f.flat((g < .8) & pm, BRASS[3])
            for u, v in ((-3.4, -45), (3.6, -48), (-4, -59), (4, -63)): q = D(W_ / 2 + u, v); f.flat((np.hypot((X - q[0]) / 1.9, Y - q[1]) < .9) & pm, TEAL[3])
        elif ca < -.06: f.part(m, ROBLE, .56 + lo + grain, .4); f.stroke(L((3, -74), (W_ - 3, -74), (W_ - 3, -35), (3, -35), (3, -74)), ROBLE[1], .8, None, 90); f.stroke(L((3, -55), (W_ - 3, -55)), ROBLE[1], .8); q = D(W_ * .6, -64); f.limb([q, (q[0], q[1] + 3), (q[0] - 2, q[1] + 4)], (1., 1., .8), BRASS, .1, n=12)
        for v in (-71, -38): q = L((-1, v - 3), (-1, v + 3), (4 * max(.3, abs(ca)), v + 3), (4 * max(.3, abs(ca)), v - 3)); f.slab(q, BRASS, .6 + lo, .2)
        return D
    if o2 < 1.5: door(-1, o2, -.10)
    if o1 < 1.5 and not p['arms']: D = door(1, o1, .03)
    if o2 >= 1.5: door(-1, o2, -.10)
    if o1 >= 1.5: door(1, o1, .02)
    for A in p['arms']: sleeve(A)
    if o1 < 1.5 and p['arms']: D = door(1, o1, .03)
    if o1 < 1.5:
        # the fingers of whoever is holding the doors from inside
        if p['fing'] > .05:
            for k in range(4): e = D(26, -66 + 2.9 * k); g = p['fing'] * (5.4 - .5 * abs(k - 1.4)); f.limb([(e[0] + 1.4, e[1]), (e[0] - g * .6, e[1] - .4), (e[0] - g, e[1] + .8)], (1.6, 1.5, 1.1), HAND, .12 - .05 * k, n=14)
        # lock and key: its nose
        e = D(21.6, -51); f.form([(e[0] - 3.4, e[1] - 5), (e[0], e[1] - 6.6), (e[0] + 3.4, e[1] - 5), (e[0] + 3, e[1] + 4.6), (e[0], e[1] + 6.6), (e[0] - 3, e[1] + 4.6)], BRASS, 3, .12); z = p['key']; c, s = math.cos(z), math.sin(z); f.flat((np.abs(X - e[0]) < .8) & (np.abs(Y - e[1]) < 1.6), BRASS[0]); q = (e[0] - 3.4 * 1, e[1] + 1.); f.stroke([(e[0], e[1]), q], BRASS[3], 1.); [f.orb(q[0] - 2.4 * abs(c) + 0, q[1] + n * 2.2 * c + 1.4 * s, 1.9, 1.9, BRASS, .15) for n in (-1, 1)]
    # frieze between crest and doors
    f.form(P((-34, -80), (-35, -84.4), (-31, -88), (29, -88), (33, -84.4), (31, -80)), TEAL, 3, .20); f.slab(P((31, -80), (33, -84.4), (30, -88), (38, -90.4), (40, -87), (37, -82)), TEAL, .2); f.stroke(P((-32, -81.4), (30, -81.4)), BRASS[2], .8)
    # the drawer: a jaw
    r = p['dr']; dn, out = 8.5 * r, 3.2 * r; gap = poly(P((-30, -31), (26, -31), (25 + out * .4, -26 + dn), (-31 - out, -26 + dn))); f.flat(gap, NIGHT[0])
    if r > .5: f.form(P((-14 - out, -20 + dn), (-10, -29 + dn * .5), (0, -30 + dn * .4), (12, -28 + dn * .5), (16, -20 + dn)), ROJO, 4, .08)
    f.teeth(at((-28.6, -31)), at((25, -31)), 9, 4.6 + 3.2 * r, CREAM, .95, 1.); f.teeth(at((-30 - out, -26.4 + dn)), at((24.6 + out * .3, -26.4 + dn)), 8, -3.4 - 3. * r, CREAM, .84, 1.)
    j = 5 * min(1, r); m = f.form([at(q) for q in ((-31 - out, -27 + dn, 1), (26 + out * .3, -27 + dn, 1), (30 + out * .4, -21 + dn), (28 + out * .3, -13.6 + dn, 1), (-4, -11 + dn), (-33 - out, -13.6 + dn, 1), (-35 - out, -21 + dn))], TEAL, 6, .10, .12); peel(m, .80); f.stroke(P((-32 - out, -25.4 + dn), (26 + out * .3, -25.4 + dn)), TEAL[5], .6)
    for x in (-19 - out, 14): q = at((x, -20.4 + dn)); f.orb(q[0], q[1], 2.4, 2.2, BRASS, .1); z = 1.6 * p['hang']; f.limb([(q[0] - 3.4, q[1]), (q[0] - 3 + z, q[1] + 4.4), (q[0] + 3 + z, q[1] + 4.4), (q[0] + 3.4, q[1])], (.9, 1.2, 1.2, .9), BRASS, .1, n=20)
    f.slab(P((-32, -33.4), (28, -33.4), (28, -30.4), (-32, -30.4)), TEAL, .84, .3)
    # the sleeve that got caught when they were shut
    if p['robes'] and o1 < .5: w = p['slv'] * 3; e = D(26, -43); f.form([(e[0] - 2, e[1] - 4), (e[0] + 1.4, e[1] - 4), (e[0] + 3.4 + w * .4, e[1] + 7), (e[0] + 6 + w, e[1] + 19), (e[0] - 1 + w * 1.1, e[1] + 21.6), (e[0] - 8 + w, e[1] + 18.6), (e[0] - 4 + w * .4, e[1] + 6)], ROJO, 3, .06); f.stroke([(e[0] - 7 + w, e[1] + 17.4), (e[0] - .8 + w * 1.1, e[1] + 20), (e[0] + 5.2 + w, e[1] + 18)], BRASS[2], 1.2)
    f.p = p; return f
def idle(i):
    t, b, l, l2, l3 = sway(i); bang = {5: .20, 6: .08, 9: .30, 10: .14, 11: .04}.get(i, 0); tap = {14: 2, 15: 4, 16: 0, 17: 3.4, 18: 0}.get(i, 0)      # somebody pushes from inside, twice; it holds its doors and pretends
    return figure(sq=1 + .010 * b, wide=1 - .006 * b, lean=1.6 * l - 6 * bang, d1=bang, d2=bang * .7, fing=1 - .5 * (i in (5, 9)) + .2 * bang, key=.25 * l2 + 3 * bang, hang=.5 * l3, slv=.6 * l3 + 2 * bang, dr=.30 + .10 * l2 + 1.2 * bang, eyes={5: 1.1, 9: 1.15, 10: 1.1, 20: .5, 21: .1, 22: .55}.get(i, .9), brow=.3 - 1.6 * bang, look=-1 + (1.2 if 11 < i < 14 else 0), legs=((-tap * .4, tap), (0, 0), (0, 0), (0, 0)), top=(0, -bang * 4, 0))
ZERO = idle(0).p; STAND = ((0, 0),) * 4
AT = steps(ZERO, None, dict(sq=.96, wide=1.02, lean=5, x=1, d1=.08, d2=.05, key=.8, brow=.7, dr=.1, slv=-.5), dict(sq=.91, wide=1.05, lean=10, x=5, d1=.16, d2=.12, key=2.2, brow=1.1, dr=0., fing=1.2, slv=-1), dict(sq=1.03, wide=.98, lean=15, x=9, y=9, d1=.42, d2=.36, key=3., dr=.8, eyes=1.1, fing=.8, legs=((-1, 5), (1, 8), (-2, 6), (2, 6)), hang=-1., slv=-2, lit=.5),
    dict(sq=1.03, wide=.99, lean=-12, x=-9, y=4, d1=1.75, d2=1.8, dr=1., lit=.7, fing=0, legs=((-10, 6), (4, 2), (-10, 4), (4, 1)), hang=1.6, arms=((2, (-24, -40), (-42, -44), 0), (0, (-28, -64), (-47, -76), 1), (1, (-32, -50), (-58, -54), 1)), top=(0, -3, .04)), dict(sq=.97, wide=1.03, lean=-19, x=-18, y=0, d1=2.35, d2=2.4, dr=1.25, eyes=1.2, legs=((-6, 0), (2, 0), (-5, 0), (3, 3)), hang=2., arms=((2, (-50, -36), (-80, -34), 0), (0, (-50, -72), (-78, -68), 1), (1, (-54, -55), (-88, -48), 1)), top=(-2, -1, -.04), lit=.6), dict(lean=-15, x=-17, hang=.6, dr=1., arms=((2, (-48, -38), (-74, -28), 0), (0, (-48, -70), (-73, -60), 0), (1, (-52, -53), (-82, -43), 1)), legs=((-5, 0), (2, 0), (-4, 0), (2, 0)), lit=.4), dict(sq=1.01, wide=1., lean=-4, x=-12, d1=1.62, d2=1.6, dr=.7, arms=((2, (-26, -38), (-42, -30), 0), (0, (-28, -64), (-46, -58), 0), (1, (-32, -54), (-50, -46), 0)), legs=((-2, 3), (0, 0), (-2, 0), (0, 0)), hang=-1.4, lit=.2), dict(sq=.94, wide=1.04, lean=4, x=-5, d1=0., d2=0., arms=(), dr=.0, eyes=.45, brow=1., fing=1.2, key=1.6, legs=STAND, hang=0., slv=1.6, top=(0, -4, 0), lit=0.), dict(sq=1.01, wide=1., lean=-1, x=-1, eyes=.8, brow=.6, dr=.25, key=.4, fing=1., slv=-.6, top=(0., 0., 0.)))
def attack(i):
    f = idle(0) if i == 0 else figure(**AT[i])
    if i == 5: f.glow(blast(CX - 108, GROUND - 48, 16, 1., 4) * ~f.solid, FIRE); [f.glow(tube([(CX - 106 + 18 * math.cos(a), GROUND - 50 + 20 * math.sin(a)), (CX - 106 + 27 * math.cos(a), GROUND - 50 + 32 * math.sin(a))], (1.3, .3), 14)[0] * .9 * ~f.solid, ROSE) for a in (1.8, 2.5, 3.2, 3.9, 4.6)]; dust(f, CX - 16, GROUND - 1, 8, 38, .9, 4)
    if i == 6: f.glow(blast(CX - 108, GROUND - 46, 16, .42, 5) * ~f.solid, FIRE)
    if i == 8: dust(f, CX - 2, GROUND - 1, 8, 40, .8, 5); [f.glow(tube([(CX - 4 + 46 * math.cos(a), GROUND - 52 + 34 * math.sin(a)), (CX - 4 + 54 * math.cos(a), GROUND - 52 + 41 * math.sin(a))], (1.2, .3), 14)[0] * .8 * ~f.solid, ROSE) for a in (2.7, 3.14, 3.6, -.45, .0, .45)]
    return f
CT = steps(ZERO, None, dict(look=1., brow=-.2, dr=.1, key=1.2, sq=.98), dict(look=-1., d1=.35, d2=.3, key=2.4, fing=.8, brow=-.4, dr=0., lit=.2, who=0., slv=1.), dict(d1=1.1, d2=1., fing=0, hang=.8, lit=.4, sq=1.01, dr=.3), dict(d1=2.05, d2=2.1, hang=-.6, lit=.6, dr=.2, brow=-.7, eyes=.8), dict(who=.35, hang=.3, lit=.8, sq=1.03), dict(who=1., lit=1., hang=-.3, brow=.6, eyes=1.05, dr=.6, arms=((1, (-22, -44), (-42, -56), 0),)), dict(lit=1.05, arms=((1, (-24, -42), (-47, -50), 0), (2, (30, -44), (46, -62), 0)), hang=.4), dict(lit=.9, arms=((1, (-22, -44), (-42, -60), 0), (2, (30, -42), (49, -54), 0)), hang=-.3), dict(arms=(), d1=.8, d2=.75, lit=.4, dr=.3, hang=.8), dict(d1=0., d2=0., lit=0., sq=.96, wide=1.03, dr=.0, eyes=.5, brow=.8, key=1., fing=1.1, slv=1.4, top=(0, -3, 0), hang=0.), None)
def cast(i):
    if i in (0, 11): return idle(0)
    f = figure(**CT[i])
    if 4 <= i <= 8: sparks(f, [(CX - 4 + 44 * math.sin(n * 2.3 + i * .35), GROUND - 14 - (n * 23 + i * 9) % 96, 1.1 if n % 2 else .8) for n in range(13)], ROSE)
    if i == 10: dust(f, CX, GROUND - 1, 8, 38, .7, 5)
    return f
HT = steps(ZERO, dict(lean=17, x=5, sq=.98, d1=.6, d2=.5, dr=1.3, eyes=.2, brow=-.9, fing=0, legs=((-5, 5), (0, 0), (-5, 4), (0, 0)), hang=-2., slv=-3, key=-2., top=(-3, -6, -.10)), dict(lean=25, x=9, d1=1.0, d2=.8, eyes=.14, y=2, legs=((-7, 7), (0, 0), (-7, 5), (0, 0)), hang=-2.6, top=(-5, -10, -.18), dr=1.5), dict(lean=8, x=8, y=0, sq=.95, wide=1.03, d1=.5, d2=.4, legs=STAND, hang=2., dr=.6, eyes=.5, top=(1, -2, .05)), dict(lean=-6, x=5, sq=.98, wide=1.01, d1=.12, d2=.1, fing=1.2, hang=-1., slv=2.4, dr=.1, eyes=.8, brow=1., top=(0, 0, 0)), dict(lean=2, x=2, sq=1., wide=1., d1=.0, d2=.0, fing=1., slv=-1., brow=.8, eyes=.9, key=1.), dict(lean=0, x=1, slv=.3, brow=.5, key=.3, dr=.25), None)
def hurt(i): return idle(0) if i == 6 else figure(**HT[i])
DT = steps(ZERO, dict(HT[0]), dict(HT[1]), dict(lean=-7, x=7, y=0, sq=.98, d1=1.1, d2=.9, legs=STAND, hang=2.2, dr=.8, eyes=1.1, brow=-1., top=(1, -3, .06), fing=0), dict(lean=6, x=6, sq=1.02, d1=1.9, d2=1.7, hang=-2., lit=.7, top=(0, 0, -.03)), dict(lean=-3, robes=0, who=0, d1=2.3, d2=2.2, lit=.62, eyes=.9, dr=.4), dict(lean=2, splay=.25, y=-3, lit=.5, eyes=.7), dict(lean=-2, splay=.7, y=-8, sq=.96, wide=1.03, d1=2.1, d2=1.9, lit=.25, eyes=.5, dr=.7, top=(-2, 0, -.05)), dict(splay=1., y=-12.4, sq=.90, wide=1.07, lean=0, d1=2.4, d2=2.4, lit=.1, eyes=.35, dr=.5, top=(-3, -5, -.12)), dict(sq=.95, wide=1.03, d1=2.15, d2=1.95, lit=0, eyes=.2, top=(-6, 3, -.16)), dict(sq=.93, wide=1.04, d1=2.25, d2=2.05, eyes=.12, top=(-8, 5, -.20)), dict(eyes=.04, d2=2.1))
def free(f, k):                                                    # whoever wore them: out at last, and up
    for n, (x, dx, up, r) in enumerate(((-16, -34, 17, .0), (0, -4, 21, 1.4), (14, 26, 18, 2.8))):
        u = k - .5 * n
        if u <= 0 or u > 5.4: continue
        cx, cy = CX + 5 + x + dx * (1 - math.exp(-u * .5)) + 3 * math.sin(u * 1.7 + r), GROUND - 46 - up * u; z = min(1, .5 + u * .3); w = 2 * math.sin(u * 2 + r); q = lambda a, b: (cx + a * z + w * max(0, b) / 26, cy + b * z)
        m = ring([q(-5, -8), q(0, -14), q(5, -8), q(9, 2), q(10, 16), q(8, 27), q(4, 21), q(0, 29), q(-4, 21), q(-9, 26), q(-10, 14), q(-9, 2)]); e = (np.hypot(X - q(-2.4, -6)[0], (Y - q(-2.4, -6)[1]) / 1.5) < 1.3) | (np.hypot(X - q(1.8, -6)[0], (Y - q(1.8, -6)[1]) / 1.5) < 1.3); m &= Y > 3; v = relief(m, 6); f.glow(np.where(m & ~e & (BAYER < 1.25 - .2 * u), (.15 + .85 * v) * (1.05 - .1 * u), 0), ROSE)
def death(i):
    f = figure(**DT[min(i, len(DT) - 1)])
    if i >= 4: free(f, (i - 3) * .9)
    if 7 <= i <= 9: dust(f, CX + 4, GROUND - 1, 11, 52, 1.2 - .3 * (i - 7), 6)
    f.gone = {11: .10, 12: .27, 13: .47, 14: .68, 15: .90, 16: 9}.get(i, 0); return f
CLIPS = dict(idle=(idle, 24), attack=(attack, 10), cast=(cast, 12), hurt=(hurt, 7), death=(death, 17)); STRIKES = dict(attack=[5]); VOICE, LIGHT, BITS = 'mannequin', ROSE, TEAL
