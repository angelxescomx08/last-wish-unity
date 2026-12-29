"""Garza Mortuoria: she attends every funeral on one leg, dressed for it, very still. Some of them were not planned."""
import kit; CANVAS = (276, 172, 174, 152); kit.canvas(*CANVAS)
from kit import *
ASH = ramp('141a30', '38486a', '6e88a8', 'a8c0d0', 'e6eef0'); COAT = ramp('08070f', '1c1a2e', '35324f', '575478', '8a88a8'); BEAK = ramp('3c1c1c', '94502a', 'dc963a', 'ffd880'); SHANK = ramp('1c1622', '54444c', '8c7868', 'c8b48c'); LEAF = ramp('0c241c', '24563a', '4c8c48', '96c462'); LILY = ramp('54307a', 'a070c8', 'dcb8ec', 'fff6ff'); RIBBON = ramp('2c0a3c', '6a1f78', 'b044a8', 'f090d0'); BONE = ramp('3a3040', '8c7c70', 'd0c09c', 'f6eed0'); WISP = ramp('1e4a2c', '5ca03c', 'c4ec58', 'faffc8'); EYE = ramp('5a2408', 'd87c10', 'ffd440', 'fffbd0')
PALETTE = ASH + COAT + BEAK + SHANK + LEAF + LILY + RIBBON + BONE
#  b: her body (centre and turn); knee: how far back the joint of the leg goes; neck: two points between the shoulders and the head; head: where, its turn (0: the beak to the left, level); jaw; crest: how far the two plumes trail; w1, w2: near and far wing (wrist from the shoulder, angle of the first and the last feather, their length); l2: the leg she never puts down (joint, foot); wre: the wreath (from the root of the neck, or loose on the paper); fly: the glow-worm; down: feathers in the air
BASE = dict(b=(6., -55., 0.), knee=4., neck=((-20., -62.), (-10., -80.)), head=(-14., -94., -.10), jaw=0., eyes=.8, brow=.3, crest=(0., 0.), w1=((9., 1.), .50, 1.34, 42.), w2=((10., 0.), .36, 1.0, 34.), l2=((-9., -37.), (1., -32.)), curl=1., wre=(0., 0., 0.), lwre=0, fly=None, down=(), sunk=0., leaf=0., puff=0., foot=(0., -13.))
def figure(**kw):
    p = dict(BASE); p.update(kw); f = Fig(); G = lambda q: (CX + q[0], min(GROUND + .5, GROUND + q[1])) + tuple(q[2:]); bx, by, br = p['b']; B_ = about((bx, by), br); B = lambda *L: [G(B_((bx + q[0], by + q[1])) + tuple(q[2:])) for q in L]; free = np.ones((H, W), bool); pf = p['puff']; barb = lambda s=0: .20 * (noise(X * .24 + s, Y * .9, 8) - .5)
    def wing(w, root, lo, n=8):                                   # quills, coverts and shoulder: folded it is the tail of a coat, open it is the whole hearse
        a = B(root)[0]; (dx, dy), a0, a1, L = w; k = (a[0] + dx, a[1] + dy); op = min(1, abs(a1 - a0) / 1.6)
        for i in range(n):
            t = i / (n - 1.); an = a0 + (a1 - a0) * t; q = (k[0] + (a[0] - k[0]) * t * .8, k[1] + (a[1] - k[1]) * t * .8); l = L * (1 - .34 * t - .10 * (1 - t) ** 3); c, s = math.cos(an), math.sin(an); w_ = 3.6 + 1.2 * op; e = (q[0] + c * l, q[1] + s * l); e = (e[0], min(GROUND, e[1]))
            m = f.form([(q[0] - s * -1.6, q[1] + c * -1.6), (q[0] + c * l * .55 + s * w_, q[1] + s * l * .55 - c * w_), (e[0] + s * w_ * .5, e[1] - c * w_ * .5), e + (1,), (q[0] + c * l * .8 - s * w_ * .9, q[1] + s * l * .8 + c * w_ * .9), (q[0] + c * l * .35 - s * w_ * .8, q[1] + s * l * .35 + c * w_ * .8)], COAT, 3, lo - .16 + .10 * (1 - t), add=barb(i)); f.stroke([(q[0] + c * l * .3, q[1] + s * l * .3), (q[0] + c * l * .92, min(GROUND, q[1] + s * l * .92))], COAT[3 if lo > -.05 else 2], .45, m)
        for i in range(6):
            t = i / 5.; an = a0 + (a1 - a0) * (t * .92 + .04); q = (k[0] + (a[0] - k[0]) * t * .9, k[1] + (a[1] - k[1]) * t * .9); l = L * (.56 - .12 * t); c, s = math.cos(an), math.sin(an); w_ = 4.2 + .8 * op
            f.form([(q[0] + s * 2, q[1] - c * 2), (q[0] + c * l * .6 + s * w_, q[1] + s * l * .6 - c * w_), (q[0] + c * l, min(GROUND, q[1] + s * l)), (q[0] + c * l * .6 - s * w_, q[1] + s * l * .6 + c * w_), (q[0] - s * 2, q[1] + c * 2)], COAT, 3, lo + .02 + .06 * (i % 2), add=barb(i + 3), line=COAT[0])
        f.limb([(a[0] - 2, a[1]), ((a[0] + k[0]) / 2, (a[1] + k[1]) / 2 - 1.5), k], (7.2, 6.2, 4.6), COAT, lo + .02, lambda q, d: .20 * (noise(X * .5, Y * .8, 4) - .5), n=30)
        for i in range(3): t = .2 + .3 * i; q = (a[0] + (k[0] - a[0]) * t, a[1] + (k[1] - a[1]) * t); f.stroke([(q[0] - 3.4, q[1] + 1), (q[0], q[1] + 4), (q[0] + 3.4, q[1] + 1)], COAT[4] if lo > -.05 else COAT[3], .5)
    # what she stands on: somebody who also thought she was a branch
    sk = 1 - p['sunk']
    f.form([G(q) for q in ((-10, -3), (-12.6, -7), (-10, -12.6), (-2, -15), (7, -13.4), (12, -7.6), (10, -2), (6, 0), (-2, -1))], BONE, 8, .06, .14); f.form([G(q) for q in ((-10.6, -3), (-9.4, .6), (0, .6), (1.4, -2.4), (-4, -3))], BONE, 3, .08)
    for x, y, w, h in ((-7.4, -6.6, 2.3, 2.7), (-.4, -6.4, 2.9, 2.9)): f.flat(np.hypot((X - CX - x) / w, (Y - GROUND - y) / h) < 1, BONE[0])
    f.flat(poly([G((-4.6, -4.6)), G((-3.2, -2.6)), G((-5.6, -2.6))]), BONE[0]); [f.flat((np.abs(X - CX + x) < .5) & (np.abs(Y - GROUND + 1) < 1.4), BONE[1]) for x in (8, 5.6, 3.2, .8)]; f.stroke([G((4, -13)), G((5, -9)), G((8, -7))], BONE[1], .5)
    for x, y, r in ((7, -12.6, 2.6), (10.6, -9.6, 2.4), (12.4, -4.6, 2.4), (13.6, -1, 2.2), (-13.4, -.8, 1.9), (17, -.6, 1.6)): f.orb(*G((x, y)), r, r * .75, LEAF, .08)
    def leg(h, j, t, lo, cr, n=3):                                # two straws and a knot; the toes hold on
        h, j, t = B(h)[0], G(j), G(t); f.limb([h, ((h[0] * .4 + j[0] * .6), (h[1] * .4 + j[1] * .6)), j], (3.8, 2., 1.6), SHANK, lo, n=30); f.limb([j, t], (1.5, 1.4), SHANK, lo + .06, n=26); f.orb(j[0], j[1], 2.3, 2.2, SHANK, lo + .08)
        for a, L in (((-9.5, 2.2), 1), ((-5, 3.2), 1), ((7, 2.2), 1)) if not cr else (((-4, 5), 1), ((-1, 6), 1), ((3, 5), 1)): e = (t[0] + a[0], min(GROUND, t[1] + a[1])); f.limb([t, ((t[0] + e[0]) / 2 + (0 if cr else a[0] * .12), (t[1] + e[1]) / 2 - (0 if cr else 1.4)), e], (1.4, 1.2, .8), SHANK, lo + .1, n=14); f.orb(e[0], e[1] - .3, .9, .9, COAT, .1, line=SHANK[0])
    if p['w2'][3] and (p['w2'][1] < 0 or p['w2'][2] - p['w2'][1] > 1.2): wing(p['w2'], (-2, -7), -.16)
    # the wreath, the half behind the neck
    n1, n2 = (G(q) for q in p['neck']); hx_, hy_, r = p['head']; ho = G((hx_, hy_)); K_ = about(ho, r); N = [B((-10, -4))[0], n1, n2, K_((ho[0] + 3, ho[1] + 1.6))]; r0 = curve(N, .27); wx, wy, wr = p['wre']; wo = (CX + wx, min(GROUND - 4, GROUND + wy)) if p['lwre'] else (r0[0] + wx + 1.4, r0[1] + wy + 5); wr = wr + (0 if p['lwre'] else .30 + br * .6); rx, ry = 10.4, 8.6; E = lambda k: about(wo, wr)((wo[0] + rx * math.cos(k), wo[1] + ry * math.sin(k)))
    def garland(ks):
        for k in ks:
            z = E(k); a = k + 1.57 + wr
            for s in (-1, 1): f.form([z, (z[0] + math.cos(a + .7 * s) * 4, z[1] + math.sin(a + .7 * s) * 4), (z[0] + math.cos(a + .35 * s) * 7.4, z[1] + math.sin(a + .35 * s) * 7.4, 1), (z[0] + math.cos(a) * 3, z[1] + math.sin(a) * 3)], LEAF, 2, .08 - .10 * (s > 0), line=LEAF[0])
        for i, k in enumerate(ks[1::2]): z = E(k + .1); [f.orb(z[0] + 2. * math.cos(q * tau / 5 + k), z[1] + 2. * math.sin(q * tau / 5 + k), 1.7, 1.7, LILY, .20, line=LILY[0]) for q in range(5)]; f.flat(np.hypot(X - z[0], Y - z[1]) < 1.1, BEAK[2])
    if not p['lwre']: garland(np.linspace(math.pi * 1.1, math.pi * 1.9, 5))
    # belly and thigh
    h0 = p['foot']; hip = (3, 9)
    if p['sunk'] < .8: leg((0, 9), p['l2'][0], p['l2'][1], -.10, p['curl'] > .5)
    if p['sunk'] < .8: hh = B(hip)[0]; leg(hip, ((hh[0] - CX + h0[0]) / 2 + p['knee'], (hh[1] - GROUND + h0[1]) / 2 + 2), h0, .04, False)
    f.form(B((-17, -4), (-15.6, 5), (-8, 13 + pf), (4, 14.6 + pf), (16, 10), (28, 14), (24, 4), (12, -9), (-4, -13), (-13, -11)), ASH, 9, .02, add=barb())
    for x, l in ((-12, 9), (-8.4, 13), (-4.6, 15), (-.6, 14), (3.4, 11)): f.form(B((x - 2.4, 4), (x + 1.8, 4), (x + 1.4, 4 + l * .6), (x - 1.2, 5 + l, 1), (x - 2.8, 4 + l * .5)), ASH, 2, .16, line=ASH[1])
    wing(p['w1'], (-5, -7), .04)
    # neck: an S that is always about to become an I
    K = lambda *L: [K_((ho[0] + a, ho[1] + b)) + tuple(z) for a, b, *z in L]; j = p['jaw']
    m, q, d = f.limb(N, (7.4 + pf, 5.2, 4.2, 4.), ASH, .12, lambda q, d: .14 * (noise(X * .3, Y * .7, 5) - .5), n=90)
    for t in np.linspace(.22, .84, 8): c, c2 = curve(N, t), curve(N, t + .02); L = math.hypot(c2[0] - c[0], c2[1] - c[1]) or 1; u = ((c2[0] - c[0]) / L, (c2[1] - c[1]) / L); f.stroke([(c[0] + u[1] * 1.8, c[1] - u[0] * 1.8), (c[0] + u[1] * 1.8 + u[0] * 3, c[1] - u[0] * 1.8 + u[1] * 3)], COAT[2], .8, m)
    if not p['lwre']: garland(np.linspace(-.12 * math.pi, 1.12 * math.pi, 11))
    def ribbon(z, s):
        f.form([(z[0] - 2, z[1]), (z[0] + 2, z[1]), (z[0] + 1.6 + s, min(GROUND - 3, z[1] + 9)), (z[0] + 3.4 + 1.6 * s, min(GROUND, z[1] + 17), 1), (z[0] + .4 + 1.6 * s, min(GROUND - 1, z[1] + 14.6)), (z[0] - 2.4 + 1.6 * s, min(GROUND, z[1] + 17), 1), (z[0] - 2.4 + s, min(GROUND - 3, z[1] + 8))], RIBBON, 2, .06)
    z = E(1.57); s = p['crest'][0] * .25; ribbon((z[0] + 2.6, z[1] + 1), 2.4 + s); ribbon((z[0] - 1.6, z[1] + 1), -1.6 + s); f.orb(z[0], z[1] + .6, 2.8, 2.4, RIBBON, .18)
    if p['lwre']: garland(np.linspace(0, tau * .92, 12))
    # crest: two pen strokes that arrive late
    cx, cy = p['crest']; z = K((5, -4))[0]
    for a, b, w in ((22, 3, -.04), (19, 9, .06)): f.limb([z, (z[0] + a * .5 + cx * .4, z[1] - 1.6 + b * .3 + cy * .3), (z[0] + a + cx, z[1] + b + cy)], (2., 1.6, .6), COAT, .10 + w, n=26)
    # beak: more lance than beak
    J = about((-6, 1.6), -.5 * j); D = lambda *L: K(*[J(q) + tuple(q[2:]) for q in L])
    if j > .05: f.flat(poly(K((-5, 0), (-20, .4)) + D((-20, 2), (-5, 3))), RIBBON[1])
    f.form(D((-4, 1), (-14, 1.4), (-37, .4, 1), (-20, 4.), (-9, 5.2), (-3, 5)), BEAK, 3, -.10)
    f.form(K((-4, -3.6), (-12, -2.8), (-26, -.9), (-40, 1., 1), (-24, 1.8), (-10, 2.), (-3, 2.2)), BEAK, 3, .08); f.stroke(K((-9, -1.4), (-20, -.4), (-30, .4)), BEAK[3], .5); z = K((-11, -1))[0]; f.flat((np.abs(X - z[0]) < 1.4) & (np.abs(Y - z[1]) < .6), BEAK[0])
    h = f.form(K((-7, -2), (-5, -6), (1, -7.6), (7, -5.4), (8.4, 0), (5, 4.6), (-1, 5.4), (-6, 3.4)), ASH, 5, .20, .08); f.form(K((-6, -4.4), (-3, -7.4), (2, -8.4), (8, -6), (10, -2.4), (5, -3.4), (0, -4.6)), COAT, 3, .08)
    z = K((-2.6, -.8))[0]; f.flat((np.hypot((X - z[0]) / 4.2, (Y - z[1]) / 3.6) < 1) & h, COAT[0])
    if p['eyes'] > .06: f.eye(z[0], z[1], 3.4, 3., EYE, p['eyes'], -.35 - .4 * p['brow'] - r * .5, COAT[0], look=(-.4, .3), cut=h, k=.8); f.flat((np.hypot(X - z[0] + .5, Y - z[1] - .3) < 1.) & h, COAT[0])
    else: f.stroke([(z[0] - 3, z[1]), (z[0], z[1] + 1), (z[0] + 3, z[1])], ASH[2], .7)
    if p['leaf'] > 0:                                             # so still that she sprouts
        for t, sg in ((.35, 1), (.62, -1), (.86, 1)): c, c2 = curve(N, t), curve(N, t + .03); L = math.hypot(c2[0] - c[0], c2[1] - c[1]) or 1; u = ((c2[0] - c[0]) / L, (c2[1] - c[1]) / L); n = (-u[1] * sg, u[0] * sg); k = p['leaf'] * 8; f.form([(c[0] + n[0] * 3, c[1] + n[1] * 3), (c[0] + n[0] * (3 + k * .5) + u[0] * k * .5, c[1] + n[1] * (3 + k * .5) + u[1] * k * .5), (c[0] + n[0] * (3 + k) + u[0] * k * .6, c[1] + n[1] * (3 + k) + u[1] * k * .6, 1), (c[0] + n[0] * (3 + k * .7) + u[0] * k * .05, c[1] + n[1] * (3 + k * .7) + u[1] * k * .05)], LEAF, 2, .18)
    for x, y, a in p['down']: x, y = CX + x, min(GROUND - 1, GROUND + y); c, s = math.cos(a), math.sin(a); m = f.form([(x - 7 * c, y - 7 * s, 1), (x - 1 * c + 2.2 * s, y - 1 * s - 2.2 * c), (x + 6 * c, y + 6 * s, 1), (x - 1 * c - 2.2 * s, y - 1 * s + 2.2 * c)], COAT, 2, .22); f.stroke([(x - 6 * c, y - 6 * s), (x + 5 * c, y + 5 * s)], COAT[4], .45, m)
    if p['fly']: x, y, k = p['fly']; q = K((-38, -1))[0] if x is None else G((x, y)); f.glow(np.clip(1.15 - np.hypot(X - q[0], Y - q[1] + 1) / (1.6 + 1.6 * k), 0, 1) * k, WISP)
    low = Y > GROUND + 1; f.solid &= ~low; f.lit &= ~low; f.p = p; f.tip = K((-40, 1))[0]; return f
GLOW = {3: (34, -112, .5), 4: (27, -116, .7), 5: (19, -110, .8), 6: (13, -114, .9), 7: (4, -119, .9), 8: (-8, -114, 1.), 9: (-20, -110, 1.), 10: (-32, -108, 1.), 11: (-43, -106, 1.), 12: (-51, -100, 1.), 13: (None, 0, 1.), 14: (None, 0, 1.1), 15: (None, 0, .8), 16: (None, 0, 1.), 17: (-58, -101, 1.)}
def idle(i):                                                      # nothing moves; a glow-worm takes her for a branch; then something moves
    t, b, l, l2, l3 = sway(i); g = {16: (.5, -1., .12), 17: (3.4, 1.4, .10), 18: (-3., .6, .02), 19: (.6, -1.6, .16), 20: (.4, -1., .10), 21: (.2, 0., .04)}.get(i, (0., 0., 0.))
    return figure(b=(6, -55 - .45 * b, 0.), neck=((-20 - .2 * l + .3 * g[0], -62 - .5 * b), (-10 - .2 * l + .6 * g[0], -80 - .5 * b + .5 * g[1])), head=(-14 - .2 * l + g[0], -94 - .6 * b + g[1], -.10 + g[2]), jaw={17: .95, 18: .1}.get(i, 0.), eyes={19: .3, 20: .05, 21: .4}.get(i, 1. if i in (16, 17, 18) else .8), brow=1. if i in (16, 17, 18) else .3, crest=(1.2 * l3 - g[0], .8 * l3 + (2.5 if i in (18, 19) else 0)), w1=((9, 1 - .3 * b), .50 + .010 * b, 1.34, 42), fly=GLOW.get(i))
AT = steps(BASE, None, dict(b=(9, -53, .06), knee=6, neck=((-17, -65), (-3, -77)), head=(-8, -90, -.08), brow=.7, crest=(-3, 1), w1=((10, -1), .45, 1.32, 42)), dict(b=(12, -51, .13), knee=8, neck=((-13, -70), (5, -73)), head=(-1, -84, -.03), brow=1., eyes=.9, w1=((12, -6), .30, 1.28, 42), l2=((-6, -38), (4, -34)), crest=(-5, 2)), dict(b=(15, -48, .20), knee=11, neck=((-11, -71), (10, -68)), head=(3, -78, .02), eyes=1.15, brow=1.3, w1=((13, -9), .22, 1.24, 43), crest=(-6, 4)),
    dict(b=(-1, -56, -.18), knee=3, neck=((-30, -70), (-34, -74)), head=(-46, -72, -.02), eyes=1., jaw=0., w1=((15, -20), -.75, .62, 46), w2=((8, -25), -1.3, -.05, 44), l2=((2, -36), (13, -34)), curl=0, crest=(6, -17), wre=(3, -1, -.2)), dict(b=(-13, -54, -.40), knee=-1, neck=((-38, -61), (-54, -58)), head=(-71, -55, -.05), brow=1.5, w1=((19, -19), -.62, .55, 52), w2=((12, -26), -1.1, -.12, 50), l2=((8, -40), (24, -38)), crest=(9, -19), wre=(6, 1, -.4), down=((22, -92, .4),)), dict(b=(-12, -54, -.38), head=(-68, -55, -.03), neck=((-37, -61), (-52, -59)), w1=((19, -16), -.45, .60, 51), w2=((12, -23), -.9, -.02, 49), crest=(6, -11), wre=(2, 1, .1), down=((28, -80, 1.1), (6, -96, 2.))),
    dict(b=(0, -55, -.12), knee=2, neck=((-26, -66), (-24, -82)), head=(-32, -90, -.02), eyes=.9, brow=.7, w1=((13, -7), .05, 1., 45), w2=((10, -8), -.2, .7, 40), l2=((-2, -38), (8, -34)), crest=(-6, 2), wre=(-1, 0, .1), down=((34, -58, 1.9), (10, -72, 2.8))), dict(b=(5, -55, -.02), knee=4, neck=((-21, -63), (-13, -81)), head=(-18, -94, -.12), w1=((10, 0), .38, 1.28, 43), w2=BASE['w2'], l2=BASE['l2'], curl=1., crest=(-2, 1), wre=(0, 0, 0.), eyes=.8, brow=.3, down=((38, -34, 2.7), (16, -44, 3.6))), dict(BASE, crest=(1, 0), down=((40, -10, 3.2), (18, -18, 4.2))))
def attack(i):
    f = idle(0) if i == 0 else figure(**AT[i])
    if i == 3: x, y = f.tip; f.glow(np.maximum(np.where((np.abs(X - x + 1) < .8) & (np.abs(Y - y) < 7), 1 - np.abs(Y - y) / 9, 0), np.where((np.abs(Y - y) < .8) & (np.abs(X - x + 1) < 7), 1 - np.abs(X - x + 1) / 9, 0)), STEELARC)
    if i in (4, 5, 6):                                             # one straight line in the air, that is all anybody sees
        x, y = f.tip; L = (34, 60, 40)[i - 4]; k = (.6, 1., .5)[i - 4]; q = (X - x) / L; f.glow(np.where((q > 0) & (q < 1) & ((np.abs(Y - y - 7 - 5 * q) < 1.1 * (1 - q) + .3) | (np.abs(Y - y + 7 + 5 * q) < 1.1 * (1 - q) + .3)), k * (1 - .7 * q), 0) * (~f.solid), STEELARC)
    if i == 5: x, y = f.tip; f.glow(np.maximum(blast(x - 1, y, 11, .9, 4, 1.), np.where((np.abs(Y - y) < 1.5 * (1 - np.abs(X - x) / 22)) | (np.abs(X - x + 1) < 1.6 * (1 - np.abs(Y - y) / 24)), 1., 0)) * (~f.solid), STEELARC)
    return f
POST = dict(b=(4., -50., .86), knee=5., neck=((-3., -73.), (0., -86.)), head=(-1., -98., 1.36), w1=((3., 7.), 1.16, 1.60, 40.), w2=((10., 0.), .36, 1., 0.), l2=((-5., -34.), (4., -30.)), crest=(-7., 6.))
CT = steps(BASE, None, dict(b=(6, -54, .10), neck=((-18, -66), (-8, -83)), head=(-12, -97, .10), eyes=.6, w1=((8, 2), .66, 1.40, 42)), dict(b=(5, -53, .38), neck=((-12, -70), (-5, -86)), head=(-8, -99, .62), eyes=.35, brow=0., w1=((6, 4), .86, 1.50, 41), crest=(-3, 3)), dict(POST, eyes=.1, leaf=.25, fly=(26, -122, .6)), dict(sq=1, eyes=0., leaf=.7, fly=(16, -134, .9)), dict(leaf=1., fly=(4, -139, 1.)), dict(fly=(-9, -140, 1.1)), dict(eyes=.45, brow=.8, fly=(-8, -139, 1.)), dict(eyes=.7, brow=1., leaf=.9, fly=(-20, -132, .8)), dict(b=(5, -53, .40), neck=((-12, -70), (-5, -86)), head=(-8, -99, .60), leaf=.4, w1=((6, 4), .86, 1.50, 41), crest=(4, -2), fly=(-32, -122, .5)), dict(b=(6, -55, .10), neck=((-19, -65), (-9, -82)), head=(-13, -96, .02), leaf=0., w1=((8, 2), .62, 1.38, 42), eyes=.8, brow=.5, crest=(2, -1), fly=None), None)
def cast(i):
    if i in (0, 11): return idle(0)
    f = figure(**{k: v for k, v in CT[i].items() if k != 'sq'})
    if 4 <= i <= 8:                                                # corpse candles come to look at her
        k = (.6, .85, 1., .85, .55)[i - 4]
        for q in range(5): a = q * tau / 5 + i * .42; x, y = CX + 3 + 36 * math.cos(a), GROUND - 34 - 12 * q % 40 + 6 * math.sin(a * 2); f.glow(tongue(x, y, 11 + 2 * math.sin(i + q), 3.2, 2 * math.sin(i * 1.3 + q), i * .21 + q * .3) * k * (~f.solid), WISP)
        f.glow(np.where((np.abs(np.hypot((X - CX - 1) / (30 + 2 * (i - 4)), (Y - GROUND + 2) / 5.) - 1) < .12) & (Y < GROUND + 1), .6 * k, 0) * (~f.solid), WISP)
    return f
HT = steps(BASE, dict(b=(14, -60, .26), knee=8, neck=((-7, -72), (3, -88)), head=(1, -102, .42), jaw=1., eyes=1.2, brow=-.8, w1=((14, -16), -.5, 1.05, 42), w2=((9, -21), -1.2, .1, 40), l2=((-6, -42), (-15, -36)), curl=0, foot=(6, -21), crest=(-8, -4), wre=(-3, 2, .4), down=((-22, -84, .5), (38, -96, 1.6), (4, -112, 2.6))), dict(b=(20, -62, .36), head=(9, -105, .56), neck=((0, -76), (10, -92)), jaw=1.1, foot=(11, -24), l2=((0, -44), (-9, -40)), w1=((14, -20), -.8, .8, 43), w2=((9, -24), -1.5, -.2, 41), crest=(-6, 3), wre=(-5, 3, .6), down=((-32, -76, 1.2), (48, -90, 2.4), (6, -114, 3.4))), dict(b=(15, -58, .16), head=(-3, -97, .10), neck=((-9, -68), (0, -83)), jaw=.3, eyes=1., foot=(7, -19), l2=((-1, -40), (-8, -34)), w1=((12, -8), 0., 1.05, 43), w2=((10, -10), -.5, .5, 38), crest=(3, 4), wre=(0, 1, .2), down=((-38, -56, 2.), (54, -66, 3.2), (12, -96, 4.2))),
    dict(b=(9, -53, .04), knee=6, head=(-10, -91, -.10), neck=((-17, -62), (-6, -77)), jaw=0., eyes=.8, brow=1., foot=(0, -13), l2=((-7, -36), (2, -31)), curl=1., w1=((10, 0), .40, 1.3, 42), w2=BASE['w2'], crest=(3, -1), wre=(0, 0, 0.), down=((-40, -34, 2.8), (52, -40, 4.), (18, -70, 5.))), dict(b=(7, -54, .01), knee=5, head=(-13, -93, -.12), neck=((-19, -61), (-9, -79)), w1=BASE['w1'], l2=BASE['l2'], crest=(-1, 0), down=((-44, -12, 3.1), (56, -14, 4.8), (20, -40, 5.8))), dict(b=BASE['b'], knee=4, head=BASE['head'], neck=BASE['neck'], brow=.7, crest=(0, 0), down=((-45, -1, 3.14), (57, -1, 6.28), (24, -14, 6.4))), None)
def hurt(i): return idle(0) if i == 6 else figure(**HT[i])
SHED = ((-34, -78, .6), (46, -92, 1.8), (14, -120, 2.6), (62, -70, .2))
fall = lambda k: tuple((x + 6 * math.sin(k * 5 + j * 2), min(-1., y + 74 * k + 8 * math.sin(k * 7 + j)), a * max(0, 1 - k) + (3.14 if y + 74 * k > -2 else 1.2 * math.sin(k * 6 + j))) for j, (x, y, a) in enumerate(SHED))
FLOOR = dict(sunk=1., knee=0., w1=((13., 3.), .06, .62, 46.), w2=((-12., 6.), 3.10, 1.75, 34.))
DT = steps(BASE, dict(HT[0]), dict(HT[1]), dict(b=(9, -60, .12), knee=4, neck=((-10, -74), (-4, -92)), head=(-8, -106, .30), jaw=.8, eyes=1.1, brow=-1., foot=(0, -13), l2=((-7, -44), (-14, -38)), curl=0, w1=((15, -18), -.7, .9, 46), w2=((8, -24), -1.6, -.2, 43), crest=(5, -4), wre=(0, 1, .1)), dict(b=(7, -52, .06), knee=9, neck=((-16, -68), (-10, -86)), head=(-16, -98, .05), jaw=.4, eyes=.7, w1=((15, -12), -.2, 1., 47), w2=((6, -18), -1.9, -.7, 40)), dict(b=(6, -42, .04), knee=14, neck=((-18, -62), (-18, -78)), head=(-27, -86, -.30), jaw=.2, eyes=.45, l2=((-9, -27), (-16, -20)), w1=((15, -5), .05, .95, 47), w2=((-4, -14), -2.6, -1.4, 36), wre=(0, 2, .1)), dict(b=(6, -31, .02), knee=18, neck=((-20, -56), (-27, -68)), head=(-37, -68, -.75), jaw=0., eyes=.2, l2=((-12, -16), (-18, -8)), w1=((14, 0), .10, .85, 47), w2=((-9, -4), 3.4, 2.2, 35), wre=(-3, 5, 0.)),
    dict(FLOOR, b=(6, -21, .0), neck=((-19, -47), (-33, -53)), head=(-42, -44, -1.15), eyes=.0, crest=(-10, -12), lwre=1, wre=(-14, -34, -.4)), dict(b=(6, -16, .0), neck=((-18, -40), (-33, -42)), head=(-41, -28, -1.42), wre=(4, -33, .3), crest=(-14, -14)), dict(b=(6, -15, .0), neck=((-18, -39), (-33, -41)), head=(-41, -26, -1.46), wre=(15, -27, .10), crest=(-13, -10)), dict(wre=(16, -26, .16), crest=(-14, -8)), dict(wre=(16, -26, .14)))
DGLOW = {6: (52, -84, .5), 7: (40, -74, .8), 8: (28, -58, 1.), 9: (20, -46, 1.), 10: (16, -39, 1.1), 11: (16, -38, 1.1), 12: (16, -38, 1.), 13: (16, -38, .9), 14: (16, -38, .8), 15: (16, -38, .6)}
def death(i):
    f = figure(**{**DT[min(i, len(DT) - 1)], **(dict(down=fall((i - 2) / 8.), fly=DGLOW.get(i)) if i > 1 else {})})
    if i in (6, 7): dust(f, CX + 6, GROUND - 1, 10, 50, 1. if i == 6 else .6, 4)
    f.gone = {11: .10, 12: .27, 13: .47, 14: .68, 15: .90, 16: 9}.get(i, 0); return f
CLIPS = dict(idle=(idle, 24), attack=(attack, 10), cast=(cast, 12), hurt=(hurt, 7), death=(death, 17)); STRIKES = dict(attack=[5]); VOICE, LIGHT, BITS = 'crow', WISP, COAT
