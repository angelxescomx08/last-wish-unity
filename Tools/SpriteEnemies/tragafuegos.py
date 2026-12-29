"""Tragafuegos: strongman, juggler and glutton. The moustache is lit at both ends and so, on the inside, is he."""
import kit; CANVAS = (316, 176, 184, 152); kit.canvas(*CANVAS)
from kit import *
SKIN = ramp('2c0e20', '74303c', 'c0684e', 'eda072', 'ffd8ac'); BLUE = ramp('0a1238', '16387c', '2470bc', '4eb0e4', 'b0ecf8'); FUR = ramp('38180e', '8c4a14', 'd68e1e', 'f8c84a', 'fff0a4'); HAIR = ramp('3c0a14', '941e18', 'e04a1c', 'fc8c38', 'ffd080'); CREAM = ramp('4a4058', 'a09490', 'e4d8c0', 'fffaea'); WOOD = ramp('24121a', '6a3a20', 'a87034', 'd8a45c'); TIN = ramp('141c14', '324a26', '5e7c34', '9cb850', 'dce890')
PALETTE = SKIN + BLUE + FUR + HAIR + CREAM + WOOD + TIN
#  puff: how much air (or fuel) he has inside; glow: how much of it burns; el, hl: far elbow and hand; er, hr: near elbow and hand; open_: open hands (far, near)
#  to: the three torches: (x, y, turn, 0 in the air behind him, 1 in his hands, 2 in front of him by itself); head; jaw; cheek: how swollen; eyes; stache: how its ends come late; tuft; can: None or (x, y, turn); k1, k2: near and far knee; f1, f2: near and far foot
BASE = dict(x=0., y=0., lean=0., sq=1., wide=1., puff=0., glow=0., el=(-33., -41.), hl=(-31., -56.), er=(35., -41.), hr=(32., -56.), open_=(0, 0), to=(), head=(0., 0., 0.), jaw=.3, cheek=0., eyes=1., brow=.3, stache=0., lit=1., tuft=0., can=None, sip=0., k1=(17., -15.), k2=(-14., -15.), f1=(12., 0.), f2=(-11., 0.), look=(-.8, .2), t=0.)
def torch(f, x, y, a, t, k=1., flame=1.):
    c, s = math.cos(a), math.sin(a); V = lambda *L: [(x + u * c - v * s, min(GROUND, y + u * s + v * c)) + tuple(z) for u, v, *z in L]
    f.limb(V((-11, 0), (6, 0)), (1.3, 1.6), WOOD, .16, n=24); f.form(V((4, -2.6), (8, -3.6), (12, -2.6), (13, 0), (12, 2.6), (8, 3.6), (4, 2.6)), CREAM, 2, -.05); [f.stroke(V((u, -3), (u + 1.4, 3)), CREAM[0], .5) for u in (6, 9)]; q = V((11.4, 0))[0]
    if flame > .05: f.glow(np.maximum.reduce([tongue(q[0] + u, q[1] + 3.6, h * flame, w, 3 * math.sin(tau * 2 * t + u) - 2.4 * c, t * 3 + u) for u, h, w in ((-1.8, 11, 3.4), (.4, 17, 4.6), (2.6, 10, 3.2))]) * 1.2, FIRE)
def figure(**kw):
    p = dict(BASE); p.update(kw); f = Fig(); at = bend(p['x'], p['y'], p['lean'], p['sq'], p['wide'], 78.); P = lambda *L: [at(q) for q in L]; pf, t = p['puff'], p['t']; Z = lambda *L: P(*[(1 + (u - 1) * (1 + .20 * pf * max(0, min(1, (-v - 20) / 22))), -22 + (v + 22) * (1 + .05 * pf)) + tuple(z) for u, v, *z in L])
    for x, y, a, front in p['to']:
        if not front: torch(f, CX + x, GROUND + y, a, t)
    # legs: two toothpicks under a wardrobe
    def leg(h, k, ft, lo):
        a, b = at(h), at(k); g = lambda *L: [at((ft[0] + u, ft[1] + v) + tuple(z)) for u, v, *z in L]; c = g((1, -5))[0]; f.limb([a, ((a[0] + b[0]) / 2, (a[1] + b[1]) / 2), b, ((b[0] + c[0]) / 2 + .8, (b[1] + c[1]) / 2 - .4), c], (7., 5.2, 3.5, 3.9, 2.6), SKIN, lo, n=40); f.stroke([(b[0] - 1.6, b[1] - 1), (b[0] + 1.4, b[1] + .4)], SKIN[1], .6)
        f.form(g((-2.6, -11), (4, -11.4), (4.4, -5), (5.4, .5, 1), (-9, .5, 1), (-14, -1.6), (-9, -3.6), (-3, -5.6)), CREAM, 3, lo - .02); f.stroke(g((-2.4, -8.6), (3.8, -9)), HAIR[2], .7); f.stroke(g((-2.4, -6.4), (4, -6.6)), HAIR[2], .7); q = g((-13.4, -2.6))[0]; f.orb(q[0], q[1], 1.9, 1.8, HAIR, .10)
    leg((-5, -23), p['k2'], p['f2'], -.16)
    def arm(s0, e, h, lo, near):
        a, b, c = at(s0), at(e), at(h); f.limb([a, ((a[0] + b[0]) / 2 + (b[1] - a[1]) * .10 * (1 if near else -1), (a[1] + b[1]) / 2 - 2), b, ((b[0] + c[0]) / 2, (b[1] + c[1]) / 2), c], [w * (1 + .17 * min(0, pf)) for w in (8.6, 8.6, 5.4, 6.2, 3.4)], SKIN, lo, n=50); m = ((a[0] + b[0]) / 2, (a[1] + b[1]) / 2); f.stroke([(m[0] - 3, m[1] + 4), (m[0] + 2, m[1] + 5)], SKIN[1], .7)
        q, r = (b[0] * .34 + c[0] * .66, b[1] * .34 + c[1] * .66), (b[0] * .10 + c[0] * .90, b[1] * .10 + c[1] * .90); f.limb([q, r], (5.6, 4.8), WOOD, lo - .04, n=14); f.flat(np.hypot(X - (q[0] + r[0]) / 2, Y - (q[1] + r[1]) / 2) < 1.3, FUR[3])
    def hand(e, h, op, lo):
        b, c = at(e), at(h); g = math.atan2(c[1] - b[1], c[0] - b[0])
        if op: [f.limb([c, (c[0] + 5 * math.cos(g + u), c[1] + 5 * math.sin(g + u)), (c[0] + L * math.cos(g + .8 * u), c[1] + L * math.sin(g + .8 * u))], (1.9, 1.6, .9), SKIN, lo + .06, n=14, line=SKIN[0]) for u, L in ((-1.2, 7), (-.4, 9), (.1, 9.4), (.6, 8))]
        f.orb(c[0], c[1], 4.1, 3.9, SKIN, lo)
        if not op: [f.stroke([(c[0] - 3, c[1] + v), (c[0] + .6, c[1] + v - .3)], SKIN[1], .5) for v in (-1.6, .3, 2.2)]
    arm(Z((-18, -56))[0] if 0 else (-18 - 3 * pf, -57 - pf), p['el'], p['hl'], -.10, 0)
    # the wardrobe: all the air goes to the chest
    b = f.form(Z((-6, -66), (-20, -63), (-28, -54), (-26, -43), (-17, -32), (-11, -24), (-9, -18), (1, -14.6), (11, -18), (13, -24), (20, -33), (28, -44), (29, -55), (21, -63), (8, -66)), SKIN, 13, .06)
    f.stroke(Z((-25, -44), (-15, -41), (-5, -44)), SKIN[1], .9, b); f.stroke(Z((-5, -57), (-4, -46), (-4.6, -34)), SKIN[1], .7, b); f.flat((np.hypot(X - Z((-16, -47))[0][0], Y - Z((-16, -47))[0][1]) < 1.3), SKIN[1])
    leg((7, -23), p['k1'], p['f1'], .04)
    m = ring(Z((12, -65), (21, -63.4), (27, -56), (29, -48), (24, -38), (17, -30), (14, -22), (13.6, -14), (7, -9.6), (1, -12), (-5, -9.8), (-11, -14), (-12, -25), (-19, -35), (-12, -37), (-2, -42), (6, -51))); v = relief(m, 9) + .06; f.part(m, CREAM, v + .06, line=BLUE[0])
    c = Z((2, -40))[0]; bow = Y - c[1] + 200 - 5.5 * np.clip(1 - ((X - c[0]) / (25 + 5 * pf)) ** 2, 0, 1); f.ink(m & (np.floor(bow / (5.2 + .5 * pf)) % 2 == 0), BLUE, v); f.stroke(Z((-18, -35), (-12, -37.4), (-2, -42.4), (6, -51.4), (11.6, -65)), BLUE[0], .7, b); f.stroke(Z((-18.6, -33.6), (-12, -35.8), (-1.4, -40.8), (7.4, -50.4), (13.4, -64.4)), CREAM[3], .9, m)
    f.form(Z((-13, -25), (0, -22), (14, -25), (14, -20), (0, -17), (-12.4, -20.4)), HAIR, 2, -.10); q = Z((-1, -20))[0]; f.orb(q[0], q[1], 4.2, 3.6, FUR, .12); f.flat((np.abs(X - q[0]) + np.abs(Y - q[1])) < 2.1, HAIR[1])
    if p['glow'] > .05:                                            # what he has drunk can be seen from outside
        q = Z((1, -44))[0]; k = p['glow']; d = np.hypot((X - q[0]) / (21 + 5 * pf), (Y - q[1]) / (18 + 3 * pf)); n_ = noise(X * .16, Y * .16 + t * 9, 5); f.glow(np.where(b & (d < 1.1) & (f.rgb.sum(-1) > 130), k * (1.18 - 1.05 * d) * (.75 + .5 * n_), 0), FIRE)
    if p['can']:                                                   # con pajita
        x, y, a = p['can']; C = about((0, 0), a, (x, y)); V = lambda *L: P(*[C(q) for q in L]); f.form(V((-10, -12, 1), (6, -14, 1), (10, -10, 1), (10, 12, 1), (-10, 12, 1)), TIN, 4, .06); f.stroke(V((-7, -8), (7, 9)), TIN[1], .8); f.stroke(V((7, -9), (-7, 9)), TIN[1], .8); f.stroke(V((-6, -14), (-1, -17), (4, -15)), TIN[2], 1.4); q = V((0, .5))[0]; f.flat(np.hypot(X - q[0], Y - q[1]) < 4.6, CREAM[3]); f.glow(tongue(q[0], q[1] + 2.4, 7, 2.6, .6, .1) * 1.1, FIRE)
    # head
    hd = about((-1, -64), p['head'][2], (p['head'][0], p['head'][1] - 2.4 * pf)); nk = at((-1 + p['head'][0], -64 + p['head'][1] - 2.4 * pf)); hr_ = p['lean'] * .008; K = lambda *L: [(lambda u, v: (nk[0] + u * math.cos(hr_) - v * math.sin(hr_), min(GROUND + .5, nk[1] + u * math.sin(hr_) + v * math.cos(hr_))))(hd(q)[0] + 1 - p['head'][0], hd(q)[1] + 64 - p['head'][1] + 2.4 * pf) + tuple(q[2:]) for q in L]; j, ck = p['jaw'], p['cheek']
    f.form([*K((-10, -68), (9, -70)), *Z((14, -62), (0, -57), (-13, -61))], SKIN, 4, -.12)
    tf = p['tuft']; f.form(K((8, -74), (13, -78), (17, -75), (16, -69), (10, -67)), SKIN, 2, .04); f.stroke(K((11, -75), (14.4, -74.6), (13, -70.6)), SKIN[1], .7)
    f.form(K((2, -78), (9, -80), (13, -76), (12, -70), (9, -64), (5, -68)), HAIR, 2, -.10)
    if j > .5: f.form(K((-18, -68), (-19, -63 + 2 * j), (-14, -58 + 5 * j), (-4, -56 + 5 * j), (4, -61 + 2 * j), (6, -68)), SKIN, 5, -.02)
    h = f.form(K((-14, -79), (-4, -85), (6, -83), (12, -74), (10, -64), (2, -58.6), (-9, -58), (-16 - 1.5 * ck, -62), (-18 - 2.6 * ck, -68), (-17, -74)), SKIN, 9, .08)
    f.limb(K((-2, -83), (-5 + tf * .3, -89), (-10 + tf * .6, -88), (-10 + tf * .6, -84.6), (-7 + tf * .4, -85)), (1.8, 1.7, 1.5, 1.2, .7), HAIR, .06, n=34); f.stroke(K((2, -82.6), (7, -80.4)), SKIN[4], .8, h); q = K((4, -73.6))[0]; f.flat((np.hypot((X - q[0]) / 3, (Y - q[1] - 3.4) / 1.8) < 1) & h & CHECK, HAIR[3])
    if ck > .1: q = K((-1, -66))[0]; f.orb(q[0], q[1], 6 + 3.4 * ck, 5 + 3 * ck, SKIN, .12); q = K((-15, -66))[0]; f.orb(q[0], q[1], 3 + 2.6 * ck, 3.4 + 2.4 * ck, SKIN, .16)
    # painted for the show
    for e, w, s in ((-12.4, 3.2, 1), (-3., 4., -1)):
        q = K((e, -74.6))[0]; m = (np.hypot((X - q[0]) / (w + 1.4), (Y - q[1]) / 5.4) < 1) & h; f.flat(m, CREAM[2]); f.flat(m & (Y > q[1] + 2.6) & (np.abs(X - q[0]) < 1.1), HAIR[2]); o = p['eyes']; g = np.hypot((X - q[0]) / w, (Y - q[1]) / (3.8 * max(.16, min(1.1, o)))) < 1; f.flat(g & h, SKIN[0]); lx, ly = p['look']
        if o > .25: f.flat(np.hypot((X - q[0]) / (w - .8), (Y - q[1] - .3) / (3.1 * min(1.1, o))) < 1, CREAM[3]); f.flat((np.hypot(X - q[0] - lx, Y - q[1] - ly) < 1.35) & g, SKIN[0])
        b_ = p['brow']; f.stroke(K((e - w - .6, -80.6 - s * b_ * 2.2), (e, -81.6), (e + w + .6, -80.6 + s * b_ * 2.2)), HAIR[2], 1.4)
    if p['sip'] > 0: q = K((-15, -62.6))[0]; f.flat(np.hypot((X - q[0]) / 2.2, (Y - q[1]) / 2.) < 1, SKIN[0])
    elif j > .5: f.flat(ring(K((-16, -66.6), (-16.4, -63 + 1.6 * j), (-12, -60.4 + 3.6 * j), (-5, -60 + 3 * j), (-2, -66))), HAIR[0]); f.form(K((-12, -61 + 3 * j), (-8, -63 + 3 * j), (-5, -61 + 2.4 * j), (-9, -59.6 + 2.8 * j)), HAIR, 2, .2)
    elif ck < .3: f.flat(ring(K((-15, -65), (-8, -64.6), (0, -66.4), (-2, -62), (-8, -60.8), (-13, -62))) & h, HAIR[0]); f.teeth(K((-14, -64.8))[0], K((-1, -65.6))[0], 5, 2.4, CREAM, .95, 1.); q = K((-9.4, -63.8))[0]; f.flat((np.abs(X - q[0]) < 1.1) & (np.abs(Y - q[1]) < 1.1), FUR[3])
    st = p['stache']; M1 = K((-9, -68), (-15, -65.4), (-22, -66 + st * .4), (-27, -71 + st), (-25.6, -76 + st), (-22.6, -74.6 + st)); M2 = K((-8, -68), (-1, -65), (6, -66 + st * .4), (10, -71 + st), (8.4, -75.6 + st), (5.6, -73.6 + st))
    for L in (M1, M2): f.limb(L, (3., 3.8, 2.9, 2.2, 1.6, .8), HAIR, .10, n=44)
    f.stroke(M1[:4], HAIR[4], .5); f.stroke(M2[:4], HAIR[4], .5); q = K((-11, -70))[0]; f.orb(q[0], q[1], 4., 3.3, SKIN, .26, line=SKIN[0])
    if p['lit'] > .05:
        for L in (M1, M2): x, y = L[-1]; f.glow(tongue(x, y + 1.6, 7.6 * p['lit'], 2.4, 1.2 * math.sin(tau * 3 * t + x), t * 4) * 1.25, FIRE)
    p['mouth'] = K((-16, -63))[0]
    # near arm; what he holds goes in front of him
    arm((20 + 3 * pf, -57 - pf), p['er'], p['hr'], .08, 1)
    if p['can']: x, y, a = p['can']; q0, q3 = P(about((0, 0), a, (x, y))((-4, -12)))[0], K((-16, -62.6))[0]; L = [q0, (q0[0] - 3, (q0[1] + q3[1]) / 2 + 2), (q0[0] - 4, q3[1] + 1), (q3[0] - 5, q3[1] - .6), q3]; m, _, u, d = tube(L, (1.5, 1.5), 50); f.part(m, CREAM, .9 - .2 * d); f.flat(m & (np.floor(u * 13) % 2 == 0), HAIR[2])
    for x, y, a, front in p['to']:
        if front: torch(f, *(at((x, y)) if front == 1 else (CX + x, GROUND + y)), a, t)
    hand(p['el'], p['hl'], p['open_'][0], -.02); hand(p['er'], p['hr'], p['open_'][1], .12)
    f.p = p; return f
def shower(u):                                                     # where a torch is along the round trip: up from the near hand, over his head, down to the far one, and back under his chin
    u %= 1
    if u < .62: k = u / .62; return (33 - 66 * k, -58 - 4 * 47 * k * (1 - k), -1.2 - (tau + 1.) * k, 0)
    if u < .74: k = (u - .62) / .12; return (-33 + 3 * k, -58 + 10 * k, -2.2 - .5 * k, 1)
    if u < .90: k = (u - .74) / .16; return (-30 + 58 * k, -48 + 9 * k * (1 - k) - 7 * math.sin(k * math.pi), -2.7 - 2. * k, 1)
    k = (u - .90) / .10; return (28 + 5 * k, -48 - 10 * k, -4.7 - 2.78 * k, 1)
def hands(t):                                                      # each hand goes with the torch it has, and comes back empty for the next
    a, b = (3 * (t - .62)) % 1, (3 * (t - .90)) % 1; ka = a / .36 if a < .36 else 1 - ease((a - .36) / .64); kb = b / .30 if b < .30 else 1 - ease((b - .30) / .70)
    return dict(hl=(-33 + 3 * ka, -58 + 10 * ka), el=(-35 + 2 * ka, -42 + 2 * ka), hr=(28 + 5 * kb, -48 - 10 * kb), er=(35 + kb, -39 - 3 * kb), open_=(int(a > .5), int(b > .45)))
def idle(i):
    t, b, l, l2, l3 = sway(i); T = tuple(shower(t + k / 3) for k in range(3)); d = math.sin(tau * 3 * t - .6); up = max(T, key=lambda q: -q[1])
    return figure(**{**hands(t), 't': t, 'to': T, 'sq': 1 + .012 * d, 'puff': .10 * b, 'lean': .8 * l, 'head': (-.5 * l + up[0] * .02, .5 * d, -up[0] * .0022), 'look': (up[0] * .045 - .2, -.9), 'eyes': {13: .5, 14: .1, 15: .6}.get(i, 1.), 'brow': .2, 'stache': .9 * l3 + .5 * d, 'tuft': 1.6 * l3, 'k1': (17 + .8 * d, -15 + .5 * d), 'k2': (-14 - .8 * d, -15 + .5 * d), 'f1': (12, 2.4 * min(0, math.sin(tau * 3 * t + 1))), 'jaw': .3})
AT = steps(BASE, None, dict(x=2, lean=3, sq=.97, to=((-32, -53, -2., 1), (35, -54, -1.1, 1), (14, -92, -3.4, 0)), hl=(-31, -51), el=(-34, -39), hr=(34, -51), er=(36, -38), look=(.6, -.9), stache=1, k1=(18, -14), k2=(-15, -14)), dict(x=6, lean=9, sq=.95, puff=.6, to=((-31, -64, -.5, 1), (39, -52, -1.0, 1), (41, -49, -.45, 1)), hl=(-34, -61), el=(-36, -44), hr=(38, -50), er=(38, -36), look=(-1.2, 0), jaw=0., cheek=.4, brow=.7, head=(1, 0, .06), stache=-2), dict(x=10, lean=15, sq=.93, puff=1.4, glow=.45, to=((-33, -60, -.4, 1), (41, -46, -.8, 1), (43, -42, -.25, 1)), hl=(-37, -57), el=(-38, -41), hr=(40, -44), er=(38, -32), cheek=1.15, eyes=1.1, brow=1.1, head=(3, 1, .14), stache=-3, tuft=2, f2=(-13, -3)),
    dict(x=-10, lean=-9, sq=1.04, puff=1.2, glow=.7, to=((-41, -49, -1.4, 1), (43, -56, -.9, 1), (46, -52, -.4, 1)), hl=(-40, -45), el=(-32, -35), hr=(43, -54), er=(37, -42), cheek=1.25, head=(-2, 0, .02), stache=4, tuft=-3, f1=(18, -4), f2=(-20, -2), k1=(20, -16), k2=(-20, -14)), dict(x=-22, lean=-18, sq=.92, wide=1.03, puff=-.3, glow=0., to=((-40, -42, -1.45, 1), (45, -52, -1.1, 1), (47, -47, -.6, 1)), hl=(-39, -38), el=(-29, -34), hr=(44, -49), er=(36, -40), cheek=0., jaw=1.5, brow=1.3, head=(-4, 1, -.04), stache=7, tuft=-6, f1=(22, 0), f2=(-22, 0), k1=(22, -15), k2=(-24, -13)), dict(x=-22, lean=-16, sq=.94, puff=-.5, jaw=1.4, stache=5, tuft=-4),
    dict(x=-15, lean=-6, sq=.97, wide=1., puff=-.5, jaw=.6, to=((-36, -48, -1.8, 1), (38, -50, -1.2, 1), (39, -45, -.8, 1)), hl=(-35, -45), el=(-33, -34), hr=(37, -48), er=(36, -36), head=(-1, 1, -.02), brow=.2, eyes=.8, stache=-3, tuft=2, f1=(17, 0), f2=(-17, -2), k1=(20, -14), k2=(-19, -14)), dict(x=-7, lean=-1, sq=.96, puff=0., jaw=.3, to=((-31, -51, -2.4, 1), (33, -54, -1.2, 1), (26, -82, -2.6, 0)), hl=(-31, -49), el=(-34, -40), hr=(33, -53), er=(36, -40), eyes=1., look=(.4, -.9), head=(0, 1, 0.), stache=1, tuft=-1, f1=(13, 0), f2=(-13, 0), k1=(18, -14), k2=(-15, -14)), dict(x=-1, lean=0, sq=1., to=tuple(shower(-1 / 16 + k / 3) for k in range(3)), stache=.4, tuft=0, **hands(-1 / 16), look=(0, -.9), brow=.2, f1=(12, 0), f2=(-11, 0), k1=(17, -15), k2=(-14, -15)))
def attack(i):
    if i == 0: return idle(0)
    f = figure(**{**AT[i], 't': i / 10}); x, y = f.p['mouth']; out = ~f.solid
    if i == 3: sparks(f, [(x - 9 + 14 * math.cos(j * 1.25), y - 4 + 12 * math.sin(j * 1.25), 1.2) for j in range(5)])
    if i in (5, 6):
        k = 1. if i == 5 else .82; f.glow(np.maximum(jet(x - 3, y, 3.10, 78 * k, 27 * k, i * .31, heat=1.3, root=.18), jet(x - 3, y, 3.0, 62 * k, 17 * k, i * .47 + 2, heat=1.1, root=.2)) * out, FIRE); f.glow(blast(x - 72 * k, y + 5, 27 * k, 1.1 * k, 4 + i) * out, FIRE)
        sparks(f, [(x - 70 * k + (30 + 8 * (j % 3)) * math.cos(j * .74 + i), min(GROUND - 1, y + 6 + (28 + 6 * (j % 3)) * math.sin(j * .74 + i)), 1.6 if j % 2 else 1.) for j in range(12)])
        if i == 6: f.smoke([(x - 26 - 9 * j, y - 21 - 4 * math.sin(j * 1.4), 7.4 - .5 * j, .95) for j in range(6)], CREAM[:3], seed=4)
    if i == 7: f.smoke([(x - 9 - 6 * j, y - 4 - 4.6 * j + 2 * math.sin(j * 2), 6.4 - .6 * j, 1.05) for j in range(6)], CREAM[:3], seed=2); sparks(f, [(x - 40 + 44 * math.cos(j * 1.9), GROUND - 3 - (j * 7) % 22, .9) for j in range(7)])
    return f
CT = steps(BASE, None, dict(sq=1.03, to=((-28, -88, -2.6, 0), (4, -110, -4.4, 0), (33, -90, -.4, 0)), hl=(-34, -68), el=(-37, -50), hr=(35, -70), er=(38, -50), open_=(1, 1), look=(0, -1.2), jaw=.5, stache=-1), dict(sq=.98, to=((-26, -118, -4.1, 0), (31, -118, -2.0, 0)), hl=(-37, -40), el=(-36, -44), hr=(22, -36), er=(36, -44), open_=(1, 1), look=(-1.1, .6), can=(-30, -26, -.2), head=(0, 1, -.04), stache=1), dict(sq=1., to=(), can=(-31, -40, -.08), hl=(-42, -41), el=(-37, -34), hr=(13, -35), er=(33, -33), open_=(0, 0), sip=1., jaw=0., cheek=.35, look=(-1., .9), head=(-1, 0, -.02), brow=0.), dict(puff=.35, glow=.30, cheek=.15, eyes=.8), dict(puff=.7, glow=.58, cheek=.4, eyes=.55, sq=1.01, stache=-1, hr=(15, -38)), dict(puff=1.1, glow=.82, cheek=.2, eyes=.9, sq=1.02, stache=1), dict(puff=1.6, glow=1.05, cheek=.8, eyes=1.15, brow=-1., sq=1.04, look=(-.6, -.4), stache=-3, tuft=3, hr=(18, -40), er=(37, -36)),
    dict(puff=.5, glow=.6, sip=0., jaw=1.1, cheek=0., eyes=.3, sq=.97, can=(-34, -18, -.5), hl=(-43, -22), el=(-37, -30), head=(1, 1, .16), stache=3, tuft=-3, brow=-.6), dict(puff=.25, glow=.25, can=None, to=((-24, -108, -1.4, 0), (4, -116, -3., 0), (32, -100, -.6, 0)), jaw=.4, eyes=1.1, sq=1.02, hl=(-33, -70), el=(-37, -50), hr=(34, -72), er=(38, -50), open_=(1, 1), look=(0, -1.2), head=(0, 0, .06), stache=-1, tuft=1, brow=.4), dict(puff=.1, glow=0., sq=.98, to=tuple(shower(-1 / 20 + k / 3) for k in range(3)), **hands(-1 / 20), look=(0, -.9), jaw=.3, head=(0, 1, 0.), stache=1, tuft=0, brow=.2), None)
def cast(i):
    if i in (0, 11): return idle(0)
    f = figure(**{**CT[i], 't': i / 12}); k = {4: .3, 5: .6, 6: .85, 7: 1.1, 8: .6}.get(i, 0.); out = ~f.solid
    if k:
        f.glow(np.maximum.reduce([tongue(CX + u, GROUND + .5, h * k, 9.5, 5 * math.sin(j * 2 + i), (i * .19 + j * .3) % 1, 1.5) for j, (u, h) in enumerate(((-40, 34), (-29, 62), (-15, 88), (4, 100), (22, 92), (35, 66), (46, 36)))]) * (.40 + .24 * k) * out * (Y < GROUND), FIRE); sparks(f, [(CX + (38 + 8 * (j % 3)) * math.cos(j * 1.9 + i * .5), GROUND - 10 - (j * 29 + i * 9) % 96, 1.5 if j % 2 else 1.) for j in range(11)])
    if i == 8: x, y = f.p['mouth']; f.glow(np.maximum(blast(x - 8, y - 5, 13, 1.1, 3), tongue(x - 10, y, 30, 8, -7, .2) * 1.1), FIRE)      # con perdón
    return f
HT = steps(BASE, dict(x=7, lean=13, sq=.96, to=((-40, -84, -2.4, 0), (8, -112, -1., 0), (45, -76, -.2, 0)), hl=(-38, -66), el=(-36, -48), hr=(43, -58), er=(41, -40), open_=(1, 1), head=(3, -1, .22), jaw=1., eyes=.2, brow=-1.2, look=(0, 0), stache=-6, tuft=5, puff=-.4, f2=(-15, -5)), dict(x=11, lean=17, sq=.93, to=((-46, -96, -3.6, 0), (6, -118, -2., 0), (50, -86, .6, 0)), hl=(-39, -72), hr=(46, -62), head=(4, 0, .30), stache=-8, tuft=7, jaw=1.1, f2=(-12, -8), f1=(14, 0)), dict(x=9, lean=8, sq=.95, to=((-40, -98, -5., 0), (8, -118, -3.4, 0), (46, -90, 1.4, 0)), hl=(-37, -64), hr=(42, -62), er=(40, -42), head=(1, 1, .08), jaw=.5, eyes=.9, look=(.2, -1.2), stache=2, tuft=-2, puff=0., f2=(-11, 0)), dict(x=6, lean=3, sq=.97, to=((-36, -84, -6.4, 0), (8, -108, -4.8, 0), (40, -76, 2.2, 0)), hl=(-34, -66), el=(-36, -46), hr=(37, -66), er=(38, -46), head=(0, 1, 0.), jaw=.3, brow=.4, stache=1, tuft=1, f1=(12, 0)), dict(x=3, lean=1, sq=.98, to=((-32, -62, -2.6 - tau, 1), (10, -98, -6.2, 0), (34, -60, -1.3, 1)), hl=(-32, -58), el=(-35, -42), hr=(33, -58), er=(36, -42), open_=(0, 0), stache=-1, tuft=0), dict(x=1, lean=0, sq=1., to=tuple(shower(-1 / 14 + k / 3) for k in range(3)), stache=0, brow=.3, **hands(-1 / 14)), None)
def hurt(i): return idle(0) if i == 6 else figure(**{**HT[i], 't': i / 7})
DT = steps(BASE, dict(HT[0]), dict(HT[1]), dict(x=9, lean=8, sq=.95, to=((-42, -112, -5., 0), (46, -108, 1.4, 0)), hl=(-37, -58), hr=(40, -54), er=(40, -40), head=(1, 1, .06), jaw=.5, eyes=.9, look=(-.6, .8), stache=2, tuft=-2, puff=.2, glow=.3, f2=(-11, 0)), dict(x=8, lean=4, sq=.98, to=(), hl=(-34, -44), el=(-37, -48), hr=(24, -38), er=(38, -42), open_=(1, 0), jaw=0., cheek=.5, eyes=1.15, brow=-1.2, look=(-.4, 1.2), puff=.8, glow=.62, stache=-2), dict(x=8, lean=3, sq=1.04, puff=1.5, glow=.95, cheek=1.2, hl=(-42, -52), el=(-42, -46), hr=(42, -52), er=(44, -44), open_=(1, 1), head=(0, -1, .04), stache=-6, tuft=5, look=(0, 0)), dict(x=7, sq=1.07, puff=2., glow=1.2, cheek=1.6, stache=-8, tuft=7, eyes=1.25), dict(x=9, lean=9, sq=.95, puff=.4, glow=.5, cheek=0., jaw=1.5, eyes=.12, hl=(-38, -34), el=(-37, -40), hr=(38, -34), er=(39, -40), head=(1, 0, .22), stache=6, tuft=-3, lit=.6),
    dict(x=8, lean=2, sq=.74, wide=1.06, puff=-.7, glow=.2, jaw=1., head=(-1, 2, .04), hl=(-40, -18), el=(-36, -34), hr=(42, -18), er=(40, -34), open_=(0, 0), eyes=.5, stache=5, tuft=-1, lit=.35, brow=-1., k1=(20, -13), k2=(-17, -13)), dict(x=7, lean=-2, sq=.50, wide=1.14, puff=-1.5, glow=.05, jaw=.6, head=(-3, 8, -.10), hl=(-46, -5), el=(-36, -22), hr=(48, -5), er=(38, -22), stache=7, eyes=.35, lit=.15, to=((-50, -70, -4., 0),), k1=(24, -12), k2=(-20, -12), f1=(20, 0), f2=(-18, 0)), dict(sq=.36, wide=1.2, puff=-2., glow=0., head=(-5, 18, -.16), jaw=.3, eyes=.12, stache=6, lit=0., to=((-62, -3.6, -3.14, 2), (60, -70, -2., 0)), el=(-36, -12), er=(38, -12), hl=(-50, -5), hr=(52, -5)), dict(sq=.33, head=(-5, 24, -.10), jaw=0., stache=8, to=((-62, -3.6, -3.14, 2), (70, -3.6, 0., 2))), dict(sq=.32, head=(-5, 26, -.10)))
def death(i):
    f = figure(**{**DT[min(i, len(DT) - 1)], 't': i / 17}); x, y = f.p['mouth']
    if i in (4, 5): sparks(f, [(CX + 8 + (42 + 6 * (j % 2)) * math.cos(j * .9 + i), GROUND - 46 + 38 * math.sin(j * .9 + i), 1.4) for j in range(8)])
    if i in (6, 7, 8): k = {6: 1., 7: .75, 8: .45}[i]; f.smoke([(x - 9 - (6 + 2 * (i - 6)) * j - 8 * (i - 6), y - 4 - 4.4 * j - 5 * (i - 6) + 3 * math.sin(j * 1.8), (9 - .7 * j) * k, 1.05) for j in range(7)], CREAM[:3], seed=i); f.glow(jet(x - 2, y, 3.35, 26 * k, 9 * k, .3, heat=1.) * (~f.solid) * (i == 6), FIRE)
    if i == 9: dust(f, CX - 50, GROUND - 1, 5, 12, .6, 3)
    f.gone = {11: .10, 12: .27, 13: .47, 14: .68, 15: .90, 16: 9}.get(i, 0); return f
CLIPS = dict(idle=(idle, 24), attack=(attack, 10), cast=(cast, 12), hurt=(hurt, 7), death=(death, 17)); STRIKES = dict(attack=[5]); VOICE, LIGHT, BITS = 'imp', FIRE, WOOD
