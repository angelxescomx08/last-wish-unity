#!/usr/bin/env python3
"""Relic icons for the relics of the ultra combo, chain and win-the-fight cards (Domain ComboContent), drawn by code at 32x32 like
the original relic icons (one object, ink outline, light from the upper left, transparent background, palette of
docs/art-style.md), and added to the game's relic atlas: Assets/Resources/Game/Relics/relics.png + relics.json (keyed by relic name).

Tools/ImportPythonAssets.py rebuilds the atlas from the Python originals only; run synergy_relic_icons.py,
unique_relic_icons.py and then this script after it.
Usage:
  python Tools/VfxLab/combo_relic_icons.py                 # add (or redraw) the icons in the atlas
  python Tools/VfxLab/combo_relic_icons.py --check         # exit 1 if the atlas does not hold the current icons
  python Tools/VfxLab/combo_relic_icons.py --preview DIR   # also a x6 sheet of the icons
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
from pixelkit import hexc, dilate, erode, shift  # noqa: E402
from rogue_art import K  # noqa: E402
from mage_pool_art import KG  # noqa: E402

GOLD = (KG['gold1'], KG['gold2'], KG['gold3'])
MANA = (hexc('#1d4fa8'), hexc('#3f8ff0'), hexc('#a9dcff'))
FIRE = (KG['fire1'], KG['fire3'], KG['fire5'])


def turned(c, x, y, a):
    dx, dy = c.x - x, c.y - y
    return dx * math.cos(a) + dy * math.sin(a), -dx * math.sin(a) + dy * math.cos(a)


def small_card(c, x, y, a, face, w=4.6, h=6.6):
    lx, ly = turned(c, x, y, a); m = (np.abs(lx) <= w) & (np.abs(ly) <= h)
    ink(c, m); c.put(m, GOLD[1]); inn = (np.abs(lx) <= w - 1.1) & (np.abs(ly) <= h - 1.1); c.put(inn, face[0]); c.put(inn & (lx + ly < 0), face[1])
    c.put((np.abs(lx) + np.abs(ly) <= 1.8) & inn, K['white'])
    return m


def third_hand(c):
    """A wooden hand on a brass rod, a third one, that holds a card for later."""
    rod = c.rect(14, 23, 17, 31); foot = c.rect(8, 28, 23, 30); ink(c, rod | foot); shade(c, rod | foot, *GOLD)
    small_card(c, 21, 8, 0.32, (KG['crim2'], KG['crim4']), 5.0, 7.4)
    palm = c.poly([(8, 13), (21, 14), (21, 22), (18, 25), (12, 25), (8, 21)]); ink(c, palm)
    fingers = np.zeros((S, S), bool)
    for x0, y0, x1, y1 in ((9, 14, 6, 6), (12, 13, 11, 3), (16, 14, 23, 13), (18, 17, 25, 17)):
        for u in np.linspace(0, 1, 10):
            fingers |= c.disc(x0 + (x1 - x0) * u, y0 + (y1 - y0) * u, 1.8)
    m = palm | fingers; ink(c, m); shade(c, m, OAK[1], OAK[2], OAK[3])
    for x, y in ((7.6, 10), (11.5, 8.5), (20, 13.5), (21.8, 17), (10, 15), (13, 14.4)):
        j = c.disc(x, y, 1.1); c.put(j, OAK[0]); c.put(c.pixel(x - 0.4, y - 0.4), GOLD[1])
    c.put(c.rect(12, 23, 18, 24), GOLD[1]); c.put(c.rect(12, 23, 14, 23), GOLD[2])


def false_key(c):
    """A gold key whose teeth are a bent wire, with a violet eye that winks in its bow."""
    lx, ly = turned(c, 16, 16, 0.78)
    bow = np.hypot(lx + 8, ly) <= 6.2; hole = np.hypot(lx + 8, ly) <= 3.2; shaft = (lx > -3) & (lx <= 13) & (np.abs(ly) <= 1.5)
    teeth = ((np.abs(lx - 11.5) <= 1.1) & (ly > 0) & (ly <= 6.2)) | ((np.abs(lx - 7.6) <= 1.1) & (ly > 0) & (ly <= 4.4)) | ((np.abs(ly - 5.4) <= 0.9) & (lx > 11) & (lx < 15))
    m = (bow & ~hole) | shaft | teeth; ink(c, bow | m); shade(c, m, *GOLD); c.put(teeth, K['steel2']); c.put(teeth & ~shift(teeth, 1, 1), K['steel4'])
    c.put(hole, hexc('#1a1030')); eye = (np.abs(lx + 8) / 2.9 + np.abs(ly) / 1.9) <= 1; c.put(eye, K['violet3']); c.put(np.hypot(lx + 8, ly) < 0.9, K['white'])
    for x, y in ((26, 8), (6, 25)):
        c.put(c.pixel(x, y) | c.pixel(x - 1, y) | c.pixel(x + 1, y) | c.pixel(x, y - 1) | c.pixel(x, y + 1), K['violet4'])


def old_lamp(c):
    """A dusty brass lamp with a wisp of violet light and a star in it."""
    body = (((c.x - 14.5) / 10.0) ** 2 + ((c.y - 20) / 5.6) ** 2 <= 1); spout = c.poly([(21, 17), (30, 11), (31, 14), (24, 22)]); foot = c.poly([(10, 25), (19, 25), (21, 29), (8, 29)])
    lid = c.poly([(9, 15), (20, 15), (16, 11), (13, 11)]) | c.disc(14.5, 9.8, 1.6); handle = (np.abs(np.hypot((c.x - 5), (c.y - 19) * 1.1) - 4.0) < 1.1) & (c.x < 7)
    m = body | spout | foot | lid | handle; ink(c, m); shade(c, m, *GOLD); c.put(body & (((c.x - 11) / 4.0) ** 2 + ((c.y - 18) / 1.6) ** 2 <= 1), KG['gold3']); c.put(body & (np.abs(c.y - 21.5) < 0.7), GOLD[0])
    wisp = np.zeros((S, S), bool)
    for u in np.linspace(0, 1, 16):
        wisp |= c.disc(30 - 5.5 * u + 2.4 * math.sin(u * 6), 10 - u * 7.5, 0.9 + 1.7 * u)
    wisp &= ~spout; ink(c, wisp & (c.x < 32)); c.put(wisp, K['violet2']); c.put(wisp & ~shift(wisp, 1, 1), K['violet4'])
    c.put(c.disc(25, 4, 1.2), K['white']); c.put(c.pixel(25, 1) | c.pixel(22, 4) | c.pixel(28, 4), KG['gold3'])


def paper_phoenix(c):
    """An origami bird folded from a card, wings raised, rising out of its own fire."""
    fl = np.zeros((S, S), bool)
    for x, h, w in ((8, 9, 3.2), (12, 13, 3.4), (16, 11, 3.6), (20, 13, 3.4), (24, 9, 3.2)):
        fl |= (c.y <= 31) & (c.y >= 31 - h) & (np.abs(c.x - x) <= w * np.clip((c.y - 31 + h) / h, 0, 1) ** 0.6)
    ink(c, fl); c.put(fl, FIRE[0]); c.put(erode(fl), FIRE[1]); c.put(erode(erode(fl)) & (c.y > 25), FIRE[2])
    parts = (([(0, 3), (13, 13), (13, 21)], PAPER[2]), ([(0, 3), (8, 4), (14, 14)], PAPER[3]), ([(31, 3), (18, 13), (18, 21)], PAPER[1]), ([(31, 3), (23, 4), (17, 14)], PAPER[2]),
             ([(15.5, 11), (11, 19), (15.5, 27)], PAPER[3]), ([(15.5, 11), (20, 19), (15.5, 27)], PAPER[1]), ([(14, 14), (17, 14), (19, 3), (16, 4)], PAPER[3]), ([(16, 4), (19, 2), (24, 6), (19, 7)], PAPER[2]))
    whole = np.zeros((S, S), bool)
    for p, _ in parts:
        whole |= c.poly(p)
    ink(c, whole)
    for p, col in parts:
        m = c.poly(p); c.put(m, col); c.put(m & ~shift(m, -1, -1), PAPER[0])
    beak = c.poly([(21, 4.5), (25, 6.5), (20, 7)]); c.put(beak, GOLD[1]); c.put(c.pixel(19, 4), K['ink'])
    for x0, x1 in ((0, 5), (27, 31)):                                 # the tips already burn
        t = whole & (c.x >= x0) & (c.x <= x1) & (c.y < 9); c.put(t, FIRE[1]); c.put(t & (c.y < 5), FIRE[2])
    for x, y in ((3, 13), (28, 14), (9, 1)):
        c.put(c.pixel(x, y), FIRE[1])


def early_offering(c):
    """A stone altar with a violet power card burning on it before anyone comes."""
    slab = c.rect(3, 22, 28, 25); block = c.poly([(6, 26), (25, 26), (27, 30), (4, 30)]); ink(c, slab | block); shade(c, slab | block, K['steel0'], K['steel1'], K['steel2']); c.put(c.rect(3, 22, 28, 22), K['steel3'])
    for x in (10, 15, 20):
        c.put(c.rect(x, 27, x + 1, 28), K['violet3'])
    fl = np.zeros((S, S), bool)
    for x, h, w in ((8, 9, 3.0), (12, 15, 3.4), (20, 15, 3.4), (24, 9, 3.0), (16, 20, 3.6)):
        fl |= (c.y <= 22) & (c.y >= 22 - h) & (np.abs(c.x - x) <= w * np.clip((c.y - 22 + h) / h, 0, 1) ** 0.7)
    ink(c, fl); c.put(fl, FIRE[0]); c.put(erode(fl), FIRE[1])
    m = c.rect(11, 6, 20, 20); ink(c, m); c.put(m, GOLD[1]); inn = c.rect(12, 7, 19, 19); c.put(inn, K['violet1']); c.put(inn & (c.x + c.y < 27), K['violet3']); plus = c.rect(15, 10, 16, 16) | c.rect(13, 12, 18, 13); c.put(plus, K['white'])
    c.put(m & (c.y > 17 + np.sin(c.x * 1.7)), FIRE[2])


def crystal_funnel(c):
    """A crystal funnel with a gold ring: two drops of mana go in, a bigger one comes out."""
    cone = c.poly([(3, 9), (28, 9), (19, 20), (12, 20)]); neck = c.poly([(13, 20), (18, 20), (17, 25), (14, 25)]); ink(c, cone | neck)
    c.put(cone | neck, hexc('#3b6f9e')); c.put((cone | neck) & (c.x < 15), hexc('#8fd0ee')); c.put(cone & (np.abs((c.x - 6) - (c.y - 9) * 0.8) < 1.1), K['white']); c.put(cone & (c.y > 12) & (c.x > 15), MANA[1]); c.put(cone & (np.abs(c.y - 12) < 0.6) & (c.x > 6) & (c.x < 25), MANA[2])
    ring = c.rect(2, 7, 29, 9); ink(c, ring); shade(c, ring, *GOLD); r2 = c.rect(11, 19, 20, 21); ink(c, r2); shade(c, r2, *GOLD)
    for x, y, r in ((10, 3, 1.7), (20, 2.6, 1.7), (15.5, 28.5, 2.6)):
        d = c.disc(x, y, r) | ((c.y < y) & (c.y > y - r * 2.1) & (np.abs(c.x - x) < (c.y - y + r * 2.1) * 0.45)); ink(c, d); c.put(d, MANA[1]); c.put(c.disc(x - 0.6, y - 0.4, r * 0.5), MANA[2])


def perpetual_wheel(c):
    """A gold wheel whose spokes are cards chasing one another round a cyan gem."""
    q = np.hypot(c.x - 15.5, c.y - 15.5); th = np.arctan2(c.y - 15.5, c.x - 15.5)
    rim = (q <= 14.6) & (q >= 11.4); ink(c, q <= 14.6); c.put(q < 11.4, hexc('#1a1430')); shade(c, rim, *GOLD); c.put(rim & (((th / (2 * math.pi) * 16) % 1) < 0.16), GOLD[0])
    for i in range(4):
        a = i * math.pi / 2 + 0.5; x, y = 15.5 + math.cos(a) * 7.0, 15.5 + math.sin(a) * 7.0
        small_card(c, x, y, a + 0.25, ((KG['crim2'], KG['crim4']), (MANA[0], MANA[1]), (K['violet1'], K['violet3']), (hexc('#1f6b4a'), hexc('#49b57a')))[i], 2.6, 3.9)
    hub = c.disc(15.5, 15.5, 3.0); ink(c, hub); c.put(hub, K['cyan2']); c.put(c.disc(14.8, 14.8, 1.5), K['cyan4'])
    for a in (0.0, math.pi):
        x, y = 15.5 + math.cos(a - 1.9) * 13, 15.5 + math.sin(a - 1.9) * 13; c.put(c.disc(x, y, 1.0), K['white'])


def heart_mask(c, x, y, s):
    dx, dy = (c.x - x) / s, (c.y - y) / s
    return (np.hypot(np.abs(dx) - 1.9, dy + 1.1) <= 2.35) | ((dy > -0.9) & (np.abs(dx) <= 4.05 - (dy + 0.9) * 0.92))


def glass_heart(c):
    """A heart of clear glass, cracked across, with a red spark burning inside."""
    m = heart_mask(c, 15.5, 15.5, 3.35); ink(c, m); c.put(m, hexc('#6fa9c8')); c.put(erode(m), hexc('#a9d9ea')); c.put(erode(m) & (c.x + c.y > 33), hexc('#7fb6d2')); c.put(m & ~shift(m, 1, 1), K['white'])
    core = heart_mask(c, 15.5, 16.5, 1.7); c.put(core, KG['crim3']); c.put(heart_mask(c, 15.0, 16.0, 1.0), KG['crim5'])
    pts = ((20, 5), (17, 10), (20, 14), (14, 18), (17, 23), (14, 28))
    for a, b in zip(pts, pts[1:]):
        l = c.line(*a, *b) & m; c.put(shift(l, 1, 0) & m, hexc('#3b6f8e')); c.put(l, K['white'])
    c.put((np.hypot(c.x - 8.5, c.y - 9) < 2.0), K['white'])
    for x, y in ((28, 25), (30, 21), (25, 29)):
        s = c.poly([(x - 1.6, y), (x + 0.4, y - 1.8), (x + 1.4, y + 1.2)]); ink(c, s & ~m); c.put(s & ~m, hexc('#a9d9ea'))


def counted_sand(c):
    """An hourglass with three gold grains above and a skull forming in the sand below."""
    top, bot = c.rect(6, 1, 25, 4), c.rect(6, 27, 25, 30); glass = c.poly([(8, 5), (23, 5), (22, 11), (17, 15.5), (22, 20), (23, 26), (8, 26), (9, 20), (14, 15.5), (9, 11)])
    posts = c.rect(6, 4, 7, 27) | c.rect(24, 4, 25, 27); ink(c, top | bot | glass | posts); c.put(glass, hexc('#22304a')); c.put(glass & ~erode(glass), hexc('#8fc4dc')); shade(c, top | bot, *GOLD); c.put(posts, GOLD[0]); c.put(posts & (c.x < 7), GOLD[1])
    for x, y in ((12.5, 10), (15.5, 8), (18.5, 10)):
        d = c.disc(x, y, 1.6); c.put(outline(d), K['ink']); c.put(d, GOLD[1]); c.put(c.pixel(x - 0.6, y - 0.6), K['white'])
    c.put(c.rect(15, 13, 16, 19), GOLD[2]); sand = erode(glass) & (c.y > 20.5 + np.abs(c.x - 15.5) * 0.25); c.put(sand, KG['crim2']); c.put(sand & ~shift(sand, 0, 1), KG['crim4'])
    sk = c.disc(15.5, 22.6, 2.5) | c.rect(14, 24, 17, 25); c.put(sk, K['white']); c.put(c.pixel(14.5, 22.6) | c.pixel(16.6, 22.6) | c.pixel(15.5, 25), K['ink'])


def black_bandage(c):
    """A roll of black bandage with a red stain and an end that floats like smoke."""
    tail = np.zeros((S, S), bool)
    for u in np.linspace(0, 1, 26):
        x, y = 20 + 8.5 * u, 23 - 18 * u + 2.0 * math.sin(u * 7); tail |= (np.abs(c.x - x) <= 1.8) & (np.abs(c.y - y) <= 2.2)
    ink(c, tail); c.put(tail, hexc('#3a3448')); c.put(tail & ~shift(tail, 1, 1), hexc('#6d6484')); c.put(tail & (c.y < 8), hexc('#59407c'))
    body = (((c.x - 13) / 10.5) ** 2 + ((c.y - 11) / 5.0) ** 2 <= 1) | ((np.abs(c.x - 13) <= 10.5) & (c.y >= 11) & (c.y <= 23)) | (((c.x - 13) / 10.5) ** 2 + ((c.y - 23) / 5.0) ** 2 <= 1)
    ink(c, body); shade(c, body, hexc('#1b1826'), hexc('#38324a'), hexc('#6d6484'))
    for y in (15, 19, 23):
        c.put(body & (np.abs(c.y - y - ((c.x - 13) / 10.5) ** 2 * -2.5 - 1.5) < 0.6), hexc('#1b1826'))
    lid = ((c.x - 13) / 9.2) ** 2 + ((c.y - 11) / 3.9) ** 2; c.put(lid <= 1, hexc('#4a4260')); c.put(np.abs(lid - 0.55) < 0.12, hexc('#1b1826')); c.put(lid <= 0.12, K['ink'])
    stain = (((c.x - 9.5) / 4.2) ** 2 + ((c.y - 20) / 3.4) ** 2 <= 1) & body; c.put(stain, KG['crim2']); c.put((((c.x - 9) / 2.4) ** 2 + ((c.y - 19.5) / 1.9) ** 2 <= 1), KG['crim4'])


def scar_belt(c):
    """A broad belt sewn from scarred hide; its gold buckle is a clenched fist's worth of trophies."""
    band = (np.abs(np.hypot((c.x - 15.5) / 14.0, (c.y - 15.5) / 11.5) - 0.82) <= 0.22); ink(c, band); shade(c, band, hexc('#4a1f1a'), hexc('#7e3a2a'), hexc('#b86548'))
    back = band & (c.y < 13); c.put(back, hexc('#4a1f1a')); c.put(back & ~shift(back, 0, 1), hexc('#7e3a2a'))
    for x, y, a in ((5.5, 19.5, 0.9), (9, 23.5, 0.5), (22, 23.8, -0.5), (26, 19.8, -0.9)):
        lx, ly = turned(c, x, y, a + 1.2); s = (np.abs(ly) <= 0.55) & (np.abs(lx) <= 3.0) & band; c.put(s, hexc('#f2b4a0'))
        for d in (-1.6, 0.4, 2.0):
            c.put((np.abs(lx - d) <= 0.5) & (np.abs(ly) <= 1.5) & band, hexc('#f2b4a0'))
    b = c.rect(10, 19, 21, 30); ink(c, b); shade(c, b, *GOLD); h = c.rect(12, 21, 19, 28); c.put(h, hexc('#2a1412'))
    for i, y in enumerate((26.5, 23.5)):                              # two chevrons: strength that stays
        ch = (np.abs(c.y - y - np.abs(c.x - 15.5) * 0.7 + 1.2) < 1.0) & h; c.put(ch, KG['crim4'] if i else KG['crim5'])


def elemental_atlas(c):
    """An open atlas: a page for each element and a gold ribbon."""
    cover = c.poly([(1, 7), (15, 10), (16, 10), (30, 7), (30, 27), (16, 30), (15, 30), (1, 27)]); ink(c, cover); c.put(cover, K['violet1'])
    left, right = c.poly([(2, 5), (15, 8), (15, 27), (2, 24)]), c.poly([(16, 8), (29, 5), (29, 24), (16, 27)]); ink(c, left | right); c.put(left, PAPER[3]); c.put(right, PAPER[2]); c.put((left & (c.x > 13)) | (right & (c.x < 18)), PAPER[1])
    f = ((c.y >= 8) & (c.y <= 14) & (np.abs(c.x - 6) <= 2.4 * np.clip((c.y - 7) / 5.0, 0, 1))); c.put(f, FIRE[0]); c.put(c.disc(6, 13, 1.2), FIRE[2])
    w = c.disc(24.5, 12, 2.2) | ((c.y < 12) & (c.y > 7) & (np.abs(c.x - 24.5) < (c.y - 7) * 0.45)); c.put(w, MANA[1]); c.put(c.pixel(23.8, 12), MANA[2])
    e = c.rect(4, 18, 9, 22); c.put(e, hexc('#8a6a34')); c.put(e & ~shift(e, 1, 1), hexc('#d9b45c')); c.put(c.line(4, 20, 9, 20), hexc('#5f4620'))
    a = (np.abs(np.hypot(c.x - 24.2, c.y - 20) - 2.2) < 0.75) & ~((c.x > 24.5) & (c.y > 20)); c.put(a, hexc('#3f94a8')); c.put(c.rect(20, 23, 26, 23), hexc('#3f94a8'))
    c.put(c.rect(10, 11, 12, 11) | c.rect(10, 13, 12, 13) | c.rect(18, 12, 20, 12) | c.rect(18, 14, 20, 14) | c.rect(11, 20, 13, 20) | c.rect(18, 19, 20, 19), PAPER[0])
    rb = c.rect(15, 7, 16, 31); c.put(outline(rb) & ~(left | right), K['ink']); c.put(rb, GOLD[1]); c.put(rb & (c.x < 15.5), GOLD[2])


def quintessence(c):
    """A sealed flask where the four elements circle a white fifth and none is ever spent."""
    glass = c.disc(15.5, 19, 11.0) | c.rect(12, 3, 19, 10); ink(c, glass); c.put(glass, hexc('#26304e')); inn = erode(glass) & (c.y > 9); q = np.hypot(c.x - 15.5, c.y - 19); th = (np.arctan2(c.y - 19, c.x - 15.5) + q * 0.16) % (2 * math.pi)
    cols = ((FIRE[0], FIRE[1]), (hexc('#8a6a34'), hexc('#d9b45c')), (MANA[0], MANA[1]), (hexc('#4a94a8'), hexc('#c4f2ff')))
    for i, (d, l) in enumerate(cols):
        s = inn & (q <= 9.6) & (th >= i * math.pi / 2) & (th < (i + 1) * math.pi / 2); c.put(s, d); c.put(s & (q > 4.5) & (q < 7.6), l)
    core = (np.abs(c.x - 15.5) + np.abs(c.y - 19)) <= 4.6; c.put(outline(core), K['ink']); c.put(core, hexc('#ff9ad8')); c.put((np.abs(c.x - 15.5) + np.abs(c.y - 19)) <= 2.6, K['white'])
    c.put(glass & ~erode(glass) & (c.x + c.y < 32), hexc('#bfe4f4')); c.put(c.disc(9.5, 13.6, 1.4), K['white']); cork = c.rect(12, 1, 19, 4); ink(c, cork); shade(c, cork, *GOLD); c.put(c.rect(11, 9, 20, 10) & glass, GOLD[1])


def loaded_coin(c):
    """A coin with a star on both faces, and the slit in its edge where the lead went in."""
    back = c.disc(20, 12, 9.4); ink(c, back); shade(c, back, *GOLD); star(c, 20, 12, 5.0, hexc('#8a5a1c'))
    f = c.disc(12, 19, 10.4); ink(c, f); shade(c, f, *GOLD); q = np.hypot(c.x - 12, c.y - 19); c.put(np.abs(q - 8.2) < 0.55, hexc('#8a5a1c')); star(c, 12, 19, 6.4, K['white']); c.put(star_mask(c, 12, 19, 6.4) & (c.x > 13), GOLD[2])
    slit = (np.abs((c.x - 17.5) + (c.y - 26)) < 1.2) & (np.hypot(c.x - 17.5, c.y - 26) < 3.6) & f; c.put(dilate(slit) & f, K['ink']); c.put(slit, K['steel2'])
    d = c.disc(22, 28.5, 1.7); ink(c, d); c.put(d, K['steel1']); c.put(c.pixel(21.4, 28), K['steel4'])


def star_mask(c, x, y, r):
    return c.poly([(x + math.cos(-math.pi / 2 + i * math.pi / 5) * (r if i % 2 == 0 else r * 0.45), y + math.sin(-math.pi / 2 + i * math.pi / 5) * (r if i % 2 == 0 else r * 0.45)) for i in range(10)])


def star(c, x, y, r, col):
    c.put(star_mask(c, x, y, r), col)


def dealer_gloves(c):
    """A pair of white gloves crossed, with a card up the cuff and a mana crystal between two fingers."""
    small_card(c, 25, 21, 0.5, (KG['crim2'], KG['crim4']), 3.6, 5.4)
    for flip, x0, tone in ((1, 0, (hexc('#8d86ac'), hexc('#c6c0dc'), hexc('#efeaff'))), (0, 0, (hexc('#a9a2c8'), hexc('#e4def6'), K['white']))):
        X = (lambda x: 31 - x) if flip else (lambda x: x)
        m = c.poly([(X(8), 14), (X(18), 12), (X(21), 20), (X(17), 24), (X(10), 24)])
        for ax, ay, bx, by in ((9, 15, 6, 7), (12, 14, 10, 4), (15, 13, 15, 3.4), (18, 14, 20, 6), (18, 20, 24, 16)):
            for u in np.linspace(0, 1, 10):
                m |= c.disc(X(ax + (bx - ax) * u), ay + (by - ay) * u, 1.6)
        cuff = c.poly([(X(9), 24), (X(18), 24), (X(20), 30), (X(8), 30)]); ink(c, m | cuff); shade(c, m, *tone); shade(c, cuff, hexc('#2a1c40'), hexc('#4d2f68'), hexc('#7a52a0')); c.put(cuff & (np.abs(c.y - 25) < 0.8), GOLD[1])
        for k in (11, 14, 17):
            c.put(c.rect(int(X(k)), 16, int(X(k)), 19) & m, tone[0])
    gem = (np.abs(c.x - 12.5) / 2.4 + np.abs(c.y - 2.8) / 3.4) <= 1; ink(c, gem); c.put(gem, MANA[1]); c.put(gem & (c.x < 12.5), MANA[2])


ICONS = {
    'Tercera Mano': third_hand,
    'Llave Falsa': false_key,
    'Lámpara Olvidada': old_lamp,
    'Fénix de Papel': paper_phoenix,
    'Ofrenda Previa': early_offering,
    'Embudo de Cristal': crystal_funnel,
    'Rueda Perpetua': perpetual_wheel,
    'Corazón de Cristal': glass_heart,
    'Arena Contada': counted_sand,
    'Vendaje Negro': black_bandage,
    'Cinturón de Cicatrices': scar_belt,
    'Atlas Elemental': elemental_atlas,
    'Quintaesencia': quintessence,
    'Moneda Trucada': loaded_coin,
    'Guantes de Crupier': dealer_gloves,
}

if __name__ == '__main__':
    sys.exit(atlas.main(ICONS, __doc__, 'combo_relic_icons.py', 'combo_relics.png'))
