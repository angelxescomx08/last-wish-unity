#!/usr/bin/env python3
"""The three packs that only the Unity shop sells (Sobre de Poderes, Sobre del Héroe, Sobre a Medida): Resources/Game/Cards/Packs/pack_<theme>[_golden|_diamond].png.

They are the Sobre de Magia of the original art with its blue turned to another colour and what is inside its ring drawn here, pixel by pixel: a burning sun, a helm with a plume and two
linked rings. Light from the upper left, one ink outline, four-tone ramps with a Bayer dither, as in docs/art-style.md.

    python3 Tools/VfxLab/export_shop_packs.py [--check]
"""
import colorsys, math, os, sys
from PIL import Image

HERE = os.path.dirname(os.path.abspath(__file__))
PACKS = os.path.join(HERE, "..", "..", "Assets", "Resources", "Game", "Cards", "Packs")
CX, CY, INNER = 49.0, 80.5, 21.5          # the ring of pack_magia: its middle and the radius of its hole
INK = (12, 8, 18)
BAYER = [[0, 8, 2, 10], [12, 4, 14, 6], [3, 11, 1, 9], [15, 7, 13, 5]]
METAL = {"": [(58, 58, 72), (104, 106, 122), (160, 164, 176), (222, 226, 232)],
         "_golden": [(112, 62, 16), (186, 118, 28), (236, 178, 62), (255, 236, 160)],
         "_diamond": [(52, 104, 152), (104, 166, 208), (168, 216, 240), (236, 250, 255)]}
THEMES = {"poderes": (30, 1.05, 1.0), "heroe": (332, 0.92, 0.98), "medida": (168, 0.95, 0.92)}
RAMP = {"poderes": [(150, 44, 14), (232, 104, 24), (255, 184, 56), (255, 246, 196)],
        "heroe": [(112, 20, 62), (190, 40, 104), (244, 98, 156), (255, 196, 222)],
        "medida": [(10, 78, 76), (22, 144, 132), (74, 214, 190), (210, 255, 240)]}


def tone(ramp, k, x, y):
    """The step of a ramp for a light of 0..1, dithered between two steps."""
    k = max(0.0, min(0.999, k)) * (len(ramp) - 1); step = int(k)
    return ramp[step + 1] if k - step > (BAYER[y & 3][x & 3] + 0.5) / 16 * 0.8 + 0.1 else ramp[step]


def light(nx, ny):
    return 0.5 + 0.5 * (-0.6 * nx - 0.8 * ny)


def sun(x, y, ramp, metal):
    d = math.hypot(x, y); a = math.atan2(y, x)
    if d <= 8.2:
        return tone(ramp, 1.02 - 0.5 * math.hypot(x + 2.6, y + 3.0) / 9, int(x + 50), int(y + 50))
    k = a / (math.pi / 4); n = round(k); off = abs(k - n) * (math.pi / 4) * d; reach = 19.4 if n % 2 == 0 else 14.6
    half = 4.4 * (1 - (d - 7.5) / (reach - 7.5))
    if d <= reach and off <= half:
        side = (k - n) > 0
        return tone(ramp, (0.74 if side else 0.46) - 0.30 * (d - 8) / 12, int(x + 50), int(y + 50))
    return None


def helm(x, y, ramp, metal):
    y -= 3.0
    if not helmet(x, y):
        # the crest: bristles over the dome, from the brow to the nape on the right
        d = math.hypot(x - 0.5, y + 1.0); a = math.degrees(math.atan2(-(y + 1.0), x - 0.5)); u = (138 - a) / 158
        if a < -100: return None
        if 0 <= u <= 1 and 9.0 < d <= 11.4 + 7.4 * math.sin(math.pi * min(1, u * 1.15 + 0.06)) ** 0.7 * (1 - 0.35 * u):
            return tone(ramp, 0.34 + 0.055 * (d - 9.5) + (0.16 if int((a + 360) / 13) % 2 else 0) - 0.25 * u, int(x + 50), int(y + 50))
        return None
    if (-0.8 <= y <= 1.9 and abs(x) <= 8.2) or (abs(x) <= 1.4 and -0.8 <= y <= 9.5): return (20, 12, 26)      # the T of the visor
    if -3.2 <= y < -0.8: return metal[3] if x < 1.5 else metal[2]                                          # the brow band
    if y > 3.4 and int(y) % 3 == 0 and 3.4 < abs(x) < 6.6: return metal[0]                                 # breaths
    return tone(metal, light(x / 12.0, (y + 2) / 14.0) * 0.98 + (0.08 if x < -1.4 and y > 1.9 else 0), int(x + 50), int(y + 50))


def helmet(x, y):
    if y < -1: return (x / 11.6) ** 2 + ((y + 1) / 10.4) ** 2 <= 1
    return y <= 12.5 and abs(x) <= 11.6 - max(0.0, y - 3) * 0.62


def rings(x, y, ramp, metal):
    best = None
    for (cx, cy, colours, first) in ((-5.6, -4.2, metal, True), (5.6, 4.2, ramp, False)):
        dx, dy = x - cx, y - cy; d = math.hypot(dx, dy)
        if 6.4 <= d <= 11.6:
            bump = (d - 9.0) / 2.6; nx, ny = dx / d * bump, dy / d * bump
            c = tone(colours, 0.18 + light(nx, ny) * 0.86, int(x + 50), int(y + 50)); edge = d > 11.0 or d < 7.0
            # one passes over the other above, and under it below: that is what links them
            over = first == (x - y > 0)
            if best is None or over: best = (tuple(int(v * 0.62) for v in c) if edge and best is not None else c)
    return best


SYMBOL = {"poderes": sun, "heroe": helm, "medida": rings}


def shifted(rgb, hue, sat, val):
    h, s, v = colorsys.rgb_to_hsv(*(c / 255 for c in rgb)); spread = (h * 360 - 212) * 0.35
    return tuple(int(round(c * 255)) for c in colorsys.hsv_to_rgb(((hue + spread) % 360) / 360, min(1, s * sat), min(1, v * val)))


def build(theme, chroma):
    plain = Image.open(os.path.join(PACKS, "pack_magia.png")).convert("RGBA"); base = Image.open(os.path.join(PACKS, "pack_magia%s.png" % chroma)).convert("RGBA")
    out = base.copy(); hue, sat, val = THEMES[theme]; w, h = base.size; ramp, metal = RAMP[theme], METAL[chroma]
    for y in range(h):
        for x in range(w):
            r, g, b, a = plain.getpixel((x, y)); hh, ss, vv = colorsys.rgb_to_hsv(r / 255, g / 255, b / 255)
            frame = (x < 11 or x > 86) and not 63 <= y <= 101      # the iron has blue lights of its own
            if a and not frame and 175 <= hh * 360 <= 245 and ss > 0.34 and vv > 0.10:
                q = base.getpixel((x, y)); out.putpixel((x, y), shifted(q[:3], hue, sat, val) + (q[3],))
    draw = SYMBOL[theme]; at = {}
    for y in range(h):
        for x in range(w):
            dx, dy = x + 0.5 - CX, y + 0.5 - CY; d = math.hypot(dx, dy)
            if d > INNER: continue
            glow = max(0.0, 1 - d / INNER); deep = ramp[0]
            out.putpixel((x, y), tuple(int(c * (0.22 + 0.40 * (glow if (BAYER[y & 3][x & 3] / 16) < glow else glow * 0.55))) for c in deep) + (255,))
            c = draw(dx, dy, ramp, metal)
            if c is not None: at[(x, y)] = c
    for (x, y), c in at.items(): out.putpixel((x, y), tuple(c) + (255,))
    for (x, y) in at:
        for ox, oy in ((1, 0), (-1, 0), (0, 1), (0, -1)):
            q = (x + ox, y + oy)
            if q not in at and math.hypot(q[0] + 0.5 - CX, q[1] + 0.5 - CY) <= INNER + 0.5: out.putpixel(q, INK + (255,))
    return out


def main():
    check = "--check" in sys.argv; wrong = []
    for theme in THEMES:
        for chroma in ("", "_golden", "_diamond"):
            path = os.path.join(PACKS, "pack_%s%s.png" % (theme, chroma)); image = build(theme, chroma)
            if not check: image.save(path); continue
            if not os.path.exists(path) or list(Image.open(path).convert("RGBA").getdata()) != list(image.getdata()): wrong.append(path)
    if wrong: print("out of date:", *wrong, sep="\n  "); return 1
    print("ok"); return 0


if __name__ == "__main__": sys.exit(main())
