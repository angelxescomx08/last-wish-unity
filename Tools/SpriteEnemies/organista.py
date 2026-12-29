"""Maestro de Capilla: he plays with one hand, composes with the other, and nobody has told him the audience left three centuries ago."""
import kit; CANVAS = (400, 212, 244, 186); kit.canvas(*CANVAS)
from kit import *
TIN = ramp('141a36', '2f4872', '5a84aa', '94bfd2', 'cfecee', 'f8ffff'); JADE = ramp('081418', '10302f', '1c544c', '35806c', '7cc09c'); GOLD = ramp('45220e', '8e5a1c', 'd2982f', 'ffd970', 'fffad2'); WINE = ramp('1a0614', '460e2c', '7f1c40', 'b93c54', 'ec8478')
SKIN = ramp('2c1838', '6a4270', 'a47898', 'd8aeb0', 'f6dcc8'); WIG = ramp('383858', '7a7da2', 'b8bccd', 'e8e8ea', 'ffffff'); PAPER = ramp('6c4a3e', 'c09c70', 'ecd8a6', 'fff7de'); SOUND = ramp('0c3a5e', '1286b4', '38d2e8', 'aafcf4', 'ffffff')
PALETTE = TIN + JADE + GOLD + WINE + SKIN + WIG + PAPER
PIPES = ((18., 104., 4.4), (28., 116., 5.), (39.5, 127., 6.), (51., 115., 5.), (61., 101., 4.4))
#  x, y, sq, skew: the whole instrument; ph, pl: how much each pipe has risen and how much it sounds; droop: they wilt; tr: how far the battle trumpets run out, ta: how they point, tl: their light; bel: the bellows
#  lean, up, mx: the man (forward < 0, up off the bench); head; e, w: near arm, e2, w2: far arm; h, h2: the hands (0 on the keys, 1 claws in the air); quill; k1, f1, k2, f2: knees and feet; tail, pony: what hangs; page: the score
BASE = dict(back=0, x=0., y=0., sq=1., skew=0., ph=(0., 0., 0., 0., 0.), pl=(0., 0., 0., 0., 0.), droop=0., tr=0., ta=0., tl=0., bel=.5, lean=0., up=0., mx=0., head=(0., 0., 0.), jaw=0., eye=.85, brow=.3, e=(-9., -45.), w=(-28., -51.), e2=(-25., -57.), w2=(-39., -64.), h=0., h2=1., quill=1, qa=0., fork=0, k1=(-19., -37.), f1=(-15., -5.), k2=(-25., -35.), f2=(-29., -5.), tail=0., pony=0., page=0., wig=(0., 0., 0.), notes=(), sheets=(), t=0.)
def figure(**kw):
    p = dict(BASE); p.update(kw); f = Fig(); t = p['t']; O = lambda q: (CX + p['x'] + q[0] + p['skew'] * (-q[1] / 100) ** 1.3 if q[1] < 0 else CX + p['x'] + q[0], min(GROUND + .5, GROUND - p['y'] + q[1] * p['sq'])) + tuple(q[2:]); S = lambda *L: [O(q) for q in L]; ln = lambda a, b, k: (a[0] + (b[0] - a[0]) * k, a[1] + (b[1] - a[1]) * k); w_ = lambda k, a=1.: a * math.sin(tau * (t + k)); dr = p['droop']
    # bellows, at the back: the only lung of the house
    b = p['bel'] * 13
    for k in range(5): y = -10 - k * 8.6; f.form(S((60, y + 3.6), (68 + b, y + 2.4 + b * .1), (73 + b * 1.2, y - 1, 1), (68 + b, y - 4.4 - b * .1), (60, y - 5)), WINE, 3, -.10 + .05 * (k % 2))
    for y in (-3, -54): f.slab(S((58, y), (74 + b * .5, y), (74 + b * .5, y - 4), (58, y - 4)), JADE, .5, .2, .3)
    # the pipes: tin that has caught frost
    def pipe(k):
        x, h, r = PIPES[k]; h = (h - 60) * (1 - .12 * dr) + p['ph'][k]; side = 1 if k > 1 else -1; g = .5 + .5 * ((k * 3) % 5) / 4; L = [(x, -66)]
        for u in (.25, .5, .75, 1.): c = dr * g * max(0, u - .2) ** 1.4; L.append((x + side * 26 * c + w_(k * .2, .8 * dr) * u, -66 - (h - 6) * (u - 1.05 * c * u * (1 if dr else 0))))
        P = S(*L); lit = p['pl'][k]
        f.form(S((x - 1.8, -58), (x + 1.8, -58), (x + r, -67), (x - r, -67)), TIN, 3, -.06)
        f.limb(P, (r,) * 5, TIN, -.02, lambda q, d: .10 * (noise(X * .5, Y * .12 + k * 9, 5) - .5) - .30 * np.clip((.14 - q) / .14, 0, 1), n=60)
        a, c = P[-1], P[-2]; an = math.atan2(a[1] - c[1], a[0] - c[0]); u = (X - a[0]) * math.cos(an) + (Y - a[1]) * math.sin(an); v = -(X - a[0]) * math.sin(an) + (Y - a[1]) * math.cos(an); cap = (u / (r * .52)) ** 2 + (v / (r + .3)) ** 2
        cut = (u > 0) & (np.hypot(u, v) < r + 1.5) & (cap >= 1); f.solid &= ~(cut & (np.hypot(u, v) < r + .4)) if not dr else f.solid
        f.flat(cap < 1, TIN[5]); f.flat((u / (r * .52 - .9)) ** 2 + (v / (r - 1)) ** 2 < 1, TIN[0])
        if lit > .05: f.glow(np.where((u / (r * .52 - .7)) ** 2 + (v / (r - .8)) ** 2 < 1, .5 + .5 * lit, 0), SOUND)
        m = ring(S((x - r * .62, -69.6), (x - r * .5, -73), (x, -77.4, 1), (x + r * .5, -73), (x + r * .62, -69.6))); f.flat(m, TIN[4]); m2 = ring(S((x - r * .6, -68.4), (x - r * .4, -71.6), (x + r * .4, -71.6), (x + r * .6, -68.4))); f.flat(m2, TIN[0])
        if lit > .05: f.glow(np.where(m | m2, .3 + .7 * lit, 0), SOUND)
        if dr < .1:                                                 # frost that never left
            for u, z in ((-.6, 7), (.1, 4), (.7, 9)): q = O((x + r * u, -60 - h)); f.stroke([(q[0], q[1] + 1), (q[0], q[1] + z)], TIN[5], .8)
    for k in (0, 4, 1, 3, 2): pipe(k)
    # the wing of carved wood that holds them
    f.limb(S((10, -88), (20, -83), (39, -90), (58, -82), (68, -86)), (2.2, 2.6, 3., 2.6, 2.2), JADE, .12, n=60); f.stroke(S((10, -88.6), (20, -84), (39, -91), (58, -83), (68, -87)), GOLD[3], .8)
    q = O((39.4, -90)); f.form([(q[0] - 7, q[1] + 1), (q[0] - 4, q[1] - 5), (q[0], q[1] - 8, 1), (q[0] + 4, q[1] - 5), (q[0] + 7, q[1] + 1), (q[0], q[1] + 7, 1)], GOLD, 3, .06); f.orb(q[0], q[1] - .4, 2.4, 2.6, WINE, .2)
    for s in (-1, 1):                                               # scrolls at both sides
        c = 39 + s * 30; f.limb(S((c - s * 1, -58), (c + s * 5, -66), (c + s * 2, -77), (c - s * 1, -88), (c + s * 4, -96), (c + s * 9, -92), (c + s * 6, -88.6)), (3.4, 3.8, 3., 2.6, 2.5, 2., 1.4), JADE, .06, n=60); f.stroke(S((c + s * 2, -62), (c + s * 4, -67), (c + s * 1, -77), (c - s * 1.6, -88), (c + s * 4, -96.6)), GOLD[2], .7)
    # battle trumpets, pointed at whoever sits in the front row
    def trumpet(k):
        y0, an, L = ((-104, .03, 44), (-111, .12, 52), (-118, .20, 42))[k]; an += p['ta'] + dr * (-.9 - .2 * k); L += p['tr'] * (12 - 2 * abs(k - 1)); o = O((12, y0)); c, s = -math.cos(an), -math.sin(an); Z = lambda *Q: [(o[0] + u * c - v * s, o[1] + u * s + v * c + 26 * dr * dr * (max(0, u) / 50) ** 2) + tuple(z) for u, v, *z in Q]; fl = 1 + .35 * p['tl']
        f.limb(Z((-2, 0), (L * .5, 0), (L * .8, 0)), (1.7, 1.9, 2.4), GOLD, -.02, n=40); f.form(Z((L * .72, -2.2), (L * .88, -3.6), (L, -7.4 * fl, 1), (L + 1.4, 0), (L, 7.4 * fl, 1), (L * .88, 3.6), (L * .72, 2.2)), GOLD, 4, .06); q = Z((L + .4, 0))[0]
        u, v = (X - q[0]) * c + (Y - q[1]) * s, -(X - q[0]) * s + (Y - q[1]) * c; m = (u / 2.4) ** 2 + (v / (7.2 * fl)) ** 2 < 1; f.flat(m, GOLD[4]); m = (u / 1.7) ** 2 + (v / (6. * fl)) ** 2 < 1; f.flat(m, GOLD[0])
        if p['tl'] > .05: f.glow(np.where(m, .35 + .65 * p['tl'], 0), SOUND)
        for u in (.12, .42, .66): q = Z((L * u, 0))[0]; f.orb(q[0], q[1], 1.5, 2.8, GOLD, .16)
        return Z((L + 2, 0))[0]
    f.bells = [trumpet(k) for k in (2, 0, 1)]
    f.form(S((8, -94), (15, -92), (17, -110), (15, -122), (11, -127, 1), (7, -121), (6, -110)), JADE, 4, .04); f.stroke(S((9, -98), (9, -118)), GOLD[2], .7); q = O((11, -127)); f.orb(q[0], q[1], 2.2, 2.2, GOLD, .16)
    # the case: green lacquer, gold, and ice up to its knees
    m = f.form(S((11, -3), (7, -14), (12, -28), (8, -44), (9, -57), (66, -57), (67, -44), (62, -28), (68, -14), (64, -3)), JADE, 9, .02, .10, 3)
    f.form(S((18, -9), (15, -18), (19, -30), (16, -42), (18, -50), (38, -47, 1), (58, -50), (60, -42), (56, -30), (61, -18), (58, -9), (38, -12, 1)), GOLD, 2, -.06); f.form(S((20, -11.4), (17.4, -18), (21, -30), (18.4, -42), (20, -47.6), (38, -44.6, 1), (56, -47.6), (57.6, -42), (54, -30), (58.6, -18), (56, -11.4), (38, -14.4, 1)), JADE, 5, -.10, .1, 5)
    f.limb(S((44, -17), (39, -14.6), (36, -18), (41, -23), (47, -27), (45, -34), (39, -32), (39, -25), (43, -20)), (1.5, 1.5, 1.5, 1.6, 1.7, 1.7, 1.6, 1.5, 1.2), GOLD, .10, n=70); f.limb(S((43, -14), (41, -30), (44, -43), (47, -39), (40, -31)), (1.1, 1.2, 1.1, 1.3, 1.1), GOLD, .16, n=50)
    for y, h, lo in ((-55, 5, .02), (-1, 5, -.10)): f.limb(S((6, y - h * .5), (38, y - h * .5), (69, y - h * .5)), (h * .5,) * 3, GOLD, lo, n=70)
    for x, z in ((12, 5), (20, 8), (27, 4), (50, 6), (57, 9), (64, 5)): q = O((x, -54)); f.form([(q[0] - 2, q[1] - 1), (q[0] + 2, q[1] - 1), (q[0] + .2, q[1] + z, 1)], TIN, 2, .22)
    # pedals, bench
    for k in range(7): f.slab(S((-38 + k * 5.4, -3), (-35 + k * 5.4, -3), (-33 + k * 5.4, .5), (-37 + k * 5.4, .5)), WIG if k % 2 else JADE, .62)
    for x in (-3, 11): f.limb(S((x, -28), (x + 1, -20), (x - 1, -12), (x + 1, -1)), (1.8, 2.8, 1.6, 2.2), GOLD, -.08, n=24)
    A = lambda q: (q[0] + p['mx'] + p['lean'] * (max(0, -q[1] - 30) / 45) ** 1.25, q[1] - p['up'] * min(1.15, max(0, -q[1] - 18) / 20) + abs(p['lean']) * .012 * max(0, -q[1] - 30)) + tuple(q[2:]); M = lambda *L: [O(A(q)) for q in L]; tl = p['tail']
    f.form(S((-9, -31), (4, -33), (16, -31), (17, -27), (4, -25.6), (-10, -27)), WINE, 3, .04); f.stroke(S((-9, -27.4), (4, -26.4), (16, -27.6)), GOLD[3], .7)
    # his desk: two manuals and a score that never ends
    f.form(S((-58, -40), (-28, -40), (-31, -31), (-40, -24), (-42, -12), (-34, -5), (-32, .5, 1), (-60, .5, 1), (-57, -7), (-52, -14), (-54, -26)), JADE, 6, .02, .1, 8); f.stroke(S((-55, -36), (-50, -25), (-48, -12), (-55, -4)), GOLD[2], .9); f.stroke(S((-33, -36), (-43, -26), (-45, -12), (-38, -4)), GOLD[2], .9); q = O((-46, -30)); f.orb(q[0], q[1], 3., 3.4, GOLD, .06)
    pg = p['page']; bk = f.form(S((-59, -48), (-52, -48), (-50, -66), (-52, -83), (-57, -82), (-58, -64)), JADE, 3, -.05)
    m = f.form(S((-50, -50), (-49, -64), (-50.4, -80 - pg * .3), (-54, -86 - pg, 1), (-60, -85 - pg), (-64.4, -78), (-63 + w_(.1, 1), -62), (-67 + w_(.3, 1.6), -44), (-63 + w_(.5, 1.6), -26), (-67 + w_(.7, 1.4), -13), (-71, -7), (-75, -8.6), (-74, -12), (-77.6, -10), (-77, -4), (-71, -.6), (-62, -4), (-57 + w_(.5, 1.4), -26), (-60 + w_(.3, 1.4), -44), (-57, -62), (-57.6, -76), (-54.4, -78), (-55, -62), (-55, -50)), PAPER, 4, .24)
    for k in range(3): f.stroke(S((-62 + k * 1.7 + w_(.1, .8), -72), (-61.4 + k * 1.7 + w_(.1, 1), -62), (-65 + k * 1.7 + w_(.3, 1.5), -44), (-61.4 + k * 1.7 + w_(.5, 1.5), -26), (-66 + k * 1.7 + w_(.7, 1.4), -13)), PAPER[1], .4, m, 60)
    for k, (u, y) in enumerate(((-60, -70), (-59.6, -64), (-62.4, -55), (-63.4, -47), (-61, -39), (-59.4, -31), (-61, -23), (-64.6, -15), (-52.6, -74), (-52, -67), (-52.4, -60), (-52.6, -54))): q = O((u + w_(.3, .8) * (k < 8), y)); f.flat(((X - q[0]) / 1.7) ** 2 + ((Y - q[1]) / 1.3) ** 2 < 1, WINE[0]); f.flat((np.abs(X - q[0] - 1.2) < .6) & (np.abs(Y - q[1] + 2.) < 2.), WINE[0])
    def manual(x0, x1, y, h):
        f.slab(S((x0 - 1.4, y), (x1 + 1.4, y), (x1 + 2.4, y + h + 2.4), (x0 - .4, y + h + 2.4)), GOLD, .5, .2, .3); f.slab(S((x0, y + .4), (x1, y + .4), (x1 + 1, y + h), (x0 + 1, y + h)), WIG, .84, .1)
        for k in range(int((x1 - x0) / 3.2)): f.stroke(S((x0 + 3 + k * 3.2, y + .6), (x0 + 3.6 + k * 3.2, y + h)), WIG[1], .4); f.slab(S((x0 + 2.2 + k * 3.2, y), (x0 + 3.9 + k * 3.2, y), (x0 + 4.2 + k * 3.2, y + h * .55), (x0 + 2.5 + k * 3.2, y + h * .55)), JADE, .1) if k % 4 != 2 else None
    f.slab(S((-55, -52), (-37, -52), (-29, -40), (-57, -40)), JADE, .56, .2, .4); manual(-53, -36, -51.4, 3.4); manual(-55, -31, -45, 4.)
    # far leg, near leg: silk stockings on two wading bird's shanks
    def leg(k, ft, lo, hx):
        a = A((hx, -33)); a = O(a); kn, fo = O((k[0] + p['mx'], k[1] - p['up'] * .7)), O((ft[0] + p['mx'] * .4, ft[1])); f.form([(a[0] + 4, a[1] - 5), (kn[0] + 1, kn[1] - 5.4), (kn[0] - 4.6, kn[1] - 1), (kn[0] - 3.6, kn[1] + 5), (kn[0] + 4.4, kn[1] + 5), (a[0] + 4, a[1] + 5)], WINE, 5, lo - .02)
        f.form([(kn[0] - 3.4, kn[1] + 2), (kn[0] + 3.8, kn[1] + 2), (kn[0] + 4.8, ln(kn, fo, .34)[1]), (fo[0] + 2., fo[1] - 4), (fo[0] + 2.2, fo[1] + 1), (fo[0] - 2.4, fo[1] + 1), (fo[0] - 2.2, fo[1] - 5), (ln(kn, fo, .4)[0] - 2.6, ln(kn, fo, .4)[1])], WIG, 3, lo + .02); f.form([(kn[0] - 4, kn[1] + 1.4), (kn[0] + 4.4, kn[1] + 1.4), (kn[0] + 4.2, kn[1] + 4.4), (kn[0] - 3.8, kn[1] + 4.4)], GOLD, 2, lo + .06)
        f.form([(fo[0] + 3.4, fo[1] - 1.6), (fo[0] - 3, fo[1] - 1.6), (fo[0] - 9, fo[1] + 1.6), (fo[0] - 11, fo[1] + 4.6, 1), (fo[0] - 1, fo[1] + 4.6), (fo[0] + 1.6, fo[1] + 3.4), (fo[0] + 2, fo[1] + 5, 1), (fo[0] + 4.6, fo[1] + 5, 1)], WINE, 2, lo - .2); f.slab([(fo[0] - 5, fo[1] - 1.6), (fo[0] - 1.8, fo[1] - 2.4), (fo[0] - 1.8, fo[1] + .8), (fo[0] - 5, fo[1] + 1.4)], GOLD, .8)
    leg(p['k2'], p['f2'], -.2, -1)
    # hand: five long bones, bent over the keys or clawing the air
    def hand(W_, a, open_, lo):
        c, s = math.cos(a), math.sin(a); Z = lambda *L: [(W_[0] + u * c - v * s, W_[1] + u * s + v * c) + tuple(z) for u, v, *z in L]
        f.form(Z((-1, -2.6), (4, -3.4), (7.4, -1.6), (7, 2), (3, 3), (-1, 2.6)), SKIN, 2, lo + .06)
        for k, u in enumerate((7.2, 5.6, 3.8, 1.8)):
            v = (-1.8, -.8, .4, 1.6)[k]; d = ((u + 3.4, v - 2.4 + k * .3), (u + 5., v + 3.6)) if open_ < .5 else ((u + 4.6, v - 4 + 2.4 * k), (u + 9.6 - k, v - 6.4 + 4. * k)); f.limb(Z((u - 1, v), *d), (1.5, 1.4, .7), SKIN, lo + .1, n=18, line=SKIN[1])
        if open_ >= .5: f.limb(Z((2, 2), (5, 6), (8, 8)), (1.5, 1.3, .7), SKIN, lo + .06, n=14, line=SKIN[1])
        return Z
    def arm(s0, e, w, lo, wd=1.):                                   # sleeve in one piece, a turned-back cuff and a froth of lace
        s0, e, w = O(A(s0)), O(A(e)), O(A(w)); u1, u2 = math.hypot(e[0] - s0[0], e[1] - s0[1]) or 1, math.hypot(w[0] - e[0], w[1] - e[1]) or 1; n1, n2 = (-(e[1] - s0[1]) / u1, (e[0] - s0[0]) / u1), (-(w[1] - e[1]) / u2, (w[0] - e[0]) / u2); v = lambda q, n, k: (q[0] + n[0] * k, q[1] + n[1] * k); bx = 1 if n1[0] * (w[0] - e[0]) + n1[1] * (w[1] - e[1]) < 0 else -1
        r = ln(e, w, .62); el = (e[0] + (n1[0] + n2[0]) * bx * 3.4 * wd, e[1] + (n1[1] + n2[1]) * bx * 3.4 * wd); il = (e[0] - (n1[0] + n2[0]) * bx * 2.6, e[1] - (n1[1] + n2[1]) * bx * 2.6); m1 = ln(s0, e, .45)
        P = [v(s0, n1, bx * 6.4 * wd), v(m1, n1, bx * 5.8 * wd), el, v(r, n2, bx * 4.8), v(r, n2, -bx * 4.8), il, v(m1, n1, -bx * 5.6 * wd), v(s0, n1, -bx * 6.4 * wd)]; f.form(P, WINE, 6, lo + .04); f.stroke([v(m1, n1, bx * 1.), v(e, n1, bx * .6), v(r, n2, -bx * 2)], WINE[0], .8); f.stroke([v(s0, n1, bx * 3.4), v(m1, n1, bx * 3.6), v(e, n1, bx * 3)], WINE[4], .6)
        d = ((w[0] - e[0]) / u2, (w[1] - e[1]) / u2); z = lambda k, h: (e[0] + d[0] * u2 * k + n2[0] * h, e[1] + d[1] * u2 * k + n2[1] * h); f.form([z(.86, -4.6), z(1.0, -5.4), z(1.02, -1.6), z(1.08, 1), z(1.0, 6), z(.84, 5)], WIG, 2, lo + .12); f.form([z(.5, -5.6), z(.9, -7.), z(.92, 0), z(.9, 7.), z(.5, 5.6)], WINE, 3, lo + .18); f.stroke([z(.88, -6.4), z(.9, 0), z(.88, 6.4)], GOLD[3], .9)
        for h in (-3.4, 0, 3.4): q = z(.66, h); f.orb(q[0], q[1], 1.1, 1.1, GOLD, .24)
        return w, math.atan2(d[1], d[0])
    # far arm: it writes. The other one has not noticed
    W2, a2 = arm((-7, -63), p['e2'], p['w2'], -.12, .9)
    if p['quill'] or p['fork']:
        g = -1.12 + .10 * w_(0, 1) + p['qa'] + (((a2 - math.pi + math.pi) % tau) - math.pi - .56) * .6; c, s = math.cos(g), math.sin(g); o = (W2[0] + math.cos(a2) * 9, W2[1] + math.sin(a2) * 9 + 1); Z = lambda *L: [(o[0] + u * c - v * s, o[1] + u * s + v * c) + tuple(z) for u, v, *z in L]
        if p['fork']: f.limb(Z((-4, 0), (6, 0)), (1.5, 1.5), TIN, .2, n=10); f.limb(Z((20, -3.6), (9, -3.6), (6, 0), (9, 3.6), (20, 3.6)), (1.3, 1.3, 1.5, 1.3, 1.3), TIN, .26, n=40)
        else: f.form(Z((-7, 0, 1), (4, -1), (8, -4.6), (17, -7), (27, -5), (35, 2, 1), (27, 3), (23, 1.6), (19, 4.4), (10, 3), (4, .8)), WIG, 3, .10); f.stroke(Z((-7, 0), (8, -.4), (20, -1.4), (33, 1.4)), WIG[1], .6); [f.stroke(Z((u, -1), (u + 4, -4.6)), WIG[2], .5) for u in (11, 16, 21, 26)]; f.flat(np.hypot(X - Z((-7, 0))[0][0], Y - Z((-7, 0))[0][1]) < 1.2, WINE[0])
    hand(W2, a2, 0 if p['quill'] or p['fork'] else p['h2'], -.02)
    leg(p['k1'], p['f1'], .0, 5)
    # the coat: tails to the floor, a trunk bent by the trade
    T = lambda x, y, k: (x + p['mx'] + tl * k, y - p['up'] * .4 * (-y / 30))
    f.form(M((0, -44), (12, -46), (18, -38)) + S(T(25, -26, .3), T(30, -13, .8), T(37, -2, 1.3) + (1,), T(28, -4, 1.1), T(20, -10, .8), T(21, -1, 1.) + (1,), T(12, -5, .8), T(6, -15, .4), T(2, -25, .1)) + M((-4, -32)), WINE, 7, .0); f.stroke(M((9, -40)) + S(T(16, -26, .3), T(20, -11, .8)), WINE[0], 1.); f.stroke(M((4, -36)) + S(T(9, -22, .3), T(15, -6, .8)), WINE[1], .8); f.stroke(M((15, -40)) + S(T(22, -26, .3), T(27, -14, .8), T(35, -3, 1.2)), GOLD[2], .8); f.stroke(M((12, -38)) + S(T(19, -26, .3), T(24, -12, .8)), WINE[4], .6)
    m = f.form(M((-9, -31), (6, -29), (16, -34), (19, -46), (17, -60), (9, -70), (-2, -72), (-10, -67), (-14, -57), (-13, -44)), WINE, 9, .02)
    f.form(M((-9, -32), (-3, -33), (-2, -46), (-5, -60), (-9, -67), (-13.6, -58), (-13, -44)), GOLD, 4, -.06); [f.stroke(M((-13 + abs(k - 2) * .4, -38 - k * 6), (-7, -37 - k * 6), (-3, -38 - k * 6)), GOLD[1], .5) for k in range(5)]; f.stroke(M((-2.4, -33), (-1.4, -46), (-4, -60), (-6, -67)), GOLD[4], .8)
    f.stroke(M((12, -36), (13, -48), (10, -62)), WINE[1], .8, m); f.stroke(M((15.6, -38), (17, -50), (14.4, -61)), WINE[4], .6, m); f.stroke(M((3, -31), (5, -40), (3, -50)), WINE[1], .7, m)
    for k in range(3): q = O(A((2.6 - k * .6, -36 - k * 6))); f.orb(q[0], q[1], 1.3, 1.3, GOLD, .22)
    f.form(M((-5, -70), (-13, -68), (-18, -61), (-15, -56), (-18, -51), (-14, -46, 1), (-10, -52), (-9, -58), (-3, -64)), WIG, 3, .10); [f.stroke(M(*L), WIG[1], .5) for L in (((-8, -67), (-13, -62), (-15, -59)), ((-8, -63), (-12, -56), (-15, -52)))]
    W1 = None
    if p['back']: W1, a1 = arm((3, -63), p['e'], p['w'], .04); hand(W1, a1, p['h'], .06)
    # his head: all chin, and a wig with an opinion of its own
    o_ = A((-9, -69)); hx_, hy_ = O((o_[0] + p['head'][0], o_[1] + p['head'][1])); r = p['head'][2] + p['lean'] * .006; c, s = math.cos(r), math.sin(r); K = lambda *L: [(hx_ + ((q[0] + 9) * c - (q[1] + 70) * s) * 1.1, hy_ + ((q[0] + 9) * s + (q[1] + 70) * c) * 1.1) + tuple(q[2:]) for q in L]; j = p['jaw']; pn = p['pony']; wx, wy, wr = p['wig']; wg = about((-8, -86), wr, (wx, wy)); V = lambda *L: K(*[wg(q) for q in L])
    f.form(K((-12, -72), (-2, -74), (2, -66), (-4, -61), (-12, -62)), SKIN, 4, -.16)
    if p['wig'] == (0., 0., 0.) or True:
        f.form(V((1, -82), (6, -80), (14 + pn * .5, -76), (18 + pn, -66), (16 + pn * 1.4, -56, 1), (11 + pn, -62), (7 + pn * .5, -70)), WIG, 3, -.06); f.stroke(V((6, -78), (12 + pn * .6, -71), (15 + pn * 1.2, -60)), WIG[1], .6)
        f.form(V((4, -80), (11 + pn * .3, -88, 1), (12 + pn * .3, -80), (7, -78), (13 + pn * .5, -72, 1), (5, -74), (1, -76)), JADE, 2, .04)
    f.form(K((-19, -89), (-22.4, -83), (-22, -78), (-24.6, -73 + j), (-23, -69 + 3 * j), (-27, -64 + 6 * j), (-25, -60 + 6.6 * j), (-20, -59.6 + 6 * j), (-13, -63 + 4 * j), (-4, -70 + j), (-1, -78), (-4, -88), (-12, -92)), SKIN, 7, .05, .08, 3)
    if j > .12: f.flat(ring(K((-23.6, -70.6), (-17, -71), (-13, -69 + 2 * j), (-16, -66 + 5 * j), (-22.4, -66.6 + 5 * j))), WINE[0]); f.teeth(K((-22.8, -70.6))[0], K((-15.4, -70.8))[0], 4, 2.1, WIG, .95); f.teeth(K((-21.6, -66 + 5 * j))[0], K((-16, -66 + 4.6 * j))[0], 3, -1.6, WIG, .8)
    else: f.stroke(K((-23.4, -69), (-18.6, -69.6), (-14, -72.4)), SKIN[0], .9)
    f.stroke(K((-14, -78), (-11.6, -73), (-13, -67 + 3 * j)), SKIN[1], .7); f.stroke(K((-9, -76), (-8, -71)), SKIN[1], .6); f.stroke(K((-24, -62.6 + 6.4 * j), (-22, -61.4 + 6.4 * j)), SKIN[1], .7)
    for x, y, wd, k in ((-20.6, -81, 2.8, 1), (-12.4, -80.6, 3.7, -1)):
        q = K((x, y))[0]; f.flat(np.hypot((X - q[0]) / (wd + 1.4), (Y - q[1]) / 4.6) < 1, SKIN[0]); f.eye(q[0], q[1] + .2, wd + .2, 3.6, SOUND, p['eye'], .42 * k * (1 + p['brow']), SKIN[0], look=(-.8, .3)); g = (np.abs(X - q[0] + 1.) < .7) & (np.abs(Y - q[1] - .4) < 1.4 * min(1, p['eye'])); f.flat(g if p['eye'] > .3 else g & False, SKIN[0])
    br = 1.6 * p['brow']; f.form(K((-8, -87), (-13, -86.4 + br * .5), (-17.4, -83.6 + br), (-16.6, -82 + br), (-12, -83.6 + br * .5), (-6.6, -84.4)), WIG, 2, .06); f.form(K((-24, -88), (-19.6, -84 + br), (-19.4, -82.4 + br), (-24, -85)), WIG, 2, .0)
    f.form(K((-16.6, -81), (-20, -80), (-27, -78), (-33.6, -73), (-34.6, -69.4), (-31, -69.8), (-26, -72.6), (-20, -73), (-16, -75)), SKIN, 3, .14); f.stroke(K((-20, -78.4), (-27, -76.4), (-32, -72.6)), SKIN[4], .6); q = K((-24, -73.6))[0]; f.flat((np.abs(X - q[0]) < 1.3) & (np.abs(Y - q[1]) < .7), SKIN[0]); q = K((-33.4, -69.6))[0]; f.form([(q[0] - 1.3, q[1] - .6), (q[0] + 1.3, q[1] - .6), (q[0], q[1] + 5, 1)], TIN, 2, .3)
    f.form(V((-23.4, -87), (-23, -95), (-17, -101), (-14, -108, 1), (-9, -102), (-2, -103), (6, -98), (8, -90), (6, -80), (1, -76), (-5, -80), (-7, -88), (-14, -92), (-20, -90)), WIG, 6, .06, .06, 4)
    for L in (((-21, -90), (-17, -97), (-10, -99)), ((-15, -93), (-9, -97), (-1, -98)), ((-7, -90), (0, -94), (6, -91)), ((-4, -84), (2, -87), (6, -84))): f.stroke(V(*L), WIG[1], .7)
    for x, y, rx in ((-3.4, -83, 5.4), (-2.6, -76, 5.2), (-2.4, -69.6, 4.6)): q = V((x, y))[0]; m, _, _ = f.orb(q[0], q[1], rx, 3.7, WIG, .06, r + wr); u = np.hypot((X - q[0]) / rx, (Y - q[1]) / 3.7); f.flat(m & (np.abs(u - .56) < .13), WIG[1]); f.flat(np.hypot(X - q[0], Y - q[1]) < .9, WIG[0])
    # near arm: it plays
    if not p['back']: W1, a1 = arm((3, -63), p['e'], p['w'], .04); hand(W1, a1, p['h'], .06)
    for x, y, k, c in p['notes']:                                    # what he plays can be seen
        x, y = CX + x, GROUND + y; m = (((X - x) * .94 + (Y - y) * -.34) / (2.9 * k)) ** 2 + (((X - x) * .34 + (Y - y) * .94) / (2.1 * k)) ** 2 < 1; m |= (np.abs(X - x - 2.3 * k) < .75) & (Y < y) & (Y > y - 9 * k); m |= (np.abs(X - x - 4.2 * k) < 2. * k) & (np.abs(Y - y + 8.4 * k - (X - x - 2.3 * k) * .6) < 1.1) if c else np.zeros_like(m); f.glow(np.where(m & ~f.solid, .72, 0), SOUND)
    for x, y, a, k in p['sheets']:
        x, y = CX + x, min(GROUND - 2, GROUND + y); c, s = math.cos(a), math.sin(a); Z = lambda *L: [(x + (u * c - v * s) * k, y + (u * s + v * c) * k) + tuple(z) for u, v, *z in L]; f.form(Z((-7, -5, 1), (0, -7), (7, -5, 1), (7, 5, 1), (0, 3), (-7, 5, 1)), PAPER, 2, .24); [f.stroke(Z((-5, v), (0, v - 1.6), (5, v)), PAPER[1], .4) for v in (-3, 0, 3)]
    f.p = p; f.O = O; return f
KEYS = ((-28., -51.), (-24., -47.), (-30., -52.), (-25., -46.))
def idle(i):
    t, b, l, l2, l3 = sway(i); g = {14: .4, 15: 1., 16: 1.2, 17: 1.1, 18: .5}.get(i, 0); d = (1, 1, 0, 0, 1, 0)[i % 6]        # it plays; every so often one bar is so good that he has to let go of it
    v = [max(0., math.sin(tau * (2 * t - k * .2))) for k in (0, 3, 1, 4, 2)]; w = KEYS[(i // 3) % 4 if i < 12 else (i // 3 + 1) % 4 if i < 21 else 0]
    return figure(t=t, ph=tuple(2.4 * q for q in v), pl=tuple(.9 * q ** 2 for q in v), bel=.5 + .3 * b, lean=.8 * l + 3 * g, head=(-.5 * l2 + 1.4 * g, .5 * l2 - .9 * g, .03 * l3 + .10 * g), eye={6: .5, 7: .1, 8: .5, 15: .3, 16: .12, 17: .3}.get(i, .85), brow=.3 - .5 * g, jaw=.12 * g,
        e=(-9 - 1.2 * g, -45 - 3 * g), w=(w[0] + 1.5 * g, w[1] + 1.4 * d * (g == 0) - 3.4 * g), h=1. if g > .8 else 0., w2=(-39 + .8 * math.sin(tau * 4 * t), -64 + 1.1 * math.cos(tau * 4 * t)), qa=.07 * math.sin(tau * 4 * t), f1=(-15 - .4 * l, -5 - 2.4 * max(0, math.sin(tau * 2 * t))), k1=(-19, -37 - 1.4 * max(0, math.sin(tau * 2 * t))), tail=1.4 * l3, pony=1.2 * l3,
        notes=((-66 - 5 * (i - 14), -92 - 3 * (i - 14), .9, i % 2),) if 14 <= i <= 18 else ())
Z5 = (0., 0., 0., 0., 0.)
AT = steps(BASE, None,
    dict(lean=5, up=0, head=(1, -1, .10), e=(-12, -47), w=(-30, -53), h=1., e2=(-22, -60), w2=(-36, -74), qa=.2, bel=.9, ph=(-2,) * 5, eye=.7, brow=.6, tail=-1, tr=-.2),
    dict(lean=9, up=4, head=(2, -2, .2), back=1, e=(-13, -70), w=(-22, -86), e2=(-26, -68), w2=(-39, -86), qa=.4, bel=1.4, ph=(-5,) * 5, eye=.9, brow=.9, jaw=.3, tail=-2, k1=(-20, -34), k2=(-25, -33), skew=1),
    dict(lean=13, up=11, mx=2, head=(2, -2, .3), e=(-8, -78), w=(-15, -98), e2=(-25, -76), w2=(-35, -97), qa=.7, bel=1.8, ph=(-9,) * 5, eye=1.05, brow=1.1, jaw=.6, tail=-3, pony=-2, k1=(-16, -36), k2=(-22, -35), skew=3, tr=-.7),
    dict(x=-9, y=4, back=0, lean=-8, up=9, mx=-3, head=(-2, 0, -.06), e=(-22, -55), w=(-41, -58), h=1., e2=(-29, -60), w2=(-48, -68), qa=.1, bel=.7, ph=(5, 8, 11, 8, 5), pl=(.4,) * 5, jaw=.8, tail=8, pony=5, skew=-4, tr=.6, tl=.4, ta=-.04),
    dict(x=-20, y=0, sq=.955, lean=-17, up=4, mx=-5, head=(-2, 1, -.12), e=(-22, -52), w=(-39, -50), h=0., e2=(-31, -55), w2=(-46, -56), quill=0, h2=0., bel=-.25, ph=(16, 20, 24, 20, 16), pl=(1.,) * 5, tr=1.7, tl=1., ta=-.10, jaw=1., eye=1.15, tail=12, pony=7, skew=-7, wig=(0, -1.6, -.05), sheets=((-84, -92, .5, 1.), (-104, -40, -.4, .8))),
    dict(x=-19, sq=.98, lean=-15, ph=(9, 12, 15, 12, 9), pl=(.8,) * 5, tr=1.3, tl=.7, ta=-.06, tail=5, pony=1, skew=-4, jaw=.8, wig=(0, 0, 0), sheets=((-90, -70, 1.1, 1.), (-116, -16, .3, .8))),
    dict(x=-12, sq=1., lean=-8, up=2, mx=-3, head=(-1, 0, -.04), e=(-16, -50), w=(-33, -54), h=1., e2=(-27, -56), w2=(-42, -62), quill=1, qa=0., bel=.2, ph=(3, 5, 6, 5, 3), pl=(.4,) * 5, tr=.6, tl=.2, ta=0., tail=-3, pony=-3, skew=0., jaw=.3, eye=.9, brow=.6, sheets=((-92, -34, 1.9, 1.), (-122, -2, 0, .8))),
    dict(x=-5, lean=-2, up=0, mx=-1, head=(0, 0, 0), e=(-11, -47), w=(-29, -54), h=0., e2=(-25, -57), w2=(-39, -64), ph=(-1,) * 5, pl=Z5, bel=.4, tr=0., tl=0., tail=-1.6, pony=-1, jaw=0., sheets=((-94, -4, 2.8, 1.),)), dict(x=-1, lean=0., mx=0., ph=Z5, w=(-28, -51), tail=.6, pony=.4, bel=.5, eye=.85, brow=.4, sheets=()))
def waves(f, R, k, a=.62, n=3, r=None, gap=13):                      # a chord, seen from outside
    for q in f.bells:
        d = np.hypot(X - q[0] - 6, (Y - q[1])); an = np.abs(np.arctan2(Y - q[1], -(X - q[0] - 6)))
        for j in range(n):
            e = R - j * gap
            if e > 8: f.glow(np.where((np.abs(d - e) < 1.9 - .3 * j) & (an < a * (1 - .12 * j)) & (noise(an * 14 + j * 3, d * .1, 6) > .22), k * (1.05 - .2 * j) * (1 - .5 * an / a), 0) * (~f.solid), r or SOUND)
def attack(i):
    f = idle(0) if i == 0 else figure(**{**AT[i], 't': i / 10})
    if i == 4: waves(f, 22, .7, .5, 2)
    if i == 5: waves(f, 58, 1., .55, 4); f.glow(blast(CX - 150, GROUND - 66, 30, 1.05, 4, 1.5) * (~f.solid) * (X > 2), SOUND); dust(f, CX - 60, GROUND - 1, 8, 26, .9, 2, TIN[1:5])
    if i == 6: waves(f, 88, .75, .5, 3); sparks(f, [(CX - 150 + 38 * math.cos(j * 2.4), GROUND - 66 + 46 * math.sin(j * 1.9), 1.2) for j in range(14)], SOUND); dust(f, CX - 60, GROUND - 3, 8, 34, .6, 2, TIN[1:5])
    if i == 7: waves(f, 112, .42, .42, 1)
    return f
def fugue(f, L, k=1., tilt=0.):                                    # the castle is his instrument too: tin pipes come up through the floor
    for x, h, r in L:
        if h < 3: continue
        x0, y0 = CX + x, GROUND + 1; a = tilt * (.5 + .5 * math.sin(x)); tx, ty = x0 - h * .16 + a * h, y0 - h; f.limb([(x0, y0), ((x0 * 2 + tx) / 3, (y0 * 2 + ty) / 3), ((x0 + tx * 2) / 3, (y0 + ty * 2) / 3), (tx, ty)], (r,) * 4, TIN, .0, lambda q, d: .12 * (noise(X * .5, Y * .12 + x, 5) - .5), n=50)
        u, v = X - tx, Y - ty; co, si = math.cos(-.16 + a), math.sin(-.16 + a); u, v = u * co + v * si, -u * si + v * co; f.solid &= ~((v < 0) & (np.hypot(u, v) < r + .4)); f.flat((u / (r + .3)) ** 2 + (v / (r * .5)) ** 2 < 1, TIN[5]); m = (u / (r - 1)) ** 2 + (v / (r * .5 - .8)) ** 2 < 1; f.flat(m, TIN[0]); f.glow(np.where(m, .5 + .5 * k, 0), SOUND)
        if h > 26: q = (x0 - 14 * .16, y0 - 14); m = ring([(q[0] - r * .6, q[1] + 2), (q[0] - r * .5, q[1] - 2), (q[0], q[1] - 6, 1), (q[0] + r * .5, q[1] - 2), (q[0] + r * .6, q[1] + 2)]); f.flat(grow(m), TIN[4]); f.flat(m, TIN[0]); f.glow(np.where(m, .3 + .6 * k, 0), SOUND)
        for z in (3., 10.): q = curve([(x0, y0), (tx, ty)], 1 - z / h) if h > 30 else None; f.limb([(q[0] - r - 1, q[1] - 1), (q[0], q[1] + r * .32), (q[0] + r + 1, q[1] - 1)], (1.1, 1.3, 1.1), GOLD, .08, n=30) if q is not None else None
        for j in (1, 2, 3): e = r * (1 + .28 * j); w = np.hypot((u + j * 1.2) / e, (v + j * 6.4 * (.5 + .5 * k)) / (e * .42)); f.glow(np.where((np.abs(w - 1) < .16) & ~f.solid, (1.05 - .24 * j) * k, 0), SOUND)
        for s in (-1, 1): f.form([(x0 + s * (r - 2), GROUND + .5, 1), (x0 + s * (r + 1.5), GROUND - 9, 1), (x0 + s * (r + 6), GROUND + .5, 1)], TIN, 2, .1)
HV = steps(BASE, None,
    dict(lean=3, head=(1, -1, .06), e=(-11, -46), w=(-28, -53), h=1., w2=(-36, -68), brow=.8, eye=.6, bel=.8, ph=(-2,) * 5),
    dict(lean=-3, head=(-1, 1, -.14), e=(-14, -50), w=(-31, -58), e2=(-22, -56), w2=(-35, -61), h2=1., quill=0, eye=.5, brow=1.2, bel=1., ph=(-5,) * 5, jaw=.1),
    dict(lean=4, up=8, mx=2, head=(0, -1, .08), e=(-14, -49), w=(-32, -55), e2=(-24, -64), w2=(-38, -79), eye=.9, bel=1.4, ph=(-9,) * 5, tail=-2, k1=(-15, -37), k2=(-21, -36), skew=2, tr=-.4),
    dict(lean=10, up=19, mx=5, back=1, head=(1, -2, .2), e=(-14, -76), w=(-24, -95), e2=(-28, -74), w2=(-41, -91), eye=1., jaw=.5, bel=1.9, ph=(-15,) * 5, tail=-4, pony=-3, k1=(-9, -40), k2=(-14, -38), skew=4, tr=-.9, wig=(0, -1, .04)),
    dict(lean=14, up=24, mx=6, head=(2, -3, .34), e=(-9, -82), w=(-13, -104), e2=(-27, -80), w2=(-35, -101), eye=1.1, jaw=.8, bel=2.2, ph=(-20,) * 5, tail=-6, pony=-4, skew=6, brow=1.3, tr=-1.2, wig=(0, -2, .08)),
    dict(lean=15, up=25, head=(2, -4, .38), w=(-11, -106), w2=(-33, -103), bel=2.3, ph=(-22,) * 5, pl=(.3,) * 5, skew=7),
    dict(x=-12, y=8, back=0, lean=-14, up=18, mx=-4, head=(-3, 0, -.12), e=(-22, -49), w=(-45, -50), e2=(-31, -62), w2=(-55, -68), jaw=1.1, bel=.8, ph=(6, 10, 14, 10, 6), pl=(.7,) * 5, tail=12, pony=8, skew=-6, tr=.4, tl=.5, k1=(-16, -40), k2=(-22, -38), wig=(1, -4, -.08)),
    dict(x=-26, y=0, sq=.93, lean=-24, up=5, mx=-6, head=(-3, 2, -.2), e=(-24, -53), w=(-40, -47), h=0., e2=(-32, -56), w2=(-46, -50), h2=0., bel=-.45, ph=(24, 30, 36, 30, 24), pl=(1.,) * 5, tl=1., tr=1.2, ta=.10, jaw=1.15, eye=1.2, tail=18, pony=10, skew=-10, wig=(2, -5, -.1), k1=(-21, -36), k2=(-26, -34), sheets=((-90, -96, .5, 1.), (-44, -126, -.6, .9), (-62, -112, 1.4, .8))),
    dict(x=-27, sq=.96, lean=-25, ph=(26, 34, 40, 34, 26), jaw=1.2, tail=9, pony=4, skew=-8, wig=(1, -2, -.04), sheets=((-98, -104, 1.1, 1.), (-46, -132, .1, .9), (-78, -106, 2.2, .8)), w=(-39, -51), w2=(-47, -46)),
    dict(x=-26, sq=.98, lean=-22, ph=(15, 20, 24, 20, 15), pl=(.8,) * 5, tl=.6, tr=.8, tail=2, pony=-3, skew=-4, wig=(0, 0, 0), bel=0., w=(-40, -47), w2=(-46, -50), jaw=.8, sheets=((-106, -82, 1.9, 1.), (-50, -122, .8, .9), (-86, -70, 3., .8))),
    dict(x=-18, sq=1., lean=-12, up=2, mx=-3, head=(-1, 1, -.08), e=(-17, -50), w=(-32, -52), e2=(-27, -56), w2=(-41, -60), ph=(6, 8, 10, 8, 6), pl=(.4,) * 5, tl=.2, tr=.3, ta=0., tail=-3, pony=-3, skew=0., jaw=.3, eye=.8, bel=.3, sheets=((-112, -40, 2.7, 1.), (-56, -104, 1.7, .9))),
    dict(x=-8, lean=-4, up=0, mx=-1, head=(0, 0, 0), e=(-11, -47), w=(-28, -52), e2=(-25, -57), w2=(-39, -64), quill=1, ph=(0,) * 5, pl=Z5, tl=0., tr=0., tail=-1.6, pony=-1, jaw=0., sheets=((-114, -3, 3.1, 1.), (-64, -10, 2.8, .9))), dict(x=-2, lean=0, mx=0, tail=.6, pony=.4, bel=.5, eye=.85, brow=.4, w=(-28, -51), k1=BASE['k1'], k2=BASE['k2'], sheets=()))
RISE = {7: ((-98, 16, 5),), 8: ((-98, 34, 5.4), (-118, 56, 6.4), (-140, 82, 7.4), (-164, 112, 9.4), (-190, 60, 6.6)), 9: ((-98, 40, 5.4), (-118, 64, 6.4), (-140, 94, 7.4), (-164, 126, 9.4), (-190, 76, 6.6)), 10: ((-98, 26, 5.4), (-118, 46, 6.4), (-140, 74, 7.4), (-164, 102, 9.4), (-190, 60, 6.6)), 11: ((-118, 14, 6.4), (-140, 34, 7.4), (-164, 54, 9.4), (-190, 24, 6.6)), 12: ((-140, 6, 7.4), (-164, 16, 9.4))}
def heavy(i):
    if i == 0: return idle(0)
    f = figure(**{**HV[i], 't': i / 14})
    if i in (5, 6): q = f.O((40, -70)); g = np.hypot((X - q[0]) / 60, (Y - q[1]) / 74); f.glow(np.where((np.abs(g - (1.0 if i == 6 else 1.2)) < .03) & (Y < GROUND - 6) & (noise(np.arctan2(Y - q[1], X - q[0]) * 7, Y * .02, 4) > .45), .8, 0) * (~f.solid), SOUND)      # it draws breath
    if i in RISE: fugue(f, RISE[i], {7: .6, 8: 1., 9: 1., 10: .8, 11: .35, 12: .1}[i], {8: -.02, 9: .03}.get(i, 0))
    if i == 7: dust(f, CX - 90, GROUND - 1, 8, 24, .8, 2, TIN[1:5])
    if i == 8: waves(f, 40, .9, .5, 2); dust(f, CX - 128, GROUND - 1, 14, 58, 1.2, 3, TIN[1:5]); sparks(f, [(CX - 134 + 62 * math.cos(j * 2.4), GROUND - 74 + 66 * math.sin(j * 1.9), 1.3) for j in range(20)], SOUND)
    if i == 9: waves(f, 70, .8, .5, 3); dust(f, CX - 128, GROUND - 3, 14, 66, .9, 3, TIN[1:5]); sparks(f, [(CX - 134 + 66 * math.cos(j * 2.4 + .5), GROUND - 80 + 74 * math.sin(j * 1.9 + .4), 1.1) for j in range(20)], SOUND)
    if i == 11: dust(f, CX - 134, GROUND - 1, 12, 52, .8, 5, TIN[1:5])
    return f
FK = dict(quill=0, fork=1)
CT = steps(BASE, None,
    dict(head=(1, 0, .06), w2=(-34, -60), qa=.1, brow=0., lean=2, eye=.6), dict(FK, lean=5, head=(2, -1, .2), e2=(-24, -60), w2=(-32, -66), qa=.2, eye=.4, w=(-27, -49)),
    dict(lean=8, up=2, head=(3, -2, .3), e2=(-26, -68), w2=(-34, -80), qa=.45, eye=.25, w=(-28, -47), bel=.9),
    dict(lean=9, up=3, head=(3, -3, .36), w2=(-33, -84), eye=.1, brow=-.6, bel=1.1, tail=1), dict(head=(3, -3, .30), w2=(-33, -83)), dict(head=(3, -3, .37), w2=(-33, -84), tail=-1), dict(head=(3, -3, .31), w2=(-33, -83)), dict(head=(3, -3, .37), w2=(-33, -84), tail=1, eye=.3),
    dict(lean=5, up=1, head=(1, -1, .12), w2=(-34, -72), qa=.2, eye=.8, brow=.2, w=(-27, -50), bel=.7, jaw=.2), dict(quill=1, fork=0, lean=1, up=0, head=(0, 0, .02), e2=(-25, -57), w2=(-38, -65), qa=0., e=(-9, -45), w=(-27, -53), h=0., eye=.85, brow=.3, jaw=0., bel=.5, tail=0), None)
def cast(i):
    if i in (0, 11): return idle(0)
    k = i - 4; order = (0, 1, 2, 3, 4); hh = tuple((12. if order[q] == k else 5. if order[q] < k else 0.) if 3 < i < 9 else (3. if i == 9 else 0.) for q in range(5)); lt = tuple((1. if order[q] == k else .5 if order[q] < k else 0.) if 3 < i < 9 else (.3 if i == 9 else 0.) for q in range(5))
    f = figure(**{**CT[i], 'ph': hh, 'pl': lt, 't': i / 12}); g = {3: .35, 4: .75, 5: .95, 6: 1., 7: 1., 8: .8, 9: .35}.get(i, 0)
    if g:                                                          # five lines of music close round him, and the notes walk on them
        cx, cy = CX - 2, GROUND - 62; an = np.arctan2((Y - cy) / .92, X - cx); d = np.hypot(X - cx, (Y - cy) / .92) - 4 * np.sin(an * 3 + i * .8); R0 = 88 + 6 * g; air = (~f.solid) & (Y < GROUND - 1)
        for j in range(5): f.glow(np.where((np.abs(d - R0 - j * 4.4) < .62) & (an < math.pi) & (np.cos(an - i * .9 - j * .1) > -.72 * g - .2), .52 * g + .1, 0) * air, SOUND)
        for j in range(9):
            a = j * tau / 9 + i * .16; e = R0 + 2 + (j * 3 % 5) * 3.6 + 4 * math.sin(a * 3 + i * .8); x, y = cx + e * math.cos(a), cy + e * math.sin(a) * .92
            if y < GROUND - 6: m = ((X - x) / 3.) ** 2 + ((Y - y) / 2.3) ** 2 < 1; m |= (np.abs(X - x - 2.4) < .75) & (Y < y) & (Y > y - 10); m |= (j % 2 == 0) & (np.abs(X - x - 4.4) < 2.2) & (np.abs(Y - y + 9 - (X - x - 2.4) * .6) < 1.1); f.glow(np.where(m, .95 * g, 0) * air, SOUND)
        q = f.O((-41, -101)); f.glow(np.where(np.abs(np.hypot(X - q[0], Y - q[1]) - 6 - 3 * (i % 2)) < .8, .6 * g, 0) * (~f.solid), SOUND)
    return f
HT = steps(BASE, dict(x=7, lean=13, up=5, back=1, head=(3, -2, .34), jaw=1.1, eye=.2, brow=-1., e=(-14, -68), w=(-26, -84), h=1., e2=(-24, -70), w2=(-38, -86), quill=0, wig=(6, -9, .35), tail=-5, pony=6, skew=6, ph=(4, -5, 7, -3, 5), droop=.14, bel=-.1, tr=-.5, ta=.2, sheets=((-66, -96, .5, 1.),)),
    dict(x=11, lean=17, up=3, head=(4, 0, .46), jaw=1.2, eye=.1, e=(-12, -70), w=(-20, -89), w2=(-31, -92), wig=(10, -17, .7), tail=-7, pony=8, skew=9, ph=(-4, 6, -5, 6, -3), droop=.22, sheets=((-76, -104, 1.2, 1.), (-60, -60, .2, .8))),
    dict(x=8, lean=8, up=0, back=0, head=(2, 0, .16), jaw=.6, eye=.5, e=(-11, -47), w=(-29, -51), e2=(-22, -62), w2=(-30, -78), wig=(6, -14, .4), tail=2, pony=-3, skew=4, ph=(2, -2, 3, -2, 2), droop=.1, ta=.05, sheets=((-86, -78, 1.9, 1.), (-66, -30, 1.1, .8)), tr=0., bel=.3),
    dict(x=5, lean=4, head=(1, 0, .04), jaw=.2, eye=.7, brow=.9, e=(-10, -46), w=(-28, -50), wig=(1, -4, .1), back=0, e2=(-23, -58), w2=(-33, -66), tail=1, pony=2, skew=1, ph=Z5, droop=0., ta=0., sheets=((-94, -40, 2.6, 1.), (-70, -4, 2., .8)), bel=.5), dict(x=2, lean=1, head=(0, 1, 0.), wig=(0, 0, 0), jaw=0., eye=.8, w=(-28, -52), e=(-10, -46), brow=.9, pony=0., quill=1, e2=(-25, -57), w2=(-38, -65), sheets=((-98, -4, 3., 1.),)), dict(x=1, lean=0, h=0., w=(-28, -52), e=(-9, -45), brow=.6, tail=0., skew=0., sheets=()), None)
def hurt(i): return idle(0) if i == 6 else figure(**{**HT[i], 't': i / 7})
DT = steps(BASE, dict(HT[0]), dict(HT[1]), dict(x=6, lean=5, back=0, head=(1, 0, .06), jaw=.5, eye=1.05, brow=-1., e=(-11, -47), w=(-28, -51), h=1., e2=(-23, -60), w2=(-34, -70), quill=0, wig=(3, -6, .2), droop=.05, ph=Z5, skew=2),
    dict(x=4, lean=-1, head=(0, 1, -.04), e=(-10, -46), w=(-29, -50), h=0., wig=(0, 0, .06), jaw=.2, droop=.02, pl=(0., 0., .8, 0., 0.), ph=(0., 0., 5., 0., 0.), eye=.9, bel=.6, skew=0.), dict(lean=2, head=(2, -1, .22), pl=(0., 0., .2, 0., 0.), ph=(0., 0., -4., 0., 0.), droop=.22, w=(-26, -54), h=1., bel=.35, ta=-.05, jaw=.6), dict(lean=3, head=(2, -1, .26), pl=Z5, ph=(-3,) * 5, droop=.5, bel=.1, ta=-.12, tr=-.4, jaw=.8, brow=-1.2),
    dict(lean=-4, head=(0, 1, -.06), droop=.78, ph=(-7,) * 5, bel=-.2, w=(-27, -48), e=(-10, -44), jaw=.4, eye=.7, w2=(-36, -60), e2=(-24, -56), tail=3, sheets=((-72, -96, .4, 1.),)), dict(lean=-13, up=-1, head=(-2, 4, -.3), droop=.95, ph=(-10,) * 5, bel=-.35, e=(-15, -44), w=(-33, -46), e2=(-26, -52), w2=(-44, -52), wig=(-1, 0, -.1), eye=.4, tail=7, pony=4, sheets=((-80, -70, 1.3, 1.), (-52, -106, .2, .9))),
    dict(lean=-21, up=-3, head=(-4, 9, -.62), droop=1.06, e=(-18, -40), w=(-36, -42), w2=(-48, -44), wig=(-5, 1, -.3), eye=.1, jaw=.3, pl=(.5, 0, 0, .4, 0), sheets=((-86, -38, 2.1, 1.), (-46, -82, 1., .9))), dict(lean=-22, head=(-4, 10, -.66), pl=Z5, wig=(-9, 3, -.55), sheets=((-88, -8, 2.9, 1.), (-54, -52, 1.8, .9)), eye=0., pony=-2, droop=1.1), dict(wig=(-10, 4, -.62), pony=0, sheets=((-88, -2, 3.1, 1.), (-60, -20, 2.5, .9))))
def death(i):
    f = figure(**{**DT[min(i, len(DT) - 1)], 't': i / 17})
    if i in (4, 5): sparks(f, [(CX + 40 + 6 * math.cos(j), GROUND - 134 + 4 * j - 6 * (i - 4), 1.) for j in range(3)], SOUND)
    if i == 8: dust(f, CX - 48, GROUND - 44, 6, 14, .8, 3)
    f.gone = {11: .10, 12: .27, 13: .47, 14: .68, 15: .90, 16: 9}.get(i, 0); return f
CLIPS = dict(idle=(idle, 24), attack=(attack, 10), cast=(cast, 12), hurt=(hurt, 7), death=(death, 17), heavy=(heavy, 14)); STRIKES = dict(attack=[5], heavy=[8]); VOICE, LIGHT, BITS, HEAVY_VOICE = 'chronomancer', SOUND, TIN, 'highpriest_offering'
