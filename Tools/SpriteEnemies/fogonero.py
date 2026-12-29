"""Fogonero Sin Turno: the boiler went out years ago and nobody told him. The goggles have left him the only clean place on his face."""
import kit; CANVAS = (280, 152, 162, 132); kit.canvas(*CANVAS)
from kit import *
RED = ramp('230a1c', '581a2c', '943338', 'c75a4a', 'ec9a76'); SOOT = ramp('0d0e1c', '1d2136', '353c56', '586382', '8b98ae'); CLEAN = ramp('5c2c3a', 'ac6a5e', 'e2a886', 'fbdcb8'); TROU = ramp('16131c', '342c30', '5e4e40', '8c7650', 'b8a06c'); STEEL = ramp('171a2c', '3c435c', '727c94', 'b4bdc8', 'f2f2ea'); WOOD = ramp('24121a', '62381f', 'a86c30', 'dca454'); COAL = ramp('07060f', '1a1829', '3a374f', '74728e'); PAPER = ramp('5e5060', 'b0a08e', 'e6d8b6', 'fffae6'); ASH = ramp('3a3448', '78707e', 'b8b0ae', 'e8e2d6')
PALETTE = RED + SOOT + CLEAN + TROU + STEEL + WOOD + COAL + PAPER + ASH
#  sv: the neck of the shovel (where the blade begins) and where the shaft points; load: how much coal is on it; g: how far down the shaft each hand holds; near: the near hand somewhere else (x, y, how much); en, ef: near and far elbow
#  head: where and turned; hunch: how much the back gives; lid: 0 asleep, 1 awake; jaw; slip: the ribbon of his time card; rag: the cloth in his hand; f1, f2: near and far boot
BASE = dict(x=0., y=0., lean=0., sq=1., wide=1., sv=(-31., -9., 2.64), load=1., g=(60., 24.), near=(0., 0., 0.), en=(28., -56.), ef=(-17., -44.), head=(0., 0., 0.), hunch=0., lid=.62, jaw=0., brow=0., slip=0., rag=0., f1=(13., 0.), f2=(-7., 0.), hot=.5, cap=(0., 0., 0.), lumps=(), sweat=(), t=0., sit=0)
def figure(**kw):
    p = dict(BASE); p.update(kw); f = Fig(); at = bend(p['x'], p['y'], p['lean'], p['sq'], p['wide'], 86.); P = lambda *L: [at(q) for q in L]; F = lambda x, y: (CX + p['x'] + x, min(GROUND + .5, GROUND + y)); hu, sl = p['hunch'], p['slip']
    # the shovel hangs from where its neck is written: u along the shaft towards the blade, v to its upper side
    N, a = at(p['sv'][:2]), p['sv'][2]
    def V(*L):                                                    # the blade is bent up from the shaft, as in every scoop
        o = []
        for u, v, *z in L: q = a + .36 * min(1, max(0, u) / 3); o.append((N[0] + u * math.cos(q) - v * math.sin(q), N[1] + u * math.sin(q) + v * math.cos(q)) + tuple(z))
        return o
    hn, hf = V((-p['g'][0], 0))[0], V((-p['g'][1], 0))[0]; k = p['near'][2]
    if k: q = at(p['near'][:2]); hn = (hn[0] + (q[0] - hn[0]) * k, hn[1] + (q[1] - hn[1]) * k)
    # the ribbon of overtime: it comes out of his back pocket and has reached the floor
    S = [at((17, -40)), at((29 + .5 * sl, -37)), at((31 + 1.2 * sl, -22)), F(30 + 1.6 * sl, -6), F(45 + 2. * sl, -10.6), F(40 + 1.6 * sl, -1), F(52 + 2. * sl, -4.6), F(48 + 1.6 * sl, .4)]
    for i in (6, 5, 4, 3, 2, 1, 0):                              # folded in zigzag where it lands: one shift, one fold
        (x0, y0), (x1, y1) = S[i], S[i + 1]; o = [(x0 - 3.6, y0 + 1), (x0 + 3.6, y0 - 1), (x1 + 3.6, y1 - 1), (x1 - 3.6, y1 + 1)] if i < 3 else [(x0, y0 - 3), (x0, y0 + 2), (x1, y1 + 2), (x1, y1 - 3)]; m = f.slab(o, PAPER, .90 if i in (1, 2, 4, 6) else .62); n_ = max(2, int(math.hypot(x1 - x0, y1 - y0) / 4.4))
        for j in range(n_): k_ = (j + .5) / n_; q = (x0 + (x1 - x0) * k_, y0 + (y1 - y0) * k_ - (.5 if i > 2 else 0)); f.flat(m & (np.abs(X - q[0] + (1. if i < 3 else 0)) < (1.4 if i < 3 else .8)) & (np.abs(Y - q[1]) < (.6 if i < 3 else 1.)), RED[2] if (i + j) % 3 == 0 else PAPER[0])
    # far leg and far arm
    def boot(q, lo):
        x, y = F(*q)
        if p['sit']: f.form([(x + 9, y - 8), (x + 9, y + .5), (x - 6, y + .5), (x - 9, y - 4), (x - 10, y - 13, 1), (x - 5.6, y - 15), (x - 2, y - 11), (x + 1, y - 8.6)], SOOT, 4, lo); f.stroke([(x - 9, y - 1), (x - 9, y - 12.6)], COAL[0], .9); f.stroke([(x + 6, y - 7.6), (x + 6, y - .6)], SOOT[0], .7); return
        f.form([(x + 7, y - 13), (x + 7.6, y - 3), (x + 8, y + .5, 1), (x - 11, y + .5, 1), (x - 14, y - 3.4), (x - 10, y - 7.4), (x - 6, y - 8.6), (x - 6.4, y - 13)], SOOT, 4, lo); f.stroke([(x - 13, y - .8), (x + 8, y - .8)], COAL[0], .8); f.stroke([(x - 6, y - 10), (x + 7, y - 10)], SOOT[0], .7); f.stroke([(x - 10, y - 5.6), (x - 6, y - 6.6)], SOOT[4], .6)
    h1, h2 = at((9, -37)), at((-1, -36)); x, y = F(*p['f2']); boot(p['f2'], -.14); f.form([(h2[0] - 8, h2[1] - 3), (h2[0] + 8, h2[1] - 3), ((h2[0] + x) / 2 + 9, (h2[1] + y - 11) / 2), *(((x + 9.4, y - 12), (x + 4, y - 8.6), (x - 5, y - 8.8), (x - 8.4, y - 12.6), ((h2[0] + x) / 2 - 11, (h2[1] + y - 13) / 2 + 2)) if not p['sit'] else ((x + 8, y), (x + 5, y - 9), ((h2[0] + x) / 2, min(h2[1], y) - 13)))], TROU, 6, -.16)
    # body: a back that has been bent for too long, in red long johns
    b = f.form(P((-3, -68 + hu), (-7, -60), (-8, -50), (-10, -42), (-6, -33), (8, -31), (20, -34), (24, -45), (25 + .5 * hu, -57), (20 + .7 * hu, -69 + .6 * hu), (9, -76 + hu)), RED, 11, .04, .06)
    for L in (((-6, -46), (1, -43), (10, -44)), ((-6, -56), (0, -53)), ((21, -60), (15, -53), (13, -45)), ((23, -48), (18, -43))): f.stroke(P(*L), RED[1], .9, b); f.stroke([(x_ - .6, y_ - 1.5) for x_, y_ in P(*L)], RED[4], .5, b)
    for v in (-62, -55, -48): q = at((-4.6 - (v + 62) * .14, v + .5 * hu)); f.flat(np.hypot(X - q[0], Y - q[1]) < 1.2, PAPER[2])
    f.form(P((14, -60), (20, -61), (21, -54), (15, -53)), ASH, 2, -.1); f.stroke(P((14.4, -57), (20.6, -57.6)), ASH[0], .5); f.stroke(P((17.4, -60.6), (18, -53.4)), ASH[0], .5)      # a patch
    # trousers three sizes too big, held by one brace
    x, y = F(*p['f1']); boot(p['f1'], .02); f.form(P((-10, -42), (2, -39), (14, -39), (25, -43), (28, -34)) + ([((h1[0] + x) / 2 + 13, (h1[1] + y - 12) / 2 + 1), (x + 10.6, y - 13), (x + 6, y - 8.4), (x - 3, y - 9), (x - 8, y - 13), ((h1[0] + x) / 2 - 9, (h1[1] + y - 12) / 2 + 3), at((-7, -29)), at((-11, -35))] if not p['sit'] else [(h1[0] + 12, GROUND), (x + 9, GROUND + .4), (x + 6, y - 8), ((h1[0] + x) / 2 - 4, y - 14), at((-11, -36))]), TROU, 9, .04, .10)
    for L in ([at((4, -34)), at((6, -26)), (x - 3, y - 18)], [(x - 6, y - 14), (x, y - 16.4), (x + 7, y - 14.6)], [at((22, -37)), at((17, -30)), at((8, -28))]): (f.stroke(L, TROU[1], .9), f.stroke([(q[0] - .5, q[1] - 1.5) for q in L], TROU[4], .5)) if not p['sit'] else 0
    if p['sit']: y += 17; x += 14
    q = [(x - 1, y - 27), (x + 7, y - 28), (x + 7.6, y - 20), (x, y - 19)]; f.form(q, ASH, 2, -.22); [f.stroke([(x + u, y - 28.6 + .2 * u), (x + u + .4, y - 26.4)], PAPER[2], .5) for u in (1, 3.4, 5.8)]
    f.stroke(P((22, -42), (24, -54), (20 + .5 * hu, -67 + .6 * hu), (9, -75 + hu)), TROU[0], 2.6); f.stroke(P((22, -42), (24, -54), (20 + .5 * hu, -67 + .6 * hu), (9, -75 + hu)), TROU[3], 1.5); f.form(P((-10, -43.6), (2, -40.6), (14, -40.6), (25, -44.6), (25.4, -41), (14, -37), (2, -37), (-10.6, -40)), TROU, 2, .2)
    L = P((-6, -41), (-8 + sl * .4, -34), (-3 + sl, -29), (1, -33), (1, -39)); f.stroke(L, TROU[0], 2.2); f.stroke(L, TROU[3], 1.2)
    # far arm, sleeve pushed up to the elbow
    s2, e2 = at((-1, -65 + hu)), at(p['ef']); f.limb([s2, ((s2[0] + e2[0]) / 2 - 1.4, (s2[1] + e2[1]) / 2 - 1), e2, (e2[0] * .55 + hf[0] * .45, e2[1] * .55 + hf[1] * .45), hf], (6., 5.6, 4.2, 4.9, 2.9), SOOT, -.02, n=40); f.limb([s2, ((s2[0] + e2[0]) / 2 - 1.4, (s2[1] + e2[1]) / 2 - 1), (s2[0] * .12 + e2[0] * .88, s2[1] * .12 + e2[1] * .88)], (6.8, 6.6, 6.2), RED, -.06, n=30)
    def shovel():
        m, _, u, d = tube(V((-62, 0), (-1, 0)), (1.9, 1.9), 40); n_ = V((0, 1))[0]; f.part(m, WOOD, .62 + .5 * np.clip(((X - N[0]) * (n_[0] - N[0]) + (Y - N[1]) * (n_[1] - N[1])) / 2, -1, 1) - .12 * (noise(u * 30, d, 3) > .6))
        f.form(V((-59, 1.6), (-61, 5.4), (-67.4, 5.6), (-68, 0), (-67.4, -5.6), (-61, -5.4), (-59, -1.6)), STEEL, 2, .0); f.flat(ring(V((-62, 2.4), (-65.4, 2.6), (-65.4, -2.6), (-62, -2.4))), COAL[0])
        f.form(V((0, 1), (-3, 11, 1), (10, 12), (23, 7.4), (32, 2, 1), (14, -2)), STEEL, 3, -.30)
        w = p['load']
        if w > .05:
            c = V((13, 5 + 5 * w))[0]; f.glow(np.clip(1 - np.hypot((X - c[0]) / (19 * w), (Y - c[1]) / (13 * w)), 0, 1) * p['hot'] * .62 * (~f.solid), FIRE)
            for i, (u_, v_, r) in enumerate(((3, 7, 4.4), (22, 6, 3.6), (9, 13, 4.6), (17, 12, 4.4), (12, 7, 5.4), (13, 18, 3.8), (5, 12, 3.4), (20, 8.4, 3.6), (26, 4, 2.4))):
                q = V((13 + (u_ - 13) * (.5 + .5 * w), v_ * w))[0]; r *= .4 + .6 * w; f.form([(q[0] + r * z * math.cos(i * 1.9 + j * tau / 6), q[1] + r * z * math.sin(i * 1.9 + j * tau / 6) * .92, 1) for j, z in enumerate((1.1, .9, 1.15, .85, 1.05, .95))], COAL, 3, .10 - .04 * (i % 3))
            for u_, v_ in ((8, 9), (15, 9), (12, 13.6), (19, 10), (5, 9.6), (16, 15)):
                q = V((13 + (u_ - 13) * (.5 + .5 * w), v_ * w))[0]; f.glow(np.clip(1 - np.hypot((X - q[0]) / 2.6, (Y - q[1]) / 1.9), 0, 1) * 1.2 * p['hot'], FIRE)
        f.form(V((-6, 1.6), (-2.6, 8.4, 1), (9, 7), (21, 3.4), (33, .6, 1), (32, -2.6), (15, -5.4), (2, -5.4), (-3, -3), (-6, -1.6)), STEEL, 4, .06, .10); f.stroke(V((-1.4, 6.6), (9, 5.4), (20, 2.2), (30, -.2)), STEEL[4], .7); f.flat(np.hypot(X - V((2, 0))[0][0], Y - V((2, 0))[0][1]) < 1.1, STEEL[0]); f.stroke(V((9, -2), (17, -2.6), (22, -1.4)), STEEL[1], .6)
    def fist(q, lo):
        f.form([(q[0] - 4.6, q[1] - 3.4), (q[0] + 1, q[1] - 4.8), (q[0] + 4.8, q[1] - 2), (q[0] + 4.4, q[1] + 3), (q[0], q[1] + 4.8), (q[0] - 4.8, q[1] + 2.8)], SOOT, 3, lo)
        for j in (-1, 1): f.stroke([(q[0] - 3.6, q[1] + .4 + j * 1.9), (q[0] + .6, q[1] - .4 + j * 1.9)], SOOT[0], .5)
    def near():
        s1, e1 = at((12 + .4 * hu, -66 + .8 * hu)), at(p['en']); M = [s1, ((s1[0] + e1[0]) / 2 + 1.6, (s1[1] + e1[1]) / 2 - 1.4), e1, (e1[0] * .55 + hn[0] * .45, e1[1] * .55 + hn[1] * .45), hn]; f.limb(M, (7.4, 6.6, 4.8, 5.6, 3.2), SOOT, .06, n=40); c = (s1[0] * .1 + e1[0] * .9, s1[1] * .1 + e1[1] * .9); f.limb([s1, M[1], c], (8.6, 8., 7.2), RED, .08, lambda q, d: .10 * (noise(X * .3, Y * .3, 4) - .5), n=30); n_ = (-(c[1] - M[1][1]), c[0] - M[1][0]); z = math.hypot(*n_) or 1; n_ = (n_[0] / z, n_[1] / z); f.stroke([(c[0] + n_[0] * 6, c[1] + n_[1] * 6), (c[0] - n_[0] * 6, c[1] - n_[1] * 6)], RED[4], 1.4); f.stroke([(M[1][0] + n_[0] * 5, M[1][1] + n_[1] * 5), (M[1][0] + n_[0], M[1][1] + n_[1] - 1), (M[1][0] - n_[0] * 3, M[1][1] - n_[1] * 3)], RED[1], .9)
        fist(hn, .10)
        if p['rag']: w = p['rag']; f.form([(hn[0] - 5, hn[1] - 3), (hn[0] + 4, hn[1] - 4), (hn[0] + 7, hn[1] + 3), (hn[0] + 5 + w * 2, hn[1] + 11, 1), (hn[0] + 1, hn[1] + 8), (hn[0] - 4 + w, hn[1] + 13, 1), (hn[0] - 6, hn[1] + 5)], ASH, 3, .16); [f.stroke([(hn[0] + j - 1, hn[1] + 1), (hn[0] + j + w, hn[1] + 8)], RED[3], .6) for j in (-2, 3)]
    # head: it hangs from the end of the back like a lamp
    hd = about((-3, -70), p['head'][2] + .008 * p['lean'], (p['head'][0], p['head'][1] + hu)); K = lambda *L: P(*[hd(q) for q in L]); j = p['jaw']
    f.form(P((-4, -60 + hu), (-9, -66 + hu), (-6, -76 + hu), (6, -76 + hu), (6, -64 + hu)), SOOT, 5, -.10); f.form(P((-9, -62 + hu), (-3, -58 + hu), (8, -62 + hu), (13, -72 + hu), (9, -76 + hu), (4, -68 + hu), (-6, -66 + hu)), RED, 3, .10)
    if j > .1: f.form(K((-26, -65), (-27, -60 + 5 * j), (-21, -55 + 6 * j), (-11, -56 + 5 * j), (-7, -64)), SOOT, 4, -.02); f.flat(ring(K((-25, -65), (-24.4, -61 + 4.6 * j), (-20, -58.4 + 5.4 * j), (-13, -60 + 4 * j), (-11, -66))), RED[0]); f.form(K((-22, -60 + 4.4 * j), (-17, -61.6 + 4.4 * j), (-14, -59.6 + 3.6 * j), (-19, -57.8 + 4.8 * j)), RED, 2, .2)
    h = f.form(K((-22, -88), (-8, -90), (0, -84), (1, -74), (-3, -65), (-10, -60), (-20, -59), (-27, -63), (-29, -71), (-27, -81)), SOOT, 9, .10, .10, 3)
    f.form(K((-1, -78), (4, -81), (7, -77), (5, -72), (0, -71)), SOOT, 2, .12); f.stroke(K((1, -77), (4.4, -77.4), (3.4, -73.6)), SOOT[1], .7)
    # what the goggles kept clean, and the eyes that have not slept
    lid = p['lid']; e1_, e2_ = K((-23.4, -75.6))[0], K((-12.6, -75.8))[0]; m = ((np.hypot((X - e1_[0]) / 5.6, (Y - e1_[1]) / 5.6) < 1) | (np.hypot((X - e2_[0]) / 6.6, (Y - e2_[1]) / 6.) < 1)) & h; f.part(m, CLEAN, .62 + .3 * relief(m, 4), line=SOOT[0])
    for (ex, ey), w, s in ((e1_, 3.5, 1), (e2_, 4.3, -1)):
        f.stroke([(ex - w, ey + 3.), (ex, ey + 4.6), (ex + w, ey + 2.8)], RED[2], .8, m); c = np.hypot((X - ex) / w, (Y - ey) / 3.3) < 1; tp = ey - 3.3 + 6.2 * (1 - min(1.1, lid)); top = tp + p['brow'] * s * .4 * (X - ex); f.flat(c & m, CLEAN[0]); o = c & m & (Y > top + .3) & (np.hypot((X - ex) / (w - .3), (Y - ey) / 3.) < 1)
        if lid > .08: f.flat(o, PAPER[3]); f.flat(o & (np.abs(X - ex + 1.) < 1.05) & (np.abs(Y - ey - .5) < 1.5), COAL[0])
        f.flat(c & m & (Y <= top), CLEAN[1]); f.stroke([(ex - w, tp if lid > .08 else ey + 1.4), (ex, tp if lid > .08 else ey + 2.6), (ex + w, tp if lid > .08 else ey + 1.4)], CLEAN[0], .5, c & m)
        y = -5.6 - 2.2 * max(0, lid - .6); f.stroke([(ex - w, ey + y + p['brow'] * -s * 1.4 + .8), (ex + .3, ey + y - .4), (ex + w, ey + y + p['brow'] * s * 1.4 + .8)], ASH[2], 1.2)
    # a moustache that used to be white, and a nose
    f.form(K((-18, -68), (-24, -68.4), (-30, -64), (-31, -57, 1), (-26, -59.6), (-20, -61.6), (-14, -58.6), (-7, -57, 1), (-8, -63), (-12, -67.6)), ASH, 4, .02, .12)
    for L in (((-27, -65), (-29, -60)), ((-22, -66), (-24, -61.6)), ((-15, -66), (-13, -61)), ((-11, -64.6), (-9.4, -60))): f.stroke(K(*L), ASH[0], .5)
    q = K((-20.4, -69.4))[0]; f.orb(q[0], q[1], 4.8, 4., SOOT, .20, .2); f.flat(np.hypot((X - q[0] + 1.6) / 1.3, (Y - q[1] + 1.4) / .9) < 1, SOOT[4])
    # the cap, the goggles pushed up on it
    T = about((-14, -86), p['cap'][2], p['cap'][:2]); C = lambda *L: K(*[T(q) for q in L])
    f.form(C((-30, -84), (-28, -92), (-18, -98), (-4, -97), (5, -90), (5, -82), (-4, -83), (-16, -85)), TROU, 6, .10, .12, 5); f.stroke(C((-16, -97.6), (-13, -91), (-14, -85.6)), TROU[1], .7); f.stroke(C((-4, -96), (0, -89), (-1, -83.6)), TROU[1], .7); f.form(C((-27, -86), (-38, -83.6), (-40, -80.4, 1), (-30, -81), (-18, -82.6), (-16, -85.4)), TROU, 3, -.08)
    f.stroke(C((-31, -87), (-18, -88), (-4, -87), (5, -85.6)), COAL[0], 1.5)
    for x_, r in ((-25, 4.2), (-14.6, 4.8)): q = C((x_, -89.4))[0]; f.orb(q[0], q[1], r, r * .94, STEEL, .0); f.flat(np.hypot((X - q[0]) / (r - 1.5), (Y - q[1]) / (r * .94 - 1.5)) < 1, COAL[1]); f.stroke([(q[0] - 1.6, q[1] + .4), (q[0] + .2, q[1] - 1.6)], STEEL[3], .5)
    shovel(); fist(hf, .02); near()
    for x_, y_, r, k_ in p['lumps']:
        q = (CX + x_, min(GROUND - r * .6, GROUND + y_)); z_ = min(1., (GROUND - q[1]) / 14.); f.glow(np.maximum(tongue(0, 0, 1, 1) * 0, np.clip(1 - np.hypot((X - q[0] - r * 1.5 * z_) / (r * (1.2 + 1.5 * z_)), (Y - q[1] - r * .7 * z_) / (r * 1.6)), 0, 1)) * k_ * 1.3 * (~f.solid), FIRE); f.form([(q[0] + r * z * math.cos(x_ + i * tau / 6), q[1] + r * z * math.sin(x_ + i * tau / 6), 1) for i, z in enumerate((1.1, .85, 1.1, .9, 1., .9))], COAL, 2, .1); f.glow(np.where((np.abs(X - q[0] - .4) < r * .45) & (np.abs(Y - q[1] - .5) < .8), .7 * min(1, k_), 0), FIRE)
    f.p = p; return f
def zed(f, x, y, r, k):                                          # what is heard of him once he is off the clock
    m = tube([(x - r, y - r), (x + r, y - r)], (.8, .8), 12)[0] | tube([(x + r, y - r), (x - r, y + r)], (.8, .8), 14)[0] | tube([(x - r, y + r), (x + r, y + r)], (.8, .8), 12)[0]; f.glow(np.where(m & ~f.solid, k, 0), FROST)
NOD = {5: .5, 6: .42, 7: .34, 8: .24, 9: .14, 10: .06, 11: 0., 12: 0., 13: 0., 14: 0., 15: 1.15, 16: 1.1, 17: .95, 18: .84, 19: .74}
def idle(i):
    t, b, l, l2, l3 = sway(i); d = {6: .12, 7: .24, 8: .38, 9: .54, 10: .70, 11: .84, 12: .94, 13: 1., 14: .86, 15: -.25, 16: -.18, 17: -.08}.get(i, 0.)       # he drops off standing up, and wakes with a start
    return figure(sq=1 + .010 * b - .014 * d, lean=-.6 * l - 1.4 * d, hunch=.5 * l2 + 2.4 * d, head=(-.5 * l2 - 1. * d, .4 * l2 + 2. * d, .02 * l2 - .24 * d), cap=(0., 0., -.04 * d) if d >= 0 else (0., -2.2, .08), lid=NOD.get(i, .62), jaw=.55 * max(0., d - .3), brow=-.4 if i in (15, 16) else 0., en=(28 + .5 * l, -56 - .6 * b + 1.2 * d), ef=(-17 - .4 * l, -44 + d), sv=(-31, -9 - (1.4 if i == 15 else 0), 2.64), slip=.8 * l3, hot=.5 + .16 * math.sin(tau * (2 * t)) + .06 * math.sin(tau * 5 * t))
AT = steps(BASE, None, dict(x=3, lean=4, sq=.95, sv=(-23, -8, 2.62), head=(0, 1, -.06), lid=.95, brow=.6, en=(33, -55), ef=(-16, -40), slip=-1), dict(x=6, lean=9, sq=.90, hunch=1.5, sv=(-10, -11, 2.70), head=(1, 1, -.04), en=(40, -60), ef=(-8, -38), brow=1., lid=.8, slip=-2, f2=(-12, 0)), dict(x=10, lean=14, sq=.85, hunch=2.5, sv=(1, -12, 2.78), head=(1, 2, .04), en=(46, -62), ef=(0, -38), jaw=.4, hot=.8, slip=-3, f2=(-16, 0)),
    dict(x=-12, lean=-12, sq=1.02, hunch=-1., sv=(-42, -26, 3.10), head=(-1, 0, .06), en=(16, -52), ef=(-26, -54), jaw=.9, lid=1.15, hot=1., load=.9, slip=5, f1=(20, -5), f2=(-30, -5), cap=(1, -2, .06)), dict(x=-24, lean=-19, sq=.93, wide=1.03, hunch=0., sv=(-43, -51, 3.52), head=(0, 1, .10), en=(12, -46), ef=(-30, -58), jaw=1.1, load=0., slip=4, f1=(26, 0), f2=(-32, 0), cap=(1, -3, .10)), dict(x=-24, lean=-17, sq=.94, sv=(-41, -56, 3.68), ef=(-29, -62), jaw=.8, slip=1, cap=(0, -1, .04)),
    dict(x=-16, lean=-8, sq=.96, wide=1., sv=(-39, -28, 3.02), head=(0, 1, .02), en=(18, -52), ef=(-24, -50), jaw=.3, lid=.9, brow=.4, slip=-1, hot=.5, f1=(22, -3), f2=(-22, 0), cap=(0, 0, 0)), dict(x=-7, lean=-1, sq=.97, sv=(-35, -9, 2.70), en=(25, -54), ef=(-20, -43), load=.35, jaw=.1, lid=.75, brow=.2, slip=-.6, f1=(16, 0), f2=(-14, -2)), dict(x=-2, lean=.4, sq=1., sv=(-32, -9, 2.65), en=(28, -56), ef=(-17, -44), load=.8, jaw=0., lid=.65, brow=0., slip=.2, f1=(13, 0), f2=(-8, 0)))
FLY = {5: ((-98, -80, 3.6), (-86, -40, 3.4), (-126, -38, 3.), (-134, -74, 2.8)), 6: ((-106, -46, 3.4), (-122, -26, 3.6), (-96, -30, 2.8), (-132, -44, 2.6), (-116, -62, 2.4)), 7: ((-112, -3, 3.), (-128, -2, 3.2), (-98, -2, 2.4), (-136, -8, 2.2)), 8: ((-114, -2, 2.4), (-130, -2, 2.4), (-98, -1.4, 1.8))}
def attack(i):
    if i == 0: return idle(0)
    f = figure(**{**AT[i], 'lumps': tuple((x, y, r, {5: 1.2, 6: 1.1, 7: .8, 8: .4}[i]) for x, y, r in FLY.get(i, ()))})
    was, had = f.lit.copy(), f.light.copy()
    if i == 4: sweep(f, CX - 34, GROUND - 58, 52, .9, 2.35, 13, .9, FIRE, .9)
    if i == 5: sweep(f, CX - 40, GROUND - 66, 62, 1.5, 3.3, 18, 1., FIRE, .9)
    b = f.solid | f.air; f.lit[b] = was[b]; f.light[b] = had[b]     # the arc passes behind him and his shovel
    if i == 5: f.glow(blast(CX - 113, GROUND - 60, 25, 1.05, 4) * (~f.solid), FIRE); sparks(f, [(CX - 112 + 34 * math.cos(j * 2.4), GROUND - 60 + 30 * math.sin(j * 2.4 + 1), 1 + (j % 3 == 0)) for j in range(11)])
    if i == 6: f.glow(blast(CX - 118, GROUND - 34, 17, .62, 7) * (~f.solid), FIRE); sparks(f, [(CX - 116 + 36 * math.cos(j * 2.4), GROUND - 34 + 26 * math.sin(j * 1.7), .9) for j in range(9)])
    if i in (7, 8): dust(f, CX - 116, GROUND - 2, 6, 16, .8 if i == 7 else .45, 3)
    return f
CT = steps(BASE, None, dict(lean=1, head=(0, 0, .04), lid=.7, near=(26, -34, .7), en=(30, -52)), dict(lean=2, sq=.98, near=(24, -36, 1.), en=(34, -54), rag=.6, head=(1, 0, .06), lid=.5), dict(lean=4, sq=1.01, hunch=-1.5, near=(9, -78, 1.), en=(27, -72), rag=1.6, head=(2, -1, .12), cap=(5, -2, .28), jaw=.3, lid=.4, slip=1), dict(lean=5, sq=1.02, near=(0, -88, 1.), en=(22, -84), rag=-1.4, head=(2, -1, .16), cap=(7, -3, .42), lid=0., jaw=.5, sweat=(1,), slip=.6), dict(near=(-9, -90, 1.), en=(16, -90), rag=1.8, sweat=(2,), jaw=.6), dict(near=(1, -88, 1.), en=(22, -85), rag=-1.8, sweat=(3,)), dict(near=(-8, -90, 1.), en=(17, -89), rag=1.6, sweat=(4,), jaw=.8),
    dict(lean=3, sq=1., near=(12, -72, 1.), en=(28, -66), rag=-1., head=(1, 0, .08), cap=(3, -1, .16), lid=.3, jaw=.9, sweat=(5,), slip=-.4), dict(lean=1, sq=.99, hunch=0., near=(24, -40, 1.), en=(33, -56), rag=.6, head=(0, 0, .02), cap=(0, 0, 0), jaw=.3, lid=.6, sweat=()), dict(lean=0, sq=1., near=(26, -38, .5), en=(30, -55), rag=0., jaw=0.), None)
def cast(i):
    if i in (0, 11): return idle(0)
    f = figure(**{k: v for k, v in CT[i].items() if k != 'sweat'}); k = (CT[i]['sweat'] or (0,))[0]
    if k:
        sparks(f, [(CX - 8 + (16 + 5.4 * (j % 4) + 3 * k) * math.cos(j * 1.37 + k * .5), GROUND - 90 + (14 + 4 * (j % 3)) * math.sin(j * 1.37 + k * .5) + 3.2 * k, 1.4 if j % 3 else 1.) for j in range(12)], FROST)
        for j in range(4): x, y = CX - 34 + 5 * j + 2 * (k % 2), GROUND - 84 + ((j * 17 + k * 13) % 62); f.glow(tongue(x, y, 7, 2., 0, .2) * 1.1 * (~f.solid), FROST)
        f.smoke([(CX - 2 + 5 * math.sin(j * 2 + k), GROUND - 104 - 5 * j - k, 5.4 - .7 * j, 1.25) for j in range(4)], ASH, seed=k)
        q = 9 + 5 * k; m = (((X - CX + 24) / q) ** 2 + ((Y - GROUND + .4) / 2.2) ** 2 < 1) & ~f.solid & (Y < GROUND + 1.4); f.glow(np.where(m, .75, 0), FROST)
    return f
HT = steps(BASE, dict(x=7, lean=13, sq=.96, hunch=-2., sv=(-34, -16, 2.82), head=(4, -2, .32), cap=(5, -9, .40), en=(34, -60), ef=(-14, -50), lid=1.2, brow=-1., jaw=1., load=.7, slip=-3, f2=(-12, -4)), dict(x=11, lean=17, sq=.93, sv=(-32, -20, 2.94), head=(5, 0, .40), cap=(8, -15, .62), jaw=1.1, load=.6, slip=-4, f1=(17, 0), f2=(-9, -8)), dict(x=9, lean=8, sq=.95, hunch=1., sv=(-32, -12, 2.72), head=(2, 1, .12), cap=(3, -7, .2), jaw=.6, lid=.9, slip=2, f2=(-7, 0)), dict(x=6, lean=3, sq=.97, hunch=1., head=(0, 1, 0.), cap=(0, 0, 0), sv=(-32, -9, 2.64), en=(29, -56), ef=(-17, -44), jaw=.2, lid=.8, brow=.8, load=.8, slip=1), dict(x=3, lean=1, sq=.99, hunch=0., head=(0, 0, 0.), jaw=0., lid=.7, brow=.6, load=.9, slip=-.4, f1=(14, 0)), dict(x=1, lean=0, sq=1., brow=.2, load=1., slip=0., f1=(13, 0)), None)
def hurt(i):
    if i == 6: return idle(0)
    return figure(**{**HT[i], 'lumps': {0: ((-58, -34, 3.2, .8), (-46, -30, 2.6, .7)), 1: ((-64, -42, 3., .8), (-46, -44, 2.6, .7), (-74, -30, 2.4, .7)), 2: ((-68, -22, 2.8, .7), (-48, -28, 2.4, .6), (-82, -8, 2.2, .6)), 3: ((-70, -2, 2.6, .5), (-86, -2, 2.2, .4))}.get(i, ())})
SIT = dict(y=-21., sit=1, f1=(-28., 0.), f2=(-38., 0.))
DT = steps(BASE, dict(HT[0]), dict(HT[1]), dict(x=8, lean=7, sq=.97, hunch=1., head=(2, 1, .1), cap=(3, -6, .2), sv=(-31, -11, 2.70), jaw=.7, lid=.7, brow=-.6, load=.6, slip=1, f1=(14, 0), f2=(-8, 0)), dict(x=6, lean=1, sq=.98, hunch=2., head=(0, 2, -.10), cap=(0, 0, 0), lid=.42, jaw=.9, brow=-.8, load=.6), dict(x=6, lean=-3, hunch=3.5, head=(-1, 3, -.24), lid=.2, jaw=1.2), dict(x=5, y=-5, lean=2, hunch=3., head=(0, 2, -.18), lid=.04, jaw=.6, sv=(-38, -5, 2.78), near=(26, -26, .8), en=(33, -46), load=.4, f1=(4, 0), f2=(-14, 0), slip=2), dict(SIT, y=-13, x=6, lean=8, hunch=1., head=(1, 1, .06), jaw=.2, lid=0., cap=(0, -4, .06), sv=(-56, -3, 2.98), g=(60, 30), near=(24, -12, 1.), en=(34, -44), load=.25, f1=(-22, 0), f2=(-32, 0), slip=3), dict(SIT, x=6, lean=3, sq=.90, hunch=3., head=(-1, 3, -.20), cap=(-3, 2, -.10), sv=(-66, -3, 3.12), g=(44, 36), ef=(-20, -40), near=(2, -34, 1.), en=(29, -40), load=.12, jaw=.5, slip=1), dict(sq=.86, hunch=4., head=(-2, 5, -.30), cap=(-5, 5, -.20), jaw=.7, slip=0.), dict(sq=.88, hunch=3.4, head=(-2, 4, -.26), jaw=.3), dict(sq=.86, hunch=4., head=(-2, 5, -.30), jaw=.7))
def death(i):
    f = figure(**{**DT[min(i, len(DT) - 1)], 'hot': max(.08, .7 - .08 * i), 'lumps': {0: ((-58, -34, 3.2, .8), (-46, -30, 2.6, .7)), 1: ((-64, -42, 3., .8), (-46, -44, 2.6, .7), (-74, -30, 2.4, .7)), 2: ((-68, -22, 2.8, .7), (-48, -28, 2.4, .6), (-82, -8, 2.2, .6))}.get(i, ((-70, -2, 2.6, max(0, .5 - .06 * i)), (-86, -2, 2.2, max(0, .4 - .06 * i))) + (((-88, -2, 2.8, .1), (-100, -2, 2.2, .1)) if i > 6 else ()))})
    if i == 6: dust(f, CX + 10, GROUND - 1, 8, 26, .9, 2)
    for j in range(3):
        k = i - 8 - 1.6 * j
        if k >= 0: zed(f, CX - 26 - 5 * k + 2 * math.sin(k * 1.4), GROUND - 66 - 6.4 * k, 1.6 + .32 * k, max(.2, .95 - .07 * k))
    f.gone = {11: .10, 12: .27, 13: .47, 14: .68, 15: .90, 16: 9}.get(i, 0); return f
CLIPS = dict(idle=(idle, 24), attack=(attack, 10), cast=(cast, 12), hurt=(hurt, 7), death=(death, 17)); STRIKES = dict(attack=[5]); VOICE, LIGHT, BITS = 'smelter', FIRE, COAL
