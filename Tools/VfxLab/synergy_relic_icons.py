#!/usr/bin/env python3
"""Relic icons for the Unity combo relics (Domain SynergyContent), drawn by code at 32x32 like the original relic
icons (one object, ink outline, light from the upper left, transparent background, palette of docs/art-style.md),
and added to the game's relic atlas: Assets/Resources/Game/Relics/relics.png + relics.json (keyed by relic name).

Tools/ImportPythonAssets.py rebuilds the atlas from the Python originals only; run this script after it.
Usage:
  python Tools/VfxLab/synergy_relic_icons.py                 # add (or redraw) the icons in the atlas
  python Tools/VfxLab/synergy_relic_icons.py --check         # exit 1 if the atlas does not hold the current icons
  python Tools/VfxLab/synergy_relic_icons.py --preview DIR   # also a x6 sheet of the icons
Needs Python 3.10+, numpy and Pillow.
"""
import argparse
import json
import math
import os
import sys

import numpy as np
from PIL import Image

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)

from pixelkit import Canvas, hexc, dilate, erode  # noqa: E402
from rogue_art import K  # noqa: E402
from mage_pool_art import KG  # noqa: E402

ROOT = os.path.abspath(os.path.join(HERE, '..', '..'))
S = 32
CELL = 32
COLUMNS = 16


def outline(m):
    return dilate(m) & ~m


def ink(c, m):
    c.put(outline(m), K['ink'])


# ---------------------------------------------------------------------------------------- Sanguijuela
def leech(c):
    """A fat leech curled in an S, its sucker full of her blood; a drop hangs from it."""
    pts = []
    for i in range(15):
        u = i / 14
        x = 8 + u * 16 + math.sin(u * math.pi * 1.6) * 3
        y = 21 - math.sin(u * math.pi * 2.0) * 6 - u * 4
        pts.append((x, y, 3.8 - 1.4 * abs(u - 0.45)))
    body = np.zeros((S, S), bool)
    for x, y, r in pts:
        body |= c.disc(x, y, r)
    ink(c, body)
    c.put(body, hexc('#2f3a22'))
    c.put(body & ~erode(body) & (c.x + c.y < 30), hexc('#55663a'))
    for x, y, r in pts[1::2]:                                       # rings of its segments
        c.put(c.disc(x - 0.6, y - 0.8, r * 0.55) & body, hexc('#6f8446'))
    for x, y, r in pts[3::4]:
        c.put(c.pixel(x - 1.2, y - 1.8), hexc('#a7b86a'))
    hx, hy, _ = pts[-1]                                             # the sucker, red with blood
    mouth = c.disc(hx + 1.2, hy - 0.5, 2.4)
    c.put(outline(mouth) & ~body, K['ink'])
    c.put(mouth, KG['crim2'])
    c.put(c.disc(hx + 0.8, hy - 1.0, 1.0), KG['crim4'])
    drop = c.disc(hx + 2.5, hy + 5.5, 1.6) | c.pixel(hx + 2.5, hy + 3.2)
    ink(c, drop)
    c.put(drop, KG['crim3'])
    c.put(c.pixel(hx + 2.0, hy + 5.0), KG['crim5'])
    tail = c.disc(pts[0][0] - 1.5, pts[0][1] + 0.5, 1.8)
    c.put(tail & ~body, hexc('#2f3a22'))


# ---------------------------------------------------------------------------------------- Fuente de Hierro
def iron_fount(c):
    """An iron fountain: a riveted basin on a short column; a jet of green healing water rises from a blue ward gem."""
    base = c.rect(11, 27, 20, 29) | c.rect(13, 21, 18, 27)
    bowl = c.poly([(4, 13), (27, 13), (24, 20), (7, 20)])
    lip = c.rect(3, 11, 28, 13)
    m = base | bowl | lip
    ink(c, m)
    c.put(m, K['steel1'])
    c.put(m & (c.x < 12), K['steel2'])
    c.put(lip, K['steel2'])
    c.put(lip & (c.y < 12), K['steel3'])
    c.put(lip & (c.x < 8) & (c.y < 12), K['steel4'])
    c.put(m & (c.x > 22), K['steel0'])
    for rx in (7, 12, 19, 24):
        c.put(c.pixel(rx, 16), K['steel3'])
    gem = c.poly([(15.5, 14), (18, 16.5), (15.5, 19), (13, 16.5)])
    c.put(gem, KG['mana1'])
    c.put(gem & (c.x < 15.5) & (c.y < 16.5), KG['mana3'])
    water = c.rect(5, 11, 26, 11)
    c.put(water, KG['heal2'])
    jet = (np.abs(c.x - 15.5 - np.sin(c.y * 0.9) * 0.6) <= 1.2) & (c.y >= 2) & (c.y < 11)
    c.put(outline(jet) & ~m, KG['heal0'])
    c.put(jet, KG['heal2'])
    c.put(jet & (c.x < 15.5), KG['heal3'])
    for x, y in ((11, 5), (20, 4), (9, 8), (22, 8)):                # falling drops
        d = c.disc(x, y, 1.0)
        c.put(d, KG['heal3'])
    c.put(c.pixel(15, 2), KG['heal4'])
    plus = c.rect(24, 1, 26, 1) | c.rect(25, 0, 25, 2)               # a little "+": it heals
    c.put(plus, KG['heal4'])


# ---------------------------------------------------------------------------------------- Piedra de Eco
def echo_stone(c):
    """A smooth river stone with a carved spiral; pink echo rings ripple off it and a small flame and drop orbit it."""
    stone = ((c.x - 14) / 9.5) ** 2 + ((c.y - 18) / 8.0) ** 2 <= 1
    ink(c, stone)
    c.put(stone, K['steel1'])
    c.put(stone & (((c.x - 11) / 7.0) ** 2 + ((c.y - 15) / 5.0) ** 2 <= 1), K['steel2'])
    c.put(stone & (((c.x - 10) / 3.0) ** 2 + ((c.y - 13) / 1.6) ** 2 <= 1), K['steel3'])
    c.put(stone & (c.y > 23), K['steel0'])
    ang = np.arctan2(c.y - 18, c.x - 14)
    rr = np.hypot(c.x - 14, (c.y - 18) * 1.15)
    spiral = stone & (np.abs(((rr - ang * 1.1) % 3.5) - 1.75) < 0.5) & (rr < 6.5)
    c.put(spiral, KG['pink2'])
    c.put(spiral & (rr < 2.5), KG['pink4'])
    for k, r in enumerate((11.5, 14.5)):                            # echo rings on the right
        ring = (np.abs(np.hypot(c.x - 14, (c.y - 18) * 1.1) - r) < 0.6) & (c.x > 21) & (np.abs(c.y - 18) < 8 - k)
        c.put(ring, KG['pink3'] if k == 0 else KG['pink2'])
    fire = c.disc(25, 6, 2.0) | c.disc(25, 4.2, 1.0)
    ink(c, fire)
    c.put(fire, KG['fire2'])
    c.put(c.disc(25, 6.4, 1.0), KG['fire4'])
    drop = c.disc(5, 6.5, 1.8) | c.pixel(5, 4)
    ink(c, drop)
    c.put(drop, K['cyan2'])
    c.put(c.pixel(4.5, 6), K['cyan4'])


# ---------------------------------------------------------------------------------------- Funda de Malabarista
def juggler_sheath(c):
    """A leather sheath with three dagger hilts fanned out of it, a violet gem on its belt loop."""
    sheath = c.poly([(9, 15), (22, 15), (19, 30), (12, 30)])
    for ang, dx in ((-0.55, -3.5), (0.0, 0.0), (0.55, 3.5)):        # three hilts behind the mouth
        ux, uy = math.sin(ang), -math.cos(ang)
        bx, by = 15.5 + dx, 15
        grip = np.zeros((S, S), bool)
        for k in range(0, 9):
            grip |= c.disc(bx + ux * k, by + uy * k, 1.2)
        guard = c.line(bx - uy * 3.0 + ux * 1, by + ux * 3.0 + uy * 1, bx + uy * 3.0 + ux * 1, by - ux * 3.0 + uy * 1)
        pommel = c.disc(bx + ux * 9.5, by + uy * 9.5, 1.6)
        h = grip | dilate(guard) | pommel
        ink(c, h)
        c.put(grip, K['grip1'])
        c.put(grip & (c.x < bx + ux * 4), K['grip2'])
        c.put(dilate(guard), K['guard1'])
        c.put(guard, K['guard2'])
        c.put(pommel, K['steel2'])
        c.put(c.pixel(bx + ux * 9.5 - 0.6, by + uy * 9.5 - 0.6), K['steel4'])
    ink(c, sheath)
    c.put(sheath, hexc('#5c3424'))
    c.put(sheath & (c.x < 14), hexc('#83503a'))
    c.put(sheath & (c.x > 19), hexc('#3a1f18'))
    band = sheath & (np.abs(c.y - 18.5) < 1.2)
    c.put(band, KG['gold1'])
    c.put(band & (c.x < 13), KG['gold3'])
    tip = sheath & (c.y > 27)
    c.put(tip, K['steel1'])
    c.put(tip & (c.x < 15), K['steel3'])
    gem = c.poly([(15.5, 21), (17.5, 23.5), (15.5, 26), (13.5, 23.5)])
    ink(c, gem)
    c.put(gem, K['violet2'])
    c.put(gem & (c.x < 15.5) & (c.y < 23.5), K['violet4'])


# ---------------------------------------------------------------------------------------- Monedero de Cuero
def leather_purse(c):
    """A fat leather purse tied with a red cord, gold coins spilling out of its mouth."""
    body = ((c.x - 15.5) / 10.5) ** 2 + ((c.y - 20.5) / 9.0) ** 2 <= 1
    neck = (np.abs(c.x - 15.5) <= 4.0) & (c.y >= 8) & (c.y <= 13)
    m = body | neck
    ink(c, m)
    c.put(m, hexc('#5c3424'))
    c.put(m & (((c.x - 11) / 6.0) ** 2 + ((c.y - 17) / 5.0) ** 2 <= 1), hexc('#83503a'))
    c.put(m & (c.x > 21) | (m & (c.y > 27)), hexc('#3a1f18'))
    c.put(m & (np.abs(c.x - 15.5) < 0.6) & (c.y > 16) & (c.y < 28), hexc('#3a1f18'))
    cord = (np.abs(c.y - 12.0) < 1.0) & (np.abs(c.x - 15.5) <= 4.5)
    c.put(cord, KG['crim3'])
    c.put(c.disc(21, 13.5, 1.0) | c.pixel(22, 15), KG['crim3'])
    for x, y, w in ((12, 6, 2.6), (17.5, 5, 1.2), (20.5, 7.5, 2.4)):    # coins at its mouth
        coin = ((c.x - x) / w) ** 2 + ((c.y - y) / 2.6) ** 2 <= 1
        ink(c, coin)
        c.put(coin, KG['gold2'])
        c.put(coin & (c.x < x) & (c.y < y), KG['gold3'])
        c.put(coin & (c.x > x + w * 0.4), KG['gold1'])
    c.put(c.pixel(11, 5), K['white'])


# ---------------------------------------------------------------------------------------- Crisol
def crucible(c):
    """A clay crucible brimming with molten gold, a drop running down its side, a tiny golden card rising."""
    pot = c.poly([(6, 12), (26, 12), (23, 28), (9, 28)])
    lip = c.rect(5, 10, 27, 12)
    m = pot | lip
    ink(c, m)
    c.put(m, hexc('#5a362a'))
    c.put(m & (c.x < 12), hexc('#7a4a36'))
    c.put(m & (c.x < 9), hexc('#9a6448'))
    c.put(m & (c.x > 21), hexc('#3b2420'))
    c.put(lip, hexc('#7a4a36'))
    melt = c.rect(6, 9, 26, 10)
    c.put(melt, KG['gold3'])
    c.put(c.rect(9, 10, 14, 10), K['white'])
    run = c.rect(22, 11, 23, 17) | c.disc(22.5, 18.5, 1.3)
    c.put(run, KG['gold2'])
    c.put(c.pixel(22, 12), KG['gold3'])
    for y, w in ((17, 4), (22, 5)):                                 # bands of the crucible
        c.put(pot & (np.abs(c.y - y) < 0.6), hexc('#2a1814'))
    card = c.rect(13, 1, 19, 8)
    ink(c, card)
    c.put(card, KG['gold1'])
    c.put(c.rect(14, 2, 18, 7), KG['gold2'])
    c.put(c.rect(14, 2, 15, 4), KG['gold3'])
    c.put(c.pixel(16, 4) | c.pixel(16, 5), K['white'])


# ---------------------------------------------------------------------------------------- Corona del Solitario
def solitaire_crown(c):
    """A thin silver crown with a single great cyan gem: one of each, a deck of one."""
    band = c.rect(5, 19, 26, 25)
    spikes = c.poly([(5, 19), (7, 9), (11, 19)]) | c.poly([(10, 19), (15.5, 5), (21, 19)]) | c.poly([(20, 19), (24, 9), (26, 19)])
    m = band | spikes
    ink(c, m)
    c.put(m, K['steel2'])
    c.put(m & (c.x < 12), K['steel3'])
    c.put(spikes & (c.x < c.y * 0.5 + 4), K['steel4'])
    c.put(m & (c.x > 21), K['steel1'])
    c.put(band & (c.y > 24), K['steel0'])
    c.put(band & (np.abs(c.y - 21.5) < 0.6), K['steel1'])
    for x in (7, 24):
        c.put(c.disc(x, 9.5, 1.3), K['violet3'])
    gem = c.poly([(15.5, 10), (19.5, 15), (15.5, 21), (11.5, 15)])
    ink(c, gem)
    c.put(gem, K['cyan2'])
    c.put(gem & (c.x < 15.5), K['cyan3'])
    c.put(gem & (c.x < 14.5) & (c.y < 14), K['cyan4'])
    c.put(c.pixel(14, 12), K['white'])
    c.put(gem & (c.x > 17) & (c.y > 15), K['cyan1'])


# ---------------------------------------------------------------------------------------- Piedra Filosofal
def philosopher_stone(c):
    """The red stone of the alchemists: a faceted crimson-pink gem in a gold sigil (a ring and a triangle), a white glint."""
    ring = (np.abs(np.hypot(c.x - 15.5, c.y - 16.5) - 12.5) < 0.9)
    tri = (c.line(15.5, 4.5, 26, 23) | c.line(26, 23, 5, 23) | c.line(5, 23, 15.5, 4.5))
    sigil = ring | tri
    ink(c, sigil)
    c.put(sigil, KG['gold1'])
    c.put(sigil & (c.x + c.y < 30), KG['gold2'])
    c.put(sigil & (c.x < 10) & (c.y < 14), KG['gold3'])
    gem = c.poly([(15.5, 9), (21.5, 13.5), (19.5, 21.5), (11.5, 21.5), (9.5, 13.5)])
    ink(c, gem)
    c.put(gem, KG['crim2'])
    c.put(gem & (c.y < 14.5), KG['crim3'])
    c.put(gem & (c.x < 15.5) & (c.y >= 14.5), KG['pink2'])
    c.put(gem & (c.x > 17.5) & (c.y > 16), hexc('#3d0f14'))
    table = c.poly([(15.5, 11), (19, 13.8), (15.5, 16.5), (12, 13.8)])
    c.put(table, KG['pink3'])
    c.put(table & (c.x < 15.5) & (c.y < 13.8), KG['pink4'])
    c.put(c.pixel(13, 12) | c.pixel(14, 11), K['white'])
    for x, y in ((4, 5), (27, 6), (26, 28)):                         # sparks of the work
        c.put(c.pixel(x, y), KG['pink4'])


# ---------------------------------------------------------------------------------------- Uróboros
def ouroboros(c):
    """A serpent coiled in a ring, biting its own tail: green-gold scales, a pale belly, a pink eye."""
    r = np.hypot(c.x - 15.5, c.y - 16.5)
    ang = np.arctan2(c.y - 16.5, c.x - 15.5)
    body = (np.abs(r - 9.5) < 3.0 - 0.9 * np.clip((ang + 1.2) / 2.0, 0, 1) * (ang > -1.2))
    gap = (ang < -0.75) & (ang > -1.25)                             # where the head swallows the tail
    body &= ~gap
    head = ((c.x - 22.5) / 3.6) ** 2 + ((c.y - 7.2) / 2.8) ** 2 <= 1
    snake = body | head
    ink(c, snake)
    c.put(snake, hexc('#2e4a22'))
    c.put(snake & (r < 9.3), hexc('#4f6e2c'))
    scales = snake & (np.abs(((ang * 6.0 + r * 0.5) % 1.0) - 0.5) < 0.18)
    c.put(scales, KG['gold1'])
    c.put(snake & (r > 10.6) & (c.x + c.y < 28), KG['gold2'])
    c.put(head, hexc('#3f5f28'))
    c.put(head & (c.y < 6.6), hexc('#6b8a3a'))
    c.put(c.pixel(23, 6), KG['pink4'])
    c.put(c.pixel(24, 6), KG['pink2'])
    jaw = c.rect(19, 8, 21, 9)
    c.put(jaw, hexc('#1c2a14'))
    c.put(c.pixel(18, 9), K['white'])                                # a fang on the tail
    c.put(c.pixel(15, 16) | c.pixel(16, 17), KG['pink3'])           # the spark of the endless work in the middle


ICONS = {
    'Piedra Filosofal': philosopher_stone,
    'Uróboros': ouroboros,
    'Sanguijuela': leech,
    'Fuente de Hierro': iron_fount,
    'Piedra de Eco': echo_stone,
    'Funda de Malabarista': juggler_sheath,
    'Monedero de Cuero': leather_purse,
    'Crisol': crucible,
    'Corona del Solitario': solitaire_crown,
}


def icon(name, icons=None):
    c = Canvas(S, S)
    (icons or ICONS)[name](c)
    px = np.clip(c.px, 0, 1)
    rgba = (px * 255 + 0.5).astype(np.uint8)
    rgba[..., 3] = np.where(px[..., 3] > 0.5, 255, 0)
    rgba[rgba[..., 3] == 0, :3] = 0
    return Image.fromarray(rgba, 'RGBA')


def build(atlas, rects, icons=None):
    """The atlas and its rects with every icon in place: names already in the atlas keep their cell, new ones take the
    first free cells (the sheet grows by rows of 16 when it is full)."""
    icons = icons or ICONS
    rects = dict(rects)
    used = {(r[0] // CELL, r[1] // CELL) for n, r in rects.items() if n not in icons}
    out = atlas.copy()
    for name in icons:
        if name in rects:
            used.add((rects[name][0] // CELL, rects[name][1] // CELL))
    for name in icons:
        if name not in rects:
            i = 0
            while (i % COLUMNS, i // COLUMNS) in used:
                i += 1
            used.add((i % COLUMNS, i // COLUMNS))
            rects[name] = [(i % COLUMNS) * CELL, (i // COLUMNS) * CELL, CELL, CELL]
        x, y, w, h = rects[name]
        if y + h > out.height:
            grown = Image.new('RGBA', (out.width, y + h), (0, 0, 0, 0))
            grown.paste(out, (0, 0))
            out = grown
        out.paste(Image.new('RGBA', (w, h), (0, 0, 0, 0)), (x, y))
        out.paste(icon(name, icons), (x, y))
    return out, rects


def main(icons=None, doc=__doc__, script='synergy_relic_icons.py', preview='synergy_relics.png'):
    icons = icons or ICONS
    ap = argparse.ArgumentParser(description=doc, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument('--root', default=ROOT)
    ap.add_argument('--check', action='store_true')
    ap.add_argument('--preview', default=None)
    args = ap.parse_args()
    folder = os.path.join(args.root, 'Assets', 'Resources', 'Game', 'Relics')
    png, meta = os.path.join(folder, 'relics.png'), os.path.join(folder, 'relics.json')
    atlas = Image.open(png).convert('RGBA')
    with open(meta, encoding='utf-8') as f:
        rects = json.load(f)
    out, new_rects = build(atlas, rects, icons)
    if args.check:
        same = new_rects == rects and out.size == atlas.size and np.array_equal(np.asarray(out), np.asarray(atlas))
        print('OK' if same else 'Differs: run python Tools/VfxLab/' + script)
        return 0 if same else 1
    out.save(png, optimize=True)
    with open(meta, 'w', encoding='utf-8', newline='\n') as f:
        f.write(json.dumps(dict(sorted(new_rects.items())), ensure_ascii=False, indent=1))
    if args.preview:
        os.makedirs(args.preview, exist_ok=True)
        sheet = Image.new('RGBA', (len(icons) * (S * 6 + 12), S * 6 + 12), (40, 36, 52, 255))
        for i, name in enumerate(icons):
            sheet.alpha_composite(icon(name, icons).resize((S * 6, S * 6), Image.NEAREST), (i * (S * 6 + 12) + 6, 6))
        sheet.save(os.path.join(args.preview, preview))
    print('Relic icons written to', png)
    return 0


if __name__ == '__main__':
    sys.exit(main())
