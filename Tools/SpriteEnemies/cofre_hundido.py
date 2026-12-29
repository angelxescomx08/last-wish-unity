"""Cofre Hundido: it went down with the ship and the sea has furnished it. Two clams live on its lid, and it looks through their pearls."""
import kit; CANVAS = (264, 158, 164, 138); kit.canvas(*CANVAS)
from kit import *
TEAK = ramp('0b1620', '17323c', '27565a', '46847a', '7fb79a', 'c4e2b8'); RUST = ramp('240e18', '5c2320', 'a14a28', 'd98440', 'f7c582'); GOLD = ramp('4a2210', 'a05e14', 'e2a424', 'fbe06a', 'fffbd0'); SHELL = ramp('4a1238', '9c3462', 'e0708a', 'f8b4a8', 'fff0dc'); REEF = ramp('4a0a28', 'a01c3c', 'e0483c', 'ff9a6a'); KELP = ramp('0c241c', '1c5230', '4a8c30', '9cc848'); SAND = ramp('2c1e30', '64485a', 'a4826e', 'd8bc8c', 'f4e4b4'); MAW = ramp('07060e', '1a0e1e', '3a1a30'); CRUST = ramp('4c4a62', '9a98a0', 'dcd8c4', 'fffff0'); PEARL = ramp('0e4a62', '28a8b4', '96f0dc', 'fcfff0')
PALETTE = TEAK + RUST + GOLD + SHELL + REEF + KELP + SAND + MAW + CRUST
UU, DD, HB = 56., 32., 23.                                         # how long it is, how deep, and how tall its box
#  open: the turn of the lid; r: how it tips on its front edge; lids: how far the two clams part; look: where the pearls look; lock: where the padlock swings; late: what the kelp still does; coins: what is in the air
BASE = dict(x=0., y=0., lean=0., sq=1., wide=1., r=0., open=.80, eyes=.95, brow=1., look=(-1.6, .4), lock=0., late=0., lift=0., coins=(), gold=1., bolt=0., lid=(0., 0., 0.), spill=0., t=0.)
def figure(**kw):
    p = dict(BASE); p.update(kw); f = Fig(); at = bend(p['x'], p['y'], p['lean'], p['sq'], p['wide'], tall=70); tip = about((-30, -4) if p['r'] < 0 else (20, 0), p['r']); G = lambda q: at(tip(q)); S = lambda u, v, w: G((-39 + u * .92 + w * .62, -9.4 + u * .17 - v - w * .32)); th = p['open']; c, s = math.cos(th), math.sin(th); lx, ly, lr = p['lid']
    off = about((8, -36), lr, (lx, ly)); Z = lambda u, a, b: G(off((-39 + u * .92 + (DD + a * c + b * s) * .62, -9.4 + u * .17 - (HB - a * s + b * c) - (DD + a * c + b * s) * .32))); back = lambda q: (sum((q[k][0] * q[(k + 1) % len(q)][1] - q[(k + 1) % len(q)][0] * q[k][1]) for k in range(len(q)))) < 0
    grain = lambda: .26 * (noise((X - p['x']) * .13, (Y + p['y']) * .85, 5) - .5) + .16 * (noise(X * .4, Y * .4, 9) - .5)
    # the coral that has grown on its back
    a = Z(UU * .80, -3, 11)
    for L, w in ((((0, 2), (4, -7), (10, -13), (11, -22)), (3.2, 2.6, 2., 1.5)), (((5, -8), (13, -9), (18, -15)), (2.2, 1.8, 1.4)), (((9, -13), (4, -18), (3, -25)), (1.9, 1.6, 1.3)), (((14, -10), (22, -9), (25, -13)), (1.7, 1.5, 1.2))):
        q = [(a[0] + x + p['late'] * y * -.05, a[1] + y) for x, y in L]; f.limb(q, w, REEF, .08, n=30); f.orb(q[-1][0], q[-1][1], w[-1] + .5, w[-1] + .4, REEF, .22, line=REEF[1])
    # what there is inside: the dark, the lining of the lid and the gold
    f.slab([S(0, HB, 0), S(UU, HB, 0), S(UU, HB, DD), S(0, HB, DD)], MAW, .1)
    if th > .08:
        u = [Z(1, -DD, 0), Z(UU - 1, -DD, 0), Z(UU - 1, 0, 0), Z(1, 0, 0)]
        if back(u) or True: f.slab(u, MAW, .62, 0, 1.1)
        for k in (.22, .5, .78): f.stroke([Z(UU * k, -DD, 0), Z(UU * k, 0, 0)], MAW[0], .7)
    if p['gold'] > .05 and th > .12:
        g = p['gold']; m = f.form([S(2, HB - 5, 3), S(6, HB + 1.5 * g, 8), S(17, HB + 4 * g, 12), S(28, HB + 3 * g, 12), S(40, HB + 5.4 * g, 14), S(50, HB + 1.5 * g, 10), S(UU - 2, HB - 5, 4)], GOLD, 4, .02, .5)
        for k in range(17):
            u, w = 5 + (k * 17.3) % 46, 4 + (k * 7.7) % 12; q = S(u, HB + (1 + 4.4 * math.sin(math.pi * u / UU) ** .7 - w * .18) * g, w); n = (np.hypot((X - q[0]) / 3.1, (Y - q[1]) / 1.7) < 1) & m; f.ink(n, GOLD, .52 + .16 * (k % 3), .2); f.stroke([(q[0] - 2, q[1] - .8), (q[0] + 1, q[1] - 1.2)], GOLD[4], .5, m)
    # the teeth of above: barnacles, one beside the other
    for k in range(9):
        if th < .1: break
        u = 4 + k * 6.; h = (6.5, 4.6, 5.6, 3.8, 5., 4., 6., 4.4, 6.8)[k] * min(1, th * 3); q = Z(u, -DD, .5); f.form([(q[0] - 3.1, q[1] - 1), (q[0] - 1.3, q[1] + h), (q[0] + 1.1, q[1] + h), (q[0] + 3.1, q[1] - .4)], CRUST, 2, .04, line=MAW[0]); f.stroke([(q[0] - .6, q[1] + h - .6), (q[0] + .6, q[1] + h - .5)], CRUST[0], .6)
    # the lid, board by board, and its end
    D = [(-DD, 0), (-DD - .6, 5.5), (-DD + 3, 11), (-DD + 9.5, 15), (-DD + 16, 16.4), (-DD + 23, 15), (-3, 11), (.4, 5.5), (0, 0)]; lit = (.66, .80, .92, .84, .60, .42, .3, .2)
    for k in range(8):
        q = [Z(0, *D[k + 1]), Z(UU, *D[k + 1]), Z(UU, *D[k]), Z(0, *D[k])]
        if not back(q[::-1]) or k > 5: continue
        m = poly(q); f.part(m, TEAK, lit[k] + grain() - .12 * (k == 0), line=TEAK[0] if k else None)
        for u in (7, UU * .5, UU - 7):
            b = [Z(u - 2.6, *D[k + 1]), Z(u + 2.6, *D[k + 1]), Z(u + 2.6, *D[k]), Z(u - 2.6, *D[k])]; f.slab(b, RUST, lit[k] - .04, .3)
    q = [Z(UU, *z) for z in D]; m = poly(q); f.part(m, TEAK, .34 + grain() + .1 * (Y < Z(UU, -DD / 2, 9)[1])); f.stroke(q, RUST[2], 1.3, m, 60); f.stroke([Z(UU, -DD + 2, 5), Z(UU, -2, 5)], TEAK[0], .7, m)
    f.stroke([Z(0, -DD - .4, .4), Z(UU, -DD - .4, .4)], RUST[3], .9); f.stroke([Z(1, -DD + 3.4, 11.4), Z(UU - 1, -DD + 3.4, 11.4)], TEAK[5], .45)
    # the teeth of below: what is left of the rim
    for k, h in enumerate((5.6, 3.4, 4.6, 0, 3., 4.8, 3.6, 5.8)):
        if th < .12 or not h: continue
        q = S(4 + k * 6.9, HB, .5); f.form([(q[0] - 3, q[1] + 2), (q[0] - .9, q[1] - h), (q[0] + 1.3, q[1] - h), (q[0] + 3, q[1] + 2)], CRUST, 2, -.04, line=MAW[0]); f.stroke([(q[0] - .4, q[1] - h + .6), (q[0] + .8, q[1] - h + .7)], CRUST[0], .6)
    # the box: its front, its end, its irons
    for u, w in ((UU - 3, DD - 3), (4, 2), (UU - 4, 2)): q = S(u, -1, w); f.orb(q[0], min(GROUND - 1.6, q[1]), 4.2, 3.2, RUST, -.1)
    F = [S(0, HB, 0), S(UU, HB, 0), S(UU, 0, 0), S(0, 0, 0)]; m = poly(F); f.part(m, TEAK, .74 - .013 * (Y - F[0][1]) + grain())
    for v in (7.4, 15.2): f.stroke([S(0, v, 0), S(UU, v, 0)], TEAK[0], .75, m); f.stroke([S(0, v - 1, 0), S(UU, v - 1, 0)], TEAK[4], .4, m)
    E = [S(UU, HB, 0), S(UU, HB, DD), S(UU, 0, DD), S(UU, 0, 0)]; e = poly(E); f.part(e, TEAK, .36 + grain())
    for v in (7.4, 15.2): f.stroke([S(UU, v, 0), S(UU, v, DD)], TEAK[0], .75, e)
    for u in (7, UU - 7): f.slab([S(u - 2.6, HB, 0), S(u + 2.6, HB, 0), S(u + 2.6, 0, 0), S(u - 2.6, 0, 0)], RUST, .52, .3, .3); [f.flat(np.hypot(X - S(u, v, 0)[0], Y - S(u, v, 0)[1]) < 1.1, RUST[4]) for v in (4, 11.4, 19)]
    f.slab([S(0, HB, 0), S(UU, HB, 0), S(UU, HB - 3.4, 0), S(0, HB - 3.4, 0)], RUST, .66, .2); f.slab([S(UU, HB, 0), S(UU, HB, DD), S(UU, HB - 3.4, DD), S(UU, HB - 3.4, 0)], RUST, .36); f.slab([S(UU, HB, DD - 5), S(UU, HB, DD), S(UU, 0, DD), S(UU, 0, DD - 5)], RUST, .3)
    f.stroke([S(0, HB - .4, 0), S(UU, HB - .4, 0)], RUST[4], .5)
    q = S(UU, 13, DD * .52); f.stroke([(q[0] - 5, q[1] + 1), (q[0] - 4, q[1] + 7), (q[0] + 2, q[1] + 6), (q[0] + 4, q[1] - 2)], RUST[3], 1.1)                          # its handle
    # a starfish, and barnacles in a corner
    q = S(UU * .73, 8.6, 0); f.form([(q[0] + math.cos(j * tau / 10 - 1.4) * (6.6 if j % 2 == 0 else 2.7), q[1] + math.sin(j * tau / 10 - 1.4) * (6.2 if j % 2 == 0 else 2.6)) for j in range(10)], REEF, 3, .12, .2)
    for j in range(5): f.stroke([(q[0] + math.cos(j * tau / 5 - 1.4) * 1.4, q[1] + math.sin(j * tau / 5 - 1.4) * 1.4), (q[0] + math.cos(j * tau / 5 - 1.4) * 4.4, q[1] + math.sin(j * tau / 5 - 1.4) * 4.2)], REEF[3], .45)
    for u, v, z in ((13, 3.4, 2.4), (17.4, 5.4, 1.9), (13.6, 8, 1.8)): q = S(u, v, 0); f.orb(q[0], q[1], z, z * .9, CRUST, .02); f.flat(np.hypot(X - q[0], Y - q[1] + .4) < .8, CRUST[0])
    # the plate of the lock, and the padlock that hangs from the lid
    bo = p['bolt']; q = S(UU * .5, HB - 9, 0); f.form([(q[0] - 6, q[1] - 5.6), (q[0] + 6, q[1] - 4.6), (q[0] + 5.4, q[1] + 4.4), (q[0], q[1] + 7.6), (q[0] - 5.4, q[1] + 3.4)], GOLD, 3, -.12); f.flat(np.hypot(X - q[0], Y - q[1] - .4) < 1.9, MAW[0]); f.flat(poly([(q[0] - .9, q[1]), (q[0] + .9, q[1]), (q[0] + 1.8, q[1] + 4.6), (q[0] - 1.8, q[1] + 4.6)]), MAW[0])
    if bo > .1:                                                    # the chain that it keeps for this, thrown round all of it
        L = [S(-1.5, 8, -.5)] + [S(UU * j / 9, 12 - 2.4 * math.sin(math.pi * j / 9) * (2 - bo) - (3 if j in (4, 5) else 0), -.5) for j in range(1, 9)] + [S(UU + .8, 9.4, -.5), S(UU + .8, 8, DD * .5), S(UU + .8, 9.6, DD)]
        for j in range(25):
            z, z2 = curve(L, j / 24.), curve(L, min(1, j / 24. + .02)); g = math.atan2(z2[1] - z[1], z2[0] - z[0]) if j < 24 else -.5; n = tube([(z[0] - 2.3 * math.cos(g), z[1] - 2.3 * math.sin(g)), (z[0] + 2.3 * math.cos(g), z[1] + 2.3 * math.sin(g))], (2.3, 2.3) if j % 2 == 0 else (1.2, 1.2), 10)[0]; f.part(n, GOLD, .52 + .16 * (j % 2) - .24 * (j > 18)); f.flat(np.hypot(X - z[0], Y - z[1]) < .8, GOLD[0]) if j % 2 == 0 else None
    # two clams on the edge of the lid: they open, and what is in them looks at her
    for u, k in ((15.5, 1), (41, -1)):
        q = Z(u, -DD + 1.4, 11.4); o = p['eyes']; g = .30 * k * p['brow'] + .06; w = 8.6 if k > 0 else 9.4; K = lambda *L, e=0.: [(q[0] + (x * math.cos(g + e) - y * math.sin(g + e)), q[1] - 2 + (x * math.sin(g + e) + y * math.cos(g + e))) for x, y in L]
        f.form(K((-w, .5), (-w * .75, 4.6), (0, 7), (w * .75, 4.6), (w, .5), (0, -1)), SHELL, 3, -.02); [f.stroke(K((x * .5, 1), (x, 5)), SHELL[1], .5) for x in (-5.4, -2, 2, 5.4)]
        h = 5.4 * o; f.flat(ring(K((-w + .6, 0), (-w * .6, -h * 1.1 - .6), (0, -h * 1.45 - .8), (w * .6, -h * 1.1 - .6), (w - .6, 0), (w * .5, 2.4), (-w * .5, 2.4))), MAW[0])
        if o > .2:
            z = K((p['look'][0], -h * .5 + 1.4 + p['look'][1]))[0]; d = np.hypot(X - z[0], Y - z[1]); m = (d < 4.5) & ring(K((-w + 1, .6), (-w * .6, -h * 1.05), (0, -h * 1.4), (w * .6, -h * 1.05), (w - 1, .6), (0, 3.4))); f.glow(np.where(m, 1.12 - np.hypot(X - z[0] + 1.2, Y - z[1] + 1.2) / 6.4, 0), PEARL); f.flat(m & (np.hypot(X - z[0] + 1.3, Y - z[1] - .1) < 1.35), MAW[0])
        top = K((-w - .4, -h * .55), (-w * .86, -h * .8 - 5), (-w * .4, -h * .95 - 9), (0, -h - 9.8), (w * .4, -h * .95 - 9), (w * .86, -h * .8 - 5), (w + .4, -h * .55), (w * .5, -h * 1.25 - .4), (0, -h * 1.5 - .6), (-w * .5, -h * 1.25 - .4)); f.form(top, SHELL, 4, .10)
        for x in (-.62, -.32, 0, .32, .62): f.stroke(K((x * w * .8, -h * (1.45 - .5 * abs(x)) - 1), (x * w * 1.25, -h * (1 - .1 * abs(x)) - 9.2 + 4 * abs(x) ** 1.6 * 2)), SHELL[1], .5)
        f.stroke(K((-w * .5, -h * .95 - 8), (-w * .1, -h - 8.8)), SHELL[4], .6)
    hs = Z(UU * .5, -DD - .6, 2); sw = p['lock']; J = lambda x, y: (hs[0] + x * math.cos(sw) - y * math.sin(sw), hs[1] + x * math.sin(sw) + y * math.cos(sw)); f.slab([J(-2.6, -4), J(2.6, -4), J(2.2, 5), J(-2.2, 5)], RUST, .72, .4)
    m = tube([J(-3, 9), J(-3.2, 5.4), J(0, 3), J(3.2, 5.4), J(3, 9)], (1.1, 1.1), 24)[0]; f.part(m, CRUST, .5); f.form([J(-5.6, 8), J(5.6, 8), J(5.8, 14), J(3, 17.6), J(-3, 17.6), J(-5.8, 14)], RUST if bo < .5 else GOLD, 3, .16); q = J(0, 11.6); f.flat(np.hypot(X - q[0], Y - q[1]) < 1.3, MAW[0]); f.stroke([q, J(0, 14.6)], MAW[0], .7)
    # kelp: what combed it on the way down
    for (u, w0), L, z in (((UU - .5, 6), 27, 2.4), ((UU - .5, 13), 19, 2.1), ((UU - .5, 21), 24, 2.2)):
        a = Z(u, -DD + w0, 11 if w0 > 8 else 8); la = p['late']; q = [a, (a[0] + 2.4 + la * .8, a[1] + L * .3), (a[0] + .4 + la * 2.4, a[1] + L * .64), (a[0] + 2.6 + la * 4.2, a[1] + L)]; q = [(x, min(GROUND - 1, y)) for x, y in q]; f.limb(q, (1.6, z, z, .6), KELP, -.02, n=36); f.stroke(q, KELP[3], .4, n=50)
    # its bed of sand, and what jumps
    m = f.form([(CX - 49, GROUND + 1), (CX - 40, GROUND - 3), (CX - 27, GROUND - 5.6), (CX - 12, GROUND - 3.4), (CX + 3, GROUND - 1.8), (CX + 16, GROUND - 3.6), (CX + 31, GROUND - 6), (CX + 42, GROUND - 2.6), (CX + 50, GROUND + 1)], SAND, 4, .06, .5)
    for a, b in ((-41, -24), (-20, -4), (8, 24), (28, 41)): f.stroke([(CX + a, GROUND - 1), (CX + (a + b) / 2, GROUND - 2.4), (CX + b, GROUND - .6)], SAND[1], .55, m)
    for k in range(int(6 * p['spill'])): f.orb(CX + p['x'] - 44 + (k * 23) % 30 - 5 * p['spill'], GROUND - 1.4 - (k % 3) * 1.3, 3.1, 1.6, GOLD, .22)
    for x, y, a in p['coins']: f.orb(CX + x, min(GROUND - 1.4, GROUND + y), 1.2 + 2.2 * abs(math.cos(a)), 3.2, GOLD, .16)
    low = Y > GROUND + 1; f.solid &= ~low; f.lit &= ~low; f.p = p; return f
def bubbles(f, L):                                                 # air that had been in there since it sank
    for x, y, r in L: d = np.hypot(X - CX - x, Y - GROUND - y); f.glow(np.where(np.abs(d - r) < .62, .62, 0) + np.where(np.hypot(X - CX - x + r * .4, Y - GROUND - y + r * .4) < .8, .95, 0), PEARL)
def idle(i):
    t, b, l, l2, l3 = sway(i); c = {13: .55, 14: .16, 15: .10, 16: .70, 17: 1.02, 18: .92}.get(i, .80 + .05 * b)      # now and then it clacks, to see whether it still can
    f = figure(open=c, sq=1 + .012 * b - (.03 if i in (14, 15) else 0), lean=1.1 * l, late=.9 * l2 + (.8 if i in (15, 16) else 0), lock=.10 * l2 + {15: -.2, 16: .35, 17: .5, 18: .2, 19: -.2}.get(i, 0), lift=0, eyes={5: .45, 6: .08, 7: .5, 14: .6, 15: .55}.get(i, .95), look=(-1.6 + (1.8 if 8 < i < 13 else 0), .4), t=t)
    k = (i - 16) % 24
    if i > 15: bubbles(f, [(-22 - 2 * math.sin(k * 1.1), -36 - 7 * k, 2.6), (-12 + 1.6 * math.sin(k * .9 + 1), -30 - 6.4 * k, 1.8)][:1 if k > 5 else 2 if k > 0 else 1])
    return f
FLY = ((-26, -46, .3), (6, -58, 1.2), (-10, -66, 2.2), (20, -50, .8))
def toss(k, x0=0., s=1.): return tuple((x0 + s * (x * (1 + .5 * k)), y - 26 * k + 40 * k * k, a + 1.7 * k) for x, y, a in FLY)
AT = steps(BASE, None, dict(sq=.95, wide=1.03, lean=4, open=.55, late=-.5, lock=.15), dict(sq=.90, wide=1.05, lean=9, r=.08, open=.30, brow=1.5, eyes=.7, late=-1., lock=.3, x=4), dict(sq=1.0, wide=1., lean=8, r=.26, open=1.15, x=7, y=3, eyes=1.1, late=-1.6, lock=-.5), dict(sq=1.05, wide=.98, lean=-12, r=-.10, open=1.62, x=-28, y=22, eyes=1.15, late=2.2, lock=.9), dict(sq=.93, wide=1.06, lean=-12, r=-.38, open=.04, x=-46, y=1, eyes=.75, brow=1.7, late=3., lock=-.5, coins=toss(.2, -62)), dict(r=-.34, open=.12, late=.6, lock=.3, sq=.95, coins=toss(.7, -62)), dict(sq=1., wide=1., lean=-3, r=-.06, open=.5, x=-34, y=9, late=-1., lock=.5, brow=1.2, eyes=.9, coins=toss(1.15, -62)), dict(sq=.95, wide=1.03, lean=3, r=0., open=.7, x=-15, y=0, late=-1.4, lock=-.4, brow=1., coins=toss(1.5, -62)), dict(sq=1.01, wide=1., lean=1, open=.85, x=-4, y=2, late=.4, lock=.15, eyes=.95, coins=()))
def attack(i):
    f = idle(0) if i == 0 else figure(**AT[i])
    if i == 5: f.glow(blast(CX - 97, GROUND - 14, 14, 1.1, 3), FIRE); dust(f, CX - 58, GROUND - 1, 9, 34, 1.1, 3, SAND[:4]); sparks(f, [(CX - 88 + math.cos(k * .9) * (18 + 5 * (k % 3)), GROUND - 24 + math.sin(k * .9) * (14 + 4 * (k % 2)), 1.1) for k in range(7)])
    if i == 6: dust(f, CX - 58, GROUND - 2, 9, 40, .7, 3, SAND[:4]); sparks(f, [(CX - 88 + math.cos(k * .9) * (25 + 6 * (k % 3)), GROUND - 22 + math.sin(k * .9) * 20, .8) for k in range(7)])
    return f
CT = steps(BASE, None, dict(sq=1.03, open=1.05, lock=-.2, late=.3, eyes=1.05), dict(sq=1.07, wide=.98, open=1.35, lean=3, lock=-.5, late=.8, y=0, eyes=1.1), dict(sq=.97, wide=1.03, open=.45, lean=-2, lock=.5, eyes=.8, brow=1.4), dict(sq=.86, wide=1.08, open=0., lean=-2, lock=0., eyes=.35, bolt=.4, late=2., brow=1.6), dict(sq=.95, wide=1.04, late=-1., eyes=.06, bolt=1.), dict(sq=.98, wide=1.02, late=.6), dict(sq=.97, late=0.), dict(eyes=.45, brow=1.2), dict(sq=.99, wide=1.01, open=.22, eyes=.8, bolt=0., lock=.4), dict(sq=1.01, wide=1., open=.72, eyes=.95, brow=1., lock=-.25, late=-.4, lean=0), None)
def cast(i):
    if i in (0, 11): return idle(0)
    f = figure(**CT[i]); x, y = CX - 8, GROUND - 19
    if 4 <= i <= 8:                                                # clonc: a gleam goes over all of it
        k = i - 4; q = (X - CX) * .75 + (Y - GROUND) * .66; w = -84 + 24 * k; m = f.solid & (np.abs(q - w) < 2.2) & (Y < GROUND - 6); f.flat(m & (f.rgb[..., 1] > 60), TEAK[5])
    if i == 4: f.glow(blast(x + 2, y, 9, 1., 2), PEARL); dust(f, CX, GROUND - 5, 9, 46, .9, 5, SAND[:4]); f.air &= Y < GROUND + 1
    if i in (5, 6): sparks(f, [(x + math.cos(k * .8 + .3) * (12 + 5 * (i - 4)), y + math.sin(k * .8 + .3) * (10 + 4 * (i - 4)), 1.) for k in range(8)], PEARL)
    return f
HT = steps(BASE, dict(x=7, lean=8, r=.20, open=1.25, eyes=.2, brow=-.6, lock=-.8, late=-2.4, sq=.98, coins=toss(.25)), dict(x=12, lean=11, r=.30, y=3, open=1.45, eyes=.12, lock=-1.1, late=-3., coins=toss(.6)), dict(x=11, lean=3, r=.08, y=0, sq=.93, wide=1.04, open=.75, eyes=.5, brow=.4, lock=.7, late=1.6, coins=toss(1.0)), dict(x=7, lean=-3, r=0., sq=.97, wide=1.02, open=.55, eyes=.8, brow=1.3, lock=-.4, late=.8, coins=toss(1.35)), dict(x=3, lean=1, sq=1., wide=1., open=.85, lock=.2, late=-.5, brow=1.2, coins=()), dict(x=1, lean=0, open=.82, lock=-.08, late=-.1, eyes=.95, brow=1.), None)
def hurt(i): return idle(0) if i == 6 else figure(**HT[i])
DT = steps(BASE, dict(HT[0]), dict(HT[1]), dict(x=10, lean=4, r=.05, y=0, open=1.75, eyes=1.15, brow=-1., lock=.6, late=1.4, sq=1.02, coins=toss(.9)), dict(open=1.9, r=-.10, lean=-3, x=8, eyes=1.1, lock=-.4, late=.4, gold=.8, spill=.35, coins=toss(1.3)), dict(open=1.8, r=-.16, lean=-5, x=6, gold=.45, spill=.8, sq=.98, eyes=.9, coins=()), dict(open=1.35, r=-.06, lean=-1, x=5, gold=.1, spill=1.2, lid=(3, -9, .12), lock=.8, late=-1.6, eyes=1.1, brow=-1.3), dict(open=.5, r=0., lean=0, gold=0., spill=1.5, lid=(-2, -6, -.10), eyes=.8, sq=.97, late=-2., lock=.3), dict(open=-.05, lid=(-6, 4, -.24), sq=.90, wide=1.04, eyes=.5, late=2., lock=.5, spill=1.7), dict(lid=(-6, 3, -.20), sq=.93, eyes=.35, brow=-1., late=.4, lock=.25, y=-1.5), dict(lid=(-6, 3, -.21), eyes=.2, late=0., y=-3.5, lock=.2), dict(eyes=.06, y=-5))
def death(i):
    f = figure(**DT[min(i, len(DT) - 1)])
    if i in (7, 8): dust(f, CX, GROUND - 5, 10, 46, 1.2 if i == 7 else .7, 6, SAND[:4]); f.air &= Y < GROUND + 1
    if 8 <= i <= 14: k = i - 8; bubbles(f, [(-20 - 2 * math.sin(k * 1.3), -50 - 9 * k, 5.4 - .3 * k), (-8 + 2 * math.sin(k), -40 - 7.4 * k, 2.6)])          # the last air it had
    f.gone = {11: .10, 12: .27, 13: .47, 14: .68, 15: .90, 16: 9}.get(i, 0); return f
CLIPS = dict(idle=(idle, 24), attack=(attack, 10), cast=(cast, 12), hurt=(hurt, 7), death=(death, 17)); STRIKES = dict(attack=[5]); VOICE, LIGHT, BITS = 'mimic', PEARL, TEAK
