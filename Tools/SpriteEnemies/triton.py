"""Tritón Ígneo: he takes the fire the way others take the sun. He shows you his belly to scare you; he also does it to tan evenly."""
import kit; CANVAS = (290, 160, 176, 138); kit.canvas(*CANVAS)
from kit import *
SKIN = ramp('071a2c', '0d3f54', '17707a', '38a694', '8adcb4', 'dcfce0'); BELLY = ramp('5c1420', 'b83a1c', 'f07a20', 'ffb63c', 'ffe48c'); CREST = ramp('3c0a34', '8c1850', 'd8305c', 'ff7a58', 'ffc67a'); SPOT = ramp('050f1e', '0a2436'); TONGUE = ramp('4a0e30', 'b03058', 'f06a80', 'ffb0a4'); EYE = ramp('7a3a0c', 'f0a020', 'ffe070', 'fffce0'); COOL = ramp('2a2838', '4a4a5e', '74768a', 'a0a4b0', 'c8ccd0')
PALETTE = SKIN + BELLY + CREST + SPOT + TONGUE + COOL
#  sp: his whole length, from the nape to the point of the tail; roll: which way the belly looks (90 out and down, 0 at us, -90 up); hd: middle of the head and its turn; a1, a2, l1, l2: elbow, hand and turn of the hand (near arm, far arm, near leg, far leg)
BASE = dict(sp=((-27., -56.), (-32., -40.), (-24., -21.), (-4., -13.), (15., -18.), (28., -34.), (34., -54.), (25., -74.), (31., -90.)), roll=66., hd=(-32., -67., .04), a1=((-10., -9.), (-23., -1.), 0.), a2=((-32., -16.), (-40., -2.), 0.), l1=((26., -8.), (11., -1.), 0.), l2=((36., -16.), (30., -2.), 0.),
            eyes=.55, smile=1., jaw=0., tongue=None, hot=.25, wave=0., cold=0., puff=0., tl=.0)
def figure(**kw):
    p = dict(BASE); p.update(kw); f = Fig(); G = lambda q: (CX + q[0], min(GROUND + .4, GROUND + q[1])) + tuple(q[2:]); S = [G(q) for q in p['sp']]; ph = math.radians(p['roll']); cd = p['cold']; CR = COOL if cd > .6 else CREST; wv = p['wave'] * tau
    n = 60; T = np.linspace(0, 1, n); P = curve(S, T); D = np.gradient(P, axis=0); D /= np.maximum(np.hypot(D[:, 0], D[:, 1]), .01)[:, None]; N = np.stack([-D[:, 1], D[:, 0]], 1)      # N looks at the belly's side when he stands as always
    WID = (8., 9.4, 12.2, 13.6, 11.4, 8., 6., 4.4, 1.2); wid = np.interp(T, np.linspace(0, 1, len(WID)), WID)
    def limb_(root, e, h, r, lo, big=1.):                         # a short arm and an open hand, with a round pad at the end of each finger
        a = S_at(root); e, h = G(e), G(h); f.limb([a, ((a[0] + e[0]) / 2, (a[1] + e[1]) / 2 - .6), e, ((e[0] + h[0]) / 2, (e[1] + h[1]) / 2 + .3), h], (6. * big, 5.2 * big, 4. * big, 3., 2.8), SKIN, lo, lambda q, d: -.3 * (noise(X * .3, Y * .3, 12) > .70), n=44)
        for u in (2.75, 3.12, 3.5, 3.9) if r is not None else (): x, y = h[0] + math.cos(u + r) * 7.2, min(GROUND - 1.2, h[1] - math.sin(u + r) * 7.2 * -1 * -1 + .4); f.limb([h, ((h[0] + x) / 2, (h[1] + y) / 2 - .5), (x, y)], (2.2, 1.5, 1.4), SKIN, lo + .05, n=16); f.orb(x, y, 1.9, 1.7, BELLY, lo + .14, line=BELLY[0])
    def S_at(root): c, s = root; i = int(round(c * (n - 1))); return (P[i, 0] + N[i, 0] * s * wid[i], P[i, 1] + N[i, 1] * s * wid[i])
    if p['l2']: limb_((.50, .2), *p['l2'], -.2)
    if p['a2']: limb_((.235, .1), *p['a2'], -.2)
    # the crest: it runs from the nape to the point of the tail, and it never stops burning
    k = -math.sin(ph); L = np.interp(T, (0, .05, .22, .40, .55, .72, .88, 1), (5, 9, 13, 8, 7, 14, 13, 3)) * (1 - .55 * cd) * abs(k)
    if abs(k) > .15:
        sg = 1 if k > 0 else -1; out, base = [], []
        for i in range(n): j = i % 5; a = L[i] * ((.52, .7, .92, 1.12, .8)[j] + .10 * math.sin(wv + i * .8)); o = (0, .6, 1.6, 3.2, 1.2)[j]; q = min(n - 1, i); out.append((P[q, 0] + N[q, 0] * sg * (wid[q] * .8 + a) + D[q, 0] * o, min(GROUND + .4, P[q, 1] + N[q, 1] * sg * (wid[q] * .8 + a) + D[q, 1] * o))); base.append((P[q, 0] + N[q, 0] * sg * wid[q] * .3, P[q, 1] + N[q, 1] * sg * wid[q] * .3))
        m = np.zeros((H, W), bool)
        for i in range(n - 1): m |= poly([out[i], out[i + 1], base[i + 1], base[i]])
        d = np.min([np.hypot(X - a[0], Y - a[1]) for a in base[::2]], 0); w = np.interp(d, (3, 20), (.18, 1.)); f.part(m, CR, np.clip(w + .1 * np.sin(d * .9 + X * .3), 0, 1))
        for i in range(3, n - 2, 5): f.stroke([base[i], ((base[i][0] + out[i][0]) / 2 - D[i, 0], (base[i][1] + out[i][1]) / 2 - D[i, 1]), out[i]], CR[1], .55, m)
        if p['hot'] > .05:
            hot = np.zeros((H, W))
            for i in range(3, n - 2, 5): x, y = out[i]; hot = np.maximum(hot, tongue(x, y + 2, (5 + 6 * p['hot']) * (.7 + .5 * ((i * 7) % 5) / 4) * (.8 + .3 * math.sin(wv * 2 + i)), 1.8 + 1.4 * p['hot'], 2 * math.sin(wv + i), p['wave'] + i * .13) * min(1, .55 + p['hot']))
            f.glow(hot * ~f.solid, FIRE)
    # the body: one tube, teal on the back, burning on the belly
    q = ring([tuple(P[i] + N[i] * wid[i]) for i in range(0, n, 2)] + [tuple(P[-1] + D[-1] * 2) + (1,)] + [tuple(P[i] - N[i] * wid[i]) for i in range(n - 1, -1, -2)]); q &= Y < GROUND + .5
    m, v, at, best = tube(S, WID, 72); C = curve(S, at); Q = curve(S, np.clip(at + .02, 0, 1)) - curve(S, np.clip(at - .02, 0, 1)); g = np.maximum(np.hypot(Q[..., 0], Q[..., 1]), .01); side = ((Y - C[..., 1]) * Q[..., 0] - (X - C[..., 0]) * Q[..., 1]) / g / np.interp(at, np.linspace(0, 1, len(WID)), WID)
    m &= Y < GROUND + .5; th = np.arcsin(np.clip(side, -1, 1)); face = np.cos(th - ph); edge = .52 + .22 * (noise(at * 42, side * 2.2, 5) - .5); under = m & (face > edge) & (at < .97)
    grain = .16 * (noise(X * .35, Y * .35, 7) - .5); f.part(m, SKIN, v + .0 + grain); f.ink(under, BELLY, v + .10 + grain * .6)
    f.flat(under & grow(m & ~under), SKIN[0]); f.flat(m & ~under & (noise(at * 44 + 4, side * 3 + 6, 3) > .74), SKIN[1]); f.flat(under & (noise(at * 34 + 9, side * 2.4, 13) > .70), SPOT[1])
    f.flat(m & ~under & (np.abs(face - .28) < .12) & (noise(X * .8, Y * .8, 4) > .62), SKIN[5])                                                                                 # white grains along his side
    f.stroke([tuple(P[i] + N[i] * wid[i] * (.05 * math.sin(ph) + .1)) for i in range(38, 56, 3)], SKIN[4], .8, m & ~under)
    if p['l1']: limb_((.50, .35), *p['l1'], .02, 1.1)
    # head: flat, wide, and very pleased with itself
    x0, y0, r = p['hd']; c, s = math.cos(r), math.sin(r); K = lambda *L: [(CX + x0 + a[0] * c - a[1] * s, min(GROUND + .4, GROUND + y0 + a[0] * s + a[1] * c)) + tuple(a[2:]) for a in L]; j = p['jaw'] * 9; pf = p['puff'] * 5
    nk = [S[0], K((7, 3))[0]]; f.limb([S[0], ((nk[0][0] + nk[1][0]) / 2, (nk[0][1] + nk[1][1]) / 2), nk[1]], (8.6, 8.8, 9.), SKIN, .02, n=16)
    z = K((-8, -8))[0]; f.orb(z[0], z[1], 5.4, 5.2, SKIN, -.04)
    f.form(K((-20, 3), (-19 + j * .1, 7.4 + j), (-11, 11 + j * 1.05 + pf), (1, 11.6 + j * .7 + pf * 1.3), (12, 8 + pf * .6), (14, 0), (0, 0)), BELLY, 5, .02, .1)
    if j > 1: f.flat(ring(K((-21, 1), (-17.6, 6 + j * .9), (-8, 8 + j * .9), (3, 7 + j * .5), (12, 1), (0, -2))), TONGUE[0]); f.form(K((-13, 7.6 + j * .8), (-6, 5 + j * .6), (5, 5 + j * .3), (3, 8.4 + j * .5), (-8, 9.4 + j * .8)), TONGUE, 2, .05)
    h = f.form(K((-23, 1.6), (-22, -3.6), (-14, -7.6), (0, -11), (10, -9.4), (16.4, -3), (16, 4), (9, 6.4), (0, 4.6), (-10, 5), (-20, 5)), SKIN, 8, .04, .14)
    sp_ = K((9, -4), (12.6, .6), (5, 1.6))
    for (x, y), a in zip(sp_, (1.9, 1.5, 1.2)): f.flat(h & (np.hypot((X - x) / 1.3, Y - y) < a), SKIN[1])
    if j <= 1:
        u = p['smile']; f.stroke(K((-21.6, 3.8), (-12, 5.2), (-2, 4.8), (6, 3.4), (11.4, -.6 - 2 * u), (12.6, -3 - 2.4 * u)), SKIN[0], 1.); f.stroke(K((-16, 2), (-9, 3.2), (0, 2.8)), SKIN[4], .5, h)
    z = K((-20.4, -2.2))[0]; f.flat(np.hypot(X - z[0], Y - z[1]) < .9, SKIN[0]); z = K((-15.6, -4))[0]; f.flat(np.hypot(X - z[0], Y - z[1]) < .8, SKIN[0])
    for ex, ey, R in ((-8.6, -9.4, 4.5), (3, -9.6, 5.9)):         # eyes like marbles, with the lid at half
        z = K((ex, ey))[0]
        if ex > 0: f.orb(z[0] + .4, z[1] + .2, R + 1.6, R + 1.2, SKIN, .1)
        o = p['eyes']; e = np.hypot(X - z[0] + .5, (Y - z[1]) / .98) < R - .5; f.flat(e, SKIN[0]); hot = np.where(np.hypot(X - z[0] + .5, Y - z[1]) < R - 1.1, .95 - .055 * np.hypot(X - z[0] + 2, Y - z[1] - 1) ** 1.6 * (4.6 / R), 0); f.glow(hot, EYE); f.flat(e & (np.abs(X - z[0] + 1.6 + p['tl']) < 1.05) & (np.abs(Y - z[1] - .3) < 2.7), SKIN[0])
        lid = np.hypot(X - z[0], Y - z[1]) < R + .5; cut = Y < z[1] - R + 2 * R * (1 - o) + .10 * (X - z[0]); f.ink(lid & cut, SKIN, ball(z[0], z[1], R + .6)[1] + .12); f.flat(lid & ~cut & grow(lid & cut), SKIN[0])
        if o < .25: f.stroke([(z[0] - R + .8, z[1] + .6), (z[0] - R * .4, z[1] + R * .55), (z[0] + R * .4, z[1] + R * .55), (z[0] + R - .8, z[1] + .6)], SKIN[0], .8, lid)
    if p['a1']: limb_((.235, .15), *p['a1'], .05, 1.1)
    if p['tongue']:
        a = K((-12, 6 + j * .55))[0]; L = [a] + [G(q) for q in p['tongue']]; f.limb(L, (2.6, 2.2, 2., 3.), TONGUE, .1, n=70); f.stroke([(x, y - .8) for x, y in L], TONGUE[3], .5, tube(L, (2.6, 2.2, 2., 3.), 70)[0]); f.orb(L[-1][0], L[-1][1], 4.2, 3.8, TONGUE, .1)
    f.p = p; return f
def idle(i):
    t, b, l, l2, l3 = sway(i); z = math.sin(math.pi * (t - .45) / .5) if .45 < t < .95 else 0.; z = max(0., z) ** .6          # now and then he holds his face up to the heat and forgets about you
    return figure(sp=((-27 + .3 * l + z, -56 - 1. * b - 1.2 * z), (-32 - .3 * b, -40 - .6 * b), (-24 - .5 * b, -21 - .3 * b), (-4, -13 - .3 * b), (15 + .3 * b, -18), (28 + .6 * l, -34 - .4 * b), (34 + 1.6 * l2, -54 - .6 * l), (25 + 3. * l3, -74 - .6 * l2), (31 + 4.6 * l3, -90 + .8 * l3)), hd=(-32 + .5 * l + 1.4 * z, -67 - 1.4 * b - 1.6 * z, .04 + .02 * l2 + .16 * z), wave=t * 2, hot=.25 + .1 * l + .35 * z, smile=1. + .7 * z, eyes=.55 - .5 * z if z > .35 else {3: .3, 4: .06, 5: .35}.get(i, .55), tl=.7 * l3 * (1 - z),
        a1=((-10, -9 - .6 * b), (-23, -1), .14 * max(0, math.sin(tau * 3 * t)) * (t < .4)))
SP = lambda *q: tuple(q)
AT = steps(BASE, None, dict(sp=((-20, -58), (-29, -44), (-25, -23), (-5, -13), (14, -17), (28, -32), (36, -51), (30, -71), (37, -86)), hd=(-24, -70, .06), puff=.5, eyes=.65, smile=.5), dict(sp=((-10, -61), (-23, -50), (-24, -27), (-6, -14), (13, -16), (28, -29), (39, -46), (37, -66), (46, -79)), hd=(-13, -73, .1), puff=1., eyes=.8, smile=0., a1=((-9, -11), (-20, -1), 0.), hot=.5), dict(sp=((-3, -58), (-18, -52), (-24, -31), (-8, -14), (12, -15), (28, -26), (41, -41), (43, -61), (54, -73)), hd=(-5, -70, .14), puff=1.4, eyes=.95, hot=.8),
    dict(sp=((-43, -51), (-46, -36), (-33, -20), (-10, -12), (13, -16), (27, -32), (31, -53), (19, -72), (22, -89)), hd=(-54, -58, -.02), puff=0., jaw=1., eyes=.9, tongue=((-78, -54), (-90, -58), (-98, -54)), a1=((-26, -9), (-46, -1), 0.), a2=((-46, -14), (-58, -2), 0.), hot=.7), dict(sp=((-49, -44), (-49, -30), (-34, -17), (-10, -12), (13, -16), (26, -33), (25, -54), (9, -69), (3, -85)), hd=(-61, -51, -.08), jaw=.9, eyes=.85, tongue=((-90, -46), (-112, -49), (-133, -43)), hot=.5), dict(sp=((-48, -45), (-48, -31), (-34, -18), (-10, -12), (13, -16), (27, -33), (30, -54), (18, -72), (16, -88)), hd=(-59, -52, -.04), jaw=.8, eyes=.6, tongue=((-86, -47), (-106, -40), (-120, -26))),
    dict(sp=((-42, -49), (-43, -34), (-31, -19), (-8, -12), (14, -17), (28, -33), (34, -53), (26, -73), (31, -89)), hd=(-51, -58, .02), jaw=.5, eyes=.5, tongue=((-68, -50), (-76, -46), (-82, -49)), a1=((-22, -9), (-40, -1), 0.), a2=((-42, -15), (-52, -2), 0.), hot=.35), dict(sp=((-34, -53), (-37, -37), (-27, -20), (-6, -13), (15, -18), (28, -34), (35, -54), (28, -74), (36, -89)), hd=(-41, -63, .04), jaw=.16, tongue=None, a1=((-14, -11), (-29, -4), .2), a2=((-36, -16), (-44, -2), 0.), smile=.6), dict(new=1, hd=(-34, -66, .04), smile=.9, sp=((-28.5, -55), (-33, -39.4), (-24.5, -21), (-4, -13), (15, -18), (28, -34), (34.6, -54), (26, -74), (33, -89.6))))
def attack(i):
    f = idle(0) if i == 0 else figure(**{**AT[i], 'wave': i / 5})
    if i in (4, 5, 6):
        x, y = CX + AT[i]['tongue'][-1][0], GROUND + AT[i]['tongue'][-1][1]
        if i == 4: f.glow(np.maximum(tongue(x - 1, y + 5, 15, 5, 7, .2), tongue(x + 5, y + 3, 10, 4, 6, .6)), FIRE)
        if i == 5: f.glow(blast(x - 3, y - 1, 21, 1.15, 4) * (~f.solid | (np.hypot(X - x, Y - y) < 5)), FIRE); [f.glow(tongue(x + 12 + 11 * k, y - 1 - k, 9 - k, 2.8, 5, .3 * k) * (~f.solid), FIRE) for k in range(4)]; dust(f, CX - 52, GROUND - 1, 5, 14, .7, 2)
        if i == 6: f.glow(np.maximum(blast(x - 2, y - 12, 17, .5, 7) * (~f.solid), tongue(x, y + 4, 12, 4, 3, .5)), FIRE); sparks(f, [(x + 14 * math.cos(k * 1.2) - 4, y - 16 - 14 * abs(math.sin(k * 1.7)), 1.1) for k in range(7)], FIRE)
    return f
BED = dict(sp=((-26., -25.), (-17., -15.), (-3., -12.), (13., -13.), (27., -11.), (39., -8.), (50., -7.), (60., -11.), (66., -20.)), roll=-58., hd=(-38., -29., .52), a1=((-14., -43.), (-28., -32.), None), a2=((-22., -44.), (-34., -34.), None), l1=((24., -38.), (39., -34.), -.7), l2=((16., -33.), (9., -3.), 0.), eyes=.05, smile=2.)
CT = steps(BASE, None, dict(eyes=.35, smile=1.4, hd=(-30, -69, .16), hot=.6, a1=((-12, -14), (-28, -13), .5)), dict(sp=((-15, -56), (-20, -40), (-16, -22), (-1, -13), (16, -16), (31, -27), (42, -43), (46, -61), (57, -72)), hd=(-17, -68, .36), roll=30., eyes=.08, a1=((-18, -34), (-32, -40), .8), a2=((-24, -32), (-38, -34), .6), hot=.9), dict(sp=((-21, -38), (-18, -23), (-6, -14), (11, -13), (25, -13), (38, -15), (50, -21), (61, -30), (71, -36)), roll=-20., hd=(-30, -46, .5), a1=((-24, -30), (-38, -36), .8), a2=((-26, -26), (-42, -28), .6), l1=((25, -26), (32, -10), 0.), l2=((14, -24), (8, -3), 0.)), dict(BED, hot=.3), dict(l1=((24, -39), (40, -37), -.9), hd=(-38, -29.6, .54)), dict(l1=((24, -38), (39, -33), -.6), hd=(-38, -29, .52)), dict(l1=((24, -39), (40, -37), -.9), hd=(-38, -29.6, .54)), dict(l1=((24, -38), (39, -33), -.6), hd=(-38, -29, .52), eyes=.3), dict(sp=((-20, -45), (-23, -30), (-14, -17), (3, -12), (19, -14), (33, -20), (44, -31), (52, -44), (62, -52)), roll=5., hd=(-25, -55, .3), eyes=.45, a1=((-20, -22), (-34, -18), .5), a2=((-30, -18), (-42, -14), .4), l1=((25, -17), (22, -2), 0.), l2=((30, -20), (26, -3), 0.), hot=.9, smile=1.5), dict(new=1, hot=.6, smile=1.4, hd=(-32, -68, .08), sp=((-25, -56), (-31, -40), (-24, -21), (-4, -13), (15, -18), (29, -33), (37, -52), (30, -72), (39, -86))), None)
def cast(i):
    if i in (0, 11): return idle(0)
    f = figure(**{**CT[i], 'wave': i / 5})
    if 3 <= i <= 9:                                               # and the fire comes, and holds him, like a warm bath
        k = {3: .45, 4: .8, 5: 1.05, 6: 1., 7: 1.08, 8: .9, 9: .45}[i]; hot = np.zeros((H, W))
        for j in range(15): x = -56 + 8.4 * j + 2 * math.sin(j * 3.1); hot = np.maximum(hot, tongue(CX + x, GROUND - 1, k * (22 + 24 * math.sin(math.pi * (j + .5) / 15) ** 1.2 * (.72 + .28 * math.sin(j * 2.3 + i * 1.5))), 6.6, 4 * math.sin(i + j), i * .21 + j * .37))
        low = np.zeros((H, W))
        for j in range(12): low = np.maximum(low, tongue(CX - 46 + 9 * j + 3 * math.sin(j + i), GROUND + 1, k * (7 + 3 * math.sin(j * 1.9 + i * 1.3)), 3.6, 2, i * .3 + j * .2))
        f.glow(hot * (~f.solid), FIRE); f.glow(low, FIRE)
        sparks(f, [(CX - 50 + (j * 37 + i * 11) % 104, GROUND - 34 - (j * 23 + i * 17) % 44, 1.) for j in range(8) if not f.solid[int(GROUND - 34 - (j * 23 + i * 17) % 44), int(CX - 50 + (j * 37 + i * 11) % 104)]], FIRE)
    return f
HT = steps(BASE, dict(sp=((-10, -62), (-17, -46), (-14, -26), (2, -14), (19, -18), (33, -32), (45, -48), (52, -66), (64, -76)), hd=(-8, -76, .42), eyes=1., smile=-.6, jaw=.35, a1=((-18, -26), (-32, -30), .7), a2=((-22, -24), (-36, -20), .5), hot=0., roll=46.), dict(sp=((0, -62), (-10, -48), (-9, -28), (5, -14), (22, -17), (37, -29), (50, -43), (61, -58), (74, -64)), hd=(4, -76, .55), jaw=.5, a1=((-14, -32), (-27, -39), .9), a2=((-18, -28), (-33, -27), .7), roll=36.), dict(sp=((-10, -59), (-18, -44), (-15, -24), (2, -13), (19, -17), (33, -31), (43, -49), (46, -68), (57, -80)), hd=(-9, -71, .16), jaw=0., eyes=1., smile=-1., a1=((-6, -9), (-18, -1), 0.), a2=((-24, -16), (-32, -2), 0.), roll=56., hot=.1, tl=-1.), dict(sp=((-17, -57), (-24, -41), (-19, -22), (-1, -13), (17, -18), (30, -33), (38, -53), (34, -73), (42, -88)), hd=(-19, -69, .02), smile=0., eyes=.7, tl=0.), dict(sp=((-23, -56), (-29, -40), (-22, -21), (-3, -13), (16, -18), (29, -34), (35, -54), (28, -74), (35, -90)), hd=(-26.6, -68, .02), eyes=.5, smile=.5, a1=((-9, -9), (-21, -1), 0.), a2=((-30, -16), (-38, -2), 0.), roll=64., hot=.2), dict(new=1, eyes=.45, smile=.8, hd=(-30.6, -67, .03)), None)
def hurt(i): return idle(0) if i == 6 else figure(**{**HT[i], 'wave': i / 6})
FLAT = dict(sp=((-24., -13.), (-13., -11.), (0., -11.), (15., -12.), (29., -10.), (40., -7.), (51., -5.), (62., -4.), (74., -3.)), roll=-74., hd=(-38., -13., .30), a1=((-14., -30.), (-22., -38.), 1.5), a2=((-4., -30.), (-8., -39.), 1.4), l1=((22., -30.), (30., -38.), 2.4), l2=((30., -27.), (40., -33.), 2.6))
DT = steps(BASE, dict(HT[0]), dict(HT[1]), dict(HT[2], hot=0., jaw=.2), dict(sp=((-14, -55), (-22, -40), (-18, -22), (-1, -13), (17, -17), (31, -30), (42, -46), (48, -64), (60, -73)), hd=(-15, -67, -.04), jaw=0., cold=1., smile=-1.4, eyes=.9, tl=.6), dict(sp=((-13, -50), (-21, -36), (-17, -20), (0, -12), (18, -15), (33, -23), (46, -34), (57, -46), (70, -51)), hd=(-15, -62, -.12), eyes=.6, smile=-.6), dict(sp=((-12, -40), (-16, -26), (-8, -15), (7, -12), (22, -13), (36, -15), (49, -19), (61, -24), (73, -24)), hd=(-18, -50, .2), roll=10., eyes=.4, a1=((-18, -26), (-31, -30), .8), a2=((-20, -20), (-34, -20), .6), l1=((27, -20), (26, -4), 0.), l2=((32, -20), (34, -5), 0.)), dict(FLAT, hd=(-34, -20, .5), eyes=.3, smile=0.), dict(FLAT, eyes=.12, smile=.4, jaw=.12), dict(tongue=((-56, -11), (-60, -5), (-63, -3)), eyes=.05, jaw=.25), dict(a1=((-14, -29), (-23, -36), 1.4), l1=((22, -29), (31, -36), 2.3)), dict())
def death(i):
    f = figure(**{**DT[min(i, len(DT) - 1)], 'wave': i / 9})
    if 3 <= i <= 9:                                               # his fire goes out: that is all it was
        a = [curve([(CX + x, GROUND + y) for x, y in DT[min(i, len(DT) - 1)]['sp']], v) for v in (.12, .34, .56, .76)]
        for n, q in enumerate(a): k = max(0, 1 - abs(i - 5.5) / 5); f.smoke([(q[0] + 3 * math.sin(j * .9 + n + i * .6) + (1.4 if i < 6 else 0) * j, q[1] - 12 - 4 * j - 2 * (i - 3), (2.6 + .8 * j) * k, .95) for j in range(6)], COOL[1:], seed=n + 2)
    if i == 6: dust(f, CX + 6, GROUND - 1, 9, 46, .9, 3)
    f.gone = {11: .10, 12: .27, 13: .47, 14: .68, 15: .90, 16: 9}.get(i, 0); return f
CLIPS = dict(idle=(idle, 24), attack=(attack, 10), cast=(cast, 12), hurt=(hurt, 7), death=(death, 17)); STRIKES = dict(attack=[5]); VOICE, LIGHT, BITS = 'salamander', FIRE, SKIN
