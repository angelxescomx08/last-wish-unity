"""El Rey del Revés: his floor is our ceiling, his lamp grows from our floor, and his crown points where it should."""
import kit; CANVAS = (400, 226, 238, 204); kit.canvas(*CANVAS)
from kit import *
ROBE = ramp('06222e', '0c4450', '157a7c', '3cb4a4', '9ae8c4'); BEARD = ramp('4a1414', '94301a', 'd8601e', 'f79a38', 'ffd884'); SKIN = ramp('3a1c38', '80435a', 'c47c78', 'eeb294', 'ffe2c0'); GOLD = ramp('34180e', '7c481a', 'c88a2c', 'f4c848', 'fff4ac'); TILE = ramp('0d0b18', '2b293c', '807c92', 'cdc8cc', 'f8f3ea'); ROCK = ramp('1a1626', '3a3248', '625468', '93808a', 'c6b2a8'); RED = ramp('3c0a1e', '7e1630', 'c23440', 'f0705c'); TIME = ramp('4c1268', 'aa2e9e', 'ff70b4', 'ffc4d8', 'ffffff')
PALETTE = ROBE + BEARD + SKIN + GOLD + TILE + ROCK + RED
#  flip: 1 as he likes it, -1 everything the right way up; sw: the whole room swings from its ceiling (which is its floor); k: the king alone (x, y, turn) when he moves in his seat; slab: the floor and the throne alone
#  staff: the hand, where the hourglass points, how far it is; far: the other hand; kn, an: knees and ankles (near, far); beard: which way it falls (its bend, its length, 1 up like him / -1 like everybody); crown: x, y, turn
BASE = dict(x=0., y=5., flip=1., sw=0., k=(0., 0., 0.), slab=(0., 0.), head=(-6., -39., 0.), staff=((-47., -62.), 1.86, 46.), el=(-22., -74.), far=(-45., -88.), fel=(-20., -84.), point=1, kn=((-25., -93.), (-14., -92.)), an=((-24., -119.), (-9., -119.)), beard=(0., 0., 1.), crown=(0., 0., 0.), on='head', eyes=1., look=(-2., .4), brow=0., grin=.35, lamp=(1., 1., 0.), t=0., sand=0., king=1, bits=(), throne=1)
YC = -77.
def place(p):
    cs, sn = math.cos(p['sw']), math.sin(p['sw']); kx, ky, kr = p['k']; kin = about((8, -70), kr, (kx, ky))
    def world(q): x, y = q[0], YC + (q[1] - YC) * p['flip']; return (CX + p['x'] + 4 + (x - 4) * cs - (y + 150) * sn, min(GROUND + .6, GROUND - p['y'] - 150 + (x - 4) * sn + (y + 150) * cs)) + tuple(q[2:])
    return world, lambda *L: [world(kin(q)) for q in L]
def rod(p): (hx, hy), an, L = p['staff']; c, s = math.cos(an), math.sin(an); return (lambda u, v=0: (hx - 5 + c * u - s * v, hy + s * u + c * v)), L
def figure(**kw):
    p = dict(BASE); p.update(kw); f = Fig(); fl, sw = p['flip'], p['sw']; t = p['t']; cs, sn = math.cos(sw), math.sin(sw); fs = max(.12, abs(fl)); up = 1 if fl > 0 else -1
    world, P = place(p); S = lambda *L: [world((q[0] + p['slab'][0], q[1] + p['slab'][1]) + tuple(q[2:])) for q in L]
    gx, gy = X - (CX + p['x'] + 4), Y - (GROUND - p['y'] - 150); LX_, LY_ = 4 + gx * cs + gy * sn, -150 - gx * sn + gy * cs; fv = fl if abs(fl) > .12 else .12 * up; SU, SV = LX_ - p['slab'][0], YC + (LY_ - YC) / fv - p['slab'][1]          # the paper seen from his side
    # ---- his lamp hangs from our floor
    lh, lk, la = p['lamp']
    if lh > .02:
        bx = CX + 91; M = lambda x, y, r=la: (bx + x * math.cos(r) - y * math.sin(r), GROUND + y * math.cos(r) + x * math.sin(r)); f.form([(bx - 10, GROUND + .4), (bx - 7, GROUND - 3), (bx, GROUND - 4.6), (bx + 7, GROUND - 3), (bx + 10, GROUND + .4)], GOLD, 3, -.04)
        for k in range(6): z = M(.8 * math.sin(tau * (t - k * .12)) * k / 6, -6 - k * 4.6, la * (.4 + .1 * k)); f.orb(z[0], z[1], (1.3, 2.7)[k % 2], 2.9, GOLD, .06 - .1 * (k % 2), line=GOLD[0]); f.flat((np.abs(X - z[0]) < 1.2) & (np.abs(Y - z[1]) < 1.1) if k % 2 else np.zeros((H, W), bool), GOLD[0])
        def cup(x, y0, w):
            f.form([M(x - w, y0 - 1), M(x + w, y0 - 1), M(x + w * .7, y0 + 2.4), M(x - w * .7, y0 + 2.4)], GOLD, 2, .1); f.form([M(x - w * .5, y0 + 2), M(x + w * .5, y0 + 2), M(x + w * .45, y0 + 9), M(x - w * .5, y0 + 8.4)], TILE, 2, .2)
            if lk > .05: z = M(x, y0 + 10); L = (10 + 1.8 * math.sin(tau * (t * 3 + x * .07))) * lk * w / 4.6; v = (Y - z[1]) / L; q = w * .72 * np.where(v < .3, .6 + 1.4 * np.clip(v, 0, 1), np.clip(1.02 - (v - .3) / .7, 0, 1)); d = np.abs(X - z[0] - .9 * math.sin(tau * (t * 2 + x * .06)) * np.clip(v, 0, 1)) / np.maximum(q, .3); f.glow(np.where((v > -.1) & (v < 1) & (d < 1), 1.05 - .5 * d * d - .45 * np.clip(v, 0, 1), 0), TIME)
        for sd in (1, -1): f.limb([M(0, -44), M(sd * 5, -50), M(sd * 9.6, -47), M(sd * 10, -40)], (1.8, 1.6, 1.4, 1.8), GOLD, -.18, n=20); cup(sd * 10, -40, 3.4)
        for sd in (1, -1): f.limb([M(0, -38), M(sd * 9, -48), M(sd * 19, -45), M(sd * 20, -36)], (2.6, 2.2, 1.8, 2.4), GOLD, .06 - .08 * (sd > 0), n=26); cup(sd * 20, -36, 4.6)
        f.form([M(-5, -32), M(5, -32), M(7.6, -38), M(4, -45), M(2.4, -52), M(0, -58) + (1,), M(-2.4, -52), M(-4, -45), M(-7.6, -38)], GOLD, 5, .05); z = M(0, -39); f.orb(z[0], z[1], 3., 3., RED, .15)
    # ---- a piece of his kingdom: rubble, slab, tiles and the carpet
    def slab():
        f.form(S((-79, -134), (-72, -141, 1), (-62, -140), (-52, -145, 1), (-40, -142), (-28, -147, 1), (-14, -143), (0, -149, 1), (14, -144), (26, -147, 1), (38, -142), (52, -146, 1), (62, -140), (74, -142, 1), (83, -134)), ROCK, 8, -.06, .24, 5)
        for a, b, c in (((-52, -144), (-50, -140), (-54, -136)), ((0, -147), (3, -143), (-1, -138)), ((26, -146), (24, -142), (29, -138)), ((-28, -146), (-30, -141), (-26, -137))): f.stroke(S(a, b, c), ROCK[0], .8)
        for a, b in (((-62, -139), (-66, -146)), ((38, -142), (43, -149)), ((62, -140), (64, -147))): f.limb(S(a, ((a[0] + b[0]) / 2 + 2, (a[1] + b[1]) / 2), b), (1.4, 1., .5), BEARD[:3] + BEARD[2:3], -.1, n=14)
        m = ring(S((-82, -130, 1), (-83, -137, 1), (-60, -138.6), (0, -138), (50, -138.8), (86, -137, 1), (85, -130, 1), (0, -129.6))); f.part(m, TILE, .52 - .2 * (np.abs(SU * .062 % 1 - .5) > .45) + .2 * ((SV > -132.6) if up > 0 else (SV < -136)) + .12 * (noise(SU * .2, SV * .3, 4) - .5))
        v = np.clip((-116 - SV) / 14.5, 0, 1); q = (SU - 2) / (66 + 18 * v); m = (v > 0) & (v < 1) & (np.abs(q) < 1 + .02 * np.sin(SV * 1.3)) & (SV > -131) & (SV < -116); ck = (np.floor((q + 1) * 5) + np.floor(np.clip(v, 0, .999) ** .8 * 3)) % 2; f.part(m, TILE, np.where(ck > 0, .80 - .12 * (1 - v), .24) + .06 * (noise(SU * .3, SV * .3, 3) - .5))
        cm = m & (np.abs(v - .52 - .03 * np.sin(SU * .2)) < .30) & (SU < 8); f.part(cm, RED, .62 - .2 * (np.abs(v - .52) > .22) + .1 * np.sin(SU * .4)); f.flat(cm & (np.abs(np.abs(v - .52) - .23) < .045), GOLD[3])
        w = 1.6 * math.sin(tau * t); f.form(S((-72, -120), (-81, -121), (-87, -127), (-88 - w * .4, -137), (-85 - w, -147), (-80 - w, -146), (-79, -138), (-78, -130), (-70, -127)), RED, 4, .06); f.stroke(S((-75, -122), (-83, -125), (-84.6, -137), (-82 - w, -145)), GOLD[3], .7)
        for k in range(3): f.stroke(S((-85.4 + 2.4 * k - w, -146), (-86 + 2.4 * k - w * 1.4, -150)), GOLD[2], .6)
    def throne():
        for x, lo in ((54, -.16), (24, -.2)): f.form(S((x - 4, -98), (x + 4, -98), (x + 2.6, -108), (x + 5, -118), (x + 7, -123), (x - 6, -123), (x - 3, -116), (x - 2.6, -108)), GOLD, 3, lo)
        f.form(S((20, -98), (18, -60), (17, -30), (22, -20), (30, -19), (34, -10), (40, -5), (46, -10), (51, -18), (60, -20), (64, -30), (63, -60), (62, -98)), GOLD, 7, -.04, .06, 2); bk = f.form(S((26, -94), (24, -60), (24, -34), (32, -26), (41, -20), (50, -25), (57, -34), (57, -62), (56, -94)), RED, 6, -.10)
        for i in range(3):
            for j in range(5): z = S((30 + i * 11 + (j % 2) * 5.5, -86 + j * 13))[0]; f.flat((np.hypot(X - z[0], Y - z[1]) < 1.3) & bk, GOLD[3]); f.flat((np.abs(np.abs(X - z[0]) - np.abs(Y - z[1])) < .5) & (np.abs(X - z[0]) < 5) & (np.abs(X - z[0]) > 1.4) & bk, RED[0])
        for x, y, r in ((40, -7, 4.4), (21, -20, 3.4), (61, -20, 3.4)): z = S((x, y))[0]; f.orb(z[0], z[1], r, r * fs, GOLD, .10)
        z = S((40.5, -13.5))[0]; f.orb(z[0], z[1], 3., 3. * fs, ROBE, .2)
        f.form(S((-12, -100), (-13, -94), (62, -92), (64, -101), (24, -104)), GOLD, 4, .0); f.form(S((-9, -98), (0, -88), (30, -86), (54, -90), (58, -96), (24, -99)), RED, 5, .02)
        for x, lo in ((-8, .02), (46, -.05)): f.form(S((x - 4.4, -100), (x + 4.4, -100), (x + 2.6, -109), (x + 4, -118), (x + 7, -125), (x - 8, -125), (x - 4, -117), (x - 2.8, -109)), GOLD, 3, lo)
    if p['throne'] == 1: slab(); throne()
    elif p['throne'] == 2: throne()
    if not p['king']:
        slab()
        for a in p['bits']: a(f)
        f.p = p; return f
    # ---- the king: far side first
    def leg(k, a, lo):
        h = (18 + 3 * k, -92); f.limb(P(h, ((h[0] + k_[0]) / 2, (h[1] + k_[1]) / 2 + 2.6), k_), (9.6, 9.2, 7.4), ROBE, lo - .03, n=26); f.limb(P(k_, ((k_[0] + a[0]) / 2 - 1.6, (k_[1] + a[1]) / 2), a), (6.6, 5.6, 3.9), TILE, lo + .10, lambda q, d: -.34 * ((q * 5.2) % 1 < .5), n=30)
        dx, dy = a[0] - k_[0], a[1] - k_[1]; L = math.hypot(dx, dy) or 1; dx, dy = dx / L, dy / L; F = lambda u, v: (a[0] + dx * u - dy * v * 1., a[1] + dy * u + dx * v)          # u along the shin, v towards the toes
        f.form(P(F(-2, 5), F(5, 7), F(8, 0), F(8, -12), F(6, -24), F(-1, -31), F(-9, -30), F(-10, -26), F(-4, -25), F(0, -19), F(-1, -10), F(-4, -5)), BEARD, 4, lo + .02); z = P(F(-10, -28))[0]; f.orb(z[0], z[1], 2.7, 2.7 * fs, GOLD, .12); f.limb(P(F(-3, 6), F(-4, 0), F(-4, -6)), (2.4, 2.8, 2.2), GOLD, .02 + lo, n=14)
    def fist(o, a, kind, lo):
        A = about((0, 0), a, o); Q = lambda *L: P(*[A(q) for q in L])
        if kind: f.form(Q((3, -5), (-5, -5.6), (-8, -1), (-6, 5), (3, 5)), SKIN, 4, lo); f.limb(Q((-5, -3), (-11, -4), (-17, -3.4)), (2.5, 2.3, 1.7), SKIN, lo + .1, n=14); [f.limb(Q((-5, 0 + k * 2.6), (-9, 1 + k * 2.6), (-6, 2.4 + k * 2.4)), (2., 2., 1.6), SKIN, lo + .02, n=12, line=SKIN[1]) for k in range(2)]; f.limb(Q((0, -5), (-5, -8.6), (-9, -8)), (2.2, 2., 1.5), SKIN, lo + .08, n=12)
        else:
            f.form(Q((4, -5.4), (-4, -6.4), (-7.6, 0), (-4, 6.4), (4, 5.4)), SKIN, 4, lo)
            for k in range(4): f.limb(Q((-1, -5 + k * 3.2), (-7.4, -5.2 + k * 3.3), (-7, -3.6 + k * 3)), (1.9, 2.2, 1.6), SKIN, lo + .05 * (k % 2) + .04, n=12, line=SKIN[1])
    def sleeve(sh, el, w, lo, bell):
        ux, uy = w[0] - el[0], w[1] - el[1]; L = math.hypot(ux, uy) or 1; ux, uy = ux / L, uy / L; nx, ny = uy, -ux; s2 = 1 if ny < 0 else -1; nx, ny = nx * s2, ny * s2; dx, dy = el[0] - sh[0], el[1] - sh[1]; D = math.hypot(dx, dy) or 1; mx, my = dy / D, -dx / D; s3 = 1 if my < 0 else -1; mx, my = mx * s3, my * s3; b = p['beard'][2]          # what hangs, hangs towards HIS floor
        pts = [(sh[0] - mx * 9, sh[1] - my * 9), (el[0] - (mx + nx) * 3.4, el[1] - (my + ny) * 3.4), (w[0] - nx * 4.4, w[1] - ny * 4.4), (w[0] + nx * 5, w[1] + ny * 5), (w[0] + bell[0] - ux * 2, w[1] + bell[1] * b), (w[0] + bell[0] - ux * 13, w[1] + bell[1] * b * .8), (el[0] + nx * 8, el[1] + ny * 8), (sh[0] + mx * 9, sh[1] + my * 9)]; f.form(P(*pts), ROBE, 7, lo); f.stroke(P(((sh[0] + el[0]) / 2, (sh[1] + el[1]) / 2 - 3), (el[0] + nx * 3, el[1] + ny * 3), (w[0] + bell[0] * .7 - ux * 8, w[1] + bell[1] * b * .6)), ROBE[1], .9); f.stroke(P((sh[0], sh[1] + 5), (el[0] - nx, el[1] - ny), (w[0] - ux * 5 - nx, w[1] - uy * 5 - ny)), ROBE[4], .6)
        e = [(w[0] - nx * 5, w[1] - ny * 5), (w[0] + ux * 2, w[1] + uy * 2), (w[0] + nx * 5.4, w[1] + ny * 5.4), (w[0] + bell[0] - ux * 1, w[1] + bell[1] * b)]; f.limb(P(*e), (2.6, 3.2, 3.4, 2.8), TILE, -.18, lambda q, d: .55 * (np.abs((q * 5) % 1 - .5) < .16), n=26)
    k_ = p['kn'][1]; leg(1, p['an'][1], -.16)
    b = p['beard'][2]; sleeve((2, -66), p['fel'], p['far'], -.15, (5, -13)); w = p['far']; e = p['fel']; fist((w[0] - 5, w[1]), math.atan2(w[1] - e[1], w[0] - e[0]) - math.pi, p['point'], -.08)
    # his belly, his robe, and the black ermine
    f.form(P((-6, -56), (-16, -66), (-22, -80), (-19, -94), (-6, -99), (20, -99), (36, -94), (41, -78), (38, -62), (28, -52), (10, -48)), ROBE, 13, .02)
    for a, c, d in (((20, -58), (26, -74), (22, -95)), ((29, -58), (35, -74), (32, -92)), ((12, -60), (16, -76), (13, -96))): f.stroke(P(a, c, d), ROBE[1], 1.); f.stroke(P((a[0] + 2, a[1]), (c[0] + 2, c[1]), (d[0] + 2, d[1])), ROBE[3], .6)
    f.form(P((-19, -90), (-6, -94), (20, -95), (39, -90), (40, -95), (20, -101), (-6, -101), (-21, -96)), TILE, 3, -.34); [f.flat(np.hypot((X - z[0]) / 1.1, (Y - z[1]) / 2.1) < 1, TILE[4]) for z in P(*[(-14 + 8.6 * k, -95.6 - 1.4 * (k % 2)) for k in range(6)])]
    k_ = p['kn'][0]; leg(0, p['an'][0], .03)
    f.form(P((-18, -53), (-20, -62), (-8, -70), (12, -72), (32, -68), (43, -58), (40, -47), (26, -42), (6, -42), (-10, -45)), TILE, 7, -.36, .1); [f.flat(np.hypot((X - z[0]) / 1.2, (Y - z[1]) / 2.4) < 1, TILE[4]) for z in P((-11, -60), (2, -65), (16, -67), (30, -62), (22, -57), (35, -53), (9, -58))]
    # ---- the arm and what it carries: an hourglass that fills upwards
    (hx, hy), an, L = p['staff']; W_ = rod(p)[0]
    def staff():
        f.limb(P(W_(-34), W_(0), W_(L)), (1.7, 1.8, 1.8), GOLD, .02, lambda q, d: .16 * (np.sin(q * 60) > .4), n=60); z = P(W_(-35))[0]; f.orb(z[0], z[1], 3.2, 3.2 * max(.5, fs), RED, .1)
        for u, w in ((L - 2, 5.4), (L + 27, 6.6), (L - 5.6, 3)): f.limb(P(W_(u, -w), W_(u), W_(u, w)), (2., 2.2, 2.), GOLD, .10, n=16)
        g = ring(P(W_(L, -5.4), W_(L + 7, -5.6), W_(L + 12.4, -1.2), W_(L + 18, -5.8), W_(L + 25, -5.6), W_(L + 25, 5.6), W_(L + 18, 5.8), W_(L + 12.4, 1.2), W_(L + 7, 5.6), W_(L, 5.4))); f.part(g, TILE, .34); o = P(W_(L + 12.4))[0]; q1, q2 = P(W_(L + 24))[0], P(W_(L + 1))[0]; ux, uy = q1[0] - o[0], q1[1] - o[1]; U1 = ((X - o[0]) * ux + (Y - o[1]) * uy) / (ux * ux + uy * uy + 1e-6) * 11.6; sd = p['sand']; V1 = (-(X - o[0]) * uy + (Y - o[1]) * ux) / math.sqrt(ux * ux + uy * uy + 1e-6)
        f.glow(np.where(g & (U1 > 5.6 + 5 * sd - .25 * np.abs(V1)), .72 + .1 * np.sin(U1 * 2 + V1), 0) + np.where(g & (U1 < -4.6 + 4 * sd + .35 * np.abs(V1)), .95, 0) + np.where(g & (np.abs(V1) < .7) & (U1 > -8) & (U1 < 8), .9, 0), TIME); f.flat(g & (np.abs(V1 + 3.2) < .5) & (np.abs(U1) > 5), TILE[4])
        for v in (-6.6, 6.6): f.limb(P(W_(L - 1, v * .84), W_(L + 12, v * 1.04), W_(L + 26, v)), (1., 1.1, 1.), GOLD, .06, n=18)
    staff(); sleeve((6, -60), p['el'], (hx, hy), .07, (5, -17)); fist((hx - 5, hy), math.atan2(hy - p['el'][1], hx - p['el'][0]) - math.pi, 0, .08)
    # ---- the head, which is where the feet should be
    hx_, hy_, hr = p['head']; A = about((0, 0), hr, (hx_, hy_)); Q = lambda *L: P(*[A(q) for q in L]); o = Q((0, 0))[0]; e1, e2 = Q((1, 0))[0], Q((0, 1))[0]; ax, ay, bx_, by_ = e1[0] - o[0], e1[1] - o[1], e2[0] - o[0], e2[1] - o[1]; det = ax * by_ - ay * bx_; det = det if abs(det) > .12 else .12 * up; U = ((X - o[0]) * by_ - (Y - o[1]) * bx_) / det; V = ((Y - o[1]) * ax - (X - o[0]) * ay) / det
    bw, bl, bd = p['beard']
    def beard():
        if bd > 0: B = [(-19, -4), (-23, -14), (-24 + bw * .2, -26), (-22 + bw * .5, -38 - bl * .4), (-15 + bw * .9, -50 - bl * .8), (-17 + bw * 1.3, -60 - bl, 1), (-7 + bw * .9, -53 - bl * .7), (-3 + bw * .7, -56 - bl * .5, 1), (3 + bw * .5, -43 - bl * .3), (10 + bw * .2, -40, 1), (12, -26), (16, -12), (12, -5), (-2, -10)]; G = [((-15, -14), (-17 + bw * .4, -32), (-13 + bw, -50 - bl * .8)), ((-8, -20), (-9 + bw * .5, -36), (-8 + bw * .9, -52 - bl * .6)), ((1, -18), (1 + bw * .4, -32), (-2 + bw * .7, -48 - bl * .4)), ((9, -14), (8 + bw * .2, -26), (7 + bw * .3, -36))]
        else: B = [(-17, -12), (-24, -6), (-27 + bw * .2, 8), (-26 + bw * .5, 22), (-20 + bw * .8, 34 + bl * .6), (-16 + bw, 46 + bl, 1), (-9 + bw * .8, 38 + bl * .5), (-3 + bw * .6, 43 + bl * .5, 1), (4 + bw * .4, 30), (11, 32, 1), (14, 14), (17, -2), (12, -14), (-2, -17)]; G = [((-19, -4), (-22, 12), (-17 + bw * .8, 34)), ((-10, -8), (-12, 14), (-9 + bw * .6, 34)), ((0, -8), (0, 12), (-2 + bw * .4, 32)), ((9, -6), (9, 10), (6, 24))]
        m = f.form(Q(*B), BEARD, 9, .02, .10, 3); [(f.stroke(Q(*g), BEARD[1], .9, m), f.stroke(Q(*[(x + 1.8, y) for x, y in g]), BEARD[4], .55, m)) for g in G]
    f.form(Q((14, -8), (22, -9), (24, -1), (20, 6), (14, 5)), SKIN, 3, -.08); f.stroke(Q((17, 2), (20.6, -1.6), (18.4, -6)), SKIN[1], .7)
    h = f.form(Q((-17, -13), (-20, -2), (-19, 9), (-13, 18), (0, 21), (12, 18), (18, 8), (18, -4), (14, -15), (0, -20)), SKIN, 12, .06, .05, 6)
    f.ink(h & (((U + 15) / 5) ** 2 + ((V + 6) / 4.4) ** 2 < 1), SKIN, .52, .5); f.ink(h & (((U - 9) / 6) ** 2 + ((V + 7) / 5) ** 2 < 1), SKIN, .50, .5)
    if bd > 0: beard()
    for k, (ex, w) in enumerate(((-12.4, 5.6), (2.6, 6.8))):
        ey, oe = 3.4, p['eyes']; cv = ((U - ex) / (w + 1.8)) ** 2 + ((V - ey) / (w + 2)) ** 2 < 1; f.ink(cv & h, SKIN, .34, .4); g = ((U - ex) / w) ** 2 + ((V - ey) / (w + .4)) ** 2 < 1; lid = V < ey + (w + .4) * (2 * min(1.1, oe) - 1) + (.10 if k else -.14) * (U - ex); f.ink(g, SKIN, .62, .4); f.flat(g & lid, TILE[4]); lx, ly = p['look']; q = np.hypot(U - ex - lx * w / 6, V - ey - ly); f.flat(g & lid & (q < w * .50), ROBE[1]); f.flat(g & lid & (q < w * .30), TILE[0]); f.flat(g & lid & (np.hypot(U - ex - lx * w / 6 + 1.2, V - ey - ly - 1.3) < .95), TILE[4]); f.flat(g & (np.abs(V - (ey + (w + .4) * (2 * min(1.1, oe) - 1) + (.10 if k else -.14) * (U - ex))) < .62), SKIN[0])
        br = 2.4 * p['brow']; s_ = 1 if k else -1; f.form(Q((ex - 6.6 * s_, 9.6 - br), (ex - 2 * s_, 13.4 - br * .6), (ex + 6 * s_, 12.6 + br * .6), (ex + 9 * s_, 8.8 + br * .5), (ex + 3 * s_, 10)), BEARD, 2, .16)
    f.form(Q((-7, 5), (-2.6, 4), (-1.6, -5), (-3, -11), (-9, -14), (-15.6, -12.6), (-17, -8), (-13, -4.6), (-9.6, -2)), SKIN, 5, .12); z = Q((-14, -9))[0]; f.flat(np.hypot(X - z[0], Y - z[1]) < 1.4, SKIN[4]); z = Q((-9, -12.2))[0]; f.flat(np.hypot((X - z[0]) / 1.5, Y - z[1]) < 1, SKIN[0])
    cv = p['beard'][0] * .1; f.limb(Q((-6, -14), (6, -18), (17, -18), (24 + cv, -11), (21, -5), (17, -8)), (3.2, 4.2, 3.4, 2.4, 1.6, .8), BEARD, .10, n=40); f.limb(Q((-9, -14), (-18, -18.6), (-28, -17), (-33 + cv, -9), (-29, -4), (-26, -8)), (3.2, 4.4, 3.4, 2.4, 1.6, .8), BEARD, .15, n=40)
    g_ = p['grin']; mm = ((U + 8) / (8.6 + 2 * g_)) ** 2 + ((V + 24.4 + 2.4 * g_) / (1.4 + 4.6 * g_)) ** 2 < 1; f.flat(grow(mm), BEARD[0]); f.flat(mm, RED[0]); f.flat(mm & (V > -25 - 1.4 * g_) & ((U + 40) % 3.6 > .8), TILE[4])
    if bd < 0: beard()
    for a_, b_, c_ in (((-9, 19), (-14, 24), (-11, 29)), ((-1, 20), (-2, 26), (3, 30)), ((8, 19), (12, 24), (10, 28))): f.limb(Q(a_, b_, c_), (1.7, 1.3, .5), BEARD, .08, n=14)
    # the crown
    def crown(K):
        f.form(K((-20, 12), (-9, 16.6), (7, 16.6), (18, 12), (16, 17), (0, 21), (-17, 17)), GOLD, 3, -.24)
        f.form(K((-20, 12), (-9, 16.4), (7, 16.4), (18, 12), (22, 31, 1), (13, 22), (8.6, 35, 1), (0, 23.6), (-7, 35.4, 1), (-12, 22), (-22, 32, 1)), GOLD, 5, .08); f.limb(K((-19.6, 13), (-9, 17.6), (7, 17.6), (17.6, 13)), (2.2, 2.6, 2.6, 2.2), GOLD, .12, lambda q, d: .12 * np.sin(q * 40), n=36)
        for x, y, r, c in ((-22, 32.6, 2.6, RED), (-7, 36, 2.9, ROBE), (8.6, 35.6, 2.9, RED), (22, 31.6, 2.6, ROBE)): z = K((x, y))[0]; f.orb(z[0], z[1], r, r * max(.5, fs), c, .2)
        for x, c in ((-13, ROBE), (-1, RED), (11, ROBE)): z = K((x, 23.4 - abs(x + 1) * .12))[0]; f.orb(z[0], z[1], 2.3, 2.3 * max(.5, fs), c, .16)
    cx_, cy_, cr = p['crown']; C_ = about((-1, 16), cr, (cx_, cy_))
    if p['on'] == 'head': crown(lambda *L: P(*[A(C_(q)) for q in L]))
    elif p['on'] == 'room': crown(lambda *L: P(*[C_((q[0], q[1])) + tuple(q[2:]) for q in L]))
    if p['throne'] == 2: g = SV < -124; f.solid &= ~g; f.lit &= ~g; slab()
    for a in p['bits']: a(f)
    f.p = p; return f
def idle(i):
    t, b, l, l2, l3 = sway(i); tap = max(0., math.sin(tau * 3 * t)) * (.55 < t < .9)
    return figure(t=t, sand=.5 + .5 * math.sin(tau * t), y=5 + 1.8 * b, sw=.022 * l, k=(0, 0, .010 * l2), head=(-6 - .5 * l2, -39 + .6 * b, .035 * l2), staff=((-47 - .5 * l, -62 + .8 * l2), 1.86 + .03 * l2, 46), far=(-45 - 1.2 * l, -88 + 1. * l2), an=((-24 - 3 * tap, -119 + 1.6 * tap), (-9, -119)), beard=(3.4 * l3, 1.6 * l2, 1), eyes={13: .5, 14: .08, 15: .55}.get(i, .86), look=(-2 + .5 * l3, .4), grin=.35 + .10 * l, lamp=(1, 1, .03 * l2))
def pose(d, i, **k): return figure(**{**d, **k, 't': i / 24})
#  the end first: it has already hurt; what comes after is the reason
AT = steps(BASE, None, dict(sw=-.05, staff=((-43, -70), 1.62, 46.), el=(-21, -78), head=(-4, -39, -.05), grin=.7, look=(-3, .4), far=(-42, -92), beard=(4, 0, 1), sand=.2), dict(x=4, sw=-.12, staff=((-35, -80), 1.32, 46.), el=(-18, -84), head=(-1, -40, -.10), k=(2, 0, -.05), grin=.85, far=(-37, -96), point=0, beard=(8, 2, 1), an=((-22, -118), (-7, -118))), dict(x=8, y=8, sw=-.20, staff=((-28, -86), 1.02, 46.), el=(-14, -86), head=(1, -40, -.16), k=(4, 0, -.10), grin=1., brow=.6, eyes=1.1, beard=(13, 4, 1), lamp=(1, .8, .06)),
    dict(x=-8, y=8, sw=.07, staff=((-56, -74), 2.05, 50.), el=(-26, -78), head=(-10, -39, .12), k=(-6, 1, .10), beard=(-12, 6, 1), far=(-22, -96), an=((-30, -117), (-12, -118)), lamp=(1, .7, -.05)), dict(x=-10, y=10, sw=.17, staff=((-68, -66), 2.42, 52.), el=(-30, -72), head=(-13, -39, .16), k=(-9, 1, .14), brow=1., beard=(-16, 8, 1), an=((-34, -115), (-14, -117)), lamp=(1, .5, -.12)), dict(x=-9, sw=.14, staff=((-66, -67), 2.40, 50.), beard=(-6, 6, 1), brow=.4, lamp=(1, .6, .08)), dict(x=-6, y=6, sw=.05, staff=((-58, -67), 2.2, 47.), el=(-26, -74), head=(-9, -39, .06), k=(-3, 0, .04), beard=(8, 4, 1), grin=.7, brow=0., eyes=.9, far=(-38, -90), lamp=(1, .8, .05)), dict(x=-4, y=5, sw=-.05, staff=((-49, -65), 2.02, 46.), el=(-23, -75), head=(-6, -39, -.02), k=(0, 0, 0), beard=(6, 1, 1), grin=.5, point=1, far=(-44, -89), an=BASE['an'], lamp=(1, 1, -.02)), dict(BASE, x=-1, sw=-.02, beard=(2, 0, 1)))
def attack(i):
    if i == 0: return idle(0)
    f = pose(AT[i], i)
    q = {**BASE, **AT[5]}; w, l = rod(q); o = place(q)[1](w(l + 14))[0]
    if 1 <= i <= 4:                                                  # the smoke of the blow comes home before it
        k = 4 - i; f.glow(blast(o[0], o[1], (42, 36, 27, 15)[i - 1], (.42, .62, .9, 1.25)[i - 1], 7 - i) * ~f.solid * (X > 3), TIME); sparks(f, [(max(4, o[0] + math.cos(j * 2.4 + i * .5) * (10 + 11 * k + (j * 5) % 9)), min(GROUND - 2, o[1] + math.sin(j * 2.4 + i * .5) * (10 + 11 * k + (j * 5) % 9)), 1.4 - .2 * k) for j in range(9)], TIME)
    if i == 4: sweep(f, CX - 58, GROUND - 82, 74, 1.1, 2.1, 12, .9, TIME)
    if i in (5, 6): k = i - 5; f.glow(blast(o[0] - 4, o[1], 34 - 14 * k, 1.35 - .5 * k, 4 + k) * ~f.solid * (X > 3), TIME)
    return f
#  everything the right way up. It was worse
DROOP = dict(lamp=(1, 0, 1.36), point=0)
HV = steps(BASE, None, dict(staff=((-47, -70), 1.75, 46.), el=(-22, -78), grin=.7, eyes=1., y=6, sand=.1), dict(y=11, sw=-.03, staff=((-50, -80), 2.3, 46.), el=(-24, -82), grin=1., brow=.8, eyes=1.12, lamp=(1, .7, .05), beard=(4, 4, 1), sand=.0), dict(y=14, sw=.03, staff=((-52, -82), 2.9, 46.), lamp=(1, .45, .12), sand=1., beard=(-4, 6, 1), k=(0, 2, 0)), dict(x=-6, y=16, flip=.72, sw=-.05, staff=((-54, -84), 3.4, 46.), lamp=(1, .2, .3), eyes=1.2), dict(x=-16, y=24, flip=.26, sw=-.08, lamp=(1, 0, .7), beard=(0, 10, 1)), dict(DROOP, x=-30, y=26, flip=-.42, sw=.05, staff=((-54, -84), 3.6, 46.), k=(0, 5, 0), grin=.6), dict(x=-42, y=30, flip=-.92, sw=.06, k=(0, 8, 0), eyes=1.2, beard=(8, 4, 1), far=(-40, -72), crown=(0, 5, .1)),
    dict(x=-54, y=-7, flip=-1.04, sw=0., k=(0, -3, 0), eyes=.2, grin=1., beard=(-6, 10, 1), staff=((-52, -84), 3.8, 46.), crown=(0, 2, 0), far=(-44, -86)), dict(y=-8, flip=-.97, k=(0, 9, .02), eyes=1.2, crown=(-3, 9, .14), beard=(12, -10, 1), an=((-28, -112), (-6, -112)), far=(-46, -66)), dict(y=-6, flip=-1., k=(0, 3, 0), eyes=.75, crown=(-1, 4, .06), beard=(-6, 2, 1), grin=.25, look=(-2, -2), an=BASE['an'], far=(-42, -80)), dict(k=(0, 0, 0), crown=(0, 0, 0), eyes=.6, brow=-.9, grin=.1, beard=(0, 0, 1), look=(2.4, -1)), dict(x=-42, y=20, flip=-.6, sw=-.05, eyes=1., brow=0., lamp=(1, 0, .9), staff=((-52, -78), 3., 46.)), dict(x=-26, y=24, flip=.2, sw=.05, beard=(0, 6, 1), lamp=(1, .2, .45)), dict(x=-10, y=14, flip=.82, sw=-.03, staff=((-49, -68), 2.3, 46.), el=(-23, -76), grin=.6, beard=(6, 4, 1), lamp=(1, .6, .1), look=(-2, .4), far=BASE['far'], point=1), dict(BASE, x=-2, y=6, sw=.015, beard=(-3, 1, 1), grin=.5, lamp=(1, .9, -.04)))
def heavy(i):
    if i == 0: return idle(0)
    f = pose(HV[i], i)
    if 1 <= i <= 7 or 12 <= i <= 14: sparks(f, [(x, y, 1.5 - .1 * (j % 5)) for j in range(22) for x, y in ((CX - 128 + (j * 53) % 226 + HV[i]['x'] * .4, GROUND - 4 - ((j * 41) % 60 + i * (13 + (j * 7) % 9)) % 168),)], TIME)           # everything starts to fall upwards
    if 8 <= i <= 11:
        k = i - 8; o = CX - 62
        for sd in (-1, 1): dust(f, o + sd * (84 + 9 * k) - 6, GROUND + 1, 10, 26 + 9 * k, (1.5, 1.3, .8, .4)[k], 3 + sd, ROCK[1:], .9)
        if k < 3: f.glow(blast(o - 78, GROUND - 5, 38 + 9 * k, 1.35 - .45 * k, 3 + k, .7) * ~f.solid * (Y < GROUND), TIME); f.glow(blast(o + 88, GROUND - 5, 22 + 7 * k, 1.1 - .45 * k, 6 + k, .7) * ~f.solid * (Y < GROUND), TIME)
        for j in range(9): x = o + (j - 4) * 21 + (j - 4) * 3 * k; y = -14 - (j * 13) % 22 - (34 * (k + .4) - 15 * (k + .4) ** 2) * (.7 + .1 * (j % 4)); h = 4.6 - .7 * k; f.form([(x - h, GROUND + min(-3, y) - h * .4), (x, GROUND + min(-3, y) - h), (x + h, GROUND + min(-3, y)), (x + h * .2, GROUND + min(-3, y) + h * .8)], ROCK, 3, .1) if k < 3 and y < -5 else None
    return f
#  a crown for the feet
WORN = dict(on='room', crown=(-73., -98., 1.571), kn=((-27., -98.), (-16., -90.)), an=((-58., -95.), (-52., -84.)), staff=((-34., -60.), 1.62, 46.), el=(-14., -70.))
CT = steps(BASE, None, dict(far=(-32, -30), fel=(-20, -62), point=0, grin=.6, look=(-3, 2), sw=.02), dict(crown=(-14, 2, .5), on='head', far=(-41, -22), fel=(-28, -56), eyes=1.05, grin=.8, staff=((-46, -70), 1.75, 46.), el=(-22, -78), y=7), dict(on='room', crown=(-52, -48, 1.1), far=(-58, -46), fel=(-34, -60), kn=((-27, -97), (-16, -92)), an=((-44, -110), (-34, -110)), staff=((-36, -62), 1.62, 46.), el=(-16, -72), grin=1., look=(-3, -1), sw=-.03), dict(WORN, far=(-62, -58), fel=(-34, -66), y=9, sw=-.05, brow=-.8, beard=(6, 4, 1), crown=(-76, -98, 1.571)), dict(WORN, sw=-.03, far=(-52, -56), eyes=.7, y=8, beard=(2, 4, 1)), dict(sw=.0, y=9, eyes=.35, grin=1.1, beard=(-3, 2, 1)), dict(sw=.03, y=8, eyes=.35, beard=(-5, 0, 1)), dict(sw=.01, eyes=.8, y=7, beard=(0, 1, 1)), dict(on='room', crown=(-50, -46, 1.0), far=(-56, -44), fel=(-34, -60), kn=((-26, -95), (-15, -92)), an=((-38, -114), (-26, -114)), grin=.7, brow=0., y=6), dict(on='head', crown=(-8, 1, .25), far=(-37, -26), fel=(-24, -58), kn=BASE['kn'], an=BASE['an'], staff=BASE['staff'], el=BASE['el'], grin=.5, y=5, eyes=.9), None)
def cast(i):
    if i in (0, 11): return idle(0)
    f = pose(CT[i], i)
    if 4 <= i <= 8:
        k = i - 4; q = {**BASE, **CT[i]}; o = place(q)[1]((-78, -84))[0]; an = np.arctan2(Y - o[1], X - o[0]); d = np.hypot(X - o[0], Y - o[1]); st = np.abs(((an * 10 / tau + .04 * i) % 1) - .5)
        lg = (54, 66, 70, 64, 50)[k] - 16 * ((np.floor(an * 10 / tau + .04 * i)) % 2); f.glow(np.where(~f.solid & (st < .17 * (1.25 - d / lg)) & (d > 16) & (d < lg), 1.1 - .8 * d / lg, 0) + np.clip(.75 - d / (34 + 3 * math.sin(i * 2)), 0, 1) * ~f.solid, TIME)
    return f
HT = steps(BASE, dict(x=7, sw=-.17, k=(4, 0, -.12), head=(0, -39, -.22), eyes=.16, brow=1., grin=.9, crown=(3, 4, .16), beard=(16, 4, 1), staff=((-34, -74), 1.3, 46.), el=(-14, -80), far=(-34, -74), fel=(-16, -78), point=0, an=((-30, -112), (-2, -113)), lamp=(1, .5, .16)), dict(x=14, sw=-.29, k=(6, 0, -.2), head=(3, -39, -.34), eyes=.08, crown=(5, 9, .3), beard=(22, 8, 1), staff=((-26, -80), 1.0, 46.), an=((-36, -106), (4, -110)), lamp=(1, .2, .3)), dict(x=9, sw=-.15, k=(3, 0, -.08), head=(-2, -39, -.15), eyes=.45, crown=(3, 5, .14), beard=(4, 6, 1), staff=((-38, -72), 1.5, 46.), el=(-18, -78), an=((-28, -115), (-6, -117)), lamp=(1, .5, .12)), dict(x=3, sw=.07, k=(0, 0, .03), head=(-8, -39, .08), eyes=.8, crown=(0, 1, 0), grin=.3, beard=(-10, 2, 1), staff=((-49, -64), 1.95, 46.), el=BASE['el'], an=BASE['an'], far=(-42, -86), fel=BASE['fel'], lamp=(1, .8, -.10)), dict(x=1, sw=-.035, k=(0, 0, 0), head=(-6, -39, -.02), brow=.6, beard=(5, 1, 1), staff=BASE['staff'], far=BASE['far'], point=1, lamp=(1, .9, .05)), dict(BASE, sw=.015, brow=.3, beard=(-2, 0, 1), lamp=(1, 1, -.02)), None)
def hurt(i): return idle(0) if i == 6 else pose(HT[i], i)
def feet(k):                                                         # what is left to be seen of him
    def draw(f):
        for j, (x0, a) in enumerate(((-92, .10), (-97, -.12))):
            x, y = CX + x0, GROUND - (17 if j else 7); w = math.sin(k * 2.1 + j) * (3 if k < 3 else 1); f.limb([(CX - 74, y), ((x + CX - 74) / 2, y - 1), (x, y)], (6, 5.4, 4), TILE, .06 - .1 * j, lambda q, d: -.34 * ((q * 4) % 1 < .5), n=24); f.form([(x + 4, y + 5), (x - 4, y + 5), (x - 7, y - 4), (x - 6 + w * .3, y - 16), (x - 2 + w, y - 26), (x + 5 + w * 1.4, y - 28), (x + 5 + w * 1.2, y - 24.6), (x + 1 + w * .8, y - 18), (x + 2, y - 8), (x + 5, y - 5)], BEARD, 4, .04 - .1 * j); f.orb(x + 7 + w * 1.5, y - 25, 2.6, 2.6, GOLD, .12); f.limb([(x + 5, y + 5.6), (x + 4, y), (x + 5, y - 5.6)], (2.2, 2.6, 2.2), GOLD, .02, n=12)
    return draw
def loose(x, y, r):                                                  # the crown, on its own
    def draw(f):
        A = about((0, 0), r, (CX + x, GROUND + y)); K = lambda *L: [A(q) for q in L]; f.form(K((-19, 2), (-8, -2), (8, -2), (19, 2), (8, 5), (-8, 5)), GOLD, 3, -.26); m = f.form(K((-19, 2), (-8, 6), (8, 6), (19, 2), (23, -17, 1), (14, -8), (9, -21, 1), (1, -9), (-6, -21.4, 1), (-12, -8), (-22, -18, 1)), GOLD, 5, .08); f.limb(K((-19, 1), (-8, 5), (8, 5), (19, 1)), (2.2, 2.6, 2.6, 2.2), GOLD, .12, n=30)
        for (a, b), c in (((-22, -19), RED), ((-6, -22.6), ROBE), ((9, -22), RED), ((23, -18), ROBE)): z = K((a, b))[0]; f.orb(z[0], z[1], 2.8, 2.8, c, .2)
        for (a, b), c in (((-12, -1), ROBE), ((1, .6), RED), ((13, -1), ROBE)): z = K((a, b))[0]; f.orb(z[0], z[1], 2.3, 2.3, c, .16)
    return draw
def spill(k):                                                        # the hourglass: all the time it had
    def draw(f):
        x, y = CX - 128, GROUND - 5; f.limb([(CX - 80, GROUND - 3), (x + 10, y + 1)], (1.8, 1.8), GOLD, 0., n=30); [f.limb([(x + a, y - 6), (x + a, y + 5)], (2., 2.), GOLD, .08, n=10) for a in (-12, 10)]; f.form([(x - 11, y - 4), (x - 4, y - 5), (x, y - 1), (x + 5, y - 5), (x + 10, y - 4), (x + 10, y + 4), (x - 11, y + 4)], TILE, 3, .1); d = np.abs(X - x + 12) / (14 + 7 * k) + np.abs(Y - GROUND) / 5.5; f.glow(np.where((d < 1) & (Y < GROUND) & (Y > GROUND - 6), 1.05 - .4 * d - .08 * k, 0), TIME)
    return draw
DT = steps(BASE, dict(HT[0]), dict(HT[1]), dict(BASE, x=8, sw=-.10, eyes=1.2, look=(-1, 2), grin=.9, brow=-1., beard=(0, 6, -1), on='off', point=0, far=(-44, -70), staff=((-42, -60), 1.6, 46.), lamp=(1, .1, .5), bits=(loose(-14, -22, 2.4),)), dict(x=4, sw=.08, beard=(4, 0, -1), eyes=1.25, look=(0, 3), far=(-30, -34), fel=(-22, -58), lamp=(1, 0, 1.0), bits=(loose(-26, -6, .1),), k=(0, 1, .02), an=((-28, -113), (-4, -113))), dict(x=2, sw=-.05, throne=2, slab=(0, 12), beard=(-3, 0, -1), look=(0, -3), brow=-1.4, lamp=(1, 0, 1.36), far=(-44, -104), fel=(-26, -84), staff=((-50, -92), 3.3, 46.), el=(-24, -84), bits=(loose(-27, -6, 0),)), dict(sw=0., x=0, y=2, slab=(0, 40), eyes=.1, grin=1.2, kn=((-30, -80), (-14, -80)), an=((-52, -84), (-46, -74)), far=(-50, -78)), dict(slab=(0, 80), an=((-60, -64), (-54, -52)), kn=((-34, -64), (-20, -64)), bits=(loose(-34, -20, -.4),)),
    dict(king=0, throne=0, slab=(0, 119), y=0, sw=0., bits=(feet(0), spill(0), loose(-60, -72, -1.4))), dict(slab=(0, 114), bits=(feet(1), spill(1), loose(-78, -86, -3.4))), dict(slab=(0, 117), bits=(feet(2), spill(2), loose(-92, -58, -5.9))), dict(slab=(0, 116), bits=(feet(3), spill(3), loose(-91, -42, -6.4))), dict(bits=(feet(4), spill(3), loose(-91, -41, -6.2))))
def death(i):                                                       # for once, down is down
    f = pose(DT[min(i, len(DT) - 1)], i)
    if 7 <= i <= 10: k = i - 7; [dust(f, CX + sd * (86 + 7 * k), GROUND + 1, 11, 28 + 8 * k, (1.5, 1.3, .8, .4)[k], 4 + sd, ROCK[1:], .9) for sd in (-1, 1)]
    if i == 7: f.glow(blast(CX - 6, GROUND - 40, 46, .9, 3, .5) * ~f.solid, TIME)
    f.gone = {11: .10, 12: .27, 13: .47, 14: .68, 15: .90, 16: 9}.get(i, 0); return f
CLIPS = dict(idle=(idle, 24), attack=(attack, 10), heavy=(heavy, 16), cast=(cast, 12), hurt=(hurt, 7), death=(death, 17)); STRIKES = dict(attack=[5], heavy=[8]); VOICE, LIGHT, BITS = 'chronomancer', TIME, ROBE; HEAVY_VOICE = 'chronomancer_paradox'
