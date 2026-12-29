"""Orfeón de Máscaras: a peacock with nothing to show but other people's faces. The tail is the choir, he conducts it, and the one he wears today is not his either."""
import kit; CANVAS = (356, 196, 204, 170); kit.canvas(*CANVAS)
from kit import *
PLUME = ramp('070c1c', '0c2438', '124a5c', '1c7c80', '4cb8a0', 'b4f0c4'); SILK = ramp('100a26', '241a52', '413488', '7262c4', 'b4a6ee'); GOLD = ramp('48200e', 'a4601a', 'eab43c', 'fff0a4'); BONE = ramp('54466a', 'a294a4', 'e2d6c8', 'fffcf0')
RED = ramp('4a0618', 'a8182a', 'ee4a34', 'ffa474'); BLUE = ramp('14205e', '2f58b4', '66a2e8', 'c8ecff'); SUN = ramp('6a2c08', 'd08414', 'ffd038', 'fffac0'); PALE = ramp('342c52', '7a749c', 'bcc4c8', 'f0fcec'); HOLE = ramp('080410', '2a0c26')
PALETTE = PLUME + SILK + GOLD + BONE + RED + BLUE + SUN + PALE + HOLE
LIGHT = ramp('8a2c10', 'f07c20', 'ffd45c', 'fff8d0', 'ffffff'); SONG = ramp('1c5c8c', '3cb4c4', '9cf4d4', 'f4fff0', 'ffffff')
FACE = dict(ira=RED, pena=BLUE, risa=SUN, miedo=PALE, cara=BONE)
def mask(f, x, y, s, r, kind, o=.4, tw=1., lo=0., lit=0., look=0., own=0.):
    """One face of the choir. x, y, s, r: where, how big, its turn; o: how much it sings; tw: how much of it is seen (0 edge on); lit: light behind its eyes."""
    c, n = math.cos(r), math.sin(r); tw = tw if abs(tw) > .16 else math.copysign(.16, tw or 1); C = FACE[kind]; K = lambda *L: [(x + (q[0] * tw * c - q[1] * n) * s, y + (q[0] * tw * n + q[1] * c) * s) + tuple(q[2:]) for q in L]; w = max(.55, .62 * s)
    if kind == 'ira':
        for g in (-1, 1): f.limb(K((6 * g, -8), (10 * g, -13), (9.4 * g, -19)), (3 * s, 2.2 * s, .6), BONE, lo + .02, n=20)
    if kind == 'miedo':
        for a, h in ((-5, -18), (-1.8, -20), (1.8, -19.4), (5, -17.6)): f.limb(K((a * .8, -12), (a * 1.2, h)), (1.4 * s, .5), PALE, lo - .1, n=12)
    if kind == 'risa':
        for g in (-1, 1): f.limb(K((6 * g, -8), (12 * g, -12), (14.6 * g, -7)), (3 * s, 2.4 * s, 1.3 * s), RED if g < 0 else SILK, lo + .06, n=20); q = K((15 * g, -5.4))[0]; f.orb(q[0], q[1], 1.7 * s, 1.7 * s, GOLD, .2)
    S = dict(ira=((-9.4, -10, 1), (-4, -8.4), (0, -9), (4, -8.4), (9.4, -10, 1), (11, -2), (8.6, 7), (4.4, 12.4), (-4.4, 12.4), (-8.6, 7), (-11, -2)), pena=((0, -12), (7.6, -8.6), (9, 1), (9, 9), (5, 13.4), (0, 11.6), (-5, 13.4), (-9, 9), (-9, 1), (-7.6, -8.6)), risa=((0, -10.6), (8.6, -8), (11.4, 0), (8.4, 9), (0, 13), (-8.4, 9), (-11.4, 0), (-8.6, -8)), miedo=((0, -14), (6.4, -10.6), (7.8, -2), (6, 8), (0, 14.6), (-6, 8), (-7.8, -2), (-6.4, -10.6)), cara=((0, -13), (7.6, -9.4), (9.4, -.6), (6.8, 7.4), (0, 13), (-6.8, 7.4), (-9.4, -.6), (-7.6, -9.4)))[kind]
    m = f.form(K(*S), C, 4.6 * s, .12 + lo); l = look; dk = lambda *L: f.flat(ring(K(*L)) & m, HOLE[0]); E = []
    if kind == 'ira':
        for g in (-1, 1): dk((1.8 * g + l, -.6), (4 * g + l, -4), (8.4 * g + l, -5.4), (7 * g + l, .4), (4 * g + l, 1.4)); E.append((4.8 * g + l, -1.6)); f.stroke(K((1. * g + l, -2.6), (4 * g + l, -5.8), (9.4 * g, -8)), C[0], 1.15 * s, inside=m)
        for g in (-1, 1): f.stroke(K((2 * g + l, 3.2), (6 * g + l, 5), (7 * g + l, 9)), C[1], w, inside=m)
        dk((-5.4 + l, 5.6), (0 + l, 4.2), (5.4 + l, 5.6), (6 + l, 8 + 2.4 * o), (0 + l, 7.4 + 3.4 * o), (-6 + l, 8 + 2.4 * o)); f.teeth(K((-5 + l, 5.4))[0], K((5 + l, 5.4))[0], 5, 2.3 * s, BONE, .95); f.stroke(K((l - 1.6, 1.6), (l, 2.4), (l + 1.6, 1.6)), C[0], w, inside=m)
    if kind == 'pena':
        for g in (-1, 1): dk((1.8 * g + l, -3.6), (5 * g + l, -3.4), (8 * g + l, .6), (5.4 * g + l, 1.4), (2.6 * g + l, -.4)); E.append((4.8 * g + l, -1.2)); f.stroke(K((1.6 * g + l, -7.4), (5 * g + l, -6.6), (8.4 * g + l, -3.4)), C[0], w, inside=m)
        dk((-4.4 + l, 10), (-3 + l, 6.8), (0 + l, 5.4), (3 + l, 6.8), (4.4 + l, 10), (2.4 + l, 9.2 + 1.6 * o), (0 + l, 8 + 3 * o), (-2.4 + l, 9.2 + 1.6 * o)); f.stroke(K((l, -3), (l - 1, 2.4), (l + .8, 3)), C[1], w, inside=m); f.stroke(K((-5.6 + l, 2.4), (-6 + l, 7)), C[3], .9 * s, inside=m)
    if kind == 'risa':
        for g in (-1, 1): dk((1.6 * g + l, .4), (3 * g + l, -3.6), (6 * g + l, -4), (8.6 * g + l, -.6), (6.4 * g + l, -1.8), (4 * g + l, -1.6)); E.append((5 * g + l, -2.8)); q = K((7.4 * g + l, 2.4))[0]; f.flat((np.hypot(X - q[0], Y - q[1]) < 1.7 * s) & m, C[1])
        dk((-8.2 + l * .5, 2.4), (-4 + l, 4.4), (0 + l, 4.8), (4 + l, 4.4), (8.2 + l * .5, 2.4), (6 + l, 7 + 1.6 * o), (0 + l, 8.4 + 3.2 * o), (-6 + l, 7 + 1.6 * o)); f.teeth(K((-6.4 + l, 3.8))[0], K((6.4 + l, 3.8))[0], 6, 2. * s, BONE, .95, 1., -1. * s); f.stroke(K((l - 1.2, 1.6), (l, 2.6), (l + 1.2, 1.6)), C[1], w, inside=m)
    if kind == 'miedo':
        for g in (-1, 1): q = K((3.6 * g + l, -4))[0]; f.flat((np.hypot((X - q[0]) / max(.4, abs(tw)), Y - q[1]) < 2.7 * s) & m, HOLE[0]); E.append((3.6 * g + l, -4)); f.stroke(K((1.4 * g + l, -10), (4 * g + l, -9.6), (6 * g + l, -7.8)), C[0], w, inside=m); f.stroke(K((5 * g + l, 1), (4 * g + l, 6)), C[1], w, inside=m)
        q = K((l, 6.6))[0]; f.flat((np.hypot((X - q[0]) / (1.8 * s * max(.3, abs(tw))), (Y - q[1]) / ((1.8 + 3.2 * o) * s)) < 1) & m, HOLE[0])
    if kind == 'cara':
        for g in (-1, 1): dk((1.6 * g + l, -1.4), (4.2 * g + l, -4.2), (8 * g + l * .7, -3.6), (6.6 * g + l, -.8), (4 * g + l, -.2)); E.append((4.8 * g + l, -2.2)); f.stroke(K((1.8 * g + l, -6.4), (5 * g + l, -9.2), (8 * g + l * .5, -6.8)), HOLE[1], w, inside=m)
        f.flat(poly(K((-6.4 + l, 1.2), (-5 + l, -.4), (-3.6 + l, 1.2), (-5 + l, 5.4))) & m, SILK[2]); f.stroke(K((l + .6, -3), (l - 1.8, 2.4), (l + .2, 3)), C[1], w, inside=m)
        if o < .16: f.flat(ring(K((-3 + l, 6.6), (-1 + l, 5.6), (l, 6), (1 + l, 5.6), (3 + l, 6.6), (l, 8.8))) & m, RED[1]); f.stroke(K((-3.4 + l, 6.8), (l, 7), (3.4 + l, 6.2)), RED[0], .5, inside=m)
        else: f.flat(ring(K((-2.8 - o + l, 6.6), (-1 + l, 5), (1 + l, 5), (2.8 + o + l, 6.6), (l, 8.8 + 3 * o))) & m, RED[1]); dk((-1.6 - o + l, 6.6), (l, 6), (1.6 + o + l, 6.6), (l, 7.4 + 3 * o))
    if lit > .04 and abs(tw) > .3:
        for a, b in E: q = K((a, b))[0]; f.glow(np.clip(1.25 - np.hypot(X - q[0] + .5 * own, Y - q[1]) / (1.35 * s), 0, 1) * lit * m, LIGHT)
    return m
#  x, y: all of him; b, r: the middle of the body and its turn; neck: two points from the chest up; head: place, turn; kind, tw, o: the face he wears, how much of it is seen, how open; fan: angle of its first and last feather (0 straight up, + to the back), its length; who: the choir from left to right, back row and front row
BASE = dict(x=0., b=(0., -41.), r=0., neck=((-27., -60.), (-31., -73.)), head=(-45., -86., -.08), kind='cara', tw=1., o=0., look=-1.6, lit=.9, fan=(-.60, 1.66, 84.), ctr=None, front=0, bs=(1., 1.), who=(('ira', 'risa', 'pena', 'miedo', 'ira'), ('pena', 'miedo', 'risa', 'cara')), sing=(.5, .2, .7, .9, .1, .3, 1., .6, .3), glow_=0., lag=0., e=(-20., -36.), h=(-46., -50.), ba=2.5, k1=(4., -15.), f1=(-7., 0.), k2=(15., -16.), f2=(9., 0.), t=0., crest=0., loose=(), bare=0)
def figure(**kw):
    p = dict(BASE); p.update(kw); f = Fig(); ox = CX + p['x']; G = lambda q: (ox + q[0], min(GROUND + .4, GROUND + q[1])) + tuple(q[2:]); P = lambda *L: [G(q) for q in L]; bx, by = p['b']; t0 = about((0, -41), p['r'], (bx, by + 41)); kx, ky = p['bs']; tn = lambda q: t0((q[0] * kx, -41 + (q[1] + 41) * ky)); B = lambda *L: P(*[tn(q) for q in L]); lag = p['lag']
    # the tail: one great fan with its feathers in two rows, and at the end of each, where peacocks have an eye, a face
    def tail():
        a0, a1, L_ = p['fan']; cx, cy = G(p['ctr'] or tn((7, -45))); d = np.hypot(X - cx, Y - cy); wv = lag * .10 * np.clip(d / 80, 0, 1.3) ** 2; an = np.arctan2(X - cx, cy - Y) - wv; an = (an - (a0 + a1) / 2 + math.pi) % tau - math.pi + (a0 + a1) / 2
        for row, n, Lr, lo in ((0, 5, L_, 0.), (1, 4, L_ * .66, .10)):
            A0, A1 = (a0, a1) if row == 0 else (a0 + (a1 - a0) * .07, a1 - (a1 - a0) * .07); W_ = (A1 - A0) / n; u = (an - A0) / W_; j = np.floor(u); q = u - j; tip = Lr * (.87 + .13 * np.sqrt(np.clip(1 - (2 * q - 1) ** 2, 0, 1))); m = (u > 0) & (u < n) & (d < tip) & (d > 4) & (Y < GROUND + .3)
            barb = np.sin(d * 1.15 - np.abs(q - .5) * 9.); v = .26 + lo + .30 * (d / Lr) ** 2 + .13 * barb * (np.abs(q - .5) > .06) - .16 * (q > .5) - .22 * (np.minimum(q, 1 - q) < .05) - .10 * np.clip(an, 0, 2); f.part(m, PLUME, v, line=PLUME[0]); f.flat(m & (np.abs(q - .5) * W_ * d < .7), GOLD[1] if row else PLUME[3])
            for i in range(n):
                a = A0 + W_ * (i + .5); R = Lr * .80; a += lag * .10 * min(1.3, R / 80) ** 2; x, y = cx + math.sin(a) * R, cy - math.cos(a) * R; z = .92 if row == 0 else .74; z *= min(1.12, max(.45, W_ / .43)) if row == 0 else min(1.1, max(.45, W_ / .46)); ro = a * .55; ca, sa = math.cos(a), math.sin(a); U, V = (X - x) * ca + (Y - y) * sa, -(X - x) * sa + (Y - y) * ca
                f.part((np.hypot(U / (14.4 * z), V / (17 * z)) < 1) & (Y < GROUND + .3), GOLD, .52 - .2 * (U > 0) + .2 * (V < -8 * z)); e = np.hypot(U / (12.4 * z), V / (15 * z)) < 1; f.flat(e & (Y < GROUND + .3), PLUME[4]); f.flat((np.hypot(U / (11.2 * z), V / (13.6 * z)) < 1) & (Y < GROUND + .3), SILK[0])
                k = i + 5 * row
                if p['who'][row][i]: mask(f, x, y, z * .86, ro, p['who'][row][i], p['sing'][k], 1., -.05 - .05 * (a > 1.), p['glow_'])
    if not p['front']: tail()
    def leg(h, k, q, lo):
        A = B(h)[0]; K_ = G(k); F = G(q); m, u, dd = f.limb([A, K_, (F[0], F[1] - 5)], (5.6, 3.2, 2.2), BONE, lo, n=40); g = m & (np.floor(u * 9) % 2 == 0); f.ink(g, SILK, .55 + lo); x, y = F
        for a, b in ((-13, 0), (-9, 2.), (7, 0)): f.limb([(x, y - 4), (x + a * .5, y - 4.4 + b * .4), (x + a, y - 1.2)], (2., 1.7, .9), GOLD, lo + .06 - .1 * (b > 0), n=16); f.slab([(x + a * .84, y - 2.4), (x + a * .92, y + .4), (x + a * 1.36, y + .6)], HOLE, .9)
        f.orb(x, y - 4.6, 2.6, 2.4, GOLD, lo + .1)
    leg((9, -30), p['k2'], p['f2'], -.16)
    # body: a plump chest in harlequin silk
    m = ring(B((-13, -59), (-24, -52), (-27, -42), (-22, -31), (-8, -25), (8, -26), (20, -33), (23, -42), (14, -52), (0, -59))); c, n = math.cos(p['r']), math.sin(p['r']); U, V = ((X - ox - bx) * c + (Y - GROUND - by) * n) / kx, (-(X - ox - bx) * n + (Y - GROUND - by) * c) / ky; q = U + .012 * V * V; v = relief(m, 13) + .05; f.part(m, SILK, v); i1, i2 = np.floor(q / 9 + V / 13 + .2), np.floor(q / 9 - V / 13 + .2); g = m & ((i1 + i2) % 2 == 0); f.ink(g, PLUME, v * .8 + .20)
    e = m & ((np.abs((q / 9 + V / 13 + .2) % 1 - .5) > .455) | (np.abs((q / 9 - V / 13 + .2) % 1 - .5) > .455)); f.flat(e, GOLD[1]); f.ink(e & (v > .62), GOLD, .6)
    leg((-3, -29), p['k1'], p['f1'], .06)
    # neck, ruff, ribbon, head
    N = [B((-16, -50))[0]] + P(*p['neck']); H_ = G(p['head'][:2]); hr = p['head'][2]; N.append((H_[0] + 7, H_[1] + 6)); f.limb(N, (8.4, 6.4, 5.4, 6.), SILK, .02, lambda u, dd: .16 * np.sin(u * 60 + np.abs(dd) * 2.6) * (dd < .85), n=70)
    rc = curve(N, .20); r2 = curve(N, .42)
    up = (r2[0] - rc[0], r2[1] - rc[1]); ul = math.hypot(*up) or 1; up = (up[0] / ul, up[1] / ul); sx, sy = -up[1], up[0]
    for lay_, wd, dp in ((0, 14.6, -1.5), (1, 12.4, 3.2)):         # the ruff: two rows of pleats across the neck
        for k in range(9):
            w = (k - 4) / 4; z = math.sqrt(max(0, 1 - w * w)); x, y = rc[0] + sx * w * wd - up[0] * (z * 3.4 - dp), rc[1] + sy * w * wd - up[1] * (z * 3.4 - dp); f.orb(x, y, 2.5, 4.4, BONE, .10 - .16 * (k % 2) - .10 * max(0, w * (1 if sx > 0 else -1)), math.atan2(up[1], up[0]) + math.pi / 2 + w * .5)
    hx_, hy_ = H_; T = about((0, 0), hr); Q = lambda *L: [(hx_ + T(q)[0], hy_ + T(q)[1]) + tuple(q[2:]) for q in L]; cr = p['crest'] + lag * .5
    for a, b, k in ((-6, 21, -.25), (0, 24, 0.), (6, 20, .3)): A = Q((1, -10), (1 + a * .5 + cr, -14 - b * .3), (1 + a + 3 * cr, -9 - b + abs(cr))); f.limb(A, (1.6, 1.2, .9), GOLD, 0, n=20); x, y = A[-1]; f.orb(x, y, 3., 4., PLUME, .22, k + hr); f.orb(x, y - .3, 1.4, 1.9, SUN, .1, k + hr)
    f.orb(*Q((5, -1))[0], 12.4, 14.4, SILK, -.06, hr)
    for a in (0, 1): w = lag * 4 + 2 * math.sin(tau * (p['t'] - .3 - a * .2)); f.limb(Q((13, 0), (18 + w * .3 - 2 * a, 6 + 2 * a), (18 + w - 5 * a, 15 + 4 * a)), (1.6, 2.1, 1.3), RED, -.08 * a, n=26)
    if p['bare']:                                                 # his own face, at last: hardly anything, and very embarrassed
        m = f.orb(*Q((-1, 0))[0], 11.4, 12.4, BONE, .1, hr)[0]
        for x in (-6.4, .4): q = Q((x, -1))[0]; f.flat(np.hypot(X - q[0], Y - q[1]) < 1.3, HOLE[0]); q = Q((x * 1.35 + .4, 3))[0]; f.flat((np.hypot((X - q[0]) / 2.4, Y - q[1]) < 1.1) & m, RED[3])
        f.stroke(Q((-4.6, 5), (-3, 4.4), (-1.4, 5)), HOLE[0], .55)
    else: mask(f, *Q((-2.6, .4))[0], 1.36, hr, p['kind'], p['o'], p['tw'], .06, p['lit'], p['look'], 1.)
    # the wing that conducts: a sleeve of feathers, three of them for fingers
    s0, E_, W2 = B((-6, -51))[0], G(p['e']), G(p['h']); a = math.atan2(W2[1] - E_[1], W2[0] - E_[0]); nx, ny = -math.sin(a), math.cos(a)
    if ny < 0: nx, ny = -nx, -ny
    f.limb([s0, E_, W2], (7., 5.4, 3.4), PLUME, .0, lambda u, dd: .16 * np.sin(u * 44 - np.abs(dd) * 3), n=50)
    for k in range(6): u = .30 + k * .12; q = curve([s0, E_, W2], u); l = 15 - 1.4 * k; ba = a + 1.9 - .16 * k if ny > 0 else a - 1.9; f.form([(q[0] - math.cos(a) * 3.4, q[1] - math.sin(a) * 3.4), (q[0] + math.cos(a) * 3.4, q[1] + math.sin(a) * 3.4), (q[0] + nx * l * .6 - math.cos(a) * 1, q[1] + ny * l * .6 - math.sin(a)), (q[0] + nx * l - math.cos(a) * (5 + lag * 2), q[1] + ny * l - math.sin(a) * 5, 1), (q[0] + nx * l * .5 - math.cos(a) * 6, q[1] + ny * l * .5 - math.sin(a) * 6)], PLUME, 3, -.08 + .10 * (k % 2)); f.stroke([(q[0], q[1]), (q[0] + nx * l * .5 - math.cos(a) * 2, q[1] + ny * l * .5 - math.sin(a) * 2), (q[0] + nx * l * .86 - math.cos(a) * 4, q[1] + ny * l * .86 - math.sin(a) * 4)], PLUME[4], .5)
    b = p['ba']; x, y = W2; f.limb([(x - math.cos(b) * 5, y + math.sin(b) * 5), (x + math.cos(b) * 22, y - math.sin(b) * 22)], (1.5, .8), BONE, .5, n=24, line=HOLE[0]); f.orb(x - math.cos(b) * 5.6, y + math.sin(b) * 5.6, 2., 2., GOLD, .2)
    for k in (-.8, -.1, .6): f.limb([(x, y), (x + math.cos(a + k) * 4.4, y + math.sin(a + k) * 4.4), (x + math.cos(a + k * .3) * 7.6, y + math.sin(a + k * .3) * 7.6)], (2.2, 1.8, .8), PLUME, .16, n=14)
    if p['front']: tail()
    for x, y, z, r, kd, o in p['loose']: mask(f, CX + x, min(GROUND - 4, GROUND + y), z, r, kd, o, 1., .04, .9 * (o > .8))
    f.p = p; return f
ALL = lambda k: ((k,) * 5, (k,) * 4)
def voices(t, k=1.): return tuple(max(0., min(1., .45 + .6 * math.sin(tau * (2 * t - j * .137)))) * k for j in range(9))
FLIP = {12: ('cara', .55), 13: ('ira', .2), 14: ('ira', .7), 15: ('ira', 1.), 16: ('ira', 1.), 17: ('ira', 1.), 18: ('ira', .55), 19: ('cara', .2), 20: ('cara', .7)}
def idle(i):                                                       # he beats time; for half a bar the face turns round, and it was not that one underneath
    t, b, l, l2, l3 = sway(i); w = lambda k, a: a * math.sin(tau * (2 * t - k)); kd, tw = FLIP.get(i, ('cara', 1.))
    return figure(t=t, b=(.5 * l, -41 - .9 * b), r=.012 * l2, bs=(1 + .012 * b, 1 + .02 * b), neck=((-27 + .4 * l, -60 - 1. * b), (-31 + .9 * l2, -73 - 1.2 * b)), head=(-45 + 1.2 * l2, -86 - 1.4 * b, -.08 + .05 * l2), kind=kd, tw=tw, o=.5 if kd == 'ira' else 0, lit=(.9 + .25 * (kd == 'ira')) * {4: .5, 5: 0, 6: .5}.get(i, 1.), fan=(-.60 - .03 * b, 1.66 + .03 * b, 84 + .8 * b), lag=.55 * l3, sing=voices(t), e=(-20 + w(.1, .7), -36 - w(.1, .8)), h=(-46 + w(.18, 3.2), -50 - w(.18, 4.6)), ba=2.5 + w(.3, .28), crest=.6 * l3)
AT = steps(BASE, None, dict(t=.1, b=(4, -38), r=.07, neck=((-20, -58), (-19, -73)), head=(-31, -83, .08), tw=.35, fan=(-.35, 1.7, 82.), lag=-.5, e=(-17, -33), h=(-37, -39), ba=2.0, k1=(3, -13), k2=(16, -14)), dict(t=.2, b=(10, -35), r=.18, neck=((-9, -58), (-3, -72)), head=(-13, -82, .26), kind='ira', tw=.8, lit=1.1, o=.25, fan=(.15, 1.75, 84.), lag=-1., e=(-12, -38), h=(-28, -52), ba=1.5, k1=(4, -11), k2=(18, -12), crest=-1.), dict(t=.3, b=(16, -31), r=.30, neck=((4, -56), (14, -69)), head=(4, -78, .46), tw=1., lit=1.3, o=.55, fan=(.62, 1.85, 88.), lag=-1.4, e=(-4, -38), h=(-24, -49), ba=2.2, k1=(6, -9), k2=(20, -10), crest=-2.),
    dict(t=.4, b=(-15, -45), r=-.18, bs=(1.08, .94), neck=((-45, -62), (-60, -72)), head=(-78, -73, -.55), lit=.2, o=.8, fan=(.75, 1.75, 92.), lag=-1.8, e=(-14, -62), h=(2, -78), ba=.4, k1=(-28, -24), f1=(-42, -8), k2=(14, -22), f2=(25, 0), crest=3.), dict(t=.5, b=(-33, -38), r=-.30, bs=(1.06, .95), neck=((-63, -50), (-80, -53)), head=(-101, -43, -1.0), lit=0., o=1., fan=(.10, 1.72, 90.), lag=1.6, e=(-24, -58), h=(-4, -72), ba=.6, k1=(-42, -17), f1=(-56, 0), k2=(0, -17), f2=(7, 0), crest=-2.5), dict(t=.6, head=(-97, -45, -.88), neck=((-61, -52), (-77, -56)), o=.7, fan=(-.35, 1.7, 88.), lag=.9, h=(-6, -68), crest=1.),
    dict(t=.7, b=(-19, -40), r=-.12, bs=(1., 1.), neck=((-47, -59), (-54, -72)), head=(-71, -78, -.3), tw=.5, o=.1, lit=.8, fan=(-.55, 1.66, 86.), lag=-.6, e=(-32, -42), h=(-50, -40), ba=2.2, k1=(-22, -15), f1=(-32, 0), k2=(2, -15), f2=(3, 0), crest=1.), dict(t=.82, b=(-7, -40), r=-.03, neck=((-35, -60), (-39, -73)), head=(-54, -84, -.14), kind='cara', tw=.45, o=0., lit=.9, fan=(-.6, 1.66, 84.), lag=-.3, e=(-26, -36), h=(-50, -46), k1=(-4, -15), f1=(-16, -3), k2=(11, -16), f2=(7, 0), crest=.4), dict(t=.94, b=(-1, -41), r=0., neck=BASE['neck'], head=(-46, -86, -.09), tw=1., lag=-.1, e=BASE['e'], h=(-46, -49), ba=2.5, k1=BASE['k1'], f1=BASE['f1'], k2=BASE['k2'], f2=BASE['f2'], crest=0.))
def trail(f, *a):                                                  # what the blow leaves in the air, always behind him
    old = f.lit.copy(), f.light.copy(); sweep(f, *a, 1., LIGHT); q = f.solid; f.lit[q] = old[0][q]; f.light[q] = old[1][q]
def attack(i):
    if i == 0: return idle(0)
    f = figure(**{**AT[i], 'sing': voices(i * .07) if i < 3 or i > 6 else (1.,) * 9, 'glow_': .8 if i in (4, 5) else 0})
    if i == 4: trail(f, CX - 26, GROUND - 24, 70, 5.5, 3.75, 17); dust(f, CX + 24, GROUND - 1, 5, 14, .7, 3)
    if i == 5: f.glow(blast(CX - 117, GROUND - 35, 24, 1.1, 4) * (~f.solid), LIGHT); trail(f, CX - 56, GROUND - 34, 66, 4.9, 3.3, 14); dust(f, CX - 60, GROUND - 1, 7, 20, .9, 5)
    if i == 6: f.glow(blast(CX - 117, GROUND - 37, 26, .5, 5) * (~f.solid), LIGHT); dust(f, CX - 60, GROUND - 2, 7, 26, .6, 5)
    return f
FEAR = ALL('miedo')
CT = steps(BASE, None, dict(t=.08, b=(3, -43), r=.05, neck=((-22, -62), (-23, -77)), head=(-36, -91, .06), tw=.4, fan=(-.8, 1.5, 86.), lag=.6, e=(-20, -44), h=(-36, -58), ba=2.), dict(t=.16, b=(7, -45), r=.10, neck=((-14, -66), (-12, -82)), head=(-24, -97, .14), kind='miedo', tw=1., o=1., lit=1.2, look=-1., fan=(-1.0, 1.25, 88.), lag=1.2, e=(-26, -48), h=(-34, -66), ba=.9, k1=(5, -17), k2=(16, -18), f1=(-5, 0), crest=-1.), dict(t=.24, b=(9, -33), r=.02, neck=((-10, -52), (-10, -64)), head=(-20, -76, .05), o=.6, fan=(-.95, .85, 88.), lag=2.2, who=FEAR, e=(-18, -28), h=(-28, -44), ba=1.4, k1=(6, -11), k2=(18, -12), crest=1.),
    dict(t=.32, b=(12, -29), head=(-12, -68, .02), neck=((-6, -48), (-4, -58)), front=1, ctr=(2, -12), fan=(-1.25, .7, 88.), lag=-1.6, glow_=.6, e=(-6, -28), h=(-10, -40)), dict(t=.40, ctr=(-6, -9), fan=(-1.45, 1.05, 90.), lag=.8, glow_=1.3), dict(t=.48, fan=(-1.38, 1.02, 89.), lag=-.2, glow_=1.1, b=(10, -36), neck=((-6, -60), (-4, -76)), head=(-4, -92, .08)), dict(t=.56, fan=(-1.40, 1.04, 89.), lag=.1, b=(9, -42), neck=((-6, -72), (-4, -90)), head=(-8, -108, -.05), look=-1.8), dict(t=.64, fan=(-1.36, 1.0, 88.), glow_=1., head=(-6, -106, .12), look=1.4, lag=-.2),
    dict(t=.74, front=0, ctr=(7, -34), fan=(-1.15, 1.3, 86.), lag=-1.4, b=(6, -36), neck=((-17, -58), (-18, -72)), head=(-28, -84, .06), look=-1.6, tw=.5, o=.3, who=BASE['who'], glow_=.2, e=(-18, -32), h=(-38, -40), ba=2.2, k1=BASE['k1'], k2=BASE['k2'], f1=BASE['f1'], crest=1.), dict(t=.86, ctr=None, fan=(-.7, 1.6, 84.), lag=-.5, b=(1, -40), r=0., neck=((-26, -59), (-29, -73)), head=(-42, -85, -.05), kind='cara', tw=.6, o=0., lit=.9, glow_=0., e=BASE['e'], h=(-45, -48), ba=2.5, crest=.4), None)
def arcs(f, x, y, L, r, k=.8, a=math.pi, half=.9):                 # a voice that can be seen: broken rings going out from the mouth
    d = np.hypot(X - x, Y - y); g = np.abs((np.arctan2(Y - y, X - x) - a + math.pi) % tau - math.pi); hot = np.zeros((H, W))
    for q, w in L: hot = np.maximum(hot, np.clip(1.2 - np.abs(d - q + 3 * noise(g * 9, d * 0 + q, 5)) / w, 0, 1) * np.clip((half - g) * 4, 0, 1) * (noise(g * 7 + q, d * 0 + q * .7, 9) > .26))
    f.glow(hot * k * (~f.solid), r)
def cast(i):
    if i in (0, 11): return idle(0)
    f = figure(**{**CT[i], 'sing': (1.,) * 9 if 2 < i < 9 else voices(i * .06)})
    if 4 <= i <= 8: arcs(f, CX - 4, GROUND - 16, ((99 + 3 * (i % 2), 2.6), (110 + 4 * (i % 2), 1.6)), SONG, (.7, 1., .9, .8, .5)[i - 4], -math.pi / 2 - .15, 1.35)
    return f
LAUGH = ALL('risa')
HV = steps(BASE, None, dict(t=.06, b=(3, -39), r=.05, neck=((-22, -58), (-24, -72)), head=(-37, -83, 0.), tw=.35, lag=-.4, e=(-18, -34), h=(-40, -42), ba=2.2, k1=(3, -13), k2=(16, -14)), dict(t=.12, b=(8, -37), r=.14, bs=(1.06, 1.05), neck=((-13, -61), (-11, -76)), head=(-22, -87, .2), kind='risa', tw=.85, o=0., lit=1., fan=(-.2, 1.72, 82.), lag=-.8, e=(-18, -44), h=(-32, -60), ba=1.7), dict(t=.18, b=(11, -39), r=.22, bs=(1.14, 1.12), neck=((-7, -67), (-1, -82)), head=(-8, -94, .4), tw=1., lit=1.2, fan=(.35, 1.78, 84.), lag=-1.2, e=(-24, -54), h=(-37, -74), ba=1.5, crest=-1.), dict(t=.24, b=(13, -40), r=.28, bs=(1.22, 1.19), neck=((-4, -70), (5, -85)), head=(1, -97, .55), fan=(.72, 1.85, 88.), lag=-1.5, e=(-25, -60), h=(-36, -82), ba=1.4, crest=-2.), dict(t=.28, bs=(1.24, 1.21), head=(3, -96, .6), fan=(.8, 1.86, 88.), h=(-35, -84), ba=1.25),
    dict(t=.34, b=(-10, -47), r=-.12, bs=(1., 1.04), neck=((-38, -68), (-45, -80)), head=(-62, -90, -.25), o=.9, lit=1.6, fan=(-1.15, 1.55, 96.), who=LAUGH, lag=1.2, e=(-34, -56), h=(-58, -58), ba=2.9, k1=(-14, -22), f1=(-26, -8), k2=(12, -22), f2=(16, 0), glow_=.8, crest=2.), dict(t=.40, b=(-22, -49), r=-.2, neck=((-51, -68), (-60, -78)), head=(-77, -84, -.34), o=1., fan=(-1.3, 1.6, 98.), lag=.6, e=(-46, -54), h=(-72, -50), ba=3.1, k1=(-28, -24), f1=(-44, -8), k2=(4, -26), f2=(10, -7), glow_=1.2), dict(t=.46, b=(-28, -39), r=-.24, bs=(1.04, .94), neck=((-57, -54), (-67, -63)), head=(-84, -68, -.36), fan=(-1.35, 1.62, 98.), lag=-.8, e=(-51, -40), h=(-77, -32), ba=3.4, k1=(-36, -14), f1=(-49, 0), k2=(2, -15), f2=(6, 0), glow_=1.4, crest=-2.), dict(t=.52, head=(-81, -73, -.2), neck=((-55, -57), (-64, -67)), b=(-27, -40), lag=.5, h=(-74, -40), ba=3.1, crest=1.), dict(t=.58, head=(-80, -71, -.32), b=(-26, -39), lag=-.4, o=.8, glow_=1., fan=(-1.2, 1.62, 94.), h=(-75, -35)),
    dict(t=.68, b=(-17, -41), r=-.10, bs=(1., 1.), neck=((-45, -60), (-52, -72)), head=(-67, -80, -.16), tw=.5, o=.2, lit=.8, fan=(-.85, 1.64, 86.), who=BASE['who'], glow_=.1, lag=-.8, e=(-34, -40), h=(-58, -44), ba=2.6, k1=(-18, -16), f1=(-30, -4), k2=(4, -16), f2=(6, 0), crest=1.), dict(t=.8, b=(-6, -40), r=-.02, neck=((-34, -60), (-38, -73)), head=(-52, -85, -.1), kind='cara', tw=.5, o=0., lit=.9, fan=(-.65, 1.66, 84.), glow_=0., lag=-.4, e=(-25, -36), h=(-50, -48), k1=(-2, -15), f1=(-14, 0), k2=(12, -16), f2=(8, -2), crest=.4), dict(t=.92, b=(-1, -41), r=0., neck=BASE['neck'], head=(-46, -86, -.09), tw=1., lag=-.1, e=BASE['e'], h=(-46, -49), ba=2.5, k1=BASE['k1'], f1=BASE['f1'], k2=BASE['k2'], f2=BASE['f2'], crest=0.))
THROW = {6: ((-92, -122, .8, -.5), (-100, -92, .9, .4), (-98, -58, .8, -.3), (-86, -30, .7, .6)), 7: ((-116, -116, 1.1, -1.4), (-128, -84, 1.2, 1.2), (-126, -46, 1.1, -1.2), (-112, -23, 1., 1.5)), 8: ((-134, -98, 1.25, -2.2), (-150, -66, 1.4, 1.9), (-148, -40, 1.25, -2.), (-128, -17, 1.1, 2.4))}
def heavy(i):
    if i == 0: return idle(0)
    f = figure(**{**HV[i], 'sing': (1.,) * 9 if 6 <= i <= 10 else voices(i * .06, .4), 'loose': tuple((x, y, z, r * .35, 'risa', 1.) for x, y, z, r in THROW.get(i, ()))}); mx, my = CX + HV[i]['head'][0] - 4, GROUND + HV[i]['head'][1] + 8
    if i == 6: arcs(f, mx, my, ((26, 3.), (38, 2.)), LIGHT, .9)
    if i == 7: arcs(f, mx, my, ((30, 3.4), (46, 3.), (60, 2.)), LIGHT, 1.); dust(f, CX + 10, GROUND - 1, 6, 20, .8, 2)
    if i == 8:
        for k, (x, y, z, _) in enumerate(THROW[8]): f.glow(blast(CX + x - 4, GROUND + y, 22, 1.1, k * 3 + 1) * (~f.solid), LIGHT)
        arcs(f, mx, my, ((36, 3.4), (54, 3.)), LIGHT, .9); dust(f, CX - 40, GROUND - 1, 9, 40, 1.1, 4)
    if i in (9, 10):
        for k, (x, y, z, _) in enumerate(THROW[8]): f.glow(blast(CX + x - 6, GROUND + y, 25 if i == 9 else 22, .55 if i == 9 else .28, k * 3 + i) * (~f.solid), LIGHT)
        arcs(f, mx, my, ((44 + 14 * (i - 9), 3.), (66 + 14 * (i - 9), 2.)), LIGHT, .7 - .25 * (i - 9)); dust(f, CX - 40, GROUND - 2, 9, 46 + 6 * (i - 9), .8 - .3 * (i - 9), 4)
    return f
HT = steps(BASE, dict(t=.1, b=(8, -42), r=.22, neck=((-12, -64), (-10, -80)), head=(-20, -92, .46), o=1., lit=.3, fan=(-.9, 1.5, 86.), lag=1.6, e=(-22, -52), h=(-40, -66), ba=1.9, k1=(2, -17), f1=(-14, -6), k2=(18, -16), f2=(14, 0), crest=-3.), dict(t=.2, b=(14, -41), r=.32, neck=((-3, -64), (1, -80)), head=(-6, -92, .62), kind='pena', o=1., lit=.6, fan=(-1., 1.4, 86.), lag=2.2, e=(-16, -56), h=(-32, -74), ba=1.6, f1=(-10, -9), f2=(18, 0), k2=(22, -16), loose=((-38, -104, 1.2, -.8, 'cara', .6),), crest=-2.), dict(t=.3, b=(12, -38), r=.16, neck=((-8, -60), (-7, -75)), head=(-17, -86, .3), o=.7, lit=.9, fan=(-.7, 1.55, 84.), lag=.2, e=(-14, -40), h=(-32, -52), ba=1.8, f1=(-4, 0), loose=((-58, -78, 1.2, -1.9, 'cara', .6),), crest=2.), dict(t=.45, b=(8, -38), r=.06, neck=((-16, -58), (-17, -72)), head=(-29, -83, .1), o=.4, fan=(-.6, 1.62, 84.), lag=-1., e=(-16, -34), h=(-37, -42), ba=2., f1=(-5, 0), f2=(14, 0), loose=((-70, -20, 1.2, -2.9, 'cara', .3),), crest=1.), dict(t=.6, b=(4, -40), r=.02, neck=((-23, -59), (-26, -73)), head=(-39, -84, -.02), tw=.35, o=.1, lag=-.5, h=(-43, -46), ba=2.3, f2=(11, 0), loose=()), dict(t=.8, b=(1, -41), r=0., neck=BASE['neck'], head=(-44, -86, -.07), kind='cara', tw=.8, o=0., lit=.9, lag=-.2, e=BASE['e'], h=(-46, -49), ba=2.5, k1=BASE['k1'], k2=BASE['k2'], f1=BASE['f1'], f2=BASE['f2'], crest=.3), None)
def hurt(i): return idle(0) if i == 6 else figure(**{**HT[i], 'sing': (1.,) * 9 if i < 3 else voices(i * .1)})
DT = steps(BASE, dict(HT[0]), dict(HT[1]), dict(HT[2], kind='risa', lit=.7, loose=()), dict(t=.3, b=(9, -39), r=.08, neck=((-15, -60), (-16, -75)), head=(-28, -87, .15), kind='miedo', o=1., lit=.9, loose=(), fan=(-.7, 1.6, 84.), lag=-.6, e=(-18, -44), h=(-34, -62), ba=1.2, f1=(-5, 0), f2=(14, 0), crest=1.), dict(t=.36, kind='ira', o=.5, lit=.5, b=(8, -38), head=(-28, -85, .05), h=(-34, -58), fan=(-.55, 1.65, 83.), lag=.4), dict(t=.42, kind='pena', o=.6, lit=.4, b=(8, -36), head=(-29, -81, -.05), neck=((-16, -56), (-17, -70)), h=(-34, -52), fan=(-.35, 1.7, 82.)),
    dict(t=.5, bare=1, b=(8, -35), head=(-28, -78, .02), h=(-38, -40), e=(-20, -32), ba=3.9, fan=(-.1, 1.75, 82.), lag=.2), dict(t=.56, b=(8, -33), head=(-27, -76, .14), fan=(.15, 1.8, 82.), neck=((-15, -52), (-16, -66)), h=(-38, -34), ba=4.3), dict(t=.62, b=(9, -28), k1=(1, -11), k2=(20, -12), head=(-24, -67, -.1), neck=((-13, -46), (-13, -58)), fan=(.5, 1.84, 82.), e=(-19, -30), h=(-38, -34), ba=3.9), dict(t=.7, b=(10, -21), r=-.05, k1=(-3, -8), k2=(24, -8), head=(-20, -52, -.2), neck=((-11, -36), (-10, -45)), fan=(.95, 1.86, 82.), e=(-18, -24), h=(-38, -24), ba=3.6, lag=-.4), dict(t=.76, b=(10, -18), head=(-20, -44, -.3), neck=((-11, -31), (-10, -38)), fan=(1.15, 1.84, 82.), h=(-37, -20), ba=3.5), dict(b=(10, -17), head=(-20, -42, -.32), fan=(1.22, 1.84, 82.)))
def rain(i):                                                       # nine faces and four more come off, one after the other, and end up in a heap
    L, on = [], []
    for k in range(9):
        a = (-.60 + 2.26 * ((k if k < 5 else k - 5) + .5) / (5 if k < 5 else 4)); R = 67 if k < 5 else 44; x0, y0 = 16 + math.sin(a) * R, -44 - math.cos(a) * R; d = i - (4.4 + ((k * 5) % 9) * .5); on.append(d <= 0)
        if d > 0: yf = -7.4 - 3 * (k % 2); y = y0 + 7.5 * d * d; b = max(0., y - yf); x = x0 + (k * 7 % 5 - 2) * 2.2 * min(d, 4); L.append((x, min(y, yf), .80 if k < 5 else .66, (1 if k % 2 else -1) * min(1.35, d * .5), BASE['who'][0 if k < 5 else 1][k if k < 5 else k - 5], .4))
    for k, (kd, s) in enumerate((('cara', 1), ('pena', 2), ('risa', 3), ('miedo', 4), ('ira', 5), ('pena', 6))):
        d = i - s
        if d > 0 and k: L.append((-54 - 8 * k * min(1, d * .5) + 7 * (k % 2) + (k == 3) * 30 * min(1, d * .4), min(-9.6 - 4 * (k % 2), -78 - 8 * d + 10 * d * d), .98, (-1 if k % 2 else 1) * min(1.4, d * .55), kd, .4))
    return tuple(L), (tuple(w if o else None for w, o in zip(BASE['who'][0], on[:5])), tuple(w if o else None for w, o in zip(BASE['who'][1], on[5:])))
def death(i):
    q = DT[min(i, len(DT) - 1)]; L, W_ = rain(min(i, 11)); f = figure(**{**q, 'who': W_, 'loose': (q['loose'] if i < 2 else ()) + L, 'sing': (1.,) * 9 if i < 4 else (.5,) * 9})
    if i in (9, 10): dust(f, CX + 6, GROUND - 1, 8, 34, .8 - .3 * (i - 9), 3)
    f.gone = {11: .10, 12: .27, 13: .47, 14: .68, 15: .90, 16: 9}.get(i, 0); return f
CLIPS = dict(idle=(idle, 24), attack=(attack, 10), heavy=(heavy, 14), cast=(cast, 12), hurt=(hurt, 7), death=(death, 17)); STRIKES = dict(attack=[5], heavy=[8]); VOICE, HEAVY_VOICE, BITS = 'illusionist', 'illusionist_split', PLUME
