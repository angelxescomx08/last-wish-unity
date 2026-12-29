"""Cubo Imposible: twelve painted beams that cannot be joined like that, and are. What is behind goes in front, and in the middle there is an eye that would like an explanation."""
import kit; CANVAS = (300, 176, 176, 150); kit.canvas(*CANVAS)
from kit import *
RED = ramp('2a0716', '6e1424', 'b82c2c', 'ea5f3c', 'ffac74'); BLUE = ramp('0b1440', '1d3b8a', '2f74cc', '5fb4ec', 'b8ecff'); GOLD = ramp('4a240c', '9a5a12', 'dc9a22', 'f8d04a', 'fff4a8'); LEAF = ramp('08241e', '12503a', '26864a', '6cc05a', 'c8f090'); BARE = ramp('3a2c40', '7c6470', 'b8a08e', 'e8d8b4', 'fffbe6'); FLESH = ramp('240a2c', '5a1c54', '94406e', 'cc7488', 'f4b4a8'); BALL = ramp('6a6088', 'b4aec4', 'e8e6ea', 'ffffff'); VOID = ramp('08050f', '1a0f2a')
PALETTE = RED + BLUE + GOLD + LEAF + BARE + FLESH + BALL + VOID
A, B = 31., 5.2                                                    # half an edge, and half the thickness of a beam
#  yaw, pitch, roll: how it is turned; hop: how far its corner is from the floor; ax: how stretched along each of its axes; ram: how far its red ends come out; over: which beams go in front of what they are behind; blue: how blue all of it is; apart: how fallen to pieces; eye, look, spin, big: of the eye
BASE = dict(x=0., hop=0., yaw=1.1, pitch=.5, roll=-.3, ax=(1., 1., 1.), ram=0., over=(5, 1), blue=0., apart=0., eye=.66, look=(-3.2, 1.), spin=0., big=1., eyep=(-.50, -.04, .0), drop=(0., 0.))
def turn(yaw, pitch, roll):
    c, s = math.cos(yaw), math.sin(yaw); a = np.array([[c, 0, s], [0, 1, 0], [-s, 0, c]]); c, s = math.cos(pitch), math.sin(pitch); b = np.array([[1, 0, 0], [0, c, -s], [0, s, c]]); c, s = math.cos(roll), math.sin(roll); return np.array([[c, -s, 0], [s, c, 0], [0, 0, 1]]) @ b @ a
#  the beams: the axis each one follows and the two sides of the cube it is on
BEAMS = [(k, s, t) for k in range(3) for s in (-1, 1) for t in (-1, 1)]
def figure(**kw):
    p = dict(BASE); p.update(kw); f = Fig(); R = turn(p['yaw'], p['pitch'], p['roll']); sx = p['ax']; low = min((R @ np.array([(A * sx[0]) * a - (p['ram'] if a < 0 else 0), A * sx[1] * b, A * sx[2] * c]))[1] for a in (-1, 1) for b in (-1, 1) for c in (-1, 1)); ox, oy = CX + p['x'], GROUND - p['hop'] + low
    near = np.full((H, W), -9e9); real = near.copy(); who = np.full((H, W), -1); lum = np.zeros((H, W)); pl = np.zeros((H, W, 3)); kind = np.zeros((H, W), int); tone = np.zeros((H, W, 2))
    for n, (k, s, t) in enumerate(BEAMS):
        i, j = (k + 1) % 3, (k + 2) % 3; C = np.zeros(3); C[i], C[j] = s * (A - B), t * (A - B); M = R.copy(); sc = p['ax']; C = C * np.array(sc); O = R @ C; h0, h1 = -A * sc[k], A * sc[k]
        if k == 0: h0 -= p['ram']
        if p['apart'] > 0:                                         # each one falls on its own, and ends lying down
            z = min(1, max(0, p['apart'] * 1.5 - .042 * ((n * 5) % 12))); e = z * z; d = R[:, k] if R[0, k] >= 0 else -R[:, k]; flip = 1 if R[0, k] >= 0 else -1; g = ((n * 7) % 12 - 5.5) * .14; d2 = np.array([math.cos(g), (0, .34, -.05, -.42, .12, 0, .55, 0, -.22, .04, 0, -.6)[n], math.sin(g)]); D = d * (1 - e) + d2 * e; D /= np.linalg.norm(D); U = np.cross([0, 0, 1], D) * (1 - e) * .0 + R[:, i] * (1 - e) + np.array([0, 1, 0.]) * e; U -= D * (U @ D); U /= np.linalg.norm(U); V = np.cross(D, U); M = np.zeros((3, 3)); M[:, k] = D * flip; M[:, i] = U; M[:, j] = V * flip if np.linalg.det(R) > 0 else V
            O = O * np.array([1 - .1 * z, 1, 1]) + np.array([(((n * 5) % 12) - 5.5) * 5.6 * z, 6 * math.sin(math.pi * min(1, z * 1.6)) if z < .62 else 0, 0]); O[1] = O[1] * (1 - e) + (low - p['hop'] + B + (0, 12, 1, 14, 9, 0, 17, 0, 10, 8, 0, 16)[n]) * e
        for ax_, sg in ((i, 1), (i, -1), (j, 1), (j, -1), (k, 1), (k, -1)):
            N = M[:, ax_] * sg
            if N[2] < .03: continue
            hw = B; o2 = [q for q in range(3) if q != ax_]; pts = []
            for a, b in ((-1, -1), (1, -1), (1, 1), (-1, 1)):
                q = np.zeros(3); q[ax_] = sg * (hw if ax_ != k else 0)
                if ax_ == k: q[k] = h1 if sg > 0 else h0
                for u, w in ((o2[0], a), (o2[1], b)): q[u] = (h1 if w > 0 else h0) if u == k else w * hw
                pts.append(q)
            Q = [O + M @ q for q in pts]; m = poly([(ox + q[0], oy - q[1]) for q in Q]); z = Q[0][2] - (N[0] * (X - ox - Q[0][0]) + N[1] * (oy - Y - Q[0][1])) / N[2]; dx, dy, dz = X - ox - O[0], oy - Y - O[1], z - O[2]; l = [M[0, q] * dx + M[1, q] * dy + M[2, q] * dz for q in range(3)]
            zz = z + 90 * (np.abs(l[k]) < A * sc[k] * .80) if n in p['over'] else z; real[m] = np.maximum(real, z)[m]; v = m & (zz > near + .06); near[v] = zz[v]; who[v] = n * 3 + ax_ if ax_ != k else 90 + n
            out = (ax_ == i and sg == s) or (ax_ == j and sg == t) or ax_ == k; col = (0 if ax_ == 0 and sg < 0 else 1 if ax_ == 2 and sg > 0 else 2 if ax_ == 1 and sg > 0 else 3) if out else 4 if (n + ax_) % 2 else 3
            kind[v] = np.where((k == 0) & (l[0] < -A * sc[0] + .5) & (p['ram'] > 0), 0, col)[v]; lum[v] = .42 + .50 * max(0, N[0] * LX - N[1] * LY + N[2] * LZ) ** 1.0; tone[v, 0] = l[k][v]; tone[v, 1] = l[o2[0] if o2[0] != k else o2[1]][v]
    body = who >= 0; al, ac = tone[..., 0], tone[..., 1]; f.solid |= body; grain = .13 * (noise(al * .5 + who * 7, ac * .9, 4) - .5)
    for c, r in enumerate((RED, BLUE, GOLD, LEAF, BARE)):
        m = body & (kind == c); r = BLUE if p['blue'] > (.2, .0, .5, .35, .7)[c] else r; f.ink(m, r, lum + grain - .05 + .10 * (ac > B - 2.2) - .06 * (ac < -B + 1.6), .45)
        # what each colour does is carved in it: teeth, bricks, a snake that bothers and leaves that heal
        u, w_, q = np.abs(al) < A - 2 * B - .5, np.abs(ac) < B - 1.4, al % 7
        g = ((ac < 2.6 - np.abs(q - 3.5) * 1.75) & (ac > -2.8), (np.abs(ac) < .55) | ((q < 1.) & (ac < 0)) | ((np.abs(q - 3.5) < .5) & (ac > 0)), np.abs(ac - (np.abs(q - 3.5) - 1.75) * 1.7) < .8, (np.abs(ac) < .5) | (np.abs(np.abs(ac) - (3.5 - q) * .9) < .55) & (q < 3.6), (noise(al * .12 + who, ac * 1.1, 6) > .66))[c if p['blue'] <= (.2, 0, .5, .35, .7)[c] else 1]; g = g & u & w_ & m
        f.ink(g, r, lum - (.30 if c < 4 else .16), 0); f.ink(np.roll(np.roll(g, 1, 0), 1, 1) & m & ~g & u & w_, r, lum + .20, 0) if c < 4 else None
        st = m & (np.hypot(np.abs(al) - (A * 1. - B), ac) < 1.9); f.ink(st, BARE, lum + .26 - .10 * ((Y + X).astype(int) % 2), 0)
        chip = m & (np.abs(ac) > B - 1.9) & (noise(al * .42 + who * 3, ac * .1, 12) > .74); f.ink(chip, BARE, lum + .16, .3)          # the paint is gone where people grabbed it
    line = np.zeros((H, W), bool); line[:, 1:] |= (who[:, 1:] != who[:, :-1]) & body[:, 1:] & body[:, :-1]; line[1:] |= (who[1:] != who[:-1]) & body[1:] & body[:-1]
    for c, r in enumerate((RED, BLUE, GOLD, LEAF, BARE)): f.flat(line & (kind == c), r[0])
    # the eye of the middle: it hangs from nothing, and each quarter of it is one of its faces
    if p['big'] > .05:
        q = R @ (np.array(p['eyep']) * A * np.array(p['ax'])); ex, ey = ox + q[0] + p['drop'][0], oy - q[1] + p['drop'][1]; r = 15.5 * p['big']; ez = q[2] + 200 * (p['apart'] > .2); ey = min(ey, GROUND - r * .98); d = np.hypot(X - ex, Y - ey); front = np.where(d < r, np.sqrt(np.maximum(0, r * r - d * d)), -9e9) + ez > real; m = (d < r) & front; L = relief(d < r, r)
        e = p['eye']; hh = r * (.16 + .84 * e); u = (X - ex) / r; tl = Y > ey - hh * .92 * np.sqrt(np.clip(1 - u * u * .86, 0, 1)); bl = Y < ey + hh * .70 * np.sqrt(np.clip(1 - u * u * .86, 0, 1)); f.part(m, FLESH, L + .06 + .10 * np.sin(np.hypot(X - ex, (Y - ey) * 1.3) * 1.35))
        o = m & tl & bl & (d < r - 1.6); f.ink(o, BALL, L + .16); f.flat(grow(o) & m & ~o, FLESH[0])
        ix, iy = ex + p['look'][0], ey + p['look'][1]; q = np.hypot(X - ix, Y - iy); an = (np.arctan2(Y - iy, X - ix) + p['spin']) % tau; k = (an // (tau / 4)).astype(int); g = o & (q < r * .60); 
        for c, rr in enumerate((RED, BLUE, GOLD, LEAF)): z = g & (k == c); f.glow(np.where(z, .92 - .5 * (q / (r * .6)) ** 2 + .22 * (((an * 16 / tau).astype(int)) % 2), 0), rr)
        f.flat(g & (q > r * .60 - 1.2), VOID[0]); sq = (np.abs(X - ix) < r * .20) & (np.abs(Y - iy) < r * .20 + .5); f.flat(sq & o, VOID[0]); f.flat(o & (np.abs(X - ix + r * .26) < 1.1) & (np.abs(Y - iy + r * .30) < 1.1), BALL[3])
    f.p = p; return f
def walls(f, p, k):                                               # a face that shuts: the gaps between its beams fill with bricks of light
    R = turn(p['yaw'], p['pitch'], p['roll']); sx = p['ax']; I = np.zeros((H, W)); low = min((R @ np.array([A * sx[0] * a, A * sx[1] * b, A * sx[2] * c]))[1] for a in (-1, 1) for b in (-1, 1) for c in (-1, 1)); ox, oy = CX + p['x'], GROUND - p['hop'] + low
    for ax_, sg in ((0, -1), (2, 1), (1, 1)):
        n = R[:, ax_] * sg
        if n[2] < .05: continue
        i, j = (ax_ + 1) % 3, (ax_ + 2) % 3; c = n * A * sx[ax_]; m = np.array([[R[0, i], R[0, j]], [R[1, i], R[1, j]]]); g = np.linalg.inv(m); dx, dy = X - ox - c[0], oy - Y - c[1]; u, v = g[0, 0] * dx + g[0, 1] * dy, g[1, 0] * dx + g[1, 1] * dy; e = A - 2 * B; i_ = (np.abs(u) < e * sx[i]) & (np.abs(v) < e * sx[j]); row = np.floor((v + 60) / 6.); br = ((v + 60) % 6 < 1.1) | ((u + 60 + row % 2 * 5) % 10 < 1.1); I = np.maximum(I, np.where(i_, np.where(br, .95, .34 * CHECK), 0) * k)
    f.glow(I * (~f.solid), BLUE)
def idle(i):
    t, b, l, l2, l3 = sway(i); wrong = 12 <= i <= 17                  # for a moment it is impossible in another way
    return figure(yaw=1.1 + .10 * l, roll=-.3 + .05 * l2, pitch=.5 + .03 * b, over=(5, 1) if not wrong else (4, 11), eye={11: .4, 12: .06, 13: .5, 17: .45, 18: .08, 19: .5}.get(i, .66 + .05 * b) if not 14 <= i <= 16 else .95, look=(-3.2 + (0 if not 13 <= i <= 17 else 2.6), 1. + .6 * l3), spin=tau * t / 1.)
AT = steps(BASE, None, dict(x=4, roll=-.52, yaw=1.0, ax=(.9, 1.02, 1.02), eye=.55, look=(-3.6, .6), spin=.4), dict(x=9, roll=-.78, yaw=.74, ax=(.74, 1.06, 1.06), eye=.45, spin=.9), dict(x=14, roll=-1.0, yaw=.46, pitch=.42, ax=(.58, 1.10, 1.10), eye=.42, spin=1.6, eyep=(.05, .0, .25)), dict(x=-30, hop=15, roll=-.34, yaw=.26, pitch=.36, ax=(1.16, .95, .95), ram=10, eye=1., spin=3., look=(-4, 1), eyep=(.16, .0, .3)),
    dict(x=-42, hop=0, roll=.13, yaw=.20, pitch=.34, ax=(1.06, .97, .97), ram=42, eye=1.1, spin=5., look=(-4, 1.), eyep=(.22, .0, .3)), dict(x=-38, roll=.20, ram=33, ax=(.94, 1.03, 1.03), eye=.6, spin=5.3), dict(x=-26, hop=9, roll=-.10, yaw=.55, pitch=.42, ram=8, ax=(.98, 1., 1.), eye=.5, spin=5.7, look=(-3.8, 1), eyep=(-.15, 0., .2)), dict(x=-11, hop=0, roll=-.42, yaw=.92, pitch=.48, ram=0, ax=(1.02, .98, .98), eye=.6, spin=6., eyep=(-.42, -.04, .05)), dict(x=-3, roll=-.34, yaw=1.05, pitch=.5, ax=(1., 1., 1.), eye=.66, look=(-3.2, 1), spin=6.2, eyep=BASE['eyep']))
def attack(i):
    if i == 0: return idle(0)
    f = figure(**AT[i]); keep = ~f.solid
    if i == 4:                                                     # what the four red ends leave behind
        for n, y in enumerate((-92, -72, -50, -36)): f.glow(np.where((np.abs(Y - GROUND - y) < 1.1) & (X > CX - 22 - 6 * n) & (X < CX + 46 - 7 * n), .75 * (1 - (X - CX + 22) / 74), 0) * keep, FIRE)
    if i in (5, 6):
        R = turn(AT[i]['yaw'], AT[i]['pitch'], AT[i]['roll']); sx = AT[i]['ax']; low = min((R @ np.array([A * sx[0] * a - (AT[i]['ram'] if a < 0 else 0), A * sx[1] * b, A * sx[2] * c]))[1] for a in (-1, 1) for b in (-1, 1) for c in (-1, 1))
        for n, (b, c) in enumerate(((1, 1), (1, -1), (-1, 1), (-1, -1))): q = R @ np.array([-A * sx[0] - AT[i]['ram'], b * (A - B) * sx[1], c * (A - B) * sx[2]]); f.glow(blast(CX + AT[i]['x'] + q[0] - 3, GROUND + low - q[1], (17, 15, 19, 16)[n] - 4 * (i - 5), 1.1 - .5 * (i - 5), 3 + n) * (keep if i == 6 else keep | (X < CX + AT[i]['x'] + q[0] + 1)), FIRE)
        dust(f, CX - 100, GROUND - 1, 7, 24, 1. - .3 * (i - 5), 3)
    f.air &= Y < GROUND + 1; f.lit &= Y < GROUND + 1; return f
CT = steps(BASE, None, dict(eye=.4, roll=-.24, yaw=1.3, ax=(.97, .97, .97), spin=.5), dict(eye=.12, yaw=2.4, roll=-.10, ax=(.92, .92, .92), blue=.22, over=(5,), spin=1.2, hop=3), dict(yaw=3.9, roll=-.02, blue=.4, ax=(.92, .95, .92), hop=6, over=(), eye=.05), dict(yaw=5.5 + .0, roll=0., pitch=.52, blue=.6, hop=2), dict(yaw=.86 + tau, blue=1., hop=0, ax=(1.05, 1., 1.05), eye=1., look=(-2.4, .6), big=1.05), dict(ax=(1., 1.03, 1.), eye=.74, spin=1.5), dict(ax=(1.02, 1., 1.02), eye=.6, spin=1.8), dict(ax=(1., 1., 1.), eye=.7, spin=2.1), dict(yaw=1.5 + tau, roll=-.12, blue=.4, hop=3, eye=.3, big=1., over=(5,), spin=3.), dict(yaw=1.2 + tau, roll=-.26, blue=0., hop=0, eye=.6, over=(5, 1), look=(-3.2, 1), spin=6.), None)
def cast(i):
    if i in (0, 11): return idle(0)
    f = figure(**CT[i])
    if i in (4, 5, 6, 7, 8): walls(f, CT[i], {4: .6, 5: 1.15, 6: 1., 7: .95, 8: .7}[i])
    if i in (5, 6, 7): sparks(f, [(CX + math.cos(k * .7 + i) * (52 + 7 * (k % 3) + 5 * (i - 6)), GROUND - 48 + math.sin(k * .7 + i) * (44 + 5 * (k % 2)), 1.1) for k in range(9)], BLUE)
    return f
HT = steps(BASE, dict(x=7, yaw=1.9, roll=-.62, pitch=.38, eye=1.2, look=(1, -2), hop=4, over=(), spin=1.), dict(x=13, yaw=2.9, roll=-.80, pitch=.30, eye=1.25, look=(4, 0), hop=8, over=(7,), spin=2.4), dict(x=12, yaw=4.2, roll=-.34, pitch=.62, eye=.9, look=(2, 4), hop=0, over=(6, 0), spin=3.8), dict(x=8, yaw=5.6, roll=-.12, pitch=.44, eye=.5, look=(-3, 3), over=(5,), spin=5.), dict(x=4, yaw=1.0 + tau, roll=-.42, pitch=.5, eye=.35, look=(-4, 0), over=(5, 1), spin=5.8), dict(x=1, yaw=1.13 + tau, roll=-.27, eye=.55, look=(-3.4, .8), spin=6.2), None)
def hurt(i): return idle(0) if i == 6 else figure(**HT[i])
DT = steps(BASE, dict(HT[0]), dict(HT[1]), dict(x=11, yaw=1.3, roll=-.25, pitch=.5, eye=1.1, look=(3, -3), hop=0, over=(5, 1, 8), spin=1.), dict(x=10, yaw=1.0, roll=-.36, over=(4, 11, 2), eye=1.2, look=(-3, 4), spin=3.), dict(x=10, yaw=1.1, roll=-.30, over=(), eye=1.3, look=(0, 0), spin=0.), dict(apart=.20, eye=1.25, look=(0, -2)), dict(apart=.42, drop=(-3, 10), look=(1, 3), eye=1.2), dict(apart=.68, drop=(-8, 60), look=(-5, 3), eye=1.1, spin=-1.2), dict(apart=.95, drop=(-20, 90), look=(-6, 1), eye=.8, spin=-2.4), dict(apart=1., drop=(-25, 90), look=(-6, -2), eye=.45, spin=-3.), dict(drop=(-27, 90), eye=.12, spin=-3.2), dict(eye=.03))
def death(i):
    f = figure(**DT[min(i, len(DT) - 1)])
    if i == 4: sparks(f, [(CX + 8 + math.cos(k) * 40, GROUND - 50 + math.sin(k) * 38, 1.2) for k in range(7)], GOLD)      # oh: it did have a solution
    if i in (8, 9): dust(f, CX + 6, GROUND - 1, 10, 48, 1.1 - .5 * (i - 8), 5); f.air &= Y < GROUND + 1
    f.gone = {11: .10, 12: .27, 13: .47, 14: .68, 15: .90, 16: 9}.get(i, 0); return f
CLIPS = dict(idle=(idle, 24), attack=(attack, 10), cast=(cast, 12), hurt=(hurt, 7), death=(death, 17)); STRIKES = dict(attack=[5]); VOICE, LIGHT, BITS = 'obelisk', BLUE, GOLD
