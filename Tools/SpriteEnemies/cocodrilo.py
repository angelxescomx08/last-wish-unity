"""Cocodrilo de Alcantarilla: he went down the toilet the size of a finger. He kept the seat, and the duck. He remembers the address."""
import kit; CANVAS = (288, 136, 172, 116); kit.canvas(*CANVAS)
from kit import *
PALE = ramp('241c3c', '55487a', '8f82ac', 'c4b6c8', 'efe6e6'); BACK = ramp('3a2050', '7c4a78', 'bc8098', 'eebcb8'); BELLY = ramp('6c4468', 'bc8894', 'f0c8b4', 'fff0d8'); SEAT = ramp('220e18', '64281e', 'a4562a', 'dc9444', 'fad48c'); SEWER = ramp('0c2620', '1e5632', '56a03a', 'b4e05c', 'f0ffb0'); MAW = ramp('360a20', '8a2242', 'd65c78', 'ffa8b0'); TOOTH = ramp('9a8478', 'e8dcc0', 'fffdf0'); DUCK = ramp('7a3408', 'e09a14', 'ffd838', 'fff8a0'); BILL = ramp('6c1c0c', 'd8501c', 'ff9040'); CHAIN = ramp('2a2c44', '6c7490', 'bcc6d4'); EYE = ramp('4c0616', 'd01e34', 'ff6a50', 'ffdcb8')
PALETTE = PALE + BACK + BELLY + SEAT + SEWER + MAW + TOOTH + DUCK + BILL + CHAIN
W_ = (10.5, 13.4, 13.2, 9., 6.2, 4.4, 2.8, 1.)
#  sp: his back, from the neck to the tip of the tail; head: the hinge of his jaws and its turn; fl: 1 on his feet, -1 belly up, between them he is rolling; f1..f4: near fore, near hind, far fore, far hind foot; duck: where it sits (x, y, turn) from its place on his back, or on the paper with loose=1; water: how high the sewer rises; pull: how the chain swings
BASE = dict(x=0., y=0., sp=((-9., -23.), (7., -24.), (24., -20.), (37., -14.), (46., -14.), (51., -27.), (44., -40.), (48., -53.)), head=(-19., -27., .06), jaw=.42, eyes=.9, brow=0., fl=1., f1=(-6., 0.), f2=(27., 0.), f3=(-19., 0.), f4=(14., 0.), duck=(0., 0., 0.), loose=0, water=0., wave=0., pull=0., lid=0., drips=0., seat=0., tongue_=0.)
def figure(**kw):
    p = dict(BASE); p.update(kw); f = Fig(); ox, oy = CX + p['x'], GROUND - p['y']; G = lambda q: (ox + q[0], min(GROUND + .6, oy + q[1])) + tuple(q[2:]); fl = p['fl']; free = np.ones((H, W), bool); S = [G(q) for q in p['sp']]; j = p['jaw']
    scale = lambda q, d: .10 * (noise(X * .5, Y * .5, 5) - .5) - .12 * (((np.floor(X / 3.) + np.floor(Y / 3.)) % 2) == 0) * (d < .8) * (noise(X * .11, Y * .11, 3) > .42)
    wid = lambda t: np.interp(t, np.linspace(0, 1, 8), W_); at = lambda t: curve(S, t)
    def nrm(t): a, b = at(max(0, t - .02)), at(min(1, t + .02)); L = math.hypot(b[0] - a[0], b[1] - a[1]) or 1; return ((b[1] - a[1]) / L, -(b[0] - a[0]) / L)
    def leg(t, ft, lo, bk):                                       # sprawled: the elbow higher than the hand, as they all walk
        h = at(t); n = nrm(t); h = (h[0] - n[0] * 3 * fl, h[1] - n[1] * 3 * fl); g = G(ft); g = g if fl > .5 else (g[0], h[1] - (GROUND - 4 - h[1]) * -fl if fl < 0 else h[1] + (g[1] - h[1]) * fl); s = 1 if fl > 0 else -1; k = (h[0] + (9 if bk < 0 else -8), (h[1] + g[1]) / 2 - 3 * s)
        f.limb([h, k, (g[0] + 1.5, g[1] - 4 * s)], (7.4 if bk > 0 else 6., 5.4, 3.6), PALE, lo, scale, n=34)
        f.form([(g[0] + 4, g[1] - 4.4 * s), (g[0] - 3, g[1] - 5 * s), (g[0] - 8, g[1] - 1.6 * s), (g[0] - 3, g[1] + .4 * s), (g[0] + 4, g[1] + .4 * s)], PALE, 3, lo + .04)
        for q in (-8.4, -5, -1.6): f.slab([(g[0] + q - 1.2, g[1] - 2.4 * s), (g[0] + q + 1.6, g[1] - 2.4 * s), (g[0] + q - 2.2, g[1] + .8 * s)], TOOTH, .7 + lo)
    leg(.05, p['f3'], -.20, -1); leg(.27, p['f4'], -.20, 1)
    # the seat, the far half of it
    a, b = S[0], G(p['head'][:2]); sx, sy = a[0] * .62 + b[0] * .38 + p['seat'], a[1] * .5 + b[1] * .5 + 1; R1, R2 = 7.6, 18.6; tilt = .22 + .02 * p['pull']; e = lambda k: about((sx, sy), tilt)((sx + R1 * math.cos(k), sy + R2 * math.sin(k)))
    z = e(-1.57); L_ = about(z, tilt + .16 + p['lid']); lid = lambda k, u=1.: L_((z[0] + 9.4 * u * math.cos(k) + 3, z[1] - 12 + 13.4 * u * math.sin(k))); q = f.form([lid(k) for k in np.linspace(0, tau, 14)[:-1]], SEAT, 5, .0, .12); f.stroke([lid(k, .72) for k in np.linspace(1.6, 5., 9)], SEAT[4], .6, q); f.stroke([lid(k, .72) for k in np.linspace(-1.2, 1.4, 9)], SEAT[1], .7, q)
    f.limb([e(k) for k in np.linspace(-1.75, 1.75, 11)], (3., 3.), SEAT, -.18, n=60)
    # him, in one piece from the neck to the tip of his tail
    skin = PALE if fl > -.25 else BELLY; m, q, d = f.limb(S, W_, skin, .04 if fl > -.25 else .10, scale if fl > -.25 else (lambda q, d: -.16 * (np.abs(((q * 26) % 1) - .5) > .40)), n=110)
    n = nrm(.2)
    if fl > .3:                                                    # paler and softer underneath
        for t in np.linspace(.02, .5, 12): z = at(t); v = nrm(t); w = wid(t); f.stroke([(z[0] - v[0] * w * .55, z[1] - v[1] * w * .55), (z[0] - v[0] * w * .98 - 2, z[1] - v[1] * w * .98)], BELLY[1], .6, m)
        mm = m & (q < .62) & (d > .45) & (Y > np.interp(X, [S[0][0], S[1][0], S[2][0], S[3][0]], [S[0][1] + 5, S[1][1] + 6, S[2][1] + 6, S[3][1] + 4])); f.ink(mm & (BAYER < .72), BELLY, relief(m, 9)[...] + .02, .4)
    for row, k0, lo in ((0, .55, -.12), (1, 1., .10)):             # two rows of plates, that go round with him when he rolls
        for i_, t in enumerate(np.linspace(.03, .93, 17)):
            z, v, w = at(t), nrm(t), wid(t) - .8; o = w * fl * (1. if row else .52) + (0 if row else w * .25 * (1 - abs(fl))); L = max(1.6, (6.4 if row else 4.) * (1 - .55 * t)); s = 1 if fl > 0 else -1; u = (v[1] * -1, v[0]); c = (z[0] + v[0] * o + (2.4 if not row else 0), z[1] + v[1] * o); h = L * (abs(fl) if row else .5) * s
            if fl < -.4 and not row: continue
            f.form([(c[0] - u[0] * L * .62, c[1] - u[1] * L * .62), (c[0] + v[0] * h + u[0] * L * -.35, c[1] + v[1] * h + u[1] * L * -.35, 1), (c[0] + u[0] * L * .62, c[1] + u[1] * L * .62), (c[0] - v[0] * 1.2 * s, c[1] - v[1] * 1.2 * s)], BACK, 2, .10 + lo, line=PALE[0] if row else BACK[0])
    for t, k in ((.11, 5), (.33, 7), (.60, 5)):                    # what the drains left on him
        z, w = at(t), wid(t); v = nrm(t); x, y = z[0] + v[0] * w * .55, z[1] + v[1] * w * .55
        if fl > .5: f.form([(x - k, y - 1.4), (x, y - 3), (x + k, y - 1), (x + k - 1.6, y + 2), (x + k * .4, y + 1.6), (x + k * .1, y + 6 + 2 * p['drips']), (x - k * .24, y + 2), (x - k * .6, y + 4), (x - k, y + 1.4)], SEWER, 2, .16, line=SEWER[0])
    leg(.27, p['f2'], .06, 1)
    # head
    hx_, hy_ = G(p['head'][:2]); r = p['head'][2]; c, s = math.cos(r), math.sin(r); v = max(.34, abs(fl)) * (1 if fl >= 0 else -1); K = lambda *L: [(hx_ + a * c - b * v * s, hy_ + a * s + b * v * c) + tuple(z) for a, b, *z in L]; J_ = about((0, 1), -.72 * j); J = lambda *L: K(*[J_(q) + tuple(q[2:]) for q in L])
    f.limb([S[0], ((S[0][0] + hx_) / 2, (S[0][1] + hy_) / 2), K((-3, 0))[0]], (10.4, 9.6, 8.4), PALE if fl > -.25 else BELLY, .0, scale, n=24)
    leg(.09, p['f1'], .10, -1)
    f.limb([e(k) for k in np.linspace(1.4, 4.9, 13)], (3.7, 3.7), SEAT, .14, n=70); z = e(3.14); f.stroke([e(k) for k in np.linspace(2.2, 4., 8)], SEAT[4], .6)
    for k in (4.45, 5.0): z = e(k); f.orb(z[0], z[1], 2.4, 2.2, DUCK, -.1)
    z = e(1.75); w = (z[0] + 4 * p['pull'], z[1] + 9 if z[1] + 12 < GROUND else GROUND - 3)
    if fl > .3 and p['water'] < .5: f.stroke([z, ((z[0] + w[0]) / 2 - p['pull'], (z[1] + w[1]) / 2), w], CHAIN[1], .8, free, 14); f.orb(w[0], w[1], 1.6, 2.4, TOOTH, .1)
    f.orb(*K((-9, -10))[0], 4.6, 4.2, PALE, -.12)
    if j > .05: f.flat(ring([*K((0, 0), (-16, 0), (-34, -1)), *J((-34, 2), (-16, 3), (0, 3))]), MAW[0]); f.form(J((-2, 1), (-14, -1.6 - j), (-26, .4), (-26, 3), (-14, 4), (-2, 5)), MAW, 3, .15, line=MAW[0])
    f.form(J((5, 0), (-8, 2.6), (-22, 2), (-34, .6), (-38, 3), (-35, 6.4), (-22, 7.4), (-8, 9.6), (5, 9)), PALE, 5, -.04, .12)
    if p['tongue_']: f.form(J((-24, 1), (-36, 0), (-40, 5), (-41, 10), (-37, 9), (-34, 4), (-24, 5)), MAW, 2, .2)
    J1, J2 = J((-6, 3))[0], J((-35.4, 1.4))[0]; f.stroke([J1, J2], MAW[1], 1.); f.teeth(J1, J2, 8, 5. * v, TOOTH, .85, .8)
    h = f.form(K((6, -6), (0, -10), (-6, -10.6), (-12, -7), (-22, -5.4), (-31, -7), (-37, -6.4), (-40, -2), (-37, 1.4), (-28, 0), (-18, 2.4), (-8, 1), (-1, 3.6), (6, 4)), PALE, 7, .10, .14)
    a, b = K((-36.6, .2))[0], K((-4, 2.4))[0]; f.stroke([a, b], MAW[1], 1.); f.teeth(a, b, 9, 5.4 * v, TOOTH, .95, .8); z = K((-34, -.4))[0]; f.slab([(z[0] - 1.7, z[1]), (z[0] + 1.7, z[1]), (z[0] - .4, z[1] + 6.4 * v)], TOOTH, .95)
    f.stroke(K((-37, 1), (-28, -.2), (-18, 2.2), (-8, .8), (-1, 3.4), (5, 2)), BACK[1], .7, h)
    for a, b, w in ((-15, -4.6, 1.5), (-20, -3.6, 1.3), (-25, -3.8, 1.4), (-11, -3.4, 1.4), (-29, -4.6, 1.2), (1, -4, 1.6), (4, -1, 1.4)): z = K((a, b))[0]; f.orb(z[0], z[1], w, w * .8, BACK, .2, line=PALE[2])
    z = K((-36, -6.6))[0]; f.orb(z[0], z[1], 3., 2.2, PALE, .14); f.flat(np.hypot((X - z[0] + .6), (Y - z[1]) * 1.3) < 1.1, PALE[0])
    z = K((-4.6, -10))[0]; f.orb(z[0], z[1], 5.8, 5.2 * max(.5, abs(v)), PALE, .10); z = (z[0] - .8, z[1] + .3 * v)
    if v > 0 and p['eyes'] > .05: f.flat(np.hypot((X - z[0]) / 4.3, (Y - z[1]) / 3.7) < 1, PALE[0]); f.eye(z[0], z[1], 3.9, 3.4, EYE, p['eyes'], -.62 - .3 * p['brow'] - r * .5, PALE[0], look=(-1.2, .6), k=.56); f.flat((np.abs(X - z[0] + .9) < .6) & (np.abs(Y - z[1]) < 2.1 * p['eyes']), PALE[0]); f.stroke(K((-10.4, -9.4 + .8 * p['brow']), (-6, -12.4), (0, -14)), BACK[0], 1.1); f.stroke(K((-10.4, -10.8 + .8 * p['brow']), (-6, -13.8), (0, -15)), BACK[2], .9)
    else: f.stroke([(z[0] - 3, z[1]), (z[0], z[1] + 1.2 * v), (z[0] + 3, z[1])], PALE[0], .8)
    # the duck
    if p['loose']: dx, dy, dr = CX + p['duck'][0], min(GROUND - 6, GROUND + p['duck'][1]), p['duck'][2]
    else: z = at(.27); dx, dy, dr = z[0] + p['duck'][0], z[1] - wid(.27) - 8 + p['duck'][1], p['duck'][2]
    D = about((dx, dy), dr); Q = lambda *L: [D((dx + a, dy + b)) + tuple(z) for a, b, *z in L]
    f.form(Q((-7, -1), (-4, -3), (2, -2), (8, -6, 1), (9, 1), (5, 5.6), (-3, 5.8), (-7.4, 3)), DUCK, 5, .08); f.form(Q((-1, 0), (4, -1.4), (6.4, .6), (3, 3.4), (-1, 2.6)), DUCK, 2, .0, line=DUCK[1]); f.form(Q((-9.6, -7), (-13.6, -6), (-13.4, -4.2), (-8.6, -4.4)), BILL, 2, .2); z = Q((-5, -7))[0]; f.orb(z[0], z[1], 5., 4.8, DUCK, .12); z = Q((-6.4, -7.8))[0]; f.flat((np.abs(X - z[0]) < .9) & (np.abs(Y - z[1]) < 1.1), PALE[0])
    # the sewer, when it comes up to look for him
    u = p['water']
    if u > .02:
        top = GROUND - 13.5 * u + 1.3 * np.sin(X * .16 + tau * p['wave']) + .8 * np.sin(X * .37 - tau * 2 * p['wave']); xw = (X - CX - p['x'] + 2) / (52 + 20 * u); shp = (np.abs(xw) < 1) & (Y > GROUND + 1 - (GROUND + 1 - top) * np.sqrt(np.clip(1 - xw ** 14, 0, 1))) & (Y < GROUND + 1); f.part(shp, SEWER, .52 - .022 * (Y - top) + .16 * (noise(X * .10 + 3 * p['wave'], Y * .5, 6) - .5), line=SEWER[0]); f.flat(shp & (Y < top + 1.6), SEWER[3]); row = np.floor((Y - top) / 3.); f.flat(shp & (Y > top + 3) & (((Y - top) % 3.) < 1.05) & (np.sin(X * .21 + row * 2.3 + tau * p['wave']) > .45), SEWER[3]); f.flat(shp & (Y > top + 3) & (((Y - top) % 3.) > 1.9) & (np.sin(X * .17 - row * 1.7 - tau * p['wave']) > .55), SEWER[0]); f.glow(np.where(shp & (Y < top + 1.4) & (np.sin(X * .2 + tau * p['wave']) > .1), .75 * u, 0), SEWER)
        low = Y > GROUND + 1; f.solid &= ~low; f.lit &= ~low
    f.p = p; f.nose = K((-38, 0))[0]; return f
def idle(i):                                                      # long quiet breaths; then the jaws open a little more than they should, and shut
    t, b, l, l2, l3 = sway(i); o = {13: .15, 14: .4, 15: .62, 16: .72, 17: .74, 18: -.38, 19: -.3, 20: -.12}.get(i, 0.); hop = {18: -5., 19: -7., 20: -3.}.get(i, 0.)
    return figure(sp=((-9, -23 - .7 * b), (7, -24 - 1.1 * b), (24, -20 - .8 * b), (37, -14 - .2 * b), (46 + .5 * l, -14), (51 + 1.6 * l2, -27 + .5 * l), (44 + 3. * l3, -40 + .8 * l2), (48 + 5. * l3, -53 + 1.4 * l3)), head=(-19 - .4 * l, -27 - .9 * b, .06 + .02 * l2 + .10 * max(0, o)), jaw=.42 + .04 * b + o, eyes={6: .5, 7: .1, 8: .55, 18: .3}.get(i, .9), brow=.8 if 13 <= i <= 19 else 0., duck=(.5 * l2, .6 * b + hop, .07 * l2 + .03 * hop), pull=.6 * l3 + (.8 if i in (18, 19) else 0), lid=.05 * l3 + (.12 if i in (18, 19) else 0), drips=.5 + .5 * b, f1=(-6, 0))
AT = steps(BASE, dict(drips=.5), dict(x=2, sp=((-6, -20), (9, -22), (25, -19), (38, -14), (46, -15), (49, -29), (40, -41), (41, -54)), head=(-16, -21, -.04), jaw=.25, brow=.6, pull=.5, f3=(-17, 0)), dict(x=5, sp=((-3, -17), (11, -21), (26, -20), (38, -14), (46, -16), (47, -31), (36, -41), (30, -53)), head=(-13, -17, .0), jaw=.55, brow=1., lid=-.15, duck=(1, 0, .15), f2=(29, 0)), dict(x=8, sp=((-1, -16), (12, -21), (27, -21), (39, -15), (46, -18), (44, -33), (31, -40), (20, -48)), head=(-11, -17, .22), jaw=1.05, brow=1.2, eyes=1.1, lid=-.25, pull=-1, duck=(2, 1, .22)),
    dict(x=-22, sp=((-14, -36), (2, -36), (19, -29), (34, -22), (47, -21), (58, -26), (66, -22), (75, -27)), head=(-26, -39, .12), jaw=1.25, eyes=1.1, f1=(-27, -22), f2=(33, -7), f3=(-34, -27), f4=(22, -10), duck=(5, -9, -.3), lid=.5, pull=2), dict(x=-36, sp=((-14, -24), (2, -30), (19, -28), (34, -21), (46, -19), (57, -27), (60, -40), (67, -49)), head=(-26, -24, -.04), jaw=.06, brow=1.3, eyes=.7, fl=.72, f1=(-20, -8), f2=(26, -12), f3=(-26, -8), f4=(16, -12), duck=(8, -26, -.9), lid=-.2, pull=-2),
    dict(x=-38, sp=((-13, -17), (3, -18), (20, -18), (35, -17), (47, -19), (58, -30), (66, -28), (72, -18)), head=(-25, -16, 0.), jaw=.1, fl=-1., f1=(-18, 0), f2=(28, 0), f3=(-24, 0), f4=(18, 0), duck=(10, -36, -2.6), lid=2.9, pull=0), dict(x=-30, sp=((-12, -22), (4, -25), (21, -23), (36, -17), (47, -16), (57, -20), (60, -32), (56, -44)), head=(-23, -22, 0.), jaw=.2, fl=.24, f1=(-14, -6), f2=(28, -8), f3=(-22, -6), f4=(16, -8), duck=(5, -30, -4.8), lid=.8),
    dict(x=-15, fl=1., sp=((-9, -21), (7, -22), (24, -18), (38, -13), (48, -13), (55, -24), (50, -37), (56, -49)), head=(-20, -24, -.02), jaw=.3, brow=.4, eyes=.9, f1=(-10, 0), f2=(22, 0), f3=(-16, -3), f4=(18, 0), duck=(1, -14, -6.0), lid=.1, pull=.6), dict(x=-4, sp=BASE['sp'], head=(-19, -26, .04), jaw=.36, brow=0., f1=(-6, 0), f2=(25, 0), f3=(-19, 0), f4=(14, 0), duck=(0, 0, .1), lid=-.05, pull=-.3))
def whirl(f, x, y, rx, ry, n, k, t):                               # the water that he drags along when he rolls
    s, l, q = f.solid, f.light.copy(), f.lit.copy(); hot = np.zeros((H, W))
    for a in range(n): cx = x - rx + 2 * rx * (a + .5) / n; d = np.hypot((X - cx) / 7., (Y - y) / ry); an = np.arctan2((Y - y) / ry, (X - cx) / 7.); hot = np.maximum(hot, np.where((np.abs(d - 1) < .10 + .05 * (np.sin(an + t) > 0)) & (np.sin(an * 1. + t + a * .8) > -.2), k * (.65 + .35 * np.sin(an + t + a * .8)), 0))
    f.glow(hot, SEWER); f.light[s], f.lit[s] = l[s], q[s]
def attack(i):
    f = idle(0) if i == 0 else figure(**AT[i])
    if i == 4: dust(f, CX + 26, GROUND - 1, 6, 16, .9, 3)
    if i == 5: f.glow(blast(CX - 104, GROUND - 24, 16, 1., 3, 1.05) * (~f.solid), SEWER); sparks(f, [(CX - 104 + 24 * math.cos(q * .9), GROUND - 26 + 20 * math.sin(q * .9), 1.2) for q in range(7)], SEWER); whirl(f, CX - 26, GROUND - 26, 36, 24, 4, .8, 1.)
    if i == 6: whirl(f, CX - 26, GROUND - 19, 42, 23, 5, .95, 3.); dust(f, CX - 40, GROUND - 1, 9, 46, .8, 6)
    if i == 7: whirl(f, CX - 18, GROUND - 22, 34, 22, 3, .55, 5.)
    return f
def afloat(k, w): return dict(sp=((-9, -10 - k), (7, -10.5 - .8 * k), (24, -10 - .4 * k), (38, -9), (49, -8 + .3 * k), (58, -7.4 + .6 * k), (66, -7 + .8 * k), (74, -7 + k)), head=(-19, -10 - 1.2 * k, .02 * k), jaw=.0, f1=(-6, 0), f2=(27, 0), wave=w, water=1., lid=1.5, duck=(1 + k, -1 - k, .10 * k), eyes=1., brow=0., drips=0.)
CT = steps(BASE, dict(drips=.5), dict(sp=((-9, -20), (7, -21), (24, -17), (38, -12), (49, -11), (56, -20), (52, -33), (57, -45)), head=(-19, -23, .0), jaw=.2, water=.2, wave=.1, eyes=.7, lid=.4), dict(sp=((-9, -15), (7, -16), (24, -13), (38, -10), (50, -9), (59, -14), (60, -25), (67, -34)), head=(-19, -17, 0.), jaw=.05, water=.6, wave=.2, eyes=.5, lid=.9, duck=(0, -2, .1)), dict(afloat(-1.4, .3), eyes=.3, water=.95), dict(afloat(.6, .4), eyes=1.), dict(afloat(1.2, .5)), dict(afloat(.4, .6)), dict(afloat(-.8, .7)), dict(afloat(-.2, .8), eyes=.9), dict(sp=((-9, -15), (7, -16), (24, -13), (38, -10), (50, -9), (59, -14), (60, -25), (67, -34)), head=(-19, -17, .05), jaw=.1, water=.6, wave=.9, lid=.8, duck=(0, 0, -.1)), dict(sp=((-9, -21), (7, -22), (24, -18), (38, -13), (47, -12), (53, -24), (48, -37), (53, -50)), head=(-19, -25, .08), jaw=.5, water=.22, wave=1., lid=.2, duck=(0, 0, 0.), eyes=.9), None)
def cast(i):
    if i in (0, 11): return idle(0)
    f = figure(**CT[i])
    if 4 <= i <= 8: sparks(f, [(CX - 58 + (q * 23 + 5 * i) % 122, GROUND - 17 - ((q * 11 + i * 5) % 26), .9 + .3 * (q % 2)) for q in range(9)], SEWER); f.glow(np.where((np.abs(np.hypot((X - CX - 2) / (62 + 3 * (i - 4)), (Y - GROUND + 6) / 9.) - 1) < .07) & (Y < GROUND + 1), .55, 0) * (~f.solid), SEWER)
    return f
HT = steps(BASE, dict(x=5, sp=((-6, -28), (9, -27), (25, -21), (38, -14), (47, -13), (55, -23), (52, -36), (60, -46)), head=(-13, -36, .5), jaw=1.05, eyes=.0, f1=(-10, -9), f3=(-22, -13), duck=(4, -9, .4), lid=.5, pull=-2, drips=.5), dict(x=10, sp=((-4, -31), (10, -29), (26, -22), (39, -14), (48, -13), (57, -21), (57, -34), (66, -42)), head=(-9, -41, .66), jaw=1.2, f1=(-8, -14), f3=(-20, -19), duck=(7, -20, .9), lid=.8, pull=2), dict(x=8, sp=((-7, -25), (8, -26), (25, -20), (38, -14), (47, -13), (54, -25), (49, -38), (55, -50)), head=(-16, -31, .25), jaw=.6, eyes=.5, f1=(-6, -2), f3=(-19, -4), duck=(5, -17, .5), lid=.2, pull=1), dict(x=5, sp=((-8, -21), (8, -23), (25, -19), (38, -13), (46, -14), (50, -27), (42, -40), (45, -53)), head=(-18, -23, -.02), jaw=.15, brow=1.2, eyes=.9, f1=(-6, 0), f3=(-19, 0), duck=(1, -4, .1), lid=-.1, pull=-1), dict(x=3, head=(-19, -25, .02), jaw=.3, duck=(0, 1, -.05), lid=0., pull=.4), dict(x=1, sp=BASE['sp'], head=BASE['head'], brow=.4, jaw=.4, duck=(0, 0, 0.), pull=0), None)
def hurt(i): return idle(0) if i == 6 else figure(**HT[i])
DT = steps(BASE, dict(HT[0]), dict(HT[1]), dict(x=9, sp=((-5, -33), (9, -31), (25, -23), (38, -15), (48, -14), (56, -24), (55, -37), (63, -46)), head=(-11, -45, .8), jaw=1.3, eyes=1.1, brow=-1., f1=(-14, -20), f3=(-26, -24), loose=1, duck=(28, -74, 1.4), lid=.3, pull=0, drips=.5), dict(x=6, sp=((-7, -29), (8, -30), (24, -24), (38, -17), (49, -17), (58, -26), (59, -39), (67, -46)), head=(-16, -36, .45), jaw=1., eyes=.6, fl=.62, f1=(-14, -16), f3=(-24, -18), f2=(28, -6), f4=(16, -6), duck=(24, -90, 2.6)),
    dict(x=3, sp=((-9, -24), (7, -25), (24, -22), (39, -18), (51, -20), (61, -28), (68, -36), (77, -38)), head=(-19, -26, .15), jaw=.7, eyes=0., fl=.2, f1=(-10, -8), f3=(-20, -8), f2=(28, -8), f4=(16, -8), duck=(19, -92, 3.8), lid=.8), dict(x=2, sp=((-9, -14), (7, -15), (24, -15), (39, -13), (52, -11), (64, -11), (73, -16), (81, -14)), head=(-20, -12, 0.), jaw=.55, fl=-1., tongue_=1., f1=(-6, 0), f3=(-16, 0), f2=(27, 0), f4=(16, 0), duck=(16, -76, 5.2), lid=2.9), dict(sp=((-9, -13.4), (7, -14.4), (24, -14.4), (39, -11), (52, -8), (64, -6.4), (75, -6), (84, -5)), jaw=.7, f1=(-3, 0), f2=(31, 0), duck=(14, -48, 6.1)), dict(duck=(14, -33, 6.28), jaw=.64, f1=(-9, 0), f3=(-13, 0), f2=(24, 0)), dict(duck=(14, -36, 6.4), f1=(-5, 0), f2=(29, 0)), dict(duck=(14, -34, 6.24)), dict(duck=(14, -34, 6.28)))
def death(i):
    f = figure(**DT[min(i, len(DT) - 1)])
    if i in (5, 6): dust(f, CX + 8, GROUND - 1, 11, 54, 1.1 if i == 5 else .7, 4)
    f.gone = {11: .10, 12: .27, 13: .47, 14: .68, 15: .90, 16: 9}.get(i, 0); return f
CLIPS = dict(idle=(idle, 24), attack=(attack, 10), cast=(cast, 12), hurt=(hurt, 7), death=(death, 17)); STRIKES = dict(attack=[5]); VOICE, LIGHT, BITS = 'salamander', SEWER, PALE
