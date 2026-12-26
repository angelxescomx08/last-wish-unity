"""Shared pencil box of the enemies drawn for the user's sprite editor (Tools/SpriteEnemies).

Every frame computes the WHOLE figure as one label map with one ink outline; every pose is written; nothing is moved at play
time. The pixels go into <id>.sprite through the editor's own `sprite do` commands: layer 1 the figure, layer 2 its light
(what shines: the game blurs it into the halo). export.py builds the game sheet from that .sprite, so what the user retouches
in the editor is what the game shows.
"""
import math
import numpy as np

W, H, GROUND, CX = 160, 112, 104, 106
tau = math.tau
INK, RIM = (7, 5, 12), (122, 104, 216)
Y, X = np.mgrid[0:H, 0:W].astype(float)
X += .5; Y += .5
BAYER = (np.array([[0, 8, 2, 10], [12, 4, 14, 6], [3, 11, 1, 9], [15, 7, 13, 5]])[np.ix_(np.arange(H) % 4, np.arange(W) % 4)] + .5) / 16
CHECK = (X.astype(int) + Y.astype(int)) % 2 == 0
LX, LY, LZ = -.48, -.66, .58                                  # the lamp of every sprite: up, to the left, a little in front


def hx(s): return tuple(int(s[i:i + 2], 16) for i in (0, 2, 4))
def ramp(*c): return [hx(x) for x in c]


FIRE = ramp('3d0f14', '8f2419', 'd9531e', 'f5973a', 'ffd47a', 'fff6dc')
SMOKE = ramp('2a2233', '3d3348', '574a66', '7a6c8a')
VOLT = ramp('1b2468', '2b57c4', '3fa9ee', '9be9ff', 'ffffff')
FROST = ramp('1c3a6e', '2f77b8', '58b9e6', 'aeeaff', 'ffffff')
HEXED = ramp('3a0f38', '8a1f5c', 'd63a6e', 'ff8a7a', 'ffe0c0')
ARCANE = ramp('2a1560', '5b2fb0', '9a5cf0', 'd6a8ff', 'fff2ff')


def noise(x, y, s=0):
    x, y = np.asarray(x, float), np.asarray(y, float)
    xi, yi = np.floor(x).astype(np.int64), np.floor(y).astype(np.int64); fx, fy = x - xi, y - yi
    fx, fy = fx * fx * (3 - 2 * fx), fy * fy * (3 - 2 * fy)
    def h(a, b):
        n = (a * 374761393 + b * 668265263 + s * 974711) & 0xffffffff; n = ((n ^ (n >> 13)) * 1274126177) & 0xffffffff
        return ((n ^ (n >> 16)) & 0xffff) / 65535
    return (h(xi, yi) * (1 - fx) + h(xi + 1, yi) * fx) * (1 - fy) + (h(xi, yi + 1) * (1 - fx) + h(xi + 1, yi + 1) * fx) * fy


def curve(pts, t):                                            # Catmull-Rom through the points, t 0..1
    p = np.array([pts[0]] + list(pts) + [pts[-1]], float); n = len(pts) - 1
    t = np.clip(np.asarray(t, float), 0, 1) * n; i = np.minimum(t.astype(int), n - 1); f = (t - i)[..., None]
    a, b, c, d = p[i], p[i + 1], p[i + 2], p[i + 3]
    return .5 * ((2 * b) + (c - a) * f + (2 * a - 5 * b + 4 * c - d) * f ** 2 + (3 * b - a - 3 * c + d) * f ** 3)


def ball(cx, cy, rx, ry=None, rot=0.):
    """Round mass: (inside, light 0..1, nx, ny) with the normals on the screen."""
    ry = rx if ry is None else ry; c, s = math.cos(rot), math.sin(rot); dx, dy = X - cx, Y - cy
    a, b = (dx * c + dy * s) / rx, (-dx * s + dy * c) / ry; d = a * a + b * b; m = d < 1
    nx, ny = a * c - b * s, a * s + b * c; nz = np.sqrt(np.clip(1 - d, 0, 1))
    return m, np.clip(.30 + .62 * (nx * LX + ny * LY + nz * LZ), 0, 1), nx, ny


def tube(pts, wid, n=48):
    """A limb along its own curve: (inside, light, place 0..1, distance)."""
    t = np.linspace(0, 1, n); c = curve(pts, t); w = np.interp(t, np.linspace(0, 1, len(wid)), wid)
    best = np.full((H, W), 9e9); nx = np.zeros((H, W)); ny = np.zeros((H, W)); at = np.zeros((H, W))
    for i in range(n):
        dx, dy = X - c[i, 0], Y - c[i, 1]; d = np.hypot(dx, dy) / max(w[i], .1); k = d < best
        best[k] = d[k]; nx[k] = (dx / max(w[i], .1))[k]; ny[k] = (dy / max(w[i], .1))[k]; at[k] = t[i]
    nz = np.sqrt(np.clip(1 - best ** 2, 0, 1))
    return best < 1, np.clip(.30 + .62 * (nx * LX + ny * LY + nz * LZ), 0, 1), at, best


def poly(pts):
    m = np.zeros((H, W), bool); n = len(pts)
    for i in range(n):
        (x0, y0), (x1, y1) = pts[i], pts[(i + 1) % n]
        if y0 == y1: continue
        m ^= ((Y > min(y0, y1)) & (Y <= max(y0, y1))) & (X < (Y - y0) * (x1 - x0) / (y1 - y0) + x0)
    return m


def grow(m):
    g = m.copy(); g[1:] |= m[:-1]; g[:-1] |= m[1:]; g[:, 1:] |= m[:, :-1]; g[:, :-1] |= m[:, 1:]; return g


class Fig:
    def __init__(s):
        s.rgb = np.zeros((H, W, 3), np.uint8); s.solid = np.zeros((H, W), bool)
        s.light = np.zeros((H, W, 3), np.uint8); s.lit = np.zeros((H, W), bool); s.norim = np.zeros((H, W), bool); s.air = np.zeros((H, W), bool); s.airrgb = np.zeros((H, W, 3), np.uint8); s.over = np.zeros((H, W), bool)

    def ink(s, m, r, v, dith=.5):
        n = len(r); k = np.clip(np.floor(np.clip(v, 0, .999) * n + (BAYER - .5) * dith), 0, n - 1).astype(int)
        if np.ndim(k) == 0: k = np.full((H, W), k)
        s.rgb[m] = np.array(r, np.uint8)[k[m]]; s.solid |= m; s.lit &= ~m

    def part(s, m, r, v, dith=.5, line=None):
        """A piece of the same label map laid over the rest: a dark line where it passes in front."""
        e = grow(m) & ~m & s.solid; s.rgb[e] = r[0] if line is None else line; s.lit &= ~e; s.ink(m, r, v, dith)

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


def fade(fig, light, k, up=True, wave=3., top=None):           # it goes out with a wavy dithered border
    ys = np.where((fig[..., 3] > 0).any(1))[0]
    if not len(ys): return
    a, b = ys.min(), ys.max() + 1; y = (b - (b - a + 6) * k if up else a + (b - a + 6) * k) + wave * (noise(X * .22, X * 0, 21) - .5) * 2
    g = (Y > y) | (Y > y - 3) & (BAYER < .5) if up else (Y < y) | (Y < y + 3) & (BAYER < .5); fig[g] = 0; light[g] = 0


def finish(f, rim=RIM, rimtop=0., palette=(), flash=0.):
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
    x0, y0, x1, y1 = crop or (0, 0, W, H); n = len(frames); rows = -(-n // cols); S = Image.new('RGBA', ((x1 - x0) * min(cols, n), (y1 - y0) * rows), (*bg, 255))
    for i, (a, b) in enumerate(frames): S.alpha_composite(Image.fromarray(lay(a, b)[y0:y1, x0:x1]), (i % cols * (x1 - x0), i // cols * (y1 - y0)))
    S.resize((S.width * scale, S.height * scale), 0).save(name)


def ease(k): k = min(1., max(0., k)); return k * k * (3 - 2 * k)


def frames(mod, only=None):
    """Every frame of every clip: {clip: [(figure, light)]}. The first two of `hurt` and `death` are the blow: the figure lights up."""
    out = {}
    for name, (fn, n) in mod.CLIPS.items():
        if only and name not in only: continue
        row = []
        for i in range(n):
            f = fn(i); fig, light = finish(f, rimtop=getattr(f, 'rimtop', 0), palette=mod.PALETTE, flash={0: .8, 1: .35}.get(i, 0) if name in ('hurt', 'death') else 0)
            k = getattr(f, 'gone', 0)
            if k: fade(fig, light, k)
            row.append((fig, light))
        out[name] = row
    return out
