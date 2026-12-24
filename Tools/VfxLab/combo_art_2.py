"""Animated pixel-art illustrations for the mage's combo cards (Domain ComboContent; 88x64, 24 frames at 12 fps, seamless loop). See
combo_art.py for the shared bits and docs/art-style.md for the vocabulary (elements in their inks, reactions in pink).
  rosa_de_los_vientos   Rosa de los Vientos (el elemento que falta): the needle of a compass rose spins and stops on the dark one.
  quinto_elemento       Quinto Elemento (repite la última reacción): the four elements circle a fifth light that bursts twice.
  embalse_arcano        Embalse Arcano (guarda tu maná): crystals fall behind a dam, the level climbs and the gate opens at last.
  espiral_arcana        Espiral Arcana (dobla cada vez): orbs leave a spiral one after another, each twice as big.
  huevo_de_dragon       Huevo de Dragón (10 de Fuego): flames feed an egg on its nest; cracks open and an eye looks out.
  cataclismo_perfecto   Cataclismo Perfecto (los 4 elementos): four pillars meet over the stones and fall on every sigil.
  deja_vu               Déjà Vu (repite tu turno): three cards cross under the clock and cross again as echoes.
  supernova             Supernova (se dobla por maná): a star swallows the crystals and rings of 2, 4, 8 and 16 tear the night.
  gran_conjuncion       Gran Conjunción (6 reacciones): six lights take their places round a sign and a pillar falls from the sky.
  dragon                Dragón: a dragon's head opens its jaws and its fire sweeps the field.
"""
import math

import numpy as np

from pixelkit import hexc, dilate, erode, shift
from rogue_art import AW, AH, FRAMES, K, L, ease_out, ease_in_out, outline_mask
from mage_art import sparks, ellipse_ring, flame, twinkling_stars
from warrior_art import shake
from rogue_pool_art import mana_drop
from rogue_pool_art_4 import nebula
from rogue_pool_art_5 import type_card
from rogue_pool_art_6 import clock_tower
from warrior_pool_art import foe_sigil, KW, LW
from warrior_pool_art_3 import standing_stones, impact
from warrior_pool_art_4 import mountain_top
from mage_pool_art import KG, LG, lerp, smoke, elem_glyph, elem_orb, reaction_burst, sea_cliff, arcane_hall, night_badlands, fire_burst, ELEM
from mage_pool_art_2 import fire_pillar, glyph_rune
from unique_art import blank, finish, flash_star, CRIM, GOLD, WARM, BLUE, LB
from combo_art import VIO, CYA, STONE, ring, burst, beam, last_hit

KINDS = ('fire', 'water', 'earth', 'air')
PINK = (KG['pink4'], KG['pink3'], KG['pink1'])
FIRE = (KG['fire5'], KG['fire3'], KG['fire1'])


# ---------------------------------------------------------------------------------------- Rosa de los Vientos
RV_STOP = 13


def rosa_de_los_vientos_frame(f):
    t = f / FRAMES
    c, g = blank()
    sea_cliff(c, g, t)
    x, y = 44.0, 32.0
    q = np.hypot(c.x - x, c.y - y); th = np.arctan2(c.y - y, c.x - x)
    disc = q <= 21
    c.put(outline_mask(disc), K['ink']); c.put(disc, hexc('#221a38')); c.put(disc & (q > 18.2), GOLD[2]); c.put(disc & (q > 20), GOLD[0]); c.put(disc & (np.abs(q - 17.8) < 0.5), K['ink'])
    c.put(disc & (q > 18.2) & (((th / math.pi * 16) % 1) < 0.18), GOLD[0]); g.add(disc & (q > 18.2), LG['gold'], 0.18)
    for i in range(8):                                                # the star of the winds
        a = i * math.pi / 4; r = 17 if i % 2 == 0 else 10; w = 0.34 if i % 2 == 0 else 0.3
        for s in (-1, 1):
            p = c.poly([(x, y), (x + math.cos(a + s * w) * 5, y + math.sin(a + s * w) * 5), (x + math.cos(a) * r, y + math.sin(a) * r)])
            c.put(p, hexc('#cfc3ea') if s < 0 else hexc('#6d5f9a'))
    pts = ((x, 6.0), (76.0, y), (x, 58.0), (12.0, y))
    for i, k in enumerate(KINDS):                                     # three lit, one missing until the needle finds it
        on = i != 2 or RV_STOP <= f < 22
        elem_glyph(c, g, *pts[i], k, s=1.25 if on else 1.05, a=1.0 if on else 0.32, gain=1.1 if on else 0.0, t=t)
        if not on:
            ring(c, g, *pts[i], 6.5, KG['clay3'], LG['clay'], 0.5, 0.6)
    if f < RV_STOP:
        u = f / float(RV_STOP); ang = -math.pi / 2 + ease_out(u) * (5 * math.pi)
    else:
        ang = math.pi / 2 + (0.22, -0.14, 0.07, 0.0)[min(3, f - RV_STOP)]
        if f >= 20:
            ang = lerp(math.pi / 2, math.pi * 1.5, ease_in_out((f - 19) / 5.0))
    ux, uy = math.cos(ang), math.sin(ang)
    for s, col, hi in ((1, KW['crim3'], KW['crim5']), (-1, hexc('#98a2c0'), K['white'])):
        n = c.poly([(x - uy * 2.4, y + ux * 2.4), (x + uy * 2.4, y - ux * 2.4), (x + s * ux * 15.5, y + s * uy * 15.5)])
        c.put(outline_mask(n), K['ink']); c.put(n, col); c.put(c.line(x, y, x + s * ux * 14, y + s * uy * 14), hi)
    c.put(c.disc(x, y, 2.2), GOLD[0]); c.put(c.disc(x, y, 1.0), K['ink'])
    burst(c, g, f, RV_STOP, *pts[2], (KG['clay5'], KG['clay4'], KG['clay2']), LG['clay'], 6201, arm=14, count=12, reach=12)
    finish(c, g, t, 6205, K['cyan3'], GOLD[0], L['cyan'])
    return c, g


# ---------------------------------------------------------------------------------------- Quinto Elemento
QE_HITS = (6, 14)


def quinto_elemento_frame(f):
    t = f / FRAMES
    c, g = blank()
    arcane_hall(c, g, t)
    x, y = 44.0, 30.0
    age = last_hit(f, QE_HITS)
    pull = max(0.0, 1 - min((h - f) % FRAMES for h in QE_HITS) / 4.0)
    r = 23 - 9 * pull if not (0 <= age <= 5) else 14 + 9 * ease_out(age / 5.0)
    for i, k in enumerate(KINDS):
        a = t * 2 * math.pi + i * math.pi / 2
        px, py = x + math.cos(a) * r, y + math.sin(a) * r * 0.82
        for j in range(1, 6):
            b = a - j * 0.13; m = c.pixel(x + math.cos(b) * r, y + math.sin(b) * r * 0.82); c.put(m, ELEM[k][0][3], 0.8 - 0.13 * j); g.add(m, ELEM[k][1], 0.6)
        elem_glyph(c, g, px, py, k, s=1.35, gain=1.2, t=t)
    s = 5.2 + 1.3 * math.sin(t * 4 * math.pi) + 3 * pull
    core = (np.abs(c.x - x) + np.abs(c.y - y)) <= s * 1.35            # the fifth: a white diamond
    c.put(dilate(core) & ~core, K['ink']); c.put(core, PINK[1]); c.put(core & (c.x + c.y < x + y), PINK[0]); c.put((np.abs(c.x - x) + np.abs(c.y - y)) <= s * 0.6, K['white']); g.add(dilate(core), LG['pink'], 0.9)
    for i, h in enumerate(QE_HITS):
        a = f - h
        if 0 <= a <= 7:
            reaction_burst(c, g, x, y, a, 'fire', 'water', size=1.25 + 0.55 * i, gain=1.3)
        burst(c, g, f, h, x, y, PINK, LG['pink'], 6211 + i, arm=17 + 9 * i, count=16 + 10 * i, reach=20 + 12 * i, gravity=0.02)
    finish(c, g, t, 6215, PINK[1], K['violet3'], LG['pink'])
    if f == QE_HITS[1]:
        shake(c, g, 1, 0)
    return c, g


# ---------------------------------------------------------------------------------------- Embalse Arcano
def embalse_arcano_frame(f):
    t = f / FRAMES
    c, g = blank()
    night_badlands(c, g, t)
    open_ = 18
    full = min(1.0, f / 16.0) if f < open_ else max(0.0, 1 - (f - open_ + 1) / 5.5)
    top = lerp(52.0, 21.0, full)
    wall = c.poly([(56, 14), (66, 14), (73, 64), (56, 64)])
    bank = c.poly([(0, 26), (6, 24), (9, 64), (0, 64)])
    pool = (c.x < 56) & (c.x > 5) & (c.y >= top + np.sin(c.x * 0.35 + t * 4 * math.pi) * 0.8)
    c.put(pool, BLUE[2]); c.put(pool & (c.y > top + 12), hexc('#1c4a96')); c.put(pool & ~shift(pool, 0, 1), CYA[0]); c.put(pool & (((c.x + c.y * 2 + f * 2) % 13) < 1.5) & (c.y > top + 3), BLUE[1], 0.8); g.add(pool, LB, 0.16 + 0.16 * full); g.add(pool & (c.y < top + 2.5), LB, 0.9)
    c.put(outline_mask(bank), K['ink']); c.put(bank, STONE[1]); c.put(outline_mask(wall), K['ink']); c.put(wall, STONE[2]); c.put(wall & (c.x < 58), STONE[3]); c.put(wall & (((c.y - 14) % 7) < 1), STONE[0]); c.put(wall & (((c.x + (np.floor((c.y - 14) / 7) % 2) * 4) % 8) < 1), STONE[0])
    for i in range(5):                                                # runes along the wall count what is kept
        yy = 55 - i * 8; on = top <= yy + 2 or (f >= open_ and f < 21)
        m = (np.abs(c.x - 61) + np.abs(c.y - yy)) <= 2.2; c.put(m, CYA[1] if on else STONE[0]); g.add(m, L['cyan'], 1.0 if on else 0.0)
    if f >= open_:                                                    # everything at once
        a = f - open_
        for j in range(26):
            u = j / 25.0
            if u * 6 <= a + 1.5:
                px, py = 66 + u * 24, 36 + (u * 24) ** 2 * 0.042
                m = c.disc(px, py, 3.6 - 1.2 * (a / 6.0)); c.put(m, BLUE[2]); c.put(c.disc(px, py - 1, 2.0), BLUE[1]); c.put(c.pixel(px, py - 2), K['white']); g.add(m, LB, 0.8)
        burst(c, g, f, open_, 66, 37, BLUE, LB, 6221, arm=18, count=18, reach=16, gravity=0.16)
    for i in range(4):                                                # the crystals nobody spent
        b = i * 4; a = f - b
        px = (17.0, 33.0, 24.0, 41.0)[i]; end = lerp(52.0, 21.0, min(1.0, (b + 4) / 16.0))
        if 0 <= a <= 4:
            mana_drop(c, g, px, lerp(-6, end, (a / 4.0) ** 1.5), size=1.45, gain=1.4)
        flash_star(c, g, f, b + 4, px, end, 9, BLUE, LB, 1.3)
        if 0 <= a - 4 <= 4:
            ring(c, g, px, end + 1, 3 + (a - 4) * 2.4, CYA[0], LB, 1 - (a - 4) / 5.0, 0.6, 0.3)
    finish(c, g, t, 6225, BLUE[1], CYA[0], LB)
    return c, g


# ---------------------------------------------------------------------------------------- Espiral Arcana
def espiral_arcana_frame(f):
    t = f / FRAMES
    c, g = blank()
    nebula(c, g, t)
    x, y = 36.0, 34.0
    dx, dy = c.x - x, c.y - y
    q, th = np.hypot(dx, dy * 1.12), np.arctan2(dy, dx)
    arm = ((np.log(np.maximum(q, 0.8)) * 2.9 - th - t * 2 * math.pi) % math.pi) < 0.72      # two arms, half a turn is a loop
    m = arm & (q < 30) & (q > 2.5)
    c.put(m, K['violet1'], np.clip(1.15 - q / 30, 0, 1)); c.put(m & (q < 19), K['violet2'], 0.9); c.put(m & (q < 10), K['violet3']); g.add(m, L['violet'], np.clip(0.9 - q / 30, 0, 1))
    core = c.disc(x, y, 3.4 + 0.6 * math.sin(t * 8 * math.pi)); c.put(core, K['white']); g.add(dilate(dilate(core)), L['violet'], 1.2)
    hx, hy = 78.0, 22.0
    r_of, born = (1.5, 2.6, 4.2, 6.8), (0, 5, 10, 15)
    age = -99
    for i, (r, b) in enumerate(zip(r_of, born)):                      # 4, 8, 16, 32
        a = f - b
        if 0 <= a <= 4:
            u = a / 4.0; th0 = 2.2 + u * 4.2; rr = 4 + 20 * u
            px, py = lerp(x + math.cos(th0) * rr, hx, u ** 2), lerp(y + math.sin(th0) * rr * 0.8, hy, u ** 2)
            o = c.disc(px, py, r + 1); c.put(outline_mask(o), K['ink']); c.put(o, K['violet2']); c.put(c.disc(px - r * 0.2, py - r * 0.2, r * 0.75), K['violet3']); c.put(c.disc(px - r * 0.3, py - r * 0.3, max(0.8, r * 0.38)), K['white']); g.add(dilate(dilate(o)), L['violet'], 0.9)
        burst(c, g, f, b + 4, hx, hy, VIO, L['violet'], 6231 + i, arm=int(6 + 6 * i), count=5 + 6 * i, reach=5 + 6.5 * i, gravity=0.05)
        if a >= 4:
            age = a - 4
    foe_sigil(c, g, hx, hy, t, r=7.0, hit=age if 0 <= age <= 4 else -99)
    for i in range(4):                                                # and each time it asks for one more crystal
        on = i < (0 if f < 5 else 1 if f < 10 else 2 if f < 15 else 3)
        if on:
            mana_drop(c, g, 64 + i * 8.0, 56.0, size=1.1, gain=1.1)
    finish(c, g, t, 6235, K['violet3'], K['cyan3'], L['violet'])
    if f == 19:
        shake(c, g, 1, 0)
    return c, g


# ---------------------------------------------------------------------------------------- Huevo de Dragón
HD_CRACK = (5, 10, 14)


def huevo_de_dragon_frame(f):
    t = f / FRAMES
    c, g = blank()
    night_badlands(c, g, t, lava=0.8)
    x, y = 44.0, 33.0
    n = sum(1 for h in HD_CRACK if f >= h) if f < 21 else 0
    age = last_hit(f, HD_CRACK)
    lean = (0.14, -0.12, 0.07, 0.0)[age] if 0 <= age <= 3 else 0.0
    for i in range(7):                                                # the nest, burning
        flame(c, g, 18 + i * 8.7, 60, 13 + (i % 3) * 4 + 2 * n, 5.0, t, i * 0.37, gain=0.9)
    co, si = math.cos(lean), math.sin(lean)
    lx, ly = (c.x - x) * co + (c.y - y - 18) * si, -(c.x - x) * si + (c.y - y - 18) * co + 18
    egg = (lx / (13.5 - np.clip(-ly, 0, 20) * 0.22)) ** 2 + (ly / 19.0) ** 2 <= 1
    c.put(outline_mask(egg), K['ink']); c.put(egg, hexc('#7a2436')); c.put(egg & (lx < 4) & (ly < 9), hexc('#a8384a')); c.put(egg & (lx < -2) & (ly < 1), hexc('#cf5a5e'))
    sc = egg & (((np.floor((ly + 40) / 5) % 2) * 3.5 + lx + 40) % 7 < 1) | egg & (((ly + 40) % 5) < 0.9) & (((np.floor((ly + 40) / 5) % 2) * 3.5 + lx + 40) % 7 < 3.6)
    c.put(sc, hexc('#4e1526')); g.add(egg, LG['fire'], 0.08 + 0.07 * n)
    rim = egg & ~erode(egg); c.put(rim & (c.y > y + 6), KG['fire3']); g.add(rim & (c.y > y + 2), LG['fire'], 0.6)
    cracks = (((-3, -12), (1, -6), (-4, -2), (0, 4)), ((1, -6), (7, -8), (9, -3)), ((0, 4), (6, 7), (5, 12), (-4, -2), (-10, 1)))
    for i in range(n):
        for (ax, ay), (bx, by) in zip(cracks[i], cracks[i][1:]):
            m = c.line(x + ax, y + ay, x + bx, y + by) & egg; c.put(dilate(m) & egg, KG['fire1']); c.put(m, KG['fire5']); g.add(dilate(m), LG['fire'], 1.0)
        burst(c, g, f, HD_CRACK[i], x + cracks[i][1][0], y + cracks[i][1][1], WARM, LG['fire'], 6241 + i, arm=13 + 4 * i, count=12, reach=13, gravity=0.12)
    if n == 3:                                                        # something looks out
        o = min(1.0, (f - HD_CRACK[2]) / 2.0) if f < 19 else max(0.0, 1 - (f - 18) / 3.0)
        e = ((c.x - x - 1) / 6.2) ** 2 + ((c.y - y - 1) / max(0.4, 3.6 * o)) ** 2 <= 1; c.put(outline_mask(e), K['ink']); c.put(e, GOLD[1]); c.put(e & (np.abs(c.x - x - 1) < 3.4), GOLD[0]); c.put(e & (np.abs(c.x - x - 1) < 0.9), K['ink']); g.add(dilate(e), LG['gold'], 1.0 * o)
    finish(c, g, t, 6245, KG['fire3'], KG['fire5'], LG['fire'])
    return c, g


# ---------------------------------------------------------------------------------------- Cataclismo Perfecto
CP_BORN, CP_FALL = (1, 3, 5, 7), 12


def cataclismo_perfecto_frame(f):
    t = f / FRAMES
    c, g = blank()
    standing_stones(c, g, t)
    x, y = 44.0, 17.0
    home = ((9.0, 50.0), (30.0, 56.0), (58.0, 56.0), (79.0, 50.0))
    foes = ((16.0, 43.0), (44.0, 47.0), (72.0, 43.0)); age = f - CP_FALL
    for i, (sx, sy) in enumerate(foes):
        foe_sigil(c, g, sx + ((2, -2, 1)[age] if 0 <= age <= 2 else 0), sy, t, r=6.8, hit=age if 0 <= age <= 9 else -99)
    grow = 0.0
    for i, k in enumerate(KINDS):
        a = f - CP_BORN[i]; pal, light = ELEM[k]
        if 0 <= a and f < CP_FALL:
            grow += 0.25; u = min(1.0, (a + 1) / 4.0); hx, hy = home[i]
            for j in range(26):                                       # a ribbon of each element rises to the middle
                v = j / 25.0 * u
                px, py = lerp(hx, x, v) + math.sin(v * 7 + i * 1.7 + t * 4 * math.pi) * 3.2 * math.sin(v * math.pi), lerp(hy, y, v)
                m = c.disc(px, py, 1.9); c.put(m, pal[2]); c.put(c.disc(px - 0.5, py - 0.5, 0.9), pal[4]); g.add(m, light, 0.7)
        if f < CP_FALL:
            elem_glyph(c, g, *home[i], k, s=1.1, a=1.0 if a >= 0 else 0.4, gain=1.2 if a >= 0 else 0.2, t=t)
    if f < CP_FALL:
        r = 2 + 8.5 * grow
        q, th = np.hypot(c.x - x, c.y - y), (np.arctan2(c.y - y, c.x - x) + t * 6 * math.pi) % (2 * math.pi)
        orb = q <= r; c.put(outline_mask(orb), K['ink'])
        for i, k in enumerate(KINDS):
            s = orb & (th >= i * math.pi / 2) & (th < (i + 1) * math.pi / 2); c.put(s, ELEM[k][0][3]); g.add(s, ELEM[k][1], 0.6)
        c.put(q <= r * 0.45, K['white']); g.add(q <= r * 0.6, L['white'], 0.6 * grow)
    if 0 <= age <= 6:                                                 # and it all comes down
        k = 1 - age / 7.0
        for i, (sx, sy) in enumerate(foes):
            w = (4.5, 5.5, 4.2, 3.0, 2.0, 1.2, 0.6)[age]
            for j, kind in enumerate(KINDS):
                off = (j - 1.5) * w * 0.55
                bm = (np.abs(c.x - lerp(x, sx, np.clip((c.y - y) / (sy - y), 0, 1)) - off) <= w * 0.32) & (c.y >= y - 2) & (c.y <= sy); c.put(bm, ELEM[kind][0][3], k); g.add(bm, ELEM[kind][1], 0.8 * k)
        ring(c, g, x, y, 6 + age * 6, K['white'], L['white'], k, 1.4 - 0.15 * age)
    for i, (sx, sy) in enumerate(foes):
        burst(c, g, f, CP_FALL, sx, sy, (K['white'], (KG['fire3'], KG['aqua3'], KG['air3'])[i], (KG['clay4'], KG['pink3'], KG['fire3'])[i]), L['white'], 6251 + i, arm=18, count=16, reach=17, gravity=0.1)
    finish(c, g, t, 6255, KG['fire3'], KG['aqua3'], L['white'])
    if age in (0, 1):
        shake(c, g, 0, 1 if age == 0 else -1)
    return c, g


# ---------------------------------------------------------------------------------------- Déjà Vu
def deja_vu_frame(f):
    t = f / FRAMES
    c, g = blank()
    clock_tower(c, g, t)
    x, y = 44.0, 23.0
    q, th = np.hypot(c.x - x, c.y - y), np.arctan2(c.y - y, c.x - x)
    dial = q <= 20; c.put(outline_mask(dial), K['ink']); c.put(dial, hexc('#141a34')); c.put(dial & (q > 17.6), hexc('#46527e')); c.put(dial & (q > 19), CYA[1]); g.add(dial & (q > 19), L['cyan'], 0.5)
    for i in range(12):
        a = i * math.pi / 6; m = c.disc(x + math.cos(a) * 14.8, y + math.sin(a) * 14.8, 1.2 if i % 3 == 0 else 0.7); c.put(m, CYA[1]); g.add(m, L['cyan'], 0.5)
    u = f / 12.0 if f < 12 else 1 - (f - 12) / 12.0                   # forward, and back again
    for ln, a, w in ((13.5, -math.pi / 2 + u * 2 * math.pi, 0), (8.5, -math.pi / 2 + u * math.pi / 2, 1)):
        m = c.line(x, y, x + math.cos(a) * ln, y + math.sin(a) * ln); m = dilate(m) if w else m; c.put(dilate(m) & ~m, K['ink']); c.put(m, K['white']); g.add(m, L['cyan'], 0.7)
    sweep = dial & (q < 17) & (((th + math.pi / 2) % (2 * math.pi)) < u * 2 * math.pi); c.put(sweep & (((c.x + c.y) % 2) < 1), CYA[2], 0.55); g.add(sweep, L['cyan'], 0.12)
    c.put(c.disc(x, y, 1.6), GOLD[0])
    kinds = ('attack', 'skill', 'attack')
    for echo in (False, True):
        for i, k in enumerate(kinds):
            a = f - (i * 3 + (12 if echo else 0))
            if not 0 <= a <= 7:
                continue
            v = a / 7.0; px, py = lerp(-8, 96, v), 49 - math.sin(v * math.pi) * 7
            alpha = 0.55 if echo else 1.0
            for j in range(1, 4):
                m = c.rect(int(px - j * 5) - 4, int(py) - 6, int(px - j * 5) - 2, int(py) + 6) & (((c.x + c.y) % 2) < 1); c.put(m, CYA[1] if echo else GOLD[1], 0.5 - 0.12 * j)
            type_card(c, g, px, py, k, alpha=alpha, glow=0.9 if echo else 0.3, size=1.45)
            if echo:                                                  # the same one, made of light
                e = c.rect(int(px) - 7, int(py) - 9, int(px) + 7, int(py) + 9); rim = dilate(e) & ~e; c.put(rim, CYA[0]); g.add(e, L['cyan'], 0.45); g.add(rim, L['cyan'], 1.0)
    flash_star(c, g, f, 12, x, y, 24, CYA, L['cyan'], 1.8)
    if 12 <= f <= 17:
        ring(c, g, x, y, 20 + (f - 12) * 5, CYA[0], L['cyan'], 1 - (f - 12) / 6.0, 1.0)
    finish(c, g, t, 6265, CYA[1], GOLD[0], L['cyan'])
    return c, g


# ---------------------------------------------------------------------------------------- Supernova
SN_BLAST = 12


def supernova_frame(f):
    t = f / FRAMES
    c, g = blank()
    nebula(c, g, t)
    c.put(c.rect(0, 0, AW - 1, AH - 1), hexc('#0a0716'), 0.55); twinkling_stars(c, g, t, 6271, 26, (2, 2, 86, 62))
    x, y = 44.0, 32.0; age = f - SN_BLAST
    q = np.hypot(c.x - x, c.y - y); th = np.arctan2(c.y - y, c.x - x)
    if age < 0:                                                       # it swallows every crystal and shrinks
        for i in range(5):
            a = f - i * 1.6; u = min(1.0, max(0.0, a / 5.0)); an = i * 2 * math.pi / 5 + 0.4 + u * 1.6
            if a < 5:
                r = lerp(27, 3, u ** 1.7); mana_drop(c, g, x + math.cos(an) * r, y + math.sin(an) * r * 0.85, size=1.5 - 0.7 * u, gain=1.5)
        r = lerp(7.0, 3.0, max(0.0, (f - 7) / 5.0)) + 0.6 * math.sin(f * 2.4) if f > 2 else 6 + f * 0.4
        for rr, col, k in ((r + 5, K['violet1'], 0.4), (r + 2.6, K['violet2'], 0.75), (r + 0.8, K['violet3'], 1.0), (r * 0.72, K['white'], 1.0)):
            m = q <= rr; c.put(m, col, k); g.add(m, L['violet'], 0.3)
        spikes = (np.abs(np.sin(th * 2)) < 0.10) & (q < r + 9); c.put(spikes, K['violet3'], 0.8); g.add(spikes, L['violet'], 0.5)
    else:                                                             # 2, 4, 8, 16…
        k = max(0.0, 1 - age / 11.0)
        for i in range(4):
            a = age - i
            if 0 <= a <= 8:
                rr = 5 + a * (4.0 + i * 1.6); cols = (KG['fire5'], KG['fire3'], K['violet3'], K['cyan3']); lt = (LG['fire'], LG['fire'], L['violet'], L['cyan'])
                ring(c, g, x, y, rr, cols[i], lt[i], 1 - a / 9.0, 2.0 - 0.17 * a)
        rays = (np.abs(np.sin(th * 4 + 0.35)) < 0.16 * k) & (q < 10 + age * 9); c.put(rays, K['white'], k); g.add(rays, LG['fire'], 0.8 * k)
        r = (13, 17, 15, 12, 9.5, 7.5, 6, 5, 4.6, 5, 5.5, 6)[min(11, age)]
        for rr, col, kk in ((r + 3, KG['fire1'], 0.7), (r + 1, KG['fire3'], 1.0), (r * 0.8, KG['fire5'], 1.0), (r * 0.55, K['white'], 1.0)):
            m = q + np.sin(th * 7 + f) * 0.8 * k <= rr; c.put(m, col if age < 8 else (K['violet1'], K['violet2'], K['violet3'], K['white'])[(KG['fire1'] is col) * 0 + (KG['fire3'] is col) * 1 + (KG['fire5'] is col) * 2 + (K['white'] is col) * 3], kk); g.add(m, LG['fire'] if age < 8 else L['violet'], 0.4)
        sparks(c, g, f, SN_BLAST, x, y, 6275, 40, (1.6, 4.6), 8, (K['white'], KG['fire3'], K['violet3']), LG['fire'], gravity=0.0)
        flash_star(c, g, f, SN_BLAST, x, y, 34, (K['white'], KG['fire3']), LG['fire'], 2.0)
    finish(c, g, t, 6277, K['violet3'], KG['fire3'], L['violet'], n=3)
    if age in (0, 1, 2):
        shake(c, g, (1, -1, 0)[age], (0, 1, -1)[age])
    return c, g


# ---------------------------------------------------------------------------------------- Gran Conjunción
GC_PAIRS = (('fire', 'water'), ('fire', 'earth'), ('fire', 'air'), ('water', 'earth'), ('water', 'air'), ('earth', 'air'))
GC_ALL = 14


def gran_conjuncion_frame(f):
    t = f / FRAMES
    c, g = blank()
    mountain_top(c, g, t)
    x, y = 44.0, 31.0; age = f - GC_ALL
    pts = [(x + math.cos(-math.pi / 2 + i * math.pi / 3) * 25, y + math.sin(-math.pi / 2 + i * math.pi / 3) * 23) for i in range(6)]
    n = min(6, f // 2 + 1) if f < 21 else 0
    done = 0.0 if age < 0 else 1.0 if f < 20 else max(0.0, 1 - (f - 19) / 3.0)
    ring(c, g, x, y, 24, K['violet2'], L['violet'], 0.45 + 0.5 * done, 0.6, 0.93)
    for tri in ((0, 2, 4), (1, 3, 5)):                                # the sign they draw together
        for a, b in zip(tri, tri[1:] + tri[:1]):
            on = a < n and b < n
            m = c.line(*pts[a], *pts[b]); c.put(m, PINK[1] if on else K['violet1'], 1.0 if on else 0.5); g.add(m, LG['pink'], (0.45 + 0.8 * done) if on else 0.0)
    if done > 0:
        w = (3, 8, 7, 6, 5, 4)[min(5, age)] * done
        pillar = np.abs(c.x - x) <= w; c.put(pillar & (c.y < 54), PINK[1], 0.55 * done); core = np.abs(c.x - x) <= w * 0.45; c.put(core & (c.y < 55), K['white'], 0.95 * done); g.add(pillar, LG['pink'], 0.7 * done); g.add(core, L['white'], 0.6 * done)
        ring(c, g, x, 54, 8 + age * 4.5, PINK[0], LG['pink'], max(0.0, 1 - age / 7.0), 1.1, 0.32)
    for i, (px, py) in enumerate(pts):
        on = i < n
        disc = c.disc(px, py, 5.4); c.put(outline_mask(disc), K['ink']); a, b = GC_PAIRS[i]
        half = (c.x - px) + (c.y - py) < 0
        for part, kd in ((disc & half, a), (disc & ~half, b)):
            c.put(part, ELEM[kd][0][3 if on else 1]); g.add(part, ELEM[kd][1], 0.7 if on else 0.0)
        c.put(disc & ~erode(disc), K['white'] if on else K['violet1']); c.put(c.disc(px - 1.5, py - 1.5, 1.1), K['white'], 1.0 if on else 0.3)
        flash_star(c, g, f, i * 2, px, py, 10, PINK, LG['pink'], 1.3)
    burst(c, g, f, GC_ALL, x, y, PINK, LG['pink'], 6281, arm=30, count=30, reach=36, gravity=0.0)
    finish(c, g, t, 6285, PINK[1], K['violet3'], LG['pink'])
    if age in (0, 1):
        shake(c, g, 0, 1 if age == 0 else -1)
    return c, g


# ---------------------------------------------------------------------------------------- Dragón
DR_FIRE = 8


def dragon_frame(f):
    t = f / FRAMES
    c, g = blank()
    night_badlands(c, g, t, lava=1.0)
    age = f - DR_FIRE
    gape = 0.12 if f < 4 else (f - 3) / 5.0 if f < DR_FIRE else 1.0 if f < 18 else max(0.12, 1 - (f - 17) / 4.0)
    back = -2.5 * math.sin(min(1.0, max(0.0, (f - 3) / 5.0)) * math.pi) if f < DR_FIRE else 1.5 if f < 18 else 0.0
    ox, oy = back, math.sin(t * 2 * math.pi) * 0.8
    foes = ((62.0, 17.0), (76.0, 32.0), (66.0, 49.0))
    for i, (sx, sy) in enumerate(foes):
        h = age - 2 - i
        foe_sigil(c, g, sx + ((2, -2, 1)[h] if 0 <= h <= 2 else 0), sy, t, r=6.8, hit=h if 0 <= h <= 6 else -99)
    P = lambda pts: c.poly([(px + ox, py + oy) for px, py in pts])
    RED, DARK, HI = hexc('#a8323e'), hexc('#641a2c'), hexc('#e0645a')
    neck = P([(-4, 34), (8, 24), (20, 26), (24, 40), (14, 64), (-4, 64)])
    d = 9 * gape
    lower = P([(13, 37), (30, 39 + d * 0.7), (46, 38 + d), (44, 42 + d), (28, 46 + d * 0.7), (14, 45)])
    upper = P([(6, 28), (14, 17), (25, 15), (33, 21 - d * 0.2), (48, 24 - d * 0.45), (52, 30 - d * 0.45), (47, 35 - d * 0.35), (30, 35), (16, 40)])
    horn = P([(12, 20), (3, 8), (-4, 5), (5, 15), (8, 25)]) | P([(20, 16), (15, 5), (9, 0), (14, 11), (15, 18)])
    mouth = P([(16, 34), (32, 33), (47, 33 - d * 0.3), (45, 40 + d), (28, 42 + d * 0.6), (16, 40)])
    whole = neck | lower | upper | horn
    c.put(outline_mask(whole | mouth), K['ink']); c.put(mouth, KG['fire1']); g.add(mouth, LG['fire'], 0.5 * gape); c.put(neck, DARK); c.put(neck & (((c.x + c.y * 2) % 9) < 2), RED)
    c.put(horn, hexc('#cbb892')); c.put(horn & ~shift(horn, 1, 1), hexc('#f4e8c8')); c.put(lower, DARK); c.put(lower & ~shift(lower, 0, 1), RED); c.put(upper, RED); c.put(upper & ~shift(upper, 1, 1), HI); c.put(upper & (c.y > 30 + oy), DARK); c.put(upper & (((c.x * 3 + c.y * 5) % 13) < 1), DARK)
    for i in range(5):                                                # teeth
        tx = 26 + i * 5 + ox; ty = 35 - d * 0.07 * i + oy
        th_ = c.poly([(tx - 1.4, ty - 1), (tx + 1.4, ty - 1), (tx, ty + 3.6)]); c.put(th_, K['white'])
        tl = c.poly([(tx - 1.2, ty + 5.4 + d * 0.8), (tx + 1.2, ty + 5.4 + d * 0.8), (tx, ty + 2.2 + d * 0.8)]); c.put(tl, hexc('#e6dcc4'))
    ex, ey = 25 + ox, 23.5 + oy
    e = ((c.x - ex) / 3.6) ** 2 + ((c.y - ey - (c.x - ex) * 0.2) / 1.9) ** 2 <= 1; c.put(outline_mask(e), K['ink']); c.put(e, GOLD[0]); c.put(e & (np.abs(c.x - ex) < 0.8), K['ink']); g.add(dilate(e), LG['gold'], 0.8 + 0.5 * gape)
    c.put(c.disc(46 + ox, 26 - d * 0.4 + oy, 1.1), K['ink'])
    if 0 <= age < 11:                                                 # a sweep of fire
        k = 1.0 if age < 8 else 1 - (age - 7) / 4.0
        mx, my = 43 + ox, 37 + d * 0.3 + oy; reach = min(50.0, 12 + age * 13)
        dx, dy = c.x - mx, c.y - my; an = np.arctan2(dy, np.maximum(dx, 0.1)); q = np.hypot(dx, dy)
        wob = np.sin(q * 0.35 - f * 1.9) * 0.10
        for w, col, kk in ((0.62, KG['fire1'], 0.8), (0.50, KG['fire2'] if 'fire2' in KG else KG['fire1'], 1.0), (0.36, KG['fire3'], 1.0), (0.18, KG['fire5'], 1.0), (0.07, K['white'], 1.0)):
            m = (dx > 0) & (np.abs(an + wob) < w) & (q < reach + np.sin(an * 11 + f) * 3); c.put(m, col, kk * k); g.add(m, LG['fire'], 0.28 * k)
    for i, (sx, sy) in enumerate(foes):
        burst(c, g, f, DR_FIRE + 2 + i, sx, sy, FIRE, LG['fire'], 6291 + i, arm=13, count=10, reach=11, gravity=0.05)
    smoke(c, f, 18, 48, 30, count=5, life=7, seed=6295, spread=4)
    finish(c, g, t, 6297, KG['fire3'], KG['fire5'], LG['fire'])
    if age in (0, 2):
        shake(c, g, 1, 0)
    return c, g


ILLUSTRATIONS = {
    'rosa_de_los_vientos': rosa_de_los_vientos_frame, 'quinto_elemento': quinto_elemento_frame, 'embalse_arcano': embalse_arcano_frame, 'espiral_arcana': espiral_arcana_frame,
    'huevo_de_dragon': huevo_de_dragon_frame, 'cataclismo_perfecto': cataclismo_perfecto_frame, 'deja_vu': deja_vu_frame, 'supernova': supernova_frame,
    'gran_conjuncion': gran_conjuncion_frame, 'dragon': dragon_frame,
}


def render(card_id):
    fn = ILLUSTRATIONS[card_id]
    base, glow = [], []
    for f in range(FRAMES):
        b, gl = fn(f)
        base.append(b)
        glow.append(gl)
    return base, glow
