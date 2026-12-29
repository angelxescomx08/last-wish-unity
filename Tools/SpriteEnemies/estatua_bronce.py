"""Carnero de Bronce: a hollow statue on its pedestal. Everybody has rubbed its nose for luck. Somebody lives inside."""
import kit; CANVAS = (330, 186, 200, 164); kit.canvas(*CANVAS)
from kit import *
PATINA = ramp('0b1f28', '1a464c', '32766c', '5ea688', 'a2d6ae', 'e2f6da'); GOLD = ramp('30141a', '6e3820', 'ae6c2c', 'e2a84c', 'ffe49c', 'fffbe0'); STONE = ramp('272236', '5a5472', '928ca2', 'c8c2ca', 'f4f0ee'); HOLE = ramp('08060e', '16101e', '2c2032', '4c3a50'); LIME = ramp('8e94a4', 'c8ccd2', 'f6f8f4'); STEAM = ramp('4a4668', '7a7698', 'b0aec4', 'e4e2ec')
GLOW = ramp('4e0e3a', 'b82a68', 'ff6484', 'ffb89a', 'fff4e2')
PALETTE = PATINA + GOLD + STONE + HOLE + LIME + STEAM
#  b: how the trunk is moved, turned and stretched; hd: head and its turn; feet: the four hooves (near fore, far fore, near hind, far hind); roll: the whole statue tipped over its hooves (turn, x, y); hot: what shows through its eyes; door: how open the hatch is; peep: how open the eyes inside, and where they look; ears; col: how the pedestal moves (x, y, turn); gleam
BASE = dict(b=(0., 0., 0., 1.), hd=(-22., -69., .04), feet=((-8., -17.), (-16., -17.), (21., -17.), (12., -17.)), roll=(0., 0., 0.), hot=.55, door=0., peep=(0., 0.), ears=0., col=(0., 0., 0.), gleam=-1., tail=0., jaw=0., t=0., lost=(0., 0., 0.))
def figure(**kw):
    p = dict(BASE); p.update(kw); f = Fig(); bx, by, br, bl = p['b']; rr, rx, ry = p['roll']; Z = about((24, -17), rr, (rx, ry)); G = lambda q: (CX + Z(q)[0], min(GROUND + .5, GROUND + Z(q)[1])) + tuple(q[2:]); tb = about((3, -46), br, (bx, by)); T1 = lambda q: G(tb((3 + (q[0] - 3) * bl, q[1]) + tuple(q[2:]))); T = lambda *L: [T1(q) for q in L]; rot = rr + br
    # the pedestal: a drum of old marble
    cx_, cy_, cr_ = p['col']; cz = about((0, 0), cr_, (cx_, cy_)); C = lambda *L: [(CX + cz(q)[0], min(GROUND + .5, GROUND + cz(q)[1])) for q in L]
    f.slab(C((-28, -4), (-28, 1), (34, 1), (34, -4)), STONE, .50, .45); m = f.slab(C((-22, -14), (-22, -4), (28, -4), (28, -14)), STONE, .60, .55)
    for x in range(-19, 28, 5): f.stroke(C((x, -13.6), (x, -4.6)), STONE[0 if x > 12 else 1], .7, m); f.stroke(C((x + 1.4, -13.6), (x + 1.4, -4.6)), STONE[3 if x < 12 else 2], .45, m)
    f.slab(C((-27, -17.6), (-25, -13.4), (31, -13.4), (33, -17.6)), STONE, .86, .5); f.stroke(C((-26, -16.6), (32, -16.6)), STONE[4], .5); q = C((-6, -12.4), (-6, -5.6), (12, -5.6), (12, -12.4)); f.slab(q, GOLD, .56, .3); [f.stroke([(q[0][0] + 2, q[0][1] + a), (q[2][0] - 2.4 - b, q[0][1] + a)], GOLD[1], .45) for a, b in ((2.4, 0), (4.6, 5))]; f.stroke(C((20, -17), (23, -13), (20, -9), (24, -5)), STONE[0], .55)
    def leg(hip, foot, lo, hind):                                 # wool to the knee, then a thin cast shank and the hoof
        a = T(hip)[0]; b = G(foot); k = (a[0] * .42 + b[0] * .58 + (3.4 if hind else -1.4), a[1] * .42 + b[1] * .58); d = (math.atan2(b[1] - k[1], b[0] - k[0]) - math.pi / 2) * .4 + rr * .6; c, s = math.cos(d), math.sin(d); K = lambda *L: [(b[0] + u * c - v * s, min(GROUND + .5, b[1] + u * s + v * c)) + tuple(w) for u, v, *w in L]
        f.limb([a, ((a[0] + k[0]) / 2 + (1.6 if hind else 0), (a[1] + k[1]) / 2), k, K((0, -5))[0]], (8. if hind else 7, 5.6, 3.3, 2.9), PATINA, lo, lambda q, d: .16 * (noise(X * .3, Y * .3, 5) - .5), n=32)
        L = K((-4, -14), (4.4, -14.4), (4, -11), (2, -9, 1), (0, -11.4), (-2, -9, 1), (-4.4, -11)); f.form(L, PATINA, 3, lo + .08); f.form(K((-3.6, -6), (3.4, -6), (4.6, 0, 1), (.6, .2), (-6, 0, 1)), GOLD, 2, lo + .04); f.stroke(K((-.6, -5), (-1, 0)), GOLD[0], .5)
    leg((25, -45), p['feet'][3], -.2, True); leg((-11, -45), p['feet'][1], -.2, False)
    z = p['tail']; f.form(T((33, -60), (39 + z, -63), (43 + z, -57), (42 + .5 * z, -50), (37, -51)), PATINA, 3, -.06, .3)
    # the trunk: cast in one piece, the wool in curls, row over row
    m = f.form(T((-17, -64), (-5, -70), (12, -69), (29, -66), (38, -55), (37, -43), (24, -37), (5, -35), (-12, -38), (-20, -50)), PATINA, 14, .0); c, s = math.cos(rot), math.sin(rot); o = T1((3, -49)); u = ((X - o[0]) * c + (Y - o[1]) * s) / bl; v = -(X - o[0]) * s + (Y - o[1]) * c
    row = np.floor((v + 24) / 6.6); uu = (u + 3.7 * (row % 2)) / 7.4; col = np.floor(uu); du, dv = (uu - col - .5) * 7.4, ((v + 24) / 6.6 - row - .5) * 6.6; e = np.hypot(du, dv * 1.06); a = np.arctan2(dv, du); body = relief(m, 14); wool = m & (v < 8 + 1.4 * np.sin(u * .8)); sp = np.sin(a + e * 1.75 + col * 2 + 1)                 # each curl a little snail
    f.ink(wool, PATINA, body + .02 + .20 * (-du * .5 - dv * .7) / 3.6 - .20 * (e > 3.4) + .13 * sp * (e < 3.4), .3); f.flat(wool & (e > 3.7) & ((body < .52) | CHECK), PATINA[0]); f.flat(wool & (np.hypot(du + 1., dv + 1.2) < .9) & (body > .52), PATINA[5])
    f.flat(m & ~wool & grow(wool), PATINA[0]); f.stroke(T((-13, -39), (4, -36.6), (24, -39)), GOLD[2], .6, m)
    for x, y, L in ((14, -69, 8), (20, -68, 14), (25, -67, 6), (33, -62, 9)): q = T((x, y), (x + .6, y + L * .5), (x + .2, y + L)); f.limb(q, (2., 1.1, 1.), LIME, .1, n=16, line=PATINA[1])                                       # pigeons: no statue escapes
    # the hatch on its flank
    dr = p['door']; H1 = lambda *L: T(*[(16.5 + q[0], -49 + q[1]) for q in L]); q = H1((-7.6, -7), (-7.6, 6.6), (7.6, 6.6), (7.6, -7)); f.slab(q, GOLD, .34, .3); q = H1((-6, -5.4), (-6, 5), (6, 5), (6, -5.4)); f.slab(q, HOLE, .1)
    if dr > .05:
        op, lk = p['peep']; hole = poly(q); w = 5.2
        for k in (-2.6, 2.6) if op >= 0 else ():
            e0 = H1((k + 1.1 * lk, -.4))[0]; f.flat(hole & (np.hypot((X - e0[0]) / 2.5, (Y - e0[1]) / 2.7) < 1), HOLE[2]); op > .1 and f.glow(np.where(hole & (np.hypot((X - e0[0]) / 2.1, (Y - e0[1]) / (2.3 * op)) < 1), .92, 0), GLOW); op > .3 and f.flat(hole & (np.abs(X - e0[0] - .7 * lk) < .8) & (np.abs(Y - e0[1]) < 1.1), HOLE[0])
    hz = 1 - dr; L = H1((7 - 13 * hz + 0, -6.2 - 1.6 * dr), (7 - 13 * hz, 5.8 + 2.4 * dr), (7 + 5.4 * dr, 5.8), (7 + 5.4 * dr, -6.2)) if dr > .5 else H1((7 - 13 * hz, -6.2 - .8 * dr), (7 - 13 * hz, 5.8 + 1.2 * dr), (7, 5.8), (7, -6.2)); f.slab(L, PATINA, .66, .3, .2); f.stroke([L[0], L[1]], GOLD[3], .6)
    if dr < .4: q = H1((-3 + 3 * dr * 3, .2))[0]; f.orb(q[0], q[1], 1.7, 1.7, GOLD, .1)
    for y in (-4, 3.6): q = H1((7.4, y))[0]; f.flat((np.abs(X - q[0]) < 1.4) & (np.abs(Y - q[1]) < 1.1), GOLD[4])
    leg((30, -44), p['feet'][2], .0, True); leg((-7, -45), p['feet'][0], .04, False)
    # head: it looks at you from the front, and the horns fill everything
    H0 = G(p['hd'][:2]); r = p['hd'][2] + rr; c, s = math.cos(r) * 1.12, math.sin(r) * 1.12; K = lambda *L: [(H0[0] + q[0] * c - q[1] * s, H0[1] + q[0] * s + q[1] * c) + tuple(q[2:]) for q in L]; er = p['ears']
    n0 = T((-8, -55))[0]; f.limb([n0, ((n0[0] + H0[0]) / 2, (n0[1] + H0[1]) / 2 + 2), K((0, -2))[0]], (13, 11, 9), PATINA, -.16, n=20)
    def horn(sd, sc, lo):
        cx, cy = sd * 17.6 * sc, -4.4; L = []
        for k in range(13): a = math.pi * 1.16 + k / 12 * math.pi * 2.72; q = (15.4 - 12.6 * (k / 12) ** .82) * sc; L.append((cx - sd * -q * math.cos(a), cy + q * math.sin(a)))
        if sd > 0 and any(p['lost']): z = about((cx, cy), p['lost'][2], p['lost'][:2]); L = [z(q) for q in L]
        P = K(*L); g, qq, d = f.limb(P, tuple(w * sc for w in (6.8, 7., 6.8, 6.3, 5.7, 5., 4.4, 3.8, 3.2, 2.6, 2.2, 1.8, 1.)), GOLD, lo, lambda q, d: .22 * (np.abs((q * 23) % 1 - .5) * 2 - .5), n=110); f.flat(g & (d > .80) & (d < 1) & (np.abs((qq * 23) % 1 - .5) < .10), GOLD[0]); g2 = g & (noise(X * .16, Y * .16, 12) > .60) & (d > .25)
        for a, b in zip(GOLD, PATINA): f.rgb[g2 & (f.rgb == np.array(a, np.uint8)).all(-1)] = b                # patina bites the horns too
    for sd, k in ((-1, .92), (1, 1.)): f.form(K((sd * 6, -1), (sd * 15, 5 - er), (sd * 24, 9 - 2.4 * er), (sd * 26 * k, 14 - 3 * er, 1), (sd * 16, 14 - er), (sd * 7, 7)), PATINA, 3, -.04 if sd < 0 else -.1); f.stroke(K((sd * 10, 4), (sd * 20, 10 - 2 * er)), PATINA[0], .7)
    horn(-1, .94, .0); horn(1, 1., .02); j = p['jaw'] * 3
    if j > .3: f.form(K((-4.6, 12), (-3.6, 18 + j), (3, 18 + j), (4.4, 12)), PATINA, 2, -.1)
    h = f.form(K((-9.4, -10), (-1, -14), (8.6, -10), (8.6, -2), (6, 7), (4.6, 15), (.4, 18), (-4.6, 16), (-6.6, 7), (-9.6, -2)), PATINA, 7, .08, .12)
    f.form(K((-5.4, 9.4), (-.4, 8), (4.8, 9), (5.2, 14), (.6, 17.6), (-5, 15)), GOLD, 4, .16); q = K((-2.4, 10.8))[0]; f.flat(np.hypot((X - q[0]) / 2, Y - q[1]) < .9, GOLD[5]); f.stroke(K((-1, 12), (-1, 15.4)), GOLD[1], .5)                        # the nose, rubbed by a hundred years of hands
    for k in (-3.4, 2.2): q = K((k, 12.6))[0]; f.flat(np.hypot((X - q[0]) / 1.5, (Y - q[1]) / 1.1) < 1, HOLE[0])
    f.stroke(K((-1.6, -3), (-2.6, 3), (-1.4, 8)), PATINA[4], .8); f.stroke(K((3, -2), (3.4, 4), (2.6, 8)), PATINA[1], .7)
    for x, y in ((-6, -12), (-1, -14), (4, -13), (-3.6, -9.6), (1.8, -10)): q = K((x, y))[0]; f.orb(q[0], q[1], 3.3, 3., PATINA, .16); f.flat(np.hypot(X - q[0], Y - q[1]) < .9, PATINA[1])
    ht = p['hot']
    for sd, x in ((-1, -5.6), (1, 4.8)):                           # two slots, and behind them nobody knows
        L = K((x - 3.4, -4.6 + sd * 1.1), (x + .2, -5.4), (x + 3.4, -4.6 - sd * 1.1), (x + 2.8, -1.2 - sd * .4), (x, -.2), (x - 3., -1.4 + sd * .4)); e = ring(L) & h; f.flat(e, HOLE[0]); q = K((x - .5, -2.6))[0]; f.glow(np.where(e, ht * (1.25 - np.hypot((X - q[0]) / 3.8, (Y - q[1]) / 3)), 0), GLOW); f.stroke(K((x - 4.2 * 1, -5.6 + sd * 1.5), (x, -6.4), (x + 4.2, -5.6 - sd * 1.5)), PATINA[5], .7)
    if p['gleam'] >= 0: q = (X - CX) * .85 + (Y - GROUND) * .5; g = -96 + 130 * p['gleam']; k = f.solid & ~f.lit & (Y < GROUND - 20); f.flat(k & (np.abs(q - g) < 2.4), PATINA[5]); f.flat(k & (np.abs(q - g - 6) < .9), GOLD[5])
    f.p = p; return f
def tenant(f, x, y, k, look=1.):                                  # what was inside. It is not saying anything
    y = min(GROUND - 5, y); j = k % 2; f.limb([(x - 2, y + 2), (x - 4 + 5 * j, y + 5)], (1.2, 1.2), HOLE, .3, n=8); f.limb([(x + 2, y + 2), (x + 4 - 5 * j, y + 5)], (1.2, 1.2), HOLE, .3, n=8)
    f.form([(x - 6, y + 2), (x - 6.4, y - 3), (x - 8, y - 8, 1), (x - 3, y - 6.6), (x + 1, y - 9, 1), (x + 3, y - 6.4), (x + 8, y - 7, 1), (x + 6.4, y - 2), (x + 6, y + 2), (x, y + 4)], HOLE, 4, .12, .4)
    for a in (-2.4, 2.8): f.glow(np.where(np.hypot(X - x - a - look, (Y - y + 2) / 1.2) < 1.7, .92, 0), GLOW); f.flat((np.abs(X - x - a - 1.8 * look) < .7) & (np.abs(Y - y + 2) < 1), HOLE[0])
def idle(i):
    t, b, l, l2, l3 = sway(i); d = {7: .25, 8: .6, 17: .55, 18: .2}.get(i, 1. if 9 <= i <= 16 else 0); op = 0 if d < .5 else {12: .15, 16: .8, 17: .5}.get(i, 1.); lk = -1.1 if i < 12 else 1.1 if i < 16 else 0
    return figure(b=(.3 * l, -.5 * b, .004 * l, 1 + .004 * b), hd=(-22 + .4 * l + (.6 if i in (18, 19) else 0), -69 - .6 * b + (1.2 if i == 18 else 0), .04 + .03 * l2 - (.05 if 9 <= i <= 17 else 0)), hot=.62 + .22 * math.sin(tau * 2 * t), door=d, peep=(op, lk), ears=.35 * max(0, l3) + (1. if i in (3, 4, 18) else 0), tail=.8 * l3 + (2 if i in (20, 21) else 0), t=t)
AT = steps(BASE, None, dict(b=(2, 2, .02, 1.), hd=(-20, -64, .12), hot=.7, ears=.6), dict(b=(6, 4, .07, .97), hd=(-13, -59, .30), hot=.85, ears=1.2, tail=2.), dict(b=(10, 0, .17, .95), hd=(-7, -68, .40), feet=((-5, -25), (-14, -29), (22, -17), (13, -17)), hot=1., ears=1.6, tail=3.), dict(b=(-42, -15, -.16, 1.12), hd=(-79, -70, -.62), feet=((-70, -30), (-82, -34), (-10, -28), (-20, -33)), hot=1.1, ears=2., tail=4.), dict(b=(-57, 13, -.13, 1.03), hd=(-101, -43, -.95), feet=((-64, 0), (-76, 0), (-28, 0), (-40, 0)), hot=1.2, ears=-.5, tail=-1.), dict(b=(-55, 14, -.07, .99), hd=(-96, -46, -.62), hot=.8, ears=0., tail=0.),
    dict(b=(-33, -8, .07, 1.03), hd=(-56, -77, .05), feet=((-42, -26), (-52, -28), (-10, -26), (-20, -24)), hot=.65, ears=1., tail=2.), dict(b=(-3, 4, .02, 1.), hd=(-26, -62, .08), feet=BASE['feet'], hot=.6, ears=-.4, tail=-1., col=(0, 0, .012)), dict(b=(0, 1, 0, 1.), hd=(-22, -67.4, .02), ears=.2, tail=.5, col=(0, 0, 0)))
def attack(i):
    f = idle(0) if i == 0 else figure(**AT[i])
    if i == 3: f.smoke([(CX - 16 - 8 * k, GROUND - 52 + 2 * k * k, 2.6 + 1.3 * k, .95) for k in range(3)], STEAM, seed=2)
    if i == 4: lit, lg = f.lit.copy(), f.light.copy(); [sweep(f, CX - 58, GROUND - 38 + 6 * k, 62 - 4 * k, 5.9, 4.3, 3., .9, STEELARC) for k in range(3)]; f.lit[f.solid], f.light[f.solid] = lit[f.solid], lg[f.solid]; dust(f, CX + 16, GROUND - 18, 6, 24, .8, 3)
    if i == 5: f.glow(blast(CX - 132, GROUND - 40, 30, 1.1, 4) * (~f.solid), GLOW); dust(f, CX - 66, GROUND - 1, 11, 58, 1.2, 3); sparks(f, [(CX - 132 + 34 * math.cos(k * .7), GROUND - 40 + 32 * math.sin(k * .7), 1.3) for k in range(9)], GOLD[1:])
    if i == 6: f.glow(blast(CX - 134, GROUND - 42, 31, .4, 6) * (~f.solid), GLOW); dust(f, CX - 66, GROUND - 2, 10, 64, .7, 3)
    if i == 8: dust(f, CX + 4, GROUND - 17, 7, 34, .8, 5)
    return f
CT = steps(BASE, None, dict(b=(1, 2, .01, 1.), hd=(-21, -65, .06), hot=.7, ears=.5), dict(b=(5, -4, .13, .98), hd=(-14, -78, .10), feet=((-9, -26), (-17, -31), (21, -17), (12, -17)), hot=.85, ears=1., tail=1.), dict(b=(7, -7, .22, .97), hd=(-11, -86, .12), feet=((-14, -36), (-24, -42), (22, -17), (13, -17)), hot=1.05, ears=1.6, tail=2.), dict(b=(0, 9, 0., 1.05), hd=(-24, -57, 0.), feet=((-10, -13), (-19, -13), (24, -13), (14, -13)), col=(0, 4, 0), hot=1.3, ears=-1.2, tail=-1.5), dict(b=(0, 7, 0., 1.03), hd=(-23, -60, 0.), ears=-.6, gleam=.05, hot=1.2), dict(gleam=.38), dict(gleam=.70), dict(gleam=1.02, hot=1.), dict(b=(0, 4, 0., 1.01), hd=(-22, -64, .02), feet=((-8, -15), (-17, -15), (22, -15), (13, -15)), col=(0, 2, 0), hot=.8, ears=0., tail=0., gleam=-1.), dict(b=(0, 1, 0, 1.), hd=(-22, -68, .04), feet=BASE['feet'], col=(0, 0, 0), hot=.65), None)
def cast(i):
    if i in (0, 11): return idle(0)
    f = figure(**CT[i])
    if i == 4: dust(f, CX + 2, GROUND - 1, 12, 62, 1.3, 4); f.glow(np.where(~f.solid & (Y < GROUND), np.where(np.abs(np.hypot((X - CX - 2) / 92, (Y - GROUND) / 20) - 1) < .06, .7, 0), 0), GLOW)
    if i == 5: dust(f, CX + 2, GROUND - 2, 11, 70, .8, 4)
    if 4 <= i <= 8:                                                # the snort: two jets, out of the nose and out of every seam
        k = i - 4; q = f.p['hd']
        f.smoke([(CX + q[0] - 5 - (7 + 5 * a) - 3 * k * a * .4, GROUND + q[1] + 19 + 6 * a - 2 * k, max(0, 3 + 2.1 * a - .5 * k), .95) for a in range(5 - k // 2)] + [(CX + q[0] + 60 + 6 * a, GROUND - 52 - 7 * a - 4 * k, max(0, 2.5 + 1.3 * a - .7 * k), .9) for a in range(3)], STEAM, seed=3)
        for n, (x, y) in enumerate(((-38, -21), (15, -22), (-3, 14), (32, -4), (-46, 2))):
            if (n + k) % 3 == 0 and k: x, y = CX + q[0] + x, GROUND + q[1] + y; f.glow(np.maximum(np.where(np.abs(X - x) < .7, 1.1 - np.abs(Y - y) / 6, 0), np.where(np.abs(Y - y) < .7, 1.1 - np.abs(X - x) / 6, 0)), GOLD[1:])
    return f
def ring_out(f, x, y, k):                                           # it sounds like a bell, because it is one
    for n in range(2): d = 50 + 18 * n + 16 * k; e = np.hypot(X - x, (Y - y) * 1.1); a = np.arctan2(Y - y, X - x); f.glow(np.where(~f.solid & (np.abs(e - d) < 1.1) & (np.abs(np.sin(a * 2)) < .75) & (Y < GROUND), .8 - .25 * n - .25 * k, 0), GOLD[1:])
HT = steps(BASE, dict(b=(7, -1, .10, .98), hd=(-9, -73, .34), feet=((-6, -20), (-13, -24), (22, -17), (13, -17)), door=1., peep=(1.2, 0.), hot=1.2, ears=2., tail=3., col=(1, 0, .02)), dict(b=(11, -2, .16, .97), hd=(-3, -76, .46), feet=((-3, -25), (-10, -30), (23, -17), (14, -17)), peep=(1.2, 1.), hot=.4, ears=2.4, tail=4., col=(2, 0, .035)), dict(b=(6, 2, .03, 1.), hd=(-18, -65, -.06), feet=((-7, -17), (-15, -17), (21, -17), (12, -17)), peep=(1., -1.), hot=.7, ears=-.6, tail=-1., col=(0, 0, -.02)), dict(b=(3, 1, .0, 1.), hd=(-22, -68, .10), peep=(.5, 0.), hot=.9, ears=.4, tail=1., col=(0, 0, .01)), dict(b=(1, 0, 0, 1.), hd=(-21, -69, .0), door=.4, hot=.8, ears=0., tail=0., col=(0, 0, 0)), dict(b=(0, 0, 0, 1.), hd=(-22, -69, .05), door=0., hot=.65), None)
def hurt(i):
    f = idle(0) if i == 6 else figure(**HT[i])
    if i in (1, 2, 3): ring_out(f, CX + 2, GROUND - 52, i - 1)
    return f
DT = steps(BASE, dict(HT[0]), dict(HT[1]), dict(b=(4, 1, -.03, 1.), hd=(-20, -66, -.12), feet=((-9, -17), (-17, -17), (21, -17), (12, -17)), door=1., peep=(1.2, -1.), hot=.9, ears=0., tail=0., col=(0, 0, -.015)), dict(b=(3, 1, .03, 1.), hd=(-20, -68, .14), peep=(1.2, 1.), hot=.6, col=(0, 0, .015)), dict(b=(2, 6, .0, 1.02), hd=(-23, -60, -.05), feet=((-10, -17), (-20, -17), (25, -17), (14, -17)), peep=(1., 0.), hot=.4, col=(0, 0, 0), lost=(2, 0, .12)), dict(b=(1, 14, -.03, 1.04), hd=(-26, -48, -.14), feet=((-13, -17), (-23, -17), (29, -17), (19, -17)), peep=(-1., 0.), hot=.22, lost=(9, 5, .7)), dict(b=(0, 20, -.05, 1.06), hd=(-29, -39, -.22), feet=((-17, -17), (-25, -17), (32, -17), (24, -17)), hot=.1, lost=(20, 17, 1.8)), dict(hd=(-30, -36, -.2), b=(0, 21, -.05, 1.06), hot=0., lost=(36, 21, 3.)), dict(lost=(46, 27, 3.9)), dict(lost=(52, 31.4, 4.3)), dict(lost=(54, 31.8, 4.45)))
def death(i):
    f = figure(**DT[min(i, len(DT) - 1)])
    if i in (2, 3): ring_out(f, CX + 2, GROUND - 52, i - 1)
    if i in (5, 6, 7): dust(f, CX + 4, GROUND - 17, 9, 48, 1.1 - .25 * (i - 5), 4)
    if i >= 5:                                                     # it moves out
        k = i - 5; x, y = ((20, -40), (36, -52), (52, -34), (66, -5), (74, -5), (84, -5), (96, -5), (106, -5), (114, -5))[min(8, k)]; k < 9 and tenant(f, CX + x, GROUND + y, k, 1. if k not in (3,) else -1.)
    f.gone = {11: .10, 12: .27, 13: .47, 14: .68, 15: .90, 16: 9}.get(i, 0); return f
CLIPS = dict(idle=(idle, 24), attack=(attack, 10), cast=(cast, 12), hurt=(hurt, 7), death=(death, 17)); STRIKES = dict(attack=[5]); VOICE, LIGHT, BITS = 'bronzebull', GLOW, PATINA
