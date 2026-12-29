"""Tromba de Agua: water with a bad temper. It has a boat, a boot, an umbrella and a rubber duck, and it is not giving any of them back."""
import kit; CANVAS = (432, 218, 284, 194); kit.canvas(*CANVAS)
from kit import *
WATER = ramp('081a36', '0d3f66', '12748e', '26aea8', '74e2c6', 'e6fff0'); DEEP = ramp('050e22', '08243e', '0c4058', '14647a'); FOAM = ramp('2a7f98', '86d4d0', 'd6f8ec', 'ffffff'); WOOD = ramp('28121a', '6a3626', 'a8683a', 'dca868'); DUCK = ramp('a4621a', 'f0b428', 'ffe868', 'fffbd0'); RED = ramp('4a0c20', 'aa2434', 'ea5a48'); BONE = ramp('6c7c94', 'd2dcd8', 'ffffff'); IRE = ramp('3c8a3a', 'a8e04c', 'f4ff9c', 'ffffff')
PALETTE = WATER + DEEP + FOAM + WOOD + DUCK + RED + BONE
#  sp, wd: its spine from the floor up and how wide it is there; t: how far it has turned; cup: how open it is above; crest: how high the crown breaks; claw: the fingers of the wave; fu: where on the spine the face is, look: to which side; jaw, eye, brow; fa: how much the face turns with the spine; wave: its back and its hollow when it is all one wave, from the floor to the tip (face: where the face goes then); flat: the puddle, eyes2: what still looks out of it; hole: where a blow went through; wall: how high the water rises around it; loot: what it has caught still turns; pool: what is left on the floor
SP = ((3., 0.), (-6., -26.), (6., -53.), (0., -79.), (-4., -103.)); WD = (21., 10.5, 14.5, 28., 41.)
BASE = dict(x=0., y=0., sp=SP, wd=WD, t=0., cup=1., crest=1., claw=0., fu=.70, look=-.16, jaw=.35, eye=1., brow=0., hole=None, wall=0., loot=1., fall=(), pool=1., drops=(), duck=None, fa=.6, foam=1., flat=0., eyes2=0., wave=None, face=None)
def spout(pts, wid, n=72, cut=True):
    """The body of water along its spine: (inside, place 0..1, side -1..1)."""
    q = np.linspace(0, 1, n); c = curve(pts, q); w = np.maximum(np.interp(q, np.linspace(0, 1, len(wid)), wid), .5); d = np.gradient(c, axis=0); d /= np.hypot(d[:, 0], d[:, 1])[:, None] + 1e-9; bx_ = kit.box((c[:, 0] - w).min(), (c[:, 1] - w).min(), (c[:, 0] + w).max(), (c[:, 1] + w).max()); x, y = X[bx_], Y[bx_]; B = np.full(x.shape, 9e9); U, S = np.zeros(x.shape), np.zeros(x.shape)
    for i in range(n):
        dx, dy = x - c[i, 0], y - c[i, 1]; al = dx * d[i, 0] + dy * d[i, 1]; sd = -dx * d[i, 1] + dy * d[i, 0]; e = (sd / w[i]) ** 2 + (al / max(4., w[i] * .55)) ** 2; k = e < B if i < n - 1 or not cut else (e < B) & (al < 0); B[k] = e[k]; U[k] = q[i]; S[k] = sd[k] / w[i]
    if cut: B[(x - c[-1, 0]) * d[-1, 0] + (y - c[-1, 1]) * d[-1, 1] > 1] = 9e9 if len(wid) else 0
    m, u, s = np.zeros_like(X, bool), np.zeros_like(X), np.zeros_like(X); m[bx_] = B < 1; u[bx_] = U; s[bx_] = np.clip(S, -1, 1); return m, u, s
def boat(f, x, y, r, lo=0.):
    K = lambda *L: [(x + a * math.cos(r) - b * math.sin(r), y + a * math.sin(r) + b * math.cos(r)) + tuple(z) for a, b, *z in L]
    f.limb(K((8, -9), (-3, 1), (-14, 9)), (1., 1., 1.), WOOD, .2 + lo, n=20); f.form(K((-16, 8), (-19, 10.6), (-16, 13.6), (-12, 9.6)), WOOD, 2, .2 + lo)
    f.form(K((-16, -5, 1), (-6, -3), (6, -3), (17, -6, 1), (12, 3.4), (5, 6), (-7, 6), (-12, 3)), WOOD, 5, .06 + lo); f.stroke(K((-14.6, -3.4), (-5, -1.4), (6, -1.4), (15.6, -4.4)), RED[2], 1.1); f.stroke(K((-11, 1.4), (0, 3), (11, .8)), WOOD[0], .6); f.stroke(K((-14, -5), (0, -3.4), (15, -6)), WOOD[3], .6)
def boot(f, x, y, r, lo=0.):
    K = lambda *L: [(x + a * math.cos(r) - b * math.sin(r), y + a * math.sin(r) + b * math.cos(r)) + tuple(z) for a, b, *z in L]
    f.form(K((-2, -7), (4.6, -7), (4.4, 0), (5.4, 5, 1), (-9, 5, 1), (-9, 1.6), (-3, .4)), WOOD, 3, lo); f.stroke(K((-9, 5), (5, 5)), WOOD[0], .9); f.stroke(K((-2, -5.6), (4.4, -5.6)), WOOD[3], .8)
def gamp(f, x, y, r, lo=0.):
    K = lambda *L: [(x + a * math.cos(r) - b * math.sin(r), y + a * math.sin(r) + b * math.cos(r)) + tuple(z) for a, b, *z in L]
    f.limb(K((0, -8), (0, 9), (2.4, 12), (4.6, 9.6)), (.9, .9, 1., .8), WOOD, .2 + lo, n=24); f.form(K((-14, 1, 1), (-10, -7), (0, -11.4), (10, -7), (14, 1, 1), (9.4, -1.6), (4.8, 1, 1), (0, -1.6), (-4.8, 1, 1), (-9.4, -1.6)), RED, 4, .10 + lo); [f.stroke(K((0, -11), (a * .7, -6), (a, 0)), RED[0], .6) for a in (-5, 5)]; f.limb(K((0, -11), (0, -14)), (.9, .6), BONE, .1, n=6)
def bones(f, x, y, r, lo=0.):
    K = lambda *L: [(x + a * math.cos(r) - b * math.sin(r), y + a * math.sin(r) + b * math.cos(r)) + tuple(z) for a, b, *z in L]
    f.limb(K((-5, 0), (8, 0)), (.9, .7), BONE, .1 + lo, n=14); [f.limb(K((a, -h), (a + 1, 0), (a, h)), (.6, .9, .6), BONE, .1 + lo, n=10) for a, h in ((-1, 4), (2, 3.4), (5, 2.6))]; f.form(K((-13, 0, 1), (-7, -4.4), (-3.4, -3), (-3.4, 3), (-7, 4)), BONE, 3, .06 + lo); f.form(K((7, 0), (12, -4.4, 1), (10.4, 0), (12, 4.4, 1)), BONE, 2, .06 + lo); q = K((-7.4, -1))[0]; f.flat(np.hypot(X - q[0], Y - q[1]) < 1.2, WATER[0])
def duck(f, x, y, r=0.):
    K = lambda *L: [(x + a * math.cos(r) - b * math.sin(r), y + a * math.sin(r) + b * math.cos(r)) + tuple(z) for a, b, *z in L]
    f.form(K((-8, -2), (-3, -3.4), (4, -3.6), (9.6, -7, 1), (9, 0), (5, 4), (-4, 4), (-8, 1.6)), DUCK, 4, .08); f.form(K((-3, -1), (3, -2), (6, 0), (1, 2)), DUCK, 2, .16); q = K((-4.6, -7.4))[0]; f.orb(q[0], q[1], 4.6, 4.4, DUCK, .1); f.form(K((-8, -8), (-12.4, -6.6, 1), (-8, -5)), RED, 2, .2); q = K((-6.2, -8.4))[0]; f.flat((np.abs(X - q[0]) < .9) & (np.abs(Y - q[1]) < 1.1), WATER[0])
def figure(**kw):
    p = dict(BASE); p.update(kw); f = Fig(); t = p['t']; ox = CX + p['x']; oy = GROUND - p['y']; G = [(ox + q[0], oy + q[1]) for q in p['sp']]; wd = p['wd']; wv = lambda k, a=1.: a * math.sin(tau * (t + k))
    c = lambda u: curve(G, u); wat = lambda u: float(np.interp(u, np.linspace(0, 1, len(wd)), wd))
    def tan(u): a, b = curve(G, max(0, u - .03)), curve(G, min(1, u + .03)); d = math.hypot(b[0] - a[0], b[1] - a[1]) or 1; return (b[0] - a[0]) / d, (b[1] - a[1]) / d
    top = c(1.); tx, ty = tan(1.); nx, ny = -ty, tx; R = wat(1.); r2 = R * .27 * max(.05, p['cup']); rim = lambda a, k=1., h=0.: (top[0] + nx * math.cos(a) * R * k + tx * (-math.sin(a) * r2 * k + h), top[1] + ny * math.cos(a) * R * k + ty * (-math.sin(a) * r2 * k + h))
    if p['flat'] > 0:                                              # and there it stays, going round, until somebody finds the plug
        k = p['flat']; rx, ry = 66 * k, 6.4 * min(1.2, k + .2); du, dv = (X - ox) / rx, (Y - GROUND + 4) / ry; e = np.hypot(du, dv) * (1 + .05 * np.sin(np.arctan2(dv, du) * 7 + tau * t)); an = np.arctan2(dv, du) / tau; sw = (e * 2.6 + an * 1. - t * 3) % 1.; f.part((e < 1) & (Y < GROUND + 3), WATER, .52 - .22 * du + np.where(sw < .16, .5, np.where(sw < .4, -.2, 0)) + np.where(e > .9, .3, 0)); f.flat((e < .16) & (Y < GROUND + 3), DEEP[0])
        for x, kk in ((-9, 1), (9, -1)):
            if p['eyes2'] > .04: z = (ox + x, GROUND - 7 - 3 * p['eyes2']); f.orb(z[0], z[1], 7, 6 * (.5 + .5 * p['eyes2']), WATER, .1); f.eye(z[0], z[1], 5, 4.2, IRE, p['eyes2'], .3 * kk, DEEP[0], look=(-1, 0), k=.84); f.flat((np.abs(X - z[0] + 1.4) < .9) & (np.abs(Y - z[1]) < 2 * p['eyes2']), DEEP[0])
        if p['duck']: duck(f, ox + p['duck'][0], GROUND + p['duck'][1], p['duck'][2])
        for x, y, r_ in p['drops']: f.form([(ox + x, GROUND + y - r_ * 1.9, 1), (ox + x + r_, min(GROUND, GROUND + y)), (ox + x, min(GROUND + .5, GROUND + y + r_)), (ox + x - r_, min(GROUND, GROUND + y))], WATER, 2, .22)
        for fn, x, y, r_ in p['fall']: fn(f, ox + x, GROUND + y, r_)
        f.p = p; return f
    # what it has caught: goes round behind and comes back in front
    orbit = [(boat, .36, .06, 17), (boot, .17, .56, 11), (bones, .41, .78, 13)] if p['loot'] > 0 else []; seen = []
    for fn, u, ph, ex in orbit:
        a = tau * (ph + t); q = c(u); rr = (wat(u) + ex * .62) * p['loot']; d = tan(u); seen.append((math.sin(a), fn, q[0] - d[1] * math.cos(a) * rr - d[0] * math.sin(a) * 3, min(GROUND - 9, q[1] + d[0] * math.cos(a) * rr - d[1] * math.sin(a) * -3), .30 * math.sin(a * 2 + ph * 9) + math.atan2(d[0], -d[1])))
    for z, fn, x, y, r in seen:
        if z <= 0: fn(f, x, y, r, -.22)
    # foam at the foot, far half
    if p['foam'] > 0:
        k0 = p['foam']; b = G[0]; f.form([(b[0] - 40 * k0, GROUND - 1), (b[0] - 33 * k0, GROUND - 7 * k0 - wv(.1)), (b[0] - 20 * k0, GROUND - 11 * k0 - wv(.4)), (b[0], GROUND - 12 * k0), (b[0] + 20 * k0, GROUND - 11 * k0 - wv(.7)), (b[0] + 34 * k0, GROUND - 7 * k0 - wv(.9)), (b[0] + 42 * k0, GROUND - 1)], DEEP, 5, .12)
    # crown: tongues of water that break outwards, those behind first
    def tongues(side):
        for k in range(11):
            a = tau * (k + .5 * (side > 0)) / 11 + .22 * math.sin(tau * t + k); s_ = math.sin(a)
            if (s_ > 0) != (side > 0) or p['crest'] <= .05: continue
            q = rim(a, .96); q2 = rim(a, 1.0, 0); h = p['crest'] * (14 + 6 * math.sin(k * 2.4 + tau * t)) * (1 if side > 0 else .8); ux = (nx * math.cos(a) * .8 + tx * .75, ny * math.cos(a) * .8 + ty * .75); wq = 6.2; cu = (-ty * math.cos(a) * .0 - 1. * h * .22, 0)
            f.form([(q[0] - nx * wq, q[1] - ny * wq), (q[0] - nx * wq * .5 + ux[0] * h * .6, q[1] - ny * wq * .5 + ux[1] * h * .6), (q[0] + ux[0] * h + cu[0], q[1] + ux[1] * h, 1), (q[0] + nx * wq * .6 + ux[0] * h * .5, q[1] + ny * wq * .6 + ux[1] * h * .5), (q[0] + nx * wq, q[1] + ny * wq), (q[0] - tx * 3, q[1] - ty * 3)], FOAM if side > 0 else WATER, 3, .06 if side > 0 else .12)
    if p['cup'] > .05: tongues(1 if False else -1)
    # the column
    if p['wave']:                                                  # one single wave: a back, a hollow, and a crest that has already decided
        BK, IN = [[(ox + a, oy + b) for a, b in L] for L in p['wave']]; bk, inn = (lambda v: curve(BK, v)), (lambda v: curve(IN, v)); mid = lambda q_, v: (bk(v)[0] * (1 - q_) + inn(v)[0] * q_, bk(v)[1] * (1 - q_) + inn(v)[1] * q_); vs = [k / 22 for k in range(23)]
        fl_ = lambda q_: (q_[0], min(GROUND + .5, q_[1])); m = f.form([fl_(bk(v)) for v in vs] + [fl_(inn(v)) for v in vs[::-1][1:]], WATER, 16, .02, .12, 2, soft=False); dk = poly([mid(.70, v) for v in vs] + [tuple(inn(v)) for v in vs[::-1]]) & m; f.flat(dk & (BAYER < .72), WATER[1]); f.flat(dk & (BAYER < .20), WATER[0])
        for k, (qa, qb) in enumerate(((.15, .27), (.39, .50), (.60, .67))):
            sh = lambda q_, v: mid(q_ + .025 * math.sin(v * 9 + tau * t * 2 + k * 2), v); vv = [.02 + .94 * z / 20 for z in range(21)]; g = poly([sh(qa, v) for v in vv] + [sh(qb, v) for v in vv[::-1]]) & m; f.flat(g & (BAYER < .86), WATER[2 if k < 2 else 1]); f.flat(g & (BAYER < .30), WATER[1]); f.stroke([sh(qa, v) for v in vv[::2]], WATER[5], .9, m, 110); f.stroke([sh(qb, v) for v in vv[::2]], WATER[4], .7, m, 110)
        for k, q_ in enumerate((.07, .33, .55)):
            a = (t * 1.5 + k * .37) % 1.; f.stroke([mid(q_, min(1., max(0., a - .16 + .32 * z / 5))) for z in range(6)], WATER[5], .8, m, 60)
        cw = p['claw']
        for k in range(13):                                        # lace, and fingers that come out of the lace
            v = .44 + .56 * k / 12; e, d0, d1 = inn(v), inn(max(0, v - .04)), inn(min(1, v + .04)); dd = math.hypot(d1[0] - d0[0], d1[1] - d0[1]) or 1; dx0, dy0 = (d1[0] - d0[0]) / dd, (d1[1] - d0[1]) / dd; no = (-dy0, dx0) if dx0 < 0 else (dy0, -dx0); no = no if no[1] > -.2 else (-no[0], -no[1]); L_ = cw * (8 + 7 * ((k * 5) % 4) / 3) * (.55 + .6 * v)
            f.limb([(e[0] - no[0] * 3, e[1] - no[1] * 3), (e[0] + no[0] * L_ * .55 + dx0 * L_ * .15, e[1] + no[1] * L_ * .55 + dy0 * L_ * .15), (e[0] + no[0] * L_ * .8 + dx0 * L_ * .7, e[1] + no[1] * L_ * .8 + dy0 * L_ * .7 + 2)], (4.4 * cw + .4, 2.8 * cw + .3, .5), FOAM, .04 + .10 * (k % 2), n=18)
        for k in range(15): v = .40 + .60 * k / 14; e = mid(.93 if k % 2 else .80, v); f.orb(e[0], e[1], (3.6 + 1.8 * ((k * 7) % 3) / 2) * (.6 + .5 * cw), (3.4 + 1.6 * ((k * 7) % 3) / 2) * (.6 + .5 * cw), FOAM, .16 + .06 * (k % 2), line=FOAM[1])
        for k in range(7): v = .62 + .38 * k / 6; e = bk(v); f.orb(e[0] - 2, e[1] + 1 - 2 * (k % 2), 3.4 + 1.3 * (k % 3), 3.2 + 1.2 * (k % 3), FOAM, .20, line=FOAM[1])
    else:
        m, u, s = spout(G, wd, cut=p['cup'] > .05); m &= Y < GROUND + .5
        if p['hole']: hx_, hy_, hr = p['hole']; hh = np.hypot((X - ox - hx_) / 1.15, Y - oy - hy_) < hr * (1 + .14 * np.sin(np.arctan2(Y - oy - hy_, X - ox - hx_) * 5 + 1)); m &= ~hh
        th = np.arcsin(np.clip(s, -.999, .999)) / tau; nz = noise(s * 3 + 9, u * 11 - t * 6 + 20, 41); g = (u * 5.2 - th * 1.5 - t * 3 + .10 * nz) % 1.; g2 = (u * 9.4 - th * 1.5 - t * 3 + .37) % 1.
        v = .60 - .30 * s - .26 * s * s + .10 * (nz - .5); v += np.where(g < .12, .60, np.where(g < .30, -.24, .16 * (g - .3))) + np.where((g2 < .08) & (g > .30), .28, 0); f.part(m, WATER, v, .7)
        if p['hole']: e = grow(grow(hh)) & m; f.flat(e & (BAYER < .75), FOAM[2])
    # its open top, and what floats in it
    if p['cup'] > .05:
        du, dv = (X - top[0]) * nx + (Y - top[1]) * ny, (X - top[0]) * tx + (Y - top[1]) * ty; e = np.hypot(du / (R * .97), dv / r2); f.part(e < 1, FOAM, .86 - .3 * (du / R) - .2 * (np.sin(np.arctan2(dv / r2, du / R) * 9 + tau * t) > .4)); ii = e < .84; an = np.arctan2(dv / r2, du / R) / tau; sw = (e * 2.3 + an - t * 3) % 1.; f.ink(ii, DEEP, np.where(sw < .16, .95, .20 + .5 * e), .5); f.flat(ii & (sw < .06) & (e > .22), WATER[4])
        tongues(1)
        if p['duck'] is None: a = tau * (.44 - t); q = rim(a, .42, 5 + 1.2 * math.sin(tau * 2 * t)); duck(f, q[0], q[1], .16 * math.sin(tau * 2 * t + 1) + math.atan2(tx, -ty) * .6); f.flat((((X - q[0]) / 9) ** 2 + ((Y - q[1] - 4.4) / 1.8) ** 2 < 1), WATER[3]); f.flat((((X - q[0]) / 9) ** 2 + ((Y - q[1] - 4.4) / 1.8) ** 2 < 1) & (Y > q[1] + 4.8) & CHECK, FOAM[2])
    if p['duck']: duck(f, ox + p['duck'][0], oy + p['duck'][1], p['duck'][2])
    # face
    fu = p['fu']; q, w_, (dx_, dy_) = c(fu), wat(fu), tan(fu); ang = math.atan2(dx_, -dy_) * p['fa']; cf, sf = math.cos(ang), math.sin(ang); fz = max(.72, min(1.25, w_ / 27.)); K = lambda *L: [(q[0] + (a * cf - b * sf) * fz + p['look'] * w_ * cf, q[1] + (a * sf + b * cf) * fz + p['look'] * w_ * sf) + tuple(z) for a, b, *z in L]; j = p['jaw']; br = p['brow']
    if p['face']: fx, fy, fz, ang = p['face']; cf, sf = math.cos(ang), math.sin(ang); K = lambda *L: [(ox + fx + (a * cf - b * sf) * fz, oy + fy + (a * sf + b * cf) * fz) + tuple(z) for a, b, *z in L]
    if p['eye'] > -1:
        mo = [(-13, 9 - 1. * j), (-7, 6.4 - 2 * j), (0, 7.6 - 2 * j), (7, 6. - 2 * j), (13, 8 - 1. * j), (11, 13 + 7 * j), (3, 15.6 + 11 * j), (-5, 15.4 + 11 * j), (-11, 13 + 7 * j)]; mm = f.form(K(*mo), DEEP, 4, -.04, line=WATER[0]); sw = (np.hypot(X - K((0, 11 + 3 * j))[0][0], (Y - K((0, 11 + 3 * j))[0][1]) * 1.3) * .24 + np.arctan2(Y - K((0, 11 + 3 * j))[0][1], X - K((0, 11 + 3 * j))[0][0]) / tau - t * 3) % 1.; f.flat(mm & (sw < .15), DEEP[3])
        f.teeth(K((-11.6, 8 - 1.6 * j))[0], K((11.6, 7 - 1.6 * j))[0], 6, (3.4 + 2.4 * j) * fz, FOAM, .95, 1., -1.6); f.teeth(K((9.4, 13.6 + 8 * j))[0], K((-9.4, 13.6 + 8 * j))[0], 5, (2.6 + 2 * j) * fz, FOAM, .85, 1., -1.4)
        for x, k in ((-9.4, 1), (8.6, -1)):
            z = K((x, -4))[0]; f.flat((np.hypot((X - z[0]) / (7. * fz), (Y - z[1]) / (6. * fz)) < 1), DEEP[0]); f.eye(z[0], z[1] + .6, 5.6 * fz, 4.8 * fz, IRE, p['eye'], (.42 + .3 * br) * k + ang * .8, DEEP[0], look=(-1.2, .4), k=.84); f.flat((np.abs(X - z[0] + 1.6) < .95) & (np.abs(Y - z[1] - .9) < 2.3 * min(1, p['eye'])), DEEP[0])
            b1 = 1.8 * br; f.form(K((x - 9 * k, -11.6 - .6 * b1), (x - 4 * k, -12.4), (x + 3 * k, -9.4 + b1), (x + 8.4 * k, -5.4 + b1, 1), (x + 4 * k, -5.4 + b1), (x - 2 * k, -7.6 + .4 * b1), (x - 8 * k, -8 - .6 * b1), (x - 12.4 * k, -12.6 - b1, 1)), FOAM, 3, .14)
    # in front
    for z, fn, x, y, r in seen:
        if z > 0: fn(f, x, y, r, 0.)
    if p['cup'] > .05 and p['loot'] > 0: a = tau * (.62 + t); q = rim(a, 1.14, 7); gamp(f, q[0], q[1], .5 * math.cos(a), -.1 if math.sin(a) < 0 else 0.)
    if p['foam'] > 0:
        b = G[0]; k0 = p['foam']; xs = [-1 + 2 * k / 11 for k in range(12)]; top_ = [(b[0] + 43 * k0 * x_, GROUND - (3 + 8.6 * (1 - x_ * x_) * (.55 + .45 * math.sin(k * 2.2 + tau * 2 * t))) * k0) for k, x_ in enumerate(xs)]
        fm = f.form([(b[0] - 46 * k0, GROUND + .5)] + top_ + [(b[0] + 46 * k0, GROUND + .5)], FOAM, 5, .02, .3, 3); f.stroke([(b[0] + 40 * k0 * x_, GROUND - 2 - 1.4 * math.sin(k * 1.7 + tau * t)) for k, x_ in enumerate(xs)], WATER[3], .8, fm)
        for k in range(8): a = tau * (k / 8 + t * 2 * (1 if k % 2 else 1)) ; h = abs(math.sin(a * .5 + k)); f.orb(b[0] + (24 + 27 * h) * k0 * (1 if k % 2 else -1) * (.7 + .3 * math.sin(k * 3)), GROUND - 5 - 13 * h * k0, 1.7 + .7 * (k % 2), 1.8 + .7 * (k % 2), FOAM, .1)
    if p['wall'] > .02:                                            # up to the neck
        z = p['wall']; xs = [-1 + 2 * k / 12 for k in range(13)]; hw = 52 + 6 * z; ht = lambda k, x_: (58 * z + 12 * z * abs(x_) ** 2.4 + 3.2 * math.sin(k * 2.3 + tau * 2 * t)); L = [(ox + hw * x_, GROUND - ht(k, x_)) for k, x_ in enumerate(xs)]; m = f.form([(ox - hw * .80, GROUND + .5), (ox - hw * .90, GROUND - 14 * z)] + L + [(ox + hw * .90, GROUND - 14 * z), (ox + hw * .80, GROUND + .5)], WATER, 14, -.02)
        s = np.clip((X - ox) / (hw * (.84 + .16 * np.clip((GROUND - Y) / (40 * z + 1), 0, 1))), -.995, .995); th = np.arcsin(s) / tau; hh = (GROUND - Y) / 74 - .10 * np.sqrt(1 - s * s); nz = noise(s * 4 + 3, hh * 9 - t * 6 + 30, 43); g = (hh * 4.4 - th * 1.5 - t * 3 + .12 * nz) % 1.; f.ink(m, WATER, .62 - .28 * s - .30 * s * s + .1 * (nz - .5) + np.where(g < .11, .6, np.where(g < .36, -.24, .12 * (g - .3))), .7)
        f.limb(L, [4.4 + 1.4 * (k % 2) for k in range(13)], FOAM, .10, n=90); [f.orb(a + 3, b - 5 - 2 * (k % 3), 1.8, 1.8, FOAM, .1) for k, (a, b) in enumerate(L) if k % 2]
    for x, y, r_ in p['drops']: f.form([(ox + x, oy + y - r_ * 1.9, 1), (ox + x + r_, min(GROUND, oy + y)), (ox + x, min(GROUND + .5, oy + y + r_)), (ox + x - r_, min(GROUND, oy + y))], WATER, 2, .22)
    for fn, x, y, r_ in p['fall']: fn(f, ox + x, min(GROUND - 4, oy + y), r_)
    f.p = p; return f
def surge(f, x, y, R, k, seed=0, a0=math.pi, wide=1.5, n=9):     # water that breaks against somebody: tongues from one point, and what comes loose of them
    m0 = f.solid.copy(); L = [(x - math.cos(a0) * R * .16, y - math.sin(a0) * R * .16)]; g = 2 * wide / (n - 1); at = lambda a, q: (x + math.cos(a) * q, min(GROUND + .5, y + math.sin(a) * q + .10 * q * abs(math.cos(a))))
    for j in range(n):                                             # each tongue falls to its own side
        a = a0 - wide + g * j; q = R * (.60 + .40 * ((j * 5 + seed) % 7) / 6) * k; cu = .16 * (1 if math.cos(a) > 0 else -1); L += [at(a - g * .42, q * .50), at(a - g * .20 + cu * .3, q * .78), at(a + cu, q) + (1,), at(a + g * .26 + cu * .3, q * .74), at(a + g * .42, q * .50)]
        for v in (1.16, 1.36): b = at(a + cu + .06 * j, q * v); f.orb(b[0], min(GROUND - 2, b[1]), 2.8 - 3 * (v - 1), 2.8 - 3 * (v - 1), FOAM, .16)
    f.norim |= f.form(L, FOAM, 7, .02, .3, seed, cut=~m0); q = poly([at(a0 - wide + 2 * wide * z / 14, R * k * (.26 + .06 * (z % 2))) for z in range(15)] + [(x, y)]) & ~m0; f.flat(q & (BAYER < .5), FOAM[1])
def idle(i):
    t, b, l, l2, l3 = sway(i); o = {13: .3, 14: .7, 15: 1., 16: 1., 17: .8, 18: .5, 19: .2}.get(i, 0)
    return figure(t=t, sp=((3, 0), (-6 + .8 * l, -26), (6 + 1.6 * l2, -53 - .5 * b), (0 + 2.2 * l3, -79 - b), (-4 + 3. * l3 - 1.5 * o, -103 - 1.5 * b - 2 * o)), wd=(21, 10.5 + .5 * l, 14.5 + .6 * l2, 28 + .7 * l3, 41 + .8 * b + 2 * o), jaw=.30 + .08 * l2 + .75 * o, brow=.1 + .6 * o, crest=1 + .12 * l + .35 * o, eye={5: .5, 6: .1, 7: .55}.get(i, 1.), look=-.16)
LOW = dict(cup=0., crest=0., loot=0.)
AT = steps(BASE, None, dict(sp=((3, 0), (-1, -25), (14, -51), (14, -76), (16, -98)), brow=.6, jaw=.15, crest=1.2, t=.10), dict(sp=((3, 0), (8, -23), (28, -44), (36, -66), (42, -85)), wd=(24, 12, 16, 28, 39), brow=1., jaw=.5, crest=1.4, look=-.3, t=.22), dict(sp=((3, 0), (16, -19), (42, -32), (54, -53), (58, -73)), wd=(27, 14, 18, 29, 38), jaw=.9, crest=1.6, t=.36),
    dict(x=-14, sp=((0, 0), (0, -30), (-16, -62), (-46, -86), (-80, -90)), wd=(22, 10, 13, 25, 37), jaw=1.1, eye=1.15, crest=1.4, look=0., fu=.66, fa=.5, loot=1.25, t=.52), dict(x=-30, sp=((4, 0), (-8, -28), (-36, -50), (-70, -50), (-98, -38)), wd=(25, 12, 14, 25, 36), jaw=1.2, crest=2., loot=1.4, t=.68), dict(sp=((4, 0), (-8, -27), (-36, -47), (-68, -46), (-94, -36)), crest=1.2, jaw=.9, t=.8, loot=1.2), dict(x=-18, sp=((3, 0), (-6, -26), (-14, -52), (-32, -74), (-54, -88)), wd=(22, 11, 14, 26, 38), jaw=.4, crest=.8, fu=.68, fa=.6, look=-.1, loot=1., t=.9), dict(x=-6, sp=((3, 0), (-3, -26), (10, -53), (10, -79), (4, -102)), wd=WD, brow=.4, jaw=.2, fu=.70, look=-.16, crest=1.3, t=.96), dict(x=-1, sp=((3, 0), (-6, -26), (4, -53), (-3, -79), (-8, -102)), brow=.1, jaw=.3, crest=1., t=.99))
def attack(i):
    if i == 0: return idle(0)
    f = figure(**AT[i])
    if i in (5, 6): surge(f, CX - 128, GROUND - 40, 46 if i == 5 else 56, 1. if i == 5 else .8, 3, math.pi - .1, 1.7)
    if i == 5: f.glow(blast(CX - 150, GROUND - 38, 17, 1., 4) * (~f.lit), WATER[2:] + [(255, 255, 255)])
    return f
HV = steps(BASE, None, dict(sp=((3, 0), (-2, -20), (4, -41), (1, -60), (-2, -78)), wd=(32, 19, 22, 31, 42), jaw=.1, brow=.6, crest=1.2, t=.10), dict(x=6, sp=((2, 0), (0, -14), (2, -28), (1, -41), (0, -54)), wd=(46, 35, 34, 37, 42), foam=1.15, jaw=0., brow=1., crest=.8, loot=0., fall=((boat, 54, -26, .2), (boot, -40, -18, .4)), fu=.62, t=.22),
    dict(LOW, x=18, cup=.0, sp=((0, 0), (0, -9), (0, -18), (0, -26), (0, -33)), wd=(64, 60, 53, 44, 30), foam=1.4, fu=.62, jaw=-.3, brow=1.3, duck=(-6, -52, .1), fall=((boat, 42, -22, .3), (gamp, -46, -20, -.5)), t=.34), dict(x=28, sp=((0, 0), (1, -7), (2, -14), (2, -20), (2, -26)), foam=1.5, duck=(0, -44, -.15), fall=((boat, 44, -17, .45), (gamp, -44, -14, -.7)), t=.44),
    dict(x=22, wave=(((56, 0), (56, -26), (50, -54), (38, -78), (20, -92), (2, -92), (-13, -80)), ((-32, 0), (-20, -8), (-8, -24), (-2, -42), (0, -58), (-3, -70), (-13, -80))), face=(22, -46, 1.0, -.1), foam=1.3, claw=.55, jaw=.4, brow=1., duck=(26, -100, .3), fall=((boat, 58, -56, -1.2), (gamp, -40, -12, -.9)), t=.56), dict(x=10, wave=(((62, 0), (62, -32), (52, -68), (32, -98), (2, -113), (-28, -106), (-49, -84)), ((-46, 0), (-28, -8), (-10, -28), (-3, -54), (-10, -76), (-26, -87), (-49, -84))), face=(26, -56, 1.12, -.12), claw=.85, jaw=.9, eye=1.1, duck=(6, -122, .0), fall=((boat, 62, -66, -1.2),), t=.68), dict(x=-6, wave=(((66, 0), (66, -36), (54, -78), (26, -111), (-15, -125), (-54, -114), (-82, -82)), ((-58, 0), (-34, -8), (-12, -30), (-5, -60), (-18, -84), (-45, -95), (-82, -82))), face=(26, -62, 1.22, -.14), claw=1.15, jaw=1.25, brow=1.2, eye=1.2, duck=(-12, -134, -.1), fall=((boat, 62, -80, -1.0),), t=.78),
    dict(x=-30, wave=(((60, 0), (56, -34), (32, -72), (-8, -95), (-54, -94), (-94, -66), (-114, -12)), ((-50, 0), (-36, -3), (-26, -20), (-35, -40), (-58, -50), (-84, -42), (-114, -12))), face=(6, -52, 1.2, -.30), claw=1.3, jaw=1.4, duck=(-46, -104, -.4), fall=((boat, 44, -70, -.6),), t=.86), dict(x=-34, wave=(((58, 0), (46, -22), (16, -46), (-26, -60), (-70, -55), (-106, -34), (-130, -4)), ((-60, 0), (-60, -1), (-60, -3), (-68, -9), (-84, -13), (-106, -11), (-130, -4))), face=(-10, -38, 1.0, -.2), claw=.9, jaw=1., brow=.8, eye=1., duck=(-60, -84, -.7), fall=((boat, 12, -82, .3), (boot, 52, -40, .8)), foam=1.15, t=.92), dict(x=-32, wave=(((60, 0), (40, -12), (8, -24), (-30, -30), (-66, -26), (-100, -16), (-128, -3)), ((-60, .5), (-70, .5), (-80, .5), (-90, .5), (-104, .5), (-116, .5), (-128, -3))), claw=.4, jaw=-.2, face=(-10, -20, .8, -.1), foam=1.1, duck=(-58, -42, -.2), fall=((boat, 26, -31, .4), (boot, 58, -14, 1.2)), t=.97),
    dict(x=-10, wave=None, face=None, sp=((0, 0), (0, -10), (0, -20), (0, -30), (0, -38)), wd=(56, 48, 42, 40, 32), claw=0., fu=.62, jaw=0., brow=.6, foam=1.35, look=-.1, fa=.6, duck=(-4, -58, .1), fall=((boat, 46, -18, .3), (gamp, -46, -18, -.4)), t=1.05), dict(x=-3, cup=1., crest=1.5, loot=1.2, duck=None, fall=(), sp=((3, 0), (-3, -20), (4, -41), (2, -61), (0, -80)), wd=(30, 17, 20, 31, 42), foam=1.1, fu=.7, jaw=.6, t=1.32), dict(x=0, sp=((3, 0), (-6, -27), (6, -55), (1, -82), (-3, -107)), wd=(21, 10, 14, 27.5, 41), crest=1.2, loot=1.05, foam=1., jaw=.4, brow=.2, look=-.16, t=1.88))
def heavy(i):                                                      # all of it at once
    if i == 0: return idle(0)
    f = figure(**HV[i])
    if i == 8: surge(f, CX - 138, GROUND - 14, 66, 1., 2, -math.pi / 2 - .5, 1.25, 8); f.glow(blast(CX - 150, GROUND - 26, 27, 1.05, 4) * (~f.lit), WATER[2:] + [(255, 255, 255)]); dust(f, CX - 60, GROUND - 1, 8, 70, 1., 5, FOAM)
    if i == 9: surge(f, CX - 146, GROUND - 8, 98, 1., 4, -math.pi / 2 - .15, 1.1, 8)
    if i == 10: surge(f, CX - 150, GROUND - 4, 78, 1., 5, -math.pi / 2 - .05, 1.35, 9)
    return f
CT = steps(BASE, None, dict(jaw=.9, brow=.5, crest=1.3, sp=((3, 0), (-5, -25), (6, -51), (0, -76), (-3, -99)), t=.12), dict(wall=.22, jaw=.6, foam=1.2, t=.26), dict(wall=.55, jaw=.4, crest=1.5, sp=((3, 0), (-5, -26), (5, -53), (0, -80), (-3, -105)), loot=1.2, t=.42), dict(wall=.92, brow=.9, crest=1.7, t=.6), dict(wall=1.04, look=-.2, t=.8), dict(wall=1., eye=1.1, t=1.), dict(wall=1.03, eye=.6, crest=1.5, t=1.2), dict(wall=.88, eye=.9, t=1.4), dict(wall=.5, crest=1.2, loot=1.1, t=1.6), dict(wall=.16, brow=.2, crest=1., jaw=.35, foam=1.1, loot=1., sp=SP, eye=1., look=-.16, t=1.82), None)
def cast(i):
    if i in (0, 11): return idle(0)
    f = figure(**CT[i])
    if 4 <= i <= 8: sparks(f, [(CX + 74 * math.cos(k * 2.3 + i * .25), GROUND - 14 - ((k * 37 + i * 12) % 112), 1.3 if k % 2 else .9) for k in range(13)], [WATER[2], WATER[4], WATER[5], (255, 255, 255)])
    return f
HT = steps(BASE, dict(x=8, sp=((0, 0), (-2, -26), (18, -52), (10, -80), (0, -104)), wd=(22, 14, 22, 29, 40), hole=(12, -50, 13), eye=.2, brow=-.9, jaw=1.2, crest=1.7, loot=1.35, drops=((44, -60, 3.), (56, -48, 2.4), (50, -34, 2.6), (68, -66, 2.)), t=.06), dict(x=13, sp=((-2, 0), (0, -26), (22, -52), (10, -81), (-4, -106)), wd=(22, 15, 25, 30, 40), hole=(17, -50, 16.5), eye=.12, crest=2., loot=1.5, drops=((58, -66, 3.), (74, -46, 2.4), (64, -26, 2.6), (88, -64, 2.)), t=.10), dict(x=9, sp=((0, 0), (-4, -26), (12, -52), (8, -79), (6, -102)), wd=(21, 12, 19, 28, 41), hole=(10, -50, 8), eye=1.15, brow=-.6, jaw=.7, crest=1.2, loot=1.2, drops=((66, -32, 3.), (86, -14, 2.4), (100, -22, 2.)), t=.2), dict(x=5, sp=((2, 0), (-7, -26), (4, -53), (-4, -79), (-10, -101)), wd=(21, 10, 15, 28, 41), hole=None, brow=1., jaw=.5, eye=.9, crest=.9, loot=1.05, drops=((70, -1, 3.), (92, -1, 2.4)), t=.4), dict(x=2, sp=((3, 0), (-5, -26), (8, -53), (3, -79), (0, -103)), wd=WD, brow=.7, jaw=.35, crest=1.1, loot=1., drops=(), t=.62), dict(x=0, sp=((3, 0), (-6, -26), (5, -53), (-1, -79), (-6, -103)), brow=.4, crest=1., t=.84), None)
def hurt(i): return idle(0) if i == 6 else figure(**HT[i])
DT = steps(BASE, dict(HT[0]), dict(HT[1]), dict(x=9, sp=((0, 0), (-6, -26), (14, -52), (2, -78), (14, -100)), wd=(22, 11, 17, 28, 40), hole=None, eye=1.2, brow=-1., jaw=.8, crest=1., loot=1.15, drops=((74, -8, 3.),), t=.2), dict(x=6, sp=((2, 0), (6, -25), (-10, -48), (10, -72), (-6, -92)), wd=(24, 9, 11, 25, 39), jaw=1., crest=.7, loot=1., drops=(), t=.32), dict(x=5, sp=((3, 0), (-8, -20), (10, -40), (-6, -60), (8, -76)), wd=(28, 10, 13, 24, 40), eye=1.25, crest=.4, loot=.0, duck=(4, -92, .3), fall=((boat, 44, -56, .7), (gamp, -44, -74, -.6), (boot, -30, -34, .8)), jaw=1.2, t=.42), dict(x=5, sp=((2, 0), (0, -12), (0, -25), (0, -37), (0, -47)), wd=(42, 27, 25, 32, 44), crest=.5, foam=1.3, duck=(6, -64, -.3), fall=((boat, 56, -22, 1.6), (gamp, -56, -46, -.2), (boot, -44, -6, 1.2)), fu=.66, jaw=.5, t=.50),
    dict(flat=1.25, x=4, eyes2=1., duck=(30, -40, .5), drops=((-66, -34, 3.), (-40, -52, 2.6), (-8, -44, 3.), (18, -60, 2.4), (52, -40, 3.), (76, -24, 2.4)), fall=((boat, 62, -7, 3.0), (gamp, -62, -24, .3), (boot, -44, -5, 1.4)), t=.56), dict(flat=1.2, eyes2=.7, duck=(28, -12, -.2), drops=((-84, -6, 2.6), (94, -5, 2.4)), fall=((boat, 63, -5, 3.14), (gamp, -64, -8, .9), (boot, -42, -5, 1.5)), t=.68), dict(flat=1.02, eyes2=.4, duck=(12, -13, .15), drops=(), t=.82), dict(flat=.82, eyes2=.1, duck=(-8, -11.6, -.12), t=.98), dict(flat=.62, eyes2=0., duck=(7, -12.6, .1), t=1.16), dict(flat=.44, duck=(-3, -11.6, -.1), t=1.36), dict(flat=.28, duck=(1, -11, .0), t=1.58), dict(flat=.14, duck=(0, -8, 0.), t=1.8), dict(flat=.05, duck=(0, -5, 0.), t=2.))
def death(i):
    j = min(i, len(DT) - 1); f = figure(**DT[j])
    if i == 6: surge(f, CX + 4, GROUND - 6, 60, 1., 2, -math.pi / 2, 1.4, 9)
    f.gone = {11: .10, 12: .27, 13: .47, 14: .68, 15: .90, 16: 9}.get(i, 0); return f
CLIPS = dict(idle=(idle, 24), attack=(attack, 10), heavy=(heavy, 14), cast=(cast, 12), hurt=(hurt, 7), death=(death, 17)); STRIKES = dict(attack=[5], heavy=[8]); VOICE, HEAVY_VOICE, LIGHT, BITS = 'kraken', 'kraken_heavy', IRE, WATER
