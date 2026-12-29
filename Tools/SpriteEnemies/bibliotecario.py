"""El Último Lector: everybody else has gone to bed. He is on the last book there is, his beard for a bookmark, and somebody has made a noise."""
import kit; CANVAS = (360, 210, 214, 188); kit.canvas(*CANVAS)
from kit import *
HIDE = ramp('1c0a0e', '451a16', '7c3620', 'b4622e', 'dd9850', 'f8d492'); ROBE = ramp('0a1716', '16332c', '2a5a42', '4f8a56', '92bc78'); PAPER = ramp('40343c', '86766c', 'c2b08c', 'ead9ae', 'fbf2d2', 'ffffff'); SKIN = ramp('2c2236', '5e4e60', '988478', 'cdb898', 'f0e2c0'); PLUM = ramp('24102e', '4c2050', '82386c', 'c06488'); BLUE = ramp('10163a', '263a7a', '4a6cb8', '86acdc'); BRASS = ramp('3a2010', '8a5418', 'd49a30', 'fadc78')
LAMP = ramp('3c5a1c', '92b428', 'e6ea58', 'fbfcb8', 'ffffff')
PALETTE = HIDE + ROBE + PAPER + SKIN + PLUM + BLUE + BRASS
LEN = 42.
#  cr: how the armchair tips on its back foot; p1, p2: its paws; sit: 0 when he gets up; hip, ch, hd: hips, breast, head (x, y, tilt); look: where he is reading (-1 the beginning of the line, 1 its end; down)
#  bk: the spine of the book; aL, aR: where its two halves point; D: how much of its pages we see; turn: a page on its way; fh, nh: the hands (None: they hold the book), fe, ne: elbows; kind: 1 a finger that asks for silence
#  kf, ff, kn, fn: knees and feet; lamp: how the lamp hangs (x, y), lit
BASE = dict(x=0., y=0., lean=0., sq=1., cr=0., p1=0., p2=0., sit=1, seat=0., hip=(24., -52.), ch=(21., -90.), hd=(-1., -112., .10), look=(-.6, .5), lens=.85, brow=0., jaw=0., lid=0., specs=(0., 0., 0.), bk=(-34., -68.), aL=math.pi + .16, aR=-.16, D=(5., -19.), turn=-1., fh=None, nh=None, fe=(-6., -66.), ne=(41., -66.), kind=0,
            kf=(-26., -50.), ff=(-36., 0.), kn=(-34., -56.), fn=(-62., -26., .5), slip=0., lamp=(-41., -133.), lit=1., bw=0., t=0., glowp=.5, over=0, under=0)


def tome(f, pt, p):
    """The book, by its spine: each half with its cover, its thousand pages and what is written on them."""
    S = p['bk']; D = p['D']; th = 6.4
    def half(a, sg, lo):
        d = (math.cos(a), math.sin(a)); n = (-d[1] * sg, d[0] * sg); seen = n[0] * D[0] + n[1] * D[1] > 0; Q = lambda s, h=0., k=0.: pt((S[0] + d[0] * LEN * s + n[0] * h + D[0] * k, S[1] + d[1] * LEN * s + n[1] * h + D[1] * k)); us = np.linspace(0, 1, 9); bl = lambda s: 3.6 * math.sin(math.pi * min(1, s * 1.05) ** .55) * (.4 + .6 * (1 - s))
        ov = 1.05
        if seen:
            f.slab([Q(0, -th - 1.6), Q(ov, -th - 1.6), Q(ov, -th - 1.6, 1.08), Q(0, -th - 1.6, 1.08)], HIDE, .42 + lo); f.slab([Q(1, -th), Q(1, 0), Q(1, 0, 1), Q(1, -th, 1)], PAPER, .40 + lo)
            m = poly([Q(s, bl(s)) for s in us] + [Q(s, bl(s), 1) for s in us[::-1]]); f.part(m, PAPER, .80 + lo + (.10 * p['glowp']) - .10 * np.clip(1 - np.hypot(X - Q(0, 0, .5)[0], Y - Q(0, 0, .5)[1]) / 12, 0, 1) * 3)
            for j in range(6):
                k = .14 + j * .145; s0, s1 = (.16, .90 if j % 3 != 2 else .62) if sg < 0 else (.12, .88 if j != 5 else .5)
                if j < 2 and sg > 0: s1 = .60
                f.stroke([Q(s, bl(s), k) for s in np.linspace(s0, s1, 6)], PAPER[1], .45, m & ((X * .9 + Y * .4 + j * 7) % 9 > 1.4))
            if sg > 0: q = [Q(.68, bl(.7), .74), Q(.92, bl(.9), .74), Q(.92, bl(.9), .94), Q(.68, bl(.7), .94)]; f.slab(q, PLUM, .7, line=PAPER[2])          # the great capital the chapter begins with
        f.slab([Q(0, -th), Q(1, -th), *[Q(s, bl(s)) for s in us[::-1]]], PAPER, .58 + lo)
        for h in (.25, .5, .75): f.stroke([Q(s, -th + (th + bl(s)) * h) for s in np.linspace(.02, .98, 7)], PAPER[2 if h != .5 else 1], .42)
        if not seen:                                               # the cover, with its corners and its clasp
            m = f.slab([Q(0, -th), Q(ov, -th), Q(ov, -th, 1.06), Q(0, -th, 1.06)], HIDE, .60 + lo, .1, .1); f.stroke([Q(.12, -th, .14), Q(.93, -th, .14), Q(.93, -th, .90), Q(.12, -th, .90), Q(.12, -th, .14)], BRASS[2], .6, m, 80)
            for s, k in ((ov, 0), (ov, 1.06)): z = Q(s, -th, k); f.flat(m & (np.hypot(X - z[0], Y - z[1]) < 6.4), BRASS[2]); f.flat(m & (np.hypot(X - z[0], Y - z[1]) < 6.4) & (np.hypot(X - z[0], Y - z[1]) > 5.2), BRASS[1])
            z = Q(.54, -th, .52); f.flat(m & (np.abs(np.hypot(X - z[0], Y - z[1]) - 5.4) < .7), BRASS[3]); f.flat(m & (np.hypot((X - z[0]) / 1.4, Y - z[1]) < 2.2), BRASS[2])
        f.limb([Q(0, -th - 1.4), Q(.5, -th - 1.4), Q(ov, -th - 1.4)], (1.9, 1.7, 1.7), HIDE, .04 + lo, n=24)
        return Q
    pages = lambda a, sg: -math.sin(a) * sg * D[0] + math.cos(a) * sg * D[1] > 0          # what shows its pages lies under what shows its cover
    if pages(p['aL'], 1) and not pages(p['aR'], -1): QL = half(p['aL'], 1, .02); QR = half(p['aR'], -1, -.04)
    else: QR = half(p['aR'], -1, -.04); QL = half(p['aL'], 1, .02)
    z = QL(0, -th - 1); f.orb(z[0], z[1], 3., 3., HIDE, .06)
    if p['turn'] >= 0:                                             # a page goes by
        u = p['turn']; a = p['aR'] + (p['aL'] - 2 * math.pi - p['aR']) * u; d = (math.cos(a), math.sin(a)); c = math.sin(math.pi * u) * 9; Q = lambda s, k: pt((S[0] + d[0] * LEN * (.95 - .30 * math.sin(math.pi * u)) * s + c * math.sin(math.pi * s) * .8 * (-d[1]) * (1 if u < .5 else -1), S[1] - 2 + d[1] * LEN * (.95 - .30 * math.sin(math.pi * u)) * s + c * math.sin(math.pi * s) * .8 * d[0] * (1 if u < .5 else -1) + 0 * k)) if k == 0 else tuple(map(sum, zip(Q(s, 0), (D[0], D[1]))))
        us = np.linspace(0, 1, 8); m = poly([Q(s, 0) for s in us] + [Q(s, 1) for s in us[::-1]]); f.part(m, PAPER, .88 - .2 * u); [f.stroke([(Q(s, 0)[0] + D[0] * k, Q(s, 0)[1] + D[1] * k) for s in np.linspace(.15, .85, 5)], PAPER[2], .4, m) for k in (.25, .45, .65, .82)]
    return QL, QR


def figure(**kw):
    p = dict(BASE); p.update(kw); f = Fig(); at = bend(p['x'], p['y'], p['lean'], p['sq'], tall=150); t = p['t']; w = lambda k, a=1.5: a * math.sin(tau * (t - k)); tip = about((52, 0), p['cr']); C = lambda q: at(tip(q)); CP = lambda *L: [C(q) for q in L]; B = C if p['sit'] else at; P = lambda *L: [B(q) for q in L]; sk = p['seat']
    hx_, hy_ = p['hip']; cx, cy = p['ch']; hd = p['hd']; Z = 1.12; T = about((hd[0], hd[1]), hd[2]); K = lambda *L: P(*[T((hd[0] + q[0] * Z, hd[1] + q[1] * Z) + tuple(q[2:])) for q in L]); lt = p['lit']
    # --- the light of the lamp, that falls on the page and on nothing else
    lx, ly = p['lamp']; L0 = C((lx, ly + 5)); QS = B(p['bk']); QS = (QS[0] + 1, QS[1] - 14)
    if lt > .05:
        v = (Y - L0[1]) / max(8, QS[1] - L0[1]); mid = L0[0] + (QS[0] - L0[0]) * v; hw = 11 + 33 * v; f.glow(np.where((v > 0) & (v < 1.05) & (np.abs(X - mid) < hw), (.21 + .10 * (1 - np.abs(X - mid) / hw)) * lt * ((X + Y * 2).astype(int) % 4 == 0), 0), LAMP)
    # --- the books that he has finished: a pile, and one more that props up the chair
    def tomes(x, y, L, seed):
        for j, (wd, h, r, off) in enumerate(L):
            q = [(x + off - wd / 2, y), (x + off + wd / 2, y), (x + off + wd / 2, y - h), (x + off - wd / 2, y - h)]; q = [(GX(a), GROUND + b) for a, b in q]; f.slab(q, r, .56 - .05 * (j % 2), .25); a, b = q[0], q[2]; f.slab([(q[0][0] - .4, q[0][1] - 1.4), (q[0][0] + 4.4, q[0][1] - 1.4), (q[0][0] + 4.4, q[3][1] + 1.4), (q[0][0] - .4, q[3][1] + 1.4)], PAPER, .62, line=r[0]); f.stroke([(q[0][0] + 9, q[0][1] - .8), (q[0][0] + 9, q[3][1] + .8)], BRASS[2], .7); f.stroke([(q[1][0] - 4, q[0][1] - .8), (q[1][0] - 4, q[3][1] + .8)], BRASS[2], .7); y -= h
        return y
    GX = lambda a: CX + a
    y1 = tomes(84, .5, ((30, 7, BLUE, 0), (26, 6, HIDE, -2), (28, 8, ROBE, 2), (22, 5, PLUM, -1), (24, 6, BLUE, 1)), 1)
    cu = (GX(83), GROUND + y1); f.form([(cu[0] - 5, cu[1] - 8), (cu[0] + 5, cu[1] - 8), (cu[0] + 4, cu[1] - 2), (cu[0] + 1.6, cu[1]), (cu[0] - 1.6, cu[1]), (cu[0] - 4, cu[1] - 2)], PAPER, 3, .12); f.limb([(cu[0] + 4.4, cu[1] - 7), (cu[0] + 8, cu[1] - 5.4), (cu[0] + 4, cu[1] - 2.6)], (1.2, 1.2, 1.2), PAPER, .04, n=16); f.stroke([(cu[0] - 4, cu[1] - 5), (cu[0] + 4, cu[1] - 5)], BLUE[2], .6); f.smoke([(cu[0] + 2 * math.sin(tau * (t + j * .2)), cu[1] - 11 - 4.4 * j, 1.9 - .2 * j, .9) for j in range(4)], SKIN[1:], seed=3)
    # --- the armchair: it has the legs of a lion, and the patience of one
    LG = -sk
    def paw(x, lift, lo, back=False):
        a = C((x + 5, -26 + sk)); b = C((x, -13 + sk * .5)); g = (C((x - 2, 0))[0], GROUND + p['y'] * -1 - lift - (0 if not back or abs(p['x']) > 9 else 7)); g = (g[0], min(GROUND, g[1])); f.limb([a, ((a[0] + b[0]) / 2 + 2, (a[1] + b[1]) / 2), b, (g[0] + 1, g[1] - 5)], (8., 7., 4.6, 4.4), HIDE, lo, n=30); f.form([(g[0] + 6, g[1] - 6), (g[0] + 6.4, g[1] - .4), (g[0] - 8, g[1] + .4), (g[0] - 10, g[1] - 4), (g[0] - 4, g[1] - 8.4)], HIDE, 3, lo + .08)
        for j in range(3): f.limb([(g[0] - 9.4 + j * 4.6, g[1] - 3.6), (g[0] - 11.4 + j * 4.6, g[1] - .6)], (1.3, .6), PAPER, .1, n=8, line=HIDE[0])
    paw(20, p['p2'] * .6, -.22); paw(62, p['p1'] * .4, -.24, True)
    back = f.form(CP((30, -44), (28, -84), (25, -108), (27, -122), (38, -130), (53, -131), (64, -125), (69, -110), (70, -84), (68, -40)), HIDE, 11, -.02)
    f.form(CP((30, -122), (18, -120), (11, -110), (12, -92), (20, -80), (30, -76), (34, -96)), HIDE, 6, .06); f.stroke(CP((30, -118), (24, -106), (25, -90), (30, -80)), HIDE[1], .9)
    for j, (a, b) in enumerate(((40, -116), (55, -117), (47, -104), (61, -104), (41, -91), (55, -91), (48, -78), (62, -78))):
        q = C((a, b)); f.stroke([(q[0] - 7, q[1] - 7), q, (q[0] + 7, q[1] + 7)], HIDE[1], .6, back); f.stroke([(q[0] + 7, q[1] - 7), q, (q[0] - 7, q[1] + 7)], HIDE[1], .6, back)
    for a, b in ((40, -116), (55, -117), (47, -104), (61, -104), (41, -91), (55, -91), (48, -78), (62, -78)): q = C((a, b)); f.orb(q[0], q[1], 1.7, 1.7, BRASS, .1, line=HIDE[0])
    for u in np.linspace(.03, .97, 15): q = curve(CP((26, -110), (28, -122), (38, -129), (53, -130), (63, -124), (68, -110), (69, -86)), u); f.flat(np.hypot(X - q[0], Y - q[1] - 1.6) < 1., BRASS[3])
    # its lamp grows out of the back, like the light of those fishes of the bottom
    f.limb(CP((62, -112), (66, -136), (50, -148), (24, -149), ((lx * .6 + 6), (ly - 13)), (lx, ly - 8)), (2.6, 2.2, 1.9, 1.7, 1.6, 1.5), BRASS, .02, n=80); q = C((63, -116)); f.orb(q[0], q[1], 4., 5., BRASS, .04)
    q = C((lx, ly)); f.glow(np.where((np.hypot((X - q[0]) / 9, (Y - q[1] - 4) / 5) < 1) & (Y > q[1] + 1), .95 * lt, 0), LAMP)
    sh = f.form([(q[0] - 16, q[1] + 4, 1), (q[0] - 13, q[1] - 5), (q[0] - 4, q[1] - 10), (q[0] + 4, q[1] - 10), (q[0] + 13, q[1] - 5), (q[0] + 16, q[1] + 4, 1), (q[0], q[1] + 5.4)], ROBE, 6, .22 + .10 * lt); f.stroke([(q[0] - 15, q[1] + 4), (q[0], q[1] + 5.4), (q[0] + 15, q[1] + 4)], LAMP[2] if lt > .3 else BRASS[1], .8); f.orb(q[0], q[1] - 10, 3, 2, BRASS, .1); f.stroke([(q[0] - 9, q[1] - 5), (q[0] - 5, q[1] - 8)], ROBE[4], .8, sh)
    z = (q[0] + 9 + w(.2, .8), q[1] + 13 + w(.2, .3)); f.stroke([(q[0] + 9, q[1] + 5), z], BRASS[2], .5, np.ones((H, W), bool)); f.orb(z[0], z[1], 1.4, 1.7, BRASS, .2)
    f.form(CP((-10, -52 + sk), (24, -57 + sk), (62, -53 + sk), (64, -42 + sk), (24, -40 + sk), (-13, -42 + sk)), HIDE, 5, -.10); f.form(CP((-10, -43 + sk), (-11, -26 + sk), (24, -22 + sk), (66, -24 + sk), (68, -44 + sk)), HIDE, 6, -.16)
    def chair_front():                                            # its near arm, with its scroll
        f.form(CP((-10, -60 + sk), (20, -64 + sk), (62, -66 + sk), (70, -58 + sk), (69, -36 + sk), (66, -23 + sk), (26, -21 + sk), (-8, -24 + sk), (-9, -44 + sk)), HIDE, 8, -.05, .10, 4); f.stroke(CP((0, -49 + sk), (30, -52 + sk), (64, -54 + sk)), HIDE[1], 1.); f.stroke(CP((0, -47.4 + sk), (30, -50.4 + sk), (64, -52.4 + sk)), HIDE[3], .5); f.stroke(CP((4, -30 + sk), (30, -28 + sk), (62, -29 + sk)), HIDE[1], .7)
        q = C((-6, -56 + sk)); f.orb(q[0], q[1], 8.6, 8.6, HIDE, .12); a = np.arctan2(Y - q[1], X - q[0]); d = np.hypot(X - q[0], Y - q[1]); f.flat((d < 7) & (np.abs((d / 3.4 - a / tau) % 1 - .5) < .17), HIDE[1]); f.orb(q[0], q[1], 1.7, 1.7, BRASS, .1)
        for j in range(8): z = C((-8.4 + (j > 3) * .6, -45 + sk + j * 2.7)); f.flat(np.hypot(X - z[0], Y - z[1]) < .9, BRASS[3])
        for j in range(11): z = C((-4 + j * 6.6, -24 + sk - .2 * j * (j < 5))); f.flat(np.hypot(X - z[0], Y - z[1] + 1.4) < .9, BRASS[2])
        paw(-6, p['p1'], .06); 
        if not p['sit'] or p['cr'] < .35:
            z = (CX + 55, GROUND); f.slab([(z[0] - 13, z[1]), (z[0] + 12, z[1]), (z[0] + 12, z[1] - 6), (z[0] - 13, z[1] - 6)], BLUE, .56, .2); f.slab([(z[0] - 13, z[1] - 1.3), (z[0] - 9, z[1] - 1.3), (z[0] - 9, z[1] - 4.8), (z[0] - 13, z[1] - 4.8)], PAPER, .6, line=BLUE[0])
        paw(52, p['p2'], .02, True)
    if not p['sit']: chair_front()
    # --- the far leg, on the floor
    def leg(h, k, ft, r, lo, slip=0.):
        h, k, a = B(h), B(k), at(ft[:2]) if ft[1] > -8 else B(ft[:2]); u = ft[2] if len(ft) > 2 else 0.; a = (a[0], a[1] - 5) if ft[1] > -8 else a; f.limb([k, ((k[0] + a[0]) / 2 + 1.4, (k[1] + a[1]) / 2), a], (4.6, 4.4, 3.), SKIN, lo - .08, n=26); f.limb([(a[0] * .3 + k[0] * .7, a[1] * .3 + k[1] * .7), (a[0] * .55 + k[0] * .45, a[1] * .55 + k[1] * .45)], (.6, .6), SKIN, -.2, n=6, line=SKIN[1])
        f.limb([h, ((h[0] + k[0]) / 2, (h[1] + k[1]) / 2 - 2), k, (k[0] * .72 + a[0] * .28, k[1] * .72 + a[1] * .28 + 1)], (11., 9.6, 7.8, 6.8), r, lo, lambda q, d: .09 * np.sin(q * 16 + d * 5), n=40)
        G = about(a, u); f.limb([G((a[0] + 2, a[1] - 1)), G((a[0] - 3, a[1] + 3)), G((a[0] - 10, a[1] + 3))], (3., 3., 2.2), SKIN, lo, n=16); V = about(G((a[0] - 9, a[1] + 1)), u + slip); o = (G((a[0] - 9, a[1] + 1))); V = lambda q, V=about((0, 0), u + slip, o): V(q)
        f.form([V((-9, -1)), V((-6, -5)), V((1, -6)), V((5, -2)), V((6, 1.4)), V((15, 1.4)), V((16, 4)), V((6, 5)), V((-6, 5)), V((-10, 3))], PLUM, 3, .10 + lo); z = V((-5, -5)); f.orb(z[0], z[1], 3., 2.8, PAPER, .08, tex=.3)
    leg((hx_ - 4, hy_), p['kf'], p['ff'], ROBE, -.16)
    # --- the dressing gown
    bd = f.form(P((cx - 13, cy - 1), (cx - 5, cy - 8), (cx + 8, cy - 8), (cx + 18, cy - 1), (cx * .4 + hx_ * .6 + 20, cy * .4 + hy_ * .6), (hx_ + 18, hy_ + 3), (hx_ + 2, hy_ + 8), (hx_ - 16, hy_ + 5), (cx * .4 + hx_ * .6 - 17, cy * .4 + hy_ * .6)), ROBE, 11, .02)
    M = lambda a, u: ((cx + a) * (1 - u) + (hx_ + a) * u, cy * (1 - u) + hy_ * u)
    f.form(P(M(-7, -.12), M(3, -.10), M(1, .3), M(-3, .6), M(-7, .98), M(-12, .9), M(-11, .4)), PLUM, 4, .05); [f.stroke(P(M(-10, u), M(0 - 6 * u, u + .10)), PLUM[1], .55) for u in (.1, .26, .42, .58, .74)]
    f.limb(P((hx_ - 17, hy_ - 9), (hx_ - 6, hy_ - 5), (hx_ + 8, hy_ - 6), (hx_ + 18, hy_ - 10)), (2.2, 2.8, 2.6, 2.2), PLUM, .06, lambda q, d: .14 * np.sin(q * 60), n=40)
    # --- a sleeve and the hand that comes out of it
    def arm(s0, e, h, lo, kind=0, sd=1):
        a, b, c = B(s0), B(e), h; u = math.atan2(c[1] - b[1], c[0] - b[0]); g = lambda l, v: (c[0] + math.cos(u) * l - math.sin(u) * v, c[1] + math.sin(u) * l + math.cos(u) * v); dn = 1 if math.cos(u) >= 0 else -1
        f.limb([a, ((a[0] + b[0]) / 2 + sd * 2, (a[1] + b[1]) / 2 + 1), b, ((b[0] + c[0]) / 2, (b[1] + c[1]) / 2 + 2), g(-10, 1)], (9., 8.6, 7.6, 7.2, 7.4), ROBE, lo, lambda q, d: .10 * np.sin(q * 22 + d * 5), n=48); f.form([g(-13, -8), g(-6, -7.4), g(-5, 0), g(-6.4, 8.6), g(-13, 9)], PLUM, 3, .10 + lo); f.limb([g(-7, 0), g(-1, 0)], (4., 4.), SKIN, lo, n=10); return g
    QLR = None
    # far arm goes behind the book
    S = p['bk']; dL, dR = (math.cos(p['aL']), math.sin(p['aL'])), (math.cos(p['aR']), math.sin(p['aR'])); D = p['D']
    far = B(p['fh']) if p['fh'] else B((S[0] + dL[0] * LEN * .72 + D[0] * .7, S[1] + dL[1] * LEN * .72 + D[1] * .7 + 4)); near = B(p['nh'][:2]) if p['nh'] else B((S[0] + dR[0] * LEN * .92, S[1] + dR[1] * LEN * .92 + 5))
    gf = arm((cx - 9, cy + 3), p['fe'], far, -.12, 0, -1)
    if p['fh']: f.form([gf(-3, -5), gf(4, -5), gf(8, 0), gf(4, 5), gf(-3, 5)], SKIN, 3, .02)
    leg((hx_ - 2, hy_ + 2), p['kn'], p['fn'], ROBE, .04, p['slip'])
    if p['sit']: chair_front()
    else: f.form(P((hx_ - 17, hy_ - 7), (hx_ - 2, hy_ - 4), (hx_ + 18, hy_ - 7), (hx_ + 25 + 4 * p['bw'], hy_ + 16), (hx_ + 30 + 10 * p['bw'] + w(.2), hy_ + 40, 1), (hx_ + 16 + 9 * p['bw'], hy_ + 36), (hx_ + 4 + 8 * p['bw'], hy_ + 42, 1), (hx_ - 3 + 4 * p['bw'], hy_ + 24), (hx_ - 11, hy_ + 8), (hx_ - 20 + 3 * p['bw'], hy_ + 30, 1), (hx_ - 23, hy_ + 10)), ROBE, 8, .06); [f.stroke(P((hx_ + a, hy_ - 2), (hx_ + a * 1.4 + 3 * p['bw'], hy_ + 16), (hx_ + a * 1.7 + 8 * p['bw'], hy_ + 34)), ROBE[1], .8) for a in (4, 12)]
    sN, eN = (cx + 14, cy + 4), p['ne']
    if p['over']: arm(sN, eN, near, .08, 0, 1)
    if p['under']: QL, QR = tome(f, B, p)
    # --- neck, and the head that has everything inside, so much that it begins to show on the skin
    f.limb([B((cx + 2, cy - 2)), B((cx * .5 + hd[0] * .5 + 3, cy * .5 + hd[1] * .5 + 5)), K((5, 9))[0]], (7., 5.6, 5.4), SKIN, -.16, n=24); f.form(P((cx - 10, cy - 3), (cx - 4, cy - 10), (cx + 8, cy - 11), (cx + 17, cy - 4), (cx + 6, cy - 2), (cx - 4, cy + 2)), PLUM, 3, .02)
    j = p['jaw']
    for k, (a, b, c) in enumerate((((11, -10), (20, -13), (24 + w(.2), -8)), ((13, -5), (22, -4), (27 + w(.25), 2)), ((13, 1), (20, 5), (23 + w(.3), 11)), ((9, -13), (15, -19), (20 + w(.15), -20)))): f.limb(K(a, b, c), (4.4, 3.4, .8), PAPER, -.02 + .04 * (k % 2), n=20)
    sk_ = f.form(K((-11, -3), (-13.6, -10), (-10, -19), (0, -24), (11, -20), (16, -10), (14, 0), (9, 8), (0, 11 + 2 * j), (-8, 8 + 2 * j), (-11, 3)), SKIN, 11, .10)
    ang = hd[2]; U = ((X - B((hd[0], hd[1]))[0]) * math.cos(ang) + (Y - B((hd[0], hd[1]))[1]) * math.sin(ang)) / Z; V = (-(X - B((hd[0], hd[1]))[0]) * math.sin(ang) + (Y - B((hd[0], hd[1]))[1]) * math.cos(ang)) / Z; r_ = np.floor((V + 24 + .02 * U * U) / 2.7); wr = sk_ & (((V + 24 + .02 * U * U) % 2.7) < 1.) & (V < -9) & (noise(np.floor(U / 1.1) * .7, r_ * 9.1, 77) > .38) & (U > -11) & (U < 13); f.flat(wr, SKIN[2])
    z = K((12, -3))[0]; f.form(K((8.6, -8), (13, -10), (16.4, -6), (15, 0), (10.6, 4), (8.6, 0)), SKIN, 3, .08); f.stroke(K((10.4, -6), (13.6, -6.4), (13.4, -2), (10.8, 1)), SKIN[1], .7); f.limb(K((3, -13), (12, -9.6), (21, -6.4)), (1.2, 1.3, 1.1), BRASS, .12, n=20); q = K((22.4, -5.8))[0]; f.orb(q[0], q[1], 1.6, 1.6, PLUM, .3)
    # beard: strips of paper, all written on; it keeps the place
    bw = p['bw']; ch0 = (hd[0], hd[1]); en = lambda a, b: T((hd[0] + a * Z, hd[1] + b * Z))
    for k, (a, b, L, lo) in enumerate(((4, 6, 21, -.12), (-9, 5, 17, -.06), (0, 8, 27, .02), (-5, 8, 23, .10))):
        s0 = en(a, b); e1 = (s0[0] - 2 + bw * 4 + w(.1 * k, .8), s0[1] + L * .55); e2 = (s0[0] - 5 - k + bw * 11 + w(.1 * k + .12, 1.2), s0[1] + L); m, qd, dd = f.limb([B(s0), B(e1), B(e2)], (4.8, 4.4, 1.2), PAPER, -.02 + lo, n=30, line=PAPER[1]); [f.stroke([(q_[0] + v, q_[1]) for q_ in (B(s0), B(e1), B(e2))], PAPER[c_], .5, m) for v, c_ in ((.6, 2),)]
    # long nose, cheeks, moustache
    if j > .1: f.flat(ring(K((-9, 8), (-3, 7.4), (3, 8.4), (2, 11 + 5 * j), (-3, 12.6 + 6 * j), (-8, 11 + 4 * j))), SKIN[0]); f.teeth(K((-7.4, 8.4))[0], K((2, 8.6))[0], 4, 2.6, PAPER, .8)
    for sd, L in ((1, ((-6, 6.4), (1, 6), (7, 9), (11, 14 + w(.2, .7)))), (-1, ((-8, 7), (-13, 9.4), (-17, 14), (-18 + w(.2, .6), 19)))): f.limb(K(*L), (2.4, 3.4, 2.6, .7), PAPER, .16, n=24)
    # spectacles: two lamps of their own, where the lines go by
    ox, oy, og = p['specs']; SP = about((-3, -4), og, (ox, oy)); SK = lambda *L: K(*[SP(q) for q in L]); lk = p['look']; f.stroke(SK((6, -5), (11, -6), (14, -4)), BRASS[2], .8)
    for ex, r1 in ((-11, 6.), (2.4, 7.6)):
        q = SK((ex, -4))[0]; d = np.hypot(X - q[0], Y - q[1]); r1 *= Z; f.flat(d < r1 + 1.4, BRASS[1]); f.flat((d < r1 + 1.4) & (d > r1 - .2) & (X - q[0] + Y - q[1] < 2), BRASS[3]); g = d < r1 - .4; f.flat(g, SKIN[0])
        if p['lid'] < .9:
            ln = ((Y - q[1] + t * 12) % 4 < 1.2) & (np.abs(X - q[0]) < r1 * .74); o = g & (Y - q[1] > -r1 + 2 * r1 * p['lid']); f.glow(np.where(o, np.clip(p['lens'] - .16 - .06 * (d / r1) - .26 * ln + .12 * (X - q[0] + Y - q[1] < -r1 * .5), .1, 1.1), 0), LAMP); e = np.hypot(X - q[0] - lk[0] * r1 * .42, Y - q[1] - lk[1] * r1 * .4) < 2.; f.light[e & o] = SKIN[0]
        else: f.ink(g, SKIN, .70 - .05 * (Y - q[1]), .3); f.stroke([(q[0] - r1 * .62, q[1] + .6), (q[0], q[1] + 3.4), (q[0] + r1 * .62, q[1] + .6)], SKIN[0], .9); [f.stroke([(q[0] + v, q[1] + 2.6 - abs(v) * .3), (q[0] + v * 1.3, q[1] + 5.4 - abs(v) * .3)], SKIN[1], .5) for v in (-3, 0, 3)]
    f.stroke(SK((-5.6, -5), (-4, -6.4), (-3, -5)), BRASS[3], .8)
    f.form(K((-6.4, -4), (-3.4, -4), (-2.6, 2), (-4.6, 7), (-10, 9.6), (-14.6, 8.4), (-14.4, 4.4), (-9.6, 2)), SKIN, 4, .20); q = K((-11, 8.4))[0]; f.flat(np.hypot((X - q[0]) / 1.5, Y - q[1]) < 1., SKIN[1])
    br = p['brow']
    for L in (((-7, -12 + 2.4 * br), (-13, -14.6 - br), (-19, -13 - 3 * br), (-23, -9 - 5 * br + w(.1, .6))), ((-1, -13 + 2.4 * br), (6, -16.6 - br), (12, -15 - 3 * br), (17, -10.6 - 5 * br + w(.15, .6)))): f.limb(K(*L), (2., 3.2, 2.4, .7), PAPER, .16, n=24)
    # --- the book, and the hands on it
    if not p['under']: QL, QR = tome(f, B, p)
    if not p['fh']:
        for k in range(4): q = QL(.60 + k * .10, 3.4, .98); e = QL(.62 + k * .10, 4.6, .70); f.limb([q, ((q[0] + e[0]) / 2, (q[1] + e[1]) / 2 - 1.6), e], (2.1, 1.9, 1.3), SKIN, .12, n=14, line=SKIN[0])
    kd = p['kind']; q = B(eN); u_ = math.atan2(near[1] - q[1], near[0] - q[0]); gn = (lambda l, v: (near[0] + math.cos(u_) * l - math.sin(u_) * v, near[1] + math.sin(u_) * l + math.cos(u_) * v)) if p['over'] else arm(sN, eN, near, .08, 0, 1)
    if p['nh'] and kd == 0:
        f.form([gn(-3, -5.4), gn(4, -6), gn(9, -3), gn(9, 3.6), gn(4, 6), gn(-3, 5.4)], SKIN, 4, .12); [f.stroke([gn(4, -3.6 + k * 2.7), gn(9, -3 + k * 2.4)], SKIN[1], .5) for k in range(3)]
    elif kd == 1:                                                  # one long finger
        u = p['nh'][2]; F = lambda a, b: (near[0] + a * math.cos(u) - b * math.sin(u), near[1] + a * math.sin(u) + b * math.cos(u)); f.limb([F(-1, -4), F(-1.6, -12), F(-1, -20)], (2.5, 2.2, 1.4), SKIN, .16, n=22); f.form([F(-5, -5), F(3, -6), (F(6, 0)), F(4, 6), F(-4, 6), F(-6.4, 0)], SKIN, 4, .12)
        for k in range(3): f.limb([F(4.4, -3 + k * 3.2), F(-1, -3.4 + k * 3.2), F(-4.6, -2 + k * 3)], (1.9, 2., 1.6), SKIN, .14, n=14, line=SKIN[1])
    elif not p['nh']:
        f.form([gn(-3, -5), gn(3, -5.4), gn(6, 0), gn(3, 5), gn(-3, 5)], SKIN, 4, .10); q = QR(.90, 0, .05)
        for k in range(3): a = QR(.98 - k * .10, -8, 0); e = QR(.94 - k * .10, -2.4, 0); f.limb([a, e], (2.2, 1.6), SKIN, .12, n=10, line=SKIN[0])
        f.limb([QR(1.02, -5, 0), QR(.96, 3, .1), QR(.82, 3.4, .24)], (2.5, 2.3, 1.6), SKIN, .18, n=16, line=SKIN[0])
    if p['glowp'] > 0 and lt >= 0:
        g = p['glowp']; q = B((S[0] + D[0] * .5, S[1] + D[1] * .5 - 4))
        if g > .6: d = np.hypot((X - q[0]) / 1.8, Y - q[1]); f.glow(np.where((d < 22 * g) & ~f.solid, (.5 * g) * (1 - d / (22 * g)) + (BAYER - .5) * .1, 0), LAMP)
    f.p = p; f.B, f.C = B, C; f.QL, f.QR = QL, QR; f.head = B((hd[0], hd[1])); return f


ABC = dict(C=('0111', '1000', '1000', '1000', '0111'), H=('1001', '1001', '1111', '1001', '1001'), S=('0111', '1000', '0110', '0001', '1110'), F=('1111', '1000', '1110', '1000', '1000'), I=('111', '010', '010', '010', '111'), N=('1001', '1101', '1011', '1001', '1001'), a=('0110', '0001', '0111', '1001', '0111'), e=('0110', '1001', '1111', '1000', '0111'), o=('0110', '1001', '1001', '1001', '0110'), y=('1001', '1001', '0111', '0001', '0110'))
def letter(f, ch, x, y, s, k, over=False):
    """One letter of light, its centre at x, y."""
    G = ABC[ch]; hot = np.zeros((H, W)); u, v = np.floor((X - x) / s + len(G[0]) / 2).astype(int), np.floor((Y - y) / s + 2.5).astype(int); m = (u >= 0) & (u < len(G[0])) & (v >= 0) & (v < 5); A = np.array([[c == '1' for c in r_] for r_ in G]); hot[m] = np.where(A[v[m], u[m]], k, 0); f.glow(hot if over else hot * ~f.solid, LAMP)


def sheet(f, x, y, r, c, k=1., cut=None):
    """A page on its own through the air: it curls."""
    a = about((0, 0), r, (x, y), k); m = f.form([a(q) for q in ((-6, -8, 1), (0, -8 - c), (6, -8, 1), (6 + c, 0), (6, 8, 1), (0, 8 - c), (-6, 8, 1), (-6 + c, 0))], PAPER, 2, .16 if cut is None else -.06, cut=cut); [f.stroke([a((-4, v)), a((3.6 - (j == 3) * 3, v - c * .3))], PAPER[1], .45, m) for j, v in enumerate((-4.6, -1.8, 1, 3.8))]


def idle(i):
    t, b, l, l2, l3 = sway(i); lk = {0: (-.6, .5), 1: (-.2, .5), 2: (.3, .5), 3: (.8, .6), 4: (-.8, .8), 5: (-.3, .8), 6: (.2, .8), 7: (.7, .9), 8: (.9, .9), 9: (.6, .8), 10: (-.3, .2), 11: (-1.2, -.1), 12: (-1.3, -.2), 13: (-1.3, -.2), 14: (-1.3, -.2), 15: (-1.2, 0.), 16: (-.4, .5), 17: (.8, .7), 18: (.6, .4), 19: (0., .2), 20: (-.4, .2), 21: (-.8, .3), 22: (-.9, .4), 23: (-.8, .5)}[i]
    up = {10: .3, 11: .8, 12: 1., 13: 1., 14: 1., 15: .6, 16: .2}.get(i, 0.); tu = {18: .12, 19: .34, 20: .60, 21: .86}.get(i, -1.)          # he reads line by line; he has heard something; he turns the page
    return figure(t=t, ch=(21, -90 - 1.5 * b), hd=(-1 - 1.5 * up + .5 * l2, -112 - 1.6 * b - 1.4 * up, .10 - .10 * up + .02 * l2), look=lk, lid={5: .4, 6: .95, 7: .4}.get(i, 0.), brow=.8 * up, lens=.85 + .12 * up, bk=(-34, -68 - .7 * l), slip=.10 * l3 + .16 * math.sin(tau * 2 * t) * (i < 10), fn=(-62 + .8 * l3, -26 + .8 * l2, .5 + .04 * l3), lamp=(-41 + .8 * l3, -133 + .5 * l2), bw=.05 * l3, turn=tu, ne=(41, -66 - .8 * l), fe=(-6, -66 - .8 * l))


UP_ = 1.5 * math.pi
AT = steps(BASE, None,
    dict(aL=math.pi + .75, aR=-.75, bk=(-30, -70), look=(-1.3, -.1), brow=.8, lens=1., hd=(0, -113, .04), nh=None, ne=(40, -68), slip=.2, t=.08),
    dict(cr=.05, p1=3, aL=UP_ - .30, aR=UP_ - .30, bk=(-40, -72), D=(10, -8), nh=(-31, -78, 0), fh=(-46, -82), fe=(-16, -66), ne=(34, -64), brow=1.1, hd=(6, -113, .12), ch=(23, -89), slip=.4, bw=.2, lens=1.05, t=.16),
    dict(cr=.13, p1=8, aL=UP_ + .85, aR=UP_ + .85, bk=(20, -140), D=(-18, 14), nh=(21, -138, 0), fh=(4, -140), fe=(-12, -110), ne=(52, -112), hd=(9, -111, .2), jaw=.5, bw=.5, fn=(-66, -34, .3), t=.24),
    dict(over=1, x=-30, y=7, lean=-9, cr=.10, p1=11, p2=4, aL=UP_ - .75, aR=UP_ - .75, bk=(-38, -116), D=(-18, 12), nh=(-36, -113, 0), fh=(-44, -120), fe=(-26, -96), ne=(18, -106), hd=(-6, -112, -.05), jaw=.9, brow=1.3, bw=-.5, slip=.8, fn=(-70, -42, .1), t=.32),
    dict(over=0, x=-52, y=0, lean=-13, cr=-.03, p1=0, p2=7, aL=math.pi - .42, aR=math.pi - .42, bk=(-56, -76), D=(-11, -25), nh=(-53, -78, 0), fh=(-58, -86), fe=(-22, -84), ne=(-10, -82), ch=(13, -88), hd=(-12, -107, -.18), jaw=1., bw=-.9, slip=-.2, fn=(-62, -20, .8), t=.40),
    dict(lean=-11, p2=3, bk=(-56, -72), nh=(-53, -74, 0), fh=(-58, -82), bw=-.3, jaw=.7, t=.48),
    dict(x=-36, lean=-3, cr=.03, p1=5, p2=0, aL=math.pi + .5, aR=-math.pi / 2 - .5, bk=(-46, -82), D=(2, -20), nh=(-40, -78, 0), fh=(-54, -98), fe=(-16, -84), ne=(20, -66), ch=(19, -90), hd=(-3, -112, .02), jaw=.1, brow=.6, bw=.3, slip=.3, fn=(-62, -26, .5), t=.60),
    dict(x=-17, lean=0, cr=0., p1=0, p2=4, aL=math.pi + .25, aR=-.6, bk=(-36, -71), D=(5, -19), nh=None, fh=None, fe=(-6, -66), ne=(38, -67), ch=(21, -90), hd=(-1, -112, .08), look=(-1., .3), brow=.2, lens=.9, jaw=0., bw=.1, slip=.1, t=.76),
    dict(x=-4, p1=2, p2=0, aL=math.pi + .17, aR=-.2, bk=(-34, -68), ne=(41, -66), brow=0., look=(-.8, .5), lens=.85, bw=0., slip=0., t=.9))


def attack(i):
    if i == 0: return idle(0)
    f = figure(**AT[i]); o = (CX - 156, GROUND - 48)
    if i == 4: a_, b_ = f.lit.copy(), f.light.copy(); sweep(f, CX - 62, GROUND - 92, 80, 5.2, 3.45, 26, 1., LAMP); f.lit = np.where(f.solid, a_, f.lit); f.light[f.solid] = b_[f.solid]
    if i in (5, 6):
        q = i - 5; f.glow(blast(*o, (34, 42)[q], (1.15, .5)[q], 5 + q, .9) * ~f.solid, LAMP); dust(f, o[0], GROUND + 1, 11, (26, 38)[q], (1.1, .8)[q], 3, None, .3)
        for j in range(6): a = j * 1.05 + .3; z = (o[0] + math.cos(a) * (26 + 15 * q + 3 * (j % 3)), o[1] - math.sin(a) * (30 + 14 * q) - 6); sheet(f, max(16, z[0]), min(GROUND - 9, z[1]), a * 1.3 + q * .6, 1.5 - (j % 3), .8)
    if i == 7: [sheet(f, CX - 172 + j * 22, GROUND - 14 - 16 * ((j * 2) % 3), .5 + j * 1.3, 1.6 - j, .8) for j in range(4)]
    return f


#  he gets up. Nobody remembered how tall he was
HV = steps(BASE, None,
    dict(look=(.9, 1.), hd=(-4, -111, .04), brow=-.4, turn=.45, t=.05),
    dict(turn=-1., look=(-1.2, -.1), hd=(-1, -113, .04), brow=.6, lens=1., aL=math.pi + .55, aR=-.55, t=.10),
    dict(aL=UP_ - .28, aR=UP_ - .28, bk=(-42, -72), D=(10, -8), nh=(-34, -78, 0), fh=(-50, -82), fe=(-18, -66), ne=(32, -62), brow=1., lens=1.05, hd=(-3, -112, .04), slip=.4, fn=(-52, -10, .2), t=.15),
    dict(sit=0, hip=(10, -62), ch=(0, -102), hd=(-20, -124, -.04), bk=(-60, -84), nh=(-52, -90, 0), fh=(-68, -94), fe=(-42, -78), ne=(10, -74), kf=(-28, -42), ff=(-40, 0), kn=(-4, -40), fn=(-10, 0, 0), slip=0., bw=.4, brow=1.1, p1=2, t=.20),
    dict(hip=(0, -78), ch=(-6, -120), hd=(-24, -145, .04), bk=(-66, -104), nh=(-58, -109, 0), fh=(-74, -113), fe=(-48, -96), ne=(10, -92), kf=(-22, -40), kn=(8, -40), fn=(10, 0, 0), bw=.1, lamp=(-20, -128), lit=.5, p1=0, cr=.05, t=.25),
    dict(aL=math.pi - .45, aR=math.pi + .45, D=(4, -9), bk=(-50, -112), nh=(-52, -98, 0), fh=(-52, -128), fe=(-34, -128), ne=(10, -92), hd=(-22, -147, .08), jaw=.3, lit=.3, lens=1.1, glowp=1.1, t=.30),
    dict(aL=math.pi - .85, aR=math.pi + .85, bk=(-42, -118), nh=(-46, -100, 0), fh=(-46, -138), fe=(-26, -140), ne=(14, -96), ch=(-3, -120), hd=(-14, -148, .16), jaw=.7, brow=1.4, bw=.5, cr=.08, glowp=1.4, t=.36),
    dict(x=-14, lean=-10, aL=math.pi - 1., aR=math.pi + .9, bk=(-64, -92), nh=(-64, -74, 0), fh=(-66, -112), fe=(-46, -116), ne=(-14, -84), hip=(-4, -72), ch=(-24, -108), hd=(-46, -128, -.12), jaw=1., kf=(-40, -40), ff=(-58, 0), kn=(8, -36), fn=(22, 0, 0), bw=1., cr=.02, t=.42),
    dict(x=-22, lean=-15, sq=.95, aL=math.pi - .10, aR=math.pi - .10, D=(5, -26), bk=(-76, -60), nh=(-74, -58, 0), fh=(-72, -80), fe=(-50, -90), ne=(-28, -72), hip=(-6, -66), ch=(-32, -96), hd=(-56, -112, -.2), jaw=1.1, bw=1.6, kf=(-44, -36), kn=(8, -34), fn=(26, 0, 0), glowp=.5, lit=.2, t=.48),
    dict(bw=.9, t=.54), dict(lean=-13, bw=.2, jaw=.6, sq=.97, t=.60),
    dict(x=-14, lean=-5, sq=1., aL=UP_ - .7, aR=UP_ - .7, D=(10, -10), bk=(-50, -84), nh=(-46, -84, 0), fh=(-56, -92), fe=(-34, -88), ne=(0, -78), hip=(0, -74), ch=(-14, -112), hd=(-34, -134, -.04), jaw=.1, brow=.4, kf=(-30, -40), ff=(-46, 0), kn=(6, -38), fn=(12, 0, 0), bw=-.4, lit=.5, lens=.95, t=.68),
    dict(x=-7, lean=0, hip=(14, -60), ch=(8, -99), hd=(-13, -121, .02), bk=(-54, -76), aL=UP_ - .28, aR=UP_ - .28, nh=(-46, -81, 0), fh=(-62, -86), fe=(-32, -72), ne=(20, -68), kf=(-26, -44), ff=(-38, 0), kn=(-14, -46), fn=(-22, 0, 0), bw=-.2, lamp=(-36, -131), lit=.8, t=.76),
    dict(x=-3, sit=1, hip=(24, -51), ch=(21, -88), hd=(-1, -110, .10), aL=math.pi + .5, aR=-.6, D=(5, -19), bk=(-34, -68), nh=None, fh=None, fe=(-6, -66), ne=(41, -66), kf=(-26, -50), ff=(-36, 0), kn=(-34, -56), fn=(-58, -18, .3), brow=.1, look=(-1.1, .2), bw=.1, lamp=(-41, -133), lit=1., t=.84),
    dict(x=-1, ch=(21, -90), hd=(-1, -112, .10), hip=(24, -52), aL=math.pi + .18, aR=-.2, fn=(-62, -26, .5), look=(-.8, .4), brow=0., lens=.85, bw=0., t=.93))


def heavy(i):
    if i == 0: return idle(0)
    f = figure(**HV[i]); p = f.p
    if i == 3: dust(f, f.QL(0, 0, 0)[0], f.QL(0, 0, 0)[1] - 44, 7, 14, .8, 2, SKIN, .5)
    if 6 <= i <= 8:                                                # what the open book gives off, and what it swallows
        k = i - 6; o = f.QL(0, 0, .5); u, v = X - o[0], Y - o[1]; an = np.arctan2(v, -u); d = np.hypot(u, v); L = (74, 104, 116)[k]; op = (.45, .85, .95)[k]; Le = L * (.42 + .75 * noise(an * 8 + 20, an * 0 + i * 1.7, 9)); st = noise(an * 26 + 40, an * 0 + i * 2.3, 10); g = (np.abs(an) < op * .96) & (d < Le) & (d > 4) & (u < 0); f.glow(np.where(g & ~f.solid, np.clip(1.12 - d / Le, 0, 1) * (.45 + .75 * st) * (.85 + .12 * k) + (BAYER - .5) * .12, 0), LAMP)
        for j in range((5, 9, 11)[k]): a = (((j * 7) % 11) / 11 - .5) * 1.7 * op; r = 50 + (j * 23) % (L - 50); letter(f, 'aeoyCHSFIN'[j % 10], o[0] - math.cos(a) * r, o[1] + math.sin(a) * r, 1 if j % 3 else 2, 1.05)
    if 9 <= i <= 12:
        k = i - 9; o = (CX - 146, GROUND - 46); f.glow(blast(*o, (48, 51, 51, 42)[k], (1.2, .85, .45, .2)[k], 8 + k, .8) * ~f.solid, LAMP); d = np.hypot(X - o[0], (Y - o[1]) * 1.3); [f.glow(np.where((np.abs(d - r_) < 2.6 - .6 * k) & ~f.solid, .9 - .22 * k, 0), LAMP) for r_ in ((53, 59, 61, 62)[k], 30 + 9 * k)]
        dust(f, o[0] + 6, GROUND + 1, 14, (36, 46, 50, 52)[k], (1.3, 1.2, .8, .4)[k], 5, None, .28)
        for j in range(8): a = j * .83 + .2; z = (o[0] + 8 + math.cos(a) * (38 + 13 * k), o[1] - abs(math.sin(a)) * (30 + 15 * k) + 5 * k * k + (j % 2) * 8); sheet(f, max(14, z[0]), min(GROUND - 9, z[1]), a * 1.7 + k * .7, 1.6 - (j % 4), .9)
        if k < 4:                                                  # in capitals
            for j, c in enumerate('FIN'): letter(f, c, CX - 190 + j * 29, GROUND - 122 - 3 * k - (3 if j == 1 else 0), 6, (1.05, .95, .62, .30)[k], False)
    return f


CT = steps(BASE, None,
    dict(look=(-1.2, -.1), hd=(-2, -113, .02), brow=.5, lens=.95, t=.08),
    dict(nh=(6, -76, .2), ne=(38, -60), aR=-.05, bk=(-36, -67), hd=(-3, -114, 0.), brow=.9, lit=.7, slip=.1, t=.16),
    dict(nh=(-5, -83, -.05), kind=1, ne=(36, -62), hd=(-3, -114, -.02), brow=.3, lit=.35, lens=1.05, glowp=.8, bw=-.1, t=.24),
    dict(nh=(-7, -84, -.12), lit=.12, lens=1.15, glowp=1.1, look=(-1.2, -.2), brow=-.2, hd=(-4, -114, -.06), t=.32), dict(nh=(-7.6, -84.6, -.14), t=.40), dict(nh=(-7, -84, -.12), t=.48), dict(nh=(-7.6, -84.6, -.14), t=.56),
    dict(nh=(-6, -83, -.08), lit=.3, lens=1.05, glowp=.8, brow=.2, t=.64),
    dict(nh=(4, -77, .1), kind=0, ne=(39, -62), lit=.6, lens=.95, brow=.4, glowp=.5, hd=(-2, -113, .04), bw=0., t=.74),
    dict(nh=None, ne=(41, -66), aR=-.12, bk=(-34, -68), lit=.9, lens=.88, brow=.1, look=(-.9, .3), hd=(-1, -112, .08), t=.88), None)


def cast(i):
    if i in (0, 11): return idle(0)
    f = figure(**CT[i])
    if 3 <= i <= 9:
        k = (.4, .8, 1., 1., 1., .7, .35)[i - 3]; o = (CX + 8, GROUND - 62); rx, ry = 40 + 54 * k, 12 + 10 * k
        for j in sorted(range(9), key=lambda j: math.sin(tau * j / 9 + i * .22)):          # the pages stand up round him, like a screen, and nothing gets through
            a = tau * j / 9 + i * .22; x, y = o[0] + math.cos(a) * rx, o[1] + math.sin(a) * ry + 6 * math.sin(j * 2.1 + i * .5) + 30 * (1 - k); fr = math.sin(a) > .1
            sheet(f, x, y, .25 * math.sin(j * 1.7 + i * .6), 2.2 * math.cos(a), 1.25 if fr else .95, None if fr else ~grow(f.solid))
        for j, c in enumerate('CHSSS'):
            if i >= 4 + j * .6 and i < 9: letter(f, c, CX - 186 + j * 25, GROUND - 136 + 9 * math.sin(j * 1.1 + i * .8) + (3 if j else 0), 4 if j < 2 else 4 - (j - 2) * .5, 1.05 - .12 * j)
        q = (f.head[0] - 14, f.head[1] + 10); d = np.hypot(X - q[0], Y - q[1]); an = np.arctan2(Y - q[1], q[0] - X); [f.glow(np.where((np.abs(d - r_) < 1.1) & (np.abs(an) < .5) & ~f.solid, .8 * k * (1 - r_ / 90), 0), LAMP) for r_ in (18 + (i * 9) % 18, 36 + (i * 9) % 18, 54 + (i * 9) % 18)]
    return f


HT = steps(BASE, dict(x=7, cr=.12, p1=8, p2=0, hd=(6, -113, .34), specs=(3, -7, .3), brow=-1.4, jaw=.9, look=(-.6, -.6), aL=math.pi + .7, aR=-.5, bk=(-32, -80), D=(6, -16), fe=(-4, -76), ne=(42, -72), fn=(-66, -48, .1), slip=.6, bw=-.8, lamp=(-30, -140), t=.1), dict(x=14, cr=.20, p1=13, hd=(9, -112, .44), specs=(4, -10, .45), bk=(-28, -86), aL=math.pi + .9, aR=-.8, fn=(-64, -58, -.1), slip=.9, lamp=(-26, -141), lit=.4, bw=-1.2, t=.18),
    dict(x=12, cr=.09, p1=6, hd=(3, -112, .2), specs=(2, -5, .25), jaw=.5, bk=(-32, -74), aL=math.pi + .4, aR=-.4, fn=(-62, -36, .3), slip=.2, lamp=(-46, -134), lit=.9, bw=.4, t=.3), dict(x=8, cr=-.01, p1=0, hd=(-3, -109, .04), specs=(0, 2, -.08), jaw=.2, brow=.8, look=(-1.2, -.1), bk=(-34, -66), aL=math.pi + .1, aR=-.1, D=(5, -19), fe=(-6, -66), ne=(41, -66), fn=(-62, -22, .6), slip=-.2, lamp=(-38, -132), lit=.6, bw=.6, t=.45),
    dict(x=4, cr=0., hd=(-1, -112, .06), specs=(0, 0, 0), jaw=0., brow=1., bk=(-34, -68), aL=math.pi + .16, aR=-.16, fn=(-62, -26, .5), slip=.1, lamp=(-42, -133), lit=1., bw=.1, t=.65), dict(x=2, brow=.4, look=(-.9, .3), slip=0., bw=0., lamp=(-41, -133), t=.85), None)


def loose(f, i, n=5):
    for j in range(n): sheet(f, CX - 30 - 11 * j + 14 * i, GROUND - 96 - (j % 3) * 14 - 9 * i + 3 * i * i, .4 + j * 1.1 + i * .7, 1.8 - j * .8, .8)


def hurt(i):
    if i == 6: return idle(0)
    f = figure(**HT[i])
    if i < 4: loose(f, i)
    return f


DT = steps(BASE, dict(HT[0]), dict(HT[1]),
    dict(x=10, cr=.0, p1=0, hd=(-4, -110, .02), specs=(0, 0, 0), jaw=0., brow=-.8, look=(0, .9), lens=1., lid=0., bk=(-34, -68), aL=math.pi + .16, aR=-.16, D=(5, -19), fe=(-6, -66), ne=(41, -66), fn=(-62, -26, .5), slip=0., lamp=(-41, -133), lit=1.2, bw=.2, glowp=.9, turn=.5, t=.28),
    dict(turn=-1., hd=(-6, -109, -.04), look=(.7, 1.), brow=-1.3, glowp=1.4, lens=1.15, t=.36), dict(hd=(-2, -112, .08), look=(-.4, .3), brow=-.9, glowp=1., t=.44),
    dict(hd=(1, -113, .16), lid=.45, brow=-.6, glowp=.6, lit=.8, lens=.8, y=-1, fn=(-60, -20, .7), t=.52),
    dict(hd=(-6, -108, -.10), ch=(18, -87), lid=.75, glowp=.3, lit=.55, y=-4, lens=.6, brow=-.3, fn=(-58, -14, .9), slip=.4, lamp=(-42, -128), bw=.1, t=.60),
    dict(hd=(-19, -98, -.42), ch=(10, -84), lid=1., lit=.3, y=-8, fn=(-56, -8, 1.), slip=.9, lamp=(-46, -120), ne=(32, -62), bw=.2, t=.68),
    dict(under=1, hd=(-24, -88, -.62), ch=(4, -80), specs=(2, -5, .1), lit=.12, y=-11, fn=(-54, -4, 1.), lamp=(-50, -112), ne=(27, -58), jaw=.2, brow=0., t=.76),
    dict(hd=(-24, -84, -.70), lit=0., y=-12, lamp=(-52, -108), t=.84), dict(hd=(-24, -85, -.68), jaw=.35, t=.92), dict(hd=(-24, -84.4, -.69), jaw=.2, t=1.), dict(t=1.08))


def death(i):
    f = figure(**DT[min(i, len(DT) - 1)])
    if i < 2: loose(f, i)
    if i in (3, 4): o = f.QL(0, 0, .5); a = np.arctan2(Y - o[1], X - o[0]); d = np.hypot(X - o[0], Y - o[1]); f.glow(np.where(~f.solid & (np.abs((a * 15 / tau + .1 * i) % 1 - .5) < .20 * (1 - d / 110)) & (d < 92 - 18 * (i - 3)) & (a < 0), (1. - .25 * (i - 3)) * (1 - d / 120), 0), LAMP)          # it was a good ending
    if i == 8: dust(f, f.QL(0, 0, 0)[0], f.QL(0, 0, 0)[1] - 14, 7, 20, .8, 2, SKIN, .4)
    f.gone = {11: .10, 12: .27, 13: .47, 14: .68, 15: .90, 16: 9}.get(i, 0); return f


CLIPS = dict(idle=(idle, 24), attack=(attack, 10), heavy=(heavy, 16), cast=(cast, 12), hurt=(hurt, 7), death=(death, 17)); STRIKES = dict(attack=[5], heavy=[9]); VOICE, HEAVY_VOICE, LIGHT, BITS = 'grimoire', 'obelisk_heavy', LAMP, PAPER
