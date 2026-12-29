"""Gaitero de las Almenas: all chest, cheeks and conviction. The bag is bigger than his ear for music."""
import kit; CANVAS = (300, 176, 168, 156); kit.canvas(*CANVAS)
from kit import *
TARTAN = ramp('0c1c1c', '15403a', '22705a', '4aa070', '9ad08a'); LINE = ramp('e8c84a', 'b03a30'); GINGER = ramp('3c1010', '8c2c14', 'd05a1c', 'f49438', 'ffcc74'); SKIN = ramp('3a1a30', '8a3c40', 'cc6a54', 'ee9c78', 'ffd4a8'); LINEN = ramp('3a3c58', '8286a2', 'c4c8d2', 'f6f2e6'); EBONY = ramp('140c18', '38202c', '64383c', '9a6450'); IVORY = ramp('6a5c60', 'c8b898', 'fdf2d4'); FUR = ramp('1a141c', '48404a', '8c8484', 'd0c8c0'); NOTE = ramp('1c5a3c', '3cb060', 'a8f070', 'f8ffc8'); BAG = ramp('1e0824', '4a1240', '821e56', 'b84070', 'e88ca0')
PALETTE = TARTAN + LINE + GINGER + SKIN + LINEN + EBONY + IVORY + FUR + BAG
#  bag: how much air is in it (0 flat, 1 as he walks, 2.4 a balloon); dr: where the drones point, fan: how far they open; ck: air in the cheeks; k1, f1 / k2, f2: knee and foot of each leg; bon: the bonnet, moved and turned; e, h: elbow of the squeezing arm and hand on the chanter
BASE = dict(x=0., y=0., lean=0., sq=1., wide=1., chest=0., head=(0., 0., 0.), bon=(0., 0., 0.), ck=1., bag=1., bo=(0., 0.), dr=-1.18, fan=.24, e=(28., -43.), h=(-21., -33.), e2=(-22., -50.), k1=(-4., -16.), f1=(-8., 0., 0.), k2=(14., -16.), f2=(15., 0., 0.),
            eye=1., look=(-.6, -.1), brow=0., hem=0., cord=0., steam=0., pipe=1., toot=0., t=0., burst=0., up=(0., 0.))
def figure(**kw):
    p = dict(BASE); p.update(kw); f = Fig(); at = bend(p['x'], p['y'], p['lean'], p['sq'], p['wide'], 78.); P = lambda *L: [at(q) for q in L]; ch = p['chest']; bg = p['bag']
    def plaid(m, v, o, a=0., k=1.):                               # the cloth of his clan: two greens, a yellow thread and a red one
        c, s = math.cos(a), math.sin(a); u, w = (X - o[0]) * c + (Y - o[1]) * s + 200, -(X - o[0]) * s + (Y - o[1]) * c + 200; b = (np.floor(u / 4) % 3 == 0) | (np.floor(w / 4) % 3 == 0); f.ink(m & b, TARTAN, v * .72 - .06)
        for g, z in (((np.floor(u) % 12 == 7), 0), ((np.floor(w) % 12 == 7), 0), ((np.floor(u) % 12 == 1), 1), ((np.floor(w) % 12 == 1), 1)): q = m & g & (v > .22); f.rgb[q] = LINE[z] if z == 0 else LINE[1]
    # drones: three chimneys tied together, each with its ivory
    ax = .55 * (bg - 1); O = at((12 + p['bo'][0] + 1.5 * ax + p['up'][0], -58 + p['bo'][1] - 7 * ax + p['up'][1]))
    def drone(k):
        a = p['dr'] + p['fan'] * (k - 1); L = (41, 37, 32)[k]; c, s = math.cos(a), math.sin(a); o = (O[0] + (k - 1) * 4.4, O[1] + abs(k - 1) * 1.); D = lambda *Q: [(o[0] + u * c - v * s, min(GROUND + .6, o[1] + u * s + v * c)) for u, v in Q]; lo = (.02, .10, -.06)[k]
        f.limb(D((-4, 0), (L * .5, 0), (L, 0)), (2.5, 2.1, 2.3), EBONY, lo + .06, n=40); f.form(D((L - 4, -2.6), (L + 1, -4), (L + 5, -3.6), (L + 5, 3.6), (L + 1, 4), (L - 4, 2.6)), EBONY, 3, lo + .14); f.form(D((L + 3.6, -4), (L + 6.4, -3.6), (L + 6.4, 3.6), (L + 3.6, 4)), IVORY, 2, .2)
        for z, w in ((.16, 3.6), (.44, 3.2), (.50, 3.2), (.74, 3.2)): u = L * z; f.form(D((u - 1.6, -w), (u + 1.6, -w), (u + 1.6, w), (u - 1.6, w)), IVORY, 2, .16)
        return D((L * .56, 0))[0], D((L + 7, 0))[0], a
    far = drone(2); mid_ = drone(1)
    # his far arm, that reaches the chanter from the other side
    hb = (p['h'][0] + 3.6, p['h'][1] - 8); f.limb(P((-9, -56), ((-9 + p['e2'][0]) / 2, (-56 + p['e2'][1]) / 2 - 1), p['e2'], hb), (6., 5.4, 4.4, 3.), SKIN, -.14, n=34); f.form(P((-6, -62), (-14 - ch, -60), (p['e2'][0] - 3.4, p['e2'][1] - 2), (p['e2'][0] + 1, p['e2'][1] + 5), (-9, -48)), LINEN, 5, -.10)
    def shank(hp, k, q, lo):                                       # a calf like a ham, a sock with its garter, a shoe with its laces
        K, h_ = at(k), at(hp); o = (CX + q[0], GROUND + q[1]); c, s = math.cos(q[2]), math.sin(q[2]); B = lambda *L: [(o[0] + u * c - v * s, min(GROUND + .6, o[1] + u * s + v * c)) + tuple(z) for u, v, *z in L]; an = B((1.5, -4))[0]; d = (an[0] - K[0], an[1] - K[1]); n = math.hypot(*d) or 1; d = (d[0] / n, d[1] / n); S = lambda u, w: (K[0] + d[0] * u - d[1] * w, K[1] + d[1] * u + d[0] * w)
        f.limb([h_, ((h_[0] + K[0]) / 2, (h_[1] + K[1]) / 2), K, S(4, 0)], (7.4, 6., 4.8, 4.4), SKIN, lo + .04, n=26); [f.stroke([S(z, w), S(z + 1.8, w + .5)], GINGER[1], .45) for z, w in ((-1, 2), (0, -1.6), (-4, .4), (-3.4, 3.2), (1.4, .4))]
        f.form([S(4, -4.8), S(7, -6), S(10, -4.6), S(n, -2.8), S(n + 1, 2.8), S(8, 4), S(4, 4.4)], LINEN, 4, lo + .04); f.stroke([S(10, -3.6), S(12, 0), S(10, 3)], LINEN[1], .6); f.form([S(3.4, -5.4), S(6, -5.8), S(6, 5), S(3.4, 4.8)], TARTAN, 2, lo + .12); q_ = S(6, -1); f.slab([(q_[0] - 1.2, q_[1]), (q_[0] + 1.4, q_[1]), (q_[0] + 2, q_[1] + 4), (q_[0] - .4, q_[1] + 4.2)], LINE[1:] * 2, .5)
        f.form(B((-3, -5.4), (4.6, -5.6), (6.6, -2), (6, .5, 1), (-11, .5, 1), (-11.6, -2), (-8, -4)), EBONY, 3, lo + .04); f.stroke(B((-10, -.7), (5.6, -.7)), EBONY[0], .5); [f.stroke(B((-6 + 2 * z, -4.2), (-4.4 + 2 * z, -2)), IVORY[1], .4) for z in range(3)]
    shank((12, -26), p['k2'], p['f2'], -.18); shank((-3, -26), p['k1'], p['f1'], .04)
    # kilt: pleats behind, a flat apron in front, and it swings late
    hm = p['hem']; kl = P((-14 - ch * .4, -40), (-17, -31), (-20 + hm, -21, 1), (-8 + hm, -18.4), (6 + hm, -18), (18 + hm * 1.3, -19.4), (27 + hm * 1.5, -23, 1), (23, -33), (18, -41)); m = f.form(kl, TARTAN, 8, .06); q = at((0, -28)); plaid(m, relief(m, 8) + .1, (q[0] + hm * .6, q[1]), .06)
    for u in (9, 13.6, 18): f.stroke(P((u, -34), (u + 1.6 + hm * .5, -25), (u + 3.4 + hm * 1.2, -19.6)), TARTAN[0], .8); f.stroke(P((u + 1.4, -34), (u + 3 + hm * .5, -25), (u + 4.8 + hm * 1.2, -20)), TARTAN[3], .5)
    f.stroke([(x, y - 1.4) for x, y in P((-19 + hm, -21), (-8 + hm, -18.6), (6 + hm, -18.2), (18 + hm * 1.3, -19.6), (26 + hm * 1.5, -23))], TARTAN[0], .5)
    # trunk: a barrel in shirt and waistcoat
    f.form(P((-9, -66), (-17 - ch, -60), (-21 - 1.7 * ch, -51), (-19 - ch, -42), (-14, -36), (4, -34.6), (18, -37), (21, -48), (18, -60), (8, -67)), LINEN, 10, .06); f.form(P((0, -66), (-6 - ch * .5, -58), (-9 - ch, -47), (-10 - ch * .5, -36, 1), (4, -34), (19, -36.4, 1), (22, -48), (19, -60), (9, -67)), EBONY, 8, .02, .10)
    for y_ in (-56, -49, -42): q = at((-15 - ch * 1.3 + abs(y_ + 49) * .16, y_)); f.flat(np.hypot(X - q[0], Y - q[1]) < 1., LINEN[1])
    f.form(P((-17, -40.4), (2, -37), (20, -40), (20, -35.6), (2, -32.4), (-16, -35.8)), EBONY, 3, .10); q = at((-7, -36.4)); f.slab([(q[0] - 4, q[1] - 3.4), (q[0] + 4, q[1] - 2.8), (q[0] + 4, q[1] + 3.6), (q[0] - 4, q[1] + 3)], IVORY, .8, .2, .3); f.flat((np.abs(X - q[0]) < 1.9) & (np.abs(Y - q[1]) < 1.2), EBONY[0])
    o = at((-7 + hm * .4, -31)); sp = lambda *L: [(o[0] + u + hm * .14 * v, o[1] + v) for u, v in L]; f.form(sp((-5, -2), (5, -2), (7, 4), (5, 10), (0, 12), (-5, 10), (-7, 4)), FUR, 5, .12, .3, 2); f.form(sp((-5.4, -2.6), (5.4, -2.6), (5, 2), (0, 4), (-5, 2)), IVORY, 2, .06); [f.limb(sp((u, 4), (u + hm * .1, 7), (u + hm * .2, 10)), (1.1, 1.1, .7), IVORY, .1, n=10) for u in (-3.4, 0, 3.4)]
    # the bag, squeezed between arm and ribs: a cushion with its own seams and a patch
    w = 1 + .34 * (bg - 1); hh = max(.16, 1 + .46 * (bg - 1)); bx, by = 8 + p['bo'][0] + 2 * ax, -48 + p['bo'][1] - 3.4 * ax; Z = lambda *L: P(*[(bx + u * w, by + v * hh) + tuple(z) for u, v, *z in L])
    m = f.form(Z((-21, -1), (-17, -10), (-5, -14.6), (9, -14), (20, -9), (24, 1), (20, 11), (7, 14), (-9, 13), (-20, 7)), BAG, max(3, 12 * hh), .10, .12, 4)
    for V in (((-20, -4), (-8, -6.6), (8, -7), (22, -3)), ((-19, 5), (-8, 7), (8, 7.4), (21, 5))): f.stroke(Z(*V), BAG[0], .7); f.stroke([(x, y - 1.2) for x, y in Z(*V)], LINE[0], .6)
    f.stroke(Z((-9, -13), (-7, -3), (-9, 11)), BAG[1], .7); f.stroke(Z((15, -11), (17, 0), (15, 11)), BAG[1], .7)
    if bg > .5: f.slab(Z((0, -11), (8, -11.4), (8, -4.4), (.4, -4)), TARTAN, .66, .2); [f.stroke(Z(a_, b_), LINEN[3], .5) for a_, b_ in (((-1, -9.4), (1, -9.4)), ((-1, -6), (1, -6)), ((7, -9.6), (9, -9.6)), ((7, -6.2), (9, -6.2)))]
    f.stroke(P((-20, -52), (-6, -62), (6, -66)), EBONY[2], 1.)
    tie = drone(0); q0, q1 = tie[0], far[0]; cd = p['cord']; mq = ((q0[0] + q1[0]) / 2 + cd, (q0[1] + q1[1]) / 2 + 6); f.stroke([q0, (mq[0] - 3, mq[1] - 1), mq], LINE[1], .8); f.stroke([mq, ((mq[0] + q1[0]) / 2 + 1, (mq[1] + q1[1]) / 2 + 2), q1], LINE[1], .8)
    for u, L in ((0, 11), (3, 8)): f.form([(mq[0] + u - 1, mq[1]), (mq[0] + u + 1, mq[1]), (mq[0] + u + 2.4 + cd * .5, mq[1] + L), (mq[0] + u - 2 + cd * .5, mq[1] + L)], LINE[1:] + LINE[1:] + LINE[:1], 2, 0.)
    # chanter: the pipe with the holes
    hx_, hy_ = p['h']; c0, c1 = at((bx - 17 * w, by + 1)), at((hx_ - 1, hy_ + 13)); f.limb([c0, at((hx_ + 4, hy_ - 9)), at((hx_, hy_)), c1], (3.2, 2.2, 1.9, 2.2), EBONY, .10, n=40); f.form([(c1[0] - 3.4, c1[1] + 2.4), (c1[0] - 1.8, c1[1] - 2), (c1[0] + 2.4, c1[1] - 1.4), (c1[0] + 3, c1[1] + 3)], IVORY, 2, .16)
    def grip(q, lo):
        x, y = at(q); f.form([(x + 5, y - 3), (x + 1, y - 4), (x - 4, y - 3.4), (x - 5, y + 2), (x - 3, y + 5), (x + 3, y + 4.4), (x + 6, y + 1)], SKIN, 3, lo); [f.stroke([(x - 5 + .3 * k, y - 1.6 + 2.2 * k), (x + 1, y - 1.2 + 2.2 * k)], SKIN[1], .5) for k in range(3)]
    grip(hb, .0)
    # head: tipped back, everything in it pushing
    o = at((-8 + p['head'][0] - ch * .4, -68 + p['head'][1])); hd = about((-8, -68), p['head'][2] + .008 * p['lean'], (o[0] + 8, o[1] + 68)); N = lambda *L: [hd(q) for q in L]; ck = p['ck']
    f.form(N((-12, -66), (-2, -62), (7, -64), (8, -58), (0, -54), (-11, -56)), GINGER, 4, -.16)
    f.form(N((2, -84), (9, -82), (13, -74), (10, -64), (5, -60, 1), (1, -66), (-1, -76)), GINGER, 4, -.04, .3, 5)
    h = f.form(N((-18, -84), (-8, -87), (1, -84), (4, -75), (3, -66), (-4, -60), (-13, -59), (-19, -63), (-21, -70), (-20, -79)), SKIN, 8, .10)
    f.form(N((0, -76), (4, -78), (7, -74), (4, -69), (0, -70)), SKIN, 2, .10); f.stroke(N((2, -75), (4.4, -74.4), (3, -71.6)), SKIN[1], .6)
    f.form(N((-3, -70), (1, -73), (4, -67), (3, -60), (-2, -55, 1), (-7, -58)), GINGER, 3, .10, .3, 3)
    c_ = 3.4 + 2.6 * ck
    q = N((-18.6 - 1.4 * ck, -64.4))[0]; f.orb(q[0], q[1], c_ * .72, c_ * .84, SKIN, .02)
    q = N((-7.6 + .3 * ck, -64.6))[0]; f.orb(q[0], q[1], c_ * 1.12, c_ * 1.02, SKIN, .10); f.flat((np.hypot((X - q[0] - 1) / 3.6, (Y - q[1] - 1) / 2.8) < 1) & (BAYER < .6), SKIN[2]); g = N((-9.6, -67))[0]; f.stroke([(g[0] - 1, g[1]), (g[0] + 1, g[1] - .6)], SKIN[4], .7)
    # blowpipe, under a moustache with ambitions
    if p['pipe'] > 0: q = N((-15.4, -60.4))[0]; e_ = at((bx - 13 * w, by - 8 * hh)); f.limb([e_, ((e_[0] + q[0]) / 2 - 3, (e_[1] + q[1]) / 2 + 1), q], (2.2, 1.7, 1.4), EBONY, .12, n=26); f.flat(np.hypot(X - q[0], Y - q[1]) < 1.7, IVORY[2])
    else: f.flat(ring(N((-18, -61.4), (-13, -62.6), (-10, -60.4), (-13, -57.6), (-17, -58.4))), SKIN[0])
    for S in (((-14, -68.4), (-18, -68), (-23, -65), (-28, -66), (-30, -70, 1), (-28.6, -63), (-22, -60.6), (-16, -63)), ((-15, -68.4), (-9, -69), (-4, -66), (2, -68), (4, -72, 1), (4.4, -64.6), (-3, -61.4), (-11, -62.6))): f.form(N(*S), GINGER, 3, .12, .3, 6)
    f.stroke(N((-18, -66), (-23, -63), (-28, -65)), GINGER[1], .5); f.stroke(N((-11, -66.6), (-4, -63.8), (2, -66)), GINGER[1], .5)
    # eyes that bulge with the effort, one more than the other
    for (u, v_), w_, s_ in (((-17.4, -75.4), 3., 1), ((-8., -75.8), 3.9, -1)):
        q = N((u, v_))[0]; f.flat((np.hypot((X - q[0]) / (w_ + 1), (Y - q[1]) / (w_ + .6)) < 1) & h, SKIN[1]); e_ = (np.hypot((X - q[0]) / w_, (Y - q[1]) / (w_ * max(.14, p['eye']))) < 1) & h; f.flat(e_, IVORY[2]); f.flat((np.hypot(X - q[0] - p['look'][0] * w_ * .5, Y - q[1] - p['look'][1] * w_ * .5) < 1.3) & e_, EBONY[0])
        b = p['brow'] * 1.8; f.form(N((u - 4, v_ - 4.4 + b * (s_ > 0)), (u - 1, v_ - 7 - b * .3), (u + 4, v_ - 5.4 + b * (s_ < 0) * -1), (u + 3, v_ - 3.4 - b * (s_ < 0)), (u - 3, v_ - 3 + b * (s_ > 0))), GINGER, 2, .06)
    f.form(N((-15.4, -76), (-18.6, -73), (-22.6, -70.4), (-21.4, -67), (-16.6, -66.6), (-13, -69)), SKIN, 4, .14); f.stroke(N((-19.4, -71.4), (-17.6, -72.4)), SKIN[4], .7)
    # the bonnet: a flat cake of wool with a pompon
    T = about((-7, -84), p['bon'][2], p['bon'][:2]); M = lambda *L: N(*[T(q) for q in L]); f.form(M((-27, -87), (-23, -94), (-10, -99), (6, -98), (17, -91), (18, -85), (6, -83), (-8, -82), (-22, -83)), TARTAN, 6, .04, .16, 7); f.form(M((-20, -86.4), (-8, -85), (5, -86), (7, -82), (-8, -80.6), (-20, -82)), LINEN, 2, -.04)
    for k in range(6): q = M((-18 + 4.6 * k, -83.4 + .4 * (k % 3)))[0]; f.slab([(q[0] - 1.1, q[1] - 1.1), (q[0] + 1.1, q[1] - 1.1), (q[0] + 1.1, q[1] + 1.1), (q[0] - 1.1, q[1] + 1.1)], LINE[1:] * 2, .5)
    q = M((-5, -100))[0]; f.orb(q[0], q[1], 4.2, 3.8, LINE[1:] + GINGER[2:3] + GINGER[3:4], .04, tex=.6, seed=3); f.stroke(M((-22, -88), (-10, -93), (5, -92.6)), TARTAN[1], .6)
    # near arm last: the elbow is what plays
    ex, ey = p['e']; f.limb(P((13, -58), ((13 + ex) / 2 + 2, (-58 + ey) / 2 - 1), (ex, ey), ((ex + hx_) / 2 + 1, (ey + hy_) / 2 + 3), (hx_ + 3, hy_ + 1)), (6., 6.4, 5.6, 4.6, 3.2), SKIN, .06, n=50); q = at(((ex + hx_) / 2, (ey + hy_) / 2 + 3)); [f.stroke([(q[0] + z * 3.2, q[1] - 1.6 + (z % 2) * 2.4), (q[0] + z * 3.2 + 1.8, q[1] - .8 + (z % 2) * 2.4)], GINGER[2], .45) for z in range(-3, 4)]
    f.form(P((7, -62), (15, -65), (22, -60), (ex + 5, ey - 6), (ex + 6.4, ey + 2), (ex + 1, ey + 7), (ex - 5, ey + 5), (ex - 5, ey - 3), (12, -52)), LINEN, 6, .10); f.stroke(P((16, -58), (ex - 1, ey - 5), (ex + 1, ey + 1)), LINEN[1], .8); f.form(P((ex - 6, ey - 1), (ex - 4, ey + 6), (ex + 1, ey + 8), (ex + 2.6, ey + 5), (ex - 2, ey + 3), (ex - 3.4, ey - 1.6)), LINEN, 2, .14)
    grip(p['h'], .10)
    if p['steam']:
        for k, (q, e_, a) in enumerate((tie, mid_, far)): z = (p['t'] * 2 + k * .33) % 1; f.smoke([(e_[0] + math.cos(a) * 14 * z + 2 * math.sin(6 * z + k), e_[1] + math.sin(a) * 14 * z, 3.4 * p['steam'] * (1 - .5 * z), 1.2)], FUR, seed=k + 2)
    f.p = p; f.ends = [tie[1], mid_[1], far[1]]; f.ang = p['dr']; f.bagc = Z((0, 0))[0]; return f
def idle(i):
    t, b, l, l2, l3 = sway(i); st = max(0., math.sin(tau * 2 * t)); up = st * (math.sin(tau * t) > 0); dn = st * (math.sin(tau * t) <= 0); sq_ = math.sin(tau * 2 * t)      # he marches on the spot: one knee, the other knee, and a squeeze to each step
    return figure(t=t, y=.9 * st, sq=1 + .010 * b, lean=1.2 * l, chest=.5 + .5 * b if 0 else .6 * b, bag=1 + .10 * sq_, ck=1 + .35 * sq_, head=(-.4 * l2, .4 * sq_, .03 * l2), bon=(0, -.5 * max(0, -sq_), .03 * l3), dr=-1.18 + .02 * l2, fan=.24 + .02 * sq_, cord=1.2 * l3, hem=1.2 * l3,
        e=(28 - 1.2 * sq_, -43 + .6 * sq_), k1=(-4 - 3 * up, -16 - 5 * up), f1=(-8 - 2 * up, -8 * up, -.2 * up), k2=(14 - 2 * dn, -16 - 5 * dn), f2=(15 - 1 * dn, -7 * dn, -.15 * dn), eye={3: .5, 4: .12, 5: .6}.get(i, 1.), look=(-.6, -.1) if i < 14 else (.5, -.5) if i < 19 else (-.6, .1), steam=.8)
AT = steps(BASE, None,
    dict(x=2, lean=5, sq=.97, chest=2, head=(1, 0, .08), ck=.3, bag=1.25, e=(31, -46), dr=-1.1, fan=.2, hem=-1, cord=-1.5, brow=-.4, eye=.8),
    dict(x=5, lean=9, sq=1.02, chest=4.4, head=(1, -1, .16), bon=(1, -1, .06), ck=0., bag=1.7, e=(34, -50), e2=(-23, -52), dr=-.95, fan=.3, hem=-2, cord=-2, k1=(-6, -19), f1=(-11, -4, -.2), eye=1.1, look=(-.3, -.8)),
    dict(x=8, lean=13, sq=1.03, chest=6, head=(1, -1, .20), bon=(1, -1, .10), ck=.2, bag=2.2, e=(37, -54), dr=-.85, fan=.34, k1=(-9, -25), f1=(-15, -14, -.4), hem=-3, eye=1.2, brow=-.8),
    dict(x=-14, lean=-15, sq=1., wide=1., chest=3, head=(-1, 1, -.06), bon=(1, -5, .12), ck=1.9, bag=1.7, bo=(-4, 0), e=(30, -50), h=(-24, -36), e2=(-25, -52), dr=-2.2, up=(4, -14), fan=.22, k1=(-20, -22), f1=(-36, -8, -.3), k2=(8, -16), f2=(10, 0, .1), hem=5, cord=4, eye=.6, brow=1.),
    dict(x=-22, lean=-24, sq=.90, wide=1.04, chest=-1, head=(-1, 3, -.12), bon=(6, -13, .5), ck=2.4, bag=.42, bo=(-6, 2), e=(18, -42), h=(-25, -34), dr=-3.0, up=(6, -30), fan=.15, k1=(-28, -17), f1=(-40, 0, 0), k2=(2, -14), f2=(9, -2, .5), hem=6, cord=-3, eye=.12, toot=1.),
    dict(x=-22, lean=-22, sq=.88, bag=.34, ck=2.2, bon=(4, -9, .3), dr=-2.9, up=(6, -28), fan=.18, hem=3, cord=2, eye=.3, toot=.7, head=(-1, 3, -.10)),
    dict(x=-15, lean=-10, sq=.94, wide=1., chest=0, bag=.6, bo=(-2, 1), ck=.6, bon=(1, -3, .1), dr=-2.0, up=(2, -10), fan=.26, e=(24, -42), h=(-23, -33), e2=(-23, -50), k1=(-20, -16), f1=(-29, 0, 0), k2=(8, -16), f2=(12, 0, 0), hem=-1, cord=2, eye=.8, toot=0., head=(0, 1, 0)),
    dict(x=-7, lean=-3, sq=.98, bag=.8, bo=(0, 0), ck=.5, bon=(0, 0, 0), dr=-1.5, up=(0, 0), fan=.26, e=(27, -43), h=(-21, -33), k1=(-12, -18), f1=(-19, -4, -.1), k2=(12, -16), f2=(14, 0, 0), hem=-1.5, cord=-1, eye=1., brow=0),
    dict(x=-2, lean=0, sq=1., bag=1.06, ck=.8, dr=-1.24, fan=.24, k1=(-5, -16), f1=(-10, 0, 0), hem=.6, cord=.6, head=(0, 0, 0)))
def shout(f, c, ang, i, k, n=4, reach=70, r=NOTE):                 # the note itself: crescents that open as they go
    hot = np.zeros((H, W)); dx, dy = X - c[0], Y - c[1]; d = np.hypot(dx, dy); da = np.abs((np.arctan2(dy, dx) - ang + math.pi) % tau - math.pi)
    for j in range(n):
        R = ((i * .55 + j) % n + .35) / n * reach; w = 1.6 + R * .045; hot = np.maximum(hot, np.where(da < .62, np.clip(1.25 - np.abs(d - R + 1.6 * np.sin(da * 9 + j)) / w, 0, 1) * (1.05 - .5 * R / reach) * (1.1 - da * .8), 0))
    f.glow(hot * k * (~f.solid), r)
def attack(i):
    f = idle(0) if i == 0 else figure(**{**AT[i], 't': i / 10})
    if i == 3: sparks(f, [(e[0] + 4 * math.cos(k * 2.), e[1] - 4 + 4 * math.sin(k * 2.), 1.3) for k, e in enumerate(f.ends)], NOTE)
    if i in (5, 6):
        c = tuple(np.mean(f.ends, 0)); shout(f, c, math.pi - .06, i, 1. if i == 5 else .8, 4 if i == 5 else 3, 62)
        for k, e in enumerate(f.ends): f.glow(blast(e[0] - 3, e[1] + 1, 9 - 2 * k if i == 5 else 5, 1., 3 + k, .9) * (~f.solid), NOTE)
        dust(f, CX - 62, GROUND - 1, 7, 26, .9 if i == 5 else .6, 2)
    return f
CT = steps(BASE, None,
    dict(sq=.96, lean=3, chest=2, head=(0, 1, .06), ck=.2, bag=.9, e=(26, -44), eye=.7, brow=-.6),
    dict(sq=.98, chest=0, lean=0, head=(0, 1, -.04), ck=1.8, bag=1.4, e=(31, -47), eye=.4, brow=.8, dr=-1.24, cord=1),
    dict(sq=.97, chest=2, head=(0, 0, .08), ck=.2, bag=1.9, e=(33, -52), eye=.9, brow=-.4, dr=-1.2, fan=.3, cord=-1),
    dict(sq=1., chest=0, lean=-1, head=(-1, 0, -.02), ck=2.2, bag=2.7, e=(34, -57), h=(-22, -34), eye=.3, brow=1., fan=.4, cord=2, hem=1),
    dict(y=7, lean=2, chest=2, sq=1.02, ck=2.4, bag=3.4, e=(35, -62), eye=1.1, brow=-.6, look=(-.2, .9), k1=(-5, -18), f1=(-7, -7, .5), k2=(12, -18), f2=(14, -8, .7), fan=.5, hem=2, cord=-2, bon=(0, -2, -.06)),
    dict(y=15, lean=0, sq=1.03, ck=2.5, bag=3.8, e=(36, -64), eye=1.25, k1=(-3, -20), f1=(-3, -15, .8), k2=(12, -20), f2=(16, -17, 1.), fan=.55, hem=3, cord=1, bon=(0, -4, -.10)),
    dict(y=17, lean=-3, f1=(-10, -18, .3), k1=(-7, -21), f2=(10, -16, .6), k2=(9, -20), hem=1, cord=3, eye=1.1),
    dict(y=9, lean=-1, ck=1.4, bag=2.8, e=(34, -58), f1=(-8, -9, .3), k1=(-5, -19), f2=(14, -8, .5), k2=(12, -18), fan=.42, hem=-2, cord=-1, bon=(0, -5, .04)),
    dict(y=0, sq=.90, lean=1, wide=1.03, chest=0, ck=.8, bag=1.9, e=(32, -50), k1=(-6, -14), f1=(-9, 0, 0), k2=(15, -14), f2=(16, 0, 0), fan=.3, hem=-3, eye=.4, brow=.4, bon=(0, 1, 0), head=(0, 2, 0)),
    dict(sq=.98, wide=1., ck=1., bag=1.3, e=(29, -45), h=(-21, -33), k1=(-4, -16), f1=(-8, 0, 0), k2=(14, -16), f2=(15, 0, 0), fan=.25, hem=1, eye=1., brow=0, bon=(0, 0, 0), head=(0, 0, 0), look=(-.6, -.1)), None)
def cast(i):
    if i in (0, 11): return idle(0)
    f = figure(**{**CT[i], 't': i / 12, 'steam': 0 if i > 2 else .8}); c = f.bagc
    if 3 <= i <= 9:
        k = {3: .4, 4: .8, 5: 1., 6: 1., 7: .95, 8: .7, 9: .4}[i]; d = np.hypot((X - c[0]) / 1.25, Y - c[1]); R = 20 + 26 * k; f.glow(np.clip(1 - np.abs(d - R) / 3.4, 0, 1) * k * .8 * (noise(np.arctan2(Y - c[1], X - c[0]) * 4 + 9, d * .1, i) > .36) * (~f.solid), NOTE); sparks(f, [(c[0] + 1.25 * (R + 5) * math.cos(j * 2.4 + i * .5), c[1] + (R + 5) * math.sin(j * 2.4 + i * .5), .9 + .4 * (j % 2)) for j in range(8)], NOTE)
    if i == 9: dust(f, CX + 3, GROUND - 1, 8, 26, .9, 3)
    return f
HT = steps(BASE,
    dict(x=7, lean=14, sq=.96, chest=-2, head=(3, -1, .24), bon=(4, -6, .3), ck=2.2, bag=.6, e=(24, -52), h=(-24, -44), e2=(-24, -56), dr=-.8, fan=.5, k1=(-6, -20), f1=(-14, -9, -.4), hem=-4, cord=-3, eye=.14, brow=-1., pipe=0),
    dict(x=12, lean=20, sq=.93, head=(5, 0, .34), bon=(8, -11, .55), ck=.4, h=(-25, -48), dr=-.6, fan=.6, f1=(-12, -13, -.6), k1=(-6, -22), f2=(19, 0, 0), k2=(17, -16), cord=2, hem=-5),
    dict(x=11, lean=8, sq=.95, head=(2, 1, .12), bon=(3, -5, .2), bag=.8, h=(-22, -38), e2=(-22, -51), e=(27, -46), dr=-1.0, fan=.34, k1=(1, -15), f1=(-3, 0, 0), hem=3, cord=3, eye=.7, brow=1.2),
    dict(x=6, lean=1, sq=.95, head=(0, 1, -.03), bon=(0, 0, 0), bag=1.2, ck=1.8, e=(29, -45), h=(-21, -33), e2=(-22, -50), dr=-1.3, fan=.22, k1=(-1, -16), f1=(-5, 0, 0), hem=2, cord=-2, pipe=1, eye=.6),
    dict(x=3, lean=0, sq=.98, bag=1.1, ck=1.5, dr=-1.2, fan=.24, k1=(-3, -16), f1=(-7, 0, 0), f2=(16, 0, 0), k2=(15, -16), hem=-1, cord=1, eye=.9, brow=.8),
    dict(x=1, sq=.99, bag=1., ck=1., f1=(-8, 0, 0), k1=(-4, -16), f2=(15, 0, 0), k2=(14, -16), hem=0, cord=0, brow=.3, eye=1.), None)
def hurt(i): return idle(0) if i == 6 else figure(**{**HT[i], 't': i / 7})
DT = steps(BASE, dict(HT[0]), dict(HT[1]),
    dict(x=9, lean=4, sq=1., chest=5, head=(1, -1, .10), bon=(1, -3, .06), bag=2.6, ck=2.4, e=(33, -58), h=(-21, -34), e2=(-22, -50), dr=-1.1, fan=.5, k1=(-1, -16), f1=(-5, 0, 0), k2=(17, -16), f2=(18, 0, 0), hem=0, cord=1, eye=1.25, brow=-.8, pipe=1),
    dict(chest=2, bag=3.6, e=(35, -64), y=3, fan=.7, look=(.9, .9)),
    dict(y=0, lean=2, sq=.98, chest=-2, bag=.5, ck=2.2, bon=(2, -14, .4), e=(24, -44), fan=1.0, dr=-1.0, eye=1.2, look=(0, .2), burst=1., cord=4),
    dict(lean=-2, sq=.92, chest=-3, bag=.2, ck=.6, bon=(3, -20, .8), e=(24, -38), h=(-22, -30), fan=.9, dr=-.7, eye=.9, burst=.7, pipe=0, brow=-1., cord=-3),
    dict(x=8, lean=-6, sq=.80, wide=1.04, chest=-4, bag=0., bon=(1, -12, .5), head=(-1, 2, -.14), ck=.2, e=(23, -36), h=(-22, -24), dr=-.35, fan=.7, k1=(-6, -13), f1=(-4, 0, 0), eye=.7, burst=.3),
    dict(x=6, lean=-10, sq=.62, wide=1.10, head=(-2, 4, -.24), bon=(-1, -3, .2), dr=0., fan=.45, k1=(-12, -8), f1=(0, -1, .5), k2=(14, -9), eye=.5, burst=0., h=(-24, -16)),
    dict(x=4, lean=-12, sq=.46, wide=1.18, head=(-3, 6, -.32), bon=(-3, 2, -.1), dr=.12, fan=.2, k1=(-14, -6), eye=.3, h=(-26, -10)),
    dict(sq=.40, head=(-3, 7, -.36), bon=(-5, 5, -.22), dr=.14, fan=.1, eye=.12), dict(sq=.38, bon=(-6, 7, -.26), eye=.1))
def death(i):
    f = figure(**{**DT[min(i, len(DT) - 1)], 't': i / 17})
    if i == 4: f.glow(blast(f.bagc[0] + 6, f.bagc[1] - 4, 30, 1., 5) * (~f.solid), NOTE); f.smoke([(f.bagc[0] + 20 * math.cos(k * 1.3), f.bagc[1] - 6 + 18 * math.sin(k * 1.3), 7, 1.) for k in range(5)], FUR)
    if i in (5, 6, 7): z = i - 4; f.glow(jet(f.bagc[0] + 14, f.bagc[1] - 2, -.5 + .5 * (i % 2), 40 - 7 * z, 8, i * .2) * (~f.solid) * (1.1 - .15 * z), NOTE)
    if i in (8, 9): dust(f, CX, GROUND - 1, 8, 30, .9 if i == 8 else .5, 4)
    f.gone = {11: .10, 12: .27, 13: .47, 14: .68, 15: .90, 16: 9}.get(i, 0); return f
CLIPS = dict(idle=(idle, 24), attack=(attack, 10), cast=(cast, 12), hurt=(hurt, 7), death=(death, 17)); STRIKES = dict(attack=[5]); VOICE, LIGHT, BITS = 'bellows', NOTE, TARTAN
