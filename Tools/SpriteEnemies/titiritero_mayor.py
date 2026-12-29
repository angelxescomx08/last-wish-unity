"""Gran Titiritero: eleven feet of yellow tailcoat on two stilts, folded over his little theatre like a question mark. The doll that hangs from his hip still has no face; the label already says who it is."""
import kit; CANVAS = (430, 244, 262, 218); kit.canvas(*CANVAS)
from kit import *
COAT = ramp('241008', '6a380e', 'b87818', 'eab42c', 'ffe06a', 'fff8c4'); INKY = ramp('07060e', '1b1928', '3a364e', '6c6684'); IVORY = ramp('453648', '937f82', 'd2c1a6', 'f6eed6', 'ffffff'); WOOD = ramp('28120e', '6a3820', 'a96a3a', 'e0ae6c'); RED = ramp('3a0a18', '8c1a28', 'd83a34', 'ff8468'); TIN = ramp('14243a', '3c5878', '7c9ab6', 'c8dee8'); FUR = ramp('24222e', '565462', '94929e', 'd4d2d6')
SILK = ramp('0c4a46', '1c9a86', '62e6bc', 'c4ffe4', 'ffffff')
PALETTE = COAT + INKY + IVORY + WOOD + RED + TIN + FUR
#  hip, top, sh: his spine, that goes up from the hips, over the top and down again to the shoulders; head, jaw, eye, brow; hat: how far it has left his head
#  e1, w1, b1: near arm and the tilt of its cross; e2, w2, b2: far arm; k1, f1, k2, f2: knees and tips of the stilts; tail: the tails of the coat; p1: the wolf (x, y of its head, turn, jaw, swing), p2: the knight (x, y, turn, sword, swing); lim: how dead they hang; doll: yours; loop: the thread that has nobody yet
BASE = dict(pback=0, x=0., y=0., hip=(30., -74.), top=(17., -112.), sh=(-13., -109.), head=(-37., -93., 0.), jaw=0., eye=.95, brow=.3, hat=(0., 0., 0.), e1=(12., -78.), w1=(-20., -64.), b1=.08, e2=(-46., -126.), w2=(-76., -88.), b2=-.10, h1=0, h2=0, k1=(53., -40.), f1=(47., 0.), k2=(16., -38.), f2=(7., 0.), tail=(0., 0.), p1=(-76., -39., 0., .3, 0.), p2=(-20., -38., 0., 0., 0.), lim=0., doll=0., loop=(-104., -30., 1.), cut=0., tense=0., strings=1., t=0.)
def figure(**kw):
    p = dict(BASE); p.update(kw); f = Fig(); t = p['t']; O = lambda q: (CX + p['x'] + q[0], min(GROUND + .5, GROUND - p['y'] + q[1])) + tuple(q[2:]); S = lambda *L: [O(q) for q in L]; ln = lambda a, b, k: (a[0] + (b[0] - a[0]) * k, a[1] + (b[1] - a[1]) * k); G = lambda q: (CX + p['x'] + q[0], min(GROUND + .5, GROUND + q[1])) + tuple(q[2:]); fl = lambda k, a=1.: a * math.sin(tau * (t + k))
    H_, T_, S_ = O(p['hip']), O(p['top']), O(p['sh']); hd = p['head']; hx_, hy_ = O(hd[:2]); cr, sr = math.cos(hd[2]), math.sin(hd[2]); K = lambda *L: [(hx_ + u * cr - v * sr, min(GROUND + .5, hy_ + u * sr + v * cr)) + tuple(z) for u, v, *z in L]; j = p['jaw'] * 8
    # the tails of the coat: they come down behind him like a curtain that somebody forgot to raise
    ta, tb = p['tail']; U = lambda q, k: (H_[0] + q[0] + ta * k, min(GROUND, H_[1] + q[1] - tb * k)) + tuple(q[2:])
    f.form([U((-6, -8), 0), U((8, -16), 0), U((21, 0), .3), U((31, 20), .7), U((42, 46), 1.15) + (1,), U((30, 38), .95), U((22, 27), .65), U((27, 58), 1.05) + (1,), U((14, 44), .75), U((0, 18), .2)], COAT, 7, -.06, .06); f.form([U((19, 6), .3), U((28, 24), .7), U((38, 43), 1.1) + (1,), U((29, 35), .9), U((22, 22), .6)], RED, 3, -.04); f.stroke([U((6, -4), 0), U((14, 16), .4), U((23, 48), .95)], COAT[1], .9); f.stroke([U((12, -8), 0), U((22, 9), .4), U((33, 32), .85)], COAT[4], .5)
    # legs: striped silk down to where the leg ends, and from there on, broom handle
    def leg(k, ft, lo, hx):
        a, kn, e = (H_[0] + hx, H_[1] + 2), O(k), O(ft); m1 = ln(kn, e, .42); f.limb([ln(kn, e, .30), ln(kn, e, .7), e], (2.7, 2.4, 2.1), WOOD, lo, lambda q, d: .12 * (noise(X * .3, Y * .7, 6) - .5), n=30); f.form([(e[0] - 4, e[1] + .5), (e[0] - 3.4, e[1] - 3.6), (e[0] + 3.4, e[1] - 3.6), (e[0] + 4, e[1] + .5)], INKY, 2, .1 + lo)
        m, q, d = f.limb([a, ln(a, kn, .5), kn, m1], (9.4, 8., 6.4, 6.6), IVORY, lo, n=54); z = np.where(m, d, 9)
        dx, dy = kn[0] - a[0], kn[1] - a[1]; L = math.hypot(dx, dy) or 1; dx2, dy2 = m1[0] - kn[0], m1[1] - kn[1]; L2 = math.hypot(dx2, dy2) or 1; s1 = ((X - a[0]) * dy - (Y - a[1]) * dx) / L; s2 = ((X - kn[0]) * dy2 - (Y - kn[1]) * dx2) / L2; first = ((X - kn[0]) * dx + (Y - kn[1]) * dy) < 0; sd = np.where(first, s1 / 1.15, s2); f.ink(m & (np.mod(sd + 2, 5.2) < 2.5), INKY, np.clip(.62 - .4 * z + lo, 0, 1), .4)
        u = math.atan2(dy2, dx2); f.form([(m1[0] - math.sin(u) * 7.6, m1[1] + math.cos(u) * 7.6), (m1[0] - math.sin(u) * 7 + math.cos(u) * 4, m1[1] + math.cos(u) * 7 + math.sin(u) * 4), (m1[0] + math.sin(u) * 7 + math.cos(u) * 4, m1[1] - math.cos(u) * 7 + math.sin(u) * 4), (m1[0] + math.sin(u) * 7.6, m1[1] - math.cos(u) * 7.6)], RED, 2, lo + .1); f.orb(kn[0], kn[1], 2.2, 2.2, WOOD, lo + .2)
    leg(p['k2'], p['f2'], -.2, -5)
    # hands: gloves with one joint too many
    def hand(W_, a, mode, lo):
        c, s = math.cos(a), math.sin(a); sg = 1 if c > 0 else -1; Z = lambda *L: [(W_[0] + u * c - v * sg * s, min(GROUND + .5, W_[1] + u * s + v * sg * c)) + tuple(z) for u, v, *z in L]; tips = []
        f.form(Z((-2, -3.4), (4, -4.6), (8.4, -2.4), (8, 3), (3, 4.4), (-2, 3.4)), IVORY, 3, lo + .04)
        for k in range(4):
            v0 = -3 + 2. * k; L = ((7, v0), (12, v0 - 3 + 1.6 * k), (12.6 - .8 * k, v0 + 5), (9 - .6 * k, v0 + 7)) if mode == 0 else ((7, v0), (13, v0 * 1.7 - 2), (19 - abs(k - 1.4), v0 * 2.6 - 1), (23 - 1.4 * abs(k - 1.4), v0 * 3. + 3)); q = Z(*L); f.limb(q, (1.9, 1.7, 1.5, .9), IVORY, lo + .08, n=22, line=IVORY[0]); tips.append(q[-1])
        q = Z((1, 3), (5, 8), (10, 9.6)) if mode else Z((1, 3), (4, 7.4), (8, 7)); f.limb(q, (1.9, 1.7, .9), IVORY, lo + .06, n=16, line=IVORY[0]); tips.append(q[-1]); return tips
    def cross(W_, a, b):                                            # the wooden cross; its ends are where the threads begin
        o = (W_[0] + math.cos(a) * 9, W_[1] + math.sin(a) * 9 + 5); c, s = math.cos(b), math.sin(b); Z = lambda u, v: (o[0] + u * c - v * s, o[1] + u * s + v * c); f.limb([Z(-15, 0), Z(0, .6), Z(15, 0)], (1.9, 2.3, 1.9), WOOD, .06, n=30); f.limb([Z(4, -5), Z(-4, 5)], (1.7, 1.7), WOOD, .16, n=14); [f.orb(*Z(u, 0), 2.2, 2.2, RED, .16) for u in (-15, 15)]
        return [Z(-14, 1), Z(-4, 4), Z(5, 2), Z(14, 1)]
    def arm(e, w, lo, a0, wd=1.):
        e, w = O(e), O(w); m1, m2 = ln(a0, e, .5), ln(e, w, .5); f.limb([a0, m1, e, m2, ln(e, w, .84)], (7.6 * wd, 6. * wd, 4.8, 4.8, 5.6), COAT, lo, n=64); f.stroke([ln(a0, e, .15), (m1[0] + .6, m1[1] + 1.6), (e[0], e[1] + 1)], COAT[1], .7); an = math.atan2(w[1] - e[1], w[0] - e[0]); c, s = math.cos(an), math.sin(an); L = math.hypot(w[0] - e[0], w[1] - e[1]); Z = lambda *Q: [(e[0] + u * c - v * s, e[1] + u * s + v * c) + tuple(z) for u, v, *z in Q]
        f.form(Z((L - 5, -5.4), (L - 1, -7), (L, -2), (L + 1.4, 0), (L, 2.4), (L - 1, 7), (L - 5, 5.4)), IVORY, 2, lo + .1); f.form(Z((L - 13, -5.6), (L - 4, -7.4), (L - 3, 0), (L - 4, 7.4), (L - 13, 5.6)), INKY, 3, lo + .1); [f.orb(*Z((L - 7, v))[0], 1.2, 1.2, COAT, .3) for v in (-2.6, 2.2)]; q = Z((0, 0))[0]; f.orb(q[0], q[1], 2.6, 2.6, WOOD, lo + .14)
        if p['cut'] < 1: q2 = (q[0] + 3 + fl(.2, 1.), q[1] - 11); f.glow(tube([q, ((q[0] + q2[0]) / 2 - 2, (q[1] + q2[1]) / 2), q2], (.6, .6), 14)[0] * .42 * (~f.solid), SILK)     # his own threads, that somebody cut
        return w, an
    lim = p['lim']
    def local(q, a): c, s = math.cos(a), math.sin(a); return lambda *L: [(q[0] + u * c - v * s, min(GROUND + .5, q[1] + u * s + v * c)) + tuple(z) for u, v, *z in L]
    def wolf(P_):                                                   # grandmother was delicious; the hood was a gift
        x, y, a, jw, sw = P_; o = O((x, y)) if y > -999 else None; Z = local(o, a); w = 5 * sw
        for u, lo in ((-4, -.1), (4, .04)): f.limb(Z((u, 24), (u - 1 + w * .5, 31), (u + w, 37)), (2.6, 2., 1.8), FUR, lo, n=18); e = Z((u + w, 37))[0]; f.form([(e[0] + 2.6, e[1] - 1.4), (e[0] - 3, e[1] - 1.4), (e[0] - 6, e[1] + 2.4, 1), (e[0] + 3, e[1] + 2.4, 1)], WOOD, 2, lo)
        f.limb(Z((5, 9), (11 - w * .4, 13), (15 - w, 7 + abs(w))), (2.4, 2., 1.7), FUR, -.1, n=18)
        f.form(Z((-6, 5), (6, 4), (9, 13), (13 + w * .4, 26, 1), (6 + w * .2, 24), (1, 28, 1), (-5 + w * .2, 24), (-11 + w * .3, 27, 1), (-9, 14)), RED, 5, .02); f.stroke(Z((-1, 8), (-3, 17), (-5, 24)), RED[0], .7); f.stroke(Z((4, 8), (6, 16), (7, 24)), RED[3], .5)
        e = Z((-13 - w * .4, 8 - abs(w) * .8))[0]; f.limb([Z((-5, 9))[0], Z((-10, 14))[0], e], (2.5, 2.1, 1.8), FUR, .06, n=18); [f.slab([(e[0] - 2 + 2 * k, e[1] - 1), (e[0] - .4 + 2 * k, e[1] - 1), (e[0] - 2.6 + 1.6 * k, e[1] - 5)], IVORY, .9) for k in range(3)]
        f.form(Z((7, 4), (9, -4), (6, -12), (-1, -14), (-8, -9), (-7, 3), (0, 7)), RED, 4, .06); f.form(Z((-2, -11), (2, -19, 1), (6, -10)), FUR, 2, .04); f.form(Z((-7, -8), (-7, -16, 1), (-1, -11)), FUR, 2, .1)
        q = 6 * jw; f.form(Z((-3, 3), (-12, 3 + q * .8), (-15, 4 + q), (-10, 6.4 + q), (0, 6)), FUR, 2, -.06); f.flat(ring(Z((-2, 1), (-14, 1), (-13, 3.4 + q), (-3, 4))), RED[0]) if jw > .1 else None; f.form(Z((3, -6), (-4, -8), (-10, -4.6), (-17, -3), (-18.6, 0), (-15, 2), (-6, 2.4), (3, 3)), FUR, 4, .08); f.orb(*Z((-18, -1.8))[0], 2., 1.8, INKY, .1); f.teeth(Z((-16, 1.6))[0], Z((-6, 2.2))[0], 5, 3., IVORY, .95); q = Z((-5, -4))[0]; f.flat(np.hypot(X - q[0], Y - q[1]) < 2.4, INKY[0]); f.flat(np.hypot(X - q[0] + .4, Y - q[1]) < 1.3, COAT[4]) if lim < .6 else f.stroke(Z((-6.4, -4), (-3.6, -4)), IVORY[3], .6)
        return [Z((0, -12))[0], e, Z((14 - w, 6 + abs(w)))[0], Z((4, 26))[0]]
    def knight(P_):                                                 # the pot was all the armour the theatre could pay
        x, y, a, sw_, sw = P_; o = O((x, y)); Z = local(o, a); w = 5 * sw
        for u, lo in ((-3.6, -.1), (3.6, .06)): f.limb(Z((u, 22), (u + w * .5, 29), (u + w, 35)), (2.8, 2.2, 2.), TIN, lo, n=18); e = Z((u + w, 35))[0]; f.form([(e[0] + 2.6, e[1] - 1.6), (e[0] - 3, e[1] - 1.6), (e[0] - 6.4, e[1] + 3, 1), (e[0] + 3, e[1] + 3, 1)], INKY, 2, lo + .1)
        f.limb(Z((6, 9), (11, 14), (12 + w * .4, 20)), (2.4, 2., 1.8), TIN, -.12, n=18); e2 = Z((12 + w * .4, 20))[0]
        m = f.form(Z((-7, 5), (7, 5), (8, 14), (7, 24, 1), (0, 22), (-7, 24, 1), (-8, 14)), COAT, 4, .0); u = (X - o[0]) * math.cos(a) + (Y - o[1]) * math.sin(a); f.ink(m & (u < 0), INKY, .5, .3); q = Z((0, 12))[0]; f.form(Z((0, 8.4, 1), (3, 12), (0, 16.4, 1), (-3, 12)), RED, 2, .16); f.stroke(Z((-7.6, 19), (0, 18), (7.6, 19)), WOOD[1], 1.)
        e = Z((-12 - 3 * math.cos(sw_), 10 + 5 * math.sin(sw_)))[0]; b_ = -2.2 + a + sw_; c, s = math.cos(b_), math.sin(b_); q = lambda u, v, *z: (e[0] + u * c - v * s, min(GROUND + .5, e[1] + u * s + v * c)) + tuple(z); f.slab([q(2, -1.5), q(16, -1.5), q(20, 0), q(16, 1.5), q(2, 1.5)], TIN, .92); f.stroke([q(3, 0), q(18, 0)], TIN[1], .45); f.limb([q(1.6, -4), q(1.6, 4)], (1.3, 1.3), WOOD, .3, n=8); f.limb([Z((-6, 8))[0], Z((-11, 13))[0], e], (2.5, 2.1, 1.9), TIN, .08, n=18)
        f.form(Z((-6, 6), (-6.6, -1), (6.6, -1), (6, 6), (0, 7.6)), WOOD, 3, .14); f.form(Z((-8, 1.4), (-9, -10), (-6, -13), (6, -13), (9, -10), (8, 1.4), (0, 3)), TIN, 5, .06); f.stroke(Z((-9, 0), (0, 2), (9, 0)), TIN[3], .9); f.limb(Z((8.6, -8), (14, -8.6), (19, -8)), (1.6, 1.5, 1.9), INKY, .24, n=14); q = Z((-1.6, -4))[0]; m = ring(Z((-7.4, -5.4), (5, -5.4), (5, -1.8), (-7.4, -1.8))); f.flat(m, INKY[0])
        [f.flat(np.hypot(X - z[0], Y - z[1]) < 1.2, RED[3]) for z in Z((-5, -3.6), (.4, -3.6))] if lim < .6 else None
        return [Z((0, -13))[0], e, e2, Z((3, 24))[0]]
    a1_ = wolf(p['p1']) if p['pback'] else None
    A2 = (S_[0] - 1, S_[1] - 1); W2, a2 = arm(p['e2'], p['w2'], -.14, A2, .94); t2 = cross(W2, a2, p['b2']) if not p['h2'] else []; tips2 = hand(W2, a2, p['h2'], -.06)
    # the trunk: one single arch, coat outside, waistcoat inside
    C = [curve([H_, ln(H_, T_, .55), T_, ln(T_, S_, .6), S_], k / 23.) for k in range(24)]; N_ = []
    for k in range(24): a, b = C[max(0, k - 1)], C[min(23, k + 1)]; L = math.hypot(b[0] - a[0], b[1] - a[1]) or 1; N_.append((-(b[1] - a[1]) / L, (b[0] - a[0]) / L))
    W_ = lambda k: np.interp(k, (0, 4, 10, 17, 23), (12.6, 12., 13.4, 14.4, 11.)); off = lambda k, u: (C[k][0] + N_[k][0] * W_(k) * u, C[k][1] + N_[k][1] * W_(k) * u); sg = -1 if N_[12][1] > 0 else 1        # sg: which side is his back
    body = [off(k, sg * 1.) for k in range(0, 24, 2)] + [off(k, -sg * 1.) for k in range(23, -1, -2)]; f.form(body, COAT, 10, .0, .06)
    v = f.form([off(k, -sg * .12) for k in range(1, 23, 2)] + [off(k, -sg * 1.04) for k in range(22, 0, -2)], INKY, 4, .04); [f.stroke([off(k, -sg * .2), off(k, -sg * 1.)], IVORY[2], .5, v) for k in range(3, 22, 3)]; [f.orb(*off(k, -sg * .55), 1.5, 1.5, COAT, .24) for k in (4, 7, 10, 13, 16, 19)]
    f.stroke([off(k, -sg * .10) for k in range(0, 23, 2)], COAT[5], .9); f.stroke([off(k, sg * .45) for k in range(2, 22, 3)], COAT[1], .7); f.stroke([off(k, sg * .78) for k in range(3, 21, 3)], COAT[4], .6)
    for k, u in ((8, .1), (15, .2)): a, b = off(k, sg * u), off(k + 2, sg * .8); f.stroke([a, b], COAT[1], .7)
    leg(p['k1'], p['f1'], .02, 2)
    f.form([(H_[0] - 12, H_[1] - 2), (H_[0] - 6, H_[1] - 9), (H_[0] + 8, H_[1] - 11), (H_[0] + 14, H_[1] - 2), (H_[0] + 11, H_[1] + 10, 1), (H_[0] + 1, H_[1] + 4), (H_[0] - 8, H_[1] + 9, 1)], COAT, 5, .06)
    # the doll that is not finished
    q0 = (H_[0] + 4, H_[1] + 6); dn = p['doll']; q1 = (q0[0] - 3 + 14 * math.sin(dn), min(GROUND - 16, q0[1] + 16)); f.stroke([q0, q1], IVORY[3], .7, np.ones((H, W), bool)); D = lambda *L: [(q1[0] + u * math.cos(dn) - v * math.sin(-dn), q1[1] - u * math.sin(dn) + v * math.cos(dn)) + tuple(z) for u, v, *z in L]
    f.limb(D((-3, 8), (-6, 13), (-6, 18)), (1.7, 1.4, 1.3), WOOD, .02, n=14); f.limb(D((3, 8), (6, 13), (7, 17)), (1.7, 1.4, 1.3), WOOD, .02, n=14); f.limb(D((-1, 16), (-2, 22), (-2, 27)), (1.9, 1.5, 1.4), WOOD, .0, n=14); f.limb(D((2, 16), (3, 22), (4, 26)), (1.9, 1.5, 1.4), WOOD, .06, n=14); f.form(D((-3.6, 7), (3.6, 7), (3, 16), (-3, 16)), WOOD, 3, .1); f.orb(*D((0, 2))[0], 5, 5.4, WOOD, .16)
    q = D((9, 13))[0]; B = [(q[0] - 6.6, q[1] - 4.6), (q[0] + 6.6, q[1] - 5.4), (q[0] + 6.8, q[1] + 5.), (q[0] - 6.2, q[1] + 5.4)]; f.slab(B, IVORY, .8, .1, .1); lx, ly = int(round(B[0][0])) + 2, int(round(B[0][1])) + 2
    for r_, row in enumerate(('111.1.1', '.1..1.1', '.1..1.1', '.1..1.1', '.1..111')):
        for c_, ch in enumerate(row):
            if ch == '1': f.flat((X.astype(int) == lx + c_) & (Y.astype(int) == ly + r_ + 1), RED[1])
    f.flat((X.astype(int) == lx + 6) & (Y.astype(int) == ly - 1), RED[1])
    # collar: a ruff as wide as a plate
    rf = ln(S_, (hx_ + 6, hy_ - 2), .42); an = math.atan2(hy_ - S_[1], hx_ - S_[0]); c, s = math.cos(an + math.pi / 2), math.sin(an + math.pi / 2); f.limb([S_, (hx_ + 5, hy_)], (7, 6), IVORY, -.24, n=14); R_ = lambda u, v: (rf[0] + u * c - v * s, rf[1] + u * s + v * c)
    P = []
    for k in range(18): a = k * tau / 18; e_ = 1.12 if k % 2 else .92; P.append(R_(17 * math.cos(a) * e_, 6.6 * math.sin(a) * e_))
    m = f.form(P, IVORY, 4, .06); [f.stroke([R_(4 * math.cos(a), 1.6 * math.sin(a)), R_(16 * math.cos(a), 6.2 * math.sin(a))], IVORY[1], .5, m) for a in np.arange(0, tau, tau / 9)]
    # head: painted porcelain with the hinge of a ventriloquist's doll
    for u, z in ((9, 0), (12, 1), (6, 2)): f.limb(K((u, -8 + z), (u + 5, 2), (u + 3 + fl(.3 + z * .1, 1.), 14 + 3 * z)), (2.2, 2., .6), FUR, .02 + .06 * z, n=22)
    f.form(K((-9, 8 + j), (-8, 14 + j), (-3, 18.6 + j), (4, 15.6 + j), (8, 7 + j), (6, 2)), IVORY, 4, -.05)
    if j > 1: f.flat(ring(K((-11, 6), (-10, 9 + j), (-3, 11 + j), (6, 8 + j), (9, 4), (0, 7))), RED[0]); f.teeth(K((-9.6, 11 + j))[0], K((6, 9.4 + j))[0], 6, -3.2, IVORY, .9)
    h = f.form(K((-9, -14), (-13, -6), (-13.4, 2), (-11.6, 8), (-6, 10.4), (1, 10), (8, 6.4), (12.6, -2), (11, -12), (2, -17)), IVORY, 7, .08)
    if j <= 1: f.form(K((-8.4, 9), (-7.4, 14.4), (-3, 18), (3.6, 15), (6.4, 8)), IVORY, 3, .0)
    m = ring(K((-13, 3.4), (-9, 5.6), (-1, 6.4), (6, 4), (10.6, -1.4, 1), (8.4, 5), (3, 9.4), (-4, 10.6), (-10, 9.2))) & h; f.flat(m, RED[0]); f.teeth(K((-12, 4.4))[0], K((8.6, 1.6))[0], 8, 4.4, IVORY, .98, .96, 2.4); f.stroke(K((-12.6, 3.2), (-6, 5.8), (1, 6), (7, 3), (10.8, -2)), RED[2], .8)
    z = K((7.6, 1))[0]; f.flat((np.hypot(X - z[0], Y - z[1]) < 2.9) & h & (Y < z[1] + 1.6), RED[2])
    for u, wd, k in ((-8.4, 3.4, 1), (2.4, 4.4, -1)):
        q = K((u, -5))[0]; f.flat((((X - q[0]) / (wd + .9)) ** 2 + ((Y - q[1]) / 5.) ** 2 < 1) & h, INKY[0]); f.eye(q[0], q[1] + .2, wd, 4., SILK, p['eye'], .30 * k + hd[2] * .6, INKY[0], look=(-.7, .6), cut=h); f.flat((np.abs(X - q[0] + .8) < .8) & (np.abs(Y - q[1] - .7) < 1.8 * min(1, p['eye'])) & h, INKY[0]) if p['eye'] > .3 else None
        f.stroke(K((u, 0), (u - .2, 2.6)), INKY[2], .6, h)
    b = p['brow'] * 2; f.stroke(K((-12.6, -11), (-9, -12.4 + b * .4), (-5.6, -9.6 + b)), INKY[0], 1.); f.stroke(K((-2, -9.4 + b), (3, -12.8 + b * .4), (8.4, -10.6)), INKY[0], 1.1)
    f.form(K((-3, -4), (-7, -2), (-13, -1), (-19, 2), (-22, 7.4, 1), (-16, 6.4), (-9, 5), (-3, 3)), IVORY, 3, .12); f.form(K((-15.4, -.4), (-19, 2), (-22, 7.4, 1), (-16.4, 6)), RED, 2, .1)
    f.stroke(K((-8.6, 9.8), (-8.8, 13.4 + j)), INKY[1], .6); f.stroke(K((5.4, 8), (5.2, 13 + j)), INKY[1], .6); f.stroke(K((9, -12), (7.4, -8), (9.4, -4), (8.2, -1)), IVORY[1], .5, h)
    # hat, held on by a thread, like everything else in the house. Under it, the ring he hung from
    ox, oy, oa = p['hat']
    if abs(ox) + abs(oy) > 3: q = K((1, -18))[0]; f.form(K((-10, -13), (-4, -17), (6, -17), (11.6, -11), (1, -10)), IVORY, 3, .1); f.flat(np.abs(np.hypot(X - q[0], Y - q[1] + 2) - 2.8) < .8, COAT[3])
    ht = about((1, -14), oa, (ox, oy)); V = lambda *L: K(*[ht(q) for q in L])
    f.form(V((-10, -15), (-11, -23), (-9, -30), (-13, -38), (-4, -41), (9, -39), (12, -32), (10, -24), (11, -15), (0, -12)), INKY, 6, .06, .06); f.form(V((-10.6, -16), (0, -13), (11, -16), (10.6, -21.6), (0, -19), (-11, -21.4)), RED, 3, .06); f.form(V((-19, -17), (-10, -17.4), (0, -14.6), (11, -17), (20, -19), (13, -11.6), (1, -8.6), (-12, -10.6)), INKY, 3, .14); f.stroke(V((-9, -23), (-7, -30), (-11, -37)), INKY[3], .8); f.stroke(V((-8, -30), (0, -27.6), (10, -31.6)), INKY[0], .8)
    q = V((5, -24))[0]; f.slab(V((3, -17), (9, -18), (13, -29), (7, -29)), IVORY, .82); f.flat(np.hypot(X - V((8, -23.6))[0][0], Y - V((8, -23.6))[0][1]) < 1.6, RED[2])
    # near arm, in front of everything
    A1 = (S_[0] + 9, S_[1] + 2); W1, a1 = arm(p['e1'], p['w1'], .08, A1); f.orb(A1[0], A1[1] - 2, 9.6, 8.4, COAT, .06); [f.stroke([(A1[0] - 6 + 4 * k, A1[1] - 8 + abs(k - 1)), (A1[0] - 7 + 4.6 * k, A1[1] + 4)], COAT[1], .6) for k in range(4)]; t1 = cross(W1, a1, p['b1']) if not p['h1'] else []; tips1 = hand(W1, a1, p['h1'], .06)
    a1_ = a1_ or wolf(p['p1']); a2_ = knight(p['p2']); f.pup = (O(p['p1'][:2]), O(p['p2'][:2]))
    # the threads
    if p['strings'] > .05:
        hot = np.zeros((H, W)); k_ = p['strings'] * (.52 + .4 * p['tense'])
        def thread(a, b, sag=0., k=1.): np.maximum(hot, tube([a, ((a[0] + b[0]) / 2, (a[1] + b[1]) / 2 + sag), b], (.62, .62, .62), 60)[0] * k_ * k, out=hot)
        sg_ = 10 * lim
        if t2: [thread(t2[q], a1_[r_], sg_) for q, r_ in ((1, 0), (0, 1), (3, 2), (2, 3))]
        if t1: [thread(t1[q], a2_[r_], sg_) for q, r_ in ((1, 0), (0, 1), (3, 2), (2, 3))]
        lp = p['loop']
        if lp and not p['h2']:                                      # and this one is for you
            a = t2[0] if t2 else tips2[0]; b = O(lp[:2]); r_ = 6.; thread(a, (b[0] + 2, b[1] - r_), 9, .9); hot = np.maximum(hot, (np.abs(np.hypot(X - b[0], (Y - b[1]) * 1.3) - r_) < .8) * k_ * 1.1); thread((b[0] + 2, b[1] - r_ * .8), (b[0] + 7, b[1] - r_ - 5), 0, .9)
        f.glow(hot * (~f.solid), SILK)
    f.p = p; f.O = O; f.tips = tips2 + tips1; f.K = K; return f
def idle(i):
    t, b, l, l2, l3 = sway(i); d1 = max(0., math.sin(tau * 3 * t)); d2 = max(0., -math.sin(tau * 3 * t)); s3 = math.sin(tau * 3 * t); g = {15: .3, 16: .9, 17: 1., 18: 1., 19: .8, 20: .3}.get(i, 0)     # the two of them dance; every so often he remembers that somebody is watching, and tugs a thread to see if it holds
    return figure(t=t, hip=(30 + .5 * l, -74 - .5 * b), top=(17 + .6 * l, -112 - 1.1 * b), sh=(-13 + .5 * l - 2 * g, -109 - 1. * b + 1.5 * g), head=(-37 + .4 * l2 - 4 * g, -93 - .9 * b + 3 * g, .07 * l2 - .16 * g), jaw=.22 * g, eye={8: .5, 9: .1, 10: .5}.get(i, .95 + .15 * g), brow=.3 + .8 * g, hat=(0, -.8 * max(0, l3), .03 * l3),
        e1=(12 + .6 * l, -78 - 1.2 * d2), w1=(-20 + .4 * l, -64 - 4 * d2), b1=.08 + .14 * s3, e2=(-46 + .5 * l, -126 - 1.4 * d1), w2=(-76 + .5 * l, -88 - 5 * d1), b2=-.10 - .14 * s3, tail=(1.6 * l3, .8 * l2), p1=(-76 + .5 * l, -39 - 5 * d1, .10 * s3, .3 + .4 * d1 + .3 * g, .5 * s3), p2=(-20 + .4 * l, -38 - 4 * d2, -.10 * s3, .3 * s3, -.5 * s3), doll=.16 * l2 + .22 * g * (1 if i % 2 else -1), loop=(-104 + 9 * g - .8 * l3, -30 - 5 * g + 1.5 * l2, 1.), tense=.6 * g)
W0 = dict(p1=BASE['p1'], p2=BASE['p2'])
AT = steps(BASE, None,
    dict(top=(19, -113), sh=(-10, -112), head=(-33, -97, .06), brow=.8, e1=(14, -82), w1=(-14, -74), e2=(-43, -130), w2=(-68, -100), p1=(-65, -51, .15, .4, .4), p2=(-12, -48, .15, .5, .4), loop=(-98, -34, 1.), tense=.4),
    dict(hip=(32, -75), top=(26, -115), sh=(-2, -118), head=(-25, -106, .15), brow=1., jaw=.3, e1=(26, -92), w1=(6, -94), b1=.35, e2=(-34, -138), w2=(-48, -122), b2=.25, pback=1, p1=(-52, -80, .5, .5, .8), p2=(20, -60, .5, 1., .8), tail=(-3, -2), doll=-.2, loop=(-84, -50, 1.)),
    dict(x=4, hip=(34, -77), top=(33, -119), sh=(6, -126), head=(-16, -117, .26), jaw=.6, eye=1.1, e1=(38, -112), w1=(26, -132), b1=.7, e2=(-22, -150), w2=(-18, -148), b2=.6, p1=(4, -132, 1.1, .8, 1.), p2=(66, -100, 1.0, 1.4, 1.), tail=(-6, -4), doll=-.4, loop=(-66, -72, 1.), hat=(1, -2, .05)),
    dict(x=-6, hip=(25, -75), top=(8, -116), sh=(-26, -116), pback=0, head=(-51, -104, -.08), jaw=.8, e1=(-20, -84), w1=(-58, -74), b1=-.4, e2=(-60, -132), w2=(-88, -112), b2=-.5, p1=(-124, -88, -.85, 1., -1.), p2=(-80, -76, -.8, 1.1, -1.), tail=(9, 9), doll=.5, loop=(-110, -60, 1.), tense=.7, hat=(2, -5, .1)),
    dict(x=-16, hip=(22, -72), top=(-3, -109), sh=(-37, -101), head=(-62, -89, -.18), jaw=.95, eye=1.2, brow=1.3, e1=(-30, -66), w1=(-74, -52), b1=-.5, e2=(-70, -112), w2=(-104, -82), b2=-.6, k2=(2, -36), f2=(-13, 0), k1=(48, -38), f1=(47, 0), p1=(-152, -54, -.62, 1.1, -1.), p2=(-118, -40, -.55, -.38, -1.), tail=(14, 12), doll=.7, loop=(-140, -22, 1.), tense=1., hat=(3, -7, .14)),
    dict(x=-17, sh=(-36, -99), head=(-61, -87, -.14), jaw=.6, p1=(-154, -46, -.45, .1, -.6), p2=(-120, -36, -.40, -.75, -.6), w1=(-73, -49), w2=(-104, -78), tail=(4, 3), doll=.1, hat=(0, 0, .02), tense=.6),
    dict(x=-10, hip=(27, -74), top=(9, -112), sh=(-23, -108), head=(-46, -92, -.02), jaw=.2, eye=1., brow=.7, e1=(-8, -86), w1=(-42, -76), b1=.3, e2=(-54, -124), w2=(-86, -96), b2=.25, k2=(12, -40), f2=(0, -3), p1=(-104, -50, .5, .3, 1.), p2=(-54, -48, .45, .5, 1.), tail=(-5, -2), doll=-.4, loop=(-112, -36, 1.), tense=.3),
    dict(x=-4, hip=(29, -74), top=(15, -112), sh=(-15, -109), head=(-39, -93, .03), jaw=0., brow=.4, e1=(8, -80), w1=(-26, -66), b1=0., e2=(-48, -126), w2=(-78, -89), b2=0., k2=(16, -38), f2=(7, 0), k1=(53, -40), p1=(-82, -40, -.2, .3, -.4), p2=(-28, -39, -.2, .1, -.4), tail=(-2, 0), doll=.2, loop=(-106, -31, 1.)), dict(BASE, p1=(-77, -40, .06, .3, .2), p2=(-21, -39, .06, 0., .2), tail=(.6, 0), doll=-.08))
def nip(f, x, y, R, n, seed, k=1.):
    f.glow(blast(CX + x, GROUND + y, R, 1.08 * k, seed, 1.) * (~f.solid), SILK); sparks(f, [(CX + x + R * 1.5 * math.cos(j * 2.4 + seed), GROUND + y + R * 1.4 * math.sin(j * 1.9 + seed), 1.2) for j in range(n)], SILK)
def attack(i):
    f = idle(0) if i == 0 else figure(**{**AT[i], 't': i / 10})
    if i == 4: sweep(f, CX - 40, GROUND - 60, 102, 5.3, 3.9, 12, .8, SILK); sweep(f, CX - 20, GROUND - 60, 78, 5.4, 3.9, 10, .6, SILK)
    if i == 5: nip(f, -190, -44, 25, 9, 3); nip(f, -160, -24, 15, 6, 7); dust(f, CX - 150, GROUND - 1, 8, 34, .8, 2, WOOD[1:] + [IVORY[2]])
    if i == 6: nip(f, -192, -40, 14, 10, 5, .6); dust(f, CX - 150, GROUND - 3, 8, 42, .55, 2, WOOD[1:] + [IVORY[2]])
    return f
def cage(f, x, k, w, y1=-200., n=8, tight=0.):                      # the great cross, the one that moves the whole room
    air = ~f.solid; cy = GROUND + y1; hot = np.zeros((H, W)); g = CX + x; add = lambda m, v: np.maximum(hot, np.where(m, v, 0), out=hot)
    c1 = tube([(g - 50, cy + 5), (g, cy - 2), (g + 50, cy + 5)], (3., 4.2, 3.), 40)[0]; c2 = tube([(g + 16, cy - 15), (g - 16, cy + 17)], (3.2, 3.2), 20)[0]; add(c1 | c2, .66 * k); add((tube([(g - 46, cy + 4), (g, cy - 3), (g + 46, cy + 4)], (1., 1.6, 1.), 40)[0]), .95 * k)
    for j in range(n):
        u = (j + .5) / n * 2 - 1; a = (g + u * 46, cy + 4); b = (g + u * w, GROUND - 2); m = (g + u * (w * .5 + 23) * (1 - .55 * tight), (a[1] + b[1]) / 2); add(tube([a, m, b], (.9, 1.1, .9), 60)[0], (.6 + .25 * (j % 2)) * k)
        q = np.hypot(X - b[0], (Y - b[1] + 2) * 1.6); add(np.abs(q - 5) < 1.1, .8 * k)
    f.glow(hot * air, SILK)
ST = dict(k1=(50., -54.), k2=(19., -54.))
HV = steps(BASE, None,
    dict(sh=(-13, -105), head=(-37, -88, -.08), brow=1., e1=(11, -74), w1=(-24, -60), e2=(-44, -120), w2=(-68, -82), p1=(-68, -36, 0., .1, 0.), p2=(-24, -36, 0., 0., 0.), loop=(-96, -26, 1.)),
    dict(hip=(31, -66), top=(18, -101), sh=(-11, -96), head=(-35, -78, -.12), eye=.6, e1=(12, -66), w1=(-20, -54), e2=(-40, -108), w2=(-60, -72), k1=(58, -36), k2=(12, -34), p1=(-60, -34, .0, 0., .2), p2=(-20, -34, 0., .2, -.2), tail=(-1, 2), loop=(-86, -22, 1.)),
    dict(hip=(32, -59), top=(20, -92), sh=(-9, -86), head=(-32, -68, -.16), jaw=.2, brow=1.3, e1=(14, -58), w1=(-16, -52), e2=(-36, -98), w2=(-54, -70), k1=(62, -32), k2=(9, -31), tail=(-2, 4), loop=(-80, -18, 1.)),
    dict(ST, hip=(30, -88), top=(23, -130), sh=(-3, -140), head=(-24, -130, .16), jaw=.5, eye=1., e1=(22, -136), w1=(16, -156), b1=.3, e2=(-28, -164), w2=(-40, -164), b2=.1, pback=1, p1=(-48, -116, .3, .6, .7), p2=(26, -100, -.3, .9, -.7), tail=(1, -8), doll=.3, loop=(-70, -90, 1.), hat=(0, -3, 0.), tense=.5),
    dict(hip=(30, -98), top=(28, -138), sh=(6, -152), head=(-13, -145, .32), jaw=1., eye=1.2, k1=(49, -60), k2=(20, -60), e1=(36, -150), w1=(42, -172), b1=.5, e2=(-18, -178), w2=(-24, -184), b2=.4, p1=(-46, -140, .5, 1., 1.), p2=(66, -124, .6, 1.3, 1.), tail=(-3, -5), doll=-.3, loop=(-50, -112, 1.), hat=(0, -5, .06), tense=.8), dict(head=(-12, -146, .38), w1=(44, -174), w2=(-22, -186), p1=(-42, -146, .7, 1., .7), p2=(74, -128, .8, 1.4, .7), tail=(-5, -4)),
    dict(x=-10, hip=(23, -84), top=(3, -127), sh=(-31, -128), pback=0, head=(-56, -116, -.08), jaw=1.1, k1=(47, -46), k2=(14, -48), e1=(-22, -98), w1=(-66, -92), b1=-.4, e2=(-66, -148), w2=(-100, -132), b2=-.5, p1=(-136, -112, -.85, 1., -1.), p2=(-94, -100, -.8, 1.2, -1.), tail=(10, 12), doll=.5, loop=(-130, -90, 1.), hat=(3, -8, .14), tense=1.),
    dict(x=-20, hip=(17, -70), top=(-12, -104), sh=(-45, -94), head=(-69, -82, -.22), jaw=1.1, eye=1.3, brow=1.5, e1=(-38, -58), w1=(-82, -46), b1=-.3, e2=(-80, -102), w2=(-116, -72), b2=-.3, k1=(46, -34), f1=(46, 0), k2=(-6, -34), f2=(-20, 0), p1=(-154, -36, -.35, .2, -1.), p2=(-114, -36, -.35, -.6, -1.), tail=(16, 16), doll=.8, loop=None, hat=(4, -11, .2)),
    dict(x=-21, hip=(18, -68), sh=(-44, -90), head=(-68, -78, -.26), w1=(-80, -44), w2=(-114, -68), p1=(-150, -35, -.2, 0., -.6), p2=(-112, -35, -.2, -.9, -.6), tail=(6, 6), doll=.2, hat=(1, -3, .05)), dict(x=-19, hip=(19, -72), top=(-7, -108), sh=(-39, -98), head=(-63, -86, -.12), jaw=.7, e1=(-26, -72), w1=(-70, -62), e2=(-70, -114), w2=(-106, -90), p1=(-138, -40, .2, .3, .5), p2=(-96, -42, .2, 0., .5), tail=(-2, 0), doll=-.2, hat=(0, 0, 0)),
    dict(x=-12, hip=(26, -74), top=(8, -112), sh=(-23, -108), head=(-47, -91, .02), jaw=.3, eye=1., brow=.8, e1=(-6, -86), w1=(-40, -74), b1=.2, e2=(-54, -124), w2=(-86, -94), b2=.2, k1=(50, -40), f1=(47, 0), k2=(10, -40), f2=(-2, -3), p1=(-104, -46, .4, .3, .8), p2=(-50, -44, .35, .3, .8), tail=(-5, -2), doll=-.4, loop=(-116, -34, 1.), tense=.3),
    dict(x=-5, hip=(29, -74), top=(15, -112), sh=(-15, -109), head=(-39, -93, .03), jaw=0., brow=.4, e1=(8, -80), w1=(-26, -66), b1=0., e2=(-48, -126), w2=(-78, -89), b2=0., k2=(16, -38), f2=(7, 0), k1=(53, -40), p1=(-82, -40, -.2, .3, -.4), p2=(-28, -39, -.2, .1, -.4), tail=(-2, 0), doll=.2, loop=(-106, -31, 1.), tense=0.), dict(BASE, p1=(-77, -40, .06, .3, .2), p2=(-21, -39, .06, 0., .2), tail=(.6, 0), doll=-.08))
def heavy(i):
    if i == 0: return idle(0)
    f = figure(**{**HV[i], 't': i / 14}); D_ = WOOD[1:] + [IVORY[2]]
    if i in (5, 6): cage(f, -150, .35 + .3 * (i - 5), 44, -196, 4)
    if i == 7: cage(f, -154, .85, 50, -186); sweep(f, CX - 40, GROUND - 84, 116, 5.4, 4.0, 14, .8, SILK)
    if i == 8: cage(f, -166, 1., 56, -170); nip(f, -178, -34, 36, 16, 3); dust(f, CX - 160, GROUND - 1, 14, 62, 1.1, 3, D_)
    if i == 9: cage(f, -166, 1., 30, -164, tight=1.); nip(f, -186, -40, 26, 16, 6, .8); dust(f, CX - 160, GROUND - 2, 14, 72, .9, 3, D_)
    if i == 10: cage(f, -164, .7, 22, -172, tight=1.); dust(f, CX - 160, GROUND - 4, 12, 78, .55, 3, D_)
    if i == 11: cage(f, -160, .3, 40, -190, 5)
    return f
BOW = dict(hip=(34, -75), top=(15, -109), sh=(-16, -92), head=(-38, -66, -.34))
CT = steps(BASE, None,
    dict(sh=(-12, -110), head=(-35, -95, .05), w1=(-18, -68), w2=(-74, -93), p1=(-75, -43, 0., .2, .2), p2=(-18, -42, 0., .3, -.2), brow=0.), dict(hip=(32, -74), top=(16, -111), sh=(-14, -102), head=(-38, -80, -.14), e1=(14, -74), w1=(-14, -62), e2=(-48, -116), w2=(-82, -84), p1=(-82, -39, -.12, .1, 0.), p2=(-14, -38, -.12, .5, 0.), hat=(0, -5, 0.), loop=(-108, -20, .5)),
    dict(BOW, e1=(16, -66), w1=(-6, -58), e2=(-50, -106), w2=(-88, -76), p1=(-88, -37, -.32, .1, .2), p2=(-6, -36, -.30, .9, .2), hat=(-4, -18, .22), eye=.5, tail=(4, 4), doll=-.3), dict(sh=(-17, -88), head=(-39, -60, -.42), hat=(-8, -24, .34), eye=.1, p1=(-88, -36, -.45, .1, .2), p2=(-5, -35, -.42, 1.1, .2), jaw=.1), dict(hat=(-9, -26, .38), tail=(2, 3)), dict(hat=(-8, -24, .34), head=(-39, -60, -.40), eye=.6, tail=(4, 4)), dict(hat=(-9, -26, .38), head=(-40, -61, -.36), eye=1.2, brow=1.2, jaw=.3, tail=(2, 3)),
    dict(hat=(-6, -20, .28), sh=(-16, -93), head=(-40, -70, -.28), eye=1.1, tail=(0, 0), doll=.2), dict(hip=(31, -74), top=(16, -112), sh=(-14, -104), head=(-38, -86, -.08), hat=(-1, -9, .08), jaw=0., brow=.5, e1=(13, -76), w1=(-16, -64), e2=(-47, -122), w2=(-79, -88), p1=(-79, -39, -.1, .2, .2), p2=(-16, -38, -.1, .3, 0.), loop=(-105, -28, 1.)), dict(BASE, hat=(0, 0, -.02), tail=(-1, 0), p1=(-76, -41, 0., .3, .1), p2=(-20, -40, 0., 0., .1)), None)
def cast(i):
    if i in (0, 11): return idle(0)
    f = figure(**{**CT[i], 't': i / 12}); k = {3: .4, 4: .75, 5: 1., 6: 1., 7: 1., 8: .75, 9: .35}.get(i, 0)
    if k:                                                          # the curtain of silk comes down behind him. It is not the end
        air = (~f.solid) & (Y < GROUND - 1); c0 = CX - 14; top = GROUND - 158; drop = GROUND - 158 + 158 * min(1, k * 1.15); u = (X - c0) / 104; fold = .5 + .5 * np.sin(X * .36 + 3.2 * np.sin(Y * .02 + 1) * np.sign(u) + .5 * i); open_ = .34 + .52 * (np.clip((Y - top) / 158, 0, 1) - .55) ** 2 * 3.0; side = (np.abs(u) < 1.0) & (np.abs(u) > open_) & (Y > top) & (Y < drop - 3 * fold)
        f.glow(np.where(side, k * (.12 + .5 * fold ** 2.2 + .16 * (np.abs(np.abs(u) - open_) < .03)), 0) * air, SILK)
        sc = (Y > top - 12) & (Y < top + 14 + 9 * np.abs(np.sin((X - c0) * math.pi / 34.6))) & (np.abs(u) < 1.05); f.glow(np.where(sc, k * (.30 + .42 * (.5 + .5 * np.sin(X * .5)) + .3 * (np.abs(Y - top - 13 - 9 * np.abs(np.sin((X - c0) * math.pi / 34.6))) < 1.6)), 0) * air, SILK)
        sparks(f, [(CX - 14 + 90 * math.cos(j * 2.4 + i * .3), GROUND - 20 - (j * 29 + i * 9) % 130, 1.1 * k) for j in range(12)], SILK)
    return f
HT = steps(BASE, dict(x=8, hip=(34, -76), top=(31, -114), sh=(4, -119), head=(-17, -109, .42), jaw=1.1, eye=.2, brow=-1., hat=(7, -13, .4), e1=(31, -96), w1=(12, -112), b1=.7, e2=(-22, -140), w2=(-44, -134), b2=.8, p1=(-48, -82, .8, .9, 1.), p2=(16, -78, .8, 1.3, 1.), lim=.3, tail=(-7, 6), doll=-.7, loop=None, k1=(56, -42), k2=(20, -40), f2=(9, -3)),
    dict(x=14, sh=(9, -121), head=(-10, -112, .60), eye=.1, hat=(13, -25, .85), w1=(20, -120), w2=(-34, -142), p1=(-26, -92, 1.2, 1., 1.), p2=(40, -88, 1.2, 1.4, 1.), tail=(-9, 8), doll=-1.), dict(x=11, top=(25, -113), sh=(-3, -114), head=(-26, -101, .22), jaw=.6, eye=.7, hat=(9, -26, .5), e1=(20, -84), w1=(-6, -86), b1=.2, e2=(-36, -134), w2=(-62, -112), b2=.2, p1=(-62, -56, -.3, .4, -.8), p2=(-4, -54, -.3, .6, -.8), tail=(3, -3), doll=.5, f2=(7, 0), lim=.1),
    dict(x=7, hip=(31, -75), top=(19, -112), sh=(-11, -110), head=(-35, -94, .04), jaw=.2, eye=1., brow=1.2, hat=(3, -13, .15), e1=(13, -78), w1=(-18, -68), e2=(-45, -127), w2=(-74, -92), b2=-.1, p1=(-74, -42, .3, .2, .6), p2=(-18, -40, .3, .2, .6), tail=(1, 1), doll=-.3, loop=(-100, -34, 1.), lim=0.), dict(x=3, hat=(0, 0, 0), head=(-37, -92, 0.), jaw=0., p1=(-77, -39, -.12, .3, -.3), p2=(-21, -38, -.12, 0., -.3), doll=.15, brow=.9, k1=BASE['k1'], k2=BASE['k2']), dict(BASE, x=1, brow=.6, p1=(-76, -40, .05, .3, .1), p2=(-20, -39, .05, 0., .1)), None)
def hurt(i): return idle(0) if i == 6 else figure(**{**HT[i], 't': i / 7})
LAY = dict(p1=(-92, -9, 1.42, 0., .1), p2=(-34, -10, 1.45, -1.4, 0.), lim=1.)
DT = steps(BASE, dict(HT[0]), dict(HT[1]), dict(x=10, top=(22, -113), sh=(-7, -112), head=(-31, -98, .1), jaw=.4, eye=1.1, brow=-.6, hat=(2, -6, .1), e1=(16, -80), w1=(-12, -72), b1=.1, e2=(-40, -130), w2=(-68, -100), b2=0., p1=(-68, -44, .2, .3, .3), p2=(-12, -42, .2, .2, .3), tail=(1, 0), doll=.4, loop=(-96, -20, 1.), tense=1., k1=BASE['k1'], k2=BASE['k2'], f2=BASE['f2'], lim=0.),
    dict(x=8, strings=.35, tense=0., p1=(-78, -26, .8, .1, .4), p2=(-20, -26, .8, -.5, .4), lim=.7, loop=(-98, -8, 1.), head=(-34, -92, -.12), jaw=.6), dict(LAY, strings=0., loop=None, head=(-36, -91, -.2), eye=1.2, doll=-.1, hat=(0, 0, 0)),
    dict(h1=1, h2=1, e1=(6, -72), w1=(-30, -62), e2=(-52, -108), w2=(-64, -76), head=(-38, -92, -.10), jaw=.9, brow=-1., cut=1.), dict(hip=(34, -62), top=(20, -98), sh=(-10, -95), head=(-35, -79, -.04), k1=(64, -38), k2=(6, -36), e1=(8, -62), w1=(-16, -38), e2=(-44, -78), w2=(-66, -46), jaw=.7, eye=.9, hat=(1, -4, 0.), tail=(3, 3)),
    dict(hip=(36, -40), top=(20, -72), sh=(-10, -67), head=(-34, -50, -.2), k1=(72, -38), k2=(-2, -36), e1=(10, -40), w1=(-12, -14), e2=(-40, -48), w2=(-66, -18), jaw=.5, hat=(4, -20, .16), tail=(6, 12)), dict(hip=(38, -20), top=(20, -42), sh=(-10, -35), head=(-34, -22, -.42), k1=(74, -34), k2=(-2, -30), e1=(12, -20), w1=(-8, -5), e2=(-38, -24), w2=(-68, -5), eye=.6, jaw=.7, hat=(18, -36, .4), tail=(9, 12)),
    dict(hip=(40, -12), top=(18, -25), sh=(-12, -18), head=(-38, -12, -.72), k1=(72, -24), k2=(2, -22), e1=(12, -9), w1=(-10, -4), e2=(-40, -12), w2=(-72, -4), eye=.3, jaw=.2, hat=(12, -20, .6), tail=(14, 0)), dict(head=(-39, -11, -.80), eye=.1, hat=(4, -6, .3), jaw=.4), dict(eye=0., hat=(3, -4, .24)))
def death(i):
    f = figure(**{**DT[min(i, len(DT) - 1)], 't': i / 17})
    if i in (3, 4): sparks(f, [(CX - 50 + 46 * math.cos(j * 2.4), GROUND - 66 + 30 * math.sin(j * 1.9), 1.2) for j in range(12)], SILK)
    if i in (4, 9): dust(f, CX - (60 if i == 4 else 0), GROUND - 1, 10, 44 if i == 4 else 62, .6 if i == 4 else 1., 3, WOOD[1:] + [IVORY[2]])
    f.gone = {11: .10, 12: .27, 13: .47, 14: .68, 15: .90, 16: 9}.get(i, 0); return f
CLIPS = dict(idle=(idle, 24), attack=(attack, 10), cast=(cast, 12), hurt=(hurt, 7), death=(death, 17), heavy=(heavy, 14)); STRIKES = dict(attack=[5], heavy=[8]); VOICE, LIGHT, BITS, HEAVY_VOICE = 'mannequin', SILK, COAT, 'weaver_web'
