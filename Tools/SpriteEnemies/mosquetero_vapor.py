"""Mosquetera de Vapor: she aims at whoever has left the shield at home. The musket boils; she does not."""
import kit; CANVAS = (330, 174, 214, 154); kit.canvas(*CANVAS)
from kit import *
BLUE = ramp('0e1336', '1d2f7c', '2f58c0', '5e8eea', 'aeccfc'); WHITE = ramp('3a4266', '8590b2', 'c8cfde', 'f8f6ee'); RED = ramp('3a0a20', '84182e', 'cc2f3c', 'f46a58', 'ffb49a'); SKIN = ramp('341826', '7a3c36', 'b86e4a', 'e2a06c', 'fad29c'); HAIR = ramp('120b1c', '2c1a36', '553458', '8c5f80'); BRASS = ramp('33180f', '7c481c', 'c4862e', 'f0c456', 'fff2b4')
STEEL = ramp('161a2a', '444d66', '8a96ac', 'd6dee6'); HIDE = ramp('1e1018', '4e2a26', '8a5236', 'c48c5a'); STEAM = ramp('6e7ea2', 'a4b4cc', 'd8e2ec', 'ffffff'); EYE = ramp('0c5a5a', '1fb0a0', '9cf4d8')
PALETTE = BLUE + WHITE + RED + SKIN + HAIR + BRASS + STEEL + HIDE + EYE + STEAM
#  x, y, lean, sq: she, from the boots up; g, ga: the grip of the musket and how high its mouth looks; fh: where along the barrel her far hand is; el, el2: near and far elbow; head, hat: displacement and turn; f1, f2: boots; k1, k2: knees
#  rest: where the foot of its fork is planted; fork: how that fork hangs when it is in the air; plume, cape, braid: what arrives late; hot: pressure 0..1; aim: the near eye shut; tip: a hand at the brim of her hat; fog: her own cloud
BASE = dict(x=0., y=0., lean=0., sq=1., wide=1., g=(3., -46.), ga=.05, fh=38., el=(23., -45.), el2=(-20., -44.), head=(0., 0., 0.), hat=(0., 0., 0.), f1=(-15., 0.), f2=(14., 0.), k1=(-10., -21.), k2=(12., -21.), rest=-46., fork=None, plume=0., cape=0., braid=0., hot=.35, eye=1., aim=0., brow=0., mouth=0., tip=None, fog=(), fogk=0., soot=0., t=0.)
def figure(**kw):
    p = dict(BASE); p.update(kw); f = Fig(); at = bend(p['x'], p['y'], p['lean'], p['sq'], p['wide'], 84.); P = lambda *L: [at(q) for q in L]; G = lambda *L: [(CX + q[0], min(GROUND + .5, GROUND + q[1])) + tuple(q[2:]) for q in L]; pl, cp, bd = p['plume'], p['cape'], p['braid']
    hd = about((-3, -62), p['head'][2], p['head'][:2]); K = lambda *L: P(*[hd(q) for q in L]); ht = about((0, -80), p['hat'][2], (p['hat'][0], p['hat'][1] - 2.4)); N = lambda *L: K(*[ht(q) for q in L])
    ga = p['ga']; cg, sg = math.cos(ga), math.sin(ga); gx, gy = P(p['g'])[0]; M = lambda *L: [(gx - u * cg + v * sg, min(GROUND + .5, gy - u * sg - v * cg)) + tuple(z) for u, v, *z in L]
    # short cape, thrown over the far shoulder and flying behind her
    f.form(P((-8, -60), (8, -61), (17, -56), (25 + cp * .3, -44), (31 + cp * .7, -30), (40 + cp * 1.2, -17, 1), (31 + cp, -18.6), (25 + cp, -14, 1), (18 + cp * .7, -19), (8 + cp * .4, -17), (2, -30)), BLUE, 9, -.10); f.form(P((8, -30), (16 + cp * .4, -28), (25 + cp, -15), (18 + cp * .7, -19), (8 + cp * .4, -17)), RED, 4, -.12)
    for a, b, c in (((14, -52), (20 + cp * .4, -36), (28 + cp, -19)), ((9, -50), (13 + cp * .3, -34), (18 + cp * .7, -21))): f.stroke(P(a, b, c), BLUE[0], .9); f.stroke([(x + 1.6, y) for x, y in P(a, b, c)], BLUE[3], .55)
    # boots with a wide fold, and puffed breeches
    def leg(hip, kn, g, lo):
        h, k, (x, y) = P(hip)[0], P(kn)[0], G(g)[0]; a_ = (x + .5, y - 9); q = math.hypot(a_[0] - k[0], a_[1] - k[1]) or 1; dx, dy = (a_[0] - k[0]) / q, (a_[1] - k[1]) / q; q = math.hypot(k[0] - h[0], k[1] - h[1]) or 1; tx, ty = (k[0] - h[0]) / q, (k[1] - h[1]) / q; S = lambda *L: [(k[0] + dx * u - dy * v, k[1] + dy * u + dx * v) for u, v in L]
        f.limb([h, ((h[0] + k[0]) / 2 - ty * 1., (h[1] + k[1]) / 2 + tx * 1. - 1), k], (8.4, 9.2, 7.6), WHITE, lo - .02, n=30)
        for v in (-3.6, 1.6): f.stroke([(h[0] - ty * v + tx * 5, h[1] + tx * v + ty * 5), ((h[0] + k[0]) / 2 - ty * v * 1.3, (h[1] + k[1]) / 2 + tx * v * 1.3), (k[0] - ty * v - tx * 3, k[1] + tx * v - ty * 3)], WHITE[1], .7)
        f.limb([S((1, 0))[0], ((k[0] + a_[0]) / 2 + dy * .8, (k[1] + a_[1]) / 2 - dx * .8), a_], (6., 5.2, 4.6), HIDE, lo, n=30)
        f.form([(x - 4, y - 11), (x + 5, y - 11), (x + 5.4, y - 4), (x + 5.6, y + .5, 1), (x + 1.8, y + .5, 1), (x + .6, y - 1.8), (x - 4, y + .5), (x - 11, y + .5), (x - 12.4, y - 2), (x - 6, y - 5)], HIDE, 5, lo + .06); f.stroke([(x - 11, y - .6), (x - 4, y - .6)], HIDE[0], .6)
        f.form(S((-2.6, -8.6), (-.4, 0), (-2.6, 8.4), (4, 7.6), (7.4, .4), (4, -7.6)), HIDE, 4, lo + .16); f.stroke(S((3, -7), (6, 0), (3, 7)), HIDE[1], .6); f.slab([(x - 4, y - 6.4), (x - .6, y - 6.8), (x - .4, y - 3.6), (x - 3.8, y - 3.2)], BRASS, .7, .3)
    leg((7, -35), p['k2'], p['f2'], -.16)
    # braid, under the hat and over the cape
    B = [K((7, -74))[0], *P((20 + bd * .4, -68), (30 + bd, -56), (32 + bd * 1.8, -41))]; f.limb(B, (6.4, 5.8, 4.8, 2.6), HAIR, .04, lambda q, d: .26 * np.abs(np.sin(q * 22 + d * 1.6)) - .1, n=60); q = B[-1]; f.form([(q[0] - 3, q[1] - 2), (q[0] + 3, q[1] - 2), (q[0] + 5 + bd * .4, q[1] + 6, 1), (q[0] + .6, q[1] + 3), (q[0] - 4 + bd * .4, q[1] + 7, 1)], RED, 2, .08)
    # far arm: a wide sleeve that goes along under the barrel
    fh = M((p['fh'], -3.4))[0]; s2, e2 = P((-9, -56))[0], P(p['el2'])[0]; q = (e2[0] * .35 + fh[0] * .65, e2[1] * .35 + fh[1] * .65); f.limb([s2, e2, q], (5.6, 6.8, 5.4), WHITE, -.12, n=34); f.limb([q, fh], (3.2, 3.), SKIN, -.08, n=12); f.orb(q[0], q[1], 4.4, 4.8, WHITE, .0)
    # the fork it rests on
    t_ = M((49, -3.2))[0]; a = p['fork']; o_ = G((p['rest'], 0))[0] if a is None else (t_[0] + 43 * math.sin(a), min(GROUND, t_[1] + 43 * math.cos(a))); l_ = math.hypot(t_[0] - o_[0], t_[1] - o_[1]) or 1; c, s = (t_[0] - o_[0]) / l_, (o_[1] - t_[1]) / l_; R = lambda u, v: (o_[0] + c * u - s * v, o_[1] - s * u - c * v); f.limb([R(0, 0), R(l_ / 2, 0), R(l_ - 4, 0)], (1.5, 1.5, 1.5), HIDE, .1, n=40); f.limb([R(l_ + 3, 5), R(l_ - 1.6, 4.6), R(l_ - 4, 0), R(l_ - 1.6, -4.6), R(l_ + 3, -5)], (1.1, 1.4, 1.6, 1.4, 1.1), STEEL, .1, n=30); f.slab([R(0, -2), R(0, 2), R(4, 1.6), R(4, -1.6)], STEEL, .6)
    leg((-5, -35), p['k1'], p['f1'], .04)
    # tabard: bust, waist and the skirt that opens over the breeches
    w = f.form(P((-11, -60), (-15, -55), (-15, -50), (-10, -44), (-13, -37), (-17, -31, 1), (-6, -28), (4, -27.6), (16, -31, 1), (13, -37), (9, -44), (12, -51), (11, -59), (2, -63)), BLUE, 8, .06); f.stroke(P((-16.4, -32.4), (-6, -29.4), (4, -29), (15.4, -32.2)), WHITE[3], .7); f.stroke(P((-11, -41), (-10, -35), (-11, -30)), BLUE[1], .8); f.stroke(P((6, -41), (7, -35), (6, -29)), BLUE[1], .8); f.stroke(P((-12.6, -51.4), (-8, -48.6), (-3.6, -50.6)), BLUE[1], .7)
    q = P((-6.6, -54))[0]; f.flat((np.abs(X - q[0]) < 1.1) & (np.abs(Y - q[1]) < 4.6) | (np.abs(Y - q[1]) < 1.1) & (np.abs(X - q[0]) < 4.), WHITE[3])
    f.form(P((-10.6, -45.4), (0, -43.4), (10, -45.6), (11, -40.6), (0, -38.6), (-11.4, -40.6)), RED, 3, .06); f.stroke(P((-10, -43), (0, -41), (10, -43)), RED[1], .5)
    f.form(P((8, -43), (14, -41), (18 + cp * .5, -32), (17 + cp * .7, -25, 1), (13 + cp * .5, -31), (10 + cp * .4, -26, 1), (8, -34)), RED, 3, .0)
    # head: chin up, one eyebrow higher than the other
    f.form(K((-6, -64), (4, -65), (5, -58), (-5, -57)), SKIN, 3, -.14)
    f.form(P((-15, -57), (-9, -62), (0, -60.4), (8, -62.6), (13, -57), (7, -53.6), (4, -56), (0, -53), (-4, -56), (-9, -53)), WHITE, 3, .12); f.stroke(P((-11, -56), (-5, -58), (1, -56.6), (8, -58)), WHITE[1], .6)
    f.form(K((-1, -84), (10, -84), (14, -74), (13, -64), (8, -58), (3, -60), (3, -70)), HAIR, 5, .06); f.stroke(K((8, -80), (10, -72), (8, -62)), HAIR[3], .6)
    h = f.form(K((-15, -84), (-15.6, -76), (-14.8, -69), (-12, -63.4), (-8.4, -61), (-3.6, -62), (2.6, -66.4), (6, -73), (6, -84)), SKIN, 7, .13); so = p['soot']
    f.form(K((-13, -75), (-16.4, -71.4), (-17.2, -69.4), (-15, -68), (-12, -69)), SKIN, 2, .16); f.stroke(K((-15.8, -68), (-13.6, -67.6)), SKIN[1], .5)
    if so > 0: z = ring(K((-19, -70), (-15, -76), (-15.6, -84), (7, -84), (7, -72), (2, -65), (-4, -61), (-13, -62))) & f.solid & (f.rgb[..., 0] > 40) & (noise(X * .22, Y * .26, 4) > 1 - .95 * so) & (np.hypot((X - K((-6, -70))[0][0]) / 12, (Y - K((-6, -70))[0][1]) / 11) < 1.3); f.flat(z, HAIR[1]); f.flat(z & (relief(h, 7) > .62) & (BAYER < .6), HAIR[2])
    f.form(K((-15.6, -78), (-15.8, -86), (-10, -91), (-1, -92.6), (8, -89), (12.6, -80), (8, -78), (3, -82), (-3, -80.6, 1), (-8, -83.4), (-12, -81)), HAIR, 5, .06); f.stroke(K((-12, -86), (-5, -89.6), (3, -89)), HAIR[3], .7)
    f.form(K((4.4, -75), (7, -76), (8, -72.4), (5.4, -69.6)), SKIN, 2, .02); q = K((6.6, -67.6))[0]; f.orb(q[0], q[1], 1.6, 1.8, BRASS, .3)
    for u, w_, near in ((-11.4, 2.7, 0), (-3.4, 3.9, 1)):
        o = p['eye'] * ((1 - p['aim']) if near else 1); q = K((u, -73.4))[0]
        if o > .25:
            z = (np.hypot((X - q[0]) / w_, (Y - q[1]) / (3.7 * min(1.15, o))) < 1) & h; f.flat(z, WHITE[3]); f.flat(z & (np.hypot((X - q[0] + 1.2) / 1.9, (Y - q[1] - .2) / 2.9) < 1), EYE[0]); f.flat(z & (np.hypot(X - q[0] + 1., Y - q[1] - .4) < 1.1), HAIR[0]); f.flat(z & (np.abs(X - q[0] + 2.) < .6) & (np.abs(Y - q[1] + 1.2) < .6), EYE[2]); f.stroke(K((u - w_ - .4, -73.8 - 1.4 * o), (u, -74.4 - 3 * o), (u + w_ + (2.4 if near else .4), -74.6 - 1.6 * o)), HAIR[0], .8)
        else: f.stroke(K((u - w_, -73.4), (u, -72), (u + w_ + (2 if near else 0), -74)), HAIR[0], .8)
    b = p['brow']; f.stroke(K((-14.6, -79.6 + b * .6), (-11, -80.2 + b)), HAIR[1], .7, h); f.stroke(K((-6.8, -80 + b), (-2.6, -82), (2.4, -80.4)), HAIR[1], .8, h)
    m = p['mouth']; (f.flat(ring(K((-13, -66), (-8, -66.4), (-4.4, -66), (-6, -64.4 + 2 * m), (-10, -63.6 + 2.4 * m))) & h, RED[0]), f.stroke(K((-12.4, -65.6 + 1.6 * m), (-9.6, -64 + 2.4 * m), (-5.6, -65 + 1.8 * m)), RED[2], .7, h)) if m > .2 else (f.stroke(K((-13.4, -64.8), (-10, -64.6), (-6.4, -65.4), (-3.6, -67.2)), RED[1], .75, h), f.stroke(K((-11.6, -63.6), (-8.4, -63.8)), RED[2], .6, h))
    q = K((-1.4, -68.4))[0]; f.flat((np.hypot((X - q[0]) / 3, (Y - q[1]) / 1.6) < 1) & h & (BAYER < .5), RED[3]); q = K((-3.2, -65))[0]; f.flat((np.abs(X - q[0]) < .6) & (np.abs(Y - q[1]) < .6), HAIR[0])
    # hat with an ostrich in it
    L = N((4, -86), (8 - pl * .1, -94), (18 - pl * .1, -99), (31 + pl * .4, -96), (41 + pl * 1., -86), (44 + pl * 1.7, -73))
    m_, v_, u_, d_ = tube(L, (2.6, 6., 8., 8., 6.4, 1.6), 70); ed = 1 - .22 * (np.sin(u_ * 74) > .1); m_ = d_ < ed; f.part(m_, RED, v_ + .08 + .12 * np.sin(u_ * 74 + d_ * 2.4)); f.stroke(L[:-1], RED[4], .55, n=60)
    f.form(N((-10, -81), (-10.6, -92), (-4, -97.6), (5, -96.4), (12, -90), (13, -80)), BLUE, 6, -.02); f.form(N((-11, -86.4), (0, -84.6), (13, -87), (13.6, -82), (0, -79), (-12, -80.6)), RED, 2, .02); q = N((-4.6, -83.4))[0]; f.orb(q[0], q[1], 3.4, 3.4, BRASS, .1); f.flat(np.hypot(X - q[0], Y - q[1]) < 1.3, BRASS[0])
    f.form(N((-29, -76, 1), (-23, -81), (-12, -83.4), (0, -81), (12, -83), (24, -91), (31, -96, 1), (28, -86), (18, -79.4), (6, -76.4), (-8, -76), (-20, -74)), BLUE, 4, .10); f.stroke(N((-28, -76), (-19, -75.2), (-7, -77), (6, -77.6), (18, -80.6), (27, -87)), WHITE[2], .6)
    # the musket: walnut, a long barrel with a trumpet at the end, and a kettle where other people keep the powder
    f.form(M((8, 3.4), (2, 3), (-6, 2.4), (-22, 4, 1), (-24, -8, 1), (-14, -6.6), (-6, -3.6), (0, -8), (4, -7), (6, -3.4), (36, -3.4), (36, .4)), HIDE, 4, .10, .2); f.stroke(M((-22.6, 3), (-23.6, -7)), BRASS[3], .9); f.stroke(M((-18, .6), (-8, -1), (4, .8)), HIDE[1], .6)
    f.slab(M((8, 2.6), (62, 2.2), (62, -1.6), (8, -2)), STEEL, .56); f.stroke(M((8, 1.8), (62, 1.5)), STEEL[3], .5); f.stroke(M((36, -1.6), (62, -1.3)), STEEL[0], .5)
    for u in (33, 47): f.slab(M((u, 3.4), (u + 3, 3.4), (u + 3, -3.6), (u, -3.6)), BRASS, .7, 0, .3)
    f.form(M((60, 2.6), (66, 4), (71, 7.4, 1), (71, -6.4, 1), (66, -3), (60, -2)), BRASS, 3, .06); f.stroke(M((71, 6.6), (71, -5.8)), BRASS[0], .7)
    q = M((19, .6))[0]; k = p['hot']; r_ = 9.2 + .7 * k; f.limb(M((25, 6), (29, 12), (35, 13)), (2.4, 2.2, 2.6), BRASS, .02, n=20); f.orb(q[0], q[1], r_, r_, BRASS, .02); f.stroke(M((10.4, 4.6), (19, 6.4), (27.6, 4.6)), BRASS[1], .7); f.stroke(M((10.6, -4), (19, -5), (27.4, -4)), BRASS[1], .7)
    for u in (13, 19, 25): z = M((u, -7.2 + .06 * (u - 19) ** 2))[0]; f.glow(np.where((np.abs(X - z[0]) < 1.2) & (np.abs(Y - z[1]) < 1.7), .62 + .4 * k, 0), FIRE)
    z = M((19, 1.2))[0]; f.orb(z[0], z[1], 4.4, 4.4, STEEL, -.2); f.flat(np.hypot(X - z[0], Y - z[1]) < 3.4, WHITE[3]); f.flat((np.hypot(X - z[0], Y - z[1]) < 3.4) & (X - z[0] > 1.2) & (Y < z[1] + 1.4), RED[2]); n_ = 3.6 - 3.4 * k; f.stroke([z, (z[0] + 2.8 * math.cos(n_), z[1] - 2.8 * math.sin(n_))], HAIR[0], .6)
    f.limb(M((11, 7), (10, 12)), (1.8, 2.), BRASS, .1, n=10); f.stroke(M((7, 12.6), (13, 12.6)), BRASS[4], .8)
    # near arm: white linen, a cuff of lace, and the hand on the trigger (or at the brim of the hat)
    s1 = P((9, -57))[0]; hn = K(p['tip'])[0] if p['tip'] else M((-1, -2.6))[0]; e1 = P(p['el'])[0]; q = (e1[0] * .30 + hn[0] * .70, e1[1] * .30 + hn[1] * .70)
    f.limb([s1, ((s1[0] + e1[0]) / 2 + 2, (s1[1] + e1[1]) / 2 - 1), e1, q], (6.4, 7.6, 7.4, 5.4), WHITE, .06, n=50); f.stroke([(s1[0] - 1, s1[1] + 4), (e1[0] - 3, e1[1] - 1), ((e1[0] + q[0]) / 2, (e1[1] + q[1]) / 2 + 1)], WHITE[1], .7); f.form([(s1[0] - 7, s1[1] + 1), (s1[0] - 3, s1[1] - 6), (s1[0] + 4, s1[1] - 6), (s1[0] + 8, s1[1] + 1), (s1[0] + 1, s1[1] + 4)], BLUE, 4, .12); f.stroke([(s1[0] - 6, s1[1] + 1.4), (s1[0] + 1, s1[1] + 3.2), (s1[0] + 7, s1[1] + 1)], WHITE[3], .6)
    f.limb([q, hn], (3.2, 3.2), SKIN, .1, n=12); f.orb(hn[0], hn[1], 3.7, 3.4, SKIN, .14); a = math.atan2(hn[1] - q[1], hn[0] - q[0]); c, s = math.cos(a), math.sin(a)
    for k_ in (-1.4, .4, 2.): f.stroke([(hn[0] + c * 1 - s * k_, hn[1] + s * 1 + c * k_), (hn[0] + c * 4 - s * k_, hn[1] + s * 4 + c * k_)], SKIN[1], .45)
    f.form([(q[0] - s * 5.6 - c * 2, q[1] + c * 5.6 - s * 2), (q[0] - s * 5 + c * 2.4, q[1] + c * 5 + s * 2.4), (q[0] + c * 3.4, q[1] + s * 3.4), (q[0] + s * 5 + c * 2.4, q[1] - c * 5 + s * 2.4), (q[0] + s * 5.6 - c * 2, q[1] - c * 5.6 - s * 2)], WHITE, 3, .16)
    if p['fog']: f.smoke([(CX + a_, GROUND + b_, r_, 1.) for a_, b_, r_ in p['fog']], STEAM, over=p['fogk'] > .5, seed=int(p['t'] * 7))
    f.p = p; f.muzzle = M((74, .6))[0]; f.valve = M((10, 15))[0]; f.pipe = M((38, 16))[0]; return f
def puffs(f, o, t, n=2, big=4.4, up=20, drift=6):                    # what the kettle breathes out: each puff is born small, swells and is gone
    L = [(o[0] + drift * q * q + 1.6 * math.sin(7 * q), o[1] - up * q, big * (.35 + 1.5 * q) * min(1, 4.4 * (1 - q)), 1.) for q in ((t + k / n) % 1 for k in range(n))]; f.smoke(L, STEAM, seed=2)
def idle(i):
    t, b, l, l2, l3 = sway(i); k = {12: .4, 13: .8, 14: 1, 15: 1, 16: 1, 17: 1, 18: .7, 19: .3}.get(i, 0)      # she measures you along the barrel, and likes what she sees
    f = figure(t=t, sq=1 + .010 * b, lean=.8 * l - 1.6 * k, g=(3 + .3 * l, -46 - .5 * b - .8 * k), ga=.05 + .012 * l2, head=(-1.6 * k + .4 * l2, .3 * l2 + 1.4 * k, .02 * l2 - .07 * k), hat=(0, 0, .02 * l3), el=(23 + .5 * l, -45 - .9 * b - 1.6 * k), plume=1.5 * l3 - k, cape=1.6 * l3, braid=1.2 * l2 + .6 * k, hot=.35 + .10 * math.sin(tau * 2 * t) + .22 * k, eye={6: .5, 7: .1, 8: .55}.get(i, 1.), aim=min(1, 1.2 * k), brow=-.8 * k)
    puffs(f, f.pipe, 2 * t, 2, 3.4, 19, -9); return f
AT = steps(BASE, None, dict(x=3, lean=5, sq=.98, g=(6, -47), ga=.12, fork=.12, head=(0, 0, .04), el=(26, -48), hot=.6, plume=-1, cape=-1.5, braid=-1, brow=.4), dict(x=8, lean=10, sq=.94, g=(11, -46), ga=.02, fork=.35, head=(-2, 2, -.04), el=(31, -46), el2=(-14, -44), hot=.85, aim=1., brow=.8, plume=-2, cape=-3, braid=-2, k1=(-9, -20), f1=(-12, -2)), dict(x=13, lean=14, sq=.88, g=(15, -44), ga=-.04, fork=.5, head=(-3, 3, -.05), el=(35, -44), hot=1., f1=(-8, -5), k1=(-4, -21), f2=(18, 0), k2=(20, -20), plume=-2.6, cape=-4, braid=-3),
    dict(x=-26, y=7, lean=-16, sq=1.05, g=(-1, -49), ga=.02, fork=.9, head=(-2, 0, .02), hat=(1, -2, .06), el=(20, -50), el2=(-22, -47), f1=(-62, -11), k1=(-46, -30), f2=(4, -7), k2=(-10, -24), hot=1.1, aim=0., eye=1.1, brow=1., mouth=.6, plume=6, cape=8, braid=7), dict(x=-37, y=0, lean=-20, sq=.90, g=(-4, -46), ga=-.02, fork=1.1, head=(0, 2, .05), hat=(2, -3, .10), f1=(-66, 0), k1=(-54, -20), f2=(0, 0), k2=(-18, -17), hot=1.2, mouth=1., eye=.8, plume=4, cape=4, braid=3), dict(x=-28, lean=2, sq=.97, g=(6, -46), ga=.42, fork=-.5, head=(2, -1, .14), hat=(4, -9, .22), el=(28, -50), el2=(-16, -52), f1=(-60, -7), k1=(-46, -26), f2=(-2, 0), k2=(-14, -21), hot=.5, mouth=.5, eye=.4, plume=-6, cape=-6, braid=-7),
    dict(x=-18, lean=6, sq=.96, g=(7, -46), ga=.26, fork=.3, head=(1, 0, .06), hat=(1, -1, .04), el=(28, -47), f1=(-38, 0), k1=(-30, -21), f2=(0, 0), k2=(-4, -20), hot=.25, mouth=0., eye=1., brow=0., plume=3, cape=2, braid=2), dict(x=-8, lean=2, sq=.98, g=(4, -46), ga=.14, fork=-.15, head=(0, 0, 0.), hat=(0, 0, -.03), el=(24, -46), el2=(-20, -45), f1=(-26, -3), k1=(-20, -22), f2=(9, 0), k2=(5, -21), plume=1.4, cape=1, braid=.6, brow=-.6), dict(x=-2, lean=0, sq=1., g=(3, -46), ga=.06, fork=None, hat=(0, 0, 0.), el=(23, -45), f1=(-16, 0), k1=(-11, -21), f2=(14, -1), k2=(11, -21), plume=.4, cape=.3, braid=.2, hot=.3, brow=0.))
def attack(i):
    if i == 0: return idle(0)
    f = figure(**{**AT[i], 't': i / 10}); q = f.muzzle; v = f.valve
    if i in (2, 3): f.glow(jet(v[0], v[1], -1.35, 12 + 9 * (i - 2), 5, i * .3) * (~f.solid) * .9, STEAM[1:] + STEAM[-1:])
    if i in (1, 9): puffs(f, f.pipe, i * .37, 2, 3.4, 19, -9)
    if i == 5: g = jet(q[0] + 3, q[1], math.pi, 46, 21, .3, root=.3); f.glow(np.maximum(g, blast(q[0] - 4, q[1], 15, 1.1, 5)) * (~f.solid), FIRE); f.smoke([(q[0] - 42, q[1] - 11, 9, 1.), (q[0] - 34, q[1] + 13, 8, .9), (q[0] - 52, q[1] + 3, 8, 1.), (q[0] - 18, q[1] - 14, 6, .9)], STEAM, seed=3); sparks(f, [(q[0] - 30 - 9 * j, q[1] + 15 * math.sin(j * 2.3), 1.3) for j in range(5)])
    if i in (6, 7): z = i - 6; f.smoke([(CX - 116 - 6 * z + dx, GROUND - 48 - 9 * z + dy, (k - 3 * z) * 1., .95) for dx, dy, k in ((0, 0, 12), (-16, -7, 10), (-13, 10, 9), (14, -9, 9), (13, 9, 7), (-28, 2, 7))], STEAM, seed=4)
    if i == 5: dust(f, CX - 34, GROUND - 1, 7, 34, .8, 2)
    return f
HAND = dict(tip=(14., -83.), el=(32., -66.))
CT = steps(BASE, None, dict(head=(-1, 1, -.05), hot=.7, brow=-.4, g=(3, -45), ga=.07, el=(24, -46)), dict(HAND, lean=2, head=(0, 1, 0.), hat=(0, 1, 0.), hot=1., g=(2, -43), ga=.10, plume=-1, mouth=0., brow=-.8), dict(lean=3, sq=.97, hot=1.15, plume=3, cape=4, braid=3, head=(1, 1, .03), eye=.7), dict(sq=.93, plume=5, cape=7, braid=5, head=(0, 2, .02), eye=.5), dict(sq=.92, plume=6, cape=6, braid=6, aim=1., eye=1., brow=-1.), dict(plume=5, cape=7, braid=5), dict(plume=6, cape=5, braid=6), dict(sq=.94, plume=4, cape=3, braid=4, hot=.6, aim=.4), dict(sq=.97, plume=2, cape=1, braid=1, hot=.3, aim=0., head=(0, 1, 0.)), dict(new=1, hot=.3, plume=-.6, cape=-.6, g=(3, -45.6)), None)
def cast(i):
    if i in (0, 11): return idle(0)
    k = (0, 0, .15, .5, .85, 1., 1.08, 1.1, .95, .7, .4)[i]; a = i * .35
    L = [(x * (.45 + .6 * k) + 3 * math.sin(a + j), -6 - (y * k) + 2 * math.cos(a * 1.3 + j * 2), r_ * k * (1 if i < 8 else 1 - .12 * (i - 7) * (1 + j % 3) * .7)) for j, (x, y, r_) in enumerate(((-58, 6, 17), (-34, 16, 19), (-8, 14, 20), (20, 14, 19), (44, 6, 17), (-46, 34, 15), (-20, 38, 15), (10, 36, 16), (36, 30, 14), (-70, 22, 11), (58, 20, 10)))] if k > .1 else []
    f = figure(**{**CT[i], 't': i / 12, 'fog': tuple(L), 'fogk': 1. if L else 0.}); v = f.valve
    if 2 <= i <= 7: f.glow(jet(v[0], v[1], -1.45, 14 + 5 * min(i, 5), 6, i * .3) * (~f.solid) * (~f.air), STEAM[1:] + STEAM[-1:])
    return f
HT = steps(BASE, dict(x=8, lean=14, sq=.97, g=(9, -41), ga=.42, fork=-.7, head=(3, -1, .20), hat=(4, -9, .30), el=(32, -52), el2=(-10, -56), f1=(-14, -6), k1=(-6, -24), eye=.2, mouth=1., brow=-.6, plume=-6, cape=-7, braid=-6, hot=.9), dict(x=15, lean=18, sq=.94, ga=.5, g=(13, -40), fork=-.3, head=(4, 0, .28), hat=(6, -14, .5), f1=(-7, -9), k1=(2, -24), f2=(18, 0), k2=(19, -21), plume=-8, cape=-8, braid=-8), dict(x=12, lean=6, sq=.95, ga=.36, g=(7, -46), fork=.6, head=(1, 1, .06), hat=(2, -4, .14), el=(28, -47), el2=(-17, -47), f1=(-2, 0), k1=(1, -20), f2=(22, 0), k2=(21, -19), eye=.7, mouth=.5, plume=5, cape=5, braid=5, hot=.6), dict(x=8, lean=-2, sq=.96, ga=.10, g=(3, -45), fork=.1, head=(0, 1, -.05), hat=(0, 1, -.04), el=(24, -45), f1=(-6, 0), k1=(-3, -20), mouth=0., eye=.8, brow=1., plume=2, cape=1, braid=2), dict(x=4, lean=0, sq=.98, ga=.03, head=(0, 0, -.03), hat=(0, 0, 0.), f1=(-11, -2), k1=(-6, -21), f2=(18, 0), k2=(16, -21), eye=1., brow=.8, plume=-1.4, cape=-1, braid=-1), dict(new=1, x=1, brow=.4, plume=.6, cape=.5, f1=(-14, 0), f2=(15, -1)), None)
def hurt(i): return idle(0) if i == 6 else figure(**{**HT[i], 't': i / 7})
#  the kettle whistles, she looks at the gauge, the gauge looks at her
SIT = dict(f1=(-40., 0.), k1=(-22., -11.), f2=(-28., 0.), k2=(-6., -13.))
DT = steps(BASE, dict(HT[0]), dict(HT[1]), dict(HT[2], hot=1.2, eye=1., mouth=.3, brow=-.6, ga=.2), dict(x=9, lean=2, sq=.98, ga=.08, g=(4, -45), fork=.05, head=(-1, 2, -.12), hat=(0, 0, 0.), hot=1.7, eye=1.15, mouth=1., brow=-1.4, f1=(-8, 0), k1=(-2, -20), plume=1, cape=0, braid=0, el=(24, -46), el2=(-19, -45)), dict(x=14, lean=12, sq=.96, ga=.5, g=(12, -48), fork=-.8, head=(3, -2, .16), hat=(3, -16, .3), eye=.2, mouth=1.2, soot=.6, plume=8, cape=-10, braid=-10, f1=(-8, -6), el=(32, -56)), dict(x=12, lean=1, sq=1.01, ga=-.30, g=(6, -42), fork=.3, head=(0, -1, 0.), hat=(1, -25, -.1), eye=1.15, mouth=0., brow=-1.6, soot=1., hot=0., plume=4, cape=1, braid=-4, f1=(-3, 0), k1=(1, -20), f2=(24, 0), k2=(22, -20), el=(24, -42), el2=(-15, -40)), dict(eye=.1, hat=(-1, -6, .10), plume=-6, braid=1), dict(eye=1., hat=(-3, 3, -.12), plume=2, head=(0, 0, .03)), dict(eye=.5, y=-6, lean=4, sq=.94, k1=(-10, -19), f1=(-16, 0), k2=(14, -18), head=(0, 2, .08), hat=(-3, 3, -.10), ga=-.42, g=(4, -38), brow=0.),
    dict(SIT, y=-19, x=15, lean=3, sq=.95, eye=.3, head=(-1, 3, -.10), hat=(-3, 0, .02), g=(10, -34), ga=-.18, fork=-1.3, el=(27, -40), el2=(-12, -34), plume=-4, cape=5, braid=3), dict(y=-20, sq=.90, lean=-4, eye=0., head=(-3, 6, -.26), hat=(-5, 5, -.04), g=(12, -31), ga=-.13, fork=-1.45, plume=3, cape=2, braid=1), dict(sq=.88, lean=-5, head=(-3, 7, -.30), hat=(-6, 6, -.02), plume=1))
def death(i):
    f = figure(**{**DT[min(i, len(DT) - 1)], 't': i / 17})
    if i in (2, 3): v = f.valve; f.glow(jet(v[0], v[1], -1.4, 16 + 10 * (i - 2), 6, i * .3) * (~f.solid), STEAM[1:] + STEAM[-1:]); q = f.muzzle; f.glow(jet(q[0], q[1], 3.1, 8 + 7 * (i - 2), 5, i * .3) * (~f.solid), STEAM[1:] + STEAM[-1:])
    if i == 4: f.glow(blast(CX - 8, GROUND - 52, 40, 1.15, 4) * (~f.solid), FIRE); f.smoke([(CX - 8 + 46 * math.cos(j * .8), GROUND - 54 + 38 * math.sin(j * .8), 9 + 3 * (j % 3), 1.) for j in range(8)], STEAM, seed=5)
    if i in (5, 6, 7): z = i - 5; f.smoke([(CX - 4 + (50 + 6 * z) * math.cos(j * .8), GROUND - 60 - 6 * z + (36 + 4 * z) * math.sin(j * .8), (9 + 3 * (j % 3)) * (1 - .3 * z), .95) for j in range(8)], STEAM, seed=5)
    if i == 7: q = f.muzzle; f.smoke([(q[0] - 5, q[1] - 2, 4, 1.), (q[0] - 10, q[1] - 7, 3, 1.)], STEAM, seed=6)
    if i in (9, 10): dust(f, CX, GROUND - 1, 8, 36, .9 - .35 * (i - 9), 3)
    f.gone = {11: .10, 12: .27, 13: .47, 14: .68, 15: .90, 16: 9}.get(i, 0); return f
CLIPS = dict(idle=(idle, 24), attack=(attack, 10), cast=(cast, 12), hurt=(hurt, 7), death=(death, 17)); STRIKES = dict(attack=[5]); VOICE, LIGHT, BITS = 'duelist', FIRE, BLUE
