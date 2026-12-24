#!/usr/bin/env python3
"""Status icons for the marks of the one-of-a-kind cards (Domain UniqueContent: Duelo, Runa, Cometa, Encadenado, Deuda,
Tregua, Estandarte), drawn by code at 14x14 like the small icons of the UI kit (one object, ink outline, light from the
upper left) and added to Assets/Resources/Game/Ui/icons.png + icons.json.

Tools/ImportPythonAssets.py copies the kit's originals over them; run this script after it.
Usage:
  python Tools/VfxLab/unique_status_icons.py                 # add (or redraw) the icons
  python Tools/VfxLab/unique_status_icons.py --check         # exit 1 if the atlas does not hold the current icons
  python Tools/VfxLab/unique_status_icons.py --preview DIR   # also a x12 sheet of the icons
Needs Python 3.10+, numpy and Pillow.
"""
import argparse
import json
import os
import sys

import numpy as np
from PIL import Image

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)

from pixelkit import Canvas, hexc, dilate, shift  # noqa: E402

ROOT = os.path.abspath(os.path.join(HERE, '..', '..'))
S = 14
INK = hexc('#150d1a')
PREVIEW, SCRIPT = 'unique_status.png', 'unique_status_icons.py'      # combo_status_icons.py sets its own


def ink(c, m):
    c.put(dilate(m) & ~m, INK)


def px(c, points, col):
    for x, y in points:
        c.put(c.rect(x, y, x, y), hexc(col))


def duel(c):
    """Two crossed swords, one of steel and one red."""
    a, b = c.line(3, 10, 11, 2), c.line(10, 10, 2, 2)
    ga, gb = c.line(2, 7, 6, 11), c.line(11, 7, 7, 11)
    ink(c, a | b | ga | gb)
    c.put(b, hexc('#e0443c')); px(c, [(2, 2), (3, 3), (4, 4)], '#ff9a86')
    c.put(gb, hexc('#d79b34')); c.put(a, hexc('#c9d6f0')); px(c, [(11, 2), (10, 3), (9, 4)], '#ffffff'); c.put(ga, hexc('#d79b34'))
    px(c, [(2, 11), (11, 11)], '#8a5a24')


def rune(c):
    """A violet sign burning on a stone."""
    stone = c.poly([(3, 2), (11, 2), (13, 7), (10, 12), (3, 12), (1, 7)])
    ink(c, stone); c.put(stone, hexc('#4b3a68')); c.put(stone & ~shift(stone, 1, 1), hexc('#7a63a0')); c.put(stone & ~shift(stone, -1, -1), hexc('#2f2347'))
    sign = c.line(7, 3, 4, 7) | c.line(4, 7, 7, 10) | c.line(7, 10, 10, 7) | c.line(10, 7, 7, 3)
    c.put(sign, hexc('#d79aff')); px(c, [(7, 6), (7, 7)], '#ffffff'); px(c, [(7, 3)], '#ffffff')


def comet(c):
    """A star falling with a violet and cyan tail."""
    tail = c.poly([(1, 1), (4, 1), (12, 8), (8, 12), (1, 4)])
    head = c.disc(9, 9, 3.4)
    ink(c, tail | head)
    c.put(tail, hexc('#8a4fd0')); c.put(tail & (c.x + c.y > 8), hexc('#4aa8e8')); px(c, [(2, 2), (3, 3), (5, 3), (3, 5)], '#d79aff')
    c.put(head, hexc('#7fe0ff')); c.put(c.disc(8.6, 8.6, 2.0), hexc('#ffffff')); px(c, [(11, 11), (10, 11), (11, 10)], '#4aa8e8')


def chain(c):
    """Two links of light, one through the other."""
    def link(x, y):
        d = np.maximum(np.abs((c.x - x) + (c.y - y)) / 1.9, np.abs((c.x - x) - (c.y - y)) / 1.15)
        return (d <= 3.0) & (d > 1.55)
    a, b = link(4.6, 9.2), link(9.0, 4.8)
    ink(c, a | b)
    c.put(a, hexc('#a35ce0')); c.put(a & ~shift(a, 1, 1), hexc('#e0b0ff')); c.put(b, hexc('#4aa8e8')); c.put(b & ~shift(b, 1, 1), hexc('#c4f0ff'))
    px(c, [(7, 7), (6, 7)], '#ffffff')


def debt(c):
    """A contract signed in blood."""
    page = c.rect(2, 1, 10, 12)
    ink(c, page); c.put(page, hexc('#e4d3ac')); c.put(page & (c.x > 9), hexc('#b49a6c')); c.put(page & (c.y > 11), hexc('#b49a6c')); c.put(page & (c.x < 3), hexc('#fbf2d8'))
    for y, x1 in ((3, 8), (5, 7)):
        c.put(c.rect(4, y, x1, y), hexc('#8a6f4a'))
    drop = c.disc(9.4, 9.6, 2.5) | c.rect(9, 5, 9, 8) | c.rect(8, 7, 10, 8)
    ink(c, drop); c.put(drop, hexc('#d5303a')); px(c, [(8, 8), (8, 9)], '#ff8f86'); px(c, [(11, 10), (10, 11)], '#8d1824')


def flag(c, dark, mid, lite, sign):
    pole = c.rect(2, 1, 3, 13)
    cloth = c.rect(4, 2, 11, 8) | c.rect(12, 3, 12, 8)
    cloth &= ~c.rect(11, 5, 13, 5)
    ink(c, pole | cloth)
    c.put(pole, hexc('#7a5030')); c.put(c.rect(2, 1, 2, 13), hexc('#b07c48')); px(c, [(2, 0), (3, 0)], '#f0c04a')
    c.put(cloth, hexc(mid)); c.put(cloth & (c.y < 3), hexc(lite)); c.put(cloth & (c.x > 7) & (c.x < 10), hexc(dark)); c.put(cloth & (c.y > 7), hexc(dark))
    if sign:
        px(c, [(6, 3), (6, 4), (6, 5), (6, 6), (6, 7), (5, 4), (7, 4)], '#ffe08a')


def truce(c):
    """A white flag."""
    flag(c, '#a9b7da', '#e6ecfb', '#ffffff', False)


def banner(c):
    """Her crimson banner with the golden cross."""
    flag(c, '#8d1824', '#c93442', '#f06a5e', True)


ICONS = {'duel': duel, 'rune': rune, 'comet': comet, 'chain': chain, 'debt': debt, 'truce': truce, 'banner': banner}


def icon(name):
    c = Canvas(S, S)
    ICONS[name](c)
    rgba = (np.clip(c.px, 0, 1) * 255 + 0.5).astype(np.uint8)
    rgba[..., 3] = np.where(c.px[..., 3] > 0.5, 255, 0)
    rgba[rgba[..., 3] == 0, :3] = 0
    return Image.fromarray(rgba, 'RGBA')


def build(atlas, meta):
    """The strip with every icon in place: names already there keep their cell, new ones go at the right end."""
    rects = dict(meta['icons'])
    out = atlas
    for name in ICONS:
        if name not in rects:
            x = max(r[0] + r[2] for r in rects.values())
            rects[name] = [x, 0, S, S]
        x, y, w, h = rects[name]
        if x + w > out.width:
            grown = Image.new('RGBA', (x + w, out.height), (0, 0, 0, 0))
            grown.paste(out, (0, 0))
            out = grown
        out = out.copy()
        out.paste(icon(name), (x, y))
    return out, dict(meta, icons=rects)


def main(doc=__doc__):
    ap = argparse.ArgumentParser(description=doc, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument('--root', default=ROOT)
    ap.add_argument('--check', action='store_true')
    ap.add_argument('--preview', default=None)
    args = ap.parse_args()
    folder = os.path.join(args.root, 'Assets', 'Resources', 'Game', 'Ui')
    png, meta_path = os.path.join(folder, 'icons.png'), os.path.join(folder, 'icons.json')
    atlas = Image.open(png).convert('RGBA')
    with open(meta_path, encoding='utf-8') as f:
        meta = json.load(f)
    out, new_meta = build(atlas, meta)
    if args.check:
        same = new_meta == meta and out.size == atlas.size and np.array_equal(np.asarray(out), np.asarray(atlas))
        print('OK' if same else 'Differs: run python Tools/VfxLab/' + SCRIPT)
        return 0 if same else 1
    out.save(png, optimize=True)
    with open(meta_path, 'w', encoding='utf-8', newline='\n') as f:
        f.write(json.dumps(new_meta, ensure_ascii=False, indent=1))
    if args.preview:
        os.makedirs(args.preview, exist_ok=True)
        sheet = Image.new('RGBA', (len(ICONS) * (S * 12 + 12), S * 12 + 12), (40, 36, 52, 255))
        for i, name in enumerate(ICONS):
            sheet.alpha_composite(icon(name).resize((S * 12, S * 12), Image.NEAREST), (i * (S * 12 + 12) + 6, 6))
        sheet.save(os.path.join(args.preview, PREVIEW))
    print('Status icons written to', png)
    return 0


if __name__ == '__main__':
    sys.exit(main())
