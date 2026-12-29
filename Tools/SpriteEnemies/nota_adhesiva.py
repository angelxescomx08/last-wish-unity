"""Pendiente de Ayer: a sticky note that nobody ticked. Its face is what was written on it in a hurry, and it drags behind all the other notes that came before."""
import kit; CANVAS = (308, 172, 178, 146); kit.canvas(*CANVAS)
from kit import *
YELLOW = ramp('5a3418', 'a8701c', 'e2b02c', 'fad84e', 'fff08a', 'fffcd0'); ROSE = ramp('5a1238', 'b83460', 'f4708c', 'ffb4b4'); MINT = ramp('0e4038', '2c8a62', '74cc84', 'c8f0ac'); PEACH = ramp('5c1c18', 'c24c24', 'f88c3c', 'ffc886'); SKY = ramp('162a5c', '3468b0', '6cb0e4', 'bce6f4'); PEN = ramp('141a4c', '2c3a9c'); MARK = ramp('8a1024', 'e8283c', 'ff7a70', 'ffe0d4'); GLUE = ramp('7a6a78', 'b8a8a4'); COFFEE = ramp('b07a2c'); CLIP = ramp('3a4460', '96a4c0', 'f0f6fc'); TICKS = ramp('0c5a34', '28b060', '8cf08c', 'f0ffd8')
PALETTE = YELLOW + ROSE + MINT + PEACH + SKY + PEN + MARK[:2] + TICKS[1:2] + GLUE + COFFEE + CLIP
SZ = 62.; NG = 150; AA, BB = np.meshgrid((np.arange(NG) + .5) / NG, (np.arange(NG) + .5) / NG); TU, TV = AA * 60., (1 - BB) * 60.                 # the paper: across, and from its lower edge up
#  bend: how the sheet curves from its foot to its glued edge (0 straight up, + forward, over her); turn, twist: where it looks, and how it wrings; roll: how it leans; wave: the air through it; curl: the lower corners; the face: eyes, brow, jaw, look, mode (0 boxes, 1 crossed out, 2 ticked); tail: how its old notes stand; wrap: how many of them it has put on
BASE = dict(x=0., y=0., bend=(-1.15, -.42, .0, .30, .80), turn=.42, twist=0., roll=0., wave=.05, t=0., size=1., eyes=.9, brow=1., jaw=.35, look=(-1.8, .6), mode=0, seed=0, tail=0., lag=0., wrap=0, strike=0., shed=0.)
CB, SB = math.cos(.24), math.sin(.24)
def sheet(f, at, L, bend, turn, twist, roll, wave, t, ramp_, tex=None, curl=(0., 0.), lo=0., n=NG):
    """A sheet of paper in the air: L its side; every point of it goes to its place on the paper of the drawing, the nearest one wins."""
    a, b = (AA, BB) if n == NG else np.meshgrid((np.arange(n) + .5) / n, (np.arange(n) + .5) / n); row = b[:, 0]; ph = np.interp(row, np.linspace(0, 1, len(bend)), bend) + wave * np.sin(tau * (t - row * .9)) * row; F, Z_ = np.cumsum(np.sin(ph)) / n * L, np.cumsum(np.cos(ph)) / n * L; F, Z_ = F[:, None], Z_[:, None]
    ps = turn + twist * (b - .5); w = (a - .5) * L; nx, nf = -np.sin(ps), np.cos(ps); PX, PF = w * np.cos(ps) + nx * F, w * np.sin(ps) + nf * F; PZ = Z_ + 0 * a
    for k, c in enumerate(curl):                                   # a lower corner that rolls up
        d = np.clip((1 - b * 2.4) - (a if k == 0 else 1 - a) * 2.4, 0, 1) if c else 0
        if c: PF = PF + nf * d * d * c * L * .30; PZ = PZ + d ** 1.5 * abs(c) * L * .26; PX = PX + nx * d * d * c * L * .30
    sx, sy, dp = PX, PF * SB - PZ * CB, PF * CB + PZ * SB; c, s = math.cos(roll), math.sin(roll); sx, sy = at[0] + sx * c - sy * s, at[1] + sx * s + sy * c
    sy = sy - max(0, sy.max() - GROUND - .4)
    gx, gy = np.gradient(PX), np.gradient(PF); gz = np.gradient(PZ); N = np.stack([gy[1] * gz[0] - gz[1] * gy[0], gz[1] * gx[0] - gx[1] * gz[0], gx[1] * gy[0] - gy[1] * gx[0]], -1); N /= np.maximum(1e-6, np.linalg.norm(N, axis=-1))[..., None]; N = -N; face = N[..., 1] * CB + N[..., 2] * SB > 0; N = np.where(face[..., None], N, -N)
    v = np.clip(.40 + .50 * (N[..., 0] * LX + N[..., 1] * .62 + N[..., 2] * .52), 0, 1) + lo + .06 * (noise(a * 9, b * 9, 3) - .5); ix, iy = np.floor(sx).astype(int), np.floor(sy).astype(int); ok = (ix > 0) & (ix < W - 1) & (iy > 0) & (iy < H - 1) & (sy < GROUND + .8); o = np.argsort(dp[ok]); ix, iy = ix[ok][o], iy[ok][o]
    m = np.zeros((H, W), bool); V = np.zeros((H, W)); D = np.zeros((H, W)); I = np.full((H, W), -1); m[iy, ix] = True; V[iy, ix] = v[ok][o]; D[iy, ix] = dp[ok][o]; I[iy, ix] = np.where(face, tex if tex is not None else 0, np.where(b > .80, 90, 80))[ok][o]
    f.part(m, ramp_, V, .4); k = m & (I == 90); f.ink(k, GLUE, V + .1, 0)
    for j, c_ in INKS.items(): f.flat(m & (I == j), c_)
    e = np.zeros((H, W), bool); e[:, 1:] |= (np.abs(D[:, 1:] - D[:, :-1]) > 3.2) & m[:, 1:] & m[:, :-1]; e[1:] |= (np.abs(D[1:] - D[:-1]) > 3.2) & m[1:] & m[:-1]; f.flat(e, ramp_[0]); return sx, sy, m
INKS = {1: PEN[1], 2: PEN[0], 3: MARK[1], 4: COFFEE[0], 5: YELLOW[5], 6: MARK[0], 7: TICKS[1], 8: YELLOW[1]}
def writing(p):
    """What is on it. The hand shook: every few frames the same lines come out a little different."""
    T = np.zeros((NG, NG), int); rng = np.random.default_rng(40 + p['seed']); J = lambda q, k=.45: [(x + rng.uniform(-k, k), y + rng.uniform(-k, k)) for x, y in q]
    def pen(q, c, w=.72, k=.45, n=0):
        q = J(q, k); q = [tuple(z) for z in curve(q, np.linspace(0, 1, n))] if n else q; best = np.full((NG, NG), 9e9)
        for (x0, y0), (x1, y1) in zip(q, q[1:]): dx, dy = x1 - x0, y1 - y0; u = np.clip(((TU - x0) * dx + (TV - y0) * dy) / (dx * dx + dy * dy or 1), 0, 1); best = np.minimum(best, np.hypot(TU - x0 - dx * u, TV - y0 - dy * u))
        T[best < w] = c
    r = np.hypot((TU - 46) / 10.5, (TV - 45) / 9.6); T[(np.abs(r - 1) < .08) & (noise(TU * .3, TV * .3, 4) > .28)] = 4; T[(np.abs(r - .82) < .05) & (noise(TU * .3, TV * .3, 9) > .62)] = 4                          # where somebody put the coffee
    pen([(8, 5.5), (13, 4), (16, 6.6), (20, 4), (24, 6.4), (28, 4.4), (34, 5.6)], 1, .7, .5, 24); pen([(7, 9.4), (36, 8.6)], 3, .8)                                                                                      # its title, underlined
    e, b, j, mo = p['eyes'], p['brow'], p['jaw'], p['mode']; lx, ly = p['look']
    for x, y, s, k in ((9., 17., 14., 1), (34., 15.6, 15.5, -1)):  # two boxes to tick: nobody did
        T[(TU > x + .6) & (TU < x + s - .6) & (TV > y + .6) & (TV < y + s - .6)] = 5; h = s * (1 - min(1, e)) * .5; pen([(x, y), (x + s, y - .4), (x + s + .3, y + s), (x - .4, y + s + .2), (x, y - .6)], 1, .95)
        if mo == 1: pen([(x - 1.5, y - 1), (x + s + 1, y + s + 1)], 3, 1.5); pen([(x + s + 1, y - 1.5), (x - 1, y + s + 1.4)], 3, 1.5)
        elif mo == 2: pen([(x + 1.5, y + s * .5), (x + s * .42, y + s - 1.5), (x + s + 3.5, y - 4.5)], 7, 1.7)
        else:
            if e > .15:
                cx, cy = x + s / 2 + lx, y + s / 2 + ly; q = np.hypot((TU - cx) / 1.05, TV - cy); T[(q < 3.9) & (TV > y + 1 + h) & (TV < y + s - 1 - h)] = 2; T[(np.hypot(TU - cx + 1.4, TV - cy + 1.5) < 1.1)] = 5
            else: pen([(x + 1.5, y + s * .5), (x + s * .5, y + s * .64), (x + s - 1.5, y + s * .5)], 1, .9)
            if .15 < e < .8:
                T[(TU > x + .8) & (TU < x + s - .8) & (TV > y + .8) & (TV < y + h + 1)] = 0; pen([(x, y + h + 1), (x + s, y + h + 1)], 1, .8)
        for d in (0, 1.5): pen([(x - 2.4 if k > 0 else x - 1, y - 2.6 - d - (2.4 * b if k > 0 else -1.6 * b)), (x + s * .5, y - 2.8 - d), (x + s + (1 if k > 0 else 3), y - 2.6 - d + (1.6 * b if k > 0 else -2.4 * b))], 1, .85, .6) if mo < 2 else None
    if mo == 2: pen([(17, 39), (22, 45.5), (31, 47), (39, 43.5), (43, 37)], 1, 1., .4, 20)
    else:                                                          # the mouth: something that was crossed out many times, with teeth in it
        y = 42.; o = 2.2 + 9 * j; up = [(12 + 4.1 * k, y + (-1.6 if k % 2 else 1.4) - (.6 if 1 < k < 7 else -1)) for k in range(9)]; dn = [(12 + 4.1 * k, y + (o if 0 < k < 8 else 1.5) + (1.4 if k % 2 else -1.4)) for k in range(9)]
        inside = (np.interp(TU, [q[0] for q in up], [q[1] for q in up]) < TV) & (np.interp(TU, [q[0] for q in dn], [q[1] for q in dn]) > TV) & (TU > 12) & (TU < 44.6)
        if j > .12: T[inside] = 6; T[inside & (((TU + TV * .7) % 4.4) < 1.)] = 3
        pen(up, 1, .95); pen(dn, 1, .95); pen([(9, y + .5), (12, y + .6)], 1, .9); pen([(44.6, y + .8), (48.5, y - 1.2)], 1, .9)
    if p['strike'] > .02: k = p['strike']; [pen([(4, 12 + 16 * n), (4 + 52 * min(1, max(0, k * 3 - n)), 10 + 16 * n)], 3, 1.7) for n in range(3) if k * 3 > n]
    return T
OLD = ((.03, .92, 26, -.95, PEACH), (.97, .95, 27, .80, ROSE), (.30, 1., 25, -.38, MINT), (.72, 1., 28, .28, SKY), (.02, .62, 21, -1.45, SKY), (.98, .62, 23, 1.35, MINT), (.98, .28, 22, 1.80, PEACH))
FRONT = ((.20, .02, -.22), (.76, .0, .20), (.50, -.06, .04), (-.12, .16, -.42), (1.08, .14, .42))
def old(f, k, q, z, r, bend, col, t, lo):                          # one of the notes that came before
    u, v = np.meshgrid(np.arange(44), np.arange(44)); tx = np.zeros((44, 44), int)
    for n in range(3): tx[(np.abs(v - 12 - 8 * n - 1.2 * np.sin(u * (.7 + .1 * k) + n)) < 1.) & (u > 6) & (u < 34 - 6 * ((n + k) % 3))] = 9
    INKS[9] = col[0]; sheet(f, q, z, bend, .30, .3 * (-1) ** k, r, .16, t - .1 * k, col, tx, curl=(.5 * (k % 2), .5 * ((k + 1) % 2)), lo=lo, n=44)
def figure(**kw):
    p = dict(BASE); p.update(kw); f = Fig(); at = (CX + p['x'], GROUND - p['y']); S = SZ * p['size']; t = p['t']
    # first the sheet, to know where it is; its old notes go behind it, like a mane
    sx, sy, _ = sheet(Fig(), at, S, p['bend'], p['turn'], p['twist'], p['roll'], p['wave'], t, YELLOW, None); A = lambda a, b: (sx[int(min(.999, max(0, b)) * NG), int(min(.999, max(0, a)) * NG)] + S * (min(0, a) + max(0, a - 1)), sy[int(min(.999, max(0, b)) * NG), int(min(.999, max(0, a)) * NG)] - S * (min(0, b)))
    late = []
    for k, (a, b, z, r, col) in enumerate(OLD):
        if k < p['wrap']: continue
        q = A(a, b); r = r * (1 + .5 * p['tail']) + p['roll'] + p['lag'] * (.5 + .12 * k) + .07 * math.sin(tau * (t - .12 * k)); e = min(1, max(0, p['shed'] - .22 * k))
        if e > 0: g = e * e; q = (q[0] + (a - .5) * 46 * e + 9 * math.sin(e * 6 + k), q[1] + (GROUND - 1 - q[1]) * g); late.append((k, q, z, r * (1 - e) + .5 * math.sin(e * 7 + k) * (1 - e), (.1 + 1.3 * g, -.05 + 1.5 * g, -.3 + 1.75 * g), col)); continue
        old(f, k, q, z, r, (.1, -.05, -.3 - .3 * p['tail']), col, t, -.12)
    sheet(f, at, S, p['bend'], p['turn'], p['twist'], p['roll'], p['wave'], t, YELLOW, writing(p), curl=(.9, .6))
    # the clip that held it to something important
    if p['shed'] < .5: q = A(.955, .985); g = p['roll'] + .16 + .3 * p['lag']; K = about(q, g); C = lambda *L: [K((q[0] + x, q[1] + y)) for x, y in L]; L_ = C((-2, 5), (-2, -4), (0, -7), (2.4, -4), (2.4, 6), (-.6, 9), (-4.6, 6), (-4.6, -1)); f.stroke([(x + 1, y + .6) for x, y in L_], CLIP[0], .9, None, 60); f.stroke(L_, CLIP[2], .85, None, 60)
    for k in range(min(p['wrap'], 5)): a, b, r = FRONT[k]; old(f, k, A(a, b), OLD[k][2] * 1.02, r + p['roll'] + .05 * math.sin(tau * (t - .2 * k)), (-.2, .05, .22), OLD[k][4], t, .02)
    for q in late: old(f, q[0], q[1], q[2], q[3], q[4], q[5], t, -.04)
    f.p = p; return f
def idle(i):
    t, b, l, l2, l3 = sway(i); R = BASE['bend']                      # it mutters: it goes over the list again and again
    return figure(t=t, seed=i // 3 % 4, bend=tuple(R[k] + (.05 * b, .04 * l, .05 * l, .07 * l2, .10 * l3)[k] for k in range(5)), roll=.022 * l, turn=.42 + .05 * l2, tail=.10 * l3, lag=.05 * l3, y=.8 * max(0, b), jaw=.35 + .22 * math.sin(tau * 3 * t), eyes={9: .5, 10: .1, 11: .55}.get(i, .9), look=(-1.8, .6) if not 15 <= i <= 21 else (-1.4 + .7 * (i - 15), 2.4), brow=1. + .15 * l2)
AT = steps(BASE, None, dict(bend=(-1.2, -.8, -.35, -.10, .2), x=5, eyes=.7, jaw=.15, tail=.4, lag=.2, seed=1, wave=.07, t=.1), dict(bend=(-1.1, -1.0, -.75, -.5, -.3), x=11, roll=.10, eyes=.6, brow=1.3, tail=.75, lag=.35, seed=2, t=.2), dict(bend=(-.7, -.75, -.6, -.5, -.65), x=14, y=6, roll=.20, eyes=1., brow=1.5, jaw=.6, tail=1., lag=-.1, seed=3, t=.3, size=1.03), dict(bend=(.55, .35, .2, .0, -.2), x=-42, y=34, roll=-.42, turn=.55, eyes=1., jaw=1., tail=1.5, lag=1.0, seed=0, wave=.12, t=.45, size=1.05),
    dict(bend=(-.06, .0, .02, .0, -.05), x=-86, y=15, roll=-.10, turn=.16, eyes=1.05, jaw=1., tail=-.15, lag=-.1, seed=1, wave=.0, size=1.14, t=.55, look=(-1.8, 1.)), dict(roll=-.06, x=-85, y=13, jaw=.8, tail=.1, lag=.1, seed=2, size=1.10, wave=.03, t=.62), dict(bend=(.5, .1, -.2, -.35, -.2), x=-58, y=24, roll=.34, turn=.5, tail=.8, lag=-.5, seed=3, size=1.02, jaw=.3, eyes=.8, wave=.12, t=.72), dict(bend=(-1.35, -.8, -.1, .5, 1.1), x=-22, y=0, roll=.06, turn=.42, tail=.5, lag=.4, seed=0, size=1., eyes=.7, wave=.06, t=.84), dict(bend=(-1.1, -.4, .0, .28, .72), x=-5, roll=-.03, tail=0., lag=-.1, seed=1, eyes=.9, look=(-1.8, .6), t=.95))
def scrawl(f, cx, cy, rx, ry, k, w=1.7):                           # a red ring, made in a hurry, twice round
    a = np.linspace(-.6, -.6 + tau * 1.93 * k, 520); r = 1 + .07 * np.sin(a * 1.7 + 1) - .018 * a; hot = np.zeros((H, W))
    for x, y in zip(cx + np.cos(a) * rx * r, cy + np.sin(a) * ry * r): q = box(x - 3, y - 3, x + 3, y + 3); hot[q] = np.maximum(hot[q], np.clip(1.5 - np.hypot(X[q] - x, Y[q] - y) / w, 0, 1))
    f.glow(np.where(hot > .5, .34, 0) * (~f.solid), MARK)
def attack(i):
    f = idle(0) if i == 0 else figure(**AT[i])
    if i == 4: [f.glow(tube([(CX + 16 - 9 * n, GROUND - 82 + 21 * n), (CX - 4 - 9 * n, GROUND - 80 + 20 * n), (CX - 22 - 9 * n, GROUND - 74 + 19 * n)], (.4, 1.5), 24)[0] * .7 * (~f.solid), MARK) for n in range(4)]
    if i == 5: scrawl(f, CX - 86, GROUND - 54, 72, 57, 1.); f.glow(blast(CX - 122, GROUND - 40, 17, 1., 5) * (~f.solid), MARK); dust(f, CX - 86, GROUND - 2, 7, 40, .8, 3)
    if i == 6: scrawl(f, CX - 86, GROUND - 54, 74, 58, 1., 1.2)
    f.lit &= Y < GROUND + 1; f.air &= Y < GROUND + 1; return f
CT = steps(BASE, None, dict(bend=(-1.3, -.8, -.2, .3, .8), eyes=.6, jaw=.1, tail=-.3, seed=1, t=.1), dict(bend=(-1.35, -1.0, -.4, .4, 1.1), eyes=.3, tail=-.6, lag=.3, wrap=1, seed=2, t=.2), dict(wrap=3, eyes=.9, tail=.4, lag=-.2, bend=(-1.2, -.6, -.1, .2, .5), seed=3, t=.3, size=1.03), dict(wrap=5, eyes=1.05, brow=1.4, tail=.7, bend=(-1.0, -.4, -.1, .1, .3), size=1.08, seed=0, t=.4), dict(size=1.05, tail=.4, lag=.1, eyes=.9, seed=1, t=.5), dict(size=1.04, tail=.3, lag=0., seed=2, t=.6), dict(tail=.35, lag=.1, seed=3, t=.7, look=(1.6, 1.)), dict(tail=.3, lag=0., seed=0, t=.8, look=(-1.8, .6)), dict(wrap=2, size=1.01, eyes=.4, tail=0., seed=1, bend=(-1.2, -.6, -.1, .3, .9), t=.88), dict(wrap=0, size=1., eyes=.8, tail=.3, bend=(-1.15, -.4, 0., .3, .75), seed=2, t=.95), None)
def cast(i):
    if i in (0, 11): return idle(0)
    f = figure(**CT[i]); keep = ~f.solid
    if i == 4: f.glow(blast(CX, GROUND - 48, 74, .72, 3, .9) * keep, YELLOW[1:]); f.lit &= Y < GROUND + 1
    if 5 <= i <= 8:
        for n in range(8): a = n * tau / 8 + .3 * i; x, y = CX + math.cos(a) * 66, GROUND - 48 + math.sin(a) * 47; r = 2 + 2.6 * abs(math.sin(i * 1.3 + n * 2)); f.glow(((np.abs(X - .5 - round(x)) < .6) & (np.abs(Y - .5 - round(y)) < r) | (np.abs(Y - .5 - round(y)) < .6) & (np.abs(X - .5 - round(x)) < r)) * .9 * keep, YELLOW[1:])
        f.lit &= Y < GROUND + 1
    return f
HT = steps(BASE, dict(mode=1, bend=(-.5, -.3, -.5, -.9, -1.2), x=8, y=7, roll=.34, jaw=1.1, brow=-1., tail=.9, lag=-.7, seed=1, wave=.12, t=.1), dict(bend=(-.3, -.2, -.6, -1.1, -1.4), x=15, y=11, roll=.50, tail=1.2, lag=-.9, seed=2, t=.2), dict(bend=(-1.2, -.9, -.4, .1, .4), x=12, y=0, roll=.12, jaw=.5, tail=.2, lag=.6, seed=3, t=.35, wave=.08), dict(mode=0, eyes=.4, bend=(-1.3, -.8, .1, .7, 1.2), x=7, roll=-.05, jaw=.1, brow=1.3, tail=-.2, lag=.2, seed=0, t=.5), dict(eyes=.8, bend=(-1.1, -.4, 0., .2, .6), x=3, roll=.02, tail=.2, lag=-.1, seed=1, t=.7), dict(eyes=.9, bend=(-1.15, -.42, .0, .32, .84), x=1, tail=0., lag=0., brow=1., jaw=.3, seed=2, t=.85), None)
def hurt(i): return idle(0) if i == 6 else figure(**HT[i])
DT = steps(BASE, dict(HT[0]), dict(HT[1]), dict(mode=0, eyes=1.1, brow=-.8, jaw=.5, x=8, y=0, roll=.05, bend=(-1.1, -.5, -.1, .1, .3), tail=.2, lag=0., wave=.04, seed=0, t=.3, look=(0., -2.4)), dict(strike=.34, look=(1.6, -1.), seed=1, t=.38), dict(strike=.67, look=(-1.6, 1.), seed=2, t=.46), dict(strike=1., look=(0., 2.4), eyes=.7, seed=3, t=.54), dict(mode=2, bend=(-1.1, -.4, 0., .1, .2), size=1.04, tail=.4, seed=0, t=.62), dict(shed=.5, size=1., tail=.1, seed=1, t=.7), dict(shed=.95, bend=(-1.2, -.9, -.6, -.4, -.2), roll=.05, seed=1, t=.78, wave=.10), dict(shed=1.4, bend=(-1.4, -1.25, -1.05, -.85, -.7), x=2, seed=1, t=.86), dict(shed=1.9, bend=(-1.5, -1.42, -1.32, -1.2, -1.05), x=-4, wave=.12, seed=1, t=.94), dict(shed=2.4, bend=(-1.52, -1.5, -1.46, -1.4, -1.3), x=-8, wave=.08, t=1.02), dict(t=1.1), dict(t=1.18))
def death(i):
    f = figure(**DT[min(i, len(DT) - 1)])
    if i in (6, 7): sparks(f, [(CX + 6 + math.cos(k * .7) * (48 + 6 * (i - 6)), GROUND - 48 + math.sin(k * .7) * (42 + 5 * (i - 6)), 1.2) for k in range(9)], TICKS); f.lit &= Y < GROUND + 1    # done. All of it
    f.gone = {11: .10, 12: .27, 13: .47, 14: .68, 15: .90, 16: 9}.get(i, 0); return f
CLIPS = dict(idle=(idle, 24), attack=(attack, 10), cast=(cast, 12), hurt=(hurt, 7), death=(death, 17)); STRIKES = dict(attack=[5]); VOICE, LIGHT, BITS = 'grimoire', MARK, YELLOW
