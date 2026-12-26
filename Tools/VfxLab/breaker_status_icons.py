#!/usr/bin/env python3
"""Status icons for the second lot of cards made to break the game (Domain BreakerContent: Multi, Crítico, Capitanes, Generales, Pira, the rule
of the turn, what the ice keeps, the loaded die), drawn by code at 14x14 like the small icons of the UI kit (one object, ink outline, light
from the upper left) and added to Assets/Resources/Game/Ui/icons.png + icons.json.

Tools/ImportPythonAssets.py copies the kit's originals over them; run unique_status_icons.py, combo_status_icons.py, strategy_status_icons.py
and then this script after it.
Usage:
  python Tools/VfxLab/breaker_status_icons.py                 # add (or redraw) the icons
  python Tools/VfxLab/breaker_status_icons.py --check         # exit 1 if the atlas does not hold the current icons
  python Tools/VfxLab/breaker_status_icons.py --preview DIR   # also a x12 sheet of the icons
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


def multi(c):
    """The × of the Multi: gold with a crimson heart."""
    x, y = np.floor(c.x), np.floor(c.y); a, b = np.abs(x - y), np.abs(x + y - 13); inside = (x >= 1) & (x <= 12) & (y >= 1) & (y <= 12); m = ((a <= 2) | (b <= 2)) & inside; ink(c, m)
    c.put(m, hexc('#f0a83a')); c.put(m & ~shift(m, 1, 1), hexc('#fff0b8')); c.put(m & ~shift(m, -1, -1), hexc('#b8541e')); r = (np.abs(x - 6.5) + np.abs(y - 6.5)) <= 2.1; c.put(r, hexc('#e0443c')); px(c, [(6, 6), (6, 5), (5, 6)], '#ffb0a0')


def crit(c):
    """A star split by a cut: a Crítico."""
    s = c.poly([(6.5, 0.5), (8.4, 4.6), (13, 5), (9.6, 8.2), (10.6, 12.8), (6.5, 10.4), (2.4, 12.8), (3.4, 8.2), (0, 5), (4.6, 4.6)]); ink(c, s); c.put(s, hexc('#ffc24a')); c.put(s & (c.x + c.y < 12), hexc('#fff0b8')); l = c.line(3, 11, 11, 3); c.put(l, hexc('#c42c38')); c.put(c.line(3, 10, 10, 3) & s, hexc('#ffffff'))


def captain(c):
    """A gold helmet with a crimson plume."""
    h = c.rect(3, 5, 10, 12) | c.rect(4, 4, 9, 4); pl = c.rect(4, 0, 11, 2) | c.rect(10, 2, 12, 6); ink(c, h | pl); c.put(pl, hexc('#c42c38')); c.put(pl & (c.y < 1), hexc('#ff8a7a')); c.put(h, hexc('#e0a83a')); c.put(h & (c.x < 5), hexc('#ffe9a8')); c.put(h & (c.x > 8), hexc('#a8702a')); c.put(c.rect(4, 7, 10, 8), hexc(INK)); c.put(c.rect(7, 7, 7, 12), hexc(INK)); px(c, [(5, 7), (9, 7)], '#8ff1ff')


def general(c):
    """The same helmet with a crown on it."""
    h = c.rect(3, 6, 10, 13) | c.rect(4, 5, 9, 5); cr = c.poly([(2, 5), (1.6, 0.4), (4.4, 2.6), (6.5, 0), (8.6, 2.6), (11.4, 0.4), (11, 5)]); ink(c, h | cr); c.put(h, hexc('#c3d0f0')); c.put(h & (c.x < 5), hexc('#ffffff')); c.put(h & (c.x > 8), hexc('#7a88b0')); c.put(c.rect(4, 8, 10, 9), hexc(INK)); c.put(c.rect(7, 8, 7, 13), hexc(INK)); px(c, [(5, 8), (9, 8)], '#ff7a4a'); c.put(cr, hexc('#ffc24a')); c.put(cr & (c.x < 5), hexc('#fff0b8')); px(c, [(6, 4), (7, 4)], '#c42c38')


def pyre(c):
    """A flame over two crossed logs."""
    l = c.line(1, 12, 12, 9) | c.line(1, 9, 12, 12) | c.line(1, 13, 12, 10); f = c.poly([(6.5, 0), (9.6, 4), (10.4, 7.6), (8.6, 10), (4.4, 10), (2.6, 7.6), (3.6, 4.4), (5, 5)]); ink(c, l | f); c.put(l, hexc('#8a5636')); c.put(f, hexc('#f0641e')); c.put(f & (c.y > 4) & (np.abs(c.x - 6.5) < 2.6), hexc('#ffc24a')); c.put(f & (c.y > 7) & (np.abs(c.x - 6.5) < 1.6), hexc('#fff6d8'))


def rule(c):
    """A stone tablet with a line that changes."""
    m = c.rect(2, 3, 11, 13) | c.rect(4, 1, 9, 3) | c.rect(3, 2, 10, 3); ink(c, m); c.put(m, hexc('#8a87a8')); c.put(m & ~shift(m, 1, 1), hexc('#cfcce8')); c.put(m & ~shift(m, -1, -1), hexc('#5c5878')); c.put(c.rect(4, 4, 9, 4) | c.rect(4, 10, 8, 10), hexc('#3a3650')); c.put(c.rect(4, 7, 9, 7), hexc('#8a47cf')); px(c, [(4, 7), (6, 7), (8, 7)], '#f0e0ff')


def ice_store(c):
    """A block of ice with a red blow inside."""
    m = c.poly([(3, 1), (10, 1), (13, 4), (13, 10), (10, 13), (3, 13), (0, 10), (0, 4)]); ink(c, m); c.put(m, hexc('#6fb8ea')); c.put(m & ~shift(m, 1, 1), hexc('#ffffff')); c.put(m & ~shift(m, -1, -1), hexc('#2f6cae')); c.put(c.line(3, 10, 10, 3) | c.line(4, 10, 10, 4), hexc('#c42c38')); c.put(c.line(4, 9, 9, 4), hexc('#ffb0a0'))


def dice(c):
    """A die that shows a six."""
    m = c.rect(1, 1, 12, 12) & ~(c.rect(1, 1, 1, 1) | c.rect(12, 1, 12, 1) | c.rect(1, 12, 1, 12) | c.rect(12, 12, 12, 12)); ink(c, m); c.put(m, hexc('#efe4c8')); c.put(m & ~shift(m, 1, 1), hexc('#ffffff')); c.put(m & ~shift(m, -1, -1), hexc('#a8906c'))
    for x in (4, 8):
        for y in (3, 6, 9):
            c.put(c.rect(x, y, x + 1, y + 1), hexc('#c42c38'))


ICONS = {'multi': multi, 'crit': crit, 'captain': captain, 'general': general, 'pyre': pyre, 'rule': rule, 'ice_store': ice_store, 'dice': dice}

if __name__ == '__main__':
    strip.ICONS = ICONS                                               # the same strip, writer and --check, with these icons
    strip.PREVIEW, strip.SCRIPT = 'breaker_status.png', 'breaker_status_icons.py'
    sys.exit(strip.main(__doc__))
