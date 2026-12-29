"""Shared pencil box of the enemies drawn for the user's sprite editor (Tools/SpriteEnemies).

Every frame computes the WHOLE figure as one label map with one ink outline; every pose is written; nothing is moved at play
time. The pixels go into <id>.sprite through the editor's own `sprite do` commands: layer 1 the figure, layer 2 its light
(what shines: the game blurs it into the halo). export.py builds the game sheet from that .sprite, so what the user retouches
in the editor is what the game shows.
"""
import math
import numpy as np

W, H, GROUND, CX, ZOOM = 160, 112, 104, 106, 1.
tau = math.tau
INK, RIM = (7, 5, 12), (122, 104, 216)
Y, X = np.mgrid[0:H, 0:W].astype(float)
X += .5; Y += .5
BAYER = (np.array([[0, 8, 2, 10], [12, 4, 14, 6], [3, 11, 1, 9], [15, 7, 13, 5]])[np.ix_(np.arange(H) % 4, np.arange(W) % 4)] + .5) / 16
CHECK = (X.astype(int) + Y.astype(int)) % 2 == 0
LX, LY, LZ = -.48, -.66, .58                                  # the lamp of every sprite: up, to the left, a little in front


def canvas(w=160, h=112, cx=106, ground=104, zoom=1.):
    """The sheet of paper: elites and bosses need a bigger one. A module that wants it calls this before `from kit import *`.
    zoom: how many pixels each unit of the drawing takes, from the feet out (the crowd: one body, many sizes)."""
    global W, H, CX, GROUND, ZOOM, X, Y, BAYER, CHECK
    W, H, CX, GROUND, ZOOM = w, h, cx, ground, zoom; Y, X = np.mgrid[0:H, 0:W].astype(float); X += .5; Y += .5
    BAYER = (np.array([[0, 8, 2, 10], [12, 4, 14, 6], [3, 11, 1, 9], [15, 7, 13, 5]])[np.ix_(np.arange(H) % 4, np.arange(W) % 4)] + .5) / 16; CHECK = (X.astype(int) + Y.astype(int)) % 2 == 0
    if zoom != 1: X = cx + (X - cx) / zoom; Y = ground + (Y - ground) / zoom


SMALL, BIG = (224, 134, 134, 118), (288, 164, 176, 146)          # normals; elites and bosses. pack.py trims what is left over


def load(name):
    import importlib
    canvas(); return importlib.import_module(name)


def hx(s): return tuple(int(s[i:i + 2], 16) for i in (0, 2, 4))
def ramp(*c): return [hx(x) for x in c]


FIRE = ramp('3d0f14', '8f2419', 'd9531e', 'f5973a', 'ffd47a', 'fff6dc')
SMOKE = ramp('2a2233', '3d3348', '574a66', '7a6c8a')
VOLT = ramp('1b2468', '2b57c4', '3fa9ee', '9be9ff', 'ffffff')
FROST = ramp('1c3a6e', '2f77b8', '58b9e6', 'aeeaff', 'ffffff')
HEXED = ramp('3a0f38', '8a1f5c', 'd63a6e', 'ff8a7a', 'ffe0c0')
ARCANE = ramp('2a1560', '5b2fb0', '9a5cf0', 'd6a8ff', 'fff2ff')


_NOISE = {}


def noise(x, y, s=0):
    """Smooth grain 0..1. The same field asked again (the texture of a skin, frame after frame) is remembered."""
    x, y = np.asarray(x, float), np.asarray(y, float); key = None
    if x.size > 256: key = (x.shape, y.shape, hash(x.tobytes()), hash(y.tobytes()), s); old = _NOISE.get(key)
    if key is not None and old is not None: return old.copy()
    xi, yi = np.floor(x).astype(np.int64), np.floor(y).astype(np.int64); fx, fy = x - xi, y - yi
    fx, fy = fx * fx * (3 - 2 * fx), fy * fy * (3 - 2 * fy)
    def h(a, b):
        n = (a * 374761393 + b * 668265263 + s * 974711) & 0xffffffff; n = ((n ^ (n >> 13)) * 1274126177) & 0xffffffff
        return ((n ^ (n >> 16)) & 0xffff) / 65535
    x0, y0 = (int(xi.min()), int(yi.min())) if xi.size else (0, 0); w, t = (int(xi.max()) - x0 + 2, int(yi.max()) - y0 + 2) if xi.size else (0, 0)
    if x.size > 256 and w * t < x.size:                       # few knots under many pixels: each one is worked out once
        T = h(np.arange(x0, x0 + w)[None, :], np.arange(y0, y0 + t)[:, None]).ravel(); q = (yi - y0) * w + (xi - x0); out = (T[q] * (1 - fx) + T[q + 1] * fx) * (1 - fy) + (T[q + w] * (1 - fx) + T[q + w + 1] * fx) * fy
    else: out = (h(xi, yi) * (1 - fx) + h(xi + 1, yi) * fx) * (1 - fy) + (h(xi, yi + 1) * (1 - fx) + h(xi + 1, yi + 1) * fx) * fy
    if key is not None:
        if len(_NOISE) > 80: _NOISE.clear()
        _NOISE[key] = out.copy() if isinstance(out, np.ndarray) else out
    return out


def curve(pts, t):                                            # Catmull-Rom through the points, t 0..1
    p = np.array([pts[0]] + list(pts) + [pts[-1]], float); n = len(pts) - 1
    t = np.clip(np.asarray(t, float), 0, 1) * n; i = np.minimum(t.astype(int), n - 1); f = (t - i)[..., None]
    a, b, c, d = p[i], p[i + 1], p[i + 2], p[i + 3]
    return .5 * ((2 * b) + (c - a) * f + (2 * a - 5 * b + 4 * c - d) * f ** 2 + (3 * b - a - 3 * c + d) * f ** 3)


def ball(cx, cy, rx, ry=None, rot=0.):
    """Round mass: (inside, light 0..1, nx, ny) with the normals on the screen."""
    ry = rx if ry is None else ry; c, s = math.cos(rot), math.sin(rot); R = max(abs(rx), abs(ry)); g = (H, W) == X.shape and ZOOM == 1 and R < 60 and abs(cx) < 9999 and abs(cy) < 9999
    q = (slice(max(0, int(cy - R) - 3), max(0, int(cy + R) + 4)), slice(max(0, int(cx - R) - 3), max(0, int(cx + R) + 4))) if g else (slice(None), slice(None))
    dx, dy = X[q] - cx, Y[q] - cy; a, b = (dx * c + dy * s) / rx, (-dx * s + dy * c) / ry; d = a * a + b * b; m = d < 1
    nx, ny = a * c - b * s, a * s + b * c; nz = np.sqrt(np.clip(1 - d, 0, 1)); v = np.clip(.30 + .62 * (nx * LX + ny * LY + nz * LZ), 0, 1)
    if not g: return m, v, nx, ny
    out = np.zeros((H, W), bool), np.zeros((H, W)), np.zeros((H, W)), np.zeros((H, W))
    for o, k in zip(out, (m, v, nx, ny)): o[q] = k
    return out


def box(x0, y0, x1, y1):
    """The piece of the paper that something can touch, as slices: the rest is not looked at."""
    if ZOOM != 1: x0, x1, y0, y1 = CX + (x0 - CX) * ZOOM, CX + (x1 - CX) * ZOOM, GROUND + (y0 - GROUND) * ZOOM, GROUND + (y1 - GROUND) * ZOOM
    x0, x1, y0, y1 = (min(9999, max(-9999, v)) for v in (x0, x1, y0, y1))
    return slice(max(0, int(y0) - 1), min(H, int(y1) + 2)), slice(max(0, int(x0) - 1), min(W, int(x1) + 2))


def tube(pts, wid, n=48):
    """A limb along its own curve: (inside, light, place 0..1, distance)."""
    t = np.linspace(0, 1, n); c = curve(pts, t); w = np.maximum(np.interp(t, np.linspace(0, 1, len(wid)), wid), .1)
    best = np.full((H, W), 9e9); v = np.zeros((H, W)); at = np.zeros((H, W)); q = box((c[:, 0] - w).min(), (c[:, 1] - w).min(), (c[:, 0] + w).max(), (c[:, 1] + w).max()); x, y = X[q], Y[q]
    if not x.size: return best < 1, v, at, best
    B = np.full(x.shape, 9e9); I = np.zeros(x.shape, int)
    for i in range(n):
        d = ((x - c[i, 0]) ** 2 + (y - c[i, 1]) ** 2) / w[i] ** 2; k = d < B; B[k] = d[k]; I[k] = i
    B = np.sqrt(B); nx, ny = (x - c[I, 0]) / w[I], (y - c[I, 1]) / w[I]; nz = np.sqrt(np.clip(1 - B ** 2, 0, 1))
    best[q] = B; v[q] = np.clip(.30 + .62 * (nx * LX + ny * LY + nz * LZ), 0, 1); at[q] = t[I]
    return best < 1, v, at, best


def poly(pts):
    m = np.zeros((H, W), bool); n = len(pts); q = box(min(p[0] for p in pts), min(p[1] for p in pts), max(p[0] for p in pts), max(p[1] for p in pts)); x, y = X[q], Y[q]
    if not x.size: return m
    z = np.zeros(x.shape, bool); x, col = x[:1], y[:, :1]
    for i in range(n):
        (x0, y0), (x1, y1) = pts[i], pts[(i + 1) % n]
        if y0 == y1: continue
        r = ((col > min(y0, y1)) & (col <= max(y0, y1)))[:, 0]
        if r.any(): z[r] ^= x < (col[r] - y0) * (x1 - x0) / (y1 - y0) + x0
    m[q] = z; return m


def grow(m):
    g = m.copy(); g[1:] |= m[:-1]; g[:-1] |= m[1:]; g[:, 1:] |= m[:, :-1]; g[:, :-1] |= m[:, 1:]; return g


def ring(pts, n=7):
    """A closed outline through the points, drawn with one soft stroke. A point with a third value (1) is a sharp corner."""
    P = [tuple(p) for p in pts]; k = len(P); out = []
    for i in range(k):
        a, b, c, d = P[i - 1], P[i], P[(i + 1) % k], P[(i + 2) % k]; m0 = (0, 0) if len(b) > 2 else ((c[0] - a[0]) / 2, (c[1] - a[1]) / 2); m1 = (0, 0) if len(c) > 2 else ((d[0] - b[0]) / 2, (d[1] - b[1]) / 2)
        for j in range(n):
            t = j / n; h00, h10, h01, h11 = 2 * t ** 3 - 3 * t * t + 1, t ** 3 - 2 * t * t + t, -2 * t ** 3 + 3 * t * t, t ** 3 - t * t
            out.append((h00 * b[0] + h10 * m0[0] + h01 * c[0] + h11 * m1[0], h00 * b[1] + h10 * m0[1] + h01 * c[1] + h11 * m1[1]))
    return poly(out)


def relief(m, R=8.):
    """Light 0..1 on any silhouette, as if it were swollen from its edge inwards (R: how far the round of the edge goes)."""
    out = np.zeros((H, W)); ys, xs = np.where(m.any(1))[0], np.where(m.any(0))[0]
    if not len(ys): return out
    p = slice(max(0, ys[0] - 4), min(H, ys[-1] + 5)), slice(max(0, xs[0] - 4), min(W, xs[-1] + 5)); e = m[p].copy(); d = np.zeros(e.shape); R = max(1, int(round(R * ZOOM))); edge = (p[0].start == 0, p[0].stop == H, p[1].start == 0, p[1].stop == W)
    for k in range(R):
        d += e; q = e.copy(); q[1:] &= e[:-1]; q[:-1] &= e[1:]; q[:, 1:] &= e[:, :-1]; q[:, :-1] &= e[:, 1:]
        if k % 2: z = q.copy(); q[1:, 1:] &= z[:-1, :-1]; q[:-1, :-1] &= z[1:, 1:]; q[1:, :-1] &= z[:-1, 1:]; q[:-1, 1:] &= z[1:, :-1]
        if edge[0]: q[0] = False
        if edge[1]: q[-1] = False
        if edge[2]: q[:, 0] = False
        if edge[3]: q[:, -1] = False
        e = q
    z = np.sqrt(np.clip(1 - (1 - d / R) ** 2, 0, 1)) * R
    for _ in range(2): z = (z * 2 + np.roll(z, 1, 0) + np.roll(z, -1, 0) + np.roll(z, 1, 1) + np.roll(z, -1, 1)) / 6
    gy, gx = np.gradient(z); n = np.sqrt(gx * gx + gy * gy + 1); out[p] = np.clip(.30 + .62 * (-gx * LX - gy * LY + LZ) / n, 0, 1); return out


def mix(a, b, k):
    """The pose between two written ones (numbers, points, lists of points); what is not a number stays with the nearest."""
    if isinstance(a, dict): return {q: mix(a[q], b.get(q, a[q]), k) for q in a}
    if isinstance(a, (int, float)) and isinstance(b, (int, float)) and not isinstance(a, bool): return a + (b - a) * k
    if isinstance(a, (list, tuple)) and isinstance(b, (list, tuple)) and len(a) == len(b): return type(a)(mix(x, y, k) for x, y in zip(a, b))
    return a if k < .5 else b


def steps(base, *ds):
    """A clip written frame by frame: each one says what changes from the one before. A number is a passing frame that far on the way to the next written one."""
    out = []; cur = dict(base)
    for d in ds:
        if d is None: cur = dict(base); out.append(cur)
        elif isinstance(d, dict): cur = {**(dict(base) if d.get('new') else cur), **{k: v for k, v in d.items() if k != 'new'}}; out.append(cur)
        else: out.append(d)
    for i, d in enumerate(out):
        if isinstance(d, dict): continue
        a = next(out[j] for j in range(i - 1, -1, -1) if isinstance(out[j], dict)); j = next((j for j in range(i + 1, len(out)) if isinstance(out[j], dict)), None); out[i] = (a, out[j] if j is not None else dict(base), d)
    return [mix(d[0], d[1], d[2]) if isinstance(d, tuple) else d for d in out]


def bend(x=0., y=0., lean=0., sq=1., wide=1., tall=70., dip=.10):
    """Where a point of the drawing falls when the WHOLE creature leans, crouches or stretches: it curves from the feet up, in one go."""
    def at(q):
        h = -q[1] / tall; c = lean * math.copysign(abs(h) ** 1.5, h); return (CX + x + q[0] * wide + c, min(GROUND + .8, GROUND - y + q[1] * sq + dip * abs(lean) * h * h)) + tuple(q[2:])
    return at


def about(o, r=0., d=(0, 0), k=1.):
    """Points of the drawing turned around one of them (a head that tilts, a hand that opens): still in the drawing's own coordinates."""
    c, s = math.cos(r), math.sin(r)
    return lambda q: (o[0] + d[0] + ((q[0] - o[0]) * c - (q[1] - o[1]) * s) * k, o[1] + d[1] + ((q[0] - o[0]) * s + (q[1] - o[1]) * c) * k) + tuple(q[2:])


def sway(i, n=24): t = i / n; return (t,) + tuple(math.sin(tau * (t - k)) for k in (0, .14, .28, .42))


class Fig:
    def __init__(s):
        s.rgb = np.zeros((H, W, 3), np.uint8); s.solid = np.zeros((H, W), bool)
        s.light = np.zeros((H, W, 3), np.uint8); s.lit = np.zeros((H, W), bool); s.norim = np.zeros((H, W), bool); s.air = np.zeros((H, W), bool); s.airrgb = np.zeros((H, W, 3), np.uint8); s.over = np.zeros((H, W), bool)

    def ink(s, m, r, v, dith=.5):
        n = len(r); v = np.broadcast_to(v, m.shape)[m] if np.ndim(v) else v; k = np.clip(np.floor(np.clip(v, 0, .999) * n + (BAYER[m] - .5) * dith), 0, n - 1).astype(int)
        s.rgb[m] = np.array(r, np.uint8)[k]; s.solid |= m; s.lit &= ~m

    def part(s, m, r, v, dith=.5, line=None):
        """A piece of the same label map laid over the rest: a dark line where it passes in front."""
        e = grow(m) & ~m & s.solid; s.rgb[e] = r[0] if line is None else line; s.lit &= ~e; s.ink(m, r, v, dith)

    def limb(s, pts, wid, r, lo=0., tex=None, line=None, n=40):
        m, v, q, d = tube(pts, wid, n); s.part(m, r, v + lo + (tex(q, d) if tex else 0), line=line); return m, q, d

    def orb(s, x, y, rx, ry, r, lo=0., rot=0., tex=0., seed=0, line=None):
        m, v, nx, ny = ball(x, y, rx, ry, rot); s.part(m, r, v + lo + (tex * (noise(X * .3 + seed * 7, Y * .3, 8) - .5) if tex else 0), line=line); return m, nx, ny

    def form(s, pts, r, R=8., lo=0., tex=0., seed=0, line=None, soft=True, cut=None, add=0.):
        """A mass by its silhouette. tex: grain. cut: a mask it stays inside. add: light added over it (an array)."""
        m = ring(pts) if soft else poly(pts)
        if cut is not None: m &= cut
        s.part(m, r, relief(m, R) + lo + (tex * (noise(X * .3 + seed * 7, Y * .3, 8) - .5) if tex else 0) + add, line=line); return m

    def slab(s, pts, r, v=.6, gx=0., gy=0., line=None):
        """A flat face; gx, gy: how much light it loses across and down."""
        m = poly(pts); xs, ys = [p[0] for p in pts], [p[1] for p in pts]; s.part(m, r, v - gx * ((X - min(xs)) / max(1, max(xs) - min(xs)) - .5) - gy * ((Y - min(ys)) / max(1, max(ys) - min(ys)) - .5), line=line); return m

    def stroke(s, pts, c, w=.75, inside=None, n=40):
        """A thin line of one colour over what is already there (a seam, a wrinkle, a crack)."""
        m = tube(pts, (w, w), n)[0] & (s.solid if inside is None else inside); s.flat(m, c); return m

    def eye(s, x, y, rx, ry, r, o=1., slant=0., dark=(14, 8, 20), look=(0, 0), cut=None, k=1.):
        """A lit pit: slant > 0 the inner corner falls (it frowns), o how open it is."""
        dx, dy = X - x, Y - y; e = (dx / rx) ** 2 + (dy / (ry * max(.18, min(1.2, o)))) ** 2 < 1; e &= dy > -ry * .75 * o + slant * dx
        if cut is not None: e &= cut
        s.flat(e, dark); s.glow(np.where(e, (.25 + .8 * min(1.2, o)) * (1.15 - np.hypot(dx - look[0], dy - look[1]) / (max(rx, ry) * 1.05)) * k, 0), r)

    def teeth(s, a, b, n, h, r, v=.85, w=.9, bend=0.):
        """A row of n teeth from a to b; h: how long (the sign says to which side)."""
        L = math.hypot(b[0] - a[0], b[1] - a[1]) or 1; ux, uy = (b[0] - a[0]) / L, (b[1] - a[1]) / L; nx, ny = -uy, ux
        for i in range(n):
            q = (i + .5) / n; z = bend * math.sin(math.pi * q); cx, cy = a[0] + ux * L * q + nx * z, a[1] + uy * L * q + ny * z; q2 = L / n * w / 2; k = h * (1.25 if i in (0, n - 1) else .8 + .3 * (i % 2)); m = poly([(cx - ux * q2, cy - uy * q2), (cx + ux * q2, cy + uy * q2), (cx + nx * k, cy + ny * k)]); s.ink(m, r, np.full((H, W), v - .1 * (i % 2)), 0)

    def robe(s, top, hem, r, folds=5, lo=0., torn=0., seed=0, line=None, R=7.):
        """Hanging cloth between two edges (left to right each): folds that open towards the hem, and a torn hem."""
        n = len(hem); up = [curve(top, k / 11.) for k in range(12)]; dn = [curve(hem, k / 23.) for k in range(24)]
        if torn: dn = [(x, y - torn * (.5 + .5 * math.sin(k * 2.6 + seed)) * (1 if k % 2 else .25)) for k, (x, y) in enumerate(dn)]
        P = [tuple(p) for p in up] + [tuple(p) for p in dn[::-1]]; m = poly(P); y0, y1 = min(p[1] for p in P), max(p[1] for p in P); x0, x1 = min(p[0] for p in P), max(p[0] for p in P); q = np.clip((Y - y0) / max(1, y1 - y0), 0, 1)
        l = np.interp(q[:, 0], [0, 1], [top[0][0], hem[0][0]])[:, None]; g = np.interp(q[:, 0], [0, 1], [top[-1][0], hem[-1][0]])[:, None]; u = np.clip((X - l) / np.maximum(4, g - l), 0, 1)
        s.part(m, r, relief(m, R) + lo + .17 * q ** .6 * np.sin(u * tau * folds / 2 + seed + 1.3 * np.sin(q * 3 + seed)) - .05 * q, line=line); return m

    def flat(s, m, c): s.rgb[m] = c; s.solid |= m; s.lit &= ~m

    def glow(s, hot, r=FIRE):
        """Light, no ink: its weak edge is dithered. hot 0..1."""
        n = len(r); cut = np.linspace(.12, .88, n)[1:] if n == 5 else np.array([.13, .25, .43, .66, .86])
        m = (hot > .05) & ~((hot < .14) & CHECK); k = np.digitize(hot, cut); s.light[m] = np.array(r, np.uint8)[np.minimum(k, n - 1)[m]]; s.lit |= m

    def smoke(s, balls, r=SMOKE, over=False, seed=1):
        """One cloud: the balls melt into a single mass with a torn edge. It is air, so it has no ink. balls: x, y, radius, light."""
        best = np.full((H, W), 9e9); v = np.zeros((H, W)); sw = np.zeros((H, W)) + 1e-6
        for x, y, q, k in balls:
            if q < .8: continue
            e = q * 1.12 * (1 + .34 * (noise(X * .21 + seed * 9 + x, Y * .21 + y, 31) - .5) + .22 * (noise(X * .55 + seed, Y * .55, 32) - .5)); d = np.hypot(X - x, Y - y) / e; best = np.minimum(best, d)
            nx, ny = (X - x) / e, (Y - y) / e; w = np.clip(1.25 - d, 0, 1) ** 1.6; sw += w; v += w * np.clip(.46 + .46 * (nx * LX + ny * LY + np.sqrt(np.clip(1 - d * d, 0, 1)) * LZ), 0, 1) * k
        v = v / sw + .22 * (noise(X * .16 + seed * 5, Y * .18, 33) - .5); m = best < 1; m &= ~((best > .86) & CHECK); n = len(r); i = np.clip(np.floor(v * n + (BAYER - .5) * .8), 0, n - 1).astype(int)
        if not over: m &= ~s.solid
        else: s.over |= m; s.lit &= ~m
        s.airrgb[m] = np.array(r, np.uint8)[i[m]]; s.air |= m


def sparks(f, pts, r=FIRE):
    hot = np.zeros((H, W))
    for x, y, k in pts:
        dx, dy = np.abs(X - .5 - round(x)), np.abs(Y - .5 - round(y)); hot = np.maximum(hot, np.where(dx + dy < .6, .95 * min(1, k), 0))
        if k > 1: hot = np.maximum(hot, np.where(dx + dy < 1.2, .5, 0))
    f.glow(hot, r)


def bolt(p0, p1, seed, jag=5., w=1.4, forks=2):
    """A discharge: hot field along a broken line, with forks."""
    rng = np.random.default_rng(seed); hot = np.zeros((H, W))
    def line(a, b, w, k, jag):
        n = max(3, int(math.hypot(b[0] - a[0], b[1] - a[1]) / 7)); px, py = -(b[1] - a[1]), b[0] - a[0]; L = math.hypot(px, py) or 1; pts = []
        for i in range(n + 1):
            q = i / n; o = 0 if i in (0, n) else rng.uniform(-jag, jag); pts.append((a[0] + (b[0] - a[0]) * q + px / L * o, a[1] + (b[1] - a[1]) * q + py / L * o))
        for (x0, y0), (x1, y1) in zip(pts, pts[1:]):
            dx, dy = x1 - x0, y1 - y0; L2 = dx * dx + dy * dy or 1; u = np.clip(((X - x0) * dx + (Y - y0) * dy) / L2, 0, 1); d = np.hypot(X - x0 - dx * u, Y - y0 - dy * u)
            np.maximum(hot, np.clip(k * (1.25 - d / (w * 1.5)), 0, 1), out=hot)
        return pts
    pts = line(p0, p1, w, 1., jag)
    for _ in range(forks):
        a = pts[rng.integers(1, len(pts) - 1)] if len(pts) > 2 else pts[0]; g = rng.uniform(0, tau); line(a, (a[0] + math.cos(g) * rng.uniform(7, 14), a[1] + math.sin(g) * rng.uniform(5, 11)), w * .6, .62, jag * .5)
    return hot


def tongue(bx, by, h, w, bend=0., t=0., lean=0.):              # a drop of fire: round below, the tip lags behind
    v = (by - Y) / max(h, .1); body = np.where(v < .22, .55 + .45 * np.clip((v + .14) / .36, 0, 1), np.clip(1 - (v - .22) / .78, 0, 1) ** .85)
    cx = bx + bend * np.clip(v, 0, 1.2) ** 1.5 + lean * np.clip(v, 0, 1) + math.sin(tau * t) * .16 * w * np.sin(np.clip(v, 0, 1) * 4.2 + tau * t)
    d = np.abs(X - cx) / np.maximum(w * body, .3); return np.where((v > -.14) & (v < 1) & (d < 1), (1 - d * d) * (1.1 - .72 * np.clip(v, 0, 1)), 0)


def jet(x0, y0, ang, reach, wide, t, start=0., heat=1., root=.34):   # something poured out of a mouth, opening as it goes
    c, s = math.cos(ang), math.sin(ang); a = ((X - x0) * c + (Y - y0) * s) / reach; b = -(X - x0) * s + (Y - y0) * c
    w = wide * (root + (1 - root) * np.clip(a, 0, 1) ** .7); n = noise(a * reach * .16 - t * 7, b * .3 + 40, 11); n2 = noise(a * reach * .38 - t * 11, b * .55 + 90, 12)
    d = np.abs(b + (n - .5) * 5) / np.maximum(w * (.72 + .56 * n2), .4); tip = np.clip((1.02 + .22 * (n2 - .5) - a) * 3.2, 0, 1); r = np.clip((a - start) * 5, 0, 1) if start > 0 else (a > -.03)
    return np.where((a > -.03) & (a < 1.15) & (d < 1), (1 - d * d) * (1.18 - .55 * np.clip(a, 0, 1)) * tip * r * (.8 + .4 * n) * heat, 0)


def blast(cx, cy, R, h, seed, ry=1.):                          # fire that opens at once: no circle, tongues and folds
    an = np.arctan2(Y - cy, X - cx); d = np.hypot(X - cx, (Y - cy) / ry) / (R * (.80 + .42 * noise(np.cos(an) * 3 + 5, np.sin(an) * 3 + seed, 6)))
    return np.where(d < 1, h * (1 - d ** 2.2) * (.7 + .6 * noise(X * .17, Y * .17 + seed * 1.5, 7)), 0)


STEELARC = ramp('4a3a52', '8d7f92', 'cfc6c8', 'fff6dc', 'ffffff')


def sweep(f, cx, cy, r, a0, a1, w=9., k=1., ramp_=None, sq=1.):
    """What a blow leaves in the air: a band from angle a0 (its tail) to a1 (its head), in streaks."""
    d = np.hypot(X - cx, (Y - cy) / sq); an = (np.arctan2((Y - cy) / sq, X - cx) - min(a0, a1)) % tau; L = abs(a1 - a0); q = np.clip(an / L, 0, 1); q = q if a1 > a0 else 1 - q; wd = w * np.sin(np.clip(q, 0, 1) ** 1.6 * math.pi) ** .8 + .4
    g = (an < L) & (d < r) & (d > r - wd); st = noise(d * .9, q * 3, 17); f.glow(np.where(g & ((st > .34) | (q > .72)), k * (.22 + .78 * q ** 1.3) * (.8 + .3 * st), 0), ramp_ or STEELARC)


def dust(f, x, y, n, R, k, seed=0, r=None, up=.5):              # what a heavy thing raises from the floor
    f.smoke([(x + math.cos(j * 2.4 + seed) * R * (.4 + .6 * ((j * 7 + seed) % 5) / 4), y - abs(math.sin(j * 1.9 + seed)) * R * up, max(0, (2.2 + R * .22) * k * (.7 + .5 * ((j * 3 + seed) % 4) / 3)), .9) for j in range(n)], r or SMOKE, seed=seed + 1)


def fade(fig, light, k, up=True, wave=3., top=None):           # it goes out with a wavy dithered border
    ys = np.where((fig[..., 3] > 0).any(1))[0]
    if not len(ys): return
    a, b = ys.min(), ys.max() + 1; y = (b - (b - a + 6) * k if up else a + (b - a + 6) * k) + wave * (noise(X * .22, X * 0, 21) - .5) * 2
    g = (Y > y) | (Y > y - 3) & (BAYER < .5) if up else (Y < y) | (Y < y + 3) & (BAYER < .5); fig[g] = 0; light[g] = 0


def finish(f, rim=RIM, rimtop=0., palette=(), flash=0.):
    if W != 160: low = Y > GROUND + 4; f.solid &= ~low; f.lit &= ~low; f.air &= ~low   # nothing goes under the floor
    s = f.solid.copy(); o = grow(s) & ~s
    right = s & ~np.roll(s, -1, 1) & (Y > rimtop) & ~f.norim; right[:, -1] = False
    rgb = f.rgb.copy(); rgb[right & (BAYER < .8)] = rim
    fig = np.zeros((H, W, 4), np.uint8); fig[s, :3] = rgb[s]; fig[s, 3] = 255; fig[o] = (*INK, 255); a = f.air & (~s & ~o | f.over); fig[a, :3] = f.airrgb[a]; fig[a, 3] = 255
    light = np.zeros((H, W, 4), np.uint8); light[f.lit, :3] = f.light[f.lit]; light[f.lit, 3] = 255
    if flash > 0:
        pal = np.array(sorted({tuple(c) for c in palette} | {INK, tuple(rim), (255, 252, 246), (236, 226, 236)}), int); m = fig[..., 3] > 0; q = fig[m, :3] * (1 - flash) + np.array([255, 250, 240]) * flash
        fig[m, :3] = pal[np.argmin(((q[:, None] - pal[None]) ** 2).sum(-1), 1)]
    for g in (fig, light): g[0] = g[-1] = 0; g[:, 0] = g[:, -1] = 0
    return fig, light


def lay(fig, light): out = fig.copy(); m = light[..., 3] > 0; out[m] = light[m]; return out


def preview(frames, name, scale=2, cols=6, crop=None, bg=(38, 34, 58)):
    from PIL import Image
    x0, y0, x1, y1 = crop or (0, 0, frames[0][0].shape[1], frames[0][0].shape[0]); n = len(frames); rows = -(-n // cols); S = Image.new('RGBA', ((x1 - x0) * min(cols, n), (y1 - y0) * rows), (*bg, 255))
    for i, (a, b) in enumerate(frames): S.alpha_composite(Image.fromarray(lay(a, b)[y0:y1, x0:x1]), (i % cols * (x1 - x0), i // cols * (y1 - y0)))
    S.resize((S.width * scale, S.height * scale), 0).save(name)


def ease(k): k = min(1., max(0., k)); return k * k * (3 - 2 * k)


_MARK = {}


def rendered(mod, clip, i):
    """One finished frame: (figure, light). It is remembered on disk (temporary folder) under the text of its file and of this one, so
    looking at it, checking it and packing it draw it only once. The first two of `hurt` and `death` are the blow: the figure lights up."""
    import hashlib, os, tempfile
    if mod.__name__ not in _MARK: _MARK[mod.__name__] = hashlib.md5(b''.join(open(p, 'rb').read() for p in (mod.__file__, __file__))).hexdigest()
    home = os.path.join(tempfile.gettempdir(), 'last-wish-frames', mod.__name__, _MARK[mod.__name__]); path = os.path.join(home, f'{clip}_{i}.npz')
    try:
        with np.load(path) as z: return z['a'], z['b']
    except Exception: pass
    f = mod.CLIPS[clip][0](i); fig, light = finish(f, rimtop=getattr(f, 'rimtop', 0), palette=mod.PALETTE, flash={0: .8, 1: .35}.get(i, 0) if clip in ('hurt', 'death') else 0); k = getattr(f, 'gone', 0)
    if k: fade(fig, light, k)
    try:
        os.makedirs(home, exist_ok=True); tmp = f'{path}.{os.getpid()}.npz'; np.savez_compressed(tmp, a=fig, b=light); os.replace(tmp, path)
    except OSError: pass
    return fig, light


def frames(mod, only=None):
    """Every frame of every clip: {clip: [(figure, light)]}."""
    canvas(*getattr(mod, 'CANVAS', ())); return {name: [rendered(mod, name, i) for i in range(n)] for name, (_, n) in mod.CLIPS.items() if not only or name in only}
