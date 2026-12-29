"""Carnicero de la Capilla: he carries the shop on his shoulders. Hams to one side; on the other, a clean hook with your size on the label."""
import kit; CANVAS = (388, 208, 230, 188); kit.canvas(*CANVAS)
from kit import *
SKIN = ramp('38131f', '7e323c', 'c2624e', 'ec9a74', 'ffd2a6'); APRON = ramp('47425c', '958da2', 'd2cac6', 'f3ede0', 'ffffff'); SHIRT = ramp('0a1826', '15384a', '26646e', '4d9a94', '9cd2b8'); MEAT = ramp('300e18', '6c1d24', 'aa382c', 'dc7046', 'ffb482'); STEEL = ramp('141927', '3d4a5e', '8292a4', 'ccd8dc', 'fbffff'); BOATER = ramp('53300f', 'ac782a', 'e8c25a', 'fff0aa'); HAIR = ramp('1e0f18', '50241c', '92462a', 'ce7e46'); WOOD = ramp('1a0f13', '472a20', '7c4e30', 'b6804a'); FLAME = ramp('6a1c10', 'e0581c', 'ffb43c', 'fff6c0')
PALETTE = SKIN + APRON + SHIRT + MEAT + STEEL + BOATER + HAIR + WOOD
#  yoke: how it tilts on his shoulders and how far it has jumped; sw: how all that hangs from it swings; e, w: elbow and wrist of the arm of the cleaver (near), a, held: where it points and whether he holds it (0: it is stuck in the yoke); e2, w2, a2: the arm of the steel; back: the near arm goes behind the head
#  f1, f2: his two clogs; hat: how far it has jumped; tash: the ends of the moustache; line: the free hook when he throws it (from his hand to the hook), else it hangs; stain: how dirty the apron is; flame: the candles
BASE = dict(x=0., y=0., lean=0., sq=1., wide=1., head=(0., 0., 0.), eyes=.8, brow=.3, jaw=0., look=0., yoke=(0., 0.), sw=0., sw2=0., e=(43., -52.), w=(6., -43.), a=-2.84, held=1, steel=1, e2=(-46., -50.), w2=(-41., -35.), a2=-1.98, back=0, up=0, f1=(-13., 0.), f2=(14., 0.), hat=(0., 0., 0.), tash=0., line=None, stain=1., shine=0., flame=1., hem=0., t=0.)
def figure(**kw):
    p = dict(BASE); p.update(kw); f = Fig(); at = bend(p['x'], p['y'], p['lean'], p['sq'], p['wide'], 92., .08); P = lambda *L: [at(q) for q in L]; hm = p['hem']; ty, tj = p['yoke']; o = at((4, -86)); ty += .011 * p['lean']
    Yk = lambda *L: [(o[0] + (q[0] - 4) * math.cos(ty) - (q[1] + 86) * math.sin(ty), o[1] - tj + (q[0] - 4) * math.sin(ty) + (q[1] + 86) * math.cos(ty)) + tuple(q[2:]) for q in L]
    # --- what hangs from the yoke, on the side of the shop
    def chain(a, b, n=None):
        d = math.hypot(b[0] - a[0], b[1] - a[1]); n = n or max(2, int(round(d / 2.7))); s = math.atan2(b[1] - a[1], b[0] - a[0])
        for k in range(n):
            u = (k + .5) / n; q = (a[0] + (b[0] - a[0]) * u, a[1] + (b[1] - a[1]) * u)
            if k % 2: f.stroke([(q[0] - 1.5 * math.cos(s), q[1] - 1.5 * math.sin(s)), (q[0] + 1.5 * math.cos(s), q[1] + 1.5 * math.sin(s))], STEEL[2], .7)
            else: d_ = np.hypot(X - q[0], Y - q[1]); f.part(d_ < 2.1, STEEL, .56, 0); f.flat(d_ < .8, STEEL[0])
    def hook(q, s, big=1.):
        c, z = math.cos(s), math.sin(s); B = lambda *L: [(q[0] + big * (u * c - v * z), q[1] + big * (u * z + v * c)) for u, v in L]; f.limb(B((0, 0), (0, 6), (1.4, 12), (-3.6, 16.4), (-8, 12.6), (-7.4, 7.4)), (1.7, 1.8, 2., 1.9, 1.5, .4), STEEL, .16, n=46); f.stroke(B((-.7, 1), (-.6, 6), (.4, 11)), STEEL[4], .5)
    def ham(q, s, k=1.):
        c, z = math.cos(s), math.sin(s); B = lambda *L: [(q[0] + k * (u * c - v * z), min(GROUND, q[1] + k * (u * z + v * c))) for u, v in L]; f.limb(B((0, 0), (0, 5), (1, 10)), (2.3, 1.9, 2.8), APRON, 0, n=14); f.form(B((-3, 7), (-8, 14), (-11, 23), (-9, 31), (-1, 35), (8, 32), (11, 24), (9, 15), (4, 7)), MEAT, 8, .04, .12); f.form(B((-9.6, 25), (-9, 31), (-1, 34.4), (7.6, 31.4), (10, 25), (5, 28), (0, 26.6), (-5, 28.4)), APRON, 3, .02); f.stroke(B((-5, 13), (-7, 20)), MEAT[4], .8)
        for u in (-1, 1): f.stroke(B((-7 * u, 13), (0, 19), (7 * u, 24)), APRON[3], .5)
        r = B((4, 20))[0]; f.flat(np.hypot(X - r[0], Y - r[1]) < 2.4 * k, WOOD[1]); f.flat((np.abs(X - r[0]) < .6) & (np.abs(Y - r[1]) < 1.8) | (np.abs(X - r[0]) < 1.5) & (np.abs(Y - r[1] + .6) < .6), APRON[4])           # the seal of the chapel
    def links(L, n, r=MEAT, lo=.04, w=3.3):                         # a string of sausages along a curve
        u = np.linspace(0, 1, 60); C = curve(L, u); d = np.concatenate([[0], np.cumsum(np.hypot(*np.diff(C, axis=0).T))]); at_ = lambda z: (float(np.interp(z * d[-1], d, C[:, 0])), float(np.interp(z * d[-1], d, C[:, 1])))
        for k in range(n):
            a, m, b = at_((k + .06) / n), at_((k + .5) / n), at_((k + .94) / n); f.limb([a, m, b], (1.1, w, 1.1), r, lo, n=18); f.stroke([(a[0] * .6 + m[0] * .4 - 1, a[1] * .6 + m[1] * .4 - .8), (m[0] - 1, m[1] - .9)], r[4], .6)
    S = lambda x, L, k=1.: (lambda q, s: ((q[0] + L * math.sin(s), q[1] + L * math.cos(s)), s, q))(Yk((x, -84))[0], (p['sw'] + p['sw2'] * k) - 0.)
    q, s, a = S(71, 5, 1.25); hook((a[0], a[1]), -s, .62); r = (q[0], q[1] + 2); c, z = math.sin(s), math.cos(s); links([r, (r[0] + 11 * c + 4, r[1] + 12 * z), (r[0] + 25 * c - 2, r[1] + 25 * z), (r[0] + 40 * c + 2, r[1] + 39 * z)], 4)
    q, s, a = S(54, 7); chain(a, q, 2); ham(q, -s)
    # the beam: a pew he took from the chapel, and nobody said a word
    def beam():
        f.form(Yk((-72, -90), (-71, -84.4), (4, -81), (76, -84.4), (77, -90), (4, -87.6)), WOOD, 3, .10, .2); f.stroke(Yk((-70, -88.4), (4, -86), (75, -88.4)), WOOD[3], .6); f.stroke(Yk((-69, -85.4), (4, -82.6), (74, -85.4)), WOOD[0], .5)
        for x in (-67.5, 52.5, 69.5): f.slab(Yk((x, -89.8), (x, -82.6), (x + 3, -82.6), (x + 3, -89.8)), STEEL, .54, .2)
        for x, h in ((-54, 8), (43, 6), (62, 10)):                 # what is left of the candles
            z = Yk((x - 2.4, -88), (x - 2.4, -88 - h), (x + 2.4, -88 - h), (x + 2.4, -88)); f.slab(z, APRON, .74, .3); f.orb((z[0][0] + z[3][0]) / 2, z[0][1], 4.2, 1.7, APRON, .1); q = ((z[1][0] + z[2][0]) / 2, z[1][1]); f.stroke([(z[1][0] + .8, z[1][1] + 1), (z[1][0] + .8, z[1][1] + 4)], APRON[4], .5)
            if p['flame'] > .1: f.glow(tongue(q[0], q[1], 10 * p['flame'], 2.9, -9 * p['sw'] - .8 * p['lean'] * .2, p['t'] * 2 + x * .13), FLAME)
        if not p['held']: z = Yk((25, -90))[0]; cleaver(z, -1.72, 0, True)
    # --- the cleaver
    def cleaver(q, a, grip=1, stuck=False):
        c, s = math.cos(a), math.sin(a); B = lambda *L: [(q[0] + u * c - v * s, q[1] + u * s + v * c) + tuple(w) for u, v, *w in L]
        if stuck: B = lambda *L: [(q[0] - (u - 30) * c + v * s, q[1] - (u - 30) * s - v * c) + tuple(w) for u, v, *w in L]
        f.limb(B((-9, .6), (-2, 0), (9, 0)), (2.7, 2.1, 2.2), WOOD, .16, n=20); [f.flat(np.hypot(X - r[0], Y - r[1]) < .8, STEEL[3]) for r in B((-6, .4), (5, 0))]
        m = f.form(B((8, 3.4, 1), (12, 4.6, 1), (37, 4.4, 1), (39, 0), (38, -14.6, 1), (24, -16.4), (12, -14, 1), (10, -4)), STEEL, 3, -.06); k = -(Y - q[1]) * c * (1 if not stuck else -1) + (X - q[0]) * s * (1 if not stuck else -1); f.ink(m & (k > 10.6), STEEL, .86); f.stroke(B((12, -10.8), (24, -12.6), (38, -11)), STEEL[1], .5, m); f.stroke(B((13, 2.4), (36, 2.2)), STEEL[4], .6, m)
        r = B((34, .4))[0]; f.flat(np.hypot(X - r[0], Y - r[1]) < 1.7, STEEL[0]); r = B((19, -16))[0]; f.flat((np.hypot(X - r[0], Y - r[1]) < 1.5) & m, STEEL[0]); f.stroke(B((16, -2), (22, -8)), STEEL[4], .7, m); f.stroke(B((19, -2), (24, -7)), STEEL[3], .5, m)
    def fist(q, d, lo=.08):
        c, s = math.cos(d), math.sin(d); B = lambda *L: [(q[0] + u * c - v * s, q[1] + u * s + v * c) for u, v in L]; f.form(B((-6, -5), (0, -7.4), (6, -6), (7.6, 0), (6, 6), (0, 7), (-6, 5)), SKIN, 5, lo)
        for k in range(4): f.stroke(B((6.4, -4.8 + k * 3.2), (1, -4.4 + k * 3)), SKIN[1], .55); f.stroke(B((6, -3.6 + k * 3.2), (3, -3.4 + k * 3)), SKIN[4], .5)
    def arm(s0, e, w, lo, d=1):                                      # one piece, and it is a ham as well
        a, b, c = at(s0), at(e), at(w); m1 = ((a[0] + b[0]) / 2, (a[1] + b[1]) / 2 - 2); m2 = (b[0] * .52 + c[0] * .48, b[1] * .52 + c[1] * .48); n = (-(c[1] - b[1]), c[0] - b[0]); l = math.hypot(*n) or 1; m2 = (m2[0] + n[0] / l * 2.6 * d, m2[1] + n[1] / l * 2.6 * d)
        f.limb([a, m1, b, m2, c], (9.4, 9.6, 8., 9.4, 5.4), SKIN, lo + .02, lambda q, d_: .13 * (noise(X * .4, Y * .4, 6) - .5) * (q > .5), n=60)
        for k in range(7): u = .58 + .05 * k; q = curve([a, m1, b, m2, c], u); z = 5 - 9 * (k % 3) / 2; f.stroke([(q[0] + n[0] / l * z, q[1] + n[1] / l * z), (q[0] + n[0] / l * z + 1.4, q[1] + n[1] / l * z + 1.8)], HAIR[2], .45)
        f.limb([a, m1, (b[0] * .74 + m1[0] * .26, b[1] * .74 + m1[1] * .26)], (11.2, 11., 9.4), SHIRT, lo, n=36); u = math.atan2(b[1] - m1[1], b[0] - m1[0]); q = (b[0] * .8 + m1[0] * .2, b[1] * .8 + m1[1] * .2); z = lambda i, j: (q[0] + i * math.cos(u) - j * math.sin(u), q[1] + i * math.sin(u) + j * math.cos(u)); f.form([z(-2.4, -9.8), z(2.6, -9.6), z(3.4, 0), z(2.6, 9.6), z(-2.4, 9.8), z(-1.4, 0)], SHIRT, 2, lo + .2); f.stroke([(a[0] - 2, a[1] - 5), (m1[0] - 2, m1[1] - 6)], SHIRT[4], .7); f.stroke([(a[0] + 2, a[1] + 4), (m1[0] + 1, m1[1] + 6), z(-4, 5)], SHIRT[0], .8)
    def near():
        W_ = at(p['w'])
        if p['held']: cleaver(W_, p['a'])
        arm((29, -73), p['e'], p['w'], .04, 1); fist(W_, p['a'] + (0 if p['held'] else .4))
    W2 = at(p['w2'])
    def steel():
        a = p['a2']
        if not (p['held'] and p['steel']): z = at((-30, -33)); f.limb([z, (z[0] - 1 + 6 * p['sw'], z[1] + 7)], (2.4, 2.2), WOOD, .1, n=12); f.limb([(z[0] - 1 + 6 * p['sw'], z[1] + 8), (z[0] - 3 + 18 * p['sw'], z[1] + 25)], (1.8, .8), STEEL, .1, n=16); return
        c, s = math.cos(a), math.sin(a); f.limb([(W2[0] - 9 * c, W2[1] - 9 * s), (W2[0] + 7 * c, W2[1] + 7 * s)], (2.6, 2.3), WOOD, .1, n=14); f.limb([(W2[0] + 8 * c, W2[1] + 8 * s), (W2[0] + 22 * c, W2[1] + 22 * s), (W2[0] + 37 * c, W2[1] + 37 * s)], (1.9, 1.7, .8), STEEL, .16, n=30); f.stroke([(W2[0] + 7.6 * c - 4 * s, W2[1] + 7.6 * s + 4 * c), (W2[0] + 7.6 * c + 4 * s, W2[1] + 7.6 * s - 4 * c)], STEEL[3], 1.2)
    if p['up']: steel(); arm((-29, -72), p['e2'], p['w2'], .02, -1)
    if p['back']: near()
    # --- legs: he has hardly any
    for (x, y), hx_, lo in ((p['f2'], 13, -.16), (p['f1'], -9, 0.)):
        a = at((hx_, -25)); b = (CX + p['x'] + x, min(GROUND, GROUND + y)); f.form([(a[0] - 10, a[1]), (a[0] + 10, a[1]), (b[0] + 8, b[1] - 8), (b[0] + 1, b[1] - 6.6), (b[0] - 7.6, b[1] - 8)], SHIRT, 5, lo - .1); f.stroke([(a[0] + 1, a[1] + 2), (b[0] + 1, b[1] - 9)], SHIRT[0], .7)
        f.form([(b[0] - 9, b[1] - 9), (b[0] + 8, b[1] - 9), (b[0] + 10, b[1] - 4), (b[0] + 10, b[1] + .5, 1), (b[0] - 11, b[1] + .5, 1), (b[0] - 17, b[1] - 3.4), (b[0] - 18, b[1] - 7.4, 1), (b[0] - 13, b[1] - 6.4)], WOOD, 4, lo + .14); f.stroke([(b[0] - 14, b[1] - 1.6), (b[0] + 9, b[1] - 1.6)], WOOD[0], .6); f.stroke([(b[0] - 12, b[1] - 5.4), (b[0] - 6, b[1] - 6.6), (b[0] + 4, b[1] - 6.6)], WOOD[3], .7)
    # --- the trunk: an ox standing on its hind legs
    f.form(P((-18, -20), (-28, -38), (-37, -57), (-37, -74), (-27, -87), (-8, -93), (14, -94), (32, -88), (42, -73), (41, -54), (31, -34), (21, -20), (2, -17)), SHIRT, 18, .02, .08)
    f.stroke(P((34, -60), (30, -44), (22, -28)), SHIRT[0], 1.); f.stroke(P((38, -64), (34, -46)), SHIRT[3], .7)
    ap = f.form(P((-20, -84), (-25, -70), (-31, -54), (-29, -36), (-25 + hm * .4, -18), (-27 + hm, -5, 1), (-14 + hm, -3), (2 + hm, -4.6), (17 + hm, -3.4, 1), (20 + hm * .4, -18), (25, -36), (26, -54), (17, -70), (14, -86), (-2, -80)), APRON, 14, .05, .05)
    for a, b, c in ((-19, -23, -20), (-10, -13, -12), (0, -3, -3), (9, 9, 6), (15, 18, 13)): f.stroke(P((a, -78), (b, -46), (c + hm * .8, -5)), SHIRT[3], .55, ap)
    f.stroke(P((-26, -30), (-8, -25.6), (10, -26), (23, -31)), WOOD[1], 1.7); f.stroke(P((-26, -31), (-8, -26.6), (10, -27), (23, -32)), WOOD[3], .6)                          # the belt, somewhere under all that
    f.stroke(P((-20 + hm * .6, -13), (-12 + hm * .7, -9.6), (-4 + hm * .7, -13)), APRON[1], .7); f.stroke(P((8 + hm * .5, -20), (10 + hm * .7, -8)), APRON[1], .8); f.stroke(P((-16 + hm * .3, -22), (-19 + hm * .7, -8)), APRON[1], .8)
    if p['stain'] > .05:                                            # gravy, mustard, and a thumb
        for x, y, r, c in ((-17, -36, 4.2, BOATER[1]), (14, -46, 3.4, WOOD[2]), (-8, -14, 3.8, WOOD[2]), (12, -15, 2.8, BOATER[1]), (-22, -56, 2.4, WOOD[2])): q = at((x + hm * max(0, 1 + y / 30), y)); r *= p['stain']; d = np.hypot((X - q[0]) / 1.2, Y - q[1]) + 2.2 * (noise(X * .5, Y * .5, int(r * 9)) - .5); f.flat((d < r) & ap, c); f.flat((np.hypot(X - q[0] - r * 1.7, Y - q[1] - r) < .9) & ap, c)
    if p['shine'] > .05: g = (X - CX - p['x']) * .8 + (Y - GROUND + 50) * .5; k = -58 + 120 * p['shine']; f.ink(ap & (np.abs(g - k) < 5), APRON, .97); f.ink(ap & (np.abs(g - k - 9) < 1.4), APRON, .97)
    # his stole: two yards of sausage
    b = p['sw'] * 14; links(P((13, -88), (15, -76), (14 + b * .5, -62), (12 + b, -48), (12 + b * 1.3, -37)), 5, MEAT, .02, 3.8); links(P((-22, -84), (-20, -72), (-18 + b * .5, -60), (-18 + b, -49)), 4, MEAT, .10, 3.8)
    beam()
    if not p['up']: steel()
    if not p['up']: arm((-29, -72), p['e2'], p['w2'], .08, -1)
    # --- head: small, and set straight on the shoulders
    hx_, hy_, r = p['head']; r += .010 * p['lean']; oh = at((-12 + hx_, -78 + hy_)); hd = about((-12, -78), r, (0, 0), 1.12); K = lambda *L: [(q[0] + 12 + oh[0], q[1] + 78 + oh[1]) + tuple(q[2:]) for q in (hd(q) for q in L)]; j = p['jaw']; tw = p['tash']
    f.form(K((-1, -84), (8, -82), (12, -74), (6, -68), (-4, -66), (-16, -65), (-24, -70), (-18, -78)), SKIN, 6, -.10)                                                        # chins
    f.form(K((1, -88), (6, -90), (8, -85), (5, -80), (1, -81)), SKIN, 2, .04); f.stroke(K((3, -87.6), (5.4, -86), (3.4, -83)), SKIN[1], .6)
    if j > .15: f.form(K((-22, -75), (-22, -70 + 5 * j), (-15, -67 + 7 * j), (-6, -69 + 5 * j), (-3, -76)), SKIN, 4, .02); f.flat(ring(K((-20, -76), (-20, -72 + 4 * j), (-14, -70 + 6 * j), (-8, -72 + 4 * j), (-6, -76))), SKIN[0]); f.teeth(K((-18, -75.4))[0], K((-8, -75.4))[0], 3, 2.4, APRON, .9)
    h = f.form(K((-14, -99), (-4, -99), (2, -93), (3, -84), (0, -76), (-6, -72), (-16, -71), (-24, -75), (-26, -83), (-24, -93)), SKIN, 8, .08, .08)
    for x, w, sl in ((-20.6, 2.6, .42), (-9.4, 3.2, -.42)):
        q = K((x, -88))[0]; f.flat((np.hypot((X - q[0]) / (w + 1.6), (Y - q[1]) / 3.7) < 1) & h, SKIN[1]); f.flat((np.hypot((X - q[0]) / (w + .7), (Y - q[1]) / 2.9) < 1) & h, SKIN[0]); f.eye(q[0], q[1] + .3, w, 2.4, FLAME, p['eyes'], sl * (1 + p['brow']) + r, SKIN[0], look=(-.8 + p['look'], .3), cut=h) if p['eyes'] > .1 else None
        g = 1 if x < -15 else -1; b = 1.6 * p['brow']; f.form(K((x - 4.6 * g, -93.4 - b * .3), (x, -94 + b * .4), (x + 4.6 * g, -91.4 + b), (x + 3.6 * g, -89.4 + b), (x - 1 * g, -91.4 + b * .3), (x - 4.6 * g, -91)), HAIR, 2, .12)
    f.form(K((-16, -87), (-21, -84), (-23.4, -79.6), (-20, -77), (-14.6, -77.4), (-12, -81), (-13, -86)), SKIN, 4, .2); f.stroke(K((-20.6, -83.6), (-18, -85)), SKIN[4], .7); q = K((-17, -77.6))[0]; f.flat((np.abs(X - q[0]) < 1.2) & (np.abs(Y - q[1]) < .7), SKIN[0])
    q = K((-3.4, -81))[0]; f.flat((np.hypot((X - q[0]) / 3.2, (Y - q[1]) / 2.4) < 1) & h & (BAYER < .62), SKIN[2])
    f.form(K((-16, -79), (-22, -78), (-28, -74), (-33 + tw * .4, -76 - tw), (-34 + tw, -83 - 2 * tw), (-30.6 + tw, -85 - 2 * tw, 1), (-31 + tw * .5, -79 - tw), (-28, -79), (-24, -82), (-16, -82)), HAIR, 3, .14)          # and a moustache with two hooks of its own
    f.form(K((-16, -79), (-10, -77), (-4, -73), (2 - tw * .4, -75 - tw), (4 - tw, -82 - 2 * tw), (.6 - tw, -84 - 2 * tw, 1), (.6 - tw * .5, -78 - tw), (-3, -78), (-8, -82), (-15, -82)), HAIR, 3, .06)
    for a, b, c in (((-18, -80), (-23, -78.6), (-28, -76.4)), ((-13, -80), (-8, -78.6), (-3, -75.6))): f.stroke(K(a, b, c), HAIR[3], .6)
    # the straw hat of a man with a shop; a pencil in the ear, to add you up
    T = about((-11, -97), p['hat'][2] - .09, p['hat'][:2]); N = lambda *L: K(*[T(q) for q in L]); f.stroke(K((8, -91), (1, -85), (-3, -83)), BOATER[2], 1.); q = K((-3.6, -82.8))[0]; f.flat(np.hypot(X - q[0], Y - q[1]) < .9, HAIR[0])
    f.form(N((-22.6, -98), (-22.6, -109.6, 1), (-11, -111), (.6, -109.6, 1), (.6, -98), (-11, -96)), BOATER, 3, .0); m = f.form(N((-22.4, -109.6), (-11, -111.6), (.4, -109.6), (-11, -107.8)), BOATER, 2, .24, line=BOATER[1]); f.form(N((-23, -97.6, 1), (-23, -103.4, 1), (-11, -102), (1, -103.4, 1), (1, -97.6, 1), (-11, -96)), MEAT, 2, .0); f.stroke(N((-22, -101), (-11, -99.4), (0, -101)), APRON[3], .8)
    f.form(N((-33, -98.4), (-23, -100), (-11, -98.6), (1, -100), (12, -98.4), (9, -95.6), (-11, -93.4), (-30, -95.6)), BOATER, 2, .10); f.stroke(N((-30, -96), (-11, -94.2), (9, -96)), BOATER[1], .6); [f.stroke(N((x, -107), (x, -104.6)), BOATER[1], .5) for x in (-19, -15, -11, -7, -3)]
    # --- the free hook, in front of everybody
    if p['line'] is None:
        q, s, a = S(-66, 19, 1.4); chain(a, q); hook(q, -s, 1.25); z = (q[0] + 1.5 + 3 * math.sin(s), q[1] + 3); f.stroke([(q[0], q[1] + 2), z], APRON[2], .45); f.slab([(z[0], z[1]), (z[0] - 1 + 9 * math.sin(s), z[1] + 11), (z[0] + 7 + 9 * math.sin(s), z[1] + 11.6), (z[0] + 7.6, z[1] + 1)], BOATER, .82, .2, .1); f.stroke([(z[0] + 2 + 3 * math.sin(s), z[1] + 4), (z[0] + 6 + 3 * math.sin(s), z[1] + 4.2)], WOOD[1], .5); f.stroke([(z[0] + 1.6 + 6 * math.sin(s), z[1] + 7), (z[0] + 5 + 6 * math.sin(s), z[1] + 7.2)], WOOD[1], .5)
    # --- the arm of the steel, then the arm of the cleaver
    if p['line'] is not None:
        L = [at(q) for q in p['line']]; C = curve(L, np.linspace(0, 1, 90)); d = np.concatenate([[0], np.cumsum(np.hypot(*np.diff(C, axis=0).T))]); n = max(2, int(d[-1] / 6)); G_ = [(float(np.interp(k / n * d[-1], d, C[:, 0])), float(np.interp(k / n * d[-1], d, C[:, 1]))) for k in range(n + 1)]
        for a_, b_ in zip(G_, G_[1:]): chain(a_, b_, 2)
        a_, b_ = G_[-2], G_[-1]; hook(b_, math.atan2(b_[1] - a_[1], b_[0] - a_[0]) - math.pi / 2, 1.25)
    fist(W2, p['a2'] + .2, .12)
    if not p['back']: near()
    f.p = p; return f
def twinkle(f, L, r=FLAME):
    for x, y, k in L: dx, dy = np.abs(X - CX - x), np.abs(Y - GROUND - y); f.glow(np.where((dx * dy < .9 * k) & (dx + dy < 6.5 * k), 1.1 - (dx + dy) / (7.5 * k), 0), r)
def idle(i):
    t, b, l, l2, l3 = sway(i); k = {2: .3, 3: .8, 4: 1., 5: .5, 6: 0., 7: .3, 8: .8, 9: 1., 10: .5, 11: .1}.get(i, 0.); q = {14: .5, 15: 1., 16: 1., 17: 1., 18: .9, 19: .4}.get(i, 0.)          # two strokes on the steel, and a look at the edge
    f = figure(t=t, sq=1 + .010 * b, lean=-1.7 * l, head=(-.6 * l2 + .8 * q, .5 * l2 + .6 * q, .03 * l2 - .10 * q), eyes={20: .4, 21: .1, 22: .45}.get(i, .8 - .15 * q), brow=.3 + .4 * (k > .7), look=-1. * q, yoke=(-.018 * l2, 0), sw=.10 * l2, sw2=.05 * l3, e=(43 + .4 * l, -52 - 2 * k - 2 * q), w=(6 - 9 * k - 1. * q, -43 - 8 * k - 4 * q), a=-2.84 + .06 * k + .10 * q, e2=(-46 - .4 * l, -50 + .6 * k), w2=(-41 + 1.4 * k, -35 + 2.4 * k), a2=-1.98 - .05 * k, tash=.6 * l3 + .5 * q, hem=.7 * l3)
    if i in (4, 9): x, y = f.p['w'][0] - 41, f.p['w'][1] - 13; sparks(f, [(CX + x - 3 * j - (j * 7 % 4), GROUND + y - 5 + 4 * (j % 3) - 2 * j, 1.2 if j % 2 else .8) for j in range(6)], FLAME)
    return f
AT = steps(BASE, None, dict(x=2, lean=5, sq=.96, head=(1, 1, .03), e=(49, -64), w=(30, -60), a=-2.2, w2=(-44, -36), a2=-2.1, sw=-.10, sw2=-.06, brow=.7, tash=.6, yoke=(.02, 0)), dict(x=5, lean=10, sq=.95, head=(1, 1, .05), e=(53, -88), w=(50, -111), a=-1.0, e2=(-47, -54), w2=(-47, -38), sw=-.24, sw2=-.1, brow=1., jaw=.3, eyes=.95, tash=1.2, hem=-2, yoke=(.05, 0)), dict(x=7, lean=16, sq=.92, wide=1.03, head=(2, 2, .04), e=(48, -100), w=(30, -122), a=-.40, e2=(-48, -58), w2=(-52, -42), a2=-1.8, f1=(-17, -7), sw=-.40, sw2=-.14, jaw=.6, eyes=1.05, hat=(0, -1, .05), tash=2, hem=-3),
    dict(back=1, x=-20, y=4, lean=-12, sq=1.06, wide=.98, head=(-2, 0, -.02), e=(12, -104), w=(-14, -120), a=-2.1, e2=(-52, -66), w2=(-64, -64), a2=-1.6, f1=(-34, -8), f2=(9, 0), sw=.42, sw2=.12, jaw=1., brow=1.2, hat=(3, -5, .12), tash=-2, hem=6, yoke=(-.05, 0), flame=.7), dict(back=0, x=-38, y=0, lean=-21, sq=.85, wide=1.07, head=(-3, 2, -.04), e=(4, -58), w=(-34, -33), a=-3.72, e2=(-54, -72), w2=(-60, -92), a2=-1.1, f1=(-34, 0), f2=(16, 0), sw=.62, sw2=.26, jaw=.8, hat=(1, -2, .05), tash=1.4, hem=4, yoke=(-.07, 0), flame=.55), dict(sq=.88, lean=-19, w=(-33, -36), a=-3.66, sw=.22, sw2=-.1, jaw=.4, hat=(0, 0, 0), tash=-.5, hem=0, yoke=(-.03, 1), flame=.8),
    dict(x=-26, lean=-9, sq=.95, wide=1.02, head=(-1, 1, -.02), e=(26, -56), w=(-12, -44), a=-3.25, e2=(-49, -58), w2=(-52, -52), a2=-1.6, f1=(-28, -3), f2=(10, 0), sw=-.28, sw2=-.12, jaw=.1, brow=.7, eyes=.85, hem=-2, yoke=(.02, 0), flame=1.), dict(x=-13, lean=-2, sq=.98, wide=1., head=(0, 0, 0), e=(39, -54), w=(1, -44), a=-2.95, e2=(-47, -52), w2=(-44, -40), a2=-1.85, f1=(-18, 0), f2=(10, -4), sw=.14, sw2=.08, jaw=0., brow=.4, hem=1, yoke=(0, 0)), dict(x=-3, lean=.5, sq=.99, e=(42, -52), w=(5, -43), a=-2.86, w2=(-41, -36), a2=-1.96, f1=(-14, 0), f2=(13, 0), sw=-.06, sw2=0., tash=0., hem=0))
def behind(f, *a, **k):                                             # the trail of a blow, never over whoever gives it
    l, m = f.light.copy(), f.lit.copy(); sweep(f, *a, **k); s = f.solid; f.light[s] = l[s]; f.lit[s] = m[s]
def attack(i):
    f = idle(0) if i == 0 else figure(**{**AT[i], 't': i / 10})
    if i == 4: behind(f, CX - 14, GROUND - 78, 78, 5.8, 4.0, 18, 1.)
    if i == 5: behind(f, CX - 44, GROUND - 60, 84, 4.6, 2.75, 18, .95); f.glow(blast(CX - 118, GROUND - 13, 19, 1.05, 4, .8) * (~f.solid), FLAME); dust(f, CX - 100, GROUND - 1, 9, 30, 1.2, 2)
    if i == 6: dust(f, CX - 100, GROUND - 2, 9, 38, .8, 2); f.glow(blast(CX - 118, GROUND - 15, 17, .4, 7, .8) * (~f.solid), FLAME)
    return f
HIP = dict(e=(53., -60.), w=(27., -36.), e2=(-54., -60.), w2=(-36., -36.))
CT = steps(BASE, None, dict(steel=0, lean=2, head=(1, 0, .06), look=1., e=(53, -82), w=(38, -101), a=-1.5, e2=(-47, -53), w2=(-36, -40), brow=0., sw=-.05), dict(held=0, lean=-1, sq=.98, e=(47, -56), w=(15, -46), a=-2.8, e2=(-48, -54), w2=(-27, -45), a2=-.4, yoke=(.03, -1.5), sw=.12, look=0., head=(0, 1, 0)), dict(sq=.95, lean=-3, head=(-1, 3, -.10), eyes=.5, e=(45, -46), w=(9, -25), e2=(-46, -44), w2=(-24, -24), hem=3, sw=-.06, yoke=(0, 0), stain=.8), dict(sq=.98, lean=1, e=(48, -56), w=(15, -47), e2=(-49, -55), w2=(-28, -47), hem=-2, sw=.08, stain=.5, tash=.8), dict(sq=.95, lean=-2, e=(45, -46), w=(7, -24), e2=(-46, -44), w2=(-22, -23), hem=3, stain=.2, sw=-.05, shine=.12),
    dict(HIP, sq=1.05, lean=4, head=(1, -2, .10), eyes=.95, brow=-.6, stain=0., shine=.36, jaw=.45, tash=2.4, hem=0, sw=-.10, hat=(0, -2, .06)), dict(shine=.62, sq=1.055, tash=2., sw=.06, hat=(0, 0, 0)), dict(shine=.90, sq=1.05, tash=2.6, sw=.03), dict(shine=0., sq=1.01, lean=2, head=(1, 0, .06), look=1., jaw=.1, tash=1., e=(53, -82), w=(38, -101), a=-1.5, e2=(-48, -54), w2=(-38, -40), brow=0.), dict(held=1, steel=1, lean=0, sq=.99, head=(0, 0, .02), look=0., e=(48, -60), w=(20, -54), a=-2.5, e2=(-46, -51), w2=(-40, -37), a2=-1.9, stain=.55, brow=.3, jaw=0., tash=.4, sw=-.04), None)
def cast(i):
    if i in (0, 11): return idle(0)
    f = figure(**{**CT[i], 't': i / 12})
    if i in (6, 7, 8):                                             # you could eat off it
        k = i - 6; twinkle(f, [((-16, 12, 6)[k], (-66, -44, -16)[k], 1.5), ((10, -18, -14)[k], (-22, -18, -60)[k], .9)]); d = np.hypot((X - CX) / 1.12, Y - GROUND + 54); an = np.arctan2(Y - GROUND + 54, X - CX); f.glow(np.where((np.abs(((an * 18 / tau) % 1) - .5) < .17 * (1 - (d - 74 - 7 * k) / (13 + 4 * k))) & (d > 74 + 7 * k) & (Y < GROUND - 14), .95 - .22 * k, 0) * (~f.solid), FLAME)
    if i in (3, 5): sparks(f, [(CX - 8 + 26 * math.sin(j * 2.2 + i), GROUND - 14 - 9 * (j % 3), .8) for j in range(5)], FLAME)
    return f
UPR = dict(e=(53., -90.), w=(47., -114.), a=-.85)
HV = steps(BASE, None, dict(steel=0, lean=2, sq=.98, head=(0, 1, -.04), look=-1., e2=(-50, -66), w2=(-62, -62), a2=-2.4, line=((-63, -68), (-66, -54), (-66, -42)), brow=.6, sw=-.05), dict(lean=5, sq=.97, head=(0, 1, 0), look=0., e2=(-54, -84), w2=(-55, -108), a2=-1.7, line=((-55, -112), (-36, -134), (-8, -138)), brow=.9, jaw=.3, sw=.14, tash=1, e=(46, -56), w=(20, -46), a=-2.6), dict(x=4, lean=15, sq=.94, wide=1.02, head=(2, 2, .04), e2=(-48, -92), w2=(-38, -114), a2=-1.2, line=((-37, -118), (-10, -136), (20, -130)), f1=(-16, -6), jaw=.6, eyes=1., brow=1.1, sw=-.30, sw2=-.1, hem=-3, yoke=(.04, 0)),
    dict(x=-16, y=2, lean=-14, sq=1.03, wide=1., head=(-2, 0, -.02), e2=(-54, -80), w2=(-76, -76), a2=3.2, line=((-81, -76), (-106, -80), (-128, -66)), f1=(-30, -4), f2=(12, 0), jaw=1., sw=.40, sw2=.14, hat=(2, -3, .08), tash=-1.6, hem=4, yoke=(-.05, 0), flame=.7), dict(y=0, lean=-15, sq=.98, w2=(-78, -68), a2=2.9, line=((-83, -67), (-108, -58), (-138, -40)), f1=(-30, 0), sw=.18, hat=(0, 0, 0), jaw=.7, tash=0), dict(UPR, x=-4, lean=13, sq=.95, head=(1, 1, .04), e2=(-51, -62), w2=(-40, -64), a2=2.9, line=((-45, -63), (-88, -50), (-126, -38)), f1=(-22, 0), f2=(16, 0), sw=-.34, sw2=-.12, jaw=.4, tash=1.6, hem=-4, yoke=(.05, 0), flame=1.), dict(x=2, lean=21, sq=.90, wide=1.04, head=(3, 2, .04), e=(47, -101), w=(27, -122), a=-.32, e2=(-46, -58), w2=(-24, -60), a2=2.8, line=((-29, -59), (-66, -44), (-98, -32)), f1=(-20, -8), jaw=.8, eyes=1.15, brow=1.3, sw=-.46, tash=2.2),
    dict(back=1, x=-34, y=15, lean=-14, sq=1.09, wide=.96, head=(-2, -1, -.02), e=(12, -106), w=(-15, -122), a=-2.15, e2=(-52, -68), w2=(-62, -78), a2=2.6, line=((-64, -74), (-60, -50), (-70, -28)), f1=(-36, -18), f2=(14, -12), jaw=1.2, sw=.55, sw2=.18, hat=(4, -8, .16), tash=-3, hem=8, yoke=(-.06, 3), flame=.5), dict(back=0, x=-54, y=0, lean=-24, sq=.80, wide=1.11, head=(-3, 3, -.04), e=(2, -58), w=(-36, -31), a=-3.75, e2=(-56, -74), w2=(-64, -94), a2=-1.4, line=((-64, -98), (-84, -112), (-104, -100)), f1=(-40, 0), f2=(22, 0), jaw=1., sw=.75, sw2=.34, hat=(2, -4, .08), tash=2, hem=4, yoke=(-.09, -2), flame=.4), dict(sq=.85, lean=-22, w=(-35, -35), a=-3.68, sw=.25, sw2=-.16, line=((-64, -98), (-76, -92), (-82, -74)), hat=(0, 0, 0), jaw=.5, tash=-.6, yoke=(-.03, 2), flame=.8),
    dict(x=-36, lean=-10, sq=.95, wide=1.03, head=(-1, 1, -.02), e=(26, -56), w=(-12, -44), a=-3.25, e2=(-52, -72), w2=(-62, -74), a2=-2., line=((-63, -78), (-66, -62), (-64, -46)), f1=(-30, -3), f2=(14, 0), sw=-.30, sw2=-.12, jaw=.1, brow=.6, eyes=.85, hem=-2, yoke=(.02, 0), flame=1.), dict(x=-18, lean=-2, sq=.98, wide=1., head=(0, 0, 0), e=(39, -54), w=(1, -44), a=-2.95, e2=(-48, -58), w2=(-50, -46), a2=-2., line=None, f1=(-18, 0), f2=(10, -4), sw=.20, sw2=.1, jaw=0., brow=.4, hem=1, tash=0), dict(x=-4, lean=1, sq=.99, steel=1, e=(42, -52), w=(5, -43), a=-2.86, e2=(-46, -50), w2=(-42, -36), a2=-1.96, f1=(-14, 0), f2=(13, 0), sw=-.09, sw2=0., hem=0, yoke=(0, 0)))
def heavy(i):
    f = idle(0) if i == 0 else figure(**{**HV[i], 't': i / 14})
    if i == 2: behind(f, CX - 52, GROUND - 116, 50, 3.6, 5.9, 5, .8, sq=.5)
    if i == 4: f.glow(tube([(CX - 98, GROUND - 98), (CX - 122, GROUND - 95), (CX - 148, GROUND - 80)], (.3, 1.3, 1.8), 30)[0] * .9 * (~f.solid), STEELARC)
    if i == 5: q = f.p['line'][-1]; sparks(f, [(CX - 178 + 17 * math.cos(k * .8), GROUND - 30 + 15 * math.sin(k * .8), 1.2 if k % 2 else .8) for k in range(8)], FLAME); f.glow(blast(CX - 178, GROUND - 30, 11, 1., 3) * (~f.solid), FLAME)
    if i == 8: behind(f, CX - 32, GROUND - 92, 86, 5.8, 3.9, 21, 1.)
    if i == 9:
        behind(f, CX - 64, GROUND - 62, 96, 4.8, 2.7, 23, 1.); f.glow(blast(CX - 142, GROUND - 17, 30, 1.15, 5, .85) * (~f.solid), FLAME); dust(f, CX - 126, GROUND - 1, 13, 48, 1.6, 2)
        f.glow(np.where((np.abs(Y - GROUND + 1.2 + 2.6 * noise(X * .22, X * 0, 4)) < .9) & (X > CX - 200) & (X < CX - 70), .85, 0) * (~f.solid), FLAME)
    if i == 10: dust(f, CX - 126, GROUND - 2, 13, 56, 1.15, 2); f.glow(blast(CX - 142, GROUND - 22, 27, .45, 9, .85) * (~f.solid), FLAME)
    if i == 11: dust(f, CX - 126, GROUND - 6, 11, 60, .6, 2)
    return f
HT = steps(BASE, dict(x=6, lean=12, sq=.97, head=(4, -1, .16), eyes=.2, brow=-1., jaw=1., e=(53, -64), w=(48, -86), a=-1.25, e2=(-51, -62), w2=(-60, -50), a2=-2.3, hat=(3, -8, .30), tash=-2.6, sw=-.55, sw2=-.2, hem=-5, f1=(-14, -6), yoke=(.05, 2), flame=.5), dict(x=11, lean=17, sq=.95, head=(6, 0, .24), w=(52, -92), a=-.95, w2=(-62, -58), hat=(7, -13, .55), sw=-.72, tash=-3.2, f1=(-12, -10), yoke=(.07, 1), flame=.35), dict(x=10, lean=7, sq=.96, head=(2, 1, .06), eyes=.5, jaw=.5, e=(49, -58), w=(24, -48), a=-2.9, e2=(-49, -56), w2=(-52, -44), hat=(3, -5, .25), sw=.20, sw2=.14, tash=1.6, hem=3, f1=(-6, 0), f2=(17, 0), yoke=(0, 0), flame=.8), dict(x=6, lean=1, sq=.97, head=(0, 1, 0), eyes=.75, brow=.8, jaw=.2, e=(44, -53), w=(9, -46), a=-2.75, e2=(-47, -52), w2=(-44, -38), a2=-2., hat=(0, 0, .04), sw=.26, sw2=0., tash=.6, hem=1, f1=(-9, 0), flame=1.), dict(x=3, lean=0, sq=.99, brow=1., jaw=0., w=(6, -43), a=-2.84, w2=(-41, -35), a2=-1.98, hat=(0, 0, 0), sw=-.14, tash=-.4, hem=0, f1=(-11, 0), f2=(15, 0)), dict(x=1, sq=1., brow=.6, sw=.08, tash=0., f1=(-13, 0), f2=(14, 0)), None)
def hurt(i): return idle(0) if i == 6 else figure(**{**HT[i], 't': i / 7})
DT = steps(BASE, dict(HT[0]), dict(HT[1]), dict(x=10, lean=9, sq=.99, head=(2, -1, .10), eyes=1.05, brow=-1., jaw=.9, e=(48, -60), w=(26, -52), a=-3.4, e2=(-51, -60), w2=(-58, -44), a2=-2.6, hat=(2, -4, .2), sw=.25, tash=-1, f1=(-6, 0), f2=(18, 0), flame=.8), dict(x=8, lean=-3, sq=.95, head=(-1, 1, -.06), eyes=.85, jaw=.6, steel=0, e=(47, -50), w=(30, -30), a=-4.3, e2=(-48, -50), w2=(-46, -30), hat=(0, 0, 0), sw=-.3, yoke=(.06, 0)), dict(x=6, lean=3, sq=.88, wide=1.02, head=(0, 2, .08), eyes=.7, sw=.32, yoke=(-.10, 0), e=(46, -48), w=(34, -22), a=-4.5, w2=(-46, -24), tash=0), dict(x=5, lean=6, sq=.74, wide=1.07, head=(0, 3, .14), eyes=.5, jaw=.8, sw=-.35, yoke=(.12, 0), hat=(3, -14, .35), f1=(-16, 0), f2=(24, 0), w=(38, -18), w2=(-48, -16), flame=.5), dict(sq=.56, wide=1.14, lean=4, head=(-2, 4, .04), hat=(5, -26, .8), sw=.2, yoke=(.05, -4), f1=(-24, 0), f2=(30, 0), tash=-2.4, flame=.25), dict(sq=.42, wide=1.21, lean=2, head=(-3, 5, -.06), eyes=.25, jaw=.3, hat=(3, -22, 1.1), sw=-.1, yoke=(-.03, -7), tash=1.4, e=(44, -44), w=(40, -14), w2=(-50, -12), flame=.1), dict(sq=.38, wide=1.23, eyes=0., hat=(1, -2, .3), sw=.05, yoke=(-.02, -8), tash=-.8, jaw=0.), dict(hat=(-1, 6, -.04), tash=0., sw=0.), dict(hat=(-1, 6.4, -.02)))
def death(i):
    f = figure(**{**DT[min(i, len(DT) - 1)], 't': i / 17})
    if i in (8, 9, 10): dust(f, CX + 4, GROUND - 1, 12, 52, 1.5 - .4 * (i - 8), 4)
    if 8 <= i <= 12: q = i - 8; f.smoke([(CX + x + 3 * math.sin(k + q), GROUND - h - 7 * k - 3 * q, (3.6 - .6 * k) * (1 - .17 * q), .9) for x, h in ((-60, 46), (60, 48)) for k in range(3)], seed=2)          # three candles less
    f.gone = {11: .10, 12: .27, 13: .47, 14: .68, 15: .90, 16: 9}.get(i, 0); return f
CLIPS = dict(idle=(idle, 24), attack=(attack, 10), cast=(cast, 12), heavy=(heavy, 14), hurt=(hurt, 7), death=(death, 17)); STRIKES = dict(attack=[5], heavy=[9]); VOICE, HEAVY_VOICE, LIGHT, BITS = 'foreman', 'executioner_behead', FLAME, MEAT
