#!/usr/bin/env python3
"""The packs that only the Unity shop sells (Sobre de Poderes, Sobre del Héroe and the ones of a strategy): Resources/Game/Cards/Packs/pack_<theme>[_golden|_diamond].png, and their keys in Cards/layout.json.

They are the Sobre de Magia of the original art with its blue turned to another colour and what is inside its ring drawn here, pixel by pixel: a burning sun, a helm with a plume and two
linked rings. The pack of each strategy (pack_medida_<strategy>, ROADS: the colours of Presentation/Data/Roads.cs) has in its ring the icon of the relic that stands for it (Domain StrategyPaths.FaceOf). Light from the upper left, one ink outline, four-tone ramps with a Bayer dither, as in docs/art-style.md.

    python3 Tools/VfxLab/export_shop_packs.py [--check]
"""
import colorsys, json, math, os, re, sys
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


# strategy: hue, saturation and value of its colour, and the relic whose icon is its seal
ROADS = {
    "multi": (48, 0.80, 1.00, "Signo de Multiplicar"),
    "fuerza": (8, 0.72, 0.98, "Cinturón de Campeón"),
    "escudo": (212, 0.42, 0.95, "Escudo de Madera"),
    "cura": (350, 0.55, 1.00, "Poción de Sangre"),
    "titan": (355, 0.80, 0.88, "Corazón de Hierro"),
    "mana": (222, 0.70, 1.00, "Ampolla de Maná"),
    "suerte": (118, 0.55, 0.92, "Trébol de Siete Hojas"),
    "azar": (286, 0.50, 1.00, "Dado de Veinte Caras"),
    "oro": (42, 0.85, 1.00, "Anillo de Oro"),
    "acaparador": (28, 0.62, 0.92, "Baraja Mágica"),
    "sacrificio": (18, 0.85, 0.92, "Urna de Cenizas"),
    "crecer": (92, 0.62, 0.90, "Cuaderno de Prácticas"),
    "rafaga": (190, 0.62, 1.00, "Fila de Fichas"),
    "mano": (258, 0.42, 1.00, "Tercera Mano"),
    "males": (300, 0.60, 0.90, "Grillete"),
    "cero": (172, 0.30, 0.96, "Caja de Karuta"),
    "engano": (268, 0.62, 0.95, "Ojo del Mandato"),
    "remate": (0, 0.70, 0.95, "Silbato de Hojalata"),
    "veneno": (84, 0.80, 0.88, "Frasco de Veneno"),
    "dagas": (204, 0.22, 0.92, "Dagas Gemelas"),
    "combo": (328, 0.62, 1.00, "Máscara de Arlequín"),
    "spoil": (34, 0.40, 0.82, "Saco de Trapos"),
    "falsificadora": (156, 0.45, 0.90, "Imprenta de Bolsillo"),
    "elementos": (24, 0.72, 1.00, "Rueda de los Elementos"),
    "relojeria": (46, 0.50, 0.92, "Reloj sin Agujas"),
    "invierno": (196, 0.48, 1.00, "Cristal de Escarcha"),
    "fury": (4, 0.88, 0.92, "Yelmo del Berserker"),
    "endure": (142, 0.50, 0.85, "Muñequera"),
    "martirio": (342, 0.72, 0.82, "Rosario de Espinas"),
    "carga": (56, 0.72, 1.00, "Puño Vendado"),
    "legion": (218, 0.55, 0.86, "Estandarte de la Legión"),
    "grimorio": (274, 0.45, 0.92, "Marcapáginas"),
    "arsenal": (210, 0.28, 0.82, "Cinto de Dos Vainas"),
    "void": (252, 0.62, 0.88, "Reloj de Agua"),
    "deuda": (236, 0.55, 0.95, "Libreta de Fiado"),
    "salvaje": (312, 0.62, 1.00, "Varita Torcida"),
    "bestia": (22, 0.60, 0.80, "Collar de la Bestia"),
    "singular": (282, 0.30, 1.00, "Pieza Única"),
}
RELICS = os.path.join(HERE, "..", "..", "Assets", "Resources", "Game", "Relics")
SYMBOL = {"poderes": sun, "heroe": helm, "medida": rings}


def shifted(rgb, hue, sat, val):
    h, s, v = colorsys.rgb_to_hsv(*(c / 255 for c in rgb)); spread = (h * 360 - 212) * 0.35
    return tuple(int(round(c * 255)) for c in colorsys.hsv_to_rgb(((hue + spread) % 360) / 360, min(1, s * sat), min(1, v * val)))


ROADS_ = {"medida_" + k: v for k, v in ROADS.items()}


def tint(theme): hue, sat, val, _ = ROADS_[theme]; return hue, 0.35 + 0.75 * sat, 0.78 + 0.22 * val


def seal(out, theme):
    """The icon of a relic in the ring, over a light of the colour of the strategy."""
    hue, sat, val, name = ROADS_[theme]; deep = tuple(int(c * 255) for c in colorsys.hsv_to_rgb(hue / 360, min(1, sat * 1.05), 0.62 * val))
    x0, y0, w, h = json.load(open(os.path.join(RELICS, "relics.json"), encoding="utf-8"))[name]; icon = Image.open(os.path.join(RELICS, "relics.png")).convert("RGBA").crop((x0, y0, x0 + w, y0 + h))
    for y in range(out.height):
        for x in range(out.width):
            d = math.hypot(x + 0.5 - CX, y + 0.5 - CY)
            if d > INNER: continue
            glow = max(0.0, 1 - d / INNER); k = 0.20 + 0.62 * (glow if (BAYER[y & 3][x & 3] / 16) < glow else glow * 0.55); out.putpixel((x, y), tuple(int(c * k) for c in deep) + (255,))
    box = icon.getbbox(); icon = icon.crop(box); at = (int(round(CX - icon.width / 2)), int(round(CY - icon.height / 2)))
    for y in range(icon.height):
        for x in range(icon.width):
            q = icon.getpixel((x, y))
            if q[3] > 127 and math.hypot(at[0] + x + 0.5 - CX, at[1] + y + 0.5 - CY) <= INNER + 0.8: out.putpixel((at[0] + x, at[1] + y), q[:3] + (255,))


def build(theme, chroma):
    plain = Image.open(os.path.join(PACKS, "pack_magia.png")).convert("RGBA"); base = Image.open(os.path.join(PACKS, "pack_magia%s.png" % chroma)).convert("RGBA")
    out = base.copy(); hue, sat, val = THEMES[theme] if theme in THEMES else tint(theme); w, h = base.size; ramp, metal = RAMP.get(theme), METAL[chroma]
    for y in range(h):
        for x in range(w):
            r, g, b, a = plain.getpixel((x, y)); hh, ss, vv = colorsys.rgb_to_hsv(r / 255, g / 255, b / 255)
            frame = (x < 11 or x > 86) and not 63 <= y <= 101      # the iron has blue lights of its own
            if a and not frame and 175 <= hh * 360 <= 245 and ss > 0.34 and vv > 0.10:
                q = base.getpixel((x, y)); out.putpixel((x, y), shifted(q[:3], hue, sat, val) + (q[3],))
    if theme in ROADS_: seal(out, theme); return out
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
    layout = os.path.join(PACKS, "..", "layout.json"); text = open(layout, encoding="utf-8").read(); keys = ["acero", "escudo", "magia", "epico"] + list(THEMES) + list(ROADS_)
    now = re.sub(r'"packs": \{[^}]*\}', '"packs": {\n' + ",\n".join('  "%s": "Cards/Packs/pack_%s"' % (k, k) for k in keys) + "\n }", text)
    if now != text:
        if check: wrong.append(layout)
        else: open(layout, "w", encoding="utf-8", newline="\n").write(now)
    for theme in list(THEMES) + list(ROADS_):
        for chroma in ("", "_golden", "_diamond"):
            path = os.path.join(PACKS, "pack_%s%s.png" % (theme, chroma)); image = build(theme, chroma)
            if not check: image.save(path); continue
            if not os.path.exists(path) or list(Image.open(path).convert("RGBA").getdata()) != list(image.getdata()): wrong.append(path)
    if wrong: print("out of date:", *wrong, sep="\n  "); return 1
    print("ok"); return 0


if __name__ == "__main__": sys.exit(main())
