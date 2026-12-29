"""Sabandija Coronada: queen of everything that crawls out of the drain. Ruff, crown, lashes, and a plunger for a sceptre."""
import kit; CANVAS = (270, 156, 160, 136); kit.canvas(*CANVAS)
from kit import *
CHIT = ramp('150912', '36141e', '642426', '98462e', 'cf8046', 'ffd8a0'); BELLY = ramp('361a22', '80503a', 'bd8850', 'e8c484', 'fdeebe'); ERM = ramp('44466a', '9096b8', 'd4d8e6', 'ffffff'); GOLD = ramp('4e2210', 'a8661c', 'eab03a', 'ffe680', 'fffbdc'); RUB = ramp('2c0a1a', '7a1430', 'c42c3c', 'f0685a', 'ffb49c'); WOOD = ramp('3a2220', '86583a', 'c8945a', 'f0cc90'); ROYAL = ramp('1e1040', '4a2488', '8248c4', 'c090ee'); PLUG = ramp('14141f', '3a3e50', '767e92', 'c0c8d2'); LIT = ramp('0c3a48', '168a98', '46e0d8', 'd0fff4', 'ffffff')
PALETTE = CHIT + BELLY + ERM + GOLD + RUB + WOOD + ROYAL + PLUG
#  b: move and turn of the body about her hips; head: where it goes from the neck, and its turn; a1, a2 (near and far arm), m1, m2 (the middle ones), l1, l2 (the ones she walks on): elbow or knee, and hand or foot; pole: the turn of the sceptre; wing: how open the wing cases are; train: how their tips drag; lid: her eyelids; jaw; ant: antennae (bend, lift)
BASE = dict(b=(0., 3., 0.), head=(0., 0., 0.), a1=((-22., -48.), (-28., -44.)), a2=((-18., -62.), (-13., -51.)), m1=((-9., -35.), (-1., -41.)), m2=((-19., -36.), (-12., -40.)), l1=((-8., -17.), (-6., 0.)), l2=((14., -17.), (13., 0.)), pole=.04, wing=0., train=0., lid=.5, eyes=.85, jaw=.15, ant=(0., 0.), breath=0., look=0., bugs=(), plug=0., crown=(0., 0., 0.), stuck=(), t=0.)
def figure(**kw):
    p = dict(BASE); p.update(kw); f = Fig(); bx, by, br = p['b']; S = lambda *L: [(CX + q[0], min(GROUND + .4, GROUND + q[1])) + tuple(q[2:]) for q in L]; B = about((4, -26), br, (bx, by)); Q = lambda *L: S(*[B(q) for q in L]); wg, tr, bre = p['wing'], p['train'], p['breath']
    def limb_(root, K, lo, foot=False, hand=False):                # thigh like a drumstick, shin with thorns, and a hook
        a = Q(root)[0]; k, h = S(*K); d = math.atan2(k[1] - a[1], k[0] - a[0]); n = (-math.sin(d), math.cos(d)); m = ((a[0] * .45 + k[0] * .55), (a[1] * .45 + k[1] * .55))
        f.form([(a[0] - n[0] * 2.6, a[1] - n[1] * 2.6), (m[0] - n[0] * 3.6, m[1] - n[1] * 3.6), (k[0] - n[0] * 1.8, k[1] - n[1] * 1.8), (k[0] + math.cos(d) * 1.6, k[1] + math.sin(d) * 1.6), (k[0] + n[0] * 1.8, k[1] + n[1] * 1.8), (m[0] + n[0] * 3., m[1] + n[1] * 3.), (a[0] + n[0] * 2.6, a[1] + n[1] * 2.6)], CHIT, 3, lo)
        d = math.atan2(h[1] - k[1], h[0] - k[0]); c, s = math.cos(d), math.sin(d); L = math.hypot(h[0] - k[0], h[1] - k[1])
        for u, sd in ((.30, 1), (.58, 1), (.44, -1)): q = (k[0] + (h[0] - k[0]) * u, k[1] + (h[1] - k[1]) * u); f.slab([(q[0] - c * 1.3, q[1] - s * 1.3), (q[0] + c * 1.3, q[1] + s * 1.3), (q[0] + c * 2.6 - s * 4.2 * sd, q[1] + s * 2.6 + c * 4.2 * sd)], CHIT, .5 + lo)
        f.limb([k, ((k[0] + h[0]) / 2 - s * .8, (k[1] + h[1]) / 2 + c * .8), h], (1.9, 1.7, 1.1), CHIT, lo + .06, n=26)
        if foot: f.form([(h[0] + 2, h[1] - 2.8), (h[0] - 2, h[1] - 3), (h[0] - 7, h[1] - 1.4), (h[0] - 8, h[1] + .3), (h[0] + 2.4, h[1] + .3)], CHIT, 2, lo + .08)
        if hand:
            for g in (-.6, .1, .8): f.limb([h, (h[0] + math.cos(d + g) * 3, h[1] + math.sin(d + g) * 3), (h[0] + math.cos(d + g * .6) * 5, h[1] + math.sin(d + g * .6) * 5)], (1.2, 1., .5), CHIT, lo + .12, n=12, line=CHIT[0])
    # her retinue: what goes in front when she gives the order
    for x, y, k in p['bugs']:
        x, y = CX + x, GROUND + y
        for u in (-3, 0, 3): f.stroke([(x + u, y - 2), (x + u - 1.4 + 1.6 * math.sin(k * 6 + u), y - .4)], CHIT[2], .6, np.ones((H, W), bool))
        f.orb(x, y - 3.2, 5.4, 3., CHIT, .10); f.orb(x - 5, y - 3, 2.2, 1.9, CHIT, .2); f.stroke([(x - 1, y - 6), (x + 4.6, y - 3)], CHIT[1], .5); f.stroke([(x - 6, y - 4.4), (x - 9.6, y - 7), (x - 12, y - 6.4)], CHIT[3], .5, np.ones((H, W), bool))
    # antennae: longer than she is, and always a moment late
    nk = Q((-3, -68))[0]; hx_, hy_, hr = p['head']; hd = (nk[0] - 3 + hx_, nk[1] - 11 + hy_); c, s = math.cos(hr), math.sin(hr); K = lambda *L: [(hd[0] + q[0] * c - q[1] * s, hd[1] + q[0] * s + q[1] * c) + tuple(q[2:]) for q in L]; ab, al = p['ant']
    f.limb(K((2, -8), (-1, -18 - al), (8 + 3 * ab, -25 - 1.4 * al), (24 + 6 * ab, -24 - al), (37 + 9 * ab, -12 + 2 * ab)), (1.3, 1.1, .9, .7, .5), CHIT, .0, n=80)
    # behind her: the far wing case, and the train of ermine
    o = 15 * wg
    if wg > .08: f.form(Q((-2, -64), (-12 - o * .5, -62 - o), (-24 - o * 1.4, -46 - o * .9), (-30 - o * 1.5, -26 - o * .2, 1), (-18 - o * .8, -30), (-6, -44)), CHIT, 5, -.18, .1); f.stroke(Q((-4, -60), (-18 - o, -50 - o * .7), (-28 - o * 1.4, -29 - o * .2)), CHIT[3], .6)
    limb_((9, -28), p['l2'], -.16, foot=True); limb_((-7, -46), p['m2'], -.14); limb_((-9, -60), p['a2'], -.12, hand=True)
    # belly: a corset of plates that breathes
    w = 1 + .05 * bre; bl = [(-8, -64), (-14 * w, -55), (-17.5 * w, -44), (-17 * w, -33), (-11, -24), (-1, -19.6), (9, -21), (15, -30), (16, -44), (12, -58), (4, -66)]; m = f.form(Q(*bl), BELLY, 10, .02)
    for k, y in enumerate((-57, -49.6, -42, -34.6, -27.6)): xl = (-13, -16.6, -17.6, -16.6, -13)[k] * w; L = [(xl, y - 1), (xl * .5, y + 2.4), (2, y + 3), (14, y)]; f.stroke(Q(*L), BELLY[0], .9, m); f.stroke(Q(*[(x, z + 1.7) for x, z in L]), BELLY[4], .6, m)
    f.flat(m & (relief(m, 3) < .30) & (X > Q((4, 0))[0][0]), BELLY[1])
    # the sash of the order of the drain, with its plug
    z = f.form(Q((-10, -65), (-4, -66), (4, -55), (12, -43), (15.4, -36), (15, -29), (9, -36), (0, -48), (-7, -58)), ROYAL, 3, .14, cut=grow(m)); f.stroke(Q((-6, -64), (3, -51), (14, -34)), GOLD[2], .6, z)
    limb_((2, -26), p['l1'], .02, foot=True)
    # wing cases, the near one: glossy as varnish, edged in ermine. It is her cape and it is her back
    e = [(3, -67), (12, -67), (20 + o * .9, -58 - o * .7), (26 + o * 1.5, -42 - o * .7), (32 + o * 1.6 + 2 * tr, -20 - o * .2), (38 + o * 1.4 + 6 * tr, -2 - 2 * tr, 1), (22 + o * .8 + 4 * tr, -7), (14 + o * .4 + tr, -20), (11, -36), (8, -52)]
    f.form(Q(*[((x + 2.6 if 0 < k < 6 else x - 1), y + (2.4 if k in (5, 6) else 0)) + tuple(g) for k, (x, y, *g) in enumerate(e)]), ERM, 4, .10)
    c_ = f.form(Q(*[(x - (1.6 if 2 < k < 6 else 0), y - (3.6 if k in (5, 6) else 0)) + tuple(g) for k, (x, y, *g) in enumerate(e)]), CHIT, 8, .10, .08, 3)
    f.stroke(Q((11, -63), (16 + o * .5, -44 - o * .3), (21 + o + 2 * tr, -24), (31 + o * 1.3 + 5 * tr, -8)), CHIT[1], .9, c_); f.stroke(Q((13, -63), (19 + o * .6, -46 - o * .4), (24 + o + 2 * tr, -26), (32 + o * 1.3 + 5 * tr, -11)), CHIT[5], .7, c_)
    for a, b in (((13, -56), (22 + o, -44 - o * .5)), ((16 + o * .3, -44), (26 + o * 1.2, -30 - o * .3)), ((18 + o * .4, -34), (29 + o * 1.4 + tr, -18))): f.stroke(Q(a, ((a[0] + b[0]) / 2 + 1, (a[1] + b[1]) / 2 - 1.6), b), CHIT[2], .55, c_)
    for x, y in ((26.4 + o * 1.3, -47 - o * .7), (30 + o * 1.55 + tr, -34 - o * .4), (34 + o * 1.6 + 2 * tr, -20 - o * .2), (37.6 + o * 1.5 + 4 * tr, -8)): q = Q((x, y))[0]; f.flat(tube([(q[0] - .6, q[1] - 1), (q[0] + .4, q[1] + 1.6)], (.9, .5), 8)[0] & f.solid, CHIT[0])          # the little tails of the ermine
    f.form(Q((-1, -69), (8, -71), (15, -67), (17, -59), (11, -55), (3, -58)), CHIT, 5, .14, .1, 5); f.stroke(Q((3, -67), (9, -68), (14, -64)), CHIT[5], .7)                                     # shield of the shoulders
    limb_((-4, -45), p['m1'], .06, hand=True)
    q = Q((-3, -40))[0]; qx = q[0] + 3 * p['plug'] - 1; qy = q[1] + 9; f.stroke([Q((0, -47))[0], (qx, qy)], PLUG[3], .5); f.orb(qx, qy + 2, 3.6, 3., PLUG, .05); f.orb(qx, qy - .6, 1.6, 1.2, PLUG, .3)
    # the sceptre
    hn = S(p['stuck'] or p['a1'][1])[0]; a = p['pole']; cs, sn = math.cos(a), math.sin(a); V = lambda *L: [(hn[0] + u * cs - v * sn, hn[1] + u * sn + v * cs) + tuple(g) for u, v, *g in L]
    f.slab(V((-1.5, 36), (1.5, 36), (1.5, -24), (-1.5, -24)), WOOD, .8, .5); f.flat(tube(V((.0, 4), (.0, 5)), (2, 2), 6)[0] & f.solid, WOOD[1]); f.orb(*V((0, 36))[0][:2], 2.2, 2., GOLD, .1)
    f.form(V((-3, -22), (-4.4, -26), (-9.6, -30), (-11, -36, 1), (-6, -37.6), (0, -38), (6, -37.6), (11, -36, 1), (9.6, -30), (4.4, -26), (3, -22)), RUB, 6, .06); f.form(V((-11, -35.6), (-5, -38.6), (0, -39.4), (5, -38.6), (11, -35.6), (5, -34), (0, -33.6), (-5, -34)), RUB, 2, .2); f.flat(ring(V((-7.6, -36), (0, -38), (7.6, -36), (0, -35))), RUB[0]); f.stroke(V((-6.6, -31), (-4, -28)), RUB[4], .7)
    f.form(V((-3.4, -20), (3.4, -20), (3.8, -23.4), (-3.8, -23.4)), GOLD, 2, .1)
    limb_((-5, -59), p['a1'], .10); q = S(p['a1'][1])[0]; f.form([(q[0] - 3, q[1] - 3), (q[0] + 2.6, q[1] - 3.4), (q[0] + 3.4, q[1] + 2.4), (q[0] - 2.4, q[1] + 3)], CHIT, 2, .2); f.stroke([(q[0] - 3, q[1] - .6), (q[0] + 2, q[1] - 1)], CHIT[1], .5); f.stroke([(q[0] - 2.6, q[1] + 1.2), (q[0] + 2.4, q[1] + .8)], CHIT[1], .5)
    # ruff: a wheel of starched pleats
    rr = br * .55 + hr * .35 - .12; ca, sa = math.cos(rr), math.sin(rr); R = lambda u, v: (nk[0] - .5 + u * ca - v * sa, nk[1] + .4 + u * sa + v * ca); out = []
    for k in range(26): an = tau * k / 26; q = 1 if k % 2 else .86; out.append(R(16.5 * q * math.cos(an), 6.8 * q * math.sin(an)) + (1,))
    m = f.form(out, ERM, 4, .10); [f.stroke([R(5 * math.cos(tau * (k + .5) / 13), 1.6 * math.sin(tau * (k + .5) / 13)), R(15 * math.cos(tau * (k + .5) / 13), 5.8 * math.sin(tau * (k + .5) / 13))], ERM[1], .55, m) for k in range(13)]
    # head
    j = p['jaw'] * 4; f.limb(K((-5, -8), (-13, -16 - al), (-24 + 3 * ab, -22 - 1.6 * al), (-39 + 5 * ab, -18 - 2 * al), (-47 + 8 * ab, -5 + ab * 3)), (1.3, 1.1, .9, .7, .5), CHIT, .16, n=80)
    for x, sg in ((-1.4, 1), (-8, -1)): f.form(K((x - 2 + sg * j * .4, 6), (x + 2.6 + sg * j * .4, 6), (x + 2.6 + sg * (2 + j), 10), (x + sg * (1 + j * .8), 14.6 + j * .3), (x - sg * 2.4 + sg * j * .5, 15.4 + j * .3, 1), (x - 1 + sg * j * .6, 10)), CHIT, 2, .22 if sg < 0 else .10)
    h = f.form(K((-9, -9), (-2, -12), (6, -10.4), (10.6, -3), (9, 4), (3, 9), (-5, 10), (-11, 5), (-12.4, -2)), CHIT, 8, .08, .1, 2); f.form(K((-9, 5), (-4, 3.4), (1.6, 4.6), (2, 8), (-4, 10.6), (-9, 9)), BELLY, 2, .12)
    f.stroke(K((-7, 8.4 - j * .2), (-3.4, 7.2), (.4, 8.2)), RUB[1], .7)
    lk, ey, ld = p['look'], p['eyes'], p['lid']
    for x, w_, sg in ((-7.6, 3.6, -1), (2.2, 4.6, 1)):
        q = K((x, -1.6))[0]; f.flat((np.hypot((X - q[0]) / (w_ + 1.1), (Y - q[1]) / 5.) < 1) & h, CHIT[0]); f.eye(q[0], q[1] + .2, w_, 4.2, LIT, ey, .10 * sg, CHIT[0], look=(-1.2 + lk, .8), cut=h)
        if ey > .3: f.flat((np.hypot((X - q[0] + 1.2 - lk) / 1.2, (Y - q[1] - .9) / 1.9) < 1) & h, CHIT[0])
        y = -6.4 + 5.4 * ld; f.form(K((x - w_ - 1.2, -4 + 2 * ld), (x, -7.4), (x + w_ + 1.2, -4 + 2 * ld), (x + w_ + .8, y + 1.4), (x, y + .4), (x - w_ - .8, y + 1.4)), ROYAL, 2, .18)          # painted lids, always half shut
        for u in (0, 1.8): a_ = K((x + sg * (w_ + .2) - sg * u, y + .8 - u * .5))[0]; e_ = K((x + sg * (w_ + 3.8) - sg * u * .7, y - 2.2 - u * .9))[0]; f.stroke([a_, e_], CHIT[0], .55, np.ones((H, W), bool))
    q = K((5, 4.4))[0]; f.flat(np.hypot(X - q[0], Y - q[1]) < .8, CHIT[0])                                                                                                                      # the beauty spot
    # the crown: it is a little big for her
    cw = about((0, -9), p['crown'][2], p['crown'][:2]); W_ = lambda *L: [(x, min(GROUND + .4, y)) + tuple(g) for x, y, *g in K(*[cw(q) for q in L])]
    f.form(W_((-8, -10.4), (-10.4, -18, 1), (-6.4, -14.8), (-4.4, -20.6, 1), (-.6, -15), (2.6, -21, 1), (4.6, -14.6), (9.6, -17.4, 1), (7.4, -9.6), (0, -8)), GOLD, 3, .08); f.stroke(W_((-8, -11.2), (-1, -9.6), (7.4, -10.6)), GOLD[1], .7); f.stroke(W_((-7.6, -13.2), (-1, -11.8), (7.4, -12.6)), GOLD[4], .5)
    for x, y in ((-10.4, -18.4), (-4.4, -21.2), (2.6, -21.6), (9.6, -18)): f.orb(*W_((x, y))[0][:2], 1.4, 1.4, ROYAL if x in (-4.4, 9.6) else RUB, .2)
    f.orb(*W_((-1, -13))[0][:2], 1.9, 1.8, ROYAL, .2)
    f.p = p; return f
def idle(i):
    t, b, l, l2, l3 = sway(i); tp = max(0, math.sin(tau * 4 * t)) if .56 < t < .93 else 0; look = min(1, max(0, 7 * (t - .5))) * (t < .96)          # she breathes with her corset, looks you up and down, and taps the floor with the sceptre
    return figure(b=(.5 * l, 3 + .7 * b, .02 * l), head=(-.4 * l2, -.4 * b, -.03 * l2 - .10 * look), breath=b, wing=.05 + .05 * l2, train=.35 * l3, ant=(.8 * l3, 1.6 * l2), a1=((-22 - .3 * l, -48 + .8 * l - tp), (-28, -44 - 2.6 * tp)), pole=.04 + .02 * l, m1=((-9, -35 + .7 * b), (-1, -41 + .7 * b)), m2=((-19, -36 + .7 * b), (-12, -40 + .7 * b)), a2=((-18, -62 + .6 * l), (-13, -51 + .6 * l)), plug=.35 * l3, lid={7: .8, 8: 1., 9: .8}.get(i, .5 + .12 * look), eyes={8: .1}.get(i, .85), look=-.6 * look, jaw=.15 + .2 * max(0, math.sin(tau * 2 * t)))
AT = steps(BASE, None,
    dict(b=(4, 4, .08), head=(1, 0, .06), a1=((-19, -47), (-25, -50)), pole=-.25, lid=.35, wing=.15, ant=(.6, 3), l1=((-6, -17), (-6, 0)), l2=((17, -16), (15, 0)), jaw=.3),
    dict(b=(9, 7, .20), head=(2, 1, .10), a1=((-4, -42), (-15, -40)), pole=-.95, lid=.15, eyes=1., wing=.45, ant=(1.4, 5), l1=((-6, -15), (-6, 0)), l2=((22, -14), (20, 0)), m1=((-4, -30), (4, -37)), m2=((-14, -32), (-8, -37)), a2=((-12, -58), (-9, -47)), train=.4, plug=.8),
    dict(b=(14, 9, .30), head=(3, 2, .12), a1=((10, -34), (1, -30)), pole=-1.52, lid=.05, eyes=1.1, wing=.8, ant=(2, 6), l1=((-5, -13), (-5, 0)), l2=((27, -13), (25, 0)), m1=((0, -28), (7, -35)), jaw=.8, train=.7),
    dict(b=(-22, 10, -1.0), head=(-7, 7, .0), a1=((-50, -14), (-61, -27)), pole=-1.62, wing=.55, train=1.2, ant=(3.4, 4), l1=((-13, -21), (-2, 0)), l2=((2, -22), (14, 0)), m1=((-45, -9), (-53, 0)), m2=((-36, -9), (-27, 0)), a2=((-63, -13), (-73, 0)), jaw=1., plug=-1.5),
    dict(b=(-38, 9, -.96), head=(-8, 6, -.06), a1=((-67, -18), (-77, -30)), pole=-1.56, wing=.9, train=.8, ant=(4., 1), l1=((-26, -21), (-12, 0)), l2=((-13, -20), (1, 0)), m1=((-58, -10), (-62, 0)), m2=((-51, -10), (-45, 0)), a2=((-78, -12), (-84, 0)), jaw=1.3, plug=1.8),
    dict(b=(-36, 9, -.90), head=(-7, 5, -.02), a1=((-65, -20), (-75, -33)), pole=-1.42, wing=.5, train=.3, ant=(-1., 3), jaw=.7, plug=.6),
    dict(b=(-25, 5, -.36), head=(-3, 2, .02), a1=((-49, -40), (-52, -38)), pole=-.80, wing=.3, train=-.8, ant=(-1.6, 1), l1=((-32, -18), (-28, 0)), l2=((-10, -17), (-8, 0)), m1=((-39, -28), (-34, -35)), m2=((-49, -30), (-42, -36)), a2=((-49, -56), (-46, -46)), jaw=.3, lid=.3, eyes=.9, plug=-.8),
    dict(b=(-12, 3, -.02), head=(-1, 0, .0), a1=((-34, -48), (-40, -45)), pole=-.12, wing=.15, train=-.4, ant=(-.6, 2), l1=((-21, -20), (-20, -3)), l2=((3, -17), (2, 0)), m1=((-21, -35), (-13, -41)), m2=((-31, -36), (-24, -40)), a2=((-30, -62), (-25, -51)), lid=.5, jaw=.15, plug=.5),
    dict(b=(-3, 3, .02), head=(0, 0, .02), a1=((-24, -48), (-30, -44)), pole=.02, wing=.06, train=.1, ant=(.4, 0), l1=((-10, -17), (-8, 0)), l2=((12, -18), (11, -2)), m1=((-12, -35), (-4, -41)), m2=((-22, -36), (-15, -40)), a2=((-21, -62), (-16, -51)), plug=-.2))
def attack(i):
    f = idle(0) if i == 0 else figure(**AT[i])
    if i == 4: dust(f, CX + 14, GROUND - 1, 6, 16, .9, 4); [f.glow(tube([(CX + 8 + 5 * k, GROUND - 40 + 9 * k), (CX + 24 + 5 * k, GROUND - 41 + 9 * k), (CX + 42 + 3 * k, GROUND - 40 + 9 * k)], (.9, .6, .2), 24)[0] * .6 * (~f.solid), LIT) for k in range(3)]
    if i == 5:                                                     # the royal seal: it sticks, and it goes POP
        x, y = CX - 119, GROUND - 30; f.glow(blast(x - 2, y, 15, 1., 4, 1.25), LIT); [f.glow(np.where((np.abs(np.hypot((X - x) * 1.7, Y - y) - q) < 1.) & (X < x + 5), v, 0) * (~f.solid), LIT) for q, v in ((21, .7), (28, .4))]; dust(f, CX - 70, GROUND - 1, 7, 26, .9, 2)
    if i == 6: x, y = CX - 117, GROUND - 40; [f.glow(np.where((np.abs(np.hypot((X - x) * 1.7, Y - y) - q) < .8) & (X < x + 3), v, 0) * (~f.solid), LIT) for q, v in ((30, .5), (38, .25))]; dust(f, CX - 70, GROUND - 2, 7, 30, .6, 2)
    return f
def march(k): return tuple((62 - 21 * k + 17 * n, -(1.6 if (k + n) % 2 else 0), k * 1.3 + n) for n in range(5) if -98 < 62 - 21 * k + 17 * n < 74)
UPS = dict(a1=((-25, -58), (-30, -70)), pole=.10, a2=((-24, -55), (-43, -58)), m1=((-13, -33), (-6, -42)), m2=((-21, -34), (-14, -41)))
CT = steps(BASE, None,
    dict(b=(1, 4, .05), head=(1, 1, .04), lid=.9, eyes=.4, breath=-1, wing=.05, a1=((-20, -46), (-27, -42)), ant=(-.4, -1)),
    dict(b=(2, 6, .10), head=(2, 1, .10), lid=1., eyes=.1, breath=-1.6, a1=((-16, -44), (-25, -38)), pole=-.05, a2=((-15, -56), (-12, -46)), ant=(-1, -2)),
    dict(b=(0, 2, .02), head=(-1, -1, -.06), lid=.2, eyes=1.1, breath=1., a1=((-24, -54), (-30, -58)), pole=.10, a2=((-22, -58), (-32, -50)), wing=.6, jaw=.8, ant=(1.6, 3), train=.4),
    dict(UPS, b=(-1, 0, -.05), head=(-2, -1, -.12), lid=.05, eyes=1.2, breath=1.6, wing=1.15, jaw=1.4, ant=(2.6, 4), train=.9, plug=.6),
    dict(b=(-1, 0, -.06), wing=1.05, jaw=1.2, a1=((-25, -58), (-30, -71)), ant=(1.6, 5), train=.4, plug=-.6),
    dict(b=(-1, 1, -.05), wing=1.12, jaw=1.4, a1=((-25, -57), (-30, -69)), a2=((-24, -54), (-44, -56)), ant=(2.2, 4), plug=.5),
    dict(b=(-1, 0, -.06), wing=1.05, jaw=1.1, a1=((-25, -58), (-30, -71)), ant=(1.4, 5), plug=-.4),
    dict(b=(0, 1, -.03), head=(-1, -1, -.10), wing=.85, jaw=.5, lid=.25, eyes=1.1, a1=((-25, -54), (-30, -63)), a2=((-22, -56), (-38, -55)), ant=(1, 3), train=0.),
    dict(b=(0, 2, .0), wing=.5, jaw=.2, lid=.4, eyes=1., a1=((-23, -50), (-29, -52)), pole=.06, a2=((-19, -60), (-22, -52)), m1=BASE['m1'], m2=BASE['m2'], ant=(.4, 1), breath=.6),
    dict(b=(0, 3.6, .02), head=(0, 0, -.04), wing=.15, a1=((-22, -48), (-28, -43)), pole=.04, a2=BASE['a2'], lid=.6, eyes=.85, ant=(-.4, 0), breath=0., train=-.2, plug=0.), None)
def cast(i):
    if i in (0, 11): return idle(0)
    f = figure(**{**CT[i], 'bugs': march(i - 3) if 4 <= i <= 10 else ()})
    if 4 <= i <= 8:
        k = (1., .95, 1., .85, .55)[i - 4]; x, y = CX - 26, GROUND - 107; g = (~f.solid) & (~f.lit); an = np.arctan2(Y - y, X - x); d = np.hypot(X - x, Y - y); f.glow(np.where((np.cos(an * 9 + i * .35) > .86) & (d > 15) & (d < 26 * k) & (Y > 4), .75 * k, 0) * g, LIT)
        sparks(f, [(CX + 40 * math.cos(n * 1.9 + i * .3), GROUND - 50 + 44 * math.sin(n * 1.9 + i * .3), 1.2 if (n + i) % 3 == 0 else .7) for n in range(8)], LIT)
    return f
HT = steps(BASE,
    dict(b=(8, 2, .30), head=(4, -1, .34), crown=(2, -7, .3), a1=((-20, -56), (-29, -60)), pole=.35, a2=((-18, -68), (-28, -74)), m1=((-8, -44), (-14, -52)), m2=((-16, -46), (-23, -53)), l1=((-6, -20), (-14, -8)), l2=((21, -17), (18, 0)), lid=.0, eyes=.2, jaw=1.4, wing=.6, ant=(-3, 5), breath=-1.5, plug=-2., train=-1.),
    dict(b=(14, 1, .42), head=(6, -1, .44), crown=(5, -14, .7), a1=((-15, -58), (-25, -65)), pole=.55, a2=((-12, -70), (-21, -79)), l1=((0, -21), (-8, -12)), l2=((27, -17), (24, 0)), wing=.8, ant=(-3.6, 7), plug=-2.6),
    dict(b=(13, 4, .16), head=(2, 0, .16), crown=(3, -9, -.3), a1=((-10, -50), (-18, -50)), pole=.25, a2=((-8, -64), (-14, -62)), m1=((0, -37), (-5, -44)), m2=((-9, -38), (-15, -44)), l1=((4, -17), (2, 0)), l2=((26, -16), (24, 0)), lid=.2, eyes=.6, jaw=.7, wing=.35, ant=(2, 1), plug=1.4, train=.8),
    dict(b=(9, 5, .02), head=(0, 1, -.04), crown=(0, 0, .12), a1=((-13, -47), (-19, -43)), pole=-.05, a2=((-9, -61), (-4, -50)), m1=((0, -34), (8, -40)), m2=((-10, -35), (-3, -39)), l1=((1, -16), (2, 0)), l2=((23, -16), (22, 0)), lid=.1, eyes=1., jaw=.3, wing=.15, ant=(1., 2), plug=-.8, breath=0., train=-.3),
    dict(b=(5, 4, .0), head=(0, 0, -.05), crown=(0, 0, -.06), a1=((-17, -48), (-23, -44)), pole=.02, a2=((-13, -62), (-8, -51)), m1=((-4, -35), (4, -41)), m2=((-14, -36), (-7, -40)), l1=((-4, -18), (-2, -3)), l2=((19, -17), (18, 0)), lid=.3, wing=.08, ant=(-.4, 1), plug=.4, train=0.),
    dict(b=(2, 3, .0), crown=(0, 0, 0), head=(0, 0, -.02), a1=((-20, -48), (-26, -44)), a2=((-16, -62), (-11, -51)), m1=((-7, -35), (1, -41)), m2=((-17, -36), (-10, -40)), l1=((-7, -17), (-5, 0)), l2=((16, -17), (15, -2)), lid=.5, eyes=.85, jaw=.15, wing=.05, ant=(.2, 0), plug=0.), None)
def hurt(i): return idle(0) if i == 6 else figure(**HT[i])
DT = steps(BASE, dict(HT[0]), dict(HT[1]),
    dict(b=(12, 3, .20), head=(3, 0, .20), crown=(4, -12, -.5), a1=((-9, -52), (-18, -54)), pole=.4, a2=((-6, -66), (-13, -70)), m1=((0, -39), (-6, -47)), m2=((-9, -40), (-15, -47)), l1=((4, -17), (2, 0)), l2=((25, -16), (23, 0)), lid=0., eyes=1.2, jaw=1.2, wing=.3, ant=(2, 1), plug=1.4, train=.6, breath=-1),
    dict(b=(8, 3, .55), head=(7, 1, .55), crown=(10, -14, -1.2), a1=((-14, -60), (-22, -70)), stuck=(-34, -66), pole=-.7, a2=((-3, -70), (-8, -82)), m1=((-9, -48), (-16, -57)), m2=((-14, -50), (-24, -55)), l1=((-6, -22), (-20, -14)), l2=((18, -20), (14, 0)), wing=.6, ant=(-2, 4), eyes=1.1, plug=-2),
    dict(b=(-6, 2, 1.15), head=(12, 6, 1.1), crown=(16, -10, -.5), a1=((8, -52), (3, -66)), stuck=(-48, -64), pole=-2.2, a2=((16, -56), (15, -71)), m1=((-7, -48), (-15, -60)), m2=((1, -52), (-5, -65)), l1=((-22, -40), (-34, -50)), l2=((-14, -44), (-22, -58)), wing=.9, ant=(-3, 2), eyes=.9, plug=-3, jaw=.9),
    dict(b=(-18, 5, 1.56), head=(14, 13, 1.5), crown=(5, -28, -.3), a1=((16, -38), (8, -47)), stuck=(-54, -40), pole=3.14, a2=((22, -40), (21, -54)), m1=((2, -39), (-7, -46)), m2=((9, -42), (6, -55)), l1=((-20, -37), (-31, -41)), l2=((-14, -38), (-18, -53)), wing=.55, ant=(-2, -3), eyes=.8, jaw=1.1, plug=-1.),
    dict(b=(-18, 6, 1.55), crown=(19, -29, -1.2), stuck=(-55, -39), pole=3.26, a1=((15, -37), (12, -49)), a2=((22, -40), (17, -52)), m1=((3, -39), (-1, -50)), m2=((9, -41), (2, -53)), l1=((-19, -37), (-26, -47)), l2=((-13, -39), (-23, -50)), wing=.25, eyes=.7, jaw=.5, plug=-1.6),
    dict(crown=(18, -32, -1.85), pole=3.06, stuck=(-54, -39), a1=((16, -38), (8, -47)), a2=((22, -40), (22, -54)), m1=((2, -39), (-7, -46)), m2=((9, -42), (7, -55)), l1=((-20, -37), (-31, -42)), l2=((-14, -39), (-17, -53)), eyes=.5, lid=.3, wing=.15, jaw=.3),
    dict(crown=(20, -33, -1.5), pole=3.18, stuck=(-54, -39), a1=((15, -36), (12, -46)), a2=((22, -38), (17, -49)), m1=((3, -37), (0, -47)), m2=((9, -39), (3, -50)), l1=((-19, -35), (-25, -44)), l2=((-13, -37), (-22, -47)), eyes=.35, lid=.6, wing=.08),
    dict(pole=3.14, a1=((14, -33), (9, -36)), a2=((21, -36), (15, -40)), m1=((2, -34), (-2, -39)), m2=((8, -37), (3, -43)), l1=((-20, -32), (-24, -36)), l2=((-14, -35), (-19, -40)), eyes=.2, lid=.9, ant=(-1, -5)), dict(eyes=.05, lid=1., a1=((13, -31), (8, -31)), l1=((-20, -30), (-23, -31)), l2=((-14, -33), (-18, -36))))
def death(i):
    f = figure(**DT[min(i, len(DT) - 1)])
    if i == 5: dust(f, CX, GROUND - 1, 9, 42, 1.1, 3)
    if i == 6: dust(f, CX, GROUND - 2, 9, 50, .75, 3)
    f.gone = {11: .10, 12: .27, 13: .47, 14: .68, 15: .90, 16: 9}.get(i, 0); return f
CLIPS = dict(idle=(idle, 24), attack=(attack, 10), cast=(cast, 12), hurt=(hurt, 7), death=(death, 17)); STRIKES = dict(attack=[5]); VOICE, LIGHT, BITS = 'ratking', LIT, CHIT
