"""Anguila Eléctrica: a magnet with a temper. One pole is her head, the other her tail, and between them something always jumps."""
import kit; CANVAS = (264, 160, 162, 138); kit.canvas(*CANVAS)
from kit import *
BACK = ramp('081418', '123230', '1f5646', '3c8258', '78b468', 'c4e08a'); BELLY = ramp('4a1c14', '9c4a1a', 'e08c26', 'ffc84a', 'fff0a4'); FIN = ramp('30102e', '6c2050', 'b4405a', 'ee7c5a', 'ffc07c'); MAW = ramp('16060f', '581428', 'a83448'); TOOTH = ramp('8a7c78', 'e4dcc4', 'fffcec'); WATER = ramp('0a2434', '14485c', '2a7e8c', '7cd0cc')
PALETTE = BACK + BELLY + FIN + MAW + TOOTH + WATER
#  sp: her whole body, from the nape to the tip of the tail; w: how thick; r: the turn of the head; fin: how much the frill stands; wv: where the ripple of the frill goes; lamp: how lit her spots are; run: which one is lit most; arc: what jumps from pole to pole
BASE = dict(sp=((-30., -43.), (-15., -39.), (2., -28.), (22., -24.), (38., -36.), (41., -57.), (28., -76.), (6., -83.), (-15., -79.), (-29., -67.)), w=(10.4, 10.8, 11.2, 10.8, 9.8, 8.6, 7.2, 5.6, 4., 2.2), r=0., jaw=.18, eyes=.85, brow=.3, fin=1., wv=0., lamp=.35, run=-1., arc=0., seed=3, wet=1., burnt=0., cross=0., flip=1.)
def figure(**kw):
    p = dict(BASE); p.update(kw); f = Fig(); G = lambda q: (CX + q[0], min(GROUND - 2, GROUND + q[1])); n = 150; tt = np.linspace(0, 1, n); C = curve([G(q) for q in p['sp']], tt); wd = np.interp(tt, np.linspace(0, 1, len(p['w'])), p['w'])
    if p['wet'] > .05:                                             # what has dripped from her: a puddle, with its ripples
        z = p['wet']; m, v, _, _ = ball(CX + 6, GROUND + .5, 46 * z, 4.6 * z); f.ink(m & (Y < GROUND + 3), WATER, v * .9 - .1, .4)
        for a, c in ((.75, 2), (.42, 3)): e = np.abs(np.hypot((X - CX - 2) / (46 * z), (Y - GROUND) / (4.4 * z)) - a) < .055; f.flat(e & m & (noise(X * .22, Y, 5) > .38), WATER[c])
    D = np.gradient(C, axis=0); fw = np.arctan2(-D[:, 1], -D[:, 0]); fl = p['flip']; dn = np.stack([np.sin(fw), -np.cos(fw)], 1) * fl; so = -.30 * p['burnt']                    # dn: where her belly looks
    seen = np.full((H, W), -9.); pieces = 25; step = n // pieces
    for a in range(n - step, -1, -step):                           # drawn from the tail to the nape: what is nearer the head passes in front
        b = a + step; i0, i1 = max(0, a - step), min(n, b + step); col = tt[a]
        def lay_(m, r, v, dith=.5):
            e = grow(m) & ~m & f.solid & (np.abs(seen - col) > .16); f.rgb[e] = BACK[0]; f.lit &= ~e; f.ink(m, r, v, dith); seen[m] = col
        best = np.full((H, W), 9e9); I = np.zeros((H, W), int); q = box(C[i0:i1, 0].min() - 24, C[i0:i1, 1].min() - 24, C[i0:i1, 0].max() + 24, C[i0:i1, 1].max() + 24)
        for i in range(i0, i1): d = np.full((H, W), 9e9); d[q] = ((X[q] - C[i, 0]) ** 2 + (Y[q] - C[i, 1]) ** 2) / wd[i] ** 2; k = d < best; best[k] = d[k]; I[k] = i
        if a > n * .12:                                            # the frill of the belly
            k = np.arange(a, min(n, b + 1)); rp = np.sin(k * .42 - tau * 2 * p['wv']); hgt = (6.2 + 2.2 * rp + 4.6 * np.clip((k / n - .82) / .14, 0, 1)) * p['fin'] * np.clip((k / n - .11) / .10, .15, 1); lagx = -.35 * hgt[:, None] * np.stack([np.cos(fw[k]), np.sin(fw[k])], 1)
            i_ = C[k] + dn[k] * wd[k][:, None] * .7; o_ = C[k] + dn[k] * (wd[k] + hgt)[:, None] + lagx; m = poly([tuple(q) for q in i_] + [tuple(q) for q in o_[::-1]]); lay_(m, FIN, .50 + so + .27 * np.sin(I * .42 - tau * 2 * p['wv']) + .13 * np.clip(np.sqrt(best) - 1.2, 0, 1) - .22 * (I % 4 == 0), .5)
        m = (best < 1) & (I >= a) & (I < b if b < n else True); nx, ny = (X - C[I, 0]) / wd[I], (Y - C[I, 1]) / wd[I]; nz = np.sqrt(np.clip(1 - best, 0, 1)); v = np.clip(.30 + .62 * (nx * LX + ny * LY + nz * LZ), 0, 1); side = nx * dn[I, 0] + ny * dn[I, 1]
        edge = .30 + .10 * np.sin(I * .55); lay_(m, BACK, v + so + .16 * (noise(X * .3, Y * .3, 6) - .5) - .20 * (np.sin(I * .30) > .55) * (side < .1)); g = m & (side > edge); f.ink(g, BELLY, v * .8 + .24 + so, .5); f.flat(m & (np.abs(side - edge) < 1.2 / 11), BACK[1])
        for s in range(a, b):                                      # her batteries: spots down the flank
            if s % 13 == 6 and s > 12: z = C[s] - dn[s] * wd[s] * .16; zr = max(1.1, wd[s] * .24); lit = p['lamp'] * (.55 + .45 * math.cos(tau * (tt[s] * 1.5 - p['run']))) if p['run'] >= 0 else p['lamp']; d = np.hypot(X - z[0], Y - z[1]) / zr; f.flat((d < 1.35) & m, BACK[0]); f.flat((d < 1) & m, BELLY[1 if lit < .25 else 3]); f.glow(np.where((d < 1) & m & (lit > .3), (1.25 - d * .7) * min(1, lit), 0), VOLT)
    # the head: flat, wide, and all lower jaw
    h = C[0]; d = fw[1] + p['r']; c, s = math.cos(d), math.sin(d); K = lambda *L: [(h[0] + q[0] * c + q[1] * s * fl, h[1] + q[0] * s - q[1] * c * fl) + tuple(q[2:]) for q in L]; j = p['jaw']; J = about((-3, 3), .62 * j); KJ = lambda *L: K(*[J(q) for q in L])
    if j > .25: f.form(K((-7, 6), (0, 0), (10, 0), (13, 3)) + KJ((14, 6), (4, 8)), MAW, 3, .1)
    f.form(KJ((-9, 3), (0, 4.5), (10, 4), (19, 1), (24, -2.4), (26.4, 1), (23, 7), (14, 11), (3, 12.6), (-7, 11)), BACK, 6, -.02 + so); f.form(KJ((-6, 9), (5, 9), (15, 7.6), (22, 4.4), (20, 8), (13, 10.6), (3, 12), (-5, 11)), BELLY, 3, .10 + so)
    if j > .25: f.form(KJ((0, 4.6), (7, 2.6), (15, 2.2), (17, 4), (8, 6)), MAW, 2, .3)
    
    hd = f.form(K((-10, 7), (-12, -4), (-7, -11), (3, -13.4), (12, -12), (19, -7), (22.6, -2.4), (21, 1.6), (12, 2.8), (3, 4.6), (-5, 9)), BACK, 8, .08 + so, .16)
    if j > .25: a, b = K((20, 1.4), (5, 3.6)); f.teeth(b, a, 5, 2.8, TOOTH, .9)
    else: f.stroke(K((20, 1.4), (10, 3), (1, 5.6), (-3, 5)), BACK[0], .8)
    for u, z in ((22.4, 4.4), (17.6, 3.2), (12.6, 4.4), (7.6, 3.)): f.slab(KJ((u - 1.7, 3.4 - u * .16), (u + 1.7, 3.2 - u * .16), (u + .2, 3 - u * .16 - z)), TOOTH, .9, line=BACK[0])                   # the lower teeth stay outside
    for u in (0, 1, 2): f.stroke(K((-6 - u * 2.6, 1 - u * .2), (-7.4 - u * 2.6, 6 - u * .4)), BACK[0], .7)                                      # gills
    f.stroke(K((-4, -11), (5, -11.6), (13, -9)), BACK[4], .7)
    for u, v in ((19.6, -5.6), (15.6, -8.4)): f.limb(K((u - 1, v + 1), (u + 1.6, v - 3), (u + 4.6, v - 3.6)), (1.5, 1.2, 1.4), FIN, .1, n=12)      # the two little pipes of her nose
    for u, v, rr, k in ((14.4, -5.2, 2.7, -1), (5.4, -5.4, 3.8, 1)):
        q = K((u, v))[0]; f.flat((np.hypot(X - q[0], Y - q[1]) < rr + 1.2) & hd, BACK[0])
        if p['cross']: [f.stroke([(q[0] - rr * .7, q[1] - g * rr * .7), (q[0] + rr * .7, q[1] + g * rr * .7)], VOLT[3] if p['burnt'] < .5 else BELLY[3], .7) for g in (1, -1)]
        else: f.eye(q[0], q[1], rr, rr * .92, VOLT, p['eyes'], 0, MAW[0], look=(-.7, .2), cut=hd); f.flat((np.hypot(X - q[0] + .9, Y - q[1]) < .95 * min(1, p['eyes'] * 1.2)) & hd, BACK[0]) if p['eyes'] > .35 else None
        b = 2.4 * p['brow']; f.form(K((u - 5 * k, v - 5.4), (u, v - 5.6 + .5 * b), (u + 5 * k, v - 3.6 + b * (1.15 if k > 0 else 1)), (u + 4 * k, v - 1.4 + b * .9), (u - 1 * k, v - 3.4 + b * .4), (u - 5 * k, v - 2.8)), BACK, 2, .24 + so)
    if p['arc'] > .05:
        a, b = C[-1], K((12, -14))[0]; f.glow(bolt(a, b, p['seed'], 4., 1.15 * p['arc'] + .3, 2) * (~f.solid) * min(1, .4 + p['arc']), VOLT); f.glow(np.clip(1.2 - np.hypot(X - a[0], Y - a[1]) / (2.6 + 3 * p['arc']), 0, 1), VOLT)
    f.tail, f.nose = tuple(C[-1]), K((24, 0))[0]; f.p = p; return f
def swim(sp, t, a=1., k0=.09):                                     # the wave that goes down an eel, from the nape to the tip
    P = np.array(sp, float); D = np.gradient(P, axis=0); L = np.hypot(*D.T); N = np.stack([-D[:, 1], D[:, 0]], 1) / L[:, None]; u = np.arange(len(P)); return [tuple(q) for q in P + N * (a * (.8 + .22 * u) * np.sin(tau * (t - k0 * u)))[:, None]]
def idle(i):
    t, b, l, l2, l3 = sway(i); z = {4: .4, 5: .9, 6: .5, 16: .5, 17: 1., 18: .7, 19: .3}.get(i, 0); sp = [(x + .6 * l2, y - 1.6 * b) for x, y in swim(BASE['sp'], t, 1.7)]
    return figure(sp=sp, r=.05 * l2, jaw=.18 + .10 * b + .3 * (z > .6), wv=t, eyes={9: .5, 10: .1, 11: .55}.get(i, .85 + .25 * z), arc=z, seed=i, lamp=.36 + .5 * z, run=(t * 2) % 1, wet=1 + .02 * l)
AT = steps(BASE, None, dict(sp=((-23, -41), (-8, -35), (8, -25), (27, -23), (42, -36), (44, -58), (32, -78), (11, -88), (-10, -87), (-26, -78)), brow=.8, lamp=.5, run=.1, jaw=.1), dict(sp=((-13, -39), (1, -32), (16, -23), (33, -23), (46, -37), (47, -60), (39, -82), (24, -96), (6, -101), (-10, -97)), brow=1., lamp=.8, run=.35, wv=.2), dict(sp=((-6, -36), (8, -27), (22, -19), (38, -23), (47, -40), (46, -62), (44, -84), (52, -101), (64, -109), (77, -106)), r=-.1, eyes=1., lamp=1., run=.6, wv=.4, fin=.8),
    dict(sp=((-14, -40), (0, -34), (15, -29), (26, -40), (24, -62), (8, -84), (-16, -98), (-40, -103), (-62, -97), (-78, -84)), r=.1, jaw=.6, wv=.6, run=.8, fin=1.2), dict(sp=((-18, -32), (-3, -29), (11, -31), (18, -48), (9, -70), (-13, -85), (-39, -85), (-62, -69), (-78, -46), (-88, -20)), r=.05, jaw=.95, brow=.9, wv=.8, run=1.), dict(sp=((-17, -30), (-2, -28), (12, -31), (18, -48), (8, -69), (-14, -83), (-40, -82), (-63, -65), (-80, -41), (-94, -20)), jaw=.8, wv=1., lamp=.7), dict(sp=((-21, -37), (-6, -33), (10, -28), (23, -35), (26, -54), (12, -73), (-10, -84), (-34, -87), (-55, -80), (-70, -67)), jaw=.3, wv=1.2, lamp=.5, brow=.6, fin=1.),
    dict(sp=((-27, -41), (-12, -37), (5, -28), (23, -25), (36, -39), (37, -59), (22, -76), (0, -84), (-23, -82), (-40, -72)), jaw=.2, wv=1.4, lamp=.4, r=0.), dict(sp=((-30, -43), (-15, -39), (2, -28), (22, -24), (38, -37), (40, -57), (27, -76), (4, -83), (-18, -79), (-33, -68)), wv=1.7, brow=.4, lamp=.36))
def attack(i):
    if i == 0: return idle(0)
    f = figure(**{**AT[i], 'seed': i, 'arc': {1: .5, 2: .8}.get(i, 0)}); x, y = f.tail; q = (~f.solid)
    if i == 3: f.glow(np.maximum(bolt((x, y), (x + 14, y - 16), 4, 4, 1.), bolt((x, y), (x + 17, y + 9), 6, 4, 1.)), VOLT)
    if i == 4: sweep(f, CX - 6, GROUND - 40, 88, 5.6, 3.75, 13, 1., VOLT); f.glow(np.clip(1.2 - np.hypot(X - x, Y - y) / 6, 0, 1), VOLT)
    if i in (5, 6):
        a = 1. if i == 5 else .7; hot = blast(x, y + 6, 17 * a, 1.1 * a, 3, .85)
        for k, (u, v) in enumerate(((-13, -24), (15, -19), (-20, -4), (25, 12), (-16, 14))): hot = np.maximum(hot, bolt((x, y + 2), (x + u * (1.25 - .25 * a), min(GROUND - y + y - 1, y + v)), k + i * 5, 4, 1.3 * a) * a)
        f.glow(hot, VOLT)
    if i == 7: sparks(f, [(CX - 92, GROUND - 6, 1.2), (CX - 78, GROUND - 14, .9), (CX - 100, GROUND - 18, .8), (CX - 84, GROUND - 2, .8)], VOLT)
    return f
def wheel(a, o=(1., -55.)): return tuple((o[0] + R * math.cos(math.radians(k + a)), o[1] + R * math.sin(math.radians(k + a))) for k, R in zip(np.linspace(150, -176, 10), (33, 33, 33, 33, 33, 33, 33.5, 35, 38, 43)))
CT = steps(BASE, None, dict(sp=((-32, -45), (-18, -36), (-1, -25), (20, -23), (36, -36), (39, -57), (27, -76), (6, -85), (-16, -82), (-32, -71)), r=.35, jaw=.35, brow=.6), dict(sp=((-32, -42), (-20, -30), (-1, -22), (19, -26), (33, -40), (36, -59), (26, -78), (6, -88), (-16, -85), (-33, -74)), r=.7, jaw=1., eyes=1., lamp=.5), dict(sp=wheel(0), r=.12, jaw=.5, brow=1., lamp=.8, run=.0, fin=1.1, wet=.95), dict(sp=wheel(-70), lamp=1., run=.3, fin=1.3, wv=.3), dict(sp=wheel(-145), run=.6, wv=.6, fin=1.4), dict(sp=wheel(-215), run=.9, wv=.9), dict(sp=wheel(-290), run=1.2, wv=1.2),
    dict(sp=wheel(-360), run=1.5, wv=1.5, fin=1.55, eyes=1.1), dict(sp=((-32, -45), (-18, -34), (-1, -24), (20, -23), (36, -36), (40, -58), (28, -79), (6, -88), (-17, -85), (-34, -74)), r=.2, jaw=.7, brow=.5, wv=1.7, fin=1.5, lamp=.9), dict(sp=((-31, -43), (-16, -38), (1, -27), (21, -23), (38, -36), (42, -58), (29, -78), (6, -85), (-16, -81), (-31, -69)), r=.05, jaw=.3, lamp=.6, fin=1.25, wv=1.9), None)
def cast(i):
    if i in (0, 11): return idle(0)
    f = figure(**{**CT[i], 'seed': i * 3, 'arc': {9: 1., 10: .7}.get(i, 0)}); q = ~f.solid
    if 4 <= i <= 8:
        d = np.hypot(X - CX - 1, Y - GROUND + 55); hot = np.clip(1 - np.abs(d - 20) / 7, 0, 1) * .42 + np.clip(1 - d / 11, 0, 1) * (.35 + .12 * (i - 4))
        for k in range(4): a = k * tau / 4 + i * 1.3; hot = np.maximum(hot, bolt((CX + 1 + 3 * math.cos(a), GROUND - 55 + 3 * math.sin(a)), (CX + 1 + 27 * math.cos(a + .3), GROUND - 55 + 27 * math.sin(a + .3)), i * 7 + k, 4, .9)); hot = np.maximum(hot, bolt((CX + 1 + 46 * math.cos(a + .7), GROUND - 55 + 46 * math.sin(a + .7)), (CX + 1 + 60 * math.cos(a + .95), min(GROUND - 4, GROUND - 55 + 58 * math.sin(a + .95))), i * 5 + k, 4, .8) * .9)
        f.glow(hot * q, VOLT)
    return f
HT = steps(BASE, dict(sp=((-15, -58), (0, -51), (13, -37), (30, -28), (46, -38), (51, -59), (45, -80), (29, -94), (10, -99), (-6, -92)), r=.15, jaw=.9, eyes=.25, brow=-.6, lamp=.1, fin=1.3), dict(sp=((-6, -65), (7, -53), (17, -36), (34, -26), (51, -36), (57, -58), (53, -80), (40, -96), (22, -104), (4, -101)), r=.35, jaw=1.1, eyes=.15, lamp=0., wv=.3), dict(sp=((-18, -53), (-3, -46), (12, -33), (30, -26), (46, -38), (50, -59), (39, -79), (19, -90), (-2, -88), (-17, -77)), r=.1, jaw=.5, eyes=.5, wv=.5, lamp=.2), dict(sp=((-27, -44), (-12, -39), (5, -28), (25, -24), (41, -37), (45, -58), (32, -78), (10, -87), (-12, -84), (-27, -73)), r=-.05, jaw=.1, brow=1., eyes=.8, wv=.7, lamp=.6, arc=.5, fin=1.1), dict(sp=((-31, -42), (-16, -38), (1, -27), (21, -23), (38, -35), (42, -57), (29, -77), (6, -84), (-15, -80), (-30, -68)), r=0., arc=0., wv=.85, fin=1.), dict(sp=BASE['sp'], brow=.5, jaw=.18, wv=.95, lamp=.4), None)
def hurt(i): return idle(0) if i == 6 else figure(**HT[i])
ZIG = ((-26, -62), (-12, -48), (3, -66), (18, -45), (33, -67), (47, -46), (60, -65), (71, -49), (81, -62), (90, -51))
DT = steps(BASE, dict(HT[0]), dict(HT[1]), dict(sp=ZIG, r=-.65, jaw=1.1, eyes=1.2, brow=-1., lamp=1., fin=.45, wv=.2, w=(10.4, 9.6, 9., 8.4, 7.8, 7., 6., 4.8, 3.6, 2.2)), dict(sp=tuple((x + 1, -112 - y) for x, y in ZIG), r=.65, wv=.7, burnt=.5), dict(sp=ZIG, r=-.65, wv=.2, burnt=1.), dict(sp=((-30, -56), (-15, -61), (3, -62), (21, -58), (36, -49), (47, -37), (54, -24), (58, -12), (62, -5), (69, -4)), r=-.2, jaw=.5, cross=1, lamp=.2, w=BASE['w'], fin=.8, wv=.4), dict(sp=((-36, -31), (-20, -35), (-2, -38), (16, -36), (32, -30), (45, -21), (54, -12), (62, -6), (69, -4), (76, -4)), jaw=.4, lamp=0., r=-.1, fin=.7), dict(sp=((-38, -13), (-22, -12), (-4, -17), (14, -20), (31, -16), (45, -11), (55, -8), (64, -6), (71, -5), (77, -4)), flip=-1., r=.1, jaw=.6, wv=.6), dict(sp=((-39, -12), (-23, -12), (-5, -11.6), (14, -11.4), (31, -10), (45, -8.6), (56, -7), (65, -5), (72, -5), (78, -7)), r=0., jaw=.45, fin=.6), dict(sp=((-39, -12), (-23, -12), (-5, -11.6), (14, -11.4), (31, -10), (45, -8.6), (56, -7), (65, -5), (72, -4), (78, -3))))
def death(i):
    f = figure(**{**DT[min(i, len(DT) - 1)], 'seed': i}); q = ~f.solid
    if i in (2, 3, 4):
        hot = np.zeros((H, W))
        for k in range(6): a = -18 + 17 * k; hot = np.maximum(hot, bolt((CX + a, GROUND - 56 + 18 * (-1) ** (k + i)), (CX + a + 9 * math.cos(k * 2 + i), GROUND - 56 + 40 * (-1) ** (k + i)), i * 11 + k, 5, 1.1))
        f.glow(hot * q, VOLT)
    if i >= 4: k = (i - 4) / 6; f.smoke([(CX - 20 + 22 * j + 5 * math.sin(i * .7 + j * 2), GROUND - (70 if i < 6 else 40 if i == 6 else 24) - 15 * k * (1 + .4 * j) - 6 * (j % 2), max(0, (5.4 + 1.6 * (j % 2)) * min(1, .5 + k * 2) * (1 - max(0, i - 10) / 5)), .9) for j in range(4)], seed=2)
    if i in (8, 10): sparks(f, [(CX - 58, GROUND - 14, 1.2), (CX + 80, GROUND - 9, 1.2), (CX - 62, GROUND - 20, .8)], VOLT)
    f.gone = {11: .10, 12: .27, 13: .47, 14: .68, 15: .90, 16: 9}.get(i, 0); return f
CLIPS = dict(idle=(idle, 24), attack=(attack, 10), cast=(cast, 12), hurt=(hurt, 7), death=(death, 17)); STRIKES = dict(attack=[5]); VOICE, LIGHT, BITS = 'viper', VOLT, BACK
