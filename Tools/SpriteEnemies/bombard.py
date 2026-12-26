"""Bombarda Viviente: a siege gun that learnt to walk. It eats what is thrown at it and gives it back."""
from kit import *
BRONZE = ramp('1c1420', '40293a', '70463c', 'a56f42', 'd6a457', 'f5d98c', 'fffbdc'); IRON = ramp('121019', '2b2938', '4b4c60', '7b8096', 'b4bdcc', 'e9f1f6'); ROPE = ramp('241823', '5a3f3a', '9a7550', 'd3b37c'); TOOTH = ramp('6b5660', 'b7a48c', 'efe2bd', 'fffdf0')
PALETTE = BRONZE + IRON + ROPE + TOOTH
#  barrel: breech (x, y), angle (radians, pi = level to the left, larger = muzzle up), length; bulge: where along it and how much
BASE = dict(x=0, y=0, br=(11, -31), ang=.42, L=45., legF=[(-2, -20), (-13, -17), (-8, -7), (-13, 0)], legB=[(13, -20), (21, -16), (17, -7), (22, 0)], clawF=1., gape=.35, eyes=1., inner=.55, bulge=(0., 0.), fuse=[(8, -4), (13, -10), (11, -17), (15, -22)], burn=1., t=0., ball=None, crack=0., bits=(), legs=True, swell=1.)
def figure(**kw):
    p = dict(BASE); p.update(kw); f = Fig(); ox, oy = CX + p['x'], GROUND - p['y']; at = lambda q: (ox + q[0], min(GROUND + .5, oy + q[1])); bx, by = at(p['br']); an = math.pi + p['ang']; c, s = math.cos(an), math.sin(an); L = p['L']; g = p['gape']
    a, b = (X - bx) * c + (Y - by) * s, (X - bx) * s - (Y - by) * c                # along the barrel; across it (up is negative)
    b = np.where(True, -b, b) if s > 0 and c > 0 else b
    def scrap():
        for x, y, r, k in p['bits']: m = poly([(ox + x + math.cos(k + z) * r * (1 if j % 2 else .7), min(GROUND + 1.5, oy + y + math.sin(k + z) * r)) for j, z in enumerate((0, 1.3, 2.4, 3.9, 5.1))]); f.part(m, BRONZE, .55 - (Y - oy - y) * .06 - (X - ox - x) * .04)
    if p.get('gone'): scrap(); f.top = 0; f.p = p; f.muzzle = (bx, by, an); return f
    def leg(P, lo):
        P = [at(q) for q in P]; m, v, q, _ = tube(P, (6.4, 5.2, 4., 3.4)); f.part(m, IRON, v * .92 + lo); f.ink(m & (np.abs(q - .36) < .05), BRONZE, v + lo); k, kv, _, _ = ball(P[1][0] * .5 + P[2][0] * .5 + (-1 if lo >= 0 else 1), P[1][1] * .55 + P[2][1] * .45, 4.4); f.part(k, BRONZE, kv + lo)
        e = P[-1]
        for u, w in ((-9, 2.2), (-4, 3.6), (5.5, 2.6)): h, hv, _, _ = tube([(e[0], e[1] - 2.5), (e[0] + u * .6, e[1] - 2.2 + w * .2), (e[0] + u, e[1] + w)], (2.9, 2.3, .8), 18); f.part(h, IRON, hv + lo + .06)
    if p['legs']: leg(p['legB'], -.16)
    # the fuse: its tail
    fu = [(bx - c * 13 * 0 + x, by + y) for x, y in p['fuse']]; m, v, q, _ = tube(fu, (1.9, 1.7, 1.5, 1.3)); f.part(m, ROPE, v + .12 * np.sin(q * 46)); e = fu[-1]
    if p['burn'] > 0: f.glow(np.maximum(tongue(e[0], e[1] + 2.5, 11 * p['burn'], 3.4 * min(1.3, p['burn']), 1.5, p['t'] * 3), np.where(np.hypot(X - e[0], Y - e[1]) < 2, 1., 0)), FIRE)
    # breech, barrel, muzzle: one casting, its outline written along the axis
    q = np.clip(a / L, -.4, 1.1); w = np.interp(q, (-.32, -.24, -.12, .02, .30, .62, .80, .88, .95, 1.02), (0, 7.5, 12.4, 14.6, 13.6, 11.2, 10.8, 13.2, 14.6, 14.2)) * p['swell'] + p['bulge'][1] * np.exp(-((q - p['bulge'][0]) / .16) ** 2); body = (np.abs(b) < w) & (a > -L * .32) & (a < L * 1.02); u = np.clip(b / np.maximum(w, 1), -1, 1); nz = np.sqrt(1 - u * u); nx, ny = -s * -u, c * u
    up = np.array([-s, c]); up = up if up[1] < 0 else -up; side = u if (up[0] * (-s) + up[1] * c) * 1 > 0 else -u                 # side: -1 on the upper flank
    v = .27 + .52 * (side * -.62 + nz * .50) + .10 * (noise(a * .16, b * .2, 5) - .5) + .10 * (np.abs(side + .52) < .07); f.part(body, BRONZE, v)
    for k, wd in ((-.10, .035), (.20, .03), (.52, .03), (.86, .035)):
        z = np.abs(q - k) < wd; f.ink(body & z, BRONZE, v + .20); f.ink(body & (np.abs(q - k - wd - .012) < .014), BRONZE, v * .35); r = body & z & (np.abs((np.arcsin(u) * 3.2) % 1 - .5) < .2); f.ink(r, IRON, v + .1)
    kb, kv, _, _ = ball(bx - c * L * .33, by - s * L * .33, 4.6); f.part(kb, BRONZE, kv + .04)
    # the face: two ports lit from inside, over the muzzle
    o = p['eyes']
    for k, wd in ((.60, .062), (.735, .058)):
        e = body & (np.abs(q - k) < wd) & (np.abs(side + .34 + (q - k) * 1.2) < .24 * o); br = body & (np.abs(q - k) < wd + .025) & (np.abs(side + .40 + (q - k) * 1.2) < .36); f.ink(br & ~e, BRONZE, v * .30); f.flat(e, (20, 9, 14)); f.glow(np.where(e, (.5 + .6 * o) * (1.1 - np.abs(q - k) / wd * .6), 0), FIRE)
    mx, my_ = bx + c * L * 1.0, by + s * L * 1.0; R = 14.4 * p['swell'] + p['bulge'][1] * math.exp(-((1 - p['bulge'][0]) / .16) ** 2); R2 = 5.2 + 3.4 * g; dA, dB = ((X - mx) * c + (Y - my_) * s) / R2, b / R; d = dA * dA + dB * dB; ring = d < 1; f.part(ring, BRONZE, .60 - side * .26 - dA * .10); hole = (dA * dA + dB * dB) < .66; f.flat(hole, (20, 9, 16)); 
    f.glow(np.where(hole, p['inner'] * (1.10 - 1.9 * d + .3 * (noise(X * .3, Y * .3 - p['t'] * 6, 3) - .5)), 0), FIRE)
    lo = 1 if c < 0 else -1
    for i in range(8):                                          # teeth round the bore
        th = tau * (i + .5) / 8; ca, sa = math.cos(th), math.sin(th); Q = lambda th, r: (mx + c * math.cos(th) * R2 * r - s * math.sin(th) * R * r, my_ + s * math.cos(th) * R2 * r + c * math.sin(th) * R * r)
        w0 = .20 + .10 * abs(ca); tm = poly([Q(th - w0, .80), Q(th + w0, .80), Q(th, .42 if i % 2 else .50)]); f.ink(tm, TOOTH, np.full((H, W), .86 + .30 * min(0, sa * lo)), .15)
    if p['crack'] > 0:
        rng = np.random.default_rng(8); hot = np.zeros((H, W))
        for i in range(int(8 * p['crack']) + 2):
            z = [(rng.uniform(-.15, .85) * L, rng.uniform(-9, 9))]
            for j in range(3): z.append((z[-1][0] + rng.uniform(-6, 6), z[-1][1] + rng.uniform(-6, 6)))
            Q = [(bx + c * i0 - s * j0, by + s * i0 + c * j0) for i0, j0 in z]
            for q0, q1 in zip(Q, Q[1:]): m, _, _, _ = tube([q0, q1], (.8, .8), 12); hot = np.maximum(hot, np.where(m & body, 1., 0))
        f.glow(hot, FIRE)
    if p['legs']: leg(p['legF'], .04)
    if p['ball']: x, y, r = p['ball']; m, v, _, _ = ball(ox + x, oy + y, r); f.part(m, IRON, v * .8)
    scrap()
    f.top = min(by, my_) - 18; f.muzzle = (mx, my_, an); f.p = p; return f
def idle(i):
    t = i / 24; b = math.sin(tau * t); l = math.sin(tau * (t - .16)); l2 = math.sin(tau * (t - .32))
    return figure(t=t, br=(11, -31 - .8 * b), ang=.42 + .035 * l, bulge=(.12, .9 + .9 * b), inner=.55 + .12 * l, fuse=[(8, -4), (13 + .6 * l, -10), (11 + 1.2 * l, -17), (15 + 2.2 * l2, -22)], burn=1 + .10 * math.sin(tau * t * 3), eyes={19: .5, 20: .12, 21: .55}.get(i, 1.), gape=.35 + .06 * l,
        legF=[(-2, -20 - .6 * b), (-13, -17 - .4 * b), (-8, -7), (-13, 0)], legB=[(13, -20 - .6 * b), (21, -16 - .3 * b), (17, -7), (22, 0)])
def attack(i):
    LF = dict(legF=[(2, -18), (-10, -16), (-4, -7), (-9, 0)], legB=[(17, -18), (28, -16), (24, -7), (29, 0)])
    P = [None, dict(t=.05, x=2, br=(12, -28.5), ang=.32, bulge=(.05, 2.6), gape=.15, inner=.3, eyes=.7, burn=1.3, fuse=[(8, -4), (14, -9), (14, -16), (19, -20)], legF=[(-1, -18), (-13, -15), (-8, -7), (-13, 0)], legB=[(14, -18), (23, -15), (18, -7), (23, 0)]), dict(t=.1, x=5, br=(13, -27), ang=.16, bulge=(.0, 5.0), gape=.05, inner=.2, eyes=.45, burn=1.5, swell=1.02, fuse=[(8, -3), (15, -7), (18, -13), (24, -15)], legF=[(0, -16), (-13, -14), (-8, -7), (-13, 0)], legB=[(15, -16), (25, -14), (19, -7), (24, 0)]), dict(t=.16, x=3, br=(12, -28), ang=.06, bulge=(.55, 5.4), gape=.8, inner=1.2, eyes=1.15, burn=1.6, fuse=[(8, -3), (15, -8), (15, -16), (20, -21)], legF=[(-1, -17), (-13, -15), (-8, -7), (-13, 0)], legB=[(14, -17), (24, -15), (18, -7), (23, 0)]),
      dict(t=.22, x=9, br=(13, -29), ang=.02, bulge=(.95, 2.4), gape=1.25, inner=1.7, eyes=1.3, burn=.7, fuse=[(8, -3), (15, -3), (20, -7), (27, -6)], **LF), dict(t=.28, x=12, br=(13, -30), ang=.10, bulge=(.95, 1.4), gape=1.2, inner=1.6, eyes=1.25, burn=.6, fuse=[(8, -4), (14, -6), (17, -12), (22, -14)], **LF), dict(t=.34, x=11, br=(13, -31), ang=.26, gape=.9, inner=1.1, eyes=1., burn=.7, fuse=[(8, -4), (13, -10), (10, -16), (14, -21)], **LF),
      dict(t=.46, x=7, br=(12, -31), ang=.40, gape=.6, inner=.8, eyes=.8, burn=.8, fuse=[(8, -4), (12, -10), (8, -17), (10, -23)], legF=[(0, -19), (-12, -17), (-6, -7), (-11, 0)], legB=[(15, -19), (25, -16), (20, -7), (25, 0)]), dict(t=.7, x=3, br=(11, -31), ang=.46, gape=.42, inner=.6, burn=.9, fuse=[(8, -4), (13, -11), (10, -18), (13, -23)])]
    if i in (0, 9): return idle(0)
    f = figure(**P[i]); x, y, a = f.muzzle
    if i == 4: f.glow(jet(x, y, a, 50, 17, .1, heat=1.25, root=.62)); f.glow(blast(x - 8, y, 17, 1.6, 3, 1.25)); b, bv, _, _ = ball(x - 40, y - 1, 5.6); f.part(b, IRON, bv * .75)
    if i == 5: f.glow(jet(x, y, a, 62, 21, .5, start=.18, heat=1.05, root=.55)); f.smoke([(x - 12, y - 15, 7, .9), (x - 25, y - 21, 6, .9), (x - 14, y + 15, 5, .8), (x - 40, y - 22, 4, .8)]); sparks(f, [(x - 34, y - 27, 1.2), (x - 48, y + 22, 1.2), (x - 58, y - 12, .8), (x - 22, y + 24, .8)])
    if i == 6: f.glow(jet(x, y, a, 64, 16, .9, start=.52, heat=.72)); f.smoke([(x - 7, y - 3, 7, 1.), (x - 17, y - 13, 9, .95), (x - 30, y - 20, 8, .9), (x - 24, y + 8, 7, .85), (x - 42, y - 24, 6, .85), (x - 12, y - 25, 5, .9)]); sparks(f, [(x - 46, y - 30, .8), (x - 60, y + 14, 1.2)])
    if i == 7: f.smoke([(x - 3, y - 7, 5, 1.), (x - 11, y - 18, 7.4, .9), (x - 26, y - 27, 7, .85), (x - 36, y - 6, 5, .8), (x - 41, y - 31, 4.6, .8)])
    if i == 8: f.smoke([(x + 1, y - 14, 3.4, .95), (x - 7, y - 28, 5, .85), (x - 24, y - 35, 4.4, .8)])
    return f
def hurt(i):
    P = [dict(t=.1, x=4, br=(13, -32), ang=.62, eyes=.3, gape=.8, inner=.4, burn=.6, fuse=[(8, -4), (10, -12), (3, -17), (-2, -24)], legF=[(1, -20), (-11, -20), (-9, -10), (-17, -5)]), dict(t=.2, x=9, br=(15, -32), ang=.80, eyes=.15, gape=1.1, inner=.3, burn=.4, crack=.35, fuse=[(8, -4), (8, -13), (0, -17), (-7, -23)], legF=[(2, -20), (-10, -23), (-12, -14), (-22, -11)], legB=[(17, -20), (27, -16), (23, -7), (28, 0)]), dict(t=.3, x=9, br=(13, -30), ang=.58, eyes=.35, gape=.8, inner=.5, burn=.6, crack=.3, fuse=[(8, -4), (14, -11), (16, -18), (23, -21)], legF=[(0, -19), (-12, -18), (-9, -8), (-15, 0)], legB=[(15, -19), (25, -16), (21, -7), (26, 0)]),
      dict(t=.45, x=6, br=(11, -29), ang=.34, eyes=.7, gape=.5, inner=.6, burn=.8, fuse=[(8, -4), (14, -9), (15, -16), (21, -20)], legF=[(-2, -18), (-13, -16), (-8, -7), (-13, 0)], legB=[(13, -18), (22, -15), (18, -7), (23, 0)]), dict(t=.6, x=3, br=(11, -30.4), ang=.38, eyes=.9, fuse=[(8, -4), (13, -10), (10, -17), (13, -23)]), dict(t=.8, x=1, br=(11, -31), ang=.42)]
    if i == 6: return idle(0)
    f = figure(**P[i])
    if i in (1, 2): sparks(f, [(CX - 20 - 6 * i, GROUND - 56 - 4 * i, 1.2), (CX - 12 - 9 * i, GROUND - 34, 1.2), (CX - 24 - 7 * i, GROUND - 44 + 5 * i, .8)])
    return f
def cast(i):                                                    # it loads itself: a ball, a gulp, and the fuse bites
    P = [None, dict(t=.05, br=(11, -30), ang=.62, gape=.5, fuse=[(8, -4), (12, -11), (8, -17), (11, -23)]), dict(t=.1, x=3, br=(10, -28), ang=.94, gape=1.1, inner=.7, eyes=1.1, ball=(-15, -97, 6), fuse=[(8, -4), (9, -12), (3, -17), (4, -23)]), dict(t=.16, x=4, br=(9, -27), ang=1.04, gape=1.25, inner=.7, eyes=1.2, ball=(-12, -84, 6), fuse=[(8, -4), (8, -12), (1, -16), (1, -23)]), dict(t=.22, x=4, br=(9, -27), ang=1.04, gape=1.2, inner=.35, eyes=1.1, bulge=(1., 1.5), ball=(-11, -70.5, 6), fuse=[(8, -4), (8, -12), (1, -16), (1, -23)]),
      dict(t=.28, x=4, br=(9, -26), ang=.92, gape=.0, inner=.1, eyes=.3, bulge=(.72, 5.4), fuse=[(8, -4), (11, -12), (6, -18), (8, -25)]), dict(t=.34, x=3, br=(10, -27), ang=.74, gape=.0, inner=.1, eyes=.4, bulge=(.38, 5.2), fuse=[(8, -4), (13, -11), (11, -18), (14, -24)], burn=1.3), dict(t=.4, x=1, br=(11, -28), ang=.52, gape=.1, inner=.3, eyes=.9, bulge=(.04, 4.6), fuse=[(8, -4), (14, -10), (15, -17), (20, -22)], burn=2.0),
      dict(t=.48, br=(11, -30), ang=.40, gape=.4, inner=.8, eyes=1.25, bulge=(-.02, 3.4), fuse=[(8, -4), (14, -10), (13, -17), (17, -23)], burn=2.2), dict(t=.58, br=(11, -30.6), ang=.38, gape=.45, inner=.75, eyes=1.15, bulge=(.02, 2.4), burn=1.7), dict(t=.78, ang=.41, gape=.4, inner=.65, bulge=(.08, 1.6), burn=1.25)]
    if i in (0, 11): return idle(0)
    f = figure(**P[i])
    if i in (7, 8, 9): e = P[i].get('fuse', BASE['fuse'])[-1]; sparks(f, [(CX + 11 + e[0] + math.cos(a + i) * 8, GROUND - 32 + e[1] - 4 + math.sin(a + i) * 7, 1.2 if a % 2 else .8) for a in range(5)])
    if i == 5: f.smoke([(f.muzzle[0] - 4, f.muzzle[1] - 9, 3.6, .9), (f.muzzle[0] + 5, f.muzzle[1] - 13, 2.8, .9)])
    return f
def death(i):
    if i < 2: return hurt(i)
    if i < 6:
        k = i - 2; P = [dict(t=.3, x=8, br=(12, -30), ang=.50, eyes=1.3, gape=.7, inner=.9, burn=2.0, crack=.35, fuse=[(8, -4), (12, -9), (13, -14), (16, -17)]), dict(t=.38, x=8, br=(12, -29), ang=.36, eyes=1.35, gape=.4, inner=1., burn=2.2, crack=.6, swell=1.08, bulge=(.1, 2.5), fuse=[(8, -4), (11, -8), (12, -11), (14, -13)]), dict(t=.46, x=7, br=(12, -28), ang=.30, eyes=1.4, gape=.2, inner=1.3, burn=2.4, crack=.85, swell=1.15, bulge=(.2, 4), fuse=[(8, -4), (10, -6), (11, -8), (12, -9)]), dict(t=.52, x=8, br=(12, -28), ang=.34, eyes=1.45, gape=.9, inner=1.8, burn=2.0, crack=1.1, swell=1.24, bulge=(.35, 6), fuse=[(8, -3), (9, -4), (10, -5), (11, -6)])]
        return figure(**P[k])
    k = i - 6; q = k + 1.; B = []
    for j in range(12): a = j * tau / 12 + .2; v = 13 + 8 * ((j * 7) % 5) * .5; y = -32 + math.sin(a) * v * (q * .55) ** .8 + 1.5 * q * q * .55; B.append((2 + math.cos(a) * v * 1.08 * (q * .55) ** .8, min(-1.5, y), 3.4 + (j * 5) % 4, a * 3 + (q * .8 if y < -1.5 else 0)))
    f = figure(x=0, gone=1, bits=B if k < 9 else B); cx, cy = CX + 2, GROUND - 33
    if k < 5:
        f.lit[:] = False; f.glow(blast(cx, cy, [28, 37, 41, 39, 33][k], [1.7, 1.25, .95, .66, .42][k], k))
        if k == 0: sparks(f, [(cx + math.cos(a) * 40, cy + math.sin(a) * 34, 1.2) for a in np.arange(0, tau, .7)])
    if k >= 1:
        S = [(math.cos(j * 2.4) * (10 + 4.2 * j % 27) * (1 + .05 * k), math.sin(j * 2.4) * (7 + 3 * j % 18) - 2.6 * k, [0, 6, 10, 13, 13.5, 12.5, 11, 9, 6.6, 4, 2, 0][k] * (1 - .05 * (j % 4))) for j in range(9)]; hot = f.lit.copy(); lt = f.light.copy(); f.smoke([(cx + x, min(GROUND - 2, cy + y), r, .95 - .04 * k) for x, y, r in S], over=k > 3, seed=k)
        if k <= 3: f.lit = hot; f.light = lt
    f.gone = {12: .06, 13: .22, 14: .46, 15: .74, 16: 9}.get(i, 0); return f
CLIPS = dict(idle=(idle, 24), attack=(attack, 10), cast=(cast, 12), hurt=(hurt, 7), death=(death, 17)); STRIKES = dict(attack=[4])
