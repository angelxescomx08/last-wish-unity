"""Nutria Bandolera: a belt full of clams, one stone, and a face that nobody has ever reported to the guards."""
import kit; CANVAS = (268, 172, 170, 152); kit.canvas(*CANVAS)
from kit import *
FUR = ramp('200e14', '4e2620', '844628', 'b87438', 'e8ae66'); CREAM = ramp('6c4c44', 'b89478', 'ecd4a8', 'fff6de'); HAT = ramp('0a0a16', '1e1c34', '3c385a', '6e6890'); CLOTH = ramp('0a2c40', '147080', '3cb8b0', 'aef0d4'); LEATH = ramp('2a0e10', '6c2a1c', 'a8542c'); SHELL = ramp('7c4058', 'd4889a', 'fcccc4', 'fff6ee'); STONE = ramp('22283c', '505c78', '8c9cb0', 'd0dce0'); NOSE = ramp('140a14', '3c2430', '9c7c88'); AQUA = ramp('10305c', '1f68a4', '48b0d8', 'a4ecf0', 'ffffff'); EYE = ramp('3c1808', 'a8581c', 'f0b04c', 'fff8dc')
PALETTE = FUR + CREAM + HAT + CLOTH + LEATH + SHELL + STONE + NOSE + AQUA
#  a1, a2: near and far arm (elbow, wrist); stone: where it is from the near paw, its turn (loose=1: on the paper); hat: how it has moved on her head (or loose); knot: how far the ends of cloth fly; tail; rot, drop: the whole otter turned; wet: the water; mouth: 0 the smile, 1 open; k1, k2: haunches (where each foot is)
BASE = dict(x=0., y=0., lean=0., sq=1., head=(0., 0., 0.), eyes=1., brow=0., mouth=0., a1=((19., -37.), (10., -24.)), a2=((-20., -33.), (-28., -38.)), stone=(-2., -6.5, 0.), near=0, lstone=0, hat=(0., 0., 0.), lhat=0, knot=0., tail=((13., -11.), (28., -6.), (41., -5.), (51., -9.), (57., -19.)), f1=(10., 0.), f2=(-8., 0.), rot=0., drop=(0., 0.), wet=0., wave=0., blush=.0, clam=None)
def figure(**kw):
    p = dict(BASE); p.update(kw); f = Fig(); at0 = bend(p['x'], p['y'], p['lean'], p['sq'], 1., 76.); tn = about((4, -22), p['rot'], p['drop']); at = lambda q: at0(tn(q)); P = lambda *L: [at(q) for q in L]; ro = p['rot']; free = np.ones((H, W), bool); hair = lambda q=0, d=0: .20 * (noise(X * .62, Y * .30, 6) - .5); kn = p['knot']
    u = p['wet']; wx, wy = CX + 6, GROUND - 5
    if u > .02:                                                    # her own river: the far half of the pool
        e = np.hypot((X - wx) / (64 * u), (Y - wy) / (6.4 * u)); far = (e < 1) & (Y < GROUND + 1); f.ink(far, AQUA, .28 + .10 * np.sin(Y * 1.9 + np.sin(X * .10 + tau * p['wave'])), .4); f.flat((np.abs(e - .96) < .05) & (Y < wy + 1), AQUA[3])
    T = P(*p['tail']); m, q, d = f.limb(T, (7.6, 7.2, 6., 4.2, 1.4), FUR, -.02, hair, n=80); f.stroke([(x, y + 3) for x, y in T[1:4]], FUR[1], .6, m)
    def haunch(ft, hp, lo):
        h = at(hp); t = (CX + p['x'] + ft[0], min(GROUND, GROUND - p['y'] + ft[1])) if abs(ro) < .2 else at(ft); v = (t[0] - h[0], t[1] - h[1]); L = math.hypot(*v) or 1; v = (v[0] / L, v[1] / L); n = (-v[1], v[0]); Q = lambda s, o: (h[0] + v[0] * L * s + n[0] * o, h[1] + v[1] * L * s + n[1] * o)
        f.form([Q(.80, -4), Q(.76, 5), Q(.84, 12), Q(.90, 16, ) + (1,), Q(.98, 15), Q(1.02, 17) + (1,), Q(1.03, 6), Q(1.02, -5)], NOSE, 3, .46 + lo); [f.stroke([Q(.86, 5), Q(.94 + .03 * k, 15)], NOSE[0], .5) for k in (0, 1.6)]
        f.form([Q(-.5, 7), Q(.05, 9.6), Q(.5, 8), Q(.86, 5), Q(.9, -4), Q(.5, -8), Q(-.1, -8.6), Q(-.5, -6)], FUR, 7, lo + .03, add=hair())
    haunch(p['f2'], (-6, -13), -.14)
    def paw(w, d, lo):
        for a in (-.7, -.1, .5): f.limb([w, (w[0] + math.cos(d + a) * 5.4, w[1] + math.sin(d + a) * 5.4)], (2.2, 1.5), NOSE, lo + .24, n=10)
    def arm(s, A, lo):
        a, e, w = P(s, *A); d = math.atan2(w[1] - e[1], w[0] - e[0]); paw(w, d, lo); f.limb([a, ((a[0] + e[0]) / 2, (a[1] + e[1]) / 2 + 1), e, ((w[0] + e[0]) / 2, (w[1] + e[1]) / 2 + .6), w], (5.4, 5., 4.2, 3.7, 3.), FUR, lo, hair, n=44); return w, d
    def rock(w):                                                   # the same one as always, polished by use
        sx, sy, sr = p['stone']; so = (CX + sx, min(GROUND - 4.4, GROUND + sy)) if p['lstone'] else (w[0] + sx, w[1] + sy); S_ = about(so, sr); Q = lambda *L: [S_((so[0] + a, so[1] + b)) for a, b in L]
        f.form(Q((-7.6, 1), (-6, -4), (0, -5.6), (6, -4.4), (8, .4), (5.4, 4.4), (-1, 5.4), (-6, 4.4)), STONE, 5, .10, .2); f.stroke(Q((-2, -3), (0, 0), (-1, 2.6)), STONE[1], .55); f.stroke(Q((0, 0), (3, 1)), STONE[1], .5)
        if not p['lstone'] and abs(sx) + abs(sy) < 10: d = math.atan2(sy, sx); [f.limb([w, (w[0] + math.cos(d + a) * 6, w[1] + math.sin(d + a) * 6)], (2., 1.4), NOSE, .30, n=10) for a in (-.9, .9)]
    w2, d2 = arm((-6, -46), p['a2'], -.10)
    if not p['near'] and not p['lstone']: rock(w2)
    # one long otter
    body = f.form(P((-8, -54), (-13, -46), (-15.6, -34), (-17, -20), (-13, -7), (-2, -3), (12, -4), (20, -13), (19, -27), (13, -41), (8, -53)), FUR, 12, .04, add=hair())
    bel = f.form(P((-8, -52), (-12, -44), (-14.4, -33), (-15.4, -20), (-11.6, -9), (-3, -6), (3, -13), (2, -28), (-1, -42), (-3, -52)), CREAM, 8, .10, line=FUR[1], add=.6 * hair())
    for a, b in ((-9, -37), (-5, -13), (-9, -16)): f.stroke(P((a, b), (a + 1.6, b + 2.6), (a + 3.2, b)), CREAM[1], .5, bel)
    # the sash and the belt of clams
    z = [(-16.4, -21), (-6, -17), (8, -17), (20, -21)]; f.form(P(*z, (19.6, -28), (8, -23.6), (-6, -23.6), (-16, -27)), CLOTH, 4, .06); f.stroke(P((-15.6, -24), (-6, -20.4), (8, -20.4), (19, -24.6)), CLOTH[0], .6)
    q = P((15, -22))[0]; [f.form([(q[0] - 2, q[1]), (q[0] + 3, q[1] - 1), (q[0] + 5 + a + 3 * kn, q[1] + 8), (q[0] + 3.4 + a * 1.4 + 5 * kn, q[1] + b, 1), (q[0] - 1 + a + 3 * kn, q[1] + 9)], CLOTH, 2, c) for a, b, c in ((3, 13, -.04), (-2, 15, .10))]; f.orb(q[0], q[1], 3., 2.8, CLOTH, .14)
    B = P((8, -50), (0, -41), (-9, -30), (-15, -24)); f.limb(B, (2.6, 2.7, 2.7, 2.4), LEATH, .14, n=50)
    for t in (.16, .42, .68, .92):
        c, c2 = curve(B, t), curve(B, t + .03); a = math.atan2(c2[1] - c[1], c2[0] - c[0]) + math.pi / 2; S_ = lambda s, o: (c[0] + math.cos(a) * o + math.cos(a + 1.57) * s, c[1] + math.sin(a) * o + math.sin(a + 1.57) * s)
        f.form([S_(0, -4.4), S_(3.4, -2.6), S_(4.2, 1.4), S_(2.4, 4), S_(0, 4.6), S_(-2.4, 4), S_(-4.2, 1.4), S_(-3.4, -2.6)], SHELL, 3, .12, line=LEATH[0]); [f.stroke([S_(0, -3.4), S_(k, 3.4)], SHELL[1], .45) for k in (-2.4, 0, 2.4)]
    haunch(p['f1'], (9, -13), .06)
    # the face that gets her out of everything
    hx_, hy_, r = p['head']; o = at((-5, -62)); o = (o[0] + hx_, o[1] + hy_); r += ro + p['lean'] * .012; T_ = about(o, r); K = lambda *L: [T_((o[0] + a * 1.12, o[1] + b * 1.08)) + tuple(z) for a, b, *z in L]; mo = p['mouth']
    f.form(P((-10, -50), (10, -50)) + K((11, 0), (0, 4), (-10, 4)), FUR, 7, .0, add=hair())
    q = K((12, -6))[0]; [f.form([(q[0] - 1, q[1] - 2), (q[0] + 6, q[1] - 2 + b * .3), (q[0] + 11 + 5 * kn, q[1] + b), (q[0] + 13 + 7 * kn, q[1] + b + 4 - 4 * abs(kn), 1), (q[0] + 7 + 4 * kn, q[1] + b + 3), (q[0], q[1] + 2)], CLOTH, 2, c) for b, c in ((5, -.06), (0, .10))]
    f.orb(*K((-9, -9))[0], 3.2, 3.2, FUR, -.1); f.orb(*K((11, -8))[0], 3.8, 3.8, FUR, .06); f.orb(*K((11, -7.4))[0], 1.9, 1.9, CREAM, -.1, line=FUR[1])
    h = f.form(K((-14, -3), (-12, -10), (-4, -14), (5, -13.6), (12, -9), (15, -1), (13, 6), (6, 10.6), (-4, 11), (-12, 8), (-15, 3)), FUR, 9, .08, add=hair())
    f.form(K((13, 0), (17, 3, 1), (13.4, 4), (15.6, 7.4, 1), (11, 7), (12, 10, 1), (6, 9), (8, 2)), FUR, 3, .10)
    if mo > .05: f.form(K((-13, 6), (-12, 9 + 3 * mo), (-7, 11 + 4 * mo), (-1, 9 + 2 * mo), (1, 5)), CREAM, 3, .0, line=FUR[1]); f.flat(ring(K((-12, 5), (-11, 7.4 + 3 * mo), (-7, 8.6 + 4 * mo), (-2.6, 7 + 2 * mo), (-1, 4.6))), LEATH[0]); f.flat(ring(K((-9.6, 8 + 2 * mo), (-7, 7 + 2 * mo), (-4, 8 + 1.4 * mo), (-7, 8.4 + 3.6 * mo))), SHELL[1])
    f.form(K((-19, 1), (-15, -2.4), (-8, -1.4), (-1, 1), (3.4, 3.6), (2, 7), (-4, 8 if mo <= .05 else 6.4), (-10, 7.4 if mo <= .05 else 6), (-16, 7 if mo <= .05 else 5.6), (-20, 4)), CREAM, 5, .14, line=FUR[2])
    f.form(K((-20, -1.4), (-17.4, -3.6), (-13.4, -3), (-12.8, -.8), (-15.6, 1.4), (-19, .8)), NOSE, 3, .0, line=NOSE[0]); q = K((-17.6, -2))[0]; f.flat(np.hypot(X - q[0], (Y - q[1]) * 1.4) < 1.1, NOSE[2])
    if mo <= .05: f.stroke(K((-15.6, 1), (-15, 3.6), (-11, 5.4), (-6, 4.4), (-3, 2)), FUR[0], .8); f.stroke(K((-15.4, 3.4), (-18, 4.8)), FUR[0], .7); f.slab(K((-14.4, 4.4), (-12.4, 5), (-13.6, 7)), SHELL, .95)
    for a, b in ((-9, .6), (-6.4, 2.4), (-9.4, 3)): q = K((a, b))[0]; f.flat((np.abs(X - q[0]) < .6) & (np.abs(Y - q[1]) < .6), CREAM[1])
    for a, b in ((8, -1), (9.4, 2.6), (8, 6)): f.stroke(K((-3, b * .4 + 1.6), (3, b * .8), (a + 5, b)), CREAM[3], .45, free, 18)
    for a, b in ((-24, 0), (-25, 4.4), (-22, 8)): f.stroke(K((-17, 2.6 + b * .1), (a, b)), CREAM[2], .45, free, 12)
    if p['blush'] > 0: q = K((4.4, 1.4))[0]; f.flat((np.hypot((X - q[0]) / 3, (Y - q[1]) / 1.5) < 1) & CHECK & h, SHELL[1])
    for ex, w, s in ((-10.4, 3.7, 1), (1.8, 5., -1)):              # two wet beads
        q = K((ex, -4.8))[0]; op = p['eyes']; g = np.hypot((X - q[0]) / w, (Y - q[1]) / (w * 1.12 * max(.05, op))); b = p['brow']
        if op < .2: f.stroke(K((ex - w, -4.6 + .4 * s), (ex, -3), (ex + w, -4.6 - .4 * s)), FUR[0], .9); continue
        f.flat((np.hypot((X - q[0]) / (w + .9), (Y - q[1]) / (w * 1.12 * op + .9)) < 1) & h, FUR[4]); m = (g < 1) & h & (Y > q[1] - w * op + b * (1.6 - s * .5 * (X - q[0]))); f.flat(m, NOSE[0]); f.glow(np.where(m & (g < .82), np.clip(.60 * (Y - q[1] - .6) / w, 0, .5), 0), EYE); f.flat(m & (np.abs(X - q[0] + w * .34) < 1.05) & (np.abs(Y - q[1] + w * .40) < 1.05), AQUA[4]); f.flat(m & (np.abs(X - q[0] - w * .4) < .6) & (np.abs(Y - q[1] - w * .3) < .6), AQUA[4])
        if b > .1: f.stroke(K((ex - w - .8, -11 - b * (1 if s < 0 else -1.4)), (ex + w + .8, -11 - b * (1 if s > 0 else -1.4))) if 0 else K((ex - w - .6, -10.4 + (2.4 * b if s < 0 else -.6 * b)), (ex + w + .6, -10.4 + (2.4 * b if s > 0 else -.6 * b))), FUR[0], 1.1)
    f.form(K((-13.6, -9.4), (-6, -12), (4, -12.4), (14, -8), (13, -12.6), (4, -17), (-6, -16), (-12.4, -13)), CLOTH, 3, .10); f.stroke(K((-12.8, -11.2), (-5, -14), (4, -14.6), (12.8, -10.4)), CLOTH[1], .5)
    gx, gy, gr = p['hat']; ho = (CX + gx, min(GROUND - 3, GROUND + gy)) if p['lhat'] else (lambda z: (z[0] + gx, z[1] + gy))(K((1.6, -17.4))[0]); gr += .10 + (0 if p['lhat'] else r); H_ = about(ho, gr); M = lambda *L: [H_((ho[0] + a, ho[1] + b)) + tuple(z) for a, b, *z in L]          # flat crown, brim turned up all round, two pompoms
    f.form(M((-15, -5), (-9, -2.4), (0, -1.4), (9, -2.4), (15, -5), (12, -7), (0, -5), (-12, -7)), HAT, 2, -.1); f.form(M((-7.6, -2), (-9, -10), (-7.6, -14), (0, -15.4), (7.6, -14), (9, -10), (7.6, -2)), HAT, 5, .0); f.form(M((-8.4, -4), (-8.8, -7), (0, -6), (8.8, -7), (8.4, -4), (0, -2.6)), CLOTH, 2, .02)
    f.form(M((-16, -5.6), (-15, .4), (-8, 3.6), (0, 4.4), (8, 3.6), (15, .4), (16, -5.6), (12.4, -2.6), (6, -.4), (0, .2), (-6, -.4), (-12.4, -2.6)), HAT, 3, .06); f.stroke(M((-15, -3), (-8, 1), (0, 2), (8, 1), (15, -3)), HAT[3], .5)
    for a, b in ((-12, 1.6), (-8.4, -10)): q = M((a, b))[0]; f.orb(q[0], q[1], 2.3, 2.3, CLOTH, .22)
    # the near paw: thumb in the sash, or whatever is needed
    w1, d1 = arm((5, -46), p['a1'], .09)
    if p['near'] or p['lstone']: rock(w1)
    if p['clam']: x, y, op = p['clam']; q = at((x, y)); [f.form([(q[0] - 5, q[1]), (q[0] - 4, q[1] - s * (3.6 + 2 * op)), (q[0] + 1, q[1] - s * (5 + 3 * op)), (q[0] + 5, q[1] - s * (3 + 2 * op)), (q[0] + 5.6, q[1])], SHELL, 3, .06 + .1 * s) for s in (-1, 1)]; f.glow(np.where(np.hypot(X - q[0] + 2, Y - q[1]) < 1.6 + op, .9 * op, 0), AQUA)
    if u > .02:                                                    # and the near half of it, over her
        near = (e < 1) & (Y > wy + 1.2 * np.sin(X * .22 + tau * p['wave'])) & (Y < GROUND + 2); f.part(near, AQUA, .36 + .10 * np.sin(Y * 1.7 - np.sin(X * .13 + tau * p['wave']) * 2), .5, line=AQUA[3]); f.flat(near & (np.abs(e - .97) < .05), AQUA[3]); low = (Y > GROUND + 1.5) | (Y > wy + 1) & (e >= 1) & (u > .5); f.solid &= ~low; f.lit &= ~low
        for x, w, k in ((-34, 9, 0), (26, 11, 2), (-6, 7, 4), (44, 6, 1)): y = GROUND - 2.4 - (k % 3); f.flat(near & (np.abs(X - wx - x * u - 3 * math.sin(tau * p['wave'] + k)) < w) & (np.abs(Y - y) < .6), AQUA[3])
    f.p = p; return f
def idle(i):                                                      # up goes the stone, one turn, and back to the paw without looking
    t, b, l, l2, l3 = sway(i); u = (i - 3) / 9.; up = 4 * u * (1 - u) if 0 < u < 1 else 0.; g = {2: 1.5, 3: -2., 12: 2.4, 13: 1.4}.get(i, 0.)
    return figure(sq=1 + .012 * b, lean=-.8 * l, head=(-.4 * l, -.7 * b - .6 * up, .05 * up + .02 * l2), eyes={17: .4, 18: .1, 19: .5}.get(i, 1.), a1=((19 + .4 * l, -37 - .6 * b), (10, -24 - .3 * b)), a2=((-20 - .3 * l, -33 + .5 * g), (-28 - .4 * l2, -38 + g)), stone=(-2 - 1.5 * up, -6.5 - 25 * up, tau * u if up else 0.), knot=.10 * l3, hat=(0, -.4 * b, .02 * l3), tail=((13, -11), (28, -6 - .3 * b), (41, -5 - .8 * max(0, l2)), (51 + .6 * l2, -9 - 1.6 * l2), (57 + 1.4 * l3, -19 - 3 * l3)), blush=1. if i > 13 else 0.)
AT = steps(BASE, None, dict(lean=3, sq=.97, head=(1, 1, .02), a1=((20, -46), (12, -54)), a2=((-19, -38), (-24, -46)), stone=(6, -10, .3), brow=.6, knot=-.1), dict(x=3, lean=8, sq=.92, head=(2, 2, .06), brow=1., near=1, a1=((25, -52), (29, -69)), stone=(1, -7, .8), a2=((-20, -45), (-32, -52)), knot=-.25, tail=((13, -11), (27, -5), (38, -6), (45, -14), (44, -25)), hat=(0, 0, -.05)), dict(x=5, lean=13, sq=.88, head=(3, 2, .08), mouth=.6, a1=((27, -53), (36, -68)), stone=(3, -7, 1.1), a2=((-20, -48), (-34, -56)), tail=((13, -11), (26, -4), (35, -7), (38, -17), (32, -26))),
    dict(x=-30, y=24, lean=-8, sq=1.08, rot=-.24, head=(-1, -1, .16), mouth=1., eyes=1.05, a1=((-5, -37), (-31, -49)), stone=(-5, -7, 2.), a2=((-19, -42), (-33, -40)), f1=(18, 1), f2=(4, 4), hat=(4, -7, .3), knot=.9, tail=((13, -11), (28, -8), (43, -10), (56, -7), (68, -12))), dict(x=-50, y=13, lean=-12, sq=.96, rot=-.32, head=(-1, 3, .10), mouth=.8, brow=1.2, a1=((-10, -37), (-36, -42)), stone=(-6, 0, 2.7), a2=((-20, -34), (-35, -34)), f1=(20, -2), f2=(6, 2), hat=(-3, -1, -.12), knot=.7, tail=((13, -11), (29, -13), (43, -22), (53, -33), (64, -38))),
    dict(x=-43, y=22, lean=-2, sq=1., rot=.10, head=(1, 0, .02), mouth=.3, brow=.3, a1=((4, -36), (-22, -46)), stone=(-5, -4, 3.4), a2=((-20, -38), (-34, -44)), f1=(12, -2), f2=(-8, -5), hat=(2, -6, .16), knot=-.2, tail=((13, -11), (28, -14), (42, -12), (54, -4), (62, 6))), dict(x=-24, y=14, rot=.12, a1=((18, -44), (8, -54)), stone=(-3, -20, 4.6), a2=((-20, -40), (-31, -50)), hat=(1, -8, .1), knot=-.6, near=0, tail=((13, -11), (27, -12), (40, -6), (51, 3), (58, 11)), f1=(10, 2), f2=(-9, 0), mouth=0., brow=0.), dict(x=-7, y=0, rot=0., lean=1, sq=.92, head=(0, 2, 0.), a1=((20, -38), (10, -26)), a2=((-20, -34), (-28, -40)), stone=(-3, -18, 5.6), hat=(0, 1, 0.), knot=.3, tail=BASE['tail'], f1=(10, 0), f2=(-8, 0)), dict(x=-2, sq=1.01, lean=0, head=(0, 0, 0.), a1=BASE['a1'], a2=((-20, -32), (-28, -36)), stone=(-2, -6, 6.28), hat=(0, 0, 0.), knot=0.))
def attack(i):
    f = idle(0) if i == 0 else figure(**AT[i])
    if i == 4: dust(f, CX + 6, GROUND - 1, 6, 14, .9, 3); s, l, k = f.solid, f.light.copy(), f.lit.copy(); sweep(f, CX - 28, GROUND - 74, 34, 5.9, 3.5, 9, .9, STEELARC); f.light[s], f.lit[s] = l[s], k[s]
    if i == 5: f.glow(blast(CX - 106, GROUND - 49, 15, 1., 7, 1.) * (~f.solid), AQUA); [f.glow(np.where((np.abs(((X - CX + 106) * math.sin(a) - (Y - GROUND + 49) * math.cos(a))) < 1.2) & (((X - CX + 106) * math.cos(a) + (Y - GROUND + 49) * math.sin(a)) > 12) & (((X - CX + 106) * math.cos(a) + (Y - GROUND + 49) * math.sin(a)) < 23), .85, 0) * (~f.solid), AQUA) for a in (1.6, 2.4, 3.2, 4., 4.8)]
    if i == 8: dust(f, CX - 6, GROUND - 1, 6, 22, .8, 5)
    return f
LAID = dict(near=1, rot=1.46, lean=0., sq=1., f1=(-3., 5.), f2=(-11., 2.), tail=((8., -8.), (9., 6.), (8., 18.), (3., 28.), (-6., 35.)), wet=1., a2=((-19., -46.), (-21., -34.)))
CT = steps(BASE, None, dict(lean=3, sq=.97, head=(1, 1, .06), eyes=.6, a2=((-20, -34), (-27, -42)), wet=.25, wave=.1, blush=1.), dict(lean=8, sq=.94, near=1, rot=.25, drop=(2, -1), head=(2, 0, -.1), a1=((14, -36), (-6, -42)), stone=(-4, -6, .4), a2=((-22, -42), (-30, -54)), wet=.65, wave=.2, f2=(-9, -6), f1=(10, 0), knot=-.4, tail=((13, -11), (23, -7), (32, -9), (36, -18), (33, -28))), dict(LAID, rot=.95, drop=(2, 0), head=(2, 0, -.4), a1=((8, -40), (-18, -46)), stone=(-3, -6, .6), a2=((-24, -48), (-34, -58)), f1=(2, 0), f2=(-10, -8), wet=.9, wave=.3, tail=((10, -10), (14, 4), (16, 14), (14, 24), (8, 32)), eyes=1.),
    dict(LAID, drop=(-6, 6), head=(-2, -3, -.74), a1=((0, -50), (-30, -44)), stone=(0, -6, 0.), eyes=.9, wave=.4, clam=(-17, -31, 0.), knot=0.), dict(drop=(-6, 7), a1=((-2, -52), (-36, -42)), stone=(0, -6, .3), wave=.5, eyes=1.), dict(drop=(-6, 8), a1=((0, -49), (-23, -36)), stone=(-3, -4, -.2), wave=.6, clam=(-18, -31, 1.), eyes=.1), dict(drop=(-6, 7), a1=((0, -50), (-24, -48)), stone=(5, -5, 0.), wave=.7, clam=(-19, -31, .7), mouth=.5, eyes=1.), dict(drop=(-6, 6), wave=.8, clam=None, mouth=0., eyes=.1, a1=((0, -48), (-20, -40)), stone=(-2, -5, 0.)),
    dict(LAID, rot=.8, drop=(1, 0), head=(1, 0, -.3), a1=((12, -40), (-10, -44)), stone=(-4, -6, .4), wet=.8, wave=.9, eyes=.9, f1=(6, 0), f2=(-10, -6), tail=((11, -10), (17, 2), (22, 10), (24, 20), (20, 30))), dict(BASE, sq=.95, lean=3, rot=.0, head=(0, 1, .04), wet=.3, wave=1., stone=(-2, -8, 0.), knot=.2, blush=1.), None)
def cast(i):
    if i in (0, 11): return idle(0)
    f = figure(**CT[i])
    if i in (3, 4): sparks(f, [(CX + 6 + 58 * math.cos(k * .62), GROUND - 10 - (24 - 8 * (i - 3)) * abs(math.sin(k * 1.9)), 1.1) for k in range(1, 10)], AQUA)
    if 5 <= i <= 8:
        for k in range(5): x, y = CX - 34 + k * 19 + 3 * math.sin(i + k), GROUND - 46 - (k * 13 + (i - 4) * 9) % 36; f.glow(np.where((np.abs(X - x) < 1) & (np.abs(Y - y) < 3.2) | (np.abs(Y - y) < 1) & (np.abs(X - x) < 3.2), .85 - .1 * (k % 3), 0) * (~f.solid), AQUA)
    return f
HT = steps(BASE, dict(x=6, y=4, lean=10, sq=.98, rot=.16, head=(4, -1, .28), mouth=1., eyes=.1, a1=((22, -50), (30, -62)), a2=((-20, -46), (-31, -56)), stone=(-10, -14, .8), hat=(5, -9, .4), knot=-.8, f1=(12, 0), f2=(-10, -6), tail=((13, -11), (28, -10), (40, -13), (48, -22), (48, -34))), dict(x=11, y=9, lean=13, rot=.19, head=(5, -1, .4), a1=((22, -54), (28, -68)), a2=((-18, -50), (-28, -62)), stone=(-15, -24, 2.), hat=(9, -19, .8), knot=-1., f1=(13, -3), f2=(-7, -10)), dict(x=10, y=2, lean=6, rot=.05, head=(2, 0, .14), mouth=.4, eyes=.7, a1=((21, -44), (22, -54)), a2=((-20, -42), (-30, -52)), stone=(-12, -29, 3.4), hat=(6, -20, .5), knot=.3, f1=(11, 0), f2=(-9, -2), tail=BASE['tail']),
    dict(x=7, y=0, lean=1, sq=.92, rot=0., head=(0, 2, 0.), mouth=0., brow=.9, eyes=1., a1=((20, -39), (14, -30)), a2=((-20, -36), (-29, -44)), stone=(-7, -23, 4.6), hat=(2, -9, .1), f2=(-8, 0), f1=(10, 0)), dict(x=4, sq=.98, head=(0, 1, 0.), a1=BASE['a1'], a2=((-20, -32), (-28, -36)), stone=(-3, -8, 6.), hat=(0, 1, 0.), knot=-.2), dict(x=1, sq=1., head=(0, 0, 0.), a2=BASE['a2'], stone=(-2, -6.5, 6.28), brow=.4, knot=0., hat=(0, 0, 0.)), None)
def hurt(i): return idle(0) if i == 6 else figure(**HT[i])
OUT = dict(lstone=1, lhat=1)
DT = steps(BASE, dict(HT[0]), dict(HT[1]), dict(OUT, x=9, lean=4, sq=1.02, head=(2, -1, .2), mouth=.6, eyes=1., brow=-.8, a1=((14, -36), (-6, -44)), a2=((-20, -38), (-12, -46)), stone=(-36, -30, 2.6), hat=(30, -118, 1.2), f1=(10, 0), f2=(-8, 0), knot=.2, tail=BASE['tail']), dict(x=9, lean=6, rot=.12, head=(2, 0, .3), eyes=.6, a2=((-22, -46), (-34, -54)), stone=(-42, -4, 3.4), hat=(38, -122, 2.4), wet=.3, wave=.2), dict(x=6, rot=.6, lean=3, drop=(2, -1), head=(2, 0, .1), eyes=.3, mouth=.8, a2=((-24, -52), (-34, -66)), stone=(-42, -4, 3.4), hat=(40, -112, 3.8), wet=.65, wave=.35, f1=(4, 0), f2=(-10, -6), tail=((11, -10), (17, 2), (24, 10), (30, 18), (30, 28))),
    dict(LAID, x=0, drop=(-4, 0), head=(0, 0, -.5), mouth=.5, eyes=.1, a1=((4, -52), (-16, -58)), a2=((-22, -50), (-34, -60)), hat=(36, -94, 5.1), wave=.5, knot=0.), dict(drop=(-4, 8), head=(0, 1, -.35), a1=((2, -54), (-8, -66)), a2=((-18, -54), (-20, -68)), hat=(28, -70, 5.9), wave=.62, mouth=.3), dict(x=2, drop=(-4, 10), head=(0, 1, -.3), a1=((8, -56), (10, -70)), a2=((-16, -52), (-16, -40)), hat=(20, -49, 6.4), wave=.74, mouth=.1), dict(x=5, drop=(-4, 11), hat=(21, -40, 6.2), wave=.86, mouth=0.), dict(x=9, drop=(-4, 13), hat=(24, -38, 6.32), wave=1.), dict(x=13, drop=(-4, 14), hat=(28, -37, 6.28), wave=1.12))
def death(i):
    f = figure(**DT[min(i, len(DT) - 1)])
    if i in (5, 6): sparks(f, [(CX + 6 + 56 * math.cos(k * .55), GROUND - 12 - (30 if i == 5 else 16) * abs(math.sin(k * 1.7)), 1.1) for k in range(1, 12)], AQUA)
    f.gone = {11: .10, 12: .27, 13: .47, 14: .68, 15: .90, 16: 9}.get(i, 0); return f
CLIPS = dict(idle=(idle, 24), attack=(attack, 10), cast=(cast, 12), hurt=(hurt, 7), death=(death, 17)); STRIKES = dict(attack=[5]); VOICE, LIGHT, BITS = 'rat', AQUA, FUR
