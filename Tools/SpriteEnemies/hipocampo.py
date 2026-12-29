"""Caballito de Guerra: the rider fell off three wars ago. The boot is still in the stirrup, and he has got used to it."""
import kit; CANVAS = (270, 168, 166, 146); kit.canvas(*CANVAS)
from kit import *
HIDE = ramp('2a0a20', '6a1836', 'b02e48', 'e45a54', 'ff9a74', 'ffd6ac'); GOLD = ramp('38190e', '8a4c18', 'd6962c', 'ffd864', 'fffad0'); CLOTH = ramp('0a1034', '1a2a70', '2e54ba', '6c9aec'); STEEL = ramp('161c2c', '3e4e68', '7e92aa', 'c4d4da', 'ffffff'); FIN = ramp('4a1650', '9a3478', 'e2709a', 'ffc2bc'); LEATHER = ramp('1c0e10', '46281c', '7c4a2a', 'b27c4a'); EYE = ramp('2c4a0c', '74a81c', 'd0f04c', 'fbffd0')
PALETTE = HIDE + GOLD + CLOTH + STEEL + FIN + LEATHER
#  sp: all of him, from the nape to the tip of the tail, that is his spring; w: how thick; head: the middle of the skull and how much he lifts the snout; puff: cheeks; fan: the back fin, how open and its shiver; flap: how the cloth and the stirrup swing; gear: what he still wears; boot, seat: where they are when they fall
BASE = dict(sp=((-1., -76.), (9., -74.), (13., -64.), (8., -54.), (6., -43.), (15., -32.), (21., -20.), (15., -8.5), (2., -5.), (-10., -8.), (-13., -19.), (-4., -23.), (2., -16.), (-4., -13.)), w=(6.2, 7.2, 8.8, 12., 14., 11.5, 8., 5.8, 4.6, 4., 3.2, 2.6, 2., 1.2), head=(-10., -77.5, .08), snout=1., puff=0., eyes=.85, lid=.34, look=(-.6, .1), fan=1., sh=0., flap=0., plume=0., gear=1., seat=None, boot=None, cross=0., lift=0.)
def boot(f, x, y, a):
    c, s = math.cos(a), math.sin(a); Q = lambda *L: [(x + u * c - v * s, min(GROUND, y + u * s + v * c)) + tuple(z) for u, v, *z in L]
    m = f.form(Q((-3.4, -13), (-3.2, -5), (-5.6, -2.6), (-9.6, -1.4), (-10, 1.6), (-4, 2), (4, 2), (4.4, -4), (4.2, -13)), LEATHER, 3, .14); f.form(Q((-4.6, -15), (-4.4, -11), (0, -10), (5.2, -11), (5.2, -15), (0, -14)), LEATHER, 2, .3); f.stroke(Q((-10, 1.8), (4.4, 1.8)), LEATHER[0], .8, m); f.stroke(Q((-2.4, -5), (3.8, -4.6)), GOLD[2], .7, m)
def saddle(f, x, y, a, s_=1.):
    c, s = math.cos(a), math.sin(a); Q = lambda *L: [(x + (u * c - v * s) * s_, min(GROUND, y + (u * s + v * c) * s_)) + tuple(z) for u, v, *z in L]
    m = f.form(Q((11, 4), (13, -5), (9, -8), (4, -3), (-3, -2.4), (-6, -8), (-10, -12, 1), (-12, -5), (-10, 4), (0, 5)), LEATHER, 4, .12); f.stroke(Q((11, 1), (0, 2), (-10, .6)), GOLD[2], .7, m); f.stroke(Q((11, -5.4), (8, -5.6), (3, -1), (-3, -.4), (-7, -6)), LEATHER[3], .6, m); q = Q((-9.6, -11))[0]; f.orb(q[0], q[1], 1.9, 1.9, GOLD, .2); q = Q((11, -7.4))[0]; f.orb(q[0], q[1], 1.9, 1.9, GOLD, .2)
def figure(**kw):
    p = dict(BASE); p.update(kw); f = Fig(); G = lambda q: (CX + q[0], min(GROUND + .5, GROUND + q[1] - p['lift'])); S = [G(q) for q in p['sp']]; n = 120; tt = np.linspace(0, 1, n); C = curve(S, tt); wd = np.interp(tt, np.linspace(0, 1, len(p['w'])), p['w']); D = np.gradient(C, axis=0); l = np.hypot(*D.T); N = np.stack([D[:, 1], -D[:, 0]], 1) / l[:, None]          # N: towards his back
    at = lambda u, k=0.: tuple(np.array([np.interp(u, tt, C[:, i]) + np.interp(u, tt, N[:, i]) * np.interp(u, tt, wd) * k for i in (0, 1)])); ang = lambda u: math.atan2(np.interp(u, tt, D[:, 1]), np.interp(u, tt, D[:, 0]))
    fl = p['flap']; g = p['gear']
    # the fin of his back: he rows with it, very fast
    o = p['fan']; a0, a1 = at(.395, .7), at(.505, .7); k = 5; tips = []
    for j in range(k + 1):
        z = j / k; b = (a0[0] + (a1[0] - a0[0]) * z, a0[1] + (a1[1] - a0[1]) * z); th = ang(.45) - math.pi / 2 - (z - .45) * -1.5 * o + .10 * math.sin(tau * (p['sh'] + z * .8)); r = (15 + 6 * math.sin(math.pi * (z * .8 + .2))) * (.55 + .45 * o); tips.append((b, (b[0] + math.cos(th) * r, b[1] + math.sin(th) * r)))
    O = [a0]
    for j, (b, t) in enumerate(tips): O += [t + (1,)] + ([((t[0] + tips[j + 1][1][0]) / 2 * .84 + b[0] * .16, (t[1] + tips[j + 1][1][1]) / 2 * .84 + b[1] * .16)] if j < k else [])
    m = f.form(O + [a1], FIN, 5, .05); [f.stroke([b, t], FIN[0] if j % 2 else FIN[1], .55, m) for j, (b, t) in enumerate(tips)]
    # body: rings of bone from the neck to the tip
    rings = [k_ / 27. for k_ in range(1, 27)]
    for u in rings:                                                # the knots that stick out, on the back and on the belly
        for side in (1, -1):
            r = np.interp(u, tt, wd); q0 = at(u, side * .8); q1 = at(u, side * (1. + (2.6 if u < .6 else 1.5) / r)); a = ang(u); e = min(2.6, r * .34); f.slab([(q0[0] - math.cos(a) * e, q0[1] - math.sin(a) * e), q1, (q0[0] + math.cos(a) * e, q0[1] + math.sin(a) * e)], HIDE, .62 if side < 0 else .42)
    m, v, q, d = tube([tuple(c) for c in C[::3]] + [tuple(C[-1])], tuple(wd[::3]) + (wd[-1],), 110); I = np.clip((q * (n - 1)).round().astype(int), 0, n - 1); side = ((X - C[I, 0]) * N[I, 0] + (Y - C[I, 1]) * N[I, 1]) / wd[I]
    ph = (q * 27) % 1; f.part(m, HIDE, v - .02 + .16 * (ph < .30) * (side < .5) - .22 * (ph > .82) + .08 * (noise(X * .3, Y * .3, 6) - .5)); bl = m & (side < -.42) & (q < .54); f.ink(bl, HIDE, v * .6 + .40 - .24 * (ph > .78), .5); f.flat(m & (np.abs(side + .42) < .07) & (q < .52), HIDE[1])
    for u in rings[2:22]: b = at(u + .01, .26); r = np.interp(u, tt, wd) * .13; f.flat((np.hypot(X - b[0], Y - b[1]) < max(.7, r)) & m, HIDE[4] if u < .6 else HIDE[3])
    if g > .5:
        # war cloth: blue, with its gold hem, and a flap that comes late
        w_ = m & (q > .283) & (q < .402) & (side > -.34); f.ink(w_, CLOTH, v * .95 + .10, .5); loz = np.abs(((q - .283) / .119 * 3) % 1 - .5) + np.abs((side * 2.2 + 20) % 1 - .5); f.flat(w_ & (loz < .17), GOLD[2])
        f.flat(grow(w_) & ~w_ & m, CLOTH[0]); f.flat(w_ & ((q < .296) | (q > .389) | (side < -.24)), GOLD[2])
        a, b = at(.309, -.12), at(.393, .66); mid = ((a[0] + b[0]) / 2, (a[1] + b[1]) / 2); dn = (4 * fl, 1.); z = [a, (a[0] - 1 + 1.5 * fl, a[1] + 11), (mid[0] - 5 + 6 * fl, mid[1] + 17 - 2 * abs(fl)), (b[0] - 1 + 7 * fl, b[1] + 15 - 3 * abs(fl)), (b[0] + 1 + 2 * fl, b[1] + 4), b, at(.338, .8)]; mm = f.form(z, CLOTH, 6, .08)
        f.stroke([z[1], z[2], z[3]], GOLD[3], 1.1, mm); c = ((z[0][0] + z[2][0] + z[3][0] + z[5][0]) / 4, (z[0][1] + z[2][1] + z[3][1] + z[5][1]) / 4); f.flat((np.abs(X - c[0]) + np.abs(Y - c[1]) < 4.6) & mm, GOLD[2]); f.flat((np.abs(X - c[0]) + np.abs(Y - c[1]) < 2.4) & mm, CLOTH[1])
        for k_ in range(5): h = curve([z[1], z[2], z[3]], (k_ + .5) / 5); f.stroke([(h[0], h[1] + .6), (h[0] + .8 * fl, h[1] + 3.4)], GOLD[2], .7, np.ones((H, W), bool), 6)
    if p['boot'] is None:                                          # the stirrup, with what was left in it
        b = at(.350, .62); bx, by = b[0] + 1 + 7 * fl, min(GROUND - 13.6, b[1] + 21 - 2 * abs(fl)); f.limb([b, ((b[0] + bx) / 2 + 1.4 * fl, (b[1] + by) / 2), (bx, by - 1)], (1.3, 1.1), LEATHER, .2, n=16); boot(f, bx, by + 12, .34 * fl); f.flat((np.abs(np.hypot((X - bx) / 1.1, (Y - by - 7) / 1.5) - 4.) < .7) & (Y < by + 13), GOLD[3]); f.flat((np.abs(X - bx) < 5) & (np.abs(Y - by - 13.4) < .9), GOLD[2])
    if g > .3:                                                     # plates of the neck, one over the other
        for k_, u in enumerate((.172, .115, .058)):
            a_, b_ = at(u, -.42), at(u, 1.14); c_, d_ = at(u + .054, 1.04), at(u + .050, -.5); e_ = at(u + .072, .2); f.form([a_, at(u - .012, .4), b_, c_, e_, d_], STEEL, 3, .10); f.stroke([d_, e_, c_], GOLD[2], .6); h = at(u + .035, .55); f.flat(np.hypot(X - h[0], Y - h[1]) < .9, GOLD[3])
    if p['seat'] is None:
        a = ang(.36) - .12; b = at(.352, 1.12); saddle(f, b[0], b[1], a, 1.18)
    # head
    hx_, hy_, r = p['head']; r = -r; hx_, hy_ = G((hx_, hy_)); c, s = math.cos(r), math.sin(r); K = lambda *L: [(hx_ + z[0] * c + z[1] * s, hy_ - z[0] * s + z[1] * c) + tuple(z[2:]) for z in L]; sn = p['snout']; pf = p['puff']; pl = p['plume']
    f.limb([S[0], ((S[0][0] + hx_) / 2 + 3, (S[0][1] + hy_) / 2), (hx_ + 3, hy_ + 1)], (6.6, 7, 8), HIDE, -.05, n=20)
    # plume: blue, in tatters
    f.form(K((3, -11), (4, -19), (10, -23.6 - 2 * pl), (18, -24.6 - 5 * pl), (26 + 2 * pl, -19 - 7 * pl, 1), (21, -18 - 4 * pl), (25 + 2 * pl, -12 - 7 * pl, 1), (18, -12 - 3 * pl), (20 + pl, -5 - 5 * pl, 1), (12, -9), (7, -8)), CLOTH, 5, .10); f.stroke(K((5, -13), (10, -20 - pl), (20, -21 - 5 * pl)), CLOTH[3], .6); f.stroke(K((8, -11), (14, -15 - pl), (20, -14 - 5 * pl)), CLOTH[0], .6)
    for x, y, u, w1 in ((9, -7, 15, -12), (11, -1, 17.4, -2.4), (9.6, 5, 14.6, 7.4)): f.slab(K((x - 2.6, y - 2.4), (u, w1), (x - 1.8, y + 2.8)), HIDE, .5)                       # his crown of spikes
    Ln = 27 * sn; f.form(K((-6, -7 - pf), (-13, -4.6 - 1.4 * pf), (-Ln, -3.4), (-Ln, 3.2), (-13, 5.4 + 1.6 * pf), (-5, 8 + pf)), HIDE, 5, .08, .1)
    for z in (.36, .50, .64, .78): f.stroke(K((-Ln * z - 1, -3.4), (-Ln * z - 2, 0), (-Ln * z - 1, 3.6)), HIDE[1], .55)
    h = f.form(K((-9, -6), (-4, -11), (4, -12), (11, -7), (12.6, 1), (9, 8), (2, 10.6), (-5, 8.4 + pf), (-9, 5 + pf)), HIDE, 8, .06, .12)
    f.form(K((-Ln + 3, -3.8), (-Ln - 3, -4.4), (-Ln - 9, -9.4, 1), (-Ln - 10.6, 0), (-Ln - 9, 9.4, 1), (-Ln - 3, 4.2), (-Ln + 3, 3.8)), GOLD, 5, .08); z = K((-Ln - 9.4, 0))[0]; e = np.hypot(((X - z[0]) * c - (Y - z[1]) * s) / 2.7, ((X - z[0]) * s + (Y - z[1]) * c) / 9.2); f.flat(e < 1, GOLD[3]); f.flat(e < .72, GOLD[0]); f.stroke(K((-Ln + 1.4, -4), (-Ln + .8, 0), (-Ln + 1.4, 4)), GOLD[4], .7)      # the snout ends in a trumpet
    if g > .3:                                                     # the plate of the forehead, with its horn
        mm = f.form(K((-15, -4.4), (-8, -8.6), (-3, -12.6), (6, -13.4), (11.6, -8), (8, -6.6), (3, -7.6), (-2, -6), (-7, -3.4), (-14, -2)), STEEL, 3, .14); f.stroke(K((-14, -2.8), (-7, -4.4), (-2, -6.8), (3, -8.2), (9, -7)), GOLD[2], .7, mm); f.slab(K((-6.6, -10.4), (-13, -23), (-1, -12.6)), STEEL, .8, .5); z = K((-3.4, -11.4))[0]; f.orb(z[0], z[1], 2.4, 2.2, GOLD, .2)
    z = K((-1.4, -1.2))[0]; R = 5.2; E = (np.hypot(X - z[0], Y - z[1]) < R) & h; f.flat((np.hypot(X - z[0], Y - z[1]) < R + 1.1) & h, HIDE[0])
    if p['cross']: [f.stroke([(z[0] - 3, z[1] - k_ * 3), (z[0] + 3, z[1] + k_ * 3)], EYE[2], .9) for k_ in (1, -1)]
    else:
        lx, ly = z[0] + p['look'][0] * 1.8, z[1] + p['look'][1] * 1.8; f.glow(np.where(E, p['eyes'] * (1.02 - .42 * np.hypot(X - lx + 1, Y - ly + 1) / R), 0), EYE); f.flat((np.hypot((X - lx) / 1.5, (Y - ly) / 2.4) < 1) & E, HIDE[0]); u, w1 = (X - z[0]) * c - (Y - z[1]) * s, (X - z[0]) * s + (Y - z[1]) * c; ld = E & (w1 < -R + 2 * R * p['lid'] + u * -.22); f.ink(ld, HIDE, .66, .3); f.flat(grow(ld) & ~ld & E, HIDE[0]); f.lit &= ~ld; f.stroke(K((-6, 1), (-1.6, 3.4), (3.4, 1.6)), HIDE[0], .9, h) if p['lid'] > .8 else None
    f.stroke(K((-9, 6.6), (-4, 5.4), (1, 7)), HIDE[1], .7, h); f.stroke(K((6, 1), (8, 4), (5, 7)), HIDE[1], .7, h); f.stroke(K((4, 9), (9, 4), (10.4, -2)), HIDE[4], .5, h)
    if g > .3: f.stroke(K((-12, 5), (-10.6, -4)), LEATHER[1], 1.); f.stroke(K((-10, 5.6), (0, 9.4), (9, 6)), LEATHER[1], 1., h); z = K((-11.4, 1))[0]; f.orb(z[0], z[1], 1.8, 1.8, GOLD, .2)
    if p['seat'] is not None: x, y, a = p['seat']; saddle(f, CX + x, GROUND + y, a)
    if p['boot'] is not None: x, y, a = p['boot']; boot(f, CX + x, GROUND + y, a)
    low = Y > GROUND + 1; f.solid &= ~low; f.lit &= ~low; f.bell = K((-Ln - 10, 0))[0]; f.turn = r; f.p = p; return f
COIL = lambda dx=0., k=1.: ((2 + dx, -5.), (-10 + dx, -8 * k), (-13 + dx, -19 * k), (-4 + dx, -23 * k), (2 + dx, -16 * k), (-4 + dx, -13 * k))
def toot(f, k, n=2, r0=5., r_=HEXED, sp=.8):                       # what comes out of the trumpet: arcs, wider and wider
    x, y = f.bell; d = np.hypot(X - x - 4, Y - y); g = np.arctan2(Y - y, -(X - x - 4)); hot = np.zeros((H, W))
    for j in range(n): R = r0 + 6.5 * j; hot = np.maximum(hot, np.where((np.abs(d - R) < 1.25) & (np.abs(g - f.turn) < sp), k * (1 - .22 * j), 0))
    f.glow(hot * (~f.solid), r_)
def idle(i):
    t, b, l, l2, l3 = sway(i); z = math.sin(tau * 2 * t); z2 = math.sin(tau * 2 * (t - .06)); z3 = math.sin(tau * 2 * (t - .13)); to = {15: .6, 16: 1., 17: .8, 18: .3}.get(i, 0)       # his tail is a spring: he never stands quite still
    h = (3.2, 3.1, 2.8, 2.5, 2.1, 1.6, 1., .4); sp = tuple((x + .7 * l2 * (1 - k / 9), y + h[k] * z) for k, (x, y) in enumerate(BASE['sp'][:8])) + COIL(-.8 * z, 1 - .05 * z)
    return figure(sp=sp, head=(-10 + .8 * l2 - 1.2 * to, -77.5 + 3.4 * z2 + .8 * to, .08 - .05 * z3 + .05 * to), puff=1.5 * to, snout=1 + .05 * to, fan=1 + .05 * z, sh=t * 5, flap=.16 * z3 + .12 * l3, plume=.22 * z3, eyes=.85, lid={6: .7, 7: 1.05, 8: .7}.get(i, .34 + .25 * (to > .5)))
def idle_(i):
    f = idle(i)
    if 16 <= i <= 18: toot(f, (.8, .6, .4)[i - 16], 1 + (i > 16), 5 + 3 * (i - 16), GOLD)
    return f
AT = steps(BASE, None, dict(sp=((4, -69), (14, -67), (17, -57), (11, -48), (9, -38), (18, -28), (23, -17), (15, -7.4)) + COIL(-1, .95), head=(-5, -71, -.16), puff=.8, lid=.4, flap=-.3, plume=.2, sh=.3), dict(sp=((13, -60), (23, -57), (25, -47), (18, -39), (14, -30), (22, -21), (26, -12), (14, -5.6)) + COIL(-2, .86), head=(4, -62, -.26), puff=1.7, lid=.2, flap=-.5, plume=.5, sh=.7, fan=.7), dict(sp=((24, -53), (33, -48), (32, -38), (23, -31), (17, -23), (24, -15), (25, -8), (13, -5)) + COIL(-3, .78), head=(15, -56, -.10), puff=2.6, snout=.86, lid=.05, flap=-.2, plume=.7, sh=1.1, fan=.4),
    dict(sp=((-24, -86), (-14, -82), (-8, -73), (-8, -62), (-4, -50), (6, -40), (15, -30), (16, -19), (10, -10), (2, -5), (-5, -5), (-8, -10), (-4, -13), (-1, -10)), head=(-34, -87, -.12), puff=1.2, snout=1.12, lid=0., eyes=.95, flap=1.3, plume=-.8, fan=1.5, sh=1.4), dict(sp=((-46, -62), (-36, -63), (-29, -56), (-26, -46), (-18, -38), (-6, -34), (6, -29), (15, -21), (18, -12), (12, -5), (3, -4), (-4, -4.6), (-9, -4.4), (-14, -3.6)), head=(-55, -62, -.02), puff=0., snout=.96, flap=.9, plume=-1.1, fan=1.6, sh=1.8), dict(sp=((-43, -63), (-33, -64), (-26, -57), (-23, -47), (-15, -39), (-4, -35), (8, -29), (16, -20), (18, -11), (11, -5), (2, -4), (-5, -4.6), (-10, -5.4), (-13, -8)), head=(-52, -63, .06), snout=1.12, flap=.1, plume=-.4, sh=2.2),
    dict(sp=((-26, -71), (-16, -71), (-10, -62), (-11, -52), (-8, -42), (3, -34), (12, -24), (13, -12), (4, -6), (-7, -6), (-13, -13), (-9, -20), (-2, -17), (-4, -12)), head=(-35, -73, .02), snout=1., lid=.15, flap=-.7, plume=.4, fan=1.1, sh=2.6), dict(sp=((-7, -70), (3, -69), (8, -60), (4, -50), (3, -40), (13, -30), (20, -19), (15, -8)) + COIL(-1, .92), head=(-16, -71, .02), lid=.3, flap=-.4, plume=.3, fan=1., sh=3.), dict(sp=((-2, -78), (8, -76), (12, -66), (7, -56), (5, -44), (14.6, -33), (21, -20.6), (15, -8.6)) + COIL(.4, 1.03), head=(-11, -79.5, .12), lid=.34, flap=.2, plume=-.1, sh=3.4))
def attack(i):
    if i == 0: return idle_(0)
    f = figure(**AT[i])
    if i == 3: dust(f, CX - 2, GROUND - 1, 4, 16, .5, 2)
    if i == 4: dust(f, CX + 4, GROUND - 2, 7, 26, .8, 4)
    if i == 5: x, y = f.bell; f.glow(blast(x - 7, y, 19, 1.15, 5, 1.05) * (~f.solid), HEXED); toot(f, .95, 2, 21, sp=.95)
    if i == 6: toot(f, .7, 3, 17, sp=1.); x, y = f.bell; f.glow(blast(x - 6, y, 11, .5, 8) * (~f.solid), HEXED)
    if i == 7: toot(f, .4, 2, 32, sp=.7)
    return f
CT = steps(BASE, None, dict(sp=((3, -70), (13, -68), (16, -58), (10, -49), (8, -39), (17, -29), (22, -18), (15, -8)) + COIL(-1, .92), head=(-6, -71, -.24), lid=.6, sh=.3, flap=-.2), dict(sp=((6, -66), (16, -64), (18, -54), (12, -45), (9, -36), (18, -26), (23, -15), (15, -7)) + COIL(-1.6, .84), head=(-3, -66, -.34), lid=1.05, sh=.7, flap=-.3, fan=.6), dict(sp=((-2, -84), (8, -82), (12, -71), (5, -60), (3, -48), (13, -36), (20, -22.6), (15, -9.4)) + COIL(.6, 1.08), head=(-11, -87, .05), lid=.5, sh=1.1, flap=.7, plume=-.4, fan=1.3), dict(sp=((0, -93), (10, -90), (12, -78), (3, -66), (0, -52), (11, -39), (19, -25), (15, -10)) + COIL(1, 1.16), head=(-8, -98, .20), lid=.45, look=(-.6, .5), sh=1.5, flap=.2, plume=.6, fan=1.7), dict(sp=((1, -94), (11, -91), (12, -79), (2, -66), (-1, -52), (11, -39), (19, -25), (15, -10)) + COIL(1, 1.18), head=(-7, -99.6, .26), sh=1.9, flap=-.1, plume=.3), dict(sh=2.3, flap=0., plume=.5), dict(sh=2.7, plume=.3, head=(-7, -99, .24)), dict(sh=3.1, plume=.45, lid=.7),
    dict(sp=((-1, -84), (9, -82), (12.6, -71), (6, -60), (4, -48), (14, -36), (20.6, -22.6), (15, -9.4)) + COIL(.4, 1.06), head=(-10, -87, .08), lid=.4, sh=3.5, flap=-.4, plume=-.4, fan=1.3), dict(sp=((0, -74), (10, -72), (14, -62), (9, -52), (7, -42), (16, -31), (21.6, -19.4), (15, -8.4)) + COIL(-.4, .97), head=(-9, -75.6, .06), lid=.34, look=(-.6, .1), sh=3.9, flap=-.1, plume=.2, fan=1.05), None)
def cast(i):
    if i in (0, 11): return idle_(0)
    f = figure(**CT[i])
    if 4 <= i <= 8:
        k = {4: .45, 5: .8, 6: 1., 7: .85, 8: .5}[i]; z = 1 + .035 * (i - 4); x, y = CX + 1, GROUND - 60; E = lambda q: ring([(x - 44 * q, y - 50 * q, 1), (x - 20 * q, y - 45 * q), (x, y - 53 * q, 1), (x + 20 * q, y - 45 * q), (x + 44 * q, y - 50 * q, 1), (x + 45 * q, y - 12 * q), (x + 32 * q, y + 26 * q), (x, y + 53 * q, 1), (x - 32 * q, y + 26 * q), (x - 45 * q, y - 12 * q)], 10)   # his arms, in the air: he has a coat of arms and lets it be seen
        a, b, c = E(z), E(z - .055), E(z - .10); e = E(z - .13); hot = np.where(a & ~b, k * (.55 + .4 * np.sin(Y * .07 + i * 1.2) ** 2), 0); hot = np.maximum(hot, np.where(c & ~e, .30 * k, 0)); hot = np.where(b & (np.abs(X - x) < 1.1) & (Y < y - 8), 0, hot); f.glow(hot * (~f.solid) * (Y < GROUND), GOLD)
        q = (X - CX) * .6 + (Y - GROUND + 60) * .8; w = -46 + 23 * (i - 4); st = np.array(STEEL + GOLD, np.uint8); m = f.solid & (np.abs(q - w) < 2.4); g = m & (f.rgb[..., None, :] == st[None, None]).all(-1).any(-1); f.flat(g, STEEL[4])
    return f
HT = steps(BASE, dict(sp=((10, -80), (19, -76), (21, -65), (13, -55), (9, -44), (16, -32), (21, -20), (15, -8.4)) + COIL(0, 1.04), head=(3, -85, .34), snout=.88, lid=.9, eyes=.5, puff=1.4, flap=-1., plume=-1.1, fan=.5, sh=.4), dict(sp=((19, -77), (28, -72), (28, -61), (19, -52), (12, -42), (18, -31), (22, -19), (15, -8)) + COIL(0, 1.), head=(13, -84, .52), lid=1.05, puff=1.8, flap=-1.3, plume=-1.3, sh=.8), dict(sp=((8, -72), (18, -70), (20, -60), (13, -50), (10, -40), (17, -30), (22, -18), (15, -8)) + COIL(-.6, .95), head=(-1, -75, .1), snout=1.05, lid=.2, eyes=.95, puff=.4, flap=.7, plume=.5, fan=1.4, sh=1.2), dict(sp=((-3, -73), (7, -72), (12, -62), (7, -52), (5, -42), (15, -31), (21, -19.4), (15, -8.4)) + COIL(0, .97), head=(-12, -74, -.16), lid=.45, puff=1.2, flap=.4, plume=.6, sh=1.6), dict(sp=((-2, -77), (8, -75), (12.6, -65), (7.6, -55), (6, -44), (15, -32.6), (21, -20.4), (15, -8.6)) + COIL(.2, 1.02), head=(-11, -78.6, .06), puff=.6, flap=-.2, plume=-.2, fan=1.1, sh=2.), dict(sp=BASE['sp'], head=(-10, -77.5, .08), puff=.2, flap=.05, plume=0., fan=1., lid=.4), None)
def hurt(i): return idle_(0) if i == 6 else figure(**HT[i])
DT = steps(BASE, dict(HT[0]), dict(HT[1]), dict(sp=((4, -90), (14, -87), (17, -75), (9, -63), (5, -50), (14, -37), (20, -23), (15, -9.4)) + COIL(.6, 1.1), head=(-4, -95, .42), lid=0., eyes=1., puff=2., snout=1.1, flap=.6, plume=.8, fan=1.6, sh=1.2), dict(sp=((-4, -74), (6, -74), (12, -65), (8, -54), (6, -43), (15, -31), (21, -19), (15, -8)) + COIL(0, .9), head=(-13, -73, -.3), lid=.5, puff=.3, snout=1., flap=-.5, plume=-.6, fan=.7, sh=1.6), dict(sp=((-10, -58), (0, -61), (9, -55), (9, -45), (8, -36), (17, -27), (24, -17), (20, -8), (8, -5), (-6, -7), (-12, -14), (-8, -20), (0, -17), (-1, -11)), head=(-19, -54, -.5), lid=.7, eyes=.7, flap=.6, plume=.5, fan=.4, boot=(30, -26, -.7)),
    dict(sp=((-20, -38), (-10, -43), (1, -41), (5, -33), (10, -26), (21, -21), (31, -14), (32, -7), (22, -5), (9, -5), (-1, -8), (-4, -14), (3, -16), (6, -11)), head=(-29, -32, -.62), lid=.85, eyes=.5, boot=(46, -44, .9), seat=(22, -48, 1.), flap=.3), dict(sp=((-26, -20), (-16, -24), (-4, -24), (4, -21), (13, -19), (26, -16), (38, -11), (45, -6), (42, -4), (33, -4), (24, -6), (20, -12), (26, -15), (30, -11)), head=(-35, -15, -.3), cross=1, boot=(60, -36, 2.6), seat=(36, -38, 1.9), fan=.3, flap=.1), dict(sp=((-29, -13), (-19, -15), (-7, -16), (4, -15), (16, -14.6), (30, -12), (43, -8.6), (53, -6), (60, -5), (67, -4.4), (73, -4), (78, -5), (81, -8), (79, -11)), head=(-38, -11.6, -.06), boot=(70, -16, 4.7), seat=(44, -20, 2.6), plume=-.4), dict(head=(-38, -11, -.02), boot=(73, -2, 6.0), seat=(46, -8, 3.14), plume=.2, sp=((-29, -13), (-19, -14.6), (-7, -15), (4, -14.6), (16, -14), (30, -11.4), (43, -8), (53, -6), (61, -5), (68, -4), (75, -4), (81, -4), (86, -5), (90, -7))),
    dict(boot=(73, -2, 6.32), plume=0., sp=((-29, -13), (-19, -14.4), (-7, -14.8), (4, -14.4), (16, -13.8), (30, -11.2), (43, -8), (53, -6), (61, -5), (68, -4), (75, -4), (81, -3.6), (87, -3), (92, -3)), fan=.2), dict(boot=(73, -2, 6.2832)))
def death(i):
    f = figure(**DT[min(i, len(DT) - 1)])
    if i in (7, 8): dust(f, CX - 6, GROUND - 1, 9, 44, 1. if i == 7 else .6, 4)
    if i in (2, 3): toot(f, .8 if i == 2 else .5, 2, 6 + 4 * (i - 2), GOLD)
    if i in (9, 10, 11): x, y = f.bell; f.smoke([(x - 6 - 4 * (i - 9) - 5 * k, y - 3 - 4 * (i - 9) - 3 * k, 3.6 - .7 * (i - 9) - .5 * k, .9) for k in range(2)], SMOKE, seed=3)          # the last note
    f.gone = {11: .10, 12: .27, 13: .47, 14: .68, 15: .90, 16: 9}.get(i, 0); return f
CLIPS = dict(idle=(idle_, 24), attack=(attack, 10), cast=(cast, 12), hurt=(hurt, 7), death=(death, 17)); STRIKES = dict(attack=[5]); VOICE, LIGHT, BITS = 'bannerman', GOLD, HIDE
