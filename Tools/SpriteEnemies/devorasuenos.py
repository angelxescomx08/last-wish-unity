"""Devorasueños: an anteater that never cared for ants. It sleeps standing up, wrapped in its own night, hugging the pillow of the last one."""
import kit; CANVAS = (490, 226, 292, 202); kit.canvas(*CANVAS)
from kit import *
FUR = ramp('1a0c24', '3c1c46', '6c3468', '9e5688', 'd08aa8', 'f6c8cc'); NIGHT = ramp('0a0a24', '14163c', '232a62', '37489a', '5c7cc8', '94bce6'); BONE = ramp('4a3040', '96745e', 'd8bc8c', 'f6e8c0', 'fffcec'); TONGUE = ramp('5a0e30', 'b02a50', 'ee6478', 'ffb0a8'); TICK = ramp('3c5c84', '7ca4c0')
EYES = ramp('6a3a08', 'd88a1a', 'ffcc48', 'fff2a0', 'ffffff'); DREAM = ramp('6a1460', 'c8348a', 'ff7a9a', 'ffc4a8', 'fff6e0')
PALETTE = FUR + NIGHT + BONE + TONGUE + TICK
#  tail: the line of the tail from the rump to its tip; fan: how wide it is; open_: how many of its stars are eyes (0..1), look: where they look; wrap: the tail goes in front of it, like a blanket
#  head: moved and turned; maw: how far the head opens along the snout; big: how much bigger it gets when it does; eyes: how open
#  A, B: near and far arm: elbow, wrist, where the paw points, how spread the claws; pil: the pillow (x, y, turn, how squashed); ton: how far the tongue is out, and how it curls; belly: the light of what it has swallowed
TAIL = ((16., -22.), (46., -15.), (70., -36.), (64., -70.), (56., -98.), (74., -121.))
BASE = dict(x=0., y=0., lean=0., sq=1., wide=1., head=(0., 0., 0.), maw=0., big=1., eyes=.42, brow=0., tail=TAIL, fan=1., open_=0., look=(-1., 0.), wrap=0, A=((-41., -60.), (-49., -41.), 2.0, .24), B=((44., -60.), (31., -42.), 2.75, .22), pil=(-58., -19., -.16, 1.), ton=.42, curl=1., belly=.55, spin=0., f1=(-13., 0.), f2=(19., 0.), stars=1., back=0)
STARS = ((.16, -.35, 0), (.24, .40, 1), (.33, -.10, 2), (.41, .55, 0), (.47, -.45, 1), (.55, .15, 2), (.63, -.35, 1), (.69, .50, 1), (.76, .0, 2), (.84, -.40, 0), (.89, .35, 1), (.12, .30, 0))
def figure(**kw):
    p = dict(BASE); p.update(kw); f = Fig(); at = bend(p['x'], p['y'], p['lean'], p['sq'], p['wide'], 100., .06); P = lambda *L: [at(q) for q in L]; hair = lambda k=0.: .22 * (noise(X * .62 + k, Y * .20 + X * .1, 23) - .5) + .10 * (noise(X * .3, Y * .3, 24) - .5)
    # --- the tail: a piece of night that it took from somewhere
    def tail():
        L = P(*p['tail']); W_ = [w * p['fan'] for w in (11., 20., 24., 25., 22., 9.)]; m, v, q, d = tube(L, [w * 1.3 for w in W_], 170); d = np.minimum(d, 2); c = curve(L, q[m]); g = curve(L, np.clip(q[m] + .02, 0, 1)); s_ = np.sign((g[:, 0] - c[:, 0]) * (Y[m] - c[:, 1]) - (g[:, 1] - c[:, 1]) * (X[m] - c[:, 0])); s = np.zeros((H, W)); s[m] = s_
        a_ = q * 17 - d * d * 1.9 + .5 * (s > 0); k_ = a_ % 1; id_ = np.floor(a_) * 3.7 + 50 * (s > 0); wild = noise(id_, s * 0 + 3, 41); tuft = 1 - k_; z = (d < .60 + (.16 + .26 * wild) * tuft ** .8) & m; st = noise(id_ * 3 + d * 1.2, k_ * 5., 42)
        f.part(z, NIGHT, .10 + .24 * v + .30 * tuft * np.clip(d * 1.7, 0, 1) + .22 * (st - .5) + .26 * np.clip(d - .62, 0, 1) - .22 * (k_ > .90) * (d > .22) + .24 * (noise(X * .045 + 3, Y * .05, 43) - .4))
        wv = np.abs(noise(X * .05 + 8, Y * .055, 44) - .5) < .045; f.flat(z & wv & (k_ < .8) & (d < .62), NIGHT[4])               # its milky way
        for n, (k, side, size) in enumerate(STARS):
            a, b = curve(L, k), curve(L, min(1, k + .03)); u = math.hypot(b[0] - a[0], b[1] - a[1]) or 1; w = float(np.interp(k, np.linspace(0, 1, 6), W_)); x, y = a[0] - (b[1] - a[1]) / u * side * w * .62, a[1] + (b[0] - a[0]) / u * side * w * .62; o = min(1.1, max(0., p['open_'] * 1.6 - (n * 5 % 12) / 20.))
            if o < .1:
                r = 1.2 + .8 * size * (.7 + .3 * math.sin(n * 2.1 + p['spin'] * tau * (1 + n % 3))); f.glow(np.where(z & ((np.abs(X - x) + np.abs(Y - y) < r) | (np.minimum(np.abs(X - x), np.abs(Y - y)) < .5) & (np.maximum(np.abs(X - x), np.abs(Y - y)) < r + size)), .72 + .1 * size, 0) * p['stars'], EYES)
            else: r = 3.4 + 1.5 * size; f.flat(z & (np.hypot((X - x) / (r + 2.6), (Y - y) / ((r + .6) * o + 1.4)) < 1), NIGHT[0]); f.eye(x, y, r + 1.2, r * .86, EYES, o, 0., NIGHT[0], look=(p['look'][0] * r * .4, p['look'][1] * r * .3), cut=z); f.flat((np.hypot((X - x - p['look'][0] * r * .4) / (.32 * r), (Y - y - p['look'][1] * r * .3) / (.62 * r * o)) < 1), NIGHT[0])
        return z
    def paw(w, a, sp, lo, k=1.):                                        # three claws, and the one in the middle is for doors
        c, s = math.cos(a), math.sin(a); sg = 1 if c < 0 else -1; Z = lambda u, v: (w[0] + (u * c - v * s) * k, min(GROUND + .6, w[1] + (u * s + v * c) * k))
        for n, (b, L) in enumerate(((-1.3, 17), (1.25, 16), (0, 25))): g = b * sp; cc, ss = math.cos(g), math.sin(g); T = lambda u, v: Z(3 + u * cc - v * ss, b * 3.4 + u * ss + v * cc); f.limb([T(0, 0), T(L * .45, sg * -2.4), T(L * .8, sg * -.6), T(L, sg * 4.2)], (3.4 if n == 2 else 2.8, 3., 2., .7), BONE, .10 + lo - .1 * (n == 1), n=30)
        q = Z(0, 0); f.orb(q[0], q[1], 8.6 * k, 7.8 * k, FUR, lo + .04, a, .3); [f.orb(*Z(4.6, b * 4.6), 3.6 * k, 3. * k, FUR, lo + .10, a) for b in (-1.1, 1.1, 0)]
    def arm(S, E, w, lo):
        S, E, w = at(S), at(E), at(w); m1 = ((S[0] + E[0]) / 2, (S[1] + E[1]) / 2 + 1); m2 = (E[0] * .5 + w[0] * .5, E[1] * .5 + w[1] * .5); m, q, d = f.limb([S, m1, E, m2, w], (12.4, 11., 9.4, 10.4, 7.4), FUR, lo, lambda q, d: hair() - .34 * ((q > .60) & (q < .80)) + .10 * (np.abs(q - .57) < .03), n=56); f.ink(m & (q > .62) & (q < .78) & (noise(X * .8, Y * .5, 9) < .84), FUR, np.full((H, W), .14) + .2 * (1 - d) * (d < 1), .5)
    def leg(h, q, lo):
        a = at(h); x, y = CX + p['x'] + q[0], GROUND + q[1]; f.limb([a, ((a[0] + x) / 2 - 3, (a[1] + y) / 2 - 1), (x + 1, y - 5)], (13., 12.4, 9.), FUR, lo, lambda q, d: hair(3), n=36); f.form([(x - 17, y + .5, 1), (x - 17, y - 5), (x - 9, y - 9.6), (x + 4, y - 10), (x + 11, y - 5), (x + 11, y + .5, 1)], FUR, 5, lo + .02, .3); [f.limb([(x - 12 + 5 * n, y - 3.4), (x - 17 + 5 * n, y - 3), (x - 20.4 + 5 * n, y - .4)], (2.2, 1.7, .7), BONE, .08 + lo, n=14) for n in (2, 1, 0)]
    def pillow():
        x, y, a, k = p['pil']; o = at((x, y)); c, s = math.cos(a), math.sin(a); Z = lambda *L: [(o[0] + u * c * (2 - k) - v * k * s, o[1] + u * s * (2 - k) + v * k * c) + tuple(z) for u, v, *z in L]; m = f.form(Z((-17, -21, 1), (0, -17), (17, -21, 1), (14.6, 0), (17, 20, 1), (0, 17), (-17, 21, 1), (-14.4, 0)), BONE, 8, .10, .08); u, v = (X - o[0]) * c + (Y - o[1]) * s, -(X - o[0]) * s + (Y - o[1]) * c
        g = m & (np.abs((u / (2 - k) + 1.6 * np.sin(v * .12)) % 7 - 3.5) < 1.0); L_ = f.rgb.astype(int).sum(-1) / 765.; f.ink(g, TICK, np.where(L_ > .6, .9, .2), 0)
        for b in ((-12, -21), (-6, -22.4), (0, -19)): q = Z((b[0] + 21, b[1] + 1))[0]; z = np.hypot(X - q[0], Y - q[1]) < 4.4; f.flat(grow(z) & m, BONE[1]); f.flat(z & m, FUR[1])
        for a_, b_ in ((5, -17), (11, -14.4), (16, -17)): q = Z((a_, b_))[0]; f.orb(q[0], q[1], 2.6, 2.2, BONE, .2)
    if not p['wrap']: tail()
    leg((14, -28), p['f2'], -.12)
    # --- trunk: a belly with a night-light
    t = f.form(P((-14, -96), (-25, -80), (-30, -62), (-35, -44), (-31, -28), (-14, -18), (12, -17), (31, -26), (37, -46), (32, -70), (21, -90), (4, -101)), FUR, 15, .02, 0, add=hair())
    b = f.form(P((-16, -92), (-27, -76), (-22, -70), (-6, -72), (12, -80), (28, -92), (24, -99), (4, -86), (-8, -84)), NIGHT, 4, -.22, .3, cut=t); f.stroke(P((-26, -70), (-8, -69), (12, -76.6), (30, -88)), BONE[3], 1.5, t); f.stroke(P((-26, -68.4), (-8, -67.4), (12, -75), (30, -86)), FUR[1], .6, t); f.stroke(P((-8, -88.6), (4, -90), (18, -99)), BONE[2], 1.2, t)
    c = at((-6, -47)); r = np.hypot((X - c[0]) / (19 * p['wide']), (Y - c[1]) / (18.6 * p['sq'])); g = (r < 1) & t; f.flat((r < 1.12) & t & (noise(X * .5, Y * .5, 4) > .3), FUR[1]); sp = tau * p['spin']
    if p['belly'] > .04:
        f.flat(g, FUR[0]); sw = noise(X * .10 + 4 * math.sin(sp), Y * .12 + 4 * math.cos(sp), 45); f.glow(np.where(g, np.clip((1.12 - r) * 1.1 + .55 * (sw - .5), .13, 1) * p['belly'] * 1.1, 0), DREAM); D = lambda m: f.flat(m & (r < .96) & t, FUR[1])
        def thing(n, a, R):                                             # what they were dreaming of
            x, y = c[0] + R * math.cos(a) * p['wide'], c[1] + R * .8 * math.sin(a) * p['sq']; u, v = X - x, Y - y
            if n == 0: D((np.abs(u) < 3.4) & (v > -1) & (v < 4)); D((np.abs(u) < 4.8 + v + .4) & (v > -5) & (v <= -1)); D((np.abs(u - 2) < .8) & (v > -6) & (v < -2))
            if n == 1: D(np.hypot(u / 4.2, v / 2.9) < 1); D(np.hypot(u + 4.4, v + 1.4) < 1.7); [D((np.abs(u - k) < .55) & (v > 1) & (v < 5)) for k in (-2.4, 2.4)]
            if n == 2: D((np.abs(u) < 5 - v) & (v > 1) & (v < 4)); D((np.abs(u) < .6) & (v > -6) & (v < 2)); D((u > .6) & (u < 4.4 - .9 * np.abs(v + 2)) & (v > -5.4) & (v < 1))
        thing(0, sp + .4, 9); thing(1, sp + 2.5, 10); thing(2, sp + 4.6, 9.4)
    for k in range(7): a, z = P((26 - 1.5 * k + 2 * (k < 3), -94 + 9.4 * k), (38 + 1.2 * k - .3 * k * k, -90 + 9.4 * k)); f.limb([a, ((a[0] + z[0]) / 2, (a[1] + z[1]) / 2 - 2), z], (3.6, 2.8, .7), FUR, -.10 + .04 * (k % 2), n=14) if k < 6 and not p['wrap'] else None
    leg((-14, -23), p['f1'], .0)
    # --- the arm that hugs
    S2 = (22, -78); arm(S2, p['B'][0], p['B'][1], -.04); paw(at(p['B'][1]), p['B'][2], p['B'][3], -.04)
    if p['wrap'] == 1: tail()
    near = lambda: (p['pil'] and pillow(), arm((-18, -78), p['A'][0], p['A'][1], .06), paw(at(p['A'][1]), p['A'][2], p['A'][3], .06))
    if p['back']: near()
    # --- the head, that never ends
    hx_, hy_, r = p['head']; o = at((-4 + hx_, -92 + hy_)); r += .008 * p['lean']; k = p['big']; hd = about((-4, -92), r, (0, 0), k); K = lambda *L: [(q[0] + 4 + o[0], q[1] + 92 + o[1]) + tuple(q[2:]) for q in (hd(q) for q in L)]; mw = p['maw']; HG = (-13., -88.)
    up = about(HG, mw * .78); lo = about(HG, -mw * .72); U = lambda *L: K(*[up(q) for q in L]); D_ = lambda *L: K(*[lo(q) for q in L]); fat = 11 * min(1, mw)
    f.form(K((-14, -84), (4, -82), (16, -92), (12, -106), (-2, -110), (-14, -100)), FUR, 7, -.10, 0, add=hair(5))
    if mw > .05:
        v_ = ring(U((-20, -90, 1), (-44, -87), (-73, -79.4, 1)) + K((-13 - 50 * math.cos(.62 * mw), -88 + 3)) + D_((-73, -77, 1), (-44, -85), (-20, -87, 1)) + K((-9, -88))); f.flat(v_, NIGHT[0]); a = K(HG)[0]; q = np.hypot(X - a[0], Y - a[1]) / (54 * k); an = np.arctan2(Y - a[1], X - a[0]); f.glow(np.where(v_, np.clip((1.0 - q * 1.15) * (.65 + .75 * noise(an * 2.2 + q * 9, q * 5 - p['spin'] * 14, 46)), 0, 1) * min(1, mw * 1.5), 0), DREAM); f.lit &= ~(v_ & (q > .92))
        for n in range(9): x, y = a[0] + (-16 - 38 * ((n * 7 % 9) / 9)) * k, a[1] + (-26 + 52 * ((n * 4 % 9) / 9)) * k * min(1, mw); f.glow(np.where(v_ & (np.abs(X - x) + np.abs(Y - y) < 1.3), .9, 0), EYES)
        if mw > .6:                                                    # you can see the bottom: there is a bed
            x, y = a[0] - 25 * k, a[1] + 4; u, v = (X - x) / k, (Y - y) / k; z = (np.abs(u) < 7) & (np.abs(v - 1) < 1.8) | (np.abs(u + 6.6) < .9) & (v > -5) & (v < 5) | (np.abs(u - 6.6) < .9) & (v > -2) & (v < 5) | (np.hypot(u + 4, v + 1.6) < 1.9); f.flat(z & v_, NIGHT[0])
    if mw > .05:
        m = f.form(D_((-12, -87, 1), (-40, -85), (-74, -77.6, 1), (-78, -75), (-73, -71 + fat * .3), (-54, -77 + fat), (-34, -79 + fat * 1.3), (-14, -78 + fat), (-2, -82)), FUR, 6, -.02, 0, add=hair(7)); f.stroke(D_((-16, -86), (-42, -84), (-73, -77.4)), TONGUE[1], 1.5, m)
        if mw > .1: f.teeth(D_((-71, -78.4))[0], D_((-24, -85.6))[0], 6, -8.5 * min(1, .5 + mw * .6) * k, BONE, .95, .8)
    T_ = p['ton']
    if T_ > .02:
        a = K((-75, -78))[0] if mw < .05 else K((-30, -86))[0]; cu = p['curl']; L = T_ * 58; tl = [a, (a[0] - .34 * L, a[1] + .20 * L), (a[0] - .66 * L, a[1] + (.42 - .10 * cu) * L), (a[0] - .90 * L, a[1] + (.36 - .34 * cu) * L), (a[0] - .84 * L + 2, a[1] + (.20 - .40 * cu) * L)]; f.limb(tl, (2.2, 2., 1.9, 1.7, 1.5), TONGUE, .14, n=44, line=TONGUE[0])
    # ears
    for x, y, l in ((3, -110, -.12), (-13, -114.4, .04)): f.form(U((x - 5, y + 5), (x - 6, y - 4), (x, y - 8.6), (x + 6, y - 5), (x + 6, y + 5)), FUR, 3, l, .2); f.form(U((x - 2.6, y + 4), (x - 3, y - 2.6), (x, y - 5), (x + 3, y - 3), (x + 3, y + 4)), TONGUE, 2, -.25)
    h = f.form(U((6, -96), (3, -108), (-8, -115), (-22, -113.4), (-36, -106), (-52, -97.6), (-68, -90), (-78, -84.4), (-80.6, -79), (-76, -76, 1), (-56, -81.6), (-38, -86), (-22, -85), (-10, -82), (2, -86)), FUR, 9, .02, 0, add=hair(9) * .8)
    if mw > .05: f.stroke(U((-18, -87), (-40, -86.6), (-74, -77.4)), TONGUE[1], 1.5, h); mw > .1 and f.teeth(U((-73, -78.6))[0], U((-24, -86.6))[0], 6, 8.5 * min(1, .5 + mw * .6) * k, BONE, .95, .8)
    else: f.stroke(U((-79, -78.6), (-72, -79.6), (-64, -82.6)), FUR[0], .8, h)
    q = U((-78.4, -82.6))[0]; f.orb(q[0], q[1], 3.7 * k, 3.1 * k, TONGUE, -.10, 0); f.flat(np.hypot(X - q[0] + 1.2, Y - q[1]) < .9, FUR[0])
    f.form(U((-12, -98), (-30, -98), (-48, -92.6), (-66, -86.6), (-66, -84.6), (-44, -88), (-28, -89), (-12, -90)), NIGHT, 3, -.14, .2, cut=h); f.stroke(U((-10, -88.6), (-30, -87.4), (-52, -85.6)), BONE[3], .8, h)      # the mask of its face
    for x, y, w, s_ in ((-34.4, -99.8, 5.2, .42), (-17.4, -101.4, 6.6, -.36)):
        q = U((x, y))[0]; e = p['eyes']; f.flat((np.hypot((X - q[0]) / (w + 1.8), (Y - q[1]) / (w + .6)) < 1) & h, NIGHT[0])
        if e > .06: f.eye(q[0], q[1], w * k ** .5, w * .92, EYES, e, (s_ * (1 + p['brow']) + r) * .8, NIGHT[0], look=(-1.4, .4), cut=h); f.flat((np.hypot((X - q[0] + 1.4) / 1.3, (Y - q[1] - .4) / (3. * min(1, e + .2))) < 1) & h, NIGHT[0])
        else: f.stroke([(q[0] - w, q[1]), (q[0], q[1] + 2.2), (q[0] + w, q[1])], BONE[2], .8, h)
        a, b = U((x - w - .6, y - .4))[0], U((x + w + .6, y - .4))[0]; o_ = min(1, max(0, e)); lid = (np.hypot((X - q[0]) / (w + 1.2), (Y - q[1]) / (w + .2)) < 1) & (Y < q[1] - (w * .92) * (o_ * 1.5 - .75) + (s_ * (1 + p['brow'])) * (X - q[0]) * .8) & h; e > .06 and f.ink(lid, FUR, .62 - .05 * (Y - q[1]), .3); f.stroke([(q[0] - w, q[1] + w * .7), (q[0], q[1] + w + 1.6), (q[0] + w, q[1] + w * .6)], TONGUE[1], .7, h)
    if not p['back']: near()
    if p['wrap'] == 2: tail()
    f.p = p; return f
def behind(f, draw):                                                # light at its back
    k, l, c = f.solid.copy(), f.lit.copy(), f.light.copy(); draw(); f.lit = np.where(k, l, f.lit); f.light[k] = c[k]
def down(f, x, y, n, R, k, seed=0, fall=0.):                         # what a pillow has inside
    for j in range(n):
        a, r = j * 2.4 + seed, R * (.35 + .65 * ((j * 7 + seed) % 6) / 5) * k; u, v = X - (CX + x + r * math.cos(a) * 1.25), Y - (GROUND + min(-2, y + r * math.sin(a) * .85 + fall * (.6 + .5 * (j % 3)))); b = j * 1.7 + seed + k; c, s = math.cos(b), math.sin(b); g = np.hypot((u * c + v * s) / 4.6, (-u * s + v * c + .12 * (u * c + v * s) ** 2) / 1.5) < 1; g &= ~f.solid; f.airrgb[g] = BONE[3 if j % 3 else 2]; f.air |= g
def dreams(f, k, pts):                                               # a house, a sheep and a boat go home
    hot = np.zeros((H, W))
    for n, (x, y) in enumerate(pts):
        u, v = X - CX - x, Y - GROUND - y; m = [(np.abs(u) < 5) & (v > -1) & (v < 6) & ~((np.abs(u + 1) < 1.2) & (v > 2)) | (np.abs(u) < 7 + v) & (v > -7) & (v <= -1), (np.hypot(u / 6, v / 4.2) < 1) | (np.hypot(u + 6.6, v + 2) < 2.4) | (np.abs(np.abs(u) - 3) < .8) & (v > 2) & (v < 7), (np.abs(u) < 7.4 - v) & (v > 1) & (v < 5) | (np.abs(u) < .8) & (v > -8) & (v < 2) | (u > .8) & (u < 6 - 1.2 * np.abs(v + 3)) & (v > -7.6) & (v < 1)][n % 3]; hot = np.maximum(hot, np.where(m, .62 + .25 * (v < -1), 0) * k); hot = np.maximum(hot, np.clip(.34 - np.hypot(u, v) / 38, 0, 1) * k * (CHECK | (np.hypot(u, v) < 7)))
    f.glow(hot, DREAM)
def wag(a, b, c, k=1.): return tuple((x + k * u, y + k * w) for (x, y), (u, w) in zip(TAIL, ((0, 0), (.4 * a, -.5 * a), (1.4 * a, -1. * a), (2.2 * b, -.8 * b), (3.4 * c, .6 * c), (6. * c, 1.6 * c))))
def idle(i):
    t, b, l, l2, l3 = sway(i); n = {4: .12, 5: .28, 6: .45, 7: .62, 8: .78, 9: .9, 10: 1., 11: 1.05, 12: 1.}.get(i, 0.); j = {13: 1., 14: .7, 15: .35, 16: .1}.get(i, 0.); sc = {17: 1, 18: -1, 19: 1, 20: -1, 21: 1}.get(i, 0)      # it nods off, it wakes with a start, it scratches
    return figure(sq=1 + .012 * b - .02 * n + .025 * j, lean=-1.0 * l - 1.6 * n + 2.2 * j, head=(-1.4 * n + 1.2 * j - .5 * l2, 3.4 * n - 2.2 * j + .5 * l2, -.20 * n + .10 * j + .015 * l2), eyes=.46 + .04 * l - .46 * min(1, n * 1.15) + .62 * j, brow=-.5 * j, tail=wag(l, l2, l3), look=(-1, 0), A=((-41 - .6 * b, -60 + 1.4 * n - 2 * j), (-49 - .5 * l2, -41 + 1.6 * n - 3 * j), 2. + .03 * l3, .24 + .12 * j), B=((44 + .6 * b, -60 - .6 * l + sc), (31 - .8 * sc, -42 - .6 * l + 2.6 * sc), 2.75 + .12 * sc, .22), pil=(-58 - 1. * l2, -19 + 1.4 * n - 2.6 * j, -.16 + .05 * l3 + .06 * j, 1.), ton=.42 + .10 * l2 + .34 * n - .30 * j, curl=1. - .5 * n + .2 * l3, belly=.62 + .08 * l2, spin=t)
TUP = ((16., -24.), (44., -24.), (66., -52.), (64., -90.), (72., -122.), (98., -136.)); TBACK = ((18., -26.), (50., -36.), (80., -52.), (106., -74.), (124., -100.), (150., -104.)); TLOW = ((16., -20.), (48., -14.), (80., -18.), (106., -30.), (126., -52.), (128., -76.))
AT = steps(BASE, None, dict(x=3, lean=6, sq=.95, head=(2, 1, .10), eyes=.75, brow=.5, tail=TUP, A=((-44, -74), (-52, -66), 2.6, .3), pil=(-62, -52, .3, 1.), B=((48, -70), (46, -58), 2.2, .3), ton=.1), dict(back=1, x=8, lean=11, sq=1.03, head=(3, 0, .22), maw=.22, eyes=1., brow=1., A=((-46, -92), (-42, -114), -1.5, .4), pil=(-46, -133, .3, 1.), B=((48, -90), (50, -114), -1.4, .42), ton=0., f1=(-17, 0)), dict(x=12, lean=17, sq=1.06, head=(4, -1, .30), maw=.34, A=((-42, -98), (-28, -122), -1.1, .5), pil=(-24, -141, .5, 1.), B=((52, -92), (62, -114), -.9, .5), f1=(-24, -10), brow=1.3), dict(x=-26, lean=-12, sq=1.05, head=(-3, -2, .05), maw=.4, tail=TBACK, A=((-54, -92), (-76, -100), -2.8, .42), pil=(-94, -104, -.8, 1.), B=((8, -98), (-24, -112), -2.8, .42), f1=(-40, -8), f2=(30, 0)),
    dict(back=0, x=-46, lean=-26, sq=.84, wide=1.04, head=(-4, 3, .06), maw=.5, big=1.08, A=((-60, -64), (-84, -40), 2.5, .5), pil=(-104, -15, -1.35, .7), B=((-14, -84), (-58, -66), 2.75, .5), f1=(-42, 0), f2=(44, 0), eyes=1.1), dict(maw=.3, lean=-24, A=((-60, -62), (-84, -37), 2.4, .3), pil=(-104, -12, -1.4, .62), B=((-14, -82), (-56, -60), 2.6, .3), head=(-3, 5, 0.)), dict(x=-28, lean=-12, sq=.93, wide=1., maw=.06, big=1., tail=TLOW, head=(-2, 3, -.04), A=((-50, -62), (-66, -44), 2.2, .24), pil=(-78, -20, -.5, .9), B=((26, -68), (0, -52), 2.6, .24), f1=(-32, 0), f2=(34, 0), eyes=.8, brow=.6), dict(x=-11, lean=-4, sq=.98, maw=0., head=(-1, 1, 0.), tail=TAIL, A=((-43, -61), (-54, -42), 2.05, .24), pil=(-64, -19, -.25, 1.), B=((40, -62), (20, -46), 2.7, .22), f1=(-20, -4), f2=(25, 0), ton=.2, eyes=.6, brow=.2), dict(x=-2, lean=-1, sq=.99, head=(0, 0, 0), A=BASE['A'], B=BASE['B'], pil=BASE['pil'], f1=(-13, 0), f2=(19, 0), ton=.36, eyes=.5, brow=0.))
def attack(i):
    f = idle(0) if i == 0 else figure(**{**AT[i], 'spin': i / 24})
    if i == 4: behind(f, lambda: [sweep(f, CX - 34, GROUND - 66, 92 - 9 * k, 5.4, 3.7 + .1 * k, 13., .9 - .2 * k, DREAM) for k in range(3)])
    if i == 5: behind(f, lambda: [f.glow(blast(CX - 158, GROUND - 14, 42, 1.1, 4, .85), DREAM), [sweep(f, CX - 78 - 11 * k, GROUND - 62, 88, 4.0, 2.55, 6., .95, STEELARC) for k in range(3)]]); dust(f, CX - 154, GROUND - 1, 8, 34, .9, 2); down(f, -152, -26, 22, 52, 1., 3)
    if i == 6: behind(f, lambda: f.glow(blast(CX - 160, GROUND - 14, 24, .4, 6, .8), DREAM)); down(f, -152, -30, 22, 66, 1.05, 3, 6)
    if i == 7: down(f, -152, -30, 20, 74, 1.05, 3, 16)
    if i == 8: down(f, -152, -26, 14, 78, 1.05, 3, 26)
    return f
OPEN_ = dict(A=((-48, -84), (-56, -110), -1.7, .46), B=((50, -86), (62, -110), -1.2, .46))
CT = steps(BASE, None, dict(x=2, lean=3, sq=.94, eyes=.3, head=(1, 4, -.06), tail=((18., -22.), (52., -14.), (84., -22.), (92., -50.), (78., -76.), (88., -98.)), ton=.2, pil=(-52, -20, -.05, 1.), A=((-40, -58), (-42, -40), 2., .2)), dict(x=3, lean=4, sq=.88, eyes=.16, head=(2, 6, -.10), tail=((22., -18.), (56., -8.), (86., -10.), (106., -20.), (116., -42.), (104., -62.)), ton=.08, pil=(-40, -22, .06, 1.), A=((-38, -56), (-32, -40), 2.2, .2), B=((38, -58), (14, -50), 2.8, .2)), dict(x=4, lean=3, sq=.83, wide=1.03, eyes=.0, head=(2, 8, -.12), wrap=2, fan=.86, tail=((44., -26.), (30., -10.), (-6., -11.), (-42., -14.), (-66., -32.), (-62., -56.)), ton=0., open_=.18, pil=(-30, -30, .1, 1.), A=((-36, -58), (-24, -48), 2.4, .2), B=((34, -58), (6, -54), 2.8, .2)),
    dict(sq=.80, wide=1.05, fan=1.02, tail=((50., -34.), (38., -10.), (-2., -12.), (-46., -16.), (-62., -36.), (-34., -48.)), open_=.65, belly=.8), dict(tail=((52., -40.), (42., -10.), (0., -12.), (-48., -17.), (-60., -42.), (-22., -52.)), open_=1.05, look=(-1., -.2), sq=.79), dict(open_=1.1, look=(-1., .3), sq=.80), dict(look=(.8, .1), sq=.79), dict(look=(-1., .1), sq=.80, open_=1.), dict(tail=((46., -30.), (34., -10.), (-4., -11.), (-42., -16.), (-62., -40.), (-46., -62.)), fan=.9, open_=.3, sq=.86, head=(2, 6, -.08), eyes=.14), dict(wrap=0, fan=1., x=2, lean=1, sq=.95, wide=1., head=(1, 3, -.05), eyes=.35, open_=0., tail=((18., -22.), (52., -14.), (84., -22.), (90., -52.), (74., -80.), (86., -104.)), pil=(-50, -20, -.05, 1.), A=((-40, -59), (-41, -41), 2., .2), B=((43, -60), (26, -44), 2.75, .2), look=(-1., 0.)), None)
def cast(i):
    if i in (0, 11): return idle(0)
    f = figure(**{**CT[i], 'spin': i / 24}); k = {4: .45, 5: .85, 6: 1., 7: .9, 8: .55}.get(i, 0.)
    if k:                                                              # everything goes dark, and it is not alone in the dark
        def go():
            r = np.hypot((X - CX + 4) / 1.12, Y - GROUND + 52); an = np.arctan2(Y - GROUND + 52, X - CX + 4); f.glow(np.where(Y < GROUND, np.maximum(np.clip(.95 * k - np.abs(r - 84 - 5 * np.sin(an * 5 + i)) / 7, 0, 1), np.clip(.7 * k - np.abs(r - 97 - 6 * np.sin(an * 4 - i * 1.3)) / 5, 0, 1)) * (.35 + 1.1 * noise(an * 5 + i * .4, r * .03 - i * .5, 47)), 0), DREAM)
        behind(f, go); sparks(f, [(CX - 4 + 96 * math.cos(a * 1.31 + i * .12), GROUND - 56 - 66 * abs(math.sin(a * .83 + i * .12)), 1.4 if a % 2 else .9) for a in range(12)], EYES)
    return f
HV = steps(BASE, None, dict(eyes=.25, lean=3, sq=1.01, head=(1, -1, .12), maw=.12, ton=0., brow=-.4), dict(x=3, lean=6, sq=1.02, eyes=.12, head=(2, -2, .22), maw=.36, big=1.05, tail=TUP, back=1, A=((-48, -70), (-62, -70), 2.9, .3), pil=(-76, -58, .3, 1.), B=((50, -70), (58, -76), .6, .3)), dict(x=6, lean=9, sq=1.03, eyes=0., head=(3, -2, .28), maw=.62, big=1.12, A=((-50, -84), (-64, -104), -2., .44), pil=(-72, -122, .1, 1.), B=((52, -84), (66, -104), -1., .44)), dict(x=8, lean=11, sq=1.02, head=(3, -1, .32), maw=.90, big=1.24, A=((-46, -90), (-54, -116), -1.6, .5), pil=(-58, -136, .3, 1.)), dict(x=10, lean=12, sq=1.0, head=(3, 0, .30), maw=1.12, big=1.40, belly=.8), dict(x=12, lean=14, sq=.98, wide=1.02, head=(4, 2, .30), maw=1.25, big=1.56, belly=1., f1=(-16, 0)), dict(x=-20, y=5, lean=-10, sq=1.05, wide=1., head=(-3, -2, .04), maw=1.2, big=1.66, tail=TBACK, A=((-34, -96), (-30, -122), -1.2, .5), pil=(-24, -142, .5, 1.), B=((34, -94), (48, -114), -.9, .5), f1=(-38, -9), f2=(28, -2)),
    dict(x=-46, y=0, lean=-24, sq=.86, wide=1.04, head=(-5, 4, .04), maw=.11, big=1.66, eyes=0., back=0, A=((-44, -54), (-58, -26), 2.1, .4), pil=(-66, -8, -1.2, .6), B=((34, -84), (56, -96), -.6, .4), f1=(-40, 0), f2=(44, 0), belly=.7), dict(maw=.02, big=1.55, head=(-4, 6, .02), eyes=.2, sq=.84), dict(x=-38, lean=-14, sq=.90, maw=0., big=1.3, head=(0, 0, .22), eyes=.0, belly=1.0, tail=TLOW, A=((-42, -58), (-50, -38), 2., .24), pil=(-58, -19, -.2, 1.), B=((42, -64), (30, -46), 2.7, .22), f1=(-34, 0), f2=(38, 0)), dict(x=-24, lean=-6, sq=.96, big=1.12, head=(0, 1, .06), eyes=.5, belly=1.15, ton=.5, curl=1.4), dict(x=-10, lean=-2, sq=.99, big=1.02, head=(0, 0, 0), belly=.9, ton=.6, curl=1.2, tail=TAIL, f1=(-20, -4), f2=(26, 0), A=BASE['A'], B=BASE['B'], pil=BASE['pil']), dict(x=-2, lean=-1, big=1., belly=.7, ton=.45, curl=1., eyes=.46, f1=(-13, 0), f2=(19, 0)))
def heavy(i):
    f = idle(0) if i == 0 else figure(**{**HV[i], 'spin': i / 24})
    if i in (3, 4, 5, 6):                                              # it breathes in: whatever you were thinking goes that way
        k = (i - 2) / 4; a = (CX - 38 + 3 * i, GROUND - 104)
        def go():
            u, v = X - a[0], Y - a[1]; r = np.hypot(u, v); an = np.arctan2(v, u); w = (an * 4.4 + r * .035 + i * .9) % 1; f.glow(np.where((u < -6) & (np.abs(an) > 2.2) & (r > 34) & (r < 84 + 44 * k) & (w < .16 + .10 * (1 - r / 130)) & (Y < GROUND), (.25 + .55 * k) * (1.15 - r / 150) * (.6 + .7 * ((r * .045 + i * .37) % 1)), 0), DREAM)
        behind(f, go); down(f, -104 + 9 * i, -84, 9, 50 - 6 * (i - 3), 1., i)
    if i == 7: behind(f, lambda: [sweep(f, CX - 40, GROUND - 84, 84 - 9 * k, 5.6, 4.0, 12., .7 - .2 * k, DREAM) for k in range(2)])
    if i == 8:
        def go():
            x, y = CX - 162, GROUND - 62; f.glow(blast(x, y, 66, 1.2, 5, .8), DREAM); an, r = np.arctan2(Y - y, X - x), np.hypot(X - x, Y - y); k = (an * 9 / math.pi + .2) % 1; f.glow(np.where((np.abs(k - .5) < .30 * (1 - r / 104)) & (r > 34) & (r < 104) & (Y < GROUND), 1.1 - .7 * r / 104, 0), EYES)
        behind(f, go); down(f, -158, -54, 20, 78, 1., 5); dust(f, CX - 96, GROUND - 1, 9, 62, .9, 3)
    if i == 9: behind(f, lambda: f.glow(blast(CX - 158, GROUND - 58, 46, .42, 8, .8), DREAM)); down(f, -158, -48, 20, 88, 1., 5, 14); dust(f, CX - 96, GROUND - 2, 8, 70, .7, 3)
    if i == 10: down(f, -158, -40, 16, 92, 1., 5, 30)
    return f
HT = steps(BASE, dict(x=9, lean=14, sq=.97, head=(5, -4, .34), maw=.34, eyes=1.1, brow=-1.2, ton=0., tail=TUP, A=((-44, -72), (-58, -66), 2.9, .5), pil=(-72, -52, .4, 1.), B=((48, -74), (58, -72), .2, .5), f1=(-12, -6)), dict(x=14, lean=19, sq=.94, head=(6, -2, .42), maw=.42, A=((-44, -80), (-58, -84), -2.9, .5), pil=(-74, -76, .7, 1.), B=((50, -80), (62, -86), -.3, .5), f1=(-14, -9)), dict(x=13, lean=11, sq=.93, head=(4, 2, .20), maw=.12, eyes=.8, A=((-43, -64), (-54, -52), 2.4, .3), pil=(-65, -34, .1, 1.), B=((47, -64), (44, -50), 2.4, .3), tail=TLOW, f1=(-13, 0)), dict(x=8, lean=5, sq=.95, head=(2, 3, .06), maw=0., eyes=.7, brow=.6, ton=.15, A=BASE['A'], pil=BASE['pil'], B=BASE['B']), dict(x=4, lean=2, sq=.98, head=(1, 1, .02), eyes=.55, brow=.4, tail=TAIL, ton=.3), None)
def hurt(i):
    f = idle(0) if i == 6 else figure(**HT[i])
    if i < 5: down(f, -66, -58, 12, 26 + 9 * i, 1., 7, 9 * i)
    return f
DT = steps(BASE, dict(HT[0]), dict(HT[1]), dict(x=11, lean=8, sq=.95, head=(3, 1, .12), maw=.10, eyes=.6, brow=-.6, ton=0., A=((-43, -62), (-54, -46), 2.2, .3), pil=(-64, -26, 0., 1.), B=((46, -62), (40, -46), 2.5, .3), f1=(-13, 0)), dict(x=8, lean=5, sq=.97, head=(3, -1, .22), maw=.42, eyes=.1, tail=TAIL), dict(x=7, lean=6, sq=.96, head=(3, -1, .26), maw=.56, eyes=0.), dict(x=5, lean=0, sq=.88, head=(0, 3, 0.), maw=.12, eyes=.3, tail=TLOW, pil=(-66, -14, -.6, .8), A=((-42, -56), (-54, -30), 2., .24), stars=.9), dict(x=2, lean=-7, sq=.72, wide=1.06, head=(-3, 8, -.10), maw=0., eyes=.18, pil=(-80, -12, -1.4, .62), A=((-42, -48), (-60, -26), 2.4, .24), B=((42, -52), (30, -30), 2.6, .24), f1=(-15, 0), f2=(23, 0)), dict(x=0, lean=-11, sq=.54, wide=1.14, head=(-6, 12, -.04), eyes=.05, pil=(-82, -13, -1.5, .60), A=((-40, -40), (-58, -16), 2.8, .2), belly=.4, stars=.8),
    dict(x=-2, sq=.44, wide=1.18, lean=-12, head=(-9, 8, .06), eyes=0., wrap=1, fan=.8, tail=((46., -40.), (62., -20.), (36., -26.), (4., -40.), (-14., -44.), (-28., -36.)), belly=.2, stars=.7, ton=.0), dict(sq=.42, fan=.95, tail=((50., -34.), (54., -26.), (30., -36.), (2., -48.), (-14., -44.), (-30., -28.)), belly=.0, stars=.55), dict(sq=.44, stars=.42, ton=.16), dict(sq=.42, stars=.3), dict(sq=.44, stars=.2), dict(sq=.42, stars=.0))
def death(i):
    f = figure(**{**DT[min(i, len(DT) - 1)], 'spin': i / 24})
    if i < 5: down(f, -66, -58, 12, 26 + 9 * i, 1., 7, 9 * i)
    if i > 6: k = (i - 6) / 6; dreams(f, max(0., min(1., k * 3) * (1.35 - .42 * k)), [(-20 - 26 * k, -44 - 62 * k), (14 + 3 * math.sin(i), -40 - 88 * k), (40 + 20 * k, -36 - 56 * k)])
    f.gone = {11: .10, 12: .27, 13: .47, 14: .68, 15: .90, 16: 9}.get(i, 0); return f
CLIPS = dict(idle=(idle, 24), attack=(attack, 10), heavy=(heavy, 14), cast=(cast, 12), hurt=(hurt, 7), death=(death, 17)); STRIKES = dict(attack=[5], heavy=[8]); VOICE, HEAVY_VOICE, LIGHT, BITS = 'troll', 'voidmage_drain', DREAM, FUR
