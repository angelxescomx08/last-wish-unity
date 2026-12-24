#!/usr/bin/env python3
"""Status icons for the strategy cards (Domain StrategyContent: Citas, Maná a Deber, Brazo Contenido, Carga, Soldados, La Bestia, Acaparar, the
Página, wild magic, Armas, Heridas, false copies), drawn by code at 14x14 like the small icons of the UI kit (one object, ink outline, light
from the upper left) and added to Assets/Resources/Game/Ui/icons.png + icons.json.

Tools/ImportPythonAssets.py copies the kit's originals over them; run unique_status_icons.py, combo_status_icons.py and then this script after it.
Usage:
  python Tools/VfxLab/strategy_status_icons.py                 # add (or redraw) the icons
  python Tools/VfxLab/strategy_status_icons.py --check         # exit 1 if the atlas does not hold the current icons
  python Tools/VfxLab/strategy_status_icons.py --preview DIR   # also a x12 sheet of the icons
Needs Python 3.10+, numpy and Pillow.
"""
import os
import sys

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)

import unique_status_icons as strip  # noqa: E402
from unique_status_icons import ink, px  # noqa: E402
from pixelkit import hexc, dilate, erode, shift  # noqa: E402

INK = '#150d1a'


def calendar(c):
    """A sheet of a calendar with one day marked in gold."""
    m = c.rect(1, 3, 12, 12); rings = c.rect(3, 1, 3, 4) | c.rect(10, 1, 10, 4); ink(c, m | rings); c.put(m, hexc('#efe4c8')); c.put(c.rect(1, 3, 12, 5), hexc('#c42c38')); c.put(c.rect(1, 3, 12, 3), hexc('#ff7a70')); c.put(rings, hexc('#ffe08a'))
    for x in (3, 6, 9):
        for y in (7, 10):
            c.put(c.rect(x, y, x + 1, y), hexc('#a58f6a'))
    c.put(c.rect(8, 9, 11, 11), hexc('#d79b34')); px(c, [(9, 10), (10, 10)], '#ffffff'); c.put(c.rect(1, 12, 12, 12), hexc('#c4b48e'))


def tab(c):
    """A drop of mana with a minus sign: it is owed."""
    d = c.disc(6.5, 8.2, 4.7) | ((c.y < 8) & (c.y > 0.6) & (np.abs(c.x - 6.5) < (c.y - 0.4) * 0.56)); ink(c, d); c.put(d, hexc('#7a1f3a')); c.put(erode(d), hexc('#c42c48')); c.put(c.disc(4.8, 6.8, 1.3), hexc('#ff9aa4')); c.put(c.rect(4, 8, 9, 9), hexc('#ffffff'))


def held_arm(c):
    """A sword held back by a red band."""
    bl = c.line(3, 11, 11, 3) | c.line(4, 11, 11, 4) | c.line(3, 10, 10, 3); ink(c, bl); c.put(bl, hexc('#c3d0f0')); c.put(c.line(3, 10, 10, 3), hexc('#ffffff')); c.put(c.line(1, 9, 5, 13), hexc('#d79b34')); c.put(c.line(1, 13, 3, 11), hexc('#8a5f2a'))
    b = c.line(4, 3, 12, 11) | c.line(5, 3, 12, 10); c.put(dilate(b) & ~b, hexc(INK)); c.put(b, hexc('#e0443c')); c.put(c.line(5, 3, 12, 10), hexc('#ff8a7a'))


def charge(c):
    """A gold spark gathered between two brackets of steel."""
    s = (np.abs(c.x - 6.5) + np.abs(c.y - 6.5)) <= 3.6; ray = c.rect(6, 1, 7, 12) | c.rect(1, 6, 12, 7); ink(c, s | ray); c.put(ray, hexc('#ff9f3a')); c.put(s, hexc('#ffd35a')); c.put((np.abs(c.x - 6.5) + np.abs(c.y - 6.5)) <= 1.8, hexc('#ffffff'))
    for x0, x1, y0, y1 in ((1, 3, 1, 3), (10, 12, 1, 3), (1, 3, 10, 12), (10, 12, 10, 12)):
        e = (c.rect(x0, y0, x1, y0) if y0 < 6 else c.rect(x0, y1, x1, y1)) | (c.rect(x0, y0, x0, y1) if x0 < 6 else c.rect(x1, y0, x1, y1)); c.put(e, hexc('#8193c0'))


def soldier(c):
    """A helmet with a red plume."""
    h = c.rect(3, 5, 10, 12) | c.rect(4, 4, 9, 4); pl = c.rect(5, 1, 11, 3) | c.rect(10, 3, 12, 6); ink(c, h | pl); c.put(pl, hexc('#c42c38')); c.put(pl & (c.y < 2), hexc('#ff7a70')); c.put(h, hexc('#8193c0')); c.put(h & (c.x < 6), hexc('#c3d0f0')); c.put(h & (c.x > 9), hexc('#4c5a84'))
    c.put(c.rect(4, 7, 10, 8), hexc(INK)); c.put(c.rect(7, 7, 7, 12), hexc(INK)); px(c, [(5, 7), (9, 7)], '#ffe08a')


def beast(c):
    """A slit red eye over two fangs."""
    e = ((c.x - 6.5) / 6.2) ** 2 + ((c.y - 4.8) / 3.7) ** 2 <= 1; ink(c, e); c.put(e, hexc('#7a1020')); c.put(((c.x - 6.5) / 4.4) ** 2 + ((c.y - 4.8) / 2.7) ** 2 <= 1, hexc('#ff5a3a')); c.put(c.disc(6.5, 4.8, 1.9), hexc('#ffc04a')); c.put(c.rect(6, 2, 7, 7), hexc(INK))
    for x in (3, 10):
        t = (c.y >= 9) & (np.abs(c.x - x) <= (13.6 - c.y) * 0.42) & (c.y < 13.6); ink(c, t); c.put(t, hexc('#efe4c8')); c.put(t & (c.x < x), hexc('#ffffff'))


def hoard(c):
    """A pile of cards."""
    for i, (x, y, col, li) in enumerate(((1, 5, '#6a3fb0', '#b57aff'), (4, 3, '#1d4fa8', '#6fb8ff'), (6, 1, '#a8203a', '#ff8a7a'))):
        m = c.rect(x, y, x + 6, y + 8 - (0 if i == 2 else 1) + (3 if i == 2 else 1)); ink(c, m); c.put(m, hexc('#d79b34')); inn = c.rect(x + 1, y + 1, x + 5, y + 10 - (0 if i == 2 else 1)); c.put(inn & m, hexc(col)); c.put(inn & (c.x + c.y < x + y + 7), hexc(li))
    px(c, [(9, 6), (8, 7), (9, 7), (10, 7), (9, 8)], '#ffffff')


def quill(c):
    """A violet quill writing a gold line."""
    f = (np.abs((c.x - 7.5) + (c.y - 5.5)) < 7.4) & (np.abs((c.x - 7.5) - (6.4 - c.y)) < 2.6) & (c.y < 11); ink(c, f); c.put(f, hexc('#8a4fd0')); c.put(f & ((c.x - 7.5) - (6.4 - c.y) < 0), hexc('#c79bff')); c.put(c.line(3, 11, 11, 2), hexc('#ffffff'))
    n = c.line(2, 12, 4, 10); c.put(n, hexc('#ffe08a')); c.put(c.rect(5, 12, 12, 12), hexc('#ffd35a')); c.put(c.rect(5, 13, 12, 13), hexc(INK))


def wild(c):
    """A question mark that changes colour half way."""
    m = c.rect(4, 1, 9, 2) | c.rect(2, 2, 4, 5) | c.rect(9, 2, 11, 6) | c.rect(7, 6, 10, 7) | c.rect(5, 7, 8, 9) | c.rect(5, 11, 8, 13); ink(c, m); c.put(m, hexc('#b57aff')); c.put(m & (c.y > 4), hexc('#ff86d0')); c.put(m & (c.y > 7), hexc('#6fe0ff')); c.put(m & ~shift(m, 1, 1), hexc('#ffffff'))
    px(c, [(1, 9), (12, 9), (1, 1)], '#ffe08a')


def weapon(c):
    """A sword and an axe crossed."""
    ax = c.line(2, 12, 10, 4) | c.line(3, 12, 11, 4); hd = c.disc(10.4, 3.6, 3.2) & (c.x + c.y < 15.5) & (c.x - c.y > 3); ink(c, ax | hd); c.put(ax, hexc('#8a5f2a')); c.put(hd, hexc('#8193c0')); c.put(hd & ~shift(hd, -1, 1), hexc('#e2eaff'))
    bl = c.line(2, 2, 10, 10) | c.line(3, 2, 10, 9); ink(c, bl); c.put(bl, hexc('#e2eaff')); c.put(c.line(2, 2, 10, 10), hexc('#a9b8de')); g = c.line(8, 12, 12, 8); c.put(g, hexc('#ffd35a')); c.put(c.line(11, 11, 12, 12), hexc('#d79b34'))


def wound(c):
    """An open cut with three stitches and a drop."""
    s = (((c.x - 6.5) * 0.75 + (c.y - 6) * 0.66) / 6.6) ** 2 + (((c.x - 6.5) * -0.66 + (c.y - 6) * 0.75) / 2.3) ** 2 <= 1; ink(c, s); c.put(s, hexc('#8a1626')); c.put(erode(s), hexc('#ff5a4a'))
    for x, y in ((3, 3), (6, 6), (9, 9)):
        l = c.line(x - 1, y + 3, x + 3, y - 1); c.put(l, hexc('#efe4c8'))
    d = c.disc(11, 3.6, 1.6) | c.pixel(11, 1); ink(c, d); c.put(d, hexc('#e0443c')); px(c, [(10, 3)], '#ffb0a8')


def forged(c):
    """A card and its violet copy, not quite in line."""
    b = c.rect(4, 3, 12, 12); ink(c, b); c.put(b, hexc('#5a3a8a')); c.put(b & ((c.x.astype(int) + c.y.astype(int)) % 2 == 0), hexc('#a878f0'))
    a = c.rect(1, 1, 8, 10); ink(c, a); c.put(a, hexc('#d79b34')); c.put(c.rect(2, 2, 7, 9), hexc('#efe4c8')); px(c, [(4, 4), (5, 4), (3, 5), (4, 5), (5, 5), (6, 5), (4, 6), (5, 6)], '#c42c38'); c.put(c.rect(3, 8, 6, 8), hexc('#a58f6a'))


ICONS = {'calendar': calendar, 'tab': tab, 'held_arm': held_arm, 'charge': charge, 'soldier': soldier, 'beast': beast, 'hoard': hoard, 'quill': quill, 'wild': wild, 'weapon': weapon, 'wound': wound, 'forged': forged}

if __name__ == '__main__':
    strip.ICONS = ICONS                                               # the same strip, writer and --check, with these icons
    strip.PREVIEW, strip.SCRIPT = 'strategy_status.png', 'strategy_status_icons.py'
    sys.exit(strip.main(__doc__))
