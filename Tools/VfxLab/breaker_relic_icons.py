#!/usr/bin/env python3
"""Relic icons for the second lot of relics made to break the game (Domain BreakerContent), drawn by code at 32x32 like the original relic
icons (one object, ink outline, light from the upper left, transparent background, palette of docs/art-style.md), and added to the game's
relic atlas: Assets/Resources/Game/Relics/relics.png + relics.json (keyed by relic name).

Tools/ImportPythonAssets.py rebuilds the atlas from the Python originals only; run synergy_relic_icons.py, unique_relic_icons.py,
combo_relic_icons.py, strategy_relic_icons.py and then this script after it (and Tools/GildRelics.py last).
Usage:
  python Tools/VfxLab/breaker_relic_icons.py                 # add (or redraw) the icons in the atlas
  python Tools/VfxLab/breaker_relic_icons.py --check         # exit 1 if the atlas does not hold the current icons
  python Tools/VfxLab/breaker_relic_icons.py --preview DIR   # also a x6 sheet of the icons
Needs Python 3.10+, numpy and Pillow.
"""
import math
import os
import sys

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)

import synergy_relic_icons as atlas  # noqa: E402
from synergy_relic_icons import S, ink  # noqa: E402
from unique_relic_icons import PAPER, OAK, shade  # noqa: E402
from combo_relic_icons import GOLD, MANA, FIRE, turned, small_card, star, star_mask  # noqa: E402
from strategy_relic_icons import ICE, CRIM, STEEL, VIO, BRASS, CLOTH, tick  # noqa: E402
from pixelkit import hexc, dilate, erode, shift  # noqa: E402
from rogue_art import K  # noqa: E402
from mage_pool_art import KG  # noqa: E402

INK = K['ink']
GREEN = (hexc('#1f6a34'), hexc('#4fb84e'), hexc('#c8ff9a'))
BONE = (hexc('#a8906c'), hexc('#efe4c8'), hexc('#ffffff'))
BLACK = (hexc('#15101f'), hexc('#3a3252'), hexc('#8a7ab0'))


def ringed(c, x, y, r, w):
    return np.abs(np.hypot(c.x - x, c.y - y) - r) <= w


def cross(c, x, y, r, w, a=0.0):
    """The × of the Multi."""
    u, v = turned(c, x, y, a + math.pi / 4); return ((np.abs(u) <= r) & (np.abs(v) <= w)) | ((np.abs(v) <= r) & (np.abs(u) <= w))


def multi(c, x, y, r=5.0, w=1.4):
    m = cross(c, x, y, r, w); ink(c, m); shade(c, m, hexc('#b8541e'), hexc('#ffc24a'), hexc('#fff6d8')); return m


def heart(c, x, y, s):
    lx, ly = (c.x - x) / s, (c.y - y) / s; return (np.hypot(lx + 3.1, ly + 1.6) <= 3.7) | (np.hypot(lx - 3.1, ly + 1.6) <= 3.7) | ((ly >= -1.2) & (np.abs(lx) <= 6.5 - (ly + 1.2) * 0.92) & (ly < 6.4))


def drop(c, x, y, r):
    return (np.hypot(c.x - x, c.y - y) <= r) | ((c.y < y) & (c.y > y - r * 2.4) & (np.abs(c.x - x) <= (c.y - y + r * 2.4) * 0.48))


def metronome(c):
    b = c.poly([(6, 30), (25, 30), (20, 4), (11, 4)]); ink(c, b); shade(c, b, OAK[0], OAK[2], OAK[3]); i = c.poly([(10, 24), (21, 24), (18, 8), (13, 8)]); c.put(i, hexc('#1c1220')); c.put(c.rect(7, 25, 24, 26), GOLD[1])
    for y in (11, 15, 19):
        c.put(c.rect(14, y, 17, y), OAK[1])
    l = c.line(15, 23, 25, 3) | c.line(16, 23, 26, 3); c.put(dilate(l) & ~l, INK); c.put(l, GOLD[2]); w = c.disc(21.5, 10.5, 3.2); ink(c, w); shade(c, w, *GOLD); c.put(c.disc(15.5, 28, 1), CRIM[2])


def times_sign(c):
    m = cross(c, 15.5, 15.5, 16.5, 4.4); m &= (np.hypot(c.x - 15.5, c.y - 15.5) <= 15); ink(c, m); shade(c, m, hexc('#a8481a'), hexc('#f0a83a'), hexc('#fff0b8')); c.put(erode(m) & ~shift(erode(m), 1, 1), hexc('#ffd97a')); i = cross(c, 15.5, 15.5, 12.0, 1.5); c.put(i, CRIM[0]); c.put(i & (c.x + c.y < 31), CRIM[1])
    for x, y in ((7, 7), (24, 7), (7, 24), (24, 24)):
        c.put(c.disc(x, y, 1.2), CRIM[2]); c.put(c.pixel(x - 0.5, y - 0.5), K['white'])
    g = c.disc(15.5, 15.5, 4.2); ink(c, g); c.put(g, CRIM[1]); c.put(c.disc(14.6, 14.6, 2.6), CRIM[2]); c.put(c.disc(14, 14, 1), K['white'])


def loudspeaker(c):
    b = c.poly([(8, 12), (25, 2), (29, 6), (29, 23), (25, 27), (8, 19)]); ink(c, b); shade(c, b, *GOLD); mo = np.hypot((c.x - 26) / 4.6, (c.y - 14.5) / 12.5) <= 1; ink(c, mo); c.put(mo, GOLD[1]); c.put(np.hypot((c.x - 26) / 3.2, (c.y - 14.5) / 10.6) <= 1, hexc('#3a1420')); c.put(np.hypot((c.x - 26) / 1.6, (c.y - 14.5) / 4) <= 1, CRIM[1])
    n = c.rect(3, 12, 8, 19); ink(c, n); shade(c, n, *CRIM); h = c.rect(9, 20, 13, 29); ink(c, h & ~b); shade(c, h & ~b, *OAK[1:]); sh = c.poly([(12, 13), (19, 11), (19, 17), (15.5, 20), (12, 17)]); ink(c, sh); c.put(sh, CLOTH[1]); c.put(sh & (c.x < 15.5), CLOTH[2])


def copper_coil(c):
    b = c.rect(5, 27, 26, 30); ink(c, b); shade(c, b, *OAK[1:]); r = c.rect(13, 3, 18, 27); ink(c, r); shade(c, r, STEEL[0], STEEL[1], STEEL[2])
    for i in range(6):
        l = c.poly([(7, 8 + i * 3.3), (24, 6.4 + i * 3.3), (24, 8.4 + i * 3.3), (7, 10 + i * 3.3)]); ink(c, l); shade(c, l, *BRASS)
    t = c.disc(15.5, 3.5, 3); ink(c, t); shade(c, t, *BRASS)
    for pts in (((20, 3), (24, 1), (23, 5), (29, 3)), ((11, 3), (7, 5), (8, 1), (2, 4))):
        for a, d in zip(pts, pts[1:]):
            tick(c, *a, *d, MANA[2], MANA[0])


def brimming_cup(c):
    cu = (c.y >= 8) & (c.y <= 21) & (np.abs(c.x - 15.5) <= 10.5 - np.clip(c.y - 13, 0, 9) ** 2 * 0.10); st = c.rect(14, 20, 17, 26) | c.poly([(8, 30), (23, 30), (19, 26), (12, 26)]); ink(c, cu | st); shade(c, cu | st, *GOLD)
    f = (np.hypot((c.x - 15.5) / 11.0, (c.y - 7.5) / 3.6) <= 1); ink(c, f); c.put(f, MANA[1]); c.put(f & (c.y < 7), MANA[2])
    for x, h in ((5, 11), (25, 14)):
        r = c.rect(x, 8, x + 2, 8 + h) | c.disc(x + 1, 8 + h, 1.8); ink(c, r); c.put(r, MANA[1]); c.put(r & (c.x < x + 1), MANA[2])
    for x, y in ((11, 3), (19, 2), (15, 5)):
        d = np.abs(c.x - x) + np.abs(c.y - y) * 0.75 <= 2.4; ink(c, d); c.put(d, MANA[1]); c.put(d & (c.x < x), MANA[2])
    c.put(np.abs(c.x - 15.5) + np.abs(c.y - 15) <= 2.6, CRIM[1])


def lemon_cell(c):
    m = (np.hypot((c.x - 15.5) / 12.5, (c.y - 19) / 10) <= 1) | c.poly([(1, 19), (5, 15), (5, 23)]) | c.poly([(30, 19), (26, 15), (26, 23)]); ink(c, m); shade(c, m, hexc('#b88a14'), hexc('#ffd83a'), hexc('#fff6a8'))
    for x, y in ((9, 22), (13, 25), (19, 24), (22, 20), (11, 17)):
        c.put(c.pixel(x, y), hexc('#d8a820'))
    a = c.rect(9, 5, 11, 16); b = c.rect(20, 6, 22, 16); ink(c, a | b); shade(c, a, *BRASS); shade(c, b, *STEEL)
    for pts, col in ((((10, 5), (12, 2), (15, 2)), CRIM[1]), (((21, 6), (19, 3), (16, 2)), CLOTH[1])):
        for p, q in zip(pts, pts[1:]):
            tick(c, *p, *q, col, INK)
    s = star_mask(c, 15.5, 3.5, 3.6); ink(c, s); c.put(s, K['white']); c.put(c.poly([(17, 13), (13, 20), (16, 20), (14, 26), (20, 18), (17, 18)]), hexc('#8a5a10'))


def cuckoo_egg(c):
    n = (np.hypot((c.x - 15.5) / 14, (c.y - 24) / 6.5) <= 1); ink(c, n); c.put(n, OAK[1]); c.put(n & (((c.x * 2 + c.y * 3) % 7) < 2), OAK[3]); c.put(n & (((c.x * 2 - c.y * 3) % 8) < 2), OAK[0])
    for x, y, s in ((6, 19, 4), (25, 19, 4)):
        e = np.hypot((c.x - x) / s, (c.y - y) / (s * 1.25)) <= 1; ink(c, e); shade(c, e, hexc('#6a94b8'), hexc('#a8d0e8'), K['white'])
    e = np.hypot((c.x - 15.5) / 7.6, (c.y - 13.5) / 10.5) <= 1; ink(c, e); shade(c, e, *GOLD); c.put(np.hypot(c.x - 12.6, c.y - 9) <= 2, K['white'])
    for x, y in ((18, 8), (14, 14), (19, 15), (13, 19), (17, 20)):
        c.put(c.disc(x, y, 0.9), GOLD[0])
    fr = n & (c.y > 24); c.put(fr, OAK[2]); c.put(fr & (((c.x * 3 + c.y * 2) % 6) < 2), OAK[0]); c.put(fr & (((c.x - c.y * 2) % 7) < 1.2), OAK[3])


def exercise_book(c):
    m = c.poly([(5, 4), (24, 3), (26, 28), (7, 30)]); ink(c, m); shade(c, m, hexc('#1f5a4a'), hexc('#3a9a7a'), hexc('#a8f0cc')); l = c.poly([(10, 8), (21, 7.4), (21.6, 14), (10.6, 15)]); c.put(l, PAPER[3]); c.put(c.rect(12, 10, 19, 10) | c.rect(12, 12, 17, 12), PAPER[0])
    for y in (7, 12, 17, 22, 27):
        r = c.rect(3, y, 8, y + 1); ink(c, r); c.put(r, STEEL[2])
    for x in (12, 16, 20):                                             # and what has been practised: strokes
        c.put(c.rect(x, 18, x, 25), PAPER[3])
    c.put(c.line(10, 24, 22, 19), PAPER[3]); p = c.poly([(20, 24), (29, 13), (31, 15), (22, 26), (19, 27)]); ink(c, p); c.put(p, GOLD[2]); c.put(p & (c.x > 28), CRIM[2]); c.put(p & (c.x < 21), BONE[1])


def pet_book(c):
    m = c.poly([(4, 4), (25, 4), (27, 28), (6, 29)]); ink(c, m); shade(c, m, hexc('#6a2a14'), hexc('#c8622a'), hexc('#ffc08a')); e = c.poly([(6, 29), (27, 28), (28, 30), (7, 31)]); ink(c, e & ~m); c.put(e & ~m, PAPER[2])
    p = np.hypot((c.x - 15.8) / 4.6, (c.y - 19.5) / 3.8) <= 1
    for x, y in ((9.6, 14.6), (13.4, 11), (18.2, 11), (22, 14.6)):
        p |= np.hypot((c.x - x) / 2.0, (c.y - y) / 2.5) <= 1
    ink(c, p); shade(c, p, *BONE); c.put(c.rect(2, 9, 4, 11) | c.rect(3, 21, 5, 23), GOLD[1]); r = c.poly([(20, 4), (23, 4), (23, 1), (20, 1)]); ink(c, r & ~m); c.put(r & ~m, CRIM[1])


def glue_pot(c):
    b = (np.hypot((c.x - 15) / 11, (c.y - 21) / 9.5) <= 1) | c.rect(7, 10, 23, 16); ink(c, b); shade(c, b, hexc('#5a6a94'), hexc('#a8b8dc'), K['white']); t = c.rect(6, 8, 24, 11); ink(c, t); shade(c, t, *OAK[1:]); d = c.rect(9, 11, 12, 18) | c.disc(10.5, 19, 2) | c.rect(17, 11, 19, 14) | c.disc(18, 15, 1.4); c.put(dilate(d) & b & ~d, hexc('#8a6a2a')); c.put(d, hexc('#fff0c0'))
    h = c.poly([(17, 9), (25, 0), (28, 2), (20, 10)]); ink(c, h); shade(c, h, *OAK[1:]); small_card(c, 13.2, 25, -0.2, (CRIM[0], CRIM[2]), 3.0, 4.2); small_card(c, 18, 25, 0.2, (CRIM[0], CRIM[2]), 3.0, 4.2)


def ivory_die(c):
    top = c.poly([(15.5, 2), (28, 8), (15.5, 14.5), (3, 8)]); le = c.poly([(3, 8), (15.5, 14.5), (15.5, 30), (3, 23)]); ri = c.poly([(28, 8), (15.5, 14.5), (15.5, 30), (28, 23)]); ink(c, top | le | ri); c.put(top, BONE[2]); c.put(le, BONE[1]); c.put(ri, hexc('#c8b48c'))
    for x, y, w, h in ((15.5, 8.2, 2.6, 1.4), (6.4, 13.5, 1.3, 1.8), (12, 17, 1.3, 1.8), (6.4, 19.5, 1.3, 1.8), (12, 23.5, 1.3, 1.8), (19, 24, 1.3, 1.8), (22, 18, 1.3, 1.8), (25, 12.8, 1.3, 1.8)):
        c.put(np.hypot((c.x - x) / w, (c.y - y) / h) <= 1, CRIM[1])
    c.put(c.line(15, 15, 15, 29), BONE[2]); c.put(c.line(4, 8, 15, 14), BONE[2]); star(c, 27, 4, 3.6, GOLD[2])


def glass_eye(c):
    b = c.disc(15.5, 16, 13.2); ink(c, b); shade(c, b, hexc('#8a94c0'), hexc('#eef2ff'), K['white']); i = c.disc(16.5, 16.5, 7.6); c.put(dilate(i) & ~i, hexc('#1f6a5a')); c.put(i, hexc('#3ab890')); c.put(ringed(c, 16.5, 16.5, 5.6, 0.8), hexc('#a8ffdc')); s = star_mask(c, 16.5, 16.5, 5.0); c.put(s, INK); c.put(c.disc(13, 12.4, 1.8), K['white'])
    for pts in (((4, 12), (7, 14), (6, 17)), ((26, 7), (24, 9), (25, 11)), ((22, 27), (21, 25), (23, 23))):
        for p, q in zip(pts, pts[1:]):
            c.put(c.line(*p, *q), CRIM[2])
    c.put(c.rect(9, 4, 13, 4) | c.rect(6, 6, 8, 6), K['white'])


def lucky_sock(c):
    m = c.poly([(9, 3), (20, 3), (20, 17), (28, 22), (29, 27), (25, 30), (15, 29), (9, 22)]); ink(c, m); shade(c, m, hexc('#7a1f3a'), hexc('#d8405a'), hexc('#ffa0a8'))
    for y in (10, 14):
        c.put(m & (c.y >= y) & (c.y < y + 2), BONE[1])
    c.put(m & (c.x > 24.5), BONE[1]); cu = c.rect(8, 2, 21, 6); ink(c, cu); shade(c, cu, *BONE)
    for q in range(4):
        a = math.pi / 4 + q * math.pi / 2; c.put(c.disc(16 + 2.4 * math.cos(a), 21 + 2.4 * math.sin(a), 2.0), GREEN[1])
    c.put(c.disc(16, 21, 0.9), GREEN[2]); c.put(c.line(16, 22, 18, 26), GREEN[0])


def empty_wallet(c):
    b = c.poly([(3, 10), (28, 10), (28, 28), (3, 28)]); ink(c, b); shade(c, b, *OAK[1:]); f = c.poly([(3, 10), (28, 10), (25, 1), (6, 1)]); ink(c, f); shade(c, f, OAK[0], OAK[1], OAK[2]); i = c.poly([(6, 9), (25, 9), (23.5, 4), (7.5, 4)]); c.put(i, hexc('#1a0f14'))
    for x in range(5, 28, 3):
        c.put(c.rect(x, 26, x + 1, 26), OAK[3])
    mo = np.zeros((S, S), bool)                                        # a moth is all that comes out
    for sg in (-1, 1):
        mo |= c.poly([(20, 6), (20 + sg * 6, 1), (20 + sg * 6.5, 6), (20 + sg * 2, 9)])
    ink(c, mo); shade(c, mo, hexc('#8a80a8'), hexc('#c8c0e0'), K['white']); c.put(c.rect(20, 3, 20, 10), INK); multi(c, 13, 19, 5.2, 1.5)


def strongbox(c):
    b = c.rect(3, 3, 28, 27); f = c.rect(5, 27, 9, 30) | c.rect(22, 27, 26, 30); ink(c, b | f); shade(c, f, *STEEL); shade(c, b, hexc('#2a3450'), hexc('#5a6a94'), hexc('#a8b8dc')); d = c.rect(6, 6, 25, 24); c.put(d & ~erode(d), hexc('#1f2740')); w = c.disc(15.5, 15, 6.4); ink(c, w); shade(c, w, *GOLD); c.put(c.disc(15.5, 15, 3.4), hexc('#5a3a1c'))
    for a in range(6):
        q = a * math.pi / 3 + 0.3; h = c.line(15.5, 15, 15.5 + 8 * math.cos(q), 15 + 8 * math.sin(q)); c.put(h, GOLD[2]); k = c.disc(15.5 + 8.4 * math.cos(q), 15 + 8.4 * math.sin(q), 1.2); ink(c, k); c.put(k, GOLD[2])
    c.put(c.disc(15.5, 15, 1.6), K['white'])
    for x, y in ((5, 5), (26, 5), (5, 25), (26, 25)):
        c.put(c.pixel(x, y), hexc('#d8e4ff'))


def giant_size(c):
    m = c.poly([(9, 5), (13, 8), (18, 8), (22, 5), (30, 10), (27, 16), (24, 14.5), (24, 29), (7, 29), (7, 14.5), (4, 16), (1, 10)]); ink(c, m); shade(c, m, hexc('#5a1220'), CRIM[1], CRIM[2]); c.put(c.poly([(13, 8), (18, 8), (15.5, 11)]), INK); t = c.rect(9, 16, 22, 23); ink(c, t); c.put(t, BONE[1])
    for x in (10, 13):
        c.put(cross(c, x + 1.4, 19.5, 2.9, 0.7), INK)
    c.put(c.rect(18, 17, 18, 22) | c.rect(18, 22, 21, 22), INK)
    for x in range(8, 24, 3):
        c.put(c.rect(x, 27, x + 1, 27), GOLD[2])


def spare_heart(c):
    j = c.rect(5, 8, 26, 30) & ~(c.rect(5, 29, 5, 30) | c.rect(26, 29, 26, 30)); ink(c, j); c.put(j, hexc('#24304e')); c.put(j & ~erode(j), hexc('#8fc4dc')); c.put(c.rect(7, 13, 24, 28), hexc('#4a6a5a')); l = c.rect(4, 3, 27, 8); ink(c, l); shade(c, l, *GOLD); h = heart(c, 15.5, 20.5, 1.15); ink(c, h); shade(c, h, CRIM[0], CRIM[1], CRIM[2]); c.put(c.disc(11.5, 17.5, 1.3), K['white']); a = c.rect(17, 12, 19, 15); ink(c, a); c.put(a, CRIM[1])
    for x, y in ((8, 25), (22, 15), (23, 24), (9, 15)):
        c.put(c.pixel(x, y), hexc('#c8ffe0'))
    c.put(c.rect(7, 11, 7, 26), K['white'])


def stone_stomach(c):
    m = (np.hypot((c.x - 14) / 11.5, (c.y - 19) / 10) <= 1) | c.poly([(18, 14), (17, 3), (23, 2), (24, 16)]) | c.poly([(22, 22), (30, 23), (30, 28), (18, 28)]); ink(c, m); shade(c, m, hexc('#3a3650'), hexc('#7a7698'), hexc('#c8c4dc')); mo = np.hypot((c.x - 13) / 7, (c.y - 19) / 5) <= 1; ink(c, mo); c.put(mo, hexc('#2a0f1c'))
    for x in (8, 11.5, 15, 18):
        c.put(c.poly([(x - 1.6, 14.4), (x + 1.6, 14.4), (x, 18)]) & mo, BONE[2]); c.put(c.poly([(x - 1.6, 23.6), (x + 1.6, 23.6), (x, 20.4)]) & mo, BONE[1])
    c.put(c.line(20, 7, 21, 11) | c.line(21, 11, 20, 13) | c.line(4, 13, 7, 11), hexc('#3a3650')); c.put(c.disc(25, 25.5, 1.2), GREEN[1])


def living_reliquary(c):
    b = c.poly([(4, 12), (27, 12), (25, 29), (6, 29)]); r = c.poly([(3, 12), (15.5, 2), (28, 12)]); ink(c, b | r); shade(c, b, *GOLD); shade(c, r, hexc('#8a4a1a'), GOLD[1], GOLD[2]); i = c.poly([(8, 27), (8, 18), (15.5, 13), (23, 18), (23, 27)]); ink(c, i); c.put(i, hexc('#2a1240'))
    e = np.hypot((c.x - 15.5) / 6.4, (c.y - 21.5) / 3.9) <= 1; ink(c, e); c.put(e, K['white']); c.put(c.disc(15.5, 21.5, 3), VIO[1]); c.put(c.rect(15, 19, 16, 24), INK); c.put(c.pixel(14, 20), K['white']); g = c.disc(15.5, 8, 2.4); ink(c, g); c.put(g, CRIM[1]); c.put(c.pixel(15, 7), K['white'])
    for x in (5, 26):
        l = c.rect(x - 1, 27, x + 1, 31); ink(c, l); shade(c, l, *GOLD)


def marshal_baton(c):
    lx, ly = turned(c, 15.5, 15.5, -math.pi / 4); m = (np.abs(lx) <= 15.5) & (np.abs(ly) <= 3.3); ink(c, m); c.put(m, CLOTH[1]); c.put(m & (ly < -1), CLOTH[2]); c.put(m & (ly > 1.8), CLOTH[0]); e = m & (np.abs(lx) > 11.5); k = (np.abs(np.abs(lx) - 12.5) <= 1.6) & (np.abs(ly) <= 4.6); ink(c, k); shade(c, e | k, *GOLD)
    for q in (-7.5, -2.5, 2.5, 7.5):
        x, y = 15.5 + q * math.cos(-math.pi / 4), 15.5 + q * math.sin(-math.pi / 4); star(c, x, y, 2.6, GOLD[2])
    t = c.poly([(22, 14), (24, 13), (28, 22), (25, 24)]) | c.disc(27, 23.5, 2.4); ink(c, t & ~m); c.put(t & ~m, CRIM[1]); c.put((t & ~m) & (((c.x + c.y * 2) % 4) < 1.4), CRIM[2])


def old_spring(c):
    for i in range(6):
        for back in (True, False):
            y = 6 + i * 4
            if back:
                l = c.poly([(6, y + 2), (25, y + 4), (25, y + 5.6), (6, y + 3.6)]); ink(c, l); c.put(l, hexc('#5a3a2c'))
    for i in range(6):
        y = 5 + i * 4; l = c.poly([(6, y + 3), (25, y), (26, y + 2.4), (6, y + 5.4)]); ink(c, l); shade(c, l, hexc('#7a4a2c'), hexc('#c08a5a'), hexc('#ffe0b8'))
    for y in (2, 28):
        p = c.rect(4, y, 27, y + 2); ink(c, p); shade(c, p, *STEEL)
    for x, y in ((9, 13), (20, 18), (12, 25), (22, 9)):
        c.put(c.disc(x, y, 1), hexc('#b85a24'))


def champion_belt(c):
    s = c.poly([(0, 11), (31, 11), (31, 21), (0, 21)]); ink(c, s); shade(c, s, hexc('#3a1420'), hexc('#7a2a34'), hexc('#c85a5a')); p = np.hypot((c.x - 15.5) / 10.5, (c.y - 16) / 12) <= 1; ink(c, p); shade(c, p, *GOLD); i = np.hypot((c.x - 15.5) / 8, (c.y - 16) / 9.4) <= 1; c.put(i & ~erode(i), GOLD[0])
    for x in (3, 28):
        q = c.rect(x - 2, 12, x + 2, 20); ink(c, q); shade(c, q, *GOLD)
    a = np.zeros((S, S), bool)
    for k in (0, 5):
        a |= dilate(c.line(11, 17 + k - 1, 15, 13 + k - 1) | c.line(16, 13 + k - 1, 20, 17 + k - 1)) & (c.y < 23)
    c.put(a, CRIM[1]); c.put(a & ~shift(a, 0, 1), CRIM[2]); star(c, 15.5, 8.2, 3.2, K['white'])


def blood_medals(c):
    for x, y, col, k in ((8, 18, CRIM, 0), (23, 18, CRIM, 1), (15.5, 22, CRIM, 2)):
        r = c.poly([(x - 3.6, 2), (x + 3.6, 2), (x + 2.6, y - 4), (x - 2.6, y - 4)]); ink(c, r); shade(c, r, *(CLOTH if k == 0 else GREEN if k == 1 else VIO)); c.put(r & (np.abs(c.x - x) < 0.8), BONE[2]); m = c.disc(x, y, 5.4); ink(c, m); shade(c, m, *GOLD); d = drop(c, x, y + 1, 2.2); c.put(d, CRIM[1]); c.put(d & (c.x < x), CRIM[2])
    b = c.rect(3, 1, 28, 3); ink(c, b); shade(c, b, *GOLD)
    for x, y in ((10, 27), (24, 26)):
        d = drop(c, x, y + 1, 1.6); ink(c, d); c.put(d, CRIM[1])


def second_hand(c):
    f = c.disc(14, 17, 12.4); ink(c, f); shade(c, f, *GOLD); i = c.disc(14, 17, 9.6); c.put(i, BONE[2]); c.put(i & (c.x + c.y > 38), BONE[1])
    for a in range(12):
        c.put(c.disc(14 + 8 * math.cos(a * math.pi / 6), 17 + 8 * math.sin(a * math.pi / 6), 0.6), INK)
    c.put(c.line(14, 17, 14, 11) | c.line(14, 17, 10, 19), INK); h = c.poly([(12, 19), (14, 16), (29, 2), (30, 3), (16, 19)]); ink(c, h); shade(c, h, *CRIM); r = ringed(c, 25.5, 6.5, 3.2, 0.9); ink(c, r); c.put(r, CRIM[1]); c.put(r & (c.x + c.y < 31), CRIM[2]); d = c.disc(14, 17, 2.2); ink(c, d); c.put(d, GOLD[2])


def icicle(c):
    m = c.poly([(8, 2), (23, 2), (20, 14), (17, 23), (15, 31), (13, 21), (10, 13)]); ink(c, m); shade(c, m, *ICE); c.put(c.poly([(11, 4), (14, 4), (14, 20), (12, 13)]), K['white']); c.put(c.line(19, 5, 16, 20), ICE[0])
    for pts in ([(1, 2), (8, 2), (6, 12), (4, 16)], [(23, 2), (30, 2), (28, 8), (26, 13)]):
        p = c.poly(pts); ink(c, p); shade(c, p, *ICE)
    t = c.rect(0, 0, 31, 3); ink(c, t); c.put(t, K['white']); c.put(t & (c.y > 2), ICE[2]); s = c.poly([(25, 20), (26, 23), (29, 24), (26, 25), (25, 28), (24, 25), (21, 24), (24, 23)]); ink(c, s); c.put(s, K['white'])


def magic_pencil(c):
    lx, ly = turned(c, 15.5, 15.5, math.pi * 0.75); b = (lx >= -14) & (lx <= 9) & (np.abs(ly) <= 3.6); t = (lx > 9) & (lx <= 16) & (np.abs(ly) <= 3.6 * (16 - lx) / 7.0); ink(c, b | t); c.put(b, VIO[1]); c.put(b & (ly < -1.2), VIO[0]); c.put(b & (ly > 1.2), VIO[2]); c.put(t, BONE[1]); c.put(t & (lx > 13), INK); c.put(b & (lx < -10.5), hexc('#ff96a8')); c.put(b & (lx >= -10.5) & (lx < -8), GOLD[1]); c.put(b & (lx >= -9.6) & (lx < -9), GOLD[2])
    for x, y, r in ((7, 6, 4.4), (13, 2.8, 2.4), (3, 13, 2.4)):
        s = star_mask(c, x, y, r); ink(c, s); c.put(s, GOLD[2])
    c.put(c.line(3, 29, 9, 28) | c.line(9, 28, 13, 30) | c.line(13, 30, 20, 28), VIO[2])


def element_wheel(c):
    o = c.disc(15.5, 15.5, 14.2); ink(c, o); shade(c, o, *GOLD); r = np.hypot(c.x - 15.5, c.y - 15.5); a = np.arctan2(c.y - 15.5, c.x - 15.5); cols = ((hexc('#c8401a'), hexc('#ffa03a')), (hexc('#7c5c34'), hexc('#d6a864')), (hexc('#1d4f9e'), hexc('#6eb0ff')), (hexc('#3e7a86'), hexc('#aaecf0')))
    for i, (d, l) in enumerate(cols):
        q = (r <= 11.8) & (np.floor(((a + math.pi * 1.0) / (math.pi / 2)) % 4) == i); c.put(q, d); mx, my = 15.5 + 7.2 * math.cos(-math.pi + math.pi / 4 + i * math.pi / 2), 15.5 + 7.2 * math.sin(-math.pi + math.pi / 4 + i * math.pi / 2); g = (drop(c, mx, my + 1, 2.4) if i in (0, 2) else (np.abs(c.x - mx) + np.abs(c.y - my) <= 3) if i == 1 else ringed(c, mx, my, 2.2, 0.8)); c.put(g, l)
    c.put((r <= 11.8) & ((np.abs(c.x - 15.5) < 1) | (np.abs(c.y - 15.5) < 1)), GOLD[0]); h = c.disc(15.5, 15.5, 3.4); ink(c, h); shade(c, h, hexc('#e05aa8'), hexc('#ff96dc'), K['white'])
    for k in range(8):
        n = c.disc(15.5 + 13 * math.cos(k * math.pi / 4), 15.5 + 13 * math.sin(k * math.pi / 4), 0.9); c.put(n, K['white'])


def pocket_cobra(c):
    p = c.poly([(4, 19), (27, 19), (25, 30), (6, 30)]); hood = np.hypot((c.x - 15.5) / 9.5, (c.y - 10) / 8.5) <= 1; hood &= c.y < 17; nk = c.rect(13, 14, 18, 24); ink(c, hood | nk); shade(c, hood | nk, *GREEN); bl = (np.abs(c.x - 15.5) <= 3) & (c.y > 9) & (c.y < 24); c.put(bl, hexc('#eaf8b0')); c.put(bl & (((c.y) % 3) < 1), hexc('#a8c060')); hd = np.hypot((c.x - 15.5) / 5, (c.y - 6.5) / 4.6) <= 1; ink(c, hd); shade(c, hd, *GREEN)
    for x in (13, 18):
        c.put(c.rect(x, 5, x, 6), CRIM[2])
    for x in (9, 22):
        c.put(c.disc(x, 10, 1.4), hexc('#eaf8b0'))
    t = c.line(15, 10, 15, 13) | c.line(15, 13, 13, 15) | c.line(15, 13, 17, 15); c.put(t, CRIM[1]); ink(c, p); shade(c, p, *CLOTH)
    for x in range(6, 26, 3):
        c.put(c.rect(x, 21, x + 1, 21), CLOTH[2])
    c.put(c.disc(15.5, 26, 1.6), GOLD[2])


def obsidian_dagger(c):
    b = c.poly([(29, 2), (28, 9), (22, 13), (20, 17), (14, 21), (10, 17), (14, 11), (18, 9), (22, 3)]); ink(c, b); c.put(b, BLACK[1]); c.put(b & (c.x - c.y > 7), BLACK[0]); c.put(b & ~shift(b, 1, 1), BLACK[2])
    for p in (((27, 4), (17, 14)), ((22, 6), (20, 10)), ((24, 10), (20, 11))):
        c.put(c.line(*p[0], *p[1]), hexc('#d8c8ff'))
    g = c.poly([(6, 14), (8, 12), (19, 23), (17, 25)]); ink(c, g); shade(c, g, *GOLD); h = c.poly([(9, 19), (12, 22), (5, 29), (2, 26)]); ink(c, h); shade(c, h, *CRIM); c.put(h & (((c.x - c.y) % 4) < 1), CRIM[0]); k = c.disc(3.5, 27.5, 2.4); ink(c, k); shade(c, k, *GOLD)


def bill_machine(c):
    m = c.rect(3, 10, 28, 24); ink(c, m); shade(c, m, hexc('#1f4a3a'), hexc('#3a8a68'), hexc('#a8e8c8')); f = c.rect(5, 24, 9, 28) | c.rect(22, 24, 26, 28); ink(c, f); shade(c, f, *STEEL); s = c.rect(7, 20, 24, 22); c.put(s, INK); b = c.poly([(9, 21), (22, 21), (24, 30), (11, 31)]); ink(c, b); c.put(b, hexc('#d8f0c0')); c.put(b & ~erode(b), hexc('#6aa86a')); c.put(c.disc(16.6, 26, 2), hexc('#6aa86a')); p = c.rect(9, 2, 22, 10); ink(c, p); c.put(p, hexc('#d8f0c0')); c.put(c.disc(15.5, 6, 2), hexc('#6aa86a')); c.put(p & ~erode(p), hexc('#6aa86a')); t = c.rect(6, 9, 25, 11); ink(c, t); shade(c, t, *STEEL)
    k = c.rect(28, 15, 31, 17) | c.rect(30, 12, 31, 20); ink(c, k & ~m); c.put(k & ~m, GOLD[1])
    for x, col in ((7, CRIM[2]), (11, GOLD[2]), (15, GREEN[2])):
        c.put(c.disc(x, 15.5, 1.2), col)


def distant_echo(c):
    m = c.poly([(2, 30), (2, 19), (9, 8), (13, 13), (17, 5), (22, 12), (30, 30)]); ink(c, m); shade(c, m, hexc('#2c2440'), hexc('#5a4f80'), hexc('#a89cd0')); c.put(c.poly([(17, 5), (20, 9.5), (17, 11), (14.5, 10)]), K['white']); c.put(c.poly([(9, 8), (11, 10.4), (8.6, 12), (6.6, 11.6)]), K['white']); o = c.disc(12, 24, 3.8); ink(c, o); c.put(o, hexc('#120c1c'))
    for i, r in enumerate((7, 11, 15.5)):
        q = ringed(c, 12, 24, r, 0.8) & (c.x > 12) & (c.y < 26) & (c.y > 24 - r * 0.86); c.put(dilate(q) & ~q, INK); c.put(q, (CRIM[2], CRIM[1], hexc('#a83040'))[i])
    s = star_mask(c, 27, 6, 4.4); ink(c, s); c.put(s, CRIM[1]); c.put(s & (c.x < 27), CRIM[2])


def record_book(c):
    m = c.poly([(3, 6), (22, 3), (28, 25), (9, 30)]); ink(c, m); shade(c, m, hexc('#5a1220'), CRIM[1], CRIM[2]); e = c.poly([(22, 3), (25, 4), (31, 25), (28, 25)]) | c.poly([(9, 30), (28, 25), (31, 25), (12, 31)]); ink(c, e & ~m); c.put(e & ~m, PAPER[2]); cu = c.poly([(9, 9), (20, 7.4), (20, 14), (17, 18), (12, 18.6), (9.6, 15)]); ink(c, cu); shade(c, cu, *GOLD); st = c.poly([(13.6, 18), (16.6, 17.6), (17.6, 22), (14.8, 22.6)]) | c.poly([(11.6, 22.6), (20.4, 21), (21, 24), (12.2, 25.6)]); ink(c, st); shade(c, st, *GOLD)
    for x, y in ((8, 11.6), (21.6, 9.6)):
        r = ringed(c, x, y, 2.4, 0.8) & ~cu; ink(c, r); c.put(r, GOLD[2]); shade(c, cu, *GOLD)
    star(c, 14.6, 12.4, 3.2, K['white'])


def evil_twin(c):
    for x, y, pal, e in ((20.5, 14, (hexc('#3a1a5c'), hexc('#6a2a9a'), hexc('#c79bff')), CRIM[2]), (11, 17, (BONE[0], BONE[1], BONE[2]), INK)):
        m = (np.hypot((c.x - x) / 8.6, (c.y - y) / 10.5) <= 1) & (c.y > y - 9); ink(c, m); shade(c, m, *pal)
        if x > 15:
            for sg in (-1, 1):
                h = c.poly([(x + sg * 3, y - 7), (x + sg * 8, y - 13), (x + sg * 7, y - 5)]); ink(c, h & ~m); c.put(h & ~m, CRIM[1])
        for sg in (-1, 1):
            q = c.poly([(x + sg * 1.4, y - 1), (x + sg * 6, y - 4 if x > 15 else y - 3), (x + sg * 5.4, y + 0.6)]); c.put(q, e)
        mo = (np.abs(c.y - (y + 5 - (0.10 if x > 15 else 0.08) * (c.x - x) ** 2)) <= 0.9) & (np.abs(c.x - x) <= 4.6); c.put(mo, e if x > 15 else CRIM[1])
    b = c.poly([(3, 25), (8, 24), (6, 30), (2, 29)]); ink(c, b); c.put(b, CLOTH[1])


ICONS = {
    'Metrónomo': metronome, 'Signo de Multiplicar': times_sign, 'Altavoz': loudspeaker, 'Bobina de Cobre': copper_coil, 'Copa Rebosante': brimming_cup, 'Pila de Limón': lemon_cell, 'Huevo de Cuco': cuckoo_egg,
    'Cuaderno de Prácticas': exercise_book, 'Libro de Mascotas': pet_book, 'Bote de Pegamento': glue_pot, 'Dado de Marfil': ivory_die, 'Ojo de Vidrio': glass_eye, 'Calcetín de la Suerte': lucky_sock,
    'Cartera Vacía': empty_wallet, 'Caja Fuerte': strongbox, 'Talla Gigante': giant_size, 'Corazón de Sobra': spare_heart, 'Estómago de Piedra': stone_stomach, 'Relicario Viviente': living_reliquary,
    'Bastón de Mariscal': marshal_baton, 'Muelle Viejo': old_spring, 'Cinturón de Campeón': champion_belt, 'Medallas de Sangre': blood_medals, 'Segunda Manecilla': second_hand, 'Carámbano': icicle,
    'Lápiz Mágico': magic_pencil, 'Rueda de los Elementos': element_wheel, 'Cobra de Bolsillo': pocket_cobra, 'Daga de Obsidiana': obsidian_dagger, 'Máquina de Billetes': bill_machine, 'Eco Lejano': distant_echo,
    'Libro de Récords': record_book, 'Gemelo Malvado': evil_twin,
}

if __name__ == '__main__':
    sys.exit(atlas.main(ICONS, __doc__, 'breaker_relic_icons.py', 'breaker_relics.png'))
