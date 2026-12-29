"""Medusa Coronada: she has no bones, no brain and no doubt. The crown stays on because it would not dare."""
import kit; CANVAS = (436, 242, 276, 218); kit.canvas(*CANVAS)
from kit import *
BELL = ramp('2a0622', '620e3c', 'ac1e4e', 'e4486a', 'ff9296', 'ffe0d4'); LACE = ramp('5a2c62', 'a8689a', 'eeb0c4', 'ffece6'); PLUM = ramp('1a0c32', '46205f', '823c94', 'c47cc6'); GOLD = ramp('4a1e10', 'a45c12', 'eab02a', 'ffe87c', 'fffbdc'); LIPS = ramp('3c0420', '9a1038', 'e8304c', 'ffa0a0'); STEEL = ramp('151a2c', '3c4660', '78869c', 'bcc8cc', 'f4f6ee'); AQUA = ramp('0c4668', '22b0cc', '96f2ea', 'fafffc')
PALETTE = BELL + LACE + PLUM + GOLD + LIPS + STEEL
#  c: the middle of the rim of her bell; tilt; pulse: 1 open and flat, -1 closed and tall; drift: where all that hangs from her goes (1 behind her); lift: how much its ends curl up; fan: how it opens; ln: how long; eye; lid; brow; pout: her mouth; crown: how it slips; e, h: elbow and hand of the arm of the sceptre, sc: its turn; e2, h2: the arm that carries her handbag (bag: how it swings); glow: what runs through her
BASE = dict(c=(-8., -67.), tilt=-.14, pulse=0., drift=1., lift=.55, fan=1., ln=1., t=0., eye=.62, brow=.9, pout=0., crown=(0., 0., 0.), e=(-46., -46.), h=(-60., -64.), sc=-.12, e2=(43., -52.), h2=(57., -40.), bag=0., glow=.35, run=0., static=0., look=(-1.4, .6), flat=0., hold=True, staff=None, wave=1., shade=0., free=None)
def strand(root, L, a0, turn, ph, t, wave=1., n=9):               # what hangs: it leaves the rim one way and ends up another
    x, y = root; out = [root]; ds = L / n
    for i in range(n): s = (i + 1) / n; a = a0 + turn * s ** 1.3 + wave * (.16 + .30 * s) * math.sin(tau * (t - .62 * s) + ph); x += math.cos(a) * ds; y += math.sin(a) * ds; y = min(y, GROUND - 2.4 - .9 * math.sin(ph * 3)); out.append((x, y))
    return out
def ribbon(f, pts, w0, w1, ph, r, lo=0., t=0.):                    # a frilled arm: lace on both edges, that folds as it falls
    n = 64; C = curve(pts, np.linspace(0, 1, n)); D = np.gradient(C, axis=0); l = np.hypot(*D.T) + 1e-6; nx, ny = -D[:, 1] / l, D[:, 0] / l; S = np.concatenate([[0], np.cumsum(np.hypot(*np.diff(C, axis=0).T))]); w = np.interp(np.linspace(0, 1, n), (0, .25, .8, 1), (w0 * .7, w0, w1, w1 * .5)); q = box(C[:, 0].min() - w0 - 6, C[:, 1].min() - w0 - 6, C[:, 0].max() + w0 + 6, C[:, 1].max() + w0 + 6); x, y = X[q], Y[q]
    if not x.size: return
    B = np.full(x.shape, 9e9); I = np.zeros(x.shape, int)
    for i in range(n): d = (x - C[i, 0]) ** 2 + (y - C[i, 1]) ** 2; k = d < B; B[k] = d[k]; I[k] = i
    a = ((x - C[I, 0]) * nx[I] + (y - C[I, 1]) * ny[I]); fold = S[I] * .52 + ph - t * tau; wd = w[I] * (1 + .34 * np.sin(fold + (a > 0) * 1.9)); u = np.sqrt(B) / wd; m = np.zeros((H, W), bool); v = np.zeros((H, W)); e = np.zeros((H, W)); m[q] = u < 1; v[q] = .50 + .24 * np.sin(fold + 1.5 * a / np.maximum(1, wd)) - .20 * a / np.maximum(1, wd) * np.sign(nx[I] + 1e-6) - .25 * np.exp(-(a / 1.3) ** 2); e[q] = u
    f.part(m, r, v + lo, .5); f.ink(m & (e > .74), LACE, .62 + lo + .5 * (v - .5), .4)
def figure(**kw):
    p = dict(BASE); p.update(kw); f = Fig(); cx, cy = CX + p['c'][0], GROUND + p['c'][1]; co, si = math.cos(p['tilt']), math.sin(p['tilt']); pu = p['pulse']; fl = p['flat']; R = 38 * (1 + .15 * pu + .30 * fl); Hh = 41 * (1 - .10 * pu - .62 * fl)
    B = lambda u, v: (cx + u * co - v * si, min(GROUND + .5, cy + u * si + v * co)); Q = lambda *A: [B(*q[:2]) + tuple(q[2:]) for q in A]; lu = (X - cx) * co + (Y - cy) * si; lv = -(X - cx) * si + (Y - cy) * co; t = p['t']; sh = p['shade']
    dr, li, fa, ln = p['drift'], p['lift'], p['fan'], p['ln']
    def thread(k, u, L, w, ph, lo):                                # a fine tentacle with its beads
        a0 = math.pi / 2 + p['tilt'] - .62 * fa * u; tn = -1.05 * dr - li * (.55 + .5 * (u + 1)) if u > -.35 or dr > 1.3 or dr < 0 else li * 1.5 - .25 * dr; P = strand(B(u * R * .82, 5), L * ln, a0, tn, ph, t, p['wave']); f.limb(P, (w + .2, w * .95, w * .72, 1.05), PLUM, lo, n=46)
        for j in range(1, 7):
            z = curve(P, (j + .3) / 7); run = .5 + .5 * math.cos(tau * (p['run'] - j / 7 + k * .13)); g = p['glow'] * (.55 + .9 * run); d = np.hypot(X - z[0], Y - z[1]); f.flat(d < 1.5, PLUM[3])
            if g > .44: f.glow(np.where(d < 1.5, min(1, g + .15), 0), AQUA)
        return P
    for k, (u, L, ph) in enumerate(((-.95, 78, .4), (-.62, 84, 2.1), (.0, 100, 3.6), (.45, 112, 5.), (.75, 118, 0.), (.98, 104, 1.2))): thread(k, u, L, 1.9, ph, -.10)
    # the arm that lifts what would be her skirt
    s2 = B(R * .5, 4); e2, h2 = p['e2'], p['h2']; T = [s2, ((s2[0] + CX + e2[0]) / 2 + 2, (s2[1] + GROUND + e2[1]) / 2 + 3), (CX + e2[0], GROUND + e2[1]), (CX + h2[0], GROUND + h2[1]), (CX + h2[0] + 4, GROUND + h2[1] - 6), (CX + h2[0] - 1, GROUND + h2[1] - 10)]
    def bag():
        a = (CX + h2[0] + 1, GROUND + h2[1] + 1); w_ = p['bag']; c2, s2_ = math.cos(w_), math.sin(w_); K = lambda *A: [(a[0] + q[0] * c2 - q[1] * s2_, min(GROUND + .5, a[1] + q[0] * s2_ + q[1] * c2)) + tuple(q[2:]) for q in A]          # it had an owner. He touched her
        f.stroke(K((-7, 13), (-3, 2), (0, 0), (3, 2), (8, 13)), GOLD[2], 1., np.ones((H, W), bool)); f.form(K((6, 9), (13, 4), (17, 8), (15, 14), (9, 15)), LIPS, 3, -.05)
        m = f.form(K((-12, 20), (-12, 13), (-6, 8), (3, 7), (10, 11), (12, 19), (11, 29), (4, 31), (-2, 30), (-6, 33), (-11, 28)), STEEL, 6, .02, .2); f.flat(ring(K((-12, 18), (-4, 17.6), (1, 19), (1, 21.4), (-5, 21), (-12, 22))) & m, STEEL[0]); f.stroke(K((-4, 23), (-4.4, 30)), STEEL[0], .7, m); [f.flat((np.hypot(X - z[0], Y - z[1]) < .95) & m, STEEL[0]) for z in K((-8, 25), (-8, 28), (-1, 24.6), (-1, 27.6))]; f.stroke(K((-10, 12.4), (-3, 9.4), (4, 9.4), (9, 13)), STEEL[4], .6, m)
        f.limb(T, (4.8, 4.4, 3.8, 3.2, 2.6, 1.6), BELL, -.04, n=60)
    # the hollow of the bell, with its light, and the back of its rim
    for k in range(7): u = -.86 + k * .287; z = B(u * R, -3 - 3 * (1 - u * u)); f.orb(z[0], z[1], 7.2 * (1 + .1 * pu), 6, BELL, -.32, rot=p['tilt'])
    m = f.form(Q((-R * .95, 1), (-R * .6, 8), (0, 10.4), (R * .6, 8), (R * .95, 1), (R * .5, -7), (-R * .5, -7)), BELL, 4, -.45); g = p['glow'] + .8 * p['static']; d = np.hypot(lu / (R * .8), (lv - 2) / 9); f.glow(np.where(m, np.clip(1.05 - d, 0, 1) * min(1, .35 + g), 0), AQUA)
    # four arms of lace: the ones nearest her fall in front
    for k, (u, L, w0, w1, ph, r, lo) in enumerate(((.52, 108, 9.6, 6., 1.1, PLUM, -.06), (-.46, 74, 9., 5.4, 4.2, PLUM, .0), (.22, 104, 10.6, 6.4, 2.6, BELL, -.08), (-.12, 88, 11., 6., 0., BELL, .02))): P = strand(B(u * R * .8, 4), L * ln, math.pi / 2 + p['tilt'] - .34 * fa * u, -(.75 + .3 * u) * dr - .75 * li, ph, t, .7 * p['wave']); ribbon(f, P, w0, w1, ph, r, lo, t)
    for k, (u, L, ph) in enumerate(((-.74, 70, 5.4), (.30, 92, .9), (.80, 98, 2.8))): thread(k + 5, u, L, 2.1, ph, .08)
    bag()
    # the bell
    D_ = Q((-R, 2), (-R * 1.0, -Hh * .30), (-R * .84, -Hh * .66), (-R * .48, -Hh * .93), (0, -Hh), (R * .48, -Hh * .93), (R * .84, -Hh * .66), (R, -Hh * .30), (R, 2), (R * .6, 7), (0, 9), (-R * .6, 7)); h = ring(D_); rel = relief(h, 17); q = np.clip(-lv / Hh, -.2, 1); wd = R * np.sqrt(np.clip(1 - (np.clip(q, 0, .985)) ** 2.4, .02, 1)); a = np.clip(lu / wd, -1, 1); mer = np.arcsin(a)
    f.part(h, BELL, rel * .80 + .06 - .14 * np.clip(.35 - q, 0, 1) - .10 * sh + .12 * np.cos(mer * 13) * np.clip(1.1 - q, 0, 1) + .08 * (noise(lu * .2, lv * .2, 5) - .5), .5)
    for u, v, z in ((13, -31, 2.6), (22, -24, 2.1), (4, -36, 2.), (27, -14, 2.3), (17, -17, 1.7), (-24, -27, 1.8), (30, -21, 1.4), (10, -25, 1.4)): z0 = B(u * R / 38, v * Hh / 41); m = (np.hypot(X - z0[0], (Y - z0[1]) * 1.2) < z) & h; f.flat(m, BELL[4]); f.flat(m & (np.hypot(X - z0[0] + .7, Y - z0[1] + .7) < z * .5), BELL[5])
    m = h & (np.abs(lv + 1.5 - 6 * np.sqrt(np.clip(1 - (lu / R) ** 2, 0, 1))) < .8); f.flat(m, BELL[0])                      # the groove that gives her family its name
    f.stroke(Q((-R * .74, -Hh * .70), (-R * .50, -Hh * .88), (-R * .20, -Hh * .955)), BELL[5], 1.1, h)
    # her crown is older than the cistern
    kx, ky, kr = p['crown']
    def crown(K):
        for u, l in ((-9, 13), (0, 15), (9, 13)): f.form(K((u - 5, -3), (u, -l), (u + 5, -3)), GOLD, 2, -.26, soft=False)
        f.form(K((-17, -2), (-9, -5), (0, -6), (9, -5), (17, -2), (0, 2)), GOLD, 2, -.42)
        f.form(K((-17, -2), (-23, -16), (-14.6, -7), (-11.6, -19), (-5, -6.4), (0, -23), (5, -6.4), (11.6, -19), (14.6, -7), (23, -16), (17, -2), (16, 5), (8, 8), (0, 9), (-8, 8), (-16, 5)), GOLD, 4, .06, .1, soft=False)
        f.stroke(K((-16.4, -1), (-8, 2), (0, 3), (8, 2), (16.4, -1)), GOLD[1], .8); f.stroke(K((-16, 4.4), (-8, 7), (0, 8), (8, 7), (16, 4.4)), GOLD[4], .6)
        for u, v, z in ((-23, -17, 2.4), (-11.6, -20, 2.6), (0, -24.4, 3.), (11.6, -20, 2.6), (23, -17, 2.4)): c = K((u, v))[0]; f.orb(c[0], c[1], z, z, LACE, .22)
        c = K((0, -4.6))[0]; f.form(K((-3.4, -4.6), (0, -9.6), (3.4, -4.6), (0, -.2)), PLUM, 2, -.1); f.glow(np.clip(1.25 - np.hypot((X - c[0]) / 2.8, (Y - c[1]) / 4.2), 0, 1), AQUA)
        for u in (-9.6, 9.6): c = K((u, .0))[0]; f.orb(c[0], c[1], 2., 2., LIPS, .2)
    if p['free'] is None: K0 = about((0, 0), kr, (3 + kx, -Hh + 3.4 + ky)); crown(lambda *A: [B(*K0(q)[:2]) + tuple(q[2:]) for q in A])
    # her face: she has seen better people drown
    ey, br = p['eye'], p['brow']; hs = Hh / 41
    for u, w, s in ((-19.5, 6.6, 1), (3.5, 7.6, -1)):
        q = B(u, -18.5 * hs); E = lambda *A: [(q[0] + a * co - b * hs * si, q[1] + a * si + b * hs * co) for a, b in A]; sk = m_ = ring(E((-w - 1.6, .6), (-w * .5, -6.2), (w * .5, -6.4), (w + 1.6, .4), (w * .5, 4.6), (-w * .5, 4.4))) & h; f.flat(sk, BELL[0])
        o = max(0., ey); top = -5.4 + 9 * (1 - min(1.1, o)); c = ring(E((-w, .4), (-w * .5, -5), (w * .5, -5.2), (w, .2), (w * .5, 3.8), (-w * .5, 3.6))) & h; ev = -(X - q[0]) * si + (Y - q[1]) * co
        if o > .08: z = E((p['look'][0], p['look'][1]))[0]; op = c & (ev > top * hs + s * .10 * (X - q[0]) * br); f.glow(np.where(op, 1.08 - np.hypot(X - z[0], Y - z[1]) / 10.5, 0), AQUA); f.flat(op & (np.hypot((X - z[0]) / .8, Y - z[1]) < 2.2), BELL[0]); f.flat(c & ~op, BELL[3 if True else 2])
        else: f.flat(c, BELL[3])
        y0 = top if o > .08 else 2.8; f.stroke(E((-w - 1, 1 if o > .08 else 1.6), (-w * .4, y0 + .6 + s * br * -.4), (w * .5, y0 + s * br * .4), (w + 1, .6 if o > .08 else 1.4)), BELL[0], 1.1, h)
        for a, b in (((-w - .6, .6), (-w - 4.6, -2.6)), ((-w * .72, y0 + 2), (-w * 1.05 - 1, y0 - 3.4)), ((-w * .25, y0 + .8), (-w * .40, y0 - 5))) if s > 0 else (((w + .6, .4), (w + 5, -3)), ((w * .72, y0 + 2), (w * 1.05 + 1.4, y0 - 3.6)), ((w * .25, y0 + .8), (w * .42, y0 - 5))): f.stroke(E(a, b), BELL[0], .75, h)              # lashes. She does not need them either
        f.stroke(E((-w - 1, -9.5 + (2.4 * br if s < 0 else -.6)), (0, -11.4), (w + 1, -9.5 + (2.4 * br if s > 0 else -.6))), BELL[1], 1.2, h)
    po = p['pout']; q = B(-10., -4.6 * hs)
    if po < .25: f.form([(q[0] + a, q[1] + b) for a, b in ((-5.8, 0), (-2.6, -3), (0, -1.8), (2.6, -3), (6.4, -.6), (3, 3.4), (-2.2, 3.4))], LIPS, 2, .22, line=BELL[0]); f.stroke([(q[0] - 4.6, q[1] + .2), (q[0], q[1] + .7), (q[0] + 5, q[1] - .2)], LIPS[0], .7)
    else:
        w, l = 5 + 5 * po, 3 + 8 * po; f.form([(q[0] + a, q[1] + b) for a, b in ((-w, 0), (-w * .5, -l * .55 - 1), (w * .5, -l * .55 - 1), (w, 0), (w * .5, l * .7), (-w * .5, l * .7))], LIPS, 2, .2); g = ring([(q[0] + a, q[1] + b) for a, b in ((-w + 2, 0), (-w * .5, -l * .4), (w * .5, -l * .4), (w - 2, 0), (w * .45, l * .5), (-w * .45, l * .5))]); f.flat(g, BELL[0]); f.teeth((q[0] - w * .6, q[1] - l * .36), (q[0] + w * .6, q[1] - l * .36), 5, 2.6 + po, LACE, .95)
    z = B(-20.5, -7); f.flat(np.hypot(X - z[0], Y - z[1]) < 1., BELL[0])                          # a beauty spot
    # the lappets of the rim: a hem of petals
    for k in (0, 8, 1, 7, 2, 6, 3, 5, 4):
        u = -1 + k * .25; r_ = math.sqrt(max(0, 1 - u * u)); z = B(u * R * .97, 1.5 + 6.6 * r_); s = 1 - .30 * abs(u); L_ = (12.5 + 2.4 * math.sin(tau * (t - .10) + k * .8) * p['wave'] - 4 * pu) * (1 - .25 * abs(u)); a = p['tilt'] - u * (.55 + .35 * pu); c2, s2_ = math.cos(a), math.sin(a); K = lambda *A: [(z[0] + q[0] * c2 - q[1] * s2_, min(GROUND + .5, z[1] + q[0] * s2_ + q[1] * c2)) for q in A]; w = 6.4 * s * (1 + .15 * pu + .3 * fl)
        m = f.form(K((-w, -4), (-w * 1.06, L_ * .4), (-w * .6, L_ * .9), (0, L_), (w * .6, L_ * .9), (w * 1.06, L_ * .4), (w, -4)), BELL, 4, .06 - .12 * max(0, u) - .1 * sh); e = m & ~ring(K((-w * .68, -4), (-w * .72, L_ * .36), (-w * .4, L_ * .70), (0, L_ * .78), (w * .4, L_ * .70), (w * .72, L_ * .36), (w * .68, -4))) & ~(ring(K((-w - 2, -8), (w + 2, -8), (w + 2, 1), (-w - 2, 1)))); f.ink(e, LACE, .74 - .2 * max(0, u), .4)
        z1 = K((0, L_ * .42))[0]; f.flat(np.hypot(X - z1[0], Y - z1[1]) < 1.5, GOLD[2]); f.flat(np.hypot(X - z1[0] + .5, Y - z1[1] + .5) < .7, GOLD[4])
    # the arm of the sceptre
    s1 = B(-R * .60, 6); e, hd = p['e'], p['h']; Hd = (CX + hd[0], GROUND + hd[1])
    if p['hold'] or p['staff']:
        So = Hd if p['hold'] else (CX + p['staff'][0], GROUND + p['staff'][1]); sa = p['sc'] if p['hold'] else p['staff'][2]; c2, s2_ = math.cos(sa), math.sin(sa); K = lambda *A: [(So[0] + q[0] * c2 - q[1] * s2_, min(GROUND + .5, So[1] + q[0] * s2_ + q[1] * c2)) + tuple(q[2:]) for q in A]; f.limb(K((0, 26), (0, -22)), (1.9, 1.9), GOLD, .08, n=30); [f.limb(K((-2.6, v), (2.6, v)), (1.5, 1.5), GOLD, .2, n=6) for v in (-20, 18)]; z = K((0, 27))[0]; f.orb(z[0], z[1], 2.6, 2.6, GOLD, .1)
        for a in (-1, 1): f.limb(K((0, -22), (a * 7, -25), (a * 8, -33), (a * 3.4, -38)), (2.2, 2.2, 1.9, .8), GOLD, .08, n=24)
        z = K((0, -31))[0]; f.orb(z[0], z[1], 5., 5., LACE, .16); f.sc = z
        if p['glow'] > .2: f.glow(np.where(np.hypot(X - z[0], Y - z[1]) < 4.4, (1.1 - np.hypot(X - z[0] + 1, Y - z[1] + 1) / 6) * min(1., .5 + p['glow']), 0), AQUA)
    T = [s1, ((s1[0] + CX + e[0]) / 2 + 1, (s1[1] + GROUND + e[1]) / 2 + 5), (CX + e[0], GROUND + e[1]), ((CX + e[0] + Hd[0]) / 2 - 1, (GROUND + e[1] + Hd[1]) / 2 + 3), (Hd[0] + 1.6, Hd[1] + 2)]; f.limb(T, (5.4, 5., 4.4, 3.8, 3.2), BELL, .06, n=70)
    for k in (.18, .34, .5, .66, .82): z = curve(T, k); f.flat(np.hypot(X - z[0], Y - z[1] - 1) < 1.5, LACE[2])
    f.limb([(Hd[0] + 3, Hd[1] + 1), (Hd[0] - 3, Hd[1] + 3), (Hd[0] - 4, Hd[1] - 2), (Hd[0] + 3, Hd[1] - 4), (Hd[0] + 5, Hd[1] - 7.4)], (3., 2.8, 2.5, 2., 1.2), BELL, .10, n=36)          # it goes round the staff twice: no fingers
    if p['free'] is not None: x, y, a = p['free']; c2, s2_ = math.cos(a), math.sin(a); crown(lambda *A: [(CX + x + q[0] * c2 - q[1] * s2_, min(GROUND + .5, GROUND + y + q[0] * s2_ + q[1] * c2)) + tuple(q[2:]) for q in A])
    f.p = p; f.b = (cx, cy); return f
def idle(i):
    t, b, l, l2, l3 = sway(i); dis = {8: .4, 9: .8, 14: .8, 15: .3}.get(i, 1. if 9 < i < 14 else 0)          # every so often she looks away. One does not stare at the help
    return figure(t=t, c=(-8 + .8 * l2, -67 - 3.4 * l), tilt=-.14 + .03 * l2 - .03 * dis, pulse=.55 * b, lift=.55 + .16 * l3, crown=(0, -.7 * b, .03 * l3), eye={3: .35, 4: .05, 5: .4}.get(i, .62 - .12 * dis), brow=.9 - .5 * dis, look=(-1.4 + 4. * dis, .6 - .8 * dis), e=(-46 + .6 * l2, -46 - 2.6 * l), h=(-60 + 1. * l3, -64 - 3 * l), sc=-.12 + .05 * l3, e2=(43 + .5 * l2, -52 - 2.8 * l2), h2=(57 + .6 * l3, -40 - 2.4 * l2), bag=.14 * l3, run=t * 2, glow=.36 + .08 * b)
def charge(f, a, R, seed, n=4, r=None, behind=False):                            # what comes out of her when somebody touches her
    hot = np.zeros((H, W))
    for k in range(n): g = tau * (k + .3 * math.sin(seed * 3 + k)) / n + seed; hot = np.maximum(hot, bolt(a, (a[0] + math.cos(g) * R, min(GROUND - 2, a[1] + math.sin(g) * R * .8)), seed * 7 + k, 5., 1.2, 1))
    f.glow(hot * (~f.solid) if behind else hot, r or VOLT)
AT = steps(BASE, None, dict(c=(-3, -70), tilt=-.02, pulse=-.5, e=(-44, -54), h=(-50, -78), sc=.12, brow=1.1, glow=.5, bag=-.1, run=.1), dict(c=(5, -79), tilt=.08, pulse=-.9, e=(-50, -76), h=(-49, -106), sc=.40, brow=1.3, eye=.5, glow=.7, drift=.7, bag=-.25, run=.2), dict(c=(12, -80), tilt=.17, pulse=-.6, e=(-46, -92), h=(-41, -118), sc=.72, glow=1.05, eye=.75, drift=.45, bag=-.4, lift=.3, run=.3, h2=(62, -44)),
    dict(c=(-10, -84), tilt=-.20, pulse=.9, e=(-66, -122), h=(-106, -104), sc=-.95, drift=1.5, lift=.3, bag=.5, eye=.9, crown=(2, -2, .08), run=.5), dict(c=(-24, -72), tilt=-.34, pulse=.3, e=(-86, -100), h=(-128, -44), sc=-2.15, drift=1.75, lift=.5, bag=.7, eye=.95, static=.6, run=.7, crown=(-1, 0, -.05)), dict(c=(-22, -71), h=(-124, -48), sc=-2.0, eye=.6, bag=.2, glow=.8, drift=1.5, run=.9), dict(c=(-16, -74), tilt=-.22, pulse=-.4, e=(-68, -64), h=(-92, -62), sc=-1.1, static=0., drift=1.1, bag=-.3, glow=.5, crown=(0, 0, 0)), dict(c=(-11, -71), tilt=-.15, pulse=.2, e=(-52, -48), h=(-69, -62), sc=-.4, brow=1., drift=1., bag=.1, lift=.6), dict(c=(-8, -68), pulse=.1, tilt=-.14, e=(-47, -46), h=(-61, -64), sc=-.14, bag=0., glow=.36, lift=.55, h2=BASE['h2']))
def attack(i):
    f = idle(0) if i == 0 else figure(**{**AT[i], 't': i / 10}); z = getattr(f, 'sc', (0, 0))
    if i in (2, 3): charge(f, z, 9 + 5 * (i - 2), i, 5)
    if i == 4: sweep(f, CX - 40, GROUND - 74, 86, 5.3, 3.7, 15, 1., AQUA)
    if i == 5: f.glow(blast(z[0] - 4, z[1], 23, 1.1, 4) * (~f.solid), VOLT); charge(f, z, 42, 5, 7); sweep(f, CX - 62, GROUND - 62, 86, 4.2, 3.0, 9, .6, AQUA)
    if i == 6: charge(f, z, 34, 8, 5)
    if i == 7: sparks(f, [(z[0] - 26 + 16 * math.cos(k * 1.3), z[1] + 24 + 14 * math.sin(k * 1.3), 1.1) for k in range(6)], VOLT)
    return f
UPR = dict(e=(-52, -104), h=(-64, -128))
HV = steps(BASE, None, dict(c=(-4, -61), tilt=-.04, pulse=-.6, lift=.2, brow=1.2, eye=.5, e=(-46, -40), h=(-56, -58), sc=.05, glow=.5, bag=-.1, run=.1), dict(c=(2, -54), tilt=.05, pulse=-1.1, lift=0., ln=.8, eye=.45, e=(-42, -28), h=(-52, -44), sc=.2, glow=.7, bag=-.2, run=.3, e2=(44, -36), h2=(58, -30)), dict(c=(-6, -108), tilt=-.10, pulse=.5, lift=.1, drift=.2, ln=1.05, wave=.5, eye=.8, e=(-44, -78), h=(-52, -98), sc=.2, e2=(40, -82), h2=(50, -66), bag=.4, run=.5),
    dict(c=(-36, -122), tilt=-.24, pulse=-.7, drift=1.1, lift=.2, wave=1., e=(-78, -96), h=(-92, -114), sc=-.3, e2=(14, -96), h2=(28, -82), bag=.5, pout=.2, run=.7), dict(c=(-74, -127), tilt=-.20, pulse=.6, drift=1.2, lift=.3, e=(-116, -104), h=(-130, -122), sc=-.25, e2=(-24, -104), h2=(-9, -92), bag=.3, pout=.5, eye=1., glow=.85, run=.9), dict(c=(-106, -123), tilt=0., pulse=1.4, fan=1.5, drift=.1, lift=.5, e=(-150, -112), h=(-160, -132), sc=-.15, e2=(-56, -108), h2=(-42, -98), bag=-.3, pout=.9, eye=1.15, brow=1.4, glow=1., static=.4, run=1.2),
    dict(c=(-118, -80), pulse=1.7, fan=1.8, drift=0., lift=1.6, wave=.6, e=(-162, -86), h=(-172, -108), sc=-.1, e2=(-70, -84), h2=(-58, -92), bag=-1.4, crown=(0, -6, .05), pout=1.05), dict(c=(-120, -20), pulse=1.7, flat=.16, fan=2.6, lift=.25, ln=.8, e=(-174, -30), h=(-184, -54), sc=-.3, e2=(-60, -34), h2=(-46, -34), bag=.3, crown=(0, 2, 0.), static=1.4, glow=1.2, pout=0., eye=.42, brow=1.5, run=1.5), dict(c=(-120, -18), flat=.26, pulse=1.5, crown=(0, -3, -.06), eye=.05, h=(-184, -50), run=1.8), dict(c=(-119, -22), flat=.08, eye=.4, static=.6, crown=(0, 0, 0.), run=2.1),
    dict(c=(-88, -86), tilt=.10, pulse=-.6, flat=0., fan=1., drift=-.5, lift=.2, ln=1., wave=1., e=(-126, -58), h=(-140, -78), sc=0., e2=(-38, -62), h2=(-24, -48), bag=-.5, static=0., glow=.6, eye=.6, brow=1.), dict(c=(-46, -88), tilt=.04, pulse=.6, drift=.1, lift=.4, e=(-84, -60), h=(-98, -78), sc=-.05, e2=(5, -64), h2=(19, -50), bag=-.3, glow=.45), dict(c=(-17, -73), tilt=-.10, pulse=-.2, drift=.8, lift=.55, e=(-55, -50), h=(-69, -68), sc=-.10, e2=(34, -55), h2=(48, -43), bag=.1, glow=.36))
def edge(f, x, s):                                                  # and it runs along her rim: whoever is inside does not see it coming
    P = [(x - 62 + 124 * k / 8, GROUND - 13 - 5 * math.sin(math.pi * k / 8) + 4 * math.sin(k * 2.7 + s)) for k in range(9)]; f.glow(np.maximum.reduce([bolt(a, b, s * 11 + k, 2.5, 1.1, 0) for k, (a, b) in enumerate(zip(P, P[1:]))]), VOLT)
def heavy(i):
    f = idle(0) if i == 0 else figure(**{**HV[i], 't': i / 10}); x = CX - 122
    if i == 6: [f.glow(bolt((x + 16 + 13 * (k - 2), GROUND - 112), (x + 13 * (k - 2) * 1.6, GROUND - 60 - 6 * (k % 2)), 30 + k, 4., 1., 0) * (~f.solid), VOLT) for k in range(5)]
    if i == 7: f.glow(np.where((np.abs(X - x) < 50) & (((X + 3 * noise(X * .3, Y * .1, 4)) % 9) < 1.6) & (Y < GROUND - 96), .55 * np.clip((Y - GROUND + 176) / 60, 0, 1), 0) * (~f.solid), AQUA)
    if i == 8: f.glow(np.maximum(blast(x - 58, GROUND - 14, 34, 1.1, 5, .9), blast(x + 58, GROUND - 14, 30, 1.1, 7, .9)) * (~f.solid), VOLT); charge(f, (x, GROUND - 30), 104, 5, 13, None, True); edge(f, x, 8); dust(f, x, GROUND - 1, 12, 96, 1.1, 5, PLUM, .3)
    if i == 9: charge(f, (x, GROUND - 30), 92, 9, 11, None, True); edge(f, x, 9); dust(f, x, GROUND - 2, 11, 104, .8, 5, PLUM, .3)
    if i == 10: charge(f, (x, GROUND - 30), 78, 12, 7, None, True); edge(f, x, 10)
    if i == 11: sparks(f, [(x + (k - 4) * 14, GROUND - 6 - 10 * abs(math.sin(k * 2.2)), 1.2) for k in range(9)], VOLT)
    return f
CT = steps(BASE, None, dict(c=(-7, -60), pulse=-.7, tilt=-.08, lift=.3, eye=.45, glow=.45, run=.1, e=(-46, -40), h=(-58, -58)), dict(c=(-7, -84), pulse=.8, tilt=-.05, drift=.5, lift=.2, wave=.7, eye=.35, brow=.4, glow=.7, e=(-48, -58), h=(-62, -78), e2=(42, -62), h2=(56, -50), run=.3), dict(c=(-6, -104), pulse=-.3, drift=.2, lift=.6, fan=1.2, eye=.2, e=(-50, -84), h=(-64, -106), e2=(44, -84), h2=(58, -74), glow=.9, bag=.2, run=.5), dict(c=(-6, -116), tilt=0., pulse=.7, drift=0., lift=1.25, fan=1.5, eye=.05, brow=-.1, e=(-52, -100), h=(-66, -126), sc=0., e2=(46, -98), h2=(60, -88), glow=1.05, bag=-.1, run=.7),
    dict(c=(-6, -119), pulse=.2, lift=1.4, run=1., h=(-66, -130)), dict(c=(-6, -120), pulse=-.3, lift=1.45, run=1.3), dict(c=(-6, -118), pulse=.5, lift=1.35, run=1.6), dict(c=(-6, -112), pulse=.8, lift=1.1, run=1.9, h=(-65, -122), eye=.3, glow=.8), dict(c=(-7, -94), pulse=.2, tilt=-.06, drift=.6, lift=.5, fan=1.1, e=(-49, -68), h=(-63, -88), sc=-.06, e2=(44, -72), h2=(58, -60), eye=.5, brow=.6, glow=.5, bag=.2), dict(c=(-8, -73), tilt=-.12, drift=.9, fan=1., e=(-47, -51), h=(-61, -70), sc=-.1, e2=(43, -56), h2=(57, -45), eye=.6, brow=.9, glow=.38, bag=-.1), None)
def cast(i):
    if i in (0, 11): return idle(0)
    f = figure(**{**CT[i], 't': i / 12})
    if 3 <= i <= 8:                                                # she does not climb: the water makes room for her
        x, y = f.b[0] + 2, f.b[1] - 24; k = (0, 0, 0, .35, .8, 1., 1., .9, .5)[i]; g = np.arctan2(Y - y, X - x); d = np.hypot(X - x, Y - y); ray = np.cos(g * 9 + (i - 3) * .35) > .15; q = np.clip(1.1 - d / (42 + 20 * k), 0, 1) * k * np.where(ray, .62, .30); f.glow(np.where(~f.solid & (BAYER < q * 2.2), np.maximum(q, .14), 0), AQUA)
        sparks(f, [(x + (60 + 7 * (j % 3)) * math.cos(j * .57 + i * .12 + 3.3), y + 10 + (52 + 5 * (j % 2)) * math.sin(j * .57 + i * .12 + 3.3), 1.3 if (i + j) % 3 else .8) for j in range(11)], AQUA)
    if i in (2, 9): sparks(f, [(CX - 40 + 13 * j, GROUND - 6 - 5 * (j % 3), .9) for j in range(7)], AQUA)
    return f
HT = steps(BASE, dict(c=(3, -72), tilt=.18, pulse=-.9, eye=.15, brow=-.6, pout=.45, crown=(3, -8, .16), e=(-40, -58), h=(-50, -82), sc=.30, drift=-.2, lift=.2, bag=-.8, h2=(62, -48), static=.7, glow=.9), dict(c=(9, -75), tilt=.28, pulse=-1.1, eye=.1, pout=.55, crown=(5, -13, .30), e=(-36, -62), h=(-44, -88), sc=.46, drift=-.5, bag=-1.1, h2=(68, -54)), dict(c=(8, -70), tilt=.08, pulse=.6, eye=.9, brow=.2, pout=.2, crown=(2, -3, -.12), e=(-40, -48), h=(-52, -68), sc=.1, drift=.5, lift=.5, bag=.6, h2=(64, -44), static=.2), dict(c=(4, -68), tilt=-.06, pulse=.8, eye=.75, brow=1.5, pout=0., crown=(0, 1, .05), h=(-55, -66), sc=-.05, drift=1., bag=.2, static=0., glow=.6), dict(c=(-2, -67), tilt=-.12, pulse=.1, brow=1.3, eye=.65, crown=(0, 0, 0.), e=(-44, -46), h=(-58, -65), sc=-.1, h2=(59, -41), bag=-.1, glow=.45), dict(c=(-7, -67), tilt=-.14, pulse=-.1, brow=1., e=BASE['e'], h=BASE['h'], sc=-.12, h2=BASE['h2'], bag=0., glow=.36), None)
def hurt(i):
    if i == 6: return idle(0)
    f = figure(**{**HT[i], 't': i / 7})
    if i < 3: charge(f, (CX - 52 + 6 * i, GROUND - 92), 24 - 5 * i, i + 2, 5)          # he regrets it already
    return f
DT = steps(BASE, dict(HT[0]), dict(HT[1]), dict(c=(4, -86), tilt=.05, pulse=1., eye=1.15, brow=-1., pout=.3, crown=(0, -4, -.1), e=(-40, -62), h=(-54, -84), sc=.2, drift=.2, lift=.9, bag=.4, static=1.2, glow=1.1), dict(c=(3, -76), tilt=-.10, pulse=-1., eye=.8, pout=.2, crown=(-1, 0, .1), e=(-42, -52), h=(-55, -70), sc=-.2, lift=.3, static=.5, glow=.7, bag=-.3), dict(c=(1, -58), tilt=-.06, pulse=.4, flat=.18, eye=.55, pout=0., wave=.7, lift=.1, ln=.95, hold=False, staff=(-62, -52, -.5), e=(-42, -34), h=(-52, -42), e2=(46, -36), h2=(60, -34), glow=.4, static=0., bag=0., crown=(0, -2, -.06)),
    dict(c=(-1, -40), tilt=.04, pulse=1., flat=.45, eye=.4, fan=1.5, ln=.85, wave=.5, drift=.5, staff=(-70, -26, -1.1), e=(-44, -18), h=(-56, -20), e2=(50, -20), h2=(64, -33), free=(-3, -80, .1), glow=.25), dict(c=(-2, -24), tilt=0., pulse=1.3, flat=.80, eye=.25, fan=2., ln=.75, drift=.1, wave=.3, staff=(-76, -4, -1.57), e=(-52, -8), h=(-66, -6), e2=(54, -10), free=(-5, -66, .35), h2=(68, -33)), dict(c=(-2, -11), pulse=1.5, flat=1.12, eye=.12, fan=2.4, ln=.7, drift=0., lift=0., wave=.15, free=(-6, -44, .7), glow=.12, e=(-56, -5), h=(-72, -5)), dict(c=(-2, -8), flat=1.2, eye=.05, free=(-7, -19, .2), glow=.0), dict(c=(-2, -8.6), flat=1.15, free=(-9, -30, -.35)), dict(c=(-2, -8), flat=1.2, free=(-11, -18, -.16)), dict(free=(-11, -17.6, -.18)))
def death(i):
    f = figure(**{**DT[min(i, len(DT) - 1)], 't': min(i, 10) / 10})
    if i in (2, 3): charge(f, (f.b[0], f.b[1] - 20), 62 - 16 * (i - 2), i + 3, 9 - 3 * (i - 2), None, True)
    if i in (7, 8): dust(f, CX, GROUND - 1, 9, 66, .8 if i == 7 else .5, 4, PLUM)
    if i == 8: sparks(f, [(CX - 6 + (k - 3) * 9, GROUND - 30 - 7 * (k % 2), 1.2) for k in range(7)], GOLD)
    f.gone = {11: .10, 12: .27, 13: .47, 14: .68, 15: .90, 16: 9}.get(i, 0); return f
CLIPS = dict(idle=(idle, 24), attack=(attack, 10), heavy=(heavy, 14), cast=(cast, 12), hurt=(hurt, 7), death=(death, 17)); STRIKES = dict(attack=[5], heavy=[8]); VOICE, LIGHT, BITS = 'jellyfish', AQUA, BELL; HEAVY_VOICE = 'gorgon_heavy'
