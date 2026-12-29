"""Astronauta sin Nave: the suit is fine, thank you. What is inside the helmet is a piece of sky that got lost: two stars for eyes, a planet for a nose and a constellation that talks."""
import kit; CANVAS = (300, 186, 176, 166); kit.canvas(*CANVAS)
from kit import *
SUIT = ramp('262a44', '56607f', '94a0b8', 'cdd5da', 'f8f7ee'); ORANGE = ramp('43161f', '9c3820', 'e8702a', 'ffb458'); RUBBER = ramp('10101c', '292d42', '4e566f', '8088a0'); BRASS = ramp('43260f', '9a6422', 'e2ae48', 'fff0b4'); SKY = ramp('08051a', '180e3c', '34206e', '6236a4', 'a45cd0'); PLANET = ramp('0e3444', '1c7a80', '58ccb0', 'd2ffdc')
STAR = ramp('4030a0', '7c74ee', 'b8d4ff', 'f4fbff', 'ffffff'); GAS = ramp('56709c', '88a8c8', 'bcd8e6', 'eefaff')
PALETTE = SUIT + ORANGE + RUBBER + BRASS + SKY + PLANET + GAS
#  x, y: the middle of the chest over the floor; r: how the whole of him has turned (+ falls back); hd: where the helmet is and its turn. e1, h1: near elbow and glove, g1 its angle, fist; e2, h2: the far ones, that hold the pole; pole: its angle. k1, b1, k2, b2: knees and boots with the angle of the boot. puff: how blown up. cord: how the hose waves
BASE = dict(x=0., y=63., r=.30, hd=(-3., -25., -.06), e1=(21., -4.), h1=(26., -20.), g1=-1.45, fist=.25, e2=(-20., 0.), h2=(-30., 2.), pole=-.10, k1=(-19., 17.), b1=(-17., 33., .15), k2=(7., 27.), b2=(20., 31., -.85), puff=0., t=0., star=1., wink=0., talk=.0, brow=0., cord=((25., -2.), (38., 14.), (43., 29.), (31., 41.), (33., 57.), (47., 61.)), flag=1., leak=0., gauge=.3, crack=0., free=())
def figure(**kw):
    p = dict(BASE); p.update(kw); f = Fig(); t, u = p['t'], p['puff']; c, s = math.cos(p['r']), math.sin(p['r']); ox, oy = CX + p['x'], GROUND - p['y'] + 3.
    G = lambda q: (ox + q[0] * c - q[1] * s, min(GROUND + .4, oy + q[0] * s + q[1] * c)) + tuple(q[2:]); P = lambda *L: [G(q) for q in L]; W_ = 1 + (.56 if u > 0 else .42) * u; HY = 1 + .34 * u
    fold = lambda n, k=.13: (lambda q, d: k * np.sin(q * n * tau) * (d > .1))
    # the hose that went to the ship: it goes nowhere, and it shows its wires
    C = [(ox + a, oy + b + p['y'] - 66) if n else G(a_) for n, (a, b) in enumerate(p['cord']) for a_ in [(a, b)]]; C = [(x, min(GROUND - 2.2, y)) for x, y in C]
    f.limb(C, (2.7, 2.7, 2.6, 2.6, 2.6, 2.6), ORANGE, .02, fold(17, .16), n=90); z, z0 = C[-1], curve(C, .95); a = math.atan2(z[1] - z0[1], z[0] - z0[0]); f.limb([z0, z], (3.5, 3.5), RUBBER, .1, n=10)
    for k, col in ((-.7, BRASS[2]), (0., PLANET[2]), (.6, ORANGE[3])): f.stroke([z, (z[0] + 5 * math.cos(a + k * .8), z[1] + 5 * math.sin(a + k * .8) - 1)], col, .7, inside=np.ones_like(f.solid))
    # pack: box of air, two bottles, one of them dented
    f.form(P((6, -20, 1), (22, -21), (27 + 2 * u, -15), (27 + 2 * u, 8), (22, 14), (4, 13, 1)), SUIT, 5, -.24); f.stroke(P((11, -13), (25, -13)), RUBBER[1], .8); f.stroke(P((11, 6), (26, 6)), RUBBER[1], .8); f.form(P((14, -24), (20, -25), (22, -20), (13, -20)), RUBBER, 2, .1)
    f.slab(P((20, -8), (25.4, -8), (25.4, 1), (20, 1)), ORANGE, .62, .2); q = G((23, 10)); f.orb(*q, 2.6, 2.6, RUBBER, .05)
    def leg(hip, k, b, lo):
        m, q, d = f.limb(P(hip, ((hip[0] + k[0]) / 2 + 1, (hip[1] + k[1]) / 2 - 1), k, ((k[0] + b[0]) / 2, (k[1] + b[1]) / 2), b[:2]), (9 * W_, 8.4 * W_, 7.6 * W_, 6.8 * W_, 6.2 * W_), SUIT, lo, fold(5, .10), n=46)
        f.flat(m & (np.abs(q - .40) < .035) & (d < .98), ORANGE[2 if lo > -.1 else 1]); f.flat(m & (np.abs(q - .47) < .02) & (d < .98), ORANGE[1])
        a = p['r'] + b[2]; ca, sa = math.cos(a), math.sin(a); x, y = G(b[:2]); w = 1 + .16 * u; B = lambda *L: [(x + (i * ca - j * sa) * w, min(GROUND + .4, y + (i * sa + j * ca) * w)) + tuple(z) for i, j, *z in L]
        f.form(B((-6.4, -5), (6.4, -5), (7.4, 4), (7, 9.6), (-9, 9.6), (-13.4, 7.4), (-12.4, 3), (-7, .6)), SUIT, 5, lo + .06); f.form(B((-13.6, 7), (-9, 8.4), (7.4, 8), (7.6, 12, 1), (-12.6, 12, 1)), RUBBER, 2, lo + .06)
        for j in (-9, -4.6, -.2, 4.2): f.flat(ring(B((j, 10.2), (j + 1.6, 10.2), (j + 1.6, 12.4), (j, 12.4))), RUBBER[0])
        f.stroke(B((-6.6, -3), (0, -2), (6.6, -3)), RUBBER[2], 1.); f.stroke(B((-9, 3.4), (-4, 1.6)), SUIT[4], .6)
    leg((8, 12), p['k2'], p['b2'], -.20)
    def glove(h, a, fist, lo):                                      # four fat fingers and a thumb: they close one by one
        a += p['r']; ca, sa = math.cos(a), math.sin(a); x, y = G(h); w = 1 + .2 * u; B = lambda *L: [(x + (i * ca - j * sa) * w, y + (i * sa + j * ca) * w) + tuple(z) for i, j, *z in L]
        if fist > .5:
            f.form(B((-3, -6), (4, -7.4), (10, -6), (12, 0), (10, 6), (3, 7), (-3, 6)), ORANGE, 5, lo + .06)
            for j in (-3.4, .2, 3.8): f.stroke(B((6.4, j), (11.4, j * 1.05)), ORANGE[0], .7)
            f.form(B((1, -8), (7, -9), (9.4, -6), (6, -4), (1, -4)), ORANGE, 2, lo + .16)
        else:
            for j, l, k in ((-4.6, 9, -.2), (-1.6, 11, -.05), (1.6, 11, .08), (4.6, 9, .24)): cl = 1 - .3 * fist; f.limb(B((3, j * .8), (3 + l * .55, j + k * 4 - 1.4 * fist), (3 + l * cl, j + k * 10 + 3 * fist)), (2.8, 2.7, 2.3), ORANGE, lo + .02, n=14, line=ORANGE[0])
            f.form(B((-3, -5.6), (4, -6.4), (7, -2), (6, 4), (2, 6), (-3, 5.6)), ORANGE, 4, lo + .04); f.limb(B((0, -5), (4, -9.4), (8, -10.4)), (2.5, 2.3, 1.8), ORANGE, lo + .1, n=12, line=ORANGE[0])
        f.form(B((-6, -6.8), (-1.6, -6.6), (-1.6, 6.6), (-6, 6.8)), RUBBER, 2, lo + .12)
    def arm(s0, e, h, g, fist, lo):
        m, q, d = f.limb(P(s0, ((s0[0] + e[0]) / 2, (s0[1] + e[1]) / 2 + (1 if e[0] > s0[0] else -1)), e, ((e[0] + h[0]) / 2, (e[1] + h[1]) / 2), h), (8.4 * W_, 7.8 * W_, 7.2 * W_, 6.4 * W_, 5.8 * W_), SUIT, lo, fold(5, .10), n=46)
        for v, w in ((.27, .045), (.36, .02)): f.flat(m & (np.abs(q - v) < w) & (d < .97), ORANGE[2 if lo > -.1 else 1])
        glove(h, g, fist, lo)
    # the flag, stiff as a board because there is no wind where it was planted
    if p['flag']:
        h = G(p['h2']); a = p['pole']; dx, dy = math.sin(a), -math.cos(a); T = (h[0] + dx * 35, min(GROUND - 3, h[1] + dy * 35)); B0 = (h[0] - dx * 24, min(GROUND - .5, h[1] - dy * 24)); f.limb([B0, h, T], (1.3, 1.3, 1.3), BRASS, .1, n=70); f.orb(T[0], T[1] - 1, 2.2, 2.2, BRASS, .2)
        w = lambda k, z=1.2: z * math.sin(tau * (t + k)); n = (-math.cos(a), -math.sin(a)); F = lambda i, j, z=0.: (T[0] + n[0] * i - dx * j, T[1] + n[1] * i - dy * j + z)
        f.form([F(0, 2) + (1,), F(9, 2, -.6 + w(.1, .4)), F(18, 2, .6), F(27, 2) + (1,), F(26.4, 10, w(.2)), F(27.6, 19, w(.3)) + (1,), F(18, 18, 1.4 + w(.4)), F(9, 19, -1 + w(.5)), F(0, 18.4) + (1,)], SKY, 4, .30); f.stroke([F(0, 1.8), F(27.6, 1.8)], BRASS[2], .8, inside=np.ones_like(f.solid))
        x, y = F(13.6, 10.4); f.orb(x, y, 4.4, 4.4, ORANGE, .12, line=SKY[1]); f.flat((np.abs(np.hypot((X - x) * .55 + (Y - y) * .25, (Y - y) * 1.3 - (X - x) * .35) - 4.) < .7) & ~((np.hypot(X - x, Y - y) < 4.4) & (Y < y)), BRASS[3]); f.stroke([F(5, 5), F(5, 5.4)], STAR[3], .7); f.stroke([F(22.4, 15), F(22.4, 15.4)], STAR[3], .7)
    arm((-9 - 4 * max(0, u), -10), p['e2'], p['h2'], math.pi - .1 if p['flag'] else p['g1'] * .9, .9 if p['flag'] else .1, -.16)
    # chest
    f.form(P((-14 * W_, -14 * HY), (-6, -19), (8, -19), (16 * W_, -13 * HY), (17.6 * W_, 0), (15 * W_, 13 * HY), (4, 18 * HY), (-9, 17 * HY), (-15 * W_, 9 * HY), (-16.4 * W_, -3)), SUIT, 10, .02, .10)
    f.stroke(P((13 * W_, -12), (11 * W_, 2), (13.4 * W_, 12)), SUIT[1], .8); f.stroke(P((-14 * W_, 9.6), (-4, 12.6 + u), (6, 12.6 + u), (15 * W_, 9)), RUBBER[1], 1.7); f.stroke(P((-13.6 * W_, 8.8), (-4, 11.8 + u), (6, 11.8 + u), (14.6 * W_, 8.2)), RUBBER[2], .7); f.form(P((-6, 9.6 + u), (-.6, 10 + u), (-.6, 15 + u), (-6, 14.6 + u)), BRASS, 2, .1)
    leg((-3, 13), p['k1'], p['b1'], .04)
    f.slab(P((-14, -11), (-14, 5), (1.6, 6), (1.6, -11)), RUBBER, .52, .1, .2); f.stroke(P((-13, -10.4), (1, -10.4)), RUBBER[3], .6)
    q = G((-9.2, -5)); f.orb(*q, 4., 4., SUIT, .3, line=RUBBER[0]); a = p['r'] - 2.5 + 3.4 * p['gauge']; f.stroke([q, (q[0] + 3 * math.cos(a), q[1] + 3 * math.sin(a))], ORANGE[1], .6)
    for k, (a, b) in enumerate(((-3, -7.6), (-3, -3.6), (-.2, -7.6), (-.2, -3.6))): q = G((a, b)); f.flat((np.abs(X - q[0]) < 1.1) & (np.abs(Y - q[1]) < 1.1), (ORANGE[2], PLANET[2], BRASS[2], SUIT[3])[(k + int(t * 8)) % 4])
    f.stroke(P((-12.4, 1), (-6, 1.4), (0, 1.2)), SUIT[2], .6); f.stroke(P((-12.4, 3), (-7, 3.4)), SUIT[2], .6)
    # helmet: a fishbowl of gold glass with the night in it
    hx_, hy_, hr = p['hd']; K = lambda *L: P(*[about((0, 0), hr, (hx_, hy_))(q) for q in L]); f.form(P((-12, -17), (-4, -20.6), (6, -20.6), (13, -16), (11, -12.4), (0, -14), (-10, -13)), BRASS, 3, .02)
    f.orb(*K((2, 0))[0], 19., 18.2, SUIT, .04); f.form(K((13, -7), (21, -5), (22, 4), (14, 7)), SUIT, 3, -.05); f.orb(*K((17, .4))[0], 3.2, 3.6, ORANGE, .04); f.stroke(K((6, -17), (13, -11), (15.6, -5)), ORANGE[2], 1.2)
    a0 = p['r'] + hr; vx, vy = K((-4, 1))[0]; dx, dy = (X - vx) * math.cos(a0) + (Y - vy) * math.sin(a0), -(X - vx) * math.sin(a0) + (Y - vy) * math.cos(a0); f.orb(vx, vy, 16.4, 15.6, BRASS, .06, rot=a0); v = (dx / 14.2) ** 2 + (dy / 13.4) ** 2 < 1
    n1 = noise(dx * .13 + .5 * math.sin(tau * t) + 30, dy * .16 + .4 * math.cos(tau * t) + 9, 41); n2 = noise(dx * .3 + .8 * math.sin(tau * t + 1) + 60, dy * .34 + dx * .1, 42); m = np.clip((n1 * .75 + n2 * .35 - .30) * 1.1 + .30 * np.clip((dx / 14.2) ** 2 + (dy / 13.4) ** 2 - .35, 0, 1) + .20 * np.clip(1 - np.abs(dy + dx * .6 - 11) / 5, 0, 1), 0, .999) * (1 - .55 * p['leak']); k = np.clip(np.floor(m * 5 + (BAYER - .5) * .8), 0, 4).astype(int); f.rgb[v] = np.array(SKY, np.uint8)[k[v]]; f.solid |= v
    V = lambda i, j: K((-4 + i, 1 + j))[0]; S = p['star'] * (1 - p['leak'])
    for j in range(9): a, b = ((j * 5.3 + t * 26) % 26) - 13, ((j * 7.7) % 23) - 11.5; q = V(a, b); f.flat((np.abs(X - .5 - round(q[0])) + np.abs(Y - .5 - round(q[1])) < .6) & v, STAR[3 if j % 3 else 2]) if p['leak'] < .8 else None
    # the face that is not one
    if S > .05:
        if p['talk'] > .25: M = [(-6.4, 6), (-2.6, 4.6 - p['talk']), (2, 5.8), (1.4, 8 + 2.4 * p['talk']), (-3, 9 + 2.6 * p['talk']), (-6, 8 + 1.6 * p['talk']), (-6.4, 6)]
        else: b = p['brow']; M = [(-7.6, 6.6 + 1.6 * b), (-4, 8 - .8 * b), (.2, 8.2 - 1. * b), (4.6, 5.8 + 1.8 * b)]
        for a, b in zip(M, M[1:]): f.flat(tube([V(*a), V(*b)], (.55, .55), 12)[0] & v, STAR[1])
        for a in M: q = V(*a); f.glow(np.where((np.abs(X - .5 - round(q[0])) + np.abs(Y - .5 - round(q[1])) < .6) & v, .8 * S, 0), STAR)
        q = V(-1.6, 1.4); f.orb(*q, 3.1, 3.1, PLANET, .16, line=SKY[0]); g = np.hypot(((X - q[0]) * .94 + (Y - q[1]) * .34) / 5.9, (-(X - q[0]) * .34 + (Y - q[1]) * .94) / 1.7); f.flat((np.abs(g - 1) < .26) & v & ~((np.hypot(X - q[0], Y - q[1]) < 3.1) & (Y < q[1] - .2)), BRASS[3])
        for e, R in ((-7.4, 6.4), (4.8, 7.6)):
            q = V(e, -3.6); q = (round(q[0]) + .5, round(q[1]) + .5); a, b = np.abs(X - q[0]), np.abs(Y - q[1]); o = max(.12, 1 - p['wink']); R_ = R * (.55 + .45 * S); g = np.sqrt(a / R_) + np.sqrt(b / (R_ * o)); hot = np.where((g < 1.02) & v, 1.12 - .62 * g, 0)
            if o > .5: hot = np.maximum(hot, np.where((np.hypot(a, b) < 2.3 * S) & v, .97, 0))
            if p['brow'] > .2: hot = np.where((Y - q[1]) < -2.6 + (1. if e < 0 else -1.) * p['brow'] * .55 * (X - q[0]), 0, hot)
            f.glow(hot, STAR)
    f.stroke(K((-15, -4), (-12.4, -8), (-8.4, -10.4)), STAR[3], .9); f.stroke(K((-6, -11.2), (-4.6, -11.6)), STAR[3], .8); f.stroke(K((5, 10), (7.4, 7.4)), SKY[4], .7)
    if p['crack'] > .05:
        z = p['crack']; o = (-13, 1)
        for a, l in ((-.7, 11), (-.1, 15), (.5, 12), (1.2, 8)): f.stroke(K(o, (o[0] + l * .5 * z * math.cos(a + .2), o[1] + l * .5 * z * math.sin(a + .2)), (o[0] + l * z * math.cos(a), o[1] + l * z * math.sin(a))), STAR[4], .6)
    arm((9 + 5 * max(0, u), -11 + 3 * max(0, u)), p['e1'], p['h1'], p['g1'], p['fist'], .06)
    for x, y, z in p['free']:                                      # stars that have got out
        x, y = round(CX + x) + .5, round(GROUND + y) + .5; g = np.sqrt(np.abs(X - x) / z) + np.sqrt(np.abs(Y - y) / z); f.glow(np.where(g < 1.02, 1.1 - .6 * g, 0), STAR)
    f.p = p; return f
def idle(i):
    t, b, l, l2, l3 = sway(i); w = math.sin(tau * 3 * t) * max(0., math.sin(tau * (t - .02))) ; k = {15: .5, 16: 1., 17: .45}.get(i, 0.)            # he waves, in case anybody answers
    return figure(t=t, x=1.6 * l2, y=63 + 2.8 * b, r=.30 + .05 * l2, hd=(-3, -25 + .5 * l, -.06 + .05 * l3), e1=(21 + .6 * l2, -4 - .8 * l3), h1=(26 + 1.6 * w, -20 - .8 * l3), g1=-1.45 + .28 * w, e2=(-20, .8 * l2), h2=(-30, 2 + 1.2 * l3), pole=-.10 + .05 * l3, k1=(-19 + .5 * l2, 17 + .8 * l3), b1=(-17 + 1.4 * l3, 33 + .6 * l3, .15 + .06 * l3), k2=(7 + .5 * l2, 27 + .6 * l3), b2=(20 + 1.6 * l3, 31 - .8 * l3, -.85 - .06 * l3), wink=k, star=1 + .12 * math.sin(tau * 2 * t),
        cord=((25, -2), (38 + l, 14 + l2), (43 + 1.6 * l2, 29 + l2), (31 + 2 * l3, 41 + l3), (33 + 1.6 * l3, 57), (47, 61)))
UPF = dict(e2=(-16., -26.), h2=(-20., -42.))
AT = steps(BASE, None, dict(t=.05, x=4, y=61, r=.42, e1=(23, -3), h1=(33, -13), g1=-.5, fist=1., brow=.5, k1=(-19, 13), b1=(-21, 28, .2), cord=((25, -2), (40, 13), (46, 28), (34, 40), (35, 57), (48, 61))), dict(t=.1, x=9, y=61, r=.58, e1=(24, 1), h1=(36, -8), g1=-.3, brow=.9, k1=(-19, 9), b1=(-23, 22, .3), k2=(4, 26), b2=(14, 34, -.7), pole=.1, h2=(-29, -4), e2=(-19, -4)), dict(t=.15, x=13, y=63, r=.70, e1=(24, 3), h1=(38, -5), g1=-.2, brow=1.2, talk=.2, k1=(-18, 6), b1=(-25, 17, .4), k2=(0, 25), b2=(8, 36, -.5), pole=.25),
    dict(UPF, t=.22, x=-20, y=64, r=-.12, hd=(-4, -26, .06), e1=(25, -8), h1=(38, -14), g1=-.35, talk=.7, brow=1.2, k1=(4, 28), b1=(15, 40, -.75), k2=(16, 27), b2=(30, 34, -1.), pole=.75, cord=((25, -2), (38, 6), (52, 14), (62, 26), (60, 44), (72, 56))), dict(UPF, t=.3, x=-38, y=59, r=-.34, hd=(-3, -28, .16), e1=(-13, 1), h1=(-41, -4), g1=3.08, fist=1., talk=1., brow=1., star=1.2, k1=(6, 28), b1=(20, 38, -.85), k2=(19, 25), b2=(34, 29, -1.1), pole=.95, cord=((25, -2), (40, 2), (56, 8), (70, 18), (72, 34), (84, 48))),
    dict(t=.36, x=-40, y=58, r=-.28, h1=(-39, -3), talk=.6, star=1., b1=(17, 40, -.8), b2=(32, 32, -1.05), pole=.8, cord=((25, -2), (40, 6), (56, 14), (68, 26), (72, 42), (84, 55))), dict(t=.45, x=-30, y=60, r=.02, hd=(-3, -26, 0.), e1=(2, 8), h1=(-22, 6), g1=2.9, fist=.9, talk=.2, brow=.5, k1=(-8, 25), b1=(0, 40, -.3), k2=(12, 27), b2=(26, 34, -.95), e2=(-20, -14), h2=(-30, -20), pole=.3, cord=((25, -2), (38, 12), (48, 24), (46, 38), (54, 54), (68, 61))), dict(t=.6, x=-17, y=62, r=.30, e1=(17, 6), h1=(5, 9), g1=2.4, fist=.7, talk=0., brow=.2, k1=(-17, 19), b1=(-13, 35, .05), k2=(9, 27), b2=(22, 32, -.85), e2=(-20, -2), h2=(-31, -2), pole=-.05, cord=((25, -2), (38, 14), (44, 28), (35, 40), (40, 57), (54, 61))), dict(t=.8, x=-6, y=63, r=.36, hd=BASE['hd'], e1=(22, 1), h1=(26, -13), g1=-1.1, fist=.4, brow=0., k1=(-19, 16), b1=(-18, 32, .15), k2=BASE['k2'], b2=BASE['b2'], h2=BASE['h2'], e2=BASE['e2'], pole=-.12, cord=((25, -2), (38, 14), (43, 29), (32, 41), (35, 57), (49, 61))))
def thrust(f, k, i):                                               # the bottles push, with some delay
    q = f.p; c, s = math.cos(q['r']), math.sin(q['r']); x, y = CX + q['x'] + 26 * c - 9 * s, GROUND - q['y'] + 26 * s + 9 * c; f.glow(jet(x, y, q['r'] + .5, 34 * k, 7, i * .3, 0, 1.05) * (~f.solid), STAR); f.smoke([(x + (12 + 9 * n) * math.cos(q['r'] + .5) + 2 * (n % 2), y + (12 + 9 * n) * math.sin(q['r'] + .5), (2. + 1.3 * n) * k, 1.) for n in range(3)], GAS, seed=4 + i)
def attack(i):
    f = idle(0) if i == 0 else figure(**AT[i])
    if i in (4, 5): thrust(f, 1. if i == 4 else .7, i)
    if i == 5:
        x, y = CX - 86, GROUND - 48; f.glow(blast(x, y, 19, 1.05, 5, 1.) * (~f.solid), STAR)
        for a, z in ((2.2, 26), (2.9, 31), (3.6, 29), (4.3, 23), (1.5, 21)): d = (X - x) * math.cos(a) + (Y - y) * math.sin(a); e = np.abs(-(X - x) * math.sin(a) + (Y - y) * math.cos(a)); f.glow(np.where((d > 12) & (d < z) & (e < 1.7 * (1 - (d - 12) / (z - 12)) + .3), .9, 0) * (~f.solid), STAR)
    if i == 6: sparks(f, [(CX - 88 + 24 * math.cos(j * 1.9 + 2), GROUND - 48 + 22 * math.sin(j * 1.9 + 2), 1.1 if j % 2 else .8) for j in range(9)], STAR)
    return f
SPREAD = dict(e1=(27., -9.), h1=(40., -21.), g1=-.9, fist=0., e2=(-25., -6.), h2=(-37., -10.), k1=(-15., 24.), b1=(-22., 39., .35), k2=(14., 27.), b2=(25., 37., -.55))
CT = steps(BASE, None, dict(t=.08, r=.24, e1=(20, 5), h1=(5, 5), g1=3.0, fist=.7, hd=(-3, -24, -.14), brow=.2), dict(t=.16, r=.20, h1=(1, 3), e1=(18, 8), hd=(-3, -23, -.2), gauge=.55, wink=.3), dict(t=.25, r=.24, puff=.35, gauge=.75, e1=(23, -2), h1=(24, -14), g1=-1.2, fist=.2, wink=0., talk=.8, brow=-.8, hd=(-3, -25, 0.)), dict(SPREAD, t=.33, puff=.85, gauge=1., r=.10, y=64, hd=(-3, -28, .04), talk=1., star=1.15), dict(t=.42, puff=1.12, r=.02, hd=(-3, -30, .06), talk=.2, brow=-.5), dict(t=.5, puff=1.02, r=-.04, hd=(-3, -29, .04)), dict(t=.58, puff=1.08, r=-.02, brow=-.3), dict(t=.67, puff=.86, r=.06, hd=(-3, -28, 0.), wink=.9), dict(t=.75, puff=.45, r=.16, hd=(-3, -26, -.02), wink=0., gauge=.7, e1=(24, -6), h1=(32, -20), g1=-1.2, e2=(-22, -2), h2=(-33, -2), brow=0., talk=0.), dict(t=.88, puff=.12, r=.25, gauge=.4, e1=(22, -4), h1=(28, -20), g1=-1.4, e2=BASE['e2'], h2=BASE['h2'], k1=(-18, 19), b1=(-18, 35, .2), k2=(9, 27), b2=(21, 33, -.8), star=1.), None)
def cast(i):
    if i in (0, 11): return idle(0)
    f = figure(**CT[i]); u = CT[i]['puff']
    if 4 <= i <= 8:                                                # a skin of light that keeps the shape of the suit
        m = f.solid.copy(); R = []
        for n in range(8): m = grow(m); m = grow(m) if n % 2 else m; R.append(m)
        n_ = noise(X * .12 + i * 1.7, Y * .12 - i, 51); f.glow(np.where(R[3] & ~R[2], .5 + .5 * (n_ - .3), 0) + np.where(R[5] & ~R[3] & (n_ > .5) & (BAYER > .45), .34, 0) + np.where(R[7] & ~R[5] & (n_ > .62) & (BAYER > .7), .2, 0), STAR)
    if 3 <= i <= 9:                                                # Fsss
        q = f.p; c, s = math.cos(q['r']), math.sin(q['r'])
        for (a, b), z in (((-15 * (1 + .3 * u), -17), -2.5), ((22, 12), .9)): x, y = CX + q['x'] + a * c - b * s, GROUND - q['y'] + a * s + b * c; f.smoke([(x + (5 + 6 * n) * math.cos(z) + (n % 2), y + (5 + 6 * n) * math.sin(z), (1.4 + 1.1 * n) * min(1, .5 + .5 * u), 1.) for n in range(4 if i % 2 else 3)], GAS, seed=2 + i)
    return f
HT = steps(BASE, dict(t=.1, x=8, y=64, r=.85, star=.75, wink=.7, talk=.9, brow=-1., e1=(24, -12), h1=(30, -30), g1=-1.5, fist=0., e2=(-22, -10), h2=(-33, -14), pole=.4, k1=(-20, 14), b1=(-28, 28, .4), cord=((25, -2), (42, 6), (54, 18), (48, 34), (54, 52), (66, 61))), dict(t=.2, x=16, y=67, r=1.75, pole=1.3, k1=(-19, 12), b1=(-25, 25, .5), k2=(2, 26), b2=(10, 38, -.4)), dict(t=.35, x=20, y=69, r=3.1, wink=0., star=.9, talk=.6, pole=2.7, k1=(-17, 13), b1=(-20, 28, .3), cord=((25, -2), (20, 0), (34, 14), (38, 34), (44, 52), (60, 61))), dict(t=.5, x=16, y=67, r=4.5, pole=4.1, talk=.5, k1=(-18, 15), b1=(-18, 31, .2), cord=((25, -2), (12, -18), (34, 2), (42, 26), (40, 50), (56, 61))), dict(t=.65, x=9, y=65, r=5.7, pole=5.7, talk=.2, brow=.4, e1=(23, -6), h1=(29, -22), k2=(6, 27), b2=(16, 33, -.8), cord=((25, -2), (40, 0), (46, 22), (36, 38), (36, 56), (50, 61))), dict(t=.85, x=3, y=64, r=6.45, pole=6.15, talk=0., brow=.3, star=1., e1=BASE['e1'], h1=(27, -21), g1=-1.45, fist=.2, e2=BASE['e2'], h2=BASE['h2'], k1=(-19, 16), b1=(-18, 32, .15), k2=BASE['k2'], b2=BASE['b2'], cord=((25, -2), (38, 13), (44, 28), (32, 41), (34, 57), (48, 61))), None)
def hurt(i): return idle(0) if i == 6 else figure(**HT[i])
def out(k): return tuple((x0 + (dx + 4 * math.sin(k * 5 + n)) * k, y0 - dy * k, z * min(1., .5 + k)) for n, (x0, y0, dx, dy, z) in enumerate(((-20, -88, -26, 34, 6.), (-10, -90, 2, 44, 7.), (-22, -80, -44, 16, 3.4), (-14, -84, 22, 30, 3.), (-24, -84, -36, 40, 2.6), (-8, -82, 34, 48, 3.)))) if k > 0 else ()
DT = steps(BASE, dict(HT[0]), dict(HT[0], t=.2, x=14, r=1.0, y=66, h1=(28, -34)), dict(t=.28, x=11, y=66, r=.55, hd=(-3, -25, 0.), crack=.45, wink=0., talk=1., brow=-1.2, e1=(22, 0), h1=(8, -12), g1=3.6, fist=0., e2=(-24, -8), h2=(-34, -10), pole=.1), dict(t=.36, x=8, y=65, r=.38, crack=1., star=.95, e1=(20, 4), h1=(2, -5), g1=3.7, cord=BASE['cord'], pole=-.1), dict(t=.44, r=.28, y=66, crack=1.1, leak=.35, talk=.6), dict(t=.52, r=.22, y=66, leak=.75, talk=0., puff=-.15, h1=(12, 10), g1=2.2, e1=(19, 4)), dict(t=.6, x=8, y=60, r=.34, leak=1., puff=-.45, k1=(-12, 22), b1=(-8, 36, 0.), k2=(8, 26), b2=(16, 36, -.5), h1=(16, 18), pole=-.5, h2=(-32, 8), e2=(-22, 4)), dict(t=.7, x=8, y=43, r=.62, puff=-.75, k1=(-14, 21), b1=(-14, 36, .1), k2=(2, 26), b2=(6, 40, -.1), h1=(20, 14), e1=(19, 2), pole=-.95, h2=(-30, 12), hd=(-2, -23, .1), cord=((25, -2), (40, 8), (50, 24), (40, 40), (44, 58), (56, 61))), dict(t=.8, x=8, y=22, r=1.05, puff=-.9, k1=(-13, 20), b1=(-9, 36, .5), k2=(-2, 25), b2=(4, 40, .3), h1=(24, -6), e1=(20, -4), pole=-1.35, h2=(-20, 16), e2=(-19, 6), cord=((22, 2), (44, 40), (52, 48), (48, 56), (52, 60), (60, 61))), dict(t=.9, x=8, y=16, r=1.36, puff=-1., hd=(-7, -24, .10), h1=(15, -20), e1=(16, -6), g1=-1.2, k1=(-6, 20), b1=(-3, 36, .2), k2=(5, 22), b2=(8, 38, .1), h2=(-7, 16), e2=(-13, 4), pole=-1.52), dict(t=1., y=14, r=1.44, hd=(-9, -24, .0)), dict(t=1.1), dict(t=1.2))
def death(i):
    f = figure(**{**DT[min(i, len(DT) - 1)], 'free': out(min(1.3, max(0., (i - 3.5) / 5.)) * (i < 14))})
    if i in (8, 9): dust(f, CX + 4, GROUND - 1, 8, 34, .8 if i == 8 else .5, 4, GAS)
    f.gone = {11: .10, 12: .27, 13: .47, 14: .68, 15: .90, 16: 9}.get(i, 0); return f
CLIPS = dict(idle=(idle, 24), attack=(attack, 10), cast=(cast, 12), hurt=(hurt, 7), death=(death, 17)); STRIKES = dict(attack=[5]); VOICE, LIGHT, BITS = 'glassgolem', STAR, SUIT
