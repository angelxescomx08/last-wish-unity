#!/usr/bin/env python3
"""Don Sobre, the living pack that keeps the house of packs (docs/art-style.md, section 3.1): every frame is ONE complete figure computed from its own written pose, never pieces moved about.
A sealed booster of teal foil with a gold seal on its belly, a bowler hat on its crimp, thin arms in white gloves and a fan of cards in one hand. When it talks its flap comes unstuck and the cards inside
show. Light from the upper left, one ink outline, four-tone ramps with a Bayer dither.

Writes Assets/Resources/Game/Shop: pack_seller_96.png (96 px cells, one row per animation), pack_seller_halo_96.png (the soft light of the eyes and the seal, added on top) and pack_seller.json (rows, times, the
mouth for the speech bubble, the ground). Every animation begins, and if it does not loop ends, on the first frame of the idle.

  python Tools/VfxLab/pack_seller.py [--check] [--preview FILE]
"""
import argparse, io, json, math, os, sys
import numpy as np
from PIL import Image, ImageFilter

HERE = os.path.dirname(os.path.abspath(__file__)); OUT = os.path.join(HERE, '..', '..', 'Assets', 'Resources', 'Game', 'Shop'); CELL = 96
BAYER = (np.array([[0, 8, 2, 10], [12, 4, 14, 6], [3, 11, 1, 9], [15, 7, 13, 5]], float) + .5) / 16
YY, XX = np.mgrid[0:CELL, 0:CELL].astype(float); XX += .5; YY += .5; DITHER = BAYER[(YY.astype(int)) & 3, (XX.astype(int)) & 3]
def ramp(*hs): return np.array([[int(h[i:i + 2], 16) for i in (1, 3, 5)] for h in hs], float)
INK = np.array([12, 8, 18.])
FOIL = ramp('#0a2e36', '#125a60', '#1f9088', '#58ccb4', '#c0fff0'); GOLD = ramp('#5a3410', '#a06a1c', '#e0a83a', '#ffe08a', '#fffbe0'); FELT = ramp('#180f1e', '#2e1c36', '#4c3056', '#7a5284', '#b088b8')
CLOTH = ramp('#141021', '#241c38', '#3a2e56', '#5c4c80', '#8876ac'); GLOVE = ramp('#6e6a86', '#a8a6c0', '#dcdcec', '#ffffff', '#ffffff'); PAPER = ramp('#8a7a5e', '#c8b890', '#f0e4c4', '#fffaea', '#ffffff')
RED = ramp('#4a0e1a', '#8a1c28', '#cc3a38', '#ff7a5e', '#ffd8c0'); BOOT = ramp('#1c120c', '#3a2416', '#5e3c22', '#8a5e36', '#b8885a'); VIOLET = ramp('#2a1450', '#5a2ca0', '#9a5ae0', '#d0a0ff', '#f4e4ff')


class Figure:
    def __init__(self): self.rgb = np.zeros((CELL, CELL, 3)); self.a = np.zeros((CELL, CELL), bool); self.glow = np.zeros((CELL, CELL, 3))

    def put(self, mask, colours, light, line=True, amp=.6):
        """One part: its ink goes over what is behind it, then its own tones."""
        if not mask.any(): return
        if line:
            ring = np.zeros_like(mask); ring[1:] |= mask[:-1]; ring[:-1] |= mask[1:]; ring[:, 1:] |= mask[:, :-1]; ring[:, :-1] |= mask[:, 1:]; ring &= ~mask; self.rgb[ring] = INK; self.a |= ring; self.glow[ring] = 0
        k = np.clip(light, 0, .999) * (len(colours) - 1); step = np.floor(k); up = (k - step - .5) * 1 / amp + .5 > DITHER; tone = np.clip(step + up, 0, len(colours) - 1).astype(int)
        self.rgb[mask] = colours[tone][mask]; self.a |= mask; self.glow[mask] = 0

    def shine(self, mask, colour, k=1.):
        self.rgb[mask] = colour; self.a |= mask; self.glow[mask] = np.array(colour) * k


def poly(pts):
    pts = np.asarray(pts, float); inside = np.zeros((CELL, CELL), bool); n = len(pts); j = n - 1
    for i in range(n):
        (xi, yi), (xj, yj) = pts[i], pts[j]
        if yi != yj: inside ^= ((yi > YY) != (yj > YY)) & (XX < (xj - xi) * (YY - yi) / (yj - yi) + xi)
        j = i
    return inside
def ell(cx, cy, rx, ry): return ((XX - cx) / rx) ** 2 + ((YY - cy) / ry) ** 2 <= 1
def limb(points, w0, w1):
    """A stroke through its points that thins from w0 to w1."""
    m = np.zeros((CELL, CELL), bool); n = len(points) - 1
    for i in range(n):
        (x0, y0), (x1, y1) = points[i], points[i + 1]; d = max(1e-6, (x1 - x0) ** 2 + (y1 - y0) ** 2); t = np.clip(((XX - x0) * (x1 - x0) + (YY - y0) * (y1 - y0)) / d, 0, 1)
        m |= np.hypot(XX - x0 - t * (x1 - x0), YY - y0 - t * (y1 - y0)) <= (w0 + (w1 - w0) * (i + t) / n) / 2
    return m
def lit(cx, cy, r, base=.52, k=.42): return base - k * ((XX - cx) * .6 + (YY - cy) * .8) / r


POSE = dict(lean=0., squash=0., x=0., flap=0., blink=0., look=0., fan=0., fanlift=0., right=(73, 71), left=(28, 74), hat=(0., 0., 0.), hatheld=False, card=None, smile=0.)
GROUND = 93.


def draw(**change):
    p = dict(POSE); p.update(change); f = Figure(); cx = 49 + p['x']; base = 85.; tall = 43 * (1 - p['squash']); wide = 17.5 * (1 + p['squash'] * .7); lean = math.radians(p['lean'])
    def at(u, v):
        """u across the pack (-1..1), v up from its foot (0..1, over 1 above the crimp)."""
        x, y = u * wide, -v * tall; return (cx + x * math.cos(lean) - y * math.sin(lean) * 1., base + x * math.sin(lean) + y * math.cos(lean))
    # legs and boots: they never leave the floor
    for side, fx in ((-1, 41.), (1, 57.)):
        hip = at(side * .42, .06); f.put(limb([hip, ((hip[0] + fx) / 2 + 1, (hip[1] + 90) / 2), (fx, 90)], 4.2, 3.6), CLOTH, lit(fx - 1, 88, 7)); f.put(poly([(fx - 4, 88), (fx + 2, 88), (fx + 7.5, 90.6), (fx + 8, GROUND), (fx - 4, GROUND)]), BOOT, lit(fx - 1, 89, 9))
    # the arm behind (the one that gestures) goes before the body when it is down at its side
    shoulder = at(-.88, .60); hand = p['left']; elbow = ((shoulder[0] + hand[0]) / 2 - 3, (shoulder[1] + hand[1]) / 2 + 3); behind = p['left'][0] < cx - 6 and not p['hatheld']
    def arm_left():
        f.put(limb([shoulder, elbow, hand], 5., 3.8), CLOTH, lit(shoulder[0], shoulder[1], 12)); f.put(ell(hand[0], hand[1], 3.5, 3.4) | ell(hand[0] + 1.6, hand[1] - 2.4, 1.8, 2.4), GLOVE, lit(hand[0], hand[1], 4.5, .62))
    if behind: arm_left()
    # what is inside, seen when the flap comes unstuck
    gap = p['flap']; lid = 1.0 + gap / tall
    if gap > .6:
        for i, (u, tone) in enumerate(((-.55, PAPER), (.05, VIOLET), (.5, PAPER))):
            rise = (gap * .75 + (1.5 if i == 1 else 0)) / tall; f.put(poly([at(u - .34, .86), at(u - .30, .97 + rise), at(u + .32, .985 + rise), at(u + .34, .86)]), tone, lit(at(u, 1)[0] - 3, at(u, 1)[1], 9, .66))
    # the body: foil that bulges in the middle, pinched at the crimps
    edge = [at(-.93, 0), at(-1.0, .10), at(-1.06, .38), at(-1.05, .62), at(-.98, .86), at(-.95, .95), at(.95, .95), at(.98, .86), at(1.05, .62), at(1.06, .38), at(1.0, .10), at(.93, 0)]
    body = poly(edge); mid = at(-.25, .62); light = lit(mid[0], mid[1], 27, .50, .40)
    # two long folds of the foil
    for u, w, k in ((-.72, 2.2, .20), (.62, 2.6, -.13), (.30, 1.2, .07)):
        a, b = at(u, .1), at(u + .10, .9); t = np.clip((YY - b[1]) / max(1, a[1] - b[1]), 0, 1); line = np.abs(XX - (b[0] + (a[0] - b[0]) * t)); light = light + k * np.clip(1 - line / w, 0, 1)
    f.put(body, FOIL, light)
    # crimps: the lower one, and the flap, that lifts whole with the hat on it
    def crimp(v0, v1, teeth):
        n = 9; low = [at(-.97 + 1.94 * i / n, v0) for i in range(n + 1)]; high = [at(.97 - 1.94 * i / (2 * n), v1 + (teeth if i % 2 else 0) / tall) for i in range(2 * n + 1)]
        m = poly(low + high); c = at(-.4, (v0 + v1) / 2); ribs = .10 * np.sign(np.sin((XX - cx) * 2.1)); f.put(m, FOIL, lit(c[0], c[1], 24, .60, .3) + ribs)
    crimp(-.045, .045, 0.)
    crimp(lid - .06, lid + .045, 1.6)
    # the band and its seal
    band = body & poly([at(-1.2, .13), at(-1.2, .40), at(1.2, .40), at(1.2, .13)]); f.put(band, CLOTH, light + .02, line=False)
    for v in (.13, .40): a, b = at(-1.2, v), at(1.2, v); f.put(body & (np.abs((YY - a[1]) - (b[1] - a[1]) * (XX - a[0]) / (b[0] - a[0])) < .8), GOLD, light + .16, line=False)
    sx, sy = at(.10, .265); f.put(poly([(sx, sy - 7.2), (sx + 6.2, sy), (sx, sy + 7.2), (sx - 6.2, sy)]), GOLD, lit(sx, sy, 8, .58)); gem = poly([(sx, sy - 4.0), (sx + 3.4, sy), (sx, sy + 4.0), (sx - 3.4, sy)]); f.put(gem, VIOLET, lit(sx, sy, 5, .60)); f.shine(gem & (XX < sx) & (YY < sy) & (XX + YY > sx + sy - 2.6), (244, 228, 255), .8)
    # the face looks at the shelves, on her right
    look = p['look']; fx, fy = at(.14 + look, .70)
    mask = ell(fx, fy, 11.2 - abs(look) * 3, 6.6); f.put(mask & body, ramp('#07050c', '#0e0a18', '#171026', '#201634'), lit(fx, fy, 14, .4), line=False)
    for side in (-1, 1):
        ex = fx + side * 4.7; high = 3.6 * (1 - p['blink'])
        if high > .7: f.shine(ell(ex, fy, 2.9, high + .3) & body, (255, 244, 200), 1.); f.put(ell(ex + .6 + look * 2, fy + .2, 1.2, min(1.8, high)) & body, ramp('#1a1030', '#1a1030'), np.zeros_like(XX), line=False)
        else: f.shine((np.abs(XX - ex) < 2.4) & (np.abs(YY - fy) < .7) & body, (214, 190, 140), .5)
    # cheeks and a bow tie under the face
    tx, ty = at(.12 + look, .49); f.put(poly([(tx, ty), (tx - 6.5, ty - 3.4), (tx - 6.5, ty + 3.4)]) | poly([(tx, ty), (tx + 6.5, ty - 3.4), (tx + 6.5, ty + 3.4)]), RED, lit(tx - 2, ty - 1, 8, .56)); f.put(ell(tx, ty, 1.7, 1.9), RED, lit(tx, ty, 2, .8))
    # the hat, on the flap or in the hand
    hx, hy, turn = p['hat']; ox, oy = at(.02, lid + .06); ox += hx; oy += hy; turn = math.radians(turn) + lean * .8 + math.radians(-8)
    def hat_at(x, y): return (ox + x * math.cos(turn) - y * math.sin(turn), oy + x * math.sin(turn) + y * math.cos(turn))
    def hat():
        dome = [hat_at(9.0 * math.cos(math.pi * i / 14), -1.5 - 10.5 * math.sin(math.pi * i / 14) ** .72) for i in range(15)]; c = hat_at(-3, -7); f.put(poly(dome), FELT, lit(c[0], c[1], 13, .58))
        belt = poly([hat_at(-9.2, -4.6), hat_at(9.2, -4.6), hat_at(9.0, -1.2), hat_at(-9.0, -1.2)]); f.put(belt, RED, lit(c[0], c[1] + 5, 14, .55), line=False); g = hat_at(4.6, -3.0); f.put(ell(g[0], g[1], 2.0, 1.9), GOLD, lit(g[0], g[1], 2.6, .7), line=False)
        brim = [hat_at(14.5 * math.cos(2 * math.pi * i / 24), .6 + 2.7 * math.sin(2 * math.pi * i / 24) - 1.3 * abs(math.cos(2 * math.pi * i / 24)) ** 3) for i in range(24)]; c = hat_at(-5, 0); f.put(poly(brim), FELT, lit(c[0], c[1], 16, .60, .5))
    if not p['hatheld']: hat()
    # the hand with the fan of cards
    s2 = at(.90, .56); rx, ry = p['right']; ry -= p['fanlift']; bend = ((s2[0] + rx) / 2 + 2, (s2[1] + ry) / 2 + 5)
    f.put(limb([s2, bend, (rx, ry)], 5., 3.8), CLOTH, lit(s2[0], s2[1], 12))
    for i, tone in enumerate((PAPER, VIOLET, PAPER, GOLD)):
        a = math.radians(-34 + i * 23 + p['fan'] * (i - 1.5)); c, s = math.cos(a), math.sin(a); q = lambda x, y: (rx + x * c - y * s, ry + x * s + y * c); card = poly([q(-3.6, -1), q(-3.6, -13.5), q(3.6, -13.5), q(3.6, -1)]); m = q(-1, -9); f.put(card, tone, lit(m[0], m[1], 9, .62)); dot = q(0, -10)
        f.put(ell(dot[0], dot[1], 1.5, 1.5) & card, FOIL if i != 1 else GOLD, np.full_like(XX, .7), line=False)
    f.put(ell(rx, ry, 3.6, 3.4) | ell(rx + 2.4, ry - 1.4, 2.2, 1.8), GLOVE, lit(rx, ry, 4.5, .62))
    # a card in the air: where it is, and how much of it faces us
    if p['card']:
        x, y, turn2, face = p['card']; c, s = math.cos(math.radians(turn2)), math.sin(math.radians(turn2)); w = max(.9, 4 * abs(face)); q = lambda u, v: (x + u * c - v * s, y + u * s + v * c); m = poly([q(-w, -6.4), q(w, -6.4), q(w, 6.4), q(-w, 6.4)]); f.put(m, PAPER if face > 0 else VIOLET, lit(x - 2, y - 3, 10, .66))
        if abs(face) > .5: f.put(ell(x, y, 1.7, 2.1), FOIL if face > 0 else GOLD, np.full_like(XX, .7), line=False)
    if not behind: arm_left()
    if p['hatheld']: hat()
    f.mouth = at(.95, 1.02); return f


def smooth(k): k = max(0., min(1., k)); return k * k * (3 - 2 * k)
def bump(k): return math.sin(math.pi * max(0., min(1., k))) ** 2
def mix(a, b, k): return tuple(x + (y - x) * k for x, y in zip(a, b)) if isinstance(a, tuple) else a + (b - a) * k
REST_L, REST_R = POSE['left'], POSE['right']


def idle(i, n):
    k = i / n; b = .5 - .5 * math.cos(2 * math.pi * k); return dict(squash=.022 * b, lean=.8 * math.sin(2 * math.pi * k), blink=1. if i in (15, 16) else .6 if i in (14, 17) else 0., fan=1.6 * math.sin(4 * math.pi * k), fanlift=1.0 * b, left=(REST_L[0] - .4 * b, REST_L[1] + .8 * b))
def talk(i, n):
    k = i / n; open_ = (0, 2.4, 4.6, 2.0, .8, 3.6, 5.2, 2.6, 0.8, 3.8, 2.2, .6)[i]; g = bump(k); return dict(flap=open_, squash=-.012 * open_ / 4, lean=1.6 * math.sin(2 * math.pi * k), left=mix(REST_L, (25, 58), g), fanlift=2.2 * bump((k * 2) % 1), fan=2 * math.sin(4 * math.pi * k))
def greet(i, n):
    k = i / (n - 1); up = smooth(k / .34) * (1 - smooth((k - .62) / .34)); held = .16 < k < .90; hold = (38, 34); lift = smooth((k - .16) / .22) * (1 - smooth((k - .60) / .28))
    return dict(left=mix(REST_L, mix(hold, (31, 24), lift), up), hatheld=held, hat=(-6.5 * lift, -8.5 * lift, -26 * lift), lean=3.2 * lift, flap=2.6 * lift, squash=.02 * lift)
def thanks(i, n):
    k = i / (n - 1); bow = smooth(k / .3) * (1 - smooth((k - .66) / .34)); return dict(lean=13 * bow, squash=.055 * bow, left=mix(REST_L, (37, 66), bow), right=mix(REST_R, (78, 72), bow), blink=1. if .28 < k < .7 else 0., flap=1.2 * bow)
def no(i, n):
    k = i / (n - 1); swing = math.sin(6 * math.pi * k) * bump(k) ** .5; return dict(look=-.26 * bump(k) + .24 * swing, x=1.2 * swing, lean=-2.2 * bump(k), left=mix(REST_L, (24, 62), bump(k)), blink=.45 * bump(k))
def coins(i, n):
    """A card from the fan goes up, turns over three times and comes back to it."""
    k = i / (n - 1); u = (k - .14) / .66; air = 0 <= u <= 1; h = 4 * u * (1 - u); card = (REST_R[0] + 1 + 2 * math.sin(math.pi * u), REST_R[1] - 14 - 38 * h, 24 * math.sin(2 * math.pi * u), math.cos(6 * math.pi * u)) if air else None
    return dict(card=card, fanlift=3.6 * bump(k / .24) + 2.4 * bump((k - .76) / .24), look=.05 * bump(k), lean=-1.6 * bump(k), blink=1. if .86 < k < .94 else 0.)


ROWS = [('idle', idle, 24, True), ('talk', talk, 12, True), ('greet', greet, 14, False), ('thanks', thanks, 14, False), ('no', no, 14, False), ('coins', coins, 24, False)]


def build():
    cols = max(n for _, _, n, _ in ROWS); sheet = np.zeros((CELL * len(ROWS), CELL * cols, 4), np.uint8); halo = np.zeros((CELL * len(ROWS), CELL * cols, 3), np.uint8); anims = {}; ground = {}
    for r, (name, pose, n, loop) in enumerate(ROWS):
        feet = []
        for i in range(n):
            fig = draw(**(pose(i, n) if not (i == 0 or not loop and i == n - 1) else idle(0, 24))); y, x = r * CELL, i * CELL
            if fig.a[0].any() or fig.a[:, 0].any() or fig.a[:, -1].any() or fig.a[GROUND.__int__() + 1:].any(): raise SystemExit('%s %d touches the cell border' % (name, i))
            sheet[y:y + CELL, x:x + CELL, :3] = np.where(fig.a[..., None], fig.rgb + fig.glow * .12, 0).clip(0, 255); sheet[y:y + CELL, x:x + CELL, 3] = fig.a * 255
            light = Image.fromarray(fig.glow.clip(0, 255).astype(np.uint8)); soft = np.maximum(np.asarray(light.filter(ImageFilter.GaussianBlur(1.6)), float) * 1.5, np.asarray(light.filter(ImageFilter.GaussianBlur(4.5)), float) * 2.4); halo[y:y + CELL, x:x + CELL] = soft.clip(0, 255); feet.append([51.0, 24])
        anims[name] = dict(row=r, frames=n, loop=loop, durations_ms=[(83, 84, 83)[i % 3] for i in range(n)]); ground[name] = feet
    m = draw().mouth; top = int(np.argmax(sheet[:CELL, :CELL, 3].any(1)))
    meta = dict(cell=CELL, columns=cols, scale=2, sheet='Shop/pack_seller_96', halo=dict(sheet='Shop/pack_seller_halo_96', gain=.5), animations=anims, anchors=dict(mouth=[round(m[0]), round(m[1])], lantern=[round(m[0]) + 0, 74], top=top), ground=dict(y=94, frames=ground), style='docs/art-style.md', generator='Tools/VfxLab/pack_seller.py')
    return Image.fromarray(sheet, 'RGBA'), Image.fromarray(halo, 'RGB'), json.dumps(meta, indent=1) + '\n'


def main():
    ap = argparse.ArgumentParser(); ap.add_argument('--check', action='store_true'); ap.add_argument('--preview'); a = ap.parse_args(); sheet, halo, meta = build(); files = {'pack_seller_96.png': sheet, 'pack_seller_halo_96.png': halo}
    if a.preview: back = Image.new('RGBA', sheet.size, (40, 36, 54, 255)); back.alpha_composite(sheet); back.convert('RGB').resize((sheet.width * 2, sheet.height * 2), 0).save(a.preview); return 0
    wrong = []
    for name, im in files.items():
        path = os.path.join(OUT, name); same = os.path.exists(path) and np.array_equal(np.asarray(Image.open(path).convert(im.mode)), np.asarray(im))
        if a.check: wrong += [] if same else [name]
        elif not same: im.save(path)
    path = os.path.join(OUT, 'pack_seller.json'); same = os.path.exists(path) and open(path, encoding='utf-8').read() == meta
    if a.check: wrong += [] if same else ['pack_seller.json']
    elif not same: open(path, 'w', encoding='utf-8', newline='\n').write(meta)
    print('Differs: ' + ', '.join(wrong) if wrong else 'OK'); return 1 if wrong else 0


if __name__ == '__main__': sys.exit(main())
