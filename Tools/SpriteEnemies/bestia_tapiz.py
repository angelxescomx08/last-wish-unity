"""Bestia del Tapiz: whoever wove her had never seen a lion, only been told of one. She is half out of the cloth, and the other half is still flat."""
import kit; CANVAS = (388, 208, 250, 182); kit.canvas(*CANVAS)
from kit import *
FIELD = ramp('30061c', '5c0c26', '94182c', 'c43a36'); NAVY = ramp('0c0e2c', '1c2a62', '2f549e', '5a94d0', 'b0e0ea'); WOOL = ramp('3c1c28', '7c4c40', 'bc8a5c', 'e8c88c', 'fdf0c8'); GOLD = ramp('4e260e', 'b06c18', 'f4bc38', 'fff4b0'); LEAF = ramp('0c2422', '1e4c34', '4c8444', 'a4c468'); TONGUE = ramp('5c0a24', 'cc2c44', 'ff8c84'); WOOD = ramp('1e1016', '54301f', '95602f'); DARK = ramp('0c0614', '241024')
PALETTE = FIELD + NAVY + WOOL + GOLD + LEAF + TONGUE + WOOD + DARK
LIGHT = ramp('a04c0c', 'f0a020', 'ffe070', 'fffbdc', 'ffffff')
TW, TH = 78., 112.
#  c: the four corners of the cloth (top left, top right, bottom right, bottom left); rp: how much it ripples; ch: her chest; hd: her head (place, turn); w: how thick what comes out is (wool stretches)
#  e1, p1, a1: near elbow, paw and where the paw points (pi: at her enemy; pi/2: down on the floor, 0 is flat on it); e2, p2, a2: the far ones; claw: how far the claws are out; out: 1 she is out, 0 she is a picture; loose: the thread with the label
BASE = dict(t=0., x=0., c=((-2., -121.), (76., -115.), (78., -6.), (0., -6.)), rp=2.4, ch=(-20., -47.), hd=(-41., -74., 0.), w=1., e1=(-15., -26.), p1=(-31., 0.), a1=0., e2=(-34., -27.), p2=(-55., 0.), a2=0., claw=.6, jaw=.55, eyes=1., brow=.2, look=0., tng=.4, mane=0., out=1., loose=((-13., -33.), (-9., -22.), (-13., -12.)), tail=0., hare=0., hem=0., stitch=None, needle=None, bits=(), slack=0., roll=0., back=0)
FLOWERS = ((31, 14, 0), (44, 25, 1), (12, 13, 1), (55, 13, 2), (68, 27, 0), (35, 36, 2), (64, 44, 1), (13, 30, 2), (69, 62, 2), (62, 74, 0), (10, 88, 0), (31, 90, 2), (69, 84, 1), (24, 24, 0), (47, 42, 0), (71, 13, 1), (12, 100, 1), (55, 33, 2))
def figure(**kw):
    p = dict(BASE); p.update(kw); f = Fig(); t, rp = p['t'], p['rp']; TL, TR, BR, BL = p['c']; W1 = lambda k, a=1.: a * math.sin(tau * (t - k)); ox = CX + p['x']; G = lambda q: (ox + q[0], min(GROUND + .5, GROUND + q[1])) + tuple(q[2:]); P = lambda *L: [G(q) for q in L]
    def M(U, V):                                                  # the cloth: where each thread of it is now
        u, v = U / TW, V / TH; x = (TL[0] * (1 - u) + TR[0] * u) * (1 - v) + (BL[0] * (1 - u) + BR[0] * u) * v; y = (TL[1] * (1 - u) + TR[1] * u) * (1 - v) + (BL[1] * (1 - u) + BR[1] * u) * v
        z = tau * (v * 1.15 + u * .45 - t); return ox + x + rp * np.sin(z) * v ** .8 + p['roll'] * np.sin(math.pi * v), np.minimum(GROUND + .5, GROUND + y + rp * .55 * np.sin(tau * (u * 1.1 - t + .2)) * v)
    Q = lambda *L: [tuple(float(z) for z in M(q[0], max(0., q[1]))) + tuple(q[2:]) for q in L]
    U, V = np.full((H, W), TW / 2), np.full((H, W), TH / 2); wd = max(18, abs((TR[0] + BR[0] - TL[0] - BL[0]) / 2)); ht = max(14, abs((BL[1] + BR[1] - TL[1] - TR[1]) / 2)); sx = 1 if TR[0] + BR[0] > TL[0] + BL[0] else -1
    for _ in range(9): x, y = M(np.clip(U, -12, TW + 12), np.clip(V, .01, TH + 14)); U = np.clip(U + sx * (X - x) * TW / wd * .9, -30, TW + 30); V = np.clip(V + (Y - y) * TH / ht * .9, -30, TH + 40)
    edge = [(a, 0) for a in np.linspace(0, TW, 14)] + [(TW, a) for a in np.linspace(0, TH, 22)] + [(a, TH) for a in np.linspace(TW, 0, 14)] + [(0, a) for a in np.linspace(TH, 0, 22)]
    # fringe, rod, and the cloth with everything somebody wove into it
    for k in range(20): a = (k + .5) * TW / 20; x, y = Q((a, TH - 1))[0]; h = 6.4 + (k * 5 % 3); f.limb([(x, y), (x + W1(k * .05, .8) + p['hem'] * .5, min(GROUND, y + h * .55)), (x + W1(k * .05 + .1, 1.4) + p['hem'], min(GROUND + .2, y + h))], (1.7, 1.5, 1.), GOLD, -.10 + .14 * (k % 2), n=12, line=GOLD[0])
    cl = poly(Q(*edge)) & (Y < GROUND + .4); fold = .52 + .20 * np.cos(tau * (V / TH * 1.15 + U / TW * .45 - t)) * min(1.4, rp / 2.4) * np.clip(V / TH, .2, 1) + .07 * np.sin(U * .42) - .10 * np.clip(U / TW, 0, 1); weave = np.where((np.floor(U) + np.floor(V)) % 2 == 0, .055, -.055); f.part(cl, FIELD, fold + weave * .8 + .07, .2)
    bd = np.minimum(np.minimum(U, TW - U), np.minimum(V, TH - V)); b = cl & (bd < 7.4); f.ink(b, NAVY, fold - .06 + weave, .2); f.ink(cl & (bd < 1.2), GOLD, fold + .1, .3); f.ink(cl & (bd > 6.4) & (bd < 7.6), GOLD, fold + .1, .3)
    side = np.where((U < 7.4) | (U > TW - 7.4), V, U); zz = np.abs((side + 3) % 9 - 4.5) + np.abs(bd - 3.9) * 1.5; f.ink(b & (zz < 2.5) & (bd > 1.4) & (bd < 6.3), GOLD, fold + .12, .3); f.flat(b & (zz < .9) & (bd > 1.4) & (bd < 6.3), FIELD[2])
    isl = cl & (bd > 7.6) & (((U - 40) / 35) ** 2 + ((V - 100) / (9 + 1.6 * np.sin(U * .8))) ** 2 < 1); f.ink(isl, LEAF, fold - .04 + weave * 2, .3); f.flat(cl & (bd > 7.6) & ~isl & grow(isl), LEAF[0])
    for a, b_, k in FLOWERS:
        d = np.abs(U - a) + np.abs(V - b_); s1 = cl & (d < 2.7); f.flat(cl & (np.abs(U - a - .4) < .6) & (V > b_) & (V < b_ + 6), LEAF[2]); f.flat(cl & (np.abs(np.abs(U - a - .4) - 1.5) + np.abs(V - b_ - 4.4) < 1.2), LEAF[2]); f.flat(s1, (WOOL[4], GOLD[2], NAVY[3])[k]); f.flat(cl & (d < 1.), (GOLD[1], TONGUE[1], WOOL[4])[k])
    ln = DARK[1]
    def woven(L, r, v, inside=True): m = ring(Q(*L)) & cl; f.part(m, r, v + weave * 1.4, .2, line=ln); return m
    # the hare: it has seen her go out, and it does not want her back
    hz = p['hare']; hx_, hy_ = 65., 93. - abs(hz) * 3; woven([(hx_ - 5, hy_ + 3), (hx_ - 3, hy_ - 3), (hx_ + 3, hy_ - 4), (hx_ + 6, hy_ + 1), (hx_ + 5, hy_ + 4)], WOOL, .92); woven([(hx_ - 8, hy_ - 5), (hx_ - 5, hy_ - 9), (hx_ - 1, hy_ - 7), (hx_ - 1, hy_ - 3), (hx_ - 6, hy_ - 2)], WOOL, .95)
    for a in (0, 2.6): woven([(hx_ - 4 + a, hy_ - 7), (hx_ - 4.4 + a + hz * 2, hy_ - 14), (hx_ - 2 + a + hz * 2, hy_ - 14.4), (hx_ - 2 + a, hy_ - 7)], WOOL, .9)
    q = Q((hx_ - 5, hy_ - 5.6))[0]; f.flat((np.hypot(X - q[0], Y - q[1]) < 1.1) & cl, DARK[0])
    # her hindquarters, that have not come out yet: flat, as they were made
    tl = p['tail']; TL_ = [(57, 58), (66, 52 + tl), (68, 38 + 2 * tl), (59, 28 - 2 * tl), (62, 17 - tl)]; q_ = [curve(TL_, a) for a in np.linspace(0, 1, 16)]; f.part(tube(Q(*[tuple(z) for z in q_]), (2.6, 2.2), 60)[0] & cl, WOOL, .62 + weave, .2, line=ln)
    a, b_ = TL_[-1]; woven([(a - 3, b_ + 3), (a - 7, b_ - 2), (a - 3, b_ - 9, 1), (a, b_ - 4), (a + 6, b_ - 8, 1), (a + 5, b_ + 1), (a + 1, b_ + 4)], NAVY, .62)
    woven([(44, 66), (53, 70), (52, 82), (57, 90), (56, 97), (46, 97), (46, 92), (42, 82)], WOOL, .44); woven([(14, 46), (34, 44), (52, 47), (61, 56), (60, 72), (50, 80), (34, 74), (14, 76)], WOOL, .60)
    m = woven([(38, 58), (50, 55), (58, 63), (55, 75), (47, 82), (47, 92), (45, 99), (33, 99), (33, 95), (38, 90), (38, 80), (35, 70)], WOOL, .70)
    for k in (0, 3.4, 6.8): f.stroke(Q((34 + k, 99), (34 + k, 95.6)), ln, .5, inside=cl)
    for L in (((40, 62), (46, 60), (52, 65), (52, 72)), ((42, 66), (47, 65), (49, 70)), ((22, 50), (30, 49), (40, 50)), ((24, 70), (30, 71), (36, 70))): f.stroke(Q(*L), WOOL[1], .7, inside=cl)
    if p['out'] < .5: flatfront(f, Q, woven, cl, p, ln)
    R0, R1 = Q((0, 0))[0], Q((TW, 0))[0]; z = math.atan2(R1[1] - R0[1], R1[0] - R0[0]); c, s = math.cos(z), math.sin(z); a, b_ = (R0[0] - 8 * c, R0[1] - 8 * s), (R1[0] + 8 * c, R1[1] + 8 * s)
    for k in range(8): x, y = Q(((k + .5) * TW / 8, 1))[0]; f.slab([(x - 2.6, y - 6), (x + 2.6, y - 6), (x + 2.8, y + 2.4), (x - 2.8, y + 2.4)], NAVY, .55)
    f.limb([a, b_], (2.5, 2.5), WOOD, .16, n=60); 
    for k in range(8): x, y = Q(((k + .5) * TW / 8, 1))[0]; f.slab([(x - 2.4, y - 3.4), (x + 2.4, y - 3.4), (x + 2.6, y + 2.4), (x - 2.6, y + 2.4)], NAVY, .62 - .1 * (k % 2)) if k % 1 == 0 else None
    for q, k in ((a, -1), (b_, 1)): f.orb(q[0], q[1], 4., 4., GOLD, .1); f.orb(q[0] + 4.4 * k * c, q[1] + 4.4 * k * s, 2.2, 2.2, GOLD, .2)
    # the cord it hung from, and what was left of the nail
    x, y = b_; L = [(x, y + 2), (x + 3 + W1(.2, 1), y + 10), (x + 2 + W1(.3, 2), y + 20), (x + 4 + W1(.4, 3), y + 28)]; f.limb(L, (1.1, 1.), GOLD, -.1, n=30); x, y = L[-1]; f.form([(x - 5, y), (x - 1, y - 3), (x + 5, y - 1), (x + 4, y + 5), (x - 3, y + 5)], WOOL, 3, -.1, .2); f.limb([(x + 1, y + 2), (x + 3, y + 10)], (1.2, .8), NAVY, .2, n=10)
    x, y = a; L = [(x, y + 2), (x - 2 + W1(.25, 1), y + 8), (x - 1 + W1(.35, 2), y + 14)]; f.limb(L, (1.1, 1.), GOLD, -.1, n=20); x, y = L[-1]; f.form([(x - 2, y - 1), (x + 2, y - 1), (x + 3 + W1(.4, .6), y + 8), (x - 3 + W1(.4, .6), y + 8)], GOLD, 2, .05)
    if p['out'] >= .5: beast(f, p, Q, G, P, cl, W1)
    if p['stitch']: sewing(f, M, *p['stitch'])
    if p['needle']:
        x, y, a = p['needle']; x += ox; y += GROUND; c, s = math.cos(a), math.sin(a); L = [(x + c * 14, y + s * 14), (x + c * 26 - s * 7, y + s * 26 + c * 7), (x + c * 40 + s * 3, y + s * 40 - c * 3), (x + c * 52 - s * 9, y + s * 52 + c * 9)]; f.limb(L, (1., 1.1, .8), TONGUE, .3, n=40, line=DARK[1]); f.form([(x - c * 16, y - s * 16, 1), (x + c * 8 - s * 2.6, y + s * 8 + c * 2.6), (x + c * 16 - s * 2, y + s * 16 + c * 2), (x + c * 18, y + s * 18), (x + c * 16 + s * 2, y + s * 16 - c * 2), (x + c * 8 + s * 2.6, y + s * 8 - c * 2.6)], GOLD, 2, .24, line=GOLD[0]); f.flat(tube([(x + c * 11, y + s * 11), (x + c * 15, y + s * 15)], (.9, .9), 8)[0], DARK[0]); f.glow(np.clip(1.2 - np.hypot(X - x + c * 16, Y - y + s * 16) / 6, 0, 1) * (~f.solid), LIGHT)
    for x, y, z, k in p['bits']: x, y = CX + x, min(GROUND - 1, GROUND + y); f.limb([(x - 5 * math.cos(z), y - 5 * math.sin(z)), (x + 2 * math.sin(z), y - 2 * math.cos(z)), (x + 5 * math.cos(z), min(GROUND, y + 5 * math.sin(z)))], (.9, 1.1, .8), (GOLD, WOOL, NAVY, FIELD)[k % 4], .2, n=14)
    f.p = p; return f
def flatfront(f, Q, woven, cl, p, ln):                             # the rest of her, as she was in the picture: badly drawn and very proud
    woven([(10, 66), (9, 82), (8.4, 95), (8, 100), (17, 100), (16, 88), (20, 76)], WOOL, .44); woven([(36, 46), (22, 42), (12, 52), (10, 66), (18, 78), (36, 75)], WOOL, .62); woven([(20, 66), (18, 82), (17, 95), (15, 101), (27, 101), (26, 90), (30, 74)], WOOL, .72)
    for k in (0, 3.2, 6.4): f.stroke(Q((17.6 + k, 101), (17.6 + k, 97.4)), ln, .5, inside=cl)
    woven([(22 + (17 if k % 2 else 11.6) * math.cos(k * tau / 22) * 1.02, 36 + (19 if k % 2 else 13) * math.sin(k * tau / 22)) + ((1,) if k % 2 else ()) for k in range(22)], NAVY, .56); m = woven([(13, 26), (20, 23), (27, 26), (29, 36), (25, 45), (18, 48), (12, 44), (10, 35)], WOOL, .80)
    for a in (12, 26): woven([(a - 2.6, 25), (a - 2.6, 20), (a + 2.6, 20), (a + 2.6, 25)], WOOL, .6)
    for a in (14.6, 22.8):
        q = Q((a, 32.6))[0]; f.flat((np.hypot((X - q[0]) / 3.3, (Y - q[1]) / 2.7) < 1) & m, DARK[0]); f.glow(np.where((np.hypot((X - q[0]) / 2.7, (Y - q[1]) / 2.1) < 1) & m, .8 * p['eyes'], 0), LIGHT); f.flat((np.hypot(X - q[0] + 1, Y - q[1]) < 1.1) & m, DARK[0])
    f.stroke(Q((11.6, 29), (15, 27.6), (17.4, 29.6)), NAVY[1], .8, inside=m); f.stroke(Q((20.4, 29.6), (23, 27.6), (27, 29)), NAVY[1], .8, inside=m); woven([(16.6, 36), (20.4, 36), (18.6, 39.6)], TONGUE, .5); f.stroke(Q((11.6, 39), (15, 42), (18.6, 40), (22, 42), (26.4, 39)), GOLD[1], .9, inside=m); woven([(16, 43), (21, 43), (20, 49), (16.6, 49)], TONGUE, .6)
OUTLINE = ((22, 17), (8, 24), (6, 40), (9, 56), (8, 80), (8, 101), (27, 101), (30, 80), (38, 82), (33, 99), (47, 99), (56, 78), (61, 60), (50, 47), (38, 44), (40, 34), (34, 20), (22, 17))
def sewing(f, M, a, k):                                            # stitches of light that go round her, and a needle nobody is holding
    n = 150; P_ = [curve(OUTLINE, j / n) for j in range(n)]; hot = np.zeros((H, W))
    for j, q in enumerate(P_):
        if (j // 3 + int(a * 30)) % 2 or (j / n - a) % 1 < .3 * (1 - k): continue
        x, y = M(q[0], q[1]); b = slice(max(0, int(y) - 4), int(y) + 5), slice(max(0, int(x) - 4), int(x) + 5); hot[b] = np.maximum(hot[b], np.clip(1.35 - np.hypot(X[b] - x, Y[b] - y) / 1.5, 0, 1) * k)
    f.glow(hot, LIGHT)
def beast(f, p, Q, G, P, cl, W1):
    t, w = p['t'], p['w']; hatch = np.where((X.astype(int) + 2 * Y.astype(int)) % 5 < 2, .07, -.04); wool = lambda q, d: hatch + .10 * (noise(X * .5, Y * .5, 8) - .5)
    root = Q((26, 60))[0]; C = G(p['ch'])
    # the slit she is leaving by: torn above and below her
    for L in (((1, 47), (3, 40), (8, 43), (12, 37), (17, 42), (22, 38), (25, 43), (33, 44), (28, 50), (14, 52)), ((1, 74), (3, 82), (9, 78), (13, 85), (18, 79), (23, 84), (26, 78), (33, 76), (28, 70), (14, 68))): m = poly(Q(*L)) & (Y < GROUND + .4) & cl; f.part(m, DARK, .2, line=DARK[0])
    for k in range(6): a = 5 + k * 4.4; f.stroke(Q((a, 37), (a + 1, 46)), WOOL[2] if k % 2 else GOLD[2], .5, inside=cl); f.stroke(Q((a, 74), (a + 1, 84)), WOOL[2] if k % 2 else FIELD[3], .5, inside=cl)
    # far foreleg
    def leg(S, e, q, ang, lo):
        A, E_, W2 = S, G(e), G(q); c, s = math.cos(ang), math.sin(ang); B = (W2[0] + (0 if ang == 0 else 0), W2[1] - 5 * (1 - min(1, abs(ang)))); f.limb([A, ((A[0] + E_[0]) / 2 + 2, (A[1] + E_[1]) / 2), E_, ((E_[0] + B[0]) / 2 + 1, (E_[1] + B[1]) / 2), B], (11 * w, 9.6 * w, 7., 6., 6.6), WOOL, lo, wool, n=60)
        for k in range(3): x, y = E_[0] + 4 - k, E_[1] - 4 + k * 5; f.form([(x - 1, y - 3), (x + 5, y - 2), (x + 10, y + 2 + k, 1), (x + 4, y + 3), (x - 1, y + 3)], NAVY, 2, lo + .06)
        # paw: four fat toes and claws of gold thread
        T = lambda a, b: (B[0] + a * c + b * s, min(GROUND + .5, B[1] - a * s + b * c)); z = p['claw']                  # a: forwards (to the left when ang = pi)
        fw = -1 if ang == 0 else 1; T = (lambda a, b: (B[0] - a, min(GROUND + .5, B[1] + b))) if ang == 0 else T
        for k in range(4): b_ = -5 + k * 3.3; x, y = T(10.4 - .5 * abs(k - 1.5), b_ + (1.2 if ang == 0 else 0)); tp, d = T(10.4 + 4 + 7 * z, b_ + 3 * (1 + z) + .4 * k), T(9, b_ - 2.2); d2 = T(10, b_ + 2.4); ang or f.form([d, ((d[0] + tp[0]) / 2, (d[1] + tp[1]) / 2 - 1.6), tp + (1,), d2], GOLD, 2, .16 + lo, line=GOLD[0])
        for k in range(4 if ang else 0): u = -4.6 + k * 3.3; f.form([T(9.6, u - 2.3), T(13.5 + 3 * z, u * (1 + .25 * z) - 1.9), T(17.4 + 6.4 * z, u * (1 + .55 * z) + 2.4 * z) + (1,), T(13. + 2.4 * z, u * (1 + .2 * z) + 2.2), T(9.6, u + 2.3)], GOLD, 2, .18 + lo, line=GOLD[0])
        f.form([T(-6, -5.5), T(2, -8.4), T(9, -7), T(12.4, -2), T(11.4, 4), T(3, 6), T(-6, 5)], WOOL, 5, lo + .08, add=hatch)
        for k in (-3.4, -.2, 3.): a, b_ = T(12, k), T(6.6, k - .6); f.stroke([a, b_], WOOL[0], .7)
        return B
    leg((C[0] - 8, C[1] + 6), p['e2'], p['p2'], p['a2'], -.20)
    # what comes out of the cloth, stretched like the wool it is, and the threads that will not let go
    md = ((root[0] + C[0]) / 2, (root[1] + C[1]) / 2 - 3 + p['slack']); L = [root, md, C]; dx, dy = C[0] - root[0], C[1] - root[1]; far = math.hypot(dx, dy)
    old = f.rgb.copy(), f.solid.copy(); m, v, q, d = tube(L, (15.6, 17. * w, 18.6 * w), 60); bx = root[0] - 5; teeth = 4 * np.abs((Y - root[1]) * .31 % 2 - 1); g = m & (X < bx + teeth + 2 * np.sin(Y * 1.7)); f.part(g, WOOL, v + .02 + wool(q, d), line=WOOL[0]); e = grow(g) & ~g & cl & (X > bx - 2) & old[1]; f.rgb[e] = old[0][e]
    for k in range(9):                                            # the threads that go from one half to the other
        a = -13 + 26 * k / 8; x, y = bx + 2 + 3 * math.sin(k * 2.1), root[1] + a; l = 7 + 5 * ((k * 5) % 3) / 2; f.stroke([(x - l, y + W1(k * .11, .7)), (x, y - .6), (x + l * .8, y)], (GOLD[2], WOOL[4], WOOL[1], NAVY[3])[k % 4], .6)
    for k, (a, b_, u, v_) in enumerate(((-12, -15, -5, -23), (-4, -16, 5, -24), (4, -15, 12, -20), (-10, 15, -4, 23), (2, 15, 8, 21))): f.limb([(bx + a, root[1] + b_), (bx + (a + u) / 2 + 2, root[1] + (b_ + v_) / 2), (bx + u + W1(k * .13, 1.6), root[1] + v_ + W1(k * .13 + .1, 1.2))], (1.1, 1., .7), (GOLD, WOOL, NAVY, FIELD, GOLD)[k], .2, n=20, line=DARK[1])
    # the patch of the last time
    g = curve(L, .40 if far < 70 else .5); g = (g[0], g[1] - 5 * w); T = about((0, 0), .12); pt = [(g[0] + T(q)[0] * max(.7, w), g[1] + 3 + T(q)[1] * w) for q in ((-6, -7), (7, -6), (8, 7), (-6, 8))]; m = f.form([z + (1,) for z in pt], LEAF, 3, .16); f.flat(m & (((X - g[0]).astype(int) % 4 == 0) | ((Y - g[1]).astype(int) % 4 == 0)), LEAF[1])
    for k in range(4):
        a, b_ = pt[k], pt[(k + 1) % 4]
        for u in (.16, .5, .84): x, y = a[0] + (b_[0] - a[0]) * u, a[1] + (b_[1] - a[1]) * u; o = ((a[1] - b_[1]) * .17, (b_[0] - a[0]) * .17); f.stroke([(x - o[0], y - o[1]), (x + o[0], y + o[1])], WOOL[4], .5)
    # the thread that must not be pulled
    if p['loose']:
        B = P(*p['loose']); f.limb(B, (1., 1.), TONGUE, .3, n=130, line=DARK[1]); x, y = B[-1]; z = W1(.3, .2); T = about((0, 0), z); g = [(x + T(q)[0], min(GROUND + .4, y + T(q)[1])) for q in ((-5, 0), (0, -3), (5, 0), (5, 9), (-5, 9))]; m = f.slab(g, WOOL, .95, line=DARK[0]); q = T((0, 1)); f.flat((np.hypot(X - x - q[0], Y - y - q[1]) < 1.) & m, DARK[0]); a, b_ = T((0, 3)), T((0, 5.4)); f.stroke([(x + a[0], y + a[1]), (x + b_[0], y + b_[1])], TONGUE[1], .7, inside=m); q = T((0, 7.4)); f.flat((np.hypot(X - x - q[0], Y - y - q[1]) < .8) & m, TONGUE[1])
    near = lambda: leg((C[0] + 3, C[1] + 5), p['e1'], p['p1'], p['a1'], .05)
    if p['a1'] == 0 or p['back']: near()
    head(f, p, G, hatch, W1)
    if p['a1'] != 0 and not p['back']: near()
def head(f, p, G, hatch, W1):
    hx_, hy_, r = p['hd']; o = G((hx_, hy_)); T = about((0, 0), r); K = lambda *L: [(o[0] + T(q)[0], min(GROUND + .5, o[1] + T(q)[1])) + tuple(q[2:]) for q in L]; mn = p['mane']; j = p['jaw'] * 11
    # mane: tongues of blue wool, as in a coat of arms, the back ones first
    for rad, ln_, n, lo, ph, cx, cy in ((19, 17, 13, -.14, 0., 8, 1), (13, 14, 11, .08, .3, 6, 1)):
        for k in range(n):
            a = -2.55 + (k + ph) * 5.0 / (n - 1) + .04; z = a + .30 * math.sin(tau * (p['t'] - k * .09)) * (.35 + mn) + .34; b = (cx + math.cos(a) * rad, cy + math.sin(a) * rad * 1.05); nx, ny = -math.sin(a), math.cos(a); L_ = ln_ * (1 + .16 * math.sin(k * 2.3)) * (1 + .3 * mn); tp = (b[0] + math.cos(z) * L_, b[1] + math.sin(z) * L_); md = (b[0] + math.cos(a - .1) * L_ * .55, b[1] + math.sin(a - .1) * L_ * .55)
            f.form(K((b[0] - math.cos(a) * 7 - nx * 5, b[1] - math.sin(a) * 7 - ny * 5), (b[0] - nx * 6, b[1] - ny * 6), (md[0] - nx * 4.6, md[1] - ny * 4.6), tp + (1,), (md[0] + nx * 3, md[1] + ny * 3), (b[0] + nx * 6, b[1] + ny * 6), (b[0] - math.cos(a) * 7 + nx * 5, b[1] - math.sin(a) * 7 + ny * 5)), NAVY, 4, lo + .06, add=hatch); f.stroke(K(b, md, ((md[0] + tp[0]) / 2, (md[1] + tp[1]) / 2)), GOLD[2] if k % 3 == 0 else NAVY[1], .6)
    for x, y in ((4, -17), (-11, -17)): f.form(K((x - 5, y + 4), (x - 5, y - 4), (x, y - 7), (x + 5, y - 4), (x + 5, y + 4)), WOOL, 3, -.05 + .1 * (x < 0), add=hatch); f.form(K((x - 2.4, y + 3), (x - 2.4, y - 2), (x, y - 3.6), (x + 2.4, y - 2), (x + 2.4, y + 3)), TONGUE, 2, 0.)
    # jaw, tongue
    f.form(K((-13, 6), (-13, 12 + j * .9), (-6, 17 + j), (3, 16 + j * .9), (9, 7)), WOOL, 5, -.06, add=hatch); f.flat(ring(K((-14, 5), (-13, 9 + j * .8), (-6, 11.6 + j * .9), (3, 10 + j * .8), (7, 4))), DARK[0])
    if j > 1: f.teeth(K((-11, 10 + j * .85))[0], K((1.6, 10.6 + j * .8))[0], 5, -2.6, WOOL, .9, 1.)
    tg = p['tng']
    if tg > .05: f.form(K((-2, 8 + j * .5), (-9, 9 + j * .6), (-14 - 2 * tg, 11 + j * .7 + 3 * tg), (-19 - 4 * tg, 9 + j * .6 + 2 * tg, 1), (-18 - 3 * tg, 16 + j * .7 + 6 * tg), (-10, 14.4 + j * .8 + 3 * tg), (-2, 12.6 + j * .7)), TONGUE, 3, .14); f.stroke(K((-4, 10.4 + j * .6), (-11, 11.8 + j * .7), (-16 - 2 * tg, 13 + j * .7 + 3 * tg)), TONGUE[0], .6)
    # the face: a man's, more or less, on a lion, more or less
    m = f.form(K((-13, -13), (-4, -18), (6, -15.6), (12, -6), (11, 4), (5, 9), (-3, 9.4), (-9, 8.6), (-15, 7), (-17.4, 0), (-16, -7)), WOOL, 7, .10, add=hatch)
    q = K((5.6, 1.6))[0]; f.flat((np.hypot(X - q[0], Y - q[1]) < 3.) & m & CHECK, TONGUE[2]); f.flat((np.hypot(X - q[0], Y - q[1]) < 1.8) & m, TONGUE[2])
    if j > 1: f.teeth(K((-14, 7.4))[0], K((4, 8.6))[0], 6, 2.8, WOOL, .96, 1.)
    for a in (-13.4, 1.6): f.slab(K((a - 1.6, 7), (a + 1.6, 7.2), (a, 12.6)), WOOL, .95)
    for x, w, k in ((-11.4, 4.2, 1), (1.4, 5.2, 0)):              # almond eyes with a lid drawn twice
        q = K((x, -4.6))[0]; e = p['eyes']; b = 2 * p['brow']; g = ring(K((x - w, -4), (x - w * .4, -8.4 + (1 - min(1, e)) * 2), (x + w * .5, -8 + (1 - min(1, e)) * 2), (x + w + .8, -4.4), (x + w * .4, -1.4), (x - w * .5, -1.4))); f.flat(grow(g) & m, DARK[0] if e > .12 else WOOL[2])
        if e > .12: f.flat(g & m, DARK[1]); f.glow(np.where(g & m & (np.abs(Y - q[1]) < 4.6 * e), np.clip(1.2 - np.hypot((X - q[0] + 1 - p['look']) / (w * 1.25), (Y - q[1]) / 5.), .2, 1), 0), LIGHT); f.flat((np.hypot(X - q[0] + 1.4 - p['look'], (Y - q[1]) / 1.3) < 1.35) & g & m, DARK[0])
        else: f.stroke(K((x - w, -4.6), (x, -2.4), (x + w, -4.6)), DARK[0], .9, inside=m)
        i = -1 if k else 1; f.limb(K((x - w - 1.6 if k else x + w + 2.6, -10.6 - b * .3), (x, -12.4 + b * .2), ((x + w) if k else (x - w), -9.4 + b)), (1., 1.7, 1.5), NAVY, .02, n=16)
    f.form(K((-7.4, -7), (-3.6, -6.4), (-3.4, 0), (-3.6, 4.4), (-8, 5.8), (-12.6, 4.6), (-12, 1.6), (-8.4, -1)), WOOL, 3, .20, add=hatch); f.form(K((-13.4, 1.4), (-8, .2), (-3.4, 1.8), (-5, 5), (-8.6, 6.4), (-12.4, 4.8)), TONGUE, 2, -.06)
    for k in (0, 1): f.stroke(K((-6 + k * 4, 6.6), (2 + k * 3, 5.4), (8 + k * 3, 2.4 - k)), WOOL[1], .6, inside=m)
    for a, s in ((-14.8, -1), (9.6, 1)): f.limb(K((-8 + 2 * s, 6.6), (a - 1.4 * s, 8.4), (a + 2.6 * s, 6), (a + 2 * s, 2.4), (a - .6 * s, 3.4)), (1.4, 1.7, 1.4, 1.2, .8), GOLD, .10, n=36)
def cloth(tl=(0, 0), tr=(0, 0), br=(0, 0), bl=(0, 0)): return tuple((a + u, b + v) for (a, b), (u, v) in zip(BASE['c'], (tl, tr, br, bl)))
HOP = {8: .5, 9: 1., 10: .4, 11: 0., 12: .8, 13: .3}
def idle(i):                                                       # what is out breathes, what is not only ripples; the hare hops, and she has not given up on the hare
    t, b, l, l2, l3 = sway(i); lk = 3.4 if 8 <= i <= 14 else 1.4 if i in (7, 15) else 0
    return figure(t=t, rp=2.4 + .3 * b, ch=(-20 - .5 * l, -47 - 1.3 * b), hd=(-41 - .8 * l2, -74 - 1.9 * b, .03 * l2 + (.04 if lk > 2 else 0)), w=1 + .015 * b, e1=(-15 - .3 * l, -26 - .6 * b), e2=(-34 - .3 * l, -27 - .6 * b), jaw=.55 + .10 * b, tng=.4 + .3 * max(0, l3), mane=.35 + .35 * l2, eyes={18: .5, 19: .1, 20: .6}.get(i, 1.), look=lk, brow=.2 + .3 * (lk > 2), tail=2.4 * l2, hare=HOP.get(i, 0), hem=1.2 * l3, claw=.6 + .25 * max(0, l), loose=((-13, -33 - b), (-9 + 1.2 * l2, -22), (-13 + 2.4 * l3, -12 + .5 * l2)))
AT = steps(BASE, None, dict(t=.08, ch=(-11, -46), hd=(-29, -74, .08), e1=(-10, -28), p1=(-24, -7), a1=2.9, e2=(-28, -26), p2=(-50, 0), jaw=.3, tng=.1, brow=.7, claw=.9, c=cloth((5, 1), (6, 1), (2, 0), (1, 0)), rp=3., tail=2, mane=.2), dict(t=.16, ch=(-3, -43), hd=(-19, -70, .15), w=1.05, e1=(8, -58), p1=(2, -86), a1=2.1, e2=(-22, -24), p2=(-44, 0), jaw=.2, brow=1.1, claw=1.1, c=cloth((9, 2), (11, 3), (4, 0), (3, 0)), roll=5, loose=((4, -30), (12, -22), (20, -14))), dict(t=.22, ch=(1, -40), hd=(-14, -65, .20), e1=(17, -60), p1=(17, -93), a1=1.8, claw=1.4, brow=1.4, eyes=1.15, c=cloth((12, 3), (15, 4), (5, 0), (4, 0)), roll=9, tail=5, loose=((8, -28), (18, -24), (28, -20))),
    dict(t=.34, ch=(-45, -58), hd=(-66, -84, -.12), w=.90, back=1, e1=(-34, -96), p1=(-58, -124), a1=2.6, e2=(-60, -36), p2=(-80, -14), a2=3.3, jaw=.9, tng=.9, mane=1.4, claw=1.6, c=cloth((-14, -2), (-10, 0), (2, -2), (-3, -3)), roll=-10, rp=4.5, hem=5, loose=((-36, -42), (-20, -40), (-6, -46))), dict(t=.42, ch=(-61, -45), hd=(-80, -69, -.18), w=.86, back=0, e1=(-86, -42), p1=(-113, -26), a1=3.75, e2=(-74, -24), p2=(-96, 0), a2=0., jaw=1.15, tng=1.2, mane=.6, claw=1.5, c=cloth((-20, 0), (-15, 1), (0, -4), (-7, -2)), roll=-13, hem=7, loose=((-52, -30), (-36, -26), (-22, -34))), dict(t=.5, hd=(-79, -67, -.15), p1=(-109, -18), a1=3.7, jaw=.9, tng=.9, c=cloth((-16, 0), (-12, 1), (0, -2), (-6, -1)), roll=-7, hem=2, mane=.2),
    dict(t=.62, ch=(-44, -47), hd=(-64, -74, -.06), w=.92, e1=(-44, -28), p1=(-62, -5), a1=3.2, e2=(-58, -27), p2=(-80, 0), jaw=.6, tng=.5, claw=.8, brow=.6, eyes=1., c=cloth((-7, 0), (-5, 0), (0, 0), (-2, 0)), roll=3, hem=-3, rp=3.6, loose=((-37, -33), (-30, -22), (-33, -12))), dict(t=.76, ch=(-29, -47), hd=(-49, -74, -.02), w=.97, e1=(-25, -26), p1=(-42, 0), a1=0., e2=(-42, -27), p2=(-64, -4), a2=3.1, c=cloth((-2, 0), (-1, 0), (0, 0), (0, 0)), roll=2, hem=-1, rp=2.8, brow=.3, claw=.6, loose=((-22, -33), (-19, -22), (-24, -12))), dict(t=.92, ch=(-21, -47), hd=(-42, -74, 0.), w=1., e1=BASE['e1'], p1=(-32, 0), e2=BASE['e2'], p2=BASE['p2'], a2=0., c=BASE['c'], roll=0, hem=0, rp=2.4, tail=0, brow=.2, jaw=.55, tng=.4, loose=BASE['loose'], mane=.1))
def rake(f, cx, cy, r, a0, a1, k, w=2.6):                          # four claws, four golden threads
    old = f.lit.copy(), f.light.copy()
    for j in range(4): sweep(f, cx - 2 * j, cy + 6 * j, r - 5.5 * j, a0 - .05 * j, a1 + .04 * j, w, k, LIGHT)
    q = f.solid; f.lit[q] = old[0][q]; f.light[q] = old[1][q]
def attack(i):
    if i == 0: return idle(0)
    f = figure(**AT[i])
    if i == 4: rake(f, CX - 40, GROUND - 64, 66, 5.4, 4.1, .9)
    if i == 5: rake(f, CX - 62, GROUND - 58, 74, 4.6, 2.75, 1.); f.glow(blast(CX - 128, GROUND - 18, 22, 1.1, 4) * (~f.solid), LIGHT); dust(f, CX - 100, GROUND - 1, 7, 24, .9, 3)
    if i == 6: rake(f, CX - 62, GROUND - 56, 76, 3.8, 2.7, .55, 2.); f.glow(blast(CX - 129, GROUND - 18, 24, .5, 5) * (~f.solid), LIGHT); dust(f, CX - 100, GROUND - 2, 7, 30, .6, 3)
    return f
IN_ = dict(out=0., rp=4.6, loose=BASE['loose'])
CT = steps(BASE, None, dict(t=.08, ch=(-13, -48), hd=(-32, -77, .06), p1=(-25, 0), p2=(-46, 0), e1=(-9, -27), e2=(-27, -28), jaw=.3, tng=.1, brow=-.4, look=2.), dict(t=.16, ch=(-3, -52), hd=(-19, -82, .12), w=.96, e1=(0, -32), p1=(-12, -8), a1=3.2, e2=(-16, -34), p2=(-30, -6), a2=3.2, jaw=.1, tng=0., rp=3.4, eyes=.8, c=cloth((2, 0), (3, 0)), loose=((4, -36), (6, -24), (0, -14))), dict(t=.24, ch=(10, -56), hd=(-4, -82, .16), w=.92, e1=(10, -42), p1=(0, -22), a1=2.9, e2=(-4, -44), p2=(-14, -26), a2=2.9, eyes=.5, rp=4.4, roll=6, loose=None), dict(IN_, t=.34, roll=9, eyes=.6, look=0., stitch=(.10, .6), needle=(-12, -100, .4)), dict(t=.44, roll=-3, eyes=1., stitch=(.35, .9), needle=(-14, -44, -.5), hare=.4), dict(t=.54, roll=2, stitch=(.60, 1.), needle=(48, -14, -1.9)), dict(t=.64, roll=-1, stitch=(.85, 1.), needle=(82, -66, 2.6), hare=.8),
    dict(t=.74, roll=-8, rp=5.4, eyes=1.2, stitch=(1.10, .7), needle=(46, -112, 2.1), hare=.2), dict(BASE, t=.84, ch=(-30, -52), hd=(-54, -82, -.10), w=.96, e1=(-28, -34), p1=(-47, -16), a1=2.8, e2=(-48, -36), p2=(-70, -20), a2=2.8, claw=1.2, jaw=1., tng=1., brow=.8, mane=1.2, roll=-7, rp=4., c=cloth((-6, 0), (-4, 0)), hem=3), dict(t=.93, ch=(-23, -46), hd=(-44, -73, -.03), w=1., e1=(-17, -25), p1=(-33, 0), a1=0., e2=(-36, -26), p2=(-57, 0), a2=0., claw=.7, jaw=.6, tng=.5, brow=.3, mane=.2, roll=1, rp=2.8, c=BASE['c'], hem=0), None)
def cast(i):
    if i in (0, 11): return idle(0)
    f = figure(**CT[i]); k = {3: .35, 4: .7, 5: .3, 8: .4, 9: .7}.get(i, 0)
    if k: x, y = (CX + 4, GROUND - 62); f.glow(blast(x, y, 30 + 8 * k, k, i, 1.25) * (~f.solid), LIGHT)
    if 4 <= i <= 8: sparks(f, [(CX + 38 + 58 * math.cos(j * 2.4 + i * .5), GROUND - 62 - 66 * math.sin(j * 1.7 + i * .4) * .9, .8 + .4 * (j % 2)) for j in range(12)], LIGHT)
    return f
HV = steps(BASE, None, dict(t=.06, ch=(-12, -42), hd=(-31, -68, .06), e1=(-8, -23), e2=(-27, -24), p1=(-26, 0), p2=(-49, 0), brow=.8, jaw=.3, tng=.1, roll=5, rp=3., claw=.9), dict(t=.12, ch=(-1, -38), hd=(-18, -61, .12), w=1.08, e1=(4, -20), e2=(-16, -21), p1=(-15, 0), p2=(-37, 0), brow=1.2, jaw=.15, roll=13, c=cloth((-3, 3), (-1, 3), (1, 0), (1, 0)), claw=1.2, loose=((6, -26), (13, -16), (9, -6))), dict(t=.17, ch=(8, -36), hd=(-7, -58, .18), w=1.14, e1=(13, -18), e2=(-7, -19), p1=(-5, 0), p2=(-27, 0), brow=1.5, eyes=1.15, roll=21, c=cloth((-6, 6), (-4, 6), (2, 0), (2, 0)), tail=6, loose=((15, -24), (22, -14), (18, -5))), dict(t=.2, ch=(10, -34), hd=(-5, -56, .20), roll=24, c=cloth((-7, 8), (-5, 8), (2, 0), (2, 0))),
    dict(t=.28, ch=(-36, -78), hd=(-60, -101, -.02), w=.90, e1=(-52, -64), p1=(-84, -69), a1=3.0, e2=(-46, -58), p2=(-72, -48), a2=3.2, claw=1.5, jaw=.8, tng=.8, mane=1.3, roll=-16, rp=4.4, c=cloth((-8, -4), (-6, -3), (2, 0), (0, -3)), hem=5, tail=-3, loose=((-24, -62), (-8, -56), (6, -60))), dict(t=.35, ch=(-68, -98), hd=(-93, -119, -.04), w=.74, e1=(-90, -82), p1=(-124, -86), a1=3., e2=(-82, -76), p2=(-110, -62), a2=3.2, jaw=1., tng=1.1, roll=-24, rp=5., c=cloth((-22, -5), (-18, -8), (-4, -8), (-8, -9)), hem=8, slack=-5, loose=((-54, -80), (-36, -72), (-20, -76))), dict(t=.42, ch=(-94, -80), hd=(-117, -98, -.22), w=.70, e1=(-116, -78), p1=(-144, -66), a1=3.7, e2=(-108, -62), p2=(-134, -44), a2=3.7, jaw=1.2, roll=-20, c=cloth((-46, -8), (-40, -18), (-16, -26), (-20, -16)), hem=12, slack=-10, loose=((-80, -62), (-62, -60), (-46, -68))),
    dict(t=.48, ch=(-101, -44), hd=(-122, -67, -.2), w=.82, e1=(-98, -24), p1=(-122, 0), a1=0., e2=(-122, -24), p2=(-150, 0), a2=0., jaw=1.3, tng=1.3, mane=.4, claw=1.4, roll=-10, c=cloth((-66, -8), (-60, -22), (-32, -30), (-32, -18)), hem=9, slack=-9, brow=1.2, loose=((-90, -30), (-74, -34), (-60, -46))), dict(t=.54, ch=(-101, -42), hd=(-121, -65, -.16), w=.95, roll=-14, c=cloth((-86, -2), (-82, -8), (-72, -10), (-74, -6)), hem=-6, slack=0, jaw=1., tng=.9), dict(t=.6, ch=(-100, -45), hd=(-121, -71, -.05), w=1., roll=9, c=cloth((-80, 2), (-79, 2), (-80, 0), (-80, 0)), hem=5, jaw=.8, tng=.7, rp=4., loose=((-93, -31), (-88, -20), (-92, -10)), mane=.2),
    dict(BASE, x=-52, t=.70, ch=(-19, -49), hd=(-39, -78, .03), e1=(-14, -30), p1=(-27, -9), a1=3.1, p2=(-52, 0), roll=-4, hem=-4, rp=3.6, brow=.5), dict(x=-24, t=.82, ch=(-20, -48), hd=(-40, -75, .0), e1=BASE['e1'], p1=(-29, 0), a1=0., e2=(-33, -29), p2=(-51, -7), a2=3.1, roll=3, hem=2, rp=3., brow=.3), dict(x=-5, t=.93, ch=(-20, -47), hd=(-41, -74, 0.), p1=BASE['p1'], e2=BASE['e2'], p2=BASE['p2'], a2=0., roll=0, hem=0, rp=2.6, brow=.2))
def lashes(f, x, y, k, grow_=1.):                                  # frayed ends: five of them, as she promised
    old = f.lit.copy(), f.light.copy(); hot = np.zeros((H, W))
    for j, (a, L_, b) in enumerate(((3.02, 50, 5), (3.34, 62, 6), (3.70, 68, 7), (4.06, 66, 7), (4.42, 62, 6))):
        L_ *= grow_; c, s = math.cos(a), math.sin(a); d = tube([(x, y), (x + c * L_ * .35 - s * b, y + s * L_ * .35 + c * b), (x + c * L_ * .7 + s * b, y + s * L_ * .7 - c * b), (x + c * L_, y + s * L_)], (3.6, 2.6, 2., .7), 40)[3]; hot = np.maximum(hot, np.clip(1.3 - d, 0, 1) * k)
    f.glow(hot * (~f.solid), LIGHT)
def heavy(i):                                                      # she jumps with everything she has, and the cloth comes after
    if i == 0: return idle(0)
    f = figure(**HV[i])
    if i == 5: dust(f, CX + 6, GROUND - 1, 8, 30, 1., 2)
    if i == 8: f.glow(blast(CX - 146, GROUND - 14, 46, 1.2, 6, .8) * (~f.solid), LIGHT); lashes(f, CX - 152, GROUND - 12, 1., 1.); dust(f, CX - 130, GROUND - 1, 12, 62, 1.3, 3)
    if i == 9: f.glow(blast(CX - 148, GROUND - 16, 50, .6, 7, .8) * (~f.solid), LIGHT); lashes(f, CX - 153, GROUND - 14, .8, 1.25); dust(f, CX - 128, GROUND - 2, 12, 74, 1.1, 3)
    if i == 10: f.glow(blast(CX - 148, GROUND - 16, 46, .3, 8, .8) * (~f.solid), LIGHT); dust(f, CX - 126, GROUND - 3, 12, 82, .7, 3)
    return f
HT = steps(BASE, dict(t=.1, ch=(-8, -53), hd=(-23, -86, .36), e1=(-14, -44), p1=(-30, -46), a1=2.4, e2=(-24, -32), p2=(-44, -4), a2=2.9, jaw=1., tng=1.2, eyes=.2, brow=-1., mane=1.2, roll=9, rp=4., c=cloth((8, 0), (11, 1), (5, 0), (3, 0)), hem=-5, bits=((-52, -72, .3, 0), (-44, -92, 1.4, 2), (-58, -54, 2.4, 3))), dict(t=.2, ch=(-1, -52), hd=(-12, -86, .50), e1=(-8, -50), p1=(-26, -58), a1=2., p2=(-36, -8), roll=14, c=cloth((13, 1), (17, 3), (8, 0), (5, 0)), hem=-7, bits=((-64, -84, 1.1, 0), (-52, -108, 2.2, 2), (-74, -58, 3.2, 3), (-48, -64, .4, 1))), dict(t=.3, ch=(-6, -49), hd=(-21, -80, .24), e1=(-6, -30), p1=(-22, -10), a1=3., e2=(-24, -28), p2=(-46, 0), a2=0., jaw=.7, tng=.7, eyes=.7, mane=.3, roll=3, c=cloth((8, 0), (10, 1), (4, 0), (2, 0)), hem=2, bits=((-76, -72, 1.9, 0), (-60, -98, 3., 2), (-88, -36, 4., 3), (-56, -44, 1.2, 1))), dict(t=.45, ch=(-13, -47), hd=(-31, -75, .08), e1=(-10, -26), p1=(-26, 0), a1=0., e2=(-28, -27), p2=(-50, 0), jaw=.4, tng=.2, eyes=1., brow=.9, mane=0., roll=-4, c=cloth((3, 0), (4, 0)), hem=3, rp=3.2, bits=((-84, -36, 2.7, 0), (-66, -62, 3.8, 2), (-96, -3, 4.7, 3), (-60, -14, 1.9, 1))), dict(t=.65, ch=(-18, -47), hd=(-38, -74, .02), e1=BASE['e1'], p1=(-30, 0), e2=BASE['e2'], p2=(-54, 0), roll=1, c=BASE['c'], hem=-1, rp=2.6, brow=.6, bits=((-90, -2, 3.1, 0), (-70, -22, 4.6, 2), (-98, -1, 4.7, 3), (-62, -1, 3.1, 1))), dict(t=.85, ch=(-20, -47), hd=(-41, -74, 0.), p1=BASE['p1'], p2=BASE['p2'], roll=0, hem=0, rp=2.4, brow=.3, jaw=.55, tng=.4, bits=((-90, -1, 3.1, 0), (-72, -1, 4.7, 2))), None)
def hurt(i): return idle(0) if i == 6 else figure(**HT[i])
DT = steps(BASE, dict(HT[0]), dict(HT[1]), dict(HT[2], bits=(), brow=-.6, eyes=1.1), dict(t=.36, ch=(-15, -47), hd=(-35, -73, -.10), e1=(-11, -26), p1=(-27, 0), a1=0., p2=(-50, 0), e2=(-29, -27), jaw=.3, tng=.1, eyes=1.2, brow=-1.2, look=-1., roll=0, c=BASE['c'], hem=0, rp=2.6, loose=((-10, -33), (-54, -38), (-104, -34))), dict(t=.42, hd=(-37, -71, -.16), jaw=.7, loose=((-10, -33), (-60, -33), (-122, -36))), dict(t=.5, rp=3.4, jaw=.9, tng=.5, loose=((-10, -36), (-62, -44), (-126, -62))), dict(t=.6, rp=4.2, hd=(-38, -73, -.06), brow=-1.4, loose=((-10, -36), (-62, -58), (-126, -88))), dict(t=.7, rp=5., hd=(-36, -76, .10), jaw=1.1, tng=1., loose=None), dict(t=.8, rp=5.6, hd=(-34, -78, .2)), dict(t=.9, rp=6.), dict(t=1.))
SINK = (0, 0, 0, 0, 5, 17, 34, 56, 80, 102, 126)
STRANDS = tuple((((j * 37) % 100) / 50 - 1, ((j * 61) % 100) / 100, 5 + (j * 7) % 8, (j * 1.9) % tau, (j * 3) % 5) for j in range(44))
def unravel(f, k, h):                                              # somebody found the right thread: everything goes down into a heap of wool
    if k:
        for a in (f.solid, f.lit, f.rgb, f.light): a[k:] = a[:-k].copy(); a[:k] = 0
        f.solid &= Y < GROUND + .4; f.lit &= Y < GROUND + .4
    if h < 2: return
    wd = 62 + h * .9; g = GROUND + .5; cx = CX + 12; f.form([(cx - wd, g), (cx - wd * .8, g - h * .45), (cx - wd * .4, g - h * .85), (cx, g - h), (cx + wd * .45, g - h * .8), (cx + wd * .82, g - h * .4), (cx + wd, g)], FIELD, 9, -.2)
    for u, v, r, a, c in STRANDS:
        x = cx + u * wd * .94; top = h * (1 - abs(u) ** 1.7); y = g - 1.5 - v * max(0, top - 2)
        if v * top > h * 1.02: continue
        f.limb([(x + math.cos(a) * r * 1.5, min(g - .8, y + math.sin(a) * r * .5)), (x + math.cos(a + 1.7) * r, min(g - .8, y + math.sin(a + 1.7) * r * .7)), (x + math.cos(a + 3.2) * r * 1.2, min(g - .8, y + math.sin(a + 3.2) * r * .6)), (x + math.cos(a + 4.6) * r * .7, min(g - .8, y + math.sin(a + 4.6) * r * .6))], (1.5, 1.7, 1.5, 1.2), (FIELD, WOOL, NAVY, GOLD, LEAF)[c], .14, lambda q, d: .12 * np.sin(q * 60 + d * 2), n=30)
def death(i):
    f = figure(**DT[min(i, len(DT) - 1)]); j = min(i, 10); unravel(f, SINK[j], (0, 0, 0, 0, 3, 9, 15, 21, 26, 29, 30)[j])
    if i >= 9:                                                     # what is left on top: the rod, her eyes, and the hare, that was right to stay
        g = GROUND - 27 - (6 if i == 9 else 0); a, b = (CX - 28, g + 9), (CX + 62, g - 1); f.limb([a, b], (2.5, 2.5), WOOD, .16, n=60)
        for q, k in ((a, -1), (b, 1)): f.orb(q[0], q[1], 4., 4., GOLD, .1); f.orb(q[0] + 4.4 * k, q[1] - .5 * k, 2.2, 2.2, GOLD, .2)
        for x, y, r in ((-20, 0, 5.4), (-6, -3, 6.2)): x, y = CX + x, g + y - 1; f.orb(x, y, r, r - .4, WOOL, .3); e = {9: .9, 10: .84}.get(i, 0); f.flat((np.hypot(X - x + 1, Y - y - 1) < 1.8), DARK[0]); f.glow(np.where((np.hypot(X - x, Y - y) < r - 1.4) & (np.hypot(X - x + 1, Y - y - 1) >= 1.8), .8 * e, 0), LIGHT)
        x, y = CX + 34, g - 7; f.form([(x - 6, y + 6), (x - 5, y - 1), (x + 2, y - 3), (x + 7, y + 1), (x + 7, y + 6)], WOOL, 3, .24); f.form([(x - 10, y - 2), (x - 7, y - 7), (x - 2, y - 6), (x - 2, y - 1), (x - 7, y + .6)], WOOL, 3, .26)
        for u in (0, 3): f.form([(x - 6 + u, y - 5), (x - 6.6 + u, y - 14), (x - 4 + u, y - 14.6), (x - 3.4 + u, y - 5)], WOOL, 2, .2)
        f.flat(np.hypot(X - x + 7, Y - y + 3.4) < 1.1, DARK[0]); f.orb(x + 8, y + 2, 2.4, 2.4, WOOL, .3)
    f.gone = {11: .10, 12: .27, 13: .47, 14: .68, 15: .90, 16: 9}.get(i, 0); return f
CLIPS = dict(idle=(idle, 24), attack=(attack, 10), heavy=(heavy, 14), cast=(cast, 12), hurt=(hurt, 7), death=(death, 17)); STRIKES = dict(attack=[5], heavy=[8]); VOICE, HEAVY_VOICE, BITS = 'minotaur', 'emberhound_pounce', FIELD
