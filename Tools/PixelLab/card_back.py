"""The back of the cards and the four packs (PixelLab, create_image_pro, 2026-12-24; prompts in docs/pixellab-workflow.md).

    python Tools/PixelLab/card_back.py [--out Assets/Resources/Game/Cards]

`cards/*.png` are the takes as PixelLab gave them. The back gets the leather edge that brings it to the 140x194 of a card and is saved at
twice its size (cards are drawn at x2 and more); the packs are cut to their drawing and shown at x1 (shop) and x2 (opening).
"""
import argparse, sys
from pathlib import Path
import numpy as np
from PIL import Image

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from GildRelics import RAMPS, gild

HERE = Path(__file__).parent / "cards"
W, H = 140, 194
INK, LIGHT, DARK, LEATHER = (8, 5, 14), (46, 32, 82), (34, 24, 62), (27, 18, 48)


def rounded(x, y, r, m):
    x0, y0, x1, y1 = m, m, W - 1 - m, H - 1 - m
    if not (x0 <= x <= x1 and y0 <= y <= y1): return False
    cx, cy = min(max(x, x0 + r), x1 - r), min(max(y, y0 + r), y1 - r)
    return (x - cx) ** 2 + (y - cy) ** 2 <= r * r + 1


def back():
    art = Image.open(HERE / "back.png").convert("RGBA"); art = art.crop(art.getbbox())
    out = Image.new("RGBA", (W, H)); px = out.load()
    for y in range(H):
        for x in range(W):
            if not rounded(x, y, 5, 0): continue
            px[x, y] = (LEATHER if rounded(x, y, 3, 2) else (LIGHT if y < H // 2 else DARK) if rounded(x, y, 4, 1) else INK) + (255,)
    out.alpha_composite(art, ((W - art.width) // 2, (H - art.height) // 2))
    return out.resize((W * 2, H * 2), Image.NEAREST)


GOLD, GOLD2, CYAN, WHITE = (212, 160, 56), (150, 100, 32), (47, 196, 230), (230, 254, 255)
MOTIF = ["......ooooo......", "....ooOOOOOoo....", "...oO.......Oo...", "..oO....c....Oo..", ".oO.....c.....Oo.", ".oO.....c.....Oo.", "oO......C......Oo", "oO.....CCC.....Oo", "oO..cccCWCccc..Oo",
         "oO.....CCC.....Oo", "oO......C......Oo", ".oO.....c.....Oo.", ".oO.....c.....Oo.", "..oO....c....Oo..", "...oO.......Oo...", "....ooOOOOOoo....", "......ooooo......"]


def piles(kit):
    """The two piles of the HUD show the same back: the star in its ring, on violet (draw) and on crimson (discard)."""
    px = kit.load()
    for left, top, light, dark, star in ((294 + 4, 49 + 8, (44, 30, 82), (26, 17, 50), (CYAN, (143, 241, 255), WHITE)), (329 + 6, 49 + 8, (122, 44, 42), (84, 28, 32), (GOLD2, GOLD, (255, 236, 170)))):
        w, h = 20, 28
        for y in range(h):
            for x in range(w):
                edge = (x + 1.5 * y) / (w + 1.5 * h) + ((x + y) % 2 - .5) * .22
                px[left + x, top + y] = (light if edge < .5 else dark) + (255,)
        for x, y in ((0, 0), (w - 1, 0), (0, h - 1), (w - 1, h - 1)):
            px[left + x, top + y] = GOLD + (255,); px[left + min(max(x, 1), w - 2), top + y] = GOLD2 + (255,); px[left + x, top + min(max(y, 1), h - 2)] = GOLD2 + (255,)
        ink = {"o": GOLD2, "O": GOLD, "c": star[0], "C": star[1], "W": star[2]}
        for y, row in enumerate(MOTIF):
            for x, c in enumerate(row):
                if c in ink: px[left + 1 + x + (w - 2 - 17) // 2, top + 5 + y] = ink[c] + (255,)
    return kit


def pack(name):
    art = Image.open(HERE / f"{name}.png").convert("RGBA")
    return art.crop(art.getbbox())


def finish(art, kind, lift):
    """Its metal and leather in gold (or in diamond); the cloth, the gem and its light keep the colour of the theme."""
    a = np.asarray(art).astype(float); hsv = np.asarray(art.convert("RGB").convert("HSV")).astype(float); hue = hsv[..., 0] * 360 / 255; sat = hsv[..., 1] / 255
    metal = np.clip((.42 - sat) / .16, 0, 1)
    metal = np.maximum(metal, np.where((hue > 14) & (hue < 62), 1, 0))   # the gold of the epic pack and the rust of the iron
    bright = a.copy(); bright[..., :3] = 255 * (a[..., :3] / 255) ** lift; m = np.asarray(gild(Image.fromarray(bright.astype("uint8"), "RGBA"), RAMPS[kind])).astype(float); out = a.copy()
    out[..., :3] = a[..., :3] * (1 - metal[..., None]) + m[..., :3] * metal[..., None]
    return Image.fromarray(np.clip(np.rint(out), 0, 255).astype("uint8"), "RGBA")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(); parser.add_argument("--out", default="Assets/Resources/Game/Cards")
    out = Path(parser.parse_args().out)
    back().save(out / "back.png")
    kit = out.parent / "Ui/kit.png"; piles(Image.open(kit).convert("RGBA")).save(kit)
    for name in ("pack_acero", "pack_escudo", "pack_magia", "pack_epico"):
        im = pack(name); im.save(out / "Packs" / f"{name}.png"); print(name, im.size)
        for kind in RAMPS: finish(im, kind, 1 if name == "pack_epico" else .72).save(out / "Packs" / f"{name}_{kind}.png")
