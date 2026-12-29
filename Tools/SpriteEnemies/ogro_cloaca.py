"""Ogro de las Compuertas: he was told to look after one gate. Nobody told him that he could put it down."""
import kit; CANVAS = (412, 214, 262, 190); kit.canvas(*CANVAS)
from kit import *
SKIN = ramp('2c1424', '663028', 'a4602a', 'd8963a', 'f2c661', 'fdeaa6'); IRON = ramp('10141f', '263846', '456472', '7a9ea4', 'bcd8d2'); RUST = ramp('3a1218', '85301a', 'ca652a', 'f2a656'); RED = ramp('40061a', '981428', 'de3c34', 'ff8662', 'ffd8b0'); RUBBER = ramp('0d181c', '1c3634', '335a48', '5c8c5e', '9cc886'); WATER = ramp('0a2440', '165a7c', '34a4b8', '90e6dc', 'f2fff8'); TOOTH = ramp('5c4a4c', 'b8a688', 'f0e4be', 'fffff0'); EYE = ramp('0a3c4a', '1eaab0', '94f6e0', 'fafff4')
PALETTE = SKIN + IRON + RUST + RED + RUBBER + WATER + TOOTH
#  head: place and turn; e, w: elbow and wrist of the near arm; e2, w2: of the far one; back: the near arm passes behind the head; wheel: its middle seen from the wrist, its turn and how flat it is seen (free: it goes alone, and its place is the paper's); gate: the middle of its foot, its turn, how far up its plate; front: the gate stands before him; f1, f2: near and far boot (across, up); leak: what drips
BASE = dict(x=0., y=0., lean=0., sq=1., wide=1., head=(-37., -80., 0.), jaw=.12, eyes=.8, brow=.6, e=(2., -45.), w=(-30., -38.), e2=(-58., -58.), w2=(-68., -20.), fist2=0., back=False, wheel=(-16., 17., 0., 1., 1.), free=False, slot=0., gate=(41., -28., .10, 0.), front=False, onspin=False, f1=(-4., 0.), f2=(34., 0.), leak=1., t=0., plug=0., belly=0., puddle=1.)
def wheel(f, c, r, a, sq=1., sy=1., lo=0., R_=None):
    q = lambda d, g: (c[0] + d * math.cos(g) * sq, c[1] + d * math.sin(g) * sy); rr = R_ or RED
    for k in range(5): g = a + k * tau / 5; f.limb([q(2, g), q(r * .5, g + .16), q(r - 1, g)], (2.6, 1.9, 2.3), rr, lo - .06, n=18)
    L = [q(r, a + k * tau / 20) for k in range(21)]; m, u, d = f.limb(L, (3.7, 3.7), rr, lo + .03, n=90)
    for k in range(10): g = a + (k + .5) * tau / 10; z = q(r, g); f.flat((np.hypot(X - z[0], Y - z[1]) < 1.1) & m, rr[0])
    f.orb(c[0], c[1], 5. * max(.5, sq), 5. * max(.5, sy), rr, lo + .05); f.orb(c[0], c[1], 2.4 * max(.5, sq), 2.4 * max(.6, sy), IRON, .1)
    for g in (.5, 2.2, 4.4): z = q(r, a + g); f.flat((np.hypot(X - z[0] - .6, Y - z[1] - .6) < 1.7) & m & (noise(X * .7, Y * .7, 4) > .42), RUST[1])       # where the paint has gone
def sluice(f, o, a, up, spin=None, lo=0., eyes=0., t=0.):          # the gate: two posts, a beam, a screw and a plate that goes up and down
    c, s = math.cos(a), math.sin(a); Q = lambda *L: [(o[0] + u * c + v * s, o[1] + u * s - v * c) for u, v in L]; b = 5 + 52 * up
    f.limb(Q((0, 74), (0, 98)), (2.2, 2.2), IRON, lo + .1, n=12); [f.stroke(Q((-2, v), (2, v + 1.6)), IRON[0], .5) for v in range(89, 98, 3)]
    m = f.slab(Q((-22, 4), (-22, 80), (22, 80), (22, 4)), IRON, .06)                     # what there is on the other side
    if up > .05: f.ink(m & poly(Q((-22, 4), (-22, b), (22, b), (22, 4))), WATER, .30 + .3 * noise(X * .25, Y * .12 - t * 6, 5), .5)
    P = Q((-20, b), (-20, 78), (20, 78), (20, b)); m = poly(P); cu = (X - o[0]) * c + (Y - o[1]) * s; cv = (X - o[0]) * s - (Y - o[1]) * c; streak = noise(cu * .55, cv * .06 + 3, 21); f.part(m, IRON, .56 + lo - .008 * cu + .18 * (noise(cu * .3, cv * .3, 6) - .5) + .10 * np.sin((cv - b) * .45))
    f.ink(m & (streak > .60) & (noise(cu * .3, cv * .16, 9) > .36), RUST, .50 + lo + .5 * (streak - .5), .5)
    for v in (b + 5, b + 22, b + 39, b + 56, 75):                                         # its ribs, with their rivets
        if v > 77: continue
        f.slab(Q((-20, v - 2.4), (-20, v + 2.4), (20, v + 2.4), (20, v - 2.4)), IRON, .70 + lo, .2); [f.flat(np.hypot(X - z[0], Y - z[1]) < 1.15, IRON[4 if lo > -.1 else 3]) for z in Q((-16, v), (-8, v), (8, v), (16, v))]
    vv = b + 47; q = Q((-13, vv - 5.6), (-13, vv + 5.6), (13, vv + 5.6), (13, vv - 5.6))
    if vv < 76:
        h = f.slab(q, IRON, .02)
        if eyes > .05: [f.eye(z[0], z[1], 3.8, 3.2, EYE, eyes, g, IRON[0], look=(-.6, .2), cut=h) for z, g in zip(Q((-6.4, vv - .4), (4.6, vv - .4)), (.35, -.35))]
        [f.limb(Q((u, vv - 6), (u, vv + 6)), (.95, .95), IRON, .22, n=8) for u in (-9.6, 0, 9.6)]
    for u in (-23, 23):                                                                   # the posts, that go into the beam
        n = f.slab(Q((u - 4.4, 0), (u - 4.4, 84), (u + 4.4, 84), (u + 4.4, 0)), IRON, .60 + lo - .1 * (u > 0), .35); f.ink(n & (noise(cu * .5, cv * .09, 14) > .62), RUST, .45 + lo, .5); f.stroke(Q((u - 1.6, 2), (u - 1.6, 82)), IRON[0], .55, n)
    f.form(Q((-31, 78), (-31, 89, ), (-20, 92), (20, 92), (31, 89), (31, 78)), IRON, 4, lo + .10, .2, soft=False); [f.orb(z[0], z[1], 2.2, 2.2, RUST, .12 + lo) for z in Q((-25, 84.5), (-12, 85), (12, 85), (25, 84.5))]
    f.form(Q((-30, -1), (-29, 7), (29, 7), (30, -1)), IRON, 3, lo + .04, .3, soft=False)
    for u, k in ((-27, 1.2), (26, .9)): z = Q((u, 88 - 3 * k))[0]; f.form([(z[0] - 3, z[1] - 1), (z[0] + 3, z[1] - 1), (z[0] + 2, z[1] + 9 * k), (z[0] - .6, z[1] + 14 * k), (z[0] - 2.4, z[1] + 7 * k)], RUBBER, 2, .12)     # weed that lives there
    f.top = Q((0, 98))[0]
    if spin is not None: wheel(f, f.top, 18., spin, 1., 1., .02)
def figure(**kw):
    p = dict(BASE); p.update(kw); f = Fig(); at = bend(p['x'], p['y'], p['lean'], p['sq'], p['wide'], tall=100, dip=.06); P = lambda *L: [at(q) for q in L]; g_ = lambda x, y=0: (CX + p['x'] + x, min(GROUND + .6, GROUND + y))
    if p['puddle'] > .05:
        z = p['puddle']; m = ball(CX + 6, GROUND + .4, 88 * z, 5.6)[0] | ball(CX - 58, GROUND + 1, 34 * z, 4.)[0] | ball(CX + 70, GROUND + .8, 32 * z, 3.4)[0]; m &= Y < GROUND + 3; f.ink(m, WATER, .36 - .05 * (Y - GROUND) + .22 * (noise(X * .08, Y * .7, 4) - .5), .5)
        for x, w in ((f_x := p['f1'][0], 24), (p['f2'][0], 22), (62, 13)): e = np.abs(np.hypot((X - CX - x) / w, (Y - GROUND) / 3.4) - 1); f.flat(m & (e < .09) & (noise(X * .2 + x, Y, 6) > .36), WATER[3])
    ga = p['gate']; go = at((ga[0], ga[1])) if not p['front'] else (CX + ga[0], GROUND + ga[1]); gr = ga[2] + (p['lean'] * .012 if not p['front'] else 0)
    if not p['front']:
        sluice(f, go, gr, ga[3], p['wheel'][2] if p['onspin'] else None, -.08, 0, p['t'])
        if p['leak'] > .1:                                         # it has always leaked a little
            for k, u in enumerate((14, 22, 28)): q = (go[0] + u * math.cos(gr) + 4, go[1] + 2); y = (p['t'] * 2 + k * .37) % 1; f.glow(np.clip(1.15 - np.hypot(X - q[0] - 2, (Y - q[1] - (GROUND - q[1]) * y * y) * .55) / 1.9, 0, 1) * (~f.solid), DROP)
    # far arm: down to the floor, on its knuckles
    e2, w2 = p['e2'], p['w2']; sh = (-22, -80); f.limb(P(sh, ((sh[0] + e2[0]) / 2 - 3, (sh[1] + e2[1]) / 2 - 3), e2, ((e2[0] + w2[0]) / 2 - 2, (e2[1] + w2[1]) / 2), w2), (12, 11.5, 10.5, 11.6, 8.6), SKIN, -.17, spots, n=44); knuckles(f, at(w2), at(e2), p['fist2'], -.12)
    # far leg
    x, y = p['f2']; a, b = at((30, -34)), g_(x, y); f.form([(a[0] - 11, a[1]), (a[0] + 14, a[1] - 2), (b[0] + 12, b[1] - 12), (b[0] + 10, b[1] - 6), (b[0] - 9, b[1] - 6), (b[0] - 11, b[1] - 16)], RUBBER, 7, -.16, .15); boot(f, b, -.14)
    # the trunk: a hill that leans over her
    f.form(P((42, -28), (49, -50), (45, -76), (30, -95), (8, -102), (-13, -97), (-26, -83), (-30, -62), (-28, -42), (-14, -26), (12, -22)), SKIN, 17, .0, .16)
    for x, y, r in ((24, -88, 3), (33, -78, 2.4), (18, -93, 2), (38, -66, 2.8), (29, -69, 1.7), (-2, -96, 2.2)): q = at((x, y)); f.flat((np.hypot(X - q[0], (Y - q[1]) * 1.3) < r) & f.solid, SKIN[2])
    # waders up to where his chest would be, with one strap that still does its work
    bl = p['belly']; f.form(P((-29 - 3 * bl, -50), (-14, -56), (6, -53), (26, -56), (48, -60), (49, -40), (42, -24), (24, -15), (0, -14), (-20, -20), (-31 - 4 * bl, -36)), RUBBER, 12, .02, .14); f.limb(P((-29 - 3 * bl, -50), (-14, -56), (6, -53), (26, -56), (48, -60)), (2.2, 2.2), RUBBER, .16, n=40)
    f.stroke(P((-22, -44), (-8, -40), (8, -42)), RUBBER[1], .8); f.stroke(P((14, -52), (17, -36), (12, -20)), RUBBER[1], .8); f.stroke(P((15.6, -52), (18.6, -36), (13.6, -20)), RUBBER[3], .5)
    q = P((-18, -40), (-6, -42), (-4, -30), (-17, -28)); f.slab(q, RUBBER, .74); [f.stroke([q[k], q[(k + 1) % 4]], RUBBER[4], .5) for k in range(4)]; [f.stroke([(z[0] - 1.4, z[1] - 1.4), (z[0] + 1.4, z[1] + 1.4)], TOOTH[2], .5) for z in q]     # a patch
    f.limb(P((-17, -54), (-12, -74), (-4, -90), (6, -101)), (2.6, 2.6), RUBBER, .10, n=30); z = at((-17, -55)); f.orb(z[0], z[1], 3.2, 3.2, IRON, .15)
    # near leg
    x, y = p['f1']; a, b = at((0, -34)), g_(x, y); f.form([(a[0] - 16, a[1] + 1), (a[0] + 2, a[1] - 5), (a[0] + 17, a[1] + 2), (b[0] + 14, b[1] - 14), (b[0] + 11, b[1] - 6), (b[0] - 10, b[1] - 6), (b[0] - 13, b[1] - 16)], RUBBER, 9, .05, .14); f.stroke([(a[0] - 8, a[1] + 12), (a[0] + 1, a[1] + 15), (a[0] + 11, a[1] + 11)], RUBBER[1], .8); boot(f, b, .05)
    wc = p['wheel']; hold = not p['onspin'] and not p['free']; wz = at(p['w']); W0 = (wz[0] + wc[0], min(GROUND - 23.5 * wc[4], wz[1] + wc[1]))
    def near():
        s0, e, w = (8., -84.), p['e'], p['w']
        if hold: wheel(f, W0, 20., wc[2], wc[3], wc[4])
        f.limb(P(s0, ((s0[0] + e[0]) / 2 + 5, (s0[1] + e[1]) / 2 - 1), e, ((e[0] + w[0]) / 2 + 1, (e[1] + w[1]) / 2 + 3), w), (15, 14, 11.4, 13.6, 8.8), SKIN, .05, spots, n=54)
        q = at(((s0[0] + e[0]) / 2 + 2, (s0[1] + e[1]) / 2)); f.stroke([(q[0] - 8, q[1] - 5), (q[0] - 4, q[1] - 8), (q[0] + 2, q[1] - 8.6)], SKIN[5], .7)
        a, b = at(e), at(w); d = math.atan2(b[1] - a[1], b[0] - a[0]); B = lambda *L: [(b[0] + u * math.cos(d) - v * math.sin(d), b[1] + u * math.sin(d) + v * math.cos(d)) for u, v in L]
        f.limb(B((-5, -9), (-4, 0), (-5, 9)), (3.4, 3.8, 3.4), IRON, .02, n=16); [f.flat(np.hypot(X - z[0], Y - z[1]) < 1., RUST[3]) for z in B((-4.4, -5), (-4, 0), (-4.4, 5))]      # the shackle of a gate that got away
        f.form(B((-1, -8), (7, -10), (14, -8), (16, 0), (14, 8), (6, 10), (-1, 8)), SKIN, 5, .08)
        for k in range(4): v = -7.4 + k * 5; f.limb(B((9, v), (15.4, v + .3), (15, v + 1.6), (9.6, v + 2)), (2.5, 2.6, 2.4, 2.), SKIN, .13 - .02 * k, n=14)
        f.limb(B((3, 8.6), (9, 10.6), (13, 7)), (2.8, 2.6, 2.), SKIN, .02, n=12)
    if p['free']: wheel(f, (CX + wc[0], min(GROUND - 23.5 * wc[4] + .5, GROUND + wc[1])), 20., wc[2], wc[3], wc[4])
    if p['back']: near()
    skull(f, p, at)
    if p['front'] == 2: p['front'] = True
    if p['front']:
        sluice(f, go, gr, ga[3], wc[2] if p['onspin'] else None, .02, p['slot'], p['t'])
    if not p['back']: near()
    f.p = p; return f
DROP = ramp('1c6a80', '40b8c0', 'a8f4e4', 'fafffa')
spots = lambda q, d: .14 * (noise(X * .28, Y * .28, 13) - .5) - .10 * (noise(X * .2, Y * .2, 31) > .74)
def boot(f, b, lo):
    x, y = b; f.form([(x - 25, y), (x - 27, y - 6), (x - 20, y - 11.4), (x - 10, y - 14), (x + 12, y - 14), (x + 14, y - 5), (x + 13, y)], RUBBER, 5, lo + .06); f.limb([(x - 12, y - 14), (x, y - 13), (x + 13, y - 14.6)], (2., 2.), RUBBER, lo + .2, n=14); f.stroke([(x - 25, y - 2.4), (x + 13, y - 2.4)], RUBBER[4 if lo > 0 else 3], .7); f.stroke([(x - 22, y - 7.4), (x - 18, y - 9.4)], RUBBER[4], .7)
def knuckles(f, w, e, turn, lo):
    d = math.atan2(w[1] - e[1], w[0] - e[0]) + turn; B = lambda *L: [(w[0] + u * math.cos(d) - v * math.sin(d), min(GROUND + .6, w[1] + u * math.sin(d) + v * math.cos(d))) for u, v in L]
    f.form(B((-3, -9), (6, -11), (15, -9), (18, 0), (15, 9), (6, 10), (-3, 8)), SKIN, 6, lo)
    for k in range(4): v = -7.6 + k * 5; f.limb(B((9, v), (17, v), (16, v + 1)), (2.7, 2.9, 2.2), SKIN, lo + .10, n=12)
def skull(f, p, at):
    hx_, hy_, r = p['head']; c, s = math.cos(r), math.sin(r); z0 = at((hx_, hy_)); k_ = max(.80, p['sq']); K = lambda *L: [(z0[0] + q[0] * c - q[1] * s, min(GROUND + .6, z0[1] + (q[0] * s + q[1] * c) * k_)) + tuple(q[2:]) for q in L]; j = p['jaw']; d = 7 * j
    f.form(K((9, -8), (18, -13), (27, -12), (31, -5, 1), (23, 0), (13, 4)), SKIN, 4, -.06); f.stroke(K((13, -4), (20, -8), (26, -7)), SKIN[1], .9)                    # ear, and the plug of some bath
    q = K((23, -1))[0]; z = (q[0] + 2.4 * p['plug'], q[1] + 9); f.stroke([q, ((q[0] + z[0]) / 2 + .6 * p['plug'], q[1] + 5), z], IRON[4], .75, np.ones((H, W), bool)); f.form([(z[0] - 3.4, z[1]), (z[0] + 3.4, z[1]), (z[0] + 2.4, z[1] + 6), (z[0] - 2.4, z[1] + 6)], RED, 2, .05)
    h = f.form(K((-17, -2), (-16, -13), (-9, -21), (2, -24), (12, -20), (18, -9), (19, 4), (15, 14), (-2, 16), (-15, 11)), SKIN, 10, .06, .12)
    for x, y, a in ((-1, -23, -.2), (4, -23, .25), (8, -21, .7)): q = K((x, y))[0]; f.stroke([q, (q[0] + 3 * math.sin(a), q[1] - 5), (q[0] + 8 * math.sin(a) + p['plug'], q[1] - 8)], RUBBER[3], 1., np.ones((H, W), bool))        # three hairs. Two are weed
    # the jaw is the biggest thing he owns
    if d > 1: f.form(K((-20, 5), (-21, 10 + d), (12, 12 + d), (15, 4)), RUST, 3, -.3); f.flat(ring(K((-19, 5), (-20, 11 + d), (10, 12 + d), (13, 4))), SKIN[0])
    if d > 1: f.teeth(K((9, 6.4))[0], K((-17, 5))[0], 6, -3.4, TOOTH, .85); f.form(K((-10, 13 + d), (-8, 9 + d), (0, 8 + d), (6, 12 + d)), RED, 3, -.05)
    m = f.form(K((-24, 9 + d), (-27, 16 + d), (-23, 25 + d), (-10, 30 + d), (6, 29 + d), (17, 22 + d * .8), (21, 9 + d * .4), (18, 0), (12, 7 + d * .5), (2, 10.4 + d), (-12, 9.4 + d)), SKIN, 8, .04, .14)
    f.stroke(K((-12, 26 + d), (-6, 24 + d), (0, 26 + d)), SKIN[1], .8); f.stroke(K((-22, 12 + d), (-10, 12.4 + d), (3, 13 + d)), SKIN[4], .6, m)
    for x, l, mt in ((-22.4, 17, TOOTH), (-9.4, 4.6, TOOTH), (-2.8, 6, TOOTH), (5.4, 14.6, IRON)): f.form(K((x - 3.1, 12 + d), (x - 2.4, 11 + d - l * .6), (x - 2.6 if x < 0 else x + 2.6, 11 + d - l, 1), (x + 2.4, 11 + d - l * .5), (x + 3, 12 + d)), mt, 2, .14)       # one of them is a bolt
    q = K((5.4, 6 + d))[0]; f.stroke([(q[0] - 2.4, q[1]), (q[0] + 2.4, q[1] - .8)], IRON[1], .6)
    # eyes: two, and they are very near
    for x, w, sl in ((-14.4, 3.6, .5), (-1., 4.7, -.45)):
        q = K((x, -4.6))[0]; f.flat((np.hypot((X - q[0]) / (w + 1.8), (Y - q[1]) / 5.) < 1) & h, SKIN[0])
        if p['eyes'] > .06: f.eye(q[0], q[1] + .2, w, 4., EYE, p['eyes'], sl + r * .7, SKIN[0], look=(-.9, .3), cut=h); f.flat((np.abs(X - q[0] + 1.1) < .75) & (np.abs(Y - q[1]) < 1.3 * p['eyes']) & h, SKIN[0])
        else: f.stroke([(q[0] - w, q[1] + .6), (q[0], q[1] + 1.4), (q[0] + w, q[1] + .4)], SKIN[4], .7, h)
    b = 2.6 * p['brow']; f.form(K((-21, -11 + b * .2), (-13, -15.4 + b * .3), (-7.4, -10 + b), (-1, -15 + b * .3), (10, -14 - b * .2), (13, -8.4), (4, -8.4 + b * .1), (-6.4, -4.6 + b), (-15, -8 + b * .5), (-21, -6.4)), SKIN, 3, .16)
    f.form(K((-12, -6), (-7, -2), (-5.4, 3.6), (-9.6, 6.6), (-16.4, 7), (-21.6, 4), (-20.6, -2), (-16, -5)), SKIN, 5, .15); [f.flat((np.hypot((X - q[0]) / 1.7, Y - q[1]) < 1), SKIN[0]) for q in K((-17.6, 4.6), (-10.4, 5))]
    q = K((-14.4, 7.4))[0]; m = np.abs(np.hypot((X - q[0]) / 1.1, Y - q[1]) - 3.6) < 1.; m &= Y > q[1] - 1.4; f.flat(grow(m) & ~m & h, SKIN[0]); f.flat(m, RUST[3]); f.flat(m & (X > q[0] + 1), RUST[2])
def flood(f, k, x0, seed=0):                                       # what was waiting on the other side
    xf = x0 - 22 - 92 * min(1.25, k); h = 86 * math.sin(math.pi * min(.5, .16 + .36 * k)) * (1 if k < 1.05 else .72); P = lambda *L: [(CX + a, GROUND + b) for a, b in L]
    m = f.form(P((x0 + 6, 1), (x0 + 4, -54 * min(1, .5 + k)), (x0 - 12, -50), ((xf + 56 + x0 - 12) / 2, -h * .62), (xf + 52, -h * .88), (xf + 28, -h * 1.12), (xf + 2, -h * 1.08), (xf - 12, -h * .74), (xf - 13, -h * .50), (xf - 2, -h * .66), (xf + 8, -h * .52), (xf + 8, -h * .24), (xf - 10, -4), (xf - 20, 1)), WATER, 9, -.02); z = np.hypot(X - CX - xf - 6, (Y - GROUND + h * .55) * 1.25)
    f.ink(m, WATER, relief(m, 9) * .72 + .06 + (.24 * np.sin(z * .50 + noise(X * .1, Y * .1, 3) * 4)) * np.clip(1.7 - z / 30, 0, 1) + .62 * (noise(X * .045 + seed, (Y + 10 * noise(X * .05, X * 0, 2)) * .30, 5) - .5) * np.clip(z / 26 - .5, .15, 1), .5); c = P((xf + 8, -h * .66))[0]
    for j in range(11): a = 2.5 + j * .33; q = (c[0] + 24 * math.cos(a) * (1.05 if j % 2 else .9), c[1] + h * .46 * math.sin(a)); f.orb(q[0], min(GROUND - 1, q[1]), 5.4 - .3 * (j % 3), 4.8 - .3 * (j % 2), WATER, .42, line=WATER[2])          # its foam
    for j in range(6): q = P((xf - 14 + j * 10, -2))[0]; f.orb(q[0], q[1], 5.6 - (j % 2), 3.4, WATER, .4, line=WATER[2])
    for j in range(10): a = 2.3 + .24 * j; d = 34 + 9 * ((j * 7 + seed) % 4); q = (c[0] + d * math.cos(a), c[1] + d * .8 * math.sin(a) - 6); f.glow(np.clip(1.2 - np.hypot(X - q[0], Y - q[1]) / (1.8 + .7 * (j % 2)), 0, 1) * (~f.solid), DROP)
def spurt(f, x0, k, seed=0):                                       # the first of it, under pressure
    for a, l in ((math.pi - .04, 1.), (math.pi + .20, .7), (math.pi + .42, .5)): f.glow(jet(CX + x0, GROUND - 6, a, 62 * k * l, 11 * k, .1 + seed, 0, 1.1, .3), DROP)
def idle(i):
    t, b, l, l2, l3 = sway(i); tap = {13: 2, 14: 5, 15: 0, 16: 3, 17: 6, 18: 0}.get(i, 0); g = {8: .3, 9: .5, 10: .3, 11: .45, 12: .2}.get(i, 0)          # he grumbles, and he taps with the wheel: his shift was over long ago
    f = figure(t=t, sq=1 + .013 * b, wide=1 - .005 * b, lean=.9 * l, belly=.6 * b, head=(-37 - .5 * l2, -80 - .8 * b + (.8 if i in (15, 18) else 0), .025 * l2), jaw=.12 + g, eyes={3: .4, 4: .05, 5: .5}.get(i, .8), e=(2 + .4 * l, -45 - .5 * b - .5 * tap), w=(-30, -38 - .4 * b - tap), wheel=(-16, 17, .02 * l2 + .03 * tap, 1., 1.), e2=(-58 - .5 * b, -58 - .4 * b), gate=(41 + .3 * l2, -28 - .5 * b, .10 + .012 * l2, 0.), plug=1.2 * l3)
    if i in (15, 18): dust(f, CX - 46, GROUND - 1, 4, 14, .45, 2, WATER[1:])
    return f
UPG = dict(onspin=True, back=True, gate=(30, -50, -.02, 0.), e=(38, -96), w=(36, -124))
OVER = dict(onspin=True, back=True, gate=(44, -66, -.72, 0.), e=(24, -112), w=(4, -132), e2=(-40, -108), w2=(-24, -128), fist2=-.2)
AT = steps(BASE, None, dict(lean=7, sq=.96, head=(-34, -78, .06), brow=.9, e=(12, -50), w=(-14, -46), wheel=(-17, 13, .3, 1, 1), plug=-1, f1=(-4, 0)), dict(back=True, lean=11, sq=.97, head=(-31, -80, .10), brow=1.1, jaw=.4, e=(40, -92), w=(38, -114), wheel=(2, -19, .9, 1, 1), plug=-2, gate=(41, -29, .16, 0)), dict(lean=16, sq=1.03, x=4, head=(-28, -84, .16), jaw=.9, e=(40, -104), w=(28, -120), wheel=(10, -18, 1.4, 1, 1), f1=(-12, 9), e2=(-54, -60), w2=(-66, -24), plug=-2.5),
    dict(x=-16, y=4, lean=-10, sq=1.05, head=(-36, -84, -.06), jaw=1.15, brow=1.2, eyes=1., e=(-14, -108), w=(-46, -114), wheel=(-18, -9, 2.6, 1, 1), f1=(-30, 7), f2=(38, 3), e2=(-46, -56), w2=(-52, -26), plug=3, gate=(41, -29, .04, 0)), dict(back=False, x=-28, y=0, lean=-26, sq=.88, wide=1.05, head=(-40, -76, -.12), jaw=.8, e=(-18, -40), w=(-60, -36), wheel=(-19, 12, 4., 1, .86), f1=(-26, 0), f2=(42, 0), e2=(-44, -58), w2=(-34, -32), plug=2, eyes=1.1, puddle=1.06), dict(lean=-23, sq=.92, head=(-40, -76, -.08), jaw=.5, w=(-58, -41), wheel=(-19, 13, 4.1, 1, 1), plug=-1.4, eyes=.8, puddle=1.),
    dict(x=-18, lean=-12, sq=.97, wide=1.02, head=(-38, -78, -.04), jaw=.2, e=(-6, -44), w=(-44, -42), wheel=(-18, 15, 2.6, 1, 1), f1=(-16, 4), f2=(38, 0), e2=(-54, -58), w2=(-62, -22), plug=-2), dict(x=-7, lean=-4, sq=.99, wide=1., head=(-37, -79, 0), brow=.7, jaw=.12, e=(0, -45), w=(-34, -40), wheel=(-17, 17, 1.4, 1, 1), f1=(-7, 0), f2=(36, 3), e2=BASE['e2'], w2=BASE['w2'], plug=1, gate=BASE['gate']), dict(x=-1, lean=-1, brow=.6, f1=BASE['f1'], f2=BASE['f2'], w=(-31, -38), wheel=(-16, 17, .4, 1, 1), plug=.4))
def attack(i):
    f = idle(0) if i == 0 else figure(**{**AT[i], 't': i / 10})
    if i == 4: sweep(f, CX - 30, GROUND - 66, 84, 5.5, 3.9, 20, 1., RED)
    if i == 5: sweep(f, CX - 36, GROUND - 56, 82, 4.3, 3.1, 14, .7, RED); x = CX - 122; f.glow(blast(x, GROUND - 12, 24, 1.1, 3, .8) * (~f.solid), DROP); dust(f, x + 6, GROUND - 1, 9, 40, 1.1, 3, WATER[1:]); sparks(f, [(x + math.cos(k * .9 + 3) * (28 + 6 * (k % 3)), GROUND - 14 - abs(math.sin(k * .9)) * (26 + 5 * (k % 2)), 1.2) for k in range(8)], DROP)
    if i == 6: dust(f, CX - 118, GROUND - 2, 9, 46, .7, 3, WATER[1:])
    return f
STAND = dict(front=True, onspin=True, back=False, x=20, lean=-3, sq=1.04, wide=.98, head=(-28, -90, .04), gate=(-62, 0, 0., 0.), e=(-16, -56), w=(-62, -88), e2=(-52, -84), w2=(-70, -96), f1=(-4, 0), f2=(36, 0), fist2=0.)
HV = steps(BASE, None, dict(lean=9, sq=.93, wide=1.03, head=(-34, -77, .06), brow=1., e=(14, -52), w=(-6, -52), wheel=(-17, 11, .4, 1, 1), plug=-1), dict(UPG, lean=10, sq=.98, head=(-32, -80, .10), brow=1.2, jaw=.3, wheel=(0, 0, .6, 1, 1), plug=-2), dict(OVER, lean=4, sq=1.02, x=6, head=(-33, -80, .02), jaw=.7, wheel=(0, 0, .9, 1, 1), e2=(-46, -96), w2=(-34, -120), f1=(-8, 6), leak=0.),
    dict(STAND, sq=.95, jaw=1., brow=1.2, wheel=(0, 0, 1.2, 1, 1), plug=3, puddle=1.05), dict(sq=1.03, lean=-6, jaw=.3, wheel=(0, 0, 2.2, 1, 1), gate=(-62, 0, -.02, .10), w=(-60, -96), plug=-1, puddle=1.), dict(sq=1.05, lean=0, jaw=.6, eyes=1., wheel=(0, 0, 3.5, 1, 1), gate=(-61, 0, .03, .25), w=(-66, -84), head=(-27, -91, .08)), dict(sq=1.07, lean=4, jaw=.9, eyes=1.1, wheel=(0, 0, 5., 1, 1), gate=(-60, 0, .05, .52), w=(-56, -96), head=(-26, -92, .12)),
    dict(sq=1.08, lean=8, jaw=1.35, eyes=1.2, brow=1.3, wheel=(0, 0, 6.6, 1, 1), gate=(-59, 0, .08, .92), w=(-68, -92), head=(-24, -93, .16), plug=3), dict(sq=1.06, lean=7, wheel=(0, 0, 7.2, 1, 1), gate=(-59, 0, .06, .86), plug=1.5), dict(sq=1.03, lean=2, jaw=.5, eyes=.9, wheel=(0, 0, 5.4, 1, 1), gate=(-61, 0, .02, .5), head=(-27, -90, .05), w=(-60, -94), plug=-1), dict(sq=.96, lean=-6, jaw=.15, wheel=(0, 0, 2.6, 1, 1), gate=(-62, 0, 0., 0.), w=(-62, -90), brow=1., head=(-28, -88, 0.), plug=2),
    dict(OVER, front=False, x=8, lean=3, sq=.98, wide=1., head=(-34, -79, .02), jaw=.3, wheel=(0, 0, 1.4, 1, 1), e2=(-46, -96), w2=(-34, -120), plug=-1, gate=(44, -56, -.5, 0)), dict(BASE, lean=5, sq=.98, x=2, e=(12, -50), w=(-16, -44), wheel=(-17, 14, .5, 1, 1), plug=1, brow=.8, gate=(41, -32, .13, 0)))
def heavy(i):
    f = idle(0) if i == 0 else figure(**{**HV[i], 't': i / 7})
    if i == 4: dust(f, CX - 62, GROUND - 1, 11, 46, 1.2, 4, WATER[1:]); f.glow(blast(CX - 62, GROUND - 4, 34, .8, 4, .5) * (~f.solid), DROP)
    if i == 5: spurt(f, -84, .5, 1)
    if i == 6: spurt(f, -84, .85, 2); dust(f, CX - 116, GROUND - 1, 6, 26, .8, 4, WATER[1:])
    if i in (7, 8, 9): flood(f, (0, 0, 0, 0, 0, 0, 0, .42, 1., 1.24)[i], -70, i)
    if i == 8: f.glow(blast(CX - 186, GROUND - 24, 30, 1.1, 6, 1.) * (~f.solid), DROP)
    if i == 9: dust(f, CX - 172, GROUND - 6, 10, 46, 1.1, 5, WATER[1:])
    if i == 10: spurt(f, -84, .8, 3); dust(f, CX - 140, GROUND - 1, 11, 66, 1., 5, WATER[1:])
    if i == 11: sparks(f, [(CX - 62 + math.cos(k * .7) * (34 + 5 * (k % 3)), GROUND - 4 - abs(math.sin(k * .7)) * 18, 1.3) for k in range(9)], DROP); dust(f, CX - 100, GROUND - 1, 6, 40, .5, 5, WATER[1:])
    return f
CT = steps(BASE, None, dict(HV[1]), dict(HV[2]), dict(HV[3]), dict(STAND, x=8, sq=.92, wide=1.03, lean=-4, head=(-36, -72, -.02), gate=(-52, 0, 0., .5), jaw=.8, brow=1.2, wheel=(0, 0, 1.2, 1, 1), e=(-6, -50), w=(-36, -62), e2=(-60, -60), w2=(-84, -40), plug=2, leak=0.), dict(sq=.84, wide=1.07, head=(-55, -62, 0.), gate=(-52, 0, 0., 0.), slot=1.1, jaw=.1, wheel=(0, 0, 3., 1, 1), e=(2, -42), w=(-28, -30), plug=-2), dict(slot=.9, sq=.86, wheel=(0, 0, 3.1, 1, 1), plug=1), dict(slot=.12, sq=.85, plug=-.5), dict(slot=1., sq=.86, plug=0), dict(HV[12]), dict(HV[13]), None)
def cast(i):
    if i in (0, 11): return idle(0)
    f = figure(**{**CT[i], 't': i / 12})
    if i == 4: dust(f, CX - 52, GROUND - 1, 10, 44, 1.1, 4, WATER[1:])
    if i == 5:
        sparks(f, [(CX - 52 + math.cos(k * .7) * (40 + 5 * (k % 3)), GROUND - 5 - abs(math.sin(k * .7)) * 16, 1.3) for k in range(9)], DROP)
    if 5 <= i <= 8:                                                # clonc: a gleam that goes down the plate
        q = (Y - GROUND) + .5 * (X - CX + 52); w = -92 + 30 * (i - 5); m = f.solid & (np.abs(q - w) < 2.) & (np.abs(X - CX + 52) < 27) & (Y > GROUND - 88); f.flat(m & (f.rgb[..., 2] > 90), IRON[4])
    if 5 <= i <= 8:                                                # not a drop goes through: the water climbs up the other side, and falls back
        k = (0, 0, 0, 0, 0, 1., 1.12, .8, .4)[i]; u = (X - CX + 78) / 17; top = 74 * k * np.clip(1 - np.abs(u) ** 2.2, 0, 1) ** .5 * (.86 + .28 * noise(X * .28, X * 0 + i, 5)); hgt = GROUND - Y; g = (hgt < top) & (hgt > 0) & (np.abs(u) < 1); m = g & ~f.solid; st = noise(X * .34, Y * .07 + i * .9, 6)
        f.glow(np.where(m, .24 + .52 * st + .5 * np.clip(1 - (top - hgt) / 5, 0, 1), 0), DROP); sparks(f, [(CX - 80 + 17 * math.cos(j * 1.9 + i), GROUND - 74 * k - 4 - 5 * (j % 3), 1.2) for j in range(5)], DROP)
    return f
HT = steps(BASE, dict(x=8, lean=14, sq=.98, head=(-30, -85, .32), jaw=1., eyes=.2, brow=-.7, e=(4, -58), w=(-18, -66), wheel=(-18, 10, .9, 1, 1), e2=(-56, -70), w2=(-66, -48), f1=(-6, 6), gate=(43, -31, .24, 0), plug=-3), dict(x=13, lean=19, sq=.96, head=(-27, -86, .42), jaw=1.1, eyes=.1, w=(-12, -74), wheel=(-18, 8, 1.3, 1, 1), w2=(-62, -58), gate=(44, -31, .32, 0), plug=-4), dict(x=11, lean=8, sq=.96, head=(-33, -80, .12), jaw=.5, eyes=.5, e=(4, -50), w=(-20, -52), wheel=(-18, 12, .7, 1, 1), e2=(-56, -60), w2=(-66, -26), f1=(-4, 0), gate=(41, -29, .16, 0), plug=2), dict(x=7, lean=2, sq=.97, head=(-36, -78, 0.), jaw=.25, brow=1.1, eyes=.8, w=(-26, -40), wheel=(-17, 16, .4, 1, 1), e2=BASE['e2'], w2=BASE['w2'], gate=(41, -29, .08, 0), plug=1.5), dict(x=4, lean=0, sq=.99, head=(-37, -79, 0), brow=.9, jaw=.15, wheel=(-16, 17, .2, 1, 1), gate=BASE['gate'], plug=-1), dict(x=1, sq=1., w=(-30, -38), e=BASE['e'], brow=.7, plug=.4), None)
def hurt(i): return idle(0) if i == 6 else figure(**{**HT[i], 't': i / 7})
DT = steps(BASE, dict(HT[0]), dict(HT[1]), dict(x=10, lean=7, sq=1.02, head=(-32, -86, .1), jaw=.8, eyes=1.1, brow=-1., free=True, wheel=(-50, -30, .4, 1, 1), e=(2, -52), w=(-22, -48), e2=(-56, -64), w2=(-66, -34), f1=(-4, 0), gate=(43, -34, .22, .2), plug=2), dict(x=8, lean=-4, sq=.98, head=(-36, -82, -.08), jaw=.5, wheel=(-66, -22, -.5, 1, 1), e=(0, -46), w=(-26, -34), gate=(42, -40, .0, .5), plug=-1), dict(x=6, lean=-12, sq=.86, wide=1.04, head=(-38, -78, -.16), jaw=.8, eyes=.9, wheel=(-90, -22, -1.6, 1, 1), e=(-4, -40), w=(-34, -20), e2=(-60, -50), w2=(-74, -16), gate=(42, -50, -.30, .3), plug=1), dict(x=4, lean=-16, sq=.70, wide=1.09, head=(-39, -74, -.2), jaw=.4, eyes=.5, wheel=(-110, -22, -2.6, 1, .95), gate=(46, -62, -.72, 0), w=(-40, -16), w2=(-80, -14)),
    dict(x=2, lean=-17, sq=.54, wide=1.15, head=(-40, -70, -.22), jaw=.25, eyes=.25, brow=-.4, wheel=(-122, -22, -3.2, 1, .8), front=True, gate=(62, -46, -1.12, 0), leak=0., e=(-6, -38), w=(-46, -18), e2=(-64, -44), w2=(-86, -16)), dict(sq=.42, wide=1.2, lean=-17, jaw=.1, eyes=.05, head=(-40, -66, -.2), wheel=(-126, -22, -3.5, 1, .55), gate=(64, -33, -1.50, 0), puddle=1.1), dict(sq=.40, wide=1.21, wheel=(-127, -20, -3.7, 1, .32), gate=(64, -35, -1.46, 0), puddle=1.05), dict(sq=.40, wheel=(-127, -20, -3.8, 1, .40), gate=(64, -32, -1.50, 0)), dict(wheel=(-127, -20, -3.85, 1, .26), sq=.39))
def death(i):
    f = figure(**{**DT[min(i, len(DT) - 1)], 't': min(i, 9) / 9})
    if i == 7: f.glow(blast(CX - 10, GROUND - 34, 60, .7, 4, .3) * (~f.solid), DROP); dust(f, CX, GROUND - 1, 12, 74, 1.3, 4, WATER[1:])
    if i == 8: dust(f, CX, GROUND - 1, 11, 84, .8, 4, WATER[1:])
    f.gone = {11: .10, 12: .27, 13: .47, 14: .68, 15: .90, 16: 9}.get(i, 0); return f
CLIPS = dict(idle=(idle, 24), attack=(attack, 10), heavy=(heavy, 14), cast=(cast, 12), hurt=(hurt, 7), death=(death, 17)); STRIKES = dict(attack=[5], heavy=[8]); VOICE, LIGHT, BITS = 'troll', EYE, SKIN; HEAVY_VOICE = 'ettin_heavy'
