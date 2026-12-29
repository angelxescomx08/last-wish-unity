"""La Dama Negra: she is not standing on the board, the board is hers. She has already won: she only keeps moving the pieces out of good manners."""
import kit; CANVAS = (432, 246, 266, 220); kit.canvas(*CANVAS)
from kit import *
EBONY = ramp('05060c', '131724', '272f42', '46526a', '8492ae', 'eaf2fa'); IVORY = ramp('4c3a3c', '95806e', 'd2be9a', 'f4e8ca', 'fffdf2'); GOLD = ramp('42200f', '925a1c', 'd89e34', 'fadb74', 'fffbd8'); BLOOD = ramp('2c0614', '700f28', 'ba2638', 'ee5c4c', 'ffac8c'); WALNUT = ramp('1d0f12', '43231d', '77452c', 'a97040', 'd6a466'); STONE = ramp('0b0b16', '1f2032', '3a3d56', '61678a', '9ba4c4')
CHECKED = ramp('7a0a20', 'e0203c', 'ff6450', 'ffc49c', 'ffffff')
PALETTE = EBONY + IVORY + GOLD + BLOOD + WALNUT + STONE
HW, HH, TH = 84., 21., 10.                                         # the board: half its width, half its depth, how thick it is
#  bd: the board (away, turn); squares: the ones that are threatened: (a, b, how much), 0..7 from the back corner to the right and to the left
#  q: where she is from the middle of the board, how high, her turn; lift: she tilts on the rim of her base; head; cape: how it opens and how late it comes
#  e, w, a: elbow, wrist, turn of the hand that plays (from her feet, before she turns); hold: the piece between its fingers (0 none, 1 a pawn that was yours); e2, w2, a2: the other arm; g2: 0 it rests, 1 open claw
#  rook: its place, its turn, front: before her; ro: how open its gate is, rl: its light; pawns: place, height, turn, fright of each
BASE = dict(x=0., bd=(0., 0., 0.), squares=(), q=(8., 0., 0.), sq=.92, lift=1., head=(0., 0., 0.), lid=.35, brow=0., jaw=0., look=0., cape=(0., 0.), e=(-29., -52.), w=(-45., -60.), a=-2.5, hold=1, e2=(31., -58.), w2=(42., -70.), a2=.5, g2=0., rook=(58., -4., 0., 0), ro=0., rl=.7, pawns=((-65., -1.2, 0., 0., 0.), (-48.5, 3., 0., 0., 0.), (-32., 7.2, 0., 0., 0.), (-15.5, 11.4, 0., 0., 0.)), king=None, chain=0., crown=(0., 0., 0.), off=None, cf=None, lost=None, tiles=(), t=0.)
def figure(**kw):
    p = dict(BASE); p.update(kw); f = Fig(); t = p['t']; bx, by, br = p['bd']; ox = CX + p['x']; c, s = math.cos(br), math.sin(br)
    D = HH + TH + 4; B = lambda u, v: (ox + bx + u * c - (v - D) * s, min(GROUND + .6, GROUND + by + u * s + (v - D) * c)); iu, iv = (X - ox - bx) * c + (Y - GROUND - by) * s, (Y - GROUND - by) * c - (X - ox - bx) * s + D
    def frame(o, r, k=1.): z, y = math.cos(r), math.sin(r); return lambda *L: [(o[0] + k * (u * z - v * y), min(GROUND + .6, o[1] + k * (u * y + v * z))) + tuple(w) for u, v, *w in L]
    ALL = np.ones((H, W), bool)
    # --- turned on the lathe: a profile (height, half width) and the shine of the lacquer
    def lathe(o, r, prof, ramp_, lo=0., sq=1., round_=.20, gloss=1., tex=None):
        dx, dy = X - o[0], Y - o[1]; z, y = math.cos(r), math.sin(r); U = dx * z + dy * y; V = (-dx * y + dy * z) / sq; vs, ws = [q[0] for q in prof], [q[1] for q in prof]; w0 = np.interp(V, vs, ws); a = np.clip(U / np.maximum(w0, .1), -1, 1); Vc = V - round_ * w0 * np.sqrt(1 - a * a); w = np.interp(Vc, vs, ws); a = U / np.maximum(w, .1); m = (np.abs(a) < 1) & (Vc > vs[0]) & (Vc < vs[-1]); k = (np.interp(Vc + 1, vs, ws) - np.interp(Vc - 1, vs, ws)) / 2
        v = (.30 if ramp_ is not EBONY else .20) - .13 * a + gloss * (.46 * np.exp(-((a + .46) / .15) ** 2) + .16 * np.exp(-((a - .80) / .09) ** 2)) + np.clip(k, -1, 1.2) * .16 + lo; v = v + (tex(a, Vc) if tex else 0); f.part(m, ramp_, v); return m, a, Vc
    # --- the board: walnut, gold and sixty-four reasons to be careful
    def board():
        L, R_, F_, K = (-HW, 0), (HW, 0), (0, HH), (0, -HH); P = lambda *q: [B(*z) for z in q]
        for u, v in ((-HW + 6, 1.6), (HW - 6, 1.6), (0, HH - 1.6)): q = B(u, v + TH); f.form([(q[0] - 5.4, q[1] - 2), (q[0] + 5.4, q[1] - 2), (q[0] + 4, q[1] + 1.4), (q[0] + 5.4, q[1] + 4.6, 1), (q[0] - 5.4, q[1] + 4.6, 1), (q[0] - 4, q[1] + 1.4)], GOLD, 3, -.02)
        f.slab(P(L, F_, (0, HH + TH), (-HW, TH)), WALNUT, .56, .1, .2); f.slab(P(F_, R_, (HW, TH), (0, HH + TH)), WALNUT, .30, .1, .2)
        for sd in (-1, 1):
            E = lambda u, v: B(sd * HW * (1 - u), HH * u + v); lo = .1 if sd < 0 else -.14
            f.slab([E(0, 0), E(1, 0), E(1, 2.4), E(0, 2.4)], GOLD, .74 + lo); f.slab([E(0, TH - 1.6), E(1, TH - 1.6), E(1, TH), E(0, TH)], GOLD, .5 + lo)
            for k in range(3): a, b = .08 + k * .30, .32 + k * .30; f.slab([E(a, 4), E(b, 4), E(b, TH - 3), E(a, TH - 3)], WALNUT, .74 + lo * 1.4, .1, .3); q = E((a + b) / 2, TH / 2 + .6); f.orb(q[0], q[1], 1.6, 1.6, GOLD, .14)
        a, b = (iv / HH + iu / HW) / 2 + .5, (iv / HH - iu / HW) / 2 + .5; top = (a > 0) & (a < 1) & (b > 0) & (b < 1); f.part(top, WALNUT, .82); e = .045; i, j = np.floor((a - e) / (1 - 2 * e) * 8).astype(int), np.floor((b - e) / (1 - 2 * e) * 8).astype(int); inn = top & (i >= 0) & (i < 8) & (j >= 0) & (j < 8); rim = top & ~inn & (np.minimum.reduce([a, b, 1 - a, 1 - b]) > e * .55); f.flat(rim, GOLD[2])
        white = (i + j) % 2 == 0; sh = noise(X * .10, Y * .5, 5) - .5; f.ink(inn & white, IVORY, .72 + .16 * (iv / HH) * -1 + .1 * sh); f.ink(inn & ~white, EBONY, .27 + .10 * sh + .22 * (np.abs(iu - iv * 1.4 + 30) < 7) + .16 * (np.abs(iu - iv * 1.4 + 14) < 2.4))
        for z, y, k in p['squares']:
            m = inn & (i == z) & (j == y)
            if k > .02: f.glow(np.where(m, k * (.78 + .34 * np.minimum.reduce([(a - e) / (1 - 2 * e) * 8 - z, (b - e) / (1 - 2 * e) * 8 - y, z + 1 - (a - e) / (1 - 2 * e) * 8, y + 1 - (b - e) / (1 - 2 * e) * 8]) * -1.2 + .1), 0), CHECKED)
    # --- the pawns: four, and none of them has been asked
    def pawn(k):
        x, y, h, r, fear = p['pawns'][k]
        if y > 900: return
        o = B(x, y) if not isinstance(x, complex) else None; o = (o[0], o[1] - h); Z = frame(o, r); sw = .0
        q = Z((-6.4, -9))[0]; e = Z((-8.6, -27), (-5.2, 1)); m, _, _ = f.limb([e[1], e[0]], (.95, .95), WALNUT, .34, n=10); f.norim |= grow(m); f.form(Z((-8.7, -33.4, 1), (-10.6, -28), (-8.6, -25.6), (-6.6, -28)), IVORY, 2, .14)
        lathe(o, r, ((-21, 1.4), (-19.6, 4.6), (-18.2, 5.), (-17, 3.), (-11, 3.4), (-6, 5.4), (-4.4, 7.4), (-2.6, 6.6), (-1.6, 8.2), (1.2, 8.2)), EBONY, .02 + .02 * k, .96); g = Z((-6.6, -3.2), (0, -1.4), (6.6, -3.2)); f.stroke(g, GOLD[2], .7)
        h_ = Z((0, -24.6 - .8 * fear))[0]; f.orb(h_[0], h_[1], 6.2, 6.2, EBONY, .02); f.stroke(Z((-4, -28), (-1.6, -29.4)), EBONY[5], .8); l = .5 * math.sin(tau * t + k)
        for u in (-3.4, .8): z = Z((u + .3 * l, -24.6 - .8 * fear))[0]; m = np.hypot((X - z[0]) / 1.7, (Y - z[1]) / (1.5 + .8 * fear)) < 1; f.flat(m, IVORY[4]); f.flat(m & (np.hypot(X - z[0] + .8 - fear * .6, Y - z[1]) < .8), EBONY[0])
        a = Z((3, -13), (-3, -10.6), (-6.4, -11 - 2 * fear)); f.limb(a, (1.6, 1.5, 1.5), EBONY, .16, n=16)
    # --- the rook: her house, her brother, or her dog. Nobody has dared to ask
    def rook():
        x, y, r, _ = p['rook']; o = B(x, y); Z = frame(o, r); brick = lambda a, v: -.16 * (((v + 80) % 7.4 < 1) | (((np.arcsin(np.clip(a, -1, 1)) * 5 + (np.floor((v + 80) / 7.4) % 2) * .5) % 1 < .13))) * ((v < -14) & (v > -47)) + .07 * (noise(X * .5, Y * .5, 6) - .5)
        lathe(o, r, ((-47, 13.4), (-20, 14.6), (-14, 17), (-13, 19.6), (-9, 20.4), (-7, 18.6), (-5, 22), (1.2, 22)), STONE, .13, tex=brick, gloss=.55); f.stroke(Z((-19, -8.4), (0, -4.4), (19, -8.4)), GOLD[2], .9)
        lathe(o, r, ((-62, 16.4), (-52, 16.4), (-49, 14.6), (-46, 13.4)), STONE, .18, gloss=.55); f.flat(ball(*Z((0, -62.4))[0], 14.6, 3.6, r)[0], STONE[0])
        for u, h in ((-13.6, 0), (-4.8, 2.4), (4.8, 2.4), (13.6, 0)): f.slab(Z((u - 3.1, -69 + h), (u + 3.1, -69 + h), (u + 3.1, -57 + h), (u - 3.1, -57 + h)), STONE, .78 - .012 * (u + 14), .3, .2); f.stroke(Z((u - 2.8, -68.6 + h), (u + 2.8, -68.6 + h)), STONE[4], .6)
        f.stroke(Z((-15.8, -53.4), (0, -49.8), (15.8, -53.4)), GOLD[2], .9)
        for sd, u in ((-1, -7.6), (1, 4.4)):                          # two arrow slits that follow you
            f.form(Z((u - 3.2, -34, 1), (u - 3.2, -40), (u, -44), (u + 3.2, -40), (u + 3.2, -34, 1)), STONE, 2, -.4); q = Z((u, -38))[0]; f.glow(np.where(np.hypot((X - q[0]) / 2.3, (Y - q[1]) / 3.6) < 1, p['rl'] * (1.1 - .3 * np.hypot(X - q[0] + .6, Y - q[1])), 0), CHECKED); f.stroke(Z((u - 4, -44.6 + (1.8 if sd < 0 else 0)), (u + 4, -44.6 + (1.8 if sd > 0 else 0))), STONE[0], 1.2)
        g = p['ro']; m = ring(Z((-11, -13, 1), (-11, -23), (-1.6, -30.6), (7.8, -23), (7.8, -13, 1))); f.flat(m, STONE[0])
        if g > .05: f.glow(np.where(m, g * (.4 + .5 * noise(X * .2, Y * .2 - t * 6, 3)), 0), CHECKED)
        for k in range(4): u = -8.4 + k * 4.6; f.stroke(Z((u, -31 - 8 * g), (u, -15.4 - 9 * g)), GOLD[1 + k % 2], .75, m); q = Z((u, -14 - 9 * g))[0]; f.flat((np.abs(X - q[0]) + np.abs(Y - q[1]) < 1.8) & m, GOLD[3])
        for v in (-26, -20): f.stroke(Z((-11, v - 9 * g), (8, v - 9 * g)), GOLD[1], .7, m)
    # --- she
    qx, qh, qr = p['q']; o = B(qx, -2); o = (o[0], o[1] - qh - p['lift'] * abs(math.sin(qr)) * 24); r0 = qr + br; k_ = p['sq']; Q0 = frame(o, r0); Q = lambda *L: Q0(*[(q[0], q[1] * k_, *q[2:]) for q in L])
    if p.get('off'): o = (CX + p['off'][0], GROUND + p['off'][1] - p['lift'] * abs(math.sin(qr)) * 24); Q0 = frame(o, r0)
    cw, cl = p['cape']
    def cape():
        P = Q((-13, -66), (0, -70), (13, -67), (22 + 5 * cw, -52), (30 + 12 * cw + 4 * cl, -34), (36 + 17 * cw + 9 * cl, -16), (47 + 20 * cw + 14 * cl, -1 - 3 * cw), (30 + 14 * cw + 10 * cl, 3 - 2 * cw), (10 + 5 * cl, 4), (-10, 3), (-24 - 9 * cw + 4 * cl, 1 - 2 * cw), (-27 - 9 * cw + 3 * cl, -18), (-20 - 5 * cw, -44))
        m = ring(P); dx, dy = X - o[0], (Y - o[1]); z, y = math.cos(r0), math.sin(r0); U, V = dx * z + dy * y, (-dx * y + dy * z) / k_; d = np.clip((V + 68) / 70, 0, 1.1); hw = 13 + (34 + 18 * cw) * d ** 1.2; cx_ = (10 + 12 * cl + 5 * cw) * d ** 1.6; a = (U - cx_) / hw; fold = np.sin(a * 9 + 2 * d + .8 * cl); i = np.floor(a * 3.6 + .10 * fold).astype(int) + np.floor(d * 7.6 + .07 * fold).astype(int)
        sh = relief(m, 7) - .5; f.part(m, EBONY, .30 + .5 * sh + .20 * fold); f.ink(m & (i % 2 == 0), IVORY, .56 + .5 * sh + .17 * fold); f.stroke(P[4:11], GOLD[2], 1.); f.stroke([(x, y - 1.2) for x, y in P[4:11]], GOLD[3], .5)
        f.form(Q((-13, -66), (13, -67), (17 + 3 * cw, -50), (22 + 8 * cw + 2 * cl, -26), (22 + 7 * cw + 3 * cl, -4), (0, 1), (-20 - 6 * cw, -3), (-20 - 5 * cw, -24), (-16 - 2 * cw, -48)), BLOOD, 7, -.24, cut=m)
    def arm(s0, e, w, a, lo, wd=1.):
        S_, e, w = Q(s0)[0], Q(e)[0], Q(w)[0]; d1, d2 = math.atan2(e[1] - S_[1], e[0] - S_[0]), math.atan2(w[1] - e[1], w[0] - e[0]); n1, n2 = math.hypot(e[0] - S_[0], e[1] - S_[1]), math.hypot(w[0] - e[0], w[1] - e[1])
        A1, A2 = frame(S_, d1), frame(e, d2); f.form(A2((-1, -2.8), (n2 * .3, -4.), (n2 * .72, -3.), (n2 * .92, -2.), (n2 * .98, -3.2), (n2 * .98, 3.2), (n2 * .92, 2.), (n2 * .72, 2.6), (n2 * .3, 3.4), (-1, 2.8)), EBONY, 3, lo - .13); f.stroke(A2((1, -2), (n2 * .35, -2.6), (n2 * .8, -1.4)), EBONY[5], .6)
        f.form(A1((0, -4.6), (n1 * .4, -5), (n1 * .8, -3.2), (n1 * .92, -2.4), (n1 * .92, 2.4), (n1 * .8, 3), (n1 * .4, 4.4), (0, 4.4)), EBONY, 3, lo - .10); f.stroke(A1((1, -2.6), (n1 * .45, -3.2), (n1 * .84, -1.4)), EBONY[5], .6); f.orb(e[0], e[1], 3.6, 3.6, EBONY, .02); f.flat(np.hypot(X - e[0] + 1, Y - e[1] + 1.2) < .9, EBONY[5]); f.orb(S_[0], S_[1], 6.2, 6., EBONY, lo - .10); f.stroke([(S_[0] - 3.6, S_[1] - 2.6), (S_[0] - 1, S_[1] - 4)], EBONY[5], .8)
        q = A2((n2 * .95, 0))[0]; f.limb(A2((n2 * .95, -3.2), (n2 * .95, 3.2)), (1.4, 1.4), GOLD, .1, n=10); return w, a + r0
    def hand(w, a, mode, lo=0., hold=0):                              # carved: five fingers like five bishops
        Z = frame(w, a); f.form(Z((-1, -3), (4, -4.2), (8, -3), (8, 3), (4, 4), (-1, 3)), EBONY, 3, lo - .04)
        if hold:
            K = frame(Z((13.6, -7))[0], .12 * math.sin(tau * t)); piece(K, .92)
        F_ = (((6, -3), (10, -8), (13, -11.4)), ((7.6, -1), (13, -4), (16.4, -4)), ((7.6, 1), (13.4, 1), (17, 3)), ((6.6, 3), (11, 5.6), (14, 9))) if not hold else (((6, -3), (7.6, -9), (11.4, -11.6)), ((7.6, -1), (12.6, -2.4), (17, -5.4)), ((7.6, 1), (13.4, 3), (18, 2)), ((6.6, 3), (11, 7.6), (15.4, 9.6)))
        if mode == 0: F_ = (((6, -3), (10, -3.4), (12, 1)), ((7, -1.4), (11.6, -1), (12.6, 3.6)), ((7, .6), (11, 2), (11.4, 6)), ((5.6, 2.4), (9, 4.6), (8.8, 8)))
        for k, L in enumerate(F_): f.limb(Z(*L), (1.8, 1.6, .7), EBONY, lo + .04 - .02 * k, n=20); q = Z(L[1])[0]; f.flat(np.hypot(X - q[0], Y - q[1]) < .8, EBONY[5])
        f.limb(Z((1, 3), (4, 7.4), (9, 8.6)), (1.8, 1.6, .8), EBONY, lo - .02, n=16)
        return Z
    def piece(K, z, lo=0.):                                           # one of yours: ivory, small, and it does not like where it is
        f.form(K((-5 * z, 6 * z), (-4 * z, 3 * z), (-1.8 * z, -1 * z), (-1.6 * z, -4 * z), (1.6 * z, -4 * z), (1.8 * z, -1 * z), (4 * z, 3 * z), (5 * z, 6 * z)), IVORY, 3, .10 + lo); q = K((0, -6.6 * z))[0]; f.orb(q[0], q[1], 3.9 * z, 3.9 * z, IVORY, .12 + lo); [f.flat((np.abs(X - e[0]) < .7) & (np.abs(Y - e[1]) < .9), IVORY[0]) for e in K((-1.8 * z, -6.6 * z), (.8 * z, -6.6 * z))]
    def body():
        sk = lambda a, v: 0 * a
        m, a, V = lathe(o, r0, ((-45, 7.6), (-39, 9.), (-30, 12.4), (-21, 17.4), (-15, 21.4), (-13.4, 21.8)), EBONY, .02, k_)
        th = np.arcsin(np.clip(a, -1, 1)) * 3.2 + 40; g = m & (V > -28) & (V < -15); z = (np.floor(th) + np.floor((V + 28) / 6.5)) % 2 == 0; f.ink(g & z, IVORY, .60 - .24 * a + .24 * np.exp(-((a + .46) / .15) ** 2)); [f.flat(m & (np.abs(V - y) < .8), GOLD[2]) for y in (-28.6, -15)]; fl = m & (V < -29.4); f.ink(fl, EBONY, .24 - .12 * a + .30 * np.exp(-((a + .46) / .15) ** 2) - .16 * (np.abs(((th * 1.5) % 1) - .5) < .16))
        lathe(o, r0, ((-14, 21.), (-12.6, 23.), (-10.6, 23.), (-9.6, 21.)), GOLD, .22, k_, gloss=.8); lathe(o, r0, ((-10, 21.4), (-8, 25.4), (-5.6, 25.6), (-4, 23.4)), EBONY, .05, k_); lathe(o, r0, ((-4, 25.), (-2.4, 27.4), (1.2, 27.4)), BLOOD, .16, k_, gloss=.35)
        # what she wears at her waist: the ones she has taken
        for k, (u, v) in enumerate(((13., -27), (18.6, -21))): q = Q((u + 1.6 * p['chain'] * (1 + .3 * k), v))[0]; f.stroke(Q((u * .5, -43), (u * .9 + p['chain'] * .6, -36 + k), (u + p['chain'], v - 8)), GOLD[2], .6); piece(frame(q, r0 + .10 * p['chain'] + .06 * (k - 1)), .80, .02)
        f.stroke(Q((-8, -44), (-1, -41.4), (8, -43.8)), GOLD[3], 1.2)
        f.form(Q((-6.6, -44), (-7.6, -51), (-12.4, -60), (-10, -67), (-2, -68.6), (8, -68), (11.4, -61), (8, -52), (6.6, -44)), EBONY, 7, -.10); f.form(Q((-7, -66.6), (1, -66.8), (3, -59), (-1.6, -46, 1), (-6, -57)), BLOOD, 4, .06)
        for k in range(4): q = Q((-1.7 + .1 * k, -63.4 + k * 4.4))[0]; f.orb(q[0], q[1], 1.4, 1.4, GOLD, .18)
        f.stroke(Q((-9.6, -61), (-7.4, -52), (-5.6, -46)), EBONY[5], .9); f.stroke(Q((9.6, -60), (7.6, -51)), EBONY[4], .6)
    def head():
        hx_, hy_, hr = p['head']; hz = 1.14; H_ = about((0, -70), hr, (hx_, hy_), hz); K = lambda *L: Q(*[H_(q) for q in L]); on = K((0, -70))[0]; rr = r0 + hr; G_ = lambda *L: [(a * hz, b * hz) for a, b in L]
        lathe(on, rr, ((-6, 5), (4, 5.4)), EBONY, 0.); lathe(K((0, -68.4))[0], rr, ((-2.4, 11.), (0, 15.4), (2., 12.6)), GOLD, .16, gloss=.8); lathe(K((0, -72.4))[0], rr, ((-1.8, 7.6), (0, 10.6), (1.8, 8.6)), EBONY, .10)
        f.form(K((-13, -90), (-12, -98), (0, -101), (12, -98), (15, -88), (13.6, -78), (7, -71.6), (-2, -72), (-10, -78)), EBONY, 8, -.10); f.stroke(K((9, -96), (12.6, -88), (10, -78)), EBONY[4], .8)
        j = p['jaw']; fc = f.form(K((-12.6, -97), (-13, -87), (-11.4, -80 + j), (-7.4, -73.6 + 2.6 * j), (-4.6, -72.6 + 2.6 * j), (-.6, -75.4 + 2 * j), (4.6, -82), (6.6, -90), (5.4, -97), (-4, -99)), IVORY, 6, .13)
        f.form(K((-3.2, -99.4, 1), (7, -97.6, 1), (6.6, -84.4, 1), (-3., -84.8, 1)), EBONY, 3, -.08, cut=fc, line=IVORY[1])          # she is chequered to the bone
        f.stroke(K((-9, -90), (-14.6, -84.8), (-14, -83.4), (-10.6, -83.2)), IVORY[1], .6); f.form(K((-11.4, -90), (-14.6, -85), (-13.6, -83.6), (-10.6, -84), (-9.6, -88)), IVORY, 2, .24, line=IVORY[2]); f.flat(np.hypot(X - K((-12, -83.4))[0][0], Y - K((-12, -83.4))[0][1]) < .8, IVORY[1])
        for u, w, sl, dk in ((-9.6, 3.2, .34, IVORY[0]), (1.4, 4.6, -.30, EBONY[0])): q = K((u, -89))[0]; f.eye(q[0], q[1], w, 3.2, CHECKED, max(.05, 1.1 - p['lid']), sl + rr + .4 * p['brow'] * (1 if sl > 0 else -1), dk, look=(-1 + p['look'], 0), cut=fc)
        b = p['brow']; f.stroke(K((-13.4, -93), (-9.6, -94 + 1.4 * b), (-6.6, -92 + 2 * b)), EBONY[0], 1., fc); f.stroke(K((-2.6, -92 + 2 * b), (1.6, -95 + b), (6, -92.8)), IVORY[3], .9, fc)
        if j > .15: f.flat(ring(K((-10.4, -79.6), (-6, -80.6), (-1.6, -79.4), (-3.6, -76 + 2.6 * j), (-7.4, -75.8 + 2.6 * j))), BLOOD[0]); f.stroke(K((-10.4, -79.8), (-7, -81), (-5.4, -80.4), (-1.6, -79.4)), BLOOD[2], 1.); f.stroke(K((-8.6, -76.6 + 2.6 * j), (-5.6, -75.6 + 2.6 * j), (-3, -77 + 2.4 * j)), BLOOD[2], 1.)
        else: f.form(K((-10.8, -78.8), (-8, -80.8), (-6.4, -80), (-4.6, -80.6), (-.8, -79.8, 1), (-3.4, -77.2), (-7.4, -76.4)), BLOOD, 2, .06, line=IVORY[2]); f.stroke(K((-10.4, -78.8), (-6, -78.8), (-1.2, -79.6)), BLOOD[0], .5)
        # the crown is hers since before she had a head
        cx_, cy_, cr = p['crown']; C_ = about((0, -98), cr, (cx_, cy_)); V = lambda *L: K(*[C_(q) for q in L]); cq = V((0, -98))[0]; ca = rr + cr
        if p['cf']: z = p['cf']; ca = z[2]; W_ = frame((CX + z[0], GROUND + z[1]), ca, hz); V = lambda *L: W_(*[(q[0], q[1] + 98, *q[2:]) for q in L]); cq = V((0, -98))[0]
        for u in (-10, -3.4, 3.4, 10): f.form(V((u - 3, -106), (u * 1.12, -113.6, 1), (u + 3, -106)), EBONY, 2, -.26)
        f.orb(*V((0, -109))[0], 8., 6.6, BLOOD, -.04); z = V((0, -116.6))[0]; f.orb(z[0], z[1], 3.8, 3.8, GOLD, .10); f.flat(np.hypot(X - z[0] + 1.2, Y - z[1] + 1.4) < 1., GOLD[4]); lathe(cq, ca, G_((-10, 16.), (-7, 13.4), (-3, 11.2), (2, 12.)), EBONY, .06)
        for k in range(5): u = (-14.4, -7.6, 0, 7.6, 14.4)[k]; h = (0, 1.8, 2.4, 1.8, 0)[k]; f.form(V((u - 4, -103.6 + h), (u * 1.14, -113.4 + h, 1), (u + 4, -103.6 + h)), EBONY, 2, .02 - .05 * k); z = V((u * 1.16, -113.4 + h))[0]; f.orb(z[0], z[1], 1.9, 1.9, GOLD, .12)
        lathe(cq, ca, G_((-3, 11.4), (-1, 12.8), (1.4, 12.8), (3, 11.6)), GOLD, .16, gloss=.8); [f.orb(*V((u, -97.4 + 2.2 * math.cos(u / 8)))[0], 1.6, 1.6, BLOOD, .24) for u in (-8.4, 0, 8.4)]
        f.K = K
    if not p.get('noboard'): board()
    fr = p['rook'][3]; order = sorted(range(4), key=lambda k: p['pawns'][k][1])
    if p['king']:
        x, y, r = p['king']; z = (CX + x, GROUND + y); K = frame(z, r); lathe(z, r, ((-30, 5.4), (-27, 6), (-20, 3.4), (-10, 5), (-6, 8), (-5, 9), (1.2, 9.6)), IVORY, .28, gloss=.5); f.stroke(K((-7.4, -5), (0, -3), (7.4, -5)), GOLD[2], .7); f.stroke(K((0, -38), (0, -50)), GOLD[2], 1.4, ALL); f.stroke(K((-3.8, -46), (3.8, -46)), GOLD[2], 1.4, ALL); f.form(K((-5.6, -29), (-8.6, -39), (0, -42), (8.6, -39), (5.6, -29)), IVORY, 3, .14); f.stroke(K((-8, -38), (0, -40), (8, -38)), GOLD[2], .8); [(f.flat(np.hypot(X - q[0], Y - q[1]) < 1.9, EBONY[0]), f.flat(np.hypot(X - q[0] - .3, Y - q[1] - .5) < .9, IVORY[4])) for q in K((-3.2, -33.6), (2.2, -33.6))]; f.stroke(K((-1.8, -29.6), (0, -30.4), (1.6, -29.6)), EBONY[0], .7)
    def queen():
        cape(); w2, a2 = arm((12.6, -63), p['e2'], p['w2'], p['a2'], -.02); hand(w2, a2, p['g2'], .02)
        body(); w, a = arm((-12, -62.6), p['e'], p['w'], p['a'], .05); hand(w, a, 1, .04, p['hold']); head()
    behind = [k for k in order if p['pawns'][k][1] < -4]; [pawn(k) for k in behind]
    if not fr: rook()
    if not p['off']: queen()
    if fr: rook()
    [pawn(k) for k in order if k not in behind]
    if p['off']: queen()
    if p['lost']: x, y, r = p['lost']; piece(frame((CX + x, min(GROUND - 5, GROUND + y)), r), .92)
    for x, y, r, k in p['tiles']: Z = frame((CX + x, min(GROUND - 1.4, GROUND + y)), r if y < -2 else 0.); h = 1.4 if y >= -2 else 2.4 + 1.6 * abs(math.cos(r * 1.7 + k)); f.slab(Z((-4.6, -h), (4.6, -h), (4.6, h), (-4.6, h)), IVORY if k % 2 else EBONY, .74 if k % 2 else .46)
    f.p = p; f.o = o; f.Q = Q; return f
HOME = BASE['pawns']
def troop(*d): return tuple(tuple(a + b for a, b in zip(h, q)) for h, q in zip(HOME, d))
def all4(x=0., y=0., h=0., r=0., fr=0., k=0.): return troop(*[(x + 3 * k * math.sin(j * 2.3), y, max(0., h * (1 + .5 * k * math.sin(j * 2.9))), r + .3 * k * math.sin(j * 1.7), fr) for j in range(4)])
def star(a, b, k, far=8): return tuple((i, j, k * (1 - .09 * max(abs(i - a), abs(j - b)))) for i in range(8) for j in range(8) if (i, j) != (a, b) and max(abs(i - a), abs(j - b)) <= far and (i == a or j == b or abs(i - a) == abs(j - b)))
def line(n, k): return tuple((3 - j, 4 + j, k * (1 - .10 * (n - 1 - j))) for j in range(n))
MIND = ((5, 5), (7, 3), (7, 6), (6, 5), (6, 3), (7, 4), (5, 6), (6, 6))          # what she is thinking: always a legal move
def idle(i):
    t, b, l, l2, l3 = sway(i); a = MIND[i // 3]; c = MIND[i // 3 - 1]; k = i % 3; hop = lambda j: max(0., math.sin(tau * (2 * t - .11 * j))) ** 2 * (t < .56 + .055 * j)
    return figure(t=t, q=(8, 0, .014 * l), head=(-.5 * l2, 0, .035 * l2 - .02), look=.5 * l3, e=(-29, -52 - .6 * l), w=(-45 - .5 * l2, -60 - 1.6 * l2), a=-2.5 + .10 * l2, cape=(.06 * l2, .13 * l3), chain=1.2 * l3, squares=((*a, (.62, .85, .75)[k]), (*c, (.42, .22, 0)[k])), rl=.72 + .12 * math.sin(tau * 2 * t), lid={19: .7, 20: 1.05, 21: .7}.get(i, .35 + .08 * l3), pawns=troop(*[(0, 0, 3.4 * hop(j), .05 * math.sin(tau * (t - .1 * j)), .25 * hop(j)) for j in range(4)]))
AT = steps(BASE, None, dict(q=(15, 0, .06), head=(0, 0, .05), lid=.2, brow=.6, e=(-25, -50), w=(-34, -66), a=-2.2, cape=(.05, -.2), squares=line(2, .7), pawns=all4(fr=.4), chain=-1), dict(q=(24, 0, .14), head=(0, 0, .08), lid=.25, brow=1., e=(-20, -52), w=(-19, -72), a=-1.7, cape=(.1, -.5), squares=line(3, .85), pawns=all4(2, 0, 0, .10, .9), chain=-2, rl=.9, ro=.2), dict(q=(30, 0, .21), lid=.4, brow=1.3, e=(-17, -53), w=(-11, -75), a=-1.5, cape=(.15, -.7), squares=line(4, 1.), pawns=all4(3, 0, 0, .16, 1.), chain=-3, ro=.3),
    dict(q=(-52, 12, -.34), head=(0, 0, .12), lid=0., brow=1.4, jaw=.4, e=(-27, -66), w=(-43, -74), a=-2.8, cape=(.6, 1.2), squares=line(4, 1.), pawns=all4(4, 0, 15, .5, 1.2, 1.), chain=5, ro=.7, rl=1.), dict(off=(-112, 0), q=(8, 0, -.46), head=(-1, 0, .20), jaw=.9, e=(-30, -60), w=(-49, -58), a=-3.1, cape=(.8, 1.5), pawns=all4(2, 0, 9, -.3, 1., .9), chain=6, ro=1.), dict(off=(-112, 0), q=(8, 0, -.40), head=(-1, 0, .16), jaw=.6, cape=(.5, .8), squares=line(4, .7), pawns=all4(1, 0, 2, .1, .6, .4), chain=2),
    dict(off=None, q=(-58, 16, .10), head=(0, 0, 0), jaw=0., lid=.2, brow=.4, e=(-28, -56), w=(-42, -66), a=-2.6, cape=(.4, -1.), squares=line(4, .4), pawns=all4(0, 0, 0, 0, .7), chain=-3, ro=.3, rl=.8), dict(q=(-8, 5, .08), lid=.3, brow=.1, e=(-29, -53), w=(-44, -62), a=-2.5, cape=(.2, -.7), squares=line(3, .2), pawns=all4(fr=.3), chain=-2, ro=0.), dict(q=(7, 0, -.03), cape=(.05, .4), squares=(), pawns=HOME, chain=1.5, lid=.35, brow=0., rl=.7))
def shards(i, n, x, y, w, vy, g=6.): return tuple((x + w * math.sin(k * 2.4 + 1) * (.35 + .32 * i), y + (vy - 6 * (k % 3)) * i + g * i * i / 2 - 5 * (k % 4), k * 1.3 + i * 1.1, k) for k in range(n))
def slashes(f, L, k, w=2.):
    for a, b in L: f.glow(tube([a, ((a[0] + b[0]) / 2, (a[1] + b[1]) / 2 - 1), b], (.3, w * .7, w), 30)[0] * k * (~f.solid), CHECKED)
def attack(i):
    if i == 0: return idle(0)
    f = figure(**{**AT[i], 't': i / 10, 'tiles': shards(i - 5, 7, -150, -8, 40, -17) if 5 <= i <= 8 else ()})
    if i == 4: slashes(f, [((CX + 66 - 9 * k, GROUND - 44 - 26 * k), (CX - 14 - 8 * k, GROUND - 52 - 26 * k)) for k in range(5)], .95)
    if i == 5: f.glow(blast(CX - 146, GROUND - 12, 30, 1.2, 4, .8) * (~f.solid), CHECKED); slashes(f, [((CX - 30 - 8 * k, GROUND - 58 - 22 * k), (CX - 84 - 10 * k, GROUND - 44 - 22 * k)) for k in range(4)], .8, 1.7); slashes(f, [((CX - 178, GROUND - 100), (CX - 134, GROUND - 6))], 1.05, 2.6)
    if i in (5, 6): dust(f, CX - 128, GROUND - 1, 8, 34 + 10 * (i - 5), 1.1 - .4 * (i - 5), 3, STONE[1:], .4)
    return f
CT = steps(BASE, None, dict(q=(10, 0, .05), head=(1, 1, .16), lid=.5, look=1.2, rook=(54, -2, -.05, 0), rl=.9, a2=.2, w2=(44, -76), e2=(30, -62), g2=1., squares=((5, 1, .6), (4, 3, .6)), cape=(0, -.2)), dict(q=(16, 3, .08), rook=(36, 5, -.10, 1), rl=1., squares=((5, 1, .8), (5, 2, .7), (4, 3, .8), (5, 3, .6)), pawns=all4(-3, 0, 2, -.05, .5), cape=(.1, -.6), w2=(40, -82)), dict(q=(28, 4, .04), rook=(8, 8, -.08, 1), head=(0, 0, .06), pawns=all4(-5, 0, 5, -.1, .4, .6), squares=((4, 3, 1.), (4, 4, .8), (5, 3, .8), (5, 4, .9)), cape=(.2, -.9), e=(-24, -58), w=(-32, -74), a=-2.), dict(q=(36, 0, -.02), rook=(-8, 8, .03, 1), rl=1.15, ro=.4, head=(0, 0, 0), lid=.3, look=0, pawns=all4(-5, 0, 0, 0, 0), cape=(.05, .5), squares=star(3, 4, .8, 1), e=(-24, -60), w=(-38, -72), a=-2.4, w2=(46, -66), a2=.6, g2=0.),
    dict(ro=1., rl=1.3, squares=star(3, 4, 1.05, 2), pawns=all4(-5, 0, 3, 0, 0), jaw=.2, cape=(.1, .1), head=(0, 1, .02)), dict(squares=star(3, 4, 1.1, 3), pawns=all4(-5), cape=(.08, 0)), dict(squares=star(3, 4, 1., 3), pawns=all4(-5, 0, 3, 0, 0), jaw=0., cape=(.04, -.1)), dict(ro=.5, rl=1., squares=star(3, 4, .7, 2), pawns=all4(-4), lid=.5), dict(q=(26, 4, -.05), rook=(16, 7, .09, 1), ro=.1, squares=((4, 4, .8), (5, 3, .7), (4, 3, .6)), pawns=all4(-2, 0, 2), cape=(.2, .7)), dict(q=(12, 2, -.04), rook=(46, 1, .07, 1), ro=0., rl=.8, squares=((5, 2, .4), (4, 3, .3)), pawns=HOME, cape=(.1, .6), e=(-28, -53), w=(-43, -62), a=-2.5, w2=(43, -70), a2=.5, lid=.4), None)
def cast(i):
    if i in (0, 11): return idle(0)
    f = figure(**{**CT[i], 't': i / 12})
    if 4 <= i <= 8:                                                 # a wall that is not there, until you hit it
        k = {4: .5, 5: .9, 6: 1., 7: .85, 8: .45}[i]; g = ~f.solid
        for u in range(-3, 4):
            x = CX - 10 + u * 21; h = 112 * k - 7 * abs(u); y1 = GROUND - 36; m = (np.abs(X - x) < 9) & (Y < y1) & (Y > y1 - h) & ~((np.abs(X - x) < 3.2) & (Y < y1 + 8 - h)); q = grow(~m) & m; f.glow(np.where(q & g, .80 * k, np.where(m & g & ((Y + 11 * (u % 2)) % 22 < 1.2), .5 * k, np.where(m & g & (k > .6), .13, 0))), CHECKED)
    return f
HV = steps(BASE, None, dict(q=(8, 0, .04), head=(0, 0, .06), lid=.1, brow=.7, e=(-28, -56), w=(-42, -70), a=-2.2, squares=star(4, 3, .6, 1), pawns=all4(fr=.5), rl=.9), dict(lid=.45, brow=1., head=(0, 0, .02), squares=star(4, 3, .85, 3), king=(-144, -46, .15), hold=0, e=(-26, -58), w=(-37, -78), a=-1.8, pawns=all4(2, 0, 0, .08, .9), e2=(28, -64), w2=(40, -82), a2=-1.1, g2=1., cape=(.2, .2), ro=.2), dict(q=(8, 4, 0.), lid=.1, jaw=.4, head=(0, 0, .10), squares=star(4, 3, 1.05), king=(-144, 0, -.10), e=(-27, -68), w=(-36, -92), a=-1.6, e2=(27, -70), w2=(37, -94), a2=-1.5, cape=(.6, 0.), pawns=all4(3, 0, 0, .14, 1.1), ro=.5, rl=1.1), dict(q=(8, 22, .02), jaw=.7, king=(-144, 0, .06), cape=(.8, -.3), squares=star(4, 3, 1.1), chain=-2), dict(q=(2, 40, .08), head=(0, 0, .12), cape=(.5, -.8), king=(-144, 0, -.05), pawns=all4(3, 0, 3, .14, 1.2, .5), ro=.8),
    dict(off=(-62, -80), q=(8, 0, -.16), head=(0, 0, .06), lid=0., brow=1.4, jaw=.5, cape=(.8, 1.1), king=(-144, 0, .10), squares=star(4, 3, .8), chain=4), dict(off=(-136, -74), q=(8, 0, .02), head=(-1, 1, -.10), lid=.3, brow=1.6, jaw=.2, cape=(1.1, .2), king=(-146, 0, -.16), chain=0, e=(-29, -66), w=(-42, -84), w2=(42, -84), a2=-1.2), dict(off=(-138, 0), sq=.80, head=(-1, 3, -.05), jaw=1., lid=0., e=(-31, -56), w=(-50, -50), a=-3.0, e2=(31, -56), w2=(50, -50), a2=0., cape=(1.3, .1), king=(-196, -18, -1.0), pawns=all4(2, 0, 17, .3, 1.3, 1.), bd=(2, 0, .035), rook=(58, -4, .10, 0), ro=1., rl=1.3, squares=star(4, 3, .9), chain=5, crown=(0, -4, .06)),
    dict(sq=.88, jaw=.7, king=(-206, -9, -1.5), pawns=all4(1, 0, 6, -.2, 1., 1.), bd=(0, 0, 0.), rook=(58, -4, -.05, 0), crown=(0, 0, 0), cape=(.8, .1), squares=star(4, 3, .6)), dict(sq=.94, jaw=.3, lid=.3, king=(-208, -9, -1.57), pawns=all4(0, 0, 0, 0, .8), rook=(58, -4, 0, 0), cape=(.4, .1), e=(-30, -52), w=(-46, -58), a=-2.6, e2=(31, -58), w2=(42, -68), a2=.4, squares=star(4, 3, .35)), dict(off=(-100, -46), sq=.95, q=(8, 0, .12), jaw=0., lid=.4, brow=.5, cape=(.7, -1.), king=(-209, -9, -1.57), squares=(), ro=.4, rl=.9, chain=-4), dict(off=None, q=(-30, 26, .10), sq=.94, cape=(.5, -.9), king=None, brow=.1, pawns=all4(1, 0, 0, .06, .6), ro=.2, g2=0.), dict(q=(4, 5, .03), cape=(.4, -.3), w2=(42, -71), a2=.5, chain=2, ro=0., rl=.75, pawns=all4(fr=.3), hold=1, a=-2.5, w=(-45, -61)), dict(q=(8, 0, -.02), sq=.90, cape=(.05, .4), chain=1, pawns=HOME, lid=.4, brow=0.))
def heavy(i):
    if i == 0: return idle(0)
    f = figure(**{**HV[i], 't': i / 15, 'tiles': shards(i - 8, 14, -138, -8, 74, -19, 7.) if 8 <= i <= 11 else ()})
    if i == 7:                                                      # the shadow over his square
        f.glow(np.where((np.hypot((X - CX + 138) / 34, (Y - GROUND + 1) / 6) < 1) & (Y < GROUND), .5, 0) * (~f.solid), CHECKED); slashes(f, [((CX - 160 + 22 * k, GROUND - 60), (CX - 160 + 22 * k, GROUND - 34)) for k in range(3)], .7, 1.4)
    if i in (8, 9):
        k = i - 8; f.smoke([(CX - 138 + sd * (40 + 12 * j + 12 * k), GROUND - 3 - 9 * abs(math.sin(j * 1.9 + 1)) * (1 + .4 * k), (12 - 1.9 * j) * (1.1, .8)[k], 1.1) for sd in (-1, 1) for j in range(5)], STONE[1:], seed=5)
        for j in range(13): a = math.pi * (1.03 + .94 * j / 12); r0, r1 = 40 + 14 * k, (78 + 17 * (j % 3)) * (1 + .16 * k); c, s = math.cos(a), math.sin(a) * .8; f.glow(tube([(CX - 138 + c * r0, GROUND - 6 + s * r0), (CX - 138 + c * (r0 + r1) / 2, GROUND - 6 + s * (r0 + r1) / 2), (CX - 138 + c * r1, GROUND - 6 + s * r1)], (.4, 2.8 - 1.2 * k, .3), 24)[0] * (1.05 - .45 * k) * (~f.solid), CHECKED)
        f.glow(np.where(np.hypot((X - CX + 138) / (70 + 16 * k), (Y - GROUND) / 9) < 1, 1. - .4 * k, 0) * (~f.solid), CHECKED)
    return f
HT = steps(BASE, dict(q=(14, 0, .20), head=(0, 0, .14), jaw=.9, lid=.0, brow=-1., look=1., e=(-31, -60), w=(-44, -76), a=-2., hold=0, lost=(-52, -108, -.5), e2=(30, -62), w2=(41, -80), a2=-.8, g2=1., cape=(.4, .9), chain=-5, crown=(1, -4, .12), pawns=all4(0, 0, 7, .15, 1.2, .8), ro=.6, rl=.4), dict(q=(18, 0, .33), head=(1, 0, .20), jaw=1.1, cape=(.6, 1.2), crown=(2, -7, .22), lost=(-62, -118, -1.4), w=(-42, -84), chain=-7, pawns=all4(0, 0, 11, .3, 1.3, 1.), rook=(61, -4, .08, 0)), dict(q=(12, 0, -.13), head=(0, 0, -.06), jaw=.5, brow=.8, cape=(.3, -.9), crown=(0, -1, -.05), lost=(-74, -88, -2.4), e=(-29, -54), w=(-46, -62), a=-2.5, e2=(31, -58), w2=(42, -70), a2=.4, g2=0., chain=5, pawns=all4(0, 0, 3, 0, .9, .5), rook=(58, -4, -.03, 0), ro=.2, rl=.7), dict(q=(10, 0, .08), head=(0, 0, .02), jaw=.1, lid=.2, brow=1.2, cape=(.15, .5), crown=(0, 0, 0), lost=(-84, -30, -3.6), chain=-3, pawns=all4(fr=.6), rook=(58, -4, 0, 0), ro=0., look=0), dict(q=(9, 0, -.035), lid=.4, brow=.8, cape=(.05, -.25), lost=None, hold=1, chain=1.4, pawns=all4(fr=.3)), None)
def hurt(i): return idle(0) if i == 6 else figure(**{**HT[i], 't': i / 12, 'tiles': shards(i, 5, -58, -92, 24, -8) if i < 5 else ()})
JOY = lambda h, k=1.: troop(*[(-4 + 1.5 * j, 0, h * (1 + .4 * math.sin(j * 2.2 + h)), .16 * k * math.sin(j * 2.6 + h), 0.) for j in range(4)])
#  a piece that falls does not break: it is laid on its side, and that is worse
DT = steps(BASE, dict(HT[0]), dict(HT[1]), dict(q=(10, 0, -.24), head=(0, 0, -.10), jaw=.7, lid=0., cape=(.4, -.9), crown=(0, -2, -.08), lost=(-78, -70, -2.6), e=(-30, -58), w=(-46, -70), a=-2.2, chain=6, pawns=all4(-3, 0, 3, -.1, 1.2, .5), rook=(60, -4, 0, 0), ro=.3, rl=.9), dict(q=(12, 0, .26), head=(0, 0, .16), cape=(.4, .8), crown=(1, -2, .12), lost=(-88, -8, -3.6), chain=-6, pawns=all4(0, 0, 0, .1, 1.3)), dict(q=(10, 0, -.36), head=(0, 0, -.12), jaw=1., cape=(.4, -.8), crown=(-1, -2, -.10), lost=None, chain=6, e=(-32, -66), w=(-46, -84), a=-1.8, e2=(30, -66), w2=(43, -84), a2=-1., g2=1., pawns=all4(5, 0, 6, .2, 1.3, .8)), dict(q=(6, 0, -.86), cape=(.8, .4), crown=(-4, -7, -.2), rl=.6, pawns=troop((-5, 0, 24, -.5, 1.3), (-4, 0, 28, -.3, 1.3), (62, 6, 14, .4, 1.3), (54, 4, 9, .3, 1.3))),
    dict(q=(2, 0, -1.50), sq=.92, head=(0, 0, -.06), lid=.3, jaw=.7, cape=(.3, -.4), cf=(-134, -40, -1.1), e=(-31, -54), w=(-42, -42), a=-1.4, e2=(31, -62), w2=(46, -74), rook=(63, -4, .06, 0), rl=.4, pawns=troop((86, 9, 0, .1, .8), (76, 8, 10, .2, 1.), (62, 6, 0, 0, .8), (54, 4, 4, 0, .8)), chain=0), dict(q=(2, 4, -1.44), lid=.6, jaw=.4, cape=(.1, -1.3), e2=(28, -56), w2=(34, -40), a2=.6, cf=(-150, -16, -2.2), rook=(60, -4, -.03, 0), rl=.25, pawns=troop((86, 9, 5, -.1, .3), (76, 8, 0, .1, .3), (62, 6, 5, 0, .3), (54, 4, 0, 0, .3))), dict(q=(2, 0, -1.52), lid=.85, jaw=.2, cape=(0., -1.7), e2=(22, -48), w2=(21, -31), a2=.9, g2=0., cf=(-162, -10, -3.4), rook=(60, -4, 0, 0), rl=.12, ro=0., pawns=troop((86, 9, 0, .16, 0), (76, 8, 9, -.16, 0), (62, 6, 0, .16, 0), (54, 4, 9, -.16, 0))), dict(lid=1.05, jaw=.1, cf=(-168, -10, -4.2), rl=.05, pawns=troop((86, 9, 9, -.16, 0), (76, 8, 0, .16, 0), (62, 6, 9, -.16, 0), (54, 4, 0, .16, 0))), dict(rl=0., pawns=troop((86, 9, 0, .16, 0), (76, 8, 8, -.16, 0), (62, 6, 0, .16, 0), (54, 4, 8, -.16, 0))))
def death(i):
    f = figure(**{**DT[min(i, len(DT) - 1)], 't': min(i, 11) / 12, 'tiles': shards(i, 5, -58, -92, 24, -8) if i < 4 else ()})
    if i in (6, 7): dust(f, CX - 60, GROUND - 34, 9, 46, (1., .6)[i - 6], 4, STONE[1:], .5)
    f.gone = {11: .10, 12: .27, 13: .47, 14: .68, 15: .90, 16: 9}.get(i, 0); return f
CLIPS = dict(idle=(idle, 24), attack=(attack, 10), heavy=(heavy, 15), cast=(cast, 12), hurt=(hurt, 7), death=(death, 17)); STRIKES = dict(attack=[5], heavy=[8]); VOICE, HEAVY_VOICE, LIGHT, BITS = 'obelisk', 'obelisk_heavy', CHECKED, EBONY
