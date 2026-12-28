"""What is put right by hand on the hero sheets after PixelLab (user, 2026-12-28: «la de la guerrera genera como luces un poco raras y la de la pícara como que la
cara se le queda un poco rara, igual al del mago»). pixellab_hero.py calls retouch() before it lays the sheets out, so build --check keeps telling the truth.

  La Guerrera   the blade is steel in every frame (it went from steel to flat neon cyan and back several times per breath); in the idle her body is the base pose,
                breathing, with the plume of each frame, so nothing flickers on the shield or the legs; the raised shield has a clean arc of light instead of an
                eye-shaped patch; the star of her war cry is gold and white instead of a flat red blot.
  Mago, Pícara  the white of the far eye, which ran down the edge of the face, is skin; that face goes on the head of every frame, so that it does not change from one to the next.
  All           only effects give light (halo): the whites of buttons, trims and eyes no longer do.
"""
import numpy as np
from scipy import ndimage

CELL = 96


def ink(t):
    return tuple(int(t[i:i + 2], 16) for i in (0, 2, 4)) + (255,)


# The face of the base pose, with only what was wrong painted again: the white of the far eye, three or four pixels tall on the very edge of the cheek. The first try drew a whole new face with flat skin and big
# eyes, and the user did not like it («la cara del mago y de la pícara quedaron muy raras», 2026-12-28): keep the light and the hair PixelLab gave them.
#   mask    the cells of the face (x, y of its corner and its rows), copied from the base pose to the head of every frame, so that it does not change from one to the next
#   fix     the pixels put right in the base pose; shut and shout, what changes in them with the eyes closed and with the mouth open
#   box     the piece of the hat or the hood that is followed from frame to frame
FACES = {
    'mage': {
        'box': (20, 18, 52, 36), 'mask': (31, 36, ['xxxxxxxxxxxxx', 'xxxxxxxxxxxxx', 'xxxxxxxxxxxxx', 'xxxxxxxxxxxxx', 'xxxxxxxxxxxxx', '..xxxxxxxxxxx', '...xxxxxxxxxx', '....xxxxxxx..']),
        'fix': {(31, 38): 'd8b1a1', (42, 38): 'bc948c', (42, 39): 'bc948c', (42, 40): 'b08682', (42, 41): 'a37c7a', (41, 39): '4c2e3e'},
        'shut': {(36, 38): 'd8b1a1', (37, 38): 'd8b1a1', (38, 38): 'd8b1a1', (41, 38): 'd8b1a1', (35, 39): '4c2e3e', (36, 39): '171025', (37, 39): '171025', (41, 39): '171025', (40, 39): 'e5c2b2'},
        'shout': {(38, 42): '6a2a34', (39, 42): '6a2a34', (40, 42): '6a2a34', (38, 43): 'b8524f', (39, 43): 'b8524f'},
    },
    'rogue': {
        'box': (30, 28, 52, 37), 'mask': (39, 36, ['xxxxxxxxxx', 'xxxxxxxxxx', 'xxxxxxxxxx', 'xxxxxxxxxx', 'xxxxxxxxxx', 'xxxxxxxxxx', 'xxxxxxxxxx', 'xxxxxxxxxx', '..xxxxxxxx', '...xxxxxx.']),
        'fix': {(48, 40): 'b98370', (48, 41): 'd89c86', (48, 42): 'd89c86', (48, 43): 'b98370', (45, 41): 'f1cbbd', (47, 42): 'e7b3a2', (47, 43): 'e7b3a2', (46, 40): 'f1cbbd', (47, 40): '100c1d', (47, 41): '1d1e36',
                (44, 41): 'e7bbb1', (43, 41): '1d1e36', (44, 40): '141a2e', (45, 40): 'dca99c', (46, 41): 'ecc4b6', (45, 43): 'f1cbbd', (46, 43): 'e7bbb1', (46, 42): 'e7bbb1', (45, 44): 'a0524c', (46, 44): 'a0524c',
                (44, 44): 'f1cbbd', (47, 44): 'b98370', (45, 45): 'e8bca0', (46, 45): 'c08572'},
        'shut': {(41, 40): 'e7bbb1', (42, 40): 'f1cbbd', (43, 40): 'e7bbb1', (44, 40): 'e7bbb1', (47, 40): 'e7b3a2', (41, 41): '1d1e36', (42, 41): '100c1d', (43, 41): '100c1d', (44, 41): 'cb8b6e', (47, 41): '100c1d'},
        'shout': {(45, 43): 'a0524c', (46, 43): 'a0524c', (45, 44): '5a1f28', (46, 44): '5a1f28', (45, 45): 'c08572'},
    },
}
STEEL = np.array([[44, 52, 92], [86, 98, 146], [132, 146, 190], [178, 190, 222], [226, 232, 246]], float)
GOLD = [(214, 150, 60), (252, 214, 112), (255, 246, 214)]


def rgb(px):
    return px[..., 0].astype(int), px[..., 1].astype(int), px[..., 2].astype(int), px[..., 3] > 0


def steel(px, box=None):
    """Neon cyan and flat blue on the blade become steel with the same light; the teal and white of the slashes are left alone."""
    r, g, b, a = rgb(px)
    neon = a & (((b > 205) & (r < 150) & (g > 120)) | ((b > 150) & (b > g + 40) & (r < 100)) | ((b > 120) & (g > 100) & (r < 60) & ~((abs(g - 190) < 9) & (abs(b - 190) < 9))) | ((r > 180) & (g < 110) & (b > 120)))
    if box:
        yy, xx = np.mgrid[:CELL, :CELL]
        neon &= (xx >= box[0]) & (xx < box[2]) & (yy >= box[1]) & (yy < box[3])
    out = px.copy()
    light = (0.3 * r + 0.59 * g + 0.11 * b) / 255
    k = np.clip((light - 0.25) / 0.65, 0, 1) * (len(STEEL) - 1)
    i = np.clip(k.astype(int), 0, len(STEEL) - 2)
    ramp = STEEL[np.rint(i + (k - i)).astype(int)]
    out[neon, :3] = ramp[neon].astype(np.uint8)
    return out


def follow(px, ref, box, reach=34):
    """Where the piece of ref inside box is in px: (dx, dy) and how well it fits (mean difference per pixel)."""
    x0, y0, x1, y1 = box
    piece = ref[y0:y1, x0:x1].astype(int)
    solid = piece[..., 3] > 0
    best = None
    for dy in range(-min(reach, y0), min(reach, CELL - y1) + 1):
        for dx in range(-min(reach, x0), min(reach, CELL - x1) + 1):
            there = px[y0 + dy:y1 + dy, x0 + dx:x1 + dx].astype(int)
            miss = np.abs(there[..., :3] - piece[..., :3]).sum(axis=2)
            miss = np.where(there[..., 3] > 0, np.minimum(miss, 220), 260)
            cost = miss[solid].mean() + 0.15 * (abs(dx) + abs(dy))
            if best is None or cost < best[2]:
                best = (dx, dy, cost)
    return best


def paint(px, dots, dx=0, dy=0):
    out = px.copy()
    for (x, y), c in dots.items():
        if 0 <= x + dx < CELL and 0 <= y + dy < CELL:
            out[y + dy, x + dx] = ink(c)
    return out


def put_face(px, face, mask, dx, dy):
    """The cells of the mask of face (a whole frame), over px at that offset."""
    x0, y0, rows = mask
    out = px.copy()
    for j, row in enumerate(rows):
        for i, ch in enumerate(row):
            x, y = x0 + i, y0 + j
            if ch != '.' and face[y, x, 3] and 0 <= x + dx < CELL and 0 <= y + dy < CELL:
                out[y + dy, x + dx] = face[y, x]
    return out


def shifted(px, dx, dy):
    out = np.zeros_like(px)
    ys, xs = np.where(px[..., 3] > 0)
    keep = (ys + dy >= 0) & (ys + dy < CELL) & (xs + dx >= 0) & (xs + dx < CELL)
    out[ys[keep] + dy, xs[keep] + dx] = px[ys[keep], xs[keep]]
    return out


def over(under, top):
    out = under.copy()
    m = top[..., 3] > 0
    out[m] = top[m]
    return out


# ---------------------------------------------------------------- the faces of the Mago and the Pícara
REACH = {'idle': 3, 'attack': 9, 'guard': 6, 'hurt': 12, 'cast': 5, 'death': 24}
MOOD = {   # the frames whose face is not the calm one
    'mage': {'hurt': {0: 'shut', 1: 'shut', 2: 'shut', 3: 'shut'}, 'cast': {4: 'shout', 5: 'shout', 6: 'shout', 7: 'shout', 8: 'shout'}, 'attack': {4: 'shout', 5: 'shout'},
             'death': {k: 'shut' for k in range(5, 17)}, 'idle': {10: 'shut', 11: 'shut'}},
    'rogue': {'hurt': {0: 'shut', 1: 'shut', 2: 'shut'}, 'cast': {4: 'shout', 5: 'shout', 6: 'shout'}, 'attack': {3: 'shout', 4: 'shout'},
              'death': {k: 'shut' for k in range(7, 17)}, 'idle': {14: 'shut', 15: 'shut'}},
}
WHERE = {'mage': {}, 'rogue': {}}   # (row, frame): offset, where following the head by itself is not enough


def faces(hero, rows):
    face = FACES[hero]
    ref = rows['idle'][0].copy()
    open_ = paint(ref, face['fix'])
    looks = {'open': open_, 'shut': paint(open_, face['shut']), 'shout': paint(open_, face['shout'])}
    out = {}
    for row, frames in rows.items():
        out[row] = []
        for i, px in enumerate(frames):
            dx, dy = WHERE[hero].get((row, i)) or follow(px, ref, face['box'], REACH[row])[:2]
            done = put_face(px, looks[MOOD[hero].get(row, {}).get(i, 'open')], face['mask'], dx, dy)
            if hero == 'rogue':
                done = dim_buttons(done, 46 + dy)
            out[row].append(done)
    (calm_mage if hero == 'mage' else calm_rogue)(out)
    return out


def calm_mage(rows):
    """The spell lights the staff and the air, not his hat and his robe: the white wedge of the hat goes back to purple, and in the burst his body is the one of the frame before."""
    yy, xx = np.mgrid[:CELL, :CELL]
    for i in range(1, 6):
        px = rows['attack'][i]; r, g, b, a = rgb(px)
        lit = a & (b > 150) & (g > 120) & (yy < 36) & (xx > 24) & (xx < 50)
        lab, n = ndimage.label(lit, structure=np.ones((3, 3)))
        for k in range(1, n + 1):
            m = lab == k; ys, xs = np.where(m)
            if ndimage.binary_dilation(m, iterations=1)[a & (r > 70) & (b > 90) & (g < 80)].any():
                px[ys, xs, :3] = np.where(((xs + ys) % 5 == 0)[:, None], (118, 74, 146), (99, 61, 119))
    calm = rows['cast'][3]
    for i in range(5, 10):
        px = rows['cast'][i]; body = shifted(calm, -1 if i < 9 else 0, 0)
        m = (body[..., 3] > 0) & (xx < 50) & (yy > 17)
        gone = (xx < 50) & (yy > 17) & (px[..., 3] > 0) & ~m
        r, g, b, a = rgb(px)
        px[gone & (b > r + 30)] = 0
        px[m] = body[m]


def calm_rogue(rows):
    """Her guard threw flat blue patches over her legs and chest."""
    yy, xx = np.mgrid[:CELL, :CELL]
    for i in (2, 3, 4, 5, 6, 7):
        px = rows['guard'][i]; r, g, b, a = rgb(px)
        neon = a & (b > 105) & (b > r + 55) & (r < 100)
        lab, n = ndimage.label(a & ~neon, structure=np.ones((3, 3)))
        sizes = ndimage.sum(a & ~neon, lab, range(1, n + 1))
        body = ndimage.binary_dilation(ndimage.binary_closing(lab == int(np.argmax(sizes)) + 1, iterations=2), iterations=1)
        px[neon & body, :3] = (31, 40, 67)
        px[neon & ~body] = 0


def dim_buttons(px, below):
    """The loose white and pink pixels of her chest are studs of steel."""
    r, g, b, a = rgb(px)
    light = a & (r > 150) & (np.minimum(g, b) > 90)
    lab, n = ndimage.label(light, structure=np.ones((3, 3)))
    sizes = ndimage.sum(light, lab, range(1, n + 1)) if n else []
    out = px.copy()
    for k in range(1, n + 1):
        ys, xs = np.where(lab == k)
        if sizes[k - 1] <= 2 and below <= ys.min() and ys.max() <= below + 16 and 26 <= xs.mean() <= 66:
            out[ys, xs, :3] = (92, 104, 142)
    return out


# ---------------------------------------------------------------- La Guerrera
def star(px, x, y, size):
    """A four-pointed star of gold with a white heart."""
    out = px.copy()

    def dot(u, v, c):
        if 0 <= u < CELL and 0 <= v < CELL:
            out[v, u] = GOLD[c] + (255,)
    for k in range(size, 0, -1):
        c = 0 if k > size * 0.72 else 1 if k > size * 0.4 else 2
        for u, v in ((x + k, y), (x - k, y), (x, y + k), (x, y - k)):
            dot(u, v, c)
        if k <= size // 3:
            for u, v in ((x + k, y + k), (x - k, y + k), (x + k, y - k), (x - k, y - k)):
                dot(u, v, 1)
    dot(x, y, 2)
    return out


def arc(px, cx, cy, rx, ry, a0, a1, colour, gaps=0):
    """A thin arc of light in front of the shield, over nothing of her."""
    out = px.copy()
    for k in range(240):
        t = a0 + (a1 - a0) * k / 239
        if gaps and int(k / gaps) % 2:
            continue
        x, y = int(round(cx + rx * np.cos(np.radians(t)))), int(round(cy + ry * np.sin(np.radians(t))))
        if 0 <= x < CELL and 0 <= y < CELL and px[y, x, 3] == 0:
            out[y, x] = colour + (255,)
    return out


def warrior(rows):
    base = steel(rows['idle'][0])
    raw = rows['idle']
    helmet, shield = (37, 30, 50, 44), (20, 52, 38, 82)
    yy, xx = np.mgrid[:CELL, :CELL]
    head = yy < 47                                                          # the plume and the helmet; the rest is armour, shield and sword
    legs = (yy >= 78) & ~((xx <= 38) & (yy <= 83)) & (xx < 56)
    lower = base.copy(); lower[~legs] = 0
    upper = base.copy(); upper[legs | head] = 0
    face = base.copy(); face[~((yy >= 31) & (yy < 45) & (xx >= 39) & (xx <= 50))] = 0
    r, g, b, a = rgb(face)
    face[(r > 90) & (g < 60)] = 0                                            # not the red of the plume
    # where the blade is in the base pose, from the guard to the tip: a glint runs down it once per breath
    r, g, b, a = rgb(base)
    blade = [(x, y) for y in range(60, 84) for x in range(56, 80) if a[y, x] and b[y, x] > 110]
    blade.sort(key=lambda p: p[0])
    idle = []
    for i, px in enumerate(raw):
        hx, hy, _ = follow(px, raw[0], helmet, 4)
        sx, sy, _ = follow(px, raw[0], shield, 4)
        plume = steel(px).copy()
        plume[yy >= 47 + hy] = 0
        body = shifted(upper, sx, sy)
        frame = over(over(lower, body), plume)
        frame = over(frame, shifted(face, hx, hy))                           # and the helmet with her face, so that her eyes do not change
        if sy < 0 or sx < 0:                                                 # the waist does not open when she rises
            hole = (frame[..., 3] == 0) & (base[..., 3] > 0) & (yy > 46) & (yy < 84) & (xx > 30) & (xx < 54)
            frame[hole] = base[hole]
        if 8 <= i <= 15 and blade:
            at = int((i - 8) / 7 * (len(blade) - 1)); gx = blade[at][0]
            for x, y in blade:
                if abs(x - gx) <= 1 and 0 <= y + sy < CELL and frame[y + sy, x + sx, 3]:
                    frame[y + sy, x + sx, :3] = (238, 243, 252) if x == gx else (196, 208, 236)
        idle.append(frame if i else base.copy())
    out = {'idle': idle}

    out['attack'] = [steel(f) if i in (0, 1, 7, 8) else steel(f, (40, 50, 78, 80)) if i in (4, 5, 6) else f.copy() for i, f in enumerate(rows['attack'])]

    raised = steel(rows['guard'][6])
    lab, n = ndimage.label(raised[..., 3] > 0, structure=np.ones((3, 3)))
    sizes = ndimage.sum(raised[..., 3] > 0, lab, range(1, n + 1))
    raised[lab != int(np.argmax(sizes)) + 1] = 0
    r, g, b, a = rgb(raised)
    glare = a & (np.minimum(np.minimum(r, g), b) > 205) & (xx > 44) & (yy > 40) & (yy < 74)
    raised[glare, :3] = (244, 214, 140)                                      # the rim and the cross of the shield are gold, not white
    guard = [steel(f) for f in rows['guard']]
    for k, (i, grow, gaps) in enumerate(((4, 0, 0), (5, 3, 0), (6, 6, 9))):
        f = raised.copy()
        for d, colour in ((0, (238, 248, 255)), (1, (120, 206, 236))) if i < 6 else ((0, (120, 206, 236)),):
            f = arc(f, 56, 55, 15 + grow - d, 22 + grow - d, -68, 68, colour, gaps)
        guard[i] = f
    out['guard'] = guard

    hurt = [f.copy() for f in rows['hurt']]
    r, g, b, a = rgb(hurt[3])
    hurt[3][a & (b > 150) & (r < 150) & (g > 100) & (b > r + 60) & (xx >= 38) & (xx < 47) & (yy >= 36) & (yy < 52), :3] = (30, 34, 58)   # the glow of the blade on her neck
    hurt = [steel(f) for f in hurt]
    out['hurt'] = hurt
    cast = []
    for i, f in enumerate(rows['cast']):
        f = steel(f); r, g, b, a = rgb(f)
        f[a & (r > 150) & (g < 90) & (b < 90) & (yy < 20) & (xx > 44)] = 0
        size = {4: 1, 5: 3, 6: 7, 7: 5, 8: 3, 9: 1}.get(i, 0)
        cast.append(star(f, 57, 9, size) if size else f)
    out['cast'] = cast
    out['death'] = [steel(f) for f in rows['death']]
    return out


def retouch(hero, rows):
    """rows: the frames of each animation (arrays of 96x96 RGBA), before the hit flash is painted."""
    return warrior(rows) if hero == 'warrior' else faces(hero, rows)


# ---------------------------------------------------------------- the light they give
def lights(px):
    """What shines in a frame: cyan, teal and violet effects, the gold of the star, and the whites that touch them. Never armour, trims, buttons or eyes."""
    r, g, b, a = rgb(px)
    hue = a & (((b > 178) & (g > 165) & (r < g - 40)) | ((r > 100) & (b > 200) & (g < 140)) | ((g > 170) & (b > 150) & (r < 120)))
    for c in GOLD[1:]:
        hue |= a & (r == c[0]) & (g == c[1]) & (b == c[2]) & (np.mgrid[:CELL, :CELL][0] < 20)
    near = ndimage.binary_dilation(hue, iterations=3)
    pale = a & near & (np.minimum(np.minimum(r, g), b) > 224)
    grown = ndimage.binary_propagation(pale, mask=a & (np.minimum(np.minimum(r, g), b) > 224))
    m = hue | grown
    e = np.zeros(px.shape[:2] + (3,))
    e[m] = px[m][:, :3] / 255.0
    return e
