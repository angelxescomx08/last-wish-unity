#!/usr/bin/env python3
"""Status icons for the marks of the ultra combo, chain and win-the-fight cards (Domain ComboContent: Alba, Conjunción, Aferrado,
Dolor Compartido, Calor, moneda, Puño Cerrado, Sellos), drawn by code at 14x14 like the small icons of the UI kit (one object, ink
outline, light from the upper left) and added to Assets/Resources/Game/Ui/icons.png + icons.json.

Tools/ImportPythonAssets.py copies the kit's originals over them; run unique_status_icons.py and then this script after it.
Usage:
  python Tools/VfxLab/combo_status_icons.py                 # add (or redraw) the icons
  python Tools/VfxLab/combo_status_icons.py --check         # exit 1 if the atlas does not hold the current icons
  python Tools/VfxLab/combo_status_icons.py --preview DIR   # also a x12 sheet of the icons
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


def dawn(c):
    """The sun coming up over a dark hill."""
    sun = c.disc(6.5, 7.5, 4.0) & (c.y < 10); hill = c.rect(0, 10, 13, 12)
    rays = c.rect(6, 0, 7, 1) | c.pixel(1, 3) | c.pixel(2, 4) | c.pixel(12, 3) | c.pixel(11, 4)
    ink(c, sun | hill | rays); c.put(rays, hexc('#ffd35a')); c.put(sun, hexc('#ff9f3a')); c.put(c.disc(6, 7, 2.6) & sun, hexc('#ffe08a')); c.put(hill, hexc('#4b2f6a')); c.put(c.rect(0, 10, 13, 10), hexc('#ff8f6a'))


def conjunction(c):
    """Six lights in a ring round a white one."""
    pts = ((6.5, 1.8), (11, 4.2), (11, 9), (6.5, 11.4), (2, 9), (2, 4.2)); cols = ('#ff8a3a', '#6fc4ff', '#e0b45c', '#d8f6ff', '#ff86d0', '#b57aff')
    dots = [c.disc(x, y, 1.5) for x, y in pts]; mid = (np.abs(c.x - 6.5) + np.abs(c.y - 6.6)) <= 2.4; m = mid.copy()
    for d in dots:
        m |= d
    ink(c, m)
    for d, col in zip(dots, cols):
        c.put(d, hexc(col))
    c.put(mid, hexc('#ffb0e4')); px(c, [(6, 6), (7, 6), (6, 7), (7, 7)], '#ffffff')


def heart(c, x, y, s):
    dx, dy = (c.x - x) / s, (c.y - y) / s
    return (np.hypot(np.abs(dx) - 1.9, dy + 1.1) <= 2.35) | ((dy > -0.9) & (np.abs(dx) <= 4.05 - (dy + 0.9) * 0.92))


def cling(c):
    """An almost empty heart tied with a gold thread."""
    m = heart(c, 6.5, 6.5, 1.35); ink(c, m); c.put(m, hexc('#4a1420')); c.put(m & (c.y > 8), hexc('#e0443c')); c.put(m & ~shift(m, 1, 1), hexc('#a8404a'))
    th = c.line(1, 8, 12, 4) | c.line(1, 4, 12, 8); c.put(dilate(th) & ~th & ~m, hexc('#150d1a')); c.put(th, hexc('#ffd35a')); px(c, [(6, 6), (7, 6)], '#ffffff')


def shared_pain(c):
    """A heart cut in two by the same blow."""
    m = heart(c, 6.5, 6.5, 1.35); ink(c, m); c.put(m, hexc('#c42c38')); c.put(m & (c.x + c.y < 11), hexc('#ff7a70')); cut = c.line(12, 1, 1, 12); c.put(dilate(cut) & m, hexc('#150d1a')); c.put(cut, hexc('#ffffff')); px(c, [(12, 1), (1, 12)], '#ffb0a8')


def heat(c):
    """An egg over a flame."""
    fl = ((c.y >= 7) & (c.y <= 13) & (((c.x - 3) / 2.4) ** 2 + ((c.y - 11) / 4.0) ** 2 <= 1)) | (((c.x - 10.4) / 2.4) ** 2 + ((c.y - 11) / 4.0) ** 2 <= 1) | c.rect(2, 11, 11, 13)
    egg = ((c.x - 6.6) / (3.9 - np.clip(6 - c.y, 0, 6) * 0.22)) ** 2 + ((c.y - 6) / 5.6) ** 2 <= 1
    ink(c, fl | egg); c.put(fl, hexc('#e0561c')); c.put(erode(fl) | c.rect(4, 12, 9, 13), hexc('#ffc04a')); c.put(egg, hexc('#a8384a')); c.put(egg & (c.x < 7) & (c.y < 7), hexc('#e0706a')); crack = c.line(6, 3, 8, 5) | c.line(8, 5, 6, 7); c.put(crack & egg, hexc('#ffe08a'))


def coin_flip(c):
    """A gold coin with a star, in the air."""
    m = c.disc(6.5, 5.6, 4.9); lines = c.rect(3, 12, 3, 13) | c.rect(6, 12, 7, 13) | c.rect(10, 12, 10, 13)
    ink(c, m | lines); c.put(lines, hexc('#d79b34')); c.put(m, hexc('#d79b34')); c.put(m & (c.x + c.y < 13), hexc('#f0c04a')); c.put(m & ~shift(m, 1, 1), hexc('#ffe9a0')); px(c, [(6, 3), (7, 3), (4, 5), (5, 5), (6, 5), (7, 5), (8, 5), (9, 5), (6, 4), (7, 4), (6, 6), (7, 6), (5, 7), (8, 7), (5, 8), (8, 8)], '#ffffff')


def fist(c):
    """A steel fist, closed."""
    hand = c.rect(2, 3, 11, 10) & ~(c.pixel(2, 3) | c.pixel(11, 3)); cuff = c.rect(3, 11, 10, 13)
    ink(c, hand | cuff); c.put(hand, hexc('#8193c0')); c.put(hand & (c.y < 5), hexc('#e2eaff')); c.put(hand & (c.y > 8), hexc('#4c5a84'))
    for x in (4, 7, 9):
        c.put(c.rect(x, 3, x, 6), hexc('#27304c'))
    th = c.rect(2, 7, 8, 8); c.put(th, hexc('#c3d0f0')); c.put(c.rect(2, 9, 8, 9), hexc('#27304c')); c.put(cuff, hexc('#d79b34')); c.put(c.rect(3, 11, 10, 11), hexc('#ffe08a'))


def seal(c):
    """A stone disc with a lit rune."""
    m = c.disc(6.5, 6.5, 6.0); ink(c, m); c.put(m, hexc('#8a5f2a')); c.put(m & ~shift(m, 1, 1), hexc('#ffe08a')); c.put(c.disc(6.5, 6.5, 4.4), hexc('#4a3218'))
    d = np.abs(c.x - 6.5) + np.abs(c.y - 6.5); c.put((d <= 4.1) & (d > 2.4), hexc('#ffd35a')); px(c, [(6, 6), (7, 6), (6, 7), (7, 7)], '#ffffff')


ICONS = {'dawn': dawn, 'conjunction': conjunction, 'cling': cling, 'shared_pain': shared_pain, 'heat': heat, 'coin_flip': coin_flip, 'fist': fist, 'seal': seal}

if __name__ == '__main__':
    strip.ICONS = ICONS                                               # the same strip, writer and --check, with these icons
    strip.PREVIEW, strip.SCRIPT = 'combo_status.png', 'combo_status_icons.py'
    sys.exit(strip.main(__doc__))
