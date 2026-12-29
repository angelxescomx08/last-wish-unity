"""Maquinista Maldito: the train was scrapped, he was not told. From the waist down he is what was left of it, and the beard is the cowcatcher."""
import kit; CANVAS = (480, 264, 296, 240); kit.canvas(*CANVAS)
from kit import *
NAVY = ramp('0a0c20', '141d42', '263a70', '4a68a8', '92b4dc'); RED = ramp('340a16', '861824', 'c82e2c', 'ec6a46', 'ffc49a'); BRASS = ramp('40200f', '94601e', 'dca238', 'ffde7c', 'fffbd8'); GHOST = ramp('252a44', '5c7088', '9fbcbc', 'd8ecdc', 'ffffff'); IRON = ramp('0c0d16', '292c3a', '535a6c', '8f9aa8', 'd2dcde')
LAMP = ramp('14506e', '34a8cc', '96ecf0', 'e8ffff', 'ffffff'); STEAM = ramp('56648a', '98abc4', 'd4e0ea', 'ffffff'); HEAT = ramp('7a1c12', 'e0481a', 'ff9a2c', 'ffe070', 'fffbe0')
PALETTE = NAVY + RED + BRASS + GHOST + IRON
#  x, y, rot: the whole machine, and how much it rears up; lean, sq: from the waist upwards; roll: how far the wheels have turned; lv: the lever; hold: 1 the near hand is on it, else e1, w1; e2, w2, ws: the arm of the watch and how it swings; wind: how the coat flies; sc: the scarf
#  big, lead, trail: where each wheel has gone when it is no longer his, (x, y, how flat it lies); up: what is left of him comes down; cap: the chimney jumps; lamp: the eye; hot: the rim of the wheel, red with braking; vent: steam from the cylinder
BASE = dict(x=0., y=0., rot=0., lean=-9., sq=1., roll=0., lv=0., hold=1, e1=(33., -62.), w1=(6., -64.), g1=1, e2=(-46., -76.), w2=(-69., -101.), ws=0., head=(0., 0., 0.), jaw=0., lamp=.9, far=.8, brow=0., wind=.35, flap=0., sc=0., big=None, lead=None, trail=None, up=(0., 0., 0.), cap=(0., 0., 0.), hot=0., vent=0., stk=1., t=0., watch=1, spring=0., rail=1., press=0.)
HUB = (8., -30.)
def figure(**kw):
    p = dict(BASE); p.update(kw); f = Fig(); r0 = p['rot']; c0, s0 = math.cos(r0), math.sin(r0); T = p['t']
    V = lambda q: (CX + p['x'] + HUB[0] + (q[0] - HUB[0]) * c0 - (q[1] - HUB[1]) * s0, min(GROUND + .5, GROUND - p['y'] + HUB[1] + (q[0] - HUB[0]) * s0 + (q[1] - HUB[1]) * c0)) + tuple(q[2:]); VV = lambda *L: [V(q) for q in L]
    ux, uy, ur = p['up']; cu, su = math.cos(ur), math.sin(ur)
    def U(q):                                                        # from the waist upwards he is a man, more or less
        h = max(0., (-44 - q[1]) / 50); x, y = q[0] + p['lean'] * h ** 1.25, -44 + (q[1] + 44) * (p['sq'] * .87 if q[1] < -44 else 1.) + .12 * abs(p['lean']) * h * h; dx, dy = x - 8, y + 44
        return V((8 + dx * cu - dy * su + ux, -44 + dx * su + dy * cu + uy) + tuple(q[2:]))
    P = lambda *L: [U(q) for q in L]; wn, fl = p['wind'], p['flap']
    # --- the track, which is no longer there either
    if p['rail'] > .05:
        hot = np.where((np.abs(Y - GROUND + .2) < .9) & (np.abs(X - CX - p['x']) < 76), (.62 - .5 * (np.abs(X - CX - p['x']) / 76) ** 2) * p['rail'], 0); u = (X - CX + 400) % 15
        f.glow(np.where((np.abs(Y - GROUND - 2.2) < 1.2) & (u < 7) & (np.abs(X - CX - p['x']) < 70), .34 * p['rail'], hot), LAMP)
    # --- tails of the coat: they are made of the same thing as the smoke
    A = [(12, -54), (28, -58), (44 + 10 * wn, -50 - 14 * wn + 3 * fl), (62 + 22 * wn, -34 - 26 * wn + 6 * fl, 1), (54 + 16 * wn, -30 - 20 * wn + 4 * fl), (64 + 20 * wn, -20 - 24 * wn + 5 * fl, 1), (50 + 14 * wn, -20 - 18 * wn + 2 * fl), (54 + 18 * wn, -9 - 22 * wn + 4 * fl, 1), (38 + 8 * wn, -20 - 10 * wn), (20, -34)]
    m = f.form(P(*A), NAVY, 8, -.06, .12); [f.stroke(P((20, -50 + k * 5), (40 + 9 * wn, -42 + 8 * k - 14 * wn + 3 * fl), (56 + 18 * wn, -32 + 11 * k - 23 * wn + 5 * fl)), NAVY[0], .9, m) for k in (0, 1)]; f.stroke(P(*[(a[0] - 1.4, a[1] + (1.6 if i < 4 else -1.6)) for i, a in enumerate(A[1:8])]), RED[2], .7, m)
    # --- wheels
    def wheel(q, R, n, roll, w, fy=1., lo=0., weight=False):
        c, s = q; Q = np.hypot(X - c, (Y - s) / max(.16, fy)); an = np.arctan2((Y - s) / max(.16, fy), X - c); sh = np.clip(.52 + .34 * (np.cos(an) * LX + np.sin(an) * LY) * 1.2, 0, 1) + lo; low = Y < GROUND + .6; dx, dy = X - c, (Y - s) / max(.16, fy)
        if fy < .9: f.part((np.hypot(X - c, (Y - s - 4) / max(.16, fy)) < R) & low, IRON, .22)
        sp = np.zeros((H, W), bool)
        for k in range(n): a = roll + k * tau / n; u, v = dx * math.cos(a) + dy * math.sin(a), -dx * math.sin(a) + dy * math.cos(a); sp |= (u > 0) & (np.abs(v) < R * .052 + .45 + .9 * np.clip(1 - u / R / .5, 0, 1)) & (Q < R - w)
        f.part(sp & low, RED, sh + .06)
        if weight: a = (an - roll - math.pi / n + math.pi) % tau - math.pi; f.part((np.abs(a) < .62) & (Q < R - w + .5) & (Q > R * .56) & low, RED, sh - .16)
        f.part((Q < R) & (Q > R - w) & low, IRON, sh + .16); f.ink((Q < R - .2) & (Q > R - 1.7) & low, IRON, sh + .36); f.ink((Q < R - w + 1.3) & (Q > R - w) & low, RED, sh)
        f.part((Q < R * .24) & low, BRASS, sh + .1); f.flat((Q < R * .08 + .4) & low, IRON[0])
    # --- the chassis: a beam, a cylinder, and the promise of a boiler
    hb = V(HUB)[:2]; bg = p['big']; ld, tr = p['lead'], p['trail']; wheel(V((45, -11))[:2] if not tr else (CX + tr[0], GROUND + tr[1]), 11, 6, p['roll'] * 2.4 + .4, 3, tr[2] if tr else 1., -.06)
    f.form(VV((-46, -37, 1), (-46, -27, 1), (52, -25, 1), (52, -34, 1), (30, -38), (-20, -39)), IRON, 4, .02, .12); [f.flat(np.hypot(X - q[0], Y - q[1]) < 1., BRASS[2]) for q in VV(*[(x, -31) for x in (-36, -26, 34, 47)])]; f.stroke(VV((-44, -28.4), (50, -26.4)), IRON[0], .6); f.form(VV((48, -36), (56, -37), (57, -24), (49, -24)), RED, 2, .02)
    # --- the coat: a uniform with two rows of buttons, and he does them all up
    ct = f.form(P((-8, -40), (-15, -54), (-25, -68), (-27, -82), (-15, -93), (4, -95), (20, -90), (29, -76), (26, -58), (30, -41), (22, -35), (2, -34)), NAVY, 14, .05, .06)
    f.form(P((-15, -91), (-5, -94), (4, -86), (-1, -66), (-7, -50), (-13, -52), (-22, -68), (-24, -82)), NAVY, 5, .15); f.stroke(P((4, -86), (-1, -66), (-7, -46)), RED[2], .9); f.stroke(P((-12, -40), (4, -37), (28, -39)), RED[2], 1.)
    for k in range(4): [f.orb(*U((x - 1.8 * k * (x < -5), -80 + 10.4 * k)), 2., 2., BRASS, .16) for x in (-1.4 - 1.6 * k, -13 + .8 * k)]
    f.stroke(P((-13, -52), (4, -48), (26, -51)), IRON[0], 2.); f.stroke(P((-13, -53), (4, -49), (26, -52)), IRON[2], .7); q = U((2, -48.6)); f.form([(q[0] - 4, q[1] - 3.4), (q[0] + 4, q[1] - 3.4), (q[0] + 4, q[1] + 3.6), (q[0] - 4, q[1] + 3.6)], BRASS, 2, .1); f.flat((np.abs(X - q[0]) < 1.6) & (np.abs(Y - q[1]) < 1.2), BRASS[0])
    f.stroke(P((14, -86), (17, -70), (13, -54)), NAVY[1], 1.); f.stroke(P((22, -78), (22, -64), (20, -54)), NAVY[1], .8)
    # --- the driving wheel, its rod and the cylinder that pushes it
    ry = p['roll']; bw = (CX + bg[0], GROUND + bg[1]) if bg else hb; wheel(bw, 28.5, 10, ry, 5.6, bg[2] if bg else 1., .04, True)
    if p['hot'] > .05: a = np.arctan2(Y - bw[1], X - bw[0]); Q = np.hypot(X - bw[0], Y - bw[1]); f.glow(np.where((Q < 29) & (Q > 23.6), (.34 + .75 * np.clip(np.sin(a), 0, 1)) * p['hot'], 0) * f.solid, HEAT)
    if not bg or bg[3:]:
        pin = (hb[0] + 14.5 * math.cos(ry + math.pi / 10), hb[1] + 14.5 * math.sin(ry + math.pi / 10)); k = math.cos(ry + math.pi / 10); cy = V((-34, -27))[:2]; cr = V((-17 + 5.5 * k, -28))[:2]; f.limb([V((-27, -27.4))[:2], cr], (1.6, 1.6), IRON, .2, n=12); f.limb([cr, pin], (2.8, 3.1), IRON, .16, n=22); f.stroke([cr, pin], IRON[0], .5); [f.orb(q[0], q[1], 3.7, 3.7, BRASS, .1) for q in (cr, pin)]; f.flat(np.hypot(X - pin[0], Y - pin[1]) < 1.2, IRON[0])
        f.form(VV((-48, -36), (-28, -36), (-26, -28), (-28, -19), (-48, -19), (-50, -28)), IRON, 7, .08); [f.stroke(VV((x, -36), (x - 1.4, -27), (x, -19)), BRASS[2], 1.) for x in (-45, -30)]
    wheel(V((-39, -12))[:2] if not ld else (CX + ld[0], GROUND + ld[1]), 12, 6, ry * 2.3, 3.2, ld[2] if ld else 1., .05)
    # --- arms
    def sleeve(L, wd, lo): f.limb(L, wd, NAVY, lo, n=48); a, b = L[-2], L[-1]; u = math.atan2(b[1] - a[1], b[0] - a[0]); n = (-math.sin(u), math.cos(u)); q = (b[0] - 2 * math.cos(u), b[1] - 2 * math.sin(u)); f.form([(q[0] - 4 * math.cos(u) + n[0] * z * 6.6, q[1] - 4 * math.sin(u) + n[1] * z * 6.6) for z in (-1, 1)] + [(q[0] + 2 * math.cos(u) + n[0] * z * 7.4, q[1] + 2 * math.sin(u) + n[1] * z * 7.4) for z in (1, -1)], RED, 2, lo + .06); f.stroke([(q[0] - math.cos(u) + n[0] * 6, q[1] - math.sin(u) + n[1] * 6), (q[0] - math.cos(u) - n[0] * 6, q[1] - math.sin(u) - n[1] * 6)], BRASS[3], .7); f.stroke([(L[0][0] - 1, L[0][1] - 3), (L[1][0] - 2, L[1][1] - 4), (L[2][0], L[2][1] - 3)], NAVY[3], .7)
    def glove(q, d, lo, kind=1):                                     # bones in white gloves
        c, s = math.cos(d), math.sin(d); B = lambda *L: [(q[0] + u * c - v * s, min(GROUND, q[1] + u * s + v * c)) for u, v in L]; f.form(B((-3, -4), (3, -6), (8, -5), (9, 0), (8, 5), (3, 5.6), (-3, 4)), GHOST, 4, lo)
        if kind == 1: [f.stroke(B((8.6, -3.6 + 2.8 * k), (3, -3.4 + 2.6 * k)), GHOST[1], .55) for k in range(4)]
        else: [f.limb(B((6, -4 + 2.8 * k), (12, -6 + 4 * k), (17 - abs(k - 1.4), -8 + 5.2 * k)), (1.9, 1.6, 1.1), GHOST, lo + .06, n=16) for k in range(4)]
    a, b, c = U((-8, -84)), U(p['e2']), U(p['w2']); sleeve([a, ((a[0] + b[0]) / 2, (a[1] + b[1]) / 2 + 2), b, ((b[0] + c[0]) / 2 + 1, (b[1] + c[1]) / 2 + 1), c], (8.6, 8, 6.4, 6, 5.2), -.12)
    if p['watch']:                                                   # it has never been wrong; that is the curse
        g = (c[0] - 7, c[1] + 1); z = p['ws']; L = 21; w = (g[0] + L * math.sin(z), min(GROUND - 8, g[1] + L * math.cos(z))); f.limb([g, ((g[0] + w[0]) / 2 + 2 * z, (g[1] + w[1]) / 2), w], (1.1, 1.1), BRASS, .2, n=20)
        f.orb(w[0], w[1] - 8, 2.4, 2.2, BRASS, .1); f.orb(w[0], w[1], 8.6, 8.6, BRASS, .06); d = np.hypot(X - w[0], Y - w[1]); f.flat(d < 6.4, GHOST[3]); [f.flat(np.hypot(X - w[0] - 5 * math.cos(k * tau / 4), Y - w[1] - 5 * math.sin(k * tau / 4)) < .8, GHOST[1]) for k in range(4)]
        if p['spring'] < .1: [f.stroke([w, (w[0] + l * math.cos(a_), w[1] + l * math.sin(a_))], IRON[0], .6) for a_, l in ((-math.pi / 2, 3.4), (-math.pi / 2 + tau * T, 5))]; f.flat(d < .9, RED[2])
        else: C = [(w[0] + (1 + .9 * k) * math.cos(k * 1.5) - 1.8 * k * p['spring'], w[1] - 2.2 * k * p['spring'] + (1 + .9 * k) * math.sin(k * 1.5)) for k in range(11)]; f.stroke(C, IRON[4], .8, np.ones((H, W), bool), 90)
    glove(c, math.atan2(c[1] - b[1], c[0] - b[0]), -.02)
    # --- lever and near arm
    la = -1.36 + p['lv']; o = V((-10, -32))[:2]; tip = (o[0] + 40 * math.cos(la + r0), o[1] + 40 * math.sin(la + r0)); hd1 = (o[0] + 33 * math.cos(la + r0), o[1] + 33 * math.sin(la + r0))
    if not (bg and not bg[3:]): f.limb([o, tip], (1.9, 1.6), IRON, .2, n=20); f.orb(tip[0], tip[1], 3.6, 3.6, RED, .14); f.orb(o[0], o[1], 4.4, 4.4, BRASS, .0); f.flat(np.hypot(X - o[0], Y - o[1]) < 1.3, IRON[0]); f.stroke([(hd1[0] + 3.6, hd1[1] - 4), (hd1[0] * .6 + o[0] * .4 + 3.4, hd1[1] * .6 + o[1] * .4)], BRASS[2], .7)
    def near():
        a, b = U((17, -84)), U(p['e1']); c = hd1 if p['hold'] else U(p['w1']); sleeve([a, ((a[0] + b[0]) / 2 + 1.6, (a[1] + b[1]) / 2), b, ((b[0] + c[0]) / 2, (b[1] + c[1]) / 2 + 1.6), c], (10, 9.4, 7.6, 7, 5.6), .06); glove(c, math.atan2(c[1] - b[1], c[0] - b[0]), .1, p['g1'])
        f.form([(a[0] - 9, a[1] - 5), (a[0] - 2, a[1] - 9.4), (a[0] + 7, a[1] - 7), (a[0] + 10, a[1] + 1), (a[0] + 2, a[1] + 1.4), (a[0] - 7, a[1] + 1)], BRASS, 3, .06); [f.limb([(a[0] - 7 + 4 * k, a[1] + .6), (a[0] - 7.4 + 4.3 * k - 2 * fl * .3, a[1] + 6.6)], (1.2, .8), BRASS, .05 + .1 * (k % 2), n=8) for k in range(5)]
    # --- head, with everything that hangs from it and comes out of it
    hx_, hy_, r = p['head']; r += .006 * p['lean'] + r0 * .55 + ur; oh = U((-17 + hx_, -96 + hy_)); c, s = math.cos(r), math.sin(r); K = lambda *L: [(oh[0] + (q[0] * c - q[1] * s) * 1.1, min(GROUND + .4, oh[1] + (q[0] * s + q[1] * c) * 1.1)) + tuple(q[2:]) for q in L]; j = p['jaw'] * 6; w_ = p['sc']
    n0 = U((-2, -90)); f.form([K((5, 2))[0], (n0[0] + 9, n0[1] - 4), (n0[0] + 24 + 6 * wn, n0[1] - 8 - 8 * wn + 3 * w_), (n0[0] + 44 + 10 * wn, n0[1] - 5 - 14 * wn + 7 * w_, 1), (n0[0] + 32 + 8 * wn, n0[1] - 1 - 8 * wn + 4 * w_), (n0[0] + 38 + 8 * wn, n0[1] + 7 - 10 * wn + 5 * w_, 1), (n0[0] + 18, n0[1] + 4), (n0[0] + 4, n0[1] + 7), (n0[0] - 12, n0[1] + 6), (n0[0] - 14, n0[1] - 3)], RED, 4, .06, .08); f.stroke([(n0[0] + 6, n0[1]), (n0[0] + 22, n0[1] - 3 - 4 * wn + 2 * w_), (n0[0] + 36 + 8 * wn, n0[1] - 3 - 11 * wn + 5 * w_)], RED[1], .8)
    h = f.form(K((-3, -14), (6, -10), (8, 0), (5, 8), (-4, 12 + j * .4), (-14, 12 + j * .8), (-20, 9 + j * .6), (-21, 0), (-20, -9), (-13, -14)), GHOST, 7, .02, .06)
    f.form(K((2, -8), (8, -8), (9, 3), (6, 11), (1, 6)), IRON, 2, .08); [f.stroke(K((3 + k * 2.2, -6), (2.6 + k * 2, 6)), IRON[3], .5) for k in range(3)]            # side whiskers, iron
    f.flat(ring(K((-1, 1), (1, 5), (-4, 6.4), (-7, 3))) & h, GHOST[1])                                                                                # the hollow of the cheek
    f.flat(ring(K((-20, 5), (-10, 4.6), (-1, 6), (-1, 10 + j * .5), (-9, 12 + j), (-19, 10 + j * .7))), GHOST[0]); f.teeth(K((-19.4, 5))[0], K((-1.6, 6.2))[0], 6, 3.4, GHOST, .95, 1.); f.teeth(K((-18.6, 10.6 + j * .7))[0], K((-2, 10.4 + j * .55))[0], 6, -3., GHOST, .8, 1.)
    q = K((-17, -4.4))[0]; f.flat((np.hypot((X - q[0]) / 4., (Y - q[1]) / 4.4) < 1) & h, GHOST[0]); f.eye(q[0], q[1], 2.8, 3., LAMP, p['far'], .5 + r, GHOST[0], look=(-.5, .2), cut=h) if p['far'] > .1 else None
    f.form(K((-12, -4), (-17, -1), (-26, 4), (-29, 8), (-24, 8.4), (-17, 6), (-11, 4)), GHOST, 3, .12); f.stroke(K((-16, -.6), (-25, 4.4)), GHOST[4], .7); q = K((-22, 7))[0]; f.flat(np.hypot(X - q[0], Y - q[1]) < .9, GHOST[1])
    q = K((-5.4, -3.6))[0]; f.orb(q[0], q[1], 7.4, 7.4, BRASS, .06); f.flat(np.hypot(X - q[0], Y - q[1]) < 5.4, IRON[0]); d = np.hypot(X - q[0] + .6, Y - q[1]); f.glow(np.where(np.hypot(X - q[0], Y - q[1]) < 5.2, (1.1 - .10 * d) * p['lamp'], 0), LAMP) if p['lamp'] > .08 else None; f.stroke([(q[0] - 4.6, q[1] - 2 * p['brow'] - 4.4), (q[0] + 5, q[1] - 4.4 + 1.4 * p['brow'])], IRON[0], .8)            # his good eye is the headlamp
    # beard: a cowcatcher
    O = [(-23, 10 + j * .7), (0, 12 + j * .5), (3, 26 + j), (-2, 41 + j), (-24, 42 + j), (-47, 37 + j, 1), (-36, 22 + j)]; f.form(K(*O), IRON, 3, -.22)
    for k in range(7): u = k / 6; f.limb(K((-21 + 20 * u, 12 + j * .6), (-29 + 28.6 * u + 2 * math.sin(u * 3), 24 + j), (-43 + 40 * u, 38 + j + 2 * math.sin(u * 3))), (1.3, 1.6, 1.9), IRON, .22, n=20)
    f.limb(K((-48, 37.6 + j), (-25, 42.6 + j), (0, 40.6 + j)), (2.2, 2.9, 2.6), RED, .12, n=30); f.limb(K((-24, 11 + j * .7), (-11, 13.4 + j * .8), (2, 12 + j * .5)), (2., 2.6, 2.), IRON, .24, n=20); [f.flat(np.hypot(X - q[0], Y - q[1]) < 1., BRASS[3]) for q in K((-38, 40 + j), (-26, 42.2 + j), (-13, 42 + j), (-3, 41 + j))]
    # cap: it smokes more than he does
    zx, zy, zr = p['cap']; cz, sz = math.cos(zr), math.sin(zr); N = lambda *L: K(*[(-7 + (q[0] + 7) * cz - (q[1] + 14) * sz + zx, -14 + (q[0] + 7) * sz + (q[1] + 14) * cz + zy) + tuple(q[2:]) for q in L])
    f.form(N((-15, -20), (-12, -26), (-19, -34, 1), (9, -35, 1), (3, -26), (4, -20)), IRON, 6, .06, .1); f.form(N((-21, -33), (-20, -37.4), (-5, -39.4), (10, -38.4), (11, -34), (-5, -32)), BRASS, 2, .08); f.flat(ring(N((-17, -36.4), (-5, -38), (7, -37), (-5, -35.4))), IRON[0])
    f.form(N((-22, -11), (-23, -20), (-7, -23), (8, -21), (9, -11), (-7, -9)), NAVY, 5, .12); f.form(N((-22.4, -10), (-22.6, -14.4), (-7, -13), (9, -14.6), (9, -10.4), (-7, -8.6)), BRASS, 2, .02); q = N((-13, -16.8))[0]; f.orb(q[0], q[1], 3.2, 3., BRASS, .2); f.flat(np.hypot(X - q[0], Y - q[1]) < 1.1, RED[1])
    f.form(N((-21, -11), (-31, -8), (-33, -5.4), (-24, -5.4), (-9, -8), (0, -9.4), (-7, -11)), IRON, 2, .04); f.stroke(N((-30, -7.6), (-21, -9.6), (-10, -10)), IRON[4], .6)
    f.stack = N((-5, -38))[0]; f.lamp_ = K((-5.4, -3.6))[0]; f.lead_ = V((-39, 0)); f.cyl = V((-50, -26)); f.hub = bw; f.beard = K((-44, 34))[0]
    near()
    f.p = p; return f
def chuff(f, t, k=1., n=4, wind=1., r=STEAM):                          # what comes out of the cap: one puff a beat, and the air takes it back
    x, y = f.stack; L = []
    for j in range(n): a = (t + j / n) % 1; L += [(x + 3 + 40 * wind * a ** 1.3 + 3 * math.sin(j * 2), y - 3 - 20 * a * k ** .5, k * (3.4 + 7.5 * a) * (1 if a < .62 else max(0, (1 - a) / .38)), 1.), (x + 6 + 40 * wind * a ** 1.3, y - 8 - 22 * a * k ** .5, .7 * k * (2.6 + 6 * a) * (1 if a < .6 else max(0, (1 - a) / .4)), 1.)]
    f.smoke(L, r, seed=3)
def grind(f, x, y, d, n, seed, R=1., k=1.):                              # iron against iron: a fan of sparks that leaves one point
    rng = np.random.default_rng(seed); hot = np.zeros((H, W))
    for j in range(n): a = d + rng.uniform(-.42, .42); l0 = rng.uniform(4, 26) * R; l = rng.uniform(5, 15) * R; g = .35 * (l0 / 26) ** 2; q0 = (x + l0 * math.cos(a), min(GROUND, y + l0 * math.sin(a) + 8 * g)); q1 = (x + (l0 + l) * math.cos(a), min(GROUND, y + (l0 + l) * math.sin(a) + 14 * g)); m, v, u, d_ = tube([q0, q1], (.5, 1.1), 14); hot = np.maximum(hot, np.where(m, (.35 + .65 * u) * k, 0))
    f.glow(hot * (~f.solid), HEAT); f.glow(blast(x, y - 1, 6 * R, k, seed) * (~f.solid), HEAT)
def idle(i):
    t, b, l, l2, l3 = sway(i); q = math.sin(tau * 2 * t); q2 = math.sin(tau * 2 * t - 1.1); z = {13: .3, 14: .8, 15: 1., 16: 1., 17: 1., 18: .7, 19: .3}.get(i, 0.)      # two beats a turn, and a look at the watch; he is on time
    f = figure(t=t, sq=1 + .016 * q, lean=-9 - .8 * q2 + 2.4 * z, roll=.10 * math.sin(tau * t), lv=.05 * q2, head=(.5 * q2 - 1.5 * z, .5 * q - 1.5 * z, .02 * q2 - .10 * z), ws=.42 * l, e2=(-46 + .4 * q2, -76 - .8 * q), w2=(-69 + .5 * q2 + 5 * z, -101 - 1.2 * q - 1. * z), e1=(33 + .5 * q2, -62 - .6 * q), wind=.35 + .10 * l2, flap=1.1 * l3 + .5 * q2, sc=1.2 * math.sin(tau * 2 * t - .8), lamp={5: .45, 6: .12, 7: .5}.get(i, .9 + .1 * z), far={5: .4, 6: .0, 7: .4}.get(i, .8), brow=-.8 * z)
    chuff(f, t); return f
AT = steps(BASE, None, dict(x=5, lean=-4, sq=.97, lv=.30, roll=.2, head=(0, 1, -.06), brow=.8, ws=.4, wind=.2, flap=-1, e1=(38, -62), e2=(-42, -74), w2=(-62, -92)), dict(x=13, lean=3, sq=.93, lv=.55, roll=.5, head=(1, 2, -.12), jaw=.3, brow=1.2, ws=.9, wind=.05, flap=-2, sc=-1, e1=(41, -58), e2=(-32, -72), w2=(-46, -84), vent=.4), dict(x=19, rot=.05, lean=7, sq=.90, lv=.68, roll=.1, head=(1, 3, -.16), jaw=.1, lamp=1.1, brow=1.5, ws=-.4, wind=0., flap=2, sc=1, e1=(43, -56), w2=(-40, -76), vent=1.),
    dict(x=-32, rot=.06, lean=-22, sq=1.02, lv=-.45, roll=-1.6, head=(-2, 0, -.06), jaw=.9, brow=1.4, ws=1.3, wind=1.1, flap=-2, sc=-2, e1=(26, -66), e2=(-30, -92), w2=(-46, -112), vent=0.), dict(x=-66, rot=-.05, lean=-30, sq=.95, lv=-.62, roll=-2.9, head=(-4, 3, -.10), jaw=.4, ws=1.5, wind=1.3, flap=1, sc=2, w2=(-40, -116)), dict(x=-67, rot=-.09, lean=-26, sq=.90, lv=-.55, roll=-3., head=(-1, 5, .10), jaw=.8, ws=-1., wind=.7, flap=4, sc=4), dict(x=-46, rot=0., lean=-13, sq=.95, lv=.2, roll=-2.2, head=(0, 2, .02), jaw=.1, brow=.8, ws=-.7, wind=.1, flap=2, sc=0, e1=(36, -61), e2=(-42, -80), w2=(-60, -100)),
    dict(x=-22, lean=-8, sq=.98, lv=.14, roll=-1., ws=.6, wind=.2, flap=-1, e2=(-45, -77), w2=(-67, -100), e1=(35, -62), brow=.4), dict(x=-6, lean=-8.4, sq=1., lv=.05, roll=-.3, head=(0, 0, 0), ws=-.3, wind=.32, flap=.4, brow=.1, jaw=0., e1=(33, -62), e2=(-46, -76), w2=(-69, -101), sc=0))
def rush(f, y0, y1, n, L, k=.9, r=LAMP):                                 # speed, in lines
    for j in range(n): y = y0 + (y1 - y0) * j / (n - 1); x = CX + f.p['x'] + 40 + 13 * math.sin(j * 2.3); f.glow(tube([(x, GROUND + y), (x + L * (.6 + .4 * math.sin(j * 1.7) ** 2), GROUND + y + 1)], (1.2, .2), 30)[0] * k * (~f.solid), r)
def attack(i):
    if i == 0: return idle(0)
    f = figure(**{**AT[i], 't': i / 10}); chuff(f, i / 10 * 1., (1, 1.2, 1.35, 1.5, 1.2, 1., .9, .9, .95, 1.)[i], 4, (1, .8, .5, .3, 1.7, 1.9, 1.4, .8, .8, 1.)[i])
    if i in (2, 3): grind(f, CX + f.p['x'] + 8, GROUND - 1, -.35, 9 + 5 * (i - 2), i, .9)
    if i == 4: rush(f, -96, -14, 7, 66); grind(f, CX - 22, GROUND - 1, -.25, 10, 4, 1.)
    if i == 5:
        x = CX - 150; rush(f, -88, -20, 5, 44, .6); f.glow(blast(x, GROUND - 48, 27, 1.15, 3) * (~f.solid), HEAT); f.glow(blast(x, GROUND - 48, 13, 1.2, 5) * (~f.solid), LAMP)
        for k in range(9): a = math.pi + (k - 4) * .34; f.glow(tube([(x + 22 * math.cos(a), GROUND - 48 + 22 * math.sin(a)), (x + (38 + 7 * (k % 2)) * math.cos(a), GROUND - 48 + (38 + 7 * (k % 2)) * math.sin(a))], (1.8, .3), 16)[0] * .9 * (Y < GROUND), HEAT)
        dust(f, CX - 104, GROUND - 1, 9, 36, 1., 3)
    if i == 6: f.glow(blast(CX - 152, GROUND - 48, 24, .5, 7) * (~f.solid), HEAT); dust(f, CX - 108, GROUND - 2, 9, 42, .8, 3)
    if i == 7: grind(f, CX - 38, GROUND - 1, math.pi + .3, 7, 7, .8, .8)
    return f
CT = steps(BASE, None, dict(x=-3, lean=-13, lv=-.15, roll=-.2, head=(-1, 1, -.04), brow=.6, ws=.5, wind=.5, flap=-1), dict(x=-7, lean=-10, lv=.35, roll=-.45, sq=.97, head=(0, 1, 0.), jaw=.4, brow=1., ws=-.5, wind=.7, flap=1, e1=(39, -60)), dict(x=-10, lean=8, sq=.95, lv=.75, roll=-.55, rot=-.05, hot=.4, head=(2, 1, .06), jaw=1., brow=1.4, ws=-1.2, wind=1.2, flap=-2, sc=-2, e1=(44, -58), e2=(-42, -80), w2=(-64, -92), vent=.6), dict(lean=12, sq=.94, lv=.82, hot=.9, rot=-.07, ws=-1.35, wind=.8, flap=2, sc=2, vent=1.), dict(hot=1., ws=-.7, wind=.4, flap=-1, sc=0, lamp=1.15, rot=-.05), dict(lean=9, lv=.78, hot=.95, ws=.3, wind=.2, flap=1, jaw=.7, rot=-.02), dict(lean=5, sq=.97, lv=.6, hot=.75, ws=.7, rot=0., jaw=.4, head=(1, 0, 0), w2=(-67, -97)),
    dict(lean=0, lv=.4, sq=1.01, hot=.5, ws=.2, jaw=.1, brow=1., flap=0), dict(x=-6, lean=-5, lv=.2, hot=.25, ws=-.4, e1=(37, -61), e2=(-46, -76), w2=(-69, -100), head=(0, 0, 0), jaw=0., brow=.6, roll=-.3), dict(x=-2, lean=-8.4, sq=1., lv=.06, hot=.08, ws=-.15, e1=(33, -62), roll=-.08, brow=.2, w2=(-69, -101), wind=.33), None)
def cast(i):
    if i in (0, 11): return idle(0)
    f = figure(**{**CT[i], 't': i / 12}); chuff(f, i / 12, (1, 1, .8, .5, .5, .8, 1.3, 1.5, 1.4, 1.2, 1.)[i], 4, .6)
    if 3 <= i <= 7: k = (.9, 1.25, 1.2, .9, .6)[i - 3]; grind(f, CX + f.p['x'] + 2, GROUND - 1, math.pi + .32, int(24 * k), i, 1.25 * k); grind(f, CX + f.p['x'] - 42, GROUND - 1, math.pi + .3, int(10 * k), i + 9, .8 * k)
    if 4 <= i <= 9:                                                  # everything it had inside, out by the sides
        k = i - 4; g = (.7, 1., 1.05, .95, .7, .4)[k]; f.smoke([(CX - 12 + z * (34 + 9 * k + 7 * (j % 3)), GROUND - 8 - 13 * j - 2.4 * k * (j % 2), g * (13.5 - 1.1 * j + 2 * (j % 2)), 1.) for z in (-1, 1) for j in range(6)], STEAM, seed=2 + k // 3); f.smoke([(CX - 12 + z * (40 + 9 * k - 8 * j), GROUND - 5 - 3 * (j % 2), g * (9 - j), 1.) for z in (-1, 1) for j in range(3)], STEAM, True, seed=5)
    return f
HV = steps(BASE, None, dict(lean=-5, head=(-1, 0, -.12), brow=-1., lamp=1.1, e2=(-44, -80), w2=(-62, -104), ws=.2, sq=1.01), dict(x=4, lean=2, sq=1.05, head=(1, -1, .10), jaw=1.2, brow=1.2, lv=.3, e1=(39, -62), ws=-.5, e2=(-38, -84), w2=(-52, -112), wind=.3, sc=2, flap=2), dict(x=16, lean=8, sq=.96, lv=.65, roll=.7, head=(1, 2, -.04), jaw=.5, brow=1.5, ws=.8, e1=(43, -58), e2=(-34, -76), w2=(-48, -92), wind=.0, flap=-2, sc=-2, vent=.5), dict(x=26, rot=.08, lean=11, sq=.91, lv=.8, roll=2.2, head=(1, 3, -.12), jaw=.2, ws=-.6, wind=-.1, flap=2, sc=1, hot=.4, vent=1.), dict(x=31, rot=.20, lean=10, sq=.89, lv=.85, roll=4., hot=.7, ws=.5, flap=-1, lamp=1.15),
    dict(x=2, y=20, rot=.46, lean=-16, sq=1.03, lv=-.4, roll=2.6, head=(-2, 0, -.08), jaw=1.1, ws=1.2, wind=1.1, flap=-3, sc=-2, e1=(27, -66), e2=(-30, -90), w2=(-44, -114), hot=.5, rail=0.), dict(x=-38, y=50, rot=.20, lean=-20, roll=.8, ws=1.6, wind=1.3, flap=1, sc=2), dict(x=-74, y=40, rot=-.26, lean=-24, sq=1.02, roll=-1., ws=.2, wind=1.5, flap=4, sc=4, jaw=1.3, lv=-.6), dict(x=-96, y=0, rot=-.40, lean=-20, sq=.88, roll=-2.4, head=(-1, 5, .10), jaw=.5, ws=-1.2, wind=1., flap=7, sc=6, lead=(-150, -10, 1.), hot=.3), dict(x=-97, rot=-.34, lean=-16, sq=.86, head=(0, 6, .14), jaw=.8, wind=.4, flap=3, sc=2, ws=.6, hot=.1),
    dict(x=-84, y=9, rot=-.08, lean=-10, sq=.98, roll=-2., head=(0, 0, 0), jaw=.2, wind=.1, flap=-3, sc=-2, ws=-.8, lead=None, lv=.2, e1=(36, -61), e2=(-42, -80), w2=(-60, -100), hot=0.), dict(x=-48, y=0, rot=.03, lean=-4, sq=.95, roll=-1.1, lv=.4, ws=.7, wind=.0, flap=1, sc=1, brow=.7, jaw=0., rail=.7), dict(x=-15, rot=0., lean=-7.5, sq=.99, roll=-.4, lv=.1, ws=-.4, wind=.25, flap=-.5, sc=0, brow=.2, e1=(33, -62), e2=(-46, -76), w2=(-69, -101), rail=1.))
def heavy(i):
    if i == 0: return idle(0)
    f = figure(**{**HV[i], 't': (i * .18) % 1}); chuff(f, i / 14 * 2, (1, .8, .5, 1.3, 1.6, 1.7, 1.4, 1.2, 1., .9, .8, .9, 1., 1.)[i], 4, (1, 1, .6, .4, .3, .3, 1.5, 1.8, 1.8, 1., .6, .7, .8, 1.)[i])
    if i == 2:                                                       # the whistle: the last thing many have heard
        x, y = f.stack
        f.smoke([(x + (5 + 7.5 * k) * math.cos(a), y - 2 + (5 + 7.5 * k) * math.sin(a), 3.4 + 1.15 * k, 1.) for a, n in ((-1.6, 6), (-2.2, 5), (-1., 5)) for k in range(n)], STEAM, seed=4)
        [f.glow(np.where((np.abs(np.hypot(X - f.stack[0], (Y - y)) - q) < 1.1) & (np.sin(np.arctan2(Y - y, X - x) * 9) > -.2), .6, 0) * (~f.solid) * (~f.air), LAMP) for q in (58, 68)]
    if i in (3, 4, 5): grind(f, CX + f.p['x'] + 10, GROUND - 1, -.4, 12 + 6 * (i - 3), i, 1.05 + .15 * (i - 3)); f.smoke([(CX + f.p['x'] + 26 + 11 * j, GROUND - 6 - 5 * j, 6 + 1.4 * j, 1.) for j in range(i)], STEAM, seed=6)
    if i in (6, 7, 8): rush(f, -96 - f.p['y'], -10 - f.p['y'], 8, 60, .8); grind(f, CX + 14, GROUND - 1, -.7, 12, i, 1.2, .95 - .25 * (i - 6)) if i < 8 else None
    if i == 6: f.glow(tube([(CX + 60, GROUND), (CX - 10, GROUND - 3), (CX - 60, GROUND - 16), (CX - 92, GROUND - 42)], (1.3, 1.3, 1.2, .8), 50)[0] * .75 * (~f.solid), LAMP)              # it leaves the rails, and they follow it with their eyes
    if i in (9, 10):
        k = i - 9; x = CX - 172; f.glow(blast(x, GROUND - 22, 54 - 4 * k, 1.25 - .5 * k, 3 + k, .85) * (~f.solid) * (Y < GROUND + 1), HEAT); f.glow(blast(x - 6, GROUND - 20, 26, 1.25 - .55 * k, 6 + k, .85) * (~f.solid) * (Y < GROUND + 1), LAMP); grind(f, x + 4, GROUND - 8, -1.9, 26, 3 + k, 2.3, 1.05 - .2 * k); dust(f, CX - 128, GROUND - 1, 14, 70 + 8 * k, 1.8 - .3 * k, 2)
        for z, a in ((-1, 1.), (1, .8)): f.glow(tube([(x + z * 30, GROUND), (x + z * 62, GROUND - 6), (x + z * 78, GROUND - 34 - 8 * k), (x + z * 62, GROUND - 74 * a - 8 * k)], (2., 1.8, 1.5, 1.), 60)[0] * .85 * (~f.solid), LAMP)
        [f.glow(tube([(x + 48 * math.cos(a), GROUND - 22 + 44 * math.sin(a)), (x + (74 + 12 * (j % 2)) * math.cos(a), GROUND - 22 + (70 + 10 * (j % 2)) * math.sin(a))], (2.2, .3), 18)[0] * .95 * (~f.solid) * (Y < GROUND), HEAT) for j, a in enumerate((-3.0, -2.72, -2.4, -2.1, -1.8, -1.5))] if k == 0 else None
        f.glow(np.where(np.abs(Y - GROUND + .6) < (2.6 - .8 * k) * (1 - np.abs(X - x) / 100), .95 - .3 * k, 0) * (~f.solid), HEAT)
    if i == 11: dust(f, CX - 134, GROUND - 6, 12, 78, 1., 2)
    if i == 12: dust(f, CX - 134, GROUND - 14, 9, 76, .5, 2); grind(f, CX - 40, GROUND - 1, math.pi + .3, 7, 7, .8, .8)
    return f
HT = steps(BASE, dict(x=9, rot=.10, lean=9, sq=.97, roll=.4, lv=.4, head=(3, -2, .22), jaw=1.2, lamp=.35, far=.1, brow=-1., ws=1.3, wind=-.2, flap=-4, sc=-4, e1=(40, -66), e2=(-44, -88), w2=(-60, -116), cap=(2, -8, .22), rail=.5), dict(x=16, rot=.16, lean=14, sq=.95, roll=.7, head=(4, -1, .32), ws=1.8, w2=(-56, -122), cap=(4, -13, .40), flap=-5, lamp=.2), dict(x=15, rot=.05, lean=4, sq=.94, roll=.6, lv=.2, head=(1, 2, .08), jaw=.5, lamp=.6, far=.5, ws=-.6, wind=.2, flap=2, sc=3, w2=(-66, -106), e2=(-46, -80), cap=(1, -3, .12)), dict(x=11, rot=-.02, lean=-6, sq=.97, roll=.4, lv=.1, head=(0, 1, 0), jaw=.1, lamp=.9, far=.8, brow=1., ws=-.9, wind=.4, flap=1, sc=1, w2=(-69, -100), e2=(-46, -76), cap=(0, 1, 0), rail=.8, e1=(34, -62)), dict(x=6, rot=0., lean=-10, sq=1.01, roll=.2, lv=0., ws=.5, brow=1.2, cap=(0, 0, 0), flap=-.6, rail=1.), dict(x=2, lean=-9, sq=1., roll=.06, ws=-.2, brow=.5, flap=.2, sc=0, wind=.35), None)
def hurt(i):
    if i == 6: return idle(0)
    f = figure(**{**HT[i], 't': i / 7}); chuff(f, i / 7, 1. if i > 2 else 1.3, 4, .7 if i > 1 else -.6); return f
DT = steps(BASE, dict(HT[0]), dict(HT[1]), dict(x=14, rot=.04, lean=4, sq=1., roll=.6, head=(1, 0, .02), jaw=.9, lamp=1.1, far=1., brow=-1., ws=-.4, w2=(-64, -108), e2=(-46, -82), cap=(0, 0, 0), flap=0, sc=0, wind=.2, rail=.5), dict(x=12, rot=-.03, lean=-8, head=(-2, 0, -.14), w2=(-58, -104), e2=(-44, -80), ws=.1, spring=.7, jaw=1.1, lamp=.9), dict(spring=1.1, rot=.12, y=0, trail=(76, -11, 1.), hold=0, e1=(38, -74), w1=(28, -100), g1=2, jaw=1.3, head=(0, -1, .08), lamp=.6, brow=-1.2, cap=(1, -5, .1), rail=.2), dict(x=8, y=-3, rot=-.16, trail=(104, -11, 1.), lead=(-70, -12, 1.), lean=-12, sq=.97, w1=(40, -96), e1=(42, -76), roll=.9, ws=.5, cap=(-3, -10, -.2), lamp=.8, rail=0.),
    dict(x=4, y=-12, rot=.05, big=(44, -28.5, 1.), trail=(128, -10, .8), lead=(-92, -12, .9), lean=-2, sq=.95, up=(0, 4, .06), roll=1.8, w1=(42, -90), jaw=.8, lamp=.5, cap=(2, -14, .3), ws=-.6), dict(x=0, y=-20, rot=-.02, big=(74, -28.5, 1.), trail=(138, -6, .45), lead=(-108, -9, .6), up=(-2, 12, -.22), lean=-8, sq=.93, roll=2.9, w1=(40, -78), e1=(40, -68), jaw=.5, lamp=.75, head=(-2, 2, -.1), cap=(-2, -16, -.3), flap=2), dict(big=(94, -25, .8), trail=(140, -4, .25), lead=(-114, -5, .3), up=(-6, 14, -.62), lean=-10, roll=3.6, e1=(36, -62), w1=(34, -48), g1=1, e2=(-42, -66), w2=(-62, -70), ws=.8, lamp=.5, far=.3, cap=(-10, -16, -.7), wind=.6, flap=4), dict(big=(102, -16, .48), lead=(-115, -4, .22), up=(-7, 15, -.68), roll=4., w2=(-60, -68), head=(-2, 3, -.06), lamp=.35, far=0., cap=(-11, -15, -.76), wind=.3, flap=1, ws=.6),
    dict(big=(104, -8, .25), up=(-7, 16, -.70), roll=4.1, lamp=.55, wind=.1, flap=-1, jaw=.2), dict(big=(104, -7, .20), lamp=.25), dict(lamp=.12), dict(lamp=.0))
def death(i):
    f = figure(**{**DT[min(i, len(DT) - 1)], 't': i / 17})
    if i < 6: chuff(f, i / 9, (1.3, 1.3, .8, .6, .4, .3)[i], 4, .6)
    if 3 <= i <= 10:                                                 # it loses pressure by every seam
        k = i - 3; x0, y0 = f.hub if i < 6 else (CX, GROUND - 20); [f.smoke([(x0 + z * (12 + 6 * j) - 14 + 5 * k * (z > 0), y0 - 14 - (6 + .6 * k) * j, (4.4 + 1.9 * j) * (1.15 - .09 * abs(k - 3)), 1.) for j in range(5)], STEAM, seed=4 + (z > 0)) for z in ((-1, 1) if i > 4 else (1,))]
    if i in (6, 7, 8): dust(f, CX + 2, GROUND - 1, 10, 46, 1.1 - .2 * (i - 6), 4)
    if i == 10: dust(f, CX + 104, GROUND - 1, 7, 34, .8, 2)
    f.gone = {11: .10, 12: .27, 13: .47, 14: .68, 15: .90, 16: 9}.get(i, 0); return f
CLIPS = dict(idle=(idle, 24), attack=(attack, 10), cast=(cast, 12), heavy=(heavy, 14), hurt=(hurt, 7), death=(death, 17)); STRIKES = dict(attack=[5], heavy=[9]); VOICE, HEAVY_VOICE, LIGHT, BITS = 'furnace', 'hellengine_heavy', LAMP, NAVY
