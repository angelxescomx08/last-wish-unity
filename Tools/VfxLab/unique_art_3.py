"""Animated pixel-art illustrations for the rogue's one-of-a-kind cards (Domain UniqueContent; 88x64, 24 frames at 12 fps,
seamless loop). See unique_art.py for the shared bits and docs/art-style.md for the vocabulary.
  mano_izquierda       Mano Izquierda (+3 por cada carta a su izquierda): the cards on the left of a fan light up one after the
                       other, each pours its light into her dagger, and the dagger leaves with all of it.
  carta_trampa         Carta Trampa (al descartarla, 12 a un enemigo al azar): a card drops on the ground, its face opens into
                       steel jaws and they snap shut on a sigil.
  cambiazo             Cambiazo (cambia tu escudo por el de ese enemigo): her splintered buckler and the enemy's great shield
                       trade places in an arc, like cups in a street game.
  farol                Farol (revela tu próxima carta: si es Ataque se juega gratis): under the lamp of the den a face-down card
                       turns over; it is a sword, and the sword leaps out of it.
  manos_largas         Manos Largas (roba hasta 4 de Fuerza): a glove on a cord creeps up to a sigil, closes on the chevrons over
                       it and brings them home.
  hacerse_la_muerta    Hacerse la Muerta (nadie te ataca): among the tombs a dagger lies crossed over a cloak, breath held; the
                       eye of a sigil sweeps over it and goes away.
  desvalijar           Desvalijar (si lo mata, mejor recompensa): a dagger bursts a sigil over a chest and the chest, thrown open,
                       gives up a golden card.
  numero_trece         Número Trece (cada 13 cartas, 40 a todos): thirteen marks light round a dial and the thirteenth lets a
                       black star fall on every sigil.
  huella_fantasma      Huella Fantasma (tu última carta se repite sola): a card strikes; its footprint of cyan light stays
                       behind, stands up and strikes the same blow.
  identidad_falsa      Identidad Falsa (tu mano pasa a ser de otra clase): a mask turns in the spotlight and, face after face,
                       the cards under it change colour.
"""
import math

import numpy as np

from pixelkit import hexc, dilate, erode, shift
from rogue_art import AW, AH, FRAMES, K, L, ease_out, ease_in_out, star4, outline_mask
from mage_art import sparks, ellipse_ring
from warrior_art import shake
from rogue_pool_art import KR, dagger, clipped, speed_lines, coin, tip_of, round_shield
from rogue_pool_art_2 import paint_card
from rogue_pool_art_3 import card_rot, slash_line, ward_rings, trap_corridor, lantern_alley
from rogue_pool_art_4 import gambling_den, warm_wall
from rogue_pool_art_5 import type_card, chest, cellar, theatre, RB_CHEST
from rogue_pool_art_6 import vault, clock_tower, back_street
from warrior_pool_art import foe_sigil, KW, LW
from warrior_pool_art_2 import graveyard
from mage_pool_art import KG, LG, lerp
from neutral_art import tower_shield
from unique_art import blank, finish, flash_star, CRIM, BLUE, LB, CRIM_PAL

CYA = (K['cyan4'], K['cyan3'], K['cyan1'])
VIO = (K['violet4'], K['violet3'], K['violet1'])
CYAN_PAL = (K['cyan0'], K['cyan2'], K['cyan3'], K['white'])


# ---------------------------------------------------------------------------------------- Mano Izquierda
MI_GO, MI_HIT = 15, 17
MI_FOE = (72.0, 17.0)


def mano_izquierda_frame(f):
    t = f / FRAMES
    c, g = blank()
    warm_wall(c, g, t, (8, 12), 1.0)
    sx, sy = MI_FOE
    hit = f - MI_HIT
    foe_sigil(c, g, sx, sy, t, r=8.0, hit=hit if 0 <= hit <= 7 else -99)
    lit = sum(1 for i in range(4) if f >= 2 + i * 3) if f < MI_GO else 0
    bob = math.sin(t * 2 * math.pi) * 0.7
    # five in the hand: four cards on the left and, last on the right, the dagger
    spots = []
    for i in range(4):
        a = (i - 2.6) * 0.235
        x, y = 40 + math.sin(a) * 46, 88 - math.cos(a) * 43 + bob
        on = 2 + i * 3 <= f < MI_GO + 2
        up = 2.5 if on else 0.0
        x += math.sin(a) * up; y -= math.cos(a) * up
        card_rot(c, g, x, y, a, size=1.85, lit=1.0 if on else 0.0)
        spots.append((x + math.sin(a) * 9, y - math.cos(a) * 9))
    home = (57.0, 46.0 + bob)
    ang0 = -1.05
    if f < MI_GO - 1:
        gx, gy, ang = home[0], home[1], ang0
    elif f == MI_GO - 1:
        gx, gy, ang = home[0] - 4, home[1] + 4, ang0
    elif f <= MI_HIT + 1:
        u = min(1.0, (f - MI_GO + 1) / 3.0)
        aim = math.atan2(sy - home[1], sx - home[0])
        gx, gy, ang = lerp(home[0], sx - math.cos(aim) * 14, u), lerp(home[1], sy - math.sin(aim) * 14, u), aim
    else:
        u = ease_in_out(min(1.0, (f - MI_HIT - 1) / 5.0))
        aim = math.atan2(sy - home[1], sx - home[0])
        gx, gy, ang = lerp(sx - math.cos(aim) * 14, home[0], u), lerp(sy - math.sin(aim) * 14, home[1], u), lerp(aim, ang0, u)
    if MI_GO <= f <= MI_HIT:
        speed_lines(c, g, gx, gy, math.cos(ang), math.sin(ang), 1, 5201 + f, count=6, spread=6, length=(5, 11), back=6)
    dagger(c, g, gx, gy, ang, 0.62, t)
    if lit:                                                           # it grows with each card
        lab_tip = tip_of(gx, gy, ang, 0.62)
        for i in range(lit):
            r = 3.0 + i * 1.9
            ring = ellipse_ring(c, lerp(gx, lab_tip[0], 0.5), lerp(gy, lab_tip[1], 0.5), r + 4, r + 4, 0.55) & (((c.x + c.y + f) % 4) < 2)
            c.put(ring, K['cyan2'], 0.8); g.add(ring, L['cyan'], 0.45)
        g.add(c.line(gx, gy, *lab_tip), L['cyan'], 0.4 * lit)
    for i in range(4):                                                # the light of each card goes over
        a = f - (2 + i * 3)
        if 0 <= a <= 3:
            u = ease_in_out((a + 1) / 4.0)
            x0, y0 = spots[i]; x1, y1 = home[0] + 5, home[1] - 9
            for j in range(4):
                v = max(0.0, u - 0.07 * j)
                m = c.disc(lerp(x0, x1, v), lerp(y0, y1, v) - math.sin(v * math.pi) * 14, 1.9 - 0.4 * j)
                c.put(m, K['white'] if j == 0 else K['cyan3'], 1 - 0.2 * j); g.add(m, L['cyan'], 0.9 - 0.2 * j)
        flash_star(c, g, f, 5 + i * 3, home[0] + 5, home[1] - 9, 5 + i, CYA, L['cyan'])
    if 0 <= hit <= 3:
        slash_line(c, g, sx, sy, -0.7, 15 - hit * 2, 3.2 - hit * 0.7, CYAN_PAL, L['cyan'], 1 - hit / 4.0)
    flash_star(c, g, f, MI_HIT, sx, sy, 16, CYA, L['cyan'], 1.7)
    sparks(c, g, f, MI_HIT, sx, sy, 5203, 16, (1.0, 2.8), 6, CYA, L['cyan'], gravity=0.12)
    finish(c, g, t, 5205, K['cyan3'], KG['gold2'], L['cyan'])
    if hit == 0:
        shake(c, g, 1, -1)
    return c, g


# ---------------------------------------------------------------------------------------- Carta Trampa
CT_DROP, CT_OPEN, CT_SNAP = 5, 8, 13
CT_AT = (44.0, 51.0)


def steel_jaws(c, g, x, base, gape, a=1.0, glow=0.0):
    """A bear trap seen from the front: two toothed arcs on hinges; gape 1 open flat .. 0 shut."""
    iron, lite, dark = KR['iron2'], KR['iron3'], KR['iron1']
    for side in (-1, 1):
        th = lerp(0.10, 1.25, gape)                                   # angle from the vertical
        n = 9
        arc, teeth = np.zeros((AH, AW), bool), np.zeros((AH, AW), bool)
        for i in range(n * 3):
            u = i / (n * 3 - 1.0)
            r = 23.0
            bow = math.sin(u * math.pi * 0.86) * 8.5                   # the jaw bulges outwards
            lx, ly = bow, r * u
            px = x + side * (math.sin(th) * ly + math.cos(th) * lx); py = base - (math.cos(th) * ly - math.sin(th) * lx * 0.75)
            arc |= c.disc(px, py, 1.25)
            if i % 3 == 1:
                tx, ty = px - side * math.cos(th) * 4.2, py - math.sin(th) * 4.2 * 0.6
                nx, ny = math.sin(th) * 1.3, math.cos(th) * 1.3
                teeth |= c.poly([(px - side * nx, py + ny), (px + side * nx, py - ny), (tx, ty)])
        whole = arc | teeth
        c.put(dilate(whole) & ~whole, K['ink'], a)
        c.put(teeth, lite, a); c.put(arc, iron, a); c.put(arc & ~shift(arc, 1, 1), lite, a); c.put(arc & ~shift(arc, -1, -1), dark, a)
        if glow > 0:
            g.add(teeth, L['white'], 0.6 * glow)
    hub = c.rect(int(x) - 4, int(base) - 1, int(x) + 4, int(base) + 1); c.put(outline_mask(hub), K['ink'], a); c.put(hub, dark, a); c.put(hub & (c.y < base), KR['gold1'], a)


def carta_trampa_frame(f):
    t = f / FRAMES
    c, g = blank()
    trap_corridor(c, g, t)
    x, base = CT_AT
    # the sigil: drifting along the corridor, unaware; caught
    snap = f - CT_SNAP
    if f < CT_SNAP:
        u = f / (CT_SNAP - 1.0)
        sx, sy = lerp(82, x, ease_in_out(min(1.0, max(0.0, (f - 4) / 8.0)))), 27.0 + math.sin(u * 6) * 1.0
    else:
        sx, sy = lerp(x, 82, ease_in_out(max(0.0, (f - 18) / 5.5)) if f >= 18 else 0.0), 30.0 if f < 18 else lerp(30, 27, min(1.0, (f - 18) / 5.0))
    gape = 0.0 if f < CT_OPEN else (0.45, 0.85, 1.05, 1.0, 1.0)[f - CT_OPEN] if f < CT_SNAP else (0.35, 0.0, 0.08, 0.0, 0.0, 0.0, 0.0)[snap] if snap <= 6 else 0.0
    if CT_OPEN <= f < 21:
        steel_jaws(c, g, x, base, gape, a=1.0 if f < 19 else (21 - f) / 3.0, glow=0.5 if f < CT_SNAP else 1.0 if snap <= 1 else 0.2)
    foe_sigil(c, g, sx, sy, t, r=8.0, hit=snap if 0 <= snap <= 8 else -99)
    if CT_SNAP <= f < 19:                                             # the front teeth over it
        front = c.y > 34
        clipped(c, g, front, lambda c2, g2: steel_jaws(c2, g2, x, base, gape, glow=0.4))
    # the card: thrown away, it lands on its back and opens
    if f <= CT_DROP or f >= 20:                                       # the next one is already falling while this one fades
        k = (f + 4 if f <= CT_DROP else f - 20) / (CT_DROP + 4.0)
        u = k ** 1.4
        paint_card(c, g, lerp(12, x, k) + math.sin(k * 7) * 5 * (1 - k), lerp(-9, base - 8, u), wscale=math.cos(k * 4 * math.pi) if k < 1 else 1.0, glow=0.35, size=1.7)
    elif f <= CT_OPEN + 1:
        k = f - CT_DROP
        sq = (0.86, 1.0, 1.0, 0.6, 0.0)[k] if k < 5 else 0.0
        if sq > 0:
            type_card(c, g, x, base - 8, 'attack' if k >= 2 else 'skill', wscale=1.0, glow=0.9 if k >= 2 else 0.2, size=1.7)
            crack = np.abs(c.x - x + np.round(np.sin(c.y * 1.9) * 1.6)) < 0.7
            if k >= 1:
                m = crack & (np.abs(c.y - base + 8) < 10); c.put(m, K['white']); g.add(m, LW['crimson'], 1.2)
    for i in range(5):                                                # dust where it lands
        a = f - CT_DROP
        if 0 <= a <= 4:
            m = c.disc(x + (i - 2) * (4 + a * 2.2), base + 1 - a * 0.6, 1.3 - a * 0.2); c.put(m, K['stone3'] if 'stone3' in K else KR['iron2'], 0.6 - a * 0.12)
    flash_star(c, g, f, CT_OPEN, x, base - 8, 11, CRIM, LW['crimson'], 1.4)
    flash_star(c, g, f, CT_SNAP, x, 31, 18, (K['white'], KW['crim5']), LW['crimson'], 1.8)
    sparks(c, g, f, CT_SNAP, x, 31, 5211, 22, (1.0, 3.0), 7, CRIM, LW['crimson'], gravity=0.16)
    sparks(c, g, f, CT_SNAP, x, 33, 5213, 10, (1.4, 3.2), 5, (K['white'], KR['iron3'], KR['iron2']), L['white'], gravity=0.2)
    finish(c, g, t, 5215, KW['crim4'], K['violet3'], LW['crimson'])
    if snap in (0, 1):
        shake(c, g, 0, 1 if snap == 0 else -1)
    return c, g


# ---------------------------------------------------------------------------------------- Cambiazo
CZ_A, CZ_B, CZ_GO, CZ_SWAP = (19.0, 34.0), (67.0, 34.0), 4, 11


def cambiazo_frame(f):
    t = f / FRAMES
    c, g = blank()
    back_street(c, g, t)
    stage = (((c.x - 44) / 40.0) ** 2 + ((c.y - 55) / 5.5) ** 2) <= 1     # a street crate cloth to play on
    c.put(stage, K['vio1']); c.put(stage & (((c.x + c.y * 2) % 9) < 4), K['vio2']); c.put(stage & ~erode(stage), KG['gold1'])
    if f < CZ_GO:
        u = 0.0
    elif f <= CZ_SWAP:
        u = ease_in_out((f - CZ_GO + 1) / (CZ_SWAP - CZ_GO + 1.0))
    elif f < 17:
        u = 1.0
    else:
        u = 1.0 + ease_in_out((f - 16) / 7.5)                         # and back again, for the loop
    a = u * math.pi
    cx, cy, rx, ry = 43.0, 34.0, 24.0, 9.0
    places = []
    for who in (0, 1):
        th = math.pi + a + who * math.pi                              # half a turn round the table
        places.append((who, cx + math.cos(th) * rx, cy + math.sin(th) * ry, math.sin(th)))
    moving = (CZ_GO <= f <= CZ_SWAP) or f >= 17
    # whose is whose: her dagger on the left, the sigil on the right
    dagger(c, g, 8, 57, -1.25, 0.5, t)
    foe_sigil(c, g, 80, 13, t, r=6.5)
    for who, x, y, depth in sorted(places, key=lambda p: p[3]):
        if moving:
            for j in range(1, 5):                                     # the smear of the trick
                th = math.pi + a - j * 0.13 + who * math.pi
                m = c.disc(cx + math.cos(th) * rx, cy + math.sin(th) * ry, 6.5 - j * 0.9) & (((c.x + c.y) % 2) < 1)
                col = K['cyan2'] if who == 0 else KG['gold2']
                c.put(m, col, 0.55 - 0.1 * j); g.add(m, L['cyan'] if who == 0 else LG['gold'], 0.25)
        sh = ((c.x - x) / 9.0) ** 2 + ((c.y - 55) / 1.8) ** 2 <= 1; c.put(sh, K['ink'], 0.7)
        sc = 1.0 + 0.10 * depth
        if who == 0:
            r = 8.0 * sc
            round_shield(c, g, x, y + 4, r)                           # hers: a buckler split from rim to boss
            d = np.hypot(c.x - x, c.y - y - 4)
            split = (np.abs(c.x - x - 2 - np.round(np.sin(c.y * 1.7)) * 0.9 + (c.y - y - 4) * 0.35) < 0.8) & (c.y < y + 3) & (d <= r)
            chip = c.disc(x + r * 0.75, y + 4 - r * 0.75, 2.6 * sc)
            c.put(split | (chip & (d <= r + 1.2)), K['ink'])
        else:
            tower_shield(c, g, x, y - 16 * sc, y + 17 * sc, 10.5 * sc, flash=0.0)
    for x, y, b in ((CZ_A[0], CZ_A[1], CZ_SWAP + 1), (CZ_B[0], CZ_B[1], CZ_SWAP + 1)):
        flash_star(c, g, f, b, x, y, 11 if x < 44 else 6, (K['cyan4'], K['cyan3']) if x < 44 else (KG['gold3'], KG['gold2']), L['cyan'] if x < 44 else LG['gold'], 1.4)
    if CZ_SWAP + 1 <= f <= CZ_SWAP + 6:
        ward_rings(c, g, CZ_A[0], CZ_A[1], f - CZ_SWAP - 1, size=15, squash=0.9, life=6)
    sparks(c, g, f, CZ_SWAP + 1, CZ_A[0], CZ_A[1], 5221, 12, (0.8, 2.2), 6, BLUE, LB, gravity=0.02)
    if CZ_SWAP + 1 <= f <= CZ_SWAP + 5:                               # and what he is left with
        a_ = f - CZ_SWAP - 1
        for i in range(3):
            m = c.disc(CZ_B[0] + (i - 1) * 6, CZ_B[1] + 12 + a_ * 2 + i, 0.8); c.put(m, KR['wood2'], 1 - a_ / 6.0)
    finish(c, g, t, 5223, K['cyan3'], KG['gold3'], L['cyan'])
    return c, g


# ---------------------------------------------------------------------------------------- Farol
FR_FLIP, FR_GO, FR_HIT = 4, 12, 15
FR_CARD, FR_FOE = (31.0, 37.0), (72.0, 24.0)


def farol_frame(f):
    t = f / FRAMES
    c, g = blank()
    gambling_den(c, g, t)
    x, y = FR_CARD
    sx, sy = FR_FOE
    hit = f - FR_HIT
    foe_sigil(c, g, sx, sy, t, r=8.0, hit=hit if 0 <= hit <= 7 else -99)
    for i, (px, py, ph) in enumerate(((12, 57, 0.3), (17, 58, 1.0), (14, 54, 0.6), (50, 59, 0.2), (55, 57, 0.9))):       # the pot
        coin(c, g, px, py, ph + 0.15 * math.sin(t * 2 * math.pi + i), gain=0.7)
    turn = 0.0
    if f < FR_FLIP:                                                   # the suspense: it trembles
        ws, face, jig = 1.0, False, (0, 1, 0, -1)[f % 4] if f >= 1 else 0
    elif f <= FR_FLIP + 5:
        k = (f - FR_FLIP + 1) / 6.0
        ws, face, jig = math.cos(k * 3 * math.pi), None, 0
        side = int(math.floor(k * 3 + 0.5)) % 2
        face = side == 1
    elif f < 20:
        ws, face, jig = 1.0, True, 0
    else:
        k = (f - 19) / 5.0
        ws = math.cos(k * math.pi); face = k < 0.5; jig = 0
    lift = 0.0 if f < FR_FLIP else -4.0 * math.sin(min(1.0, (f - FR_FLIP) / 6.0) * math.pi)
    sh = ((c.x - x) / 12.0) ** 2 + ((c.y - 58) / 2.0) ** 2 <= 1; c.put(sh, K['ink'], 0.6)
    size = 2.6
    empty = FR_GO <= f < 20
    if face:
        type_card(c, g, x + jig, y + lift, 'attack', wscale=abs(ws) if abs(ws) > 0.12 else 0.12, glow=0.9 if f < FR_GO + 2 else 0.3, size=size)
        c.put((np.abs(c.x - x - jig) < 4) & (np.abs(c.y - y - lift) < 4) & (abs(ws) > 0.8), KW['crim3'])
        if abs(ws) > 0.8:                                             # its sword, painted large
            for m, col in blade_glyph(c, x + jig, y + lift, -0.95, 21.0):
                c.put(m, col if not empty else KW['crim2'], 1.0 if not empty else 0.6)
                if not empty:
                    g.add(m, LW['crimson'], 0.5)
    else:
        paint_card(c, g, x + jig, y + lift, wscale=abs(ws) if abs(ws) > 0.12 else 0.12, glow=0.25 + 0.4 * (f < FR_FLIP and f % 2), size=size)
    if f < FR_FLIP or f >= 22:                                        # a question the whole table is asking
        a = 1.0 if f < FR_FLIP else 0.6
        q = c.rect(int(x) - 2, 9, int(x) + 1, 9) | c.rect(int(x) + 2, 10, int(x) + 2, 11) | c.rect(int(x), 12, int(x) + 1, 12) | c.rect(int(x), 13, int(x), 14) | c.rect(int(x), 16, int(x), 16)
        c.put(dilate(q) & ~q, K['ink'], a); c.put(q, KG['gold3'], a); g.add(q, LG['gold'], 0.8 * a)
    flash_star(c, g, f, FR_FLIP + 5, x + 9, y - 13, 9, (KG['gold3'], KG['gold2']), LG['gold'], 1.5)
    if FR_GO <= f <= FR_HIT:                                          # free: the sword leaves the card on its own
        u = (f - FR_GO + 1) / (FR_HIT - FR_GO + 1.0)
        an = math.atan2(sy - y, sx - x)
        px, py = lerp(x, sx - 4, u), lerp(y, sy, u)
        speed_lines(c, g, px, py, math.cos(an), math.sin(an), 1, 5231 + f, count=6, spread=6, length=(5, 12), back=8)
        for m, col in blade_glyph(c, px, py, an, 21.0):
            c.put(m, col); g.add(m, LW['crimson'], 0.7)
    if 0 <= hit <= 3:
        slash_line(c, g, sx, sy, -0.35, 15 - hit * 2, 3.4 - hit * 0.8, CRIM_PAL, LW['crimson'], 1 - hit / 4.0)
    flash_star(c, g, f, FR_HIT, sx, sy, 14, CRIM, LW['crimson'], 1.6)
    sparks(c, g, f, FR_HIT, sx, sy, 5233, 14, (0.9, 2.5), 6, CRIM, LW['crimson'], gravity=0.12)
    finish(c, g, t, 5235, KG['gold3'], K['violet3'], LG['gold'])
    if hit == 0:
        shake(c, g, 1, 0)
    return c, g


def blade_glyph(c, x, y, ang, ln):
    """A small sword drawn along `ang`, centred: (mask, colour) layers from the ink outwards in."""
    ux, uy = math.cos(ang), math.sin(ang); vx, vy = -uy, ux
    u = (c.x - x) * ux + (c.y - y) * uy; v = (c.x - x) * vx + (c.y - y) * vy
    h = ln / 2.0
    blade = (u > -h * 0.4) & (u < h) & (np.abs(v) <= np.minimum(1.35, (h - u) * 0.6))
    guard = (np.abs(u + h * 0.42) <= 0.8) & (np.abs(v) <= 3.6)
    grip = (u < -h * 0.42) & (u > -h) & (np.abs(v) <= 0.9)
    whole = blade | guard | grip
    return [(dilate(whole) & ~whole, K['ink']), (blade, hexc('#dfe6ff')), (blade & (v > 0.2), hexc('#8d9bd0')), (guard, KG['gold3']), (grip, KW['crim3'])]


# ---------------------------------------------------------------------------------------- Manos Largas
ML_GRAB, ML_HOME = 8, 17
ML_FOE = (69.0, 34.0)


def glove(c, g, x, y, closed, s=1.0):
    """Her glove seen from the side, fingers towards the right: open claws or a closed fist. Violet leather, gold cuff."""
    leather, lite, dark = K['violet1'], K['violet2'], K['violet0']
    palm = ((c.x - x) / (6.2 * s)) ** 2 + ((c.y - y) / (5.4 * s)) ** 2 <= 1
    cuff = c.poly([(x - 13 * s, y - 5 * s), (x - 5 * s, y - 4 * s), (x - 5 * s, y + 4 * s), (x - 13 * s, y + 5.5 * s)])
    fingers = np.zeros((AH, AW), bool)
    for i in range(4):
        oy = (-4.2 + i * 2.6) * s
        if closed:
            fingers |= c.disc(x + 5.0 * s, y + oy * 0.9, 1.9 * s)
        else:
            spread = (i - 1.5) * 0.16
            for j in range(6):
                fingers |= c.disc(x + (4 + j * 1.9) * s, y + oy + spread * j * 2.0 + (j ** 2) * 0.06, (1.6 - j * 0.08) * s)
    thumb = np.zeros((AH, AW), bool)
    for j in range(5):
        thumb |= c.disc(x + (1 + j * (1.0 if closed else 1.7)) * s, y + (5.2 + (0 if closed else j * 0.4)) * s, 1.7 * s)
    m = palm | cuff | fingers | thumb
    c.put(dilate(m) & ~m, K['ink'])
    c.put(m, leather); c.put(m & ~shift(m, 1, 1), lite); c.put(m & ~shift(m, -1, -1), dark)
    c.put(cuff, KG['gold1']); c.put(cuff & (c.y < y - 1), KG['gold2']); c.put(cuff & (np.abs(c.x - x + 9 * s) < 0.7), dark)
    if closed:
        for i in range(3):
            c.put(c.disc(x + 5.6 * s, y + (-3.0 + i * 2.4) * s, 0.7), dark)
    gem = c.disc(x - 1, y, 1.4); c.put(gem, K['cyan3']); g.add(gem, L['cyan'], 0.8)
    return m


def manos_largas_frame(f):
    t = f / FRAMES
    c, g = blank()
    vault(c, g, t)
    sx, sy = ML_FOE
    foe_sigil(c, g, sx, sy, t, r=9.0, hit=f - ML_GRAB if 0 <= f - ML_GRAB <= 4 else -99)
    gy = 17.0
    if f <= ML_GRAB:                                                  # creeps, stops, creeps... grabs
        u = (0.0, 0.10, 0.28, 0.34, 0.5, 0.68, 0.72, 0.9, 1.0)[f]
        gx, closed = lerp(14, sx - 13, u), f == ML_GRAB
    elif f <= ML_HOME:
        u = ease_out((f - ML_GRAB) / (ML_HOME - ML_GRAB))
        gx, closed = lerp(sx - 13, 14, u), True
    else:
        gx, closed = 14.0, f < 20
    y = gy + math.sin(t * 4 * math.pi) * 0.8
    rope_dx = c.x - gx + 12                                           # the cord it hangs from
    sag = np.sin(np.clip((c.x + 2) / max(1.0, gx), 0, 1) * math.pi) * 3.0
    cord = (rope_dx < 0) & (np.abs(c.y - (y - 1 + sag)) <= 0.7)
    c.put(dilate(cord) & ~cord & (rope_dx < 0), K['ink']); c.put(cord, KR['wood2'] if 'wood2' in KR else KG['gold1']); c.put(cord & ((np.floor(c.x) % 3) == 0), KG['gold1'])
    n = 4
    for i in range(n):                                                # its Fuerza, four chevrons over the sigil
        if f < ML_GRAB:
            cxv, cyv, k = sx + (i - 1.5) * 7.4, gy + 1 + math.sin(t * 4 * math.pi + i) * 0.6, 1.0
        elif f <= ML_HOME:
            cxv, cyv, k = gx + 13 + (i % 2) * 7, y - 4 + (i // 2) * 7, 1.0
        elif f <= 20:                                                 # and now they are hers
            a = f - ML_HOME
            cxv, cyv, k = 12 + i * 7, lerp(y, 48 - (i % 2) * 2, ease_out(a / 3.0)), 1.0
        else:
            cxv, cyv, k = 12 + i * 7, 48 - (i % 2) * 2 - (f - 20) * 1.5, 1 - (f - 20) / 4.0
            fresh = (f - 20) / 4.0                                    # new ones grow over it for the next loop
            m = chevron(c, sx + (i - 1.5) * 7.4, gy + 1 + math.sin(t * 4 * math.pi + i) * 0.6)
            c.put(m, KW['crim4'], fresh); g.add(m, LW['crimson'], 0.7 * fresh)
        m = chevron(c, cxv, cyv)
        mine = f > ML_HOME
        c.put(dilate(m) & ~m, K['ink'], k); c.put(m, KW['crim5'] if not mine else K['cyan3'], k); g.add(m, LW['crimson'] if not mine else L['cyan'], 0.9 * k)
    if ML_GRAB < f <= ML_GRAB + 4:
        speed_lines(c, g, gx + 10, y, -1, 0, 1, 5241 + f, count=6, spread=8, length=(5, 12), back=4)
    glove(c, g, gx, y, closed, s=1.05)
    flash_star(c, g, f, ML_GRAB, sx - 4, gy + 1, 11, CRIM, LW['crimson'], 1.5)
    for i in range(4):
        flash_star(c, g, f, ML_HOME + 3, 12 + i * 7, 48 - (i % 2) * 2, 4, CYA, L['cyan'], 1.0)
    dagger(c, g, 10, 57, -0.18, 0.55, t)
    sparks(c, g, f, ML_GRAB, sx - 4, gy + 1, 5243, 12, (0.8, 2.0), 6, CRIM, LW['crimson'], gravity=0.1)
    finish(c, g, t, 5245, K['cyan3'], KW['crim4'], L['cyan'])
    return c, g


def chevron(c, x, y):
    dx = np.abs(c.x - x)
    return (dx <= 2.2) & (np.abs(c.y - y - dx * 1.0) <= 1.0)


# ---------------------------------------------------------------------------------------- Hacerse la Muerta
def hacerse_la_muerta_frame(f):
    t = f / FRAMES
    c, g = blank()
    graveyard(c, g, t)
    x, y = 40.0, 47.0
    held = 5 <= f <= 17                                               # she holds her breath while it looks
    breath = 0.0 if held else 0.5 + 0.5 * math.sin((f if f < 5 else f - 13) / 11.0 * 2 * math.pi)
    slab = c.poly([(x - 27, y + 5), (x + 27, y + 5), (x + 31, y + 11), (x - 31, y + 11)]); side = c.rect(int(x) - 31, int(y) + 11, int(x) + 31, int(y) + 15)
    c.put(outline_mask(slab | side), K['ink']); c.put(slab, hexc('#4a4b63')); c.put(side, hexc('#2c2d40')); c.put(slab & ~shift(slab, 0, 1), hexc('#7a7c98'))
    c.put(side & (((c.x * 1.3 + c.y * 3) % 11) < 1), K['ink'])
    # a cloak laid out like a body, a hood with nothing in it to see, her dagger crossed on top
    prof = np.where(c.x < x - 14, 8.0 * np.sin(np.clip((c.x - x + 25) / 11.0, 0, 1) * math.pi) ** 0.6,
                    np.clip(6.0 + breath * 1.2 - np.abs(c.x - x + 4) * 0.13, 1.0, 9) * (c.x < x + 25))
    body = (c.x > x - 25) & (c.x < x + 25) & (c.y >= y + 6 - prof) & (c.y <= y + 7)
    drape = body | ((c.x > x - 12) & (c.x < x + 20) & (c.y > y + 5) & (c.y < y + 9 + np.sin(c.x * 0.9) * 2.0))
    c.put(outline_mask(drape), K['ink']); c.put(drape, K['vio2']); c.put(drape & ~shift(drape, 0, 1), K['violet2']); c.put(drape & (((c.x + 40) % 8) < 1) & (c.x > x - 12), K['vio1'])
    hood = c.disc(x - 19, y + 1, 6.6); c.put(outline_mask(hood) & (c.y < y + 6), K['ink']); c.put(hood & (c.y < y + 7), K['violet1']); c.put(hood & ~shift(hood, 1, 1), K['violet2'])
    hole = ((c.x - x + 17.5) / 3.8) ** 2 + ((c.y - y - 1.5) / 4.4) ** 2 <= 1; c.put(hole, K['ink'])
    if not held and f >= 19 or f <= 2:                                # one eye opens when nobody looks
        e = c.rect(int(x) - 18, int(y) + 1, int(x) - 17, int(y) + 1); c.put(e, K['cyan3']); g.add(dilate(e), L['cyan'], 1.0)
    dagger(c, g, x + 1, y - 1 - breath, 0.06, 0.52, t)
    for i, (px, py) in enumerate(((x - 8, y), (x - 6, y + 2))):       # a lily in the folds
        m = c.disc(px, py, 1.3); c.put(m, K['white'] if i == 0 else hexc('#c9d2f2'))
    # the sigil comes, looks and leaves
    if f < 5:
        u = ease_out(f / 5.0); sx, sy, a = lerp(96, 66, u), lerp(12, 17, u), 1.0
    elif f <= 17:
        u = (f - 5) / 12.0; sx, sy, a = lerp(66, 24, 0.5 - 0.5 * math.cos(u * math.pi)), 17.0 + math.sin(u * math.pi) * 2, 1.0
    else:
        u = (f - 17) / 7.0; sx, sy, a = lerp(24, -14, u ** 1.3), lerp(17, 8, u), 1.0
    if 4 <= f <= 18:                                                  # its gaze
        cone = c.poly([(sx, sy), (sx - 11, y + 7), (sx + 11, y + 7)]) & (c.y > sy + 6)
        k = min(1.0, (f - 3) / 2.0, (19 - f) / 2.0)
        c.put(cone & (((c.x + c.y * 2) % 4) < 1), KW['crim3'], 0.45 * k); g.add(cone, LW['crimson'], 0.16 * k)
    if -9 < sx < 97:
        foe_sigil(c, g, sx, sy, t, r=8.0, a=a)
    if f >= 19 or f <= 2:                                             # the breath let go
        for i in range(3):
            u = ((f - 19) % FRAMES) / 8.0 - i * 0.12
            if 0 < u < 1:
                m = c.disc(x - 15 + u * 9 + i, y - 3 - u * 8, 1.0 + u * 1.4); c.put(m, hexc('#9fb2d8'), 0.6 * (1 - u))
    finish(c, g, t, 5251, hexc('#9fb2d8'), K['violet3'], L['cyan'], gain=0.25)
    return c, g


# ---------------------------------------------------------------------------------------- Desvalijar
DV_HIT, DV_OPEN, DV_CARD = 4, 8, 10


def desvalijar_frame(f):
    t = f / FRAMES
    c, g = blank()
    cellar(c, g, t)
    cx, cy = RB_CHEST
    sx, sy = 44.0, 20.0
    age = f - DV_HIT
    lid = 0.0 if f < DV_OPEN else 0.5 if f == DV_OPEN else 1.0 if f < 21 else 0.5 if f == 21 else 0.0
    glow = 0.0 if lid < 0.5 else 1.0
    rattle = (1 if f % 2 else -1) if DV_HIT + 1 <= f < DV_OPEN else 0
    if glow > 0 and f < 21:                                           # the light of a good haul
        beam = c.poly([(cx - 13, cy - 7), (cx + 13, cy - 7), (cx + 26, -2), (cx - 26, -2)])
        c.put(beam & (((c.x + c.y) % 4) < 1), KG['gold1'], 0.35); g.add(beam, LG['gold'], 0.16)
    chest(c, g, t, lid, glow, rattle)
    whole = f <= DV_HIT + 1 or f >= 21
    if whole:
        foe_sigil(c, g, sx, sy, t, r=9.0, hit=age if age >= 0 and f < 12 else -99, a=1.0 if f < 12 else 0.45 + 0.27 * (f - 21))
    elif age <= 8:                                                    # dead: it breaks in pieces
        for i in range(9):
            a = i / 9.0 * 2 * math.pi + 0.3
            r = 8 + (age - 1) * 2.6
            px, py = sx + math.cos(a) * r, sy + math.sin(a) * r * 0.8 + (age - 1) ** 2 * 0.28
            m = (np.abs(c.x - px) + np.abs(c.y - py)) <= max(0.6, 2.2 - age * 0.2); k = 1 - age / 9.0
            c.put(m, KW['crim4'], k); g.add(m, LW['crimson'], 0.8 * k)
    if DV_HIT - 1 <= f <= DV_HIT + 3:                                 # her cut
        a = f - DV_HIT + 1
        slash_line(c, g, sx, sy, -0.75, 20 - a, 4.2 - a * 0.8, CYAN_PAL, L['cyan'], 1 - a / 6.0)
    flash_star(c, g, f, DV_HIT, sx, sy, 17, CYA, L['cyan'], 1.7)
    sparks(c, g, f, DV_HIT, sx, sy, 5261, 18, (1.0, 2.9), 7, CRIM, LW['crimson'], gravity=0.14)
    if DV_OPEN <= f <= 21:                                            # coins jump out
        for i in range(8):
            a = f - DV_OPEN - (i % 3)
            if 0 <= a <= 9:
                vx, vy = (i - 3.5) * 0.85, -4.0 - (i * 37 % 5) * 0.25
                px, py = cx + (i - 3.5) * 2 + vx * a, cy - 9 + vy * a + 0.42 * a * a
                if py < 60:
                    coin(c, g, px, py, f * 0.9 + i, gain=0.8)
    if DV_CARD <= f <= 21:                                            # and the card nobody else would have found
        a = f - DV_CARD
        u = ease_out(min(1.0, (a + 1) / 5.0)); k = 1.0 if f < 19 else (22 - f) / 4.0
        px, py = cx, lerp(cy - 8, 17, u) + math.sin(t * 4 * math.pi) * 0.6
        for i in range(8):                                            # rays
            th = i * math.pi / 4 + t * math.pi / 2
            m = c.line(px + math.cos(th) * 13, py + math.sin(th) * 13, px + math.cos(th) * (17 + 2 * (i % 2)), py + math.sin(th) * (17 + 2 * (i % 2)))
            c.put(m, KG['gold3'], 0.8 * k); g.add(m, LG['gold'], 0.8 * k)
        gold_card(c, g, px, py, 1.9, math.cos(min(1.0, a / 5.0) * 2 * math.pi) if a < 5 else 1.0, k)
        if a in (6, 7):
            star4(c, g, px + 7, py - 11, 7 - (a - 6) * 3, core=K['white'], col=KG['gold3'], edge=KG['gold2'], light=LG['gold'], gain=1.4)
    finish(c, g, t, 5263, KG['gold3'], K['violet3'], LG['gold'])
    if age == 0:
        shake(c, g, 1, 0)
    return c, g


def gold_card(c, g, x, y, size, ws, alpha=1.0):
    """The better card: gold all over, a star on it."""
    hw, hh = max(0.7, 4.5 * size * abs(ws)), 6.5 * size
    dx, dy = np.abs(c.x - x), np.abs(c.y - y)
    m = (dx <= hw) & (dy <= hh) & ~((dx > hw - 1) & (dy > hh - 1))
    inner = erode(m)
    c.put(outline_mask(m), K['ink'], alpha); c.put(m, KG['gold3'], alpha); c.put(inner, KG['gold1'], alpha); c.put(inner & (c.x + c.y < x + y - 3), KG['gold2'], alpha)
    if hw > 3:
        st = inner & ((np.abs(c.x - x) * np.abs(c.y - y) * 1.1 + np.maximum(np.abs(c.x - x), np.abs(c.y - y)) * 0.55) <= 3.0)
        c.put(st, K['white'], alpha); g.add(st, LG['gold'], 1.2 * alpha)
    g.add(m, LG['gold'], 0.35 * alpha); g.add(outline_mask(m), LG['gold'], 0.9 * alpha)


# ---------------------------------------------------------------------------------------- Número Trece
NT_FALL, NT_HIT = 14, 16
NT_FOES = ((10.0, 46.0), (78.0, 46.0), (15.0, 14.0), (73.0, 14.0))


def numero_trece_frame(f):
    t = f / FRAMES
    c, g = blank()
    clock_tower(c, g, t)
    c.put(c.disc(68, 12, 13), K['night1'])                            # the tower's own clock out of the way
    x, y = 44.0, 31.0
    hit = f - NT_HIT
    for i, (sx, sy) in enumerate(NT_FOES):
        foe_sigil(c, g, sx, sy, t + i * 0.23, r=6.5, hit=hit if 0 <= hit <= 7 else -99)
    disc = c.disc(x, y, 20.5); c.put(outline_mask(disc), K['ink']); c.put(disc, K['night0']); c.put(c.disc(x, y, 20.5) & ~c.disc(x, y, 19.3), KG['gold1']); c.put(c.disc(x, y, 20.5) & ~c.disc(x, y, 19.3) & (c.x + c.y < x + y - 8), KG['gold3'])
    count = min(13, f + 1) if f < NT_HIT else 13 if f <= NT_HIT + 1 else 0
    for i in range(13):                                               # thirteen marks where a clock has twelve
        a = -math.pi / 2 + i / 13.0 * 2 * math.pi
        px, py = x + math.cos(a) * 16, y + math.sin(a) * 16
        on = i < count
        last = i == 12
        m = (np.abs(c.x - px) + np.abs(c.y - py)) <= (2.5 if on else 1.9)
        c.put(dilate(m) & ~m, K['ink']); c.put(m, (KW['crim4'] if last else K['cyan3']) if on else K['violet0'])
        if on:
            c.put(c.disc(px, py, 0.7), K['white']); g.add(m, LW['crimson'] if last else L['cyan'], 0.9)
        if i == f and f < 13:
            star4(c, g, px, py, 5 if not last else 9, core=K['white'], col=K['cyan4'] if not last else KW['crim5'], edge=K['cyan3'] if not last else KW['crim4'], light=L['cyan'] if not last else LW['crimson'])
    k = 1.0 if f < NT_HIT + 3 else max(0.35, 1 - (f - NT_HIT - 2) * 0.12)
    num = c.rect(39, 26, 40, 37) | c.rect(38, 27, 38, 28) | c.rect(37, 37, 42, 38) \
        | c.rect(45, 26, 50, 27) | c.rect(49, 28, 50, 36) | c.rect(46, 31, 50, 32) | c.rect(45, 37, 50, 38)          # XIII would not fit: a plain 13
    boom = count == 13
    c.put(dilate(num) & ~num, K['ink']); c.put(num, KW['crim5'] if boom else KG['gold2'] if f < 13 else KG['gold1']); g.add(num, LW['crimson'] if boom else LG['gold'], 1.3 if boom else 0.35)
    if NT_FALL <= f < NT_HIT:
        r = 6.0 + (f - NT_FALL) * 6; dark = c.disc(x, y, r) & ~num; c.put(dark, K['ink'], 0.7); rim = ellipse_ring(c, x, y, r, r, 0.8); c.put(rim, KW['crim4']); g.add(rim, LW['crimson'], 1.2)
    if 0 <= hit <= 6:                                                 # bad luck, for all of them
        rr = 14 + hit * 8.5; ring = ellipse_ring(c, x, y, rr, rr * 0.8, 1.8 - hit * 0.18); kk = 1 - hit / 7.0
        c.put(ring, KW['crim4'], kk); g.add(ring, LW['crimson'], 1.3 * kk)
        if hit <= 2:
            for sx, sy in NT_FOES:
                ln = c.line(x, y, sx, sy) & ~c.disc(x, y, 18); c.put(dilate(ln), KW['crim3'], 0.8 - hit * 0.25); c.put(ln, K['white'], 1 - hit * 0.3); g.add(ln, LW['crimson'], 1.4 - hit * 0.4)
    for i, (sx, sy) in enumerate(NT_FOES):
        flash_star(c, g, f, NT_HIT, sx, sy, 11, CRIM, LW['crimson'], 1.5)
        sparks(c, g, f, NT_HIT, sx, sy, 5271 + i, 7, (0.8, 2.2), 6, CRIM, LW['crimson'], gravity=0.12)
    finish(c, g, t, 5279, K['violet3'], KW['crim4'], L['violet'])
    if hit in (0, 1):
        shake(c, g, 1 if hit == 0 else -1, 0)
    return c, g


# ---------------------------------------------------------------------------------------- Huella Fantasma
HF_A, HF_B = 4, 15


def huella_fantasma_frame(f):
    t = f / FRAMES
    c, g = blank()
    lantern_alley(c, g, t)
    sx, sy = 68.0, 28.0
    h1, h2 = f - HF_A, f - HF_B
    hit = h2 if h2 >= 0 else h1
    foe_sigil(c, g, sx, sy, t, r=9.0, hit=hit if 0 <= hit <= 6 else -99)
    x, y = 24.0, 33.0
    # the real card: thrown forward, gone
    if f < HF_A:
        u = (f / HF_A) ** 2
        type_card(c, g, x + u * 12, y - u * 2, 'attack', glow=0.4 + 0.5 * u, size=2.3)
    elif f <= HF_A + 2:
        k = 1 - (f - HF_A + 1) / 4.0
        type_card(c, g, x + 14, y - 2, 'attack', alpha=k, glow=k, size=2.3)
    elif f >= 20:                                                     # the next turn's last card
        k = (f - 19) / 5.0
        type_card(c, g, x, y, 'attack', alpha=k, glow=0.4 * k, size=2.3)
    # what stays: its outline in cyan light, on the floor first, standing after
    if HF_A <= f <= HF_B + 3:
        k = 1.0 if f < HF_B else 1 - (f - HF_B + 1) / 5.0
        up = ease_in_out(min(1.0, max(0.0, (f - HF_A - 3) / 6.0)))
        shove = 0.0 if f < HF_B - 1 else ((f - HF_B + 2) / 2.0) ** 2 * 10 if f <= HF_B else 14
        hh = lerp(3.0, 15.0, up); hw = 10.3
        px, py = x + shove, lerp(55, y, up)
        dx, dy = np.abs(c.x - px), np.abs(c.y - py)
        card = (dx <= hw) & (dy <= hh) & ~((dx > hw - 1) & (dy > hh - 1))
        wob = ((c.y + f) % 3) < 1
        c.put(card & wob, K['cyan1'], 0.55 * k); g.add(card, L['cyan'], 0.18 * k)
        rim = card & ~erode(card); c.put(rim, K['cyan3'], k); g.add(rim, L['cyan'], 1.0 * k)
        if up > 0.5:
            for m, col in blade_glyph(c, px, py, -0.95, 19.0)[1:]:
                c.put(m, K['cyan2'], k * up); g.add(m, L['cyan'], 0.5 * k)
        for i in range(4):                                            # steps of light behind it
            s_ = c.disc(x - 12 + i * 8 + (f % 2), 58 - (i % 2) * 2, 1.3); kk = max(0.0, 1 - abs((f - HF_A) / 3.0 - i) * 0.4) * k
            c.put(s_, K['cyan2'], kk); g.add(s_, L['cyan'], 0.7 * kk)
    for born, pal, cols, lt, side in ((HF_A, CRIM_PAL, CRIM, LW['crimson'], -0.7), (HF_B, CYAN_PAL, CYA, L['cyan'], -0.7)):
        a = f - born
        if 0 <= a <= 5:
            slash_line(c, g, sx, sy, side, 20 - a * 1.5, 4.4 - a * 0.75, pal, lt, 1 - a / 6.0)
        if 0 <= a <= 2:
            ln = c.line(x + 14, y - 2, sx - 8, sy + 3); c.put(ln, cols[1], 0.7 - 0.2 * a); g.add(ln, lt, 0.8 - 0.25 * a)
        flash_star(c, g, f, born, sx, sy, 15, cols, lt, 1.6)
        sparks(c, g, f, born, sx, sy, 5281 + born, 14, (0.9, 2.6), 6, cols, lt, gravity=0.12)
    finish(c, g, t, 5285, K['cyan3'], KW['crim4'], L['cyan'])
    if h1 == 0 or h2 == 0:
        shake(c, g, 1, 0)
    return c, g


# ---------------------------------------------------------------------------------------- Identidad Falsa
ID_KINDS = ('rogue', 'warrior', 'mage')
ID_COL = {'rogue': (hexc('#1f6b4a'), hexc('#49b57a'), hexc('#c8f5cf'), np.array([0.3, 1.0, 0.55, 1])),
          'warrior': (KW['crim2'], KW['crim4'], KW['crim5'], LW['crimson']),
          'mage': (hexc('#2756a8'), hexc('#5aa2ff'), hexc('#d6eaff'), LB)}


def class_sign(c, x, y, kind):
    """Dagger, shield or crystal: whose card it is."""
    x, y = int(x), int(y)
    if kind == 'warrior':
        return c.rect(x - 3, y - 3, x + 3, y) | c.rect(x - 2, y + 1, x + 2, y + 2) | c.rect(x - 1, y + 3, x + 1, y + 3) | c.rect(x, y + 4, x, y + 4)
    if kind == 'mage':
        return (np.abs(c.x - x - 0.5) / 3.2 + np.abs(c.y - y - 0.5) / 5.0) <= 1
    return c.line(x - 3, y + 4, x + 3, y - 4) | c.line(x - 2, y + 4, x + 4, y - 4) | c.line(x - 3, y, x + 1, y + 4)


def identidad_falsa_frame(f):
    t = f / FRAMES
    c, g = blank()
    theatre(c, g, t)
    step, a = f // 8, f % 8                                           # three faces, eight frames each
    now, nxt = ID_KINDS[step], ID_KINDS[(step + 1) % 3]
    # the mask turns on itself: edge-on at the middle of the change
    turn = 0.0 if a < 4 else (a - 3) / 4.0
    ws = math.cos(turn * math.pi)
    kind = now if turn < 0.5 else nxt
    dark, mid, lite, lt = ID_COL[kind]
    x, y = 44.0, 22.0 + math.sin(t * 2 * math.pi) * 0.8
    w = max(0.12, abs(ws))
    lx, ly = (c.x - x) / w, c.y - y
    half = np.where(ly < 0, 13.0, 13.0 * np.sqrt(np.clip(1 - (ly / 18.0) ** 2, 0, 1)))
    face = (np.abs(lx) <= half) & (ly >= -12 + np.abs(lx) * 0.12) & (ly <= 17)
    face &= ~((np.abs(lx) > 11.5) & (ly < -10))
    ribbon = np.zeros((AH, AW), bool)
    for side in (-1, 1):
        for i in range(12):
            ribbon |= c.disc(x + side * (12 * w + i * 1.3), y - 4 + i * 1.5 + math.sin(t * 4 * math.pi + i * 0.6) * 1.2, 1.1)
    c.put(dilate(ribbon) & ~ribbon, K['ink']); c.put(ribbon, dark)
    c.put(outline_mask(face), K['ink']); c.put(face, hexc('#e9e2f5')); c.put(face & (lx > 4), hexc('#b9aed6')); c.put(face & (lx < -8), K['white'])
    half_col = face & (lx > 0)                                        # one half painted in the class colour
    c.put(half_col, mid); c.put(half_col & (lx > 7), dark); c.put(face & (np.abs(lx) < 0.8), KG['gold2'])
    for side in (-1, 1):
        eye = ((lx - side * 5.6) / 3.4) ** 2 + ((ly + 2 + (lx - side * 5.6) * side * -0.22) / 1.9) ** 2 <= 1
        c.put(eye & face, K['ink']); br = (np.abs(ly + 6 + np.abs(lx - side * 5.6) * 0.3) < 0.7) & (np.abs(lx - side * 5.6) < 4) & face; c.put(br, KG['gold2'])
        glint = eye & (np.abs(lx - side * 5.6) < 0.9) & (np.abs(ly + 2) < 0.9); c.put(glint, lite); g.add(glint, lt, 1.0)
    grin = (np.abs(ly - 8 + (lx ** 2) * 0.045) < 0.8) & (np.abs(lx) < 6.5) & face; c.put(grin, K['ink'])
    c.put(face & ~erode(face), KG['gold1']); g.add(face, lt, 0.08)
    # three cards under it: they flip one after the other when the mask does
    for i in range(3):
        cx, cy = 20 + i * 24.0, 49.0 - (3 if i == 1 else 0)
        k = min(1.0, max(0.0, (a - 4 - i * 0.7) / 2.4))
        cw = max(0.12, abs(math.cos(k * math.pi)))
        who = now if k < 0.5 else nxt
        dk, md, lt_, light = ID_COL[who]
        hw, hh = 7.6 * cw, 10.5
        dx, dy = np.abs(c.x - cx), np.abs(c.y - cy)
        m = (dx <= hw) & (dy <= hh) & ~((dx > hw - 1) & (dy > hh - 1)); inner = erode(m)
        c.put(outline_mask(m), K['ink']); c.put(m, KG['gold2']); c.put(inner, dk); c.put(inner & (c.y < cy), md)
        if cw > 0.6:
            s_ = class_sign(c, cx, cy, who) & inner; c.put(dilate(s_) & ~s_ & inner, dk); c.put(s_, lt_); g.add(s_, light, 0.7)
        if 0.45 < k < 1:
            g.add(outline_mask(m), light, 1.3)
        if a == 7 and i < 2 or a == 0 and i == 2:
            star4(c, g, cx + 5, cy - 9, 4, core=K['white'], col=lt_, edge=md, light=light)
    flash_star(c, g, f, step * 8 + 5, x, y, 9, (ID_COL[nxt][2], ID_COL[nxt][1]), ID_COL[nxt][3], 1.3)
    finish(c, g, t, 5291, KG['gold3'], K['violet3'], LG['gold'])
    return c, g


ILLUSTRATIONS = {
    'mano_izquierda': mano_izquierda_frame, 'carta_trampa': carta_trampa_frame, 'cambiazo': cambiazo_frame, 'farol': farol_frame,
    'manos_largas': manos_largas_frame, 'hacerse_la_muerta': hacerse_la_muerta_frame, 'desvalijar': desvalijar_frame,
    'numero_trece': numero_trece_frame, 'huella_fantasma': huella_fantasma_frame, 'identidad_falsa': identidad_falsa_frame,
}


def render(card_id):
    fn = ILLUSTRATIONS[card_id]
    base, glow = [], []
    for f in range(FRAMES):
        b, gl = fn(f)
        base.append(b)
        glow.append(gl)
    return base, glow
