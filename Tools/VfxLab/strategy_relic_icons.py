#!/usr/bin/env python3
"""Relic icons for the relics of the strategy cards (Domain StrategyContent), drawn by code at 32x32 like the original relic icons (one
object, ink outline, light from the upper left, transparent background, palette of docs/art-style.md), and added to the game's relic
atlas: Assets/Resources/Game/Relics/relics.png + relics.json (keyed by relic name).

Tools/ImportPythonAssets.py rebuilds the atlas from the Python originals only; run synergy_relic_icons.py, unique_relic_icons.py,
combo_relic_icons.py and then this script after it.
Usage:
  python Tools/VfxLab/strategy_relic_icons.py                 # add (or redraw) the icons in the atlas
  python Tools/VfxLab/strategy_relic_icons.py --check         # exit 1 if the atlas does not hold the current icons
  python Tools/VfxLab/strategy_relic_icons.py --preview DIR   # also a x6 sheet of the icons
Needs Python 3.10+, numpy and Pillow.
"""
import math
import os
import sys

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)

import synergy_relic_icons as atlas  # noqa: E402
from synergy_relic_icons import S, ink, outline  # noqa: E402
from unique_relic_icons import PAPER, OAK, shade  # noqa: E402
from combo_relic_icons import GOLD, MANA, FIRE, turned, small_card, star, star_mask  # noqa: E402
from pixelkit import hexc, dilate, erode, shift  # noqa: E402
from rogue_art import K  # noqa: E402
from mage_pool_art import KG  # noqa: E402

ICE = (hexc('#2f6f9e'), hexc('#7cc8ee'), hexc('#e6fbff'))
CRIM = (KG['crim2'], KG['crim3'], KG['crim5'])
STEEL = (K['steel1'], K['steel2'], K['steel4'])
VIO = (K['violet1'], K['violet3'], K['violet4'])
BRASS = (hexc('#5a3a1c'), hexc('#b06a34'), hexc('#ffc48a'))
CLOTH = (hexc('#1f3a6e'), hexc('#3f6fc0'), hexc('#9cc4ff'))


def tick(c, x0, y0, x1, y1, col, back=None):
    l = c.line(x0, y0, x1, y1)
    if back is not None:
        c.put(dilate(l) & ~l, back)
    c.put(l, col)
    return l


def bookmark(c):
    """A closed grimoire with a red ribbon that always opens on the same page."""
    b = c.poly([(4, 5), (24, 3), (27, 26), (7, 29)]); ink(c, b); shade(c, b, *VIO); pg = c.poly([(24, 3), (27, 5), (29, 27), (27, 26)]) | c.poly([(7, 29), (27, 26), (29, 27), (9, 31)]); ink(c, pg & ~b); c.put(pg & ~b, PAPER[2]); c.put(pg & ~b & ((c.x + c.y).astype(int) % 2 == 0), PAPER[1])
    for x, y in ((6.5, 7), (22, 5.6), (24.4, 24), (9, 26.4)):
        c.put(c.disc(x, y, 1.9), GOLD[1]); c.put(c.pixel(x - 0.6, y - 0.6), K['white'])
    star(c, 15.5, 15.5, 5.2, GOLD[2]); r = c.rect(17, 2, 20, 20) & ~c.poly([(17, 21), (18.5, 17), (20.5, 21)]); ink(c, r & (c.y < 21)); c.put(r, CRIM[1]); c.put(r & (c.x < 18.2), CRIM[2])


def double_inkwell(c):
    """Two glass wells joined, one of red ink and one of cyan, and a single quill in both."""
    for x, col in ((9, (KG['crim2'], KG['crim4'])), (22, (hexc('#1f7f96'), hexc('#5fe0f4')))):
        g = c.rect(x - 7, 17, x + 7, 29) | c.rect(x - 4, 13, x + 4, 17); ink(c, g); c.put(g, hexc('#26304e')); c.put(g & ~erode(g), hexc('#8fc4dc')); i = c.rect(x - 5, 20, x + 5, 27); c.put(i, col[0]); c.put(i & (c.y < 22), col[1]); c.put(c.rect(x - 5, 18, x - 5, 26), K['white']); r = c.rect(x - 5, 12, x + 5, 13); ink(c, r); shade(c, r, *GOLD)
    f = np.zeros((S, S), bool)
    for u in np.linspace(0, 1, 26):
        f |= c.disc(11 + 14 * u, 13 - 11 * u + 2.0 * math.sin(u * 3.1), 0.7 + 2.3 * math.sin(math.pi * min(1, u * 0.9 + 0.12)))
    ink(c, f); shade(c, f, K['violet2'], K['violet3'], K['violet4']); tick(c, 10, 14, 25, 3, K['white'])


def stained_planner(c):
    """A planner with rings, a coffee stain and a shield drawn on a day."""
    m = c.rect(4, 6, 27, 29); ink(c, m); c.put(m, PAPER[3]); c.put(c.rect(4, 6, 27, 10), CRIM[1]); c.put(c.rect(4, 6, 27, 6), CRIM[2]); c.put(c.rect(4, 28, 27, 29), PAPER[1])
    for x in (8, 13, 18, 23):
        r = c.rect(x, 3, x + 1, 8); ink(c, r); c.put(r, STEEL[2])
    for y in (13, 18, 23):
        for x in (7, 12, 17, 22):
            c.put(c.rect(x, y, x + 2, y + 1), PAPER[0])
    s = (np.abs(np.hypot(c.x - 20.5, c.y - 22) - 5.0) < 1.0); c.put(s, hexc('#9a6a3c')); c.put(c.disc(26, 15, 1.0), hexc('#9a6a3c')); sh = c.poly([(6, 16), (15, 16), (15, 21), (10.5, 26), (6, 21)]); ink(c, sh); shade(c, sh, MANA[0], MANA[1], MANA[2])


def cuckoo_clock(c):
    """A wooden clock house whose little door just opened: a card looks out."""
    roof = c.poly([(15.5, 1), (30, 13), (26, 15), (5, 15), (1, 13)]); body = c.rect(6, 14, 25, 27); ink(c, roof | body); shade(c, body, OAK[0], OAK[1], OAK[2]); shade(c, roof, OAK[1], OAK[2], OAK[3])
    d = c.rect(12, 7, 19, 13); ink(c, d); c.put(d, hexc('#1a1030')); small_card(c, 15.5, 9.8, 0.0, (VIO[0], VIO[1]), 2.7, 3.7)
    f = c.disc(15.5, 21, 5.4); ink(c, f); c.put(f, PAPER[3]); c.put(np.abs(np.hypot(c.x - 15.5, c.y - 21) - 4.8) < 0.7, GOLD[1]); tick(c, 15, 21, 15, 18, K['ink']); tick(c, 15, 21, 18, 22, CRIM[1])
    for x, l in ((9, 31), (22, 29)):
        c.put(c.rect(x, 28, x, l), GOLD[1]); w = c.rect(x - 1, l - 2, x + 1, l); ink(c, w); c.put(w, GOLD[1]); c.put(c.pixel(x - 1, l - 2), GOLD[2])


def ice_tip(c):
    """A spearhead of ice on a broken shaft."""
    sh = c.line(3, 29, 13, 19) | c.line(4, 29, 14, 19) | c.line(3, 28, 12, 19); ink(c, sh); c.put(sh, OAK[1]); c.put(c.line(3, 28, 12, 19), OAK[3]); b = c.poly([(29, 2), (24, 17), (17, 20), (11, 14), (14, 7)]); ink(c, b); shade(c, b, *ICE); tick(c, 13, 18, 28, 3, K['white']); c.put(c.poly([(29, 2), (24, 17), (18, 19)]), ICE[0])
    bd = c.poly([(9, 18), (13, 14), (18, 19), (14, 23)]); ink(c, bd); shade(c, bd, *GOLD)
    for x, y in ((8, 7), (26, 24), (20, 28)):
        c.put(c.line(x - 2, y, x + 2, y) | c.line(x, y - 2, x, y + 2), ICE[1]); c.put(c.pixel(x, y), K['white'])


def snowman(c):
    """A snowman with a red scarf and a face that knows."""
    b = c.disc(15.5, 23, 8.2); h = c.disc(15.5, 11, 6.2); ink(c, b | h); shade(c, b, hexc('#8fb4d8'), hexc('#dcebfa'), K['white']); shade(c, h, hexc('#8fb4d8'), hexc('#dcebfa'), K['white'])
    hat = c.rect(10, 1, 21, 6) & ~(c.rect(10, 1, 11, 4) | c.rect(20, 1, 21, 4)); brim = c.rect(8, 5, 23, 6); ink(c, hat | brim); shade(c, hat | brim, hexc('#1a1030'), hexc('#3a2a5a'), hexc('#7a5cb0')); c.put(c.rect(12, 4, 19, 4), CRIM[2])
    s = c.rect(9, 15, 22, 17) | c.rect(18, 16, 21, 24); ink(c, s); c.put(s, CRIM[1]); c.put(s & ((c.x.astype(int) + c.y.astype(int)) % 4 == 0), CRIM[2]); c.put(c.rect(12, 9, 13, 10) | c.rect(18, 9, 19, 10), K['ink']); n = c.poly([(15, 11), (22, 12.5), (15, 13.5)]); ink(c, n); c.put(n, FIRE[1])
    c.put(c.disc(12.5, 21, 1.0) | c.disc(12.5, 25, 1.0), K['ink'])
    for a in (((5, 17), (8, 21)), ((26, 15), (23, 20))):
        tick(c, *a[0], *a[1], OAK[1], K['ink'])


def crooked_wand(c):
    """A wand bent three times; its star comes out of the wrong end."""
    pts = ((5, 28), (11, 21), (9, 16), (17, 14), (16, 8), (22, 5)); m = np.zeros((S, S), bool)
    for a, b in zip(pts, pts[1:]):
        for u in np.linspace(0, 1, 14):
            m |= c.disc(a[0] + (b[0] - a[0]) * u, a[1] + (b[1] - a[1]) * u, 1.8)
    ink(c, m); shade(c, m, OAK[0], OAK[2], OAK[3])
    for x, y in ((11, 21), (17, 14)):
        r = c.disc(x, y, 2.4); ink(c, r); shade(c, r, *GOLD)
    st = star_mask(c, 24, 6, 6.6); ink(c, st); c.put(st, hexc('#ff86d0')); c.put(star_mask(c, 23.6, 5.6, 4.0), K['white'])
    for x, y, col in ((5, 7, VIO[2]), (25, 19, hexc('#6fe0ff')), (20, 26, GOLD[2]), (12, 5, hexc('#ff86d0'))):
        c.put(c.pixel(x, y) | c.pixel(x - 1, y) | c.pixel(x + 1, y) | c.pixel(x, y - 1) | c.pixel(x, y + 1), col)


def funhouse_mirror(c):
    """A gilded mirror that shows a small card three times as big."""
    f = ((c.x - 17) / 12.5) ** 2 + ((c.y - 13.5) / 12.8) ** 2 <= 1; leg = c.rect(15, 25, 19, 30) | c.rect(10, 29, 24, 31); ink(c, f | leg); shade(c, f | leg, *GOLD); g = ((c.x - 17) / 10.0) ** 2 + ((c.y - 13.5) / 10.3) ** 2 <= 1; c.put(g, hexc('#27406a')); w = 2.4 * np.sin(c.y * 0.5)
    r = g & (np.abs(c.x - 17 - w) <= 5.4) & (np.abs(c.y - 13.5) <= 7.8); c.put(dilate(r) & g & ~r, K['ink']); c.put(r, GOLD[1]); r2 = g & (np.abs(c.x - 17 - w) <= 4.0) & (np.abs(c.y - 13.5) <= 6.4); c.put(r2, VIO[1]); c.put(r2 & (c.x - w + c.y < 29), VIO[2]); c.put((np.abs(c.x - 17 - w) + np.abs(c.y - 13.5) <= 2.8) & g, K['white'])
    c.put(g & (np.abs((c.x - 9) + (c.y - 9)) < 0.9), K['white']); small_card(c, 5, 25, -0.25, (VIO[1], VIO[2]), 2.6, 3.8)


def tab_book(c):
    """A shopkeeper's notebook on a string, with tally marks and a red line."""
    b = c.poly([(5, 4), (25, 2), (28, 27), (8, 30)]); ink(c, b); shade(c, b, hexc('#1f4a3a'), hexc('#2f7f5a'), hexc('#7fd0a0')); p = c.poly([(8, 7), (23, 5.4), (25, 24), (10, 26)]); c.put(p, PAPER[3])
    for i, x in enumerate((11, 13, 15, 17)):
        tick(c, x, 10, x + 0.6, 15, K['ink'])
    tick(c, 10, 15, 19, 10, CRIM[1]); tick(c, 11, 19, 21, 18, PAPER[0]); tick(c, 12, 22, 20, 21, CRIM[2])
    st = c.rect(22, 0, 23, 9); c.put(st, GOLD[1]); pn = c.line(24, 30, 30, 14) | c.line(25, 30, 31, 14); ink(c, pn); c.put(pn, GOLD[1]); c.put(c.line(24, 30, 25, 27), K['ink'])


def blood_quill(c):
    """A crimson feather with a drop at its tip."""
    f = np.zeros((S, S), bool)
    for u in np.linspace(0, 1, 34):
        f |= c.disc(8 + 19 * u, 23 - 20 * u + 1.8 * math.sin(u * 3), 0.6 + 4.4 * math.sin(math.pi * min(1, u * 0.86 + 0.1)))
    f &= ~(c.poly([(20, 12), (27, 17), (21, 14)]) | c.poly([(12, 9), (15, 15), (13, 15)])); ink(c, f); shade(c, f, KG['crim1'], KG['crim3'], KG['crim5']); tick(c, 7, 24, 27, 3, hexc('#ffd8c8')); n = c.poly([(9, 21), (6, 28), (12, 24)]); ink(c, n); shade(c, n, *GOLD)
    d = c.disc(5, 29, 2.0) | c.pixel(5, 26); ink(c, d); c.put(d, KG['crim4']); c.put(c.pixel(4, 28), K['white']); c.put(c.rect(10, 30, 24, 30), KG['crim3']); c.put(c.rect(24, 29, 27, 29), KG['crim3'])


def copper_still(c):
    """A copper still with a coiled neck and one drop falling twice."""
    b = c.disc(12, 20, 9.0); nk = c.poly([(8, 12), (16, 12), (15, 5), (10, 5)]); arm = c.poly([(12, 3), (27, 10), (26, 13), (12, 7)]); sp = c.rect(24, 11, 27, 20); ink(c, b | nk | arm | sp); shade(c, b | nk, *BRASS); shade(c, arm | sp, *BRASS);
    c.put(b & (np.abs(c.y - 17) < 0.7), BRASS[0]); w = c.disc(12, 21, 4.4); ink(c, w); c.put(w, hexc('#1f5a4a')); c.put(w & (c.y > 20), hexc('#5fe0a0')); c.put(c.disc(10.6, 19.6, 1.1), K['white'])
    for y, r in ((24, 1.9), (29, 1.9)):
        d = c.disc(25.5, y, r) | c.pixel(25, y - 3); ink(c, d); c.put(d, hexc('#5fe0a0')); c.put(c.pixel(24.6, y - 1), K['white'])
    fl = c.rect(7, 29, 17, 31) & (((c.x.astype(int)) % 4) < 3); c.put(fl, FIRE[1]); c.put(fl & (c.y > 30), FIRE[2])


def firefly_jar(c):
    """A jar of fireflies that glow in different places."""
    j = c.rect(6, 9, 25, 30) & ~(c.rect(6, 9, 6, 10) | c.rect(25, 9, 25, 10)); lid = c.rect(8, 3, 23, 8); ink(c, j | lid); c.put(j, hexc('#1c2a4a')); c.put(j & ~erode(j), hexc('#8fc4dc')); shade(c, lid, *GOLD); c.put(c.rect(8, 6, 23, 6), GOLD[0]); c.put(c.rect(9, 12, 9, 25), K['white'])
    for x, y, r in ((14, 15, 3.0), (20, 20, 3.4), (13, 24, 3.2), (20, 12.6, 2.0)):
        c.put(c.disc(x, y, r) & erode(j), hexc('#4a7a2a')); c.put(c.disc(x, y, r * 0.62), hexc('#c8f05a')); c.put(c.disc(x, y, r * 0.3), K['white'])
    c.put(c.rect(11, 14, 12, 14) | c.rect(16, 13, 17, 13) | c.rect(22, 18, 23, 18) | c.rect(17, 18, 18, 18), hexc('#e6fbff')); c.put(c.rect(8, 27, 23, 28), hexc('#2f5a34')); c.put(c.line(10, 27, 13, 22), hexc('#5fa04a'))


def scratched_record(c):
    """A black record with a deep scratch, the needle always in the same groove."""
    q = np.hypot(c.x - 14.5, c.y - 17); d = q <= 13.4; ink(c, d); c.put(d, hexc('#1b1826')); c.put(d & ((q.astype(int) % 3) == 0), hexc('#3a3448')); c.put(d & (np.abs(np.arctan2(c.y - 17, c.x - 14.5) + 2.3) < 0.22), hexc('#8a80a8')); lb = q <= 4.4; c.put(lb, CRIM[1]); c.put(lb & (c.x + c.y < 31), CRIM[2]); c.put(q <= 1.2, K['white'])
    pts = ((7, 8), (11, 13), (9, 17), (14, 26))
    for a, b in zip(pts, pts[1:]):
        c.put(c.line(*a, *b) & d, hexc('#e6e0ff'))
    arm = c.line(28, 3, 27, 14) | c.line(29, 3, 28, 14) | c.line(27, 14, 21, 20) | c.line(28, 14, 22, 20); ink(c, arm); c.put(arm, GOLD[1]); p = c.disc(28.5, 4, 2.4); ink(c, p); shade(c, p, *GOLD); hd = c.poly([(19, 19), (22, 18), (23, 21), (20, 22)]); ink(c, hd); c.put(hd, STEEL[2])


def student_robe(c):
    """A blue robe on a hook, with stars, two sizes too big."""
    b = c.poly([(11, 6), (20, 6), (24, 10), (30, 20), (25, 22), (22, 17), (24, 31), (7, 31), (9, 17), (6, 22), (1, 20), (7, 10)]); ink(c, b); shade(c, b, *CLOTH); c.put(c.poly([(13, 6), (18, 6), (17, 31), (14, 31)]), hexc('#16294e')); c.put(c.rect(7, 29, 24, 30) & b, GOLD[1])
    col = c.poly([(10, 6), (15.5, 12), (21, 6), (19, 4), (12, 4)]); ink(c, col); shade(c, col, *GOLD); c.put(c.line(15, 0, 15, 4) | c.line(15, 0, 18, 0), STEEL[2])
    for x, y in ((9, 25), (21, 24), (21, 14), (5, 19)):
        c.put(c.pixel(x, y) | c.pixel(x - 1, y) | c.pixel(x + 1, y) | c.pixel(x, y - 1) | c.pixel(x, y + 1), GOLD[2])


def twin_scabbard(c):
    """A belt with two scabbards crossed: a sword and an axe."""
    for x0, x1, col, li in ((6, 24, hexc('#5a2230'), hexc('#b0485a')), (25, 7, hexc('#22365a'), hexc('#4a74b0'))):
        m = np.zeros((S, S), bool)
        for u in np.linspace(0, 1, 26):
            m |= c.disc(x0 + (x1 - x0) * u, 11 + 18 * u, 2.6 - u * 0.7)
        ink(c, m); c.put(m, col); c.put(m & ~shift(m, 1, 1), li); t = c.disc(x1, 29, 2.0); c.put(t, GOLD[1])
    h = c.line(1, 5, 6, 10) | c.line(2, 5, 7, 10); ink(c, h); c.put(h, OAK[2]); g = c.line(3, 13, 10, 7) | c.line(3, 12, 9, 7); ink(c, g); c.put(g, GOLD[1]); c.put(c.disc(2, 4, 1.8), GOLD[2])
    ax = c.poly([(21, 1), (29, 3), (30, 11), (25, 9)]); hf = c.line(24, 12, 28, 7) | c.line(25, 12, 29, 7); ink(c, ax | hf); shade(c, ax, *STEEL); c.put(hf, OAK[2]); b = c.rect(1, 17, 30, 20); ink(c, b); shade(c, b, OAK[0], OAK[1], OAK[3]); bk = c.rect(12, 15, 19, 22); ink(c, bk); shade(c, bk, *GOLD); c.put(c.rect(14, 17, 17, 20), OAK[0])


def thorn_rosary(c):
    """A string of dark beads with thorns, and one red bead."""
    n = 12
    for i in range(n):
        a = -math.pi / 2 + i * 2 * math.pi / n; x, y = 15.5 + math.cos(a) * 11, 13 + math.sin(a) * 10; t = c.line(x, y, x + math.cos(a + 0.5) * 4.2, y + math.sin(a + 0.5) * 4.2); c.put(dilate(t) & ~t, K['ink']); c.put(t, hexc('#7fae6a'))
    for i in range(n):
        a = -math.pi / 2 + i * 2 * math.pi / n; x, y = 15.5 + math.cos(a) * 11, 13 + math.sin(a) * 10; b = c.disc(x, y, 2.6); ink(c, b); shade(c, b, *(CRIM if i == 1 else (hexc('#2a1c14'), OAK[1], OAK[3])))
    cr = c.rect(14, 21, 17, 31) | c.rect(11, 24, 20, 26); ink(c, cr); shade(c, cr, *GOLD); d = c.disc(15.5, 25, 1.4); c.put(d, KG['crim4'])


def bandaged_fist(c):
    """A bandaged fist with a gold spark held inside."""
    h = c.rect(7, 9, 25, 22) & ~(c.pixel(7, 9) | c.pixel(25, 9) | c.pixel(7, 22) | c.pixel(25, 22)); w = c.rect(9, 22, 22, 31); ink(c, h | w); shade(c, h | w, hexc('#8a5a44'), hexc('#d89a74'), hexc('#ffd8b4'))
    for x in (11, 16, 21):
        c.put(c.rect(x, 9, x, 14), hexc('#5a3428'))
    bd = (h | w) & (((c.y + c.x * 0.35) % 5) < 3.0) & (c.y > 13); c.put(bd, PAPER[2]); c.put(bd & ~shift(bd, 0, 1), PAPER[3]); c.put((h | w) & (((c.y + c.x * 0.35) % 5) >= 3.0) & (((c.y + c.x * 0.35) % 5) < 3.7) & (c.y > 13), PAPER[0]); th = c.rect(7, 15, 17, 18); ink(c, th & h); c.put(th, hexc('#e8b48c')); c.put(c.rect(7, 15, 17, 15), hexc('#ffd8b4'))
    for a in range(8):
        x, y = 16 + math.cos(a * math.pi / 4) * 9, 8 + math.sin(a * math.pi / 4) * 6.6
        if y < 8.5:
            c.put(c.line(16 + math.cos(a * math.pi / 4) * 5, 8 + math.sin(a * math.pi / 4) * 3.6, x, y), GOLD[2])
    s = star_mask(c, 16, 6, 4.4); ink(c, s); c.put(s, GOLD[2]); c.put(c.disc(16, 6, 1.4), K['white'])


def recruit_drum(c):
    """A field drum with its two sticks."""
    b = c.rect(4, 13, 27, 26); t = ((c.x - 15.5) / 11.8) ** 2 + ((c.y - 13) / 4.4) ** 2 <= 1; bt = ((c.x - 15.5) / 11.8) ** 2 + ((c.y - 26) / 4.4) ** 2 <= 1; ink(c, b | t | bt); shade(c, b | bt, KG['crim2'], KG['crim3'], KG['crim5'])
    for x0 in range(4, 28, 6):
        c.put((c.line(x0, 15, x0 + 3, 28) | c.line(x0 + 3, 28, x0 + 6, 15)) & (b | bt), PAPER[2])
    rim = (((c.x - 15.5) / 11.8) ** 2 + ((c.y - 14) / 4.4) ** 2 <= 1); c.put(rim & (c.y > 13), GOLD[1]); c.put(t, GOLD[1]); c.put(((c.x - 15.5) / 10.0) ** 2 + ((c.y - 12.6) / 3.2) ** 2 <= 1, PAPER[3]); lo = (bt & (c.y > 27)) & ~(((c.x - 15.5) / 11.8) ** 2 + ((c.y - 24.6) / 4.4) ** 2 <= 1); c.put(lo, GOLD[1])
    for x0, y0, x1, y1 in ((3, 2, 14, 11), (28, 3, 18, 11)):
        l = c.line(x0, y0, x1, y1) | c.line(x0, y0 + 1, x1, y1 + 1); ink(c, l); c.put(l, OAK[2]); tp = c.disc(x1, y1, 1.8); ink(c, tp); c.put(tp, OAK[3])


def roll_of_fallen(c):
    """A long scroll of names, with a medal at the end."""
    p = c.rect(8, 5, 24, 25); ink(c, p); c.put(p, PAPER[3]); c.put(c.rect(22, 5, 24, 25), PAPER[1])
    for i, y in enumerate(range(9, 24, 3)):
        l = c.rect(11, y, 19 - (i * 5) % 4, y); c.put(l, PAPER[0])
        if i < 4:
            c.put(c.rect(10, y, 20, y) & ((c.x.astype(int)) % 1 == 0) & (c.x > 10), KG['crim3']) if i % 2 == 0 else None
    for y in (3, 24):
        r = c.rect(5, y, 27, y + 3); ink(c, r); shade(c, r, OAK[1], OAK[2], OAK[3]); k = c.rect(3, y, 5, y + 3) | c.rect(27, y, 29, y + 3); ink(c, k); shade(c, k, *GOLD)
    rb = c.poly([(18, 20), (24, 20), (22, 26), (20, 26)]); ink(c, rb); c.put(rb, CRIM[1]); c.put(rb & (c.x < 20.6), CRIM[2]); md = c.disc(21, 27.5, 3.6); ink(c, md); shade(c, md, *GOLD); c.put(c.disc(21, 27.5, 1.2), K['white'])


def lead_knuckles(c):
    """Four rings of grey lead on one bar."""
    r = np.zeros((S, S), bool); hl = np.zeros((S, S), bool)
    for x, y in ((5.6, 13), (12.2, 10.4), (19, 10.4), (25.6, 13)):
        r |= c.disc(x, y, 5.0); hl |= c.disc(x, y, 2.5)
    b = c.poly([(3, 17), (28, 17), (25, 25), (6, 25)]) & ~c.poly([(9, 25), (22, 25), (19, 21), (12, 21)]); m = (r | b) & ~hl; ink(c, r | b); shade(c, m, hexc('#3a4058'), hexc('#7480a4'), hexc('#d4dcf4')); c.put(hl, hexc('#151022'))
    for x, y in ((5.6, 8.8), (12.2, 6.2), (19, 6.2), (25.6, 8.8)):
        s = c.poly([(x - 2, y + 0.6), (x + 2, y + 0.6), (x, y - 4.2)]); ink(c, s); c.put(s, hexc('#d4dcf4')); c.put(s & (c.x > x), hexc('#7480a4'))
    for x in (9, 15.5, 22):
        c.put(c.disc(x, 19.4, 1.0), GOLD[1])


def mortar(c):
    """A trowel loaded with mortar over two bricks."""
    for x0, x1, y0 in ((1, 15, 24), (17, 30, 24)):
        b = c.rect(x0, y0, x1, y0 + 7); ink(c, b); shade(c, b, hexc('#7a2f22'), hexc('#b85238'), hexc('#ef9a72'))
    mo = c.rect(1, 20, 30, 23) | c.disc(8, 20, 2.4) | c.disc(19, 20, 2.0) | c.rect(15, 23, 17, 30); ink(c, mo & (c.y < 24)); c.put(mo, hexc('#a8a49c')); c.put(mo & ~shift(mo, 0, 1), hexc('#e4e0d4'))
    t = c.poly([(2, 15), (17, 5), (20, 13)]); ink(c, t); shade(c, t, *STEEL); p = c.poly([(5, 13), (15, 5), (18, 9), (13, 14)]) | c.disc(11, 8.6, 3.0); ink(c, p); c.put(p, hexc('#a8a49c')); c.put(p & ~shift(p, 1, 1), hexc('#e4e0d4')); nk = c.line(19, 8, 22, 6) | c.line(19, 9, 22, 7); ink(c, nk); c.put(nk, STEEL[1]); h = c.line(22, 6, 29, 2) | c.line(22, 7, 29, 3) | c.line(23, 7, 30, 3); ink(c, h); c.put(h, OAK[1]); c.put(c.line(22, 6, 29, 2), OAK[3])


def oath_dagger(c):
    """A black dagger with a red gem, wet with two different bloods."""
    lx, ly = turned(c, 15.5, 15.5, -0.785); bl = (lx > -2) & (lx < 14.5) & (np.abs(ly) <= 2.7 * np.clip((14.5 - lx) / 7, 0, 1) ** 0.7); ink(c, bl); c.put(bl, hexc('#3a3450')); c.put(bl & (ly < 0), hexc('#a89cd0')); c.put(bl & (np.abs(ly) < 0.6), K['white']); c.put(bl & (lx > 8) & (ly > 0), KG['crim4']); c.put(bl & (lx > 10.5), KG['crim4'])
    g = (np.abs(lx + 3) <= 1.4) & (np.abs(ly) <= 6.4); ink(c, g); shade(c, g, *GOLD); h = (lx > -12) & (lx <= -4) & (np.abs(ly) <= 1.5); ink(c, h); c.put(h, hexc('#4a1220')); c.put(h & ((lx.astype(int) % 2) == 0), KG['crim3']); p = np.hypot(lx + 13, ly) <= 2.5; ink(c, p); shade(c, p, *GOLD); jm = np.abs(lx + 3) + np.abs(ly) <= 1.9; c.put(jm, KG['crim5'])
    for x, y, r in ((28, 11, 1.7), (30, 17, 1.3), (22, 4, 1.4)):
        d = c.disc(x, y, r) | c.pixel(x, y - r - 1); ink(c, d); c.put(d, KG['crim4'])


def fake_bill(c):
    """A banknote with the wrong smile, peeling at a corner."""
    lx, ly = turned(c, 15.5, 16, -0.2); m = (np.abs(lx) <= 14) & (np.abs(ly) <= 8); m &= ~((lx > 9) & (ly > 4 + (13 - lx) * 0.8)); ink(c, m); c.put(m, hexc('#4f8a5a')); c.put(m & (ly < -4), hexc('#7fbf84')); fr = m & ~((np.abs(lx) <= 12.2) & (np.abs(ly) <= 6.2)); c.put(fr, hexc('#cdeab0')); o = np.hypot(lx / 1.0, ly) <= 5.0; c.put(o, hexc('#cdeab0')); c.put(np.hypot(lx, ly) <= 4.0, hexc('#2f5a3a'))
    c.put((np.abs(lx + 1.5) < 0.7) & (np.abs(ly + 1.2) < 0.9), hexc('#cdeab0')); c.put((np.abs(lx - 1.7) < 0.7) & (np.abs(ly + 1.2) < 0.9), hexc('#cdeab0')); c.put((np.abs(ly - 1.4 + np.abs(lx) * 0.35) < 0.6) & (np.abs(lx) < 2.6), hexc('#cdeab0'))
    for s in (-9.5, 9):
        c.put((np.abs(lx - s) + np.abs(ly + (0 if s < 0 else 2))) <= 2.4, GOLD[1])
    cu = (lx > 7.5) & (lx <= 14) & (ly > 1.6) & (ly <= 8) & ((lx - 7) + (8 - ly) * 0.9 > 6) & ((13 - lx) * 0.8 + 4 >= ly - 0.2) & ((13 - lx) * 0.8 + 1.0 < ly); ink(c, cu); c.put(cu, PAPER[3])


def pocket_press(c):
    """A little press with its screw, and a wet copy coming out."""
    fr = c.rect(4, 4, 7, 28) | c.rect(24, 4, 27, 28) | c.rect(4, 3, 27, 6) | c.rect(2, 26, 29, 30); ink(c, fr); shade(c, fr, OAK[1], OAK[2], OAK[3]); sc = c.rect(14, 1, 17, 14); ink(c, sc); shade(c, sc, *STEEL); c.put(sc & (((c.y + c.x * 0.5).astype(int) % 2) == 0), STEEL[0]); hd = c.rect(8, 7, 23, 8); ink(c, hd); shade(c, hd, *GOLD); pl = c.rect(8, 14, 23, 17); ink(c, pl); shade(c, pl, *STEEL)
    a = c.poly([(9, 20), (22, 20), (25, 27), (6, 27)]); ink(c, a); c.put(a, PAPER[3]); c.put(a & (c.y > 25), PAPER[1]); d = np.abs((c.x - 15.5) * 0.8) + np.abs(c.y - 23.2) <= 2.6; c.put(d, VIO[1]); c.put(c.rect(9, 18, 22, 19), hexc('#1a1430'))
    for x in (10, 21):
        c.put(c.rect(x, 22, x, 23), KG['crim3'])


def beast_collar(c):
    """A spiked collar with a tag that has a slit eye on it."""
    q = np.hypot((c.x - 15.5) / 1.12, c.y - 12.5); th = np.arctan2(c.y - 12.5, (c.x - 15.5) / 1.12)
    for i in range(9):
        a = math.pi * (0.02 + i / 8 * 0.96) if i < 9 else 0; x, y = 15.5 + math.cos(a) * 12.0, 12.5 + math.sin(a) * 10.6; tip = c.poly([(x - math.sin(a) * 2, y + math.cos(a) * 2), (x + math.sin(a) * 2, y - math.cos(a) * 2), (x + math.cos(a) * 4.4, y + math.sin(a) * 4.4)]); ink(c, tip); c.put(tip, STEEL[2])
    band = (q <= 11.4) & (q >= 7.6); ink(c, band); shade(c, band, hexc('#3a1420'), hexc('#7a2a34'), hexc('#c46a5a')); c.put(band & (c.y < 9) & (np.abs(q - 9.5) < 0.6), hexc('#3a1420'))
    for i in range(1, 8, 2):
        a = math.pi * i / 8; c.put(c.disc(15.5 + math.cos(a) * 10.6, 12.5 + math.sin(a) * 9.5, 1.1), GOLD[1])
    tg = c.disc(15.5, 25.4, 5.4); ink(c, tg); shade(c, tg, *GOLD); e = ((c.x - 15.5) / 4.0) ** 2 + ((c.y - 25.4) / 2.5) ** 2 <= 1; c.put(e, KG['crim2']); c.put(((c.x - 15.5) / 2.6) ** 2 + ((c.y - 25.4) / 1.8) ** 2 <= 1, hexc('#ff5a3a')); c.put(c.rect(15, 23, 15, 27), K['ink'])


def wheelbarrow(c):
    """A wooden barrow heaped with cards."""
    for x, y, a, col in ((10, 9, -0.5, (KG['crim2'], KG['crim4'])), (22, 9, 0.5, (VIO[0], VIO[1])), (16, 6.6, 0.05, (MANA[0], MANA[1])), (13, 12, -0.2, (hexc('#1f6b4a'), hexc('#49b57a'))), (20, 12.6, 0.24, (GOLD[0], GOLD[2]))):
        small_card(c, x, y, a, col, 3.7, 5.3)
    t = c.poly([(3, 14), (28, 14), (24, 24), (9, 24)]); ink(c, t); shade(c, t, OAK[0], OAK[2], OAK[3])
    for y in (17, 20):
        c.put(t & (np.abs(c.y - y - 0.5) < 0.6), OAK[0])
    hn = c.line(24, 22, 31, 18) | c.line(24, 23, 31, 19); ink(c, hn); c.put(hn, OAK[2]); lg = c.line(22, 24, 24, 30) | c.line(23, 24, 25, 30); ink(c, lg); c.put(lg, OAK[1]); w = c.disc(8, 26, 5.2); ink(c, w); shade(c, w, *STEEL); c.put(c.disc(8, 26, 3.4), hexc('#1b1430'))
    for a in range(4):
        c.put(c.line(8, 26, 8 + math.cos(a * math.pi / 2 + 0.4) * 3.4, 26 + math.sin(a * math.pi / 2 + 0.4) * 3.4), STEEL[1])
    c.put(c.disc(8, 26, 1.4), GOLD[1])


def ash_urn(c):
    """A grey urn whose ash still holds an ember."""
    b = ((c.x - 15.5) / 10.4) ** 2 + ((c.y - 20) / 8.6) ** 2 <= 1; nk = c.rect(10, 9, 21, 13); rm = c.rect(7, 7, 24, 10); ft = c.rect(10, 27, 21, 30); ink(c, b | nk | rm | ft); shade(c, b | nk | ft, hexc('#3f3a50'), hexc('#77708c'), hexc('#c8c0dc')); shade(c, rm, *GOLD); c.put(b & (np.abs(c.y - 18.5) < 1.6), GOLD[0]); c.put(b & (np.abs(c.y - 18.5) < 0.7), GOLD[1])
    d = np.abs(c.x - 15.5) + np.abs(c.y - 18.5) <= 3.4; ink(c, d); c.put(d, FIRE[1]); c.put(np.abs(c.x - 15.5) + np.abs(c.y - 18.5) <= 1.6, FIRE[2]); a = (((c.x - 15.5) / 7.4) ** 2 + ((c.y - 7) / 2.6) ** 2 <= 1) & (c.y < 8); ink(c, a); c.put(a, hexc('#8a8496')); c.put(a & (c.y < 5.6), hexc('#c8c0dc'))
    for x, y in ((13, 4), (18, 5), (20, 1), (11, 1), (16, 2)):
        c.put(c.pixel(x, y), FIRE[2] if x % 2 else FIRE[1])
    for sx in (-1, 1):
        h = (np.abs(np.hypot(c.x - 15.5 - sx * 10.6, c.y - 16) - 3.0) < 0.9) & ((c.x - 15.5) * sx > 9.6); ink(c, h & ~b); c.put(h & ~b, hexc('#77708c'))


def vigil_lantern(c):
    """An iron lantern that burns blue the longer the night gets."""
    rg = np.abs(np.hypot(c.x - 15.5, c.y - 4) - 3.0) < 0.9; cp = c.poly([(8, 11), (23, 11), (19, 6), (12, 6)]); bs = c.rect(7, 26, 24, 29); gl = c.rect(9, 11, 22, 26); ink(c, rg | cp | bs | gl); c.put(gl, hexc('#16294e')); shade(c, cp | bs, *STEEL); c.put(rg, STEEL[1])
    c.put(c.disc(15.5, 20, 6.2) & gl, hexc('#2a5a9a')); fl = (c.y <= 25) & (c.y >= 13) & (np.abs(c.x - 15.5) <= 3.8 * np.clip((c.y - 13) / 9.0, 0, 1) ** 0.8); c.put(fl, MANA[1]); c.put(erode(fl), MANA[2]); c.put(erode(erode(fl)) & (c.y > 19), K['white'])
    for x in (9, 22):
        c.put(c.rect(x, 11, x, 26), STEEL[1])
    c.put(c.rect(15, 11, 15, 13), STEEL[0])
    for x, y in ((3, 16), (28, 14), (4, 24), (28, 23)):
        c.put(c.pixel(x, y) | c.pixel(x - 1, y) | c.pixel(x + 1, y) | c.pixel(x, y - 1) | c.pixel(x, y + 1), MANA[2])


def dowsing_rod(c):
    """A forked branch that bends down toward a glint under the ground."""
    m = np.zeros((S, S), bool)
    for a, b, k in (((3, 3), (15, 13), 1.0), ((28, 3), (16, 13), 1.0), ((15.5, 12), (15.5, 21), 1.0)):
        for u in np.linspace(0, 1, 22):
            m |= c.disc(a[0] + (b[0] - a[0]) * u, a[1] + (b[1] - a[1]) * u + math.sin(u * 3.1) * 1.2, 1.9)
    ink(c, m); shade(c, m, OAK[0], OAK[2], OAK[3])
    for x, y in ((8, 8), (23, 8)):
        lf = c.disc(x + (2 if x > 15 else -2), y - 2, 1.6); ink(c, lf); c.put(lf, hexc('#5fae5a'))
    g = c.rect(1, 25, 30, 31) & ~(c.rect(1, 25, 1, 26) | c.rect(30, 25, 30, 26)); ink(c, g); shade(c, g, hexc('#3a2a1c'), hexc('#6a4a2c'), hexc('#6fae5a')); small_card(c, 15.5, 29, 1.2, (GOLD[0], GOLD[2]), 2.6, 3.6)
    for r, col in ((3.0, GOLD[2]), (5.6, GOLD[1])):
        c.put((np.abs(np.hypot(c.x - 15.5, c.y - 24.5) - r) < 0.6) & (c.y < 25), col)


def music_box(c):
    """A small open box, its dancer a gold relic star turning on the spring."""
    b = c.poly([(3, 18), (28, 18), (26, 30), (5, 30)]); lid = c.poly([(5, 16), (26, 16), (29, 4), (2, 4)]); ink(c, b | lid); c.put(lid, KG['crim2']); c.put(erode(lid), KG['crim3']); c.put(erode(erode(lid)) & ((c.x + c.y).astype(int) % 6 == 0), KG['crim5']); shade(c, b, *VIO); c.put(c.rect(3, 18, 28, 19) & b, GOLD[1])
    k = c.rect(27, 23, 31, 24) | c.rect(30, 20, 31, 27); ink(c, k & ~b); c.put(k & ~b, GOLD[1]); c.put(c.rect(14, 23, 17, 26), GOLD[1]); c.put(c.pixel(15, 24), K['ink'])
    st = c.rect(15, 12, 15, 18); c.put(dilate(st) & ~st, K['ink']); c.put(st, STEEL[2]); s = star_mask(c, 15.5, 9.4, 6.0); ink(c, s); c.put(s, GOLD[2]); c.put(s & (c.x > 16), GOLD[1]); c.put(c.disc(15, 9, 1.3), K['white'])
    for x, y in ((6, 9), (24, 11)):
        n = c.disc(x, y, 1.5) | c.rect(int(x) + 1, int(y) - 5, int(x) + 1, int(y)) | c.rect(int(x) + 1, int(y) - 5, int(x) + 3, int(y) - 4); ink(c, n); c.put(n, K['white'])


ICONS = {
    'Marcapáginas': bookmark, 'Tintero Doble': double_inkwell, 'Agenda Manchada': stained_planner, 'Reloj de Cuco': cuckoo_clock, 'Punta de Hielo': ice_tip, 'Muñeco de Nieve': snowman, 'Varita Torcida': crooked_wand,
    'Espejo de Feria': funhouse_mirror, 'Libreta de Fiado': tab_book, 'Pluma de Sangre': blood_quill, 'Alambique de Cobre': copper_still, 'Tarro de Luciérnagas': firefly_jar, 'Disco Rayado': scratched_record, 'Bata de Estudiante': student_robe,
    'Cinto de Dos Vainas': twin_scabbard, 'Rosario de Espinas': thorn_rosary, 'Puño Vendado': bandaged_fist, 'Tambor de Reclutas': recruit_drum, 'Lista de Caídos': roll_of_fallen, 'Nudillos de Plomo': lead_knuckles, 'Argamasa': mortar, 'Daga del Juramento': oath_dagger,
    'Billete Falso': fake_bill, 'Imprenta de Bolsillo': pocket_press,
    'Collar de la Bestia': beast_collar, 'Carretilla': wheelbarrow, 'Urna de Cenizas': ash_urn, 'Farol de Vigilia': vigil_lantern, 'Vara de Zahorí': dowsing_rod, 'Caja de Música': music_box,
}

if __name__ == '__main__':
    sys.exit(atlas.main(ICONS, __doc__, 'strategy_relic_icons.py', 'strategy_relics.png'))
