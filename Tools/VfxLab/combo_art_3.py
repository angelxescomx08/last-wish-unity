"""Animated pixel-art illustrations for the rogue's combo cards (Domain ComboContent; 88x64, 24 frames at 12 fps, seamless loop). See
combo_art.py for the shared bits and docs/art-style.md for the vocabulary (gold = luck, green = poison, cyan = her blade).
  cortar_la_baraja      Cortar la Baraja (robo por descarte): the two piles cross over the table and change places.
  racha                 Racha (cara: vuelve al doble): a coin lands heads and the dagger flies back again, twice as big.
  reventar_la_ampolla   Reventar la Ampolla (daño = Veneno): a dagger bursts a ripe flask and all its poison goes off at once.
  moneda_al_aire        Moneda al Aire: heads, a card comes out three times; tails, the crystals go out.
  mano_de_poker         Mano de Póker: five cards fan out, four of them light up and strike.
  baraja_de_cuchillos   Baraja de Cuchillos (dagas por cartas): cards turn over in the air, come out as daggers and stack up.
  ultimo_acto           Último Acto (sin robo, 60 a todos): the last card leaves an empty pile; blades rain on the stage.
  el_plan               El Plan (cadena): a red thread runs over a map from pin to pin to the vault.
  plaga_eterna          Plaga Eterna (el Veneno no baja): green rings turn for ever round three sigils under a green moon.
  la_infiltracion       La Infiltración (cadena): a cloaked shape crosses the wall between two beams of light.
  el_gran_golpe         El Gran Golpe (todo cuesta 0): the vault turns, opens, and its light pays for every card.
"""
import math

import numpy as np

from pixelkit import hexc, dilate, erode, shift
from rogue_art import AW, AH, FRAMES, K, L, ease_out, ease_in_out, outline_mask
from mage_art import sparks, ellipse_ring
from warrior_art import shake
from rogue_pool_art import dagger, mana_drop
from rogue_pool_art_2 import paint_card, swamp
from rogue_pool_art_3 import slash_line, card_table, card_rot
from rogue_pool_art_4 import gambling_den, wishing_plaza, hidden_card
from rogue_pool_art_5 import type_card, theatre, war_table, blade_hall, ballroom
from rogue_pool_art_6 import back_street, vault, swamp_night, gold_hall
from synergy_art import ripe_flask, bubbles, L2
from warrior_pool_art import foe_sigil, KW, LW
from mage_pool_art import KG, LG, lerp, smoke
from unique_art import blank, finish, flash_star, CRIM, GOLD, WARM, BLUE, LB
from combo_art import VIO, CYA, STONE, ring, burst, last_hit

POIS = (KG['pois4'], KG['pois3'], KG['pois1'])
LP = L2['poison']
PAPER = (hexc('#fbf6e6'), hexc('#e2d6bc'), hexc('#a99a86'))


def face_coin(c, g, x, y, phase, r, heads=True, glow=0.3):
    """A coin seen as it turns: heads is a star on gold, tails a skull on dull silver."""
    w = max(1.3, r * abs(math.cos(phase)))
    q = np.hypot((c.x - x) / w, (c.y - y) / r); face = q <= 1
    a, b, d = GOLD if heads else (STONE[3], STONE[2], STONE[1])
    c.put(outline_mask(face), K['ink']); c.put(face, d); c.put(face & (c.y < y + r * 0.3) & (c.x < x + w * 0.2), b); c.put(face & (q > 0.8), b); c.put(face & (q > 0.8) & (c.y < y - r * 0.25), a)
    c.put(face & (np.abs(q - 0.73) < 0.07), K['ink'], 0.55); g.add(face & (q > 0.75), LG['gold'] if heads else L['violet'], glow)
    dx, dy = (c.x - x) / (w / r), c.y - y
    if heads:
        th = np.arctan2(dy, dx) + math.pi / 2; rr = np.hypot(dx, dy)
        m = rr <= r * (0.30 + 0.28 * np.clip(np.cos(th * 5), 0, 1))
        c.put(face & m, K['white']); c.put(face & m & (dx > r * 0.1), GOLD[0]); g.add(face & m, LG['gold'], glow)
    else:
        m = (np.hypot(dx, dy + r * 0.12) <= r * 0.42) | ((np.abs(dx) <= r * 0.24) & (dy > 0) & (dy <= r * 0.52))
        e = (np.hypot(np.abs(dx) - r * 0.19, dy + r * 0.08) <= r * 0.13) | ((np.abs(dx) < r * 0.05) & (dy > r * 0.28) & (dy < r * 0.55))
        c.put(face & m, K['white']); c.put(face & m & e, K['ink'])
    return face


def suit_card(c, g, x, y, ang, suit, s=1.0, lit=0.0, w=1.0, pale=1.0):
    """A playing card, turned by ang: a white face with one big pip (0 spade, 1 heart, 2 club, 3 diamond)."""
    co, si = math.cos(ang), math.sin(ang)
    dx, dy = c.x - x, c.y - y
    lx, ly = (dx * co + dy * si) / s / max(0.12, w), (-dx * si + dy * co) / s
    m = (np.abs(lx) <= 5.5) & (np.abs(ly) <= 8) & ~((np.abs(lx) > 4.6) & (np.abs(ly) > 7.1))
    c.put(outline_mask(m), K['ink']); c.put(m, PAPER[1], pale); c.put(m & (lx < 3.5) & (ly < 6.2), PAPER[0], pale)
    red = suit in (1, 3); col = KW['crim3'] if red else hexc('#2a2348')
    ux, uy = lx, ly
    if suit == 3:
        p = np.abs(ux) / 2.7 + np.abs(uy) / 3.8 <= 1
    elif suit == 1:
        p = (np.hypot(np.abs(ux) - 1.35, uy + 0.9) <= 1.65) | ((uy > -0.6) & (np.abs(ux) <= 2.9 - (uy + 0.6) * 0.85))
    elif suit == 0:
        p = (np.hypot(np.abs(ux) - 1.35, uy - 0.8) <= 1.6) | ((uy < 0.6) & (np.abs(ux) <= (uy + 3.6) * 0.72)) | ((np.abs(ux) < 0.55) & (uy > 0) & (uy < 3.6))
    else:
        p = (np.hypot(ux, uy + 1.6) <= 1.55) | (np.hypot(np.abs(ux) - 1.6, uy - 0.7) <= 1.55) | ((np.abs(ux) < 0.55) & (uy > -1) & (uy < 3.6))
    c.put(m & p, col)
    c.put(m & (np.hypot(lx + 3.8, ly + 6.2) < 0.9), col); c.put(m & (np.hypot(lx - 3.8, ly - 6.2) < 0.9), col)
    if lit > 0:
        rim = dilate(m) & ~m; c.put(rim, GOLD[0], lit); g.add(rim, LG['gold'], 0.8 * lit)
    return m


# ---------------------------------------------------------------------------------------- Cortar la Baraja
CB_GO, CB_END = 5, 14


def pile(c, g, x, y, n, face=None, glow=0.0):
    for i in range(n):
        if face is None:
            paint_card(c, g, x, y - 1.6 * i, 1.0, glow=glow if i == n - 1 else 0.0, size=1.35)
        else:
            suit_card(c, g, x + (1 if i % 2 else -1), y - 1.6 * i, (-0.16, 0.12, -0.05, 0.2, 0.0, -0.1)[i % 6], (face + i) % 4, s=0.98)


def cortar_la_baraja_frame(f):
    t = f / FRAMES
    c, g = blank()
    card_table(c, g, t)
    if f < CB_GO:
        u = 0.0
    elif f < CB_END:
        u = ease_in_out((f - CB_GO + 1) / float(CB_END - CB_GO + 1))
    else:
        u = 1.0
    back = 0.0 if f < 20 else (f - 19) / 5.0                          # and the hand starts again
    for i in range(9):                                                # the arc they travel
        for s in (-1, 1):
            v = i / 8.0; px, py = lerp(20, 68, v), 38 - s * math.sin(v * math.pi) * 17
            on = CB_GO <= f < CB_END + 3
            m = c.disc(px, py, 0.9); c.put(m, GOLD[1] if s > 0 else VIO[1], 0.85 if on else 0.25); g.add(m, LG['gold'] if s > 0 else L['violet'], 0.7 if on else 0.0)
    ax, ay = lerp(20, 68, u), 41 - math.sin(u * math.pi) * 17
    bx, by = lerp(68, 20, u), 41 + math.sin(u * math.pi) * 11
    fade = 1.0 - back
    pile(c, g, ax, ay, 2 if f < 20 else 2, glow=0.7 * math.sin(u * math.pi))
    pile(c, g, bx, by, 6, face=1, glow=0.0)
    if 0 < u < 1:
        for x, y, d, cols, li in ((ax, ay, -1, VIO, L['violet']), (bx, by, 1, GOLD, LG['gold'])):
            for j in range(4):
                m = c.line(x + d * (9 + j * 3), y - 5 + j * 3, x + d * (15 + j * 3), y - 5 + j * 3); c.put(m, cols[1], 0.7 - 0.13 * j); g.add(m, li, 0.4)
    if f >= CB_END:                                                   # the big pile is now the one she draws from
        ring(c, g, 20, 36, 11 + (f - CB_END) * 1.6, GOLD[0], LG['gold'], max(0.0, 1 - (f - CB_END) / 7.0), 0.9, 0.9)
    for x in (20, 68):
        burst(c, g, f, CB_END, x, 37, GOLD if x == 20 else VIO, LG['gold'] if x == 20 else L['violet'], 6301 + x, arm=16 if x == 20 else 8, count=14 if x == 20 else 6, reach=14 if x == 20 else 6)
    if back > 0:                                                      # a sweep of the table turns it over again
        w = back * 96 - 4; m = np.abs(c.x + (c.y - 32) * 0.4 - w) < 4; c.put(m & (c.y > 12), GOLD[0], 0.45 * (1 - back * 0.5)); g.add(m & (c.y > 12), LG['gold'], 0.5)
    finish(c, g, t, 6305, GOLD[0], K['violet3'], LG['gold'])
    return c, g


# ---------------------------------------------------------------------------------------- Racha
RA_HITS = (3, 9, 15)


def racha_frame(f):
    t = f / FRAMES
    c, g = blank()
    gambling_den(c, g, t)
    sx, sy = 70.0, 36.0
    n = sum(1 for h in RA_HITS if f >= h)
    age = last_hit(f, RA_HITS)
    foe_sigil(c, g, sx + ((2, -2, 1)[age] if 0 <= age <= 2 else 0), sy, t, r=8.5, hit=age if 0 <= age <= 5 else -99)
    k = n if f < 21 else 0                                            # which throw is in the air
    if n < 3 or f >= 21:
        nxt = RA_HITS[k] if f < 21 else RA_HITS[0] + FRAMES
        prev = RA_HITS[k - 1] if k > 0 else -4
        u = (f - prev) / float(nxt - prev) if f < 21 else (f - 20) / 7.0 * 0.6
        s = (0.36, 0.52, 0.74)[k]
        if k > 0 and u < 0.5:                                         # comes back turning
            v = u / 0.5; px, py = lerp(sx - 8, 14, v), sy - math.sin(v * math.pi) * 20
            dagger(c, g, px, py, math.pi - v * 3 * math.pi, s, t, rune_gain=1.4)
        else:
            v = max(0.0, (u - 0.5) / 0.5) if k > 0 else max(0.0, (u - 0.4) / 0.6)
            px = lerp(12, sx - 26 * s - 6, v ** 1.6); dagger(c, g, px, sy, 0.0, s, t, rune_gain=1.2 + v)
            if v > 0.3:
                for j in range(3):
                    m = c.line(px - 16 - j * 4, sy - 4 + 4 * j, px - 5, sy - 4 + 4 * j); c.put(m, CYA[1], 0.6); g.add(m, L['cyan'], 0.4)
    for i, h in enumerate(RA_HITS):                                   # 6, 12, 24
        burst(c, g, f, h, sx, sy, (CYA, CYA, GOLD)[i], (L['cyan'], L['cyan'], LG['gold'])[i], 6311 + i, arm=9 + 7 * i, count=8 + 8 * i, reach=9 + 9 * i)
        if 0 <= f - h <= 2:
            slash_line(c, g, sx, sy, (0.3, -0.5, 0.9)[i], 12 + 6 * i, 2 + i, (K['cyan1'], K['cyan2'], K['cyan4'], K['white']), L['cyan'], 1 - (f - h) / 4.0)
    a = (f - 3) % 6 if f >= 3 else f + 3                              # heads, heads, heads
    y = 14 - math.sin(a / 6.0 * math.pi) * 5
    face_coin(c, g, 17, y, a / 6.0 * 2 * math.pi, 8.0, True, glow=1.0 if a in (0, 1) else 0.3)
    flash_star(c, g, a, 0, 17, 14, 12, GOLD, LG['gold'], 1.4)
    for i in range(3):
        on = i < n and f < 21
        m = c.disc(63 + i * 7, 12, 2.4); c.put(outline_mask(m), K['ink']); c.put(m, GOLD[1] if on else STONE[0]); c.put(c.pixel(62 + i * 7, 11), K['white'] if on else STONE[1]); g.add(m, LG['gold'], 0.9 if on else 0.0)
    finish(c, g, t, 6315, GOLD[0], CYA[1], LG['gold'])
    if f == RA_HITS[2]:
        shake(c, g, 1, 0)
    return c, g


# ---------------------------------------------------------------------------------------- Reventar la Ampolla
RP_HIT = 9


def reventar_la_ampolla_frame(f):
    t = f / FRAMES
    c, g = blank()
    swamp(c, g, t)
    x, y = 50.0, 35.0
    age = f - RP_HIT
    whole = 1.0 if age < 0 else 0.0 if f < 20 else (f - 19) / 5.0
    foe_sigil(c, g, x, y, t, r=15.0, hit=age if 0 <= age <= 5 else -99, a=0.65)
    if whole > 0:
        swell = 1 + 0.18 * max(0.0, (f - 4) / 5.0) if age < 0 else whole
        ripe_flask(c, g, x, y, 0.12 * math.sin(t * 4 * math.pi), s=2.9 * swell, t=t)
        bubbles(c, g, x, y + 2, t, 6, 6320, radius=19.0, big=1.0)
    if age <= 0:                                                      # the blade comes in
        u = min(1.0, max(0.0, (f - 4) / 5.0)); px = lerp(-14, x - 27, u ** 1.8) if f >= 4 else -14 + f * 0.5
        dagger(c, g, px, y + 2, 0.0, 0.62, t, rune_gain=1.4)
    elif age <= 6:
        dagger(c, g, x - 27 - age * 3.2, y + 2, 0.0, 0.62, t, rune_gain=1.4)
    if 0 <= age <= 9:                                                 # everything it had, at once
        k = 1 - age / 10.0
        th = np.arctan2(c.y - y, c.x - x); q = np.hypot(c.x - x, c.y - y)
        r = 7 + 23 * ease_out(min(1.0, age / 5.0))
        blob = q <= r * (0.78 + 0.22 * np.sin(th * 9 + 1.3)) ; hole = q <= r * max(0.0, (age - 2) / 7.0)
        m = blob & ~hole
        c.put(m, KG['pois1'], 0.9 * k); c.put(m & (q < r * 0.85 - 1), KG['pois2'], k); c.put(m & (q < r * 0.6), KG['pois3'], k); c.put(m & (q < r * 0.3), KG['pois4'], k); g.add(m, LP, 0.8 * k)
        for i in range(11):                                           # splinters of glass
            a = i * 2 * math.pi / 11 + 0.3; d = 8 + age * (3.6 + i % 3); gx, gy = x + math.cos(a) * d, y + math.sin(a) * d + age * age * 0.12
            s = c.poly([(gx - 1.6, gy), (gx + 0.4, gy - 2.2), (gx + 1.5, gy + 1.2)]); c.put(outline_mask(s), K['ink'], k); c.put(s, hexc('#cfe9e6'), k)
    burst(c, g, f, RP_HIT, x, y, POIS, LP, 6325, arm=26, count=30, reach=32, gravity=0.16)
    sparks(c, g, f, RP_HIT + 1, x, y, 6326, 20, (1.4, 3.6), 9, POIS, LP, gravity=0.24)
    finish(c, g, t, 6327, KG['pois3'], CYA[1], LP)
    if age in (0, 1):
        shake(c, g, 1 if age == 0 else -1, 0)
    return c, g


# ---------------------------------------------------------------------------------------- Moneda al Aire
def moneda_al_aire_frame(f):
    t = f / FRAMES
    c, g = blank()
    wishing_plaza(c, g, t)
    half = f // 12; a = f % 12                                        # heads first, then tails
    heads = half == 0
    u = min(1.0, a / 5.0)
    y = 45 - math.sin(u * math.pi * 0.5) * 24 if a <= 5 else 21.0
    spin = a * 1.9 if a < 5 else 0.0
    side = heads if a >= 5 else (a % 2 == 0)
    for j in range(1, 5):
        if a < 5:
            m = c.line(44 - 2, y + 9 + j * 3, 44 + 2, y + 9 + j * 3); c.put(m, GOLD[1], 0.8 - 0.17 * j); g.add(m, LG['gold'], 0.4)
    if a >= 5:
        th = np.arctan2(c.y - 21, c.x - 44); rays = (((th / math.pi * 8 + t * 4) % 2) < 0.8) & (np.hypot(c.x - 44, c.y - 21) < 30)
        c.put(rays, GOLD[1] if heads else VIO[2], 0.26 * (1 - (a - 5) / 8.0)); g.add(rays, LG['gold'] if heads else L['violet'], 0.35 * (1 - (a - 5) / 8.0))
    face_coin(c, g, 44, y, spin, 11.5, side, glow=0.9 if a in (5, 6) else 0.35)
    if a == 5 or a == 6:
        flash_star(c, g, a, 5, 44, 21, 22, GOLD if heads else VIO, LG['gold'] if heads else L['violet'], 1.8)
    if heads:                                                         # the next card, once and twice more
        for i in range(3):
            v = a - 6 - i
            k = ease_out(min(1.0, (v + 1) / 3.0)) if v >= 0 else 0.0
            if k > 0:
                px = lerp(44, (44, 21, 67)[i], k); type_card(c, g, px, 51, 'attack', wscale=1.0, alpha=1.0 if i == 0 else 0.85, glow=1.0, size=1.35)
                ring(c, g, px, 51, 8 + v * 2, GOLD[0], LG['gold'], max(0.0, 1 - v / 4.0), 0.7)
    for i in range(3):                                                # or the crystals go out, one by one
        out = (not heads) and a >= 6 + i * 1.6
        if not heads:
            px = 26 + i * 18
            if not out:
                mana_drop(c, g, px, 53, size=1.7, gain=1.3)
            else:
                b = a - 6 - i * 1.6
                m = (np.abs(c.x - px) / 3.6 + np.abs(c.y - 53) / 5.6) <= 1; c.put(m & ~erode(m), STONE[2], 0.8)
                for j in range(5):
                    q = c.disc(px + (j - 2) * (1 + b * 0.8), 53 + b * b * 0.35 + (j % 2) * 2, 0.8); c.put(q, BLUE[1], max(0.0, 1 - b / 5.0))
    finish(c, g, t, 6335, GOLD[0], K['violet3'], LG['gold'])
    if a == 5 and not heads:
        shake(c, g, 0, 1)
    return c, g


# ---------------------------------------------------------------------------------------- Mano de Póker
MP_SHOW, MP_HIT = 8, 14


def mano_de_poker_frame(f):
    t = f / FRAMES
    c, g = blank()
    gold_hall(c, g, t)
    opened = ease_out(min(1.0, max(0.0, (f - 1) / 5.0))) if f < 21 else 1 - ease_in_out((f - 20) / 4.0)
    age = f - MP_HIT
    lift = min(1.0, max(0.0, (f - MP_SHOW) / 3.0)) if f < 20 else max(0.0, 1 - (f - 19) / 3.0)
    lunge = 0.0 if age < -2 else (-2.0, -3.0, 9.0, 7.0, 4.0, 2.0, 0.0)[min(6, age + 2)]
    for i, suit in enumerate((0, 1, 3, 2, 1)):                        # four of a kind and one that is not
        four = i != 4
        ang = (i - 2) * 0.30 * opened
        px = 42 + math.sin(ang) * 40; py = 74 - math.cos(ang) * 37
        up = 4.0 * lift if four else -2.0 * lift
        px += math.sin(ang) * up; py -= math.cos(ang) * up + (lunge if four else 0.0)
        suit_card(c, g, px, py, ang, suit, s=1.12, lit=lift if four else 0.0, pale=1.0)
        if four and lift > 0:
            flash_star(c, g, f, MP_SHOW + i, px, py - 9, 8, GOLD, LG['gold'], 1.4)
    sx, sy = 44.0, 11.0
    foe_sigil(c, g, sx + ((2, -2, 1)[age - 1] if 1 <= age <= 3 else 0), sy, t, r=8.0, hit=age - 1 if 1 <= age <= 9 else -99)
    if 0 <= age <= 3:                                                 # the whole hand at once
        for i in range(4):
            x0 = 22 + i * 13; m = c.line(x0, 34, sx + (i - 1.5) * 2, sy + 3); w = dilate(m); c.put(w, GOLD[1], 1 - age / 4.0); c.put(m, K['white'], 1 - age / 4.0); g.add(w, LG['gold'], 1 - age / 4.0)
    burst(c, g, f, MP_HIT + 1, sx, sy, GOLD, LG['gold'], 6341, arm=24, count=26, reach=26, gravity=0.14)
    finish(c, g, t, 6345, GOLD[0], KW['crim4'], LG['gold'])
    if age == 1:
        shake(c, g, 0, 1)
    return c, g


# ---------------------------------------------------------------------------------------- Baraja de Cuchillos
def baraja_de_cuchillos_frame(f):
    t = f / FRAMES
    c, g = blank()
    blade_hall(c, g, t)
    n = 4
    for i in range(n):                                                # a stack that keeps its height through the loop
        hidden_card(c, g, 70 - i * 1.2, 50 - i * 2.2, 1.0, combo=True, glow=0.4)
    for i in range(n):
        a = (f - i * 6) % FRAMES; u = a / 17.0
        if u > 1:
            continue
        px = lerp(8, 67, u); py = lerp(46, 40, u) - math.sin(u * math.pi) * 28
        turn = min(1.0, max(0.0, (u - 0.32) / 0.3))                   # it turns over in the air
        w = abs(math.cos(turn * math.pi))
        if turn < 0.5:
            type_card(c, g, px, py, ('attack', 'skill', 'attack', 'power')[i], wscale=max(0.1, w), glow=0.3, size=1.5)
        elif turn < 1:
            hidden_card(c, g, px, py, max(0.1, w), combo=True, glow=0.9)
        else:
            v = (u - 0.62) / 0.38
            dagger(c, g, px - 10, py - 8 * (1 - v), 0.55 + 0.5 * v, 0.52, t, rune_gain=1.6)
            for j in range(3):
                m = c.line(px - 17 - j * 3, py - 15 + j * 4, px - 11 - j * 2, py - 11 + j * 4); c.put(m, CYA[1], 0.6 - 0.15 * j); g.add(m, L['cyan'], 0.4)
        if 0.44 < u < 0.52:
            flash_star(c, g, 0, 0, px, py, 13, CYA, L['cyan'], 1.5)
    for i in range(n):
        b = (17 + i * 6) % FRAMES
        burst(c, g, f, b, 68, 42, CYA, L['cyan'], 6351 + i, arm=12, count=8, reach=11)
    for i in range(3):                                                # an empty hand
        card = c.rect(3 + i * 7, 52 + abs(i - 1) * 1, 8 + i * 7, 61); c.put(card & ~erode(card), STONE[2], 0.55)
    finish(c, g, t, 6355, CYA[1], K['violet3'], L['cyan'])
    return c, g


# ---------------------------------------------------------------------------------------- Último Acto
UA_LAST, UA_HIT = 5, 11


def ultimo_acto_frame(f):
    t = f / FRAMES
    c, g = blank()
    theatre(c, g, t)
    age = f - UA_HIT
    spot = c.poly([(38, 0), (50, 0), (70, 58), (18, 58)]); k = 0.10 + (0.35 * max(0.0, 1 - abs(age) / 6.0) if age >= -4 else 0.0)
    c.put(spot & (((c.x + c.y) % 2) < 1), GOLD[0], k); g.add(spot, LG['gold'], 0.4 * k)
    foes = ((24.0, 44.0), (44.0, 40.0), (64.0, 44.0))
    base = c.rect(38, 55, 50, 57); c.put(outline_mask(base), K['ink']); c.put(base, GOLD[2]); c.put(c.rect(38, 55, 50, 55), GOLD[0])       # the pile's stand, empty
    if f < UA_LAST or f >= 21:
        paint_card(c, g, 44, 51, 1.0, glow=0.5, size=0.85)
    elif age < 0:                                                     # the last card goes up
        u = (f - UA_LAST + 1) / 6.0; y = lerp(50, 8, ease_out(u)); paint_card(c, g, 44, y, abs(math.cos(u * 3 * math.pi)) * 0.9 + 0.1, glow=1.0, size=1.2)
        m = c.line(44, y + 9, 44, 54); c.put(m, GOLD[0], 0.6); g.add(dilate(m), LG['gold'], 0.5)
    for i, (sx, sy) in enumerate(foes):
        h = age - i % 2
        foe_sigil(c, g, sx + ((2, -2, 1)[h] if 0 <= h <= 2 else 0), sy, t, r=7.0, hit=h if 0 <= h <= 8 else -99)
    if -1 <= age <= 8:                                                # a curtain of blades
        for i in range(9):
            x0 = 14 + i * 7.5; b = age - (i * 5 % 3) + 1; yy = -20 + b * 24
            land = 30 + (i * 7 % 5) * 2
            if b < 0:
                continue
            if yy < land - 6:
                dagger(c, g, x0, yy, math.pi / 2, 0.42, t, rune_gain=1.6)
                m = c.line(x0, 0, x0, yy - 4); c.put(m, CYA[1], 0.55); g.add(m, L['cyan'], 0.5)
            else:
                dagger(c, g, x0, land, math.pi / 2, 0.42, t, rune_gain=1.4 if b < 6 else 0.8, cut=30)
    for i, (sx, sy) in enumerate(foes):
        burst(c, g, f, UA_HIT + i % 2, sx, sy, (CYA, GOLD, CYA)[i], (L['cyan'], LG['gold'], L['cyan'])[i], 6361 + i, arm=18, count=16, reach=17, gravity=0.14)
    finish(c, g, t, 6365, GOLD[0], CYA[1], LG['gold'])
    if age in (0, 1):
        shake(c, g, 0, 1 if age == 0 else -1)
    return c, g


# ---------------------------------------------------------------------------------------- El Plan
PL_PINS = ((18.0, 46.0), (33.0, 26.0), (52.0, 41.0), (69.0, 21.0))


def el_plan_frame(f):
    t = f / FRAMES
    c, g = blank()
    war_table(c, g, t)
    sheet = c.poly([(6, 11), (80, 7), (84, 54), (9, 58)])
    c.put(outline_mask(sheet), K['ink']); c.put(sheet, hexc('#b99c72')); c.put(sheet & ~shift(sheet, 1, 1), hexc('#e6cf9e')); c.put(sheet & (((c.x * 3 + c.y * 7) % 31) < 1), hexc('#94774f'))
    ink_ = hexc('#5d452f')
    for poly_ in ([(14, 19), (27, 18), (28, 31), (15, 32)], [(38, 14), (56, 13), (57, 27), (39, 28)], [(23, 39), (41, 38), (42, 51), (24, 52)], [(60, 32), (78, 31), (79, 48), (61, 49)]):
        m = c.poly(poly_); c.put(m & ~erode(m), ink_)                 # the rooms
    door = c.disc(69, 21, 6.5); c.put(door & ~c.disc(69, 21, 5.2), ink_)
    n = f / 4.0
    path = list(zip(PL_PINS, PL_PINS[1:]))
    done = min(3.0, max(0.0, (f - 3) / 4.0)) if f < 21 else 0.0
    for i, ((ax, ay), (bx, by)) in enumerate(path):                   # the red thread
        u = min(1.0, max(0.0, done - i))
        if u > 0:
            m = c.line(ax, ay, lerp(ax, bx, u), lerp(ay, by, u)); c.put(shift(m, 1, 1) & ~m, hexc('#6b4a34'), 0.8); c.put(m, KW['crim3']); c.put(shift(m, 0, -1), KW['crim4'], 0.7); g.add(m, LW['crimson'], 0.7)
            if u < 1:
                h = c.disc(lerp(ax, bx, u), lerp(ay, by, u), 1.6); c.put(h, K['white']); g.add(dilate(h), LW['crimson'], 1.2)
    for i, (px, py) in enumerate(PL_PINS):
        on = done >= i or i == 0
        b = 3 + 4 * i
        drop = 0.0 if f >= b or f >= 21 else 1.0
        if f >= 21 and i > 0:
            on = False
        col = (GOLD[0], GOLD[1]) if i == 3 else (KW['crim5'], KW['crim3'])
        if on and (f >= b or i == 0):
            c.put(c.disc(px + 1, py + 1, 2.6), hexc('#6b4a34'), 0.7); m = c.disc(px, py - 1.5, 2.8); c.put(outline_mask(m), K['ink']); c.put(m, col[1]); c.put(c.disc(px - 0.8, py - 2.3, 1.1), col[0]); g.add(m, LG['gold'] if i == 3 else LW['crimson'], 0.5)
        else:
            x1 = c.line(px - 2, py - 2, px + 2, py + 2) | c.line(px + 2, py - 2, px - 2, py + 2); c.put(x1, ink_)
        burst(c, g, f, b, px, py, GOLD if i == 3 else CRIM, LG['gold'] if i == 3 else LW['crimson'], 6371 + i, arm=20 if i == 3 else 8, count=20 if i == 3 else 5, reach=18 if i == 3 else 7)
    if f >= 15 and f < 21:                                            # the vault, circled in gold
        ring(c, g, 69, 21, 9.5, GOLD[0], LG['gold'], 1.0, 1.0)
    dagger(c, g, 13, 13, 0.75 + math.pi * 0, 0.34, t, rune_gain=1.0)
    finish(c, g, t, 6375, GOLD[0], KW['crim4'], LG['gold'])
    return c, g


# ---------------------------------------------------------------------------------------- Plaga Eterna
def plaga_eterna_frame(f):
    t = f / FRAMES
    c, g = blank()
    swamp_night(c, g, t)
    x, y = 44.0, 30.0
    moon = c.disc(x, 17, 13); c.put(dilate(dilate(moon)) & ~moon, KG['pois0'], 0.9); c.put(moon, KG['pois1']); c.put(c.disc(x - 1.5, 15.5, 10.5), KG['pois2']); c.put(c.disc(x - 3, 13.5, 6), KG['pois3'], 0.8)
    for cx, cy, r in ((49, 20, 2.4), (41, 23, 1.6), (46, 11, 1.4)):
        c.put(c.disc(cx, cy, r), KG['pois1'])
    g.add(moon, LP, 0.35 + 0.1 * math.sin(t * 2 * math.pi))
    for i, (sx, sy) in enumerate(((17.0, 40.0), (44.0, 45.0), (71.0, 40.0))):
        beat = max(0.0, math.sin(t * 6 * math.pi - i * 0.9))
        foe_sigil(c, g, sx, sy, t, r=7.0)
        tint = c.disc(sx, sy, 9); c.put(tint & ~c.disc(sx, sy, 7.6), KG['pois2'], 0.7); g.add(tint, LP, 0.18 + 0.25 * beat)
        th = np.arctan2((c.y - sy) * 1.15, c.x - sx); q = np.hypot(c.x - sx, (c.y - sy) * 1.15)     # an endless ring of it
        band = np.abs(q - 11.5) <= 1.6
        run = ((th / (2 * math.pi) * 3 - t * (1 if i % 2 else -1)) % 1.0)
        c.put(outline_mask(band) & ~band, K['ink'], 0.6); c.put(band, KG['pois1']); c.put(band & (run < 0.6), KG['pois2']); c.put(band & (run < 0.35), KG['pois3']); c.put(band & (run < 0.12), KG['pois4']); g.add(band & (run < 0.35), LP, 0.9)
        bubbles(c, g, sx, sy, t, 5, 6380 + i, radius=11.5, big=0.8)
        for j in range(3):                                            # it drips, and it is never less
            u = (t * 3 + j / 3.0 + i * 0.21) % 1.0; m = c.disc(sx - 4 + j * 4, sy + 10 + u * 12, 1.2 * (1 - u * 0.6)); c.put(m, KG['pois3'], 1 - u); g.add(m, LP, 0.5 * (1 - u))
    for i in range(12):                                               # spores
        a = i * 1.7; px = (i * 23.7 + math.sin(t * 2 * math.pi + a) * 4) % 88; py = 60 - ((t * (1 + i % 2) + i * 0.37) % 1.0) * 56
        m = c.pixel(px, py); c.put(m, KG['pois4'], 0.7); g.add(m, LP, 0.8)
    finish(c, g, t, 6387, KG['pois3'], KG['pois4'], LP)
    return c, g


# ---------------------------------------------------------------------------------------- La Infiltración
def la_infiltracion_frame(f):
    t = f / FRAMES
    c, g = blank()
    back_street(c, g, t)
    wall = c.rect(0, 40, 87, 63); c.put(wall, hexc('#1a1630')); c.put(c.rect(0, 40, 87, 41), hexc('#4b4478')); c.put(wall & (((c.y - 42) % 6) < 1), hexc('#0e0b1c')); c.put(wall & (((c.x + (np.floor((c.y - 42) / 6) % 2) * 6) % 12) < 1), hexc('#0e0b1c'))
    for i in range(7):
        m = c.rect(2 + i * 13, 35, 8 + i * 13, 40); c.put(outline_mask(m), K['ink']); c.put(m, hexc('#262046')); c.put(m & (c.y < 36), hexc('#4b4478'))
    sw = math.sin(t * 2 * math.pi)                                    # two lanterns sweep the wall
    for s, ox in ((1, 10.0), (-1, 78.0)):
        tx = 44 + s * (-20 + 25 * sw * s)
        beam_ = c.poly([(ox - 1, 0), (ox + 1, 0), (tx + 9, 44), (tx - 9, 44)]); c.put(beam_ & (((c.x + c.y) % 2) < 1), GOLD[0], 0.30); g.add(beam_, LG['gold'], 0.16)
        spot = (((c.x - tx) / 9.5) ** 2 + ((c.y - 44) / 3.0) ** 2) <= 1; c.put(spot, GOLD[0], 0.35); g.add(spot, LG['gold'], 0.35)
    x = -12 + t * 112                                                 # she goes through in between
    hop = abs(math.sin(t * 4 * math.pi)) * 6; y = 27 - hop
    for j in range(1, 5):                                             # her shadow stays behind
        m = c.poly([(x - 7 - j * 7, y + 11), (x - 1 - j * 7, y - 4), (x + 4 - j * 7, y + 10)]); c.put(m & (((c.x + c.y) % 2) < 1), K['violet1'], 0.75 - 0.16 * j); g.add(m, L['violet'], 0.15)
    cape = c.poly([(x - 12, y + 9 + 2 * math.sin(f * 1.3)), (x - 7, y - 1), (x - 1, y - 5), (x + 4, y - 1), (x + 5, y + 7), (x + 1, y + 13), (x - 5, y + 12), (x - 9, y + 13)])
    hood = c.disc(x + 1, y - 6, 4.8) | c.poly([(x - 4, y - 7), (x - 1, y - 13), (x + 4, y - 9)])
    legs = c.line(x - 2, y + 12, x - 5 + 4 * math.sin(f * 1.05), y + 18) | c.line(x + 1, y + 12, x + 5 - 4 * math.sin(f * 1.05), y + 18)
    c.put(dilate(legs), K['ink']); c.put(outline_mask(cape | hood), K['ink']); c.put(cape, hexc('#3a2a66')); c.put(cape & ~shift(cape, 1, 1), K['violet2']); c.put(hood, hexc('#4a3680')); c.put(hood & ~shift(hood, 1, 1), K['violet3'])
    void = c.disc(x + 2.6, y - 5.4, 2.9); c.put(void, K['ink']); eye = c.rect(int(x + 2), int(y - 6), int(x + 4), int(y - 6)); c.put(eye, CYA[0]); g.add(dilate(eye), L['cyan'], 1.0)
    dagger(c, g, x + 5, y + 5, 0.35, 0.30, t, rune_gain=1.8)
    for b, px in ((5, 11.0), (11, 39.0), (17, 67.0)):                 # and nobody hears it
        a = f - b
        if 0 <= a <= 4:
            ring(c, g, px, 40, 3 + a * 2.4, K['violet3'], L['violet'], 1 - a / 5.0, 0.6, 0.3)
    finish(c, g, t, 6395, K['violet3'], CYA[1], L['violet'])
    return c, g


# ---------------------------------------------------------------------------------------- El Gran Golpe
GG_OPEN = 9


def el_gran_golpe_frame(f):
    t = f / FRAMES
    c, g = blank()
    vault(c, g, t)
    x, y = 44.0, 31.0
    o = 0.0 if f < GG_OPEN else ease_out(min(1.0, (f - GG_OPEN + 1) / 5.0)) if f < 20 else 1 - ease_in_out((f - 19) / 5.0)
    frame_ = c.disc(x, y, 27); c.put(outline_mask(frame_), K['ink']); c.put(frame_, STONE[1]); c.put(frame_ & ~c.disc(x, y, 25), STONE[2]); c.put(frame_ & ~c.disc(x + 1, y + 1, 26.4), STONE[3])
    inside = c.disc(x, y, 21.5); c.put(inside, K['ink'])
    if o > 0:                                                         # everything they had
        c.put(inside, hexc('#5a3a12'), o); th = np.arctan2(c.y - y, c.x - x); rays = inside & (((th / math.pi * 9 + t * 2) % 2) < 1); c.put(rays, GOLD[2], 0.7 * o); g.add(inside, LG['gold'], 0.30 * o)
        for i in range(26):
            px = 26 + (i * 13.7) % 36; py = 50 - (i % 5) * 2.6 - (6 - abs(px - 44) * 0.33)
            m = (((c.x - px) / 2.9) ** 2 + ((c.y - py) / 1.7) ** 2 <= 1) & inside; c.put(outline_mask(m) & inside, hexc('#5a3a12')); c.put(m, GOLD[1]); c.put(m & (c.y < py - 0.3), GOLD[0])
        for i, (px, py, cl) in enumerate(((35, 33, KW['crim3']), (52, 31, K['violet3']), (44, 27, CYA[1]))):
            m = (np.abs(c.x - px) / 3.2 + np.abs(c.y - py) / 3.6) <= 1; c.put(outline_mask(m), K['ink']); c.put(m, cl); c.put(m & (c.x < px) & (c.y < py), K['white'], 0.7); g.add(m, LG['gold'], 0.3)
            flash_star(c, g, f, 13 + i * 2, px, py, 8, (K['white'], cl), LG['gold'], 1.2)
    if o < 1:                                                         # the door swings on its left hinge
        w = 21.5 * (1 - o); dx = x - 21.5 * o
        door = (((c.x - dx) / max(1.6, w)) ** 2 + ((c.y - y) / 21.5) ** 2) <= 1
        q = np.hypot((c.x - dx) / max(1.6, w), (c.y - y) / 21.5)
        c.put(outline_mask(door), K['ink']); c.put(door, STONE[2]); c.put(door & (c.y < y - 2) & (c.x < dx + w * 0.2), STONE[3]); c.put(door & (np.abs(q - 0.82) < 0.05), STONE[0]); c.put(door & (q > 0.93), STONE[3])
        if o < 0.6:
            turn = -ease_in_out(min(1.0, max(0.0, (f - 1) / 7.0))) * 2 * math.pi if f < GG_OPEN else 0.0
            for i in range(3):
                a = turn + i * math.pi / 3
                m = c.line(dx - math.cos(a) * 11 * w / 21.5, y - math.sin(a) * 11, dx + math.cos(a) * 11 * w / 21.5, y + math.sin(a) * 11); c.put(dilate(m), K['ink']); c.put(m, GOLD[1])
            hub = (((c.x - dx) / (4.2 * w / 21.5 + 0.4)) ** 2 + ((c.y - y) / 4.2) ** 2) <= 1; c.put(outline_mask(hub), K['ink']); c.put(hub, GOLD[1]); c.put(hub & (c.y < y - 1), GOLD[0]); g.add(hub, LG['gold'], 0.4)
    burst(c, g, f, GG_OPEN, x + 6, y, GOLD, LG['gold'], 6401, arm=28, count=26, reach=34)
    for i in range(4):                                                # every card, paid for
        a = f - (12 + i * 2); u = a / 6.0
        if 0 <= u <= 1:
            d = (-1, 1, -1, 1)[i]; px, py = x + d * (6 + 34 * ease_out(u)), lerp(34, (13, 13, 50, 50)[i], u)
            type_card(c, g, px, py, ('attack', 'power', 'skill', 'attack')[i], glow=1.0, size=1.25)
            m = c.disc(px - 5, py - 7, 3.0); c.put(outline_mask(m), K['ink']); c.put(m, BLUE[2]); z = ellipse_ring(c, px - 5, py - 7, 1.3, 1.9, 0.5); c.put(z, K['white']); g.add(m, LB, 0.8)
    finish(c, g, t, 6405, GOLD[0], CYA[1], LG['gold'])
    if f == GG_OPEN:
        shake(c, g, 0, 1)
    return c, g


ILLUSTRATIONS = {
    'cortar_la_baraja': cortar_la_baraja_frame, 'racha': racha_frame, 'reventar_la_ampolla': reventar_la_ampolla_frame, 'moneda_al_aire': moneda_al_aire_frame,
    'mano_de_poker': mano_de_poker_frame, 'baraja_de_cuchillos': baraja_de_cuchillos_frame, 'ultimo_acto': ultimo_acto_frame, 'el_plan': el_plan_frame,
    'plaga_eterna': plaga_eterna_frame, 'la_infiltracion': la_infiltracion_frame, 'el_gran_golpe': el_gran_golpe_frame,
}


def render(card_id):
    fn = ILLUSTRATIONS[card_id]
    base, glow = [], []
    for f in range(FRAMES):
        b, gl = fn(f)
        base.append(b)
        glow.append(gl)
    return base, glow
