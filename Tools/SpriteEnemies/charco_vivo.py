"""Charco con Dientes: it rained once, a long time ago, and it has not been thirsty since. Mind the umbrella: its owner did not."""
import kit; CANVAS = (316, 150, 186, 128); kit.canvas(*CANVAS)
from kit import *
WATER = ramp('0a0d24', '202a5a', '3b5290', '648cc4', 'a6cbea', 'f2fbff'); MUD = ramp('1a1218', '3a2826', '66503e', '94795a', 'c0a67e'); GUM = ramp('280a22', '661c42', 'b03c62', 'ea7e8c'); TOOTH = ramp('6e5a5c', 'c2ae90', 'f2e8c8', 'fffef4'); DEEP = ramp('04050e', '0c1024', '18204a'); RED = ramp('3c0818', '90182a', 'd43c38', 'f98a66'); CANE = ramp('3a1c12', '94602c', 'dcae5c'); PAPER = ramp('7e8298', 'c8ccd4', 'fbfaf0'); MOON = ramp('4a4210', 'b09a24', 'f4e264', 'fffbc4', 'ffffff'); STEAM = ramp('3a4a78', '6a82b0', 'a4c0dc', 'e4f2fa'); FOAM = ramp('24408c', '4f8ae0', 'a0d4ff', 'eafaff', 'ffffff')
PALETTE = WATER + MUD + GUM + TOOTH + DEEP + RED + CANE + PAPER
#  px, pw: middle and half width of the puddle; hx: where its head comes out; up: how high; lean: how much the wave falls over; op: how open the jaws; ey: lift of each eye; eyes; umb: foot and tilt of the umbrella; boat: x, y, tilt; t: ripples; drops: water in the air (x, y, r); bits: teeth in the air (x, y, turn); dry: how much of it is gone; whirl
BASE = dict(px=0., pw=1., hx=-4., up=1., lean=0., op=1., wide=1., ey=(0., 0.), eyes=.95, look=(-2.6, .6), brow=.3, umb=(40., -8., .27), boat=(42., -3.4, .05), t=0., drops=(), bits=(), dry=0., head=1, cloud=None, sink=0., crown=1.)
def figure(**kw):
    p = dict(BASE); p.update(kw); f = Fig(); gx = CX + p['px']; G = lambda q: (CX + q[0], min(GROUND + .6, GROUND + q[1])) + tuple(q[2:]); t = p['t']; pw = p['pw']; dry = p['dry']
    def D(q): h = max(0., -q[1] - 5) / 42; w = .9 * math.sin(tau * (2 * t + q[0] * .013 + h * .4)) * min(1, h * 2); return (CX + p['hx'] - 1 + q[0] * .93 * p['wide'] + p['lean'] * h ** 1.4 + w, min(GROUND + .6, GROUND - 8 + (q[1] + 5) * p['up'] + .10 * abs(p['lean']) * h * h * 1.)) + tuple(q[2:])
    P = lambda *L: [D(q) for q in L]
    # mud all round, with the prints of those who came to drink
    f.form([G((x * (.74 + .26 * min(1, pw) + .5 * max(0, pw - 1)) + p['px'], y * (.52 + .48 * min(1, pw)))) for x, y in ((-48, .6), (-52, -2.6), (-50, -7), (-41, -12), (-24, -15.4), (0, -17), (24, -15.8), (41, -12), (51, -7), (53, -2.6), (49, .6))], MUD, 5, .04, .34)
    for x, y in ((-44, -2.4), (43, -8.2), (-34, -10.6), (47, -2.6)): q = G((x * (.74 + .26 * min(1, pw)) + p['px'], y * (.52 + .48 * min(1, pw)))); f.orb(q[0], q[1], 2.6, 1.5, MUD, .16)
    # the water
    U, V = (X - gx) / (48 * pw + .01), (Y - GROUND + 7.2 - 3 * max(0, 1 - pw)) / (7.6 * (.35 + .65 * pw)); d = np.hypot(U, V); m = d < 1 + .05 * np.sin(np.arctan2(V, U) * 7 + 1)
    if pw > .06:
        cx_ = (X - CX - p['hx']) / 52; rp = np.sin((np.hypot(cx_, V * .8) * 4.2 - t * 2) * tau); f.part(m, WATER, .36 + .20 * rp * (d > .3) - .10 * U + .12 * (V > .55), .55, line=MUD[0]); f.flat(m & (np.abs(V + .74 - .1 * np.sin(X * .3)) < .10) & (np.abs(U + .1) < .55) & (np.sin(X * .7 + 9 * t) > -.2), WATER[4])
        if dry > .15:                                              # somebody has pulled the plug
            an = np.arctan2(V, U); f.flat(m & (np.sin(an * 2 + d * 9 - tau * t * 3) > .55) & (d < .95), WATER[4]); f.flat(m & (d < .24), DEEP[0])
    if dry > .3:
        for a, b, c in (((-34, -7), (-22, -5), (-26, -1.6)), ((-22, -5), (-8, -8), (4, -5)), ((4, -5), (16, -9), (28, -6)), ((4, -5), (10, -2), (8, 0)), ((28, -6), (38, -8), (46, -5)), ((28, -6), (32, -2), (30, 0))): f.stroke([G(a), G(b), G(c)], MUD[0], .6, f.solid & ~m)
    # what fell in: an umbrella, up to its neck, and a paper boat that is still afloat
    ux, uy, ua = p['umb']; ux -= 5; o = G((ux, uy)); cu, su = math.cos(ua), math.sin(ua); K = lambda a, b: (o[0] + a * cu + b * su, min(GROUND + .4, o[1] + a * su - b * cu))
    f.limb([K(0, 38), K(0, 50), K(.4, 55), K(4, 57.6), K(7.4, 55), K(7.4, 51)], (1.5, 1.5, 1.5, 1.5, 1.6, 1.8), CANE, .16, n=40); f.form([K(-1.4, 0), K(-6, 8), K(-6.6, 20), K(-4.6, 32), K(-1.8, 40), K(1.8, 40), K(5, 32), K(7, 20), K(6.4, 8), K(1.4, 0)], RED, 5, .06); [f.stroke([K(a * .3, 39), K(a, 20), K(a * .7, 2)], RED[1], .7) for a in (-2.4, 2.6)]; f.form([K(-7, 17), K(0, 14.6), K(7.6, 17), K(7.2, 21), K(0, 18.6), K(-6.8, 21)], CANE, 2, .2); f.form([K(-6.6, 9), K(-9.6, 5), K(-6, 2, ), K(-2, 5)], RED, 2, -.02); f.form([K(6.6, 9), K(10, 4.6), K(6, 1.4), K(2, 5)], RED, 2, -.12)
    if pw > .3 and uy < -4: f.flat((np.hypot((X - o[0]) / 11, (Y - o[1] - 1.) / 2.6) < 1) & (np.hypot((X - o[0]) / 11, (Y - o[1] - 1.) / 2.6) > .66) & (Y > o[1]), WATER[4])
    # the head: a wave that got up and stayed up
    if p['head']:
        up, op = p['up'], p['op']
        def eye(n, x, y):
            q = P((x, y - p['ey'][n]))[0]; q = (q[0], min(q[1], GROUND - 12 + 0 * n)); r = (10.4, 9.)[n]; f.orb(q[0], q[1], r, r * .96, WATER, .10 - .06 * n); o_ = p['eyes']; e = (q[0] - 1.6, q[1] + .4); r2 = r - 2.7; ball_ = np.hypot(X - e[0], Y - e[1]) < r2; f.flat(ball_, DEEP[0]); lk = (e[0] + p['look'][0], e[1] + p['look'][1]); sl = (.42, -.42)[n] * p['brow']; lidv = (Y - e[1]) - sl * (X - e[0]); vis = ball_ & (lidv > r2 * (1 - 2. * min(1, o_)) - .4)
            f.glow(np.where(vis, 1.16 - .085 * np.hypot(X - e[0] + 2, Y - e[1] + 2), 0), MOON); f.flat(vis & (np.hypot((X - lk[0]) / 1.7, (Y - lk[1]) / 3.4) < 1), DEEP[0]); lid = ball_ & ~vis; f.ink(lid, WATER, .62 - .05 * (Y - e[1]) - .1 * n, .4); f.flat(lid & (lidv > r2 * (1 - 2. * min(1, o_)) - 1.6), WATER[1]); f.flat(np.hypot(X - q[0] + r * .5, Y - q[1] + r * .78) < 1.2, WATER[5])
        BACK = [(-43, -3), (-47, -14), (-44, -27), (-36, -38), (-22, -44.6), (-6, -46.6), (12, -45.6), (27, -39.6), (37, -28), (41, -14), (39, -3), (20, .4), (-22, .4)]; m = ring(P(*BACK)); sp = [(-41, -30, -10, -11, 4.6), (-33, -40, -5, -16, 4.6), (-3, -45, 1, -15, 5), (28, -39, 6, -14, 4.6), (38, -25, 9, -8, 4.2)]          # it stands up like the splash of a stone, crown and all
        for n, (x, y, i_, j_, w) in enumerate(sp):
            z = p['crown'] * (1 + .16 * math.sin(tau * (2 * t + n * .23))); k = tube(P((x, y + 5), (x + i_ * .4 * z, y + j_ * .5 * z), (x + i_ * z, y + j_ * z)), (w, w * .5, .9), 20)[0]; m |= k; q = D((x + i_ * 1.22 * z, y + j_ * 1.3 * z - 2 - 2.4 * math.sin(tau * (2 * t + n * .23)))); z > .3 and f.orb(q[0], q[1], 1.9, 2.3, WATER, .16)
        f.part(m, WATER, relief(m, 11) - .07); s = np.sin((X - CX - p['hx'] - p['lean'] * np.clip((GROUND - Y) / 42, 0, 2) ** 1.4) * .62 + 1.6 * np.sin(Y * .16 + tau * t)) > .86; f.flat(m & s & (Y < D((0, -9))[1]) & (((X * 3 + Y * 5).astype(int) % 7) > 1), WATER[3])
        for x, y, r in ((-39, -26, 1.5), (-34, -35, 1.1), (33, -30, 1.6), (30, -20, 1.), (-41, -14, 1.)): q = D((x, y)); g = np.hypot(X - q[0], Y - q[1] + 2 * math.sin(tau * t + x)); f.flat(m & (g < r + .6), WATER[1]); f.flat(m & (g < r - .3), WATER[4])                 # bubbles
        # jaws
        cl = -13.; lip = [(-37, -9), (-37, cl + (-22 - cl) * op), (-28, cl + (-31.6 - cl) * op), (-10, cl + (-35 - cl) * op), (9, cl + (-33.6 - cl) * op), (24, cl + (-26 - cl) * op), (31, -9)]; low = [(31, -9), (21, -4.4), (5, -2.4), (-12, -2.2), (-28, -4.4), (-37, -9)]
        A = [curve(P(*lip), n / 15) for n in range(16)]; B = [curve(P(*low), n / 11) for n in range(12)]; hole = poly([tuple(q) for q in A] + [tuple(q) for q in B]); f.flat(grow(grow(hole)) & m, GUM[2]); f.flat(grow(hole) & m, GUM[0]); f.flat(hole, DEEP[0]); c = D((-3, cl + (-15 - cl) * op)); a = np.arctan2((Y - c[1]) * 1.7, X - c[0]); r = np.hypot(X - c[0], (Y - c[1]) * 1.7)
        f.flat(hole & (np.sin(a * 2 + r * .42 - tau * t * 2) > .25) & (r < 26), DEEP[1]); f.flat(hole & (np.sin(a * 2 + r * .42 - tau * t * 2) > .72) & (r < 24) & (r > 5), DEEP[2])
        f.stroke([tuple(q) for q in A[2:-2]], GUM[3], .7, m, 70)
        for n in range(9):                                         # the ones above, each from a different mouth
            u = (n + .75) / 9.5; q, q1 = curve(P(*lip), .10 + .80 * u), curve(P(*lip), .13 + .80 * u); g = math.dist(q, q1) or 1; tx, ty = (q1[0] - q[0]) / g, (q1[1] - q[1]) / g; L = (6, 9.5, 7, 11, 7.5, 9, 11.5, 7, 6)[n] * (.62 + .38 * min(1.2, op)) * min(1, .5 + .5 * up); w = (2.4, 3, 2.6, 3.3, 2.7, 3, 3.2, 2.6, 2.2)[n]; k = (.3, -.4, .2, .3, -.3, .4, -.2, .3, 0)[n]; nx, ny = -ty * .35 + .0, abs(tx) * .4 + .75; f.part(poly([(q[0] - tx * w, q[1] - ty * w), (q[0] + tx * w, q[1] + ty * w), (q[0] + nx * L + k * 3, q[1] + ny * L)]), TOOTH, .92 - .035 * n - .3 * (X > q[0] + k), 0, line=GUM[0])
        # lower lip and its teeth: the near edge of the puddle
        for n in range(8):
            u = (n + .5) / 8; q = curve(P(*low[::-1]), .06 + .88 * u); L = (6.5, 9, 6, 8.5, 6.5, 9.5, 6.5, 7.5)[n] * (.7 + .3 * min(1.2, op)) * min(1, .45 + .55 * up); w = 2.9; k = (.5, -.3, .4, -.2, .3, -.4, .2, -.6)[n]; f.part(poly([(q[0] - w, q[1] + 1.6), (q[0] + w, q[1] + 1.6), (q[0] + k * 3, q[1] - L)]), TOOTH, .84 - .035 * n - .3 * (X > q[0] + k), 0, line=GUM[0])
        E = P(*low[::-1]); f.limb(E, (2.2, 2.9, 3.2, 3.3, 2.9, 2.2), WATER, .08, n=60); f.stroke([(x - .5, y - 1.7) for x, y in E], WATER[5], .55, None, 60)
        eye(1, 12.6, -49); eye(0, -17, -47)
        if up > .5:                                                # it drips
            for n, x in enumerate((-33, -12, 13)): z = (t * 2 + n * .37) % 1; q = curve(P(*lip), (.18, .45, .70)[n]); f.flat(np.hypot((X - q[0] - 3) * 1.3, Y - q[1] - 3 - 18 * z * op) < 1.5, WATER[5]) if z < .8 else None
    if p['cloud']:                                                 # what it is when it is not a puddle: the same thing, a little higher
        cx_, cy_, z, o_ = p['cloud']; q = (CX + cx_, GROUND + cy_)
        for n, (x, r, sl) in enumerate(((-9.4, 6.4, .42), (8.6, 5.8, -.42))): e = (q[0] + x * z, q[1]); b_ = np.hypot(X - e[0], Y - e[1]) < r * z; vis = b_ & (np.abs(Y - e[1]) < r * o_ * z) & (Y - e[1] > sl * (X - e[0]) - r * .7 * z); f.flat(b_, DEEP[0]); f.glow(np.where(vis, 1.16 - .1 * np.hypot(X - e[0] + 2, Y - e[1] + 1.5), 0), MOON); f.flat(vis & (np.hypot((X - e[0] + 1.6) / 1.4, (Y - e[1]) / 2.8) < 1), DEEP[0])
        mo = ring([(q[0] + x * z, q[1] + y * z) for x, y in ((-17, 9), (-8, 12), (0, 12.6), (8, 12), (16, 8), (9, 17), (0, 19.4), (-9, 17.6))]); f.flat(mo, DEEP[0])
        for n in range(6): x = -12.6 + 4.9 * n; f.ink(poly([(q[0] + (x - 2.3) * z, q[1] + 10.4 * z), (q[0] + (x + 2.3) * z, q[1] + 10.4 * z), (q[0] + x * z, q[1] + (16.4 + (n % 2)) * z)]) & grow(mo), TOOTH, np.full((H, W), .9 - .04 * n), 0)
        f.smoke([(q[0] + x * z + 2 * math.sin(tau * t + n), q[1] + y * z + 1.5 * math.cos(tau * t + n * 2), r * z, 1.04) for n, (x, y, r) in enumerate(((-24, 6, 10), (-13, -6, 12), (2, -10, 13), (16, -5, 12), (27, 6, 10), (14, 15, 11), (-2, 18, 11), (-15, 15, 10), (0, 4, 14)))], STEAM, seed=5)
    bx, by, ba = p['boat']; bx -= 5; o = G((bx, by)); cu, su = math.cos(ba), math.sin(ba); K = lambda a, b: (o[0] + a * cu - b * su, min(GROUND + .4, o[1] + a * su + b * cu)); f.slab([K(-6, -4), K(0, -13), K(5.4, -4)], PAPER, .95, .5); f.slab([K(-11, -6), K(-6, 1.6), K(6, 1.6), K(11, -6), K(4, -3.6), K(-4, -3.6)], PAPER, .92, .45); f.stroke([K(0, -12), K(0, -4)], PAPER[0], .5); f.stroke([K(-6, -3.4), K(0, .8), K(6, -3.4)], PAPER[1], .5)
    if pw > .3 and by > -8: f.flat((np.abs(Y - o[1] - 1.8) < .8) & (np.abs(X - o[0]) < 9) & (np.sin(X * 1.1 + 12 * t) > -.4) & m, WATER[4]) if not p['head'] else f.flat((np.abs(Y - o[1] - 1.8) < .8) & (np.abs(X - o[0]) < 9) & (np.sin(X * 1.1 + 12 * t) > -.4), WATER[4])
    for x, y, r in p['drops']: q = G((x, y)); f.orb(q[0], min(q[1], GROUND - r), r, r * 1.15, WATER, .16)
    for x, y, a in p['bits']: q = (CX + x, min(GROUND - 1.6, GROUND + y)); K = lambda i, j: (q[0] + i * math.cos(a) - j * math.sin(a), q[1] + i * math.sin(a) + j * math.cos(a)); f.part(poly([K(-3, -3), K(3, -3), K(.6, 5.4)]), TOOTH, .85 - .2 * (X > q[0]), 0)
    f.p = p; return f
def idle(i):
    t, b, l, l2, l3 = sway(i); gulp = {15: .25, 16: .6, 17: .85, 18: .5, 19: .15}.get(i, 0)      # it swallows, now and then: you never see what
    return figure(up=1 + .035 * b - .10 * gulp, op=1 + .05 * l2 - .62 * gulp, hx=-4 + .8 * l, lean=1.6 * l2, wide=1 - .012 * b + .03 * gulp, t=t, crown=1 + .10 * l3 - .35 * gulp, eyes={6: .55, 7: .12, 8: .6}.get(i, .95), ey=(.8 * l, -.8 * l), look=(-2.6, .6 + 1.6 * gulp), umb=(40 + .3 * l, -8, .27 + .035 * l2), boat=(42 + 1.2 * l, -3.4 - .8 * l2, .05 + .12 * l3))
ZERO = idle(0).p
def spray(k, x0, y0, n, v, g=1.05, seed=0, r=2.6):                  # drops thrown from one place, that fall where they fall
    out = []
    for j in range(n):
        h = lambda q: (math.sin(j * 12.99 + seed * 78.2 + q * 37.7) * 43758.5) % 1; a = math.pi * (.08 + .84 * (j + h(1)) / n); s_ = v * (.45 + .75 * h(2)); y = y0 - math.sin(a) * s_ * k + g * k * k
        if y < 2: out.append((x0 + math.cos(a) * s_ * .9 * k, y, max(.9, r * (.45 + .7 * h(3)) - .16 * k)))
    return tuple(out)
AT = steps(ZERO, None, dict(up=.80, op=.45, crown=.7, lean=4, hx=0, wide=1.03, brow=.8, t=.08, look=(-3, 0)), dict(up=.46, op=.06, crown=.3, lean=6, hx=5, wide=1.07, t=.16, umb=(40, -8, .20)), dict(up=.10, op=0., crown=0., hx=10, wide=1.02, lean=0, t=.24, eyes=.62, boat=(43, -4.4, -.14)),
    dict(up=1.42, op=1.32, crown=1.35, hx=-16, wide=.90, lean=-30, px=-7, pw=1.10, t=.34, eyes=1., umb=(41, -8, .50), boat=(46, -6, .3), drops=spray(1.9, 20, -12, 9, 11, seed=2)), dict(up=1.0, op=.10, crown=.7, hx=-37, wide=1.08, lean=-24, px=-16, pw=1.2, t=.44, eyes=.75, brow=1., look=(-3, 1.4), umb=(41, -8, .12), boat=(45, -4, -.2), drops=spray(2.3, -98, -30, 13, 14, seed=1), bits=((-106, -42, .6), (-98, -66, 2.2), (-64, -52, 3.6))), dict(up=.74, op=.34, crown=.35, hx=-35, lean=-14, eyes=.95, t=.54, drops=spray(3.9, -98, -30, 13, 14, seed=1), bits=((-116, -40, 1.6), (-92, -66, 3.6), (-58, -58, 5.))), dict(up=.34, op=.1, crown=.2, hx=-22, lean=-4, wide=1.04, px=-9, pw=1.1, t=.64, umb=(40, -8, .30), boat=(42, -3, .1), drops=spray(6., -98, -30, 13, 14, seed=1), bits=((-122, -10, 2.6), (-94, -40, 5.), (-54, -34, 6.4))), dict(up=.72, op=.6, crown=.8, hx=-10, lean=2, wide=1., px=-3, pw=1.03, t=.76, drops=(), bits=((-124, -1, 3.1), (-95, -2, 6.2), (-51, -4, 7.))), dict(up=1.05, op=.95, crown=1.15, hx=-5, lean=1, px=0, pw=1., t=.9, bits=(), brow=.4, look=(-2.6, .6), umb=ZERO['umb'], boat=ZERO['boat']))
def attack(i):
    f = idle(0) if i == 0 else figure(**AT[i])
    if i == 5:                                                     # shut, with a splash
        g = ~grow(f.solid); f.glow(blast(CX - 98, GROUND - 27, 22, 1., 4) * g, FOAM); [f.glow(tube([(CX - 96 + 22 * math.cos(a), GROUND - 22 + 18 * math.sin(a)), (CX - 97 + 30 * math.cos(a), GROUND - 28 + 30 * math.sin(a)), (CX - 98 + 34 * math.cos(a), GROUND - 26 + 40 * math.sin(a))], (3., 2., .4), 20)[0] * .8 * g, FOAM) for a in (3.3, 3.9, 4.5, 5.1)]
    if i == 6: f.glow(blast(CX - 100, GROUND - 22, 20, .42, 5) * ~grow(f.solid), FOAM)
    return f
CT = steps(ZERO, None, dict(up=.82, op=.5, crown=.6, t=.08, eyes=.8, brow=0.), dict(up=.48, op=.15, crown=.2, wide=.92, pw=.95, t=.16, eyes=.6), dict(up=.10, op=0., crown=0., wide=.8, pw=.86, t=.24, eyes=.45), dict(head=0, pw=.72, cloud=(-6, -34, .72, .3), t=.32, dry=.05), dict(pw=.60, cloud=(-6, -54, 1.0, .9), t=.42, boat=(41, -3, .16)), dict(pw=.56, cloud=(-9, -58, 1.08, .95), t=.52), dict(cloud=(-4, -57, 1.06, .95), t=.62), dict(pw=.72, cloud=(-5, -48, .85, .5), t=.72, drops=((-22, -26, 1.8), (-10, -16, 2.2), (2, -28, 1.7), (12, -14, 2.1), (-30, -10, 1.6), (22, -24, 1.6))), dict(head=1, cloud=None, up=.42, op=.2, crown=1.3, wide=.9, pw=.88, t=.8, dry=0., eyes=.9, brow=.3, drops=((-24, -30, 1.8), (8, -40, 2.), (26, -26, 1.6)), boat=(42, -5, -.1)), dict(up=1.10, op=.9, crown=1.2, wide=.96, pw=1., t=.9, drops=(), boat=ZERO['boat']), None)
def cast(i):
    if i in (0, 11): return idle(0)
    f = figure(**CT[i])
    if i in (2, 3): f.smoke([(CX - 5 + 34 * math.sin(n * 2.4), GROUND - 22 - 7 * (n % 4) - 8 * (i - 2) - (8 if i == 2 else 0), 3.4 + 1.6 * (i - 2) + (n % 3), 1.) for n in range(8)], STEAM, seed=i)
    if 4 <= i <= 8:
        f.smoke([(CX - 5 + (16 - n) * math.sin(n * 1.9 + i), GROUND - 13 - 5.4 * n, 3.6 - .3 * n, .9) for n in range(5)], STEAM, seed=i); sparks(f, [(CX - 6 + 48 * math.cos(n * 1.7 + i * .25), GROUND - 52 - 36 * math.sin(n * 2.6 + i * .3), 1.1 if n % 2 else .8) for n in range(9)], MOON)
    return f
HT = steps(ZERO, dict(hx=3, lean=16, up=.94, op=1.15, crown=1.25, eyes=.2, brow=-.8, t=.1, umb=(42, -8, .62), boat=(49, -16, .5), drops=spray(1.7, -30, -26, 8, 11, seed=3), bits=((-52, -30, .8),)), dict(hx=8, lean=26, up=.86, op=1.25, crown=1.4, eyes=.14, t=.2, umb=(43, -8, .74), boat=(53, -26, .9), drops=spray(2.8, -30, -26, 8, 11, seed=3), bits=((-62, -40, 1.8),)), dict(hx=5, lean=6, up=.78, op=.5, crown=.6, wide=1.06, eyes=.5, t=.36, umb=(41, -8, .12), boat=(50, -14, .3), drops=spray(5., -30, -26, 8, 11, seed=3), bits=((-74, -26, 3.),)), dict(hx=0, lean=-5, up=.94, op=.3, crown=.8, wide=1.02, eyes=.8, brow=1., t=.52, umb=(40, -8, .34), boat=(45, -2.6, -.12), drops=(), bits=((-80, -2, 3.14),)), dict(hx=-3, lean=0, up=1.03, op=.7, crown=1., wide=1., t=.7, umb=(40, -8, .25), boat=(43, -3.6, .1), brow=.8), dict(hx=-4, up=1.01, op=.92, t=.88, brow=.45, umb=(40, -8, .28), boat=(42, -3.4, .04), bits=(), eyes=.95), None)
def hurt(i): return idle(0) if i == 6 else figure(**HT[i])
LEFT = ((-34, -3, 2.9), (-20, -8, .4), (-6, -2, 3.6), (9, -7, 2.6), (22, -2.4, .7))
DT = steps(ZERO, dict(HT[0]), dict(HT[1]), dict(hx=2, lean=0, up=1.12, op=.8, crown=1., eyes=1., brow=-1., look=(-1, 1.6), t=.34, umb=(41, -8, .2), boat=(45, -3, .1), drops=(), bits=(), wide=.98), dict(up=.90, wide=.86, op=.6, crown=.5, dry=.2, pw=.92, t=.5, lean=5, eyes=.95, umb=(40, -7, .36), boat=(38, -3.6, -.2)), dict(up=.64, wide=.70, op=.5, crown=.3, dry=.3, pw=.78, t=.66, lean=-4, umb=(41, -6, .60), boat=(30, -4, .3)), dict(up=.40, wide=.56, op=.3, crown=.1, dry=.5, pw=.62, t=.82, lean=2, eyes=.8, umb=(42, -5, .95), boat=(22, -4, -.3)), dict(up=.10, wide=.40, op=0., crown=0., dry=.7, pw=.46, t=.98, eyes=.6, umb=(43, -5, 1.36), boat=(18, -4, .2), bits=LEFT[:2]), dict(head=0, dry=.9, pw=.28, t=1.14, umb=(43, -5, 1.50), boat=(17, -4.6, .34), bits=LEFT[:4]), dict(pw=.12, t=1.3, umb=(43, -5, 1.47), boat=(17, -3.4, .30), bits=LEFT), dict(pw=0., t=1.46), dict(t=1.6))
def death(i):
    f = figure(**DT[min(i, len(DT) - 1)])
    if 7 <= i <= 9: k = i - 7; q = (CX - 3 + 3 * math.sin(i), GROUND - 16 - 9 * k); f.glow(np.where((np.abs(np.hypot(X - q[0], Y - q[1]) - 4.2 + .8 * k) < .7) | (np.hypot(X - q[0] + 1.4, Y - q[1] + 1.4) < .7), .75, 0) * ~f.solid, FOAM)          # and the last thing it says is a bubble
    f.gone = {11: .10, 12: .27, 13: .47, 14: .68, 15: .90, 16: 9}.get(i, 0); return f
CLIPS = dict(idle=(idle, 24), attack=(attack, 10), cast=(cast, 12), hurt=(hurt, 7), death=(death, 17)); STRIKES = dict(attack=[5]); VOICE, LIGHT, BITS = 'ooze', MOON, WATER
