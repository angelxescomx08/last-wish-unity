"""Agujero Negro de Bolsillo: that is where the other sock went. He came in a pair of jeans, and the jeans are inside too."""
import kit; CANVAS = (270, 158, 164, 136); kit.canvas(*CANVAS)
from kit import *
VOID = ramp('04030a', '0b0818', '171030', '2c1f56', '4c3a8c'); JEAN = ramp('0f1734', '1d3266', '2f5698', '5484c4', '8fb8e4'); THREAD = ramp('8a4414', 'e89030', 'ffd27a'); DISC = ramp('4a0f2c', 'a0222c', 'e4502a', 'ff9a3c', 'ffd884', 'fff8e0'); THING = ramp('2c2038', '8c8298', 'e0d8d4', 'fffcf0'); RED = ramp('5a1230', 'c83048', 'ff7a70'); BRASS = ramp('5a3010', 'c07a20', 'f4c040', 'fff0a0'); WHITE = ramp('3a1c7c', '7c50d8', 'c0a0ff', 'f0e8ff', 'ffffff')
PALETTE = VOID + JEAN + THREAD + DISC + THING + RED + BRASS
#  pk: tip of the pocket and how it is turned; psq: its height. h, R: the middle of the hole and its size; hs: how it stretches (wide / tall), ha: which way. dc: middle of the disc from the hole, dr: its two radii, th: its tilt. orb: how far what it stole goes round, or_: how near
BASE = dict(pk=(0., 0., 0.), psq=1., empty=0., h=(-1., -61.), R=21., hs=1., ha=0., dc=(0., 9.), dr=(46., 14.), th=-.14, spin=0., heat=1., orb=0., or_=1., eyes=.9, look=(-1., .2), brow=.5, jaw=.12, smile=1., pile=0., bulge=-1., strain=0.)
def figure(**kw):
    p = dict(BASE); p.update(kw); f = Fig(); tx, ty, tr = p['pk']; c, s = math.cos(tr), math.sin(tr); K = lambda *L: [(CX + tx + q[0] * c - q[1] * p['psq'] * s, min(GROUND + .5, GROUND + ty + q[0] * s + q[1] * p['psq'] * c)) + tuple(q[2:]) for q in L]
    hx_, hy_, R = CX + p['h'][0], GROUND + p['h'][1], p['R']; th = p['th']; ct, st = math.cos(th), math.sin(th); rx, ry = (max(.5, v) for v in p['dr']); dx, dy = hx_ + p['dc'][0], hy_ + p['dc'][1]; U, V = ((X - dx) * ct + (Y - dy) * st) / rx, (-(X - dx) * st + (Y - dy) * ct) / ry; rr = np.hypot(U, V); an = np.arctan2(V, U)
    def thing(k, x, y, a, z=1.):                                   # what it has swallowed until today
        ca, sa = math.cos(a) * z, math.sin(a) * z; T = lambda *L: [(x + q[0] * ca - q[1] * sa, min(GROUND + .5, y + q[0] * sa + q[1] * ca)) + tuple(q[2:]) for q in L]
        if k == 0: f.slab(T((-4.6, -6.4), (4.6, -6.4), (4.6, 6.4), (-4.6, 6.4)), THING, .92, .1, .1); f.slab(T((-2.8, -4.4), (2.8, -4.4), (2.8, 4.4), (-2.8, 4.4)), RED, .55, line=RED[1]); f.flat(poly(T((0, -2.6), (1.8, 0), (0, 2.6), (-1.8, 0))), THING[3])
        elif k == 1:
            m = f.form(T((-3.4, -8), (2.6, -8), (2.6, -1), (7.6, 2.4), (7, 6.6), (1, 6.6), (-3.6, 2.6)), THING, 3, .22); u = ((X - x) * -sa + (Y - y) * ca) / max(.1, z * z); f.flat(m & (np.abs((u + 8.6) % 4.4 - 1) < 1.1) & (u < 3.4), RED[1]); e = T((5.6, 4.6))[0]; f.flat(m & (np.hypot(X - e[0], Y - e[1]) < 2.6 * z), RED[1])
        elif k == 2: f.limb(T((-1, 0), (9, 0)), (1.3, 1.2), BRASS, .15, n=16); e = T((-4, 0))[0]; q = np.hypot(X - e[0], Y - e[1]); f.part((q < 4.2 * z) & (q > 1.7 * z), BRASS, .75); f.slab(T((6, 0), (6, 4), (8, 4), (8, 0)), BRASS, .7)
        else: f.form(T((-5, 1), (-3, 5), (4, 5), (8, -1, 1), (3, 0), (1, -1), (0, -5), (-4, -6), (-6, -3)), BRASS, 3, .24); f.slab(T((-5.4, -3.6), (-9.4, -2), (-5.4, -1)), RED, .7); e = T((-3, -3.4))[0]; f.flat((np.abs(X - e[0]) < .7) & (np.abs(Y - e[1]) < .7), VOID[0])
    def disc(front):
        if rx < 6: return
        inn = .57 + .02 * np.sin(an * 3 + p['spin'] * tau); g = (rr < 1.) & (rr > inn) & ((V > 0) if front else (V <= 0)); q = (rr - inn) / (1 - inn); st_ = noise(rr * 13, np.cos(an - p['spin'] * tau) * 2.4 + 40, 5) * .5 + .5 * noise(rr * 13 + 7, np.sin(an - p['spin'] * tau) * 2.4 + 60, 6); v = (.98 - .62 * q - .16 * np.cos(an) + .34 * (st_ - .5)) * p['heat'] - (.05 if front else .16)
        v -= .30 * (np.abs(q - .56) < .07) + .16 * (q > .9); old = f.rgb.copy(); lit = f.lit.copy(); f.part(g, DISC, np.clip(v, .02, .99), .5); seam = grow(g) & ~g & (rr < 1) & (rr > inn) & front; f.rgb[seam] = old[seam]; f.lit[seam] = lit[seam]; hot = g & (q < .34) & (st_ > .30); f.glow(np.where(hot, np.clip(v, 0, 1), 0), DISC) if p['heat'] > .5 else None
    def turning(front):
        for k in range(4):
            a = tau * (p['orb'] + k / 4 + .03 * (k % 2)); z = math.sin(a)
            if (z > 0) != front or p['or_'] < .3: continue
            q = p['or_'] * (1.02 + .05 * (k % 2)); u, v = math.cos(a) * rx * q, z * ry * q; thing(k, dx + u * ct - v * st, dy + u * st + v * ct, a * 1. + k, (1.02 + .16 * z) * min(1, p['or_'] ** .5))
    # what light has to go round him
    if p['heat'] > .4 and R > 4: d = np.hypot((X - hx_), (Y - hy_)); f.glow(np.where((d > R) & (d < R + 5.4) & (Y < hy_ + R * .5), np.clip(1.0 - (d - R - 1) / 6., 0, 1) * (.57 + .13 * np.sin(np.arctan2(Y - hy_, X - hx_) * 7 - p['spin'] * tau)) * min(1, p['heat']), 0), DISC)
    # inside of the pocket, and the threads it was torn off with
    em = p['empty']; f.form(K((-23, -44), (-15, -50 + 3 * em), (0, -51 + 4 * em), (15, -49 + 3 * em), (23, -45), (12, -40), (-12, -40)), JEAN, 3, -.34)
    for x, y, a in ((-22, -45, -2.2), (-12, -49, -1.8), (12, -48, -1.3), (22, -46, -.9)): q = K((x, y + 1), (x + 5 * math.cos(a), y + 5 * math.sin(a)), (x + 8 * math.cos(a + .5), y + 8 * math.sin(a + .5))); f.limb(q, (.9, .8, .5), JEAN, .3, n=12)
    disc(False) if R > 0 else None; turning(False)
    # the hole
    if R > .8:
        root = K((0, -42))[0]; far = math.hypot(hx_ - root[0], hy_ - root[1])
        if far > 30:                                                # it pours out of the pocket after what it wants
            mx, my = (hx_ + root[0]) / 2, (hy_ + root[1]) / 2 - 9; P_ = [(root[0], root[1] + 6), (root[0] - 2, root[1] - 9), (mx, my), (hx_ + R * .5, hy_)]; m, v, at, _ = tube(P_, (15, 11, 8.5, R * .62), 60); f.part(m, VOID, v * .8 - .05); w = (at * 7 + p['spin'] * 3) % 1; f.glow(np.where(m & (w < .16) & (v > .18), .30 + .5 * v, 0), DISC)
            if p['bulge'] >= 0: b = curve(P_, 1 - p['bulge']); f.orb(b[0], b[1], 13.5, 12.5, VOID, .02)
        ca, sa = math.cos(p['ha']), math.sin(p['ha']); a, b = ((X - hx_) * ca + (Y - hy_) * sa) / (R * p['hs']), (-(X - hx_) * sa + (Y - hy_) * ca) * p['hs'] / R; d = np.hypot(a, b); m = d < 1; f.part(m, VOID, np.clip(.10 + .55 * (d ** 5) * (.35 + .65 * np.clip(-(a * LX + b * LY) * -1, 0, 1)) + .10 * (noise(X * .2 + 3, Y * .2, 6) - .5), 0, .99), .6, line=VOID[0])
        k = R / 21.; j = p['jaw']; lx, ly = p['look']; E = lambda x, y: (hx_ + (x * p['hs'] * ca - y / p['hs'] * sa) * k, hy_ + (x * p['hs'] * sa + y / p['hs'] * ca) * k)
        # mouth: a slit when he behaves, all of him when he does not
        mw, mh = 13.5 + 2.4 * j, 1.4 + 11.6 * j; mx, my = E(-2.4 - 1.4 * j, 5.4 + 4 * j); u, w = ((X - mx) * ca + (Y - my) * sa) / (mw * k * p['hs']), (-(X - mx) * sa + (Y - my) * ca) / (mh * k / p['hs']); cv = (1 - u * u) * (4.4 * p['smile'] * (1 - .6 * min(1, j))) * k / (mh * k); g = (u ** 2 + (w - cv) ** 2 < 1) & m
        ea = np.arctan2(w - cv, u); ed = np.hypot(u, w - cv); f.flat(g, VOID[0])
        if j < .18: tooth = np.abs((u * 3.5) % 1 - .5) < .37; f.glow(np.where(g & tooth & (np.abs(u) < .93), .97 - .5 * np.abs(u) ** 3, 0), WHITE)
        else: f.glow(np.where(g & (np.sin(ea * 2 + ed * 7 - p['spin'] * tau * 2) > .1), np.clip(.30 + .62 * ed ** 1.5, 0, 1), 0), DISC)
        if j > .3:
            for n in range(7): u0 = -.84 + .28 * n; q = (mx + u0 * mw * k * p['hs'], my + ((1 - u0 * u0) * 4.4 * p['smile'] * (1 - .6 * min(1, j)) - math.sqrt(1 - u0 * u0) * mh) * k - 1); L_ = (4.4 + 1.8 * (n % 2) + j) * k; f.glow(np.where(poly([(q[0] - 2.1 * k, q[1]), (q[0] + 2.1 * k, q[1]), (q[0] - u0 * 1.6, q[1] + L_)]) & g, .97, 0), WHITE)
        for ex, w_, sl in ((-9.6, 5., .6), (4.8, 6., -.5)):
            q = E(ex, -4.6 - 5.4 * j); o = p['eyes']; e = (((X - q[0]) / (w_ * k)) ** 2 + ((Y - q[1]) / (6. * k * max(.12, o))) ** 2 < 1) & (Y - q[1] > (-3.4 * o + 1.2 * p['brow']) * k + sl * p['brow'] * (X - q[0])) & m; f.flat(e, VOID[0]); f.glow(np.where(e, 1.05 - .035 * ((X - q[0]) ** 2 + (Y - q[1]) ** 2) ** .5 / k * 2.2, 0), WHITE)
            f.norim |= grow(e)
            if o > .3: f.flat(e & (np.hypot(X - q[0] - lx * 1.6 * k, Y - q[1] - 1.2 - ly * 1.8 * k) < 2. * max(.7, k)), VOID[0]); f.glow(np.where(np.abs(X - q[0] - lx * 1.6 * k + .8) + np.abs(Y - q[1] - .4 - ly * 1.8 * k) < 1., .99, 0) * e, WHITE)
    # the pocket itself: denim, double seam, rivets, and a patch from another time
    sn = p['strain']; front = K((-23.5 - 2 * sn, -46, 1), (-11, -43.4 + 1.4 * sn), (0, -42.4 + 2 * sn), (11, -43.4 + 1.4 * sn), (23.5 + 2 * sn, -46, 1), (23.6 + 1.6 * sn, -28), (22.4, -13, 1), (12, -6), (0, 0, 1), (-12, -6), (-22.4, -13, 1), (-23.6 - 1.6 * sn, -28)); lx_, ly_ = (X - CX - tx) * c + (Y - GROUND - ty) * s, -(X - CX - tx) * s + (Y - GROUND - ty) * c; weave = .10 * (((lx_ + ly_).astype(int) % 3 == 0) * 1.) - .05 + .16 * (noise(lx_ * .12, ly_ * .12, 3) - .5)
    B = f.form(front, JEAN, 9, .02, add=weave)
    for d_ in (0, 3.2):
        for L in (((-20.4 + d_, -42), (-20.4 + d_, -28), (-19.4 + d_, -14.4 - d_ * .5), (0, -3.6 - d_ * 1.1), (19.4 - d_, -14.4 - d_ * .5), (20.4 - d_, -28), (20.4 - d_, -42)),):
            m, _, at, _ = tube(K(*L), (.72, .72), 70); f.flat(m & B & ((at * 26) % 1 < .62), THREAD[1])
    m, _, at, _ = tube(K((-22, -40.4), (0, -37.2 + 1.6 * sn), (22, -40.4)), (.7, .7), 40); f.flat(m & B & ((at * 11) % 1 < .62), THREAD[2]); f.stroke(K((-23, -43), (0, -40 + 1.8 * sn), (23, -43)), JEAN[4], .8, B)
    for x in (-19.4, 19.4): q = K((x, -40.6))[0]; f.orb(q[0], q[1], 2.2, 2.2, BRASS, .15)
    f.slab(K((2, -25), (13, -27), (14.4, -16), (3.4, -14)), RED, .5, .2, .3); [f.stroke(K((x0, y0), (x1, y1)), THREAD[2], .5) for x0, y0, x1, y1 in ((1, -22, 4, -22.4), (1.6, -17.4, 5, -17.6), (12, -24, 15.6, -24.4), (12.6, -18.6, 16, -19), (6.4, -28, 6.8, -24.6), (7.6, -16, 8, -12.8))]
    f.stroke(K((-16, -31), (-12, -26), (-13, -18)), JEAN[1], .8); f.stroke(K((-9, -33), (-4, -28), (-5, -22)), JEAN[1], .6); f.stroke(K((-14.4, -31), (-10.6, -26), (-11.6, -19)), JEAN[4], .6)
    disc(True) if R > 0 else None; turning(True)
    z = p['pile']
    if z > .05:                                                    # and in the end he gives everything back
        for k, x, y, a in ((1, -34, -6, .2), (0, 32, -5, 1.2), (3, -20, -5, 0.), (2, 20, -3, .1)): thing(k, CX + x * min(1, z * 1.3), GROUND + y - 46 * math.sin(math.pi * min(1, z)), a + 5 * (1 - min(1, z)))
    f.p = p; return f
def idle(i):
    t, b, l, l2, l3 = sway(i); a = tau * (t + .28)                 # he turns like a top that will not fall, and follows the sock with his eyes
    return figure(pk=(1.2 * l, -.6 * max(0, b), .055 * l), psq=1 + .012 * b, h=(-1 + 1.6 * l2 + 1.2 * l, -61 - 1.3 * b), R=21 + .7 * b, dc=(.6 * l3, 9 + .6 * l2), dr=(46 + 1.2 * l2, 14 + 1.6 * l3), th=-.14 - .09 * l2, spin=2 * t, orb=t, look=(1.1 * math.cos(a), .2 + .7 * math.sin(a)), eyes={14: .5, 15: .1, 16: .6}.get(i, .9), smile=1 + .15 * l3)
AT = steps(BASE, None, dict(pk=(2, 0, .05), psq=.96, h=(2, -57), R=20.4, dr=(44, 12), th=-.05, spin=.2, orb=.06, look=(-1.2, .3), brow=.9), dict(pk=(6, 0, .13), psq=.90, h=(8, -51), R=19.4, dr=(38, 9), th=.10, spin=.5, orb=.14, eyes=.7, brow=1.3, or_=.95), dict(pk=(9, 0, .20), psq=.84, h=(13, -46), R=18.6, hs=1.06, dr=(33, 8), dc=(-1, 7), th=.2, spin=.9, orb=.25, eyes=1., brow=1.5, or_=.95, strain=1.),
    dict(pk=(2, 0, -.10), psq=1.06, h=(-46, -76), R=19., hs=1.2, ha=.4, jaw=.75, dc=(15, 4), dr=(34, 9), th=-1.35, spin=1.4, orb=.4, or_=1.15, brow=1.2, eyes=1., strain=0.), dict(pk=(-4, 0, -.16), psq=1., h=(-78, -48), R=29., hs=1.06, ha=-.2, jaw=1.1, dc=(20, 2), dr=(46, 13), th=-1.68, spin=2.2, orb=.55, or_=1.1, eyes=1.1), dict(pk=(-3, 0, -.13), h=(-76, -46), R=23., hs=1.14, ha=0., jaw=.05, smile=1.2, dc=(15, 1), dr=(39, 11), th=-1.6, spin=2.7, orb=.66, or_=1.05, eyes=.35, brow=.2, bulge=.12),
    dict(pk=(-1, 0, -.06), h=(-48, -70), R=20., hs=1.06, dc=(6, 6), dr=(42, 12), th=-.8, spin=3.1, orb=.76, bulge=.55, eyes=.6, brow=.3), dict(pk=(1, 0, .04), psq=.95, h=(-10, -60), R=22., hs=1.02, dc=(1, 8), dr=(45, 13), th=-.34, spin=3.5, orb=.87, or_=1., bulge=-1., strain=1.6, eyes=.8, look=(-.6, 1.)), dict(pk=(0, 0, .01), psq=.99, h=(-2, -61), R=22.4, hs=1., dc=(0, 9), dr=(46, 14), th=-.12, spin=3.85, orb=.96, strain=.5, eyes=.9, brow=.4, look=(-.6, .4), jaw=.1))
def attack(i):
    f = idle(0) if i == 0 else figure(**AT[i])
    if i in (4, 5):                                                # everything in front of him bends towards his mouth
        q = AT[i]['h']; mx, my = CX + q[0] - (2 if i == 4 else 4), GROUND + q[1] + 5
        for k in range(9 if i == 5 else 6):
            a = math.pi + (k - (4 if i == 5 else 2.5)) * .27; L = [(mx + math.cos(a + .5 * (r_ - .3)) * (20 + 40 * r_), min(GROUND - 1, my + math.sin(a + .5 * (r_ - .3)) * (18 + 36 * r_))) for r_ in (.15, .5, 1.)]; m, _, at, _ = tube(L, (1.6, 1.1, .3), 24); f.glow(np.where(m & ~f.solid, .95 - .6 * at, 0), DISC)
    if i == 5: dust(f, CX - 84, GROUND - 1, 7, 26, .8, 3)
    if i == 6: sparks(f, [(CX - 78 + 32 * math.cos(k * 1.1 + 2.), GROUND - 50 + 28 * math.sin(k * 1.1 + 2.), 1.2) for k in range(6)], DISC)
    return f
CT = steps(BASE, None, dict(look=(0, 1.8), h=(-1, -60), R=20.6, spin=.3, orb=.05, brow=.1, eyes=1.), dict(psq=.96, h=(0, -58), R=19.4, look=(0, .2), eyes=.4, spin=.7, orb=.12, dr=(42, 11), smile=.4, or_=.95), dict(psq=.93, h=(0, -56), R=18.6, eyes=.1, spin=1.2, orb=.22, dr=(39, 10), or_=.9, jaw=.05), dict(psq=1.02, h=(0, -69), R=28.5, eyes=1.2, brow=-.6, look=(-.3, .1), spin=1.8, orb=.36, dr=(55, 16), dc=(0, 15), or_=1.02, jaw=.12, smile=1.2, strain=1.8, heat=1.05), dict(psq=.99, h=(0, -74), R=33., spin=2.4, orb=.48, dr=(60, 18), dc=(0, 20), strain=2.6, brow=.3, eyes=.9), dict(h=(0, -75), R=34., spin=2.9, orb=.58, eyes=.55, brow=.1, look=(-1.2, .3)), dict(h=(-1, -74.6), R=33.6, spin=3.4, orb=.67),
    dict(h=(0, -71), R=30.5, spin=3.9, orb=.76, dr=(56, 16), dc=(0, 17), strain=1.8), dict(h=(-1, -66), R=26., spin=4.3, orb=.85, dr=(51, 15), dc=(0, 13), strain=.9, eyes=.8), dict(h=(-1, -62.6), R=22.8, spin=4.7, orb=.93, dr=(47, 14), dc=(0, 10), strain=.3, eyes=.9, brow=.5, look=(-1, .2)), None)
def cast(i):
    if i in (0, 11): return idle(0)
    f = figure(**CT[i])
    if 4 <= i <= 8:
        k = (.8, 1., .9, .7, .45)[i - 4]; hx_, hy_ = CX + CT[i]['h'][0], GROUND + CT[i]['h'][1]; d = np.hypot(X - hx_, Y - hy_); a = np.arctan2(Y - hy_, X - hx_)
        e = (d - CT[i]['R']) / (15 + 3 * np.sin(a * 6 + i * 1.3)); f.glow(np.where((e < 1) & (Y < GROUND) & (CHECK | (e < .45)), (1 - e) * .62 * k, 0) * (~f.solid & ~f.lit), DISC); sparks(f, [(hx_ + (62 - 3 * ((i + j) % 4)) * math.cos(j * 1.1 + i * .3), min(GROUND - 3, hy_ + (50 - 4 * ((i + j) % 3)) * math.sin(j * 1.1 + i * .3)), 1.2 if j % 2 else .8) for j in range(6)], DISC)
    return f
HT = steps(BASE, dict(pk=(6, 0, .20), h=(16, -64), R=20., hs=1.14, ha=1.2, th=.42, dr=(50, 17), or_=1.22, eyes=.15, brow=-1., jaw=.45, smile=-1., spin=.3, orb=.05), dict(pk=(11, 0, .30), h=(26, -62), R=19., hs=1.2, ha=1.1, th=.62, dr=(52, 20), or_=1.35, spin=.7, orb=.1), dict(pk=(9, 0, .16), h=(14, -61), R=20., hs=1.06, ha=.4, th=.25, dr=(48, 15), or_=1.2, eyes=.6, jaw=.2, smile=-.6, spin=1.1, orb=.2), dict(pk=(6, 0, -.04), h=(2, -60), R=20.5, hs=1., ha=0., th=-.24, dr=(46, 12), or_=1.08, eyes=.8, brow=1.3, jaw=.12, spin=1.5, orb=.34), dict(pk=(3, 0, .03), h=(1, -61), th=-.1, dr=(46, 14), or_=1., brow=1.1, spin=1.9, orb=.55, smile=.2), dict(pk=(1, 0, 0.), h=(-1, -61), R=21., th=-.13, brow=.7, spin=2.4, orb=.8, smile=.7), None)
def hurt(i): return idle(0) if i == 6 else figure(**HT[i])
DT = steps(BASE, dict(HT[0]), dict(HT[1]), dict(pk=(6, 0, .05), h=(5, -62), R=20., hs=1., ha=0., th=-.2, dr=(46, 13), or_=1.05, eyes=1.1, brow=-1., jaw=.35, smile=-1., look=(0, 1.6), spin=1.4, orb=.3), dict(pk=(3, 0, -.03), h=(2, -62), R=15., th=-.05, dr=(40, 11), dc=(0, 5), look=(-1.4, .4), spin=2.2, orb=.5, or_=1.), dict(pk=(1, 0, .02), h=(1, -63), R=11., dr=(32, 9), dc=(0, 3), look=(1.4, .4), spin=3.2, orb=.75, or_=.98, jaw=.45, empty=.4), dict(pk=(0, 0, 0.), h=(0, -64), R=7.5, dr=(23, 6.5), dc=(0, 2), look=(0, -1), spin=4.4, orb=1.05, or_=.9, empty=.8, eyes=1.3), dict(h=(0, -65), R=3.6, dr=(12, 3.6), dc=(0, 0), or_=.55, spin=5.6, orb=1.3, jaw=.1, empty=1.),
    dict(R=0., dr=(0, 0), heat=0., or_=0., pile=.30, psq=1.08), dict(psq=.86, pk=(0, 0, .10), pile=.62), dict(psq=.55, pk=(2, 0, -.06), pile=.88), dict(psq=.34, pk=(2, 0, .02), pile=1.), dict(psq=.30))
def death(i):
    f = figure(**DT[min(i, len(DT) - 1)]); fr = ~f.solid
    if i == 6: f.glow(np.where(np.abs(X - CX) * np.abs(Y - GROUND + 65) < 14, np.clip(1.1 - np.hypot(X - CX, Y - GROUND + 65) / 40, 0, 1), 0) * fr, DISC)
    if i == 7: f.glow(blast(CX, GROUND - 64, 27, 1.05, 5) * fr, DISC); sparks(f, [(CX + 38 * math.cos(k * .8), GROUND - 64 + 32 * math.sin(k * .8), 1.3) for k in range(8)], DISC)
    if i == 8: f.glow(np.where(np.abs(np.hypot(X - CX, (Y - GROUND + 62) * 1.1) - 40) < 1.4, .5, 0) * (np.sin(np.arctan2(Y - GROUND + 62, X - CX) * 9) > -.35) * fr, DISC)
    if i in (9, 10): dust(f, CX, GROUND - 1, 8, 36, .9 if i == 9 else .5, 2)
    f.gone = {11: .10, 12: .27, 13: .47, 14: .68, 15: .90, 16: 9}.get(i, 0); return f
CLIPS = dict(idle=(idle, 24), attack=(attack, 10), cast=(cast, 12), hurt=(hurt, 7), death=(death, 17)); STRIKES = dict(attack=[5]); VOICE, LIGHT, BITS = 'abyssswarm', DISC, JEAN
