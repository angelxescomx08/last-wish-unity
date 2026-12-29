"""Escalera Infinita: its steps never stop climbing and never get there. At the end there is a door ajar, and somebody behind it who has been waiting for you to come up."""
import kit; CANVAS = (296, 190, 176, 166); kit.canvas(*CANVAS)
from kit import *
OAK = ramp('1c0e18', '482322', '824628', 'bc783c', 'eab566', 'ffe8ac'); RUG = ramp('2c0618', '701428', 'b8263a', 'ea5a4c', 'ffa47c'); IRON = ramp('0b0a16', '25253c', '50546f', '969eb6', 'dfe6ec'); BRASS = ramp('40200e', '98601a', 'dca63a', 'fff09c'); DOOR = ramp('0a1e2c', '164454', '2a7a7c', '5cb09a', 'aee0b8'); FRAME = ramp('3c3246', '7e7080', 'c4b4a4', 'f0e4c4', 'fffdf0'); DARK = ramp('07050e', '160e22', '2c1a30'); LAMP = ramp('6a2c10', 'e08a24', 'ffd866', 'fffbe0')
PALETTE = OAK + RUG + IRON + BRASS + DOOR + FRAME + DARK
#  p0, p1, p2: the foot of the stair, its landing and the threshold; p3, more: the extra flight, and how much of it there is; ph: how far the steps have climbed (at 1 each is where the next one was); da: how the door leans; ajar: how open it is; eye, look: of who is behind; miss: a step of the first flight that is not there; fly: where it is now; foot: where the post of the landing treads; rug: how far the carpet comes out
BASE = dict(p0=(-24., -1.), p1=(33., -33.), p2=(-9., -57.), p3=(24., -78.), more=0., ph=0., da=0., ajar=.68, eye=.85, look=(-.8, .4), miss=-1, fly=(), foot=(39., 0.), rug=1., lamp=1., rail=1., heap=0., knob=0., rx=0.)
NS, RUN, RISE = 7, 8., 5.2; DX, DY = -11.5, -6.6                     # steps of a flight; how wide the stair is, seen from here
def figure(**kw):
    p = dict(BASE); p.update(kw); f = Fig(); G = lambda q: (CX + q[0], min(GROUND + .6, GROUND + q[1]))
    def flight(a, b, m, z, ph, lo, near, miss=-1, n=NS):          # a flight between two points; m: 1 climbs to the right, -1 to the left; z: how far back it is
        v0, v = complex(m * n * RUN, -n * RISE), complex(b[0] - a[0], b[1] - a[1]); w = v / v0; P = lambda x, y, d=0.: G((a[0] + (complex(m * x, -y) * w).real + DX * (z + d), a[1] + (complex(m * x, -y) * w).imag + DY * (z + d))); E = n * RUN
        low = lambda x: x * RISE / RUN; S = lambda q: P(q[0], q[1], q[2] if len(q) > 2 else 0)
        if p['rail'] > .1:                                         # the banister, on the far side
            h = 14 * p['rail']
            for k in range(-1, n + 1):
                x = (k + ph + .5) * RUN
                if 0 < x < E: f.norim |= f.stroke([P(x, (k + ph) * RISE, 1), P(x, low(x) + h, 1)], IRON[3], .95, np.ones((H, W), bool), 16)
            f.limb([P(-1, h - 1, 1), P(E * .5, low(E * .5) + h, 1), P(E + 1, low(E) + h, 1)], (1.7, 1.7), OAK, .10 + lo, n=30)
        f.slab([P(0, -8.6, 1), P(E, low(E) - 8.6, 1), P(E, low(E) - 8.6, 0), P(0, -8.6, 0)], OAK, .16)                               # what is seen under it
        for k in range(n, -2, -1):
            x0, y0 = (k + ph) * RUN, (k + ph) * RISE; x1 = min(E, x0 + RUN); X0 = max(0, x0)
            if x1 <= X0 or x0 >= E or k == miss: continue
            f.slab([S(q) for q in ((X0, y0 + RISE), (x1, y0 + RISE), (x1, y0 + RISE, 1), (X0, y0 + RISE, 1))], OAK, .86 + lo, 0, .15); f.slab([S(q) for q in ((X0, y0 + RISE, .22), (x1, y0 + RISE, .22), (x1, y0 + RISE, .78), (X0, y0 + RISE, .78))], RUG, .74 + lo, line=RUG[0])
            if m > 0 and x0 >= -.01:                               # its riser looks at her
                y_ = max(0, y0); f.slab([S(q) for q in ((X0, y0 + RISE), (X0, y_), (X0, y_, 1), (X0, y0 + RISE, 1))], OAK, .50 + lo); f.slab([S(q) for q in ((X0, y0 + RISE, .22), (X0, y_, .22), (X0, y_, .78), (X0, y0 + RISE, .78))], RUG, .44 + lo, line=RUG[0]); f.stroke([S((X0 - .2, y0 + RISE - .5, .2)), S((X0 - .2, y0 + RISE - .5, .8))], BRASS[2], .5)
        # its side: the saw of the steps above, a straight board below
        top = [(0, max(0, (ph if ph < 1 else 0) * RISE))]
        for k in range(-1, n):
            x0, y1 = (k + ph) * RUN, (k + ph + 1) * RISE
            if k == miss: y1 = low(max(0, x0)) - 3
            for q in ((x0, y1), (x0 + RUN, y1)):
                if q[0] >= -.01: top.append((min(E, max(0, q[0])), q[1]))
                elif q == (x0, y1) and x0 + RUN > 0: top.append((0, y1))
        s = poly([S(q) for q in top] + [P(E, low(E) - 8.6), P(0, -8.6)]); e = (Y - G(a)[1]); f.part(s, OAK, .60 + lo + .22 * (noise(X * .10, Y * .8, 5) - .5)); f.stroke([P(0, -2.4), P(E, low(E) - 2.4)], OAK[1], .8, s); f.stroke([P(0, -7.), P(E, low(E) - 5.6)], OAK[4], .7, s); f.stroke([P(0, -1.4), P(E, low(E) - 1.4)], OAK[4], .4, s)
        for k in range(-1, n):
            x0, y1 = (k + ph) * RUN, (k + ph + 1) * RISE
            if k != miss and x0 + RUN > 0 and x0 < E: f.stroke([P(max(0, x0), y1 - .4), P(min(E, x0 + RUN), y1 - .4)], OAK[5], .6, s)
    def newel(q, h, w=3., lo=0.):
        a, b = G(q), G((q[0], q[1] - h)); f.limb([a, ((a[0] * 2 + b[0]) / 3, (a[1] * 2 + b[1]) / 3), ((a[0] + 2 * b[0]) / 3, (a[1] + 2 * b[1]) / 3), b], (w, w * .75, w * .95, w * .8), OAK, .06 + lo, n=24); f.orb(b[0], b[1] - 2.4, w * 1.05, w * 1.05, BRASS, .12)
    def landing(a, x0, x1, z0, z1, lo=0.):
        A = lambda x, y, z: G((a[0] + x + DX * z, a[1] + y + DY * z)); f.slab([A(x0, 0, z0), A(x1, 0, z0), A(x1, 0, z1), A(x0, 0, z1)], OAK, .84 + lo, .1, .15); f.slab([A(x0, 7, z0), A(x1, 7, z0), A(x1, 0, z0), A(x0, 0, z0)], OAK, .56 + lo, .1, .2); f.slab([A(x0, 7, z0), A(x0, 0, z0), A(x0, 0, z1), A(x0, 7, z1)], OAK, .36 + lo); f.stroke([A(x0 + 1, 1, z0), A(x1 - .5, 1, z0)], OAK[5], .5)
        return A
    a, b, c = p['p0'], p['p1'], p['p2']; mo = p['more']
    # the leg of the landing
    q = p['foot']; L = [G((b[0] + 5, b[1] + 5)), G(((b[0] + q[0]) / 2 + 2, (b[1] + 5 + q[1]) / 2)), G((q[0], q[1] - 3))]; f.limb(L, (3.4, 2.4, 3.6), OAK, -.06, n=30); f.orb(L[-1][0], L[-1][1], 4.8, 3., OAK, .02); f.orb(L[1][0], L[1][1], 3.6, 2., BRASS, .05)
    if mo > .05: d = p['p3']; flight(c, (c[0] + (d[0] - c[0]) * mo, c[1] + (d[1] - c[1]) * mo), 1, 2.1, p['ph'], -.06, False, n=5)
    flight(b, c, -1, 1.05, p['ph'], -.03, False)
    A = landing(b, -1, 13, 0, 2.05); f.slab([A(-1, 0, .22), A(9, 0, .22), A(9, 0, 1.78), A(-1, 0, 1.78)], RUG, .70, line=RUG[0]); newel((b[0] + 11, b[1]), 17)
    flight(a, b, 1, 0, p['ph'], 0., True, p['miss'])
    # the carpet that comes out of the first step, like a tongue
    ru = p['rug']
    if ru > .05:
        q = [(a[0] + 1 + DX * .22, a[1] + DY * .22), (a[0] + 1 + DX * .78, a[1] + DY * .78)]; w = p['rx']; e0, e1 = (q[0][0] - 17 * ru, min(.2, q[0][1] + 3 - w)), (q[1][0] - 17 * ru, min(-3.4, q[1][1] + 1.8 - w)); m0, m1 = ((q[0][0] + e0[0]) / 2, (q[0][1] + e0[1]) / 2 - 1.6 - w * .6), ((q[1][0] + e1[0]) / 2, (q[1][1] + e1[1]) / 2 - 1.6 - w * .6); m = f.form([G(z) + (1,) for z in (q[0],)] + [G(m0)] + [G(e0) + (1,), G(e1) + (1,)] + [G(m1)] + [G(q[1]) + (1,)], RUG, 3, .10)
        for k in range(6): u = k / 5.; x, y = e0[0] + (e1[0] - e0[0]) * u, e0[1] + (e1[1] - e0[1]) * u; f.stroke([G((x + .6, y)), G((x - 2.6, y + .8))], BRASS[2], .5, np.ones((H, W), bool), 8)
    # the threshold, and the door
    top = (c[0] + (p['p3'][0] - c[0]) * mo, c[1] + (p['p3'][1] - c[1]) * mo) if mo > .05 else c; zz = 1.05 + 1.05 * min(1, mo * 1.2); r = p['da']; o = (top[0] + DX * zz, top[1] + DY * zz); tr = about((0, 0), r); D = lambda x, y: G((o[0] + tr((x, y))[0], o[1] + tr((x, y))[1])); PP = lambda *L_: [D(*q) for q in L_]
    sl = lambda x0, x1, y0, y1, r_, v, gx=0., gy=0., line=None: f.slab(PP((x0, y0), (x1, y0), (x1, y1), (x0, y1)), r_, v, gx, gy, line)
    sl(-37, 3, .2, 6.6, OAK, .56, .1, .2); f.slab(PP((-37, .2), (3, .2), (3 + DX * .55, DY * .55), (-37 + DX * .55, DY * .55)), OAK, .86, .1); f.stroke(PP((-36, 1.2), (2, 1.2)), OAK[5], .5); f.form(PP((-34, 6.4), (2, 6.4), (3, 17), (-3, 13.4), (-13, 13), (-24, 9)), OAK, 4, -.12); f.stroke(PP((-29, 8.4), (-14, 11), (-2, 12)), OAK[3], .6)
    q = p['ajar']; an = q * 1.57; x0, x1, h = -33., -3., 39.; W_ = x1 - x0 - 6; fx = x1 - 3 - W_ * math.cos(an); lift = 3.4 * math.sin(an)
    sl(x0 - 1, x1 + 1, -h, -1, FRAME, .66, .2, .1); f.form(PP((x0 - 4, -h - .6), (x0 - 2, -h - 4), ((x0 + x1) / 2 - 4, -h - 5.4), ((x0 + x1) / 2, -h - 9.6), ((x0 + x1) / 2 + 4, -h - 5.4), (x1 + 2, -h - 4), (x1 + 4, -h - .6)), FRAME, 3, .10); f.orb(*D((x0 + x1) / 2, -h - 4.4), 1.9, 1.9, BRASS, .2)
    for x in (x0 + 1, x1 - 1.4): f.stroke(PP((x, -h + 2), (x, -2)), FRAME[1], .6)
    hole = poly(PP((x0 + 3, -h + 4), (x1 - 3, -h + 4), (x1 - 3, -1), (x0 + 3, -1))); f.flat(hole, DARK[0]); f.flat(hole & (X > D(x0 + 3 + (fx - x0 - 3) * .72, -20)[0]) & CHECK, DARK[1])
    # who is behind: an eye as big as the gap lets it be, and four fingers
    gap = fx - x0 - 3
    if gap > 3 and p['eye'] > .03:
        ex, ey = D(x0 + 3 + gap * .5, -h * .60); w = min(8., gap * .56); e = p['eye']; m = hole & (np.hypot((X - ex) / w, (Y - ey) / 7.) < 1); lid = np.abs(Y - ey - .6) < 6.6 * e; g = np.hypot((X - ex) / w, (Y - ey) / 7.); f.glow(np.where(m & lid, .60 - .35 * g ** 2 + .5 * (np.hypot(X - ex + 1.6, Y - ey + 2.4) < 1.6), 0), LAMP); lx, ly = p['look']; f.flat(m & lid & (np.hypot((X - ex - lx) / 1.5, (Y - ey - ly) / 3.4) < 1), DARK[0]); f.stroke([(ex - w, ey - 6.6 * e + 1.6), (ex, ey - 6.8 * e - .2), (ex + w, ey - 6.6 * e + 1.6)], DARK[2], .8, hole)
    # the leaf: four panels, a knob, a knocker and somebody's scratches
    K = lambda u, v: D(x1 - 3 + (fx - x1 + 3) * u, -h + 4 - lift * u + (h - 5 + 2 * lift * u) * v); lf = poly([K(0, 0), K(1, 0), K(1, 1), K(0, 1)]); f.part(lf, DOOR, .66 - .26 * q + .16 * (noise(X * .7, Y * .10, 7) - .5), line=DOOR[0]); f.slab([K(1, 0), K(1, 1), (K(1, 1)[0] - 1.6 * math.sin(an), K(1, 1)[1] - .4), (K(1, 0)[0] - 1.6 * math.sin(an), K(1, 0)[1] + .4)], DOOR, .92)
    for u0, u1, v0, v1 in ((.12, .46, .07, .40), (.56, .88, .07, .40), (.12, .46, .52, .93), (.56, .88, .52, .93)):
        f.slab([K(u0, v0), K(u1, v0), K(u1, v1), K(u0, v1)], DOOR, .36 - .1 * q); f.stroke([K(u0, v1), K(u1, v1), K(u1, v0)], DOOR[4 if q < .5 else 3], .5, lf); f.stroke([K(u0, v1), K(u0, v0), K(u1, v0)], DOOR[0], .5, lf)
    for v in (.12, .86): z = K(.03, v); f.flat((np.abs(X - z[0]) < 1.4) & (np.abs(Y - z[1]) < 2.4), BRASS[2])
    z = K(.90, .47); z = (z[0], z[1] + 30 * p['knob']); f.orb(z[0], min(GROUND - 2, z[1]), 2.3, 2.3, BRASS, .2)
    if .2 < q < 1.3 and gap > 3 and p['eye'] > .03:                 # fingers that hold it open
        for k in range(4): z = K(1, .56 + .055 * k); f.limb([(z[0] - 2.4, z[1]), (z[0] + 1, z[1] - .6), (z[0] + 3.4 - .5 * (k == 3), z[1] + .8)], (1.35, 1.3, 1.1), FRAME, .06, n=12, line=DARK[0])
    f.p = p; return f
def idle(i):
    t, b, l, l2, l3 = sway(i)                                      # one step up each half of the loop: they climb for ever
    q = {9: .50, 10: .26, 11: .05, 12: 0., 13: 0., 14: .10, 15: .40, 16: .62}.get(i, .68 + .03 * l3)
    return figure(ph=(t * 2) % 1, p1=(33 + .5 * l, -33 - .7 * b), p2=(-9 + 1.3 * l, -57 - 1.5 * b), da=.018 * l2, ajar=q, look=(-.8 + (1.6 if 16 < i < 21 else 0), .4 - .8 * (i in (16, 17))), rx=.8 * max(0, l3), eye={4: .5, 5: .1, 6: .6}.get(i, .85))
AT = steps(BASE, None, dict(p1=(37., -28.), p2=(0., -45.), da=.08, ajar=.5, eye=.6, ph=.1, rx=1.5), dict(p1=(42., -25.), p2=(16., -40.), da=.24, ajar=.34, eye=.5, ph=.2, foot=(46., 0.), rx=3), dict(p1=(41., -31.), p2=(29., -62.), da=.46, ajar=.16, eye=.8, ph=.3, foot=(48., 0.), rug=.8, rx=5), dict(p0=(-31., -4.), p1=(15., -47.), p2=(-28., -80.), da=-.40, ajar=.55, eye=1., look=(-2, 1), ph=.4, foot=(29., -8.), miss=3, rug=.7, rx=6, fly=((-44, -66, .8),)),
    dict(p0=(-37., -1.), p1=(1., -40.), p2=(-54., -38.), da=-1.02, ajar=1.45, eye=1.1, look=(-2, 2), ph=.5, foot=(13., -5.), miss=3, rx=2, fly=((-118, -22, 2.2),)), dict(p1=(4., -38.), p2=(-51., -33.), da=-1.12, ajar=1.2, ph=.55, foot=(15., 0.), eye=.8, fly=((-126, -30, 3.4),)), dict(p0=(-31., -1.), p1=(18., -40.), p2=(-27., -60.), da=-.36, ajar=.4, eye=.7, look=(-1, .4), ph=.65, foot=(24., -5.), fly=((-122, -8, 4.6),)), dict(p0=(-26., -1.), p1=(31., -31.), p2=(-10., -51.), da=.07, ajar=.55, ph=.8, foot=(39., 0.), miss=-1, rug=1., fly=()), dict(p0=(-24., -1.), p1=(33., -33.), p2=(-9., -58.), da=-.02, ajar=.66, eye=.85, look=(-.8, .4), ph=.92, rx=0.))
def tread(f, L):                                                   # the step that was missing: it is that one
    for x, y, r in L:
        g = about((CX + x, min(GROUND - 6, GROUND + y)), r); Q = lambda *q: [g((CX + x + a, min(GROUND - 6, GROUND + y) + b)) for a, b in q]; f.slab(Q((-9, -2), (7, -2), (9, 2), (-7, 2)), OAK, .86); f.slab(Q((-3.4, -2), (3, -2), (5, 2), (-1.4, 2)), RUG, .7, line=RUG[0]); f.slab(Q((-7, 2), (9, 2), (9, 5), (-7, 5)), OAK, .5)
def attack(i):
    f = idle(0) if i == 0 else figure(**AT[i])
    if i in (4, 5, 6, 7): tread(f, AT[i]['fly'])
    keep = ~f.solid
    if i == 5: f.glow(blast(CX - 108, GROUND - 24, 27, 1.1, 5) * keep, LAMP); dust(f, CX - 96, GROUND - 1, 9, 34, 1.1, 3)
    if i == 6: dust(f, CX - 96, GROUND - 2, 9, 42, .7, 3)
    f.air &= Y < GROUND + 1; f.lit &= Y < GROUND + 1; return f
CT = steps(BASE, None, dict(ajar=.4, eye=.5, p1=(34., -30.), p2=(-6., -50.), ph=.2), dict(ajar=.12, p1=(35., -27.), p2=(-3., -43.), ph=.5, rx=1), dict(ajar=0., p1=(33., -33.), p2=(-8., -57.), more=.42, p3=(22., -76.), ph=.9, da=-.05), dict(more=1., p2=(-10., -60.), p3=(26., -84.), ph=1.4, da=.10), dict(more=1., ajar=.35, p2=(-9., -57.), p3=(23., -79.), eye=.6, da=-.04, ph=1.9), dict(ajar=.72, eye=1.05, p3=(24., -81.), da=.02, ph=2.3, look=(-1.4, 2.4)), dict(ph=2.7, da=0., p3=(24., -80.)), dict(ph=3.1, eye=.8), dict(ajar=.3, eye=.5, more=.55, ph=3.5, da=.05), dict(ajar=.5, more=0., p2=(-7., -54.), ph=3.8, look=(-.8, .4), da=-.02), None)
def cast(i):
    if i in (0, 11): return idle(0)
    p = dict(CT[i]); p['ph'] %= 1; f = figure(**p)
    if 4 <= i <= 8:                                                # the light of the door comes down step by step
        k = i - 4; a, b, c, d = p['p0'], p['p1'], p['p2'], p['p3']; c = (c[0] + DX, c[1] + DY); path = [(a[0] - 4, a[1] - 8), (b[0] + 2, b[1] - 10), (c[0] - 6, c[1] - 10), (d[0] + DX, d[1] + DY - 9)]
        for n in range(16):
            q = 1 - (n / 16. + k * .05) % 1; j = min(2, int(q * 3)); z = q * 3 - j; x, y = path[j][0] + (path[j + 1][0] - path[j][0]) * z, path[j][1] + (path[j + 1][1] - path[j][1]) * z; h = 5 + 3 * ((n + k) % 3); f.glow(np.where((np.abs(X - CX - round(x)) < 1.) & (Y - GROUND < y + 2) & (Y - GROUND > y - h), 1 - .8 * (y + 2 - Y + GROUND) / (h + 2), 0) * (~f.solid), LAMP)
    if i in (3, 4): dust(f, CX + 12, GROUND - 74, 7, 26, .6, 3); f.air &= ~f.solid
    return f
HT = steps(BASE, dict(p1=(40., -31.), p2=(10., -58.), da=.42, ajar=1.25, eye=1.2, look=(1.6, -2), foot=(43., -3.), p0=(-20., -3.), ph=.2, rug=1.1, rx=5), dict(p0=(-17., -5.), p1=(46., -30.), p2=(22., -55.), da=.58, ajar=1.4, eye=1.25, look=(2, -2), foot=(49., -6.), ph=.35, rx=7), dict(p0=(-21., -1.), p1=(41., -28.), p2=(6., -47.), da=.16, ajar=.3, eye=.6, look=(0, 0), foot=(43., 0.), ph=.5, rx=0), dict(p0=(-23., -1.), p1=(35., -34.), p2=(-9., -59.), da=-.12, ajar=.12, eye=.4, foot=(40., 0.), ph=.65, rug=1.), dict(p0=(-24., -1.), p1=(33., -32.), p2=(-7., -56.), da=.04, ajar=.34, eye=.6, look=(-.8, .4), foot=(39., 0.), ph=.8), dict(p1=(33., -33.), p2=(-9., -57.), da=-.01, ajar=.6, eye=.8, ph=.92), None)
def hurt(i): return idle(0) if i == 6 else figure(**HT[i])
DT = steps(BASE, dict(HT[0]), dict(HT[1]), dict(p0=(-21., -1.), p1=(37., -33.), p2=(-4., -56.), da=.06, ajar=.8, eye=1.1, look=(0., 2.6), foot=(41., 0.), ph=.5, rx=0), dict(p1=(37., -27.), p2=(-3., -44.), da=-.08, ajar=.9, eye=1.15, rail=.9, foot=(47., 0.), ph=.5, miss=4), dict(p1=(38., -19.), p2=(-3., -31.), da=.10, look=(1.6, 2), rail=.6, foot=(53., 0.)), dict(p1=(39., -11.), p2=(-5., -19.), da=-.10, look=(-1.6, 2), rail=.25, foot=(56., -1.), rug=.8), dict(p1=(39., -6.5), p2=(-6., -9.5), da=.07, look=(0, .4), rail=0., foot=(56., -1.), eye=.9), dict(p1=(39., -5.), p2=(-7., -5.), da=-.04, ajar=.7, eye=.7, look=(-1, 0)), dict(p2=(-7., -3.4), da=0., ajar=.5, eye=.5), dict(ajar=.26, eye=.3), dict(ajar=.06, eye=.0), dict(ajar=0.), dict(knob=.6), dict(knob=1.))
SCRAP = ((-40, 2.1, 1.), (36, 1.7, -.6), (54, 1.2, 1.4), (-22, 2.4, -1.2), (12, 1.9, .7))
def death(i):
    p = DT[min(i, len(DT) - 1)]; f = figure(**p)
    if i >= 4: k = min(6, i - 3); tread(f, [(x * (.55 + .09 * k), min(-5, -34 - 13 * v * k * .5 + 5.2 * k * k), r * min(k, 4) * .8 if -34 - 13 * v * k * .5 + 5.2 * k * k < -5 else 0) for x, v, r in SCRAP[:2 + k // 2]])
    if 5 <= i <= 8: dust(f, CX + 6, GROUND - 1, 10, 46 + 3 * (i - 5), 1.1 - .22 * (i - 5), 6); f.air &= Y < GROUND + 1
    f.gone = {11: .10, 12: .27, 13: .47, 14: .68, 15: .90, 16: 9}.get(i, 0); return f
CLIPS = dict(idle=(idle, 24), attack=(attack, 10), cast=(cast, 12), hurt=(hurt, 7), death=(death, 17)); STRIKES = dict(attack=[5]); VOICE, LIGHT, BITS = 'clockmaker', LAMP, OAK
