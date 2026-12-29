"""Bibliotecario Ciego: he knows them all by heart, so he has found another use for the books: sitting on them. He hears a card being drawn three rooms away."""
import kit; CANVAS = (270, 160, 172, 142); kit.canvas(*CANVAS)
from kit import *
ROBE = ramp('220a1c', '4a1638', '7a2c54', 'ac5474', 'dc98a0'); SKIN = ramp('2c2a46', '605c80', '9c96b0', 'd0c8d0', 'f4eee6'); INKB = ramp('0c1030', '223062', '40599c', '7a98d2'); OCHRE = ramp('2c170e', '6a3c16', 'ae7828', 'e4ba5c'); MOSS = ramp('0e201c', '23463a', '4a7c56', '8ab078'); PAGE = ramp('54444a', 'a28c7a', 'dac6a0', 'faf0d0'); RIB = ramp('560c1c', 'b4243a', 'f0605a'); GOLD = ramp('9a5c1c', 'e0a236', 'ffe48a'); WORD = ramp('5a2008', 'd2661a', 'ffba4c', 'fff4cc')
PALETTE = ROBE + SKIN + INKB + OCHRE + MOSS + PAGE + RIB + GOLD
BOOKS = ((54, 8, INKB, 0), (47, 6, OCHRE, 1), (50, 8, MOSS, 0), (41, 5, ROBE, 1), (45, 8, OCHRE, 0), (39, 6, INKB, 1)); SHIFT = (0, 3, -2, 4, -1, 2)
#  top: how far the top of the pile has gone (it bends like a cane), how much it has sunk; turn: how he sits on it; neck, head: middle of the neck, head and its turn; ears; e1, h1: elbow and hand of the arm that hushes; fing: 1 one finger up, 0 the hand open; e2, h2: the far one, that reads; op: the book on his knee (place, turn, how open); tome: the big one (place, turn) or nothing; pile: where each book is, when they are no longer a pile
BASE = dict(top=(0., 0.), turn=0., wob=0., neck=(-11., -34.5), head=(-19., -41.5, 0.), ears=0., eyes=.5, jaw=0., e1=(3., -15.), h1=(-27., -26.), fing=1, e2=(-14., -20.), h2=(-28., -17.), op=(-32., -12., -.10, 1.), tome=None, tail=0., hem=0., tas=0., worm=0., pile=None, squash=1., front=0, read=None)
def ribbon(pts, wid, n=14):
    t = np.linspace(0, 1, n); c = curve(pts, t); d = np.gradient(c, axis=0); L = np.hypot(d[:, 0], d[:, 1]) + 1e-6; w = np.interp(t, np.linspace(0, 1, len(wid)), wid); nx, ny = -d[:, 1] / L * w, d[:, 0] / L * w
    return [(c[i, 0] + nx[i], c[i, 1] + ny[i]) for i in range(n)] + [(c[i, 0] - nx[i], c[i, 1] - ny[i]) for i in range(n - 1, -1, -1)]
def figure(**kw):
    p = dict(BASE); p.update(kw); f = Fig(); G = lambda x, y: (CX + x, min(GROUND + .5, GROUND + y)); fr = lambda o, a: (lambda u, v, *z: G(o[0] + u * math.cos(a) - v * math.sin(a), o[1] + u * math.sin(a) + v * math.cos(a)) + z); tx, dy = p['top']; HT_ = sum(b[1] for b in BOOKS) + 0.
    # the pile: each volume of its own father and mother
    def book(o, a, w, h, C, pages, k):
        B = fr(o, a); w2 = w / 2
        if pages: f.form([B(-w2, 0, 1), B(-w2, -1.6, 1), B(w2 - 1, -1.6, 1), B(w2 - 1, -h + 1.6, 1), B(w2 + 1.4, -h + 1.6), B(w2 + 1.8, -h / 2), B(w2 + 1.2, 0, 1)], C, 3, .05); f.slab([B(-w2 + 2, -1.4), B(-w2 + 2, -h + 1.2), B(w2 - 1, -h + 1.2), B(w2 - 1, -1.4)], PAGE, .74, .3); [f.stroke([B(-w2 + 3, -y), B(w2 - 2, -y - .2)], PAGE[1], .4) for y in np.arange(2.4, h - 1.4, 1.5)]; f.slab([B(-w2 - .4, -h + 1.7), B(-w2 - .4, -h), B(w2 + .8, -h), B(w2 + 1.4, -h + 1.7)], C, .7)
        else:
            f.form([B(-w2, 0, 1), B(-w2 - 1.2, -h / 2), B(-w2, -h, 1), B(w2, -h, 1), B(w2 + 1.2, -h / 2), B(w2, 0, 1)], C, 4, .04, .14)
            for u in (-w2 + 5, -w2 + 8, w2 - 8, w2 - 5): f.stroke([B(u, -h + .8), B(u, -.8)], GOLD[1 if u < 0 else 0], .6)
            f.stroke([B(-w2 * .45, -h / 2), B(w2 * (.2 + .1 * (k % 3)), -h / 2)], GOLD[1], .7)
    y = 0.; q = 0.
    for k, (w, h, C, pg) in enumerate(BOOKS):
        if p['pile']: x_, y_, a_ = p['pile'][k]; book((x_, y_), a_, w, h, C, pg, k); continue
        u = (k + .5) / 6; off = tx * u ** 1.7 + SHIFT[k] + p['wob'] * math.sin(k * 1.9 + 1) * u; a = (tx * 1.7 * u ** .7 / HT_) * .42 + p['wob'] * .012 * math.sin(k * 2.3); book((off, -y + dy * u * .0), a, w, h * p['squash'], C, pg, k); y += h * p['squash']
        if k == 1 and p['worm'] > .05: z = G(off - w / 2 + 3, -y + h * .5); n = 7 * p['worm']; f.limb([(z[0] + 1, z[1]), (z[0] - n * .6, z[1] + .6), (z[0] - n, z[1] - n * .45)], (1.7, 1.8, 2.1), MOSS, .3, n=20); f.flat((np.abs(X - z[0] + n + .6) < .6) & (np.abs(Y - z[1] + n * .45 + .4) < .6), MOSS[0])          # it is the one who reads the most
    seat = (tx, -y + dy); T = fr(seat, p['turn']); K = fr(((T(*p['head'][:2])[0] - CX), T(*p['head'][:2])[1] - GROUND), p['turn'] + p['head'][2]); hm = p['hem']; h1, h2 = T(*p['h1']), T(*p['h2'])
    def sleeve(s0, e, h, lo, w=1.):                                 # wide, of the kind that sweeps the dust off the tables
        a, b = T(*s0), T(*e); d = math.atan2(h[1] - b[1], h[0] - b[0]); L = math.hypot(h[0] - b[0], h[1] - b[1]); wr = (b[0] + math.cos(d) * (L - 5), b[1] + math.sin(d) * (L - 5)); up = 1 if math.cos(d) < 0 else -1
        n = (math.sin(d) * up, -math.cos(d) * up); n = n if n[1] < 0 else (-n[0], -n[1]); f.limb([b, ((b[0] + h[0]) / 2, (b[1] + h[1]) / 2), h], (2.6, 2.2, 1.7), SKIN, lo - .04, n=24)
        f.form([(a[0] - 2, a[1] - 5 * w), ((a[0] + b[0]) / 2 + n[0] * 5 * w, (a[1] + b[1]) / 2 + n[1] * 5 * w), (b[0] + n[0] * 4, b[1] + n[1] * 4), (wr[0] + n[0] * 3.6, wr[1] + n[1] * 3.6), (wr[0] - n[0] * 2, wr[1] - n[1] * 2), (wr[0] - n[0] * 5 + hm * .8 + 2.4, wr[1] - n[1] * 2 + 6, 1), ((wr[0] + b[0]) / 2 + hm * .5 + 2, max(wr[1], b[1]) + 5), (b[0] + 1, b[1] + 6), ((a[0] + b[0]) / 2 - n[0] * 6, (a[1] + b[1]) / 2 + 7), (a[0] + 5, a[1] + 6)], ROBE, 6, lo); f.stroke([(a[0], a[1]), (b[0] + 1, b[1] + 1), ((wr[0] + b[0]) / 2, (wr[1] + b[1]) / 2 + 4)], ROBE[0], .9); f.stroke([(a[0] - 1, a[1] - 3), (b[0] + n[0] * 2, b[1] + n[1] * 2), (wr[0] + n[0] * 1.4, wr[1] + n[1] * 1.4)], ROBE[4], .6)
        f.stroke([(wr[0] + n[0] * 3, wr[1] + n[1] * 3), (wr[0] - n[0] * 2, wr[1] - n[1] * 2), (wr[0] - n[0] * 5 + hm * .8 + 2.4, wr[1] - n[1] * 2 + 5.4)], GOLD[0], .9); return d
    def tome():
        x, z, a = p['tome']; t = T(x, z); B = lambda u, v, *s: (t[0] + u * math.cos(a) - v * math.sin(a), min(GROUND + .5, t[1] + u * math.sin(a) + v * math.cos(a))) + s
        f.form([B(-17, -11, 1), B(15, -11, 1), B(18, 0), B(15, 11, 1), B(-17, 11, 1)], OCHRE, 5, -.06); f.slab([B(-15, 7.6), B(14, 7.6), B(14, 10.6), B(-15, 10.6)], PAGE, .7, .2); f.stroke([B(-14, 9), B(13, 9)], PAGE[1], .5); f.form([B(-17.6, -11.6, 1), B(15, -11.6, 1), B(18, -2), B(15, 7.4, 1), B(-17.6, 7.4, 1)], OCHRE, 7, .10, .12)
        f.stroke([B(-14, -8.6), B(9, -8.6), B(9, 4.6), B(-14, 4.6), B(-14, -8.6)], GOLD[0], .7, n=90); q = B(-2.4, -2); f.flat(np.abs(X - q[0]) + np.abs(Y - q[1]) < 4.6, GOLD[1]); f.flat(np.abs(X - q[0]) + np.abs(Y - q[1]) < 2.2, OCHRE[0]); [f.form([B(u, v), B(u + 5 * s, v), B(u, v + 5 * r_)], GOLD, 2, .1, soft=False) for u, v, s, r_ in ((-17.6, -11.6, 1, 1), (-17.6, 7.4, 1, -1))]; [f.stroke([B(12, -10.6), B(12, 6.6)], GOLD[0], .9)]
    def fingers(h, d, lo, n=4, spread=.32, L=10, flip=1): [f.limb([h, (h[0] + math.cos(d + (k - 1.5) * spread) * L * .55, h[1] + math.sin(d + (k - 1.5) * spread) * L * .55), (h[0] + math.cos(d + (k - 1.5) * spread * .5 + .3 * flip) * L * (.9 + .12 * (k in (1, 2))), h[1] + math.sin(d + (k - 1.5) * spread * .5 + .3 * flip) * L * (.9 + .12 * (k in (1, 2))))], (1.6, 1.2, .7), SKIN, lo, n=16, line=SKIN[0]) for k in range(n)]
    if p['front'] == 0 and p['tome']: tome()
    if p['tome'] and p['front'] == 0: d = sleeve((3, -30), p['e2'], h2, -.12); fingers(h2, d, .0); d = sleeve((9, -31), p['e1'], h1, -.02); fingers(h1, d, .08)
    # he: a heap of robe with two knees somewhere inside
    f.form([T(-4, -34), T(-11, -27), T(-19, -19), T(-20, -11), T(-16, -4), T(-19 + hm * .3, 5) + (1,), T(-12 + hm * .5, 1), T(-7 + hm * .6, 10) + (1,), T(0 + hm * .6, 2), T(7 + hm * .8, 13) + (1,), T(12 + hm * .7, 3), T(19 + hm, 9) + (1,), T(22 + hm * .5, -4), T(22, -17), T(18, -30), T(10, -38), T(2, -38)], ROBE, 12, .02, .06)
    for A, c in ((((-3, -30), (-10, -20), (-12, -8), (-9, 4)), 0), (((4, -22), (6, -8), (7, 8)), 1), (((13, -26), (15, -10), (18, 5)), 0), (((-14, -18), (-17, -10), (-15, -4)), 3), (((8, -30), (10, -14), (11, 0)), 3)): f.stroke([T(*q) for q in A], ROBE[c], .9)
    f.form([T(-6, -34), T(-12, -27), T(-9, -23), T(2, -27), T(15, -27), T(20, -29), T(13, -38), T(3, -40)], INKB, 5, .02); f.stroke([T(-10, -25), T(2, -28.6), T(18, -29.6)], GOLD[1], .7)          # a short cape, for the draughts of the archive
    # the open book on his knee, and the finger that goes along the line
    if p['op']:
        x, z, a, o = p['op']; t = T(x, z); a += p['turn']; B = lambda u, v, *s: (t[0] + u * math.cos(a) - v * math.sin(a), t[1] + u * math.sin(a) + v * math.cos(a)) + s; w = 17 * o + 1.5; e = 9 * (1 - o)
        f.form([B(-w, 1.6 - e), B(-w * .5, 3 - e * .4), B(0, 4.6), B(w * .5, 3 - e * .4), B(w, 1.6 - e), B(w, -1.4 - e * 1.4), B(0, 1.4), B(-w, -1.4 - e * 1.4)], OCHRE, 2, .1)
        for s_ in (-1, 1): f.form([B(0, 2), B(s_ * w * .5, -.4 - e * .6), B(s_ * (w - 1), .4 - e), B(s_ * (w - 1.6), -5.4 - e * 1.5), B(s_ * w * .5, -7.4 - e * 1.2), B(0, -4.4 - e * .4)], PAGE, 3, .16); [f.stroke([B(s_ * 2.4, -2.6 + 1.9 * j - e * .4), B(s_ * w * .5, -5 + 1.9 * j - e), B(s_ * (w - 3.4), -3.4 + 1.9 * j - e * 1.2)], PAGE[1] if j else ROBE[2], .45) for j in range(3)] if o > .5 else None
        if p['read'] is not None and o > .5:
            for k in range(3): u = (p['read'] + k / 3) % 1; q = B(-w * .8 + 9 * k + 2 * math.sin(6 * u + k), -9); glyph(f, q[0], q[1] - 24 * u, k + int(p['read'] + k / 3) * 2, .8 * min(1, 5 * u) * (1 - u) ** .7)
        d = sleeve((-3, -28), p['e2'], h2, -.08); fingers(h2, d + .5, .10, 4, .26, 8)
    elif p['front'] or not p['tome']: d = sleeve((-3, -28), p['e2'], h2, -.08); fingers(h2, d, .04)
    # neck, like a heron that has stopped fishing
    n0, n1, n2 = T(2, -35), T(*p['neck']), K(4, 6); f.limb([n0, n1, n2], (5.4, 3.8, 3.6), SKIN, -.10, lambda t, d: -.16 * (np.sin(t * 34) > .72), n=40); f.form([T(-6, -37), T(-2, -41), T(7, -41), T(11, -36), T(3, -33.4)], ROBE, 3, .12)
    # head: bald, all nose and ears
    er = p['ears']; j = p['jaw']; tl = p['tail']
    f.form([K(5, -3), K(12, -13 - 5 * er), K(19 - 2 * er, -20 - 7 * er), K(27 - 5 * er, -22 - 9 * er) + (1,), K(25 - 3 * er, -12 - 6 * er), K(18, -3 - 2 * er), K(9, 3)], SKIN, 3, -.16)
    for s_, v in ((0, 0), (1, 5)): f.form(ribbon([K(9, -3), K(17, -1 + v + tl), K(24 + 2 * tl, 2 + v * 1.6 + 2.6 * tl), K(33 + 3 * tl - 4 * s_, 1 + v * 2.4 + 5 * tl)], (1.6, 2, 2.1, 1.3)), RIB, 2, .1 - .14 * s_)
    if j > .08: f.form([K(-10, 6), K(-10.4, 10 + 5 * j), K(-6, 13.6 + 7 * j), K(1, 11 + 5 * j), K(6, 4), K(0, 5)], SKIN, 4, -.05); f.flat(ring([K(-9, 6.6), K(-9, 9 + 4 * j), K(-5, 11 + 6 * j), K(0, 8 + 3 * j), K(1, 6)]), ROBE[0])
    h = f.form([K(-11, -5), K(-8, -12), K(0, -15), K(9, -12), K(13, -4), K(10, 3), K(4, 8), K(-3, 11 - 3 * min(1, 3 * j)), K(-9, 9.6 - 3 * min(1, 3 * j)), K(-10, 3)], SKIN, 9, .08); f.stroke([K(-6, 4), K(-3.6, 7)], SKIN[1], .6); f.stroke([K(3, 2), K(5, 5)], SKIN[1], .5); f.stroke([K(2.6, 3.4), K(3.4, 6)], SKIN[1], .5)
    if j <= .08: f.stroke([K(-9.4, 8), K(-5, 8.4), K(-.6, 6.8)], SKIN[0], .8)
    f.form([K(-8, -3), K(-13, -1), K(-18, 5), K(-20, 11), K(-17, 11.4), K(-13, 8), K(-7.4, 5.4)], SKIN, 3, .14); f.stroke([K(-16.6, 9.6), K(-13.4, 7.4), K(-11, 7)], SKIN[1], .6)
    f.form([K(-12.4, -6.4), K(-4, -8.4), K(5, -8.6), K(13.4, -6.4), K(13, -.6), K(5, -2), K(-4, -1.4), K(-12, .4)], RIB, 3, .02); f.stroke([K(-10, -4), K(-3, -5.4), K(4, -5)], RIB[0], .5); f.stroke([K(6, -6.6), K(10, -4), K(7, -3)], RIB[0], .5)          # a bookmark is as good a blindfold as any
    for u, w in ((-7.4, 2.2), (.6, 2.8)): q = K(u, -4.2); f.glow(np.clip(1.1 - np.hypot((X - q[0]) / w, (Y - q[1]) / (.5 + 2 * p['eyes'])), 0, 1) * (.35 + .9 * p['eyes']) * (p['eyes'] > .04), WORD)
    f.form([K(-6, -11), K(-3, -16), K(4, -17.6), K(10, -14), K(11.6, -9), K(3, -10.6)], INKB, 4, .10); q0, q1 = K(3, -17.2), K(9 + p['tas'], -18.6); q2 = K(12 + 2 * p['tas'], -14); f.stroke([q0, q1, q2], GOLD[1], .7, inside=np.ones((H, W), bool)); f.form([(q2[0] - 1.4, q2[1] - 1), (q2[0] + 1.4, q2[1] - 1), (q2[0] + 2 + p['tas'], q2[1] + 5), (q2[0] - 1.6 + p['tas'], q2[1] + 5)], GOLD, 2, .1)
    f.form([K(7, -1), K(12, -9 - 4 * er), K(21 - 2 * er, -14 - 8 * er), K(33 - 6 * er, -13 - 13 * er) + (1,), K(30 - 4 * er, -3 - 9 * er), K(22 - er, 4 - 4 * er), K(11, 6)], SKIN, 4, .10); f.form([K(11, -1), K(15, -7 - 3 * er), K(23 - 2 * er, -10 - 7 * er), K(29 - 5 * er, -10 - 11 * er) + (1,), K(25 - 3 * er, -2 - 7 * er), K(16, 3 - 2 * er)], ROBE, 3, .12, line=SKIN[1]); f.stroke([K(9, 3), K(12, 8), K(10, 11)], SKIN[4], .8); f.stroke([K(11, 3), K(14, 7)], SKIN[4], .7)
    if p['front'] and p['tome']: tome()
    if p['front'] or not p['tome']:
        d = sleeve((8, -29), p['e1'], h1, .06)
        if p['fing'] == 1:                                          # «Shhh»
            u = p['turn'] - 1.72; c, s = math.cos(u), math.sin(u); [f.limb([(h1[0] - 1 + k * .4, h1[1] + 1.4 - k * 2.3), (h1[0] - 5, h1[1] + 1 - k * 2.3), (h1[0] - 4.4 + .4 * k, h1[1] + 3 - k * 2.3), (h1[0] - 1.6, h1[1] + 2.8 - k * 2.3)], (1.5, 1.5, 1.3, 1.), SKIN, .10, n=18, line=SKIN[0]) for k in range(3)]; f.limb([(h1[0] - 1, h1[1] - 3), (h1[0] - 1 + c * 8, h1[1] - 3 + s * 8), (h1[0] - 1 + c * 15, h1[1] - 3 + s * 15)], (1.8, 1.6, 1.), SKIN, .16, n=24, line=SKIN[0])
        else: fingers(h1, d, .10)
    f.p = p; return f
LETTERS = ('111100110100111', '101101111101101', '111010010010111', '110101110101110', '111100100100111', '010101111101101', '111001010100111')
def glyph(f, x, y, n, k, z=1):                                      # a word gets out of the page now and then
    x, y = round(x), round(y); hot = np.zeros((H, W)); g = LETTERS[n % len(LETTERS)]
    for j, c in enumerate(g):
        if c == '1': hot = np.maximum(hot, np.where((np.abs(X - .5 - x - (j % 3) * z) < z * .55) & (np.abs(Y - .5 - y - (j // 3) * z) < z * .55), k, 0))
    f.glow(hot * (~f.solid), WORD)
def idle(i):
    t, b, l, l2, l3 = sway(i); rd = (t * 2) % 1; pk = 1. if i in (9, 10) else .5 if i in (8, 11) else 0.          # he reads a line, he reads another; something creaks, and he pricks up his ears
    return figure(top=(1.8 * l, 0), wob=.9 * l2, turn=-.02 * l2, neck=(-11 + .5 * l2, -34.5 - .8 * b), head=(-19 + .7 * l3, -41.5 - 1.1 * b, .05 * l3 - .06 * pk), ears=.12 * l2 + .8 * pk, eyes={15: .25, 16: .06, 17: .3}.get(i, .5 + .3 * pk), h1=(-27 + .7 * l3, -26 - .9 * b), e1=(3, -15 - .4 * b), h2=(-30 + 7 * min(rd / .85, (1 - rd) / .15), -17.4 - 1.6 * (rd > .85)), e2=(-14, -20 - .3 * b), op=(-32, -12 - .3 * b, -.10 + .02 * l2, 1.), tail=.5 * l3, hem=.7 * l3, tas=.8 * l3, worm=max(0., math.sin(tau * (t - .55))) if .55 < t else 0., read=t)
# somebody has drawn a card too loudly. The whole pile bends like a rod, and at the end of the rod there are a thousand pages
AT = steps(BASE, None, dict(top=(3, 0), turn=.04, head=(-17, -45, .10), neck=(-9, -36), ears=1.2, eyes=1., jaw=0., h1=(-24, -29), op=(-31, -14, -.05, .55), h2=(-28, -22), tail=-.6, tas=-.8), dict(top=(9, 0), turn=.14, wob=1.5, op=None, tome=(20, -58, .25), h1=(32, -48), e1=(29, -30), h2=(6, -52), e2=(3, -40), fing=0, head=(-15, -43, .06), eyes=1., ears=.2, jaw=.3, hem=-1., tail=-1.), dict(top=(17, 1), turn=.32, wob=2.5, tome=(27, -62, .70), h1=(37, -48), e1=(33, -28), h2=(12, -58), e2=(7, -44), head=(-14, -42, -.02), ears=-.3, jaw=.6, eyes=1.1, hem=-2., tail=-1.6, tas=-1.4),
    dict(top=(-14, -3), turn=-.22, wob=-2, tome=(-14, -82, -.35), h1=(0, -72), e1=(12, -52), h2=(-24, -70), e2=(-14, -50), head=(-22, -41, -.10), neck=(-12, -35), ears=-.6, jaw=1., eyes=1.2, hem=3., tail=1.6, tas=1.6), dict(top=(-42, 9), turn=-.74, wob=-4, front=1, tome=(-59, -31, -.16), h1=(-46, -21), e1=(-20, -14), h2=(-46, -38), e2=(-24, -34), head=(-25, -45, .24), neck=(-13, -39), ears=.9, jaw=1.1, hem=5., tail=2.6, tas=2.), dict(top=(-38, 6), turn=-.66, wob=2, tome=(-58, -30, -.24), h1=(-45, -21), h2=(-46, -36), ears=-.2, jaw=.6, hem=1., tail=-.6, tas=-1.),
    dict(top=(-13, 0), turn=-.20, wob=3, tome=(-36, -17, -.30), h1=(-22, -14), e1=(-2, -12), h2=(-27, -26), e2=(-14, -26), head=(-20, -43, .02), neck=(-11, -35), ears=.3, jaw=.2, eyes=.9, hem=-1.6, tail=-1.2, tas=.6), dict(top=(8, 0), turn=.07, wob=-3, tome=(-31, -14, -.16), h1=(-16, -14), e1=(3, -13), h2=(-22, -22), e2=(-13, -22), head=(-18, -43, .06), ears=.2, jaw=0., eyes=.7, hem=-1., tail=-.8, tas=-.6), dict(BASE, top=(-3, 0), turn=-.03, wob=1.5, op=(-32, -13, -.12, .6), h2=(-28, -19), h1=(-23, -22), eyes=.6, hem=.6, tail=.6))
def attack(i):
    f = idle(0) if i == 0 else figure(**AT[i])
    if i == 4: lit = f.lit.copy(); sweep(f, CX - 18, GROUND - 76, 52, 5.9, 4.3, 17, 1.); f.lit = lit | f.lit & ~f.solid
    if i == 5: f.glow(blast(CX - 112, GROUND - 8, 21, 1.1, 5, .8) * (~f.solid), WORD); dust(f, CX - 100, GROUND - 1, 9, 26, 1.1, 2); [glyph(f, CX - 126 + 11 * k, GROUND - 34 - (k * 13) % 23, k, .8) for k in range(6)]
    if i == 6: dust(f, CX - 100, GROUND - 2, 9, 31, .8, 2); [glyph(f, CX - 132 + 13 * k, GROUND - 46 - (k * 13) % 27, k + 1, .5) for k in range(6)]
    return f
# he shuts the book in front of your nose. What was inside stays outside, looking after him
CT = steps(BASE, None, dict(head=(-17, -44, .08), op=(-33, -15, -.04, 1.), h2=(-26, -20), h1=(-30, -14), e1=(2, -11), fing=0, ears=.4, eyes=.8), dict(op=(-34, -23, .0, 1.), h2=(-24, -28), h1=(-36, -19), head=(-14, -45, .20), neck=(-8, -36), top=(4, 0), turn=.05, ears=.7), dict(op=None, front=1, tome=(-33, -25, -1.30), h2=(-42, -30), e2=(-20, -32), h1=(-27, -17), e1=(1, -12), head=(-13, -43, .10), top=(-3, 1), wob=2.5, ears=-1., eyes=.1, tail=1.6, hem=2., tas=1.6),
    dict(op=None, front=1, tome=(-24, -23, -.10), h1=(-20, -15), e1=(3, -10), h2=(-30, -30), e2=(-14, -30), head=(-15, -39, .02), neck=(-9, -34), top=(0, 0), wob=-1.5, eyes=.6, ears=-1.2, tail=-.6, hem=-1.), dict(wob=.6, head=(-15, -38.5, .04), eyes=.9), dict(wob=0., eyes=1., ears=-.9), dict(eyes=1., ears=-.6, head=(-15, -39, .02)), dict(eyes=.9, ears=0., head=(-16, -40, .0)), dict(BASE, op=(-31, -14, -.10, .45), h1=(-25, -20), fing=0, h2=(-27, -21), eyes=.7), dict(BASE, op=(-32, -12.4, -.10, .85), h1=(-26, -24)), None)
def cast(i):
    if i in (0, 11): return idle(0)
    f = figure(**CT[i]); k = {4: .55, 5: .85, 6: .9, 7: .8, 8: .5, 9: .25}.get(i, 0)
    if i in (3, 4, 5): dust(f, CX - 30, GROUND - 60, 10, (0, 0, 0, 20, 32, 40)[i], (0, 0, 0, 1.3, 1.1, .7)[i], 3, up=.7)
    if k:
        for n in range(12): a = n * tau / 12 + i * .22; glyph(f, CX - 4 + (50 + 4 * math.sin(3 * a)) * math.cos(a) - 3, GROUND - 56 + 42 * math.sin(a) - 4, n + n // 5, k * (.7 + .3 * math.sin(a * 2 + i)), 2 if n % 3 == 0 else 1)
    return f
HT = steps(BASE, dict(top=(10, 0), turn=.18, wob=4, head=(-12, -43, .42), neck=(-7, -36), jaw=.9, ears=-1.2, eyes=.1, fing=0, h1=(-24, -44), e1=(3, -30), op=(-40, -24, .35, 1.), h2=(-26, -34), e2=(-12, -28), tail=-2., hem=-3., tas=-2.), dict(top=(18, 0), turn=.30, wob=6, head=(-9, -42, .60), jaw=1.1, ears=-1.6, eyes=.05, h1=(-20, -52), e1=(5, -36), op=(-46, -34, .75, .9), h2=(-24, -42), tail=-3., hem=-4.), dict(top=(-5, 0), turn=-.06, wob=-6, head=(-18, -42, .10), neck=(-10, -35), jaw=.5, ears=.6, eyes=.7, h1=(-26, -32), e1=(3, -18), op=(-37, -20, .10, 1.), h2=(-28, -25), tail=1.6, hem=2., tas=1.6), dict(top=(5, 0), turn=.04, wob=4, head=(-18, -43, .04), jaw=.15, ears=1., eyes=1., h1=(-25, -25), e1=(3, -15), op=(-33, -14, -.05, 1.), h2=(-29, -19), tail=-.8, hem=-1., tas=-.8), dict(BASE, top=(-2, 0), wob=-2, ears=.6, eyes=.8, tail=.4), dict(BASE, wob=1., ears=.2), None)
def hurt(i): return idle(0) if i == 6 else figure(**HT[i])
FLOOR = [(-4., 0., 0.), (14., -8., .10), (-32., 0., -.16), (42., 0., -.10), (-50., -2., .20), (33., -6., .30)]
# the pile gives way; the last volume to come down shuts on him, and there is silence at last
DT = steps(BASE, dict(HT[0]), dict(HT[1]), dict(HT[2], ears=1., op=None, h2=(-34, -34), h1=(-30, -29)), dict(top=(9, 0), wob=9, turn=.1, head=(-14, -44, .1), jaw=.6, ears=1.2, eyes=1.1, h1=(-20, -52), e1=(6, -38), h2=(-32, -44), e2=(-15, -34), tail=-1.), dict(top=(2, -39), turn=-.1, pile=[(0., 0., 0.), (8., -8., .05), (-12., -14., -.10), (16., -21., .20), (-18., -28., -.26), (10., -36., .3)], tome=(-14, -84, .5), front=1, h1=(-8, -56), h2=(-32, -52), jaw=.9), dict(top=(2, -30), turn=.12, pile=[(-2., 0., 0.), (12., -8., .10), (-24., -8., -.3), (30., -12., .5), (-34., -16., -.7), (26., -22., .7)], tome=(-15, -76, .2), h1=(-4, -52), h2=(-34, -46), hem=-3., tail=-3., ears=1.4), dict(top=(0, -18), turn=.04, pile=[(-4., 0., 0.), (14., -8., .10), (-31., -2., -.24), (40., -3., .2), (-46., -8., -.3), (32., -9., .5)], tome=(-14, -64, .0), h1=(-14, -36), e1=(5, -18), h2=(-34, -30), e2=(-14, -24), hem=-1., ears=.8, jaw=.5, eyes=.8),
    dict(top=(0, -14), turn=0., pile=FLOOR, tome=(-15, -50, -.06), head=(-18, -34, -.08), neck=(-10, -29), ears=-1.4, jaw=.2, eyes=.2, h1=(-22, -12), e1=(5, -10), h2=(-32, -12), e2=(-14, -16), tail=2., hem=2.), dict(top=(0, -12), tome=(-15, -46, -.12), head=(-18, -30, -.14), neck=(-10, -27), ears=-1.7, jaw=0., eyes=.35, h1=(-23, -6), h2=(-33, -6), tail=.6, hem=0.), dict(tome=(-15, -45, -.10), head=(-18, -29, -.12), eyes=.2, tail=0.), dict(eyes=.1), dict(eyes=0.))
def death(i):
    f = figure(**DT[min(i, len(DT) - 1)])
    if i in (6, 7, 8): dust(f, CX - 4, GROUND - 1, 11, 46, 1.1 - .3 * (i - 6), 4)
    if 8 <= i <= 12: [glyph(f, CX - 40 + 17 * k + 3 * math.sin(i + k), GROUND - 56 - 9 * (i - 8) - (k * 13) % 17, k, .6 - .1 * (i - 8)) for k in range(5)]
    f.gone = {11: .10, 12: .27, 13: .47, 14: .68, 15: .90, 16: 9}.get(i, 0); return f
CLIPS = dict(idle=(idle, 24), attack=(attack, 10), cast=(cast, 12), hurt=(hurt, 7), death=(death, 17)); STRIKES = dict(attack=[5]); VOICE, LIGHT, BITS = 'grimoire', WORD, PAGE
