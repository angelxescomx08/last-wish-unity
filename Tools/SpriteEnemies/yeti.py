"""Yeti Tímido: every blurred photograph of him is blurred because he asked for it. Two hands is not enough to hide the rest."""
import kit; CANVAS = (300, 170, 182, 146); kit.canvas(*CANVAS)
from kit import *
HAIR = ramp('10243c', '1b4a62', '2a8090', '55b8b0', '9ce4d0', 'e4fff0'); SKIN = ramp('2a1238', '563064', '8a5492', 'bc84b4', 'e8bcd4'); BLUSH = ramp('5c1a3c', 'b8406a', 'f4809a', 'ffc4c8'); MUFF = ramp('5a1c14', 'b8482c', 'f48c4c', 'ffcf8c'); TOOTH = ramp('8a80a0', 'e4dce4', 'ffffff'); ICE = ramp('2a5aa0', '62b0e4', 'b4ecff', 'ffffff')
PALETTE = HAIR + SKIN + BLUSH + MUFF + TOOTH + ICE
#  hd: head place and turn; a, b: far and near arm: elbow, hand, where the fingers point and how open they are; over: which arms go over the face; eyes, look; w: how worried; red: how much he blushes; f1, f2: near and far foot; hair: the fringe swings; mop: how much hair falls in his face; flake: the snowflake he hides behind (place, size, turn)
BASE = dict(x=0., y=0., lean=0., sq=1., wide=1., hd=(0., 0., 0.), a=((-38., -28.), (-18., -56.)), aa=-1.45, as_=.0, b=((39., -26.), (6., -55.)), ba=-1.80, bs=1.9, eyes=1., look=(-.7, .1), w=1., jaw=0., red=1., f1=(14., 0.), f2=(-11., 0.), hair=0., flake=None, bow=0.)
def figure(**kw):
    p = dict(BASE); p.update(kw); f = Fig(); at = bend(p['x'], p['y'], p['lean'], p['sq'], p['wide'], tall=92, dip=.05); P = lambda *L: [at(q) for q in L]; ox, oy = at((0, -45)); hr = p['hair']
    strand = lambda s, k=1.: k * (.42 * (noise((X - ox) * .50 + s * 9, (Y - oy) * .055 + s, 4) - .5) + .12 * (noise((X - ox) * 1.1, (Y - oy) * .12, 7 + s) - .5))
    def fall(top, hem, n, drop, lo, s, R=9., line=None):           # a tier of hair: smooth above, points below, each one its own length
        T = [at(q) for q in top]; H_ = [at(tuple(curve(hem, k / (2 * n)))) for k in range(2 * n + 1)]; Q = [(x + (hr * .8 + math.sin(k * 1.7 + s) * .8 if k % 2 else 0), min(GROUND + .4, y + (drop * (.62 + .5 * ((k * 3 + s) % 5) / 4) if k % 2 else -1.4))) + ((1,) if k % 2 else ()) for k, (x, y) in enumerate(H_)]
        return f.form(T + Q[::-1], HAIR, R, lo, line=line or HAIR[0], add=strand(s))
    def drip(x, y, n, w, lo, a=0.):                                # a lock that hangs from an arm
        f.form([(x - w * .6, y - 2), (x + w * .6, y - 2), (x + w * .4 + a * n * .5, y + n * .5), (x + a * n + hr * .6, y + n, 1), (x - w * .4 + a * n * .4, y + n * .45)], HAIR, 2.4, lo, line=HAIR[0], add=strand(3, .6))
    def foot(q, d, lo):                                            # too big, and turned inwards
        x, y = at(q); K = lambda *L: [(x + d * u, min(GROUND + .4, y + v)) for u, v in L]; f.limb([(x - d * 1, y - 20), (x - d * .5, y - 6)], (9, 7.6), HAIR, lo - .1, lambda q, e: strand(2), n=16)
        f.form(K((-9, .4), (-9, -6), (-3, -10), (5, -8.6), (12, -5), (13, .4)), SKIN, 4, lo + .04, line=SKIN[0])
        for k in range(4): z = K((13.4 - 4.4 * k, -2.8 - .4 * k))[0]; f.orb(z[0], z[1], 3., 3.1, SKIN, lo + .10, line=SKIN[0]); f.flat((np.abs(X - z[0] - d * .8) < 1.) & (np.abs(Y - z[1] + .9) < .6), SKIN[4])
        for u in (-9, -4, 1): z = K((u, -14))[0]; drip(z[0], z[1], 7, 6, lo - .04)
    def hand(q, a, sp, lo, thumb):                                 # the back of a big soft hand
        x, y = at(q); K = lambda *L: [(x + u * math.cos(a) - v * math.sin(a), min(GROUND - .4, y + u * math.sin(a) + v * math.cos(a))) for u, v in L]
        f.limb(K((-3, 6 * thumb), (3, 9.4 * thumb), (8, 10.4 * thumb)), (3.3, 3.2, 2.5), SKIN, lo - .04, n=18, line=SKIN[0])
        for k, (v, g) in enumerate(((-6.6, -.20 - .30 * sp), (-2.3, -.05 - .32 * sp), (2.3, .05 + .32 * sp), (6.6, .20 + .30 * sp))):
            n = (11.6, 14.4, 14, 11)[k]; b0 = (4.6, v); m = (4.6 + n * .55 * math.cos(g), v + n * .55 * math.sin(g)); t = (4.6 + n * math.cos(g * 1.15), v + n * math.sin(g * 1.15)); f.limb(K(b0, m, t), (2.75, 2.65, 2.2), SKIN, lo + .05, n=20, line=SKIN[0]); z = K(t)[0]; f.flat(np.hypot(X - z[0], Y - z[1]) < 1.1, SKIN[4]); z = K(m)[0]; f.stroke([(z[0] - 1.6, z[1] + .6), (z[0] + 1.6, z[1] + .6)], SKIN[1], .4)
        f.form(K((-7, -6), (-1, -8.6), (5.4, -8), (7, 0), (5.4, 8), (-1, 8.4), (-7, 6)), SKIN, 5, lo, line=SKIN[0]); 
        for v in (-5, -1.6, 1.8, 5): z = K((4, v))[0]; f.flat(np.hypot(X - z[0], Y - z[1]) < .9, SKIN[3])
        return K((-6, 0))[0]
    def arm(s0, e, h, a, sp, lo, thumb):
        w = (h[0] - 9 * math.cos(a), h[1] - 9 * math.sin(a)); A = P(s0, ((s0[0] + e[0]) / 2 + (e[1] - s0[1]) * .10 * (1 if s0[0] > 0 else -1), (s0[1] + e[1]) / 2 - (e[0] - s0[0]) * .10), e, ((e[0] + w[0]) / 2, (e[1] + w[1]) / 2), w); hand(h, a, sp, lo + .02, thumb)
        m, v, _, _ = tube(A, (10.5, 10.5, 9.6, 8, 6.2), 50); u = X - ox + (3 if lo > 0 else 0); d = (3 + 5.5 * noise(np.floor(u / 5.6) * 3.3, u * 0, 5)) * (1 - np.abs(((u / 5.6) % 1) - .45) * 1.9); yi = np.clip((Y - np.maximum(0, d)).astype(int), 0, H - 1); xi = X.astype(int); m2 = (m[yi, xi] | m) & (Y < GROUND + .4); f.part(m2, HAIR, np.where(m, v, v[yi, xi] * .8) + lo + strand(1, 1.1))
        z = A[-1]; c, s = math.cos(a), math.sin(a)
        for k in (-1, 0, 1): u = (z[0] - s * k * 4.6 + c * 1, z[1] + c * k * 4.6 + s * 1); f.form([(u[0] - s * 3, u[1] + c * 3), (u[0] + c * (5.6 - abs(k)), u[1] + s * (5.6 - abs(k)), 1), (u[0] + s * 3, u[1] - c * 3), (u[0] - c * 4, u[1] - s * 4)], HAIR, 2, lo + .08, line=HAIR[1])
    foot(p['f2'], 1, -.12); foot(p['f1'], -1, .02)
    # a haystack in four tiers
    fall([(-19, -40), (-6, -46), (10, -46), (24, -38)], [(-26, -19), (-13, -14), (2, -13), (17, -14), (31, -19)], 9, 7, -.12, 1)
    fall([(-20, -56), (-6, -62), (10, -62), (24, -54)], [(-29, -32), (-15, -25), (3, -23), (19, -25), (34, -32)], 9, 9, -.04, 2)
    fall([(-20, -70), (-6, -76), (10, -76), (24, -68)], [(-29, -46), (-15, -38), (3, -36), (20, -38), (33, -46)], 9, 9, .03, 3)
    # head
    hx_, hy_, r = p['hd']; T = about((0, -62), r, (hx_, hy_)); K = lambda *L: P(*[T(q) for q in L])
    mu = lambda u, lo: (lambda z: (f.orb(z[0], z[1], 6.4, 8, MUFF, lo, tex=.5, seed=3, line=MUFF[0]), f.orb(z[0] - .8, z[1] - .6, 3.2, 4.6, MUFF, lo + .16, line=MUFF[1])))(K((u, -68))[0])
    mu(-28, -.12)
    H4 = [(-26, -52), (-13, -44), (1, -42), (14, -44), (27, -53)]; hl = [T(q) for q in H4]; fall([T(q) for q in ((-24, -68), (-21, -82), (-10, -91), (2, -93), (14, -89), (23, -79), (26, -66))], hl, 8, 7, .05, 4, 12)
    face = f.form(K((-23, -64), (-22, -74), (-14, -80), (-4, -81), (6, -79), (13, -72), (13, -62), (7, -54), (-4, -51), (-16, -54)), SKIN, 8, -.02, line=HAIR[0])
    b = p['red']
    for x, y in ((-18.6, -60), (7, -59.6)): z = K((x, y))[0]; m = np.hypot((X - z[0]) / 5.4, (Y - z[1]) / 3.4) < 1; f.ink(m & face, BLUSH, .28 + .42 * b + .12 * (z[1] - Y) / 3)
    j = p['jaw']; z = K((-7, -57.4))[0]
    if j < .1: f.stroke(K((-11.4, -56.6), (-8.4, -58.4), (-5.4, -56.8), (-2.6, -58.2)), SKIN[0], .9)
    else: f.form(K((-12, -58), (-7, -60 - j), (-2, -58), (-3, -54 + 2.6 * j), (-7, -53 + 3 * j), (-11, -54 + 2.6 * j)), BLUSH, 3, -.4, line=SKIN[0]); f.form(K((-9.6, -54 + 1.6 * j), (-7, -55.4 + 1.6 * j), (-4, -54 + 1.6 * j), (-7, -52.6 + 2.4 * j)), BLUSH, 1.6, .1, line=BLUSH[0])
    for x in (-10.6, -3.4): f.slab(K((x - 1.2, -57 + .4 * j), (x + 1.2, -57 + .4 * j), (x, -60.4 + .2 * j)), TOOTH, .95, line=SKIN[0])
    f.form(K((-9.6, -66), (-6.4, -67), (-3.6, -65.6), (-4.4, -62.6), (-8.6, -62.4)), SKIN, 2, .14, line=SKIN[1])
    for x, rr in ((-16.4, 5.4), (2.4, 6.8)):                        # round eyes, that would rather be looking at the floor
        z = K((x, -68.6))[0]; o = p['eyes']; lx, ly = p['look']
        if o > .12:
            m = (np.hypot(X - z[0], (Y - z[1]) / min(1.12, .25 + .85 * o)) < rr) & face; f.part(m, TOOTH, .99 - .5 * (Y < z[1] - rr * .62 * min(1, o)), line=SKIN[0]); q = (z[0] + lx * rr * .42, z[1] + ly * rr * .42); f.flat(m & (np.hypot(X - q[0], Y - q[1]) < rr * .60), HAIR[2]); f.flat(m & (np.hypot(X - q[0], Y - q[1]) < rr * .42), HAIR[0]); f.flat(m & (np.abs(X - q[0] + 1.2) < .7) & (np.abs(Y - q[1] + 1.3) < .7), TOOTH[2])
        else: f.stroke(K((x - rr * .8, -68.6), (x, -66.6), (x + rr * .8, -68.8)), SKIN[0], 1.); [f.stroke(K((x + e, -70), (x + e * 1.5, -72)), SKIN[0], .5) for e in (-3, 3)]
    # fringe over the forehead: parted, so that he can see who is looking
    for x, a, n in ((-23, .10, 17), (14, .10, 18), (-18, .10, 9), (10, .22, 8), (-13, .16, 6), (5, .2, 6), (-8, .16, 7), (-2, -.1, 7)): z = K((x, -81 + abs(x + 5) * .12))[0]; f.form([(z[0] - 4, z[1] - 4), (z[0] + 4, z[1] - 4), (z[0] + 3 + a * n * .6, z[1] + n * .5), (z[0] + a * n + .5 * hr, z[1] + n, 1), (z[0] - 3 + a * n * .5, z[1] + n * .45)], HAIR, 3, .10, line=HAIR[1], add=strand(5, .7))
    f.form(K((-21, -80), (-13, -90), (-2, -94), (9, -92), (19, -84), (15, -80), (3, -83), (-6, -84), (-15, -80)), HAIR, 6, .10, line=HAIR[1], add=strand(6))
    f.limb(K((-26, -70), (-22, -83), (-10, -91.6), (4, -93.6), (17, -88.6), (25, -79), (28, -70)), (1.5, 1.6, 1.8, 1.8, 1.7, 1.5), MUFF, .04, n=60, line=MUFF[0])
    for x, a, n in ((-3, -.5, 8), (2, .1, 10), (6, .7, 8)): z = K((x, -95))[0]; f.form([(z[0] - 2.4, z[1] + 1), (z[0] + 2.4, z[1] + 1), (z[0] + a * n * .5 + 1.4, z[1] - n * .5), (z[0] + a * n - hr * .6, z[1] - n, 1), (z[0] + a * n * .4 - 1.6, z[1] - n * .5)], HAIR, 2, .14, line=HAIR[0])
    mu(28, .06)
    fl = p['flake']
    def flake():
        x, y, R, a = fl; x, y = at((x, y)); m = np.zeros((H, W), bool); dx, dy = X - x, Y - y; w = max(.9, R * .062)
        for k in range(6):
            g = a + k * tau / 6; c, s = math.cos(g), math.sin(g); u, v = dx * c + dy * s, -dx * s + dy * c; m |= (np.abs(v) < w) & (u > 0) & (u < R)
            for q, n in ((.42, .30), (.66, .26), (.88, .14)): uu = u - q * R; m |= (np.abs(np.abs(v) - uu) < w * 1.25) & (uu >= -w) & (np.abs(v) < n * R)
        m |= np.max([np.abs(dx * math.cos(a + k * tau / 6 + .52) + dy * math.sin(a + k * tau / 6 + .52)) for k in range(3)], 0) < R * .17; f.part(m, ICE, .72 + .40 * noise(X * .3, Y * .3, 5) - .012 * (dx + dy), line=ICE[0]); f.flat(m & (np.hypot(dx, dy) < R * .07), ICE[0])
    if fl: flake()
    arm((-26, -46), p['a'][0], p['a'][1], p['aa'], p['as_'], -.06, 1); arm((27, -45), p['b'][0], p['b'][1], p['ba'], p['bs'], .06, -1)
    f.p = p; return f
SNOW = ramp('56708e', '94b2c8', 'd0e6ee', 'ffffff')
SHUT = dict(a=((-38., -28.), (-17., -56.)), aa=-1.45, as_=0., b=((39., -26.), (5., -56.)), ba=-1.72, bs=0.)
def idle(i):
    t, b, l, l2, l3 = sway(i); near = {0: 1., 1: 1., 2: 1., 3: 1., 4: 1., 5: 1., 6: 1., 7: .6, 21: .35, 22: .75, 23: .95}.get(i, 0.); far = {12: .4, 13: .8, 14: 1., 15: 1., 16: 1., 17: 1., 18: .6}.get(i, 0.); shy = i in (8, 9, 10, 19, 20); tr = (.7 if i % 2 else -.7) * shy          # he looks with one eye, thinks he has been seen, and tries with the other
    return figure(x=tr, sq=1 + .013 * b - .015 * shy, wide=1 + .005 * b, lean=.9 * l + 1.6 * shy, hd=(tr * .6 - .8 * near + .8 * far, 1.4 * shy - .4 * b, .02 * l2 + .03 * far - .02 * near), a=((-38 - .5 * l, -28 - .8 * b), (-18 + .6 * shy, -56 - .6 * b + 1.2 * shy)), as_=1.9 * far, aa=-1.45 + .12 * far, b=((39 + .5 * l, -26 - .8 * b), (6 - .8 * shy, -55 - .6 * b + shy)), bs=1.9 * near, ba=-1.72 - .08 * near,
        eyes={3: .5, 4: .05, 5: .6}.get(i, 1.05 - .2 * shy), look=(-.7 + .5 * (i in (6, 7)), .1 - .3 * shy), hair=1.3 * l3 + tr, red=1.)
AT = steps(BASE, None, dict(SHUT, lean=4, sq=.98, hd=(2, 1, .04), look=(.5, .1), hair=1.), dict(SHUT, lean=9, sq=.96, hd=(5, 1, .12), eyes=.05, b=((46, -34), (40, -54)), ba=-1.2, bs=.5, hair=2.), dict(lean=14, sq=1.0, hd=(6, 0, .18), b=((48, -56), (45, -80)), ba=-1.45, bs=.9, hair=3.), dict(x=-26, y=8, lean=-5, sq=1.05, hd=(6, 0, .10), b=((18, -30), (-24, -38)), ba=3.05, bs=.5, hair=-4., f1=(18., 3.), f2=(-14., 0.)),
    dict(x=-42, y=0, lean=-15, sq=.95, wide=1.03, hd=(8, 1, .16), a=((-36, -30), (-11, -57)), b=((-18, -40), (-58, -50)), ba=3.2, bs=1.1, hair=-5., f1=(22., 0.), f2=(-12., 0.)), dict(lean=-12, eyes=1.15, look=(-.9, .2), as_=1.9, aa=-1.35, a=((-36, -30), (-14, -55)), b=((-16, -38), (-55, -46)), bs=.8, hd=(4, 1, .04), hair=1.), dict(x=-30, y=0, lean=-2, sq=1.01, wide=1., eyes=1.2, look=(-.6, .4), jaw=.55, hd=(1, -1, .02), a=((-42, -30), (-36, -52)), aa=-1.7, as_=.6, b=((34, -26), (18, -46)), ba=-1.9, bs=.6, hair=2., f1=(14., 0.), f2=(-11., 0.)), dict(SHUT, x=-14, y=6, lean=6, jaw=0., eyes=.05, hd=(1, 1, .05), hair=-2., f1=(12., 3.), f2=(-14., 0.)), dict(SHUT, new=1, x=-3, sq=.97, hd=(1, 2, .02), bs=.5, hair=1.))
def attack(i):
    f = idle(0) if i == 0 else figure(**AT[i])
    if i in (4, 5):
        lit, light = f.lit.copy(), f.light.copy(); sweep(f, CX - 30, GROUND - 52, 52 if i == 4 else 82, *((6.6, 4.4) if i == 4 else (5.3, 3.3)), 15, .8, FROST, .62); f.lit = np.where(f.solid, lit, f.lit); f.light = np.where(f.solid[..., None], light, f.light)
    if i == 5: f.glow(blast(CX - 122, GROUND - 48, 22, 1., 3, 1.1) * (~f.solid), FROST); dust(f, CX - 66, GROUND - 1, 9, 40, .9, 3, SNOW); sparks(f, [(CX - 122 + 30 * math.cos(k * .9 + 2), GROUND - 48 + 27 * math.sin(k * .9 + 2), 1.2) for k in range(7)], FROST)
    if i == 6: f.glow(blast(CX - 122, GROUND - 48, 19, .34, 5) * (~f.solid), FROST)
    return f
GRIP = dict(a=((-44., -24.), (-33., -44.)), aa=-1.05, as_=.1, b=((45., -23.), (29., -43.)), ba=-2.1, bs=.1)
CT = steps(BASE, None, dict(bs=1.4, look=(.1, -.9), eyes=1.1, lean=1, hd=(0, 0, .04)), dict(b=((44, -44), (34, -76)), ba=-1.65, bs=.4, as_=1.6, hd=(1, -1, .08), look=(.9, -.5), flake=(33, -98, 6, .1), hair=-1.), dict(a=((-40, -26), (-26, -46)), aa=-1.3, as_=.2, b=((42, -28), (22, -50)), ba=-1.9, hd=(0, 0, .03), look=(.7, .3), flake=(13, -70, 9, .4), jaw=.25, hair=1.), dict(GRIP, hd=(0, 1, 0.), look=(0., 0.), flake=(-3, -58, 20, .62), jaw=0., sq=.97), dict(GRIP, sq=.94, wide=1.03, hd=(0, 3, 0.), flake=(-3, -56, 31, .52), eyes=.05), dict(sq=.95, flake=(-3, -56, 32, .58), hd=(1, 2, .02), eyes=.05), dict(sq=.98, hd=(12, -1, .16), eyes=1.15, look=(-.9, .1), flake=(-15, -53, 31, .88), lean=3, a=((-48, -24), (-45, -42)), b=((42, -22), (18, -40))), dict(GRIP, sq=.95, hd=(1, 3, .02), eyes=.05, flake=(-3, -56, 30, .52), lean=0), dict(new=1, a=((-41, -26), (-28, -48)), aa=-1.3, b=((42, -25), (22, -48)), ba=-1.95, bs=.3, look=(-.2, .7), jaw=.35, flake=(-3, -40, 12, .3), hair=1.), dict(SHUT, new=1, sq=.975, hd=(0, 1, .02), bs=.9), None)
def cast(i):
    if i in (0, 11): return idle(0)
    f = figure(**CT[i])
    if 4 <= i <= 8:
        k = (.6, 1., 1., .9, .6)[i - 4]; x, y = CX - 4, GROUND - 53; d = np.hypot(X - x, Y - y); an = np.arctan2(Y - y, X - x); R = 50 + 3 * math.sin(i * 1.4)
        ray = np.abs(np.cos((an - .5236) * 3)) ** 14; f.glow(np.where(~f.solid & (Y < GROUND), k * np.clip((1.18 - d / (R * (.86 + .42 * ray))) * 2.6, 0, 1) * (.24 + .30 * ray), 0), FROST)
        sparks(f, [(x + (44 + 6 * (j % 3)) * math.cos(j * tau / 11 + i * .16), y + (42 + 5 * (j % 3)) * math.sin(j * tau / 11 + i * .16), 1.25 if (i + j) % 2 else .8) for j in range(11)], FROST)
        fl = f.p['flake']; q = np.hypot(X - x - 1, Y - y); f.glow(np.where((f.rgb == np.array(ICE[3], np.uint8)).all(-1) & f.solid & (np.abs((X + Y) - (x + y) + 26 - 13 * (i - 4)) < 4), .95, 0), FROST)
    if i == 9: sparks(f, [(CX - 3 + 15 * math.cos(j * 1.3), GROUND - 38 + 12 * math.sin(j * 1.3), 1.) for j in range(5)], FROST)
    return f
HT = steps(BASE, dict(x=8, lean=14, sq=.99, hd=(3, -1, .20), eyes=1.2, look=(-.2, -.3), jaw=.9, a=((-46, -50), (-46, -74)), aa=-1.75, as_=1.1, b=((48, -52), (52, -75)), ba=-1.35, bs=1.1, hair=-5., f2=(-13., 6.)), dict(x=14, lean=20, sq=.96, hd=(4, 0, .32), jaw=1.05, a=((-47, -56), (-50, -80)), b=((49, -56), (56, -78)), hair=-6., f2=(-14., 9.)), dict(x=12, lean=8, sq=.96, hd=(1, 0, .08), jaw=.5, look=(-.6, .3), a=((-44, -34), (-38, -54)), aa=-1.5, as_=.7, b=((46, -32), (32, -53)), ba=-1.8, bs=.7, hair=4., f2=(-11., 0.)), dict(SHUT, new=1, x=7, lean=4, sq=.93, wide=1.02, hd=(0, 4, .04), a=((-39, -26), (-17, -53)), b=((40, -24), (5, -53)), hair=-2.), dict(SHUT, new=1, x=4.6, lean=3, sq=.95, hd=(0, 3, .02), a=((-39, -26), (-17, -54)), b=((40, -24), (5, -54)), hair=1.), dict(new=1, x=1.4, sq=.98, hd=(0, 1, 0.), bs=.9, look=(-.4, -.1)), None)
def hurt(i): return idle(0) if i == 6 else figure(**HT[i])
def tuck(k, **kw): return {**dict(new=1, sq=1 - .20 * k, wide=1 + .10 * k, hd=(0, 26 * k, 0.), a=((-38, -28 + 14 * k), (-17, -56 + 26 * k)), aa=-1.45, as_=0., b=((39, -26 + 13 * k), (5, -56 + 26 * k)), ba=-1.72, bs=0.), **kw}
DT = steps(BASE, dict(HT[0]), dict(HT[1]), dict(HT[2], look=(-.4, .7)), tuck(.0, x=9, lean=3, hair=-2., eyes=.8), tuck(.22, x=8, lean=2, hair=2.), tuck(.50, x=6, hair=-2.), tuck(.80, x=4, hair=3.), tuck(1.02, x=3, hair=-1.5), tuck(.96, x=2, bs=1.7, ba=-1.8, look=(-.8, 0.), hair=.8), tuck(.97, x=2, bs=1.7, ba=-1.8, eyes=.45, look=(-.8, .3)), tuck(1.02, x=2, bs=.3, hair=.4), tuck(1.06, x=2))
def death(i):
    f = figure(**DT[min(i, len(DT) - 1)])
    if i in (6, 7): dust(f, CX + 3, GROUND - 1, 9, 46, .8 if i == 6 else .5, 4, SNOW)
    f.gone = {11: .10, 12: .27, 13: .47, 14: .68, 15: .90, 16: 9}.get(i, 0); return f
CLIPS = dict(idle=(idle, 24), attack=(attack, 10), cast=(cast, 12), hurt=(hurt, 7), death=(death, 17)); STRIKES = dict(attack=[5]); VOICE, LIGHT, BITS = 'troll', FROST, HAIR
