"""Calcetín Perdido: a wool sock with three holes, and somebody looking out of each. It carries the poster of the other one held with a peg."""
import kit; CANVAS = (280, 172, 170, 150); kit.canvas(*CANVAS)
from kit import *
GREEN = ramp('0b2026', '15443e', '2a7452', '56a55a', 'a2d06c', 'dcf0a0'); CREAM = ramp('4a3550', '9a7a78', 'd6ba94', 'f6e6bc', 'fffdee'); ORANGE = ramp('3c0f22', '87282a', 'd2542c', 'f69044', 'ffcc84'); INSIDE = ramp('2a1440', '5c2f78', '9a5cae', 'd29ad0', 'f8dcec'); PEG = ramp('3a1d1c', '86502e', 'cc9450', 'f4d28c'); METAL = ramp('3a4058', 'a0a8bc', 'f4f6f4'); PAPER = ramp('6c5a66', 'c4b49c', 'f2e8c8', 'fffdf0'); HOLE = ramp('090512', '1c0e26'); EYE = ramp('6a3c08', 'd8941c', 'fce45c', 'fffde0'); STINK = ramp('2c3418', '5a6a24', '94a434', 'd0d468')
PALETTE = GREEN + CREAM + ORANGE + INSIDE + PEG + METAL + PAPER + HOLE + STINK
#  s: its spine, from the toe to the mouth of the leg; wd: how wide it is at each of those points; face: where on the leg its two holes are (0 toe, 1 mouth); eyes, toe: how open those two and the one of the toe are; look; jaw: how far the darn gives; inv: how much of it is inside out; un: how much has come undone; poster: how it swings; cuff: how open the mouth of the leg is
SPINE = ((-42., -9.), (-26., -11.), (-6., -12.4), (11., -14.5), (13., -32.), (5., -51.), (6., -69.), (15., -85.)); WIDE = (8.6, 10.4, 11.6, 13., 14., 16.4, 15.4, 12.8)
BASE = dict(s=SPINE, wd=WIDE, face=.745, eyes=.85, toe=.8, look=(-1.6, .2), brow=0., jaw=0., inv=0., un=0., poster=0., cuff=1., fold=1., heap=0., drop=0., loose=0., t=0.)
def figure(**kw):
    p = dict(BASE); p.update(kw); f = Fig(); s = [(CX + x, GROUND + y) for x, y in p['s']]; n = 150; T = np.linspace(0, 1, n); c = curve(s, T); d = np.gradient(c, axis=0); d /= np.maximum(.01, np.hypot(d[:, 0], d[:, 1]))[:, None]; run = np.concatenate([[0], np.cumsum(np.hypot(*np.diff(c, axis=0).T))]); LEN = run[-1]
    leg = np.clip((T - .52) / .1, 0, 1) * np.clip((.97 - T) / .1, 0, 1); w = np.interp(T, np.linspace(0, 1, 8), p['wd']) + 1.5 * p['fold'] * leg * np.sin(T * 62)            # the slack of an old elastic
    # for each point of the paper: the nearest point of the sock, so that the wool goes with it
    q = box(c[:, 0].min() - 22, c[:, 1].min() - 22, c[:, 0].max() + 22, GROUND + 2); x, y = X[q], Y[q]; D = np.full(x.shape, 9e9); K = np.zeros(x.shape, int)
    for j in range(n): e = ((x - c[j, 0]) ** 2 + (y - c[j, 1]) ** 2) / w[j] ** 2; h = e < D; D[h] = e[h]; K[h] = j
    al, ac, ma, tt = np.zeros((H, W)), np.zeros((H, W)), np.zeros((H, W), bool), np.zeros((H, W)); al[q] = run[K] + ((x - c[K, 0]) * d[K, 0] + (y - c[K, 1]) * d[K, 1]) * .5; ac[q] = -(x - c[K, 0]) * d[K, 1] + (y - c[K, 1]) * d[K, 0]; ma[q] = D < 1; tt[q] = T[K]; ma &= Y < GROUND + .6; ma &= ~((X - c[-1][0]) * d[-1][0] + (Y - c[-1][1]) * d[-1][1] > 0); left = 1 - p['un']; ma &= tt <= left + .012 * np.sin(ac * 1.7)
    at = lambda t, a=0.: (lambda z, g, v: (z[0] - g[1] * a * v, z[1] + g[0] * a * v))(c[min(n - 1, int(t * (n - 1)))], d[min(n - 1, int(t * (n - 1)))], w[min(n - 1, int(t * (n - 1)))])
    # the poster: the same sock, but the other one
    dz = p['drop']; o_ = at(.985, 1.02); sw = p['poster']; px, py = o_[0] + 3.5 + 16 * dz, o_[1] + 1 + (GROUND - 11 - o_[1]) * min(1, dz * dz); J = about((px, py), sw); Q = lambda *L: [J((px + a_ * 1.12, py + 3 + b_ * 1.08)) for a_, b_ in L]
    if left > 0:
        f.form(Q((-7, -3), (9.6, -1.4), (10, 10), (11.6, 23.4), (3, 24.8), (-6, 22.6), (-7.6, 10)), PAPER, 3, .10, soft=False); f.stroke(Q((10.6, 22), (7.4, 21), (8, 24)), PAPER[1], .6)
        f.form(Q((-1, 2.6), (5, 3), (4.8, 10), (3.8, 13.6), (-3, 14.4), (-4.6, 12), (-1.4, 9.6)), GREEN, 2, .14, line=PAPER[1]); [f.stroke(Q((-.8, v), (4.6, v + .2)), CREAM[3], .6) for v in (6, 9)]; f.flat(np.hypot(X - Q((2, 13))[0][0], Y - Q((2, 13))[0][1]) < 1.4, ORANGE[2]); f.stroke(Q((-5, 17.6), (-1, 17), (3, 18), (8, 17.2)), ORANGE[1], .7); f.stroke(Q((-4, 20.4), (0, 20), (4, 20.8)), ORANGE[1], .55)
    # the heap of wool that it is turning into
    def yarn(L, r, k=1.): f.limb(L, (1.3 * k, 1.3 * k), r, .12, n=max(12, 9 * len(L)), line=r[0])
    if p['heap'] > .03:
        z = p['heap']; hx_ = c[0][0] * .25 + s[3][0] * .75
        for j in range(int(5 + 15 * z)):
            a = j * 2.4; rx, h = (10 + 25 * z) * (1 - .035 * j), 1.6 + 1.15 * j * z; u = hx_ + 5 * math.sin(j * 1.9); yarn([(u - rx * .7, GROUND - h + 1), (u - rx * .25, GROUND - h - 3.4 - 1.4 * math.sin(a)), (u + rx * .3, GROUND - h - 2.6 + 1.6 * math.sin(a)), (u + rx * .75, GROUND - h + .6)], (GREEN, CREAM, GREEN, ORANGE)[j % 4] if p['inv'] < .5 else INSIDE)
    z, g = c[-1], d[-1]; a = math.atan2(g[1], g[0]); o = p['cuff']; U, V = (X - z[0]) * math.cos(a) + (Y - z[1]) * math.sin(a), -(X - z[0]) * math.sin(a) + (Y - z[1]) * math.cos(a); rim = np.hypot(U / (4.6 * o + 1.4), V / (w[-1] + .4)) < 1
    if left > .9:                                                  # the mouth of the leg, dark all the way down
        f.part(rim, CREAM if p['inv'] < .1 else INSIDE, .46 - .17 * ((V + 40) % 4 < 1.5)); f.flat(np.hypot((U + .8) / (3. * o + .5), V / (w[-1] - 1.9)) < 1, HOLE[0]); ma &= ~(rim & (np.hypot((U + .8) / (3. * o + .5), V / (w[-1] - 1.9)) < 1))
    if left > .05:
        L = relief(ma, 11); knit = -.10 * (((al + np.abs(ac % 4 - 2)) % 4) < 1); L = L + knit + .03 - .16 * leg.max() * p['fold'] * np.clip(np.interp(tt, T, leg), 0, 1) * (np.sin(tt * 62 - .9) < -.35); back = LEN - al
        hl = np.interp(3 / 7., T, run); heel = (np.abs(al - hl) < 3.5 + .85 * np.clip(ac + 9, 0, 40)) & (ac > -7)
        inv = tt > 1 - p['inv'] * 1.02; f.solid |= ma
        for k, (z, r, r2) in enumerate(((ma & ~inv, GREEN, CREAM), (ma & inv, INSIDE, INSIDE))):
            if not z.any(): continue
            st = (al - 15) % 13.4 < 5.2; f.part(z & ~st, r, L if k == 0 else L - .10); f.ink(z & st, r2, L - (.04 if k == 0 else -.14)); g = z & (heel | (al < 13)); f.ink(g, ORANGE if k == 0 else INSIDE, L - .02 + .16 * k * ((al + ac) % 5 < 1.4)); e = z & (back < 14); rib = -.17 * ((ac + 40) % 4 < 1.5); f.ink(e, CREAM if k == 0 else INSIDE, L + rib + (.02 if k == 0 else .1)); f.ink(z & (back > 14) & (back < 17), ORANGE if k == 0 else INSIDE, L - .1)
        ed = grow(heel & ma) & ma & ~heel; f.flat(ed & ~inv, GREEN[1]); f.flat(grow((al < 13) & ma) & ma & ~(al < 13) & ~inv, GREEN[1]); f.flat(grow(back < 17) & ma & (back >= 17) & ~inv, GREEN[1])
        if .03 < p['inv'] < .98:                                   # the roll where the inside becomes the outside
            t0 = 1 - p['inv']; f.limb([at(t0, -1.12), at(max(0, t0 - .012), 0), at(t0, 1.12)], (3.6, 4.4, 3.6), INSIDE, .10, lambda q_, d_: -.16 * ((q_ * 40) % 4 < 1.4), n=26)
    # its darn: a badly sewn cut that opens when it talks. It has not talked for years
    if left > .62:
        j, fc = p['jaw'], p['face']; A, B, C_ = at(fc - .125, -.82), at(fc - .165, -.16), at(fc - .115, .66); g = ring([A, (B[0] - 1, B[1] - .8 - 1.2 * j), C_, (B[0] - .5, B[1] + 1.2 + 8. * j)], 9) & ma; f.flat(g, HOLE[0]); f.stroke([A, B, C_], HOLE[0], 1.1, ma) if j < .2 else None
        for k in range(5):
            q0 = curve([A, (B[0] - 1, B[1] - .8 - 1.2 * j), C_], (k + .7) / 5.4); q1 = curve([A, (B[0] - .5, B[1] + 1.2 + 8. * j), C_], (k + .5 + .3 * (k % 2)) / 5.4); f.stroke([(q0[0] - .3, q0[1] - 2.8), (q1[0] + .3, q1[1] + 3.)], HOLE[0], .85, ma | g); f.stroke([(q0[0] + .7, q0[1] - 2.6), (q1[0] + 1.3, q1[1] + 2.6)], CREAM[4], .4, ma | g) if j < .2 else None
    # its three holes, frayed, and who is in there
    def hole(q, rx, ry, o_, slant, look, r=EYE, fr=9, seed=0):
        an = np.arctan2(Y - q[1], X - q[0]); e = np.hypot((X - q[0]) / rx, (Y - q[1]) / ry) / (1 + .10 * np.sin(an * 5 + seed)); f.flat((e < 1.2) & ma, CREAM[1] if p['inv'] < .5 else INSIDE[1]); h = (e < 1) & ma; f.flat(h, HOLE[0])
        for k in range(fr):
            u = tau * k / fr + seed; l = 1.32 + .22 * ((k * 5 + seed) % 3); f.stroke([(q[0] + math.cos(u) * rx * .92, q[1] + math.sin(u) * ry * .92), (q[0] + math.cos(u + .12) * rx * l, q[1] + math.sin(u + .12) * ry * l)], (CREAM[3] if p['inv'] < .5 else INSIDE[4]) if k % 2 else GREEN[1], .5)
        y = (Y - q[1]) / ry; lid = (y > -1.02 + 1.8 * (1 - min(1, o_)) + slant * (X - q[0]) / rx) & (y < 1.02 - .5 * (1 - min(1, o_)))
        if o_ > .05: g = np.hypot((X - q[0]) / (rx - 1.5), (Y - q[1]) / (ry - 1.4)); f.glow(np.where(h & lid & (g < .96), np.where(np.hypot(X - q[0] + rx * .35, Y - q[1] + ry * .4) < rx * .38, 1., .40 - .22 * g ** 3), 0), r); f.flat(h & lid & (np.hypot((X - q[0] - look[0]) / 1.5, (Y - q[1] - look[1]) / 2.3) < 1), HOLE[0]); f.flat(h & lid & (np.abs(X - q[0] - look[0] + 1.4) < .6) & (np.abs(Y - q[1] - look[1] + 1.6) < .6), EYE[3])
    if left > p['face'] + .06: b = p['brow']; hole(at(p['face'], -.52), 6.4, 6.8, p['eyes'], .55 * b, p['look'], seed=1); hole(at(p['face'] + .035, .34), 5.2, 5.4, p['eyes'] * .94, -.55 * b, p['look'], seed=4, fr=7)
    if left > .1: hole(at(.035, .10 if s[0][1] > GROUND - 20 else -.1), 3.9, 3.7, p['toe'], 0, (p['look'][0] * .5 - .4, p['look'][1] * .5), seed=2, fr=7)
    # the peg that holds it
    if left > 0:
        J2 = about((px, py), sw * .4 + .22); R = lambda *L: [J2((px + a_, py + b_)) for a_, b_ in L]
        f.slab(R((1.4, -10), (4.6, -9.4), (3.2, 4), (.6, 4)), PEG, .42, .2); f.slab(R((-4.4, -9.6), (-1.2, -10.4), (.8, 4.4), (-1.8, 4.4)), PEG, .82, .3, .2); f.stroke(R((-3.2, -9), (-.8, 3)), PEG[3], .5); f.stroke(R((-4.2, -3.4), (0, -4.2), (4.4, -3.2)), METAL[1], 1.); f.stroke(R((-4, -1.4), (0, -1.8), (4, -1.2)), METAL[2], .5)
    f.p = p; return f
def off(L, dx=0., dy=0.): return tuple((x + dx, y + dy) for x, y in L)
def fumes(f, L, k=1.): f.smoke([(CX + x, GROUND + y, r * k, 1.) for x, y, r in L], STINK, seed=6)
def idle(i):
    t, b, l, l2, l3 = sway(i); tap = {7: .5, 8: 1., 9: .1, 11: .6, 12: 1., 13: .1, 15: .6, 16: 1., 17: .2}.get(i, 0); s = SPINE      # it taps its foot: it has been waiting for years
    s = ((s[0][0] + .6 * tap, s[0][1] - 6.5 * tap), (s[1][0], s[1][1] - 3.6 * tap), (s[2][0], s[2][1] - .8 * tap), s[3], (s[4][0] + .3 * l, s[4][1] - .5 * b), (s[5][0] + 1. * l, s[5][1] - 1.1 * b), (s[6][0] + 1.7 * l2, s[6][1] - 1.6 * b), (s[7][0] + 2.6 * l3, s[7][1] - 1.9 * b))
    f = figure(s=s, wd=tuple(w + .5 * b * (k > 3) for k, w in enumerate(WIDE)), eyes={3: .4, 4: .06, 5: .5}.get(i, .85 + .1 * b), toe={13: .5, 14: .08, 15: .6}.get(i, .8), look=(1.7 if 18 <= i <= 22 else -1.6, .2), poster=.10 * l3, cuff=1 + .10 * l2, brow=.35, t=t)
    for q in ((t * 1. + .1) % 1, (t + .6) % 1): x, y = 15 + 5 * math.sin(q * 7), -90 - 26 * q; z = math.sin(math.pi * q) ** .7; fumes(f, [(x, y, 4.6 * z), (x + 3.6, y + 3.6, 3.8 * z), (x + 2, y + 8, 2.6 * z)])
    return f
AT = steps(BASE, None, dict(s=((-42., -9.), (-26., -11.), (-5., -12.4), (13., -14.), (17., -28.), (11., -44.), (14., -60.), (24., -74.)), brow=.7, eyes=.7, poster=.2, fold=1.6), dict(s=((-37., -17.), (-23., -15.), (-4., -13.), (14., -14.), (24., -27.), (23., -45.), (30., -60.), (43., -71.)), brow=1., eyes=.8, poster=.4, look=(-2., .4)), dict(s=((-24., -40.), (-16., -27.), (-3., -15.5), (15., -13.), (29., -23.), (33., -41.), (42., -55.), (57., -63.)), brow=1.2, eyes=.9, poster=.7, fold=2., cuff=.7),
    dict(s=((-60., -84.), (-60., -68.), (-57., -51.), (-46., -38.), (-26., -40.), (-6., -47.), (11., -55.), (28., -68.)), brow=1.2, eyes=1., poster=-.9, jaw=.5, fold=.3, cuff=1.3, toe=1.), dict(s=((-104., -66.), (-107., -51.), (-107., -34.), (-96., -21.), (-75., -23.), (-54., -31.), (-36., -41.), (-20., -55.)), brow=1.5, eyes=.8, poster=-1.3, jaw=.9, fold=.5, toe=1.1), dict(s=((-96., -60.), (-101., -46.), (-103., -30.), (-93., -18.), (-74., -21.), (-55., -32.), (-40., -45.), (-28., -61.)), brow=1.2, poster=.5, jaw=.4, fold=1.8, eyes=.75),
    dict(s=((-88., -26.), (-73., -31.), (-55., -34.), (-38., -34.), (-31., -51.), (-35., -69.), (-31., -85.), (-20., -99.)), brow=.5, eyes=.85, poster=.9, jaw=.1, fold=.6, toe=.8), dict(s=off(((-42., -9.), (-26., -11.), (-6., -12.4), (12., -14.), (17., -28.), (9., -44.), (9., -60.), (17., -74.)), -18), brow=.3, eyes=.6, poster=-.5, jaw=0., fold=2.), dict(s=off(SPINE, -4, 0), poster=.2, fold=1., eyes=.85, brow=.35))
def attack(i):
    f = idle(0) if i == 0 else figure(**AT[i])
    if i == 5: f.glow(blast(CX - 115, GROUND - 24, 21, 1.1, 5) * (~f.solid), FIRE); fumes(f, [(-114 + 25 * math.cos(k * .7) + 3 * (k % 2), -24 + 20 * math.sin(k * .7), 7.5 - 1.4 * (k % 3)) for k in range(9)]); sparks(f, [(CX - 112 + math.cos(k * .8 + .4) * (24 + 5 * (k % 3)), GROUND - 26 + math.sin(k * .8 + .4) * (20 + 4 * (k % 2)), 1.2) for k in range(8)], FIRE)
    if i == 6: fumes(f, [(-116 + 9 * k - 3 * (k % 2), -52 - 5 * math.sin(k * 1.9) - 3 * k, 7 - .7 * k) for k in range(4)] + [(-122 - 3 * (k % 2), -12 - 9 * k, 6.4 - 1. * k) for k in range(3)])
    if i == 8: dust(f, CX - 18, GROUND - 1, 6, 30, .7, 2)
    f.air &= Y < GROUND + 1; f.lit &= Y < GROUND + 1; return f
CT = steps(BASE, None, dict(s=((-42., -9.), (-26., -11.), (-6., -12.4), (11., -14.), (15., -28.), (7., -45.), (8., -61.), (17., -75.)), cuff=1.4, eyes=.5, fold=1.8), dict(s=((-42., -9.), (-26., -11.), (-6., -12.4), (11., -14.5), (14., -34.), (5., -56.), (4., -77.), (9., -96.)), cuff=1.7, inv=.16, eyes=1., fold=.3, look=(1.4, -1.4), poster=-.4), dict(inv=.48, eyes=.3, poster=.6, s=((-42., -9.), (-26., -11.), (-6., -12.4), (11., -14.), (15., -29.), (8., -47.), (9., -64.), (18., -79.)), fold=1.), dict(inv=1., eyes=1.15, toe=1.2, poster=-.6, s=((-46., -13.), (-28., -13.), (-6., -13.), (12., -15.), (14., -36.), (3., -58.), (1., -79.), (6., -98.)), wd=tuple(w + 2. for w in WIDE), brow=.9, look=(-1.6, .2), jaw=.7, fold=.2, cuff=1.2),
    dict(s=((-44., -9.), (-27., -11.), (-6., -12.4), (12., -14.5), (14., -33.), (4., -53.), (3., -72.), (9., -89.)), wd=tuple(w + 1.2 for w in WIDE), eyes=.8, toe=.8, poster=.3, jaw=.4, fold=1.), dict(poster=-.15, eyes=.7, jaw=.2), dict(poster=.1, eyes=.85, jaw=.35), dict(s=((-42., -9.), (-26., -11.), (-6., -12.4), (11., -14.), (15., -28.), (8., -45.), (10., -61.), (20., -75.)), wd=WIDE, eyes=.4, jaw=0., fold=1.8, cuff=1.5), dict(inv=.5, s=((-42., -9.), (-26., -11.), (-6., -12.4), (11., -14.5), (13., -33.), (4., -53.), (4., -72.), (11., -89.)), fold=.5, eyes=.4, poster=.5, brow=.5), dict(inv=0., s=((-42., -9.), (-26., -11.), (-6., -12.4), (11., -14.5), (14., -31.), (7., -49.), (8., -66.), (17., -81.)), fold=1.3, eyes=.7, poster=-.2, cuff=1., brow=.35), None)
def cast(i):
    if i in (0, 11): return idle(0)
    f = figure(**CT[i]); keep = ~f.solid
    if i == 4: f.glow(blast(CX - 2, GROUND - 48, 66, .8, 3, .95) * keep, EYE)
    if 4 <= i <= 8:                                                # what had been inside comes out: fluff, a button, small change
        k = i - 4
        for n in range(11): a = n * 2.4 + .5; r = 30 + 13 * k + 6 * (n % 3); x, y = CX + math.cos(a) * r * .95, GROUND - 48 + math.sin(a) * r * .62 + 1.6 * k * k; z = 2.6 - .35 * k + .5 * (n % 3); f.glow(np.clip(1.1 - np.hypot(X - x, Y - y) / z, 0, 1) * keep, INSIDE if n % 3 else EYE)
    f.lit &= Y < GROUND + 1; return f
HT = steps(BASE, dict(s=((-30., -22.), (-17., -17.), (0., -13.4), (18., -14.5), (24., -32.), (24., -52.), (33., -69.), (48., -80.)), eyes=1.2, toe=1.2, brow=-.9, jaw=1., poster=-1.1, fold=.2, cuff=1.3, look=(-.4, -.6)), dict(s=((-22., -30.), (-10., -22.), (5., -15.5), (23., -15.), (31., -33.), (34., -53.), (46., -68.), (62., -76.)), eyes=1.25, jaw=1.2, poster=-1.5, look=(0., -.8)), dict(s=((-30., -10.), (-14., -11.), (6., -12.4), (23., -14.), (28., -29.), (23., -46.), (28., -62.), (40., -73.)), eyes=.6, toe=.4, jaw=.4, poster=.7, fold=1.8, brow=-.4), dict(s=((-36., -9.), (-20., -11.), (0., -12.4), (17., -14.), (20., -29.), (11., -46.), (11., -63.), (19., -78.)), eyes=.9, toe=.8, jaw=0., brow=.8, poster=-.4, fold=1.4, look=(-1.8, .2)), dict(s=off(SPINE, 3), poster=.25, brow=.7, fold=1.), dict(s=off(SPINE, 1), poster=-.08, brow=.5, eyes=.85), None)
def hurt(i): return idle(0) if i == 6 else figure(**HT[i])
DT = steps(BASE, dict(HT[0]), dict(HT[1]), dict(s=((-32., -9.), (-16., -11.), (4., -12.4), (21., -14.5), (24., -32.), (17., -51.), (18., -69.), (27., -85.)), eyes=1.1, toe=.9, jaw=.3, brow=-.8, poster=.5, un=.035, heap=.08, look=(1.6, -1.6)), dict(un=.13, heap=.16, eyes=1.15, poster=-.3, look=(1.8, 1.), s=((-32., -9.), (-16., -11.), (4., -12.4), (21., -14.5), (24., -32.), (16., -51.), (15., -69.), (22., -85.)), drop=.35), dict(un=.235, heap=.3, eyes=1.2, look=(1.4, 2.4), jaw=.5, brow=-1.1, drop=.7, poster=-.7), dict(un=.36, heap=.45, drop=1., poster=.12, toe=1.1, s=((-32., -9.), (-16., -11.), (4., -12.4), (21., -14.5), (25., -31.), (19., -48.), (20., -64.), (28., -78.))), dict(un=.47, heap=.6, poster=.16, toe=1.15), dict(un=.6, heap=.75, toe=1.), dict(un=.73, heap=.88, toe=.7), dict(un=.84, heap=.97, toe=.4), dict(un=.90, heap=1., toe=.12), dict(toe=.05))
def death(i):
    p = DT[min(i, len(DT) - 1)]; f = figure(**p)
    if 2 <= i <= 9:                                                # the end of the yarn, that somebody is pulling
        s = [(CX + x, GROUND + y) for x, y in p['s']]; z = curve(s, max(.02, 1 - p['un'])); w = 3.5 * math.sin(i * 2.1); f.limb([(z[0] + 11 * (-1) ** i, z[1] + 1), (z[0] + 15 + w, z[1] - 9), (z[0] + 24 - w, (z[1] + GROUND) / 2 - 8), (z[0] + 19 + w, GROUND - 7), (s[3][0] + 10, GROUND - 3)], (1.2, 1.2), GREEN if i % 3 else CREAM, .14, n=46)
    f.gone = {11: .10, 12: .27, 13: .47, 14: .68, 15: .90, 16: 9}.get(i, 0); return f
CLIPS = dict(idle=(idle, 24), attack=(attack, 10), cast=(cast, 12), hurt=(hurt, 7), death=(death, 17)); STRIKES = dict(attack=[5]); VOICE, LIGHT, BITS = 'worm', EYE, GREEN
