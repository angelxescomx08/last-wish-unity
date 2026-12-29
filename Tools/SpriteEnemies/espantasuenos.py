"""Atrapasueños Roto: it used to hunt nightmares. One of them made a hole in it, liked the place, and has had children."""
import kit; CANVAS = (330, 200, 206, 178); kit.canvas(*CANVAS)
from kit import *
WOOD = ramp('22141f', '4e3238', '82594c', 'b88c68', 'e4c69a'); WRAP = ramp('40101e', '982e3e', 'de6456', 'ffb494'); MARE = ramp('0e0822', '261450', '4a2a88', '7a4cba', 'ae84e0', 'dcc0f6'); VOID = ramp('05040f', '0c0a22', '161438', '262456'); YARN = ramp('3e6a74', '86b8b0', 'd2f0dc', 'fbfff2'); TEAL = ramp('0c2c3a', '166070', '2ea49a', '88e0be'); BEAD = ramp('6a3c12', 'd89a30', 'ffe28a'); BONE = ramp('8a8094', 'd6d0d2', 'fffcf2'); LEAF = ramp('1c3a34', '3c7050', '86b468')
MOON = ramp('123a50', '24948c', '6cecb4', 'd6ffdc', 'ffffff')
PALETTE = WOOD + WRAP + MARE + VOID + YARN + TEAL + BEAD + BONE + LEAF
#  tr: the willow, from the root to the tip; rt: how its roots stand (spread, step); hc: middle of the hoop; ha: its swing; sx, sy: how we see it (1, 1: from the front); mare: the nightmare in the hole (x, y from the hoop, turn, size, jaw); eyes; out: it has come out as far as here (None: at home); fd: where its feathers hang to (0: straight down); fl: how each one lags; kids: how much of each little one shows, and its look; web: how bright the threads are; cord: 1 whole
BASE = dict(tr=((27., 0.), (33., -28.), (33., -56.), (20., -80.), (-3., -89.), (-20., -84.)), rt=(1., 0.), hc=(-20., -52.), ha=.03, sx=1., sy=1., mare=(-3., 3., -.06, .90, .25), eyes=.9, look=(-1., .3), out=None, fd=0., fl=(0., 0., 0., 0.), kids=(1., 1., 1.), kl=-1., web=.0, cord=1., hands=1., t=0., wilt=0.)
R0 = 23.5
def figure(**kw):
    p = dict(BASE); p.update(kw); f = Fig(); G = lambda q: (CX + q[0], min(GROUND + .5, GROUND + q[1])) + tuple(q[2:]); S = [G(q) for q in p['tr']]; hx_, hy_ = G(p['hc'])[:2]; ca, sa = math.cos(p['ha']), math.sin(p['ha']); sx, sy = p['sx'], p['sy']; t = p['t']
    H_ = lambda *L: [(hx_ + q[0] * sx * ca - q[1] * sy * sa, hy_ + q[0] * sx * sa + q[1] * sy * ca) + tuple(q[2:]) for q in L]; u = ((X - hx_) * ca + (Y - hy_) * sa) / sx; v = (-(X - hx_) * sa + (Y - hy_) * ca) / sy; d = np.hypot(u, v); an = np.arctan2(v, u)
    # roots for feet
    x0 = p['tr'][0][0]; sp, stp = p['rt']
    for a, b, h, w, lo in ((-6, -25, 7, 3.6, -.16), (5, 21, 8, 3.4, -.2), (-3, -14, 9, 4.2, .02), (3, 11, 7, 4., -.05), (0, -3, 5, 4., .08)):
        s = stp * (1 if a < 0 else -1) * .5; f.limb([G((x0 + a * .5, -12)), G((x0 + b * .45 * sp, -h - max(0, s))), G((x0 + b * .8 * sp, -3.4 - max(0, s) * 1.4)), G((x0 + b * sp, -.8 - max(0, s) * .8))], (5., w, w * .7, .9), WOOD, lo, lambda q, d_: .22 * (noise(X * .5, Y * .2, 4) - .5), n=26)
    # the willow
    m, q_, d_ = f.limb(S, (8., 5.8, 5., 4.2, 3.2, 1.7), WOOD, .0, lambda q, dd: .30 * (noise(q * 60, dd * 3 + 5, 7) - .5) - .12 * (np.abs((q * 7.3) % 1 - .5) < .05), n=80)
    for k in (.2, .47): c = curve(S, k); f.flat(m & (np.hypot((X - c[0] - .6) / 2.4, (Y - c[1]) / 3.4) < 1), WOOD[0]); f.flat(m & (np.abs(np.hypot((X - c[0] - .6) / 3.4, (Y - c[1]) / 4.6) - 1) < .16), WOOD[3])
    wl = p['wilt']
    for k, L, s in ((.40, 13, 1), (.62, 15, 1), (.78, 12, 1), (.93, 10, -1)):
        c = curve(S, k); e = p['fl'][int(k * 4) % 4] * .5; T = [(c[0], c[1]), (c[0] + 4 * s, c[1] - 3.4 + 4 * wl), (c[0] + 8 * s + e, c[1] + L * .4), (c[0] + 7.4 * s + e * 1.6, c[1] + L)]; f.limb(T, (1.1, .9, .8, .7), WOOD, .05, n=16)
        for z, r in ((.55, .5), (.78, -.4), (1., .1)):
            if wl > .5 and z < 1: continue
            o = curve(T, z); f.form([(o[0], o[1] - 1), (o[0] - 2.2 + r * 3, o[1] + 3), (o[0] + r * 5, o[1] + 7.4, 1), (o[0] + 1.8 + r * 3, o[1] + 3)], LEAF, 2, .1 - .2 * wl)
    # the little ones, on the branch
    def kid(x, y, s, r, w):
        if s < .15: return
        c, z = math.cos(r) * s, math.sin(r) * s; K = lambda *L: [(x + a * c - b * z, y + a * z + b * c) + tuple(e) for a, b, *e in L]; f.form(K((-5, 0), (-5.4, -5), (-7, -11, 1), (-2.4, -8.4), (2, -8.4), (6.4, -11.4, 1), (5.4, -5), (5, 0), (0, 1.6)), MARE, 3, .10); q = K((-.4 + .5 * w, -4.4))[0]; f.eye(q[0], q[1], 3. * s, 2.7 * s * w ** 0, MOON, 1., 0., MARE[0], look=(p['kl'], 0)); f.flat((np.hypot(X - q[0] - p['kl'], Y - q[1]) < .95), MARE[0])
    kd = p['kids']; a, b = curve(S, .52), curve(S, .715); kid(a[0] + 3.4, a[1] - 3, kd[0], .5, 1); kid(b[0], b[1] - 3.4, kd[1], -.05, 1)
    # the cord it hangs from
    if p['cord'] > .5: a, b = S[-1], H_((0, -R0 - 2))[0]; f.limb([a, ((a[0] + b[0]) / 2, (a[1] + b[1]) / 2), b], (1.1, 1., 1.1), WRAP, .15, n=14); f.limb([(a[0] - 2.4, a[1] - 1), (a[0] + 2.4, a[1] + 1)], (2., 2.), WRAP, .1, n=8)
    else: a = S[-1]; f.limb([a, (a[0] - 1, a[1] + 5), (a[0] + 1.6, a[1] + 9)], (1.1, 1., .7), WRAP, .15, n=12)
    # what there is on the other side of the hoop
    disk = d < R0 - 1; f.part(disk, VOID, .25 + .5 * noise(u * .12 + .4 * np.sin(d * .3 + tau * t), v * .12, 5) + .25 * (d / R0) ** 2, .8)
    for k in range(9): a = k * 2.4; r = 6 + 16 * ((k * 37 % 10) / 10); o = H_((r * math.cos(a), r * math.sin(a)))[0]; f.flat(disk & (np.abs(X - o[0]) < .6) & (np.abs(Y - o[1]) < .6), YARN[1 + k % 3])
    # the web: nine knots on the rim, and rows that hang one from the other; a piece is missing
    n = 9; rows = [[(R0 * math.cos(tau * k / n + .3), R0 * math.sin(tau * k / n + .3)) for k in range(n)]]; hot = np.zeros((H, W))
    for j in range(3): P = rows[-1]; rows.append([((P[k][0] + P[(k + 1) % n][0]) / 2 * .80, (P[k][1] + P[(k + 1) % n][1]) / 2 * .80) for k in range(n)])
    for j in range(3):
        for k in range(n):
            for z in (0, -1):
                if j == 2 and k in (3, 4, 5, 6): continue
                a, b = H_(rows[j][k], rows[j + 1][(k + z) % n]); w = tube([a, b], (.62, .62), 14)[0]; f.flat(w & disk, YARN[2 - (j == 2) + (k % 4 == 0)]); hot = np.maximum(hot, w * (1. - .2 * j))
    if p['web'] > .05: f.glow(np.where(disk & (hot > .1), hot * p['web'] * (.7 + .5 * np.sin(an * 2 - tau * t * 3)), 0), MOON)
    def head(x, y, r, z, j, front):                                # the nightmare: all smile
        c, s = math.cos(r) * z, math.sin(r) * z; K = lambda *L: [(x + a * c - b * s, y + a * s + b * c) + tuple(e) for a, b, *e in L]; o = 11 * j; w = 1.6 * math.sin(tau * t); cut = None if front else d < R0 + 6
        f.form(K((-9, -10), (-12, -18), (-18 + w, -26, 1), (-6, -21), (-2, -13)), MARE, 3, -.02, cut=cut); f.form(K((3, -13), (9, -20), (18 + w, -25, 1), (14, -15), (10, -8)), MARE, 3, -.14, cut=cut)
        h = f.form(K((-15, -4), (-12, -12), (-4, -16), (5, -15), (13, -9), (15, 1), (13, 8 + o * .5), (6, 13 + o), (-4, 14 + o * 1.1), (-13, 10 + o), (-16.4, 3 + o * .3)), MARE, 8, .04, .22, cut=cut)
        mo = ring(K((-14, 2), (-7, 3.6), (1, 3.4), (10, 0), (12.4, -2, 1), (11.4, 4 + o * .6), (5, 9 + o), (-4, 10 + o), (-11.6, 7 + o * .9))) & h; f.flat(mo, VOID[0]); f.stroke(K((-14.6, 1.6), (-7, 3.2), (1, 3), (10, -.4), (13, -3)), MARE[5], .5, h)
        a, b, e = K((-13, 2.4), (-1, 3.6), (11, -.4)); f.teeth(a, b, 4, (3.4 + .35 * o) * z, BONE, .98); f.teeth(b, e, 4, (3.4 + .3 * o) * z, BONE, .9); a, b, e = K((-10, 7.6 + o * .92), (-2, 10 + o), (9, 6 + o * .75)); f.teeth(a, b, 3, -(2.4 + .3 * o) * z, BONE, .85); f.teeth(b, e, 3, -(2.4 + .3 * o) * z, BONE, .75)
        ey = p['eyes']; lx, ly = p['look']
        for a, b, w, sl in ((-6.6, -4.4, 4.6, .35), (5, -5.6, 5.2, -.4), (-1.4, -11.4, 2.5, 0)):
            q = K((a, b))[0]; f.flat((np.hypot((X - q[0]) / ((w + 1) * z), (Y - q[1]) / ((w + .4) * z)) < 1) & h, MARE[0]); ey > .1 and f.eye(q[0], q[1], w * z, w * .92 * z, MOON, ey, sl + r * .5, MARE[0], look=(lx * .8, ly), cut=h, k=1.12); ey > .1 and f.flat((np.hypot(X - q[0] - lx * w * .3, (Y - q[1] - ly) / 1.4) < max(.75, w * .25)) & h, MARE[0])
            if ey <= .1: f.stroke(K((a - w, b + .6), (a, b + 1.6), (a + w, b + .6)), MOON[2], .6, h)
    mx, my, mr, mz, mj = p['mare']
    if p['out'] is None and mz > .1: a = H_((mx, my))[0]; head(a[0], a[1], mr + p['ha'], mz * .98, mj, False)
    # the hoop: willow bound in leather, snapped on one side
    gap = np.abs(((an + .55) + math.pi) % tau - math.pi); r_ = R0 + 1.6; rim = (np.abs(d - r_) < 3.4) & (gap > .24 + .07 * np.sin(d * 3)); nn = (d - r_) / 3.4; light = .36 + .34 * nn * (-np.cos(an + p['ha']) * .5 - np.sin(an + p['ha']) * .72) * 1.3 + .42 * np.sqrt(np.clip(1 - nn * nn, 0, 1)); band = (an * R0 / 4.6 + nn * .35) % 1; f.part(rim, WRAP, light - .30 * (band < .2), .3); bare = rim & ((gap < .60) | (np.abs(((an - 2.5) + math.pi) % tau - math.pi) < .22)); f.ink(bare, WOOD, light + .06 + .2 * (noise(an * 6, d * 1.6, 3) - .5), .3)
    for s, k in ((-1, 1), (1, -1)):
        for z, L in ((-1.6, 7), (.6, 10), (2.2, 6)): a = -.55 + s * .28; e = -.55 + s * (.28 - L / R0 * .62); f.slab(H_(((r_ + z - 1) * math.cos(a), (r_ + z - 1) * math.sin(a)), ((r_ + z + 1) * math.cos(a), (r_ + z + 1) * math.sin(a)), ((r_ + z * 1.6 + 3.4 * s) * math.cos(e), (r_ + z * 1.6 + 3.4 * s) * math.sin(e))), WOOD, .75 - .1 * z)          # splinters
    # feathers, beads: they hang from the hoop and they are always late
    fd = p['fd']
    for k, (a, L, R, z) in enumerate(((2.62, 7, TEAL, 15), (1.95, 8, BONE, 16), (1.30, 6, WRAP, 16), (.60, 6, TEAL, 14))):
        o = H_(((R0 + 4) * math.cos(a), (R0 + 4) * math.sin(a)))[0]; g = math.pi / 2 + fd + p['fl'][k] * .05; e = (o[0] + math.cos(g) * L, min(GROUND - 2, o[1] + math.sin(g) * L)); g2 = g + p['fl'][k] * .05
        if e[1] > GROUND - z * .8 and math.sin(g2) > .2: g2 = math.pi * .12 if math.cos(g2) >= 0 else math.pi * .88
        f.limb([o, e], (.8, .8), YARN, .1, n=12); c = ((o[0] + e[0]) / 2, (o[1] + e[1]) / 2); f.orb(c[0], c[1], 2.2, 2.2, BEAD, .1); f.orb(e[0], e[1], 1.7, 1.7, WRAP if R is not WRAP else TEAL, .2); c2, s2 = math.cos(g2), math.sin(g2); D = lambda *Q: [(e[0] + a_ * c2 - b_ * s2, min(GROUND + .5, e[1] + a_ * s2 + b_ * c2)) + tuple(w_) for a_, b_, *w_ in Q]
        m = f.form(D((1, 0), (4, -3), (z * .55, -4.2), (z * .62, -2.2, 1), (z * .74, -3.6), (z, 0, 1), (z * .8, 3.2), (z * .5, 3.8), (z * .42, 1.8, 1), (z * .3, 3.4), (3, 2)), R, 3, .08); f.stroke(D((0, 0), (z * .5, .3), (z * .92, 0)), R[-1], .45, m); q = D((z * .84, 0))[0]; f.flat(m & (np.hypot(X - q[0], Y - q[1]) < 3.4), R[0] if R is not BONE else MARE[2])
    kid(*H_((9, 24.4))[0][:2], kd[2] * .92, math.pi + p['ha'] - .35, 1) if kd[2] > .1 and p['out'] is None else None
    if p['hands'] > .1 and p['out'] is None and mz > .5:           # it holds on to the edge
        for a in (3.72, .62):
            for z in (-.19, 0, .19): b = a + z; L = H_(((R0 - 5) * math.cos(b), (R0 - 5) * math.sin(b)), ((R0 + 2) * math.cos(b - z * .2), (R0 + 2) * math.sin(b - z * .2)), ((R0 + 5.6) * math.cos(b - z * .5), (R0 + 5.6) * math.sin(b - z * .5))); f.limb(L, (2.2, 2.4, 1.7), MARE, .12, n=12); f.orb(L[2][0], L[2][1], 1.3, 1.3, BONE, .1)
    if p['out'] is not None:                                       # and it lets go
        ex, ey_, er, ez, ej = p['out']; a = H_((mx, my))[0]; b = G((ex, ey_)); c = ((a[0] + b[0]) / 2, (a[1] + b[1]) / 2 - 9); f.limb([a, ((a[0] + c[0]) / 2, (a[1] + c[1]) / 2 - 3), c, ((b[0] + c[0]) / 2, (b[1] + c[1]) / 2 - 1), (b[0] + 5, b[1])], (12, 8, 7.4, 8, 11), MARE, -.02, lambda q, dd: .3 * (noise(q * 14 - t * 5, dd * 2, 3) - .5), n=50); head(b[0], b[1], er, ez, ej, True)
    f.p = p; return f
def hang(tr, a, L=32.):                                            # where the hoop falls when it swings a from the tip of the branch
    x, y = tr[-1]; return (x - math.sin(a) * L, y + math.cos(a) * L)
def idle(i):
    t, b, l, l2, l3 = sway(i); a = .085 * l2; tr = tuple((x + k * l, y - k * .35 * b) for (x, y), k in zip(BASE['tr'], (0, .3, .7, 1.2, 1.7, 2.)))
    kd = [1, 1, 1]; kd[0] = {5: .7, 6: .3, 7: 0, 8: 0, 9: 0, 10: .35, 11: .8}.get(i, 1); kd[2] = {15: .6, 16: 0, 17: 0, 18: .5}.get(i, 1)                                        # they play at hiding
    return figure(tr=tr, hc=hang(tr, a), ha=a, sx=1 - .05 * (1 + l3), mare=(-3 + .8 * l3, 3 - .9 * b, -.06 + .08 * l, .90 + .015 * b, .25 + .10 * max(0, l2)), eyes={19: .5, 20: .05, 21: .5}.get(i, .92), look=(-1. if not 8 <= i <= 14 else .9, .3 if not 8 <= i <= 14 else -.9), kl=-1. if i < 12 else 1., fd=-.10 * l3, fl=(2.4 * l3, 1.8 * l2, 2.6 * l3, 2. * l2), kids=tuple(kd), t=t, web=.0)
def P_(tr, a, L=32., **kw): return dict(tr=tr, hc=hang(tr, a, L), ha=a, **kw)
AT = steps(BASE, None, P_(((27, 0), (33, -28), (35, -56), (24, -80), (2, -90), (-15, -86)), -.18, eyes=1., mare=(-2, 3, 0, .92, .1), fd=.2, fl=(3, 3, 3, 3), rt=(1.05, 0), t=.1), P_(((27, 0), (35, -27), (42, -55), (36, -80), (17, -93), (0, -92)), -.55, eyes=1.05, mare=(0, 2, .1, .88, .0), look=(-1, .6), fd=-.35, fl=(4, 4, 4, 4), rt=(1.12, 0), sx=.86, t=.2, kids=(.9, .9, 1)), P_(((27, 0), (37, -26), (49, -53), (50, -79), (35, -97), (18, -101)), -1.05, eyes=.8, mare=(3, 0, .3, .78, 0.), look=(-1, 1), fd=-1.0, fl=(3, 3, 3, 3), rt=(1.2, 0), sx=.74, t=.3, kids=(.8, .7, 1)),
    P_(((27, 0), (28, -30), (14, -57), (-10, -73), (-35, -75), (-50, -66)), 1.05, 29, eyes=1.1, mare=(-6, 0, 0, .95, .9), out=(-104, -58, .12, .92, .75), look=(-1, .4), fd=-1.2, fl=(-6, -6, -6, -6), rt=(1.25, 4), sx=.8, kids=(.9, .9, 0), kl=-1., web=.5, t=.42), P_(((27, 0), (25, -29), (7, -51), (-19, -61), (-45, -58), (-59, -47)), .80, 25, eyes=1.15, mare=(-6, 2, 0, .95, 0), out=(-133, -44, -.08, 1.12, .12), look=(-1, .2), fd=-.7, fl=(6, 5, 6, 5), rt=(1.3, 0), sx=.84, kids=(1, 1, 0), web=.8, t=.5), P_(((27, 0), (26, -29), (9, -52), (-16, -63), (-42, -61), (-56, -50)), .62, 26, out=(-126, -46, .02, 1.05, .35), eyes=.95, fd=-.2, fl=(-5, -4, -5, -4), sx=.88, web=.4, t=.6, mare=(-6, 2, 0, .95, 0)),
    P_(((27, 0), (30, -29), (24, -56), (4, -75), (-20, -79), (-37, -71)), .30, eyes=.8, mare=(-5, 2, -.1, .9, .5), out=(-83, -52, .1, .92, .3), fd=.2, fl=(3, 3, 3, 3), rt=(1.1, 3), sx=.94, web=.15, t=.7, kids=(1, 1, 0)), P_(((27, 0), (33, -28), (34, -56), (23, -80), (0, -90), (-17, -86)), -.24, eyes=.9, out=None, mare=(-1, 3, .1, .88, .5), fd=.25, fl=(4, 4, 4, 4), rt=(1, 0), sx=1., web=0., t=.8, kids=(1, 1, .5)), P_(((27, 0), (33, -28), (32.6, -56), (19, -80), (-4, -88.4), (-21, -83)), .12, eyes=.92, mare=(-3, 3, -.08, .9, .3), fd=-.1, fl=(-2, -2, -2, -2), t=.93, kids=(1, 1, 1)))
def attack(i):
    f = idle(0) if i == 0 else figure(**AT[i])
    if i == 4: [f.glow(np.where(~f.solid, tube([(CX + a, GROUND + b), (CX + a - 20, GROUND + b + 1), (CX + a - 44, GROUND + b + 4)], (.3, 1.2), 24)[0] * .55, 0), MOON) for a, b in ((-28, -104), (-44, -24), (-20, -112))]
    if i == 5: f.glow(blast(CX - 160, GROUND - 40, 27, 1.1, 5) * (~f.solid), MOON); sparks(f, [(CX - 156 + 34 * math.cos(k * .72), GROUND - 42 + 32 * math.sin(k * .72), 1.3) for k in range(9)], MOON)
    if i == 6: f.glow(blast(CX - 160, GROUND - 42, 28, .4, 7) * (~f.solid), MOON); f.smoke([(CX - 144 + 9 * a, GROUND - 70 - 5 * (a % 2), 5 - a % 3, .95) for a in range(4)], MARE[:4], seed=2)
    if i in (7, 8): f.smoke([(CX - 112 + 12 * a, GROUND - 58 - 9 * math.sin(a * 2.), (4.6 - .5 * a) * (1.2 - .4 * (i - 7)), .95) for a in range(5)], MARE[:4], seed=3)
    return f
CT = steps(BASE, None, dict(eyes=.6, mare=(-3, 4, 0, .88, .1), fl=(1, 1, 1, 1), web=.25, t=.1), dict(eyes=.35, sx=.7, web=.5, mare=(-2, 4, .1, .86, 0.), look=(0, 1.), tr=((27, 0), (33, -28), (34, -55), (22, -79), (-1, -89), (-19, -85)), hc=(-19, -53), fl=(-3, -3, -3, -3), t=.2), dict(sx=.30, web=.8, eyes=.4, fl=(5, 4, 5, 4), t=.3), dict(sx=-.45, web=1., eyes=.6, fl=(-5, -5, -5, -5), t=.4, tr=((27, 0), (33, -29), (34, -58), (22, -83), (0, -94), (-18, -91)), hc=(-18, -58)), dict(sx=.95, web=1.1, eyes=1.1, look=(-1, 0), mare=(-3, 3, -.06, .92, .5), fd=0., fl=(6, 3, -3, -6), kids=(1, 1, 1), t=.5), dict(sx=1.03, web=1.1, t=.6, fl=(5, 2, -2, -5)), dict(sx=1.02, web=1., t=.7, eyes=.95), dict(sx=1., web=.8, t=.8, fl=(3, 1, -1, -3), mare=(-3, 3, -.06, .9, .3)), dict(web=.5, t=.86, tr=BASE['tr'], hc=(-20, -53), fl=(1, 0, 0, -1)), dict(web=.2, t=.94, hc=(-20, -52), eyes=.9, fl=(0, 0, 0, 0)), None)
def weave(f, cx, cy, R, k, turn=0., seed=9):                       # one more knot, and another: the web grows past its hoop
    n = 11; P = [(cx + R * math.cos(tau * j / n + turn), cy + R * .98 * math.sin(tau * j / n + turn)) for j in range(n)]; hot = np.zeros((H, W)); e = np.hypot(X - cx, (Y - cy) / .98); hot = np.where(np.abs(e - R - 1) < 1.0, .9, 0)
    for z in range(3):
        Q = [((P[j][0] + P[(j + 1) % n][0]) / 2 * .86 + cx * .14, (P[j][1] + P[(j + 1) % n][1]) / 2 * .86 + cy * .14) for j in range(n)]
        for j in range(n):
            for a in (P[j], P[(j + 1) % n]): hot = np.maximum(hot, tube([a, Q[j]], (.55, .55), 16)[0] * (.85 - .16 * z))
        P = Q
    for j in range(n): x, y = cx + (R + 1) * math.cos(tau * j / n + turn), cy + (R + 1) * .98 * math.sin(tau * j / n + turn); hot = np.maximum(hot, np.where(np.hypot(X - x, Y - y) < 2, 1., 0))
    f.glow(np.where(~f.solid & (Y < GROUND), hot * k, 0), MOON)
def cast(i):
    if i in (0, 11): return idle(0)
    f = figure(**CT[i])
    if 4 <= i <= 9: k = i - 4; q = f.p['hc']; weave(f, CX + q[0], GROUND + q[1], (31, 40, 48, 51, 52, 53)[k], (.7, 1., 1., .8, .5, .26)[k], .10 * k)
    return f
HT = steps(BASE, P_(((27, 0), (34, -28), (39, -55), (31, -79), (10, -91), (-7, -89)), -.62, 31, eyes=1.1, mare=(2, 2, .3, .9, .9), look=(-.4, -.6), fd=-.7, fl=(2, 4, 2, 4), sx=.9, kids=(1, .8, 1), kl=0., rt=(1.05, 0), t=.1), P_(((27, 0), (36, -27), (45, -53), (41, -78), (23, -94), (5, -95)), -.95, 31, eyes=.1, mare=(4, 1, .5, .84, 1.), fd=-1.0, fl=(2, 4, 2, 4), sx=.8, kids=(.4, .3, .8), rt=(1.1, 4), t=.2), P_(((27, 0), (32, -28), (28, -56), (11, -77), (-12, -83), (-29, -76)), .42, 31, eyes=.6, mare=(-4, 3, -.3, .88, .3), fd=-.4, fl=(-5, -5, -5, -5), sx=.5, kids=(.15, .2, .6), rt=(1, 0), t=.35), P_(((27, 0), (33, -28), (34, -56), (22, -80), (-1, -90), (-18, -85)), -.24, eyes=.95, mare=(-2, 3, .1, .9, .1), fd=.2, fl=(3, 3, 3, 3), sx=.85, kids=(.5, .6, 1), kl=-1., t=.5), P_(BASE['tr'], .12, eyes=1., mare=(-3, 3, -.1, .9, .15), fd=-.1, fl=(-2, -2, -2, -2), sx=1., kids=(.9, 1, 1), t=.7), P_(BASE['tr'], -.02, eyes=.95, fd=0., fl=(1, 1, 1, 1), kids=(1, 1, 1), mare=(-3, 3, -.06, .9, .2), t=.9), None)
def hurt(i): return idle(0) if i == 6 else figure(**HT[i])
LAID = dict(cord=0., hands=0., kids=(0., 0., 0.))
DT = steps(BASE, dict(HT[0]), dict(HT[1]), P_(((27, 0), (33, -28), (32, -56), (18, -78), (-6, -86), (-23, -80)), .22, 32, eyes=1.1, mare=(-3, 3, -.1, .92, .8), look=(0, 1.2), fd=-.2, fl=(-3, -3, -3, -3), sx=1., kids=(1, 1, 1), kl=-1., rt=(1, 0), t=.3), dict(cord=0., hc=(-26, -42), ha=.3, eyes=1.2, look=(0, -1.2), mare=(-3, 1, -.1, .92, 1.), fd=3.0, fl=(2, -2, 2, -2), kids=(.8, .8, .8), t=.4, wilt=.3), dict(hc=(-29, -27), ha=.55, sx=1.08, sy=.90, eyes=.1, mare=(-3, 0, -.2, .8, .6), fd=.3, fl=(4, -4, 4, -4), kids=(0, 0, 0), t=.5, wilt=.6, tr=((27, 0), (34, -28), (35, -56), (23, -79), (1, -87), (-17, -77))), dict(LAID, hc=(-42, -29), ha=-.5, sx=1., sy=1., mare=(-2, 0, -.2, .5, .3), fd=-.2, fl=(3, 3, -3, -3), wilt=.8, t=.6, tr=((27, 0), (34, -27), (36, -53), (26, -74), (5, -78), (-11, -64))), dict(hc=(-55, -28), ha=-1.2, sx=.86, sy=1., mare=(0, 0, 0, .0, 0), fd=-.3, tr=((27, 0), (34, -26), (38, -49), (29, -67), (9, -67), (-4, -51)), wilt=1., t=.7),
    dict(hc=(-63, -19), ha=-.08, sx=1.02, sy=.62, fd=.4, fl=(4, 2, -2, -4), tr=((27, 0), (34, -24), (39, -45), (31, -60), (12, -57), (3, -38)), t=.8), dict(hc=(-65, -8), ha=0., sx=1.06, sy=.22, fd=1.2, fl=(3, 1, -1, -3), tr=((27, 0), (34, -23), (40, -42), (33, -55), (15, -50), (8, -30)), t=.88), dict(tr=((27, 0), (34, -22), (40, -40), (34, -52), (17, -46), (11, -26))))
def free(f, x, y, s, k, r=0.):                                     # a nightmare with nowhere to go: smoke with ears
    c, z = math.cos(r) * s, math.sin(r) * s; K = lambda *L: [(x + a * c - b * z, y + a * z + b * c) + tuple(e) for a, b, *e in L]; f.form(K((-5, 0), (-6, -6), (-8, -12, 1), (-2.6, -9), (2.4, -9), (7, -12.4, 1), (6, -6), (5, 0), (6 + 2 * math.sin(k), 6), (2 + 4 * math.sin(k + 1), 14, 1), (-2, 5)), MARE, 3, .08); q = K((-.4, -4.6))[0]; f.eye(q[0], q[1], 3.1 * s, 2.8 * s, MOON, 1., 0., MARE[0]); f.flat(np.hypot(X - q[0], Y - q[1] + .6) < .95, MARE[0])
def death(i):
    f = figure(**DT[min(i, len(DT) - 1)])
    if i in (8, 9): dust(f, CX - 60, GROUND - 1, 8, 40, 1. - .3 * (i - 8), 4)
    if 4 <= i <= 13:                                               # out they all go, the big one first
        k = i - 4
        for n, (x, y, vx, s, z) in enumerate(((-28, -34, -5, 1.6, 1), (30, -72, 5, 1., 0), (0, -90, 1, 1., 0), (-10, -30, -9, .9, 2))):
            j = k - z
            if 0 <= j < 8: q = s * (1 - max(0, j - 3) * .2); q > .2 and free(f, CX + x + vx * j + 5 * math.sin(j * 1.3 + n), max(24, GROUND + y - 9 * j - 1.1 * j * j), q, j + n, .22 * math.sin(j * 1.3 + n))
    f.gone = {11: .10, 12: .27, 13: .47, 14: .68, 15: .90, 16: 9}.get(i, 0); return f
CLIPS = dict(idle=(idle, 24), attack=(attack, 10), cast=(cast, 12), hurt=(hurt, 7), death=(death, 17)); STRIKES = dict(attack=[5]); VOICE, LIGHT, BITS = 'weaver', MOON, WOOD
