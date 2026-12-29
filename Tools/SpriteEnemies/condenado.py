"""Condenado Reincidente: fourth time down here. He keeps the axe, the rope and the arrow, because by now they are his. The ball has become an armchair."""
import kit; CANVAS = (296, 180, 178, 162); kit.canvas(*CANVAS)
from kit import *
FLESH = ramp('1c2830', '3e5a58', '6e9482', 'a4c4a0', 'dcecc8'); CLOTH = ramp('4a4660', '8c88a0', 'c8c4cc', 'f4f0e8'); BAND = ramp('0c0c18', '1e2036', '363a58'); BALL = ramp('0a0c18', '1e2438', '3a4660', '64748e', '9cb0c0'); IRON = ramp('14161e', '464a5a', '868c9c', 'd4d8dc'); WOOD = ramp('2a1418', '6a3a28', 'a86c3c', 'd8a468'); ROPE = ramp('3a2420', '86623c', 'c49c5c', 'eccf90'); RED = ramp('3a0a1c', '8a1c2c', 'cc4438', 'f08c60'); HAIR = ramp('1a1626', '403854', '6c6284'); EYE = ramp('4a3a08', 'b89a20', 'f4e070', 'fffce0'); HELL = ramp('4a0a1a', 'b8281c', 'f8702a', 'ffc050', 'fff0b0')
PALETTE = FLESH + CLOTH + BAND + BALL + IRON + WOOD + ROPE + RED + HAIR
#  ball: where it is and how far it has rolled; hip: where he sits (or stands); lean; ch: his chest; head: from the neck, turned; k1, f1: near knee and foot; k2, f2: far ones; e1, w1: near elbow and wrist; e2, w2: far ones; g1, g2: what each hand does (0 open, 1 fist, 2 cheek); chain: how much it sags; hold: the chain goes through his hands; bh: his near arm is behind his head; five: the mark of this time; lift, lift2: how his feet are turned; tag: how the label on his toe hangs; halo: the one they give him at the door
BASE = dict(ball=(9., -18., 0.), hip=(5., -38.), ch=(1., -60.), head=(-3., -76., 0.), jaw=0., eyes=.55, brow=0., k1=(-20., -40.), f1=(-34., -20.), k2=(-13., -33.), f2=(-11., -9.), e1=(-15., -46.), w1=(-8., -58.), e2=(23., -48.), w2=(24., -34.), g1=2, g2=0, sag=1., tag=0., rope=0., halo=0., smile=0., t=0., hold=0, bh=0, five=0., lift=.32, lift2=0.)
def figure(**kw):
    p = dict(BASE); p.update(kw); f = Fig(); F = lambda *L: [(CX + q[0], min(GROUND + .5, GROUND + q[1])) + tuple(q[2:]) for q in L]; bx, by, br = p['ball']; R = 18.
    def ball():
        c = F((bx, by))[0]; m, nx, ny = f.orb(c[0], c[1], R, R, BALL, -.02, tex=.10); d = np.hypot(X - c[0] + 7, Y - c[1] + 8); f.ink(m & (d < 5), BALL, .95 - d * .05, .8)
        Z = lambda u, v: (c[0] + (u * math.cos(br) - v * math.sin(br)), c[1] + (u * math.sin(br) + v * math.cos(br)))
        for x in (-3.4, .4, 4.2, 8): f.stroke([Z(x + 1, -5), Z(x + 1.4, 5)], BALL[0], .7, m, 16); f.stroke([Z(x, -5), Z(x + .4, 5)], BALL[4], .7, m, 16)     # the times he has been here: he keeps count on it
        z = p['five']; z > .05 and f.glow(tube([Z(-6.4, 4), Z(-6.4 + 18 * z, 4 - 8.6 * z)], (1.1, 1.1), 24)[0] * .9, HELL); f.stroke([Z(9, 4), Z(12, 8), Z(11, 12)], BALL[0], .6, m, 14); f.stroke([Z(-12, 9), Z(-8, 12)], BALL[0], .6, m, 10)
        q = Z(-15.6, 6.6); f.orb(q[0], q[1], 3.2, 3.2, IRON, .05); f.flat(np.hypot(X - q[0], Y - q[1]) < 1.3, BALL[0]); return q
    def chain(a, b):                                                # links, one on edge and one flat
        L = math.hypot(b[0] - a[0], b[1] - a[1]); mid = ((a[0] + b[0]) / 2, min(GROUND - 1.5, (a[1] + b[1]) / 2 + 12 * p['sag'])); C = [a, mid, b]; n = max(4, int((L + 6 * abs(p['sag'])) / 4.2))
        for k in range(n):
            q = curve(C, (k + .5) / n); q1 = curve(C, min(1, (k + .9) / n)); an = math.atan2(q1[1] - q[1], q1[0] - q[0]); q = (q[0], min(GROUND - 1.6, q[1]))
            f.orb(q[0], q[1], 2.7, 1.9 if k % 2 else 1.1, IRON, .10, rot=an)
            if k % 2: f.flat(np.hypot(X - q[0], Y - q[1]) < .8, BALL[0])
    def stripes(m, q, a, b, n):                                     # the bands of the suit, that go round him
        g = m & (q > a) & (q < b) & ((q * n % 1) < .5); f.ink(g, BAND, relief(m, 5) * .9 - .05, .5)
    def leg(k, ft, lo, iron, toe):
        h, k, a = F((p['hip'][0], p['hip'][1] + 2))[0], F(k)[0], F(ft)[0]; m, q, d = f.limb([h, ((h[0] + k[0]) / 2, (h[1] + k[1]) / 2 - 2), k, ((k[0] + a[0]) / 2 + 1, (k[1] + a[1]) / 2), a], (7.4, 6.6, 5.4, 5., 4.6), CLOTH, lo, n=60); stripes(m, q, 0, .9, 6.5)
        s = math.atan2(a[1] - k[1], a[0] - k[0]); u = (math.cos(s), math.sin(s)); b = (a[0] + u[0] * 5, a[1] + u[1] * 5); f.limb([a, b], (2.7, 2.6), FLESH, lo, n=10)
        for j in range(4): z = ((j - 1.5) * 2.3); f.form([(a[0] - u[1] * z - 1.3, a[1] + u[0] * z), (a[0] - u[1] * z * 1.1 + u[0] * (3 + j % 2 * 2), a[1] + u[0] * z * 1.1 + u[1] * (3 + j % 2 * 2)), (a[0] - u[1] * z + 1.3, a[1] + u[0] * z)], CLOTH, 2, lo)          # frayed
        t = toe; T = lambda *L: [(b[0] + x * math.cos(t) - y * math.sin(t), min(GROUND + .5, b[1] + x * math.sin(t) + y * math.cos(t))) for x, y in L]; f.form(T((3, -3), (3.4, 2), (1, 4), (-9, 4), (-12.4, 2), (-11, -.6), (-4, -2.4)), FLESH, 3, lo + .08)
        for x in (-10.6, -8.2, -6): f.stroke(T((x, 1), (x + .4, 3.4)), FLESH[1], .5)
        if iron: f.limb([(b[0] - u[1] * 3.6 - u[0] * 1.6, b[1] + u[0] * 3.6 - u[1] * 1.6), (b[0] + u[1] * 3.6 - u[0] * 1.6, b[1] - u[0] * 3.6 - u[1] * 1.6)], (2.4, 2.4), IRON, .05, n=10)
        return T((-11.4, 1))[0], (b[0] - u[0] * 2 + 1.5, b[1] - u[1] * 2 + 2)
    def arm(s, e, w, g, lo, side):
        s, e, w = F(s)[0], F(e)[0], F(w)[0]; m, q, d = f.limb([s, e, ((e[0] + w[0]) / 2, (e[1] + w[1]) / 2), w], (5.4, 4., 3.4, 2.5), FLESH, lo, n=50); z = m & (q < .40); f.ink(z, CLOTH, relief(m, 5) + lo, .5); stripes(z, q, 0, .40, 8.); f.flat(m & (np.abs(q - .41) < .015), CLOTH[0])
        an = math.atan2(w[1] - e[1], w[0] - e[0]); H = lambda *L: [(w[0] + x * math.cos(an) - y * math.sin(an), min(GROUND + .5, w[1] + x * math.sin(an) + y * math.cos(an))) for x, y in L]
        f.limb(H((-3.4, -2.6), (-3.4, 2.6)), (1.8, 1.8), IRON, lo + .05, n=8)                   # a bracelet of the last visit
        if g == 1:
            f.orb(*H((3, 0))[0], 4., 3.8, FLESH, lo + .08)
            for k in range(3): f.stroke(H((3.4, -2.2 + 2.2 * k), (6.4, -2 + 2.2 * k)), FLESH[1], .5)
        elif g == 2: f.form(H((-1, -3), (4, -4), (7, -2), (7, 2), (4, 4), (-1, 3)), FLESH, 3, lo + .06); [f.stroke(H((3, -2 + 2 * k), (7, -1.6 + 1.8 * k)), FLESH[1], .5) for k in range(3)]
        else:
            f.orb(*H((2.4, 0))[0], 3.6, 3.4, FLESH, lo + .06)
            for k in range(4): u = -.62 + .4 * k; f.limb(H((3, -1.8 + 1.2 * k), (6.6, -3 + 2 * k), (9.6 - abs(k - 1.4), -4.4 * (1 - k * .62) - (0 if k else 1))), (1.7, 1.4, .9), FLESH, lo + .14, n=14, line=FLESH[1])
        return w
    hp, ch = p['hip'], p['ch']; sh1, sh2 = (ch[0] - 4, ch[1] + 4), (ch[0] + 9, ch[1] + 4)
    ring_at = ball()
    toe2, an2 = leg(p['k2'], p['f2'], -.10, 0, p['lift2'])
    arm(sh2, p['e2'], p['w2'], p['g2'], -.08, 1)
    # the suit: a sack of black and white, thin man inside
    hx_, hy_ = hp; cx, cy = ch; m = f.form(F((cx - 9, cy - 1), (cx - 11, cy + 8), ((cx + hx_) / 2 - 11, (cy + hy_) / 2 + 2), (hx_ - 9, hy_ + 2), (hx_ - 5, hy_ + 8), (hx_ + 7, hy_ + 8), (hx_ + 11, hy_ + 1), ((cx + hx_) / 2 + 12, (cy + hy_) / 2), (cx + 12, cy + 6), (cx + 11, cy - 1), (cx + 3, cy - 4)), CLOTH, 8, .06)
    ax = F((cx, cy))[0]; bx_ = F((hx_, hy_ + 6))[0]; L2 = (bx_[0] - ax[0]) ** 2 + (bx_[1] - ax[1]) ** 2 or 1; u = ((X - ax[0]) * (bx_[0] - ax[0]) + (Y - ax[1]) * (bx_[1] - ax[1])) / L2; v = ((X - ax[0]) * (bx_[1] - ax[1]) - (Y - ax[1]) * (bx_[0] - ax[0])) / L2; g = m & (((u * 3.6 + .9 * v * v * 3 + .30) % 1) < .48); f.ink(g, BAND, relief(m, 8) * .95 - .04, .5)
    q = F(((cx + hx_) / 2 - 2, (cy + hy_) / 2))[0]; f.slab([(q[0] - 5.4, q[1] - 3.4), (q[0] + 5.4, q[1] - 3.4), (q[0] + 5.4, q[1] + 3.4), (q[0] - 5.4, q[1] + 3.4)], CLOTH, .9, .1, .1, line=BAND[0])
    for k in range(3): f.stroke([(q[0] - 3.4 + 2.2 * k, q[1] - 1.8), (q[0] - 3.4 + 2.2 * k, q[1] + 1.8)], BAND[0], .5)
    f.flat((np.abs(X - q[0] - 3.4) < .7) & (np.abs(Y - q[1]) < 1.9), RED[2])
    # the arrow: third time
    s = F((cx + 7, cy + 5))[0]; f.stroke([s, (s[0] + 13, s[1] - 8)], WOOD[2], .9, np.ones((kit.H, kit.W), bool), 20); f.stroke([(s[0], s[1] + 1), (s[0] + 13, s[1] - 7)], WOOD[1], .5, np.ones((kit.H, kit.W), bool), 20)
    for k in (-1, 1): f.slab([(s[0] + 9, s[1] - 5.6), (s[0] + 15, s[1] - 9.4), (s[0] + 17 + k, s[1] - 9 + 4 * k), (s[0] + 11 + k, s[1] - 5.6 + 4 * k)], RED, .62 - .14 * k)
    toe1, an1 = leg(p['k1'], p['f1'], .05, 1, p['lift'])
    if not p['hold']: chain(an1, ring_at)
    else: q = F(p['w1'])[0]; chain(an1, (q[0], q[1] + 3)); chain((q[0], q[1] + 1), ring_at)
    # the label they tie to your toe, first time and always
    q = toe1; tg = p['tag']; b = (q[0] - 1 + 3 * tg, q[1] + 6); f.stroke([(q[0] + 1, q[1]), b], ROPE[2], .5, np.ones((kit.H, kit.W), bool), 14); f.slab([(b[0] - 3.4, b[1]), (b[0] + 3.4, b[1] + .6), (b[0] + 3.4 + 2 * tg, b[1] + 8), (b[0] - 3.4 + 2 * tg, b[1] + 7.6)], ROPE, .9, .1, .2); f.stroke([(b[0] - 1.8 + tg, b[1] + 3.4), (b[0] + 1.8 + tg, b[1] + 3.6)], RED[1], .5); f.stroke([(b[0] - 1.8 + tg, b[1] + 5.6), (b[0] + 1 + tg, b[1] + 5.8)], RED[1], .5)
    # neck, and the rope: second time
    hd = about((0, 0), p['head'][2], p['head'][:2]); K = lambda *L: F(*[hd(q) for q in L]); j = p['jaw']; n0 = hd((2, 9)); f.limb(F((cx + 1, cy + 1), ((cx + 1 + n0[0]) / 2 - 1, (cy + 1 + n0[1]) / 2), n0), (4.6, 4., 4.4), FLESH, -.12, n=20)
    def noose():
        a, b, c = F((cx - 8, cy - 1), (cx + 1, cy + 3.4), (cx + 9, cy - 3)); f.limb([a, b, c], (2.3, 2.5, 2.3), ROPE, .06, lambda q, d: .35 * np.sin(q * 60), n=40); z = p['rope']; k = F((cx - 5, cy + 2))[0]; f.limb([k, (k[0] - 2 + 2 * z, k[1] + 8), (k[0] - 3 + 5 * z, k[1] + 17)], (2.6, 2.1, 1.9), ROPE, .02, lambda q, d: .35 * np.sin(q * 34), n=40); e = (k[0] - 3 + 5 * z, k[1] + 17)
        for i in (-1, 0, 1): f.stroke([e, (e[0] + 2 * i + z, e[1] + 3.6)], ROPE[3], .5, np.ones((kit.H, kit.W), bool), 8)
        for i in range(3): f.stroke([(k[0] - 2.8, k[1] + 1.4 + 1.9 * i), (k[0] + 2.4, k[1] + .8 + 1.9 * i)], ROPE[0], .45)
    noose()
    if p['bh']: arm(sh1, p['e1'], p['w1'], p['g1'], .08, 0)
    # the head: long, tired, and with the first time still stuck in it
    f.form(K((11, 1), (15, -2), (16, 3), (12, 6)), FLESH, 2, -.04)
    if j > .8: f.form(K((-9, 7), (-9, 12 + j), (-3, 14 + j), (5, 12 + j * .8), (8, 6)), FLESH, 4, -.04); f.flat(ring(K((-8, 6), (-7.6, 10 + j), (-2, 11.4 + j), (4, 9 + j * .8), (5, 5))), RED[0]); f.form(K((-5, 10 + j), (-1, 8.6 + j * .8), (3, 9 + j * .8), (0, 11 + j)), RED, 2, .1, line=RED[1])
    h = f.form(K((-10, 4), (-11.4, -4), (-9, -12), (-1, -15.4), (8, -13), (12, -5), (10.4, 4), (6, 11 if j <= .8 else 8), (-3, 13 if j <= .8 else 9.4), (-9, 10 if j <= .8 else 8)), FLESH, 8, .08, .06)
    f.stroke(K((-1.4, 4), (2, 5.4), (4, 9)), FLESH[1], .5); f.stroke(K((8, -2), (7, 3), (4, 6)), FLESH[1], .6)
    for e, r_, s in ((-6.4, 3., 1), (3., 3.7, -1)):
        q = K((e, -2.4))[0]; o = p['eyes']; b_ = p['brow'] * s; f.flat((np.hypot((X - q[0]) / (r_ + 1.4), (Y - q[1] - 1) / (r_ + 1.2)) < 1) & h, FLESH[1]); m = (np.hypot(X - q[0], Y - q[1]) < r_) & h; f.flat(m, FLESH[0])
        if o > .06: lid = Y > q[1] - r_ + 2 * r_ * (1 - min(1., o)) + b_ * .5 * (X - q[0]); f.glow(np.where(m & lid, 1. - .16 * np.hypot(X - q[0] + 1, Y - q[1]), 0), EYE); f.flat(m & lid & (np.hypot(X - q[0] + 1., Y - q[1] - .4) < 1.2), FLESH[0]); f.flat(m & ~lid, FLESH[2])
        else: f.flat(m, FLESH[2]); f.stroke(K((e - r_, -2), (e, -.6), (e + r_, -2)), FLESH[0], .6)
        f.stroke(K((e - r_ * .8, 2.8), (e + .4, 3.6), (e + r_, 2.4)), FLESH[0], .5)
    f.form(K((-4.4, -4), (-8, 1), (-12.4, 5), (-10, 7), (-5, 6.4), (-2, 3)), FLESH, 3, .16)
    if j <= .8: z = p['smile']; f.stroke(K((-7.6, 9.4 - 1.4 * z), (-3, 9.6 + .8 * z), (2.4, 8.8 - 1.8 * z)), FLESH[0], .8)
    else: f.teeth(K((-7.4, 7.6))[0], K((3.6, 6.8))[0], 4, 2., CLOTH, .9)
    for x, y in ((-6, 12), (-2, 13), (2, 12), (5, 10), (-8, 9)): q = K((x, y + (j if j > .8 else 0)))[0]; f.flat((np.abs(X - q[0]) < .6) & (np.abs(Y - q[1]) < .6) & f.solid, HAIR[1])
    f.form(K((-9.6, -8), (-11, -13), (-6, -17), (4, -18), (11, -14), (13.4, -6), (11.6, 1), (9, -3), (8, -9), (2, -10.6), (-3, -9), (-6, -11)), HAIR, 4, .06)
    for a, b in (((-6, -16), (-9, -20)), ((9, -14), (13, -18)), ((12, -7), (16, -8))): f.stroke(K(a, b), HAIR[1], .9, np.ones((kit.H, kit.W), bool), 10)
    # the axe
    f.limb(K((6, -16), (16, -21), (27, -24)), (1.7, 1.6, 2.), WOOD, .06, n=30); f.form(K((-3, -10, 1), (-7, -17), (-6, -25, 1), (1, -21.6), (8, -20.6), (10, -15.6), (5, -12.6)), IRON, 4, .10); f.stroke(K((-3.6, -11), (-6.8, -17), (-6, -24)), IRON[3], .8); f.form(K((7.6, -20.6), (13, -18), (14, -22), (9.6, -24)), IRON, 2, -.05); f.stroke(K((-4.6, -10.4), (-1, -11), (4, -12.6)), RED[2], .8)
    if p['halo'] > .05: q = F((p['head'][0] + 2, p['head'][1] - (22 if abs(p['head'][2]) > 1 else 31) - 3 * p['halo']))[0]; d = np.hypot((X - q[0]) / 11, (Y - q[1]) / 3.4); f.glow(np.where(np.abs(d - .84) < .2, p['halo'], 0), EYE)
    if not p['bh']: arm(sh1, p['e1'], p['w1'], p['g1'], .08, 0)
    f.p = p; return f
def idle(i):
    t, b, l, l2, l3 = sway(i); y = math.sin(math.pi * min(1, max(0, (i - 7) / 8.))); kick = math.sin(tau * 2 * t)          # his foot goes; and he yawns, because he knows how this ends
    return figure(t=t, hip=(5, -38 + .3 * b), ch=(1 + 1.6 * y, -60 - .9 * b - 1.6 * y), head=(-3 + 2.4 * y + .3 * l2, -76 - .8 * l - 2.4 * y, .03 * l2 + .16 * y), jaw=5 * y if y > .2 else 0., eyes=.55 - .55 * min(1, 1.4 * y) if i != 20 else .1, brow=-.6 * y, f1=(-34 - 1.4 * kick, -20 - 1.8 * kick), lift=.32 + .16 * kick, tag=1.1 * math.sin(tau * (2 * t - .16)), e1=(-15 + .4 * y, -46), w1=(-8 + (1.4 if y > .2 else 0), -58 - .7 * l - .6 * y), e2=(23 + 2 * y, -48 - 3 * y), w2=(24 + 3 * y, -34 - 5 * y), rope=.5 * l3)
def behind(f, draw):                                                # light that passes at his back
    k, l, c = f.solid.copy(), f.lit.copy(), f.light.copy(); draw(); f.lit = np.where(k, l, f.lit); f.light[k] = c[k]
AT = steps(BASE, None, dict(head=(-3, -76, -.05), eyes=.8, brow=.5, hip=(4, -39), g1=0, e1=(-17, -48), w1=(-24, -36), f1=(-32, -13), k1=(-19, -36), lift=.1, tag=-.8, t=.1), dict(hold=1, sag=.4, ball=(30, -18, .5), hip=(2, -41), ch=(6, -64), head=(4, -80, .08), brow=1., eyes=.9, k1=(-10, -25), f1=(-12, -5), k2=(12, -24), f2=(14, -5), g1=1, g2=1, e1=(14, -50), w1=(24, -40), e2=(28, -54), w2=(33, -40), lift=0., tag=1., rope=1., t=.2), dict(sag=.05, ball=(62, -44, 1.3), hip=(8, -36), ch=(17, -57), head=(17, -73, .20), jaw=1.6, brow=1.2, k1=(-9, -27), f1=(-14, -5), k2=(22, -24), f2=(18, -5), e1=(30, -52), w1=(42, -50), e2=(40, -56), w2=(49, -52), tag=-1.2, rope=-1.6, t=.3),
    dict(bh=1, ball=(-46, -122, 2.8), hip=(-10, -56), ch=(-17, -78), head=(-23, -92, -.16), jaw=4., eyes=1.1, k1=(-24, -47), f1=(-14, -30), k2=(4, -46), f2=(15, -32), e1=(-28, -95), w1=(-29, -112), e2=(-6, -98), w2=(-22, -113), lift=-.5, lift2=-.5, tag=2., rope=2.4, t=.4), dict(bh=0, ball=(-100, -18, 4.6), hip=(-34, -34), ch=(-50, -48), head=(-60, -60, -.30), jaw=5., eyes=1.15, k1=(-24, -22), f1=(-6, -14), k2=(-18, -40), f2=(2, -38), e1=(-62, -38), w1=(-76, -30), e2=(-58, -36), w2=(-80, -34), lift=-.9, lift2=-.7, tag=2.4, rope=3., t=.5), dict(ball=(-101, -18, 4.7), hip=(-32, -30), ch=(-46, -47), head=(-54, -61, -.18), jaw=2., eyes=.8, k1=(-38, -12), f1=(-18, -5), k2=(-20, -22), f2=(-4, -5), e1=(-62, -42), w1=(-76, -28), lift=0., lift2=0., tag=-1., rope=.4, t=.6),
    dict(ball=(-66, -18, 3.4), sag=.1, hip=(-6, -37), ch=(4, -58), head=(5, -74, .16), jaw=0., eyes=.6, brow=.9, k1=(-20, -26), f1=(-22, -5), k2=(6, -20), f2=(8, -5), e1=(-12, -46), w1=(-26, -38), e2=(-6, -44), w2=(-22, -36), rope=-1.4, tag=1.2, t=.7), dict(hold=0, sag=1., ball=(-4, -18, .8), hip=(6, -46), ch=(4, -69), head=(1, -85, .02), eyes=.6, brow=.2, k1=(-12, -44), f1=(-24, -29), k2=(-2, -35), f2=(-5, -20), g1=0, g2=0, e1=(-14, -62), w1=(-22, -56), e2=(22, -62), w2=(30, -54), rope=1., tag=-1.4, lift=.2, t=.85), dict(ball=(8, -18, .1), hip=(5, -36.6), ch=(1, -57), head=(-3, -72.4, -.02), brow=0., eyes=.5, k1=(-20, -39), f1=(-34, -19), k2=(-13, -32), f2=(-11, -8), g1=2, e1=(-15, -45), w1=(-8, -55), e2=(23, -46), w2=(24, -33), lift=.32, tag=.8, rope=.4, t=.95))
def attack(i):
    f = idle(0) if i == 0 else figure(**AT[i])
    if i == 4: behind(f, lambda: sweep(f, CX + 2, GROUND - 58, 82, 6.1, 4.2, 22, .9))
    if i == 5: behind(f, lambda: (sweep(f, CX - 22, GROUND - 48, 90, 4.6, 3.1, 14, .55), f.glow(blast(CX - 104, GROUND - 12, 34, 1.1, 5, .7), HELL))); dust(f, CX - 100, GROUND - 1, 10, 40, 1.2, 3); sparks(f, [(CX - 100 + 38 * math.cos(a), GROUND - 12 - 30 * abs(math.sin(a * 1.7)), 1.3) for a in range(9)], HELL)
    if i == 6: behind(f, lambda: f.glow(blast(CX - 104, GROUND - 14, 27, .36, 7, .6), HELL)); dust(f, CX - 100, GROUND - 2, 9, 46, .8, 3)
    return f
REST = dict(bh=1, g1=0, g2=0, hip=(0, -35), ch=(12, -53), head=(15, -70, .24), k1=(-24, -43), f1=(-43, -28), k2=(-22, -28), f2=(-41, -14), e1=(27, -72), w1=(23, -82), e2=(34, -66), w2=(27, -78), lift=.7, lift2=.6, eyes=.0, smile=1., brow=-.6, rope=-1.)
CT = steps(BASE, None, dict(head=(-2, -77, .05), eyes=.8, brow=-.6, g1=0, e1=(-14, -52), w1=(-22, -60), tag=.6, t=.08), dict(hip=(3, -37), ch=(6, -57), head=(6, -73, .12), eyes=.4, bh=1, jaw=2.4, e1=(-7, -72), w1=(-9, -92), e2=(26, -66), w2=(28, -82), k1=(-21, -42), f1=(-38, -24), k2=(-17, -31), f2=(-26, -11), lift=.5, lift2=.3, tag=1., t=.17), dict(REST, jaw=0., tag=-.8, t=.25), dict(tag=.8, head=(15, -70.6, .26), t=.33), dict(f1=(-43, -30), lift=.86, tag=-.8, head=(15, -69.6, .22), t=.42), dict(f1=(-43, -27), lift=.62, tag=.8, head=(15, -70.6, .27), t=.5), dict(f1=(-43, -30), lift=.86, tag=-.8, head=(15, -69.6, .22), t=.58), dict(f1=(-43, -28), lift=.7, tag=.6, head=(15, -70.4, .24), t=.67), dict(eyes=.5, smile=.8, tag=0., t=.75), dict(bh=0, hip=(4, -38), ch=(3, -59), head=(0, -75, .06), k1=(-21, -41), f1=(-36, -21), k2=(-15, -33), f2=(-16, -9), e1=(-14, -48), w1=(-14, -58), e2=(25, -50), w2=(27, -38), lift=.4, lift2=.1, eyes=.5, smile=.5, brow=-.2, rope=0., g1=2, t=.88), None)
def cast(i):
    if i in (0, 11): return idle(0)
    f = figure(**CT[i]); k = {3: .35, 4: .8, 5: 1., 6: 1.06, 7: 1., 8: .75, 9: .3}.get(i, 0)
    if k:                                                           # the hearth of the house: he has stopped noticing it
        def hearth():
            for n in range(13): x = -58 + 9.4 * n; f.glow(tongue(CX + x, GROUND + 1, (56 + 26 * math.sin(n * .5 + .2) + 13 * math.sin(n * 2.1 + i * 1.9)) * k * (.55 + .45 * math.sin(math.pi * (n + .5) / 13)), 7.6, 5 * math.sin(i * 1.3 + n), i * .21 + n * .27) * .86, HELL)
        behind(f, hearth); sparks(f, [(CX - 50 + (a * 37 % 100), GROUND - 60 - ((a * 23 + i * 11) % 56), .9 + (a % 3 == 0)) for a in range(9)], HELL)
    return f
HT = steps(BASE, dict(ball=(13, -18, .3), hip=(10, -40), ch=(13, -61), head=(15, -76, .42), jaw=4.6, eyes=1.1, brow=-1., k1=(-14, -46), f1=(-30, -36), k2=(-8, -40), f2=(-20, -22), g1=0, g2=0, e1=(-4, -70), w1=(-16, -80), e2=(30, -62), w2=(38, -74), lift=.9, lift2=.6, tag=-2., rope=-2., t=.1), dict(ball=(17, -18, .5), hip=(16, -43), ch=(21, -63), head=(25, -77, .58), jaw=5.4, k1=(-6, -52), f1=(-20, -46), k2=(0, -44), f2=(-14, -30), e1=(4, -76), w1=(-6, -90), e2=(38, -66), w2=(46, -80), lift=1.2, lift2=.9, tag=-3., rope=-3.4, t=.2), dict(ball=(15, -18, .4), hip=(11, -39), ch=(11, -60), head=(10, -76, .2), jaw=2., eyes=.5, k1=(-14, -42), f1=(-28, -24), k2=(-8, -34), f2=(-10, -12), e1=(-8, -56), w1=(-20, -56), e2=(30, -54), w2=(36, -44), lift=.4, lift2=.1, tag=1.4, rope=1., t=.35), dict(ball=(12, -18, .2), hip=(8, -37.4), ch=(4, -58), head=(0, -73, -.02), jaw=0., eyes=.7, brow=.8, k1=(-17, -40), f1=(-31, -20), k2=(-10, -33), f2=(-10, -9), e1=(-12, -47), w1=(-18, -42), e2=(26, -47), w2=(27, -34), tag=-.8, rope=.4, t=.5), dict(ball=(10, -18, .05), hip=(6, -38), ch=(2, -60), head=(-2, -76, 0), eyes=.5, brow=.5, k1=(-19, -40), f1=(-33, -20), lift=.32, e1=(-14, -46), w1=(-12, -54), g1=2, tag=.5, rope=0., t=.7), dict(ball=(9, -18, 0), hip=(5, -38), ch=(1, -60), head=(-3, -76, 0), brow=.2, w1=(-8, -58), e2=(23, -48), w2=(24, -34), tag=0., t=.9), None)
def hurt(i): return idle(0) if i == 6 else figure(**HT[i])
LIE = dict(hip=(-13, -9), ch=(9, -10), head=(27, -13, 1.42), k1=(-27, -13), f1=(-42, -8), k2=(-26, -11), f2=(-40, -7), lift=1.5, lift2=1.4, sag=.2)
DT = steps(BASE, dict(HT[0]), dict(HT[1]), dict(HT[3], ball=(11, -18, .1), eyes=.5, brow=-.7, t=.3), dict(ball=(4, -18, -.4), hip=(-10, -42), ch=(-11, -65), head=(-14, -81, .04), jaw=0., eyes=.4, brow=-1., k1=(-20, -26), f1=(-20, -5), k2=(-3, -25), f2=(-2, -5), e1=(-22, -56), w1=(-24, -44), e2=(6, -56), w2=(10, -44), g1=0, lift=0., lift2=0., tag=.4, rope=.2, t=.4), dict(ball=(-26, -18, -1.8), hip=(-9, -21), ch=(-8, -43), head=(-10, -59, .06), k1=(-30, -22), f1=(-27, -5), k2=(-26, -17), f2=(-14, -5), e1=(-20, -32), w1=(-18, -20), e2=(8, -32), w2=(16, -14), lift=0., t=.5), dict(LIE, ball=(-52, -18, -4.6), ch=(8, -24), head=(17, -39, .62), eyes=.35, e1=(-3, -22), w1=(-10, -14), e2=(20, -14), w2=(28, -4), tag=1., t=.6),
    dict(LIE, ball=(-68, -18, -6.1), eyes=.4, e1=(4, -20), w1=(-3, -21), e2=(13, -20), w2=(3, -22), g1=1, g2=1, tag=-.8, t=.7), dict(ball=(-69, -18, -6.283), eyes=.2, smile=.6, five=.5, tag=.3, t=.75), dict(eyes=0., smile=1., five=1., halo=.7, tag=0., t=.8), dict(halo=.95, t=.85), dict(halo=.35, eyes=.4, smile=.2, t=.9), dict(halo=0., eyes=0., t=.95))
def death(i):
    f = figure(**DT[min(i, len(DT) - 1)])
    if i == 6: dust(f, CX - 4, GROUND - 1, 8, 40, .7, 4)
    f.gone = {11: .10, 12: .27, 13: .47, 14: .68, 15: .90, 16: 9}.get(i, 0); return f
CLIPS = dict(idle=(idle, 24), attack=(attack, 10), cast=(cast, 12), hurt=(hurt, 7), death=(death, 17)); STRIKES = dict(attack=[5]); VOICE, LIGHT, BITS = 'troll', HELL, FLESH
