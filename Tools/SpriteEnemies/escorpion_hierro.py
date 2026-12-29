"""Escorpión de Hierro: somebody had a drum, a pair of pliers, half a cutlery drawer and one good oil can. The oil can is not full of oil."""
import kit; CANVAS = (320, 170, 184, 148); kit.canvas(*CANVAS)
from kit import *
MINT = ramp('0c2230', '1f5450', '43907a', '7cc49e', 'b8e6c0', 'effbe0'); RUST = ramp('260f14', '5c2a1e', '98502a', 'cc8040', 'eebe78'); STEEL = ramp('131726', '353f56', '64728a', '9eabba', 'd8e0e2', 'ffffff'); COPPER = ramp('341016', '84321f', 'c8603a', 'f0986a', 'ffdcb4'); RED = ramp('3c0a1c', '8e1a30', 'd43c40', 'ff8a6e'); PAPER = ramp('8a7f86', 'd8cfc0', 'fffaea')
BULB = ramp('6a3a0a', 'd88a1c', 'ffd24a', 'fff4b4', 'ffffff'); VENOM = ramp('2c0c50', '6c22a8', 'b04ae8', 'e8a0ff', 'fff0ff'); SHINE = ramp('2a5a5a', '6cb8a0', 'c8f4d0', 'ffffff')
PALETTE = MINT + RUST + STEEL + COPPER + RED + PAPER
#  o, r: where the drum is and its turn; tail: from the drum to where the oil can is screwed on; can: turn of the oil can; c1, c2: wrist, turn and opening of the pliers (near) and of the wrench (far); near, far: feet; drip; shut: how closed the plates are; fall: how far he has come undone
NEAR = ((-11., 0.), (-5., 0.), (17., 0.), (38., 0.)); FAR = ((-14., -3.), (4., -4.), (26., -4.), (44., -3.))
BASE = dict(o=(0., -3.), r=0., tail=((27., -33.), (39., -37.), (45., -52.), (40., -71.), (24., -83.), (4., -80.)), can=.35, c1=(-37., -13., .04, .4), c2=(-31., -50., .45, .4), near=NEAR, far=FAR, lamp=1., needle=.3, brow=.4, jaw=0., drip=0., shut=0., fall=0., gleam=-1., loose=(), press=0.)
def figure(**kw):
    p = dict(BASE); p.update(kw); f = Fig(); G = lambda q: (CX + q[0], min(GROUND + .4, GROUND + q[1])) + tuple(q[2:]); D = about((4, -28), p['r'], p['o']); fk = p['fall']
    def T(n, c, h=3.):                                            # each thing he is made of falls on its own, turns its own way and rests on its own side
        if fk <= 0: return lambda q: q
        k = min(1, max(0, fk * 1.7 - .11 * ((n * 5) % 7))); y = min(1, (k * 1.25) ** 2); b = .12 * math.sin(math.pi * min(1, max(0, (k - .8) / .2))); return about(c, ((n * 37) % 11 / 5. - 1.) * 1.7 * min(1, k * 1.2), (((n * 29) % 13 - 6) * 2.3 * k + c[0] * .10 * k, max(0, -h - (n % 3) * 2.2 - c[1]) * y - 18 * b))
    def cyl(n, a, b, w0, w1, R, lo=0., bands=(), rust=.0):        # a tin, a pipe, a bar: round across
        q = T(n, ((a[0] + b[0]) / 2, (a[1] + b[1]) / 2), max(w0, w1)); a, b = G(q(a)), G(q(b)); L = math.hypot(b[0] - a[0], b[1] - a[1]) or 1; ux, uy = (b[0] - a[0]) / L, (b[1] - a[1]) / L; nx, ny = -uy, ux
        m = poly([(a[0] - nx * w0, a[1] - ny * w0), (b[0] - nx * w1, b[1] - ny * w1), (b[0] + nx * w1, b[1] + ny * w1), (a[0] + nx * w0, a[1] + ny * w0)]); u = ((X - a[0]) * ux + (Y - a[1]) * uy) / L; t = np.clip(((X - a[0]) * nx + (Y - a[1]) * ny) / np.maximum(.5, w0 + (w1 - w0) * u), -1, 1)
        v = np.clip(.30 + .62 * (nx * t * LX + ny * t * LY + np.sqrt(np.clip(1 - t * t, 0, 1)) * LZ), 0, 1) + lo + .1 * (noise(X * .4, Y * .4, 3) - .5); f.part(m, R, v)
        for e in bands: f.flat(m & (np.abs(u - e) * L < .7), R[1]); f.flat(m & (np.abs(u - e) * L > .7) & (np.abs(u - e) * L < 1.5) & (u < e) & (t * ny + t * nx < .3), R[-1])
        if rust: f.ink(m & (noise(X * .3 + n, Y * .3, 9) > 1 - rust), RUST, v)
        return m
    def bolt_(x, y, r=1.7, R=STEEL): f.orb(x, y, r, r * .92, R, .14)
    def leg(n, hip, foot, lo, kind):                              # a strip of a building toy for the thigh, and for the shin whatever there was
        a = D(hip); k = ((a[0] + foot[0]) / 2 + (foot[0] - a[0]) * .36, min(a[1], foot[1]) - 13 + 6 * p['shut'] + p['press'] * 5); m = cyl(n, a, k, 2.9, 2.6, RED, lo - .02)
        for u in (.3, .6): q = G(T(n, ((a[0] + k[0]) / 2, (a[1] + k[1]) / 2))((a[0] + (k[0] - a[0]) * u, a[1] + (k[1] - a[1]) * u))); f.flat(m & (np.hypot(X - q[0], Y - q[1]) < 1.1), RED[0])
        t = T(n + 3, ((k[0] + foot[0]) / 2, (k[1] + foot[1]) / 2)); S_ = lambda u, v: G(t((k[0] + (foot[0] - k[0]) * u + v * (foot[1] - k[1]) / 26, k[1] + (foot[1] - k[1]) * u - v * (foot[0] - k[0]) / 26)))
        if kind == 0:                                             # a fork
            f.limb([S_(0, 0), S_(.55, 0)], (1.5, 1.7), STEEL, lo, n=14); f.form([S_(.5, -1), S_(.58, -4), S_(.72, -4), S_(.72, 4), S_(.58, 4), S_(.5, 1)], STEEL, 2, lo + .05)
            for v in (-3.2, 0, 3.2): f.limb([S_(.70, v), S_(1, v * .9)], (1., .8), STEEL, lo + .1, n=12)
        elif kind == 1: cyl(n + 3, k, (k[0] + (foot[0] - k[0]) * .5, k[1] + (foot[1] - k[1]) * .5), 3., 2.8, COPPER, lo, (.25, .7)); f.limb([S_(.5, 0), S_(.86, 0)], (1.3, 1.3), STEEL, lo, n=14); f.slab([S_(.84, -1.6), S_(1, -2.8), S_(1, 2.8), S_(.84, 1.6)], STEEL, .8 + lo)      # a screwdriver
        elif kind == 2: f.limb([S_(0, 0), S_(.6, 0)], (1.5, 1.5), STEEL, lo, n=14); q = S_(.82, 0); f.orb(q[0], min(GROUND - 5, q[1]), 4., 5.2, STEEL, lo + .04); f.orb(q[0] + .6, min(GROUND - 4.6, q[1] + .4), 2.4, 3.4, STEEL, lo - .3)          # a spoon
        else:                                                     # a drill bit
            f.limb([S_(0, 0), S_(.95, 0)], (2.5, 1.), STEEL, lo, lambda q, d: .26 * np.sin(q * 34), n=22); q = S_(1, 0); f.slab([(q[0] - 1.4, q[1] - 3), (q[0] + 1.4, q[1] - 3), (q[0], q[1] + .4)], STEEL, .7)
        q = G(T(n, k)(k)); bolt_(q[0], q[1], 2.5, STEEL)
    sh = p['shut']; tuck = lambda q, x: (q[0] + (x - q[0]) * sh * .55, q[1])
    for k, (h, q) in enumerate(zip(((-12, -22), (0, -21), (13, -21), (24, -22)), p['far'])): leg(20 + k, h, tuck(q, 6), -.22, (3, 0, 1, 2)[k])
    def spring(n, a, e, b, lo):                                   # his arms are two bed springs
        L = [G(T(n, e)(q)) for q in (a, e, b)]; ln = sum(math.hypot(L[i + 1][0] - L[i][0], L[i + 1][1] - L[i][1]) for i in (0, 1)); f.limb(L, (3.4, 3.8, 3.4), STEEL, lo, lambda q, d: .34 * np.sin(q * tau * 9) - .05, n=60)
    def wrench():
        x, y, r, o = p['c2']; K = about((x, y), r); t = T(31, (x - 8, y), 5); Q = lambda *L: [G(t(K((x + u, y + v)))) + tuple(z) for u, v, *z in L]; a = D((-10, -30)); spring(30, a, ((a[0] + x) / 2 + 1, (a[1] + y) / 2 - 7), (x + 3, y), -.18)
        f.form(Q((8, -3, 1), (-4, -3.6), (-9, -9), (-18, -11), (-25, -8, 1), (-24, -4.6, 1), (-15, -4.4), (-11, 0), (-11, 4), (-4, 4), (8, 3, 1)), STEEL, 3, -.16); d = 3 + 8 * o; f.form(Q((-5.6, 0, 1), (-11, 0, 1), (-12, d + 2, 1), (-6, d + 2, 1)), STEEL, 2, -.26); f.form(Q((-6, d - 3, 1), (-14, d - 2.4), (-23, d - 3.6, 1), (-23, d, 1), (-16, d + 3.6), (-6, d + 3, 1)), STEEL, 2, -.10); q = Q((-6.4, 2.6))[0]; f.orb(q[0], q[1], 2.4, 2.6, COPPER, -.08)
        for u in (0, 3, 6): f.stroke(Q((u, -1), (u + 1, 1.4)), STEEL[0], .5)
    if sh < .5: wrench()
    # the tail: whatever was round and had a hole
    S = [D(q) if k == 0 else (q[0] + p['o'][0], q[1] + p['o'][1]) for k, q in enumerate(p['tail'])]; n = 9; C = [tuple(curve(S, k / n)) for k in range(n + 1)]
    for k in range(n):
        a, b = C[k], C[k + 1]; w = 9.4 - .62 * k; mx = ((a[0] + b[0]) / 2, (a[1] + b[1]) / 2)
        if k % 3 == 0: cyl(k, a, b, w, w - .4, MINT, .0, (.2, .82), .22)
        elif k % 3 == 1: cyl(k, a, b, w - 1.6, w - 1.6, COPPER, -.02, (.5,)); 
        else:
            cyl(k, a, b, w - .2, w - .8, RUST, .02, (.16, .5, .84))
        if k % 3 == 0:
            t = T(k, mx, w); q = G(t(mx)); bolt_(q[0], q[1], 1.6)
    # the oil can: that part was good
    e = C[-1]; d = math.atan2(e[1] - C[-2][1], e[0] - C[-2][0]) if 0 else p['can']; ca, sa = math.cos(d), math.sin(d); t = T(12, (e[0] - 6 * ca, e[1] + 6), 7); A = lambda *L: [G(t((e[0] + u * ca - v * sa, e[1] + u * sa + v * ca))) + tuple(z) for u, v, *z in L]; ps = p['press']
    f.limb(A((-9, -7), (-14, -14), (-6, -17 + 2 * ps), (2, -13 + ps), (5, -6)), (1.4, 1.5, 1.5, 1.4, 1.4), RED, .06, n=30); m = f.form(A((5, -6, 1), (7, 0), (5, 7, 1), (-6, 9.4), (-15, 9, 1), (-15.6, 0), (-13, -8, 1), (-4, -8.6)), COPPER, 7, .05, .16)
    f.stroke(A((-13.6, -6), (-14, 1), (-13.4, 8)), COPPER[1], .8, m); f.stroke(A((-9.6, -7), (-10, 1), (-9.4, 8)), COPPER[4], .7, m); q = A((-3, .6))[0]; f.flat(np.hypot(X - q[0], Y - q[1]) < 4, PAPER[1]); f.flat(np.hypot((X - q[0]) / 2, (Y - q[1] + .7) / 1.8) < 1, VENOM[1]); f.flat((np.abs(X - q[0]) < 1.2) & (np.abs(Y - q[1] - 1.6) < 1.2), VENOM[1]); f.flat((np.abs(np.abs(X - q[0]) - .9) < .5) & (np.abs(Y - q[1] + .6) < .5), PAPER[2])
    P = A((-14, 0), (-22, 2), (-29, 8), (-32, 18)); f.limb(P, (4.4, 2.6, 1.7, 1.), COPPER, .08, lambda q, d: -.2 * (np.abs(q - .32) < .03), n=44); tip = P[-1]
    if fk < .1:
        q = p['drip']; f.glow(np.maximum(np.clip(1.2 - np.hypot(X - tip[0], Y - tip[1] - 1) / 2.4, 0, 1), np.clip(1.1 - np.hypot((X - tip[0]) / 1.5, (Y - tip[1] - 3 - 40 * q * q) / 2.4), 0, 1) if q > 0 else 0), VENOM)
    # the drum
    if fk <= 0: Dr = lambda *L: [G(D(q)) for q in L]
    else: td = T(2, (4, -28), 13); Dr = lambda *L: [G(td(D(q))) for q in L]
    m = f.form(Dr((-19, -42), (-6, -43.6), (14, -43), (27, -40), (32, -31), (28, -20), (14, -16), (-6, -15), (-19, -16.6), (-24, -29)), MINT, 11, .03, .12)
    for x in (-8, 7, 21): f.stroke(Dr((x - 1, -44), (x + 2.4, -30), (x - 1, -15)), MINT[1], .8, m); f.stroke(Dr((x + .8, -43), (x + 4., -30), (x + .8, -16)), MINT[5], .55, m)
    w = m & (noise(X * .20 + 3, Y * .24, 31) > .70); f.ink(w, RUST, relief(m, 11) + .02); f.stroke(Dr((-14, -15.6), (4, -14.8), (24, -17)), RUST[2], 1.2, m)
    for x in (-3.6, 11.4, 25): [bolt_(*Dr((x + dx, y))[0], 1.5) for dx, y in ((-.6, -39.6), (1.4, -29), (-.6, -19.4))]
    q = Dr((3.4, -46))[0]; f.limb(Dr((-1, -42), (0, -47), (7, -47), (8, -42)), (1.5, 1.6, 1.6, 1.5), STEEL, .02, n=24)      # it had a handle
    # his face is the lid
    if sh < 1:
        h = f.form(Dr((-20, -43.4), (-13.6, -40), (-11, -29), (-13.6, -18.6), (-20, -15), (-27, -18.6), (-30, -29), (-27, -40)), MINT, 5, .12, .1); f.stroke(Dr((-20, -41), (-15.4, -37), (-13.6, -29), (-15.6, -21), (-20, -17.4)), MINT[1], .6, h); f.ink(h & (noise(X * .24 + 9, Y * .2, 12) > .74), RUST, relief(h, 5) + .1)
        j = p['jaw'] * 4; f.flat(ring(Dr((-29, -24.6), (-22, -25.4), (-14.4, -24.6), (-15, -20.6 + j), (-21, -18.6 + j), (-27.6, -20.6 + j))), MINT[0]); f.teeth(Dr((-28.4, -24.6))[0], Dr((-15, -24.6))[0], 5, 3.4, STEEL, .95); f.teeth(Dr((-26.6, -19.6 + j))[0], Dr((-16, -19.6 + j))[0], 4, -3., STEEL, .8)
        q = Dr((-27.4, -33))[0]; f.orb(q[0], q[1], 4.6, 4.8, STEEL, .02); f.flat(np.hypot(X - q[0], Y - q[1]) < 3.3, PAPER[2]); a = -2.4 + 2.6 * p['needle']; f.stroke([(q[0], q[1] + .6), (q[0] + 3 * math.cos(a), q[1] + 3 * math.sin(a))], RED[1], .65); f.flat((np.hypot(X - q[0], Y - q[1]) < 3.3) & (X > q[0] + 1.6) & (Y < q[1]), RED[2])      # one eye was a pressure gauge
        q = Dr((-17, -33.6))[0]; f.orb(q[0], q[1], 6.8, 6.8, STEEL, .04); f.flat(np.hypot(X - q[0], Y - q[1]) < 5.2, MINT[0]); lp = p['lamp']
        if lp > .05: f.glow(np.where(np.hypot(X - q[0], Y - q[1]) < 5, (1.12 - np.hypot(X - q[0] + 1.4, Y - q[1] - .4) / 6.2) * lp, 0), BULB); f.flat((np.abs(X - q[0] + 1.8) < .8) & (np.abs(Y - q[1] - .3) < 2.3 * lp), RUST[0])
        b = p['brow'] * 4; f.form(Dr((-26, -39.4), (-17, -42.6), (-8.6, -41), (-9, -37.8), (-17, -38.8 + b * .3), (-24, -36.4 + b)), RUST, 2, .12); bolt_(*Dr((-11.4, -39.4))[0], 1.3)
    if p['gleam'] >= 0: g = (X - CX - p['o'][0]) * .8 + (Y - GROUND + 30) * .6; f.flat(m & (np.abs(g + 34 - 74 * p['gleam']) < 1.8) & f.solid, MINT[5])
    for k, (h, q) in enumerate(zip(((-7, -16.6), (2, -16), (12, -16), (23, -18)), p['near'])): leg(40 + k, h, tuck(q, 4), .04, (2, 1, 0, 3)[k])
    def pliers():
        x, y, r, o = p['c1']; K = about((x, y), r); t = T(51, (x - 6, y), 6); Q = lambda R, *L: [G(t(K(about((x - 6, y), R)((x + u, y + v))))) + tuple(z) for u, v, *z in L]; a = D((-12, -15)); spring(50, a, ((a[0] + x) / 2 + 2, (a[1] + y) / 2 + 4), (x + 9, y + 1), .02); w = .5 * o
        for s_, R in ((1, -w), (-1, w)): f.limb(Q(R * .7, (-5, 0), (2, 3.6 * s_), (11, 4.4 * s_), (17, 2.6 * s_)), (2.8, 2.7, 2.8, 2.2), RED, .06 - .06 * s_, n=24)
        for s_, R in ((-1, w), (1, -w)):
            m = f.form(Q(R, (-2, 2.6 * s_), (-3, 7 * s_), (-10, 9.6 * s_), (-20, 7.6 * s_), (-30, 1.4 * s_, 1), (-29, -.4 * s_, 1), (-19, .4 * s_), (-10, 0), (-3, -2 * s_)), STEEL, 4, .06 - .04 * s_); f.stroke(Q(R, (-8, 6.4 * s_), (-18, 5 * s_)), STEEL[5], .6, m)
            for u in (-25, -21.6, -18.2, -14.8): f.stroke(Q(R, (u, .2 * s_), (u, 2.6 * s_)), STEEL[0], .55, m)
        q = Q(0, (-6, 0))[0]; f.orb(q[0], q[1], 3.8, 3.6, COPPER, .1); f.stroke([(q[0] - 1.8, q[1] + 1), (q[0] + 1.8, q[1] - 1)], COPPER[0], .6)
    if sh < .5: pliers()
    if sh > .02:                                                  # the plates come down one over the other, like the shutter of a shop
        for k in range(4):
            z = min(1, max(0, sh * 1.9 - .28 * k)); x0 = 26 - 17 * k
            if z <= 0: continue
            q = [(x0 + 12, -45 + 5 * (k == 0)), (x0 + 15 - 3 * (k == 0), -45 + 45 * z * .5), (x0 + 11, -45 + 45 * z), (x0 - 7, -45 + 45 * z), (x0 - 10 - 4 * (k == 3), -45 + 45 * z * .5), (x0 - 7 + 3 * (k == 3), -49 + 1.6 * abs(k - 1.6))]; m = f.form([G((a + p['o'][0], min(-.4, b + p['o'][1] * (1 - z)))) for a, b in q], (MINT, RUST, MINT, STEEL)[k], 8, .05, .12); f.ink(m & (noise(X * .22 + k * 4, Y * .22, 33) > .74), RUST, relief(m, 8) + .02)
            for y in np.arange(-41, -45 + 45 * z - 2, 7.4): v = G((x0 - 5.6 - 1.6 * math.sin((y + 45) / 45 * math.pi) + p['o'][0], y)); bolt_(v[0], v[1], 1.6)
            if p['gleam'] >= 0: g = (X - CX) * .8 + (Y - GROUND + 24) * .6; f.flat(m & (np.abs(g + 44 - 88 * p['gleam']) < 1.8), (MINT, RUST, MINT, STEEL)[k][-1])
    for k, (x, y, r) in enumerate(p['loose']):                     # nuts that nobody had tightened
        q = (CX + x, min(GROUND - 2.4, GROUND + y)); f.slab([(q[0] + 3 * math.cos(r + v * tau / 6), q[1] + 2.8 * math.sin(r + v * tau / 6)) for v in range(6)], (STEEL, COPPER, RUST)[k % 3], .7, .3); f.flat(np.hypot(X - q[0], Y - q[1]) < 1.1, STEEL[0])
    f.p = p; f.tip = tip; return f
def idle(i):
    t, b, l, l2, l3 = sway(i); c = max(0., math.sin(tau * 3 * (t - .5))) if .5 < t < .84 else 0.; e = {4: .35, 5: .06, 6: .5}.get(i, 1.) * (.9 + .1 * (i % 5 != 2))          # he tries his pliers twice, and a drop goes by itself
    k = (t - .30) / .28; return figure(o=(.3 * l, -3 - .9 * b), r=.012 * l2, tail=((27, -33), (39 + .4 * l, -37 - .6 * b), (45 + 1. * l2, -52 - .8 * b), (40 + 1.8 * l2, -71 - 1.2 * b), (24 + 2.6 * l3, -83 - 1.4 * l), (4 + 3.2 * l3, -80 - 1.8 * l2)), can=.35 + .07 * l3, drip=k if 0 < k < 1 else 0., c1=(-37 - 1.2 * c + .6 * l2, -13 - .5 * b, .04 + .03 * l2, .4 - .36 * c), c2=(-31 + .8 * l2, -50 - 1.1 * l, .45 + .05 * l3, .4 + .25 * l3), lamp=e, needle=.3 + .22 * math.sin(tau * 2 * t) + .1 * (i % 3 == 0) * (0 < i), brow=.4 + .3 * c)
AT = steps(BASE, None, dict(o=(5, -1), r=.05, tail=((27, -33), (42, -33), (53, -46), (51, -66), (37, -81), (17, -83)), can=.55, c1=(-34, -14, .1, .5), near=((-6, 0), (4, 0), (22, 0), (40, 0)), brow=.7, needle=.6), dict(o=(11, 2), r=.12, tail=((27, -32), (42, -29), (57, -39), (61, -58), (52, -76), (34, -86)), can=.85, near=((1, 0), (10, 0), (27, 0), (44, 0)), far=((-4, -3), (13, -4), (34, -4), (50, -3)), c1=(-29, -12, .15, .6), c2=(-24, -44, .6, .6), brow=1., needle=.9), dict(o=(15, 5), r=.17, tail=((27, -31), (41, -25), (59, -32), (67, -50), (62, -70), (46, -83)), can=1.1, near=((6, 0), (14, 0), (30, 0), (46, 0)), c1=(-25, -10, .2, .8), c2=(-20, -40, .7, .8), jaw=.7, needle=1.1),
    dict(o=(-16, -8), r=-.12, tail=((27, -34), (33, -52), (27, -74), (7, -90), (-17, -92), (-38, -80)), can=-.05, c1=(-64, -10, 0., .9), c2=(-60, -42, .1, 1.), near=((-25, -3), (-16, 0), (4, 0), (24, 0)), far=((-28, -6), (-8, -4), (12, -4), (32, -3)), jaw=1., needle=1.), dict(o=(-27, -5), r=-.16, tail=((25, -36), (22, -56), (6, -74), (-18, -80), (-41, -72), (-58, -57)), can=-.42, press=1., c1=(-72, -7, -.1, .1), c2=(-66, -32, -.1, .2), near=((-37, 0), (-26, 0), (-7, 0), (13, 0)), far=((-40, -3), (-18, -4), (1, -4), (22, -3)), brow=1.2, jaw=.3), dict(o=(-27, -3), r=-.13, tail=((25, -36), (23, -55), (8, -73), (-16, -79), (-40, -72), (-58, -58)), can=-.36, press=.6, c1=(-70, -8, -.05, .2)),
    dict(o=(-18, -6), r=-.06, tail=((26, -35), (31, -54), (25, -74), (5, -87), (-17, -87), (-37, -76)), can=.05, press=0., c1=(-58, -14, 0., .5), c2=(-50, -44, .2, .5), near=((-27, -3), (-18, 0), (2, -2), (22, 0)), far=((-30, -5), (-10, -4), (9, -5), (30, -3)), brow=.7, needle=.6), dict(o=(-8, -5), r=-.02, tail=((27, -34), (37, -46), (40, -65), (29, -81), (9, -87), (-11, -81)), can=.2, c1=(-48, -14, .02, .4), c2=(-39, -49, .35, .4), near=((-18, 0), (-11, -3), (12, 0), (35, -2)), far=((-20, -3), (-2, -6), (21, -4), (42, -5))), dict(new=1, o=(-2, -3.6), tail=((27, -33.4), (39.4, -39), (45, -56), (38, -74), (20, -84.6), (0, -80.6)), can=.31, c1=(-39, -13.4, .03, .4), c2=(-33, -50, .42, .4), brow=.5))
def attack(i):
    f = idle(0) if i == 0 else figure(**AT[i])
    if i in (4, 5):
        s, l = f.solid.copy(), f.lit.copy(); [sweep(f, CX - 22, GROUND - 40 + 4 * k, 84 - 8 * k, 5.6 if i == 4 else 4.7, 4.1 if i == 4 else 3.0, 5., .8, VENOM) for k in (0, 1)]; f.lit = np.where(s, l, f.lit)
    if i in (5, 6):
        x, y = f.tip; f.glow(blast(x - 4, y + 1, 21 if i == 5 else 19, 1.15 if i == 5 else .5, 3 + i, .9) * (~f.solid), VENOM); sparks(f, [(x - 4 + (20 + 4 * (i - 5)) * math.cos(k * .8 + 2.2), y + (17 + 4 * (i - 5)) * math.sin(k * .8 + 2.2), 1.2) for k in range(7)], VENOM); dust(f, CX - 48, GROUND - 1, 7, 26, .8 if i == 5 else .5, 3)
        if i == 5: sparks(f, [(CX + 24 - 9 * k, GROUND - 66 - 6 * math.sin(k * 1.4), 1.3) for k in range(5)], BULB)
    if i == 7: x, y = f.tip; f.glow(np.max([np.clip(1.2 - np.hypot(X - x + 3 * k, Y - y - 8 - 9 * k) / 2.2, 0, 1) for k in range(3)], 0), VENOM)
    return f
IN = dict(o=(0., 6.), r=0., tail=((27., -36.), (39., -42.), (38., -56.), (24., -63.), (6., -62.), (-10., -56.)), can=-.1, c1=(-34., -10., .3, 0.), c2=(-24., -34., .3, 0.), near=((-5, 0.), (-4., 0.), (13., 0.), (30., 0.)), far=((-10., -3.), (4., -4.), (20., -4.), (34., -3.)))
CT = steps(BASE, None, dict(o=(2, -6), r=.04, c1=(-38, -18, .25, .8), c2=(-28, -55, .7, .9), tail=((27, -34), (41, -42), (46, -60), (37, -78), (19, -88), (-1, -84)), brow=.8, needle=.8), dict(o=(3, 1), c1=(-30, -14, .3, .2), c2=(-22, -44, .4, .2), tail=((27, -34), (41, -40), (44, -56), (32, -70), (13, -74), (-6, -68)), can=.1, shut=.22, near=((-8, 0), (-4, 0), (15, 0), (34, 0)), brow=1.1, lamp=.7), dict(IN, shut=.6, lamp=.5), dict(IN, shut=1.), dict(IN, shut=1., gleam=.1), dict(IN, shut=1., gleam=.37), dict(IN, shut=1., gleam=.64), dict(IN, shut=1., gleam=.92), dict(IN, shut=.55, gleam=-1., lamp=.6), dict(new=1, o=(1, 0), shut=.12, c1=(-35, -13, .1, .7), c2=(-28, -47, .5, .8), tail=((27, -33), (41, -39), (47, -55), (39, -73), (21, -84), (1, -80)), lamp=1.), None)
def cast(i):
    if i in (0, 11): return idle(0)
    f = figure(**CT[i])
    if i == 4: dust(f, CX + 2, GROUND - 1, 10, 42, .9, 3); sparks(f, [(CX + 2 + 40 * math.cos(k * .62 + 3.3), GROUND - 22 + 30 * math.sin(k * .62 + 3.3), 1.3) for k in range(7)], BULB)
    if 5 <= i <= 8:                                               # and the rivets go in, one after the other
        x = CX - 24 + 17 * (i - 5); f.glow(np.max([np.clip(1.25 - np.hypot(X - x, Y - GROUND + 12 + 14 * k) / 3.4, 0, 1) for k in (0, 1)], 0), BULB); sparks(f, [(x + 8 * math.cos(k * 1.3 + i), GROUND - 20 + 13 * math.sin(k * 1.3 + i), 1.2) for k in range(6)], BULB); sparks(f, [(CX + 2 + 44 * math.cos(k * 1.05 + 3.1 + i * .3), GROUND - 24 + 32 * math.sin(k * 1.05 + 3.1 + i * .3), 1.1) for k in range(4)], SHINE)
    return f
HT = steps(BASE, dict(o=(14, -9), r=.18, tail=((27, -33), (43, -31), (58, -40), (68, -56), (64, -76), (48, -86)), can=1.2, c1=(-26, -30, .8, 1.), c2=(-16, -58, 1.1, 1.), near=((-1, -9), (4, -4), (24, 0), (46, 0)), far=((-4, -12), (12, -7), (32, -4), (52, -3)), lamp=.25, brow=-.9, jaw=1.2, needle=1.6, loose=((-36, -46, .3), (-46, -32, 1.), (-30, -62, .7))), dict(o=(23, -10), r=.26, tail=((27, -33), (43, -29), (60, -34), (74, -47), (75, -67), (62, -81)), can=1.5, c1=(-16, -36, 1.1, 1.), c2=(-6, -64, 1.4, 1.), near=((9, -14), (14, -8), (34, 0), (55, 0)), far=((6, -17), (22, -11), (42, -4), (61, -3)), loose=((-50, -44, .8), (-62, -28, 1.6), (-42, -70, 1.3))), dict(o=(19, -1), r=.05, tail=((27, -33), (41, -34), (52, -47), (53, -67), (41, -82), (21, -84)), can=.5, c1=(-24, -16, .2, .6), c2=(-14, -46, .5, .6), near=((7, 0), (13, 0), (35, 0), (56, 0)), far=((4, -3), (22, -4), (44, -4), (62, -3)), lamp=.5, jaw=.4, loose=((-62, -18, 1.4), (-76, -10, 2.2), (-52, -44, 2.))), dict(o=(13, -3), r=0., tail=((27, -33), (39, -39), (43, -56), (33, -73), (14, -80), (-6, -74)), can=.2, c1=(-29, -13, 0., .4), c2=(-19, -50, .4, .4), near=((1, -3), (7, 0), (29, -3), (50, 0)), loose=((-68, 0, 1.8), (-84, 0, 2.6), (-58, -6, 2.6)), lamp=.9, brow=.6, jaw=0., needle=.8), dict(o=(7, -3), tail=((27, -33), (40, -37), (48, -52), (43, -71), (27, -83), (7, -81)), can=.4, c1=(-34, -13, .04, .4), c2=(-25, -50, .45, .4), near=((-5, 0), (1, -3), (23, 0), (44, -2)), far=((-7, -3), (11, -5), (33, -4), (51, -4)), loose=((-68, 0, 1.8), (-84, 0, 2.6))), dict(new=1, o=(2, -3), brow=.6, needle=.5, c1=(-36, -13, .04, .4), c2=(-29.6, -50, .45, .4), near=((-10, 0), (-4, 0), (18, 0), (39, 0)), loose=((-68, 0, 1.8),)), None)
def hurt(i): return idle(0) if i == 6 else figure(**HT[i])
DT = steps(BASE, dict(HT[0]), dict(HT[1]), dict(HT[2], jaw=1., loose=((-62, 0, 1.4), (-76, 0, 2.2))), dict(o=(12, 0), r=-.03, tail=((27, -33), (41, -39), (45, -57), (34, -74), (14, -79), (-6, -71)), can=-.1, c1=(-32, -9, -.1, .2), c2=(-22, -40, .1, .2), near=((1, 0), (7, 0), (29, 0), (50, 0)), far=((0, -3), (18, -4), (40, -4), (58, -3)), lamp=.6, brow=-.8, jaw=.3, needle=0.), dict(o=(10, -2), r=.03, lamp=1., brow=-1., jaw=.6, fall=.02), dict(o=(10, -1), lamp=.35, fall=.16), dict(lamp=.7, fall=.36), dict(lamp=.2, fall=.62), dict(lamp=.45, fall=.88), dict(lamp=.12, fall=1.2), dict(lamp=0., fall=1.2))
def death(i):
    f = figure(**DT[min(i, len(DT) - 1)])
    if 6 <= i <= 9: dust(f, CX + 8, GROUND - 1, 10, 54, (.5, .9, .8, .5)[i - 6], i); sparks(f, [(CX - 30 + (k * 31 + i * 17) % 84, GROUND - 5 - (k * 13 + i * 7) % 20, 1.2) for k in range(5)], BULB)
    f.gone = {11: .10, 12: .27, 13: .47, 14: .68, 15: .90, 16: 9}.get(i, 0); return f
CLIPS = dict(idle=(idle, 24), attack=(attack, 10), cast=(cast, 12), hurt=(hurt, 7), death=(death, 17)); STRIKES = dict(attack=[5]); VOICE, LIGHT, BITS = 'scorpion', VENOM, MINT
