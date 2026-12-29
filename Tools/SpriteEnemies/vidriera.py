"""Santo de Vidriera: eight hundred years standing in the same window. He has only come down to stretch his legs; mind the edges."""
import kit; CANVAS = (284, 176, 168, 154); kit.canvas(*CANVAS)
from kit import *
RUBY = ramp('4a0820', '9c1430', 'e63440', 'ff8c72'); COBALT = ramp('101650', '2040ae', '3f82ee', 'a2d8ff'); AMBER = ramp('6a300c', 'c87c1c', 'ffc944', 'fff3b0'); LEAF = ramp('08382e', '178a54', '48d07c', 'c4ffc0'); PLUM = ramp('2c0c4a', '6a26a4', 'b05ee6', 'ecbcff'); FLESH = ramp('7a4a3c', 'cc9470', 'f6d4a6', 'fff6de'); PEARL = ramp('4c5c8c', '90aad2', 'dcebf8', 'ffffff'); LEAD = ramp('0b0912', '24222f', '55536a', '9c9cb2')
PALETTE = RUBY + COBALT + AMBER + LEAF + PLUM + FLESH + PEARL + LEAD
#  turn: he is flat, and this is how much of him is seen (1 facing us, .2 almost edge on); s1, e1, h1: the arm with the blade (elbow and hand); a: where the blade points (pi/2 up, pi left); e2, h2, a2: the hand that blesses; head: place and turn; halo: how it spins; burst: how far apart his panes are; shine: where the light goes through him; day: how much light there is behind
BASE = dict(x=0., y=0., lean=0., sq=1., turn=1., head=(0., 0., 0.), halo=0., e1=(-20., -43.), h1=(-32., -49.), a=1.66, e2=(28., -47.), h2=(31., -64.), a2=1.45, hem=0., eyes=.62, jaw=0., burst=0., fall=0., shine=-1., day=0., blade=1., crack=0)
def figure(**kw):
    p = dict(BASE); p.update(kw); f = Fig(); at = bend(p['x'], p['y'], p['lean'], p['sq'], p['turn'], tall=95, dip=.05); P = lambda *L: [at(q) for q in L]; n = [0]; o = at((0, -48)); hm = p['hem']; D = lambda *L: [(x + hm * max(0, (y + 40) / 40) ** 1.4, y) for x, y in L]
    wave = np.exp(-(((X + Y * .55) - (CX - 90 + 190 * p['shine'])) / 9) ** 2) * .42 if p['shine'] >= 0 else 0
    def glass(q, r, v=.55, wide=1, flat_=False):                   # one pane: its lead round it, and the light that comes through from behind
        k = n[0]; n[0] += 1; b = p['burst']; q = list(q); mx, my = sum(z[0] for z in q) / len(q), sum(z[1] for z in q) / len(q)
        if b > 0 or p['fall'] > 0:
            w = (k * 37 % 19) / 19; dx, dy = (mx - o[0]) * b * (.7 + .5 * w), (my - o[1]) * b * (.6 + .5 * w) + 0; g = p['fall']; low = max(z[1] for z in q); t = max(0, g - .35 * w - .3 * max(0, (GROUND - my) / 110)); drop = min(130 * t * t, max(0, GROUND - low - dy - (k % 4))); dx += (w - .5) * 34 * min(1, t * 1.3); u = (w - .5) * (2.2 * b + 3.4 * min(1, t)) * (1 if k % 2 else -1); c, s = math.cos(u), math.sin(u); q = [(mx + dx + (a - mx) * c - (e - my) * s, my + dy + drop + (a - mx) * s + (e - my) * c) for a, e in q]; my += dy + drop
        m = poly(q) & (Y < GROUND + .5); z = kit.box(min(t[0] for t in q), min(t[1] for t in q), max(t[0] for t in q), max(t[1] for t in q)); M, x, y = m[z], X[z], Y[z]
        if not M.any(): return m
        A = np.pad(M, 1); e = M & ~(A[:-2, 1:-1] & A[2:, 1:-1] & A[1:-1, :-2] & A[1:-1, 2:]); up = e & (~A[1:-1, :-2] | ~A[:-2, 1:-1]); C = f.rgb[z]; C[e] = LEAD[1]; C[up] = LEAD[2] if wide else LEAD[1]
        g = M & ~e; v = v + .17 * np.sin(x * .32 + y * .13 + k * 2.1) + .16 * (noise(x * .24 + k * 9, y * .11, 6) - .5) - .012 * (y - my) + (wave[z] if np.ndim(wave) else 0) + (.42 if r is not FLESH else .16) * p['day']; C[g] = np.array(r, np.uint8)[np.clip(np.floor(np.clip(v, 0, .999) * 4 + (BAYER[z] - .5) * .7), 0, 3).astype(int)[g]]; f.rgb[z] = C; f.solid |= m; f.lit &= ~m; return m
    def blessed(o, u, op):                                         # two fingers up, as in the window
        c, s = math.cos(u), -math.sin(u); Q = lambda *L: [(o[0] + a * c + b * s, o[1] + a * s - b * c) for a, b in L]
        glass(Q((-3, -3.6), (3, -4), (12, -3.6), (12.4, -1), (5, -.4), (5, 3.8), (-3, 3.6)), FLESH, .74); 
        if p['fall'] < .05: f.flat(poly(Q((4, .2), (11, .8), (11, 3), (4, 3.4))), FLESH[2]); f.stroke(Q((3, 0), (12, -.2)), LEAD[1], .5)
    def sleeve(s0, e, h, r, out, w=5., lip=11):                    # shoulder, elbow, wrist; the cloth hangs away from the arm, to the side `out`
        s0, e, h = at(s0), at(e), at(h); u = math.atan2(e[1] - s0[1], e[0] - s0[0]); v = math.atan2(h[1] - e[1], h[0] - e[0]); a, b = (-math.sin(u) * w, math.cos(u) * w), (-math.sin(v), math.cos(v))
        if b[1] * 1.5 + b[0] * out < 0: b = (-b[0], -b[1])
        if a[0] * b[0] + a[1] * b[1] < 0: a = (-a[0], -a[1])
        m = lambda k: (h[0] + (e[0] - h[0]) * k, h[1] + (e[1] - h[1]) * k); g = abs(b[1]); tip = (m(.3)[0] + b[0] * lip, m(.3)[1] + b[1] * lip + 3 * g)
        glass([(s0[0] - a[0], s0[1] - a[1]), (e[0] - b[0] * 4.6, e[1] - b[1] * 4.6), (e[0] + b[0] * 7, e[1] + b[1] * 7), (s0[0] + a[0] * 1.2, s0[1] + a[1] * 1.2)], r, .42)
        glass([(e[0] - b[0] * 4.6, e[1] - b[1] * 4.6), (h[0] - b[0] * 3.4, h[1] - b[1] * 3.4), (h[0] + b[0] * 4, h[1] + b[1] * 4), tip, (e[0] + b[0] * 7, e[1] + b[1] * 7)], r, .62)
        q = [(h[0] - b[0] * 2.6, h[1] - b[1] * 2.6), (h[0] + b[0] * 4, h[1] + b[1] * 4), tip]
        if p['fall'] < .05: f.stroke([(x + (e[0] - h[0]) * .10, y + (e[1] - h[1]) * .10) for x, y in q], AMBER[2], 1.)
    # the halo: the rose window came down with him
    hx_, hy_, r = p['head']; hc = (3 + hx_ * .7, -81 + hy_ * .8)
    for k in range(12):
        a = p['halo'] + tau * k / 12; z = tau / 24; R = 20; q = lambda d, t: (hc[0] + d * math.cos(t), hc[1] + d * math.sin(t)); glass(P(q(9, a - z), q(R - 1, a - z), q(R + 1.4, a), q(R - 1, a + z), q(9, a + z)), (AMBER, RUBY, AMBER, COBALT)[k % 4], .66)
    if p['fall'] < .05: f.flat(np.hypot((X - at(hc)[0]) / max(.2, p['turn']), Y - at(hc)[1]) < 10, AMBER[1])
    for k in (1, 4, 6, 9, 11) if p['fall'] < .05 else (): a = p['halo'] + tau * (k + .5) / 12; u, v = at((hc[0] + 20 * math.cos(a), hc[1] + 20 * math.sin(a))), at((hc[0] + (24.5 if k % 2 else 22.5) * math.cos(a), hc[1] + (24.5 if k % 2 else 22.5) * math.sin(a) + 1)); f.limb([u, v], (1.1, .7), LEAD, .1, n=8)          # ends of lead, torn from the wall
    sleeve((12, -61), p['e2'], p['h2'], PLUM, 1); blessed(at(p['h2']), p['a2'], 0)
    # mantle behind, robe and stole: big panes, hem broken where the sill was
    glass(P((13, -50), (22, -45), *D((27, -26), (17, -20))), RUBY, .5); glass(P(*D((17, -20), (27, -26), (32, -6), (24, 0), (19, -6))), RUBY, .4)
    glass(P((-12, -48), (-19, -42), *D((-25, -24), (-13, -20))), RUBY, .62); glass(P(*D((-13, -20), (-25, -24), (-28, -5), (-21, -1), (-15, -7))), RUBY, .52)
    glass(P((-9, -39), (0, -38), *D((-1, -19), (-14, -20))), COBALT, .66); glass(P((0, -38), (11, -40), *D((17, -20), (-1, -19))), COBALT, .5); glass(P(*D((-14, -20), (-1, -19), (-3, -4), (-9, .4), (-16, -5))), COBALT, .56); glass(P(*D((-1, -19), (8, -20), (9, -6), (4, .4), (-3, -4))), LEAF, .6); glass(P(*D((8, -20), (17, -20), (20, -5), (14, .4), (9, -6))), COBALT, .44)
    glass(P((-10, -61), (2, -63), (0, -50), (-9, -46)), COBALT, .66); glass(P((2, -63), (13, -61), (13, -46), (0, -50)), COBALT, .52); glass(P((-9, -46), (0, -50), (0, -38), (-10, -38)), LEAF, .6); glass(P((0, -50), (13, -46), (12, -39), (0, -38)), LEAF, .46)
    glass(P((-11, -42), (0, -40.6), (13, -43), (13, -37.4), (0, -35), (-11, -36.4)), AMBER, .62)
    glass(P((-2, -56), (3, -51), (-1, -45), (-6, -50)), AMBER, .8)
    glass(P((-3, -69), (-14, -66), (-20, -55), (-15, -45), (-9, -50), (-7, -61)), RUBY, .7); glass(P((7, -69), (17, -66), (24, -54), (22, -43), (13, -47), (11, -60)), RUBY, .5)
    # head: a face painted on yellow glass, and a beard of three splinters
    hd = about((1, -69), r, (hx_, hy_)); K = lambda *L: P(*[hd((1 + q[0], -79 + q[1])) for q in L]); j = p['jaw'] * 4
    glass(K((3, -11), (11, -7), (13, 4), (10, 15), (5, 10), (7, 0)), PEARL, .5); fc = glass(K((-9, -6), (-4, -10), (4, -10), (8, -5), (8, 5), (4, 9), (-6, 9), (-10, 3)), FLESH, .72, 0)
    glass(K((-9, -6), (-10, -9), (-4, -13), (4, -13), (11, -7), (8, -5), (4, -10), (-4, -10)), PEARL, .7, 0)
    glass(K((-10, 5 + j), (-5, 7 + j), (-5, 18 + j), (-9, 13 + j)), PEARL, .72, 0); glass(K((3, 7 + j), (9, 4), (8, 13 + j), (3, 18 + j)), PEARL, .5, 0); glass(K((-5, 7 + j), (3, 7 + j), (3, 18 + j), (-1, 24 + j), (-5, 18 + j)), PEARL, .64, 0)
    if p['burst'] < .5 and p['fall'] < .3:
        if j > .5: f.flat(ring(K((-6, 5.4), (-1.6, 4.4), (3.4, 5.6), (2.6, 6 + j), (-1.6, 7 + j), (-5.4, 6 + j))), LEAD[0])
        else: f.stroke(K((-5.4, 6), (-1.6, 5.4), (2.4, 6.2)), FLESH[0], .7)
        f.stroke(K((-3.4, -4), (-4.6, 1), (-6, 3), (-3, 3.6)), FLESH[0], .6)
        f.stroke(K((-7.6, 5), (-4, 4), (-1.6, 4.8), (2, 4), (6.4, 5.4)), PEARL[2], 1.)
        for x, w in ((-6., 2.5), (2.8, 3.1)):
            q = K((x, -1.2))[0]; o_ = p['eyes']; e = (np.hypot((X - q[0]) / (w + .4), (Y - q[1]) / (.6 + 1.9 * o_)) < 1); f.flat(e, LEAD[0]); f.glow(np.where(e & (np.abs(X - q[0]) < w) & (np.abs(Y - q[1]) < 1.8 * o_), .62 + .3 * (Y < q[1]), 0), DAYLIGHT); f.flat((np.abs(X - q[0] + .8) < 1.1) & (np.abs(Y - q[1]) < 1.6 * o_ + .3), COBALT[0]); f.stroke(K((x - w - .8, -3.2 + .4 * (x > 0)), (x, -4.8 - .8 * o_), (x + w + .8, -3.6)), FLESH[0], .8)
    # the blade: ruby, with a thread of every other colour near the hand
    s0 = (-13, -59); h = at(p['h1']); u = p['a']; c, s = math.cos(u), -math.sin(u); Q = lambda *L: [(h[0] + a * c + b * s, h[1] + a * s - b * c) for a, b in L]; B = p['blade']
    if B > .05:
        for z0, z1, w0, w1, rr in ((5, 11, 3.6, 4.2, AMBER), (10, 25, 4.2, 4., RUBY), (24, 38, 4., 3.4, RUBY)): glass(Q((z0 * B, -w0), (z1 * B, -w1), (z1 * B + 2, w1), (z0 * B - 1, w0)), rr, .68)
        glass(Q((37 * B, -3.4), (50 * B, .6), (39 * B, 3.4)), RUBY, .8); glass(Q((2, -8), (6, -7), (6, 7), (2, 8), (3, 0)), COBALT, .62)
    if p['fall'] < .05: f.stroke(Q((9, -1.4), (44 * B, -1)), RUBY[3], .6); f.limb(Q((3, 0), (-8, 0)), (1.7, 1.5), LEAD, .2, n=12); q = Q((-9.4, 0))[0]; f.orb(q[0], q[1], 2.4, 2.4, AMBER, .2, line=LEAD[0])
    sleeve(s0, p['e1'], p['h1'], LEAF, -1); glass(Q((-3.4, -4), (3, -4.4), (4.4, 0), (3, 4.4), (-3.4, 4)), FLESH, .72)
    if p['fall'] < .05: f.stroke(Q((0, -3), (0, 3.4)), FLESH[0], .5)
    CR = (((-14, -62), (-6, -56), (-9, -50), (2, -44)), ((10, -62), (7, -54), (14, -48)), ((-4, -36), (2, -28), (-3, -20), (5, -12)), ((-20, -34), (-16, -26), (-22, -18)), ((-7, -88), (-2, -80), (-6, -74)), ((20, -36), (24, -26), (18, -14)), ((2, -44), (9, -36), (4, -28)))
    for L in CR[:p['crack']]: L = P(*L); [f.stroke([a, b], PEARL[3], .55, n=14) for a, b in zip(L, L[1:])]
    f.p = p; return f
DAYLIGHT = ramp('4a68b0', '9cc4f4', 'e4f4ff', 'ffffff')
def idle(i):                                                       # so many years in one posture: he cracks his neck, and it sounds like a glass
    t, b, l, l2, l3 = sway(i); nk = {13: .3, 14: .8, 15: 1.15, 16: 1.1, 17: .5, 18: .1}.get(i, 0)
    f = figure(lean=1.2 * l, sq=1 + .008 * b, turn=1 - .035 * (1 + l2) * .5, head=(.5 * l2 + 1.6 * nk, -.4 * b + .4 * nk, .02 * l2 + .20 * nk), halo=.05 * l3 + .10 * nk, h1=(-32, -49 - .9 * l2), a=1.66 + .035 * l3, h2=(31 + .4 * l3, -64 - .9 * l2 - 1.5 * nk), a2=1.45 - .06 * l3, hem=.9 * l3, eyes={6: .4, 7: .1, 8: .5, 14: .3, 15: .12, 16: .3}.get(i, .62), shine=(i - 1) / 11 if 1 <= i <= 11 else -1)
    if i in (15, 16): x, y = CX + 12, GROUND - 71; sparks(f, [(x + 1, y, 1.2), (x + 5 + 3 * (i - 15), y - 4 - 2 * (i - 15), .9), (x + 6 + 2 * (i - 15), y + 2, .8)], DAYLIGHT)
    return f
AT = steps(BASE, None, dict(lean=4, sq=.98, turn=.88, head=(1, 0, .06), h1=(-29, -52), a=1.48, eyes=.75, h2=(30, -60), a2=1.2, hem=-2), dict(x=6, lean=7, sq=.97, turn=.56, head=(2, 1, .08), e1=(-20, -48), h1=(-26, -59), a=1.30, halo=.3, h2=(28, -54), a2=.8, hem=-4, shine=.3), dict(x=11, y=2, lean=7, sq=1.02, turn=.17, head=(1, 0, .04), h1=(-24, -64), a=1.15, halo=.7, eyes=1., hem=-6, shine=.55), dict(x=-24, y=7, lean=-12, sq=1.03, turn=.96, head=(-2, 0, -.06), e1=(-29, -58), h1=(-42, -66), a=2.15, halo=1.15, eyes=1.1, jaw=.6, h2=(34, -44), e2=(26, -44), a2=-.2, hem=9, shine=-1.),
    dict(x=-36, y=0, lean=-19, sq=.95, turn=1.04, head=(-4, 2, -.12), e1=(-30, -47), h1=(-45, -40), a=3.42, halo=1.5, jaw=1., h2=(37, -52), a2=.2, hem=13, burst=.05), dict(lean=-17, h1=(-43, -36), a=3.62, hem=8, burst=.02, jaw=.5, halo=1.57), dict(x=-22, y=2, lean=-6, sq=.99, turn=.8, head=(-1, 0, -.02), e1=(-25, -45), h1=(-37, -45), a=2.7, eyes=.8, jaw=0., h2=(32, -56), e2=(28, -46), a2=.9, hem=-3, burst=0.), dict(x=-9, y=1, lean=1, turn=.9, e1=(-21, -43), h1=(-33, -48), a=1.95, h2=(31, -61), e2=BASE['e2'], a2=1.3, hem=-2, eyes=.62, head=(0, 0, .02)), dict(x=-1, y=0, lean=.6, turn=.97, h1=(-32, -48.6), a=1.72, h2=(31, -63), a2=1.42, hem=-.6))
def attack(i):
    f = idle(0) if i == 0 else figure(**{**AT[i], 'halo': AT[i]['halo'] if i < 7 else 0.})
    if i in (4, 5, 6):                                             # the edge drags every colour it has
        for k, r in enumerate((RUBY, AMBER, LEAF, COBALT, PLUM)): sweep(f, CX - 48 - (10 if i > 4 else 0), GROUND - 58 + (8 if i > 4 else 0), 80 - 6 * k, *((5.2 - .05 * k, 4.1) if i == 4 else (4.5 - .06 * k, 2.86) if i == 5 else (3.5, 2.7)), 5.4, (.95, 1., .55)[i - 4], r)
    if i == 5: x, y = CX - 122, GROUND - 26; f.glow(blast(x, y, 13, 1., 3), DAYLIGHT); [f.flat(poly([(x + a, y + b), (x + a + 3 + c, y + b + 1.5), (x + a + 1, y + b + 5)]), r[2]) for a, b, c, r in ((-10, -18, 1, RUBY), (6, -20, 0, AMBER), (14, -8, 1, COBALT), (-15, 8, 0, LEAF), (8, 10, 1, RUBY))]
    if i == 6: x, y = CX - 122, GROUND - 24; [f.flat(poly([(x + a, y + b), (x + a + 3 + c, y + b + 1.5), (x + a + 1, y + b + 5)]), r[1]) for a, b, c, r in ((-16, -24, 1, RUBY), (4, -30, 0, AMBER), (24, -12, 1, COBALT), (-21, 12, 0, LEAF), (10, 17, 1, RUBY))]
    return f
CT = steps(BASE, None, dict(sq=.98, head=(1, 1, .10), eyes=.3, h2=(31, -58), a2=1.2, h1=(-31, -47)), dict(sq=.97, lean=2, head=(2, 1, .16), eyes=.08, e2=(28, -50), h2=(28, -68), a2=1.5, h1=(-31, -45), a=1.8, day=.15), dict(sq=1.01, lean=-1, y=2, head=(0, -1, -.02), e2=(26, -58), h2=(27, -78), a2=1.6, e1=(-23, -44), h1=(-35, -46), a=2., day=.45, burst=.05, halo=.15), dict(y=4, eyes=1., burst=.13, day=.8, halo=.3, h2=(27, -81), h1=(-37, -45), a=2.2), dict(burst=.17, day=1., y=5, halo=.42), dict(burst=.18, halo=.5), dict(burst=.16, halo=.55, day=.9), dict(burst=.09, day=.6, halo=.58, y=3), dict(y=0, sq=.98, burst=.02, day=.25, eyes=.7, halo=.1, h2=(30, -72), e2=(28, -50), h1=(-34, -47), a=1.9, e1=BASE['e1']), dict(sq=1., burst=0., day=.05, halo=0., lean=0, eyes=.62, h2=(31, -66), e2=BASE['e2'], h1=(-32, -48.6), a=1.70, head=(0, 0, 0)), None)
def cast(i):
    if i in (0, 11): return idle(0)
    f = figure(**CT[i]); k = {3: .35, 4: .75, 5: 1., 6: 1., 7: .85, 8: .5}.get(i, 0)
    if k:                                                          # white light comes in behind him and goes out in five colours
        d = (X - CX) * .42 + (Y - GROUND + 54); f.glow(np.where((X > CX) & (X < CX + 68 * k) & (np.abs(d + (X - CX) * .5) < 13 + (X - CX) * .10) & (BAYER < 1.8 * (1 - (X - CX) / (68 * k))), .55 + .3 * k, 0) * (~f.solid), DAYLIGHT)
        for n, r in enumerate((RUBY, AMBER, LEAF, COBALT, PLUM)):
            u = np.clip((CX - 6 - X) / (112 * k), 0, 2); mid = GROUND - 78 + n * 11 + u * (13 + 15 * n) * k; w = 4.4 + 3.2 * u; q = np.abs(Y - mid) / w; g = (X < CX - 4) & (u < 1) & (q < 1) & (Y < GROUND + 1); f.glow(np.where(g & (BAYER < 2.1 * (1 - u) * (1 if q is None else 1.25 - .5 * q)), .50 + .34 * (q < .55) - .20 * u, 0) * (~f.solid), r)
    return f
HT = steps(BASE, dict(x=6, lean=13, sq=.99, head=(3, -2, .28), eyes=1.1, jaw=1., burst=.12, e1=(-23, -52), h1=(-34, -64), a=1.2, e2=(29, -56), h2=(36, -72), a2=1., hem=-6, halo=.2, crack=3), dict(x=13, y=3, lean=19, head=(4, -2, .4), burst=.20, h1=(-32, -71), a=.95, h2=(35, -78), hem=-10, halo=.4, crack=5), dict(x=13, y=0, lean=8, sq=.96, turn=.9, head=(2, 0, .12), burst=.08, eyes=.8, jaw=.4, e1=(-22, -46), h1=(-32, -55), a=1.4, h2=(33, -64), a2=1.3, hem=4, halo=.2, crack=5), dict(x=8, lean=-2, sq=.98, turn=.95, head=(-1, 1, -.08), burst=.03, eyes=.5, jaw=0., h1=(-33, -48), a=1.7, e1=BASE['e1'], h2=(31, -61), e2=BASE['e2'], hem=3, halo=0., crack=3), dict(x=4, lean=1, sq=1., turn=1., head=(0, 0, .02), burst=.01, hem=-1, crack=1), dict(x=1, lean=0, burst=0., eyes=.62, hem=0, h2=(31, -63), crack=0), None)
def hurt(i): return idle(0) if i == 6 else figure(**HT[i])
DT = steps(BASE, dict(HT[0]), dict(HT[1]), dict(HT[2], crack=7), dict(x=11, lean=2, turn=1., head=(0, 1, -.10), burst=.03, eyes=.9, jaw=.3, e1=(-20, -44), h1=(-31, -46), a=1.9, e2=(24, -46), h2=(17, -52), a2=2.4, hem=1, crack=7, halo=.1), dict(lean=0, head=(-1, 2, -.18), burst=.06, eyes=.5, jaw=0., shine=.35), dict(burst=.08, eyes=.15, day=.5, shine=.7, y=1), dict(burst=.10, fall=.32, day=.3, shine=-1., crack=0), dict(burst=.12, fall=.68, day=.1), dict(fall=1.0, burst=.13, day=0.), dict(fall=1.3, burst=.13), dict(fall=1.6, burst=.13, shine=.2), dict(shine=.35), dict(shine=.5), dict(shine=.65))
def death(i):
    f = figure(**DT[min(i, len(DT) - 1)])
    if i in (6, 7, 8, 9): m = f.solid & (noise(X * 1.3 + i * 5, Y * 1.3, 40 + i) > .955); f.glow(m * .95, DAYLIGHT); sparks(f, [(CX + 10 + 44 * math.cos(k * 1.9 + i), GROUND - 8 - 26 * abs(math.sin(k * 2.7 + i)), 1.1 if k % 2 else .8) for k in range(7)], DAYLIGHT)
    f.gone = {11: .10, 12: .27, 13: .47, 14: .68, 15: .90, 16: 9}.get(i, 0); return f
CLIPS = dict(idle=(idle, 24), attack=(attack, 10), cast=(cast, 12), hurt=(hurt, 7), death=(death, 17)); STRIKES = dict(attack=[5]); VOICE, LIGHT, BITS = 'glassgolem', DAYLIGHT, COBALT
