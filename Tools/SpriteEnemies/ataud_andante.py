"""Ataúd con Prisa: whoever was inside kicked a hole in the lid and left. It has been running after somebody (anybody) ever since."""
import kit; CANVAS = (284, 158, 168, 138); kit.canvas(*CANVAS)
from kit import *
WINE = ramp('1a0612', '45101f', '7a1d2c', 'ae3a34', 'd96e4a', 'f8b487'); SATIN = ramp('4a3a52', '94808c', 'd2beb0', 'f4e8d2', 'fffdf2'); GOLD = ramp('3a1a10', '8a5a1c', 'd09a34', 'f8dc7c'); PINE = ramp('5a3022', 'b4783e', 'ecc278', 'fff2c4'); TROU = ramp('0f0f1e', '292b42', '4a4f70', '7d84a4', 'b8bed0'); SHOE = ramp('08070f', '1c1a2c', '3e3c58', 'a09cc0'); TONGUE = ramp('4a0a2c', 'a4264e', 'ec6480', 'ffb0b0'); VOID = ramp('08050e', '170b1c'); RIBBON = ramp('201040', '56309a', '9466dc', 'd4b6ff'); LEAF = ramp('0f2a20', '2c6238', '6aa648'); LILY = ramp('94808c', 'f4e8d2', 'fffdf2'); LAMP = ramp('4a2c06', 'd09a14', 'ffe650', 'fffde0')
PALETTE = WINE + SATIN + GOLD + PINE + TROU + SHOE + TONGUE + VOID + RIBBON + LEAF + LILY
#  o: the middle of its foot end; r: its lean; cv: how much its boards bend; lid: how far the lid is open (radians); jaw: the hole in it; tg: tongue; f1, f2: near and far shoe (x, y, pitch); rb: the ribbon of the wreath (three points from the knot); hd: how the handles hang; bolt: the latch, from inside
BASE = dict(o=(2., -27.), r=-.13, cv=-3., sq=1., wide=1., lid=.0, jaw=.55, tg=.55, eyes=.95, brow=.3, look=0., f1=(-9., 0., 0.), f2=(15., -9., .7), rb=((9., 4.), (18., 1.), (28., 6.)), hd=.2, bolt=0., wr=0., legs=1)
def figure(**kw):
    p = dict(BASE); p.update(kw); f = Fig(); ox, oy = CX + p['o'][0], GROUND + p['o'][1]; c, s = math.cos(p['r']), math.sin(p['r']); sq, wd, cv = p['sq'], p['wide'], p['cv']
    def T(q): v = q[1] * sq; h = -v / 72; u = q[0] * wd + cv * h * abs(h); return (ox + u * c - v * s, oy + u * s + v * c) + tuple(q[2:])
    P = lambda *L: [T(q) for q in L]; dx, dy = X - ox, Y - oy; VV = -dx * s + dy * c; hh = -VV / 72; UU = (dx * c + dy * s - cv * hh * np.abs(hh)) / wd; VV = VV / sq
    # undertaker's legs: striped trousers, spats, and shoes polished for the occasion
    def leg(d, hx_, lo):
        if not p['legs']: return
        hp = T((hx_, -3)); an = (CX + d[0], min(GROUND, GROUND + d[1]) - 6.4); a, b = an[0] - hp[0], an[1] - hp[1]; L = max(1., math.hypot(a, b)); k = math.sqrt(max(4., 14.5 ** 2 - L * L / 4)); kn = ((hp[0] + an[0]) / 2 - b / L * k, (hp[1] + an[1]) / 2 + a / L * k); z = d[2]; cz, sz = math.cos(z), math.sin(z); F = lambda *W_: [(an[0] + i * cz - j * sz, an[1] + i * sz + j * cz) + tuple(e) for i, j, *e in W_]
        f.form(F((-3, -2), (4, -2), (5.4, 3), (5.4, 6.8, 1), (-11, 6.8, 1), (-13, 3.4), (-10, .8), (-6, .4)), SHOE, 4, .10 + lo); f.stroke(F((-11, 2.4), (-8.4, 1.8)), SHOE[3], .9); f.stroke(F((-11.4, 6.2), (4.8, 6.2)), SHOE[2], .5); f.form(F((-4, -3.4), (3.8, -3.4), (4.8, 3.4), (-1.6, 4.6), (-6, 2.4)), SATIN, 3, .16 + lo)
        for q in (-1.4, 1.4): e = F((-2.8, q))[0]; f.flat((np.abs(X - e[0]) < .6) & (np.abs(Y - e[1]) < .6), SHOE[1])
        mid = lambda u, v, t: (u[0] + (v[0] - u[0]) * t, u[1] + (v[1] - u[1]) * t); C = [hp, mid(hp, kn, .55), kn, mid(kn, an, .5), mid(kn, an, .86)]; m = f.limb(C, (5.4, 5., 4.2, 4., 4.6), TROU, lo + .1, n=44)[0]; q = [curve(C, t) for t in np.linspace(0, 1, 14)]
        for w in (-.62, -.02, .58):                                  # pinstripes, along the cloth
            S = [(q[n][0] - (q[min(13, n + 1)][1] - q[max(0, n - 1)][1]) / max(1, math.dist(q[min(13, n + 1)], q[max(0, n - 1)])) * 4.6 * w, q[n][1] + (q[min(13, n + 1)][0] - q[max(0, n - 1)][0]) / max(1, math.dist(q[min(13, n + 1)], q[max(0, n - 1)])) * 4.6 * w) for n in range(14)]; f.stroke(S, TROU[1 if lo > -.1 else 0], .5, m, 60)
    leg(p['f2'], 5, -.16)
    HEX = [(-9.5, 0), (-18.5, -52), (-11, -71), (12, -71), (19, -52), (10.5, 0)]
    # the ribbon of the wreath flies behind; the wreath itself hangs from the back corner
    kq = T((17 + 6, -58)); RB = [kq] + [(kq[0] + a, kq[1] + b) for a, b in p['rb']]
    for n, (g, lo) in enumerate(((6., -.12), (0., .08))):
        q = [(x + .4 * k, y + g * k / 3) for k, (x, y) in enumerate(RB)]; f.limb(q, (1.6, 2.7, 3., 2.6), RIBBON, lo, lambda a, d: .22 * np.sin(a * 11 + n), n=40); e, e0 = q[-1], curve(q, .9); a = math.atan2(e[1] - e0[1], e[0] - e0[0]); f.form([(e[0] - 1.5 * math.cos(a) + 2.6 * math.sin(a), e[1] - 1.5 * math.sin(a) - 2.6 * math.cos(a)), (e[0] + 5 * math.cos(a) + 3.4 * math.sin(a), e[1] + 5 * math.sin(a) - 3.4 * math.cos(a), 1), (e[0] + 1.6 * math.cos(a), e[1] + 1.6 * math.sin(a), 1), (e[0] + 5 * math.cos(a) - 3.4 * math.sin(a), e[1] + 5 * math.sin(a) + 3.4 * math.cos(a), 1), (e[0] - 1.5 * math.cos(a) - 2.6 * math.sin(a), e[1] - 1.5 * math.sin(a) + 2.6 * math.cos(a))], RIBBON, 2, lo + .04)
    # the box: its flank, plank by plank
    side = np.zeros((H, W), bool); DP = (10., -2.4)
    for k in range(1, 12): side |= poly(P(*[(x + DP[0] * k / 11, y + DP[1] * k / 11) for x, y in HEX]))
    f.part(side, WINE, .30 + .16 * (np.abs(VV + 53) < 1.2) - .1 * (VV > -50) * (UU > 0) + .16 * (noise(UU * .9, VV * .10, 5) - .5), .4)
    f.stroke(P((12 + 5, -72.4), (19 + 5, -53.2), (10.5 + 5, -1.2)), WINE[1], .7); f.stroke(P((12 + 9, -72.6), (19 + 9, -54), (10.5 + 9, -2.4)), WINE[3], .6)
    for v, w in ((-43, 17.6), (-19, 14.2)):                             # its handles: nobody has ever carried it by them
        a = T((w + 5.4, v)); f.orb(a[0], a[1], 1.7, 1.7, GOLD, .1); b = T((w + 4, v + 8)); f.orb(b[0], b[1], 1.7, 1.7, GOLD, .1); h = p['hd'] * 6; m = T((w + 9 + abs(h) * .6, v + 6 + h * .4)); f.limb([a, (m[0] + 1, m[1] - 3), (m[0], m[1] + 2), b], (1.1, 1.4, 1.4, 1.1), GOLD, .12, n=26)
    leg(p['f1'], -3, .05)
    # what there is inside: satin, and the place of somebody
    a = p['lid']; ca, sa = math.cos(a), math.sin(a); er, oe = p['eyes'], (-7.4, 6.2)
    front = f.slab(P(*HEX), WINE, .52, .2)
    if sa > .04 or ca < .99:
        inn = poly(P((-7, -3), (-15.6, -52), (-9.4, -68), (10.4, -68), (16, -52), (8, -3))); qv = np.abs(np.sin((UU + VV * .55) * .42)) * np.abs(np.sin((UU - VV * .55) * .42)); f.part(inn, SATIN, .34 + .62 * qv - .16 * (UU > 8) + .05 * (UU < -8), .5, line=WINE[0]); g = (qv < .012) & inn; f.flat(g & (BAYER < .5), SATIN[0])
        body = ring(P((-5, -9), (-6, -28), (-11.4, -36), (-10.6, -45), (-5.4, -48), (-8.6, -56), (-6, -64), (0, -66), (6.6, -64), (9, -56), (5.4, -48), (11, -45), (12, -36), (6.4, -28), (5.4, -9))); f.flat(grow(body) & inn, SATIN[0]); f.flat(body & inn, VOID[0]); f.flat(body & inn & (np.hypot((UU - 1) / 7, (VV + 26) / 17) < 1), VOID[1])
        for x, w, sl in ((-4.4, 3.1, .5), (3.8, 3.4, -.45)): q = T((x, -56.5)); f.eye(q[0], q[1], w, 3.1, LAMP, er, sl + p['r'], VOID[0], look=(-1, .3))
        t = p['tg'] * min(1, max(0, (a - .5) / .8)); a < .7 or f.form(P((-4, -40), (-6 - 4 * t, -34), (-9 - 10 * t, -25 + 3 * t), (-7 - 10 * t, -19 + 5 * t), (-1 - 7 * t, -20 + 4 * t), (5 - 2 * t, -28), (5, -40)), TONGUE, 4, .10); a < .7 or f.stroke(P((0, -38), (-3 - 4 * t, -29), (-5 - 8 * t, -22 + 4 * t)), TONGUE[0], .7)
        for k in range(8):                                           # nails, along both sides of the opening
            v = -7 - k * 7.4; xl = np.interp(-v, (3, 52, 68), (-7.6, -16.4, -9.8)); xr = np.interp(-v, (3, 52, 68), (8.6, 16.8, 10.8)); f.slab(P((xl, v - 2.2), (xl, v + 1.4), (xl + 6.4, v + .4)), GOLD, .95); f.slab(P((xr, v - 2.2), (xr, v + 1.4), (xr - 5.6, v + .4)), GOLD, .7)
    # a small wreath, that somebody hung there in time
    def wreath():
        wq = T((21, -61)); r0 = p['wr']
        for k in range(9): a = k * tau / 9 + r0; f.orb(wq[0] + 5.6 * math.cos(a), wq[1] + 5.8 * math.sin(a), 2.7, 2.2, LEAF, .16 - .12 * (k % 2), a + 1.2, line=LEAF[0])
        for a in (3.6 + r0, 5.2 + r0, 1.9 + r0): q = (wq[0] + 5.6 * math.cos(a), wq[1] + 5.8 * math.sin(a)); f.orb(q[0], q[1], 2.1, 2., LILY, .3, line=LEAF[0]); f.flat(np.hypot(X - q[0], Y - q[1]) < .7, GOLD[2])
    if ca < .2: wreath()
    # the lid, hinged on the far side
    uh = 13.; Lq = lambda q: (uh + (q[0] - uh) * ca - 0 * sa, q[1] - (q[0] - uh) * sa * .16 * (1 if q[1] > -36 else -.5) * 1.) + tuple(q[2:]); LL = lambda *L: [T(Lq(q)) for q in L]; seen = abs(ca) > .10; LU = uh + (UU - uh) / (ca if abs(ca) > .1 else .1); th = 3.2 * (1 if ca > 0 else -1)
    edge = np.zeros((H, W), bool)
    for k in range(6): edge |= poly([(x + 3.4 * sa * k / 5 * c + 1.6 * k / 5 * ca * c, y + 3.4 * sa * k / 5 * s - .5 * k / 5) for x, y in LL(*HEX)])
    f.part(edge, WINE, .28)
    if ca > .10:
        m = f.part(poly(LL(*HEX)), WINE, .56 + .13 * np.exp(-((LU + VV * .22 + 5) / 2.6) ** 2) * 1.6 + .20 * (noise(LU * .8, VV * .09, 6) - .5) - .012 * LU - .05 * np.sin(np.clip((VV + 72) / 72, 0, 1) * 3), .45); m = poly(LL(*HEX))
        IN = [(-6.6, -3.4), (-15, -51.6), (-9, -67.4), (10, -67.4), (15.6, -51.6), (7.8, -3.4)]; f.stroke(LL(*HEX, HEX[0]) if 0 else LL(*IN[:2]), WINE[1], .8); [f.stroke(LL(IN[k], IN[(k + 1) % 6]), GOLD[1 if k in (3, 4, 5) else 2], .85, n=60) for k in range(6)]; [f.stroke(LL((HEX[k][0] * .96, HEX[k][1]), (HEX[k + 1][0] * .96, HEX[k + 1][1] + .8)), WINE[5], .55, m, 60) for k in (0, 1, 2)]
        for x, y in ((-12.4, -46), (-9.4, -28), (-6.6, -8), (13, -46), (10.6, -28), (7.6, -8)) if 0 else (): pass
        # the hole: splinters for teeth, and the lining hanging out like a tongue
        j = p['jaw']; up = [(-10.4, -39), (-8, -42.4), (-3, -41), (1, -43.4), (6, -41.6), (10.6, -40)]; dn = [(9, -33 + 4 * j), (6, -29 + 8 * j), (1, -31 + 9 * j), (-4, -28.6 + 8 * j), (-8, -32 + 6 * j)]; hole = poly(LL(*up, *dn)); f.flat(grow(grow(hole)) & m, PINE[1]); f.flat(grow(hole) & m, PINE[0]); f.flat(hole, VOID[0]); t = p['tg']
        for x, w, h in ((-7.6, 3., 5.2), (-3.4, 3.6, 7), (1.6, 3.4, 5.2), (6.4, 3.6, 7.4)): y = np.interp(x, [q[0] for q in up], [q[1] for q in up]) - 1; f.slab(LL((x - w * .6, y), (x + w * .6, y), (x + .3, y + h * (.62 + .5 * j))), PINE, .92 - .012 * x)
        if t > .05: f.form(LL((-5, -31 + 7 * j), (-6.4, -27 + 8 * j), (-8 - 3 * t, -24 + 8 * j + 8 * t), (-5 - 3 * t, -21 + 8 * j + 11 * t), (-1.4 - 2 * t, -23 + 8 * j + 9 * t), (1.6, -28 + 9 * j), (2, -31 + 8 * j)), TONGUE, 3, .16); f.stroke(LL((-2, -30 + 8 * j), (-3.6 - t, -26 + 8 * j + 4 * t), (-4.8 - 2 * t, -23.4 + 8 * j + 8 * t)), TONGUE[0], .6)
        for x, w, h in ((-8.2, 3., 4.6), (4.4, 3.2, 6.4), (8.4, 2.8, 4.6)): y = np.interp(x, [q[0] for q in dn[::-1]], [q[1] for q in dn[::-1]]) + 1; f.slab(LL((x - w * .6, y), (x + w * .6, y), (x - .2, y - h * (.62 + .4 * j))), PINE, .80 - .012 * x)
        # two holes for the eyes, with the moulding frowning over them
        b = p['brow'] * 2.2
        for x, w, sl, n in ((oe[0], 4.9, .45, 1), (oe[1], 5.3, -.42, -1)): q = LL((x, -51))[0]; f.flat((np.hypot((X - q[0]) / (w * max(.3, ca) + 1.3), (Y - q[1] - .3) / 5.4) < 1) & m, WINE[0]); f.eye(q[0], q[1], w * max(.3, ca), 4.5, LAMP, er, sl * (1 + .5 * p['brow']) + p['r'] * .8, VOID[0], look=(-1.6 + p['look'], .3)); e = LL((x - 1.9 + p['look'], -50.4))[0]; f.flat((np.hypot(X - e[0], (Y - e[1])) < 1.25) & (er > .4), VOID[0]); f.form(LL((x - 6.6 * n, -58.6), (x + 1 * n, -58.4 + b * .5), (x + 6.4 * n, -53.4 + b), (x + 5.6 * n, -51.4 + b), (x, -55 + b * .4), (x - 6.4 * n, -55.4)), GOLD, 2, .16)
        f.stroke(LL((.6, -66), (.6, -59.4)), GOLD[3], 1.); f.stroke(LL((-2, -64), (3.2, -64)), GOLD[3], 1.)
        f.slab(LL((-5.4, -13.6), (-4.6, -6.8), (5.4, -6.8), (6.4, -13.6)), GOLD, .72, .3); f.stroke(LL((-3.2, -11.4), (.4, -11.4)), GOLD[0], .55); f.stroke(LL((1.8, -11.4), (4, -11.4)), GOLD[0], .55); f.stroke(LL((-3, -9), (1.6, -9)), GOLD[0], .55); f.stroke(LL((-4, -8), (4, -12.6)), WINE[1], .7)          # the plate with the name, crossed out
        if p['bolt'] > .05: z = p['bolt']; f.slab(LL((-17 - 0 * z, -26), (-17, -20), (-17 + 34 * z, -20), (-17 + 34 * z, -26)), TROU, .75, .1, .4); [f.slab(LL((x, -28), (x, -18), (x + 4, -18), (x + 4, -28)), GOLD, .66, .3) for x in (-13.6, 9)]; e = LL((-17 + 34 * z, -23))[0]; f.orb(e[0], e[1], 2.6, 2.6, GOLD, .15)
    elif ca < -.10:
        m = poly(LL(*HEX)); f.part(m, WINE, .40 + .1 * (noise(LU * .8, VV * .09, 6) - .5), .4); m2 = poly(LL((-7, -3), (-15.6, -52), (-9.4, -68), (10.4, -68), (16, -52), (8, -3))); qv = np.abs(np.sin((LU + VV * .55) * .42)) * np.abs(np.sin((LU - VV * .55) * .42)); f.part(m2, SATIN, .30 + .6 * qv, .5, line=WINE[0]); f.flat(m2 & (qv < .012) & (BAYER < .5), SATIN[0])
        hole = poly(LL((-10.4, -39), (-8, -42.4), (-3, -41), (1, -43.4), (6, -41.6), (10.6, -40), (9, -31), (6, -25), (1, -27), (-4, -24), (-8, -29))); f.flat(grow(hole) & m2, SATIN[1]); f.flat(hole, VOID[0]); [f.flat((np.hypot((X - q[0]) / (4 * abs(ca) + .6), (Y - q[1]) / 3.6) < 1) & m2, VOID[0]) for q in LL((oe[0], -51), (oe[1], -51))]
        for x, y in ((-9, -39), (-3, -40), (3, -41)): f.slab(LL((x - 2, y - 1), (x + 2, y - 1), (x, y + 5)), PINE, .8)
    if ca >= .2: wreath()
    f.p = p; return f
def run(q):                                                         # one foot of somebody who jogs on the spot because he cannot wait
    q %= 1.; K = ((0, -11, 0, -.05), (.22, -4, 0, 0.), (.42, 5, 0, .25), (.55, 12, -7, .8), (.70, 10, -13, .75), (.86, -5, -11, .1), (1, -11, 0, -.05)); return tuple(float(np.interp(q, [k[0] for k in K], [k[j] for k in K])) for j in (1, 2, 3))
def idle(i):
    t, b, l, l2, l3 = sway(i); g = 3 * t; up = abs(math.sin(tau * g + .5)); late = abs(math.sin(tau * g - .3)); a, b_ = run(g + .12), run(g + .62)
    return figure(o=(1 + .8 * math.sin(tau * g), -26 - 2.6 * up), r=-.13 - .02 * math.sin(tau * g * 2), cv=-3 - 1.2 * late, sq=.985 + .025 * up, f1=a, f2=(b_[0] + 5, b_[1], b_[2]), lid=.20 * max(0, math.sin(tau * g * 2 + 2.4)), jaw=.45 + .25 * late, tg=.55 + .3 * late, rb=((9 + late, 4 - 3 * up), (18, 1 + 3 * math.sin(tau * g * 2)), (28 + late, 5 - 4 * math.sin(tau * g * 2 - .8))), hd=.25 + .5 * math.sin(tau * g * 2 - .6), look=2. if 10 < i < 17 else 0, eyes={18: .45, 19: .1, 20: .5}.get(i, .95), wr=.06 * math.sin(tau * g * 2))
ZERO = idle(0).p
AT = steps(ZERO, None, dict(o=(5, -23), r=.02, cv=2, sq=.95, wide=1.03, f1=(-6, 0, 0.), f2=(17, 0, 0.), jaw=.2, tg=.1, lid=.1, brow=.8, rb=((8, 7), (15, 12), (23, 13)), hd=.1), dict(o=(12, -20), r=.20, cv=5, sq=.92, wide=1.05, f1=(-3, 0, 0.), f2=(22, 0, 0.), lid=.75, tg=.2, brow=1., rb=((8, 9), (13, 17), (19, 22)), hd=-.5), dict(o=(15, -23), r=.30, cv=6, sq=.98, wide=1., f1=(-8, -17, -.3), f2=(22, 0, .1), lid=2.25, tg=.7, eyes=1.1, rb=((6, 10), (9, 19), (13, 27)), hd=-1.),
    dict(o=(-22, -37), r=-.42, cv=-8, sq=1.06, wide=.97, f1=(-46, -20, -.35), f2=(10, -13, 1.1), lid=2.5, tg=1.4, eyes=1.2, rb=((12, 0), (25, -3), (38, 1)), hd=1.2), dict(o=(-44, -24), r=-.44, cv=-9, sq=.94, wide=1.08, f1=(-64, 0, 0.), f2=(-16, -1, .5), lid=.0, jaw=-.25, tg=0., eyes=.7, rb=((11, -4), (24, -10), (37, -8)), hd=1.), dict(o=(-43, -24), r=-.38, cv=-6, sq=.97, wide=1.04, lid=.32, jaw=.1, eyes=.95, rb=((10, 3), (20, 0), (31, -7)), hd=-.4), dict(o=(-30, -27), r=-.10, cv=1, sq=1.02, wide=1., f1=(-52, 0, 0.), f2=(-16, -12, .7), lid=0., jaw=.4, tg=.3, brow=.5, rb=((7, 7), (14, 13), (22, 16)), hd=.3), dict(o=(-14, -28), r=.0, cv=2, f1=(-26, -12, .1), f2=(-3, 0, .1), lid=.15, rb=((8, 6), (16, 8), (25, 13)), hd=.5), dict(o=(-3, -26), r=-.08, cv=-1, sq=.99, f1=(-13, 0, 0.), f2=(14, -9, .7), lid=0., jaw=.5, tg=.5, brow=.35, eyes=.95, rb=((9, 4), (18, 4), (28, 8)), hd=.2))
def attack(i):
    f = idle(0) if i == 0 else figure(**AT[i])
    if i == 4: dust(f, CX + 8, GROUND - 1, 6, 18, .8, 3)
    if i == 5:                                                     # the lid, shut on whoever was there
        f.glow(blast(CX - 88, GROUND - 60, 17, 1., 5) * ~f.solid, FIRE); [f.glow(tube([(CX - 88 + 19 * math.cos(a), GROUND - 60 + 18 * math.sin(a)), (CX - 88 + 28 * math.cos(a), GROUND - 60 + 26 * math.sin(a))], (1.3, .3), 14)[0] * .9 * ~f.solid, LAMP) for a in (1.7, 2.3, 2.9, 3.5, 4.1, 4.7)]; dust(f, CX - 52, GROUND - 1, 7, 26, .9, 4)
    if i == 6: f.glow(blast(CX - 90, GROUND - 60, 18, .42, 6) * ~f.solid, FIRE); dust(f, CX - 52, GROUND - 2, 7, 32, .6, 4)
    return f
CT = steps(ZERO, None, dict(o=(3, -21), r=-.03, cv=0, sq=.95, wide=1.04, f1=(-8, 0, 0.), f2=(15, 0, 0.), lid=.1, eyes=1.1, brow=-.2, tg=.3), dict(o=(3, -36), r=.02, sq=1.05, wide=.97, f1=(-6, -10, .3), f2=(12, -9, .4), lid=.5, jaw=.7, tg=.6, rb=((7, 10), (12, 20), (18, 29)), hd=-1.), dict(o=(3, -17), r=0., cv=0, legs=0, lid=.2, jaw=.1, tg=0., rb=((7, -6), (15, -10), (23, -8)), hd=1.), dict(o=(3, -.4), sq=.92, wide=1.08, lid=0., jaw=-.25, eyes=.12, brow=1., rb=((9, 8), (17, 8), (25, 13)), hd=-.8), dict(sq=1.02, wide=.99, bolt=.5, rb=((7, 10), (12, 18), (18, 24)), hd=.6), dict(sq=.99, wide=1.01, bolt=1., hd=0.), dict(eyes=.35, look=0., sq=1.), dict(eyes=.55, look=2.4), dict(eyes=.7, look=-.6, bolt=.6), dict(o=(3, -29), r=-.05, legs=1, sq=1.05, wide=.97, bolt=0., eyes=.95, look=0., brow=.4, jaw=.4, tg=.4, f1=(-9, -4, .1), f2=(13, -6, .4), rb=((7, 8), (13, 13), (21, 18))), None)
def cast(i):
    if i in (0, 11): return idle(0)
    f = figure(**CT[i])
    if i == 4: dust(f, CX + 6, GROUND - 1, 9, 32, 1.1, 5)
    if i == 5: dust(f, CX + 6, GROUND - 2, 9, 38, .7, 5)
    if 5 <= i <= 8:                                                # bolted: its edges shine
        k = i - 5; q = grow(grow(grow(f.solid))) & ~grow(f.solid) & (np.abs((GROUND - Y) - (18 + 26 * k)) < 15 + 4 * k) & (np.abs(X - CX - 3) < 34); f.glow(q * (.75 - .1 * k), LAMP); sparks(f, [(CX + 5 + 38 * math.cos(n * 2.1 + i * .5), GROUND - 14 - ((n * 17 + i * 6) % 66), 1.1 if n % 2 else .8) for n in range(8)], LAMP)
    return f
HT = steps(ZERO, dict(o=(9, -28), r=.24, cv=7, sq=.97, f1=(-13, -15, -.5), f2=(18, 0, .05), lid=.6, jaw=1., tg=1., eyes=.15, brow=-.7, rb=((2, 8), (-2, 16), (-1, 26)), hd=-1.), dict(o=(15, -30), r=.36, cv=9, f1=(-12, -22, -.7), f2=(22, 0, .1), lid=1.0, eyes=.1, rb=((1, 9), (-4, 17), (-5, 27)), hd=-1.2), dict(o=(14, -25), r=.14, cv=2, sq=.95, wide=1.03, f1=(-2, 0, 0.), f2=(25, 0, .1), lid=.4, jaw=.6, tg=.6, eyes=.5, rb=((8, 5), (16, 9), (22, 17)), hd=.8), dict(o=(10, -23), r=-.08, cv=-2, sq=.97, f1=(-3, 0, 0.), f2=(22, 0, .1), lid=.0, jaw=.2, eyes=.8, brow=1., tg=.2, hd=-.3), dict(o=(6, -27), r=-.12, cv=-3, sq=1., wide=1., f1=(-6, 0, 0.), f2=(19, -8, .6), lid=.12, brow=.8, jaw=.4, rb=((9, 3), (18, 3), (28, 7)), hd=.4), dict(o=(3, -27), f1=(-8, 0, 0.), f2=(17, -10, .7), lid=0., brow=.5, eyes=.95), None)
def hurt(i): return idle(0) if i == 6 else figure(**HT[i])
DT = steps(ZERO, dict(HT[0]), dict(HT[1]), dict(o=(12, -25), r=-.10, cv=-3, sq=.97, f1=(-2, 0, 0.), f2=(24, 0, .1), lid=.5, jaw=.9, tg=1., eyes=1.1, brow=-.8, rb=((8, 6), (14, 13), (20, 19)), hd=.8), dict(o=(16, -27), r=.12, cv=4, f1=(6, 0, 0.), f2=(17, -11, -.3), lid=.3, eyes=.9, rb=((6, 9), (9, 18), (12, 27))), dict(o=(12, -25), r=.42, cv=7, f1=(-4, -9, -.4), f2=(10, 0, -.1), lid=.9, eyes=.9, jaw=1., rb=((-2, 8), (-7, 15), (-9, 24)), hd=-1.), dict(o=(0, -24), r=1.02, cv=5, wide=.84, f1=(-24, -24, -.9), f2=(-10, -9, -.6), lid=.7, eyes=.8, rb=((-6, -2), (-13, -2), (-20, 3))), dict(o=(-12, -15), r=1.53, cv=0, sq=.97, wide=.64, f1=(-32, -30, -1.3), f2=(-22, -33, -1.1), lid=.35, jaw=.6, tg=.7, eyes=.6, rb=((-7, -7), (-12, -13), (-20, -14)), hd=-.3), dict(o=(-12, -14), sq=1., f1=(-24, -38, -1.5), f2=(-31, -24, -1.2), lid=.1, tg=.3, eyes=.45, rb=((-3, 4), (-5, 11), (-9, 17))), dict(f1=(-37, -17, -1.1), f2=(-28, -30, -1.3), lid=0., jaw=.3, tg=.0, eyes=.3), dict(f1=(-42, -3, -1.1), f2=(-38, -7, -1.2), eyes=.14, jaw=.1), dict(f1=(-43, -1, -1.4), f2=(-41, 0, -1.3), eyes=.05))
def death(i):
    f = figure(**DT[min(i, len(DT) - 1)])
    if i in (6, 7): dust(f, CX + 22, GROUND - 1, 11, 46, 1.2 if i == 6 else .7, 6)
    f.gone = {11: .10, 12: .27, 13: .47, 14: .68, 15: .90, 16: 9}.get(i, 0); return f
CLIPS = dict(idle=(idle, 24), attack=(attack, 10), cast=(cast, 12), hurt=(hurt, 7), death=(death, 17)); STRIKES = dict(attack=[5]); VOICE, LIGHT, BITS = 'mimic', LAMP, WINE
