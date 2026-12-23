#!/usr/bin/env python3
"""Relic icons for the one-of-a-kind relics (Domain UniqueContent), drawn by code at 32x32 like the original relic icons
(one object, ink outline, light from the upper left, transparent background, palette of docs/art-style.md), and added to
the game's relic atlas: Assets/Resources/Game/Relics/relics.png + relics.json (keyed by relic name). The three masks at
the end are what the Máscara Partida turns into once a class is chosen.

Tools/ImportPythonAssets.py rebuilds the atlas from the Python originals only; run synergy_relic_icons.py and then this
script after it.
Usage:
  python Tools/VfxLab/unique_relic_icons.py                 # add (or redraw) the icons in the atlas
  python Tools/VfxLab/unique_relic_icons.py --check         # exit 1 if the atlas does not hold the current icons
  python Tools/VfxLab/unique_relic_icons.py --preview DIR   # also a x6 sheet of the icons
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
from pixelkit import hexc, dilate, erode, shift  # noqa: E402
from rogue_art import K  # noqa: E402
from mage_pool_art import KG  # noqa: E402

PAPER = (hexc('#8f7450'), hexc('#c4a878'), hexc('#ead9b2'), hexc('#fbf2d8'))
OAK = (hexc('#3a2218'), hexc('#5f3b26'), hexc('#8a5a38'), hexc('#b98352'))


def shade(c, m, dark, mid, lite):
    """Mid tone with a lit upper-left edge and a dark lower-right one."""
    c.put(m, mid)
    c.put(m & ~shift(m, 1, 1), lite)
    c.put(m & ~shift(m, -1, -1), dark)


# ---------------------------------------------------------------------------------------- Mapa Rasgado
def torn_map(c):
    """A parchment ripped in two: the dotted route jumps clean over the tear to a red cross."""
    zig = 16.5 + 1.8 * np.where((np.floor(c.y / 2) % 2) == 0, 1, -1) - (c.y - 16) * 0.12
    left = c.poly([(2, 6), (17, 4), (17, 27), (3, 28)]) & (c.x < zig - 1.4)
    right = c.poly([(15, 6), (29, 8), (28, 30), (14, 28)]) & (c.x > zig + 1.6)
    for m in (left, right):
        ink(c, m)
        c.put(m, PAPER[2])
        c.put(m & ~shift(m, 1, 1), PAPER[3])
        c.put(m & ~shift(m, -1, -1), PAPER[0])
        c.put(m & (((c.x * 5 + c.y * 3) % 17) < 1), PAPER[1])
    c.put(left & ~shift(left, -1, 0), PAPER[3])                       # the fresh fibres of the tear
    c.put(right & ~shift(right, 1, 0), PAPER[3])
    for x, y in ((5, 24), (7, 21), (8, 18), (10, 15), (12, 12), (20, 12), (22, 15)):
        c.put(c.rect(x, y, x + 1, y) & (left | right), KG['crim3'])
    hop = np.abs(np.hypot((c.x - 16.5) / 1.0, (c.y - 11) / 1.25) - 4.2) < 0.55
    c.put(hop & (c.y < 9.5), K['violet3'])                            # the leap
    c.put(outline(hop & (c.y < 9.5)) & ~(left | right), K['ink'])
    cross = c.line(22, 19, 26, 23) | c.line(26, 19, 22, 23)
    c.put(dilate(cross) & right, KG['crim1'] if 'crim1' in KG else KG['crim2'])
    c.put(cross, KG['crim4'])
    c.put(c.rect(4, 10, 8, 10) | c.rect(5, 9, 6, 9), PAPER[0])        # a hill
    c.put(c.rect(20, 26, 25, 26) & right, PAPER[0])


# ---------------------------------------------------------------------------------------- Muñeco de Trapo
def rag_doll(c):
    """A doll of rags with button eyes and pins stuck where the harm was meant for somebody else."""
    head = c.disc(15.5, 9, 6.6)
    body = c.poly([(11, 15), (20, 15), (22, 25), (9, 25)])
    arms = np.zeros((S, S), bool)
    for side in (-1, 1):
        for i in range(7):
            arms |= c.disc(15.5 + side * (5 + i * 1.1), 17 + i * 0.45 * (1 if side < 0 else -0.7), 1.9)
    legs = c.rect(10, 24, 13, 30) | c.rect(18, 24, 21, 30)
    m = head | body | arms | legs
    ink(c, m)
    shade(c, m, hexc('#7a5a3c'), hexc('#b28a5c'), hexc('#d8b684'))
    c.put(body, hexc('#6a3048')); c.put(body & ~shift(body, 1, 1), hexc('#94506a')); c.put(body & ~shift(body, -1, -1), hexc('#421c30'))
    patch = c.rect(16, 19, 19, 22); c.put(patch, hexc('#4d6a94')); c.put(outline(patch) & body & (((c.x + c.y) % 2) < 1), PAPER[2])
    c.put(outline(head) & body, K['ink'])
    c.put(c.rect(15, 15, 15, 24) & (((c.y) % 3) < 1) , PAPER[2])
    for x in (12.5, 18.5):                                            # button eyes
        b = c.disc(x, 8.5, 1.7); c.put(dilate(b) & head, K['ink']); c.put(b, KG['gold2']); c.put(c.pixel(x - 0.5, 8), K['ink'])
    c.put(c.rect(13, 12, 18, 12), K['ink']); c.put((c.rect(14, 11, 14, 13) | c.rect(17, 11, 17, 13)), K['ink'])
    for (x0, y0, x1, y1), col in (((25, 3, 19, 8), KG['crim4']), ((4, 11, 11, 18), K['cyan3']), ((28, 26, 20, 22), K['violet3'])):
        pin = c.line(x0, y0, x1, y1)
        c.put(outline(pin) & ~m, K['ink']); c.put(pin, K['steel4'])
        top = c.disc(x0, y0, 1.5); ink(c, top); c.put(top, col); c.put(c.pixel(x0 - 0.6, y0 - 0.6), K['white'])


# ---------------------------------------------------------------------------------------- Baraja de Otro
def foreign_deck(c):
    """A deck of violet backs with one card, of another colour, sliding out of the middle."""
    pile = c.rect(3, 14, 19, 30) | c.rect(4, 13, 20, 29) | c.rect(5, 12, 21, 28)           # the edges of the cards under the first
    ink(c, pile)
    for i in (0, 1, 2):
        edge = c.rect(3 + i, 14 - i, 19 + i, 30 - i)
        c.put(edge, PAPER[(1, 0, 2)[i]])
    a = 0.42
    lx, ly = (c.x - 21) * math.cos(a) + (c.y - 11) * math.sin(a), -(c.x - 21) * math.sin(a) + (c.y - 11) * math.cos(a)
    odd = (np.abs(lx) <= 6.4) & (np.abs(ly) <= 9.4)
    ink(c, odd)
    c.put(odd, KG['gold2']); inner = (np.abs(lx) <= 5.2) & (np.abs(ly) <= 8.2)
    c.put(inner, hexc('#1f6b4a')); c.put(inner & (ly < 0), hexc('#49b57a'))
    q = inner & (((np.abs(lx) <= 2.2) & (np.abs(ly + 4) <= 0.7)) | ((np.abs(lx - 2.0) <= 0.8) & (ly > -4.4) & (ly < -1.2)) | ((np.abs(lx) <= 0.8) & (ly > -1.8) & (ly < 1.2)) | ((np.abs(lx) <= 0.8) & (np.abs(ly - 3.4) <= 0.8)) | ((lx < 0.6) & (lx > -0.8) & (np.abs(ly + 1.2) < 0.7)))
    c.put(q, K['white'])
    top = c.rect(6, 11, 22, 27)
    front = top & ~(odd & (c.y < 15))
    ink(c, front & ~odd)
    front = front & ~odd
    c.put(front, KG['gold1']); inn = c.rect(7, 12, 21, 26) & front
    c.put(inn, K['violet1']); c.put(inn & (c.x + c.y < 28), K['violet2'])
    gem = (np.abs(c.x - 13) / 3.6 + np.abs(c.y - 20.5) / 5.0 <= 1) & front
    c.put(gem, K['cyan2']); c.put(gem & (c.x < 13) & (c.y < 20), K['cyan4'])
    c.put(front & ~erode(top) & (c.x < 8), KG['gold3'])


# ---------------------------------------------------------------------------------------- Jaula Vacía
def empty_cage(c):
    """An iron cage with its door ajar and nothing in it but the dark (and a pair of eyes that are not there yet)."""
    dome = (((c.x - 15.5) / 10.5) ** 2 + ((c.y - 14) / 9.5) ** 2 <= 1) & (c.y <= 14)
    box = c.rect(5, 14, 25, 26)
    inside = dome | box
    ink(c, inside)
    c.put(inside, hexc('#120e1c'))
    c.put(inside & (((c.x - 13) / 6.0) ** 2 + ((c.y - 13) / 7.0) ** 2 <= 1), hexc('#1f1930'))
    bars = np.zeros((S, S), bool)
    for x in (5, 9, 13, 18, 22, 26):
        k = (x - 15.5) / 10.5
        bars |= (np.abs(c.x - 15.5 - k * np.where(c.y < 14, np.sqrt(np.clip(1 - ((c.y - 14) / 9.5) ** 2, 0, 1)) * 10.5, 10.5)) < 0.55) & inside
    rim = inside & ~erode(inside)
    c.put(bars | rim, K['steel2']); c.put((bars | rim) & (c.x < 14), K['steel3']); c.put((bars | rim) & (c.x > 22), K['steel1'])
    base, belt = c.rect(3, 26, 27, 29), c.rect(5, 13, 26, 14)
    ink(c, base); c.put(base, K['steel1']); c.put(base & (c.y < 27), K['steel3']); c.put(base & (c.x < 6), K['steel4'])
    c.put(belt, K['steel1']); c.put(belt & (c.y < 14), K['steel3'])
    ring = (np.abs(np.hypot(c.x - 15.5, c.y - 3) - 2.4) < 0.7); ink(c, ring); c.put(ring, KG['gold2']); c.put(ring & (c.x < 15.5), KG['gold3'])
    gap = c.rect(14, 16, 21, 25); c.put(gap, hexc('#120e1c'))
    door = c.poly([(21, 15), (29, 18), (29, 29), (21, 26)])           # the door, open towards us
    c.put(outline(door), K['ink'])
    c.put(door & ~erode(door), K['steel3']); c.put(erode(door), hexc('#2a2440'))
    for x in (24, 27):
        c.put(c.rect(x, 17, x, 27) & door, K['steel2'])
    for x in (16, 19):
        c.put(c.pixel(x, 20), KG['crim4'])


# ---------------------------------------------------------------------------------------- Termómetro Loco
def mad_thermometer(c):
    """A brass thermometer whose tube holds four liquids at once (fire, water, earth, air) and bubbles over."""
    tube = c.rect(12, 3, 18, 22) & ~(((c.y < 4) & ((c.x < 13) | (c.x > 18))))
    bulb = c.disc(15.5, 24, 5.6)
    glass = tube | bulb
    back = c.rect(7, 2, 23, 21) & ~glass
    ink(c, back | glass)
    c.put(back, OAK[2]); c.put(back & (c.x < 9), OAK[3]); c.put(back & (c.x > 21), OAK[1]); c.put(back & ((c.y < 3) | (c.y > 20)), KG['gold2'])
    for i, y in enumerate((5, 8, 11, 14, 17)):
        c.put(c.rect(20, y, 21 + (i % 2 == 0), y), K['ink']); c.put(c.rect(9, y, 10, y), K['ink'])
    c.put(outline(glass), K['ink'])
    c.put(glass, hexc('#22304a'))
    fill = (erode(tube) & (c.y > 4)) | erode(bulb)
    bands = ((21, 99, KG['fire2'], KG['fire4']), (16, 21, hexc('#2f6fd0'), hexc('#8fc4ff')), (10, 16, hexc('#8a6a34'), hexc('#d9b45c')), (4, 10, hexc('#7fb8c8'), hexc('#e4fbff')))
    for y0, y1, dark, lite in bands:
        wav = np.sin(c.x * 1.6) * 0.8
        m = fill & (c.y >= y0 + wav) & (c.y < y1 + wav)
        c.put(m, dark); c.put(m & (c.x < 15), lite)
    c.put(c.disc(13.6, 22.3, 1.2), K['white'])
    c.put(c.pixel(13, 6) | c.pixel(13, 7), K['white'])
    for x, y, col in ((25.5, 25, KG['fire3']), (5, 24, hexc('#8fc4ff')), (26, 18, hexc('#d9b45c')), (4.5, 17, hexc('#e4fbff'))):   # drops flung out
        d = c.disc(x, y, 1.4); ink(c, d); c.put(d, col)


# ---------------------------------------------------------------------------------------- Guante sin Dedos
def fingerless_glove(c):
    """A leather glove cut at the knuckles: five empty holes, a strap with a gold buckle and a cyan stitch."""
    palm = c.poly([(7, 14), (23, 14), (23, 21), (20, 26), (10, 26), (7, 20)])
    stubs = np.zeros((S, S), bool)
    tops = ((8.0, 6.5), (13.0, 3.5), (18.0, 3.5), (23.0, 6.0))
    for x, y in tops:
        stubs |= (np.abs(c.x - x) <= 1.9) & (c.y >= y) & (c.y <= 16)
    thumb = c.poly([(21, 18), (27, 14), (30, 16), (24, 23)])
    cuff = c.rect(9, 25, 21, 30)
    m = palm | stubs | thumb | cuff
    ink(c, m)
    shade(c, m, hexc('#2c1a3c'), hexc('#4d2f68'), hexc('#7a52a0'))
    for x, y in tops:                                                 # the cut edges: dark holes with a frayed rim
        hole = ((c.x - x) / 1.9) ** 2 + ((c.y - y) / 1.0) ** 2 <= 1; c.put(hole, K['ink']); c.put((np.abs(c.y - y - 1.2) < 0.6) & (np.abs(c.x - x) <= 1.9), KG['gold1'])
    c.put(c.disc(28.6, 15, 1.4), K['ink'])
    for x, y in tops:
        c.put(c.disc(x, 15.5, 1.2), K['steel1']); c.put(c.pixel(x - 0.5, 15) | c.pixel(x + 0.5, 15), K['steel3'])
    c.put(cuff, hexc('#3a2350')); c.put(c.rect(9, 27, 21, 28), KG['gold1']); b = c.rect(14, 26, 17, 29); c.put(b, KG['gold2']); c.put(b & ~erode(b) & (c.x < 16), KG['gold3']); c.put(c.rect(15, 27, 16, 28), K['ink'])
    for i in range(5):
        c.put(c.pixel(11 + i * 2, 19 + (i % 2)), K['cyan3'])


# ---------------------------------------------------------------------------------------- Cota del Condenado
def doomed_mail(c):
    """A hauberk of black rings run through the heart: the hole still burns, and it still holds."""
    trunk = c.poly([(8, 5), (12, 4), (15.5, 7), (19, 4), (23, 5), (24, 28), (7, 28)])
    sleeves = c.poly([(8, 5), (2, 11), (5, 17), (9, 13)]) | c.poly([(23, 5), (29, 11), (26, 17), (22, 13)])
    m = trunk | sleeves
    ink(c, m)
    c.put(m, K['steel1'])
    rings = m & (((np.floor(c.x) + 2 * (np.floor(c.y) % 2)) % 3) < 1)
    c.put(rings, K['steel2']); c.put(rings & (c.x + c.y < 26), K['steel4']); c.put(m & (c.x > 21) & ~rings, K['steel0'])
    collar = (np.abs(np.hypot(c.x - 15.5, (c.y - 4) * 1.2) - 4.6) < 0.8) & (c.y > 4); c.put(collar & m, KG['gold2'])
    hem = trunk & (c.y > 26); c.put(hem, KG['gold1']); c.put(hem & (c.x < 13), KG['gold2'])
    c.put((c.y > 25) & trunk & ((c.x % 5) < 1), K['ink'])
    wound = c.poly([(12, 13), (15, 11), (16, 14), (20, 12), (18.5, 16), (20.5, 19), (16.5, 18.5), (14.5, 22), (13.5, 18), (10.5, 17.5)])
    c.put(dilate(wound) & m, KG['crim2']); c.put(wound, K['ink'])
    core = c.disc(15.5, 16, 2.0); c.put(core, KG['crim4']); c.put(c.disc(15.2, 15.6, 0.9), K['white'])
    for x, y in ((14, 23), (17, 21), (13.5, 25)):
        c.put(c.pixel(x, y), KG['crim4'])


# ---------------------------------------------------------------------------------------- Vela al Revés
def upside_candle(c):
    """A candle hung by its foot from a brass dish, its flame burning downwards and the wax climbing back up."""
    dish = c.rect(6, 3, 25, 5) | c.rect(9, 5, 22, 7); ring = (np.abs(np.hypot(c.x - 27, c.y - 5) - 2.6) < 0.8)
    stick = c.rect(12, 7, 19, 19)
    ink(c, dish | stick | ring)
    c.put(ring, KG['gold1']); c.put(dish, KG['gold1']); c.put(dish & (c.y < 5) & (c.x < 20), KG['gold3']); c.put(dish & (c.y >= 5) & (c.x < 14), KG['gold2'])
    c.put(stick, PAPER[2]); c.put(stick & (c.x < 14), PAPER[3]); c.put(stick & (c.x > 17), PAPER[1])
    for x, y0, y1 in ((10.5, 6, 11), (20.5, 6, 13), (15.5, 7, 10)):   # drips that climb to the dish
        d = (np.abs(c.x - x) <= 1.0) & (c.y >= y0) & (c.y <= y1) | c.disc(x, y1 + 0.5, 1.3); c.put(outline(d) & ~stick & ~dish, K['ink']); c.put(d, PAPER[3]); c.put(d & (c.x > x + 0.3), PAPER[1])
    c.put(c.rect(15, 20, 16, 21), K['ink'])
    flame = (((c.x - 15.5) / np.clip(4.2 - np.maximum(0, c.y - 24) * 0.75, 0.2, 5)) ** 2 + ((c.y - 24) / 7.0) ** 2 <= 1) & (c.y >= 20) & (c.y <= 31)
    c.put(outline(flame) & ~stick, KG['fire1']); c.put(flame, KG['fire2']); inner = c.disc(15.5, 23.6, 2.7) | c.poly([(13.5, 24), (17.5, 24), (15.5, 28.5)]); c.put(inner, KG['fire4']); c.put(c.disc(15.4, 23, 1.4), K['white'])
    for x, y in ((9, 25), (22, 23), (21, 28)):
        c.put(c.pixel(x, y), KG['fire3'])


# ---------------------------------------------------------------------------------------- Ábaco Quemado
def burnt_abacus(c):
    """A charred abacus: a burnt corner still smoulders and its mana beads are all pushed to one side, counted once."""
    frame = c.rect(3, 6, 28, 28); hole = c.rect(6, 9, 25, 25)
    bite = c.poly([(21, 3), (31, 3), (31, 15), (27, 12), (25, 9), (22, 8)])
    m = frame & ~hole & ~bite
    ink(c, m)
    c.put(m, OAK[1]); c.put(m & (c.x < 5), OAK[2]); c.put(m & (c.y < 8), OAK[2]); c.put(m & ((c.x > 25) | (c.y > 26)), OAK[0])
    char = m & (np.hypot(c.x - 27, c.y - 7) < 11); c.put(char, hexc('#1c1316')); edge = m & dilate(dilate(bite)); c.put(edge, KG['fire2']); c.put(m & dilate(bite), KG['fire4'])
    c.put(hole & ~bite & ~m, hexc('#17111f'))
    c.put(outline(m) & hole, K['ink'])
    for r, y in enumerate((12, 17, 22)):
        rod = c.rect(6, y, 25, y) & ~bite; c.put(rod, K['steel2'])
        for i in range(4 if r != 1 else 3):
            bx = 8.2 + i * 3.6
            bead = ((c.x - bx) / 1.9) ** 2 + ((c.y - y) / 2.3) ** 2 <= 1
            c.put(outline(bead) & hole, K['ink']); c.put(bead, hexc('#2f6fd0')); c.put(bead & (c.x < bx) & (c.y < y + 0.5), hexc('#8fc4ff')); c.put(c.pixel(bx - 0.6, y - 1), K['white'])
        if r:
            bx = 23.5; bead = ((c.x - bx) / 1.9) ** 2 + ((c.y - y) / 2.3) ** 2 <= 1; c.put(outline(bead) & hole, K['ink']); c.put(bead, hexc('#3a3144')); c.put(bead & (c.x < bx) & (c.y < y), hexc('#5d5068'))
    for x, y, col in ((26, 4, KG['fire3']), (28.5, 1.5, hexc('#5d5068')), (24, 1.5, hexc('#5d5068')), (29, 8, KG['fire4'])):
        c.put(c.disc(x, y, 1.0), col)


# ---------------------------------------------------------------------------------------- Balanza Rota
def broken_scale(c):
    """A gold balance with one chain snapped: the pan with the heart hangs by a thread, the other one, full of coins, holds it."""
    post = c.rect(15, 6, 16, 27); foot = c.rect(10, 27, 21, 29) | c.rect(12, 25, 19, 27)
    beam = c.line(4, 12, 27, 6); beam = beam | shift(beam, 0, 1)
    top = c.disc(15.5, 6, 2.2)
    chains = c.line(4, 13, 1, 21) | c.line(4, 13, 8, 21) | c.line(27, 8, 24, 13)
    m = post | foot | beam | top
    c.put(outline(chains), K['ink'])
    ink(c, m)
    c.put(chains, K['steel3'])
    c.put(m, KG['gold1']); c.put((post | foot) & (c.x < 15.5), KG['gold2']); c.put(beam & (c.x < 18), KG['gold2']); c.put(foot & (c.y < 26), KG['gold3']); c.put(top, KG['gold2']); c.put(c.pixel(15, 5), KG['gold3'])
    pan = c.poly([(0, 21), (10, 21), (8, 24), (2, 24)]); ink(c, pan); c.put(pan, KG['gold1']); c.put(pan & (c.y < 22), KG['gold3'])
    for x, y in ((3, 19.5), (6.5, 19.5), (4.8, 17.2)):
        coin = ((c.x - x) / 1.9) ** 2 + ((c.y - y) / 1.5) ** 2 <= 1; ink(c, coin); c.put(coin, KG['gold2']); c.put(coin & (c.y < y), KG['gold3'])
    a = 0.75                                                         # the other pan, falling
    lx, ly = (c.x - 24.5) * math.cos(a) + (c.y - 23) * math.sin(a), -(c.x - 24.5) * math.sin(a) + (c.y - 23) * math.cos(a)
    fall = (np.abs(lx) <= 5.2 - np.maximum(0, ly) * 0.9) & (ly >= -0.8) & (ly <= 2.6); ink(c, fall); c.put(fall, KG['gold1']); c.put(fall & (ly < 0.4), KG['gold3'])
    heart = c.disc(23.3, 16.2, 1.9) | c.disc(26.5, 16.2, 1.9) | c.poly([(21.5, 16.8), (28.3, 16.8), (24.9, 21)]); ink(c, heart); c.put(heart, KG['crim3']); c.put(c.pixel(22.7, 15.5), KG['crim5'])
    for x, y in ((25.5, 11), (22, 12.5)):
        c.put(c.pixel(x, y), K['white'])


# ---------------------------------------------------------------------------------------- Pata de Mono
def monkey_paw(c):
    """A dried paw standing on its severed wrist: a finger curls with each wish; a gold ring on the bound wrist."""
    palm = ((c.x - 15) / 6.6) ** 2 + ((c.y - 18) / 6.0) ** 2 <= 1
    wrist = c.poly([(11, 22), (19, 22), (20, 31), (10, 31)])
    fingers = np.zeros((S, S), bool); nails = np.zeros((S, S), bool)
    for i, (x0, y0, x1, y1, x2, y2) in enumerate(((10, 15, 6, 9, 7, 4), (13.5, 13, 12, 6, 13.5, 1.5), (17, 13, 18, 7, 20, 3))):
        for u in np.linspace(0, 1, 14):
            x = (1 - u) ** 2 * x0 + 2 * u * (1 - u) * x1 + u * u * x2; y = (1 - u) ** 2 * y0 + 2 * u * (1 - u) * y1 + u * u * y2
            fingers |= c.disc(x, y, 1.9 - 0.7 * u)
        nails |= c.disc(x2, y2 - 0.2, 1.0)
    curled = np.zeros((S, S), bool)                                  # the one already spent
    for u in np.linspace(0, 1, 14):
        curled |= c.disc(20 + 4.2 * math.sin(u * 2.6), 14 - 3.0 * math.sin(u * 3.0) + u * 3.4, 1.8 - 0.4 * u)
    thumb = np.zeros((S, S), bool)
    for u in np.linspace(0, 1, 10):
        thumb |= c.disc(20 + u * 6.5, 20 - u * 2.5, 1.9 - 0.6 * u)
    m = palm | wrist | fingers | curled | thumb
    ink(c, m)
    shade(c, m, hexc('#2b1a16'), hexc('#553629'), hexc('#8a6148'))
    c.put(palm & (((c.x - 13) / 3.2) ** 2 + ((c.y - 17) / 2.8) ** 2 <= 1), hexc('#7a5440'))
    for y in (16.5, 19.5):
        c.put(palm & (np.abs(c.y - y - np.sin(c.x * 0.5)) < 0.5) & (np.abs(c.x - 15) < 4), hexc('#2b1a16'))
    c.put(outline(curled) & palm, hexc('#2b1a16'))
    c.put(nails, hexc('#e9dcb8')); c.put(c.disc(26.6, 17.4, 1.0), hexc('#e9dcb8'))
    for y in (24, 26, 28):                                           # bandage and ring
        c.put(wrist & (np.abs(c.y - y) < 0.9), PAPER[2] if y != 26 else PAPER[1])
    c.put(wrist & (c.y > 29), KG['crim2'])
    band = wrist & (np.abs(c.y - 22.6) < 1.0); c.put(band, KG['gold2']); c.put(band & (c.x < 14), KG['gold3']); g = c.disc(15, 22.6, 1.5); c.put(outline(g) & m, K['ink']); c.put(g, KG['crim4']); c.put(c.pixel(14.5, 22), K['white'])


# ---------------------------------------------------------------------------------------- Máscara Partida
CLASS = {'warrior': (hexc('#6e1620'), hexc('#c93442'), hexc('#ff8f86')), 'mage': (hexc('#1d3f86'), hexc('#4f8fe6'), hexc('#c4e2ff')), 'rogue': (hexc('#14513a'), hexc('#3fa56f'), hexc('#b8f0c4'))}


def mask_shape(c, dx=0.0, dy=0.0):
    x, y = c.x - 15.5 - dx, c.y - 5 - dy
    half = np.where(y < 9, 11.0, 11.0 * np.sqrt(np.clip(1 - ((y - 9) / 15.5) ** 2, 0, 1)))
    return (np.abs(x) <= half) & (y >= np.abs(x) * 0.12 - 1.5) & (y <= 24), x, y


def mask_face(c, m, x, y, cols):
    c.put(outline(m), K['ink'])
    c.put(m, cols[1]); c.put(m & (x + y * 0.4 < -3), cols[2]); c.put(m & (x > 6), cols[0])
    for side in (-1, 1):
        eye = (((x - side * 4.8) / 2.9) ** 2 + ((y - 8.5 - (x - side * 4.8) * side * -0.25) / 1.7) ** 2 <= 1) & m
        c.put(dilate(eye) & m, cols[0]); c.put(eye, K['ink'])
    c.put(m & (np.abs(y - 16.5 + x * x * 0.07) < 0.8) & (np.abs(x) < 4.6), K['ink'])
    c.put(m & ~erode(m) & (x < 0), KG['gold3']); c.put(m & ~erode(m) & (x >= 0), KG['gold1'])


def split_mask(c):
    """A mask broken down the middle: one half bone, the other waiting to be somebody."""
    crack = lambda y: 1.3 * np.where((np.floor(y / 2.5) % 2) == 0, 1, -1)
    m, x, y = mask_shape(c, -1.6, 0.8); left = m & (x < crack(y) - 0.2)
    mask_face(c, left, x, y, (hexc('#9a90b4'), hexc('#d9d2ea'), K['white']))
    m, x, y = mask_shape(c, 1.8, -1.2); right = m & (x > crack(y) + 0.6)
    mask_face(c, right, x, y, (hexc('#33205a'), K['violet2'], K['violet4']))
    for px, py in ((15, 2), (17, 28), (13, 30)):
        c.put(c.pixel(px, py), K['violet4'])


def class_mask(kind):
    def draw(c):
        m, x, y = mask_shape(c)
        mask_face(c, m, x, y, CLASS[kind])
        if kind == 'warrior':                                        # a nose guard and a crest
            s = c.rect(15, 2, 16, 17); c.put(s & m, KG['gold2']); crest = c.poly([(12, 5), (15.5, -1), (19, 5)]); ink(c, crest); c.put(crest, KG['gold2']); c.put(crest & (c.x < 15.5), KG['gold3'])
        elif kind == 'mage':                                         # a crystal on the brow
            gm = (np.abs(c.x - 15.5) / 3.0 + np.abs(c.y - 6) / 4.4) <= 1; c.put(outline(gm), K['ink']); c.put(gm, hexc('#c4e2ff')); c.put(gm & (c.x < 15.5) & (c.y < 6), K['white'])
        else:                                                        # a scarf's knot and a cut over the eye
            cut = c.line(18, 7, 23, 17); c.put(dilate(cut) & m, CLASS[kind][0]); c.put(cut & m, KG['crim4']); band = m & (np.abs(y - 3.0) < 1.3); c.put(band, K['violet2']); c.put(band & (x < 0), K['violet3'])
            for i in range(5):
                k = c.disc(26 + i * 0.9, 8 + i * 1.6, 1.4); c.put(outline(k) & ~m, K['ink']); c.put(k & ~m, K['violet2'])
    draw.__doc__ = 'The mended mask, painted as the ' + kind + '.'
    return draw


ICONS = {
    'Mapa Rasgado': torn_map,
    'Muñeco de Trapo': rag_doll,
    'Baraja de Otro': foreign_deck,
    'Jaula Vacía': empty_cage,
    'Termómetro Loco': mad_thermometer,
    'Guante sin Dedos': fingerless_glove,
    'Cota del Condenado': doomed_mail,
    'Vela al Revés': upside_candle,
    'Ábaco Quemado': burnt_abacus,
    'Balanza Rota': broken_scale,
    'Pata de Mono': monkey_paw,
    'Máscara Partida': split_mask,
    'Máscara de la Guerrera': class_mask('warrior'),
    'Máscara del Mago': class_mask('mage'),
    'Máscara de la Pícara': class_mask('rogue'),
}

if __name__ == '__main__':
    sys.exit(atlas.main(ICONS, __doc__, 'unique_relic_icons.py', 'unique_relics.png'))
