"""Trineo Rabioso: a red sled that bit through its reins on the way down. The mitten is all that is left of the driver."""
import kit; CANVAS = (304, 160, 176, 136); kit.canvas(*CANVAS)
from kit import *
RED = ramp('2a0716', '66131f', 'ab2828', 'e0523a', 'ff9c70'); BIRCH = ramp('2a171c', '64402e', 'a67048', 'd9a66c', 'f8dfa8'); IRON = ramp('141a2c', '3c4c68', '7488a4', 'bccddc', 'f6fcff'); FUR = ramp('2c2230', '5e4a50', '98806f', 'd0bb9c', 'f7eeda'); GOLD = ramp('4a2412', 'b0741e', 'f0c044', 'fff2a8'); KNIT = ramp('0c2a26', '1c5a44', '3f9a5c', 'a0da84'); SNOW = ramp('4c6a9c', '8fb4d8', 'cfe6f4', 'ffffff'); VOID = ramp('08050e', '2a0c1c'); EYES = ramp('0c3a5a', '1c86b8', '6ce0f0', 'eaffff')
PALETTE = RED + BIRCH + IRON + FUR + GOLD + KNIT + SNOW + VOID
#  r: how it rears (positive: nose down); jaw: how far the prow lifts off its lower board; rn, rf: near and far runner, sliding under it; hk: the hackles of the rug; rp: the rein, three points from the curl, and the mitten at the end; bell: where the bells swing; hill: how much of the slope is under it
BASE = dict(x=0., y=0., lean=0., sq=1., wide=1., r=0., jaw=.10, rn=0., rf=0., hk=0., rp=((9., -9.), (23., -13.), (38., -7.)), mit=.3, bell=0., eyes=.95, brow=1., look=-1.2, hill=0.)
def figure(**kw):
    p = dict(BASE); p.update(kw); f = Fig(); at = bend(p['x'], p['y'], p['lean'], p['sq'], p['wide'], tall=70); tip = about((8, 0), p['r']); G = lambda q: at(tip(q)); P = lambda *L: [G(q) for q in L]; FAR = (10, -6.4); jw = p['jaw']; J = about((-13, -24), jw, (5, 0), .90); JP = lambda *L: P(*[J(q) for q in L]); jd = about((-13, -18), -.35 * jw, (5, 0), .90); JD = lambda *L: P(*[jd(q) for q in L])
    grain = lambda k=.22: k * (noise((X - p['x']) * .16, (Y + p['y']) * .8, 5) - .5)
    if p['hill'] > .02:                                            # the slope it climbs backwards, only to come down it
        t_ = math.tan(max(.02, -p['r'])); px, py = CX + p['x'] + 8, GROUND - p['y'] + 1; hl = p['hill']; tx = px + 46 + 8 * hl; ty = py - (tx - px) * t_
        m = f.form([(min(px - 20, px - p['y'] / t_ * 1.0) - 8, GROUND + 2, 1), (min(px - 20, px - p['y'] / t_ * 1.0) + 4, GROUND - 2), ((px + tx) / 2, (py + ty) / 2), (tx, ty), (tx + 8, ty + 1), (tx + 17, ty + 14 * hl + 2), (tx + 22, GROUND - 6), (tx + 30, GROUND + 2, 1)], SNOW, 9, -.06, .18)
        for k in range(9): u = (k * .37 + .1) % 1; q = (px - 30 + u * 96, GROUND - 3 - ((k * 5.3) % 9) * p['y'] / 12); f.stroke([(q[0] - 5, q[1] + 1), (q[0] + 4, q[1] - .6)], SNOW[0 if k % 2 else 3], .55, m, 12)
    # the runners: iron that curls up in front like the tusks of a boar
    def runner(dx, dy, s, lo):
        for u in (-16, 4, 23): f.limb(P((u + dx, (-25 if u > -10 else -12) + dy), (u - 2.4 + dx + s * .5, (-16 if u > -10 else -11) + dy), (u + 1.6 + dx + s * .8, -9 + dy), (u + dx + s, -3 + dy)), (2.8, 2.2, 2.4, 3.), RED, lo - .02, n=20)
        L = [(38, -8.6), (32, -3), (18, -2), (-10, -2), (-34, -2.2), (-50, -5.6), (-60, -15), (-61, -27), (-54, -33.6), (-46.4, -30), (-47.4, -23), (-52.4, -22.6)]; L = [(x + dx + s, y + dy) for x, y in L]; m = f.limb(P(*L), (1.6, 2.2, 2.4, 2.4, 2.6, 3., 3.2, 3.1, 2.7, 2.2, 1.8, 2.1), IRON, lo, n=90)[0]
        if lo > -.1: f.stroke(P(*[(x - .4, y - 1) for x, y in L[:7]]), IRON[4], .45, m, 70)
        for x in (28, 8, -14, -32):                                 # what it has dragged along: snow, packed on the iron
            q = P((x + dx + s, -3.4 + dy))[0]; f.orb(q[0], q[1] - .6, 3.6, 1.7, SNOW, lo * 1.4 + .06, line=SNOW[0])
    runner(*FAR, p['rf'], -.28)
    # the back of the seat, carved, with its scroll
    K = lambda *L: P(*[(x - 8, y) for x, y in L]); f.form(K((33, -26), (41, -31), (47, -45), (48.6, -57), (54, -63), (61, -61), (61.6, -54), (57.6, -53), (56, -44), (51, -31), (44, -24)), RED, 5, -.12, .1); f.form(K((30, -23), (36, -30), (41, -43), (42, -55), (46.4, -62), (53.6, -61), (55, -54), (51, -51.6), (49, -42), (44, -29), (37, -21)), RED, 5, .04, .1); q = K((49.4, -56.6))[0]; f.orb(q[0], q[1], 3., 3., GOLD, .1); f.stroke(K((37, -30), (43, -42), (44.6, -52)), GOLD[2], .7)
    # the deck, plank by plank
    top = P((-16, -26), (33, -26), (42, -32.4), (-6, -32.4)); m = poly(top); f.part(m, BIRCH, .62 + grain())
    for k in (.33, .66): f.stroke(P((-16 + 10 * k, -26 - 6.4 * k), (33 + 10 * k, -26 - 6.4 * k)), BIRCH[0], .6, m)
    # the rug: the fur of something that also bit, and it stands on end when this one is angry
    hk = p['hk']; R_ = [(-9, -29), (-12 - hk, -38 - 1.6 * hk), (-5, -36), (-5 - .6 * hk, -44 - 2.6 * hk), (3, -38.6), (6, -46 - 3 * hk), (12, -39), (17 + .4 * hk, -46.4 - 3 * hk), (22, -39), (27 + .8 * hk, -44 - 2.6 * hk), (28, -37), (34 + hk, -40 - 1.6 * hk), (33, -30), (32, -20), (28.6, -13.4, 1), (27, -19), (23, -12, 1), (20.6, -18), (16, -10.6, 1), (13, -17.6), (6.6, -11.4, 1), (4, -18), (-3, -13.4, 1), (-5, -20)]
    m = f.form(P(*R_), FUR, 8, -.16, .30, 3)
    for k in range(30):
        u, v = -7 + (k * 13.7) % 38, -35 + (k * 7.3) % 21; d = 1 if v > -28 else -1; q = P((u, v), (u + 1.4 * (1 if d > 0 else .4 * hk), v + d * 3.6)); f.stroke(q, FUR[0 if k % 3 == 0 else 3 if k % 3 == 1 else 4], .5, m, 10)
    # the side rail and its bells
    m = f.form(P((-18, -27), (10, -24.6), (33, -27), (35, -23), (10, -20.4), (-18, -22)), RED, 3, .10); f.stroke(P((-16, -25.4), (10, -23.2), (33, -25.6)), GOLD[2], .55, m)
    for k in range(6):
        u = -11 + k * 8.4; a = p['bell'] * (1 + .2 * math.sin(k * 2.1)); z = P((u, -21.4 + 1.2 * math.sin(k * math.pi / 5)))[0]; q = (z[0] + 4.4 * math.sin(a), z[1] + 4.4 * math.cos(a)); f.orb(q[0], q[1], 2.7, 2.7, GOLD, .08); f.stroke([(q[0] - 1.4, q[1] + .8), (q[0] + 1.4, q[1] + .8)], GOLD[0], .5)
    # its rein, bitten through; the mitten did not let go
    def rein():
        a = JP((-24, -57))[0]; L = [a] + [(a[0] + x, a[1] + y) for x, y in p['rp']]; f.limb(L, (1.1, 1.2, 1.1, 1.2), BIRCH, .12, lambda q, d: .3 * np.sin(q * 70), n=60)
        e = L[-1]; g = p['mit']; c, s = math.cos(g), math.sin(g); T = lambda *K: [(e[0] + x * c - y * s, e[1] + x * s + y * c) for x, y in K]
        f.form(T((-1.6, -6.6), (3, -7.4), (7.4, -5), (8.6, 0), (7, 4.6), (2, 6.4), (-2.4, 4.4), (-3.4, 0)), KNIT, 4, .06); f.form(T((-1, 3), (-4.4, 5), (-6.6, 2), (-5.4, -1.6), (-1.6, -1)), KNIT, 3, .14); f.form(T((6.6, -6), (11.4, -6.6), (12, 5), (6.8, 5.6)), SNOW, 2, .0)
        for v in (-3.4, 0, 3.4): f.stroke(T((7.6, v), (11, v)), SNOW[0], .5)
        f.stroke(T((.6, -3), (4.4, 2)), KNIT[3], .6); f.stroke(T((4.4, -3), (.6, 2)), KNIT[3], .6)
    fore = p['rp'][2][0] < -8
    fore or rein()
    # the throat, the lower board and its splinters
    f.flat(poly(P((-12, -26), (-12, -17)) + JD((-34, -14), (-51, -15)) + JP((-50, -23), (-34, -24))), VOID[0])
    tg = min(1, jw * 1.4); jw < .22 or f.form(JD((-16, -17), (-24, -20 - 3 * tg), (-36, -19 - 5 * tg), (-43 - 3 * tg, -16 - 2 * tg), (-36, -14), (-20, -13)), RED, 4, .22, line=VOID[1])
    lower = f.form(JD((-9, -20), (-13, -18.6), (-32, -16), (-52, -17.6), (-56, -14), (-52, -8.4), (-34, -7.4), (-13, -10.4), (-8, -14)), RED, 5, .0, .1)
    for k, h in enumerate((7.4, 5, 6.2, 4.4, 5.8, 4)): u = -50.4 + k * 6.6; q = JD((u - 2.7, -15.8), (u + .2, -17 - h), (u + 2.8, -15.6)); f.slab(q, BIRCH, .95 - .05 * k)
    f.stroke(JD((-51, -11.6), (-34, -10.4), (-16, -13)), GOLD[2], .7, lower)
    # the prow: planks that somebody bent with steam, and they have not forgiven it
    H_ = [(-11, -25), (-14, -22), (-30, -20.4), (-47, -21), (-54, -23.6), (-57.4, -31), (-56, -42), (-49, -53), (-38, -60.4), (-26, -61.6), (-17.6, -56), (-17, -48.6), (-22, -45.6), (-17, -40), (-12, -33)]
    f.form(JP(*[(x + 7, y - 2.4) for x, y in H_[4:]]), RED, 6, -.24, .1); hd = f.form(JP(*H_), RED, 10, .06, .10); f.ink(hd, RED, relief(hd, 10) + .04 + grain(.26), .5)
    for u, v in ((-46, 3), (-37, 5), (-28, 5)): f.stroke(JP((u - 1, -21), (u - 3, -34), (u + 1, -48), (u + 9, -57 - v * .4)), RED[1], .6, hd)
    q = JP((-24.6, -53.4))[0]; f.orb(q[0], q[1], 5.6, 5.4, RED, .08); f.orb(q[0], q[1], 3., 2.9, GOLD, .12); f.flat(np.hypot(X - q[0], Y - q[1]) < 1., GOLD[0])
    f.stroke(JP((-55, -25), (-47, -22.6), (-30, -22), (-15, -23.8)), GOLD[2], .8, hd)
    for k, h in enumerate((6, 8.6, 5.2, 7.4, 5, 6.2)): u = -51 + k * 6.6; q = JP((u - 2.8, -21.2), (u + 2.8, -21), (u - .4, -20.4 + h)); f.slab(q, BIRCH, .98 - .05 * k)
    # painted eyes: the paint has come to life and it is furious
    b = p['brow']; o = p['eyes']
    for x, y, w, h, n in ((-49.4, -37.4, 5., 5.8, 1), (-33.4, -37.8, 6.6, 6.6, -1)):
        q = JP((x, y))[0]; z = ball(q[0], q[1], w + 1.3, h + 1.1, jw + p['r'])[0] & hd; f.flat(z, VOID[0]); e = ball(q[0], q[1], w, h * max(.12, o), jw + p['r'])[0] & hd; lid = (Y - q[1]) > -h * .5 + (X - q[0]) * n * .42 * b - (1 - b) * 2.4; cl = Y - q[1] < h * (1 - 2 * min(1, o / .95)) + .4; e = z & (np.hypot((X - q[0]) / w, (Y - q[1]) / h) < 1); f.flat(e, SNOW[1]); f.flat(e & lid, SNOW[3])
        lid = lid & ~cl; i_ = np.hypot(X - q[0] - p['look'], Y - q[1] - 1)
        if o > .3: f.glow(np.where(e & lid & (i_ < 3.3), .37 - .15 * (Y > q[1] + 1.8), 0), EYES); f.flat(e & lid & (i_ < 1.7), VOID[0])
        if o < .9: f.ink(e & cl, RED, .52 - .02 * (X - q[0]) + .16 * ((Y - q[1]) < -h * .3), .4); f.flat(e & ~cl & (Y - q[1] < h * (1 - 2 * min(1, o / .95)) + 1.6), VOID[0])
        f.form(JP((x - 7.4 * n, y - 8.4 + 1.4 * (1 - b)), (x - 1, y - 7.4 + .8 * b * (1 if n > 0 else 1)), (x + 6.6 * n, y - 3.6 + 2.6 * b), (x + 6.8 * n, y - .4 + 2.4 * b), (x - .6, y - 4.4 + .6 * b), (x - 7 * n, y - 5.6)), BIRCH, 2, .10)
    for x in (-53.4, -46.6): q = JP((x, -27.6))[0]; f.flat(np.hypot((X - q[0]) / 1.5, (Y - q[1]) / 1.1) < 1, VOID[0])
    if fore: rein()
    runner(0, 0, p['rn'], .06)
    f.p = p; return f
def snort(f, L): f.smoke([(CX + x, GROUND + y, r, .95) for x, y, r in L], SNOW[:3] + [SNOW[3]], seed=3)
def spray(f, x, y, n, a, R, k, seed=0):                            # snow thrown up by the iron: it leaves in clods, not in dots
    for j in range(n): g = a + .22 * (j - n / 2) + .1 * math.sin(j * 2.3 + seed); d = R * (.5 + .5 * ((j * 7 + seed) % 5) / 4); f.smoke([(CX + x + math.cos(g) * d, min(GROUND - 1, GROUND + y - abs(math.sin(g)) * d), 3.4 * k * (.6 + .5 * ((j * 3 + seed) % 4) / 3), 1.)], SNOW, seed=seed + j)
def idle(i):
    t, b, l, l2, l3 = sway(i); g = {3: -2., 4: -5., 5: -7., 6: 0., 7: 5., 8: 7., 9: 4., 10: -3., 11: -7., 12: 0., 13: 6., 14: 4., 15: 1.5}.get(i, 0.); sh = .5 * math.sin(tau * 6 * t); w = math.sin(tau * (2 * t - .2)); w2 = math.sin(tau * (2 * t - .36)); w3 = math.sin(tau * (2 * t - .5))
    f = figure(sq=1 + .016 * math.sin(tau * 2 * t), r=.018 * math.sin(tau * 2 * t + 1) + (.03 if 5 < i < 15 else 0), x=.3 * sh, rn=g * .8, rf=-.3 * g, jaw=.12 + .05 * w + {17: .14, 18: .24, 19: .2, 20: .1}.get(i, 0), hk=.35 + .35 * w, rp=((9 + w, -9 + 2 * w), (22 + w2, -14 + 4 * w2), (37 + w3, -10 + 6 * w3)), mit=.25 + .4 * w3, bell=.34 * math.sin(tau * 3 * t), eyes={21: .5, 22: .1, 23: .6}.get(i, .95), brow=1 + .15 * w, look=-1.4)
    if i in (7, 8, 13, 14): spray(f, 20 + 3 * (i % 7), -1, 5, -.5, 13 + 5 * (i in (8, 14)), 1. if i in (7, 13) else .7, i)
    if 17 <= i <= 21: k = i - 17; snort(f, [(-56 - 5.4 * k, -25 + .6 * k, 3.4 + .9 * k if k < 3 else 5 - 1.3 * (k - 2)), (-62 - 7 * k, -22 - .4 * k, 2.6 + .8 * k if k < 3 else 3.6 - 1.2 * (k - 2))][:1 if k == 0 else 2])
    return f
Z = idle(0).p
AT = steps(Z, None, dict(x=6, sq=.95, wide=1.03, r=.03, jaw=.03, hk=.9, rn=-6., rf=3., brow=1.3, rp=((6, -10), (15, -18), (27, -20)), mit=-.3, bell=-.4), dict(x=15, sq=.90, wide=1.05, r=.09, jaw=.0, hk=1.5, rn=-12., rf=-5, brow=1.6, rp=((4, -11), (9, -21), (17, -27)), mit=-.7, bell=-.7), dict(x=23, y=9, sq=1.02, wide=1., r=.32, jaw=.42, hk=1.8, rn=-3., rf=5., eyes=1.1, rp=((8, -6), (13, -15), (23, -20)), mit=-.4, bell=.6),
    dict(x=-28, y=13, sq=1.04, wide=1.04, lean=-6, r=.10, jaw=.62, hk=1.2, rn=5., rf=9., rp=((14, -3), (30, -2), (47, 3)), mit=.3, bell=1.), dict(x=-60, y=2, sq=.94, wide=1.06, lean=-10, r=-.13, jaw=.0, hk=.3, rn=-8., rf=-5., brow=1.8, eyes=.8, rp=((15, 0), (31, 2), (48, 0)), mit=0., bell=1.3), dict(x=-55, y=1, sq=.96, wide=1.03, lean=-4, r=-.06, jaw=.10, hk=1.2, rn=-2., rf=-2, rp=((8, -11), (11, -23), (2, -32)), mit=-1.5, bell=-.9), dict(x=-40, y=0, sq=1.01, wide=1., lean=2, r=.07, jaw=.30, hk=.8, rn=5., rf=2., eyes=.95, brow=1.3, rp=((5, -11), (4, -22), (-6, -26)), mit=-2., bell=.5), dict(x=-20, sq=.98, lean=1, r=.03, jaw=.2, hk=.5, rn=6., rf=4., rp=((7, -11), (15, -17), (22, -21)), mit=-.8, bell=-.4), dict(x=-5, sq=1., lean=0, r=.0, jaw=.12, hk=.3, rn=2., rf=1., brow=1.1, rp=((9, -10), (20, -16), (33, -15)), mit=0., bell=.2))
def attack(i):
    f = idle(0) if i == 0 else figure(**AT[i])
    if i == 2: spray(f, 8, -1, 5, -.45, 14, 1., 2)
    if i == 3: spray(f, 40, -1, 6, -.6, 20, 1.2, 5)
    if i in (4, 5):                                                # no brakes: what it leaves on the way
        x0 = CX + (22 if i == 4 else -8)
        for y, L, k in ((-10, 44, .7), (-27, 62, .55), (-46, 38, .6)) if i == 4 else ((-12, 54, .5), (-30, 66, .4)): f.glow(np.where((np.abs(Y - GROUND - y - (3 if i == 4 else 0)) < 1.1) & (X > x0 + 14) & (X < x0 + 14 + L) & ~f.solid, k * (1 - (X - x0 - 14) / L * .8), 0), EYES)
    if i == 4: spray(f, 20, -1, 7, -.7, 26, 1.3, 1)
    if i == 5: f.glow(blast(CX - 130, GROUND - 28, 18, 1.1, 5) * ~f.solid, FIRE); sparks(f, [(CX - 122 + math.cos(j * .85 + .6) * (20 + 6 * (j % 3)), GROUND - 27 + math.sin(j * .85 + .6) * (18 + 5 * (j % 2)), 1.1) for j in range(8)]); spray(f, -96, -1, 8, -1.9, 26, 1.5, 3); spray(f, -20, -1, 6, -.6, 22, 1.2, 4)
    if i == 6: spray(f, -100, -3, 8, -1.8, 34, 1.1, 3); spray(f, -14, -2, 5, -.6, 27, .8, 4); sparks(f, [(CX - 122 + math.cos(j * .85 + .6) * (28 + 6 * (j % 3)), GROUND - 25 + math.sin(j * .85 + .6) * 24, .8) for j in range(8)])
    return f
CT = steps(Z, None, dict(look=3., brow=.3, jaw=.05, sq=.98, r=.01, rn=4., rp=((8, -11), (20, -18), (34, -18)), mit=-.2, bell=.3), dict(x=6, y=4, r=-.10, hill=.3, sq=.97, rn=-4., rf=3., look=3., brow=.6, rp=((4, -10), (12, -19), (24, -22)), mit=-.5, bell=-.5), dict(x=12, y=13, r=-.20, hill=.65, rn=4., rf=-3., sq=1., bell=.6, rp=((5, -10), (13, -18), (25, -19)), mit=-.3), dict(x=17, y=24, r=-.30, hill=1., rn=0., rf=0., sq=.95, look=-1.4, brow=1.3, jaw=.05, hk=.8, bell=-.5, rp=((4, -9), (10, -19), (21, -24)), mit=-.6), dict(sq=1.05, jaw=.52, hk=1.9, eyes=1.15, brow=1.8, bell=.9, rp=((10, -8), (24, -10), (39, -4)), mit=.4), dict(sq=1.03, jaw=.46, rn=-3., hk=1.7, bell=-.9, rp=((10, -10), (24, -13), (39, -10)), mit=.1), dict(sq=1.04, jaw=.52, rn=3., hk=1.9, bell=.9, rp=((10, -7), (24, -9), (39, -3)), mit=.5), dict(x=11, y=17, r=-.27, hill=.8, sq=.98, jaw=.25, hk=1.2, bell=-.4, rp=((12, -5), (27, -6), (43, -2)), mit=.3), dict(x=0, y=6, r=-.15, hill=.35, jaw=.15, hk=.8, rn=2., rp=((12, -5), (27, -6), (43, -3)), mit=.2, brow=1.3, eyes=1.), dict(x=-6, y=0, r=.03, hill=0., sq=.97, jaw=.1, hk=.5, rn=5., rf=3., brow=1.1, bell=.5, eyes=.95, rp=((9, -10), (18, -18), (29, -20)), mit=-.3), None)
def cast(i):
    if i in (0, 11): return idle(0)
    f = figure(**CT[i])
    if i in (2, 3): spray(f, 44 + 6 * (i - 2), -6 - 12 * (i - 2), 5, -.7, 12, .8, i)
    if 5 <= i <= 8:                                                # the wind of the slope, that it is already breathing
        k = i - 5
        for n, (x, y, L) in enumerate(((66, -96, 40), (20, -108, 34), (-34, -92, 30), (86, -72, 34), (-70, -62, 24), (54, -118, 26))):
            x -= 13 * k + 3 * (n % 2); y += 4 * k; q = [(CX + x + L * u, GROUND + y - L * u * .30 + 2.6 * math.sin(u * 7 + n + k)) for u in (0, .25, .5, .75, 1)]; f.glow(tube([(q[0][0] + 5, q[0][1] + 6), (q[0][0] - 2, q[0][1] + 5)] + q, (.5, 1., 1.4, 1.2, 1., .7, .3), 40)[0] * (.8 - .13 * k) * ~f.solid, EYES)
        sparks(f, [(CX + 90 - ((n * 47 + 15 * k) % 178), GROUND - 34 - ((n * 31 - 5 * k) % 86), 1.1 if n % 3 else .8) for n in range(11)], EYES)
    if i == 5: snort(f, [(-66, -14, 4), (-73, -11, 3)])
    if i == 9: spray(f, 34, -4, 6, -.6, 24, 1.1, 5)
    if i == 10: spray(f, -34, -1, 6, -2., 20, 1.1, 2); spray(f, 30, -1, 5, -.5, 18, .8, 6)
    return f
HT = steps(Z, dict(x=9, y=5, r=.24, lean=7, jaw=.55, hk=2., eyes=.2, brow=.0, rn=-5., rf=8., rp=((-3, -10), (-10, -19), (-22, -21)), mit=-2.6, bell=1.2, look=1.5), dict(x=16, y=8, r=.34, jaw=.70, hk=2.4, eyes=.12, rn=-8., rf=11., rp=((-4, -9), (-13, -15), (-26, -12)), mit=-3., bell=1.4), dict(x=15, y=0, r=-.05, lean=1, sq=.92, wide=1.04, jaw=.12, hk=.3, eyes=.5, brow=.6, rn=4., rf=2., rp=((6, -5), (13, -2), (18, 7)), mit=1.2, bell=-1.), dict(x=10, r=.05, sq=1., wide=1., jaw=.25, hk=1.2, eyes=.85, brow=1.5, look=-1.4, rn=-5., rf=0., rp=((9, -9), (20, -13), (31, -7)), mit=.6, bell=.6), dict(x=4, r=0., jaw=.05, hk=.8, rn=3., rf=1., brow=1.3, bell=-.4, rp=((9, -10), (21, -17), (34, -17)), mit=-.1), dict(x=1, jaw=.12, hk=.5, rn=1., rf=0., brow=1.1, eyes=.95, bell=.2, rp=((9, -10), (22, -15), (37, -13)), mit=.2), None)
def hurt(i): return idle(0) if i == 6 else figure(**HT[i])
DT = steps(Z, dict(HT[0]), dict(HT[1]), dict(x=16, y=0, r=-.06, lean=0, sq=.95, jaw=.15, hk=.6, eyes=1.1, brow=-.4, look=1.5, rn=-9., rf=8., rp=((7, -8), (15, -12), (25, -7)), mit=.6, bell=.9), dict(x=11, r=.06, sq=.92, jaw=.4, rn=-15., rf=12., eyes=1.05, look=-2.4, hk=1.4, bell=-1.1, rp=((7, -10), (17, -16), (28, -15)), mit=-.2), dict(x=9, r=-.04, sq=.78, wide=1.05, jaw=.3, rn=-22., rf=17., hk=.4, brow=-.8, rp=((7, -14), (15, -25), (25, -30)), mit=-.7, bell=.6), dict(x=8, r=-.07, sq=.60, wide=1.10, jaw=.05, rn=-27., rf=21., hk=-.6, eyes=.7, bell=-.8, rp=((6, -16), (10, -30), (10, -42)), mit=-1.3), dict(sq=.64, jaw=.20, r=-.05, eyes=.55, hk=-.8, rp=((2, -12), (-3, -22), (-13, -26)), mit=-2.2, bell=.4), dict(sq=.60, wide=1.11, jaw=.06, eyes=.3, hk=-1.1, rp=((-8, -7), (-17, -4), (-22, 5)), mit=-1.9, bell=-.2), dict(sq=.61, jaw=.09, eyes=.12, rp=((-8, -5), (-17, 0), (-21, 10)), mit=-1.7, bell=0.), dict(sq=.60, jaw=.05, eyes=.05))
def death(i):
    f = figure(**DT[min(i, len(DT) - 1)])
    if i in (4, 5): spray(f, 40, -1, 5, -.7, 18, 1., i); spray(f, -50, -1, 5, -2.4, 16, 1., i + 1)
    if i in (6, 7): dust(f, CX + 8, GROUND - 1, 11, 58, 1.2 if i == 6 else .7, 6, SNOW)
    f.gone = {11: .10, 12: .27, 13: .47, 14: .68, 15: .90, 16: 9}.get(i, 0); return f
CLIPS = dict(idle=(idle, 24), attack=(attack, 10), cast=(cast, 12), hurt=(hurt, 7), death=(death, 17)); STRIKES = dict(attack=[5]); VOICE, LIGHT, BITS = 'bonemammoth', EYES, RED
