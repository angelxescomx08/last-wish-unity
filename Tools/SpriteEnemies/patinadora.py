"""Patinadora Fantasma: the lake let her through in the middle of the programme. She still wears the piece of ice it happened in, as a tutu, and goes on from where she was."""
import kit; CANVAS = (312, 172, 166, 148); kit.canvas(*CANVAS)
from kit import *
VELVET = ramp('14123c', '2c2c78', '4e54b4', '8088dc', 'bcc4f8'); FURS = ramp('4c4a78', '9a9cc4', 'd8dcee', 'ffffff'); SKIN = ramp('1c3a5c', '4c8aa0', '8ed0cc', 'ccf4e4', 'f6fff4'); SCARF = ramp('3c0a24', '8c1434', 'dc2c40', 'ff7a64'); LAKE = ramp('16305c', '3c74ac', '86c0e4', 'c8ecfa', 'fbffff'); HAIR = ramp('2e1c3c', '6c4460', 'b47c80', 'ecc09c'); BOOT = ramp('1c0e20', '4a2434', '84443c', 'c07c54'); GOLD = ramp('6a3a14', 'c8882c', 'ffd668', 'fff8cc'); WATER = ramp('0c1430', '1c3462')
PALETTE = VELVET + FURS + SKIN + SCARF + LAKE + HAIR + BOOT + GOLD + WATER
#  all of it written point by point, from where the skate touches: hip, neck, head (and its turn); k, f: knee and ankle of the leg that carries her, with the turn of the foot; k2, f2: of the free one; e, w / e2, w2: elbow and wrist of the near and the far arm
#  sk: where the skirt goes (angle, length, how open); disc: turn of the ice, how tall it looks; sc: where the scarf flies, br: the plait; ph: how far their wave has gone; hide: hand over her eyes; sink: how deep the lake has her
BASE = dict(x=0., y=0., hip=(5., -44.), neck=(-13., -62.), head=(-20., -73., -.10), k=(1., -24.), f=(-2., -5.4, 0.), k2=(25., -51.), f2=(43., -62., 2.92), e=(-27., -57.), w=(-41., -64.), e2=(5., -77.), w2=(15., -90.), sk=(.92, 19.5, 1.02), disc=(-.62, .34), sc=(44., -10.), br=(20., 4.), ph=0., eye=.9, smile=.6, hide=0., sink=0., fing=0., lid=0, hat=None, hole=0.)
def figure(**kw):
    p = dict(BASE); p.update(kw); f = Fig(); O = lambda q: (CX + p['x'] + q[0], GROUND - p['y'] + q[1] + p['sink']) + tuple(q[2:]); ph = p['ph']
    hip, nk = O(p['hip']), O(p['neck']); L = math.hypot(nk[0] - hip[0], nk[1] - hip[1]) or 1; ax = ((nk[0] - hip[0]) / L, (nk[1] - hip[1]) / L); n = (ax[1], -ax[0])      # n: the way her chest faces
    T = lambda *Q: [(hip[0] + ax[0] * L * t + n[0] * w, hip[1] + ax[1] * L * t + n[1] * w) + tuple(z) for t, w, *z in Q]
    def leg(h, k, a, lo):                                          # stocking, laced boot with its cuff, and an old skate that curls up at the toe
        kn, an = O(k), O(a[:2]); d = (an[0] - kn[0], an[1] - kn[1]); m = math.hypot(*d) or 1; d = (d[0] / m, d[1] / m); S = lambda u, v: (an[0] - d[0] * u - d[1] * v, an[1] - d[1] * u + d[0] * v); f.limb([h, ((h[0] + kn[0]) / 2 + d[1] * 1.4, (h[1] + kn[1]) / 2 - d[0] * 1.4), kn, S(m * .5, -.8), S(3, 0)], (6.4, 5.2, 3.8, 3.8, 2.6), FURS, lo - .16, n=40)
        c, s = math.cos(a[2]), math.sin(a[2]); B = lambda *Q: [(an[0] + u * c - v * s, an[1] + u * s + v * c) + tuple(z) for u, v, *z in Q]
        f.stroke(B((-9.5, 2.6), (-12.6, 3.4), (-14.6, 1.6), (-13.6, -1.2), (-11.6, -.6)), GOLD[2], .8, np.ones((H, W), bool)); f.slab(B((-10, 2.8), (6.6, 2.8), (7.4, 5.2), (-9, 5.2)), GOLD, .66, .3); f.stroke(B((-9, 4.6), (6, 4.6)), GOLD[3], .5); f.slab(B((-6, 1.4), (-3.6, 1.4), (-3.6, 3.4), (-6, 3.4)), GOLD, .4); f.slab(B((3, 1.4), (5.2, 1.4), (5.2, 3.4), (3, 3.4)), GOLD, .4)
        f.limb([S(12, -.6), S(6, 0), S(0, .2)], (4.2, 3.4, 3.2), BOOT, lo + .06, n=20); f.form(B((-10, 2), (-9.6, -1), (-5, -3), (0, -3.6), (3.6, -1.6), (4, 2, 1)), BOOT, 3, lo + .10); [f.stroke([S(9 - 3 * z, -2.4), S(7.6 - 3 * z, .6)], FURS[2], .45) for z in range(3)]
        f.form([S(10.4, -4.8), S(10, 5), S(14.6, 5.4), S(15, -5)], FURS, 2, lo + .06, .5, 2)
    def arm(s0, e, w, lo, far):                                    # a sleeve puffed at the shoulder and tight at the wrist: one shape
        S, E, W_ = s0, O(e), O(w); d1 = (E[0] - S[0], E[1] - S[1]); m1 = math.hypot(*d1) or 1; d1 = (d1[0] / m1, d1[1] / m1); d2 = (W_[0] - E[0], W_[1] - E[1]); m2 = math.hypot(*d2) or 1; d2 = (d2[0] / m2, d2[1] / m2); a = lambda u, v: (S[0] + d1[0] * u - d1[1] * v, S[1] + d1[1] * u + d1[0] * v); b = lambda u, v: (W_[0] - d2[0] * u - d2[1] * v, W_[1] - d2[1] * u + d2[0] * v)
        q = p['fing']; [f.limb([b(1, v), b(-4, v * 1.3), b(-7.6 + abs(v) * .6, v * 1.7 + g)], (1.7, 1.2, .7), SKIN, lo + .08, n=14, line=SKIN[1]) for v, g in ((-1.5, -1.4 - q), (.2, .4), (1.6, 2.4 + q))]
        f.limb([S, a(m1 * .5, 0), E, b(m2 * .5, .4), b(1, 0)], (4.6, 4.4, 3.8, 3.2, 2.4), VELVET, lo + .04, n=44); f.form([a(-3, -4), a(3, -7.4), a(m1 * .62, -5.6), a(m1 * .74, 0), a(m1 * .6, 5.4), a(3, 6.8), a(-3, 4)], VELVET, 5, lo + .08); f.stroke([a(1, -3), a(m1 * .4, -2.4), a(m1 * .66, -1)], VELVET[1], .7); f.stroke([a(1, 2.6), a(m1 * .4, 2.6), a(m1 * .66, 1)], VELVET[1], .6)
        f.form([b(-.6, -3.4), b(-.6, 3.4), b(3.6, 3.8), b(3.6, -3.8)], FURS, 2, lo + .10, .5, 4)
    # what flies behind her: the tail of the scarf and the plait
    sx, sy = p['sc']; m = math.hypot(sx, sy) or 1; u_ = (sx / m, sy / m); wv = lambda k, a: a * math.sin(ph * tau - k * 1.7)
    def tail(o, k0, r, w, lo): pts = [(o[0] + sx * k / 5 - u_[1] * wv(k + k0, 1.1 * k), o[1] + sy * k / 5 + u_[0] * wv(k + k0, 1.1 * k) + .22 * k * k) for k in range(6)]; f.limb(pts, w, r, lo, lambda q, d: -.22 * ((q * 9) % 1 > .72), n=60); return pts
    hd0 = O(p['head'][:2]); q = (nk[0] + 3, nk[1] - 2); t2 = tail((q[0], q[1] + 2), .8, SCARF, (2.4, 2.8, 3.2, 3.2, 3.4), -.16); t1 = tail(q, 0, SCARF, (2.6, 3.2, 3.6, 3.8, 4.), .06)
    for pts in (t2, t1): e_, b_ = pts[-1], pts[-2]; d = math.hypot(e_[0] - b_[0], e_[1] - b_[1]) or 1; g = ((e_[0] - b_[0]) / d, (e_[1] - b_[1]) / d); [f.stroke([(e_[0] + g[0] * 2 - g[1] * v, e_[1] + g[1] * 2 + g[0] * v), (e_[0] + g[0] * 7 - g[1] * v * 1.3, e_[1] + g[1] * 7 + g[0] * v * 1.3)], SCARF[2], .7, np.ones((H, W), bool)) for v in (-2.6, 0, 2.6)]
    arm(T((.93, 3))[0], p['e2'], p['w2'], -.18, True); leg((hip[0] + 1.5, hip[1]), p['k2'], p['f2'], -.10)
    # the ice she fell through: a broken plate round her waist
    da, dt = p['disc']; c, s = math.cos(da), math.sin(da); ce = T((.10, 0))[0] if not p['lid'] else (CX + p['x'] + p['hip'][0], GROUND - 5.); R_ = (31, 25, 29, 23, 30, 26, 32, 24, 28, 24, 31, 26); D = lambda r, a, z=0.: (ce[0] + r * math.cos(a) * c - r * dt * math.sin(a) * s - z * s, ce[1] + r * math.cos(a) * s + r * dt * math.sin(a) * c + z * c)
    A_ = [k * tau / 12 + .16 * math.sin(k * 2.3) for k in range(12)]
    def plate(front):
        ks = list(range(0, 7)) if front else list(range(6, 13)); rim = [D(R_[k % 12], A_[k % 12] + (tau if k == 12 else 0)) for k in ks]; inn = [D(6.4, A_[k % 12] + (tau if k == 12 else 0)) for k in ks[::-1]]
        if front: low = [D(R_[k % 12] - 1, A_[k % 12], 4.4) for k in ks[::-1]]; f.slab(rim + low, LAKE, .30, .2); [f.stroke([rim[k], low[len(low) - 1 - k]], LAKE[0], .5) for k in range(1, 6)]
        m_ = f.slab(rim + inn, LAKE, .80 if front else .58, .22 * (1 if front else -1)); f.flat(m_ & (noise(X * .16 + 3, Y * .42, 12) > .66), LAKE[2]); f.stroke(rim, LAKE[4], .7)
        for k in (1, 3, 4) if front else (8, 10): f.stroke([D(R_[k % 12] - 1, A_[k % 12]), D(R_[k % 12] * .66, A_[k % 12] + .16), D(R_[k % 12] * .42, A_[k % 12] + .02)], LAKE[1], .6)
        if front:
            for k, z in ((1, 6), (2, 9), (3, 5), (4, 8), (5, 5)): q_ = D(R_[k] - 1.6, A_[k], 3.6); f.slab([(q_[0] - 1.5, q_[1]), (q_[0] + 1.5, q_[1]), (q_[0] + .2, q_[1] + z)], LAKE, .82, .4)
    plate(False)
    leg((hip[0] - .6, hip[1] + 1), p['k'], p['f'], .06)
    # skirt: short, full, trimmed with white fur
    g, ln, op = p['sk']; hem = [(hip[0] + math.cos(g + op * v) * ln * (1.02 + .06 * math.sin(v * 9 + ph * tau)), hip[1] + math.sin(g + op * v) * ln * (1.02 + .06 * math.sin(v * 9 + ph * tau + 1))) for v in (1., .66, .33, 0, -.33, -.66, -1.)]
    f.form(T((.16, 5.4), (.02, 6.6)) + [(hip[0] + (hem[0][0] - hip[0]) * .55 + n[0] * 3, hip[1] + (hem[0][1] - hip[1]) * .55 + n[1] * 3)] + hem + [(hip[0] + (hem[-1][0] - hip[0]) * .5 - n[0] * 4, hip[1] + (hem[-1][1] - hip[1]) * .5 - n[1] * 4)] + T((.02, -6.4), (.16, -5)), VELVET, 8, .0); [f.stroke([(hip[0] + (h_[0] - hip[0]) * .36, hip[1] + (h_[1] - hip[1]) * .36), (hip[0] + (h_[0] - hip[0]) * .7, hip[1] + (h_[1] - hip[1]) * .7), h_], VELVET[1], .8) for h_ in hem[1:-1]]
    f.limb(hem, (3.2, 3.4, 3.6, 3.6, 3.4, 3.2), FURS, .06, lambda q_, d: .5 * (noise(q_ * 34, d * 3, 6) - .5), n=50)
    # bodice: buttoned to the chin, narrow at the waist
    f.form(T((.0, 5.4), (.24, 4.6), (.50, 7.4), (.74, 8.6), (.94, 5.4), (1.04, 0), (.96, -5.4), (.66, -6.4), (.26, -5), (.0, -5.8)), VELVET, 6, .10); f.stroke(T((.08, 2.4), (.4, 4), (.74, 5), (.98, 3)), VELVET[0], .7); [f.flat(np.hypot(X - z[0], Y - z[1]) < 1.05, GOLD[2]) for z in T((.16, 3.6), (.34, 4.8), (.52, 6), (.70, 6.4))]; f.stroke(T((.2, -1.6), (.5, -.6), (.8, 0)), VELVET[1], .6); f.stroke(T((.28, -4), (.6, -4.8), (.86, -4)), VELVET[4], .5)
    plate(True)
    # neck, scarf round it, and the head
    r = p['head'][2]; hd = about((-20, -73), r, (hd0[0] + 20, hd0[1] + 73), 1.1); N = lambda *Q: [hd(z) for z in Q]
    bx, by = p['br']; q = N((-11, -70))[0]; B = [(q[0] + bx * k / 4 + 1.1 * k * math.sin(ph * tau - k * 1.3 - .8) * .5, q[1] + by * k / 4 + .5 * k * k + .8 * k * math.sin(ph * tau - k * 1.3)) for k in range(5)]; f.limb(B, (3.4, 3.2, 3., 2.4, 1.8), HAIR, .06, lambda z, d: -.26 * ((z * 7) % 1 > .7), n=50); f.orb(B[3][0] * .4 + B[4][0] * .6, B[3][1] * .4 + B[4][1] * .6, 2.4, 2.2, SCARF, .2)
    f.limb([T((.94, 0))[0], ((nk[0] + hd0[0]) / 2 + 1, (nk[1] + hd0[1]) / 2 + 1), N((-17, -70))[0]], (3.6, 3.2, 3.4), SKIN, -.18, n=16)
    h = f.form(N((-27, -80), (-20, -83), (-12, -80), (-10, -73), (-13, -67), (-19, -63.6), (-24, -64.6), (-27.6, -68), (-28.4, -74)), SKIN, 8, .10); f.form(N((-28, -75), (-31, -71.8), (-30, -70), (-27, -70.4)), SKIN, 2, .16)
    q = N((-15.4, -69.4))[0]; f.flat((np.hypot((X - q[0]) / 2.8, (Y - q[1]) / 1.8) < 1) & h, SCARF[3]); q = N((-26.4, -69))[0]; f.flat((np.hypot((X - q[0]) / 1.5, (Y - q[1]) / 1.4) < 1) & h, SCARF[3])
    for (u, v), w_, sl in (((-25.2, -74.2), 1.9, .1), ((-17.6, -74.2), 2.7, -.1)):
        q = N((u, v))[0]; f.flat((np.hypot((X - q[0]) / (w_ + .9), (Y - q[1]) / 3.5) < 1) & h, SKIN[0] if p['eye'] > .1 else SKIN[1])
        if p['eye'] > .1: f.glow(np.where((np.hypot((X - q[0] + .5) / (w_ - .4), (Y - q[1]) / (2.5 * min(1.15, p['eye']))) < 1) & h, 1.25 - np.hypot(X - q[0] + .5, Y - q[1]) / 5, 0), FROST)
        else: f.stroke(N((u - w_, v), (u, v + 1.4), (u + w_, v)), SKIN[0], .6)
        f.stroke(N((u - 2.2, v - 4.6), (u, v - 5.4), (u + 2.6, v - 4.4)), HAIR[1], .7)
    k = p['smile']; f.stroke(N((-26, -66.8 - .6 * k), (-23, -66 + .5 * k), (-19.6, -67.2 - 1.2 * k)), SCARF[1], .85)
    if k < 0: q = N((-23, -65.4))[0]; f.flat((np.hypot((X - q[0]) / 2.2, (Y - q[1]) / (1.4 - 1.4 * k)) < 1) & h, SCARF[0])
    # a fringe that froze wet, and the hat
    f.form(N((-28.6, -78), (-29.4, -73, 1), (-26, -77), (-24.4, -74.6, 1), (-20, -78.4), (-13, -76), (-11, -68, 1), (-8.4, -74), (-10, -82), (-20, -85)), HAIR, 3, .08); f.stroke(N((-26, -80), (-18, -80), (-11, -75)), HAIR[1], .6)
    def hat(N):
        f.form(N((-30, -81), (-29.6, -88), (-24, -91.6), (-14, -92), (-7.6, -87.4), (-7.4, -80), (-12, -78.4), (-20, -80), (-26, -79)), FURS, 6, .06, .5, 7); [f.stroke(N((a_, b_), (a_ + 1.6, b_ + 2.4)), FURS[1], .6) for a_, b_ in ((-25, -88), (-20, -86), (-15, -90), (-12, -84), (-23, -83), (-17, -82.6))]; q = N((-27, -86))[0]; f.orb(q[0], q[1], 2.6, 2.4, GOLD, .14); f.flat(np.hypot(X - q[0], Y - q[1]) < .9, SCARF[2])
    if p['hat'] is None: hat(N)
    f.limb([N((-26, -64))[0], ((N((-20, -61))[0][0] + nk[0]) / 2 - 1, (N((-20, -61))[0][1] + nk[1]) / 2 + 2), (nk[0] + 4, nk[1] - 3)], (2.8, 4.2, 3.6), SCARF, .10, lambda q_, d: -.2 * ((q_ * 5) % 1 > .74), n=26)
    s1 = T((.86, 1.5))[0]
    if p['hide']:
        q = N((-15, -66))[0]; arm(s1, p['e'], (q[0] - CX - p['x'], q[1] - GROUND + p['y'] - p['sink']), .06, False); f.form(N((-11, -68), (-16, -66), (-20, -69), (-21, -74), (-18, -78), (-13, -77), (-10.4, -73)), SKIN, 4, .10)
        for v, u in ((-78.4, -26), (-75.6, -29.4), (-72.8, -29.8), (-70.2, -27.6)): f.limb(N((-15, -73 + (v + 73) * .7), ((u - 15) / 2, v + .2), (u, v + .8)), (1.7, 1.6, 1.2), SKIN, .16, n=20, line=SKIN[0])
    else: arm(s1, p['e'], p['w'], .06, False)
    if p['sink'] > 0: cut = Y > GROUND - 3.4 + 2.2 * np.sqrt(np.clip(1 - ((X - CX - p['x'] + 2) / 34) ** 2, 0, 1)); f.solid &= ~cut; f.lit &= ~cut
    if p['lid']: plate(True)
    if p['hole'] > 0: d = ((X - CX - p['x'] - 2) / (33 * p['hole'])) ** 2 + ((Y - GROUND + 1.6) / 4.4) ** 2; m_ = (d < 1) & ~f.solid; f.ink(m_, WATER + LAKE[1:2], .2 + .75 * noise(X * .12 + ph * 3, Y * .9, 4) * (d > .3)); f.norim |= m_
    if p['hat'] is not None: z = p['hat']; ho = about((-19, -80), z[2], (CX + z[0] + 19, GROUND + z[1] + 80)); hat(lambda *Q: [ho(q_) for q_ in Q])
    f.p = p; f.T = T; f.N = N; f.foot = O(p['f'][:2]); f.foot2 = O(p['f2'][:2]); return f
def idle(i):
    t, b, l, l2, l3 = sway(i)                                      # a seesaw on one blade: the head goes down as the skate goes up, and all she wears comes after
    return figure(ph=t * 2, x=3.4 * l, hip=(5 - .5 * l, -44 - .5 * b), neck=(-13 - 1. * l, -62 + 2.2 * l), head=(-20 - 1.4 * l, -73 + 2.8 * l2, -.10 - .06 * l2), k=(1 - .5 * l, -24), k2=(25 + .4 * l, -51 - 1.8 * l), f2=(43 - .4 * l, -62 - 4.4 * l, 2.92 + .10 * l), e=(-27 - .6 * l2, -57 + 2. * l2), w=(-41 - .6 * l2, -64 + 3.6 * l3), e2=(5, -77 + 1.6 * l2), w2=(15 + 1.2 * l3, -90 + 2. * l3),
        sk=(.92 - .05 * l2, 19.5, 1.02 + .03 * l3), disc=(-.62 - .06 * l3, .34 + .02 * l2), sc=(44, -10 + 5 * l2), br=(20, 4 + 3 * l3), fing=.7 * l3, eye={17: .5, 18: 0., 19: .5}.get(i, .9))
AT = steps(BASE, None,
    dict(ph=.2, x=4, hip=(7, -41), neck=(-5, -63), head=(-10, -75, .02), k=(-1, -23), k2=(20, -30), f2=(32, -15, -2.5), e=(-19, -50), w=(-10, -40), e2=(12, -70), w2=(28, -72), sk=(1.2, 19, 1.02), disc=(-.34, .32), sc=(38, 6), br=(14, 10), smile=.2, eye=.7),
    dict(ph=.35, x=9, hip=(12, -31), neck=(5, -54), head=(1, -66, .10), k=(-5, -23), f=(0, -5.4, 0), k2=(24, -20), f2=(38, -9, -2.7), e=(-6, -40), w=(9, -36), e2=(20, -56), w2=(36, -54), sk=(1.3, 19, 1.05), disc=(-.20, .32), sc=(24, 16), br=(8, 14), smile=-.2, eye=.6),
    dict(ph=.5, x=12, hip=(15, -27), neck=(12, -50), head=(9, -62, .20), k=(-4, -22), k2=(27, -17), f2=(43, -7, -2.8), e=(2, -36), w=(18, -30), e2=(28, -53), w2=(43, -47), disc=(-.08, .32), sc=(12, 20), br=(2, 15), eye=.8),
    dict(ph=.75, x=-24, y=20, hip=(2, -42), neck=(4, -64), head=(-1, -76, .12), k=(-12, -40), f=(-6, -22, .1), k2=(-6, -30), f2=(4, -14, -.6), e=(-14, -54), w=(3, -60), e2=(-2, -56), w2=(12, -62), sk=(1.57, 20, 1.35), disc=(.06, .26), sc=(38, -14), br=(24, -6), smile=.4, eye=1.),
    dict(ph=1.0, x=-34, y=0, hip=(4, -35), neck=(22, -50), head=(26, -62, .40), k=(-16, -46), f=(-41, -56, .95), k2=(8, -20), f2=(4, -5.4, .0), e=(30, -38), w=(46, -41), e2=(12, -62), w2=(0, -75), sk=(2.6, 19, 1.0), disc=(.72, .34), sc=(38, 14), br=(18, 10), smile=-1., eye=1.1),
    dict(ph=1.1, x=-36, hip=(4, -36), neck=(20, -53), head=(23, -65, .30), k=(-13, -54), f=(-32, -72, 1.2), e=(29, -42), w=(45, -48), w2=(-4, -72), sk=(2.8, 19, 1.0), disc=(.62, .34), sc=(40, 4), br=(18, 2), smile=.4),
    dict(ph=1.2, x=-27, hip=(4, -41), neck=(8, -63), head=(5, -75, .10), k=(-14, -36), f=(-26, -20, .3), k2=(8, -23), f2=(4, -5.4, 0), e=(20, -50), w=(34, -56), e2=(-6, -72), w2=(-20, -78), sk=(1.8, 19.5, 1.1), disc=(.12, .30), sc=(40, -8), br=(20, 0), smile=.6, eye=.9),
    dict(ph=1.4, x=-14, hip=(4, -43), neck=(-3, -64), head=(-8, -76, .0), k=(-3, -24), f=(-6, -5.4, 0), k2=(16, -30), f2=(28, -17, -2.6), e=(-14, -52), w=(-26, -48), e2=(8, -74), w2=(20, -84), sk=(1.3, 19.5, 1.04), disc=(-.26, .32)),
    dict(ph=1.7, x=-4, hip=(5, -44), neck=(-10, -63), head=(-17, -74, -.06), k=(0, -24), f=(-3, -5.4, 0), k2=(24, -45), f2=(41, -50, 3.05), e=(-24, -56), w=(-37, -60), e2=(6, -76), w2=(16, -88), sk=(1., 19.5, 1.02), disc=(-.52, .34), sc=(44, -10)))
def groove(f, pts, k, w=1.):                                       # what the blade writes on the ice
    m, _, u, d = tube(pts, (w, w), 60); f.glow(np.where(m & ~f.solid & (Y < GROUND + 1), k * (1.05 - .4 * d), 0), FROST)
def attack(i):
    f = idle(0) if i == 0 else figure(**AT[i])
    if i == 4:
        q = f.p['hip']; o = (CX + f.p['x'] + q[0], GROUND - f.p['y'] + q[1])
        for z, R in ((-22, 27), (-6, 36), (10, 30)): sweep(f, o[0], o[1] + z, R, 6.0, 2.6, 4, .9, FROST, .26)
    if i in (5, 6):
        sweep(f, CX - 30, GROUND - 36, 62 if i == 5 else 58, 1.75 if i == 5 else 2.6, 3.75 if i == 5 else 4.1, 17 if i == 5 else 9, 1. if i == 5 else .6, FROST)
        if i == 5: f.glow(blast(CX - 86, GROUND - 58, 14, 1., 3) * (~f.solid), FROST)
        sparks(f, [(CX - 84 - (6 + 7 * (k % 3)) * math.cos(k * .8 - 1.2), GROUND - 56 + (12 + 5 * (k % 4)) * math.sin(k * .8 - 1.2) + 5 * (i - 5), 1.2) for k in range(7)], FROST)
    if i == 7: dust(f, CX - 22, GROUND - 1, 5, 18, .7, 2, LAKE[1:])
    return f
BACK = dict(hip=(5, -44), neck=(9, -67), head=(5, -79, .12), k=(6, -25), f=(4, -5.4, 0), k2=(-9, -32), f2=(-24, -17, .35), hide=1., e=(-7, -56), e2=(23, -70), w2=(39, -66), sk=(1.7, 19.5, 1.08), disc=(.14, .30), sc=(-30, 14), br=(-6, 16), smile=.8)
CT = steps(BASE, None,
    dict(ph=.2, hip=(5, -43), neck=(-5, -65), head=(-11, -77, 0.), k2=(18, -32), f2=(28, -16, -2.6), e=(-20, -56), w=(-26, -70), e2=(10, -72), w2=(24, -78), sk=(1.3, 19.5, 1.04), disc=(-.3, .32), sc=(30, 8), br=(12, 10), smile=.2),
    dict(ph=.4, x=2, hip=(4, -45), neck=(2, -68), head=(-3, -80, .04), k=(2, -25), f=(0, -5.4, 0), k2=(6, -26), f2=(7, -6, 0.), hide=1., e=(-14, -58), e2=(16, -66), w2=(30, -58), sk=(1.57, 19.5, 1.05), disc=(0, .30), sc=(12, 20), br=(4, 15), smile=.8),
    dict(BACK, ph=.6, x=8), dict(ph=.8, x=17, f2=(-27, -20, .45), k2=(-10, -34), neck=(11, -66), head=(8, -78, .16), sc=(-36, 6), w2=(40, -70), fing=.8), dict(ph=1., x=26, sc=(-40, 2), w2=(40, -64), fing=-.4), dict(ph=1.2, x=33, sc=(-38, 6), w2=(40, -69), fing=.8, neck=(10, -67)), dict(ph=1.4, x=38, f2=(-24, -16, .3), k2=(-9, -31), sc=(-28, 14), w2=(39, -65), neck=(8, -67), head=(4, -79, .08)),
    dict(ph=1.6, x=40, k2=(-3, -27), f2=(-8, -6, 0.), hip=(4, -44), neck=(4, -67), head=(0, -79, 0.), sc=(-10, 20), br=(2, 16), disc=(0, .3), sk=(1.57, 19.5, 1.05), e2=(18, -62), w2=(30, -52)),
    dict(ph=1.75, x=32, hide=0., e=(-13, -56), w=(-24, -72), neck=(-2, -66), head=(-7, -78, -.04), k=(1, -24), f=(-1, -5.4, 0), k2=(16, -30), f2=(26, -15, -2.5), sc=(26, 8), br=(12, 12), sk=(1.3, 19.5, 1.04), disc=(-.2, .32), eye=1.),
    dict(ph=1.9, x=14, hip=(5, -44), neck=(-9, -63), head=(-16, -75, -.06), k2=(24, -44), f2=(41, -50, 3.05), e=(-24, -56), w=(-37, -62), e2=(6, -76), w2=(17, -87), sk=(1., 19.5, 1.02), disc=(-.5, .34), sc=(46, -4), br=(20, 4), eye=.9), None)
def cast(i):
    if i in (0, 11): return idle(0)
    f = figure(**CT[i]); z = min(1., max(0., (i - 2) / 3.)); out = 1. if i < 8 else {8: .8, 9: .5, 10: .22}[i]; x1 = CX + max(CT[k]['x'] for k in range(1, i + 1))
    if i >= 3:                                                     # the eight she draws going back, and the ice that stands up from it
        x0 = CX - 30; m = (x0 + x1) / 2; hw = (x1 - x0) / 2; groove(f, [(m + hw * math.sin(a), GROUND - 1.6 + 1.9 * math.sin(2 * a)) for a in np.linspace(0, tau, 25)], .8 * out)
        for k, (u, L, w) in enumerate(((-52, 20, 5), (-43, 36, 6), (-33, 48, 7), (-22, 34, 6), (-13, 18, 5))):
            h_ = L * min(1., max(0., z * 1.5 - .12 * k)) * out ** .5
            if h_ > 3: q = (CX + u, GROUND + .5); a = (u + 33) * .012; t_ = (q[0] + h_ * math.sin(a), q[1] - h_); g = poly([(q[0] - w, q[1]), (t_[0] - w * .6, t_[1] + h_ * .22), t_, (t_[0] + w * .55, t_[1] + h_ * .3), (q[0] + w, q[1])]) & ~f.solid; f.glow(np.where(g, (.42 + .30 * (X < q[0] + (t_[0] - q[0]) * (q[1] - Y) / max(1, h_)) + .3 * np.clip((q[1] - Y) / 48, 0, 1)) * out, 0), FROST)
        sparks(f, [(CX - 60 + 62 * ((j * .37) % 1), GROUND - 10 - 50 * ((j * .29 + i * .12) % 1), .8 + .5 * (j % 2)) for j in range(8)], FROST)
    return f
HT = steps(BASE,
    dict(ph=.1, x=8, hip=(8, -44), neck=(12, -67), head=(15, -79, .38), k=(3, -24), f=(-4, -5.4, .25), k2=(-6, -36), f2=(-22, -26, .7), e=(-6, -74), w=(-14, -90), e2=(28, -70), w2=(40, -82), sk=(1.7, 19.5, 1.15), disc=(.4, .32), sc=(-26, -14), br=(-10, -4), smile=-1., eye=0.),
    dict(ph=.3, x=14, hip=(9, -43), neck=(17, -65), head=(22, -76, .55), f=(-8, -6, .4), k2=(-10, -40), f2=(-28, -34, .9), e=(0, -78), w=(-4, -95), e2=(34, -66), w2=(48, -74), disc=(.55, .34), sc=(-30, -4), br=(-14, 6)),
    dict(ph=.5, x=14, hip=(4, -42), neck=(-7, -61), head=(-14, -72, -.2), k=(-4, -23), f=(-1, -5.4, 0), k2=(16, -32), f2=(30, -22, -2.7), e=(-22, -68), w=(-34, -80), e2=(6, -76), w2=(20, -86), sk=(1.1, 19.5, 1.05), disc=(-.6, .34), sc=(30, 10), br=(12, 10), eye=1.1, smile=-.6),
    dict(ph=.7, x=10, hip=(6, -43), neck=(3, -65), head=(0, -77, .12), k=(1, -24), k2=(14, -26), f2=(20, -10, -2.2), e=(-13, -64), w=(-28, -58), e2=(18, -72), w2=(32, -66), sk=(1.5, 19.5, 1.05), disc=(-.1, .32), sc=(22, 14), br=(8, 14), eye=.9, smile=0.),
    dict(ph=.85, x=4, hip=(5, -44), neck=(-9, -63), head=(-15, -75, -.04), k2=(22, -42), f2=(38, -44, -3.1), e=(-23, -56), w=(-37, -58), e2=(7, -76), w2=(18, -87), sk=(1.05, 19.5, 1.02), disc=(-.46, .34), sc=(40, 0), br=(18, 6), smile=.5), None)
def hurt(i): return idle(0) if i in (5, 6) else figure(**(HT[i] if i < 4 else HT[4]))
STAND = dict(hip=(4, -45), neck=(2, -68), head=(-3, -80, .02), k=(0, -25), f=(-4, -5.4, 0), k2=(9, -25), f2=(10, -5.4, 0), e=(-15, -60), w=(-28, -54), e2=(17, -62), w2=(30, -54), sk=(1.57, 19.5, 1.05), disc=(0, .30), sc=(14, 20), br=(6, 16))
DT = steps(BASE, dict(HT[0]), dict(HT[1]), dict(STAND, ph=.5, x=12, eye=1., smile=.2, disc=(.1, .3)), dict(ph=.6, head=(-4, -77, -.22), eye=.7, smile=0., disc=(-.06, .3), w=(-26, -50)),
    dict(ph=.7, sink=11, head=(-3, -81, .06), hole=.8, eye=1.15, smile=-1., e=(-18, -72), w=(-30, -84), e2=(20, -76), w2=(32, -88), disc=(.12, .3), sc=(12, -26), br=(8, -14)), dict(ph=.8, sink=30, hole=1., sc=(8, -34), br=(6, -22), w=(-26, -90), w2=(28, -92)),
    dict(ph=.9, sink=40, lid=1, hole=1.12, eye=.55, smile=-.05, head=(-2, -78, .0), e=(-20, -56), w=(-8, -52), e2=(20, -58), w2=(6, -52), sc=(22, 10), br=(10, 10)), dict(ph=1., head=(-4, -78, -.08), eye=.5), dict(ph=1.1, sink=64, eye=.9, smile=.5, e=(-10, -84), w=(-14, -100), e2=(14, -84), w2=(18, -100), hat=(1, -22, .1), sc=(12, 4)), dict(ph=1.2, sink=88, w=(-12, -106), w2=(15, -103), hat=(3, -14, .14), eye=0.), dict(ph=1.3, sink=125, hat=(3, -10.4, .10)))
def death(i):
    p = DT[min(i, len(DT) - 1)]; f = figure(**p); x = CX + p['x']
    if i in (3, 4):
        for k, (a, L) in enumerate(((-.1, 34), (.5, 22), (2.7, 22), (3.3, 40), (1.2, 12), (1.9, 12))): groove(f, [(x + 2, GROUND - 1), (x + 2 + L * .4 * math.cos(a), GROUND - 1.6 + 2 * math.sin(k * 2.)), (x + 2 + L * (1 if i == 3 else 1.2) * math.cos(a), GROUND - .6)], 1., .9)
    if i in (4, 5, 8, 9): sparks(f, [(x + 2 + (14 + 5 * (k % 4)) * math.cos(-.25 - k * .37), GROUND - 4 + (14 + 6 * (k % 3)) * math.sin(-.25 - k * .37), 1.3) for k in range(8)], FROST); dust(f, x + 2, GROUND - 2, 6, 24, .7, i, LAKE[1:])
    f.gone = {11: .10, 12: .27, 13: .47, 14: .68, 15: .90, 16: 9}.get(i, 0); return f
CLIPS = dict(idle=(idle, 24), attack=(attack, 10), cast=(cast, 12), hurt=(hurt, 7), death=(death, 17)); STRIKES = dict(attack=[5]); VOICE, LIGHT, BITS = 'frostwisp', FROST, VELVET
